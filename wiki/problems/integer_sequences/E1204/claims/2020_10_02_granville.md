---
name: problems/integer_sequences/E1204/claims/2020_10_02_granville
title: "Granville: Siegel zeros would make A(k) ~ k log k fail"
desc: |
  Granville (Acta Arith. 2022, refereed) proves that infinitely many Siegel
  zeros would give admissible sets of $\sim2y/\log y$ elements in $[0,y]$ for
  arbitrarily large $y$, so that $A(k)\sim k\log k$ would fail. There are no
  Siegel zeros, so the conditional claim decides nothing.
authors:
- A. Granville
status: accepted
claim: disproved
scope: conditional
evidence:
- refereed
published: 2020-10-02
submitted: null
links:
- url: https://arxiv.org/abs/2010.01211v1
  kind: preprint
  date: 2020-10-02
- url: https://doi.org/10.4064/aa201002-25-6
  kind: paper
created: 2026-10-07T21:33:46Z
updated: 2026-12-05T02:48:09Z
---

***

**Claim.** Corollary 3 of A. Granville, *Sieving intervals and Siegel
zeros*, Acta Arith. 205 (2022), no. 1, 1--19 (arXiv:2010.01211v1, 2 October
2020, the date this page carries): if there are infinitely many Siegel zeros,
then there are arbitrarily large $y$ with admissible sets of length $y$,
that is, inside $[0,y]$, having $\sim2y/\log y$ elements. The paper
introduces the corollary by recalling the belief that the largest
admissible set of length $y$ has $\sim y/\log y$ elements and says that
"our results show that this belief is untrue if there are Siegel zeros"
(arXiv v1, p. 5). The proof takes an interval left unsieved by the primes
up to $y^{1-\epsilon}$, of size $\sim2y/\log y$ by the paper's
Corollary 1, and deletes for each larger prime up to $y$ its
least-populated residue class.

The inversion, an authored one-line step that the
[[../library/integer_sequences/granville_2020_sieving_intervals_siegel_zeros/_index|Granville card]]
also records: $A(k)\le x-1$ exactly when an admissible $k$-set lies in an
interval of $x$ integers. So $k_j=\#A(y_j)$ gives
$A(k_j)\le y_j=(\tfrac12+o(1))k_j\log k_j$. With the known lower bound
$A(k)\ge(\tfrac12+o(1))k\log k$, $A(k_j)/(k_j\log k_j)\to1/2$, and
$A(k)\sim k\log k$, the question of
[[problems/integer_sequences/E1204/_index|Problem 1204]], fails.

**Hypothesis.** The claim is conditional on the existence of infinitely
many Siegel zeros: real zeros $\beta_q$ of the $L$-functions of real
primitive characters of conductor $q$ with $(1-\beta_q)\log q\to0$ along
a sequence. That hypothesis is false: the generalized Riemann hypothesis
for Dirichlet $L$-functions is accepted in this record
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
Lean proof of the Riemann hypothesis for Dirichlet $L$-functions]]), and
under it no Dirichlet $L$-function has a real zero above $1/2$, so there are
no Siegel zeros. The result is therefore true and decides nothing about
$A(k)$; both asymptotic questions of
[[problems/integer_sequences/E1204/_index|Problem 1204]] stay open.

**Acceptance.** Refereed: Acta Arithmetica 205 (2022). erdosproblems.com does
not cite the paper.

**Depends on.** No page of this wiki.
