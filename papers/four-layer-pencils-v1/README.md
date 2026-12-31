# Four-layer orbit counts with regular pencils and unequal widths

Anonymous, version 1. [Paper](pencils.pdf) and [LaTeX source](pencils.tex).

We count simultaneous similarity classes of ordered pairs over the ternary field. The weight of a class is the number of dual conjugation orbits for the unit group of its endomorphism algebra. The two operators can fail to commute.

* For four equal widths r, if each adjacent pencil is regular as a polynomial pencil, the base-three logarithm of the sum of weights is 4r² + O(r). There need not be a single nonsingular rational direction. The paper also gives a sharp distribution estimate.
* For unequal widths, both operators must strictly lower the same four-step flag. A cube of rank at least 6m/29, in a space of dimension m, suffices for the stated trade-off when the common log-weight threshold is quadratic. The estimates allow affine correction terms in the lift of a centralizing operator.

The companion paper [A weighted orbit count for four layers over the ternary field](../four-layer-orbits-v1/four.pdf) supplies two incidence estimates and a numerator bound. The manuscript states the inputs and identifies the frozen companion version. All conclusions here concern finite algebras.

## Reproduction

From this directory run

```text
python -I -B replay.py
```

Use Python 3.10 or later with assertions enabled. There are no third-party Python dependencies. [The driver](replay.py) compares the five outputs as text, allowing platform newline conventions.

| Check | What is checked | Reference output |
|---|---|---|
| [flag.py](flag.py) | Exact rational subdivision for the short-space estimate and auxiliary interval tests | [flag.out](flag.out) |
| [moment.py](moment.py) | Rational Bernstein certificates, mixed projections, 78,732 small coefficient lists with constant terms up to similarity, and the nonzero affine correction in size three | [moment.out](moment.out) |
| [lifts.py](lifts.py) | Idempotent lifting counts over all unital subalgebras in size two | [lifts.out](lifts.out) |
| [exact.py](exact.py) | Endpoint subfield counts in sizes two and three, integrality through size ten and a dependent-rank control | [exact.out](exact.out) |
| [edges.py](edges.py) | All 15,876 ordered pairs of normalized pencils of width two and examples with four singular rational directions | [edges.out](edges.out) |

The rational certificates enter the proof. The small matrix examples only test particular steps. In the last script the cyclic arrangement of four colours is an additional stress test, distinct from the example in Section 4.4. The ordinary and control runs use different deeper blocks at each width and illustrate why directional ranks alone do not determine the centralizer.

To typeset, run `pdflatex -no-shell-escape -halt-on-error pencils.tex` twice. The files use standard AMS packages, Latin Modern, microtype and hyperref. A different TeX installation can give a different PDF.

## Status

Generated and reviewed using AI. No independent human verification or formal proof is claimed. The comparisons in the bibliography are limited in scope. No priority claim is made. The paper and commit are anonymous in content. Hosting and signing information may associate this release with other work. This directory adds no separate license grant.
