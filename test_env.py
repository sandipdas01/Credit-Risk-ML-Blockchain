import os
from dotenv import load_dotenv

# Test loading
result = load_dotenv('.env.blockchain', verbose=True)
print(f"Load result: {result}")

# Check what values are loaded
print(f"\nETH_RPC_URL: {os.getenv('ETH_RPC_URL')}")
print(f"POLYGON_RPC_URL: {os.getenv('POLYGON_RPC_URL')}")
print(f"BASE_RPC_URL: {os.getenv('BASE_RPC_URL')}")
print(f"AVALANCHE_RPC_URL: {os.getenv('AVALANCHE_RPC_URL')}")
