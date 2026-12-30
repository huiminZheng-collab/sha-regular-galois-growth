"""Regenerate exact small checks in memory and compare them to expected.txt."""
import subprocess
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("assertions are required")
where = Path(__file__).resolve().parent
out = []
for example in ("intersection.py", "geo-pressure.py", "counter17.py", "lifts17.py"):
    result = subprocess.run([sys.executable, "-B", "-X", "utf8", str(where / example)],
                            check=True, stdout=subprocess.PIPE, cwd=where)
    out += ["[" + example + "]", *result.stdout.decode("utf-8").splitlines()]
print("\n".join(out))
if out != (where / "expected.txt").read_text(encoding="utf-8").splitlines():
    raise RuntimeError("output mismatch")
print("All finite checks matched. No arithmetic realization was computed.")
