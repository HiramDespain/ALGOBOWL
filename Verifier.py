from networkx import *
from MapGraph import *


#Things for comparing a unfinished map and a completed map
class Verifier:

    _tileValues: dict[str, int] = {
        HORSE: 1,
        BEES: -4,
        APPLE: 11,
        CHERRY: 4,
        PLAIN: 1,
        PORTAL: 1
    }


    '''
    Completely verifies the solution given a starting graph. 
    If anything fails a msg will be printed out by one of the subroutines. I should probably make a bunch of errors and raise them or whatever instead of this mess
    '''
    @staticmethod
    def verify_graph(start, end):
        badSoln = False #increments if any of the checks fail, if it stays false, we are good. 
        badSoln += not Verifier._check_count(end)
        badSoln += not Verifier._check_exit(end)
        badSoln += not Verifier._check_info(start, end)
        badSoln += not Verifier._check_placements(start, end)
        print(not bool(badSoln))
        if not bool(badSoln):
            return (Verifier._get_score(end))

    '''
    @return True if no issues 
    '''
    @staticmethod 
    def _check_count(end):
            #verify wall count:
        if end._usedWalls > end._maxWalls:
            print(f"more walls used ({end._usedWalls}) than permitted by max ({end._maxWalls})")
            return False
        return True


    '''
    May want to add traceback functionality to should the path from the horse to that start
    @return True is no issues 
    '''
    @staticmethod 
    def _check_exit(end):
        if has_path(end._graph, "horse", "exit"):
            print("Has a path from start to exit")
            return False
        return True
        
    '''
     This compares the information stuff at the start of a file to make sure the size and stuff are the same. 
     @return True if no issues
    '''
    @staticmethod 
    def _check_info(start, end):
        if start._maxWalls != end._maxWalls:
            print(f"max wall count of start {start._maxWalls} != end max walls {end._maxWalls}")
            return False
        elif start._width != end._width or start._height != end._height:
            print(f"start width ({start._width}) != end width ({end._width})")
            print("or")
            print(f"start height ({start._height}) != end height({end._height})")
            return False
        return True

    '''
    This should only be run after _compare_info, this doesn't check to make sure the size and wall count are the same.
    So please make sure that is run before this, or make sure it 
    @return True if no issues
    '''
    @staticmethod
    def _check_placements(start, end):

        for rowNum in range(start._height):
            for colNum in range(start._width):
                if end._prepTable[rowNum][colNum] == WALL and start._prepTable[rowNum][colNum] != PLAIN:
                    print(f"There is a wall ({WALL}) placed on an invalid tile ({start._prepTable[rowNum][colNum]}) at loc ({rowNum}, {colNum})")
                    return False 
        return True
        
    
    @staticmethod
    def _get_score(end):
        score = 0
        enclosedTiles = descendants(end._graph, "horse")
        for tile in enclosedTiles:
            score += Verifier._tileValues[end._prepTable[tile[0]][tile[1]]]
            print(f"enclosed tile at {tile} with type {end._prepTable[tile[0]][tile[1]]} has value {Verifier._tileValues[end._prepTable[tile[0]][tile[1]]]}")
        return score

