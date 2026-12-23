# Check the six refined cases using transitivity on right cosets.
if GAPInfo.Version <> "4.16.1" or LoadPackage("perfgrp") <> true or
   PackageInfo("perfgrp")[1].Version <> "1.0.0" then
    Error("Expected GAP 4.16.1 with PerfGrp 1.0.0");
fi;
SetPrintFormattingStatus("*stdout*",false);
for n in SizesPerfectGroups() do
    if n > 40319 then break; fi;
    if n > 1 then Print("ORDER ",n," ",NumberPerfectGroups(n),"\n"); fi;
od;

# Pull the three subgroups back from the outer group.
core := PerfectGroup(10080,1);;
aut := DirectProduct(SymmetricGroup(5),PGL(2,7));;
inn := DerivedSubgroup(aut);;
if Size(Centralizer(aut,inn)) <> 1 or Size(AutomorphismGroup(core)) <> Size(aut)
   or IsomorphismGroups(core,inn) = fail then Error("Conjugation"); fi;
quotient := NaturalHomomorphismByNormalSubgroup(aut,inn);;
outer := Image(quotient);;
if Size(outer) <> 4 or Exponent(outer) <> 2 then Error("Outer order"); fi;
groups := List(Filtered(AllSubgroups(outer),H->Size(H)=2),H->PreImage(quotient,H));;
Append(groups,[PerfectGroup(20160,1),
               DirectProduct(core,CyclicGroup(IsPermGroup,2)),
               DirectProduct(core,CyclicGroup(IsPermGroup,3))]);;

CheckOrbits := function(G)
    local reps,n,q,d,i,j,r;
    n := Size(G);
    q := Index(G,DerivedSubgroup(G));
    reps := List(ConjugacyClassesSubgroups(G),Representative);
    d := List(reps,H->Index(G,H));
    SortParallel(d,reps);
    Print("GROUP ",Length(d)," ",n," ",q,"\n");
    for i in [1..Length(d)] do
        if d[i] <= q then continue; fi;
        Print("INDEX ",i," ",d[i],"\n");
        # Skip pairs for which transitivity is impossible by orbit size.
        if d[i]^2 >= n then continue; fi;
        r := RightCoset(reps[i],One(G));
        for j in [i+1..Length(d)] do
            if d[i]*d[j] > n then break; fi;
            if d[i] <> d[j] and n mod (d[i]*d[j]) = 0 and
               Length(Orbit(reps[j],r,OnRight)) = d[i] then
                Print("EDGE ",i," ",j,"\n");
            fi;
        od;
    od;
end;;
for g in groups do CheckOrbits(g); od;
Print("END\n");
QUIT;
