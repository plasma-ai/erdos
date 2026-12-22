---
name: problems/analysis/E0973/claims/evidence/verify/whole_claim/report
title: "Problem 973 — Independent review of the exterior power sum bound"
desc: |
  Review for Problem 973. The review covers the printed question without the
  sharper residual bound.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 973 — Independent review of the exterior power sum bound

***

## Subject and independence

I reviewed the whole written claim as an independent mathematical reviewer
(model GPT-6) on 2026-12-22 at 00:55 UTC. The supplied snapshot
`973/subject.md` was frozen on 2026-12-22 at 00:54:37 UTC. It contains the
printed question (lines 5–13), the claim and scope (15–26), and the proof
and consequences (28–59). I checked the eventual strict bound for the
inclusive range $2,\ldots,n+1$, both with and without $z_1=1$, the answer
to the question and the two infimum limits. The independent checks below
are analytic. There are no code or data inputs.

The allowed and actual read set was `973/subject.md`, `973/verification.md`,
`906/subject.md` and `906/verification.md`, relative to the supplied pair
of snapshots. The two verification texts agree. Only the first subject
supplies mathematics for this report. No underlying repository path or
revision was supplied for it. This report identifies the unchanged snapshot
by its supplied location and freeze time. It does not establish identity
with a separate repository copy.

I had a fresh review context, no part in constructing either argument and
no prior reliance on either result. I saw no private reasoning, earlier
assessment, advocacy or outside search results. I used only the supplied
material and standard mathematics.

## Restatement

For $n\ge2$ and any complex $n$-tuple with $|z_j|\ge1$, repetitions allowed,
put
$$
P_n(z)=\max_{2\le k\le n+1}\left|\sum_{j=1}^n z_j^k\right|.
$$
For every real $\lambda>0$ there exists an integer $N(\lambda)$ such that
$P_n(z)>e^{-\lambda n}$ for every $n\ge N(\lambda)$ and every such tuple.
Thus even requiring $z_1=1$ cannot give a single $C>1$ with
$P_n(z)<C^{-n}$ achievable for every $n\ge2$. For each of the two choices
of admissible tuples, $(\inf_z P_n(z))^{1/n}\to1$. There is no assertion
of an effective threshold, attainment of the infimum or a sharper rate.

## Weakest steps

### 1. The coefficient at the upper endpoint

If the strict bound fails, some fixed $\lambda>0$ admits an increasing
sequence of integers $n$ with an admissible tuple for each and
$P_n\le e^{-\lambda n}$. Write $p_k=\sum_j z_j^k$. Since $F(0)=1$,
formal division is legitimate even if the nearest root tends to zero.
With $F(t)=\prod_j(1-z_jt)=\sum_{j=0}^n a_jt^j$,
$$
\frac{F'}F=-\sum_{k\ge1}p_kt^{k-1},\qquad F'(0)=-p_1.
$$
Thus $R=F'+p_1F$ has zero constant term and for $1\le j\le n$,
$$
[t^j]R=-\sum_{k=2}^{j+1}p_k a_{j+1-k}.
$$
At $j=n$ the left side is $p_1a_n$ and the last summand on the
right is $-p_{n+1}$. This controls a term containing the unrestricted
first power sum. No coefficient above $n$ occurs. Cauchy's estimate gives
$|a_j|\le M=\max_{|t|=1}|F(t)|$, with $M\ge1$. Bounding the $j$ summands
at degree $j$ gives, for $|t|\le e^{\lambda/4}$,
$$
|R(t)|\le M e^{-\lambda n}\sum_{j=1}^n j e^{j\lambda/4}
\le \tfrac12 n(n+1)M e^{-3\lambda n/4}.
$$
Only the polynomial is evaluated outside the disk of convergence of the
formal expansion.

The endpoint really matters. Let $Q(s)=\sum_{j=0}^n s^j/j!$ and take a
root $u$ of largest modulus. The roots of $F(t)=Q(ut)$ have modulus at
most one and include $1$. They are nonzero, so their reciprocals, with
$1$ first, give an admissible tuple. Here $p_1=-u$ and
$R=-u^{n+1}t^n/n!$. Dividing by $F$ at zero yields
$p_2=\cdots=p_n=0$ and $p_{n+1}=u^{n+1}/n!$. The product of the root
moduli of $Q$ is $n!$, so $|u|^n\ge n!$ and $|p_{n+1}|\ge |u|>1$.
Dropping the last index would invalidate the conclusion.

### 2. A single disk for all members of a subsequence

Fix $1<r<e^{\lambda/4}$. A maximizer $w_n$ on $|t|=r$ exists by compactness,
and the maximum modulus principle gives $|F(w_n)|\ge M$. Choose
$$
0<\delta<\min\{e^{\lambda/4}-r,\ (r-1)(1-e^{-\lambda/4})\}.
$$
For $|t-w_n|<\delta$ and $\alpha_j=1/z_j$, one has
$|w_n-\alpha_j|\ge r-1$ and
$$
\frac{|t-\alpha_j|}{|w_n-\alpha_j|}
\ge1-\frac{\delta}{r-1}>e^{-\lambda/4}.
$$
The leading coefficient cancels in the product of these ratios. Hence
$|F(t)|\ge M e^{-\lambda n/4}$ throughout this disk, which lies in
$1<|t|<e^{\lambda/4}$. The quotient $|R/(nF)|$ is bounded there by
$(n+1)e^{-\lambda n/2}$, independently of the tuple. Pass to a subsequence
with $w_n\to w$. For all its sufficiently large indices the fixed disk
$D=\{|t-w|<\delta/2\}$ lies in the corresponding moving disk.

### 3. The limit and its contour integral

On the connected exterior $\Omega=\{|t|>1\}$,
$$
G_n(t)=\frac{F'(t)}{nF(t)}=\frac1n\sum_{j=1}^n\frac1{t-\alpha_j},
\qquad |G_n(t)|\le\frac1{|t|-1}.
$$
The bound is uniform on each compact subset, so Montel's theorem gives
a further subsequence converging locally uniformly to a holomorphic $G$.
For any $s,t\in D$, subtract the identities
$G_n+p_1/n=R/(nF)$ at $s$ and $t$. The difference tends to zero, hence
$G(s)=G(t)$. The identity theorem extends constancy to $\Omega$, and
the pointwise bound at arbitrarily large radii forces the constant to be
zero. On the positively oriented circle $|t|=2$ each summand before
averaging integrates to $2\pi i$, including repeated roots. Uniform
convergence there bounds the integral of $G_n-G$ in modulus by
$4\pi\max_{|t|=2}|G_n-G|\to0$. This contradicts the exact integral.

## Strongest attack

I tried to let large $z_j$ make $p_1/n$ diverge while the points of
maximal modulus moved, so that local cancellation would give no constraint
on a limit. The common disk and the subtraction in step 3 eliminate both
possibilities. In fact $p_1/n=-G_n(w)+o(1)$ on this subsequence. There is
also a pointwise obstruction to a zero limit. For $|t|=r>1$ and
$q=\alpha_j/t$, direct multiplication by $|1-q|^2$ gives
$\operatorname{Re}(1/(1-q))\ge1/(1+|q|)\ge r/(r+1)$.
Thus $\operatorname{Re}(tG_n(t))\ge r/(r+1)$ even when many reciprocals
approach the unit circle or zero. The proposed escape fails.

## Consequences and extrema

Taking $\lambda=\log C$ excludes the required strict upper bound for every
sufficiently large $n$ for that $C$. For either admissible family let
$m_n=\inf_z P_n(z)$. The all-ones tuple gives $0\le m_n\le n$. The proved
pointwise strict lower bound gives only $m_n\ge e^{-\lambda n}$ eventually,
which suffices. Thus $\liminf m_n^{1/n}\ge e^{-\lambda}$ for each fixed
$\lambda>0$ and $\limsup m_n^{1/n}\le\lim n^{1/n}=1$. Letting $\lambda$
decrease to zero after taking the lower limit proves both limits.

## Premises and ledger

The statement, proof and final consequences consume no local claim or
ledger row. No standing, pending promotion, stale dependency or order of
acceptance between the two subjects enters the argument. No live ledger
was supplied or consulted. The only assumptions are the stated domain,
indices and fixed positive $\lambda$. The deductions above use standard
polynomial identities, compactness, Cauchy's estimates, the maximum
modulus principle, Montel's theorem, the identity theorem and the integral
of a simple pole. Their hypotheses are checked at the points of use.

The supplied references to *Exterior power sums*, arXiv:2607.22017v1,
Theorem 1.1, and arXiv:2608.02043v3, Theorem 1.1, are unread. Neither
theorem supplies a bound used here. The attribution of the methods and
the comparison with those sources remain unchecked. The residual identity
and estimates have been derived directly.

## Checklist

- **Quantifiers and scope — verified.** Failure includes equality and gives
  unbounded bad indices for one fixed $\lambda$. All tuples at those
  indices are covered. There is no almost-all qualification or discarded
  exceptional set.
- **Circularity — clear.** No equivalent bound is assumed. There is no
  induction or termination assertion.
- **Model and conventions — verified.** The reciprocal roots encode every
  original tuple with multiplicity. The limiting contradiction uses an
  exact invariant of the original functions. No relaxed model, model-class
  classification or axiom extension is involved.
- **Finite and statistical overreach — absent.** No finite test, statistical
  inference, independence assumption or heuristic averaging supports the
  universal result.
- **Uniformity — verified.** The radii depend only on $\lambda$ and the
  selected $r$. The estimates cover the full infinite family, even with
  unbounded entries. No uniformity as $\lambda\downarrow0$ is used.
- **Extremal conclusions — verified.** Circle maxima exist. The two
  infima are bounded in the requested units and need no minimizers.
- **Consequences and composition — verified.** The endpoint, normalization,
  strict inequalities and root limits were checked separately. All needed
  existence and boundedness hypotheses are supplied.
- **Computation — inapplicable.** There are no numerical enclosures, caps,
  test inputs, failure exits or computational certificates.
- **Reproduction — inapplicable.** No programs, rerun claims, cached
  results or computational checks are used.
- **Source and verdict fidelity — limited to the supplied text.** The
  logical conclusion matches the printed question. No earlier verdict is
  quoted. External bibliographic comparisons are outside this finding.

## Verdict

**refutation-failed** for the whole written mathematical claim, including
the negative answer and both limits. The sharper estimate excluded in the
snapshot and the accuracy of the literature attributions are unassessed.
