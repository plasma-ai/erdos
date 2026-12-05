---
name: set_systems/baber_talbot_2011_hypergraphs_do_jump
desc: |
  Uses flag algebras and the Frankl-Rödl criterion to prove the first jumps
  for 3-graphs above 2/9: every density in [0.2299, 0.2316) and in
  [0.2871, 8/27) is a jump.
license: reserved
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# set_systems/baber_talbot_2011_hypergraphs_do_jump

[[set_systems/_index|..]]

[[set_systems/baber_talbot_2011_hypergraphs_do_jump/theorem_1_1|theorem_1_1]]: Baber and Talbot's theorem, proved with flag algebras, that every density in
the interval [0.2299, 0.2316) is a jump for 3-uniform hypergraphs.

***

Rahil Baber and John Talbot, *Hypergraphs do jump*, Combin. Probab. Comput.
20 (2011), no. 2, 161--171, DOI 10.1017/S0963548310000222. The copy read for
this card is arXiv:1004.3733v2 (22 May 2010, 11 pages); the journal version
was not read. The arXiv record (https://arxiv.org/abs/1004.3733, read
2026-12-05) names arXiv's non-exclusive distribution license, every other
right reserved. No file of this source is held.

The paper calls $\alpha\in[0,1)$ a jump for $r$ when some $c>0$ makes every
$r$-graph on $n\ge n_0(\alpha,\epsilon,t)$ vertices with at least
$(\alpha+\epsilon)\binom nr$ edges contain a $t$-vertex subgraph with at least
$(\alpha+c)\binom tr$ edges (p. 1). It states the Frankl--Rödl criterion
(Theorem 1.2, p. 2): $\alpha$ is a jump for $r$ if and only if some finite
family $\mathcal F$ of $r$-graphs, each with Lagrangian above $\alpha$, has
Turán density at most $\alpha$; with $\mathcal F$ a single edge this gives
Erdős's theorem that every $\alpha<r!/r^r$ is a jump. The introduction says
that the original form of Erdős's jumping constant conjecture, that $r!/r^r$
is a jump for every $r\ge3$, "is still open, even for $r=3$" (pp. 2--3). Erdős
had suggested a family of three $3$-graphs that would make $2/9$ a jump
through the criterion; the paper shows that this family, and an enlarged
family of five, both have Turán density above $2/9$, and reports numerical
evidence from $8$-vertex $3$-graphs that a jump at $2/9$, if there is one, is
at most $0.00009254$ (pp. 2--3). Lemma 1.3, proved by flag algebras, bounds
the Turán density of the five-member family by $0.2299$, which gives Theorem
1.1; Theorem 2.2 bounds $\pi(K_4^-)\le0.2871$, giving the second interval.

**Read status.** Claims checked for Theorem 1.1, Theorem 1.2 (as the paper
states it) and the introduction's account of the question at $2/9$ (pp.
1--3), read in the arXiv v2 text; the flag-algebra computation behind Lemma
1.3 was not checked.

**Results.**

- [[set_systems/baber_talbot_2011_hypergraphs_do_jump/theorem_1_1|Theorem 1.1]]
  (p. 2): every $\alpha\in[0.2299,0.2316)$ is a jump for $r=3$.

**Bears on.** [[../wiki/problems/set_systems/E1075/_index|#1075]]: the first
jumps for any $r\ge3$ at or above $r!/r^r$, lying just above the endpoint
$2/9$ that the problem asks about for $r=3$, which the paper leaves open.
