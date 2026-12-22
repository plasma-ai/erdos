---
name: problems/unit_fractions/E0289/claims/evidence/verify/whole_claim/grade
title: "Problem 289 · Grade of the joint Theorem 1 review"
desc: |
  Grade for Problem 289. The proof gives separated intervals of two, three or
  four elements.
created: 2026-12-22T04:21:50Z
updated: 2026-12-22T04:21:50Z
---

# Problem 289 · Grade of the joint Theorem 1 review

***

**PASS** for `report.md`. I accept **refutation-failed** for the whole of
Theorem 1 and its affirmative answer to the separated-interval question in
`subject.md`. The report meets the whole-claim contract in `verification.md`,
including its Erdős-specific checklist. No correction is required.

## Subject and independence

Graded 2026-12-22 at 04:18:25 UTC by a fresh independent mathematical grader
(GPT-6), distinct from the authors and the adversarial reviewer (GPT-6).
I had no role in developing the proof or writing the report. My only
mathematical inputs were this packet.

The subject was frozen 2026-12-22 at 04:11:24 UTC. I compared the report
with the Statement and Formulation from
`wiki/problems/unit_fractions/E0289/_index.md`, lines 25–38, as supplied in
`subject.md`, and with `erdos_289_CLT_proof.tex`, lines 37–289, and
the text of `erdos_289_CLT_proof.pdf`, pp. 1–4, release v2.0-clt-certificate.
I also read the five source excerpts and the grading rules.

The reviewer identifies the freeze, examination time, charge to refute,
permitted and actual reading, absence of authorship or prior work on the
argument, unchanged subject and absence of excluded exposure. The shared
model designation in the manuscript credit and the review does not imply
shared context. The packet gives no indication of such contact or of prior
verdicts reaching the reviewer. I accept the independence record.

## Contract and sources

The restatement preserves one fixed finite set and threshold before the
choice of any sufficiently large integer count, inclusive lengths two to
four, lower endpoint at least two, a missing integer between consecutive
blocks and exact sum one. Dropping the extra restrictions gives the full
question. The historical excerpt (Erdős and Graham, p. 34) supplies the
inclusive convention and strict endpoint inequality. The report correctly
takes separation from the frozen Formulation.

All ten checklist items have explicit findings. The report rederives three
vulnerable steps, challenges the simultaneous allocation and count argument,
and records the scope of its verdict. There is no native claim dependency,
pending grade, batch ordering, computation or formal proof to check.

- Dusart, pp. 2 and 9, Theorem 6.9 (6.5),
  gives precisely the stated lower bound for $x\ge599$ and upper bound
  for $x>1$, counting primes at most $x$. For large $q$ the reviewer's
  weaker constants at $q/16$ and $q/64$ leave leading coefficient
  $1/16-2/64=1/32$ on $q/\log q$. Subtracting two covers an upper
  endpoint prime and the excluded $p$. This independently supplies the
  estimate cited in the proof.
- Hall, pp. 26–27, §2 and Theorem 1,
  explicitly permits repeated sets. Even a partial selection of copies
  has the neighborhood of its underlying stages. Counting incidences
  **before** copying gives at least $\sum_q 9s(q)/3$ neighbors over
  those stages, enough for all their copies. Finite cutoffs suffice.

## Mathematical checks

1. The carrier argument covers both signs and powers of two. A bad
   $b$-power forces $T=jb$, $j<64$. After division by a solution the
   quadratic has at most four roots, including modulo $2^\alpha$.
   For odd $p$ the additional two-power obstruction leaves at most eight
   choices of $T$ and at most one $b$ per choice and sign. The bound of
   four carriers per coefficient follows from $(q/64)^3>q^2$ eventually.
   Keeping the upper half gives the uniform lower bound for centers.
   Since $p\nmid m$ and $m<q$, the largest prime power dividing $qm$
   is $q$. Thus the three possible positions near a center give at
   most three stages, as required for Hall.
2. In the character sum, multiplication by $t$ has fibers of size at
   most $g=(t,n)$ and no zero image on units. The open end intervals
   catch at most $N/2$ inputs, even with maximal fibers. The remaining
   factors give exponent $-N^3/(16n^2)$, sufficient uniformly at
   $N=\lceil n^{3/4}\rceil$. Covering modulo $q$ before projection
   avoids a false distinctness assumption modulo $p$. The companion and
   the difference $m^{-1}/q-1/(qm)$, with inverse taken modulo $q$,
   vanish in the quotient, and $1/q$ generates it.
3. The coarse offsets $0,15,28,43,55$ and endpoint $60$ leave a
   remainder strictly below $1/4$ even at a maximal gap. After scaling by
   $K$ the quotient and remainder on division by $M$ fit the two binary
   chains. Extensions preserve the count. A conflict requires
   $a-4\le h\le a+2$, including adjacency. The enlarged band still
   has endpoint ratio $O(\log q)$, giving a uniform $O(\log\log q)$
   loss per chain. The remaining initial supports cost $O(B^{3/4})$.
   These bounds permit choosing $B$ first, with enough centers and a
   summable weight bound independent of subsequent chain lengths.
4. For $u+s\le k\le v+2s$, the choice $r=\max(0,k-v)$ leaves
   $k-r\in[u+s,v]$. Every correction count from zero to $s$ therefore
   leaves a valid old count for the required old residue, including both
   endpoint cases. The old width is at least $s$, so the new left endpoint
   is at most the old right endpoint. The initial width suffices by the
   next-power-of-two bound, which limits each new quota to twice the
   preceding one. Each update adds $s$ to the width, preserving this
   condition. The right endpoints diverge independently of the matching.
   Once the fixed translate enters the group, a finite
   cutoff covers each remaining count. The strict bounds $39/20$ for
   the initial weight and $1/20$ for the later tail turn residue zero
   into weight one by positivity. Only the three longer coarse choices
   and finitely many chain extensions can exceed length two.

This grade covers the frozen written proof and its application. It relies
on the two external statements at the depth of the supplied excerpts.
It does not certify their proofs, the earlier manuscripts, any live edition,
a formalization or subsequent changes to the subject.
