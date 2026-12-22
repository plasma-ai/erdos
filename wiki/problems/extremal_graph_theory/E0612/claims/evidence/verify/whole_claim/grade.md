---
name: problems/extremal_graph_theory/E0612/claims/evidence/verify/whole_claim/grade
title: "Problem 612 — grade of the written proof review"
desc: |
  PASS on 22 December 2026 for the refutation-failed verdict on
  both constructions and their applications, with no correction.
created: 2026-12-22T05:30:31Z
updated: 2026-12-22T05:30:31Z
---

# Problem 612 — grade of the written proof review

***

**PASS** for §2 and its application to modified Statement (ii), and **PASS**
for §3 and its application to the amended conjecture. The report's
**refutation-failed** verdict concerns the mathematical counterexample claim.
The universal bounds it contradicts are **refuted-as-stated**.

## Record and independence

I graded `review.md` on 2026-12-22 at 05:28:13 UTC as a fresh independent
grader (GPT-6). I took no part in the proof or the review. My reading was
limited to `review.md`, `subject.md`, `verification.md` and the ten supplied
pages of `chen.pdf`. The independent reviewer (GPT-6) records a separate
fresh context, no prior construction or reliance, unchanged inputs and no
excluded exposure. The extraction contains the refutation charge, relevant
statements and mathematical context without prior verdicts or advocacy.
I found no conflict or evidence of contamination.

The extraction frozen 2026-12-22 at 05:00:27 UTC identifies
`wiki/problems/extremal_graph_theory/E0612/_index.md` (Statement, modified
Statement and Formulation) and
`wiki/problems/extremal_graph_theory/E0612/claims/2026_09_03_chen_chen.md`
(Claim). I checked the report against the supplied reading copy identified
as arXiv:2609.03346v1, including the rounding signs. The report restates the
fixed-parameter claims, supplies three independent derivations, attacks the
one-vertex counting margin and the odd degree and distance correction, and
gives explicit findings for all ten checklist items. The numerical examples
are exact hand checks. No executable result, sampling inference, or rerun
claim needs a separate reproduction.

## Premises and source limits

I found no native claim, pending dependency, conditional antecedent or
unverified theorem used in the argument. Conjectures 1.2(ii) and 1.3 on
p. 2 are the targets. The definitions on pp. 1–3 suffice for the transfer.
I checked the deductions in Lemmas 2.1–2.6 and Theorem 2.7 (pp. 3–7)
and Lemmas 3.1–3.4 and Theorem 3.5 (pp. 7–10) at proof depth.

The supplied p. 1 has no abstract. The report correctly leaves the phrase
“state in their abstract” unverified. The assignment asks whether the
written constructions establish the counterexamples. Neither the abstract
attribution nor website history is a premise of that argument. This grade
does not authenticate either, or establish that the supplied extracts match
an independently obtained edition.

## Independent checks

In the blow-up a vertex of class size $q$ has degree equal to the total
weight in its layer and the adjoining layers less $q$. Adjacent base
layers of combined size at most $k$ allow greedy coloring, inherited by
the classes. All layers are nonempty and consecutive layers completely
joined. Distances across layers equal index differences, and within a
layer they are at most two. Thus the two end layers attain the diameter.

**Even case.** Use the report's $t=2r-1$, $m=3r-1$, $P=3t-2$,
$r\ge4$, $\delta\ge6Ptm$, $p\ge1$. For $x=\delta/t$ put
$e=\lceil\delta/m\rceil-\delta/m$ and $s=2x-\lfloor x\rfloor-\lceil x\rceil$.
Then $0\le e<1$ and $|s|<1$. With the weights on p. 3,

$$
(t-2)z-\eta
=\frac{\delta}{m}\left(\frac{t-5}{2}-\frac2t\right)
-t(t-3)-(t-2)s-(t-3)e
>\frac{5\delta}{7m}-t^2>0.
$$

Also $\eta\ge\delta(1-1/m)-1-t>0$ and
$3y-a_3>\delta/(tm)-3t-2>0$. Thus $1\le g\le\min(t-2,\eta)$,
$\lceil\eta/g\rceil\le z$, and $\lceil a_1/3\rceil\le y$.
All remaining splits admit positive weights since $x\ge1254$.
Adjacent $b_i,c_i$ layers use $t+1$ classes. Pairs meeting the $\eta$
layer use $3+g\le t+1$, and all other pairs include a singleton and at
most $t$ other classes.

For either member layer of a $b_i,c_i$ pair the available weight above
$\delta$ before subtracting its class is $1+c_i-c_{i-1}\ge\lceil x\rceil$,
enough for the largest class. The three special layers allow
$y+a_1-a_3,z,y$. The identities $c_{i-1}+b_i=\delta$ and
$c_{t-2}+a_1=\delta$ cover intervening unit vertices, with equality in
layer 6 even at $p=1$. The first and last unit vertices each see an adjacent layer of weight
$\delta$ and have additional neighbors on the other side.
The two end degrees on each side are $t\delta$ and $t\delta+1$.

There are $t-1$ unit vertices per period and only one extra final junction.
Telescoping the pair totals gives
$S=(t-1)(1+\delta)+\eta=t\delta-\lambda-1$. Hence
$n=pS+4r\delta+1$, $D=pP+4$. Since $mt-rP=1$, each repetition adds
$[m(\lambda+1)-\delta]/(r\delta)\ge m/(r\delta)$ to $D-mn/(r\delta)$.
At $(r,\delta)=(4,8778)$ I obtain $g=5$, $S=60647$ and gap
$(p-1)/3192-40$. Counting one extra vertex per period would erase the
slope for every divisible degree. The layer indices rule that out.

**Odd case.** For $k=2r-1\ge7$, $\delta\ge5k^4$, $\mu\ge2$ use
$U,V,R$ as in the report. Each adjacent pair uses at most $k$ classes.
The first degree is $2U+(k-3)V\ge\delta$. In the middle layer,
$6U+(k-4)V-\delta\ge\delta(k-7)/(3(k-1)(k-3))$. The other tests reduce to
$3U+(k-2)R\ge\delta$ or $(k-1)R\ge\delta$, including the last layer.
The $\mu-1$ junctions give $\mu Q-1$ layers and $\mu w-1$ vertices,
where $Q=3k-5$ and $w=6U+(k-3)V+k(k-3)R+k-2$.

The new vertex has exactly $\delta$ neighbors, all neighbors of the
central vertex, so it can share its color. Mapping it to that vertex
preserves every edge and fixes the old graph, hence preserves old
distances. Its eccentricity is at most $2+(\mu Q-2)/2\le\mu Q-2$.
Thus the minimum is exactly $\delta$, $n=\mu w$ and $D=\mu Q-2$.

Setting $C_k=3-2/k$, $f=k-1-2/[3(k-1)]$, the three ceiling errors give
$0<w-\delta f<k^2-k+1$. Consequently

$$
Q-C_kw/\delta>\frac{2}{3k(k-1)}-\frac{3}{5k^2}>0.
$$

At $k=7$ I obtain $w=70707,70745$ for $\delta=12005,12007$
respectively, with $k\delta Q-(3k-2)w=1127,629$.

## Application

Both thresholds imply $\delta\ge\lceil3k/2\rceil-1$. Both constructions
are connected and $k$-colorable, hence $K_{k+1}$-free. For each fixed
allowed pair both order and additive excess grow without bound, defeating
any fixed starting order and additive constant in either form of
Conjecture 1.3. For even $k=2r$, $C_k=m/r$ and imposing $m\mid\delta$
gives precisely the required part (ii) counterexamples. For odd $k$,
$Q-C_{k+1}f=2/[3k(k-1)]-2f/[k(k+1)]<0$, so using the next even
coefficient would lose the advantage. The report keeps the two applications
separate. No conclusion follows here for the remaining part (ii) pairs
or for part (i).
