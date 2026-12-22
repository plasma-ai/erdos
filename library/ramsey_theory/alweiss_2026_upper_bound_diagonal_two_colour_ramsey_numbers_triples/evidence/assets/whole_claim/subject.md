# Written subject for Problems 562 and 564

Frozen on 22 December 2026 at 03:46:01 UTC. The repository paths and
line numbers below refer to that extraction. The five extracts retain
their original wording and notation. The contract was
`docs/verification.md` as read that day. The accompanying
[premise specification](premises.md) gives the elementary background
and identifies the formulation extracts.

The single primary argument for both claims is Ryan Alweiss
(submitting contributor), *An upper bound for diagonal two-colour Ramsey
numbers of triples*, [Hexagon 2612.02598v2](https://hexagonmath.org/2612.02598v2),
version of 19 December 2026, [PDF](https://hexagonmath.org/pdf/2612.02598v2).
The original 68-page print is dated 13 December 2026. The mathematical
subject is §1 through the end of §13, including Theorem 1.1 and the
following consequence on p. 1, Lemma 1.2 with all its quantifiers, its
proof, and the deductions for each question below. The title block and
provenance statements on p. 1 supply no mathematical premise.

## Problem 562

From `wiki/problems/ramsey_theory/E0562/_index.md`, lines 26–61

**Statement.** Let $R_r(n)$ denote the $r$-uniform hypergraph Ramsey number: the
minimal $m$ such that if we $2$-colour all edges of the complete $r$-uniform
hypergraph on $m$ vertices then there must be some monochromatic copy of the
complete $r$-uniform hypergraph on $n$ vertices.

Prove that, for $r\geq 3$,

$$
\log_{r-1} R_r(n) \asymp_r n,
$$

where $\log_{r-1}$ denotes the $(r-1)$-fold iterated logarithm. That is, does
$R_r(n)$ grow like

$$
2^{2^{\cdots n}}
$$

where the tower of exponentials has height $r-1$?

**Formulation.** The erdosproblems.com wording as accessed 2026-09-17 (page last
edited 18 January 2026). $R_r(n)$ is the two-color Ramsey number of the complete
$r$-uniform hypergraph on $n$ vertices; in [EHR65] it is $g(n,r)=f(n,n,r)$,
the least $a$ with $a\to(n,n)^r$, and in the recent literature $r_r(n,n)$ or
$r(K_n^{(r)};2)$. The relation $\log_{r-1}R_r(n)\asymp_rn$ asks for constants
$c_r,C_r>0$ with $c_rn\le\log_{r-1}R_r(n)\le C_rn$ for all large $n$, that is,
for $R_r(n)$ to lie between two towers of $r-1$ exponentiations above a linear
function of $n$ (for $r=3$, between $2^{2^{c_3n}}$ and $2^{2^{C_3n}}$). The
upper half is a theorem of Erdős and Rado (1952), so the problem is the lower
half: a tower of height $r-1$ as a lower bound. The case $r=3$ is
[[problems/ramsey_theory/E0564/_index|Problem 564]], which erdosproblems.com
files as a special case of this one. This page counts tower height as the number
of exponentiations above the top term, as erdosproblems.com's picture does;
[EHR65] counts "factors", one more than that, and the recent literature writes
$\mathrm{twr}_i$ with $\mathrm{twr}_1(x)=x$, so that the problem asks for
$R_r(n)\ge\mathrm{twr}_r(c_rn)$.

From `wiki/problems/ramsey_theory/E0562/claims/2026_12_16_alweiss.md`, lines 33–38

**Claim.** For some absolute $C$ and all sufficiently large $n$, the
two-color Ramsey number of triples satisfies
$\log\log R_3(n)\le C(\log n)^3$.
Since $(\log n)^3=o(n)$, this would contradict the lower half of
$\log_{r-1}R_r(n)\asymp_r n$ at $r=3$. That one case suffices to refute
the assertion for all $r\ge3$. The theorem addresses only triples.

## Problem 564

From `wiki/problems/ramsey_theory/E0564/_index.md`, lines 26–48

**Statement.** Let $R_3(n)$ be the minimal $m$ such that if the edges of the
$3$-uniform hypergraph on $m$ vertices are $2$-coloured then there is a
monochromatic copy of the complete $3$-uniform hypergraph on $n$ vertices.

Is there some constant $c>0$ such that

$$
R_3(n) \geq 2^{2^{cn}}?
$$

**Formulation.** The erdosproblems.com wording as accessed 2026-09-17 (page last
edited 18 January 2026). $R_3(n)$ is the two-color Ramsey number of the complete
$3$-uniform hypergraph on $n$ vertices; in [EHR65] it is $g(n,3)=f(n,n,3)$, the
least $a$ with $a\to(n,n)^3$. The known upper bound has the same
double-exponential shape (statement 16.3 of [EHR65] gives
$R_3(n)\le2^{2^{4n-10}}$ for $n\ge3$), so a yes answer would fix $R_3(n)$ up to
the constant in the top exponent. erdosproblems.com files the problem as a
special case of [[problems/ramsey_theory/E0562/_index|Problem 562]], which asks
the same question for every uniformity. The wording does not say for which $n$
the bound must hold. It is read as its source reads it, for $n\ge3$ ([EHR65]
states its bounds for $2\le r\le b$), which agrees with the eventual reading up
to the value of $c$; for $n=1,2$ the inequality fails for every $c>0$, since
$R_3(1)=1$ and $R_3(2)=2$.

From `wiki/problems/ramsey_theory/E0564/claims/2026_12_16_alweiss.md`, lines 33–38

**Claim.** For some absolute $C$ and all sufficiently large $n$, the
two-color Ramsey number of triples satisfies
$\log\log R_3(n)\le C(\log n)^3$.
For every $c>0$, the double logarithm of $2^{2^{cn}}$ is
$cn\log 2+\log\log 2$. It eventually exceeds the claimed upper bound,
so the proposed lower bound would fail even on the eventual reading.

## Common source result

From `library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1.md`, lines 13–32

**Statement.** In
[[ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/_index|Alweiss's preprint]],
Theorem 1.1 (v1 and v2, p. 1), let $r_3(n,n)$ be the least $N$ such that
every red-blue coloring of the triples of $[N]$ has $n$ points with all
triples the same color. For some absolute $C$ and all sufficiently large
$n$, the claimed bound with natural logarithms is

$$
\log\log r_3(n,n)\le C(\log n)^3.
$$

In particular, for each fixed $c>0$ it would give $r_3(n,n)<2^{2^{n^c}}$
for all sufficiently large $n$.

**Proof pointer.** Section 1 of v2 rounds $n$ up to a power of two. Lemma
1.2 splits classes of pairs so that a red clique of half the target size
is rare or can be extended in the parent class, apart from exceptions.
Sections 1.2 and 1.3 iterate the split down to pairs. The resulting bound
on the probability of drawing two distinct vertices contradicts the bound
on the largest atom when $N\ge 10e^{R_0}$, with $\log R_0=O((\log n)^3)$.

The version under examination is v2 only. The historical attributions
in the extracts, other editions and any case of higher uniformity taken
as a separate question are outside the proof assignment.
