import os
import gc
import ctypes
import solverSA as sas 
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
    groupInfo = str(infile).removeprefix("AllInputs/input_").removesuffix(".txt") 
    return "run_solver_folder/" + groupInfo + '/' + "output_" + groupInfo + "-" + str(i) + ".txt"
 
def makeOutput(infile: str):
    return infile.replace("AllInputs/input", "AllOutputs/output")


def runTest(infile: str, type: str, fNum: int) -> Soln:
    outfile = "random/st1.out"
    outfile = makeTempOut(infile, fNum)
    solution = sas.runSolve(infile, outfile)

    return solution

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
    timeout_per_file = 100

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

def runOnManyllbetter(shots: int, types: set[str], files: list[str]):
    cores_to_use = mulpros.cpu_count() - 3
    
    manager = mulpros.Manager()
    results_dict = manager.dict()

    process_list = []
    timeout_per_file = 600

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
    try:
        # This is the 'magic' for Fedora/Linux
        ctypes.CDLL('libc.so.6').malloc_trim(0)
    except Exception:
        pass

def format_run_solver_folder():
    inputDir = Path("AllInputs")
    for file in inputDir.glob("*.txt"):
        name = "run_solver_folder/" + str(file).removeprefix("AllInputs/input_").removesuffix(".txt") + '/'
        path = Path(name)
        path.mkdir(exist_ok=True)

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

def main():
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
    results = runOnManyllbetter(1000, testTypes, inputFiles)

    handle_output(results)



if __name__ == "__main__":
    if len(sys.argv) == 1:
        main()

    else:
        inputFiles= ["AllInputs/input_group1173.txt"]
        testTypes: set[str] = set()
        testTypes.add("SA")
        results = runOnManyllbetter(10000, testTypes, inputFiles)
        handle_output(results)

