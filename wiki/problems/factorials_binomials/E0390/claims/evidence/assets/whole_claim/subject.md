# Problem 390

Frozen 2026-12-22 04:58:21 UTC. No native L-claim is consumed.

## wiki/problems/factorials_binomials/E0390/_index.md

**Statement.** Let $f(n)$ be the minimal $m$ such that

$$
n! = a_1\cdots a_k
$$

with $n< a_1<\cdots <a_k=m$. Is there (and what is it) a constant $c$ such that

$$
f(n)-2n \sim c\frac{n}{\log n}?
$$

**Formulation.** The erdosproblems.com wording is the question of Erdős and
Graham [ErGr80, display (6), printed p. 75], who write
$n!=(n+i_1)\cdots(n+i_k)$ with $0<i_1<\cdots<i_k$ and ask for the constant in
$\min i_k=n+cn/\log n$, and of Erdős, Guy and Selfridge [EGS82, p. 244]. The
logarithm is natural: [EGS82] writes $\ln$, and every constant below is for
the natural logarithm. For $n\le2$ no product of integers greater than $n$
equals $n!$, so $f(n)$ is defined for $n\ge3$.

## wiki/problems/factorials_binomials/E0390/claims/2026_07_18_wang.md

**Claim.** Shouqiao Wang's manuscript "A Proposed Solution to Erdős Problem
390" (in the author's GitHub repository, uploaded 2026-07-18 and revised on
2026-07-19 and 2026-07-22; the link pins the revision of 2026-07-28 that
added the Lean development) answers the question of
[[problems/factorials_binomials/E0390/_index|Problem 390]] yes, with an
explicit constant. For $f(n)$ the least $m$ such that $n!=a_1\cdots a_k$ with
$n<a_1<\cdots<a_k=m$, its Theorem 1.1 states

$$
f(n)=2n+C_0\frac{n}{\log n}+o\Bigl(\frac{n}{\log n}\Bigr),\qquad
C_0=\frac{4029639598}{25970038185}=0.15516\ldots
$$

## Written proof and calculation

Shouqiao Wang, [pinned 28 July 2026 edition](https://github.com/ShouqiaoW/erdos/blob/61325b10bbdc29f4fb5e0618b414b9f2189333ad/390/paper.pdf),
wang.pdf. The subject includes Theorem 1.1, Lemma 3.2, Theorem 10.3
and both directions of the asymptotic. The appendix and the inert
copy of [numerical_verifier.py](https://github.com/ShouqiaoW/erdos/blob/61325b10bbdc29f4fb5e0618b414b9f2189333ad/390/numerical_verifier.py)
with added .txt supply the rational allocation check for Lemma 4.1.
At the freeze no computation had been run. The mathematical correspondence
and finite assertions are both in scope. No formal audit is a premise.

## Premises

- [Hildebrand and Tenenbaum 1993](https://www.numdam.org/item/JTNB_1993__5_2_411_0.pdf),
  smooth.pdf, source PDF pages 1–5, 12–14, 22–23. Use Theorem 1.8,
  (1.29) and Lemma 3.1 for Wang Theorem 2.1, including the convention
  at integral arguments.
- [Thorner and Zaman v3](https://arxiv.org/abs/1803.02823v3),
prime-counting.pdf p. 1, (1.1)–(1.2), supplies the unconditional
Chebotarev estimate. For the prime number theorem take the trivial
extension of the rationals. For a fixed extension the possible exceptional
term with a fixed exponent below 1 is absorbed for sufficiently large x.
Use the unconditional formula only. [Villarino v3](https://arxiv.org/abs/math/0504289v3), mertens.pdf p. 4,
Theorems 3–4, states the reciprocal prime sum estimate. Wang §2.2 also gives the classical Mertens product
  with reciprocal product asymptotic to exp(γ) log x and bounded error.
- [Ford 2023](https://ford126.web.illinois.edu/sieve2023.pdf),
  sieve.pdf pp. 4–5 and 44–45, Theorem 4.1, is an alternative
  interval sieve statement. The unrestricted remainder with weights
  supported up to R is O(R²) for bounded interval errors. The sharper
  Montgomery–Vaughan Theorem 3.2 cited in §2.3 is stated by Wang only.
  Account for the denominator in the claimed error or justify that
  the weaker version suffices at every use, including (6.46).
- [Last and Penrose](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf),
  mecke.pdf, source PDF pages 37–42, Theorems 4.1 and 4.4. The
  conditioning at a specified total in §2.4 remains in scope.
- The asymmetric Lovász local lemma is stated in §2.5, with the
  dependency digraph and inequalities used here. The cited textbook
  is absent. [Nagura 1952](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf),
  nagura.pdf pp. 180–181, gives the interval theorem for the infinite
  tail. Keep any unestablished premise explicit.

Supplement frozen 2026-12-22 04:59:06 UTC.
[Moser and Tardos v3](https://arxiv.org/abs/0903.0544v3), lll.pdf,
Theorem 1.1, supplies the asymmetric local lemma for a finite family.
Check joint independence from events outside the specified neighborhood.
