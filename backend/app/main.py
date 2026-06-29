from fastapi import FastAPI
from backend.app.routes.llm import router
from dotenv import load_dotenv

load_dotenv()
app = FastAPI(
    description="FastAPI LLM Backend",
    version="0.1.0",
)

app.include_router(router)

@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI LLM Backend. Access API docs at /docs"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

