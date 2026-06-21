# Domain Joiner — Newline Injection into `/etc/hosts`

| | |
|---|---|
| **Application** | Pardus Domain Joiner (`pardus-lib-domain-joiner`) |
| **Component** | `config_manager.py` → `update_hosts_file()` |
| **Vulnerability** | Unsanitized domain name written to `/etc/hosts` → extra attacker-controlled lines |
| **CWE** | CWE-93 (CRLF/Newline Injection), CWE-74 (Injection) |
| **Severity** | High |
| **CVSS 3.1** | 8.5 — `AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N` |
| **Affected** | `pardus-lib-domain-joiner <= 0.2.8` |
| **Target** | Pardus GNU/Linux 25 ("yirmibes") |
| **Status** | Reported via the official TEKNOFEST contest channel |
| **Discovered** | 2026-06-21 |

## Summary

`update_hosts_file()` builds a hostname line from the user-supplied computer name and
domain and writes it to `/etc/hosts` with no sanitization:

```python
full_hostname = f"{comp_name}.{domain}" if domain else comp_name
new_entry = f"127.0.1.1 {full_hostname} {comp_name}"
...
with open(hosts_file, "w") as file:
    file.writelines(new_hosts_file)
```

If the domain contains a newline, the attacker injects **additional lines** into
`/etc/hosts`.

## Attack scenario

Domain value:

```
example.com\n127.0.0.1 attacker.com
```

Resulting `/etc/hosts`:

```
127.0.1.1 evil.example.com
127.0.0.1 attacker.com evil
```

Now `attacker.com` resolves to `127.0.0.1` → **DNS hijacking, phishing, MITM, or
blocking of critical domains**. See [`poc/hosts-injection.py`](poc/hosts-injection.py).

## Recommended fix

Reject control characters (`\n`, `\r`, `\t`) in the domain/computer name, or strip
them before building the line — see [`code/fixed.py`](code/fixed.py). Compare with
[`code/vulnerable.py`](code/vulnerable.py).
