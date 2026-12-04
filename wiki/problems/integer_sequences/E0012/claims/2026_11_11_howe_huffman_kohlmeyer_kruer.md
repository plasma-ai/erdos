---
name: problems/integer_sequences/E0012/claims/2026_11_11_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's Lean proof that the reciprocal sum always converges
desc: |
  Howe, Huffman, Kohlmeyer and Kruer prove that one absolute constant bounds
  the reciprocal sum of every set with property P, answering the third
  question yes, in a Lean proof that the bounty site Conjectures.io verified
  and certified. It is accepted on this corpus's kernel replay of the file and
  a graded review of its statement.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: proved
scope: partial
settles: [reciprocal_sum]
evidence:
- formalized
published: 2026-11-11
submitted: null
links:
- url: https://conjectures.io/results/86e606de-af9d-4668-b5a8-ea0fed19a8ef
  kind: record
  date: 2026-11-06
- url: https://conjectures.io/results/86e606de-af9d-4668-b5a8-ea0fed19a8ef/solution
  kind: formalization
  date: 2026-11-11
- url: https://conjectures.io/results/86e606de-af9d-4668-b5a8-ea0fed19a8ef/solution/download
  kind: formalization
  date: 2026-11-11
- url: https://conjectures.io/v1/results/86e606de-af9d-4668-b5a8-ea0fed19a8ef/pdfs/75748618-af91-4d7e-888e-58703f094ee4
  kind: preprint
  date: 2026-11-06
created: 2026-11-17T16:24:30Z
updated: 2026-12-04T06:39:09Z
---

***

**Claim.** The third question of
[[problems/integer_sequences/E0012/_index|Problem 12]] has the answer yes: if
$A$ is an infinite set of positive integers in which no element divides the sum
of two distinct larger elements, then

$$
\sum_{n\in A}\frac1n<\infty.
$$

In fact there is an absolute constant $C$ with $\sum_{a\in A}1/a\le C$ for
every such set $A$, finite or infinite. That is the manuscript's Theorem 1.3,
the absolute-constant form Erdős and Sárközy conjectured in 1970 (p. 98: "in
fact $\sum1/a_i<c$ where $c$ is an absolute constant"); the constant is
existential and not computed. The proof is a Lean file of 18,875 lines with no
import statement, submitted under the handle JenW1N to the bounty site
Conjectures.io, which had published the question as the formal-conjectures
declaration `Erdos12.erdos_12.parts.iii` with its answer stated as yes. The
file's final theorem, `Bounty.target`, takes the type of that declaration and
is closed by `Erdos12Proof.erdos_12_iii`, with no hypothesis left. The
manuscript
[[../library/integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/_index|*The three parts of Erdős Problem 12: counting functions and reciprocal sums*]]
(dated 5 November 2026, 16 pages), supplied with the record, gives the
argument.

**The formal statement.** The task is the formal-conjectures declaration
`Erdos12.erdos_12.parts.iii`
([`FormalConjectures/ErdosProblems/12.lean`](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/12.lean))
at the commit Conjectures.io's task pins, which is that public commit with
Conjectures.io's audit patch applied:

```lean
∀ (A : Set ℕ), Erdos12.IsGood A → Summable fun (n : A) ↦ (1 / n : ℝ)
```

where `IsGood A` says that $A$ is infinite and that $a\mid b+c$, $a<b$ and $a<c$
for $a,b,c\in A$ force $b=c$. The audit patch removes the open answer marker,
so that the declaration states the answer yes, and leaves `IsGood` as it was.
Since $a<b$ and $a<c$ already make $a$ distinct from $b$ and $c$, `IsGood` is
property P with three distinct elements, the reading of the problem page's
**Formulation** and of the manuscript. The sum is over the real numbers, and
`Summable` of a family of nonnegative reals is convergence of its sum. The
statement quantifies over all sets of natural numbers, $0$ allowed, a wider
class than the sets of positive integers the question asks about, and the term
$1/0$ is $0$ in Lean, so the formal statement implies the question. It also
covers the other reading, in which the two larger elements may coincide
(Problem 13's), since a set with that stronger property has property P in this
one. That reading of the statement is this page's, from the definitions at the
formal-conjectures commit the task pins, which the replay reproduced.

**Argument.** As the manuscript gives it. A finite set with property P has
reciprocal sum at most $\tfrac32$ that of its divisibility-minimal elements,
since each other element is assigned to a minimal divisor that receives no
second one, and splitting the minimal elements by their power of $2$ reduces to
odd primitive sets at a further factor $2$ (Section 8). An odd primitive set
$A$ splits by largest prime factor into prime fibers
$Q_g=\{p\ge P^+(g):gp\in A\}$, each with property P, so
$H(A)=\sum_gH(Q_g)/g$. A random model with independent geometric multiplicities
$V_p$ makes $g$ a prefix product with probability $\asymp1/(g\log P^+(g))$
(Lemma 6.1), so it suffices to bound the expected total score
$\sum_g\log(2P^+(g))H(Q_g)$ over prefixes (Section 6). On one path the least
primes of earlier fibers act as guards: a later fiber meets at most one class
of each opposite pair of nonzero residues modulo each of them (Lemma 6.2). Sets
of primes with property P have bounded reciprocal sum (Lemma 5.1), and with $k$
guards of product $M$ a set of primes above $Y\ge M^{A_0}$ has reciprocal sum
$O(2^{-k}(1+k)/\log Y)$ (Lemma 5.2). That bound comes from Brun–Titchmarsh,
the analytic large sieve, and an incompatibility between separated blocks of
rough elements (Lemma 4.1), proved from a restriction estimate for sifted
integers (Lemma 3.1). An adapted schedule activates the guards in stages, each
stage costing $O(2^{-k}(1+k))$ in expectation (Lemmas 7.1 and 7.2), which sums
to a uniform bound for odd primitive sets (Proposition 7.3). Section 9 gives the
finite version with explicit expected budgets that the Lean file follows. The
proofs have been read but not checked line by line.

**Covers.** The third question only, for sets in erdosproblems.com's reading
(two distinct larger elements) and a fortiori in the reading where the larger
elements may coincide. The manuscript also gives attributed expositions of the
first two answers (Theorems 1.1 and 1.2), which it credits to the AlphaProof
Nexus work recorded on
[[problems/integer_sequences/E0012/claims/2026_04_03_deepmind|the DeepMind claim page]];
they are not part of this claim.

**Authorship and tools.** The manuscript names its authors as Will Howe, Grant
Huffman, Jensen Kohlmeyer and Liam Kruer. The record credits the handle JenW1N,
which their Problem 156 record carries
([[problems/additive_bases/E0156/_index|Problem 156]]). The acknowledgments
say that ChatGPT and Codex, developed by OpenAI, assisted with the mathematical
development of the reciprocal-sum argument, checking calculations, literature
searches, source integration and manuscript preparation, and that the four
authors keep responsibility for the argument and its claims. The file's header
calls itself a single-file version of "the user's
chat-log-package/artifacts/lean snapshot", and Conjectures.io's review says that
the original research logs document the creation of the proof and its digest
before submission. The introduction credits the restriction estimate to Bera and
Viswanadham (arXiv:2512.21640) as a special case, the Mertens prefix weights to
Alexeev et al. (arXiv:2605.00301), and the reduction to odd primitive sets,
restricted reciprocal-sum estimates and the problem of controlling accumulated
congruence restrictions to Plasma AI's research notes, this wiki's
[[research/leads/property_p_sieve_multiplicity/_index|composite-modulus sieve lead]].
The result had not been submitted to erdosproblems.ai, whose discussion of the
problem lists no outside claim, accessed 2026-11-17.

**Depends on.** No page of this wiki is a premise: the file proves its inputs in
Lean, including the Mertens estimates adapted from the PrimeNumberTheoremAnd
project under Apache-2.0, with that attribution kept in the file, and a
large-sieve development the manuscript credits to goldbach-lean.

**Acceptance.** Formalized. This corpus's verification rebuilt the record's
solution file, unchanged, on the repository's pinned toolchain,
`leanprover/lean4:v4.34.1` with Mathlib at the revision
`lean/lake-manifest.json` pins. The kernel replayed, from an empty environment,
every declaration the target `Bounty.target` depends on, Lean core, Mathlib and
formal-conjectures included, and accepted them all. The target's axioms are
exactly `propext`, `Classical.choice` and `Quot.sound`. Its type, and every
definition its statement reaches, are identical to the formal-conjectures
statement `Erdos12.erdos_12.parts.iii` of Conjectures.io's task, at the
formal-conjectures commit the task pins, which Conjectures.io builds from a
public formal-conjectures commit and an audit patch and the replay reproduced
exactly. That statement is the claim above, as **The formal statement.** reads
it. In the same environment the uniform form, stated directly as an absolute $C$
with $\sum_{n\in A}1/n\le C$ for every $A\subseteq\mathbb N$ with the
divisibility condition, compiles from the replayed lemmas with the same three
axioms. The
[[../library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity/_index|graded fresh-context review of the statements]]
of 2026-11-29, by a reviewer and a distinct grader, both Claude Opus 5.5 agents
working from fresh contexts, found both faithful. The target says what
**The formal statement.** above reads, and that is the third question answered
yes, and that question only (the record's claim F2: verdict refutation-failed,
graded pass). The uniform form says the absolute-constant bound of **Claim.**
above (its claim F3: verdict refutation-failed, graded pass); that holds under
the recorded assumption that the receipt's theorem `uniformCheck` compiles as
quoted, against Mathlib's own `Summable`, `tsum` and `∑'`. This page's title,
description, Claim, formal statement and Covers paragraph are as the review read
them. Acceptance rests on the replay and that review. This page is dated by the
record's certification on 11 November 2026, the earliest day the result is shown
public; the record was verified on 6 November, and nothing shows that it was
public before its certification. There is no refereed publication. The
manuscript's Section 10 describes a companion file, `Erdos12AllParts.lean`, that
proves all three parts together on Lean v4.35.0-rc2; the file Conjectures.io
accepted proves the third part alone, in the namespace `Erdos12Proof`.

The certification by Conjectures.io is reported, not counted. Its Lean kernel
verified the proof on 6 November 2026 with the axioms `propext`, `Quot.sound`
and `Classical.choice` permitted, in 7 min 19 s, and with no second kernel run.
Its review approved the record on 10 November 2026, saying that the proof
establishes the reciprocal-sum conclusion for every infinite set with the
divisibility condition and that production verification and an independent
replay confirmed the exact theorem and its permitted axioms. The record was
certified on 11 November 2026 and shows the bounty as paid. Conjectures.io had
quarantined the target over the
[[problems/integer_sequences/E0012/claims/2026_07_30_ndikum_ndikum|Ndikums' claim]]
and reinstated it on 4 November 2026, recording that the claim assumes a false
growth axiom and so does not settle the target. erdosproblems.com showed the
problem open, accessed 2026-09-18.

**Replay record.**
[[../library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e0012_86e606de|The receipt of the kernel replay]].
