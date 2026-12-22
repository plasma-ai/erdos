---
name: problems/primes/E1201/claims/evidence/verify/whole_claim/grade
title: "Problem 1201 — Grade of the written refutation review"
desc: |
  Grade for Problem 1201. The conclusion concerns lower density. The deduction
  uses the stated uniform short-interval theorem and Mertens’ theorem.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 1201 — Grade of the written refutation review

***

**PASS**. I sustain **refutation-failed** in `report.md` for the full
implication from the two premises in `subject.md` to the upper-density
limit and the affirmative answer to the modified question. The grade
assumes the stated reciprocal-prime estimate and uniform short-interval
theorem. Their source texts and proofs remain unchecked.

## Record and independence

I graded the report on 2026-12-22 at 01:00:53 UTC as an independent
mathematical grader (GPT-6). The subject was frozen at 00:54:37 UTC and
examined by the independent reviewer (GPT-6) at 00:55:19 UTC that day.
I worked in a fresh context, separate from both authorship and review.
My permitted and actual reading comprised `verification.md`, `subject.md`
and `report.md` for Problems 956 and 1201. Only the Problem 1201 files
supply evidence here. The reviewer reports reading only the two subjects
and review rules in isolation. I find no excluded exposure or dependence
between the two arguments.

## Grounds for the grade

The report preserves the quantifiers, strict threshold and inclusive
product in lines 5–22. It addresses all ten checklist items and independently
rederives the three steps below. The strongest attack tests whether a
varying multiplicative function could escape a theorem for fixed functions.
That objection would matter if the starting scale depended on the function.
The supplied theorem quantifies over the full range with absolute constants.

- **Long average.** Reducing the exponent parameter to
  $0<e\le\epsilon$ with $e<1/2$ enlarges the bad set, even for
  $\epsilon\ge1$. With $\beta=1-e/2$ and $b=1-e/4$, two distinct primes
  above $X^\beta$ have product greater than $2X$ eventually. The primes
  up to $X^b$ in this range therefore give distinct zeros of $f_X$.
  Counting inclusive multiples costs $O(X^{b-1})$ after division by $X$.
  Mertens' formula gives the positive deficit $d=\log(b/\beta)$.
- **Exceptional starts.** The real indicator $f_X$ is completely
  multiplicative on all positive integers. The threshold uses the start
  $n$, so $(2X)^{1-e}<X^\beta$ forces every term of a bad block to
  have indicator one, even past $2X$. Its normalized sum is $1+1/h$.
  For $\delta=d/4$ and all sufficiently large fixed integers $h$, the
  supplied theorem bounds every nonexceptional mean by
  $1-d/2+o_X(1)<1$. This proves the necessary containment in each block.
- **Density.** With $J$ fixed, all $J$ scales eventually exceed $h$.
  Their weights sum to $1-2^{-J}$. Double-counting endpoints only
  enlarges the upper bound. The untouched tail costs at most $2^{-J}$,
  even if every start there is bad. Taking the upper limit in $N$ and
  then letting $J$ grow gives
  $\overline d(B_{h+1})\le C(\log h)^{1/3}/(\delta^2 h^{\delta/25})$.
  The bound tends to zero through all integer lengths. Complementation
  gives lower density at least $1-\eta$ for one fixed $k=h$.

No common exceptional set, numerical experiment, native claim or prior
verdict is needed. The report establishes no natural density for a fixed
length. The assumptions in lines 28–56 remain explicit, so this grade
does not certify an unconditional source reconstruction. No repository
location for a retained subject was supplied. This grade concerns the
dated written extracts alone and makes no separate claim about archival
coverage or a native tier.
