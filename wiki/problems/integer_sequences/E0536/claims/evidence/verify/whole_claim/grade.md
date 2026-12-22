---
name: problems/integer_sequences/E0536/claims/evidence/verify/whole_claim/grade
title: "Problem 536 — grade of the written review"
desc: |
  Grade for the review of Wang's Theorem 1.1 and its density consequence.
created: 2026-12-22T05:01:40Z
updated: 2026-12-22T05:01:40Z
---

# Problem 536 — grade of the written review

***

**PASS** for the [report](report.md). I accept **refutation-failed** for the
frozen written proof of Theorem 1.1 and its upper natural density consequence.
I found no unsupported essential inference. This is a grade of the source
proof. It assigns no native tier.

## Scope and independence

The independent grader (GPT-6) worked in a fresh grading context, separate from
the author and the independent reviewer (GPT-6). I had no role in constructing
the result or writing the report. I read only this packet. I received no
excluded mathematical material, used no outside source and executed no supplied
program. The reviewer records a separate fresh context, a charge to refute the
entire density claim, the unchanged freeze, the permitted and actual reading,
and no excluded exposure. The reported work fits that assignment. I have no
evidence of a breach. The basis for the reviewer's isolation is the supplied
record.

The subject is the 2026-12-22 04:33:26 UTC extraction in `subject.md`, covering
the Statement in `wiki/problems/integer_sequences/E0536/_index.md` and the
Claim in `wiki/problems/integer_sequences/E0536/claims/2026_07_14_wang.md`. I
graded the 2026-12-22 04:37–04:41 UTC report under `verification.md`, including
the repository-specific contract. I checked `wang.pdf` pp. 1–33, the July 22
manuscript at the August 2, 2026 revision identified in the extraction, the
three source excerpts below and `wang.py.txt` as inert text. The
[input record](_index.md) identifies the supplied files.

The report correctly restates $f(N)=o(N)$. For every $\epsilon>0$, every
sufficiently large $N$ and every subset of $[1,N]$ avoiding three distinct
integers with all three pairwise least common multiples equal, the size is
below $\epsilon N$. An infinite safe set has all its initial segment counts
bounded by these maxima. This proves the forward implication for positive upper
natural density. Neither a converse nor a sharp estimate, a translated-interval
result or a formal verification is claimed.

## Premises

I traced the reductions and the final implication. There is no consumed native
L-claim, pending standing, batch dependency or conjectural assumption. The
following external boundaries match the packet.

- `pnt.pdf` pp. 1–2, Johnston and Yang, arXiv:2204.01980v2, Corollary 1.3
  (1.6), gives the stated bound with $9.59$, exponent $0.515$ and decay
  $0.8274$ for $x\ge2$. Only this statement is taken on authority. The
  inconsistent expression in (1.9) is unused. For $R=\pi-\mathrm{li}$,
  integration against $g\,dR$ on $(3,x]$ contributes the two endpoint terms and
  $-\int_3^x g'R$. With $u=\sqrt{\log t}$ the tails for $1/t$ and $\log t/t$
  are bounded by integrals of a polynomial times $e^{-cu}$, allowing a smaller
  positive $c$. The main terms are $\log\log x$ and $\log x$ up to constants.
  Passing to $1/(p+1)$ loses a convergent sum with tail $O(1/x)$, and passing
  to $\log p/(p-1)$ adds a bounded sum. This gives (2.2)–(2.4) with the
  required errors.
- `bt.pdf` p. 1, Yamada, arXiv:2312.16090v1, (1) and the attribution after (2),
  states the interval result with constant two. Modulus and residue one cover
  all primes, and $2\le h\le x$ implies $h>1$. This is a secondary statement
  check. The report also proves the local upper bound directly by (2.2) with
  endpoint atoms.
- `cap.pdf` pp. 1–3, Ellenberg and Gijswijt, arXiv:1605.09223v1, Theorem 4,
  applies to three unit coefficients over $\mathbb F_3$. A non-diagonal
  solution is precisely a nonconstant line. The report verifies the specialized
  proof. For $d=\lfloor4H/3\rfloor$, the maximal support argument and the rank
  bound give $|A|\le 2m_{d/2}+3^H-m_d$. Exponent reversal sends the last
  complement to degree at most $2H-d-1<2H/3$. The generating polynomial at
  $1/2$ therefore gives the required relative bound $3\kappa^H$ with
  $\kappa^3=343/432$.

## Independent mathematical checks

**Reductions and moving cutoffs.** At every prime the maximum exponent must
occur at least twice. The third exponent is the exponent of $abc/L^2$, and the
three deficiencies have disjoint supports. Scaling preserves distinctness and
common pairwise least common multiples. In the fixed-prime envelope the
report's difference expansion counts the endpoint $m=N/n$ exactly. Relative to
the main integral the discrepancy per increment is $O_P(1)$, summing to
$O_P(b_P(N))=o(N)$ for fixed $P$. Removing exactly the unit exponents gives
reversible sections. Their integrated bounds have factor $1/m$, including the
empty support. The local masses at primes in $E$ are $1-p^{-2}$ and $p^{-2}$,
so the only discarded probability is at most $\sum_{p\in E}p^{-2}$.

Disjoint nonempty petals give injectivity and equal pairwise unions along each
line. A maximizing family can change at every prefix. For one shared uniform
$U$, the cutoff $D/U$ above the maximum product $D$ differs in total variation
from $d/U$ for a word of product $d$ by exactly $1-d/D\le 2\zeta$. The latter
kernel applied to $\mu_R$ gives the canonical prefix law. The same event can
therefore be averaged over all words without multiplying the error by the word
count. I also get the manuscript's variation costs $\epsilon+2\zeta$ above the
strip, $2\zeta+6\zeta$ inside it and at most $\zeta$ for normalization. The
factor of one half for probability distance is correct.

**First moment.** The band errors $e^{-cT^{\vartheta/2}}$ and the single
endpoint mass bound $e^{-T^\vartheta}$ are smaller than every fixed power of
$w$ under (5.5). Subtraction gives a uniform upper bound $O_{C_0}(w/\inf I)$
even for a singleton and a positive lower bound proportional to $w$ for the
specified intervals of length $w/4$ in the interior. Independent Poisson arrays
differ from the categorical law by at most $16\sum h_p^2=o(w^2)$ in total
variation. The time change after depth 75 is $t/3+o(1)$ uniformly up to the
terminal depth. For the exponential process the logarithm of the expected
multiplicative increment per unit time is $q\gamma+e^{-\gamma}-1\le-3/5000$.
Bounded-grid stopping and right continuity control strict crossings over the
whole interval.

I checked the finite margins independently. The five-term lower sum for
$\log 3$ is $88583/80640>549/500$, giving
$a(1-\vartheta)\log 3>2512773/2500000>1$. The floor loss is at most
$3=(a_0-a)75$. The degree-seven exponential sum at $7/2$ is $66007/2048>32$.
The positive series also gives $374e^{-74}<561/1874161<1/200$ and
$800e^{-75}<64/5625<1/8$. The four buffer intervals have limiting intensity
$1/24$ each. The fixed count prescriptions therefore have positive limiting
probability. Profile and tail failures together cost at most $1/4$
independently of these prescriptions, by a union bound on the deeper arrays.
Neither condition inspects the two free restrictions. Even if the target
intervals coincide, the two labels use independent arrays. Centers in
$[.47,.53]$ and $w\le1/20$ suffice for containment and the fixed-length lower
bound. Two correcting hits give a fixed multiple of $w^2$ before the negligible
unconditional coupling loss.

**Second moment and attack.** Conditional on the root, independent colors give
uniform nine-point marks. Complement selection has probability $1/(3p)$. The
report attacks the rank-one diagonal and the empty root, which would defeat an
unprofiled small-ball estimate. The actual profile forces $K\ge a\lambda$ and,
by taking left limits, gives $u_{(i)}\ge\ell_i$. Thus $3^{-a\lambda}=o(w)$ and
$\sum 3^{-i}/\ell_i$ converges since its eventual ratio is $e^{1/a}/3<1$.

Each nonzero mark has exactly three grid points on its span. This gives 48
ordered independent pairs and inverse row norms at most two by the integer
determinant bound. The first two independent pivot ranks $i,j$ have mass
$16\,3^{-i-j}$, rank one with first nonzero mark at $i$ has mass $8\,3^{-K-i}$,
and the zero string has mass $9^{-K}$. The full string probability survives the
reindexing. The support probability equals the residual probability times the
insertion odds $1/(pq)$ or $1/p$. With ranks fixed, the residual marks retain
their order and displacement even for adjacent pivots in a single gap. Each
residual fixes the original length. There is no sum over possible lengths for
that residual. The two projected intervals cost $O(w^2/(\ell_i\ell_j))$, and
one interval costs $O(w/\ell_i)$. Keeping the length constraint for rank one
makes both low-rank contributions $o(w^2)$. This resolves the attack after
averaging over supports.

For each missing selection the top eligible pivot has odds $1/(3p-1)\le1/p$ and
weight at least $e^{-75}$. The interval for its total weight is fixed by the
two root colorings, with length at most $2w$. Conditional independence gives
$O(w^2)$ for the two selections, including repeated primes across copies.
Combining with the root probability gives $O(w^4)$ for joint success in two
completions of one root. The one-copy probability is $\gg w^2$. The resulting
second-moment constant is independent of $H,M$ and the admissible function. The
threshold can depend on that function.

**Composition.** The report correctly distinguishes the missing set from its
weight on pp. 27–28, uses both conditions in (5.5), and requires disjointness
across all groups. Sampling within a group is independent conditional on the
active index. The variance calculation uses independence under the reference
product law. The actual marginal has the mixture density of (7.5), so the
phrase “ambient word law” on p. 31 can only describe the reference. These
readings follow from the formulas and construction. They require no additional
premise for Theorem 1.1.

Now let $K$ denote the uniform second-moment bound in (6.35). Averaging the
unit-mean densities gives variance at most $(K-1)/M$. Telescoping across groups
costs at most $H\sqrt{K/M}$ in mean absolute deviation. Pairwise log
differences per active group are bounded by $Tw=\eta$. For fixed $H,M$, the
positive exponents satisfy $b_{j+1}=\vartheta^2b_j<\vartheta b_j$ and
$L^{\vartheta b_{HM}}/\log L\to\infty$. Thus all bands are disjoint and
eventually inside $E_y$. Each uses $\eta_y=b_j/\log T_j$, and finitely many
thresholds suffice. The cap term, mixture error and imbalance vanish in the
stated order of choices. The fixed-$y$ limsup in $N$ then has arbitrarily small
upper bounds including the square-sum tail.

## Contract and limits

The report supplies every required part, including explicit checklist findings,
three independent derivations, a substantive attempted refutation and its
resolution, premise depths and full verdict wording. The mathematical arguments
cover arbitrary lengths and all essential finite comparisons. No proof step
needs a computational run. I confirmed from the inert text that the companion
enumerates mark strings through length five, checks the expressions through
eight and samples twelve band exponents. Its optional squarefree check builds
union into the operation. The grade does not certify execution, Appendix A's
runtime assertions, external analytic proofs or any broader manuscript claim.
No report or subject correction is required for this scope. This packet alone
establishes no archival filing or public status.

Graded on 2026-12-22 at 04:43:27 UTC.
