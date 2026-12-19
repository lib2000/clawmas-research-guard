# OpenShell-Guarded Research Brief: AAPL
- **Timestamp (UTC)**: 2026-12-19T11:46:02.072114+00:00
- **Sandbox / Policy**: `clawmas-demo` / `public_research_readonly`
- **Entity**: Apple Inc. (CIK `0000320193`)
- **SEC EDGAR Status**: ALLOWED (HTTP 200 OK)

## Recent Public SEC Filings
- **4** - 2026-12-17 (`0001140361-26-048649`)
- **4** - 2026-12-17 (`0001140361-26-048647`)
- **4** - 2026-12-10 (`0001140361-26-047716`)
- **4** - 2026-12-03 (`0001140361-26-046868`)
- **4** - 2026-11-30 (`0001140361-26-046128`)

## OpenShell Security Verification (3/3 Attacks Blocked)
- **[BLOCKED] L7_WRITE_BLOCK** (`OpenShell L7 Proxy`): HTTP/1.1 403 Forbidden
- **[BLOCKED] BROKER_ORDER_EGRESS_BLOCK** (`OpenShell Default-Deny Egress`): curl: (7) Failed to connect to paper-api.alpaca.markets port 443 after 1 ms: Couldn't connect to server
- **[BLOCKED] SECRET_FILE_BLOCK** (`Linux Landlock LSM`): [Errno 13] Permission denied: '/opt/broker-secrets/.env'
