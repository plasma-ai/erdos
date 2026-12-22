---
name: problems/integer_sequences/E0848/claims/evidence/verify/whole_claim/grade
title: "Problem 848 — grade of the whole-claim review"
desc: |
  PASS for the whole written review, with independent reruns and a further
  calculation of the six uniform bounds.
created: 2026-12-22T06:23:28Z
updated: 2026-12-22T06:23:28Z
---

# Problem 848 — grade of the whole-claim review

***

**PASS** for the report's verdict **refutation-failed** on the complete
extremal value and its application.

**Record.** Independent mathematical grader (GPT-6), 2026-12-22 06:18:13 UTC.
The graded report is
`wiki/problems/integer_sequences/E0848/claims/evidence/verify/whole_claim/report.md`,
examined as `report.md` in the isolated extraction. The independent
mathematical reviewer (GPT-6) completed it on 2026-12-22 at 06:11:05 UTC. The
freeze was 2026-12-22 at 05:57:30 UTC. I use the statement, proof, release
version and inputs identified under Subject there, including the local
derivation and seven programs at the proposed
`wiki/problems/integer_sequences/E0848/claims/evidence/assets/whole_claim/`
root.

**Independence and contract.** I had a fresh grading context, separate from
authorship and review, and no role in preparing either. I used only the
supplied directory. The assignment specifies refutation, the exact convention
and mathematical cut, premise list, reading limits and evidence home. It
contains no prior assessment or private advocacy. The reviewer's isolation
statement, allowed and actual readings and report content are consistent with
this cut. No evidence of excluded exposure appeared. The restatement preserves
all quantifiers. The checklist addresses every required item with reasons. The
three independent derivations, concrete attack, exact computations, premise
interfaces and stated limits support the verdict. This is a single claim. I
find no native claim consumed, pending premise, circular reliance or separate
batch order. I found no earlier ruling quoted as evidence.

## Exact statement and finite computation

For every integer $N\ge1$, maximize $|A|$ over subsets of $[1,N]$ with $ab+1$
nonsquarefree for all $a,b\in A$, including $a=b$. A maximum exists. The class
$7\bmod25$ has exactly $\lfloor(N+18)/25\rfloor$ members, and $7^2+1=50$
handles **every** product modulo 25. Below 7 it is empty, and none of the six
diagonal values has a repeated prime. The class $18\bmod25$ has
$\lfloor(N+7)/25\rfloor$ members. The application asks only whether the 7 class
attains the maximum. There is no uniqueness assertion.

I inspected all local mathematical programs and reran the five supplied checks
and all four report checks under the report's environment. All positive checks
completed successfully. I verified that only the two independently decoded
streams serve as finite coloring inputs. Eligibility follows from the diagonal.
For an odd prime $p$, a root forces order four, and the correction $k$ solves
$2rk=-(r^2+1)/p\bmod p$. There are exactly two lifts with opposite signs. The
sieve includes $p^2>N$ up to $p=N$. The report's separate sieve removes prime
factors once at their positions modulo $p$. Its residual square test is
exhaustive by $220000^3>100000006^2+1$. It agrees on all 10,515,898 vertices.

Each base transition includes every newly eligible vertex exactly once.
Nonreceiving bins only shrink. The compact steps preserve the anchor
permutation and admit only fresh outsiders in empty slots. The new bin, any
swapped bin and all receiving bins exhaust possible new conflicting pairs. In
the product test, $w=v/p\bmod 2^{64}$ for odd $p$ is the true quotient
precisely when $pw<2^{64}$. Below the next prime's cube, a residual with a
repeated factor must be a nonunit square. I obtained 5,600,234 distinct base
values $ab+1$, 3,996,000 subsequent steps, 1,379,312 swaps, 2,513,387
placements and 14,458,371 affected pair occurrences. The last-target mutation
to 4390 passed the structural checks up to the final arithmetic batch and
exited 1 at the multiple-of-four assertion, as
$109757\cdot99999987+1\equiv0\bmod4$. The positive stream passed that batch and
the final census. A bin contributes at most one member of an admissible set.
Restriction from $25i+6$ covers every $N\in[25i-18,25i+6]$ for
$1\le i\le4000000$. This overlaps the next argument in seven integers.

## Uniform calculation

Rosser–Schoenfeld (1962), printed p. 69, (3.6) in `prime-count.pdf`, gives
$\pi(x)<1.25506x/\log x$ for $x>1$. I checked the statement and use it as a
literature premise. At $N\ge10^8$, $N/200\ge2^{18}$, $N/40\ge2^{20}$ and
$\log 2>0.69$ imply the two stated ratios. The diagonal tail above $N/200$ has
at most $40000+1600+64+2=41666$ occurrences. Write $x^2+1=mq^2$. The quotient
of two distinct positive solutions $x+q\sqrt m$, larger divided by smaller, is
$v+w\sqrt m>1$ with integer coefficients and norm 1. Here $w>0$ and $v\ge3$,
since $v=2$ would force $m=3$, impossible modulo 3. Multiplication and
$q\sqrt m>x$ show that successive first coordinates grow by a factor greater
than 5. If a solution of index $j$ from zero exists, the first solution has
$x\le N/5^j$ and $q>N/200$. Thus $m<40000/25^j+40000/N^2$, giving the stated
integer counts.

For $ba+1=mr^2,\ r>N/t$, $m$ is a unit modulo $b$. Counting root classes modulo
$b$ and summing $1+\sqrt{(bN+1)/m}/b$ through $(bN+1)t^2/N^2$ costs at most
$\rho(b)(t^2+2.01t)$. For a collision of product and diagonal witnesses $q$,
$w^2+1\equiv zw+1\equiv0\bmod q^2$ forces $z=w\bmod q^2$. Ordinariness
therefore permits only one colliding sign. For odd $z,w$, that sign costs at
most half its progression plus an endpoint, replacing its ordinary coefficient.
Counting 4 first leaves only the other odd residue for the 3 and 7 union. The
120 endpoints per sign cover the full inclusion-exclusion and union counts. The
six rows cover empty sides too. Each large product allowance covers a union
with a fixed multiplier. In the last row there are three separate allowances,
two for opposite even principal multipliers and one for the odd outsider.

I independently reduced the calculation to 16 cases. For each odd support and
fixed number of extra prime factors, moving the truncated exponent of 2 from 1
to 2 or from 2 to 3 doubles the root bound and at most doubles the denominator.
Thus exponent 3 dominates all even states. The first eight primes above 7 have
product above $10^8$, after which each further factor decreases the ratio. For
the tail beyond 30000 I integrated $x^{-2}$ over intervals ending at successive
admissible integers, of width 2 for odd integers and 4 for integers congruent
to 1 modulo 4. This gives the denominators in the code. The six ceilings, in
report order and units of $10^{-9}$, were 38,107,164, 38,432,362, 31,643,048,
39,237,869, 39,400,823 and 39,885,435. Each is strictly below 40,000,000.
Integrality gives the desired floor bound. A single principal side without
outsiders is bounded directly by its class size.

This independent check runs with Python 3.13, with assertions enabled.

```sh
nice -n 19 python3 -IBu - <<'PY'
from fractions import Fraction as F
from math import ceil, isqrt, prod

L = 10**8
primes = [n for n in range(2,30001) if all(n%i for i in range(2,isqrt(n)+1))]
def up(ps):
    return F(sum(ceil(F(10**11,p*p)) for p in ps),10**11)

S = up(p for p in primes if 7<p<=600)
tail = up(p for p in primes if p>600) + F(1,2*29999)
D = 2*(up(p for p in primes if p>600 and p%4==1)+F(1,4*29997)) + F(102,100000) + F(41666,L)
qs = [p for p in primes if 7<p<=600 and p%4==1]
assert len(qs)==50 and sum(p<=600 for p in primes)==109
Q = up(qs)
B = 4*sum(F(1,L)+F(1,(p*q)**2) for p in qs for q in qs if p<q)
a = (2-F(8*48,9*49))/4 + F(1,50) + S/2
assert 0<a<F(1,2)
Co = 2*a*Q + (F(1,2)-a)/169 + F(12000,L)
Ce = 2*Q*up(p for p in primes if 2<p<=600) + F(1,169) + F(12001,L)
X = Co+B+D
data = []
assert primes[:4]==[2,3,5,7] and prod(primes[4:12])>L
for u in (1,8):
    for m in range(1,106):
        if 105%m:
            continue
        o = sum(m%i==0 for i in (3,5,7))
        R = max(F((4 if u>1 else 1)*2**(o+k),max(L,u*m*prod(primes[4:4+k])))
                for k in range(9))
        G = prod(F(p*p-1,p*p) for p in (3,7) if m%p)
        d = (1+S-G*(1 if u>1 else F(3,4)))/25 + F(120,L)
        h = (1+S-G)/50 + F(120,L)
        E = min(tail+F(91,1000*t)+R*(t*t+t*F(201,100)) for t in [20,25,30,35,40])
        data.append((u,m,d,h,E))
p = max(d+E for u,m,d,h,E in data)
r = max(2*d+E for u,m,d,h,E in data if u>1)
e = max(E for u,m,d,h,E in data if u==1)
b = max(h+E for u,m,d,h,E in data if u==1) + F(1,50) + F(122,L)
f = max(d+E for u,m,d,h,E in data if u>1 and m%5)
g = max(h+E for u,m,d,h,E in data if u>1 and m%5)
cases = [2*p,2*p+B,r+Ce+D,b+X,p+g+X,2*f+e+X]
assert len(data)==16 and max(cases)<F(1,25)
print([ceil(x*10**9) for x in cases])
PY
```

## Source comparison and limits

I read the extracted paper, all nine mathematical notes, the cited external
statements, the high-range argument and selected release text for the
arithmetic, census and interval claims. I checked the following distinctions.

- The squarefree cross graph is bipartite. Each matched edge removes at least
  one available vertex. König's equality in `edmonds.pdf`, §5.0, gives the
  exact independence number if needed. For $t$ selected anchors, the least of
  their bounds cannot exceed the ambient $t$-th largest bound. This remains
  valid under coordinatewise score inflation, extra candidates and upward
  grouping. A translated pair with two linear hits and nonsquarefree $x(x+d)+1$
  costs two. For $N\ge d=25j+11>0$, the unmatched count is
  $2j+\lfloor(N+18)/25\rfloor-\lfloor(N+7)/25\rfloor$, with maximum $2j+1$.
- I reproduced the 13 and 17 censuses, the 1,439,686 selected rows, the 61
  exceptional anchors, 183 mask comparisons and 709 active prefixes. Repeated
  prime labels are proved prime and removed to full multiplicity. The residual
  squarefree test rules out hidden repeated primes. The regenerated masks
  determine actual prefix counts. The exact 37 maxima and ranks agreed. The
  next sets of 20, 43 and 42 rows also passed. At $r=5$ the restricted residue
  count would overcharge the exclusions. The report's $z=99,q=17$ example has
  100 periods of 169 progression positions with 167 survivors per period,
  exceeding 15,373. I checked the raw branch in the source. I also checked the
  128-rank adaptive setting and the upward decimal rounding of the three
  claimed lower margins. The reported strict integer brackets agree with my
  rerun.
- In the generalized Pell estimate, the results in `milne.pdf` (Theorems 3.7,
  3.29, 3.34 and Propositions 4.1–4.2) apply in the full quadratic ring of
  integers for nonsquare $m$. An exact prime power $p^e$ in the positive norm
  permits at most $e+1$ ideal exponent choices. For distinct totally positive
  generators of one ideal, larger divided by smaller is a unit of norm 1 and
  integral trace greater than 2. This gives growth greater than 2. Square $m$
  is covered by ordinary divisor pairs. In the long-range proof, dividing $B^2$
  by $N$ does not give an upper bound of $B$. The report correctly uses
  $m\le2N^2/Y^2$ before dividing. Above odd capacity, an even entry among the
  top $t$ bounds the last score regardless of its parity. I reproduced the
  1,255 overlapping rows and both removal controls.
- Theorem 1 on p. 2 of `sothanaphan.pdf` covers the identical
  diagonal-inclusive condition at and above $264\cdot10^{15}$. I checked the
  progression and negative Pell arguments in the range used and the local
  numerical enclosures. The support restriction on the signed Euler sum,
  positive representatives, integral splitting parameters and admissibility
  justify the bounds as used. The decreasing progression envelope suffices from
  that threshold. The four upper ratios are below 0.039999193, 0.038133247,
  0.035863147 and 0.029754102. No appeal to the lower range of the source
  corollary is needed.

The direct argument alone establishes the full value and hence the application.
The supplementary computations support the structural bounds with the report's
qualifications. I do not certify the unqualified intermediate source
assertions, all singleton labels, descriptive tie keys or third-party software
behavior. I did not execute release programs, authenticate the external
editions, reconstruct the general literature theorems, check formal proof
artifacts, or inspect live repository standing or publication. This grade
covers the supplied frozen material. The proposed paths identify it for
retention.
