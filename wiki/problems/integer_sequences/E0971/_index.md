---
name: problems/integer_sequences/E0971
title: Problem 971
desc: |
  Shisheng Li proves that for every sufficiently large $d$ a
  positive proportion of reduced residues $a$ have least congruent
  prime $p(a,d)>(1+c)\phi(d)\log d$ for a fixed $c>0$.
tags:
- Number theory
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:46:47Z
---

# Problem 971

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0971/claims/_index|claims/]]: The 3 claim pages of Problem 971, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $p(a,d)$ be the least prime congruent to $a\pmod{d}$. Does
there exist a constant $c>0$ such that, for all large $d$,

$$
p(a,d) > (1+c)\phi(d)\log d
$$

for $\gg \phi(d)$ many values of $a$?

**Formulation.** Count each reduced residue class once, as in
[Er49c, p. 57] and the formal-conjectures statement. Thus $0\le a<d$
and $\gcd(a,d)=1$. The logarithm is natural.

**Status.** Yes.
[[problems/integer_sequences/E0971/claims/2026_09_28_li|Shisheng Li]]
proves that some fixed $c,C>0$ work for every sufficiently large $d$,
with at least $C\phi(d)$ distinct reduced classes satisfying the
inequality. Li credits
[[problems/integer_sequences/E0971/claims/2026_07_25_han|KyungMin Han]]
with the earlier claim. Han's argument remains unverified.

**Source.** [erdosproblems.com/971](https://www.erdosproblems.com/971), accessed
2026-12-05: the problem page (source key [Er65b]; commentary citing [Er49c] for
the result along an infinite sequence of $d$ and for the opposite bound; a
formalized statement; OEIS A226521, the table of the least primes $p(a,d)$),
its discussion thread of three comments (24 August 2025 and 31 January 2026)
and its proof-claims tab with one claim. Cite as: T. F. Bloom, Erdős Problem
#971, https://www.erdosproblems.com/971, accessed 2026-12-05.

**References.**

- [Er65b] Erdős, P., Some recent advances and current problems in number
  theory. Lectures on Modern Mathematics, Vol. III, Wiley, New York (1965),
  196--244; display (33) and the sentence after it, printed p. 209. Library
  home:
  [[../library/number_theory/erdos_1965_recent_advances_current_problems_number_theory/_index|erdos_1965_recent_advances_current_problems_number_theory]].
- [Er49c] Erdős, P., On some applications of Brun's method. Acta Univ. Szeged.
  Sect. Sci. Math. 13 (1949), 57--63; the introduction and Theorems 1 and 2,
  p. 57; the choice of a modulus in $[n,2n]$, p. 60; the constants, p. 61.
  Library home:
  [[../library/primes/erdos_1949_applications_brun_s_method/_index|erdos_1949_applications_brun_s_method]];
  result pages
  [[../library/primes/erdos_1949_applications_brun_s_method/theorem_1|Theorem 1]]
  and
  [[../library/primes/erdos_1949_applications_brun_s_method/theorem_2|Theorem 2]].
- [Le25] Leung, S.-K., Moments of primes in progressions to a large modulus.
  Forum Math., published online 9 July 2025, DOI 10.1515/forum-2024-0292;
  arXiv:2402.07941v2, Conjecture 1.1, p. 2, Corollary 1.3 and Remark 1.1,
  p. 4, Section 7, pp. 22--23. Library home:
  [[../library/primes/leung_2024_moments_primes_progressions_large_modulus/_index|leung_2024_moments_primes_progressions_large_modulus]];
  result page
  [[../library/primes/leung_2024_moments_primes_progressions_large_modulus/corollary_1_3|Corollary 1.3]].
- [LPS17] Li, J., Pratt, K. and Shakan, G., A lower bound for the least prime
  in an arithmetic progression. Q. J. Math. 68 (2017), no. 3, 729--758, DOI
  10.1093/qmath/hax001; Theorem 1.1, p. 2 of arXiv:1607.02543v2. Library
  home:
  [[../library/integer_sequences/li_2016_lower_bound_least_prime_arithmetic_progression/_index|li_2016_lower_bound_least_prime_arithmetic_progression]];
  result page
  [[../library/integer_sequences/li_2016_lower_bound_least_prime_arithmetic_progression/theorem_1_1|Theorem 1.1]].
- [Ha26] Han, K., A Complete Candidate Proof of Erdős Problem 971, manuscript
  of 26 July 2026, file `erdos971_candidate_proof.pdf` in the repository
  [ChamchiMaY0/erdos971-candidate-proof](https://github.com/ChamchiMaY0/erdos971-candidate-proof);
  Theorems 1.1 and 1.2, p. 2; Theorem 6.1, p. 9. Recorded on
  [[problems/integer_sequences/E0971/claims/2026_07_25_han|its claim page]].
- [Li26] Li, S., Lean 4 development
  [daizisheng/erdos-971-lean](https://github.com/daizisheng/erdos-971-lean/tree/5221258c2b44143832605ee77378224b9bbe8685),
  28 September 2026. See the
  [[../library/integer_sequences/li_2026_erdos_971_lean/_index|library card]]
  and the result page for
  [[../library/integer_sequences/li_2026_erdos_971_lean/erdos_971|Erdos971.erdos_971]].
- [FG96] Friedlander, J. B. and Goldston, D. A., Variance of distribution of
  primes in residue classes. Q. J. Math. 47 (1996), 313--336, DOI
  10.1093/qmath/47.3.313; the unconditional lower bound for the variance, as
  [Fi15] records it; not read here.
- [Fi15] Fiorilli, D., The distribution of the variance of primes in
  arithmetic progressions. Int. Math. Res. Not. IMRN, published online 13 May
  2014, DOI 10.1093/imrn/rnu074; arXiv:1301.5663v2, p. 2.

**Formalization.** The statement is
[formal-conjectures `ErdosProblems/971.lean`](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/971.lean),
read on 2026-12-05 as last changed on 14 October 2026: `erdos_971` asks for
reals $c,C>0$ such that for all large $d$ at least $C\phi(d)$ residues $a<d$
coprime to $d$ have least congruent prime above $(1+c)\phi(d)\log d$; it is
tagged `research open`, with a `sorry` proof. The variants `infinite_sequence`
(Erdős's Theorem 1) and `many_small` (his Theorem 2) are tagged
`research solved`, also with `sorry` proofs. In a separate Lean 4 project
Li [Li26] proves the affirmative answer as
[[../library/integer_sequences/li_2026_erdos_971_lean/erdos_971|Erdos971.erdos_971]].
Han's Lean file proves the finite reduction in his argument and takes
the analytic estimates as hypotheses.

## Current assessment

**The question.** For a reduced residue $a\bmod d$, $p(a,d)$ is the least prime
congruent to $a$. The problem asks for constants $c,C>0$ such that, for every
large $d$, at least $C\phi(d)$ reduced residues have
$p(a,d)>(1+c)\phi(d)\log d$. The scale $\phi(d)\log d$ is where the primes
become as many as the classes. Below it the analogue is easy, as Erdős records
from Turán [Er49c, p. 57]: there are fewer than $(1-\epsilon/2)\phi(d)$ primes
up to $(1-\epsilon)\phi(d)\log d$, and each lies in one class, so a positive
proportion of classes have no prime that small. At the scale itself,
the mean number of primes per class tends to one. If a positive
fraction of these primes fall in classes that already contain a
smaller prime, a positive fraction of classes must be empty.

The question is from Erdős's 1965 survey [Er65b, printed p. 209].
After stating his result along an infinite sequence of $d$ as display
(33), he wrote, "There seems no doubt that this holds for all sufficiently
large $d$, but I could not prove it." In 1949 he expected more [Er49c, p. 57]:
"It seems very likely that for any constant $C$, $P(k,l)<C\varphi(k)\log k$
does not hold for almost all progressions."

**All large moduli.** Li's
[[../library/integer_sequences/li_2026_erdos_971_lean/erdos_971|proof]]
[Li26] takes $x=\phi(d)\log d$ and $z=x^{1/u}$ for a large fixed
integer $u$. In each reduced class let $N$ count the primes in
$(z,x]$ and $W$ the positive integers up to $x$ with no prime
factor below $z$. Li averages over the classes at each sufficiently
large modulus. A positive lower bound on the mean of $(N-1)W$ and
an upper bound on the mean of $W^3$ force $N=0$ in a positive
fraction of the classes. The primes up to $z$ and those in
$(x,(1+c)x]$ together reach at most $(c+o(1))\phi(d)$ classes.
For small enough $c>0$ a positive fraction therefore have no
prime up to $(1+c)x$.

**Earlier results.** Erdős's Theorem 1 [Er49c, p. 57] gives a constant $c_1>0$
and infinitely many $d$ for which $p(a,d)>(1+c_1)\phi(d)\log d$ for more than
$c_2\phi(d)$ reduced residues $a$; the proof takes $c_1=c_2=\delta^{20}$ for a
small fixed $\delta>0$ (p. 61) and finds such a modulus in every interval
$[n,2n]$ for large $n$ (p. 60), without identifying one. It counts pairs of
primes up to about $\phi(m)\log m$ in a common class modulo $m$, from below
only on average over $n\le m\le2n$, by Page's theorem on primes in
progressions, and bounds the fourth factorial moment of the counts from above
by Brun's sieve for prime quadruples; then many classes hold two primes, so
many hold none. The averaging over $m$ is why only some moduli are reached.
His Theorem 2 [Er49c, p. 57] is the opposite bound: for every $\epsilon>0$,
$p(a,d)<\epsilon\phi(d)\log d$ for $\gg_\epsilon\phi(d)$ residues. Both are
recorded on
[[problems/integer_sequences/E0971/claims/1949_01_01_erdos|Erdős's claim page]]
and on the library pages of
[[../library/primes/erdos_1949_applications_brun_s_method/theorem_1|Theorem 1]]
and
[[../library/primes/erdos_1949_applications_brun_s_method/theorem_2|Theorem 2]].

Leung's
[[../library/primes/leung_2024_moments_primes_progressions_large_modulus/corollary_1_3|Corollary 1.3]]
[Le25, p. 4] assumes his Conjecture 1.1 (p. 2), a form of the Hardy–Littlewood
prime $k$-tuple conjecture for shifts that are multiples of $q$, uniform in
the shifts and in $q$ with $\phi(q)\le N/\log N$, with a power saving in the
error. On it, for each fixed $t>0$, the proportion of reduced classes with
$p(q,a)\le t\phi(q)\log q$ tends to $1-e^{-t}$: the least primes, scaled by
$\phi(q)\log q$, are exponentially distributed. With $t=1+c$ this answers the
problem yes for every $c>0$, with limiting proportion $e^{-(1+c)}$, on that
hypothesis. The paper, posted to arXiv in February 2024 and published in Forum
Mathematicum in 2025, does not name the problem. For smooth moduli of moderate
size it observes and explains departures from the exponential law that vanish
in the limit (Section 7). In the erdosproblems.com thread, a comment of
31 January 2026 (the account Przemek Chojecki) derives the same conditional
answer by the same factorial-moment computation, and a later comment that day
(the account TerenceTao) reports that a literature search made with Claude
found nothing on the positive-proportion question.

Results on the single largest least prime $\max_ap(a,d)$ are adjacent: Li,
Pratt and Shakan
[[../library/integer_sequences/li_2016_lower_bound_least_prime_arithmetic_progression/theorem_1_1|prove]]
$\max_ap(a,d)\gg\phi(d)\log d\log_2d\log_4d/\log_3d$ for a set of $d$ of
density one [LPS17, Theorem 1.1], which says nothing about how many classes
have a large least prime.

**Han's argument.**
[[problems/integer_sequences/E0971/claims/2026_07_25_han|KyungMin Han]]
submitted a proof made with GPT 5.6 Pro to erdosproblems.com on 25 July
2026. The revised manuscript [Ha26] of 26 July states as Theorem 6.1
(p. 9) the answer yes, with
$c=\delta/4$ and $C=\delta/2$ for an absolute $\delta>0$. It runs Erdős's
scheme at a single modulus. At the cutoff
$X=q\lfloor\phi(q)\log q/q\rfloor\sim\phi(q)\log q$ it bounds the second
factorial moment $\sum_a\binom{N_a}{2}$ of the prime counts $N_a$ below by a
constant times $\phi(q)$. For this it uses the unconditional lower bound of
Friedlander and Goldston [FG96] for the variance of primes in progressions,
$V(x;q)\ge(\frac12-o(1))x\log q$ for each $q$ with $x/(\log x)^A\le q\le x$,
in the form Fiorilli records [Fi15, p. 2]. It bounds the third factorial
moment above by a constant times $\phi(q)$, from an upper-bound sieve for the
forms $p$, $p+rq$, $p+sq$ and an average of their singular series in which
the factor $(q/\phi(q))^2$ from the primes dividing $q$ is absorbed by the
count of shift pairs. A positive proportion of classes then hold two primes up
to $X$, so a positive proportion hold none, and the prime number theorem
limits how many of these are filled before $(1+c)\phi(q)\log q$. The author
calls the work a candidate proof and asks specialists to review it.
Li proves the mixed moment bound directly, without invoking the
variance estimate used by Han.

**Beyond the question.** Li's proof gives some $c>0$. Leung's
conditional exponential law would give a limiting proportion
$e^{-t}$ of reduced classes with $p(a,d)>t\phi(d)\log d$ for
every fixed $t>0$. Erdős's remark of 1949 suggests a positive
proportion for each such $t$. A comment of 24 August 2025 in the
erdosproblems.com thread (the account zach hunter) also predicts
this from a geometric model of the least primes.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/li_2016_lower_bound_least_prime_arithmetic_progression/_index|li_2016_lower_bound_least_prime_arithmetic_progression]]
- [[../library/integer_sequences/li_2016_lower_bound_least_prime_arithmetic_progression/theorem_1_1|li_2016_lower_bound_least_prime_arithmetic_progression / theorem_1_1]]
- [[../library/integer_sequences/li_2026_erdos_971_lean/_index|li_2026_erdos_971_lean]]
- [[../library/integer_sequences/li_2026_erdos_971_lean/erdos_971|li_2026_erdos_971_lean / erdos_971]]
- [[../library/integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/erdos_971/_index|li_2026_erdos_971_lean / evidence/verify/statement_fidelity/erdos_971/_index]]
- [[../library/primes/erdos_1949_applications_brun_s_method/_index|erdos_1949_applications_brun_s_method]]
- [[../library/primes/erdos_1949_applications_brun_s_method/theorem_1|erdos_1949_applications_brun_s_method / theorem_1]]
- [[../library/primes/erdos_1949_applications_brun_s_method/theorem_2|erdos_1949_applications_brun_s_method / theorem_2]]
- [[../library/primes/leung_2024_moments_primes_progressions_large_modulus/_index|leung_2024_moments_primes_progressions_large_modulus]]
- [[../library/primes/leung_2024_moments_primes_progressions_large_modulus/corollary_1_3|leung_2024_moments_primes_progressions_large_modulus / corollary_1_3]]

<!-- END problem library links -->
