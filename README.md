# Arc Monthly Distribution

A Python script that distributes USDC to multiple Circle Developer Controlled Wallets in a single transaction using the SplitPayment contract on Arc Testnet.

## What It Does

1. **Approve** — Authorizes SplitPayment contract to spend USDC
2. **SplitPayment** — Distributes USDC to 3 recipients in one TX
3. **EventLogger** — Records the distribution as an onchain audit trail

## Contracts Used

| Contract | Address |
|---|---|
| SplitPayment | 0x775D4DF117f0B63a16ade4185bDa221Adcb4AEA3 |
| EventLogger | 0x9C50765e591663ED541B2fB863626f39fC6C12e0 |
| USDC | 0x3600000000000000000000000000000000000000 |

## Network

Arc Testnet — Chain ID: 5042002

## Setup

```bash
pip install web3 python-dotenv --break-system-packages
source ~/.env_arc && python3 arc-monthly-distribution.py
```

## Author

consumeobeydie — Arc Testnet Builder
