"""
Multi-chain Web3 Client
Supports: Ethereum, Polygon, Base, Avalanche
"""
from web3 import Web3
import logging
from typing import Dict, Optional
import config
CHAINS = config.CHAINS

logger = logging.getLogger(__name__)

class Web3Client:
    """Web3 client for blockchain interactions"""
    
    def __init__(self, chain: str = 'ethereum'):
        """
        Initialize Web3 client for specified chain
        
        Args:
            chain: Chain name ('ethereum', 'polygon', 'base', 'avalanche')
        
        Raises:
            ConnectionError: If unable to connect to RPC endpoint
        """
        if chain not in CHAINS:
            raise ValueError(f"Unsupported chain: {chain}")
        
        self.config = CHAINS[chain]
        self.w3 = Web3(Web3.HTTPProvider(self.config.rpc_url))
        
        if not self.w3.is_connected():
            raise ConnectionError(
                f"Failed to connect to {self.config.chain_name}. "
                f"Check RPC URL and API key in .env.blockchain"
            )
        
        logger.info(f"✅ Connected to {self.config.chain_name}")
    
    def get_wallet_balance(self, wallet_address: str) -> Dict:
        """Get native currency balance for wallet"""
        try:
            address = Web3.to_checksum_address(wallet_address)
            balance_wei = self.w3.eth.get_balance(address)
            balance_eth = self.w3.from_wei(balance_wei, 'ether')
            
            return {
                'address': wallet_address,
                'balance': float(balance_eth),
                'balance_wei': int(balance_wei),
                'currency': self.config.native_currency,
                'chain': self.config.chain_name
            }
        except Exception as e:
            logger.error(f"Error getting balance for {wallet_address}: {e}")
            raise
    
    def get_transaction_count(self, wallet_address: str) -> int:
        """Get transaction count (account nonce)"""
        try:
            address = Web3.to_checksum_address(wallet_address)
            return self.w3.eth.get_transaction_count(address)
        except Exception as e:
            logger.error(f"Error getting transaction count: {e}")
            raise
    
    def get_gas_price(self) -> Dict:
        """Get current gas prices"""
        try:
            gas_price_wei = self.w3.eth.gas_price
            gas_price_gwei = self.w3.from_wei(gas_price_wei, 'gwei')
            
            return {
                'gas_price_gwei': float(gas_price_gwei),
                'gas_price_wei': int(gas_price_wei),
                'chain': self.config.chain_name
            }
        except Exception as e:
            logger.error(f"Error getting gas price: {e}")
            raise
    
    def get_block_number(self) -> int:
        """Get current block number"""
        try:
            return self.w3.eth.block_number
        except Exception as e:
            logger.error(f"Error getting block number: {e}")
            raise
    
    def verify_address(self, address: str) -> bool:
        """Verify if address is valid Ethereum address"""
        try:
            Web3.to_checksum_address(address)
            return True
        except:
            return False

if __name__ == '__main__':
    # Test connection to each chain
    for chain_name in ['ethereum', 'polygon', 'base', 'avalanche']:
        try:
            client = Web3Client(chain=chain_name)
            block = client.get_block_number()
            print(f"✅ {chain_name.upper()}: Block {block}")
        except Exception as e:
            print(f"❌ {chain_name.upper()}: {e}")