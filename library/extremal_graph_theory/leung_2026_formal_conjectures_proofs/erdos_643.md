---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_643
title: The asymptotic forcing threshold for repeated disjoint unions
desc: |
  Leung's Lean formalization proves the asymptotic for the forcing
  threshold for every fixed positive uniformity, including the
  coefficient one for all uniformities at least three.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T00:51:15Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Formal Conjectures Proofs]],
[erdos-643-parts-i](https://github.com/miraleung/formal-conjectures-proofs/tree/e9d5fe02a609187db84fd7e2d27c0199b09d4fd0/erdos-643-parts-i),
`Solution.lean`, `Erdos643.erdos_643.parts.i`. This is the revision
registered in
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-03-000039&version=1)
on 3 December 2026. The source header and metadata give Apache 2.0,
read 2026-12-20. The metadata credit Gemini with assistance.

**Statement.** For an $n$-vertex $t$-uniform hypergraph let $f(n;t)$
be one more than the largest number of edges possible without four
distinct edges $A,B,C,D$ with $A\cap B=C\cap D=\emptyset$ and
$A\cup B=C\cup D$. For each fixed positive integer $t$ the theorem states

$$
f(n;t)\sim
\begin{cases}
n & t=1,\\
n^{3/2}/2 & t=2,\\
\binom n{t-1} & t\ge3
\end{cases}
\qquad(n\to\infty).
$$

**Proof pointer.** `Erdos643PartsI.lean`, `erdos_643_parts_i_proof`,
splits the four ranges. The
[provenance statement of 3 December](https://github.com/miraleung/formal-conjectures-proofs/blob/ef2479f8deb153a4cc46ddec9359ba0277806cdc/erdos-643-parts-i/formalization.yaml)
credits Füredi for the small uniformities, Zhang for the triple bound
and Huang, Ma and Yang for the larger uniformities. The triple argument
uses discharging, and the last range uses local star estimates and a
deletion lemma. Leung makes no priority claim.

**Read status.** Proof verified for `Erdos643.erdos_643.parts.i` by
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt_2|kernel replay]]
and a
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_643/report|statement review]]
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_643/grade|graded independently]]
on 2026-12-22. The final case split, the definitions and the upper
bound statement in `Rank3Sec4.lean` were also read. The reviewed theorem
gives no uniform error bound as $t$ varies.

## Bears on

- For [[../wiki/problems/set_systems/E0643/_index|Problem 643]]
  the cases $t=3$ and $t\ge4$ together answer the definite question.
  The asymptotic gives neither the all-$n$ upper bound for triples nor
  the exact maximum and extremal families for $t\ge4$.
