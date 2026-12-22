---
name: problems/diophantine_problems/E0124/claims/evidence/verify/whole_claim/grade
title: "Problem 124 — grade of the written proof review"
desc: |
  Grade for the review of the two written arguments for Problem 124.
created: 2026-12-22T05:43:40Z
updated: 2026-12-22T05:43:40Z
---

# Problem 124 — grade of the written proof review

***

**A. Cutoff zero — PASS.** The report's verdict is **refutation-failed** for the written deduction and the first modified question.

**B. Positive cutoff — PASS.** The report's verdict is **refutation-failed** for Theorem 1, arbitrary finite deletion and the second modified question.

## Record and independence

As independent grader (GPT-6), I graded `report.md`, including its finite reproduction, on 2026-12-22 05:13:33 UTC. Its reviewer (GPT-6) examined the frozen arguments through 05:09 UTC that day. I worked in a fresh grading context distinct from the authors and reviewer. I did not develop either argument or prepare the review. The review records a separate fresh refutation assignment, no prior participation, no changes to the subject, and no excluded material. The supplied cut contains the two formulations, claim statements, deductions and mathematical sources. I see no advocacy, earlier verdict or standing information in that cut and no evidence of contamination.

The subject is `subject.md`, frozen 2026-12-22 04:52:30 UTC. The shared directory in the repository is `wiki/problems/diophantine_problems/E0124/`. I checked both statements in `_index.md` as extracted, and the Claim sections of `claims/2025_11_29_alexeev.md` and `claims/2026_12_12_howe_huffman_kohlmeyer_kruer.md` as extracted. The first proof is “Cutoff zero” in `subject.md`. The second is *Sums of distinct powers after finite deletion*, 12 December 2026, sections 1–27 and Appendix A, identified by the external snapshot in that extraction. I compared the deductions against `tables.tex.txt` through Appendix A and checked the theorem and numerical tables in `124.pdf`. I used the supplied statement extracts named below, `verification.md` and the two optional source checks as text. I ran only the reviewer's independent calculation, including reruns with altered data. I saw no excluded communication or outside source.

Each part supplies the restatement, itemized audit, independent derivations, attempted refutation, premise reading, limitations and full verdict required by the Erdos contract. There are no native claim dependencies to resolve. The two arguments can stand separately. Both count each row and exponent pair as a separate occurrence. The literal denominator gives at most `r/(r+1)` since `d_r≥r+2`. Both substantive answers concern the modified denominator. A zero row can be encoded by a zero coefficient even if a nonempty set of powers is required.

## A. Grounds

For offered counts `h_i` the attained maximum is the sum of the geometric prefixes. If the next minimum is `m`, then each prefix contributes at least `(m−1)/(d_i−1)`. The maximum is therefore at least `m−1`, exactly the threshold needed to join the two integer intervals. This argument inducts on offers from the empty prefix. There is always another offer, so after at most `n` steps the maximum reaches `n`. Equality, ties, repeated bases and a single binary row pass. Removing equal values across rows would break the boundary example with two rows of base 3. Within each row the chosen exponents are distinct, giving the asserted digits. This proves all nonnegative targets and implies the eventual claim without a gcd condition. No numerical verification or external theorem is needed.

## B. Grounds

### Exact comparisons

I checked the 37 ordinary and four higher-power rows against the menu and Appendix A. The transfer loop visits each subcell `t` once from `floor(t/d)` to `t mod 2048`. The chosen period starts with the divisor test at zero. For the special six-step class the extra bits in successive radix-nine blocks have relative weights 1 and 3. The midpoint argument folds quadrant by quadrant. The degree-12 Horner numerator minus the last positive term is the degree-10 lower numerator. The angle error is below `300/10^8`, and the derivative allowance uses the upper bound on pi. The integer search checks the least numerator with `z^200 S^13 ≥ w^213`. Upward rounding in the final application bounds the true period action. The ratio is tested against the positive vector itself, with `H^10000 B^r < 10^90000`.

I ran the command in the report's appendix from its directory. It exited zero. I also ran the same Python block separately after each of the following single literal replacements in memory. Each exited 1 at the corresponding assertion.

| Original | Replacement |
| --- | --- |
| `629287673` | `629287672` |
| `251221` | `251222` |
| `2477,1024` | `2476,1024` |
| `15,F(7,2)` | `15,F(6,2)` |
| `2131,2000` | `16,15` |

All 41 certificates passed. The independent enumeration retained 251,221 choices below unit cost. The six possible lists are the triple 3, 4, 6 with any subset of 216 and 256, and the triple 3, 4, 7 with or without 256. The cutoff at 256 loses no class. For each selected root the omitted reciprocal tail is bounded by a geometric series beginning at the next exponent. All other roots fall under the minimum-base bound, with the smaller multiplier applicable only below the strict remaining budget of 0.085. Each triple itself has gcd one and adequate mass. The smaller sum of the higher-power bounds is `10005/10000`.

For section 14, conditioning away columns costs a factor two per deleted bit. A pair collision among distinct columns requires four different columns even in characteristic two. In the remaining relation cases `14>2(r+2)` guarantees a tripled column. The independent bit convolution gave 312 independent cases and 33 cases with a relation. The normalized maxima in order were `2477/1024, 743/256, 1717/512, 127/32, 571/128, 169/32` and `7/2, 17/4`. The two reserved bits and the endpoint masses 4 in ranks 14 and 15 give the required majorants. The rank inequalities use the actual logarithmic rate. The review's forward grid, reversed direct product and binary convolutions differ from the inverse-branch, recursive and grouped-binomial checks in `check-finite.py.txt` and `check-compare.py.txt`. They regenerate the objects, so agreement tests the reflection, traversal and multiplicity choices.

### Source interfaces and proof chain

- **Projection and separation.** Corso–Shmerkin, `corso.pdf`, Theorem 1.9 and Proposition 3.2 apply with bounded digits, null cuts and uniquely ergodic rotation on its closure. Pairwise multiplicative independence makes the rational tangent slopes distinct. Testing words before merging active digits gives separation with multiplicity. A rank drop lowers the candidate minimum by at most one, giving strict unsaturation under a hypothetical violation. Theorem 5.4 serves only as a model. The finite-scale argument covers a compact family of directions.
- **Arithmetic and support.** The real-field estimate in Bugeaud–Mignotte–Siksek, `bugeaud.pdf`, Theorem 9.4 loses a factor proportional to one plus the log height of a varying rational. The uses distinguish exact equality from small nonzero error. I checked the determinant rank savings, the degree losses of three then two powers of the degree bound by affine Bézout, and the divisor argument on the complete curve. Only constant quotients are evaluated at the common algebraic point. The increasing precision in section 7 precedes the norm test. The uniform losses in section 6 remain polynomial in the varying order before the stated divisor count. In sections 8–9 the exact vanishing case omits a largest term at each place, preserving independent forms. Removing proper zero subsums excludes the exceptional subspace of Evertse–Ferretti, `evertse.pdf`, Theorem 1.2 and (1.7). The rounded arrays have local sum zero after centering. The tree accounts for boundary intervals and exceptional levels. In section 10 the signed fourth-moment bound is summed before restricting to the random list. Independence is reused only after fixing a list. The shifted zero in section 11 pays for unresolved prefix choices without a constant loss per block. In section 12 equality of all approximants forces an integer by the joint gcd.
- **Triple estimates and real densities.** Shmerkin, `shmerkin.pdf`, Theorem 1.2 is used in the correct order with the moving tail first. The regular block estimate averages over starting residues. Keeping the lighter half cancels the branching number in the power sum. In section 15 a nonzero integer minor prevents too many independent vectors with exponentially small projections. The saturated annihilator containing the primitive ones vector stays full rank after reduction. Subtraction and division by the whole radix precede reduction, including for base six. The conditional estimate leaves two independent copies. The separated windows in section 16 and the factors `X^(−15/16) X^(−1/16) X/Y` give the required localization at scale `1/Y`.
- **Strict positivity.** Full support gives a positive comparison constant for every split block. The surplus analysis includes the one-unit exception at 3 for the triple 3, 4, 7. Reversing the centered rates in the specified case restores both strict interlacing inequalities. Nested splits leave interior residuals and distinguish derivatives at the first split. In section 21 the component fixes the original root. Adaptation, invariance and the dyadic boundary estimate give the dimension needed for Wu, `wu.pdf`, Theorem 1.5 and Proposition 4.4. One can choose a single direction outside the countable exceptional set before invoking almost-sure exact dimensionality. Domination by the fixed graph law justifies agreement of density marks without continuity in phase.
- **Inversion and transfer.** The signed change of coordinates in section 22 preserves Euclidean volume on the normal spaces and gives coefficient one at zero normal frequency. The remaining factors cancel as `Y^16 Y^(−15) Y^(−1)`. Sections 23–26 pay for disjoint recovery windows within stops and bound selected intervals separately. The iterative lower bound `u′≥√u` forces exit while the retained log length is still above the sparsity threshold. The dyadic coefficient sums absorb the square-root losses since the damping exponent exceeds one half. The compulsory initial factor stays outside the sixteenth root. Fixing the bottom cutoff before increasing the tail cutoff preserves the limit order.

I checked the final attempted refutation separately. Haar-typical positivity alone gives no test on the actual orbit. Character averaging gives positive frequency for the finite open tests. A later margin failure forces two independent powers to have log difference `O(2^(−l))`. The fixed-height lower bound limits `l` to logarithmic size and separates distinct first exponents by at least a constant times `2^(l/C)`. The lost proportion thus has a summable tail. At a surviving cap the bounded deleted and negative weights change the scaled transform by `O_M(1/Y)`. Uniform inversion fills the interval with edge `E=ceil(2δY)`. The later surplus `8δY−O(1)>2E` propagates it even at the first member of a tie. Taking the cutoff above every deleted exponent proves the converse reduction. The threshold depends on the tuple and deletion.

## Limits

These grades cover the supplied written arguments. The cited literature is used at statement depth in the editions and original page ranges in `subject.md`. I did not verify the underlying books, the alternate route, the source programs' execution or a formal proof. The report names supplied source copies by basename. This private grade addresses those copies only. Any durable filing needs to preserve the combined written deduction, the report with its embedded computation and its required inputs, and resolve the source names at their filed locations. I did not inspect an ordinary checkout or make a filing.
