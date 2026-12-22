---
name: problems/diophantine_problems/E0137/claims/evidence/verify/spectral_estimates/report
title: "Problem 137 · Adversarial review of the spectral estimates"
desc: |
  Focused review of An's use of spectral inequalities in the written argument
  and of a separate comparison in the companion manuscript.
created: 2026-12-22T05:52:07Z
updated: 2026-12-22T05:52:07Z
---

# Problem 137 · Adversarial review of the spectral estimates

***

## Subject and independence

- **Reviewer** — independent mathematical reviewer, GPT-6, fresh isolated
  assignment. I did not write, develop or use the argument before this
  examination. I received the charge and the frozen materials alone. No sibling
  report, advocacy, private research narrative, outside lookup or excluded
  communication entered this review. I read the frozen copies and left them
  unchanged.
- **Time** — examination on 22 December 2026 UTC, completed at 05:41 UTC. The
  private freeze is 05:22:39 UTC that day, with the local statement frozen at
  04:52:30 UTC.
- **Local subject** — the Statement in
  `wiki/problems/diophantine_problems/E0137/_index.md` and the Claim in
  `wiki/problems/diophantine_problems/E0137/claims/2026_12_15_an.md`, as
  extracted. The target is the exclusion of a powerful product for every
  integer start $a\ge1$ and length $k\ge3$. Equivalently some prime has
  valuation exactly one in the *whole* product. Every positive prime valuation
  of a powerful integer is at least two. The integer 1 qualifies by vacuity.
  This review concerns the spectral premises and the bounds obtained from them.
  It does not decide the whole target, the classical reductions or the
  subsequent searches.
- **Evidence** — the mathematical checks and witnesses below. No native
  L-claim, batch dependency, empirical premise, computation run or proof
  replay. I treated all third-party code and links as text. The source-owned
  results and the additional premises of the conditional conclusions are
  identified below. No assessment here assigns standing or grades this report.

### Allowed and actual reading

Only the frozen packet specified by `subject.md` and the supplied
`verification.md` was allowed. I used both, in particular the review contract,
checklist, exact-subject and source-boundary rules. Source locators below refer
to the editions specified there. Page numbers are printed numbers. I read
relevant portions by text extraction, with selective searches for references.
The ranges indicate where I inspected the arguments. My independent proof
coverage is narrower.

- X. An, *Powerful products of consecutive integers*, 15 December 2026,
  `Erdos-137.pdf` (`137.pdf`), pp. 1–9, principally pp. 2–5, 7–9. Brown,
  arXiv:2303.05395v1 (`sylv1.pdf`), statement on pp. 1–2 for context only.
- OpenAI,
  `preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf`
  (`height.pdf`, H), pp. 1–14, (5.2) and Theorem 5.1 on pp. 38–40, §6.2 on pp.
  73–74, Theorem 6.8 on pp. 81–82, §§6.6, 6.8 on pp. 90–92 and 97–98, Theorem
  7.4 on pp. 105–106, §§8–10 on pp. 143–202, and the relevant references. I
  concentrated on the passage from the volume comparison to the two height
  theorems, on their local interpretation and on the application's hypotheses.
- OpenAI,
  `preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf`
  (`gaps.pdf`, G), pp. 7–12, (3.3)–(3.4) on pp. 14–15, Theorem 6.6 on pp.
  44–46, §§6.3 and 6.6 on pp. 51–53 and 59–61, pp. 159–168 with particular
  attention to §§15.2–15.4. I did not use its progression bounds or its search.
- OpenAI,
  `preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf`
  (`simultaneous/paper.pdf`, S), pp. 1–4, 10–12.
  `preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf`
  (`adelic/paper.pdf`, A), §§A1–A9, chiefly pp. 5–25.
  `preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf`
  (`tensor/paper.pdf`, T), selected introductory and statement passages, pp.
  8–10, 16, 92–96. A and T are dated 9 December in the papers.
- In the separate alternative I read the full supplied
  `lean/OAI/NumberTheory/Beal/{Spectral,SpectralBound/Inequality,Band,Jets}.lean`
  and `lean/OAI/NumberTheory/Transcendence/Arith/Place/FixedEmbedding.lean`
  extracts and An's `Lean/src/{Application,UpRoute}.lean` extracts. The packet
  uses `secondary/` and the corresponding basenames with `.txt` appended. An's
  17 December `Lean/Erdos-137-Lean.tex` (`secondary/companion.tex.txt`) was
  read at the statement and §2 input, §3 from the maximal valuations through
  the analytic table tests, §§4–6 and relevant index entries. The index and
  cross-references identify obligations. They do not supply the omitted
  modules.

## Findings at the boundary of this review

| Question | Verdict and scope |
|---|---|
| Written triple and long-block spectral comparisons, assuming the identified H theorems | **refutation-failed** for the deductions to (1)–(3) and (6). The triple estimate includes the unrestricted simple-prime terms and the extra gain for powers of exponent at least three. |
| Reliability of H as a source | The exact two external theorem statements support these applications. I found no mathematical refutation in the parts inspected. The full source proofs, including the underlying tensor results, are **partially verified** here. This is ordinary reliance on specified preprint theorems. |
| Companion long-block spectral comparison, assuming the indicated formal premise with the normalized place weights | **refutation-failed** for this conditional comparison. It supplies the analytic inequality for the companion's parameters at every length from 13 on under its strict stability condition. |
| Claim that the supplied formal spectral premise by itself gives the companion's short-block proof | **proof defective; statement unresolved** for that proposed derivation. The companion actually invokes separate results. I did not find a disproof of its height bound or a contradiction in the formal theorem. |
| Independent verification of the companion's construction of simultaneous trials | **Unresolved** from the extracts. Key estimates and even some predicates in the formal implication are absent. I cannot independently judge the omitted construction. The same restricted numerical bound also follows by the written route with H as a premise. |

## I. Written route

### Restatement and premises

Use natural logarithms, $\nu_v(p)=\log p$,
$n_v=[E_v:\mathbb Q_p]/[E:\mathbb Q]$, so the weights over a prime sum to one.
Write $dR=du/u^2$, $dB=du/u$. For a positive integer $m$, let $P(m)$ be the
product of its primes of valuation one and $P_5(m)$ omit 2 and 3. The following
are the actual bounds under review.

1. For **every** integer $N\ge 2^{44}$ with $H_N=\log N$ and
   $\log P(N)\le .3H_N$, put $m_p=v_p(N)$, $r_p=v_p(N^2-1)$ and
   $J_N=\sum_{p>3,\,m_p\ge3}m_p\log p$. With the constants below, the asserted
   estimate is

$$
A_0 H_N+(Z-Y)J_N\le K+L_2\log2+L_3\log3
+Y\log P_5(N)+(D/2)\log P_5(N^2-1).
$$

   Here $A_0=Y-1/6$ is An's $A$. For $p=2,3$, $L_p$ is $D\Delta_p,Y+D/2,Y$ for
   $m_p=0,1,\ge2$, respectively. For every $N\ge2$ the weaker bound (3) drops
   the extra term, uses all simple primes, and replaces the three constant
   terms by $51 A_0\log2$, with strict inequality. No restricted triple
   assumption enters (2). This distinction matters for the original treatment
   of lengths 13–17.
2. For every powerful interval of length $k=m+1\ge18$, right endpoint
   $X=a+m>k^2$ and $H_X=\log X$, assign each prime to any one maximum of
   $v_p(X-i)$ among $0\le i\le m$. Let $A_i$ total $c_p=e_p\log p$ for assigned
   maxima $e_p\ge2$. Put $W=1+\log(m!)+\sum_{p\le m}\log p$, $q=1/(4\sqrt m)$,
   $r=m/4$, $\ell=1-q$. Whenever $kH_X-W\ge 2H_X$ and $2q(kH_X-W)\ge2$, the
   claimed comparison is

$$
H_X\sum_i b_i-b_*W\le\sum_i b_i A_i\le
2\ell(H_X-\tfrac12\log r)-2.415\ell+q(1+\log(1/q))
+2\sum_{p^j<1/q,\ j\ge1}(\log p)(p^{-j}-q).
$$

   The $b_i,b_*$ are derived below. No premise fixes unique maxima. The
   reduction to $X>k^2$ is separate.

Both use the following precise interfaces, with all profiles finite step
functions on compact subsets of positive frequencies and endpoints irrelevant.

- H Theorem 2.1, pp. 7–9, (2.1)–(2.4). For finite Galois $E/\mathbb Q$, common
  $L\in{\rm SL}_2(\mathbb R)$, integral unimodular flag bases, finitely
  supported nonnegative weights, nonnegative integer orders $a$ and marked
  lines, distribute the mass $a\,dR$ uniformly over conjugates and add
  $n_v w_v$ to flag lines. Every line must carry at most half the total. Then

$$
\sum_v n_v(D_v^0-C_p^0/2-w_v h(\alpha_v))
\le \int a h(P)\,dR+(C_P+D_P)/2.
$$

  $D_v^0$ is the integrated sum of discounted pivots,
  $C_p^0=(\log p)\sum_{j\ge1}\int a(u)a(u/p^j)\,dR$. Difference-kernel terms
  have negative sign at identical marks. Reflection is negative when every
  complex conjugation gives the other mark and otherwise positive.

- H Definition 10.1, (10.1)–(10.5) and Theorem 10.2, pp. 194–196. Now
  $E/\mathbb Q$ must be totally imaginary Galois, $e=[E:\mathbb Q]$, metrics
  determinant-one Hermitian and compatible with conjugation. Flags are
  $E$-lines. Stability and height use $\Lambda_g$ with mass $a_g\,dR/e$ at
  automorphism $g$. Evaluation uses $g\Lambda_g$. With $\delta_v$ the log
  valuation of the local different, the gain is

$$
G_v^E=(V_v^E-C_v/2-\delta_v\sum_g R(a_g^2)/4)/e .
$$

  The bound on $\sum_v n_v(G_v^E-w_v h(\alpha_v))$ is
  $(\sum_g\int a_g h(\Lambda_g)\,dR+A_{*,b}/2)/e$ for every admissible envelope
  and class partition. The half-mass test still allows equality. Both theorem
  proofs were partially verified, as detailed below.

- H Lemmas 2.2, 2.4, §§6.2, 6.6, Lemma 9.1, (9.5) and Lemma 10.3, pp. 10–13,
  73–74, 90–92, 167–168, 196–198. I verified the pivot, local parameter and
  change-of-coefficients formulas used here. I rely on the local volume
  interpretation of Lemma 6.18(a) in H's proof. The exact relative calculation
  and order-one and order-two minima follow below.
- G Lemmas 2.3, 2.7, Definition 2.8 and (3.3)–(3.4), Lemmas 15.6, 15.8, 15.12
  and (15.5), (15.9)–(15.13). Proofs verified for the local, geometric and
  wedge clauses consumed with denominator one. Standard facts used here include
  separability in characteristic zero, local unramified extensions, the
  monogenic different formula, the product formula and Hensel lifting. The
  additional restrictions of G Theorem 3.5, the optimized weights of Lemma
  15.10, and the rank or frame approximations in Lemma 15.9 are not inputs.

### Weakest steps and independent derivations

#### 1. Which lines, places and metrics are being tested?

Take $F=\mathbb Q(\sqrt3)$, $\zeta=e^{\pi i/6}$, $U$ with rows
$(1,\zeta),(1,\zeta^{-1})$, $L(t)=(t,1)U$, $z^6-z^{-6}=2iN$, $P=[L(z)]$,
$E=F(P)$. The two sixth powers have product $-1$, hence all solutions are
$\zeta^{2j}z,\zeta^{2j+1}/z$, $0\le j<6$. Negating $i$ inverts the set. Each
transformation to a conjugate matrix $U'$ is represented by $U^{-1}MU'$ for a
monomial $M$ with root-of-unity entries $u,v$. Conjugation swaps the two rows
of both $U,U'$ and sends $M$ to its row-and-column swap divided by $uv$. Thus
the projective matrix is over $F$. All conjugates are over $E$, proving
normality. For conjugates over $F$ the swap compensates the inversion. The
split ratios all have modulus $\exp(\pm2h)$, $12h=\log(N+\sqrt{N^2-1})$, never
1. A real projective point would have modulus 1. Thus $E$ is totally imaginary
and the orbit over $F$ has at least two elements. The argument needs no
assumption that its size is twelve.

At each embedding $\iota$, use $\|x\iota(U)^{-1}\|_2$, extending $\iota$ when
necessary. The two extensions over $F$ change the split coordinates by a swap,
so the norm is unambiguous and compatible with conjugation. The determinant has
modulus one. The metric depends on the restriction to $F$. The height of $P$ is
therefore invariant under ${\rm Gal}(E/F)$ by reindexing embeddings and finite
places. I would not infer invariance under all of ${\rm Gal}(E/\mathbb Q)$ from
this. Both $z,z^{-1}$ are integral and $\det U=-i$ is a unit. Computing in the
larger field, the finite norms of $L(z)$ are one. The infinite log norms are
$\tfrac12\log|z|+h+\tfrac12\log(1+e^{-4h})$. The first term averages to zero.
The twelve targets are $F$-lines because conjugation sends $L(t)$ to
$t^{-1}L(t)$ for $t^{12}=1$. Their height is $h_0=(\log2)/2$. In particular
$2h(P)\le(H_N+\log2)/6+.00009$ for $N\ge2^{44}$.

Use $a_g=b_g=a$ on the subgroup fixing $F$, zero elsewhere. In $t=1/u$, $a=1$
on $(\alpha,\beta)$, $a=2$ on $(\beta,1)$, $\alpha=3/25,\ \beta=3/10$. Then
$R=79/50,\ Q=\int a^2dR=149/50$. Set $\Lambda_g=g^{-1}P$ on the subgroup. Every
complex conjugation fixes $F$, hence so does its even subgroup. Condition
(10.3) is satisfied. Combining both pieces at each selected $g$ is allowed by
the single-automorphism clause of Definition 9.13, p. 188. Different
automorphisms stay in different classes. In (10.4) either both ratios are one
or one envelope is zero, so no clipping correction remains. For every embedding
there are $e/2$ selected vertices and $e/4$ selected unordered conjugate edges.
The latter integrate the full ordered square with kernel $1/(2(t+t'))$. Hence
$A_{*,b}/e=(C_P+D_+)/2$. The height term is $R h(P)/2$. This uses the positive
reflection estimate, with the same-mark negative difference term. Applying
Theorem 10.9 directly with this varying metric would require an extra argument.

#### 2. Relative descent, pivots and the bad primes

The condition (10.6) concerns the *evaluated* point. On the identity
restriction to $F$ this is exactly $P$, and on the other restriction there is
no test. All flag bases may be chosen over $F$, integral and invertible
locally. In fact $\mathbb Z[\sqrt3]$ is norm Euclidean by rounding the two
coefficients, since $|x^2-3y^2|\le3/4$ for both errors at most $1/2$. A
primitive representative therefore extends to a basis.

Here is my check on losing the ambient discriminant. Set $d=[E:F]$. Locally the
source over $E$ is free of rank $d$ over the one over $F$, by freeness over
each discrete valuation ring and the degree sum. Process all $d$ lifts of the
same layer $j$ at shift $s$ together. The map from the separate copies of the
layer output is the matrix of embeddings of a basis, multiplied on the left by
the diagonal of the $j$-th powers of the evaluated ratios $\xi_F/\xi_E$. This
follows by dividing on the kernel of the earlier layers and by uniqueness of
algebraic lifts. Its kernel remains the separate kernels since the matrix is
nonsingular. The determinant valuations of the two factors are
$d(\delta_E-\delta_F)/2$ and $dj(\delta_E-\delta_F)$. The first is half the
relative discriminant valuation, by the trace pairing. For the second,
evaluating the Eisenstein polynomial on the bracket of the uniformizer gives an
absolute kernel generator up to a unit. Its quotient by the relative parameter
evaluates, up to sign and unit, to the derivative at the uniformizer by
first-order expansion. This generates the different. Taking the ratio cancels
the common absolute generator. These are H (9.5), (10.9), with valuations in
log units. Triangular elimination adds the determinant valuation to the sum of
the independent minima because the image is a lattice in the layer outputs. The
same argument for one scalar gives the contact change. The discount is $p^{-s}$
throughout a joint layer and $\sum_{j=0}^{a-1}(j+1/2)=a^2/2$. Hence

$$
V^E_v/d - V_v=C_v^E/d - C_v=(\delta_E-\delta_F)Q/2,\qquad
G_v^E=(V_v-C_v/2-\delta_F Q/4)/2.
$$

There is no additional division by two in $V_v,C_v$. The different of $F$ is
generated by $2\sqrt3$, giving the weighted sum $\log2+(\log3)/2$. Multiplying
(10.5) by two now gives

$$
\sum n_v(V_v-2w_v h(\alpha_v))
\le R h(P)+(C_P+D_+)/2+\tfrac12\sum n_v C_v+Q\log(12)/8.
$$

In particular the flag cost doubles. Substituting the different of $E$ after
this change would give a different bound.

For the local calculation, on the selected component
$(w,{\rm Fr}^{-s}\bar\iota_v)$, Frobenius to power $s$ on the first factor
takes evaluation to ordinary evaluation on
$A_{\rm inf}\otimes_{W(k_w)}\mathcal O_{F_w}$. It takes the slot parameter to
$\pi-[\pi^\flat]$ for a compatible choice of roots. G Lemma 2.7 identifies this
ring with the ramified Witt ring over $F_w$. In detail the bracket map agrees
on the unramified scalars because the lifts of the residue units of
prime-to-$p$ order are unique. Modulo $\pi$ it is the identity on the tilt
valuation ring. Repeated lifting gives surjectivity by completeness and
injectivity by torsion freeness and separation. The evaluation and brackets
match, so the algebraic lifts in the thickening match by the simple-root
criterion. In checking G §§2–3 I used the expansion in uniformizer digits, the
gain of a digit in powering congruent units by the residue cardinality, and the
successive division modulo $\pi$ for the evaluation kernel. The Gauss bound on
products is exact because carries go to higher digits and the first minimizing
digits give the first minimizing product digit. In particular dividing by $\xi$
costs $V(\pi)$ in that bound.

Write $x=p^s u_0 w_v$ and denote the integral slope by $s_0$. Modulo $\xi^2$
the shifted row is

$$
(T_{x/2},\ [s_0^\flat]T_{-x/2}+\xi ZT_{-x/2}).
$$

The first minimum is $r=\min(x/2,\nu(s_0)-x/2)$. Subtract the ratio of the
leading brackets times the pivot column from the other column and multiply the
pivot column by $\xi$. The ratio has nonnegative bracket valuation. Dividing by
$\xi$ now leaves valuations $r$ and $\nu(\theta Z)-r$ in either pivot order. In
particular choosing the second column first gives $\nu(\theta Z)+x/2-\nu(s_0)$
on the other column. The summed bound is $\min(x,2\nu(s_0)-x,\nu(\theta Z))$.
These operations work with fractional brackets by clearing a common shift, then
extend to all real shifts by continuity. Earlier requests can only restrict the
admissible columns and raise the minimum for the same layer. The integral uses
$p^{-s}dR(u_0)=dR(p^s u_0)$. I retain the full scalar contact subtraction,
including at zero weight.

I checked the denominator-one local bounds of G directly. In this paragraph
$V(p)=1$, $g=V(\pi)$ equals $1/2$ at 2, 3 and 1 otherwise, and
$y=z^6=iN+\eta,\ \eta^2=1-N^2$. The quadratic extension adjoining $\zeta$ to
$F$ is unramified at finite places since its polynomial $T^2-\sqrt3 T+1$ has
unit discriminant.

- At $m_p\ge2$, Hensel at the two signs gives $V(\eta-\epsilon)\ge 2m_p-v_p(2)$
  for one sign, so $V(y/\epsilon-1)\ge m_p$. Taking the logarithm, dividing by
  6 and exponentiating works for $c=m_p-v_p(6)>1/(p-1)$. At $p=2,m_p=2$ solve
  $u^2+u=(y/\epsilon-1)/4$ in an unramified extension by separability, then
  take the cube root of $1+2u$ reducing to 1. This gives an unramified sixth
  root within valuation $c$ of 1 in both cases. Thus $z$ is unramified and
  $V(z-t)\ge c$ for a twelfth root of unity $t$. The determinant of $L(z),L(t)$
  is $-i(z-t)$. In the chosen primitive basis the first coordinate is a unit
  and the slope is unramified with valuation at least $c$. The choices are
  valid for every embedding inducing the place, by local Galois action.
- Two integral lifts differ by an integral multiple of $\xi$, with evaluated
  quotient of valuation at least the lesser Gauss bound minus $g$, also at
  least zero. Compare the canonical unramified lift and the bracket. This gives
  $d=c-g$ at odd primes. At 2 write the slope as $\pi^j u$ with $j=2(m_p-1)$.
  The product rule contributes $\pi^j\partial u+j\pi^{j-1}u$. The first term
  has valuation at least $j/2$, the second at least $(j-1)/2+1$. Changing
  compatible roots changes the first coefficient by an element of valuation at
  least that of the slope, since the ratio of brackets is a unit evaluating to
  one. This recovers $d=m_p-1$ at 2.
- Inactive places admit a unit denominator chart because $U$ is invertible
  integrally and $z$ is a unit. A common defect bound passes to sums, products
  and inverses of units by first-order expansion. For the square root the Gauss
  bound of the numerator $1-N^2-[\eta^\flat]^2$ is at least $r_p$, so division
  by $\xi\,2\eta$ leaves at least $r_p/2-g-v_p(2)$. At $p>3$ the unit case is
  unramified and the sixth root costs nothing, leaving loss $1/2$ only for
  $r_p=1$. At 2 for odd $N$, $r_2\ge3$, so only the sixth root costs a unit of
  valuation.
- At 3 the square root divided by $(\sqrt3)^{r_3}$ is an unramified square root
  of a unit. At $2\parallel N$ write $\eta=1+2u$, where $u^2+u=-(N/2)^2$ has
  separable reduction. Thus $y$ is unramified. For the prime-to-$p$ residue
  lift $\omega$ of $z$, $V(y-\omega^6)\ge a$, with $a=\min(3/2,r_3/2)$ at
  $3\nmid N$ and $a=1$ at $p\parallel N$. Indeed the reference sixth power is
  $i\epsilon$ for $N\equiv\epsilon\bmod 3$ a unit, and a sign for
  $p\parallel N$. In the sixth-power expansion around $\omega$ the first unit
  coefficient has degree $p$. If $V(z-\omega)<a/p$ that term is uniquely
  minimal, a contradiction. The lift $\omega+[(z-\omega)^\flat]$ therefore
  gives Gauss bound $a$ on the sixth-power error, since $1+a/p\ge a$. The two
  divisions by $\xi$ and $6z^5$ cost $3/2$. This proves
  $\Delta_3=(3/2-r_3/2)_+$ for a unit and $\Delta_p=1/2$ when $p=2,3$ divides
  $N$ once.

Finally, for each fixed target the wedge is nonzero since $P$ is outside $F$.
Bound its finite norm by the product of the row norms, improved by $p^{-c}$
where it is the active flag, and its infinite norm by the product by
determinant one. The product formula gives
$\sum_{\alpha_v=\alpha}n_v c\log p\le h(P)+h_0$. Only this clause of G Lemma
15.8 is used. With the weights below and $\log P(N)\le .3H_N$ the total flag
mass is at least $.22(.7H_N-\log6)$ and any one flag has at most
$(h(P)+h_0)/4$. At $44\log2$ the latter is below .74 and half the former
exceeds 2.14, with the latter upper bound increasing more slowly. The marked
masses are uniform on the orbit over $F$, of size at least two and disjoint
from all the flags. This verifies (10.1).

#### 3. Exact costs and summation in the two applications

For the triple write $w_v=w c\log p$, using $(w,s)=(11/50,1/2)$ unless
$p>3,\ m_p\ge3$, when $(1/4,2/3)$ applies. The verified ratios $d/c$ are at
least the indicated $s$, including equality at $3,m_3=2$. In reciprocal
frequency the measure is ordinary length. For order one split at $t=w$,
obtaining $w-\alpha+(w/2)\log(\alpha\beta/w^2)$. For order two,
$w/\beta\le2-s$, so a lower bound is the integral of $\min(w/t,s)$, namely
$s(w/s-\beta)-w\log(w/s)$. Subtract $w\log2$ for the doubled flag height.
Multiplying this net rate by $2/R$ gives $Y,Z$ respectively. Inactive order one
is nonnegative and order two loses at most $D\Delta\log p$ with
$D=2(1-\beta)/R=70/79$ in these units.

To check contacts I used H (6.3), (6.17) at the *same* embedding. Shifts must
coincide modulo the residue degree. With ratio $h=p^{jf_p}$ the cost per pair
against higher frequency is $\log p/e_p$. Since $h<25/3$, and 5, 7 are inert
since 3 is a nonsquare modulo each, only 2, 4, 8 and 3 occur, all with $e_p=2$.
Writing the order as the sum of two indicators $(a,1)$, $a=\alpha,\beta$, gives
overlap

$$
O(h)=\sum_{a,b\in\{\alpha,\beta\}}(1/h-\max(a,b/h))_+.
$$

Its values at $2,4,8,3$ are $113/100,13/50,1/100,37/75$ respectively. The total
is $C_{\rm fin}=.7\log2+(37/150)\log3$. Thus dropping the ratio 8 or using
residue degree one at 5 would change the result.

Let $f(x)=x\log x,\ f(0)=0,\ \Gamma=\gamma+\log(2\pi)$. By integrating
$1/(t'-t)$ on the adjacent intervals and $1/(t+t')$ on the four ordered
rectangles, I obtain

$$
\begin{split}
C_P&=\sum_{(a,b,j)=(\alpha,\beta,1),(\beta,1,2)}
\tfrac{j^2}{2}\{f(b)-f(a)-f(b-a)-(b-a)\Gamma\}
-f(.88)+f(.18)+f(.7),\\
D_+&=\{4f(2)-4f(1.12)-4f(1.3)+f(.24)+2f(.42)+f(.6)\}/4,\\
K&=(C_P+D_++C_{\rm fin}+Q\log(12)/4)/R+(\log2)/6+.00009 .
\end{split}
$$

The shared endpoint is integrable since $f(0)=0$ by continuity. For an
independent numerical check one may reduce the log arguments by powers of 2 to
$[1,2]$, put $z=(x-1)/(x+1)$, sum $2z^{2i+1}/(2i+1)$ for $0\le i\le9$ and bound
the positive remainder by $2z^{21}/(21(1-z^2))$. I used $\Gamma>2.41509$ from
the lower Euler–Maclaurin bound
$H_{32}-\log32-1/64+1/(12\cdot32^2)-1/(120\cdot32^4)$ for $\gamma$ and
$\pi>3.1415926$. Checks with outward slack give the diagonal before
$-1.49\Gamma$ below 1.322682, the adjacent term below $-.445841$,
$D_+<.573869,\ C_{\rm fin}<.756196,\ Q\log(12)/4<1.851257$. Consequently
$K<.4066$. I get

$$
.209576<Y<.209577,\qquad .231600<Z<.231602.
$$

Thus $A_0>.042909,\ Z-Y>A_0/2,\ Y+D<25.6A_0,\ .3Y>A_0,\ Y<D/2$.

The active total in units of $Y$ misses the simple part of $N$ and one copy of
each active 2 or 3. The extra rate only occurs in $J_N$. Adding the inactive
losses gives exactly the displayed $L_p$ and (2). For (3) one can charge the
two unrestricted simple-prime terms plus $D\log2+(D/2)\log3$. At 3 the only
loss exceeding $D/2$ at a unit is $r_3=1$, already charged one half by the
simple part of $N^2-1$. The resulting constant including $K$ is below
$51A_0\log2$. For larger simple part use $.3Y>A_0$, and below $2^{44}$ the
constant alone suffices. These give a strict (3). For $P_5(N^3-N)=1$,
coprimality separates both simple-part terms and $P(N)\mid6$. At $N\ge2^{44}$,
substituting $\Delta\le1$ and the indicated bounds into
$10(K+L_2\log2+L_3\log3)/(A_0\log2)$ gives the rowwise upper bounds

$$
\begin{pmatrix}671&585&421\\617&530&367\\513&427&264\end{pmatrix}.
$$

Rows and columns index $\min(2,m_2),\min(2,m_3)$. This controls
$(10H_N+5J_N)/\log2$. Small centres cannot be discarded on the authority of a
cell below 440.

For (6), removing one maximal prime power deletes one term at every nonempty
valuation layer for that prime. At most $\lfloor m/p^j\rfloor$ others remain,
so their product over primes divides $m!$. A maximum of one forces a second
occurrence by powerfulness and hence $p\le m$. The additional logarithmic
deficit is at most $\sum_i i/(X-m)=km/(2(X-m))<1$, giving $0\le A_i\le H_X$ and
$\sum_i(H_X-A_i)\le W$.

Apply H Theorem 2.1 with $E=\mathbb Q$, one mark $[X:1]$, order two on
$[1,1/q]$, and the map $(u,v)\mapsto((u-mv/2)/\sqrt r,\sqrt r\,v)$. The
determinant is one. The mark has height at most $H_X-\tfrac12\log r$ since
$(X-m/2)^2+r^2\le X^2$. The flag $[i:1]$ has $h_i=\tfrac12\log(r+(i-m/2)^2/r)$.
The bases with second row $(1,0)$ have determinant $-1$, a unit. Changing its
sign would preserve the estimates. The mark is distinct, with mass $2\ell$, and
flags have mass $2q\sum A_i\ge2$. Each flag's mass is at most $2qH_X$, at most
half of flag mass under (5).

In the rational frame write $X-i=p^e u$, $u$ a unit. The first coefficient has
valuation at least $(e-1)\log p$, by expansion of $p=[p^\flat]+\xi$ and
integrality of the unit coefficient. At active $p$ this is at least $c_p/2$.
With weight $2q c_p$, integrate $\min(2q/t,1/2,2-2q/t)$ from $q$ to 1.
Splitting at $4q/3,4q$ gives $2q(1+\log(3/(16q)))$. Subtracting $2q h_i$ gives

$$
b_i=q\left(2+\log\frac{9m^2}{4(m^2+4(2i-m)^2)}\right).
$$

Thus $1.18q<b_i\le b_*=q(2+\log(9/4))$ from the endpoint ratio $9/20$ and
central upper bound $9/4$. No central attaining index is needed. Zero-weight
rational rows contribute nonnegative isolated pivots. Scalar contact for orders
$2,2$ costs half of four times the overlap $ (p^{-j}-q)_+\log p$ at every
prime. The rational reflection is negative and may be discarded. What remains
is $-\Gamma\ell-q\log q-\ell\log\ell\le-2.415\ell+q(1+\log(1/q))$. This yields
the upper half of (6) and the weighted deficit bound gives the lower half.

For $k\ge512$, writing $L=\log k$, the central binomial bound on the primes in
$(h+1,2h+1]$ gives $\theta(m)\le m\log4$ inductively. Hence $W\le1+k(L+1.4)$.
At $H_X=2L$, $kH_X-W>.7kL$ gives (5), and $1.18q(kH_X-W)>4.4L$. With $T=1/q$
the contact cost is at most $2q\log(\lfloor T\rfloor!)\le2\log T$ by
$p^{-j}-q\le q\lfloor T/p^j\rfloor$. The other cost is below $-2$. Using
$2\log T-\log r=\log64$ and $2H_X-\log r>0$, the upper side is below
$4L+\log64-2<4.4L$. The lower slope $1.18qk$ exceeds two, so (6) fails for
every larger height. For $18\le k<512$, an endpoint check plus a positive slope
gap suffices. I did not verify the finite table of gaps or any ensuing search.

### Strongest attack

I tried to retain a discriminant term from the many conjugate lifts, and to
make the ramified place 2 lose the half-unit that would invalidate the active
rate. The joint determinant computation shows the discriminant cancels only
with the scalar contact **and** the different subtractions. At 2 the parity of
$2(m_2-1)$ and the separate $m_2=2$ Hensel argument defeat the second attack. A
further attempt to apply the wrong symmetry to the metric is unnecessary
because the stated theorem allows varying compatible metrics. I found no
failure of the two specializations.

### Premises, reliability and depth beyond the application

I treated H Theorems 2.1 and 10.2 as source-owned external results, with the
interfaces above. There is substantive evidence for them in these editions. In
particular the proofs address the changes of field, common choice of tests,
arbitrary metric and endpoint stability issues that could otherwise defeat the
application. I examined the following chain. The findings separate what I could
reconstruct from what I rely on in those proofs.

1. In H §§8–10 the intervening estimate is Theorem 8.4 and Corollary 8.5, pp.
   145–146. It requires a totally imaginary Galois field, fixed packet rows
   independent where positive, orders decomposed into binary leaf indicators
   with common dyadic shares, triangular leading restrictions with the same
   nonzero orders, and admissible blocks. The symmetric block needs exactly the
   line-mass test, since its successive weight and order differences are
   $w_v,a_g$. At a conjugation-compatible metric the weights $t_i$ must satisfy
   $\sum t_i^2|L_i y|^2\le\|y\|_*^2$. In (8.3) the sum of local block volumes
   is bounded by the block terms $\sum_h\Delta_h(B_h-eG_h)+e\sum n_v S_v$, the
   packet terms $\sum_i(C(q_i)-B_iR_i/e+\sum_l W(d_{il})/c_l)$, the averaged
   log determinant integral and $-\sum R_i\,{\rm avg}\log t_i$. I checked the
   role of scaled rows and the extra zero-order rows in §8.6. They can fill a
   positive semidefinite residual Gram matrix after simultaneous approximation
   and clearing denominators. The finite representative changes and archimedean
   scaling must both be included.
2. I rederived the volume identity H Lemma 9.3. For degree $n$ put
   $J=n(n+1)(n+2)/6,\ r=n+1$. After a rank-two pivot the evaluated matrix has
   diagonal valuations $x,z-x$, where $z$ is the earlier contacts from the
   other slots by the determinant. For the next $i$ layers on monomial $i$,
   offset $b$ tests just $i>b$. Column $l\le b$ already has $\xi^l$ and the
   entry is divisible by $\xi^{i-l}$, so it drops out. The rest form a
   triangular matrix, contributing $ix+(n-i)(z-x)$ exactly $i$ times. The sum
   is $J(x-z/2)+rn^2 z/4$. The common offset adds the scalar contact of the
   mean orders, giving (10.10) including the nonprimitive representative term.
   The identities $\sum(i-n/2)^2=J/2$ and $\sum (2i-n)q_{g,i}=Ja_g$ for
   $q_{g,i}=nt+a_g(i-n/2)$ explain the different and height coefficients.
   Gram–Schmidt on quotient monomials contributes
   $(2i-n)\log\|\lambda\|-\tfrac12\log\binom ni$. Pairing $i,n-i$ cancels the
   mean binomial cost. Only the finite representatives are permuted in summing
   the height term. This checks precisely why a common real metric is
   unnecessary in (10.5).
3. The auxiliary trace in H Corollary 9.7 must have
   $|W_{\mathbb Q}(t)|<\epsilon$ while dominating half the envelope. I checked
   the use of Mellin zeros and the paired reflected exponents, whose real parts
   sum to one in (9.19), with dyadic square-mean bounds. This step does not
   assume zeros lie on the critical line. I did not independently establish all
   explicit-formula estimates underlying it. Proposition 9.14 constructs the
   packet presentations. In the used case $b=a$ interlacing increases and
   decreases in a round of width $\Delta$ costs the pair coefficient times
   $a_s a_z\Delta(\Delta^2-1)/3$, from twice the sum of $j(\Delta-j)$ over the
   mesh. This tends to zero after normalization and mesh refinement, whereas a
   single round need not. I checked the order of choices, fixing rounds, then a
   sufficiently large auxiliary prime and auxiliary approximation parameters,
   then large even degree, with truncation and basis choices as in §§9.3–9.5.
   The residual trace after division is bounded by $rn^2\epsilon/J<6\epsilon$,
   and the four presentation errors together by $\epsilon$, independently of
   field enlargement. For the rational theorem the line grouping in Lemma 9.16
   permits negative reflection, and the common-order, degree-one coefficient
   specialization recovers its bound. I did not independently prove every
   scalar construction and metric approximation estimate of Proposition 9.14.
4. In H §§8.2–8.5 I tried to make a shortest line persist on arbitrarily long
   runs of bad bands when the half-mass inequality is equality. The lattice
   calculation uses a fixed field and a finite partition before the band index
   grows. Frobenius weights count coincident poles by Chebotarev in (8.5).
   Noncoincident poles are constrained by the height of the common line, and
   (8.8) compares its contribution to the strict excess of a bad second
   minimum. This is the point of bounded gaps in Lemma 8.6. The argument is per
   block and automorphism, with neutral substitutions paying extra denominator
   costs at high frequencies. The construction does not require intersecting
   arbitrary sets of bounded gaps. I inspected its use of the prior, prefix,
   local overlap and averaging estimates. My check of the underlying comparison
   is partial.
5. In particular I checked the statements and proof interfaces, without
   verifying the entire proofs, of H Theorem 5.1 (joint asymptotic fee for
   fixed labels and frequency profiles, with the leading $R\log Y$ and the
   finite quadratic term), Theorem 6.8 with (6.11) (common frame, bounded jet
   orders, precision and energy constraints), the filtered overlap estimate in
   §6.6 and Theorem 7.4 (one system for all indicated tests and levels, pure
   and mixed estimates in level-average and positive-scale reserves). These are
   substantial analytic and uniform selection results. I rely on them through
   the statements of H's final theorems. I have no independent bound for the
   simultaneous calibration error.
6. The underlying G Theorem 6.6 gives common zero-scale test values, pointwise
   positive-scale domination for integral tests, equality for tests without
   windows, the finite-place mean bound (6.3) for constant tops and the
   recession bound (6.4). I also inspected G §§6.3 and 6.6 on pp. 51–53 and
   59–61. The zero-scale selection places a net on finitely many tests
   **before** choosing a small parameter by the sum of expected nonnegative
   losses. At prescribed positive scale the argument instead keeps the
   conditional population with probability tending to one for the tap
   constraints and extends the positive functional on bounded limits by norm
   one. That suffices for linear averaging. It does not grant countable
   additivity of the extended mean. In the archimedean estimate the penalty and
   second shift have product independent of the small penalty multiplier. The
   limit in the polynomial size precedes removing the multiplier. I did not
   independently check all sensor estimates or the other cone results they use.
7. S Theorem 1.3, p. 3, supplies **one** geometric functional over the
   algebraic closure and one law of place and scale-one functional per prime
   with number-field place probabilities $n_v$. Scaling is
   $P_\lambda(T;x)=\lambda P_1(T;x/\lambda)$, with $P_\lambda\le H$ on the
   support for integral tensors and
   $\sum_p\mathbb E(H-P_\lambda)\le\lambda h_\infty(T)$. I checked the passage
   on pp. 10–12 conditional on A Theorem A.1 and the cited functional rules. On
   a totally imaginary field A supplies homogeneous geometric values, product
   and direct sum rules, movement and operator bounds, pointwise
   $P_v\le H+\lambda\log F_v$ and $\sum n_v\mathbb E(P_v-H)\ge0$. At finite
   places of an integral tensor the losses are nonnegative. Bounding the
   infinite places by Frobenius norms proves the finite-prime version. Passing
   to a common limit along a field exhaustion for finite lists, then extending
   placements by the wire bound and taking the supremum over finite prime sets,
   avoids choosing laws separately for each tensor. Dilation then supplies all
   scales. The joint-law requirement is essential.
8. A Theorem A.1, p. 6, is itself a major premise. My check of §§A1–A9 included
   the use of the modular rational plane inequality from T Theorem 5.8, the
   bounded subdivisions before taking powers in the height argument, the local
   upper envelope and the parity comparison via the Gaussian cut formula for
   subgroup codes. I checked that the separation argument needs products before
   expectations to serve multiple tensors. I did not reconstruct the induction
   for T Theorem 5.8, its earlier geometric inputs or the full local and parity
   arguments. This is partial proof inspection of A and statement-level
   reliance on the relevant T results. I found no concrete contradiction in
   this chain. I cannot infer an independent proof of H from this inspection,
   or judge disputes or acceptance outside the packet.

## II. Companion route

### Restatement and premises

There are two distinct implications.

- Let $k=m+1\ge13,\ a>2^{18},\ X=a+m>k^2,\ B=\prod_{i=0}^m(a+i)$ powerful,
  $H=\log X$. Set $A=\log B-\log(m!)-\theta(m)$. Use **left** indices for any
  choice of maxima $j(p)$, and $A_i$ as before with these indices. For every
  $0<q<1,\ 0\le l\le u_i\le r$, take $b=m/4$ or $b=5/2$ when $m=12$. Provided
  $2(1-q)<lA-2rH$, §3 obtains

$$
\sum_i A_i F_i\le (1-q)(2H-\log b-2\log q)+E_q,
$$

  with $F_i,E_q$ below. This is a replacement with its own hypotheses,
  including cases 13–17.

- For every $N=a+1\ge 2^{44}$, assume each prime at least 5 dividing **any** of
  $N-1,N,N+1$ divides that member at least twice. Assuming the additional trial
  construction and its comparison, §§4–5 give $10\log N+5J_N\le B_{ij}\log2$
  with the same matrix and indices as above. This assumption is equivalent to
  $P_5(N^3-N)=1$ since these primes meet at most one member. It is used
  locally. This gives the input used by §2 for lengths 3–12. It gives neither
  the unrestricted simple-neighbour term in (2) nor (3).

**Long-block external premise.** I checked the declaration
OAI.NumberTheory.Beal.Spectral.inequality,
Beal/SpectralBound/Inequality.lean:21, against Beal/Spectral.lean:21–131,
Beal/Jets.lean, Beal/Band.lean and the fixed-embedding extract. For every
totally complex Galois number field and every Input, it asserts Bound. The
input is one band, a nonzero integral row, finitely many nonnull integral
determinant-one flags with $w,c\ge0,d\le c$, Fits everywhere, Stable, and a
padded integral matrix with one slot per conjugate (repetitions permitted) and
two dummy zero rows. Fits requires a nonzero pivot and bounds on the norm and
*every* approximate jet of the slope under the fixed embedding. Stable requires
a uniform lower bound strictly above band width for the signed half-weights at
every nonzero row. Writing $W$ for width, $\ell$ for logarithmic length and
$\lambda_v$ for place weights, the conclusion is

$$
\sum_v\lambda_v(\psi_v+2W\delta_v-w_v S_v)
\le W(J+2\ell+4\theta).
$$

The normalized finite-place absolute values and $\sum_{v\mid p}\lambda_v=1$ are
the companion's convention. I assume these imported definitions and lemmas
match that convention. The theorem body assembles cone, Bose, profile, degree,
window, jet, neutral substitution, prime and calibration results through
SpectralBound.source and SpectralBound.bound. Their proofs and the transitive
imports are unavailable. This is statement-level reliance, supported by the
actual declaration and use sites. I did not infer the theorem from H or inspect
a compiled proof.

**Short-block additional premise.** Lean/src/UpRoute.lean:16 defines
TrialRoute. It quantifies over totally real quadratic $F$ with $r^2=3$, totally
complex $K$ Galois over both $\mathbb Q,F$, a start, point ratio, twelve-way
place labels and exceptional finite set controlling integrality, with fits for
every nonzero first coordinate and its row of that ratio, and StableBase. For
every cutoff $X\ge9$, positive tolerance, admissible choice and cyclotomic
extension generated over $K$ by a primitive root of the prescribed order, it
requires requests on the stated data. These include all admissible $k,b,z,Z,w$
with $k>0,\ n=2c.r\,b>0,\ z>0,\ Z+1=2^z,\ 32c.r\,b\le Z,\ 2Z\le kw$, all built
boards and $t>X$, and **every** indicated frame layout. Here $c.r$ denotes the
integer parameter of that name from the choice. The supplied graph_of_trials
and height_of_trials explicitly take this hypothesis. They call roster_ready,
by_request, Frame.use_rows and height_of_graph. I checked the visible
implications, but several types, all four supporting results and the final
theorem constructing TrialRoute are imported or cited only.
Lean/src/Application.lean gives ofHeight with HeightInput assumed. These are
genuine extra conditions. I have no independent replay or complete mathematical
verification of those declarations.

### Weakest steps and independent derivations

#### 1. The rational block really is a formal spectral input

For a peak at $J=j(p)$, omitted powers at $p$ divide $J!(m-J)!$ by comparison
with the distances to $J$. This divides $m!$. The same simple-peak argument as
above gives $\sum A_i\ge A$. Also $A_i\le H$, and $km\le a$ gives
$\log B\ge kH-1$. Take $K=\mathbb Q(i)$, band $[1,1/q]$ up to endpoint
convention, $W=1-q,\ \ell=-\log q$, integral row $n(X,1)$ with $n>0$. One slot
suffices for all conjugates. For $h=m-j(p)$ use rows $(h,1),(-1,0)$. They have
determinant **positive** one, pivot $n$, slope $h-X=-(a+j(p))$. Take
$c=c_p=e_p\log p$ at a maximum of exponent at least two, zero otherwise,
$w=u_{j(p)}c_p,\ d=c_p/2$. At zero parameters the slope still meets Fits.
Indeed the jet inequalities force $D0=0,\ |D1|\le1$ and $|Dz|\le1$ for every
rational integer by addition and negation. The approximate product rule then
gives $|D(p^e u)|\le p^{-(e-1)}$ inductively for integer $u$, which suffices
for every jet. The negative sign of the slope creates no loss. At most one flag
line contains a given nonzero row, even over $K$. The signed sum is at least
$lA/2-rH>W$, a uniform margin. This would fail as a justification at equality.

I independently multiplied the padding in companion lines 839–850. For
$b=m/4,n=4m$ the lower-right entry of $\Xi=I+T^*T$ is $256X^2-256mX+80m^2+32$.
For $b=5/2,m=12,n=10$ it is $16X^2-192X+684$. In both cases the off-diagonal
and upper-left entries are respectively $m/2$ and $b^2+m^2/4$ times this entry.
Thus $\det\Xi=s^2$, with $s=b\Xi_{22}=n^2 R_b(X)+8m$ or $n^2R_b(X)+20$,
$R_b(x)=b+(x-m/2)^2/b$. Since $X\ge m+1$, $s/n^2\le X^2/b$. Consequently
$J=\log s$, $S_h=\tfrac12\log R_b(h)$ by matrix inversion and
$\sum\lambda_v\delta_v=\log n$ by the product formula. The dummy rows leave the
matrix unchanged.

The pushforward of Lebesgue measure under the exponential gives $dy/y$. The
identity $\min(x,2/y-x,1/(2y))=\min(x,1/(2y))+\min(x,3/(2y))-x$ follows by
splitting at the two breakpoints in $x$. Hence

$$
F_i=u_i\log q+\sum_{\alpha\in\{1/2,3/2\}}\int_0^{-\log q}\min(u_i,\alpha e^{-t})\,dt
-\tfrac12u_i\log R_b(m-i).
$$

Substitution into theta gives $4W\theta=E_q=2[-W\Gamma-q\log q-W\log W]$. This
proves the stated companion comparison under the premise. There is no separate
prime-power contact sum to insert. The specializations in Application.lean
include blockComparison, primeComparison, scalarComparison and
radiusComparison.

For the uniform case, integrating the clips at $u_i=2q,\ q\le1/24$ gives
$F_i=q(2+\log(9/(256q^2R_b(m-i))))$. When $k\ge128,\ q=1/(6\sqrt m)$,
$R_b\le5m/4$ implies $F_i\ge2q$ and the cost is at most $2H+1$, since
$bq^2=1/144,\ E_q\le-4$. The latter follows by bounding each entropy by its
tangent at $2^{-5}$ for $q$ and at one for $1-q$, using $\Gamma>2.2$. Pairing
factorial factors and using the primorial bound gives
$A\ge k(H-\log k-.694)-1$. With $U=kq\ge1.88,\ \log k\le4.86+1.1(U-1.88)$ by
the tangent bound for $2\log U$, the product $U(H-\log k-.694)$ exceeds
$H+.525$. For $U\ge2.4$ use $H\ge2\log k,\ H\ge12.47$. Below this use
$H-\log k-.694\ge1.88(1.1)$ on $U-1.88$ and expand. This proves the strict
margin and $2qA>2H+1$. The infinite-range contradiction uses the spectral and
normalization inputs and the elementary assumptions stated here.

For $35\le k\le127$ the companion uses a product of ratios to lower-bound
$\sum F_i$ and a common upper bound to charge $H-A_i$. For $13\le k\le34$ the
local integer inequalities $4R_b U_i^2\le M^2,\ 16R_b U_i^4\le9q^2 M^4$ give
the two lower rates $u_i-q/2,\ 2u_i-2q$ on the respective sides of $3q/2$,
$M=10^6$. The weighted deficit at a prime with exponent one needs the **whole**
residue class, and can occur only for $k<p^2$. Otherwise the distances to the
peak suffice. As a check at 13 I obtain first-half $V_i$ including the centre
$74751,94544,119542,149952,185192,218892,234254$. Symmetry gives a total of
1920000. Maximizing the weighted distances or residue sums gives
$D_p=1548800,758861,423342,293643,234254$ for $2,3,5,7,11$. Their weighted log
bound is 3723606429 in the units of the table. At $h=\log a\ge32.57$ the gap is
at least $.1075h-3.723606429+.293-1.8125(.0002)>0$. The strict margins in the
small-parameter rows follow from $A\ge kH-1-5.6m$ or the stronger stated $12!$
estimate. The advertised start cutoffs are $2^{47},2^{35},2^{26},2^{18}$ for
13, 14, 15–16, 17 and above respectively, always using the analytic comparison
*above* the cutoff. I checked the form of the remaining table tests and their
persistence by slope. I did not independently recompute all their entries or
verify the lower-start searches.

#### 2. The restricted triple needs a different comparison

The formal premise's flag matrix has integer entries. Already the target for
$t=1$ has ratio $\sqrt3/2$. No such first row spans it. One band has a single
order-two minimum, and the slots in Input range over all conjugates. There is
no parameter selecting just the automorphisms fixing $F$ with two intervals of
different orders. Further, the short calculation uses jets good on $r=\sqrt3$,
a quadratic-base metric and a different stability hypothesis. Applying the
displayed Beal premise to separate intervals would need a proof handling the
joint costs and normalization. The companion supplies an additional route, with
those obligations resting on the trial construction.

I checked the following independent parts of §4 (lines 1241–2100).

- The ratio $q=(\xi z+r-\xi)/(z+1)$ is the affine ratio of the same point as in
  I. The unit determinant recurrence for the twelve matrices multiplies
  $x^2-rxy+y^2$ by $2+r$, a unit. The determinant of its linear update is
  $2+r$, compensated on row two by $2-r$. For a closest twelfth root $t$, every
  other factor $|z-t'|$ is at least $|t-t'|$. Their product gives
  $|z-t||12|\le|2N|$. The inequality on the normalized wedge descends to the
  place of $K$, since both its entries use only $q$ and the target row over
  $F$. Thus the same label works in every prolongation. The mass proof in I now
  has lower bound $.22(\log N-\log6)$, sufficient for strict concentration. The
  separate marked orbit has size at least two.
- For each relative jet, good elements (both norms at most one) are closed
  under arithmetic and inversion of units by the two error bounds. Evaluating a
  polynomial with good coefficients on an integral root gives $|P'(z)Dz|\le1$
  in the isometric image. At active places put $h'=N/36,\ s=(z-t)/(6h')$. The
  coefficients of $Q=((t+6h'X)^6-t^6)/(36h')$ are good, as are $h'$ and $t$.
  The derivative at $s$ of $t^6Q+18h'Q^2-I(t+6h'X)^6$ is $z^5(z^6-IN)$, a unit.
  This gives goodness of the slope divided by $N/6$ since its numerator
  vanishes at $t$ and its denominator is a unit. Multiplication back loses at
  most one valuation at $p>3$, half at 3 by $r^2=3$, and zero at 2 by
  $2=(r-1)^2(2+r)$ and $|D((r-1)^2)|\le|2|$. These are exactly the three active
  lower bounds.
- Inactive, put $u^2=N^2-1,\ z^6=I(N-u)$. At $p>3$ either $u$ is a unit or
  $|u|\le|p|$, by the hypothesis on *both* neighbours. In the second case
  $|D(u^2)|\le|u|^2/|p|$ gives goodness of $u$. With a simple neighbour one
  would only get a possible half-unit loss. At 3 the analogous scalar bound
  divides by $|r|$. For $3\nmid N$ this controls $u$, leaving loss one for the
  sixth root. When $3\parallel N$, $z^{24}-1=4Nuz^{12}$ has norm at most $|3|$
  and derivative norm at most $|r|$. Then $w=z^8-1$ satisfies $|w|^3\le|3|$, so
  the three terms in $(1+w)^3-1$ permit jet errors bounded by $|3|$ and the
  $D3$ contributions are bounded by $|r|$. This leaves loss $1/2$, since the
  eighth power is tame. At 2 odd $N$ gives $|u|\le|2|$, enough before losing
  one for the sixth root. At $2\parallel N$, $y=(z^6-1)/2$ satisfies
  $y^2+y-(IN/2)(2y+1)=0$, monic with integral good coefficients and unit
  derivative. Thus $y$ is good. For $w=z^3-1$, $w^2+2w=2y$ gives $|w|^2\le|2|$
  and thus $|2z^3 Dw|\le|2|$, sufficient even with no loss. In each case the
  chart denominator is a unit. These arguments prove the local estimates with
  the stated relative jet convention.
- For the common trace $f=\lfloor u\rfloor-9\lfloor u/9\rfloor$, the
  convolution with von Mangoldt gives the two log factorials by summing over
  multiples. Hence $C_X=B_X\log9+\int_1^X fg\,du/u^2$ for $g$ the factorial
  difference less $u\log9$, and $R_X\le\log9$ by dilation. The Mellin
  transforms are $L\zeta,-L\zeta'$, $L=(1-9^{1-s})/s$, using the linear
  subtraction on both sides of one for continuation. The differentiated
  functional equation gives the bilinear identity at $\Re s=1/2$, valid at
  zeros by cross multiplication. Plancherel gives $\int fg\,du/u^2$ for the
  full quadratic expression. I checked the cutoff independently without the
  advertised numerical constant. The tail has transform of $L^2$-norm
  $O(X^{-1/2})$ by boundedness of $f$. On $|t|\le T$ the digamma multiplier is
  $O(\log(2+T))$, so the quadratic error is $O(X^{-1/2}\log(2+T))$ by
  Cauchy–Schwarz. Outside the band the finite step transform is
  $O(\sqrt X/|t|)$ by summing bounded jumps with weights $j^{-1/2}$, including
  the cutoff. Its weighted square integrates to $O(X\log(2+T)/T)$. The uncut
  integrand is integrable by the bilinear identity. Taking $X=j^8,T=j^{12}$
  proves $A_X+B_XR_X-C_X\le\epsilon$ for a sufficiently large integer cutoff.
  No assumption on the location of zeros was needed.

#### 3. What the simultaneous trial assertion must deliver

Write
$e=2d=[E:\mathbb Q],\ D=\log|\operatorname{disc}E|/e,\ D_0=(\log12)/2,\ I_m=m(m+1)(m+2)/6$,
now with $m$ the even symmetric degree. Given the claimed common display,
centering $i-m/2$ in the orders $m\tau+a'(i-m/2)$ yields the rank excess
$e(m+1)mR_X$ and the square excess $e(m+1)m^2Q_X+dI_mQ_0/2$. The trace is
positive on the support of nonzero $a'$, so the orders are nonnegative. The
finite contact cut needs $dC_p+\Delta_p Q_0$ with the overlaps from I and
$\sum\Delta_p=d(D-D_0)/2$. This agrees with the relative different calculation.
The required volume is

$$
V_*=dI_m\{V+\delta-(C+\delta)/2+R_0U\}
+e(m+1)m^2(C_X+DQ_X/2),\quad \delta=(D-D_0)Q_0/2.
$$

Here $U$ is the finite representative correction, and $V,S$ are the integrated
lower rates and flag charges of the companion, in log units.

For a fixed ordered test, adding the shift and fee upper bounds in lines
1908–1910 cancels the width. Comparing with the loss lower bound cancels the
old cost and log scale. The three errors vanish with tolerance because the
estimates concern the **same** readings. The coefficient of common graph
rescaling is the rank excess less $e(m+1)m R_X$, hence zero. At fixed row index
a square root of the residual Gram form can be approximated at all archimedean
places by lattice rounding as the common denominator grows. Only then is the
row index taken to infinity. In the determinant limit, $\sum(i-m/2)(2i-m)=I_m$,
and symmetry kills the centered log binomial. Thus $G_m$ and $U$ cancel.
Substitution of the square excess cancels the $DQ_X$ term and combines
$DQ_0/4-\delta/2=D_0 Q_0/4$. Dividing by $dI_m$ gives

$$
V-2S\le R_0 H+\mathcal A/2+C/2+(\log12)Q_0/8+14\epsilon .
$$

Indeed $(m+1)m^2/I_m<6$ and $e/d=2$, so the trace error contributes below
$12\epsilon$ and the presentation allowance at most $2\epsilon$. These
constants survive changes of field and degree. The common trace and positive
tolerance can now be removed. The archimedean integral and local minima match
the calculation in I with the coarser losses $1,1/2$ at inactive 2,3 and zero
at the other inactive primes. The same nine bounds follow even taking
$K_0\le.40664$. This verifies the algebra **conditional** on the presentation,
volume and simultaneous comparison estimates.

### Strongest attacks and remaining dependencies

For the long comparison I tried to exploit the universal quantifier over jets
at null flags, a negative determinant or an extra metric scale after padding.
The integral-slope bound, reversed second row and cancellation of $2\log n$
rule these out. I found no problem in that specialization.

For the short comparison the critical issue is choosing one index for every
allowed matrix and ordered vector, followed by a fixed past and arbitrarily
late compatible stages. A per-matrix estimate would be insufficient. For
instance an error array with rows two choices, columns two matrices and entries
$\left(\begin{smallmatrix}0&2u\\2u&0\end{smallmatrix}\right)$, $u>0$, permits a
good choice for each matrix and forbids a common choice with error at most $u$.
This illustrates the quantifier issue. It is **not** a counterexample to the
cited selection lemma. The companion explicitly asks for the stronger assertion
(lines 2451–2496).

I checked the following details of §5. The predictor difference has slope
$-\mathcal R$ by rank balance. A convex function vanishing at zero with
endpoint values bounded in modulus by $K$ on $[-A,A]$ has modulus at most
$zK/A$ for $0\le z\le A$, by using the two chords through zero. The
continuation allowance $4n(\eta_s+G^{-10})$ is below $\xi_s/2$ for large $G$ at
$\eta_s=\xi_s/(16n)$. The final factor $12(2n+2)\xi_s=u$ is correct. The
backward fee choices work if each budget is finite and depends only on the
later coordinates. The prefix charges sum to $\mathcal R\log b_j$ if $b_j$ is a
unit off the common support. The old rate is reimbursed if the
supplementary-place comparison holds. The error $2s_{\mathcal T}\epsilon+3\xi$
then fits the stipulated tolerance. An unbounded set meets finitely many
eventual conditions. Two unrelated unbounded sets need not meet, so the
fixed-past conclusion is important.

The following proof obligations are **unresolved in this review**. The
companion describes estimates and gives source pointers. I did not find enough
proof in the packet to establish them independently. In particular the cited
Lean modules are absent.

- The exits, scalar rows, shifts and frame must realize the specified profiles
  with the simultaneous error bound in the choice lemma (lines 1675–1800). This
  uses ShiftClusters, ShiftBalanced, ScalarBuiltBoard, UpGrowing and the norm
  estimates in the companion index. The moment identities alone give no bound
  on the energy difference or the log frame norm.
- The local cuts must be realized by one integral row and one threshold for
  **every** finite superset, including the transformed local trial readings, as
  used from UpNetVolume:23, UpReady and UpRequests. Matching scalar costs
  numerically does not establish this transfer.
- The prime supply, phase synchronization and grid bounds must hold together
  under the prescribed ordering of choices. In particular UpFinalPlanBounds,
  UpFinalJointMid, UpFinalFillMenu:2216 and UpFinalJointPick:25 must give the
  one-index result for every integral invertible $L$ of bounded size with
  integral inverse and every ordered $h'$ in the box. The convex chord estimate
  alone does not imply it.
- The passage to a fixed old list with unbounded later time
  (UpFinalCloseQuant:319,463), uniform local comparison (UpChebPriceDebit:182),
  compensation outside the common support (UpChebPriceMean:20), fee estimate
  (UpAverageFee:30) and realization of the common tests (UpChebRunSupply,
  UpChebTrial, UpChebEnd) carry the remaining simultaneous estimates. Neither
  the interface of Spectral.inequality nor the conditional theorem
  height_of_trials supplies the antecedent.

I found a definite obstruction to the **direct specialization** proposed for
scrutiny, witnessed already by the nonrational flag. The companion itself
invokes separate results. The missing proof coverage above is no evidence that
those results are false. I found no mathematical counterexample to the
companion's stated restricted bound.

## Checklist for both routes

Each column gives a verdict within the scope of the corresponding implication.
The first ten rows cover the subject checklist. The following rows make the
canonical failure modes and named patterns explicit.

| Check | Written route | Companion route |
|---|---|---|
| Quantifiers and scope | Holds at the stated cutoffs and stability margins. The weak estimate includes all $N\ge2$. | Holds for the conditional long comparison and restricted triple algebra. The latter requires both neighbours and the height cutoff. |
| Circularity | No use of the full target or equivalent result detected. The interval's powerfulness is a contradiction hypothesis. | No circularity detected. TrialRoute is an explicit extra premise of the height implication. |
| Model and convention changes | The relative frame, evaluation, height and half-mass conventions match after the descent above. | The rational input matches under normalized weights. Direct transfer to the quadratic comparison fails. |
| Finite and statistical overreach | No inference from sampling. Finite endpoint tables remain separate. | No inference from the length-13 example to other rows. The trial mean requires simultaneous choices. |
| Uniformity | All local constants are uniform in $N$. The long coefficients depend on $m$. In H field and profiles are fixed at the indicated intermediate limits. Earlier uniform analytic estimates are external. | The long coefficients depend on $m,q,b,u_i$. The trace cutoff and $14\epsilon$ are controlled. The uniform joint selection is unverified. |
| Extremal conclusions | Ties and the bound on $b_*$ were checked in the actual units. No unproved sharpness claim needed. | Peak ties are harmless. The integer tests only need bounds. I checked the maxima at 13 in the original weighted units. |
| Consequences and composition | (1), (2), (3), the restricted matrix and (6) follow under the two H premises. The target statement would require additional work. | The long inequality follows under the Beal premise. The small table follows under the additional comparison. A complete proof of TrialRoute is outside the evidence verified here. |
| Computation | Independent hand bounds on costs and rates. No computational verdict on the searches or gap tables. | Independent hand bounds, including a concrete 13-row check. No formal proof or large computational claim verified. |
| Reproduction | No executable evidence used. Reproduction claims about source programs are outside scope. | No rerun or kernel assertion. The formal extracts are text only. |
| Source and verdict fidelity | Theorem statements and the selected applications checked. Proof depths distinguished above. | The universal declaration and the conditional uses were checked separately. Missing imports remain explicit. |
| Almost all upgraded to all | Absent. The global asymptotic inputs enter for fixed data before taking the limit. | Absent from the verified deductions. The common trial selection is an open obligation here. |
| Induction presupposing termination | Absent. Local divisions use finite layers or complete separated limits. | Absent. The integer jet induction and finite basis recurrence terminate. No certificate recursion audited. |
| Probabilistic or averaging heuristic | Absent in the application. The underlying joint law and positive mean have explicit uses with nonnegative losses. | No heuristic suffices. The price calculation is conditional on the same family throughout. |
| Circular use of an equivalent claim | No such assumption found. The two H statements are general height results. | No such assumption found. A trial experiment is a separate mathematical assertion. |
| Exceptional sets dropped | Absent. Ramified primes, simple factors and all zero-weight contacts retained. | Absent in the checked bounds. The restriction rules out simple neighbours at large primes by hypothesis. |
| Finite verification extended past coverage | Absent. The infinite tail uses a separate slope argument. | Absent. The infinite tail uses the analytic estimate. Finite ranges are expressly limited. |
| Relaxed or averaged convergence substituted | The field identities and scale cancellations transfer back to the original rows. Earlier existence results remain external. | Conditional transfer via the dyadic profiles and graph limit. The actual common construction remains unverified. |
| Model-class transport instead of entailment | No classification claim. The hypotheses of the actual independent-order theorem were tested. | The integer-flag obstruction refutes direct matching. I claim no logical independence theorem. |
| Infinite family inferred from finitely many instances | Absent. Each fixed data set enters the general theorem. | Absent for the rational input. Uniform selection over all bounded matrices needs the cited stronger lemma. |
| Extremal units | Checked $9/20,9/4$ and exact reciprocal overlaps. | Checked weighted maxima and the effect of a peak of exponent one in the required units. |
| Consequence sentences | The deductions to the inequalities and implications at the cutoffs were checked separately. | The conditional estimates cannot certify search coverage or the construction of their antecedent. |
| Carry hypotheses | Carried the orbit size, selected orders, flag support, ramification and stability. | Carried the strict margin, integral padding, prime normalization, restricted triple and ordered tests. |
| Composition inherits unproved premises | H reliance retained. G's local clauses checked in the consumed scope. | Formal theorem, imported normalization and additional short-block obligations retained explicitly. |
| Reproducibility notes | Inapplicable to this non-executable review. No success count claimed. | Inapplicable for the same reason. No build or replay asserted. |
| Verifier quotations | Inapplicable. Standing text and other reviews excluded. | Inapplicable. No quotation of an external ruling. |
| Verdict words in full | Observed. | Observed. |
| Certified brackets and caps | No capped routine used. Explicit positive log remainder. | No capped routine used. The cutoff argument proves convergence independently. |
| Harness with no failing input | Inapplicable. No harness used. | Inapplicable. No harness used. |
| Gate reading caches | Inapplicable. No gate invoked or relied upon. | Inapplicable. No gate invoked or relied upon. |

No correlated sample is treated as independent evidence. The external preprints
and formal extracts share ideas and dependencies. Agreement between constants
provides a cross-check of normalization only.

## Verdict and limitations

**Written route — refutation-failed** for the specified applications of H
Theorems 2.1 and 10.2. I found no concrete mathematical dispute with the
external results in the inspected material. This relies on those exact
literature premises with partial proof coverage. A requirement for an
independent proof of the entire external chain would remain unmet.

**Companion long route — refutation-failed** for the deduction assuming the
stated Beal spectral premise and normalized place conventions. **Companion
short route — refutation-failed** for the numerical deduction from the
specified simultaneous comparison. For a purported standalone proof from the
Beal interface alone, **proof defective; statement unresolved**. The extra
trial antecedent remains unverified from the extracts. I give no adverse
verdict on the correctness of unseen modules. The written route supplies the
restricted estimate independently of that trial antecedent, subject to its own
H premises.

This is a focused examination. No source code was executed. I make no claim
about the Lean toolchain, manifest, axioms, proof checking, finite search
coverage or a whole-problem result. There are no consumed native claims or
pending batch dependencies. Independent grading is separate.
