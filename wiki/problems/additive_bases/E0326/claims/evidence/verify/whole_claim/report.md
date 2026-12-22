---
name: problems/additive_bases/E0326/claims/evidence/verify/whole_claim/report
title: "Whole-statement review of Problem 326 and Theorem 1.1"
desc: |
  The reviewer gave Theorem 1.1 a verdict of refutation-failed on
  22 December 2026 UTC with explicit integer choices and shift counts.
created: 2026-12-22T03:49:40Z
updated: 2026-12-22T03:49:40Z
---

# Whole-statement review of Problem 326 and Theorem 1.1

***

## Subject and independence

I am the independent mathematical reviewer (GPT-6). I received this subject
in a fresh context under a charge to refute the whole argument. I did not
construct it, collaborate on it or previously use it. I examined the
extraction frozen on 2026-12-22 at 03:38:05 UTC, beginning my examination on
2026-12-22 at 03:39 UTC. My allowed and actual mathematical reading was the
unchanged packet below. I read the review contract in **verification.md**.
I saw no private argument, advocacy, prior or sibling assessment, standing
text or outside search result. I used no working-tree version or external
source.

- **subject.md** supplies the Statement and Formulation extracts from
  **wiki/problems/additive_bases/E0326/_index.md**, lines 25–33, 35–38 and
  45–47, and the Claim through the counting assertion from
  **wiki/problems/additive_bases/E0326/claims/2026_05_20_bhalla.md**,
  lines 35–47. The target is the 17 April 2026 asymptotic formulation.
- The same packet gives the setting, theorem, proof pointer and finite
  lemma summaries from **theorem_1_1.md**, lines 17–58, and **_index.md**,
  lines 66–87, in the directory
  **bhalla_2026_regularly_thin_minimal_asymptotic_basis_order**
  under **library/additive_bases/**.
- I read all 17 pages of the supplied print of Aron Bhalla,
  *A Regularly Thin Minimal Asymptotic Basis of Order Two*, edition linked
  on 14 June 2026 by the source card above. Page references below use that
  print. I inspected the two images of the question extracts from
  Erdős and Graham, *Old and new problems and
  results in combinatorial number theory* (1980), printed pp. 47–48,
  identified by **_index.md** in the directory
  **erdos_1980_old_new_problems_results_combinatorial_number_theory**
  under **library/number_theory/**.
  The PDF and image names are packet aliases. The extraction does not give
  separate in-repository asset paths for them.

The subject includes the claimed minimality, covering, bounded counting
error and enumeration limit. All independent derivations and witnesses
are here. No mathematical computation, program, build or data input is
involved.

## Restatement

There should exist a real constant $C>0$, an infinite set $A$ of positive
integers and a threshold $N_0$ such that every integer $n\ge N_0$ is
$x+y$ for some $x,y\in A$, repetitions allowed. For every proper subset
$B\subsetneq A$ and every threshold there should be a larger integer
outside $B+B$. In fact, for each $a\in A$ the construction claims
infinitely many distinct sums having exactly one unordered representation
in $A$, using $a$. With $A(x)=\#\{a\in A:a\le x\}$, one fixed bound should
control $|A(x)-C\sqrt x|$ for all sufficiently large real $x$. In the
increasing enumeration $a_1<a_2<\cdots$, the consequent claim is
$a_k/k^2\to C^{-2}>0$. Existence of one such $C$ suffices.

The p. 47 extract distinguishes the earlier question about every $n$ from
the subsequent minimal-basis question. The p. 48 extract states the
negative conjecture and asks about subsets whose ratio fails to converge.
Under the packet's asymptotic convention the constructed set also defeats
that universal subset assertion, since its only subset still a basis is
itself. This review does not infer a requirement of coverage from the
first integer, or an equivalence of the two historical questions in
arbitrary conventions.

## Three weakest steps and independent derivations

### 1. Integer seams and simultaneous survival (Lemma 4.1, pp. 7–8)

There is a genuine omission in how the parameters are specified. The
expressions $3\delta T$ and $\rho GH$ have to place the endpoints on the
integer lattice. The complementary-centre convention on p. 2 alone does
not do this. For example, take $\delta=1/200$, $G=100$,
$\gamma=10^{-6}$ and $T=(200m+1)^2$. The displayed smallness condition
holds, yet for every integer shift the lower endpoints have fractional
part $1-3/200$ and the upper endpoints have fractional part $3/200$.
Even empty forbidden sets give no integer endpoints by those formulas
with that choice.

The attack does not defeat the existential construction. One can keep
these three constants and take all the freely chosen heights to be
squares of multiples of 200. Such heights exceed every finite lower
threshold. Then $3\delta T$, $B_\rho$ and $\delta T$ are integers.
Even the full lemma for **every sufficiently large integer** $T$ follows
with the printed endpoint formulas by taking the auxiliary parameter
$\delta=\lfloor T/200\rfloor/T$ separately for each $T$. It lies in
$[1/400,1/200]$ for large $T$. The same fixed $G,\gamma$ work throughout
this interval since $(4G+10)\gamma<1/400$. Only $\gamma$ and the seam
bound are required to be absolute in the conclusion. These integrality
choices are my explicit justification of the omitted detail.
If $T$ in the lemma is read as real, the integer seam starts at
$\lceil2T\rceil-H$. The two copies of $T$ in the grid centres can
then be replaced by the complementary integer halves of $\lceil2T\rceil$.
This changes positions by at most one, absorbed by the strict linear
margins below. The epoch applications use only integer squares.

Write $H=\lfloor\gamma T\rfloor$, $p=\lceil\sqrt{2H}\rceil$. For large
$T$, $p^2\le4H$. The lower grid has displacement from $T$ between
$-4\delta T-4H$ and $-2\delta T+(4G+4)H$, so is strictly in $(T/2,T)$.
The upper displacement is between $2\delta T-(4G+1)H$ and
$4\delta T+4H$, hence the upper grid lies in $(T,2T)$. In a given copy
the opposite shifts and offsets cancel. For $0\le t<2H$ divide
$t=mp+r$ with $0\le m,r<p$. Taking $d=m-r$ gives exactly
$2T-H+t$ in (4.1), since $|d|<p$.

For one fixed pair each forbidden endpoint rules out at most one integer
shift on its own side. There are $2\lfloor\delta T\rfloor+1$ shifts.
Thus the bad fraction is $O_{C_F}(T^{-1/2})$ uniformly in the chosen
$\delta$. Four independent shifts give $O_{C_F}(T^{-2})$ for failure in
all copies. There are at most $(2p+1)p=O(T)$ pairs, so a union bound
leaves a successful choice for all large $T$. The eight progressions
have $O(\sqrt T)$ total size and spacings $p,p+1\ge\sqrt{2H}$. A shell
meeting them has length $O(\sqrt T)$, giving an absolute shell bound
independent of $C_F$. Only the threshold depends on $C_F$.

### 2. External protected points and collisions of labels (pp. 2–7)

For Lemma 2.1, one can index layers by all subsets of $\{1,\ldots,M\}$
and put a layer in $\Gamma_i$ exactly when its subset contains $i$.
The subset $J$ separates disjoint $I,J$. The printed probability proof
also works because the at most $3^M-1$ nonempty assignments each fail
with probability at most $\exp(-R_0 2^{-M})$.

For Lemma 3.1 put $p=\lceil\sqrt L\rceil$ and use the two complementary
integer centres. Block starts and lengths in the construction are
integers, and intervals of sums are half-open. The unshifted grid
variations are $dp$ in
$[-C_1p^2,C_1p^2]$ and $r(p+1)$ in $[0,p^2-1]$. Hence the cross-sum
variation has width at most $(2C_1+1)p^2+4\tau L$. The two same-side
widths are at most $4C_1p^2+4\tau L$ and $2p^2+4\tau L$. The same-side
centres sum to $N$ plus a fixed parity error of magnitude at most one,
which translates the intervals. As $p^2=L+O(\sqrt L)$, the widths fit
the constants on pp. 3–4 for sufficiently large $L$.

Each old offset and each protected value excludes at most two intervals
of new offsets, one per orientation of the cross sum. Spacing excludes
one more interval per old offset. With the resulting offsets fixed,
each protected value and ordered pair, including equal indices, excludes
two intervals of the separation parameter $A$ with half the corresponding
widths because its coefficients are $\pm2$. The candidate ranges on p. 4
leave a positive multiple of $L$ after these length bounds. Counting
integer points loses only a bounded number per interval, independent of
the positions of the protected values. This gives simultaneous avoidance
for all allowed shifts, and the triangle inequality gives the stated
$D_0L$ localization with room for rounding.

For Lemma 3.2 the residue of $w-N$ modulo $p$ forces $r$, then
$d=(w-N-r)/p-r$. This works even for $w<N$. Every $n\in J$ has
$|d|<p$ and every protected value in the larger grid range has a unique
pair of indices. In each copy puncturing removes at least one of that
pair. To test whether taking the union of integer values could restore a
sum, assign **surviving** labels to its two endpoints, even if the values
coincide. Same-side labels or different copies are impossible by
Lemma 3.1. Opposite sides of one copy would have the forced indices just
punctured in that very copy. This exhausts label collisions without any
assumption that distinct labels have distinct values.

For $n\in J\setminus P$, $Q\cap J\subseteq P$ excludes a protected
value sharing both indices. A layer outside the $\Gamma_h$ for matching
residues and inside those for matching diagonals saves the two required
endpoints. If neither index matches, any layer works. Fix that layer
before sampling. At most $2|F|$ shifts are bad among
$2\lfloor\tau L\rfloor+1$. Four independent copies and the union bound
over the $L$ targets give total failure $O_{C_F,\tau}(L^{-1})$. No
independence across targets is needed. The surviving set satisfies
(B1)–(B3). Each of the boundedly many progressions contributes $O(p)$
points and at most $1+|I|/p$ to any interval, proving (B4)–(B5).
The second progression has gap $p+1$ where p. 7 says $p$. The lower
bound $p$ suffices. Localization gives (B6). With $C_1,\tau$ fixed
absolutely, all structural bounds depend only on $M$.

The exact probability denominators printed on pp. 6 and 8 require
floors for nonintegral shift radii. This can be a real inequality error.
On p. 6 take $P=Q=\varnothing$, $N$ odd, $n=N$, $\tau=1/100$,
$L=100m+1$, $F=\{\lfloor N/2\rfloor\}$. The first copy may have
$\Omega_1=A=L$ with the remaining offsets spaced by $\lceil GL\rceil$
inside the p. 4 range. There are no protected-sum constraints. The
pair $d=r=0$ fails at shifts 0 and 1, giving $2/(2m+1)$, larger than
the printed $2/(2\tau L+1)$. The exact counts above establish both
needed asymptotic bounds directly.

### 3. Uniform capacity without assuming the induction (pp. 9–16)

The danger is that $C_F$ might have to grow to protect a denser set,
forcing denser blocks in return, or that pointwise overlap might miss
many short windows within a shell. The following bounds hold for any
partial sequence of successful placements. They require no assumption
that the next placement already exists.

Let $W=X_{j-1}$, $X=X_j$, $H=H_j$ and $s=N-2W$ at a block start.
Take the allowed heights sufficiently far apart, in particular
$X>10\max(W,Z_{j-1})$, and obey also the p. 16 lower bound for subsequent
heights. The initial $s=H_{j-1}\asymp\gamma W$ is large. With
$u=\min(s,H)$ and $\mu_0=\mu/10$, the greedy length
$\ell=\lfloor\mu_0u\rfloor$ lies between $\mu_0u/2$ and $\mu_0u$.
There is room for a first step. Each step advances by a positive integer,
so there are finitely many. The next $u$ is at most $(1+\mu_0)u$.
Merging a final remainder shorter than twice the next length yields at
most $(3+2\mu_0)\mu_0u<\mu u$. Thus (6.1) holds with $c_0=1/20$,
and the minimum length meets any fixed block threshold once **the
previous** height is sufficiently large.

The window centre is $W+s/2$. Its radius is at most $D\mu u$, with at
most $1/2$ extra on either side if the p. 2 complementary rounding is
used on the support bounds. Since $D\mu<1/100$, even this enlarged
radius is at most $u/100$ for large starting heights. The window is
strictly above $W$ and ends below $X-H/4$. If $s\le H$ and $x$ is in
the window, then $2(x-W)$ is between $0.98s$ and $1.02s$. Successive
uncapped $s$ grow by a factor at least $1+c_0\mu$, giving a bounded
number of windows at $x$. For $s\ge H$ the centres are separated by at
least $c_0\mu H/2$ with radii $O(D\mu H)$, also giving bounded overlap.
These arguments include the transition and the merged last block.

For a window hitting $\mathcal H_r=[r^2,(r+1)^2)$, in the uncapped case
$r^2\le W+s=O_\gamma(s)$ since $s\ge H_{j-1}$. In the capped case
$r^2<X=O_\gamma(H)$. Either way $L\ge c r^2$ for fixed $c>0$.
By (B5) a block contributes at most
$C_{\rm loc}(1+(2r+1)/\sqrt L)=O(1)$ points. Its whole support
window has length $2DL+O(1)$, exceeding $2r+1$ for large $r$. Such a
window meeting a shell must contain the shell's first or last integer.
Pointwise overlap at these two integers now bounds the number of
contributing blocks. Any remaining small shells have bounded length
and may be put below the initial height. This verifies Lemmas 6.1–6.3
within an epoch, including an absolute bound for the two seams from
Lemma 4.1 and one extra point for release.

The heights are squares. An open shell starting at or above $W$ and
below $X$ can inherit only the preceding upper seam, since all previous
points at the preceding epoch's start were below $W$. It also receives
at most the current epoch's forced contribution. At the very first
boundary $A_0$ can contribute $X_0$ itself, at most one point. At or
above $X$ the only possible new points belong to the upper seam. They
are below $2X$ and hence below the next height. This proves the
adjacent-epoch bound even for shells starting exactly at a closed
height. It uses the placement rules and the upper seam's **endpoint**
range on p. 8, independently of any previous successful smoothing
count. We obtain a bound $B_0$ independent of the eventual $C,C^*,C_F$.

Fix $M=2$ and the structural constants as on p. 13 before choosing
$C>B_0+150$ and $C^*>\max(B_0+200,\lceil C\rceil)$. The prescribed
$q_r=\lfloor C(r+1)\rfloor-\lfloor Cr\rfloor$ is between
$\lfloor C\rfloor$ and $\lceil C\rceil$. Unsmoothed open shells have
at most $B_0$ points, and a shell being filled need never exceed $q_r$.
The finitely many initial small shells can respect $C^*$ as well.

For any set with this shell bound, an interval of length $Y\ge1$
contains $O(C^*\sqrt Y)$ points. Indeed the positive part meets at
most $2+\sqrt Y$ shells by $\sqrt{v+Y}-\sqrt v\le\sqrt Y$ for $v\ge0$,
including clipping at zero. This proves the needed form of Lemma 5.1
uniformly in location. Reflection of one shell thus costs
$O(C^*\sqrt r)$ for $r\ge1$ by its length $2r+1$ (Lemma 5.2).
If the phrase “every $r$” includes zero, $A=\{1\},X=1$ contradicts
the literal $\sqrt r$ bound at $r=0$. Only large positive $r$ are used.

In Lemma 5.3 forbid all occupied points of the shell, all partners of
current points, the possible midpoint, and at a boundary the unavailable
point $W$. Recompute after each addition. This excludes at most
$O(C^*\sqrt r)+\lceil C\rceil+2<2r+1$ once $r_*$ is sufficiently large.
Thus every remaining slot can be filled without adding a representation
of $X$. Updating the set between shells also prevents a pair spanning
two newly filled shells. The initial large shells can be filled directly
since $2r+1\ge q_r$. The reflected interval bound for windows of length
$O(DL)$ gives $O_D(C^*\sqrt L)$ forbidden points, and that for the lower
seam gives $O(C^*\sqrt X)$. Adding one forbidden release point in each
estimate is harmless. A single $C_F$ now suffices throughout, affecting
only finite thresholds. Choose $X_0$ and subsequent heights above those
thresholds with the previous-height requirement already enforced.
There is no dependence of $B_0$ on the density it must accommodate.

## Composition, consequences and further attacks

**Epoch induction (pp. 13–16).** Start with the required nonempty
$A_0\subseteq[1,X_0]$ and the empty settled interval at
$N_0=Y_0=2X_0+H_0$. Write $a$ for the scheduled old value, distinct in
meaning from the index of the final increasing enumeration. At the
chosen $X$ all old sums are smaller than $X$. Each successive block
uses $P=J\cap\{X\}, Q=\{X\}$, so even if these agree the sum of
cardinalities is at most 2. Its forbidden set is
$((X-A_{\rm cur})\cap E_J)\cup\{b\}$ with $b=X-a$.
The preceding capacity argument bounds this set before each application.
Property (B2) excludes two new summands and (B3), (B6) exclude a mixed
pair. This proves (7.2) inductively while (B1) covers every required
integer in every block. Previously placed values that recur cause no
loss on taking unions.

Since $0<a<X/10$, $9X/10<b<X$. The forbidden set on the lower side of
the seam has exactly the required location and size, and the upper
forbidden set is empty. Save the upper set for later. Lower-lower sums
exceed $X$ and mixed sums avoid $X$ by (S2). The still unrepresented
$X$ implies $b$ is new. Adding it forces partner $a$ in any representation
of $X$, including exclusion of a self-pair since $2b>X$.
After smoothing the representation is still unique. No point $\le X$
is added later, including at the next boundary. This follows from
window placement, the strict lower bounds on subsequent seams and
releases, and the exclusion of the old height in smoothing. Positivity
then proves permanence (Lemma 6.5 and Remarks 6.4, 6.6).

Adding the saved upper seam cannot change that witness. Together the
seam sets cover $[2X-H,2X+H)$. The ordinary interval started at
$Y_{j-1}$ and ended just before $2X-H$, with its sole protected
exception restored by release. The next interval starts at $2X+H$.
These precise joins matter since a one-integer omission per epoch
could be infinite globally, regardless of the p. 14 comment on endpoint
changes. This proves (I1)–(I5) and the auxiliary upper bound at every
finite stage. Each successful finite choice can be made by taking the
first admissible tuple in a finite ordering. No infinite random success
event is used.

**Minimality and counting (pp. 14, 16–17).** Append each genuinely new
value once, including all initial, smoothing and seam values (I6).
Once a value has list index $i$, the list remains of length at least
$i$. Every later triangular row of length at least $i$ selects it,
irrespective of the fallback at other indices. Thus the p. 16 phrase
about appearing infinitely often means repeated selection. The
strictly increasing private witnesses for that value are unbounded.
Every proper subset omits some such value and misses all its witnesses.
Meanwhile $Y_j\to\infty$ and all representations persist, so the union
covers every integer from $N_0$ on.

Every shell with $r\ge r_*$ eventually lies wholly below a closed height.
For $R=\lfloor\sqrt x\rfloor\ge r_*$ the complete large shells contribute
exactly $\lfloor CR\rfloor-\lfloor Cr_*\rfloor$. The possible partial
shell contributes at most $\lceil C\rceil$, including at $x=R^2$, and
the initial shells contribute a fixed finite amount. Since
$0\le\sqrt x-R<1$, the claimed bounded error follows uniformly.
At $x=a_k$ this gives $k=C\sqrt{a_k}+O(1)$, hence
$a_k=C^{-2}k^2+O(k)$ and the exact nonzero limit requested.

**Direction of implication.** The p. 1 abstract calls the two asymptotics
equivalent. The converse is false as a general counting inference.
Even among these minimal bases one can test it by taking an integer
$C>B_0+150$, $C^*>C+2$ also above $B_0+200$, and using the auxiliary
targets $C+\mathbf 1_{\{r\text{ is a square}\}}$. Before the final
telescoping step all uses of the targets above require only that they be
integers uniformly between $B_0+1$ and a fixed bound below $C^*$, with
$r_*$ large enough. The same construction therefore gives a minimal
basis with $A(x)=C\sqrt x+x^{1/4}+O(1)$, by counting squares below $R$.
Then $k/\sqrt{a_k}\to C$ but the error from $C\sqrt x$ is unbounded.
Theorem 1.1 and the Claim correctly state only the forward consequence.

## Strongest attempted refutation

The nonintegral seam above is the most direct threat. It survives even
restriction to arbitrarily large square heights and would invalidate
the passage from a real sum identity to an integer basis. The explicit
choices in step 1 meet the manuscript's inequalities within its allowed
choices, uniformly and with exactly cancelling integer endpoints. Thus
no new lemma or restriction of the problem is needed. I also found an
actual false probability inequality in step 2. Its required order bound
survives exact enumeration of shifts. The separate capacity attack in
step 3 rules out failure from near-boundary shells or a threshold
depending on its own future occupancy.

## Premises and source fidelity

I derived the dependencies from pp. 1–17 and the supplied claim and
consequence sentences. There are no consumed native ledger rows, pending
promotions, batch premises, conditional antecedents or external theorem
inputs. Thus no live standing affects this verdict. The definitions of
sumset, counting function and private sums make sense for every set of
positive integers. The private-sum criterion follows by inclusion after
deleting one element. All cited historical results on p. 1 are background,
and I did not inspect the works in the p. 17 bibliography.

The source interface for Problem 326 is the unconditional Theorem 1.1
on p. 1 in the edition identified above. I checked the statement against
the supplied quotation and verified the proof through its enumeration
consequence, with the explicit qualifications above. The finite lemmas
were checked from their proofs, including (B5), the support and seam
bounds, and the uniformity needed by the epoch induction. The historical
questions and expectation were checked against the two image extracts
only. No result of that book is assumed.

One qualification to the source-card summary at lines 66–87 is worth
making explicit. Lemma 5.3 on p. 9 requires the current occupancy to be
at most the integer target. A shell bound alone cannot imply this.
For large $r$ let $X=4(r+1)^2$ and
$A=\{1,r^2,r^2+1,X-1\}$. The shell bound is 2, the only representation
of $X$ is $1+(X-1)$, and adding points cannot bring the shell count to
1. The p. 16 application has the needed hypothesis from Lemma 6.3.

## Checklist verdicts

### Problem-specific audit

1. **Quantifiers and scope — sustained.** All sufficiently large integers,
   every omitted element, all sufficiently large real counting arguments
   and the full enumeration limit are accounted for. No small-integer
   coverage is claimed.
2. **Circularity — excluded.** Partial-placement bounds precede the
   forbidden-set application. Future closure follows from explicit
   placement rules.
3. **Model and convention changes — resolved.** Surviving labels give
   actual integer values. Step 1 addresses the missing integrality choice.
   Unordered private representations allow diagonal pairs.
4. **Finite and statistical overreach — excluded.** Conditional on the
   fixed current set, only the four shifts for one target are multiplied.
   The finite union bounds tolerate correlations between targets.
5. **Uniformity — sustained with the floor corrections.** Structural
   constants precede $C_F$, and the required block and seam thresholds
   can be fixed once $C_F$ is known.
   Partial-shell error stays bounded independently of $x$ and the epoch.
6. **Extremal conclusions — no optimization claimed.** The actual limit
   equals $1/C^2$ for the constructed set. It is finite and positive.
7. **Consequences and composition — sustained for the target.** Coverage,
   private sums and counting hold in the same union. The abstract's
   reverse implication fails and is unused.
8. **Computation — inapplicable.** No numerical or machine certificate
   enters any deduction.
9. **Reproduction — inapplicable.** No computational claim or rerun is
   needed. The independent inequalities and witnesses are given above.
10. **Source and verdict fidelity — checked within the extraction.** The
    theorem and problem match. The summary qualification and abstract
    overstatement are identified above. No verifier ruling was supplied.

### Canonical failure modes and named patterns

- **Almost all upgraded to all — excluded.** Exact half-open joins and
  the release cover the whole tail.
- **Induction presupposing termination — excluded.** Positive lengths,
  finite shells and strict remaining capacity finish every epoch.
- **Probability or averaging as heuristic — excluded.** Exact finite
  sample counts give failure strictly below one for all large sizes.
- **Circular use of an equivalent claim — excluded.** No regular basis
  or infinite witness schedule success is assumed.
- **Exceptional sets dropped — excluded.** The sole protected exception
  is restored and the finite initial interval is outside the requirement.
- **Finite checks overextended — excluded.** The estimates quantify over
  all admissible current sets and sizes above fixed thresholds.
- **Relaxed or averaged convergence — excluded.** Counts and witnesses
  are exact in the constructed sets.
- **Model-class transport — inapplicable to classification.** There is
  no axiom extension. The analogous integer and label transfers are
  justified in steps 1–2.
- **Uniformity from finitely many instances — excluded.** The capacity
  bound in step 3 is independent of the ratio of successive heights.
- **Extrema in the claim's own units — checked.** No sharp constant is
  asserted. Substituting $x=a_k$ checks the ratio itself.
- **Consequence sentences — checked.** The valid one-way inference and
  the false stronger reading are separated above.
- **Inventory hypotheses — checked.** The two protected lists together
  have size at most 2, and all forbidden populations and pre-fill
  occupancies meet the lemmas' bounds.
- **Composition inherits premises — checked.** No unproved essential
  input remains after the explicit integer and probability checks.
- **Reproducibility notes — inapplicable.** No claimed executable tests.
- **Verifier quotations — inapplicable.** No grading or acceptance text
  is part of this subject.
- **Verdict words in full — observed.**
- **Certified brackets — inapplicable.** No numerical enclosures.
- **Failing harness inputs — inapplicable.** No harness.
- **Cache-only gates — inapplicable.** No gate or cached computation.

## Verdict and limitations

**refutation-failed** for Theorem 1.1, its stated consequence and the
affirmative answer to the frozen Problem 326. The argument supports the
stronger bounded counting error. The review supplies the missing integer
parameter detail and correct shift counts. It does not certify every
intermediate printed inequality or the converse suggested by the abstract.
This is a mathematical review of the supplied edition only. It makes no
claim of public acceptance, formal verification, optimality, or independent
verification of the background literature. I have not graded this report
or assigned a tier.
