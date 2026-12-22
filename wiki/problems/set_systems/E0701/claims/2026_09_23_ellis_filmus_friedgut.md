---
name: problems/set_systems/E0701/claims/2026_09_23_ellis_filmus_friedgut
title: Short spectral proof of Chvátal's conjecture
desc: |
  Ellis, Filmus and Friedgut prove that in a downset on a finite nonempty
  ground set, some star attains the maximum size of an intersecting subfamily.
  Their spectral proof uses the Boolean Fourier transform.
authors:
- David Ellis
- Yuval Filmus
- Ehud Friedgut
status: accepted
claim: proved
scope: full
evidence:
- reviewed
published: 2026-09-23
submitted: null
links:
- url: https://arxiv.org/abs/2609.28404v1
  kind: preprint
  date: 2026-09-23
- url: https://arxiv.org/abs/2609.28404v2
  kind: preprint
  date: 2026-10-05
- url: https://arxiv.org/abs/2609.28404v3
  kind: preprint
  date: 2026-10-22
- url: https://www.erdosproblems.com/forum/thread/701/proof-claims#proof-claim-378
  kind: discussion
  date: 2026-09-30
created: 2026-10-07T08:02:13Z
updated: 2026-12-22T02:57:02Z
---

***

**Claim.** David Ellis, Yuval Filmus and Ehud Friedgut prove the modified
Statement of [[problems/set_systems/E0701/_index|Problem 701]] in Theorem 1
of *Chvátal's conjecture: a proof from The Book*
([arXiv:2609.28404v2](https://arxiv.org/pdf/2609.28404v2), p. 1).
Let $D$ be a downset on a finite nonempty set $V$. A largest star
$S_i=\{A\in D:i\in A\}$ is an intersecting subfamily of maximum size.
Here $X\cap Y\ne\varnothing$ is required for every pair of members of an
intersecting family, including $X=Y$.

**Argument.** For an intersecting $I\subseteq D$, let $U$ be the family
of all subsets of $V$ containing some member of $I$. Since $U$ is
intersecting, $h(X)=1_U(X)-1_U(V\setminus X)$ equals $+1$ on $U$,
$-1$ on its members' complements and zero elsewhere. Complementation
reverses the sign, so the mean is zero. In the orthonormal character basis
$\chi_A(X)=(-1)^{|A\cap X|}$ for the uniform measure on $2^V$, multiplication
by $h$ has entries $\widehat h(A\triangle B)$. Let $H$ be its principal
submatrix on $D$.

For each $A\in I$ the indicators of $A\subseteq X$ and $A\subseteq V\setminus X$
are eigenfunctions with eigenvalues $+1$ and $-1$, respectively. Both
depend only on coordinates in $A$, so their coefficients are supported
on $2^A\subseteq D$. They therefore retain their eigenvalues under
compression. The first list is independent by evaluation on $I$ in order
of increasing set size, which gives a triangular matrix with diagonal
ones. Complementing $X$ gives independence of the second list.
Consequently, with $D\triangle T=\{A\triangle T:A\in D\}$,

$$
2|I|\le\operatorname{tr}(H^2)
=\sum_{T\ne\varnothing}\widehat h(T)^2|D\cap(D\triangle T)|
\le\max_{T\ne\varnothing}|D\cap(D\triangle T)|
\le 2\max_{i\in V}|S_i|.
$$

The equality groups the squared entries of the symmetric matrix by
$T=A\triangle B$. Parseval bounds the sum of the weights by one. For
$i\in T$, the map $A\mapsto A\triangle T$ pairs the members of the
overlap, with exactly one member of each pair in $S_i$. Thus one choice
of a largest star works for every $I$.

**Acceptance.** Plasma AI accepted the written proof of Theorem 1 on
22 December 2026 UTC. An independent mathematical reviewer (GPT-6)
reported **refutation-failed** in the
[[problems/set_systems/E0701/claims/evidence/verify/whole_claim/report|whole-claim review]].
A separate mathematical grader (GPT-6)
[[problems/set_systems/E0701/claims/evidence/verify/whole_claim/grade|graded the report]] **PASS**.
Both worked in fresh contexts that day. They checked the complete
[reconstruction](evidence/assets/whole_claim/subject.md) for the finite
modified Statement, including the two multiplicities and the overlap
bound. The argument above makes explicit the complements of the entire
upset $U$ and the compression used in that reconstruction. Neither reader
consulted the original papers. The review excludes the infinite variant,
the other results of the note and the two earlier preprints.

**Source check.** On 22 December 2026 UTC Plasma AI separately compared
the reconstruction with the page images of Theorem 1 and §2 of
[version 2](https://arxiv.org/pdf/2609.28404v2) (pp. 1–3) and the
convention with
[[../library/set_systems/chvatal_1974_intersecting_families_edges_hypergraphs_hereditary_property/conjecture_p65|Chvátal's definition and conjecture]]
(§2, p. 62 and p. 65). Ellis, Filmus and Friedgut use the Fourier
multiplier with symbol $h$. Its matrix on $D$ is exactly $H$. They use
the vectors $p_A(B)=1_{B\subseteq A}$ and $q_A(B)=(-1)^{|B|}p_A(B)$.
The Fourier coefficient vectors of the indicators of avoiding and
containing $A$ above are $2^{-|A|}p_A$ and $2^{-|A|}q_A$, respectively.

**Related results.** Version 2 (5 October 2026) adds a claimed spectral
proof of Kleitman's conjecture (Theorem 2). The note also claims a bound
on the projection packing number and proposes two spectral conjectures
supported by numerical experiments. The authors credit
[[problems/set_systems/E0701/claims/2026_09_16_chang_liu_liu|Chang, Liu and Liu]]
with the first proof and draw on their ideas. They also report that
[[problems/set_systems/E0701/claims/2026_09_20_keevash|Keevash]]
proved Kahn's conjecture in complete generality shortly afterward.

**Claimant.** David Ellis, Yuval Filmus and Ehud Friedgut. In their AI
disclosure (version 2, p. 8) they report unsuccessful attempts to prove
two spectral conjectures with ChatGPT-6 Astra and Claude Fable 5.1. After
they supplied the preprint of Chang, Liu and Liu, ChatGPT-6 Astra proposed
a proof of the projection packing bound. When asked to simplify it, the
model gave the spectral proof of Theorem 1. The authors wrote the final
paper themselves, using ChatGPT only for proofreading at that stage.
The erdosproblems.com proof-claims entry of 30 September 2026 for Chang,
Liu and Liu names this note as related work. The note has no entry of
its own.
