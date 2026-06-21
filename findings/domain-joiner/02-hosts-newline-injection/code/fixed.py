# Proposed fix — config_manager.py (update_hosts_file)
#
# Reject control characters in comp_name/domain before writing to /etc/hosts.

def update_hosts_file(comp_name, domain=None):
    for value in (comp_name, domain):
        if value and any(c in value for c in ("\n", "\r", "\t")):
            raise ValueError("hostname/domain contains invalid characters")

    full_hostname = f"{comp_name}.{domain}" if domain else comp_name
    # Defense in depth: also strip, in case validation is bypassed upstream.
    full_hostname = full_hostname.replace("\n", "").replace("\r", "")

    new_entry = (
        f"127.0.1.1 {full_hostname} {comp_name}"
        if domain else f"127.0.1.1 {comp_name}"
    )
    # ... build new_hosts_file ...
    with open(hosts_file, "w") as file:
        file.writelines(new_hosts_file)
