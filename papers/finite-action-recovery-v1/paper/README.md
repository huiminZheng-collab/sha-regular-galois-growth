# Recovering generators and polynomial labels from finite group actions under length errors

This is the finite-module part of the local review. Read [recovery.pdf](recovery.pdf) or [the TeX source](recovery.tex). The arguments require no arithmetic comparison theorem. The opposite implication, from a finite-module quotient to a realization of that quotient in any other category, is outside the statements.

## Reproduction

Run these commands from this directory with TeX Live, Python 3.10+ and NumPy.

```
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error recovery.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error recovery.tex
python -I -B stress27.py
python -I -B ../tests/recover.py
```

Compare the numerical output with [stress27.out](stress27.out) and [the decoder log](../tests/recover.out). PDF metadata may change on recompilation. The exponent-27 program uses a fixed seed, exact modular arithmetic and ordinary NumPy matrices. Its 225 data sets test the general quotient lemma with small block widths and oblique subspaces. They need not obey the four-grade condition used in the decoding theorem. The first program checks the final correction separately from the closed-system score checks in the second.

## Review details

* In the passive equation of the pure system both group differences matter. After the active row has removed the opposite residues, the passive row still contributes an independent opposite head and a sign condition. Dropping one difference changes the score.
* A quotient by a length-one group and a submodule of colength one are both allowed. Neither is required to split. The spectral and direction gaps use the width of the interval for two scores evaluated on the same path. Summing two unrelated estimates would lose a factor of two.
* An inclusion at exponent 27 can induce both a kernel and a cokernel after reduction modulo nine multiples. This source of extra error is independent of the distinction between a path to an observation and a path through that observation between two exact endpoints.
* At exponent 27 the naive identification from exponent nine misses the term from the nonzero triple of the second opposite difference. The correction in Lemma 6 uses a section of each projection individually. No simultaneous splitting of all projections of the kernel is assumed.
* The category-theoretic precedents were checked at [Bubenik, Scott and Stanley, Definition 3.7 and Lemma 3.8](https://arxiv.org/pdf/1809.09654v4#page=10), [Bongartz, §2.1 and Corollary 1](https://arxiv.org/pdf/1611.02017v5#page=7), and [Gregory and Prest, Theorem 4.3](https://arxiv.org/pdf/1411.3221v2#page=10). Bongartz works over an algebraically closed field. Section 6 gives a direct equal-characteristic comparison over the finite field and explains the direction of the head functor at exponent nine. This was a targeted reference check, without an exhaustive priority search.

The research draft and the new checks were generated with AI. Human peer review and formal proof verification have not been established.
