---
name: integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/theorem_7
title: "Theorem 7: |A| ≤ ⌈N/(r+1)⌉ for subsets of [1, N] with property P_r, r ≥ 16 and N large"
desc: |
  States, for r at least 16 and an explicit threshold M_0(r), that a set with
  property P_r, maximum M at least M_0 and nearly M/(r+1) members lies in
  (M/2, M], that a subset of [1, N] with property P_r has at most the ceiling
  of N/(r+1) members once N is at least (r+1) M_0, and which sets attain the
  bound.
created: 2026-12-06T00:41:31Z
updated: 2026-12-06T00:41:31Z
---

***

## Statement

A finite set $A$ of positive integers has property $\mathcal P_r$ when no
member of $A$ divides a sum of exactly $r$ strictly larger members of $A$,
repetitions allowed (Section 2, p. 2).

**The constants** (Section 2, p. 2, and Section 5, p. 6). Fix an integer
$r\ge16$ and put

$$c=\frac1{r+1},\quad \delta=\frac1{2r^2(r+1)},\quad T=128r^2(r+1),\quad
E=200r^3,\quad s=\frac1r+\frac1E,$$

$$\theta_0=\Bigl(1-\frac{2943}{50000}\Bigr)s,\quad \eta_0=c-\theta_0,\quad
g=\frac{r-3}{(r+1)(r^3-r^2-2)},\quad h=g-\frac1E,\quad
n_{\mathrm{loc}}=10^6rE,\quad v=\xi=\frac h8.$$

The paper shows $\eta_0>0$ and $0<h<c$ (pp. 2 and 6). Lemma 6 (p. 7) uses

$$n_0'=\Bigl\lceil\max\Bigl\{n_{\mathrm{loc}},\,T,\,\frac{E+1}{\eta_0},\,
\frac{2E+2}{v},\,\frac{8(2E+1)}{h}\Bigr\}\Bigr\rceil.$$

**Theorem 7** (pp. 7--8). Let $A$ be a nonempty finite set of positive
integers with property $\mathcal P_r$ and maximum $M$. Let $\ell$ be the least
positive integer with $2^\ell>r+1$, and put

$$H_0=\lceil n_0'/\eta_0\rceil,\quad K_0=\lceil1/(c\xi\eta_0)\rceil,\quad
p_0=\lceil2c/h\rceil,\quad J_0=p_0\ell,\quad B_0=H_0K_0^{J_0},\quad
B_1=\lceil B_0/c\rceil,$$

$$\varepsilon_0=\min\{\eta_0/3,\ \delta/2,\ h/8\},\qquad
n_1'=\Bigl\lceil\max\Bigl\{n_{\mathrm{loc}},\,T,\,\frac{3(E+1)}{2\eta_0},\,
\frac{4(2E+1)}{\delta},\,\frac{4(B_1+2E+1)}{h}\Bigr\}\Bigr\rceil,$$

$$M_0=\Bigl\lceil\max\Bigl\{\frac{3n_1'}{2\eta_0},\
60\Bigl(\frac1{\eta_0}+2\Bigr)\Bigr\}\Bigr\rceil.$$

Then:

1. If $M\ge M_0$ and $|A|\ge(c-\varepsilon_0)M$, then $A\subseteq(M/2,M]$.
2. For every integer $N\ge(r+1)M_0$, every subset of $[1,N]$ with property
   $\mathcal P_r$ has at most $\lceil N/(r+1)\rceil$ members, and this bound
   is attained.
3. A set with property $\mathcal P_r$ and maximum $M\ge M_0$ has
   $\lceil M/(r+1)\rceil$ members exactly when it is one of the families of
   the upper-half input: with $f=\lfloor(1-c)M\rfloor$, the interval
   $[f+1,M]$, and $[f,M]\setminus\{M-1\}$ when $M\equiv r\pmod{r+1}$.

The theorem's own wording presents the thresholds as "one sufficient"
construction, "With the upper-half results stated in Section 2 and the finite
exclusion proved in Lemma 3", and adds: "No unrestricted additive-error
hypothesis is needed." A remark after the proof (p. 9) derives
$\log M_0=O(r^2(\log r)^2)$ and says: "These are sufficient theoretical
thresholds, not optimal ones." The paper claims nothing for $3\le r\le15$:
"Extension to smaller arities requires an appropriate local exclusion and is
not inferred from this argument" (p. 9).

**Source.** P. Poletti, *Effective density descent and eventual sharpness for
large-arity divisibility sets*, preprint of December 2026, 10 pp.; Theorem 7,
pp. 7--8, its proof, p. 8, and the remark, p. 9. An AI-assisted preprint, not
peer reviewed (see the
[[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/_index|card]],
which names the edition read).

**Read depth.** Claims checked: the statement and the definitions it uses were
read clause by clause on the print on 2026-12-06, and the displays above were
compared with it symbol by symbol. The proof and the lemmas it uses were read
step by step on 2026-12-04, each inequality recomputed, and no error was
found; that reading is not a filed check. The theorem depends on
[[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/lemma_3|Lemma 3]],
whose finite calculation is rechecked under
[evidence/](evidence/_index.md), and on Theorems 1, 2 and 4 of the author's
first preprint, which are recorded as stated on
[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/_index|its card]].

## Proof pointer

Page 8, four steps, after Lemmas 4 to 6 (pp. 6--7).

*Step 1, a coarse bound.* Lemma 6 (p. 7) takes a set with property
$\mathcal P_r$, maximum $M\ge n_0'/\eta_0$ and density $\lambda=|A|/M\ge c+v$
and produces a set with the property, smaller maximum $M'\ge c\xi\eta_0M$ and
density above $\sigma\lambda$, where $\sigma=1+h/(2c)$. Its proof takes the
prefix $B=A\cap[1,n]$ at the first maximizer $n$ of $|A\cap[1,x]|-\theta_0x$,
so that every suffix of $B$ has density at least $\theta_0$; Lemma 3 then
leaves at most $E$ members of $B$ at most $n/r$; the rest is trimmed (Lemma 1)
and, unless it lies in the upper half, is decomposed by its least member
(Lemma 4) into shells that again have the property, one of which must be
denser by the capacity bound of Lemma 5. Since $c\sigma^{J_0}>1$, applying
Lemma 6 $J_0$ times from a maximum of at least $B_0$ would give density above
$1$; hence a subset of $[1,t]$ with the property has at most $(c+v)t$ members
for $t\ge B_1$.

*Step 2.* For $M\ge M_0$ and $|A|\ge(c-\varepsilon_0)M$, the same prefix $B$
has maximum $n\ge n_1'$. Lemma 3 and the trimming remove at most $2E$ members.
If a member of $B$ were at most $n/2$, either the first preprint's Theorem 4
or the shells with the coarse bound of Step 1 would give
$|B|<(c-\varepsilon_0)n$, against the choice of $n$. So $B\subseteq(n/2,n]$.

*Step 3.* The first preprint's Theorem 2 bounds the gaps of $B$, and a
comparison of $n$ with $M$ gives $\min A>M/2$.

*Step 4.* With $A\subseteq(M/2,M]$ the first preprint's Theorem 2 gives the
bound and the equality cases at maximum $M$; a subset of $[1,N]$ with more
than $\lceil cN\rceil$ members would have maximum at least $M_0$; and the
interval $[\lfloor(1-c)N\rfloor+1,N]$ attains the bound, since a sum of $r$
later members of it lies strictly between $ra$ and $(r+1)a$ for each member
$a$.
