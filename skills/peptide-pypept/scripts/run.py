import re
import sys
from collections import Counter
import pandas as pd
from pyPept.sequence import Sequence
from pyPept.molecule import Molecule

if hasattr(pd.options, "future") and hasattr(pd.options.future, "infer_string"):
    pd.options.future.infer_string = False
biln, = sys.argv[1:]
links = re.findall(r"\((\d+),(\d+)\)", biln)
if any(int(group) < 1 for label, group in links):
    raise ValueError("BILN attachment groups start at 1")
counts = Counter(int(label) for label, group in links)
if any(count != 2 for count in counts.values()):
    raise ValueError("Each BILN link ID must have exactly two endpoints")
print(Molecule(Sequence(biln)).get_molecule("Smiles"))
