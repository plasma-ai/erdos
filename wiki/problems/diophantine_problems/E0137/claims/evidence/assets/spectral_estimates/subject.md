# Problem 137 — spectral premises

Frozen on 22 December 2026 at 05:22:39 UTC. The Statement and Claim
were frozen at 04:52:30 UTC. The contract was `docs/verification.md`.
No native claims were consumed. The examination covers the spectral
premises and both applications separately. Other classical reductions
and subsequent finite searches were outside scope.

## wiki/problems/diophantine_problems/E0137/_index.md

**Statement.** We say that $N$ is powerful if whenever $p\mid N$ we also have
$p^2\mid N$. Let $k\geq 3$. Can the product of any $k$ consecutive positive
integers ever be powerful?

## wiki/problems/diophantine_problems/E0137/claims/2026_12_15_an.md

**Claim.** For every positive integer $a$ and every integer $k\ge3$, Xiru
An claims that some prime divides $a(a+1)\cdots(a+k-1)$ exactly once.
This would exclude every powerful product in
[[problems/diophantine_problems/E0137/_index|Problem 137]].

## Primary written application

[Xiru An, 15 December 2026](https://github.com/dawncx0825/jsp-000141-erdos-137/tree/fa8a96390240e6954f7cbcb3d6704800e3310b6e),
137.pdf, especially the argument for Theorem 2 and the long-block
comparison in Theorem 5. Brown, sylv1.pdf, arXiv:2303.05395v1,
pp. 1–2 supplies Sylvester's statement for context. The An and Brown
readings match the whole-claim readings. Both copies of An's paper
mask the contributions and verification paragraph on p. 10.

- height.pdf, Absolute spectral height inequalities on the projective
  line, pp. 7–14, 71–92 and 183–202. Theorem 2.1 and Lemma 2.4,
  §6.2 and (6.3), (6.17), Definition 9.13, Theorem 10.2 and Lemma
  10.3. The scope includes the specialization to the selected embedding, order
  classes, metric, local costs and stability hypotheses.
- gaps.pdf, The Erdős–Mollin–Walsh conjecture and gaps in powerful
  progressions, pp. 7–18 and 159–180. Lemma 2.7, (3.3), §15,
  especially Lemmas 15.6 and 15.8, (15.5), (15.9), (15.11).
  §16 provides context for the short-vector adaptation.

## Full source texts

All five OpenAI preprints are from [this edition](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints).
Page references use original numbering. The files are complete.

- height.pdf, Absolute spectral height inequalities on the projective
  line, 14 December 2026, 207 pages.
- gaps.pdf, The Erdős–Mollin–Walsh conjecture and gaps in powerful
  progressions, 14 December 2026, 187 pages. See also height [42].
- simultaneous/paper.pdf, Simultaneous adelic comparison and arithmetic
  tensor geometry, 14 December 2026, 162 pages. See height [40] and
  gaps [43], including Theorem 1.3.
- adelic/paper.pdf, Adelic comparison for tensors and Hodge filtrations,
  9 December 2026 (11 December directory), 218 pages. See height [38]
  and gaps [42], including Theorem A.1.
- tensor/paper.pdf, Arithmetic tensor geometry, 9 December 2026
  (11 December directory), 104 pages. See height [39].

## Separate alternative in secondary/

The other readings concerned the applicability and limits of an
alternative comparison. These were text extracts only. The TeX copy
omitted lines 2660–2685. The application sources omitted axiom print
commands.

The [OpenAI Lean sources](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory)
use Beal/Spectral.lean lines 21–131 for Flag, Fits, Stable, Input,
Bound and SpectralInequality, and Beal/SpectralBound/Inequality.lean
line 21 for OAI.NumberTheory.Beal.Spectral.inequality. Also supplied
are Beal/Band.lean, Beal/Jets.lean and
Transcendence/Arith/Place/FixedEmbedding.lean.
Local filenames use the basename with .txt added. These specify the
external premise and its interface. The extracts do not include the
transitive Lean imports. The scope distinguishes an application of
the premise from verification of the premise itself.

[An's 17 December companion](https://github.com/dawncx0825/jsp-000141-erdos-137/blob/8503677c251b82f2405a250deede49ae3e8b813a/Lean/Erdos-137-Lean.tex)
in companion.tex.txt. §3 derives the block comparison for lengths
at least 13. For lengths through 12 see §2 and §§4–5, including
the restricted triple hypothesis, TrialRoute and the estimates
needed to construct the simultaneous tests. Application.lean.txt
and UpRoute.lean.txt are from [Lean/src](https://github.com/dawncx0825/jsp-000141-erdos-137/tree/440bfff66c97b0fa8dfd8b6299a359ba4e201a54/Lean/src).
