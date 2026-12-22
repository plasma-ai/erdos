---
name: primes/li_2026_infinite_paths_composite_restricted_visible_lattice
title: Infinite paths in the composite-restricted visible lattice
desc: |
  Alex Chengyu Li constructs an infinite simple path of coprime
  pairs with both coordinates above one, at least one composite
  and $x_t/y_t\to\alpha$ for almost every $\alpha\in(4/3,5/3)$.
license: CC-BY-4.0
created: 2026-12-22T05:08:11Z
updated: 2026-12-22T05:33:55Z
---

# Infinite paths in the composite-restricted visible lattice

[[primes/_index|..]]

[[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/corollary_7_1|corollary_7_1]]: Removing finitely many vertices from the composite-restricted
visible lattice leaves an infinite component on each side of
the diagonal.

[[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/proposition_5_2|proposition_5_2]]: Every sufficiently tall vertical crossing of unsafe sites,
allowing diagonal steps, hits a zero of an integer polynomial
of bounded degree and height, with the same result for wide
horizontal crossings.

[[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/theorem_1_1|theorem_1_1]]: For almost every $\alpha\in(4/3,5/3)$ a simple ray with
$x_t/y_t\to\alpha$ stays among visible points with coordinates
greater than one and at least one composite coordinate.

***

Alex Chengyu Li, *Infinite paths in the composite-restricted visible
lattice*, manuscript dated 6 September 2026, eight pages,
[Zenodo record](https://doi.org/10.5281/zenodo.22448686).
The reviewed edition is the
[TeX source](https://github.com/crabsatellite/erdos-1212-visible-lattice-path/blob/400001f0847afe36a26c588d34445210dbdc116e/paper/erdos1212_algebraic_corridors.tex)
in the repository revision of 7 September accompanying release v1.0.1.
Page locators refer to its
[PDF](https://github.com/crabsatellite/erdos-1212-visible-lattice-path/blob/400001f0847afe36a26c588d34445210dbdc116e/paper/Li_Infinite_Paths_Composite_Restricted_Visible_Lattice_2026.pdf).
The [forum submission](https://www.erdosproblems.com/forum/thread/1212/proof-claims#proof-claim-278)
of 7 September links a separate
[Zenodo version 1.0.1](https://doi.org/10.5281/zenodo.22450392).

**Terms.** The archive's [license](https://github.com/crabsatellite/erdos-1212-visible-lattice-path/blob/400001f0847afe36a26c588d34445210dbdc116e/LICENSE.md),
read on 22 December 2026, specifies
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for the
manuscript source and PDF. Neither file is held here.

**Digest.** In [[../wiki/problems/primes/E1212/_index|Problem 1212]]
a site is safe if its coordinates are coprime, both exceed one and
at least one is composite. Safe paths use horizontal and vertical
unit steps. To obstruct a safe crossing one needs a transverse
path of unsafe sites, which may also take diagonal steps.

- [[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/proposition_5_2|Proposition 5.2]]
  forces a point on any sufficiently long obstructing crossing to
  satisfy a polynomial equation of small degree and height.
- [[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/theorem_1_1|Theorem 1.1]]
  excludes all such equations in a narrowing region about
  $x=\alpha y$ at all sufficiently large dyadic scales, for almost
  every $\alpha\in(4/3,5/3)$. The resulting safe crossings connect
  to give a simple ray with $x_t/y_t\to\alpha$.
- [[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/corollary_7_1|Corollary 7.1]]
  gives an infinite component on each side of the diagonal even
  after any finite set of vertices is removed.

**Attribution.** On p. 7 Li describes using Proof Engine 2.0 with
OpenAI Codex and takes responsibility for the mathematics and text.
The submission names Proof Engine, ChatGPT 5.6 and ChatGPT 6 Astra.

**Read status.** Proof verified for the three results above in the
[[../wiki/problems/primes/E1212/claims/evidence/verify/whole_claim/_index|graded written review]]
of Theorem 1.1 and §§2–7. The review uses the prime number theorem,
Mertens' product theorem and the uniform Jacobsthal estimate in (3)
at statement depth. It checks their uses, with the qualifications
to (7) and the lower endpoint on p. 3. The original cited articles,
other editions and the Lean development are outside its scope.
