---
name: additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/theorem_1_1
title: "Theorem 1.1 on the modular boundary and the three alternatives"
desc: |
  Proposed criterion for equality of ordinary sumset densities using
  modular supports, parallel circle intervals and two tests on
  exceptional sums.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T15:17:49Z
---

***

**Source.** Howe, Huffman, Kohlmeyer and Kruer,
[[additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/_index|Hexagon 2611.00773v1]],
Theorem 1.1 and Sections 2–3, pp. 1–2, with the
[periodic form](https://github.com/Ghuffy1/erdos-335/blob/29e64ce67b4999f76657bb4b51e306076f59e689/paper/notes/FULL_CANDIDATE_PERIODIC_FORM_20261111T0010Z.md)
of the proof notes. The Lean target is
`Erdos335.Proposed.full_periodic_classification` in
`Erdos335/FullPeriodicClassification.lean`.

**Statement.** For sets $A,B$ of positive integers of positive natural
densities let $s=d(A)+d(B)$. Write $R_q(X)$ for all residues $X$ meets
modulo $q$ and put

$$
\gamma=\inf_{q\ge1}|R_q(A)+R_q(B)|/q.
$$

Write $X\sim Y$ for symmetric difference of density zero. Then $A+B$
has natural density $s$ if and only if $\gamma=s$, or $s<\gamma$
and at least one of the alternatives below holds.

For alternatives 1 and 3 take some $h\ge1$, $S=R_h(A)$, $T=R_h(B)$ and
$i\in S$, $j\in T$ such that $|S+T|=|S|+|T|-1$ and $i+j$ has just one
representation in $S+T$. Sections are sets of indices $k\ge0$ with
$hk+r\in X$, where $0\le r<h$. Every occupied section other than $A$'s
$i$-section and $B$'s $j$-section has density one.

1. Each distinguished section lies inside, and is equivalent under $\sim$
   to, the preimage of a closed arc under $k\mapsto k\theta\bmod1$ for the
   same irrational $\theta$. Both lengths are positive and sum to less
   than one.
2. For some $q\ge1$ and nonempty residue sets $S,T$ modulo $q$, let
   $P_q(S)$ denote the positive integers in the classes $S$. Then
   $A\sim P_q(S)$ and $B\sim P_q(T)$. The set
   $W=(R_q(A)+T)\cup(S+R_q(B))$ has size $|S|+|T|$. In each residue outside
   $W$ the section of $(A\setminus P_q(S))+(B\setminus P_q(T))$ has
   density zero.
3. In either order the distinguished sections are a nonempty set $U$ of
   density zero and a set $V$ of density strictly between zero and one.
   A singleton $U$ suffices. Otherwise put $D=U-\min U$, $g=\gcd D$.
   Require $V+g\sim V$ and, if $U$ is infinite, density zero of
   $((D/g)+V_r)\setminus V_r$ for each section $V_r$ of $V$ modulo $g$.

**Exact tests.** The density conditions on exceptional sums in 2
and 3 are the packing tests of (3.3). Retain every point, including
initial exceptions. Write the two source sections as unions of maximal
consecutive runs. Allow singletons and infinite right endpoints.
For runs $[a,b]$ and $[c,d]$ the sums give the entire interval

$$
[a+c+\kappa,b+d+\kappa].
$$

- In 2, for each $w\notin W$ use all pairs of sections with
  $r\notin S$, $t\notin T$, $r+t\equiv w\bmod q$. The representatives
  lie in $[0,q-1]$ and $\kappa=\lfloor(r+t)/q\rfloor$.
- In 3 with $U$ infinite, use $D/g$ and $V_r$ with $\kappa=0$.
  Intersect each result with the complementary runs of $V_r$.

Clip to the first $N$ indices in the output section. The greatest total
number of points in a disjoint subfamily must be $o(N)$ for each
residue tested. Picking a longest remaining interval and discarding all
that meet it covers at most three times its own length at each step.
Thus the packing size lies between one third and all of the union size.

## Proof

Actual supports give $R_q(A+B)=R_q(A)+R_q(B)$. Upper density is at most
$\gamma$. A lower density below $s$ would force ultimate periodicity
by Kneser's theorem. For a periodic tail one can refine the period
arbitrarily to make the contribution of finitely many exceptions
negligible. The infimum then equals the density. This proves the
boundary case. If $\gamma<s$, the upper bound alone rules out equality.

Assume $d(A+B)=s<\gamma$. The necessity argument uses the cyclic
estimates and arc conclusion of Ackelsberg and Richter described below.
Put $\Delta=\gamma-s$ and
$\delta_E=\inf_q|R_q(E)|/q-d(E)$ for $E=A,B$.

- If both gaps exceed $\Delta$, the two orientations of the cyclic
  estimates and Griesmer's inverse theorem for Loeb measure give two
  distinguished positive sections meeting every progression. After
  rescaling, Theorem 1.4 of Ackelsberg and Richter applies with $h=1$
  in that theorem. It yields the literal arc containment in 1.
- If one gap vanishes, the corresponding limiting residue counts
  have densities zero or one in the profinite model. The compact
  inverse theorem applied after adjoining a circle coordinate forces
  a summand periodic up to density zero.
- Otherwise $0<\min(\delta_A,\delta_B)\le\Delta$. Local periodic
  patterns come from a finite list. The proof compares counts at
  different times on the scale of a prefix. A pattern occurring on
  a set of positive measure persists almost everywhere on a tail by
  addition and convolution. Small changes between successive prefix
  counts then give one fixed periodic pattern for one summand in
  ordinary density.

For a periodic summand up to density zero, fixed translates supply a
lower bound for the output in each residue. If their total reaches
$s$, both summands are periodic up to density zero and only sums
outside $W$ remain to test. Otherwise one sparsely occupied section
and its partner account for the remaining mass. The extra indices are
$(D+V)\setminus V$ after translation. For finite $D$ with more than
one element, invariance up to density zero by each shift in $D$ is
equivalent to invariance by $g$. An infinite union also needs the
test in 3. Conversely the filled classes and these tests give density
$s$ in 2 and 3. In 1 interval addition bounds the distinguished sum
above by the sum of the arc lengths. Equidistribution gives infinitely
many terms of each distinguished section in every progression, even
after the omissions. A lower deficit would force a periodic tail of
density below one, which misses a class on some refinement.

## Scope of verification

**Read status.** Proof verified on 22 December 2026 for the case
$\gamma=s$, the exclusion of equality when $\gamma<s$, sufficiency
and both packing tests. For necessity when $\gamma>s$, the
[independent scale proof](evidence/verify/scale_theorem/review.md)
replaces the construction at (8.14) of arXiv:2604.12864v1.
Its [grade](evidence/verify/scale_theorem/grade.md) confirms the
full statement of Theorem 8.7 and checks its application.
The [review](evidence/verify/whole_claim/review.md) and
[grade](evidence/verify/whole_claim/grade.md) check both directions
and both tests at the reading depth in the
[source record](evidence/verify/whole_claim/_index.md)
and exclude formal verification. Necessity still depends on two
statements from Ackelsberg and Richter whose applications were checked
here. Independent proofs of the following special cases would suffice.

- **Cyclic estimates.** Theorem 9.1, I–III, is needed in both orders
  $(X,Y)$ of $(A,B)$. At the chosen good scales $(N_k,H_k)$ fix
  $Y_k=Y\cap[1,H_k]$ before choosing starts. For all but $o(N_k)$
  starts $N_{k-1}<n\le N_k$, take $H_k\le Q_n\le(1+o(1))H_k$ with
  every fixed modulus eventually dividing $Q_n$. After removing
  $o(Q_n)$ points each from $(X-n)\cap[0,Q_n)$ and $Y_k$, all but
  $o(Q_n)$ of their sums modulo $Q_n$ must lie in
  $(X+Y_k-n)\cap[0,Q_n)$. The deduction in §9.5 assumes Theorem 9.9.
  One point to check in Corollary 9.8 is the shift by $-m$ in the
  structured average after (9.4). Setting $r=n-m$ leaves the modulus
  $Q_{r+m}$, whereas (9.3) controls the window starting at $r$ with
  modulus $Q_r$.
- **Arc containment.** The rescaled distinguished sections $X,Y$ in
  the positive case meet every progression beyond every initial cutoff
  and satisfy $d(X+Y)=d(X)+d(Y)<1$. In Theorem 1.4 the progressions
  force $h=1$, and $d(Y)>0$ excludes the zero-density branch. The
  required conclusion is containment of both entire sections in
  parallel arc preimages, with omissions of density zero.
  In Proposition 13.2 the scale changes to $(\mathbf N',\mathbf N)$.
  It remains to check why the decomposition from Theorem 10.1 at this
  scale has the irrational limiting frequency used to make term
  $[1]$ vanish, or to justify that estimate another way.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0335/_index|Problem 335]]
  for arbitrary positive-density pairs.
