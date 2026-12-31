# Two successive layers of Galois actions on Tate–Shafarevich groups

**A fixed bicyclic cubic extension and varying semistable curves**

[Manuscript including Appendices F, T and A](layers.pdf) · [Complete LaTeX source](layers.tex) · [Literature and dependencies](literature.md)

This is an anonymous research draft dated 31 December 2026. The PDF and TeX preserve the original designation “Local research draft” and “Volume XXIII”. The repository account and any associated signatures can be linked to the public record.

## Question and scope

For a fixed extension of the rationals with group $G=C_3\times C_3$, how many different actions occur on the subgroup killed by 27 when the entire subgroup killed by 9 is fixed as a G-module? The manuscript counts isomorphism classes with each group element fixed. It allows a basis change and does not require an isomorphism to preserve the pairing.

For $m=2a+h$ with $a\ge1$ and either $h=0$ or $h\ge2$, Theorem 1 claims a family with at least $3^{mh-O_K(m)}$ lower types and at least $3^{a^2-O_K(m)}$ upper types above each selected lower type. The underlying abelian group of the upper layer can be chosen in common. The ordered table of rational cubic symbols on the designated primes stays fixed. Each selected lower type uses one retained list, and lists may differ across lower types. The theorem does not prescribe an arbitrary lower type. The optimality assertion in Theorem 2 has a rectangular test space hypothesis.

## How to check the files

Use Python with assertions enabled and NumPy. The replay was tested with Python 3.12.4 and NumPy 2.2.0. From this directory run

~~~sh
python -B replay.py
~~~

The driver compares the computed lines with the accompanying output files. It needs neither a network connection nor any earlier volume. The examples include a negative control at 601. A vanishing reverse triple there does not certify the unit condition. The paper discusses this distinction in Section 8 and Appendix F5.

| Entry | What it checks |
|---|---|
| [flag.py](flag.py) | Small flag orbits, group actions and the Burnside calculation in Appendix F |
| [cuts.py](cuts.py) | Loss of row directions, carries and the optional sieve constants in Appendix A.7 |
| [transfer23.py](transfer23.py) | Transfer identities and deliberately incorrect variants in Appendix T |
| [examples/checks.py](examples/checks.py) | Commutants, trace tests, collision bounds and the two replays below |
| [examples/symbol.py](examples/symbol.py) and [examples/trace.py](examples/trace.py) | Local symbol data and the finite trace calculation |
| [examples/twolines.py](examples/twolines.py) | Two lines in the compositum of the real cubic fields of conductors 7 and 9 |

The trace calculation is provided as a stand-alone Python file. The examples compare against saved outputs, including the [trace rows](examples/trace.out). These scripts verify finite identities, selected local data and numerical margins. They do not compute the full Tate–Shafarevich group of an example or verify the general proof.

To typeset the manuscript in a working copy with TeX Live and pdfLaTeX, run

~~~sh
pdflatex -no-shell-escape -halt-on-error layers.tex
pdflatex -no-shell-escape -halt-on-error layers.tex
~~~

The PDF may contain build-dependent metadata. The distributed PDF is the reference file for byte verification.

## Research status

AI systems generated the manuscript and computational materials and conducted internal adversarial checks. No independent human verification, formal certification, peer review or independent replication of the cited theorems is claimed. This release does not assert priority. The literature note records the limits of the comparison and the analytical inputs.

