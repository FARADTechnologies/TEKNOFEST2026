# NVIDIA Installer — PolicyKit Privilege Retention (`auth_admin_keep`) and Over-Permissive `.pkla`

| | |
|---|---|
| **Application** | Pardus NVIDIA Installer (`pardus-nvidia-installer`) |
| **Component** | `tr.org.pardus.pkexec.pardus-nvidia-installer.policy` + `pardus-nvidia-installer-group.pkla` |
| **Vulnerability** | Privilege retention via `auth_admin_keep`; group members get passwordless root via `ResultAny=yes` |
| **CWE** | CWE-269 (Improper Privilege Management) |
| **Severity** | High |
| **CVSS 3.1** | 7.3 — `AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` (approximate) |
| **Target** | Pardus GNU/Linux 25 ("yirmibes"), `pardus-nvidia-installer` v2.0.0 |
| **Status** | Reported via the official TEKNOFEST contest channel |
| **Discovered** | 2026-07-08 |

## Summary

Two PolicyKit problems combine to weaken authentication for a root action:

1. **`auth_admin_keep`** on `allow_active` — once the user authenticates, the
   authorization is cached (PolicyKit default ~5 minutes). During that window,
   `package.py` can be re-run via `pkexec` **without any password**. A bystander
   with physical access (shared/lab machine) can act as root after the user steps
   away. See [`code/vulnerable.policy.xml`](code/vulnerable.policy.xml).

2. **`ResultAny=yes`** in the group `.pkla` — any user added to the
   `pardus-nvidia-installer` group can run the action with **no authentication at
   all**, from any session type. See [`code/vulnerable.pkla`](code/vulnerable.pkla).

Combined with the allowlist bypass ([finding 01](../01-broad-regex-allowlist-bypass/)),
this means an attacker who can join the group installs arbitrary `nvidia-*` packages
as root, silently.

## Evidence

| File | Shows |
|------|-------|
| [`01-policy-auth-admin-keep.png`](evidence/01-policy-auth-admin-keep.png) | `grep` of the policy showing `auth_admin_keep` |
| [`02-policy-file.png`](evidence/02-policy-file.png) | The full `.policy` file |
| [`03-pkla-resultany-yes.png`](evidence/03-pkla-resultany-yes.png) | The `.pkla` with `ResultAny=yes` |

## Recommended fix

- Use `auth_admin` (not `auth_admin_keep`) so every privileged action re-prompts —
  see [`code/fixed.policy.xml`](code/fixed.policy.xml).
- Replace the permissive `.pkla` with a modern polkit **rule** that requires
  `auth_admin` even for group members — see [`code/fixed.rules`](code/fixed.rules)
  (polkit 126 compatible).
