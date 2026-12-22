# Patching notes (RHEL 10.3, vm2)

## Before the patch
- Take a snapshot first. Name: before-patching.
- Record the kernel: uname -r  -> ______
- Check the services: systemctl is-active postgresql wildfly
- Check WildFly: curl -s -o /dev/null -w "%{http_code}\n" localhost:8080  -> 200

## Commands
- dnf updateinfo summary
- dnf updateinfo list security
- sudo dnf upgrade --security
- sudo dnf needs-restarting -r (exit code 1 = reboot needed)
- sudo reboot
- sudo dnf history list
- sudo dnf history info last

## After the patch
- Kernel after the patch: uname -r  -> ______
- Reboot needed: yes / no
- Services: postgresql ______  wildfly ______
- Security updates left: ______

## Go back
- Use the VirtualBox snapshot.
- Do not use dnf history undo for kernel updates. dnf blocks it.

## Version lock
- Install: python3-dnf-plugin-versionlock
- dnf versionlock add PACKAGE
- dnf versionlock list
- dnf versionlock delete PACKAGE

## Problems and fixes
- Typed postgressql (wrong). The name is postgresql.
- vm2 clock was about 15 hours behind (timedatectl: System clock synchronized: no).
  Fix: sudo chronyc makestep. The command is chronyc, not chronyd.
  VirtualBox VMs lose time when the Mac sleeps.
- journalctl --user showed no entries. The journal is volatile. Use podman logs
  or sudo journalctl _SYSTEMD_USER_UNIT=NAME.service.

## Checklist for the next patch
1. Check the clock (timedatectl).
2. Take a snapshot.
3. Record the kernel and the service state.
4. Patch.
5. Reboot if needed.
6. Check the services and the web app.# Patching and time notes
- Snapshot first: before-patching
- dnf updateinfo list security, dnf upgrade --security, dnf needs-restarting -r
- Service check: systemctl is-active postgresql wildfly
- vm2 clock was 15 hours behind. chronyc makestep fixes it. The command is chronyc, not chronyd.
