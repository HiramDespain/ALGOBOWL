Verifier.py verifies a given solution, map pair
MapGraph.py hold the map information and MapGraph
comunSolve will hold a solver based on community partitioning, maybe we'll see if I get to that.

test.py is just garbage ig idk

I told Judith I wouldn't work on this any further until break starts, 
so I am including this todo list so I can remember what changes I wanted to implement
^^ WHICH WAS CLEARLY VIOLATED!

TODO:
 - Overhaul Verifier so it uses exceptions and try catch things instead of the weird boolean logic I have there
     - maybe I'm not sure if I even want to do this thing.  
 - add better documentation/comments in MapGraph.py
 - test that the output type read in works correctly, I was too lazy to test it.
 - add a test into mapgraph that makes sure the dimensions in the file are correct; I forgot to add this to the prev. commit :(

DONE: (kinda)
 - add better documentation/comments in Verifier.py
 - Update MapGraph.py to match the correct input format 
    - add portal count verification???
 - add better documentation/comments in Verifier.py 
 - Complete Scoring system in Verifier
    - Perhaps the wall check may need to be removed, if they allow an excess of walls with decreasing score. 
