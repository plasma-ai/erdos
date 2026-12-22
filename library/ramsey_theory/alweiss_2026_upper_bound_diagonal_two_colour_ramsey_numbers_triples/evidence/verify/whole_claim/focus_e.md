---
name: ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/evidence/verify/whole_claim/focus_e
title: "Focused review of the scale choices, refinement and applications"
desc: |
  Conditional check of §§13 and 1 on parameter choices, the
  induction, rounding and the two deductions for triples.
created: 2026-12-22T04:05:47Z
updated: 2026-12-22T04:05:47Z
---

# Focused review of the scale choices, refinement and applications

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the material on 2026-12-22
UTC in a fresh context isolated from authorship, prior reviews and other
reviewers. The task was to break the deductions in §§13 and 1, including the
consequence on p. 1 and the two applications. The subject was frozen at
2026-12-22 03:46:01 UTC.

- The common result is in §1 of
  [*An upper bound for diagonal two-colour Ramsey numbers of triples*, Hexagon 2612.02598v2, 19 December 2026](https://hexagonmath.org/pdf/2612.02598v2),
  pp. 1–7, with the closing argument in §13, pp. 63–68. I used the supplied
  original print and the statement and proof pointer in
  `library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1.md`, lines 13–32.
- For 562 I used `wiki/problems/ramsey_theory/E0562/_index.md`, lines 26–61, and
  `wiki/problems/ramsey_theory/E0562/claims/2026_12_16_alweiss.md`, lines 33–38.
- For 564 I used `wiki/problems/ramsey_theory/E0564/_index.md`, lines 26–48, and
  `wiki/problems/ramsey_theory/E0564/claims/2026_12_16_alweiss.md`, lines 33–38.

I read the frozen extracts, premise boundaries, applicable focused-review and
audit provisions of `docs/verification.md`, the print and all three supplied
historical extracts. These were the allowed materials. I used no outside search,
excluded communications, working versions or other reports. The sources stayed
fixed. This is a mathematical check with no computational premise.

**Finding.** I found no failure in these deductions conditional on the internal
results below. In particular I could not force a dependence on the global
duration, a higher power of the actual displacement $R$, or a factor depending
on $t$ in the leading coefficient of $d$ that would spoil the iteration. This
assessment does not verify the intervening proofs as a whole.

## Scope of the implication

For every $N\ge n\ge3$ and a red-blue colouring of the triples with no blue
$n$-set, take integers $q\ge1$, $t\ge(100nq)^{10}$ and arbitrary real
$d_*,H_*,R_*\ge1$. Lemma 1.2, pp. 1–2, requires one increasing family of pair
weights at each pair of base laws, containing 1, with common log cap
$\Lambda_*=(100+t+d_*)^C$. It must work for every list of at most $q$ simple
pair graphs, integer $2\le a\le n$, input probability $\pi$ and
$1\le d\le d_*,1\le R\le R_*$. Here and below $C$ is absolute and logs are
natural.

Theorem 1.1 asks for an absolute $C$ such that for every sufficiently large
integer $n$, the least $N$ forcing a monochromatic $n$-set in every red-blue
colouring of the triples of $[N]$ satisfies $\log\log N\le C(\log n)^3$.

The outputs are a law $\mu$, a partition of each graph into active pairs and at
most $n$ children, and $a$ fixed laws $\rho_i$ per extension child. The output
laws have log cost at most (1.3) against $\pi$, including support. Admissibility
means $\lambda\le e^R\mu$. Active mass must be at most $(100t)^{-100}$ for two
independent draws from each admissible law. Under any product of $a$ admissible
laws, each sparse child's red clique mass with any weight product (1.1) at $d$
must be at most $e^{-d}$. For each extension child and any such list there must
be a weight product at $B_{\rm ext}=n^Cd+t^C$ involving only pairs touching the
new positions. Outside independent old-tuple mass $e^{-H_*}$, each red child
clique must give at least $e^{-B_{\rm ext}}$ weighted parent-clique mass in the
independent new laws. Cliques require distinct vertices. Weights are
unnormalized. These quantifiers are strong enough for §1.

I checked the closing deductions in detail. I read §§2–12 for their hypotheses,
conclusions, scale dependence and rules of use. I assume the internal counting
and deletion estimates of §2 (2.1–2.3), the fitting, optimization and transfer
results of §§3–7 (3.1, (3.3)–(3.4), 4.1–4.3, 5.1–5.3, 6.1, 7.1–7.2), the trial
and testing results 8.1–8.3, 9.1 and §9.2, 10.1, 11.1–11.2 and §11.3, and the
validity of the local actions and termination in §12 including 12.1. I checked
their interfaces to the scales and history estimates below. Their internal
arguments, including the experiments and the termination game, do not receive
independent full-proof coverage here. Neither Lemma 1.2 nor Theorem 1.1 is an
external premise.

## Can the costs be chosen in the required order?

**Actual cost versus uniform caps.** In §13.1, pp. 63–64, write
$A=100\log(100t)$ and $S_0=100+t+A+d_*$. The constants in (2.12),
$\delta_*=(1000t)^{-6}$, $\tau_0=(1000t)^{-80}$ and the profile tolerances on
pp. 47, 49 and 52 all have polynomial reciprocals in $t$. In particular
$e^{-A}=(100t)^{-100}$, so the batch size, number of positions and reciprocal of
$u$ on p. 49 are polynomial in $t$. The number of choices $N_1$ there can be
much larger. The last deletion on p. 50 only needs additive precision
$e^{-A}/(100N_1)$, whose negative log is polynomial in $t$.

In (8.12) the tuple costs $d$ once and each inserted pair costs at most $d+1$ by
(8.9). Equations (9.3), (9.5), (10.2) use the energy at promotion once,
including for a deferred first arrival. Thus (12.1) allows

$$
C_{\rm ins}=(1+\tbinom a2)d+t^{C_1}(1+\log(D+2)),\qquad
A_0=20(C_{\rm ins}+1).
$$

With $C_{\rm pr}$ as on p. 63, the right side of (12.2) is at most a fixed
polynomial in $t$ times $1+d+\log(D+2)$. Substituting $D=t^{C_D}(1+d)$ bounds
the log by $C_D\log t+2+\log(1+d)$. A sufficiently large fixed $C_D$ works
uniformly, including $d=1$. Use the actual $D$ for (8.5). Then (11.2) needs at
most

$$
40n^3(1+\tbinom a2)d+w(1+\log(1+d))
$$

with $1\le w\le\operatorname{poly}(t)$. The tangent inequality at $w$ gives
$w\log(1+d)\le w\log(1+w)+d$. This pays the whole expression with $n^Cd+t^C$.
Using $D_{\max}$ in this last logarithm in place of $D$ would lose the desired
independence from $d_*$.

**Order of tolerances.** For common requirements use $D_{\max}=t^{C_D}(1+d_*)$.
In (2.4) the triple cap is $4D+40$. The middle exponent for deletion on p. 11
uses this cap and the requested log error, and the attachment lemma on p. 16
puts its exceptional exponent only in the sharp precision. In particular neither
$H_*$ nor $d+a^2\Lambda+10+t$ has to enter the middle exponent. The clipping and
projection tolerances on pp. 44–45 are inverse polynomial in $t,D,1/\theta$.
Hence choose the triple tolerance $\delta$ and middle exponent $B$ first,
including the first inequality of (4.24), then $\beta$ small enough for
$\beta t^3B\le10^{-6}\delta$. This leaves $1/\beta$ polynomial in $S_0$.

The input post multiplier tolerance $\rho$ in (4.14) can now cover 4.1–4.3 and
the structural uses, including $\rho\le\rho_w/10$. Reserve half the first
inequality of (4.14) for $20t^2\omega$. Put $r=\delta_*\tau_0/100$. Choosing
$\Delta+t\Delta'\le\min(1/10,\omega r^2/32)$ makes the distance in 7.2 at most
$r/2$. Refreshing both pair laws adds at most $8\gamma$, which can be made at
most $r/2$. For $u=1/200$, 7.1(b) gives $\Delta_0$ independently of
$\epsilon_{\rm one}$, so $\epsilon_{\rm one}\le\min(\Delta',\Delta_0)/10$ is
available. The smaller multiplier tolerances for 7.1 apply at unpenalized
minima. Imposing them on the penalized step could have introduced a circular
requirement on $\omega$.

**Repeated actions.** Equations (12.3)–(12.4), p. 61, charge at most $t$
promotions and $t(t+1)+3N_c$ insertions. The extra $3N_c C_{\rm ins}$ fits
within $N_c A_0/4$. With $E\ge-1$ from (4.20)–(4.21) and decreases at least
$\sigma_0$, this bounds the local count by $N_{\rm loc}$ polynomial in $S_0$.
The mixed increment in 7.1 is polynomial in its data before choosing $L,g,B_o$.
The extra increment in 10.1 comes from (4.23) at failure cost $1/20$. A fixed
number of these increments covers one action and conversion. The two endpoint
histories travel with a copied edge, including a replacement edge. Taking the
larger starting allowance never adds the two old allowances. Along any one edge
ancestry there are at most $2N_{\rm loc}$ charged endpoint actions. A new edge
starts at zero before conversion, and discarded consultations do not accumulate.
This justifies the margin in $L$ on p. 64 by induction through completed
actions, allowing for one more. The energy margin in (12.2) works at the same
prefixes. If a block drops in 7.2 only that block needs the low-energy
estimates. Otherwise all post energies meet the small increase bound.

Now (7.2), $gt^2(L+2)\le1$, $g<\beta/2$ and (11.1) permit first a polynomially
large $1/g$, then a polynomially large $gB_o$, with $B_o\ge L+1$. The $C_1$ in
(4.23) has no dependence on $g$ or $B_o$. The displayed $\Lambda$ on p. 64
dominates the cap from §4.2 and $B_o$. This gives $\Lambda\le\Lambda_*$
independently of $H_*,R_*,N$.

## Sharp precision and the attempted displacement counterexample

In §13.2, pp. 65–66, let $V$ be its local power of $100+t+d_*+H_*+\log(2+R_*)$.
The remaining ordinary requirements in (4.17), (7.3) and (10.1) admit the logs
in (13.4). In particular the precision for (5.8) uses
$\max_\omega\log(2+\log(1/p_\omega))$, and 6.1(a) bounds $\log(1/p_\omega)$ by
$P_*/\min a_v$. The posterior cap is independent of the requested sharp
exponent. The resulting self-dependence on p. 40 is through $\log(2+J_*)$. Each
$1/a_v$ there is at most $t^2/\alpha'_v$. These uses only add logarithms of
inverse coefficients. The change at a specified position uses (4.15) separately.
Each term in (13.4) is bounded by $100\log V+\log(2+R_*)$. By the fixed-list
argument of §1.6 one can cover the ordinary polynomials, including
$\log(1/\eta),\log(1/\gamma)$ with $\eta\le\alpha_2/V^2$, by increasing the
fixed power defining $V$.

The exceptional products in (13.2)–(13.3) are $V^{-4},V^{-4},V^{-12}$ for post,
middle and pre. Ordinary coefficients are at most $10tV^{-10}\le V^{-8}$. With
$H,10^5t/(\beta\rho)\le V$ the second left side in (4.14) is at most
$4V^{-7}+2V^{-4}$, below the available $10/V$ margin. The reserved first
inequality and $\alpha_v\log(1/\gamma)\le\beta$ follow too. For (7.4) the
input-to-target coefficient ratios are at most $V^{-4}$ on ordinary incidences
and $V^{-20}$ at the centre future. Adding $\eta$ to each numerator at most
doubles these bounds, with $\beta/P\ge V^{-2}$. The receiver's old $X$ is
excluded there. A centre with any unstarted neighbour must use the first-arrival
rule before a joint transfer. After sending, it must receive and reset its pre
state before acting as centre again. This explains the use of $\alpha_2$ at a
joint centre. Also $2t^2(\alpha_{\rm pre}+\eta)\le\alpha_0$ as required by
(10.1).

In §8.3, p. 46, $d_w=2\alpha_0/\beta\le2V^{-9}$ suffices for
$d_w\le\rho_w/(1000H_w)$. The families (8.8) depend only on common choices,
contain 1 and increase in $u$. At extension, (11.1) and clipping give the cap
and charge. In (4.13) the deficits are at most $d_w$, and the changed leaf costs
the multiplier on p. 53 within $1+\rho_w$ by (4.14). At insertion both new
endpoints use $\alpha_{\rm pkt}=10t\alpha_0<\beta/2$ and
$\alpha_{\rm pkt}/(t(\beta-g))\ge2d_w$. The old factors pay for the change of
prior at $\alpha_1$ before the coefficient increase in 8.1. This order avoids
charging $\alpha_{\rm pkt}R_{\rm post}$.

**Strongest attack.** I tried to accumulate repeated costs of order $R$ on a
return requiring the $R$-independent $R_{\rm mid}$, especially by replacing the
incoming tag by another copy. By (4.10) and 7.1 a fixed number of ordinary
prior, optimizer and smoothing changes costs at most $V^2/\alpha$ for
coefficients at least $\alpha$. Follow the surviving tag's branch under
§§12.2–12.4, pp. 57–60. Write $M=N_{\rm loc}+3\le V+3$.

- Before first arrival an outward tag starts at $\xi$ on the promotion screen.
  It cannot be incoming on that edge. Copying it over an incoming tag uses its
  own ordinary coefficient and branch. Its cost against the promotion future is
  at most $R+1+MV^{16}<R_{\rm post}-10$.
- On ordinary parking the saved future has coefficient $\alpha_2$. By 7.1(c) the
  new opposite prior costs at most $V/\alpha_1$ against that smoothed future
  law. Insertion can add $R+2$ once. Until recrossing, the tag is private or
  ordinary, or its replacement carries another baseline. The cost is at most
  $R+2+MRV^{32}<R_{\rm pre}-10$.
- On parking by first arrival the saved coefficient is still $\alpha_{\rm mid}$
  even if the last unstarted branch was taken. The opposite old prior is exactly
  the sending marginal by 10.1, at most twice its smoothed law. There is no
  insertion in that action. This gives $\log 2+MV^{16}<R_{\rm mid}-10$. Thus
  both cases meet the extra 10 in (7.1).
- All surviving unstarted neighbours come from one promotion. The site's future
  can incur returns against its saved law only via the last case while such a
  branch survives. The initial $R+1$ and the returns cost at most
  $R+1+M(V^{18}+V^{24})<R_{\rm post}-10$. Both sending marginals therefore
  satisfy 10.1. The pair support $D_b$ is imposed on the actual law. Smoothing
  alone would not preserve it.

At a return charge the opposite tag against the receiving site's own parked
future. On first arrival use the promoting history up to birth and the
unstarted-tag estimate. Taking the maximum over copies of a future avoids any
cost proportional to their number. Thus p. 68 gives, including one further
allowance for old positions,

$$
(N_{\rm loc}+6)(2RV^{38}+3RV^{52})\le RV^{60}.
$$

This proves the needed log domination of $\mu$ and all extension laws by (1.3),
increasing $C$ to at least $60C_5$. No bound on time spent parked enters.

## Closing the split and the depth induction

The no-blue condition in §12.1 bounds roles per class by $n-2$ by choosing one
tag per role and a future on a supported point. The old count is at most
$n(n-2)q$, so even after adding $a$ tags at least four futures remain. The
simultaneous size bound $(1+nq)(5+n^2q)$ fits within $t$. In §11.3 the screens
cost at most $3\delta_*$ apiece over at most $t$ tests. Normalizing their
intersection costs less than 1 in log density, and (11.4) costs at most another
$\log 2$ at a receiver. Hence $R_{\rm post}\ge R+3$ suffices. At termination by
12.1 a single failing active or sparse test would still give an action. Thus the
same partition and law work for every list. In 11.2 the exceptional independent
mass $e^{-d-a^2\Lambda-5}$ costs at most $e^{-d-5}$ under the product, leaving
more than $e^{-d}/2$ upon failure. In 11.1 the fixed $\rho_i=\nu_i$, the
exception $e^{-H_*}$ and the loss of at most $2n^3Z$ in log weight give (iv) by
(11.2). This supplies the required interfaces without a union bound over laws.

For §§1.2–1.3, pp. 3–4, take $n=2^{p+1}$, $p\ge1$. Under a colouring avoiding
both kinds of $n$-set, the common parameters can be fixed before splitting. In
(1.4) the sizes $a_i=n/2^i$ halve to 2. Each class has at most $n$ children, so
$q=\sum_{i=0}^p n^i$ bounds all classes together. Set $t=(100nq)^{10}$,
$d_p=100\log(100t)$, $d_*=d_0$ after the backward recurrence, and
$H_*=t^2\Lambda_*+d_*+\log 2$. The recurrence (1.5) gives
$t^C+1+d_{i-1}\le(3+n^C)(t^C+1+d_i)$. Hence $U=100+t+d_*+H_*$ has
$\log U=O(\log t+p\log n)$. For the distinct choice $V=U^{C_2}$ on p. 3,
$R_*=V^{2p}$ gives $U+\log(2+R_*)\le(4+2C_2)U^2$ since $p\le t$. A sufficiently
large absolute $C_2$ makes the $C$th power at most $V$. With $R_i=V^{2(p-i)}$
ranging from $R_*$ to 1, $R_i+B_{\rm law}(R_i)\le(1+V)R_i\le R_{i-1}$. All old
and new laws are admissible at the parent, including when an empty level keeps
the same law.

The root estimate (1.6) follows from no red $n$-set. Part (iii) handles sparse
children. At extension, (iv) contributes no old-old weight, so the two products
concatenate at $d_{i-1}$ without squaring any factor. Integrating the
nonexceptional lower bound against the old weights and dropping that restriction
in the parent integral costs at most $e^{B_{\rm ext}(d_i)-d_{i-1}}=e^{-d_i}/2$.
The independent exception costs at most
$\exp(\binom{a_i}2\Lambda_*-H_*)\le e^{-d_*}/2$ under the old weights. Only the
first term pays the extension loss. This proves (1.6) including $a_p=2$.

Every distinct ordered pair is active earlier or in a final class. With $\mu_p$
admissible throughout and unit weights on the final pairs, their total
probability is at most $2q(100t)^{-100}<1/10$. Yet $\max_x\mu_p(x)\le e^{R_0}/N$
implies distinct probability $1-\sum_x\mu_p(x)^2\ge9/10$ at $N\ge10e^{R_0}$.
This threshold exceeds $n$. Taking the ceiling costs at most $\log 11$ added to
$R_0$ inside the outer log. Since $q\le(p+1)n^p$ and $\log t=O((\log n)^2)$,
$\log R_0=2p\log V=O((\log n)^3)$. For arbitrary sufficiently large $n$, taking
the next power of two $m\le2n$ and restricting a monochromatic $m$-set to $n$
vertices preserves the asserted bound after an absolute change of constant.

## Separate applications

**Problem 562.** The proposed assertion requires a positive linear lower bound
eventually for each fixed $r\ge3$. The definition $g(b,r)=f(b,b,r)$ in
Erdős–Hajnal–Rado (1965), §16, pp. 139–140, and (1) there use $r$ factors, hence
$r-1$ exponentiations. At $r=3$ the complete triple colouring is exactly Theorem
1.1's model. Its bound gives $\log\log R_3(n)/n\to0$ since $R_3(n)\ge n$ and
$(\log n)^3=o(n)$. Changing fixed log bases only rescales and adds a constant at
this depth. Thus even the lower half at 3 fails conditionally, enough to refute
the universal assertion. No separate case $r>3$ follows here.

**Problem 564.** For every fixed $c>0$ the double natural log of $2^{2^{cn}}$
equals $cn\log 2+\log\log 2$, eventually strictly larger than the theorem's
bound. This contradicts both the eventual and the all-$n\ge3$ readings.
Conversely any eventual lower bound could be extended to the finitely many
remaining $n\ge3$ by decreasing $c$, since $R_3(n)\ge n>2$. The same linear top
exponent occurs after (16.4) on p. 140 and in Conlon–Fox–Sudakov,
arXiv:1501.02474v3, Conjecture 2.6, p. 7. The separate consequence on p. 1 of
the print uses $n^c$, for which $(\log n)^3/n^c\to0$ for every fixed $c>0$. That
conclusion also follows, with a threshold allowed to depend on $c$.

I checked these historical extracts for formulation only. Neither application
uses the other, a native claim as a premise, or a historical Ramsey estimate.
Both remain conditional on the unchecked internal proofs identified above.
