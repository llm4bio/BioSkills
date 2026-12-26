import json
import sys
from cyclicpeptide.SequenceTransformer import read_sequence

value, = sys.argv[1:]
syntax, nodes, edges = read_sequence(value)
if not nodes or any(not node.strip() for node in nodes):
    raise ValueError("No monomers recognized")
seen = set()
for edge in edges:
    if len(edge) != 2 or min(edge) < 0 or max(edge) >= len(nodes) or edge[0] == edge[1]:
        raise ValueError(f"Invalid zero-based connection: {edge}")
    key = tuple(sorted(edge))
    if key in seen:
        raise ValueError(f"Ambiguous duplicate connection: {edge}")
    seen.add(key)
print(json.dumps({"syntax": syntax, "nodes": nodes, "extra_edges": edges}))
