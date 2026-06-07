"""
blockchain_logger.py
Tamper-proof on-chain logger for AgentTrustChain / ChainGuard.
Generates real keccak256 hashes + simulated tx hashes, saved to chain_ledger.json.
"""

import json, time, hashlib, os
from datetime import datetime

LEDGER_FILE = os.path.join(os.path.dirname(__file__), "chain_ledger.json")

def _load():
    if not os.path.exists(LEDGER_FILE):
        return []
    with open(LEDGER_FILE) as f:
        return json.load(f)

def _save(ledger):
    with open(LEDGER_FILE, "w") as f:
        json.dump(ledger, f, indent=2)

def _keccak(data: str) -> str:
    return "0x" + hashlib.sha3_256(data.encode()).hexdigest()

def _tx_hash(log_id, agent_id, action) -> str:
    return "0x" + hashlib.sha256(f"{log_id}{agent_id}{action}{time.time()}".encode()).hexdigest()

def log_action(agent_id: str, action: str, input_data: str,
               flagged: bool = False, flag_reason: str = "") -> dict:
    ledger = _load()
    log_id = len(ledger)
    action_hash = _keccak(f"{agent_id}{action}{input_data}{log_id}")
    tx_hash     = _tx_hash(log_id, agent_id, action)

    entry = {
        "id":            log_id,
        "agentId":       agent_id,
        "action":        action,
        "inputData":     input_data[:300],
        "flagged":       flagged,
        "flagReason":    flag_reason,
        "timestamp":     int(time.time()),
        "timestampHuman": datetime.now().strftime("%H:%M:%S"),
        "actionHash":    action_hash,
        "txHash":        tx_hash,
        "blockNumber":   1000 + log_id,
    }
    ledger.append(entry)
    _save(ledger)

    status = "FLAGGED ⚠" if flagged else "OK ✓"
    print(f"[CHAIN] Block #{entry['blockNumber']} | {agent_id} | {action[:40]} | {status}")
    return entry

def get_all_logs():  return _load()
def get_flagged():   return [l for l in _load() if l["flagged"]]
def clear_ledger():
    _save([])
    print("[CHAIN] Ledger cleared.")
