# As shipped — src/package.py (~lines 316-335), pardus-nvidia-installer v2.0.0
#
# `packages` is validated, but `pins` and `removals` are not.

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

    cmds = [
        ["apt-get", "install", "-yq", "--allow-downgrades", "--",
         *packages, *pins, *removals],   # <-- pins / removals NOT validated
        ["apt-get", "autoremove", "-yq"],
    ]
    for cmd in cmds:
        rc = subprocess.call(cmd, env={**os.environ})
        if rc != 0:
            return False
    mark_need_reboot()
    return True
