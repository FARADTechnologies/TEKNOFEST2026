# Domain Joiner — Arbitrary Process Kill via PolicyKit Scope Creep

| | |
|---|---|
| **Application** | Pardus Domain Joiner (`pardus-domain-joiner`, `pardus-lib-domain-joiner`) |
| **Component** | `src/Actions.py` → `cancel` command + `tr.org.pardus.pkexec.domain-joiner.policy` |
| **Vulnerability** | A privilege granted for "domain join" is abused to kill **any** process as root |
| **CWE** | CWE-269 (Improper Privilege Management), CWE-863 (Incorrect Authorization) |
| **Severity** | Critical |
| **CVSS 3.1** | 8.8 — `AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` |
| **Affected** | `pardus-domain-joiner <= 0.5.4`, `pardus-lib-domain-joiner <= 0.2.8` |
| **Target** | Pardus GNU/Linux 25 ("yirmibes") |
| **Status** | Reported via the official TEKNOFEST contest channel |
| **Discovered** | 2026-06-21 |

## Summary

`Actions.py` runs as root via `pkexec`. Its `cancel` sub-command takes a PID from the
command line and kills it with **no validation whatsoever**:

```python
elif cmd == "cancel":
    pid = int(sys.argv[2])
    os.kill(pid, signal.SIGKILL)   # no check that the PID is a join process
```

The PolicyKit action that authorizes `Actions.py` uses `auth_self_keep`, so after the
user authenticates once (e.g. by clicking "Join"), the authorization is cached for
~5 minutes. Within that window the attacker can invoke `cancel <PID>` repeatedly, with
no further prompt, to kill **any** process as root — the scope of the granted
privilege ("join the domain") does not match what the code actually does ("kill an
arbitrary process").

## Attack scenario

```bash
# authenticate once via the GUI "Join" button (or pkexec directly)
pkexec /usr/share/pardus/pardus-domain-joiner/src/Actions.py cancel 1234

# within 5 minutes — NO re-authentication required:
pkexec /usr/share/pardus/pardus-domain-joiner/src/Actions.py cancel <sshd_PID>   # DoS
pkexec /usr/share/pardus/pardus-domain-joiner/src/Actions.py cancel 1            # target init
```

See [`poc/arbitrary-kill.sh`](poc/arbitrary-kill.sh) for a self-contained
demonstration against a throwaway `sleep` process.

### Evidence

| File | Shows |
|------|-------|
| [`01-arbitrary-process-kill.png`](evidence/01-arbitrary-process-kill.png) | A target process killed through `cancel` |
| [`02-domain-joiner-policy.png`](evidence/02-domain-joiner-policy.png) | The `.policy` using `auth_self_keep` |
| [`03-journal-no-reauth.png`](evidence/03-journal-no-reauth.png) | journald: multiple `cancel` executions, no re-authentication |
| [`04-kill-attempt.png`](evidence/04-kill-attempt.png) | Repeated kills within the cached window |

Journal excerpt (evidence): between `23:02:59` and `23:03:11`, `cancel 1` was executed
four times, none of which prompted for authentication.

## Recommended fix

1. Validate the PID in `cancel` (see [`code/fixed.py`](code/fixed.py)): confirm it is
   actually a join process and owned by the same user before killing it.
2. Harden the PolicyKit action: `auth_self_keep` → `auth_admin` — see
   [`code/vulnerable.policy.xml`](code/vulnerable.policy.xml).
