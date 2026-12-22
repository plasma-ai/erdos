---
name: set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory
desc: |
  Li gives a classification of obligatory finite triple systems and
  proves that every other finite triple system can be avoided at each
  uncountable chromatic number.
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-12-22T15:45:14Z
---

# set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory

[[set_theory/_index|..]]

[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_3|corollary_1_3]]: Li proves that the uncountable chromatic numbers of systems avoiding
a finite triple system F form the empty class for F in B and the class
of all uncountable cardinals otherwise.

[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_4|corollary_1_4]]: Li proves the size bound and the transfer between uncountable
chromatic numbers in Problem 1177 and gives two nonempty avoidance
classes with empty intersection.

[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1|theorem_1_1]]: Li's claimed classification of the finite triple systems that occur in
every triple system of uncountable chromatic number: exactly the members
of the class B, equivalently, isolated vertices removed, the linear
systems whose Levi graph has a bridge at every hyperedge-node and whose
Berge cycles are all even.

[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2|theorem_1_2]]: Li constructs a linear triple system of each uncountable chromatic
number, with at most $2^{2^\mu}$ vertices for chromatic number $\mu^+$.

***

Eric Li, A Resolution of Erdős Problems 593 and 1177: Obligatory Triple Systems
and Exact Spectra. arXiv preprint (2026). arXiv:2606.24882. The arXiv record
names arXiv's non-exclusive distribution license (arXiv:2606.24882), every other
right reserved.

Theorem 1.1 (p. 1) characterizes the obligatory finite triple systems, those
forced in every uncountably chromatic triple system, in two further ways. A
finite triple system F is obligatory iff it belongs to the class B, the smallest
class containing every finite edgeless system and the private-vertex expansion
J+ of every finite bipartite graph J (one new vertex added to each edge) and
closed under one-point amalgamations and finite disjoint unions. It is
obligatory iff, once its isolated vertices are deleted, it is linear, each
hyperedge-node of its Levi graph meets a bridge, and all its Berge cycles have
even length. Theorem 1.2 (p. 2) gives an exact calibration: every uncountable
cardinal kappa is the chromatic number of some linear triple system, which can
be taken with at most 2^(2^mu) vertices when kappa = mu+. Corollary 1.3 then
yields the class-valued exact spectrum dichotomy (Spec(F) empty if F in B, all
uncountable cardinals otherwise), and Corollary 1.4 reads off the answers yes,
no, yes for the three clauses of Problem 1177, with G two triples sharing a pair
and H the loose 7-cycle witnessing clause (2). The tools are a bridge-trace
theorem for one-apex sequence lifts of complete rank, cycle collapse and the
correspondence between Berge cycles and cycles of graph derivatives, and a
transfinite reservoir recursion, with imported inputs from
Erdős-Hajnal-Rothschild, Reiher's bipartite-expansion theorem, the
Erdős-Galvin-Hajnal property P and Hajnal-Komjáth (for the loose 7-cycle). For
Problem 593 the paper claims the requested classification of forced
configurations. For Problem 1177 the argument gives all three answers
in their exact-chromatic-number form.

Source: <https://arxiv.org/abs/2606.24882v1>.

**Read status.** Proof partially verified. The statements on pp. 1–2
and their restatements on pp. 13 and 19–21 were checked against arXiv
v1. The
[[../wiki/problems/set_theory/E1177/claims/evidence/verify/whole_claim/_index|graded review for Problem 1177]]
covers the lift and bridge arguments, Proposition 5.4, Corollary 5.8
and §§6–7, using
[[set_theory/petkov_2026_classification_obligatory_triple_systems/is_obligatory_iff_isolated_reduction_intrinsic|Petkov's classification]]
for Theorem 5.7 (i) if and only if (iii). Li's own proof of that
equivalence was outside the review. The graph and cycle theorems used
for Problem 1177 were checked at statement and application level.

**Bears on.** [[../wiki/problems/set_theory/E0593/_index|#593]]: Theorem 1.1
claims the characterization the problem asks for, of the finite 3-uniform
hypergraphs that appear in every 3-uniform hypergraph of uncountable chromatic
number; the claim page
[[../wiki/problems/set_theory/E0593/claims/2026_06_23_li|Li's classification]]
records it as a claim on the problem.
[[../wiki/problems/set_theory/E1177/_index|#1177]]: Corollary 1.4 gives
the answers yes, no and yes. Two triples sharing a pair and the loose
7-cycle refute the second assertion. The claim page
[[../wiki/problems/set_theory/E1177/claims/2026_06_23_li|Li's exact spectra]]
records the proof and its scope.

**Results.**

- [[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1|Theorem 1.1]] (p. 1): a finite triple system is obligatory
  (occurs in every triple system of uncountable chromatic number) iff it lies
  in the class B, iff after deleting isolated vertices it is linear, every
  hyperedge-node of its Levi graph is incident with a bridge, and every Berge
  cycle has even length.
- [[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2|Theorem 1.2]] (p. 2): for every uncountable kappa there is
  a linear triple system L_kappa with chi(L_kappa) = kappa; for kappa = mu^+
  it may be chosen with |V(L_kappa)| <= 2^(2^mu).
- [[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_3|Corollary 1.3]] (p. 2): Spec(F) is empty when F is in B
  and is the class of all cardinals above aleph_0 when F is not in B.
- [[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_4|Corollary 1.4]] (p. 2): the three assertions in the
  current formulation of Problem 1177 have truth values yes, no, yes; clause
  (2) is witnessed by two triples sharing a pair and the loose 7-cycle.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
