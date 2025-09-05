from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from web3 import Web3
import os

load_dotenv()

RPC_URL = os.getenv("RPC_URL", "http://127.0.0.1:8545")
VAULT = os.getenv("VAULT_ADDRESS", "")

app = FastAPI(title="Ana Interchain API")
w3 = Web3(Web3.HTTPProvider(RPC_URL))

ANA_VAULT_ABI = [
  {"inputs":[],"stateMutability":"view","type":"function","name":"dailyLimit","outputs":[{"internalType":"uint256","name":"","type":"uint256"}]},
  {"inputs":[],"stateMutability":"view","type":"function","name":"spentToday","outputs":[{"internalType":"uint256","name":"","type":"uint256"}]},
  {"inputs":[],"stateMutability":"view","type":"function","name":"previewAvailable","outputs":[{"internalType":"uint256","name":"","type":"uint256"}]}
]

contract = w3.eth.contract(address=Web3.to_checksum_address(VAULT) if VAULT else None, abi=ANA_VAULT_ABI)

class Advice(BaseModel):
    summary: str
    action: str
    max_amount_wei: int

@app.get("/state")
def get_state():
    if not contract.address:
        return {"error": "Set VAULT_ADDRESS"}
    daily = contract.functions.dailyLimit().call()
    spent = contract.functions.spentToday().call()
    avail = contract.functions.previewAvailable().call()
    return {"dailyLimit": str(daily), "spentToday": str(spent), "available": str(avail)}

@app.get("/advice", response_model=Advice)
def advice():
    s = get_state()
    if "error" in s:
        return Advice(summary="Vault non configuré", action="NONE", max_amount_wei=0)
    avail = int(s["available"]) if isinstance(s["available"], str) else s["available"]
    if avail == 0:
        return Advice(summary="Aucune marge de dépense aujourd'hui", action="WAIT", max_amount_wei=0)
    return Advice(summary="Marge disponible", action="SPEND_UP_TO", max_amount_wei=avail // 2)
