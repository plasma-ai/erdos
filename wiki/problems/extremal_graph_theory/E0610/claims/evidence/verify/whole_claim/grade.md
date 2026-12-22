---
name: problems/extremal_graph_theory/E0610/claims/evidence/verify/whole_claim/grade
title: "Problem 610 — Independent grade of the written proof review"
desc: |
  Grade of the review of the note on Problem 610 under the two
  stated premises.
created: 2026-12-22T04:31:37Z
updated: 2026-12-22T04:31:37Z
---

# Problem 610 — Independent grade of the written proof review

***

**PASS** for `report.md`. The whole-claim verdict **refutation-failed**
is supported.

Graded 2026-12-22 04:27:25 UTC by a separate independent grader (GPT-6).

## Scope and independence

I graded the independent reviewer’s (GPT-6) report dated 2026-12-22 04:24
UTC against the supplied `verification.md`. The freeze in `subject.md` is
2026-12-22 04:22:45 UTC. The reviewed sections are the Statement of
`wiki/problems/extremal_graph_theory/E0610/_index.md` and the Claim of
`wiki/problems/extremal_graph_theory/E0610/claims/2026_04_21_przemek_chojecki.md`.
I checked these extracts against the entire argument of *A note on the
clique-transversal number*, 21 April 2026, `note.pdf`, pp. 1–4, with the
premises in `joret.pdf`, printed pp. 2–3, and `kim.pdf`, typescript pp. 1–2.
Short file names denote the copies alongside this grade.

I had a fresh, isolated grading assignment and no part in authorship, the
review, or prior use of the result. I read only the six files identified
above. The reviewer records a separate fresh adversarial assignment, no
role in developing or applying the proof, the allowed and actual readings,
an unchanged frozen subject, and no excluded communication or search.
The supplied subject contains the question, claim, mathematical sources and
scope, with no prior verdict or private advocacy. The report’s examples,
constants and objections can all be derived from these inputs. I see no
evidence of contamination. This judgment relies on the recorded separation
and supplied extraction. I did not independently reconstruct private
communications or compare anything with a checkout.

## Contract and coverage

The report states the graph convention, the universal and existential
quantifiers at each sufficiently large order, and both consequences. It
includes three independent derivations, concrete attempts to defeat the
proof, explicit premises and reading depth, and a scoped verdict. The ten
checklist entries cover the general failure modes and named patterns,
including the direction of the extremum, uniformity, realizability and
composition. No step assumes the conclusion or extrapolates from examples,
a density statement, an average or a substitute graph model. The only
auxiliary induction reduces a positive integer to one. No native premise
is consumed, even in the consequences. There is no standing or batch order
to resolve. No earlier ruling is quoted. No computation, harness, replay,
formalization or second review cycle is at issue.

## Mathematical findings

- **Definition and Lemma 2.** For a finite simple undirected graph of
  positive order, the only singleton maximal cliques are isolated vertices.
  A complement is admissible precisely when it contains no counted maximal
  clique of the original graph. Hence the largest admissible size is
  $n-\tau(G)$. A minimum clique colouring uses $1\le q\le n$ colours,
  so some admissible class has size at least $\lceil n/q\rceil$. The
  report correctly tests maximal versus maximum on $K_3\sqcup K_2$, and
  shows on $K_3$ why a class can have edges. Edgeless graphs have $q=1$
  and $\tau=0$. The quotient is not used at order zero.
- **Theorem 3 and Corollary 4.** The Joret–Micek–Reed–Smid excerpt
  (arXiv:2006.11353v1 as supplied) uses precisely this convention on p. 2.
  Corollary 2 on p. 3 gives $q\le A\sqrt{n/\log n}$ uniformly for all
  large orders. With $F(n)=\sqrt{n\log n}$ this yields
  $n-\tau(G)\ge n/q\ge F(n)/A$. The report also checks the reduction
  from the source’s degree theorem. At most $n/F(n)$ disjoint blocks
  are removed. Above a fixed threshold at least three, $d/\log d$
  increases and $2F(n)/\log F(n)\le 4n/F(n)$ for large $n$ with natural
  logs. Greedy colouring covers bounded degree. The centres are independent,
  each neighbourhood clique extends by its centre, and a global maximal
  clique in the remainder is still maximal there. Distinct palettes prevent
  a monochromatic clique crossing these parts.
- **Lemma 5.** In a triangle-free graph the counted cliques are exactly
  the edges, since extending any edge would create a triangle. Complements
  of vertex covers are exactly independent sets, including the possibility
  of all the isolated vertices. Thus $\tau=n-\alpha$ on that family.
- **Theorem 6.** Kim’s Theorem 1.1 on p. 1 gives a triangle-free graph
  with $\alpha\le9F(n)$ at every sufficiently large integer order. The
  lower Ramsey estimate following Corollary 1.2 on p. 2 has coefficient
  $(1-o(1))/162$. The report checks it in the forward direction as well.
  For $m=\lfloor t^2/(162\log t)\rfloor$ sufficiently large,
  $81m\log m<t^2$ since $\log m<2\log t$. This proves $R(3,t)>m$
  by restriction and agrees with the source definition. The auxiliary
  finiteness proof has the right count. When a vertex has fewer than $t$
  neighbours among $t+R(3,t-1)$ vertices, it has at least $R(3,t-1)$
  other nonneighbours.
- **Strict inversion and order.** The note’s comparability symbol alone
  would hide the dependence on $B$. In fact for any fixed $B>0$ and
  $t=\lceil BF(n)\rceil$, $t^2/(n\log t)\to2B^2$ since
  $\log t/\log n\to1/2$. The report gives an even simpler adequate
  bound. Take $a=1/324$ and $B=20$. Eventually $t\le n$ and $t$ is
  above Kim’s threshold, so $R(3,t)\ge(400/324)n>n$. This rules out
  the attempted one-vertex shortage. The witness at $R(3,t)-1$ restricts
  to an induced graph on exactly $n$ vertices, preserving both exclusions.
  Integrality yields $\alpha\le t-1<20F(n)$. The report’s $C_5$
  examples correctly show why adding an isolate or deleting an edge
  could lose the independent-set bound. The note’s own route survives
  without replacing it by the direct theorem.
- **Corollary 7, Theorem 1 and both answers.** The graph families are
  finite up to labelling and nonempty. The minimum deficit is $n-T(n)$,
  between $F(n)/A$ and $20F(n)$ eventually. The former bound applies
  to every graph. For a common integer threshold $N\ge2$, the reported
  $c_*=\min\{1/(2A),1/F(N)\}$ works also below $N$ since any singleton
  may be omitted and $F$ increases. At $n=1$ the required saving is zero.
  Taking $\omega(n)=c_*\sqrt{\log n}$ gives the other answer and
  diverges. The two-sided estimate remains asymptotic. Kim’s witnesses
  also give $\chi_c\ge n/(9F(n))$, confirming order sharpness. The
  earlier numerical upper bound follows eventually since
  $c_*\sqrt{\log n}$ exceeds $\sqrt2$. In Remark 8,
  $n-T(n)\le f(n)$ by restriction of the minimum to triangle-free
  graphs. The proposed reverse inequality would imply equality, which
  the estimates leave open.

## Limits

I found no unsupported essential deduction or assignment defect affecting
the frozen mathematical review. This grade accepts the written source
argument with the two external results at statement depth. It does not
verify their full proofs, historical attributions, other editions or any
formal proof. The packet supplies private copies without repository paths
for the PDFs. I have not checked archival availability in an ordinary
clone or the wording of any later standing record. This private grade
makes no separate native tier assertion.
