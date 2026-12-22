---
name: arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors
desc: |
  Li proves that the count of pairs with $\sigma(a)+\sigma(b)=\sigma(a+b)$
  and $a+b\le x$ grows faster than $x$ times any fixed power of $\log x$.
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T17:41:31Z
---

# arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/remark_1_2|remark_1_2]]: Li's remark that the identity sigma(a)+sigma(b)=sigma(a+b) has no diagonal
solution, because sigma(2m)/sigma(m) > 2 for every m, so its solutions come
in pairs (a,b), (b,a) with a and b distinct.

[[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_1|theorem_1_1]]: Li's preprint theorem that S(x)/(x (log x)^R) tends to infinity for every
fixed R > 0, so S(x) is not asymptotic to cx for any c > 0, proved through
the bound S(x) >> x (log x)^(3 kappa - 5) of (9.3) for each fixed kappa > 0.

[[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_3|theorem_1_3]]: Li's preprint theorem that for an absolute c_0 in (0,1) and each kappa > 0
there are at least c_kappa Y Q^2 Z (log Y)^(-6) coprime ordered pairs (u,v)
with c_0 Y <= u+v <= Y that satisfy the divisor-sum identity after
multiplication by 3600 but not before, uniformly in polylogarithmic Q and Z.

***

Eric Li, A resolution of Erdős Problem 1061 on the sum-of-divisors function.
arXiv preprint (2026). arXiv:2606.25849. The copy read for this card is
arXiv:2606.25849v1 (24 June 2026); the labels, sections, equation numbers and
page cited here are that version's. The arXiv record names arXiv's
non-exclusive distribution license (arXiv:2606.25849), every other right
reserved.

Li fixes $(K,M,N)=3600(15,31,508)$, three integers with common abundancy
index $\sigma(n)/n=806/225$ by (2.1). If six distinct primes above 127
satisfy (2.2)–(2.3), then $a=Kp_1p_2$, $b=Mp_3p_4$ satisfy the identity
with $a+b=Np_5p_6$. The change of variables in §3 gives the split quadric
$15y_1y_2+31y_3y_4+462y_5\zeta=0$. A three-parameter family of planes
on it carries the six affine forms (3.2)–(3.7). After computing the
lattice index and sieving the parameters, Li uses Bienvenu's
Proposition 2.1 to count simultaneous prime values uniformly over
the retained planes.

This gives the coprime pairs $(u,v)$ of Theorem 1.3. They fail the
equation before multiplication by 3600. The scaled pair $(3600u,3600v)$
solves it and so does every multiple by $g$ coprime to $3600uv(u+v)$.
Counting these multiples over geometrically spaced scales yields the
growth in Theorem 1.1. Li acknowledges extensive use of large language
models, primarily OpenAI's ChatGPT, in the research and technical
development (p. 2).

**Read status.** Proof verified for Theorems 1.1 and 1.3 with a separate
reconstruction of the prime estimate, and for Remark 1.2. The
[[../wiki/problems/arithmetic_functions/E1061/claims/evidence/verify/whole_claim/report|whole-proof review]]
and its
[[../wiki/problems/arithmetic_functions/E1061/claims/evidence/verify/whole_claim/grade|grade]]
cover [Li v1](https://arxiv.org/pdf/2606.25849v1), p. 1, mathematical
excerpts for p. 2, and pp. 3–25. The
[[../wiki/problems/arithmetic_functions/E1061/claims/evidence/verify/six_forms/_index|six-form record]]
identifies Plasma AI's derivation of the case Li uses. It retains
the actual integral shifts that reducing the offsets in Bienvenu's
(5.9) would move into the intervals. The review relies on two checked
literature statements, the inverse theorem at $s=4$ and Möbius
orthogonality for linear nilsequences. It gives no general verification
of Bienvenu's argument or full proofs of the two inputs.

Source: <https://arxiv.org/abs/2606.25849v1>.

**Bears on.** For [[../wiki/problems/arithmetic_functions/E1061/_index|Problem 1061]],
Theorem 1.1 rules out a linear asymptotic. Remark 1.2 shows that the
unordered count is half the ordered count. The precise order of growth
remains open.

**Results.**

- [[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_1|Theorem 1.1]]
  (p. 1): for every fixed R > 0, S(x)/(x (log x)^R) -> infinity, so S(x) is
  not asymptotic to cx for any finite c > 0; the page also records the bound
  S(x) >> x (log x)^(3 kappa - 5) of (9.3), p. 22, for each fixed kappa > 0.
- [[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_3|Theorem 1.3]]
  (p. 2): the two-height core theorem. For an absolute c_0 in (0,1) and each
  kappa > 0 there are constants c_kappa > 0, Y_kappa >= 3, Q_kappa >= 1 and
  Z_kappa >= 100 such that for Y >= Y_kappa, Q_kappa <= Q <= (log Y)^kappa
  and Z_kappa <= Z <= (log Y)^kappa there are at least
  c_kappa Y Q^2 Z (log Y)^{-6} distinct coprime ordered pairs (u,v) with
  c_0 Y <= u+v <= Y satisfying sigma(3600u)+sigma(3600v) = sigma(3600(u+v))
  but not sigma(u)+sigma(v) = sigma(u+v). The page also records the
  coefficient triple of Section 2 (p. 3) and the core discrepancy (8.13),
  p. 21.
- [[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/remark_1_2|Remark 1.2]]
  (p. 1): there are no diagonal solutions a = b, since
  sigma(2m)/sigma(m) > 2, so the unordered solution count is exactly S(x)/2.

The lemmas and propositions of Sections 3 to 8 (the lattice index, the
parameter sieve, local admissibility and the specialization of Bienvenu's
Proposition 2.1 as Propositions 7.1 and 7.2) are tools of the proof of
Theorem 1.3 and get no pages of their own.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
