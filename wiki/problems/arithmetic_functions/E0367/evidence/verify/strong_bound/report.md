---
name: problems/arithmetic_functions/E0367/evidence/verify/strong_bound/report
title: "Problem 367 — Independent review of the quadratic bound"
desc: |
  Review for Problem 367. The counterexamples concern the stronger bound for
  each fixed number of factors at least three.
created: 2026-12-22T03:00:28Z
updated: 2026-12-22T03:00:28Z
---

# Problem 367 — Independent review of the quadratic bound

***

## Subject and independence

**Examined 2026-12-22 at 02:51 UTC.** Independent mathematical reviewer
(GPT-6), charged to refute the whole supplied argument for `strong_bound`.
The extraction frozen 2026-12-22 at 02:48:05 UTC identifies the statement
and formulation in `wiki/problems/arithmetic_functions/E0367/_index.md`
and the claim in
`wiki/problems/arithmetic_functions/E0367/claims/2025_11_20_van_doorn.md`.
I reviewed that claim and the complete written argument supplied with it.

I had a fresh context, had no part in constructing the argument and
had not previously built on it. The allowed and actual reading was the
frozen subjects and verification instructions (`subject.md` and
`verification.md`) for Problems 176 and 367. No mathematical input from
the other problem is used here. I used the unchanged extraction. I saw
no excluded material, author deliberations, prior outcomes or intervening
mathematical advice. I made no external search or comparison to a
working copy or pinned revision. The paths above identify the extracted
subject. All checks are mathematical and recorded below. No code or
computational input is required.

## Restatement

For positive integers $k,n$, multiply the $2$-full parts of the $k$
integers from $n$ through $n+k-1$ to obtain $D_k(n)$. In each factor
retain the entire prime power when its exponent is at least two, and
discard primes of exponent one. The empty product is one. For $k=1,2$
and every $n\ge1$, $D_k(n)\le2n^2$. There is one infinite set of
positive integers $n$ on which, simultaneously for every integer
$k\ge3$,
$$
D_k(n)\ge D_3(n)>c n^2\log n,\qquad
c=\frac{5}{3\log(3+\sqrt8)}>0
$$
with natural logs. Thus no fixed $k\ge3$ admits a finite quadratic
constant valid for all sufficiently large $n$. This concerns only the
stronger question.

## Weakest steps

1. **The first two terms.** Substituting $3x+8y,x+3y$ into $x^2-8y^2$
   returns $x^2-8y^2$. The initial pair gives one. Positivity is
   preserved and $y_{j+1}-y_j=x_j+2y_j\ge1$. Hence $j\ge1$ gives
   $n_j=8y_j^2>0$. Its valuation at two is $3+2v_2(y_j)$ and all
   odd valuations are even. Also $n_j+1=x_j^2$. Their exact
   contribution is $n_j(n_j+1)$.
2. **Descent from the ring to integers.** Write $\alpha=3+\sqrt8$.
   Its conjugate is its inverse, and multiplication gives the supplied
   recurrence. Squaring $2x_j=\alpha^j+\alpha^{-j}$ and adding four
   yields $4(n_j+2)=\alpha^{2j}+\alpha^{-2j}+6$. For
   $s_t=2j_t+1$ the recurrence gives $s_1=3$ and $s_{t+1}=5s_t$.
   Direct multiplication gives $\alpha^3=99+35\sqrt8$. In the fifth
   power of $-1+5^t u$ the linear term has factor $5^{t+1}$ and the
   other nonconstant terms contain at least $5^{2t}$, sufficient even
   at $t=1$. Conjugating the resulting identity changes only the
   sign of the radical coefficient. In passing from $s_t$ to $2j_t$
   the multipliers must be $\alpha^{-1}$ for the positive power and
   $\alpha$ for the negative one. The two constant contributions sum
   to $-6$. The remaining coefficients add to $6a_t-16b_t$ with zero
   radical part. Thus $4(n_{j_t}+2)$ is an integer multiple of $5^t$.
   Cancellation of four is legitimate modulo every $5^t$.
3. **Scale and strictness.** For $j=j_t\ge1$,
   $4n_j=(\alpha^j-\alpha^{-j})^2<\alpha^{2j}$. Therefore
   $\log n_j<(3\cdot5^{t-1}-1)\log\alpha-\log4$.
   In particular $c\log n_j<5^t$. When $t\ge2$, the third factor
   contributes at least $5^t$, so the ratio in question is at least
   $(1+1/n_j)5^t>c\log n_j$. The increasing positive indices and
   strictly increasing integer $y_j$ give distinct unbounded $n_j$.

## Strongest attack

I tried to make the power of five disappear either in the shift by one
index or when taking the $2$-full part. To check the lift without using
the ring congruence, I tracked the exact integer valuations. Let
$s=s_t$. Expanding $(\alpha^s+\alpha^{-s})^5$ and eliminating the
lower powers gives
$$
x_{5s}=16x_s^5-20x_s^3+5x_s,\qquad
x_{5s}+1=(x_s+1)(4x_s^2-2x_s-1)^2.
$$
At $s=3$, $x_3+1=100$ has valuation two at five. Whenever
$x_s\equiv-1\pmod{25}$ the squared factor's base is $5\bmod25$.
Thus $v_5(x_s+1)=2t$ by induction. Since $5\nmid x_s-1$,
$(x_s+1)(x_s-1)=8y_s^2$ gives $v_5(y_s)=t$. The inverse recurrence
and the doubling identity $x_{2j}=2x_j^2-1$ now give
$$
2(n_{j_t}+2)=x_{s-1}+3=3(x_s+1)-8y_s.
$$
The terms on the right have distinct valuations $2t$ and $t$. The
valuation of $n_{j_t}+2$ is therefore exactly $t$. The attack finds a
real boundary at $t=1$. Then $n_1=8$, $B_2(10)=1$ and
$D_3(8)/8^2=9/8<c\log8$ since $\alpha<8$. The supplied proof
explicitly takes $t\ge2$ for the lower bound, so this first term
cannot refute it.

## Premises and source limits

No native claim, external theorem, pending premise or batch ordering
is required. The input is the displayed recurrence with its initial
pair. The proof uses integer prime factorization, the binomial theorem,
elementary algebra and the monotonicity and product rules of logarithms.
The extraction attributes the construction to forum post 1766 and the
congruence argument to post 1767 on Problem 367, both dated
20 November 2025. I checked the entire reconstructed argument in the
extraction. The original posts were **unread**, as was the live problem
page attributed to Bloom (access date given as 2026-09-04).
Attribution, source versions and transcription against those originals
remain unchecked. The proof needs no assertion from the posts beyond
what is proved here.

## Checklist

- **Quantifiers and scope — sound.** The set $\{n_{j_t}:t\ge2\}$ works
  for all $k\ge3$ at once. There is no claim about all large $n$ in
  the lower bound, no almost-all upgrade and no density exception.
- **Circularity — clear.** Both recurrences define all terms forward.
  Induction starts from explicit values without assuming termination
  of a search or any desired bound.
- **Model and conventions — sound.** The ring identities return to
  integer divisibility. The factors are taken separately at consecutive
  integers. No relaxed system, averaged model or unsupported
  model-class identification is used.
- **Finite and statistical overreach — absent.** The initial example
  tests the cutoff. The infinite result uses induction, with no
  sampling, extrapolation or probabilistic heuristic.
- **Uniformity — sound.** The displayed $c$ depends only on $\alpha$.
  All extra factors are at least one, even when $k$ is arbitrarily
  large. No exchange of sums or limits is needed.
- **Extrema — sound.** For $k=1,2$, $D_k(n)/n^2\le1+1/n\le2$,
  including $n=1$. Optimality of two is not required. For each
  $k\ge3$ the ratios themselves are unbounded on every tail.
- **Consequences and composition — sound.** Given any finite $A_k$
  and starting point, take $t\ge2$ large enough that $n_{j_t}$ is
  beyond that point and $5^t>A_k$. This defeats the eventual bound.
  Finite initial ratios could otherwise be absorbed into the constant.
  There is no additional inventory assumption. Since
  $\log\log n/\log n\to0$, the logarithmic gain alone leaves the
  $2+o(1)$ question open.
- **Computation — inapplicable.** There is no numerical enclosure,
  iteration cap, enumeration or harness needing a failure test.
- **Reproduction — inapplicable.** No executable, rerun instruction,
  coverage assertion or cached gate is used.
- **Source and verdict fidelity — limited to the extraction.** The
  argument proves the supplied statement independently of attribution.
  No earlier verifier ruling is quoted or used.

## Verdict

**refutation-failed** for the whole written argument and its application
to the supplied quadratic question. The separate exponent question and
authentication of the original sources are outside this finding.
