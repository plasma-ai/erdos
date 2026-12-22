# Mathematical subject

Frozen 2026-12-22T03:38:29Z.

## wiki/problems/integer_sequences/E0361/_index.md

**Statement.** Let $c>0$ and $n$ be some large integer. What is the size of the
largest $A\subseteq \{1,\ldots,\lfloor cn\rfloor\}$ such that $n$ is not a sum
of a subset of $A$? Does this depend on $n$ in an irregular way?

**Formulation.** The source, Erdős and Graham (1980, p. 59), asks how many
integers less than $n/k$, for fixed $k$ and large $n$, can be chosen with $n$
not a sum of a subset of them, and whether this depends on $n$ "in an
irregular way". erdosproblems.com's set $\{1,\ldots,\lfloor cn\rfloor\}$ with
real $c>0$ extends $c=1/k$, up to the endpoint $n/k$. Neither source defines
irregular. This page and its claims read the second question as asking whether
$f_c(n)/n$ fails to converge, the reading Beyer de Ryke's note states as its
interpretation.

## library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/erdos361_unconditional.md

## Statement

For real $c>0$ and an integer $n\ge1$ let $f_c(n)$ be the largest size of a set
$A\subseteq\{1,\ldots,\lfloor cn\rfloor\}$ such that $n$ is not the sum of a
subset of $A$. The theorem states that for every fixed real $c>0$

$$
\frac{f_c(n)}n-\Gamma_n(c)\to0\qquad(n\to\infty),
$$

where $\Gamma_n(c)$ is explicit. For $0<d\le\frac12$ put

$$
M_n(d)=\max\Bigl\{\frac d{q(n)},\ \sup_{p\nmid n}P_p(d),\ S(d)\Bigr\}.
$$

- $q(n)$ is the least positive integer that does not divide $n$.
- $p$ runs over the primes that do not divide $n$, and
  $P_p(d)=\frac1p\sum_{j=0}^{p-2}\max\bigl(0,\,d-\frac j{p-1}\bigr)$.
- $S(d)$ is the supremum over the integers $k\ge1$ of the length of
  $[0,d]\cap\bigcup_{j\ge1}\bigl(\frac j{k+1},\frac jk\bigr)$.

Then

$$
\Gamma_n(c)=
\begin{cases}
M_n(c), & 0<c\le\frac12,\\
c-\frac12+M_n(1-c), & \frac12<c<1,\\
c-\frac12, & c\ge1.
\end{cases}
$$

The limit is taken for each $c$ separately. The theorem gives no rate of
convergence, no uniformity in $c$ and no exact value of $f_c(n)$.

## wiki/problems/integer_sequences/E0361/claims/2026_12_16_zhuang_et_al.md

**Claim.** Zhuang, Li, Cai and Yang prove in Lean that
$f_c(n)/n-\Gamma_n(c)\to0$ as $n\to\infty$ for each fixed real $c>0$, where
$f_c(n)$ is the maximum in
[[problems/integer_sequences/E0361/_index|Problem 361]]. For $0<d\le1/2$,
$\Gamma_n(d)$ is the largest of $d/q$, the prime score and the interval
score. Here $q$ is the least positive integer not dividing $n$. The prime
score is the supremum over primes $p\nmid n$ of
$\sum_{j=0}^{p-2}\max(0,d-j/(p-1))/p$. The interval score is the supremum
over positive integers $k$ of the length of
$[0,d]\cap\bigcup_{j\ge1}(j/(k+1),j/k)$. For $1/2<c<1$,
$\Gamma_n(c)=c-1/2+\Gamma_n(1-c)$, and for $c\ge1$, $\Gamma_n(c)=c-1/2$.

**Covers.** A partial answer to
[[problems/integer_sequences/E0361/_index|Problem 361]]. It gives the leading
term of $f_c(n)$ at every fixed real $c>0$. The error is $o(n)$ for each
fixed $c$, with no rate stated, and no exact value of $f_c(n)$ is given. By
the theorem $f_c(n)/n$ converges exactly when $\Gamma_n(c)$ does. The theorem
does not itself say for which $c$ that happens.
