"""Reproduce the finite checks accompanying the paper. Python 3 and NumPy."""
from pathlib import Path
import os
import subprocess
import sys

if not __debug__ or os.environ.get("PYTHONOPTIMIZE", "") not in ("", "0"):
    raise SystemExit("Run Python without optimization. The checks use assertions.")

root = Path(__file__).resolve().parent
for stem in ("flag", "cuts", "transfer23", "examples/checks", "examples/twolines"):
    file = root / (stem + ".py")
    expected = file.with_suffix(".out").read_text(encoding="utf-8-sig")
    result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(file)],
        cwd=file.parent, encoding="utf8", stdout=subprocess.PIPE, check=True
    )
    if result.stdout.strip() != expected.strip():
        raise SystemExit("Output mismatch in " + stem)
    print("matched", file.name)
    print(result.stdout.strip())
print("No arithmetic Sha computation. All local identities and saved outputs checked.")

