from MapGraph import MapGraph
from Verifier import Verifier
from networkx import *


<<<<<<< HEAD
base = MapGraph("AllInputs/input_group1204.txt")
soln = MapGraph("AllOutputs/output_group1204.txt", base)
=======
base = MapGraph("AllInputs/input_group1177.txt")
soln = MapGraph("AllOutputs/output_group1177.txt", base)
>>>>>>> 54cb82c05dad9e61843f2bd9126fb6a4d36a18e6


#base = MapGraph("better.txt")
#soln = MapGraph("better.txt", base)

#base = MapGraph("AllInputs/input_group1165.txt")
#soln = MapGraph("AllOutputs/output_group1165.txt", base)

print(Verifier.verify_graph(base, soln))
print(soln._usedWalls)

##base = MapGraph("AllInputs/input_group1166.txt")
##soln = MapGraph("AllOutputs/output_group1167.txt", base)

##print(Verifier.verify_graph(base, soln))
##print(soln._usedWalls)
