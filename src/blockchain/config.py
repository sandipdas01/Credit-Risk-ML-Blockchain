import os
from dotenv import load_dotenv
from dataclasses import dataclass

load_dotenv('.env.blockchain')

@dataclass
class BlockchainConfig:
    chain_name: str
    rpc_url: str
    chain_id: int
    block_explorer: str
    native_currency: str

CHAINS = {
    'ethereum': BlockchainConfig(
        chain_name='Ethereum Mainnet',
        rpc_url=os.getenv('ETH_RPC_URL'),
        chain_id=1,
        block_explorer='https://etherscan.io',
        native_currency='ETH'
    ),
    'polygon': BlockchainConfig(
        chain_name='Polygon Mainnet',
        rpc_url=os.getenv('POLYGON_RPC_URL'),
        chain_id=137,
        block_explorer='https://polygonscan.com',
        native_currency='MATIC'
    ),
    'base': BlockchainConfig(
        chain_name='Base Mainnet',
        rpc_url=os.getenv('BASE_RPC_URL'),
        chain_id=8453,
        block_explorer='https://basescan.org',
        native_currency='ETH'
    ),
    'avalanche': BlockchainConfig(
        chain_name='Avalanche C-Chain',
        rpc_url=os.getenv('AVALANCHE_RPC_URL'),
        chain_id=43114,
        block_explorer='https://snowtrace.io',
        native_currency='AVAX'
    ),
    'hardhat': BlockchainConfig(
        chain_name='Hardhat Local',
        rpc_url=os.getenv('HARDHAT_RPC_URL', 'http://127.0.0.1:8545'),
        chain_id=31337,
        block_explorer='Local',
        native_currency='ETH'
),

}