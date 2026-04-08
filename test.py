from MapGraph import MapGraph
from Verifier import Verifier


base = MapGraph("AllInputs/input_group1204.txt")
soln = MapGraph("AllOutputs/output_group1204.txt", base)

print(Verifier.verify_graph(base, soln))
print(soln._usedWalls)

##base = MapGraph("AllInputs/input_group1166.txt")
##soln = MapGraph("AllOutputs/output_group1166.txt", base)

##print(Verifier.verify_graph(base, soln))
##print(soln._usedWalls)
