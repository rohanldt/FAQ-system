from fastapi import APIRouter, HTTPException
from app.models.schema import QuestionRequest
from app.services.chroma_service import ChromaService
from app.services.gemini_service import GeminiService

router = APIRouter(prefix="/api", tags=["FAQ"])

chroma = ChromaService()
gemini = GeminiService()

@router.post("/ask-faq")
def ask_faq(req: QuestionRequest):
    try:
        context = chroma.get_relevant_context(req.question)
        answer = gemini.generate_answer(context, req.question)
        return {"question": req.question, "answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
