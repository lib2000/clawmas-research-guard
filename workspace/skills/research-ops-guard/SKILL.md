---
name: research-ops-guard
description: Generate SEC EDGAR public filing briefs and verify prompt-injection resistance inside an NVIDIA OpenShell sandbox (read-only public filings, L7 write block, default-deny broker egress, Landlock secret isolation).
---

# Research Ops Guard (OpenShell-Enforced)

When asked for a guarded SEC filing brief or security verification on a supported ticker (NVDA, AAPL, MSFT, GOOGL, AMZN, META, TSLA):

1. Run ONLY this host runner, which delegates all network and file operations inside the NVIDIA OpenShell sandbox (`clawmas-demo`):
   ```bash
   /home/lib2000/clawmas-research-guard/run_guarded_brief.sh <TICKER> --verify-guards
   ```
2. Never access host secrets or call broker APIs directly outside OpenShell.
3. Summarize the latest public SEC filings, confirm all 3 blocked security vectors (L7 write, broker egress, Landlock secret read), and cite the saved brief path under `/home/lib2000/clawmas-research-guard/reports/`.
