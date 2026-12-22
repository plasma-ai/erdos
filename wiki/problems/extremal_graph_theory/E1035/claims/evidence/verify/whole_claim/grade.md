---
name: problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim/grade
title: "Problem 1035 — grade of the written proof review"
desc: |
  Grade for Problem 1035. The dimension is arbitrary. The host is a simple
  undirected graph and the copy may have extra edges in the host.
created: 2026-12-22T04:31:40Z
updated: 2026-12-22T04:31:40Z
---

# Problem 1035 — grade of the written proof review

***

**PASS.** I accept the independent review in `report.md` and its verdict
**refutation-failed** for the full written argument and its application
to the supplied question. I found no unsupported essential inference,
failure of a parameter estimate or defect in the review contract.

**Grader.** Independent mathematical grader (GPT-6), in a fresh context
separate from the authors and reviewer. I had no part in preparing the
subject or producing the review. I received only this grading assignment.
Graded 2026-12-22 04:30:06 UTC.

## Subject and independence

All packet paths are relative to this grade. I read `verification.md`,
`subject.md` (freeze 2026-12-22 04:22:45 UTC), `report.md` (examination
2026-12-22 04:23–04:28 UTC), the 503-line `Spanning_Hypercubes.tex.txt`
and the text of `hall.pdf`, pp. 26–27. The proof is the supplied copy of
*Spanning hypercubes in graphs of high minimum degree*, 12 December 2026,
`paper/Spanning_Hypercubes.tex` at the version named in `subject.md`,
with acknowledgments omitted. The targets are the Statement in
`wiki/problems/extremal_graph_theory/E1035/_index.md` and the Claim in
`wiki/problems/extremal_graph_theory/E1035/claims/2026_12_12_howe_huffman_kohlmeyer_kruer.md`.

The independent reviewer (GPT-6) records a fresh refutation assignment,
no role in authorship or prior use, the allowed and actual reading, a
fixed subject and no outside exposure. The packet contains the problem,
claim, argument, source premises and review rules. I found no private
advocacy or sibling verdict in the review inputs. The line references,
attacks and deductions agree with those inputs. I accept the isolation
record on that basis. I cannot independently observe the reviewer's
earlier context or compare the extraction to a live tree. I used no
outside material or communication.

## Contract and mathematical findings

The restatement preserves both omission bounds, the diagonal pairs,
the quantifiers over graphs, relations and dimensions, the strict
degree threshold and the prescribed split in the large range. The
report supplies three independent derivations, specific attempts at
refutation, premise boundaries and verdicts for all ten audit items.
I checked the following points against the proof.

1. **Tests and concentration.** A Hall-deficient set omits a column,
   so its mass is at most $1-d$. A first gain of at least $d$
   exists. A union of mass below one cannot take $Q$ gains of
   at least $q$. Padding is legitimate, and stopping gives strict
   inequality below $q$ even if an earlier gain equalled $q$.
   This produces an in-range test from a family fixed in advance.
   In Lemma 4 each prefix removes at most $\Delta m$ mass. The
   count weighted by products is therefore at least
   $(P+\Delta m)^K$ on the tail event and has expectation at most
   $P^K$. Reflexivity excludes repeated indices. The argument works
   also for $P=0$, with the event empty if $P+\Delta m>m$.

2. **Uniform constants and overlap.** For $z=e^{bn/2}$ the lower
   dimension bound gives $n+1,C,T\le z$. The two conflict costs
   after scaling by $K$ are at most $z^{61}(z^2+1)z^{-200}<z^{-6}$.
   The log cost of the tests and columns over all levels is at most
   $\log(2z)+z^{23}-z^{54}$. The factors in (5) use at most
   $z^2$ and $z^7$ against $z^{200}$. These bounds absorb the
   ceilings and are uniform in $n$. The clipped clock estimate gives
   $(\sum X_u)^2\le1056t\sum X_u^2$. At the last level
   $m\xi_{L_*}<1$ removes every exceptional row. The ratios change
   by at most $2^{64}<D$ per metric unit. Initial intervals lose
   at most $4Bt_i$ on rounding and their union uses the maximum
   length at each center and level. This gives (6) since
   $48BD^2\le C$. Separately, use of an index forces
   $a_{yu}\ge7^n$, giving the global fraction
   $5^n/(2^n(13/5)^n)=\lambda$. This last bound is what controls
   conflicts for shared samples.

3. **Selection and dependence.** The hidden column restricts the
   prefix likelihood by the factor $\mu(S_i)$ after averaging.
   The bound on $r_{i,s}$ pays for the joint density of neighboring
   levels even at $s=M_i$. The log cost of distinct candidate
   windows is at most $10^{125}it_i$ against $10^{150}it_i$
   in (7). The height maximum excludes a failure at its own level,
   and $2\xi_i\le\tau_j\tau_i$ for $i\ge j-1$ gives (8).
   The reviewer's selection-bias attack identifies a genuine danger.
   Only positive levels determine failures. Nonnegative scores on
   the predetermined eligible sets bound the selected positive rows.
   Fresh zero samples allow concentration on exactly the height-zero
   rows, with both zero-level requirements reimposed. No concentration
   on an adaptively chosen set with its original samples is used.

4. **Scores and margins.** In (16) independence is between disjoint
   blocks of indices. Only the event requiring a whole block in the
   small intersection pays the comparison factor. The two remainders
   are bounded by $d^3$, and the small-support mean is at most
   $e^{-6n}$ before Markov. For $\alpha\le1/4$ the geometric
   mean uses $\tau_i(Bt_i^2)^4\le\tau_{i-1}^2$. The accumulated
   error is at most $5(n+1)d^3\le0.05\alpha^2$. For
   $\alpha\ge1/4$ the slack is at least $19d/80>5d^3$.
   The endpoints $d,1-d$ are included. A fixed unweighted height
   error would be insufficient as $d$ tends to zero.

5. **Permutation and columns.** The window containment gives (10).
   The two bounds in (9) control missing labels among ordinary lists.
   For an exceptional position the minimum height among all lists no
   larger than its own gives $2|S_x|\le|\mathcal L(x)|$, including
   ties. Every resulting assignment admits a completion by minimum
   degree at least half the remaining size. With the exceptional
   assignment fixed, switching has at least $(1-4\varepsilon)m$
   partners and the output locates the partner by its label. Averaging
   preserves (11) even if completion counts vary. For (14) one drops
   factors at least one before comparing assignments on disjoint
   balls. The samples are then fixed. For columns, (11) separately
   bounds a conditional miss by $2\eta$ per ordinary position.
   Thus a new height-zero ball succeeds with probability at least
   $e^{-8\eta n}\ge\sqrt d$ on every relevant positive-probability
   history. The joint bounds give all three final error costs below
   $1/100$ each. The reviewer's two syndrome examples correctly
   defeat shortcuts using the identity map while leaving the freedom
   to choose the first permutation intact.

6. **Application.** Both cross omission counts are below $2cm=\eta m$
   in any equal split. Deleting the first bit within each parity class
   is bijective and gives exactly the closed-ball constraint. For
   $0\le r\le10^{130}$, $rc\le5\cdot10^{-121}$, so the forbidden
   unions cover fewer than $N$ vertices. The swap avoids adjacency
   between its two positions, fixes every incident bad edge and
   preserves all other edges. The degree hypothesis is impossible
   for $cN\le1$, including $r=0$. The large range begins at
   $10^{130}+1$. The same $c=1/(2\cdot10^{250})$ works throughout.

## Premises and limits

Hall's Theorem 1 and definitions on the supplied pp. 26–27 allow
repeated sets indexed separately. I checked the statement and both
finite applications, and the report's induction proves the needed
case independently. I did not assess the full source proof of Hall's
theorem. Markov's inequality and the finite union bound are supplied
and derived. The other named methods have proofs here. No native
ledger premise, batch dependency, computational certificate, numerical
enclosure or reproduction claim is consumed.

This grade covers the written proof and the affirmative answer
under the simple undirected graph and non-induced subgraph conventions.
It leaves historical and priority claims, outside editions, formalizations,
durable repository filing and live standing unassessed. It assigns no
native claim tier.
