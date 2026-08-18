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
- Docker & Docker Compose

## API Endpoints
| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | /signup | Create account | No |
| POST | /login | Get JWT token | No |
| POST | /shorten | Shorten a URL | Yes |
| GET | /mylinks | View all your links | Yes |
| GET | /{short_code} | Redirect to original URL | No |
| DELETE | /{short_code} | Delete a link | Yes |

## Run with Docker (recommended)

No local Python or PostgreSQL install needed — Docker Compose spins up the API and a PostgreSQL database together, networked and ready to go.

1. Clone the repository
   ```bash
   git clone https://github.com/Nireeksha11/url-shortener-api.git
   cd url-shortener-api
   ```

2. Create your `.env` file (see `.env.example` for the required variables)
   ```
   DATABASE_URL=postgresql://postgres:postgres123@db:5432/url_shortener_db
   SECRET_KEY=yoursecretkey
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

3. Start everything
   ```bash
   docker-compose up -d
   ```

4. Visit `http://localhost:8000/docs` to test the API

Data persists across restarts via a Docker volume, so stopping and restarting containers (`docker-compose down` / `docker-compose up -d`) won't wipe your database.

### Pull the pre-built image

The image is also published on Docker Hub — no source code required:
```bash
docker pull nireeksha22/url-shortener:latest
docker run -p 8000:8000 --env-file .env nireeksha22/url-shortener:latest
```
*(You'll still need a PostgreSQL instance reachable via `DATABASE_URL` — either your own, or run `docker-compose up -d db` from this repo to bring one up.)*

## Run locally without Docker

1. Clone the repository
   ```bash
   git clone https://github.com/Nireeksha11/url-shortener-api.git
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file
   ```
   DATABASE_URL=postgresql://username@localhost/url_shortener_db
   SECRET_KEY=yoursecretkey
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

4. Run the server
   ```bash
   uvicorn main:app --reload
   ```

5. Visit `http://127.0.0.1:8000/docs` to test

## Running Tests

Tests use pytest with an isolated SQLite database (separate from your dev/prod PostgreSQL), so they don't touch real data. Test files live under `tests/`.

```bash
docker-compose up -d
docker-compose exec app pytest -v
