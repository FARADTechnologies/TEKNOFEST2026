# Domain Joiner — LDAP Injection in `check_computer_exists_in_ad()`

| | |
|---|---|
| **Application** | Pardus Domain Joiner (`pardus-lib-domain-joiner`) |
| **Component** | `domain_joiner_ldap.py` → `check_computer_exists_in_ad()` |
| **Vulnerability** | Hostname interpolated directly into an LDAP filter → LDAP injection |
| **CWE** | CWE-90 (LDAP Injection) |
| **Severity** | High |
| **CVSS 3.1** | 8.1 — `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N` |
| **Affected** | `pardus-lib-domain-joiner <= 0.2.8` |
| **Target** | Pardus GNU/Linux 25 ("yirmibes") |
| **Status** | Reported via the official TEKNOFEST contest channel |
| **Discovered** | 2026-06-21 |

## Summary

The hostname is placed straight into an LDAP search filter with no escaping:

```python
def check_computer_exists_in_ad(self, hostname):
    search_filter = f"(cn={hostname})"   # <-- unescaped user input
    result = self.conn.search_s(search_base, ldap.SCOPE_SUBTREE, search_filter)
```

Special LDAP metacharacters (`*`, `)`, `(`, `|`) in the hostname let an attacker
rewrite the filter.

## Attack scenario

Hostname `*)(uid=*` produces the filter `(cn=*)(uid=*)`, returning **every object**
in the directory. A payload like `*)(|(uid=*)(userPassword=*)` can probe for
attributes across the tree — information disclosure from Active Directory
(users, groups, computers, policy). See
[`poc/ldap-injection-demo.py`](poc/ldap-injection-demo.py).

## Recommended fix

Escape the hostname with `ldap.filter.escape_filter_chars()` and/or validate it
against a strict hostname pattern — see [`code/fixed.py`](code/fixed.py). Compare with
[`code/vulnerable.py`](code/vulnerable.py).
