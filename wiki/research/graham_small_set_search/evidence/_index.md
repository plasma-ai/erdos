---
name: research/graham_small_set_search/evidence
title: Checks of the small-set search audit
desc: |
  Exact checks of the characteristic-eleven witness, of a replica of the
  published search with and without its omitted branches, and of the
  complete search for the zero-sum lifting step up to size ten.
tags: []
sources: []
created: 2026-10-28T20:17:47Z
updated: 2026-11-29T01:05:10Z
---

# Checks of the small-set search audit

[[research/graham_small_set_search/_index|..]]

***

The entry point [main.py](main.py) checks four clauses, stated in its
docstring: the witness of
[[research/graham_small_set_search/rational_certificates|the rational
certificates page]], the replica measurements of
[[research/graham_small_set_search/_index|the audit]] with and without the
omitted branches, and the results of
[[research/graham_small_set_search/complete_search|the complete search]]. All
arithmetic is exact. It does not replay the audited source's own search at
its stated sizes or refute its theorem statements.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/graham_small_set_search/evidence/main.py
```

The full run takes about six minutes; `--quick` stops the replica at
$n=9$, the wrap-around replica at $n=7$ and the complete search at $k=8$, and
takes under a minute. It uses NumPy and SymPy from the repository
environment.
