---
name: integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/section_7_item_3
title: "Section 7, item 3. Values of the maximum at t = 2"
desc: |
  Reports the exact maximum for every N from 2 through 10,000 and for three
  further values through one million.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

For $t=2$ let $M_2(N)$ be the maximum defined in
[[integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/theorem_1|Theorem 1]].
Arun claims that for $2\le N\le10\,000$ and for
$N\in\{100\,000,500\,000,1\,000\,000\}$,

$$
M_2(N)=\lceil N/2\rceil+\left\lceil\frac{\lfloor\log_2 N\rfloor}{2}\right\rceil.
$$

**Source.**
[[integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/_index|Arun]],
[release PDF](https://github.com/rohanarun/erdos-635-sharper-bound/releases/download/v1.0.0/paper.pdf),
p. 7, Section 7, item 3, and the
[claim on erdosproblems.ai](https://erdosproblems.ai/problems/635#claim-01M90P6ZJSH9BVRCMM2VC93A4V).

**Proof pointer.** The odd numbers and the powers of two with odd exponent
attain the proposed size. The paper reports a cover by $\lceil N/2\rceil$
cliques after setting the powers of two aside. Consecutive positive
exponents give a forbidden pair, so at most half the positive exponents,
rounded up, can contribute. The C++ search uses one clique per odd center.
The paper reports separate graph computations for $M_2(20)=12$ and
$M_2(50)=28$, the two exceptions to the cover search.

**Read status.** Claims checked against p. 7 and the submission. The loop
ranges and final coverage checks in `certify_635_exact.cpp` were read.
The computations were not repeated.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0635/_index|#635]] asks for the
  maximum for general $t$ and $N$. These are finite cases only.
