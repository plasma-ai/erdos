# Reading map for Problem 1156

The [subject](subject.md) and this map belong at
`wiki/problems/graph_coloring/E1156/claims/evidence/assets/zigzag/`.
The corresponding report location is
`wiki/problems/graph_coloring/E1156/claims/evidence/verify/zigzag/report.md`.
The mathematical inputs were frozen at 08:44:00 UTC on 22 December 2026.
All external materials below were retrieved on 22 December 2026 UTC.

## Commission and boundaries

The commission required one independent adversarial review of the entire
written proof of Theorem 1 (B) and a separate audit of each of the two
deductions in `subject.md`. The contract was the full
[verification rules](../../../../../../../../docs/verification.md) in
`docs/verification.md` as of the freeze, supplied as `verification.md`.
Both the general and Erdős-specific sections apply. The reviewer was to
try to find a counterexample, error, unsupported essential step,
hypothesis mismatch or checklist failure. The assignment required all
quantifiers, the full dependency account, all canonical failure modes,
named patterns and ten Erdős checks, the weakest steps rederived,
the strongest attack and any exact witness. It required tracing every
essential deduction through composition or specifying a decisive defect
and the limits of further coverage. It distinguished failure of the
proof from falsity of the claim and essential steps from alternatives.
Independence, actual reading, exclusions, dates and the precise verdict
belong in the report. Grading and standing were separate.

The commission supplied no native L-row, unconditional graph theorem
as a premise, program or executable check. It required checking this
dependency list against the text, flagging any omission and leaving any
necessary standing check to the grader. Each external input required its
exact statement, hypotheses, specialization, basis for reliance and
reading depth. Unavailable or disputed premises had to remain explicit.
No unsupported step could be assumed as a premise.

The allowed reading was the commission, the full contract, the frozen
problem excerpt and mathematical subject, the masked paper, the formula
aid and the ten items below with their statement guide. The reviewer was
to use only those inputs, decline outside guidance and stop for an
independence ruling on any excluded exposure. Other versions, other proofs,
assessment or standing material, earlier reports, working notes, outside
searches, repository inspection and execution of any source were excluded.
The written normal limits used for (B) were in scope. Formal declarations
provided no proof evidence. The separate conclusion (A), priority and
formal verification were outside the assignment.

## Original sources and reviewed extracts

`subject.md` preserves the formulation, theorem, deductions and proof
locators. It points to the exact problem statement and summarizes its
questions. This `references.md` expands the supplied statement guide
with the contract, source identities and extraction details. The names
`proof.pdf`, `formulas.txt` and `premises/` with the filenames below are
labels for the review copies. None of these external files or extracts
is held here. The locators identify what was supplied. The report
identifies what the reviewer read and used.

The source was CHAN TIN PING, *The Zigzag Conjecture for the chromatic
number of $G(n,1/2)$*, [Hexagon 2612.04864v1](https://hexagonmath.org/2612.04864v1),
20 December 2026. The record lists CC BY 4.0. The first-page footnote
credits Chan with initiating and framing the research and ChatGPT and
Codex (OpenAI) with the arguments, proofs, formalization, drafting and
revision. This attribution identifies the original. It was outside
the masked reading.

- `proof.pdf` was the controlling [80-page print](https://hexagonmath.org/pdf/2612.04864v1).
  The page numbering and mathematical sections were preserved. Full-width
  masks removed the byline, abstract and footnote on p. 1 (vertical
  ranges 116–274 and 655–729), the previous-work discussion on p. 5
  (68–726) and the formalization summary above §5.1 on p. 7 (68–284).
  The blank body of p. 5 was intentional. Links, annotations and document
  metadata were omitted.
- `formulas.txt` was a text aid from `zigzag.tex` in the
  [deposited source](https://hexagonmath.org/src/2612.04864v1).
  Lines 1–36, 162–180 and 208–213 were blanked. External `\href` commands
  and their destination arguments were removed, retaining the labels.
  The original line numbering through line 1857 was preserved.

The following names are relative to the review label `premises/`.
Page numbers refer to the cited edition, with physical PDF pages
specified where different. Excerpts follow the listed PDF page order,
omitting annotations and links. All crop coordinates here and above
are PDF points from the top left, with vertical position increasing
downwards. Nearby text for notation supplied no additional premise.

## Graph coloring

- `heckel.png`. A. Heckel, *Non-concentration of the chromatic number of a random graph*,
  [arXiv:1906.11808v2](https://arxiv.org/pdf/1906.11808v2#page=2),
  p. 2, paragraph on the appendix. The image covers the band 232–274
  with 45 points trimmed from each side, rendered at three pixels per
  point. It concerns the historical bounded-length interpretation.
- `hr.pdf`. A. Heckel and O. Riordan,
  *How does the chromatic number of a random graph vary?*,
  [arXiv:2103.14014v3](https://arxiv.org/pdf/2103.14014v3), pp. 4–6 and 8.
  In (2)–(4) use $p=q=1/2$, logarithm base $b=2$ and $\alpha=a$.
  Equation (8) defines $\theta$. Conjecture 10 and (14) use an arbitrary
  sequence of intervals of length $n^{\lambda-\epsilon}$ in the lower
  assertion. This identifies the conjecture. The source statement to test is
  the real supremum in Theorem 1 (B) itself.
- `hhkk.pdf`. W. Howe, G. Huffman, J. Kohlmeyer and L. Kruer,
  *Anti-concentration of the chromatic number of a dense random graph*,
  [Hexagon 2611.00582v1](https://hexagonmath.org/pdf/2611.00582v1),
  pp. 1–2, 4, 11 and 13. The five retained vertical ranges in order were
  415–792, 0–792, 360–499, 0–792 and 430–551. They cover (1.1)–(1.4),
  including the matching sum and size weights, the opening comparisons
  in §3, (4.1) for $1/2<u\le\phi\le v<1$, and (5.1) for
  $1/3<u\le\phi\le v<2/3$.
  Compare the citations in IV and the formulations in V–XI. No independent
  assumption of either the desired interval bound or the root and Gaussian
  comparisons is part of the claim.
- `hp.pdf`. A. Heckel and K. Panagiotou,
  *Colouring random graphs: Tame colourings*,
  [arXiv:2306.07253v3](https://arxiv.org/pdf/2306.07253v3), pp. 6–8,
  12–14, 19–21 and 37–40 (PDF pp. 8–10, 14–16, 21–23 and 39–42).
  See Definition 2.1 and Lemma 2.2 for profiles, Definitions 4.2 and 6.1
  for partition restrictions and (7.1)–(7.7) for the optimizing
  distribution. These are the antecedents cited for VI–VIII. Any use
  beyond notation or method requires identifying the specific statement
  and checking the model, cap and range.
- `replicas.txt`. The companion derivation linked at pp. 8 and 47 of the
  subject, [*Exposing one shared coordinate at a time*](https://github.com/ChanTinPing/QRS/blob/9c3b4b25c7747c0ae102302ed40efbe4feb8f6d3/papers/zigzag/attachments/REPLICAS.md),
  is identified by that exact external version. The full note was supplied
  with the links to Lean files reduced to their labels.
  This is the finite variant in the alternative argument of VIII §2,
  pp. 46–47. The reviewer read it for scope. The direct route at
  $K'$ on p. 46 was the one examined in the report.

## Probability

These are the statements supplied for comparison. The paper cites
Chatterjee explicitly. The other references identify standard results
invoked by name or content. The reviewer was to determine independently
which ones the proof needed.

- `chatterjee.pdf`. S. Chatterjee, *A new method of normal approximation*,
  [arXiv:math/0611213v4](https://arxiv.org/pdf/math/0611213v4), pp. 3–4,
  §2.2 and Lemma 2.3 [C]. For $N$ independent coordinates, let $X^A$
  replace the coordinates in $A$ with the corresponding ones of one
  independent copy, and take $\Delta_j f(X)=f(X)-f(X^{\{j\}})$.
  For square integrable $f,g$ the covariance is
  $$
  \frac12\sum_{A\subsetneq[N]}\frac{\sum_{j\notin A}
    \mathbb E[\Delta_j g(X)\Delta_j f(X^A)]}
    {\binom N{|A|}(N-|A|)}.
  $$
  II (2) takes $g=f$ on a product of indexed uniform labels and also
  gives a direct derivation.
- `prob.pdf`. R. van Handel,
  [Probability in High Dimension](https://web.math.princeton.edu/~rvan/APC550.pdf),
  21 December 2016, pp. 15, 48, 51–52 and 56–57 (PDF pp. 21, 54,
  57–58 and 62–63). For independent coordinates, Theorems 2.3 and 3.14
  bound variance and entropy by the sum of expected one-coordinate
  variances and entropies respectively.
  Here $\operatorname{Ent}Z=\mathbb E[Z\log Z]-\mathbb EZ\log\mathbb EZ$
  for $Z\ge0$. See I §3 for exponentials of the log sum and IX §2 for
  the Efron–Stein estimate. Lemma 3.6, Corollary 3.9 and Theorem 3.11
  give the centered exponential bound $\exp(t^2\sum_i c_i^2/8)$ for
  martingale differences in predictable intervals of widths bounded by
  $c_i$, or functions of independent coordinates with those oscillations.
  For permutation exposures and sampling without replacement, check the
  conditional ranges in the application, including in I, VII, X and XI.
- `harris.pdf`. Y. Zhao,
  [Probabilistic Methods in Combinatorics](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec_full.pdf#page=114),
  MIT 18.226, 18 June 2024 revision, p. 108 (PDF p. 114), Theorem 7.1.5.
  Coordinatewise increasing functions of independent ordered variables
  have nonnegative covariance when the expectations exist. The sign
  reverses if one function is decreasing. Check each product law and the
  relevant monotonicities at the uses of Harris, including in XIV and XV.
- `durrett.pdf`. R. Durrett,
  [Probability: Theory and Examples](https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf),
  version 5, 11 January 2019, pp. 119, 132 and 148 (PDF pp. 127, 140 and
  156). Theorems 3.2.9, 3.3.17(ii) and 3.4.10 give the bounded continuous
  function characterization of weak convergence, convergence from
  pointwise convergence of characteristic functions to a limit continuous
  at zero, and the Lindeberg–Feller theorem. For the last, independent
  centered summands in each row with summed variances tending to
  $\sigma^2>0$ and summed second moments restricted to absolute values
  above each fixed positive threshold tending to zero have a centered
  normal sum in the limit with variance $\sigma^2$. See IX §§2 and 5.
- `limit.pdf`. A. J. Rumbos,
  [Probability](https://pages.pomona.edu/~ajr04747/Fall2016/Math151/Notes/Math151Fall2016Notes.pdf#page=102),
  6 November 2016, Theorem 8.2.1, p. 102. Convergence of finite moment
  generating functions throughout one open neighborhood of zero to the
  moment generating function of a law finite there gives convergence in
  distribution to that law. See the tilted distributions in XI §4.

For elementary tools such as Stirling's formula, Markov, Chebyshev,
Cauchy–Schwarz, Jensen, Hölder, Bonferroni, Paley–Zygmund and maximal
coupling on finite spaces, specify the form used when material. A
nonstandard deduction from any of these remains part of the proof.
