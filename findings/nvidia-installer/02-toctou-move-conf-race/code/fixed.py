# Proposed fix — src/package.py
#
# Reject symlinks on both ends and perform the move via a temporary hard link
# so the operation cannot be redirected through a swapped symlink.

import os
import sys


def move_conf_if_dest_absent_fixed(src, dst):
    # Never follow a symlink for src or dst.
    if os.path.islink(src):
        print("move conf: refusing to move symlink: {}".format(src), file=sys.stderr)
        return False
    if os.path.islink(dst):
        print("move conf: refusing symlink destination: {}".format(dst), file=sys.stderr)
        return False

    if not os.path.isfile(src):
        return False
    if os.path.exists(dst):
        return False

    tmp_dst = dst + ".tmp"
    try:
        os.link(src, tmp_dst)      # hard link (follows no symlink)
        os.rename(tmp_dst, dst)    # atomic rename into place
        os.unlink(src)             # remove the original
        return True
    except OSError as e:
        try:
            if os.path.exists(tmp_dst):
                os.unlink(tmp_dst)
        except OSError:
            pass
        print(
            "move conf: failed to move {} -> {}: {}".format(src, dst, e),
            file=sys.stderr,
        )
        return False
