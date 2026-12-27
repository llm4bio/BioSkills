import json
import sys
from rdkit import Chem
from mapchiral import mapchiral


def parse(value):
    if not value or any(char.isspace() for char in value):
        raise ValueError("Expected a single plain SMILES")
    molecule = Chem.MolFromSmiles(value)
    if molecule is None:
        raise ValueError("Invalid SMILES")
    if molecule.GetNumBonds() == 0:
        raise ValueError("MAP4C requires a bonded structure for a meaningful comparison")
    return molecule


left, right = [mapchiral.encode(parse(value), max_radius=2, n_permutations=2048)
               for value in sys.argv[1:]]
print(json.dumps({"map4c_similarity": float(mapchiral.jaccard_similarity(left, right))}))
