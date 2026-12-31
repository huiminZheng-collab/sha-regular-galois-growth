# Four-layer finite orbit counts, version 1: verification

The canonical manuscript is *A weighted orbit count for four layers over the ternary field*. The six approved files at this version root retain their original bytes. MANIFEST.sha256, SHA-256 b8d2e60a0fa181578dcfbb977a9af4bc1f6c06ba47864d95cf0beecea7f94bed, covers the five other canonical files. The reference four.pdf has seven pages and SHA-256 b9652385f6252d2f27bbfd7794ba73c1168507a13282fa10bfe880c3acf7f540. The transport ZIP, internal reviews, other volumes and arithmetic consequences are excluded. No new license is granted.

The scope is finite algebra: a joint weighted count, a per-module orbit upper bound, and a family attaining the leading trade-off for four equally wide layers over the ternary field. The second operator lowers the image flag and need not commute with the nilpotent shift. The individual-threshold formulation retains its linear allowance at the threshold. The finite program verifies small matrix cases and the rank negative control; it does not certify the general proof or compute arithmetic groups. AI generation, internal AI review, and the absence of independent human mathematical verification, formal verification and peer review remain as disclosed. No novelty or priority is asserted.

Ordinary replay from the exact transport extraction passed. Optimized Python is deliberately rejected. The frozen output is compared as text, as documented in the canonical README, with Windows stdout CRLF normalized; no frozen file bytes are changed. All seven PDF pages were rendered with Poppler and visually inspected. PDF metadata identifies Anonymous, with no embedded attachments. The distributed PDF remains the exact byte reference; no deterministic PDF rebuild is claimed.

From this version directory run:

~~~text
python -I -B provenance/verify.py --openssl openssl --replay
~~~

The finite program uses the Python standard library. The provenance verifier also needs OpenSSL 3. An absolute executable path can replace openssl. Omit --replay for the inventory, signature and timestamp checks. Keep generated files outside this strict subtree. Earlier repository files and signatures are unchanged. The legacy root verifier is scoped to its original commit ec0de83c289ed2c7921ea0b3c562190cb508db13.

provenance/SHA256SUMS is the final signed and timestamped manifest. It covers ten payload files: the canonical six, this document, the public key, pinned root and verifier. The seven envelope files are that final manifest, its detached signature, original query and response, extracted CMS token, saved certificate chain and derived record. They are checked separately to avoid self-reference. The complete new version contains seventeen files.

The anonymous Ed25519 key signs the exact final manifest bytes. Its DER SPKI SHA-256 is c9d5500200f245ff82adc8f4bff8c88ff98a5ec50b95db3b05ea647f5c01280d. The Git commit itself is unsigned. Content and commit identity are anonymous, while the hosting account and reused signing key are linkable. The private key and its configuration are not distributed.

One RFC3161 request sends only the final manifest's SHA-256 digest, a random nonce and protocol fields to DigiCert; it transitively binds the canonical PDF and the other payload. Original TSQ/TSR, token.der, chain.pem, pinned root and derived record are retained. Verification checks granted status, matching query/input/reply imprints, positive matching nonce, policy, serial, UTC signed time, RFC3161 data/query binding, CMS signature and chain at signing time. The independent CMS check disables default CA paths/stores and trusts only DigiCert Trusted Root G4, DER SHA-256 552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988. No online revocation retrieval is performed. record.json preserves the signed time.

Mechanism references: [DigiCert RFC3161 service](https://knowledge.digicert.com/general-information/rfc3161-compliant-time-stamp-authority-server), [DigiCert roots](https://knowledge.digicert.com/general-information/digicert-trusted-root-authority-certificates), [OpenSSL ts](https://docs.openssl.org/3.5/man1/openssl-ts/).

Signatures and timestamps provide byte binding and time evidence, not authorship, correctness, novelty, priority, acceptance or peer review. Git dates and local process dates are not independent timestamps. No GitHub Release, new tag, Hexagon or other venue action is included.
