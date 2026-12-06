---
name: analysis/kolountzakis_1997_infinite_patterns_that_can_be_avoided_by_measure
title: "Kolountzakis: Infinite patterns that can be avoided by measure"
desc: |
  Proves that every infinite set of reals is avoided in almost every affine
  copy by a set of measure close to 1 (Theorems 1 and 2), and that a set
  containing, for arbitrarily large n, points a_1 > ... > a_n > 0 whose
  smallest gap divided by a_1 is e^{-o(n)} is not universal in measure
  (Theorem 3).
license: unstated
created: 2026-12-05T23:48:24Z
updated: 2026-12-05T23:48:24Z
---

# Kolountzakis: Infinite patterns that can be avoided by measure

[[analysis/_index|..]]

[[analysis/kolountzakis_1997_infinite_patterns_that_can_be_avoided_by_measure/theorem_3|theorem_3]]: Kolountzakis's criterion of 1997: an infinite set of reals containing, for
arbitrarily large n, points a_1 > ... > a_n > 0 with -log(delta_n) = o(n),
delta_n the smallest gap a_i - a_{i+1} divided by a_1, is not universal in
measure.

***

Mihail N. Kolountzakis, *Infinite patterns that can be avoided by measure*,
Bull. London Math. Soc. **29** (1997), no. 4, 415--424, as the survey of Jung,
Lai and Mooroogen
([[analysis/jung_2024_fifty_years_erdos_similarity_conjecture/_index|card]])
and the author's paper of 2023
([[analysis/kolountzakis_2023_sets_full_measure_avoiding_cantor_sets/_index|card]])
cite it; MR 1446560, per the survey's bibliography. The author was at the
Institute for Advanced Study, Princeton, with a current address at the
University of Illinois, Urbana (p. 1).

The copy read for this card is the author's copy: 12 pages numbered 1--12,
headed "Bulletin LMS 29 (1997), 4, 415-424" and dated "June 1996" (p. 1),
typeset pages whose text layer is garbled, so they were read on the page
images. Provenance: the author's copy, from the author's page,
<https://eigen-space.org/ps/universal.pdf>, reached from his list of
publications. The journal's print was not read: the copy's pages are not
mapped to the printed pp. 415--424, and the labels and pages below are the
copy's. Terms: the copy prints the journal reference and no copyright notice
or license, and the publisher's page for the article was not read, so the
card records the term as unstated; no open license is on record for the
article.

Read status: all twelve pages were read on the page images. Claims checked,
clause by clause: Theorem 3 (p. 9) and the definition of a universal set in
§0.1 (p. 1). Theorems 1 and 2 (pp. 3 and 5) and Lemma 1 (p. 8) were read as
statements; the proofs of §§1.2, 2.3, 2.4 and 3.2--3.4 were read through, not
checked step by step. Nothing here is independently reviewed.

## Contents

- § 0, Introduction (pp. 1--3). A set $A$ of reals is universal (in measure)
  when every measurable set of positive Lebesgue measure contains an affine
  copy $x+tA$ (§0.1). §0.3 recalls the known non-universal classes:
  Falconer's decreasing sequences with $x_{n+1}/x_n\to1$, Bourgain's sets
  $S_1+S_2+S_3$ of three infinite sets, and Komjáth's theorem on translates
  without scaling; it says that "it is not even known whether all uncountable
  sets are not universal" and that no sequence with $x_{n+1}\le\rho x_n$ for a
  fixed $\rho<1$ is known to be non-universal (p. 2).
- § 1, Almost no affine copy (pp. 3--5). Theorem 1: for every infinite $A$
  there is $E\subseteq[0,1]$ of measure arbitrarily close to $1$ such that the
  pairs $(x,t)$ with $x+tA\subseteq E$ form a planar null set; random
  Cantor-type construction. §1.3 derives Komjáth's theorem.
- § 2, No translational copy at almost every scale (pp. 5--9). Theorem 2:
  for every infinite $A$ there is such an $E$ for which the scales $t$ with
  some $x+tA\subseteq E$ form a null set; a deterministic periodic
  construction, with Lemma 1 (p. 8) on
  the near-independence of dilates modulo $1$ of a fast-decaying sequence.
  §2.2 notes that a null projection of the bad pairs on the $x$-axis would
  prove Erdős's conjecture. The survey's Theorem 1.6 states Theorems 2 and 1
  together.
- § 3, No affine copy for sets with large gaps (pp. 9--12).
  [[analysis/kolountzakis_1997_infinite_patterns_that_can_be_avoided_by_measure/theorem_3|Theorem 3]]
  (p. 9), its probabilistic proof (§3.2, pp. 9--11), Falconer's theorem as a
  corollary (§3.3, p. 11), and the sets $B+B$ with $B=\{2^{-n^\alpha}\}$,
  $0<\alpha<2$ (§3.4, p. 12). §3.1 says the method does not give Bourgain's
  theorem on $S_1+S_2+S_3$.
- Bibliography (p. 12), six items.

## Compiled scope

The paper is compiled at statement depth for Theorem 3, the one statement a
page of this corpus consumes. Theorems 1 and 2 and Lemma 1 are described above
and have no pages of their own.

**Bears on.** [[../wiki/problems/analysis/E0120/_index|#120]]: Theorem 3
answers the question yes for every infinite set meeting its hypothesis, which
some sets whose terms, listed in decreasing order, have
$\liminf a_{n+1}/a_n=0$ do; the problem page gives one, and counts why
$2^{-2^n}$ and $1/n!$ do not. The survey's Theorem 1.5, which asks for the
points for each $n$, is a special case of it. Theorems 1 and 2 avoid almost
every copy only and settle no set.

**Results.**

- [[analysis/kolountzakis_1997_infinite_patterns_that_can_be_avoided_by_measure/theorem_3|Theorem 3]]
  (p. 9): an infinite set containing, for arbitrarily large $n$, points
  $a_1>\cdots>a_n>0$ with $-\log\delta_n=o(n)$,
  $\delta_n=\min_{1\le i\le n-1}(a_i-a_{i+1})/a_1$, is not universal.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
No transcription of the work is made: no terms on record permit a full
copy, and the result pages of this card restate each theorem that a claim or
a page uses, checked against the copy named above.
