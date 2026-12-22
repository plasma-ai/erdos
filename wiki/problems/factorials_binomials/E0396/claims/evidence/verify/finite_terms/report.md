---
name: problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/report
title: "Problem 396. Independent review of six finite contributions"
desc: |
  Independent review of Problem 396 on 22 December 2026. Refutation-failed
  for the minima through index 7 and the witnesses at indices 8 through 16.
created: 2026-12-22T06:44:10Z
updated: 2026-12-22T06:44:10Z
---

# Problem 396. Independent review of six finite contributions

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh
context, separate from authorship, collaboration and grading. Frozen
2026-12-22 06:24:25 UTC. Examined 2026-12-22 UTC, with the concluding
identity check timed below. I was asked to find a counterexample, proof
gap or computation failure in each of six specified results.

**Subject.** Paths below are relative to
`wiki/problems/factorials_binomials/E0396/`. I used the Statement in
`_index.md` and the Claim excerpts in the following files, restricted
to the indicated mathematics.

| Section | File | Result under review |
|---|---|---|
| I | `claims/2024_07_29_stephan.md` | least for 1–4 |
| II | `claims/2024_08_01_wu.md` | least for 5 |
| III | `claims/2025_02_25_alekseyev.md` | least for 6–7 |
| IV | `claims/2026_03_18_kesarwani.md` | witnesses for 8–11 and 15 |
| V | `claims/2026_03_23_dehorty.md` | witnesses for 12, 13 and 16 |
| VI | `claims/2026_04_03_dehorty_kesarwani.md` | witness for 14 |

The proposed common proof and executable inputs are
`claims/evidence/assets/finite_terms/derivation.md` and
`claims/evidence/assets/finite_terms/check.py`. The independent
derivations, two programs and rerun commands are in this report,
`claims/evidence/verify/finite_terms/report.md`. Only the frozen
checker, the inputs printed here, standard Python and a C99 compiler
are required to reproduce the arithmetic.

**Convention.** For integers $k\ge1$ and $n\ge0$, write
$P_k(n)=\prod_{i=0}^k(n-i)$ and $C(n)=\binom{2n}{n}$.
A witness means $P_k(n)\mid C(n)$ in the integers. Least means least
$n$ for that fixed $k$. The positive $C(n)$ rules out the zero product
at every $0\le n\le k$, including $n=0$. Starting with positive
integers instead gives the same answers. The first coordinate here is
the problem index, the second the upper endpoint.

**Independence.** Allowed and actually read the frozen extraction
(subject, data and scope), the full supplied repository-root `docs/verification.md`,
the proof and the checker. I used no other research context, changing
repository, network, link targets, prior verdicts, source programs or
external computation records. No excluded communication or search
exposure occurred. The supplied proof and code matched the freeze
digests and were unchanged. I compared the six excerpts directly with
the proof table, checker constants and printed pairs. The two programs
below were written for this review. The Python program treats the
fresh checker output as untrusted proposed factors. The C program
reads nothing from the checker.

## Common deductions and attempted failure modes

### From divisibility to exact tests

For each prime $p$, count the factors of $p$ in $m!$ by writing
$v_p(j)=\sum_{a\ge1}1_{p^a\mid j}$ for positive $j$ and summing over
$j\le m$. This gives $\sum_{a\ge1}\lfloor m/p^a\rfloor$ since the
counts vanish for $p^a>m$. Subtracting twice the count for $n!$ from
the count for $(2n)!$ gives precisely `middle`, including equality at
$p^a=2n$. Unique factorization requires the **sum** of all block
multiplicities at each prime, with no test needed at primes outside
the product.

The prime table is complete. Its square-starting strikes reach each
composite through its least prime divisor and never strike primes.
After removing all smaller factors, a residual below the next trial
square is 1 or prime. Equality still gets tested. If the table runs
out, its last prime is odd and all larger odd candidates are tried in
order as long as their square fits the shrinking residual. A composite
candidate has a smaller prime factor already removed. The residual
test at the last table square cannot conceal an untested composite
since the least possible remaining factor exceeds the last prime.
A reconstructed product alone could hide composite keys. I checked
the primality of every proposed key separately.

For an independent witness test I built the whole product downward,
required distinct increasing prime keys by division through their
square roots, and divided the product out completely at each key.
The final quotient has to be one. Missing, repeated, composite or
miscounted factors cannot satisfy these conditions. For availability
I added $n+n$ in base $p$, propagating the carry. At boundary $j$,
a carry crosses exactly when $2(n\bmod p^j)\ge p^j$. This equals
the difference of the two floor terms for that power. The last
outgoing carry is counted and no further one can occur. This is a
reverse check on the factorization with an independent digit
calculation. It does not trust the trial table, odd continuation,
factor grouping, floor loop or printed exponents.

### Is the forward exclusion sound?

For $n\le N$, a prime $p>\max(2k,\lfloor\sqrt{2N}\rfloor)$ dividing
$n-i$ forces units digit $i$ in base $p$. Doubling it gives no carry.
There is no higher carry since $2n<p^2$. Thus the product requires a
prime absent from $C(n)$. A prime equal to the cutoff must be retained. At $k=1$,
$n=2$ the necessary prime 2 is on the boundary and is retained.

For endpoints $f,\ldots,l$ the array starts at $L=f-k$ and has
$l-f+k+1$ bytes. A strike starts at $(-L)\bmod p$ and the stride
length is exactly $\lfloor(l-L-\text{start})/p\rfloor+1$, including
zero for an empty strike. This covers table primes above the cutoff.
For $p>S=2000000$ a multiple $jp$ in range forces
$1\le j\le\lfloor l/(S+1)\rfloor$. Intersecting with $[L,l]$ gives
$a=\max(S+1,\lceil L/j\rceil)$ through $b=\lfloor l/j\rfloor$ for
$p$. Here $\sqrt b\le\sqrt{101130029}<10057$, well below $a$
and within the table. All composites and no primes in that interval
are struck. The stride from $aj-L$ to the last admissible slot has
$b-a+1$ bytes. The two little-endian integers have equal byte widths
on conversion back, so OR preserves prior flags and leading or
trailing zero slots. Every marked position really has a forbidden
factor. Missing a mark would only cost extra work.

The last legal start is $l-f$. A zero window at start $s$ therefore
means exactly the candidate $f+s$, including both ends of every chunk.
The next search starts at $s+1$, and the next chunk takes its own
left overlap. No nonoverlap assumption or discarded tail is needed.
The successful minimum branch tests for equality with $N$ and raises
on an earlier hit. Empty success sets also raise.

### Independent exhaustion without exclusions

For $n>k$ the quotient in question is
$F=(2n)!(n-k-1)!/(n!)^3$. If $s_p(m)$ is the base-$p$ digit sum,
expanding the factorial count by digits gives
$(p-1)v_p(m!)=m-s_p(m)$, since the digit at place $j$ contributes
its value times $(p^j-1)/(p-1)$ to the count. Consequently

$$
(p-1)v_p(F)=3s_p(n)-s_p(2n)-s_p(n-k-1)-(k+1).
$$

A negative value disproves divisibility. Conversely a reduced
denominator of $F=C(n)/P_k(n)$ could contain only primes dividing
$P_k(n)$, so testing all of them suffices. The sign and $k+1$
include the lower endpoint, even when $(n-k-1)! = 0!$.

I scanned **every** $n=N,N-1,\ldots,k+1$, continuing past hits.
The C code looks up least prime factors of odd integers, treating 2
directly. An odd composite is first reached by the odd multiples of
its least factor from that factor's square. An unmarked odd number
above one is prime. Repeated division lists the support of each
block term. A repeated test of the same prime is harmless because
each test concerns the whole quotient. This route does not use the
large-prime lemma, masks, strides, chunk boundaries, overlapping
substring search, accumulated trial exponents or first-hit stopping.
A separate diagnostic counts surviving windows in reverse by testing
the largest prime factor of each integer. That diagnostic does not
select any candidates for the divisibility test.

The C run used 32-bit unsigned arithmetic. All inputs are below
$2^{27}$, $2n<2^{28}$, and $s_p(m)\le m$. Thus the displayed sums
fit. In `individually`, $e(p-1)\le p^e-1\le x-1$ for
$p^e\mid x$. The sieve indices and increments stay below
$101130029+20120$, every stored small divisor fits 16 bits,
and fewer than 27 prime factors can occur in one term. The loop
bounds exclude zero terms and the last decrement from 1 reaches 0
without wraparound. Python uses exact integers throughout.

## Checklist (b) for each section

Each column gives the individual verdicts for that section, including
the named patterns. **Y** means the indicated check succeeded. **NA**
means inapplicable for the stated reason. The case-specific attacks
and evidence below form part of each column.

| Check and basis | I | II | III | IV | V | VI |
|---|---|---|---|---|---|---|
| Quantifiers, endpoints and exceptions checked at the stated indices | Y | Y | Y | Y | Y | Y |
| Almost-all upgrade, dropped exceptional set, density or limit claim absent | NA | NA | NA | NA | NA | NA |
| Circularity absent. Proposed numbers are test inputs, never accepted premises | Y | Y | Y | Y | Y | Y |
| Induction assuming termination absent. All searches are finite or shrink positive integers | NA | NA | NA | NA | NA | NA |
| Model and convention transfer by exact integer equivalences above | Y | Y | Y | Y | Y | Y |
| Relaxed or averaged convergence and axiom or certificate class transport absent | NA | NA | NA | NA | NA | NA |
| Statistical inference, heuristic averages and independent-sample assumptions absent | NA | NA | NA | NA | NA | NA |
| Finite coverage confined to the tested indices and stated conclusion | Y | Y | Y | Y | Y | Y |
| Uniformity over infinite families, asymptotic errors and limit exchanges absent | NA | NA | NA | NA | NA | NA |
| Attainment at the stated integer checked | Y | Y | Y | Y | Y | Y |
| Least endpoint in original units checked. Outside the last three extractions | Y | Y | Y | NA | NA | NA |
| Consequences, including the requested existence, follow row by row | Y | Y | Y | Y | Y | Y |
| All inventory hypotheses supplied by explicit finite inputs and proved ranges | Y | Y | Y | Y | Y | Y |
| Composition supplies every consumed clause without a source proof premise | Y | Y | Y | Y | Y | Y |
| Exact arithmetic, range, coverage and nonzero exits tested | Y | Y | Y | Y | Y | Y |
| Brackets, periodic windows and capped numerical approximations absent | NA | NA | NA | NA | NA | NA |
| Reproduction claims checked by fresh runs with retained inputs | Y | Y | Y | Y | Y | Y |
| Real failing inputs for every computational route below | Y | Y | Y | Y | Y | Y |
| No cached summaries used by any decisive run | Y | Y | Y | Y | Y | Y |
| Source fidelity for mathematical pairs, indexing and scope against the extraction | Y | Y | Y | Y | Y | Y |
| Prior verifier quotations absent. Bibliographic checking excluded | NA | NA | NA | NA | NA | NA |
| Verdict words written in full and restricted to the assigned result | Y | Y | Y | Y | Y | Y |

## Premise boundary for (e)

I traced the proof, code, conclusion and application through the
six supplied statements. The problem statement defines the target,
and the six claims give candidates to test. No claim supplies any
other claim's premise. No native ledger rows, prior certificates,
schedules, pending results, nonstandard external theorems or
conditional hypotheses are used. At verdict this leaves an empty
standing check in every section. The order I through VI is acyclic
and any permutation works. The elementary arithmetic used is unique
factorization, integer division, factorial identities and the
deductions above.

OEIS A375077, revision 70, data fields S/T/U and the cited Table 4,
p. 593, are unread externally. I checked numerical correspondence
within the extraction, including the reversal of the two variables
as specified there. No source search, source proof, attribution,
priority, external publication date, extension history or independent
confirmation of the bibliographic descriptions is asserted. No
mathematical implication depends on those descriptions. No claim
about $k=0$, arbitrary $k$, or formal verification follows.

## I. Indices 1 through 4

**(a) Restatement.** For each $(k,N)$ in
$(1,2),(2,2480),(3,8178),(4,45153)$, the product divides at $N$
and fails at every nonnegative integer $n<N$ for that $k$.

**(b) Checklist.** Column I applies. I included the zero-product
boundary, the first positive block, overlapping candidate windows and
all four right endpoints. The separate test at $(1,210)$ checks
existence only.

**(c) Weakest steps.** At $k=1$, $2\mid6$ settles the first possible
endpoint. At 2480 the factors 2480 and 2478 together require five
twos. Doubling 2480 in binary carries five times
($2480=2048+256+128+32+16$). At 8178 and 45153 the largest factors
109 and 277 occur at offsets 3 and 2. The respective quotients
75 and 163 double past the base, giving the required carry despite
no units carry. The full prime checks and the reverse enumeration
then leave one hit per interval.

**(d) Strongest attack.** I shifted the endpoint down by one.
At 2479 the prime 2477 fails, at 8177 the prime 61 fails, and at
45152 the block needs eight twos against five carries. I also
substituted a genuine later hit, 210, as a proposed first hit.
Both searches rejected that claim. The forward run cannot infer
minimality from a positive witness alone.

**(e) Dependencies.** Empty under the premise boundary above. The
supplementary 210 and source descriptions supply no lower bound.

**Verdict.** **refutation-failed** for the four minima. The
supplementary divisibility at 210 also holds.

## II. Index 5

**(a) Restatement.** The least nonnegative $n$ for which the six
factors from $n-5$ to $n$ divide $C(n)$ as a product is 3648841.

**(b) Checklist.** Column II applies. The search crosses the table
limit. Both the table and the interval sieve matter to its reported
survivor count.

**(c) Weakest steps.** At the proposed endpoint,
$3648841=1427\cdot2557+2$. In base 2557 the low digit doubles
without carry and the high digit gives one. Only one block term
is a multiple, with valuation one. I checked all 19 keys. For the
non-table interval only multiplier 1 is possible since
$3648841<2(2000001)$. The reverse run found no hit among the
3648835 smaller positive blocks.

**(d) Strongest attack.** A false strike beyond the table could
erase a smaller solution. The scan without strikes obtained the
same minimum and its separate largest-factor count gave 19759
eligible windows. At 3648840 the added lower term is
$3648835=115\cdot31729$. The low digit 5 and quotient 115 both
double below 31729. That earlier endpoint fails.

**(e) Dependencies.** Empty. Neither preceding minima nor a source
search bound enters the six-factor proof.

**Verdict.** **refutation-failed** for the minimum at index 5.

## III. Indices 6 and 7

**(a) Restatement.** For $k=6$ the first nonnegative endpoint with
$P_k(n)\mid C(n)$ is 7979090. For $k=7$ it is 101130029.

**(b) Checklist.** Column III applies. Both intervals cross a chunk
boundary. The reverse scan rejects 7979083 and 101130021 smaller
positive blocks respectively.

**(c) Weakest steps.** The first endpoint of a new chunk retains
exactly its $k$ preceding factors. The independent full scan has
no seams and counted 21513 and 96242 eligible windows separately.
At the two hits the decompositions
$7979090=2036\cdot3919+6$ and
$101130029=7181\cdot14083+6$ give one carry apiece in the indicated
large bases. The complete product tests cover 22 and 27 distinct
primes.

**(d) Strongest attack.** I looked for false positives where every
factor individually divides but the product does not. For $k=7$,
$n=58068877$ passes every individual test. The terms 58068875
and 58068870 supply respectively three factors of 5 and one more.
Doubling $n$ in base 5 gives just three carries. The frozen checker
rejects the product as required. The immediate predecessors of the
proposed minima fail at 1139869 and 11236669 respectively, each
with one required and none available.

**(e) Dependencies.** Empty. Neither result assumes the other, even
though dropping a factor at one fixed endpoint preserves divisibility.

**Verdict.** **refutation-failed** for both minima.

## IV. Indices 8 through 11 and 15

**(a) Restatement.** Each of
$(8,339949252),(9,1019547844),(10,17609764994),
(11,1070858041585),(15,2394789405254721)$ satisfies
$P_k(n)\mid C(n)$. There is no lower-bound verdict.

**(b) Checklist.** Column IV applies to all five pairs, including
the nonconsecutive index 15. The first three have no spare twos.

**(c) Weakest steps.** At 8, 9 and 10 the block requires 12, 12
and 15 twos. These equal the binary digit sums of their endpoints,
which equal the carry counts since doubling a binary digit gives
a carry precisely at a one. At 11 the entry at offset 7 is
$801918\cdot1335371$ and doubling 801918 supplies the sole carry
at 1335371. At 15 the entry at offset 11 equals
$10\cdot4437427\cdot53967973$. Both odd primes exceed the table,
so one must split the residual. Independent primality tests and
complete division confirm both factors.

**(d) Strongest attack.** A composite residual could preserve the
product while invalidating the exponent calculation. The independent
check rejects composite keys, and all 61 keys at index 15 are prime.
The endpoints one smaller fail, in row order, at 339949243, 9995567,
4079, 1824289679 and 390135371. These single failures cannot prove
any minimum.

**(e) Dependencies.** Empty. No search record or inferred minima at
intervening indices enter.

**Verdict.** **refutation-failed** for these five witnesses only.

## V. Indices 12, 13 and 16

**(a) Restatement.** The products at $(12,5048891644646)$,
$(13,18253129921842)$ and $(16,20021368432952099)$ each divide
the respective central binomial coefficient. Earlier endpoints are
outside the claim tested.

**(b) Checklist.** Column V applies. The 17-term product uses an
endpoint exceeding $2^{53}$. Decimal parsing and all witness
arithmetic remained integral.

**(c) Weakest steps.** At index 12 the lowest term is
$2\cdot801019\cdot3151543$. At 13 the second term is
$3144157\cdot5805413$, requiring a split beyond the table.
At 16 the remainder of $n$ modulo $167^2$ is 15, so the term
$n-15$ requires at least two factors of 167. The product check gives
exactly two, against five carries. Also
$n=116614853\cdot171687979+12$, yielding just one carry at the
largest prime.

**(d) Strongest attack.** An omitted low endpoint or a rounded
large integer changes the required prime support. I multiplied all
13, 14 and 17 factors explicitly, checked the exact printed integers
and removed all 47, 48 and 74 distinct keys. No remainder survived.
The preceding integers fail at 5048891644633, 84239 and 39679
respectively.

**(e) Dependencies.** Empty. The other cards provide neither inputs
nor bounds for these three products.

**Verdict.** **refutation-failed** for the three witnesses only.

## VI. Index 14

**(a) Restatement.** For $n=359503904702190$, $P_{14}(n)$ divides
$C(n)$. This tests one 15-term block.

**(b) Checklist.** Column VI applies. The witness test has no
exhaustive-search component.

**(c) Weakest steps.** The offsets divisible by 3 in the sense
$3\mid n-i$ are $0,3,6,9,12$. Their valuations are $1,2,1,1,6$.
The sum 11 has just one spare unit. Carries cross digit boundaries
$9,10,11,12,14,16,20,23,24,28,30,31$, numbering the units
boundary 1. Also $n-2=4\cdot3959303\cdot22699949$ requires a
split beyond the table. Complete division verified 56 keys.

**(d) Strongest attack.** The product still reconstructs if
$2^{16}$ is relabeled $4^8$. I tried that substitution, omitted the
last prime, and inflated availability at 2. The independent check
rejected all three. On the actual preceding endpoint, 325217 is
required once and unavailable.

**(e) Dependencies.** Empty. No neighboring witness or external
search report supplies a factor or availability bound.

**Verdict.** **refutation-failed** for this witness only.

## Reruns and results

The following commands use absolute paths. Set `D` to the directory
containing the frozen `check.py`, `R` to this report, and `W` to an
empty writable scratch directory. I used standard Python 3.14.7
and Apple Clang 21.0.0. The two fenced programs below are the entire
independent code. The C executable is a disposable build product.
The first four positive programs must exit 0. Every invocation in
the two negative loops must exit 1.

```sh
extract_program() {
    nice -n 19 /usr/bin/awk -v lang="$1" '
        $0 == "```" lang {printing=1; next}
        printing && $0 == "```" {exit}
        printing {print}
    ' "$R"
}
nice -n 19 python3 "$D/check.py"
nice -n 19 python3 "$D/check.py" minimal
extract_program c | TMPDIR="$W" nice -n 19 /usr/bin/cc -std=c99 -O3 -Wall -Wextra -fno-modules -x c -o "$W/review-run" -
nice -n 19 "$W/review-run"
extract_program python | nice -n 19 python3 - "$D/check.py"
for mode in low high valid-later; do
    nice -n 19 "$W/review-run" "$mode"
    echo "$mode $?"
done
for mode in omit inflate merge; do
    extract_program python | nice -n 19 python3 - "$D/check.py" "$mode"
    echo "$mode $?"
done
```

The default frozen run completed all
$\sum_{k=1}^{16}(150-k)=2264$ direct comparisons with
`math.comb` and the product, and printed all 17 factor lists.
The second run printed seven minima. Here is the C output in order
$k$, hits, least endpoint, rejected positive blocks, a deficient
prime at $N-1$ (0 if outside), independently counted survivors,
and the first individual-factor trap found descending (0 if none).
The third and sixth columns reproduce both numerical fields of the
frozen minimum lines for each index.

```text
1 1 2 0 0 1 0
2 1 2480 2477 2477 271 0
3 1 8178 8174 61 423 0
4 1 45153 45148 2 942 0
5 1 3648841 3648835 31729 19759 0
6 1 7979090 7979083 1139869 21513 0
7 1 101130029 101130021 11236669 96242 58068877
```

The independent Python output below reports $k,n$, distinct prime
count, number with zero surplus, greatest such prime, neighboring
endpoint $m$, an obstructing prime there, required and available
exponents at that prime. The relevant prime for a neighboring
failure either belongs to the verified support or divides the one
new term. Trial division of that term removes all smaller prime
factors before reporting a divisor or final prime residual.

```text
1 2 1 1 2 3 3 1 0
2 2480 8 6 67 2479 2477 1 0
3 8178 11 7 109 8177 61 1 0
4 45153 14 9 277 45152 2 8 5
5 3648841 19 10 2557 3648840 31729 1 0
6 7979090 22 14 3919 7979089 1139869 1 0
7 101130029 27 14 14083 101130028 11236669 1 0
8 339949252 28 17 25643 339949251 339949243 1 0
9 1019547844 33 17 42979 1019547843 9995567 1 0
10 17609764994 39 18 152909 17609764993 4079 1 0
11 1070858041585 45 22 1335371 1070858041584 1824289679 1 0
12 5048891644646 47 24 3151543 5048891644645 5048891644633 1 0
13 18253129921842 48 25 5805413 18253129921841 84239 1 0
14 359503904702190 56 24 22699949 359503904702189 325217 1 0
15 2394789405254721 61 28 55992527 2394789405254720 390135371 1 0
16 20021368432952099 74 33 171687979 20021368432952098 39679 1 0
1 210 6 4 19 209 13 1 0
trap 58068877 carries in base five 3
```

**Rejection controls.** Inside the Python run, fresh subprocesses
ran the unmodified default generator before calling the indicated
function. Each reported status 1 with the expected error. For the
17 neighboring endpoints above and the trap, `witness` gave
`ArithmeticError` with the exact pair. At $(7,7)$ it gave
`ValueError` for zero. `minimum` reported missing solution at
$(2,2479)$, earlier solution at $(2,2481)$ and $(1,210)$, and
out-of-domain at $(7,2000000000000)$. The C negative runs returned
1 with respectively zero hits, first hit 2480 below 2481, and two
hits with least 2 through 210. The separate Python mutations at
index 14 returned 1 with residual 22699949, exponent mismatch at 2
and failed primality at 4 respectively. These changes affect only
the test process. The frozen sources were never edited.

### Independent exhaustive scan

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static unsigned N[] = {0, 2, 2480, 8178, 45153, 3648841, 7979090, 101130029};
static unsigned short *spf;

static unsigned digits(unsigned v, unsigned p) {
    unsigned s = 0;
    while (v) {
        s += v % p;
        v /= p;
    }
    return s;
}

static unsigned deficit(unsigned n, unsigned k) {
    for (unsigned x = n; x >= n-k; --x) {
        unsigned primes[32], count = 0;
        for (unsigned y = x; y > 1; ) {
            unsigned p = y % 2 ? spf[y/2] : 2;
            if (!p) p = y;
            if (!count || primes[count-1] != p) primes[count++] = p;
            y /= p;
        }
        while (count) {
            unsigned p = primes[--count];
            if (3*digits(n,p) < k+1+digits(2*n,p)+digits(n-k-1,p))
                return p;
        }
    }
    return 0;
}

static unsigned survivors(unsigned bound, unsigned k) {
    unsigned run = 0, count = 0;
    for (unsigned x = bound; x; --x) {
        unsigned p = 1;
        for (unsigned y = x; y > 1; ) {
            p = y % 2 ? spf[y/2] : 2;
            if (!p) p = y;
            y /= p;
        }
        if (p > 2*k && p > 2*bound/p) run = 0;
        else ++run;
        if (run > k) ++count;
    }
    return count;
}

static int individually(unsigned n, unsigned k) {
    for (unsigned x = n; x >= n-k; --x)
        for (unsigned y = x; y > 1; ) {
            unsigned p = y % 2 ? spf[y/2] : 2;
            if (!p) p = y;
            unsigned e = 0;
            while (y%p == 0) {
                y /= p;
                ++e;
            }
            if (2*digits(n,p) < digits(2*n,p) + e*(p-1)) return 0;
        }
    return 1;
}

int main(int argc, char **argv) {
    if (argc == 2 && !strcmp(argv[1],"low")) N[2] = 2479;
    else if (argc == 2 && !strcmp(argv[1],"high")) N[2] = 2481;
    else if (argc == 2 && !strcmp(argv[1],"valid-later")) N[1] = 210;
    else if (argc != 1) return 2;
    unsigned M = N[7];
    spf = calloc(M/2+1, sizeof *spf);
    if (!spf) return 3;
    for (unsigned d = 3; d*d <= M; d += 2)
        if (!spf[d/2])
            for (unsigned x = d*d; x <= M; x += 2*d)
                if (!spf[x/2]) spf[x/2] = d;
    for (unsigned k = 1; k <= 7; ++k) {
        unsigned hits = 0, least = 0, rejected = 0, prev = 0, trap = 0;
        for (unsigned n = N[k]; n > k; --n) {
            unsigned p = deficit(n,k);
            if (n+1 == N[k]) prev = p;
            if (!trap && p && p <= k && individually(n,k)) trap = n;
            if (p) ++rejected;
            else {
                ++hits;
                least = n;
            }
        }
        printf("%u %u %u %u %u %u %u\n", k, hits, least, rejected, prev, survivors(N[k],k), trap);
        if (hits != 1 || least != N[k] || rejected != N[k]-k-1) return 1;
    }
    free(spf);
    return 0;
}
```

### Independent witness tests and rejection controls

```python
import math
import subprocess
import sys

data = [
    (1,2), (2,2480), (3,8178), (4,45153), (5,3648841),
    (6,7979090), (7,101130029), (8,339949252), (9,1019547844),
    (10,17609764994), (11,1070858041585), (12,5048891644646),
    (13,18253129921842), (14,359503904702190), (15,2394789405254721),
    (16,20021368432952099), (1,210)
]

def carries(n, p):
    count = carry = 0
    while n:
        n, digit = divmod(n, p)
        carry = (2*digit + carry) // p
        count += carry
    return count

def block(k, n):
    v = 1
    for i in range(k+1):
        v *= n-i
    return v

def certify(k, n, rows):
    v = block(k, n)
    last = 1
    tight = []
    for p, e, c in rows:
        if p <= last or any(p%d == 0 for d in range(2,math.isqrt(p)+1)):
            raise ValueError("order or primality", k, p)
        last = p
        required = 0
        while v%p == 0:
            v //= p
            required += 1
        if not e or e != required or c != carries(n,p) or c < e:
            raise ValueError("exponents", k, p)
        if c == e:
            tight.append(p)
    if v != 1:
        raise ValueError("incomplete", k, v)
    return tight

def challenge(k, n, rows):
    m = n-1 if n > k+1 else n+1
    v = block(k,m)
    for p, e, c in rows:
        if v % (p**(carries(m,p)+1)) == 0:
            return m, p
    x = m-k if m < n else m
    for d in range(2,math.isqrt(x)+1):
        if x % d == 0:
            if v % (d**(carries(m,d)+1)) == 0:
                return m, d
            while x % d == 0:
                x //= d
            if d*d > x:
                break
    if x > 1 and v % (x**(carries(m,x)+1)) == 0:
        return m, x
    raise ValueError("no obstruction", k, m)

path = sys.argv[1]
lines = subprocess.check_output([sys.executable,path],text=True).splitlines()
for (k,n),line in zip(data,lines,strict=True):
    a,b,label,*values = line.split()
    if (int(a),int(b),label) != (k,n,"p:required:available"):
        raise ValueError("row", k)
    rows = [tuple(map(int,t.split(":"))) for t in values]
    if len(sys.argv) == 3 and k == 14:
        mode = sys.argv[2]
        if mode == "omit":
            rows.pop()
        elif mode == "inflate":
            rows[0] = (2,16,30)
        elif mode == "merge":
            rows[0] = (4,8,29)
        else:
            raise ValueError(mode)
    tight = certify(k,n,rows)
    m,p = challenge(k,n,rows)
    v = block(k,m)
    e = 0
    while v%p == 0:
        v //= p
        e += 1
    print(k,n,len(rows),len(tight),max(tight,default=0),m,p,e,carries(m,p))

n = 58068877
print("trap",n, "carries in base five",carries(n,5))


loader = """
import contextlib, io, runpy, sys
path, f, a, b = sys.argv[1:]
sys.argv = [path]
with contextlib.redirect_stdout(io.StringIO()):
    entries = runpy.run_path(path)
entries[f](int(a), int(b))
"""
path = sys.argv[1]
def reject(f, a, b, why):
    run = subprocess.run([sys.executable, "-B", "-c", loader, path, f,
                          str(a), str(b)],capture_output=True,text=True)
    if run.returncode != 1 or not run.stderr.rstrip().endswith(why):
        raise ValueError(f, a, b, run.returncode, run.stderr)
    print(f, a, b, run.returncode, why)

for k,m in enumerate([3,2479,8177,45152,3648840,7979089,101130028,
                     339949251,1019547843,17609764993,1070858041584,
                     5048891644645,18253129921841,359503904702189,
                     2394789405254720,20021368432952098], 1):
    reject("witness", m, k, f"ArithmeticError: ({k}, {m})")
reject("witness",58068877,7,"ArithmeticError: (7, 58068877)")
reject("witness",209,1,"ArithmeticError: (1, 209)")
reject("witness",7,7,"ValueError: zero in the block")
reject("minimum",2,2479,"ArithmeticError: missing solution")
reject("minimum",2,2481,"ArithmeticError: earlier solution")
reject("minimum",1,210,"ArithmeticError: earlier solution")
reject("minimum",7,2000000000000,"ValueError: outside the search domain")
```

## Verdict and limits

All six verdicts above are **refutation-failed** within their stated
mathematical scope. The first three cover the least endpoints for
indices 1–7. The last three cover divisibility only. They do not
establish the “least” wording of the full cards. The final input
identity check at 2026-12-22 06:35:24 UTC matched the frozen proof
and checker. No dependency standing is pending. A distinct grader
must assess the report and independence separately.
