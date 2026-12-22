# Mathematical subject for Problem 971

Frozen 2026-12-22T03:54:18Z.
The review contract was `docs/verification.md`
as read on that date.

The source tree in `evidence/assets/erdos_971_formalization.tar.gz` is
`daizisheng/erdos-971-lean` at
`5221258c2b44143832605ee77378224b9bbe8685`.
Its toolchain is `leanprover/lean4:v4.33.1`. The project root holds
`lean-toolchain`, `lake-manifest.json` and `lakefile.toml`.
The selected declarations in `Erdos971/Main.lean` are

- `Erdos971.erdos_971` (line 46)

The comparison files for the source card are
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`.
The configured solution module is `Erdos971.Main`.

Source `wiki/problems/integer_sequences/E0971/_index.md` lines 25–32

**Statement.** Let $p(a,d)$ be the least prime congruent to $a\pmod{d}$. Does
there exist a constant $c>0$ such that, for all large $d$,

$$
p(a,d) > (1+c)\phi(d)\log d
$$

for $\gg \phi(d)$ many values of $a$?

Source `wiki/problems/integer_sequences/E0971/claims/2026_09_28_li.md` lines 34–37

there are reals $c>0$ and $C>0$
such that for all large $d$ at least $C\,\phi(d)$ residues $a<d$ coprime to
$d$ have least prime $p(a,d)>(1+c)\,\phi(d)\log d$, with $p(a,d)$ the least
prime congruent to $a$ modulo $d$.
