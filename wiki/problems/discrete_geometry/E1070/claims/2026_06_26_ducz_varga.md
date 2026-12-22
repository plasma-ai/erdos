---
name: problems/discrete_geometry/E1070/claims/2026_06_26_ducz_varga
title: Dúcz and Varga's unit-distance graph with independence ratio below 1/4
desc: |
  Dúcz and Varga's arXiv preprint proves that some finite planar unit-distance
  graph has independence ratio below $1/4$, so $f(n)<n/4$ for all large $n$ and
  the particular question has answer no. The estimate remains open.
authors:
- Ákos Dúcz
- Dániel Varga
status: accepted
claim: disproved
scope: partial
settles: [quarter]
evidence:
- reviewed
published: 2026-06-26
submitted: 2026-07-29
links:
- url: https://arxiv.org/abs/2606.28157v1
  kind: preprint
  date: 2026-06-26
- url: https://github.com/danielvarga/udg-independence-ratio/tree/9a8ae2a9d5faad3e7474353a88585554f7ca1f9d/formalization
  kind: formalization
  date: 2026-08-20
- url: https://github.com/bbeatrix/unit-distance-graph-independence-ratio/tree/62f17656f8788ebc7f244c87af24ed5435e69a5a
  kind: formalization
  date: 2026-07-11
- url: https://www.erdosproblems.com/forum/thread/1070/proof-claims#proof-claim-163
  kind: discussion
  date: 2026-07-29
- url: https://www.erdosproblems.com/forum/thread/1070
  kind: discussion
  date: 2026-06-29
created: 2026-10-07T07:44:21Z
updated: 2026-12-22T04:15:20Z
---

***

**Claim.** Ákos Dúcz and Dániel Varga, *A unit-distance graph in the plane with
independence ratio below 1/4*, arXiv:2606.28157, posted 26 June 2026, announced
by Varga in the problem's thread on 29 June 2026 as answering the second part of
the question in the negative, and submitted as a partial proof claim on the
erdosproblems.com proof-claims tab of
[[problems/discrete_geometry/E1070/_index|Problem 1070]] on 29 July 2026; the
tab records the result as obtained using GPT-5.5 and Codex, and its notes say
that the authors developed the mathematical ideas and the proof themselves, with
the systems used as a programming aid, which the notes call crucial to finding
the description of the optimal face below. Their Theorem 1 states that there is
a finite unit-distance graph $G$ in the plane, a finite set of points with an
edge between every two at Euclidean distance one, with $\alpha(G)/|V(G)|<1/4$.
Taking its $n=|V(G)|$ vertices as the point set, any $n/4$ or more of them
contain two at distance one, so $f(n)<n/4$ for that $n$ and the particular
question, whether $f(n)\ge n/4$ for every $n$, has answer no; disjoint copies of
$G$ placed far apart extend this to every large $n$, as the Covers paragraph
states. The authors work in the geometric fractional chromatic number framework
of Matolcsi, Ruzsa, Varga and Zsámboki [MRVZ23]: adding two points to that
paper's 27-vertex graph gives a 29-vertex unit-distance graph whose geometric
fractional chromatic number exceeds $4$ (their Lemma 1,
$\chi_{gf}(G_{29})>4.0007$, certified by a rational dual solution of a linear
program with $16\,860$ variables and $498\,168$ constraints; the paper says that
the certificate is not claimed to be optimal and that the exact value of
$\chi_{gf}(G_{29})$ is not determined), and the two blow-up theorems of [MRVZ23]
give finite unit-distance graphs with independence ratio arbitrarily close to
$1/\chi_{gf}(G_{29})$, among them the graph of Theorem 1, which is shown to
exist and not written down, its size being astronomical. The search for the two
points rests on a description of every optimal geometric fractional coloring of
the 27-vertex graph as a convex combination of $23$ extremal ones. The theorem
contradicts Conjecture 1 of [MRVZ23], that the upper bound $f(n)\le(1/4+o(1))n$
is sharp, and the paper's corollaries give $\chi_f(\mathbb R^2)>4$ for the
fractional chromatic number of the plane (Corollary 1), $\chi(\mathbb R^2)\ge5$
again (Corollary 2), and $m_1(\mathbb R^2)<1/4$ (Corollary 3), the last a new
proof of a result of Ambrus, Csiszárik, Matolcsi, Varga and Zsámboki, who proved
$m_1\le0.247$. The paper's source card is
[[../library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/_index|ducz_2026_unit_distance_graph_plane_independence_ratio]].

**Submission note.** Posted to erdosproblems.com as a proof claim by Ákos Dúcz
and Dániel Varga (account danielvarga) on 29 July 2026, giving "GPT-5.5 and
Codex" as the AI used:

> We prove the existence of a finite unit-distance graph $G$ in the plane with
> independence ratio $\alpha(G)/|V(G)|$ strictly smaller than $1/4$. This
> answers the second part of problem #1070. Our result disproves Conjecture 1
> of Matolcsi et al. [MRVZ23], mentioned in the current Erdős Problems writeup,
> which asserts that their upper bound $1/4$ is sharp. We build on the
> geometric fractional chromatic number framework of [MRVZ23]. We characterize
> the optimal face of the large linear program underlying their result, showing
> that it is the convex hull of only 23 rational extreme points. This
> unexpectedly rigid structure makes it possible to attack the search for
> improvements as a constraint satisfaction problem. Notes: - There are two
> questions posed under #1070. We fully answer the completely well-defined
> second part: it is NOT true that $f(n)\ge n/4$. If the first half is to be
> interpreted as determining the constant $c$ such that $f(n)=cn+o(n)$, our
> very-much-not-impartial opinion is that it is better to split the two
> questions into two problems. The first will require very different
> techniques. - The mathematical ideas and proof were developed by the authors,
> with AI used only as a programming aid. However, the aid was crucial: the
> possibility of fully characterizing the optimal face was surprising, and
> would probably have been missed without using AI.

**Covers.** The answer to the quarter question is no. For a graph of
order $M$ and ratio $r=\alpha(G)/M<1/4$, take separated copies and
$n\bmod M$ isolated points. This gives
$f(n)\le rn+(1-r)(n\bmod M)<n/4$ for all sufficiently large $n$.
For each fixed graph $\limsup f(n)/n\le r$. Varying the graph gives
$\limsup_{n\to\infty}f(n)/n\le1/\chi_{gf}(G_{29})<1/4.0007$.
The claim is partial because the general estimate remains open.

**Depends on.** The rational certificate in
[[../library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/lemma_1|Lemma 1]]
gives a strict lower bound for the geometric fractional chromatic
number. The
[[../library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/theorem_1|proof of Theorem 1]]
uses the constructions of Matolcsi, Ruzsa, Varga and Zsámboki
([arXiv:2311.10069v4](https://arxiv.org/abs/2311.10069v4), §3).
The review justifies the restriction and boundary counts, counts only
translations with nonempty intersection and uses separated copies to
obtain absolute approximation. It proves the needed transfer steps
directly. The description of the 27-point optimal face is search
context and plays no part in these deductions.

**Acceptance.** Plasma AI accepted the written proof in
[arXiv:2606.28157v1](https://arxiv.org/abs/2606.28157v1) on 22 December
2026 UTC. An independent mathematical reviewer (GPT-6) returned
[[../library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence/verify/quarter/report|refutation-failed]]
for Lemma 1 and the finite check, Theorem 1 and the approximation, and
the quarter question and its consequences. A separate mathematical
grader (GPT-6) gave all three a
[[../library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence/verify/quarter/grade|grade of PASS]].
Both worked in fresh contexts. Two exact calculations checked the
29-point graph and all 498,168 dual inequalities. The verdicts cover
the reconstruction with the source qualifications above. They do not
cover optimality, the smallest possible witness, the other corollaries
or any formal proof.

**Formalization.** Beatrix Benkő's Lean 4 development, linked above at its
pinned commit, declares itself a formalization of Theorem 1 of the paper and
proves it as `UnitDistanceGraphs.exists_independenceRatio_lt_quarter`; its
README reports the axioms `propext`, `Classical.choice` and `Quot.sound` plus
thirteen `native_decide` axioms, all entering through the linear-program
certificate checks, and no `sorry`, and says that the formalization was
developed with the assistance of Anthropic's Claude models. Varga's repository,
the formalization link the tab gives, holds a fork of that development beside a
Python check of the graph and of the rational certificate, and its README says
that the fork formalizes the theorem together with the paper's corollaries. Both
are the claimants' result formalized, so they are links on this page and not
claims of their own. The corpus has built neither, so no `formalized` evidence
is listed.

The two
[[../library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence/_index|numerical inputs]]
from Varga's fork are read as text. The checks use the coordinates
and certificate entries without running Lean or the authors' Python.

**Source coverage.** The recorded search covers the erdosproblems.com
page and proof-claims tab and the preprint's arXiv record. Bloom's
catalog labeled the problem open up to 6 October 2026. The page was
last edited on 22 January 2026. No refereed publication is cited here.
