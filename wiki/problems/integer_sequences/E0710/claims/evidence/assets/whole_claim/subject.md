# Problem 710

Frozen 2026-12-22 05:02:08 UTC. No native L-claim is consumed.

## wiki/problems/integer_sequences/E0710/_index.md

**Statement.** Let $f(n)$ be minimal such that in $(n,n+f(n))$ there exist
distinct integers $a_1,\ldots,a_n$ such that $k\mid a_k$ for all $1\leq k\leq
n$. Obtain an asymptotic formula for $f(n)$.

**Formulation.** The erdosproblems.com wording, accessed 2026-09-18 (the page
carries no last-edited date). The interval is the open interval $(n,n+f(n))$,
the convention of Erdős's 1992 paper ($f(n;m)$ is the least integer such that
$(m,m+f(n;m))$ holds the system, and $f(n)=f(n;n)$; printed p. 36) and of OEIS
A390246. Erdős and Pomerance (1980) define $f(n)$ as the least integer such that
$(n,f(n)]$ holds the system and $f(n,m)$ as the least $L$ such that $(m,m+L]$
does, so that $f(n)=n+f(n,n)$ (printed p. 147); erdosproblems.com's $f(n)$ is
their $f(n,n)+1$.

## wiki/problems/integer_sequences/E0710/claims/2026_09_23_turturean.md

**Claim.** Submitted to the proof-claim tab of
[[problems/integer_sequences/E0710/_index|Problem 710]] on 2026-09-23 (04:23
UTC) by David Turturean as a full proof claim: in the erdosproblems.com
convention, with $f(n)$ the least $h$ such that $(n,n+h)$ contains distinct
integers $a_1,\ldots,a_n$ with $i\mid a_i$ for every $i\le n$,

$$
f(n)\sim\frac{\sqrt2}{e}\,n\sqrt{\log n}.
$$

## Written proof

W. Howe, G. Huffman, J. Kohlmeyer and L. Kruer,
[Hexagon 2611.00754v1](https://hexagonmath.org/pdf/2611.00754v1),
dated 2 November 2026. `howe-et-al.pdf` gives Theorem 1.1 and the
argument through the end of §10, pp. 1–10. The subject is the full
asymptotic formula in the open-interval convention. The claim excerpt
identifies Turturean's statement. The proof under consideration is
Howe and coauthors' written argument.

## External premises

- P. Hall, [On representatives of subsets](https://doi.org/10.1112/jlms/s1-10.37.26),
  1935, `hall.pdf`, pp. 26–27. Theorem 1 gives a system of distinct
  representatives for a finite family if every subfamily of $k$ sets
  has at least $k$ elements in its union. Applied to the sets of
  allowable multiples in Lemma 2.2.
- The prime number theorem in §§5 and 9. In particular
  $\vartheta(x)=\sum_{p\le x}\log p\sim x$. D. R. Johnston and A. Yang,
  [arXiv:2204.01980v2](https://arxiv.org/abs/2204.01980v2),
  20 April 2022, `johnston-yang.pdf`, pp. 1–2, give the conventions
  and estimates for $\vartheta$, $\pi$ and $\psi$.
