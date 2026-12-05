---
name: set_systems/shaw_2026_minimal_hypergraph_non_jumps
desc: |
  Recasts the Frankl-Rödl method for hypergraph non-jumps in the language of
  finite patterns, proves that 2r!/r^r is a non-jump for r >= 4 and that
  0.4552... is one for r = 3, and shows these are the smallest non-jumps the
  method can give.
license: reserved
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# set_systems/shaw_2026_minimal_hypergraph_non_jumps

[[set_systems/_index|..]]

[[set_systems/shaw_2026_minimal_hypergraph_non_jumps/theorem_1_2|theorem_1_2]]: Shaw's theorem that twice Erdős's endpoint density, 2r!/r^r, is not a jump
for r-uniform hypergraphs for any r at least 4.

[[set_systems/shaw_2026_minimal_hypergraph_non_jumps/theorem_4_3|theorem_4_3]]: Shaw's lower bound for every non-jump proved by the finite-pattern
Frankl-Rödl method: at least 6(5 sqrt 5 - 2)/121 for 3-graphs and at
least 2r!/r^r for r at least 4.

***

Benedict Randall Shaw, *Minimal hypergraph non-jumps*, European J. Combin.
137 (2026), 104400, DOI 10.1016/j.ejc.2026.104400 (Crossref record read
2026-12-05). The copy read for this card is arXiv:2506.09620v1 (11 June 2025,
16 pages); the journal version was not read, and its theorem numbers may
differ from the arXiv ones used here. The arXiv record
(https://arxiv.org/abs/2506.09620, read 2026-12-05) names arXiv's
non-exclusive distribution license, every other right reserved. No file of this
source is held.

A density $\alpha\in[0,1)$ is a jump for $r$-graphs when some $\delta>0$ makes
every sufficiently large $r$-graph of density at least $\alpha+\varepsilon$
contain subgraphs of every fixed order with density at least $\alpha+\delta$.
The introduction (pp. 1--2) recalls that Erdős proved every
$\alpha\in[0,r!/r^r)$ a jump, that Frankl and Rödl disproved his conjecture
that every $\alpha\in[0,1)$ is one, and that Erdős's further conjecture that
$r!/r^r$ itself is a jump "remains open"; it records Peng's lifting theorem
(Theorem 1.1: a non-jump $\alpha\,r!/r^r$ for $r$-graphs gives the non-jump
$\alpha\,s!/s^s$ for $s$-graphs, $s\ge r$). Section 3 states the Frankl--Rödl
method for an $r$-pattern $P$ and a vertex $v$ with
$\lambda(\mathrm{FR}_v(P))=\lambda(P)$. Section 4 applies it, giving the
smallest non-jumps then known, and proves that the method can give none
smaller. The closing paragraph (p. 14) says that whether $2/9$ is a jump for
$3$-graphs "will require new techniques".

**Read status.** Claims checked for Theorems 1.2, 1.3 and 4.3 and for the
introduction's account of earlier results, each read in the arXiv v1 text;
the proofs of Theorem 4.2 (the proof of Theorem 1.2) and Theorem 4.3 were read
for structure only.

**Results.**

- [[set_systems/shaw_2026_minimal_hypergraph_non_jumps/theorem_1_2|Theorem 1.2]]
  (p. 2; proved as Theorem 4.2, p. 12): for every $r\ge4$, $2\cdot r!/r^r$ is
  a non-jump for $r$-graphs.
- [[set_systems/shaw_2026_minimal_hypergraph_non_jumps/theorem_4_3|Theorem 4.3]]
  (p. 13): a non-jump proved by the finite-pattern Frankl--Rödl method is at
  least $\frac6{121}(5\sqrt5-2)$ for $r=3$ and at least $2\cdot r!/r^r$ for
  $r\ge4$.

**Bears on.** [[../wiki/problems/set_systems/E1075/_index|#1075]]: Problem 1075
asks whether $r!/r^r$ is a jump; the theorems place the smallest non-jump the
pattern method reaches at twice that value for $r\ge4$, and the paper records
the question at $r!/r^r$ as open.
