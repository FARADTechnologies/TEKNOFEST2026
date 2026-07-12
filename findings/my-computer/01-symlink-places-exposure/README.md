# My Computer — Home-Directory Symlinks Exposed as Browsable "Places"

| | |
|---|---|
| **Application** | Pardus My Computer (`pardus-mycomputer`) |
| **Component** | Home-directory enumeration → "Places" sidebar |
| **Vulnerability** | Symlinks in the home directory are surfaced as navigable places; a symlink to `/etc` (or `/`) makes system directories browsable from the trusted UI |
| **CWE** | CWE-59 (Improper Link Resolution / Link Following) |
| **Severity** | Low–Medium |
| **CVSS 3.1** | 4.0 — `AV:L/AC:L/PR:L/UI:R/S:U/C:H/I:N/A:N` (approximate) |
| **Target** | Pardus GNU/Linux 25 ("yirmibes"), `pardus-mycomputer` |
| **Status** | Reported via the official TEKNOFEST contest channel |
| **Discovered** | 2026-07 |

## Summary

My Computer lists the user's home directory and turns entries into "Places" shortcuts.
It does not distinguish a real directory from a **symlink**. A symlink planted in the
home directory — for example by extracting a crafted archive, or by social
engineering — that points at `/etc` (or `/`) therefore appears as a normal, trusted
shortcut inside My Computer. Opening it browses straight into the system directory.

## Attack scenario

```bash
ln -s /etc /home/$USER/EvilSys     # planted symlink
pardus-mycomputer                  # "EvilSys" now appears as a Place
```

Clicking "EvilSys" opens `/etc` in the file manager — exposing the full system
configuration tree (`apt`, `ldap`, `ssh`, `credstore`, …) from an application the
user trusts as a safe "My Computer" view. Sensitive files remain protected by their
own permissions (e.g. `credstore.encrypted` shows access-denied), but the finding
normalises navigation into system areas and can be used to mislead a user. See
[`poc/symlink-places-exposure.sh`](poc/symlink-places-exposure.sh).

### Evidence

| File | Shows |
|------|-------|
| [`01-symlink-and-mycomputer.png`](evidence/01-symlink-and-mycomputer.png) | Creating `EvilSys -> /etc` and launching My Computer |
| [`02-evilsys-in-places.png`](evidence/02-evilsys-in-places.png) | "EvilSys" listed as a Place (Thunar confirms it is a link to `/etc`) |
| [`03-etc-exposed.png`](evidence/03-etc-exposed.png) | Clicking it opens the full `/etc` tree |

## Recommended fix

- Detect symlinks when enumerating the home directory (`os.path.islink()`), and either
  skip them or clearly mark them as links with their resolved target.
- Do not promote arbitrary home-directory symlinks to trusted "Places" shortcuts;
  restrict Places to a known set of standard user directories (Desktop, Documents,
  Downloads, …).
- Optionally warn when a shortcut resolves outside the user's home.
