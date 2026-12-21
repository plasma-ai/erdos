---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j
title: "Theorem J: n - f(n) is unbounded and at most 2 log_2 n + log_2 log_2 n + 1"
desc: |
  States that the gap n - f(n) of Problem 393 is at least k whenever k is at
  least 3 and k! divides n + 1 with quotient 1 or at least k + 1, so that it
  is unbounded, and that it is at most 2 log_2 n + log_2 log_2 n + 1 for all
  large n, so that f(n) = n - O(log n).
created: 2026-12-18T22:31:35Z
updated: 2026-12-21T03:10:22Z
---

***

## Statement

Here $f(n)$ is, for $n\ge2$, the least $m\ge1$ such that $n!$ is a product of
distinct positive integers whose least and greatest differ by $m$ (p. 3, where
the paper writes integers and $n\ge1$), the function of
[[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]].

**Theorem J** (pp. 3--4) bounds the gap $n-f(n)$ from both sides.

(a) *Large gaps occur.* Fix $k\ge3$ and write $n=k!\,r-1$. Then $f(n)\le n-k$
when $r=1$ and when $r\ge k+1$. The paper draws three consequences: the gap is
unbounded; along $n=k!-1$ it is at least $(1+o(1))\log n/\log\log n$; and for
each $k$ the $n$ whose gap is at least $k$ have lower density at least $1/k!$.

(b) *The gap is logarithmic* (p. 4). For all sufficiently large $n$,

$$n-f(n)\le2\log_2n+\log_2\log_2n+1,$$

so $f(n)=n-O(\log n)$. Part (b) also claims $b<n^2/7$ for sufficiently large
$n$ when $n!$ is a product of distinct integers in $[a,b]$ with $b-a\le n-2$.
Read this for products of at least two factors. Without that restriction the
singleton $\{n!\}$ in $[n!,n!]$ contradicts the claim. No supplied Lean target
states the location bound. No threshold for "sufficiently large" is given.

**Proposition 8.4** (p. 15), on which (b) rests. Take integer endpoints
$1\le a\le b$ and suppose $n!$ is the product of a set of integers in $[a,b]$.
Write $d=n-1-(b-a)$ for the saving over the trivial window and $j=b-n$. Then
$j\ge0$, and when $d\ge1$ the product of the $d$ consecutive integers
$j+1,\ldots,j+d$ divides $\binom bn$. For $d\ge0$, let $s_p(d)$ denote its
digit sum in base $p$. The stated bounds are
$d-s_p(d)\le(p-1)\lfloor\log_p b\rfloor$ for every prime $p$ and, at $p=2$,
$n-(b-a)\le\log_2 b+s_2(d)+1$.

The paper states no lower bound for $n-f(n)$ beyond $2$ that holds for all
large $n$, and conjectures (Conjecture 8.8, p. 17) that
$n-f(n)=O(\log n/\log\log n)$, which (a) would make sharp. It reports the
computed values $f(2^r)=2^r-2$ for $r=4$ and $6\le r\le14$ (Proposition 8.10,
p. 17) and conjectures that this holds for every $r\ge6$, so that
$\liminf(n-f(n))=2$ (Conjecture 8.11, p. 17).

**Source.** J. S. Hartley, *Resolving Brocard–Ramanujan and Erdős 393:
factorials near squares and products of nearby integers*, preprint dated 17
December 2026, 23 pp.; Theorem J, pp. 3--4; proof of (a), p. 14; Proposition
8.4, Lemma 8.5 and the proof of (b), p. 15. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|card]]
names the edition read.

**Read status.** Claims checked: the statements of Theorem J and Proposition
8.4 were read clause by clause on the print. The card records how far the
proofs were read and why the results are recorded as stated, not as verified
here.

## Proof pointer

*Part (a)* (p. 14) is elementary and uses no height inequality. Write
$n+1=k!\,r$. If $r=1$, then $\prod_{x=k+1}^{n+1}x=(n+1)!/k!=n!$, a product of
the integers of a window of width $n-k$. If $r\ge k+1$, then $r$ lies in
$[k+1,n+1]$ and is not $n+1$, and removing it from that product leaves
$(n+1)!/(k!\,r)=n!$. For $n=k!-1$, $k=(1+o(1))\log n/\log\log n$. Every
$n\equiv-1\pmod{k!}$ with $n\ge(k+1)!-1$ qualifies, which gives the density.

*Proposition 8.4* (p. 15). A set $S\subseteq[a,b]$ with product $n!$ has
$n!\,(a-1)!$ dividing $b!$, and $b!/(n!\,(a-1)!)=\binom bn\,j!/(j+d)!$. The
product of $d$ consecutive integers is divisible by $d!$, and by Kummer's
theorem $v_p\binom bn$ is at most $\lfloor\log_pb\rfloor$.

*Part (b)* (p. 15). The proof takes a window of at least two factors and
width at most $n-2$. It cites the proof of
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i|Theorem I]]
for $\log b\le\Lambda=e^{11.2}n^{1-c_1}\log n$ when $n$ is large. Lemma 8.5, a
count of the even factors, then gives at least $n/2-O(\Lambda)$ factors, so
$a\le(n!)^{1/t}\le(1+o(1))n^2/e^2$ and $b<n^2/7$. Proposition 8.4 with $p=2$
gives $d-s_2(d)\le\log_2b<2\log_2n-2.8$ for $d=n-1-f(n)$, taken to be at
least $1$. Since $s_2(d)\le\log_2(d+1)$, this gives $d\le4\log_2n$ and then
$s_2(d)\le\log_2(4\log_2n+1)<\log_2\log_2n+2.01$, and the bound follows. The
only use of the height inequality is the exclusion of high windows taken from
Theorem I; the reading notes on that page bear on the exponent $c_1$ used
here.

*Reading note.* The window clause of part (b) on p. 4 admits a product with a
single factor if read literally, and the set $\{n!\}$ in $[n!,n!]$ has
$b=n!$, not below $n^2/7$. The proof on p. 15 assumes at least two factors,
and a single factor cannot witness a value of $f$, so the gap bound is not
affected by this.

*In Lean.* The target `f393_le_of_dvd` of the tree's `Challenge.lean` states
the construction of part (a), and `f393_gap_unbounded` that $n-f(n)$ exceeds
every constant for some $n$; the density and the rate along $n=k!-1$ have no
Lean statement. `f393_gap_upper` states part (b) in a weaker form: for every
$\delta>0$, $n-f(n)\le(2+\delta)\log_2n$ for all large $n$, with no conclusion
about $b$. The paper's Appendix A (p. 22) lists the exact form of (b) and the
bound $b<n^2/7$ as proved on paper only. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/_index|evidence folder]]
holds the Lean tree. In the Linux replay of 2026-12-21 the three targets passed
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt_2|receipt]]).
A graded statement review of 20 December found the two targets for part (a)
faithful, and found `f393_gap_upper` weaker than part (b) as stated, in the
form given above
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_2/grade|grade]]).
On that difference and the one in Proposition 8.3, its verdict on the
Problem 393 targets as a whole is refuted-as-stated.
Its grade required the wording of two places above: the sentence on the location
of the windows, with its restriction to at least two factors and its note that
no target states the location bound, and the statement of Proposition 8.4, with
integer endpoints and digit sums for $d\ge0$. In those places the page differs
from the text that review read, and the second review read the page as it
stands.
A second graded review, to which those two targets were put in their weaker
forms, found all ten faithful, with the verdict refutation-failed
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/grade|grade]]).

## Dependencies

Part (a): none beyond the definition. Part (b):
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i|Theorem I]]
of the paper with what it depends on, Proposition 8.4 and Lemma 8.5 of the
paper, Legendre's formula and Kummer's theorem.

## Bears on

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: with
  the trivial $f(n)\le n-2$, part (b) states with no hypothesis the bound
  $n-O(\log n)\le f(n)\le n-2$ that Tao sketched, and Turturean's write-up
  claims, under the abc conjecture, with the constant $2$ in front of
  $\log_2n$; part (a) shows that $f(n)=n-O(1)$ is false.
- [[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]]: part
  (b) gives
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7|Corollary 8.7]].
