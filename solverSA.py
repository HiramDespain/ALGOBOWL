import sys
import random
import math

#from Verifier import Verifier
#from MapGraph import MapGraph
from collections import deque
#from MapDisplay import * 
from run_solvers import Soln
from Soln import Soln
DEBUG = False

HORSE = 'H'
BEES = 'b'
APPLE = 'a'
CHERRY = 'c'
WATER = '#'
PLAIN = '.' #just to follow Hiram's style lol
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

def inBounds(row,col,rows,cols): # don't let BFS move off the board
    return (0 <= row < rows) and (0 <= col < cols)

def isPerimeter(row, col, rows, cols):
    return row == 0 or col == 0 or row == rows-1 or col == cols-1

def tileIsPerimeter(problem, tile):
    return isPerimeter(tile[0], tile[1], problem["rows"], problem["cols"])

def isWalkable(tile, position, wallSet):
    if position in wallSet:
        return False
    if tile == WATER:
        return False
    return True

'''
BFS - reachability of the horse given some current walls 
Run BFS from horse to find every tile the horse can reach, 
if a reachable tile isPerimeter, then the solution is invalid
aka the horse is no longer enclosed.
'''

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
'''
def enclosedHorse(problem, wallSet) -> bool:
    reachable = reachableTiles(problem, wallSet)
    for tile in reachable:
        if tileIsPerimeter(problem, tile):
            return False
    return True
'''
def validSol(problem, wallSet):
    if len(wallSet) > problem["maxWalls"]:
        return False
    reachable = reachableTiles(problem, wallSet)

    for r,c in reachable:
        if isPerimeter(r,c, problem["rows"], problem["cols"]):
            if DEBUG: print(f"the cel({r},{c}) is in perimeter {problem["rows"]}, {problem["cols"]}")
            return False
    return True

def score(problem, wallSet):
    if not validSol(problem, wallSet):
        #displayMap(problem["portalMap"], "")
        return  (-sys.maxsize - 1) 
    
    reachable = reachableTiles(problem, wallSet)
    if DEBUG: print(f"this is reachable in score{reachable}")
    total = 0

    for r, c in reachable:
        if DEBUG: print(f"this is r {r} and this is c {c} in r,c reachable")
        tile = problem["grid"][r][c] #char at position (r,c)
        if tile == WALL:
            tile = PLAIN 
            if DEBUG: print(f"changing char W to .")
        total += TILE_SCORE[tile]
        count =+ 1 
        if DEBUG: print(f"this is the number of count is r,c rachable{count}")
        if DEBUG: print(f"this is reachable{reachable}")
    return total

#wallSet = set() #SA will randomly change it

def changeWalls(problem, wallSet):
    newWalls = set(wallSet)
    moveType = random.choice(["add", "remove"])

    if moveType == "add":
        candidates = list(problem["wallSpot"] - newWalls)
        if candidates:
            newWalls.add(random.choice(candidates))
            if DEBUG: print(f"this is candidates {candidates}")


    elif moveType == "remove":
        if newWalls:
            newWalls.remove(random.choice(list(newWalls)))
    if DEBUG: print(f"this is new walls{newWalls}")
    if DEBUG: print(f"this is wallset {wallSet}")
    return newWalls

'''
absolute garbage below
def changeWalls(problem, wallSet):
    maxTries = 100 #this number was provided by Hiram lol
    newWalls = set()
    for _ in range(maxTries):
        newWalls = set(wallSet)
        moveType = random.choice(["add", "remove", "swap"])
        
        if moveType == "add":
            candidates = list(problem["wallSpot"] - newWalls)  #we can place a wall
            if candidates:
                wallToAdd = random.choice(candidates)
                newWalls.add(wallToAdd)

        elif moveType == "remove":
            if newWalls:
                wallToRemove = random.choice(list(newWalls))
                newWalls.remove(wallToRemove)
        else:  # swap
            if not newWalls:
                continue
            addCandidates = list(problem["wallSpot"] - newWalls)
            if addCandidates:
                wallToRemove = random.choice(list(newWalls))
                wallToAdd = random.choice(addCandidates)
                newWalls.remove(wallToRemove)
                newWalls.add(wallToAdd)
    return newWalls #return a solution

'''

def simulatedAnnealing(problem):
    currentWalls = set(problem["initialWalls"]) 
    currentScore = score(problem, currentWalls) 

    bestWalls = set(currentWalls)
    bestScore = currentScore

    temperature = 10000.0 #we need to be tunning this 
    coolingRate = 0.995 #this also can be modified

    while temperature > 0.1:
        proposedWalls = changeWalls(problem, currentWalls) #i dont like the name state but i dont know what else to call it
        proposedScore = score(problem, proposedWalls) #score of the current iteration  ^^

        delta = proposedScore - currentScore

        if delta >= 0: 
            if DEBUG: print("PS: ", proposedScore)
            if DEBUG: print("CW: ", currentWalls)
            if DEBUG: print("PW: ", proposedWalls)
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

def runSolve(infile: str, outfile: str) -> Soln:
    inMap = read_input(infile)
    bestWalls, bestScore = simulatedAnnealing(inMap)
    outputGridRes = outputGrid(inMap, bestWalls)
    writeOutput(outfile, bestScore, outputGridRes)
    return Soln(outfile, bestScore)
    

#sanity check
def main():
    try:
        test = read_input("random/ex")
        #test = read_input("TestInputs/ut1.in")
        reachable = reachableTiles(test, test["initialWalls"])
        if DEBUG: print(f"{reachable} this is reachable outside")
        
        '''
        if DEBUG: print("Rows:", test["rows"])
        if DEBUG: print("Cols:", test["cols"])
        if DEBUG: print("Horse:", test["horsePos"])
        if DEBUG: print("Initial walls:", len(test["initialWalls"]))
        if DEBUG: print("Wall buget:", test["maxWalls"])
        if DEBUG: print("Portal pairs:", len(test["portalMap"]) // 2)
        if DEBUG: print("Reachable tiles:", len(reachable))
        if DEBUG: print(reachable)
        '''
        '''
        if DEBUG: print("Initial walls:", len(test["initialWalls"]))
        if DEBUG: print("Wall buget:", test["maxWalls"])
        if DEBUG: print("Initial valid?:", validSol(test, test["initialWalls"]))
        if DEBUG: print("Initial score:", score(test, test["initialWalls"]))'''
        bestWalls, bestScore = simulatedAnnealing(test)
        outputGridRes = outputGrid(test, bestWalls)
        writeOutput("random/saOkay.txt", bestScore, outputGridRes)

        #if DEBUG: print("best score:", bestScore)


    except Exception as e:
        if DEBUG: print("Something failed: ", e)

if __name__ == "__main__":
    main()