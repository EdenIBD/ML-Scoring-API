#Importarea claselor din fisierul models.py
from app.models import LoanRequest, RiskResponse
def calculate_risk(data: LoanRequest) -> RiskResponse:
    loan_to_income = data.loan_amount/data.income #loan amount/income ratio
    credit_score_normalized = 1 - (data.credit_score - 300)/550
    income_normalized = 1 - (data.income - 1000)/49000
    age_normalized = 1 - (data.age-18)/59
    loan_to_income_normalized = min((loan_to_income - 0.5)/49.5, 1) #clamping in case loan_to_income ratio > 1, risk category = 'HIGH' regardless
    risk_score = 0.15*age_normalized + 0.20*income_normalized + 0.30*loan_to_income_normalized + 0.35 *credit_score_normalized

    if risk_score < 0.3:
        return RiskResponse(risk_score = round(risk_score, 2), risk_category="LOW")
    elif risk_score < 0.7:
        return RiskResponse(risk_score = round(risk_score, 2), risk_category="MEDIUM")
    else:
        return RiskResponse(risk_score = round(risk_score, 2), risk_category="HIGH")