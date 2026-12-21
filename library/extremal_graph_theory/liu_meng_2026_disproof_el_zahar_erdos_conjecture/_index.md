---
name: extremal_graph_theory/liu_meng_2026_disproof_el_zahar_erdos_conjecture
desc: |
  Liu and Meng claim graphs of arbitrarily large girth and chromatic
  number with no anticomplete pair in which each set needs seven colors.
license: reserved
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# extremal_graph_theory/liu_meng_2026_disproof_el_zahar_erdos_conjecture

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/liu_meng_2026_disproof_el_zahar_erdos_conjecture/theorem_1|theorem_1]]: For any $d\ge1$ and $g\ge4$, Liu and Meng claim a graph of chromatic
number at least $d$ and girth at least $g$ in which each anticomplete
pair has a side of chromatic number at most six.

***

Chenghua Liu and Boning Meng, *A disproof of the El-Zahar–Erdős
conjecture*, [arXiv:2611.24735v1](https://arxiv.org/abs/2611.24735v1),
submitted 18 November 2026.

**Digest.** The authors use random edges between ordered blocks to make
one side of each anticomplete pair colorable with six colors. Their
[[extremal_graph_theory/liu_meng_2026_disproof_el_zahar_erdos_conjecture/theorem_1|Theorem 1]]
also requires high girth, which they obtain by deleting vertices on
short cycles. They credit GPT-6.2 Astra with help on the construction
and proof (p. 4).

**License.** The arXiv record linked above, read on 2026-12-20, gives
arXiv's nonexclusive distribution license. No file of this source is held.

**Read status.** Claims checked for Theorem 1 on p. 1 of the PDF. The
proof was read for structure, without verification.

**Bears on.** The theorem would disprove
[[../wiki/problems/extremal_graph_theory/E1111/_index|Problem 1111]]
at $t=3$, $c=7$. The
[[extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/erdos_1111|Lean adaptation by Tokengrinder]]
uses $t=4$ instead.
