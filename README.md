<div align="center">

# 🛡️ TEKNOFEST 2026 — Pardus Security Research

**Source-level security audit of core [Pardus GNU/Linux](https://www.pardus.org.tr/) applications**
Pardus Bug-Hunting & Suggestion Contest — *Öneri / Hata Yakalama Kategorisi*

![TEKNOFEST](https://img.shields.io/badge/TEKNOFEST-2026-0a3d62)
![Target](https://img.shields.io/badge/Target-Pardus_25_"yirmibes"-c0392b)
![Findings](https://img.shields.io/badge/Findings-10-2c3e50)
![Critical](https://img.shields.io/badge/Critical-2-b71c1c)
![High](https://img.shields.io/badge/High-5-e65100)
![Disclosure](https://img.shields.io/badge/Disclosure-Responsible-2ecc71)

</div>

---

## Overview

This repository documents a source-level security audit of four default **Pardus
GNU/Linux 25 ("yirmibes")** applications, carried out by team **FARADTechnologies**
for the 2026 Pardus Bug-Hunting & Suggestion contest. It is the continuation of our
2025 work — the companion repository
**[TEKNOFEST2025](https://github.com/FARADTechnologies/TEKNOFEST2025)**, which placed
**🥈 2nd at the TEKNOFEST 2025 international final**.

Where the 2025 round focused on observable GUI behaviour, 2026 goes into the shipped
Python sources, the PolicyKit (`polkit`) actions, and the privileged helpers — and
ships **runnable proof-of-concept scripts and side-by-side vulnerable/fixed code** for
every finding.

> **10 findings** — 🔴 2 Critical · 🟠 5 High · 🟡 2 Medium · 🟢 1 Low–Medium.

---

## 🔎 Findings at a glance

| Application | Finding | Severity |
|-------------|---------|:--------:|
| Domain Joiner | [Arbitrary process kill via PolicyKit scope creep](findings/domain-joiner/01-arbitrary-process-kill/) | ![Critical](https://img.shields.io/badge/-Critical-b71c1c) |
| NVIDIA Installer | [Broad-regex package validation (allowlist bypass)](findings/nvidia-installer/01-broad-regex-allowlist-bypass/) | ![Critical](https://img.shields.io/badge/-Critical-b71c1c) |
| Software Center | [Symlink check missing in `correctsourceslist()` → `/etc/passwd` corruption](findings/software-center/02-sysactions-symlink-sources-list/) | ![High](https://img.shields.io/badge/-High-e65100) |
| Domain Joiner | [`/etc/hosts` newline injection](findings/domain-joiner/02-hosts-newline-injection/) | ![High](https://img.shields.io/badge/-High-e65100) |
| Domain Joiner | [LDAP injection](findings/domain-joiner/03-ldap-injection/) | ![High](https://img.shields.io/badge/-High-e65100) |
| NVIDIA Installer | [TOCTOU race in `move_conf_if_dest_absent()`](findings/nvidia-installer/02-toctou-move-conf-race/) | ![High](https://img.shields.io/badge/-High-e65100) |
| NVIDIA Installer | [PolicyKit privilege retention (`auth_admin_keep`)](findings/nvidia-installer/03-policykit-auth-admin-keep/) | ![High](https://img.shields.io/badge/-High-e65100) |
| Software Center | [AutoAptUpdate PolicyKit auth bypass](findings/software-center/01-autoaptupdate-polkit-auth-bypass/) | ![Medium](https://img.shields.io/badge/-Medium-f9a825) |
| NVIDIA Installer | [Unvalidated `pins`/`removals` to `apt-get`](findings/nvidia-installer/04-pins-removals-trust-boundary/) | ![Medium](https://img.shields.io/badge/-Medium-f9a825) |
| My Computer | [Home symlinks exposed as browsable Places](findings/my-computer/01-symlink-places-exposure/) | ![Low-Med](https://img.shields.io/badge/-Low--Med-388e3c) |

Full table with CWE and CVSS: **[findings/](findings/)**.

---

## 🗂️ Repository layout

Each finding is self-contained — write-up, proof-of-concept **scripts in their real
language**, the vulnerable code and the proposed fix, and evidence:

```
TEKNOFEST2026/
├── README.md · METHODOLOGY.md · SECURITY.md · CHRONOLOGY.md
├── findings/
│   ├── README.md                         ← index (CWE · severity · CVSS)
│   ├── software-center/ · domain-joiner/ · nvidia-installer/ · my-computer/
│   │   └── NN-<finding>/
│   │       ├── README.md                 ← English write-up
│   │       ├── poc/        *.py · *.sh    ← runnable proof-of-concept
│   │       ├── code/       vulnerable.* · fixed.*   (Python · XML policy · pkla · rules)
│   │       └── evidence/   *.png
│   └── nvidia-installer/01-.../artifacts/ ← PoC .deb + extracted postinst (see its README)
├── reports/      ← full audit reports as clean PDFs (original 2026 dates)
└── submissions/  ← the original contest reports (Turkish, as sent; anonymized)
```

**Languages in this repo:** Python (PoC + patched logic), Bash (end-to-end PoC
scripts), PolicyKit XML / `.pkla` / `.rules` (authorization fixes).

---

## 🔐 Responsible disclosure

All findings were reported to Pardus through the official contest channel **before**
publication, and this repository is released afterwards for educational purposes.
Proof-of-concept material is minimal and exists only to demonstrate impact and justify
the fixes — see **[SECURITY.md](SECURITY.md)**. The one included PoC package is
**harmless** and carries a [warning](findings/nvidia-installer/01-broad-regex-allowlist-bypass/artifacts/README.md).

The research method and test environment are described in **[METHODOLOGY.md](METHODOLOGY.md)**.

<div align="center">
<sub>Target: Pardus GNU/Linux 25 · TÜBİTAK BİLGEM — reported via the official contest channel · continuation of <a href="https://github.com/FARADTechnologies/TEKNOFEST2025">TEKNOFEST2025</a> (🥈 2nd place)</sub>
</div>
