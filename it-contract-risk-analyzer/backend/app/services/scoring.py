def calculate_risk_score(analysis_results):
    risk_score = "Low"
    
    if analysis_results.get("termination_clauses") == "absent":
        risk_score = "High"
    elif analysis_results.get("liability_clauses") == "weak":
        risk_score = "Medium"
    
    return risk_score

def score_contract(analysis_results):
    risk_score = calculate_risk_score(analysis_results)
    return {
        "risk_score": risk_score,
        "details": analysis_results
    }