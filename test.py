from MapGraph import MapGraph
from Verifier import Verifier
from networkx import *


<<<<<<< HEAD
base = MapGraph("AllInputs/input_group1201.txt")
soln = MapGraph("AllOutputs/output_group1201.txt", base)
=======
base = MapGraph("AllInputs/input_group1170.txt")
soln = MapGraph("AllOutputs/output_group1170.txt", base)
>>>>>>> 07db97f8bfb27f215a1a3d9e9744513ec95903da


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
