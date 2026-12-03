# Mathematical subject

Frozen 2026-12-02T23:27:33Z.

## wiki/problems/arithmetic_functions/E0122/_index.md

**Statement.** For which number theoretic functions $f$ is it true that, for any
$F(n)$ such that $F(n)/f(n)\to 0$ for almost all $n$, there are infinitely many
$x$ such that

$$
\frac{\#\{ n\in \mathbb{N} : n+f(n)\in (x,x+F(x))\}}{F(x)}\to \infty?
$$

**Statement (modified).** For which number theoretic functions $f$ is it true
that, for any $F(n)$ with $F(n)\to\infty$ such that $F(n)/f(n)\to 0$ for almost
all $n$, there are infinitely many $x$ such that

$$
\frac{\#\{ n\in \mathbb{N} : n+f(n)\in (x,x+F(x))\}}{F(x)}\to \infty?
$$

**Notes.** The erdosproblems.com wording (accessed 2026-09-04; page last edited
2026-04-01) fails in two ways that the thread records. The erdosproblems.com
revision of 2026-04-01 replaced $f(n)/F(n)\to0$ by $F(n)/f(n)\to0$ after thread
comments of 2026-03-26 and 2026-03-27 showed that the earlier wording fails for
every $f$: a fast-growing $F$, say $F(x)=x$, satisfies it and keeps the ratio
bounded. The curator agreed on 2026-03-27 that [Er97] and [Er97e] carry the
inverted ratio as a typo, while noting that [Er97] explicitly has the width of
the interval tend to infinity faster than the normal order of $f$, so the
correction there is more than a typo. A thread comment of 2026-07-24 shows that
the current wording, read literally with $x$ a positive integer and $F$
real-valued, fails for every positive-integer-valued $f$: $F(x)=1/x$ has
$F/f\to0$, and $(x,x+1/x)$ contains no integer, so the count is zero for every
$x$; that is a thread comment, not a claim. The change adds $F(n)\to\infty$, the
condition [Er97] carries as the curator describes it. The phrase "infinitely
many $x$ such that the ratio tends to infinity" is read as a limit along a
sequence of $x$: some short intervals receive many more values of $n+f(n)$ than
their length. The erdosproblems.com commentary adds that [Er97] considers only
$f$ growing more slowly than $(\log n)^{1-c}$ for some $c>0$.

## wiki/problems/arithmetic_functions/E0122/claims/2026_12_01_plasma_ai.md

**Claim.** Let $f$ be a real-valued function on the positive integers with
$f(n)\ge0$ for every $n$. For real $x$ and $h$ let $Q_f(x,h)$ be the number of
integers $n\ge1$ with $x<n+f(n)<x+h$, each $n$ counted once. Call
$F:\mathbb R\to\mathbb R$ *admissible* for $f$ if $F(x)>0$ for $x>0$,
$F(x)\to\infty$ as $x\to\infty$ through the reals, and there is one set $S$ of
natural numbers of natural density zero such that, for every positive integer
$m$, $mF(u)\le f(u)$ for all sufficiently large integers $u\notin S$. Say that
$f$ *clusters* if, for every admissible $F$ and all $C$ and $N$, there is a
real $x\ge N$ with $Q_f(x,F(x))>C\,F(x)$. Then:

1. $f$ clusters if and only if, for every integer $C\ge2$, there are integers
   $L,m\ge1$ such that the set of integers $u\ge1$ with $Q_f(u,w)>Cw$ for
   every integer $w$ with $L\le w\le f(u)/m$ does not have natural density
   zero.
2. None of $\omega$, $\Omega$, $\phi$, $\sigma$ and $\tau$ clusters: for each
   of them there is an admissible $F$ and there are $C$ and $N$ with
   $Q_f(x,F(x))\le C\,F(x)$ for every real $x\ge N$.
3. For every nondecreasing $B:\mathbb N\to\mathbb R$ with $B(n)\to\infty$
   there is a positive integer-valued $f$ with $f(n)\to\infty$ and
   $f(n)\le B(n)$ for all large $n$ that clusters.
4. No nondecreasing positive integer-valued $f$ with $f(n)\to\infty$ clusters.

In item 1 a set has natural density zero when its counts in $[0,n)$ are
$o(n)$, and an integer $u$ for which no integer $w$ lies in the range belongs
to the set.

**Covers.** The modified Statement of
[[problems/arithmetic_functions/E0122/_index|Problem 122]], which adds
$F(n)\to\infty$, in this reading: the locations $x$ are real, "almost all"
means outside one set of natural density zero that serves every accuracy, and
"the ratio tends to infinity for infinitely many $x$" means that it is
unbounded on every tail. In that reading item 1 characterizes the nonnegative
$f$ with the property, item 2 says that the five named functions do not have
it, and items 3 and 4 show that the property is not decided by the rate of
growth of $f$ alone. The question asks which functions have the property,
which is a request for a description; the criterion is one, and this page
records the claim as partial, so the problem's standing stays open. The claim
does not address the erdosproblems.com wording, without $F\to\infty$; widths
required to be monotone; or the intervals Erdős reported for $\tau$ and
$\omega$, with which one admissible width with bounded ratios is compatible. A
function with no admissible width, such as a bounded one, clusters vacuously.
