# Proposed fix — domain_joiner_ldap.py
#
# Escape LDAP metacharacters and validate the hostname format.

import re
import ldap.filter

_HOSTNAME_RE = re.compile(r"^[a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?$")


def check_computer_exists_in_ad(self, hostname):
    if not _HOSTNAME_RE.match(hostname):
        raise ValueError("invalid hostname")

    safe_hostname = ldap.filter.escape_filter_chars(hostname)
    search_filter = f"(cn={safe_hostname})"
    result = self.conn.search_s(
        search_base, ldap.SCOPE_SUBTREE, search_filter
    )
    return result
