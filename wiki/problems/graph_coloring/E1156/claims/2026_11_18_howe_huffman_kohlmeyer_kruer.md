---
name: problems/graph_coloring/E1156/claims/2026_11_18_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer on anti-concentration at all orders
desc: |
  Has an error (the conditional mean for one weighted partition in §3.2,
  p. 9). The December Zigzag paper proves the stated bound separately.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: rejected
claim: answered
scope: full
published: 2026-11-18
submitted: null
links:
- url: https://hexagonmath.org/abs/2611.00582v1
  kind: preprint
  date: 2026-11-18
- url: https://hexagonmath.org/pdf/2611.00582v1
  kind: preprint
  date: 2026-11-18
created: 2026-12-20T02:39:15Z
updated: 2026-12-22T09:29:10Z
---

***

**Claim.** For $G\sim G(n,1/2)$ and any fixed $0<d<1/4$, Howe, Huffman,
Kohlmeyer and Kruer claim that
$\sup_{t\in\mathbb R}\mathbb P(|\chi(G)-t|\le n^d)\to0$.

**Covers.** Both questions of
[[problems/graph_coloring/E1156/_index|Problem 1156]]. The mass of any
deterministic set of at most $C$ integers is bounded by $C$ times this
supremum, even for widely separated values. For every positive
$\omega(n)\to\infty$ eventually bounded by $n^d$, the supremum would also
give the strict bound $1/2$ for every center at every sufficiently large
order.

**Depends on.**
[[../library/graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/theorem_1_1|Theorem 1.1 and §6]].
The paper uses estimates from Heckel and Panagiotou on tame colorings.

**Dating.** Hexagon records the initial deposit on 18 November 2026.
The manuscript itself is dated 17 November.

**Standing.** Rejected. The proof in
[Hexagon 2611.00582v1](https://hexagonmath.org/pdf/2611.00582v1)
has an error in the conditional mean on p. 9. The bound itself follows
from [[problems/graph_coloring/E1156/claims/2026_12_15_chatgpt_chan|Theorem 1 (B) of the December paper]].
Choose $0<\varepsilon<1/4-d$. Then $2n^d\le n^{\lambda(n)-\varepsilon}$
for all sufficiently large $n$, since $\lambda(n)\ge1/4$.
The paper credits AI assistance with developing and checking the argument
and drafting the text. Hexagon labels the text primarily AI-generated and
reports no part checked and understood by a human.

**Review.** On 22 December 2026 UTC an independent GPT-6 reviewer examined
the written proof and its application to both questions. The
[[problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/report|report]]
finds the proof defective and the statement unresolved. A second GPT-6
reader in a fresh context independently confirmed the error and
[[problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/grade|graded the report PASS]].
The [[problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/_index|review record]]
identifies the materials examined.

**Error.** The unnumbered single weighted mean in §3.2, p. 9, omits the
cost of excluding new independent sets. Put $p=q=1/2$ and

$$
\alpha_0=2\log_2 n-2\log_2\log_2 n+2\log_2(e/2)+1,\qquad
a=\lfloor\alpha_0\rfloor,\quad b=a-1,\quad c=b-1.
$$

At the transition $\alpha_0-a\to1/3$, the proof conditions on the
entire family $Y$ of independent $b$-sets (§3.1, p. 4). Write $H$ for
the set of all pairs internal to those sets. All pairs in $H$ must be
absent. One must also impose the event
$\mathcal A$ that no other $b$-set is independent. Trimming the choices
of matchings leaves this conditioning intact (§3.2, p. 6).

Take a typical family as on pp. 4–5, a remaining vertex set $V$ of size
$x\asymp n$ and a partition $\pi$ retained on p. 9. Of the $f$ pairs
within its classes, $h\le n^{2/5}$ belong to $H$. Write $R$ for the
other $f-h$ pairs. Let $N_x=\binom x2$, $M_V$ count edges in $V$,
$\theta=f/(qN_x)$ and $\lambda_V=f|H[V]|/N_x$.
For the weight $\exp(\theta(M_V-pN_x))$ times the indicator that $\pi$
is proper, the paper gives the conditional mean as $(1+o(1))B_\pi$, with

$$
B_\pi=q^f 2^h\exp\{-pf^2/(2qN_x)-\lambda_V\}.
$$

Forcing $R$ absent makes every class independent. Take any size-$c$
class $C$ and any vertex $v$ outside $C$ with no pair into $C$ in $H$.
Then $C\cup\{v\}$ is outside $Y$. If the $c$ pairs from $v$ to $C$
are all absent, this is a new independent $b$-set. Such extensions
violate $\mathcal A$. With $k_c=\Theta(n/\log n)$ classes of size $c$
and $q^c=\Theta((\log n)^2/n^2)$, their probabilities in the tilted
product law with $H$ and $R$ absent sum to $\nu+o(1)$, where

$$
\nu=k_c(n-c)q^c=\Theta(\log n).
$$

The effect on the mean requires a relative probability estimate.
Let $P_0$ be the product law with $H$ absent and $P_\theta^R$ the law
with $R$ also absent and the log odds of each free edge in $V$ raised
by $\theta$. The report controls the overlaps and the remaining
avoidance conditions in (B) and the calculation following it. It gives

$$
\frac{P_\theta^R(\mathcal A)}{P_0(\mathcal A)}
\le \exp\{-\nu+o(1)\}.
$$

The grade derives the mean by exponential tilting and checks that the
restrictions on the retained partitions leave a nonempty family. The
factor preceding this ratio is $(1+o(1))B_\pi$, so the mean is at most
$B_\pi\exp\{-\nu+o(1)\}=o(B_\pi)$, as in (A) of the report. Averaging
over placements on p. 9 offsets the factor $e^{-\lambda_V}$ only.

This loss is compatible with the upper bound (3.1). On pp. 9–10 the
proof needs a lower bound on the mean to control the relative second
moment. The proposed squared denominator is too large by a factor of at
least $e^{2\nu-o(1)}$. The calculation on p. 12 uses different
conditioning. A cancellation with the same loss in the pair estimate
could still occur, but the proof does not establish it.

The function $\alpha_0(n)$ increases without bound with steps $O(1/n)$
for large $n$. Thus integer orders approach the transition, which the
adjacent fixed ranges omit. Section 6, p. 16, needs precisely this case
to conclude the bound for all orders. The two deductions under
**Covers** remain valid if Theorem 1.1 holds.
