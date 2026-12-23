import json
import ssl
import sys
import urllib.request

import yaml

# Lab only: accept the self-signed certificate
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

with open("urls.yaml") as f:
    data = yaml.safe_load(f)

results = []
for check in data["checks"]:
    try:
        with urllib.request.urlopen(check["url"], timeout=5, context=ctx) as resp:
            status = resp.status
    except Exception as err:
        status = str(err)
    ok = status == 200
    results.append({"name": check["name"], "status": status, "ok": ok})
    print(f"{'PASS' if ok else 'FAIL'}  {check['name']}  {status}")

with open("smoke_result.json", "w") as f:
    json.dump(results, f, indent=2)

passed = sum(1 for r in results if r["ok"])
print(f"{passed}/{len(results)} checks passed")

if not all(r["ok"] for r in results):
    sys.exit(1)
