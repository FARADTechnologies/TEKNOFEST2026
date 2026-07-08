# Proposed fix — src/package.py
#
# Replace the broad regex with a fixed allowlist ("accept known good").
# New drivers are added explicitly to _ALLOWLISTED_PACKAGES.

import re

_LINUX_HEADERS_RE = re.compile(r"^linux-headers-[a-zA-Z0-9\.\-_+]+$")
_VERSION_RE = re.compile(r"^[0-9][A-Za-z0-9.+~:-]*$")

# Fixed list of packages the installer is allowed to touch.
_ALLOWLISTED_PACKAGES = frozenset([
    "nvidia-driver",
    "nvidia-tesla-470-driver",
    "xserver-xorg-video-nouveau",
])


def _is_allowed_package_fixed(name):
    """Only allowlisted packages and linux-headers are permitted."""
    if not name or len(name) > 100:
        return False
    if name.startswith("-"):
        return False

    pkg, sep, ver = name.partition("=")

    # 1. Nouveau driver
    if pkg == nouveau:
        if sep and (not ver or not _VERSION_RE.match(ver)):
            return False
        return True

    # 2. NVIDIA driver — ONLY packages on the allowlist
    if pkg in _ALLOWLISTED_PACKAGES:
        if sep and (not ver or not _VERSION_RE.match(ver)):
            return False
        return True

    # 3. linux-headers — strict regex
    if _LINUX_HEADERS_RE.match(pkg):
        return True

    # 4. Otherwise reject
    return False
