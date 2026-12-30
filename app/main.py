# Imports the FastAPI class to create a backend application.
from fastapi import FastAPI
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Create application instance 
# title — Name of the API.          description — Purpose of the API.
# version — Application version.    app — FastAPI application object.
app = FastAPI(
    title="Enterprise RAG Platform",
    description="Document Intelligence and RAG System",
    version="1.0.0"
)

@app.get("/")       # This decorator creates a GET API endpoint at the root URL.
def home():         # When someone opens the root URL, the home() function executes.
    return {
        "message": "Welcome to Enterprise RAG Platform"
    }               # FastAPI automatically converts the Python dictionary into a JSON response.

# This endpoint will help us check whether the backend is running.
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }