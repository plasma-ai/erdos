# Problem 597

Frozen on 22 December 2026 at 04:36:31 UTC. The argument consumes no
native L-claims.

## wiki/problems/set_theory/E0597/_index.md

**Statement.** Let $G$ be a graph on at most $\aleph_1$ vertices which contains
no $K_4$ and no $K_{\aleph_0,\aleph_0}$ (the complete bipartite graph with
$\aleph_0$ vertices in each class). Is it true that

$$
\omega_1^2 \to (\omega_1\omega, G)^2?
$$

What about finite $G$?

## wiki/problems/set_theory/E0597/claims/2026_11_12_howe_huffman_kohlmeyer_kruer.md

**Claim.** Howe, Huffman, Kohlmeyer and Kruer claim a negative answer in
ZFC to the first question of [[problems/set_theory/E0597/_index|Problem 597]].
Some connected bipartite graph on $\aleph_1$ vertices with diameter at most
three and no $K_{\aleph_0,\aleph_0}$ fails the relation. Assuming ZFC is
consistent, they claim independence from ZFC both for the universal finite
question and for one fixed finite $K_4$-free target.

## Written proof

Howe, Huffman, Kohlmeyer and Kruer,
[Erdős problem 597 and finite-target independence](https://github.com/Ghuffy1/erdos-597/blob/279825a39739918a2553880a32ec9ab1dee1f780/paper/erdos597.tex),
12 November 2026, `paper.tex`. Sections 1–7 cover the uncountable graph,
the two finite implications and both independence assertions. Graph
copies need preserve edges only. The ordering property specialization
has its own proof in §6.

## External premises

Section 7 cites Baumgartner, *Remarks on partition ordinals*, Theorem
3.5(a). In `chen-garti-weinert.pdf`,
[Chen, Garti and Weinert v1](https://arxiv.org/abs/1801.00238v1),
p. 5, the paragraph citing [989Ba] states the implication from Martin's
axiom at $\aleph_1$ for every natural $n$. Page 25 identifies the
chapter. The original chapter was unavailable.

Itay Neeman, [Forcing, Math 223S, Spring 2011](https://www.math.ucla.edu/~ineeman/223s.1.11s/223s-spring11-lecture-notes-6-5.pdf).
In `neeman.pdf` the passage after Lemma 2.29 on printed p. 16 states
the relative consistency of GCH. Page 26 defines Martin's axiom at a
cardinal. Corollary 4.24 on p. 29 gives the consistency of MA with
continuum $\aleph_2$ relative to ZFC. These statements supply the two
model assumptions in the concluding argument.
