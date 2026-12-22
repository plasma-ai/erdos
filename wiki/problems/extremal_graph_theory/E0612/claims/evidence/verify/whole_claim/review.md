---
name: problems/extremal_graph_theory/E0612/claims/evidence/verify/whole_claim/review
title: "Problem 612 — independent review of the written counterexamples"
desc: |
  On 22 December 2026 the written counterexamples of Chen and Chen
  received the verdict refutation-failed for both parities, including
  the application to part (ii).
created: 2026-12-22T05:30:31Z
updated: 2026-12-22T05:30:31Z
---

# Problem 612 — independent review of the written counterexamples

***

## Subject and independence

I reviewed the whole mathematical claim as an independent adversarial reviewer
(GPT-6) on 2026-12-22 UTC. The frozen text I examined at 05:22:18 UTC was
identified in the extraction by the freeze time 2026-12-22 05:00:27 UTC.

- `wiki/problems/extremal_graph_theory/E0612/_index.md`, Statement,
  Statement (modified) and Formulation, with part (ii) the target.
- `wiki/problems/extremal_graph_theory/E0612/claims/2026_09_03_chen_chen.md`,
  Claim, including both parities of the amended conjecture.
- *Counterexamples to two conjectures on the diameter of clique-free graphs*,
  [arXiv:2609.03346v1](https://arxiv.org/abs/2609.03346v1), 3 September 2026,
  supplied extracts of pp. 1–10. The reading copy was called `chen.pdf`.
  The extraction gives no repository path for the PDF. The version, page
  numbers and theorem numbers identify the external proof.

I had a fresh context, no role in constructing the proof, and no previous
work relying on it. My allowed and actual reading was the frozen extraction
(`subject.md`), the complete contract (`verification.md`), and all ten
pages of the supplied reading copy, including visual inspection of the
rounding signs. I used the supplied texts unchanged. I saw no private
argument, earlier assessment, sibling verdict or other excluded material.
I did no external search or independent extraction from the repository.
The source identification is as supplied. My independent derivations,
including the numerical boundary cases and their inputs, are below.
No mathematical code, data files or rerun commands are needed.

## Restatement

In finite simple connected graphs let $n$ be the number of vertices,
$\delta$ the **actual** minimum degree and $D$ the maximum of shortest path
lengths in edges. Fix the integers $k,\delta$ before varying the order.
Write $C_k=3-2/k$. The claim is that for every $k\ge7$ and every
sufficiently large $\delta$ depending on $k$, there are $k$-colorable graphs
with $n\to\infty$ and $D-C_kn/\delta\to+\infty$. Each is $K_{k+1}$-free.
I checked the following precise forms, including the order and diameter
for each repetition count.

- For $k=2r$, $r\ge4$, set $t=2r-1$, $m=3r-1$, $P=6r-5=3t-2$ and
  $\lambda=\lceil\delta/m\rceil$. For every $\delta\ge6Ptm$ and every
  integer $p\ge1$, Theorem 2.7 gives
  $n=p(t\delta-\lambda-1)+4r\delta+1$ and $D=pP+4$.
  The limit is as $p\to\infty$. Since $C_{2r}=m/r$, every such pair
  with $m\mid\delta$ violates part (ii) even allowing a different additive
  constant and starting order for each pair. Here $m$ is the paper's $d$
  in §2, while $\delta$ is the problem's $d$.
- For $k=2r-1$, $r\ge4$, every $\delta\ge5k^4$ and every integer $\mu\ge2$,
  Theorem 3.5 gives $n=\mu w$ with $w$ as evaluated below, and
  $D=\mu(3k-5)-2$. The limit is as $\mu\to\infty$. This case addresses
  Conjecture 1.3. It supplies no part (ii) application here.

## Weakest steps and independent derivations

### 1. Even case — enough colors and enough neighbors after rounding

For both constructions the unweighted layer sizes count classes. Consecutive
sizes summing to at most $k$ suffice. Give each new layer distinct colors
unused by its immediate predecessor. There are enough because the predecessor
has distinct colors, and no earlier layer is adjacent. This constructs a
coloring in finitely many steps. In the blow-up use the class color throughout.
One representative per nonempty class induces the original graph, so even
equality of chromatic numbers holds. Any clique uses distinct colors.

A member of a class of weight $q$ has degree equal to the sum of its own and
the neighboring layer totals **minus the full $q$**, taking a missing layer
total as zero. Every other class in that window is completely joined to it.
I tested the heaviest class in each central layer of such a window.
Positivity also gives connectivity.
Across different layers the distance is the absolute index difference, by
the one-step bound on edges and a path through consecutive layers. Within
one layer distinct classes are joined and members of one class have a common
neighbor in another layer. Thus with at least three layers, the diameter is
exactly the number of layers minus one.

For Lemmas 2.1–2.3 (pp. 3–5), put $x=\delta/t$, $a_3=\lfloor x\rfloor$,
$a_1=\lceil x\rceil$, $\eta=\delta-\lambda-t$,
$z=a_1+a_3-\lambda-t$, $y=a_3-\lambda-t+1$. The central risk is needing
more than $t-2$ classes to distribute $\eta$ because each adjacent layer
uses three colors. Check positivity before dividing by $z$.
We have $\eta\ge\delta(1-1/m)-1-t>0$. Using
$z\ge2\delta/t-2-\delta/m-1-t$ and $\eta\le\delta(1-1/m)-t$ gives

$$
(t-2)z-\eta
\ge\frac{\delta}{m}\left(\frac t2-\frac52-\frac2t\right)-t^2+6
\ge\frac{30}{7}(3t-2)t-t^2+6>0 .
$$

Here $2m=3t+1$, $t\ge7$, and the bracket is at least $5/7$.
I also checked the paper's substitution. Integrality gives
$ta_3\ge(\lambda-1)m+2-t$. Using $\delta\le\lambda m$ in the negative
term gives the same bracket multiplying $\lambda$, with losses
$2(t-2)(m+t-2)/t<6t$ and $t(t-3)$. This yields its
$t(83t-81)/7$ bound. Hence $z$ is a positive integer and
$g=\lceil\eta/z\rceil$ lies in $[1,\min(t-2,\eta)]$.
In particular $\lceil\eta/g\rceil\le z$. Separately,

$$
3y-a_3=2a_3-3\lambda-3t+3
\ge \delta/(tm)-3t-2\ge15t-14>0.
$$

Thus $3y\ge a_3+1\ge a_1$. For $1\le i\le t-2$, let
$c_i=\lfloor(i+1)x\rfloor$, $c_0=a_3$, $b_i=\delta-c_{i-1}$.
The integer $\delta=tx$ gives $b_i=\lceil(t-i)x\rceil$.
Since $x\ge6Pm\ge1254$, the totals $b_i,c_i,a_1,a_3$ cover respectively
$t-i,i+1,3,3$ positive classes. For a total $B$ on $s$ classes use
$B\bmod s$ classes of weight $\lfloor B/s\rfloor+1$ and the rest of
weight $\lfloor B/s\rfloor$. This also works for $\eta$ on $g$ classes.
Every weight required by (A)–(F) exists.

Read each pair below as (class count, total). The period starting at layer
$3+jP$ for $0\le j<p$ consists of $t-2$ successive triples followed by
four layers,

$$
(1,1),(t-i,b_i),(i+1,c_i)\quad (i=1,\ldots,t-2),
\qquad (1,1),(3,a_1),(g,\eta),(3,a_3).
$$

This has length $3(t-2)+4=P$. Prepend $(t,t\delta),(1,\delta)$ and
append $(1,1),(1,\delta),(t,t\delta)$. No junction is counted twice.
The layers with totals $b_i,c_i$ together have $t+1$ classes.
The two pairs meeting $g$ have size
$3+g\le t+1$, and any remaining pair has a singleton and at most $t$
other classes. This includes both end pairs and every period boundary
(Lemma 2.4).

For Lemma 2.5 write $T$ for the layer window total minus $\delta$.
The following exhaust the degree tests.

- On either layer with total $b_i$ or $c_i$,
  $T=1+b_i+c_i-\delta=1+c_i-c_{i-1}\ge1+\lfloor x\rfloor$.
  The largest weights are at most $\lceil x\rceil$ since
  $b_i\le(t-i)\lceil x\rceil$ and $c_i\le(i+1)\lceil x\rceil$.
- The unit singleton preceding $b_i$ has neighboring totals summing to
  $\delta$ by $c_{i-1}+b_i=\delta$, with $a_3=c_0$ across periods.
  Only the very first uses $\delta$ in place of $c_0$, which increases
  its degree. Layer 6, the singleton for $i=2$ in period zero, always
  attains $\delta$, even for $p=1$.
- The singleton preceding $a_1$ sees
  $c_{t-2}+a_1=\lfloor\delta-x\rfloor+\lceil x\rceil=\delta$.
  For the next three layers $T$ is respectively
  $y+a_1-a_3,z,y$. The rounding bounds cover the largest class in each.
  The following singleton exists even at the last period, where it sees
  $a_3+\delta$.
- In either outermost layer the degree is $(t-1)\delta+\delta=t\delta$.
  The adjacent singleton of weight $\delta$ sees $t\delta+1$.

For Lemma 2.6 pair $b_i$ with $c_{i-1}$ within the sum using $a_3$ for
$c_0$, then pair $a_1$ with $c_{t-2}$. This counts $(t-1)\delta$, plus
$t-1$ unit weights and $\eta$, giving $S=t\delta-\lambda-1$ per period.
The five remaining layers contribute $2(t+1)\delta+1=4r\delta+1$.
The layer count $pP+5$ gives the stated diameter by the distance test.

### 2. Odd case — the two ends and the exact minimum degree

For Lemmas 3.1–3.4 (pp. 7–9) set $Q=3k-5$, $a=1/(k-1)$,
$b=1-2a/3$ and

$$
U=\lceil\delta a/3\rceil,\qquad
V=\lceil\delta b/(k-3)\rceil,\qquad
R=\lceil\delta a\rceil.
$$

All are positive integers. This time write (class count, weight **per
class**). Each of the $\mu$ periods begins
$(3,U),(k-3,V),(3,U)$ and continues with
$(1,1),(k-i-1,R),(i+1,R)$ for $1\le i\le k-3$. Its length is
$3+3(k-3)=Q-1$. There is one $(1,1)$ between periods and none after
the last. The head pairs and each $R$ pair have size $k$. All other
adjacent sums are at most $\max(4,k-1)$, including the junctions.

- The initial layer has degree $2U+(k-3)V\ge\delta(2a/3+b)=\delta$.
  Other $U$ layers have one extra neighbor. A $V$ class has degree
  $6U+(k-4)V$. Subtracting $\delta$ leaves at least
  $\delta(4a/3-b/(k-3))=\delta(k-7)/(3(k-1)(k-3))$. The lower
  estimate is tight at $k=7$ before rounding.
- The first unit singleton in each period and each junction see $3U+(k-2)R\ge\delta$.
  Later unit singletons inside a period see $i+(k-i-1)=k-1$ classes
  of weight $R$, enough since $(k-1)R\ge\delta$.
  Every $R$ class sees $k-1$ other such classes in its pair plus one
  unit neighbor, except in the very last layer, which still sees the
  $k-1$ classes.
- Each period contributes $6U+(k-3)V+k(k-3)R+k-3$. With $\mu-1$
  junctions this gives $\mu w-1$ where
  $w=6U+(k-3)V+k(k-3)R+k-2$. Its blow-up $H$ has
  $\theta=\mu Q-1$ layers and diameter $\beta=\theta-1\ge30$
  by the earlier distance test.

The rounding can leave every old degree above $\delta$. For Theorem 3.5
(pp. 9–10), take $x$ in layer $\lceil\theta/2\rceil$, and add one
vertex $y$ adjacent precisely to any $\delta$ distinct neighbors of $x$.
Such a set exists and excludes $x$. The graph stays connected, $y$ can
take the color of $x$, its degree is $\delta$, and old degrees cannot
decrease. The order becomes $\mu w$.

I tried to shorten an end-to-end path by choosing neighbors on opposite
sides of $x$, and to increase the diameter by avoiding one of the
adjacent layers when possible. Mapping $y$ to $x$ and fixing the old vertices maps each
new edge to an old edge. An old-to-old path maps to a walk of the same
length and repetitions can be erased. Since $H$ remains a subgraph,
all old distances are unchanged. Even for a one-sided choice,
$d(y,x)=2$ by any chosen neighbor. Since $k$ is odd, $Q$ and $\beta$
are even and $\theta$ is odd. Every old vertex is within
$\max(2,\beta/2)=\beta/2$ of $x$, so all new distances are at most
$2+\beta/2\le\beta$. The bound includes $\mu=2,k=7$.

### 3. The excess in the conjectures' own units

In the even case $mt-rP=1$. Using the exact count gives

$$
D-C_kn/\delta
=p\frac{m(\lambda+1)-\delta}{r\delta}
+4-\frac{m(4r\delta+1)}{r\delta}.
$$

The numerator of the slope is at least $m$, with equality precisely for
$m\mid\delta$. Thus the divisibility constraint selects the smallest
numerator and still gives divergence.

In the odd case expanding the three ceilings as real inputs plus errors
in $[0,1)$ gives $w=\delta f+E$ with

$$
f=2a+b+k(k-3)a=k-1-\frac{2}{3(k-1)},\qquad
k-2\le E<6+(k-3)+k(k-3)+k-2=k^2-k+1 .
$$

The exact scaled excess per repetition is

$$
k\delta Q-(3k-2)w
=\frac{2\delta}{3(k-1)}-(3k-2)E
>\frac{10k^4}{3(k-1)}-3k^3>0.
$$

Indeed $kQ-(3k-2)(k-1)=-2$, and restoring the fraction in $f$
leaves $2/[3(k-1)]$, equivalent to the paper's
$\gamma_k=2/[3k(k-1)]$. Dividing the scaled excess by $k\delta$,
multiplying by $\mu$ and subtracting two proves divergence even if all
three rounding errors are adverse.

Both order increments $S,w$ are positive by construction. Given any
proposed constant and starting order for a fixed pair, sufficiently many
repetitions beat both. A subsequence of orders suffices. Both degree
thresholds meet $\lceil3k/2\rceil-1$ (equal to $m$ as a requirement for
even $k$, at most $3k/2$ for odd $k$). Exact minimum degree meets the
amended lower bound, and colorability gives both graph classes.
Divisibility is needed only to invoke part (ii) in the even case.

## Strongest attack

The even case can lose its entire advantage through an error of **one
vertex per period**. When $m\mid\delta$, replacing $S$ by $S+1$ makes
the slope zero. I attacked the distinction between a junction counted
once at the end and one repeated after every period. The index range of
period $j$ is $3+jP$ through $2+(j+1)P$, inclusive. Its successor
already starts at the junction, leaving exactly one extra unit at
$3+pP$. The independent pairing count in step 1 confirms the $-1$ in
$S$. At the lower boundary $r=4,\delta=8778$, one gets
$t=7,m=11,P=19,\lambda=798$, $a_1=a_3=1254$, $\eta=7973,z=1703,g=5$.
The two color bounds at the center are saturated. With $S=60647$ the
excess is $(p-1)/3192-40$, zero at $p=127681$ and unbounded
thereafter. For $\delta=8779$ the ceilings instead give
$\lambda=799,a_1=1255,a_3=1254$. Each $b_i=(7-i)1254+1$ needs a
class of weight $1255$, exactly the available $1+c_i-c_{i-1}$.

For the odd family I targeted the smallest $k$ with zero unrounded
slack in the $V$ layer, and $\delta=12007$, just past a multiple of
18 and above $5\cdot7^4=12005$. All ceilings jump compared with
$12006$. At $k=7$, $(U,V,R)=(668,2669,2002)$ gives $w=70745$ and
$16\cdot7\cdot12007-19\cdot70745=629>0$. At the threshold itself
$(667,2668,2001)$ gives $w=70707$ and the scaled difference is $1127$.
These are direct checks on the possible loss of the slope. Step 3
excludes the loss for all residues.

## Premises

- I found no consumed native claim or standing row in the statements,
  consequences or proof. There is no pending dependency, batch ordering
  or conditional theorem antecedent. All uses of integrality, positivity,
  parity, divisibility and fixed parameters are explicit above.
- In arXiv:2609.03346v1 p. 1 and pp. 2–3 the graph conventions and layer,
  weight and blow-up definitions were read and checked directly. They
  require no theorem. A layer is a nonempty clique in the base graph,
  with complete joins exactly to adjacent layers. Step 1 verifies the
  transfer for positive integral weights.
- On p. 2 I checked the statements of Conjecture 1.2(ii) for integers
  $r,\delta\ge2$, $3r-1\mid\delta$, connected $K_{2r+1}$-free graphs
  of minimum degree $\delta$ and coefficient $(3r-1)/r$, and Conjecture
  1.3 for $k\ge3$, $\delta\ge\lceil3k/2\rceil-1$, connected
  $K_{k+1}$-free or $k$-colorable graphs of minimum degree at least
  $\delta$ and coefficient $C_k$. Both assert upper bounds of the form
  coefficient times $n/\delta$ plus $O(1)$ as $n\to\infty$.
  These statements are targets only. The part (ii) examples lie within
  both the paper's range and the modified Statement's wider range.
- For §§2–3 my reading depth is **proof verified** for Lemmas 2.1–2.6
  and Theorem 2.7 (pp. 3–7) and Lemmas 3.1–3.4 and Theorem 3.5
  (pp. 7–10), in the ranges and with the interfaces given above.
  No further literature theorem is used. The cited originals, website
  history and abstract were unavailable in the permitted material.
  These supply no necessary mathematical premise.

## Checklist

The following findings cover both constructions and their applications.

1. **Quantifiers and scope — passes.** All parameter values in the two
   stated ranges are covered. There is no almost-all step, density
   argument or discarded exceptional set. The differences tend to
   $+\infty$ along the specified integer sequences. No all-orders
   assertion is needed.
2. **Circularity — passes.** Neither target nor an equivalent bound is
   used. The only iterative constructions go through explicitly finite
   layers or erase repetitions while shortening a walk. No induction
   assumes termination.
3. **Model and convention changes — passes.** The positive integer
   blow-up, degrees, colors and distances were checked directly,
   including the final extra vertex. No convergence of a relaxed or
   averaged model is used. No classification of axiom systems is at
   issue. The class implications follow from actual proper colorings.
4. **Finite and statistical overreach — passes.** The boundary examples
   test possible failures. Symbolic estimates give the general bounds.
   There is no probabilistic inference, heuristic averaging or dependence
   on sample independence.
5. **Uniformity — passes.** Thresholds depend on $k$. Errors are bounded
   before taking the repetition limit. The positive slopes need only
   hold for each fixed pair. No interchange of limits is used.
6. **Extremal conclusions — passes.** A specified class or added vertex
   attains the minimum. End layers attain the diameter and all other
   distances have the required upper bound. Step 3 evaluates the exact
   additive gaps. No sharpness or optimal coefficient is asserted.
7. **Consequences and composition — passes.** Class counts, available
   colors, realizable weights, neighbor choices and every junction were
   checked. The examples contradict both forms of Conjecture 1.3. The
   even divisible specialization defeats part (ii). No missing premise
   or additional inventory assumption is needed.
8. **Computation — exact hand arithmetic checked.** Executable checks,
   numerical brackets, cap exhaustion, harness failure inputs and exit
   status are inapplicable. No numerical procedure supports the proof.
9. **Reproduction — inapplicable to software.** There are no rerun,
   harness coverage or cache-based gate claims. The derivations and
   exact inputs above allow the arithmetic to be checked directly.
10. **Source and verdict fidelity — mathematical correspondence passes,
    abstract attribution unchecked.** The theorem statements and proof
    bodies support the mathematical scope. Page 1 of the supplied copy
    contains the graph notation but no abstract. I cannot verify the
    phrase “state in their abstract” or certify the copy against the
    original publication. No verifier quotation or prior verdict was
    supplied. Those checks belong to the independent grader where
    applicable. Verdict words are written in full.

## Verdict and grading

**refutation-failed** for the mathematical counterexample claim in both
parities, including the stated application to part (ii). The corresponding
universal upper bounds in Conjecture 1.3, including its colorable form,
and modified Statement (ii) are **refuted-as-stated**. The disproof of
(ii) applies to each $r\ge4$ and each indicated sufficiently large
divisible $\delta$. It gives no conclusion for the remaining pairs.
Part (i) is outside this review. The abstract attribution remains
unverified separately from the proof. This report makes no grading
decision. A distinct grader must assess independence and the contract.
