# ChainGuard — AgentTrustChain
Blockchain-backed AI agent security monitor | Microsoft Build Hackathon

## Folder Structure
```
chainguard_complete/
├── backend/
│   ├── server.py            ← Flask API (start this first)
│   ├── blockchain_logger.py ← On-chain hashing engine
│   ├── detector.py          ← Prompt injection detector
│   └── chain_ledger.json    ← Auto-created on first run
│
└── frontend/
    ├── package.json
    ├── public/
    └── src/
        ├── App.js
        ├── index.js
        └── components/
            └── AgentAuditDashboard.jsx  ← Main dashboard
```

## Run

### Backend (Terminal 1)
```
cd backend
pip install flask flask-cors
python server.py
```
Runs at: http://localhost:5000

### Frontend (Terminal 2)
```
cd frontend
npm install
npm start
```
Runs at: http://localhost:3000

## Demo Flow
1. Open http://localhost:3000 — LIVE dot should be green
2. Click "▶ RUN CLEAN TASK" → green logs appear
3. Click "⚠ SIMULATE ATTACK" → red alert, flagged rows, tx hash visible
4. Click any flagged row → detail panel with blockchain proof
