#Importing pydantic BaseModel si Field for valdating input
from pydantic import BaseModel, Field
#classes - LoanRequest, RiskResponse
class LoanRequest(BaseModel): 
    age : int = Field(ge=18, le=77) #appropriate age - between 18 si 77
    income: int = Field(ge=1000, le=50000) #appropriate income - between $1000 si $50k 
    loan_amount: int = Field(ge= 1000, le=500000) #loan amount - between $1000 si $500k
    credit_score: int = Field(ge=300, le=850) #credit score - between 300 si 850

class RiskResponse(BaseModel):
    risk_score: float 
    risk_category: str
