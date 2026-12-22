---
name: problems/integer_sequences/E0488/claims/evidence/verify/whole_claim/report
title: "Problem 488 — Review of the finite counterexample"
desc: |
  Review for Problem 488. The construction uses positive multiples and primes
  strictly below 257.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 488 — Review of the finite counterexample

***

## Subject

The independent mathematical reviewer (GPT-6) examined the frozen text on
2026-12-22 at 00:54 UTC in a fresh context, with no role in constructing it.
The charge was to refute the entire written argument, including the strict
comparison at the specified integers.

The mathematical inputs were frozen on 2026-12-22 at 00:53 UTC. They were

- `wiki/problems/integer_sequences/E0488/_index.md` — Statement,
- `wiki/problems/integer_sequences/E0488/claims/2026_09_05_gessel.md` —
  Claim excerpt,
- the supplied section “Reconstruction of the counting argument”, including
  the grouped prime product. The extract gives no separate repository path
  for this section.

The review uses positive integers and the reconstruction's definition of
smoothness, with all prime factors **strictly below** 257. The mathematical
checks are below. The independent arithmetic check is `check.py` alongside
this report. Run `python3 check.py` there with Python 3.10 or later. The
prime cutoff, expected count, decimal prefix, group endpoints, comparison
bounds and claimed numerator are embedded. No external data are required.

## Independence and reading

The allowed and actual reading was the supplied contract (`verification.md`)
and mathematical extract (`subject.md`) for each of Problems 302 and 488.
Problem 302 plays no part in this argument. I used the frozen text unchanged.
I had no author's working material, earlier verdicts, separate literature,
external searches or communications about the mathematics. The freeze and
locations are those of the extract. I did not inspect the rest of the
named pages or independently check the repository revision.

## Restatement

For a finite nonempty set $A$ of positive integers, write $D(x)$ for the
fraction of the integers $1,\ldots,x$ divisible by at least one member of
$A$. The question requires $D(m)<2D(n)$ for every $m>n\ge\max A$ and
every such set. The claim gives a strict violation.

There exists an integer $0\le k<4096$ with $s_{8k+7}\le3s_{8k}/2$,
where $s_j$ counts smooth integers in $(2^j,2^{j+1}]$ for $j\ge0$.
For any such $k$ put $T=256^k$ and take all smooth integers in
$(T,256T]$ as $A$. Let $Q$ be the product of the odd primes below 257.
Then $n=256T=\max A$ and $m=2TQ>n$ give $D(m)>2D(n)$. Positive integers
already suffice to disprove the universal statement, regardless of any
wider choice of domain that still admits these sets and endpoints.

## Weakest steps and independent verification

1. **The scale exists.** Every block contains its upper endpoint.
   Multiplication by two injects one block into the next, including that
   endpoint. If all 4096 candidate indices failed, each would give
   $s_{8(k+1)}\ge s_{8k+7}>3s_{8k}/2$. Starting with the single element
   $2$ gives $s_{32768}>(3/2)^{4096}>2^{2048}$ since $9/4>2$.
   The last block ends at $2^{32769}$. Its numbers have unique exponent
   vectors on 54 primes, each exponent between 0 and 32769 inclusive.
   There are at most $32770^{54}<2^{16\cdot54}=2^{864}$ such vectors.
   The contradiction uses the transition after $k=4095$ without assuming
   a growth condition at $4096$. At $k=0$ the last block has 128 members
   and the first has one, so the proof cannot simply pick the initial
   scale.

2. **Two counts for the same set.** The power of two $256T$ belongs to
   $A$, so the maximum is attained. A positive multiple $ad\le256T$
   with $a\in A$ has $1\le d<256$. Consequently $ad$ is smooth and
   still exceeds $T$. Conversely every $a$ contributes itself. The eight
   disjoint blocks with indices $8k$ through $8k+7$ therefore give exactly
   the numerator at $n$. Writing $s=s_{8k}$, monotonicity bounds that
   count by $(1+7\cdot3/2)s\le12s$.

   Since $Q\ge3\cdot5\cdot7\cdot11>128$, the proposed $m$ exceeds $n$.
   Each smooth $a\in(T,2T]$ belongs to $A$, and each $u$ between 1 and
   $Q$ coprime to $Q$ yields a counted product $x=au\le m$. To invert
   this map, read the powers of every odd prime below 257 in $x$.
   Their product is precisely the odd part $h$ of $a$. Any candidate
   $a$ must be $2^i h$ for $i\ge0$. Two different candidates have ratio
   at least two in decreasing order, whereas the largest-to-smallest
   ratio of any two elements of $(T,2T]$ is strictly below two.
   The product thus determines $a$, then $u=x/a$. This gives at least
   $s\varphi(Q)$ distinct integers even though $u$ may be even.

3. **Ratio and strictness.** For a prime $p$ not dividing $q$, each
   residue coprime to $q$ has $p$ lifts modulo $pq$. Exactly one is
   divisible by $p$ because the lifts differ by steps of $q$.
   Consequently $\varphi(pq)=(p-1)\varphi(q)$. The exact arithmetic
   below verifies $\varphi(Q)/Q>3/16$. As $s\ge1$ and $T>0$,
   $$
     D(m)\ge\frac{s}{2T}\frac{\varphi(Q)}{Q}
     >\frac{3s}{32T}
     =\frac{2\cdot12s}{256T}\ge2D(n).
   $$
   Both densities use inclusive endpoints. The strict inequality would
   still follow if both count estimates were equalities.

## Strongest attack

Allowing 257 as a smooth prime breaks the distinct-product argument. At
$T=256$, the two pairs $(257,512)$ and $(512,257)$ give the same product,
and both multipliers are coprime to $Q$. This tests the injection itself,
which does not use slow growth. The reconstruction explicitly excludes
257, so the first pair is unavailable. A second collision would use
$(T,2)$ and $(2T,1)$ if the left endpoint were closed. It is open.
These attacks identify exactly why the odd-part recovery and the interval
convention work together. The term “257-smooth” in the excerpt needs the
definition given in the proof.

## Exact arithmetic and reproduction

I regenerated the primes by removing odd multiples of each odd $d$ from
3 through 15, starting at $d^2$ in steps of $2d$. Every odd composite
below 257 has a prime divisor at most 16. The survivors comprise 53 odd
primes, hence 54 primes including 2.

For the direct check I adjoined the survivors in decreasing order, starting
with $(q,h)=(1,1)$ and updating to $(pq,ph-h)$ by the lift count above.
This route uses neither the proposed prime groups nor their decimal lower
bounds. It gives the integer comparisons
$$
  2007Q\le10000\varphi(Q)<2008Q,\qquad 16\varphi(Q)-3Q>0.
$$
In particular the quoted decimal prefix is correct. An incorrect group
boundary or rounding error could spoil the written calculation without
affecting this direct check.

I also recalculated the printed group estimates separately. With $P$ the
product of the primes in a group, $H$ the product of their predecessors
$p-1$ and $b$ the proposed bound in thousandths, the last column is the
exact surplus.

| Last prime | $b$ | $H$ | $P$ | $1000H-bP$ |
| ---: | ---: | ---: | ---: | ---: |
| 17 | 361 | 92160 | 255255 | 12945 |
| 41 | 803 | 479001600 | 595973171 | 435143687 |
| 67 | 893 | 23074571520 | 25828479029 | 9739747103 |
| 97 | 928 | 272328376320 | 293391909323 | 60684468256 |
| 127 | 946 | 1647852595200 | 1741209542339 | 668368147306 |
| 157 | 958 | 8449653888000 | 8811899415119 | 7854248315998 |
| 191 | 966 | 28157731142400 | 29141718033697 | 6831521848698 |
| 227 | 971 | 78506063032320 | 80814592450549 | 35093762836921 |
| 251 | 979 | 755354880000 | 771400770593 | 153525589453 |

There are six primes per group except for the final five. For instance
$3,5,7,11,13,17$ give $P=255255$ and $H=2\cdot4\cdot6\cdot10\cdot12
\cdot16=92160$. The nine positive bounds multiply to
$$
 \frac{199920751623771849605324544}{10^{27}}
 >\frac{187500000000000000000000000}{10^{27}}=\frac3{16}.
$$

The stated command ran successfully. Each comparison raises a nonzero
exit on failure. In separate adverse checks, replacing the direct threshold
$3Q$ by $4Q$, raising the decimal lower endpoint to $2008Q$, changing the
expected prime count to 52, replacing the first endpoint by 19, raising 361
to 362, increasing the printed product numerator by one, or requiring the
group product to exceed $4/16$ each produced exit status 1. The first
group's surplus at 362 is $-242310$. No search for a numerical $k$ or
enumeration of $B$ is assumed.

## Premises and ledger

The consumed ledger rows are empty. No current or pending claim standing,
batch order or external theorem is needed. Only positive integer
divisibility, unique prime factorization, finite counting and the stated
smoothness convention enter. The totient formula is derived above. I did
not consult the external note, so its wording and attribution remain
unchecked. All mathematical steps rest on the supplied reconstruction and
the checks here.

## Checklist

| Item | Finding |
| --- | --- |
| Quantifiers and scope | Verified. One finite nonempty set and one allowed pair disprove the universal inequality. No almost-all upgrade or exceptional set enters. |
| Circularity and termination | Clear. Fixed-length iteration forces existence by contradiction without assuming slow growth, a stopping time or the desired density comparison. |
| Model and convention changes | Clear with the strict prime cutoff. The exponent count is an upper bound by injection, and the products are actual multiples. No relaxation, averaged system or model-class classification is used. |
| Finite and statistical overreach | Clear. The finite contradiction covers the entire claimed range. No inference uses sampling, correlations or heuristics. |
| Uniformity | Verified. The doubling and count estimates hold at every relevant index with the same constants for this fixed prime set. There is no claim uniform in a variable prime cutoff or interchange of limits. |
| Extremal conclusions | Verified. The maximum is attained and the normalized densities themselves satisfy the strict reverse inequality. No optimal factor is claimed. |
| Consequences and composition | Verified. The chosen scale, maximum, two counts, injectivity, positive block size and totient estimate hold simultaneously. The stated violation follows for that same set. |
| Computation | Verified. Integer comparisons cover all 53 odd primes and all nine groups. Failure inputs are given above. No bracket, cap, period or floating-point approximation is involved. |
| Reproduction | Verified. Both arithmetic routes regenerate their inputs and run from the retained check without caches. The proof of existence is mathematical. There was no supplied executable or other rerun claim. |
| Source and verdict fidelity | The supplied mathematical statements and consequences are checked directly. No external source fidelity or prior verifier ruling is assumed. The verdict is written in full. |

## Verdict and limits

**refutation-failed.** The construction answers the printed question
negatively under the explicit smoothness convention. It proves existence
within the stated finite range without locating a particular successful
index. It makes no assertion about the smallest counterexample or the best
possible density ratio.
