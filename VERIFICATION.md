# Verification notes for version 1

## Scope and results

The PDF was built twice from the same source in separate output directories with pdfTeX 1.40.26 (TeX Live 2024). The resulting 15-page files were byte-identical. For a reading copy, run the following from the repository root. Other TeX distributions can change PDF bytes.

```sh
mkdir ../paper-build
pdflatex -no-shell-escape -halt-on-error -output-directory=../paper-build paper/regular.tex
pdflatex -no-shell-escape -halt-on-error -output-directory=../paper-build paper/regular.tex
```

The mathematical checks were replayed with Python 3.12.4 and PARI/GP 2.15.5. The expected text outputs are in the checks directory. The verifier normalizes CRLF to LF for program output only. Stored files are hashed without normalization.

| File | What it checks | Limit |
| --- | --- | --- |
| [regular.gp](checks/regular.gp) | Curve equations, torsion points, discriminants, split multiplicative widths, conductor-43 field data and the Section 9 residue matrix | Does not compute the full Tate–Shafarevich group or construct nine-coverings |
| [check.py](checks/check.py) | A relation module for the elementary abelian group of order nine, cyclic and full norms, small lifts modulo nine, binomial coefficients and an orbit test in a group of order 243 | Finite tests do not prove the general estimates or give an arithmetic counterexample |

The auxiliary five-isogeny example uses 191 and 929. Their fifth-power residue characters at 11 are 5 and 3. They generate the same subgroup, with different Frobenius elements. The two small model tests check local data only. They do not certify every prime-matching condition over the top field.

For the Section 9 example the rows 367, 73 and 5 are evaluated at the columns 13, 1627 and 19. The exponent matrix has rows (1,0,1), (0,1,2), (0,0,2) and determinant 2 modulo 3. The argument using a finite flat section at three and the rank bound on the alternating error matrix is in the paper. It is separate from the program.

AI proof reviews examined the quadratic prime matching, the sieve and isogeny models, the transfer estimates, the local conditions at 2, 3 and 1097, and the distinction between a finite-layer summand and an orthogonal summand of the full group. The reviewers did not independently verify every background theorem. The text has no formal proof certificate.

## Exact bytes and offline verification

Run `python -I -B verify.py --replay` in a fresh checkout. The verifier needs OpenSSL 3 with Ed25519 and time-stamping support. On systems without a command named `python`, use `python3`. Run from a trusted copy of the verifier or inspect it first.

The manifest is ASCII with one lowercase SHA-256 digest, two spaces, the relative POSIX path and a single LF per line, ordered by path. It covers all 12 payload files including the public key, trust anchor and verifier. The separate envelope consists of the manifest itself, its binary signature, two query/response pairs and a derived JSON record. The verifier checks the complete file list, both timestamps and exact regeneration of the record. Only Git administrative data are outside the file inventory.

The Ed25519 signature is over the exact manifest bytes. The SHA-256 fingerprint of the DER SubjectPublicKeyInfo is

```text
c9d5500200f245ff82adc8f4bff8c88ff98a5ec50b95db3b05ea647f5c01280d
```

The two RFC 3161 requests were prepared for [DigiCert's timestamp service](https://knowledge.digicert.com/general-information/rfc3161-compliant-time-stamp-authority-server). Each request carries a SHA-256 imprint, an independent nonce and protocol fields. The signed times, serials, policy identifiers, and hashes of the requests and responses are in [proof/record.json](proof/record.json). The verifier checks granted status, the digest, the query nonce, the signature and certificate chain at each token's signed time. Its additional CMS check allows only the included DigiCert Trusted Root G4. The DER SHA-256 fingerprint can be checked against [DigiCert's list](https://knowledge.digicert.com/general-information/digicert-trusted-root-authority-certificates).

```text
552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988
```

For direct inspection with OpenSSL 3, use the following commands. For long-term checks the Python verifier passes the signed time via `-attime` so expiry after issuance does not prevent verification. These offline checks do not fetch current revocation data.

```sh
openssl pkey -pubin -in proof/key.pem -outform DER | openssl dgst -sha256
openssl pkeyutl -verify -pubin -inkey proof/key.pem -rawin -in SHA256SUMS -sigfile proof/manifest.sig
openssl x509 -in proof/root.pem -noout -sha256 -fingerprint
openssl ts -reply -in proof/manifest.tsr -text
openssl ts -reply -in proof/pdf.tsr -text
openssl ts -verify -queryfile proof/manifest.tsq -in proof/manifest.tsr -CAfile proof/root.pem
openssl ts -verify -data SHA256SUMS -in proof/manifest.tsr -CAfile proof/root.pem
openssl ts -verify -queryfile proof/pdf.tsq -in proof/pdf.tsr -CAfile proof/root.pem
openssl ts -verify -data paper/regular.pdf -in proof/pdf.tsr -CAfile proof/root.pem
```

For independent authentication compare the public-key and manifest fingerprints with a record obtained separately. The repository uses a detached manifest signature. It makes no claim that a Git commit date is a trusted timestamp.
