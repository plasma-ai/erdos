# Mathematical subject

Frozen 2026-12-21 UTC.

# wiki/problems/analysis/E0996/_index.md

**Statement.** Let $n_1<n_2<\cdots$ be a lacunary sequence of integers, and let
$f\in L^2([0,1])$. Let $f_n$ be the $n$th partial sum of the Fourier series of
$f(x)$. Is there an absolute constant $C>0$ such that, if

$$
\| f-f_n\|_2 \ll \frac{1}{(\log\log\log n)^{C}}
$$

then

$$
\lim_{N\to\infty}\frac{1}{N}\sum_{k\leq N}f(\{\alpha n_k\})=\int_0^1 f(x)\mathrm{d}x
$$

for almost every $\alpha$?

# wiki/problems/analysis/E0996/claims/2026_12_01_leung.md

**Claim.** Mira Leung claims a negative answer to
[[problems/analysis/E0996/_index|Problem 996]]. One mean-zero
$f\in L^2(\mathbb R/\mathbb Z)$ and one increasing sequence $n_j$ of
powers of two satisfy $\|f-S_m f\|_2=O((\log\log\log m)^{-C})$ for each
$C>0$, where $S_m$ is the symmetric Fourier partial sum, yet for almost
every $x$ the averages $N^{-1}\sum_{0\le j<N}f(n_jx)$ do not tend to zero.
The formal negation only requires failure on a set of positive measure.

# library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_996.md

**Statement.** On $\mathbb T=\mathbb R/\mathbb Z$ with Haar probability
measure let $S_m$ denote the symmetric Fourier sum over $|j|\le m$. The
file negates the following assertion. Some $C>0$ works for all
$f\in L^2(\mathbb T;\mathbb C)$ and all sequences of natural numbers
$n_j$ with $c n_j<n_{j+1}$ eventually for some $c>1$, in the sense that
$\|f-S_m f\|_2=O((\log\log\log m)^{-C})$ implies

$$
\frac1N\sum_{0\le j<N} f(n_j x)\longrightarrow\int_{\mathbb T} f
\quad\text{for almost every }x.
$$
