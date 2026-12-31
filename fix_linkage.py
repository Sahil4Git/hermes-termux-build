"""Point stable-ABI extensions at the payload's exact libpython instead of its libpython3.so stub.

libpython3.so only forwards to libpython3.X.so. The upstream check refuses it, although earlier
builds of the same components carry the exact name. Any other libpython is still refused.
"""
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text(encoding="utf-8")
old = '    foreign = [name for name in needed if name.startswith("libpython") and name != soname]\n'
new = '''    stub = "libpython3.so"
    if stub in needed and soname.startswith("libpython3."):
        if soname in needed:
            subprocess.run(["patchelf", "--remove-needed", stub, str(extension)], check=True)
        else:
            subprocess.run(["patchelf", "--replace-needed", stub, soname, str(extension)], check=True)
        print(f"  stub {stub} -> {soname}", flush=True)
        link_extension(extension, library)
        return True
'''
if text.count(old) != 1:
    sys.exit("fix_linkage: the upstream file changed, not patching")
path.write_text(text.replace(old, new + old), encoding="utf-8")
print("fix_linkage: applied")
