---
name: peptide-fasta
description: "FASTA — Validate natural peptide FASTA records and duplicate identifiers. FASTA stores a name and a sequence per record. Identical text can refer to separate samples."
---

# FASTA

Validate natural peptide FASTA records and duplicate identifiers. FASTA stores a name and a sequence per record. Identical text can refer to separate samples.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Use the first header token as the ID. Concatenate wrapped sequence lines without uppercasing them.

## Run locally

Create `library.fasta` with these six lines.

```text
>a
AGS
>b
AGS
>b
aG
```

```bash
python scripts/run.py library.fasta
```

## Procedure

Check each residue against the 20 standard uppercase letters. Flag gaps, lowercase residues, stops, empty records and repeated IDs.

## Worked example

Read a:AGS, b:AGS and b:aG. **Expected result:** Only the first ID passes.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

The two b headers conflict even though their sequences differ. The lowercase a also fails the strict alphabet check.

Keep all IDs for identical sequences. Preserve modifications and crosslinks separately in HELM or BILN.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 33](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://biopython.org/docs/latest/api/Bio.SeqIO.FastaIO.html)
