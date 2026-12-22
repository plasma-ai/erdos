# Mathematical subject for Problem 873

Frozen 2026-12-22T03:12:16Z. The verification guide is
`docs/verification.md`.

Source repository peilinliu66-dev/jsp-000737-lean at
`103c3009c4563e483cc3c9ae883917f01f048851`.
The selected statements in `JSP724.lean` are

- `Erdos873.uniform` (lines 106–107)
- `Erdos873.erdos_873` (lines 173–174)

The comparison files for the source card are
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`.
The challenge imports Mathlib and uses placeholders for the proofs.

Source wiki/problems/integer_sequences/E0873/_index.md lines 25–37

**Statement.** Let $A=\{a_1<a_2<\cdots\}\subseteq \mathbb{N}$ and let $F(A,X,k)$
count the number of $i$ such that

$$
[a_i,a_{i+1},\ldots,a_{i+k-1}] < X,
$$

where the left-hand side is the least common multiple. Is it true that, for
every $\epsilon >0$, there exists some $k$ such that

$$
F(A,X,k)<X^\epsilon?
$$

Source wiki/problems/integer_sequences/E0873/claims/2026_12_12_liu.md lines 30–33

**Claim.** Peilin Liu claims that for each $\varepsilon>0$ there is a
single $k$ for which $F(A,X,k)<X^\varepsilon$ for all strictly increasing
sequences $A$ of positive integers and all real $X>0$. This gives the
affirmative answer to [[problems/integer_sequences/E0873/_index|Problem 873]].

Source wiki/problems/integer_sequences/E0873/claims/2026_12_12_liu.md lines 45–47

**Formalization.** Liu credits OpenAI Codex with assistance. The Lean
theorem `Erdos873.uniform` gives the uniform conclusion, and
`Erdos873.erdos_873` specializes it to the given sequence.

Source library/number_theory/liu_2026_number_theory_notes/erdos_873.md lines 22–27

**Statement.** For every $\varepsilon>0$ there is a positive integer $k$
such that, for every strictly increasing sequence $A$ of positive integers
and every real $X>0$, fewer than $X^\varepsilon$ consecutive blocks of
$k$ terms have least common multiple strictly below $X$. This is uniform
in $A$, stronger than allowing $k$ to depend on $A$ in
[[../wiki/problems/integer_sequences/E0873/_index|Problem 873]].
