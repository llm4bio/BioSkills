import json
import sys
from rdkit import Chem


def parse(value):
    if not value or any(char.isspace() for char in value):
        raise ValueError("Expected a single plain SMILES")
    molecule = Chem.MolFromSmiles(value)
    if molecule is None:
        raise ValueError("Invalid SMILES")
    return molecule


if len(sys.argv) < 2:
    raise SystemExit("Provide at least one SMILES argument")

for value in sys.argv[1:]:
    molecule = parse(value)
    print(json.dumps({
        "input": value,
        "canonical": Chem.MolToSmiles(molecule),
        "components": len(Chem.GetMolFrags(molecule)),
        "centers": Chem.FindMolChiralCenters(molecule, includeUnassigned=True)
    }))
