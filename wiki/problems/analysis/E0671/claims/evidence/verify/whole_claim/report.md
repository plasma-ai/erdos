---
name: problems/analysis/E0671/claims/evidence/verify/whole_claim/report
title: "Problem 671 — review of the square-sample argument"
desc: |
  Review for Problem 671. Both answers use the same array with $k^2+1$ sample values at stage $k$.
created: 2026-12-22T05:14:56Z
updated: 2026-12-22T05:14:56Z
---

# Problem 671 — review of the square-sample argument

***

## Subject

**Reviewer.** Independent written-proof reviewer (GPT-6), in a fresh isolated
context, with no role in writing or developing the subject. The charge was to
refute the whole argument, including its application to both questions.

**Examined 2026-12-22 05:08:42 UTC.** The text was frozen on 2026-12-22 at 04:59:44 UTC.
I read the Statement of `wiki/problems/analysis/E0671/_index.md` and the Claim
of `wiki/problems/analysis/E0671/claims/2026_07_24_quietmethod.md` in the supplied
extraction `subject.md`. The proof was the supplied `quiet.pdf`, the original
Japanese [square-sample manuscript](https://quietmethod-erdos671.gintsuta-kobo.chatgpt.site/erdos-671-square-samples-proof.pdf)
dated 24 July 2026, §§1–8, pp. 1–8. The examination concerns the two questions
for real continuous functions and the construction with $N_k=k^2+1$. The
convention is $n$ distinct real nodes per row and interpolation in degree at
most $n-1$. All independent derivations and tests are below. There is no
computational input, code or rerun requirement.

## Independence and reading limits

The allowed and actual reading consisted of the unchanged frozen extraction,
the entire Japanese proof and the review rules in `verification.md`. I used the
supplied text of the two repository sections, without consulting a live tree.
I saw no private rationale, status information about the claim, other reviews
or substantive communication about the mathematics. There was no outside
search. Neither the web tab mentioned by the Claim nor the cited Mathlib file
was supplied as a separate reading copy. I checked the mathematical description
against the manuscript and independently proved the approximation fact used
below. I cannot verify the tab's wording or the external formal declaration.

## Restatement

One can fix a triangular array before seeing any function. For every integer
$n\ge1$ its row $X_n$ has exactly $n$ distinct elements of $[-1,1]$. With
$\ell_a$ the row's cardinal polynomials, put
$\lambda_n(x)=\sum_{a\in X_n}|\ell_a(x)|$ and
$L_nf(x)=\sum_{a\in X_n}f(a)\ell_a(x)$. Then

1. For every $x\in[-1,1]$, every finite threshold and every starting index,
   some row at or beyond that index exceeds the threshold in $\lambda_n(x)$.
2. For each $f\in C([-1,1],\mathbb R)$ there is at least one $x_f\in[-1,1]$ with
   $L_nf(x_f)\to f(x_f)$ over all positive integers $n$.

The second question asks for this conjunction. Applying the first property
at the point from the second gives the first question for the very same array.
The proof also claims a selected-row error of at most
$3\|f\|_\infty/k+\omega_f(1/k)$ at stage $k\ge2$, where $\omega_f(h)$ is
the supremum of $|f(u)-f(v)|$ on the domain with $|u-v|\le h$.

## Weakest steps and independent derivations

The starting identities in §2 hold for each row. The product
$\prod_{b\ne a}(x-b)/(a-b)$ has the prescribed values and degree $n-1$,
including the empty product for $n=1$. A polynomial of degree at most $n-1$
vanishing at all $n$ nodes is zero. Thus the interpolant reproduces that
space, $\sum_a\ell_a=1$, and $\lambda_n(a)=1$ at a node. Continuity gives
a small closed neighborhood with $\lambda_n<2$. For any polynomial $p$ in
the space, the error is bounded by
$(1+\lambda_n(x))\|f-p\|_\infty$ by applying $L_n$ to $f-p$.
Putting $E_j(f)=\inf_{\deg p\le j}\|f-p\|_\infty$ and taking the infimum
gives (1) without assuming existence of a best approximant.
Exact degree for the output would fail even for constant data when $n>1$.
The convention in the extraction agrees with §2.

### 1. One pair row must work at many targets simultaneously (§3, (3)–(8))

For each row $e=\{r,s\}$, $r<s$, keep $B_e=Z\cup D_e$ as in the proof.
There is room in $(-1,1)$ outside $\overline U$ and the finite targets for
the $n_e-|Z|-2$ extras in every application. Choose the same $c_*\in U$
and distinct real offsets $\xi_j$ for all rows. For a target $z$ assigned to
$e$, write $d=\xi_r-\xi_s$,
$R_0(w)=\prod_{b\in B_e\setminus\{z\}}(w-b)$,
$Q=R_0(z)/R_0(c_*)$ and $u=Ad/Q$. Both evaluations are nonzero.
Set $y=z+tu$ and move all other targets of this row by their own prescribed
displacements, leaving unassigned targets fixed. Write $R_t$ for the product
over those remaining nodes with their actual positions. All velocities are
finite once the stage is fixed. Distinct limiting positions stay separated for
small $t$, and the exceptional sample pair has separation $t|d|>0$.
The common samples $c_j=c_*+t\xi_j$ all stay in $U$.

I tested the coefficient limits on **whole shrinking intervals** by forming
$P_t(w)=(w-c_r)(w-c_s)(w-y)R_t(w)$. Uniformly for $|x-z|\le t^2$,

$$
P_t(x)=-tu(z-c_*)^2R_0(z)+O(t^2),\qquad
P'_t(c_r)=td(c_*-z)R_0(c_*)+O(t^2).
$$

In $P_t(x)/((x-c_r)P'_t(c_r))$ the factor
$(z-c_*)(c_*-z)$ cancels the negative sign. The result is
$uQ/d+O(t)=A+O(t)$. Interchanging $r,s$ reverses the sign of $d$ only in
the derivative, giving $-A+O(t)$. For a node tending to any other
$b\ne z,c_*$, the denominator tends to $(z-b)P'_0(b)\ne0$, so its
coefficient is $O(t)$. The identity for the sum gives $1+O(t)$ at $y$.
This also checks that moving other targets in the same row does not change
the limiting coefficients.

The sum of absolute coefficient errors, counting **all** remaining coefficients
against zero, tends to zero. The norm of the limiting vector is $2A+1>A$.
Choose $t$ for the full sum below $\epsilon/2$ at the centers, the strict
lower bound and $|y-z|<\rho/2$. Controlling only the three errors would
not suffice. The preceding total-sum limit on p. 3 supplies precisely this
choice. Finiteness allows one $t$ for all targets and rows even if some
$|Q|$ are extremely small. For every other pair row $z$ is still a node.
After fixing $t$, continuity preserves the full error below $\epsilon$,
$\lambda\ge A$ in the assigned row, $\lambda<2$ in all other pair rows and
$|x-y|<\rho$ on a common nondegenerate closed $J_z\subset O_z$ around $z$.
The strict version for other rows handles the word “only” on p. 6 even
at $k=2$, where $\le2$ alone would allow equality.

Applying the error vector to the nodal data costs at most
$\epsilon\|f\|_\infty$. The terms left after subtracting $f(x)$ are
$A(f(c_r)-f(c_s))+f(y)-f(x)$. The second difference costs at most
$\omega_f(\rho)$. This proves (4) for every $f$ without selecting any
node or interval in response to $f$.

### 2. Exterior growth and local stability must coexist (§4, (9)–(10))

In the application $V$ is a nonempty finite union of disjoint nondegenerate
closed intervals inside $(-1,1)$. Choose distinct interior points $y_j$,
one per component, and $n-m-2$ additional distinct interior points, giving
$F$ of size $n-2$. Choose a further interior $c$ outside $F$. For
$D=[-1,1]\setminus\operatorname{int} V$, put $d_b=\operatorname{dist}(b,D)>0$
for $b\in F\cup\{c\}$. Take $0<\delta<d_c/2$ small enough to avoid $F$ at
$c+\delta$. For all $x\in D$,

$$
|\ell_c(x)|\ge
\frac{d_c}{2\delta}\prod_{a\in F}\frac{d_a}{|c-a|}.
$$

The numerator after factoring out $1/\delta$ is a positive constant independent
of $\delta$. Hence one choice beats $H$ simultaneously in every gap, at
component boundaries and at $\pm1$. Taking absolute values prevents any
cancellation with the neighboring coefficient. After that choice each $y_j$
is still a node. Shrink inside its component around $y_j$ for $\lambda<2$.
Even a very small available radius suffices.

**Scope of the auxiliary wording.** The ambient interval matters. Page 4
does not repeat it in the opening line of Lemma 2. If arbitrary closed
intervals in $\mathbb R$ were intended, $V=[2,3]$, $H=2$, $n=3$ would
contradict (9) at every node of $X\subset[-1,1]$. An empty union likewise
fails for $H>1$. Neither case occurs in §5.3. Also, if $Z$ were empty
and $U=(-1,1)$ in Lemma 1, extras outside $\overline U$ could be impossible.
In that vacuous case one may choose the samples in $U$ and complete each
row arbitrarily since there are no target inequalities. In §5.2 the targets
are nonempty and the sample interval is separated from them. These issues
do not affect either question.

### 3. Row counts, coverage and convergence of the entire sequence (§§5–8)

Start with one interval in $(-3/4,-1/4)$, $\nu_1=0$ and
$\overline U\subset(1/4,3/4)$. At stage $k$ let $p=|\mathcal C_{k-1}|$,
$q_k=\binom{k^2+1}{2}$ and $m_k=pq_k$. A finite integer
$s_k\ge\max(\nu_{k-1}+1,m_k+2)$ always exists. The rows
$\nu_{k-1}<n<s_k$ need $p$ nodes before arbitrary distinct completion.
Initially $p=1$ and even $n=1$ works. Later $\nu_{k-1}\ge p+2$ by the
previous completed stage. Choose one interior node per current interval
and shrink about it after each such row. Finite repetition preserves all
earlier bounds on the retained intervals, with positive length and the same
number of parents. With no fillers take the parents unchanged.

Each retained parent can fit $q_k$ disjoint target neighborhoods of diameter
at most $2^{-k}$ with closures inside it. There are $m_k$ targets but only
$q_k$ pair rows. Each row serves one target in **every** parent and has
room for all $m_k$ target nodes plus the two samples by the lower bound on
$s_k$. Use a bijection onto $s_k,\ldots,s_k+q_k-1$, with
$A=k$ and $\epsilon=\rho=1/k$. The preliminary intervals have $m_k$ disjoint
components in their union $V_k$. The exterior row $\nu_k=s_k+q_k$ has
at least $m_k+2$ nodes. Its shrinkage retains one interval per target,
so $|\mathcal C_k|=m_k$ and the induction closes. The successive blocks
$(\nu_{k-1},\nu_k]$ are finite, contiguous and nonempty. In particular
$\nu_k\to\infty$ and every integer row is supplied exactly once.

Write $W_k=\bigcup\mathcal C_k$. Since $W_k\subset V_k\subset W_{k-1}$,
each point in $\bigcap_k W_k$ belongs to exactly one final child per stage
and has $\lambda\ge k$ in that child's pair row. A point missing $W_j$ misses
$V_k$ for **every** $k>j$ and has $\lambda_{\nu_k}(x)\ge k$ in each corresponding exterior row.
This handles points discarded in the last shrink, even if the exterior
estimate says nothing about them at the stage of discard. The witnessing
indices increase with the blocks. This proves (12) with no exceptional set.

Now fix any real continuous $f$ and put $M=\|f\|_\infty$. Sort the $k^2+1$
sample values with multiplicities. The $k^2$ nonnegative gaps telescope
to at most $2M$, so at least one is $\le2M/k^2$. Its indices are distinct
even for ties and $M=0$. Every shrunken parent offers the resulting label.
Thus one can follow these labels down the final closed intervals. Their
nested intersection contains the supremum of their left endpoints, and
diameters $\le2^{-k}$ give uniqueness. Call that point $x_f$.

At $x_f$, (4) bounds the selected-row error by $k(2M/k^2)+M/k+\omega_f(1/k)$.
Every filler bound survives on that child, every other pair row is bounded
there by (5), and the exterior bound there is (10). Consequently (1) gives
(15) for each of these remaining rows. Monotonicity of $E_j$ in the degree
gives a single check on the entire block,

$$
\max_{\nu_{k-1}<n\le\nu_k}|L_nf(x_f)-f(x_f)|
\le\max\{3M/k+\omega_f(1/k),\ 3 E_{\nu_{k-1}}(f)\}\longrightarrow0.
$$

The approximation step is justified below. No constraint on block growth
or on the speed of uniform continuity is needed. Property (12) applies also
at this $x_f$.

In §8 the same calculation for positive $A_k,\epsilon_k,\rho_k$ and integers
$N_k\ge2$ bounds selected errors by
$2MA_k/(N_k-1)+M\epsilon_k+\omega_f(\rho_k)$. The limits $A_k\to\infty$,
$\epsilon_k,\rho_k\to0$ and $A_k/(N_k-1)\to0$ suffice with the same construction and exterior heights tending to infinity.
On the intersection, the assigned rows then have $\lambda\ge A_k$. For $A_k=k$,
the square choice gives $A_k/(N_k-1)=1/k$. The ratio of the two indicated
pair counts is $(k^2+1)/(k(k^3+1))$, tending to zero. The count concerns
the rows used by this pair enumeration. No optimality follows.

## Strongest attack

I tried to force an assigned interval to contain the shifted node itself.
For $A>1$ that would contradict (3) because $\lambda(y)=1$. More generally
at $x=z+tv$ the same product calculation gives limit $(u-v)Q/d$ for
the first coefficient. In particular $v=u$ annihilates it. Limits at the
center cannot justify a fixed interval as $t\to0$. The attack fails because
p. 3 fixes the common $t$ first and then chooses the neighborhoods. The
$t^2$ calculation above exhibits a working scale. Later shrinkage preserves
the estimates, and the next stage never demands a positive minimum width.
This distinction is essential to reading the Claim's coefficient description.

A second attack was to choose a function with such slow continuity that
$k\omega_f(|c_r-c_s|)$ need not vanish. The estimate never uses that
quantity. It uses the actual gap between a pair of real **values**, among
all the labels present at each parent. Neither that pair nor its point has
to be common to different functions.

## Premises and reading depth

- **Local dependencies.** None. Reading §§1–8 and the Claim, including its
  consequences, revealed no consumed native claim, pending standing,
  batch order or unstated conjecture. The two construction lemmas are
  internal. I verified their proofs in the full ranges used above and
  checked the written proof of the main theorem through its application to
  the frozen Statement.
- **Elementary foundations.** The allowed background is ordinary real
  analysis and interpolation. I checked the products, root-count argument,
  polynomial reproduction, pointwise norm estimate and nested-interval
  application above. A real continuous function on the compact interval
  is bounded and uniformly continuous, so $M<\infty$ and
  $\omega_f(h)\to0$ as $h\downarrow0$ (§2, pp. 1–2 and §7, pp. 6–7).
  These are standard compactness facts used at their stated strength.
  Indeed, unbounded data would give a sequence with values growing in
  magnitude and a convergent subsequence of arguments, contradicting
  continuity. Failure of uniform continuity gives pairs tending together
  with differences bounded away from zero and the same contradiction
  along a subsequence. No further literature premise is needed.
- **Weierstrass approximation.** Page 7 after (15) uses uniform polynomial
  approximation of real continuous functions on $[-1,1]$. The extraction
  names Mathlib, 24 September 2026, `Mathlib/Topology/ContinuousMap/Weierstrass.lean`,
  lines 90–96, `exists_polynomial_near_continuousMap`, for the assertion
  that for real continuous $f$ on $[a,b]$ and $\eta>0$ a real polynomial
  approximates $f$ in supremum norm within $\eta$. I read the stated premise
  and its application. The external file and its proof are **unread**.
  I discharge the required case independently here so the mathematics does
  not depend on the accuracy of that reference.

For $r\ge1$, $t=(x+1)/2$, let
$w_j=\binom rj t^j(1-t)^{r-j}$ for $0\le j\le r$. The weights are nonnegative
and sum to one. Differentiating $(1-t+ts)^r=\sum_j w_js^j$ once and twice
at $s=1$ gives sums of $jw_j$ and $j(j-1)w_j$ equal to $rt$ and
$r(r-1)t^2$. Hence
$\sum_jw_j(2j/r-1-x)^2=4t(1-t)/r\le1/r$.
The polynomial $p_r(x)=\sum_jw_j f(2j/r-1)$ has degree at most $r$.
For $h>0$, the total weight at distance greater than $h$ from $x$ is
at most $1/(rh^2)$ by the square bound. Splitting at $h$ gives
$\|p_r-f\|_\infty\le\omega_f(h)+2M/(rh^2)$. Choose $h$ small, then $r$
large. This proves $0\le E_r(f)\to0$, including the endpoints, with no
assumption on a convergence rate.

## Checklist

### Problem-specific audit

| Item | Finding |
| --- | --- |
| Quantifiers and scope | Satisfied. One array works for all $x$ for the limsup and yields a point of full convergence for each real continuous $f$. Initial rows, endpoints and ties are covered. |
| Circularity | Clear. Parent counts follow from the completed previous stage. The choices using $f$ occur only after the array exists. |
| Model and convention changes | Clear. Positive separations produce actual distinct nodes. The limiting vector only controls a finite row's errors. The degree convention is explicit. |
| Finite and statistical overreach | Clear. Each stage is arbitrary and finite. The sorted-gap estimate is deterministic, with no independence assumption. |
| Uniformity | Satisfied. The small parameters may depend on all finite stage data. The resulting inequalities hold throughout the retained children for all $f$. The block bound controls every index. |
| Extremal conclusions | Satisfied. The infimum is finite by $p=0$. No minimizer is used. Supremum norms are finite, exterior distances are positive and the limsup is witnessed in the actual Lebesgue function. |
| Consequences and composition | Satisfied. Both the selected and remaining rows converge at the same point. The stronger question implies the weaker there. The square count and error follow separately. |
| Computation | Inapplicable. Only exact symbolic inequalities are used. |
| Reproduction | Inapplicable. There is no computed evidence or claimed run to reproduce. |
| Source and verdict fidelity | The mathematical content agrees with the Japanese proof under the neighborhood and domain qualifications above. The tab attribution and external formal text are unchecked. No verifier ruling was supplied or relied on. |

### Canonical failure modes

| Mode | Finding |
| --- | --- |
| Almost all upgraded to all | Absent. Membership or first exclusion covers every point. |
| Induction presupposing termination | Absent. Each block needs finitely many choices and has enough nodes by the previous invariant. |
| Probabilistic or averaging heuristic | Absent. The least gap is bounded by the arithmetic mean of a known telescoping sum. |
| Circular use of an equivalent claim | Absent. All estimates come from products, finite choices and elementary approximation. |
| Exceptional sets dropped from density arguments | Inapplicable. There is no density argument. |
| Finite verification beyond base cases | Absent. The count and estimates are proved symbolically for arbitrary stages. |
| Relaxed or averaged convergence | Absent. The bound is on the actual full block at a single fixed point. |

### Named patterns

| Pattern | Finding |
| --- | --- |
| Model-class transport instead of entailment | No axiom extension to classify. Direct interpolation identities and the pointwise implication establish the claimed transfer. |
| Uniformity from finitely many instances | Absent. Only the within-stage choices use finiteness. Constants implicit in the product expansions may depend on the stage. |
| Extremal claims in their own units | Checked directly in $\lambda_n(x)$, supremum error, real sample gaps and pair counts. No sharpness claim is needed. |
| Consequence sentences | Checked in (11)–(15), the implication between questions and the §8 count comparison. |
| Carry hypotheses of quantified arguments | Satisfied. Distinctness within rows, nonempty finite interior families, positive tolerances, sufficient row sizes and real bounded data all hold where used. |
| Composition inherits unproved premises | Clear for both questions. The internal lemmas apply in their required domains and the approximation premise is derived above. |
| Reproducibility notes | Inapplicable. No such claims. |
| Verifier quotations | Inapplicable. No earlier assessment is part of the subject. |
| Verdict words spelled in full | Satisfied below. |
| Certified brackets and exhaustion | Inapplicable. No numerical routine or cap. |
| Harness with no failing input | Inapplicable. No test harness. |
| Gate reading caches | Inapplicable. No gate or cached result enters the argument. |

## Verdict and grading

**refutation-failed** for the written proof of both affirmative answers to
Problem 671 and the stated $k^2+1$ construction. The domain caveat on Lemma 2
concerns an unrestricted reading outside its applications. This finding
covers the frozen mathematical argument only. It does not certify external
source wording, a formal proof or a grade. A separate grader must assess this report.
