import sys
import os
from solverGA import *
import signal

def canplaceWall(problem, row, col):
    tile = problem["grid"][row][col]
    return (tile == '.' or tile == 'W')

def getRelaxCandidates(problem, wallSet, oldWall):
    row, col = oldWall
    horseRow, horseCol = problem["horsePos"]
    candidates = []

    for disR, disC in [(-1,0), (0,-1), (1,0), (0,1)]:
        newRow = row + disR
        newCol = col + disC
        if not inBounds(newRow, newCol, problem["rows"], problem["cols"]):
            continue
        newCell = (newRow, newCol)
        if newCell in wallSet:
            continue
        if not canplaceWall(problem, newRow, newCol):
            continue
        oldDistance = abs(row - horseRow) + abs(col - horseCol)
        newDistance = abs(newRow - horseRow) + abs(newCol - horseCol)

        if newDistance >= oldDistance:
            candidates.append(newCell)
    return candidates


def relaxSolver(problem, wallSet):
    currentWalls = set(wallSet)
    currentScore = isWorthiness(problem, currentWalls)
    improved = True

    while improved:
        improved = False
        for oldWall in list(currentWalls):
            candidates = getRelaxCandidates(problem, currentWalls, oldWall)

            for newWall in candidates:
                tryWalls = set(currentWalls)
                tryWalls.remove(oldWall)
                tryWalls.add(newWall)

                if not validSol(problem, tryWalls):
                    continue

                tryScore = isWorthiness(problem, tryWalls)

                if tryScore > currentScore:
                    currentWalls = tryWalls
                    currentScore = tryScore
                    improved = True
                    break

            if improved:
                break

    return currentWalls, currentScore
'''the above is the responisble for actually relaxing, in main I just want to runn all the inputs take the GA solution, try to relaxx it, compare if the relaxation solver is better than the GA pick the best one, and write it to the output'''

def main():
    try:
        inputPath = "AllInputs/input_group1183.txt"
        outputPath = "AllOutputs/output_group1183.txt"


        problem = read_input(inputPath)
        with open(outputPath, "r") as f:
            currentScore = int(f.readline().strip())
            grid = [list(line.strip()) for line in f]

        currentWalls = set()
        for r in range(problem["rows"]):
            for c in range(problem["cols"]):
                if grid[r][c] == 'W':
                    currentWalls.add((r, c))

        relaxWalls, relaxScore = relaxSolver(problem, currentWalls)
        print("current score:", currentScore)
        print("relaxed score:", relaxScore)

        if relaxScore > currentScore:
            print("RELAXATION IS BETTER")
            outputGridRes = outputGrid(problem, relaxWalls)
            writeOutput("better.txt", relaxScore, outputGridRes)
            print("saved to better.txt")
        else:
            print("NO IMPROVEMENT")

    except Exception as e:
        print("error:", e)


if __name__ == "__main__":
    main()
