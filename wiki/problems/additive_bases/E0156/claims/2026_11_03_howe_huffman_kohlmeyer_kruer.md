---
name: problems/additive_bases/E0156/claims/2026_11_03_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's Lean proof of maximal Sidon sets of size O(N^{1/3})
desc: |
  Howe, Huffman, Kohlmeyer and Kruer construct maximal Sidon sets in
  $\{1,\ldots,N\}$ of size $O(N^{1/3})$, answering the question yes, in a Lean
  proof that the bounty site Conjectures.io verified and certified. It is
  accepted on this corpus's kernel replay of the file and a graded review of
  its statement.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: proved
scope: full
evidence:
- formalized
published: 2026-11-03
submitted: 2026-11-05
claim_id: 01M6NY80GDKW6HGD0VFWGKM3VM
links:
- url: https://conjectures.io/results/86a1df7c-3b48-45e9-b28c-1690a27a8570
  kind: record
  date: 2026-11-02
- url: https://github.com/lkruer/conjectures/tree/bb0951eb0c8155f10fddb74fa66162f4b5cb0668/problems/erdos-156
  kind: formalization
  date: 2026-11-03
- url: https://conjectures.io/results/86a1df7c-3b48-45e9-b28c-1690a27a8570/solution
  kind: formalization
  date: 2026-11-06
- url: https://conjectures.io/results/86a1df7c-3b48-45e9-b28c-1690a27a8570/solution/download
  kind: formalization
  date: 2026-11-06
- url: https://conjectures.io/v1/results/86a1df7c-3b48-45e9-b28c-1690a27a8570/pdfs/23c010b5-c7fe-4484-b3d3-4b4635fdd45b
  kind: preprint
  date: 2026-11-05
- url: https://erdosproblems.ai/problems/156#claim-01M6NY80GDKW6HGD0VFWGKM3VM
  kind: discussion
  date: 2026-11-05
created: 2026-11-17T00:30:38Z
updated: 2026-11-29T05:11:12Z
---

***

**Claim.** The answer to
[[problems/additive_bases/E0156/_index|Problem 156]] is yes: there are absolute
constants $C>0$ and $N_0$ such that for every $N\ge N_0$ some maximal Sidon set
$A\subseteq\{1,\ldots,N\}$ has $|A|\le CN^{1/3}$. Here a Sidon set is one whose
pair sums $a+b$, diagonal sums $2a$ included, are distinct up to order, and
maximal means maximal under inclusion among the Sidon subsets of
$\{1,\ldots,N\}$. This is the manuscript's Theorem 1.1. With its Proposition
1.2, the counting bound $|A|\ge(N/3)^{1/3}$ for every maximal Sidon set in
$\{1,\ldots,N\}$, it gives the order $N^{1/3}$ exactly, improving Ruzsa's
$O((N\log N)^{1/3})$ [Ru98b]. The proof is a Lean 4 file submitted under the
handle JenW1N to the bounty site Conjectures.io, which had published the problem
as the formal-conjectures declaration `Erdos156.erdos_156` with its answer left
open. The file's final theorem, `Bounty.target`, takes the type of that
declaration with the answer `True` and is closed by
`target_iff_small_maximal_sets.mpr` applied to
`Construction.eventual_small_maximal_sets`, with no hypothesis left. The
manuscript "Small maximal integer Sidon sets by finite phase colorings" (dated 2
November 2026, 12 pages), supplied with the record, gives the argument and a
table matching its steps to the file's declarations. The source card is
[[../library/additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/_index|howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings]].

**Submission note.** Posted to erdosproblems.ai as a full proof claim by the
account Jensen Kohlmeyer on 5 November 2026, listing no tools. Its title is

> Full Proof of Erdos 156

and its body is the text of the whole manuscript, extracted from the PDF, which
the
[[../library/additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/_index|source card]]
records and whose title, authors and abstract open it:

> SMALL MAXIMAL INTEGER SIDON SETS BY FINITE PHASE COLORINGS
>
> WILL HOWE, GRANT HUFFMAN, JENSEN KOHLMEYER, AND LIAM KRUER
>
> Abstract. We prove that every sufficiently large integer interval {1, . . . ,
> N} contains an inclusionmaximal Sidon set of cardinality O(N^{1/3}). The
> construction combines a quadratic Sidon seed with a periodically labeled
> family of anchors. Finite-dimensional bounds for affine sign patterns produce
> a fixed alphabet of integer translates and a periodic word that covers every
> relevant local window. A pair of separated alphabets supplies Sidon, sum-free
> tags for every prime, so the prime-selection step uses only Bertrand's
> postulate. The resulting seed blocks every point outside two intervals of
> length O(p^2) and one residue class, where p ≍ N^{1/3}; a maximal completion
> adds only O(p) elements. A self-contained Lean file verifies the upper bound,
> including the uniform pattern counts and the placement argument, against the
> formal statement of Erdős problem 156.

The claim links the manuscript and the record's solution page. The same account
commented under it the same day:

> solved: https://conjectures.io/results/86a1df7c-3b48-45e9-b28c-1690a27a8570

**The formal statement.** The task is the formal-conjectures declaration
`Erdos156.erdos_156`
([`FormalConjectures/ErdosProblems/156.lean` at the formal-conjectures commit of 2026-09-01](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/156.lean))
with its open answer fixed to true:

```lean
True ↔ (fun N => ↑(Erdos156.minMaximalSidonSet N)) =O[Filter.atTop] fun N => ↑N ^ (1 / 3)
```

`minMaximalSidonSet N` is the infimum of the sizes of the finite sets $A$ with
`Set.IsMaximalSidonSetIn A N`, which
([`FormalConjecturesForMathlib/Combinatorics/Basic.lean`](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjecturesForMathlib/Combinatorics/Basic.lean)
at the same commit)
says that $A\subseteq\{1,\ldots,N\}$, that $A$ is Sidon, and that $A\cup\{x\}$
is not Sidon for any $x\in\{1,\ldots,N\}\setminus A$. Its `IsSidon` is the
definition above, diagonal sums included. The big-O is over the natural numbers
$N\to\infty$ with the real exponent $1/3$, so the target says that the least
size of a maximal Sidon set in $\{1,\ldots,N\}$ is $O(N^{1/3})$, which is the
question with the same quantity and polarity. The file proves
`target_iff_small_maximal_sets`, which identifies the target with the existence
of $C>0$ such that every large $N$ has a maximal Sidon set of size at most
$CN^{1/3}$; for this it shows that the infimum is attained, by extending the
empty set to a maximal Sidon set, so the set of sizes is never empty and the
infimum is not the default value $0$. That reading of the statement is this
page's, from the definitions at the formal-conjectures commit Conjectures.io's
task pins, which the replay reproduced.

**Argument.** As the manuscript gives it, for odd primes $p$ the quadratic seed
$C_p=\{t+2p\langle t^2\rangle_p:0\le t<p\}$ is a Sidon set in $[0,2p^2)$ whose
difference set represents prescribed differences exactly, up to two carries
(Lemmas 3.1 and 3.2). A finite covering alphabet of translates, chosen by a
union bound over the sign patterns of affine forms (Lemmas 2.1 to 2.3, through
the Sauer–Shelah bound), places every non-multiple of $p$ in a long interval in
$D_p=C_p-C_p$ plus some translate (Proposition 4.2). Two such alphabets with
separated pair sums give, for every $p$, labels whose residues modulo a fixed
$K$ are Sidon and sum-free (Proposition 5.1), so that anchors $A_h$ built on a
Sidon ruler with arbitrary labels keep $C_p\cup\{A_h\}$ Sidon (Lemma 6.1). A
single periodic word of labels then covers every local window of anchors
(Proposition 7.1), so the seed with its anchors blocks every point of
$[0,N)$ outside two intervals of length $O(p^2)$ and the multiples of $p$
(Lemma 8.1), and any maximal completion adds at most $12p$ points (Lemma 8.2).
Choosing $p\asymp N^{1/3}$ and a second prime $r$ by Bertrand's postulate gives
a maximal Sidon set of size at most $28L_*N^{1/3}$ for an absolute $L_*$
(Section 9). The constants are existential and not computed.

**Authorship and tools.** The manuscript names its authors as Will Howe, Grant
Huffman, Jensen Kohlmeyer and Liam Kruer. Its acknowledgments say that OpenAI
Codex provided substantial assistance with the mathematical development, the
Lean formalization, proof checking and the exposition, and that AI is
acknowledged as a tool and not listed as an author. The record credits the
handle JenW1N, which Kohlmeyer and Kruer's other Conjectures.io records carry
([[problems/divisors/E0859/claims/2026_09_18_kruer_kohlmeyer|Problem 859]]).

The result was first shown public on 3 November 2026, which dates this page.
GitHub's public event list for the repository `lkruer/conjectures`, read on
2026-11-29, records the branch `erdos-156-submission-2026-11-02`: created at
03:48:19 UTC on 3 November (10:48 p.m. Eastern on 2 November) and pushed to at
03:52:21 and 03:52:41 UTC, each event marked public. The first of those pushes
names the commit the branch already held,
[`bb0951eb`](https://github.com/lkruer/conjectures/commit/bb0951eb0c8155f10fddb74fa66162f4b5cb0668),
"Add Erdős 156 solution with reproducible Lean checks". That commit holds the
proof: its file `problems/erdos-156/lean/originals/Erdos156Submission.lean` is,
byte for byte, the solution file of the Conjectures.io record. The list is not
permanent, so the three event records are kept as fetched, in
`github_events_lkruer_conjectures.json` under
[[../library/additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/evidence/_index|the source card's evidence]].
The erdosproblems.ai post followed on 5 November. Conjectures.io verified the
record on 2 November, and nothing shows that it was public before its
certification on 6 November.

**Acceptance.** Formalized. This corpus's verification rebuilt the record's
solution file on the repository's pinned toolchain, `leanprover/lean4:v4.34.1`
with Mathlib at the revision `lean/lake-manifest.json` pins, after a proof-only
change at two steps of one lemma, where Mathlib's simp set at v4.34.1 already
closes what the file's next step expected to finish; the target's statement is
unchanged. The kernel replayed, from an empty environment, every declaration the
target `Bounty.target` depends on, Lean core, Mathlib and formal-conjectures
included, and accepted them all. The target's axioms are exactly `propext`,
`Classical.choice` and `Quot.sound`. Its type, and every definition its
statement reaches, are identical to the formal-conjectures statement of
Conjectures.io's task, which **The formal statement.** above reads as the
problem's question. The
[[../library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity/_index|graded fresh-context review of the statement]]
of 2026-11-29, by a reviewer and a distinct grader, both Claude Opus 5.5 agents
working from fresh contexts, found the target faithful: it says what
**The formal statement.** above reads, and that is the problem's question
answered yes (the record's claim F1: verdict refutation-failed, graded pass).
This page's title, description, Claim and formal statement are as the review
read them. Acceptance rests on the replay and that review. There is no refereed
publication. The file's text was also read: 3,727 lines and 174,653 bytes, with
no import statement, the final theorem quoted above and no `sorry`, `axiom` or
`native_decide`. The manuscript's appendix describes an earlier standalone
version of 3,725 lines compiled on Lean v4.35.0-rc2.

The certification by Conjectures.io is reported, not counted. Its Lean kernel
verified the proof on 2 November 2026 with the axioms `propext`, `Quot.sound`
and `Classical.choice` permitted, its review approved the record on 4 November
2026 under its policy v4, and the record was certified on 6 November 2026 and
shows the bounty as paid. The review decision says that the proof establishes
maximal Sidon subsets of size $O(N^{1/3})$ and that the formal statement matches
the intended problem. It reports independent reviews by three AI systems
(Claude Fable 5.1, Claude Opus 5.5 and GPT-6 Astra) that found no material
defect or prior complete solution, and says that the manuscript describes an
earlier standalone version, linked to the accepted file by an archived
compatibility patch. Its verification report records a clean static scan,
"Statement unchanged" and "Lean kernel accepted", and gives a second kernel as
not run. erdosproblems.ai lists the claim as unreviewed, accessed 2026-11-16.

**Replay record.**
[[../library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e0156_86a1df7c|The receipt of the kernel replay]].

**Depends on.** No page of this wiki is a premise: the file proves its inputs
in Lean, Bertrand's postulate from Mathlib included.
