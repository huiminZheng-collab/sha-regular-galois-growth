# A weighted orbit count for four layers over the ternary field

[Paper](four.pdf) · [LaTeX source](four.tex) · [Finite checks](check.py) · [Expected output](check.out)

Anonymous manuscript, version 1. A public account and its repository history may identify the uploader.

## What is counted

Fix the shift on four consecutive spaces of dimension r over the field with three elements. The second operator strictly lowers the image flag and may fail to commute with the shift. For each ordered simultaneous similarity class, count the orbits on the linear dual of the joint endomorphism algebra under conjugation by its units.

All logarithms are base three. In units of r squared, the log of the total weight tends to 4 and the largest log weight tends to 2. The boundary family realizes log class count and log weight with leading coefficients (3 − u², 1 + u²) for 0 ≤ u ≤ 1. The construction allows a linear error in the individual threshold. The proof uses standard finite-dimensional algebra and finite-field linear algebra. There is no arithmetic assumption or arithmetic conclusion.

## Replay

Use Python 3.9 or newer with the standard library and assertions enabled.

```sh
python -B check.py
```

For an automatic comparison, run this command from the same directory.

```sh
python -B -c "import pathlib,subprocess,sys; got=subprocess.check_output([sys.executable,'-B','check.py'],text=True); sys.exit(0 if got==pathlib.Path('check.out').read_text(encoding='ascii') else 1)"
```

To rebuild the paper, copy four.tex to a new directory and run the following twice with a TeX distribution containing Latin Modern, AMS packages, geometry, microtype and hyperref.

```sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error four.tex
```

The stored PDF is the version of record for this package. Rebuilding on a different system may produce different bytes.

## Checks and limits

* The marked-commutator check exhausts all 6,561 ordered pairs of two-by-two matrices. It compares affine and homogeneous counts after marking kernel planes.
* The width-one check enumerates all 729 second operators, verifies orbit sizes and compares the weighted sum with the Burnside numerator divided by the group order.
* A two-by-two negative control exhibits a combined rank of four where counting conditional ranks additively would give six.
* The width-two family check varies the deepest block exhaustively at nine choices of the two intermediate blocks per parameter. It checks the dimensions of the endomorphism spaces. It does not enumerate all orbits at width two.

These are finite consistency checks. They do not certify the proofs for arbitrary width. AI systems developed the mathematics, drafted the paper, wrote the code and performed internal adversarial checks. No independent human verification, formal verification, peer review or priority determination is claimed.

