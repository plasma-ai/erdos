if GAPInfo.Version <> "4.16.1" or LoadPackage("perfgrp") <> true or
   PackageInfo("perfgrp")[1].Version <> "1.0.0" then
    Error("Expected GAP 4.16.1 with PerfGrp 1.0.0");
fi;
SetPrintFormattingStatus("*stdout*",false);

Audit := function()
    local d,i,T,H,D,F,U,V,I,J,x,y,diag,solvers,G,n,q,reps,indices,
          sets,E,mask,a,b,aut,primes;
    for d in [960,1920,2160,10080,14520] do
        for i in [1..NumberPerfectGroups(d)] do
            if not (d=1920 and i=4) then
                aut := Size(AutomorphismGroup(PerfectGroup(d,i)));
                Print("AUT ",d," ",i," ",aut,"\n");
                primes := Difference(PrimeDivisors(aut),[2,3,5]);
                if d < 10080 and primes <> [] then Error("DP fails"); fi;
            fi;
        od;
    od;

    if IsomorphismGroups(PerfectGroup(60,1),AlternatingGroup(5))=fail or
       IsomorphismGroups(PerfectGroup(120,1),SL(2,5))=fail or
       IsomorphismGroups(PerfectGroup(360,1),AlternatingGroup(6))=fail then
        Error("Unexpected simple or covering group");
    fi;
    H := SymmetricGroup(5);
    T := PGL(2,7);
    U := DerivedSubgroup(H);
    V := DerivedSubgroup(T);
    D := DirectProduct(H,T);
    F := DerivedSubgroup(D);
    if Size(D) <> 40320 or Size(Centralizer(D,F)) <> 1 or
       Size(AutomorphismGroup(F)) <> Size(D) or
       IsomorphismGroups(U,AlternatingGroup(5)) = fail or
       IsomorphismGroups(V,PSL(2,7)) = fail or
       IsomorphismGroups(V,PSL(3,2)) = fail or
       IsomorphismGroups(F,PerfectGroup(10080,1)) = fail then
        Error("Wrong automorphism group or residual");
    fi;
    x := First(GeneratorsOfGroup(H),g->not g in U);
    y := First(GeneratorsOfGroup(T),g->not g in V);
    diag := ClosureGroup(F,Image(Embedding(D,1),x)*Image(Embedding(D,2),y));
    I := Image(IsomorphismPermGroup(SL(2,7)));
    J := DirectProduct(U,I);
    if IsomorphismGroups(J,PerfectGroup(20160,1)) = fail then
        Error("Wrong double cover");
    fi;
    solvers := [J,DirectProduct(F,CyclicGroup(IsPermGroup,2)),
                DirectProduct(H,V),DirectProduct(U,T),diag,
                DirectProduct(F,CyclicGroup(IsPermGroup,3))];
    for a in [1..6] do
        G := solvers[a];
        n := Size(G);
        if a=1 then
            q := 1;
            if DerivedSubgroup(G) <> G then Error("Not perfect"); fi;
        else
            q := n/Size(F);
            if not q in [2,3] or IsomorphismGroups(DerivedSubgroup(G),F)=fail then
                Error("Wrong extension");
            fi;
        fi;
        reps := List(ConjugacyClassesSubgroups(G),Representative);
        indices := List(reps,R->Index(G,R));
        if Number(indices,t->t=q) <> 1 then Error("Multiple prime index"); fi;
        Print("GROUP ",a," ",n," ",q," ",Length(reps),"\n");
        E := Filtered([1..Length(reps)],j->indices[j] > q);
        for i in E do
            if a=1 then
                mask := Number([1],k->IsSubgroup(reps[i],Image(Embedding(J,k)))) +
                        2*Number([2],k->IsSubgroup(reps[i],Image(Embedding(J,k))));
            else
                mask := 0;
            fi;
            Print("REP ",i," ",indices[i]," ",mask,"\n");
        od;
        sets := List(reps,R->AsSet(R));
        for i in E do
            for b in E do
                if i<b and indices[i] <> indices[b] and n mod (indices[i]*indices[b]) = 0 and
                   Length(Intersection(sets[i],sets[b]))*indices[i]*indices[b] = n then
                    Print("BAN ",i," ",b,"\n");
                fi;
            od;
        od;
    od;
end;;
Audit();
Print("FINISHED\n");
QUIT;
