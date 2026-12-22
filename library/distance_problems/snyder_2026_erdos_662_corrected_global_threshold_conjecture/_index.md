---
name: distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture
title: "Erdos 662: corrected global threshold conjecture"
desc: |
  AItoBit's Lean port of Colin Snyder's counterexample shows that at
  some fixed radius, arbitrarily large one-separated planar sets have
  more neighbors on average than the triangular lattice.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T02:30:42Z
---

# Erdos 662: corrected global threshold conjecture

[[distance_problems/_index|..]]

[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 662.

[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/not_global_threshold_conjecture|not_global_threshold_conjecture]]: At some fixed radius $t\ge1$, arbitrarily large one-separated planar
sets of $n$ points have more than $nf(t)$ directed pairs at distance
at most $t$.

***

Colin Snyder and the account AItoBit, *Erdos 662: corrected global threshold
conjecture*,
[Lean source](https://github.com/AItoBit/erdos-662-proof/tree/91f70364bf88c9ae8181aa82a703a7ba2d369901)
registered on 17 October 2026 as
[PALOMAR-2026-10-17-000002, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-10-17-000002&version=1).
The repository's `NOTICE` credits the proof to Snyder's Star Fleet Math
archive and reports that AItoBit used OpenAI Codex for the port and the
statement of the conjecture.

**Held source.** The
[archive](evidence/assets/erdos_662_formalization.tar.gz) contains the
entire registered tree of `AItoBit/erdos-662-proof` at
`91f70364bf88c9ae8181aa82a703a7ba2d369901`. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proof offline.

**License.** The repository's `LICENSE` gives Apache License 2.0 for the
port. `NOTICE` records the submitter's attestation of approval and says
the original archive has no license notice. Both were read on 20 December
2026. Snyder's original archive is not held.

**Result.** The
[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/not_global_threshold_conjecture|registered theorem]]
disproves the main bound in
[[../wiki/problems/distance_problems/E0662/_index|Problem 662]]
for the average number of neighbors. This average counts ordered pairs
of distinct points at distance at most $t$ and divides by the number
of points. The final question restricts the radius to below $\sqrt3$.

**Read status.** Proof verified for `Erdos662.not_globalThresholdConjecture`
by the
[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/evidence/verify/replay_receipt|kernel replay]]
and
[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. The proof uses radius six. The theorem leaves the
radius unspecified.
