---
name: polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis
title: The sum of squared L² norms of the Lagrange basis on [-1, 1]
desc: |
  Plasma AI's separate Lean development for the sharp first-order asymptotic
  of the least interpolation integral of Problem 1131, a limit first proved on
  paper in two manuscripts of October 2026; accepted here on its replayed
  build and a graded statement review.
license: Apache-2.0
created: 2026-12-02T22:56:00Z
updated: 2026-12-05T10:40:20Z
---

# The sum of squared L² norms of the Lagrange basis on [-1, 1]

[[polynomials/_index|..]]

[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/_index|evidence/]]: The held Lean formalization of the Problem 1131 sharp asymptotic, as its
repository's tree at the pinned commit, with statement-review inputs and
this corpus's verification records.

[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/explicit_lower_bound|explicit_lower_bound]]: For every set of n >= 1 distinct nodes in [-1, 1], the integral of the sum of
squared Lagrange basis polynomials is at least 2 - 807/n; stated and proved
in the separate Lean formalization.

[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/sharp_asymptotic|sharp_asymptotic]]: For n distinct nodes in [-1, 1], n times the gap between 2 and the least
value of the integral of the sum of squared Lagrange basis polynomials tends
to Gamma(1/4)^4/(16 pi^2), so it does not tend to 1; stated and proved in
the separate Lean formalization.

***

Plasma AI, *Erdős Problem 1131: the sum of squared L² norms of the Lagrange
basis on [-1, 1]*, Lean formalization in
[plasma-ai/erdos-1131](https://github.com/plasma-ai/erdos-1131), a repository
public since 1 December 2026. The source version inspected is commit
`45f16ed254bd0fc300f94413458a817bf5aa706c` of that separate repository. That
tree is held in the
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/_index|evidence folder]].

The formalization is Plasma AI's. The repository's published
`formalization.yaml`, read on 2026-12-05, names Plasma AI as its author. It
records that GPT-6.2 Sol and GPT-6.2 Astra, in Codex, and Claude Opus 5.5 and
Claude Fable 5.2, in Claude Code, developed the two paper proofs in `blueprint/`
and produced the Lean formalization, under human direction. The README says that
Plasma AI developed the paper proofs and wrote the Lean formalization with AI
agents and has reviewed the proof internally; the source records no independent
review. The source declares Apache-2.0 in `formalization.yaml` and includes the
license in `LICENSE`. It vendors no library. These notices were read on
2026-12-02.

## Results and scope

For distinct nodes $x_1,\ldots,x_n\in[-1,1]$ with Lagrange basis polynomials
$l_k$, let $I=\int_{-1}^1\sum_k l_k(x)^2\,dx$ and let $m_n$ be the infimum of
$I$ over all choices of $n$ distinct nodes. The formalization states

$$
\lim_{n\to\infty}n\,(2-m_n)=c^*=\frac{\Gamma(1/4)^4}{16\pi^2}=1.0942198076\ldots,
$$

the matching upper and lower bounds $2-(c^*+\varepsilon)/n\le m_n\le
2-(c^*-\varepsilon)/n$ for every $\varepsilon>0$ and all large $n$, the
consequence that $n(2-m_n)$ does not tend to $1$, and the supporting bound
$I\ge2-807/n$ for every set of $n\ge1$ nodes. `Solution.lean` supplies
`Erdos1131.erdos_1131`, `Erdos1131.minI_upper_bound`,
`Erdos1131.minI_lower_bound`, `Erdos1131.not_tendsto_one` and
`Erdos1131.lagrangeIntegral_explicit_lower_bound`. `Challenge.lean` states
those five targets using Mathlib alone, with deliberate proof holes;
`comparator.json` selects them for comparison against the proofs in
`Solution.lean`.

The statements concern the asymptotic infimum. They do not assert that it is
attained and give no exact value for a fixed $n$, no rate of convergence and no
minimizing nodes. The project's `blueprint/upper_bound.md` extends the upper
bound on paper to a family of Jacobi–Lobatto nodes with a parameter in
$(1/2,2)$ and gives an error term; the README says that these extensions are
not formalized.

## Who proved what

The sharp limit was proved on paper before this development, as the source's
README and `Challenge.lean` say. Opened here on 2026-12-02, at the title page,
abstract and Theorem 1.1 of each manuscript and the final statements of the
Lean file, with the commit dates GitHub reports:

- *Sharp asymptotics for quadratic Lagrange interpolation*, an
  [unsigned manuscript](https://github.com/Leeham06972452/1131-sharp-asymptotic/blob/36c0067b522ef5cc7b923d06b393509c7f3f8722/main.pdf)
  of 17 pages committed to a public repository on 23 October 2026. Its text
  names no author; the source's README attributes it to Liam Price. Its Theorem
  1.1 states $\lim n(2-M_n)=2\Gamma(5/4)^2/\Gamma(3/4)^2$ and that the nodes
  $\pm1$ with the zeros of $P_{n-2}^{(5/4,5/4)}$ attain this coefficient, the
  nodes the formalization uses.
- Kaiwen Jin, *Sharp first-order asymptotics for the squared Lagrange
  interpolation integral*,
  [version 1](https://github.com/yuiyuiui/awards/blob/f76795e4767c71cedad883129ba82ab788a2f154/papers/JSP-000938-sharp-asymptotics-v1.pdf),
  dated 24 October 2026, 45 pages, committed that day. Its abstract states
  $m_n=2-c_*/n+o(1/n)$ with $c_*=\Gamma(1/4)^2/(8\Gamma(3/4)^2)$ and an upper
  bound from the zeros of $P_n^{(-3/4,-3/4)}$.
- A [Lean file](https://github.com/seanm27lol/erdos-1131-lean/blob/31574acf09ae50430c08da92288800fe7d26c7fd/Erdos1131/Main.lean)
  committed on 23 July 2026, whose last theorem states that the scaled defect
  does not tend to $1$, from explicit Chebyshev-type nodes whose scaled defect
  is eventually at least $106/105$. This is the negative answer to the second
  question, in Lean, before this development.

The three closed forms of the constant agree: $\Gamma(5/4)=\Gamma(1/4)/4$ and
the reflection formula $\Gamma(1/4)\Gamma(3/4)=\pi\sqrt2$ give
$2\Gamma(5/4)^2/\Gamma(3/4)^2=\Gamma(1/4)^2/(8\Gamma(3/4)^2)=\Gamma(1/4)^4/(16\pi^2)$.
That check was made here. The proofs in the two manuscripts were not read, and
the July Lean file was not built.

Plasma AI's part, as the README states it: its two paper proofs and the Lean
formalization. The README says that its upper bound uses the same nodes as the
first manuscript, that its lower bound shares the structure of Sections 2 to 5
of Jin's, and that the finite-size estimates, the proof of the phase law and
the final comparison differ. Its novelty sentence reads: "To our knowledge, this
is the first Lean proof of the sharp limit and of either matching sharp bound",
after a targeted search on 25 November 2026 of GitHub, Formal Conjectures, the
Justin Sun Prize submissions, Jig and Lean Pool. This card repeats the sentence
at its own strength; no search was made here. The README also reports a
preprint of November 2026 by Howe, Huffman, Kohlmeyer and Kruer with an exact
algebraic construction of the minimum for each positive $n$ and a Lean proof;
neither was opened here.

## Method and formal evidence

An integrated form of Fejér's identity writes $2-I$ as a sum over the nodes.
For the upper bound the nodes are $\pm1$ and the zeros of
$P_{n-2}^{(5/4,5/4)}$, where the Jacobi differential equation gives the terms
in closed form and estimates from its Liouville normal form evaluate the limit.
The lower bound holds for every node set: a Hardy-space limit of the node
polynomials, a comparison with the Legendre reproducing kernel and an
arithmetic–geometric mean inequality bound $\limsup n(2-I)$ by $c^*$.

The separate project pins Lean and Mathlib to `v4.35.0-rc4`, with dependency
revisions in `lake-manifest.json`. Its documented build is
`lake exe cache get` followed by `lake build`. The five intentional holes in
`Challenge.lean` are statement placeholders, not proof evidence.

The source metadata reports a successful build, the three standard axioms,
Comparator's acceptance and self-assessed review status; it predates this
corpus's checks. The corpus's
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/replay_receipt|build and replay receipt]]
records its own successful pinned build, Comparator and empty-environment kernel
replay of the five targets. The
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity/grade|graded fresh-context statement review]]
found the five targets faithful to the claim. These records support acceptance
of the five results, without a numerical tier. They do not review the paper
proofs in the source's `blueprint/`. The Palomar registry also rebuilt this
commit in its sandbox and ran Comparator against `Challenge.lean`; the Lean
and nanoda kernels accepted the five targets with the three standard axioms
(entry PALOMAR-2026-12-03-000011, version 1). The
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/registry_record|registry record]]
states what that run checked; it and the source metadata's own Comparator runs
are reported there, not counted.

Read status: claims checked. The README, `formalization.yaml`, `Challenge.lean`,
`Solution.lean`, `comparator.json`, the dependency configuration and the
statement and outline of `blueprint/proof.md` were read on 2026-12-02, and the
five statements of `Challenge.lean` were read clause by clause against the
result pages. The proofs were not read line by line: the development has about
29,500 lines of Lean in 42 files, and the kernel replay is the check of those.
The paper proofs in `blueprint/` are accepted by no check here. That source
inspection is separate from the independent statement review and the mechanical
verification linked above.

## Bears on

- [[../wiki/problems/polynomials/E1131/_index|Problem 1131]]: the second
  question is answered no, and the least value of $I$ is determined to first
  order in $1/n$. The exact least value for a fixed $n$ is not addressed.
