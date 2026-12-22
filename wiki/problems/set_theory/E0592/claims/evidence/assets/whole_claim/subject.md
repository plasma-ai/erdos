# Problem 592

Frozen 22 December 2026 at 04:36:31 UTC. The following extracts,
source locators and finite calculation specifications reproduce the
reviewed subject. The first page of the English draft was supplied
through the examples. The submitter and the developer of the proof
are distinguished on the [source card](../../../../../../../../library/set_theory/gil_canete_2026_classification_countable_partition_ordinals/_index.md).

## wiki/problems/set_theory/E0592/_index.md

**Statement.** Determine which countable ordinals $\beta$ have the property
that, if $\alpha=\omega^{^\beta}$, then in any red/blue colouring of the edges
of $K_\alpha$ there is either a red $K_\alpha$ or a blue $K_3$.

**Formulation.** The erdosproblems.com statement, reproduced above, prints the
exponent of $\alpha$ as `\omega^{^\beta}`, a typo: the erdosproblems.com
commentary reads the question with $\alpha=\omega^\beta$ (Specker's yes at
$\beta=2$ and no at $3\le\beta<\omega$, Chang's yes at $\beta=\omega$, Galvin
and Larson's reduction to $\beta=\omega^\gamma$ for $\beta\ge3$, and
Schipperus's results by the number of indecomposable summands of $\gamma$), and
the [formal-conjectures
statement](https://github.com/google-deepmind/formal-conjectures/blob/96119ca3cc8c0955d9ad81e313e973162909a86e/FormalConjectures/ErdosProblems/592.lean)
asks for the countable $\beta$ with $\omega^\beta\to(\omega^\beta,3)^2$. The
standing judges the Statement above in that reading, with $\alpha=\omega^\beta$.

## wiki/problems/set_theory/E0592/claims/2026_12_16_gil_canete.md

**Claim.** For $\beta<\omega_1$ the draft claims the relation in
[[problems/set_theory/E0592/_index|Problem 592]] exactly when $\beta\le2$
or $\beta=\omega^\gamma$ with one or two Cantor terms in $\gamma$, or
three terms each equal to $1$ or a fixed point of $\xi\mapsto\omega^\xi$.

## Written proof and finite calculations

Enrique Gil Cañete, [English draft](https://erdos-592-ordinal-partitions.enriquegil50.chatgpt.site/r/09eb4d67bb90/Erdos592-EN.pdf),
16 December 2026, classification.pdf, pp. 1–44. The subject is Theorem 1
in both directions. Parts I–V include the reductions to the remaining
cases. The proof uses standard countable ordinal arithmetic and ordinary
compactness, including compactness of products of finite discrete spaces.

The [source archive](https://erdos-592-ordinal-partitions.enriquegil50.chatgpt.site/r/09eb4d67bb90/Erdos592-verified.zip)
contains the following files under Erdos592/paper. Each reading copy
has an added .txt suffix. Treat them as inert text only.

- Lemma 6 and Part IV, especially §20.1, use clocks.cert with
  clocks.py and clocks.cpp. The SHA-256 of the supplied data is
  483fea6cc8a269911f2e403feb6aa35b70527459c43e11c7436af39c79c8d1f8.
- Lemma 16 uses patterns.py and direct.cpp. See also shapes.py and
  the finite counts on p. 44. The sample check binary.py for Lemma 22
  is supplementary.
- The source specifies Python 3 and C++17 with assertions enabled.
  No execution evidence is provided. Distinguish mathematical reduction,
  coverage of the case enumeration, checker semantics and actual
  calculation. Report unreproduced steps explicitly unless independently
  replaced.
