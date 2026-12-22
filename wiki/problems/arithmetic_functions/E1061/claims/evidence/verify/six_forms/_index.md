---
name: problems/arithmetic_functions/E1061/claims/evidence/verify/six_forms
desc: |
  Focused review of the uniform prime estimate and its use on one
  retained plane in Li's construction.
created: 2026-12-22T04:46:47Z
updated: 2026-12-22T04:46:47Z
---

# problems/arithmetic_functions/E1061/claims/evidence/verify/six_forms

[[problems/arithmetic_functions/E1061/claims/evidence/verify/_index|..]]

[[problems/arithmetic_functions/E1061/claims/evidence/verify/six_forms/grade|grade]]: PASS for the focused review of the six-form estimate with integral offsets
and its application on one retained plane.

[[problems/arithmetic_functions/E1061/claims/evidence/verify/six_forms/report|report]]: Independent review of the six-form estimate from two external theorems
and of its use on one retained plane.

***

The [review](report.md) of 22 December 2026 UTC found
**refutation-failed** under the two stated literature inputs.
The distinct [grader](grade.md) gave **PASS** for that implication
and the transfer to one retained plane. Both independent mathematical
readers (GPT-6) worked in separate fresh contexts. The grader found
no excluded exposure. The grade confers no tier.

The [six-form reconstruction](../../assets/whole_claim/six_forms.md),
lines 1–526, was frozen at 04:07:09 UTC. The [source record](../_index.md)
identifies the [extraction](../../assets/whole_claim/subject.md),
the [literature supplement](../../assets/whole_claim/literature.md)
and the editions and corrections supplied. The two theorem statements
and their applications were checked. The focused review assumes the
inverse theorem at $s=4$ and Möbius orthogonality for linear orbits.
It supplies no independent proof of those inputs.

**Integral offsets.** In the divisor estimate of step 1, every
$L_i$ in $y_i=b_i+D L_i(z)$ takes integer values on the integer
lattice, including its constant term. Thus $y_i\equiv b_i\bmod D$
and $(b_i,D)=1$. Integral slopes alone would permit $b=1$ and
$L(z)=z-1/D$, giving $y=Dz$. The focused readers checked the stronger
condition at every use, including cyclic wraps. The offset $a$ in
(2) is integral and need not lie in $[D]$.

The relative error in (1) is uniform in the forms and body for fixed
$A,B,L,c$. The focused review assumes the plane satisfies Li's
Definition 5.4. It checks the number of points with six distinct
prime coordinates on that plane.
The [whole-proof review](../whole_claim/_index.md) covers the sieve,
the count over planes and the conclusion for Problem 1061.

Filing added metadata and separators, wrapped prose, used the shared
input names and linked the preprint and the adjacent report. The
input lists refer to the supplied files by role or short filename.
The grade's description of its snapshot omits local handling language.
The checks, scope and verdicts are unchanged.
