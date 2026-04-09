from MapGraph import MapGraph
from Verifier import Verifier
from networkx import *


<<<<<<< HEAD
base = MapGraph("AllInputs/input_group1176.txt")
soln = MapGraph("AllOutputs/output_group1176.txt", base)
=======
base = MapGraph("AllInputs/input_group1173.txt")
soln = MapGraph("AllOutputs/output_group1173.txt", base)
>>>>>>> f0dfc3834486b5d254ec2fd7d75794fe7026ed52


#base = MapGraph("AllInputs/input_group1192.txt")
#soln = MapGraph("AllOutputs/output_group1192.txt", base)

#base = MapGraph("AllInputs/input_group1165.txt")
#soln = MapGraph("AllOutputs/output_group1165.txt", base)

print(Verifier.verify_graph(base, soln))
print(soln._usedWalls)

##base = MapGraph("AllInputs/input_group1166.txt")
##soln = MapGraph("AllOutputs/output_group1167.txt", base)

##print(Verifier.verify_graph(base, soln))
##print(soln._usedWalls)
