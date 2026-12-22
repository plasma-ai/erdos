# Written Subject for Problem 326

The review subject was frozen on 22 December 2026 at 03:38:05 UTC.
Line numbers refer to the pages as read then. The passages below
preserve the scope of that reading. They include the abbreviated
account of Lemma 5.3 that the review tests.

## Problem and Formulations

`wiki/problems/additive_bases/E0326/_index.md`, lines 25–33

**Statement.** Does there exist $A=\{a_1<a_2<\cdots\}\subset \mathbb{N}$ which
is a minimal basis of order $2$ (i.e. every large integer is the sum of $2$
elements from $A$, and no proper subset of $A$ has this property), such that

$$
\lim_{k\to \infty}\frac{a_k}{k^2}=c
$$

for some $c\neq 0$?

The Statement is the formulation of 17 April 2026. There is no separate
modified Statement on this page. The Formulation records two other
questions (lines 35–38 and 45–47).

The following restatements identify the passages from P. Erdős and
R. L. Graham, *Old and new problems and results in combinatorial
number theory*, Monographies de L'Enseignement Mathématique 28 (1980).
The readers saw the two printed extracts.

- Printed p. 47 (PDF p. 43), from the original question to the last
  display. Erdős first asked for a sequence with $a_k/k^2\to c$ and
  a representation $n=a_i+a_j$ for every $n$. Cassels obtained
  $a_k=ck^2+O(k)$ by adjoining terms to a basis. Could the ratio
  converge for a basis that loses the basis property on deletion of
  any term?
- Printed p. 48 (PDF p. 44), opening paragraph and question. Erdős
  and Graham conjectured a negative answer. They also asked whether
  every basis of order two contains a basis whose ratio has no limit.

The source card is `_index.md` in the directory
`erdos_1980_old_new_problems_results_combinatorial_number_theory`
under `library/number_theory/`.

## Claim

`wiki/problems/additive_bases/E0326/claims/2026_05_20_bhalla.md`,
lines 35–47 through the counting assertion

**Claim.** The answer to [[problems/additive_bases/E0326/_index|Problem 326]]
is yes. Theorem 1.1 of Aron Bhalla's manuscript *A Regularly Thin Minimal
Asymptotic Basis of Order Two*
(Bhalla's manuscript)
asserts a constant $C>0$ and a minimal asymptotic basis
$A=\{a_1<a_2<\cdots\}\subset\mathbb N$ of order $2$ whose counting function
satisfies $A(x)=C\sqrt x+O(1)$; consequently $a_k/k^2\to C^{-2}\neq0$. That is
the basis the problem asks for, which Erdős and Graham expected not to exist.
The construction places one private witness at a time: a large integer whose
only representation as a sum of two elements of $A$ uses a prescribed earlier
element, so that removing any element destroys infinitely many
representations and $A$ is minimal, while covering blocks and smoothing steps
keep the counting function within a bounded distance of $C\sqrt x$.

## Source Statements and Construction

The directory is `bhalla_2026_regularly_thin_minimal_asymptotic_basis_order`
under `library/additive_bases/`. The first extract is from
`theorem_1_1.md`, lines 17–58.

Setting (p. 1). A set $A\subset\mathbb N$ is an asymptotic basis of order $2$
when every sufficiently large integer lies in $A+A$, and it is minimal when
no proper subset of $A$ is still an asymptotic basis of order $2$. Here
$A(x)$, which the paper uses without defining it, is the number of elements
of $A$ up to $x$. For $a\in A$ the paper sets

$$
P_a=\{n:\ n=a+b\text{ for some }b\in A,
n\notin(A\setminus\{a\})+(A\setminus\{a\})\},
$$

the sums destroyed by removing $a$, and observes that $A$ is minimal when
every $P_a$ is infinite, since removing $a$ then leaves infinitely many
arbitrarily large elements of $P_a$ unrepresented.

**Theorem 1.1** (p. 1, restated). For some $C>0$ an order-two minimal
asymptotic basis in $\mathbb N$ has counting error $A(x)-C\sqrt x$
bounded as $x\to\infty$. Its elements in increasing order therefore
satisfy $a_k\sim C^{-2}k^2$.

The abstract (p. 1) says the construction works for a sufficiently large
constant $C>0$, and the paper says (p. 2) it does not try to optimise $C$.

## Proof pointer

Sections 2 to 8, pp. 2--17. The basis is built in epochs, with one active
private witness at a time: in epoch $j$ a large integer $X_j$ is reserved as
a witness for an element $a_j$ placed earlier. Covering blocks built from
quotient--remainder grids (Lemma 3.2, p. 5, with the separating code of
Lemma 2.1, pp. 2--3) represent the next range of sums while avoiding $X_j$;
a lower seam (Lemma 4.1, p. 7) goes in below $X_j$, and the release element
$b_j=X_j-a_j$ makes $X_j=a_j+b_j$ the unique representation. Each not yet
closed square shell $\mathcal H_r=[r^2,(r+1)^2)\subset[1,X_j)$ with
$r\ge r_*$, for a fixed cutoff $r_*$, is then filled to a prescribed count
$q_r\in\{\lfloor C\rfloor,\lceil C\rceil\}$ without a second
representation of $X_j$ (Lemma 5.3, p. 9, with the forced-shell bound
Lemma 6.3, p. 11); no element up to $X_j$ is added afterwards, so the
representation stays unique (Lemma 6.5, p. 12), and an upper seam covers
the sums near $2X_j$. Section 8 (pp. 16--17) checks the three properties:
the covered intervals give $[N_0,\infty)\subset A+A$; the exact shell counts
give $A(x)=\sum_{r_*\le r<R}q_r+O(1)=CR+O(1)$ for $R^2\le x<(R+1)^2$; and
since every element is chosen as some $a_j$ infinitely often, every $P_a$ is
infinite.

The second extract is from `_index.md` in the same directory,
lines 66–87.

- Theorem 1.1
  (p. 1): for some constant $C>0$ there is a minimal asymptotic basis
  $A\subset\mathbb N$ of order $2$ with $A(x)=C\sqrt x+O(1)$, so
  $a_k\sim C^{-2}k^2$; the page also records the paper's minimality criterion
  (p. 1), that $A$ is minimal when removing any one element destroys
  infinitely many sums.

The finite lemmas are tools of the construction only and get no pages of
their own: Lemma 2.1 (pp. 2-3), for every $M\ge1$, gives subsets
$\Gamma_1,\ldots,\Gamma_M$ of $\{1,\ldots,R_0(M)\}$ such that for all
disjoint $I,J\subset\{1,\ldots,M\}$ with $I\cup J\neq\varnothing$ some
$\lambda$ lies in $\Gamma_j$ for every $j\in J$ and in no $\Gamma_i$ with
$i\in I$; Lemma 3.2 (p. 5), with $B$, $D$ depending only on $M$ and for all
sufficiently large $L$, covers an interval $J=[N,N+L)$ outside a protected
set $P\subset J$ by $S+S$ while keeping $P\cup Q$ out of $S+S$, for
$\lvert P\rvert+\lvert Q\rvert\le M$ and $Q\cap J\subset P$, avoiding a
forbidden set of at most $C_F\sqrt L$ points, with $\lvert S\rvert\le B\sqrt L$
and $S\subset[N/2-DL,N/2+DL]$; Lemma 5.3 (p. 9), when every square shell holds
at most $C_*$ points, fills a sufficiently large shell below $X$ up to a count
$q_r=O_C(1)$ without a second representation of a uniquely represented $X$; and
Lemma 6.5 (p. 12) keeps a unique representation of $n$ unique when no element at
most $n$ is added later.

## Written Proof

Aron Bhalla, *A Regularly Thin Minimal Asymptotic Basis of Order Two*,
revision linked on 14 June 2026 at
<https://drive.google.com/file/d/1VKaFmiMWWMW7NME-L47HVGSWOoBt9sug/view>.
Both readers had all 17 pages of this print. The written argument
is Theorem 1.1 and its proof, including the consequence for the
increasing enumeration.

- The abstract and §1 on pp. 1–2 give the statement, definitions, outline
  and conventions.
- Sections 2–4 on pp. 2–8 contain Lemmas 2.1, 3.1, 3.2 and 4.1.
- Sections 5–6 on pp. 9–12 contain Lemmas 5.1–5.3, 6.1–6.3 and 6.5,
  with Remarks 6.4 and 6.6.
- Sections 7–8 on pp. 12–17 give the construction and conclusion.

No native L-claim premises, external computational inputs or external
literature lemmas are identified in this proof. The finite probability
arguments use elementary counting, independent choices, the union bound
and the exponential bound for a product of failure probabilities.
Historical references in §1 are background.
