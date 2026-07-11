# NVIDIA Installer — Unvalidated `pins`/`removals` Passed to `apt-get`

| | |
|---|---|
| **Application** | Pardus NVIDIA Installer (`pardus-nvidia-installer`) |
| **Component** | `src/package.py` → `install_nvidia()` |
| **Vulnerability** | Trust-boundary bypass — `pins`/`removals` reach `apt-get` without re-validation |
| **CWE** | CWE-20 (Improper Input Validation) |
| **Severity** | Medium |
| **CVSS 3.1** | 5.0 — `AV:L/AC:H/PR:H/UI:N/S:U/C:L/I:H/A:L` (approximate) |
| **Target** | Pardus GNU/Linux 25 ("yirmibes"), `pardus-nvidia-installer` v2.0.0 |
| **Status** | Reported via the official TEKNOFEST contest channel |
| **Discovered** | 2026-07-08 |

## Summary

`install_nvidia()` validates the user-supplied `packages` list with
`_is_allowed_package()`, but the `pins` and `removals` lists returned by
`_nvidia_stack_realign()` are appended to the `apt-get install` command line
**without any further validation**:

```python
cmds = [
    ["apt-get", "install", "-yq", "--allow-downgrades", "--",
     *packages, *pins, *removals],   # pins / removals are NOT validated
    ["apt-get", "autoremove", "-yq"],
]
```

`_nvidia_stack_realign()` builds those lists from the apt cache. If the cache is
manipulated (a poisoned repository, or tampered `/var/cache/apt/` files), malicious
package names could enter `pins`/`removals` and be acted on as root.

## Why it's Medium, not Critical

Both cache-manipulation paths require root in the first place, so direct exploitation
is hard. The finding matters as **defence in depth**: validation must be applied
consistently along the whole data flow, so this cannot become a link in a larger
chain (e.g. combined with a path-traversal that reaches the cache).

## Recommended fix

Validate every element of `pins` and `removals` before they reach `apt-get` — see
[`code/fixed.py`](code/fixed.py). Pins must match `name=version` with an allowlisted
name and a valid version; removals must be allowlisted names. Compare with
[`code/vulnerable.py`](code/vulnerable.py).
