# Sharp bounds and extremal configurations for divisible-sum-free sets in the upper half

BSc Pablo Poletti

Independent researcher, Argentina

`lic.poletti@gmail.com`

**Abstract**

For a positive integer $r$, a finite set $A$ of positive integers has property $\mathcal{P}_r$ if no member of $A$ divides a sum of exactly $r$ strictly larger members of $A$, with repetitions allowed. For every integer $r \ge 3$ and every such nonempty set $A$ of maximum $M \ge 128r^2(r+1)$ contained in $(M/2, M]$, we prove the sharp bound $|A| \le \lceil M/(r+1) \rceil$. At fixed maximum, the extremizers are the top interval and, precisely when $M \equiv r \pmod{r+1}$, a second interval with one missing point. We also establish a quantitative stability statement. We also prove that a sufficiently dense population in the upper half of a set with property $\mathcal{P}_r$ precludes any element in its lower half. The argument combines Kneser's theorem, growth of a common congruence modulus and an elementary reflection. It does not require computational certificates.

**2020 Mathematics Subject Classification:** 11B75, 11P70.

**Keywords:** divisibility, sumsets, Kneser's theorem, Erdős–Sárközy problem, extremal sets.

## 1 Introduction

In 1970 Erdős and Sárközy [3] initiated the study of sequences in which a term cannot divide the sum of two larger terms. The finite two-summand question is recorded as Problem 13 in the Erdős Problems catalogue [5]. With repetitions permitted, the eventual exact bound $\lceil N/3 \rceil$ for subsets of $[1, N] \cap \mathbb{Z}$ was proved by Bedert [2, Theorem 2]. Related questions concerning non-averaging and non-dividing sets were investigated by Abbott [1], under different restrictions on the summands.

Erdős later considered the analogous question with $r$ summands [4, Section 4]. In the formulation recorded in [5], the question is whether, for every fixed positive integer $r$, a constant $C_r$ exists such that

$$|A| \le \frac{N}{r+1} + C_r$$

whenever $A \subseteq [1, N] \cap \mathbb{Z}$ has property $\mathcal{P}_r$, as defined in the abstract. A formalized proof of this general additive-error bound has been reported at Conjectures.io [6]. The associated Lean proof's statement `one_block` gives the upper-half estimate $|A| \le N/(r+1) + 6 + r$ for $r \ge 3$. Its auxiliary argument `one_block_aux` uses Kneser's theorem and growth of a common congruence modulus; we build on that mechanism.

Our contribution is a quantitative refinement for the upper half. If $M = \max A$, $A \subseteq (M/2, M]$ and $M \ge 128r^2(r+1)$, the bound becomes exactly $\lceil M/(r+1) \rceil$. We determine every equality case at fixed maximum, bound the number of holes in near-extremal sets, and show that a sufficiently dense upper-half population excludes all lower-half elements. The threshold is sufficient, not claimed optimal. The proofs use Kneser's theorem and elementary arguments, not the general additive-error theorem or computational certificates. The unrestricted eventual exact bound is outside the scope of this paper.

## 2 Definitions and notation

Let $A \subseteq \mathbb{Z}_{>0}$ be a nonempty finite set of positive integers, and let $M = \max A$. For real numbers $u \le v$, write $[u, v]_{\mathbb{Z}} = [u, v] \cap \mathbb{Z}$ and $(u, v]_{\mathbb{Z}} = (u, v] \cap \mathbb{Z}$. The notation $|B|$ denotes the cardinality of a finite set $B$. For a positive integer $r$, property $\mathcal{P}_r$ means that

$$\text{for every } a \in A \text{ and } b_1, \ldots, b_r \in A \text{ with } b_i > a \text{ for all } i, \qquad a \nmid \sum_{i=1}^{r} b_i.$$

The $b_i$ need not be distinct; the condition concerns exactly $r$ summands, not at most $r$. For example, $\{5, 6, 9\}$ satisfies $\mathcal{P}_3$ but not $\mathcal{P}_2$: the possible triple sums at the pivot $5$ are $18, 21, 24, 27$, and the only one at $6$ is $27$, whereas $5 \mid (6 + 9)$. Property $\mathcal{P}_r$ is inherited by subsets. For a nonempty set $B$ with maximum $M$, its upper-half population is $B \cap (M/2, M]_{\mathbb{Z}}$; a hole in an integer interval is an integer in the interval that does not belong to $B$.

For subsets $C, D$ of an additive abelian group, let $C + D = \{c + d : c \in C, d \in D\}$. For $j \ge 1$, the notation $jC$ denotes the $j$-fold sumset, allowing repetitions. In a finite abelian group $G$, the stabilizer of a nonempty subset $D$ is the subgroup

$$\operatorname{Stab}_G(D) = \{h \in G : D + h = D\}.$$

A set is aperiodic if its stabilizer is the trivial subgroup. We use the finite-group form of Kneser's addition theorem [7]: if $C, D \subseteq G$ are nonempty and $H = \operatorname{Stab}_G(C + D)$, then

$$|C + D| \ge |C + H| + |D + H| - |H|.$$

In particular, an aperiodic sumset satisfies $|C + D| \ge |C| + |D| - 1$. We will explain the iteration of this inequality when it is first used.

In the rest of the paper, fix an integer $r \ge 3$ and define the parameters

$$\delta = \frac{1}{2r^2(r+1)}, \qquad \alpha = \frac{1}{r+1} - \delta,$$

$$T = 128r^2(r+1), \qquad K = \lceil \log_2(r+1) \rceil.$$

The threshold $T$ depends only on $r$. Whenever $M \ge T$, we have $\delta M \ge 64$. The logarithm in the definition of $K$ is to base $2$.

## 3 A density gap for upper-half sets

**Theorem 1.** *Assume that*

- *$A$ is a nonempty finite set of positive integers with maximum $M \ge T$;*
- *$A \subseteq (M/2, M]_{\mathbb{Z}}$ and $A$ has property $\mathcal{P}_r$;*
- *$|A| \ge \alpha M$.*

*Then*

$$\min A > \frac{r-1}{r} M.$$

*Proof.* We first derive two bounds for the suffix after each of the first $K$ elements. We then show that each such suffix is confined to a single residue class of a small modulus. Combining these classes forces a contradiction.

**Step 1. Set up the suffixes and their quotient groups.**

Since $\alpha M = (2r^2 - 1)\delta M > K$ (using $K \le r$), list the first $K$ elements as $a_1 < \cdots < a_K$. For each $1 \le i \le K$, set $X_i = \{x \in A : x > a_i\}$. These sets are nonempty: $|X_i| = |A| - i \ge \alpha M - i$, and $|X_K| \ge \alpha M - K \ge 1$. As $a_i > M/2$, the length $M - a_i$ is less than $a_i$. Thus reduction modulo $a_i$ is injective on $X_i$.

Let $C_i$ be the image of $X_i$ in the cyclic group $\mathbb{Z}/a_i\mathbb{Z}$. Put $H_i = \operatorname{Stab}_{\mathbb{Z}/a_i\mathbb{Z}}(rC_i)$, $h_i = |H_i|$ and $q_i = a_i/h_i$. The defining property implies $0 \notin rC_i$. Because $rC_i$ is nonempty and is a union of $H_i$-cosets, it cannot contain the zero coset; in particular $q_i \ge 2$ and $|rC_i| \le a_i - h_i$.

Write $Y_i$ for the image of $C_i$ in the quotient by $H_i$. The sumset $rY_i$ is aperiodic by the definition of $H_i$. Any period of $jY_i$ for $1 \le j \le r$ would also be a period of $rY_i$, so the intermediate sumsets are aperiodic. Iterating Kneser's theorem in the quotient yields $|rY_i| \ge r|Y_i| - (r - 1)$. Multiplying by $h_i$ gives

$$r|C_i + H_i| - (r - 1)h_i \le |rC_i| \le a_i - h_i.$$

Consequently $|Y_i| \le c_i := \lfloor (q_i + r - 2)/r \rfloor$. The quotient can be identified with reduction modulo $q_i$, and a class has at most $(M - a_i)/q_i + 1$ representatives in $(a_i, M]_{\mathbb{Z}}$. Using also $|C_i| = |X_i|$ and $C_i \subseteq C_i + H_i$, we obtain

$$r|X_i| \le a_i + (r - 2)h_i, \qquad |X_i| \le (M - a_i)c_i/q_i + c_i. \tag{1}$$

**Step 2. Bound the density in a large quotient.**

For any integer $q \ge r$, set $c = \lfloor (q + r - 2)/r \rfloor$. We have $c/q \le 2/(r + 2)$. This is immediate for $c = 1$, and for $c \ge 2$ it follows from $q \ge (c - 1)r + 2$ and $2q - c(r + 2) \ge (c - 2)(r - 2) \ge 0$.

**Step 3. Force the first suffix into a single residue class.**

Suppose for a contradiction that $a_1 \le (r - 1)M/r$. By the first inequality in (1), the bound $|X_1| \ge \alpha M - 1$, and our assumption on $a_1$, we have $(r - 2)h_1 \ge r(\alpha M - 1) - (r - 1)M/r$. The identity $r\alpha - (r - 1)/r = r\delta$ and $\delta M \ge 64$ then give

$$(r - 2)h_1 \ge r\delta M - r \ge M/[4r(r + 1)].$$

The second inequality uses $M/[4r(r + 1)] = r\delta M/2 \ge 32r \ge r$. Thus $q_1 \le 4(r^2 - 1)(r - 2)$ and $c_1 \le 4r(r - 2)$.

We prove that $q_1 < r$ by considering the following cases.

*Case (a):* $a_1 > 3M/4$. If $q_1 \ge r$, Step 2 and (1) give

$$|X_1| \le \frac{M}{2(r + 2)} + 4r(r - 2).$$

This contradicts $|X_1| \ge \alpha M - 1$ because

$$\alpha - \frac{1}{2(r + 2)} \ge \frac{1}{2(r + 1)}, \qquad \frac{T}{2(r + 1)} = 64r^2 > 4r(r - 2) + 1.$$

*Case (b):* $a_1 \le 3M/4$ *and* $r \ge 4$. We have $r\alpha - 3/4 - r/M \ge 1/80$: the expression $r\alpha - 3/4$ is at least $1/40$, and $r/M \le r/T < 1/80$. Hence $(r - 2)h_1 \ge M/80$, $q_1 \le 60(r - 2)$ and $c_1 \le 60$. If $q_1 \ge r$, Step 2 and (1) give

$$|X_1| \le \frac{M}{r + 2} + 60.$$

This too contradicts the lower bound, since

$$\alpha - \frac{1}{r + 2} \ge \frac{1}{2(r + 1)(r + 2)}, \qquad \frac{T}{2(r + 1)(r + 2)} = \frac{64r^2}{r + 2} > 61.$$

*Case (c):* $a_1 \le 3M/4$ *and* $r = 3$. If $q_1 \ge r$, the original bound $c_1 \le 12$ gives $|X_1| \le M/5 + 12$. But $\alpha - 1/5 = 13/360$ and $13T/360 > 13$, contradicting $|X_1| \ge \alpha M - 1$.

In all three cases $2 \le q_1 < r$, so $c_1 = 1$ and $X_1$ is contained in a single class modulo $q_1$.

**Step 4. Force every remaining suffix into a single residue class.**

For $2 \le i \le K$, both $a_i$ and the elements of $X_i$ belong to $X_1$ and hence to the same class modulo $q_1$. Consecutive members of $\{a_i\} \cup X_i$ differ by at least $q_1 \ge 2$, so $M - a_i \ge 2|X_i|$. From (1) we deduce

$$(r - 2)h_i \ge (r + 2)|X_i| - M \ge \frac{M}{4(r + 1)}.$$

Indeed, $(r + 2)\alpha - 1 \ge 1/[2(r + 1)]$, and $(r + 2)K \le M/[4(r + 1)]$ follows from $K \le r$ and $M \ge T$. It follows that $q_i \le 4(r + 1)(r - 2)$ and $c_i \le 4r$. If $q_i \ge r$, Step 2 and (1) give

$$|X_i| \le \frac{M}{r + 2} + 4r.$$

This contradicts $|X_i| \ge \alpha M - K$, since $T/[2(r + 1)(r + 2)] > 4r + K$. Thus all $q_i < r$ and every $X_i$ is contained in a single class modulo $q_i$.

**Step 5. Combine the moduli and derive the contradiction.**

Define $L_0 = 1$ and $L_i = \operatorname{lcm}(q_1, \ldots, q_i)$, where lcm denotes the least common multiple. For each $j \le i$, the set $X_i$ is contained in $X_j$. Therefore $X_i$ lies in a single class modulo $L_i$. We have $L_1 \ge 2$. For $i \ge 2$, if $q_i \mid L_{i-1}$, then $a_i$ and all of $X_i$ would be congruent modulo $q_i$, because they all belong to $X_j$ for $j < i$. That class would be zero, since $q_i \mid a_i$. This contradicts $0 \notin rY_i$ (repeat any one representative $r$ times). Thus $L_i/L_{i-1}$ is an integer at least $2$ for every $i$. In particular $L_K \ge 2^K \ge r + 1$.

Now $X_K$ lies in a single class modulo $L_K$ in an interval of length less than $M/2$, giving $|X_K| \le M/[2(r + 1)] + 1$. But $|X_K| \ge \alpha M - K$, and the difference of these bounds is

$$(\alpha - 1/[2(r + 1)])M - K - 1 = (r^2 - 1)\delta M - K - 1 > 0.$$

This contradiction proves the theorem. $\square$

## 4 Exact size and extremal structure

**Theorem 2.** *Assume that*

- *$A$ is a nonempty finite set of positive integers with maximum $M \ge T$;*
- *$A \subseteq (M/2, M]_{\mathbb{Z}}$ and $A$ has property $\mathcal{P}_r$.*

*Define*

$$f = \left\lfloor \frac{rM}{r + 1} \right\rfloor, \qquad Q = M - f = \left\lceil \frac{M}{r + 1} \right\rceil.$$

*Then the following conclusions hold.*

1. ***Sharp bound:*** *$|A| \le Q$.*
2. ***Equality:*** *$|A| = Q$ if and only if $A = [f + 1, M]_{\mathbb{Z}}$, or $M \equiv r \pmod{r + 1}$ and $A = [f, M]_{\mathbb{Z}} \setminus \{M - 1\}$.*
3. ***Stability:*** *if, in addition, $|A| \ge \alpha M$, define $d = Q - |A|$ and $a = \min A$. Then $[a, M]_{\mathbb{Z}}$ has at most $2d + 1$ holes.*

*Proof.* **Step 1. Reduce to the dense case.**

If $|A| < \alpha M$, the size bound is immediate and equality is impossible. For the rest of the proof assume $|A| \ge \alpha M$. By Theorem 1, $a > (r - 1)M/r$. If $a > f$, the interval $[a, M]_{\mathbb{Z}}$ contains at most $Q$ integers and hence at most $d$ holes.

**Step 2. Count holes by reflection.**

Suppose instead that $a \le f$. Let $k = f - a \ge 0$ and $D = rM - (r + 1)a \ge (r + 1)k$. Every point of $[M - D, M]_{\mathbb{Z}}$ is strictly larger than $a$, since $M - D - a = ra - (r - 1)M > 0$. The reflection $x \mapsto 2M - D - x$ partitions these $D + 1$ integers into $\lceil (D + 1)/2 \rceil$ orbits of size one or two. Each orbit must contain a hole: if $x$ and its reflection $y$ were both present, then $x + y + (r - 2)M = (r + 1)a$, a sum of exactly $r$ strictly larger members. In a singleton orbit, use the same member twice. Therefore

$$|A| \le Q + k + 1 - \left\lceil \frac{D + 1}{2} \right\rceil \le Q.$$

The last inequality holds because $D \ge (r + 1)k \ge 2k$, so $\lceil (D + 1)/2 \rceil \ge k + 1$. In fact, $d \ge ((r - 1)k - 1)/2$. Since $d, k$ are integers and $r \ge 3$, this implies $k \le d$. The number of holes in $[a, M]_{\mathbb{Z}}$ equals $d + k + 1 \le 2d + 1$.

**Step 3. Identify all equality cases.**

If $d = 0$ and $a > f$, the interval $[a, M]_{\mathbb{Z}}$ has at most $Q$ integers and contains $A$ with $|A| = Q$. Hence $a = f + 1$ and $A = [f + 1, M]_{\mathbb{Z}}$. Otherwise $k = 0$ and $D \le 1$. The case $D = 0$ is impossible because $r$ copies of $M$ would give a multiple of $a$. Thus $D = 1$, equivalent to $M \equiv r \pmod{r + 1}$, and the unique hole must be $M - 1$, the other member of the reflection orbit containing $M$.

**Step 4. Verify that the equality cases are admissible.**

Conversely, the interval $[f + 1, M]_{\mathbb{Z}}$ has $Q$ members and satisfies $\mathcal{P}_r$: at every pivot $x > f$, any $r$ larger summands have sum strictly larger than $rx$ and at most $rM < (r + 1)x$. For the second set, at its minimum $a = f$ we have $rM = (r + 1)a + 1$ and $a > 1$, so the only possible multiple strictly above $ra$ and at most $rM$ is $rM - 1$. Achieving this sum requires one summand $M - 1$ and all other summands equal to $M$. This is impossible because $M - 1$ is absent. At larger pivots the previous interval argument applies. Both displayed sets have maximum $M$ and lie in $(M/2, M]_{\mathbb{Z}}$ under the stated threshold. $\square$

**Corollary 3.** *Let $N \ge 2T = 256r^2(r + 1)$ be an integer. Every set $A \subseteq (N/2, N]_{\mathbb{Z}}$ with property $\mathcal{P}_r$ satisfies $|A| \le \lceil N/(r + 1) \rceil$. The bound is attained.*

*Proof.* For the empty set the bound holds immediately. Otherwise let $M = \max A$. Then $M > N/2 \ge T$, and $A \subseteq (M/2, M]_{\mathbb{Z}}$. Theorem 2 gives $|A| \le \lceil M/(r + 1) \rceil \le \lceil N/(r + 1) \rceil$. The interval $[\lfloor rN/(r + 1) \rfloor + 1, N]_{\mathbb{Z}}$ attains this bound by the same pivot argument. $\square$

**Remark on the threshold.** The conclusion need not hold for small maxima. For $r = 3$, the set $\{5, 7, 8\}$ has property $\mathcal{P}_3$: the triple sums at $5$ are $21, 22, 23, 24$, and the only triple sum at $7$ is $24$. Yet it has three elements, more than $\lceil 8/4 \rceil = 2$. For $r = 2$, the stronger unrestricted eventual bound is already available from Bedert [2].

## 5 Isolation of the upper-half population

**Theorem 4.** *Assume that $A$ is a nonempty finite set of positive integers with maximum $M \ge T$ and property $\mathcal{P}_r$. Define $X = A \cap (M/2, M]_{\mathbb{Z}}$, and assume that $|X| \ge \alpha M$. Then $A = X$.*

*Proof.* **Step 1. Bound the number of holes.**

The set $X$ has maximum $M$ and inherits property $\mathcal{P}_r$. Put $Q = \lceil M/(r + 1) \rceil$, $d = Q - |X|$, $b = \min X$, and $s = M - b$. Let $H$ be the number of holes of $X$ in $[b, M]_{\mathbb{Z}}$. By Theorem 2 and the density assumption,

$$0 \le d \le \delta M + 1, \qquad H \le 2d + 1, \qquad s \ge \frac{M}{r + 1} - d - 1.$$

In particular $s - 4H \ge (2r^2 - 9)\delta M - 14 \ge 0$.

**Step 2. Construct a long interval in the two-fold sumset.**

Since $s \ge 4H \ge 2H$, the interval $[2b + 2H, 2M - 2H]_{\mathbb{Z}}$ is nonempty. For each integer $z$ in this interval, there are at least $2H + 1$ choices of $x \in [b, M]_{\mathbb{Z}}$ such that $z - x \in [b, M]_{\mathbb{Z}}$. At most $H$ choices have $x \notin X$, and at most $H$ choices have $z - x \notin X$. Thus at least one pair belongs to $X$, proving that the entire integer interval is contained in $2X$.

**Step 3. Extend the interval to the $r$-fold sumset.**

Add $r - 2$ endpoint terms, taking $j$ copies of $M$ and $r - 2 - j$ copies of $b$ for $0 \le j \le r - 2$. This produces $r - 1$ translated intervals in $rX$. Their endpoint differences are $2s - 4H$ and their successive starting points differ by $s$. Since $2s - 4H \ge s$, they overlap, so

$$[rb + 2H, rM - 2H]_{\mathbb{Z}} \subseteq rX.$$

The diameter of this interval is $rs - 4H$, which is at least

$$\frac{rM}{r + 1} - (r + 8)d - r - 4 \ge \frac{M}{2}.$$

For the last inequality, substitute $d \le \delta M + 1$ and use $((r - 1)r^2 - r - 8)\delta M \ge 2r + 12$, valid for $r \ge 3$ because $\delta M \ge 64$.

**Step 4. Exclude every lower-half element.**

If an element $a \in A$ satisfied $a \le M/2$, then the integer $z = a\lceil (rb + 2H)/a \rceil$ satisfies $rb + 2H \le z \le rb + 2H + a - 1 \le rM - 2H$, because the interval has diameter at least $M/2 \ge a$. Hence $z \in rX$. All its $r$ summands are strictly larger than $a$, contradicting $\mathcal{P}_r$. It follows that $A = X$. $\square$

**Consequence for the unrestricted problem.** For $M \ge T$, any set with property $\mathcal{P}_r$ and $|A| > \lceil M/(r + 1) \rceil$ must satisfy $|A \cap (M/2, M]_{\mathbb{Z}}| < \alpha M$: otherwise Theorems 4 and 2 give a contradiction. Subtraction shows $|A \cap [1, M/2]_{\mathbb{Z}}| > \delta M$. Thus a hypothetical unrestricted sharp-bound counterexample must have a population of positive linear size in its lower half. This does not rule out such a population.

## Use of AI tools

Generative AI tools (ChatGPT, Codex and Claude) were used in developing the mathematical arguments, checking calculations, auditing proofs and drafting and revising the manuscript.

## References

[1] H. L. Abbott, Extremal problems on non-averaging and non-dividing sets, *Pacific J. Math.* **91** (1980), 1–12.

[2] B. Bedert, On a problem of Erdős and Sárközy about sequences with no term dividing the sum of two larger terms, arXiv:2301.07065 (2023), `https://arxiv.org/abs/2301.07065`.

[3] P. Erdős and A. Sárközy, On the divisibility properties of sequences of integers, *Proc. London Math. Soc.* (3) **21** (1970), 97–101, doi:10.1112/plms/s3-21.1.97.

[4] P. Erdős, Some of my forgotten problems in number theory, *Hardy–Ramanujan J.* **15** (1992), 34–50, doi:10.46298/hrj.1992.125.

[5] T. F. Bloom, Erdős Problems, Problem 13, `https://www.erdosproblems.com/13`.

[6] Jordan, Erdős 13—general, formalized proof reported at Conjectures.io (2026), verification record and solution (record dated 2026).

[7] M. Kneser, Abschätzung der asymptotischen Dichte von Summenmengen, *Math. Z.* **58** (1953), 459–484. For the finite-group theorem see also [8].

[8] M. B. Nathanson, *Additive Number Theory: Inverse Problems and the Geometry of Sumsets*, Graduate Texts in Mathematics 165, Springer, 1996.
