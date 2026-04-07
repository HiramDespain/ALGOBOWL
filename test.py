from MapGraph import MapGraph
from Verifier import Verifier


base = MapGraph("AllInputs/input_group1193.txt")
soln = MapGraph("AllOutputs/output_group1193.txt", base)

print(Verifier.verify_graph(base, soln))
print(soln._usedWalls)

base = MapGraph("AllInputs/input_group1188.txt")
soln = MapGraph("AllOutputs/output_group1188.txt", base)

print(Verifier.verify_graph(base, soln))
print(soln._usedWalls)
