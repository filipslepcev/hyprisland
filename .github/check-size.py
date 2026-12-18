"""Check uncompressed sizes in the Git index without reading file contents."""
import subprocess
import sys

tree = subprocess.check_output(["git", "write-tree"]).strip().decode()
entries = subprocess.check_output(["git", "ls-tree", "-rlz", tree])
total = 0
failed = False
for entry in entries.split(b"\0"):
    if not entry:
        continue
    meta, path = entry.split(b"\t", 1)
    _, kind, _, raw_size = meta.split()
    if kind != b"blob":
        continue
    size = int(raw_size)
    total += size
    if size > 100 * 1024:
        print(f"{path!r}: {size} bytes (limit 512 KiB)", file=sys.stderr)
    if size > 512 * 1024:
        failed = True

print(f"Snapshot: {total / 1024:.1f} KiB")
if total > 10 * 1024**2:
    print("Snapshot exceeds 10 MiB (limit 25 MiB)", file=sys.stderr)
sys.exit(1 if failed or total > 25 * 1024**2 else 0)
