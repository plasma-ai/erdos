# Problem 335 — the intermediate-scale theorem and its application

Frozen 2026-12-22 04:58:18 UTC under `docs/verification.md`.
No native L-claims are consumed. The review addresses separately
the printed theorem and proof, and the application to Problem 335.

## 1. Ackelsberg–Richter, Theorem 8.7

Ethan Ackelsberg and Florian K. Richter, *An inverse theorem for sumsets
of sets of positive density in the integers*,
[arXiv:2604.12864v1](https://arxiv.org/pdf/2604.12864v1).
The version stamp reads 14 April 2026 and the title page 15 April 2026.
The printed statement on p. 55 and Definition 8.6 on pp. 54–55 of
`ackelsberg-richter.pdf` govern the review.

**Theorem 8.7 (Structure theorem for $U^2(\mathbf N,\mathbf H)$-seminorm).**
Let $f:\mathbb N\to[0,1]$, and suppose
$\mathbf N=(N_s)_{s\in\mathbb N}$,
$\mathbf K^+=(K_s^+)_{s\in\mathbb N}$, and
$\mathbf K^-=(K_s^-)_{s\in\mathbb N}$ are sequences in $\mathbb N$
satisfying

$$
1\prec\mathbf K^-\prec\mathbf K^+\preceq\mathbf N.
$$

After replacing $(\mathbf N,\mathbf K^+,\mathbf K^-)$ by a subsequence
if necessary, there exist sequences
$\mathbf H^+=(H_s^+)_{s\in\mathbb N}$ and
$\mathbf H^-=(H_s^-)_{s\in\mathbb N}$ with

$$
\mathbf K^-\preceq\mathbf H^-\prec\mathbf H^+\preceq\mathbf K^+
$$

such that for any $\mathbf H=(H_s)_{s\in\mathbb N}$ with
$\mathbf H^-\prec\mathbf H\prec\mathbf H^+$ the pair
$(\mathbf N,\mathbf H)$ is a $U^2$ good scale for $f$.

In §8.1, $1\prec\mathbf H$ means $1/H_s\to0$,
$\mathbf H\preceq\mathbf N$ means $H_s\le N_s$ for all sufficiently
large $s$, and $\mathbf H\prec\mathbf N$ means $H_s/N_s\to0$.
The full tuple convention appears on p. 45. Use all clauses of
Definition 8.6, including its sets $\Gamma_s^{(1)}$, $\Gamma_s^{(2)}$
and $W_{s,C}$, the averages along $\mathbf N$ and the auxiliary
sequence $\mathbf H'$.

### Reading paths

The first column gives printed page numbers. The second counts pages
of `ackelsberg-richter.pdf` starting at 1. The reading copy preserves
the mathematical text on each selected page. Adjacent material on
these pages supplies context only.

| Printed | Copy | Material |
| --- | --- | --- |
| 1, 4, 6–7 | 1–4 | Edition, positive integers, $[N]$, densities, §2 notation |
| 18 | 7 | §5.1, $e(x)$ and distance to the nearest integer |
| 30–32 | 8–10 | §6, finite and interval norms, (6.1)–(6.2), Theorem 6.1 and Remark 6.2 |
| 38–40 | 11–13 | §§7.4–7.6, averages, inner products and norms along a sequence |
| 41–43 | 14–16 | Lemma 7.12 and proof |
| 45–50 | 17–22 | §§8.1–8.2, (8.1)–(8.3), Definition 8.1, Theorem 8.2, Corollaries 8.3 and 8.4 with proofs |
| 53–55 | 23–25 | §8.3, (8.7)–(8.12), Definition 8.6 and Theorem 8.7 |
| 56–60 | 26–30 | Lemma 8.8, its proof and the entire proof of Theorem 8.7 through the end of the argument on p. 60 |
| 16–17, 62, 70–73 | 5–6, 31–35 | (4.2), Theorem 4.7, Theorems 9.1 and 9.9, (9.5)–(9.6) and §9.5 |
| 116–117 | 36–37 | Bibliographical entries [Tao12] and [TV06] |

Examine the proof of Theorem 8.7 in full, including the internal
results it uses to the extent needed. Record the reading depth of
each mathematical input. The following are the outside references
in §6.

- [Tao12] Terence Tao, *Higher Order Fourier Analysis*, Graduate
  Studies in Mathematics 142, AMS, 2012. `tao-higher.pdf` is the
  [author's preliminary version](https://terrytao.wordpress.com/wp-content/uploads/2012/12/gsm-142-tao7-higher-book-05june2012.pdf)
  unchanged. Read §1.2.2, printed pp. 33–39 (copy pp. 41–47),
  including Definition 1.2.7, Lemma 1.2.8, Corollary 1.2.9,
  Proposition 1.2.10 and Theorem 1.2.11 with its proof. The citation
  in §6 is to Theorem 1.2.11.
- [TV06] Terence Tao and Van H. Vu, *Additive Combinatorics*,
  [Cambridge University Press, 2006](https://doi.org/10.1017/CBO9780511755149).
  The comparison beside (6.2) cites Eq. (11.9), p. 422, with “cf.”
  The supplied formula for review is (6.2) on p. 32 in Ackelsberg
  and Richter. The book page is unavailable in this packet. Identify
  the basis for any use of the comparison.

## 2. Application to Problem 335

### wiki/problems/additive_combinatorics/E0335/_index.md

**Statement.** Let $d(A)$ denote the density of $A\subseteq \mathbb{N}$.
Characterise those $A,B\subseteq \mathbb{N}$ with positive density such that

$$
d(A+B)=d(A)+d(B).
$$

### Scale choice in the written argument

The source is the work of Will Howe, Grant Huffman, Jensen Kohlmeyer
and Liam Kruer associated with
`wiki/problems/additive_combinatorics/E0335/claims/2026_11_12_howe_huffman_kohlmeyer_kruer.md`.

Use positive integers and ordinary natural densities. Let $C=A+B$,
$\alpha=d(A)>0$, $\beta=d(B)>0$, $s=\alpha+\beta=d(C)$ and
$s<b^*(C)$, where $b^*(E)=\inf_{q\ge1}|R_q(E)|/q$ and $R_q(E)$ is
the set of residues met by actual elements of $E$. Write
$\Delta=b^*(C)-s$ and $\delta_E=b^*(E)-d(E)$. The macroscopic
application concerns $0<\min(\delta_A,\delta_B)\le\Delta$ and
a fixed positive integer modulus $M$ as in the source.
The irrational-input excerpt assumes both $\alpha,\beta$ irrational.

The claim to examine is the passage from any sequence of prefix lengths
tending to infinity to a common rapidly increasing subsequence $N_k$
with $N_{k-1}/N_k\to0$ and a single integer scale $H_k$,
$H_k\to\infty$, $H_k/N_k\to0$. The local applications take ordinary
prefix count errors up to $2N_k$ or $3N_k$ to be $o(H_k)$ and require
a good scale for one or both indicators. In the macroscopic application
the authors take $((L N_k)_k,(H_k)_k)$ to be a $U^2$ good scale for
each of $1_A,1_B$ and every fixed positive integer $L$. For each
$E\in\{A,B,C\}$ and residue $r\bmod M$ they use

$$
F_{E,r,k}(t)=\frac M{N_k}
  |E\cap[1,\lfloor tN_k\rfloor]\cap(r+M\mathbb Z)|
$$

with limits $F_{E,r}$ satisfying
$N_k\sup_{0\le t\le T}|F_{E,r,k}(t)-F_{E,r}(t)|=o(H_k)$
for every fixed finite $T>0$. Examine this use through the selection
of common starts and the stated window count limits. Treat the
cyclic results in Theorems 4.7, 9.1 and 9.9 as external statements
for this application and check the passages actually used, including
§9.5. The subsequent classification of the profiles, the full
characterization of equality pairs and formal proofs are outside
this assignment.

- `335-overview.pdf` contains the identifying material and formulas
  (1.1)–(1.2) on printed p. 1 and the opening of §4 through (4.2)
  on printed p. 3 of *A periodic-summand characterization for Erdős
  Problem 335*, hexagon:2611.00773v1, November 2026.
- `335-scales.md` gives the five scale passages from the
  [authors' mathematical notes](https://github.com/Ghuffy1/erdos-335/tree/29e64ce67b4999f76657bb4b51e306076f59e689/paper)
  at the linked revision.
  Each heading gives its original path and inclusive line numbers.
  Follow the passages in order, from the local compensation argument
  through the macroscopic profiles and `paper/gluing-details.md`.
  Relative references between these notes use their original names.
