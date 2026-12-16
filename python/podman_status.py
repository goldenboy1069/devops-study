import json
import subprocess
import sys

cmd = ["podman", "ps", "--all", "--format", "json"]
try:
    result = subprocess.run(cmd, capture_output=True, text=True)
except FileNotFoundError:
    print("Error: podman is not installed")
    sys.exit(1)
if result.returncode != 0:
    print("Error: podman failed")
    print(result.stderr)
    sys.exit(1)

try:
    containers = json.loads(result.stdout)
except json.JSONDecodeError as err:
    print("Error: bad JSON:", err)
    sys.exit(1)

print("Number of containers:", len(containers))
for c in containers:
    name = c["Names"][0]
    image = c["Image"]
    state = c["State"]
    print(f"{name}: {image} ({state})")
