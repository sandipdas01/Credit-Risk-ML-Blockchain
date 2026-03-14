#!/usr/bin/env python3
import json
from web3 import Web3
import os

print("🔍 Checking files...")
base_path = os.path.dirname(__file__)

# Verify files exist
if not os.path.exists(f"{base_path}/contract_address.json"):
    print("❌ contract_address.json missing")
    exit(1)

if not os.path.exists(f"{base_path}/CreditRiskScorer.json"):
    print("❌ CreditRiskScorer.json missing")
    exit(1)

print("✅ Files OK")

# Load contract
with open(f"{base_path}/contract_address.json", 'r') as f:
    addr = json.load(f)['address']
print(f"📍 Contract: {addr}")

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
print(f"🌐 Connected: {w3.is_connected()}")

with open(f"{base_path}/CreditRiskScorer.json", 'r') as f:
    abi = json.load(f)['abi']

contract = w3.eth.contract(address=Web3.to_checksum_address(addr), abi=abi)
print("✅ Contract loaded!")

# Test read function (no private key needed)
assessment = contract.functions.getAssessment("0x70997970C51812dc3A010C7d01b50e0d17dc79C8").call()
print("📊 Assessment loaded:", assessment)

print("🎉 EVERYTHING WORKING!")
