---
name: peptide-protbert
description: "ProtBERT — Prepare ProtBERT inputs and check residue embeddings. ProtBERT expects amino acids as separate tokens. Some rare symbols map to an unknown marker."
---

# ProtBERT

Prepare ProtBERT inputs and check residue embeddings. ProtBERT expects amino acids as separate tokens. Some rare symbols map to an unknown marker.

## Before you start

Match code, pretrained weights, preprocessing and task head to the same release. Without weights, check the inputs and report inference as pending.

Use the model card convention for case and rare residues. Separate amino acids by spaces.

## Procedure

Mask special and padding tokens in last_hidden_state. Track original positions through replacements.

## Worked example

Apply the standard U,Z,O,B replacement to AUZ. **Expected result:** A X X.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The two X tokens preserve the residue count while losing the original residue identities. Save the original string.

Report mapped letters, retained length and vector dimensions for each peptide.

## Sources

[Erckes et al., 2026 — Text, p.11, ref. 74, 75](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://huggingface.co/Rostlab/prot_bert)
