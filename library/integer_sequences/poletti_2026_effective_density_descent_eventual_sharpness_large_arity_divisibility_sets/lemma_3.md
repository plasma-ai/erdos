---
name: integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/lemma_3
title: "Lemma 3: no retained member at most n/r in a set with property P_r and dense suffixes"
desc: |
  States that in a set with property P_r, maximum n at least 2 * 10^8 r^4 and
  every suffix of density at least a fixed number below 1/(r+1), a member
  whose later residues are few is larger than n/r; the proof settles the
  ratios a/n between 1/60 and 1/16 by a file of 177 rational certificates.
created: 2026-12-06T00:41:31Z
updated: 2026-12-06T00:41:31Z
---

***

## Statement

A finite set $B$ of positive integers has property $\mathcal P_r$ when no
member of $B$ divides a sum of exactly $r$ strictly larger members of $B$,
repetitions allowed. Write $B(u,v]=B\cap(u,v]$ and $R_a(X)$ for the set of
residues modulo $a$ of the members of $X$ (Section 2, p. 2). Fix an integer
$r\ge16$ and put

$$E=200r^3,\quad s=\frac1r+\frac1E,\quad D'=\frac{2943}{50000},\quad
\rho''=1-D',\quad \theta''=\rho''s,\quad \tau'=10^{-6}.$$

**Lemma 1** (flexible residue trimming, p. 3), as used with this $E$: a
finite set $B$ with property $\mathcal P_r$ and maximum $n$ has a subset $G$
with $|B\setminus G|\le E$ such that $|R_a(B(a,n])|\le sa$ for every
$a\in G$.

**Lemma 3** (p. 3). Let $B\subseteq[1,n]$ have property $\mathcal P_r$ and
satisfy $|B(u,n]|\ge\theta''(n-u)$ at every integer cut $0\le u\le n$. Suppose
$n\ge10^6rE$. If $G$ is the flexible trim of Lemma 1, then $G$ has no element
at most $n/r$.

The paper draws the consequence it uses in Section 5 (p. 6): such a set $B$
has at most $E$ members that are at most $n/r$.

**Source.** P. Poletti, *Effective density descent and eventual sharpness for
large-arity divisibility sets*, preprint of December 2026, 10 pp.; Lemma 3,
p. 3, and its proof, pp. 3--5. An AI-assisted preprint, not peer reviewed (see
the
[[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/_index|card]],
which names the edition read).

**Read depth.** Claims checked: the statement was read clause by clause on the
print on 2026-12-06. The proof was read step by step on 2026-12-04 and again
on 2026-12-06, each inequality rederived, and no error was found; that reading
is not a filed check. The finite calculation of Step 4 is rechecked under
[evidence/](evidence/_index.md).

## Proof pointer

Pages 3--5, four steps. Suppose $a\in G$ with $a\le n/r$, and write
$\alpha=a/n$, $C_a=R_a(B(a,n])$ and $A_0=sa$, so that $|C_a|\le A_0$ and no
sum of $r$ members of $C_a$ is zero. For $x\in C_a$ let
$Z_x=\{y\in C_a:x+y\notin C_a\}$.

*Step 1.* For a member $b$ of $G$ with $a<b<n/2$ write $\beta=b/n$ and
$z_b=|Z_{b\bmod a}|/A_0$. Counting $B(b,n]$ by residues modulo $b$, which has
at most $sb$ of them, and counting the residues that are visited twice by
their class modulo $a$, gives

$$z_b\le1+\frac{\beta+k_2\alpha-\rho''(1-\beta)}{k_1\alpha},$$

with $k_1=\lceil\beta/\alpha\rceil$ and $k_2=\lceil(1-3\beta)/\alpha\rceil$
for $\beta\le1/3$, and $k_1=\lceil(1-2\beta)/\alpha\rceil$ and $k_2=0$ for
$1/3\le\beta<1/2$ (displays (1) and (2), p. 4).

*Step 2.* Lemma 2 (p. 3), a count of edges in a directed graph without
directed triangles, gives $\sum_{x\in C_a}|Z_x|\ge|C_a|^2/2$. Choose an
integer $m$ with $a<n-ma$ and distinct indices $j_1,\ldots,j_q$ in
$\{1,\ldots,m-1\}$ whose periods $I_j=(n-(j+1)a,\,n-ja]$ lie above $a$ and
below $n/2$. With $t=|C_a|/A_0$, the density of the suffix above $n-ma$ gives
$t\ge\rho''$, and $t\le1$ since $a\in G$; if $d_x$ counts the selected periods in which the
class $x$ has no member of $G$, then
$\sum_xd_x\le A_0\bigl((t-\rho'')m+\tau'/\alpha\bigr)$.

*Step 3.* Suppose that the bound of Step 1 is at most $h_0+(i-1)\mu$ for every
$b$ in the period $I_{j_i}$, with $\mu\ge0$ and $h_0+q\mu\ge1$. Then
$|Z_x|/A_0\le h_0+\mu d_x$ for every $x\in C_a$, and summing gives

$$\frac{t^2}2\le th_0+\mu\Bigl((t-\rho'')m+\frac{\tau'}{\alpha}\Bigr)$$

(display (3), p. 4). So the anchor $a$ is excluded as soon as the difference
of the two sides is positive for every $t\in[\rho'',1]$.

*Step 4.* For $\alpha\le1/60$ the paper excludes $a$ by a direct comparison of
a lower and an upper bound for one $z_b$, with margin $343931/62900000$ at
$\alpha=1/60$ (p. 5). For $1/60\le\alpha\le1/16$ it divides the range into 88
open intervals and their 89 endpoints, and the file `certificates149.json`
supplies $m$, the indices $j_1,\ldots,j_q$, $h_0$ and $\mu$ for each of the
177; a companion program, `verify-frozen149.mjs`, checks them (p. 5). This is
the one place where the paper's results rest on a computation that its text
does not contain. The paper identifies the two files by SHA-256 digests
(Section 6, p. 9), and the author's repository, at the commit the card names,
holds both.

What a row must satisfy for the argument of Steps 1 to 3 to exclude every
$\alpha$ of its interval, as this page reads the proof: $\alpha<1-m\alpha$;
each selected period has $1\le j\le m-1$, $1-(j+1)\alpha\ge\alpha$ and
$1-j\alpha<1/2$; $\mu\ge0$ and $h_0+q\mu\ge1$; the bound of Step 1 is at most
$h_0+(i-1)\mu$ at every $\beta$ with $1-(j_i+1)\alpha<\beta\le1-j_i\alpha$;
and the difference in display (3) is positive on $[\rho'',1]$. The rows
together must cover $[1/60,1/16]$. None of this depends on $r$ or $n$: after
division by $A_0$ and $n$ they enter only through $\rho''$ and through
$\tau'/\alpha$, which bounds $E/A_0$ because $n\ge10^6rE$.
[evidence/](evidence/_index.md) checks these conditions on the published
file.
