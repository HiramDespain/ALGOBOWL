import igraph as ig
import networkx as nx
import MapGraph
import Verifier


#convert to igraph, run leiden to detect communities

#make certain edges the only "cuttable ones"
#make sure exit is it's own community

#Id community with horse attached

#prioritize including large communities (wall count very important here)

#maybe some naive algo to figure this part out? because the problem should've been simplified

#mst????? (# of connections b/w communities are edge weights)

#or maybe sim annealing? to do this somehow?
'''
class CommieSolve:
    
    def netxToIgraph(self, nGraph: nx.MultiGraph):
'''
