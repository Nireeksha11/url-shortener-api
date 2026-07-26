# 1. Base image: start from an existing image instead of a blank OS.
#    This one already has Python 3.11 installed on a lightweight Debian ("slim").
FROM python:3.11-slim

# 2. Set the working directory INSIDE the container.
#    Every instruction after this runs relative to /app.
WORKDIR /app

# 3. Copy ONLY the requirements file first (not the whole project yet).
#    This is the layer-caching trick: as long as requirements.txt doesn't change,
#    Docker reuses the cached "pip install" layer even if you edit main.py later.
COPY requirements.txt .

# 4. Install dependencies.
RUN pip install --no-cache-dir -r requirements.txt

# 5. NOW copy the rest of the project code.
#    This layer changes often (every code edit), so it goes last on purpose.
COPY . .

# 6. Document which port the app listens on (informational only).
EXPOSE 8000

# 7. Command that runs when a container starts from this image.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]