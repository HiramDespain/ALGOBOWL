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
    Completely verifies the solution given a baseing graph. 
    If anything fails a msg will be printed out by one of the subroutines. I should probably make a bunch of errors and raise them or whatever instead of this mess
    '''
    @staticmethod
    def verify_graph(base, soln):
        badSoln = False #increments if any of the checks fail, if it stays false, we are good. 
        badSoln += not Verifier._check_count(soln)
        badSoln += not Verifier._check_exit(soln)
        badSoln += not Verifier._check_info(base, soln)
        badSoln += not Verifier._check_placements(base, soln)
        print(not bool(badSoln))
        if not bool(badSoln):
            return (Verifier._get_score(soln))
        return False

    '''
    @return True if no issues 
    '''
    @staticmethod 
    def _check_count(soln):
            #verify wall count:
        if soln._usedWalls > soln._maxWalls:
            print(f"more walls used ({soln._usedWalls}) than permitted by max ({soln._maxWalls})")
            return False
        return True


    '''
    May want to add traceback functionality to should the path from the horse to that base
    @return True is no issues 
    '''
    @staticmethod 
    def _check_exit(soln):
        if has_path(soln._graph, "horse", "exit"):
            print("Has a path from base to exit")
            return False
        return True
        
    '''
     This compares the information stuff at the base of a file to make sure the size and stuff are the same. 
     @return True if no issues
    '''
    @staticmethod 
    def _check_info(base, soln):
        if base._maxWalls != soln._maxWalls:
            print(f"max wall count of base {base._maxWalls} != soln max walls {soln._maxWalls}")
            return False
        elif base._width != soln._width or base._height != soln._height:
            print(f"base width ({base._width}) != soln width ({soln._width})")
            print("or")
            print(f"base height ({base._height}) != soln height({soln._height})")
            return False
        return True

    '''
    This should only be run after _compare_info, this doesn't check to make sure the size and wall count are the same.
    So please make sure that is run before this, or make sure it 
    @return True if no issues
    '''
    @staticmethod
    def _check_placements(base, soln):

        for rowNum in range(base._height):
            for colNum in range(base._width):
                solnTile = soln._prepTable[rowNum][colNum]
                baseTile = base._prepTable[rowNum][colNum]
                if solnTile == WALL and baseTile != WALL and baseTile != PLAIN:
                    print(f"There is a wall ({WALL}) placed on an invalid tile ({baseTile}) at loc ({rowNum}, {colNum})")
                    return False 
        return True
        
    
    @staticmethod
    def _get_score(soln):
        score = 0
        enclosedTiles = descendants(soln._graph, "horse")
        for tile in enclosedTiles:
            score += Verifier._tileValues[soln._prepTable[tile[0]][tile[1]]]
        return score

