# Independent manuscript, version 1: byte and provenance verification

This directory contains *Rectangular projections of symmetric rank anticodes over the ternary field*, research note version 1. It is a different title from the earlier manuscript at repository tag v1. The earlier files and that tag are unchanged. To verify the older exact release, check out its fixed commit ec0de83c289ed2c7921ea0b3c562190cb508db13 first: the root verifier deliberately checks that original file inventory. The verifier here checks only this manuscript subtree.

## Canonical material

The twelve files listed by the original SHA256SUMS, and that manifest itself, are preserved byte for byte. The original manifest SHA-256 is 6c89ae2f5422e8c07369f5bed858ae8a3c923904412f19f0a81d1659905e0308. The PDF SHA-256 is 596e8976b5c89d7c5fac17a21da95679e0c38a28588a8a12ab37e58fa5be24ea. No manuscript edits or new license statement accompany this delivery.

Theorem 1 is presented as the finite-geometric result in its stated ranges. Theorem 2 is conditional on the six inputs in Section 8.1. No unconditional arithmetic occurrence theorem, computation of a Tate-Shafarevich group, priority claim, human proof verification, formal certification, acceptance or peer review is asserted. The content and commit identity are anonymous; the hosting account and reused anonymous signing key remain linkable.

## Reproduction and inspection

Python 3.12.4 and NumPy 2.2.0 were used. All four finite scripts matched checks/expected.txt, including 483328 Lagrangian pairs and the deliberate section-sign negative controls. Assertions-disabled replay was rejected. Two isolated builds, each using two pdfLaTeX passes with shell escape disabled, reproduced the supplied fourteen-page PDF exactly with pdfTeX 1.40.26. All fourteen rendered pages were inspected for layout and visible identity; metadata author, dates and attachments are empty. Other TeX environments are not claimed byte-identical. These checks do not certify the general mathematical proof or the arithmetic hypotheses.

## Offline verification

From this version directory run:

~~~text
python -I -B provenance/verify.py --openssl openssl --replay
~~~

Python, NumPy and OpenSSL 3 are required for full replay. Omit --replay for the byte and provenance check. An absolute executable path may replace openssl. Keep build outputs outside this subtree.

provenance/SHA256SUMS is a separate, signed outer manifest covering the thirteen canonical files and the public key, trust anchor, verifier and this document. The signature is Ed25519 over that manifest's exact bytes. Its SHA-256 SPKI fingerprint is c9d5500200f245ff82adc8f4bff8c88ff98a5ec50b95db3b05ea647f5c01280d. The seven envelope files (outer manifest, signature, two query/response pairs and derived record) are checked separately; the complete inventory is exact.

The two RFC 3161 requests cover the outer manifest and PDF separately. Nonces, SHA-256 imprints, granted status, CMS signatures and the chain at the signed time are checked using only the pinned DigiCert Trusted Root G4 (DER SHA-256 552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988). The [service documentation](https://knowledge.digicert.com/general-information/rfc3161-compliant-time-stamp-authority-server), [root list](https://knowledge.digicert.com/general-information/digicert-trusted-root-authority-certificates) and [OpenSSL ts documentation](https://docs.openssl.org/3.5/man1/openssl-ts/) describe the mechanisms. Original response times, serials, policies and hashes are in record.json. No online revocation retrieval is performed.

The Git commit is not claimed signed. The detached manifest signature and TSA receipts fix exact bytes; they do not identify a human author or certify mathematical correctness, originality or priority. Git dates are not independent timestamps. No Hexagon or other venue submission or GitHub Release is part of this delivery.
