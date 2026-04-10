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
<<<<<<< HEAD
        inputPath = "AllInputs/input_group1204.txt"
        outputPath = "AllOutputs/output_group1204.txt"
=======
        inputPath = "AllInputs/input_group1177.txt"
        outputPath = "AllOutputs/output_group1177.txt"
>>>>>>> 54cb82c05dad9e61843f2bd9126fb6a4d36a18e6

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
'''



def main():
    try:
        inputFolder = "AllInputs"
        outputFolder = "AllOutputs"
        relaxFolder = "relaxOutput"
        timeLimit = 15  # seconds per file

        os.makedirs(relaxFolder, exist_ok=True)

        def timeoutHandler(signum, frame):
            raise TimeoutError

        signal.signal(signal.SIGALRM, timeoutHandler)

        inputFiles = [f for f in os.listdir(inputFolder) if f.endswith(".txt")]
        inputFiles.sort()

        for fileName in inputFiles:
            inputPath = os.path.join(inputFolder, fileName)

            outputName = fileName.replace("input_", "output_")
            outputPath = os.path.join(outputFolder, outputName)

            if not os.path.exists(outputPath):
                print("missing:", outputName)
                continue

            print("running:", fileName)

            try:
                signal.alarm(timeLimit)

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

                print("current:", currentScore, "relaxed:", relaxScore)

                if relaxScore > currentScore:
                    outGrid = outputGrid(problem, relaxWalls)
                    savePath = os.path.join(relaxFolder, outputName)
                    writeOutput(savePath, relaxScore, outGrid)
                    print("IMPROVED → saved:", savePath)
                else:
                    print("no improvement")

                signal.alarm(0)

            except TimeoutError:
                signal.alarm(0)
                print("timeout → skipped")

            except Exception as e:
                signal.alarm(0)
                print("error:", e)

    except Exception as e:
        print("fatal error:", e)
        '''