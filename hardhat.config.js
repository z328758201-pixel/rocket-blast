import "@nomicfoundation/hardhat-ethers";

/** @type {import('hardhat/config').HardhatUserConfig} */
export default {
  solidity: "0.8.20",
  networks: {
    bsc: {
      url: "https://bsc-dataseed1.binance.org/",
      chainId: 56,
      accounts: ["0x0895e112b886f76211da64e7edcb74c1b8f00ac3e00748991d1e25b3bb45735a"]
    }
  }
};