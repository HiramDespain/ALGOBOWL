from networkx import *
import sys




#Things for comparing a unfinished map and a completed map
class Verifier:
    @staticmethod
    
    def verify_graph(start, end):
        goodSoln = True
        goodSoln += Verifier._check_count(end)
        goodSoln += Verifier._check_exit(end)
        goodSoln += Verifier._compare_info(start, end)
        goodSoln += Verifier._check_placements(start, end)

        
    @staticmethod 
    def _check_count(end):
            #verify wall count:
        if end._usedWalls > end._maxWalls:
            print(f"more walls used ({end._usedWalls}) than permitted by max ({end._maxWalls})")
            return False
        print("walls good")
        return True

    @staticmethod 
    def _check_exit(end):
        return not (has_path(end._graph, "horse", "exit"))

    @staticmethod 
    def _compare_info(start, end):
        if start._maxWalls != end._maxWalls:
            print(f"max wall count of start {start._maxWalls} != end max walls {end._maxWalls}")
            return False
        elif start._width != end._width or start._height != end._height:
            print(f"start width ({start._width}) != end width ({end._width})")
            print("or")
            print(f"start height ({start._height}) != end height({end._height})")
            return False
        return True

    @staticmethod
    def _check_placements(start, end):
        #for rowNum in range(start.)
        return True
        
    
    @staticmethod
    def _get_score(end):
        
        return

