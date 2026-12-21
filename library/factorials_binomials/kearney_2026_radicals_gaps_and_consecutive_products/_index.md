---
name: factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products
desc: |
  Kearney claims bounds on powerful parts of consecutive integers and
  their product, separation from powerful numbers, and a logarithmic
  bound on the deficit in factorial width.
created: 2026-12-20T03:10:44Z
updated: 2026-12-20T03:22:02Z
---

# factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products

[[factorials_binomials/_index|..]]

[[factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_3|theorem_3]]: Kearney claims that the powerful part of each fixed nonzero shift of $x$ is
$x^{o(1)}$ when $\operatorname{rad}(x)=x^{o(1)}$.

[[factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_4|theorem_4]]: Kearney bounds both powerful-part products by $n^{2+\varepsilon}$ eventually
and from below by a multiple of $n^2\log n$ infinitely often for $k\ge3$.

[[factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_8|theorem_8]]: With abc at exponent two, Kearney claims $n-(1+o(1))\log_2 n\le f(n)\le n-2$.

***

Steven Kearney, *Radicals, gaps and consecutive products. Weak Hall
and five problems of Erdős via abc*, 12 December 2026,
[revision of 14 December](https://github.com/steven-khimba/open-math-agents/blob/a2cb6dd610a2190615a75ea39d444a4bf610adc8/research/ABCSix/Radicals.pdf).
The printed revision is the source used here. No PDF is held here.

**Dates.** The [first edition](https://github.com/steven-khimba/open-math-agents/blob/d262b3e102f4ca24f66a1b83726fa00c208a4294/research/ABCSix/Radicals.pdf)
gives Theorems 3, 4 and 8. GitHub's [public events](https://api.github.com/repos/steven-khimba/open-math-agents/events)
and [branch history](https://api.github.com/repos/steven-khimba/open-math-agents/activity?ref=refs/heads/abc-six-consequences)
place commit `d262b3e1` on the public branch on 12 December at 22:23 UTC.
The revision at `a2cb6dd6` was pushed on 14 December at 11:21 UTC.

**Scope.** Section 1.2 gives gaps from powerful numbers. Section 2
compares the powerful part of a product with the product of the powerful
parts. Section 3 credits Tao's observations and Turturean's logarithmic
bound. It refines the coefficient by counting omissions from a shortest
interval. Page 7 credits OpenAI Codex. It distinguishes the written
lower bound for Problem 367 and width estimate for Problem 393 from
the Lean results. The finiteness assertion on Problem 137 leaves the
existence question open.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] for both bounds.
- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] for all three parts.
- [[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]] for both kinds of neighbors.
- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]] for a logarithmic error term.
