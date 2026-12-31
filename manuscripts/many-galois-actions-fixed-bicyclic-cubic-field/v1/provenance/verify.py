"""Verify Many Galois actions, Volume XIX, version 1."""
import argparse
import datetime as dt
import hashlib
import json
import locale
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

BASE = Path(__file__).resolve().parent.parent
PAYLOAD = ('README.md', 'REVIEW.md', 'actions.pdf', 'actions.tex', 'algebra19.out', 'algebra19.py', 'primes19.out', 'primes19.py', 'replay.out', 'replay.py', 'provenance/INPUT-SHA256SUMS', 'provenance/VERIFICATION.md', 'provenance/key.pem', 'provenance/root.pem', 'provenance/verify.py')
ENVELOPE = ("provenance/SHA256SUMS", "provenance/manifest.sig", "provenance/manifest.tsq",
            "provenance/manifest.tsr", "provenance/pdf.tsq", "provenance/pdf.tsr", "provenance/record.json")
ROOT = "552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988"
KEY = "c9d5500200f245ff82adc8f4bff8c88ff98a5ec50b95db3b05ea647f5c01280d"
TSA = "http://timestamp.digicert.com"
SSL = shutil.which("openssl") or "openssl"
locale.setlocale(locale.LC_TIME, "C")


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(name):
    return sha((BASE / name).read_bytes())


def run(*args, cwd=BASE):
    proc = subprocess.run(args, cwd=cwd, capture_output=True, timeout=150)
    require(proc.returncode == 0, f"{args[0]} failed: " +
            (proc.stderr + proc.stdout).decode("utf8", "replace"))
    return proc.stdout


def ssl(*args):
    return run(SSL, *args).decode("ascii", "replace")


def manifest():
    return "".join(f"{digest(name)}  {name}\n" for name in sorted(PAYLOAD)).encode("ascii")


def files():
    expected = set(PAYLOAD + ENVELOPE)
    seen = set()
    for item in BASE.rglob("*"):
        name = item.relative_to(BASE).as_posix()
        if name == ".git" or name.startswith(".git/"):
            continue
        require(not item.is_symlink(), f"Unexpected link: {name}")
        if item.is_dir():
            require(name in ("provenance",), f"Unexpected directory: {name}")
        else:
            require(item.is_file(), f"Unexpected item: {name}")
            seen.add(name)
    require(expected == seen, f"File list mismatch: {sorted(expected ^ seen)}")
    require(manifest() == (BASE / "provenance/SHA256SUMS").read_bytes(), "Payload or manifest changed")
    require(digest("provenance/INPUT-SHA256SUMS") == "9619d7e0f1338119ec03e70d9e606443386fd30751dfd47f829a95778f724cbf", "Canonical input manifest changed")
    canonical = (BASE / "provenance/INPUT-SHA256SUMS").read_text(encoding="ascii").splitlines()
    require(len(canonical) == 10, "Canonical manifest entry count changed")
    for line in canonical:
        value, name = line.split("  ", 1)
        require(name in PAYLOAD and digest(name) == value, "Canonical payload changed: " + name)


def signature():
    spki = run(SSL, "pkey", "-pubin", "-in", "provenance/key.pem", "-outform", "DER")
    require(sha(spki) == KEY, "Unexpected signing key")
    require(sha(run(SSL, "x509", "-in", "provenance/root.pem", "-outform", "DER")) == ROOT,
            "Unexpected trust anchor")
    ssl("pkeyutl", "-verify", "-pubin", "-inkey", "provenance/key.pem", "-rawin",
        "-in", "provenance/SHA256SUMS", "-sigfile", "provenance/manifest.sig")


def field(text, label):
    values = re.findall("^" + re.escape(label) + r":[ \t]*(.*)$", text, re.M)
    require(len(values) == 1, f"Missing or repeated field: {label}")
    return values[0].strip()


def imprint(text):
    require(field(text, "Hash Algorithm").lower() == "sha256", "Not SHA-256")
    parts = re.findall(r"^ *(?:0000|0010) - ([0-9a-fA-F -]{47})", text, re.M)
    require(len(parts) == 2, "Expected two imprint rows")
    return bytes.fromhex("".join(parts).replace("-", "")).hex()


def token(tag, name):
    tsq, tsr = f"provenance/{tag}.tsq", f"provenance/{tag}.tsr"
    query = ssl("ts", "-query", "-in", tsq, "-text")
    reply = ssl("ts", "-reply", "-in", tsr, "-text")
    require(field(reply, "Status") == "Granted.", "Timestamp request not granted")
    require(imprint(query) == digest(name) == imprint(reply), "Imprint mismatch")
    nonce = field(query, "Nonce")
    require(int(nonce, 16) > 0 and int(nonce, 16) == int(field(reply, "Nonce"), 16),
            "Nonce mismatch")
    serial = field(reply, "Serial number")
    require(int(serial, 16) > 0, "Unexpected serial number")
    date = field(reply, "Time stamp")
    fmt = "%b %d %H:%M:%S" + (".%f" if "." in date else "") + " %Y GMT"
    utc = dt.datetime.strptime(date, fmt).replace(tzinfo=dt.timezone.utc)
    trust = ("-CAfile", "provenance/root.pem", "-attime", str(int(utc.timestamp())))
    for flag, path in [("-queryfile", tsq), ("-data", name)]:
        result = ssl("ts", "-verify", flag, path, "-in", tsr, *trust)
        require("Verification: OK" in result, "RFC 3161 verification failed")
    with tempfile.TemporaryDirectory() as tmp:
        der = str(Path(tmp) / "token.der")
        ssl("ts", "-reply", "-in", tsr, "-token_out", "-out", der)
        ssl("cms", "-verify", "-inform", "DER", "-in", der, *trust, "-no-CApath",
            "-no-CAstore", "-purpose", "timestampsign", "-out", str(Path(tmp) / "content.der"))
    return dict(input=name, bytes=(BASE / name).stat().st_size, sha256=digest(name),
                query_sha256=digest(tsq), reply_sha256=digest(tsr), policy=field(reply, "Policy OID"),
                serial=serial, nonce=nonce, tsa=field(reply, "TSA"), utc=utc.isoformat(),
                utc_plus_8=utc.astimezone(dt.timezone(dt.timedelta(hours=8))).isoformat())


def evidence():
    signature()
    receipts = [token("manifest", "provenance/SHA256SUMS"), token("pdf", "actions.pdf")]
    require(receipts[0]["nonce"] != receipts[1]["nonce"], "Duplicate nonce")
    require(receipts[0]["serial"] != receipts[1]["serial"], "Duplicate serial")
    data = dict(tsa_endpoint=TSA, root_der_sha256=ROOT, key_spki_sha256=KEY,
                signature_sha256=digest("provenance/manifest.sig"), timestamps=receipts)
    return (json.dumps(data, indent=2, sort_keys=True) + "\n").encode("ascii")


def replay():
    for extra in ([], ["--search"]):
        result = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", "replay.py", *extra], cwd=BASE, capture_output=True, timeout=300)
        require(result.returncode == 0 and not result.stderr, "Finite replay failed: " + (result.stderr + result.stdout).decode("utf-8", "replace"))
        require(result.stdout.decode("utf8").splitlines() == (BASE / "replay.out").read_text(encoding="utf-8-sig").splitlines(), "Saved replay output mismatch")
        print(result.stdout.decode("utf-8").strip())


def main():
    global SSL
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--openssl", default=SSL)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    SSL = args.openssl
    files()
    record = evidence()
    require(record == (BASE / "provenance/record.json").read_bytes(), "Receipt record mismatch")
    print("Verified file set, manifest, Ed25519 signature and both RFC 3161 tokens")
    print(record.decode("ascii").strip())
    if args.replay:
        replay()


if __name__ == "__main__":
    main()
