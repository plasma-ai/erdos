# Problem 1188

The following extracts and the [written argument](derivation.md) were
frozen on 22 December 2026 at 05:28:56 UTC. The proof is filed at
`wiki/problems/covering_systems/E1188/claims/evidence/assets/whole_claim/derivation.md`.
The review contract was `docs/verification.md`.

## wiki/problems/covering_systems/E1188/_index.md

**Statement.** Call a set of distinct integers $1<n_1<\cdots<n_k$ with
associated congruence classes $a_i\pmod{n_i}$ a distinct covering system if
every integer satisfies at least one of these congruences. A minimal distinct
covering system is one such that no proper subset forms a covering system.

Let $F(x)$ count the number of minimal distinct covering systems with all moduli
in $[1,x]$. Estimate $F(x)$.

## wiki/problems/covering_systems/E1188/claims/2026_07_12_snyder.md

**Claim.** Let $F(x)$ count the minimal distinct covering systems with all
moduli in $[1,x]$, as in
[[problems/covering_systems/E1188/_index|Problem 1188]]. Then

$$
\frac{\log\log F(x)}{\log x}\to 1\qquad(x\to\infty),
$$

that is, $F(x)=\exp\bigl(x^{1+o(1)}\bigr)$. The upper bound is the trivial
one, at most one residue per modulus, which the bundle states as
$F(x)\le(x+2)^{x+1}$; the content is the lower bound, a family of at least
$2^{x/(2048D(\lfloor\log_2(x+1)\rfloor+1)^4)}$ minimal distinct systems with
moduli at most $x$ for a fixed constant $D$ and all large $x$. As the
write-up describes it, the construction avoids the usual primorial axis of
classes on products of all small primes: it fixes base prime coordinates
and a closing prime, assigns the nonzero residues of each late coordinate
injectively to sparse supports consisting of a pair of earlier coordinates,
reserves private singletons so that every class has an integer only it
covers, which is minimality, and transports the frame to integer congruences
by the Chinese remainder theorem; the free choice of the injection at each
coordinate gives the count. The estimate fixes the scale of $\log\log F$
only: the bundle's two bounds pin $\log F(x)$ between
$x/(\log x)^{4+o(1)}$ and $O(x\log x)$, so the order of $\log F$, not only
its constant, is open; the write-up's remark that sharper asymptotics such
as the constant in $\log F(x)\asymp x\log x$ remain open presupposes an
order the bounds do not establish.

## Scope

The subject is the written proof of both bounds for some fixed $D>0$
and all sufficiently large real $x$, the limit and its consequences.
A residue class is identified modulo its own modulus. Moduli are
distinct within each system. The count treats systems separately.
There are no native dependencies, external computations or nonstandard
premises. The source links give credit only. Attribution, historical
or priority claims, the value of any constant in the source bundle,
builds and formal verification were outside the review.
