---
name: problems/polynomials/E0114/claims/evidence
title: Evidence for Problem 114
desc: |
  Written proof, local mathematical witnesses and independent checks for Zhang’s Theorem 1.3.
created: 2026-12-22T06:04:13Z
updated: 2026-12-22T06:38:29Z
---

# Evidence for Problem 114

[[problems/polynomials/E0114/claims/_index|..]]

[[problems/polynomials/E0114/claims/evidence/verify/_index|verify/]]: One whole-claim review and three focused reviews of estimates in degrees five to seven.

***

The [[problems/polynomials/E0114/claims/evidence/verify/_index|review records]]
cover [[problems/polynomials/E0114/claims/2026_11_09_zhang|Zhang's theorem]]
in all positive degrees. The [auxiliary arguments](assets/whole_claim/bridges.md)
and [numerical witnesses](assets/whole_claim/estimates.md) form
part of the proof. Read them with the
[[problems/polynomials/E0114/claims/evidence/verify/whole_claim/_index|two wording corrections]].

## Regenerating the contour and subdivision choices

The reviewed proof used trial values from `conditional_contours.json`
and a local encoding of the cubic terminal triples in
[Zhang's supplement](https://github.com/zhangteng2000/ehp-lemniscate-verification-20261108/tree/ca8c451bfbc7312b9c57acc5e672c0b69cd601ae).
The following separate provenance calculation recovers those choices
before comparing them with the retained data. It reuses the local
terminal counter and grid formulas. The reviews and their grades
cover the proof using the trials. They do not assess this search.

- [contours.py](assets/regeneration/contours.py) constructs coefficient
  bounds for $m=n-k$ and searches $T=h/100$ for $105\le h\le190$.
  It takes the least computed cost among candidates with $\rho<1$,
  breaking ties by the smaller $h$. There are five sets of 128
  intervals and two singletons for $n=6,7$. Only after obtaining all
  642 choices does it read `CONTOUR` from the
  [descent checker](assets/whole_claim/descent/check.py). The
  48-digit decimal search proposes trials. The proof checks the
  resulting inequalities without assuming any optimality.
- [terminal.py](assets/regeneration/terminal.py) starts with
  $8\cdot16\cdot32$ boxes in each chart. It uses the
  [grid and Table 7](assets/whole_claim/terminal/check.py) and the
  [counter](assets/whole_claim/terminal/count.cpp) with its
  [header](assets/whole_claim/terminal/lattice.h). For the 24-bit
  test it keeps a box when its directed count $b$ satisfies
  $100r\cdot333b\ge212thG$, with $r=5$ or $7$, grid dimensions
  $t,h$ and largest applicable Table 7 integer $G$. Each other
  box splits into eight children. Depth three must finish the
  search. Only after constructing the complete encoding does the
  default mode read [cover.txt](assets/whole_claim/terminal/cover.txt).
  The optional `splits` and `sample` modes start from the supplied
  partition and serve a different purpose.

The full run on 22 December 2026 took 116 seconds, from 06:25:28
to 06:27:24 UTC. All seven contour rows had zero differences.
Of 190,832 boxes examined, 21,806 split and 169,026 were terminal.
The generated partition matched all 45,874 bytes. The
[focused contour data](assets/descent/check.py) and
[focused partition](assets/terminal/cover.txt) match their
whole-claim counterparts byte for byte.

From the repository root use Python 3.10 or later with assertions
enabled and Apple Clang with C++20 and signed 128-bit integers.
The following creates an empty scratch directory for the binary.
No external supplement is needed. A mismatch, an unresolved box
after the last depth or a failed command gives a nonzero exit.

```sh
set -euo pipefail
E="$PWD/wiki/problems/polynomials/E0114/claims/evidence"
D="$E/assets/whole_claim"
P="$E/assets/regeneration"
R="$(nice -n 19 mktemp -d)"
nice -n 19 /usr/bin/clang++ -std=c++20 -O3 -ftrapv "$D/terminal/count.cpp" -o "$R/counter"
nice -n 19 python3 -IBS "$P/contours.py" "$D"
nice -n 19 python3 -IBS "$P/terminal.py" "$D" "$R/counter"
nice -n 19 cmp "$D/descent/check.py" "$E/assets/descent/check.py"
nice -n 19 cmp "$D/terminal/cover.txt" "$E/assets/terminal/cover.txt"
```
