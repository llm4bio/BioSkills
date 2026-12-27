import json
import re
import sys
from collections import Counter
from cyclicpeptide.SequenceTransformer import read_sequence

def prepare_input(value):
    if "@" in value:
        nodes, *links = value.split("@")
        if not nodes.endswith(" ") or not all(re.fullmatch(r"\d+,\d+", link.strip()) for link in links):
            raise ValueError("Write graph edges as 'Ala,Gly,Ser @0,2'")
        return nodes.strip() + "".join(" @" + link.strip() for link in links)
    if "," in re.sub(r"\([^)]*\)", "", value):
        return value
    if "." in value:
        raise ValueError("Supply one chain at a time. Preserve salts and other chains separately.")
    if "cyclo" in value and not re.fullmatch(r"cyclo\[[^\[\]]+\]", value):
        raise ValueError("Use a complete cyclo[...] wrapper for a backbone cycle")
    core = value.removeprefix("cyclo[").removesuffix("]") if value.startswith("cyclo[") else value
    if core.endswith(("-", "-D", "-L", "-DL")):
        raise ValueError("Expected a monomer after the final separator or stereo prefix")
    if core.count("(") != core.count(")"):
        raise ValueError("Unbalanced monomer annotations")
    marks = Counter(re.findall(r"\((\d+)\)", core))
    if any(count != 2 for count in marks.values()):
        raise ValueError("Each numeric connection label needs exactly two endpoints")
    numbers = {label: index for index, label in enumerate(marks, start=1)}
    return re.sub(r"\((\d+)\)", lambda match: f"({numbers[match[1]]})", value)


value, = sys.argv[1:]
prepared = prepare_input(value.strip())
syntax, nodes, edges = read_sequence(prepared)
if not nodes or any(not node.strip() for node in nodes):
    raise ValueError("No monomers recognized")
if syntax in ("IUPAC condensed", "Amino acid chain"):
    expected = len(re.findall(r"\(\d+\)", prepared)) // 2 + int(prepared.startswith("cyclo["))
    if len(edges) != expected:
        raise ValueError("Some connection annotations could not be parsed")
seen = set()
for edge in edges:
    if len(edge) != 2 or min(edge) < 0 or max(edge) >= len(nodes) or edge[0] == edge[1]:
        raise ValueError(f"Invalid zero-based connection: {edge}")
    key = tuple(sorted(edge))
    if key in seen:
        raise ValueError(f"Ambiguous duplicate connection: {edge}")
    seen.add(key)
print(json.dumps({"syntax": syntax, "nodes": nodes, "extra_edges": edges}))
