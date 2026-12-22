---
name: problems/graph_coloring/E1032/claims/2026_10_24_ethanyang
title: Ethan Yang's Conjectures.io submission on four-critical graphs
desc: |
  Ethan Yang's Lean submission to Conjectures.io claims a negative
  answer. Conjectures.io reports verification and certification.
  The submission remains pending here.
authors:
- Ethan Yang
status: claimed
claim: disproved
scope: full
published: 2026-10-24
submitted: null
links:
- url: https://conjectures.io/results/e76a593e-d1f7-4946-b724-a86f2b8ec5f8
  kind: record
  date: 2026-10-24
- url: https://conjectures.io/results/e76a593e-d1f7-4946-b724-a86f2b8ec5f8/solution
  kind: formalization
  date: 2026-10-26
- url: https://conjectures.io/results/e76a593e-d1f7-4946-b724-a86f2b8ec5f8/solution/download
  kind: formalization
  date: 2026-10-26
- url: https://github.com/ethn-y/erdos-1032/blob/2349e96aaf0e7e1cb1c1780e79df27e521c659b1/paper/Erdos-1032-Sparse-Coloring-Certificates.pdf
  kind: preprint
  date: 2026-11-28
- url: https://github.com/ethn-y/erdos-1032/blob/2349e96aaf0e7e1cb1c1780e79df27e521c659b1/Erdos1032.lean
  kind: formalization
  date: 2026-11-28
- url: https://github.com/ethn-y/erdos-1032
  kind: code
created: 2026-11-25T07:21:00Z
updated: 2026-12-22T05:33:45Z
---

***

**Claim.** The answer to [[problems/graph_coloring/E1032/_index|Problem 1032]]
is no: for every $\varepsilon>0$ there is $N$ such that every $4$-chromatic
critical graph on $n\ge N$ vertices has a vertex of degree less than
$\varepsilon n$, so such graphs have minimum degree $o(n)$. The proof is a Lean
4 file of 2,050 lines (81,868 bytes) with no import statement, submitted under
the handle EthanYang to the bounty site Conjectures.io, which had published the
question as `FullOldProblems.ErdosCriticalMinimumDegree`, a statement of its
own catalog of historical open problems, with a counterexample target. The
file's final theorem, `Bounty.target`, is
`¬ FullOldProblems.ErdosCriticalMinimumDegree`, closed by
`Replay.not_erdosCriticalMinimumDegree_of_sparse` applied to
`Replay.Sparse.sparse_obstruction`. Read from the statements of its
declarations, the route is a sparse obstruction. For every $b$ there is $C(b)$
such that every graph on $n$ vertices with no proper $3$-coloring, minimum
degree $d\ge2$ and $2n<b\lfloor d/2\rfloor$ has a set of at most $C(b)\,n$ of
its edges that no $3$-coloring respects (`sparse_obstruction`, built by a
bounded branching search over partial colorings and two-literal clauses). In a
$4$-chromatic critical graph, deleting any edge leaves a $3$-colorable graph, so
such a set is the whole edge set (`critical_support_eq`), and the degree sum
gives $d\le2C(b)$ (`degree_bound_of_edge_bound`). If the minimum degree were at
least $\varepsilon n$, any $b>6/\varepsilon$ would meet the hypothesis once $n$
is large, and then $d\le2C(b)$ would contradict $d\ge\varepsilon n$.

**Formal statement.** The statement is Conjectures.io's own, not a
formal-conjectures declaration. It is defined in
[`Statements.lean`](https://github.com/conjectures-io/conjectures-tasks/blob/bf5ee3e7a01ebbce2da16e15cf68bc1df4d4d909/staged/historical-open-20261023/statements/Statements.lean)
of Conjectures.io's task repository, added on 23 October 2026, whose header
lines read

```lean
def FourChromaticCritical {n : ℕ} (G : SimpleGraph (Fin n)) : Prop :=
```

```lean
def ErdosCriticalMinimumDegree : Prop :=
```

The first says that `G` has chromatic number $4$ and that deleting any one
edge leaves chromatic number $3$; the second, that there is $\varepsilon>0$
such that for every $N$ some $n\ge N$ has such a graph on $n$ vertices with
every degree at least $\varepsilon n$. The full text is to be read at the
source.

The task's challenge asks for
`¬ (fcTypeOfName% "FullOldProblemsCatalog.ErdosCriticalMinimumDegree.conjecture")`,
whose type the record prints as `FullOldProblems.ErdosCriticalMinimumDegree`,
and the record's review decision restates the definition in words. Clause by
clause, chromatic number $4$ with chromatic number $3$ after deleting any one
edge is the Statement's $4$-chromatic critical graph; a graph on `Fin n` is a
graph on $n$ vertices; and the degree of $v$ is the size of its neighbor set.
"For arbitrarily large $n$ ... minimum degree $\gg n$" is read as one fixed
$\varepsilon>0$ and infinitely many $n$, each with a graph whose every degree
is at least $\varepsilon n$. So the statement is the question answered yes,
and the target, its negation, answers it no. Like the Statement, the definition
admits isolated vertices; a minimum degree of at least $\varepsilon n$ excludes
them, so this changes nothing. The source's comment calls the statement "the
positive answer to the original yes/no question". formal-conjectures added its
own `Erdos1032.erdos_1032` on 29 October 2026, after the record, with the same
reading of $\gg n$; its `IsKCritical` also asks that deleting any vertex lower
the chromatic number, so its existence statement implies Conjectures.io's, and
the refutation of Conjectures.io's statement refutes it too.

**Claimant and postings.** The record credits the handle EthanYang.
The [author's README](https://github.com/ethn-y/erdos-1032/blob/30d2f072d1ddc611818a0ac16781d85c8996094a/README.md)
names Ethan Yang and links the same
[verification record](https://conjectures.io/results/e76a593e-d1f7-4946-b724-a86f2b8ec5f8).
The submitted Lean file names no author and declares no AI system.
Its section comments name source modules `Replay/Core.lean` to
`Replay/Target.lean` and say that the shared source "is maintained
by the lead".

**Dating.** The Conjectures.io record dates the result to
24 October 2026. Yang's
[28 November commit](https://github.com/ethn-y/erdos-1032/tree/2349e96aaf0e7e1cb1c1780e79df27e521c659b1)
includes his manuscript *Sparse certificates for non-three-colorability
and the minimum degree of critical graphs* and a standalone Lean proof.
The [standalone file](https://github.com/ethn-y/erdos-1032/blob/30d2f072d1ddc611818a0ac16781d85c8996094a/Erdos1032.lean)
examined on 22 December 2026 has 81,846 bytes, imports `Statement`
and ends with `Erdos1032.target`. The submitted file has 81,868 bytes,
no imports and target `Bounty.target`.

**Depends on.** No page of this wiki. The file has no import statement and,
read as text, declares no axiom; its inputs are Lean core, Mathlib and
Conjectures.io's statement module, which its task supplies.

**Standing.** Claimed. Conjectures.io's verification, review and certification
are reported, not counted. Its Lean kernel verified the file on 24 October 2026
(05:22 UTC) on Lean `v4.35.0-rc2`, the toolchain its task bundle pins, with the
axioms `propext`, `Quot.sound` and `Classical.choice` permitted. Its report
records a clean static scan, "Statement unchanged" and "Lean kernel accepted",
and gives its second kernel as not run. Its review approved the record on 26
October 2026 under its policy v4, and the record was certified on 28
October 2026. The review decision says that the committed statement "matches the
problem as stated at erdosproblems.com/1032", that the production run passed the
Lean kernel and the Comparator statement check and a fresh exact-input replay on
25 October 2026 also passed, and that the argument was read at the lemma level,
not line by line. It records that three advisory agent assessments, by Codex,
Claude Fable 5.1 and Claude Opus, supported approval and that a human reviewer
authorized it. As prior work it cites Lech Mazur's partial bound
$\delta\le(3/10+o(1))n$ with a Lean proof, posted on 7 May 2026
([lechmazur/erdos_1032](https://github.com/lechmazur/erdos_1032)) and building
on Luo, Ma and Yang, and the Simonovits and Toft constructions with minimum
degree $\gg n^{1/3}$. This corpus has not rebuilt the file or replayed it in the
kernel and has not reviewed the argument; it has read the file as text, its
header and final declarations, and its own search of the file found no `sorry`,
`axiom` declaration, `native_decide`, `implemented_by`, `unsafe`, `set_option`
or `import`. The claim would be accepted, as `formalized`, on this repository's
rebuild of the file on its pinned toolchain, a kernel replay from an empty
environment of every declaration `Bounty.target` depends on with no axioms
beyond those three, and a check that the target is the Statement answered no.
There is no refereed publication. Bloom's catalog labeled the problem OPEN, and
its erdosproblems.com proof-claims tab was frozen on 6 October 2026, before the
submission.

The [[problems/graph_coloring/E1032/claims/2026_12_21_davis|separate proof in Davis's collection]]
settles the question. Its replay covers only the collection's
quantitative bound. This submission remains pending.
