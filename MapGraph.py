from networkx import *
import sys

'''
NOTE:
    - "horse" will always be the psuedo start node 
    - "exit"  will always be the psuedo end node (this will connect to all edge nodes)
'''
HORSE = 'H'
BEES = 'B'
APPLE = 'A'
CHERRY = 'C'
WATER = '='
PLAIN = '#'
WALL = 'W'

class MapGraph:
#b.c you can have two of the same portal next to each other
    _key: dict[str, str] = {
        HORSE: 'horse',
        BEES: 'bees',
        APPLE: 'apple',
        CHERRY: 'cherry',
        WATER: 'water', 
        PLAIN: 'plain',
        WALL: 'wall'
        #portals will be stored as the same node (so they will have a ton of connections)
    }

    def __init__(self, inFile):
        self._width: int
        self._height: int
        self._maxWalls: int
        self._usedWalls: int = 0
        self._portalPairs: dict[int, list[tuple[int, int]]] = {}
        self._prepTable: list[list[str]]
        self._graph: MultiGraph = MultiGraph() 

        with open(inFile, 'r') as file:

            #get first line
            self._width, self._height, self._maxWalls = map(int, file.readline().split())
            self._prepTable = [["" for _ in range(self._width)] for _ in range(self._height)]
            
            #read in maze nodes
            for rowNum in range(self._height):
                rowContent = file.readline() #depending on how the file is formatted, this may need to be tokenized
                for columnNum in range(self._width):
                    tileType = rowContent[columnNum] #find the type of the tile

                    if tileType in self._key: #check if the tiletype is a tiletype
                        if tileType == WALL:
                            self._usedWalls += 1

                        self._prepTable[rowNum][columnNum] = tileType
                    else: 
                        try:
                            portalNumber = int(tileType) #if the tile info doesn't match the above, it should be a portal
                            self._prepTable[rowNum][columnNum] = tileType
                            self._portalPairs.setdefault(portalNumber, []).append((columnNum, rowNum))

                        except ValueError: #if this is triggered, it was not a number
                            print(f"bad tile type: {tileType} at {columnNum}, {rowNum}")
                            sys.exit(1)

            #verify portal linkage:
            for pair in self._portalPairs.values(): #if any of the pairs are not actually pairs, exit
                if len(pair) != 2:
                    print(f"uneven portal pair: {pair}")
                    sys.exit(1)

            self._graph.add_node("exit")
            self._graph.add_node("horse")

            #EDGES

            #std edges

            '''
            I absolutely hate the logic below :(
            it makes me not happy. I couldn't find a better way to do this 
            '''

            #row major order, will only try to connect to the tile below and to the left
            for rowNum in range(self._height):
                for colNum in range(self._width):
                    tileType = self._prepTable[rowNum][colNum] 
                    tileLoc = (rowNum, colNum)
                    if tileType != WALL and tileType != WATER: #those of not these types can't have connections 
                        self._graph.add_node(tileLoc, type=tileType)
                        if tileType == HORSE:
                            self._graph.add_edge(tileLoc, "horse")
                        if rowNum == 0 or colNum == 0 or rowNum == self._height - 1 or colNum == self._width - 1:
                            self._graph.add_edge(tileLoc, "exit")
                            

                        #the below are in try brackets b/c I didn't want to do checks to see if it is out of range
                        #do right connection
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
            
            #portal edges
            for pair in self._portalPairs.values():
                self._graph.add_edge(pair[0], pair[1])


            for node in self._graph.nodes(data=True):
                print (*node)

            for edge in self._graph.edges():
                print(*edge)
