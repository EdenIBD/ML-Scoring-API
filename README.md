# ML Scoring API

API pentru evaluarea riscului aplicatiilor de credit.

## Structura proiectului
app/
├── main.py
├── models.py
├── services/
│ └── scoring_service.py
└── utils/
└── logger.py
Dockerfile
requirements.txt

## Instalare
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Rulare locala
```bash
uvicorn app.main:app --reload
```

## Rulare cu Docker
```bash
docker build -t ml-scoring-api .
docker run -p 8000:8000 ml-scoring-api
```

## Testare
Deschide `http://localhost:8000/docs`

## Exemplu request
```json
{
  "age": 35,
  "income": 8000,
  "loan_amount": 20000,
  "credit_score": 650
}
```

## Exemplu response
```json
{
  "risk_score": 0.21,
  "risk_category": "MEDIUM"
}
```
