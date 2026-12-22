---
name: problems/diophantine_problems/E0782/evidence/verify/part_i/report
title: "Problem 782 · Independent review of the square quasi-progression argument"
desc: |
  Review for Problem 782. The deduction concerns part (i) in the modified
  question, with a positive integer step.
created: 2026-12-22T03:00:28Z
updated: 2026-12-22T03:00:28Z
---

# Problem 782 · Independent review of the square quasi-progression argument

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6). Examined on
2026-12-22 UTC, beginning at 02:49 UTC. The subject was frozen at
2026-12-22 02:48:38 UTC.

**Subject.** The supplied extraction identifies the statement and formulation
in §Statement (modified), part (i), of
`wiki/problems/diophantine_problems/E0782/_index.md`
and the mathematical claim in
`wiki/problems/diophantine_problems/E0782/claims/2026_11_18_kitamura.md`.
I reviewed the extraction's Claim, External premises 1–3 and Written deduction
in full. The proof examined is the expanded argument in the extraction.
Correspondence of the expansion to any other text is outside my direct
observation. The convention is integer squares, zero allowed, with real
$d\ge1$. This report contains the independent mathematical checks. There are
no computations, programs, data files or rerun commands.

**Isolation.** I had a fresh review context, took no part in constructing the
argument and had not built on it. The entire permitted and actual read set was
the frozen mathematical extraction ($\texttt{subject.md}$) and the review
contract ($\texttt{verification.md}$). The extraction stayed unchanged in my
readings. I did not inspect a repository, visit external sources, receive
other reviews, see private reasoning or exchange mathematical findings during
the examination. I saw no excluded material. I cannot independently compare
the extraction with a repository revision or a published edition.

## Restatement

For each real $C>0$, one integer $L$ must work simultaneously for all
integers $k\ge1$, all real $d\ge1$, and every list
$x_0,\ldots,x_{k-1}$ of squares of integers. If each of its $k-1$ increments
belongs to $[d,d+C]$, then $k\le L$. Thus for any proposed $C$, the length
$L+1$ is impossible even with a fresh choice of $d$ and of all squares.
This answers modified part (i) negatively. It says nothing about cubes.
Allowing $d=0$ and repetitions would admit the constant list.

## Three weakest steps

### 1. A short range of offsets independent of the gap

Let $H=\lceil C\rceil$. For $k\ge2$, every increment is an integer at least
one. Their minimum $D$ satisfies $d\le D$, so the largest increment is at
most $d+C\le D+C\le D+H$. The actual bound on their spread is $C$.
Conversely, strict increase and spread at most $C$ allow $d=D$. The rounding
to $H$ is only a permissible enlargement for the proof. Even when $0<C<1$,
so that all increments agree, this enlargement causes no loss of validity.

For the stated Euclidean norm and $K=6$, let
$A=5{,}120{,}000(1+H^2)^2$. Then $N=5\cdot2^A$ is an integer satisfying
the stated logarithmic threshold with equality. Indeed
$2^{13}5^4=5{,}120{,}000$ and $M^4=(1+H^2)^2$. The window beginning at
$m=k-1-N$ contains exactly $N$ increments. Subtracting $(m+i)D$ from the
square at index $m+i$ leaves an integer height with increments in $[0,H]$.
The first coordinate $i$ gives distinct lattice points even on a horizontal
segment. An arbitrary starting height causes no problem since translation
preserves all collinearities.

**Independent test of the lattice bound.** I tried to construct a path with
every rational line meeting it at most five times, allowing the closest
rational slope to change on every subinterval. The following argument rules
it out at the quoted threshold without using the general lattice theorem.

On any subinterval of $n\ge8$ steps, renumber the integer heights
$w_0,\ldots,w_n$. Write $\theta=(w_n-w_0)/n$ and
$E_i=w_i-w_0-i\theta$. Two of the 21 fractional parts of $j\theta$,
$0\le j\le20$, lie in the same one of 20 equal half-open intervals.
Hence integers $1\le b\le20$ and $a$ satisfy $|b\theta-a|<1/20$.
If six points never lie on a line, each integer
$G_i=b(w_i-w_0)-ai$ occurs at most five times. Writing
$\operatorname{osc}$ for maximum minus minimum gives
$$
\frac{n}{10}\le\frac{n-4}{5}\le\operatorname{osc} G
\le b\operatorname{osc} E+n/20.
$$
The middle lower bound counts at most five indices per integer in the
inclusive range of $G$. Some $|E_i|\ge n/(40b)\ge n/800$.
Both endpoint deviations vanish. If $E_i>0$, the prefix ending at $i$
has mean increment $\theta+E_i/i$. If $E_i<0$, the suffix starting at
$i$ has mean $\theta-E_i/(n-i)$. In either case the mean increases by at
least $1/800$. The retained length is at least $n/(800H)$ because the
change in mean is at most $H$ and its product with the retained length is
$|E_i|$.

Starting with $N\ge8(800H)^{800H}$ therefore permits $800H+1$ such
increases, including the last one from a window of at least eight steps.
The resulting mean exceeds $H$, a contradiction. The size condition holds
since $H\ge1$ and
$3+800H\log_2(800H)\le3+640{,}000H^2<A$.
This verifies the exact special case needed, including the node count and
constant. It makes no assertion about the published theorem for general
step sets.

### 2. The curve is fixed by offsets alone and has the required genus

For the six selected indices the slope $s$ is a quotient of integer
differences with positive denominator. It is the mean of actual height
increments on each selected interval. Thus $0\le s\le H$. Restoring the
subtracted term gives $x_{m+i_j}-X=(D+s)(i_j-i_1)$ with
$X=x_{m+i_1}$. No equal spacing of the indices is needed. Put
$q=D+s$ and $h_j=i_j-i_1$. The $h_j$ are distinct integers in $[0,N]$
with $h_1=0$ and $q$ is a positive rational.

A possible obstruction is a different quadratic twist for each $q$.
In fact $\prod_j(X/q+h_j)=(\prod_j r_j)^2/q^6$ where
$r_j^2=x_{m+i_j}$. The denominator is the square of the rational $q^3$.
This works for nonsquare and nonintegral $q$ and when $X=0$. There is no
division by a root or by $X$. Only the forward map to a rational point is
required. Extra points introduced by multiplying equations are harmless.

Over $\overline{\mathbb Q}$ a simple zero of $f(t)=\prod_j(t+h_j)$
precludes a square in the rational function field by parity of vanishing
orders. Hence the monic quadratic defines an integral degree-two cover on
the first chart. On the other chart the same field results from
$u=1/t$, $v=y/t^3$. Monicity gives a free rank-two algebra on each base
chart, so there is no extra component supported at infinity. The Jacobian
criterion gives smoothness at finite points, including the root $t=0$.
At $u=0$ the two points have $v=\pm1$. The fact that the transformed
polynomial has degree five because $h_1=0$ does not change its constant
term one.

As a separate projectivity check, take coordinates
$[Z_0:Z_1:Z_2:Z_3:Y]$ and impose
$Z_0Z_2=Z_1^2$, $Z_0Z_3=Z_1Z_2$, $Z_1Z_3=Z_2^2$ and
$$
Y^2=\sum_{\ell=0}^6 c_\ell Z_{\min(3,\ell)} Z_{\max(0,\ell-3)},
\qquad f(t)=\sum_{\ell=0}^6 c_\ell t^\ell .
$$
If $Z_0=Z_3=0$ all coordinates vanish. The two complementary charts give
$[1:t:t^2:t^3:y]$ and $[u^3:u^2:u:1:v]$ with exactly the given equations
and transition. Thus the argument avoids the singularity of a naive plane
closure.

At each simple zero, $y$ is a parameter and the base parameter has order
two. Away from these six points, $2y$ or $2v$ is nonzero on the relevant
chart and the base parameter has order one. The degree-two map in
characteristic zero is separable, so the stated Riemann–Hurwitz formula
gives $2g-2=-4+6=2$.

I also checked the genus by regular differentials. The form $\omega=dt/y$
has no zero or pole on the finite chart, since at a branch point it equals
$2\,dy/f'(t)$. At either infinity it is $-u\,du/v$. Every regular form on
the finite chart is $(P(t)+yR(t))\omega$ with polynomial $P,R$. The
involution $y\mapsto-y$ separates the two summands of a global regular
form into global regular forms by taking half the difference and half the
sum. At infinity $P\omega$ requires $\deg P\le1$ for nonzero $P$, and
$R\,dt$ has a pole for every nonzero $R$. Thus $\omega,t\omega$ form a
basis, again giving genus two.

### 3. Finiteness controls length even when the gap varies

There are exactly $\binom N5$ possible ordered offset tuples before any
realizability restriction. Each smooth projective geometrically integral
model is defined over $\mathbb Q$. Under the supplied Faltings premise, the
union of their rational affine first coordinates is finite. The maximum
$T$ after adjoining zero exists, is nonnegative and depends only on $N$.
No point at infinity has been included. No effective height estimate or
uniform theorem over all genus-two curves is needed.

For $k\ge N+1$, summing the first $m+i_1$ increments and using $x_0\ge0$
gives $X\ge(m+i_1)D$. Hence
$$
0\le m\le(m+i_1)\le\frac{X}{D}
=\frac Xq\frac qD\le T(1+H/D)\le T(1+H).
$$
Since $k=m+N+1$ is integral, the stated floor is valid. When $k=N+1$
the window starts at zero. For $k\le N$ the proposed bound is at least
$N+1$, so the case $k=1$ needs no definition of $D$.

## Strongest attack

I tried to let both the scale and the starting square escape while reusing
one rational point on a single curve. Finiteness of the points alone does
allow this. For example, multiplying all six squares and $q$ by the same
positive integer square preserves $X/q$ and the offset equations. Merely
finding six collinear points near the beginning would leave the remaining
length uncontrolled. In the final window, however, $X/q\ge m/(1+H)$.
In an unbounded sequence of lengths with fixed $C$ this would tend to
infinity, even along a subsequence with fixed offsets and arbitrarily
large $D$. Finiteness on that one curve contradicts this. The final window
and the lower bound on gaps defeat the attack.

## Premises and reading limits

No local lemma, ledger row, computational certificate or other reviewed
claim is consumed. There is no batch order or pending local dependency.
I checked the statements **as supplied** and their applications. The
identified publications themselves were outside the read set. For each,
source reading depth is **unread**. I cannot certify verbatim fidelity,
the locators, publication versions or their proofs from these inputs.

1. Gerver and Ramsey, *On certain sequences of lattice points*, Pacific
   J. Math. 83 (1979), Theorem 1, p. 357, DOI 10.2140/pjm.1979.83.357.
   The supplied premise gives $K$ collinear indices in $N+1$ successive
   points with steps in a nonempty finite $S\subset\mathbb Z^2$ if
   $K\ge2$, $N\ge1$ are integers and
   $\log_2 N\ge 2^{13}M^4(K-1)^4+\log_2(K-1)$ for the maximum Euclidean
   step length $M$. Section 1 proves the needed instance directly for
   $S=\{1\}\times\{0,\ldots,H\}$ and $K=6$.
2. Faltings, as stated in Solymosi and de Zeeuw, *On a question of Erdős
   and Ulam*, arXiv:0806.3095v2, §3.1, p. 2, Theorem (Faltings), citing
   Invent. Math. 73 (1983), 349–366, [14]. I rely on finiteness of
   rational points on each smooth projective geometrically integral
   genus-two curve over $\mathbb Q$, a specialization of the supplied
   genus-at-least-two theorem over a number field. This is the essential
   external finiteness hypothesis. I did not independently prove it.
3. Riemann–Hurwitz as supplied from the same arXiv version, §3.5,
   pp. 3–4. For a nonconstant degree-$b$ map of smooth projective
   integral curves over an algebraically closed field of characteristic
   zero the formula is $2g_X-2=b(2g_Y-2)+\sum_{P\in X}(e_P-1)$.
   Here the field is $\overline{\mathbb Q}$, $b=2$, $Y=\mathbb P^1$
   and there are six simple branch points. The cited special case in
   §4, p. 7, is redundant. Section 2 checks the genus independently.

The attribution to the README dated 20 November 2026, the problem page
as accessed 4 September 2026 and the 1990 definition attributed to Brown,
Erdős and Freedman, authors' copy p. 2, were also unread at source. The
explicit modified question suffices to check the logical implication and
the equivalence with the supplied spread convention.

## Checklist verdicts

- **Quantifiers and scope — satisfied.** All lengths and all real lower
  gaps are covered. No almost-all inference, eventual qualification,
  density exception, limit exchange or exceptional set is used.
- **Circularity — absent.** No premise assumes the target. No induction
  presupposes termination. The independent interval argument gives a
  fixed finite number of steps and a length bound at each step.
- **Model and convention changes — satisfied.** Exact identities carry
  each selected square into the curve. There is no relaxed convergence
  argument or reliance on a converse. Model-class classification of an
  axiom extension is inapplicable.
- **Finite and statistical overreach — absent.** The offset list is
  exhaustive for fixed $C$. The slope average is an identity. No finite
  sampling, heuristic or correlated statistical evidence is used.
- **Uniformity and carried hypotheses — satisfied.** $C$ fixes $H,N,T$
  before $k,d,D$ are chosen. Every possible offset set is included.
  Positivity of $D$ and nonnegativity of the first square are essential
  and supplied.
- **Extremal claims — satisfied.** The minimum is taken over actual
  integer gaps and the maximum over affine ratios including zero. The
  floor bounds integral length. No optimality is asserted.
- **Consequences and composition — satisfied under the stated premises.**
  The curve hypotheses and the length estimate were checked separately.
  The obstruction at $L+1$ negates exactly the modified first question.
  The external finiteness assumption remains visible.
- **Computation — inapplicable.** No numerical search, certified bracket,
  iteration cap, periodic data or test harness requiring a failing input.
- **Reproduction — inapplicable.** No rerun or coverage claim, cached
  result or executable gate. All independent derivations are above.
- **Source and verdict fidelity — open for external sources.** The
  mathematical interfaces agree with the supplied statements. Independent
  comparison with the listed editions is unavailable. No verifier
  quotation or earlier ruling was supplied or relied on. The verdict
  below is spelled out in full.

## Verdict and limitations

**refutation-failed for the written deduction under the supplied external
premises.** I found no counterexample, missing mathematical implication or
change of quantifiers in its application to modified part (i). The
independent lattice and genus checks leave Faltings's finiteness theorem
as the substantive external assumption. The source-fidelity check remains
open, so this is a conditional mathematical verdict. I withhold an
unconditional verdict under the full source-checking contract.
