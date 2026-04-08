import subprocess
from pathlib import Path
import sys

def uploadOutputs(fileIn: str = ""):
    output_dir = Path("AllOutputs/")
    outputs = output_dir.glob("*.txt")
    for file in outputs:
        print("submitting file:", file)
        subprocess.run(["./algobowl", "group", "output", "upload", file])


if __name__ == "__main__":
    uploadOutputs()
