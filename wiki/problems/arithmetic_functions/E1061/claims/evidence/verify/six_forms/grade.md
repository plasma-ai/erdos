---
name: problems/arithmetic_functions/E1061/claims/evidence/verify/six_forms/grade
title: "Grade of the focused six-form review"
desc: |
  PASS for the focused review of the six-form estimate with integral offsets
  and its application on one retained plane.
created: 2026-12-22T04:46:47Z
updated: 2026-12-22T04:46:47Z
---

# Grade of the focused six-form review

***

**PASS** under the focused-review provisions of `verification.md`.
I accept the **refutation-failed** finding in [the report](report.md) for
(1) of `six_forms.md` under the stated inverse theorem and Möbius
orthogonality inputs, and for its application to one retained plane.
This grade confers no tier.

## Subject and independence

Independent grader, GPT-6. Examination on 2026-12-22 at 04:27:37 UTC. The
independent reviewer was GPT-6 in a separate context. The record index
identifies the input names used here. I graded [the report](report.md)
(2026-12-22 04:25:04 UTC) against `six_forms.md`, lines 1–526 (04:07:09 UTC),
and the extraction and supplement dated 03:43:50 and 04:07:06 UTC that day. The
report identifies the underlying plane source and its sections. I had no role
in the proof or review. I received no other judgment or working discussion in
this fresh grading context. The reviewer's stated isolation, read set and
exclusions fit the assignment. I found no sign of outside exposure.

My allowed set was those two texts, `subject.md`, `verification.md`, the
premise files, the literature supplement and `proof.pdf` pp. 1 and 3–25. I read
the two texts, the subject, the applicable contract and `literature.md`. I
consulted the following PDF passages, using PDF page numbers.

* `proof.pdf` pp. 3–10, 12–19, 23–25
* `bienvenu.pdf` pp. 2–3, 5–6, 16, 22
* `inverse.pdf` pp. 2–3, 5, 113 and `inverse-erratum.pdf`
  pp. 1–6
* `mobius.pdf` pp. 2–3
* `distribution.pdf` pp. 2–3, 6, 14–15, 61–64 and
  `distribution-erratum.pdf` pp. 1–2, 8–9

The remaining permitted files were included in a line count only.
I excluded Li's PDF p. 2 and all other material. The grade uses
mathematical reasoning. There is no computational premise to rerun.

## Grounds

The review preserves uniformity over all systems in range and measures the
error relative to the full main term. It separately assumes retention, checks
the exact external statements and records the limits of its source inspection.
Its attack with the forms $1+d(n_1+jn_2)$ is substantive. For $d$ a slowly
growing primorial, primes dividing $d$ contribute a product at least
$(\sum_{k\le t}1/k)^6$ when $d$ includes all primes through $t$. Other primes
give a product bounded below absolutely. Thus a relative $o(1)$ error by itself
would give no additive $o(V)$ estimate. I checked the following points
independently.

### Divisor estimates and bounded approximation

Each tuple of at most $2m$ divisors has period at most $R^{2m}$.
With the tuple count, the normalized boundary error is at most
$O_m(R^{4m}\log^m N/H)$ in fixed dimension. In the Euler product
a square has two negative single selections and one positive joint
selection at density $1/p$. Different arguments cost at least two
independent equations. The zeta comparison therefore removes one
factor $1-1/p$ per argument at each $p\mid D$ at zero frequency.
The logarithmic variation on the retained frequencies is
$O_m(\log D/\sqrt{\log R})=o(1)$. The resulting factor
$\rho_D^{-m}$ cancels the normalizations. The single integral gives
$-(-u\chi(u))'(0)=1$ and the square gives $\int_0^\infty(\chi')^2$.
The review correctly flags that $y_i\equiv b_i\bmod D$ is needed.
Integral slopes alone would allow $L(z)=z-1/D$ with $b=1$ and
$y=Dz$. Every actual substitution, including a cyclic wrap, has the
required integer offset inside $L$.

In (4) I tested repeated copies of $T_f$. The factors $f$ can grow,
while the punctured cube estimate bounds $T_f$ itself.
After introducing a common increment and independent shifts, Hölder
uses 31 moments of order 32 and a constant. For each fixed nonzero
vertex the rows in one moment have leading coefficient one and differ
in a binary cube coordinate or a separate shift block. This remains
true over every prime field, even though values can coincide for some
shifts. A smaller divisor cutoff can bound these copies of $f$ for
each fixed moment. The original majorant paired with the separating
polynomial stays fixed. This avoids a dependence of the bounded
approximation range on the polynomial degree. The mixed cube inequality
then transfers a fixed obstruction from $f$ to bounded $g$.

### Interval inverse theorem and the translated progression

On a piece of length $K_I\sim M/16$, each cyclic square discrepancy has
size at most $2(K_I-1)<M$. The supported cubes are exactly integer
cubes. The interval norm to power 32 divides the cube sum by
exactly their count, as follows from the norm ratio in
`inverse.pdf`, pp. 1232–1235 in print, so Theorem 1.3 applies
at $s=4$ to the bounded function. For the missing vertex, the lower
central series has $G_5=1$. Face factors collect by increasing subset
size because a commutator belongs to the union face. Right lattice
reduction in that order preserves previously fixed vertices. Compact
representatives exist in each layer by the adapted basis at printed
p. 478 of `distribution.pdf`. If two lifts agree modulo the
lattice on all proper subsets, their pointwise quotient has lattice
factors there successively. The last factor is trivial. Reflection
and compactness give continuous recovery at zero. This justifies the
finite product approximation. The review inserts it before extending
the smoothed weights by Fourier approximation, so cyclic wraps cannot
invalidate the orbit identity.

For fixed increments there are at most 31 wrap cuts. On each piece
$dl=Dn+a$ leads to the same observable on the extended orbit
$(u^{l/D})^d u^{-a/D}x'$. The congruence characters have total
absolute coefficient mass one. Theorem 1.1 of `mobius.pdf`,
printed pp. 542–543, is uniform in these orbit elements. The review
checks the needed direction $d_{\rm smooth}\ll d_{\mathcal X}$ by
bounding displacement on the compact quotient link by link. An
adapted basis has rational structure constants by polynomial
interpolation of the integral commutator coordinates. Products and
characters thus require only fixed spaces and bounds. The supplied
corrections preserve these theorem interfaces. Summing the partial
summation bounds for $d\ge R^\eta$ costs
$O_J((Y/M)\log^{2-J}N)=o(1)$ for $J>2+2C$ and $Y=N\log^C N$.
This works for the actual shift. Bienvenu's displayed (5.9) only
ranges over reduced representatives. His Proposition 2.1 does state
the relative estimate relevant to (1), with the volume constant
absorbed by increasing $A$ by one. The independent proof does not
use that proposition.

### Return to the original sum

The five weighted Cauchy–Schwarz steps leave $32$ last vertices and
$16$ copies per earlier face. Two independent final variables for
$W^2$ give at most $192$ rows. Distinct supports and unit entries off
$D$ give the required pairwise independence. The three moments imply
$\mathbb E P_6(W-1)^2=o(1)$, so the weight can be removed even
against the unbounded last cube. Splitting the ten coordinates costs
$O(\log^{-35}N\log^{32}N)$ in discarded ends. On full blocks all
vertex shifts remain units modulo $DP$ and the least extended value
is at least $U/2-4DP$. Restricting a coordinate contracts the full
box norm by averaging a different coordinate first to form a square.
Renormalization costs just $5^{10/32}$ per vertex. Each block estimate
is averaged with its probability.

The error per residue class relative to its area term is
$O((ND+D^2)/V_0)=o(1)$. Counting good classes cancels $\rho_D^{-6}$
and preserves the relative error. The omitted product is $1+O(1/w)$.
The uniform positive lower bound absorbs the additive boundary and
trimming errors. No uniform upper bound or quantitative inverse
theorem is required.

### One retained plane

I checked the rows in (3.2)–(3.7) against the report's determinant
expansion. For example $508\ell_6=E(-\beta,-\gamma)+(-U,V)$ in
its local notation, with $E=31V-15U$. This gives
$508\det(\ell_2,\ell_6)=(\alpha+\beta-\gamma)U$ and the simultaneous
zero-form criterion $U=V=0$ for $x_6$ away from $Wq$. The smallest possible
$31\alpha\gamma-\alpha-\beta(462\gamma+1)$ on the closed box is
$31Z^3-925Z^2-2Z>0$. The lattice change preserves nonvanishing.

The first projected congruence has index $q$. The next has index $q$
again because $\widetilde\varphi(v_2)=-6930B^2$ is a unit modulo $q$.
At $p\mid q$ lifting $qv_2$ before reducing produces precisely that
unit as its change in $y_2$. The other direction has change $-31/B$
in $\lambda$. Multiplying both by the final index $\delta\mid508$
preserves their rank. Condition (5.3) therefore applies on the full
reduced plane. At $p\mid W$ the witness gives numerator
$31\cdot3916+16=508\cdot239\bmod W$, so division preserves the
claimed residue modulo $P_0$. Both $239$ and $3917$ are units there.
At all remaining primes the lattice map is invertible and (5.4)–(5.6)
exclude the three possible zero forms. The union bound costs at most
$6p<p^2$ away from $W$.

The area in lattice coordinates is $3\cdot10^{-5}T^2/(465q^2\delta)$.
Basis reduction gives a bounded inverse and coefficients
$O(Z^2q^2)$. With $N=\lceil C_1T\rceil$ and $q,Z\le\log^\tau T$,
the lower value bound $\gg ZT$ and the exponents in (7.7) suffice.
Dividing by the maximum weight costs $O_\tau(\log^6 T)$.
The fifteen collision lines cost $O(T)$ altogether, negligible
uniformly against $T^2/(q^2\log^6 T)$. Equation (8.2) gives
$\log T=\tfrac12\log Y+O_\kappa(1+\log\log Y)$, so $\tau=\kappa+1$
suffices.

## Limits

I checked source statements and their use. I did not verify the deep
proofs or errata in full, or Bienvenu's general proof. The report
warrants the conditional estimate and the stated count given one
retained plane. It supplies no conclusion about existence or abundance
of planes, their combined count, later arguments or Problem 1061 as a
whole. This grade assesses the supplied snapshot only. I did
not check archival placement in an ordinary clone.
