import Challenge

/-!
# Grader's elaboration probe, `Challenge` side

Prints, with every implicit argument, instance, universe and full name shown, the elaborated
type of `Erdos1132.nested_unbounded_excess` and the elaborated body of `Erdos1132.lebesgue` in
an environment that holds only `Challenge.lean` and the Mathlib modules it imports. Its twin,
`grader_elab_solution.lean`, prints the same in the environment of `Solution.lean`; the two
outputs are compared line for line.
-/

set_option pp.all true

#check @Erdos1132.nested_unbounded_excess
#print Erdos1132.lebesgue
