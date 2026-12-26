import json
import sys
from pepfunn.sequence import Sequence


def check(sequence):
    if not sequence or set(sequence) - set("ACDEFGHIKLMNPQRSTVWY"):
        raise ValueError("Expected standard uppercase amino acids")
    return sequence


value, = sys.argv[1:]
result = Sequence(check(value))
print(json.dumps({key: getattr(result, key) for key in
                  ("sequence", "pH", "netCharge", "solubility_rules_failed", "synthesis_rules_failed")}))
