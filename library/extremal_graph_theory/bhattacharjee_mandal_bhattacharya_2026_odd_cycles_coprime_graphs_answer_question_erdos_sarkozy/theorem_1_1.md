---
name: extremal_graph_theory/bhattacharjee_mandal_bhattacharya_2026_odd_cycles_coprime_graphs_answer_question_erdos_sarkozy/theorem_1_1
title: Theorem 1.1, all required odd lengths for large orders
desc: |
  The authors claim that for large $n$ a set exceeding the number of
  multiples of two or three up to $n$ has every odd cycle length from
  $3$ to $n/3+1$ in its coprime graph.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/bhattacharjee_mandal_bhattacharya_2026_odd_cycles_coprime_graphs_answer_question_erdos_sarkozy/_index|Bhattacharjee, Mandal and Bhattacharya]],
version 1.0.1, Theorem 1.1, p. 2, with notation from p. 1.

**Statement.** The authors claim there is an integer $n_0$ such that for
every integer $n\ge n_0$ and every $A\subseteq\{1,\ldots,n\}$ with

$$
|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor,
$$

the graph on $A$ joining distinct coprime integers has a simple cycle
of length $L$ for every odd integer $3\le L\le n/3+1$.

**Proof pointer.** Let $d$ count the integers at most $n$ congruent to
$2$ or $4$ modulo $6$ missing from $A$. For $70d\le n$, §6 uses even
vertices to connect odd ones. The other case uses the two constructions
of §7 and a finite cover of the parameters in §8. Section 5 treats
triangles separately. In `ErdosSar/Closure.lean`, `question1` combines
the restricted case, eventual density estimates and the remaining cases.

**Read status.** Claims checked against the print, `ErdosSar/Defs.lean`
(`Question1`) and the conclusion in `Closure.lean`. The outline and
final case split were read. No certificates or Lean proofs were replayed.

**Bears on.** The modified first question of
[[../wiki/problems/extremal_graph_theory/E0883/_index|Problem 883]].
The theorem gives no assertion for all small $n$.
