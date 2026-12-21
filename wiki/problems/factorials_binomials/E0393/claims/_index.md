---
name: problems/factorials_binomials/E0393/claims
desc: The 8 claim pages of Problem 393, one per claimant's result; the problem's standing derives from them.
tags: []
sources: []
created: 2026-10-07T19:40:10Z
updated: 2026-12-21T03:10:41Z
---

# problems/factorials_binomials/E0393/claims

[[problems/factorials_binomials/E0393/_index|..]]

[[problems/factorials_binomials/E0393/claims/1992_10_01_berend_osgood|1992_10_01_berend_osgood]]: Berend and Osgood prove, in a refereed paper, that for every integer
polynomial $P$ of degree at least $2$ the $n$ for which $P(x)=n!$ is solvable
have density zero. Hence for each fixed $m$ there are $o(N)$ values $n\le N$
with $f(n)=m$, a partial result.

[[problems/factorials_binomials/E0393/claims/2002_01_01_luca|2002_01_01_luca]]: Luca proves that the abc conjecture implies that $P(x)=n!$ has finitely many
solutions for every integer polynomial $P$ of degree at least $2$, a refereed
but conditional result. Through the problem's reduction, it gives
$f(n)\to\infty$ under abc.

[[problems/factorials_binomials/E0393/claims/2022_04_18_bui_pratt_zaharescu|2022_04_18_bui_pratt_zaharescu]]: Bui, Pratt and Zaharescu prove that, for fixed $P$ of degree at least $2$, at
most $CN^{33/34}$ of the $n\in[N,2N)$ make $s\cdot n!=P(x)$ solvable. Hence
$F_m(N)=O_m(N^{33/34})$, a refereed partial result.

[[problems/factorials_binomials/E0393/claims/2026_05_03_turturean|2026_05_03_turturean]]: David Turturean's write-up claims that, under the abc conjecture,
$n-O(\log n)\le f(n)\le n-2$ for all large $n$. It was built from Tao's thread
sketches by an audit-and-revise scaffold querying ChatGPT-5.5-Pro, and it is
conditional and unreviewed.

[[problems/factorials_binomials/E0393/claims/2026_12_12_kearney|2026_12_12_kearney]]: Steven Kearney claims $f(n)\sim n$ from OpenAI's abc theorem. The Lean
submission covers divergence and finiteness at width one.

[[problems/factorials_binomials/E0393/claims/2026_12_12_prizmic|2026_12_12_prizmic]]: Mark Vladimir Prizmic's Lean repository of 12 December 2026 states, with no
hypothesis, that $f(n)\to\infty$ and that $f(n)=1$ only finitely often, by
applying D. Veljjanoski's Lean proof of Luca's abc implication to the Lean
proof of the abc conjecture in OpenAI's repository. It gives no rate and is
unrefereed. The Palomar registry lists it and records a check; it was not
built here.

[[problems/factorials_binomials/E0393/claims/2026_12_14_kosters|2026_12_14_kosters]]: Michiel Kosters's Lean repository of 14 December 2026 proves $f(n)\to\infty$
under an explicit abc bound, the statement of a theorem of OpenAI's Lean
development, and a bridge file states it with no hypothesis. The bridge
takes the bound from OpenAI's statement-only challenge file, so with the
imports as written it does not rest on OpenAI's proof. Unrefereed, not built
here.

[[problems/factorials_binomials/E0393/claims/2026_12_18_hartley|2026_12_18_hartley]]: Jonathan S. Hartley's Lean proof gives $f(n)/n\to1$ without assuming abc.
Plasma AI accepted this answer to the question about the leading asymptotic.
The gap $n-f(n)$ is unbounded and eventually at most $(2+\delta)\log_2 n$
for each $\delta>0$. The paper gives a sharper upper bound.

***
