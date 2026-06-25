#importare pydantic BaseModel si Field pentru conditiile de validare
from pydantic import BaseModel, Field
#clasele vor fi LoanRequest si RiskResponse
class LoanRequest(BaseModel): 
    age : int = Field(ge=18, le=77) #varsta acceptabila - intre 18 si 77
    income: int = Field(ge=1000, le=50000) #venit acceptabil - intre $1000 si $50k 
    loan_amount: int = Field(ge= 1000, le=500000) #suma de imprumut - intre $1000 si $500k
    credit_score: int = Field(ge=300, le=850) #credit score - intre 300 si 850

class RiskResponse(BaseModel):
    risk_score: float 
    risk_category: str
