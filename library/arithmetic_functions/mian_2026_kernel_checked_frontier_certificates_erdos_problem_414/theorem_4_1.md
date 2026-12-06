---
name: arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414/theorem_4_1
title: "Theorem 4.1 (p. 4): any two positive integers below 10^8 have a common iterate under n + tau(n)"
desc: |
  For N = 10^5, 10^6, 10^7 and 10^8, any two positive integers below N have a
  common iterate under n + tau(n); the paper says its authors' Lean checks the
  certificates in the kernel.
created: 2026-12-05T22:05:47Z
updated: 2026-12-05T22:12:25Z
---

***

## Statement

Let $\tau(n)$ be the number of divisors of $n$, let $h(n)=n+\tau(n)$, and let
$h^{[i]}$ be the $i$-th iterate of $h$, with $h^{[0]}$ the identity. Write
$a\sim b$ when $h^{[i]}(a)=h^{[j]}(b)$ for some $i,j\ge0$.

**Theorem 4.1** (p. 4). For each $N\in\{10^5,10^6,10^7,10^8\}$ and all
integers $a,b$ with $0<a,b<N$, $a\sim b$.

The case $N=10^8$ contains the others. Equal iterates with $i,j\ge0$ give
equal iterates with $i,j\ge1$ by one more step of $h$, so the theorem answers
the problem's question, in its indexing from $h_1$, for every pair of
starting values below $10^8$. Table 2 (p. 4) gives the certificate at
$N=10^8$: the window width $W=\lceil2\sqrt N\rceil=20000$, $24530$ orbit
points at or above $N$, $13$ crossing points and the target $100180126$, so
$44530$ entries in all.

**Source.** Ibrahim Mian and Shayaan Siddique, arXiv:2609.22298v1, as
identified on the
[[arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414/_index|source card]];
statement p. 4; the certificate and its soundness, Theorem 3.1, in Section
3, pp. 3--4; the sizes in Table 2, p. 4.

**Read status.** Claims checked: the theorem and Theorem 3.1 were read clause
by clause in v1, and the proofs of Theorem 3.1 and of Lemmas 2.1--2.3 step by
step. The certificates were not checked here: neither the authors' Lean nor
the collection's formalization recorded on the source card was built or
replayed, and nothing here is independently reviewed.

## Proof pointer

The proof is Theorem 3.1 (p. 3) applied to one certificate for each $N$. Fix
$N$ and $W$ with $4N\le W^2$ and $W<N$. By Lemma 2.3,
$\tau(m)\le2\lfloor\sqrt m\rfloor<W$ for every $m<N$, so the orbit of a
positive $a<N$ rises by steps smaller than $W$ and has a point in the window
$[N-W,N)$. The certificate lists $\tau(m)$ for each $m$ in the window, then
$\tau(x)$ for the orbit points $x\ge N$ in increasing order, and a target
$t$. Its replay keeps a sorted list of pending points at or above $N$: each
window element $m$ with $h(m)\ge N$ adds $h(m)$ to the list, and each listed
$x$ must be the smallest pending point, which is replaced by $h(x)$; the
replay passes when the window has exactly $W$ entries and only $t$ remains.
Induction backward along the replay shows that every point ever pending,
then every window element, then every positive $a<N$ coalesces with $t$, and
Lemma 2.1, that coalescence is an equivalence relation, gives $a\sim b$. The
paper says that each $\tau$ value is proved from a factorization into prime
powers and that the kernel evaluates the replay (`decide +kernel`), so that
a wrong entry would make the proof fail.

## Dependencies

Theorem 3.1 (p. 3), the soundness of the window certificate; Lemma 2.3
(p. 3), the bound on $\tau$ that makes the window wide enough; Lemma 2.1
(p. 2); and the certificate data, which the paper places in the authors'
repository and the collection's formalization holds in its Lean files.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0414/_index|Problem 414]]: the
  question answered yes for every pair of starting values below $10^8$, a
  finite range that leaves the problem open; recorded on
  [[../wiki/problems/arithmetic_functions/E0414/claims/2026_09_14_mian_siddique|Mian and Siddique's claim page]].
