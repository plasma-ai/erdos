---
name: polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/sharp_asymptotic
title: The sharp first-order asymptotic of the least interpolation integral
desc: |
  For n distinct nodes in [-1, 1], n times the gap between 2 and the least
  value of the integral of the sum of squared Lagrange basis polynomials tends
  to Gamma(1/4)^4/(16 pi^2), so it does not tend to 1; stated and proved in
  the separate Lean formalization.
created: 2026-12-02T22:56:00Z
updated: 2026-12-02T23:36:59Z
---

***

## Statement

For distinct nodes $x_1,\ldots,x_n\in[-1,1]$ let
$l_k(t)=\prod_{i\ne k}(t-x_i)/(x_k-x_i)$ be their Lagrange basis polynomials,
let $I(x)=\int_{-1}^1\sum_k l_k(t)^2\,dt$, and let $m_n$ be the infimum of $I$
over all choices of $n$ distinct nodes in $[-1,1]$. Put
$c^*=\Gamma(1/4)^4/(16\pi^2)=1.0942198076\ldots$. Then:

1. $n\,(2-m_n)\to c^*$ as $n\to\infty$;
2. for every $\varepsilon>0$ there is $N$ such that
   $m_n\le2-(c^*-\varepsilon)/n$ for every $n\ge N$;
3. for every $\varepsilon>0$ there is $N$ such that
   $2-(c^*+\varepsilon)/n\le m_n$ for every $n\ge N$;
4. $n\,(2-m_n)$ does not tend to $1$.

Items 2 and 3 together are equivalent to item 1, and item 4 follows from item
1 because $c^*\ne1$. Item 4 says that the asymptotic
$\min I=2-(1+o(1))/n$ of
[[../wiki/problems/polynomials/E1131/_index|Problem 1131]] is false.

The statements concern the infimum. They do not assert that it is attained, and
they give no exact value of $m_n$ for a fixed $n$, no rate of convergence and
no minimizing nodes.

**Source.** The separate formalization identified on the
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/_index|source card]]:
`Solution.lean` exports `Erdos1131.erdos_1131`, `Erdos1131.minI_upper_bound`,
`Erdos1131.minI_lower_bound` and `Erdos1131.not_tendsto_one`, in this order
items 1 to 4. In `Challenge.lean` a node set is an injective map
$\{1,\ldots,n\}\to\mathbb R$ with values in $[-1,1]$ (`nodeSets`), so the nodes
are distinct and may include the endpoints; $l_k$ is Mathlib's
`Lagrange.basis`; $I$ is `lagrangeIntegral`, the interval integral of a
polynomial; and $m_n$ is `minI n`, the infimum of the values of $I$, a set that
is nonempty and bounded below by $0$. For $n=0$ the sum is empty and
`minI 0 = 0`; for $n=1$, `minI 1 = 2`; neither affects the four statements. The
problem's integrand $\sum_k|l_k|^2$ equals $\sum_k l_k^2$ for real polynomials.

**Proof pointer.** The upper bound, `Erdos1131/Upper/`, takes the nodes $\pm1$
together with the zeros of the Jacobi polynomial $P_{n-2}^{(5/4,5/4)}$, the
Gauss–Lobatto nodes for the weight $(1-x^2)^{1/4}$: an integrated form of
Fejér's identity gives $2-I$ exactly at these nodes, and estimates from the
Liouville normal form of the Jacobi equation turn it into a Riemann sum whose
limit a finite Hilbert transform evaluates. The lower bound, `Erdos1131/Lower/`,
holds for every node set: along a sequence of node sets the node polynomials
converge in a Hardy space of the disk, and a comparison with the Legendre
reproducing kernel bounds $\limsup n(2-I)$ by an energy that an
arithmetic–geometric mean inequality bounds by $c^*$. `Erdos1131/Constant.lean`
proves $c^*>1$, and `Erdos1131/Assembly.lean` and `Erdos1131/FinalAssembly.lean`
combine the two bounds. The project's `blueprint/` holds the paper proofs.

**Read depth.** Claims checked: the four target statements and the three
definitions they use were read clause by clause in `Challenge.lean` on
2026-12-02 against the Statement above. The proofs were not read line by line.
The
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/replay_receipt|mechanical receipt]]
records the build, Comparator, the empty-environment kernel replay and the
standard-axiom closure of all four. The
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity/grade|separate grade]]
passed the statement review on 2026-12-02. Together they support acceptance of
this external result, with no numerical tier. The paper proofs in the project's
`blueprint/` are accepted by no check here.

**Bears on.**

- [[../wiki/problems/polynomials/E1131/_index|Problem 1131]]: answers the
  second question no and gives the least value of $I$ to first order in $1/n$;
  it does not give the exact least value for a fixed $n$.
