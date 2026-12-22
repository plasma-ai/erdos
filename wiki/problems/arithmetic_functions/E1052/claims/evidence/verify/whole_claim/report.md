---
name: problems/arithmetic_functions/E1052/claims/evidence/verify/whole_claim/report
title: "Problem 1052 — independent written proof review"
desc: |
  Independent review of Zhou’s Theorem 1. The five
  examples work, but the proof leaves finiteness unresolved.
created: 2026-12-22T05:21:07Z
updated: 2026-12-22T05:21:07Z
---

# Problem 1052 — independent written proof review

***

## Subject and independence

**Reviewer.** Independent adversarial mathematical reviewer (GPT-6), in a fresh context. I had no role in constructing this subject, had done no prior work relying on it, and received no author's reasoning outside the supplied proof, private research narrative, other review, or substantive guidance on the outcome. I did not search for other material. No excluded exposure occurred.

**Frozen subject.** Frozen 2026-12-22 04:57:24 UTC. Examined 2026-12-22 at 05:02:04 UTC. The exact scope is the Statement of `wiki/problems/arithmetic_functions/E1052/_index.md` and the Claim of `wiki/problems/arithmetic_functions/E1052/claims/2026_01_27_zhou.md`, including its consequence for the question. The proof is Theorem 1 in `Erdos_1052_Paper_English.md`, 27 January 2026, [Zenodo 18385521](https://doi.org/10.5281/zenodo.18385521), §§1–7.3, Appendix A.2, Appendices B and C and references. Locators below refer to this edition.

**Read set and limits.** I read only the supplied frozen extracts of the two sections and premise qualifications (reading copy `subject.md`), the entire specified paper extract (`zhou.md`), and the contract (`verification.md`). These were the allowed inputs. I worked from the unchanged extraction, with no access to live pages, original external references, other parts of the paper or other research. I did not independently compare the extraction with the hosted edition. All independent derivations and numerical witnesses appear below. This is a written argument with directly checkable integer arithmetic. There is no code, build, search result or external dataset to rerun.

For both the classification and the claimed proof of finiteness, my verdict is **proof defective; statement unresolved**. The five memberships hold. There is no proof here of exhaustion, or even of a bound on the exponent of 2 over all solutions.

## Restatement and transfer to the question

For every integer $n\ge1$, sum the positive divisors $d<n$ satisfying $\gcd(d,n/d)=1$. The claim is that this sum equals $n$ exactly for
$$
6,\quad 60,\quad 90,\quad 87360,\quad 146361946186458562560000.
$$
There are no auxiliary assumptions or exceptions. This would give a yes to the frozen question asking whether only finitely many exist, and a no to the reverse wording about infinitely many in §1.1.

The divisor $n$ always qualifies. Including it turns the required sum into $2n$. Each whole prime power dividing $n$ exactly must go entirely to one of $d,n/d$, so $\sigma^*(n)=\prod_{p^a\parallel n}(1+p^a)$. At $n=1$ the proper sum is zero, a case omitted by the positive factor count in Lemma 2.2. For odd $n>1$, the valuation at 2 would force at most one prime, and $1+p^a<2p^a$. For even $n$ use the unique $n=2^b m$ with $b\ge1$ and $m$ odd. Write $N=2^b+1$. Sections 2.3–3.3 correctly reduce the problem to
$$
\Pi(m)=\sigma^*(m)/m=\rho_b=2^{b+1}/N
\quad\Longleftrightarrow\quad
m=Nk,\qquad \sigma^*(m)=2^{b+1}k
$$
for a positive odd integer $k$, since $N$ is odd. In particular $m=1$ is impossible. The layers are disjoint and $\rho_b=2-2/N$ increases to 2. That limit gives no exclusion.

## Weakest steps and independent derivations

### 1. The high layers need simultaneous equalities at all primes

For an actual solution, for every odd prime $r$,
$$
\sum_{p^a\parallel m}v_r(p^a+1)=v_r(k)=v_r(m)-v_r(N).
$$
At 2 the sum must be $b+1$. Theorem 3.5(A)–(C) gives valid necessary conditions. Its existence of a supplying factor for each noncore prime loses the multiplicities in this display. Conversely every odd prime of every $p^a+1$ must occur in $k$. This allows cancellation in the quotient. It does not require that prime to remain in its reduced denominator.

For odd $a$ the quotient $(p^a+1)/(p+1)$ is odd by reduction of the alternating sum modulo 2. For even $a$, $p^a+1\equiv2\bmod 8$. This proves Lemma 3.6.0, the weaker bound 3.6.2, and with summation the stated maximum bound 3.6.1 for nonempty support. The logarithmic bound in 3.6.3 follows from $2^{v_2(p+1)}\le p+1$. The proof does not establish $p\le 2^{31}$ for arbitrary extra primes. These facts give $\omega(m)\le b+1$, with no upper bound below $b+1$ on the valuation sum.

Lemma 3.6.4 instead follows primes of $p+1$. Its proof bounds path length and then counts a branching tree as a path. For instance $109$ gives both $5$ and $11$, and both lead to $3$. Its size bound for this *restricted* construction can be recovered. Count nodes with repetition in the descending tree rooted at $p$. A leaf counts one. Inductively the count is at most
$$
1+\sum_{r\mid p+1,\ r\ {\rm odd\ prime}}\log_2 r
\le \log_2(p+1).
$$
At a nonleaf, $p+1$ is not a power of two, so integrality gives at most $\lfloor\log_2 p\rfloor$ nodes, also true at a leaf. This suffices for the displayed size bound. It gives neither the required valuation inequality nor coverage of $p^a+1$. For instance $5^4+1=2\cdot313$ goes upward from 5. Even a requirement of one incoming edge per extra prime does not imply reachability from the core in the presence of cycles.

The small-$k$ branches of §3.3 also skip steps. When $k=1$ the text jumps from primes of the form $2^s-1$ to $N=3^t$. For $k=q^c$ it uses unspecified factors $A,B,M$ and $q^c+1$ even if $q\mid N$, and its power-of-two argument leaves $c=1$. I checked whether completing these branches would rescue the proof.

* If $p^a+1$ is a power of two, the even case above is impossible. For odd $a>1$ the alternating quotient is odd and greater than one. Thus $a=1$, $p=2^s-1$. For $p\mid N$, only $s=2$ is possible. Larger even $s$ gives a composite number, and for odd $s$ the congruences $2^s\equiv1$ and $2^b\equiv-1\bmod p$ disagree on $2^{bs}$. Thus $k=1$ would give $N=3$.
* If $k=q^c$, the full $q$-power in $m$ has successor coprime to $q$ and dividing $2^{b+1}q^c$. Hence its exponent is one, $q\nmid N$, $c=1$, and $q=2^s-1$. Since $\sigma^*(N)$ has odd part $q$, at most one prime power in $N$ can have a successor with odd part greater than one. Every remaining power is 3 by the preceding argument. Thus $\Pi(N)\le 8/5$. But $\Pi(N)=\rho_b q/(q+1)>8/5$ for $q\ge7$ and $b\ge19$. For $q=3$ there is only the one possible prime power in $N$, giving $\Pi(N)\le6/5<3\rho_b/4$.

These independent checks still leave all $k$ with at least two distinct primes. In that branch Step G takes the very $b\ge19$ assertion under proof to infer $b\ge31$. It proves no induction step. Step H gives a necessary congruence for shared primes. It supplies neither a contradiction in the coprime case nor a reduction to it. The purported unified conclusion supplies no further inequality. Section 6 cites the same assertion.

### 2. Shared prime factors change the equation

At a shared $p$ with exponents $u,v>0$ in $N,k$, the successor in the numerator is $p^{u+v}+1$, whereas multiplying separate sums gives $(p^u+1)(p^v+1)$. The latter exceeds the former by $p^u+p^v$. Thus $\Pi(Nk)=\Pi(N)\Pi(k)$ holds precisely when $\gcd(N,k)=1$. The shared-prime condition $v_p(\sigma^*(m))=v_p(k)>0$ in Lemma 3.6.6 is correct. Calling one case more constrained does not compare their solution sets under these different equations.

The lemma's general implication fails on an actual layer. At $b=18$,
$$
N=5\cdot13\cdot37\cdot109.
$$
If $\gcd(N,k)=1$, then $109\parallel m$, whence $5\mid110\mid\sigma^*(m)$ and $5\mid k$, impossible. Yet the fifth listed number works with $5^3\parallel k$, as verified below. This directly defeats the unrestricted implication. If it is read only for $b\ge19$, this witness is outside that range and the proof gives no range-specific replacement. The same issue invalidates the unified equivalence in §4.4.

### 3. Layer 18 requires both support and exponents

The reduced denominator divides $m$, proving Theorem 5.1 immediately. A numerator factor cannot create a denominator prime, despite the detour about 5 in §5.1. Lemma 5.2.1 follows by cancelling the smaller valuation. The four core primes are $1\bmod4$, so each supplies exactly one factor of 2 at any exponent. Also $P_4<\rho_{18}<P_5$, so at least five distinct primes are needed. These correct restrictions do not determine the rest.

In §5.3 the inference from $37,109,13$ to $19,11,7$ uses odd exponents without proving them. For instance $37^2+1\equiv2\bmod19$. The next inference from 11 to 3 has the same defect. In §5.4, $v_5(\sigma^*(m))=a-1$ for $5^a\parallel m$ is exact. But $19^2+1$ and $109^2+1$ are both $2\bmod5$, so the asserted contribution of at least two in cases $a=1,2$ is unjustified.

For $a=3$, the author checks a single configuration giving 13 factors of 2. Consider instead
$$
m=3^5\cdot5^3\cdot7\cdot11\cdot13\cdot19\cdot37\cdot109\cdot61\cdot31.
$$
Replacing 3 by $3^5$ replaces 4 by $244=4\cdot61$, then $61+1=2\cdot31$ and $31+1=32$ supply six more factors of 2. The valuation at 5 in $\sigma^*(m)$ is still two. Every required prime in §5.3 is present, every extra prime has a supplier, and all odd numerator primes occur in $m$. In fact $\Pi(m)/\rho_{18}=7/9$ because $126=2\cdot3^2\cdot7$, $12=4\cdot3$ and $14=2\cdot7$ leave excess 7 and deficient $3^2$. This is no sixth solution. It shows why the stated valuation contradiction does not cover the case.

At $a=4$, 313 is forced, but the further chain $313,157,79$ assumes exponent restrictions afresh. A lower bound of three on the numerator valuation at 5 gives only $a\ge4$ unless $a=4$ was already assumed. At $a\ge5$, 79 was derived on a different branch, and additional contributions need not introduce any new odd prime. For example $29+1=2\cdot3\cdot5$, and $7^2+1=2\cdot5^2$ illustrates a contribution missed by the restriction $r\equiv4\bmod5$. Neither example is asserted to satisfy all balances. Section 5.5 never rules out other supports or exponents. Its appeal to primitive divisors fails even as a general mechanism, as the next tests show.

## Strongest attack — a test inside the alleged forbidden range

At $b=19$, $N=524289=3\cdot174763$. Remark 6.2 stops at $43691$, although
$$
174763+1=4\cdot43691,\qquad 43691+1=4\cdot3\cdot11\cdot331,\qquad
331+1=4\cdot83,\qquad 83+1=4\cdot3\cdot7.
$$
Completing the paper's $p+1$ rule gives $\{3,174763,43691,11,331,83,7\}$, with six contributions of 2 and one of 3, totaling 15. The claimed maximum of 6 is false even within that rule.

For a short primality check, prime divisors of $174763$ and $43691$ have orders of 2 equal to 38 and 34 respectively, since these numbers divide $2^{19}+1$ and $2^{17}+1$ and neither is divisible by 3. Up to their square roots the only prime candidates $1\bmod38$ and $1\bmod34$ are respectively $191,229$ and $103,137$. The residues are $-2,36$ and $19,-12$, respectively. The smaller displayed primes are checked by trial division through 17 as needed.

Now take
$$
k=43691\cdot11^2\cdot331\cdot83\cdot7\cdot61\cdot31,\qquad m=Nk.
$$
Here $\gcd(N,k)=1$. Replacing 11 by $11^2$ gives $122=2\cdot61$, then $62=2\cdot31$ and $32=2^5$. The new valuation is $15-2+1+1+5=20=b+1$. Every noncore prime divides an actual successor, and every odd prime of a successor divides $m$. Multiplying the odd parts gives
$$
\frac{\sigma^*(m)}{2^{20}}=
43691\cdot(3\cdot11\cdot331)\cdot83\cdot(3\cdot7)\cdot61\cdot31
=\frac{9k}{11}.
$$
Thus (A), (B), (C) all hold, even with support checked both ways. The exact ratio misses by the factor $9/11$. This attacks the claimed valuation obstruction, without mistaking the three necessary conditions for a sufficient test or asserting a solution. The missing argument would have to exclude all choices using the remaining balances or some other valid obstruction. Neither Steps C–H nor §6 does so.

## Remaining layer and consequence checks

For exactly $j>0$ distinct primes, ordering the bases gives $\Pi(m)\le P_j$ term by term. The maximum is attained only at the product of the first $j$ odd primes. The infimum is 1, unattained, by taking all exponents to infinity. The first five maxima are $4/3,8/5,64/35,768/385,10752/5005$. Lemmas 3.1–3.2 are correct here. Appendix B.2 calls them minima, and §§4.1–4.3 use that wrong direction.

* **$b=1$.** For instance $\Pi(11\cdot13\cdot17)=3024/2431<4/3$, and multiplying by $20/19$ still gives less than $4/3$. Independently, $v_2=2$ excludes three or more primes. A single power must equal 3. With two powers $u,v$ the positive even factors of $(u-3)(v-3)=12$ must be 2 and 6 in either order, giving $m=45$. This avoids assuming the order of the bases orders the powers.
* **$b=2$.** The maximum with two primes gives exactly $m=15$, and one prime cannot reach it. Three primes would all have powers $1\bmod4$ since $v_2=3$. The smallest possible such powers are bounded below in order by $5,9,13$, giving at most $(6/5)(10/9)(14/13)=56/39<8/5$. More primes are impossible. The paper's opposite bound already fails at $5\cdot13\cdot17$.
* **$b=3$.** The denominator forces $9\mid m$. The reductions for exponents one and two give the stated smaller targets, but “bounded $k$” does not imply $(10/9)P_k<16/9$ even for $k=3$. Independently at most three powers remain outside 3, so $(10/9)(6/5)(8/7)(12/11)<16/9$ suffices.
* **$b=4,8,16$.** For $q=N$ prime and $q\parallel m$, removing $q$ leaves exactly $\rho_{b-1}$. Exclusion on that basis requires the preceding layer's exclusion. For $q^a\parallel m$, $a\ge2$, Zsigmondy gives a prime of order $2a$ for the base $q$. It can cancel a denominator factor of $m$. For example $17^2+1=2\cdot5\cdot29$ already gives a primitive 5 that cancels in $\Pi(17^2\cdot5)$. In the actual $m=45$, the order of 3 modulo 5 is 4, and $3^2+1$ supplies 5 while $5+1$ supplies 3. In the actual $m_5$, the order of 5 modulo 313 is 8, yet 313 cancels. Primitivity only compares earlier exponents of the same base. No infinite regress or unavoidable uncancelled primitive prime is proved in §§4.4 or 5.5.

  For $65537$ the order $2^h$ with $1\le h\le16$ gives least exponent $2^{h-1}\le32768$, reversing the paper's inequality. For a concrete strict case, $65537\equiv4\bmod13$ and reciprocity gives $(13/65537)=1$. Thus $13^{32768}\equiv1\bmod65537$ by writing 13 as a square modulo 65537 and applying Fermat's little theorem to a square root, so the least exponent for $-1$ is at most 16384. The primality of $65537$ also follows since a prime divisor up to 256 would be $1\bmod32$ by the order of 2, leaving only 97 and 193, neither a divisor. Bounding just two factors below the target gives no upper bound on their product with further factors.

* **$b=5$.** In the coprime branch $\Pi(k)=4/3$ contradicts $3\nmid k$ directly. The announced noncoprime branch is absent.
* **$b=6$.** The fixed support with exponents one does give $128/65$, and increasing an exponent on that fixed support strictly decreases the ratio. But $5^2+1=26$ and $13^2+1=170$ do not force the respective successors 3 and 7. Extra primes can accompany exponent changes. Even $m=5\cdot13\cdot17\cdot29\cdot7$ has the required core and valuation 7 while its product $(6/5)(14/13)(18/17)(30/29)(8/7)$ is below $128/65$, contradicting the purported minimum. The cases do not prove uniqueness.
* **$b=7$.** With the displayed core fixed, four missing valuation units allow at most four extra primes. One prime 47 supplies all four, and $\Pi(3\cdot43\cdot47)=(176/129)(48/47)<256/129$. This tests the proposed count and ratio bounds only. The claimed lower bound from the smallest primes is reversed. The rational complement exists as $16/11$, leaving its realizability to prove.
* **$b=9$.** In the coprime branch the ratio $64/35$ forces 5 and 7 but does not fix their exponents. The subsequent $4/3$ remainder presupposes both exponents one. Outside the coprime branch a decrease in the valuation upon merging powers does not exclude compensating changes.
* **$b=10$.** The core has $5^2+1=26$ and needs 13 in $k$ in the coprime case, outside the proposed set. Also $4/3>16/13$. Comparing individual factors with a target cannot bound a product as asserted.
* **$b=11,12,13,14$.** At 11 the coprime remainder $256/171$ has denominator divisible by 3 in conflict with $3\mid N$. At 13 it is $1024/683$, which forces $683\mid k$. Only after assuming $683\parallel k$ does the same $256/171$ contradiction apply. At 14 the coprime remainder has denominator divisible by 5 in conflict with $5\mid N$. These checks do not handle shared powers. At 12, $2048/1089$ requires $3^2\cdot11^2\mid k$ in the coprime case, whereas the tested supplement is $3\cdot11$. None proves an exhaustive support restriction. At 13 the claimed descent has no decreasing parameter, and at 14 the correct products are $16385\cdot57=933945$ and $32768\cdot57=1867776$.
* **$b=15,16,17$.** The factor $3641=11\cdot331$ is composite. The core numerator for 15 is $10\cdot12\cdot332=39840$ and $9105=3\cdot5\cdot607$, contradicting the purported factorization and exclusion. The $b=16$ exponent-one branch inherits this missing exclusion, and necessary factors alone do not bound the full valuation above. For 17 the calculation of $\Pi(3641)$ should give $12\cdot332/3641$. Even the paper's multiplier $3642/3641$ exceeds one, so dividing the remaining target by it cannot leave that same target as claimed.

The unified argument in §4.4 inherits both the multiplicativity error and the unsupported closure restriction. No subsequent section repairs those omissions. The illustrative tables have no uniform force. For example Appendix B.1 also gives $(2^{10}+1)(2^{20}+1)$ for $2^{30}+1$, differing by $2^{10}+2^{20}$.

### The five memberships and the weaker question

For $6,60,90,87360$, the products are $3\cdot4=12$, $5\cdot4\cdot6=120$, $3\cdot10\cdot6=180$, $65\cdot4\cdot6\cdot8\cdot14=174720$. For the fifth number the listed odd bases are prime by trial division up to 17 as needed. Dividing out one copy of each core prime gives
$$
K=3\cdot125\cdot7\cdot11\cdot19\cdot79\cdot157\cdot313
=548625\cdot79\cdot157\cdot313=2129838508875,
$$
$$
m_5=262145K=558326515909036875,\qquad
2^{18}m_5=146361946186458562560000.
$$
In the order $3,5^4,7,11,13,19,37,79,109,157,313$ the powers of two in the successors have exponents $2,1,3,2,1,2,1,4,1,1,1$, totaling 19. The odd parts are
$$
1,\ 313,\ 1,\ 3,\ 7,\ 5,\ 19,\ 5,\ 55,\ 79,\ 157.
$$
Their product is exactly $K$. Thus $\sigma^*(m_5)=2^{19}K=1116648772141056000$ and $\sigma^*(2^{18}m_5)=2(2^{18}m_5)$. The last numerator simplification of §5.7 counts 11 twice, once inside 55. Appendix C.1 errs at $11361724749375\cdot157=1783790785651875$ and gives a wrong odd part. Appendix C.2's purported $\sigma^*(m_5)$ even ends in 50, incompatible with divisibility by $2^{19}$. The exact checks above establish the final decimal and membership independently of those errors.

Each fixed layer is finite. Indeed fix the count $j\le b+1$ and order the $j$ exact prime powers by size. With $\ell>0$ powers left and remaining target $T$, any continuation requires $T>1$ and its smallest remaining power $u$ satisfies $T\le(1+1/u)^\ell$. Thus $u\le1/(T^{1/\ell}-1)$, giving finitely many choices at each of finitely many steps. With no powers left, test $T=1$. These bounds depend on the partial choice and $b$. Therefore even without uniqueness the finiteness question would follow from bounding the occupied layers. No such bound survives §§3 and 6. The table in §7.1 and the exhaustiveness sentences of §§7.2–7.3 do not supply independent proofs.

## Premises and reading depth

No native claim, ledger row, pending standing or batch premise is consumed in the supplied statement or any part of the proof, including the consequence. There is no dependency order to resolve. The definitions use ordinary positive integer factorization and valuations and require no classification theorem. The proof purports to be unconditional. The only external mathematical statements inspected are those supplied in Appendix A.2 and the accompanying premise qualifications. I grant them with the following scopes to test the proof. The original publications are **unread**, and these checks do not independently certify their text or proofs.

* **A.2(1), [6]** (2004, DOI 10.1515/crll.2004.048), statement checked as qualified. For integer bases and exponents all greater than one, $x^p-y^q=1$ has only $3^2-2^3=1$. The “positive” wording alone would be false. In §3.3 this applies to $3^t-2^b=1$ for $t,b>1$, once the missing reduction is made, and rules out $2^s-q^c=1$ for $s,c>1$. It says nothing about $c=1$. My small-$k$ checks avoid this input.
* **A.2(2), [4]** (1892, vol. 3, pp. 265–284), statement checked. For coprime integers $A>B\ge1$, $n>1$, a prime divides $A^n-B^n$ and none of the earlier positive-index differences, except possibly $(A,B,n)=(2,1,6)$ or $n=2$ with $A+B$ a power of two. For odd prime $q$ and $a\ge2$, $(A,B,n)=(q,1,2a)$ avoids both exceptions, and order $2a$ forces divisibility of $q^a+1$. Sections 4.4 and 5.5 require the additional unproved impossibility of cancellation.
* **A.2(3), [7]** (1983, vol. 42(4), pp. 367–389), statement read only. For $n\ge3$ the supplied bound is $\omega(n)<1.3841\log n/\log\log n$ with natural logarithms. No essential deduction visible here uses it. Applied to $N$ it would count only core primes.
* **A.2(4)** gives $v_p(A^n+B^n)=v_p(A+B)+v_p(n)$ for odd prime $p\nmid AB$ dividing $A+B$ and positive odd $n$, for nonzero sums. Statement read only. Lemma 3.6.2 uses a direct parity proof, so this odd-prime formula supplies no needed bound at 2.
* **A.2(5)** names quadratic reciprocity. The supplied version for distinct odd primes is $(p/q)(q/p)=(-1)^{(p-1)(q-1)/4}$. Statement checked in the qualification. I find no explicit deduction from it about all core valuations in the text. I used it for the optional example $13,65537$ above. The direction error is independent of this example.
* **[2]** (1975, DOI 10.4153/CMB-1975-021-9) is cited at §5.2 for the proposed fifth factorization. Its use as candidate data is fully checked arithmetically above. No priority claim or historical citation, including [1], is needed to infer membership or to identify the frozen question. No other bibliography entry supplies a missing nonexistence result here.

## Checklist verdicts

The following covers both the mathematical checklist and the named failure modes.

* **Quantifiers and scope — fails.** Shared primes, arbitrary exponents, additional factors and unbounded layers are not exhausted. The $n=1$ omission is harmless after direct check. No almost-all upgrade or dropped density exception occurs, as there is no density argument. There is no liminf or limsup claim.
* **Circularity — fails as a proposed justification.** Step G invokes the unfinished high-layer result. As a conditional corollary it is true, but it cannot prove the parent or replace an induction. No induction assuming termination is actually given. The claimed descent at 13 lacks a descent argument.
* **Models, conventions and entailment — fails.** The divisor conventions agree. The $p+1$ closure and coprime factorization are not justified models for general prime powers. The concrete tests above disprove the proposed transfers. Axiom-extension novelty is inapplicable. No relaxed or averaged convergence argument is used, and convergence of $\rho_b$ alone excludes nothing.
* **Finite and statistical overreach — fails on finite cases.** Testing individual supplements and exponents does not exclude every possibility. The high-layer table is expressly illustrative. No probabilistic proof, sampling, averaging or correlated evidence is involved.
* **Uniformity and inventory hypotheses — fails.** There is no established support restriction or valuation deficit uniform in $b$. A finite-prime bound with a cutoff and the $b$-dependent count $\omega(m)\le b+1$ do not give it. No infinite sum or limit interchange is involved.
* **Extrema in the claimed units — fails.** The $P_j$ are exact maxima. The reversed lower bounds and the asserted valuation maximum in Remark 6.2 fail by the exact examples above.
* **Consequences and composition — fails.** Membership survives. Neither uniqueness nor the tail exclusion follows. The consequence about finiteness is logically correct given exhaustive classification, but inherits its missing premises. The separate weaker route through bounded layers also lacks its crucial bound.
* **Computation — fails on displayed arithmetic.** The defects in §§4–6 and Appendices B–C are exhibited above. The needed positive checks are exact. There are no numerical enclosures, iteration caps, periodic windows, executable test legs or failure exits to audit. Certified-bracket and vacuous-harness modes are inapplicable.
* **Reproduction — no executable claim.** I reproduced the relevant products from their factors above. No rerun command, generator, cache gate, benchmark or coverage count is supplied or relied on. I do not certify all unused illustration rows.
* **Source and verdict fidelity — qualified.** The theorem's factorized list agrees with the frozen decimal list, and the question's polarity is accounted for. The overreading of primitive divisors fails. Original source proofs are outside the read set. Verifier quotations are inapplicable to the blind extract, which contains no such ruling. Verdict wording is written in full.

## Verdict and grading

**Theorem 1, exact classification — proof defective; statement unresolved.**

**Problem 1052, finiteness via this proof — proof defective; statement unresolved.**

The counterexamples concern deductions within the proof. No additional unitary perfect number or infinite family is exhibited. This judgment concerns only the supplied version. A separate grader must assess the report and independence.
