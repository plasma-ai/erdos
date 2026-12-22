# Problem 676

Frozen 2026-12-22 05:03:01 UTC. The review used `docs/verification.md`.
No native L-claims are consumed.

## wiki/problems/diophantine_problems/E0676/_index.md

**Statement.** Is every sufficiently large integer of the form

$$
ap^2+b
$$

for some prime $p$ and integer $a\geq 1$ and $0\leq b<p$?

## wiki/problems/diophantine_problems/E0676/claims/2025_09_19_zeraoulia.md

**Claim.** The preprint *Entropy-Sieve Methods and Energy Functionals in the
Erdős Problem [Er79] on Quadratic Prime Representations* claims that only
finitely many integers are not of the form $ap^2+b$ with $p$ prime, $a\ge1$
and $0\le b<p$, so that
[[problems/diophantine_problems/E0676/_index|Problem 676]] would have a
positive answer. Its Theorem 9.14 (p. 29) and Theorem 12.2 (p. 35) assume
the Elliott-Halberstam conjecture or "the Generalized Riemann Hypothesis for
Dirichlet L-functions" and conclude that the exceptions are finite.

## Written proof

Rafik Zeraoulia, *Entropy-Sieve Methods and Energy Functionals in
the Erdős Problem [Er79] on Quadratic Prime Representations*,
[Preprints.org v1](https://doi.org/10.20944/preprints202509.1804.v1),
22 September 2025. `zeraoulia.pdf` uses the printed pagination,
one less than the source PDF page numbers. It contains §1, the setup
of §5 and Lemma 5.1, §6.5 onward through §10.3 (omitting Remark 9.5
and §§9.3–9.4), §12 through Theorem 12.2 and the bibliography.

The subject is the claimed finiteness of the exceptional set under
the generalized Riemann hypothesis for Dirichlet $L$-functions (GRH),
including Theorems 9.14 and 12.2 and the route from the stated external
premise to the claim. The Elliott–Halberstam alternative, numerical
experiments, unconditional counting estimates unrelated to the
deduction and the author's other works are outside the review.

## External premises

- `dirichlet.md` gives the statement of `LFunction_eq_zero_re` and
  `DirichletLZerosOnLine` from Alpöge,
  [original edition](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005),
  20 November 2026, `src/Main.lean` and `src/Statements.lean`. Its scope
  is GRH for all Dirichlet characters. The statement and declaration
  are from `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re.md`
  and that card's `evidence/assets/statement_fidelity/extraction/04_l_function_eq_zero_re.txt`.
- Picard-Weibel and Guedj [14],
  [arXiv:2202.05568v1](https://arxiv.org/abs/2202.05568v1),
  11 February 2022, `pwg.pdf`, §3.1, equation (4) and the following
  inequality, p. 4, for the relative-entropy variational principle.
- Thorner and Zaman [15],
  [arXiv:2108.10878v2](https://arxiv.org/abs/2108.10878v2),
  21 September 2021, `tz.pdf`, equation (1.1), Theorem 1.1 and
  Corollary 1.4 on pp. 1 and 3. Dudek, Grenié and Molteni [16],
  [arXiv:1606.08616v1](https://arxiv.org/abs/1606.08616v1),
  28 June 2016, `dgm.pdf`, pp. 1–2, including Theorem 1.1 with
  Table 1 and Theorem 1.2. These are the sources cited for
  progression estimates in §9.
- Classical background includes Mertens' prime reciprocal sum
  $\sum_{p\le y}1/p=\log\log y+O(1)$ and the first Borel–Cantelli
  lemma, which gives measure zero for the limsup of events whose
  probabilities have finite sum.

## Dirichlet premise

The mathematical statement in `dirichlet.md` follows. The declaration
header is `theorem LFunction_eq_zero_re : DirichletLZerosOnLine`.
For the full definition see `src/Statements.lean` in the original
edition linked above.

For every integer $N\ge1$, every Dirichlet character $\chi$ modulo $N$ with
complex values and every complex $s$ with $0<\operatorname{Re}s<1$ and
$L(s,\chi)=0$, $\operatorname{Re}s=1/2$. Here $L(s,\chi)$ is Mathlib's
`DirichletCharacter.LFunction χ s`, the continuation of
$\sum_{n\ge1}\chi(n)n^{-s}$ for $\chi$ itself, so the statement covers every
character, primitive or not, and for $N=1$ the Riemann zeta function.
