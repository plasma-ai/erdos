# Mathematical subject for Problem 881

Frozen 2026-12-22 02:23 UTC.

Registry PALOMAR-2026-12-03-000121-v1, max-otc/crx-erdos-881 at 41353a7b3b1e9faf39b1360da42099d8e0fd251d, archive member Challenge.lean.

Targets Erdos881.erdos_881_disproof, Erdos881.erdos_881_counterexample.

**Statement.** Let $A\subset\mathbb{N}$ be an additive basis of order $k$ which
is minimal, in the sense that if $B\subset A$ is any infinite set then
$A\backslash B$ is not a basis of order $k$.

Must there exist an infinite $B\subset A$ such that $A\backslash B$ is a basis
of order $k+1$?

**Formulation.** The erdosproblems.com definitions page (read 2026-10-13) calls
a set $A\subseteq\mathbb N$ an additive basis of order $r$ when "all
sufficiently large integers are the sum of at most $r$ integers from $A$". The
page reads the question with that definition, at order $k$ in the hypothesis and
at order $k+1$ in the conclusion.

**Claim.** Guillabert and Camelo claim an asymptotic basis $A$ of order 17
for which no infinite deletion leaves an asymptotic basis of order 18.
This also rules out order 17 after deletion and so answers
Problem 881 in the negative.

# theorem_1_1

**Statement.** Write $hX$ for sums of exactly $h$ elements of $X$, allowing
repetition. The authors claim a set $A\subseteq\mathbb Z_{\ge0}$ and an
integer $t_0\ge0$ with $0\in A$ and every integer from $t_0$ onward in
$17A$. To each nonzero $a\in A$ one can assign a nonnegative integer
$n_a\notin18(A\setminus\{a\})$, with all the $n_a$ distinct.

# corollary_1_2

**Statement.** For $A$ as in
Theorem 1.1,
the paper claims that $A$ is an asymptotic basis of order $17$, but for any
infinite $B\subseteq A$ the set $C=A\setminus B$ is an asymptotic basis of
neither order $17$ nor order $18$. This holds both with exactly the indicated
number of terms and with at most that many.
