# Proposed fix — src/SysActions.py (correctsourceslist)
#
# Skip symlinks before touching any file in sources.list.d/.

for slist in os.listdir(sdir):
    filepath = os.path.join(sdir, slist)

    if os.path.islink(filepath):
        print(f"WARNING: skipping symbolic link: {filepath}", file=sys.stderr)
        continue

    # ... read and comment out entries ...
    with open(filepath, "w") as swrite:
        swrite.writelines(commented)
