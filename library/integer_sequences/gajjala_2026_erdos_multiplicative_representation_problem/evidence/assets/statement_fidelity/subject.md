# Mathematical subject for Problem 796

Packet frozen 2026-12-22T04:24:08Z.
The guide is docs/verification.md as read at that time.

Source repository rishigajjala/erdos-796-lean at
37f72e245ffec2bc31326d2388547f05ab02f13c.
Project root ., solution module Erdos796.FullProof,
toolchain leanprover/lean4:v4.30.0. The comparison inputs are
evidence/assets/comparator/Challenge.lean and
evidence/assets/comparator/comparator.json relative to the source card.
The challenge contains proof placeholders.

Erdos796.erdosProblem796

Erdos796/FullProof.lean, line 33.

## Definitions in the source project

- Erdos796/Core.lean, lines 19, 26–27, 30–31, 36–38
- Erdos796/Statement.lean, lines 22–23, 26–27, 30–34, 38–39

Source wiki/problems/integer_sequences/E0796/_index.md lines 25–35

**Statement.** Let $k\geq 2$ and let $g_k(n)$ be the largest possible size of
$A\subseteq \{1,\ldots,n\}$ such that every $m$ has $<k$ solutions to $m=a_1a_2$
with $a_1<a_2\in A$.

Is it true that

$$
g_3(n)=\frac{\log\log n}{\log n}n+(c+o(1))\frac{n}{\log n}
$$

for some constant $c$?

Source wiki/problems/integer_sequences/E0796/_index.md lines 38–39

A representation is an unordered pair $a_1<a_2$ of
distinct members with $a_1a_2=m$; squares $a^2$ are not representations.

Source wiki/problems/integer_sequences/E0796/_index.md lines 48–52

erdosproblems.com says the question is only implicit in Erdős's 1969 remark that
his second-order bounds for $u_3(n)$ might be sharpened, and that Erdős printed
those bounds, and so the question, with the denominator $(\log n)^2$ in the
second term; erdosproblems.com prints $\log n$, reading the printed $(\log n)^2$
as a typo repeated through the display.

Source wiki/problems/integer_sequences/E0796/claims/2026_07_15_gajjala.md lines 38–48

The claim answers
the question yes: there is a constant $c$, between $1$ and $15$, with

$$
g_3(n)=\frac{n\log\log n}{\log n}+(c+o(1))\frac{n}{\log n},
$$

and the repository's README states it as $c=1+M+\Gamma$, with $M$ the
Meissel–Mertens constant and $\Gamma$ a variational constant defined by
what the README calls the compatible-cofactor problem, together with
the bounds $4/15\le\Gamma<13$ and $M<933/1000$.

## Proposed result statement

library/integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/erdos_problem_796.md

For each positive integer $n$, let $g_3(n)$ be the maximum size of
a subset of $\{1,\ldots,n\}$ with at most two representations
of any number as a product of two distinct members in strictly
increasing order. There exists a real constant $c$ such that

$$
g_3(n)=\frac{n\log\log n}{\log n}+(c+o(1))\frac{n}{\log n}
$$

as $n$ tends to infinity through the positive integers.
