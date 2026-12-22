---
name: polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/evidence/verify/statement_fidelity/report
title: "Problem 524 — Statement fidelity of the polynomial envelopes"
desc: |
  Review for Problem 524. The checks cover the two envelopes and the
  deterministic positive constant. They omit the separate Gaussian estimate.
created: 2026-12-22T02:55:37Z
updated: 2026-12-22T02:55:37Z
---

# Problem 524 — Statement fidelity of the polynomial envelopes

***

## Subject and independence

**Independent mathematical statement reviewer, GPT-6.** Examined 2026-12-22
at 02:40 UTC. The supplied extract was frozen at 02:38:51 UTC that day.
The question is whether the nine statements in `Erdos.Problem524` give the
claimed almost-sure envelopes for the binary-sign polynomials, and which
of the two supplied result statements they cover.

I worked in a fresh, isolated context. I did not write or help construct
the statements. The allowed and actual reading for this problem was
`verification.md`, `subject.md` and the archive member `Challenge.lean`
from `saasom/Erdos524`, registry `PALOMAR-2026-12-09-000027-v1`. I read
the same three named inputs for the separate Problem 593 review. Neither
review uses a result from the other. I used the supplied frozen text
unchanged. No solution files, prior reviews, author discussions, repository
searches or outside sources entered the review. There was no excluded
exposure.

The mathematical extracts in `subject.md` identify the following passages.

- `wiki/problems/polynomials/E0524/_index.md`, lines 27–45, Statement and
  Formulation.
- `wiki/problems/polynomials/E0524/claims/2026_12_08_hoystad.md`,
  lines 33–44, Claim.
- In `library/polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/`,
  `theorem_1_1.md`, lines 19–40, and `theorem_1_2.md`, lines 19–31.

**Verdict on the claim and Theorem 1.1 — refutation-failed.** The targets
give a full answer to the problem under its stated lower-envelope
interpretation. The single declaration `erdos524_exactConstant` covers
the displayed claim. Theorem 1.1 also has the required simultaneous
bounds and logarithmic limit. **Theorem 1.2 is outside the targets.**
Attributing that separate Gaussian estimate to these declarations would
be incorrect.

## Restatement and declaration checks

Take Lebesgue measure on $(0,1)$. Write $b_k(t)$ for the binary digits,
terminating at dyadic rationals. For natural $n$ let

$$
M_n(t)=\max_{-1\le x\le1}\left|\sum_{k=1}^n(-1)^{b_k(t)}x^k\right|,
\qquad
a_*=(3\pi^2/4)^{1/3}.
$$

For sufficiently large $n$ put $s_n=(\log\log n)^{1/3}$,
$U_n=\sqrt{2n\log\log n}$, $T_n(a)=\sqrt n\,e^{-a s_n}$,
$\psi_n=T_n(a_*)$, $R_n=M_n/\psi_n$ and
$Q_n=\log(M_n/\sqrt n)/s_n$. Write $U$ for
$\limsup_{n\to\infty}M_n/U_n=1$. Each row below concerns almost every
$t$. All displayed existential constants are finite reals chosen before
$t$. In a single row all conclusions hold together. The line numbers
refer to `Challenge.lean`.

| Declaration | Content and scope |
| --- | --- |
| `erdos524_upperEnvelope`, 129–131 | $U$. Covers the upper envelope. |
| `erdos524_theta1_bounds`, 138–141 | Some $0<c\le C$ give $c\psi_n\le M_n$ eventually and $M_n\le C\psi_n$ infinitely often. Both frequencies match Theorem 1.1. |
| `erdos524_theta1_liminf`, 145–150 | Some $0<c\le C$ give $c\le\liminf R_n\le C$. This alone allows dependence of the limit inferior on $t$. |
| `erdos524_theta1`, 155–161 | $U$ and the preceding two-sided limit inferior bounds for some $0<c\le C$. |
| `erdos524_theta1_exact_liminf`, 167–170 | Some $K>0$ gives $\liminf R_n=K$. This supplies the deterministic lower constant. |
| `erdos524_exactConstant`, 176–180 | Some $K>0$ gives both $U$ and $\liminf R_n=K$. This is the full selected claim. |
| `erdos524_lowerEnvelope_bounds`, 185–190 | For **every** real $a>a_*$, eventually $T_n(a)\le M_n$, and for **every** $0<a<a_*$, infinitely often $M_n\le T_n(a)$. There is no assertion at $a=a_*$. |
| `erdos524_lowerEnvelope`, 195–199 | $\liminf Q_n=-a_*$. This gives the logarithmic assertion of Theorem 1.1. |
| `erdos524`, 204–209 | $U$ and $\liminf Q_n=-a_*$. These two conclusions alone leave the constant-factor question open. |

## Weakest links in the translation

1. **Digits, signs and the actual maximum.** In lines 76–109 let $r_0=t$
   and $b_{j+1}=1$ exactly when $r_j\ge1/2$. The recursive argument is
   $r_{j+1}=2r_j-b_{j+1}\in[0,1)$. Iteration gives
   $t=\sum_{k=1}^m b_k2^{-k}+2^{-m}r_m$. Equality at $1/2$ emits a one
   and leaves a zero remainder. For example $t=1/2$ yields signs
   $-1,+1,+1,\ldots$. Each prescribed length-$m$ prefix occupies a dyadic
   interval of measure $2^{-m}$, up to endpoints. Thus the direct
   parametrization also realizes the independent fair signs of the
   Formulation. `binaryCode` returns true on a zero digit and `eps` then
   returns $+1$. In `poly` the summation index $j$ runs from zero to
   $n-1$. The coefficient at $j+1$ uses coordinate $j$ and multiplies
   $x^{j+1}$. The zero coefficient is never sampled. The absolute value
   of this polynomial is continuous on the nonempty compact real
   interval $[-1,1]$, so `sSup` is the attained maximum. For $n\ge1$
   the derivative at zero is $\pm1$, hence the maximum is positive.

2. **Real limits and possible default values.** Lines 112–125 use real
   multiplication, natural logarithms and the real exponent $1/3$.
   Both denominators and the logarithm argument are positive for
   $n\ge3$. The filter `atTop` on naturals ignores the finite prefix.
   A real-valued limit superior can be misleading when the set of
   eventual upper bounds is empty. Here its infimum would then be
   zero under the real convention, incompatible with $1$. The ratios
   are nonnegative, so that set, once nonempty, is bounded below.
   Likewise the set of eventual lower bounds of $R_n$ contains zero.
   If unbounded above its real supremum would be zero, incompatible
   with the strictly positive lower bound or $K$. For $Q_n$, the
   stated value $-a_*\ne0$ also excludes an empty or unbounded set of
   eventual lower bounds. Independently, the two frequency assertions
   in `erdos524_theta1_bounds` bound the lower limits in the ordinary
   sense, as checked next.

3. **One set and one tuple of constants.** Take $c,C$ from
   `erdos524_theta1_bounds` and $K$ from `erdos524_exactConstant`.
   Intersect their full-measure sets with that of `erdos524_lowerEnvelope`.
   On the intersection $R_n\ge c$ eventually and $R_n\le C$ arbitrarily
   far out. Thus $c\le K\le C$. The set has measure one, so these
   comparisons of constants are genuine. Two proposed values of $K$
   must agree by the same intersection argument. No numerical value
   follows. Also
   $Q_n=-a_*+\log(R_n)/s_n$. The added term is eventually at least
   $\log(c)/s_n$ and infinitely often at most $\log(C)/s_n$. Both
   comparison sequences tend to zero. This recovers the logarithmic
   limit inferior independently. For each $a>a_*$ the ratio
   $T_n(a)/\psi_n=e^{-(a-a_*)s_n}$ tends to zero, and for each
   $0<a<a_*$ it tends to infinity. This gives both raw thresholds on
   the very same set without an uncountable intersection of events.

## Strongest attempted refutation

I tried to satisfy the two limits in `erdos524` while destroying the
positive constant. In a test sequence use $U_n$ at squares and
$\psi_n e^{-\sqrt{s_n}}$ elsewhere, for large $n$. Its upper ratio is
one at squares and tends to zero off squares. Its logarithmic ratio tends
to zero on squares and to $-a_*$ off squares, yet the lower limit of its
ratio to $\psi_n$ is zero. This tests the implication between numerical
conditions alone. It is not a proposed polynomial example. It shows why
the logarithmic declaration by itself would be insufficient. The actual
`erdos524_exactConstant` rules out this failure directly. In particular,
its existential quantifier cannot choose a different positive constant
for each sample.

## Audit checklist

| Check | Finding |
| --- | --- |
| Quantifiers, exceptions and scope | Matches. `volume.restrict (Ioo 0 1)` gives Lebesgue almost everywhere. No upgrade to every $t$ or deletion of a density exception. Eventual and infinitely often refer to natural indices for each such $t$. |
| Circularity and termination | No target has a hypothesis importing an envelope. The digit recursion decreases its natural index. Proof-level induction and circularity are outside this review. |
| Model and convention changes | Direct evaluation on the required interval and signs. No averaged or relaxed model or classification premise is used. An added constant sign would change the maximum by at most one, negligible since $\log\psi_n=\frac12\log n-a_*s_n\to\infty$. |
| Finite or statistical overreach | None. The digit identity holds at every depth. No finite samples, heuristics or independence estimates establish a limit here. |
| Uniformity and carried hypotheses | The constants are independent of $t$. The cutoff and recurring indices may depend on $t$ and, where applicable, $a$. No uniform cutoff is needed. |
| Extrema and sharpness | The maximum is attained. The nonzero limit values and the raw bounds prevent spurious real extrema. No bound at the exact threshold with multiplier one is inferred. |
| Consequences and composition | The intersection and ratio arguments supply all of Theorem 1.1. They yield no assertion that $M_n$ stays within fixed multiples of $\psi_n$ for all large $n$. |
| Computation and reproduction | Inapplicable. The checks are mathematical. There are no numerical brackets, iteration caps, executable tests, cached results or rerun claims to rely on. |
| Source and verdict fidelity | Compared the specified extracts directly. No earlier verdict or historical attribution was used as evidence. The verdict concerns statement fidelity alone. |

## Premises, omissions and limits

The comparison assumes ordinary real, measure and filter semantics for
the imported definitions. No local mathematical claim, external proof or
computational certificate serves as a premise. The reasoning above uses
the target propositions conditionally to test what they entail. The
supplied declaration bodies are placeholders. I did not check a proof,
compilation, dependency versions or replay.

In particular, `theorem_1_2.md` concerns independent standard normals
$g_k$, the supremum over $s\ge0$ of
$\left|n^{-1/2}\sum_{k=1}^n g_k e^{-ks/n}\right|$, and the log probability
that this supremum is at most $e^{-L}$. None of the nine declarations
asserts the two-sided error $K L^2$ around $-2L^3/(3\pi^2)$ for all
$L\ge L_0\ge2$ and integers $n\ge C_0L^6e^{4L}$ with $K,C_0>0$.
Nor do they give the separate upper estimate with $K=4+\pi/\sqrt2$,
$L_0=\max(2,\pi/\sqrt2)$ and $n\ge e^{4L}$. This omission leaves that
result unassessed and does not diminish the answer to Problem 524.
