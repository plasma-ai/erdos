---
name: polynomials/arun_2026_unconditional_disproof_erdos_problem_1131/theorem_1
title: Theorem 1 on a fixed perturbation of the Legendre–Lobatto nodes
desc: |
  For a specific family of $n$ nodes, Arun claims a lower limit of at least
  $3-(73/24)\arctan(3/4)>1$ for $n(2-I)$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[polynomials/arun_2026_unconditional_disproof_erdos_problem_1131/_index|Arun]],
`paper.pdf` in v1.0.0, Theorem 1, p. 2. The integral is defined on p. 1.

## Statement

Write $P_j$ for the Legendre polynomial with $P_j(1)=1$. For $n\ge5$ put

$$
\omega_n=P_n-\frac89 P_{n-2}-\frac19 P_{n-4}.
$$

Arun claims that $\omega_n$ has $n$ simple real zeros
$-1=x_1<\cdots<x_n=1$. Let $l_k$ be the Lagrange basis at these zeros and
$I_n=\int_{-1}^1\sum_{k=1}^n l_k(x)^2\,dx$. The claimed estimate is

$$
\liminf_{n\to\infty}n(2-I_n)\ge
3-\frac{73}{24}\arctan\frac34>\frac{41047}{40960}>1.
$$

Consequently the minimum over all choices of nodes would be at most
$2-41047/(40960n)$ for all sufficiently large $n$.

**Proof pointer.** Section 2.1 uses the Legendre recurrence at zeros of
$P_{n-1}$ to locate the nodes. Section 2.2 uses orthogonality to express
$2-I_n$ in terms of two weighted sums of $\omega_n'(x_k)^{-2}$. In
Sections 2.3–2.4 the author uses Darboux's formula on compact interior
intervals, takes lower bounds by Riemann sums and evaluates the resulting
integrals.

**Formalization.** The file `lean1131/Erdos1131.lean` has 15 theorems
on arithmetic in steps 1, 2 and 4. For example,
`step1_legendre_recurrence_identity` assumes two relations on integers
and `step4_disproof_gt_one` checks the final rational comparison. These
statements leave the real-variable argument and the limiting estimate
outside the formalization.

**Read status.** Claims checked. Theorem 1 was read against the print,
with selected steps in Section 2 and selected Lean declarations. The proof
was not verified and the code was not built.

## Bears on

- [[../wiki/problems/polynomials/E1131/_index|Problem 1131]] asks for the
  exact minimum and a proposed asymptotic. This bound would exclude the
  proposed coefficient $1$ without determining the minimum.
