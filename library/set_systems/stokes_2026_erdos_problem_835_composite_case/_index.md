---
name: set_systems/stokes_2026_erdos_problem_835_composite_case
desc: |
  Stokes gives a Lean formalization of Ma and Tang's exclusion of
  composite $k+1$ for the Johnson graph coloring problem.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# set_systems/stokes_2026_erdos_problem_835_composite_case

[[set_systems/_index|..]]

[[set_systems/stokes_2026_erdos_problem_835_composite_case/johnson_chromaticNumber_composite|johnson_chromaticNumber_composite]]: For $k>2$ with $k+1$ composite the Lean theorem states that the
chromatic number of $J(2k,k)$ exceeds $k+1$.

***

Matt Stokes, *Erdős Problem 835 when k + 1 is composite: the chromatic
number of J(2k, k) exceeds k + 1*,
[stokes/erdos835-palomar](https://github.com/stokes/erdos835-palomar),
at `3a8d4cb348203b172c050917eaf1fa03679f002f`. The
[Palomar record](https://palomar-registry.org/entry?id=PALOMAR-2026-11-01-000008&version=1)
is dated 1 November 2026. The repository commits are dated 31 October,
which does not establish public access that day.

**Digest.** Stokes's
[[set_systems/stokes_2026_erdos_problem_835_composite_case/johnson_chromaticNumber_composite|composite case]]
counts the sets of one color inside a larger set. A divisibility condition
then excludes a coloring whenever $k+1$ has a proper prime divisor. The
development specializes this to odd $k>2$ and to $k=9$.

**License.** Apache 2.0 in `LICENSE` and `Challenge.lean`, read 2026-12-20.
No file is held.

**Read status.** Claims checked in `Challenge.lean` and the final
declarations in `Solution.lean`. The counting and divisibility lemmas were
read for their statements. No build or proof check here.

**Bears on.** For [[../wiki/problems/set_systems/E0835/_index|Problem 835]]
the registry credits Ma and Tang and claims no new cases.
