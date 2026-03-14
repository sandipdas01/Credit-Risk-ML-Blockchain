import json
import os
import logging
import sys
sys.path.append(os.path.dirname(__file__))  # Add current dir to path

from dotenv import load_dotenv
load_dotenv('.env.blockchain')

from web3 import Web3
from web3_client import Web3Client  # Absolute import

logger = logging.getLogger(__name__)

class CreditRiskContract:
    def __init__(self, chain: str = 'hardhat'):
        self.client = Web3Client(chain)
        self.w3 = self.client.w3
        
        base_path = os.path.dirname(__file__)
        with open(f"{base_path}/CreditRiskScorer.json") as f:
            contract_json = json.load(f)
            self.abi = contract_json['abi']
        
        with open(f"{base_path}/contract_address.json") as f:
            addr_data = json.load(f)
            self.contract_address = Web3.to_checksum_address(addr_data['address'])
        
        self.contract = self.w3.eth.contract(
            address=self.contract_address, 
            abi=self.abi
        )
        logger.info(f"✅ Contract loaded: {self.contract_address}")
    
    def submit_risk_assessment(self, wallet_address: str, risk_score: int, collateral_wei: int):
        """Submit AI/ML risk score to blockchain"""
        try:
            # HARDCODED Hardhat Account #0 (contract owner) - SAFE for testing
            private_key = "0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80"
            account = self.w3.eth.account.from_key(private_key)
            
            # **FIXED** - Build transaction before signing
            nonce = self.w3.eth.get_transaction_count(account.address)
            txn = self.contract.functions.submitRiskAssessment(
                Web3.to_checksum_address(wallet_address),
                risk_score,
                collateral_wei
            ).build_transaction({
                'from': account.address,
                'nonce': nonce,
                'gas': 300000,
                'gasPrice': self.w3.to_wei(20, 'gwei')
            })
            
            # **CRITICAL FIX** - Web3.py 6.x: raw_transaction (snake_case)
            signed_txn = self.w3.eth.account.sign_transaction(txn, private_key)
            tx_hash = self.w3.eth.send_raw_transaction(signed_txn.raw_transaction)  # FIXED!
            receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
            
            logger.info(f"✅ Tx: {tx_hash.hex()} block: {receipt.blockNumber}")
            return {
                'success': receipt.status == 1,
                'tx_hash': tx_hash.hex(),
                'block': receipt.blockNumber,
                'contract_address': self.contract_address
            }
        except Exception as e:
            logger.error(f"❌ {e}")
            return {'success': False, 'error': str(e)}
    
    def get_risk_assessment(self, wallet_address: str):
        """Get risk assessment from blockchain"""
        try:
            assessment = self.contract.functions.getAssessment(
                Web3.to_checksum_address(wallet_address)
            ).call()
            return {
                'wallet': assessment[0],
                'riskScore': assessment[1],
                'collateralAmount': assessment[2],
                'maxLoanAmount': assessment[3],
                'interestRate': assessment[4],
                'timestamp': assessment[5],
                'isApproved': bool(assessment[6])
            }
        except Exception as e:
            return {'error': str(e)}
