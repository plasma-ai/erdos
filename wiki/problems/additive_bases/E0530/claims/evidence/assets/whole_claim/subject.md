# Problem 530, second question only

Frozen 22 December 2026 at 05:23:49 UTC. The extracts below preserve
the wording supplied to the readers. The complete mathematical subject
includes the [written reconstruction](derivation.md) of the argument
by gus. The contract was docs/verification.md as read that day.

## wiki/problems/additive_bases/E0530/_index.md

**Statement.** Let $\ell(N)$ be maximal such that in any finite set $A\subset
\mathbb{R}$ of size $N$ there exists a Sidon subset $S$ of size $\ell(N)$ (i.e.
the only solutions to $a+b=c+d$ in $S$ are the trivial ones). Determine the
order of $\ell(N)$.

In particular, is it true that $\ell(N)\sim N^{1/2}$?

## wiki/problems/additive_bases/E0530/claims/2026_11_27_gus.md

**Claim.** For some $\delta>0$ and arbitrarily large $N$, there are
$N$-element sets of reals in which every Sidon subset has size less than
$(1-\delta)\sqrt N$. The solver gus thus claims
$\liminf_{N\to\infty}\ell(N)/\sqrt N<1$ in
[[problems/additive_bases/E0530/_index|Problem 530]].

**Covers.** This would disprove $\ell(N)\sim\sqrt N$, the second question.
It gives neither a sharp constant nor a new determination of the order.

## Scope and sources

The commission was to try to refute the full written proof and its
application to the fixed loss above, with repeated summands permitted.
The order question was excluded.

The optional references were static copies of the unversioned
[solution by gus](https://conjectures.io/results/b03bcd66-f923-4d67-a866-76f87400bb8c/solution)
and lines 159–173 of the companion
[Statements.lean](https://github.com/conjectures-io/conjectures-tasks/blob/f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8/staged/historical-open-20261023/statements/Statements.lean#L159-L173).
These identify the construction and conventions. Neither supplies a
mathematical premise. The readers were given no other proof or assessment.
