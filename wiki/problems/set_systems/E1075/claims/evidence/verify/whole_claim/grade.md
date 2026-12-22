---
name: problems/set_systems/E1075/claims/evidence/verify/whole_claim/grade
title: "Problem 1075 — grade of the written proof review"
desc: |
  The grader gave the review a PASS for the v7 counterexamples and
  their endpoint consequences for every $r\ge5$.
created: 2026-12-22T04:09:12Z
updated: 2026-12-22T04:09:12Z
---

# Problem 1075 — grade of the written proof review

***

**PASS** for the report contract and independence. I accept the verdict
**refutation-failed** for the whole frozen v7 mathematical claim. No change
to the statement or proof is required. The counterexamples work for every
integer $r\ge5$, which disproves the universal Statement. The individual
questions at $r=3,4$ remain outside this conclusion.

## Subject and independence

I graded the adjacent [report](report.md) on 2026-12-22 at 04:06–04:07 UTC.
The independent reviewer and the independent grader both used GPT-6 in
separate fresh contexts. I had no part in the proof, the review or prior
work using either. The reviewer records the same separation from the
authors and an unchanged, restricted reading. I checked the supplied
material against the exclusions in `docs/verification.md`. There is no
standing assessment, prior verdict, private advocacy or other evidence
of contamination. The version description in the Claim identifies the
source and gives no review result. Nothing in the report requires a source
outside its declared reading.

The 2026-12-22 03:59:31 UTC freeze covers the Statement and Formulation in
`wiki/problems/set_systems/E1075/_index.md` and the mathematical Claim in
`wiki/problems/set_systems/E1075/claims/2026_09_05_gu.md`.
I read only the final report, `subject.md`, `verification.md`, all retained
lines of the TeX extract, the text of all five pages of the print
selection and the six print excerpts identified in the report. The
proof is
*Counterexamples to Erdős Problem 1075*, Zenodo v7, DOI
[10.5281/zenodo.22667633](https://doi.org/10.5281/zenodo.22667633),
`erdos-1075/paper/PROOF.tex` and original pp. 3–7 of `PROOF.pdf`.
The proof of Corollary 7 is in the text beyond the supplied print pages.

## Grounds

The report restates the quantifiers and conventions, gives reasoned
verdicts on all ten audit items, rederives three weak steps, and tests
a concrete attempt to evade the path loss. Its premise inventory and
reading limits agree with the argument. I found no missing native premise
or conditional dependency. This is one analytic review. No computational
evidence, rerun or batch ordering is needed.

- **Construction and Lemma 3.** Even for $n=2$ the unique indexing
  vertex and disjoint choices distinguish the triples. The three top
  intersections distinguish the edge families. The $2n+7$ weights
  give five groups of mass $1/5$. Each cubic is $1/125$ and the extra
  edge adds $5^{-5}/(108n^3)$. This checks the claimed lower bound in
  unordered edge units without assuming the witness maximizes the form.
- **Lemmas 4 and 5.** The reviewer tests whether gradual decay at the
  end of a long path can evade the cubic loss. The normalized
  variables can exceed one, but the capped potential handles that case.
  A suffix from a term at least $1/3$ costs at least $5/18$, and the
  all-small case costs at least $(4/9)(1/2)$. Completing the two squares
  leaves the mass penalty $s(1-s)DS^2/3$ in addition to the path energy.
  For $S\ge11D/20$ this suffices, including $D=0$. Otherwise the two
  divisors lie in $[D-S,1/2]$ and $A+B\ge7/27$. The alternating list
  therefore qualifies, including the last transition to zero. With
  $x=S/D$, the combined coefficient is at least
  $x^2/3+2(1-x)^3/9$. I checked its minimum
  $(13-5\sqrt5)/18>1/10$ and the source's polynomial identity (3.8).
  Neither length nor a lower bound on $s(1-s)$ enters the estimate.
- **Lemma 6 and Proposition 2.** For $q,t>0$ the two arithmetic–geometric
  mean bounds have nonnegative multipliers since $z\le1/4$. Their separate
  optima need not coincide. At the endpoint $z=1/4$ the
  coefficient of $h(1-h)^4$ is $8125/2048<5$, so the binomial bound
  includes $h=0$. The zero-mass cases and a weighting on one edge give the
  claimed path maximum. Cutting at $A_k$ leaves the predecessor term
  $b_{k-1}c(A-a_k+D)$ inside the second cubic. The extra choice in the
  open link has weight zero. Thus (4.1) is an exact restriction. The
  remaining mass contributes at most $5^{-5}(1-a_k)^5$. Since the
  four-sets in the link are distinct, the deleted edges contribute at
  most $a_k(1-a_k)^4/24\le1/(24n)$.
- **Theorem 1 and Corollary 7.** Attaching single vertices to the growing
  host would fail. On the finite template the new factors give the exact
  maximum multiplier $5^5/r^r$ by splitting the old mass into five equal
  parts for the arithmetic–geometric mean bound. Rescaling an old
  maximizer attains it, with the identity for $r=5$. The base count
  $[(6n)^5+72n^2]M^5$ times $5^5(30nM)^{r-5}$ gives the claimed count at
  order $30nrM$. Choosing $n$ first keeps the excess $1/(108n^3)$ fixed.
  Class proportions count every induced transversal once, even when
  classes are missed. Every subgraph on $m>0$ vertices has fewer
  than $\gamma m^r<c_rm^r$ edges when $r^{-r}<\gamma<c_r$.

## Consequences and limits

The report correctly keeps the binomial correction
$R_m=r!\binom mr/m^r$ until choosing a single sufficiently large $m$
for each proposed jump gain. The host density excess is at least
$(r!/r^r)\epsilon$. The converse comparison uses exact subset averaging
and increasing thresholds, so there is no exchange of the fixed and
growing orders.

I checked the 1964 definitions and Theorem 1 (5) on pp. 183–185 at the
statement level. Its fixed-part upper bound is $o(N^r)$. The report's
independent tuple induction also suffices. The common last set retains
a positive proportion of prefixes and distinctness forces disjoint parts.
This proves the baseline and, by subset averaging, every jump below
$r!/r^r$. Hence this endpoint is the smallest non-jump for $r\ge5$.
The 1974 floors are absorbed by the strict output margin. For the 1990
sequence definition, rounding a maximizing vector fits the growing
classes and attains the limiting density $r!\lambda$. The report correctly
distinguishes the printed $n!$ from the assigned $r!$.

The optional variation at $r\ge6$ compares orders for fixed positive
top weights. Uniform dominance as a link weight vanishes would be
unjustified. The report's four-uniform example has excess
$D^2(1-32D)/256>0$ for $L>8$. Neither observation is needed for the
lift. The grade covers the written proof and assigned consequences only.
It certifies no formalization, archive identity, omitted passage, citation
priority or proof of the quantitative 1964 theorem. The unread 1971 and
2009 originals supply no missing step.
