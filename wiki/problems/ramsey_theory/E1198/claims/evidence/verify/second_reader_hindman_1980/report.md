---
name: problems/ramsey_theory/E1198/claims/evidence/verify/second_reader_hindman_1980/report
title: Second reader's report on the substitution from Hindman's Theorem 2.14
desc: |
  The report of 2026-12-05 of a second reader on the derivation that Hindman's
  1980 Theorem 2.14, applied to the products $a_{2i}a_{2i+1}$, answers Problem
  1198 no: verdict STANDS, with the statement that may be filed, what the
  erdosproblems.com thread's first comment overlooked, and what may not be
  said.
created: 2026-12-05T07:35:06Z
updated: 2026-12-05T07:35:06Z
---

VERDICT: STANDS

1. **Statement for filing (task lines 28–44, 97–99).** Let $N=\{1,2,\ldots\}$ and fix the colouring $\chi(n)=t$ for $n\in J_t$ from Hindman’s Definition 2.3(j). For every infinite $A=\{a_1<a_2<\cdots\}\subseteq N$ and every $t\in\{0,1\}$, there exist an integer $k\ge1$ and pairwise disjoint nonempty finite index sets $S_1,\ldots,S_k\subseteq N$, with $k\ge2$ or $|S_1|\ge2$, such that

   $$
   \chi\!\left(\sum_{j=1}^{k}\prod_{i\in S_j}a_i\right)=1-t.
   $$

   This fixed colouring answers Problem 1198 in the negative because both colours occur among the permitted expressions of every infinite $A$. The $a_i$ may have either colour. The exclusion of single terms concerns the form of the expression. For $a_i=i$, the product $a_2a_3=6=a_6$ still counts. [Submitted question](wiki/problems/ramsey_theory/E1198/claims/evidence/assets/second_reader_hindman_1980/entry.md.txt:28) · [Corpus formulation](wiki/problems/ramsey_theory/E1198/_index.md:25)

2. **Published premise (lines 46–67). Correct.** Hindman’s Theorem 2.14, printed on p. 117, reads “It is not the case that there exist $t$ in $\{0,1\}$ and $A$ in $[J_t]^\omega$ such that $FP(A)\cup PS(A)\subseteq J_t$.” Here $[J_t]^\omega$ consists of the infinite subsets of $J_t$. For $X\subseteq N$, Definition 2.1(a) gives $FP(X)=\{\prod F\mid F\subseteq X,\ 1\le |F|<\infty\}$ and $PS(X)=\{x+y\mid x,y\in X,\ x\ne y\}$. In particular $X\subseteq FP(X)$. The scan, transcription and theorem page agree. Hindman 1980, pp. 113–115, 117 (the paper's scan as read; no file of the paper is held) · [Library statement](library/ramsey_theory/hindman_1980_partitions_sums_products_two_counterexamples/theorem_2_14.md:53)

3. **The partition (lines 60–61, 71). Correct.** Powers of two lie in $J_1$. For every other $x\in N$, put $a=\lfloor\log_2 x\rfloor$, $b=\lfloor\log_2(x-2^a)\rfloor$, $d=v_2(x)$, and take the unique integer $c$ with $2^c<2^{a+1}-x\le2^{c+1}$. This gives $c=-1$ when $2^{a+1}-x=1$. The table gives the condition for membership in $J_0$ from Definition 2.3(j). Its formula for $J_1$ takes exactly the complementary cases.

   | | $x^2<2^{2a+1}$ | $x^2>2^{2a+1}$ |
   | --- | --- | --- |
   | $a$ odd | Always | $x$ even and $a-c>d$ |
   | $a$ even | $x$ even and $a-b>d$ | Always |

   Equality is impossible because the exponent of $2$ in a square is even. Thus each positive integer receives exactly one colour, and both cells occur, with $6\in J_0$ and $1\in J_1$. Definition 2.3 and partition note (line 47 of the paper's text as read; no file of the paper is held)

4. **Step 1 (lines 71–82). Correct.** Suppose all permitted expressions of some infinite $A$ lie in $J_t$. Put $P_i=\{2i,2i+1\}$ and $b_i=a_{2i}a_{2i+1}$ for $i\ge1$. The first pair is $\{2,3\}$. For $i<j$, $2i+1<2(i+1)\le2j$, so $P_i$ and $P_j$ are disjoint. Positivity and strict increase give $b_i<a_{2i+2}a_{2i+1}<b_{i+1}$. Hence $B=\{b_i\mid i\ge1\}$ is infinite and each element has a unique block index. On a prefix of length $n\ge1$, exactly $1\le i\le\lfloor(n-1)/2\rfloor$ are available.

5. **Step 2 (lines 83–85). Correct.** Taking $k=1$ and $S_1=P_i$ gives $b_i$ with two factors. The supposition gives $b_i\in J_t$ for every $i$, hence $B\in[J_t]^\omega$.

6. **Step 3 (lines 86–91). Correct.** Write any nonempty finite $F\subseteq B$ as $\{b_{i_1},\ldots,b_{i_m}\}$ with $1\le i_1<\cdots<i_m$ and $m=|F|$. Disjointness gives $S=\bigcup_{r=1}^m P_{i_r}$ of size exactly $2m$. Then $\prod F=\prod_{s\in S}a_s$ is permitted with $k=1$, so $FP(B)\subseteq J_t$. When $m=1$ there are still two original indices. The printed definition omits $m=0$.

7. **Step 4 (lines 92–95). Correct.** Every member of $PS(B)$ is $b_i+b_j$ with $i<j$. Its expansion $a_{2i}a_{2i+1}+a_{2j}a_{2j+1}$ has $k=2$ and disjoint supports $P_i,P_j$ of size two each. Thus $PS(B)\subseteq J_t$.

8. **Contradiction and the convention for zero (lines 97–99, 117–127). Correct.** The same $t,B$ satisfy every condition forbidden by Theorem 2.14. For arbitrary $A,t$, any $b_i\in J_{1-t}$ is already a witness. Otherwise $B\in[J_t]^\omega$ and the theorem gives a member of $FP(B)\cup PS(B)$ in $J_{1-t}$. If $\mathbb N$ includes zero, extend $\chi$ to zero by either colour. An increasing enumeration containing zero has $a_1=0$, and every index used in the witnesses is at least $2$. All witness values therefore retain their positive-integer colours.

9. **Forum objection (lines 101–113).** Its conclusion is wrong for the stated problem. The comment correctly observed that the problem allows the original $A$ to meet both cells. It overlooked the freedom to apply the theorem to $B$, whose elements, finite products and pairwise sums are all values of permitted expressions of the original $A$. The separate $A$ in the comment’s union is redundant under Hindman’s singleton convention. Reading “finite” there as including the empty set would also insert $1$ as an empty product. The printed theorem already supplies the obstruction using nonempty products. [Corpus account of the comment](wiki/problems/ramsey_theory/E1198/_index.md:142)

10. **Independent exact checks (lines 60–99).** For all 1,815 increasing lists of lengths 1 through 7 drawn from $\{0,\ldots,10\}$, I enumerated the allowed expressions by partitioning subsets of their positions. Across 1,873,949 expression evaluations, all 5,577 block-product selections and 1,914 pair sums passed the support, arithmetic and membership checks. For $a_s=s^3+s+1$ through $s=37$, all $2^{18}-1=262{,}143$ nonempty block selections and all $\binom{18}{2}=153$ pair sums passed. For $a_s=s-1$ through $s=8193$, the product of all 4,096 blocks equalled $8192!$ exactly. Evaluating the two printed cell formulas separately on $1\le x\le 2^{18}$ assigned 165,376 integers to $J_0$ and 96,768 to $J_1$, each exactly once. [Arithmetic checker](util/check.py)

11. **Attribution and limits (lines 129–135).** The corpus may file finding 1 as a corollary of Hindman’s 1980 theorem with the substitution verified here, alongside the existing 1995 claim. Hindman relates his counterexample to Erdős’s multilinear question on p. 113. The 1980 date belongs to the published theorem. Finite sets can have all their permitted expressions in one cell, as $A=\{3,6\}$ shows with $9,18\in J_0$ and $3\in J_1$. A uniform finite bound, a two-colour obstruction using only pairwise sums and pairwise products, or a historical priority claim would require separate evidence. This audit takes Theorem 2.14 as a published premise. Its internal proof and lemmas, Smith’s 1995 paper and its historical remark, and the live forum thread were outside the audit. [Existing claim](wiki/problems/ramsey_theory/E1198/claims/1995_10_01_smith.md:33) · [Referee report](report.md)
