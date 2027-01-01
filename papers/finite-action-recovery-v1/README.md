# Recovering generators and polynomial labels from finite group actions under length errors

[Paper](paper/recovery.pdf) · [Source](paper/recovery.tex) · [Reproduction and references](paper/README.md)

An anonymous AI-generated research manuscript about finite modules. Independent human review and formal verification are not claimed. The mathematical assumptions are in Section 1. The agent checks are internal. The scope excludes arithmetic realization. The construction shows order of growth in the error budget, without claiming optimal numerical constants.

The observation includes the action but no chosen frame. The error is measured from one model to one observation. The score comparisons and the common-quotient constructions give different sufficient and obstruction constants. Only the latter use the special choices of labels and deeper jumps given in Sections 4–5.

The small checks below are illustrative. From here, run

    python -I -B tests/recover.py
    python -I -B paper/stress27.py

Use Python 3.12 and NumPy 2.2.0 to match the recorded environment. Compare standard output line by line with the respective .out file. Keep assertions enabled. The first check tests two separate observations. In a direct sum of one degree-two companion and one scalar marker block, one observation kills a diagonal order-three subgroup in the triples of the W row, and the other restricts to the kernel of a diagonal head functional. Both changes are nonsplit already as abelian groups. The reported maxima are taken after adding the image lengths of all summands. The program also checks a tie and the effect of dropping one term. The second program checks the correction at exponent 27, with the stable closure of the prescribed kernel. It includes a negative control without the correction.
