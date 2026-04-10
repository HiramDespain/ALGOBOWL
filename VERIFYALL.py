from pathlib import Path 
import MapGraph as mg
import Verifier as v


if __name__ == "__main__":

    base = mg.MapGraph("VERIFYPLEASE/input_group1177.txt")
    path = Path("VERIFYPLEASE/outputs")
    submission_paths = path.glob("*.txt")
    sub_paths_list = [str(sub_path) for sub_path in submission_paths]
    sub_paths_list.sort()
    for sub_path in sub_paths_list:
        soln = mg.MapGraph(sub_path, base)
        print("sub_path", v.Verifier.verify_graph(base, soln))
        real_score = v.Verifier._get_score(soln)
        print("\t", real_score, soln._score, real_score == soln._score)
