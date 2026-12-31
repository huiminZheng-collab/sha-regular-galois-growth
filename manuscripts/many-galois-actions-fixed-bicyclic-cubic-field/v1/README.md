# Many Galois actions on the same finite Tate–Shafarevich torsion over a fixed bicyclic cubic field

[Paper](actions.pdf) · [TeX](actions.tex) · [Verification notes](REVIEW.md)

For each fixed extension of the rationals with group \(G=C_3^2\), the paper gives semistable rational elliptic curves of distinct j-invariants and uniformly bounded rank over that field. In the four-line construction there are at least \(3^{72n^2-O_K(n)}\) different unmarked G-actions on the nine-torsion of the Tate–Shafarevich group, with a common three-torsion module, common underlying 27-torsion group, and common individual proper-field 27-torsion modules. The collection may depend on n. Group elements retain their names.

The prime lists vary. The nine-torsion modules already differ. The paper does not prove abundance over a fixed nine-torsion module or fix the maps between fields. Proposition 1.2 allows one additional finite cutoff chosen before simultaneous selection.

## Reproduction

Use Python 3.10 or newer and NumPy with assertions enabled. From this folder run

~~~text
python -B replay.py
~~~

The runner compares the output of each script with its saved text after newline normalization. The saved output of the runner is in `replay.out`. To repeat the prime search instead of checking the seven given sets of primes, run

~~~text
python -B replay.py --search
~~~

The prime examples are over the compositum of the real cubic fields of conductors 7 and 9. The scripts verify the prime prescriptions, congruences, selected local identities, finite matrix calculations, and negative controls. No computation of an actual Tate–Shafarevich group or asymptotic constant is claimed.

For a PDF build run the following command three times with pdfLaTeX and Latin Modern installed.

~~~text
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode actions.tex
~~~

PDF byte identity across builds is not assumed.

## Status

This is an AI-generated research preprint and verification package. The work received separate AI checks. There is no claim of human peer review, formal verification or priority. The host account and references to preceding work can be identifying.
