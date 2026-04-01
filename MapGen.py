import MapGraph as m
from Verifier import Verifier
import networkx as nx 
import random
import matplotlib.colors as mcolors

''' Used for ouputting a input in the correct format (assuming the portalpair and table are all correctly generated)
'''
def outGraphAsBase(outFile):
    with open(outFile, 'w', encoding="utf-8") as oFile:
        oFile.write(str(maxWalls) + "\n")
        oFile.write(str(height) + " " + str(width) + "\n")
        for rowNum in range(height):
            oFile.write("".join(prepTable[rowNum]) + "\n")
        oFile.write(str(len(portalPairs)) + "\n")
        if len(portalPairs): # If more than 0 portals
            for portal1, portal2 in portalPairs:
                oFile.write(str(portal1[0]) + " " + str(portal1[1]) + " " + str(portal2[0]) + " " + str(portal2[1]) + "\n")

def genNotPortal(h: int, w: int) -> tuple[int, int]:
    loc: tuple[int, int] = (0, 0)
    good = False
    while not good:
        loc = (random.randint(0, h - 1), random.randint(0, w - 1))
        if prepTable[loc[0]][loc[1]] != "p" and prepTable[loc[0]][loc[1]] != "W" and prepTable[loc[0]][loc[1]] != "H" :
            good  = True
    return loc


TYPES = [".", "b", "b", "a", ".", ".", "."]
width: int = 99
height: int = 99
maxWalls: int = 10
graph: nx.MultiGraph = nx.MultiGraph()
prepTable: list[list[str]] = []
portalPairs: list[tuple[tuple[int, int], tuple[int, int]]] = []


for rowNum in range(height):
    prepTable.append([])
    for colNum in range(width):
        prepTable[rowNum].append(random.choice(TYPES))

prepTable[49][49] = "H"
prepTable[49][50] = "W"
prepTable[50][49] = "W"
prepTable[48][49] = "W"
prepTable[49][48] = "W"

portalCount: int = random.randint(50, 200)
portalCount = portalCount

for _ in range(portalCount):
    p1Loc = genNotPortal(height, width)
    prepTable[p1Loc[0]][p1Loc[1]] = "p"
    p2Loc = genNotPortal(height, width)
    prepTable[p1Loc[0]][p1Loc[1]] = "p"
    portalPairs.append((p1Loc, p2Loc))


outGraphAsBase("okay.txt")

base = m.MapGraph("okay.txt")
soln = m.MapGraph("heh.txt", base)

print(Verifier.verify_graph(base, soln))


import matplotlib.pyplot as plt
from matplotlib import colors

# Your existing mapping and color list
mapping = {'#': 0, '.': 1, 'p': 2, 'W': 3, 'a': 4, 'b': 5, 'c': 6, 'H': 7}
color_list = ['blue', 'green', 'black', 'grey', 'yellow', 'brown', 'red', 'white']

# Ensure numeric_grid is a list of lists from your prepTable
numeric_grid = [[mapping[char] for char in row] for row in prepTable]

# 1. Define the Colormap
cmap = colors.ListedColormap(color_list)

# 2. Define Bounds (Crucial for consistent mapping)
# This tells Matplotlib: 0 goes to color 1, 1 goes to color 2, etc.
norm = colors.BoundaryNorm(boundaries=range(len(color_list) + 1), ncolors=len(color_list))

# 3. Plot with the norm parameter
plt.imshow(numeric_grid, cmap=cmap, norm=norm)

plt.xticks([]) 
plt.yticks([])
plt.show()
