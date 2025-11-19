import pytest
from app.services.risk_engine import analyze_contract

def test_analyze_contract_valid():
    contract_text = """
    This contract is made between Company A and Company B.
    Effective date: January 1, 2023.
    Company A agrees to provide services to Company B for a fee of $10,000.
    Either party may terminate this agreement with 30 days' notice.
    Company A is liable for damages up to $5,000.
    """
    expected_output = {
        "parties": ["Company A", "Company B"],
        "effective_date": "January 1, 2023",
        "obligations": {
            "Company A": "Provide services to Company B",
            "Company B": "Pay a fee of $10,000"
        },
        "payment_terms": "$10,000",
        "termination_clauses": "Either party may terminate this agreement with 30 days' notice.",
        "liability_clauses": "Company A is liable for damages up to $5,000.",
        "indemnification_clauses": None,
        "fees": "$10,000",
        "risk_score": "Medium"
    }

    result = analyze_contract(contract_text)
    assert result == expected_output

def test_analyze_contract_missing_parties():
    contract_text = """
    This contract is made for services.
    Effective date: January 1, 2023.
    """
    expected_output = {
        "parties": None,
        "effective_date": "January 1, 2023",
        "obligations": None,
        "payment_terms": None,
        "termination_clauses": None,
        "liability_clauses": None,
        "indemnification_clauses": None,
        "fees": None,
        "risk_score": "High"
    }

    result = analyze_contract(contract_text)
    assert result == expected_output

def test_analyze_contract_invalid_format():
    contract_text = "Invalid contract format."
    expected_output = {
        "parties": None,
        "effective_date": None,
        "obligations": None,
        "payment_terms": None,
        "termination_clauses": None,
        "liability_clauses": None,
        "indemnification_clauses": None,
        "fees": None,
        "risk_score": "High"
    }

    result = analyze_contract(contract_text)
    assert result == expected_output