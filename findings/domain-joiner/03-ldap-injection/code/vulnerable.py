# As shipped — domain_joiner_ldap.py
#
# hostname is interpolated into the LDAP filter without escaping.

def check_computer_exists_in_ad(self, hostname):
    search_filter = f"(cn={hostname})"          # <-- LDAP injection
    result = self.conn.search_s(
        search_base, ldap.SCOPE_SUBTREE, search_filter
    )
    return result
