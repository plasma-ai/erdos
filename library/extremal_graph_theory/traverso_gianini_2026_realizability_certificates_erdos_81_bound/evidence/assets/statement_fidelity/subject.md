# Mathematical subject for Problem 81

Frozen 2026-12-22T02:51:16Z.

Registry PALOMAR-2026-11-01-000021-v2. Repository jtraverso/erdos81-chordal-quantitative-stability at 39104cffdbc26ee96eeb9091d9f75bfecf6d540e. Archive member PaperIVChallenge.lean copied as Challenge.lean. Guide docs/verification.md copied as verification.md.

Targets ErdosPaperIV.theorem_A, ErdosPaperIV.theorem_B, ErdosPaperIV.quadratic_constant_isLeast, ErdosPaperIV.theorem_3_1, ErdosPaperIV.theorem_6_1, ErdosPaperIV.corollary_6_1a, ErdosPaperIV.identity_6_7b, ErdosPaperIV.corollary_6_2, ErdosPaperIV.theorem_C, ErdosPaperIV.theorem_C_prime, ErdosPaperIV.corollary_6_3, ErdosPaperIV.corollary_6_3_equality, ErdosPaperIV.proposition_6_3a, ErdosPaperIV.proposition_6_3a_deficit_one, ErdosPaperIV.proposition_6_4, ErdosPaperIV.proposition_6_4_integral, ErdosPaperIV.theorem_6_5_partition_bound, ErdosPaperIV.theorem_6_5_stability, ErdosPaperIV.corollary_6_6, ErdosPaperIV.corollary_6_6_sMax, ErdosPaperIV.chordal_gap_linear_cliqueFree.

Source wiki/problems/extremal_graph_theory/E0081/_index.md lines 23–25

**Statement.** Let $G$ be a chordal graph on $n$ vertices - that is, $G$ has no
induced cycles of length greater than $3$. Can the edges of $G$ be partitioned
into $n^2/6+O(n)$ many cliques?

Source wiki/problems/extremal_graph_theory/E0081/claims/2026_09_22_traverso.md lines 56–65

**Claim.** Write $c_4(G)$ for the least number of cliques of order at most $4$
whose edge sets partition $E(G)$, so $\mathrm{cp}(G)\le c_4(G)$, and
$M(n)=\lfloor n(n+1)/6\rfloor$. Theorem A of Juan Pablo Traverso Gianini's
Paper IV asserts an absolute constant $b$ with
$c_4(G)\le M(n)+b\le n^2/6+n/6+b$ for every chordal graph $G$ of every order
$n$, which gives the $n^2/6+O(n)$ bound of
[[problems/extremal_graph_theory/E0081/_index|Problem 81]] and answers it with
yes; Theorem B asserts that for all sufficiently large $n$ the bound is $M(n)$
itself and that $M(n)$ is the exact maximum of the clique partition number
over chordal graphs of order $n$.

Source wiki/problems/extremal_graph_theory/E0081/claims/2026_09_22_traverso.md lines 146–178

> A Lean 4 / Mathlib formalization of the chordal results of the author's
> preprint "Clique partitions with rooted simplicial defect: quantitative
> stability and sharp eventual bounds" (Erdős #81 series, Paper IV). With M(n) =
> ⌊n(n+1)/6⌋: there is b such that every chordal graph on n vertices has a
> clique partition into pieces of order at most four with at most M(n) + b
> pieces (Theorem A); for n large every chordal graph on n vertices has one with
> at most M(n) pieces, and some chordal graph on n vertices has one with exactly
> M(n) pieces that is optimal among all clique partitions (Theorem B, the bound
> asked in Erdős Problem #81 and its sharpness); 1/6 is the least quadratic
> coefficient (§6.3); the uniform mixed rounding of fractional triangle/K₄
> packings (Theorem 3.1); integral stability with explicit constants and edit
> distance at most 16δ to a complete-split graph, for 0 ≤ δ ≤ γn² with γ =
> 10⁻¹⁶/4 (Theorem 6.1); same-root control of near-optimal partitions: one
> clique root satisfies all the conclusions of Theorem 6.1 and, for it, every
> partition with at most M(n) + τ pieces has at most τ + 48δ noncanonical pieces
> (Corollary 6.1a); the root-defect identity (6.7b); and the eventual
> classification of the extremal chordal graphs as complete-split graphs with a
> core of optimal size (Corollary 6.2). Version 2 adds the fixed-defect results
> for graphs of rooted simplicial defect at most s: the sharp eventual bound
> Q_s(n) = M(n + s) − C(s + 1, 2), attained by a partition optimal among all
> clique partitions (Theorem C); same-root stability with A_s = 2·10⁴¹·(s + 1)⁸
> for 0 ≤ δ ≤ γn², edit distance at most A_s δ, at most τ + (1 + 7A_s)δ
> noncanonical pieces carrying at most 10τ + 10(1 + 7A_s)δ edges (Theorem C′);
> comparison with an optimal-size template at distance at most A_s δ + n√((1 +
> 4A_s)δ) and the equality case cp = c₄ = Q_s(n) (Corollary 6.3); the necessity
> of the square-root term (Proposition 6.3a); the bounds F₄(G) ≤ M(n − s) + ns
> (minus C(s + 1, 2) when 4s ≤ n) and their integral form up to εn² (Proposition
> 6.4); the sublinear-defect bound n²/6 + o(n²) and root stability (Theorem
> 6.5); the bound Q_s(n) for all s ≤ S once n ≥ T(P(S)), an explicit tower
> (Corollary 6.6); and the annex inequality: a chordal K_{d+2}-free graph has
> fractional triangle packing number at most ν₃ + (10 + d/2)n (G.1). 21
> statements. The thresholds N and γ in Theorems B, C, C′ and Corollary 6.3 are
> existential; b, N, A_s and the tower are not claimed optimal.

Source library/extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2.md lines 17–24

**Statement.** There is an integer $b\ge0$ such that for every chordal
graph $G$ on $n$ vertices, writing $c_4$ for the minimum number of
cliques in an edge partition with all pieces of order at most four,

$$
\operatorname{cp}(G)\le c_4(G)\le\lfloor n(n+1)/6\rfloor+b
\le n^2/6+n/6+b.
$$

Source library/extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/theorem_4_1.md lines 17–20

**Statement.** Assume Inputs 3.1 and 3.2 of the note. Then there is an
$N$ such that every chordal graph on $n\ge N$ vertices admits an edge
partition into at most $\lfloor n(n+1)/6\rfloor$ cliques, each of order
at most four.
