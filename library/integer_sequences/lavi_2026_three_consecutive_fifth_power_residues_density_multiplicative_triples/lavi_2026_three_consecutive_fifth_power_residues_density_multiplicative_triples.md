# Three consecutive fifth-power residues and the density of multiplicative triples

Yair Lavi

17 December 2026

**Abstract**

We prove that $\Lambda(5,3)<\infty$. There is a constant $B_0$ such that, for every sufficiently large prime $p$, there is an integer $1\le n\le B_0$ for which $n,n+1,n+2$ are nonzero fifth powers modulo $p$. This resolves the quintic finiteness case of Erdős Problem 436. More strongly, for every completely multiplicative function taking values in the third or fifth roots of unity, the starting points of consecutive triples on which the function equals 1 have positive lower natural density. If the function has infinite pretentious distance from every Dirichlet character, the same conclusion holds for every value in its target group and every fixed positive step. The argument gives no explicit value of $B_0$.

## 1 Introduction

Throughout, $\mathbb N=\{1,2,\ldots\}$. For integers $k,m\ge2$ and a prime $p$, let $r(k,m,p)$ be the least positive integer $n$ for which $n,n+1,\ldots,n+m-1$ are nonzero $k$th powers modulo $p$. Put $r(k,m,p)=\infty$ if no such run exists, and define

$$\Lambda(k,m)=\limsup_{\substack{p\to\infty\\ p\text{ prime}}}r(k,m,p).$$

For fixed $k,m$, Brauer [1, Satz 2] proved that $r(k,m,p)<\infty$ for all sufficiently large primes $p\equiv1\pmod k$. This extends to all sufficiently large primes, since the nonzero $k$th powers modulo $p$ are precisely the nonzero $d$th powers for $d=\gcd(k,p-1)$. Indeed the group of units is cyclic, and only finitely many divisors $d$ of $k$ occur. The case $d=1$ is immediate. Lehmer and Lehmer [2] asked whether $\Lambda(k,m)$ is finite and, if so, what its value is.

Erdős and Graham [3, pp. 86–87] asked whether $\Lambda(k,2)$ is finite for every $k\ge2$ and $\Lambda(k,3)$ for every odd $k\ge3$. They also asked for estimates in the finite cases. These questions are now listed together as Erdős Problem 436 [4]. Hildebrand [5] settled the finiteness question for pairs in Erdős Problem 436 by proving $\Lambda(k,2)<\infty$ for every $k\ge2$. Graham [6] proved that $\Lambda(k,4)=\infty$ for every $k\ge2$. Since $\Lambda(k,m)$ is nondecreasing in $m$, it follows that $\Lambda(k,m)=\infty$ for all $k\ge2$ and $m\ge4$.

For triples, Lehmer and Lehmer [2, (2)] proved that $\Lambda(2,3)=\infty$. Since every nonzero $k$th power modulo $p$ is a quadratic residue when $k$ is even, it follows that $\Lambda(k,3)=\infty$ for every even $k\ge2$. Lehmer, Lehmer, Mills and Selfridge proved $\Lambda(3,3)=23532$ [7, Theorem 1(b)–(c)]. We prove finiteness for the next odd exponent.

Write $\mu_\ell=\{z\in\mathbb C:z^\ell=1\}$. A function $f:\mathbb N\to\mu_\ell$ is *completely multiplicative* if $f(ab)=f(a)f(b)$ for all $a,b\in\mathbb N$. We call a value $c\in\mu_\ell$ a *colour*. For such $c$ and $h\in\mathbb N$ define

$$T_{c,h}(f)=\{n\in\mathbb N:f(n)=f(n+h)=f(n+2h)=c\}.$$

The lower natural density of $E\subseteq\mathbb N$ is $\underline d(E)=\liminf_{X\to\infty}|E\cap[1,X]|/X$. A Dirichlet character modulo $q$ is a homomorphism from the finite group $(\mathbb Z/q\mathbb Z)^\times$ into the complex unit circle, extended periodically to the integers and set equal to zero on integers not coprime to $q$. The character modulo one is the constant function one. A character is principal if it equals one on every unit. Its order is the least positive exponent making its power principal. Following Granville and Soundararajan [8, §3], we define the pretentious distance between functions $g_1,g_2:\mathbb N\to\mathbb C$ bounded in modulus by one by

$$\mathbb D(g_1,g_2;X)^2=\sum_{\substack{p\le X\\ p\text{ prime}}}\frac{1-\operatorname{Re}(g_1(p)\overline{g_2(p)})}{p}. \tag{1.1}$$

The notation $\mathbb D(g_1,g_2;\infty)$ denotes the monotone limit, which may be infinite.

**Theorem 1.1.** *Let $\ell\in\{3,5\}$ and let $f:\mathbb N\to\mu_\ell$ be completely multiplicative. Then $\underline d(T_{1,1}(f))>0$. If, in addition,*

$$\mathbb D(f,\psi;\infty)=\infty\qquad\textit{for every Dirichlet character }\psi, \tag{1.2}$$

*then $\underline d(T_{c,h}(f))>0$ for every $c\in\mu_\ell$ and every fixed $h\in\mathbb N$.*

The positive density may depend on $f,c,h$. We assert neither a limiting frequency nor an explicit lower bound uniform in $f$. The additional hypothesis in the second assertion cannot be omitted. If $f\equiv1$, then $T_{c,h}(f)=\varnothing$ for every $c\ne1$ and every $h\ge1$.

**Corollary 1.2.** *There is an integer $B_0$ such that every completely multiplicative $f:\mathbb N\to\mu_5$ has $f(n)=f(n+1)=f(n+2)=1$ for some $1\le n\le B_0$. Consequently $\Lambda(5,3)<\infty$.*

*Proof.* Such functions are parametrized by the compact product $\prod_{p\text{ prime}}\mu_5$ of their prime values, each factor having the discrete topology. For each $n$, the condition that the three values at $n,n+1,n+2$ equal one defines an open cylinder, since it depends on finitely many prime values. Theorem 1.1 says these cylinders cover the product. Taking the largest $n$ in a finite subcover gives $B_0$.

Let $p>B_0+2$ be prime and write $\mathbb F_p=\mathbb Z/p\mathbb Z$. If $p\not\equiv1\pmod5$, every nonzero residue is a fifth power, so $1,2,3$ suffice. Otherwise choose a character $\psi$ of order five on the cyclic group $\mathbb F_p^\times$. Its kernel is the subgroup of fifth powers. Define $f(q)=\psi(q\bmod p)$ for primes $q\ne p$, set $f(p)=1$, and extend completely multiplicatively. Then $f(m)=\psi(m\bmod p)$ whenever $p\nmid m$, by factoring $m$ into primes.

The uniform bound supplies $1\le n\le B_0$ with $f(n)=f(n+1)=f(n+2)=1$. Since $n+2\le B_0+2<p$, all three integers are nonzero modulo $p$ and have character value one. Hence all three are fifth-power residues. $\square$

### Proof strategy

At finite pretentious distance from a Dirichlet character, an elementary sieve gives positive lower natural density for consecutive triples of ones. In the divergent case, suppose that triples of a prescribed colour have zero lower natural density. We construct a stationary law, select colour-preserving steps, and average the connected fibres of a rotation factor. This produces four measurable sets of measure at least $1/\ell$ inside a common support $S$, satisfying three vanishing progression integrals.

Proposition 2.2 excludes this configuration. Averaging over successive preimages of suitable subgroups under doubling produces positivity sets whose measures tend to one, while the vanishing conditions keep those measures at most $3/5$. The boundary case $|S|=2/5$ requires the inverse sumset theorem.

Dilation by $h$ takes a consecutive triple of colour $c/f(h)$ to a triple of step $h$ and colour $c$. Compactness then gives the uniform quintic bound as in Corollary 1.2.

The restriction $\ell\in\{3,5\}$ enters in three ways. Oddness implies $\chi(-1)=1$ for any Dirichlet character whose order divides $\ell$, as used in Lemma 3.1. Primality makes each power map $z\mapsto z^b$, $1\le b<\ell$, a bijection on $\mu_\ell$. This is used in the inverse-power arguments of Section 3 and in Lemma 6.1. Finally, $1/\ell\ge1/5$ permits the application of Proposition 2.2.

### Relation to earlier work

Our argument uses Tao’s logarithmic two-point correlation theorem [9], the structure theorem of Tao and Teräväinen [10], and the connected-group sumset inequality and inverse theorem in [11]. We state the precise forms used below. Only the fixed-modulus part of the distance estimate in Klurman, Mangerel and Teräväinen [12] is needed.

Tao and Teräväinen [13, Definitions 1.6–1.7] call a set $A\subseteq\mathbb N$ *weakly stable* if there are sets $B_X\subseteq\mathbb N$ such that for each fixed prime $p$, the indicators $\mathbf 1_A(n)$ and $\mathbf 1_{B_X}(pn)$ agree for all but $o(X)$ of the integers $n\le X$ coprime to $p$. The same $B_X$ must work for all primes. We use Tao and Teräväinen’s notion of uniform distribution in short intervals [13, Definitions 1.6–1.7]. Tao and Teräväinen [13, Theorems 1.8 and 1.9] combine the Kronecker factor (the part of a system generated by eigenfunctions) with sumset estimates. For a weakly stable set $A$ uniformly distributed in short intervals with density at least $1/3$, their results imply that $\{n\in\mathbb N:n,n+1,n+2\in A\}$ has positive lower natural density. In our quintic argument the conditional probability of each colour in (5.2) is $1/5$. If triples of a prescribed colour had zero lower natural density under (1.2), conditioning on divisible starts and retaining colour-preserving steps would give the three simultaneous vanishing conditions excluded by Proposition 2.2.

Multiplicative colour classes need not be weakly stable, even under (1.2). Let $\zeta$ be a primitive cube root of unity, set $f(2)=1$, $f(3)=\zeta$, $f(5)=\zeta^2$, and set $f(p)=\zeta$ at every other prime. Put $A=\{n:f(n)=1\}$. For $m\le X/30$ coprime to $30$,

$$f(15m)=f(m),\qquad f(10m)=\zeta^2f(m),\qquad f(6m)=\zeta f(m).$$

Exactly one of these three integers lies in $A$. Weak stability at the primes $2,3,5$ would require their membership indicators to agree with the common value $\mathbf 1_{B_X}(30m)$, apart from $o(X)$ exceptions. The $\gg X$ eligible values of $m$ give a contradiction. Condition (1.2) follows because, for every character $\psi$ modulo $q$, the primes $p\equiv1\pmod q$ have divergent reciprocal sum and satisfy $f(p)=\zeta\ne1=\psi(p)$, apart from finitely many exceptions.

For $f(n)=\exp(2\pi i\Omega(n)/3)$, where $\Omega(n)$ counts prime factors with multiplicity, Tao and Teräväinen [13, Theorem 1.3] prove that all 27 patterns of length three occur with positive lower natural density. Theorem 1.1 concerns constant triples and allows arbitrary assignments of cube roots of unity to the primes. To our knowledge, the conclusion $\underline d(T_{1,1}(f))>0$ is new in this generality.

Plasma AI [14] and Sufiyanov [15] give the finite-distance result of Lemma 3.1. The twist estimate in Lemma 3.2 appears for $C=1$ in Plasma AI’s Lemma U [14] and for every fixed $C\ge1$ in Cinna Davis’s collection [16]. The reductions in Sections 4–5 have precursors in Sufiyanov’s $p$-adic model [17] and the profinite argument in [16], which records residues modulo every positive integer. Section 7 adapts the two averages near zero in [16].

Plasma AI [14, §7] also gives a conditional argument from a three-point correlation conjecture. Section 8 of the same notes constructs a ternary model illustrating the limitations of correlation and dilation information at odd orders at least seven and excludes a particular arc model at order five. Sufiyanov’s separate Theorem A [17, second note, §1] states a formula for triple frequencies in terms of rotations and averages over units subject to a congruence, with gaps in its derivation identified in the note’s opening review. Sufiyanov also reports the computational lower bound $\Lambda(5,3)\ge3\,669\,607\,237$ [18].

For three or five colours, the constraints in [16, (1)] already imply the four-set configuration excluded by Proposition 2.2 below. To see this, fix one colour and apply the argument leading to [16, (7)] once for each sign. For five colours, [16, (2)] gives $2/5\le|S|\le3/5$ for the common support $S$, with $|S|$ its Haar probability. Our contribution in Proposition 2.2 is to exclude this entire range for arbitrary measurable sets satisfying the constraints for a single colour. We propagate support bounds through successive preimages under doubling and use the inverse sumset theorem at the boundary $|S|=2/5$.

The reduction in [16] starts from the absence of three consecutive ones. For functions at infinite distance from every Dirichlet character, we prove positive lower natural density for consecutive triples of each prescribed colour. If this density were zero, the truncation argument of Tao and Teräväinen [13, proof of Theorem 2.2] would give intervals on which the logarithmic frequency of these triples tends to zero. We then apply the connected-group reduction to the resulting limiting law.

Even under (1.2), $f$ may weakly approximate a Dirichlet character $\chi$, meaning $\mathbb D(f,\chi;X)^2=o(\log\log X)$. The companion note [19] to [16] states a stronger, finite-distance cancellation criterion that also covers the truncated intervals used here. Applied to our colour moments, this criterion would imply invariance under a common rotation of the colours. Our proof uses the published structure theorem of Tao and Teräväinen [10], which describes the colour change under unit dilation. Section 6 then retains steps that preserve the prescribed colour and proves that their indicators converge weakly to $1/\ell$, as needed for the averages in Section 7.

## 2 An obstruction on connected compact groups

Throughout this section $H$ is a compact metrizable connected abelian group, written additively, with Haar probability measure, the unique translation-invariant probability measure. We write $|E|$ for the Haar measure of a measurable set $E\subseteq H$ and identify sets differing on a null set. Let $\mathbb T=\mathbb R/\mathbb Z$. Write $\mathbf 1_X$ for the indicator of $X$. For bounded measurable functions and measurable sets on $H$ define

$$[U,V,W]=\int_{H^2}U(x-y)V(x)W(x+y)\,dx\,dy,\qquad X\oplus Z=\{\mathbf 1_X\ast\mathbf 1_Z>0\},$$

where $(u\ast v)(w)=\int_Hu(t)v(w-t)\,dt$. A set in a bracket denotes its indicator. Convolution of two bounded functions is continuous. For bounded nonnegative $U,V,W$, translation continuity in $L^1(H)$ shows that

$$y\longmapsto\int_HU(x-y)V(x)W(x+y)\,dx$$

is continuous and nonnegative. Since Haar measure assigns positive measure to every nonempty open set, a zero bracket forces this function to vanish for every $y$. In particular,

$$\int_HU(x)V(x)W(x)\,dx=0.$$

Integer multiplication by any nonzero integer is onto on $H$ and preserves Haar probability. Indeed the character group $\widehat H$, consisting of continuous homomorphisms $H\to\mathbb T$, is torsion-free, so the dual multiplication map is injective. The original map is therefore surjective by duality, and its pushforward of Haar probability is translation invariant. For later use, the substitution $t=x-y$ gives

$$[X,Y,Z]=\int_Y(\mathbf 1_X\ast\mathbf 1_Z)(2x)\,dx. \tag{2.1}$$

### 2.1 Sumsets and the obstruction

We use two results of Tao, with numbering from the arXiv version of [11]. For measurable $X,Z\subseteq H$, the truncated convolution inequality [11, Theorem 1.1] gives

$$\int_H\min\{(\mathbf 1_X\ast\mathbf 1_Z)(w),t\}\,dw\ge t\min\{|X|+|Z|-t,1\},\quad 0\le t\le\min\{|X|,|Z|\}. \tag{2.2}$$

Write $X\triangle Z$ for symmetric difference.

**Theorem A** (Tao, measurable-set inverse theorem [11, Theorem 1.5]). *For every $\varepsilon>0$ there exists $\delta_0(\varepsilon)>0$ such that the following holds for $0<\delta\le\delta_0(\varepsilon)$. Suppose that measurable $X,Z\subseteq H$ satisfy*

$$\min\{|X|,|Z|,1-|X|-|Z|\}\ge\varepsilon,\qquad |\{\mathbf 1_X\ast\mathbf 1_Z\ge\delta\}|\le|X|+|Z|+\delta.$$

*Then there are a nonzero continuous character $\gamma:H\to\mathbb T$ and arcs $I,J\subseteq\mathbb T$ with*

$$|X\triangle\gamma^{-1}(I)|\le\varepsilon,\qquad |Z\triangle\gamma^{-1}(J)|\le\varepsilon.$$

For the ordinary sumset $X+Z$, Kneser [20, Sätze 1a and 2] proved the corresponding inequality for inner Haar measure and characterized equality for positive-measure summands with $|X|+|Z|<1$. Here we use the convolution positivity set $X\oplus Z$, which is open and unchanged by null modifications of either summand. We derive the following inequality and equality characterization from Tao’s Theorems 1.1 and 1.5 [11].

**Lemma 2.1** (Connected sumsets). *If $X,Z\subseteq H$ are measurable and have positive measure, then*

$$|X\oplus Z|\ge\min(1,|X|+|Z|). \tag{2.3}$$

*If equality holds and $|X|+|Z|<1$, there are a nonzero continuous character $\gamma:H\to\mathbb T$ and arcs $I,J\subseteq\mathbb T$ such that $X=\gamma^{-1}(I)$ and $Z=\gamma^{-1}(J)$ up to null sets.*

*Proof.* Divide (2.2) by $t>0$ and let $t$ decrease to zero. The integrand after division is bounded by one and tends to $\mathbf 1_{X\oplus Z}$, giving (2.3).

Now suppose $|X\oplus Z|=|X|+|Z|<1$. Fix

$$0<\varepsilon<\min\{|X|,|Z|,1-|X|-|Z|\}$$

and choose $\delta=\delta(\varepsilon)>0$ sufficiently small for Theorem A. Since $\{\mathbf 1_X\ast\mathbf 1_Z\ge\delta\}\subseteq X\oplus Z$, this set has measure at most $|X|+|Z|$, verifying the remaining hypothesis. Consequently $X,Z$ are each within $\varepsilon$ in symmetric-difference measure of inverse images of arcs under a common nonzero character.

Let $\varepsilon$ tend to zero along a sequence. For $u\in L^2(H)$ and $\gamma\in\widehat H$, its Fourier coefficient is $\widehat u(\gamma)=\int_Hu(x)e^{-2\pi i\gamma(x)}\,dx$. For an arc of length $a$, the modulus of its first Fourier coefficient is $\sin(\pi a)/\pi$. Every nonzero character of $H$ is onto, since its image is a nontrivial compact connected subgroup of $\mathbb T$. It pushes Haar probability to Haar probability. Thus the approximating arcs for $X$ have lengths tending to $|X|$, and the modulus of the coefficient of $\mathbf 1_X$ at the corresponding character differs from that of the approximant by at most $\varepsilon$. It tends to $\sin(\pi|X|)/\pi>0$. By Parseval’s identity only finitely many characters can have coefficients at least half this large in modulus. Pass to a subsequence with a fixed character and convergent centres and lengths for both arcs. The inverse images converge in measure to those of the limiting arcs, proving the claim. $\square$

**Proposition 2.2.** *There do not exist measurable sets $A,B,C,D\subseteq S\subseteq H$ with*

$$|A|,|B|,|C|,|D|\ge\tfrac15,\qquad [A,S,B]=[S,A,C]=[S,B,D]=0. \tag{2.4}$$

Disjointness gives $|S|\ge2/5$. After initialization, the argument propagates an upper bound of $3/5$ on the projected support through successive preimages under doubling. Meanwhile, these subgroup averages force the support to approach full measure. For $|S|>2/5$, the inequality $3/5<|S|+1/5$ supplies the needed slack. At equality, the inverse theorem supplies additional structure, reducing the obstruction to an impossible arc configuration.

### 2.2 Projection onto subgroup cosets

For a closed subgroup $L\le H$, define

$$P_Lu(x)=\int_Lu(x+h)\,dh,\qquad X_L=\{P_L\mathbf 1_X>0\},\qquad L^{[2]}=\{h\in H:2h\in L\}.$$

The measure on $L$ is its own Haar probability, even if $L$ is null in $H$. The operator $P_L$ is conditional expectation onto functions constant on cosets of $L$. In particular $X\subseteq X_L$ almost everywhere. Use Borel representatives when taking subgroup averages.

**Lemma 2.3** (Subgroup projection). *Suppose $[X,Y,Z]=0$, and put $M=L^{[2]}$. For $0<t<1$ let $E_t=\{P_L\mathbf 1_X>t\}$ and $G_{1-t}=\{P_L\mathbf 1_Z>1-t\}$. Then*

$$|Y_M|+|E_t\oplus G_{1-t}|\le1. \tag{2.5}$$

*The same conclusion, with $E_t,G_{1-t}$ replaced by $E,G$, holds for $L$-invariant measurable endpoint sets $E,G$ satisfying*

$$P_L\mathbf 1_X(x)+P_L\mathbf 1_Z(z)>1\qquad\textit{for every }x\in E,\ z\in G.$$

*In particular one may take $E=\{P_L\mathbf 1_X=1\}$ and $G=Z_L$. In each case $[E,Y,G]=0$. If $|Y|>0$, $\tau=|X|+|Z|$, and*

$$|X_L|<\tau,\qquad |Z_L|<\tau, \tag{2.6}$$

*then $\tau<1$ and*

$$|Y_M|\le1-\tau. \tag{2.7}$$

*Proof.* For each $x,w$, the sets of $h\in L$ for which $x+h\in X$ and $w-x-h\in Z$ have measures $P_L\mathbf 1_X(x)$ and $P_L\mathbf 1_Z(w-x)$. Their intersection has measure at least the positive part of the sum minus one. Integrating in $x$ and using translation invariance gives, with $y_+=\max(y,0)$,

$$(\mathbf 1_X\ast\mathbf 1_Z)(w)\ge\int_H\bigl(P_L\mathbf 1_X(x)+P_L\mathbf 1_Z(w-x)-1\bigr)_+\,dx.$$

If $w\in E\oplus G$, the integrand is positive on the positive-measure set where $x\in E$ and $w-x\in G$. Thus $E\oplus G\subseteq X\oplus Z$. The inverse image of $E\oplus G$ under doubling is $M$-invariant. By (2.1) it misses $Y$ almost everywhere, and hence misses $Y_M$. Doubling preserves Haar measure, which proves (2.5). This also proves $[E,Y,G]=0$.

The layer-cake identity gives

$$\int_0^1\bigl(|E_t|+|G_{1-t}|\bigr)\,dt=\tau.$$

At some level the sum is at least $\tau$. Both sets then have positive measure by (2.6). Lemma 2.1 and (2.5) show that a sum at least one is impossible because $|Y_M|\ge|Y|>0$, and otherwise give (2.7). $\square$

### 2.3 Propagation under doubling

Assume henceforth in this section that (2.4) holds with $A,B,C,D\subseteq S$. The test $y=0$ gives $A\cap B=A\cap C=B\cap D=\varnothing$ up to null sets. Write $m=|S|$, so $m\ge2/5$. If $m=2/5$, the disjoint union $A\sqcup B$ fills $S$, and $C,D$ must fill the complements in $S$ of $A,B$, respectively. Thus

$$S=A\sqcup B,\qquad C=B,\qquad D=A,\qquad |A|=|B|=1/5. \tag{2.8}$$

**Lemma 2.4** (Propagation above the boundary). *Let $m>2/5$ and $M=L^{[2]}$. If*

$$|S_L|<m+1/5,\qquad |A_L|,|B_L|<2/5, \tag{2.9}$$

*then $|S_M|\le3/5$ and (2.9) holds with $M$ in place of $L$.*

*Proof.* Apply Lemma 2.3 with $(X,Y,Z)=(A,S,B)$ and $\tau=|A|+|B|\ge2/5$. Both endpoint supports have measure strictly less than $\tau$. Hence $|S_M|\le1-\tau\le3/5<m+1/5$.

For $(X,Y,Z)=(S,A,C)$ and $\tau=m+|C|$, both endpoint supports are contained in $S_L$ and $|S_L|<m+1/5\le\tau$. Thus $|A_M|\le1-m-|C|<2/5$. For $(S,B,D)$ use $\tau=m+|D|$ and $D_L\subseteq S_L$ to obtain $|B_M|\le1-m-|D|<2/5$. $\square$

**Lemma 2.5** (Propagation at the boundary). *Let $m=2/5$ and $M=L^{[2]}$. If*

$$|S_L|\le3/5,\qquad |A_L|,|B_L|<2/5. \tag{2.10}$$

*then (2.10) holds with $M$ in place of $L$.*

*Proof.* For $(X,Y,Z)=(A,S,B)$ and $\tau=2/5$, Lemma 2.3 still gives $|S_M|\le3/5$. For $(S,A,B)$ the value of $\tau$ is $3/5$, and $|S_L|$ may equal $\tau$. We use the level sets in (2.5) directly.

Suppose, for a contradiction, that $|A_M|\ge2/5$. Write $\rho_X=P_L\mathbf 1_X$ for $X=S,A,B$. By (2.8), $\rho_S=\rho_A+\rho_B$ almost everywhere and $[S,A,B]=0$. For every $0<t<1$,

$$|\{\rho_S>t\}|+|\{\rho_B>1-t\}|\le3/5.$$

Indeed, if both sets have positive measure, (2.5) bounds the measure of their convolution positivity set by $1-|A_M|\le3/5$, and Lemma 2.1 gives the claim. If one is null, use (2.10) for the other. The integral of the left side in $t$ equals $|S|+|B|=3/5$, so equality holds for almost every $t$. Let $t$ increase to one along equality levels. We obtain

$$R=\{\rho_S=1\},\qquad |R|+|B_L|=3/5,\qquad |R|>1/5.$$

For the same $(S,A,B)$ take $E=R$, $G=B_L$ in Lemma 2.3. The projected densities sum to more than one at every such pair, giving

$$|R\oplus B_L|\le1-|A_M|\le3/5,\qquad [R,A,B_L]=0.$$

The lower bound in Lemma 2.1 is exactly $3/5$. Equality therefore gives $R=\gamma^{-1}(I)$ and $B_L=\gamma^{-1}(J)$ for two arcs under one nonzero character, up to null sets.

Since $R$ is $L$-invariant,

$$|R\setminus S|=\int_R(1-\mathbf 1_S)\,dx=\int_R(1-P_L\mathbf 1_S)\,dx=0.$$

The diagonal test in $[R,A,B_L]=0$ shows that $A\cap R\cap B_L$ is null. Thus $R\cap B_L$ lies in $B$ almost everywhere, while $R\setminus B_L$ lies in $A$ since $B\subseteq B_L$ almost everywhere. Both portions have positive measure because $|R|>|A|=|B|$.

Consequently both $I\setminus J$ and $I\cap J$ have positive measure. Some endpoint $c$ of $J$ lies inside $I$, separating the two portions. Choose $\eta>0$ small enough and orient a real lift of the coordinate so that

$$(c-\eta,c)\subset I\setminus J,\qquad (c,c+\eta)\subset I\cap J.$$

For circle coordinates

$$x\in(c-\eta/4,c+\eta/4),\qquad y\in(\eta/4,3\eta/4), \tag{2.11}$$

we have $x-y\in I\setminus J$, $x\in I$ and $x+y\in I\cap J$ (Figure 1, left). This open rectangle has positive measure. Pulling it back under $\gamma$ in both variables gives $[A,S,B]>0$, since the two coordinates are independent Haar variables and the exceptional null sets contribute zero. This contradiction proves $|A_M|<2/5$. Interchanging $A,B$, using $(X,Y,Z)=(S,B,A)$ and reversing the progression in $[A,S,B]$, gives $|B_M|<2/5$ as well. $\square$

[[figure: two panels; (a) “Crossing an endpoint of $J$”: a line segment with ticks at $c-\eta$, $c$ and $c+\eta$; the part left of $c$ is thin and labelled $I\setminus J$, the part right of $c$ is thick and labelled $I\cap J$; dots mark $x-y$ in the left part and $x$, $x+y$ in the right part; (b) “Doubling the distance”: three thick horizontal bars labelled $I+J$, $2I$ and $J+J$, each with a tick at its centre; a bracket labelled $\delta$ joins the centres of $2I$ and $I+J$, and a shorter bracket labelled $\|2\delta\|_{\mathbb T}$ joins the centres of $J+J$ and $2I$; below is printed $\delta=9/20$, $\|2\delta\|_{\mathbb T}=1/10$]]

Figure 1: Two circle arguments at $|S|=2/5$. On the left, the outer points lie on opposite sides of $c$ in the same arc $I$. On the right, for arcs $I,J$ of length $1/5$, the centres of $I+J$ and $2I$ can be far apart while those of $J+J$ and $2I$ are close. In the right panel, the ticks mark centres represented modulo one, and the brackets indicate circular distances.

### 2.4 Starting and iterating the bounds

Choose increasing finitely generated subgroups $\Gamma_j$ exhausting the countable group $\widehat H$, and put $L_j=\Gamma_j^\perp$, $M_j=L_j^{[2]}$. Here $\Gamma^\perp$ is the subgroup on which every character in $\Gamma$ vanishes. For a subgroup $L$, its annihilator in $\widehat H$ consists of the characters vanishing on $L$. Averaging over $L_j$ retains precisely the Fourier coefficients indexed by $\Gamma_j$, the annihilator of $L_j$.

Finite generation ensures that $\bigcap_{k\ge1}2^k\Gamma_j=\{0\}$, so the later iterated averages converge to the constant mean. Starting directly with $L=\{0\}$ would not suffice in general: when $\widehat H=\mathbb Z[1/2]$, doubling is an automorphism of $H$, and every successive preimage of $\{0\}$ remains $\{0\}$.

**Lemma 2.6** (Initialization). *For all sufficiently large $j$, the subgroup $M_j$ satisfies (2.9) if $m>2/5$ and (2.10) if $m=2/5$.*

*Proof.* By Parseval’s identity, $P_{L_j}u\to u$ in $L^2(H)$ for every $u\in L^2(H)$. For each of the triples

$$(X,Y,Z)=(A,S,B),\quad (S,A,C),\quad (S,B,D)$$

in (2.4), use Lemma 2.3 with $L=L_j$ and $t=1/2$. The indicators

$$\mathbf 1_{\{P_{L_j}\mathbf 1_X>1/2\}},\qquad \mathbf 1_{\{P_{L_j}\mathbf 1_Z>1/2\}}$$

converge in $L^1$ to $\mathbf 1_X,\mathbf 1_Z$, respectively. Indeed a mismatch requires a pointwise error of at least $1/2$ in the corresponding average. Their convolutions converge uniformly, with error at most the sum of the two $L^1$ errors. Thus wherever $\mathbf 1_X\ast\mathbf 1_Z$ is positive, the convolutions are eventually positive. Fatou’s lemma for the indicators of these positivity sets and (2.5) give

$$\limsup_{j\to\infty}|Y_{M_j}|\le1-|X\oplus Z|. \tag{2.12}$$

For $m>2/5$, Lemma 2.1 yields, in the same order,

$$\begin{aligned}
\limsup_j|S_{M_j}|&\le3/5<m+1/5,\\
\limsup_j|A_{M_j}|&\le\max(0,1-m-|C|)<2/5,\\
\limsup_j|B_{M_j}|&\le\max(0,1-m-|D|)<2/5.
\end{aligned}$$

Thus one sufficiently large $j$ satisfies all three required bounds, as does every larger index.

At $m=2/5$ we need the strict inequalities

$$|A\oplus B|>2/5,\qquad |S\oplus A|>3/5,\qquad |S\oplus B|>3/5. \tag{2.13}$$

The corresponding non-strict bounds follow from Lemma 2.1. If $|A\oplus B|=2/5$, that lemma gives $A,B$ as inverse images of arcs $I,J$ of length $1/5$ under a common character. In circle coordinates write $2I=\{2x:x\in I\}$, and let $\delta\in[0,1/2]$ be the circular distance between the centres of $I,J$. Both $[A,A,B]=0$ and $[B,A,B]=0$ follow from $[S,A,B]=0$ by (2.8).

The convolution of two arc indicators is positive throughout the interior of their sum arc. Thus by (2.1) the first zero requires $I+J$ and $2I$ to have disjoint interiors. Their lengths are $2/5$ and their centre distance is $\delta$, so $\delta\ge2/5$. The second zero requires $J+J$ and $2I$ to have disjoint interiors as well. Write $\|x\|_{\mathbb T}$ for distance to the nearest integer. The latter two centres are only $\|2\delta\|_{\mathbb T}=1-2\delta\le1/5$ apart, impossible for arcs of length $2/5$ (Figure 1, right).

If $|S\oplus B|=3/5$, the same lemma represents $S,B$ by arcs $I,J$ under a common character. The portions $I\setminus J$ and $I\cap J$ represent $A$ and $B$ and both have measure $1/5$. At an interior endpoint of $J$ in $I$, the rectangle (2.11) gives $[A,S,B]>0$. For $|S\oplus A|=3/5$ interchange $A$ and $B$, using $[B,S,A]=[A,S,B]$. This proves (2.13). Applying (2.12) with $(A,S,B),(S,A,B),(S,B,A)$ now gives (2.10) at $M_j$ for all sufficiently large $j$. $\square$

*Proof of Proposition 2.2.* Fix $j$ sufficiently large for Lemma 2.6. Starting at $M_j$, take successive preimages under doubling to obtain

$$L^{(k)}=\{h:2^kh\in L_j\}=(2^k\Gamma_j)^\perp,\qquad k\ge1.$$

Lemmas 2.4 and 2.5 give $|S_{L^{(k)}}|\le3/5$ for every $k\ge2$ in the respective cases. Since $\Gamma_j$ is finitely generated and torsion-free, it is free of finite rank. Hence $\bigcap_{k\ge1}2^k\Gamma_j=\{0\}$. Only the constant coefficient survives all these Fourier projections, so Parseval’s identity gives $P_{L^{(k)}}\mathbf 1_S\to m$ in $L^2(H)$. In particular,

$$m^2(1-|S_{L^{(k)}}|)\le\|P_{L^{(k)}}\mathbf 1_S-m\|_2^2\longrightarrow0.$$

Since $m>0$, this contradicts the upper bound $3/5$. $\square$

## 3 Arithmetic preparation

Fix $\ell\in\{3,5\}$ and a completely multiplicative $f:\mathbb N\to\mu_\ell$. We say that a function $g$ *weakly approximates* a fixed Dirichlet character $\chi$ if

$$\mathbb D(g,\chi;X)^2=o(\log\log X).$$

This is called weak pretence in [10]. For $\chi$ modulo $Q$,

$$\mathbb D(f,\chi;X)^2=\sum_{\substack{p\le X\\ p\nmid Q}}\frac{1-\operatorname{Re}(f(p)\overline{\chi(p)})}{p}+\sum_{\substack{p\le X\\ p\mid Q}}\frac1p.$$

The last sum is at most $\sum_{p\mid Q}1/p$ independently of $X$. The elementary inequality $1-\operatorname{Re}(z^b)\le b^2(1-\operatorname{Re}z)$ for $|z|=1$ follows by squaring $|1-z^b|\le b|1-z|$. It gives

$$\mathbb D(f^b,\chi^b;X)^2\le b^2\mathbb D(f,\chi;X)^2,\qquad b\in\mathbb N. \tag{3.1}$$

At primes dividing $Q$ both squared distances contribute $1/p$, so the inequality holds there as well. The same argument applies to any unit-valued function in place of $f$ and to a character multiplied by a unit-valued function.

If $f$ weakly approximates $\chi$, then $\chi^\ell$ is principal. Otherwise the prime number theorem in arithmetic progressions gives $\mathbb D(1,\chi^\ell;X)^2=\log\log X+O_\chi(1)$, contradicting (3.1) with $b=\ell$. In particular $\chi(-1)=1$, since its order divides both $2$ and $\ell$.

The bounded-distance case of Plasma AI’s Theorem W [14, §4] and Sufiyanov’s Theorem 2 [15] each give the following conclusion for every odd $\ell\ge3$. As in Sufiyanov’s proof, we use a union bound to estimate how often three linear forms avoid all exceptional primes.

**Lemma 3.1** (Finite distance). *If $\mathbb D(f,\chi;\infty)<\infty$ for some Dirichlet character $\chi$ modulo $Q$, then $\underline d(T_{1,1}(f))>0$.*

*Proof.* Finite distance implies that $f$ weakly approximates $\chi$. By the preceding observation, $\chi^\ell$ is principal, so $\chi$ has order dividing $\ell$. Put

$$\mathcal P_{\mathrm{exc}}=\{p\text{ prime}:p\nmid Q,\ f(p)\ne\chi(p)\}.$$

Every disagreement costs at least $\kappa_\ell/p$ in the squared distance, where $\kappa_\ell=1-\cos(2\pi/\ell)>0$. Thus $\sum_{p\in\mathcal P_{\mathrm{exc}}}1/p<\infty$. Choose a finite prime set $J$ containing all prime divisors of $Q$ such that $\sigma=\sum_{p\in\mathcal P_{\mathrm{exc}}\setminus J}1/p<1/3$. Let $D_0=Q\prod_{p\in J}p$ and choose a fixed integer $t\ge2$ divisible by $D_0$. For $n\ge1$ set $m=1+D_0n$. The three forms

$$m,\qquad t^\ell m-1,\qquad t^\ell m+1$$

are coprime to every prime of $J$. A prime $p\in\mathcal P_{\mathrm{exc}}\setminus J$ excludes at most three residue classes of $n$, since $p\nmid D_0$. If $p\mid t$, the last two forms are constant $-1,1$ modulo $p$ and exclude no classes.

For $n\le N$ all three forms are at most $KN$, where $K=t^\ell(1+D_0)+1$. Writing $\pi(x)$ for the number of primes up to $x$, the number of excluded $n$ is at most

$$\sum_{\substack{p\le KN\\ p\in\mathcal P_{\mathrm{exc}}\setminus J}}3(N/p+1)\le3\sigma N+3\pi(KN)=3\sigma N+o(N).$$

Thus at least $(1-3\sigma)N-o(N)$ values of $n$ survive.

On these forms $f$ equals $\chi$, and their residues modulo $Q$ are $1,-1,1$. Since $\chi(-1)=1$ and $f(t^\ell)=1$, the consecutive integers $t^\ell m-1,t^\ell m,t^\ell m+1$ all have value one. Their starts form an affine image of the surviving $n$, with slope $t^\ell D_0$. Consequently

$$\underline d(T_{1,1}(f))\ge\frac{1-3\sigma}{t^\ell D_0}>0.$$

$\square$

Assume henceforth (1.2). Every nontrivial power $g=f^b$, $1\le b<\ell$, also satisfies it. Indeed, choose $b'\ge1$ with $bb'\equiv1\pmod\ell$. If $g$ had finite distance from $\psi$, (3.1) would put $g^{b'}=f$ at finite distance from $\psi^{b'}$.

Plasma AI [14, §7, Lemma U] proved the case $C=1$ of the following lemma. The note in Davis’s collection [16] cites Lemma U and gives the argument for $|t|\le CX$ for every fixed $C\ge1$. For fixed $C\ge1$, apply Lemma U to $f^b$ at $CX$. The additional primes contribute at most $2\sum_{X<p\le CX}1/p=O_C(1)$ to the squared distance, uniformly in $t$. We give a direct proof using [12, Lemma 6.1].

**Lemma 3.2** (Removing twists of height at most $CX$). *For $1\le b<\ell$, every fixed Dirichlet character $\psi$ and every fixed $C\ge1$,*

$$\inf_{|t|\le CX}\mathbb D(f^b,\psi(n)n^{it};X)\longrightarrow\infty. \tag{3.2}$$

*Proof.* Suppose, for a contradiction, that there exist $X_j\to\infty$, real numbers $t_j$ with $|t_j|\le CX_j$, and a fixed $M<\infty$ such that

$$\mathbb D(f^b,\psi(n)n^{it_j};X_j)\le M.$$

Below we work along this sequence, writing $X=X_j$ and $t=t_j$. Let $q$ be the modulus of $\psi$ and put $L=\ell\varphi(q)$, where $\varphi(q)$ is the number of units modulo $q$. Away from primes dividing $q$, both $(f^b)^L$ and $\psi^L$ equal one. Thus (3.1) applied with exponent $L$ gives, for $t_\ast=Lt$,

$$\mathbb D(1,n^{it_\ast};X)^2\le L^2M^2+2\sum_{p\mid q}1/p=O(1).$$

Klurman, Mangerel and Teräväinen [12, Lemma 6.1] (Lemma 5.1 in the arXiv version), with the principal character modulo one and parameter $A=2$, give

$$\inf_{1\le|t_\ast|\le X^2}\mathbb D(1,n^{it_\ast};X)^2\ge\Bigl(\tfrac14-o(1)\Bigr)\log\log X. \tag{3.3}$$

Since $|t_\ast|\le LCX\le X^2$ eventually, we must have $|t_\ast|<1$ for all sufficiently large $j$.

For completeness, the small-height estimate can be obtained directly. Let $\zeta(w)=\sum_{n\ge1}n^{-w}$ for $\operatorname{Re}w>1$ be the Riemann zeta function, and set $s=1+1/\log X$. Its Euler product, with higher prime powers absorbed in $O(1)$, gives, uniformly for $|t_\ast|\le1$,

$$\mathbb D(1,n^{it_\ast};X)^2=\log\zeta(s)-\log|\zeta(s+it_\ast)|+O(1)\ge\log(1+|t_\ast|\log X)-O(1).$$

Replacing $p^{-1}$ by $p^{-s}$ below $X$ and adding the tail above $X$ costs $O(1)$ by $\pi(x)\ll x/\log x$ and partial summation. The last inequality uses $\zeta(s)\asymp\log X$ and the pole bound $|\zeta(s+it_\ast)|\ll|s-1+it_\ast|^{-1}$ in this fixed region. It follows that $|t|\log X=O(1)$.

Finally,

$$\mathbb D(n^{it},1;X)^2\le\tfrac12t^2\sum_{p\le X}\frac{(\log p)^2}{p}=O(1).$$

Here $\sum_{p\le X}(\log p)^2/p\ll(\log X)^2$ by partial summation. By the product form of the triangle inequality [8, Lemma 3.1],

$$\mathbb D(f^b,\psi;X)\le\mathbb D(f^b,\psi(n)n^{it};X)+\mathbb D(1,n^{-it};X).$$

This applies also at primes dividing $q$, and the last term equals $\mathbb D(n^{it},1;X)$. Thus $\mathbb D(f^b,\psi;X)$ is bounded along an unbounded sequence. Monotonicity gives finite distance at infinity, a contradiction. $\square$

Choose a character $\chi$ modulo $Q$ as follows. If $f$ weakly approximates a fixed character, choose one such character. Otherwise let $Q=1$ and $\chi=1$. In the second case no nontrivial power of $f$ weakly approximates a character, by the same inverse-power argument. In both cases

$$\chi^\ell\text{ is principal},\qquad \mathcal P_{\mathrm{exc}}=\{p\text{ prime}:p\nmid Q,\ f(p)\ne\chi(p)\},\qquad \sum_{p\in\mathcal P_{\mathrm{exc}}}\frac1p=\infty. \tag{3.4}$$

Indeed a finite sum would give finite distance to this $\chi$, contrary to (1.2).

## 4 A logarithmic law from sparse prefixes

Let $\ell\in\{3,5\}$ and suppose $f:\mathbb N\to\mu_\ell$ is completely multiplicative and satisfies (1.2). Use the character $\chi$ modulo $Q$ chosen in Section 3. Fix $c\in\mu_\ell$ and suppose, for a contradiction, that $\underline d(T_{c,1}(f))=0$.

### 4.1 Truncation and the invariant law

Following the truncation argument of Tao and Teräväinen [13, proof of Theorem 2.2], choose increasing integers $X_i\to\infty$ such that $N_i=|T_{c,1}(f)\cap[1,X_i]|=o(X_i)$. Put

$$Y_i=\left\lceil\sqrt{X_i(N_i+1)}\right\rceil,\qquad I_i=[Y_i,X_i]\cap\mathbb N,\qquad H_i=\sum_{n\in I_i}\frac1n.$$

The sparsity assumption concerns the prefixes $[1,X_i]$, for which $N_i=o(X_i)$. The logarithmic averages below are taken over the truncated intervals $I_i$. We have $Y_i/X_i\to0$, $H_i=\log(X_i/Y_i)+O(1/Y_i)\to\infty$ and

$$\sum_{n\in I_i\cap T_{c,1}(f)}\frac1n\le N_i/Y_i\le\sqrt{N_i/X_i}\longrightarrow0.\tag{4.1}$$

Positive logarithmic density is compatible with zero lower natural density, so logarithmic averages over the full prefixes would not suffice. The cutoff $Y_i$ bounds each remaining weight by $1/Y_i$, allowing the sparse count $N_i$ to give the vanishing bound in (4.1).

Let $\widehat{\mathbb Z}=\prod_p\mathbb Z_p$ be the profinite integers, where $\mathbb Z_p=\varprojlim_j\mathbb Z/p^j\mathbb Z$ is the ring of $p$-adic integers. An element of $\widehat{\mathbb Z}$ records compatible residues modulo all positive integers. Its group of units is $\widehat{\mathbb Z}^\times=\prod_p\mathbb Z_p^\times$, and $r\widehat{\mathbb Z}$ is the subgroup of elements divisible by $r\in\mathbb N$. Sample $n\in I_i$ with probability $1/(nH_i)$ and consider

$$(x,Z)=((f(n+j))_{j\in\mathbb Z},n)\in\mu_\ell^{\mathbb Z}\times\widehat{\mathbb Z}.$$

We call $Z$ the clock. Values at nonpositive arguments are assigned arbitrarily and do not affect fixed-coordinate limits since $Y_i\to\infty$. Compactness gives a subsequential weak probability limit $\nu$. For $T(x,Z)=((x_{j+1})_{j\in\mathbb Z},Z+1)$, the law $\nu$ is $T$-invariant. Indeed a fixed translation of the interval changes the unnormalized sum of a bounded test function by $O(1/Y_i)$ from the endpoints and $O(\sum_{n\ge Y_i}n^{-2})$ from the change of weights.

Frantzikinakis and Host [21] study Furstenberg systems obtained from logarithmic averages of translates of multiplicative functions over initial intervals. Here we average over the truncated intervals $I_i$ and also record $n$ modulo every positive integer. We retain this subsequence throughout. All interval limits below are taken before any limits in subsequently introduced parameters.

### 4.2 Two correlation theorems

Here a multiplicative function $g:\mathbb N\to\mathbb C$ satisfies $g(ab)=g(a)g(b)$ whenever $a,b$ are coprime. We use two published correlation statements on these same intervals.

**Theorem B** (Tao, two distinct shifts). *Let $g_1,g_2:\mathbb N\to\mathbb C$ be multiplicative and bounded in modulus by one. Suppose that for every fixed Dirichlet character $\psi$ and every fixed $C\ge1$,*

$$\inf_{|t|\le CX}\mathbb D(g_1,\psi(n)n^{it};X)\longrightarrow\infty.$$

*For distinct fixed nonnegative integers $h_1,h_2$ and any function $1\le\omega(X)\le X$ tending to infinity,*

$$\sum_{X/\omega(X)<n\le X}\frac{g_1(n+h_1)g_2(n+h_2)}n=o(\log\omega(X)).$$

Theorem B is the shift case of [9, Corollary 5, p. 6] (Corollary 1.5 in the arXiv version). Take $g_1=f^b$, $g_2=\overline{f^b}$ for $1\le b<\ell$, and $h_1=0$, $h_2=h>0$. Lemma 3.2 verifies the hypothesis. Use $\omega(X_i)=X_i/Y_i$ and $\omega(X)=X$ off that subsequence. Omitting the lower endpoint costs at most $1/Y_i$. Dividing by $H_i$ and using stationarity and conjugation for negative $h$ gives

$$\int x_0^b\overline{x_h^b}\,d\nu=0\quad(1\le b<\ell,\ h\in\mathbb Z\setminus\{0\}).\tag{4.2}$$

A generalized limit is a norm-one linear functional on bounded sequences extending the usual limit. Write $\operatorname{glim}$ for any such functional. We use the following form of [10, Theorem 1.2(i)–(iii) in the arXiv version].

**Theorem C** (Tao and Teräväinen, structure of correlations). *Let $k\ge0$, let $g_0,\ldots,g_k$ be multiplicative functions bounded in modulus by one and let $h_0,\ldots,h_k$ be fixed nonnegative integers. For $1\le\omega_i\le X_i$, $\omega_i\to\infty$, put $J_i=[X_i/\omega_i,X_i]\cap\mathbb N$ and define, for $r\in\mathbb N$,*

$$R_\infty(r)=\operatorname{glim}_{i\to\infty}\frac{\displaystyle\sum_{n\in J_i}\frac1n\prod_{j=0}^kg_j(n+rh_j)}{\displaystyle\sum_{n\in J_i}1/n}.$$

*Then $R_\infty$ is a uniform limit of periodic functions of $r$. If $G=\prod_{j=0}^kg_j$ weakly approximates no Dirichlet character, $R_\infty$ is identically zero. If $G$ weakly approximates a Dirichlet character $\eta$, then for each $\varepsilon>0$ one can choose a periodic $R$ with $\sup_{r\ge1}|R(r)-R_\infty(r)|\le\varepsilon$ such that*

$$R(rv)=R(r)\eta(v)\quad\textit{for all }r,v\in\mathbb N\textit{ with }\gcd(v,m_Rm_\eta)=1,\tag{4.3}$$

*where $m_R,m_\eta$ are periods of $R,\eta$, respectively.*

Here $\omega_i=X_i/Y_i$, so $J_i=I_i$. The normalizations by $\log\omega_i$ and by $H_i$ have the same limit. Every fixed product of shifted powers of $f$ has a limit on our subsequence, because it depends on finitely many coordinates. Any generalized limit gives that same value.

### 4.3 Changing the colour under dilation

For $c'\in\mu_\ell$ and a positive integer $s$ define $M_{c'}(s)=\nu\{x_0=x_s=x_{2s}=c'\}$. Equation (4.1) gives $M_c(1)=0$. Expanding each colour indicator by $\mathbf 1_{\{x=c'\}}=\ell^{-1}\sum_{b=0}^{\ell-1}(x/c')^b$ for $x\in\mu_\ell$ gives

$$M_{c'}(s)=\frac1{\ell^3}\sum_{b_0,b_1,b_2=0}^{\ell-1}(c')^{-(b_0+b_1+b_2)}\int x_0^{b_0}x_s^{b_1}x_{2s}^{b_2}\,d\nu.\tag{4.4}$$

Apply Theorem C with shifts $0,1,2$, dilation $s$ and functions $f^{b_0},f^{b_1},f^{b_2}$. Their product is $f^{b_0+b_1+b_2}$. If $f$ weakly approximates $\chi$, this product weakly approximates $\chi^{b_0+b_1+b_2}$ by (3.1), using the constant character one when all exponents vanish. Otherwise all terms with $b_0+b_1+b_2\not\equiv0\pmod\ell$ vanish by Section 3 and Theorem C. The other products equal one and we have chosen $\chi=1$.

For $v\in\widehat{\mathbb Z}^\times$ define $\chi(v)$ by its unit residue modulo $Q$. Every $M_{c'}$ extends continuously from the positive integers to $\widehat{\mathbb Z}$, and

$$M_{c'}(v)=M_{c'/\chi(v)}(1),\qquad v\in\widehat{\mathbb Z}^\times.\tag{4.5}$$

Indeed, extend each periodic approximant by reduction modulo its period. Density of the positive integers in $\widehat{\mathbb Z}$ preserves the uniform norm, so the extensions converge uniformly. For a period $m$, represent $v$ by a positive integer in its residue class modulo $mQ$. It is coprime to both $m$ and $Q$. Equation (4.3) at $r=1$ therefore multiplies the corresponding integral in (4.4) by $\chi(v)^{b_0+b_1+b_2}$ in passing from $1$ to $v$. Combining this with the power of $c'$ gives (4.5). At zero we use only the continuous extension of the positive-step probabilities.

Complete multiplicativity supplies a second identity. For fixed $r,s\in\mathbb N$,

$$\nu\{Z\in r\widehat{\mathbb Z},\ x_0=x_{rs}=x_{2rs}=c\}=\frac1rM_{c/f(r)}(s).\tag{4.6}$$

Indeed substitute $n=rn'$ in the harmonic sum. The weight contributes $1/r$, and all three values acquire the common factor $f(r)$. The new interval $[Y_i/r,X_i/r]\cap\mathbb N$ differs from $I_i$ by harmonic mass $O_r(1)$, negligible compared with $H_i$. This proves the identity for the full law $\nu$. We make no assumption of invariance under division for its ergodic components.

The identity holds for every colour $c$. Since $c\mapsto c/f(r)$ permutes $\mu_\ell$, summing over $c$ gives the analogue of [16, (3)] for our truncated intervals. Sufiyanov [17, first note, (1.1)] obtains a related identity under the dilation axioms of his $p$-adic model.

## 5 Connected fibres and permitted steps

Keep (1.2) and the law $\nu$ of Section 4, with $M_c(1)=0$. We next turn the full-law identity (4.6) into nonnegative zero integrals on individual components. This requires averaging in the step after the interval limit has been taken. We give the projection argument explicitly to keep track of the divisibility restriction at the first site.

The colour $c$ and the logarithmic law $\nu$ remain fixed throughout. For each permitted step, we first let the length of an integer progression of steps tend to infinity, then shrink its profinite residue class to the prescribed step. This gives vanishing integrals on almost every ergodic component. Section 6 specifies a countable family of retained steps; we then choose one component on which all these conclusions hold simultaneously. In Section 7, the first average samples the clock position $Z_j$ near zero while the independent difference $\delta$ has Haar law on the whole clock group, producing a support $S$. The second average samples $\delta$ near zero and produces four limiting functions supported in that same $S$.

### 5.1 The rotation factor

An invariant probability measure is ergodic if each invariant measurable set has measure zero or one. By the ergodic decomposition theorem [22, Theorem 6.2], there is a probability measure $\lambda$ on the space of ergodic $T$-invariant probability measures such that

$$\nu=\int\nu_*\,d\lambda(\nu_*).$$

On each component the clock $Z$ has Haar law on $\widehat{\mathbb Z}$. Invariance under addition by one implies invariance under its dense integer orbit and hence under every translation.

For an invertible measure-preserving transformation $T$, an eigenfunction of phase $\theta\in\mathbb T$ is a nonzero $g\in L^2$ with $g\circ T=e^{2\pi i\theta}g$. On an ergodic component its modulus is constant by invariance, and two eigenfunctions of the same phase have invariant ratio, so each eigenspace is one-dimensional. The *Kronecker factor* $\mathcal K$ is the factor whose $L^2$ space is the closed span of these eigenfunctions. By the Halmos–von Neumann representation [22, Theorem 6.10], the Kronecker factor is isomorphic to a rotation on a compact metrizable abelian group $K$ with Haar probability measure. The rotation element generates a dense subgroup of $K$.

The group of continuous characters of $K$ identifies with the group of eigenphases by evaluation on this generator. The clock characters $e^{2\pi ia(Z\bmod q)/q}$ realize all rational phases $a/q$ and exhaust them by simplicity of the eigenspaces. Thus the torsion subgroup of the countable eigenphase group is exactly $\mathbb Q/\mathbb Z$. It splits off because a homomorphism equal to the identity on this subgroup can be extended one element at a time. If a new element has a least positive multiple in the preceding group, choose a root of the corresponding order for its image, possible by divisibility of $\mathbb Q/\mathbb Z$. If there is no such multiple, choose the image freely. The resulting retraction has torsion-free kernel. Dualizing and using $\widehat{\mathbb Q/\mathbb Z}=\widehat{\mathbb Z}$ gives

$$K=\widehat{\mathbb Z}\times H,\qquad T(z,w)=(z+1,w+\alpha),\tag{5.1}$$

where $H$ is compact metrizable connected abelian. The first coordinate advances by one because the phase at $a/q$ is $a/q$. Its difference from the given clock $Z$ is invariant, hence constant almost surely by ergodicity. Translating the origin makes $z=Z$.

For $g\in L^2$ its spectral measure $\sigma_g$ on $\mathbb T$ is the finite positive measure characterized by

$$\int_{\mathbb T}e^{2\pi ih\theta}\,d\sigma_g(\theta)=\int(g\circ T^h)\overline g,\qquad h\in\mathbb Z.$$

By the spectral theorem its mass at $\theta$ is the squared norm of the projection onto the eigenspace of that phase. Equation (4.2) says that the full-law spectral measure of $x_0^b$ is Haar measure for $1\le b<\ell$. It is the integral of the component spectral measures, since their Fourier coefficients integrate to the full ones. At each rational phase the component atomic masses are nonnegative and integrate to zero. A countable intersection over these phases and powers shows that almost every component has no such atom. On those components each $x_0^b$ is orthogonal to every clock character, including the constant.

Let $F:\widehat{\mathbb Z}\times H\to[0,1]$ be a jointly Borel representative of the conditional expectation of $\mathbf 1_{\{x_0=c\}}$ on the rotation factor (5.1), and write $F_z(w)=F(z,w)$. The clock characters span $L^2(\widehat{\mathbb Z})$, so the conditional expectation of $x_0^b$ on the clock vanishes for $1\le b<\ell$. In the expansion of $\mathbf 1_{\{x_0=c\}}$ only the constant term remains after this projection. The product Haar measure in (5.1) gives

$$0\le F\le1,\qquad\int_HF_z(w)\,dw=1/\ell\quad\text{for almost every }z\in\widehat{\mathbb Z}.\tag{5.2}$$

No absence of irrational spectral atoms on components is needed.

The note in Davis’s collection [16, Averaging over steps] also obtains the Haar law for the profinite clock, the splitting (5.1) and the conditional colour probabilities (5.2) on almost every ergodic component. In his five-colour model with a $p$-adic clock, Sufiyanov [17, first note, Lemma U] derives the corresponding probability $1/5$ from stationarity and uniformity of pairs conditional on the clock.

### 5.2 Zero integrals at colour-preserving steps

If $u\in\widehat{\mathbb Z}$ admits a factorization $u=rv$, with $r\in\mathbb N$ and $v\in\widehat{\mathbb Z}^\times$, this factorization is unique: the prime valuations of $u$ determine $r$, and $v=u/r$. We call such a step *permitted* if

$$f(r)\chi(v)=1.\tag{5.3}$$

**Proposition 5.1.** *For any prescribed countable collection of permitted steps, almost every component satisfies, at every step in the collection,*

$$\int_{r\widehat{\mathbb Z}}[F_z,F_{z+u},F_{z+2u}]\,dz=0.\tag{5.4}$$

*The measure $dz$ is the restriction of Haar probability on $\widehat{\mathbb Z}$, without renormalization. The same statement holds with $z$ at the middle site, since $u\in r\widehat{\mathbb Z}$.*

The note in Davis’s collection [16, Averaging over steps, (4)–(5)] uses the same reduction to the Kronecker factor on each residue class and obtains both vanishing statements for every colour and almost every unit multiplier. Sufiyanov [17, first note, Theorem K] gives a related formula for the probability of a monochromatic triple in his $p$-adic model. Here we fix a colour $c$ and prescribe a countable family of permitted steps. On almost every component, both integrals vanish simultaneously at all steps in that family.

For $q=1$ and $s=0$, the following lemma is Furstenberg’s reduction of three-term averages to the Kronecker factor [23, Lemma 3.4]. For general $q$, $T^q$ need not be ergodic. We give the proof on each clock class modulo $q$ and explain why projection onto the Kronecker factor of $T$ suffices.

**Lemma 5.2** (Projection on clock classes). *On an ergodic component with the profinite clock, let $\mathcal K$ be the Kronecker factor of $T$. For bounded $g_0,g_1,g_2$, fixed integers $q\ge1$ and $s$, the averages*

$$\frac1J\sum_{k=1}^J\int g_0\,(g_1\circ T^{s+qk})\,(g_2\circ T^{2(s+qk)})\,d\nu_*$$

*change by $o(1)$ as $J\to\infty$ when each $g_i$ is replaced by $\mathbb E(g_i\mid\mathcal K)$.*

*Proof.* Put $V=T^q$. For $\xi\in\mathbb Z/q\mathbb Z$ let

$$\Omega_\xi=\{Z\equiv\xi\pmod q\},\qquad\nu_\xi=q\,\nu_*|_{\Omega_\xi}.$$

Each $\nu_\xi$ is a probability measure since $Z$ has Haar law. The $V$-invariant functions are spanned by the $T$-eigenfunctions of phases $a/q$. Indeed the $T$-orbit of a $V$-invariant function is periodic of period dividing $q$, so its discrete Fourier decomposition uses only these phases. By simplicity these eigenfunctions are multiples of the clock characters modulo $q$. Thus the invariant functions are exactly the functions of the clock modulo $q$, and $V$ is ergodic on each $(\Omega_\xi,\nu_\xi)$.

A $V$-eigenfunction on one class, extended by zero, has a finite-dimensional $T$-orbit span, generated by its first $q$ translates. On this span the unitary operator induced by $T$ diagonalizes, so the extension belongs to $L^2(\mathcal K)$. It follows that a function orthogonal to $L^2(\mathcal K)$ has no $V$-spectral atoms on any class. The same holds for every fixed $T$-translate of this function.

By linearity it suffices first to show vanishing when either moving function is orthogonal to $L^2(\mathcal K)$. Put $g=g_1\circ T^s$, $h=g_2\circ T^{2s}$, and write $V^kg=g\circ V^k$. For $a_k=(V^kg)(V^{2k}h)$, invariance under $V$ gives

$$\langle a_{k+j},a_k\rangle_{L^2(\nu_\xi)}=\int_{\Omega_\xi}(V^jg)\overline g\,V^k\bigl((V^{2j}h)\overline h\bigr)\,d\nu_\xi.$$

For each fixed $j$ the mean ergodic theorem on this class gives

$$\begin{aligned}&\lim_{J\to\infty}\frac1J\sum_{k=1}^J\langle a_{k+j},a_k\rangle_{L^2(\nu_\xi)}\\&\qquad=\left(\int_{\Omega_\xi}(V^jg)\overline g\,d\nu_\xi\right)\left(\int_{\Omega_\xi}(V^{2j}h)\overline h\,d\nu_\xi\right).\end{aligned}$$

If $\sigma$ is the atomless spectral measure of one of these functions on the class, the mean squared modulus of its correlation at lags $bj$, with $b=1$ for $g$ or $b=2$ for $h$, tends to

$$(\sigma\times\sigma)\{(\theta,\theta'):b(\theta-\theta')=0\text{ in }\mathbb T\}=0.$$

Indeed the Cesàro averages of $e^{2\pi ibj(\theta-\theta')}$ converge to this set’s indicator, and each section has at most two points. This handles the additional phase difference $1/2$ for the doubled shift. Cauchy–Schwarz and boundedness of the other correlation now give vanishing of the Cesàro mean in $j$ of the absolute limiting inner products. The sequence $a_k$ is bounded in $L^2(\nu_\xi)$, so the Hilbert-space van der Corput theorem [22, Theorem 7.11] yields $J^{-1}\sum_{k=1}^Ja_k\to0$ in $L^2(\nu_\xi)$.

This proves convergence on each clock class. Since $\nu_*=q^{-1}\sum_\xi\nu_\xi$, it also proves convergence in $L^2(\nu_*)$. Pairing with the bounded fixed function gives the desired vanishing. We may therefore project both moving functions, one at a time. Their shifted product is then $\mathcal K$-measurable, so the fixed function may be projected exactly. $\square$

*Proof of Proposition 5.1.* Fix $u=rv$ satisfying (5.3). For each integer $N\ge1$ choose a positive $s_0\equiv v\pmod{N!}$ and put

$$q=rN!,\qquad s=rs_0,\qquad d_k=r(s_0+N!k)=s+qk.$$

Write $G=\mathbf 1_{\{x_0=c\}}$. On the component $\nu_*$ consider the average

$$\frac1J\sum_{k=1}^J\int\mathbf 1_{\{Z\in r\widehat{\mathbb Z}\}}G\,(G\circ T^{d_k})(G\circ T^{2d_k})\,d\nu_*.$$

First let $J\to\infty$ at fixed $r,N$. Lemma 5.2 applies with $g_0=\mathbf 1_{\{Z\in r\widehat{\mathbb Z}\}}G$ and $g_1=g_2=G$. Since the clock belongs to the factor, the fixed projection is $\mathbf 1_{r\widehat{\mathbb Z}}(z)F_z(w)$ and both moving projections are $F_z(w)$.

Write $\beta=(1,\alpha)$ for the generator in (5.1). On $K$ define the integrated product at a step $(a,b)\in K$ by

$$\Psi(a,b)=\int_{r\widehat{\mathbb Z}}\int_HF_z(w)F_{z+a}(w+b)F_{z+2a}(w+2b)\,dw\,dz.$$

It is continuous, since changing the step costs at most the sum of the $L^1$ changes of the two translated factors. The orbit of $q\beta$ is dense in $qK=q\widehat{\mathbb Z}\times H$ by density of the orbit of $\beta$ and surjectivity of multiplication by $q$ on $H$. Its translate by $s\beta$ is therefore equidistributed on $(s+q\widehat{\mathbb Z})\times H$ for the translated Haar probability of $qK$ [23, Lemmas 3.6–3.7]. Equivalently, each nonconstant character of $qK$ has mean zero along the orbit by the geometric series formula, and finite character sums are uniformly dense in the continuous functions.

The coset $s+q\widehat{\mathbb Z}$ has ambient measure $1/q$. Thus the limit of the component average is

$$q\int_{s+q\widehat{\mathbb Z}}\int_H\Psi(a,b)\,db\,da.$$

Now let $N\to\infty$. We have $s+q\widehat{\mathbb Z}=u+rN!\widehat{\mathbb Z}$, so these cosets shrink to $u$. Uniform continuity of $\Psi$ makes the last display tend to $\int_H\Psi(u,b)\,db$. In the integral over $w,b$ substitute $x=w+b$, $y=b$. The resulting integral is exactly the left side of (5.4).

At the full-law level every original average is nonnegative and, by (4.6), bounded above uniformly in $J$ by

$$\frac1r\sup_{a\in v+N!\widehat{\mathbb Z}}M_{c/f(r)}(a)\longrightarrow\frac1rM_{c/(f(r)\chi(v))}(1)=0.$$

Here we used continuity, (4.5), (5.3) and $M_c(1)=0$. The component averages are measurable in $\nu_*$ before either limit. Bounded convergence first in $J$, then in $N$, shows that their nonnegative limits integrate to zero against $\lambda$. They vanish almost surely. Translating $z$ by $u\in r\widehat{\mathbb Z}$ gives the middle-site version. Taking a countable intersection proves both statements simultaneously at every prescribed step, without any measurable choice of rotation coordinates across components. $\square$

## 6 A positive proportion of permitted steps

Retain $\ell,f,c,\chi,Q$ and (3.4) from Sections 3–4. The function $f$ may weakly approximate $\chi$ even though their distance is infinite. Thus we cannot assume that the functions $M_{c'}$ are the same for every colour. We construct steps converging to a typical profinite element and retain those satisfying (5.3). Divergence in (3.4) makes the retained fraction converge weakly to $1/\ell$. The construction is independent of the ergodic component.

Let $\delta=(\delta_p)_p$ have Haar probability law on $\widehat{\mathbb Z}$. For integers $j\ge2$ put

$$q_j=\prod_{p\le j}p^j.$$

At each prime $p\le j$, lift $\delta_p\bmod p^j$ to its representative in $\{1,\ldots,p^j\}$, using $p^j$ for the zero residue. Use this integer as the $p$-adic coordinate of $u_j(\delta)\in\widehat{\mathbb Z}$. Set all coordinates at primes $p>j$ equal to one. For $x\in\mathbb Z_p$ let $v_p(x)=\sup\{a\in\mathbb Z_{\ge0}:x\in p^a\mathbb Z_p\}$ be the $p$-adic valuation, with $v_p(0)=\infty$. Define

$$e_{p,j}=\min(v_p(\delta_p),j),\qquad r_j=\prod_{p\le j}p^{e_{p,j}},\qquad v_j=u_j/r_j.$$

The lifted coordinate has valuation exactly $e_{p,j}$ at $p\le j$, and every other coordinate is a unit. Hence

$$u_j-\delta\in q_j\widehat{\mathbb Z},\qquad r_j\mid q_j,\qquad v_j\in\widehat{\mathbb Z}^\times.\tag{6.1}$$

The range of $u_j$ is finite for each $j$. Define

$$W_j(\delta)=\mathbf 1_{\{f(r_j)\chi(v_j)=1\}}.$$

The retained proportion is

$$\Pr_{\delta\sim\mathrm{Haar}(\widehat{\mathbb Z})}\bigl(W_j(\delta)=1\bigr),$$

which the following lemma shows tends to $1/\ell$. This proportion refers to the sampling of the lifts $u_j(\delta)$; the unit group $\widehat{\mathbb Z}^\times$ has zero additive Haar measure.

We say that the step $u_j(\delta)$ is *retained* when $W_j(\delta)=1$. The union of these retained ranges over $j$ is the countable collection to which Proposition 5.1 will be applied.

**Lemma 6.1.** *We have $W_j\rightharpoonup1/\ell$ weakly in $L^2(\widehat{\mathbb Z})$, meaning $\int_{\widehat{\mathbb Z}}W_jg\to\ell^{-1}\int_{\widehat{\mathbb Z}}g$ for every fixed $g\in L^2(\widehat{\mathbb Z})$.*

*Proof.* For large $j$, all prime divisors of $Q$ are at most $j$. Write $r_j=r_Qr'$ with $r_Q=\prod_{p\mid Q}p^{e_{p,j}}$ and $\gcd(r',Q)=1$. On the coordinates at primes dividing $Q$, the quotient $u_j/r_Q$ is a unit. Consequently its residue modulo $Q$ is a unit. Factoring $r'$ out of the character gives

$$f(r_j)\chi(v_j)=f(r_Q)\chi\bigl((u_j/r_Q)\bmod Q\bigr)\prod_{\substack{p\le j\\p\nmid Q}}(f(p)\overline{\chi(p)})^{e_{p,j}}.\tag{6.2}$$

The factor preceding the product depends only on the coordinates at primes dividing $Q$ and equals one when $Q=1$.

Test against a bounded function depending on a fixed finite set of prime coordinates, enlarged to include the primes of $Q$. Outside this set the coordinates are independent of the test function and of one another. For $p\le j$ in $\mathcal P_{\mathrm{exc}}$ and $1\le b<\ell$ put

$$\rho=(f(p)\overline{\chi(p)})^b,\qquad\pi_h=\Pr(e_{p,j}=h).$$

Primality of $\ell$ gives $\rho\in\mu_\ell\setminus\{1\}$. Since $j\ge2$, $\pi_0=1-1/p$ and $\pi_1=(1-1/p)/p$. Using the two terms $(h,t)=(0,1),(1,0)$ and $\kappa_\ell=1-\cos(2\pi/\ell)$, we get

$$\begin{aligned}1-|\mathbb E\rho^{e_{p,j}}|^2&=\sum_{h,t=0}^j\pi_h\pi_t(1-\operatorname{Re}(\rho^{h-t}))\\&\ge2\pi_0\pi_1\kappa_\ell\ge\frac{\kappa_\ell}{2p}.\end{aligned}$$

Thus $|\mathbb E\rho^{e_{p,j}}|\le\exp(-\kappa_\ell/(4p))$. Equation (3.4) shows that the product of these bounds outside the fixed set tends to zero. By independence this annihilates each nonconstant power of (6.2) in the limit against our test function. The expansion $\mathbf 1_{\{z=1\}}=\ell^{-1}\sum_{b=0}^{\ell-1}z^b$ on $\mu_\ell$ leaves only $1/\ell$. Bounded functions of finitely many coordinates are dense in $L^2(\widehat{\mathbb Z})$, and $0\le W_j\le1$, giving weak convergence.

More explicitly, if $\mathcal F_m$ records all prime coordinates at primes at most $m$, with $m$ at least every prime divisor of $Q$, the same calculation gives

$$\left\|\mathbb E(W_j\mid\mathcal F_m)-\frac1\ell\right\|_\infty\le\left(1-\frac1\ell\right)\exp\left(-\frac{\kappa_\ell}4\sum_{\substack{p\in\mathcal P_{\mathrm{exc}}\\m<p\le j}}\frac1p\right).$$

No pointwise convergence of $W_j$ is claimed. $\square$

## 7 The common support and the density contradiction

We adapt the two averages near zero in Davis’s collection [16]. The first uses the same moduli $q_j$ (denoted $M_j$ there), an $L^1$ approximation of the moving fibres and a weak limit of the averaged fibres. Passing to the positive set of that limit in [16, (6)] gives the analogue of (7.6). Here Lemma 6.1 allows us to pass to the limit with the retention weights $W_j$. For the second average we need only the fibres at $\pm\delta$ and $\pm2\delta$, corresponding to the first two pairs in [16].

With the countable collection of retained steps now specified, fix one ergodic component satisfying (5.2) and both conclusions of Proposition 5.1 for every such step. For each $j$ let $Z_j$ have Haar probability law on the zero residue class $q_j\widehat{\mathbb Z}$ modulo $q_j$, independently of the Haar variable $\delta\in\widehat{\mathbb Z}$. Define the function $\Phi_j=\mathbb EF_{Z_j}$ on $H$. After passage to a subsequence, weak compactness in $L^2(H)$ gives

$$\Phi_j\rightharpoonup\Phi,\qquad0\le\Phi\le1,\qquad\int_H\Phi=1/\ell,\qquad S=\{\Phi>0\}.\tag{7.1}$$

Indeed the law of $Z_j$ is absolutely continuous with respect to ambient Haar measure, so (5.2) gives the mean of $\Phi_j$. Testing against the constant function and indicators of measurable sets passes the mean and both bounds to the weak limit.

### 7.1 Replacing the moving fibres

For a retained $u_j=r_jv_j$, we have $q_j\widehat{\mathbb Z}\subseteq r_j\widehat{\mathbb Z}$ by (6.1). Restrict the nonnegative zero integral (5.4) to the zero residue class modulo $q_j$ at the middle site and at the first site, respectively, and normalize on that class. Averaging over $\delta$ gives

$$\mathbb EW_j[F_{Z_j-u_j},F_{Z_j},F_{Z_j+u_j}]=0,\tag{7.2}$$

$$\mathbb EW_j[F_{Z_j},F_{Z_j+u_j},F_{Z_j+2u_j}]=0.\tag{7.3}$$

Discarded steps contribute zero through $W_j$.

For $i\in\{-1,1,2\}$ the conditional laws of $Z_j+iu_j$ and $Z_j+i\delta$ given $\delta$ coincide, since $u_j-\delta\in q_j\widehat{\mathbb Z}$. Unconditionally each has Haar probability law on $i\widehat{\mathbb Z}$, since $q_j\widehat{\mathbb Z}\subseteq i\widehat{\mathbb Z}$ and $i\delta$ is Haar there. Both this law and the law of $i\delta$ have density $|i|\mathbf 1_{i\widehat{\mathbb Z}}\le2$ relative to Haar probability on $\widehat{\mathbb Z}$. Also $Z_j+iu_j-i\delta\in q_j\widehat{\mathbb Z}$, and these subgroups shrink to zero. Thus

$$\mathbb E\|F_{Z_j+iu_j}-F_{i\delta}\|_{L^1(H)}\longrightarrow0.\tag{7.4}$$

Indeed, approximate $F$ in $L^1(\widehat{\mathbb Z}\times H)$ by a continuous function. Each of the two approximation errors in expectation is at most $|i|$ times the global $L^1$ error. Uniform continuity makes the remaining difference tend to zero. These bounds are unconditional, and multiplication by $0\le W_j\le1$ cannot increase them.

Every site in a Haar progression in $H$ is uniform. Since all factors are bounded by one, replacing the two moving fibres in each of (7.2) and (7.3) costs $o(1)$ by (7.4). Only the factor $F_{Z_j}$ still depends on $Z_j$. Averaging it gives $\Phi_j$, hence

$$\mathbb E_\delta W_j[F_{-\delta},\Phi_j,F_\delta]=o(1),\qquad\mathbb E_\delta W_j[\Phi_j,F_\delta,F_{2\delta}]=o(1).\tag{7.5}$$

### 7.2 Passing two weak limits

**Lemma 7.1.** *Let $(X,\mu),(Y,\nu)$ be probability spaces, and let $K\in L^2(X\times Y,\mu\times\nu)$. If $u_j\rightharpoonup u$ in $L^2(X)$ and $v_j\rightharpoonup v$ in $L^2(Y)$, then*

$$\int K(x,y)u_j(x)v_j(y)\,d\mu(x)\,d\nu(y)\longrightarrow\int K(x,y)u(x)v(y)\,d\mu(x)\,d\nu(y).$$

*Proof.* For $K(x,y)=a(x)b(y)$ with $a,b$ square-integrable, the integral is a product of two weak pairings, so the claim holds for finite sums of such kernels. These sums are dense in $L^2(X\times Y)$. Approximating $K$ by a finite sum $K_0$ costs at most $\|K-K_0\|_2\|u_j\|_2\|v_j\|_2$ by Cauchy–Schwarz, and similarly for the limits. Weakly convergent sequences are norm bounded, so the error tends to zero uniformly in $j$ as the approximation improves. $\square$

Each expression in (7.5) is of the form

$$\int_{\widehat{\mathbb Z}\times H}W_j(\delta)\Phi_j(x)K(\delta,x)\,d\delta\,dx$$

with a fixed measurable kernel $0\le K\le1$. The kernels are

$$\int_HF_{-\delta}(x-y)F_\delta(x+y)\,dy,\qquad\int_HF_\delta(x+y)F_{2\delta}(x+2y)\,dy,$$

where the second formula writes the first progression site as $x$. Lemma 7.1, applied to Lemma 6.1 and (7.1), replaces $W_j,\Phi_j$ simultaneously by $1/\ell,\Phi$. Both limiting integrals are zero. By nonnegativity the corresponding brackets vanish almost surely in $\delta$. Replacing $\Phi$ by its positivity indicator preserves each zero, so

$$[F_{-\delta},S,F_\delta]=[S,F_\delta,F_{2\delta}]=0\quad\text{for Haar-almost every }\delta\in\widehat{\mathbb Z}.\tag{7.6}$$

This argument passes weak limits in two separate variables and avoids evaluating a fibre at the null residue $0\in\widehat{\mathbb Z}$.

### 7.3 Four limiting functions inside the same support

For the second average, change the sampling law of $\delta$ from Haar probability on $\widehat{\mathbb Z}$ to Haar probability on $q_j\widehat{\mathbb Z}$, along the subsequence chosen in (7.1). Then $\lambda_j=\int_{S^c}\Phi_j\to\int_{S^c}\Phi=0$. The laws of $\pm\delta$ are Haar on $q_j\widehat{\mathbb Z}$. The laws of $\pm2\delta$ are Haar on the index-two subgroup $2q_j\widehat{\mathbb Z}$, so each has density at most two relative to the law of $\delta$. Hence

$$\mathbb E_\delta\int_{S^c}(F_\delta+F_{-\delta}+F_{2\delta}+F_{-2\delta})\le(1+1+2+2)\lambda_j=6\lambda_j.$$

Markov’s inequality allows us to choose $\delta_j$ for which this sum of four integrals is at most $12\lambda_j$. If $\lambda_j=0$, the sum vanishes almost surely. At the same time require (7.6) for both signs of $\delta_j$ and require all four fibre means to equal $1/\ell$. These conditions hold almost surely by absolute continuity of the restricted laws.

Pass to one joint weak subsequence in $L^2(H)^4$ so that

$$(F_{\delta_j},F_{-\delta_j},F_{2\delta_j},F_{-2\delta_j})\rightharpoonup(U_A,U_B,U_C,U_D).$$

Each limit lies between zero and one, has integral $1/\ell$ and vanishes almost everywhere outside $S$, as seen by testing against indicators, in particular $\mathbf 1_{S^c}$.

To apply Lemma 7.1 again, observe that any two sites among $x-y,x,x+y$ have product Haar law on $H^2$. For adjacent sites the coordinate map is invertible. For the endpoints it is onto because doubling is onto on $H$, so we can solve $2x$ equal to their sum and then solve for $y$. Weighting the pair law by the indicator $\mathbf 1_S$ at the remaining site gives a measure dominated by product Haar measure. Its density is a fixed kernel between zero and one. Thus Lemma 7.1 passes the two varying factors of each zero bracket to their limits. Applying (7.6) at $\delta_j$ and $-\delta_j$ and reversing the endpoints in the first bracket gives

$$[U_A,S,U_B]=[S,U_A,U_C]=[S,U_B,U_D]=0.$$

Let $A,B,C,D$ be the positive sets of $U_A,U_B,U_C,U_D$, respectively. Each set has measure at least the integral of its function, and a nonnegative product that vanishes almost everywhere still vanishes when its factors are replaced by their positivity indicators. Consequently

$$A,B,C,D\subseteq S,\qquad|A|,|B|,|C|,|D|\ge1/\ell\ge1/5,\qquad[A,S,B]=[S,A,C]=[S,B,D]=0.$$

This contradicts Proposition 2.2. Thus under (1.2), every $T_{c,1}(f)$ has positive lower natural density. For a fixed $h\ge1$, complete multiplicativity gives the exact inclusion

$$hT_{c/f(h),1}(f)\subseteq T_{c,h}(f),\qquad\underline d(T_{c,h}(f))\ge\frac1h\underline d(T_{c/f(h),1}(f))>0.$$

Together with Lemma 3.1, this completes the proof of Theorem 1.1.

## 8 Scope and further questions

The compactness argument establishes a uniform starting bound $B_0$ without giving an explicit numerical value.

For an integer $k\ge6$, take $H=\mathbb T$ and closed arcs $A,B$ of length $1/k$ centred at $1/6,-1/6$, respectively. Set $C=B$, $D=A$ and $S=A\cup B$. Each of $A,B,C,D$ is contained in $S$ and has measure $1/k$. We claim

$$[A,S,B]=[S,A,C]=[S,B,D]=0.$$

Indeed, expanding $S$ leaves only mixed triples of arcs. When the endpoints differ, their sum has centre $0$ and the doubled middle arc has centre $\pm1/3$. When the endpoints agree, the middle arc is the other one, and the two centres are $1/3$ and $-1/3$. In either case the circular distance is $1/3$. Both arcs have length $2/k\le1/3$. At $k=6$ they touch only at an endpoint (Figure 2). This null intersection contributes zero by (2.1), since doubling preserves Haar probability. For $k>6$ the arcs are disjoint.

[[figure: a horizontal line with ticks labelled $-1/6$, $0$, $1/6$, $1/3$ and $1/2$; the thinner segment from $-1/6$ to $1/6$ is labelled “Endpoint sum $A+B$”, the thick segment from $1/6$ to $1/2$ is labelled “Doubled middle arc $2A$”, and a dot marks their common point $1/6$]]

Figure 2: For $[A,A,B]$ at $k=6$, the endpoint sum $[-1/6,1/6]$ meets the doubled middle arc $[1/6,1/2]$ only at $1/6$ in this lift of the circle.

Consequently, Proposition 2.2 fails if its density threshold $1/5$ is replaced by $1/6$ or any smaller number. The arguments here do not determine which thresholds strictly between $1/6$ and $1/5$ suffice. The example concerns the three geometric constraints alone. For odd orders at least seven, Plasma AI [14] gives a more elaborate ternary model. The finiteness question for those orders and an explicit upper bound for $\Lambda(5,3)$ lie beyond the conclusions of this paper.

## Acknowledgments

The proofs in this paper were developed by OpenAI’s GPT models (Sol and Astra) and Anthropic’s Claude Fable models under the author’s guidance. The author has reviewed the resulting proof arguments. The author takes full responsibility for the contents of this paper.

## References

[1] A. Brauer, *Über Sequenzen von Potenzresten*, Sitzungsberichte der Preußischen Akademie der Wissenschaften, Physikalisch-Mathematische Klasse (1928), 9–16.

[2] D. H. Lehmer and E. Lehmer, *On runs of residues*, Proc. Amer. Math. Soc. **13** (1962), 102–106. doi:10.1090/S0002-9939-1962-0138582-6.

[3] P. Erdős and R. L. Graham, *Old and New Problems and Results in Combinatorial Number Theory*, Monographies de L’Enseignement Mathématique **28**, Geneva, 1980.

[4] T. F. Bloom, *Erdős Problem #436*. Accessed 17 December 2026.

[5] A. Hildebrand, *On consecutive $k$th power residues. II*, Michigan Math. J. **38** (1991), 241–253.

[6] R. L. Graham, *On quadruples of consecutive $k$th power residues*, Proc. Amer. Math. Soc. **15** (1964), 196–197.

[7] D. H. Lehmer, E. Lehmer, W. H. Mills and J. L. Selfridge, *Machine proof of a theorem on cubic residues*, Math. Comp. **16** (1962), 407–415. doi:10.1090/S0025-5718-1962-0162379-2.

[8] A. Granville and K. Soundararajan, *Large character sums: pretentious characters and the Pólya–Vinogradov theorem*, J. Amer. Math. Soc. **20** (2007), 357–384.

[9] T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, Forum Math. Pi **4** (2016), e8, Corollary 5, p. 6. arXiv:1509.05422v4 (2016), Corollary 1.5.

[10] T. Tao and J. Teräväinen, *The structure of logarithmically averaged correlations of multiplicative functions, with applications to the Chowla and Elliott conjectures*, Duke Math. J. **168** (2019), 1977–2027. arXiv:1708.02610v2 (2018), Theorem 1.2.

[11] T. Tao, *An inverse theorem for an inequality of Kneser*, Proc. Steklov Inst. Math. **303** (2018), 193–219. arXiv:1711.04337v4 (2018), Theorems 1.1 and 1.5.

[12] O. Klurman, A. P. Mangerel and J. Teräväinen, *On Elliott’s conjecture and applications*, Proc. Lond. Math. Soc. **133** (2026), e70205, Lemma 6.1. arXiv:2304.05344v2 (2023), Lemma 5.1.

[13] T. Tao and J. Teräväinen, *Value patterns of multiplicative functions and related sequences*, Forum Math. Sigma **7** (2019), e33.

[14] Plasma AI, *Three consecutive ones for odd-order multiplicative functions*, research notes, updated 25 November 2026, revision `da4fcd29c885f37e5932ad6d298a83342fae2269`, especially Sections 4, 7, 8 and 12. Accessed 16 December 2026.

[15] E. Sufiyanov, *Three consecutive quintic residues: a lower bound, the pretentious case, and a spectral reduction for Erdős Problem 436*, v1.6 (December 2026), Theorem 2.

[16] C. Davis’s collection, with written proofs credited there to OpenAI Codex, *A common limiting color distribution for the prime-exponent obstruction*, 12 December 2026. Research note on the `research` branch, revision `ddfb2194fc2bd7a2cb342cd9cfd35c0d83813d9b`. Collection overview for Erdős #436, itsdavis.com. Accessed 16 December 2026. The note explicitly leaves the quintic case open.

[17] E. Sufiyanov, *Beyond LD families: a Kronecker formula for runs, multiplicative Bohr models, and fibre-varying colourings*, `docs/non_ld.md`, Sections 1–3 and Proposition 5.4. *Kneser-type inverse statements for runs ($k=5$): what holds and what does not*, `docs/kneser.md`, opening review notes and Section 1 (Theorem A). `README.md`, items 2–4 of the results table. Research notes (2026), revision `dad92f30bafc6f264b9840fa0a725131bc15b631`, accessed 16 December 2026.

[18] E. Sufiyanov, *Three consecutive quintic residues: Erdős Problem #436—certificate, code and Lean proofs*, version 1.6.0 (10 December 2026), Zenodo deposit 25032557.

[19] C. Davis’s collection, with written proofs credited there to OpenAI Codex, *A finite-distance criterion for logarithmic correlations*. Research note on the `research` branch, revision `ddfb2194fc2bd7a2cb342cd9cfd35c0d83813d9b`. Accessed 16 December 2026.

[20] M. Kneser, *Summenmengen in lokalkompakten abelschen Gruppen*, Math. Z. **66** (1956), 88–110.

[21] N. Frantzikinakis and B. Host, *Furstenberg systems of bounded multiplicative functions and applications*, Int. Math. Res. Not. **2021**, 6077–6107.

[22] M. Einsiedler and T. Ward, *Ergodic Theory with a view towards Number Theory*, Graduate Texts in Mathematics **259**, Springer, London, 2011.

[23] H. Furstenberg, *Ergodic behavior of diagonal measures and a theorem of Szemerédi on arithmetic progressions*, J. Analyse Math. **31** (1977), 204–256.
