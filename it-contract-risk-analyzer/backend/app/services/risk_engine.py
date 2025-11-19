from typing import List, Dict, Any

class RiskEngine:
    def __init__(self, predefined_risk_clauses: List[str]):
        self.predefined_risk_clauses = predefined_risk_clauses

    def analyze_contract(self, contract_text: str) -> Dict[str, Any]:
        risk_analysis_results = {
            "identified_clauses": [],
            "risk_score": "Low"
        }

        for clause in self.predefined_risk_clauses:
            if clause.lower() in contract_text.lower():
                risk_analysis_results["identified_clauses"].append(clause)
                risk_analysis_results["risk_score"] = self.calculate_risk_score(clause)

        return risk_analysis_results

    def calculate_risk_score(self, clause: str) -> str:
        high_risk_clauses = ["termination", "indemnification", "liability"]
        if any(risk_clause in clause.lower() for risk_clause in high_risk_clauses):
            return "High"
        return "Medium" if "obligation" in clause.lower() else "Low"