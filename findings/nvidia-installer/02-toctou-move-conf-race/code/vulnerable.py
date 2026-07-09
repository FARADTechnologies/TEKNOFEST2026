# As shipped — src/package.py (~lines 137-149), pardus-nvidia-installer v2.0.0
#
# TOCTOU: the isfile() checks and os.replace() are not atomic, and symlinks
# are never rejected.

import os
import sys


def move_conf_if_dest_absent(src, dst):
    """
    Move `src` to `dst`, but only if `dst` doesn't already exist.
    Returns True if it moved.
    """
    if not (os.path.isfile(src) and not os.path.isfile(dst)):   # CHECK
        return False
    try:
        os.replace(src, dst)                                    # USE
        return True
    except OSError as e:
        print(
            "move conf: failed to move {} -> {}: {}".format(src, dst, e),
            file=sys.stderr,
        )
        return False
