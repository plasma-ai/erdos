# Mathematical subject for Problem 689

Frozen 2026-12-22T02:51:25Z.

Registry PALOMAR-2026-09-20-000002-v1. Repository linrock/math-proofs at 54f272582dd71321ab9d458663d675edd3d0a463. Archive member erdos-689/Challenge.lean.

Targets Erdos689.Palomar.eventual_double_cover.

Source wiki/problems/integer_sequences/E0689/_index.md lines 25–47

**Statement.** Let $n$ be sufficiently large. Is there some choice of congruence
class $a_p$ for all primes $2\leq p\leq n$ such that every integer in $[1,n]$
satisfies at least two of the congruences $\equiv a_p\pmod{p}$?

**Formulation.** The erdosproblems.com wording of 2026-09-18 (page last edited 8
April 2026). Erdős's 1979 question carries no
qualification on $n$ ("Are there residues $c_p$ for every prime $p$ with
$2\le p\le n$ so that every positive integer $x\le n$ satisfies at least $2$
(or at least $r$) of the congruences $x\equiv c_p\pmod p$?", [Er79d] p. 79);
erdosproblems.com adds "sufficiently large", as the discussion thread agreed on
29 October 2025, since the claim fails for small $n$ (for $n=2$ the two integers
cannot each lie in two of the single class modulo $2$). His 1980 survey ([Er80],
p. 108, item 6) defines $f(x)$ as the largest integer for which one class per
prime up to $x$ makes every integer $n<x$ satisfy at least $f(x)$ of the
congruences and writes "I can not even prove that $f(x)\ge2$ for $x>x_0$"; the
erdosproblems.com question is $f(n)\ge2$ for all large $n$, its commentary's
$r$-fold question is Erdős's parenthesis and the survey's "perhaps $f(x)$ tends
to infinity together with $x$", the version over all moduli up to $x$ is Problem
1205, and Green's Problem 45 is the case $r=10$. A thread comment of 16 May 2026
notes that [Er80] has the interval open on the right ($n<x$), a difference that
does not affect the question for large $n$. Whether the classes are chosen for
every prime up to $n$ or only some does not matter, since an unused prime can
take any class; the count is of classes containing the integer.

Source wiki/problems/integer_sequences/E0689/claims/2026_04_30_chojecki.md lines 40–45

**Claim.** Theorem 1.1 of P. Chojecki, *A greedy matching proof of Erdős's
two-fold residue-class problem*, working manuscript dated 27 April 2026, 10
pp., hosted on the author's research site, states that for all sufficiently
large $n$ one can choose a residue class for every prime $p\le n$ so that
every integer in $[1,n]$ lies in at least two of the classes, the statement of
[[problems/integer_sequences/E0689/_index|Problem 689]].
