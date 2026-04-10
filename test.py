from MapGraph import MapGraph
from Verifier import Verifier
from networkx import *

base = MapGraph("AllInputs/input_group1205.txt")

base = MapGraph("AllInputs/input_group1185.txt")
soln = MapGraph("AllOutputs/output_group1185.txt", base)

#base = MapGraph("AllInputs/input_group1170.txt")
#soln = MapGraph("AllOutputs/output_group1170.txt", base)
#base = MapGraph("AllInputs/input_group1227.txt")
#soln = MapGraph("AllOutputs/output_group1227.txt", base)

#soln = MapGraph("random/please.txt", base)


#base = MapGraph("better.txt")
#soln = MapGraph("better.txt", base)

#base = MapGraph("AllInputs/input_group1165.txt")
soln = MapGraph("AllOutputs/output_group1205.txt", base)

soln = MapGraph("random/please.txt", base)

print(Verifier.verify_graph(base, soln))
print(soln._usedWalls)

##base = MapGraph("AllInputs/input_group1166.txt")
##soln = MapGraph("AllOutputs/output_group1167.txt", base)

##print(Verifier.verify_graph(base, soln))
##print(soln._usedWalls)
