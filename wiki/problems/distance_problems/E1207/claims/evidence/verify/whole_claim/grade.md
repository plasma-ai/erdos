---
name: problems/distance_problems/E1207/claims/evidence/verify/whole_claim/grade
title: "Problem 1207 — grade of the planar proof review"
desc: |
  Grade for Problem 1207. The planar bound counts collinear midpoint triples.
created: 2026-12-22T04:28:29Z
updated: 2026-12-22T04:28:29Z
---

# Problem 1207 — grade of the planar proof review

***

**PASS.** I accept the independent review in `report.md` and its verdict
**refutation-failed** for the assigned planar power saving, including the
uniform assertion of Theorem 2, Proposition 4, Lemmas 5–6 and the deduction of
Corollary 3(2). The conclusion counts equally spaced collinear triples as
isosceles. This is a private mathematical grade. It makes no native tier
assertion.

## Subject and independence

Grader (GPT-6), examined 2026-12-22 04:26:09 UTC. I worked in a fresh context
separate from both authorship and the independent reviewer (GPT-6). I had no
part in preparing the proof or the report. I graded the report dated
2026-12-22 04:24 UTC under `verification.md` against the 2026-12-22 04:18:11
UTC extraction in `subject.md`. That extraction identifies the Statement in
`wiki/problems/distance_problems/E1207/_index.md` and the Claim in
`wiki/problems/distance_problems/E1207/claims/2026_07_06_lee_pohoata_zhu.md`.
The report and input filenames here are relative to the private packet.

I read those three packet texts and all the supplied pages of `lpz.pdf`,
`alo.pdf`, `hmr.pdf`, `mil.pdf` and `poh.pdf`. I used no other material. The
reviewer records a fresh refutation assignment, the same authorized reading,
an unchanged subject and no excluded communications or searches. The matching
observation and exponent qualification in the assignment define the intended
application. They are independently justified in the report. I found no
private advocacy, earlier verdict, or inference requiring an excluded source.
I accept independence on this record. I cannot independently observe activity
outside the packet.

## Report and mathematical findings

The report preserves the quantifiers, gives verdicts for all ten checklist
headings, rederives three vulnerable parts of the argument, tests concrete
failure cases and distinguishes proved steps from literature inputs. It gives
reasons for the inapplicability of computation and reproduction. The proof has
no computational leg, native L-claim, batch dependency or pending standing to
resolve.

**Real tower.** The literal place list in `lpz.pdf` p. 4 and `alo.pdf` p. 6
cannot serve as the set of finite places in `hmr.pdf` pp. 1, 3. The review
addresses this issue at the point where it matters. It uses the group on
`alo.pdf` p. 5 (arXiv:2605.20695v1) with infinity split and ramification
confined to the six specified odd primes. Positive squarefree products with
discriminant odd impose a single parity condition on the factors 3, 7 and 11.
This gives rank five. The displayed relation bound there applies with no
finite splitting conditions and gives at most five relations. The report
correctly treats this bound as a checked external statement. The numerical
tame threshold in `hmr.pdf` is four. The argument does not need to identify an
ambiguously specified group at infinity with the real one.

I checked the modification of Theorem 2.8 in `hmr.pdf` (arXiv:1901.04354v1,
pp. 8–9) against pp. 3–6. Images of the open normal free filtration terms give
finite Galois fixed fields and guarantee lifts of the required depths.
Splitting in each finite compositum with $\mathbb Q(i)$ imposes $1\bmod4$
without adjoining $i$ to the tower. The supplied identity-class case of
Chebotarev suffices after finite exclusions. The review's alternative
polynomial argument also works because each conjugate of the primitive element
generates that Galois field.

All the new relations lie in the Frattini subgroup, preserving minimal
generator rank, and only finitely many contribute at each finite depth. At
$t=2/5$, even allowing six initial relations, the final series is at most

$$
  1-5t+6t^2+t^5/(1-t)=-43/1875<0.
$$

This verifies the use of Proposition 1.10(ii) and the finite-group obstruction
in Theorem 1.4 for the simultaneous quotient. Trivial Frobenius ensures common
splitting at every level. Tame discriminant exponents are at most the field
degree, so the fixed product of the six allowed primes bounds all root
discriminants. Successive index-two subgroups exist because every open
subgroup is still infinite pro-2. Their fields have degrees $2^i$ and inherit
splitting, including for nonnormal levels. The openness and positivity results
are checked statements. No proof of their background references, the
underlying relation theorem or the correspondence with the published numbering
beyond `alo.pdf` p. 6 is claimed.

**Boxes and multiplicities.** Milne v3.08, Proposition 4.26 (`mil.pdf`,
printed pp. 79–80), gives covolume $N(I)\sqrt\Delta$ with no complex factor
here. The averaging proof of the lower bound includes the zero difference, so
no point is lost. It covers the range below one omitted from Pohoata's Lemma
3.2 (`poh.pdf`, arXiv:2606.13619v1, pp. 5–6), including the separate zero
endpoint. Divisibility of the principal norm by $N(I)$ gives the required
sup-norm separation for the upper bound.

In `lpz.pdf` (arXiv:2607.05374v1, pp. 5–6) each sign kernel has $Q^d$ cosets
by surjectivity. Removing the diagonal leaves at least $m^2/(2Q^d)$ ordered
pairs per sign at $m\ge2Q^d$. The review's multiples-of-$Q$ example puts every
distinct ordered pair in every sign class. The bound survives because two
signs at one factor force both differences into that prime ideal.
Squarefreeness of $(Q)$ then converts the upper weight into a count of ideal
divisors, even at zero. The bound $QN(\mathfrak a)^{1/d}\le Q^2\le X^2$ and
the $d$ factors over each prime give exactly the upper bound
$\big((17X^2/Q)\prod_i(1+1/p_i)\big)^d$. Absorbing the outside half into the
power permits $1/34$. One real embedding preserves distinct points and
equality of positive squared distances in both directions.

**All orders and the planar consequence.** The proof on pp. 6–7 fixes the
primes after the discriminant bound. With the report's $C,u,v,\delta$, the
half-open degree intervals cover every $n\ge C$, the box square has at least
$n$ points, and $n^{1/2-u}\ge(2Q)^d$. The open upper endpoint gives $2^d>n^v$.
Below the subset cutoff the required multiplicity is less than one. Thus one
choice of $P$ works for every subset of size at least two. The smaller
constant for $n<C$ is uniform and $n=1$ is vacuous.

At the threshold $m\ge n^{1-\delta}$ the large-order estimate gives strictly
more than $m$ ordered pairs. A fixed-distance matching has at most
$2\lfloor m/2\rfloor$. This checks equality at the threshold without silently
discarding an implied constant. Taking the minimum of the maximum free sizes
yields $P_2(n)<n^{1-c}$ eventually for each fixed $0<c<\delta$. I found no
unsupported essential deduction.

## Limits

The grid is the ambient box square from which $n$ points are taken. The report
correctly rejects a literal entire-square requirement and distinguishes
ordered multiplicity from two different unordered pairs. Pages 1–3 establish
the source's conventions and attribution. This grade does not certify the
website wording, the original 1980 text, a version excluding collinear
triples, the other applications, or a general-dimensional estimate. The
private packet alone does not establish durable filing in an ordinary clone.
