# Problem 260

Frozen on 22 December 2026 at 04:37:38 UTC. No native L-claims are
consumed. Formalizations are outside scope.

## wiki/problems/irrationality/E0260/_index.md

**Statement.** Let $a_1<a_2<\cdots$ be an increasing sequence such that
$a_n/n\to \infty$. Is the sum

$$
\sum_n \frac{a_n}{2^{a_n}}
$$

irrational?

## wiki/problems/irrationality/E0260/claims/2026_06_23_wang_grau_ribas.md

**Claim.** Let $S\subseteq\mathbb N$ be infinite and suppose
$\sum_{n\in S}n/2^n$ is rational with denominator $Q$. Then there is a constant
$c_Q>0$, depending only on $Q$, such that every sufficiently large dyadic block
$(X,2X]$ contains at least $c_QX$ elements of $S$. Consequently, for every
increasing sequence $a_1<a_2<\cdots$ of positive integers with $a_n/n\to\infty$
the series $\sum_n a_n/2^{a_n}$ is irrational, since such a sequence has
$o(X)$ terms in every block $(X,2X]$: the question of
[[problems/irrationality/E0260/_index|Problem 260]] has the answer yes.

## Written proof and premises

Han Wang, Positive dyadic density for rational weighted binary
expansions, https://arxiv.org/pdf/2606.24972v3, 17 July 2026.
Use wang.pdf, §§1–9 and all appendices. Only the process declaration
on p. 24 is omitted. The target is Theorem 1.1 and Corollary 1.2 in
this edition. The local claim filename identifies the initial joint
posting. The assigned edition has one author. Take positive integer
indices and dyadic scales X = 2^L. Include the dependence on Q and
the passage to the irrationality assertion. No polynomial extension
or other bases are assigned. The earlier criteria cited in the
introduction are background.
