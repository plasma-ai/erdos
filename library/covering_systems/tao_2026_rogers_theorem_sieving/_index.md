---
name: covering_systems/tao_2026_rogers_theorem_sieving
title: "Rogers' theorem on sieving"
desc: |
  Tao's blog post restating Rogers' theorem that, for fixed moduli, the
  integers avoiding one class per modulus are densest when every class is
  zero, with a short proof through cyclic groups of prime-power order.
license: unstated
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# Rogers' theorem on sieving

[[covering_systems/_index|..]]

[[covering_systems/tao_2026_rogers_theorem_sieving/theorem_1|theorem_1]]: For fixed moduli, the density of the integers lying in none of the classes
a_i mod q_i is largest when every a_i is zero.

***

Terence Tao, "Rogers' theorem on sieving," What's new (blog), 19 January 2026,
<https://terrytao.wordpress.com/2026/01/19/rogers-theorem-on-sieving/>.

The edition read for this card is the blog post at that URL, with its comment
thread, as served on 2026-12-05. The page states no license or terms of reuse
in the text that was read, so the term is unstated. The source is a web page;
no file of it is held. The theorem numbers below are the post's own.

## Digest

The post concerns sieving the integers by one congruence class $a_i\pmod{q_i}$
for each of finitely many moduli $q_1,\ldots,q_k$. The surviving set is
periodic modulo $Q=\operatorname{lcm}(q_1,\ldots,q_k)$. When the moduli are
pairwise coprime its density is $\prod_i(1-1/q_i)$ by the Chinese remainder
theorem, whatever the classes. In general inclusion-exclusion gives a
complicated expression, and sieve inequalities give only bounds.

Theorem 1 of the post is Rogers' theorem: for fixed moduli, the density of
the survivors is largest when every $a_i$ is $0$. The post reports that the
theorem's only appearance in print is in Halberstam and Roth's *Sequences*
(1966), pp. 242--244, where a footnote calls it unpublished and communicated
by Professor Rogers; a reply in the comments (19 January 2026) names him as
C. A. Rogers. It lists three later citations, among them Filaseta, Ford,
Konyagin, Pomerance and Yu (2007). It recalls that the theorem reduces Erdős
problem 281 to a 1936 theorem of Davenport and Erdős, as KoishiChan observed.
A reply by Tao in the comments, dated 5 March 2026, adds that Simpson proved
the result independently in 1986 (Lemma 2.3 of Simpson's paper), the
equivalence needing the inclusion-exclusion formula.

The proof passes to a finite cyclic group $G$, where classes become cosets of
subgroups, and takes complements: Theorem 3 states that a union of cosets
$a_j+H_j$ is at least as large as the union of the subgroups $H_j$. Theorem 5
proves this when $G$ has prime-power order, since the subgroups are then
totally ordered and the union of the $H_j$ is the largest of them. Theorem 6
shows that the inequality passes to a product of two groups of coprime orders,
by applying it on each slice in one factor and then in the other. The post
remarks that cyclicity is essential.

**Read status.** Claims checked for Theorem 1 and Theorem 3, whose statements
were read in the post; the proof of Theorems 5 and 6 was read as the post
gives it, an outline that leaves the routine product step to the reader. It
is not independently reviewed by this project.

**Result pages.**

- [[covering_systems/tao_2026_rogers_theorem_sieving/theorem_1|Theorem 1]]:
  Rogers' theorem, that zero classes leave the densest set of survivors.

**Bears on.**

- [[../wiki/problems/covering_systems/E0278/_index|#278]]: Theorem 1 answers
  the second question; equal residues cover the least.
- [[../wiki/problems/covering_systems/E0281/_index|#281]]: the post recalls
  that Rogers' theorem reduces this problem to Davenport and Erdős's theorem.
