---
name: analysis/darvas_2026_solution_problem_erdos_herzog_piranian/theorem_1_1
title: "Theorem 1.1 on the infimum of real sublevel lengths"
desc: |
  The infimum of the real unit sublevel lengths is the distance between two
  contact points, approximately $1.834430475762662$.
created: 2026-12-22T04:23:06Z
updated: 2026-12-22T04:23:06Z
---

***

## Statement

Let $f(x)=\prod_{i=1}^n(x-t_i)$, with $n\ge1$ arbitrary and all
$t_i\in[-1,1]$, repetitions allowed. For any Borel probability
$\mu$ on $[-1,1]$ put $U_\mu(x)=-\int\log|x-t|\,d\mu(t)$.
With Lebesgue measure on the whole real line,

$$
\inf_f|\{x:|f(x)|<1\}|=\inf_\mu|\{x:U_\mu(x)>0\}|=D.
$$

A probability attaining this infimum is given in §7. No assertion
of uniqueness or of polynomial attainment or nonattainment is needed.

**Source.** [[analysis/darvas_2026_solution_problem_erdos_herzog_piranian/_index|Darvas, Peng and Tao]],
20 July 2026 edition, Theorem 1.1, p. 2, §§2–7 and Appendices A–C.
The constant is defined on pp. 22–24, Lemma A.1 and Definition A.2.

**Read depth.** Proof verified for the exact conclusion, including
the transfer and sharpness, with the local corrections below.
The [[../wiki/problems/analysis/E1038/claims/evidence/verify/whole_claim/report|independent review]]
and [[../wiki/problems/analysis/E1038/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 UTC include a separate numerical proof.

## Exact value

Choose $0<u<q<v<1$ in the box (A.9) with each of $q,u,v$ within
$10^{-30}$ of its respective center

$$
\begin{aligned}
q_0&=0.94985834582347031848349802544031979,\\
u_0&=0.89396612207545611611103128550805002,\\
v_0&=0.96455509699582140639698562612728156.
\end{aligned}
$$

Define

$$
\begin{aligned}
\Lambda(t)&=\log\frac{1+t}{1-t},&
p&=\frac{\log(2/(1-q^2))}{\Lambda(q)},\\
X_q(t)&=1-\frac{2(1-q^2)}{1-t^2},&
F(t)&=\Lambda(t)-p\log\frac{q+t}{|q-t|}.
\end{aligned}
$$

Put $r_*=X_q(u)$, $z_*=X_q(v)$ and

$$
C_*=\frac{r_*u\Lambda(u)-z_*v\Lambda(v)-(r_*-z_*)p\Lambda(q)}
{v\Lambda(v)-u\Lambda(u)}.
$$

Require the three contact equations

$$
F(u)=F(v)=0,\qquad
\frac{v(z_*+C_*)F'(v)}{X_q'(v)}
-\frac{u(r_*+C_*)F'(u)}{X_q'(u)}=0.
$$

Then $D=r_*-z_*$. Lemma A.1 gives a solution by varying $q$
along the two simple roots of $F$. Every such contact in the box
gives both a lower bound and an example of the same length, so
uniqueness of the triple is unnecessary. The independent calculation
checks opposite signs in the third equation at $q_0\pm10^{-31}$
and again at $q_0\pm10^{-35}$. The narrower interval gives

$$
1.834430475762661711090753635124783
< D <
1.834430475762661711090753635124789.
$$

The display on p. 2 should read $D\approx1.834430475762661711090753635125$
at 30 decimal places. Its ellipsis would give a false literal prefix.
The 30th decimal digit is 4. The shorter prefixes on p. 24 agree
with the bounds.

## Proof and qualifications

**Transfer.** The empirical root measure has $U_\mu=-\log|f|/n$.
In the other direction, Lemma 2.2 and Corollary 2.3 approximate
a probability by empirical measures with converging positive lengths.
Truncating the kernel above at $M$ costs at most $2e^{-M}$ in
$L^1([-2,2])$. To handle a zero plateau, first reflect to nonpositive
mean and mix in a small mass at $-1$. Almost all old zeros become
negative by the half-interval estimate and monotonicity outside
the support interval. Fubini gives a null zero set for almost every
mixing parameter. Approximate these measures in turn and take a
diagonal sequence.

**Lower bound.** Sections 3–6 normalize a finite atomic counterexample
and construct a dual probability $\lambda$ with $U_\lambda\ge0$ on
$[-1,1]$ but $\int U_\mu\,d\lambda<0$. This contradicts Lemma 2.4,
since adding a constant makes the kernel nonnegative on the product
of the supports and Tonelli gives symmetry. The review supplies the
following details.

- [[analysis/tao_2025_superlevel_sets_logarithmic_potentials/lemma_3_2|Terence Tao's Lemma 3.2]]
  and the component replacement on pp. 7–8 of his 27 December 2025
  note apply without a minimizing hypothesis. Repeat the positivity
  argument after translation. The mean-distance bound at the right
  endpoint $r$ has a plus sign before $2r\mu\{-1\}$, and the
  potential is positive just left of an atom at $-1$.
- In Lemma 3.2 of Darvas, Peng and Tao the malformed interval
  on p. 6 means $0\le b\le1.836+\ell$, as after (3.2). The final
  inclusion on p. 7 concerns $E_\mu$, the positive set of the
  original normalized measure. The three-atom comparison forces
  its distinguished component to start at $\ell\le-1.708$.
- Merge touching holes before using the products in §4. At a
  charged right endpoint $\beta$, reflection and openness give
  $U_\mu(\beta)\le0$. An atom strictly to the left of $\ell$
  gives the strict inequality in the dual integral. In (5.7)
  the integration variable $s$ belongs to the right-hand integral.
- The strict inequalities $r>0$ and $\beta>1$ on p. 16 do not
  follow from (6.1). The sign estimates cover $r=0$ and $h=0$,
  where $h=2(\beta-1)$. The two compressions work with the same
  choice of $C$.
- The symbolic verifiers alone do not justify holomorphic branches.
  For (B.8) the review uses $\log(-Y)$ with $-Y$ in the upper
  half-plane to fix the constant at infinity. It derives (B.6)
  and differentiates the contact identity along $C_0$ at fixed
  $q,D$ for Lemma B.1.

**Sharpness.** For $\alpha=2q^2-1$ the measure in §7 has mass $p$
at $-1$ and density

$$
\frac{s+1-2pq}{\pi(s+1)\sqrt{(s-\alpha)(1-s)}}
$$

on $(\alpha,1)$, zero elsewhere. Its potential vanishes on
$[\alpha,1]$ and is positive precisely on $(z_*,r_*)$, including
the atom. The interval has length $D$.

**Calculations.** The
[[../wiki/problems/analysis/E1038/claims/evidence/verify/whole_claim/_index|independent interval proof]]
uses scaled integers and integer square roots to check Appendix A,
the three-atom estimate in Lemma 3.2 and all seven endpoint
inequalities in Lemma 6.1. The analytic and algebraic steps are in
the review. The authors' programs were inspected without execution.

**Bears on.** [[../wiki/problems/analysis/E1038/_index|Problem 1038]],
the infimum over all positive degrees.
