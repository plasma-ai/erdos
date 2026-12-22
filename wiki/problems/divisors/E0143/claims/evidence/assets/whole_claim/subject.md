# Problem 143

Frozen 2026-12-22 at 04:21:45 UTC. The two questions are separate.
The subjects are the proofs of both theorems and their applications.
Neither relies on a native L-claim or formalization.

## wiki/problems/divisors/E0143/_index.md (lines 25–42)

**Statement.** Let $A\subset (1,\infty)$ be a countably infinite set such that
for all $x\neq y\in A$ and integers $k\geq 1$ we have

$$
\lvert kx -y\rvert \geq 1.
$$

Does this imply that $A$ is sparse? In particular, does this imply that

$$
\sum_{x\in A}\frac{1}{x\log x}<\infty
$$

or

$$
\sum_{\substack{x <n\\ x\in A}}\frac{1}{x}=o(\log n)?
$$

## wiki/problems/divisors/E0143/claims/2026_10_02_apicella.md (lines 33–61)

**Claim.** The first displayed assertion of
[[problems/divisors/E0143/_index|Problem 143]] is false: there is a
countably infinite set $A\subset\mathbb{Q}\cap[2,\infty)$ with no finite
accumulation point such that $\lvert ka-b\rvert\ge1$ for all distinct
$a,b\in A$ and all integers $k\ge1$, while

$$
\sum_{a\in A}\frac{1}{a\log a}=\infty.
$$

This is Theorem 1.2 of Mattia Apicella's manuscript *A rational
counterexample to the reciprocal-logarithmic assertion in Erdős problem 143*
(dated 2 October 2026, 15 pages, in the repository linked above at its
pinned commit). Every point of $A$ lies within $\tfrac12 m^{-12}$ to the
right of an integer $m$, and $A$ is the union of a nested sequence of finite
sets $F_1\subset F_2\subset\cdots$ with $\sum_{a\in F_R}1/(a\log a)\ge R/576$.
The manuscript's analytic input is a selection lemma (its Theorem 2.1): a
periodic set of integers of density above $2/3$ contains, above any
threshold, a finite primitive set of weight $\sum 1/(n\log n)$ above $1/6$,
proved through Euler products of Dirichlet $L$-functions, character
orthogonality and an Abel average over the level sets of $\Omega(n)$, which
are primitive. The construction places each new block on a common grid $DN$
whose residue classes the earlier configuration excludes only in small
proportion, perturbs the selected integers by a rational shift with a prime
private to the block so that all earlier multiplier constraints survive, and
repeats; each round keeps every earlier point and adds weight at least
$1/576$. The author notes that the result is consistent with the
logarithmic-density theorem of Koukoulopoulos, Lamzouri and Lichtman, the
problem's other displayed assertion.

## wiki/problems/divisors/E0143/claims/2025_02_13_koukoulopoulos_lamzouri_lichtman.md (lines 32–50)

**Claim.** Let $A\subset(1,\infty)$ be a countably infinite set such that
$\lvert kx-y\rvert\ge1$ for all distinct $x,y\in A$ and all integers
$k\ge1$. Then

$$
\sum_{\substack{x<n\\ x\in A}}\frac{1}{x}=o(\log n),
$$

the second displayed assertion of
[[problems/divisors/E0143/_index|Problem 143]]. This is the contrapositive
of Theorem 1 of the paper on the library card
[[../library/divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/_index|koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem]]:
if a discrete set $A$ of positive reals satisfies
$\limsup_{x\to\infty}(\log x)^{-1}\sum_{\alpha\in A\cap[1,x]}1/\alpha>0$,
then for every $\epsilon>0$ there are distinct $\alpha,\beta\in A$ and a
positive integer $n$ with $\lvert n\alpha-\beta\rvert<\epsilon$. The
problem's hypothesis with $k=1$ keeps distinct elements at least $1$ apart,
so $A$ is discrete, and the conclusion with $\epsilon=1$ is exactly what the
hypothesis forbids; the upper logarithmic density of $A$ is therefore $0$.

## Written subjects

The short file names identify the prints the readers received.

- `ap.pdf` was an excerpt of Mattia Apicella,
  [A rational counterexample to the reciprocal-logarithmic assertion in Erdős problem 143](https://github.com/mapice/erdos-143-candidate-disproof/blob/0f4b96940c97c7e0c36d17b584ec2bf1d842c02a/paper/erdos143-candidate.pdf),
  dated 2 October 2026. The cut covers §§1–7 and the order of choices
  in §§8.1–2 through p. 13, Definition 1.1, (1.1), (1.3)–(1.5) and
  Theorems 1.2 and 2.1. It omits the abstract, formalization commentary
  on pp. 2–3 and §8.3 onward. It includes the selection at each fixed
  period, both orders in the multiplier condition, finite extension
  and the nested union.
- `kll.pdf` was Dimitris Koukoulopoulos, Youness Lamzouri and Jared
  Duker Lichtman,
  [Erdős's integer dilation approximation problem and GCD graphs](https://arxiv.org/pdf/2502.09539v1),
  arXiv:2502.09539v1, 13 February 2025. The subject is Theorem 1 on p. 2
  and its proof through §11, with the strict-cutoff application above.
  The review excludes further density assertions and quantitative rates.

## Literature inputs

- `primes.pdf` was D. Koukoulopoulos,
  [The Distribution of Prime Numbers](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf),
  author's preliminary edition. For Apicella §2 the readers used
  Theorem 4.6, (10.5), the opening of Ch. 11, (11.1)–(11.2) and
  Theorem 11.1. Cancellation over complete periods and partial summation
  suffice for continuity at 1. These are the classical inputs cited
  to Tao [4]. For the second proof this is reference [20], Theorems
  1.10 and 14.2, Exercise 14.5(a)–(b), Axioms 1–2 and Theorem 18.11(a).
- `km.pdf` was Koukoulopoulos and Maynard [21],
  [On the Duffin–Schaeffer conjecture](https://arxiv.org/pdf/1907.04593v3),
  arXiv:1907.04593v3. The relevant graph definitions and estimates
  are in §§6, 10–11.
- `kmy.pdf` was Koukoulopoulos, Maynard and Yang [22],
  [An almost sharp quantitative version of the Duffin–Schaeffer conjecture](https://arxiv.org/pdf/2404.14628v2),
  arXiv:2404.14628v2. The readings cover selected statements and proof
  steps in §§8, 11, 13–14, including Lemmas 11.3, 13.2 and 14.2,
  Propositions 8.1 and 8.3, and the inequalities of Lemma 15.1,
  Case 2, (15.10)–(15.15). The adaptations in the second proof to
  rational vertices, signed valuations and its quality function
  were part of the subject.

For the irrational case of (2.11) the readers also received a direct
argument. Integrate torus characters along the line of speeds
$1/\alpha$ and $1/\beta$ and approximate rectangle indicators from both sides.
This gives the product of lengths for the periodic events up to bounded
initial segments. The review checks the transfer to the actual overlaps.
