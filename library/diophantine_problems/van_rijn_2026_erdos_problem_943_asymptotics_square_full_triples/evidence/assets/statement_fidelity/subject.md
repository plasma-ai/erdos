# Mathematical subject for Problem 943

Frozen 2026-12-22T02:51:16Z.

Registry PALOMAR-2026-12-18-000012-v1. Repository royvanrijn/jacobian-research at 6f4b70168ca5613fe06c02062d35f09acc12c220. Archive member Erdos943Challenge.lean copied as Challenge.lean. Guide docs/verification.md copied as verification.md.

Targets Erdos943.erdos_943.

Source wiki/problems/diophantine_problems/E0943/_index.md lines 25–32

**Statement.** Let $A$ be the set of powerful numbers (if $p\mid n$ then
$p^2\mid n$). Is it true that

$$
1_A\ast 1_A(n)=n^{o(1)}
$$

for every $n$?

Source wiki/problems/diophantine_problems/E0943/claims/2026_12_13_van_rijn.md lines 38–42

**Claim.** Roy van Rijn claims that for each $\varepsilon>0$, uniformly
in $X\ge2$ and integers $1\le N\le2X$, the number of ordered pairs of
positive powerful integers $a,b\le X$ satisfying $a+b=N$ or $a-b=N$ is
$O_\varepsilon(X^\varepsilon)$. Taking $X=N$ for $N\ge2$ gives the
upper bound in [[problems/diophantine_problems/E0943/_index|Problem 943]].

Source wiki/problems/diophantine_problems/E0943/_index.md lines 50–53

The notation $n^{o(1)}$ is read as an upper bound, as in the
formal-conjectures statement. For $n>0$, allowing zero among the powerful
numbers adds only $(0,n)$ and $(n,0)$ when $n$ is powerful, and no pairs
otherwise.

Source library/diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/erdos_943.md lines 13–23

## Statement

In
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/_index|van Rijn's registered Lean package]],
`Erdos943Solution.lean`, lines 76–78, `Erdos943.erdos_943` states that
there is a function $e:\mathbb N\to\mathbb R$ tending to zero for which
the number of ordered pairs of powerful natural numbers of sum $n$ is
at most $n^{e(n)}$ for all sufficiently large $n$. Here `Nat.Powerful`
requires $p^2\mid n$ for every prime divisor $p$ and includes zero.
This is the formal-conjectures upper bound in
[[../wiki/problems/diophantine_problems/E0943/_index|Problem 943]].

Source library/diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/theorem_1_1.md lines 13–31

## Statement

In
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/_index|van Rijn's TeX manuscript]],
Theorem 1.1 (`thm:pairs`), $R_\pm(N;X)$ counts ordered pairs of positive
powerful integers $a,b\le X$ satisfying $a\pm b=N$. For each
$\varepsilon>0$ the claimed estimate, uniform for $X\ge2$ and integers
$1\le N\le2X$, is

$$
R_+(N;X)+R_-(N;X)\ll_\varepsilon X^\varepsilon.
$$

With the joint radical estimate available only in a fixed dimension
$m\ge2$, the stated bound is
$O_{m,\varepsilon}(X^\varepsilon\operatorname{rad}(N)^{2/m})$.
The first bound with $X=N$ gives the upper bound in
[[../wiki/problems/diophantine_problems/E0943/_index|Problem 943]] for $N\ge2$.
There is no positive representation for $N=1$.
