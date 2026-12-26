import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

records = []
for line in Path(sys.argv[1]).read_text(encoding="utf-8-sig").splitlines():
    if line.startswith(">"):
        records.append([line[1:].strip(), []])
    elif line.strip():
        if not records:
            raise ValueError("Sequence before first header")
        records[-1][1].append(line)
if not records:
    raise ValueError("Empty FASTA")
rows = [(header.split()[0] if header else "", "".join(parts)) for header, parts in records]
counts = Counter(name for name, sequence in rows)
matches = defaultdict(list)
for name, sequence in rows:
    matches[sequence].append(name)
for name, sequence in rows:
    invalid = [(index, char) for index, char in enumerate(sequence, 1)
               if char not in "ACDEFGHIKLMNPQRSTVWY"]
    print(json.dumps({"id": name, "sequence": sequence, "length": len(sequence),
                      "duplicate_id": counts[name] > 1, "invalid": invalid,
                      "matching_ids": matches[sequence], "valid": bool(name and sequence and not invalid and counts[name] == 1)}))
