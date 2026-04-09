import subprocess
from pathlib import Path
import sys

def uploadOutputs(fileIn: str = ''):
    output_dir = Path("AllOutputs/")
    if fileIn == '':
        outputs = output_dir.glob("*.txt")
    else:
        outputs = [output_dir / fileIn]

    for file in outputs:
        print("submitting file:", file)
        subprocess.run(["./algobowl", "group", "output", "upload", file])


if __name__ == "__main__":
    if (len(sys.argv) > 1):
        fileIn = sys.argv[1]
        print("fileIn:", fileIn)
        uploadOutputs(fileIn)
    else:
        uploadOutputs()
