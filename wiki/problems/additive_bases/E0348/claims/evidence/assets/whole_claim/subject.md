# Written subject for Problem 348

Frozen 2026-12-22 00:54:48 UTC.

## Statement

wiki/problems/additive_bases/E0348/_index.md (Statement)

For what values of $0\leq m<n$ is there a complete sequence
$A=\{a_1\leq a_2\leq \cdots\}$ of integers such that  $A$ remains complete after
removing any $m$ elements, but   $A$ is not complete after removing any $n$
elements?

## Claim and scope

wiki/problems/additive_bases/E0348/claims/2026_09_09_geneson.md (Claim)

Call a sequence $A=(a_i)_{i\ge1}$ of integers complete when every
sufficiently large integer is a sum of terms with distinct indices, each
occurrence used at most once, and let a deletion remove occurrences. For
integers $0\le m<n$ there is a nondecreasing integer sequence that stays
complete after every deletion of $m$ occurrences and is incomplete after every
deletion of $n$ occurrences if and only if $m\le1$. So the pairs
[[problems/additive_bases/E0348/_index|Problem 348]] asks for are exactly those
with $m\in\{0,1\}$: the powers of $2$ give $m=0$, $n=1$, and the Fibonacci
sequence $1,1,2,3,5,\ldots$ gives $m=1$, $n=2$, while no sequence works for any
$m\ge2$.

Review Jesse Geneson’s Theorem 1 including both constructions and the central-interval theorem used for necessity.

## Proof source

The supplied text was lines 13–17 and 37–376 of the transcription of
Geneson's paper in
`library/additive_bases/geneson_2026_deletion_thresholds_exponential_examples_complete_sequences/geneson_2026_deletion_thresholds_exponential_examples_complete_sequences.md`
at the time above. It includes the central-interval theorem, the
classification and both examples. The corresponding text is on
p. 1 and in Sections 2–4, pp. 3–11, of
[Geneson's preprint, version 1](https://arxiv.org/pdf/2609.25107v1).
