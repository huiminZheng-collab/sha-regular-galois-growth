# Verification notes for Volume XIX, version 1

The preprint was checked against its own hypotheses. Separate AI reviews considered the arithmetic and coordinate comparison, the orbit count with bounded rank errors, and the individual proper fields and finite cutoffs. This is a record of the checks and limitations, not an independent certification of correctness.

## Arithmetic

* The prime lemma uses opposite actions of complex conjugation over the quadratic cyclotomic field. Earlier conductor fields give reverse zeros. The Kummer column remains arbitrary, including when the real cubic field of conductor nine is a subfield. The elementary sieve runs with each list fixed before the parameter tends to infinity. Its exceptional support bound is absolute.
* At bad designated places the quotient curve has Tate widths 2 and 1. The source has widths 6 and 3 and fails the same local test. The tangent evaluation uses normalized functions with the sign at their common pole.
* The pairing and restriction calculations use finite Selmer duality. See [Morgan–Smith, Sections 6.1–6.2](https://arxiv.org/pdf/2103.08530v3#page=40) and [their field-change Corollary 4.9](https://arxiv.org/pdf/2206.13403v1#page=14). The two isogenies are taken in opposite directions. Transfer of local point images uses point traces. The rank estimate precedes the use of bounded restriction kernels. No general finiteness assertion for the full Tate–Shafarevich group is needed.
* Formula (10) uses one Kummer class for a whole line. Replacing a Frobenius lift by a left translate from the subgroup changes the cocycle by inner conjugation. The period component sign appears twice. The bounded point ambiguity applies to an entire vector. Equation (12) uses the same coordinates on input and output and only intersects subspaces for one pair of curves.

## Counting

At four lines the ordered matrices cost \(12m^2+8m^2-O(m)\) ternary digits. Excluding intermediate ranks uses a simultaneous small restriction of a cyclic product and an independent skew matrix. For nearly invertible upper-right change blocks, equation (15) confines the cross skew blocks to \(3^{O(m)}\) choices. Opposite arrows alone do not suffice. The remaining changes cost at most \(2m^2+O(m)\) digits, by a centralizer estimate and orthogonal coset counts. This gives \(18m^2-O(m)\), with \(m=2n\).

The cyclic proper fields require only one matrix up to similarity after bounded losses. At higher cutoffs the long part has bounded generator number. The proof counts types over an order inside a product of discrete valuation rings. A single selection uses the original distinct nine-torsion representatives. The exponent allows a fresh linear loss in m and a logarithmic loss in the cutoff. It does not promise refinement of an arbitrary fiber.

## Scope of the comparison

The [publisher abstract of Ouyang–Xie](https://link.springer.com/article/10.1007/s00209-024-03527-3) treats fixed cyclic extensions. The subscription text was unavailable for a detailed comparison. [Xu, Corollary 7.2](https://arxiv.org/pdf/2612.32072v1#page=33) varies cyclic cubic fields for a fixed curve and compares the underlying nine-torsion groups. Here the field is fixed and the curves vary. Public catalogue and repository searches have limited coverage. No absolute priority claim follows.

The proof is independent of earlier hypotheses on higher arithmetic labels and comparison with models at height three. The numerical examples test selected inputs and identities. The proof of the asymptotic statements is mathematical, not a numerical inference.
