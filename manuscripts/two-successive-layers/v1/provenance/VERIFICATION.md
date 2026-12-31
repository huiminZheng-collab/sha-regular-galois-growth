# Volume XXIII, version 1: byte and provenance verification

This independent manuscript is *Two successive layers of Galois actions on Tate-Shafarevich groups*, Volume XXIII v1. Its frozen PDF contains all 34 pages, including Appendices F, T and A. The original visible designation Local research draft is retained. Earlier manuscripts, files, provenance and the old repository v1 tag are unchanged. This verifier is scoped only to this version directory; the legacy root verifier must be run at its original fixed commit ec0de83c289ed2c7921ea0b3c562190cb508db13.

## Canonical scope

The nineteen source-line-approved files retain their exact bytes. The original external whitelist is included verbatim as provenance/INPUT-SHA256SUMS, SHA-256 d42830e0c6722208fdb92e59106cfb93f02712a75be309a2d3f5ea15e5c890b6. The reference layers.pdf SHA-256 is 5e8e8c9cd5b4eaf710ffb5510d81cac701f3ce901c99317bf775f002bd60ec4a; layers.tex SHA-256 is 88a3adfb9ad12fbd4b1ffe49d37068e30de0a8174845b887953a717c45034db3. The review archive and non-public review materials are not included. No other volume or new project license is added.

For the fixed bicyclic cubic extension, the manuscript studies successive finite Galois-action layers with its selected lower-type fibers, common underlying upper group, fixed ordered local symbol table, and stated parameter restrictions. It does not prescribe an arbitrary lower type. The optimality assertion retains its rectangular test-space hypothesis. Appendix T's historical labels are mapped in literature.md. Ouyang-Xie was accessible only as an abstract, and possible proof overlap has not been ruled out. No novelty or priority claim is made. The scripts verify finite identities, local examples and sieve margins; they do not compute a complete Tate-Shafarevich group or certify the general proof.

The manuscript, source, examples and AI/internal-audit disclosures are unchanged. There is no independent human mathematical review, formal certification, external peer review or independent verification of all cited theorem inputs. The content and Git identity are anonymous, but the hosting account and reused anonymous signing key remain linkable.

## Checks and offline verification

Ordinary replay passed from the frozen payload. Assertions-disabled replay is intentionally rejected. All 34 reference PDF pages were rendered with Poppler and visually inspected; metadata author is blank or Anonymous and no embedded attachments are present. The distributed PDF remains the byte reference. Original build metadata dates, Git dates and local process dates are not independent timestamps. A new TeX build is not claimed byte-identical.

From this version directory run:

~~~text
python -I -B provenance/verify.py --openssl openssl --replay
~~~

Python 3.12, NumPy and OpenSSL 3 are used. An absolute executable path may replace openssl. Omit --replay for inventory and provenance checks. Keep build outputs outside this strict version subtree.

provenance/SHA256SUMS is the final signed and independently timestamped manifest. It covers 24 payload files: the nineteen canonical files, exact original whitelist, public key, trust root, verifier and this document. The Ed25519 signature covers its exact bytes. The key's DER SPKI SHA-256 is c9d5500200f245ff82adc8f4bff8c88ff98a5ec50b95db3b05ea647f5c01280d. The seven noncircular envelope files are the manifest itself, detached signature, query, response, saved token, saved certificate chain and derived record. The complete version inventory is 31 files. These protocol/envelope files are verified separately, rather than inserted into their own manifest.

One RFC3161 request binds the final manifest, which transitively binds the PDF and every other payload. Only the SHA-256 digest, random nonce and protocol fields were sent to DigiCert. The original TSQ/TSR, token.der, chain.pem, pinned root and derived record preserve the evidence. The verifier checks granted status, matching SHA-256 imprints, positive matching nonce, UTC time, policy and serial, RFC3161 query/data binding, CMS signature and chain at the signed time. The independent CMS check disables default CA paths/stores and trusts only pinned DigiCert Trusted Root G4, DER SHA-256 552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988. No online revocation retrieval is performed. The TSA protocol text can be displayed with OpenSSL ts -query/-reply -text.

Mechanism references: [DigiCert RFC3161 service](https://knowledge.digicert.com/general-information/rfc3161-compliant-time-stamp-authority-server), [DigiCert roots](https://knowledge.digicert.com/general-information/digicert-trusted-root-authority-certificates), [OpenSSL ts](https://docs.openssl.org/3.5/man1/openssl-ts/). The original independent UTC time is recorded in record.json.

The Git commit is unsigned. The anonymous-key signature and TSA signature establish byte binding and time evidence; they do not identify a human author or guarantee correctness, authorship, novelty, priority, acceptance or review. No GitHub Release, new tag, Hexagon or other venue submission is part of this delivery.
