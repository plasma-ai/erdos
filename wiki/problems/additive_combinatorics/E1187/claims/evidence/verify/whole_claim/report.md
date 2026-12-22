---
name: problems/additive_combinatorics/E1187/claims/evidence/verify/whole_claim/report
title: "Problem 1187, whole-claim review of the second question"
desc: |
  Review for Problem 1187. Both colorings disprove the prime-step assertion
  for every length of at least three. The first question is separate.
created: 2026-12-22T00:38:08Z
updated: 2026-12-22T00:38:08Z
---

# Problem 1187, whole-claim review of the second question

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined `subject.md` on
22 December 2026 UTC. The text was frozen at 00:30 UTC that day. It contains
the Statement and Formulation in
`wiki/problems/additive_combinatorics/E1187/_index.md` and the full Claim
and both coloring arguments in
`wiki/problems/additive_combinatorics/E1187/claims/2026_04_08_bloom.md`.
The subject is the universal coloring question about a prime step for each
integer $k\ge3$. The reasoning and attempts to refute it are below. No code,
data or other mathematical inputs are needed.

I had a fresh, isolated context and no part in constructing or using either
proof. My allowed reading consisted of the two frozen subjects for Problems
1187 and 1205 and their verification rules. I read those unchanged texts.
The other subject supplies no premise here. I saw no private reasoning,
advocacy, prior reviews or excluded communications. I made no repository or
external searches.

## Restatement

There is one finite coloring of $\mathbb Z$ such that for every integer
$k\ge3$, every $a\in\mathbb Z$ and every positive prime $p$, the terms
$a+jp$ for $0\le j<k$ do not all have one color. In fact the coloring by
residue modulo $4$ forbids even a pair at prime distance. The coloring with
classes $\{0,1\}$ and $\{2,3\}$ modulo $4$ forbids every such triple and
hence every longer such progression.

For each $k$ this disproves the assertion that every finite coloring has
the required progression. The assertion that some coloring has one would
hold for the constant coloring, for instance with $a=1$ and $p=2$.
The first question, about progressions whose terms are primes, is separate.

## Checklist

- **Quantifiers and scope — sound.** The same two witnesses work for all
  lengths in scope. Every integer start, including a negative one, has a
  unique residue in $\{0,1,2,3\}$. There is no exceptional set.
- **Circularity — absent.** Both colorings are explicit. Neither construction
  assumes any progression theorem or uses induction.
- **Model and convention changes — sound.** Reduction modulo $4$ preserves
  each step and determines the actual colors. Testing the colors of the
  residues therefore tests the original progression exactly. No change of
  model class or relaxation is involved.
- **Finite and statistical overreach — absent.** Every prime belongs to one
  of the residue cases proved below. No sample of primes, heuristic average
  or probabilistic independence assumption is used.
- **Uniformity — sound.** The period and number of colors are fixed,
  independent of the start, step and length. There are no limiting arguments.
- **Extremal conclusions — no optimality claimed.** Both stated color counts
  are realized. The pair exclusion applies only to the four-color witness.
- **Consequences and composition — sound.** Every longer progression contains
  its first triple with the very same step. The witnesses negate the
  universal assertion for each $k$. No assertion about primality of the terms
  follows or is needed.
- **Computation — inapplicable.** The argument uses exact residue identities
  by hand. There is no numerical enclosure, iteration limit or test harness.
- **Reproduction — inapplicable to software.** There are no commands,
  coverage claims, caches or generated results. The independent check below
  covers every permitted step and start.
- **Source and verdict fidelity — limited to the frozen text.** The proof
  addresses precisely the second question under the supplied Formulation.
  I did not check the original website's attribution or the reported reading
  of the question elsewhere. No prior verifier's verdict is invoked.

## Weakest steps

1. **The pair obstruction.** If $a$ and $b$ have the same residue, then
   $|a-b|=4q$ for an integer $q\ge0$. This is zero or has the proper
   divisor $2$. Thus a prime step already fails on consecutive terms.
2. **Which pair to test with two colors.** Write the residue of $a$ as
   $2u+v$ with $u,v\in\{0,1\}$. The color is $u$. Adding $2$ toggles $u$
   even across the wrap from $3$ to $1$. For $p=2$, the first step toggles
   it. For every odd $p=2h+1$, two steps add $4h+2$, so the first and
   third terms differ in color. The only even prime is $2$.

## Strongest attack

I tried to extend a same-color prime pair under the two-color rule.
For example, $0$ and $5$ have the same color. If $p\equiv1\pmod4$, only
starts congruent to $0$ or $2$ keep the first pair together. They lead to
third residues $2$ or $0$, respectively. If $p\equiv3\pmod4$, the possible
starts are $1$ or $3$ and the third residues are $3$ or $1$. Each extension
fails. This also shows why one cannot transfer the stronger pair claim to
this witness.

The endpoint test fails for the triple $1,3,5$ with step $2$. Its endpoints
agree but the middle term differs. Thus the proof's phrase that the step
must be odd applies to a **putative monochromatic** triple. Taken without
that condition the phrase would be false, as this same triple shows. The
preceding color restriction and the stated reason for excluding $2$ give
exactly the needed condition.

## Premises

The only conventions are the supplied quantifier, integer terms and positive
prime step. The elementary divisibility and color facts are proved above.
No local claim, ledger row, external theorem or conditional hypothesis is
consumed. There is no standing or batch ordering dependency. The references
to the commentary and formal statement are contextual and were unread at
source.

## Verdict and grading

**refutation-failed** for the full written claim about the second question,
including both constructions. The first question and external attribution
are outside this verdict. Grading is reserved for a separate reviewer.
