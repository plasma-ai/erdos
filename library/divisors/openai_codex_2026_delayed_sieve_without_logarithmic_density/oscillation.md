---
name: divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/oscillation
title: Sieve.oscillation
desc: |
  One fixed system of excluded residues is claimed to give arbitrarily late
  averages of at least 99/100 followed by averages tending to zero, for every
  set between the two survivor sets.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/_index|A delayed sieve without logarithmic density]],
`JSP000394/Oscillation.lean`, lines 76–101, `Sieve.oscillation`.

**Statement.** For a system $X=(X_q)_{q\ge1}$ of sets of residues modulo
$q$, write $B_{<}$ for the integers $m$ avoiding $X_q$ for every $q<m$,
and $B_{\le}$ for those avoiding $X_q$ for every $q\le m$. Put

$$
a_T(n)=\frac{1}{\log n}\sum_{\substack{1\le m\le n\\m\in T}}\frac1m.
$$

The theorem claims there is one $X$ with $X_q$ nonempty for arbitrarily
large $q$, such that for every $B_{\le}\subseteq T\subseteq B_{<}$ and
every integer $i\ge1$ there are $i<n<N$ with

$$
a_T(n)\ge\frac{99}{100},\qquad a_T(N)\le\frac{2}{n+1}.
$$

**Proof pointer.** The README's proof outline chooses a modulus between
$m/2$ and $m$ for each $m$ in a deletion interval. The Chinese remainder
theorem lets a progression keep the smaller prime-coordinate weights
fixed and cycle through the others. A bound for the resulting loss gives
late cutoffs with large surviving mass. Each new block uses moduli beyond
the preceding such cutoff. The theorem takes the union over the stages.

**Read status.** Claims checked on 2026-12-20 against the declaration and
the definitions in `Epoch.lean` and `Block.lean`. The proof outline was
read. No proof was verified or built here.
