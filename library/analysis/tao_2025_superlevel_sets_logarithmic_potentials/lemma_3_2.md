---
name: analysis/tao_2025_superlevel_sets_logarithmic_potentials/lemma_3_2
title: "Lemma 3.2 on the sign of the mean and positivity"
desc: |
  A probability on $[-1,1]$ has strictly positive logarithmic potential on
  the half-interval picked by the sign of its mean.
created: 2026-12-22T04:22:27Z
updated: 2026-12-22T04:22:27Z
---

***

## Statement

Let $\mu$ be a Borel probability on $[-1,1]$, $a=\int t\,d\mu(t)$
and $U_\mu(x)=-\int\log|x-t|\,d\mu(t)$. If $a\le0$ then $U_\mu>0$
on $(-1,0)$. If $a\ge0$ then $U_\mu>0$ on $(0,1)$. Both conclusions
apply for $a=0$.

**Source.** [[analysis/tao_2025_superlevel_sets_logarithmic_potentials/_index|Tao's 27 December 2025 note]],
§3, Lemma 3.2, p. 8. The note works with a variance-minimizing
extremizer. The lemma's proof gives the generality stated here.

**Read depth.** Proof verified for this application in the
[[../wiki/problems/analysis/E1038/claims/evidence/verify/whole_claim/report|review]]
of 22 December 2026 UTC.

## Proof and application

For $0<|x|<1$ and $ax\ge0$, use $|x-t|\le1-xt$ and Jensen's
inequality to get $-U_\mu(x)\le\log(1-ax)\le0$. Equality requires
$a=0$, support on $\{-1,1\}$ and constant distance to $x$ almost
everywhere. Equal weights at the endpoints cannot give constant
distance when $x\ne0$.

For the use of pp. 7–8 in
[[analysis/darvas_2026_solution_problem_erdos_herzog_piranian/theorem_1_1|Theorem 1.1]],
start with a finite atomic counterexample. Convexity of the kernel
in the source variable outside each positive component permits
replacement of its atoms by their barycenter without adding any
positive points outside it. Each nontrivial replacement reduces the
number of atoms. Each component must contain an atom by convexity
between atoms. Reflect to make the mean nonpositive and translate
the leftmost atom to $-1$. The mean stays nonpositive, so the
lemma applies again.

Two signs in the discussion after Lemma 3.2 need correction. An
atom at $-1$ gives positive potential immediately to its left.
If $r$ is the right endpoint of the component containing $-1$ and
$m$ its atom's mass, the distance estimate reads

$$
1\le\int|r-t|\,d\mu(t)
\le(1+r)m+(1-r)(1-m)=1-r+2rm.
$$

The lower bound follows from $U_\mu(r)=0$ by Jensen's inequality.
For $r>0$ this gives $m\ge1/2$. When $r=0$ the zero potential forces
support at the two endpoints and the mean gives the same inequality.
Hence $U_\mu(-\sqrt2)\ge0$ and the component starts at or to the
left of $-\sqrt2$.

**Bears on.** [[../wiki/problems/analysis/E1038/_index|Problem 1038]],
the transfer and the lower bound for the infimum.
