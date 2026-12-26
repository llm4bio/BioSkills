---
name: peptide-alignment
description: "Needleman–Wunsch / Levenshtein — Compute a global alignment and Levenshtein edit distance. Edit distance counts the minimum number of single-residue changes. A gap represents an insertion or deletion."
---

# Needleman–Wunsch / Levenshtein

Compute a global alignment and Levenshtein edit distance. Edit distance counts the minimum number of single-residue changes. A gap represents an insertion or deletion.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Use uppercase standard residues. Treat each insertion, deletion and substitution as one edit.

## Run locally

```bash
python -m pip install biopython
python scripts/run.py AGS AGTS
```

## Procedure

Align globally with zero match score and unit penalties for each unmatched residue including terminal gaps.

## Worked example

Compare AGS with AGTS. **Expected result:** One insertion.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

Insert T between G and S. The optimal alignment places a gap in the shorter sequence.

Return one optimal alignment and edit count. Flag ties and tokenize modified monomers separately.

## Sources

[Erckes et al., 2026 — Text, p.11, ref. 85, 90](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://biopython.org/)
