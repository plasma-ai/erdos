# Problem 489

Frozen on 22 December 2026 at 05:25:22 UTC. The contract was
`docs/verification.md`. The Statement and Claim below were supplied
with the full text of the [reconstruction](derivation.md).

## wiki/problems/integer_sequences/E0489/_index.md

**Statement.** Let $A\subseteq \mathbb{N}$ be a set such that $\lvert A\cap
[1,x]\rvert=o(x^{1/2})$. Let

$$
B=\{ n\geq 1 : a\nmid n\textrm{ for all }a\in A\}.
$$

If $B=\{b_1<b_2<\cdots\}$ then is it true that

$$
\lim \frac{1}{x}\sum_{b_i<x}(b_{i+1}-b_i)^2
$$

exists (and is finite)?

## wiki/problems/integer_sequences/E0489/claims/2026_07_15_snyder.md

**Claim.** For every $A\subseteq\mathbb N$ with $|A\cap[1,x]|=o(\sqrt x)$, if
the integers divisible by no member of $A$ form an infinite set
$B=\{b_1<b_2<\cdots\}$, then

$$
\frac1x\sum_{b_i<x}(b_{i+1}-b_i)^2
$$

converges to a finite real limit as $x\to\infty$. This answers
[[problems/integer_sequences/E0489/_index|Problem 489]] yes. The hypothesis
that $B$ is infinite is the write-up's; it excludes only the case $1\in A$,
where $B$ is empty.

## Written scope and premises

The examination covered all 213 lines of
`wiki/problems/integer_sequences/E0489/claims/evidence/assets/whole_claim/derivation.md`,
including the passage to strict real cutoffs. The reconstruction follows
Colin Snyder's argument submitted on 15 July 2026. The source links
identify provenance only. The review used no native claims, results
from the outline or Lean theorems as premises. It included no formal
replay.

There are no nonstandard external inputs. The Chinese remainder
theorem used here says that for pairwise coprime positive moduli,
residues modulo their product correspond bijectively to tuples of
residues modulo the individual moduli. The correlation inequality,
sieve bounds, geometric count and limit arguments are all in scope.
