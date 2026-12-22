# Mathematical subject for Problem 172

Frozen 2026-12-22T03:12:54Z.
The accompanying `verification.md` is `docs/verification.md` as read at that time.

The file `erdos_172_formalization.tar.gz` contains the tree of
`cadamcat/hindman-sums-products-lean4` at
`3064cac5f9133a968482886ab1c7a1d69c16207f`.
The supplied files `Challenge.lean`, `Challenge.json`, `LICENSE` and
`NOTICE` are the corresponding archive members. The toolchain is
`leanprover/lean4:v4.34.1`.
The target in `HindmanSumsProducts/Main.lean` and `Challenge.lean` is
`HindmanSumsProducts.hindman_finite_sums_products`.

## `wiki/problems/ramsey_theory/E0172/_index.md`

Excerpt from lines 25-34

**Statement.** Is it true that in any finite colouring of $\mathbb{N}$ there
exist arbitrarily large finite $A$ such that all sums and products of distinct
elements in $A$ are the same colour?

**Formulation.** The erdosproblems.com wording (page last edited 6 April 2026).
Read as in Hindman's conjecture (Alweiss, Conjecture 1.1): for every finite
coloring and every $n\ge2$ there are $x_1,\ldots,x_n$ such that all the numbers
$\sum_{i\in S}x_i$ and $\prod_{i\in S}x_i$, over nonempty $S\subseteq[n]$, have
the same color; the singletons put the $x_i$ themselves in that color. The case
$n=2$ is the four-element pattern $\{x,y,x+y,xy\}$.

## `wiki/problems/ramsey_theory/E0172/claims/2026_10_06_openai.md`

Excerpt from lines 33-52

**Claim.** The preprint *Monochromatic finite sums and products in the
positive integers* of the OpenAI mathematics release (dated 23 September
2026, authored by OpenAI) states as its Theorem 1.1 that for all integers
$r,m\ge1$ and reals $R\ge2$, $D\ge1$, every coloring
$\chi:\mathbb N\to[r]$ admits distinct positive integers $a_1<\cdots<a_m$
and a color $c$ with

$$
\chi\Bigl(\sum_{j\in J}a_j\Bigr)=\chi\Bigl(\prod_{j\in J}a_j\Bigr)=c
\qquad\text{for every nonempty }J\subseteq[m],
$$

and moreover $a_1>R$ and $a_d>R\bigl(\sum_{k<d}a_k+\prod_{k<d}a_k\bigr)^D$
for $2\le d\le m$. Its Corollary 1.2 draws from the separation that the
$2^m-1$ subset sums and the $2^m-1$ subset products are each distinct and
meet exactly in the $m$ singletons. The theorem is the statement of
[[problems/ramsey_theory/E0172/_index|Problem 172]] for every size $m$ and
every finite coloring, in the reading the problem page fixes (Hindman's
conjecture; Alweiss's Conjecture 1.1): all sums and products of distinct
elements of an $m$-element set in one color.

## `wiki/problems/ramsey_theory/E0172/claims/2026_10_06_openai.md`

Excerpt from lines 114-120

Its theorem `HindmanSumsProducts.hindman_finite_sums_products`, in
[`HindmanSumsProducts/Main.lean`](https://github.com/cadamcat/hindman-sums-products-lean4/blob/3064cac5f9133a968482886ab1c7a1d69c16207f/HindmanSumsProducts/Main.lean),
states that for every $r$, every $r$-coloring $\chi$ of $\mathbb N$ and every
$m$ there are a set of exactly $m$ positive integers and a color $c$ such that
every nonempty subset has its sum and its product colored $c$: the problem's
statement in the reading the problem page fixes, without the separation clause
of Theorem 1.1 or Corollary 1.2.

## `library/ramsey_theory/openai_2026_monochromatic_finite_sums_products_positive_integers/theorem_1_1.md`

Excerpt from lines 16-38

For a finite set $A\subset\mathbb{N}=\{1,2,\ldots\}$ the manuscript writes
$\mathrm{FS}(A)$ for the set of sums $\sum_{a\in B}a$ and $\mathrm{FP}(A)$
for the set of products $\prod_{a\in B}a$ over the nonempty subsets
$B\subseteq A$; each element is used at most once in a sum or product, and
the singletons are included, so $A\subseteq\mathrm{FS}(A)\cap\mathrm{FP}(A)$.

**Theorem 1.1** (p. 2). Fix integers $r,m\ge1$ and reals $R\ge2$, $D\ge1$.
Given any coloring $\chi:\mathbb{N}\to[r]$, one can find positive integers
$a_1<\cdots<a_m$ and a color $c\in[r]$ with

$$
\chi\Bigl(\sum_{j\in J}a_j\Bigr)=\chi\Bigl(\prod_{j\in J}a_j\Bigr)=c
\quad\text{for every nonempty }J\subseteq[m];
$$

that is, $\mathrm{FS}(A)\cup\mathrm{FP}(A)$ is monochromatic for an
$m$-element set $A$. The elements can in addition be chosen to satisfy the
separation (display (1.1))

$$
a_1>R,\qquad
a_d>R\Bigl(\sum_{k<d}a_k+\prod_{k<d}a_k\Bigr)^{D}\quad(2\le d\le m).
$$

## `library/ramsey_theory/openai_2026_monochromatic_finite_sums_products_positive_integers/corollary_1_2.md`

Excerpt from lines 16-31

**Corollary 1.2** (p. 3). Let $m\ge1$, and color $\mathbb{N}$ with finitely
many colors. Some $m$-element set $A\subset\mathbb{N}$ has
$\mathrm{FS}(A)\cup\mathrm{FP}(A)$ monochromatic and

$$
|\mathrm{FS}(A)|=|\mathrm{FP}(A)|=2^m-1,\qquad
\mathrm{FS}(A)\cap\mathrm{FP}(A)=A .
$$

Consequently $\mathrm{FS}(A)\cup\mathrm{FP}(A)$ consists of exactly
$2(2^m-1)-m$ numbers. Here
$\mathrm{FS}(A)$ and $\mathrm{FP}(A)$ are the sums and products over the
nonempty subsets of $A$, as on the
[[ramsey_theory/openai_2026_monochromatic_finite_sums_products_positive_integers/theorem_1_1|Theorem 1.1]]
page. The manuscript notes that both this corollary and the theorem concern
prescribed finite sets and assert nothing about an infinite sequence.
