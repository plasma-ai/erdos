# Mathematical subject for Problem 556

Frozen 2026-12-22T03:51:09Z. The verification guide is
`docs/verification.md`.

Source repository vinnor/proof-ledger at
`76eb2acc6d9888f388fe8d6e65523c21ba123f00`.
The selected statement is `Erdos556.erdos_556` in
`erdos/erdos-556/lean/Erdos556/Main.lean`, line 8.
The solution module is `Erdos556.Main`. The toolchain is
`leanprover/lean4:v4.33.1`.

The comparison files for the source card are
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`.
The challenge uses a placeholder for the proof.

Source wiki/problems/ramsey_theory/E0556/_index.md lines 25–38

**Statement.** Let $R_3(G)$ denote the minimal $m$ such that if the edges of
$K_m$ are $3$-coloured then there must be a monochromatic copy of $G$. Show that

$$
R_3(C_n) \leq 4n-3.
$$

**Statement (modified).** Let $R_3(G)$ denote the minimal $m$ such that if
the edges of $K_m$ are $3$-coloured then there must be a monochromatic copy of
$G$. Show that for every $n>3$

$$
R_3(C_n) \leq 4n-3.
$$

Source wiki/problems/ramsey_theory/E0556/claims/2026_12_14_vinnor.md lines 32–34

**Claim.** The account `vinnor` claims that for every $n\ge4$ a
three-coloring of the edges of $K_{4n-3}$ forces a monochromatic simple
$n$-cycle.

Source library/ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/theorem_1.md lines 19–23

**Statement.** For each integer $n\ge4$ and every symmetric map from
ordered pairs of the $4n-3$ vertices to three colors, the author claims
there is an injective cyclic list of $n$ vertices whose successive pairs,
including the closing pair, all have the same color. There is no condition
on chords, on the diagonal or on use of all three colors.
