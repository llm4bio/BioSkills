import re
import sys
from rdkit import Chem

value, = sys.argv[1:]
if not re.fullmatch(r"PEPTIDE1\{[ACDEFGHIKLMNPQRSTVWY](?:\.[ACDEFGHIKLMNPQRSTVWY])*\}[$]{4}(?:V2\.0)?", value):
    raise ValueError("Requires a single unmodified standard peptide without explicit links")
molecule = Chem.MolFromHELM(value.removesuffix("V2.0"))
if molecule is None:
    raise ValueError("HELM parse failed")
print(Chem.MolToSmiles(molecule))
