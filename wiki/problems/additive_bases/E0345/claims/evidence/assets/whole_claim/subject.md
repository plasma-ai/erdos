# Problem 345

Frozen 2026-12-22 04:33:26 UTC. The subject is the written proof of
Theorem 1.1 and its application to the question. There are no native
L-claim premises.

## wiki/problems/additive_bases/E0345/_index.md

**Statement.** Let $A\subseteq \mathbb{N}$ be a complete sequence, and define
the threshold of completeness $T(A)$ to be the least integer $m$ such that all
$n\geq m$ are in

$$
P(A) = \left\{\sum_{n\in B}n : B\subseteq A\textrm{ finite }\right\}
$$

(the existence of $T(A)$ is guaranteed by completeness).

Is it true that there are infinitely many $k$ such that $T(n^k)>T(n^{k+1})$?

## wiki/problems/additive_bases/E0345/claims/2026_11_10_howe_et_al.md

**Claim.** For infinitely many $k\ge1$, the least threshold for sums of
distinct positive $k$th powers is strictly larger than that for $(k+1)$th
powers. Both thresholds include their endpoints. This answers
[[problems/additive_bases/E0345/_index|Problem 345]] affirmatively.

## Written subject

The short file names identify the six prints supplied to both readers.
The five outside premises were supplied at statement depth.

- `345.pdf` was Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam
  Kruer, [Infinitely many decreases in the thresholds for sums of distinct powers](https://github.com/Ghuffy1/erdos345/blob/78012848fd02d20ffd2d2dec70fdc7408483f201/paper/erdos345-proof.pdf),
  dated 8 November 2026, public 10 November 2026. Pages 1–14 cover
  Theorem 1.1 and its full proof, including the endpoint conventions.
- `kim.pdf` gave [Kim](https://cs.uwaterloo.ca/journals/JIS/VOL20/Kim/kim6.pdf),
  pp. 1–2, Theorem 1 and Definitions 2–4 on the largest exception.
- `fan.pdf` gave [Fan and Pollack](https://math.colgate.edu/~integers/aap9/aap9.pdf),
  pp. 1–3 of the journal edition, Theorem 1 (4) only.
- `belov.pdf` was [Belov and Konyagin](https://www.mathnet.ru/eng/mzm1756),
  *Mat. Zametki* 59 (1996), pp. 627–629, the short Russian note.
  The decreasing $K$ on p. 628 fixes the sum of the nonnegative
  nonincreasing integer cosine coefficients at $J$. Corollary 1 on
  p. 629 bounds it through the decreasing $M$ by $O(\log^3 J)$ for
  $J\ge3$. Integrality limits the support to the first $J$ positions.
  For $J=1,2$ take $J$ copies of frequency one and constant $J$.
  The review covers the deduction of (2.2)–(2.4) with an absolute
  implied constant. The numerical prefactor of (2.1) is outside scope.
- `nair.pdf` gave [Nair and Tenenbaum](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf),
  PDF pp. 1–2, Shiu's estimate in the introduction as used for (5.6).
- `lev.pdf` gave [Lev](https://arxiv.org/abs/0806.4580v1),
  arXiv:0806.4580v1, pp. 1–4, Corollary 1, the interval length
  convention and its conversion to cardinality.
