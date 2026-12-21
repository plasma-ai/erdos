---
name: analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/theorem_1_1
title: Theorem 1.1
desc: |
  Claims the maximum-term constant $B=1/A_*$ with
  $1.70917142<A_*<1.70917143$, where a system of three equations
  determines $A_*$ and a He–Tang series attains $B$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Statement.** In
[[analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/_index|Howe, Huffman, Kohlmeyer and Kruer, v1]],
Theorem 1.1 on p. 1 concerns $B=\sup_f Q(f)^{-1}$ over transcendental
entire functions $f(z)=\sum_{n\ge0}a_nz^n$, where

$$
Q(f)=\limsup_{r\to\infty}
\frac{\max_{|z|=r}|f(z)|}{\max_{n\ge0}|a_n|r^n}.
$$

Taking $1/\infty=0$, the reciprocal is the liminf in
[[../wiki/problems/analysis/E0513/_index|Problem 513]].

Put $T_n=n(n+1)/2$, $e(t)=(t^2-1+2it)/(1+t^2)$, $S_0=1$,
$S_1(y)=4y-3$ and $S_{n+1}(y)=(4y-2)S_n(y)-S_{n-1}(y)$ for $n\ge1$.
Write

$$
R(q,t,y)=4y\left|\sum_{n\ge0}(qe(t))^{T_n}S_n(y)\right|^2.
$$

The authors claim the system (1.1)

$$
\begin{aligned}
R_y(q,t,y)&=0,\\
R(q,t,1)&=R(q,t,y),\\
R_q(q,t,1)R_t(q,t,y)&=R_t(q,t,1)R_q(q,t,y)
\end{aligned}
$$

has a unique solution $(q_*,t_*,y_*)$ in the box (1.2)

$$
[0.28010,0.28040]\times[0.43450,0.43472]\times[0.633,0.643].
$$

For $A_*=\sqrt{R(q_*,t_*,1)}$ they claim $1.70917142<A_*<1.70917143$,
$B=1/A_*$ and attainment by the function defined on p. 2,

$$
f_{q_*,e(t_*)}(z)=\sum_{n\ge0}q_*^{T_n}e(t_*)^{n(n-1)/2}z^n.
$$

**Proof pointer.** Sections 2–4 use the
[[analysis/he_2026_generalizing_clunie_hayman_construction_erdos_maximum/theorem_2_8|He–Tang scaling formula]]
with $K=1/q$. The two active maxima of $R$ have the same height at
the optimum. Section 5 supposes $Q(f)<A_*$ and examines transitions
between maximizing indices. Comparisons from §§6–12 would force their
gaps eventually to be constant or strictly increasing and contradict
the strict bound in either case. The exclusion of a strict local peak
uses the classification on p. 15 for which
[[analysis/chaudhary_2026_erdos_513_corrected_proof_lean_formalization/sharp_maximum_term_theorem|Chaudhary gives a correction]].

**Read status.** Claims checked against pp. 1–2 and the relevant passage
of §9.2. The reduction was read, without checking the comparisons or the
proof of the theorem.
