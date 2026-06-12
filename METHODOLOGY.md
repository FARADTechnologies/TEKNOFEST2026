# Methodology & Lab Environment

How the TEKNOFEST / Pardus 2026 source-level audit was carried out: the target, the
test environment, the process, and how severities were assigned.

## Objective

Find security vulnerabilities in the shipped source code of default Pardus
applications — focusing on privileged helpers (PolicyKit / `pkexec`), file handling,
and input validation — and document each with a reproducible proof of concept and a
concrete, minimal fix. This is the deliverable expected by the contest's
*Öneri / Hata Yakalama* (Suggestion / Bug-Hunting) category.

## Target

- **System:** Pardus GNU/Linux **25 ("yirmibes")** (TÜBİTAK BİLGEM).
- **Applications:**
  - Pardus Software Center (`pardus-software`)
  - Pardus Domain Joiner (`pardus-domain-joiner`, `pardus-lib-domain-joiner`)
  - Pardus NVIDIA Installer (`pardus-nvidia-installer`, v2.0.0)
  - Pardus My Computer (`pardus-mycomputer`)

These are default, user-facing Python/GTK applications, several of which run
privileged helpers via PolicyKit — a high-value attack surface present on every
installation.

## Test environment

- **Virtual machines:** VirtualBox guests running clean Pardus 25 installations, with
  snapshots before each test so a modified system (symlinks, altered `/etc/hosts`,
  installed PoC packages) can be rolled back cleanly.
- **Source under test:** the shipped sources under `/usr/share/pardus/<app>/src/` and
  `/usr/lib/python3/dist-packages/`, plus the PolicyKit action files under
  `/usr/share/polkit-1/actions/` and `/var/lib/polkit-1/localauthority/`.
- **Tooling:** a text editor for reading sources, `journalctl` for authorization
  evidence, `dpkg`/`dpkg-deb` for package tests, and the applications' own GUIs. No
  third-party exploitation frameworks.

## Process

1. **Select** a default application with a privileged helper.
2. **Read the source** — how external commands are built, how files are opened, how
   user input reaches `apt`, `/etc`, LDAP or the hosts file; review the `.policy`,
   `.pkla` and `.rules` authorization settings (`allow_*`, `auth_admin_keep`,
   `ResultAny`).
3. **Reproduce** the suspected issue on a snapshot VM with a minimal PoC
   (`poc/` in each finding).
4. **Confirm** with evidence (screenshots, `journalctl`).
5. **Propose a fix** — a minimal, concrete change, shown as `code/fixed.*` next to the
   shipped `code/vulnerable.*`.
6. **Disclose responsibly** through the official contest channel before publication
   (see [SECURITY.md](SECURITY.md)).

## Severity scale

Each finding records a **CWE** identifier and an approximate **CVSS 3.1** base score,
alongside a qualitative level:

| Level | Meaning |
|-------|---------|
| 🔴 **Critical** | Root code execution, or privileged-helper abuse with little/no authentication. |
| 🟠 **High** | Disables a protection mechanism, corrupts system files, or injects into trusted data (hosts, LDAP). |
| 🟡 **Medium** | Authorization/validation weakness exploitable under constrained conditions. |
| 🟢 **Low–Medium** | Local exposure or robustness issue with limited blast radius. |

CVSS vectors are given per finding. Some are marked *approximate*: they summarise
impact for a default Pardus desktop rather than a single authoritative score.

## Evidence

Screenshots are captured on a live Pardus 25 system and stored under each finding's
`evidence/` folder, named by order. Only material that demonstrates the issue is
included; data visible during testing that is not relevant was excluded. The local
test account visible in some captures (`redbith`) is a throwaway VM user.
