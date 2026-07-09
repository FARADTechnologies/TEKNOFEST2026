# NVIDIA Installer — TOCTOU Race in `move_conf_if_dest_absent()`

| | |
|---|---|
| **Application** | Pardus NVIDIA Installer (`pardus-nvidia-installer`) |
| **Component** | `src/package.py` → `move_conf_if_dest_absent()` (used by `disable_sec_gpu()` / `enable_sec_gpu()`) |
| **Vulnerability** | Time-of-check to time-of-use (TOCTOU) race → symlink attack on `/etc` |
| **CWE** | CWE-362 (Race Condition), CWE-59 (Link Following) |
| **Severity** | High |
| **CVSS 3.1** | 7.0 — `AV:L/AC:H/PR:L/UI:R/S:U/C:H/I:H/A:H` (approximate) |
| **Target** | Pardus GNU/Linux 25 ("yirmibes"), `pardus-nvidia-installer` v2.0.0 |
| **Status** | Reported via the official TEKNOFEST contest channel |
| **Discovered** | 2026-07-08 |

## Summary

`move_conf_if_dest_absent()` moves a modprobe config file only if the destination
does not already exist. It checks `os.path.isfile(src)` and `not os.path.isfile(dst)`
(the **CHECK**), then calls `os.replace(src, dst)` (the **USE**):

```python
def move_conf_if_dest_absent(src, dst):
    if not (os.path.isfile(src) and not os.path.isfile(dst)):
        return False
    try:
        os.replace(src, dst)   # USE — happens after the CHECK
        return True
    except OSError as e:
        ...
```

Between CHECK and USE there is a race window. A local process can delete `src`
(e.g. `/etc/modprobe.d/nvidia.conf`) and replace it with a **symlink** pointing at a
critical file such as `/etc/passwd` or `/etc/shadow`. Because `package.py` runs as
root, `os.replace()` then moves the symlink target — destroying or relocating the
critical file.

## Attack scenario

1. Attacker continuously replaces `/etc/modprobe.d/nvidia.conf` with a symlink to
   `/etc/shadow` (see [`poc/toctou-race.py`](poc/toctou-race.py)).
2. Victim clicks "Apply Changes" to enable/disable the secondary GPU.
3. If the swap lands inside the race window, `os.replace()` moves `/etc/shadow`.
4. `/etc/shadow` disappears → all logins break (denial of service), or the file is
   relocated to an attacker-readable path (information disclosure).

| Symlink target | Effect |
|----------------|--------|
| `/etc/shadow` | password hashes moved/destroyed, logins break |
| `/etc/passwd` | account database relocated, system unusable |

## Recommended fix

Refuse symlinks explicitly and make the move atomic — see
[`code/fixed.py`](code/fixed.py):

```python
if os.path.islink(src) or os.path.islink(dst):
    return False      # never follow a symlink
```

Compare [`code/vulnerable.py`](code/vulnerable.py) with
[`code/fixed.py`](code/fixed.py).
