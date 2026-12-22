# Problem 335

Frozen 2026-12-22 04:37:38 UTC under `docs/verification.md`.
Scope includes the entire written proof and the application
to this question. No native L-claims are consumed. Formalizations
are outside scope. Use external theorems at statement depth unless
indicated below.

## wiki/problems/additive_combinatorics/E0335/_index.md

**Statement.** Let $d(A)$ denote the density of $A\subseteq \mathbb{N}$.
Characterise those $A,B\subseteq \mathbb{N}$ with positive density such that

$$
d(A+B)=d(A)+d(B).
$$

## wiki/problems/additive_combinatorics/E0335/claims/2026_11_12_howe_huffman_kohlmeyer_kruer.md

**Claim.** For any two sets of positive integers with positive natural
densities put $s=d(A)+d(B)$ and let $\gamma$ be the infimum over $q\ge1$
of the fraction of residues modulo $q$ met by $A+B$. The authors claim
that $A+B$ has density $s$ if and only if $\gamma=s$, or $s<\gamma$ and
one of their three alternatives holds. These describe parallel circle
intervals with full background classes, two periodic sets up to density
zero, or a sparse exceptional section. In the last two cases their
interval tests are equivalent to density zero of specified exceptional
sums. Thus the criterion covers every pair, but it does not reduce every
case to a construction by rotations.

## Written proof and premises

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[November 2026 proof notes](https://github.com/Ghuffy1/erdos-335/tree/29e64ce67b4999f76657bb4b51e306076f59e689/paper).
Read notes/FULL_CANDIDATE_PERIODIC_FORM_20261111T0010Z.md as the
target, together with FULL_CANDIDATE_20261110T2357Z.md, all eleven
supporting notes and gluing-details.md. The two classification
statements differ. Include necessity, sufficiency, both exact tests,
the modular boundary and the passage from profiles to literal sets.
Use positive integers and ordinary prefix densities. The notes omit
status, review and finite diagnostic commentary.

The PDFs contain statement pages and adjacent definitions. Use the
printed numbering. Ackelsberg and Richter, arXiv:2604.12864v1,
Theorems 1.1, 1.3, 1.4, 8.7 and 9.1 and Proposition 15.1 are in
ackelsberg-richter.pdf. Griesmer, arXiv:1112.6403v3, Proposition 1.1
and Theorem 1.3 are in griesmer-compact.pdf. Griesmer,
arXiv:1807.01694v3, Proposition 10.2, Corollary 10.4 and Lemma 10.14
are in griesmer-loeb.pdf. For finite nonempty subsets S,T of an
abelian group with sum stabilizer H, finite Kneser gives
|S+T| ≥ |S+H| + |T+H| − |H|. Check each transfer and application
including measurability, normalization and restrictions to subgroups.
