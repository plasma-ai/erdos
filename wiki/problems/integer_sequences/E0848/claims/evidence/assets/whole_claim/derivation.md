# Endpoint colorings and an all-large-integer bound

## Attribution and scope

The [v0.1-candidate release](https://github.com/ipitchford/erdos-848-all-n/tree/56b27ae765f04195dc867db5e1c52750d5f721ae)
of 28 July 2026 credits OpenAI Codex with the proof and software and
Ian Pitchford with project leadership and publication. Its two coloring
certificates, endpoint argument and principal classes are used here.
The uniform argument below and uniform.py are local GPT-6 mathematical
work. The local finite.py adapts the local GPT-6 sieve and vectorized
trial division, with a separate strict decoder and explicit checks of
all affected bins. The proof below is a proposed route to the same
value statement. It does not assert correctness of all release programs
or uniqueness of the maximizing set.

For each positive $N$ write $c(N)=\lfloor(N+18)/25\rfloor$.
There are $c(N)$ integers in $[1,N]$ congruent to 7 modulo 25,
and the product of any two plus one is divisible by 25, even on
the diagonal. We seek the reverse size inequality.

## Finite proof object

A candidate is an integer $a$ with some prime square dividing $a^2+1$.
Any admissible set uses only candidates. Within each bin of a coloring
require $ab+1$ squarefree for all **distinct** members. At most one
member of each bin can then be used. The six diagonal values before
7 are $2,5,10,17,26,37$, all squarefree. For $i\ge1$ it suffices
to check $i$ bins at $N_i=25i+6$, since $c(N)=i$ from $25i-18$
through $N_i$.

In finite.py the sieve runs through $N_{4000000}$. Every prime witness
is at most the candidate, cannot be 2 and must be 1 modulo 4 by the
order of a unit squaring to $-1$. For each such prime $p$ an element
of order four is obtained among the powers $a^{(p-1)/4}$ by cyclicity.
For a root $r$ modulo $p$, write $h=(r^2+1)/p$. The correction
$r+p(rh/2\bmod p)$ is a root modulo $p^2$ by expansion. Its negative
gives the other root. These are exhaustive by invertibility of $2r$.
Both progressions are marked, without restricting $p^2$ to the range
of the sieve.

All integer fields in the two decompressed streams are little-endian.
Every fixed field and counted payload must be present in full, with
nothing left over after the required number of rows. In the base
stream the eight-byte zero-padded E848D1 marker is followed by the
32-bit count 4000. Each row has a 32-bit count and that many six-byte
vertex/color pairs (32 and 16 bits). The checker requires exactly one
update for each new candidate, permits other updates only on covered
vertices and checks the number assigned against the cumulative sieve.
At each endpoint it checks every pair of every receiving bin in its
updated state. A nonreceiving bin can only shrink. These checks can be
pooled by the integer $ab+1$ since the property depends only on it.

The last base coloring must consist of bins $i$ with $x_i=25i+7$,
one anchor $y_i$ from the class 18 modulo 25 and at most one outsider
$z_i$. Bins are indexed from zero. Coverage and disjointness imply
that the $y_i$ exhaust those anchors without duplication.

In the compact stream the eight-byte zero-padded E848C3 marker is
followed by the base index, end index and difference as 32-bit fields.
For each $4000\le i<4000000$ create bin $i$ with anchors $25i+7$
and $25i+18$. A 32-bit swap code is zero or one more than an old
index whose second anchor is exchanged with the new one. The next
byte $k$ specifies exactly $8k$ bytes of 32-bit pairs. Require the
decoded first coordinates, in order, to equal the sorted list of
**all** candidates in $[25i+7,25i+31]$ except the two anchors.
Second coordinates must be distinct empty outsider slots in bins
$0,\ldots,i$. These conditions preserve the permutation and admit
every candidate exactly once. Check every distinct pair in the new
bin, the swap bin if present and all placement targets after the
entire transition. The union removes duplication only within this
step. Every other bin is unchanged. The final nonempty batch must
be tested. Finally consume the entire diagonal bitset once by the
final bins, checking residues, no repetitions and no remainder.

For the pair predicate first reject multiples of four and remove
a single factor two if present. For each odd prime $p$ and unsigned
64-bit $v$ compute $w=v p^{-1}\pmod{2^{64}}$. The condition
$w\le\lfloor(2^{64}-1)/p\rfloor$ is equivalent to divisibility,
since then $pw$ is representable and equals $v$. In the other
direction the exact quotient is in that range. Remove a factor
once, rejecting a second. At any checkpoint before prime $p$ a
residual below $p^3$ has at most two prime factors with multiplicity.
Only a square other than one fails. The code tests the upper limit
of the prime list against the largest possible query. Integer
products are formed before conversion into unsigned arrays.

## Uniform estimate

For $N\ge L=10^8$ measure populations as fractions of $N$. Call the
7 and 18 classes modulo 25 the two sides, and other members outsiders.
Set $H=600$, let $Q$ consist of primes $13\le q\le H$ congruent
to 1 modulo 4, and let $S=\sum_{7<p\le H}p^{-2}$. All sums with
prime indices below are over primes. The exact comparisons in this
section are the proposed computations in uniform.py.

For prime counting use Rosser–Schoenfeld (3.6),
$\pi(x)<1.25506x/\log x$ for $x>1$. Since
$\log 2>2/3+2/81>0.69$ from the logarithm series at $1/3$,
the ratio $\pi(x)/x$ is below $0.102$ at $x=N/200\ge2^{18}$
and below $0.091$ at $x=N/t\ge2^{20}$ for $20\le t\le40$.
After 100000 the sum of inverse squares is bounded by the integral
over the remaining integers, giving $1/100000$.

### Diagonal populations

Outsiders cannot have diagonal witness 5 since its two roots are
precisely the two sides. Those with at least two distinct witnesses
in $Q$ cost at most
$$
 B=4\sum_{p<q\text{ in }Q}\left((pq)^{-2}+1/L\right).
$$
Use the four pairs of root choices and one endpoint per progression.
Those with a diagonal witness above $H$ cost at most
$$
 D=2\sum_{q>H,\ q\equiv1\bmod4}q^{-2}+2(0.102)/200+
 \frac{25\cdot200^2}{24L}.
$$
Indeed through $N/200$ count both progressions per prime. Above
that cutoff write $a^2+1=mq^2$. Then $1\le m\le40000$ by
integrality, and $m$ cannot be square. For fixed $m$, divide the
larger of two numbers $a+q\sqrt m$ by the smaller. Both have norm
$-1$, so the quotient is $v+w\sqrt m>1$ of norm one with integer
coefficients and $w>0$. If $v=2$, then $mw^2=3$, impossible since
$a^2+1$ is never divisible by 3. Thus $v\ge3$ and the ratio
exceeds 5. Multiplying out shows that the ratio of the positive
$a$'s is even larger, since $mq/a>\sqrt m$. If the solution
indexed $j$ from zero exists then
$m<40000/25^j+40000/N^2$. The numbers of possible $m$ for
$j=0,1,2,3$ are at most $40000,1600,64,2$, with none later.
Their sum is at most $25\cdot200^2/24$.

### One multiplier

For fixed $1\le b\le N$ let $E$ bound the fraction of **all** $a$
with $ba+1$ divisible by a prime square above the cutoff on primes
$H$. Through $N/t$ use at most one progression per prime. Beyond
that, $ba+1=mr^2$ requires
$m\le M=(bN+1)t^2/N^2$ and $mr^2\equiv1\bmod b$. There are at
most
$$
 \rho(b)=2^{\omega(b_{\rm odd})+\max(0,\min(v_2(b),3)-1)}
$$
root classes. At odd prime powers use the two simple unit roots
when they exist. At powers of two two odd roots have product of
their sum and difference divisible by the modulus. One factor
has 2-adic valuation exactly one, so relative to one root all roots
are congruent to it or its negative modulo half the modulus. This
gives at most four for exponents at least three and directly one
or two for exponents one or two. Use CRT, including $b=1$.

For each $m$ the count per class is at most
$1+\sqrt{(bN+1)/m}/b$. There are at most $t^2$ integers $m$
by integrality and $\sum_{m\le M}m^{-1/2}\le2\sqrt M$. Hence take
$$
 E=\sum_{r>H}r^{-2}+
 \min_{t=20,25,30,35,40}\{0.091/t+R(t^2+2.01t)\}
$$
for $R\ge\rho(b)/N$, using $2(1+1/(bN))<2.01$.

Classify the multiplier by $v=\min(v_2(b),3)$ and divisibility by
3, 5 and 7. For a given number $j$ of further distinct prime factors,
$b$ is at least the product $a$ of $2^v$, the indicated small odd
primes and the first $j$ primes above 7. Maximize $\rho/\max(a,L)$
over $j$ to get $R$ for this state. Once $a\ge L$ each additional
factor multiplies that ratio by at most $2/11$. This gives 32
finite calculations independent of $N$.

### Small witnesses and the final split

For a member of one side tested against an outsider or opposite side
member $b$, the prime 5 cannot witness the product condition, since
the only possible residue of its partner would be the same side.
Put $G=\prod_{p=3,7;\ p\nmid b}(1-p^{-2})$ and put $F=G$ if $b$
is even, $F=3G/4$ otherwise. A single side costs at most
$d=(1-F+S)/25+120/L$ for witnesses through $H$. If counting only
odd members with even $b$ use $h=(1-G+S)/50+120/L$. Apply
inclusion-exclusion for 2, 3 and 7 when invertible, and union
bounds for the other primes, all by CRT. The number of endpoint
errors is at most seven plus the number of primes above 7 through
600. For odd $b$ and two odd-only sides, one class modulo 100 per
side is accounted for by 4. On the two other odd classes use the
3 and 7 union and $S$. This gives $1/50+h+122/L$ together, the
extra allowance covering two more endpoints and the second set of
progressions.

Call an outsider ordinary if it has at most one witness in $Q$.
Fix an ordinary outsider $z$. For another outsider $w$ (allowing
$w=z$), let $q\in Q$ witness the diagonal of $w$ and $r\le H$
witness $zw+1$. If $q=r$ then $z=w\bmod q^2$. At most one prime
and one sign can have this collision by ordinariness. With even
$z$ count both signs for each $q$ and all odd $r\ne q$ by CRT,
then add the collision possibility. An upper bound is
$$
 C_e=2\sum_{2<r\le H}r^{-2}\sum_{q\in Q}q^{-2}
        +1/169+(100\cdot120+1)/L .
$$
With odd $z$ count only odd $w$. At a fixed sign, modulo 4 one
class qualifies. On the remaining odd class use the 3 and 7 union.
Count 5 and the primes above 7 on the odd progression as a whole.
For any impossible event among 3 and 7 one may enlarge it to an
arbitrary residue class before inclusion-exclusion. This costs
$$
 a=1/4+(1-(8/9)(48/49))/4+1/50+S/2
$$
times the sign density $1/q^2$, plus at most 120 endpoint errors.
For the single possible collision sign allow all odd members in
that sign instead. With $|Q|=50$ this gives
$$
 C_o=2a\sum_{q\in Q}q^{-2}+(1/2-a)/169+100\cdot120/L .
$$
Including the positive numerical term for $r=q$ in a union bound
over distinct primes is harmless once collisions are treated separately.

Take maxima over applicable states for each expression below. Each
$E$ pays for **all** large product witnesses with one multiplier,
including outsiders constrained by that multiplier. The expressions
to compare strictly to $1/25$ are as follows.

1. Without outsiders, one side alone has at most $c(N)$ members.
   If both are occupied use $2\max(d+E)$ by opposite multipliers.
2. If outsiders exist but none is ordinary use $2\max(d+E)+B$.
3. Given an ordinary even outsider use $\max_{\rm even}(2d+E)+C_e+D$.
4. Otherwise fix an ordinary odd outsider. All even outsiders cost
   at most $B$. Include $B+C_o+D$ in each remaining case.
   If neither side has even members add
   $\max_{\rm odd}(1/50+h+122/L+E)$.
   If exactly one side has even members bound it via the outsider
   and the other via an even member of the first, adding
   $\max(d+E)+\max_{\rm even,\ 5\nmid b}(h+E)$.
   If both sides have even members add
   $2\max_{\rm even,\ 5\nmid b}(d+E)+\max_{\rm odd}E$,
   since here both side estimates use opposite even multipliers
   and neither includes the outsider's tail.

An integral size below $N/25$ is at most $c(N)$. The two proof
ranges overlap on $[100000000,100000006]$.
