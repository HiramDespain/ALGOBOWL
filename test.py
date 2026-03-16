from MapGraph import MapGraph
from Verifier import Verifier

d = MapGraph("TestInputs/st0.in")
g = MapGraph("TestInputs/ut0.in")

print(Verifier._check_count(d))
print(Verifier._check_exit(d))
Verifier._compare_info(g, d)


Verifier.verify_graph(g, d)
'''
testgraph = MapGraph("TestInputs/st1.in")

MapGraph("TestInputs/ut1.in")
'''
