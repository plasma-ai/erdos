---
name: problems/arithmetic_functions/E1061/claims/evidence/verify/whole_claim
desc: |
  Review of Li's core theorem, multiplier count and answer to Problem 1061
  with a separate proof of the uniform prime estimate used in §7.
created: 2026-12-22T04:46:47Z
updated: 2026-12-22T04:46:47Z
---

# problems/arithmetic_functions/E1061/claims/evidence/verify/whole_claim

[[problems/arithmetic_functions/E1061/claims/evidence/verify/_index|..]]

[[problems/arithmetic_functions/E1061/claims/evidence/verify/whole_claim/grade|grade]]: PASS for the whole-proof review of Problem 1061, including the separate
reconstruction of the prime estimate for six forms in two variables.

[[problems/arithmetic_functions/E1061/claims/evidence/verify/whole_claim/report|report]]: Independent review of Li’s counting argument and the separate proof of the
six-form estimate. The combined argument survived the attacks.

***

## Subject and verdict

The [review](report.md) of 22 December 2026 UTC found
**refutation-failed** for the combined argument. The distinct
[grader](grade.md) gave **PASS** for that scope. Both were independent
mathematical readers (GPT-6) working in separate fresh contexts. The
grader found no material exposure. In particular the transfer notes
in the supplement were part of the argument under attack.

The [source record](../_index.md) identifies the shared inputs.
The [frozen extraction](../../assets/whole_claim/subject.md) gives
both Statements, the Claim, the result pages and the proof locators.
The [literature supplement](../../assets/whole_claim/literature.md)
identifies the two theorem statements used in the
[separate reconstruction](../../assets/whole_claim/six_forms.md).
Together with Li v1 this gives the prime count on each plane,
Theorem 1.3, (9.3), Theorem 1.1 and the conversion to unordered pairs.
The grade's tier language concerns its mathematical finding. Li's
claim carries written review evidence. No native claim is assigned
a tier here.

## Why the separate derivation matters

Bienvenu's Proposition 2.1 states the required uniform relative
asymptotic. Li's application takes $d=2,t=6$. The problem is in
the proof of the outside estimate. In (5.7), p. 92, the stated size
restriction alone permits a shift making every prime argument negative.
With zero extension the centered product is then 1. Positivity rules
this out on Li's regions. It leaves the following problem even for
large positive arguments.

On pp. 93–94 write $D=Q'\widetilde W$. Replacing the actual offset
$a+Dk$ by $a\in[D]$ moves the interval by $k$. Equation (5.9)
controls initial intervals for reduced offsets. A qualitative bound
on a prefix can lose a power of the logarithm on the translated piece.
The independent examination of Li's deduction from the printed
proposition on 22 December 2026 UTC therefore treated that proposition
as a hypothesis and withheld unconditional acceptance on that basis.
Its reviewer and grader gave the following tests.

For the grader's positive example on $[M]^3$ take the three forms
$x_i+x_j+H$ in order $12,13,23$. The nonzero minors of sizes 1 and 2
in Bienvenu's (4.1) give $Q=1$. Put $X=M/\widetilde W$,
$h=\lceil X\log N\rceil$ and $H=\widetilde W h-1$. At 2 use the
zero vector and at each odd prime set all variables to $(1-H)/2$.
The system is admissible. Substituting $x_i=\widetilde W n_i+1$
gives $\widetilde W(n_i+n_j+h)+1$, with a shift of order $X\log N$
on a box of side $X$.

For the reviewer's example with integer $X$ and the same $h$, take
$f=1_{[h+1,h+2X]}$. Its normalized $U^k$ norm on $[Y]$ vanishes
for $Y\le h$. For $Y>h$ its $2^k$-th power is
$O_k((X/Y)^{k+1})$ by counting the possible base points and increments
of supported cubes. Yet $f(h+x_1+x_2)=1$ on $[X]^2$.
This tests the inference from prefix control for general functions.
It supplies no counterexample to the prime estimate.

The separate proof establishes (2) with the actual integral shift and
uses it to prove (1). Its treatment of boundary strips also avoids
assuming that a box meeting the region preserves its lower value bound.
The [focused check](../six_forms/_index.md) specifies the integral
offset convention. Neither verdict extends to Bienvenu's full proof
or to dimension or form count one in Li's Proposition 7.1.

## Filing

The extraction omits an internal revision and handling instructions.
It identifies the Guy paragraph by edition and page, and replaces the
reserved TeX excerpts with their source ranges and a restatement. The
literature supplement omits the revision, points to the corresponding
hypotheses in the frozen six-form argument and dates the erratum copy.
The reconstruction preserves the reviewed text and line numbers.

Filing added page metadata and separators to the report and grade,
wrapped prose, mapped input names to the shared record, linked the
versioned preprint and report, and described the file inventory by role.
The two tests above explain the original premise issue separately from
the combined review. The reports retain their own arguments and verdicts.
The current claim and source pages distinguish Li's citation from
Plasma AI's reconstruction, specify the core family used in §9 and
locate collision removal in Proposition 7.2. The statements are unchanged.
