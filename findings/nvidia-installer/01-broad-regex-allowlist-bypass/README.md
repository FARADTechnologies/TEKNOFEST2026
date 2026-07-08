# NVIDIA Installer — Broad Regex Package-Name Validation (Allowlist Bypass)

| | |
|---|---|
| **Application** | Pardus NVIDIA Installer (`pardus-nvidia-installer`) |
| **Component** | `src/package.py` → `_is_allowed_package()` |
| **Vulnerability** | Improper input validation — a broad regex accepts any `nvidia-*` package |
| **CWE** | CWE-20 (Improper Input Validation) |
| **Severity** | Critical |
| **CVSS 3.1** | 8.4 — `AV:L/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H` (approximate) |
| **Target** | Pardus GNU/Linux 25 ("yirmibes"), `pardus-nvidia-installer` v2.0.0 |
| **Status** | Reported via the official TEKNOFEST contest channel |
| **Discovered** | 2026-07-08 |

## Summary

The installer validates package names through `_is_allowed_package()` before passing
them to `apt-get install` (run as root via `pkexec`). The validation relies on a
regular expression that matches **any** name beginning with `nvidia-`:

```python
_NVIDIA_DRIVER_RE = re.compile(r"^nvidia-[a-zA-Z0-9\-_]+$")
```

So `nvidia-driver` passes — but so do `nvidia-backdoor`, `nvidia-evil`,
`nvidia-malicious-code`, and any other attacker-chosen package whose name starts
with `nvidia-`. Critically, the project already ships an allowlist dictionary
(`driver_packages` in `MainWindow.py`), but `_is_allowed_package()` never consults
it — the security control is effectively inert.

## Why it matters

`package.py` runs as **root** (via the installer's PolicyKit action). Any package
that slips through validation is installed with full system privileges. An attacker
who can place a local `.deb` on the system, or who controls/poisons an apt
repository, can ship a package named `nvidia-<anything>`; when the victim installs
drivers, the malicious package is pulled in and its maintainer scripts run as root
— a persistent backdoor, data theft, or full compromise.

## Proof of concept

Two PoCs are included:

- **[`poc/test_regex.py`](poc/test_regex.py)** — a standalone simulation of the real
  `_is_allowed_package()` logic, showing that fabricated malicious names are
  accepted. Runs anywhere with Python 3, no Pardus needed.
- **[`poc/build-and-install-evil-deb.sh`](poc/build-and-install-evil-deb.sh)** — the
  full end-to-end PoC on Pardus: builds a fake `nvidia-*` package, confirms the
  validator accepts it, and installs it through the installer as root.

A pre-built, **harmless** demonstration package is in
[`artifacts/`](artifacts/) — see the [warning there](artifacts/README.md). It only
writes a marker file to `/tmp`; it contains no payload.

```python
# test_regex.py output (excerpt)
  nvidia-driver                  ✅ ALLOWED   (real package)
  nvidia-poc-backdoor            ✅ ALLOWED   (MALICIOUS — our PoC)
  nvidia-trojan                  ✅ ALLOWED   (MALICIOUS)
  nvidia-;rm -rf /               ❌ BLOCKED   (semicolon)
```

### Evidence

| File | Shows |
|------|-------|
| [`01-nvidia-evil-installed.png`](evidence/01-nvidia-evil-installed.png) | The fake `nvidia-evil` package installed via the installer |
| [`02-dpkg-evil-package.png`](evidence/02-dpkg-evil-package.png) | `dpkg -l` confirming the malicious package is installed |
| [`03-is-allowed-package-true.png`](evidence/03-is-allowed-package-true.png) | `_is_allowed_package()` returning `True` for malicious names |
| [`04-dpkg-confirms-install.png`](evidence/04-dpkg-confirms-install.png) | Root-level installation confirmed |

## Impact

- Arbitrary package installation as root during a routine driver install.
- Persistence: the malicious package's maintainer scripts run with full privileges.
- Can be chained with a poisoned/MITM'd apt repository for remote delivery.

## Recommended fix

Use a fixed allowlist instead of a broad regex — see
[`code/fixed.py`](code/fixed.py). The project's existing `driver_packages`
dictionary should be the single source of truth:

```python
_ALLOWLISTED_PACKAGES = frozenset([
    "nvidia-driver",
    "nvidia-tesla-470-driver",
    "xserver-xorg-video-nouveau",
])
```

Compare [`code/vulnerable.py`](code/vulnerable.py) (as shipped) with
[`code/fixed.py`](code/fixed.py) (proposed). This follows the "accept known good"
principle and removes the CWE-20 exposure entirely.
