---
name: problems/ramsey_theory/E0554/claims/2026_08_01_mysticflounder
title: McKenna's comparison for every fixed n at least four
desc: |
  Adam McKenna (mysticflounder) derives the zero limit for every fixed
  $n\ge4$ from the triangle bound of OpenAI and the cycle bound of
  Axenovich and coauthors. The written deduction is independently reviewed.
authors:
- Adam McKenna
status: accepted
claim: proved
scope: partial
evidence:
- reviewed
published: 2026-08-01
submitted: 2026-08-01
links:
- url: https://gist.github.com/flound1129/e986a2c564c3851b5e8203afd875d150/70d5a2ef179a2c1636bdd123294ac878f2bdcfa1#file-research-report-md
  kind: preprint
  date: 2026-08-01
- url: https://gist.github.com/flound1129/e986a2c564c3851b5e8203afd875d150/f72a1eba454efcc1674dfe69de335151c2a7eaa4#file-erdos-554-research-report-md
  kind: preprint
  date: 2026-08-02
- url: https://www.erdosproblems.com/forum/thread/554#post-8298
  kind: discussion
  date: 2026-08-01
created: 2026-10-07T10:45:01Z
updated: 2026-12-22T06:38:29Z
---

***

**Claim.** The research report *Erdős Problem #554: odd-cycle Ramsey
ratios versus triangles*, dated 1 August 2026 and revised 2 August 2026, a
GitHub gist in nine revisions from 2026-08-01T20:41Z to 2026-08-02T19:48Z
(the last revision is linked and is the one described), was linked from the
discussion thread of
[[problems/ramsey_theory/E0554/_index|Problem 554]] on 1 August 2026 by
the forum user mysticflounder, who is the claimant. Its main statement,
Section 4: "If the Chapter 9 lower bound and the ACJMR25 upper bound are
correct, then #554 holds for every fixed n ≥ 4." The two inputs are the
lower bound $R_k(K_3)\ge(ck^{1/3}/\log k)^k$ of Chapter 9, Theorem 1.1 of
OpenAI's 2026 report, and the upper bound
$R_k(C_{2n+1})\le(4n-2)^kk^{k/n}+1$ of Axenovich, Cames van Batenburg,
Janzer, Michel and Rundström
([[../library/ramsey_theory/axenovich_2025_improved_upper_bound_multicolour_ramsey_number/theorem_1_1|Theorem 1.1]],
J. Combin. Theory Ser. B 179 (2026), 293--298). The derivation is the
two-term comparison

$$
\frac{R_k(C_{2n+1})}{R_k(K_3)}
\le\Bigl(\frac{(4n-2)\,k^{\frac1n-\frac13}\log k}{c}\Bigr)^k
+\Bigl(\frac{\log k}{c\,k^{1/3}}\Bigr)^k,
$$

whose first base tends to $0$ exactly when $\frac13-\frac1n>0$, that is
for $n\ge4$, and whose second term tends to $0$ for every $n$ (the report
keeps the $+1$ of the upper bound as this second term). For $n=2$ and
$n=3$ the report says the same comparison decides nothing, with a
$k^{1/6}$ exponent gap for $C_5$ and a logarithmic gap for $C_7$, names
what sharper bounds would close them, finds no disproof, and records the
problem as open. The report also notes, crediting a reply in the thread by
a coauthor of the upper-bound paper, that before that paper the best
unconditional upper bounds had exponent $k^{k/2}$ for every $n$, so the
comparison reached no $n$ at all. The problem page's own comparison
reproduces this derivation.

**Submission note.** Posted to the erdosproblems.com forum by Adam McKenna
(account mysticflounder) on 1 August 2026:

> According to claude (and adversarially audited by GPT 5.6), the recent work by
> OpenAI (Ten advances in mathematics and theoretical computer science), reduces
> this problem to the n=2 and n=3 finite cases.
>
> gist with more info:
> https://gist.github.com/flound1129/e986a2c564c3851b5e8203afd875d150

**Covers.** The problem's statement for every fixed $n\ge4$: the limit
of $R_k(C_{2n+1})/R_k(K_3)$ as $k\to\infty$ is $0$. Not covered: $n=2$
and $n=3$, which the report leaves open.

**Depends on.**
[[problems/ramsey_theory/E0183/claims/2026_10_06_openai|OpenAI's accepted claim for Problem 183]]
supplies the explicit triangle lower bound in
[[../library/ramsey_theory/openai_2026_ten_advances_mathematics_theoretical_computer_science/chapter_9/theorem_1_1|Chapter 9, Theorem 1.1 (3)]].
There is one absolute $c>0$ for all integers $k\ge2$. Divergence of
the $k$th roots alone would not suffice. The cycle upper bound is
[[../library/ramsey_theory/axenovich_2025_improved_upper_bound_multicolour_ramsey_number/theorem_1_1|Theorem 1.1 of Axenovich and coauthors]]
with $\ell=n$ and the same $k$. Both use the least forcing order
with a palette of $k$ colors.

**Hypotheses.** Section 4 assumes both bounds. McKenna treats the
triangle input as tentative after inspecting the Lean source. The
application here uses its reviewed standing on Problem 183, based
on T. F. Bloom's credit and Rob Morris's exposition. The unrefereed
report gives the same bound on 1 August (p. 228) and 6 August 2026
(p. 230). The cycle result is from a refereed work. Its statement
was checked in [arXiv:2510.17981v1](https://arxiv.org/pdf/2510.17981v1),
pp. 1–2. The journal text was unavailable for comparison. Both inputs
were checked at statement depth for this deduction. The review does
not establish either external proof.

**Dating.** The [first revision](https://gist.github.com/flound1129/e986a2c564c3851b5e8203afd875d150/70d5a2ef179a2c1636bdd123294ac878f2bdcfa1)
already contains the comparison in §4, lines 127–164. The
[reviewed revision](https://gist.github.com/flound1129/e986a2c564c3851b5e8203afd875d150/f72a1eba454efcc1674dfe69de335151c2a7eaa4)
of 2 August gives the convention in §1, lines 64–74, and the proof
in §4, lines 201–235.

**AI systems.** McKenna's post credits Claude with the reduction
and reports an adversarial audit by GPT 5.6. The report describes
the inspection of the Lean bundle separately. It records no build,
axiom audit, comparator run or adversarial audit of the bundle.

**Standing.** Accepted on 22 December 2026 through Plasma AI's
[[problems/ramsey_theory/E0554/claims/evidence/verify/fixed_n_ge_four/report|independent written review]]
and [[problems/ramsey_theory/E0554/claims/evidence/verify/fixed_n_ge_four/grade|grade]].
The [[problems/ramsey_theory/E0554/claims/evidence/verify/fixed_n_ge_four/_index|evidence record]]
identifies the [frozen subject](evidence/assets/fixed_n_ge_four/subject.md)
and confirms the basis for relying on the two external bounds.
For fixed $n\ge4$ the gap $1/3-1/n$ is at least $1/12$. Each base
in the comparison is eventually at most $1/2$, giving a ratio at most
$2^{1-k}$. The threshold may depend on $n$. The acceptance covers
the written implication and this application only. It gives no result
for varying $n$ and no formal verification.

The reply of 2 August by a coauthor of the upper-bound paper points
out the need for both bounds. The forum reply and the reported AI
audit do not supply the acceptance evidence.
