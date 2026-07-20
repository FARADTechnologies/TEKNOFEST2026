# Security & Responsible Disclosure

## How these findings were handled

All vulnerabilities in this repository were discovered for the **2026 Pardus
Bug-Hunting & Suggestion contest** (*Öneri / Hata Yakalama*) and were **reported to
Pardus through the official contest channel before any public release**. The contest
is an authorized venue: findings go to the maintainers (TÜBİTAK BİLGEM) for triage.

This repository is published **after** that disclosure, for educational and portfolio
purposes. It documents authorized, responsible security research.

## About the proof-of-concept material

- The PoC scripts (`poc/`) and code snippets (`code/`) exist **only to demonstrate
  impact** and to justify the recommended fixes.
- They are written for an **authorized, disposable Pardus test VM**. Several of them
  modify system state (`/etc/hosts`, `/etc/passwd`, `sources.list.d/`, kill
  processes). **Snapshot the VM first.** Do not run them on any system you do not own
  or are not authorized to test — doing so may be illegal.
- The one included binary artifact —
  [`nvidia-poc-backdoor_9.9.9_all.deb`](findings/nvidia-installer/01-broad-regex-allowlist-bypass/artifacts/) —
  is **harmless** (it writes a `/tmp` marker and has no payload). Its name may trip
  antivirus heuristics; see the [warning](findings/nvidia-installer/01-broad-regex-allowlist-bypass/artifacts/README.md).

## Reporting a new issue in Pardus

This repository is an archive of past contest work, not a live disclosure channel. To
report a new vulnerability in Pardus, use the official Pardus / TÜBİTAK BİLGEM
channels:

- Pardus project site: <https://www.pardus.org.tr/>
- Pardus source and issue trackers: <https://github.com/pardus>

Please follow coordinated disclosure: report privately first and give the maintainers
time to fix before publishing.
