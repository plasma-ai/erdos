---
name: theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds
title: Large prime factors in intervals of length k beyond x^(2/3)
desc: |
  The integers m in (x, x + k] whose largest prime factor exceeds k number
  k log(log x / log k) + O(k / log x) when x^(2/3+delta) <= k <= x^(1-delta),
  which gives Problem 1184 for 1 < alpha < 3/2 and Problem 685 for
  n^(2/3+eps) <= k <= n^(1-eps).
tags: []
sources:
- problems/primes/E1184
- problems/factorials_binomials/E0685
id: L298
statement: |
  For an integer m >= 1 let P(m) be its largest prime factor, with P(1) = 1.
  For every delta in (0, 1/6) there are constants x_0(delta) and C(delta)
  such that, for every real x >= x_0(delta) and every integer k with
  x^(2/3 + delta) <= k <= x^(1 - delta), the number of integers m with
  x < m <= x + k and P(m) > k differs from k log(log x / log k) by at most
  C(delta) k / log x, with natural logarithms. Consequently:
  (a) for every fixed alpha in (1, 3/2), if k tends to infinity and
  n = k^(alpha + o(1)), then the number f(n, k) of i in {1, ..., k} with
  P(n + i) > k satisfies f(n, k) = (1 - rho(alpha) + o(1)) k, where rho is
  the Dickman function, which equals 1 - log u for 1 <= u <= 2;
  (b) for every fixed eps in (0, 1/3), the number omega(binom(n, k)) of
  distinct prime factors of binom(n, k) satisfies
  omega(binom(n, k)) = (1 + O_eps(1 / log n)) k sum_{k < p < n} 1/p as n
  tends to infinity, uniformly for integers k with
  n^(2/3 + eps) <= k <= n^(1 - eps).
status: proved
tier: 1
depends_on: []
created: 2026-11-25T12:34:55Z
updated: 2026-11-26T22:04:14Z
---

# Large prime factors in intervals of length k beyond x^(2/3)

[[theory/number_theory/_index|..]]

[[theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_proof|_proof]]: For each cofactor a <= x/k, Schoenfeld's bound, with the Riemann hypothesis
a theorem, counts the primes q > k with aq in (x, x + k]; once
k >= x^(2/3+delta) the errors sum to o(k / log x), and the sum over the
cofactors gives k log(log x / log k) + O(k / log x).

[[theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/_index|evidence/]]: The whole-claim review record of L298, with the assignment and the frozen
extraction the review read; the proof is analytic and has no executable
checker of its own.

***

## Statement

For an integer $m\ge1$ let $P(m)$ be its largest prime factor, with $P(1)=1$.
For every $\delta\in(0,1/6)$ there are constants $x_0(\delta)$ and $C(\delta)$
such that, for every real $x\ge x_0(\delta)$ and every integer $k$ with
$x^{2/3+\delta}\le k\le x^{1-\delta}$,

$$
\Bigl|\#\{m\in\mathbb Z:x<m\le x+k,\ P(m)>k\}-k\log\frac{\log x}{\log k}\Bigr|
\le C(\delta)\,\frac{k}{\log x},
$$

with natural logarithms. Consequently:

- (a) for every fixed $\alpha\in(1,3/2)$, if $k\to\infty$ and
  $n=k^{\alpha+o(1)}$, then $f(n,k)=\#\{1\le i\le k:P(n+i)>k\}$ satisfies
  $f(n,k)=(1-\rho(\alpha)+o(1))k$, with $\rho$ Dickman's function, equal to
  $1-\log u$ on $[1,2]$: the assertion of
  [[problems/primes/E1184/_index|Problem 1184]] for these $\alpha$;
- (b) for every fixed $\epsilon\in(0,1/3)$, uniformly for integers $k$ with
  $n^{2/3+\epsilon}\le k\le n^{1-\epsilon}$,
  $\omega\bigl(\binom nk\bigr)=\bigl(1+O_\epsilon(1/\log n)\bigr)
  k\sum_{k<p<n}\frac1p$ as $n\to\infty$: the asymptotic of
  [[problems/factorials_binomials/E0685/_index|Problem 685]] in that range
  of $k$.

## Significance

Problem 1184 asks whether $f(n,k)=(1-\rho(\alpha)+o(1))k$ whenever
$n=k^{\alpha+o(1)}$ with $\alpha>1$. Its page writes $f(n,k)$, for
$1<\alpha<2$, exactly as a sum over the cofactors $a<(n+k)/k$ of the numbers
of primes $q>k$ in $(n/a,(n+k)/a]$, and notes that the decomposition needs
summable uniform errors. Problem 685 asks whether
$\omega(\binom nk)=(1+o(1))k\sum_{k<p<n}1/p$ for $n^\epsilon<k\le
n^{1-\epsilon}$; for $k>\sqrt n$ the prime factors above $k$ are counted by
the members of $(n-k,n]$ with a prime factor above $k$, the reduction of
the erdosproblems.com thread posts of Terence Tao (10 September 2025) and of
the account shoonya (2 April 2026).

The route is Hildebrand's. His short-interval theorem for smooth numbers
(J. Number Theory 22 (1986), 289--307), which was not read here, first counts
the integers with a single very large prime factor, through the prime number
theorem in short intervals in Huxley's form, as Younis's introduction describes
it.
[[../library/integer_sequences/friedlander_lagarias_1987_short_intervals_smooth_integers/_index|Friedlander
and Lagarias]] (1987, §1) restate its conclusion as the expected asymptotic for
the $x^\gamma$-smooth integers in $(x-x^\beta,x]$ when
$\beta>1-\frac5{12}\gamma$, and Hildebrand and Tenenbaum's survey, cited below,
states it for $(x,x+z]$ and $xy^{-5/12}\le z\le x$ with relative error
$O(\log(u+1)/\log y)$ (Theorem 5.1, p. 447). When the interval's length is the
smoothness bound, $\beta=\gamma$, the condition is $\gamma>12/17$, which covers
the count of this claim for $k\ge x^{12/17+\delta}$, Problem 1184 for
$\alpha<17/12$ and, through the reduction above, Problem 685 for
$k\ge n^{12/17+\delta}$. Here the counted integers have exactly one prime factor
above $k$, so the count is Hildebrand's first step alone, and this claim runs it
with von Koch's bound, the form of the prime number theorem in short intervals
that the Riemann hypothesis yields, in place of Huxley's, as Younis's preprint
does in its §7.2 with the explicit formula (see below).

Others assert or claim more, without refereed proofs. Hildebrand and
Tenenbaum's survey (J. Théor. Nombres Bordeaux 5 (1993), §5, p. 448), which
the library does not hold and which was read at its open-access copy, says
that work of Granville of 1993 "indicates" that the exponent $5/12$ "can be
increased, possibly to $1-\epsilon$". Granville's survey
[[../library/integer_sequences/granville_2008_smooth_numbers_computational_number_theory/_index|*Smooth
numbers: computational number theory and beyond*]] (2008, §4.1) says,
naming the method in a parenthesis and giving no proof, that Hildebrand's
range "can be improved to the range $x\geq z\geq x/y^{1-o(1)}$", which with
$z=y=k$ would reach $k\ge x^{1/2+o(1)}$ without hypothesis. Younis's
preprint of 9 September 2024
([[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/_index|its
card]]) claims the asymptotic for $x^\theta\le h\le x$: in its Theorem 1.1
without hypothesis for $\theta>17/30$, and in its Theorem 1.3 under the
Riemann hypothesis for $\theta>1/2$. With $h=y=k$ and the classical
asymptotic for $\Psi(x,y)$, Theorem 1.1 would give the count of this claim
for $x^{17/30+\delta}\le k\le x^{1-\delta}$ and Theorem 1.3 for
$x^{1/2+\delta}\le k\le x^{1-\delta}$, and so Problem 1184 for
$\alpha<30/17$ and $\alpha<2$ (an observation made here; the preprint names
neither problem). For Problem 685, the account shoonya's forum post of
2 April 2026 states the consequence for
$n^{17/30+\delta}\le k\le n^{1-\delta}$
([[problems/factorials_binomials/E0685/claims/2026_04_02_shoonya|claim page]]),
and Jake Weatherhead's preprint, in a file dated 14 July 2026, states it under
the Riemann hypothesis for $\sqrt n<k<n^{17/30}$
([[problems/factorials_binomials/E0685/claims/2026_11_25_weatherhead|claim page]]).
Both make the same application of Younis's theorems, shoonya's post of
Theorem 1.1 and Weatherhead's preprint of Theorem 1.3, to the count of integers
in an interval of length $k$ with a prime factor above $k$. The search below
found no earlier statement of the consequence for Problem 1184 itself.

Measured against the refereed results, this claim extends the range: $12/17$
becomes $2/3$ for the count, $17/12$ becomes $3/2$ for Problem 1184, and
$12/17$ becomes $2/3$ for Problem 685. Measured against the claims above, it
adds no range: Younis's Theorem 1.1 would give more without any hypothesis,
and shoonya's and Weatherhead's statements cover more of Problem 685. What
it adds to them is a proof with explicit constants whose one literature
input is refereed:
[[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1|Schoenfeld's Corollary 1]]
(p. 339), which proves $|\pi(x)-\operatorname{li}(x)|<\sqrt x\log x/(8\pi)$
for $x\ge2657$ under the Riemann hypothesis, a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]). A fresh-context review examined
the proof, as Current standing records. The exponents $3/2$ and $2/3$ are
where the error bounds of von Koch's estimate, summed over the cofactors,
reach the main term: the bound for the cofactor $a$ is of order
$\sqrt{x/a}\log x$, and these bounds sum over $a\le x/k$ to order
$x\log x/\sqrt k$, which is $o(k/\log x)$ when $k\ge x^{2/3+\delta}$ and at
least of order $k\log x$ when $k\le x^{2/3}$.

A search of 2026-11-25 for earlier statements covered the corpus's own library
and the problems' sources (Erdős's 1976 paper, the source of Problem 1184; his
1979 paper, the source of Problem 685; and the library's sources on smooth
numbers in short intervals, among them Friedlander and Lagarias, Granville's
survey, Harman 1999 and Matomäki and Radziwiłł 2016), the cached
erdosproblems.com pages and threads of both problems, arXiv, the
formal-conjectures files, the community database and public repositories of
AI-assisted work; it did not cover MathSciNet, zbMATH, books or the survey
literature outside the library beyond Hildebrand and Tenenbaum's survey. It
found the statements named above and, in the problems' sources, Erdős's
conjectures only. Younis's preprint carries out Hildebrand's counting step under
the Riemann hypothesis in the subsection "Counting primes" (§7.2) of its proof
of Theorem 1.3: for $y\ge x^{1/100}$ and $x/y^{1/2-\delta}\le h\le x$ it counts
the primes in $(x/r,(x+h)/r]$ for each cofactor $r\le x/y$ through the explicit
formula and states $\Psi(x+h,y)-\Psi(x,y)=h\bigl(g(x,y)+O(\log x/(\delta
y^{\delta/2})) +O((h+y)/(x\log x))\bigr)$, where
$g(x,y)=1-\sum_{m\le x/y}1/(m\log(x/m))$ when $y>\sqrt x$. With $h=y=k$ the main
term is this claim's sum over the cofactors, and the condition on $h$ reads
$k\ge x^{2/(3-2\delta)}$, the same threshold $2/3$; the preprint is unrefereed,
and that argument was not checked here. The search found no other statement of
the count or of either consequence. The deduction under the Riemann hypothesis
is Younis's, after Hildebrand's; this proof of it, with Schoenfeld's explicit
bound in place of the explicit formula and with explicit constants, is Plasma
AI's, and the reduction for Problem 685 is Tao's
and shoonya's. This page makes no claim of priority.

## Proof outline

The [proof](_proof.md) by Plasma AI first shows that, for
$k\ge x^{2/3+\delta}$ and $x$ large, $k^2\ge x+k$, so each $m$ counted has
exactly one prime factor $q$ above $k$, and the count is the number of pairs
$(a,q)$ with $x<aq\le x+k$ and $q>k$ prime. The one cofactor $a>x/k$ that
can occur contributes at most $k^2/x$. For $a\le x/k$, Schoenfeld's
Corollary 1 at both ends of $(x/a,(x+k)/a]$ counts its primes as
$\frac ka/\log(x/a)$ up to a factor $1+O(k/x)$ and an error below
$\frac1{4\pi}\sqrt{(x+k)/a}\log(x+k)$. The corollary's hypothesis, the
Riemann hypothesis, is the Lean theorem `riemannHypothesis`. The errors sum
to less than $k/(72\log x)$, and since $t\mapsto1/(t\log(x/t))$ decreases on
$[1,x/k]$, the main terms sum to $k\log(\log x/\log k)$ up to $k/\log x$.
The proof takes $C(\delta)=2$ and $x_0(\delta)=(8/\delta)^{8/\delta}$. Part
(a) takes $x=n$. Part (b) takes $x=n-k$: a prime above $k$ divides
$\binom nk$ exactly when it divides a member of the block
$n-k+1,\ldots,n$, it divides at most one of them, and each member has at
most one prime factor above $k$; the prime factors up to $k$ number at most
$\pi(k)$, and Mertens' theorem turns $k\log(\log n/\log k)$ into
$k\sum_{k<p<n}1/p$.

## How to verify

Read the [proof](_proof.md): the input, its locator and the discharge of its
hypothesis (Section 1), the constants (Section 2), the representation by
cofactors (Section 3), the boundary cofactor (Section 4), the prime counts
for the cofactors up to $x/k$ (Section 5), the sum over the cofactors
(Section 6), the bound with its constant (Section 7), and parts (a) and (b)
(Sections 8 and 9). No computation is involved: every numerical inequality
is checked by hand on the page.

## Current standing

Tier 1: a whole-claim review of 2026-11-25 by a fresh-context reviewer charged
to refute it examined the card's statement and Statement section and the
[proof](_proof.md) as they stood at 2026-11-25T13:23:02Z, with the two premise
pages and the statements of Problems 1184 and 685, and reported
**refutation-failed**; a distinct fresh-context grader graded the report PASS
on 2026-11-25 ([record](evidence/verify/whole_statement/_index.md)). Reviewer
and grader are each a fresh-context instance of Claude Opus 5.5. The review
found no error in the statement or the proof. Its findings, none of which
changes the verdict: the proof's description, as reviewed, names the main term
loosely, since the sum over the cofactors gives $k\log(\log x/\log k)$ only up
to $O(k/\log x)$; the constant $C(\delta)=2$ holds in the restatements' reading
of Schoenfeld's bound, and $\frac94$ in Büthe's reading, which the proof also
covers, part (b) included; and in (b) the range of $\epsilon$ above $\frac16$
is vacuous. The current statement and proof are the reviewed text except in
the proof's description, whose last clause reads "the sum over the cofactors
gives k log(log x / log k) + O(k / log x)" where the reviewed text ends at
"k log(log x / log k)": this is the optional correction the grade gives, made
word for word, which leaves the grade and the acceptance in force. The claim
has no Lean proof.

The proof's one literature premise is Schoenfeld's Corollary 1 (Math. Comp. 30
(1976), p. 339), which its library page records as read at the print; the review
checked the statement in Axler's and Chahal et al.'s restatements and against
Büthe's Theorem 2, and the print reads as the two restatements do, with the
strict inequality, the constant $1/(8\pi)$ and the range $x\ge2657$, under the
words "If the Riemann hypothesis holds, then". The proof's Section 1 takes the
corollary from the two restatements and says that the paper and Schoenfeld's own
wording were not read and that the corollary's page in the paper is not known;
the premise page records the reading of the print, and no step of the proof
turns on those sentences. The premise page differs from the text the review
read: its description, Statement, Source, Read status, Proof pointer and
Dependencies record the reading of the print, where the reviewed text took the
corollary from the two restatements; it states the same inequality, as display
(6.18), with the same hypothesis and range, and adds (6.19), which the proof
does not use. The corollary's hypothesis, the Riemann hypothesis, is discharged
by the Lean theorem linked above, `riemannHypothesis`, which the library accepts
on public verification records under the named exception of `docs/anatomy.md`
"Tiers". Neither premise's proof was checked. The proof also uses classical
results: Euclid's lemma, Mertens' theorem, Chebyshev's bound and Dickman's
function on $[1,2]$. Nothing remains open inside the statement. The claim
settles neither problem, and the earlier outside work named under Significance
asserts or claims more, without refereed proofs; no accepted or refereed result
reaches $\alpha\ge3/2$ on Problem 1184, or $k<n^{2/3+\epsilon}$ or the second
question on Problem 685. The review's subject was the card's title, description,
`statement:` field and Statement section, with the proof; the card's
Significance, Proof outline, How to verify and Current standing lie outside it,
as the grade's account of what it does not cover states, and the Significance
and this section are where the card says whose results came first. The grade's
read set names two claim pages of Plasma AI on Problems 1184 and 685 that the
corpus does not hold; the grader read them as context, and they were not part of
the review's subject.

**Dependency roles.** None: the claim declares no dependency, and its proof
cites no other native claim.
