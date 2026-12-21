---
name: analysis/quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages/theorem_2_3
title: "Theorem 2.3: convergence for weakly summable weights"
desc: |
  The weighted averages of an $L^p$ function over at most $2^t$
  measure-preserving maps, normalized by $2^t$, tend to zero almost
  everywhere for weights in weak $\ell^p$ and $1<p<\infty$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** Take $1<r<p<\infty$, positive weights $w_t$ with
$\sup_{y>0}y\,|\{t:w_t\ge y\}|^{1/p}<\infty$ and operators $A_t$ that are
contractions on $L^r$ and $L^\infty$. The theorem states that
$w_t A_t f\to0$ almost everywhere for every $f\in L^p$. In particular,
if each $\mathcal T_t$ consists of at most $2^t$ measure-preserving
transformations, then almost everywhere

$$
w_t2^{-t}\sum_{T\in\mathcal T_t} f(Tx)\longrightarrow0.
$$

**Source.**
[[analysis/quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages/_index|Quas and Wierdl]],
arXiv:math/0409001v1, Theorem 2.3, p. 4.

**Proof.** The argument on p. 8 applies the maximal inequality of Lemma
3.2 and density of bounded functions. That lemma states positivity of the
operators explicitly. The averages used here are positive.

**Read status.** Claims checked. The theorem and its specialization were
read on the print on 2026-12-20, together with the deduction from Lemma
3.2. The maximal inequality was not verified.

**Bears on.** In [[../wiki/problems/discrepancy/E0995/_index|Problem 995]],
take $p=2$, $1<r<2$, $w_t=t^{-1/2}$ for $t\ge1$ and the first $2^t$
maps $x\mapsto\{n_jx\}$ for positive integer dilates. The weights belong
to weak $\ell^2$. Using $|f|$ bounds all partial sums between adjacent
powers of two.
