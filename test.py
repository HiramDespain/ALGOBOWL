from MapGraph import MapGraph
from Verifier import Verifier
from MapDisplay import *


#solved.printPortals()
empty = MapGraph("TestInputs/ut1.in")
print("making soln graph")
soln = MapGraph("TestInputs/st1.2.in", empty)

test = MapGraph("TestInputs/ut0.in")
displayMap(soln._prepTable, soln._portalPairs)



print(Verifier.verify_graph(empty, soln))



soln.outGraphAsSoln("out.txt")
empty.outGraphAsBase("in.txt")
'''
testgraph = MapGraph("TestInputs/st1.in")

MapGraph("TestInputs/ut1.in")
'''


