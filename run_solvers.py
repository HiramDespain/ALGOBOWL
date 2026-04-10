import os
import gc
import ctypes
import solverSA as sas 
import solverGA as sag
import multiprocessing as mulpros
from pathlib import Path
import shutil 
from Soln import Soln
import time
import sys

'''SETUP'''
infile: str  = "AllInputs/" + ''
outfile: str = 'AllOutputs/' + ''
intermediateLoc: str = "run_solver_folder"


'''NON-PARALLELIZED FUNCTIONS'''
def makeTempOut(infile: str, i: int = 0) -> str:
    # Use Path object to handle the string manipulation
    p = Path(infile)
    # .stem gets the filename without extension (e.g., 'input_group1162')
    groupInfo = p.stem.replace("input_", "") 
    
    # Path construction: run_solver_folder/group1162/output_group1162-0.txt
    out_path = Path("run_solver_folder") / groupInfo / f"output_{groupInfo}-{i}.txt"
    return str(out_path)

def makeOutput(infile: str) -> str:
    p = Path(infile)
    # Swaps the directory and changes the prefix
    out_name = p.name.replace("input", "output")
    return str(Path("AllOutputs") / out_name)


def runTest(infile: str, type: str, fNum: int) -> Soln:
    outfile = "random/st1.out"
    outfile = makeTempOut(infile, fNum)
    #solutionSA = sas.runSolve(infile, outfile)
    solutionGA = sag.runSolve(infile, outfile)
    #if solutionGA.score > solutionSA.score:
    #  print("gen")
    #else:
    #  print("sa")
    return solutionGA #if solutionGA.score > solutionSA.score else solutionSA

def runTestSuite(shots: int, types: set[str], infile: str):
    #make Outputspace
    fNum: int = 0
    maxSoln: Soln = Soln("bad", -10000000)
    lastMax: int = 0
    for type in types:
        for _ in range(shots):
            soln = runTest(infile, type, fNum)
            if soln.score > maxSoln.score:
                maxSoln = soln
                lastMax = fNum
            fNum += 1
            
            if fNum - lastMax > 100: #if no change after 100 attempts
                break


            if fNum % 100 == 0:
                cleanup_memory()

    print(maxSoln)
    return maxSoln

def runOnMany(shots: int, types: set[str], files: list[str]):
    for file in files:
        runTestSuite(shots, types, file)
    return

'''PARALLELZIED FUNCTIONS'''
def runOnManyll(shots: int, types: set[str], files: list[str]):
    cores_to_use = mulpros.cpu_count() - 2
    manager = mulpros.Manager()
    results_dict = manager.dict()

    process_list = []
    timeout_per_file = 10000

    for file in files:
        process = mulpros.Process(target=runWrapper, args=(shots, types, file, results_dict))
        process_list.append((file, process))
        process.start()

    final_results = {}
    for filename, process in process_list:
        process.join(timeout=timeout_per_file)
        
        if process.is_alive():
            print(f"{filename} timed out")
            process.terminate() 
            process.join()   
            final_results[filename] = "TIMEOUT_ERROR"
        else:
            final_results[filename] = results_dict.get(filename)

    return final_results

def runOnManyllbetter(shots: int, types: set[str], files: list[str], timer = True):
    cores_to_use = mulpros.cpu_count() - 1
    
    manager = mulpros.Manager()
    results_dict = manager.dict()

    process_list = []
    timeout_per_file = 300 if timer else 1200

    next_process: int = 0 
    curr_processes: int = 0 

    final_results = {}
    while next_process < len(files) or process_list: #

        while curr_processes < cores_to_use and next_process < len(files):
            file = files[next_process]
            process = mulpros.Process(target=runWrapper, args=(shots, types, file, results_dict))
            process_list.append((file, process, time.time()))
            print(f"Starting process {next_process} for {file}")
            process.start()
            curr_processes += 1
            next_process += 1


        for pros_info in process_list[:]:
            file, process, pros_time = pros_info
            if not process.is_alive():
                process.join()
                process_list.remove(pros_info)
                curr_processes -= 1
                print(f"{curr_processes} active")
                final_results[file] = results_dict.get(file)

            elif time.time() - pros_time > timeout_per_file:
                print(f"{file} timed out")
                process.terminate() 
                process.join()   
                final_results[file] = "TIMEOUT_ERROR"
                process_list.remove(pros_info)
                curr_processes -= 1

        time.sleep(0.05)
    return final_results


def runWrapper(shots, types, f, results_dict):
    result = runTestSuite(shots, types, f)
    results_dict[f] = result

'''MAIN AND THINGS'''
def cleanup_memory():
    gc.collect()
    # Only run malloc_trim if we are on a Linux system
    if sys.platform.startswith('linux'):
        try:
            ctypes.CDLL('libc.so.6').malloc_trim(0)
        except Exception:
            pass

def format_run_solver_folder():
    inputDir = Path("AllInputs")
    base_run_dir = Path("run_solver_folder")
    
    for file_path in inputDir.glob("*.txt"):
        # Get 'group1162' from 'input_group1162.txt'
        folder_name = file_path.stem.replace("input_", "")
        target_dir = base_run_dir / folder_name
        target_dir.mkdir(parents=True, exist_ok=True)

def handle_output(results):
    fullSum: int = 0
    for inPath in results:
        if isinstance(results[inPath], Soln):
            fullSum += results[inPath].score
            outPath:str = makeOutput(inPath)
            results[inPath].outFile

            if not os.path.exists(outPath):
                shutil.copyfile(results[inPath].outFile, outPath)
            else:
                with open(outPath, 'r') as of:
                    currScore: int = int(of.readline().strip())
                    if currScore < results[inPath].score:
                        print("replacing: " + inPath )
                        print("Old Score: " + str(currScore) + "  New Score: " + str(results[inPath].score))
                        shutil.copyfile(results[inPath].outFile, outPath)
    print("overall score: " + str(fullSum))

def main3():
    testTypes: set[str] = set()
    testTypes.add("SA")
    #runTestSuite(1000, testTypes, "AllInputs/input_group1162.txt")
    inputDir = Path("AllInputs")
    inputFiles: list[str] = [str(f) for f in inputDir.glob("*.txt")]

    #THESE ARE FILES THAT ALREADY HAVE REALLY GOOD SOLUTIONS, or they break things
    solvedFiles = set([ "AllInputs/input_group1193.txt", "AllInputs/input_group1188.txt"])
    
   ##These ones are just really slow, so I pulled them out 
    inputFiles.remove("AllInputs/input_group1204.txt")
    inputFiles.remove("AllInputs/input_group1183.txt")
    inputFiles.remove("AllInputs/input_group1173.txt")
    inputFiles.remove("AllInputs/input_group1166.txt")

    for file in solvedFiles:
        inputFiles.remove(file)
    results = runOnManyllbetter(100, testTypes, inputFiles)

    handle_output(results)

def main():
    testTypes = {"SA"}
    inputDir = Path("AllInputs")
    
    all_files = list(inputDir.glob("*.txt"))

    solved_names = {
        #Good soln
        "input_group1161.txt",
        "input_group1162.txt",
        "input_group1163.txt",
        "input_group1164.txt",
        "input_group1166.txt",
        "input_group1167.txt",
        "input_group1168.txt",
        "input_group1169.txt",
        "input_group1171.txt",
        "input_group1173.txt",
        "input_group1174.txt",
        "input_group1175.txt",
        "input_group1176.txt",
        "input_group1178.txt",
        "input_group1184.txt",
        "input_group1188.txt",
        "input_group1189.txt",
        "input_group1192.txt",
        "input_group1193.txt", 
        "input_group1194.txt",
        "input_group1195.txt",
        "input_group1196.txt",
        "input_group1197.txt",
        "input_group1198.txt",
        "input_group1199.txt",
        "input_group1202.txt",
        "input_group1203.txt",
        "input_group1208.txt",
        ""

        #Slow
        "input_group1204.txt",
        "input_group1183.txt",
        "input_group1173.txt",
        "input_group1166.txt",
        "input_group1177.txt", 
        "input_group0000.txt"
    }

    inputFiles = [
        str(f) for f in all_files 
        if f.name not in solved_names
    ]

    results = runOnManyllbetter(1, testTypes, inputFiles)
    handle_output(results)

if __name__ == "__main__":
    if len(sys.argv) == 1:
        main()

    else:
        inputFiles= ["AllInputs/input_group1173.txt"]
        inputFiles = [sys.argv[1]]
        testTypes: set[str] = set()
        testTypes.add("SA")
        results = runOnManyllbetter(10, testTypes, inputFiles, timer=False)
        handle_output(results)

