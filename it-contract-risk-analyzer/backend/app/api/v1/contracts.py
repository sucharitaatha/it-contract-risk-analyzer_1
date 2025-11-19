from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import Dict
from app.services.pdf_extractor import extract_pdf_text
from app.services.risk_engine import analyze_risk

router = APIRouter()

@router.post("/upload/")
async def upload_contract(file: UploadFile = File(...)) -> Dict[str, str]:
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Invalid file type. Only PDF files are accepted.")
    
    try:
        content = await file.read()
        pdf_text = extract_pdf_text(content)
        risk_analysis = analyze_risk(pdf_text)
        return {"filename": file.filename, "risk_analysis": risk_analysis}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))