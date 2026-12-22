# Problem 612

Frozen on 22 December 2026 at 05:00:27 UTC. No native L-claim is
consumed.

## wiki/problems/extremal_graph_theory/E0612/_index.md

**Statement.** Let $G$ be a connected graph with $n$ vertices, minimum degree
$d$, and diameter $D$. Show if that $G$ contains no $K_{2r}$ and
$(r-1)(3r+2)\mid d$ then

$$
D\leq \frac{2(r-1)(3r+2)}{2r^2-1}\frac{n}{d}+O(1),
$$

and if $G$ contains no $K_{2r+1}$ and $3r-1 \mid d$ then

$$
D\leq \frac{3r-1}{r}\frac{n}{d}+O(1).
$$

**Statement (modified).** Two questions, as the erdosproblems.com commentary
reads the display. Let $G$ be a connected graph with $n$ vertices, minimum
degree $d$, and diameter $D$. (i) If $G$ contains no $K_{2r}$ and
$(r-1)(3r+2)\mid d$, is $D\leq \frac{2(r-1)(3r+2)}{2r^2-1}\frac{n}{d}+O(1)$?
(ii) If $G$ contains no $K_{2r+1}$ and $3r-1\mid d$, is
$D\leq \frac{3r-1}{r}\frac{n}{d}+O(1)$? Each part is asked for every $r\geq 1$
(part (i) is empty at $r=1$), with $O(1)$ allowed to depend on $r$ and $d$; the
problem is settled when both parts are.

**Formulation.** The erdosproblems.com wording, accessed 2026-09-17 (the page
shows no last-edited date; "Show if that" is the erdosproblems.com text), read
as the two questions of the Statement (modified). The statement is the
Conjecture of Erdős, Pach, Pollack and Tuza (1989, pp. 78--79), which fixes
natural numbers $r,\delta>1$ (erdosproblems.com writes $d$ for $\delta$) and
lets $n\to\infty$; erdosproblems.com omits the hypothesis $r,\delta>1$.

The divisibility conditions are
part of the statement, and the $O(1)$ may depend on $r$ and $\delta$.

## wiki/problems/extremal_graph_theory/E0612/claims/2026_09_03_chen_chen.md

**Claim.** Hangdi Chen and Yaojun Chen, *Counterexamples to two conjectures
on the diameter of clique-free graphs*, state in their abstract a
construction that disproves the amended conjecture of Czabarka, Singgih and
Székely, including its $k$-colorable version, for every $k\ge7$ and
sufficiently large minimum degree, and, when $k=2r\ge8$ and $3r-1\mid\delta$,
part (ii) of the statement of
[[problems/extremal_graph_theory/E0612/_index|Problem 612]]: connected
$K_{2r+1}$-free graphs of minimum degree $\delta$ whose diameter exceeds
$\frac{3r-1}{r}\frac n\delta+O(1)$, for every $r\ge4$ and every sufficiently
large $\delta$ divisible by $3r-1$.

## Written proof

Hangdi Chen and Yaojun Chen,
[arXiv:2609.03346v1](https://arxiv.org/abs/2609.03346v1),
3 September 2026, *Counterexamples to two conjectures on the diameter
of clique-free graphs*. `chen.pdf` contains the notation, conjecture
statements and layer definitions on pp. 1–2 and the constructions and
proofs on pp. 3–10.

The question here is part (ii) of the modified Statement. Theorem 2.7
uses $k=2r$, $r\ge4$, $\delta\ge6(6r-5)(2r-1)(3r-1)$. The review covers the
claim for all the indicated fixed $r,\delta$, with $3r-1\mid\delta$
for its application to part (ii). The amended conjecture in the
claim excerpt is Conjecture 1.3 on p. 2. Its additional odd-$k$
assertion is in Theorem 3.5, for odd $k\ge7$ and $\delta\ge5k^4$.
It is separate from the application to part (ii).
Part (i) of the problem is outside the review.

## External premises

The two conjectures are targets. The source uses elementary properties
of finite simple graphs, graph distance and vertex colorings. The
weighted graph calculations and passage to ordinary graphs in §§2–3
are part of the argument under examination.
