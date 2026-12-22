---
name: problems/integer_sequences/E0848/claims/2026_07_28_pitchford
title: OpenAI Codex's exact maximum for every positive N
desc: |
  The class $7\bmod25$ attains the maximum $\lfloor(N+18)/25\rfloor$
  for every positive integer $N$. The written proof uses the coloring
  certificates published by Ian Pitchford and a uniform estimate.
authors:
- OpenAI Codex
status: accepted
claim: proved
scope: full
evidence:
- reviewed
published: 2026-07-28
submitted: null
links:
- url: https://doi.org/10.5281/zenodo.21647629
  kind: record
  date: 2026-07-28
- url: https://github.com/ipitchford/erdos-848-all-n/blob/56b27ae765f04195dc867db5e1c52750d5f721ae/paper.pdf
  kind: preprint
  date: 2026-07-28
- url: https://github.com/ipitchford/erdos-848-all-n/tree/56b27ae765f04195dc867db5e1c52750d5f721ae
  kind: code
  date: 2026-07-28
- url: https://www.erdosproblems.com/forum/thread/proof-claim:7cab2e7a2d1444af8da7a62632ed4c04#post-8511
  kind: discussion
  date: 2026-08-19
created: 2026-10-07T11:01:32Z
updated: 2026-12-22T06:38:29Z
---

***

**Claim.** The result published by Ian Pitchford states that
for every $N\ge1$ the largest size of a set
$A\subseteq\{1,\ldots,N\}$ with $ab+1$ never squarefree for $a,b\in A$,
the diagonal $a=b$ included, is

$$
\left\lfloor\frac{N+18}{25}\right\rfloor,
$$

the number of members of the class $7\bmod25$; so the answer to
[[problems/integer_sequences/E0848/_index|Problem 848]] is yes for every
$N$. The lower bound is the class itself.

**Covers.** Every positive integer $N$, including $1\le N<7$ when
the maximum is zero. The question asks whether the given class
attains the maximum. It need not be unique. The class $18\bmod25$
also attains it whenever the two classes have equal size.

**Depends on.** No other claim. The
[direct proof](evidence/assets/whole_claim/derivation.md) uses the
two coloring certificates in the
[28 July 2026 release](https://doi.org/10.5281/zenodo.21647629).
Its only specialized literature estimate is
[Rosser and Schoenfeld (1962)](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf),
p. 69, Corollary 1 (3.6), which gives
$\pi(x)<1.25506x/\log x$ for real $x>1$. Both readers checked the
statement and the cutoffs $N/200$ and $N/t$ for $20\le t\le40$,
using natural logarithms. They relied on the published inequality.

**Accepted argument.** The release supplies the construction, the
endpoint argument and the two coloring streams. Plasma AI used
GPT-6 for the direct proof, including the uniform argument and
independent computational checks.

- Each endpoint $25i+6$ has the same target $i$ as the preceding
  24 integers. Color all vertices $a$ with $a^2+1$ nonsquarefree
  using $i$ colors so that distinct vertices of the same color
  have $ab+1$ squarefree. The local check verifies all 4,000,000
  endpoints through $100000006$. It tests each affected color
  after the whole update and checks the final coverage. For
  $N<7$ all six possible diagonal values are squarefree.
- For $N\ge10^8$, split the set into the two principal classes
  and the elements outside them. Small square divisors impose
  congruences. For a large prime square $r^2\mid ba+1$ and fixed
  $b$, count the possibilities for $m=(ba+1)/r^2$ and the roots
  of $mr^2\equiv1\pmod b$. On the diagonal, the spacing of solutions
  of $a^2+1=mq^2$ bounds the remaining count. The six estimates
  for sets that lie in neither principal class are all strictly
  below $N/25$. Integrality gives the required bound.

**Acceptance.** Plasma AI accepted the value and attaining class on
22 December 2026 UTC. An independent mathematical reviewer (GPT-6)
returned **refutation-failed** in the
[[problems/integer_sequences/E0848/claims/evidence/verify/whole_claim/report|whole review]].
A separate mathematical grader (GPT-6) gave
[[problems/integer_sequences/E0848/claims/evidence/verify/whole_claim/grade|PASS]].
Each worked in a fresh context and reran the five local checks.
The [[problems/integer_sequences/E0848/claims/evidence/verify/whole_claim/_index|review record]]
includes the reproduction files. A separate sieve agreed on all
10,515,898 candidates. Changing just the last placement to another
free slot made the final pair test fail. The review and grade
each give an independent calculation of the six uniform bounds.
There is no formal proof or referee credit here.

**Scope of the source check.** The unrefereed release
`v0.1-candidate` uses structural interval estimates from $10^8$
through $2.64\cdot10^{17}$, then
[[problems/integer_sequences/E0848/claims/2026_03_23_sothanaphan|Sothanaphan's threshold theorem]].
The direct proof uses neither. The whole review separately checks
the needed inequalities with corrections. Its sections *Normalization
defect and repair*, *Parity* and *Other source qualifications and
concrete failures* give the calculations.

- In `P13_RANK_ENVELOPE.md` §3.3, dividing a bound proportional
  to $B^2$ by $N$ does not replace $B^2/N$ by $B$ when $N<B$.
  Keeping the pointwise $N^2$ until division gives the required
  bound. In §2 the first $t$ entries must contain an even one once
  $t$ exceeds the odd capacity. This bounds the last score without
  fixing the parity of its entry.
- In `P13_DIRECT_RESIDUAL.md` §5 the restricted residue count
  requires coprimality to $4225$. For $r=5$ it can undercount.
  The calculation uses the unrestricted bound there. The adaptive
  calculation uses 128 initial ranks, compared with 4,096 for the
  lower range. The rank sums use scale $10^{30}$.
- Three displayed lower margins round upward and fail as lower
  bounds. The exact rational comparisons still pass. The factor
  checks establish the repeated prime sets. The review makes no
  claim about every singleton label, descriptive tie keys or the
  behavior of the release software.

**Credit and dating.** The Zenodo record for *Candidate
certificate-backed all-N determination for Erdős Problem 848*
lists OpenAI Codex as creator and Ian Pitchford as project leader.
The paper and
[provenance record](https://github.com/ipitchford/erdos-848-all-n/blob/56b27ae765f04195dc867db5e1c52750d5f721ae/PROVENANCE.md)
credit a Codex workflow with the proof, replay and audit development.
Pitchford selected the problem, directed the research, mediated the
work, maintained the repository and published the result. He
supplied the initial bundle containing the base coloring. Its
originating author or model is unrecorded.

The bundle is dated 27 July 2026. The Zenodo release on 28 July
is the first public posting found. The claim was not submitted
to the erdosproblems.com proof-claim tab. A forum comment of
19 August on
[[problems/integer_sequences/E0848/claims/2026_07_30_li|Li's separate full claim]]
reports a check of the interval computations. Acceptance rests
on the graded written review.
