# Sharp asymptotics for the Erdős–Freud sumset problems

## The results

For [Erdős 819](https://www.erdosproblems.com/819) put
```math
 f(N)=\max_{\substack{A\subseteq\{1,\ldots,N\}\\ |A|=\lfloor\sqrt N\rfloor}}
        |(A+A)\cap[1,N]|.
```
Then
```math
 f(N)=(1/2+o(1))N .
```

For [Erdős 840](https://www.erdosproblems.com/840) let
```math
 C=\inf_{\rho}\|\rho*\rho\|_\infty ,
```
where $`\rho`$ ranges over nonnegative probability densities supported on $`[0,1]`$, extended by zero, and the norm is the essential supremum. A family of sets $`A_N\subseteq\{1,\ldots,N\}`$ with $`n=|A_N|\to\infty`$ is quasi-Sidon if $`|A_N+A_N|\sim n^2/2`$. The sharp asymptotic size is
```math
 \left(\sqrt{2/C}+o(1)\right)\sqrt N .
```
Precisely, every such family has $`\limsup n/\sqrt N\le\sqrt{2/C}`$, and there is a family with $`n/\sqrt N\to\sqrt{2/C}`$ along **all** large integers. Equivalently the coefficient is $`2/\sqrt{C_1}`$ if the autoconvolution constant $`C_1`$ uses support $`[-1/4,1/4]`$. Its numerical evaluation remains a separate problem.

The uniform density alone gives a construction with coefficient $`\sqrt2`$, enough for 819. For a simple larger example take $`\rho(x)=1/(2\sqrt x)`$ on $`(0,1]`$. Its convolution equals $`\pi/4`$ on $`(0,1]`$ and is at most that elsewhere, by the substitution $`x=s\sin^2\theta`$ in the integral at $`s`$. This already gives $`\sqrt{8/\pi}`$ in 840.

## Where the lower bound comes from

We prove a stronger realization statement. For any probability vector $`w`$ of length $`L`$, extend it by zero to the integers and put $`\lambda=\|w*w\|_\infty`$ for **discrete** convolution. We obtain quasi-Sidon sets of size
```math
 \left(\sqrt{\frac{2}{L\lambda}}+o(1)\right)\sqrt N .
```

1. [Sparse differences](sparse.md). Construct many labelled sets in one cyclic group. Any two different labels add nearly injectively. Every pair of labels, even identical ones, has very few differences compared with the totient of the modulus.
2. [Placing the marks](packing.md). Distribute the labels among $`L`$ consecutive intervals with law $`w`$. Random translations control the multiplicity of each sum on average. A common random dilation and the small difference sets ensure that for almost every pair of points the only short interval of sum values incident to both ends is their own, in a fixed partition.
3. [Lifting a graph of sums](lifting.md). Give each short interval two modular coordinates. One identifies the representation among those giving the same sum. The other resolves the carry between adjacent sums. The incidence property lets us use all other coordinates at full asymptotic density by simultaneous linear maps. The [final count](packing.md#lifting-and-counting) gives the asserted coefficient.

Here a short interval need only be wide enough for its last position to cost a small fraction of the pairs. The construction allows very large thresholds as the tolerance decreases.

## Passing to the continuous constant

The density with height $`Lw_i`$ on the $`i`$-th interval of length $`1/L`$ has convolution piecewise linear with values $`L(w*w)_k`$ at the knots $`(k+1)/L`$ and zero at the two endpoints. Hence its peak is $`L\lambda`$.

Conversely, given any admissible density of finite peak $`D`$, convolve it with a continuous probability density on $`[0,\eta]`$. The new convolution peak is at most $`D`$ by averaging. Compress the resulting density from $`[0,1+\eta]`$ to $`[0,1]`$, increasing the peak by a factor $`1+\eta`$. This continuous density can be uniformly approximated by its averages on equal intervals. For probability densities $`u,v`$ the difference of their convolution squares has sup norm at most $`2\|u-v\|_\infty`$ by factoring and integrating. Thus $`C=\inf_{L,w}L\lambda`$. Taking a sequence of such vectors approaching the infimum and increasing the thresholds in the realization statement gives the claimed lower bound.

## Upper bound

For completeness, take any subsequential limit $`c\gt0`$ of $`n/\sqrt N`$ in a quasi-Sidon family. This ratio is bounded by counting sums. Pass to a further subsequence so the empirical probability measures on the scaled points $`a/N`$ converge weakly to a probability measure $`\mu`$ on $`[0,1]`$. The convolution squares converge weakly to $`\mu*\mu`$ by continuity of addition on the compact square.

For a nonnegative continuous test function $`\phi`$ on $`[0,2]`$, discarding all but one unordered pair for each attained sum discards $`o(n^2)`$ ordered pairs. Thus
```math
 \frac{1}{n^2}\sum_{a,b\in A_N}\phi((a+b)/N)
 \le\frac{2}{n^2}\sum_{j=0}^{2N}\phi(j/N)+o(1).
```
It follows that $`\mu*\mu`$ is dominated by $`(2/c^2)`$ times Lebesgue measure. Even if $`\mu`$ is singular, smoothing and compressing as above gives an admissible density of peak at most $`(1+\eta)2/c^2`$. Letting $`\eta`$ decrease to zero gives $`c\le\sqrt{2/C}`$.

## Deducing the cutoff formula

Set $`M=\lfloor N/2\rfloor`$. Use the realization statement with $`L=1,w_0=1`$ at length $`M`$. It gives $`(\sqrt2+o(1))\sqrt M=(1+o(1))\sqrt N`$ points with $`(1/2+o(1))N`$ sums, all at most $`N`$. Add or remove $`o(\sqrt N)`$ points within $`[1,M]`$ to obtain precisely $`\lfloor\sqrt N\rfloor`$ points. This costs $`o(N)`$ sums. The matching upper bound counts all unordered pairs with repetition.
