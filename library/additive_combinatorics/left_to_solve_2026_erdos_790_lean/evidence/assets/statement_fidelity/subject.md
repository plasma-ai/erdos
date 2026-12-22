# Mathematical subject for Problem 790

Frozen 2026-12-22T04:26:24Z.
The review contract was `docs/verification.md` on that date.

The source card path is `library/additive_combinatorics/left_to_solve_2026_erdos_790_lean`.
Its `evidence/assets/erdos_790_formalization.tar.gz` contains the selected
files of `lefttosolve2/open-math-agents` at
`b30a2461d03f943f0c574537237cf39e61aa3a4e`.
Its `evidence/assets/formal_conjectures.tar.gz` supplies the project
from `google-deepmind/formal-conjectures` at
`9097e2f90e66d2f6244209cb1c07f7120d17ec53`.
The project root has `lean-toolchain` (`leanprover/lean4:v4.33.1`),
`lakefile.toml` and `lake-manifest.json`.
The comparison files are `evidence/assets/comparator/Challenge.lean`
and `evidence/assets/comparator/comparator.json` on the card.
The modules are `Challenge` and `Solution`.
All four source files import `FormalConjectures.ErdosProblems.«790»`.
`Erdos790Short.lower` is a public alias of the file's private lemma
`l_lower_log_sq` with the same binders and conclusion. `OMA.disproof`
negates the type of `Erdos790.erdos_790.parts.iii` at
`FormalConjectures/ErdosProblems/790.lean` lines 81–83.
`OMA.ratio` and `OMA.near_linear` name two declarations both called
`OMA.solution` at source. They take their respective types from lines
74–75 and 104–106 of that Formal Conjectures file.
The alias and renamings are in `evidence/assets/assembly/LowerSuffix.lean`.

- `Erdos790Short.lower` from `proofs/Erdos790.erdos_790.parts.iii.lean` lines 271–272
- `OMA.disproof` from `proofs/Erdos790.erdos_790.parts.iii.lean` line 338
- `OMA.E790.main` from `proofs/Erdos790.erdos_790.variants.upper_bound.lean` line 291
- `OMA.ratio` from `proofs/Erdos790.erdos_790.parts.ii.lean` line 338
- `OMA.near_linear` from `proofs/Erdos790.erdos_790.variants.near_linear.lean` line 338

Source `wiki/problems/additive_combinatorics/E0790/_index.md` lines 25–64

**Statement.** Let $l(n)$ be maximal such that if $A\subset\mathbb{Z}$ with
$\lvert A\rvert=n$ then there exists a sum-free $B\subseteq A$ with $\lvert
B\rvert \geq l(n)$ - that is, $B$ is such that there are no solutions to

$$
a_1=a_2+\cdots+a_r
$$

with $a_i\in B$ all distinct.

Estimate $l(n)$. In particular, is it true that $l(n)n^{-1/2}\to \infty$? Is it
true that $l(n)< n^{1-c}$ for some $c>0$?

**Formulation.** The erdosproblems.com wording as accessed 2026-09-18 (page last
edited 23 January 2026). "Sum-free" here means that no element of $B$ is the sum
of two or more other elements of $B$ (with $r=2$ the relation $a_1=a_2$ has no
solution in distinct elements, so the condition bites for $r\ge3$); this is
the condition of Choi, Komlós and Szemerédi ("no integer in it is the sum of
distinct integers of the same subsequence", p. 307) and of Erdős's $g(n)$ of
1965 ("no $a_{i_k}$ is the sum of other $a_{i_j}$'s", printed p. 188) and
$l(n)$ of 1973 ("no $a_{i_j}$ is the distinct sum of other $a_{i_r}$'s",
printed p. 130). It is stronger than the two-term condition of
[[problems/additive_combinatorics/E0792/_index|Problem 792]], so $l(n)$ is at
most that problem's function in its distinct-summand form and the two-term
results do not transfer here. erdosproblems.com and the 1975 paper state the
question for integers; Erdős stated it for real numbers. Integer sets are real
sets, so the real-set minimum is at most $l(n)$, and Erdős's rotation proof of
the first lower bound works for reals; whether the two functions agree is not
asserted here. The second displayed question is read for all sufficiently
large $n$, the reading of Erdős's 1973 sentence "Probably $l(n)<n^{1-c}$ holds
for some $c>0$" and of the commentary's bounds, all stated with $\ll$: since
$l(n)\le n$, with $l(1)=1$ and $l(2)=2$ (any set of at most two elements is
sum-free, a relation in distinct elements needing $r\ge3$), the inequality
$l(n)<n^{1-c}$ fails at $n=1$ and $n=2$ for every $c>0$, a small-$n$
convention on an estimate question and not a defect of the wording (an
observation made on this page). The booklet of 1999 asks instead whether a
subset of linear size is always possible (item 1.22 b)), which Choi's 1973
bound $l(n)\ll n(\log\log n)^{-1/2}$ had already answered in the negative, and
the 1975 upper bound answers again. The erdosproblems.com source keys are [Er65,
p. 188], [Er73, p. 130] and [Va99, 1.22].

Source `wiki/problems/additive_combinatorics/E0790/claims/2026_09_13_korsky.md` lines 38–52

**Claim.** Every set $A$ of $n$ integers has a sum-free subset $B$, one in
which no element is the sum of two or more other distinct elements of $B$,
with

$$
|B|\gg\frac{n}{(\log n)^2},
$$

so that $l(n)\gg n/(\log n)^2$ in the notation of
[[problems/additive_combinatorics/E0790/_index|Problem 790]]. This proves
the conjecture of Choi, Komlós and Szemerédi that $l(n)\ge n^{1-o(1)}$ and,
with their upper bound $l(n)\ll n/\log n$, places $l(n)$ within a factor of
$\log n$: the first displayed question keeps its affirmative answer, and the
second is answered in the negative, since $l(n)<n^{1-c}$ then fails for
every $c>0$ and all large $n$.

Source `wiki/problems/additive_combinatorics/E0790/claims/1975_01_01_choi_komlos_szemeredi.md` lines 31–42

**Claim.** Every sequence of $n$ distinct integers has a sum-free
subsequence, one in which no term is the sum of distinct other terms, of at
least $c\,(n\log n/\log\log n)^{1/2}$ terms, and some sequence of $n$
distinct integers has no sum-free subsequence of more than $Cn/\log n$
terms: in the notation of
[[problems/additive_combinatorics/E0790/_index|Problem 790]],

$$
\Bigl(\frac{n\log n}{\log\log n}\Bigr)^{1/2}\ll l(n)\ll\frac{n}{\log n}
$$

(the Theorem, display (1.1), printed p. 307).

# Proposed result page at library/additive_combinatorics/left_to_solve_2026_erdos_790_lean/erdos_790.md

---
name: additive_combinatorics/left_to_solve_2026_erdos_790_lean/erdos_790
title: Bounds for subsets with no element equal to a sum of distinct others
desc: |
  Korsky's lower bound and the upper bound of Choi, Komlós and Szemerédi
  differ by a factor of order $\log n$.
created: 2026-12-22T04:37:10Z
updated: 2026-12-22T04:37:10Z
---

***

**Statement.** A finite set $B\subseteq\mathbb Z$ is sum-free here if
for every $a\in B$ and every $S\subseteq B\setminus\{a\}$ with $|S|\ge2$,
$\sum_{x\in S}x\ne a$. For $n\in\mathbb N$, write $l(n)$ for the largest
integer $k$ between $0$ and $n$ such that every set $A$ of $n$ integers
contains a sum-free $B\subseteq A$ with $|B|\ge k$. All logarithms are natural.

Korsky's lower bound in the form `Erdos790Short.lower` is

$$
l(n)\ge\frac{n}{1024(\log n)^2}\qquad(n\ge2).
$$

The upper bound of Choi, Komlós and Szemerédi, `OMA.E790.main`, states
that for some real $C>0$ and all sufficiently large $n$,

$$
l(n)\le C\frac{n}{\log n}.
$$

The other three declarations concern the same function.

- `OMA.ratio` states that $l(n)/\sqrt n\to+\infty$ as $n\to\infty$.
- `OMA.disproof` denies the existence of a real $c>0$ for which
  $l(n)<n^{1-c}$ for all sufficiently large $n$.
- `OMA.near_linear` states that for every real $\varepsilon>0$ there is
  an $N$ such that $l(n)\ge n^{1-\varepsilon}$ for every $n\ge N$.

**Source.** The [[additive_combinatorics/left_to_solve_2026_erdos_790_lean/_index|Left to Solve development]]
uses `Erdos790.DistinctSubsetSumFree`, `Erdos790.Guarantees` and
`Erdos790.l` from `FormalConjectures/ErdosProblems/790.lean`, lines 44–54.
The proof files have prefix `proofs/Erdos790.erdos_790.`.
In `parts.iii.lean`, lines 271–272 state `l_lower_log_sq`, given the public
name `Erdos790Short.lower` in the comparison, and line 338 states
`OMA.disproof`. In `variants.upper_bound.lean`, line 291 states the upper
bound. Line 338 of `parts.ii.lean` and of `variants.near_linear.lean`
declares `OMA.solution` in each file. The comparison names them
`OMA.ratio` and `OMA.near_linear` respectively.

**Bears on.** These are the two estimates used in
[[../wiki/problems/additive_combinatorics/E0790/claims/2026_09_13_korsky|Korsky's claim]]
and the two subsidiary questions in
[[../wiki/problems/additive_combinatorics/E0790/_index|Problem 790]].
Of the two estimates in the 1975 theorem of Choi, Komlós and Szemerédi,
this page includes only the upper bound.
The estimates leave a logarithmic factor between the bounds.
