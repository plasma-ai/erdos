# Problem 1207

Frozen on 22 December 2026 at 04:18:11 UTC. The contract was
`docs/verification.md`. The Statement and Claim below are the
extracts supplied for review. There were no native claim premises.

## wiki/problems/distance_problems/E1207/_index.md

**Statement.** Let $P_d(n)$ be such that in any set of $n$ points in
$\mathbb{R}^d$ there exist at least $P_d(n)$ many points which do not contain an
isosceles triangle. Estimate $P_d(n)$ - in particular, is it true that

$$
P_2(n)<n^{1-c}
$$

for some constant $c>0$?

## wiki/problems/distance_problems/E1207/claims/2026_07_06_lee_pohoata_zhu.md

**Claim.** Theorem 2 of Lee, Pohoata and Zhu gives an absolute constant
$\delta>0$ and, for every positive integer $n$, a set $P$ of $n$ points in
$\mathbb{R}^2$ in which every subset $A\subseteq P$ with $|A|\ge 2$ has some
distance repeated $\gtrsim |A|^2/n^{1-\delta}$ times. The set is a Minkowski
grid built from a totally real number field of high degree. Their Corollary
3(2) deduces that, for all large $n$, every subset of $P$ with at least
$n^{1-\delta}$ points contains an isosceles triangle. The paper counts three
equally spaced collinear points as a degenerate isosceles triangle, which
matches erdosproblems.com's reading of the case $d=1$ as the three-term
progression problem. Hence $P_2(n)\lesssim n^{1-\delta}$, so $P_2(n)<n^{1-c}$
for every $0<c<\delta$ and all large $n$. The paper says that this application
confirms the conjecture of Erdős in [Er80, p. 110].

## Subject

The planar power saving counts three distinct equally spaced collinear
points as an isosceles triangle. The review covers the uniform bound
in Theorem 2, Proposition 4, Lemmas 5–6 and the inference to Corollary
3(2). It uses the ordered count of pairs at a positive distance. For
an isosceles-free set of $m$ points each distance graph is a matching,
giving at most $m$ ordered pairs. Absorbing constants may require a
smaller positive saving.

The word grid in the frozen Claim refers to the ambient grid. The
proof on p. 7 takes an arbitrary $n$-element subset of it. A distance
of large ordered multiplicity need not occur on more than one
unordered pair when $m=2$.

## Sources

The short names identify the reading copies supplied to the two readers.
The following page ranges identify their contents.

- `lpz.pdf`. Sungchul Lee, Cosmin Pohoata and Daniel G. Zhu,
  *The Minkowski grid has robustly many repeated distances*,
  [arXiv:2607.05374v1](https://arxiv.org/abs/2607.05374v1), pp. 1–8.
  The ordered count appears on p. 1, Theorem 2 and the convention on
  p. 2, and Corollary 3(2) on p. 3. Proposition 4 is on p. 4, Lemma 5
  on p. 5, Lemma 6 on pp. 5–6 and the conclusion on pp. 6–7.
- `alo.pdf`. Alon et al., *Remarks on the disproof of the unit
  distance conjecture*,
  [arXiv:2605.20695v1](https://arxiv.org/abs/2605.20695v1), pp. 5–7.
  Page 5 gives the group with the real place split, the generator
  calculation, relation bound and tame discriminant bound. Proposition
  2.3, p. 6, identifies the numbering of the next reference.
- `hmr.pdf`. Hajir, Maire and Ramakrishna, *Cutting towers of number
  fields*, [arXiv:1901.04354v1](https://arxiv.org/abs/1901.04354v1),
  pp. 1–9. Theorem 2.8, pp. 8–9, corresponds to print Theorem 4
  according to Alon et al. Pages 1 and 3 restrict ramification to
  finite places. Pages 3–6 give the filtration, Theorem 1.4 and
  Proposition 1.10(ii) for the simultaneous quotient. The subject
  included the identity class of Chebotarev for finite Galois
  extensions of the rationals, giving infinitely many unramified
  completely split primes in each such extension.
- `mil.pdf`. J. S. Milne,
  [Algebraic Number Theory, v3.08](https://www.jmilne.org/math/CourseNotes/ANT.pdf),
  19 July 2020, PDF pp. 80–82, printed pp. 78–80. Proposition 4.26
  on printed pp. 79–80 gives the lattice and its covolume for a
  nonzero integral ideal.
- `poh.pdf`. Cosmin Pohoata, *Split primes and the Elekes-Rónyai
  problem*, [arXiv:2606.13619v1](https://arxiv.org/abs/2606.13619v1),
  pp. 5–7. Lemma 3.2, pp. 5–6, states the box bounds for $X\ge1$.
  The proof of Lemma 5 in the reviewed paper requires the lower
  bound for $X\ge0$.
