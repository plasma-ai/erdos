---
name: problems/number_theory/E0963/claims/evidence/verify/second_reader_small_cases/report
title: "Second reader's report on the floor bound for n up to 63"
desc: |
  The report of 2026-12-05 of a second reader on the four statements behind
  $f(n)\ge\lfloor\log_2n\rfloor$ for every $n\le63$ on Plasma AI's claim
  page for Problem 963: verdict STANDS on each of the four.
created: 2026-12-05T03:53:20Z
updated: 2026-12-05T03:53:20Z
---

***

VERDICT: STANDS STANDS STANDS STANDS

### 1. Statements the corpus may file

For a finite real set $B$, dissociation means that all $2^{|B|}$ subset sums, including the empty sum, are distinct. Subtracting equal sums of distinct subsets and cancelling their intersection gives a nontrivial zero relation with coefficients in $\{-1,0,1\}$. Conversely, the positive and negative supports of such a relation give two distinct subsets with equal sums. Write $d(X)$ for the maximum size of a dissociated subset of $X$, with $d(\varnothing)=0$, and $f(n)=\min_{A\subset\mathbb R,\ |A|=n}d(A)$ for integers $n\ge1$. Entry, lines 23–51 (the entry put to the reader)

- **(a)** For every finite set $O$ of positive odd integers with $d(O)\le4$, $|O|\le 2^{d(O)-1}$.
- **(b)** For every finite set $P$ of positive reals with $d(P)\le4$, $|P|\le 2^{d(P)}-1$.
- **(c)** For every finite set $A\subset\mathbb R$ with $d(A)\le4$, $|A|\le 2^{d(A)+1}-1$. In particular, every 32-element real set contains a dissociated subset of exactly five elements.
- **(d)** For every integer $1\le n\le63$ and every $n$-element $A\subset\mathbb R$, there is a dissociated $B\subseteq A$ with $|B|\ge\lfloor\log_2 n\rfloor$. Equivalently, $f(n)\ge\lfloor\log_2 n\rfloor$ throughout that range.

### 2. Absolute values and integer realization

**Proof sketch, lines 61–65 — correct.** A zero gives a one-term relation and an antipodal pair gives a two-term relation. A dissociated subset of $A$ therefore maps injectively into $P=\{|a|:a\in A,\ a\ne0\}$. Flipping individual signs bijects ternary coefficient vectors and preserves dissociation. Conversely, each dissociated subset of $P$ lifts by choosing one original sign for each magnitude. Thus $d(P)=d(A)$. There are at most two preimages per magnitude and at most one zero, so $|A|\le2|P|+1$. The reverse reduction uses $\{0\}\cup P\cup(-P)$, of size exactly $2|P|+1$ and dimension $d(P)$. Proof sketch (`wiki/research/erdos_963/proof_sketch.md`, line 59)

**Lines 67–73 — correct.** Take a basis $b=(b_1,\ldots,b_s)$ over $\mathbb Q$ of the span of the inputs $x_i$, and rational vectors $c_i$ with $x_i=c_i\cdot b$. For each ternary coefficient vector $\varepsilon$ put $w=\sum_i\varepsilon_i c_i$. Then $w\cdot b=0$ exactly when $w=0$. Over the finite list of nonzero $w$, choose a rational vector $q$ with

$$
\|q-b\|_\infty<\min_{w\ne0}\frac{|w\cdot b|}{2\|w\|_1}.
$$

Rounding each coordinate of $b$ to a sufficiently fine rational grid achieves this. For nonzero $w$ the evaluation error is less than $|w\cdot b|/2$, so its sign survives. Zero vectors still evaluate to zero. Clear the denominators of all $c_i\cdot q$ by one positive integer. Singleton and difference vectors preserve signs and distinctness. The same ternary relations on every indexed subset preserve its dimension. If the list of nonzero $w$ is empty, the input is empty or consists solely of zero and already has an integer model.

### 3. Valuation layers

**Proof sketch, lines 688–707 — correct.** Display (2) is proposed in all dimensions. Its application here requires only (a). In a positive integer model let $d=d(P)$ and $v_2(m)=\max\{k\ge0:2^k\mid m,\ k\in\mathbb Z\}$. Take the nonempty layers $P_i=\{m\in P:v_2(m)=\nu_i\}$ in order $\nu_1<\cdots<\nu_r$. For $1\le i\le r$, adjoin one representative of each of the $i-1$ earlier layers to a maximum dissociated subset of $P_i$. In a relation using any representative, let $k$ be the least valuation among terms with nonzero coefficient. Exactly one summand is odd after division by $2^k$. A relation using no representative is excluded by dissociation inside $P_i$. Hence $d(P_i)+i-1\le d$. Nonempty layers have $d(P_i)\ge1$, so $r\le d$.

Scaling $P_i$ by $2^{-\nu_i}$ preserves every relation and gives positive odd integers. For $d\le4$, each layer therefore has $|P_i|\le2^{d(P_i)-1}\le2^{d-i}$. The exact sum is

$$
|P|\le\sum_{i=1}^{r}2^{d-i}=2^d-2^{d-r}\le2^d-1.
$$

At $r=0$ the sum is zero. This proves (b) from (a). Since $d(A)=d(P)=d$, the absolute-value count gives $|A|\le2(2^d-1)+1=2^{d+1}-1$, proving (c).

### 4. Five positive odd integers

**Proof sketch, lines 709–716 — correct.** Reducing a relation on odds modulo two shows that its support has even size. A two-term relation would make its elements equal or negatives of one another. Thus every pair of distinct positive numbers and every triple of distinct positive odds is dissociated. On ordered positive odds $a<b<c<t$, a dependence uses all four terms, with at least one on each side. In a one-against-three equality the singleton must be the largest. Of the pairings, $a+b<c+t$ and $a+c<b+t$ leave only $a+t=b+c$. The two possible values of $t$ in a dependence are therefore $a+b+c$ and $b+c-a$.

**Lines 717–724 — correct.** Suppose every quadruple of the positive odds $a<b<c<d<e$ is dependent. Both $d$ and $e$ must take one of those two distinct values. Since $2a>0$, their order forces $d=b+c-a$ and $e=a+b+c$. In particular $d-c=b-a>0$ and $e-d=2a>0$. For each $t\in\{b,c\}$ the quadruple $a<t<d<e$ is ordered as used. Its dependence gives either $e-d=a+t$ or $e-d=t-a$, hence $t=a$ or $t=3a$. Both $b$ and $c$ exceed $a$, so both would equal $3a$, contradicting $b<c$. Any five distinct positive odds thus contain a dissociated four-set. This gives (a) through dimension three by taking subsets. At dimension zero the only positive set is empty, and $0\le2^{-1}$.

### 5. Nine positive odd integers

**Proof sketch, lines 728–733 — correct.** Suppose $O=\{x_1,\ldots,x_9\}$ consists of positive odds $x_1<\cdots<x_9$ and $d(O)\le4$. The five-odd result gives $d(O)\ge4$, hence equality under this supposition. For every dissociated four-set $D\subset O$ and every $x\in O\setminus D$, a relation on $D\cup\{x\}$ exists and uses $x$. Its support is even, at most five, and cannot be two. It has size four, so $x$ is a signed sum of exactly three distinct members of $D$.

The unqualified reading of entry line 105 is wrong. The nine odds $\{3^j:0\le j\le8\}$ have 512 distinct subset sums by base-three expansion, hence dimension nine. With $D=\{1,3,9,27\}$ even $81$ exceeds the largest triple sum $3+9+27$. Lines 105–107 of the entry need the contrary hypothesis already present in the proof.

**Lines 735–746 — correct.** For $0<p<q<r$ the four absolute full-support sums are $p+q+r$, $p+r-q$, $q+r-p$, and $|p+q-r|$. Each of the first three exceeds $p$. Entry line 108 needs “absolute” or “positive represented value”, since $-1-3-5=-9<1$ is also a signed sum. A triple of $D$ can represent at most one positive value below $\min D$. If the largest four $u=x_6<v=x_7<w=x_8<M=x_9$ were dissociated, the five elements below $u$ would need representation by just $\binom{4}{3}=4$ triples. Thus those four are dependent. The classification in finding 4 gives $M=u+v+w$ or $u+M=v+w$, in both cases $|v+w-M|=u$.

**Lines 748–756 — correct.** Set $a=x_5$. Dependence of the ordered $a<v<w<M$ would give $|v+w-M|=a$, impossible since $a<u$. In this new dissociated four-set the triple $\{v,w,M\}$ has only one candidate **below $v$**, namely $u>a$. This is the scope of “only” in entry line 112. It covers none of $x_1,\ldots,x_4$. The other three triples cover at most three such values altogether, contradicting the required four. Any set with at least nine positive odds contains a nine-subset, so (a) holds also at dimension four.

### 6. Constants and endpoints

**Proof sketch, lines 721–724 and 756–760 — correct.** For $d=0,1,2,3,4$ respectively, the integer upper bounds in (a) are $0,1,2,4,8$, those in (b) are $0,1,3,7,15$, and those in (c) are $1,3,7,15,31$. At $d=4$ the layer sum is at most $8+4+2+1=15$ and $2\cdot15+1=31$. By contraposition the sizes $2,4,8,16,32$ suffice for dimensions at least $1,2,3,4,5$, respectively. Each guarantee persists at larger sizes by taking a subset, and a dissociated set can be trimmed to the desired size.

For $n=|A|\ge1$ and $d(A)\le4$, (c) gives $n<2^{d(A)+1}$, hence $\lfloor\log_2 n\rfloor\le d(A)$. For $d(A)\ge5$ and $n\le63$, the floor is at most five. At $n=1$ it is zero, attained by $A=\{0\}$. Indeed, $\varnothing$ and $\{0\}$ are the only real sets of dimension zero. At $n=64$ the floor is six, while (c) guarantees only five. This is the endpoint of the deduction, with no implication of failure at 64.

### 7. Independent exact checks (entry, lines 80–118)

I computed $d$ for every subset in each window below. From a dissociated subset with sum set $S$, adjoining a fresh $x$ preserves dissociation exactly when $S$ and $S+x$ are disjoint. I enumerated all subsets passing that test and took the maximum size inside each tested set. The signed calculation used the original signed summands. The tests compared the resulting dimensions with the absolute-value, layer, odd-set, and cardinality assertions above. [Verification program](util/verify.py)

| Integer window | Subsets tested | Largest sizes found at $d=0,1,2,3,4$ |
|---|---:|---|
| Odd integers from 1 through 43 | 4,194,304 | 0, 1, 2, 4, 7 |
| Integers from 1 through 20 | 1,048,576 | 0, 1, 3, 6, 13 |
| Integers from $-10$ through 10 | 2,097,152 | 1, 3, 7, 13, 21 |

- Among all 26,334 five-sets and 497,420 nine-sets in the odd window, the minimum dimensions were four and five. I enumerated full-support sign patterns through size five. In 237 ordered quintuples the first two quadruples in finding 4 were dependent. Of these, 33 reached the $b=3a$ branch and 10 reached the $c=3a$ branch, with no overlap.
- All 82,160 increasing triples from 1 through 80 passed the small-value test. In the odd window, all 53,124 dependent extensions $(D,x)$ of dissociated four-sets had the required triple representation. All 3,591 choices of a dependent top four and a smaller replacement $a$ passed both the dissociation and three-candidate checks.
- I checked the geometric identity for every $0\le r\le d\le100$ and the representative argument on layers of valuations $0,2,37,201,1024$. On an 11-element configuration in $\mathbb Q(\sqrt2)$ containing zero, opposite signs and near cancellation, integer comparisons using squares gave the signs of all $3^{11}=177,147$ ternary evaluations. The rational realization preserved every sign, including all 1,473 zeros.
- For each $1\le n\le128$ I verified the witness $\{-2^j:0\le j<\lfloor\log_2 n\rfloor,\ j\in\mathbb Z\}$ in the centered integer interval of length $n$. Direct searches gave $d([-16,15]\cap\mathbb Z)=5$, $d([-31,31]\cap\mathbb Z)=6$, and $d([-32,31]\cap\mathbb Z)=6$. These are individual cases beyond the window enumeration.

### 8. Filing context and limits

**Entry, lines 120–140.** The research index already records the range through 63. Clause (d) can go in the pending claim page’s “Covers” paragraph with arbitrary real sets as its domain. The proof rests on the two reductions, valuation layers, and the five- and nine-odd arguments above. It invokes no published theorem or external data. The claim page’s Lean warrant belongs to L22. The same research note separately records stronger positive bounds $U_3=6$ and $U_4=14$, so (b) should be filed as an upper bound without a sharpness claim. Research index, lines 106–110 (`wiki/research/erdos_963/_index.md`) · Claim page, lines 32–78 (`wiki/problems/number_theory/E0963/claims/2026_10_19_plasma_ai.md`) · Separate bounds, lines 225–250 (`wiki/research/erdos_963/proof_sketch.md`)

The L22 bound is $\log_2(n/(1+\log_2 n))$. At $n=32$, $4<32/6<8$ gives an integer guarantee of three. At $n=3$, $1+\log_2 3<3$ already gives the requested one by integrality. L212 also gives the requested bound for nonempty positive sets satisfying $\max P\le(4/3)\min P$. Thus “only … reaches the asked value” is too broad. Erdős’s printed statement on p. 188 gives, among $n$ given numbers, $k\ge\lfloor\log n/\log3\rfloor$ with all $2^k$ binary subset sums distinct. Here the inputs are distinct reals. The greedy derivation puts every element in the ternary span of any inclusion-maximal dissociated $D$, since a dependence on adjoining an omitted element must use it. Thus $n\le3^{|D|}$ gives the **ceiling** $\lceil\log_3 n\rceil$, which is four at $n=32$. Erdős transcription, line 317 (a transcription of Erdős’s paper of 1965, which is not held)

For BAKKAOUI’s $\{1,\ldots,10,12,13,15\}$ I verified the dissociated $\{1,2,4,8\}$ and a collision in each of the 1,287 five-subsets. Hence its dimension is four and $3\le f(13)\le4$. A bounded search alone cannot prove the target for all real sets and all $n$. A single certified finite counterexample would disprove it. Problem page, lines 157–180 (`wiki/problems/number_theory/E0963/_index.md`)

**Outside this review** were the unrestricted odd-set inequality, the general floor bound, optimal constants, the separate proofs of L22, L212, L213 and the stronger recursion, the Lean build, the thread’s original search runs, and historical priority. The corpus records the general question as open. Report file (this report)
