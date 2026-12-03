---
name: problems/integer_sequences/E0770/claims
desc: The 7 claim pages of Problem 770, one per claimant's result; the problem's standing derives from them.
tags: []
sources: []
created: 2026-10-07T07:23:56Z
updated: 2026-11-26T00:27:26Z
---

# problems/integer_sequences/E0770/claims

[[problems/integer_sequences/E0770/_index|..]]

[[problems/integer_sequences/E0770/claims/2026_07_24_zeng|2026_07_24_zeng]]: Zeng's partial proof claim of 24 July 2026, made using an OpenAI internal
model, asserts that $P(n)\le h(n)\le\max\{P(n),\lfloor\sqrt{4n}\rfloor+1\}$,
so the third question holds for every fixed $\epsilon>1/2$.

[[problems/integer_sequences/E0770/claims/2026_08_05_korsky|2026_08_05_korsky]]: The notes of Samuel Korsky's 5 August 2026 proof-claim post on Problem 769
state $h(n)\le\max\{P(n),C(\log n)^2\}$ for large $n$ under GRH for
Dirichlet $L$-functions, a theorem, which would answer the third question
for every fixed $\epsilon>0$. Unrefereed and unreviewed.

[[problems/integer_sequences/E0770/claims/2026_10_12_plasma_ai|2026_10_12_plasma_ai]]: Plasma AI's text of 12 October 2026 states, assuming OpenAI's zero-free
half-plane $\operatorname{Re}s>7/8$, that
$h(n)\le\max\{P(n),\lceil C(\log n)^8\rceil\}$ for large $n$, so the third
question for every fixed $\epsilon>0$, with a sketched argument. Not
reviewed here; the claim is pending.

[[problems/integer_sequences/E0770/claims/2026_10_24_dr_vengy|2026_10_24_dr_vengy]]: A note posted to Zenodo on 24 October 2026 under the name Dr Vengy claims,
assuming the zero-free half-plane $\operatorname{Re}s>7/8$ for Dirichlet
$L$-functions and $\zeta$, that
$h(n)\le\max\{P(n),\lceil C(\log n)^8\rceil\}$ for large $n$, so the third
question for every fixed $\epsilon>0$, and credits the implication to
Plasma AI. The claim is pending.

[[problems/integer_sequences/E0770/claims/2026_11_21_mackenzie|2026_11_21_mackenzie]]: Dillon MacKenzie's preprint, posted to Zenodo on 21 November 2026, claims
the third question for every fixed $\epsilon>0$ from a bound for the least
prime primitive root under GRH for Dirichlet $L$-functions, which it says
Alpöge's proof supplies, and credits Korsky with the implication under
GRH. A Lean file states the arithmetic reduction. The claim is pending.

[[problems/integer_sequences/E0770/claims/2026_11_23_gupta|2026_11_23_gupta]]: The note results/0770 of Manan Gupta's erdos-notes collection, first
public on 23 November 2026, claims
$h(n)\le\max\{P(n),\lfloor A(\log n)^2\rfloor\}$ for every $A>4$ and all
large $n$, so the third question for every fixed $\epsilon>0$, and credits
the deduction to Korsky. The claim is pending.

[[problems/integer_sequences/E0770/claims/2026_11_24_enamakel|2026_11_24_enamakel]]: Steven Enamakel's repository erdos-770, public on GitHub from 24 November
2026, states in Lean $h(n)\le\max\{P(n),\lceil420(\log n)^2\rceil\}$ for
every $n\ge2$ and the third question, under hypotheses that GRH for
Dirichlet $L$-functions gives and in versions that import the
riemann-hypothesis repository's proof; the constant $200$ follows on 25
November. Not built here; the claim is pending.

***
