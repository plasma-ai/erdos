# Mathematical subject for Problem 654

Frozen Tue Dec 22 02:38:58 UTC 2026.

Registry PALOMAR-2026-11-03-000009-v1, ukniusanqian-alt/erdos654-lean at 3146ec1b4c120e366c10bbb92dec8de596cd7aa1. Archive member Challenge.lean supplied as Challenge.lean.

Targets Erdos654.erdos_654.variants.feng, Erdos654.erdos_654.parts.i.

Source wiki/problems/distance_problems/E0654/_index.md lines 28–43

**Statement.** Let $f(n)$ be such that, given any $x_1,\ldots,x_n\in
\mathbb{R}^2$ with no four points on a circle, there exists some $x_i$ with at
least $f(n)$ many distinct distances to other $x_j$. Estimate $f(n)$ - in
particular, is it true that

$$
f(n)>(1-o(1))n?
$$

Or at least

$$
f(n) > (1/3+c)n
$$

for some $c>0$, for all large $n$?

## Selected claim

Source wiki/problems/distance_problems/E0654/claims/2026_01_29_feng.md lines 69–71

The first question of
Problem 654, whether
$f(n)>(1-o(1))n$, has the answer no.

Source wiki/problems/distance_problems/E0654/claims/2026_01_29_feng.md lines 88–89

Hence $f(n)<3n/4$ for every
$n=4m$ with $m\ge10$, and $f(n)>(1-o(1))n$ fails.

Source library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_3.md lines 26–40

## Statement

Let $m\ge10$ be an integer, $n=4m$ and $K=\{10,11,\ldots,m+9\}$. Put

$$
P=\{(0,y):y\in\{3^k,-3^k:k\in K\}\},\qquad
Q=\{(x,0):x\in\{2^j,-2^j:j\in K\}\},
$$

and $S=P\cup Q$, a set of $n$ points in $\mathbb R^2$ (pp. 15--16). For
$u\in S$ let $\mathcal D(u)$ be the set of distances from $u$ to the other
points of $S$.

- **Lemma 3** (p. 16). No four points of $S$ lie on a circle.
- **Theorem 3** (p. 17). For every $u\in S$, $|\mathcal D(u)|<\frac34n$.

Source library/distance_problems/ukniusanqian_alt_2026_erdos654_lean/erdos_654.md lines 25–30

**Statement.** In `Challenge.lean`, `Erdos654.erdos_654.variants.feng`
states that for every integer $m\ge10$ some $4m$ points in the Euclidean
plane have no four on a circle and each determine fewer than $3m$ distinct
distances to the others. Thus the eventual lower bound $(1-\varepsilon)n$
for every $\varepsilon>0$ fails, the conclusion of `erdos_654.parts.i`
for Problem 654.
