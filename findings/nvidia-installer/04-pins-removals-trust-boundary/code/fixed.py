# Proposed fix — src/package.py
#
# Validate pins ("name=version") and removals ("name") before they reach apt-get.

import os
import subprocess
import sys


def install_nvidia(packages):
    if not packages:
        print("install_nvidia: no packages provided, aborting", file=sys.stderr)
        return False
    for pkg in packages:
        if not _is_allowed_package(pkg):
            print("install_nvidia: refusing unsafe package name: {!r}".format(pkg),
                  file=sys.stderr)
            return False
    # ... apt-get update ...

    driver_spec = next((p for p in packages if p.startswith("nvidia-")), None)
    pins, removals = [], []
    if driver_spec:
        driver_name, pinned = _split_pkg(driver_spec)
        pins, removals = _nvidia_stack_realign(driver_name, pinned)

    # NEW: validate pins ("name=version")
    for pin in pins:
        pin_pkg, pin_sep, pin_ver = pin.partition("=")
        if not pin_sep or not pin_ver:
            print("install_nvidia: invalid pin format: {!r}".format(pin), file=sys.stderr)
            return False
        if not _is_allowed_package(pin_pkg):
            print("install_nvidia: refusing unsafe pin: {!r}".format(pin), file=sys.stderr)
            return False
        if not _VERSION_RE.match(pin_ver):
            print("install_nvidia: invalid pin version: {!r}".format(pin_ver), file=sys.stderr)
            return False

    # NEW: validate removals ("name" with trailing '-')
    for removal in removals:
        removal_pkg = removal.rstrip("-")
        if not removal_pkg or not _is_allowed_package(removal_pkg):
            print("install_nvidia: refusing unsafe removal: {!r}".format(removal), file=sys.stderr)
            return False

    cmds = [
        ["apt-get", "install", "-yq", "--allow-downgrades", "--",
         *packages, *pins, *removals],
        ["apt-get", "autoremove", "-yq"],
    ]
    for cmd in cmds:
        rc = subprocess.call(cmd, env={**os.environ})
        if rc != 0:
            return False
    mark_need_reboot()
    return True
