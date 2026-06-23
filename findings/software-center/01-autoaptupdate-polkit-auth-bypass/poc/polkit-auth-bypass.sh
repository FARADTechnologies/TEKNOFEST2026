#!/usr/bin/env bash
# =============================================================
#  PoC: a non-sudo local user runs AutoAptUpdate as root with
#  no password, due to allow_active=yes / allow_inactive=yes.
#
#  FOR AUTHORIZED TESTING ONLY, on a disposable Pardus VM.
# =============================================================
ACTION=/usr/share/pardus/pardus-software/src/AutoAptUpdate.py

echo "[1] Create a normal user (not in sudo group)"
sudo useradd -m -s /bin/bash tester 2>/dev/null || true
echo "    (set a password if needed: sudo passwd tester)"

echo "[2] Confirm no sudo/admin membership"
id tester

echo "[3] Inspect the policy"
grep -A3 "autoaptupdate" /usr/share/polkit-1/actions/tr.org.pardus.pkexec.pardus-software.policy

echo "[4] As tester, run the privileged action via pkexec (expect NO prompt)"
su - tester -c "pkexec $ACTION; echo exit=\$?"

echo "[5] Compare: running it directly must fail with Permission denied"
su - tester -c "python3 $ACTION; echo exit=\$?"

echo "Done. pkexec exit=0 but direct exec denied => policy bypasses auth."
