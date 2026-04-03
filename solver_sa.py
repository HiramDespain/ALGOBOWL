'''
We'll *attempt* to use Simulated Annealing as the algorithm to solve the Horse Enclose problem.
^^ it's called like that for a metallurgy analgy that's pretty cool.

I can explain this better in person (or try to) , but the main idea is that simulated annealing tries 
a bunch of random solutions and decides whether to pick those solutions or not based on the 
temperature of the function (the temperature is how willing we are to accept bad solutions).
We start with a valid solution (a very simple one), and then we make small changes to it (add/remove/move walls)
then we check if the new solution is better (higher score), if it's better we always accept it, 
if it's not better we might still accept it based on the temperature, early on when the temperature is high 
and we allow these 'bad' moves so we don't get stuck in a local bad solution, then, eventually we become more and more
strict and only accept good moves.
'''
# This code is identical to the start of MapGraph which made me think I should import that file and use that code rather then rewriting it, 
# but I was getting very confused on how to extract only what I wanted:( sorry this is not best standards...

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
    PLAIN:1, 
    PORTAL:1,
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
                raise ValueError(f"Duplicate coordinates detected")
            
            usedPortals.add(p1)
            usedPortals.add(p2)

            portalMap[p1] = p2
            portalMap[p2] = p1

    
    horsePos = None
    initialWalls = set()
    plainCells = set()

    for r in range(rows):
        for c in range(cols):
            tile = grid[r][c]

            if tile == HORSE:
                horsePos = (r,c)
            elif tile == WALL:
                initialWalls.add((r,c))
            elif tile == PLAIN:
                plainCells.add((r,c))

    return {
        "maxWalls": maxWalls, 
        "rows": rows,
        "cols": cols,
        "grid": grid,
        "portalMap": portalMap,
        "horsePos": horsePos,
        "initialWalls": initialWalls,
        "plainCells": plainCells
    }

def inBounds(row,col,rows,cols): # don't let BFS move off the board
    return (0 <= row < rows) and (0 <= col < cols)

def isPerimeter(row, col, rows, cols):
    return row == 0 or col == 0 or row == rows-1 or col == cols-1

def isWalkable(tile, position, wallSet):
    if position in wallSet:
        return False
    if tile == WATER:
        return False
    return True


#sanity check
def main():
    try:
        test = read_input("TestInputs/ut1.in")
        print("Rows:", test["rows"])
        print("Cols:", test["cols"])
        print("Horse:", test["horsePos"])
        print("Initial walls:", len(test["initialWalls"]))
        print("Wall buget:", test["maxWalls"])
        print("Portal pairs:", len(test["portalMap"]) // 2)
    except Exception as e:
        print("Something failed: ", e)

if __name__ == "__main__":
    main()