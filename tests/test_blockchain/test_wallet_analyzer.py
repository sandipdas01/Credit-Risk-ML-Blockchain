"""
Tests for WalletAnalyzer
"""
import pytest
from src.blockchain.wallet_analyzer import WalletAnalyzer

class TestWalletAnalyzer:
    
    @pytest.fixture
    def analyzer(self):
        return WalletAnalyzer(chain='ethereum')
    
    def test_analyze_wallet_returns_dict(self, analyzer):
        """Test that analyze_wallet returns correct structure"""
        result = analyzer.analyze_wallet('0xd8dA6BF26964aF9D7eEd9e03E53415D37AA96045')
        
        assert isinstance(result, dict)
        assert 'wallet_address' in result
        assert 'on_chain_risk_score' in result
        assert 'risk_rating' in result
        assert 'chain' in result
    
    def test_risk_score_range(self, analyzer):
        """Test that risk score is between 0-100"""
        result = analyzer.analyze_wallet('0xd8dA6BF26964aF9D7eEd9e03E53415D37AA96045')
        score = result['on_chain_risk_score']
        assert 0 <= score <= 100
    
    def test_risk_rating_valid(self, analyzer):
        """Test that risk rating is one of valid values"""
        result = analyzer.analyze_wallet('0xd8dA6BF26964aF9D7eEd9e03E53415D37AA96045')
        rating = result['risk_rating']
        valid_ratings = ['EXCELLENT', 'GOOD', 'MODERATE', 'RISKY', 'VERY RISKY']
        assert rating in valid_ratings
    
    def test_basic_metrics_present(self, analyzer):
        """Test that basic metrics are calculated"""
        result = analyzer.analyze_wallet('0xd8dA6BF26964aF9D7eEd9e03E53415D37AA96045')
        basic = result['basic_metrics']
        
        assert 'balance' in basic
        assert 'transaction_count' in basic
        assert 'account_age_category' in basic
    
    def test_multiple_chains(self):
        """Test analyzer works for multiple chains"""
        for chain in ['ethereum', 'polygon']:
            analyzer = WalletAnalyzer(chain=chain)
            result = analyzer.analyze_wallet('0xd8dA6BF26964aF9D7eEd9e03E53415D37AA96045')
            assert result['chain'] in ['Ethereum Mainnet', 'Polygon Mainnet']

if __name__ == '__main__':
    pytest.main([__file__, '-v'])