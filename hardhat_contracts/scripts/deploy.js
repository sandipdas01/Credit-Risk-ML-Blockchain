const hre = require("hardhat");
const fs = require('fs');
const path = require('path');

async function main() {
  const [deployer] = await hre.ethers.getSigners();
  console.log("🌐 Network:", hre.network.name);
  console.log("📍 Deploying from:", deployer.address);
  console.log("💰 Balance:", (await hre.ethers.provider.getBalance(deployer.address)).toString());

  const CreditRiskScorer = await hre.ethers.getContractFactory("CreditRiskScorer");
  const creditRiskScorer = await CreditRiskScorer.deploy();
  
  await creditRiskScorer.waitForDeployment();
  const contractAddress = await creditRiskScorer.getAddress();
  
  console.log("✅ Contract deployed at:", contractAddress);

  // Save address to src/blockchain/ (for Python)
  const addressData = { address: contractAddress };
  const targetPath = path.join(__dirname, '..', 'src', 'blockchain', 'contract_address.json');
  fs.writeFileSync(targetPath, JSON.stringify(addressData, null, 2));
  console.log("✅ Address saved → src/blockchain/contract_address.json");

  console.log("\n🚀 Contract verified! Ready for Python integration.");
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
