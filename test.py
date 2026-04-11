from MapGraph import MapGraph
from Verifier import Verifier
from networkx import *


base = MapGraph("AllInputs/input_group1163.txt")
soln = MapGraph("AllOutputs/output_group1163.txt", base)

print(Verifier.verify_graph(base, soln))
print(soln._usedWalls)
