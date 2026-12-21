---
name: discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_66_gpt_6_3_astra
title: GPT-6.3 Astra on Problem 66 with limit one
desc: |
  A Lean submission in Epoch AI's GPT-6.3 Astra evaluation claims a set
  whose ordered count of representations as a sum of two terms is
  asymptotic to $\log n$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Epoch AI,
[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/_index|LeanOpenProblems-results]],
[GPT-6.3 Astra, Problem 66](https://github.com/epoch-research/LeanOpenProblems-results/tree/92d87bf2d98fbdde7027ff6ad7e0bdaddcd1a4fb/runs/erdos-gpt-6.3-astra_max-01a269b4-94cd-723a-b0c3-a95c32da48f7/Erdos66.erdos_66),
merged 15 December 2026. The README and `info.json` identify the model.
`Submission/Spec.lean` names no author. The repository root and README
give no license (read 2026-12-20).

**Statement.** `Erdos66.erdos_66` in `Submission/Spec.lean` states the
existence of a set $A\subseteq\mathbb N$ and a real $c\ne0$ such that
`sumRep`, the ordered convolution count, satisfies

$$
\frac{\#\{(a,b)\in A^2:a+b=n\}}{\log n}\longrightarrow c.
$$

The proof takes $c=1$. A separate declaration for the disproof after
this theorem has a `sorry`.

**Proof pointer.** In `Submission/Construction.lean`, `finite_blocks`
combines `Book.one_block` with a schedule of thresholds to obtain
simultaneous estimates up to each finite cutoff. This supplies the premise
`FiniteBlocks` of `of_finite_blocks` in `Submission/Limit.lean`. The latter
takes an ultrafilter limit of the finite choices. Each block allows only
finitely many choices and each estimate depends on finitely many blocks,
so the estimates pass to one set. The proof then adds the errors from two
neighboring levels to a reference term with normalized limit one.

**Read status.** Claims checked on 2026-12-20. The block condition in
`BlockTarget.lean`, its application in `Construction.lean`, the ultrafilter
step and final deduction in `Limit.lean`, the theorem in `Spec.lean` and
the end of Epoch's checker log were read. The block estimates were not
verified. Nothing was built or replayed here.

**Bears on.**

- [[../wiki/problems/additive_bases/E0066/_index|Problem 66]] asks for a
  nonzero limit through all integers.
