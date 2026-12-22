---
name: problems/integer_sequences/E0848
title: Problem 848
desc: |
  Asks whether the maximum size of a set $A\subseteq\{1,\ldots,N\}$ with $ab+1$
  never squarefree for $a,b\in A$ is attained by the integers
  $n\equiv7\pmod{25}$.
tags:
- Number theory
status: solved
claim: proved
erdosproblems_label: decidable
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T06:38:29Z
---

# Problem 848

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0848/claims/_index|claims/]]: The 4 claim pages of Problem 848, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Is the maximum size of a set $A\subseteq \{1,\ldots,N\}$ such
that $ab+1$ is never squarefree (for all $a,b\in A$) achieved by taking those
$n\equiv 7\pmod{25}$?

**Status.** Yes. For every positive integer $N$, the maximum is
$\lfloor(N+18)/25\rfloor$, attained by the class $7\bmod25$. The
condition includes $a=b$. Plasma AI accepted the
[[problems/integer_sequences/E0848/claims/2026_07_28_pitchford|determination published by Ian Pitchford]]
on the basis of a graded written review. The proof uses two finite
coloring certificates and a uniform bound. It does not assert uniqueness.

The erdosproblems.com label was DECIDABLE on 6 October 2026. The
curator credited
[[problems/integer_sequences/E0848/claims/2025_10_19_sawhney|Sawhney's result]]
for all sufficiently large $N$, leaving a finite check. Sawhney
also proved stability and credited ChatGPT 5 Pro with assistance.
[[problems/integer_sequences/E0848/claims/2026_03_23_sothanaphan|Sothanaphan's explicit threshold]]
of $2.64\cdot10^{17}$ and
[[problems/integer_sequences/E0848/claims/2026_07_30_li|Li's separate full claim]]
remain pending.

The erdosproblems.com commentary also records the bound
$\lvert A\rvert\le(0.108\ldots+o(1))N$ sent by van Doorn. It comes from the fact
that $a^2+1$ must be divisible by the square of a prime $p\equiv1\pmod4$.
Weisenberg sharpened it to about $0.105N$.

**Source.** [erdosproblems.com/848](https://www.erdosproblems.com/848), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #848,
https://www.erdosproblems.com/848.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/848.lean),
at the commit linked (18 September 2026, the file's last change). The file
states the problem over `Finset.range N` as
`erdos_848 : answer(True) ↔ ∀ N, Erdos848For N`
under `category research solved` with proof `sorry` and no formal-proof
attribute, and its variant `erdos_848.variants.asymptotic`, the statement
for all sufficiently large $N$, carries a `formal_proof` attribute naming
the file `formal/lean/Erdos/848.lean` of the repository
`The-Obstacle-Is-The-Way/erdos-banger` at a commit of 31 January 2026,
whose header says it formalizes Sawhney's asymptotic theorem; that file is
linked from Sawhney's claim page. Li's Lean 4 project is linked from their
claim page. The written review certifies no formal proof.

## Current assessment

The class $7\bmod25$ works because $7^2+1=50$ is divisible by $25$.
The class $18\bmod25$ works too. It ties whenever
$\lfloor(N+7)/25\rfloor=\lfloor(N+18)/25\rfloor$.

For the upper bound, every member $a$ must have $a^2+1$ divisible
by a prime square. For $N<7$ there are no such integers. For
$1\le i\le4000000$ the
[finite argument](claims/evidence/assets/whole_claim/derivation.md)
partitions these candidates through $25i+6$ into $i$ classes.
Within each class, distinct $a,b$ have $ab+1$ squarefree. At most
one member of an admissible set can come from each class. This
proves the bound for every $25i-18\le N\le25i+6$.

For $N\ge10^8$ the same derivation separates the two classes
$7,18\bmod25$ from the remaining elements. It counts small prime
squares by congruences and bounds large ones by counting the
complementary factors. Except when the set lies in a single
principal class, the resulting six bounds give $|A|<N/25$.
The two arguments overlap on seven integers.

The [July release](https://doi.org/10.5281/zenodo.21647629)
credits OpenAI Codex and names Ian Pitchford as project leader.
Plasma AI used GPT-6 to write the uniform proof and check the
colorings independently. The
[[problems/integer_sequences/E0848/claims/evidence/verify/whole_claim/report|review]]
and [[problems/integer_sequences/E0848/claims/evidence/verify/whole_claim/grade|grade]]
also examine the release's structural estimates and Sothanaphan's
threshold argument. The review identifies errors and gives corrected
arguments for the bounds in use. The direct proof avoids these steps.

The earlier source survey covered the catalog, its commentary and
proof claims, the 48 thread comments through 7 October 2026,
Sawhney's statement, remark and proof outline, Sothanaphan's
announcement, the Zenodo record and repository for the July
determination and Li's releases. The
[[problems/integer_sequences/E0848/claims/evidence/verify/whole_claim/_index|written examination]]
covers the July paper's §§1.1–1.7 and the mathematical supplements
identified there. Li released an alternative determination on
30 July and submitted it on 16 August 2026. Li credits OpenAI
ChatGPT 5.5 and 5.6 and a separate proof-engineering system.
The review does not assess Li's manuscript or Lean project.

**The thread (to 2026-10-07).** Oldest first: comments of 29 August 2025
on the density bound (the accounts DesmondWeisenberg and Woett, improving
van Doorn's constant to about $0.105$ by inclusion-exclusion) and on
computer checks of small cases (the account StijnC, finding at most $i$
members for $N=25i+6$, all congruent to $\pm7\pmod{25}$); comments of 19 October
2025 announcing Sawhney's note (the account BorisAlexeev, quoting the
original problem from [Er92b, p. 239], which asks whether the sequence of
$a_i\equiv7\pmod{25}$ is maximal with no restriction to large $n$), Woett
and Sawhney on the prospects of an explicit threshold, and Tao pointing to
the explicit large sieve of Montgomery and Vaughan; the announcement of 28
January 2026 of a Lean formalization of Sawhney's theorem and the exchange
on it (recorded on Sawhney's page); Sothanaphan's threshold series, each
with a note on Google Drive produced in a near-autonomous process by
GPT-5.2 Thinking and later GPT-5.4 Thinking: $N_0=\exp(1958)$ on 5 March
2026, $\exp(1420)$ on 6 March, $7\cdot10^{17}$ on 21 March,
$3.3\cdot10^{17}$ on 22 March and $2.64\cdot10^{17}$ on 23 March (the last
has the claim page); a post of 16 March 2026 (the account MalekZ, linking a
repository and declaring assistance from Claude and GPT-5.4) presenting a
framework built on the members outside the class, with computations to
$N=10^7$, as a complete verification, whose author conceded the same day,
after Sothanaphan pointed out that the threshold then known was
$\exp(1420)$, that the range between
was not covered, and which Sothanaphan then reported a GPT-5.4 Thinking
check as finding likely incorrect; it is a thread post with a conceded gap
and has no claim page. Tao noted on 22 March 2026 a square-moduli large sieve in the
appendix of a joint paper with van Doorn. The proof-claim tab's two
comments are recorded on Li's page.
