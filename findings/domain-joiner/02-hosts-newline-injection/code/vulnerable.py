# As shipped — config_manager.py (update_hosts_file)
#
# The domain is interpolated straight into the hosts line with no sanitization.

def update_hosts_file(comp_name, domain=None):
    full_hostname = f"{comp_name}.{domain}" if domain else comp_name
    new_entry = (
        f"127.0.1.1 {full_hostname} {comp_name}"
        if domain else f"127.0.1.1 {comp_name}"
    )

    # ... build new_hosts_file ...
    with open(hosts_file, "w") as file:
        file.writelines(new_hosts_file)   # <-- newline in domain => extra lines
