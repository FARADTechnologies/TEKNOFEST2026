#!/usr/bin/env python3
# =============================================================
#  Simulation of _is_allowed_package() from the Pardus
#  NVIDIA Installer (src/package.py).
#
#  This reproduces the REAL validation logic shipped by the
#  installer. It uses only a regex, not an allowlist, so any
#  package name beginning with "nvidia-" is accepted.
#
#  Safe to run anywhere: it validates strings and prints a
#  table. It installs nothing.
# =============================================================

import re

_NVIDIA_DRIVER_RE = re.compile(r"^nvidia-[a-zA-Z0-9\-_]+$")
_VERSION_RE = re.compile(r"^[0-9][A-Za-z0-9.+~:-]*$")

nouveau = "xserver-xorg-video-nouveau"


def _is_allowed_package(name):
    """Real Pardus logic — the broken control."""
    if not name or len(name) > 100:
        return False
    if name.startswith("-"):
        return False
    pkg, sep, ver = name.partition("=")
    if sep:
        if not ver or not _VERSION_RE.match(ver):
            return False
        return bool(_NVIDIA_DRIVER_RE.match(pkg))
    if name == nouveau:
        return True
    # linux-headers regex omitted here (not relevant to the bypass)
    if _NVIDIA_DRIVER_RE.match(name):
        return True
    return False


test_cases = [
    ("nvidia-driver",        "real package"),
    ("nvidia-poc-backdoor",  "MALICIOUS (our PoC)"),
    ("nvidia-backdoor",      "MALICIOUS"),
    ("nvidia-trojan",        "MALICIOUS"),
    ("nvidia-evil",          "MALICIOUS"),
    ("nvidia-iamnotreal",    "MALICIOUS"),
    ("nvidia-;rm -rf /",     "invalid (semicolon)"),
    ("nvidia-driver --force", "invalid (space)"),
]

print("=" * 65)
print("  PARDUS NVIDIA INSTALLER - _is_allowed_package() TEST")
print("=" * 65)
print()

for pkg, desc in test_cases:
    allowed = _is_allowed_package(pkg)
    status = "ALLOWED" if allowed else "BLOCKED"
    mark = "OK " if allowed else "no "
    print(f"  {pkg:<24} [{status:<7}] ({desc})")

print()
print("=" * 65)
print("  RESULT: anything starting with 'nvidia-' is installable.")
print("  No allowlist is used.")
print("=" * 65)
