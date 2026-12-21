---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_995
title: "Erdos995.erdos_995: disproof of the little-o estimate"
desc: |
  Mira Leung claims a Lean disproof of the universal almost-everywhere
  $o(N\sqrt{\log\log N})$ bound even for centered functions.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Statement.** The theorem negates the following assertion. For every
$n:\mathbb N\to\mathbb N$ with $n_{j+1}>c n_j$ eventually for some
$c>1$ and every real function $f$ in $L^2([0,1])$ with integral zero
there, for Lebesgue-almost every $\alpha\in[0,1]$,

$$
\sum_{j=0}^{N-1} f(\{\alpha n_j\})=o(N\sqrt{\log\log N}).
$$

**Source.**
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Mira Leung]],
*Erdős Problem 995 (Disproof)*, first posted on 5 December 2026.
The
[version read](https://github.com/miraleung/formal-conjectures-proofs/tree/c1c94d8ad5cf4b2b9718d0fc8488249825257322/erdos-995)
is
[Palomar v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-12-000011&version=1)
of 12 December 2026, `Solution.lean`, line 34. Its header gives the
Apache License, Version 2.0 (read 2026-12-20). The project metadata
credit Gemini with assistance.

**Proof.** The declaration invokes `Ws50Bridge.disproof`
(`Erdos995/Ws50Bridge.lean`, line 467). The argument uses a series of
centered dyadic spikes evaluated at powers of two. The README describes
a set of measure at least $1/2$ with infinite normalized limsup. The
exported statement asks only for failure of the universal bound.

**Read status.** Claims checked. The solution, challenge definitions,
the exponent spacing in `Ws50Params.lean` and parts of the final
contradiction were read on 2026-12-20. No Lean replay was made here.

**Bears on.** This answers the example in
[[../wiki/problems/discrepancy/E0995/_index|Problem 995]] in the negative
if the proof holds. The constructed $n_j=2^{m_j}$ have
$m_{j+1}\ge m_j+2$ by `m_step_ge_two`.
