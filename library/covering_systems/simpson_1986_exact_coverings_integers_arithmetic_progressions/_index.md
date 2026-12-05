---
name: covering_systems/simpson_1986_exact_coverings_integers_arithmetic_progressions
desc: |
  Bounds the largest prime dividing a modulus of an exact covering in which
  each modulus repeats at most M times; its Lemma 2.3, as later sources cite
  it, shows that equal residues cover the least of the integers.
license: reserved
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# covering_systems/simpson_1986_exact_coverings_integers_arithmetic_progressions

[[covering_systems/_index|..]]

[[covering_systems/simpson_1986_exact_coverings_integers_arithmetic_progressions/lemma_2_3|lemma_2_3]]: The density covered by one class per modulus is at least the alternating sum
of reciprocal least common multiples of the moduli, with equality when all
the residues are equal.

***

R. J. Simpson, Exact coverings of the integers by arithmetic progressions.
Discrete Math. 59 (1986), no. 1--2, 181--190, doi:10.1016/0012-365X(86)90079-8.

No copy of the paper was read for this card. The publisher's article page
(https://www.sciencedirect.com/science/article/pii/0012365X86900798) refused
the request on 2026-12-05. The Crossref record of the DOI, read 2026-12-05,
gives the title, author, volume, issue, pages and the issue date April 1986,
and lists Elsevier's open-archive user license for the version of record from
17 July 2013 (https://www.elsevier.com/open-access/userlicense/1.0/). That is
a publisher's license, not an open license, so the term is reserved. No file
of this source is held: no license on record permits its redistribution.

## Digest

The zbMATH Open review (Zbl 0591.10047, read through the zbMATH Open API on
2026-12-05) states the main theorem: if $p_1<\cdots<p_t$ are the distinct
primes dividing the moduli of an exact covering of the integers in which every
modulus occurs at most $M$ times, then
$p_t\le M\prod_{i<t}p_i/(p_i-1)$. This generalizes a theorem of Burshtein, and
its Corollary 4.1 confirms Burshtein's conjecture that every modulus of such a
covering with $M=2$ has the form $2^a3^b5^c7^d$.

The paper's Lemma 2.3 is the result the corpus uses. It is known here only
from later sources: the erdosproblems.com commentary on Problem 278, Cambie's
note on that problem (arXiv:2508.18270v2, p. 1), Adenwalla's paper on a
question of Erdős and Graham (arXiv:2501.15170v3, Section 2, which adapts its
proof), and a comment of 5 March 2026 by Terence Tao on his post on Rogers'
theorem. They agree that the lemma bounds the covered density from below by
the alternating sum of reciprocal least common multiples, with equality when
all residues agree.

**Read status.** Unread: the statement of Lemma 2.3 has not been checked
against the paper.

**Result pages.**

- [[covering_systems/simpson_1986_exact_coverings_integers_arithmetic_progressions/lemma_2_3|Lemma 2.3]]:
  equal residues minimize the covered density.

**Bears on.**

- [[../wiki/problems/covering_systems/E0278/_index|#278]]: Lemma 2.3 answers
  the second question.
