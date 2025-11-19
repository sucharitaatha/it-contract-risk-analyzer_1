from fastapi import APIRouter, UploadFile, File, HTTPException
from app.api.v1.contracts import process_contract
from app.models.schemas import ContractAnalysisResponse

router = APIRouter()

@router.post("/analyze-contract", response_model=ContractAnalysisResponse)
async def analyze_contract(file: UploadFile = File(...)):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Invalid file type. Only PDF files are accepted.")
    
    analysis_result = await process_contract(file)
    return analysis_result

@router.get("/health")
async def health_check():
    return {"status": "healthy"}