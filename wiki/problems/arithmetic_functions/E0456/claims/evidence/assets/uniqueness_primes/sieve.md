# The sieve estimate for Problem 456

Put $k=55$, $L_0(n)=n$ and $L_j(n)=a_jn+1$ with $a_j=36^j$ for
$1\le j\le54$. There are constants $c,\epsilon>0$ such that for all
sufficiently large real $X$, at least $cX/(\log X)^{55}$ distinct
integers $X<n\le2X$ satisfy all three conditions.

1. At least two of $L_1(n),\ldots,L_{54}(n)$ are prime.
2. Every prime factor of $\prod_{i=0}^{54}L_i(n)$ exceeds $X^\epsilon$.
3. The integer $n$ is composite.

In particular the prime factors of $n$ exceed $(\log X)^{60}$.
This reconstructs the sieve step in David Turturean's public outline.
It makes no assertion about the details of the September manuscript.

## External inputs

For a real square-integrable function $G$ supported on the standard simplex
$\mathcal R_m=\{t\in[0,\infty)^m:\sum_i t_i\le1\}$, write
$$
I(G)=\int G^2,\qquad
J_i(G)=\int\left(\int_0^\infty G(t)\,dt_i\right)^2 dt_{\ne i}.
$$
All such integrals are over nonnegative coordinates. We use the following
three results.

- The supremum $M_{54}$ of $\sum_i J_i(G)/I(G)$ over nonzero real
  $L^2$ functions supported on $\mathcal R_{54}$ exceeds $4.00238$.
  This is D. H. J. Polymath, *Variants of the Selberg sieve, and bounded
  intervals containing many primes*, Res. Math. Sci. 1 (2014), article 12,
  DOI 10.1186/s40687-014-0012-7, p. 14, (31)–(33) and Theorem 23(vii).
  It is Theorem 3.9(vii) in arXiv:1407.4897v4.
- For fixed $0<\theta<1/2$ and every fixed $A>0$, the
  Bombieri–Vinogradov theorem gives
  $$
  \sum_{q\le y^\theta}\max_{(b,q)=1}
  \left|\pi(y;q,b)-\frac{\pi(y)}{\varphi(q)}\right|
  \ll_{\theta,A}\frac y{(\log y)^A}.
  $$
  Here $\pi(y;q,b)$ counts primes up to $y$ congruent to $b$ modulo $q$.
  See J. Maynard, *Small gaps between primes*, arXiv:1311.4600v3,
  (1.3) on p. 1 and the first sentence on p. 2.
- We use the prime number theorem in the form
  $\pi(y)=y/\log y+O(y/\log^2 y)$, also stated in Polymath on p. 78
  immediately before (149).

These are literature inputs. The statements were checked in the cited
texts. The proofs and the numerical computation for $M_{54}$ are not
reverified here. We derive the weight estimates below because we need
fixed nonmonic forms, an extra coordinate and a count of distinct integers.

## Choice of weight

Set $\rho=0.2499$, $R=X^\rho$ and $\ell=\log R$.
There is a real $G\in C_c^\infty(\operatorname{int}\mathcal R_{54})$
with $\sum_iJ_i(G)>4.002 I(G)>0$. Indeed these smooth functions are
dense in $L^2$ on the simplex, and integrating out a coordinate has
operator norm at most one by Cauchy–Schwarz since every fiber has length
at most one. The strict inequality therefore survives approximation.

Choose $\delta>0$ so that $\sum_{i=1}^{54}t_i\le1-2\delta$ on the
support of $G$. Let $h$ be the derivative of a nonzero real smooth
bump supported in $(0,\delta)$, and set $F(t)=h(t_0)G(t_1,\ldots,t_{54})$.
Its support lies in the interior of $\mathcal R_k$. The squared norm
of $h$ multiplies both $I$ and each $J_i$ with $i\ge1$, so
$$
\gamma=\rho\sum_{j=1}^{54}J_j(F)-I(F)>0
$$
since $0.2499\cdot4.002>1$. In particular the extra form contributes
no prime term to this inequality.

On the nonnegative orthant define
$$
f(t)=\int_{v_i\ge t_i\ \forall i} F(v)\,dv.
$$
It vanishes if $\sum_i t_i>1$ and also when $t_0=0$ since $\int h=0$.
We may use a smooth compactly supported extension to all of
$\mathbb R^k$ by using the same integral with $F$ extended by zero
and multiplying by smooth cutoffs equal to one for each $t_i\ge0$
and zero for $t_i\le-1$. Write $D$ for differentiation once in every
variable of a function. Then $Df=(-1)^k F$ on the orthant. For
$f_j=f|_{t_j=0}$, differentiation in its $k-1$ variables gives
$Df_j=(-1)^{k-1}\int_0^\infty F\,dt_j$.

Let $W$ be the product of the distinct primes $\le k$ and all prime
divisors of $\prod_j a_j\prod_{1\le i<j\le54}(a_j-a_i)$, each included
once. This is fixed. Choose $b$ modulo $W$ so all $L_i(b)$ are units.
For 2 and 3 we can take $b=1$ locally. For each larger prime the
nonzero forbidden residues $-1/a_j$ occupy at most half the units
since the $a_j$ are nonzero squares. The Chinese remainder theorem
combines the choices. For $p\nmid W$ the forms have $k$ distinct
roots modulo $p$, one each.

All sums over $n$ below are on $X<n\le2X$, $n\equiv b\pmod W$.
Use the smooth Möbius divisor sum
$$
w(n)=\left(\sum_{d_i\mid L_i(n)\ \forall i}
    \left(\prod_i\mu(d_i)\right) f(\log\mathbf d/\ell)\right)^2,
$$
where logarithms of vectors are taken coordinate by coordinate.
Every contributing tuple has $\prod_i d_i\le R$. In particular
$w(n)=0$ for prime $n$, since then $d_0=1$ and $f$ vanishes on that
face.

## The divisor sums

We give the Fourier calculation for the two quadratic forms that occur.
Take $\nu=0$ or $1$, $m=k-\nu$, and let $U$ be empty or consist of
one prime outside $W$. For smooth compactly supported real $g$ on
$\mathbb R^m$ set
$$
B_{\nu,U}(g)=
\sum_{\mathbf d,\mathbf e}^{*}
\frac{\prod_i\mu(d_i)\mu(e_i)}{\prod_{p\mid M}(p-\nu)}
g(\log\mathbf d/\ell)g(\log\mathbf e/\ell),
\qquad M=\prod_i [d_i,e_i].
$$
Here the vectors have $m$ positive integer entries, indexed in the
same order as the arguments of $g$, and $[d,e]$ denotes the least
common multiple. The star requires the least common multiples to be
pairwise coprime and $M$ to be free of primes dividing $W$ or belonging
to $U$. The Möbius factors allow us to keep only squarefree entries,
hence squarefree $M$. We will use
$$
\begin{aligned}
B_{\nu,\varnothing}(g)
  &=\ell^{-m}\left(C_\nu\int_{[0,\infty)^m}(Dg)^2+o(1)\right),\\
C_\nu
  &=\prod_{p\mid W}(1-1/p)^{-m}
    \prod_{p\nmid W}\left(1-\frac{m}{p-\nu}\right)(1-1/p)^{-m}.
\end{aligned} \tag{1}
$$
Both constants are positive, since $p>k$ off $W$ and the factors there
are $1+O_k(p^{-2})$. For a coordinate unit vector $\mathbf u_i$,
$$
\left|B_{\nu,U}\big(g(\cdot)-g(\cdot+u\mathbf u_i)\big)\right|
\ll_g u^2\ell^{-m}\qquad (0\le u\le1), \tag{2}
$$
uniformly in $U$. Implicit constants may depend on the fixed forms and
$W$ throughout.

To prove these estimates, write by Fourier inversion
$$
g(t)=\int_{\mathbb R^m}\psi(\xi)e^{-z\cdot t}\,d\xi,
\qquad z_i=1+\mathrm i\xi_i,
$$
where $\psi$ is the rapidly decreasing Fourier transform of
$e^{\sum_i t_i}g(t)$ with the sign and normalization for this inversion.
Use a second copy with variables $\eta,z'$ and write $s=z/\ell$,
$s'=z'/\ell$. After inserting both integrals the resulting multiplier
of $\psi(\xi)\psi(\eta)$ is the Euler product $P$ whose local factor
equals 1 at excluded primes and otherwise equals
$$
1-\sum_i\frac{p^{-s_i}+p^{-s'_i}-p^{-s_i-s'_i}}{p-\nu}.
$$
At each prime only one coordinate can occur, on the first side, the
second side or both. The interchange is absolutely convergent for each
$\ell$ since the unsigned nonconstant local terms total
$O_m(p^{-1-1/\ell})$.

Factor $P=HZ$ where
$$
Z=\prod_i\frac{\zeta(1+s_i+s'_i)}
                  {\zeta(1+s_i)\zeta(1+s'_i)}.
$$
The corresponding local factor of $Z$ for one coordinate is
$(1-p^{-1-s_i})(1-p^{-1-s'_i})/(1-p^{-1-s_i-s'_i})$.
Thus the local ratios for $H$ at included primes are
$1+O_m(p^{-2})$ uniformly for nonnegative real parts of $s_i,s'_i$.
The ratios at excluded primes are uniformly bounded since the
denominators are bounded away from zero, and there are at most
$\omega(W)+1$ of them, where $\omega$ counts distinct prime factors.
Hence $H$ is bounded independently of $U$ and the frequencies.
For $U=\varnothing$ it tends to $C_\nu$ at each fixed frequency pair,
by uniform convergence of the product and evaluation at $s=s'=0$.

For $|\xi|+|\eta|\le\sqrt\ell$ the expansion
$\zeta(1+w)=1/w+O(1)$ near zero gives
$$
\ell^m Z=(1+O_m(\ell^{-1/2}))
             \prod_i\frac{z_i z'_i}{z_i+z'_i}.
$$
The right side is polynomially bounded in the frequencies since
$\Re(z_i+z'_i)=2$. The expansion follows, for $\Re w>0$, by comparing
the series with the integral from 1 to infinity, with bounded error for
$|w|\le1$. At arbitrary frequencies $|Z|\ll_m\ell^{3m}$ by the
absolutely convergent series for $\zeta$ and $1/\zeta$, each bounded
by $\zeta(1+1/\ell)$. Rapid decay therefore makes the complementary
region negligible even after multiplication by $\ell^m$.

For $U=\varnothing$, dominated convergence on the expanding inner
region gives (1). Indeed the limiting multiplier apart from $C_\nu$
is $\prod_i\frac{z_i z'_i}{z_i+z'_i}$. Writing each reciprocal as
$\int_0^\infty e^{-(z_i+z'_i)t_i}\,dt_i$ and differentiating the
inversion formula gives precisely $\int (Dg)^2$. All resulting
integrals converge absolutely by rapid decay and exponential decay
in $t$. For (2), taking the difference multiplies each Fourier
integrand by $1-e^{-uz_i}$ or $1-e^{-uz'_i}$, bounded respectively
by $u|z_i|$ and $u|z'_i|$. The same two region bounds absorb both
extra polynomial factors, proving (2) without any uniform limit in $U$.

## Total weight and prime weight

Let $T=C_0 X/(W\ell^k)$. In expanding the square for $\sum_n w(n)$,
the compatible pairs of tuples are precisely those allowed by the star
for $\nu=0$, $U=\varnothing$. Indeed a common prime in two coordinates
would require two distinct roots to coincide. Every allowed pair
specifies one class of $n$ modulo $WM$, so contributes a count
$X/(WM)+O(1)$ before its coefficient. The number of $k$-tuples with
product at most $R$ is at most $R(1+\ell)^{k-1}$ by summing over the
first $k-1$ entries and bounding the number of last entries. Since the
coefficients are bounded, (1) gives
$$
\sum_n w(n)=\frac XW B_{0,\varnothing}(f)
   +O(R^2(1+\ell)^{2k-2})=T(I(F)+o(1)). \tag{3}
$$

Fix $1\le j\le54$, write $a=a_j$, and impose primality of $L_j(n)$.
Now $d_j=e_j=1$ since $L_j(n)>R$. For a compatible pair in the other
coordinates let $n\equiv r\pmod{WM}$ be the resulting class. Its
values $an+1$ run through exactly the integers in
$(aX+1,2aX+1]$ congruent to $ar+1$ modulo $aWM$. This class is reduced.
Primes dividing $a$ give residue 1, primes in $W$ are handled by $b$,
and each prime in $M$ imposes a root of a different form. As every
prime dividing $a$ divides $W$ and $(W,M)=1$, we have
$$
\varphi(aWM)=a\varphi(W)\prod_{p\mid M}(p-1).
$$
The prime count for this pair has main term
$[\pi(2aX+1)-\pi(aX+1)]/\varphi(aWM)$.

To sum the errors, let $E(M)$ be the sum over the two endpoints $y$
of the maximum absolute prime discrepancy in the Bombieri–Vinogradov
formula above for $q=aWM$. We have $M\le R^2$, and
$aWR^2\le y^{0.4999}$ eventually since $2\rho=0.4998$. For each
endpoint the moduli are distinct as $M$ varies, so for every fixed $A$
$$
\sum_{M\le R^2} E(M)\ll_A X(\log X)^{-A}.
$$
For squarefree $M$ there are at most $D_0^{\omega(M)}$ pairs per
modulus, where $D_0=3(k-1)$ counts the choices of coordinate and
side or sides. Also $E(M)\ll X2^{\omega(M)}/M$ by counting all
integers in a class and using $M/\varphi(M)\le 2^{\omega(M)}$.
Consequently
$$
\sum_{M\le R^2}\mu^2(M)D_0^{2\omega(M)}E(M)
\ll X(1+2\ell)^{2D_0^2}.
$$
Indeed $(2D_0^2)^{\omega(M)}$ for squarefree $M$ counts ordered
factorizations into $2D_0^2$ positive integers, and summing reciprocal
products costs at most $1+2\ell$ per factor. Cauchy–Schwarz with
these two estimates bounds the total absolute weighted error by
$o(T)$ upon choosing $A>2D_0^2+2k$. The coefficients from $f_j$ are
bounded independently of $X$.

The prime number theorem gives
$\pi(2aX+1)-\pi(aX+1)\sim aX/\log X$. The constant in (1) satisfies
$C_1=C_0\varphi(W)/W$ because away from $W$
$$
\left(1-\frac{k-1}{p-1}\right)(1-1/p)^{-(k-1)}
=(1-k/p)(1-1/p)^{-k}.
$$
Thus (1) for $f_j$ gives
$$
\begin{aligned}
\sum_{n:\,L_j(n)\ {\rm prime}} w(n)
 &=\frac{\pi(2aX+1)-\pi(aX+1)}{a\varphi(W)}
     B_{1,\varnothing}(f_j)+o(T)\\
 &=T\big(\rho J_j(F)+o(1)\big).
\end{aligned} \tag{4}
$$
In particular neither the nonmonic leading coefficient nor the choice
of a single residue class modulo $W$ changes the limit of the ratio of
prime weight to total weight.

## Excluding small prime factors

Take $0<\epsilon\le\rho$ and a prime $p\le X^\epsilon$. For $p\mid W$
no $L_i(n)$ is divisible by $p$ on our progression. Otherwise fix
$0\le i\le54$ and impose $p\mid L_i(n)$. No other coordinate can be
divisible by $p$. In the inner divisor sum pair each tuple free of $p$
with the tuple obtained by multiplying $d_i$ by $p$. They have opposite
Möbius signs. This replaces $f$ by
$$
g(t)=f(t)-f(t+u\mathbf u_i),\qquad u=\frac{\log p}{\ell},
$$
with all divisors now free of $p$. This pairing is exact even across
the support boundary because we evaluate $f$ as zero there whenever
the product of the divisors exceeds $R$. It works also if $p^2$
divides the form, since the divisors in the sum are squarefree.

The additional root condition modulo $p$ combines with each compatible
class modulo $WM$ to give one class modulo $pWM$. Expanding as in (3)
and using (2) gives uniformly
$$
\begin{aligned}
\sum_{n:\,p\mid L_i(n)}w(n)
 &=\frac X{pW}B_{0,\{p\}}(g)+O(R^2(1+\ell)^{2k-2})\\
 &\ll \frac{T}{p}\left(\frac{\log p}{\ell}\right)^2
          +R^2(1+\ell)^{2k-2}.
\end{aligned} \tag{5}
$$
The error is uniform since $|g|\le2\|f\|_\infty$ and its orthant
support still requires $\prod_i d_i\le R$. By splitting into dyadic
intervals and using $\pi(y)\ll y/\log y$ we get
$\sum_{p\le y}(\log p)^2/p\ll(\log y)^2$ for $y\ge2$.
Hence (5) summed over all coordinates and $p\le X^\epsilon$ bounds
the total weight of integers failing condition 2 by
$$
O(\epsilon^2 T)+O(X^{\epsilon+2\rho}(1+\ell)^{2k-2})
=O(\epsilon^2 T)+o(T).
$$
The constants here are independent of $\epsilon$, since $\rho$ is
fixed and $\epsilon+2\rho\le3\rho<1$. In particular taking just
$i=0$ and $p\le(\log X)^{60}$ gives $o(T)$ for those exclusions alone.

Let $P(n)$ count prime values among $L_1(n),\ldots,L_{54}(n)$.
Equations (3) and (4) give
$$
\sum_n (P(n)-1)w(n)=(\gamma+o(1))T.
$$
Since $P(n)-1\le53$, we can fix $\epsilon>0$ sufficiently small
and then take $X$ sufficiently large that the sum restricted to
condition 2 is at least $\gamma T/2$. Only integers with $P(n)\ge2$
and composite $n$ contribute positively.

For every integer retained by condition 2 and all large $X$, each
$L_i(n)\le X^2$ has at most $2/\epsilon$ prime factors counted with
multiplicity. It therefore has at most $2^{2/\epsilon}$ squarefree
divisors. Thus
$$
w(n)\le\|f\|_\infty^2\,2^{4k/\epsilon}.
$$
This fixed bound turns the positive sum into a lower bound of
$\gg T\gg X/(\log X)^{55}$ for the number of distinct integers
satisfying the three conditions, as required.
