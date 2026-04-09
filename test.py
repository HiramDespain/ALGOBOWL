from MapGraph import MapGraph
from Verifier import Verifier
from networkx import *


base = MapGraph("AllInputs/input_group1163.txt")
soln = MapGraph("AllOutputs/output_group1163.txt", base)


base.calc_community_edges()
#base = MapGraph("AllInputs/input_group1192.txt")
#soln = MapGraph("AllOutputs/output_group1192.txt", base)

#base = MapGraph("AllInputs/input_group1165.txt")
#soln = MapGraph("AllOutputs/output_group1165.txt", base)

print(Verifier.verify_graph(base, soln))
print(base._usedWalls)

##base = MapGraph("AllInputs/input_group1166.txt")
##soln = MapGraph("AllOutputs/output_group1167.txt", base)

##print(Verifier.verify_graph(base, soln))
##print(soln._usedWalls)
