# Regular Galois summands in odd torsion of Tate–Shafarevich groups

**Anonymous preprint · Version 1 · 29 December 2026**

[Paper (PDF)](paper/regular.pdf) · [TeX source](paper/regular.tex) · [Verification notes](VERIFICATION.md) · [SHA-256 manifest](SHA256SUMS) · [Timestamp record](proof/record.json)

## Main result

Fix any finite Galois extension $K/\mathbf Q$ with group $G$. For each $p$ in $\{3,5\}$, the paper constructs semistable elliptic curves $B/\mathbf Q$ with distinct $j$-invariants and bounded Mordell–Weil rank over $K$ such that

$$
\mathrm{Sha}(B/K)[p] \simeq \mathbf F_p[G]^{m_B} \oplus V_B,
\qquad m_B \to \infty, \qquad \dim V_B = O_K(1).
$$

The sequences for three and five can differ. The argument uses two isogenies of coprime degrees. The two-isogeny controls rank. The odd isogeny produces classes whose valuations record the group action. The proof does not assume finiteness of the Tate–Shafarevich group.

## Reading guide

- **Sections 1–5** prove the regular and permutation module results, including compatibility with restriction and corestriction over intermediate fields.
- **Sections 6–8** prove orthogonal splitting at three and higher torsion estimates. For a normal cyclic subgroup $C$ of order $3^a$, Theorem 6 splits off summands of exponent $3^{a+1}$ in the full group. The regular action is for each subgroup $Q$ meeting $C$ trivially. The chosen summands can depend on $Q$. The result at order 25 in the corresponding example concerns a finite layer only.
- **Section 9** gives a single rational elliptic curve with an orthogonal $(\mathbf Z/9)^6$ over the cubic field of conductor 43 and infinitely many other cyclic cubic fields.
- **Section 10** treats a separate Selmer comparison and gives an abstract module illustrating why cyclic norm tests can miss an obstruction.

## Verification

From a clean clone, run the following with Python 3.10 or later, OpenSSL 3 and PARI/GP on the executable search path.

```sh
python -I -B verify.py --replay
```

Omit `--replay` to verify the release without PARI/GP. Use `--openssl` or `--gp` to specify an executable. The verifier runs offline and checks the exact file set. Keep build outputs outside this directory. See [VERIFICATION.md](VERIFICATION.md) for the checks, their limits, and how to verify the signatures independently.

## Disclosure

The research, English manuscript and code were generated using OpenAI Codex. Other AI agents reviewed parts of the proof and checked selected calculations. No independent human verification, formal proof, peer review or claim of priority is asserted. The related-work discussion identifies the limits of the literature check, including access to Ouyang–Xie.

The manuscript omits author names. The hosting account is public. The release uses a dedicated anonymous signing key. The signature binds the manifest to that key. Two external timestamps cover the manifest and PDF separately. They attest to existence by the recorded times and do not establish authorship or mathematical correctness.
