# Proposed fix — src/Actions.py (cancel branch)
#
# Only allow killing a PID that is actually a join process AND owned by the
# same user that launched the action.

elif cmd == "cancel":
    pid = int(sys.argv[2])

    # 1. Is this really a join process?
    try:
        with open(f"/proc/{pid}/cmdline", "r") as f:
            cmdline = f.read()
        if "Actions.py" not in cmdline and "join" not in cmdline:
            print("ERROR: PID is not a valid join process", file=sys.stderr)
            sys.exit(1)
    except (FileNotFoundError, PermissionError):
        sys.exit(1)

    # 2. Does it belong to the same user?
    try:
        with open(f"/proc/{pid}/status", "r") as f:
            for line in f:
                if line.startswith("Uid:"):
                    uid = int(line.split()[1])
                    if uid != os.getuid():
                        print("ERROR: PID belongs to different user", file=sys.stderr)
                        sys.exit(1)
    except (FileNotFoundError, PermissionError):
        sys.exit(1)

    os.kill(pid, signal.SIGKILL)
