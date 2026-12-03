# Mathematical subject

Frozen 2026-12-03T08:27:30Z.

## wiki/problems/set_systems/E0020/_index.md

**Statement.** Let $f(n,k)$ be minimal such that every family $\mathcal{F}$ of
$n$-uniform sets with $\lvert \mathcal{F}\rvert \geq f(n,k)$ contains a
$k$-sunflower. Is it true that

$$
f(n,k) < c_k^n
$$

for some constant $c_k>0$?

## wiki/problems/set_systems/E0020/claims/2026_11_25_openai.md

**Claim.** The manuscript *An exponential bound for sunflowers* of the OpenAI
mathematics release (dated 24 November 2026, authored by OpenAI) states as its
Theorem 1.1 (p. 1) that for each integer $r\ge3$ there is a constant $B_r$
such that, for every integer $k\ge1$, every family of distinct sets of size at
most $k$ that contains no $r$-sunflower has at most $B_r^k$ members. With
logarithms to base two one may take

$$
B_r=2^{CH^4L^{5/2}},\qquad H=\log_2(2r),\quad L=\log_2(2H),
$$

for an absolute constant $C$, so that
$\log B_r=O((\log r)^4(\log\log(2r))^{5/2})$. An $r$-sunflower is $r$ distinct
sets whose pairwise intersections all equal one set, which may be empty (p. 1).
The manuscript's $(r,k)$ is the $(k,n)$ of
[[problems/set_systems/E0020/_index|Problem 20]]: restricted to $n$-uniform
families, the theorem gives $f(n,k)\le B_k^n+1<(B_k+2)^n$ for every $n\ge1$ and
$k\ge3$; the cases $k\le2$ are trivial, since any two distinct sets form a
$2$-sunflower. The theorem as stated would answer the Statement yes. The
Statement asks only that some $c_k$ exist: the bound on $\log B_r$ goes beyond
it, and the manuscript leaves open whether the base can be $O(r)$ (p. 1), the
stronger form Erdős and Rado suggested (Section 1.3, p. 3). The manuscript names
no Erdős problem by number. The release's README says that its manuscripts were
produced by an unnamed internal OpenAI model and that the collection includes
results at different stages of verification, not all with Lean formalizations.
The release first made the manuscript public on 25 November 2026: the commit
that adds it is dated 00:04 UTC, and it reached the release's default branch at
00:18 UTC.

**Covers.** The whole Statement, through the Lean theorem that the
Formalization paragraph describes. For each $k\ge3$ that theorem gives a
natural number $C$ such that every family of more than $C^n$ distinct
$n$-element sets contains a $k$-sunflower, so $f(n,k)\le C^n+1<(C+2)^n$ for
every $n\ge1$, and $c_k=C+2$ answers the question; the cases $k\le2$ are
trivial, as the Claim paragraph says. The Lean theorem states that some base
exists and gives no bound on it. The manuscript's bound on $\log B_r$ goes
beyond the Statement, is not formalized, and is not covered by the Lean
theorem.

**Formalization.** The release's Lean development at the pinned revision, on
the toolchain `leanprover/lean4:v4.34.1`, states
`OAI.Combinatorics.Sunflower.erdosRadoSunflower` in
`lean/OAI/Combinatorics/Sunflower/FixedBase.lean` (lines 41--48): for every
$r\ge3$ there is a natural number $C\ge1$ such that, for every $k$, every type
$\alpha$ and every finite family $F$ of $k$-element finite subsets of $\alpha$
with more than $C^k$ members, some $r$ distinct members of $F$ have one common
pairwise intersection. The base is chosen before $k$ and the ground type, so
the theorem gives $f(n,k)\le C^n+1$ for every $n$ and answers the Statement for
$k\ge3$; it does not state the manuscript's bound on $\log B_r$, which the
release's family page `lean/docs/379.md` lists as unformalized. Its proof
transfers to sets the lemma `fixedBase_words`, one base for all sunflower-free
word families over all finite alphabets. The Comparator configuration
`lean/ComparatorChallenges/Sunflower.json` names the theorem against the
challenge file `Sunflower.lean` beside it, which states it over Mathlib alone
with `sorry`, lists no definitions, and permits only the axioms `propext`,
`Quot.sound` and `Classical.choice`. The theorem's import closure holds 7,272
of the release's own modules, and a keyword search of them finds no `sorry`,
no `axiom` declaration and no `native_decide`. The copy that is built and
checked here is the port of that closure to `leanprover/lean4:v4.35.0` that
Plasma AI's Lean development for Problem 535 vendors
([[../library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/_index|card]]).
By the port's own record two proofs in it differ from the release and no
statement does, and the theorem's file differs from the release's only in the
lines that the Lean module system needs.
