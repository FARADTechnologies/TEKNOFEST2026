# As shipped — src/SysActions.py (correctsourceslist)
#
# Files in sources.list.d/ are opened for writing with no symlink check,
# so a symlink's target is written instead.

for slist in os.listdir(sdir):
    # ... read and comment out entries ...
    with open(os.path.join(sdir, slist), "w") as swrite:
        swrite.writelines(commented)   # <-- writes through a symlink
