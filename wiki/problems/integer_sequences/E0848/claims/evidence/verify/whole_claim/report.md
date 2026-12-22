---
name: problems/integer_sequences/E0848/claims/evidence/verify/whole_claim/report
title: "Problem 848 — independent whole-claim review"
desc: |
  Adversarial review of the exact value for all positive integers, with
  independent finite and uniform bounds and corrections to the source
  estimates.
created: 2026-12-22T06:23:28Z
updated: 2026-12-22T06:23:28Z
---

# Problem 848 — independent whole-claim review

***

## Subject

**Reviewer.** Independent mathematical reviewer (GPT-6), fresh isolated
context, no role in constructing the proof or its witnesses. I tried to
disprove the value statement and to break both supplied arguments. I made no
grading decision.

**Frozen subject.** 2026-12-22 05:57:30 UTC. I examined the supplied extraction
on 2026-12-22 UTC, completing the review at 06:11:05 UTC. Under
`wiki/problems/integer_sequences/E0848/` the subject is the Statement of
`_index.md` and the mathematical statement of `claims/2026_07_28_pitchford.md`.
It includes equal pairs and all positive integral endpoints. It asks for the
value and the specified attaining class. There is no uniqueness conclusion. The
source is
[Erdős 848 all-N, v0.1-candidate, 28 July 2026](https://github.com/ipitchford/erdos-848-all-n),
`paper.pdf` pp. 2–6, §§1.1–1.7, and its mathematical supplements.

**Paths.** I use the proposed asset root
`wiki/problems/integer_sequences/E0848/claims/evidence/assets/whole_claim/` for
the local mathematical objects. The source paths below are relative to the July
release root and identify the inputs in the extraction. Code from that release
was supplied as text with an extra `.txt` suffix. The local PDF names identify
supplied excerpts. This record and the independent derivations and executable
checks in it belong together at
`wiki/problems/integer_sequences/E0848/claims/evidence/verify/whole_claim/report.md`.

- Local proof and checks — `derivation.md`, `finite.py`, `uniform.py`,
  `falsify.py`, `constants.py`, `lower.py`, `translations.py`, `rows.py`.
- Mathematical data — `erdos848_colour_delta_to_100006.bin.gz` and, under
  `audit/`, `erdos848_sparse_compact_100007_100000006.bin.gz`,
  `p13_interval_factors_1000000000.tsv.gz`, `p13_interval_masks_216905425.tsv`,
  `p13_interval_rows.tsv`.
- Release notes under `proofs/` — `SPARSE_COMPACT_EXTENSION.md`,
  `CORRECTED_LEMMAS.md`, `P13_INTERVAL_100M_1B.md`, `P17_EXACT_HYBRID.md`,
  `P13_DIRECT_RESIDUAL.md`, `LOW_RANGE_DIRECT_ENVELOPES.md`,
  `P13_RANK_ENVELOPE.md`, `P17PLUS_AND_BASE_ENVELOPES.md`,
  `HIGH_THRESHOLD_NUMERICAL_REPLAY.md`.
- Release base code — `verify_erdos848_to_100006.cpp`. The other source code
  paths are under `audit/`.
- Extension — `sparse_extension_cpp_common.hpp`,
  `sparse_extension_compact_common.hpp`, `verify_sparse_extension_compact.cpp`,
  `verify_sparse_compact_diagonal_census.py`.
- Lower ranges — `run_p13_interval.py`, `generate_p13_rare_census.cpp`,
  `verify_p13_rare_census.cpp`, `generate_p13_interval_factor_transcript.py`,
  `verify_p13_rare_anchor.cpp`, `verify_p13_rare_anchor_small.py`,
  `verify_p13_interval.py`, `generate_p17_factor_census.cpp`,
  `verify_p17_factor_census.cpp`, `verify_p17_exact_hybrid.py`,
  `verify_p17_lower_interval.py`, `verify_p13_direct_residual.py`,
  `verify_p13_direct_interval.py`, `verify_lower_other_branches.py`,
  `verify_lower_other_interval.py`.
- Other ranges — the specified prime-sum excerpt of `verify_audit_claims.py`,
  `verify_p13_rank_envelope.py`, `verify_p17plus_and_base_envelopes.py`,
  `verify_high_threshold_numerics_v1.py`.

**Reproduction.** My additional checks are embedded at the end of this report.
Set `D` to the absolute asset directory holding the seven local Python files
and five mathematical data files in the layout above. I ran the following
supplied lines in order with Python 3.13.12, NumPy 2.5.1, unsigned 64-bit
arithmetic for modular trial division, assertions enabled. All completed with
exit 0. Keep the same exports for the review checks.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1
nice -n 19 python3 -IBu "$D/falsify.py"
nice -n 19 python3 -IBu "$D/finite.py"
nice -n 19 python3 -IBu "$D/uniform.py"
nice -n 19 python3 -IBu "$D/constants.py"
nice -n 19 python3 -IBu "$D/lower.py"
```

## Independence and reading depth

I had only the frozen extraction for mathematical context, including
`subject.md` and the `verification.md` contract. I read the supplied statement,
`all-n.pdf` (all five paper pages), all nine mathematical notes, all the local
code, and the external excerpts as described under Premises. I examined the
release source as inert text. I read the base and extension logic, census
generation and independent checks, factor generation, mask construction and
small oracle, and the relevant driver, score, comparison and enclosure
routines. I read selected portions of the larger Python checkers for their
mathematical paths. I did not audit every auxiliary mode, serialization,
printout, digest, self-test or command-line option. I processed all
mathematical input records by the local checks. I did not execute any release
code or inspect material outside the supplied extraction. There was no prior
author context, no collaboration on the subject, no earlier review or standing
information, and no excluded communication or search exposure. I read the
frozen copies throughout and changed none of them. I have no independent
evidence about publication of the proposed paths or equivalence of other copies
to these bytes.

## Restatement

For each integer $N\ge1$, consider all subsets of the positive integers through
$N$ such that for **every** ordered pair of members, even two copies of the
same member, some prime square divides their product plus one. Their maximum
cardinality is $c(N)=\lfloor(N+18)/25\rfloor$. The subset of integers congruent
to 7 modulo 25 achieves it. In particular, the question as extracted has an
affirmative answer for every such $N$.

## Weakest steps and independent derivations

### 1. Exhaustive finite obstruction and all transitions

The graph on eligible vertices joins **distinct** vertices if their product
plus one has a square divisor greater than one. An admissible set forms a
clique. A bin may contain two vertices only if their product plus one is
squarefree. Restricting a valid coloring to smaller integers gives an upper
bound with the same number of bins, irrespective of how earlier endpoints were
colored. For $i=1,\ldots,4000000$ the entire level set of $c=i$ runs from
$25i-18$ to $25i+6$, inclusively. For 1 through 6 the six diagonal values
$2,5,10,17,26,37$ preclude even one vertex.

Every witness prime for $x^2+1$ is at most $x$. Four never divides it. An odd
prime admits a root only if it is 1 modulo 4, by the order of that root. For
such a prime, a fourth root of unity of order four is available by cyclicity,
equivalently by raising a quadratic nonresidue to $(p-1)/4$. The search in
`diagonal` includes one. For $r^2+1=ph$, the correction solves $2rk=-h\pmod p$,
so $k=rh/2$ works and is unique. Negation gives the other lift. The array sieve
marks through the full upper endpoint for both signs, even when $p^2>N$. My
independent complement check below never lifts a root. It agreed at **every
integer** with the union of the stream's vertices and the anchors.

For base row $i$, exactly the new interval $[25i-18,25i+6]$ is tested for
mandatory updates. Old vertices persist unless moved. A vertex is first removed
from its former bin if applicable, then added once. Reads reject repeats,
invalid colors and ineligible or future vertices. A nonreceiving bin is a
subset of its old state. All pairs in all receiving bins after the row enter
the pool. Pooling equal integers preserves this universal predicate. At 4,000
the 10,511 vertices include exactly 4,000 anchors of each kind and 2,511
outsiders. Unpacking singletons in `extend` enforces the final base shape. A 7
anchor is fixed at its index, and the 18 anchors are disjoint and exhaustive.

In the extension, before zero-based step $i$, only bins below $i$ are active.
The prefilled 18 anchor for bin $i$ has never been read as an old swap target.
Swapping the second anchors preserves their permutation, including when either
bin also gets an outsider. Coordinates are unsigned, swap codes are at most
$i$, the sorted outsider list must equal the full sieve slice minus the
anchors, and targets through $i$ must be distinct and empty. After all changes,
the union of new, swapped and receiving indices suffices. Each has one anchor
pair plus two pairs if occupied. A transition generating no placements still
checks its new pair. All batches including the last are flushed. The
independent closing census within `finite.py` removes each final vertex once
from a copy of the complete sieve and requires emptiness. Short reads, header
errors, decompressed trailing data, and a mismatch in payload size fail.

For the arithmetic predicate, removing a possible single 2 after rejecting
multiples of 4 preserves equivalence. For odd $p$, multiplication by the
inverse in unsigned 64-bit arithmetic intentionally wraps. The result $w$ can
pass the quotient cutoff only if $pw$ is representable, hence exactly equals
the original integer. Conversely actual divisibility gives just that quotient.
Testing the quotient again detects multiplicity. Before trial $p$, all
remaining factors are at least $p$, so below the **strict** cube boundary only
a nonunit perfect square can contain a repeated factor. Equality stays for
trial. The last prime's cube exceeds $100000006^2+1<2^{64}$. The batches use
exact Python products before casting. Thus no primality test based on a fixed
list of probable-prime bases is needed.

I reproduced 2,880,504 primes in the sieve branch, 10,515,898 eligible
vertices, 5,600,234 distinct base pair values, 3,996,000 further endpoints,
1,379,312 swaps, 2,513,387 new outsiders and 14,458,371 affected pair
occurrences. The compact length is $20+5(3996000)+8(2513387)=40087116$
decompressed bytes. These counts describe different units. In particular the
pair occurrence count includes repeats.

### 2. Uniform tails for every multiplier and all large integers

Write $L=10^8$, $H=600$. All costs here are divided by $N\ge L$. I checked the
switch from a progression count to counting complementary factors, especially
the endpoint cost when a residue class has just one member.

For diagonal primes $H<q\le N/200$ the two classes per prime cost at most the
corresponding sum of $2/q^2$ plus $2(0.102)/200$. For larger primes,
$x^2+1=mq^2$ with $m$ a nonsquare. Indeed a positive square cannot differ by
one from another positive square. For fixed $m$, the quotient of two ordered
elements $x+q\sqrt m$ is integral in $\mathbb Z[\sqrt m]$ by norm $-1$. Writing
the quotient as $v+w\sqrt m>1$, its conjugate is the reciprocal, so $w>0$,
$v\ge2$. Equality at 2 would force $m=3$, impossible modulo 3. Thus the
quotient is at least $3+\sqrt8>5$. The ratio of the $x$'s is larger still by
expanding the product and using $q\sqrt m>x$.

If a fixed $m$ supports at least $j+1$ such pairs, the **first** has
$x\le N/5^j$, $q>N/200$. Hence $m<40000/25^j+40000/N^2$. For $j=0,1,2,3$ the
integer counts are bounded by 40000, 1600, 64, 2 and all later counts vanish.
This gives the diagonal tail $D$ in the derivation. For two distinct small
outsider witnesses, the moduli are coprime and each pair has four sign choices,
giving its stated $B$ with a separate endpoint for every choice. This is an
upper bound even for a member with three or more witnesses.

For $ba+1=mr^2$ and $r>N/t$, a solution implies $m$ is a unit modulo $b$. Root
counts multiply by the Chinese remainder theorem (CRT). At odd prime powers
there are at most two lifts by invertibility of the derivative. At $2^e$ for
$e\ge3$, the sum and difference of odd roots have one valuation exactly 1, so
all roots agree with a fixed root up to sign modulo $2^{e-1}$. The bound is
four, with the cases $e=0,1,2$ giving 1, 1, 2. This includes $b=1$. Every root
progression for $r$ costs at most $1+\sqrt{(bN+1)/m}/b$. Put $M=(bN+1)t^2/N^2$.
Since $t\le40$, $\lfloor M\rfloor\le t^2$, and summing the square-root term
costs at most

$$
2\sqrt{(bN+1)M}/b=2t(1+1/(bN))<2.01t.
$$

The part $H<r\le N/t$ costs one progression per prime. Using (3.6) with
$\log2>2/3+2/81>0.69$ gives the ratios $0.102$ at $x\ge 2^{18}$ and $0.091$ at
$x\ge2^{20}$. The respective actual cutoffs exceed these thresholds. Together
this proves the stated $E$ for each of the five $t$'s, so their minimum is
safe.

For each fixed truncated 2-adic valuation and support on 3, 5, 7, the smallest
possible size with $k$ additional distinct factors is bounded below by the
corresponding product with the first $k$ primes above 7. Divide the root count
by the maximum of that product and $L$. After the first product at least $L$
each successive ratio is at most $2/11$ times the previous one. This proves the
finite stopping rule for **unbounded** $N$ and arbitrary powers in $b$. My
separate calculation took ten factors in every state, already beyond the
crossing.

### 3. Collisions, parity and the budget for a single large product witness

A principal member tested against a member outside its side cannot have a
product witness 5. Modulo 25 its only possible partner for that witness belongs
to its own side. For $3,7$ use a single residue modulo each available prime
square. Write $G$ for their avoidance product, $S=\sum_{7<p\le600}p^{-2}$. Four
contributes one more condition exactly for odd multipliers. CRT with the
principal residue gives $d$ of the derivation, and with odd-only members and an
even multiplier gives $h$. There are at most $7+105$ endpoint errors per side
before dividing by $N$. For two odd-only sides tested by one odd multiplier,
two of the four potential classes modulo 100 are paid in full. On the remaining
two classes the 3,7 union and the other odd primes contribute at most
$(1-G+S)/50$ plus endpoints. Two allowances of 120 and two extra endpoints give
$1/50+h+122/L$.

For an ordinary outsider $z$, compare a second outsider $w$ with diagonal
witness $q\in Q$ and small product witness $r$. If $q=r$, subtraction gives
$q^2\mid w(z-w)$, hence $z\equiv w\pmod {q^2}$. This includes $w=z$.
Ordinariness permits at most one colliding sign across the 50 primes. For even
$z$, 2 cannot witness the product. For each of 100 signs the noncolliding
events cost at most the sum over odd primes through 600 divided by $q^2$, plus
at most 120 endpoints. Add a full progression of density at most $1/169$ and
one endpoint. This gives $C_e$.

For odd $z$ count only odd $w$. In a fixed sign progression the qualifying
residue modulo 4 costs one quarter. On the other odd residue, the 3,7 union
costs at most $(1-(8/9)(48/49))/4$. If a prime divides the multiplier one may
insert an arbitrary missing residue to enlarge the union. The prime 5 and
primes above 7 other than $q$ cost at most $1/50+S/2$ on all odd members. The
total coefficient $a$ is below $1/2$, and $1+3+1+105\le120$ handles endpoints.
Replace the **one** possible colliding sign's bound by the whole odd sign. The
added cost is at most $(1/2-a)/169$. The numerical inclusion of the $q$ summand
in the noncollision budget only enlarges a bound that had already excluded that
event. This proves $C_o$.

I tried to force double use of a single tail allowance by making both sides and
the outsiders require large prime squares simultaneously. One $E$ covers the
union only for the **same multiplier**. Here is the accounting. Maxima range
over all applicable multiplier states. A subscript $e*$ requires even and prime
to 5. Put $p=\max(d+E)$, $P=B+C_o+D$.

| Situation | Upper budget | Review check, ceiling in units of $10^{-9}$ |
|---|---|---:|
| No outsider, both sides present | $2p$ | 38,098,134 |
| Outsiders present, none ordinary | $2p+B$ | 38,423,332 |
| An ordinary even outsider | $\max_e(2d+E)+C_e+D$ | 31,644,023 |
| Ordinary odd, no ordinary even, neither side has evens | $P+\max_o(1/50+h+122/L+E)$ | 39,238,844 |
| Same outsider situation, one side has evens | $P+p+\max_{e*}(h+E)$ | 39,397,283 |
| Same outsider situation, both sides have evens | $P+2\max_{e*}(d+E)+\max_o E$ | 39,877,380 |

In row 2 any outsider tests both sides. Rows 3 and 4 use one outsider for the
entire product tail. In row 5 that outsider tests the side containing evens as
well as odd outsiders, and an even member of that side tests the opposite side.
In row 6 the two opposite even multipliers leave the outsider's tail to be paid
separately. In rows 4–6 every even outsider has multiple small diagonal roots,
hence is covered by $B$. Empty sides cause no missing multiplier in these
cases. A sole principal side without outsiders has size at most $c(N)$. The
review ceilings are slightly weaker than the witness ceilings owing to
independent upward rounding. Each remains below 40,000,000. An integer below
$N/25$ is at most $c(N)$. This completes the direct upper bound. Its ranges
overlap on **all seven** integers from 100,000,000 through 100,000,006.

## Strongest attack

I tried to preserve eligibility, placement counts, permutations, the final
census and the gzip trailer while invalidating only a last-row pair. In the
final compact row I changed the last target from 3939928 to 4390. This slot was
free. The first anchor there is 109757 and
$109757\cdot99999987+1=10975698573160$ is divisible by 4. I replayed both full
streams with this in-memory change. The decoder accepted the shape and the
final pair test failed at `assert np.all(a & 3)`, exit 1. Thus even a
well-formed last update has a substantive arithmetic obligation. The original
streams passed. Separately `falsify.py` exercises prefixes of individual
records and valid recompressions with suffix cuts, on specified boundary
states. These fixture tests alone would not establish an end-to-end rejection.

The most serious written-proof attack succeeded against an intermediate
implication in the source. The normalized interval tail in the rank note cannot
be deduced by dividing its displayed absolute upper bound by $N/25$. A
pointwise argument proving the very same numerical term is given below. The
direct proof uses neither this inference nor any of the structural interval
estimates.

## Structural argument in the release

The following checks concern the written argument and independently reproduced
mathematical quantities. They do not certify that the release programs behave
as advertised.

### Reduction, translation and common estimates

An outsider has a least diagonal witness among $13,17,29,\ldots$, since 2 and 5
are excluded and all other witnesses are 1 modulo 4. Fix the globally least
such prime $p$ of members in the set, and let $T$ be the $t\ge1$ members with
that witness. For every $z\in T$, both principal parts lie in the corresponding
$L_z,R_z$, and no selected pair is an edge in their **squarefree** cross graph.
Every matching deletes at least one available vertex per matched edge. Thus the
union of the principal parts costs at most $s(z)=|L_z|+|R_z|-\nu$, with
equality for the unrestricted graph independence number by König. Every higher
outsider in the set contributes to $c_{>p}(z)$. Taking a minimum over these
same $t$ multipliers, then the $t$-th largest ambient score, is valid because
at most $t-1$ scores exceed it. One may first replace the higher count by the
global population. For a state with an upper capacity and decreasing upper
scores by internal rank, sorting their union dominates each actual order
statistic. This follows by counting scores above any fixed threshold. It
remains true when impossible states or excess copies are included.

For a shift $d=25j+11$ and $N\ge d$, the number of paired vertices per side is
$c(N-d)=\lfloor(N+7)/25\rfloor-j$. Hence the unmatched count is
$2j+c(N)-\lfloor(N+7)/25\rfloor$, of maximum $2j+1$ attained for residues 7
through 17. For a pair with respective hits $A,B$ against the multiplier and
cross nonsquarefreeness $X$, the residual is

$$
A+B-AB(1-X)=[A\lor B]+[A\land B\land X].
$$

The second term cannot be omitted. When both sides of a pair are eligible but
incompatible with matching, the cost really is two.

For integer $D$, expand squarefreeness by $\sum_{h^2\mid ba+1}\mu(h)$ over
$a\equiv t\pmod q$. For $q$ a square, the stated nonvanishing condition at
every prime square of its support, and $p\mid b\Rightarrow p\nmid ba+1$, remove
all noncoprime $h$. The remaining congruence selects one class modulo $qh^2$.
Endpoint errors through $D$ cost at most $D$, and the absolute main-series
remainder costs $N/(qD)$. For larger $h$, forget the progression and count
$mh^2=ba+1$ using the multiplier argument above. This costs at most

$$
\rho(b)\left(2(bN+1)/(bD)+(bN+1)/D^2\right).
$$

This proves corrected Lemma A in use. The safe even coefficient
$2^{\omega(b)+1}$ can exceed the actual root count. For Lemma B the prime in
the diagonal tail is odd. Therefore $m\equiv1,2,5\pmod8$, and only odd squares
need subtraction from these residues. This gives the stated $C_8$ exactly as a
count of allowed integers. With $h=P+1$ the first norm-minus-one element is at
least $\sqrt{2h^2-1}+h\sqrt2>2h$. All are below $2N+1$, with spacing factor
greater than 5 as above. Both the short- and long-range integer power loops
overestimate their number. For the additional union estimate in the corrected
notes, CRT gives two progressions per allowed class per prime, and the same
tail even without the residue savings is safe. Through 1000 the directed sum is
below $11/400$, with integral remainder below $1/500$.

For $x(x+d)+1=m\ell^2$ put $u=2x+d$ and $\Delta=d^2-4$. The three shifts
130536, 1188936, 863167536 have positive discriminant with 2-adic exponent 2,
and respectively 2, 2, 3 distinct odd prime divisors, each simple. I reproduced
the factorizations, trial primality, residue and shift conditions in
`constants.py`. At odd primes a simple discriminant divisor cannot have a
square lift. Otherwise the square roots of $\Delta$ give two lifts or none.
Four and 25 give no hits. This justifies the prime sums and removes the
apparent ramification exception.

For nonsquare $m$, $\alpha=u+2\ell\sqrt m$ and its conjugate are positive, of
product $\Delta$. Count ideals in the full ring of integers of
$\mathbb Q(\sqrt m)$, irrespective of square factors of $m$. For a prime power
$p^e\Vert\Delta$, residue degrees and norm multiplicativity give at most $e+1$
choices of exponents in an ideal of norm $\Delta$, also at inert or ramified
primes. Thus there are at most $\tau(\Delta)$ ideals. The ratio of unequal
ordered generators for the same ideal is a positive unit of norm one, with
integral trace strictly greater than 2, so it is at least $(3+\sqrt5)/2>2$. The
strict inequality *above* $(3+\sqrt5)/2$ in the rank prose is unnecessary. If
$m=r^2$, two positive rational integer factors of $\Delta$ determine $u$ and
hence $x$. Even allowing all possible $r$'s, these cost at most $\tau(\Delta)$
distinct $x$'s. They fit the initial count for each square $m$.

For the short shifts, let $Z$ be an integer cutoff and $B$ the interval end.
For $\ell>Z$, $4m(Z+1)^2\le 4B^2+\Delta$, and
$\alpha\le2B+\lceil\sqrt{4B^2+\Delta}\rceil$. At index $j$ from zero,
$\alpha\ge 2^j 2(Z+1)\sqrt m$, giving exactly the two intersected upper bounds
in the dyadic sum. Successive integer divisions by four preserve the floor. The
sum stops at zero. Thus `pair` covers the unmatched and cross terms.

### Through $10^{12}$

For linear hits under these shifts, primes 2, 3, 7 divide the shift to at least
second order and give one forbidden class when available. Others except 5 give
at most two. A prime actually dividing the multiplier gives none. If a head
assigns two classes but there is only one or none, augment with arbitrary
classes before inclusion-exclusion. This resolves the potential failure of a
product formula for a state tracking only some factors. The empty plus nonempty
subset endpoint allowance is $\prod(1+m_p)$. Remove the same nominal head
weights from the full upper sum. Remaining events through cutoff cost two
endpoints per prime. Charge the complementary-factor tail twice. The `linear`,
`off`, and `pair` minima commute because the paired count uses the same
$\lceil B/25\rceil$ in both shifts. All cutoffs used exceed 1000.

For a higher outsider $w$ and $z\in W_{13}$, a product hit at 13 would put $w$
in the forbidden root class of $z$. A higher diagonal witness $q$ and a
different product witness $r\ne13$ therefore give at most two classes modulo
$(qr)^2$. Omit product primes known to divide $z$. For a modulus $m$ coprime to
4225 the two exclusions modulo each of 25 and 169 leave density
$23\cdot167/4225$ inside one class. Inclusion-exclusion uses $1+4+4=9$
endpoints. Compared with the raw bound $B/m+1$, the restricted bound improves
it exactly when $8m\le384B/4225$. This is the threshold and weight used in
`head`. It uses raw counts at 5. When either prime exceeds the head, taking its
own progression alone suffices. This explains the two complementary reciprocal
sums, plus the separate diagonal and product endpoints and large tails.
Omitting a known-zero prime from the finite combinations need not restore it in
the tail.

For a collision $q=r$, the only possible sign is that of $z$. For mandatory
divisor $a$ of the multiplier, the state sum of $J(z)=\sum q^{-2}$ over
collisions is at most $4B Q_4/(169a)+4Q_2$, by four sign choices modulo
$169q^2$ and the independent condition $a\mid z$. Here $Q_i$ sums reciprocal
powers over primes above 13 congruent to 1 modulo 4. Individually
$13\prod q\le B$, so the smallest such primes give simultaneous upper bounds on
count and weight. Rank $j$ costs the smaller of that weight and the state total
divided by $j$, with nine endpoints for every possible collision. All these
estimates hold simultaneously for every smaller population in the row.

For unknown capacities, the support on 2, 3, 7 and the flag for 5 give
mandatory divisor $a$. When 5 is absent there are 18 unit nonprincipal residues
modulo 25 for each sign. When present one can work directly modulo 5. This
gives the 36 and 2 in `caps`. Feasible $r$ additional primes require the
product of the $r$ smallest allowed primes times $a$ to fit. At least $j$ must
be at most $\lfloor(B/a)^{1/(r-j+1)}\rfloor$, since otherwise the remaining
$r-j+1$ already cost too much. Sum the corresponding CRT bounds over all
subsets, ignoring refinements beyond the prime table or enumeration limit. A
skipped bound never reduces capacity. For variable witness prime the allowed
list may even contain that prime. A subset requiring it to divide a root is
impossible and safely assigned a positive bound. Replacement by 17 or 29 uses
**upper formulas** decreasing with the square modulus, not inclusion of actual
residue populations. The same factor feasibility with the 5 flag off includes
every principal multiplier.

For the two root signs, a population on one side forces all selected opposite
members into the common neighborhood. Ranking opposite-degree bounds therefore
caps the sum of the two populations by the maximum of each single side and each
rank plus its capped degree. Each orientation is a valid cap, as is their
minimum rounded down. The opposite signs multiply to 1 modulo the root square,
excluding that prime. A 5 hit costs at most one extra class if available. For
the 2,3,7 head each nonempty intersection has at most 23 endpoints. I checked
the $17^2$ computation uses $23B/(25\cdot17^2)$, even if the actual census is
smaller. The $13^2$ ceiling bound dominates its analogous coefficient. For
other primes take the better of the raw and 23-residue counts, with one or 23
endpoints per remaining prime. Subtracting $r(a/B)^{2/r}$ from the reciprocal
sum is safe by arithmetic-geometric mean on the untracked prime factors of the
multiplier, all of which are impossible witnesses. This argument is on the full
prime sum, before restricting to the finite part. The principal cross degree
uses one residue, removes 5 automatically and omits the opposite-root
restriction. With both principal sides occupied, twice its maximum suffices.
The diagonal bound for higher outsiders removes the exact contributions through
17 or 29 as appropriate.

**Censuses and exceptional blocks.** I checked the release generators' 46
progressions, stride one when an entire progression is divisible by 5, full
stripping and remaining factor, and the independent scan/trial logic. The local
calculation instead starts with the two bare root progressions per prime,
including multiples of 5. For each other prime power, modular inversion of the
stride selects the positions where division by that prime is due once for that
power. This counts each distinct prime once and leaves at most one factor above
the square root. The encoded flags fit a byte because the low field is less
than 16 and the four flags occupy the upper bits. Filtering the principal
classes then taking inclusive prefixes gives exact ambient capacities.

- For 13, the signs 70 and 99 gave 5,443,788 and 5,443,786 records in aggregate
  over 92 states. For 17 the signs 38 and 251 gave 3,183,392 and 3,183,389
  records. Both-sign 17 counts include simultaneous 13 roots, a safe superset.
  At $10^8$ I got 636,678 ambient records, cap 553,611 and maximizing direct
  rank 7.
- All 20 selected states and their separate counts match the note. The local
  reader matched 1,439,686 sorted anchors individually and required every
  product exactly. Trial primality of repeated labels and full stripping
  followed by squarefreeness of the remainder imply **exactly** the set of
  repeated primes. The residual is at most $(10^{18}+1)/169$, within the
  arithmetic checker's domain. A hidden square in a singleton label would
  either be exposed by this check or involve an already identified prime. This
  does not prove every singleton label prime. The external generator and
  verifier use a fixed-base primality routine. Its general validity and the
  external factor program are unnecessary here.
- The six designated states with extra repeated set exactly $\{17\}$ and
  $z\le216905425$ give precisely 61 manifest anchors from 20,850,445 to
  211,623,391, including the 5-divisible states. All are odd. The release marks
  the linear and quadratic progressions by sieving up to the maximum square
  root. I checked the prime-5 branch of the linear computation and the
  exceptional discriminant cases. The local linear reconstruction marks small
  progressions through one million, then loops through all
  $m\le(Bz+1)/1000001^2$. Each odd prime-power factor of $z$ yields two simple
  roots of $mr^2=1$ or none. The correction in `roots` multiplies the current
  square error by a primitive root of unity of its own 2-power order, reducing
  that order by at least twofold. Linear lifting and CRT then exhaust all
  classes. The loop includes composite $r$, also legitimate square divisors.
  The prime 5 cannot be a linear witness for these outsiders. For the cross
  mask, `cross_bound` divides every hit once for primes through the cube
  threshold and tests second divisibility or a remaining square. At 2 use the
  odd class, at 5 there are no hits, and at simple discriminant primes there is
  a single root modulo the prime. The search for ordinary roots maintains
  $u^2=\Delta' h$ modulo the prime, $\Delta'=d^2/4-1$, with the order of $h$ at
  most half the current step. Multiplication by $g^2$ when necessary enforces
  the halved bound. The integer products fit signed 64 bits here.
- I reproduced the 8,670,996 positions, 114,951 cross hits, 183 mask
  comparisons (one cross array reused), and 709 active prefixes. Prefix scores
  are counts from regenerated arrays. Stepping in the colliding 17 class cycles
  through all 4225 residue combinations, giving 3841 admissible positions per
  full period and an explicitly enumerated remainder. Each active anchor leaves
  the factor block exactly once and enters with its translated score. Remaining
  selected counts exhaust their states, and the complementary blocks cover the
  other states. I found no missing exceptional class.

**Rows.** Each decreasing state sequence is merged by exact score. A constant
block need only be tested at its last rank or the cap if earlier. The leading
integer in the local sort is monotone in the nonnegative score and the second
key is exact. The first 4096 ranks of the lower 13 calculation are bracketed in
subblocks by their first and last scores. Later blocks use the authorized
upward grouping. Tuning splits using a proposed maximizing rank cannot force
agreement, since both bounds are computed independently of its value apart from
the partition. Equal lower and upper maxima and a common attaining rank certify
both the maximum and that rank. The test demands equality even after exhausting
its list of widths. It does not establish the descriptive tie key. Likewise the
adaptive calculation brackets the first 128 ranks and requires equal maxima.

I reproduced all 37 adjacent lower 13 maxima and ranks through $10^9$. The
minimum margin lies in $[21488.861914,21488.861915)$ on
$[102000001,105000000]$, at rank 871. I checked the 20 other-branch upper
endpoints against the separate release list, with each next lower endpoint one
greater than the preceding upper endpoint. All three scores closed on each. The
first upper scores rounded up at six places are 3837906.167984, 3726123.520702
and 3650693.170036. From $10^9$ through $10^{12}$, 43 and 42 adaptive rows
closed respectively, with first bounds 38274654.914408 and (36840092.162485,
33561875.761966), rounded up. Each proposed adaptive step is retested. Each row
uses upper-end census coverage, a uniform unmatched allowance and tail
estimates valid to that endpoint, compared with $c$ at the lower endpoint. No
monotonicity of an optimizer is required.

### From $10^{12}$ through $264\cdot10^{15}$

Let $[A,B]$ be one block and $M=N/25$. With $D$ now the support on 2, 3, 7, 11
and $a=5^f\prod_{p\in D}p$, set $E=(1583/2500)/\prod_{p\in D}(1-p^{-2})$. Each
extra prime factor $p$ of the multiplier improves the squarefree Euler product
by a factor $(1-p^{-2})^{-1}\ge1+p^{-2}$. For $r>0$ the product is at least
$E[1+r(a/B)^{2/r}]$ by the same arithmetic-geometric mean argument. For zero
extras the gain is zero. The local integer root scaled by $10^{15}$ rounds the
improvement down. The radical minimum for 13 starts with extra primes at 17.
The larger-prime and principal cases start at 13. The loop checks that the
radical already exceeds the global endpoint before the prime list runs out. The
principal branch permits only $f=0$.

For two sides the lemma error divided by $M$ is bounded by

$$
50\left[D_A/A+1/(25D_A)+C_b\{2(1+1/A)/D_A+(B+1/A)/D_A^2\}\right]
$$

for the chosen integral cutoff $D_A=\lceil(2 C_b AB)^{1/3}\rceil$. Add $50/A$
for counting the two sides. This also bounds the sum of two maximal opposite
principal degrees without a matching deduction, after maximizing over principal
states. For outsiders there is a matching deduction. The shift $863167536$ is
divisible by $Q=213444$, the product of the four prime squares. Therefore the
local linear-hit union survives translation. Its density $\gamma_D$ is one
minus the avoidance product on the nondividing primes.

Condition also on avoiding both roots at each of the 14 indicated cross primes.
Over the full untrimmed progression the count is at least
$M\gamma_D P_h-15\cdot3^{14}$. Indeed the 15 possible nonempty local subsets
combine with three choices per cross prime, each costing less than one endpoint
by CRT with 25. At most $d/25+1$ terminal indices are trimmed. The number of
local hits lost is at most $\gamma_\varnothing(d/25+1)+Q$, by complete periods
plus one remainder. For unconditioned cross primes through $Y$, subtract the
broad count $MR_h+2\pi(Y)$, since each root class on the full interval has
count at most $N/(25p^2)+1$. This gives exactly the fixed and prime-endpoint
allowances, with $15\cdot3^{14}$ retained even when fewer local subsets are
available.

**Normalization defect and repair.** In §3.3 of `P13_RANK_ENVELOPE.md`,
dividing $2\tau K(B)B^2/Y^2$ by $M$ gives $50\tau K(B) B^2/(NY^2)$. For
$N=A=10^{12}, B=1.01A$, this is 1.01 times the asserted term. To prove the
required term, retain $x,y\le N$ after trimming. Then
$m\le(N^2+1)/Y^2\le2N^2/Y^2$. The positive generator satisfies
$1<\alpha<2u\le4N\le4B$, so $K(B)=1+\lceil\log_2(4B)\rceil$ is still valid,
including the square case handled above. Divide the resulting bound **with
$N^2$** by $M$ to get $50\tau K(B)N/Y^2\le50\tau K(B)B/Y^2$. Thus the actual
arithmetic is justified.

**Parity.** The statement in §2 that the $t$-th score must be even after the
odd capacity is exceeded does not follow. With one odd entry of score 1 and one
even entry of score 2, the second is odd. What follows is that the first $t$
include at least one even entry, hence the $t$-th score is bounded by the even
maximum. This proves (2) without any ordering assumption. For each $p$, CRT
gives 46 candidate progressions modulo $25p^2$ and 46 odd ones modulo $50p^2$.
Normalized counts use the density plus $46/A$. Replacing $p\ge17$ by 17
enlarges these bounds and the corresponding higher tail. The small-rank even
term is dominated by the large-capacity even term. Thus the two local
comparisons suffice. For the higher tail take the directed diagonal constant,
subtract $2/289$ for the second branch only, add $2\pi(P)/A$ and the $C_8 K$
cost divided by $A$.

I reproduced the prime sums through $10^7$ for the short range and $5\cdot10^6$
for the long range, including the 14 exact first roots and their survival
product. The local upper sums use ceilings on integer grids plus the integral
remainder $1/((s-1)X^{s-1})$ for powers $s=2,4$. The rank source uses scale
$10^{30}$ for its sums, despite the $10^{24}$ wording in the rank note. I
verified the inequalities used. The direct residual source constants use
denominator $10^{24}$, while the local short-range prime sums round each
summand at scale $10^{34}$ before comparison. All-integer remainders cover
unenumerated primes. The 1,255 overlapping blocks take
$B=\min(\lceil101A/100\rceil,264\cdot10^{15})$, then restart at $B$. Every
result is below $(A-7)/(25A)$, safe because the largest remainder in
$(N+18)\bmod25$ is 24. The first block has the smallest margins. Its upward
ceilings for 13, at least 17, and both principal sides respectively are
0.039728075461302224, 0.030567413303450214 and 0.031349008178835643. Both
removal tests cross the target in the first 13 block, one deleting the extra
factor gain and one charging full population against either parity.

### Other source qualifications and concrete failures

- The restricted CRT count in `P13_DIRECT_RESIDUAL.md` §5 needs coprimality to
  4225. For example take $z=99$, $q=17$, $r=5$, and
  $w\equiv38\pmod{289},\ w\equiv1\pmod{25}$. Both square conditions hold.
  Through $B=122102500=100\cdot169\cdot7225$ there are 16,700 after excluding
  the two 13 roots. The restricted formula gives only 15,373 including the
  allowance of nine. The actual code in `c_noncollision_head_score` and the
  local `head` both use the raw bound when $r=5$. This failure of the
  unqualified prose does not propagate.
- The 4,096 individually represented ranks in §5 describe the lower 13
  calculation. The adaptive `verify_p13_direct_interval.py` explicitly passes
  128 to `evaluate_joint_upper`. Both block schemes err upward. I used the
  corresponding actual prefix in each computation.
- `verify_p13_direct_interval.py`, `verify_lower_other_interval.py` and
  `verify_p17_lower_interval.py` print a lower margin using `decimal_upper`.
  Their first-row exact margins, multiplied by $10^6$, lie **strictly** between
  1725345085592 and 1725345085593, 3159907837515 and 3159907837516, and
  162093832016 and 162093832017, respectively. In each case the printed lower
  endpoint would be the larger integer divided by $10^6$. The decision uses the
  rational score directly. The numerical claim in that output is false.
  Reproduction is below.
- The release compact reader decodes and checks the shape of the base by
  reference to a fixed input. The separate base proof is necessary. Its factor
  cache may reuse the result of an equal-value query. A query count is not a
  count of fresh factorizations. The local proof tests all obligations directly
  or by equality of the exact pair value. I did not verify release cache
  statistics, time, resource use, individual archived file digests, program
  outputs as executed, or the release mutation suite.

## Premises and the unbounded source range

There are **no native ledger claims consumed** by the extraction, including the
application sentence. No dependency standing, pending result, batch order or
second-cycle premise applies. The hypothesis is exactly the given pair
condition. The calculation assumes the stated Python, gzip, NumPy integer and
assertion semantics. The following are the literature interfaces I inspected.

- **Rosser–Schoenfeld (1962)**, `prime-count.pdf`, printed p. 69, Corollary 1
  (3.6), claims checked visually. For real $x>1$, $\pi(x)<1.25506x/\log x$ with
  natural logarithm. All uses meet the domain, including nonintegral cutoffs.
  For integer cutoffs the structural check uses
  $\log x\ge\lfloor\log_2x\rfloor(2/3)$. I rely on this standard literature
  inequality. I did not independently prove it. This is the only specialized
  external bound needed in the direct proof.
- **Edmonds (1965)**, `edmonds.pdf`, §5.0 pp. 460–461, claims checked visually.
  König's equality identifies maximum matching size with minimum size of a set
  meeting every edge in a bipartite graph. Complementation gives the asserted
  independence number of the finite graph on $L_z,R_z$. I did not reprove the
  equality. The upper inequality used follows directly from disjoint edges.
- **Milne, Algebraic Number Theory v3.08 (19 July 2020)**, `milne.pdf`,
  original PDF pp. 51, 59, 61, 70–71 (printed 49, 57, 59, 68–69), claims
  checked and proof excerpts read, no reconstruction of the general theorems.
  Theorems 3.29 and 3.7 give Dedekind integral closure in a finite separable
  extension and unique factorization of nonzero proper ideals. Theorem 3.34
  gives $\sum e_i f_i=2$ here. The norm definition and Propositions 4.1(c),
  4.2(a) give norm $p^{f_i}$ for primes over $p$, multiplicativity, and
  absolute element norm for principal ideals. The base is $\mathbb Z$, the
  extension real quadratic, the element integral and nonzero. No factorization
  of elements or assumption on the class number is used.
- **Sothanaphan (24 March 2026)**, `sothanaphan.pdf`, pp. 1–11, Theorem 1 on p.
  2. I checked the statement and the argument in its required range, with the
  qualifications below. For $N\ge264000000000000000$ and $A\subseteq[1,N]$ with
  $\mu(ab+1)=0$ for all pairs, the bound is $c(N)$, attained by the 7 class and
  also the 18 class whenever equal in size. The Möbius zero condition includes
  the diagonal. The theorem covers the common endpoint. I did not authenticate
  the original complete PDF, and do not transfer its checksum to the excerpt.

**High-range proof check.** The root bound of Lemma 1 follows from the
prime-power count above. The largest 2-adic factor relative to the fourth root
occurs at exponent 3. Among the odd prime supports the first five primes
maximize the ratio, by the finite fourth-power comparisons and $17>2^4$. This
yields $\lambda=128/(8\cdot3\cdot5\cdot7\cdot11\cdot13)^{1/4}$. For the coprime
progression in Proposition 1 the same Möbius split at an integer $D$ gives at
most $D+x/(qD)$ in the head and series remainder. Counting $d$ in the root
classes of $md^2\equiv a\pmod q$ gives the other error
$\rho(q)(2x/(qD)+x/D^2)$. I use the integer cutoff. In particular
$\sum_{d>D}d^{-2}<1/D$ does not follow for arbitrary real $D$, e.g. $D=1.9$.

For Corollary 1 let $q_0=25,100$, $c=ba_0+1$, $g=\gcd(c,q_0b)$ with least
positive representative $a_0$. The nonvanishing condition on the prime squares
makes $g$ squarefree with every prime still dividing $d_1=q_0b/g$, so dividing
the progression by $g$ preserves squarefreeness. At most the initial value 1
has been added. The last term $x$ lies between $d_1(X-1)$ and $d_1X+1$ for
$X\ge2$, meeting the modulus bound. With $\sqrt{q_0}\le d_1\le q_0N$, the
displayed normalized error follows at $D=\lceil\alpha N^{3/4}\rceil$. In
particular its dominant $\lambda q_0^{5/4}(N/q_0+1)/(\alpha^2N)$ term includes
a constant. All remaining powers after expansion are nonpositive. I reproduced
upper bounds below 4.700 and 5.275 for the two moduli. The source's
decreasing-envelope check at the threshold does **not** prove the entire stated
range $N\ge2q_0$ of Corollary 1. Only the high part is needed. Independently,
the direct Lemma A split above with $D=\lceil 2.5N^{3/4}\rceil$ and
$\rho(b)\le6.876N^{1/4}$ gives a normalized error including the class endpoint
at most

$$
2.5+2N^{-3/4}+1/(2.5q_0\sqrt N)
+6.876\big[2(1+1/N)/(2.5N^{1/4})+(1+N^{-2})/6.25\big].
$$

For $N\ge1600$ this is below 4.7 even using $N^{1/4}\ge6$. Below 1600 the class
size $N/q_0+1$ suffices for the corollary.

In Proposition 2 the signed main sum on p. 7 must be read on the stated support
of squarefree products of primes $p\equiv1\pmod4,\ p\ge13$, including 1. An
unrestricted Euler product here would be wrong. The unsigned errors can sum
over all integers. The CRT yields $2^{\omega(r)}$ roots, bounded by the divisor
count. Counting pairs with product at most $R$ gives $R(1+\log R)$, and
integration of $2(1+\log t)/t^2$ from $R$ gives $2(\log R+2)/R$. The remaining
actual large-square pairs satisfy the negative Pell bound, even with the
smaller spacing factor $2+\sqrt3$. In Corollary 2 the set must be admissible.
There are 23 applicable classes for either modulus 25 or the odd-only modulus
50. At $R=\lceil(259/200)N^{2/3}\rceil$, the three positive terms in the
normalized envelope have power-factor decay at least $1/(3N),2/(3N),1/(3N)$
respectively relative to their own power factors. The first two log-factor
derivatives are below $2/(3N)$, the third equals $1/(N\log(2+\sqrt3))$. The
necessary log factors exceed 2, 1 and $3/\log(2+\sqrt3)$ at the endpoint and
increase. I reproduced both total 23-class errors including the main endpoint
below 0.001973.

The local check uses exact integer roots with final power inequalities, a
256th-root reduction for logs, and a positive geometric tail from the term of
degree 71, with $0\le t<1/10$. The alternative identity
$\pi/4=\arctan(1/2)+\arctan(1/3)$ follows by the addition formula and angle
range. Even and odd partial sums enclose both angles. The downward finite Euler
product over 332,179 selected primes through $10^7$ loses at most one grid unit
per step since each factor is below 1. The integer tail bounds the rest, giving
$C_{\rm quad}<0.02734669$. For the ordinary squarefree product I used the
classical identity $\prod_p(1-p^{-2})=6/\pi^2$. It follows by unique
factorization and the absolutely convergent Fourier series of $x^2$ on
$[-\pi,\pi]$, with constant $\pi^2/3$ and cosine coefficients $4(-1)^n/n^2$ by
two integrations by parts, evaluated at $\pi$. Removing 5, or 2 and 5, gives
the stated products.

The four cases on pp. 10–11 use an even outsider, only odd outsiders and no
even principal, only odd outsiders with an even principal, or no outsiders and
two principal sides. In the second case exactly one odd lift per side modulo
100 is killed by 4 and paid for in full. The other two satisfy both
prime-square hypotheses. In the third case the even principal tests the other
side. The final case uses the opposite multipliers. I reproduced upper ratios
strictly below 0.039999193, 0.038133247, 0.035863147 and 0.029754102
respectively, with positive decreasing corrections. The remaining single-side
case is immediate. Thus the source-only threshold is also covered
mathematically, without assuming any statement about the release numerical
program's operation.

## Checklist verdicts

| Audit item | Verdict and reason |
|---|---|
| Quantifiers and scope, almost all upgraded to all | Clear. The initial six values, full constant-level intervals and the uniform bound cover every positive integer. Both proofs include the diagonal. |
| Circularity, induction presupposing termination | Clear. Each finite step uses the preceding actual coloring. Every list is bounded by the endpoint or a proved product or cube threshold. Root searches use existence and decreasing orders. The infinite argument uses a tail inequality. |
| Circular use of an equivalent claim | Clear. No extremal assertion is assumed. The literature threshold is independent of the finite proof and dispensable in the direct proof. |
| Model and convention changes, convergence of a relaxed or averaged system | Clear. Direct edge exclusion proves the bin obstruction. Ambient supersets and larger capacities are used only as upper bounds with explicit transfer. No convergence substitution. |
| Model-class transport instead of entailment | Axiom-system classification is inapplicable. For the actual transport, clique containment, matching deletion and order-statistic domination prove the needed implications. |
| Finite verification overreach | Clear. The finite endpoints stop at 100000006. The rank rows stop at the threshold. The direct upper estimate beyond the overlap follows from inequalities for arbitrary $N$. |
| Probabilistic or averaging heuristics, correlated samples | Inapplicable. No statistical inference. CRT counts use coprime moduli or a separate exceptional count. Adaptive step choices never certify a row. |
| Exceptional sets dropped from density arguments | Clear for the conclusions. Diagonal collisions, large witnesses, both root signs, 5-divisibility, empty sides and boundary errors are all charged. The unqualified source CRT sentence fails as detailed above. |
| Uniformity over an infinite family, sums and limits | Clear. The cutoff, prime sums and state maxima in the direct proof are independent of $N$. Summable tails have explicit integral bounds. The source envelopes use worst endpoints or proved monotonicity. |
| Extremal conclusions in the claim's own units | Clear. A finite power set has a maximum. Exactly $c(N)$ integers in the 7 class form an admissible set since $7^2+1=50$. The 18 class has $\lfloor(N+7)/25\rfloor\le c(N)$. The upper bounds are on cardinality itself, with strict density comparisons converted by integrality. |
| Consequence sentences | Clear for the stated application. The attaining set gives the requested affirmative answer, also for $N<7$ by the empty set. No uniqueness follows or is claimed. |
| Carry hypotheses actually used by quantified arguments | Clear with the stated qualifications. Every multiplier lies in the actual interval. Only the high portion of the literature progression bound is needed. Coprimality, sign capacity and radical restrictions are explicit above. |
| Composition inherits unproved premises | Direct composition clear. The release explanation needs the normalization and parity arguments above. The numerical term survives, and neither step is required by the direct proof. |
| Computation, exact ranges and arithmetic | Clear for all used computations. I checked the inputs, predicates, widths, endpoints, cutoffs, rational signs and last batches. The separately identified rounded console margins fail as lower bounds. |
| Certified brackets and periodic windows | Clear. Integer roots have a power postcondition, series have positive or alternating remainder control, and rank brackets require exact equality. The formula for unpaired vertices covers the full 25-cycle. |
| Harness legs with no failing input | Clear for used checks. Dropping the first 18 anchor or repeating a target fails the reader. The last-placement change below fails arithmetic. The independent sieve fails if a vertex is missing. Equality and excess fail the uniform strict test. Removing either rank ingredient breaks its comparison. A wrong factor product, truncated table, changed mask bit, smaller required row maximum, or insufficient capacity fails the corresponding check. |
| Reproduction and coverage claims | All five supplied local mathematical checks rerun. Additional checks below. Suffix fixtures have their stated limited scope. The 4096/128 wording and the three printed margins require the noted qualifications. Release execution was excluded. |
| Gates reading caches | Clear. Every needed quantity was regenerated or proved from checked inputs. The streams are witnesses. The transcript is validated, the manifests are comparison targets only, and the row values do not replace computation. In-process memoization is of freshly computed functions. |
| Source and verdict fidelity, verifier quotations | External statements checked at the locators above. The source issues are confined to their actual wording or inference. No earlier verdict was supplied or relied on. Card standing quotations are excluded and reserved for the grader or integrator. |
| Verdict words spelled in full | Satisfied. |

## Independent computational checks

Use the environment at the start. The first two commands are additional
positive checks. The third is deliberately negative. The fourth checks the
source margin error via the inspected local formulas.

**Whole diagonal check.** Compare the union of the vertices named in both
streams plus the forced anchors to a second exhaustive sieve. Below 220000 use
only roots modulo the prime, removing it once on those progression positions
and looking for a second factor. The remaining unmarked cofactor can only fail
by being a nonunit square because $220000^3>N^2+1$. This would detect, for
example, incorrect Hensel lifts or failure to visit isolated large-prime hits.
The command produced 10515898. It checks the final universe independently of
the original lift and record readers. Intermediate ownership and pair checks
were supplied by full replay.

```sh
nice -n 19 python3 -IBu - "$D" <<'PY'
import gzip, sys, struct
from pathlib import Path
from math import isqrt
import numpy as np
D = Path(sys.argv[1])
N = 100000006
seen = bytearray(N+1)
seen[7::25] = seen[18::25] = bytes([1])*4000000
with gzip.open(D/'erdos848_colour_delta_to_100006.bin.gz','rb') as f:
    f.read(12)
    for i in range(4000):
        n = int.from_bytes(f.read(4),'little')
        for v, c in struct.iter_unpack('<IH',f.read(6*n)):
            seen[v] = 1
    assert not f.read(1)
with gzip.open(D/'audit'/'erdos848_sparse_compact_100007_100000006.bin.gz','rb') as f:
    f.read(20)
    for i in range(4000,4000000):
        s, n = struct.unpack('<IB',f.read(5))
        for v, t in struct.iter_unpack('<II',f.read(8*n)):
            assert 25*i+7 <= v <= 25*i+31 and not seen[v]
            seen[v] = 1
    assert not f.read(1)
C = 220000
assert C**3 > N*N+1
roots = [(2,1)]
for p in range(3,C,2):
    if any(p%q==0 for q in range(3,isqrt(p)+1,2)):
        continue
    if p%4==1:
        b = next(j for j in range(2,p) if pow(j,p//2,p)==p-1)
        t = pow(b,p//4,p)
        assert t*t%p==p-1
        roots.extend([(p,t),(p,p-t)])
for lo in range(1,N+1,5000000):
    hi = min(lo+5000000,N+1)
    a = np.arange(lo,hi,dtype=np.uint64)
    a **= 2
    a += 1
    bad = np.zeros(hi-lo,dtype=bool)
    for p,r in roots:
        first = (r-lo)%p
        part = a[first::p]
        part //= p
        bad[first::p] |= part%p == 0
    bad |= np.fromiter((x>1 and isqrt(x)**2==x for x in map(int,a)),
                       dtype=bool,count=len(a))
    assert bad.tobytes() == seen[lo:hi]
print(seen.count(1))
PY
```

**Uniform check.** This version sieves by marking multiples, rounds reciprocal
squares up on a coarser grid and uses the square of a sum minus fourth powers
for the two-witness count. It enumerates ten extra primes per support. The
resulting six integer ceilings are those in the direct-proof table.

```sh
nice -n 19 python3 -IBu - <<'PY'
from math import prod
from fractions import Fraction as F
L = 10**8
flags = bytearray([1])*100001
for i in range(2,317):
    if flags[i]:
        for j in range(i*i,len(flags),i):
            flags[j] = 0
ps = [i for i in range(2,len(flags)) if flags[i]]
q = [p for p in ps if 7<p<=600 and p%4==1]
def up(bag): return F(sum(-(-10**12//(p*p)) for p in bag),10**12)
S = up(p for p in ps if 7<p<=600)
T = up(p for p in ps if p>600) + F(1,100000)
D = 2*up(p for p in ps if p>600 and p%4==1)+F(2,100000)+F(102,100000)+F(41667,L)
B = 2*(up(q)**2-sum(F(1,p**4) for p in q))+F(2*len(q)*(len(q)-1),L)
a = (2-F(384,441))/4+F(1,50)+S/2
Co = a*(2*up(q)-F(1,169))+F(1,338)+F(12000,L)
Ce = 2*up(q)*(S+F(1,9)+F(1,25)+F(1,49))+F(1,169)+F(12001,L)
print(len(q),sum(p<=600 for p in ps))
bounds = []
for v in range(4):
    for y in [1,3,5,7,15,21,35,105]:
        def ratio(k):
            b = (2**v)*y*prod(ps[4:4+k])
            return F(2**(k+sum(y%p==0 for p in (3,5,7))+[0,0,1,2][v]),max(b,L))
        assert prod(ps[4:14])>L
        R = max(map(ratio,range(11)))
        E = T+min(F(91,1000*t)+R*t*(t+F(201,100)) for t in range(20,41,5))
        G = prod((1-F(1,p*p) for p in [3,7] if y%p),start=F(1))
        H = (1-G+S)/50+F(120,L)
        d = 2*H-F(120,L)+(0 if v else G/100)
        bounds.append([d+E, (2*d+E) if v else 0, E if not v else 0,
                       H+F(1,50)+F(122,L)+E if not v else 0,
                       d+E if v and y%5 else 0, H+E if v and y%5 else 0])
p,r,e,b,g,h = map(max,zip(*bounds))
op = Co+B+D
for x in (2*p, 2*p+B, Ce+D+r, b+op, p+h+op, 2*g+e+op):
    print((x*10**9).__ceil__())
    assert x<F(1,25)
PY
```

**Negative last-placement check.** This command should exit 1 at the
multiple-of-four test after processing the entire prefix. It alters no files.

```sh
nice -n 19 python3 -IBu - "$D" <<'PY'
import gzip, io, struct, sys
sys.path.insert(0,sys.argv[1])
import finite as f
raw = gzip.decompress(f.EXT_FILE.read_bytes())
assert struct.unpack('<IBII',raw[-13:]) == (0,1,99999987,3939928)
assert ((25*4390+7)*99999987+1)%4 == 0
f.EXT_FILE = io.BytesIO(gzip.compress(raw[:-4]+struct.pack('<I',4390),compresslevel=1))
a = f.diagonal()
f.extend(a, f.base(a))
PY
```

**Displayed margins.** Each strict inequality tests that the upper-rounded
decimal cannot also be the reported lower bound.

```sh
nice -n 19 python3 -IBu - "$D" <<'PY'
import sys
sys.path.insert(0,sys.argv[1])
import lower as l
from fractions import Fraction as F
b=1040000000
group=l.caps(b,13,l.pr[-1])
pop=23*l.plus(b,4225)
cap=l.orient(b,{s:k//2 for s,k in group.items()},pop,pop,13)
upper,t=l.envelope([(y,n) for x,y,n in l.generic(b,group,128)],cap)
_,tabs=l.census17()
for goal,u in [(40000000,upper),(40000000,max(l.others(1030000000,17,l.pr[-1]))),
               (4000000,max(l.exact17(102000000,tabs)[0],*l.others(102000000,29,31721)))]:
    margin=(goal-u)*10**6
    print(margin.__floor__(),margin.__ceil__(),(margin*10**5).__floor__())
    assert margin.__floor__()<margin<margin.__ceil__()
PY
```

## Verdict and grading

**refutation-failed** for the whole value statement and its application. The
direct proof in the frozen subject survives independently of the structural
supplements. The release's structural inequalities in use also hold with the
explicit derivations above. The unqualified CRT assertion, parity inference,
normalization inference, precision and prefix descriptions, and displayed
margin directions should not be accepted literally. This verdict does not
certify third-party software behavior, every singleton factor label, artifact
provenance, or a formal proof. A distinct grader is responsible for assessing
this report and its independence.
