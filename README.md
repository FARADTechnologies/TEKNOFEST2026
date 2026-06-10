# TEKNOFEST 2026 — Pardus Security Research

Source-level security audit of core [Pardus GNU/Linux](https://www.pardus.org.tr/)
applications, carried out by team **FARADTechnologies** for the 2026 Pardus
Bug-Hunting & Suggestion contest (*Öneri / Hata Yakalama Kategorisi*).

Continuation of our 2025 work — see
**[TEKNOFEST2025](https://github.com/FARADTechnologies/TEKNOFEST2025)** (🥈 2nd place).

> **Status:** research in progress. Target: Pardus GNU/Linux 25 ("yirmibes").

## Scope

Reading the shipped Python sources and PolicyKit configuration of default Pardus
applications — the Software Center, Domain Joiner, NVIDIA Installer and My Computer —
for security vulnerabilities, with a reproducible proof of concept and a concrete fix
for each finding.

## Planned layout

```
TEKNOFEST2026/
├── README.md · METHODOLOGY.md · SECURITY.md · CHRONOLOGY.md
├── findings/<app>/NN-<finding>/   (write-up · poc/ · code/ · evidence/)
├── reports/                        (full audit reports, PDF)
└── submissions/                    (original contest reports, Turkish)
```
