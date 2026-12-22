---
name: problems/ramsey_theory/E0638/claims/2026_04_26_saturnino
title: Saturnino's hereditary counterexample
desc: |
  Brian Saturnino constructs a class closed under ordinary subgraphs that
  disproves the modified Statement. A second class gives a counterexample
  for induced subgraphs.
authors:
- Brian Saturnino
status: accepted
claim: disproved
scope: full
evidence:
- reviewed
published: 2026-04-26
submitted: 2026-04-26
links:
- url: https://www.erdosproblems.com/forum/thread/638#post-5909
  kind: discussion
  date: 2026-04-26
- url: https://www.erdosproblems.com/forum/thread/638#post-5918
  kind: discussion
  date: 2026-04-26
- url: https://github.com/woeowiegj/Erdos638/tree/06cfc3735d4415643196bb67440fbec71342b783
  kind: formalization
  date: 2026-04-27
- url: https://www.erdosproblems.com/638
  kind: discussion
created: 2026-10-07T05:11:11Z
updated: 2026-12-22T03:39:02Z
---

***

**Claim.** There is a class $S_{\mathrm{ord}}$ of finite graphs, closed
under isomorphism and under taking finite subgraphs, such that for every
positive integer $n$ some member forces a monochromatic triangle under every
coloring of its edges with $n$ colors, while for no infinite cardinal
$\kappa$ is there a graph $G$, all of whose finite subgraphs lie in
$S_{\mathrm{ord}}$, that forces a monochromatic triangle under every
coloring with $\kappa$ colors; and there is a class $S_{\mathrm{ind}}$ with
the same two properties for induced subgraphs. This is
[[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/main_theorem_1|Main Theorem 1]]
of the [revised note](https://www.erdosproblems.com/forum/thread/638#post-5918),
p. 2.

**Submission note.** Posted to the erdosproblems.com forum by Brian Saturnino
(account InfiniteInsights) on 26 April 2026:

> Hello, I would like to submit a potential solution to the problem.
> https://pdfhost.io/v/kQ6nBNKNY8_Erdos_Problem_638 I have tried to get it
> submitted through Aristotle AI. Everything appears to be fine. Thank you.

**Scope.** The ordinary class disproves the modified Statement of
[[problems/ramsey_theory/E0638/_index|Problem 638]] for families closed
under taking subgraphs. A single class works against every infinite
cardinal. The induced class answers a separate variant, which changes
both the closure of the family and the finite subgraphs tested in $G$.

**Depends on.** Saturnino proves
[[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/main_theorem_1|Main Theorem 1]]
using the triangle case of the Nešetřil--Rödl sparse Ramsey theorem
([[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/theorem_2|Theorem 2]])
to obtain finite Ramsey graphs whose triangle hypergraphs have
arbitrarily large girth.
[[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/lemma_4|Lemma 4]]
translates edge colorings into hypergraph colorings.
[[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/proposition_9|Proposition 9]]
lets each new graph avoid the minimal two-color obstructions in all
earlier graphs. A graph $G$ meeting the finite subgraph condition is
therefore finite if it contains such an obstruction. Otherwise the
compactness argument in Lemma 12 gives an edge coloring with two colors
and no monochromatic triangle.

**Acceptance.** Plasma AI accepted the written proof on 22 December 2026
UTC. An independent mathematical reviewer (GPT-6) reported
**refutation-failed** in the
[[problems/ramsey_theory/E0638/claims/evidence/verify/whole_claim/report|whole-claim review]].
A distinct mathematical grader (GPT-6) upheld the verdict and
[[problems/ramsey_theory/E0638/claims/evidence/verify/whole_claim/grade|graded the report]]
**PASS**. Both worked in fresh contexts that day. They read the
[[problems/ramsey_theory/E0638/claims/evidence/verify/whole_claim/_index|same edition and extracts]]
and checked both parts of Main Theorem 1, including Propositions 14
and 18 and the application to the modified Statement. The statements
and uses of
[Girão and Hancock, Theorem 1.7](https://doi.org/10.1016/j.ejc.2024.103984)
and [Tychonov's theorem](https://stacks.math.columbia.edu/tag/08ZU)
were checked without rechecking their proofs. The review assumes
classical set theory with choice and covers no formalization.

**Postings.** The
[first posting](https://www.erdosproblems.com/forum/thread/638#post-5909)
on 26 April 2026 dates the claim and supplies the address in the
Submission note.
[Nat Sothanaphan](https://www.erdosproblems.com/forum/thread/638#post-5913)
reported a minor mathematical issue and questioned the intended reading.
In the
[revision posted at 20:08](https://www.erdosproblems.com/forum/thread/638#post-5918)
that day, Saturnino made the hereditary hypothesis explicit, separated
the induced variant and specified Berge cycles of length at least two.
He reports using Aristotle AI to check the note.

**Formalization.** In
[post 5940](https://www.erdosproblems.com/forum/thread/638#post-5940)
on 27 April 2026, Saturnino credits Aristotle AI with an initial Lean
draft. He reports that the project covers the compactness and diagonal
argument but leaves finite avoidance and existence of the block sequence
as explicit `sorry`s. Plasma AI has not built this project.

**Search scope.** The search of 18 September 2026 covered erdosproblems.com,
Erdős's item 9, the revised note, arXiv, the formal-conjectures listing
and the community database. It found no refereed publication of the note
or other written solution to the hereditary question. Semantic Scholar
rate-limited the query. The search did not cover MathSciNet, zbMATH,
Google Scholar or X.
