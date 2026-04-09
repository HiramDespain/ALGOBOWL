from pathlib import Path
import shutil as sh
from MapGraph import MapGraph 
from Verifier import Verifier
import sys

def findBest(num):
    p = Path("run_solver_folder/")
    groups = p.iterdir()
    for group in groups:
        print("Checking group:", group)
        if group.is_dir():
            best_score = float('-inf')
            best_file = None
            for file in group.glob("output_*.txt"):
                with open(file, 'r') as f:
                    score_line = f.readline().strip()
                    try:
                        score = int(score_line)
                        if score > best_score:
                            best_score = score
                            best_file = file
                    except ValueError:
                        print(f"Invalid score in file {file}: {score_line}")

            if best_file:
                
                save_path = Path("AllOutputs") / f"output_{group.name}.txt"
                saved_score = float('-inf')

                if save_path.exists():
                    with open(save_path, 'r') as saved:
                        saved_score = int(saved.readline().strip())
                if best_score > saved_score:
                    print(f"New best score for {group.name}! Updating output file.")
                    print(f"Current best score: {best_score}, Saved score: {saved_score}")
                    inp = input("do you dare?")
                    if inp.lower() == 'y':
                        base = MapGraph(f"AllInputs/input_{group.name}.txt")
                        soln = MapGraph(best_file, base)
                        if Verifier.verify_graph(base, soln) != best_score:
                            print("Verification failed for the new best solution. Not updating.")
                            continue
                        sh.copy(best_file, save_path)
                else:
                    print(f"Best file for {group.name}: {f"OutInputs/output_{group.name}.txt"} with score {saved_score}")
            else:
                print(f"No valid scores found for {group.name}")




if __name__ == "__main__":
    if len(sys.argv) > 1:
        findBest(sys.argv[1])
    else:
        findBest()
