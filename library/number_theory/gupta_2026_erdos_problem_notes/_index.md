---
name: number_theory/gupta_2026_erdos_problem_notes
title: "Gupta: Erdős problem notes"
desc: |
  An AI-assisted, unrefereed collection of 47 notes on 39 Erdős problems,
  first published on GitHub on 23 November 2026: partial results, exact
  small values, searches, and consequences of the Riemann hypothesis. No
  license; the library holds no file.
license: unstated
created: 2026-11-25T16:49:41Z
updated: 2026-11-26T01:08:33Z
---

# Gupta: Erdős problem notes

[[number_theory/_index|..]]

***

Manan Gupta, *Erdős problem notes*, the GitHub repository
[mnn31/erdos-notes](https://github.com/mnn31/erdos-notes), read at its head
commit `6121af6f490d65db87401368c818f36498e15a15` of 24 November 2026. The
repository has two commits. The first,
`f54cc660580cf76a9baedfb8e9a274df90d585f6` of 23 November 2026, added every
note but results/0335, which the second added; every other note reads the
same at both commits. Each note is a file `results/NNNN/WRITEUP.md` named by
its problem's number, with `-2`, `-3` and so on for further notes on the same
problem, and some folders also hold the programs a note ran. The README has
one row per note with a status, "new as far as checked" or "partly known /
see write-up". The notes carry their own date lines, "Written 22 Nov 2026"
or the like. GitHub's records of the repository, read 2026-11-25, give its
creation at 21:10 UTC on 23 November 2026, and its public event list shows
the creation of the branch `main`, as a public event, at 21:10 UTC that day,
seconds after the repository's creation, and the push of the second commit
onto the first at 00:27 UTC on 24 November 2026. The repository was therefore
public within seconds of its creation. The corpus dates the notes by these
events: results/0335 on 24 November 2026, the others on 23 November 2026.

The README prints no author's name. Both commits are authored and committed
as Manan Gupta, in the repository of the account `mnn31`, so the corpus lists
Manan Gupta as the author of the notes. The README says that "The arguments,
computations and write-ups were found and written with Claude (Anthropic)
agents", that each result was checked by three AI referee passes and the
computational ones re-checked with independently written code, and that
"None of this is peer reviewed."

Several notes state results under the Riemann hypothesis for $\zeta$ or the
generalized Riemann hypothesis for Dirichlet $L$-functions, and the README
says that they "become unconditional if the November 2026 Lean proof of
these statements ... is accepted". The library accepts those theorems
([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]],
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]]), so
the corpus reads those notes as claiming their results without hypothesis,
on their unrefereed proofs.

The repository has no license file at the commit read, and GitHub's record
of it names no license (read 2026-11-25); the term is unstated. The library
holds no file of the collection. Many notes cite run outputs, saved sources
and planning files that are not in the repository.

**Read status.** Each note's main statement and its hypotheses were read at
the head commit. No proof was checked, nothing here is independently
reviewed, and no corpus proof consumes a note.

## The notes

Each line restates the note's main result; "claims" marks a proof the note
says it gives, "states" a result the note reports from a computation or
from cited theorems.

- results/0019 (Problem 19): claims that a union of edge-disjoint triangles
  with chromatic number at least $8$ uses at least twelve triangles, attained
  by the twelve lines of the affine plane of order three, which decompose
  $K_9$; so the quantity $m_5(3)$ that Erdős defines after the problem in
  [Er78], a separate question, is $12$. It makes no novelty claim.
- results/0023 (Problem 23): states, from a constraint-solver computation
  without certificates, the largest number of edge deletions that make
  bipartite a graph on $N\le14$ vertices with no cycle of length $3$ or $5$:
  $0$, $1$, $2$ and $4$ for $N\le6$, $7\le N\le10$, $11\le N\le13$ and
  $N=14$. This is the case $k=3$ of Erdős's generalization [Er92b], not the
  problem's case $k=2$.
- results/0023-2 (Problem 23): claims, with refutation certificates checked
  by its own checker and a hand argument, that every graph on $14$ vertices
  with no cycle of length $3$ or $5$ becomes bipartite after deleting at most
  $4$ edges, the case $k=3$, $n=2$ of [Er92b]; the certificate files are not
  in the repository.
- results/0030 ([[../wiki/problems/additive_bases/E0030/_index|Problem 30]]):
  states, under the Riemann hypothesis for $\zeta$, an asymptotic with error
  $O(n^{l+s/2+3/8}(\log n)^{3/2})$ for the sums
  $\sum_{a_i\equiv r\ (\mathrm{mod}\ m)}i^sa_i^l$ over every maximum-size
  Sidon set $\{a_1<\cdots<a_t\}$ in $[1,n]$, $n\ge3$, from Ding's Theorem 4,
  a question of Ding's rather than of the problem. Its Lemma 4 states
  $\sqrt n-\frac2\pi(n+1)^{1/4}\log(n+1)<h(n)\le\sqrt n+n^{1/4}+1$ for every
  $n\ge3$.
- results/0091 (Problem 91): states, as corollaries of published
  classifications of planar sets with few distances (Erdős and Fishburn,
  Wei, Shinohara), that among $n=10,\ldots,15$ only $n=12$ has a unique
  distance-minimizing set up to similarity, with minimum counts
  $5,5,5,6,7,7$.
- results/0137 (Problem 137): states a computer search finding no $n$ with
  $n+k-1\le10^{19}$ for which the product of $k$ consecutive integers is
  powerful, for each $k\in\{3,4,5,6,7,10,11\}$; a search, it decides no $k$.
- results/0149 (Problem 149): states an exhaustive computation of the strong
  chromatic index of every connected $4$-regular graph on $10$ to $15$
  vertices: at most $20$, attained only by the blown-up five-cycle on $10$
  vertices, and at most $17$ from $11$ vertices on; a search without a
  counterexample.
- results/0335 (Problem 335): first public on 24 November 2026, claims a set
  $B$ of upper density $1$ that is not a $d$-essential component, the answer
  no to Question 16.9 of Ackelsberg and Richter (arXiv:2604.12864), one of
  that paper's closing questions rather than the problem, as the question is
  written in the LaTeX source of the paper's version 1. The note says that
  its argument is short and elementary, "which raises the possibility that
  the authors intended a different question".
- results/0366 (Problem 366): states an exhaustive search of the $3$-full
  numbers up to $10^{24}$ finding no $2$-full $n$ with $n+1$ $3$-full, and,
  with the $3$-full member first, only $8,9$ and $12167,12168$; a search, it
  decides nothing.
- results/0420
  ([[../wiki/problems/arithmetic_functions/E0420/_index|Problem 420]]):
  states, under the Riemann hypothesis for $\zeta$, that
  $F(g(n)(\log n)^2,n)\to\infty$ outside a set of natural density zero for
  every $g$ with $g(n)\to\infty$, from Cully-Hugill and Dudek's explicit
  form of Selberg's mean-value estimate; a density-one form of the first
  question, which asks for all $n$.
- results/0420-2 (Problem 420): states, under the Riemann hypothesis for
  $\zeta$, that the champions of $d(n!)-d((n-1)!)$ up to $x$ number between
  orders $x/\log x$ and $x\log\log x/\log x$, the upper order being the one
  that Erdős, Graham, Ivić and Pomerance (1996) derive from a conjecture of
  Cramér; champions are not part of the problem.
- results/0428 ([[../wiki/problems/primes/E0428/_index|Problem 428]]):
  states, under the Riemann hypothesis for $\zeta$, that every set with the
  property of the problem has $\liminf A(x)/\pi(x)\le1/2$, which it calls a
  two-line consequence of Sawin's and Fan's forum argument, with Büthe's form
  of Schoenfeld's bound.
- results/0451 (Problem 451): claims $n_k>\exp(c\log^2k/\log\log k)$ for
  every $c<1/6$ and all large $k$, with the Riemann hypothesis for $\zeta$
  in place of the Baker--Harman--Pintz input of van Doorn and Tang's method
  and a tighter count in their largest range, and every $c<19/120$ with
  their input; it credits the method to van Doorn and Tang.
- results/0455 (Problem 455): states complete proofs, with explicit
  constants, of the forms under the generalized Riemann hypothesis of three
  constraints on a counterexample that satorunet's write-up lists, using
  the Riemann hypothesis for $\zeta$ and for quadratic Dirichlet
  $L$-functions, and credits them to satorunet; they leave the limit
  question open.
- results/0475 (Problem 475): claims an exhaustive computer check that for
  every prime $p\le37$ every nonempty set of nonzero residues modulo $p$ has
  an ordering with pairwise distinct partial sums.
- results/0556 (Problem 556): states that a $3$-coloring of $K_{37}$ with no
  monochromatic $C_{10}$ would force a $C_{10}$-free graph on $25$ to $37$
  vertices with exactly $6n-5$ edges and further structure; a reduction for
  $n=10$ that decides no case.
- results/0561 (Problem 561): claims a computer-assisted proof that the 1978
  formula gives the size Ramsey number for every pair of star forests whose
  formula value is at most $13$, and for eleven pairs of value $14$.
- results/0580 (Problem 580): claims, by exhaustive enumeration of reduced
  host graphs, Zhao's edge form of the problem, and with it the problem,
  for every $n\le15$.
- results/0585 (Problem 585): states the maximum number of edges of an
  $n$-vertex graph with no two edge-disjoint cycles on one vertex set for
  $5\le n\le10$, namely $9,12,16,19,23,27$, and $31$ for $n=11$ from one
  computation.
- results/0643 (Problem 643): states $f(n;3)=12,18,24,31,40,49$ for
  $6\le n\le11$, so that in each case Füredi's construction, with
  $\binom{n-1}2+\lfloor(n-1)/3\rfloor$ triples, is a largest family without
  the four edges of the problem, from an exhaustive computer classification
  in two implementations.
- results/0657 (Problem 657): claims the minimum numbers $5$, $6$ and $8$ of
  distinct distances among $5$, $6$ and $7$ planar points with no isosceles
  triangle, degenerate ones included.
- results/0668 (Problem 668): claims, taking the densest-graph table of
  Alexeev, Mixon and Parshall (arXiv:2412.11914v2) as given, exactly one
  maximizer up to congruence for $13$, $15$ and $16$ points, each a further
  counterexample to the second question.
- results/0668-2 (Problem 668): claims, from the same table, exactly two
  incongruent $20$-point sets with $54$ unit distances.
- results/0675 (Problem 675): claims, with no unproved hypothesis, that every
  shift preserving the sums of two squares on $[1,n]$ exceeds $\exp(n^c)$
  for each $c<1/2$ and all large $n$; it does not decide whether shifts
  exist.
- results/0675-2 (Problem 675): claims the same bound for each $c<2/3$ with
  Weil's bound for Kloosterman sums, and $c<4/7$ without it.
- results/0675-3 (Problem 675): claims the same bound for each $c<3/5$ by an
  elementary argument, and states that arguments using one prime at a time
  cannot pass the exponent $1$.
- results/0675-4 (Problem 675): claims that Dickson's prime $k$-tuples
  conjecture implies the translation property of the sums of two squares,
  and reports a shift for every $n\le39$.
- results/0675-5 (Problem 675): reports the least shift for every
  $n\le52$, none being found for $n=53$ below $10^{16}$, and claims that no
  congruence condition at finitely many primes rules out a shift.
- results/0699 (Problem 699): states, for the stricter form with a prime
  $p>i$, five triples with $n=2^k$, $k=67,101,137,149,227$, and $i=2$ whose
  only common prime is $2=i$; none is a counterexample to the question with
  $p\ge i$, and the largest factors it uses are probable primes, not
  certified.
- results/0719 (Problem 719): claims a proof for every $r\ge3$ and every
  $r$-uniform hypergraph on at most $r+3$ vertices.
- results/0719-2 (Problem 719): claims the case $r=4$, $n=8$ and every case
  $n=r+4$ in which a Steiner quadruple system on $n$ points exists.
- results/0766 (Problem 766): claims, with a Lean check that it reports on
  Lean v4.33.1, strict monotonicity in $l$ of the least number of edges
  forcing some $k$-vertex subgraph with exactly $l$ edges, for $n\ge k$; the
  problem page records that reading as a variant, and the Statement's
  minimum of Turán numbers is untouched.
- results/0770
  ([[../wiki/problems/integer_sequences/E0770/_index|Problem 770]]):
  claims, under the Riemann hypothesis and the generalized Riemann
  hypothesis for Dirichlet $L$-functions (the latter only for nonprincipal
  characters modulo primes $q\ge3000$),
  $P(n)\le h(n)\le\max\{P(n),\lfloor A(\log n)^2\rfloor\}$ for every $A>4$
  and all large $n$, so that $P(n)>n^\epsilon$ gives $h(n)=P(n)$ for each
  fixed $\epsilon>0$. It credits the deduction to Samuel Korsky ("The
  mathematical deduction here is his") and claims as its own the discharge
  of the hypotheses, the explicit constant and a self-contained counting
  step.
- results/0776 (Problem 776): claims the thresholds beyond which $n-4$
  distinct sizes are always achievable, for $2\le r\le40$, a variant of the
  problem's question on $n-3$ sizes.
- results/0820
  ([[../wiki/problems/integer_sequences/E0820/_index|Problem 820]]):
  states, under the generalized Riemann hypothesis for every Dirichlet
  $L$-function, imprimitive characters included,
  $H(n)>\exp(n^{(\log\varphi-\epsilon)/\log\log n})$ for every $\epsilon>0$
  and infinitely many $n$, $\varphi=(1+\sqrt5)/2$, from Fan and Pollack's
  bound and Erdős's Fermat argument.
- results/0838 (Problem 838): claims an exact count of the convex subsets of
  the Erdős--Szekeres sets and from it
  $\limsup\log_2f(n)/(\log_2n)^2\le1-1/(4\ln2)\approx0.639$, below the
  constant $1$ of Erdős's count; whether the limit exists is left open.
- results/0848 (Problem 848): states, for the variant that asks $ab+1$ to be
  non-squarefree only for distinct $a,b$, that the largest set exceeds
  $\lfloor(N+18)/25\rfloor$ for every $N\le156$ and equals it for
  $157\le N\le30000$; the Statement includes $a=b$.
- results/0852 ([[../wiki/problems/primes/E0852/_index|Problem 852]]):
  states, under the Riemann hypothesis for $\zeta$, that $H$ distinct
  consecutive prime gaps $d_n,\ldots,d_{n+H-1}$ with $n<x$, $x\ge50$, have
  $H\le4\sqrt2\,x^{1/4}(\log x)^{3/4}+12\log x+140$.
- results/0879
  ([[../wiki/problems/integer_sequences/E0879/_index|Problem 879]]):
  states, under the Riemann hypothesis for $\zeta$, that
  $G(n)\ge H(n)-6n^{5/4}\log n$ for all large $n$, by Hall's theorem on
  intervals and Büthe's form of Schoenfeld's bound.
- results/0902 (Problem 902): states, from an exhaustive search with two
  checkers, that no Cayley tournament on a group of order at most $65$ has
  Schütte's property $S_4$; the bounds $48\le f(4)\le67$ are unchanged.
- results/0944 (Problem 944): claims $f_4(n)\to\infty$, a quantitative form
  the Statement does not ask, from Skottová and Steiner's gluing and the case
  $k=4$ of Kruer and Kohlmeyer's Lean theorem.
- results/0959 (Problem 959): claims the largest gaps $5$, $8$ and $9$
  between the two highest distance multiplicities for $5$, $6$ and $7$
  planar points.
- results/0983 (Problem 983): claims, under the Riemann hypothesis for
  $\zeta$, that $D(n)=2\pi(n^{1/2})+1-f(\pi(n)+1,n)$ satisfies
  $0\le D(n)\le\frac{3+\sqrt3}{8\pi}n^{1/4}(\log n+2\log3)+10$ for all large
  $n$, an error term at the boundary case $k=\pi(n)+1$ of the second
  question; the note credits the upper bound and the lower-bound method to
  Erdős and Straus [Er70b, pp. 139--140] and calls its result Erdős's remark
  on p. 140 with the Riemann hypothesis as the error term. It also states
  that the first question is already answered no, unconditionally, by
  Pomerance's 1979 paper (Math. Comp. 33, §5) and by Price in 2026. The note
  points to the paper for that answer, and the paper gives it on p. 407, as
  [[../wiki/problems/integer_sequences/E0983/claims/1979_01_01_pomerance|the accepted claim page]] records;
  Price's argument of 2026 is a pending claim.
- results/1011 (Problem 1011): claims $g(6)=12$ for the vertex-deletion
  function of the erdosproblems.com commentary, computer-assisted in one
  step, and notes that Simonovits's formula, printed without proof, would
  then give $f_6(n)=n^2/4-6n+O(1)$; no exact value of $f_r(n)$ follows.
- results/1033 (Problem 1033): claims, with an exact-arithmetic computer
  check, that butterfly blow-ups beat Fan's construction at edge density
  $\alpha$ exactly for $\frac14<\alpha<\alpha_b\approx0.2501327$; it states
  no bound on $h(n)$.
- results/1082 (Problem 1082): claims the first question for every set with
  no three points on a line in which some $n-2$ points are in convex
  position.
- results/1131 (Problem 1131): claims that for $n=4$ the minimum of $I$ is
  $1.7107581074\ldots$, attained only at the nodes $\pm1$, $\pm\sqrt{t_*}$
  with $t_*$ the real root of $21t^3+9t^2+3t-1$; a single finite case.
