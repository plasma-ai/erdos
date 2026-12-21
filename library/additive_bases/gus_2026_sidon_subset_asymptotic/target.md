---
name: additive_bases/gus_2026_sidon_subset_asymptotic/target
title: A claimed obstruction to the Sidon subset asymptotic
desc: |
  The Lean target negates the assertion that the best uniform guarantee
  for Sidon subsets of real sets of size N is asymptotic to the square
  root of N.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** gus,
[[additive_bases/gus_2026_sidon_subset_asymptotic/_index|Conjectures.io record b03bcd66]],
[solution](https://conjectures.io/results/b03bcd66-f923-4d67-a866-76f87400bb8c/solution),
`Solution.lean`, lines 1939–1943, 2073 to the end. The
[task patch](https://github.com/conjectures-io/conjectures-tasks/blob/f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8/tiers/tier-1/formal-conjectures-audit-fixes.patch)
defines `FullOldProblems.SidonSubsetAsymptotic` and `IsSidon`.

**Statement.** `Bounty.target` negates the following conjunction with uniform
quantifiers. For each $\delta>0$ and every sufficiently large integer $N$,
every $N$-element real set has a Sidon subset of size at least
$(1-\delta)\sqrt N$, and some $N$-element real set has all its Sidon subsets
of size at most $(1+\delta)\sqrt N$. Sidon means equality of two pair sums
forces equality of the unordered pairs, allowing repeated summands.

**Proof.** The claimed failure is in the lower bound.
`assembly_int_counterexample` uses seed selection, an overlap estimate and
`deletion_obstruction` to claim that some fixed $0<\varepsilon<1/100$ works
for every sufficiently large integer $m$. There is then a set
$A\subset[0,m^{16})\cap\mathbb Z$ of size $N\ge(1-7\varepsilon/4)m^{16}$
in which every subset with distinct nonzero ordered differences has size
less than $(1-\varepsilon)m^8$. By `assembly_sid_of_map`, any Sidon subset
after inclusion in $\mathbb R$ has this difference property. Its size
divided by $\sqrt N$ is therefore less than

$$
\frac{1-\varepsilon}{\sqrt{1-7\varepsilon/4}}<1.
$$

**Read status.** Claims checked. Read the patched definitions, the statements
of the seed, overlap and deletion lemmas, the opening of the construction
and the final transfer argument. No proof verification or Lean replay here.

## Bears on

- [[../wiki/problems/additive_bases/E0530/_index|Problem 530]] asks whether
  the ratio tends to one.
