import sys
import random
import math

from collections import deque
#from run_solvers import Soln

DEBUG = False

HORSE = 'H'
BEES = 'b'
APPLE = 'a'
CHERRY = 'c'
WATER = '#'
PLAIN = '.'
WALL = 'W'
PORTAL = 'p'

TILE_SCORE = {
    HORSE: 1, 
    PLAIN: 1, 
    PORTAL: 1,
    APPLE: 11, 
    BEES: -4, 
    CHERRY: 4 
}
#good
def read_input(filename):
    with open(filename, 'r') as inputFile:

        maxWalls = int(inputFile.readline().strip())
        rows, cols = map(int,inputFile.readline().split())
        grid = []
        for _ in range(rows):
            line = inputFile.readline().strip()
            row = list(line)
            grid.append(row)

        portalPairCount = int(inputFile.readline().strip())
        portalMap = {}
        usedPortals = set()
        
        for _ in range(portalPairCount):
            r1, c1, r2, c2 = map(int, inputFile.readline().split())
            
            p1 = (r1,c1)
            p2 = (r2,c2)

            if p1 in usedPortals or p2 in usedPortals:
                raise ValueError(f"Duplicate coordinates detected {p1} or {p2}")
            
            usedPortals.add(p1)
            usedPortals.add(p2)

            portalMap[p1] = p2
            portalMap[p2] = p1

    
    horsePos = None
    initialWalls = set()
    plainCells = set()
    wallSpot = set()

    for r in range(rows):
        for c in range(cols):
            tile = grid[r][c]

            if tile == HORSE:
                horsePos = (r,c)
            elif tile == WALL:
                initialWalls.add((r,c))
                wallSpot.add((r,c))
            elif tile == PLAIN: #not sure if i shoudl add it to initial or not
                plainCells.add((r,c))
                wallSpot.add((r,c))
   

    return {
        "maxWalls": maxWalls, 
        "rows": rows,
        "cols": cols,
        "grid": grid,
        "portalMap": portalMap,
        "horsePos": horsePos,
        "initialWalls": initialWalls,
        "plainCells": plainCells,
        "wallSpot": wallSpot
    }
#good
def inBounds(row,col,rows,cols): # don't let BFS move off the board
    return (0 <= row < rows) and (0 <= col < cols)
#good
def isPerimeter(row, col, rows, cols):
    return row == 0 or col == 0 or row == rows-1 or col == cols-1
#good
def tileIsPerimeter(problem, tile):
    return isPerimeter(tile[0], tile[1], problem["rows"], problem["cols"])
#good?  (refactored)
def isWalkable(tile, position, wallSet):
    if (position in wallSet) or (tile == WATER):
        return False
    return True
#good
def reachableTiles(problem, wallSet):
    rows = problem["rows"]
    cols = problem["cols"]
    grid = problem["grid"]
    horsePos = problem["horsePos"]
    portalMap = problem["portalMap"]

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
            if not inBounds(newRow, newCol, rows, cols):
                continue
            newPos = (newRow, newCol)

            if newPos in visited:
                continue

            tile = grid[newRow][newCol]

            if not isWalkable(tile, newPos, wallSet):
                continue

            visited.add(newPos)
            queue.append(newPos)

        #if current tile is portal, visit its pair
        currentPos = (currentRow, currentCol)
        if currentPos in portalMap:
            pairedPortal = portalMap[currentPos]

            if pairedPortal not in visited and pairedPortal not in wallSet:
                visited.add(pairedPortal)
                queue.append(pairedPortal)

    return visited
#good
def validSol(problem, wallSet):
    if len(wallSet) > problem["maxWalls"]:
        return False
    reachable = reachableTiles(problem, wallSet)

    for r,c in reachable:
        if isPerimeter(r,c, problem["rows"], problem["cols"]):
            return False
    return True
#good
def score(problem, wallSet):
    if not validSol(problem, wallSet):
        return  (-sys.maxsize - 1) 
    
    reachable = reachableTiles(problem, wallSet)
    total = 0

    for r, c in reachable:
        tile = problem["grid"][r][c] #char at position (r,c)
        if tile == WALL:
            tile = PLAIN  #this is not necessary but scared to takeit away
        total += TILE_SCORE[tile]
    return total


def editableCells(problem,region):
    candidates = set()
    for cell in problem["wallSpot"]:
        if inRegion(cell,region):
            candidates.add(cell)
    return candidates

'''add a region of lockedWalls which are the walls that we manually place and then we let SA run in the more dense parts of the grid to find a better solution'''
def changeWalls(problem, wallSet, region, lockedWalls):
    newWalls = set(wallSet)
    editable = editableCells(problem, region)
    addCand = list(editable - newWalls)
    remCand = list((newWalls & editable) - lockedWalls)

    possibleMoves = []

    if addCand and len(newWalls) < problem["maxWalls"]:
        possibleMoves.append("add")
    if remCand:
        possibleMoves.append("remove")

    if not possibleMoves:
        return newWalls
    
    moveType = random.choice(possibleMoves)
    if moveType == "add":
        wallToAdd = random.choice(addCand)
        newWalls.add(wallToAdd)
    elif moveType == "remove":
        wallToRemove = random.choice(remCand)
        newWalls.remove(wallToRemove)

    return newWalls

def buildLockedWalls(problem, region):
    lockedWalls = set()
    for wall in problem["initialWalls"]:
        if not inRegion(wall,region):
            lockedWalls.add(wall)
    return lockedWalls



def inRegion(cell,region):
    manueallyAddedWalls = {
        ():True
        
    }
    if region is None:
        return True
    r,c = cell
    rmin, cmin,rmax,cmax = region
    return rmin <= r <= rmax and cmin <= c <= cmax

def simulatedAnnealing(problem, initialWalls, region=None):
    currentWalls = set(initialWalls) 
    lockedWalls = buildLockedWalls(problem,region)

    currentScore = score(problem, currentWalls) 

    bestWalls = set(currentWalls)
    bestScore = currentScore

    temperature = 10000.0 #we need to be tunning this 
    coolingRate = 0.995 #this also can be modified

    while temperature > 0.1:
        proposedWalls = changeWalls(problem, currentWalls, region, lockedWalls) #i dont like the name state but i dont know what else to call it
        proposedScore = score(problem, proposedWalls) #score of the current iteration  ^^

        delta = proposedScore - currentScore

        if delta >= 0: 
            currentWalls = proposedWalls
            currentScore = proposedScore
        else:
            acceptanceProb = math.exp(delta / temperature)
            if random.random() < acceptanceProb: #accept
                currentWalls = proposedWalls
                currentScore = proposedScore

        if currentScore > bestScore: #keep track
            bestWalls = set(currentWalls)
            bestScore = currentScore

        temperature *= coolingRate
    return bestWalls, bestScore

def outputGrid(problem, wallSet):
    rows = problem["rows"]
    cols = problem["cols"]
    originalGrid = problem["grid"]

    outputGrid = []
    
    for r in range(rows):
        newRow = []
        for c in range(cols):
            if (r,c) in wallSet:
                newRow.append(WALL)
            else:
                if originalGrid[r][c] == WALL:
                    newRow.append(PLAIN)
                else:
                    newRow.append(originalGrid[r][c])
        outputGrid.append(newRow)
    return outputGrid

  
def writeOutput(outFile,bestScore,outputGrid):
        with open(outFile, 'w', encoding="utf-8") as oFile:
            oFile.write(str(bestScore) + "\n")
            for rowNum in outputGrid:
                oFile.write("".join(rowNum) + "\n")
'''
def runSolve(infile: str, outfile: str) -> Soln:
    inMap = read_input(infile)
    region = None
    startingWalls = set(inMap["initialWalls"])
    bestWalls, bestScore = simulatedAnnealing(inMap, startingWalls, region)
    outputGridRes = outputGrid(inMap, bestWalls)
    writeOutput(outfile, bestScore, outputGridRes)
    return Soln(outfile, bestScore)
   ''' 

#sanity check
def main():
    try:
        
        test = read_input("random/1177exp.txt")
        #test = read_input("TestInputs/ut1.in")
        reachable = reachableTiles(test, test["initialWalls"])
        region = (50, 50, 100, 100)
        
        startingWalls = set(test["initialWalls"])
        bestWalls, bestScore = simulatedAnnealing(test, startingWalls, region)
        outputGridRes = outputGrid(test, bestWalls)
        writeOutput("random/1177sol.txt", bestScore, outputGridRes)



    except Exception as e:
        if DEBUG: print("Something failed: ", e)

if __name__ == "__main__":
    main()