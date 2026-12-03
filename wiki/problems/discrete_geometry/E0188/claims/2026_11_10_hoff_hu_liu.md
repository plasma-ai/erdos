---
name: problems/discrete_geometry/E0188/claims/2026_11_10_hoff_hu_liu
title: Hoff, Hu and Liu, a blue seven-term unit progression in every coloring with no red unit pair
desc: |
  Hoff, Hu and Liu's preprint of 10 November 2026 claims that every red-blue
  coloring of the plane with no two red points at distance 1 has seven blue
  collinear points with consecutive distances 1, so $K_*\ge8$. The claim is
  pending.
authors:
- Ryan Hoff
- Gary Hu
- Yumo Liu
status: claimed
claim: proved
scope: partial
published: 2026-11-10
submitted: null
links:
- url: https://arxiv.org/abs/2611.14131v1
  kind: preprint
  date: 2026-11-10
- url: https://github.com/pretzeledkoala/measurable-lines
  kind: code
created: 2026-11-25T18:23:33Z
updated: 2026-11-26T00:27:26Z
---

***

**Claim.** Every red-blue coloring of the plane has two red points at
distance $1$ or seven blue points $x,x+v,\ldots,x+6v$ with $|v|=1$. So the
least avoiding length $K_*$ of
[[problems/discrete_geometry/E0188/_index|Problem 188]] satisfies
$K_*\ge8$. Ryan Hoff, Gary Hu and Yumo Liu state this as Theorem 1,
$\mathbb E^2\to(\ell_2,\ell_7)$, of *Euclidean Ramsey Theory for Lines and
Finite Configurations* (arXiv:2611.14131, version 1 of 10 November 2026).
Their proof builds a quadratic polynomial in the colors of an 18-point
triangular-lattice strip, with coefficients chosen by linear programming,
that is nonnegative on every coloring of the strip with no red unit pair
and no blue seven-term unit progression. It restricts a coloring of the
plane to the points with real algebraic coordinates, averages it over
growing finite sets of algebraic translations and rotations and takes a
limit, to obtain a probability measure on such colorings that is invariant
under them. It then writes the polynomial's expectation under that measure as an
integral of a combination of Bessel functions and bounds it by $-1$, which
contradicts the polynomial's nonnegativity; Theorem 2.3 of OpenAI's *The
Euclidean plane is not five-colorable*, which the paper cites, lets it set
aside the characters that do not extend continuously to the plane. The
paper credits its method to Székely's averaging inequalities and to the
Fourier-analytic and linear-programming methods of de Oliveira Filho and
Vallentin, together with that theorem of OpenAI's. The paper names no Erdős
problem; it calls the question one of Erdős, Graham, Montgomery, Rothschild,
Spencer and Straus.

**Covers.** The lower bound $K_*\ge8$, and not the exact value. It lies
above the refereed bound $6$ of
[[problems/discrete_geometry/E0188/claims/2017_03_31_tsaturian|Tsaturian]],
the best established lower bound the page lists, and above the pending
bound $7$ of
[[problems/discrete_geometry/E0188/claims/2026_10_07_crocker|Carson Crocker]].
[[problems/discrete_geometry/E0188/claims/2026_10_29_plasma_ai|Plasma AI's pending claim]]
states the same lower bound, with a Lean proof, by the same method with a
different local inequality and kernel, and
[[problems/discrete_geometry/E0188/claims/2026_11_15_bass|Henry Bass's pending claim]]
states it by the same method with a local inequality and kernel of its own,
together with the upper bound $49$. By the dates of the files, the paper's
code repository, whose scripts check its local inequality and kernel, is
the earliest (Standing below), Bass's commit of 14 October 2026 is next,
and Plasma AI's files of 29 October 2026 are last. By the publication
records, Plasma AI's formalization repository was made public on 29
October 2026, as GitHub's event list for it showed when read on 2026-11-25,
this preprint was submitted to arXiv on 10 November 2026, and Bass's
repository is on record as cited in public from 15 November 2026. The paper
cites neither Crocker nor Plasma AI. Its introduction announces forthcoming
work in which Hu and Liu claim, by a computer-assisted explicit
construction, a coloring with no red unit pair and no blue $42$-term unit
progression, cites that work as to appear and lists the bound in its Table
1, with no link to code for it. Gary Hu's repository l2-lines, in the
GitHub account that hosts the paper's code, states that bound with such a
coloring and a verifier. Its files are dated from 21 September 2026 by
GitHub's records, and the day it became public is not on record; its claim
page is dated by this preprint
([[problems/discrete_geometry/E0188/claims/2026_11_10_hu|claim page]]).

**AI use.** The acknowledgments say that OpenAI's GPT-5.6 Luna assisted with
proofreading, with implementing the linear programs and with other
computational parts of the work. The paper does not print the system as an
author.

**Depends on.**
[[../library/discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/theorem_1_3|OpenAI's Theorem 1.3]],
whose page records the Theorem 2.3 that the proof of Theorem 1 uses, and the
Lemma 4.1 and Proposition 4.2 that the paper cites for another
configuration.

**Standing.** Claimed. The preprint's arXiv record, read on 2026-11-25,
lists version 1 only and no journal reference; its linear-programming
certificates were not checked here, and no outside review is known. A
search of 2026-11-25 for earlier statements of a lower bound above $6$
covered the corpus's own library and the problem's sources, the cached
erdosproblems.com pages and threads, arXiv, the formal-conjectures files,
the community database, erdosproblems.ai, the Palomar registry, Hexagon and
public repositories of AI-assisted work; it did not cover MathSciNet,
zbMATH, books or the survey literature outside the library. It found
Crocker's bound $7$ and, above $7$, Plasma AI's claim of the same bound,
this preprint and
[[problems/discrete_geometry/E0188/claims/2026_11_15_bass|Henry Bass's claim]]
of $8\le K_*\le49$.

The paper's code repository, measurable-lines, holds Python verification
scripts and no statement of a theorem. Two are labeled for (ell_2, ell_7).
One, which says it verifies "the finite local data", checks in exact
rational arithmetic that a quadratic function of the colors of $18$ points
of the triangular lattice, in two adjacent rows of nine, with integer
coefficients that the script lists, is nonnegative on each of the $751$
colorings of those points with no red unit pair and no seven consecutive
blue points in a row; it also checks that the pair coefficients, summed
over the pairs at each distance, are the coefficients of the kernel that the
other script checks. The other, which says it verifies "the
bounded-interval kernel estimate", checks with rational bounds on the
series of $J_0$ that the kernel $-319+\sum_qc_qJ_0(\sqrt q\,t)$, over
fourteen values of $q$, is negative for $0\le t\le100$, and checks the
rational constants of bounds on its derivative and its tail. The other
scripts treat the paper's other configurations. GitHub's records, read on
2026-11-25, give the repository's creation on 15 September 2026 and its one
commit, "Add Python verification code", with the author date 15 September
2026 and the committer date 1 October 2026; these date the files, not their
publication. The day the repository became public is not on record. Its
GitHub event list, which keeps 30 days of events, was empty when read on
2026-11-25, and GH Archive, read that day for every hour from 15 September
to 25 November 2026, holds no event on a repository of the account
pretzeledkoala. The archive holds only a sample of GitHub's public events:
in the hours of the repository's creation and of its push of 1 October it
holds at most $22$ events an hour of each of microsoft/vscode,
rust-lang/rust, NixOS/nixpkgs, home-assistant/core and
leanprover-community/mathlib4, so the absence of an event says nothing about
when the repository became public.
