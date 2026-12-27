import json
import re
import sys
import selfies
from rdkit import Chem


def parse(value):
    if not value or any(char.isspace() for char in value):
        raise ValueError("Expected a single plain SMILES")
    molecule = Chem.MolFromSmiles(value)
    if molecule is None:
        raise ValueError("Invalid SMILES")
    return molecule


direction, value = sys.argv[1:]
if direction == "smiles":
    smiles = value
    encoded = selfies.encoder(value)
elif direction == "selfies":
    if not all(re.fullmatch(r"(?:\[[^\[\]\s]+\])+", part) for part in value.split(".")):
        raise ValueError("Expected bracketed SELFIES tokens with nonempty components")
    encoded = value
    smiles = selfies.decoder(value)
    if smiles.count(".") != value.count("."):
        raise ValueError("A SELFIES component decoded to an empty molecule")
else:
    raise ValueError("Choose smiles or selfies")
decoded = selfies.decoder(encoded)
roundtrip = selfies.decoder(selfies.encoder(decoded))
graphs = {Chem.MolToSmiles(parse(item)) for item in (smiles, decoded, roundtrip)}
print(json.dumps({"smiles": smiles, "selfies": encoded, "same_graph": len(graphs) == 1}))
sys.exit(int(len(graphs) != 1))
