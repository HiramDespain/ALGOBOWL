from MapGraph import MapGraph
from Verifier import Verifier
from MapDisplay import *


#solved.printPortals()
##empty = MapGraph("TestInputs/ut1.in")
#rint("making soln graph")
#oln = MapGraph("TestInputs/st1.2.in", empty)

#est = MapGraph("TestInputs/ut0.in")
#isplayMap(soln._prepTable, soln._portalPairs)

##testing solution files
##option1 = MapGraph("input1.txt")
##option2 = MapGraph("input2.txt")
option3 = MapGraph("random/input3.txt")
##option4 = MapGraph("input4.txt")

##displayMap(option1._prepTable, empty)
##displayMap(option2._prepTable, empty)
displayMap(option3._prepTable, "")
##displayMap(option4._prepTable, empty)



print(Verifier.verify_graph(empty, soln))



soln.outGraphAsSoln("random/out.txt")
empty.outGraphAsBase("random/in.txt")
'''
testgraph = MapGraph("TestInputs/st1.in")

MapGraph("TestInputs/ut1.in")
'''
