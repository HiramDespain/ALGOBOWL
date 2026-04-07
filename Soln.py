from dataclasses import dataclass

@dataclass(frozen=True)
class Soln:
    outFile: str
    score: int


