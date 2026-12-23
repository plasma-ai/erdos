---
name: problems/covering_systems/E0274/claims/evidence
desc: |
  Evidence for Le's result on non-solvable groups through order 40319.
created: 2026-12-23T00:49:42Z
updated: 2026-12-23T00:49:42Z
---

# problems/covering_systems/E0274/claims/evidence

[[problems/covering_systems/E0274/claims/_index|..]]

[[problems/covering_systems/E0274/claims/evidence/verify/_index|verify/]]: Independent mathematical review and grading for Problem 274.

***

The
[[problems/covering_systems/E0274/claims/evidence/verify/le_whole_claim/_index|independent review]]
covers the finite computation and the deductions that turn its bounds into
[[problems/covering_systems/E0274/claims/2026_12_04_le|Le's Theorem 1]].

The [entry point](verify/le_whole_claim/main.py) runs the referee's check and then the grader's
independent comparison. It is manual because the group computations need
GAP 4.16.1 with PerfGrp 1.0.0 and the finite search needs a C++20 compiler
named `c++`. Allow several minutes. Set `GAP` to the executable path if it
is not named `gap` on the search path. From the repository root run

~~~sh
uv run --no-sync python wiki/problems/covering_systems/E0274/claims/evidence/verify/le_whole_claim/main.py
~~~

The optional `--quick` runs small controls only. It does not regenerate
the group data or check the census.
