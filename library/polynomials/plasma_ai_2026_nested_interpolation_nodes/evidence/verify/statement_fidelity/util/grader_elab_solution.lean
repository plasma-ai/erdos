import Solution

/-!
# Grader's elaboration probe, `Solution` side

Prints, with every implicit argument, instance, universe and full name shown, the elaborated
type of `Erdos1132.nested_unbounded_excess` and the elaborated body of `Erdos1132.lebesgue` in
the environment of `Solution.lean`, which also loads the development's unread modules. Its twin,
`grader_elab_challenge.lean`, prints the same in the environment of `Challenge.lean`; the two
outputs are compared line for line.
-/

set_option pp.all true

#check @Erdos1132.nested_unbounded_excess
#print Erdos1132.lebesgue
