# Mathematical subject for Problem 776

Packet frozen 2026-12-22T04:24:08Z.
The guide is docs/verification.md as read at that time.

Source repository mthiim/erdos_776 at
1ca43203123642edaac45bf00b6fc333c848b4c9.
Project root ., solution module Erdos776.Uniform.LowerWindow.PhaseAssembly,
toolchain leanprover/lean4:v4.30.0. The comparison inputs are
evidence/assets/comparator/Challenge.lean and
evidence/assets/comparator/comparator.json relative to the source card.
The challenge contains proof placeholders.

Erdos776.Uniform.isErdosThreshold_of_ge_378

Erdos776/Uniform/LowerWindow/PhaseAssembly.lean, lines 236–237.

Erdos776.Uniform.extremalOccupiedLevels_eq_middle_iff

Erdos776/Uniform/GlobalThreshold.lean, lines 47–49.

## Definitions in the source project

- Erdos776/Combinatorics/Antichain.lean, lines 19, 22–23, 26–27
- Erdos776/Uniform/OccupiedLevels.lean, lines 17–18, 25–27, 337–339
- Erdos776/Uniform/GlobalThreshold.lean, lines 17–21, 82–84

Source wiki/problems/set_systems/E0776/_index.md lines 24–38

**Statement.** Let $r\geq 2$ and $A_1,\ldots,A_m\subseteq \{1,\ldots,n\}$ be
such that $A_i\not\subseteq A_j$ for all $i\neq j$ and for any $t$ if there
exists some $i$ with $\lvert A_i\rvert=t$ then there must exist at least $r$
sets of that size.

How large must $n$ be (as a function of $r$) to ensure that there is such a
family which achieves $n-3$ distinct sizes of sets?

**Formulation.** erdosproblems.com asks how large $n$ must be as a function of
$r$ without saying whether the exact threshold or an estimate of it is wanted,
and its curator wrote in the thread on 10 April 2026 that the problem was
loosely phrased. The source, as Problem 1.1 of [HeTa26b] quotes it, defines
the threshold $n_0(r)$, beyond which $n-3$ distinct sizes are always
achievable, and asks for estimates of $n_0(r)$; this page reads the question
that way.

Source wiki/problems/set_systems/E0776/claims/2026_07_17_thiim.md lines 32–40

**Claim.** Call a family of subsets of $\{1,\ldots,n\}$ admissible for $r$
when no member contains another and every size that occurs among its members
occurs at least $r$ times, and let $n_0(r)$ be the least $N$ such that for
every $n>N$ some admissible family has exactly $n-3$ distinct sizes. The
manuscript states that

$$
n_0(r)=2r+4\quad(4\le r\le 10),\qquad n_0(r)=2r+5\quad(r\ge 11).
$$

Source library/set_systems/he_2026_erdos_trotter_problem_antichains_multiplicity_each/definition_1_3.md lines 17–30

For integers $n\ge1$ and $r\ge1$ and a family $\mathcal F\subseteq 2^{[n]}$,
the paper writes $S(\mathcal F)$ for the set of sizes $|A|$, $A\in\mathcal F$,
and $\mathcal F_t$ for the members of size $t$ ($t=0,1,\ldots,n$). The family
is an *$r$-multiplicity antichain* when no member is a proper subset of
another member and $|\mathcal F_t|\ge r$ for every $t\in S(\mathcal F)$; and

$$
g(n,r)=\max\{|S(\mathcal F)| : \mathcal F\subseteq 2^{[n]}\text{ an }r\text{-multiplicity antichain}\}
$$

is the largest number of distinct sizes such a family can realize (p. 2).

**Definition 1.3**, p. 2: for an integer $r\ge2$, $n_0(r)$ is the smallest
integer $n_0$ such that $g(n,r)=n-3$ for every integer $n>n_0$.

## Proposed result statement

library/set_systems/thiim_2026_leanified_proof_erdos_problem_776/is_erdos_threshold_of_ge_378.md

Let $g(n,r)$ be the maximum number of distinct sizes in an antichain
on $n$ elements having at least $r$ members of each size present.
For every integer $r\ge378$, the least nonnegative integer $N$ such
that $g(n,r)=n-3$ for every integer $n>N$ is $2r+5$.

For integers $r\ge4$ and $n\ge r+1$, equality $g(n,r)=n-3$ is
equivalent to the existence of such an antichain with exactly $n-3$
distinct sizes.
