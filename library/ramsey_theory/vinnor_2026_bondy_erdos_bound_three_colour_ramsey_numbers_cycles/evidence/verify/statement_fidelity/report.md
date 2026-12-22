---
name: ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/evidence/verify/statement_fidelity/report
title: "Problem 556 — Statement fidelity"
desc: |
  Review of statement fidelity for Problem 556.
created: 2026-12-22T04:48:08Z
updated: 2026-12-22T04:48:08Z
---

# Problem 556 — Statement fidelity

***

## Subject and independence

I served as the independent reviewer (GPT-6). The subject was frozen on
2026-12-22 at 03:51:09 UTC. I examined it that day at 03:55 UTC in a fresh,
isolated context. I had no role in preparing the formalization or challenge and no exposure
to author reasoning, other reviews or outside searches. I read only the supplied
frozen material, which I left unchanged. The mathematical comparison uses the
following extracted sections and the two comparator files.

- `wiki/problems/ramsey_theory/E0556/_index.md`, lines 25–38, Statement and
  Statement (modified).
- `wiki/problems/ramsey_theory/E0556/claims/2026_12_14_vinnor.md`, lines 32–34,
  Claim.
- Under `library/ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/`,
  `theorem_1.md`, lines 19–23, Statement, and
  `evidence/assets/comparator/Challenge.lean` and
  `evidence/assets/comparator/comparator.json` in full. I also read the
  supplied license and `docs/verification.md`.

The question is whether the entire type of `Erdos556.erdos_556` expresses the
stated three-colour cycle bound. The reasoning below is mathematical and uses
no executable checks.

## Restatement

For every integer \(n\ge4\), set \(m=4n-3\). For every assignment of one of
three available colours to each unordered pair of distinct vertices of
\(K_m\), there exist \(n\) pairwise distinct vertices in cyclic order and a
single colour shared by all successive edges, including the last to first.
The witnesses may depend on the colouring. Chords are unrestricted.

## Weakest steps and clause checks

1. **Which colourings count?** In `Challenge.lean` lines 14–20, `Vertex m`
   labels all \(m\) vertices by `Fin m`, and `Color` is `Fin 3`. Any edge
   assignment extends to `Coloring m` by using each edge colour in both
   orders and, for instance, colour zero on the diagonal. Conversely, `symm`
   makes the restriction to distinct endpoints well defined on unordered
   pairs. Constant maps qualify. Neither surjectivity nor proper colouring
   is imposed. Relabelling the vertices preserves the condition.
2. **Could a walk pass as a cycle?** Lines 22–31 give the successor of each
   index by adding one modulo \(n\). The index itself certifies a positive
   modulus. Starting at zero visits every index in order and returns to zero
   from \(n-1\). The equality implication in line 30 forces injectivity, even
   for nonadjacent positions. Since \(n\ge4\), no edge is diagonal or repeated
   in reverse. One existential colour precedes the universal edge test.
   Thus a witness yields a simple monochromatic cycle, independent of diagonal
   values. Conversely, listing any such copy from any starting vertex in
   either direction gives a witness, regardless of the colours of its chords.
3. **Why does one size suffice?** Lines 33–40 put the length first and host
   size second in `RamseyCycle`. The sole length restriction is `4 ≤ n` on
   naturals, equivalent to the modified integer range. Natural subtraction
   is exact here, starting with \(m=13\) at \(n=4\). For fixed \(n\), let
   \(P(t)\) mean that all colourings on \(t\) vertices force such a cycle.
   If \(P(m)\) holds, the set of qualifying sizes is nonempty and its least
   member is at most \(m\). Conversely, if that least member is \(r\le m\),
   restrict an arbitrary colouring to any \(r\) vertices. The restriction
   remains admissible even if some colours disappear. Its cycle persists in
   the original graph. This proves both directions without assuming a Ramsey
   existence theorem.

## Strongest attack

The first Statement leaves the range unstated. Taking it to include every
ordinary simple cycle adds \(n=3\), where the proposed bound gives nine.
Partition nine vertices into five blocks of sizes \(2,2,2,2,1\) around a
pentagon. Colour edges within blocks red, between adjacent blocks blue and
between other blocks green. A red triangle would require three vertices in
one block. A blue or green triangle would require a triangle in the pentagon
or its complement, both five-cycles. Thus the unrestricted reading is false.
The modified Statement explicitly excludes this case, as do the claim, result
page and Lean type. The distinction affects coverage.

## Checklist

- **Quantifiers and scope.** All lengths above three and all colourings are
  covered. The omitted triangle matters for the first reading.
- **Circularity.** The equivalence uses only restriction and well-ordering.
  No proof of the bound was assessed.
- **Model and convention changes.** Both transfers above preserve the exact
  edge and cycle conditions.
- **Finite and statistical overreach.** None. The finite example addresses
  only the excluded length.
- **Uniformity.** The same formula applies separately at every eligible length.
- **Extremal conclusions.** The minimum is bounded in vertices. No equality
  or sharpness follows.
- **Consequences and composition.** Both implications between the fixed-size
  claim and the modified bound hold. There is no extension to triangles.
- **Computation.** Inapplicable. The arithmetic and witness are explicit.
- **Reproduction.** Inapplicable. No run or cached result is used.
- **Source and verdict fidelity.** The result and claim agree with the
  modified statement. No earlier verdict was supplied or relied upon.

## Premises and limits

No local claim or external theorem is consumed. I used the ordinary meanings
of Lean naturals and finite types and the stated simple subgraph convention.
`comparator.json` lines 2–13 select this sole theorem in `Challenge` against
`Erdos556.Main`, with no separately selected definitions. The supplied
locator is `erdos/erdos-556/lean/Erdos556/Main.lean` line 8 on Lean v4.33.1.
I read the challenge module only. Its line 41 is a placeholder. The
configuration alone establishes neither agreement with the solution's
definitions nor a successful proof check. I did no build, replay, axiom
audit or proof review.

## Fidelity verdict

**Full match to the modified Statement, claim and result page.** The
challenge does not cover the first Statement if interpreted to include
triangles. This finding concerns the statement alone.
