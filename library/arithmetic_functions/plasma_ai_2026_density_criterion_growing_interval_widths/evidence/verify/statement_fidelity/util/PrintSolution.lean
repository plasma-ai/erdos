import Solution

/-!
Prints, with every implicit argument, instance and full constant name shown, the
six definitions and the types of the eight target theorems as `Solution.lean`
and the statement module it imports state them. `PrintChallenge.lean` prints the
same list from `Challenge.lean`; identical output means the two files state the
same propositions.
-/

set_option pp.all true

#print Erdos122.DensityZero
#print Erdos122.hits
#print Erdos122.Admissible
#print Erdos122.Clustering
#print Erdos122.obstructions
#print Erdos122.Criterion
#check @Erdos122.width_classification
#check @Erdos122.omega_not_clustering
#check @Erdos122.big_omega_not_clustering
#check @Erdos122.totient_not_clustering
#check @Erdos122.sigma_not_clustering
#check @Erdos122.tau_not_clustering
#check @Erdos122.exists_clustering_below
#check @Erdos122.monotone_not_clustering
