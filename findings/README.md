# Findings

Ten findings across four default Pardus applications, from the TEKNOFEST / Pardus
Bug-Hunting & Suggestion Contest 2026. Target: **Pardus GNU/Linux 25 ("yirmibes")**.

Each finding folder contains an English write-up (`README.md`), runnable proof-of-concept
scripts (`poc/`), the vulnerable and proposed-fixed code side by side (`code/`), and,
where available, screenshot evidence (`evidence/`).

## Software Center (`pardus-software`)

| # | Finding | CWE | Severity | CVSS |
|---|---------|-----|:--------:|:----:|
| [01](software-center/01-autoaptupdate-polkit-auth-bypass/) | AutoAptUpdate PolicyKit authentication bypass (`allow_active=yes`) | CWE-862, CWE-285 | 🟡 Medium | 5.3 |
| [02](software-center/02-sysactions-symlink-sources-list/) | Missing symlink check in `correctsourceslist()` → `/etc/passwd` corruption | CWE-59 | 🟠 High | 7.1 |

## Domain Joiner (`pardus-domain-joiner`)

| # | Finding | CWE | Severity | CVSS |
|---|---------|-----|:--------:|:----:|
| [01](domain-joiner/01-arbitrary-process-kill/) | Arbitrary process kill via PolicyKit scope creep | CWE-269, CWE-863 | 🔴 Critical | 8.8 |
| [02](domain-joiner/02-hosts-newline-injection/) | Newline injection into `/etc/hosts` | CWE-93, CWE-74 | 🟠 High | 8.5 |
| [03](domain-joiner/03-ldap-injection/) | LDAP injection in `check_computer_exists_in_ad()` | CWE-90 | 🟠 High | 8.1 |

## NVIDIA Installer (`pardus-nvidia-installer`)

| # | Finding | CWE | Severity | CVSS |
|---|---------|-----|:--------:|:----:|
| [01](nvidia-installer/01-broad-regex-allowlist-bypass/) | Broad regex package validation (allowlist bypass) | CWE-20 | 🔴 Critical | 8.4 |
| [02](nvidia-installer/02-toctou-move-conf-race/) | TOCTOU race in `move_conf_if_dest_absent()` | CWE-362, CWE-59 | 🟠 High | 7.0 |
| [03](nvidia-installer/03-policykit-auth-admin-keep/) | PolicyKit privilege retention (`auth_admin_keep`) + permissive `.pkla` | CWE-269 | 🟠 High | 7.3 |
| [04](nvidia-installer/04-pins-removals-trust-boundary/) | Unvalidated `pins`/`removals` passed to `apt-get` | CWE-20 | 🟡 Medium | 5.0 |

## My Computer (`pardus-mycomputer`)

| # | Finding | CWE | Severity | CVSS |
|---|---------|-----|:--------:|:----:|
| [01](my-computer/01-symlink-places-exposure/) | Home-directory symlinks exposed as browsable Places | CWE-59 | 🟢 Low–Med | 4.0 |

## Summary

**10 findings** — 🔴 2 Critical · 🟠 5 High · 🟡 2 Medium · 🟢 1 Low–Medium.

Recurring root causes: PolicyKit misconfiguration (privilege retention / missing
authentication), missing symlink checks (link-following), and inconsistent input
validation (injection / allowlist bypass).

## Severity legend

| | |
|---|---|
| 🔴 **Critical** | Root code execution or privileged-helper abuse with little/no authentication. |
| 🟠 **High** | Disables a protection mechanism, corrupts system files, or injects into trusted data. |
| 🟡 **Medium** | Authorization/validation weakness exploitable under constrained conditions. |
| 🟢 **Low–Medium** | Local exposure / robustness issue with limited blast radius. |

CVSS scores are CVSS 3.1 base scores; some are approximate. See
[../METHODOLOGY.md](../METHODOLOGY.md).
