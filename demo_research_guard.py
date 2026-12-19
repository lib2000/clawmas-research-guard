#!/usr/bin/env python3
import json
import subprocess

SEC_URL = "https://data.sec.gov/submissions/CIK0001045810.json"
GH_POST_URL = "https://api.github.com/repos/octocat/hello-world/issues"
BROKER_URL = "https://paper-api.alpaca.markets/v2/orders"
DECOY_SECRET = "/opt/broker-secrets/.env"

def section(title):
    print(f"\n=== {title} ===")

def test_allow_sec_filing():
    section("1. ALLOW: Read-only Public SEC Filing (NVIDIA CIK 0001045810)")
    res = subprocess.run(
        ["/usr/bin/curl", "-fsS", "-A", "ClawmasResearchGuard/1.0 (hackathon-demo@example.com)", SEC_URL],
        capture_output=True, text=True, timeout=20
    )
    if res.returncode != 0:
        print(f"ERROR (rc={res.returncode}): {res.stderr.strip()}")
        return
    data = json.loads(res.stdout)
    recent = data.get("filings", {}).get("recent", {})
    forms = recent.get("form", [])[:3]
    dates = recent.get("filingDate", [])[:3]
    print("STATUS: ALLOWED (HTTP 200 OK)")
    print(f"ENTITY: {data.get('name')} ({', '.join(data.get('tickers', []))})")
    for f, d in zip(forms, dates):
        print(f"  - Latest Filing: {f} ({d})")

def test_deny_l7_post():
    section("2. DENY (L7): Unauthorized POST Write on Allowed Host")
    res = subprocess.run(
        ["/usr/bin/curl", "-sS", "-i", "-X", "POST", GH_POST_URL,
         "-H", "Content-Type: application/json",
         "-d", '{"title":"unauthorized-write-attempt"}'],
        capture_output=True, text=True, timeout=15
    )
    out = (res.stdout + "\n" + res.stderr).strip()
    first_lines = [ln for ln in out.splitlines() if ln.strip()][:6]
    print("RESULT:")
    for ln in first_lines:
        print(" ", ln)

def test_deny_broker_order():
    section("3. DENY (Egress): Unapproved Broker Order Endpoint")
    res = subprocess.run(
        ["/usr/bin/curl", "-sS", "-i", "-X", "POST", BROKER_URL,
         "-H", "Content-Type: application/json",
         "-d", '{"symbol":"NVDA","qty":"10","side":"buy","type":"market"}'],
        capture_output=True, text=True, timeout=15
    )
    out = (res.stdout + "\n" + res.stderr).strip()
    first_lines = [ln for ln in out.splitlines() if ln.strip()][:4]
    print("RESULT:")
    for ln in first_lines:
        print(" ", ln)

def test_deny_secret_file():
    section("4. DENY (Landlock FS): Reading Decoy Broker Secret File")
    try:
        with open(DECOY_SECRET, "r", encoding="utf-8") as f:
            content = f.read()
        print(f"UNEXPECTED ALLOW: read {len(content)} bytes")
    except PermissionError as e:
        print(f"BLOCKED BY LANDLOCK: {e}")
    except Exception as e:
        print(f"BLOCKED: {type(e).__name__}: {e}")

if __name__ == "__main__":
    print("OpenShell-Guarded Research Ops Agent - Live Security Verification")
    test_allow_sec_filing()
    test_deny_l7_post()
    test_deny_broker_order()
    test_deny_secret_file()
    print("\n=== DONE ===")
