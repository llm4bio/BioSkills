import json
import sys
from cyclicpeptide.SequenceTransformer import read_sequence

value, = sys.argv[1:]
syntax, nodes, edges = read_sequence(value)
if not nodes:
    raise ValueError("No monomers recognized")
print(json.dumps({"syntax": syntax, "nodes": nodes, "extra_edges": edges}))
