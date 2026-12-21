---
name: problems/polynomials/E0524
title: Problem 524
desc: |
  Asks for the order of magnitude, for almost all $t\in(0,1)$, of
  $M_n(t)=\max_{x\in[-1,1]}\lvert\sum_{k\le n}(-1)^{\epsilon_k(t)}x^k\rvert$,
  where $\epsilon_k(t)$ are the binary digits of $t$.
tags:
- Analysis
- Probability
- Polynomials
status: claimed
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:34:48Z
---

# Problem 524

[[problems/polynomials/_index|..]]

[[problems/polynomials/E0524/claims/_index|claims/]]: The 3 claim pages of Problem 524, one per claimant's result; the problem's
standing derives from them.

***

**Statement.** For any $t\in (0,1)$ let $t=\sum_{k=1}^\infty
\epsilon_k(t)2^{-k}$ (where $\epsilon_k(t)\in \{0,1\}$). What is the correct
order of magnitude (for almost all $t\in(0,1)$) for

$$
M_n(t)=\max_{x\in [-1,1]}\left\lvert \sum_{k\leq n}(-1)^{\epsilon_k(t)}x^k\right\rvert?
$$

**Formulation.** The erdosproblems.com statement was corrected on 27 December
2025, after a thread comment, to the signs $(-1)^{\epsilon_k(t)}$ and the
interval $[-1,1]$; the earlier text used the digits $\epsilon_k(t)$ themselves
and the interval $[0,1]$, for which the maximum is just the digit sum. Erdős
[Er61, p. 253] defines $M_n(t)$ as the maximum over $\lvert x\rvert\le1$, says
that the law of the iterated logarithm gives its upper bound, asks for its exact
lower bound, which "seems very difficult", and attributes the problem to Salem
and Zygmund [SaZy54]. The question is read as Erdős reads it and as Letwin and
Sawhney read it: for almost every $t$, the signs are independent Rademacher
variables, and the question asks for the almost sure lower envelope of
$M_n(t)$, the upper envelope being Salem and Zygmund's.

**Status.** Salem and Zygmund proved the sharp upper envelope.
[[problems/polynomials/E0524/claims/2026_01_30_chojecki|Chojecki]]
claims bounds on a sparse sequence of degrees.
[[problems/polynomials/E0524/claims/2026_04_21_letwin_sawhney|Letwin and Sawhney]]
claim the lower envelope for the full sequence, with a sharp constant in
the exponent.
[[problems/polynomials/E0524/claims/2026_12_08_hoystad|Høystad]]
claims both envelopes and a positive deterministic lower limit after
division by $\sqrt n\exp(-(3\pi^2/4)^{1/3}(\log\log n)^{1/3})$.

**Source.** [erdosproblems.com/524](https://www.erdosproblems.com/524), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #524,
https://www.erdosproblems.com/524.

**References.**

- [Ch26] Chojecki, P., Maximum of random $\pm1$ polynomials on $[-1,1]$: a.s.
  order and the lower envelope. Note dated 30 January 2026,
  https://www.ulam.ai/research/erdos524.pdf.
- [Er61] Erdős, P., Some unsolved problems. Magyar Tud. Akad. Mat. Kutató
  Int. Közl. 6 (1961), 221-254; Part V, item 3, p. 253. Library home:
  [[../library/number_theory/erdos_1961_unsolved_problems/_index|erdos_1961_unsolved_problems]].
- [LeSa26] Letwin, B. and Sawhney, M., On the maxima of Littlewood
  polynomials on $[-1,1]$. arXiv:2604.19294 (2026). Library home:
  [[../library/polynomials/letwin_2026_maxima_littlewood_polynomials_1_1/_index|letwin_2026_maxima_littlewood_polynomials_1_1]].
- [SaZy54] Salem, R. and Zygmund, A., Some properties of trigonometric series
  whose terms have random signs. Acta Math. (1954), 245-301.

**Formalization.** The
[[../library/polynomials/peilinliu66_dev_2026_erdos_524_compiled_lower_upper_envelopes/erdos_524_complete|October Lean development by peilinliu66-dev]]
states both envelopes on a product of independent uniform signs, with a
constant term. Adding a sign changes the maximum by at most $1$.
[[../library/polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_1|Høystad's December development]]
uses the binary digits of $t$ directly and starts at $k=1$.

## Current assessment

Bloom's catalog labeled the problem OPEN (page last edited 27 December 2025) and
its remarks record two bounds. Salem and Zygmund [SaZy54, Theorem (6.1.1)]
proved the upper envelope: almost surely
$\limsup_n M_n(t)/\sqrt{2n\log\log n}=1$. The remarks credit Chung with
$M_n(t)\ll(n/\log\log n)^{1/2}$ for infinitely many $n$, almost surely, and
Erdős with the unpublished result that $M_n(t)/n^{1/2-\epsilon}\to\infty$ for
every $\epsilon>0$. Neither gets a claim page: Erdős [Er61, p. 253] reports
the first as implied by a theorem of Chung and states the second as his own
unpublished result, and no printed proof of either is cited anywhere.

Chojecki's note [Ch26], posted on the thread on 2026-01-30 and written,
as the post says, with GPT 5.2 and a small input from Gemini and Grok,
claims the Salem–Zygmund upper envelope and states that
along $n_m=\lfloor e^{m^3}\rfloor$ the minimal values of $M_n(t)$ occur at the
scale $\sqrt n\exp(-\Theta((\log\log n)^{1/3}))$, with the constant pinned
between two values taken from the Gao–Li–Wellner small-ball bounds; it does
not determine the lower envelope, as its conclusion says. The same day the
erdosproblems.com curator wrote that they would view the problem as unresolved
until an expert confirmed the argument or a formal proof existed, and Mehtaab
Sawhney replied that the proof is correct and is what Sawhney had sketched on
the thread, adding that neither the note nor the coming result with Letwin pins
the answer down as precisely as Salem and Zygmund might have wanted.
Letwin and Sawhney [LeSa26] claim that almost surely

$$
\liminf_{n\to\infty}\frac{\log\bigl(M_n(t)/\sqrt n\bigr)}{(\log\log n)^{1/3}}
=-\Bigl(\frac{3\pi^2}{4}\Bigr)^{1/3}.
$$

Together with the upper envelope this would answer Erdős's question.
More precisely,
[[../library/polynomials/letwin_2026_maxima_littlewood_polynomials_1_1/theorem_1_1|Letwin and Sawhney's Theorem 1.1]]
gives a claimed lower limit of one on an implicit scale defined by a
quantile of $\sup_{t\ge0}|\int_0^1 e^{-st}\,dB_s|$ for Brownian motion $B$.

Høystad uses the explicit scale
$\psi(n)=\sqrt n\exp(-(3\pi^2/4)^{1/3}(\log\log n)^{1/3})$. His
[[../library/polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_1|Theorem 1.1]]
claims that $\liminf_n M_n(t)/\psi(n)$ is a positive finite constant
almost everywhere. The proof uses estimates for a finite Gaussian sum,
transfers them to signs and invokes a zero–one law. The logarithmic
formula alone would allow additional factors such as powers of
$\log\log n$.

Search scope, with the sources as they stood on 2026-10-07: the
erdosproblems.com problem page as exported (last edited 27 December 2025), its
discussion thread (11 comments) and proof-claims tab (none), the community
database entry (open, unformalized), the arXiv record of the Letwin–Sawhney
preprint and the note's own page; formal-conjectures had no statement for the
problem and no OpenAI release item named it. MathSciNet and zbMATH were not
searched and X was not used. On 20 December 2026 the two Lean
developments, Justin Sun Prize submission 4699, Høystad's paper and the
Palomar registration were read for the main statements and proof structure.
No proof was independently reviewed, built or replayed here.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/_index|hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials]]
- [[../library/polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_1|hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials / theorem_1_1]]
- [[../library/polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_2|hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials / theorem_1_2]]
- [[../library/polynomials/letwin_2026_maxima_littlewood_polynomials_1_1/_index|letwin_2026_maxima_littlewood_polynomials_1_1]]
- [[../library/polynomials/letwin_2026_maxima_littlewood_polynomials_1_1/theorem_1_1|letwin_2026_maxima_littlewood_polynomials_1_1 / theorem_1_1]]
- [[../library/polynomials/letwin_2026_maxima_littlewood_polynomials_1_1/theorem_1_2|letwin_2026_maxima_littlewood_polynomials_1_1 / theorem_1_2]]
- [[../library/polynomials/letwin_2026_maxima_littlewood_polynomials_1_1/theorem_2_7|letwin_2026_maxima_littlewood_polynomials_1_1 / theorem_2_7]]
- [[../library/polynomials/peilinliu66_dev_2026_erdos_524_compiled_lower_upper_envelopes/_index|peilinliu66_dev_2026_erdos_524_compiled_lower_upper_envelopes]]
- [[../library/polynomials/peilinliu66_dev_2026_erdos_524_compiled_lower_upper_envelopes/erdos_524_complete|peilinliu66_dev_2026_erdos_524_compiled_lower_upper_envelopes / erdos_524_complete]]

<!-- END problem library links -->
