# Deployment Guide - Railway CLI

This guide explains how to deploy this FastAPI backend to [Railway](https://railway.app) using the Railway Command Line Interface (CLI).

---

## Prerequisites

1. A Railway account.
2. The Railway CLI installed on your machine.
   * **Linux/macOS**:
     ```bash
     curl -fsSL https://railway.app/install.sh | sh
     ```
   * **npm**:
     ```bash
     npm install -g @railway/cli
     ```
3. A logged-in session in the CLI:
   ```bash
   railway login
   ```

---

## Deployment Steps

### 1. Initialize or Link a Railway Project

Navigate to the project root directory and initialize a new Railway project:

```bash
railway init
```
*Follow the interactive prompt to name your project.*

Alternatively, if you already have a project created on the Railway dashboard, link to it:
```bash
railway link
```

### 2. Configure the Start Command

Railway uses **Nixpacks** to automatically detect and build your Python application using `pyproject.toml` and `uv.lock`.

Since our application entry point is located in `backend/app/main.py`, you need to instruct Railway how to run the server.

Create a `railway.toml` file in the root of the project to specify the start command:

```toml
[build]
builder = "NIXPACKS"

[deploy]
startCommand = "uv run uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT"
```

### 3. Set Up Environment Variables

Your FastAPI project relies on environment variables (like `GEMINI_API_KEY`). You can set them using the Railway CLI:

```bash
railway variables set GEMINI_API_KEY="your_api_key_here"
```

Alternatively, you can upload them from your local `.env` file:
```bash
railway variables set $(cat .env | xargs)
```

### 4. Deploy the Project

Trigger a manual deployment of the current local directory:

```bash
railway up
```

Once the upload and build complete, Railway will output a URL for your live service.

---

## Verifying Deployment

Verify that your application is live by querying the health endpoint at the generated Railway domain (e.g., `https://your-service-name.up.railway.app/api/v1/health`):

```bash
curl https://your-service-name.up.railway.app/api/v1/health
```

Expected Response:
```json
{"status": "ok", "message": "Backend is running smoothly"}
```
