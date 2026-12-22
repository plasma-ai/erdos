---
name: integer_sequences/tripodo_2026_two_sites_per_input/evidence/verify/statement_fidelity/grade
title: "Problem 708 — Grade of the statement-fidelity review"
desc: |
  Grade for Problem 708. These targets answer the modified question with an
  upper bound on the size. They do not assert that the witness has a
  prescribed size.
created: 2026-12-22T02:42:06Z
updated: 2026-12-22T02:42:06Z
---

# Problem 708 — Grade of the statement-fidelity review

***

**PASS** for [report.md](report.md), examined 2026-12-22 02:31 UTC. I accept
**refutation-failed** for both registered targets on statement fidelity.
They suffice for the full Claim and both bounds in the modified Statement.
The original Statement requires a uniform exact size whose existence
these bounds do not establish.

## Subject and independence

I was the independent grader (GPT-6), distinct from the author and
the independent reviewer (GPT-6). I worked in a fresh, isolated context
and had no part in constructing the subject or report. The allowed and
actual read set was `verification.md`, `subject.md`, `Challenge.lean`
and `report.md` for Problems 611, 670 and 708. Only the 708 inputs enter
this judgment. I saw no proof material, private arguments, prior grades
or outside sources. The reviewer's account records separate isolation,
the three supplied inputs per problem and no excluded exposure. I find
no independence defect.

The subject frozen 2026-12-22 at 02:23 UTC identifies `Challenge.lean`
in `PALOMAR-2026-12-14-000021-v1`. I checked the definitions
`Erdos708.window`, `Erdos708.HasProductCover`,
`Erdos708.HasCoveringSize`, `Erdos708.g` and both targets against the
supplied `cover` Statement, Claim and both versions of Problem 708.

## Checks on the verdict

- `Erdos708.Unrestricted.cover` says that $2n$ suffices for every
  natural $n$. Each input has exactly $n$ distinct naturals at least
  two. The natural start $s$ ranges over all nonnegative integers.
  The witness may depend on both input and start. For $m=\max A$ the
  closed interval $[s+1,s+m]$ has $m$ positions, and the finite subset
  has at most $2n$ members. The input product divides the selected
  product, with multiplicities intact. For example, with $A=\{2,4\}$
  a singleton of value four would meet both individual divisibility
  tests but fails the actual product test. The empty input has supremum
  zero, empty window and empty witness, giving $1\mid1$.
- `Erdos708.Unrestricted.two_n` bounds the natural infimum of all
  sufficient budgets by $2n$ for every $n$. The direct target supplies
  an element of that set. Well-ordering then gives a sufficient minimum.
  The report correctly checks nonemptiness separately, since the natural
  infimum of the empty set would also satisfy the numerical inequality.

The Claim allows $1$ in the input, a width $W$ above the maximum and
integer blocks of either sign. Removing $1$ leaves the product unchanged
and a new size $r\le n$. If nothing remains the empty witness works.
Otherwise a block containing zero admits $\{0\}$ within budget. A negative
block reflects to positive integers, and reflection back multiplies a
selected product by a unit. In a positive block the first $\max A'$
terms form a valid window for the remaining input $A'$. This yields
at most $2r\le2n$ terms. Restricting the Claim back to the prescribed
positive windows gives the direct target, with the empty case as above.

## Exact size and limits

For $n\ge1$ any sufficient budget is positive. Thus the same sign and
zero argument transfers a sufficient budget unchanged to arbitrary
integer blocks for the modified problem. Write $g_{\le}(n)$ for its
minimum. The input $\{2,\ldots,n+1\}$ forces a uniform exact size $h$
to satisfy $h\le n+1$, and any such solution requires
$g_{\le}(n)\le h$. Conversely every window has at least $n+1$ places.
If $g_{\le}(n)\le n+1$, every cover within that minimum budget can be
padded to the minimum itself, preserving divisibility. This verifies
the report's precise additional condition for existence.

For $n=2$ the window $\{1,2,3\}$ cannot hold four terms. This defeats
padding to $2n$ and leaves the possibility of a smaller uniform exact
size open. The modified asymptotic bound follows with zero error. The
report correctly confines both conclusions to their respective scopes.

The report supplies the required comparison, checklist, attacks and
assumptions. No outside theorem or computation enters the deductions.
I assessed statement meaning and sufficiency only. I made no check of
proofs, builds or replay and assign no tier.
