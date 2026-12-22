---
name: problems/additive_bases/E0348/claims/evidence/verify/whole_claim/report
title: "Problem 348 — Independent review of the deletion classification"
desc: |
  Review for Problem 348. Finite sums and deletions count occurrences.
  Completeness means eventual coverage.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 348 — Independent review of the deletion classification

***

## Subject and independence

A fresh, isolated mathematical reviewer (GPT-6), who neither constructed
the argument nor used it in earlier work, tried to refute the entire
classification, including the central-interval theorem and both examples.
The subject was frozen on 2026-12-22 at 00:54:48 UTC. Examination began on
2026-12-22 at 00:55 UTC.

- Question — `wiki/problems/additive_bases/E0348/_index.md`, Statement.
- Target — `wiki/problems/additive_bases/E0348/claims/2026_09_09_geneson.md`,
  Claim. Deletions and finite sums use occurrences, with each index used at
  most once. Completeness means eventual coverage.
- Proof — `library/additive_bases/geneson_2026_deletion_thresholds_exponential_examples_complete_sequences/geneson_2026_deletion_thresholds_exponential_examples_complete_sequences.md`,
  §1 definitions and Theorem 1, §§2–4, in the supplied frozen version.

The allowed and actual reading consisted of the two frozen written subjects
for Problems 348 and 352 (each labelled `subject.md`) and their identical
verification rules (each labelled `verification.md`). The extracts stayed
unchanged throughout the review. The other problem has no role in this
argument. No prior judgment, private reasoning, author discussion, search
result or outside material entered the review. The locations above identify
the text as supplied. I did not compare it to another edition. All checks
are mathematical and are given here. No code or data files are needed.

## Restatement

Write $\mathrm{FS}(A)$ for the finite sums over subsets of indices of an
infinite sequence, including the empty sum. Fix any integers $0\le m<n$.
There exists a nondecreasing sequence of integers $A$ with all three
properties below exactly when $m=0$ or $m=1$.

1. $\mathrm{FS}(A)$ contains all sufficiently large integers.
2. For every set $D$ of $m$ indices there exists a threshold above which
   every integer belongs to $\mathrm{FS}(A\setminus D)$.
3. For every set $E$ of $n$ indices there are arbitrarily large integers
   outside $\mathrm{FS}(A\setminus E)$.

Equal values at different indices are distinct occurrences. The threshold
in the second condition may depend on $D$. The first condition follows
also by restoring any such $D$. No positivity assumption is made here.

For the auxiliary Theorem 2, take any nondecreasing **positive** integer
sequence $B$, prefix totals $S_j$ and prefix sum sets $P_j$, with
$S_0=0$ and $P_0=\{0\}$. For each fixed integer $T\ge1$ such that
$[T,\infty)\subseteq\mathrm{FS}(B)$, if
$\delta_j=S_j-b_{j+1}\to+\infty$, then there exists $N_0(B,T)$ such
that $[T,S_N-T]\subseteq P_N$ for every $N\ge N_0$. These are inclusive
integer intervals. Both endpoints use the original $T$.

## Weakest steps and independent verification

### 1. Locating all late holes and forcing a common cut

Complementing a selection in a prefix of total $S$ exchanges a sum $x$
with $S-x$. If $B$ is bounded, it has a constant tail $a>0$. Let the
part before that tail have total $C$. With $v$ tail copies present, any
globally represented $x\le va$ needs at most $v$ copies, by positivity.
Reflection about $(C+va)/2$ therefore handles central $x\ge C$, since
the reflected integer is at least $T$ and at most $va$. Once $va\ge C$
these ranges cover the central interval.

Now let $b_j\to\infty$. For a missing $x\in[T,S_N-T]$ take the first
$i$ with $S_i\ge x+T$. Then $i\le N$ and $T\le S_i-x<b_i+T$.
If $S_i-x<b_i$, its global representation uses only indices less than
$i$. Complementing in the first $i$ indices would give $x$. Thus
$0\le S_{i-1}-x<T$, as required in Lemma 6. Set $j=i-1$ and
$u=S_j-x$. Global representability of $x$ forces a term beyond $N$,
so $S_j\ge x\ge b_{N+1}$. For every fixed $J$ this exceeds $S_J$
eventually, uniformly in the choice of hole.

Let $H$ be the globally missing nonnegative integers. It lies in
$[1,T-1]$. One prefix suffices to represent all globally represented
integers of $[0,T-1]$, by taking one finite representation for each.
At a later cut $j$, any $u\notin H$ in this range could be complemented
to give $x$. Hence $u\in H$. If $H$ is empty, including when $T=1$,
there are no late central holes. Otherwise put $h=\max H$, $q=|H|$.

For Lemma 8 enlarge the fixed prefix to index $J$ with $b_{J+1}>3h$.
Consider a nonempty family of holes in $P_j$ with minimum tending to
infinity, maximum at most $S_j-T$, and diameter at most $2h$. Eventually
each hole $x$ exceeds both $T$ and $S_J$. The preceding localization gives
$x=S_{l_x}-u_x$, with $J<l_x<j$ and $u_x\in H$. Two such totals differ
by at most $2h+(h-1)<3h$, whereas distinct totals beyond $J$ differ by
more than $3h$. Thus one cut $l$ works for the whole family, with one
distinct label per hole. Its total dominates the minimum, so $l\to\infty$.
This argument does not require a bound on how far $l$ falls behind $j$.

### 2. Repeated terms, the next value and the potential

Use a state $(j,N,E)$ with $0\le j<N$, $\varnothing\ne E\subseteq H$
and $S_j-E$ disjoint from $P_N$. The available indices are $j+1$ through
$N$. If $j>0$, their values all equal $a$ and $b_j=a$, let $p$ precede the
whole block of $a$'s. A representation of $S_p-e$ within $p+1$ would
extend using exactly the $j-p$ indices $p+2,\ldots,j+1$ to give $S_j-e$
within $N$. Thus $(p,p+1,E)$ is valid, with no reused index. This
normalization preserves the labels. Along diverging cuts, $a\to\infty$,
so its first occurrence eventually lies beyond every fixed index, even
with unbounded block lengths. Constant states may therefore be taken
with positive $j$ and $b_j<b_{j+1}$ at all sufficiently late cuts.
States with two or more available values stay unchanged.

For any state with $a=b_{j+1}\ge T$, let $b$ be the next strictly larger
value in the infinite sequence. If $b>a+e$ for some $e\in E$, a global
representation of $a+e$ exists and uses no term above $a$. Using even
one $a$ would leave a representation of $e$. All terms are therefore
smaller than $a$ and lie among the first $j$. Complementing there and
adding index $j+1$ would give $S_j-e$. This proves Lemma 7 in the form
$1\le b-a\le\min E$, even when $b$ occurs only beyond $N$.

Subtracting an available term from each forbidden sum gives holes in
$P_j$, because any representation there could use that extra index.
There are two cases.

- With distinct available values, both $a$ and the first larger $b$
  occur by $N$. The union of the two translated families has minimum
  $\delta_j-(b-a)-\max E\ge\delta_j-2h$, maximum
  $S_j-a-\min E\le S_j-T$ eventually, and diameter at most $2h$.
  The translate by $-b$ gives a strictly smaller minimum than the one
  by $-a$. Thus even maximal overlap leaves more than $|E|$ holes.
- With constant available value $a$, the family $\delta_j-E$ has minimum
  at least $\delta_j-h$, the same upper bound and diameter at most $h$.
  It has exactly $|E|$ members.

In both cases the lower bound tends to infinity. Step 1 yields a state
$(l,j,E')$ with $l<j$, $l\to\infty$ and $|E'|$ equal to the number of
new holes. In the constant-to-constant case let $b=b_j$ and $r=j-l$.
All $r$ occurrences in $(l,j]$ equal $b$. Therefore
$$
E'=E+a-rb,\qquad
a-b\le\min E'=\min E+a-rb.
$$
The inequality uses Lemma 7 at cut $l$, since the first larger term is
$a=b_{j+1}$, just outside the new certifying prefix. Consequently
$(r-1)b\le\min E\le h$. Eventually $b>h$, forcing $r=1$ and
$\min E'>\min E$. Normalizing the result changes neither conclusion
about its labels nor divergence of the cuts.

For a constant state assign $(h+1)|E|+\min E$, and for a distinct one
assign $(h+1)(|E|+1)$. The value is integral and bounded by
$(h+1)(q+1)$. Constant-to-constant adds at least one. Constant-to-distinct
adds $h+1-\min E\ge1$. From a distinct state either output has value at
least $(h+1)(|E|+1)+1$ by the cardinality increase.

If central holes persisted at arbitrarily large $N$, step 1 and
normalization would give states with arbitrarily large cuts. Among all
potential values attained at arbitrarily large normalized cuts, take the
largest. Along a sequence realizing it with diverging cuts, one transition
gives strictly larger values with cuts still diverging. One larger value
must recur infinitely often, a contradiction. This proves Theorem 2
without assuming that a long succession of transitions stays at large
indices.

### 3. From intervals to a deletion of any prescribed size

For a nondecreasing positive integer sequence $A$ surviving every pair
deletion, restoring one term gives survival of each single deletion.
Fix a deleted index $i$. For all
large $k\ge i$ the integer $S_k-a_i+1$ must be represented after that
deletion. It exceeds the retained prefix total, so
$a_{k+1}\le S_k-a_i+1$. Hence $\delta_k\ge a_i-1$ eventually.
For unbounded terms choose $i$ first for any desired lower bound, then
take $k$ sufficiently large for that $i$. Bounded positive terms already
give diverging slack. For fixed finite $D$ of size $d$ and total $C$,
the slack after deletion equals $\delta_{k+d}-C$ at every sufficiently
late retained index $k$. This establishes both assertions of Lemma 3.

Suppose $B=A\setminus D$ is complete but fails after every additional
single deletion. Theorem 2 gives central intervals in $B$ for its own
fixed $T$. A bounded $B$ has a constant tail from which a deletion leaves
the entire sum set unchanged, so $B$ must be unbounded. Use prefix notation
for $B$, choose $b_i>2T+C$, then choose $k\ge i$ with a central interval
and $S_k\ge2T$. Fix one $j>k$ once and for all. Let $Q$ be the sums of
the tail after $k$ omitting $j$. It contains zero and is unbounded.

If all late consecutive gaps in $Q$ were at most $L=S_k-2T+1$, translates
of $[T,S_k-T]$ by those tail sums would cover a ray, including when the
gap equals $L$. That contradicts failure on deleting $j$. Thus arbitrarily
late consecutive $q<q'$ have $q'-q\ge S_k-2T+2$. Deleting $i$ as well
leaves prefix sums between $0$ and $S_k-b_i$. The missing interval
$[q+S_k-b_i+1,q'-1]$ has length
$$
q'-q-(S_k-b_i)-1\ge b_i-2T+1>C.
$$
This proves the gap assertion of Lemma 4 for any fixed $C\ge0$.
Here $C$ is the integer total of $D$. Restoring $D$ shifts sums by
amounts in $[0,C]$, so each missing interval $[u,v]$ leaves $[u+C,v]$
missing and nonempty. The same pair $i,j$ of surviving occurrences
therefore destroys completeness in $A$, a contradiction.

It follows that every finite deletion retaining completeness admits at
least one further such deletion. Starting from the empty deletion,
finite induction gives some surviving deletion of each prescribed size
(Proposition 5). Survival after every $m\ge2$ deletion implies survival
after every pair by extending that pair and restoring the extras. Taking
size $n$ now contradicts the required failure for every $n$-set.

## Integer reduction and the two constructions

A bounded nondecreasing integer sequence eventually equals a constant,
necessarily positive for completeness. Removing any prescribed finite
number of sufficiently late copies preserves all sums. Otherwise the
sequence tends to positive infinity. Discard zeros and replace the finitely
many negative terms by their magnitudes, retaining each index's identity.
The result can be sorted since only finitely many terms lie below each
bound. For any finite deletion $D$ of nonzero occurrences, each surviving
$-c$ contributes the identity $\{0,c\}=c+\{0,-c\}$. The new sum set
is the old one translated by the sum of the surviving negative magnitudes.
This total may depend on $D$, which is harmless for eventual coverage.
Every pair and every $n$-set in the new sequence corresponds to such a
deletion in the original. Those subsets alone suffice for the positive
case contradiction.

For $m=0$, binary expansion gives initial coverage. Removing $2^j$ misses
the residue $2^j$ modulo $2^{j+1}$ since smaller terms total $2^j-1$.
This holds also for $j=0$. Every nonempty deletion includes such an
occurrence and can only remove more sums.

For $m=1$, put $F_1=F_2=1$ with the Fibonacci recurrence. Telescoping
$F_r=F_{r+2}-F_{r+1}$ gives prefix total $F_{k+2}-1$. After deleting
$F_j$ a one remains. Each term before $j$ satisfies the usual interval
inequality $F_s\le F_{s+1}$. For $s>j$ the retained preceding total
plus one is $F_{s+1}-F_j\ge F_s$ since $s-1\ge j$. This includes
$j=1,s=2$. Starting at $[0,0]$, each next term at most the previous total
plus one joins two adjacent or overlapping intervals of sums. The totals
diverge, giving all nonnegative integers.

After deleting $F_i,F_j$ with $i<j$, fix $1\le d\le F_i$. The target
$F_{j+1}-d$ exceeds the available total $F_{j+1}-1-F_i$ before $j+1$
and is below $F_{j+1}$. This works even for $(i,j)=(1,2)$. For
$t\ge1$, set $s=j+2t$. A representation of $F_{s+1}-d$ can use no
index beyond $s$. Omitting $s$ leaves at most $F_{s+1}-1-F_i-F_j$,
strictly too little. Using $s$ leaves $F_{s-1}-d$, the target at $t-1$.
Induction excludes all targets, which diverge for fixed $d$. Every larger
deletion contains such a pair. This proves both advertised ranges of $n$.

## Strongest attack

I tried to keep the labels unchanged across long blocks of repeated
values. The shift $a-rb$ could be zero or negative for $r\ge2$, and
the new prefix ends before the first larger term. If the gap bound required
that term in the prefix, the argument could fail here. Lemma 7 actually
uses the larger value only to exclude possible summands in a global
representation. Its sole added occurrence is the first available one.
Applying it before normalization forces $r=1$ at late cuts. Even if moving
back across a block greatly reduces the cut index, the first occurrences
of diverging values still escape every fixed prefix. The maximal recurring
potential argument needs just one such move. I also tested whether the pair
in Lemma 4 could vary with the position of a gap. Both indices are fixed
before the arbitrarily late gaps are obtained.

## Premises and ledger

No local claim row is consumed by the theorem, constructions or consequences.
There is no pending or stale dependency and no cross-problem acceptance
order. Reading depth is **proof verified** for the supplied Theorem 1 and
its supporting arguments in §§2–4. Section 4 proves Theorem 2 using its
own localization, gap and common-cut lemmas. In §2, Lemmas 3 and 4 and
Theorem 2 supply Proposition 5. The integer reduction and §3 constructions
complete Theorem 1. The interval criterion attributed to [4] is proved
by the interval union above. The other historical references, including
[10] and [18], were unread and supply no needed assertion. The definitions
are meaningful directly. Beyond elementary integer arithmetic, order,
finite selection, induction and the finite pigeonhole principle, the proof
requires no external theorem or additional hypothesis.

## Checklist

- **Quantifiers and exceptions — satisfied.** All deletions of each
  stated size are covered where required. One surviving $n$-deletion
  suffices for exclusion. There is no density argument, discarded
  exceptional family or upgrade from almost all. The central interval
  holds for every sufficiently late prefix.
- **Circularity and termination — satisfied.** The central theorem is
  proved independently of the classification. The potential argument
  does not presuppose termination. Both inductions reduce to finite
  starting cases.
- **Model and convention changes — satisfied.** Occurrences remain distinct
  through sorting, restoration and complementation. Translation preserves
  eventual coverage. No relaxed model, averaging limit or axiom-system
  classification is used.
- **Finite and statistical overreach — absent.** The finite label set
  follows from the fixed threshold. No sample, heuristic average,
  independence assumption or finite test stands for an infinite family.
- **Uniformity and inventory — satisfied.** The label bounds and cut
  thresholds depend on $B,T$. The slack argument allows dependence on the
  fixed deletion. Every added occurrence is available in its specified
  prefix. Unbounded repetitions need no uniform length bound.
- **Extremal conclusions — satisfied.** The largest recurrent potential
  exists in a finite nonempty set under the contradiction hypothesis.
  The boundary $m=1$ is realized for every $n>1$, and $m\ge2$ is
  excluded for every $n>m$. No optimal completeness threshold is claimed.
- **Consequences and composition — satisfied.** The same $T$ enters and
  leaves Theorem 2. The strict gap length survives restoration. The
  extension and both constructions give exactly the quantified
  consequences of Theorem 1.
- **Computation — inapplicable.** No numerical routine, capped enclosure,
  statistical calculation, executable test or failure exit is involved.
- **Reproduction — inapplicable to code.** No rerun, test harness or
  cache-based gate is claimed. The independent derivations are above.
- **Source and verdict fidelity — satisfied for the supplied extracts.**
  The definitions and theorem match the stated occurrence convention
  and printed question. There is no verifier quotation to assess. The
  verdict is written in full.

## Verdict

**refutation-failed.** The written proof establishes Theorems 1 and 2 at
their stated scope. The pairs are precisely $m=0$ with $n\ge1$ and $m=1$
with $n\ge2$. I found no unresolved mathematical step. The review does
not certify historical attributions, other conventions or a formal proof,
and makes no grade or tier assertion.
