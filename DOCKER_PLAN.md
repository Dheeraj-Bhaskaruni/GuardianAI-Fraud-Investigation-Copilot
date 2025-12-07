# Dockerization Plan

## Goal
Containerize the entire GuardianAI stack so it can be deployed anywhere with `docker-compose up`.

## Architecture
We will use 3 services:

1.  **`api`**: The FastAPI backend.
    -   Builds from `Dockerfile`.
    -   Exposes port 8000.
    -   Depends on `qdrant`.
    -   Environment variables: `QDRANT_HOST=qdrant`, `QDRANT_PORT=6333`.

2.  **`dashboard`**: The Streamlit frontend.
    -   Builds from `Dockerfile` (multi-stage or same image with different command).
    -   Exposes port 8501.
    -   Depends on `api`.
    -   Environment variable: `API_URL=http://api:8000/predict`.

3.  **`qdrant`**: The Vector Database.
    -   Uses official image `qdrant/qdrant`.
    -   Exposes port 6333.
    -   Persists data to a volume.

## Steps
1.  **Update `Dockerfile`**: Ensure it installs all dependencies and copies source code correctly.
2.  **Create `docker-compose.yml`**: Define the services and networks.
3.  **Update Config**: Ensure `config.yaml` or code can read environment variables for hostnames (so `localhost` becomes `qdrant` inside Docker).
