# Volume XIX, version 1: byte and provenance verification

This directory contains *Many Galois actions on the same finite Tate-Shafarevich torsion over a fixed bicyclic cubic field*, an independent research manuscript, Volume XIX, version 1. Earlier manuscripts and the old repository v1 tag are unchanged. The verifier here is scoped to this subtree. The legacy root verifier checks only the original release at ec0de83c289ed2c7921ea0b3c562190cb508db13.

## Canonical material and scope

The ten scientific files are preserved byte for byte. The exact original external manifest is included as provenance/INPUT-SHA256SUMS, SHA-256 9619d7e0f1338119ec03e70d9e606443386fd30751dfd47f829a95778f724cbf. The actions.pdf SHA-256 is 2760dc24517256c2a210f31c2d1d56815b589cd662e2e90e404f5b6bbb4da5fd. No new license declaration accompanies this delivery.

The statement concerns varying semistable curves over a fixed bicyclic cubic field, with the stated bounded rank and common-module conditions. The distinction already occurs on nine-torsion; it does not assert a fixed nine-torsion action or compute actual Tate-Shafarevich groups. Section 8.1 makes one selection, rather than claiming an arbitrary prescribed fiber. All assumptions, bounded errors and comparison limits in the canonical manuscript remain in force. In particular Ouyang-Xie was available only through its abstract. No absolute priority is claimed.

The manuscript and finite code were AI-generated and checked by separate AI audits. No independent human proof review, peer review or formal certification is claimed. Content and Git commit identity are anonymous; the hosting account and reused anonymous signing key remain linkable. Two PDF reference links point to the same account's already public predecessor manuscripts.

## Local reproduction and inspection

Ordinary replay and --search replay passed and matched the saved replay.out, including seven finite prime-selection cases and finite algebra checks. Assertions-disabled replay is intentionally rejected. A clean build with three pdfLaTeX passes and shell escape disabled produced thirteen pages. The rebuilt PDF differed in bytes; no deterministic-build claim is made. All thirteen rendered canonical PDF pages were inspected for layout and visible identity. The PDF metadata author is blank, while the canonical visible author is Anonymous. The PDF's original creation and modification dates are retained as process metadata, not independent timestamps. These checks do not certify the general mathematical proof.

## Offline verification

From this version directory run:

~~~text
python -I -B provenance/verify.py --openssl openssl --replay
~~~

Python, NumPy and OpenSSL 3 are required. An absolute executable path may replace openssl. Omit --replay for byte and provenance verification. Keep build outputs outside this subtree.

provenance/SHA256SUMS is a signed outer manifest covering the ten canonical files, the exact original manifest, public key, trust anchor, verifier and this document. The signature is Ed25519 over the exact outer-manifest bytes. The SHA-256 SPKI fingerprint is c9d5500200f245ff82adc8f4bff8c88ff98a5ec50b95db3b05ea647f5c01280d. Seven envelope files are checked separately; the exact inventory is twenty-two files.

Two RFC 3161 requests bind the outer manifest and PDF separately, sending only digests and protocol metadata. Nonces, SHA-256 imprints, granted status, CMS signatures and certificate chains at the signed times are checked using pinned DigiCert Trusted Root G4, DER SHA-256 552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988. The [DigiCert RFC 3161 service documentation](https://knowledge.digicert.com/general-information/rfc3161-compliant-time-stamp-authority-server), [root list](https://knowledge.digicert.com/general-information/digicert-trusted-root-authority-certificates) and [OpenSSL ts documentation](https://docs.openssl.org/3.5/man1/openssl-ts/) describe these mechanisms. Original UTC times, serials, policies and hashes are in record.json. Certificate chains are carried in the original TSR files. No online revocation retrieval is performed.

The Git commit is unsigned. The detached signature and TSA receipts fix exact bytes; they do not identify a human author or certify correctness, originality, priority or acceptance. Git dates are not independent timestamps. No GitHub Release, new tag, Hexagon or other venue submission is part of this delivery.
