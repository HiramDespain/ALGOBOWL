from MapGraph import MapGraph
from Verifier import Verifier


base = MapGraph("AllInputs/input_group1167.txt")
soln = MapGraph("AllOutputs/output_group1167.txt", base)

#base = MapGraph("AllInputs/input_group1165.txt")
#soln = MapGraph("AllOutputs/output_group1165.txt", base)

print(Verifier.verify_graph(base, soln))
print(soln._usedWalls)

##base = MapGraph("AllInputs/input_group1166.txt")
##soln = MapGraph("AllOutputs/output_group1166.txt", base)

##print(Verifier.verify_graph(base, soln))
##print(soln._usedWalls)
