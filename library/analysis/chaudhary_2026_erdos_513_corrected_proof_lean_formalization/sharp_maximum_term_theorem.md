---
name: analysis/chaudhary_2026_erdos_513_corrected_proof_lean_formalization/sharp_maximum_term_theorem
title: Erdos513.sharpMaximumTermTheorem
desc: |
  States in Lean the exact maximum-term constant and attainment by the
  He–Tang function at the unique solution in the specified box. The proof
  assigns the same-sign $(1,2)$ residue relation to the sparse case.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Statement.** In
[[analysis/chaudhary_2026_erdos_513_corrected_proof_lean_formalization/_index|Chaudhary's development]],
`lean/Erdos513/SharpMaximumTerm.lean` asserts
`Target.SharpMaximumTermTheorem` without hypotheses. In the notation of
[[analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/theorem_1_1|Theorem 1.1]],
the three equations (1.1) have exactly one solution $(q,t,y)$ in (1.2).
With $A=\sqrt{R(q,t,1)}$, one has $1.70917142<A<1.70917143$ and

$$
\sup_f\liminf_{r\to\infty}\frac{\mu(r,f)}{M(r,f)}
=\liminf_{r\to\infty}
\frac{\mu(r,f_{q,e(t)})}{M(r,f_{q,e(t)})}=\frac1A.
$$

Here $f$ ranges over the transcendental entire functions, including the
displayed He–Tang series. In `Tomar/Statement.lean`, `Mt51a.B` uses
the Taylor coefficients $f^{(n)}(0)/n!$ for the maximum term $\mu$ and
the supremum of $|f|$ on the radius-$r$ circle for $M$. This is the
constant in [[../wiki/problems/analysis/E0513/_index|Problem 513]].
The equations and box are in `Target.lean`, the series in `Theta.lean`.

**Proof pointer.** The declaration applies
`FinalAssembly.sharp_of_peakExclusion` to `peakExclusion`.
The
[correction](https://github.com/sahil280114/erdos513-sharp-constant/blob/9731b5a69705c3dc9f34ff6f22ca91b32f8de18d/correction/CORRECTION.md)
concerns the exclusion of strict peaks. In §9.2 of the original paper,
$u+2v=0$ modulo $E$ need not give an arithmetic progression. For
$(E,u,v)=(13,1,6)$ no member of $\{0,1,6\}$ is the midpoint of the others.
The map $r\mapsto v-r$ sends $\{0,u,v\}$ to $\{0,v,3v\}$, so Chaudhary
applies the sparse estimate instead.

**Read status.** Claims checked against the named Lean files and the
correction. Neither the imported proofs nor the certificates were checked
or replayed here.
