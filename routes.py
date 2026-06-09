from fastapi import APIRouter, UploadFile, File
from app.utils.parser import extract_text
from app.rag.pipeline import run_rag

router = APIRouter()   # ✅ THIS LINE WAS MISSING

@router.post("/analyze")
async def analyze_resume(file: UploadFile = File(...)):
    try:
        text = extract_text(file)

        if not text:
            return {"error": "Could not read file"}

        result = run_rag(text)

        return {
            "analysis": result
        }

    except Exception as e:
        return {"error": str(e)}