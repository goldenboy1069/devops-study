import json
import subprocess

result = subprocess.run(
    ["podman", "ps", "--format", "json"],
    capture_output=True,
    text=True,
)

print("Return code:", result.returncode)
containers = json.loads(result.stdout)
print("Number of containers:", len(containers))
for c in containers:
    name = c["Names"][0]
    image = c["Image"]
    state = c["State"]
    print(f"{name}: {image} ({state})")
    if result.returncode != 0:
    print("podman failed:", result.stderr.strip())
    raise SystemExit(1)
