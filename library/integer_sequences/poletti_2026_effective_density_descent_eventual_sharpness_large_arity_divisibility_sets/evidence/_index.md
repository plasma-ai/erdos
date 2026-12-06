---
name: integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/evidence
title: A check of the 177 rational certificates behind Lemma 3
desc: |
  Checks, in exact rational arithmetic and by a program written from the
  proof's text, that each row of the certificate file the paper names
  satisfies what the proof of Lemma 3 asks of it, and that the rows cover the
  range from 1/60 to 1/16.
created: 2026-12-06T00:41:31Z
updated: 2026-12-06T05:03:37Z
---

# A check of the 177 rational certificates behind Lemma 3

[[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/_index|..]]

***

The proof of [Lemma 3](../lemma_3.md) settles the ratios $\alpha=a/n$ with
$1/60\le\alpha\le1/16$ by a file of 177 rows, `certificates149.json`, which
the paper names and does not print. The [entry point](main.py) reads that file
and checks every row against the conditions that the proof states. It was
written from the text of the proof (pp. 3--5), not from the author's verifier,
and it proves no step of the proof: it checks the finite calculation only.

**The input.** [certificates149.json](assets/certificates149.json) is the
author's file, unchanged: `paper-2/certificates149.json` of
<https://github.com/PabloPoletti/Erdos-13> at commit
`9ab412dfaed22fb486024634d29e3e467d10ec2d`, the edition checked. It is held
under the Creative Commons Attribution 4.0 International license: the notice
`paper-2/LICENSES.md` of that repository, read 2026-12-06 at commit
`710af5b8e0a7310f219c14868b021037ea5a96df`, licenses the file by name
(CC-BY-4.0), "including the identical bytes" at the earlier commit. The
suggested attribution is Pablo Poletti, *Effective density descent and eventual
sharpness for large-arity divisibility sets* (2026), reproducibility supplement.
The same notice licenses the author's verifier under the Apache License 2.0; the
verifier is not held here. The paper identifies the file, and the verifier
beside it, in Section 6 (p. 9): "The exact files are identified by the following
SHA-256 digests (each digest is printed on two lines): `certificates149.json`
`b67e18df45ba9c1a51973c94f02e46df` `18ba467ef4df397eec4e1092028fb54d`
`verify-frozen149.mjs` `4632ac3c0ff991b4c9819c846bc38d2c`
`eaac945f0595000b905cb1ceb8021d74`". On 2026-12-06 both files had those digests
at both commits. The program prints the digest of the file it reads and does not
refuse a file by its digest. Each row has a kind (`open` for an open interval of
$\alpha$, `point` for a single value), the ends `lo` and `hi` of the interval,
an integer `m`, a list `periods` of indices $j_1,\ldots,j_q$, and rationals
`h0`, `slope` (the proof's $\mu$), `worst_t` and `gap`.

**What is checked.** With $D'=2943/50000$, $\rho''=1-D'$ and
$\tau'=10^{-6}$:

1. the 88 open intervals tile $(1/60,1/16)$ end to end, and the 89 single
   values are exactly their endpoints, so every $\alpha$ of $[1/60,1/16]$ has
   a row; the endpoints are $1/N$ for $16\le N\le60$ and $2/N$ for odd $N$
   from $33$ to $119$;
2. on the closed interval of each row, $\alpha<1-m\alpha$, and each selected
   period has $1\le j\le m-1$, $1-(j+1)\alpha\ge\alpha$ and $1-j\alpha<1/2$,
   with the indices distinct;
3. $\mu\ge0$ and $h_0+q\mu\ge1$;
4. for the $i$-th period of the row, the bound of Step 1 of the proof,
   $1+(\beta+k_2\alpha-\rho''(1-\beta))/(k_1\alpha)$ with its ceilings $k_1$
   and $k_2$, is at most $h_0+(i-1)\mu$ at every $\beta$ with
   $1-(j_i+1)\alpha<\beta\le1-j_i\alpha$ and every $\alpha$ of the row;
5. $t^2/2-th_0-\mu((t-\rho'')m+\tau'/\alpha)>0$ for every $t\in[\rho'',1]$
   and every $\alpha$ of the row.

Condition 4 is a statement about a continuum, and it is checked without
sampling. For an open interval the region of $(\alpha,\beta)$ is a
quadrilateral; its lower edge and its two ends in $\alpha$ are not part of the
region, and the corners on them are used all the same, which can only raise the
bound found. The program cuts it along $\beta=1/3$ and along every line on which
$\beta/\alpha$, $(1-3\beta)/\alpha$ or $(1-2\beta)/\alpha$ is an integer, and
confirms from the corners of each piece that both ceilings are constant inside
it. With the ceilings fixed the bound is a ratio of two affine functions of
$(\alpha,\beta)$ with positive denominator, so on a convex piece it is largest
at a corner. A point on a cut, or on the upper edge of the period, lies in a
closed piece whose fixed ceilings give a value at least the exact one there: for
$\beta\le1/3$ the piece just below it, which has the same $k_1$ and a $k_2$ at
least as large; for $\beta>1/3$ the piece on the side of larger $\alpha$ at the
same $\beta$, or of smaller $\alpha$ along the upper edge, which has the same
$k_1$. So the largest corner value over the pieces bounds the whole region. For
a single value of $\alpha$ the period is cut at the same places, the bound is
linear in $\beta$ between cuts, and the exact value at each cut is taken as
well. Condition 5 is checked at the least $\alpha$ of the row, where
$\tau'/\alpha$ is largest, and at the point of $[\rho'',1]$ nearest $h_0+m\mu$,
where the convex quadratic is least.

The program also compares the minimizer and the margin that each row records
with its own, and recomputes the four numbers the paper prints: the least
margins $161883367/360000000000$ (open intervals) and
$555389827/35156250000$ (single values) of condition 5, the margin
$343931/62900000$ of the range $\alpha\le1/60$ (p. 5), and the lower bound
$787231/43520000000$ for $r\eta''$ at $r=16$ (p. 2).

**The result.** On 2026-12-06, on the held file, every check passed: all 177
rows satisfy conditions 1 to 5, over 2,556 selected periods cut into 11,903
pieces, and the four printed numbers are exact. The bounds of condition 4 are
attained: the least room under one is zero, so the rows are exact envelopes and
leave no slack there. The author's verifier was read in full and then run on the
same file, in a folder of its own under a sandbox that denied network access and
file writes: it passed, and its output equals the result file the author
published. The two programs agree on every row; there is none on which they
differ.

**Controls.** The program checks two values of the bound and a split of a
square worked by hand, that a segment crossing a cut is refused, and that
four altered rows are refused: the first open row and the first single value
with $h_0$ lowered by $10^{-9}$, the first open row with the period $j=1$
added, and the same row with $m$ raised by one. Outside the retained run, 21
altered copies of the file were each refused (a bound lowered by $10^{-9}$ in
one row or in all, a period added, dropped, repeated or reordered, an
interval moved, a row removed or doubled, a recorded margin changed), and at
62,400 sampled points the exact bound never exceeded the program's supremum,
which the samples approach within $6\cdot10^{-6}$.

**Limits.** The check shows that the file satisfies conditions 1 to 5. That
these conditions exclude every $\alpha$ in the range is Steps 1 to 3 of the
proof of Lemma 3, and that the lemma gives Theorem 7 is the rest of the
paper; both were read here and are not checked by the program. The program
runs no search and proves nothing about a set of integers.

All arithmetic is exact, on Python fractions. Dependencies are the standard
library and the root `tools` package in the repository environment. Run from
the repository root with its supported Python version and root environment:

```bash
uv sync --group test --group lint --group type
uv run --no-sync python library/integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/evidence/main.py
uv run --no-sync python -O library/integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/evidence/main.py
```

The program reads the held file; a path given as its argument is read in its
place. The run takes about a second and has no reduced mode. A failed check
exits nonzero, also under `-O`.
