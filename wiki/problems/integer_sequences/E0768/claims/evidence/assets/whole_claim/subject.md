# Problem 768

Frozen 2026-12-22 04:22:45 UTC. The subject is the complete written
proof of Theorem 1.1 in version 2 and its application to the question.
No native L-claims are consumed. Formalizations are outside scope.

## wiki/problems/integer_sequences/E0768/_index.md

**Statement.** Let $A\subset\mathbb{N}$ be the set of $n$ such that for every
prime $p\mid n$ there exists some $d\mid n$ with $d>1$ such that $d\equiv
1\pmod{p}$. Is it true that there exists some constant $c>0$ such that for all
large $N$

$$
\frac{\lvert A\cap [1,N]\rvert}{N}=\exp(-(c+o(1))\sqrt{\log N}\log\log N).
$$

## wiki/problems/integer_sequences/E0768/claims/2026_06_23_li.md

**Claim.** Let $A(x)$ count the integers $n\le x$ such that every prime
$p\mid n$ has a divisor $d>1$ of $n$ with $d\equiv1\pmod p$, the set $A$ of
[[problems/integer_sequences/E0768/_index|Problem 768]]. Eric Li's preprint
*A Resolution of Erdős Problem 768: the Sylow Divisor Condition*
(arXiv:2606.24872, version 1 of 23 June 2026, version 2 of 13 July 2026)
states as its Theorem 1.1 that the limit

$$
\lim_{x\to\infty}\frac{\log\bigl(x/A(x)\bigr)}{\sqrt{\log x}\,\log\log x}
$$

exists and equals $1/(2\sqrt{\log2})$. That is the asymptotic Erdős asked
for, with the constant identified: $A(x)/x=\exp(-(c+o(1))\sqrt{\log x}\log\log x)$
holds with $c=1/(2\sqrt{\log2})$, so the claim answers the question yes.

## Written proof and premises

The short file names below identify the prints the readers received.
The links give the corresponding editions.

- `li.pdf` was an extract of Eric Li, *A Resolution of Erdős Problem
  768: the Sylow Divisor Condition*,
  [arXiv:2606.24872v2](https://arxiv.org/pdf/2606.24872v2),
  13 July 2026. It included Theorem 1.1, the outline, §§2–8 through
  Remark 8.4 and references. Pages 4–19 were complete. Pages 1–3 and
  20 were excerpts omitting the abstract, process and formalization
  discussions, footnote and acknowledgments.
- `johnston-yang.pdf` was pp. 1–2 of Johnston and Yang,
  [arXiv:2204.01980v2](https://arxiv.org/pdf/2204.01980v2).
  Corollary 1.3, (1.6), gives an explicit prime-counting estimate
  for Lemma 2.7, including the shortest intervals used there.
- `bombieri-davenport.pdf` was the title sheet and p. 223 of
  [Bombieri and Davenport](https://www.numdam.org/item/ASNSP_1969_3_23_2_223_0.pdf)
  (1969), Li [1]. Equations (1)–(3) concern the additive large sieve.
  The review derives the primitive-character form of Theorem 2.6.
- `sieve.pdf` was a statement excerpt from OpenAI, *Weighted Dilation
  Graphs, Smooth Shifted Primes and Totient Fibers*, 24 September 2026,
  p. 6, Theorem 2.3. The interval version of the character inequality
  was supplied for comparison. The review index links the source card.

The outside theorems were supplied at statement depth.
