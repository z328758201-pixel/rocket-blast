import pkg from 'hardhat';
const { ethers } = pkg;

async function main() {
  const [deployer] = await ethers.getSigners();
  console.log("Renouncing ownership with account:", deployer.address);

  // 連接到已部署的合約
  const game = await ethers.getContractAt("RocketBlastGame", "0xA320B21E0C4786c05Cce4D4bab3F9e7B09A97149");
  
  // 丟棄 owner 權限
  const tx = await game.renounceOwnership();
  await tx.wait();
  
  console.log("Ownership renounced successfully!");
  
  // 驗證
  const newOwner = await game.owner();
  console.log("New owner:", newOwner);
}

main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error(error);
    process.exit(1);
  });