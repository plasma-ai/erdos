---
name: problems/arithmetic_functions/E0679/claims/2026_01_11_dottedcalculator
title: DottedCalculator's primorial disproof of the stronger version
desc: |
  For every constant $C$, every large $n$ has some $k<n$ with
  $\omega(n-k)\ge\log k/\log\log k+C$, so the version with an $O(1)$ error term
  is false. The argument is a thread post by DottedCalculator, credited in the
  erdosproblems.com remarks. AItoBit claims an unconditional Lean proof.
authors: []
status: claimed
claim: disproved
scope: partial
settles: [stronger_version]
published: 2026-01-11
submitted: 2026-01-11
links:
- url: https://www.erdosproblems.com/forum/thread/679#post-2975
  kind: discussion
  date: 2026-01-11
- url: https://gist.github.com/llllvvuu/29912cd94579163bda36b094b4cb4c8b/31fe2e8d3cb26fc2db675908c8516209c16db0fb
  kind: formalization
  date: 2026-01-12
- url: https://github.com/AItoBit/erdos-679-additive-refutation
  kind: formalization
  date: 2026-10-18
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-10-18-000003&version=1
  kind: record
  date: 2026-10-18
- url: https://www.erdosproblems.com/679
  kind: discussion
created: 2026-10-07T20:32:50Z
updated: 2026-10-07T22:51:53Z
---

***

**Claim.** For every constant $C$ and every $K$, every sufficiently large $n$
has some $k$ with $K<k<n$ and

$$
\omega(n-k)\ge\frac{\log k}{\log\log k}+C,
$$

so the stronger version of
[[problems/arithmetic_functions/E0679/_index|Problem 679]], that infinitely
many $n$ have $\omega(n-k)<\log k/\log\log k+O(1)$ for all large $k<n$, is
false. The argument, posted by the forum user DottedCalculator: take a
primorial $p_1\cdots p_j$ below $n$ and set $k=n-p_1\cdots p_j$, so that
$\omega(n-k)=j$. When the primorial is the largest below $n$, $j=m-1$ and
$k<p_1\cdots p_m$, so $\log k<\vartheta(p_m)=m(\log m+\log\log m-1+o(1))$ by
the asymptotics of the $m$th prime. For $k>e^e$ this gives
$\log k/\log\log k\le m-(1+o(1))\,m/\log m$. The largest primorial can
leave $k$ small. The January formalization takes the previous primorial,
making $k$ at least the gap between successive primorials. The
erdosproblems.com remarks state the sharper form that for all large $n$
some $k<n$ has
$\omega(n-k)\ge\log k/\log\log k+c\log k/(\log\log k)^2$ for a constant $c>0$,
which follows from the same estimate.

**Submission note.** DottedCalculator, erdosproblems.com forum, post 2975,
11 January 2026:

> I believe the stronger version is false. For every $n$, let
> $p_1p_2\cdots p_{m-1}$ be the largest primorial less than $n$, and let
> $k=n-p_1p_2\cdots p_{m-1}<p_1p_2\cdots p_m$. Then, $\omega(n-k)=m-1$, and
> $\log k<\vartheta(p_m)<m\left(\log m+\log\log m-1+o(1)\right)$, where
> $\vartheta$ is the Chebyshev function, so
> $\frac{\log k}{\log\log k}<\frac{\vartheta(p_m)}{\log\vartheta(p_m)}<\frac{m\left(\log m+\log\log m-1+o(1)\right)}{\log m+\log\log m+(1+o(1))\frac{\log\log m}{\log m}}<m-C$
> for any constant $C$ for large $m$.

AItoBit registered the formalization with Palomar on 18 October 2026.
The abstract of PALOMAR-2026-10-18-000003, version 1, reads:

> For every real additive constant C and natural cutoff K, every sufficiently
> large natural n admits K < k < n with omega(n-k) at least
> log(k)/log(log(k)) + C. Here omega counts distinct prime factors. This
> independently implemented proof uses a fixed primorial residue window,
> elementary Chebyshev estimates and Stirling bounds. It refutes the known
> additive strengthening and does not resolve the main multiplicative
> question. No mathematical novelty is claimed.

**Covers.** The second question only. The first question, whether infinitely
many $n$ have $\omega(n-k)<(1+\epsilon)\log k/\log\log k$ for all large
$k<n$, is untouched; the only result on it recorded here is the conditional
one on [[problems/arithmetic_functions/E0679/claims/2026_04_16_lau|Lau's
page]].

**Depends on.** The post uses prime asymptotics. The separate
[[../library/arithmetic_functions/aitobit_2026_additive_strengthening_erdos_problem_679/additive_refutation|Lean proof by AItoBit]]
uses Chebyshev and Stirling bounds in their place.

**Dating.** The claim dates from DottedCalculator's post of 11 January
2026. Palomar lists the formalization at 06:05:40 UTC on 18 October 2026.

**Lean.** The gist linked above, posted in the thread on 2026-01-12 by the
forum user llllvvuu, is a Lean file whose author's note says it was given to
Aristotle together with DottedCalculator's proof and that Aristotle
formalized the proof of its `Claim`; as a formalization that names
DottedCalculator's proof as its source, it is a link on this page. `Claim`
states that `pn_asymptotic`, the assertion $p_n=(1+o(1))\,n\log n$ for the
$n$th prime, implies that for all $C$ and $K$, eventually in $n$, some $k<n$
with $k>K$ has $\omega(n-k)\ge\log k/\log\log k+C$; the file proves it with no
`sorry`. The asymptotic it assumes is proved in the PNT+ project but not in
Mathlib. The pinned revision is the last of the four made that day; the
earlier ones assumed the stronger asymptotic
$p_n=n(\log n+\log\log n-1+o(1))$. This corpus has not built the file, so it
gives no `formalized` evidence.

AItoBit credits DottedCalculator and uses a complete residue window above
the prescribed cutoff. The project's `VERIFICATION.md` reports only
`propext`, `Classical.choice` and `Quot.sound` for its Lean 4.33.1 proof of
`Erdos679.additive_refutation`. The development was not built here.

**Standing.** Claimed. The erdosproblems.com remarks (page last edited 17
April 2026) credit DottedCalculator with disproving the stronger version, but
Bloom's catalog labeled the problem OPEN, so the remark is commentary and not
acceptance. There is no refereed version.
