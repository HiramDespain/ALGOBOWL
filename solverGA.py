import sys
import random
from collections import deque
from Soln import Soln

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

#same from SA
def read_input(filename):
    with open(filename, 'r') as inputFile:

        maxWalls = int(inputFile.readline().strip())
        preCheck = inputFile.tell()
        try:
            rows, cols = map(int, inputFile.readline().split())
        except:
            inputFile.seek(preCheck)

        grid = []
        rows = 0
        cols = 0
        preCheck = inputFile.tell()
        prevLineLen = 0
        while line := inputFile.readline().strip():
            if len(line) < prevLineLen:
                inputFile.seek(preCheck)
                break
            else:
                prevLineLen = len(line)
            rows += 1
            row = list(line)
            grid.append(row)
            cols = len(row)
            preCheck = inputFile.tell()
        #print(rows, cols)
        try:
            portalPairCount = int(inputFile.readline().strip())
            #print("portal count", portalPairCount)
        except:
            portalPairCount = 0
            #print("no portals")
        portalMap = {}
        usedPortals = set()
        
        for _ in range(portalPairCount):
            r1, c1, r2, c2 = map(int, inputFile.readline().split())
            
            p1 = (r1, c1)
            p2 = (r2, c2)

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
                horsePos = (r, c)
            elif tile == WALL:
                initialWalls.add((r, c))
                wallSpot.add((r, c))
            elif tile == PLAIN:
                plainCells.add((r, c))
                wallSpot.add((r, c))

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

def inBounds(row, col, rows, cols):
    return (0 <= row < rows) and (0 <= col < cols)

def isPerimeter(row, col, rows, cols):
    return row == 0 or col == 0 or row == rows - 1 or col == cols - 1

def isWalkable(tile, position, wallSet):
    if (position in wallSet) or (tile == WATER):
        return False
    return True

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
        currentPos = (currentRow, currentCol)
        directions = ["up", "down", "left", "right"]
        newRow = 0
        newCol = 0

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

        if currentPos in portalMap:
            pairedPortal = portalMap[currentPos]

            if pairedPortal not in visited and pairedPortal not in wallSet:
                visited.add(pairedPortal)
                queue.append(pairedPortal)

    return visited

def validSol(problem, wallSet):
    if len(wallSet) > problem["maxWalls"]:
        return False

    for wall in wallSet:
        if wall not in problem["wallSpot"]:
            return False #walls are only allowed on plain cells or old wall positions

    reachable = reachableTiles(problem, wallSet)

    for r, c in reachable:
        if isPerimeter(r, c, problem["rows"], problem["cols"]):
            return False
    return True

#fitness
def isWorthiness(problem, wallSet):
    if not validSol(problem, wallSet):
        return -sys.maxsize - 1
    
    reachable = reachableTiles(problem, wallSet)
    total = 0

    for r, c in reachable:
        tile = problem["grid"][r][c]

        #if this used to be a wall tile but we removed it, it behaves like plain
        if tile == WALL:
            tile = PLAIN

        total += TILE_SCORE[tile]

    return total

# according to Hiram, this is better for readability
def editableCells(problem):
    return set(problem["wallSpot"]) #all wall positions GA can touch

#find one path where the horse escapes so later a repair function will fix it  
def findEscapePath(problem, wallSet):
    rows = problem["rows"]
    cols = problem["cols"]
    grid = problem["grid"]
    horsePos = problem["horsePos"]
    portalMap = problem["portalMap"]

    visited = set()
    queue = deque()
    parent = {} #

    visited.add(horsePos)
    queue.append(horsePos)
    parent[horsePos] = None

    while queue:
        currentRow, currentCol = queue.popleft()
        currentPos = (currentRow, currentCol)

        if isPerimeter(currentRow, currentCol, rows, cols):
            path = []
            walk = currentPos

            while walk is not None:
                path.append(walk)
                walk = parent[walk]

            path.reverse()
            return path

        directions = ["up", "down", "left", "right"]
        newRow = 0
        newCol = 0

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

            if not inBounds(newRow, newCol, rows, cols):
                continue

            newPos = (newRow, newCol)

            if newPos in visited:
                continue

            tile = grid[newRow][newCol]

            if not isWalkable(tile, newPos, wallSet):
                continue

            visited.add(newPos)
            parent[newPos] = currentPos
            queue.append(newPos)

        if currentPos in portalMap:
            pairedPortal = portalMap[currentPos]

            if pairedPortal not in visited and pairedPortal not in wallSet:
                visited.add(pairedPortal)
                parent[pairedPortal] = currentPos
                queue.append(pairedPortal)

    return None #

#after mutating and crossover we might break a valid enclosure, so this funct it's supposed to fix it 
def repairWalls(problem, wallSet): #heursi
    repairedWalls = set(wallSet)
    editable = editableCells(problem)

    while len(repairedWalls) > problem["maxWalls"]: #over budget
        remCand = list(repairedWalls & editable)

        if not remCand:
            break #nothing to repair 

        wallToRemove = random.choice(remCand)
        repairedWalls.remove(wallToRemove)

    attempts = 0

    #try to block escape paths
    while not validSol(problem, repairedWalls) and attempts < 45:
        escapePath = findEscapePath(problem, repairedWalls)

        if escapePath is None:
            break #horse enclose, yay!

        addCand = []

        for cell in escapePath:
            if cell == problem["horsePos"]:
                continue
            if cell in editable and cell not in repairedWalls:
                addCand.append(cell)

        if not addCand:
            break

        wallToAdd = random.choice(addCand)
        repairedWalls.add(wallToAdd)

        while len(repairedWalls) > problem["maxWalls"]:
            remCand = list(repairedWalls & editable)

            if not remCand:
                break

            wallToRemove = random.choice(remCand)
            repairedWalls.remove(wallToRemove)


        attempts += 1

    return repairedWalls

#initial population
def ansatzes(problem, startingWalls, populationSize, startingPop = []):
    #print("in A")
    population = startingPop
    population.append(set(startingWalls))

    while len(population) < populationSize:
        newWalls = set(startingWalls)

        #population can't be identical (I will change this part of the code later on with real pops from the SA)
        changeCount = random.randint(1, 4)
        for _ in range(changeCount):
            newWalls = thePolonium(problem, newWalls)

        newWalls = repairWalls(problem, newWalls)
        population.append(newWalls)

    return population

def getBestWallSet():
    return

def AdjTiles(problem, tile, oct=False):
    adjTiles = set()
    try: #this just kinda throws all of them together, it would be better to try and except them in batches or smth idk
        adjTiles.add(((tile[0], tile[1] + 1), problem["grid"][tile[0]][tile[1] + 1]))
        adjTiles.add(((tile[0], tile[1] - 1), problem["grid"][tile[0]][tile[1] - 1]))
        adjTiles.add(((tile[0] + 1, tile[1]), problem["grid"][tile[0] + 1][tile[1]]))
        adjTiles.add(((tile[0] - 1, tile[1]), problem["grid"][tile[0] - 1][tile[1]]))
        if oct:
            adjTiles.add(((tile[0] + 1, tile[1] + 1), problem["grid"][tile[0] + 1][tile[1] + 1]))
            adjTiles.add(((tile[0] - 1, tile[1] - 1), problem["grid"][tile[0] - 1][tile[1] - 1]))
            adjTiles.add(((tile[0] + 1, tile[1] - 1), problem["grid"][tile[0] + 1][tile[1] - 1]))
            adjTiles.add(((tile[0] - 1, tile[1] + 1), problem["grid"][tile[0] - 1][tile[1] + 1]))
    except:
        ""
    return adjTiles

def remGood(problem, remCand):
    sWalls: int = 0
    adjList = AdjTiles(problem, remCand, True)
    for adj in adjList:
        if adj[1] == WALL or adj[1] == WATER:
            sWalls += 1
    return sWalls

#mutation
def thePolonium(problem, wallSet):
    #print("p", end="")
    newWalls = set(wallSet)
    editable = editableCells(problem)

    addCand = list(editable - newWalls)
    remCand = list(newWalls & editable)
    remCandPr = [(1/(remGood(problem, rem) + .1)) for rem in remCand]
    remCandPr = [1 for rem in remCand]
    possibleMoves = []

    if addCand and len(newWalls) < problem["maxWalls"]:
        possibleMoves.append("add")
    if remCand:
        possibleMoves.append("remove")
    if addCand and remCand:
        possibleMoves.append("move")
    if not possibleMoves:
        return newWalls

    moveType = random.choice(possibleMoves)

    if moveType == "add":
        wallToAdd = random.choice(addCand)
        newWalls.add(wallToAdd)
    elif moveType == "remove":
        wallToRemove = random.choices(remCand, weights=remCandPr, k=1)[0]
        newWalls.remove(wallToRemove)
    elif moveType == "move":
        wallToRemove = random.choices(remCand, weights=remCandPr, k=1)[0]
        newWalls.remove(wallToRemove)
        addCand = list(editable - newWalls)
        if addCand:
            wallToAdd = random.choice(addCand)
            newWalls.add(wallToAdd)

    return newWalls

#crossover
def theMatchMaker(problem, parentA, parentB):
    childWalls = set()
    editable = editableCells(problem)

    #if things made it this char they should all be good, and children inherit from their parents
    for cell in editable:
        inA = cell in parentA #returns a boolean
        inB = cell in parentB

        if (inA and inB):
            childWalls.add(cell)
        elif (inA or inB):
            if random.random() < 0.5:
                childWalls.add(cell)

    return childWalls

#picks the best solutions  // crossover, the heuristic go here, so we can decide the crossover, to biased the parent (basically break the parent) (have crossover point after)
#basically break a solution and have a half fitness (the community is helping with the crossover,) 
def theSelector(problem, parents, children, populationSize): 
    candidates = []

    for wallSet in parents: 
        #sorry isWorthiness it's such a misleading name, I was feeling silly and did this, but I will refactor
        # isWorthiness is literally the score  
        candidates.append((isWorthiness(problem, wallSet), set(wallSet)))

    for wallSet in children:
        candidates.append((isWorthiness(problem, wallSet), set(wallSet)))

    #this line is from https://stackoverflow.com/questions/72056964/reverse-sort-order-for-part-of-a-key, i know how it works but I didn't write it 
    candidates.sort(key=lambda pair: pair[0], reverse=True)

    nextParents = []
    used = set()

    for wallScore, wallSet in candidates:
        frozen = frozenset(wallSet)

        if frozen in used:
            continue #no dups in next gen

        nextParents.append(set(wallSet))
        used.add(frozen)

        if len(nextParents) == populationSize:
            break #:p

    return nextParents


def geneticAlgorithm(problem, initialWalls, startingPop = []):
    populationSize = 8
    childrenPerGeneration = 64
    generations = 200
    mutationChance = 0.80

    parents = ansatzes(problem, initialWalls, populationSize, startingPop)

    bestWalls = set(initialWalls)
    bestScore = isWorthiness(problem, bestWalls)

    for generationNum in range(generations):
        children = []

        while len(children) < childrenPerGeneration:
            parentA = random.choice(parents)
            parentB = random.choice(parents)

            childWalls = theMatchMaker(problem, parentA, parentB)

            if random.random() < mutationChance:
                childWalls = thePolonium(problem, childWalls)

            childWalls = repairWalls(problem, childWalls)
            children.append(childWalls)

        parents = theSelector(problem, parents, children, populationSize)

        for wallSet in parents:
            wallScore = isWorthiness(problem, wallSet)

            if wallScore > bestScore:
                bestWalls = set(wallSet)
                bestScore = wallScore

        if DEBUG:
            print("generation:", generationNum, "bestScore:", bestScore)

    return bestWalls, bestScore

def outputGrid(problem, wallSet):
    rows = problem["rows"]
    cols = problem["cols"]
    originalGrid = problem["grid"]

    outputGrid = []
    
    for r in range(rows):
        newRow = []

        for c in range(cols):
            if (r, c) in wallSet:
                newRow.append(WALL)
            else:
                if originalGrid[r][c] == WALL:
                    newRow.append(PLAIN)
                else:
                    newRow.append(originalGrid[r][c])

        outputGrid.append(newRow)

    return outputGrid

def writeOutput(outFile, bestScore, outputGrid):
    with open(outFile, 'w', encoding="utf-8") as oFile:
        oFile.write(str(bestScore) + "\n")

        for rowNum in outputGrid:
            oFile.write("".join(rowNum) + "\n")


def runSolve(infile: str, outfile: str) -> Soln:
    inMap = read_input(infile)
    bestMap = read_input(outfile)
    bestWalls, bestScore = geneticAlgorithm(inMap, set(inMap["initialWalls"]), list(bestMap["initialWalls"]))
    outputGridRes = outputGrid(inMap, bestWalls)
    writeOutput(outfile, bestScore, outputGridRes)
    return Soln(outfile, bestScore)


def main():
    try:
        #test = read_input("random/in.txt")
        test = read_input("AllInputs/input_group1191.txt")

        startingWalls = set(test["initialWalls"])

        bestWalls, bestScore = geneticAlgorithm(test, startingWalls)
        outputGridRes = outputGrid(test, bestWalls)
        writeOutput("random/ga_sol.txt", bestScore, outputGridRes)

    except Exception as e:
        if DEBUG:
            print("Something failed:", e)

if __name__ == "__main__":
    main()
