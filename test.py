from MapGraph import MapGraph
from Verifier import Verifier

soln = MapGraph("TestInputs/st1.in", True)

#solved.printPortals()
empty = MapGraph("TestInputs/ut1.in",  False)


print(Verifier.verify_graph(empty, soln))
'''
testgraph = MapGraph("TestInputs/st1.in")

MapGraph("TestInputs/ut1.in")
'''
