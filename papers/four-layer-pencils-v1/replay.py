"""Reproduce all five checks in a clean Python process each."""
from pathlib import Path
import subprocess
import sys
if not __debug__:
    raise RuntimeError("enable assertions")
here = Path(__file__).resolve().parent
for name in ("flag", "moment", "lifts", "exact", "edges"):
    expected = (here / (name + ".out")).read_text(encoding="utf-8")
    observed = subprocess.check_output(
        [sys.executable, "-I", "-B", name + ".py"], cwd=here,
        text=True, encoding="utf-8")
    if expected != observed:
        raise SystemExit(name + " output mismatch")
    print(name, "OK")
print("All checks passed.")
