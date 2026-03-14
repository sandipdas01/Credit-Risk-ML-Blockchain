from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
import joblib
import pandas as pd

# Load model at startup (outside endpoint function)
model = joblib.load("models/xgboost_model.pkl")
print("✅ XGBoost model loaded")

app = FastAPI(title="Credit Risk Scorer v3.0")

# Request Schema
class HybridRiskRequest(BaseModel):
    income: float
    credit_score: float
    debt_to_income: float
    employment_months: float
    loan_amount: float
    account_age: float
    wallet_address: str
    blockchain_chain: str = "ethereum"

@app.post("/api/v3/hybrid-risk-assessment")
async def hybrid_risk_assessment(request: HybridRiskRequest):
    
    # Step 1: Traditional ML Score (XGBoost placeholder)
    traditional_score = _calculate_traditional_score(request)
    
    # Step 2: On-Chain Score (Wallet Analyzer placeholder)
    onchain_score = _calculate_onchain_score(request.wallet_address)
    
    # Step 3: Hybrid Formula (70% traditional + 30% on-chain)
    hybrid_score = (traditional_score * 0.70) + (onchain_score * 0.30)
    
    # Step 4: Decision
    approved = hybrid_score < 60
    
    return {
    "wallet_address": request.wallet_address,
    "traditional_score": float(traditional_score),
    "onchain_risk_score": float(onchain_score),
    "hybrid_score": float(round(hybrid_score, 2)),
    "hybrid_decision": "APPROVED" if approved else "REJECTED",
    "ltv_ratio": float(0.30),
    "collateral_value_usd": float(50000.0),
    "chain": request.blockchain_chain
 }


def _calculate_traditional_score(req) -> float:
    """Real XGBoost prediction — UCI Credit Card Default model"""
    X = pd.DataFrame([{
        'X1': req.income,
        'X5': req.account_age,
        'X6': 0,
        'X7': 0,
        'X12': req.loan_amount,
        'X18': req.loan_amount * 0.1,
        'X19': req.loan_amount * 0.1,
    }])
    prob = model.predict_proba(X)[0][1]
    return float(round(float(prob) * 100, 2))  # ← force Python native float


def _calculate_onchain_score(wallet_address: str) -> float:
    """Placeholder — replace with WalletAnalyzer later"""
    return 45.0  # Simulated safe score

@app.get("/health")
def health():
    return {"status": "ok", "version": "3.0"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
