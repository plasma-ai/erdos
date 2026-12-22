# Mathematical subject for Problem 117

Frozen 2026-12-22T03:50:33Z. The verification guide is
`docs/verification.md`.

Source repository haoruilee/jsp-000125-lean at
`717fd3a8716e3e853f0637217368984ce554594b`.

The statement definitions are in `JSP000125/Defs.lean`,
lines 44–45, 100–101, 109–111, 172–174.

- `JSP000125.erdos_117_sharp_asymptotic` in `JSP000125/Main.lean` (lines 1428–1432)
- `JSP000125.erdos_117_root_limit` in `JSP000125/Main.lean` (lines 1472–1474)
- `JSP000125.erdos117H_isLeast` in `JSP000125/Main.lean` (lines 1382–1384)
- `JSP000125.erdos117H_univ_eq` in `JSP000125/FiniteReduction.lean` (lines 798–798)

The source card is `library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/_index.md`.
The files for comparison are `evidence/assets/comparator/Challenge.lean`
and `evidence/assets/comparator/comparator.json` relative to the card.
The challenge imports Mathlib and uses placeholders for the proofs.

Source wiki/problems/group_theory/E0117/_index.md lines 25–29

**Statement.** Let $h(n)$ be minimal such that any group $G$ with the property
that any subset of $>n$ elements contains some $x\neq y$ such that $xy=yx$ can
be covered by at most $h(n)$ many Abelian subgroups.

Estimate $h(n)$ as well as possible.

Source wiki/problems/group_theory/E0117/claims/2026_08_18_lecomte.md lines 51–62 (through the first sentence of line 62)

**Claim.** Write $\omega(G)$ for the largest size of a set of pairwise
non-commuting elements of a group $G$, $a(G)$ for the least number of
Abelian subgroups whose union is $G$, and $h(n)=\sup\{a(G):\omega(G)\leq n\}$,
which is the function of
[[problems/group_theory/E0117/_index|Problem 117]]. Lecomte's Theorem 2.2
states that

$$
\log_2 h(n)=\frac{n}{2}+O\!\left(\sqrt{n}\,(\log(n+2))^3\right),
$$

so that $h(n)^{1/n}\to\sqrt{2}$.

Source library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_sharp_asymptotic.md lines 13–24

**Statement.** In
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/_index|JSP-000125]],
`JSP000125/Defs.lean` defines $h(n)$ as the least natural number of
Abelian subgroups sufficient to cover every group in a given universe
in which every set of more than $n$ elements has two distinct commuting
members. Infinite groups are included. In `JSP000125/Main.lean`, lines
1428–1432, the theorem states that there is a real $C>0$ such that for
every integer $n\ge1$,

$$
|\log_2 h(n)-n/2|\le C\sqrt n\,(\log_2(n+2))^3.
$$

Source library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_root_limit.md lines 13–18

**Statement.** For the least universal number $h(n)$ of Abelian subgroups
covering a group with at most $n$ pairwise noncommuting elements, in
each universe,
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/_index|JSP-000125]]
claims $h(n)^{1/n}\to\sqrt2$ as $n\to\infty$.
See `JSP000125/Main.lean`, lines 1472–1474.
