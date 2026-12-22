# Mathematical subject for Problem 145

Frozen 2026-12-22 00:48 UTC.

Registry PALOMAR-2026-12-15-000067-v1, dumbjack/erdos-145-lean at 65ad828feba8a608a4b52246bbf9522f1d7b827f, archive member Challenge.lean.
Target Erdos145Registry.moments_converge.

# wiki/problems/integer_sequences/E0145/_index.md

**Statement.** Let $s_1<s_2<\cdots$ be the sequence of squarefree numbers. Is it
true that, for any $\alpha \geq 0$,

$$
\lim_{x\to \infty}\frac{1}{x}\sum_{s_n\leq x}(s_{n+1}-s_n)^\alpha
$$

exists?

# wiki/problems/integer_sequences/E0145/claims/2026_12_13_dumbjack.md

**Claim.** The repository posted by `dumbjack` claims a finite limit for
$x^{-1}\sum_{s_n\le x}(s_{n+1}-s_n)^\alpha$ for each real $\alpha\ge0$,
where $s_n$ enumerates the squarefree integers. This is all of
[[problems/integer_sequences/E0145/_index|Problem 145]].

# library/integer_sequences/dumbjack_2026_erdos_145_lean/moments_converge.md

## Statement

Let $s(n)$ enumerate squarefree integers starting with $s(0)=1$. For
every real $\alpha\ge0$, the theorem asserts that there exists a real
$\beta$ such that, for real $x\to\infty$,

$$
\frac1x\sum_{s(n)\le\lfloor x\rfloor}
(s(n+1)-s(n))^\alpha\longrightarrow\beta.
$$

The index set in Lean is the preimage of the natural numbers between zero
and $\lfloor x\rfloor$ under `Nat.nth Squarefree` for $x\ge0$. The
statement has no abc hypothesis.
