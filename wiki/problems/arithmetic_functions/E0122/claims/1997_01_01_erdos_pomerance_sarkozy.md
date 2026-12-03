---
name: problems/arithmetic_functions/E0122/claims/1997_01_01_erdos_pomerance_sarkozy
title: Erdős's report of a proof for the divisor and prime-divisor counting functions
desc: |
  Answers a variant (the existence of intervals whose widths outgrow the
  normal order of $f$ and whose normalized counts tend to infinity), not the
  Statement (such counts at every width that is small against $f$), so it
  does not count toward the problem's standing. In a 1997 problem paper Erdős
  reports that he, Pomerance and Sárközy can prove the variant for the
  divisor function $\tau$ and the number $\omega$ of distinct prime factors;
  the paper gives no argument.
authors:
- Paul Erdős
- Carl Pomerance
- András Sárközy
status: rejected
claim: proved
scope: partial
published: 1997
submitted: null
links:
- url: https://web.archive.org/web/20231014012811id_/https://www.thebookshelf.auckland.ac.nz/docs/NZJMaths/nzjmaths026/nzjmaths026-02-001.pdf
  kind: paper
- url: https://www.erdosproblems.com/122
  kind: discussion
- url: https://www.erdosproblems.com/forum/thread/122#post-5061
  kind: discussion
  date: 2026-03-27
created: 2026-10-07T20:32:50Z
updated: 2026-12-03T03:14:53Z
---

***

**Claim.** In *Problems in number theory*, New Zealand J. Math. 26 (1997),
155--160, Problem 2 (p. 155, the last eight lines, to p. 156, line 5), Erdős
reports results of his with Pomerance and Sárközy for two functions: the
number of distinct prime factors, which he writes $v$ and this page writes
$\omega$, and the number of divisors, which he writes $d$ and this page
writes $\tau$. He first reports, as proved "in a forthcoming paper", that the
number of solutions $n$ of $n+f(n)=t$ is unbounded for each of the two. He
then considers a function $f$ that grows slowly, "slower than
$(\log n)^{1-\varepsilon}$", and has a normal order $F$, and reports for each
of the two that there is, for infinitely many $x$, an interval $(u,u+h(u))$,
where $h(u)$ "tends to infinity faster than does $F(x)$", such that the number
of integers $n+f(n)$ in $(u,u+h(u))$, divided by $h(u)$, tends to infinity. He
adds that this "probably fails" for $\phi$ and $\sigma$. The passage gives no
argument. It quantifies no width universally, and it asks no question. The
line that defines the normal order prints $f(x)/F(x)\to0$ for almost all
$n<x$, where a normal order has ratio tending to $1$. erdosproblems.com cites
the same report from *Some of my favourite unsolved problems*, Math. Japon. 46
(1997), 527--537, p. 533. That article was not read for this page: the one
copy located, in the digital collections of Japan's National Diet Library,
opens only to registered readers.

**Covers.** The functions $\omega$ and $\tau$, for the two properties that
[Er97] prints: that the number of solutions $n$ of $n+f(n)=t$ is unbounded,
and the existence, for infinitely many $x$, of intervals whose widths tend to
infinity faster than the normal order of $f$ and whose normalized counts tend
to infinity. Every other function is outside the report, including $\phi$ and
$\sigma$, for which Erdős expected the second property to fail. The report
covers no instance of the modified Statement.

**Why it is rejected.** It answers a variant, not the Statement. The reported
property is the existence, for infinitely many $x$, of intervals whose widths
tend to infinity faster than the normal order of $f$ and whose normalized
counts tend to infinity; the report's other result, that the number of
solutions $n$ of $n+f(n)=t$ is unbounded, concerns single values $t$. The
modified Statement of
[[problems/arithmetic_functions/E0122/_index|Problem 122]], which follows the
erdosproblems.com curator's reading, asks whether, at every width that tends
to infinity and is small against $f$ for almost all $n$, the normalized counts
tend to infinity along infinitely many $x$. The report does not assert that
property for any function, and the problem page's Notes set the two wordings
side by side with their locators. The erdosproblems.com commentary (page last
edited 2026-04-01) repeats the report as a proof of its own wording for $\tau$
and $\omega$, which is why the report has a claim page. Under the modified
Statement the property fails for both functions: the accepted
[[problems/arithmetic_functions/E0122/claims/2026_12_01_plasma_ai|claim of December 2026]]
gives, for each of $\omega$ and $\tau$, a width that tends to infinity, is
small against $f$ outside a set of density zero, and has bounded normalized
counts. That does not contradict the report, which asserts its intervals only
at infinitely many places; nothing in it keeps those places out of the set of
density zero on which that width need not be small against $f$.

**Published results for $\omega$.** The paper of Erdős, Pomerance and
Sárközy on locally repeated values, part IV
([[../library/arithmetic_functions/erdos_1997_locally_repeated_values_arithmetic_functions_iv/_index|card]];
Ramanujan J. (1997), 227--241), proves results for $f=\omega$ at single
widths only. Its Theorem 1 gives, for every large $x$, some $n\le x$ with
more than $c(\log x)^{1/2}(\log\log x)^{-1}$ values $m$ satisfying
$m+\omega(m)=n$: clustering at a bounded width. Its proof (Section 3, p. 235)
gives an interval $I\subseteq[1,O(x)]$ of width about
$((\log x)/\log\log x)^{1/2}$, more than a quarter of whose points $n$ have
$n+\omega(n)$ in one interval $J$ of width about $(\log\log x)^{1/2}$. The
erdosproblems.com commentary and the curator's thread comment of 2026-03-27
state this for every point of $I$, which is more than the proof shows. Each
result fixes one width and settles no instance of the modified Statement,
which quantifies over every width. In the same comment the curator, Thomas
Bloom, wrote that the results Erdős describes do not really appear in that
paper. The paper states nothing for $\tau$.

**Standing.** Rejected, as answering a variant. Its mathematics concerns the
properties that [Er97] prints and so does not settle the problem. For $\omega$
the first of them is the Theorem 1 above, and the second follows from that
theorem's proof, by a derivation that the problem page's Current assessment
gives and that has no filed review. For $\tau$ the search that the problem
page records found no published proof. Erdős's report is the poser's word that
proofs exist, with no argument to examine, and this page counts it as no
evidence of acceptance.

An
[[problems/arithmetic_functions/E0122/claims/evidence/verify/erdos_report/grade|independently graded review]]
of 2026-12-03, by a reviewer and a distinct grader, both Claude Opus 5.5
agents working from fresh contexts, compared the Claim, Covers and "Why it is
rejected" paragraphs with the printed pages 155 and 156, with the problem's
two Statements, with erdosproblems.com's page and with the Claim paragraph of
the claim of December 2026. The review's verdict is **refutation-failed**:
the paragraphs say what the passage says, and the reported property is not
the modified Statement's and does not imply it. The grade is a pass. It
ordered five changes of wording to the Covers and "Why it is rejected"
paragraphs, for precision, and said that its verdict holds with them; all
five are made word for word, and the
[[problems/arithmetic_functions/E0122/claims/evidence/verify/erdos_report/_index|record's index]]
lists them with the exposures and the assignment's defects, which the grade
resolved. The review covers those three paragraphs and no other text of this
page. It does not judge whether the reported results are true, the Math.
Japon. article, or whether the modified Statement is the right statement of
the problem.

**Depends on.** No page of this wiki.
