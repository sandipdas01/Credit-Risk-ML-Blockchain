# Credit Risk ML + Blockchain Pipeline

> End-to-end credit risk assessment system: **RandomForest ML model** trained on UCI German Credit dataset → risk scores submitted to **Ethereum smart contract** → results exported to CSV with transaction hashes.

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Hardhat](https://img.shields.io/badge/Hardhat-Ethereum-yellow.svg)](https://hardhat.org/)
[![Web3.py](https://img.shields.io/badge/Web3.py-6.x-green.svg)](https://web3py.readthedocs.io/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-RandomForest-orange.svg)](https://scikit-learn.org/)

---

## Architecture

```
UCI German Credit Dataset (1000 customers, 20 features)
            │
            ▼
  RandomForestClassifier (200 estimators)
  LabelEncoder for categorical features
  Train/Test Split (80/20)
  Accuracy: ~79%
            │
            ▼ risk_score (0–100)
  CreditRiskScorer.sol (Solidity Smart Contract)
  ├── submitRiskAssessment(wallet, score, collateral)
  ├── computes maxLoanAmount & interestRate on-chain
  └── stores immutable record on Ethereum
            │
            ▼
  credit_assessments.csv  (risk, approval, loan, rate, tx_hash)
```

---

## Key Features

- **ML Pipeline**: RandomForestClassifier trained on real UCI German Credit data (1000 customers, 20 features) with categorical encoding via `LabelEncoder`
- **Blockchain Integration**: Web3.py 6.x automatically signs and submits ML risk scores to a Solidity smart contract on a local Hardhat Ethereum node
- **On-chain Loan Terms**: Smart contract computes `maxLoanAmount` and `interestRate` from the ML risk score — no manual intervention
- **Auditable Records**: Every assessment is permanently recorded on-chain with a transaction hash, providing an immutable audit trail
- **CSV Export**: Full portfolio results exported to `credit_assessments.csv` with risk scores, approvals, loan amounts, rates, and tx hashes

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| ML Model | scikit-learn RandomForestClassifier |
| Dataset | UCI German Credit (Statlog), 1000 samples, 20 features |
| Blockchain | Ethereum (local Hardhat node) |
| Smart Contract | Solidity (`CreditRiskScorer.sol`) |
| Web3 Client | Web3.py 6.x |
| Language | Python 3.11 |

---

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- Git

### 1. Clone the repo

```bash
git clone https://github.com/sandipdas01/Credit-Risk-ML-Blockchain.git
cd Credit-Risk-ML-Blockchain
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Start local Hardhat Ethereum node

```bash
cd hardhat_contracts
npm install
npx hardhat node
```

### 4. Deploy the smart contract (new terminal)

```bash
cd hardhat_contracts
npx hardhat run scripts/deploy.js --network localhost
```

### 5. Run the full ML + Blockchain pipeline

```bash
cd ..
python ml_pipeline.py
```

**Expected output:**
```
Production ML | German Credit Dataset | ~79% accuracy
================================================================================
PRODUCTION PIPELINE - 78.5% German Credit Accuracy
================================================================================
Prime Corporate    Risk:  12.3  LOW     Contract: True   Bank: True
                   Max Loan: 4.50 ETH   Rate:  8.2%
                   Tx: 0x3f8a...

Retail High Risk   Risk:  78.1  HIGH    Contract: False  Bank: False
                   Max Loan: 0.50 ETH   Rate: 18.5%
                   Tx: 0x9c2b...

SME Medium Risk    Risk:  44.7  MEDIUM  Contract: True   Bank: True
                   Max Loan: 2.10 ETH   Rate: 12.3%
                   Tx: 0x1d7e...

Portfolio → credit_assessments.csv exported
```

---

## Project Structure

```
Credit-Risk-ML-Blockchain/
├── ml_pipeline.py                  # ML training + blockchain orchestration
├── credit_risk_contract.py         # Web3.py wrapper for smart contract
├── credit_data.csv                 # German Credit dataset (local cache)
├── requirements.txt                # Python dependencies
├── .gitignore
└── hardhat_contracts/
    ├── contracts/
    │   └── CreditRiskScorer.sol    # Solidity smart contract
    ├── artifacts/                  # Compiled contract ABI + bytecode
    ├── hardhat.config.js           # Hardhat configuration
    └── package.json
```

---

## How It Works

### 1. ML Risk Scoring (`ml_pipeline.py`)
- Loads UCI German Credit dataset (1000 real bank customers)
- Trains `RandomForestClassifier` with 200 estimators
- `assess_client()` returns a **risk score 0–100** via `predict_proba()`

### 2. Smart Contract (`CreditRiskScorer.sol`)
- `submitRiskAssessment(wallet, score, collateral)` — stores assessment on-chain
- Automatically computes:
  - `maxLoanAmount` = based on risk score and collateral
  - `interestRate` = derived from risk category (LOW/MEDIUM/HIGH)
- `getAssessment(wallet)` — read assessment back from chain

### 3. Web3.py Client (`credit_risk_contract.py`)
- Connects to local Hardhat node via RPC
- Signs transactions with Hardhat test account private key
- Returns tx hash, block number, and contract address for each assessment

---

## Results

| Client Type | Risk Score | Category | Approved | Max Loan | Interest Rate |
|-------------|-----------|----------|----------|----------|---------------|
| Prime Corporate | ~12 | LOW | ✅ Yes | ~4.5 ETH | ~8% |
| SME Medium Risk | ~45 | MEDIUM | ✅ Yes | ~2.1 ETH | ~12% |
| Retail High Risk | ~78 | HIGH | ❌ No | ~0.5 ETH | ~18% |

---

## Why This Matters

Most credit-risk ML projects stop at the notebook. Most blockchain-credit projects are protocol designs without real ML. This project does **both** — a trained ML model automatically submits risk decisions to a smart contract, which computes loan terms and stores an immutable record. This is the architecture described in DeFi lending research but rarely implemented end-to-end in a public repo.

---

## Further Work

- Add ANN / LSTM deep learning models for comparison
- Deploy on Ethereum testnet (Sepolia) instead of local Hardhat node
- Build a FastAPI endpoint to expose `assess_client()` as a REST API
- Add SHAP explainability for model predictions
- Integrate with a frontend (React + MetaMask)

---

## Author

**Sandip Das**  
GitHub: [@sandipdas01](https://github.com/sandipdas01)

---

## License

MIT License — free to use, modify, and distribute.
