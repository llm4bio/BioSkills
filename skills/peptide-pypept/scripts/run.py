import sys
import pandas as pd
from pyPept.sequence import Sequence
from pyPept.molecule import Molecule

if hasattr(pd.options, "future") and hasattr(pd.options.future, "infer_string"):
    pd.options.future.infer_string = False
biln, = sys.argv[1:]
print(Molecule(Sequence(biln)).get_molecule("Smiles"))
