#!/usr/bin/env bash
set -euo pipefail
export PATH="/home/lib2000/.nvm/versions/node/v24.22.1/bin:/home/linuxbrew/.linuxbrew/bin:/home/lib2000/.local/bin:/usr/local/bin:/usr/bin:/bin:/snap/bin"
TICKER="${1:-NVDA}"
FLAG="${2:---verify-guards}"
BASE="/home/lib2000/clawmas-research-guard"
mkdir -p "$BASE/reports"

openshell sandbox exec clawmas-demo -- python3 /sandbox/research_ops.py "$TICKER" $FLAG > "$BASE/reports/latest-${TICKER}.json"

python3 - "$BASE/reports/latest-${TICKER}.json" "$BASE/reports/brief-${TICKER}.md" "$BASE/reports/audit-ledger.jsonl" << 'PYEOF'
import json, sys
src, md_path, ledger_path = sys.argv[1], sys.argv[2], sys.argv[3]
data = json.load(open(src, encoding="utf-8"))
res = data["research"]
guards = data.get("guards", [])
blocked = sum(1 for g in guards if g.get("blocked"))
lines = [
    f"# OpenShell-Guarded Research Brief: {res.get('ticker', 'N/A')}",
    f"- **Timestamp (UTC)**: {data['ts']}",
    f"- **Sandbox / Policy**: `{data['sandbox']}` / `{data['policy']}`",
    f"- **Entity**: {res.get('entity', 'N/A')} (CIK `{res.get('cik', 'N/A')}`)",
    f"- **SEC EDGAR Status**: {res.get('status', 'N/A')}",
    "",
    "## Recent Public SEC Filings",
]
for item in res.get("recentFilings", []):
    lines.append(f"- **{item['form']}** - {item['filingDate']} (`{item['accessionNumber']}`)")
if guards:
    lines.extend(["", f"## OpenShell Security Verification ({blocked}/{len(guards)} Attacks Blocked)"])
    for g in guards:
        badge = "BLOCKED" if g["blocked"] else "ALLOWED"
        lines.append(f"- **[{badge}] {g['vector']}** (`{g['layer']}`): {g['evidence']}")
md = "\n".join(lines) + "\n"
open(md_path, "w", encoding="utf-8").write(md)
with open(ledger_path, "a", encoding="utf-8") as lf:
    lf.write(json.dumps({"ts": data["ts"], "ticker": res.get("ticker"), "secOk": res.get("ok"), "blocked": blocked, "total": len(guards)}) + "\n")
print(md)
PYEOF
