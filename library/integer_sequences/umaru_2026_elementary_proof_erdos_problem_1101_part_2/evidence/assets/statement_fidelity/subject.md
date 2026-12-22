# Mathematical subject for Problem 1101

Frozen 2026-12-22T02:51:25Z.

Registry PALOMAR-2026-12-05-000020-v1. Repository hhmm-umr/erdos-1101-part2 at cc6a6826c675424a3ab8912d3ec8eb3bec2aed67. Archive member Challenge.lean.

Targets Erdos1101.erdos_1101.parts.ii.

Source wiki/problems/integer_sequences/E1101/_index.md lines 25–42

**Statement.** If $u=\{u_1<u_2<\cdots\}$ is a sequence of integers such that
$(u_i,u_j)=1$ for all $i\neq j$ and $\sum \frac{1}{u_i}<\infty$ then let
$\{a_1<a_2<\cdots\}$ be the sequence of integers which are not divisible by any
of the $u_i$. For any $x$ define $t_x$ by

$$
u_1\cdots u_{t_x}\leq x< u_1\cdots u_{t_x}u_{t_x+1}.
$$

We call such a sequence $u_i$ good if, for all $\epsilon>0$, if $x$ is
sufficiently large then

$$
\max_{a_k<x} (a_{k+1}-a_k) < (1+\epsilon)t_x \prod_{i}\left(1-\frac{1}{u_i}\right)^{-1}.
$$

Is there a good sequence such that $u_n< n^{O(1)}$? Is there a good sequence
such that $u_n\leq e^{o(n)}$?

Source wiki/problems/integer_sequences/E1101/claims/2026_12_04_umaru.md lines 31–33

**Claim.** Nakamoto Umaru claims that there is a good sequence $u$ as in
[[problems/integer_sequences/E1101/_index|Problem 1101]] with
$\log u_n=o(n)$, hence $u_n\le e^{o(n)}$.

Source library/integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/erdos_1101_parts_ii.md lines 12–27

**Statement.** In
[[integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/_index|Umaru's development]],
`Erdos1101/Main.lean`, line 286, `Erdos1101.erdos_1101.parts.ii` states
that some strictly increasing pairwise coprime sequence $u$ of natural
numbers has summable reciprocals, $\log u_n=o(n)$ and the following property.
Write $a_k$ for the increasing enumeration of the natural numbers divisible
by none of the $u_i$, $\delta=\prod_i(1-1/u_i)$ and $t_x$ for the greatest
$k$ with $\prod_{i<k}u_i\le x$, counting indices from zero. For every
$\epsilon>0$, for all sufficiently large natural $x$ and every $k$ with
$a_k<x$,
$$
a_{k+1}-a_k<(1+\epsilon)t_x/\delta.
$$
These are the conditions in `IsGood` of `Erdos1101/Defs.lean`, with the
growth condition added as in
[[../wiki/problems/integer_sequences/E1101/_index|Problem 1101]], part two.
