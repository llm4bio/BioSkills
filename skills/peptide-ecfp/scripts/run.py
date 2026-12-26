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


from rdkit import DataStructs
from rdkit.Chem import rdFingerprintGenerator

encode = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048, includeChirality=True).GetFingerprint
left, right = [encode(parse(value)) for value in sys.argv[1:]]
if not left.GetNumOnBits() or not right.GetNumOnBits():
    raise ValueError("Empty fingerprint")
similarity = DataStructs.TanimotoSimilarity(left, right)
print(json.dumps({"bits": len(left), "on_bits": [left.GetNumOnBits(), right.GetNumOnBits()],
                  "tanimoto": similarity, "soergel_distance": 1 - similarity,
                  "dice": DataStructs.DiceSimilarity(left, right),
                  "cosine": DataStructs.CosineSimilarity(left, right)}))
