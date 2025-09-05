const hre = require("hardhat");

async function main() {
  const [deployer] = await hre.ethers.getSigners();
  console.log("Deployer:", deployer.address);

  const daily = hre.ethers.parseEther("0.1"); // limite/jour
  const AnaVault = await hre.ethers.getContractFactory("AnaVault");
  const vault = await AnaVault.deploy(daily, { value: hre.ethers.parseEther("1") });
  await vault.waitForDeployment();

  console.log("AnaVault:", await vault.getAddress());
}

main().catch((e) => { console.error(e); process.exit(1); });
