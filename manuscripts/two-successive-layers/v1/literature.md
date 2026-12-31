# Literature, dependencies and notation

This note accompanies the [manuscript](layers.pdf). The literature check is dated 31 December 2026. The comparisons concern a fixed bicyclic cubic extension, varying semistable rational elliptic curves and variation in the group action at two successive finite levels.

## Related work

- [Aoki, Acta Arithmetica 112 (2004), Theorem 1.1](https://www.impan.pl/shop/en/publication/transaction/download/product/82298#page=2) uses a rational point of order three and a pairing to obtain unboundedness for semistable quotients over the rationals. The model is closely related. The present argument uses a split section and prescribed valuations to compare two layers of Galois actions.
- [Ouyang and Xie, Mathematische Zeitschrift 307 (2024), article 61](https://doi.org/10.1007/s00209-024-03527-3) discuss fixed cyclic extensions and varying elliptic curves. Only the publisher's abstract was accessible for this comparison. Possible overlap in the proofs has not been ruled out.
- [Graham, Hexagon 2612.00036v1, Theorem 1](https://hexagonmath.org/pdf/2612.00036v1#page=1) studies independent classes of composite order in quadratic-twist families over the rationals at 25. Counting classes and counting isomorphism types of Galois actions give different information.
- [Xu, arXiv:2612.32072v1, Corollary 7.2](https://arxiv.org/pdf/2612.32072v1#page=33) studies a fixed CM curve and varying cyclic cubic extensions over the Eisenstein field. The comparison is especially relevant to the requirement of a common abstract nine-torsion group. In the present paper the base extension stays fixed and the lower group action is fixed within a selected family.

This was a targeted search of publicly available papers and indexed records. It did not cover all subscription literature, unpublished manuscripts or code. It gives no basis for an absolute priority claim.

## External inputs

The arithmetic comparison uses [Morgan and Smith, Section 6 and (6.3)](https://arxiv.org/pdf/2103.08530v3#page=40) and their [field-change formula, Corollary 4.9](https://arxiv.org/pdf/2206.13403v1#page=14). The proof also uses class field theory, Kummer theory, Tate uniformization, Chebotarev and Mordell–Weil. The finite-layer arguments do not require a finiteness theorem for the whole Tate–Shafarevich group.

Appendix A uses a finite-character prime estimate. Its discussion of [Kai, Theorem 2.3.2](https://arxiv.org/pdf/2209.11816v3#page=9) explains the restriction on character twists and gives an argument using [Zaman, Lemma 2.2](https://arxiv.org/pdf/1502.05679#page=7). The quantitative ingredients in A.4 include [Leng, Sah and Sawhney, Theorem 1.2](https://arxiv.org/pdf/2402.17994v3#page=1), the interval formulation in [Teräväinen, Lemma 3.9](https://arxiv.org/pdf/2610.03707v2#page=8) and [Leng, Theorem 4](https://arxiv.org/pdf/2312.10772v5#page=5). The sampling scale is taken large after fixing the list, auxiliary field and test kernel. There is no uniform estimate here for fields of increasing degree.

## Reading Appendix T

The manuscript retains several historical labels. The following locations in the same paper give the corresponding definitions and calculations. In Appendix T the quotient curve is written as $B_{\rm ell}$ to distinguish it from a matrix. This is the curve denoted by $E$ in Section 2.

| Historical label | Location in this paper |
|---|---|
| XIII labels §2 | Section 2 for the split section and local width conventions, and Section 7 for the three toric directions |
| XIII labels §4 | Section 5 for the joint kernel, test coefficients and primitive data |
| XIV relations §§1–5 | Sections 3–5 for the finite layers, lifted columns and dual relation |
| XXI arithmetic §2 | Section 4 and Appendix F5 for the full within-line matrix and the normalization |
| XXI (14) | Section 6, equation (3), with the transfer calculation in Appendix T |

The finite checks accompany the manuscript. Their scope and execution instructions appear in the [reproduction guide](README.md).

