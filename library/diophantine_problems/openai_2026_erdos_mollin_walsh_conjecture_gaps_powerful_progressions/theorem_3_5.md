---
name: diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_3_5
title: Theorem 3.5 (Spectral inequality)
desc: |
  OpenAI states an inequality comparing weighted local approximations of an
  algebraic direction with a metric on its conjugate rows.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** See Definitions 3.1–3.4 and Theorem 3.5, pp. 13–16, of the
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/_index|December 2026 preprint]].
Let $F$ be a number field of degree $f$, $E\supset F$ totally imaginary
and Galois over $\mathbb Q$, $[E:F]=k\ge2$, $e=fk$. Fix $0<a<b$,
$B=\log(b/a)$, $R=1/a-1/b$, and $\Theta\ge\psi(b/a)-\tfrac12\log(2\pi\exp(1))$,
where $\gamma$ is Euler's constant and

$$
\psi(x)=\frac{x(1-\gamma+\log(x/(x-1)))+\log(x-1)}{2(x-1)}.
$$

For $\lambda\in\mathcal O_E^2$ let $T$ have rows $\tau(\lambda)$ indexed
by $\tau\in\operatorname{Gal}(E/F)$, and assume $\operatorname{rank}T=2$.
At every finite place $v\mid p$ put $n_v=[E_v:\mathbb Q_p]/e$,
$\nu_v=-\log|\cdot|_v$ with $|p|_v=p^{-1}$ and
$\delta_v=\min_i\nu_v(\lambda_i)$. Take rows $(\alpha_v,\beta_v)$ of a
matrix in $\mathrm{GL}_2(\mathcal O_F)$ and finitely supported real data
$w_v,c_v,d_v$ with $w_v,c_v\ge0$, $d_v\le c_v$. Require

$$
\frac12\sum_v n_v w_v-\max_{\ell\subset F^2,\ \dim\ell=1}
\sum_{v:F\alpha_v=\ell} n_v w_v>R/f.
$$

At each such $v$ require $\lambda=r(\alpha_v+s\beta_v)$ for
$r\in E^\times$, $s\in E$, $\nu_v(s)\ge c_v$. For **every** embedding into
$\mathbb C_p$ inducing $v$, let $F_0$ be the closure of $F$ there. In the
notation of Section 2.3 require a choice $s^\flat\in S$, $b_s\in D_{F_0}$
with $(s^\flat)^\sharp=s$, canonical lift $s=[s^\flat]+\xi b_s$ and
$\nu_v(\theta b_s)\ge d_v$, using $\xi,\theta$ of Lemma 2.7 for $F_0$.
This includes places of weight zero.

At each complex embedding set $\Xi=I_2+\exp(-4B/e)T^*T$. Write
$j=\tfrac12\operatorname{avg}\log\det\Xi$ and
$S_v=j/2+\operatorname{avg}\log\|\alpha_v\Xi^{-1/2}\|_2$, averaging over
all $e$ embeddings. Put $D_F=\log|\operatorname{disc}(F)|/f$ and

$$
\Psi_v=\int_a^b\min(2w_v,2c_v/u,w_v+d_v/u)\,\frac{du}{u}-Bw_v.
$$

The claimed bound, with the sum over finite places, is

$$
\sum_v n_v(\Psi_v+2R\delta_v-fw_vS_v)
\le R(j+2B/f+4B/e+2D_F+4\Theta).
$$

**Proof.** Section 14, pp. 151–158, combines the local estimates with the
product formula. In Section 14.6 the terms from the relative different
cancel the contribution of $D_E-D_F$.

**Read status.** Claims checked against the statement and the definitions
on pp. 13–16. The summation in Section 14.6 was read. The proof and the
underlying local comparisons have not been verified here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0364/_index|Problem 364]]
  uses this inequality through Theorem 15.3 of the manuscript.
