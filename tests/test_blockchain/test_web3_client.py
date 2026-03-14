"""
Unit tests for Web3Client
"""
import pytest
from src.blockchain.web3_client import Web3Client

class TestWeb3Client:
    
    def test_ethereum_connection(self):
        """Test connection to Ethereum"""
        client = Web3Client(chain='ethereum')
        assert client.w3.is_connected()
        assert client.config.chain_id == 1
    
    def test_polygon_connection(self):
        """Test connection to Polygon"""
        client = Web3Client(chain='polygon')
        assert client.w3.is_connected()
        assert client.config.chain_id == 137
    
    def test_block_number(self):
        """Test retrieving current block"""
        client = Web3Client(chain='ethereum')
        block = client.get_block_number()
        assert block > 0
        assert isinstance(block, int)
    
    def test_gas_price(self):
        """Test getting current gas price"""
        client = Web3Client(chain='ethereum')
        gas = client.get_gas_price()
        assert 'gas_price_gwei' in gas
        assert gas['gas_price_gwei'] > 0
    
    def test_wallet_balance(self):
        """Test getting wallet balance for known address"""
        client = Web3Client(chain='ethereum')
        # Using a known address (Vitalik)
        balance = client.get_wallet_balance('0xd8dA6BF26964aF9D7eEd9e03E53415D37AA96045')
        assert 'balance' in balance
        assert 'currency' in balance
        assert balance['currency'] == 'ETH'
    
    def test_invalid_chain(self):
        """Test invalid chain name"""
        with pytest.raises(ValueError):
            Web3Client(chain='invalid')
    
    def test_verify_address(self):
        """Test address verification"""
        client = Web3Client(chain='ethereum')
        assert client.verify_address('0xd8dA6BF26964aF9D7eEd9e03E53415D37AA96045')
        assert not client.verify_address('0xinvalid')

if __name__ == '__main__':
    pytest.main([__file__, '-v'])