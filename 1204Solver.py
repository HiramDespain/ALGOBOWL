from MapGraph import *


mg = MapGraph("AllInputs/input_group1204.txt")

toRemove = []

for edge in mg._graph.edges:
    n1type = mg._graph.nodes[edge[0]].get("type")
    n2type = mg._graph.nodes[edge[1]].get("type")

    if (n1type == PLAIN and (n2type == BEES or n2type == CHERRY) ) or (n2type == PLAIN and (n1type == BEES or n1type == CHERRY) ):
        toRemove.append(edge)

for edge in toRemove:
    mg._graph.remove_edge(edge[0], edge[1])


        



        
