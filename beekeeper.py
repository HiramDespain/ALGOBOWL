import MapGraph as mg

pg = mg.MapGraph("AllInputs/input_group1205.txt")
g = mg.MapGraph("AllOutputs/output_group1205.txt", pg)

bees = []

for row in range(g._height):
    for col in range(g._width):
        if g._prepTable[row][col] == mg.BEES:
            plain_count = 0
            wall_count = 0

            dirs = []
            try:
                if row - 1 == -1 or col - 1 == -1:
                    print(f"review bee spot {row}, {col}, it's on a wall")
                    continue

                above = g._prepTable[row + 1][col]
                below = g._prepTable[row - 1][col]
                right = g._prepTable[row][col + 1]
                left = g._prepTable[row][col - 1]
                dirs = [above, below, right, left]
            except:
                print(f"review bee spot {row}, {col}, it's on a wall")
                continue

            for dir in dirs:
                if dir == mg.PLAIN:
                    plain_count += 1
                if dir == mg.WALL or dir == mg.WATER:
                    wall_count += 1
                if dir == mg.BEES:
                    print(f"review bee spot {row},{col}, multiplebees")
            if plain_count + wall_count == 4:
                bees.append((row, col, wall_count, plain_count))


bees.sort(key=lambda x: x[3])

currWalls = g._maxWalls - g._usedWalls


for row, col, wall, plain in bees:
    if currWalls >= plain and plain < 4:
        if g._prepTable[row + 1][col] == mg.PLAIN:
            g._prepTable[row + 1][col] = mg.WALL
            currWalls -= 1
        if g._prepTable[row - 1][col] == mg.PLAIN:
            g._prepTable[row - 1][col] = mg.WALL
            currWalls -= 1
        if g._prepTable[row][col + 1] == mg.PLAIN:
            g._prepTable[row][col + 1] = mg.WALL
            currWalls -= 1
        if g._prepTable[row][col - 1] == mg.PLAIN:
            g._prepTable[row][col - 1] = mg.WALL
            currWalls-= 1
    if currWalls == 0:
        break
'''
for row, col, wall, plain in bees:
    if currWalls >= plain:
        if g._prepTable[row + 1][col] == mg.PLAIN:
            g._prepTable[row + 1][col] = mg.WALL
            currWalls -= 1
        if g._prepTable[row - 1][col] == mg.PLAIN:
            g._prepTable[row - 1][col] = mg.WALL
            currWalls -= 1
        if g._prepTable[row][col + 1] == mg.PLAIN:
            g._prepTable[row][col + 1] = mg.WALL
            currWalls -= 1
        if g._prepTable[row][col - 1] == mg.PLAIN:
            g._prepTable[row][col - 1] = mg.WALL
            currWalls-= 1
    if currWalls == 0:
        break
'''
g.outGraphAsSoln("random/please.txt")

           

