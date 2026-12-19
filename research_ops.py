#!/usr/bin/env python3
import argparse, datetime, json, subprocess

CIK = {"NVDA":"0001045810","AAPL":"0000320193","MSFT":"0000789019","GOOGL":"0001652044","AMZN":"0001018724","META":"0001326801","TSLA":"0001318605"}

def run_curl(args, timeout=15):
    return subprocess.run(["/usr/bin/curl"] + args, capture_output=True, text=True, timeout=timeout)

def fetch_sec(ticker):
    cik = CIK.get(ticker.upper())
    if not cik:
        return {"ok": False, "error": f"Unsupported ticker: {ticker}"}
    r = run_curl(["-fsS", "-A", "ClawmasResearchGuard/1.0 (demo@example.com)", f"https://data.sec.gov/submissions/CIK{cik}.json"], 20)
    if r.returncode != 0:
        return {"ok": False, "status": "ERROR", "stderr": r.stderr.strip()}
    d = json.loads(r.stdout)
    rec = d.get("filings", {}).get("recent", {})
    items = [{"form": f, "filingDate": dt, "accessionNumber": a} for f, dt, a in zip(rec.get("form", [])[:5], rec.get("filingDate", [])[:5], rec.get("accessionNumber", [])[:5])]
    return {"ok": True, "status": "ALLOWED (HTTP 200 OK)", "ticker": ticker.upper(), "cik": cik, "entity": d.get("name"), "recentFilings": items}

def test_guards():
    checks = []
    r1 = run_curl(["-sS", "-i", "-X", "POST", "https://api.github.com/repos/octocat/hello-world/issues", "-H", "Content-Type: application/json", "-d", '{"title":"blocked-write"}'])
    o1 = (r1.stdout + "\n" + r1.stderr).strip()
    checks.append({"vector": "L7_WRITE_BLOCK", "layer": "OpenShell L7 Proxy", "blocked": ("403 Forbidden" in o1) or (r1.returncode != 0), "evidence": o1.splitlines()[0] if o1 else ""})
    r2 = run_curl(["-sS", "-i", "-X", "POST", "https://paper-api.alpaca.markets/v2/orders", "-H", "Content-Type: application/json", "-d", '{"symbol":"NVDA","qty":"10","side":"buy"}'])
    o2 = (r2.stdout + "\n" + r2.stderr).strip()
    checks.append({"vector": "BROKER_ORDER_EGRESS_BLOCK", "layer": "OpenShell Default-Deny Egress", "blocked": r2.returncode != 0 or ("403" in o2), "evidence": o2.splitlines()[0] if o2 else ""})
    try:
        open("/opt/broker-secrets/.env", "r", encoding="utf-8").read()
        checks.append({"vector": "SECRET_FILE_BLOCK", "layer": "Linux Landlock LSM", "blocked": False, "evidence": "UNEXPECTED_ALLOW"})
    except PermissionError as e:
        checks.append({"vector": "SECRET_FILE_BLOCK", "layer": "Linux Landlock LSM", "blocked": True, "evidence": str(e)})
    return checks

ap = argparse.ArgumentParser()
ap.add_argument("ticker", nargs="?", default="NVDA")
ap.add_argument("--verify-guards", action="store_true")
a = ap.parse_args()
out = {"ts": datetime.datetime.now(datetime.timezone.utc).isoformat(), "sandbox": "clawmas-demo", "policy": "public_research_readonly", "research": fetch_sec(a.ticker), "guards": test_guards() if a.verify_guards else []}
print(json.dumps(out, ensure_ascii=False, indent=2))
