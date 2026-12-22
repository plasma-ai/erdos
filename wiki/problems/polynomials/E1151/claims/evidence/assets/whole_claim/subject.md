# Problem 1151

Frozen 2026-12-22 04:22:08 UTC. No native L-claims are consumed.

## wiki/problems/polynomials/E1151/_index.md

**Statement.** Given $a_1,\ldots,a_n\in [-1,1]$ let

$$
\mathcal{L}^nf(x) = \sum_{1\leq i\leq n}f(a_i)\ell_i(x)
$$

be the unique polynomial of degree $n-1$ which agrees with $f$ on $a_i$ for
$1\leq i\leq n$ (that is, the Lagrange interpolation polynomial).

Let $a_i$ be the set of Chebyshev nodes. Prove that, for any closed $A\subseteq
[-1,1]$, there exists a continuous function $f$ such that $A$ is the set of
limit points of $\mathcal{L}^nf(x)$.

**Formulation.** The erdosproblems.com commentary is unsure whether the
Statement is meant at a fixed point. Erdős's sources read it at one. The booklet
[Va99, 2.41] that erdosproblems.com follows recalls his divergence theorem at
$x_0=\cos(\pi p/q)$ with $p\equiv q\equiv1\pmod 2$. His survey [Er67, p. 68]
says that his 1943 corrections state, without proof, that at such a point every
closed set is the set of limit points of $\mathcal{L}^nf(x_0)$ for some
continuous $f$. This page reads the Statement so: at a fixed $x_0=\cos(\pi p/q)$
with $p,q$ odd, for every closed $A\subseteq[-1,1]$ as erdosproblems.com states,
the empty set meaning $\lvert\mathcal{L}^nf(x_0)\rvert\to\infty$.

## wiki/problems/polynomials/E1151/claims/2026_04_30_chojecki.md

**Claim.** For $f\in C[-1,1]$ let $L_nf$ interpolate $f$ at the $n$ roots of
$T_n$. For a fixed $x_0\in[-1,1]$ let $C_{x_0}(f)$ be the set of finite real
cluster values of $L_nf(x_0)$, so that $C_{x_0}(f)=\emptyset$ means
$\lvert L_nf(x_0)\rvert\to\infty$. Theorem 1.1 of the note
*Chebyshev–Lagrange limit sets and the variants of an Erdős problem* (dated
29 April 2026, no byline, hosted at ulam.ai) states two things: (a) for every
$x_0$ and every nonempty closed $A\subseteq[-1,1]$, some continuous $f$ has
$C_{x_0}(f)=A$; (b) some $f$ has $C_{x_0}(f)=\emptyset$ exactly when
$x_0=\cos(\pi\alpha)$ with $\alpha$ rational of odd denominator. The note
proves (a) and the negative direction of (b) (Section 6). The positive
direction of (b) is Erdős's divergence theorem of 1941 with his 1943
corrections. At Erdős's points $x_0=\cos(\pi p/q)$ with $p,q$ odd, (a) and
(b) give every closed $A\subseteq[-1,1]$, the empty set included. That is
[[problems/polynomials/E1151/_index|Problem 1151]] as its Formulation reads
it. Section 7 shows that two other readings fail. The points with a nonempty
cluster set always include a dense set, so no proper closed set is the set of
such points (Theorem 7.1). No $f$ has $C_x(f)=\{-1,1\}$ at every $x$
(Proposition 7.2).

## Written proof

[Unsigned note of 29 April 2026](https://ulam.ai/research/erdos1151.pdf),
posted by Przemek Chojecki, supplied as note.pdf, pp. 1–9.
The subject is Theorem 1.1(a) and (b), §§1–6 and their application
to the fixed point formulation. Section 7 treats separate readings.
Use degree at most n−1 and the roots of the Chebyshev polynomial.

## External premises

- [Erdős 1941](https://users.renyi.hu/~p_erdos/1941-02.pdf) p. 309 gives
  the nodes and original statement. Use the corrected theorem on
  [Erdős 1943](https://combinatorica.hu/~p_erdos/1943-03.pdf) p. 647,
  absolute divergence for odd numerator and denominator. The two first
  pages were supplied as erdos1941-1.pdf and erdos1943-1.pdf.
  The reflection argument is in §1.
- Section 6 cites Cassels [1] for the Minkowski approximation step.
  For irrational α the required special case is infinitely many positive
  n with distance from nα to the nearest half-integer at most C/n.
  The book was unavailable to the reviewer and grader.
