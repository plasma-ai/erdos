# Mathematical subject for Problem 774

Frozen 2026-12-22T03:30:49Z. The guide is `docs/verification.md`.

Conjectures.io record `697cba67-ca9f-4e38-9825-f3785e92c738`.
The formalized task `fc-v2-erdos774-erdos-774-5800b4fb66835797923f8daf-formalized` is in
`versions/` of conjectures-io/conjectures-tasks at
`f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8`.
The formal-conjectures base is `7d1a8c9912747679d0093f6d1216420c33ee5ffa`.
The task header opens `Bounty` around the submitted `Main.lean` in
`Solution.lean`. The following declaration lines count from the start
of the unwrapped submission.

- `Bounty.Erdos774.erdos774_uniform` at line 5424
- `Bounty.target` at line 5434

The task names `Bounty.target`. The additional comparison is the
uniform coloring statement on the claim and result pages. Its four
local predicates have independent statements in `Challenge.lean`.

The task uses the following source type for `Erdos774.erdos_774`
in `source-metadata.json`, field `type_pretty`.

    True ↔
      ∀ (A : Set ℕ), A.Infinite → A.IsProportionatelyDissociated → ∃ T, (∀ S ∈ T, S.IsDissociated) ∧ T.Finite ∧ A = ⋃₀ T

The challenge imports only Mathlib. The comparison files relative to the
source card are `evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`. The review home is
`library/integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/statement_fidelity/`.

Source wiki/problems/integer_sequences/E0774/_index.md lines 25–33

**Statement.** We call $A\subset \mathbb{N}$ dissociated if $\sum_{n\in X}n\neq
\sum_{m\in Y}m$ for all finite $X,Y\subset A$ with $X\neq Y$.

Let $A\subset \mathbb{N}$ be an infinite set. We call $A$ proportionately
dissociated if every finite $B\subset A$ contains a dissociated set of size $\gg
\lvert B\rvert$.

Is every proportionately dissociated set the union of a finite number of
dissociated sets?

Source wiki/problems/integer_sequences/E0774/claims/2026_12_12_kruer_kohlmeyer.md lines 28–33

**Claim.** For every $c>0$, Liam Kruer and Jensen Kohlmeyer claim one
finite number of colors suffices for all subsets $A$ of the natural numbers
in which each finite $B\subseteq A$ contains a dissociated subset of size
at least $c|B|$. Each color class is dissociated. In particular, any
infinite such $A$ is a finite union as in
[[problems/integer_sequences/E0774/_index|Problem 774]].

Source library/integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/erdos774_uniform.md lines 13–22

**Statement.** In the
[[integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/_index|JenW1N solution]],
`Erdos774.erdos774_uniform`, lines 5424–5425, states that for every real
$c>0$ there is $k\in\mathbb N$ with the following property. Suppose every
finite $B\subseteq A\subseteq\mathbb N$ contains a set $D$ of size at
least $c|B|$ whose finite subsets all have distinct sums. There is a map
$\mathbb N\to\{0,\ldots,k-1\}$ whose fibers restricted to $A$ each have
distinct finite subset sums. Taking the family of fibers gives the finite
union for infinite $A$ in
[[../wiki/problems/integer_sequences/E0774/_index|Problem 774]].
