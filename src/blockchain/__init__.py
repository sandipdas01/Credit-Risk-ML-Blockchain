# src/blockchain/__init__.py
from .web3_client import Web3Client
from .config import BlockchainConfig, CHAINS  # Import from config.py instead
__all__ = ['Web3Client', 'BlockchainConfig', 'CHAINS']