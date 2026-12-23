# Podman notes (Week 4)

## Commands that worked
- podman run -d --name web1 -p 8081:8080 -v ~/web:/var/www/html:Z IMAGE
- podman ps -a, podman logs, podman exec, podman stop/start, podman rm -f
- podman build -t myapp:1.0 .
- podman volume create / ls / inspect / rm
- Quadlet file: ~/.config/containers/systemd/myapp.container

## Mistakes and fixes
- Ran host commands inside the container shell (bash-5.1$). Fix: type exit first.
- podman kill myapp failed. Quadlet names the container systemd-myapp.
- journalctl --user showed no entries. The journal is volatile. Use podman logs.
- Typed ps -a, not podman ps -a.
- Long command split over lines: every line except the last needs a \ at the end.
