if GAPInfo.Version <> "4.16.1" or LoadPackage("perfgrp") <> true or
   PackageInfo("perfgrp")[1].Version <> "1.0.0" then
    Error("Expected GAP 4.16.1 with PerfGrp 1.0.0");
fi;
SetPrintFormattingStatus("*stdout*",false);
counts := List([1..40320],NumberPerfectGroups);;
if not ForAll(counts,IsInt) or counts[1] <> 1 or
   Filtered([1..40320],n->counts[n]>0) <>
   Filtered(SizesPerfectGroups(),n->n<=40320) then
    Error("Missing catalogue orders");
fi;
all := Concatenation(List([2..40319],n->List([1..counts[n]],i->[n,i])));;
if Length(all) <> 191 then Error("Incorrect number of cores"); fi;

CatalogueRow := function(pair)
    local n,i,F,maxima,full,classes,indices;
    n := pair[1];
    i := pair[2];
    F := PerfectGroup(IsPermGroup,n,i);
    if Size(F) <> n or PerfectIdentification(F) <> pair or
       DerivedSubgroup(F) <> F then Error("Bad group"); fi;
    maxima := Set(MaximalSubgroupClassReps(F),M->Index(F,M));
    full := not (n=30720 or (n=21504 and i>=5));
    if full then
        classes := ConjugacyClassesSubgroups(F);
        indices := Difference(Set(classes,C->Index(F,Representative(C))),[1]);
        if not IsSubset(indices,maxima) then Error("Missed maximal index"); fi;
        Print(n," ",i," ",Length(classes)," ");
    else
        indices := ["-"];
        Print(n," ",i," 0 ");
    fi;
    Print(JoinStringsWithSeparator(maxima,",")," ",
          JoinStringsWithSeparator(indices,","),"\n");
end;;
for j in [1..Length(all)] do
    if (j-1) mod 4 = worker then CatalogueRow(all[j]); fi;
od;
QUIT;
