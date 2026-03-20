from MapGraph import MapGraph
from Verifier import Verifier

solved = MapGraph("TestInputs/st1.in")
solved.printPortals()
empty = MapGraph("TestInputs/ut1.in")


Verifier.verify_graph(empty, solved)
'''
testgraph = MapGraph("TestInputs/st1.in")

MapGraph("TestInputs/ut1.in")
'''
