---
name: problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim
desc: |
  Review of the ordered finiteness theorem, including the calculation of the
  admissible ratios of pole orders.
created: 2026-12-22T05:35:19Z
updated: 2026-12-22T06:05:09Z
---

# problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim

[[problems/diophantine_problems/E0931/claims/evidence/verify/_index|..]]

[[problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim/grade|grade]]: PASS on 22 December 2026 for the review of the ordered argument with the
stated external height premise.

[[problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim/report|report]]: Review of Liu's written proof of Problem 931, including independent finite
checks. The verdict is refutation-failed with OpenAI's Theorem A as an
external premise.

***

## Review inputs

The [subject](../../assets/whole_claim/subject.md) gives the Statement,
Formulation and Claim extracts frozen on 22 December 2026 at 04:57:24
UTC and the locators for the supplied texts. The contract
`verification.md` was `docs/verification.md` on that date. The
reviewer examined
[[../library/number_theory/liu_2026_number_theory_notes/erdos_931|Liu's written proof]],
including §§1–3 of the separation note, Appendices A–D and their
data. The seven programs with the extra `.txt` suffix in the reading
copies were examined as text only. The grader also read the
[report](report.md) and reran the independent checks.

The reading copy `height.tex` comprised lines 223–287 of the OpenAI
preprint of 11 December 2026. Theorem A is an unrefereed external
premise. Its statement and specialization were checked. Its proof
was outside scope. The five excerpts in `venkat.pdf` covered the
marked-point argument in §3.1, the conditional reduction in §3.5
and the two-pole argument in §4.8. The review uses the last argument
only for equal orders, with an independent conclusion after the
common quadratic.

## Independent computation

The [numerical witnesses](../../assets/whole_claim/witnesses.tar.gz)
are from [Liu's version 1](https://github.com/peilinliu66-dev/number-theory-notes/tree/01cdeec7b31184e94a752efe47924ae7fa5ed405/Erdos-931).
They include the twelve coefficient and interval files listed in
the report and only the nine numerical rows of Appendix A, §4,
lines 118–126, under its original filename. The archive contains no
outside prose or programs. The note gives no license for its text.

Run the reviewer's [bounds](bounds.py), [jet identities](jets.py)
and [interpolation](interpolation.cjs.txt) checks from a temporary
directory prepared as below, starting in the folder of this page.
The checks use only Python and Node.js built-ins. A full run with
Python 3.13 and Node.js 26 takes about two minutes. Keep assertions
enabled. The Python programs reject optimized execution. A failed
check exits nonzero.

~~~sh
work=$(mktemp -d)
cp bounds.py jets.py "$work/"
cp interpolation.cjs.txt "$work/interpolation.cjs"
tar -xzf ../../assets/whole_claim/witnesses.tar.gz -C "$work"
cd "$work"
nice -n 19 python3 -I -B bounds.py
nice -n 19 python3 -I -B jets.py
nice -n 19 node interpolation.cjs matrices
nice -n 19 node interpolation.cjs slopes
~~~

The checks use exact integer and rational arithmetic and finite
fields. The report bounds the intermediate integers in the Node.js
elimination below $2^{53}$. The [grade](grade.md) lists the observed
counts and supplies the additional Möbius calculation for the total
of 566,535 slope cases. Run that Python block in the same temporary
directory. Neither the original software installation nor its commands
were tested.

## Verdict and filing

The independent mathematical reviewer (GPT-6) completed the examination
at 05:09:02 UTC on 22 December 2026 and reported **refutation-failed**.
The independent mathematical grader (GPT-6) gave **PASS** at 05:13:25
UTC that day. Both worked in separate fresh contexts and disclosed
no excluded exposure. The review covers only the ordered theorem.
It supplies no formal verification or conclusion for shorter earlier
blocks.

Filing removed the internal revision and handling instructions from
the subject. It retains the wording of the extracts, including the
original attribution of the claim. The claim page now states the
result as proved on the external basis above. The report and grade
gained metadata, title separators and prose wrapping. The Node.js
attachment has an extra `.txt` suffix. The three programs, mathematical
text and verdicts are unchanged.
