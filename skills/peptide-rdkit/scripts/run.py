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


from rdkit.Chem import Descriptors, rdMolDescriptors

if len(sys.argv) < 2:
    raise SystemExit("Provide at least one SMILES argument")

for value in sys.argv[1:]:
    molecule = parse(value)
    print(json.dumps({
        "input": value,
        "formula": rdMolDescriptors.CalcMolFormula(molecule),
        "exact_mass_Da": Descriptors.ExactMolWt(molecule),
        "average_mass_Da": Descriptors.MolWt(molecule),
        "TPSA_A2": Descriptors.TPSA(molecule),
        "HBA": Descriptors.NumHAcceptors(molecule),
        "HBD": Descriptors.NumHDonors(molecule)
    }))
