---
name: problems/irrationality/E0267/claims/evidence/verify/whole_claim/report
title: "Problem 267 — Irrationality of a sum of reciprocal Fibonacci numbers"
desc: |
  Review for Problem 267. Theorem 1 applies to every fixed ratio greater than
  one.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 267 — Irrationality of a sum of reciprocal Fibonacci numbers

***

## Subject and independence

**Independent mathematical reviewer (GPT-6).** I examined the whole written
proof on 2026-12-22 at 00:55 UTC, using the text frozen on 2026-12-22 at
00:54:48 UTC.

- The question is the Statement in
  `wiki/problems/irrationality/E0267/_index.md`.
- The claim is the Claim in
  `wiki/problems/irrationality/E0267/claims/2026_12_17_an.md`.
- The proof is the supplied `Erdos267.tex`, definitions and §§1–4, reproduced
  in `subject.md`, lines 30–255. The review covers Theorem 1 for every fixed
  real $c>1$ and the structural argument, including the converse and orbit
  sum formula.

I worked in a fresh context, with no part in constructing either proof and
no prior use of either result. The complete allowed and actual file read
set was `subject.md` and `verification.md` for each of Problems 267 and 392.
I read the unchanged frozen extracts. No private rationale, author
discussion, earlier verdict, outside search or other excluded material
entered the review. The other problem supplies no premise. All independent
checks are mathematical and appear below. No code or data are required.

## Restatement

Fix any real $c>1$. For every **infinite** sequence of positive integers
$n_0<n_1<\cdots$ with $n_{i+1}\ge c n_i$ at every $i\ge0$, put
$\mathcal A=\{n_i:i\ge0\}$ and $S=\sum_{m\in\mathcal A}1/F_m$. Then $S$
is irrational. The change from one-based to zero-based numbering concerns
the sequence positions alone. The recurrence with $F_0=0,F_1=1$ gives
the printed $F_1=F_2=1$. No denominator is $F_0$, and indices 1 and 2
can each occur even though their Fibonacci values coincide.

More precisely, for $K=\mathbb Q(\sqrt5)$, one has $S\in K$ exactly when
$\mathcal A$ is the disjoint union of a finite set and finitely many orbits
$\{2^j m:j\ge0\}$ with positive integer roots. For any such decomposition
with $h$ orbits, $S=q-h\sqrt5/2$ for some rational $q$. Infinitude forces
$h\ge1$.

## Weakest steps

### 1. Isolating an integer coefficient by the two real embeddings

Put $\varphi=(1+\sqrt5)/2$ and $\rho=\varphi^{-1}$. The two roots
$\varphi,-\rho$ of $z^2=z+1$ give
$\sqrt5F_m=\varphi^m-(-\rho)^m$ by checking the recurrence and initial
values. Thus the expansion of $1/(\sqrt5 F_m)$ has terms
$(-1)^{mj}\rho^{(2j+1)m}$ for $j\ge0$. Their absolute sum over all
$m\ge1$ is at most $\rho/((1-\rho)(1-\rho^2))$. Regrouping gives
$V=S/\sqrt5=\sum_{u\ge0}C_u\rho^u$ with integer coefficients. Component
$b_m$ vanishes at zero and outside the positive odd multiples of $m$.
Adding $4m$ preserves this support on nonnegative arguments and adds two
to $j$ on it, preserving the sign. At a positive hit the two-adic orders
of $m$ and the argument agree.

There are at most $1+\log N/\log c$ indices up to $N\ge1$, since
$n_i\ge c^i$. Let $H=2^{w^5}$ and $D=1+w^5\log 2/\log c$. For integers
$0\le N\le H$, $j\ge0$, there are at most $D+j$ indices up to $N+j$.
Consequently the tails $R_N=\sum_{j\ge0} C_{N+j}\rho^j$ satisfy

$$
|R_N|\le D/(1-\rho)+\rho/(1-\rho)^2.
$$

This controls even terms beyond $H$. Suppose $V\in K$ and clear its
denominators in the basis $1,\varphi$ by a fixed positive integer $b$.
Since $R_0=V$ and $R_{N+1}=\varphi(R_N-C_N)$, the integer coordinates
of $bR_N$ evolve as $(A,B)\mapsto(B,A+B-bC_N)$. Conjugating this finite
recurrence gives $T_{N+1}=-\rho(T_N-bC_N)$ for $T_N=A_N-\rho B_N$.
Hence $|T_N|\le |T_0|+bD\rho/(1-\rho)$ for $N\le H$. This avoids
conjugating an infinite series outside its convergence region.

For integer centers $x,y\ge w$ with $\max(x,y)+w+1<H$, agreement at
offsets $-w,\ldots,-1$ gives
$R_{x-w}-R_{y-w}=\rho^w(R_x-R_y)$. The norm of **the scaled difference**
$b(R_{x-w}-R_{y-w})$ is its product with $T_{x-w}-T_{y-w}$. It is an
integer, since the norm of $A+B\varphi$ is $A^2+AB-B^2$, and is nonzero
for a nonzero field element. Its absolute value is
$O_{c,b,V}(w^{10}\rho^w)<1$ eventually, uniformly in both centers.
Therefore $R_x=R_y$. Agreement at offsets $1,\ldots,w$ leaves
$|C_x-C_y|=\rho^{w+1}|R_{x+w+1}-R_{y+w+1}|<1$, forcing equality.
The extra index in the size hypothesis is exactly the first unchecked
tail position.

### 2. Excluding a record uniformly over odd primes and exponents

First check the finite sieve. Use its notation $A$ for the finite set of
moduli and $P$ for the primes. Fix $m\in A$ and an integer $|r|\le w$.
A row $s$ is bad if two distinct $t,u\in P$ give hits on the shifted
side $at+Xs+r$. At $r=0$ this cannot happen for $m\le aT$ by hypothesis
or for $m>aT$ because $0<|a(t-u)|<m$. At $r\ne0$ suppose a second row
$v\ne s$ gives even one hit at $z$. Subtract the two hits in row $s$ and
eliminate $X$ between rows. This gives

$$
m\mid a(t-u),\qquad m\mid a(sz-vu)+r(s-v).
$$

Multiplying the second relation by $t-u$ and using the first forces
$m\mid r(s-v)(t-u)$, impossible since its absolute value lies in
$[1,wT^2]$ and $wT^2<a\le m$. This argument cancels no possibly
noninvertible residue. There is at most one bad row per pair $(m,r)$.

Write $J=|A|(2w+1)$. Avoiding at most $J$ rows fixes an $s$ for which
each shifted condition excludes at most one $t$. On the unshifted side
two hits at nonzero offset imply $m\mid r(t-u)$ by cross multiplication,
again impossible. At zero offset with $m>a$, two distinct primes would
give $m\mid\gcd(at,au)=a$. The sole allowed unshifted hit is $(a,0)$.
At most $2J$ candidates for $t$ are excluded after fixing $s$, and
$|P|>2J$ suffices. The two choices can coincide.

Now suppose an odd prime $p$ has a new positive valuation record
$e=v_p(a)$ at $a\in\mathcal A$. Set $w=\lfloor(\log_2 a)/4\rfloor$,
$T=2^w$, and let $X$ be the least common multiple of $4m$ over
$m\in\mathcal A$ with $m\le aT$ and $v_p(m)<e$, or one for the empty
set. Then $v_p(X)<e$ by oddness. For all large $w$,

- $wT^2<2^{4w}\le a$ and $aT<2^{5w+4}$.
- There are $O_c(w)$ terms at most $4aT$ in the least common multiple.
  Thus $\log X=O_c(w^2)$ and $U=aT+XT+w+1$ has $\log U=O_c(w^2)$.
  In particular $U<2^{w^5}$.
- The set $A=\{m\in\mathcal A:m\le U,\ 4m\nmid X\}$ has at most
  $1+\log U/\log c=O_c(w^2)\le w^6$ members. All earlier indices are
  covered by $X$ and $a$ is not, so $\min A=a$.
- The primes up to $T$ excluding $2,p$ number at least
  $(T\log 2-\log(T+1))/\log T-2$, eventually greater than
  $2w^6(2w+1)$. A proof of this estimate appears below.

Every $m\in A$ at most $aT$ is divisible by $p^e$. Since $p\nmid s$,
$at+Xs$ is nonzero modulo $p^e$. This verifies the shifted zero-offset
hypothesis, including $m=a$. The sieve supplies centers $x=at$ and
$y=at+Xs$ with $x\ge w$ and $y+w+1\le U$. Indices exceeding $U$ miss
both windows. Indices with $4m\mid X$ agree throughout by periodicity.
For the rest, the sieve leaves just $b_a(x)=(-1)^{a(t-1)/2}=\pm1$
because $t$ is odd. This contradicts step 1.

The threshold depends on $c,b,V$, independently of $p,e$. Thus a single
finite prefix contains every record. The odd part of the product of that
prefix, taken as one if empty, is a common multiple $L$ of all odd parts.
Any violation would have a first excess valuation at some odd prime.

### 3. Forcing a full orbit and proving termination after deletion

Assume $S\in K$, equivalently $V\in K$. The odd parts divide the fixed
odd $L$. Infinitude then forces unbounded two-adic orders. Choose $W\ge4$
so step 1 and $2^wL(1+L^2)+w+1<2^{w^5}$ hold for every $w\ge W$.
The minimum $d$ of the odd parts among members of order at least $W$
exists and is attained. For any such $x=2^wd$ compare $y=x(1+L^2)$.
Both fit the windows, and $v_2(y)=w+1$ since $L^2\equiv1\bmod 4$.

For $v_2(m)\le w-2$, $4m\mid xL^2$ because the odd part of $m$ divides
$L$. Higher-order $m$ and both centers are multiples of $2^{w-1}>w$,
so no such $m$ hits a nonzero offset. At either center a contributing
index must have that center's order and odd part dividing both the center
and $L$. Since $\gcd(L,1+L^2)=1$, its odd part divides $d$. Minimality
forces equality. Thus $C_x=1$ and the only possible contributor at $y$
is $2x$, with coefficient $+1$ if present since $2x$ is even and
$y/(2x)$ is odd. Step 1 forces membership. The same $W,d$ work at
each successive level, proving membership of the whole orbit from an
even minimizing root $m$. Members of order below $W$ are bounded by
$2^W L$, so eventually every odd part is at least $d$.

For even $m$, put $z=\varphi^m$ and $D_m=\sqrt5/(z-1)$. Directly,

$$
D_m-D_{2m}=\frac{\sqrt5 z}{z^2-1}=\frac1{F_m},
\qquad
2F_m(D_m+\sqrt5/2)=z+z^{-1}+2=2F_{m+1}-F_m+2.
$$

The first equality uses $\sqrt5 F_m=z-z^{-1}$. The last uses Binet's
formula at $m,m+1$. As $D_{2^j m}\to0$, the orbit sum is
$D_m\in\mathbb Q-\sqrt5/2$. An odd root adds a rational first term to
the even-root tail. These identities also prove the converse for any
disjoint decomposition by absolute convergence.

After deleting the forced orbit, the remaining sum still belongs to $K$.
Any infinite remainder inherits the ratio bound by multiplying successive
inequalities across skipped indices. It retains the same common multiple
$L$. The window threshold may be chosen anew for each remainder. Every
index of odd part $d$ at least $m$ belongs to the removed orbit, so
eventually the remaining odd parts are at least $d+1$. Each subsequent
orbit contains arbitrarily large indices, hence its odd part is strictly
larger than that of its predecessor. These odd parts are divisors of the
original $L$, a finite set. Therefore some finite number $h\ge1$ of
deletions leaves a finite set. Its sum is rational, proving
$S\in\mathbb Q-h\sqrt5/2$ and excluding rational $S$. If $S\notin K$,
irrationality is immediate.

## Strongest attack

I tried to defeat the sieve with moduli sharing large factors with $a$
or $X$. A single congruence can then admit many multipliers, and
discarding one multiplier per congruence without controlling the row
would fail. The two-row divisibility argument in step 2 rules out every
other row as soon as two hits occur in one row at a nonzero offset.
At zero offset the separate valuation exclusion and size test apply.
No coprimality of a modulus with $a$ or $X$ is needed. I also tested
whether changing the record prime at every large index could evade
the contradiction. The estimates for $X,U$ count all eligible indices
and at most two primes are ever excluded from the candidate pool.
No threshold grows with the record prime or exponent.

## Premises and ledger

The full list of consumed native claim rows is empty. The two lemmas
and two propositions are proved within the supplied extract. The
dependency order is the signed expansion and window lemma, the separate
finite sieve, the odd-part bound, propagation, and deletion using the
orbit identity. No pending grade, live standing, stale mark or
cross-problem acceptance order affects this chain. Membership in $K$
is a case of the proof, with its complement covered above.

The only cited prime estimate needed is in `Erdos267.tex` §3, proof of
the odd-part proposition, reproduced on lines 180–182. For integer $T\ge2$
the largest binomial coefficient $\binom{T}{\lfloor T/2\rfloor}$ is at
least $2^T/(T+1)$ by summing the row. For each prime $p\le T$, counting
multiples of each $p^j$ in the three factorials gives a difference of
floors equal to zero or one at each power. Its valuation is therefore
at most $\lfloor\log_p T\rfloor$. Each prime contributes a factor at
most $T$, so the coefficient is at most $T^{\pi(T)}$. Taking logs gives
the exact estimate used for $T=2^w$. This independently proves the
required inequality. The bibliographic key in the extract supplies no
separate edition here, and its external entry was unread. No inference
depends on that entry or on the historical attribution of the expansion
and norm method. The mathematical interfaces are proved above.

## Checklist

| Item | Finding |
| --- | --- |
| Quantifiers and scope | Satisfied for every fixed real $c>1$, including $1<c<2$. No uniform threshold as $c$ tends to one is required. |
| Almost all versus all | No upgrade. Every large record is excluded and the finite prefix is retained in $L$. |
| Induction presupposing termination | Absent. The orbit induction uses a fixed threshold. Deletions strictly increase an odd part in a finite set. |
| Probabilistic heuristics and correlated samples | Inapplicable. The sieve uses worst-case union bounds, with no independence assumption. |
| Circularity | Absent. The field-membership case starts from a denominator and recurrence alone. Neither orbit structure nor irrationality is assumed. |
| Exceptional sets | Earlier indices, off-window terms, small two-adic orders and the finite remainder are all accounted for. |
| Finite verification overreach | Absent. The sieve is proved for general parameters and applies at every sufficiently large record. |
| Relaxed system and conventions | The expansion is absolutely convergent. Divisibility is only a necessary hit test, and the surviving central signs are checked separately. |
| Model-class transport and entailment | No axiom extension is involved. The series and the original sum are linked by an exact identity. |
| Uniformity over infinite families | The norm bound is uniform in admissible centers. Record thresholds are uniform in $p,e$. Each infinite remainder may have its own denominator. |
| Extrema in claimed units | The least odd part is attained among actual high-order members. No extremal gap or sharp threshold is asserted. |
| Consequences | Both directions of the structural result hold. Every orbit contributes radical coefficient $-1/2$, and infinitude makes the total nonzero. |
| Required inventory hypotheses | Satisfied. The prime pool exceeds the exclusion count. The fixed common multiple bounds all later odd parts. |
| Composition | The sieve windows meet every rigidity hypothesis. The remainder satisfies every hypothesis needed for another deletion if infinite. |
| Computation and certified brackets | Inapplicable. The finite calculation is symbolic, with no approximation or iteration cap. |
| Failing inputs for test legs | Inapplicable. There is no test harness. |
| Reproduction and cached gates | Inapplicable. No executable check, rerun claim or cached evidence enters the proof. |
| Source and verdict fidelity | The theorem matches the supplied question under the given index convention. No verifier quotation or outside source ruling is used. |
| Verdict wording | Given in full below. |

## Verdict

**refutation-failed.** The supplied proof establishes irrationality for the
entire printed range, including the structural deductions above. I found
no unresolved mathematical premise in that scope. This review covers the
supplied written version only and does not certify external source history
or a formalization.
