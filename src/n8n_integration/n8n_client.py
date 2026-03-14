"""
n8n Workflow Orchestration Client
Trigger and manage n8n workflows from Python
"""
import requests
import logging
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

class N8nClient:
    """Client for interacting with n8n workflows"""
    
    def __init__(self, base_url: str = "http://localhost:5678", api_key: Optional[str] = None):
        self.base_url = base_url
        self.headers = {"Content-Type": "application/json"}
        if api_key:
            self.headers["X-N8N-API-KEY"] = api_key
    
    def trigger_workflow(self, workflow_id: str, data: Dict) -> Dict:
        """Trigger workflow with data"""
        response = requests.post(
            f"{self.base_url}/webhook/{workflow_id}",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        logger.info(f"Triggered workflow {workflow_id}: {response.status_code}")
        return response.json()
    
    def get_workflows(self) -> List[Dict]:
        """Get all workflows"""
        response = requests.get(
            f"{self.base_url}/api/v1/workflows",
            headers=self.headers
        )
        return response.json()
    
    def get_executions(self, workflow_id: str, limit: int = 50) -> List[Dict]:
        """Get workflow executions"""
        response = requests.get(
            f"{self.base_url}/api/v1/workflows/{workflow_id}/executions?limit={limit}",
            headers=self.headers
        )
        return response.json()


if __name__ == "__main__":
    # Test usage
    client = N8nClient(base_url="http://localhost:5678")
    
    # Trigger blockchain data pipeline
    result = client.trigger_workflow(
        workflow_id="blockchain-pipeline",
        data={
            "wallet_address": "0x742d35Cc6634C0532925a3b844Bc2e7595f5bEb8",
            "chain": "ethereum"
        }
    )
    print(f"Workflow triggered: {result}")
