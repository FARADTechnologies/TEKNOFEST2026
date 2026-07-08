# As shipped — src/package.py (~lines 207-249), pardus-nvidia-installer v2.0.0
#
# The regex accepts ANY name starting with "nvidia-". The project's own
# driver_packages allowlist (MainWindow.py) is never consulted here.

import re

_LINUX_HEADERS_RE = re.compile(r"^linux-headers-[a-zA-Z0-9\.\-_+]+$")
_NVIDIA_DRIVER_RE = re.compile(r"^nvidia-[a-zA-Z0-9\-_]+$")   # <-- too broad
_VERSION_RE = re.compile(r"^[0-9][A-Za-z0-9.+~:-]*$")


def _is_allowed_package(name):
    if not name or len(name) > 100:
        return False
    if name.startswith("-"):
        return False
    pkg, sep, ver = name.partition("=")
    if sep:
        # Only nvidia drivers may be pinned.
        if not ver or not _VERSION_RE.match(ver):
            return False
        return bool(_NVIDIA_DRIVER_RE.match(pkg))
    if name == nouveau:
        return True
    if _LINUX_HEADERS_RE.match(name):
        return True
    if _NVIDIA_DRIVER_RE.match(name):      # <-- nvidia-<anything> accepted
        return True
    return False
