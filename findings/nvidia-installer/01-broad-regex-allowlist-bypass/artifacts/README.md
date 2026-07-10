# ⚠️ Proof-of-Concept artifact — read before touching

This folder contains the demonstration package used to prove the allowlist bypass.

| File | What it is |
|------|------------|
| `nvidia-poc-backdoor_9.9.9_all.deb` | The PoC package. Its name starts with `nvidia-`, so the vulnerable `_is_allowed_package()` accepts it. |
| `postinst` | The maintainer script inside the `.deb` (extracted here as plain text so you can read it without installing). |
| `control` | The package's control metadata (extracted as plain text). |

## Is it dangerous?

**No.** Despite the deliberately scary name ("backdoor"), this package is harmless:

- Its `data.tar` contains **no files** — only empty directories. It installs no binary.
- Its `postinst` only **writes a marker file** to `/tmp/PARDUS_POC_SUCCESS_<timestamp>`
  and prints a message. There is no payload, no network activity, no persistence.
- The marker simply proves that the package's script ran **as root**, which is the
  whole point of the finding.

The name alone may cause some antivirus engines to flag the file. It is kept here,
unmodified, as the authentic evidence that was submitted to the contest.

## Do not install it on a machine you care about

It is intended only for an **authorized, disposable Pardus test VM**. Installing any
package runs its maintainer scripts as root. Even though this one is benign, treat it
as you would any PoC: isolated VM, snapshots, no production systems.

## What `postinst` does (for reference)

```bash
POC_FILE="/tmp/PARDUS_POC_SUCCESS_$(date +%s)"
echo "PARDUS NVIDIA INSTALLER PoC - $(date)" > "$POC_FILE"
echo "Installed by user: $SUDO_USER" >> "$POC_FILE"
echo "Install PID: $$" >> "$POC_FILE"
```

That is the entire effect: a timestamped text file in `/tmp`. Nothing else.
