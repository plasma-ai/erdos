---
name: problems/additive_combinatorics/E0817/claims/evidence/verify/whole_claim/report
title: "Problem 817 — Written proof review"
desc: |
  Independent review of Costa's written proof for Problem 817.
created: 2026-12-22T05:15:52Z
updated: 2026-12-22T05:15:52Z
---

# Problem 817 — Written proof review

***


## Subject

Independent adversarial reviewer, GPT-6, in a fresh context with no part in
the authorship or development of the argument. Frozen 2026-12-22 05:02:10 UTC.
Examined 2026-12-22 05:04:43 UTC.

- `wiki/problems/additive_combinatorics/E0817/_index.md`, Statement and
  Formulation, as extracted in `subject.md`.
- `wiki/problems/additive_combinatorics/E0817/claims/2026_09_05_costa.md`,
  the full extracted Claim, including its two consequences and the fixed
  dimension qualification.
- Written proof in `costa.pdf`, Costa, arXiv:2609.06303v1, 5 September 2026,
  supplied portions of pp. 1–3, Theorem 1.1, Corollary 1.2 and §§2–3.
  Inputs are `korsky-ternary.pdf` and `coefficients.pdf` as identified below.
  The short filenames denote private frozen extracts.
- Scope is the estimate along multiples and the displayed $k=3$ question,
  with the empty subset allowed and nonzero common difference. Independent
  mathematical checks are in this report. No computation, code or rerun is used.

## Independence

The entire permitted mathematical read set was `subject.md` and the three
extracts above, with `verification.md` as the review contract. I read those
five files, including all supplied proof and premise pages. I worked only
from the frozen text, which I left unchanged. I had no prior involvement
with this claim and received no private reasoning, other assessments,
standing records or additional mathematical guidance. I did not search
outside those files or follow links. No excluded exposure occurred. Source
identifiers and dates come from the extraction. I checked the mathematical
text there, without independently authenticating editions or the problem
website.

## Restatement

For a positive integer $s$, take $s$ distinct positive integers bounded by
$N$. Form the set of all their subset sums, including $0$. Let $g_3(s)$ be
the least possible $N$ for which no three such values $x,y,z$ satisfy
$x+z=2y$ with $y-x\ne0$. In the integers this is exactly exclusion of a
nonconstant triple, since $z-y=y-x$.

For each real $\varepsilon>0$ there are integers $d\ge2$ and $L\ge1$ such
that for every integer $\ell\ge L$,
$g_3(d\ell)/3^{d\ell}\le\varepsilon$. The choice of $d$ may depend on
$\varepsilon$. With the construction parameters fixed its maximum divided
by $3^{d\ell}$ tends to a positive constant. The claim about the minimum is
$\liminf_{s\to\infty}g_3(s)/3^s=0$. Equivalently, every $c>0$ and every
threshold admit a larger index with ratio strictly below $c$. This answers
the displayed question negatively. A full estimate of $g_k$, a full limit,
and a matching lower bound for $g_3$ at fixed $d$ are outside this claim.

## Weakest steps and independent derivations

### 1. Simultaneously small determinant and lattice separation

I checked whether a real coordinate in the lift can break integer
separation. Write $b=2m+1\ge3$ for the cycle length to keep it separate
from Costa's $d$. Use $(C_m u)_i=u_i+u_{i-1}/2$ cyclically. If
$\|C_m u\|_\infty<1$, a coordinate of maximal magnitude $M$ gives
$2M<2+M$, hence $M<2$. Suppose only $u_0$ may be nonintegral. Each nonzero
entry after it must be $\pm1$ and must have a nonzero predecessor of
opposite sign. Thus the tail consists of an alternating initial segment
followed by zeros. If $u_0=0$ the whole tail vanishes. Otherwise the last
entry is either zero or of the same sign as $u_0$ because a full tail has
even length. The inequality at index zero forces $|u_0|<1$. The tail sums
to zero or to $-\operatorname{sgn}(u_0)$, proving the strict strip bound
$|\sum_i u_i|<1$. For an integral vector this forces $u_0=0$ by the
coordinate bound just proved, hence $u=0$. Both restrictions matter.
An even cycle admits alternating $1,-1$ with image norm $1/2$, and an
integral unit vector has image norm exactly $1$.

In a lift, write each block in coordinates consisting of its sum and its
unchanged tail. The coordinate conversion has determinant one. Applying
$C$ to the vector of sums and converting back gives exactly (3)–(5),
of determinant $\det C$. For integral input, the strip bound after the
block maps makes the image of the integer sums under $C$ have norm below
one. By the preceding stage all sums vanish. The intermediate blocks
then equal the original integral blocks and vanish by the cycle result.
The base case is the $1\times1$ identity. This proves (9) at every
finite lift depth.

Only the identity and the full cycle contribute to the block determinant,
giving $1+2^{-b}$ since the cycle sign is positive. Each stage multiplies
the column sum by $3/2$ by summing all output coordinates, and introduces
at most one extra factor two in the denominator. There are $b^j$ blocks
at stage $j+1$. Write $C$ for the result after $h$ lifts. Its order is
$n+1=b^h$, $R=2^h$
clears denominators, $q=(3/2)^h$ is the column sum, and
$$
0<\log\det C=(1+b+\cdots+b^{h-1})\log(1+2^{-b})
 \le h b^{h-1}2^{-b}.
$$
Given $K>0$, take an integer $k>K$, then $h$ with $q>2k$, then $m$ large
at that fixed $h$ to obtain $\det C<2$. This gives $k\det C<q$.

For $G=RC$, subtract column zero from every other column. To see (12),
add every other row into row zero before expanding. This implicit row
operation makes the first row $(Rq,0,\ldots,0)$ and leaves the lower
minor $B$ of (11) intact. Thus $q\det B=R^n\det C$. For integer $z\ne0$,
$G(-\sum_j z_j,z)$ has last $n$ entries $Bz$ and total sum zero. Its
norm is at least $R$ by (9), so
$L_B(z)=(Bz,-\sum_i(Bz)_i)$ has the same lower bound.

Arbitrary row reduction could lose this bound. Integer column swaps,
signs and additions merely reindex $z$ bijectively. Euclidean division
strictly decreases the nonzero pivot magnitude on each nonzero remainder,
after which a gcd pivot clears the rest of the first row. The remaining
minor stays nonsingular, so induction in smaller dimension gives lower
triangular form. Reversing rows and columns preserves the norm and sum
condition, giving upper triangular form. Choose the column sign so that
$D=(-1)^n\det B>0$ for this final $B$. It equals the original determinant,
so $KD<kD<R^n$.

### 2. Exact kernel and positivity for the same coefficients

With $B$ in the first $n$ rows and last $n$ columns of $S$ and zeros
elsewhere, $S$ is strictly upper triangular. Let $U_t=I+tS$ and let
$\beta$ leave the first $n$ entries alone and subtract their sum from
the last entry. Both maps have integer inverses for every integer $t$.
The row
$$
a(t)=e_0^T U_t^{-1}\beta^{-1}
    =e_0^T\sum_{j=0}^{n}(-t)^j S^j\beta^{-1}
$$
has integer kernel exactly $\{\Phi_t(z):z\in\mathbb Z^n\}$, where
$\Phi_t(z)=\beta U_t(0,z)$. Indeed $a(t)x=0$ says that $U_t^{-1}\beta^{-1}x$
has the form $(0,z)$, with $z$ automatically integral for integral $x$. The only length
$n$ path through strictly increasing indices is $0,1,\ldots,n$.
Consequently $e_0^T S^n=(\det B)e_n^T$, and $e_n^T\beta^{-1}$ is all
ones. This checks the sign and the common leading term $Dt^n$ independently
of the cofactor expansion in (22). In particular **all** entries are
positive for sufficiently large positive $t$.

For $M=\|L_B(z)\|_\infty$, the adjugate formula and $|\det B|\ge1$ give
$\|z\|_\infty\le M\sum_{ij}|\operatorname{adj}(B)_{ij}|$. Set
$E=(n+1)\sum_{ij}|\operatorname{adj}(B)_{ij}|$. Then
$\|\beta(0,z)\|_\infty\le EM$. For $z\ne0$ and $t\ge E$,
$$
\|\Phi_t(z)\|_\infty
=\|tL_B(z)+\beta(0,z)\|_\infty
\ge (t-E)M\ge(t-E)R.
$$
This is uniform even for $z$ growing with $t$. For positive integers
$Q,t$ with $Q\le(t-E)R$, one has $t>E$. A difference of two points of
$\{0,\ldots,Q-1\}^{n+1}$ has norm at most $Q-1$. If annihilated by
$a(t)$ it must therefore be zero, even at equality in the bound on $Q$.

### 3. Transfer to the required sets, maximum and lower limit

For positive integer weights, ternary injectivity suffices. Binary
representations $u,v,w$ of a progression give equal ternary images for
$u+w$ and $2v$, so on each coordinate all three bits agree. Conversely a
ternary collision gives a nonzero difference in $\{-2,-1,0,1,2\}^s$.
Each entry can be written $u_i+w_i-2v_i$ with bits, by taking $v_i=1$
exactly for negative entries and choosing $u_i+w_i$ accordingly. If the
three resulting subset sums coincide, two distinct bit vectors still
have equal sum. Cancel their common support. The remainders are disjoint
and have the same positive sum $r$ by positivity, giving $0,r,2r$.
This case really occurs for weights $(1,2,3)$ and difference $(2,2,-2)$,
which first yields three sums of $3$. Ternary injectivity also excludes
equal weights by testing distinct unit vectors. Powers $1,3,\ldots,3^{s-1}$
give injectivity by reduction modulo three and division in succession.
Thus every minimum exists and is positive, and minimizing the largest
weight gives precisely the problem's $N$.

Fix $\varepsilon>0$ and use step 1 with $K>1/(3\varepsilon)$. Keep all
parameters fixed, set $d=n+1$, $Q=3^\ell$, $t=E+\lceil Q/R\rceil$.
Then $t\to\infty$ and $Q\le(t-E)R$. For each $0\le i\le n$, $\ell$
ternary digits encode $x_i=\sum_{j=0}^{\ell-1}\delta_{ij}3^j$ in
$[0,Q-1]$, with upper endpoint $2\sum_j3^j=Q-1$. Successive reductions
modulo three recover even strings with leading zeros. Equal ternary sums
for the indexed weights $3^j a_i(t)$ imply $a(t)x=a(t)x'$ and thus
identical strings by step 2. This rules out coincidences even across
different blocks and powers. For all large $\ell$ the weights therefore
give a set $A_\ell$ of $d\ell$ distinct positive integers with admissible
subset sums. Taking $N=\max A_\ell$ suffices regardless of how large the
subset sums are.

Write $H=\max_i a_i(t)$. Positivity gives exact equality
$\max A_\ell=QH/3$. Since $0\le t-Q/R-E<1$ and there are finitely many
fixed polynomials,
$$
0<\frac{g_3(d\ell)}{3^{d\ell}}
\le\frac{\max A_\ell}{3^{d\ell}}
=\frac13\,\frac{H}{t^n}\left(\frac tQ\right)^n
\longrightarrow \frac{D}{3R^n}<\frac1{3K}<\varepsilon
$$
where the convergence applies to the construction's ratio only.
The strict gap absorbs the rounding and lower powers for **every**
sufficiently large $\ell$.

I also tested whether changing the coefficients at fixed $d$ might remove
the positive constant. The $Q^d$ distinct integer values of the box map
lie between $0$ and $d(Q-1)H$. Thus even across such choices,
$$
\frac{\max A_\ell}{3^{d\ell}}
\ge\frac{Q^d-1}{3d(Q-1)Q^{d-1}}\ge\frac1{3d}.
$$
This restricts this block construction only.

For any threshold $s_0$ and any $\eta>0$, use $\varepsilon=\eta/2$ and
take $\ell$ beyond the resulting cutoff with $d\ell>s_0$. This puts
a ratio below $\eta$ in every tail. Nonnegativity makes every tail
infimum zero. Taking $\eta=c$ separately contradicts any proposed
eventual lower bound $c\,3^s$. Neither argument requires a common $d$
as $\eta$ varies.

## Strongest attack

Equation (25) in the coefficient source comes after the specialization
$t=2^s+E_B$, $q_0=2^{s+r}$. If that were the only range, a side $3^\ell$
would require rounding up to a dyadic side. Bounding the rounded side
by twice the desired one costs a factor $2^n$ in the leading size bound,
with $n$ itself chosen after $K$. The small determinant inequality alone
would give no such margin. I tried to find short differences outside the separated lattice.
An index gap would suffice. For example $2\mathbb Z(1,-1)$ has minimum
norm two but the form $x_0+x_1$ vanishing on it already collides on a
side-two box. Here the explicit inverse in step 2 rules out such a gap,
and Proposition 5.2 imposes no dyadic restriction. Using (21) and the
argument after (24) directly at $Q=3^\ell$ therefore succeeds. Restricting
(25) alone would not justify the proof.

## Premises and reading depth

- **Local dependencies.** None. Following the proof and both consequences
  yielded no native claim or ledger row to check at filing, no pending
  premise and no batch order. The problem page supplies definitions only.
  No conjecture, conditional assumption or formal verification is used.
- **Korsky, arXiv:2606.24139v1, 23 June 2026**, `korsky-ternary.pdf`,
  pp. 6–7, Proposition 4.1 and Corollary 4.2, (4.1)–(4.3).
  **Proof verified** for the full equivalence on finite positive integer
  sets and the minimum of the largest entry over ternary-injective tuples
  of each length $s\ge1$, as restated and checked in step 3. Even a
  convention allowing zero in $\mathbb N$ changes nothing since a zero
  entry violates injectivity. The converse proof explicitly uses the
  empty sum. This gives Costa Proposition 2.1, of which the upper-bound
  direction suffices at $s=d\ell$.
- **OpenAI, An explanation of the proof of Erdős Problem 1**, September
  2026, `coefficients.pdf`, frozen edition of
  `https://www.erdosproblems.com/static/1-proof.pdf`, §§2–6, pp. 2–8.
  **Proof verified** for the consumed construction. Lemmas 2.1, 2.3, 2.4,
  Corollary 2.2, Propositions 3.1–3.2, (9)–(16) and Lemma 4.1
  yield, for any positive integer $k$, order $n+1$ with $n\ge1$, positive
  integers $R,D$, triangular integral $B$ with $(-1)^n\det B=D$,
  $kD<R^n$, and $\|L_B(z)\|_\infty\ge R$ for each nonzero integral $z$.
  Equations (17)–(22), Lemma 5.1 and Proposition 5.2 give the integer
  $E_B\ge0$, forms at every integer $t$, common limit $a_i(t)/t^n\to D$
  and the kernel separation proved in step 2. Hence Costa Proposition
  2.2 holds for real $K>0$ by $k>K$, $E=E_B$, with eventual positivity
  and injectivity for every positive integer pair $t,Q$ satisfying the
  stated bound. The dyadic estimates (23)–(24) were read but are unused.
  No claim about the rest of Problem 1 or its formal proof is needed.
- **Costa.** I checked the written proof of both named results and each
  supporting deduction in the supplied text. The fixed-$d$ qualification
  follows from the maximum calculation and counting argument above.
  Coverage ends at these results and their application to the supplied
  formulation. It does not extend to unprovided text in any source.

## Checklist verdicts

1. **Quantifiers and scope — survives.** No almost-all upgrade or dropped
   exceptional set. Every integer past the cutoff in the chosen progression
   is covered. Only a lower limit over all indices follows here.
2. **Circularity — survives.** Separation starts at the identity and lifts
   finitely many times. Euclidean remainders and then dimension decrease.
   Digit recovery shortens a finite string. No termination or equivalent
   target is assumed.
3. **Model and convention changes — survives.** Exact integer kernels,
   digit intervals and distinct positive weights transfer to the binary
   subset sums including zero. No relaxed or averaged convergence is used.
   Model-class novelty or classification is inapplicable, and the actual
   entailment is proved in steps 2–3.
4. **Finite and statistical overreach — absent.** No finite verification,
   probabilistic heuristic, averaging, density or correlated-sample
   inference supplies an infinite claim. The examples test possible errors.
5. **Uniformity — survives.** First fix $h$ for the determinant limit,
   then fix the matrix and $E,R,D,n$ for the limit in $\ell$. The
   perturbation bound covers all integer vectors. No finite sample or
   uniform cutoff over dimensions is assumed.
6. **Extremal conclusions — survives.** The minimum exists by the powers
   of three and well ordering. Step 3 computes the exact normalized maximum
   of the construction and all tail infima of the minimum's ratio. Zero
   cannot be attained at a finite positive index.
7. **Consequences and composition — survives.** All hypotheses on the
   available weights, number of digits, realizability and size are supplied.
   The fixed-dimension limitation, lower limit and negation of the eventual
   inequality were checked separately. No unsupported clause enters the
   composition.
8. **Computation — inapplicable.** This is a written proof. There are no
   numerical brackets, iteration caps, periodic windows, harness legs
   needing failing inputs or failure exits.
9. **Reproduction — inapplicable.** No rerun instructions, computational
   coverage claims, gates, generators or cache evidence occur.
10. **Source and verdict fidelity — survives.** The named mathematical
    statements match the extracts with the range distinction addressed
    above. No prior verifier quotation occurs in the supplied claim.
    Standing text is excluded. The mathematical verdict is spelled out.

## Verdict and grading

**refutation-failed** for the full extracted claim, the written proof of
Theorem 1.1 and Corollary 1.2 and their application to the displayed
$k=3$ question. The broader estimation request remains outside the verdict.
A distinct grader must assess the report and independence separately.
