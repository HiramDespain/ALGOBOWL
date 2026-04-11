from MapGraph import MapGraph
from Verifier import Verifier
from networkx import *
from VerifiedVerifier import *


vv = verVer("AllInputs/input_group1163.txt", "AllOutputs/output_group1163.txt")
print("1163", vv.runVerifier())

vv = verVer("AllInputs/input_group1227.txt", "AllOutputs/output_group1227.txt")
print("1227", vv.runVerifier())
