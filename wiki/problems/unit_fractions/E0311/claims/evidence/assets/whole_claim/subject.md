# Problem 311

Frozen on 22 December 2026 at 04:37:38 UTC. The whole written deduction
and its application are in scope. No native L-claim is consumed.
The formalizations are outside scope.

## wiki/problems/unit_fractions/E0311/_index.md

**Statement.** Let $\delta(N)$ be the minimal non-zero value of $\lvert
1-\sum_{n\in A}\frac{1}{n}\rvert$ as $A$ ranges over all subsets of
$\{1,\ldots,N\}$. Is it true that

$$
\delta(N)=e^{-(c+o(1))N}
$$

for some constant $c\in (0,1)$?

## wiki/problems/unit_fractions/E0311/claims/2026_12_18_astra.md

**Claim.** Theorem 1 states that $-\log\delta(N)/N$ converges to no
finite $c>0$, where $\delta(N)$ is the minimum nonzero distance from
one to a sum of distinct reciprocals with denominators in $[1,N]$.
This rules out the proposed asymptotic for every $c\in(0,1)$ in
[[problems/unit_fractions/E0311/_index|Problem 311]]. It leaves open convergence
to zero and does not identify the lower limit.

## Written proof and premises

The proof is Astra, *No positive limiting exponential rate for
reciprocal subset sums near one*, 18 December 2026,
[§§1–5](https://github.com/BarkaszPeter/erdos-311-reciprocal-subset-sums/blob/dd85cc9aa52f145de0e5efd5ffa2861b935c76a7/paper/reciprocal-gap.md#L11-L97).
The extract `reciprocal-gap.md` omits verification commentary. The
subject includes equality of the two minima, Lemma 1 and the exclusion
of every finite positive limit.

The external input [AV] is the inequality with its exceptional
alternative in `AdjoinRange.lean.txt` and `TowerCondition.lean.txt`
from [Sutherland's readable edition](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta).
`Bounded.lean.txt`, `Tangent.lean.txt` and `Tower.lean.txt` give
definitions. `Point.lean.txt` supplies the local determinant sum,
lines 1–27 of `P/EffectiveFaltingsCosets/IntegralSpecialisations/Point.lean`
under `src/`. The statement in `tower.md` is an extract from
`library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5.md`.
The links identify the edition. Reliance is at statement depth.
The rational specialization and the use of varying coordinate lists
are in scope. The underlying development, its full dependency tree
and compilation are outside scope.
