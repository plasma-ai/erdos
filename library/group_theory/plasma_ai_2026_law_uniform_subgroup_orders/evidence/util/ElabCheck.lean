import Challenge

set_option pp.all true in
#print Erdos1163.fraction

set_option pp.all true in
#print Erdos1163.goodOrder

set_option pp.all true in
#print Erdos1163.exponentCenter

set_option pp.all true in
#print Erdos1163.attainableOrders

set_option pp.all true in
#print Erdos1163.logCount

set_option pp.all true in
#print Erdos1163.orderModelProbability

set_option pp.numericTypes true in
#print Erdos1163.orderModelProbability

example (R : ℕ) :
    (letI : AddCommGroup (ZMod 2) := Ring.toAddCommGroup
     Submodule (ZMod 2) (Fin R → ZMod 2)) =
    Submodule (ZMod 2) (Fin R → ZMod 2) := rfl
