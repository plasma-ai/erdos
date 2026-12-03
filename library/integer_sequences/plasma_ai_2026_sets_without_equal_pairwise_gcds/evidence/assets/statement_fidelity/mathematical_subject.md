# Mathematical subject

Frozen 2026-12-03T06:53:12Z.

## wiki/problems/integer_sequences/E0535/_index.md

**Statement.** Let $r\geq 3$, and let $f_r(N)$ denote the size of the largest
subset of $\{1,\ldots,N\}$ such that no subset of size $r$ has the same pairwise
greatest common divisor between all elements. Estimate $f_r(N)$.

**Formulation.** The erdosproblems.com wording of 2026-09-18 (page last edited
29 April 2026). "The same pairwise greatest common divisor between all elements"
means $r$ elements $a_1,\ldots,a_r$ whose $\binom r2$ values $(a_i,a_j)$, $i<j$,
are all equal. A set admissible for $r$ is admissible for $r+1$ (an
$(r+1)$-subset with equal pairwise gcds contains such an $r$-subset), so
$f_3(N)\le f_4(N)\le\cdots$ and a lower bound for $r=3$ holds for every $r\ge3$.
Erdős's papers write the same function four ways: $A_k(n)$ (1962) and $f(k,x)$
(1970) are the largest admissible size, erdosproblems.com's $f_k(N)$; $f_t(n)$
(1964) and $f(r,n)$ (1969) are the least $l$ such that every $l$ integers up to
$n$ contain $t$ with pairwise the same greatest common divisor, one more than
the largest admissible size, so every bound below transfers with a change of at
most one. Abbott and Gardner write $f(n,k)$ for the largest size.

**The 1962 and 1964 origins.** Problem 14 of [Er62]
([[../library/integer_sequences/erdos_1962_szamelmeleti_megjegyzesek_iv/problem_14|result page]],
printed pp. 236--238) asks, in Hungarian, how many integers up to $n$ can be
given so that no $k$ of them have pairwise the same greatest common
divisor, writes $A_k(n)$ for the maximum, says that even for $k=3$ Erdős
knows no substantial result, and records Schinzel's communicated bound
$A_3(n)<cn\log\log\log n/\log n$, Moser's lower bound
$B_k(n)>\exp(c_k\log n/\log\log n)$ for the related function $B_k(n)$ (any
$k$ members have distinct gcds), the trivial $A_k(n)\ge B_k(n)$, hence
$\exp(c_3\log n/\log\log n)<A_3(n)<cn\log\log\log n/\log n$ (p. 237), and,
added after the paper was written, Erdős's bound
$A_k(n)<n/\exp((\log n)^{1/2-\varepsilon})$ for every $\varepsilon>0$ and
$k$ (display (2), with a sketch on pp. 237--238). The
[[../library/integer_sequences/erdos_1964_problem_elementary_number_theory_combinatorial_problem/theorem_p644|Theorem of [Er64]]]
(p. 644, display (4)): for every $t$ and $\varepsilon>0$ there is
$n_0(t,\varepsilon)$ such that for $n>n_0$

$$
2^{c_t\log n/\log\log n}<f_t(n)<n^{3/4+\varepsilon}.
$$

The upper bound splits the integers into those with at least
$u=[\log n/(4\log\log n)]$ distinct prime factors, which are few, and the
rest, whose squarefree parts are fed into the Erdős–Rado bound
$g(k,t)<k!(t-1)^{k+1}$ (display (2)) after $(1/2c_3)n^{1/4+\varepsilon}$
of them are found with the same non-squarefree part; the lower bound is the
set of $3^k$ products $\prod_{j\le k}b_i^{(j)}$, $k=[\log n/(3\log\log n)]$,
built from the first $3k$ primes in triples, no three of which have
pairwise the same gcd (p. 645). Since $f_t(n)\ge f_3(n)$ the lower bound
holds for every $t$. Erdős adds (p. 645--646) that the conjectured sunflower
bound $g(k,t)<c_1^k(t-1)^{k+1}$ (display (3)) "would easily imply"
$f_t(n)<(c_t')^{\log n/\log\log n}$ (display (7)), that the limit (8) of
$\log f_t(n)\cdot\log\log n/\log n$ "[v]ery likely" exists, and that $f_t(n)$
will probably not be a simple function of $n$ and $t$ "even for $t=3$".
Display (11) of [Er69] (printed p. 81) restates the
1964 bounds as $e^{c_r\log n/\log\log n}<f(r,n)<n^{3/4+\varepsilon}$ and the
sunflower conjecture that would make the lower bound sharp (the sentence
after the display refers to it as "(10)", a misprint), and display (1) of
[Er70] (printed p. 124) restates them as
$\exp(c_k\log x/\log\log x)<f(k,x)<x^{3/4+\varepsilon}$ with the remark that
"the lower bound seems to give the right order of magnitude".

**The exponent $1/2$ and the fixed-$k$ record.** Section 4 of [Er73]
(printed p. 123) says: "I proved
$f_r(x)<x^{3/4+\varepsilon}$ (Erdős [1964a]). This was improved to
$x^{1/2+\varepsilon}$ by Abbott and Hanson [1970]." This sentence and the
erdosproblems.com commentary are the only attestations here of the Abbott–Hanson
bound, the paper not being held. The same section records
$f_3(x)>\exp(c_1\log x/\log\log x)$ and the conjecture (4.1)
$f_3(x)<\exp(c_2\log x/\log\log x)$, and it corrects the 1964 remark: after
stating the Erdős–Rado conjecture (4.2) $g_r(n)<c_r^n$ for $n$-element sets,
Erdős writes that "Abbott pointed out to me that (4.2) does not seem to
suffice" for (4.1), and that the slightly stronger conjecture (4.3)
$g_r'(n)<c_r^n$, for integers with exactly $n$ prime factors counted with
multiplicity and $r$ of them with the same pairwise gcd $d$ and
$(u_{i_j}/d,d)=1$, "is easily seen to imply (4.1)". The formal-conjectures
file encodes this corrected form. The paper of Abbott and Gardner gives on p.
173 the fixed-$k$ record of 1966: display (1), Erdős's
$c^{\log n/\log\log n}<f(n,3)\le f(n,k)\le n^{3/4+\varepsilon}$ with an absolute
$c>1$, and display (2), Abbott's lower bound
$f(n,k)\ge\{(k-1)^2+[(k-1)/2]\}^{\log n/((2+\varepsilon)\log\log n)}$ from
[Ab66]; its own theorems concern $k$ growing with $n$:
[[../library/integer_sequences/abbott_1967_extremal_problem_number_theory/theorem_1|Theorem 1]],
$n^{\alpha/(1+\alpha)-\varepsilon}<f(n,[\log^\alpha n])<n^{(2\alpha+3)/(2\alpha+4)+\varepsilon}$,
and
[[../library/integer_sequences/abbott_1967_extremal_problem_number_theory/theorem_2|Theorem 2]],
$f(n,[n^{1/t}])>n(1-\varepsilon)/(\log n)^t$. These are outside the
erdosproblems.com question, which fixes $r$, and are recorded as the neighboring
regime.

## wiki/problems/integer_sequences/E0535/claims/2026_12_01_plasma_ai.md

**Claim.** Fix $r\ge3$. Let $f_r(N)$ be the largest size of a subset of
$\{1,\ldots,N\}$ with no $r$ elements whose pairwise greatest common divisors
are all equal. Let $S_r(m)$ be the largest size of a family of $m$-element
sets with no $r$ members whose pairwise intersections are all equal, and let
$b_r=\sup_{m\ge1}S_r(m)^{1/m}$. Let $H_r(k)$ be the largest size of a set of
positive integers, each with exactly $k$ prime factors counted with
multiplicity, with no $r$ members that have a common pairwise greatest common
divisor $d$ and quotients by $d$ all coprime to $d$. Then $b_r$ is finite, and:

1. there is $c>0$ such that $f_r(N)\le N^{c/\log\log N}$ for all large $N$;
2. $\log f_r(N)\cdot\log\log N/\log N\to\log b_r$ as $N\to\infty$, that is,
   $f_r(N)=N^{(\log b_r+o(1))/\log\log N}$;
3. there is $c_r>0$ such that $H_r(k)\le c_r^k$ for every $k$;
4. $H_r(k)^{1/k}\to1+b_r$ as $k\to\infty$;
5. $H_r(k)\le(1+b_r)^k$ for every $k\ge0$.

**Covers.** [[problems/integer_sequences/E0535/_index|Problem 535]] asks for
an estimate of $f_r(N)$. Item 1 is the upper bound Erdős conjectured, of the
order of his lower bound. Item 2 gives the logarithm of $f_r(N)$
asymptotically and answers the question of his 1964 paper, display (8),
whether the normalized limit exists: it does, and it is $\log b_r$. Items 3
to 5 concern the stronger variant of his 1973 survey, display (4.3), and
identify its exponential growth rate as $1+b_r$. The answers are stated
through the sunflower constant $b_r$, whose numerical value the claim does not
address. The question asks for an estimate; item 1 is the estimate Erdős
conjectured and item 2 sharpens it, so this page records the claim as full.
The problem is solved in the sense that the conjectured order holds, and not
in the sense that $b_r$ is known.
