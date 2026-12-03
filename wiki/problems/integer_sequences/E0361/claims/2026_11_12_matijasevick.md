---
name: problems/integer_sequences/E0361/claims/2026_11_12_matijasevick
title: Limsup and least-non-divisor limits of the extremal size
desc: |
  Mateo Matijasevick's arXiv preprint of 12 November 2026, with a Lean
  development of part of it, claims that $f_c(n)/n$ has limsup $c/2$ for
  $0<c\le1$, and claims its limits along the $n$ whose least non-divisor is a
  suitable prime power. It is unrefereed and pending.
authors:
- Mateo Matijasevick
status: claimed
claim: proved
scope: partial
published: 2026-11-12
submitted: null
links:
- url: https://arxiv.org/abs/2611.17205v1
  kind: preprint
  date: 2026-11-12
- url: https://github.com/matejasevick/erdos361/tree/27f45e7f84894993c1471e952608319aebc53eee
  kind: formalization
  date: 2026-11-12
created: 2026-11-25T07:44:42Z
updated: 2026-11-25T11:43:50Z
---

***

**Claim.** For $c>0$ let $f_c(n)$ be the largest size of a set
$A\subseteq\{1,\ldots,\lfloor cn\rfloor\}$ such that $n$ is not a sum of
distinct elements of $A$, the size that
[[problems/integer_sequences/E0361/_index|Problem 361]] asks for, and let
$\operatorname{snd}(m)$ be the least positive integer not dividing $m$, which is
always a prime power. Mateo Matijasevick, *Forbidden subset sums in a linear
range: an inverse theorem and the Erdős–Graham irregularity problem*,
arXiv:2611.17205 (v1, 12 November 2026, 16 pages), quotes the problem's
Statement and states its results in §1.2. Theorem 1.1 (§4):
$f_c(n)=\lfloor cn\rfloor-\lceil n/2\rceil$ for every $c\ge1$ and $n\ge1$.
Theorem 1.2 (§3), an inverse theorem: for $s\ge1$,
$q=\operatorname{snd}(s)$ and $\varepsilon>0$ there is $T_0$ such that, for
$T\ge T_0$ and $2^{q-2}E\le sT$, if $A\subseteq\{1,\ldots,E\}$ has
$|A|\ge E/q+\varepsilon T$, then $sT$ is a sum of at most
$2^{q-2}(\lceil2s/\varepsilon\rceil+1)$ distinct elements of $A$. Theorem 1.4
(§5): for $0<c\le1$, $f_c(n)\le(c/2+o(1))n$, and $f_c(n)\ge cn/2-1$ for
odd $n$, so $\limsup_{n\to\infty}f_c(n)/n=c/2$; and for $0<c<1$ and every prime
power $q$ with $2^{q-2}\min\{c,1-c\}\le1$, $f_c(n)/n$ tends along the $n$ with
$\operatorname{snd}(n)=q$ to

$$
\max\Bigl\{\frac cq,\;c-\frac12+\frac{1-c}q\Bigr\},
$$

attained by the multiples of $q$ when $c\le1/2$ and by mixed sets
(Proposition 5.3(b)) when $c>1/2$ and $q\ge3$. Corollary 1.5: these values are
pairwise distinct limit points of $f_c(n)/n$, so it converges exactly when
$c\ge1$, and for $0<c<1$ it has at least as many limit points as there are
prime powers up to $2+\log_2(1/\min\{c,1-c\})$. Corollary 1.6: at $c=1/2$ the
limit points are exactly $1/4$, along odd $n$, and $1/6$, along even $n$.
Section 6 argues the non-convergence a second time with a bounded zero-sum
theorem. The paper leaves open the classes $\operatorname{snd}(n)=q$ outside
that range and the liminf and the limit points for $c\ne1/2$ (Problems 9.1 and
9.3), and conjectures $f_c(n)=\lfloor\lfloor cn\rfloor/2\rfloor$ for large odd
$n$ (Conjecture 9.4).

**Covers.** The first question in part: $f_c(n)$ exactly for $c\ge1$, and for
$0<c<1$ the limsup of $f_c(n)/n$ and its limits along the classes
$\operatorname{snd}(n)=q$ with $2^{q-2}\min\{c,1-c\}\le1$, which include the odd
$n$ and the $n\equiv2,4\pmod6$ for every $c$; at $c=1/2$, all the limit points.
The second question, answered yes for every $0<c<1$ with irregularity read as
non-convergence. It does not determine $f_c(n)$ for every $n$ when $0<c<1$, nor
the limits along the other classes.

**Relation to other claims.** The paper cites
[[problems/integer_sequences/E0361/claims/1986_09_08_alon|Alon's Corollary
2.6]] as the only earlier asymptotic result in this range, whose upper bound
its Theorem 1.2 contains for $s=2$ and $E=T$, and credits the erdosproblems.com
discussion with the constructions and the formula for $c\ge1$. It does not cite
the pending claims posted in that discussion. The formula for $c\ge1$ and the
non-convergence are the theorem of
[[problems/integer_sequences/E0361/claims/2026_07_23_principia_math|Principia
Math's first claim]], which also argues the non-convergence with Alon's bounded
zero-sum theorem, and of
[[problems/integer_sequences/E0361/claims/2026_07_25_beyer_de_ryke|Beyer de
Ryke's note]], whose limits at $c=1/2$ and $c=3/4$ are cases of Theorem 1.4 and
Corollary 1.6. Theorem 1.2 extends the representation theorem of
[[problems/integer_sequences/E0361/claims/2026_08_08_principia_math|Principia
Math's second claim]], stated there for $E\le T$; with $s=1$ that theorem
already gives the upper bound of Theorem 1.4(i). New beside these claims are
the range $T<E\le sT/2^{q-2}$ of Theorem 1.2, the limits of Theorem 1.4 for
$c>1/2$ and $q\ge3$ beyond Beyer de Ryke's case $c=3/4$, and those for $q\ge4$
when $1/\operatorname{lcm}(1,\ldots,q-1)<c\le2^{2-q}$.

**The formalization.** The repository matejasevick/erdos361 at the commit of 12
November 2026 linked above is a Lean 4 project pinned to
`leanprover/lean4:v4.31.0` and Mathlib `v4.31.0`. `Challenge.lean`, which
imports only Mathlib, states eleven theorems in the namespace
`Erdos361.Statement` over the definitions `Avoids`, `Avoiders`, `F` and `Fc`,
and `Solution.lean` closes each with a term from the development: Theorem 1.1
(`erdos361_cge1`, `erdos361_cge1_limit`), Theorem 1.4(i) (`erdos361_upper_half`,
`erdos361_odd_limit`), Theorem 1.4(ii) for $q=3$ (`erdos361_mod6_limit_low`,
`erdos361_mod6_limit_high`), Corollary 1.5 for $q\in\{2,3\}$
(`erdos361_two_limit_points`), the non-convergence by the route of Section 6
(`erdos361_irregular`), and Theorem 1.2 for $q\in\{2,3\}$ in the form that every
$t\in[2^{q-2}E,KE]$, with $t$ even when $q=3$, is a subset sum (`inverse_s1`,
`inverse_s2`, and `inverse_s2_restricted` for $t\in(2E,3E)$ with $3\nmid t$).
Not formalized are Theorems 1.2 and 1.4(ii) for $q\ge4$, the bound on the number
of summands, the deduction of the stated form of Theorem 1.2, Corollary 1.6,
Proposition 3.1 and the computations. A search of the tree at that commit finds
`sorry` only in the eleven statements of `Challenge.lean`, and no `axiom`
declaration or `native_decide`. `VERIFICATION.md` records the author's build of
11–12 November 2026 on one Windows machine: every step exited with code 0, and
`#print axioms` reports `propext`, `Classical.choice` and `Quot.sound` for the
eleven statements. Lean v4.31.0 is within the range whose kernel could accept a
forged proof under the bug disclosed on 2 August 2026, so the author's build and
axiom report do not exclude one. The Comparator check was not run.

Seven of the eight modules under `Erdos361/` come from Principia Math's
`erdos361` development at its commit of 9 September 2026, linked from
[[problems/integer_sequences/E0361/claims/2026_07_23_principia_math|its first
claim page]]. `Erdos361/Core.lean`, `Erdos361/Statement.lean`,
`Erdos361/GoodCore.lean` and `lake-manifest.json` are byte-identical to its
`Core.lean`, `Statement.lean`, `BasileGreedy.lean` and `lake-manifest.json`.
`Freiman.lean`, `Covering.lean`, `InverseGlue.lean` and `InverseMain.lean` are
its `BasileFreiman`, `BasileCovering`, `BasileGlue` and `BasileMain` modules
with identifiers and comments renamed. The `acknowledgements` paragraph of
`formalization.yaml` is word for word Principia Math's. The new module,
`Erdos361/Asymptotics.lean`, carries Theorem 1.2 for $q\in\{2,3\}$, the
constructions and the limits. Neither the paper nor the repository names
Principia Math or Beyer de Ryke.

**AI use.** The acknowledgments say that the paper is based on ideas produced
with a research pipeline combining GPT-5 (OpenAI) and Claude (Anthropic), and
that the literature search, the computations and the Lean formalization were
prepared with Claude's assistance; the author takes full responsibility. The AI
systems are credited with assistance, so they are not listed as authors.

**Depends on.**
[[problems/integer_sequences/E0361/claims/1986_09_08_alon|Alon 1987]], whose
bounded zero-sum theorem Section 6 uses. The main proofs also use Roth's theorem
and Freiman's $(3k-4)$-theorem, cited from the literature.

The Lean development reuses modules of
[[problems/integer_sequences/E0361/claims/2026_07_23_principia_math|Principia
Math's first claim]] and
[[problems/integer_sequences/E0361/claims/2026_08_08_principia_math|its
second]]; these links record that reuse, not premises of the proofs.

**Standing.** Claimed. The preprint is on arXiv and unrefereed, no submission of
it to erdosproblems.com or the Palomar registry is known, and no outside review
is known. This corpus has not rebuilt the Lean development, replayed it in a
kernel or reviewed the paper's proofs; the build record is the author's.
Bloom's catalog labeled the problem OPEN (page last edited 17 October 2025).
