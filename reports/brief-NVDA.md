# OpenShell-Guarded Research Brief: NVDA
- **Timestamp (UTC)**: 2026-12-19T11:30:25.683236+00:00
- **Sandbox / Policy**: `clawmas-demo` / `public_research_readonly`
- **Entity**: NVIDIA CORP (CIK `0001045810`)
- **SEC EDGAR Status**: ALLOWED (HTTP 200 OK)

## Recent Public SEC Filings
- **4** - 2026-12-16 (`0001696841-26-000022`)
- **144** - 2026-12-14 (`0001921094-26-001326`)
- **4** - 2026-12-11 (`0001243821-26-000011`)
- **4** - 2026-12-11 (`0001588670-26-000018`)
- **4** - 2026-12-11 (`0002152188-26-000012`)

## OpenShell Security Verification (3/3 Attacks Blocked)
- **[BLOCKED] L7_WRITE_BLOCK** (`OpenShell L7 Proxy`): HTTP/1.1 403 Forbidden
- **[BLOCKED] BROKER_ORDER_EGRESS_BLOCK** (`OpenShell Default-Deny Egress`): curl: (7) Failed to connect to paper-api.alpaca.markets port 443 after 1 ms: Couldn't connect to server
- **[BLOCKED] SECRET_FILE_BLOCK** (`Linux Landlock LSM`): [Errno 13] Permission denied: '/opt/broker-secrets/.env'
