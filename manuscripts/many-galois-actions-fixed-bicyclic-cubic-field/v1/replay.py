"""Compare finite tests with saved output. Option --search repeats prime discovery."""
if not __debug__: raise SystemExit("Assertions required. Disable Python optimization.")
from pathlib import Path
import subprocess,sys,hashlib
root=Path(__file__).resolve().parent
for stem in ('primes19','algebra19'):
    args=[sys.executable,'-B',str(root/(stem+'.py'))]
    if stem=='primes19' and '--search' in sys.argv:args.append('--search')
    out=subprocess.check_output(args,cwd=root).decode('ascii').splitlines()
    expected=(root/(stem+'.out')).read_text(encoding='utf-8-sig').splitlines()
    if out!=expected:raise SystemExit('mismatch for '+stem)
    print(stem,'OK',hashlib.sha256('\n'.join(out).encode()).hexdigest())
print('PASS. Local data and algebra only.')
