from pydantic import BaseModel
from typing import List, Optional

class Party(BaseModel):
    name: str
    role: str

class ContractAnalysisResult(BaseModel):
    parties: List[Party]
    effective_dates: List[str]
    obligations: List[str]
    payment_terms: List[str]
    termination_clauses: List[str]
    liability_clauses: List[str]
    indemnification_clauses: List[str]
    fees: List[str]
    risk_score: str

class ContractUploadRequest(BaseModel):
    file: str

class ContractUploadResponse(BaseModel):
    message: str
    analysis: Optional[ContractAnalysisResult] = None

class ChatbotInquiry(BaseModel):
    question: str

class ChatbotResponse(BaseModel):
    answer: str