import matplotlib.pyplot as plt
from matplotlib import colors
from MapGraph import MapGraph
import sys


def displayMap(table: list[list[str]], portalPairs) -> None:

    portalNums: dict[tuple[int, int], int] = {}
    if isinstance(portalPairs, list):
        i: int = 0

        for p1, p2 in portalPairs:
            portalNums[p1] = i
            portalNums[p2] = i
            i += 1
    #if isinstance(portalPairs, dict):

            

    mapping =    {'#': 0, '.': 1,  'p': 2,  'W': 3,  'a': 4,  'b': 5,    'c': 6,   'H': 7}
    color_list = ['blue', 'green', 'black', 'grey', 'yellow', '#654321', 'brown', 'white']

    numeric_grid = [[mapping[char] for char in row] for row in table]

    cmap = colors.ListedColormap(color_list)

    norm = colors.BoundaryNorm(boundaries=range(len(color_list) + 1), ncolors=len(color_list))

    plt.imshow(numeric_grid, cmap=cmap, norm=norm)

    plt.xticks([]) 
    plt.yticks([])
    plt.show()


if __name__ == "__main__":

    mg = MapGraph("AllInputs/input_group" + sys.argv[1] + ".txt")
    soln = MapGraph("AllOutputs/output_group" + sys.argv[1] + ".txt", mg)
    #soln = MapGraph("VERIFYPLEASE/outputs/output_from_1227_to_1177.txt", mg)
    displayMap(soln._prepTable, mg._portalPairs)
