import Challenge

-- Prints every definition the five targets reach and the five target statements, fully
-- elaborated, in the environment of `Challenge.lean`. `print_solution.lean` is this file
-- with `import Solution` instead; the two outputs are compared with `diff`.
set_option pp.all true

#print Erdos535.NoConstantPairwiseGcdCoprimeSubsets
#print Erdos535.AllBigOmega
#print Erdos535.f
#print Erdos535.Uniform
#print Erdos535.SunflowerFree
#print Erdos535.baseCandidates
#print Erdos535.optimalBase
#print Erdos535.normalizedLog
#print Erdos535.strongExtremal
#check @Erdos535.erdos_535
#check @Erdos535.erdos_535_sharp
#check @Erdos535.erdos_535.variants.sunflower_strong
#check @Erdos535.erdos_535_strong_sharp
#check @Erdos535.erdos_535_strong_explicit
