"""Offline byte, Ed25519 and RFC 3161 verification for version 1."""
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

BASE = Path(__file__).resolve().parent
PAYLOAD = (".gitattributes", "README.md", "VERIFICATION.md", "checks/check.out",
           "checks/check.py", "checks/regular.gp", "checks/regular.out",
           "paper/regular.pdf", "paper/regular.tex", "proof/key.pem",
           "proof/root.pem", "verify.py")
ENVELOPE = ("SHA256SUMS", "proof/manifest.sig", "proof/manifest.tsq",
            "proof/manifest.tsr", "proof/pdf.tsq", "proof/pdf.tsr", "proof/record.json")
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
            require(name in ("paper", "checks", "proof"), f"Unexpected directory: {name}")
        else:
            require(item.is_file(), f"Unexpected item: {name}")
            seen.add(name)
    require(expected == seen, f"File list mismatch: {sorted(expected ^ seen)}")
    require(manifest() == (BASE / "SHA256SUMS").read_bytes(), "Payload or manifest changed")


def signature():
    spki = run(SSL, "pkey", "-pubin", "-in", "proof/key.pem", "-outform", "DER")
    require(sha(spki) == KEY, "Unexpected signing key")
    require(sha(run(SSL, "x509", "-in", "proof/root.pem", "-outform", "DER")) == ROOT,
            "Unexpected trust anchor")
    ssl("pkeyutl", "-verify", "-pubin", "-inkey", "proof/key.pem", "-rawin",
        "-in", "SHA256SUMS", "-sigfile", "proof/manifest.sig")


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
    tsq, tsr = f"proof/{tag}.tsq", f"proof/{tag}.tsr"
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
    trust = ("-CAfile", "proof/root.pem", "-attime", str(int(utc.timestamp())))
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
    receipts = [token("manifest", "SHA256SUMS"), token("pdf", "paper/regular.pdf")]
    require(receipts[0]["nonce"] != receipts[1]["nonce"], "Duplicate nonce")
    require(receipts[0]["serial"] != receipts[1]["serial"], "Duplicate serial")
    data = dict(tsa_endpoint=TSA, root_der_sha256=ROOT, key_spki_sha256=KEY,
                signature_sha256=digest("proof/manifest.sig"), timestamps=receipts)
    return (json.dumps(data, indent=2, sort_keys=True) + "\n").encode("ascii")


def replay(gp):
    for command, expected in [
        ([sys.executable, "-I", "-B", "-X", "utf8", "check.py"], "check.out"),
        ([gp, "-q", "-f", "-s", "128M", "regular.gp"], "regular.out")
    ]:
        result = subprocess.run(command, cwd=BASE / "checks", capture_output=True, timeout=150)
        require(result.returncode == 0 and not result.stderr and
                result.stdout.replace(b"\r\n", b"\n") == (BASE / "checks" / expected).read_bytes(),
                f"Replay failed for {expected}: {(result.stderr + result.stdout)!r}")
        print(f"Matched {expected}")


def main():
    global SSL
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--openssl", default=SSL)
    parser.add_argument("--gp", default=shutil.which("gp.exe") or shutil.which("gp") or "gp")
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    SSL = args.openssl
    files()
    record = evidence()
    require(record == (BASE / "proof/record.json").read_bytes(), "Receipt record mismatch")
    print("Verified file set, manifest, Ed25519 signature and both RFC 3161 tokens")
    print(record.decode("ascii").strip())
    if args.replay:
        replay(args.gp)


if __name__ == "__main__":
    main()
