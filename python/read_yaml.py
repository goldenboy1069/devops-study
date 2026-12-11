import yaml

try:
    with open("servers.yaml") as f:
        data = yaml.safe_load(f)
except FileNotFoundError:
    print("File not found: servers.yaml")
    raise SystemExit(1)
except yaml.YAMLError as e:
    print("Bad YAML:", e)
    raise SystemExit(1)

print("Environment:", data["environment"])

for server in data["servers"]:
    owner = server.get("owner", "unknown")
    print(f"{server['name']}: {server['ip']}, roles: {', '.join(server['roles'])}, owner: {owner}")
