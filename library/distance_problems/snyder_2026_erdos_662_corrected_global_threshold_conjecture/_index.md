---
name: distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture
title: "Erdos 662: corrected global threshold conjecture"
desc: |
  A Lean port of Colin Snyder's counterexample claims that at radius six
  the average number of neighbors can exceed the triangular lattice count
  in arbitrarily large one-separated planar sets.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# Erdos 662: corrected global threshold conjecture

[[distance_problems/_index|..]]

[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/not_global_threshold_conjecture|not_global_threshold_conjecture]]: The Lean statement negates the eventual bound of $nf(t)$ on directed
close pairs in one-separated planar sets, using $t=6$ and $f(6)=126$.

***

Colin Snyder and the account AItoBit, *Erdos 662: corrected global threshold
conjecture*,
[Lean source](https://github.com/AItoBit/erdos-662-proof/tree/91f70364bf88c9ae8181aa82a703a7ba2d369901)
registered on 17 October 2026 as
[PALOMAR-2026-10-17-000002, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-10-17-000002&version=1).
The repository's `NOTICE` credits the proof to Snyder's Star Fleet Math
archive and reports that AItoBit used OpenAI Codex for the port and the
statement of the conjecture.

**License.** The repository's `LICENSE` gives Apache License 2.0 for the
port. `NOTICE` records the submitter's attestation of approval and says
the original archive has no license notice. Both were read on 20 December
2026. No file of this source is held.

**Result.** The
[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/not_global_threshold_conjecture|radius-six counterexample]]
addresses the closed-threshold average in
[[../wiki/problems/distance_problems/E0662/_index|Problem 662]]. The formal
statement makes a choice of normalization for the ambiguous question.

**Read status.** Claims checked. Read the statement, the steps reducing
it to the radius-six comparison and the registry record on 20 December 2026.
No build or replay was made here.
