# Chronology — TEKNOFEST / Pardus 2026

Timeline of the 2026 source-level audit. Dates are taken from the analysis reports and
the timestamps embedded in the evidence screenshots. Target: Pardus GNU/Linux 25
("yirmibes").

| Date | Event |
|------|-------|
| **2026-06-20** | Observation: the `depo.pardus.org.tr` repository SSL certificate expires (a supply-chain hygiene note recorded during the Domain Joiner review). |
| **2026-06-21** | **Domain Joiner** audit — three findings: arbitrary process kill via PolicyKit scope creep (Critical), `/etc/hosts` newline injection (High), LDAP injection (High). |
| **2026-06-23** | **Software Center** audit — AutoAptUpdate PolicyKit auth bypass (Medium) and the `SysActions` symlink issue that corrupts `/etc/passwd` (High). |
| **2026-07-08** | **NVIDIA Installer** source audit (v2.0.0) — four findings: broad-regex allowlist bypass (Critical), TOCTOU race (High), PolicyKit `auth_admin_keep` retention (High), unvalidated `pins`/`removals` (Medium). |
| **2026-07-10** | NVIDIA PoC verified end-to-end: the harmless `nvidia-poc-backdoor` package installs as root through the installer. |
| **2026-07-12** | Domain Joiner arbitrary-kill PoC verified on a VM; journald confirms repeated privileged `cancel` calls with no re-authentication. |
| **2026-07** | **My Computer** finding — a home-directory symlink to `/etc` becomes a browsable "Place" (Low–Medium). |
| **2026** | All findings reported to Pardus through the official Bug-Hunting & Suggestion contest channel. |

This research is the continuation of the team's 2025 work — see the
**[TEKNOFEST2025](https://github.com/FARADTechnologies/TEKNOFEST2025)** repository
(🥈 2nd place, TEKNOFEST 2025 international final), where the Software Center
`AutoAptUpdate` component was first examined.
