# Ana — Agentic Spending Guard

**Vault on-chain à limite/jour** + **agent prudent** qui **prépare** la transaction (jamais de signature serveur).
Archi minimale : Hardhat (contrats), FastAPI (API `/state` `/advice`), Agent (règles/eval), Front React (wagmi).

## Démarrage local (3 terminaux)
1. **Node local + déploiement**
```bash
cd contracts
npx hardhat node
# nouveau terminal
cd contracts
npx hardhat run scripts/deploy.js --network localhost
```

2. **API FastAPI**
```bash
cd api
python -m venv .venv && .venv\Scripts\activate  # Windows
pip install -r requirements.txt
copy .env.example .env
# mets VAULT_ADDRESS=... (issu du déploiement)
uvicorn main:app --reload --port 8765
```

3. **Front**
```bash
cd app
npm i
npm run dev
# http://127.0.0.1:5173
```

4. **Agent (optionnel)**
```bash
cd agent
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
python ana_agent.py
```

## Sécurité (règles)
- Jamais de signature côté serveur. L'utilisateur signe via son wallet.
- Respecter `dailyLimit` on-chain. Par défaut, prudence : 50% de `available` max.
- `.env` séparés, pas de clés privées dans le repo.
- Simulation avant envoi (Tenderly/Foundry) — optionnel.

## Licence
MIT
