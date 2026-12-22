# Mathematical subject for Problem 1101, first question

Frozen 2026-12-22T03:06:07Z. The verification guide is
`docs/verification.md`.

Conjectures.io record `a5a12209-47df-42fd-bd72-880ff308b66d`. The comparison
files for the source card are `evidence/assets/comparator/Challenge.lean`
and `evidence/assets/comparator/comparator.json`. They name
`Bounty.Sieve1101.Finish.superpolynomial` and `Bounty.target` in
`Solution.lean`, corresponding to `Main.lean` lines 13417 and 13435.
The task header opens the namespace `Bounty` around the submission.
The formal-conjectures base is `7d1a8c9912747679d0093f6d1216420c33ee5ffa`.
The task identifier is `fc-v2-parts-i-ce5f715cbdd820595e48bd98-counterexample`,
under `versions/` of conjectures-io/conjectures-tasks at
`f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8`.

The formal question in the task's `source-metadata.json`, field
`type_pretty`, is

    True ↔ ∃ u, Erdos1101.IsGood u ∧ ∃ k, (fun n => ↑(u n)) =O[Filter.atTop] fun n => ↑n ^ k

The task mode is `counterexample`. The challenge here states the two
propositions explicitly and imports only Mathlib. The source card's
verification home is
`library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence/verify/statement_fidelity/`.

Source wiki/problems/integer_sequences/E1101/_index.md lines 25–42

**Statement.** If $u=\{u_1<u_2<\cdots\}$ is a sequence of integers such that
$(u_i,u_j)=1$ for all $i\neq j$ and $\sum \frac{1}{u_i}<\infty$ then let
$\{a_1<a_2<\cdots\}$ be the sequence of integers which are not divisible by any
of the $u_i$. For any $x$ define $t_x$ by

$$
u_1\cdots u_{t_x}\leq x< u_1\cdots u_{t_x}u_{t_x+1}.
$$

We call such a sequence $u_i$ good if, for all $\epsilon>0$, if $x$ is
sufficiently large then

$$
\max_{a_k<x} (a_{k+1}-a_k) < (1+\epsilon)t_x \prod_{i}\left(1-\frac{1}{u_i}\right)^{-1}.
$$

Is there a good sequence such that $u_n< n^{O(1)}$? Is there a good sequence
such that $u_n\leq e^{o(n)}$?

Source wiki/problems/integer_sequences/E1101/claims/2026_12_13_kruer_kohlmeyer.md lines 30–42

**Claim.** Liam Kruer and Jensen Kohlmeyer claim that every good sequence
in [[problems/integer_sequences/E1101/_index|Problem 1101]] eventually
satisfies $u_n>n^k$ for each fixed $k\in\mathbb N$. In particular, no
such sequence has $u_n=O(n^k)$ for any $k$.

**Covers.** The polynomial question in full. Superpolynomial growth is
compatible with the subexponential growth of the second question.

**Depends on.** The
[[../library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/superpolynomial|Lean theorem on growth]]
excludes a polynomial bound even on an unbounded set of indices. The target
negates the equivalence of `True` with the existence of a polynomially
bounded good sequence.

Source library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/superpolynomial.md lines 13–23

**Statement.**
[[integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/_index|Kruer and Kohlmeyer]],
`Main.lean`, `Sieve1101.Finish.superpolynomial` (line 13417). For every
$u:\mathbb N\to\mathbb N$ satisfying `Erdos1101.IsGood` and each
$k\in\mathbb N$, one has $u_n>n^k$ for all sufficiently large $n$.
Here goodness requires strict increase, pairwise coprimality, summable
reciprocals and the eventual bound of
[[../wiki/problems/integer_sequences/E1101/_index|Problem 1101]] for every
$\epsilon>0$ and every gap with left endpoint below $x$. The index starts
at zero and $t_x$ counts factors, so reindexing preserves the conclusion
by taking a larger power. The lemma `modulus_ge_two` excludes $0$ and $1$.
