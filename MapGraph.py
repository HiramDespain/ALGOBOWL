from networkx import *
from typing import Self, Optional
#import networkx
import sys
import math

import networkx
from numpy import intersect1d

'''
NOTE:
    - "horse" will always be the psuedo start node 
    - "exit"  will always be the psuedo end node (this will connect to all edge nodes)
'''
HORSE = 'H'
BEES = 'b'
APPLE = 'a'
CHERRY = 'c'
WATER = '#'
PLAIN = '.'
WALL = 'W'
PORTAL = 'p'

class MapGraph:
    _key: dict[str, str] = { #tbh, not entirely sure why I chose to use a dictionary at all, I don't think there is a good reason
        HORSE: 'horse',
        BEES: 'bees',
        APPLE: 'apple',
        CHERRY: 'cherry',
        WATER: 'water', 
        PLAIN: 'plain',
        WALL: 'wall',
        PORTAL: 'portal'
    }

    def printPortals(self):
        for portalOne, portalTwo in self._portalPairs:
            print(portalOne, end="")
            print(self._prepTable[portalOne[0]][portalOne[1]])
            print(portalTwo, end="")
            print(self._prepTable[portalTwo[0]][portalTwo[1]])
            print("")
            
    def __init__(self, inFile, base: Optional[Self] = None):

        self._width: int #columns
        self._height: int #rows
        self._maxWalls: int
        self._usedWalls: int = 0 #used to verify they don't have too many walls
        self._prepTable: list[list[str]]
        self._betweenPr: list[float]
        self._coordList: list[tuple[int, int]]
        self._graph: MultiGraph = MultiGraph()
        self._portalPairs: list[tuple[tuple[int, int], tuple[int, int]]] = []
        self._score: int
        self._wallLocs: set[tuple[int, int]] = set()

        with open(inFile, 'r') as file:

            #get first line
            if not base:
                self._maxWalls: int = int(file.readline().strip())
                self._height, self._width = map(int, file.readline().split())
            if base:
                self._maxWalls = base._maxWalls
                self._width = base._width
                self._height = base._height
                self._score = int(file.readline().strip())
            self._prepTable = [["" for _ in range(self._width)] for _ in range(self._height)]
            
            #read from file into the prep table, yay!!
            for rowNum in range(self._height):
                rowContent = file.readline() 
                for columnNum in range(self._width):
                    tileType = rowContent[columnNum] #find the type of the tile

                    if tileType in self._key: #check if the tiletype is a tiletype
                        if tileType == WALL:
                            self._usedWalls += 1
                            self._wallLocs.add((rowNum, columnNum))
                        #if tileType == PORTAL:
                        #print(rowNum, columnNum)

                        self._prepTable[rowNum][columnNum] = tileType

                    else: #if it is invalid, say smth
                        print(f"bad tile type: {tileType} at {columnNum}, {rowNum}; rc: {rowContent}")
                        sys.exit(1)

            '''
            I absolutely hate the logic below :(
            it makes me not happy. I couldn't find a better way to do this 
            '''
            

            '''
            ADD NODES AND EDGES TO GRAPH
            '''
            #woo, psuedo nodes
            self._graph.add_node("exit")
            self._graph.add_node("horse")

            #row major order, will only try to connect to the tile below and to the left
            for rowNum in range(self._height):
                for colNum in range(self._width):
                    tileType = self._prepTable[rowNum][colNum] 
                    tileLoc = (rowNum, colNum)
                    if tileType == WALL:
                        self._graph.add_node(tileLoc, type=tileType)
                    if tileType != WALL and tileType != WATER: #those of not these types can't have connections 
                        self._graph.add_node(tileLoc, type=tileType)

                        if tileType == HORSE: #add edge btw horse and psuedo horse node 
                            self._graph.add_edge(tileLoc, "horse")

                        if rowNum == 0 or colNum == 0 or rowNum == self._height - 1 or colNum == self._width - 1:
                            self._graph.add_edge(tileLoc, "exit") #connect edges to the psuedo exit node
                            

                        #the below are in try brackets b/c I didn't want to do checks to see if it is out of range
                        #do right connection

                        '''
                        okay so the try except statements below are because I was too lazy change things so it won't create out of bounds errors
                        basically it will try to access beyond the table on the right and bottom sides when attempting to connect to adjacent tiles
                        if that doesn't make sense just lmk
                        '''
                        try:
                            rightType = self._prepTable[rowNum][colNum + 1]
                            rightLoc = (rowNum, colNum + 1)
                            if rightType != WALL and rightType != WATER:
                                self._graph.add_edge(tileLoc, rightLoc)

                        except IndexError: 
                            '''to be expected'''

                        #do down connection
                        try:
                            downType = self._prepTable[rowNum + 1][colNum]
                            downLoc = (rowNum + 1, colNum)
                            if downType != WALL and downType != WATER:  
                                self._graph.add_edge(tileLoc, downLoc)
                        except IndexError:
                            '''to be expected'''



            #read in portals, wooooooo!
            if not base:
                portalCount: int = int(file.readline().strip()) #get the number of portals
                for _ in range(portalCount): #read in all of the portal pair 
                    p1r, p1c, p2r, p2c = map(int, file.readline().split())
                    if self._prepTable[p1r][p1c] != 'p':
                        print(f"uhoh no portal at {p1r}, {p1c}")
                    if self._prepTable[p2r][p2c] != 'p':
                        print(f"uhoh no portal at {p2r}, {p2c}")
                    portalPair: tuple[tuple[int, int], tuple[int, int]] = ((p1r, p1c), (p2r, p2c))
                    self._portalPairs.append(portalPair)
                    self._graph.add_edge(portalPair[0], portalPair[1])
            else:
                self._portalPairs = base._portalPairs
                for portalOne, portalTwo in self._portalPairs:
                    self._graph.add_edge(portalOne, portalTwo)
    
    ''' This is for outputting a graph solution in the correct format
    '''
    def outGraphAsSoln(self, outFile):
        with open(outFile, 'w', encoding="utf-8") as oFile:
            oFile.write(str(self._score) + "\n")
            for rowNum in range(self._height):
                oFile.write("".join(self._prepTable[rowNum]) + "\n")

    ''' Used for ouputting a input in the correct format (assuming the portalpair and table are all correctly generated)
    '''
    def outGraphAsBase(self, outFile):
        with open(outFile, 'w', encoding="utf-8") as oFile:
            oFile.write(str(self._maxWalls) + "\n")
            oFile.write(str(self._height) + " " + str(self._width) + "\n")
            for rowNum in range(self._height):
                oFile.write("".join(self._prepTable[rowNum]) + "\n")
            oFile.write(str(len(self._portalPairs)) + "\n")
            if len(self._portalPairs): # If more than 0 portals
                for portal1, portal2 in self._portalPairs:
                    oFile.write(str(portal1[0]) + " " + str(portal1[1]) + " " + str(portal2[0]) + " " + str(portal2[1]) + "\n")

    def flatten(self, toFlatten: list[list[float]]) -> list[float]:
        rows = len(toFlatten)
        cols = len(toFlatten[0])
        self._coordList = [(r, c) for r in range(rows) for c in range(cols)]
        flat_weights = [toFlatten[r][c] for r, c in self._coordList]
        return flat_weights

    def calc_betweenness(self) -> None:
        btwnInfo = betweenness_centrality(self._graph)
        big: float = 0
        table: list[list[float]] = [[0 for _ in range(self._width)] for _ in range(self._height)]
        for node in btwnInfo.keys():
            if isinstance(node, tuple):
                table[node[0]][node[1]] = btwnInfo[node]
                if btwnInfo[node] > big:
                    big = btwnInfo[node]
        self._betweenPr = self.flatten(table)
        print(self._betweenPr)

        
    
#I need to do a thing where I can do a thing  

    def calc_community_edges(self) -> None:
        g = MultiDiGraph()
        high_weight = 10
        low_weight = 1
        for node_id, attrs in self._graph.nodes(data=True):
            if not isinstance(node_id, str):
                # Calculate weight based on attributes
                print(attrs)
                weight = high_weight if attrs.get("type") != PLAIN else low_weight
                # Define nodes as (ID, direction)
                print(weight)
                g.add_edge((node_id, "in"), (node_id, "out"), weight=weight)
                print(self._prepTable[node_id[0]][node_id[1]])
        for edge in g.edges(data=True):
            print(edge)
        for u, v in self._graph.edges():
            # Connect out-node of source to in-node of targeti
            g.add_edge((u, "out"), (v, "in"), weight=high_weight)
            g.add_edge((v, "out"), (u, "in"), weight=high_weight)
        #for wall in self._wallLocs:
            #if g.has_node()

        for edge in g.edges(data=True):
            print(edge)
        
        checkedComs = []
        btwEdges = []
        remainingComs = community.louvain_communities(g, resolution=.25)
        coms = remainingComs
        for com in coms[:]:
            checkedComs.append(com)
            remainingComs.remove(com)
            for compCom in remainingComs:
                # Find edges in BOTH directions
                edges = list(edge_boundary(g, com, compCom)) + \
                        list(edge_boundary(g, compCom, com))
                
                for u, v in edges:
                    # MultiDiGraph requires iterating through the keys
                    data_dict = g.get_edge_data(u, v)
                    for key in data_dict:
                        if data_dict[key].get("weight") == low_weight:
                            # Use a set to avoid adding (u,v) and (v,u) if bidirectional
                            if (u, v) not in btwEdges:
                                btwEdges.append((u, v))
        print("btw Edges")
        for edge in btwEdges:
            print(edge)
        print(len(btwEdges))
            
    

                    

