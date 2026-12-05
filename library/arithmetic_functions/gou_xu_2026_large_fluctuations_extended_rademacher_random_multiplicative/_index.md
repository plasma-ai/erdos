---
name: arithmetic_functions/gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative
desc: |
  Unrefereed arXiv preprint proving that the partial sums of a random
  completely multiplicative function with independent fair signs at the
  primes almost surely reach both signs at the scale
  sqrt(x)(log log x)^(1/4)/V(x), which answers Erdős Problem 1144 yes.
license: CC-BY-4.0
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# arithmetic_functions/gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative/theorem_1_1|theorem_1_1]]: Gou and Xu's theorem that the partial sums of a random completely
multiplicative sign function almost surely exceed
sqrt(x)(log log x)^(1/4)/V(x) in both directions for arbitrarily large x.

***

Haozhe Gou and Max Wenqiang Xu, Large fluctuations of extended Rademacher
random multiplicative functions. arXiv preprint (2026). arXiv:2609.12940,
doi:10.48550/arXiv.2609.12940; v1 posted 11 September 2026, v2 14 September
2026 (comment "38 pages. v2: A new remark added"). No journal reference is
listed. The arXiv record (https://arxiv.org/abs/2609.12940, read 2026-12-05)
names the Creative Commons Attribution 4.0 license. The copy read for this card
is arXiv:2609.12940v2, 38 pages. No file of this source is held.

The paper calls a random completely multiplicative function with independent
Rademacher values at the primes the extended Rademacher random multiplicative
function, to distinguish it from the model supported on squarefree integers. It
notes that $\mathbb E S_f(x)=\lfloor\sqrt x\rfloor$ and that the Dirichlet
series of $f$ carries a factor $\zeta(2s)$ with a pole at $s=1/2$ (p. 1,
(1.1)), which it names as the main obstruction to transferring results from the
squarefree model. Theorem 1.1 (p. 3) proves large fluctuations of both signs of
size $\sqrt x(\log\log x)^{1/4}/V(x)$, and the paper states that this answers
Erdős Problem 1144 in the stronger one-sided form, and the 1999 booklet's
absolute-value form as well. It is deduced (p. 4) from a conditional estimate,
Theorem 1.5 (p. 4), by a conditional Borel–Cantelli lemma. Corollary 1.6 (p. 5)
gives almost surely $\gg\log\log x$ sign changes of the partial sums up to $x$,
for this model and for the squarefree one. Remark 1.2 (p. 3) states that Seth
Hardy and Oleksiy Klurman obtained the same result independently; the reference
it gives is a personal communication. Footnote 1 (p. 3) states that the authors
learned of Sigurd Høystad's announcement of 6 September 2026 after completing
the paper, that their work is independent and that the proof is different.

**Read status.** Claims checked for Theorem 1.1, Theorem 1.5 and Corollary 1.6
(pp. 3--5, on the text layer and, for p. 3, the page image); the deduction of
Theorem 1.1 from Theorem 1.5 (p. 4) and the outline of Section 1.3 (pp. 6--9)
were read through; Sections 2 to 8, which carry the proof of Theorem 1.5, were
not read. Nothing here is independently reviewed.

**Results.**

- [[arithmetic_functions/gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative/theorem_1_1|Theorem 1.1]]
  (p. 3): for every $V(x)\to\infty$, almost surely
  $S_f(x)=\Omega_\pm(\sqrt x(\log\log x)^{1/4}/V(x))$.

**Bears on.** [[../wiki/problems/arithmetic_functions/E1144/_index|#1144]]:
Theorem 1.1 answers the question yes, in quantitative two-sided form.
