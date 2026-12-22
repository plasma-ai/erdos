---
name: problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim/grade
title: "Grade of the written-proof review for Problem 931"
desc: |
  PASS on 22 December 2026 for the review of the ordered argument with the
  stated external height premise.
created: 2026-12-22T05:35:19Z
updated: 2026-12-22T05:35:19Z
---

# Grade of the written-proof review for Problem 931

***

**PASS** for `report.md` dated 2026-12-22 05:09:02 UTC. I accept the reviewer's
**refutation-failed** verdict within the mathematical scope and external
premise boundaries below.

**Grader.** Independent mathematical grader, GPT-6. Graded 2026-12-22 05:13:25
UTC. I worked in a fresh context separate from authorship and from the
independent mathematical reviewer (GPT-6). My evidence was restricted to this
packet. I saw no excluded communications, private advocacy, earlier rulings or
sibling results. The reviewer's account of isolation, static source reading and
independent computation fits the supplied extraction. I found no evidence of
exposure or of a change in the subject. I relied on the stated provenance of
the extraction.

**Subject.** `subject.md`, frozen 2026-12-22 04:57:24 UTC, gives the Statement
and Formulation of `wiki/problems/diophantine_problems/E0931/_index.md` and the
Claim of `wiki/problems/diophantine_problems/E0931/claims/2026_12_12_liu.md`. I
compared the report against `verification.md`, `JSP-000773.md`, `power.md`
§§1–3, Appendices A–D and their data in `Erdos-931/`, and the supplied source
excerpts. The seven third-party programs were reading copies only.

The claim concerns every fixed integer pair $k\ge\ell\ge3$ and finiteness of
all nonnegative integer pairs $x+k\le y$ with equal prime supports of the two
consecutive products. This includes adjacency, equal lengths and $x=0$. Each
fixed $y$ bounds $x$, so finiteness of the pairs answers the question about
second coordinates. The report gives the full restatement, individual findings
on both checklists and named patterns, three independent derivations, a
specific attempted refutation, inputs, reproducible checks and limits. No
native premise, batch dependency or second review cycle enters the argument.

## Premise audit

In `height.tex`, Theorem A of the December 2026 height preprint counts each
place once, including intersections. I checked the supplied statement and
conventions only. Over $\mathbb Q$ the rational-point discriminant term is
zero. The marked product of projective lines has a reduced normal-crossing
divisor and log canonical bidegree $(k-1,\ell-1)$. With $\mathcal O(1,1)$,
degree bound one and error $1/4$, equality of supports bounds the truncated
count by $k\log x+O_k(1)$ for $x>0$. Substitution of $\log x\le\log y$ leaves
$(\ell-5/2)\log y\le O_{k,\ell}(1)$ off the proper closed set. The coefficient
stays positive at $\ell=3$. Fixed $x$, including zero, gives the unit equation
$(y+2)-(y+1)=1$ over a fixed finite prime set.

I checked all five excerpts of `venkat.pdf` (2611.00599v1). Section 3.5 needs
the preceding height input. Section 3.1 removes poles and the symmetric
difference of **geometric** marked sets. At a place of good reduction away from
image coincidences, reduction to an unmatched point makes exactly one product
divisible by the rational prime below. Hence Siegel applies on the punctured
normalization. The standard unit equation, Siegel and Riemann–Hurwitz are used
as given in `subject.md`, without proof review. The rational lifts force a
genus-zero component with at most two punctures to be a projective line before
puncturing. Two rational poles bound both denominators of $t$ and $1/t$ by
integrality over the affine image. A nonreal conjugate pair cannot give
unbounded real coordinates.

## Checks on the deductions

- In §4.8 the equal-order specialization gives reduced denominator one. I
  checked the report's substitute for the two results invoked at the end of the
  excerpt. Stochastic contraction bounds the quadratic eigenvalue by one, while
  its excess over one is $(r_1^2-r_2^2)^2/(4r_1^2r_2^2)$. The resulting fixed
  monic quadratic gives cancellation at both poles. With order $d$ per pole, at
  least $2d(k-1)$ marked zeros exceed the remaining pole degree $4d-2$. A
  nondegenerate conic then pairs each grid by reflection about its centre.
  Equal lengths give identical ordered squared distances, forcing zero constant
  after completing squares. Unequal lengths force $k=\ell+1$ even, and the
  first two gaps give squared slope $1/2$, impossible on the ordered branch.
  Thus the review does not rely on the unavailable final results of §4.8.
- For one pole the possible single missing point matters. In the nonaffine
  equal-degree case the extreme complete fibres force equal lengths and the
  reverse trace is at most $2-1/d$ by the off-diagonal count. At length three I
  obtained the same weight bound $4a^2-33a+113-18/a-18/a^2$. It is decreasing
  on $[8/5,2]$ and starts at $52.15875<54$. The affine cases have displacement
  zero or one. Neither permits $y-x\ge k$.
- With total degrees $M,N$, failure of the strict upper slope bound in the
  unmatched case requires at least $kM+1$ second-grid points. Hence all $kM$
  first-grid points are simple and shared. The missing second contribution has
  positive weight. In the exactly matched two-pole case the strictness comes
  from the positive quadratic coefficient of the second trace. These checks
  cover the two zero slacks in Appendix A. For $k\ge13$ the finite inequalities
  with $a>b$ survive deletion of the equality bonus, so a change in that
  indicator cannot invalidate the monotonicity argument.
- The higher differential tests use the local order of each prefactor. In
  Appendix B, stripping $P(f)P(g)$ costs precisely $p+q$ at local degrees
  $p,q$. The remaining $T^i S^j$ costs at least $i+2j$. In C and D, the
  primitive coefficient $F_i/i$ gives the stated infinitesimal action.
  Absorbing derivative signs into the formal second jets preserves their
  weights. The endpoint tests check tied exponent pairs separately. A rational
  root excluded modulo a prime cannot reappear with denominator divisible by
  that prime, since the reduced leading coefficient is nonzero.
- In D, clearing the translations retains the terminal factor of order at least
  $h$. A shift costs at most $c$ in the first variable or $\rho c$ in the
  second. The strict cutoff gives a downward closed family of moments. At fixed
  slack an $\alpha$ collision requires $p\mid r-r'$ and $a-a'=k(r-r')$,
  impossible for distinct terms with $0\le a<kp$. The large-length area
  argument is strict for a positive-area triangle, and the other tail uses
  empty intersections of the closed failure half-lines. These steps justify the
  finite ranges.

## Finite evidence

I inspected and reran all four reviewer checks specified in `report.md` on the
retained inputs with assertions enabled. All exited successfully. None reads
cached verdicts. I checked that the bounds use strict comparisons where needed,
that the jet tests collect every coefficient below the order threshold, and
that the matrix tests require full row rank over the verified prime field. The
divided derivative rows differ by nonzero scalings from the source rows. Full
rank lifts by an integral minor. The projected computation checks both
triangular supports and nonzero pivots. Even $(882+1)100003^2$ is below
$2^{53}$.

| Reviewer check | Reproduced result |
|---|---|
| `bounds.py` | Slacks $0,0,6,4,4,3,2,5,2$. The 85 cubic cases split into 80 counts and five span tests. The three higher identities use 916, 176 and 143 terms. All 410 segment unions and both large-length bounds passed. |
| `jets.py` | The triples use 829 polynomials and 10,849 terms with residual primes 7, 19, 19. The 144 small identities use 678 polynomials and 18,240 terms, including 103 left ends. Of 69 interiors, 62 passed by sign and seven by reduction. |
| `interpolation.cjs matrices` | All 1,624 matrices passed, with 355,341 rows and maximum 882 rows. |
| `interpolation.cjs slopes` | 13,259 length pairs passed the large-denominator count. Translation covered 564,107 slopes and projection covered 2,428, with maximum residual dimension 267. |

I checked the endpoint attack directly in `rank-intervals.json` and
`small-identities.json`. For $(6,4)$ the rank intervals both omit $4/3$.
Removing its singleton would leave a genuine gap. At $5/4,4/3,19/14$ the
singleton slacks are $1/4,1/3,1/7$. I also counted the remaining reduced
fractions independently by Möbius inversion over denominators. The result
$566535=564107+2428$ checks the size of the slope enumeration separately from
the ranks. This is the complete additional count, runnable with `python3 -I -B`
from the directory containing `Erdos-931/`.

```python
import json
from pathlib import Path
D = Path.cwd() / "Erdos-931"
r = json.loads((D / "rank-intervals.json").read_text())
s = json.loads((D / "small-identities.json").read_text())
C = {(k,l) for k,l,*_ in r} | {(k,l) for (k,l,*_),*_ in s}
mu = [0,1] + [0]*210
F = [[] for _ in mu]
for d in range(1,212):
    for m in range(d,212,d):
        if m>d:
            mu[m] -= mu[d]
        if mu[d]:
            F[m].append((d,mu[d]))
pairs = slopes = 0
K = {3:197,4:128,5:89,6:84,7:80,8:85,9:87}
for l in range(3,108):
    for k in range(l+1,K.get(l,234)):
        if (k,l) in C or 2*(l-24)*(k-1) >= l*(12+3*l):
            continue
        pairs += 1
        for q in range(1,2*(l-1)):
            a = max(q, ((k-1)*q-1)//l)
            b = (k*q-1)//(l-1)
            if l>24:
                b = min(b, (3*l+12*q-1)//(2*(l-24)))
            if b>a:
                slopes += sum(u*(b//d-a//d) for d,u in F[q])
assert (len(C),pairs,slopes) == (410,13259,566535)
print(len(C),pairs,slopes)
```

**Limits.** The report warrants the ordered written argument with Theorem A as
an external premise. Its proof, the general two-pole criterion, the
shorter-first problem, formal verification and literal installation or
execution of third-party software remain outside this grade. The supplied
static-reading restriction leaves the source command lines untested. All finite
mathematics used for the verdict was independently executable here.
