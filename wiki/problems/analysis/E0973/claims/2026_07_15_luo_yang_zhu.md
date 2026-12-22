---
name: problems/analysis/E0973/claims/2026_07_15_luo_yang_zhu
title: Luo, Yang and Zhu's subexponential power-sum bound
desc: |
  For every fixed $C>1$ and all sufficiently large $n$, any $n$ complex
  numbers of modulus at least one have a power sum of index between $2$
  and $n+1$ with modulus greater than $C^{-n}$.
authors:
- Yanping Luo
- Ruiyi Yang
- Keheng Zhu
status: accepted
claim: disproved
scope: full
evidence:
- reviewed
published: 2026-07-15
submitted: 2026-07-15
links:
- url: https://www.overleaf.com/read/xgdgfnprpqyq#1507b9
  kind: preprint
  date: 2026-07-15
- url: https://arxiv.org/abs/2607.22017v1
  kind: preprint
  date: 2026-07-24
- url: https://github.com/miracleqihe/Erdos-973_solution_check-by-Lean/tree/f0f27f85cb9865c706a77692cdae260e77d7aa14
  kind: code
  date: 2026-07-12
- url: https://www.erdosproblems.com/forum/thread/973/proof-claims#proof-claim-56
  kind: discussion
  date: 2026-07-15
created: 2026-10-07T07:21:50Z
updated: 2026-12-22T02:19:32Z
---

***

**Claim.** For $z_1,\ldots,z_n\in\mathbb C$ put $p_k=\sum_{j=1}^n z_j^k$
and $P_n(z)=\max_{2\le k\le n+1}|p_k|$. Theorem 1.1 of Yanping Luo,
Ruiyi Yang and Keheng Zhu, *Exterior power sums*, arXiv:2607.22017v1
(24 July 2026), gives the following bound. For every $\lambda>0$ there
is $N(\lambda)$ such that whenever $n\ge N(\lambda)$ and every
$|z_j|\ge1$, one has $P_n(z)>e^{-\lambda n}$. The infimum of $P_n$ over
these tuples, with or without the normalization $z_1=1$, has $n$th root
tending to $1$. Hence no $C>1$ works in
[[problems/analysis/E0973/_index|Problem 973]].

**Submission note.** Posted to erdosproblems.com as a proof claim by RayYoung,
Keheng Zhu, Yanping Luo (account RayYoung) on 15 July 2026, giving "GPT 5.6 Sol
Pro" as the AI used:

> We prove that the optimal maximum of the power sums has n th root tending to
> 1, so no fixed constant C>1 can satisfy Erdős’s requirement. Assuming
> exponential smallness leads to a contradiction: the generating polynomial
> would approximate an exponential outside the unit circle, forcing its
> normalized logarithmic derivative to approach a nonzero constant, which is
> impossible for a Cauchy transform of a probability measure supported in the
> unit disk. Notes: This result was obtained with the assistance of generative
> AI, particularly during the exploratory stage of the argument. We subsequently
> reorganized and rewrote the original AI-assisted proof to improve its
> readability, logical structure, attribution, and mathematical transparency.We
> warmly welcome comments, corrections, and further discussion from the
> community.

**Reconstruction.** Luo, Yang and Zhu approximate the generating
polynomial by an exponential on a fixed disk outside the unit circle.
Plasma AI's proof combines their normal-family argument with the residual
$F'-F'(0)F$ used by
[[problems/analysis/E0973/claims/2026_08_03_tan_wang_huang_chen|Tan, Wang, Huang and Chen]]
(arXiv:2608.02043v3, Theorem 1.1 and Proposition 3.1). The estimate needed
here follows directly from the power sums.

**Proof.** Suppose for some fixed $\lambda>0$ and arbitrarily large $n$
there are tuples as above with $P_n(z)\le e^{-\lambda n}$. Along such
a sequence put

$$
F(t)=\prod_{j=1}^n(1-z_jt)=\sum_{j=0}^n a_jt^j,\qquad R=F'+p_1 F.
$$

Since $F(0)=1$, formal expansion at zero gives

$$
\frac{F'}F=-\sum_{k\ge1}p_k t^{k-1},\qquad
[t^j]R=-\sum_{k=2}^{j+1}p_k a_{j+1-k}\quad(0\le j\le n).
$$

These are all coefficients of $R$. In particular $p_{n+1}$ enters the
bound for the top coefficient $p_1a_n$. With $M=\max_{|t|=1}|F(t)|$,
Cauchy's estimate gives $|a_j|\le M$. Thus for $|t|\le e^{\lambda/4}$

$$
|R(t)|\le M e^{-\lambda n}\sum_{j=1}^n j e^{j\lambda/4}
\le n(n+1)M e^{-3\lambda n/4}.
$$

Fix $1<r<e^{\lambda/4}$ and choose $w_n$ maximizing $|F|$ on $|t|=r$.
The maximum modulus principle gives $|F(w_n)|\ge M$. Choose $\delta>0$
so that $r+\delta<e^{\lambda/4}$ and $1-\delta/(r-1)>e^{-\lambda/4}$.
Every root $\alpha_j=1/z_j$ has modulus at most one. For
$|t-w_n|<\delta$ we have $|t|>1$ and

$$
\frac{|t-\alpha_j|}{|w_n-\alpha_j|}
\ge 1-\frac{\delta}{r-1}>e^{-\lambda/4}.
$$

Multiplying gives $|F(t)|\ge M e^{-\lambda n/4}$, so
$|R/(nF)|\le(n+1)e^{-\lambda n/2}$. Pass to a subsequence with
$w_n\to w$. The fixed disk $D=\{|t-w|<\delta/2\}$ eventually lies in
all these disks, so $R/(nF)\to0$ uniformly there.

On $|t|>1$ we have

$$
G_n(t)=\frac{F'(t)}{nF(t)}=\frac1n\sum_{j=1}^n\frac1{t-\alpha_j},
\qquad |G_n(t)|\le\frac1{|t|-1}.
$$

By Montel's theorem a further subsequence converges locally uniformly
to a holomorphic function $G$. Subtracting $G_n+p_1/n=R/(nF)$ at any
two points of $D$ cancels the unrestricted $p_1/n$. Thus $G$ is constant
on $D$, hence on the connected exterior by the identity theorem. The
bound at infinity forces $G=0$. Yet on the positively oriented circle
$|t|=2$ each term $1/(t-\alpha_j)$ integrates to $2\pi i$, even when
roots repeat. Thus $\int_{|t|=2}G_n(t)\,dt=2\pi i$, contradicting
uniform convergence to zero there.

Taking $\lambda=\log C$ gives the negative answer. Under either
normalization convention the infimum $m_n$ satisfies
$e^{-\lambda n}\le m_n\le n$ eventually, the upper bound coming from
the all-ones tuple. Taking $n$th roots and then letting $\lambda$
decrease to zero gives $m_n^{1/n}\to1$.

**Depends on.** Nothing in this wiki. The proof assumes no bound from
either paper.

**Acceptance.** Plasma AI accepted the written proof on 22 December
2026 UTC. An independent mathematical reviewer (GPT-6) reported
**refutation-failed** in the
[[problems/analysis/E0973/claims/evidence/verify/whole_claim/report|review]].
A distinct mathematical grader (GPT-6) gave the report a
[[problems/analysis/E0973/claims/evidence/verify/whole_claim/grade|grade]]
of **PASS**. Both worked in fresh contexts that day. The proof above
expands the reviewed reconstruction using the estimates in the report.
The review covers the strict bound, the negative answer and both infimum
limits. It does not assess the original papers, attribution, the sharper
residual estimate or any Lean development.

**Postings.** The result was filed on the erdosproblems.com proof-claims tab on
15 July 2026 by Ruiyi Yang (login RayYoung) for the three authors, with an
Overleaf write-up; the tab names GPT 5.6 Sol Pro, and the claim's notes say that
generative AI assisted the exploratory stage and that the authors then rewrote
the proof. The arXiv preprint followed on 24 July 2026 and listed no journal
reference on 2026-10-07. The erdosproblems.com label was unchanged (OPEN; page
last edited 23 January 2026, before the claim) and its commentary does not name
the authors. The formal-conjectures statement file marks the problem
research solved with the answer no, citing this paper, and leaves its own
proof unfilled.

**Lean repository.** The tab links a Lean 4 repository (Lean v4.19.0, hosted
under the login miracleqihe), whose README says that it machine-checks the
polynomial and logarithmic-derivative identities, the Cauchy-transform bounds
and the final contradiction step, but that the full theorem is not claimed as
Lean-formalized: the series truncation and the analytic estimates of its Lemmas
3.1 and 3.2 are left to a written audit. A thread comment of 17 July 2026 made
the same point, and the submitter replied that the repository reflects an
earlier, incomplete stage of the work. The link is therefore recorded as code,
not as a formalization, and the corpus has built nothing. Tan, Wang, Huang
and Chen credit Luo, Yang and Zhu with the first negative answer.
