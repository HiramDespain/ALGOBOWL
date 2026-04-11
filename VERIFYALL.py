from pathlib import Path 
from VerifiedVerifier import verVer

if __name__ == "__main__":

    base = "VERIFYPLEASE/input_group1177.txt"
    path = Path("VERIFYPLEASE/outputs")
    submission_paths = path.glob("*.txt")
    sub_paths_list = [str(sub_path) for sub_path in submission_paths]
    sub_paths_list.sort()
    for sub_path in sub_paths_list:
        vv = verVer(base, sub_path)
        print(sub_path, vv.runVerifier())
