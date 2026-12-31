# Regular pencils and unequal widths, version 1: verification

The canonical manuscript is *Four-layer orbit counts with regular pencils and unequal widths*, Anonymous, version 1. The fifteen approved files at this version root retain their exact bytes. MANIFEST.sha256, SHA-256 aab2fb5811595a3d66ad6077c9c461648d6335504c6a9fba052357da7dfb0696, covers fourteen other canonical files. The reference pencils.pdf has nineteen pages, 411951 bytes, SHA-256 45c699e19f57cc574ecfb9ac14c3650f1fe310c580d797cae222c21cf9ec8093. pencils.tex has 62839 bytes, SHA-256 f90404cedae4d956e98a65f5fe0434ab438079f5c7fb7d57881f3d86db9e29d8. The transfer ZIP, private verification records, actual arithmetic applications and other volumes are not included. No new license is granted.

The equal-width theorem requires each of the three adjacent polynomial pencils to be regular separately; it does not require one common nonsingular rational direction. The unequal-width theorem requires both operators to strictly lower a common four-step flag, a cube rank at least 6m/29, and a common quadratic log-weight threshold with fixed positive epsilon. The operators need not commute. Affine correction terms in lifting centralizing operators are retained. These are finite-algebra results; there is no actual Tate-Shafarevich conclusion here.

The proof retains Lemmas 2 and 3 and the Section 4 numerator bound from [the companion](../../four-layer-orbits-v1/four.pdf), fixed in the repository at commit 86cab5226119f9fb00816105e45042f857c30d8b. Its PDF SHA-256 is b9652385f6252d2f27bbfd7794ba73c1168507a13282fa10bfe880c3acf7f540. The canonical README sibling link is preserved, and the companion and all other earlier files remain unchanged. The proof inputs are not independently certified by these publication checks.

Ordinary replay from the exact transport extraction passed all five groups, including the rational certificates, finite matrix controls and nonzero affine correction example. The driver compares each frozen output as text, allowing platform newline conventions. Optimized Python is deliberately rejected. All nineteen PDF pages were rendered with Poppler and visually inspected. Metadata identifies Anonymous and no embedded attachments are present. No deterministic PDF rebuild is claimed; the distributed PDF remains the byte reference.

From this version directory run:

~~~text
python -I -B provenance/verify.py --openssl openssl --replay
~~~

The scientific code uses the Python standard library. The provenance verifier also needs OpenSSL 3; an absolute executable path may replace openssl. Omit --replay for inventory, signature and timestamp checks. Keep generated files outside this strict subtree. Earlier version verifiers remain scoped to their original subtrees/commits; the legacy root verifier applies at ec0de83c289ed2c7921ea0b3c562190cb508db13.

provenance/SHA256SUMS is the final signed and independently timestamped manifest, covering nineteen payload files: the canonical fifteen, this document, public key, pinned root and verifier. The seven envelope files are that final manifest, detached signature, original query and response, extracted CMS token, saved certificate chain and derived record. They are checked separately to avoid self-reference. The complete new version contains twenty-six files.

The anonymous Ed25519 key signs the exact final manifest bytes. Its DER SPKI SHA-256 is c9d5500200f245ff82adc8f4bff8c88ff98a5ec50b95db3b05ea647f5c01280d. The Git commit itself is unsigned. Content and Git identity are anonymous, while the hosting account and reused key remain linkable. The private key and its configuration are not distributed.

One RFC3161 request sends only the final manifest SHA-256 digest, random nonce and protocol fields to DigiCert, transitively binding the PDF and every other payload. Original TSQ/TSR, token.der, chain.pem, pinned root and derived record are retained. Verification checks granted status, matching input/query/reply imprints, positive matching nonce, policy, serial, UTC signed time, RFC3161 query/data binding, CMS signature and chain at signing time. The independent CMS check disables default CA paths/stores and trusts only DigiCert Trusted Root G4, DER SHA-256 552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988. No online revocation retrieval is performed. record.json preserves the signed UTC time and UTC+08:00 conversion.

Mechanism references: [DigiCert RFC3161 service](https://knowledge.digicert.com/general-information/rfc3161-compliant-time-stamp-authority-server), [DigiCert roots](https://knowledge.digicert.com/general-information/digicert-trusted-root-authority-certificates), [OpenSSL ts](https://docs.openssl.org/3.5/man1/openssl-ts/).

AI generation and project-internal AI review remain disclosed. No independent human mathematical verification, formal verification, exhaustive literature clearance, priority or peer review is claimed. Signatures and timestamps provide byte binding and time evidence, not authorship, correctness, novelty, priority, acceptance or review. Git/local dates are process records. No GitHub Release, new tag, Hexagon or other venue action is part of this delivery.
