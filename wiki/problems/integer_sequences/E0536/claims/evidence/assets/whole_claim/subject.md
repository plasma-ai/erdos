# Problem 536

Frozen on 22 December 2026 at 04:33:26 UTC. No native L-claims.

## wiki/problems/integer_sequences/E0536/_index.md

**Statement.** Let $f(N)$ be the largest size of $A\subseteq \{1,\ldots,N\}$
with the property that there are no distinct $a,b,c\in A$ such that

$$
[a,b]=[b,c]=[a,c],
$$

where $[a,b]$ denotes the least common multiple.

Estimate $f(N)$ - in particular, is it true that $f(N)=o(N)$?

## wiki/problems/integer_sequences/E0536/claims/2026_07_14_wang.md

**Claim.** Let $f(N)$ be the largest size of a subset of $\{1,\ldots,N\}$
with no three distinct elements whose three pairwise least common multiples
are equal. Then $f(N)=o(N)$ as $N\to\infty$: every set of positive upper
density contains such a triple. This is Theorem 1.1 of S. Wang, *A Proposed
Complete Solution to Erdős Problem 536* (33 pages, hosted in the author's
GitHub repository; the file was last changed on 22 July 2026 and is linked
above at the repository's commit of 2 August 2026), and it answers yes the
question "is it true that $f(N)=o(N)$?" of
[[problems/integer_sequences/E0536/_index|Problem 536]].

## Written subject

[Fixed manuscript](https://github.com/ShouqiaoW/erdos/blob/d28713ac8245ca86a686b8c67370a8d19d81b242/536/paper.pdf)

Shouqiao Wang, manuscript of 22 July 2026 at the 2 August revision.
The subject is Theorem 1.1 in `wang.pdf`, pp. 1–33, with all finite
comparisons. The question is density only. The text `wang.py.txt` is
`536/numerical_verifier.py` at the same revision. No execution
evidence was supplied. All necessary finite checks were to be made
independently.

- Proposition 2.2. See Johnston and Yang, arXiv:2204.01980v2,
  pnt.pdf pp. 1–2, Corollary 1.3. Include partial summation and
  the passage to both reciprocal weights. Yamada, arXiv:2312.16090v1,
  bt.pdf p. 1, (1) with C = 2 attributed to Montgomery and Vaughan,
  gives the interval input at modulus one.
- Proposition 2.3. Ellenberg and Gijswijt, arXiv:1605.09223v1,
  cap.pdf pp. 1–3, Theorem 4. Take all coefficients one over the
  field of three elements. For 0 < t < 1 each counted monomial has
  weight at least t to the power 2H/3 in the generating polynomial
  (1 + t + t²) to the power H.
