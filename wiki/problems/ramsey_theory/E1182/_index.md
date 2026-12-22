---
name: problems/ramsey_theory/E1182
title: Problem 1182
desc: |
  Asks how many edges some or every connected graph on $n$ vertices
  can have while retaining Ramsey number $2n-1$ against a triangle.
  The maximum edge count is $\Theta(n^{3/2}\sqrt{\log n})$ and the
  universal threshold is $\Theta(n)$.
tags:
- Graph theory
- Ramsey theory
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:46:57Z
---

# Problem 1182

[[problems/ramsey_theory/_index|..]]

[[problems/ramsey_theory/E1182/claims/_index|claims/]]: The 7 claim pages of Problem 1182, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(n)$ be maximal such that there is a connected graph $G$
with $n$ vertices and $f(n)$ edges such that

$$
R(K_3,G)= 2n-1.
$$

Let $F(n)$ be maximal such that every connected graph $G$ with $n$ vertices and
$\leq F(n)$ edges has

$$
R(K_3,G)= 2n-1.
$$

Estimate $f(n)$ and $F(n)$. In particular, is it true that $F(n)/n\to \infty$?

**Formulation.** The erdosproblems.com wording (page last edited 11 April 2026).
$R(K_3,G)$ is the least $N$ such that every two-coloring of the edges of $K_N$
contains a red triangle or a blue copy of $G$; for connected $G$ on $n$ vertices
$R(K_3,G)\ge2n-1$ always, so the equation asks for equality, which the sources
call $G$ being $3$-good (or $K_3$-good). The letters follow Erdős's 1978 problem
paper, $f$ for the threshold reached by some graph and $F$ for the threshold
every graph meets. Burr, Erdős, Faudree, Rousseau and Schelp write $f(n)$ for
erdosproblems.com's $F(n)$ and $g(n)$ for erdosproblems.com's $f(n)$, and Brandt
writes $f(n,3)$ and $g(n,3)$ in their sense; every bound below is written in
erdosproblems.com's letters. Erdős's 1978 definitions (printed p. 33) do not
require $G$ to be connected and write $r(K_3;G(n;\ell))\le2n-1$; the connected
form is the 1980 paper's. Trivially $F(n)\le f(n)$, and Chvátal's theorem for
trees gives $F(n)\ge n-1$ (the erdosproblems.com remark; Chvátal's paper is not
held). Chvátal's bound has no claim page: the 1980 bound $(17n+1)/15$ supersedes
it for every $n\ge4$, and for $n\le3$ the 1980 table gives the exact values, so
it settles nothing the 1980 page does not.

**Status.**
[[problems/ramsey_theory/E1182/claims/2026_11_28_liesegang|Liesegang]]
proves in Lean that

$$
f(n)=\Theta(n^{3/2}\sqrt{\log n}),\qquad F(n)=\Theta(n).
$$

Liesegang adapts
[[problems/ramsey_theory/E1182/claims/2026_09_10_gu|Gu's triangle-free process argument]]
to obtain an upper bound on $f$ matching the lower bound of
[[problems/ramsey_theory/E1182/claims/1980_01_01_burr_erdos_faudree_rousseau_schelp|Burr, Erdős, Faudree, Rousseau and Schelp]]
up to a constant factor. The linear upper bound on $F$ rules out
$F(n)/n\to\infty$.

**Source.** [erdosproblems.com/1182](https://www.erdosproblems.com/1182),
accessed 2026-09-18: the problem page (OPEN, with the erdosproblems.com note
that no finite computation can settle it; last edited 11 April 2026; source keys
[Er78, p. 33], [BEFRS80]; commentary citing [Br96]), its three-comment
discussion thread (14--15 March 2026) and its proof-claim tab with one
full-proof claim (submitted 10 September 2026); by 2026-10-06 the thread had
four comments and the tab two claims, the label and the commentary unchanged.
Cite as: T. F. Bloom, Erdős Problem #1182, https://www.erdosproblems.com/1182,
accessed 2026-09-18.

**References.**

- [BEFRS80] Burr, S. A., Erdős, P., Faudree, R. J., Rousseau, C. C. and Schelp,
  R. H., An extremal problem in generalized Ramsey theory. Ars Combin. 10
  (1980), 193--203. Definitions p. 193; Table I p. 194; Theorems 1 and 2 p. 198;
  Theorem 3 and the Question p. 202. Library home:
  [[../library/ramsey_theory/burr_1980_extremal_problem_generalized_ramsey_theory/_index|burr_1980_extremal_problem_generalized_ramsey_theory]].
- [Br96] Brandt, S.,
  [[../library/ramsey_theory/brandt_1996_expanding_graphs_ramsey_numbers/_index|Expanding graphs and Ramsey numbers]].
  Preprint No. A 96-24, Serie A Mathematik, Freie Universität Berlin, December
  1996, 10 pp. Pp. 3--4 and 7--8. The copy read is a Ghostscript conversion of
  the preprint's PostScript, which the library does not hold.
- [Er78] Erdős, P., Problems and results in combinatorial analysis and
  combinatorial number theory. Proceedings of the Ninth Southeastern Conference
  on Combinatorics, Graph Theory, and Computing (Florida Atlantic Univ., Boca
  Raton, Fla., 1978), Congressus Numerantium XXI (1978), 29--40; Section 4,
  printed pp. 33--34. Library home:
  [[../library/extremal_graph_theory/erdos_1978_problems_results_combinatorial_analysis_combinatorial_number/_index|erdos_1978_problems_results_combinatorial_analysis_combinatorial_number]].
- [Cl77] Clancy, M., Some small Ramsey numbers. J. Graph Theory 1 (1977),
  89--91; [FRS] Faudree, R. J., Rousseau, C. C. and Schelp, R. H., All
  triangle-graph Ramsey numbers for connected graphs of order six (listed in
  [BEFRS80] as "to appear in J. Graph Theory"). Neither held; the values of
  Table I for $n=5$ and $n=6$ are attributed to them by [BEFRS80], p. 195.
- [Sp77] Spencer, J., Asymptotic lower bounds for Ramsey functions. Discrete
  Math. 20 (1977), no. 1, 69--76, DOI 10.1016/0012-365X(77)90044-9. Theorem 2.1,
  printed p. 72 (PDF p. 4 of the publisher's open-archive scan),
  "$R(3,t)\ge(c-o(1))(t/\ln t)^2$, $c=1/27$", the input of [BEFRS80]'s Theorem
  1(b) (its display (2)) and, through the local-lemma reduction (1) on p. 73
  (PDF p. 5) that proves it, of the upper bound of its Theorem 2. Library home:
  [[../library/ramsey_theory/spencer_1977_asymptotic_lower_bounds_ramsey_functions/_index|spencer_1977_asymptotic_lower_bounds_ramsey_functions]];
  paged at
  [[../library/ramsey_theory/spencer_1977_asymptotic_lower_bounds_ramsey_functions/theorem_2_1|theorem_2_1]]
  and
  [[../library/ramsey_theory/spencer_1977_asymptotic_lower_bounds_ramsey_functions/theorem_1_1|theorem_1_1]].
- [AKS80] Ajtai, M., Komlós, J. and Szemerédi, E., A note on Ramsey numbers. J.
  Combin. Theory Ser. A 29 (1980), no. 3, 354--360, DOI
  10.1016/0097-3165(80)90030-8. The input of the lower bound of [BEFRS80]'s
  Theorem 2 (which [BEFRS80] cite from the same authors' Sidon-sequence paper,
  their [1]): Theorem 3, printed p. 358 (PDF p. 5 of the publisher's
  open-archive scan), $R(3,x)<100x^2/\ln x$. Library home:
  [[../library/ramsey_theory/ajtai_1980_note_ramsey_numbers/_index|ajtai_1980_note_ramsey_numbers]];
  paged at
  [[../library/ramsey_theory/ajtai_1980_note_ramsey_numbers/theorem_3|theorem_3]].
- [Su07] Sudakov, B., Ramsey numbers and the size of graphs. SIAM J. Discrete
  Math. 21 (2007), no. 4, 980--986, DOI 10.1137/060667360 (published online 12
  December 2007); arXiv:0706.4102 (v1, 27 June 2007). The lower bound
  $R(K_s,G)\ge c(m/\log m)^{(s+1)/(s+3)}$ for every graph $G$ with $m$ edges,
  $s\ge3$, as the abstract states it; the paper is not held and its proof is not
  checked.
- [NR09] Nikiforov, V. and Rousseau, C. C., Ramsey goodness and beyond.
  Combinatorica 29 (2009), 227–262, DOI 10.1007/s00493-009-2409-2.
  [[../library/ramsey_theory/nikiforov_rousseau_2009_ramsey_goodness_beyond/_index|Library card]].
- [BBH98] Brandt, S., Brinkmann, G. and Harmuth, T., All Ramsey numbers
  $r(K_3,G)$ for connected graphs of order 9. Electron. J. Combin. 5 (1998),
  R7. Not held; a lead cited in the thread comment of 28 September 2026 for
  the exact values of both functions through $n=12$.

**Formalization.** The
[Formal Conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1182.lean)
(read 2026-12-20) links parts (i)–(iii) to
[Liesegang's Lean development](https://palomar-registry.org/entry?id=PALOMAR-2026-11-28-000021&version=1).
The tree theorem and $F(n)\ge n-1$ link to
[Skyler Niedzielski's registration](https://palomar-registry.org/entry?id=PALOMAR-2026-12-13-000011&version=1).
Gu's own formalization assumes the concentration estimates specified on
p. 10 of the Hexagon version. Liesegang proves the estimates needed for
the upper bound on $f$ within the Lean development.

## Current assessment

**The question.** Both estimates are orders of magnitude, as in Erdős's
1978 discussion below. In defining $F(n)$ one restricts the threshold
to at most $\binom n2$. This gives $F(1)=0$ and $F(2)=1$. For $n\ge3$
the red cycle on $2n-1$ vertices has no triangle and its complement
contains no $K_n$, so the restriction is automatic.

**The erdosproblems.com formulation of 2026-09-18T10:39Z.** Bloom's
catalog labeled the problem OPEN. The commentary attributes the
problem to Burr, Erdős, Faudree, Rousseau and Schelp, records $f(n)\ge F(n)$,
$R(K_3,G)\ge2n-1$ for connected $G$ and $F(n)\ge n-1$ from Chvátal's theorem,
quotes [BEFRS80]'s $\frac{17n+1}{15}\le F(n)\le(\frac{27}4+o(1))n(\log n)^2$
(the lower bound holding for all $n\ge4$), Brandt's improvement $F(n)\le84n$
with the author's expectation $2n<F(n)<6n$ for large $n$ (which the commentary
notes answers the final question in the negative), [BEFRS80]'s
$n^{3/2}(\log n)^{1/2}\ll f(n)\ll n^{5/3}(\log n)^{2/3}$, the values $1,2,5,7,8$
and $1,2,5,8,12$ for $n=2,\ldots,6$, and the general $K_m$ bounds
$n^{2/(m-1)}\ll F_m(n)-n\ll n^{4/(m+1)+o(1)}$ and
$n^{1+1/(m-1)}\ll f_m(n)\ll n^{1+2/m+o(1)}$. The thread (three comments, 14--15
March 2026) reports a reconstruction of Brandt's preprint in LaTeX and links to
the `.dvi` and `.ps` files on the Freie Universität preprint server; the
erdosproblems.com commentary was updated in response. The proof-claim tab
carries one full-proof claim (below). The community database record of
2026-09-18 says open (7 March 2026) and not formalized.

**Origin.** Erdős's 1978 problem paper, Section 4, printed p. 33: "Denote by
$f(n)$ the largest integer for which there is a $G(n,f(n))$ so that"
$r(K_3;G(n;f(n)))\le2n-1$ (the display is printed one closing parenthesis
short), then "$f(n)>cn\log n/\log\log n$. $f(n)<n^{5/3+e}$ [sic] follows easily
by the probability method. We have no idea of the true order of magnitude of
$f(n)$" (the exponent is printed with a typed letter e where p. 34 prints
$\varepsilon$), then "Let $F(n)$ be the largest integer so that for every
$\ell\le F(n)$ and every $G(n;\ell)$" the displayed $r(K_3;G(n;\ell))\le2n-1$
holds, and on p. 34: "Clearly $f(n)\ge F(n)$. It seems certain that
$f(n)/F(n)\to\infty$, $F(n)/n\to\infty$. We have no idea of the true order of
magnitude of $F(n)$ and $f(n)$." This is the erdosproblems.com key [Er78, p.
33]; the closing question of erdosproblems.com is the second of Erdős's 1978
expectations, refuted for connected graphs by [NR09]. The 1978 lower bound
$cn\log n/\log\log n$ for $f(n)$ carries no reference and was superseded
in 1980. The 1980 paper then defines the connected versions, tabulates the small
values and proves the bounds below, and singles out the same question in its
Section 5
([[../library/ramsey_theory/burr_1980_extremal_problem_generalized_ramsey_theory/question_p202|Question, p. 202]]):
"It is particularly annoying that we have not been able to answer this question.
Does $f(n)/n\to\infty$ as $n\to\infty$?", in its letters, erdosproblems.com's
$F$.

**The threshold for every graph, $F(n)$.**
[[../library/ramsey_theory/burr_1980_extremal_problem_generalized_ramsey_theory/theorem_1|Theorem 1]]
of [BEFRS80] (printed p. 198;
[[problems/ramsey_theory/E1182/claims/1980_01_01_burr_erdos_faudree_rousseau_schelp|claim page]]):
(a) for all $n\ge4$, $F(n)\ge(17n+1)/15$; (b) for fixed $\varepsilon>0$ and $n$
large, $F(n)<(27/4+\varepsilon)n(\log n)^2$, from a $K_l$ with a path attached
and Spencer's lower bound $r(K_3,K_t)\ge(1/27-o(1))(t/\ln t)^2$
([[../library/ramsey_theory/spencer_1977_asymptotic_lower_bounds_ramsey_functions/theorem_2_1|Theorem 2.1]]
of [Sp77], printed p. 72; the paper credits the order to Erdős and the constant
is its own). The site's $(27/4+o(1))$ is the same upper bound.

[[problems/ramsey_theory/E1182/claims/2007_03_21_nikiforov_rousseau|Nikiforov and Rousseau's]]
[[../library/ramsey_theory/nikiforov_rousseau_2009_ramsey_goodness_beyond/theorem_5_1|Theorem 5.1]]
in [NR09] implies the linear bound. Almost all connected 100-regular
graphs $G$ of order $n$ have $R(K_3,G)>2n-1$. Each has $50n$ edges, so
$F(n)\le50n-1$ for all large $n$. The paper proves non-goodness using
the expansion of random regular graphs and a balanced blow-up of $C_5$.
The inequality for $F$ is a deduction here.

[[problems/ramsey_theory/E1182/claims/1996_12_01_brandt|Brandt's earlier preprint]]
claims a similar
[[../library/ramsey_theory/brandt_1996_expanding_graphs_ramsey_numbers/bound_p7|bound]]
on pp. 4 and 7–8. Taking $d=168$ in the regular graph construction gives
$F(n)<84n$ for large $n$. The paper also mentions a refinement to
$F(n)/n<11.75$ without proof and suggests $2<F(n)/n<6$ eventually.
The preprint's expansion argument remains unchecked here. The negative
answer follows independently from [NR09].

**The threshold for some graph, $f(n)$.**
[[../library/ramsey_theory/burr_1980_extremal_problem_generalized_ramsey_theory/theorem_2|Theorem 2]]
of [BEFRS80] (printed p. 198): there are positive constants $A$ and $B$ with
$An^{3/2}(\log n)^{1/2}<f(n)<Bn^{5/3}(\log n)^{2/3}$ for all sufficiently large
$n$; the lower bound rests on the Ajtai--Komlós--Szemerédi bound
$r(K_3,K_s)<cs^2/\log s$
([[../library/ramsey_theory/ajtai_1980_note_ramsey_numbers/theorem_3|Theorem 3]]
of [AKS80], printed p. 358: $R(3,x)<100x^2/\ln x$), the upper bound on the
Lovász local lemma in the form contained in the proof of Spencer's Theorem 2.1
([Sp77], the reduction (1) on p. 73 from its
[[../library/ramsey_theory/spencer_1977_asymptotic_lower_bounds_ramsey_functions/theorem_1_1|Theorem 1.3]]).
The 1980 exponents $3/2$ and $5/3$ do not meet, and no source of that period
narrows the gap, but Sudakov's theorem [Su07] does: for $s\ge3$ there is
$c=c(s)>0$ such that every graph $G$ with $m$ edges has $R(K_s,G)\ge c(m/\log
m)^{(s+1)/(s+3)}$ (the abstract adds that the bound improves an earlier one of
Erdős, Faudree, Rousseau and Schelp and is tight up to a polylogarithmic factor
for $s=3$). With $s=3$ the exponent is $2/3$: a connected $n$-vertex $G$ with
$f(n)$ edges and $R(K_3,G)=2n-1$ satisfies $c(f(n)/\log f(n))^{2/3}\le2n-1$, so
$f(n)\le Cn^{3/2}\log f(n)\le 2Cn^{3/2}\log n$, that is $f(n)=O(n^{3/2}\log n)$
(a one-line deduction made here from the stated theorem). Against the 1980 lower
bound $An^{3/2}(\log n)^{1/2}$,
[[problems/ramsey_theory/E1182/claims/2007_06_27_sudakov|Sudakov's bound]]
leaves a factor $\sqrt{\log n}$ that Liesegang removes.
Erdős's 1978 bounds ($cn\log n/\log\log n$ and $n^{5/3+\varepsilon}$)
are weaker than the two bounds of [BEFRS80].

**Small values.** Table I of [BEFRS80] (printed p. 194): for $n=2,3,4,5,6$,
$F(n)=1,2,5,7,8$ and $f(n)=1,2,5,8,12$, erdosproblems.com's values. The paper
attributes the $n=5$ row to Clancy [Cl77] ($K_5-P_3$ is $3$-good, $K_5-2K_2$ is
not) and the $n=6$ row to the determination of all $r(K_3,G)$ for connected $G$
of order six by three of the authors ($K_6-P_4$ is $3$-good; the $(6,9)$ graph
$K_6-2K_3$ is not), p. 195; neither paper is held. A lead beyond the table: the
thread comment of 28 September 2026 cites [BBH98], which determines $r(K_3,G)$
for every connected graph of order $9$ and for some graphs up to order $12$ (per
the journal's abstract), and reads from it exact values of both functions
through $n=12$, namely $F(n)=1,2,5,7,8,11,11,16,18,23,23$ and
$f(n)=1,2,5,8,12,16,20,27,33,41,49$ for $n=2,\ldots,12$, with an independent
recomputation through $n=9$ and certificates for $F(13)\le24$ through
$F(18)\le44$. The paper is not held and the comment's reading of its tables is
unchecked against it; the values are recorded as a lead, not as verified.

**General $m$ (context).** Theorem 3 of [BEFRS80] (printed p. 202), stated
"without further discussion" and without proof in the paper, gives
erdosproblems.com's bounds for the $K_m$ versions of $F$ and $f$; Brandt's
preprint records from [BEFRS80] that $F_m(n)=n+o(n)$ for $m\ge4$ and that
$f_m(n)$ is superlinear for every fixed $m$ (p. 4). Sudakov's theorem with $s=m$
sharpens erdosproblems.com's upper bound on $f_m(n)$: for the $K_m$ version,
where goodness means $R(K_m,G)=(m-1)(n-1)+1$, a good connected $G$ with $e$
edges has $c(e/\log e)^{(m+1)/(m+3)}\le(m-1)n$, so
$f_m(n)=O(n^{1+2/(m+1)}\log n)$, below $n^{1+2/m+o(1)}$ (the same one-line
deduction). Brandt's Theorems 1--2 (for every nonbipartite $G$, goodness
fails for almost every $d$-regular graph once $d$ is large enough in terms
of $G$) refute three goodness conjectures of Burr and of Burr and Erdős and are the
context of the paper's bound, not this problem.

**The order of $f$.** On 10 September 2026
[[problems/ramsey_theory/E1182/claims/2026_09_10_gu|Qiyuan Gu]]
submitted a proof claim to erdosproblems.com. The Hexagon version of
7 December gives the claimed estimate for $f$ in
[[../library/ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/corollary_6|Corollary 6]].
The argument takes the order of $F$ from the literature. For $f$ it uses
Gu's claimed lower bound of order $m^{2/3}/(\log m)^{1/3}$ on the least
$R(K_3,G)$ over graphs $G$ with $m$ edges.

[[problems/ramsey_theory/E1182/claims/2026_11_28_liesegang|Liesegang]]
adapts the triangle-free process argument of the September preprint to bound
[[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_i|the maximum]].
Fix a sufficiently large constant $C$. For all large $n$, every
$n$-vertex graph with at least $Cn^{3/2}\sqrt{\log n}$ edges contains
a dense subgraph of controlled maximum degree. The process produces a
triangle-free red graph on $2n-1$ vertices sharing an edge with every
copy of that subgraph. Its blue complement cannot contain the original
graph. This proves the upper bound for $f$ without assuming Gu's
general estimate. A separate construction with a blow-up of $C_5$
gives a linear upper bound for
[[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_ii|the universal threshold]]
and hence
[[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_iii|the negative answer]].

**Unreviewed partial claim (September 2026).** The tab also carries a
partial claim by Pravar Kataria, submitted 29 September 2026 with a note
in a GitHub repository of the day before, tightening the constants for
$F(n)$:
$F(n)\ge n+\lfloor(n-1)/6\rfloor$ for $n\ge4$, by Sidorenko's bound
inside the 1980 reduction, and $F(n)\le11n/2$, indeed $5.03n$, for large
$n$, by a first-moment count against a balanced blow-up of $C_5$ with a
certified exponent; it does not touch $f(n)$. The tab lists the claim as
made using Claude Fable 5.1 (Anthropic), and the claimant's notes say that
system produced the arguments, code and write-up under Kataria's direction. It
is recorded, with its provenance, on
[[problems/ramsey_theory/E1182/claims/2026_09_28_kataria|its claim page]];
the erdosproblems.com label was unchanged (OPEN; page last edited 11 April
2026), and nothing here adopts the claim.

**Search scope (September 2026).** The searches below found no journal
version of Brandt's preprint or dispute of its bound.

- erdosproblems.com: problem page, discussion thread and proof-claim tab; the
  full directory listing of formal-conjectures (no file for this problem); the
  community database of 2026-09-18.
- The primary sources: [BEFRS80] printed pp. 193--198 and 202; [Br96] pp. 1--4
  and 7--9; [Er78] printed pp. 33--35.
- arXiv: the API queries `abs:Ramsey AND (abs:good OR abs:goodness) AND
  abs:connected AND abs:triangle` (three records) and `abs:"Ramsey good" OR
  abs:"Ramsey-good" OR abs:"Ramsey goodness"` (fourteen records), scanned by
  title; the abstract of 2507.11835 (Ramsey goodness of sparse connected graphs
  versus odd cycles, including $r(G,C_k)=2n-1$ for connected $n$-vertex $G$ with
  $e(G)\le(1+O(1/k^2))n$ and $n=\Omega(k)$; for $k=3$ a lower bound
  $F(n)\ge(1+c)n$ for large $n$ with an unspecified constant $c>0$, not shown to
  improve $17/15$) and of 2604.21187 (a different use of "Ramsey-good"). None
  improves the bounds on the two functions.
- Crossref: a bibliographic query for [BEFRS80] (no record for the Ars
  Combinatoria article) and for Brandt's title (no journal record among
  the results).
- The FU Berlin preprint index and the reconstructed LaTeX linked in the thread
  were not fetched; the edition used is the converted copy named on the library
  card, which the library does not hold.
- Also: the arXiv API record and abstract of [Su07] and its
  Crossref record; the journal's record of [BBH98]; neither paper's text.

Not searched: MathSciNet, zbMATH, Google Scholar, X, Semantic Scholar. Not held:
[Cl77], [FRS], Chvátal's tree theorem, [Su07], [BBH98], the Zenodo manuscript of
the proof claim.

**Remaining gaps.** The two orders of magnitude give no leading constants
and do not decide whether $F(n)/n$ has a limit.
Sudakov's bound was read in the abstract, and the statement of
[NR09] in both arXiv versions. Theorem 3 of [BEFRS80] has no proof in
that paper. The small values for $n=5,6$ rest on papers not held.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/extremal_graph_theory/erdos_1978_problems_results_combinatorial_analysis_combinatorial_number/_index|erdos_1978_problems_results_combinatorial_analysis_combinatorial_number]]
- [[../library/ramsey_theory/ajtai_1980_note_ramsey_numbers/_index|ajtai_1980_note_ramsey_numbers]]
- [[../library/ramsey_theory/ajtai_1980_note_ramsey_numbers/theorem_3|ajtai_1980_note_ramsey_numbers / theorem_3]]
- [[../library/ramsey_theory/brandt_1996_expanding_graphs_ramsey_numbers/_index|brandt_1996_expanding_graphs_ramsey_numbers]]
- [[../library/ramsey_theory/brandt_1996_expanding_graphs_ramsey_numbers/bound_p7|brandt_1996_expanding_graphs_ramsey_numbers / bound_p7]]
- [[../library/ramsey_theory/brandt_1996_expanding_graphs_ramsey_numbers/theorem_1|brandt_1996_expanding_graphs_ramsey_numbers / theorem_1]]
- [[../library/ramsey_theory/brandt_1996_expanding_graphs_ramsey_numbers/theorem_2|brandt_1996_expanding_graphs_ramsey_numbers / theorem_2]]
- [[../library/ramsey_theory/brandt_1996_expanding_graphs_ramsey_numbers/theorem_3|brandt_1996_expanding_graphs_ramsey_numbers / theorem_3]]
- [[../library/ramsey_theory/burr_1980_extremal_problem_generalized_ramsey_theory/_index|burr_1980_extremal_problem_generalized_ramsey_theory]]
- [[../library/ramsey_theory/burr_1980_extremal_problem_generalized_ramsey_theory/question_p202|burr_1980_extremal_problem_generalized_ramsey_theory / question_p202]]
- [[../library/ramsey_theory/burr_1980_extremal_problem_generalized_ramsey_theory/table_i|burr_1980_extremal_problem_generalized_ramsey_theory / table_i]]
- [[../library/ramsey_theory/burr_1980_extremal_problem_generalized_ramsey_theory/theorem_1|burr_1980_extremal_problem_generalized_ramsey_theory / theorem_1]]
- [[../library/ramsey_theory/burr_1980_extremal_problem_generalized_ramsey_theory/theorem_2|burr_1980_extremal_problem_generalized_ramsey_theory / theorem_2]]
- [[../library/ramsey_theory/burr_1980_extremal_problem_generalized_ramsey_theory/theorem_3|burr_1980_extremal_problem_generalized_ramsey_theory / theorem_3]]
- [[../library/ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/_index|gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges]]
- [[../library/ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/corollary_6|gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges / corollary_6]]
- [[../library/ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/theorem_1|gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges / theorem_1]]
- [[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/_index|liesegang_2026_erdos_problem_1182_lean]]
- [[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_i|liesegang_2026_erdos_problem_1182_lean / part_i]]
- [[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_ii|liesegang_2026_erdos_problem_1182_lean / part_ii]]
- [[../library/ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_iii|liesegang_2026_erdos_problem_1182_lean / part_iii]]
- [[../library/ramsey_theory/nikiforov_rousseau_2009_ramsey_goodness_beyond/_index|nikiforov_rousseau_2009_ramsey_goodness_beyond]]
- [[../library/ramsey_theory/nikiforov_rousseau_2009_ramsey_goodness_beyond/theorem_5_1|nikiforov_rousseau_2009_ramsey_goodness_beyond / theorem_5_1]]
- [[../library/ramsey_theory/spencer_1977_asymptotic_lower_bounds_ramsey_functions/_index|spencer_1977_asymptotic_lower_bounds_ramsey_functions]]
- [[../library/ramsey_theory/spencer_1977_asymptotic_lower_bounds_ramsey_functions/theorem_1_1|spencer_1977_asymptotic_lower_bounds_ramsey_functions / theorem_1_1]]
- [[../library/ramsey_theory/spencer_1977_asymptotic_lower_bounds_ramsey_functions/theorem_2_1|spencer_1977_asymptotic_lower_bounds_ramsey_functions / theorem_2_1]]
- [[../library/ramsey_theory/sudakov_2007_ramsey_numbers_size_graphs/_index|sudakov_2007_ramsey_numbers_size_graphs]]
- [[../library/ramsey_theory/sudakov_2007_ramsey_numbers_size_graphs/theorem_lower_bound|sudakov_2007_ramsey_numbers_size_graphs / theorem_lower_bound]]

<!-- END problem library links -->
