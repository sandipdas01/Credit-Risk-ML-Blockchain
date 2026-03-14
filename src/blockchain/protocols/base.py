"""
Base class for DeFi protocol connectors
"""
from abc import ABC, abstractmethod
from typing import Dict, List

class ProtocolConnector(ABC):
    """Base class for DeFi protocol interactions"""
    
    def __init__(self, w3_client):
        self.w3_client = w3_client
        self.w3 = w3_client.w3
    
    @abstractmethod
    def analyze_wallet(self, wallet_address: str) -> Dict:
        """Analyze wallet interaction with protocol"""
        pass