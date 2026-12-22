# Problem 1212

Frozen on 22 December 2026 at 04:56:46 UTC. The contract was
`docs/verification.md`. The Statement, Formulation and Claim
extracts follow. No native claim is a premise.

## wiki/problems/primes/E1212/_index.md

**Statement.** Let $G$ be the graph with vertex set those pairs $(x,y)\in
\mathbb{N}^2$ with $\mathrm{gcd}(x,y)=1$, in which we join two vertices if the
differ in only one coordinate, and there by $\pm 1$.

Is there a path going to infinity on $G$, say $P$, such that for all $(x,y)\in
P$ both $\min(x,y)>1$ and at least one of $x$ or $y$ is composite?

**Formulation.** Erdős first asked the question without the composite condition
([Er80], printed p. 114; library card:
[[../library/number_theory/erdos_1980_survey_problems_combinatorial_number_theory/_index|erdos_1980_survey_problems_combinatorial_number_theory]]):
in a talk at Michigan State University Erdős asked whether there is an infinite
path through visible lattice points no coordinate of which is $1$, and offered a
prize for a proof. That question has the answer yes. The same evening Stewart
joined $(p_k,p_{k+1})$ to $(p_{k+1},p_{k+2})$, where $p_k$ is the $k$th prime,
by Chebyshev's theorem; the erdosproblems.com commentary writes the route out,
through $(p_k,p_{k+2})$, and it stays in the graph when no multiple of $p_k$
lies in $[p_{k+1},p_{k+2}]$, which holds for $k\ge4$ since then $p_{k+2}<2p_k$.
The path passes through the pairs $(p_k,p_{k+1})$, both of whose coordinates are
prime. Erdős then wrote that perhaps the question should have asked for a path
going to infinity that avoids the points both of whose coordinates are prime and
the points with a coordinate $1$; that is the Statement, since for coprime pairs
with both coordinates above $1$, avoiding pairs of primes is the same as having
a composite coordinate. The passage also asks for a monotone path, every step
increasing the distance from the origin, and for one that changes direction
after a bounded number of steps; the erdosproblems.com commentary repeats both
questions, which are not part of the Statement.

## wiki/problems/primes/E1212/claims/2026_09_06_li.md

**Claim.** The manuscript "Infinite paths in the composite-restricted
visible lattice" claims that the subgraph of $G$ induced on the coprime
pairs $(x,y)$ with $\min(x,y)>1$ and $x$ or $y$ composite contains an
infinite simple path, the affirmative answer to
[[problems/primes/E1212/_index|Problem 1212]], and more: for Lebesgue-almost
every $\alpha\in(4/3,5/3)$ there is such a path $(x_n,y_n)$ with
$x_n/y_n\to\alpha$.

## Written proof

Alex Chengyu Li, *Infinite paths in the composite-restricted visible
lattice*, dated 6 September 2026. The supplied `li.tex.txt` contained
the following ranges of the
[manuscript source](https://github.com/crabsatellite/erdos-1212-visible-lattice-path/blob/400001f0847afe36a26c588d34445210dbdc116e/paper/erdos1212_algebraic_corridors.tex).
The page numbers refer to the eight-page PDF in the same revision.

- Lines 1–21 and 23–28 give the setup, title, author and date.
- Lines 47–58 and 68–75 define the graph and state Theorem 1.1
  on p. 1. This includes the assertion about $x_t/y_t$ for almost
  every direction in $(4/3,5/3)$ and the existence consequence.
- Lines 97–519 give §§2–7, pp. 2–7. They include Lemma 2.1,
  the prime estimates, the crossing and interpolation arguments,
  the exceptional sets, the proof of Theorem 1.1 and Corollary 7.1.
- Lines 536, 541–544, 549–553, 567 and 571 supply references [2]
  and [4] on p. 8 and the bibliography and document delimiters.

## External premises

Section 2, p. 2, (2)–(3) and the accompanying text supply the prime
estimates and a uniform Jacobsthal bound for arbitrary sets of primes.
Li cites Vaughan (1977), p. 329, for the latter. The review treats
these as external statements.
The prime number theorem gives π(x) ∼ x/log x. Mertens' product theorem
gives the first product asymptotic there. A summable sequence of event
measures has null limsup. A finitely branching rooted tree of unbounded
depth contains an infinite branch.
