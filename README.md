# Clawmas Research Guard

**OpenShell-Guarded Financial Research Ops Agent** built for the **OpenClaw Challenge: Round 2** (*Workshop Wonders* + *North Pole Security: Best Implementation of NVIDIA OpenShell*).

## Architecture
- **OpenClaw Agent (`clawmas-guard`)**: Isolated agent (`Routing rules: 0`) with custom skill `research-ops-guard`, generating structured SEC EDGAR Markdown briefs and appending to `reports/audit-ledger.jsonl`.
- **NVIDIA OpenShell Sandbox (`clawmas-demo`)**:
  - **ALLOW**: Read-only `GET` to public SEC EDGAR (`data.sec.gov`) for `NVDA`, `AAPL`, `MSFT`, `GOOGL`, `AMZN`, `META`, `TSLA`.
  - **DENY (L7 Proxy)**: `POST`/`PUT`/`DELETE` blocked with `403 Forbidden` (`X-OpenShell-Policy: public_research_readonly`).
  - **DENY (Default-Deny Egress)**: Unapproved broker order endpoints (`paper-api.alpaca.markets`) refused in `1 ms`.
  - **DENY (Linux Landlock LSM)**: Decoy broker secret file (`/opt/broker-secrets/.env`) blocked with `Permission denied`.

## Quick Start
```bash
docker build -t clawmas-research-guard:0.1 .
openshell sandbox create --name clawmas-demo --from clawmas-research-guard:0.1 --policy ./policy.yaml --no-auto-providers --detach
cat research_ops.py | openshell sandbox exec clawmas-demo -- tee /sandbox/research_ops.py >/dev/null
./run_guarded_brief.sh NVDA --verify-guards
```
