from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import RedirectResponse
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import engine, get_db, Base
import models, schemas
from hashing import hash_password, verify_password
from auth import create_access_token, verify_token
import random
import string

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_current_user(token: str = Depends(oauth2_scheme)):
    email = verify_token(token)
    if not email:
        raise HTTPException(status_code=403, detail="Invalid or expired token")
    return email

def generate_short_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

# SIGNUP
@app.post("/signup", response_model=schemas.UserResponse, status_code=201)
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = models.User(
        email=user.email,
        password=hash_password(user.password)
    )
    db.add(new_user)
    try:
        db.commit()
        db.refresh(new_user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email already exists")
    return new_user

# LOGIN
@app.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token(data={"sub": user.email})
    return {"access_token": token, "token_type": "bearer"}

# SHORTEN URL
@app.post("/shorten", response_model=schemas.URLResponse, status_code=201)
def shorten_url(url: schemas.URLCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    user = db.query(models.User).filter(models.User.email == current_user).first()
    short_code = generate_short_code()
    new_url = models.URL(
        original_url=url.original_url,
        short_code=short_code,
        owner_id=user.id
    )
    db.add(new_url)
    db.commit()
    db.refresh(new_url)
    return new_url

# MY LINKS
@app.get("/mylinks", response_model=list[schemas.URLResponse])
def my_links(db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    user = db.query(models.User).filter(models.User.email == current_user).first()
    return user.urls

# REDIRECT
@app.get("/{short_code}")
def redirect_url(short_code: str, db: Session = Depends(get_db)):
    url = db.query(models.URL).filter(models.URL.short_code == short_code).first()
    if not url:
        raise HTTPException(status_code=404, detail="URL not found")
    url.clicks += 1
    db.commit()
    return RedirectResponse(url.original_url)


# DELETE
@app.delete("/{short_code}")
def delete_url(short_code: str, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    user = db.query(models.User).filter(models.User.email == current_user).first()
    url = db.query(models.URL).filter(models.URL.short_code == short_code, models.URL.owner_id == user.id).first()
    if not url:
        raise HTTPException(status_code=404, detail="URL not found or not yours")
    db.delete(url)
    db.commit()
    return {"message": "URL deleted"}