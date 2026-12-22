# Written mathematical subject for Problem 279

Frozen 2026-12-22 at 04:56:43 UTC. No native claim is a premise.

## wiki/problems/covering_systems/E0279/_index.md (lines 26–39)

**Statement.** Let $k\geq 3$. Is there a choice of congruence classes
$a_p\pmod{p}$ for every prime $p$ such that all sufficiently large integers can
be written as $a_p+tp$ for some prime $p$ and integer $t\geq k$?

**Formulation.** erdosproblems.com, like its source (Erdős and Graham's 1980
monograph, p. 29), does not say which integer represents each class, and the
condition $t\ge k$ needs one: with $a_p=-kp$, every $n\ge2$ is $a_p+tp$ for a
prime factor $p$ of $n$ and $t=k+n/p$. The page reads $a_p$ as the least
residue, $0\le a_p<p$. This is the reading under which the source's remark that
the condition $t\ge1$ already rules out some sequences of moduli makes sense,
and the normalization that Chen's manuscript and the formal-conjectures
statement use. Any other nonnegative representative $a_p+sp$ with $s\ge1$
represents only integers that the least residue already represents, so the
reading $a_p\ge0$ asks the same question.

## wiki/problems/covering_systems/E0279/claims/2026_07_28_chen.md (lines 31–35)

**Claim.** The answer to
[[problems/covering_systems/E0279/_index|Problem 279]], read with least
residues, is yes: for every integer $k\ge3$ there are residues
$0\le r_p<p$, one for each prime $p$, and an $N$ such that every $n\ge N$
equals $r_p+tp$ for some prime $p$ and some integer $t\ge k$.

## Written subject

Wanfang Chen, [One residue class modulo each prime can cover every sufficiently large integer](https://github.com/WanfangChen/Erdos/blob/97cf619ff3621df225fce2918ff0adaa0d208275/paper.pdf),
claim posted 28 July 2026. The pinned PDF is undated. The reading copy
chen.pdf gives the full mathematical text and references without the
abstract or declarations. Use Theorem 1.1, Lemma 1.2, the deterministic
sieve of Proposition 2.1, and the assignment and permanence argument
through the theorem proof on p. 10. The same assignment must work on
a whole tail for each fixed k. The finite-window discussion is separate.

## Literature boundaries

- Chen [2], Fouvry and Tenenbaum, [Multiplicative functions in large arithmetic progressions and applications](https://arxiv.org/pdf/2004.04766v4),
  14 March 2021, ft.pdf pp. 1–9, discrepancy definitions, Definition
  1.1 and Theorem 1.8. Use D = h, K = 1, and check both endpoints
  and all residue restrictions in (2.4)–(2.6).
- Chen [1], de la Bretèche and Tenenbaum, [Remarks on the Selberg–Delange method](https://arxiv.org/pdf/2010.12929v8),
  Acta Arithmetica 200 (2021), bt.pdf pp. 1–5, Theorem 2.1.
  Check the prime sum, convergence condition and Euler constant for
  A = 2 and r = δ in (2.7)–(2.8). Uniformity after inversion is
  a separate part of Chen's argument.
- Chen [4], Kurlberg, Lester and Rosenzweig, [Superscars for Arithmetic Point Scatterers II](https://arxiv.org/pdf/1910.04262v3),
  12 February 2021, klr.pdf pp. 1, 7–10, §2.1, (2.4)–(2.6) and
  Theorem 2.2. Use the formulation of Friedlander–Iwaniec [3],
  Lemma 6.11 given there, including upper weights, support, absolute
  bounds and the dimension condition. The book itself is not supplied.
  Apply at dimension one with β at least five, s at least β+1.
  Keep the prime cutoff conventions and absolute constants explicit.
- D. Koukoulopoulos, [The Distribution of Prime Numbers](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf),
  author's preliminary version of the 2019 book, primes.pdf.
  Use Theorem 3.4(c) on the Mertens product and Theorem 12.1
  on primes in reduced progressions, specialized to fixed moduli
  with partial summation for the logarithmic weights. For Lemma 2.3
  use $\Gamma(1+z)=z\Gamma(z)$ and the Weierstrass product
  $1/\Gamma(1+z)=e^{\gamma z}\prod_{n\ge1}(1+z/n)e^{-z/n}$
  at positive real z, where γ is Euler's constant.

## Reading copies

The versions and page ranges above identify the excerpts supplied
as `chen.pdf`, `ft.pdf`, `bt.pdf` and `klr.pdf`. The preliminary book
`primes.pdf` was retrieved from the author's URL on 22 December
2026 UTC. The relevant passages are printed pp. 40 and 118. None
of these reading copies is held here.
