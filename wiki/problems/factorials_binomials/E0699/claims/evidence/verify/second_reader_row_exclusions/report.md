---
name: problems/factorials_binomials/E0699/claims/evidence/verify/second_reader_row_exclusions/report
title: Second reader's report on the row exclusions at indices four and five
desc: |
  The report of 2026-12-05 of a second reader on two results of Plasma AI on
  Problem 699, that every bad triple has $4\mid n$ or $9\mid n$ at $i=4$ and
  $8\mid n$ or $9\mid n$ at $i=5$: verdict STANDS for each, with the
  statements that may be filed and what may not be said.
created: 2026-12-05T03:53:20Z
updated: 2026-12-05T03:53:20Z
---

VERDICT: STANDS STANDS

### 1. Statements the corpus may file

**Index 4.** For every integer $n\ge10$ with $4\nmid n$ and $9\nmid n$, and every integer $5\le j\le\lfloor n/2\rfloor$, there exists a prime $p\ge4$ dividing both $\binom n4$ and $\binom nj$.

**Index 5.** For every integer $n\ge12$ with $8\nmid n$ and $9\nmid n$, and every integer $6\le j\le\lfloor n/2\rfloor$, there exists a prime $p\ge5$ dividing both $\binom n5$ and $\binom nj$.

Both statements are correct as written in the note, lines 16–31. A triple is bad if no prime $p\ge i$ divides both coefficients. Equivalently, every bad triple at index 4 has $4\mid n$ or $9\mid n$, and every bad triple at index 5 has $8\mid n$ or $9\mid n$. The prime may depend on $n,j$. The lower bounds $n=2(i+1)$ are sharp for the domain $i<j\le n/2$. The first admissible $(n,j)$ are $(10,5)$ and $(12,6)$, with binomial gcds 42 and 132 respectively. [Research note](wiki/research/erdos_699/remaining/details/indices_4_5_row_zero.md:16) · [Corpus problem statement](wiki/problems/factorials_binomials/E0699/_index.md:24)

### 2. Lucas’s theorem and the active primes

**Correct, note lines 33–43 and 53–68.** For a prime $p$, integers $0\le k\le n$, and base-$p$ expansions with digits $0\le k_h,n_h<p$, Lucas gives
$$
\binom nk\equiv\prod_{h\ge0}\binom{n_h}{k_h}\pmod p,
\qquad \binom uv=0\ \text{if }v>u.
$$
Thus $p\nmid\binom nk$ exactly when $k_h\le n_h$ for every $h$. This follows by taking the coefficient of $X^k$ in $\prod_h(1+X^{p^h})^{n_h}\equiv(1+X)^n\bmod p$. The qualification for task line 50 is bibliographic. Granville’s paper card explicitly prints the theorem and its digit criterion, even without a standalone Lucas card. [Granville card, digit hypotheses and theorem](library/factorials_binomials/granville_1997_arithmetic_properties_binomial_coefficients_i/_index.md:45)

Take $i\in\{4,5\}$, $0\le t<i$, and a prime $p\ge5$ with $p^e\parallel n-t$, $e\ge1$. The other numerator factors differ from $n-t$ by between 1 and $i-1<p$ in absolute value. Consequently $v_p\binom ni=e-v_p(i!)$. This equals $e$ throughout index 4 and for $p\ge7$ at index 5. For $i=p=5$ it equals $e-1$. Whenever the valuation is positive, badness forces $p\nmid\binom nj$ because $p\ge i$. Lucas applies with $k=j$. The low $e$ digits of $n\equiv t\bmod p^e$ are $t,0,\ldots,0$ starting at the units digit. Hence $r=j\bmod p^e$ satisfies $0\le r\le t$.

### 3. The two fixed-slope divisibilities

**Correct, note lines 35–68, displays (1)–(2).** Let $R_t=(n-t)/(2^{v_2(n-t)}3^{v_3(n-t)})$ and $\widetilde R_t=R_t/\gcd(R_t,5)$. At index 5, a single factor 5 in $n-t$ is inactive and disappears from $\widetilde R_t$. For $e\ge2$, Lucas gives the residue bound modulo the full $5^e$, which suffices for the retained $5^{e-1}$. If $5\nmid n-t$, the adjustment factor is 1.

Write $j/n=a/q$ with $a,q>0$ coprime. For each active component, $qj=an$ gives $p^e\mid at-qr$ for its own $r\in\{0,\ldots,t\}$. Thus it divides $F_t(a,q)=\prod_{u=0}^t(at-qu)$. Distinct prime-power components are pairwise coprime and may use different factors. Their product gives $R_t\mid F_t$ for $0\le t\le3$ at index 4, and the adjustment above gives $\widetilde R_t\mid F_t$ for $0\le t\le4$ at index 5. This uses multiplication by $q$ alone. At $t=0$ every active residue is zero, giving separately $R_0\mid j$ or $\widetilde R_0\mid j$, respectively. The product $F_0=0$ gives no such information. At any $t$ with $F_t=0$, divisibility by a positive integer is automatic.

### 4. The three index-4 slopes

**Correct, note lines 70–92.** Put $S=n/R_0$. The assumptions give $v_2(n),v_3(n)\le1$, so $S\mid6$. Since $R_0\mid\gcd(n,j)$, $q=n/\gcd(n,j)$ divides $S$. Reducing $h/6$ for $h=1,2,3$ gives all positive slopes at most $1/2$ with $q\mid6$. An $R_t$ dividing a power of 2 or 3 equals 1 because all its prime factors are at least 5.

| $a/q$ | Product and consequence |
|---|---|
| $1/6$ | $F_1=-5$. Since $6\mid n$, $R_1=n-1$. Thus $n-1\mid5$ and $n\le6$. |
| $1/3$ | $F_1=-2$, $F_2=2(-1)(-4)=8$. Both $R_1,R_2$ equal 1. Since $3\mid n$, neither $n-1$ nor $n-2$ is divisible by 3. These consecutive powers of 2 must be 2 and 1, since the smaller divides their difference. Hence $n=3$. |
| $1/2$ | $F_1=-1$, $F_3=3(1)(-1)(-3)=9$. Both $R_1,R_3$ equal 1. Since $n$ is even, $n-1,n-3$ are powers of 3. The smaller divides their difference 2, so they are 3 and 1 and $n=4$. |

Here 1 is allowed as a zeroth power. Each ending contradicts $n\ge10$.

### 5. The index-5 reduction

**Correct, note lines 94–119 and checker lines 39–55.** Now $v_2(n)\le2$, $v_3(n)\le1$, and $S\mid12$. From $\widetilde R_0\mid\gcd(n,j)$ one gets $q\mid n/\widetilde R_0=S\gcd(R_0,5)\mid60$. The possible slopes are exactly the reductions of $h/60$ for $1\le h\le30$. A residue $0\le s<6$ occurs among multiples of $q$ exactly when $\gcd(q,6)\mid s$. Each numerator therefore contributes $6/\gcd(q,6)$ cases. The divisor $q=1$ has no positive numerator at most $q/2$. The restrictions at 8 and 9 can be applied later.

For $s=0,1,2,3,4,5$ respectively, the sets of $t\in\{1,2,3,4\}$ with $\gcd(s-t,6)=1$ are $\{1\},\{2\},\{1,3\},\{2,4\},\{3\},\{4\}$. A factor of $F_t$ vanishes exactly when $q\mid t$, since its possible root is $at/q\in[0,t]$. Minimizing $(\lvert F_t\rvert,t)$ among the valid offsets gives $t=1,2,1,2,3,4$ respectively for every compatible slope. With that choice $n-t>0$ is coprime to 6, hence $R_t=n-t$. For $g=\gcd(n-t,5)$, one has $n-t=g\widetilde R_t\mid gF_t$ and $g\mid5$, proving $n-t\mid5F_t$. In particular $1\le n-t\le5\lvert F_t\rvert$.

### 6. All 61 cases and their constants

**Correct, note lines 100–123 and checker lines 42–70.** Each list of signed products below follows the numerator order in its row. A dash means that no compatible residue uses that offset. Together with the offset for each $s$ in finding 5, the table specifies every selected constant.

| $q$ | $a$ | Cases | $F_1$ | $F_2$ | $F_3$ | $F_4$ |
|---:|---|---:|---|---|---|---|
| 2 | 1 | 3 | −1 | — | 9 | — |
| 3 | 1 | 2 | −2 | 8 | — | — |
| 4 | 1 | 3 | −3 | — | −135 | — |
| 5 | 1, 2 | 12 | −4, −6 | 48, 24 | −504, 216 | 4224, −4032 |
| 6 | 1 | 1 | −5 | — | — | — |
| 10 | 1, 3 | 6 | −9, −21 | — | −9639, −2079 | — |
| 12 | 1, 5 | 2 | −11, −35 | — | — | — |
| 15 | 1, 2, 4, 7 | 8 | −14, −26, −44, −56 | 728, 1144, 1232, 224 | — | — |
| 20 | 1, 3, 7, 9 | 12 | −19, −51, −91, −99 | — | −107559, −156519, 15561, 81081 | — |
| 30 | 1, 7, 11, 13 | 4 | −29, −161, −209, −221 | — | — | — |
| 60 | 1, 7, 11, 13, 17, 19, 23, 29 | 8 | −59, −371, −539, −611, −731, −779, −851, −899 | — | — | — |

The counts sum to 61. The maximum $5\lvert F_t\rvert=782595$ occurs at $(a,q,s,t)=(3,20,4,3)$, where $F_3=9(-11)(-31)(-51)=-156519$.

### 7. Exhaustiveness of the computation

**Correct, note lines 116–142 and checker lines 16–25, 39–104.** For $C=5\lvert F_t\rvert>0$, the author takes each divisor $d$ up to $\lfloor\sqrt C\rfloor$ and its partner $C/d$, counting the square root once. Every positive divisor is included. Setting $n=d+t$, the code requires $q\mid n$ and $n\bmod6=s$ before computing $j=a(n/q)$. It retains exactly $5<j\le\lfloor n/2\rfloor$, $8\nmid n$, $9\nmid n$.

My program independently generated the slopes and swept $n=mq$, $j=ma$ for $1\le m\le\lfloor(C+t)/q\rfloor$. It tested 107221 case-indexed multiples before filtering. A second enumeration from the prime factorizations of the constants produced 1051 positive divisors counted across cases. Both methods gave the same candidates in every case. I then compared all 61 keys, offsets, signed products and candidate lists, the maximum, and all witness records with the retained JSON. The author’s default command also reproduced that file byte for byte. [Author’s checker](wiki/research/erdos_699/computations/erdos_699_indices_4_5_row_zero.py:16) · [Retained certificate](wiki/research/erdos_699/computations/erdos_699_indices_4_5_row_zero.json:5) · [Independent program](util/referee_check.py)

### 8. The three surviving pairs and the prime threshold

**Correct, note lines 124–131 and checker lines 28–36, 71–87.** For a prime $p$ and a positive integer $m$, Pomerance prints Legendre’s formula $L(m)=v_p(m!)=\sum_{h\ge1}\lfloor m/p^h\rfloor$. Each summand counts multiples of $p^h$ in $1,\ldots,m$. The formula extends to $m=0$ with $L(0)=0$. Thus $v_p\binom nk=L(n)-L(k)-L(n-k)$ for $0\le k\le n$. Here $p$ is 5 or 7, both prime, and $k=5,j$ satisfies these bounds in every row. Pomerance, factorial valuation formula (line 39 of the paper's text as read; no file of the paper is held)

| $(a/q,s,t)$ | $n-t$ | $(n,j,p)$ | $L(n),L(5),L(n-5),L(j),L(n-j)$ | $\binom n5,\binom nj$ modulo $p^2$ |
|---|---:|---|---|---|
| $(1/4,4,3)$ | 25 | $(28,7,5)$ | 6, 1, 4, 1, 4 | 5, 15 |
| $(11/30,0,1)$ | 209 | $(210,77,7)$ | 34, 0, 33, 12, 21 | 42, 42 |
| $(19/60,0,1)$ | 779 | $(780,247,7)$ | 128, 0, 127, 40, 87 | 42, 42 |

Both valuations equal 1 in all three rows. The source code asserts positivity and records the values. The last column checks exact multiplicity directly from the integer binomials.

At $(28,7)$, the designated witness $5=i$ qualifies. The gcd is $4680=2^3 3^2\cdot5\cdot13$, so 13 also works there. The strict-threshold version of the **index-5 statement** is false in the same covered row. At $j=14$, $\gcd(\binom{28}5,\binom{28}{14})=1080=2^3 3^3\cdot5$. This is the example printed by Erdős and Szekeres for their separate strict inequality. Original paper, equations (4)–(5) and example (line 33 of the paper's text as read; no file of the paper is held)

### 9. Valuation interpretation, densities and tests beyond the certificate

**Correct, note lines 25–31 and task lines 128–140.** For $p=2,3$, the valuation of $n$ is strictly larger than those of all $n-t$, $1\le t<i$, exactly when $p^{v_p(n)}>i-1$. A tie or a larger valuation occurs among the other factors exactly when some such $t$ is divisible by $p^{v_p(n)}$. This gives the stated alternatives $4\mid n$ or $9\mid n$ at index 4 and $8\mid n$ or $9\mid n$ at index 5. The excluded row classes number $3\cdot8=24$ per 36 and $7\cdot8=56$ per 72 by coprimality with 9. Their natural densities among integer rows are $2/3$ and $7/9$.

I computed binomial coefficients by exact recurrence and removed all factors 2 and 3 from each gcd. The remainder exceeded 1 for every admissible column in the claimed classes through $n=2048$, covering 692808 triples at index 4 and 807272 at index 5. Through $n=256$ I also tested the digit, prime-power and fixed-product steps at individual primes. In row $n=1000002$, exact valuations gave common prime 166667 or 9901 for all 499997 and 499996 admissible columns respectively. Further tests at $n=6p^e+t$ used $p\in\{5,7,11,13\}$, $e\in\{1,2,8,40\}$ and $0\le t\le4$, reaching $6\cdot13^{40}+4$. These checks supplement the all-row proof. [Independent program](util/referee_check.py)

### 10. Filing scope and unchecked material

The research guide already records both exclusions. They may be stated together as item 3 on the pending Plasma AI claim page. Index 4 rests on Lucas and elementary divisibility. Index 5 also uses the exhaustive finite calculation and the three prime witnesses. Price’s cases, van Doorn and Rocca’s fixed-index finiteness, and the earlier Plasma AI items supply no premise. [Research guide](wiki/research/erdos_699/remaining/_index.md:39) · [Current claim page, items 1–2](wiki/problems/factorials_binomials/E0699/claims/2026_10_19_plasma_ai.md:27)

The converse fails even at the level of entire rows. Although $4\mid12$, the prime 11 divides every $\binom{12}k$ for $4\le k\le6$. Although $8\mid16$, the prime 13 divides every $\binom{16}k$ for $5\le k\le8$. A last row for either entire index, a resolution of Problem 699, or a claim of priority would exceed this review. I did not check the further criterion or discussion in note lines 144–183, the proofs of the earlier claims, or literature priority. [Saved referee report](report.md)
