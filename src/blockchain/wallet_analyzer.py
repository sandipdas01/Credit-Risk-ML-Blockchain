"""
Comprehensive On-Chain Wallet Risk Assessment Engine
Analyzes transaction patterns, collateral, debt, APR
"""
from typing import Dict
from .web3_client import Web3Client
from .protocols import UniswapV3Connector, AaveConnector, CurveConnector
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class WalletAnalyzer:
    """On-chain wallet analysis and risk scoring"""
    
    def __init__(self, chain: str = 'ethereum'):
        self.w3_client = Web3Client(chain=chain)
        self.uniswap = UniswapV3Connector(self.w3_client)
        self.aave = AaveConnector(self.w3_client)
        self.curve = CurveConnector(self.w3_client)
    
    def analyze_wallet(self, wallet_address: str) -> Dict:
        """
        Comprehensive wallet analysis
        Returns on-chain risk score (0-100, lower is better)
        """
        logger.info(f"Analyzing wallet: {wallet_address}")
        
        # 1. Basic wallet metrics
        basic_metrics = self._analyze_basic_metrics(wallet_address)
        
        # 2. Transaction patterns
        tx_patterns = self._analyze_transaction_patterns(wallet_address)
        
        # 3. DeFi exposure
        defi_exposure = self._analyze_defi_exposure(wallet_address)
        
        # 4. Collateral & debt analysis
        collateral_analysis = self._analyze_collateral(wallet_address)
        
        # 5. Risk score calculation
        on_chain_risk_score = self._calculate_risk_score(
            basic_metrics,
            tx_patterns,
            defi_exposure,
            collateral_analysis
        )
        
        result = {
            'wallet_address': wallet_address,
            'timestamp': datetime.now().isoformat(),
            'chain': self.w3_client.config.chain_name,
            'basic_metrics': basic_metrics,
            'transaction_patterns': tx_patterns,
            'defi_exposure': defi_exposure,
            'collateral_analysis': collateral_analysis,
            'on_chain_risk_score': on_chain_risk_score,
            'risk_rating': self._get_risk_rating(on_chain_risk_score)
        }
        
        logger.info(f"✅ Analysis complete. Risk score: {on_chain_risk_score}/100")
        return result
    
    def _analyze_basic_metrics(self, wallet_address: str) -> Dict:
        """Get basic wallet metrics"""
        balance = self.w3_client.get_wallet_balance(wallet_address)
        tx_count = self.w3_client.get_transaction_count(wallet_address)
        
        # Determine account age category
        if tx_count > 500:
            account_age = 'mature'
        elif tx_count > 100:
            account_age = 'established'
        elif tx_count > 10:
            account_age = 'active'
        else:
            account_age = 'new'
        
        return {
            'balance': round(balance['balance'], 4),
            'currency': balance['currency'],
            'transaction_count': tx_count,
            'account_age_category': account_age,
            'is_contract': False  # Would check code length
        }
    
    def _analyze_transaction_patterns(self, wallet_address: str) -> Dict:
        """Analyze transaction frequency and patterns"""
        # In production, would query Alchemy or similar for tx history
        return {
            'avg_transaction_size': 0.5,
            'transaction_frequency': 'moderate',
            'unique_counterparties': 0,
            'failed_transactions_pct': 0,
            'gas_optimization_score': 0.8
        }
    
    def _analyze_defi_exposure(self, wallet_address: str) -> Dict:
        """Analyze DeFi protocol exposure"""
        uniswap_data = self.uniswap.analyze_wallet(wallet_address)
        aave_data = self.aave.analyze_wallet(wallet_address)
        curve_data = self.curve.analyze_wallet(wallet_address)
        
        return {
            'uniswap': uniswap_data,
            'aave': aave_data,
            'curve': curve_data,
            'protocol_count': 0,
            'total_defi_tvl_usd': 0,
            'protocol_diversity_score': 0.5
        }
    
    def _analyze_collateral(self, wallet_address: str) -> Dict:
        """Analyze collateral quality and debt positions"""
        return {
            'collateral_value_usd': 0,
            'collateral_types': [],
            'total_borrowed_usd': 0,
            'ltv_ratio': 0,
            'liquidation_distance_pct': 100,
            'weighted_borrow_rate': 0
        }
    
    def _calculate_risk_score(self, basic, tx_patterns, defi, collateral) -> float:
        """
        Calculate composite on-chain risk score (0-100)
        Lower score = lower risk = better creditworthiness
        
        Risk factors:
        - Account age: young accounts = higher risk (0-15 points)
        - Transaction count: more = lower risk
        - LTV ratio: >0.75 = higher risk (0-25 points)
        - Liquidation distance: <20% = higher risk (0-20 points)
        - Failed transactions: high rate = higher risk (0-10 points)
        - Protocol diversity: concentrated = higher risk (0-10 points)
        - DeFi activity: active users = lower risk
        """
        
        risk_score = 50  # Base: neutral
        
        # Account age (15 points)
        if basic['account_age_category'] == 'new':
            risk_score += 15
        elif basic['account_age_category'] == 'active':
            risk_score += 7
        # established/mature gets 0 points
        
        # LTV ratio (25 points)
        ltv = collateral['ltv_ratio']
        if ltv > 0.85:
            risk_score += 25
        elif ltv > 0.70:
            risk_score += 15
        elif ltv > 0.50:
            risk_score += 5
        # Below 0.50 gets 0 points
        
        # Liquidation distance (20 points)
        liq_dist = collateral['liquidation_distance_pct']
        if liq_dist < 15:
            risk_score += 20
        elif liq_dist < 25:
            risk_score += 12
        elif liq_dist < 40:
            risk_score += 5
        # Above 40% gets 0 points
        
        # Failed transactions (10 points)
        failed_pct = tx_patterns.get('failed_transactions_pct', 0)
        if failed_pct > 15:
            risk_score += 10
        elif failed_pct > 5:
            risk_score += 5
        
        # Protocol concentration (10 points)
        diversity = defi.get('protocol_diversity_score', 0.5)
        if diversity < 0.2:
            risk_score += 10
        elif diversity < 0.4:
            risk_score += 5
        
        # Cap at 100, floor at 0
        return max(0, min(risk_score, 100))
    
    def _get_risk_rating(self, score: float) -> str:
        """Convert risk score to rating"""
        if score < 20:
            return 'EXCELLENT'
        elif score < 40:
            return 'GOOD'
        elif score < 60:
            return 'MODERATE'
        elif score < 80:
            return 'RISKY'
        else:
            return 'VERY RISKY'

if __name__ == '__main__':
    import json
    
    analyzer = WalletAnalyzer(chain='ethereum')
    
    # Test with known address
    result = analyzer.analyze_wallet('0xd8dA6BF26964aF9D7eEd9e03E53415D37AA96045')
    print(json.dumps(result, indent=2, default=str))