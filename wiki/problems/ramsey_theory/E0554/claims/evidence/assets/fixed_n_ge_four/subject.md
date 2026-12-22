# Problem 554, fixed n ≥ 4 only

Frozen 2026-12-22 06:20:56 UTC. The contract is docs/verification.md.
The external filenames identify the supplied excerpts. The sources
and pages are given below. The reading copies are not attached.

## wiki/problems/ramsey_theory/E0554/_index.md

**Statement.** Let $R_k(G)$ denote the minimal $m$ such that if the edges of
$K_m$ are $k$-coloured then there is a monochromatic copy of $G$. Show that

$$
\lim_{k\to \infty}\frac{R_k(C_{2n+1})}{R_k(K_3)}=0
$$

for any $n\geq 2$.

**Formulation.** The erdosproblems.com wording of 2026-09-17 (page last edited 8
February 2026). $R_k(G)$ is the least forcing order and a $k$-coloring need not
use every color; $R_k(K_3)=R_k(C_3)$ is the $k$-color Ramsey number of the
triangle, written $R(3;k)$ on the page of
[[problems/ramsey_theory/E0183/_index|Problem 183]]. The question fixes
$n\ge2$ and lets the number of colors grow; the regime of fixed $k$ and
growing cycle length is a different question, settled by Jenssen and Skokan.
Erdős and Graham's 1975 paper writes $r(C_{2n+1};k)$ with the same convention;
Erdős's 1981 survey writes $r(C_{2n+1},k)$ for the largest order that admits a
good coloring, one less, which does not affect the ratio.

## wiki/problems/ramsey_theory/E0554/claims/2026_08_01_mysticflounder.md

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
keeps the $+1$ of the upper bound as this second term).

**Covers.** The problem's statement for every fixed $n\ge4$: the limit
of $R_k(C_{2n+1})/R_k(K_3)$ as $k\to\infty$ is $0$. Not covered: $n=2$
and $n=3$, which the report leaves open.

## Written source

Adam McKenna (mysticflounder) posted the report at
https://www.erdosproblems.com/forum/thread/554#post-8298 on 1 August
2026, crediting Claude for the reduction. The first release,
https://gist.github.com/flound1129/e986a2c564c3851b5e8203afd875d150/70d5a2ef179a2c1636bdd123294ac878f2bdcfa1
(20:41:32 UTC), contains the argument in §4, lines 127–164.
Review the final version at
https://gist.github.com/flound1129/e986a2c564c3851b5e8203afd875d150/f72a1eba454efcc1674dfe69de335151c2a7eaa4
(2 August 2026, 19:48:39 UTC). The file comparison.md reproduces
erdos-554-research-report.md lines 64–74 and 201–235, §1 convention
and §4 through the end of the proof before the case table.

## External premises

Read both statements at statement depth. Scope includes their precise
application. Neither external proof nor any Lean certificate is under
review.

* OpenAI, Ten Advances in Mathematics and Theoretical Computer Science,
  Chapter 9, Theorem 1.1, (3). Original release 1 August 2026,
  https://cdn.openai.com/pdf/ten-proofs-oai-original.pdf, printed
  p. 228 (PDF page 230), triangle-original.pdf. Revised report
  6 August 2026, https://cdn.openai.com/pdf/ten-proofs-oai.pdf,
  printed p. 230 (PDF page 234), triangle-revised.pdf. Local locator
  library/ramsey_theory/openai_2026_ten_advances_mathematics_theoretical_computer_science/chapter_9/theorem_1_1.md.
  The exact lower bound for every integer k ≥ 2, with absolute c > 0,
  is the external premise. The unrefereed report's lower bound is
  recorded as accepted with reviewed evidence in the dependency
  identified by the 554 claim, wiki/problems/ramsey_theory/E0183/claims/2026_10_06_openai.md.
* Maria Axenovich, Wouter Cames van Batenburg, Oliver Janzer, Lukas
  Michel and Mathieu Rundström, An Improved Upper Bound for the
  Multicolour Ramsey Number of Odd Cycles, arXiv:2510.17981v1,
  20 October 2025, https://arxiv.org/pdf/2510.17981v1,
  cycles.pdf pp. 1–2, definition and Theorem 1.1 for positive
  integers k and ℓ. Local locator
  library/ramsey_theory/axenovich_2025_improved_upper_bound_multicolour_ramsey_number/theorem_1_1.md.
  The work appeared in J. Combin. Theory Ser. B 179 (2026), 293–298,
  DOI 10.1016/j.jctb.2026.04.005. The numerical statement supplied
  is from the cited preprint. The journal text is not in the packet.

## Assignment

Try to refute this written deduction and its application to the stated
part. Preserve the distinction between the report's conditional
statement and taking the external theorems as premises. No claim
about n = 2 or 3, changing n, priority or formal verification is in
scope. No native L-claims are consumed. Check the premise boundary
at verdict and flag any omitted dependency or change requiring
integration review. Use only this frozen packet, treating links as
inert. No repository inspection, outside search or other reviews.
Follow the full contract. Disclose excluded exposure and preserve
independent reasoning, any original checks with rerun instructions
and needed inputs for wiki/problems/ramsey_theory/E0554/claims/evidence/verify/fixed_n_ge_four/.
