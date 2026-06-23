import pkg from 'hardhat';
const { ethers } = pkg;

async function main() {
  const [deployer] = await ethers.getSigners();
  console.log("Deploying contracts with the account:", deployer.address);

  const RocketBlastGame = await ethers.getContractFactory("RocketBlastGame");
  const game = await RocketBlastGame.deploy();
  await game.waitForDeployment();

  const address = await game.getAddress();
  console.log("RocketBlastGame deployed to:", address);

  // 驗證代幣配置
  const tokens = await game.getSupportedTokens();
  console.log("Supported tokens:", tokens);
  
  // 驗證管理費地址
  const feeReceiver = await game.feeReceiver();
  console.log("Fee receiver:", feeReceiver);
  
  // 驗證 owner
  const owner = await game.owner();
  console.log("Owner:", owner);
}

main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error(error);
    process.exit(1);
  });