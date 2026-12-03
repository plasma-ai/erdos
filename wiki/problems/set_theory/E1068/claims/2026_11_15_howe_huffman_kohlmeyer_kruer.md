---
name: problems/set_theory/E1068/claims/2026_11_15_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's Lean counterexample, a graph of chromatic number aleph_1 with no infinitely connected subgraph
desc: |
  Howe, Huffman, Kohlmeyer and Kruer's kernel-checked Lean proof, certified by
  the bounty site Conjectures.io, constructs a graph of chromatic number
  $\aleph_1$ in which no set of vertices, countable or not, spans an infinitely
  connected subgraph, so the answer is no. It is accepted on this corpus's
  kernel replay of the file and a graded review of its statement.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: disproved
scope: full
evidence:
- formalized
published: 2026-11-15
submitted: null
links:
- url: https://conjectures.io/results/d5e35e41-6e20-43fa-8e9a-acead5e2bd48
  kind: record
  date: 2026-11-12
- url: https://github.com/lkruer/conjectures/tree/17a14bc84bc642edae2a562c7e4c2902800db838/problems/erdos-1068
  kind: formalization
  date: 2026-11-13
- url: https://github.com/TheJustinSunPrize/awards/pull/5588
  kind: discussion
  date: 2026-11-15
- url: https://github.com/Ghuffy1/erdos1068-jsp-submission/blob/77b2ad088652305b96ae794a0fa29dbecad05fdf/paper/erdos-1068-counterexample.pdf
  kind: preprint
  date: 2026-11-15
- url: https://github.com/Ghuffy1/erdos1068-jsp-submission/tree/77b2ad088652305b96ae794a0fa29dbecad05fdf
  kind: formalization
  date: 2026-11-15
- url: https://conjectures.io/results/d5e35e41-6e20-43fa-8e9a-acead5e2bd48/solution
  kind: formalization
  date: 2026-11-19
- url: https://conjectures.io/results/d5e35e41-6e20-43fa-8e9a-acead5e2bd48/solution/download
  kind: formalization
  date: 2026-11-19
created: 2026-11-17T16:28:02Z
updated: 2026-11-29T05:11:12Z
---

***

**Claim.** The answer to [[problems/set_theory/E1068/_index|Problem 1068]] is
no. There is a graph $G$ with chromatic number $\aleph_1$ such that for every
set $W$ of at least two vertices, the subgraph of $G$ induced on $W$ is not
infinitely connected: some two vertices of $W$ are not joined by infinitely many
paths inside $W$ that are pairwise disjoint apart from their ends. Adding edges
preserves infinite connectivity, so no subgraph of $G$ on at least two vertices,
countable or not, is infinitely connected; in particular $G$ has no countably
infinite one, which is the question as the problem page reads it. The graph the
Lean file constructs has continuum many vertices, a feature of the construction
that the formal statement does not state. The proof is a Lean 4 file of 716
lines with no import statement, submitted under the handle JenW1N to the bounty
site Conjectures.io, which had published the problem as the formal-conjectures
declaration `Erdos1068.erdos_1068` with a counterexample target. The file's
final theorem, `Bounty.target`, is the negation of that declaration, closed by
`Erdos1068Counterexample.chromaticCardinal_eq` and
`Erdos1068Counterexample.no_infinitelyConnected_induce`.

**The formal statement.** The task is the formal-conjectures declaration
`Erdos1068.erdos_1068`
([`FormalConjectures/ErdosProblems/1068.lean` at the formal-conjectures commit of 2026-09-01](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/1068.lean))
with its answer marker read as true, and the target is its negation:

```lean
¬ (True ↔ ∀ (V : Type) (G : SimpleGraph V),
    G.chromaticCardinal = Cardinal.aleph 1 →
      ∃ s, s.Countable ∧ (SimpleGraph.induce s G).InfinitelyConnected)
```

so the target says that some graph of chromatic cardinal $\aleph_1$ has no
countable set of vertices inducing an infinitely connected subgraph. The
definitions are those of `FormalConjecturesForMathlib`
(`Combinatorics/SimpleGraph/Coloring/Vertex.lean` and
`Combinatorics/SimpleGraph/Connectivity.lean`). `chromaticCardinal G` is the
infimum of the cardinalities of the types $C$ in the universe of $V$ that admit
a proper coloring of $G$ by $C$; the identity coloring makes that set
nonempty, and cardinals are well ordered, so it is the chromatic number.
`InfinitelyConnected G` requires at least two vertices and, for every two
distinct vertices $u,v$, an infinite set of $u$–$v$ paths that are pairwise
`InternallyDisjoint`, meaning that their lists of interior vertices are
disjoint. That is the erdosproblems.com definition with the trivial one-vertex
case excluded; since two vertices joined by infinitely many such paths have
infinitely many vertices around them, a countable set satisfying the definition
is countably infinite, as the problem page's **Formulation.** reads the
question. Two features of the formalization do not weaken the refutation. It
asks for an induced subgraph, and an induced subgraph is the subgraph with the
most edges on its vertex set, so a graph with no infinitely connected induced
subgraph has no infinitely connected subgraph at all. It quantifies over graphs
on types of the lowest universe, and the counterexample lives there. Both
definitions are reached unchanged at the formal-conjectures commit
Conjectures.io's task pins, which the replay reproduced.

**Construction.** As the file gives it, read here as mathematics. Let $L$ be the
set of finite sequences of subsets of $\mathbb N$. A node is a sequence $t$ of
elements of $L$ of countable ordinal length $\operatorname{ht}(t)<\omega_1$, and
nodes are ordered by end-extension, a tree of height $\omega_1$. A vertex is a
pair $(t,b)$ of a node $t$ and a history $b\colon\mathbb N\to\mathcal
P(\mathbb N)$; there are continuum many vertices. For a node $t$, a label
$s\in L$ and a set $a\subseteq\mathbb N$, a vertex $\tau(t,s,a)$ is chosen
whose node properly extends $t$ with $s$ as its entry at position
$\operatorname{ht}(t)$, in such a way that every vertex of that kind is
$\tau(t,s,a)$ for some $a$ (an injection of the vertices into
$\mathcal P(\mathbb N)$, inverted). The vertex $(t,b)$ is joined to
$\tau(t,b{\restriction}n,b(n))$ for every $n$, where $b{\restriction}n$ is the
sequence $(b(0),\ldots,b(n-1))$; these are all the edges. Every edge joins two
vertices whose nodes are comparable and of different heights, so coloring by
height is proper and the chromatic number is at most $\aleph_1$.

**Argument.** For the lower bound, let $c$ be a coloring by $\mathbb N$. A
countable chain of nodes, at step $k$ moving to an extension above which color
$k$ no longer occurs when there is one, has an upper bound because countably
many countable ordinals are bounded below $\omega_1$. Above its bound $t$ the
palette is stable: every color that occurs above $t$ occurs above every
extension of $t$, and so as $c(\tau(t,s,a))$ for some $a$, whatever $s$ is.
Define a history $b$ by recursion, choosing $b(n)$ so that
$\tau(t,b{\restriction}n,b(n))$ has color $n$ whenever color $n$ occurs above
$t$. The vertex $(t,b)$ has some color $k$, which occurs above $t$, and its
neighbor $\tau(t,b{\restriction}k,b(k))$ has color $k$ too. So no coloring by
$\mathbb N$ is proper, and the chromatic number is $\aleph_1$.

For the connectivity, suppose the subgraph induced on $W$ is infinitely
connected, and let $r=(t,b)$ be a vertex of $W$ of least height. Every vertex
of $W$ has height at least $\operatorname{ht}(t)$, and a neighbor of height at
least $\operatorname{ht}(t)$ of a vertex whose node extends $t$ again has a node
extending $t$, so by connectivity all of $W$ lies above $t$. No other vertex
$(t,b')$ of $W$ sits at the node $t$: if $b'(n)\ne b(n)$, the finite set of the
first $n+1$ neighbors $\tau(t,b{\restriction}i,b(i))$, $i\le n$, of $r$
separates $r$ from $(t,b')$. Indeed a path from $r$ that avoids them stays among
the vertices at $t$ whose history agrees with $b$ below $n+1$ and the vertices
whose node continues $t$ by a label of length at least $n+1$ that agrees with
$b$ below $n+1$. An infinitely connected graph has infinite
degrees, so $r$ has two neighbors $u\ne v$ in $W$, both above $t$. They lie
over different labels $b{\restriction}n$ and $b{\restriction}m$ at position
$\operatorname{ht}(t)$, since $r$ has one neighbor per length. A path from $u$
to $v$ that avoids $r$ cannot change the label at position
$\operatorname{ht}(t)$ without passing through the node $t$, where $r$ is the
only vertex of $W$. So $\{r\}$ separates $u$ from $v$, against infinite
connectivity. The file proves the finite-separator form of this argument from
the definition directly, including that an infinitely connected graph is
infinite, connected and of infinite minimum degree.
[[research/erdos_1068/lean_counterexample_reconstruction|The written account]]
gives the whole argument in detail.

**Authorship and tools.** The record credits the handle JenW1N, and its
attribution field reads conjectures.io; the file names no author and declares
no AI system. The handle is the one that Jensen Kohlmeyer and Liam Kruer's
other Conjectures.io records carry (see
[[problems/divisors/E0018/claims/2026_09_16_jenw1n|their Problem 18 record]]).
The result's repository, `Ghuffy1/erdos1068-jsp-submission`, credits four
authors equally, and its manuscript, *A counterexample to Erdős problem 1068*
(dated 11 November 2026), prints them as Will Howe, Grant Huffman, Jensen
Kohlmeyer and Liam Kruer, the order this page lists. The manuscript
acknowledges assistance from OpenAI's AI systems in the development, checking
and exposition of the proof, and the repository's `AUTHORS.md` says that the
Lean formalization was developed with them too. Conjectures.io's review
decision says the required chat logs were accepted. The account on this page
follows the Lean file; the manuscript's argument was not compared with it.

The repository was created on 15 November 2026 (03:42 UTC) by the GitHub
account Ghuffy1. Pull request 5588 to the Justin Sun Prize awards repository,
opened by that account at 03:50 UTC the same day, submits the result and
links the manuscript in the repository. `AUTHORS.md` says that the proof
development was published before that at `lkruer/conjectures`, commit
`17a14bc8`, which is dated 13 November 2026. No record shows the day that
commit was pushed: GitHub's public event list for that repository, read on
2026-11-29, holds no event for its branch. This page is therefore dated 15
November 2026, the earliest day the result is shown public. Conjectures.io
verified the record on 12 November, and nothing shows that it was public
before its certification on 19 November.

Conjectures.io also lists, under the problem, an earlier contribution of 8
September 2026 from a different account, a Lean file titled "A finite-cut
criterion for SimpleGraph.InfinitelyConnected, with the missing
chromaticCardinal API, for Erdős 1068" (`contributions/erdos-1068` in the
conjectures-contribution repository). It proves that infinite connectivity is
equivalent to there being, for every two vertices and every finite set, a path
of length at least two between them avoiding the set, together with facts about
`chromaticCardinal`; the accepted file does not import it and proves what it
needs itself.

**Acceptance.** Formalized. This corpus's verification rebuilt the record's
solution file, unchanged, on the repository's pinned toolchain,
`leanprover/lean4:v4.34.1` with Mathlib at the revision
`lean/lake-manifest.json` pins. The kernel replayed, from an empty environment,
every declaration the target `Bounty.target` depends on, Lean core, Mathlib and
formal-conjectures included, and accepted them all. The target's axioms are
exactly `propext`, `Classical.choice` and `Quot.sound`. Its type, and every
definition its statement reaches, are identical to the formal-conjectures
statement of Conjectures.io's task, at the formal-conjectures commit the task
pins, which Conjectures.io builds from a public formal-conjectures commit and an
audit patch and the replay reproduced exactly; **The formal statement.** above
reads that statement as the problem's question. The
[[../library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity/_index|graded fresh-context review of the statement]]
of 2026-11-29, by a reviewer and a distinct grader, both Claude Opus 5.5 agents
working from fresh contexts, found the target to be the negation of the
Statement as the problem page's Formulation reads it, the answer no (the
record's claim F4, graded pass). On the page as reviewed the grade's verdict was
refuted-as-stated at one sentence of **Claim.** above,
"The graph has continuum many vertices.", which the formal statement neither
says nor implies. With that sentence replaced by the grade's own words, as it
now is, the verdict is refutation-failed. That sentence is the one place where
this page's title, description, Claim and formal statement differ from the text
the review read. Acceptance rests on the replay and that review. There is no
refereed publication.

The certification by Conjectures.io is reported, not counted. Its Lean kernel
verified the proof on 12 November 2026 with the axioms `propext`, `Quot.sound`
and `Classical.choice` permitted, and its review approved the record on 16
November 2026, and Conjectures.io certified the record and paid the bounty on 19
November 2026. The review decision says that the proof refutes the
formal-conjectures statement by constructing a graph of chromatic cardinal
$\aleph_1$ in which no induced subgraph, countable or not, is infinitely
connected, that the formal statement is faithful to the problem, and that the
review found no earlier published resolution of the countable case, citing
Soukup's Problem 6.4 and Bowler and Pitz as recording it open. Its verification
report records a clean static scan, "Statement unchanged" and "Lean kernel
accepted", and gives a second kernel as not run. erdosproblems.ai lists no claim
for the problem, accessed 2026-11-17.

**Replay record.**
[[../library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e1068_d5e35e41|The receipt of the kernel replay]].

**Depends on.** No page of this wiki: the file proves its inputs in Lean.
