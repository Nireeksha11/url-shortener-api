# URL Shortener API

A REST API built with FastAPI and PostgreSQL that allows users to shorten URLs, track click counts, and manage their links.

## Features
- User signup and login with JWT authentication
- Shorten any URL and get a unique short code
- Redirect to original URL via short code
- Track click count per link
- View and delete your own links

## Tech Stack
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- JWT Authentication

## API Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | /signup | Create account | No |
| POST | /login | Get JWT token | No |
| POST | /shorten | Shorten a URL | Yes |
| GET | /mylinks | View all your links | Yes |
| GET | /{short_code} | Redirect to original URL | No |
| DELETE | /{short_code} | Delete a link | Yes |

## Setup

1. Clone the repository
   git clone https://github.com/Nireeksha11/url-shortener-api.git

2. Install dependencies
   pip install -r requirements.txt

3. Create .env file
   DATABASE_URL=postgresql://username@localhost/url_shortener_db
   SECRET_KEY=yoursecretkey
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30

4. Run the server
   uvicorn main:app --reload

5. Visit http://127.0.0.1:8000/docs to test
