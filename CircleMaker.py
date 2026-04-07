from MapGraph import *
import sys
import math

class CircleMaker:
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
            
    def __init__(self, inFile):

        self._width: int #columns
        self._height: int #rows
        self._maxWalls: int
        self._usedWalls: int = 0 #used to verify they don't have too many walls
        self._prepTable: list[list[str]]
        self._portalMap: dict[tuple[int, int], tuple[int, int]] = {}
        self._portalCount: int = 0
        self._horseLoc: tuple[int, int]
        self._plainCount: int = 0
        self._score: int

        with open(inFile, 'r') as file:

            #get first line
            self._maxWalls: int = int(file.readline().strip())
            self._width, self._height = map(int, file.readline().split())
            self._prepTable = [["" for _ in range(self._width)] for _ in range(self._height)]
            
            #read from file into the prep table, yay!!
            for rowNum in range(self._height):
                rowContent = file.readline() 
                if len(rowContent) - 1 != self._width:

                    #make sure the rows aren't too long
                    print(f"bad row, too long: \"{rowContent}\" has length of {len(rowContent)}, expected length: {self._width}")
                    sys.exit(1)

                for columnNum in range(self._width):
                    tileType = rowContent[columnNum] #find the type of the tile

                    if tileType in self._key: #check if the tiletype is a tiletype
                        self._prepTable[rowNum][columnNum] = tileType
                        if tileType == WALL: #WALL and things come from MapGraph
                            self._prepTable[rowNum][columnNum] = WALL
                    if tileType == HORSE:
                        self._horseLoc = (rowNum, columnNum)
                    if tileType == PLAIN:
                        self._plainCount += 1
                    else: #if it is invalid, say smth
                        print(f"bad tile type: {tileType} at {columnNum}, {rowNum}")
                        sys.exit(1)
        
            #Thanks for the code Judith!
            usedPortals: set[tuple[int,int]] = set()
            try:
                self._portalCount = int(file.readline().strip())

            except ValueError:
                print(f"portal count not found, instead was {ValueError}")
            for _ in range(self._portalCount):
                r1, c1, r2, c2 = map(int, file.readline().split())

                p1 = (r1,c1)
                p2 = (r2,c2)

                if p1 in usedPortals or p2 in usedPortals:
                    raise ValueError(f"Duplicate coordinates detected {p1} or {p2}")
                
                usedPortals.add(p1)
                usedPortals.add(p2)

                self._portalMap[p1] = p2
                self._portalMap[p2] = p1
            #may as well check if their file is too long
            if line := file.read():
                print(f"Extra Lines in inputfile: {line}")
                sys.exit(1)
    
    '''
    This radius needs to be used to "steer" the placement of walls, we will follow the water when we can
    but, we want to try to return to the start 
    '''
    def calcRadius(self) -> float:
        wallsLeft: int = self._maxWalls - self._usedWalls
        plainDensity: float = self._plainCount/(self._width * self._height)
        
        #vague radius??? This math may need to be improved/partially randomized. 
        radius: int = math.floor(wallsLeft/(2 * math.pi * plainDensity))

        return radius
    
    '''
    This will be partially randomized, but should mostly return a direction that goes in a circle. 
    '''
    #currentTile, PrevTile, maybe other things, but I think the randomization parameters can be stored in the solver
    def getStepOptions(self, currTile):
        



    def chooseStep(self, currTile, prevTile):



    def solve(self):





CircleMaker("okay.txt")
