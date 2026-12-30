# Rectangular projections of symmetric rank anticodes over the ternary field

**Research note, version 1.** [Paper](paper.pdf) · [TeX](paper.tex) · [Input requirements](DEPENDENCIES.md) · [Adversarial review](REVIEW.md) · [Prior work](PRIOR-WORK.md)

How many different square matrices can one see through a rectangular block of symmetric matrices if every pair of original matrices has rank distance at most \(s\)? The family need not be linear. The paper considers one block, or the sum of two blocks, after fixed linear changes of coordinates.

| Projection with \(m\) rows and \(m\) columns | Diameter range | Optimal base-three logarithm, up to \(O(m)\) |
|---|---|---|
| One block | \(0\le s\le m\) | \(ms-s^2/4\) |
| Sum of two blocks | \(0\le s\le4m/5\) | \(2ms-s^2\) |

The upper bounds hold over the ternary field for arbitrary frames. Matching lower bounds hold for bounded joint rank deficiency. The proof counts two comparably sized fibers of a symplectic reduction. At \(s=m=2n\), a single block has exponent \(3n^2+O(n)\). A bound on distance from just one member would allow all \(3^{4n^2}\) outputs in the onto case.

Section 8 gives a **conditional** application to families of Galois modules on the 27-torsion of Tate–Shafarevich groups over a fixed \(C_3^2\)-extension. It counts distinct module types after forgetting coordinates. It requires arithmetic occurrence, classification and intertwining hypotheses. No unconditional curve realization or numerical computation of a Tate–Shafarevich group is claimed here.

## Reproduction

Python 3.12 and NumPy 2.2 were used. From this directory run

~~~text
python -B checks/replay.py
~~~

The program checks exact finite cases against [expected output](checks/expected.txt). It requires no network access. Run with assertions enabled. The test suite is separate from the proof. For a local build of the manuscript run the following twice in a clean directory containing the TeX file.

~~~text
pdflatex -no-shell-escape -halt-on-error paper.tex
~~~

The document uses standard TeX Live packages. Byte identity across TeX distributions is not assumed. The payload manifest covers the versioned files other than itself. Verify it with a SHA-256 checksum utility in the directory containing the manifest, for example with `sha256sum -c SHA256SUMS`.

## Provenance

The manuscript, mathematical derivations, code, literature review and adversarial checks were produced with AI. No independent human verification of the proofs, formal certification, editorial acceptance or peer review is asserted. This is a content-anonymous research artifact. A hosting account may be linkable. The literature search has coverage limits and establishes no priority claim.
