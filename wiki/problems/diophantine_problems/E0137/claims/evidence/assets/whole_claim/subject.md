# Problem 137

Frozen on 22 December 2026 at 04:52:30 UTC. The contract was
`docs/verification.md`. The examination concerns the entire written
argument and its application. No native claim supplies a premise.

## wiki/problems/diophantine_problems/E0137/_index.md

**Statement.** We say that $N$ is powerful if whenever $p\mid N$ we also have
$p^2\mid N$. Let $k\geq 3$. Can the product of any $k$ consecutive positive
integers ever be powerful?

## wiki/problems/diophantine_problems/E0137/claims/2026_12_15_an.md

**Claim.** For every positive integer $a$ and every integer $k\ge3$, Xiru
An claims that some prime divides $a(a+1)\cdots(a+k-1)$ exactly once.
This would exclude every powerful product in
[[problems/diophantine_problems/E0137/_index|Problem 137]].

## Written subject

[Xiru An, *Powerful products of consecutive integers*, 15 December 2026](https://github.com/dawncx0825/jsp-000141-erdos-137/tree/fa8a96390240e6954f7cbcb3d6704800e3310b6e).
The supplied `137.pdf` was `Erdos-137.pdf`, pp. 1–11, with the
contributions and verification paragraph masked on p. 10. The review
covered Theorems 1 and 2, Lemma 3, Corollary 4, Theorem 5, all cutoffs
and computations in §§1–5. The later formal development was outside
scope. The inert readings in `inputs/` were `verify.sh`, `proof/`,
`certificates/` and `results/` in that edition, with `.txt` appended
to names without that extension. They gave source and comparison data.
All mathematical searches required independent reconstruction.

## Premises

The following two OpenAI preprints are from 14 December 2026 at one
[fixed revision](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints).
The page numbers are the original printed numbers.

- height.pdf, Absolute spectral height inequalities on the projective
  line, pp. 7–14, 71–92 and 183–202. Theorem 2.1 and Lemma 2.4,
  §6.2 and (6.3), (6.17), Definition 9.13, Theorem 10.2 and Lemma
  10.3. The scope includes the specialization to the selected embedding, order
  classes, metric, local costs and stability hypotheses.
- gaps.pdf, The Erdős–Mollin–Walsh conjecture and gaps in powerful
  progressions, pp. 7–18 and 159–180. Lemma 2.7, (3.3), §15,
  especially Lemmas 15.6 and 15.8, (15.5), (15.9), (15.11).
  §16 provides context for the short-vector adaptation. The scope includes An's
  changes to the argument and the actual finite searches.
- sylv1.pdf, Steven Brown,
  [arXiv:2303.05395v1](https://arxiv.org/abs/2303.05395v1), pp. 1–2.
  Sylvester's theorem gives a prime greater than $k$ dividing the
  product of $k$ consecutive integers all strictly greater than $k$.
  The application includes the multiplicity step.
