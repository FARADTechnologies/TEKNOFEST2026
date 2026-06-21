# As shipped — src/Actions.py (cancel branch)
#
# The PID comes straight from argv and is killed with no validation.

elif cmd == "cancel":
    pid = int(sys.argv[2])
    os.kill(pid, signal.SIGKILL)   # <-- no check: any PID, killed as root
