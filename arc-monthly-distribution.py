import os
import time
from web3 import Web3
from dotenv import load_dotenv

load_dotenv(os.path.expanduser("~/.env_arc"))

RPC = "https://arc-testnet.drpc.org"
w3 = Web3(Web3.HTTPProvider(RPC))
PRIVATE_KEY = os.getenv("PRIVATE_KEY")
account = w3.eth.account.from_key(PRIVATE_KEY)

USDC = "0x3600000000000000000000000000000000000000"
SPLIT_PAYMENT = "0x775D4DF117f0B63a16ade4185bDa221Adcb4AEA3"
EVENT_LOGGER = "0x9C50765e591663ED541B2fB863626f39fC6C12e0"
MEMO_PRECOMPILE = "0x5294E9927c3306DcBaDb03fe70b92e01cCede505"

# Circle Console Dev Wallets
RECIPIENTS = [
    "0x8C4461363a7542E1C4FC17A15d1c81b125b28B7f",
    "0x99b143B86feF3Ff5546C9662b295e8a4b3A3dd2A",
    "0x8A111a0cE01585baB8697A7afFB800f9d3bFdA66",
]

AMOUNTS = [1000000, 1000000, 1000000]  # 1 USDC each (6 decimals)

ERC20_ABI = [
    {"name": "approve", "type": "function", "stateMutability": "nonpayable",
     "inputs": [{"name": "spender", "type": "address"}, {"name": "amount", "type": "uint256"}],
     "outputs": [{"type": "bool"}]},
    {"name": "balanceOf", "type": "function", "stateMutability": "view",
     "inputs": [{"name": "account", "type": "address"}], "outputs": [{"type": "uint256"}]},
]

SPLIT_ABI = [
    {"name": "splitPayment", "type": "function", "stateMutability": "nonpayable",
     "inputs": [
         {"name": "token", "type": "address"},
         {"name": "recipients", "type": "address[]"},
         {"name": "amounts", "type": "uint256[]"}
     ], "outputs": []},
]

LOGGER_ABI = [
    {"name": "logMessage", "type": "function", "stateMutability": "nonpayable",
     "inputs": [{"name": "message", "type": "string"}], "outputs": []},
]

usdc = w3.eth.contract(address=USDC, abi=ERC20_ABI)
split = w3.eth.contract(address=SPLIT_PAYMENT, abi=SPLIT_ABI)
logger = w3.eth.contract(address=EVENT_LOGGER, abi=LOGGER_ABI)

def send_tx(fn):
    tx = fn.build_transaction({
        "from": account.address,
        "nonce": w3.eth.get_transaction_count(account.address),
        "gas": 300000,
        "gasPrice": w3.eth.gas_price,
    })
    signed = w3.eth.account.sign_transaction(tx, PRIVATE_KEY)
    hash = w3.eth.send_raw_transaction(signed.raw_transaction)
    w3.eth.wait_for_transaction_receipt(hash)
    return hash

total = sum(AMOUNTS)
balance = usdc.functions.balanceOf(account.address).call()
print(f"💰 Bakiye: {balance/1e6:.4f} USDC")
print(f"📤 Dağıtılacak: {total/1e6:.4f} USDC")
print(f"👥 Alıcı sayısı: {len(RECIPIENTS)}")

# 1. USDC Approve
print("\n1️⃣ USDC approve...")
tx = send_tx(usdc.functions.approve(SPLIT_PAYMENT, total))
print(f"   ✅ Approve TX: {tx.hex()}")

# 2. SplitPayment
print("\n2️⃣ SplitPayment dağıtımı...")
tx = send_tx(split.functions.splitPayment(USDC, RECIPIENTS, AMOUNTS))
print(f"   ✅ Split TX: {tx.hex()}")
for i, r in enumerate(RECIPIENTS):
    print(f"   → {r[:10]}... : {AMOUNTS[i]/1e6:.4f} USDC")

# 3. EventLogger
print("\n3️⃣ EventLogger kaydı...")
msg = f"Monthly distribution | {len(RECIPIENTS)} recipients | {total/1e6:.4f} USDC | consumeobeydie"
tx = send_tx(logger.functions.logMessage(msg))
print(f"   ✅ Log TX: {tx.hex()}")

print(f"\n🎉 Tamamlandı!")
print(f"ArcScan: https://testnet.arcscan.app/address/{account.address}")
