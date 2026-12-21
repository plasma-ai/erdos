---
name: divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/counterexample
title: Sieve.counterexample
desc: |
  The development claims that neither cutoff convention gives a limiting
  logarithmic average for any set between the strict and inclusive survivors
  of a single fixed system.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/_index|A delayed sieve without logarithmic density]],
`JSP000394.lean`, lines 69–90, `Sieve.counterexample`.

**Statement.** For some fixed $X_q\subseteq\mathbb Z/q\mathbb Z$,
nonempty for arbitrarily large positive $q$, let $B_{<}$ and $B_{\le}$
be the survivors when $X_q$ starts excluding integers at $q+1$ and at $q$,
respectively. The development claims that for every
$B_{\le}\subseteq T\subseteq B_{<}$ neither of the limits

$$
\lim_{n\to\infty}\frac1{\log n}\sum_{\substack{1\le m\le n\\m\in T}}\frac1m,
\qquad
\lim_{x\to\infty}\frac1{\log x}\sum_{\substack{1\le m<x\\m\in T}}\frac1m
$$

exists, with $n$ integral and $x$ real. Taking $T=B_{<}$ and
$A=\{q\ge1:X_q\ne\varnothing\}$ gives the proposed counterexample to
[[../wiki/problems/divisors/E0486/_index|Problem 486]].

**Proof pointer.** The proof excludes an integer limit by the
[[divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/oscillation|two subsequence bounds]].
The lemma `of_real_limit` restricts a putative real limit to integer
arguments and bounds the missing endpoint term. Lean counts zero with
weight zero and sums over $m<\lceil x\rceil$ for the real cutoff.

**Read status.** Claims checked on 2026-12-20. The definitions and the
deduction from the oscillation bounds were read in the Lean source. No
proof was verified or built here.
