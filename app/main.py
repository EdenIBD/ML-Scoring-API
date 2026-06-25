from fastapi import FastAPI
from app.models import LoanRequest, RiskResponse
from app.services.scoring_service import calculate_risk
from config import LOG_LEVEL, LOG_FILE, APP_PORT
from app.utils.logger import logger
app = FastAPI()

@app.post("/predict")
def risk_assesment(data: LoanRequest):
    logger.info(f"Request received:\nage: {data.age},\nincome: {data.income},\ncredit score: {data.credit_score},\nloan amount: {data.loan_amount}")
    return calculate_risk(data)
    
    

