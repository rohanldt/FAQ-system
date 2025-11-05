from fastapi import FastAPI
from app.routers import faq_router
import app.config  # ensures Gemini API is configured

app = FastAPI(title="Clinic FAQ System (Gemini + RAG)")
app.include_router(faq_router.router)

@app.get("/")
def root():
    return {"message": "Welcome to the Clinic FAQ System API"}
