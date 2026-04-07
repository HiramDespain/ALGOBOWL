import MapGraph as m
from Verifier import Verifier
import networkx as nx 
import random
import matplotlib.colors as mcolors
import math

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


TYPESNEG = ["b", "b", ".", "b", "b", "#", "."]
TYPESPOS = [".", "c", ".", "c", "#", "#", "."]
TYPESNUT = [".", "#", ".", "#", "#", "#", "."]
width: int = 100
height: int = 100
maxWalls: int = 1000
graph: nx.MultiGraph = nx.MultiGraph()
prepTable: list[list[str]] = []
portalPairs: list[tuple[tuple[int, int], tuple[int, int]]] = []

##ignore the q ramblins
for rowNum in range(height):
    prepTable.append([])
    for colNum in range(width):
        ##nastyyyyyyyyyy amount of if statements
        if((rowNum >= 0 and rowNum <= 10) and (colNum >= 0 and colNum <= 10)): ##q1
            prepTable[rowNum].append(random.choice(TYPESPOS))
        elif((rowNum >= 0 and rowNum <= 31) and (colNum >= 0 and colNum <= 31)): ##q2
            prepTable[rowNum].append(random.choice(TYPESNEG))
        elif((rowNum >= 0 and rowNum <= 32) and (colNum >= 32 and colNum <= 63)): ##q3
            prepTable[rowNum].append(random.choice(TYPESPOS))
        elif((rowNum >= 0 and rowNum <= 15) and (colNum >= 64 and colNum <= 99)): ##q4
            prepTable[rowNum].append(random.choice(TYPESPOS))
        elif((rowNum >= 16 and rowNum <= 45) and (colNum >= 64 and colNum <= 99)): ##q5
            prepTable[rowNum].append(random.choice(TYPESNUT))
        elif((rowNum >= 32 and rowNum <= 62) and (colNum >= 0 and colNum <= 10)): ##q6
            prepTable[rowNum].append(random.choice(TYPESNEG))
        elif((rowNum >= 32 and rowNum <= 62) and (colNum >= 11 and colNum <= 20)): ##q7
            prepTable[rowNum].append(random.choice(TYPESPOS))
        elif((rowNum >= 32 and rowNum <= 62) and (colNum >= 21 and colNum <= 31)): ##q8
            prepTable[rowNum].append(random.choice(TYPESNUT))
        elif((rowNum >= 89 and rowNum <= 99) and (colNum >= 89 and colNum <= 99)): ##q9.5
            prepTable[rowNum].append(random.choice(TYPESNEG))
        elif((rowNum >= 46 and rowNum <= 99) and (colNum >= 64 and colNum <= 99)): ##q9
            prepTable[rowNum].append(random.choice(TYPESNEG))
        elif((rowNum >= 63 and rowNum <= 99) and (colNum >= 34 and colNum <= 63)): ##q10
            prepTable[rowNum].append(random.choice(TYPESPOS))
        elif((rowNum >= 63 and rowNum <= 99) and (colNum >= 12 and colNum <= 33)): ##q11
            prepTable[rowNum].append(random.choice(TYPESNEG))
        elif((rowNum >= 63 and rowNum <= 99) and (colNum >= 0 and colNum <= 11)): ##q12
            prepTable[rowNum].append(random.choice(TYPESNUT))
        
        ##place neg horse squares over everything
        if(rowNum >=32 and rowNum <= 65) and (colNum >= 32 and colNum <= 65): ##q13
            prepTable[rowNum].append(random.choice(TYPESNEG))

Hr = math.floor(height/2)
Hc = math.floor(width/2)
prepTable[Hr][Hc] = "H"
prepTable[Hr-1][Hc] = "W"
prepTable[Hr+1][Hc] = "W"
prepTable[Hr][Hc-1] = "W"
prepTable[Hr][Hc+1] = "W"

portalCount: int = random.randint(0, 0)

for _ in range(portalCount):
    p1Loc = genNotPortal(height, width)
    prepTable[p1Loc[0]][p1Loc[1]] = "p"
    p2Loc = genNotPortal(height, width)
    prepTable[p2Loc[0]][p2Loc[1]] = "p"
    portalPairs.append((p1Loc, p2Loc))


outGraphAsBase("okay.txt")

base = m.MapGraph("okay.txt")
soln = m.MapGraph("heh.txt", base)

print(Verifier.verify_graph(base, soln))


import matplotlib.pyplot as plt
from matplotlib import colors

mapping = {'#': 0, '.': 1, 'p': 2, 'W': 3, 'a': 4, 'b': 5, 'c': 6, 'H': 7}
color_list = ['blue', 'green', 'black', 'grey', 'yellow', 'brown', 'red', 'white']

numeric_grid = [[mapping[char] for char in row] for row in prepTable]

cmap = colors.ListedColormap(color_list)

norm = colors.BoundaryNorm(boundaries=range(len(color_list) + 1), ncolors=len(color_list))

plt.imshow(numeric_grid, cmap=cmap, norm=norm)

plt.xticks([]) 
plt.yticks([])
plt.show()
