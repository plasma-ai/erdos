---
name: distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/evidence/verify/statement_fidelity/grade
title: "Problem 662 — grade of the threshold statement review"
desc: |
  Grade for Problem 662. The target disproves the closed threshold bound for
  average degree. The review derives the other pair-count formulations. The
  final question needs a separate argument.
created: 2026-12-22T00:57:28Z
updated: 2026-12-22T00:57:28Z
---

# Problem 662 — grade of the threshold statement review

***

**PASS** — The **refutation-failed** verdict in `report.md` is supported for
the result Statement and the four readings in the Claim. The formal type
directly covers the closed threshold and average degree. The report supplies
valid deductions for the other three readings. Coverage of the printed
Statement is partial.

## Subject and independence

The independent mathematical grader (GPT-6) examined the report on
2026-12-22 at 00:53 UTC in a fresh, isolated context, with no role in
authorship or review. The subject frozen at 00:48 UTC that day is
`Erdos662.not_globalThresholdConjecture` and its five local definitions in
`Challenge.lean`, registry PALOMAR-2026-10-17-000002-v1, compared with both
Statements and the Claim in `subject.md`. The report is dated 00:50 UTC.

The permitted and actual read set was `verification.md`, `subject.md`,
`Challenge.lean` and `report.md` for each of Problems 662, 738 and 1111.
The three assessments concern separate propositions. No proof, prior grade,
outside source or private mathematical communication was used. The independent
statement reviewer (GPT-6) records a fresh context, no authorship, the
unchanged extracts and the same read set excluding the reports. The challenge
comment flags a discrepancy in the printed examples. It is part of the frozen
input, and the review tests the discrepancy by direct enumeration. I find no
material breach of independence.

## Checks on the verdict

- **Quantifiers and model.** Negating the cutoff assertion classically fixes
  one real $t\ge1$ before any natural cutoff $N$. Each $N$ admits a finite
  index type of size $n\ge N$ and a separated map whose directed count
  $D_t$ exceeds $nF(t)$. Taking indices in $\mathrm{Fin}\,n$ represents
  every configuration. The coordinate square root gives distance zero for
  coincident images, so separation prevents repetition. Neither zero nor
  one point can give strict excess. The negation needs unbounded sizes,
  with no obligation to realize every size.
- **Lattice convention.** The two unit basis vectors at angle $60^\circ$
  give $Q=a^2+ab+b^2$. The bound $2Q\ge a^2+b^2$ makes the subtype finite.
  Positive values are integral and the minimum is one. As a separate check,
  symmetry reduces $0<Q\le9$ to the sector $a\ge b\ge0$. Its representatives
  are $(1,0),(1,1),(2,0),(2,1),(3,0)$. Only $(2,1)$ is interior, giving
  twelve vectors, with six for each boundary representative. Thus the
  closed counts at $1,\sqrt3,2,3$ are $6,12,18,36$. The printed third
  example cannot define the same count as the result page.
- **Units and strictness.** The product filter excludes the diagonal and
  retains both orientations. Hence $D_t/n$ is the mean degree and the
  unordered total $D_t/2>nF(t)/2\ge F(t)$. Dividing the unordered total
  by $n$ would change the comparison. A unit segment loses its only edge
  when the cutoff at one becomes strict. The report correctly changes
  radius once for all $N$. Taking
  $s^2=(t^2+\lfloor t^2\rfloor+1)/2$ and $s>0$ gives $s>t$ with no new
  integral squared norms, so $F_{<}(s)=F(s)=F(t)$ and $D_{<s}\ge D_t$.
  This argument also covers a lattice shell exactly at $t$.

Rejecting the upper bound settles the proposed bound with its equality
qualification. Equality classification, distinct numerical lengths and a
radius below $\sqrt3$ receive no such conclusion from the type. The report's
separate line example is valid for $0<\epsilon<\sqrt3-1$. Its $n-1$ unit
gaps give mean degree at least one for $n\ge2$ and at least one distinct
length. The report keeps this observation separate.

## Limits

The report meets the focused statement-review requirements. The deductions
assume the target for purposes of comparison and use standard classical and
finite-cardinality conventions. No independent theorem, computation or
dependency standing is required. This grade makes no finding on the proof,
build, replay or acceptance tier.
