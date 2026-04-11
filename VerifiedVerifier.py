from collections import deque

HORSE = 'H'
BEES = 'b'
APPLE = 'a'
CHERRY = 'c'
WATER = '#'
PLAIN = '.'
WALL = 'W'
PORTAL = 'p'

tileTypes: list[str] = [
    HORSE,
    BEES,
    APPLE,
    CHERRY,
    WATER,
    PLAIN,
    WALL,
    PORTAL
]

tileValues: dict[str, int] = {
    HORSE: 1,
    BEES: -4,
    APPLE: 11,
    CHERRY: 4,
    PLAIN: 1, 
    PORTAL: 1
}


class verVer:
    def __init__(self, inputFile: str , outputFile: str): 
        self._inFile: str = inputFile
        self._outFile: str = outputFile
        self._wallCount: int = 0
        self._wallMax: int = 0
        self._portalLocs: dict[tuple[int, int], tuple[int, int]]
        self._inGrid: list[list[str]]
        self._outGrid: list[list[str]]
        self._claimedScore: int
        self._trueScore: int
        self._inDims: tuple
        self._outDims: tuple
        self._horseLoc: tuple[int, int]


    def runVerifier(self) -> bool: # do All
        if not self._readIn():
            return False
        if not self._readOut():
            return False

        invalidSoln = False
        invalidSoln += not self._verDims() 
        invalidSoln += not self._verTilePlace()
        invalidSoln += not self._verPortals()
        invalidSoln += not self._verEnclosed()
        invalidSoln += not self._verScore()

        return not invalidSoln
        
        

    def _readIn(self) -> bool: # read in input
        with open(self._inFile, 'r') as inFile:
            line: str = ''
            try:
                line = inFile.readline().strip()
                self._maxWalls = int(line)
            except:
                print(f"this can't be parsed as an int {line}, Stopping parse")
                return False

            try:
                line = inFile.readline().strip()
                self._inDims = tuple(line.split())
            except:
                print(f"{line}: cannot be read as a pair of ints")
                return False

            lastLineLoc: int = inFile.tell()
            lastLineLength: int = 10000000000
            rowCount: int = 0
            while line := inFile.readline().strip():
                self._inGrid.append([])

                if len(line) < lastLineLength:
                    inFile.seek(lastLineLoc)
                    break

                if len(line) != self._inDims[1]:
                    print(f"row {rowCount} has an issue, {line} is not of correct length.")
                    return False

                colCount: int  = 0
                for c in line:
                    self._inGrid[rowCount].append(c)
                    if c is WALL:
                        self._wallCount += 1
                    if c is HORSE:
                        self._horseLoc = (rowCount, colCount)
                    if c not in tileTypes:
                         print(f"{c} is not a valid tile types, occurred at {rowCount}, {colCount}")
                    colCount += 1

                rowCount += 1
                lastLineLoc = len(line)
                lastLineLoc = inFile.tell()

            while line := inFile.readline().strip():
                try: 
                    portalOneRow, portalOneCol, portalTwoRow, portalTwoCol = map(int, line.split())
                    #add check to see if portal is duped?
                    self._portalLocs.update({(portalOneRow, portalOneCol): (portalTwoRow, portalTwoCol)})
                    self._portalLocs.update({(portalTwoRow, portalTwoCol): (portalOneRow, portalOneCol)})
                except:
                    print(f"Something is wrong with the portal line {line}")
        return True

        
    def _readOut(self) -> bool: #read in output
        with open(self._outFile, 'r') as outFile:
            line: str = ''
            try:
                line = outFile.readline().strip()
                self._claimedScore = int(line)
            except:
                print(f"this (SCORE) can't be parsed as an int {line}, Stopping parse")
                return False
            
            lastLineLoc: int = outFile.tell()
            lastLineLength: int = 10000000000
            rowCount: int = 0
            while line := outFile.readline().strip():
                self._outGrid.append([])

                if len(line) < lastLineLength:
                    outFile.seek(lastLineLoc)
                    break

                if len(line) != self._inDims[1]:
                    print(f"row {rowCount} has an issue, {line} is not of correct length.")
                    return False

                colCount: int  = 0
                for c in line:
                    self._outGrid[rowCount].append(c)
                    if c is WALL:
                        self._wallCount += 1
                    if c is HORSE:
                        self._horseLoc = (rowCount, colCount)
                    if c not in tileTypes:
                         print(f"{c} is not a valid tile types, occurred at {rowCount}, {colCount}")
                    colCount += 1

                rowCount += 1
                lastLineLoc = len(line)
                lastLineLoc = outFile.tell()

        return True

    def _verEnclosed(self) -> bool: # out
        reachables: set = self.reachableTiles()
        for reach in reachables:
            if self.tileIsPerimeter(reach):
                return False 
        return True 
        

    def _verScore(self) -> bool: #out
        self._getScore()
        if self._claimedScore != self._trueScore:
            print(f"scores don't match; claimed score is {self._claimedScore}; actual score in {self._trueScore}")
            return False
        return True

    def _getScore(self):
        reachable: set = self.reachableTiles()
        total = 0
        for r, c in reachable:
            tile = self._outGrid[r][c] #char at position (r,c)
            if tile == WALL:
                tile = PLAIN 
            total += tileValues[tile]
        self._trueScore = total

    def inBounds(self, row, col, rows, cols): # don't let BFS move off the board
            return (0 <= row < rows) and (0 <= col < cols)
    
    def isPerimeter(self, row, col, rows, cols):
        return row == 0 or col == 0 or row == rows-1 or col == cols-1
    
    def tileIsPerimeter(self, tile):
        return self.isPerimeter(tile[0], tile[1], self._outDims[0], self._outDims[1])
    
    def isWalkable(self, tile):
        tileType = self._outGrid[tile[0]][tile[1]]
        if tileType == WALL:
            return False
        if tileType == WATER:
            return False
        return True

    def reachableTiles(self):
        rows = self._outDims[0]
        cols = self._outDims[1]
        grid = self._outGrid
        horsePos = self._horseLoc
        portalMap = self._portalLocs

        visited = set()
        queue = deque()

        visited.add(horsePos)
        queue.append(horsePos)

        while queue:
            currentRow, currentCol = queue.popleft() 
            directions = ["up", "down", "left", "right"]
            newRow: int = 0
            newCol: int = 0
            for direction in directions:
                if direction == "up":
                    newRow = currentRow - 1
                    newCol = currentCol
                elif direction == "down":
                    newRow = currentRow + 1
                    newCol = currentCol
                elif direction == "left":
                    newRow = currentRow
                    newCol = currentCol - 1
                elif direction == "right":
                    newRow = currentRow
                    newCol = currentCol + 1
            
                #bound checking
                if not self.inBounds(newRow, newCol, rows, cols):
                    continue
                newPos = (newRow, newCol)

                if newPos in visited:
                    continue

                if not self.isWalkable(newPos):
                    continue

                visited.add(newPos)
                queue.append(newPos)

            #if current tile is portal, visit its pair
            currentPos = (currentRow, currentCol)
            if currentPos in portalMap:
                pairedPortal = portalMap[currentPos]

        return visited

    def _verPortals(self) -> bool: #ran on input
        goodPortals: bool = True
        for portalRow, portalCol in self._portalLocs.keys():
            if self._inGrid[portalRow][portalCol] != PORTAL:
                print(f"As per the input file, there should be a portal at ({portalRow}, {portalCol}), but there is not.")
                goodPortals = False
        return goodPortals


    def _verTilePlace(self) -> bool: # input and out
        if not self._verDims():
            print("cannot check tile placement, bad dims")
            return False
        goodPlacements: bool = True
        for row in range(self._inDims[0]):
            for col in range(self._inDims[1]):
                inTile: str = self._inGrid[row][col]
                outTile: str = self._outGrid[row][col]
                if inTile != outTile:
                    if (inTile == PLAIN and outTile == WALL) or (inTile == WALL and outTile == PLAIN):
                        continue
                    else:
                        print(f"There is a bad tile at loc: ({row}, {col}); Input has {inTile}, Output has {outTile}")
                        goodPlacements = False
        return goodPlacements


    def _verDims(self) -> bool: # input and out 
        if self._inDims != self._outDims:
            print(f"Dims don't match {self._inDims}, {self._outDims}")
            return False
        return True
