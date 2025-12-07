# 📦 Deployment & Handover Guide

**Project**: GuardianAI - Fraud Detection System
**Maintainer**: Dheeraj Bhaskaruni

---

## 🚀 Deployment Instructions

This project utilizes **Docker** for containerized deployment, ensuring consistency across environments (Development, Staging, Production).

### 1. Prerequisites
Ensure **Docker Desktop** (or Docker Engine) is installed and running on the host machine.

### 2. Configuration
The application requires an OpenAI API key for the Generative AI analysis component.
1.  Navigate to the `guardian_ai` directory.
2.  Create a `.env` file (if not present).
3.  Add your API key:
    ```bash
    OPENAI_API_KEY=sk-proj-YOUR_KEY_HERE
    ```

### 3. Execution
To build and launch the entire stack (API, Database, Dashboard), execute:

```bash
cd guardian_ai
docker-compose up --build
```

### 4. Access Points
-   **Dashboard**: [http://localhost:8501](http://localhost:8501)
-   **API Documentation (Swagger UI)**: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🔧 Troubleshooting
-   **Port Conflicts**: Ensure ports `8000` (API) and `8501` (Dashboard) are available.
-   **Docker Daemon**: Verify Docker is running via `docker info`.
