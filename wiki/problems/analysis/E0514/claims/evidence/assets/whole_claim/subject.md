# Mathematical subject for Problem 514

Frozen 2026-12-22T02:31:48Z.

## wiki/problems/analysis/E0514/_index.md lines 26–45

**Statement.** Let $f(z)$ be an entire transcendental function. Does there exist
a path $L$ so that, for every $n$,

$$
\lvert f(z)/z^n\rvert \to \infty
$$

as $z\to \infty$ along $L$?

Can the length of this path be estimated in terms of $M(r)=\max_{\lvert
z\rvert=r}\lvert f(z)\rvert$? Does there exist a path along which $\lvert
f(z)\rvert$ tends to $\infty$ faster than a fixed function of $M(r)$ (such that
$M(r)^\epsilon$)?

**Formulation.** The statement asks three questions, the parts `path`,
`length` and `growth` of this page. Erdős [Er61] (IV.6, p. 249) states
the third as growth faster than a fixed function of $M(r)$, giving
$M(r)^\epsilon$ as an example; the erdosproblems.com display prints "such that"
where such as is meant. The page reads the comparison function as fixed
before the entire function is chosen.

## wiki/problems/analysis/E0514/claims/2026_04_28_oriike.md lines 44–63

**Claim.** Yuta Oriike claims a negative answer to the third question of
[[problems/analysis/E0514/_index|Problem 514]], with the comparison fixed
before the entire function is chosen. His note *A negative answer to the
universal-function version of Erdős's third question in Problem 514*,
dated 28 April 2026 and revised on 10 May 2026, states in Theorem 1
that for every nondecreasing $\Phi:[T_0,\infty)\to(0,\infty)$
with $\Phi(T)\to\infty$ there is a transcendental entire function $f$
such that every path to infinity $\gamma$ satisfies

$$
\liminf_{t\to\infty}
\frac{\lvert f(\gamma(t))\rvert}{\Phi(M_f(\lvert\gamma(t)\rvert))}=0,
\qquad M_f(r)=\max_{\lvert z\rvert=r}\lvert f(z)\rvert.
$$

Its Corollary 1 draws the consequence: no function $\Psi(T)\to\infty$
chosen independently of $f$ makes
$\lvert f(z)\rvert/\Psi(M_f(\lvert z\rvert))\to\infty$ along some path for
every transcendental entire $f$, and in particular no power
$\Psi(T)=T^\varepsilon$ does.

Yuta Oriike, revision of 10 May 2026. https://github.com/yuta0x89/ErdosProblems/blob/c4b8a44732a5813ac3e6f1f9f43c32c1e06fceb9/notes/514/erdos_514_third_question_forum_note_revised.pdf

## Proof read

Section 1 and Sections 3–8 of
[Oriike's manuscript](https://github.com/yuta0x89/ErdosProblems/blob/c4b8a44732a5813ac3e6f1f9f43c32c1e06fceb9/notes/514/erdos_514_third_question_forum_note_revised.pdf)
supplied the formulation, Theorem 1, its direct proof and Corollary 1.

- `library/analysis/oriike_2026_negative_answer_universal_function_version_erdos/oriike_2026_negative_answer_universal_function_version_erdos.md`, lines 17–77
- `library/analysis/oriike_2026_negative_answer_universal_function_version_erdos/oriike_2026_negative_answer_universal_function_version_erdos.md`, lines 199–505
