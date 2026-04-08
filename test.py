from MapGraph import MapGraph
from Verifier import Verifier


<<<<<<< HEAD
base = MapGraph("AllInputs/input_group1200.txt")
soln = MapGraph("AllOutputs/output_group1200.txt", base)
=======
base = MapGraph("AllInputs/input_group1204.txt")
soln = MapGraph("AllOutputs/output_group1204.txt", base)
>>>>>>> ea7fc0dcaafa38638b87699449a977bfd781a394

print(Verifier.verify_graph(base, soln))
print(soln._usedWalls)

##base = MapGraph("AllInputs/input_group1166.txt")
##soln = MapGraph("AllOutputs/output_group1166.txt", base)

##print(Verifier.verify_graph(base, soln))
##print(soln._usedWalls)
