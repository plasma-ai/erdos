---
name: problems/diophantine_problems/E0137/claims/evidence/verify/spectral_estimates/grade
title: "Problem 137 — Grade of the spectral review"
desc: |
  PASS for the spectral review within its stated limits, including the
  unresolved simultaneous trial construction in the separate route.
created: 2026-12-22T05:52:07Z
updated: 2026-12-22T05:52:07Z
---

# Problem 137 — Grade of the spectral review

***

Graded 2026-12-22 05:45:53 UTC

**PASS** for the focused review in `report.md`. The written and companion
applications pass within the separate limits below. The report leaves the
construction of the simultaneous trials unresolved. I found no basis in the
supplied texts to increase its proof coverage.

## Record and independence

- I am the independent grader (GPT-6). This is a fresh, isolated assignment. I
  did not write or develop the argument or its review. I received no other
  assessment, proposed outcome or private argument.
- I graded the report dated 22 December 2026, 05:41 UTC against `subject.md`
  and `verification.md` in this packet. The subject freeze was 05:22:39 UTC
  that day. The local Statement and Claim are the 04:52:30 UTC extracts at the
  paths in `subject.md`. The source editions, including the separate companion
  and source extracts, are the ones identified there.
- I read the assignment, rules and report, checked the application in
  `137.pdf`, compared the cited passages of `height.pdf`, `gaps.pdf`,
  `simultaneous/paper.pdf`, `adelic/paper.pdf` and `tensor/paper.pdf`, and
  inspected the Beal, fixed-embedding and application extracts,
  `secondary/UpRoute.lean.txt` and `secondary/companion.tex.txt`. I treated the
  sources as text. No outside search, build, source execution or proof replay
  entered the grade.
- The reviewer records an isolated fresh context, allowed and actual reading,
  frozen paths, exclusions and no exposure. I found no excluded material in the
  assignment or evidence of contamination in the report. Its two restatements,
  attacks, derivations, checklist columns, source limits and verdicts can each
  be located and assessed. No native premise, batch ordering, prior ruling or
  computational certificate is used. The mathematical checks are reproducible
  from the displayed data.

## Written comparisons — PASS

I checked equations (1)–(3) and (6) against pp. 2–5 and 7–9 of the written
application. The report's **refutation-failed** is warranted for these
deductions assuming Theorems 2.1 and 10.2 of `height.pdf` (H).

1. The split matrix has determinant $-i$. The equation for $z^6$ gives
   reciprocal absolute values $N\pm\sqrt{N^2-1}$, so a real line, whose split
   ratio has modulus one, is impossible. Over $F=\mathbb Q(\sqrt3)$ all
   selected marks have one height by reindexing places and keeping the metric
   on each restriction to $F$. In H (10.1) the orbit of $g^{-1}P$ has at least
   two elements and misses the flag lines. In (10.6) the evaluated line is $P$.
   These are different tests. All conjugations fix $F$, so the envelope equals
   the order, the two pieces at one automorphism can share a class, and there
   are $e/2$ selected vertices and $e/4$ selected edges per embedding. This
   halves both archimedean costs. The wedge bound limits any flag to
   $(h(P)+\log(2)/2)/4$. At $44\log 2$ its upper bound is below $0.737$, while
   half the flag mass exceeds $2.15$. The respective upper and lower bounds
   have slopes in $\log N$ are at most $1/48$ and at least $0.077$.
2. For $d=[E:F]$ and $\Delta=\delta_E-\delta_F$, the determinant of a basis
   under the $d$ embeddings costs $d\Delta/2$ by the trace discriminant.
   Changing the parameter at layer $j$ adds $dj\Delta$. Summing and dividing by
   $d$ adds $Q\Delta/2$ to **each** of the pivot and scalar volumes. Half the
   scalar subtraction leaves $Q\Delta/4$, cancelling the excess different. The
   remaining gain is $(V-C/2-Q\delta_F/4)/2$. Clearing the factor of two
   doubles the flag fee and contributes $Q\log(12)/8$ on the right. This agrees
   with H Lemma 10.3 without requiring a common real metric.
3. The shift $s$ selects residue map ${\rm Fr}^{-s}\bar\iota$. Transport by
   $\varphi^s$ restores the relative parameter and gives the discount $p^{-s}$.
   The bracket-preserving comparison is an isomorphism on this component by
   reduction modulo the uniformizer and completeness. If the first pivot has
   valuation $r$, eliminating its leading bracket leaves second-layer valuation
   at least $\min(r,d_p\log p-r)$. The sum gives the three-way minimum. I
   checked the local hypotheses against `gaps.pdf` Lemmas 2.7, 15.6, 15.8 and
   15.12 and (15.9)–(15.13). At 2 with $m=2$ the separate equation
   $u^2+u=(y/\epsilon-1)/4$ has separable reduction. Factoring the slope by
   $\pi^{2(m-1)}$ makes the derivative term cost at least $1+(2m-3)/2$, enough
   for $m-1$. For a unit at 3 the sixth-power comparison loses $3/2$ against
   $\min(3/2,r_3/2)$. At larger primes a simple neighbour leaves a half-unit
   loss. Dropping it would weaken the justification of (2).
4. With reciprocal thresholds $3/25,3/10$ I get $R=1.58,\ Q=2.98$. At ratios
   $2,4,8,3$ the intersections give $1.13,.26,.01,37/75$. Inertness rules out 5
   and 7. The weighted contact is therefore $.7\log2+(37/150)\log3$. Evaluating
   the two kernels by endpoint differences of $x\log x$ gives diagonal constant
   below $1.322682$ before subtracting $1.49\Gamma$, adjacent contribution
   below $-.445842$ and reflection below $.573867$. Splitting the gains at
   $w,w/s$ gives $ .209576<Y<.209577$ and $.231600<Z<.231602$. These bounds
   follow by reducing logs to $[1,2]$ and summing
   $2\operatorname{arctanh}((x-1)/(x+1))$ through degree 23 with remainder at
   most $2(1/3)^{25}/(25(1-1/9))$, using $\Gamma>2.41509$ as in the report. I
   obtain $K<.40656$. Even using $.40664$, the margin in (3) after paying the
   two extra small-prime costs exceeds $.0093$. The simple part of $N^2-1$ pays
   the remaining half loss at $r_3=1$. The large-simple-part and small-centre
   branches preserve strictness.
5. For the restricted triple, using $A_0>.042909$, $Z-Y>A_0/2$, and
   $l=(70/79,.209577+35/79,.209577)$, upper bounds for
   $10(.40664+l_i\log2+l_j\log3)/(.042909\log2)$ are

$$
\begin{pmatrix}
670.53&584.29&420.64\\
616.12&529.88&366.23\\
512.87&426.63&262.98
\end{pmatrix}.
$$

   This suffices for all nine cells at the stated cutoff. It does not exclude
   smaller centres.
6. For the rational block a removed maximum deletes one occurrence in each
   nonempty $p^j$-layer. The remaining multiplicities sum to at most $v_p(m!)$.
   Simple peaks require a repeated prime, hence $p\le m$. This proves the
   deficit bound even with ties. Conditions (5) suffice for both types of
   lines. Indeed at $H=2\log k$, $kH-W\ge k(\log k-1.4)-1$ exceeds both
   $4\log k$ and $4\sqrt{k-1}$ for $k\ge18$, by the values and derivatives at
   and above 18. Splitting at $4q/3,4q$ gives $2q(1+\log(3/(16q)))$ before the
   flag cost. The contact multiplier is $2$ even at null weights. The rational
   mark permits discarding negative reflection. Charging the deficit at $b_*$
   now gives (6).

I checked the distinction between proof inspection and reliance. H §§8–10 use
the filtered volume comparison, packet construction and common trace. The
centered square sum is $n(n+1)(n+2)/12$, which gives the reported different
coefficient. Theorem 1.3 of the simultaneous paper uses a common law. The
finite losses are nonnegative on integral tensors, permitting passage from
finite prime sets after taking limits in Theorem A.1's comparison. These checks
do not establish the calibration, tensor inequalities or the full preprint
proofs. The report gives these limits explicitly. The source-boundary rule
permits this use of the two exact H theorems.

## Companion comparisons — PASS

**Long blocks.** I agree with **refutation-failed** for the conditional
comparison in §3. The supplied declaration quantifies over every input.
Normalization of the imported place weights and the proof behind the
declaration remain assumptions. The matrix with rows $(m-j,1),(-1,0)$ has pivot
$n$ and slope $-(a+j)$. The two jet errors give integral derivatives on
integers and then $|D(p^eu)|\le p^{1-e}$ for rational integers $u$ and $e\ge1$.
This covers the null cases as well. One line can reverse at most one index, so
$lA/2-rH>1-q$ supplies the required uniform strict margin.

I get $\Xi_{22}=256X^2-256mX+80m^2+32$ or $16X^2-192X+684$ in the two
constructions. The ratios of the other entries to it are $m/2$ and $b^2+m^2/4$.
Thus $J=\log(b\Xi_{22})$, the fee is $\log R_b(h)/2$, and the finite correction
removes $2\log n$. The band ratio $1/q$ gives $4(1-q)\theta=E_q$. The sum of
the clipped integrals gives the stated piecewise formula on both sides of
$u_i=3q/2$ in the small-weight range. At length 13 the two distance sums at
peak zero give $1548800$ and $758861$ for 2 and 3. Including whole residue
classes at 5, 7 and 11 gives maxima $423342,293643,234254$. The weighted total
is $3723606429$ and the endpoint gap exceeds $.0703$. This is a check of that
row. The report explicitly excludes exhaustive table verification.

**Restricted triple.** The integer first row cannot span $[2:\sqrt3]$. The
single-band interface also lacks the selected-embedding order data. The
report's adverse finding concerns direct specialization only. It does not show
that the restricted estimate is false or that no other deduction exists. The
supplied `height_of_trials` takes `TrialRoute` as an argument and `ofHeight`
takes `HeightInput`. The passages connecting the two rely on imported
declarations. In particular a choice per matrix does not give one index valid
for every matrix and ordered height vector.

For the separate comparison, the restriction on both neighbours implies
$v_p(N^2-1)=0$ or at least two at $p\ge5$, exactly what the square-root jet
estimate needs. In the common trace, the squared tail norm is $O(1/X)$ and the
high-frequency contribution is $O(X\log(T)/T)$, so $X=j^8,\ T=j^{12}$ suffices.
The centered orders give square excess $dI_m Q_0/2$ beyond the common trace.
The three simultaneous bounds cancel width, scale and prior cost. Then
$DQ_0/4-\delta/2=D_0Q_0/4$, and $2(m+1)m^2/I_m+2<14$. This justifies
**refutation-failed** for the algebra and nine numerical bounds conditional on
the required estimates. The common display, transfer to all required finite
supersets, uniform selection, fixed past, compensation and fees remain
unverified. The report names these obligations and disclaims formal
verification.

## Limits

This grade concerns the spectral applications at the frozen versions only. It
does not certify all analytic endpoint tables, subsequent finite searches,
unrelated classical reductions, omitted Lean imports or a solution to Problem
137. A durable filing must preserve the reviewed texts and their edition
references.
