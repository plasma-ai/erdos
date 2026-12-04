import Erdos561

/-!
# The solution: Robert Leshner's theorem

This file is not part of the author's repository. It is the solution module that Comparator
checks against `Challenge.lean`, and the module that the kernel replay and the axiom print import.

It declares nothing. It imports the author's library, whose root module `Erdos561.lean` declares
`Erdos561.erdos_561` at line 104, the name under which formal-conjectures states the problem.
Comparator matches constants by name, so the constant it checks against the challenge is the
author's theorem itself, with the type Lean gave it in the author's file, and no restatement
stands between the two.
-/
