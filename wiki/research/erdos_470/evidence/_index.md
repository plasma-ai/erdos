---
name: research/erdos_470/evidence
title: Certificate for the semiperfect family
desc: Checks the seed subset-sum interval, the small excesses and every terminal-prime interval in the finite search.
created: 2026-12-01T18:25:26Z
updated: 2026-12-01T18:25:26Z
---

# Certificate for the semiperfect family

***

The program reconstructs the seed divisor sums and the family of prime
factorizations used in the [[research/erdos_470/_index|semiperfectness
criterion]]. It uses integer arithmetic, prime sieving and a bitset for the
initial subset sums. Its inputs are the prime ranges and inequalities in the
research note.

From the repository root, run `uv run --no-sync erdos evidence --select
wiki/research/erdos_470`. The enumeration checks 4,096 cores and 1,191,873
distinct primitive abundant products. It takes a few seconds locally and
requires no external data. The prime-power induction is a mathematical argument
on the research page. The computation checks its numerical hypotheses and the
finite family.
