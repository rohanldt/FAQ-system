# 🏥 Clinic FAQ System (FastAPI + Gemini RAG)

A conversational FAQ system using FastAPI, ChromaDB, and Google Gemini.

## 🚀 Run Locally
```bash
# Create virtual env
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Export Gemini key
export GEMINI_API_KEY="your_api_key_here"

# Run server
uvicorn app.main:app --reload
