# Mathematical subject for Problem 1173

Frozen 2026-12-22 00:48 UTC.

Registry PALOMAR-2026-12-05-000026-v1, divij-mot/erdos1173 at cb696ea58bb3a850dffa578944b9546c9e820972, archive member Challenge.lean.
Target Erdos1173.under_GCH.

# wiki/problems/set_theory/E1173/_index.md

**Statement.** Assume the generalised continuum hypothesis. Let

$$
f: \omega_{\omega+1}\to [\omega_{\omega+1}]^{\leq \aleph_\omega}
$$

be a set mapping such that

$$
\lvert f(\alpha)\cap f(\beta)\rvert <\aleph_\omega
$$

for all $\alpha\neq \beta$. Does there exist a free set of cardinality
$\aleph_{\omega+1}$?

# wiki/problems/set_theory/E1173/claims/2026_12_05_gomez_motwani.md

**Claim.** Under $2^{\aleph_\omega}=\aleph_{\omega+1}$ Gomez and Motwani
claim a set mapping satisfying the size and intersection bounds of
[[problems/set_theory/E1173/_index|Problem 1173]]
such that every $Y$ of size $\aleph_{\omega+1}$ contains $x<\alpha$ with
$x\in f(\alpha)$. This gives a negative answer under GCH.

# library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/theorem_1.md

**Statement.** The
[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/_index|December manuscript]]
(p. 1) assumes $2^{\aleph_\omega}=\aleph_{\omega+1}$. It claims a mapping
$f:\omega_{\omega+1}\to[\omega_{\omega+1}]^{\le\aleph_\omega}$ avoiding
its argument with $|f(\alpha)\cap f(\beta)|<\aleph_\omega$ for distinct
$\alpha,\beta$. Each $Y$ of size $\aleph_{\omega+1}$ contains $x<\alpha$
with $x\in f(\alpha)$.
