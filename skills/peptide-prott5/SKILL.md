---
name: peptide-prott5
description: "ProtT5 / Prot-T5-XL — Extract ProtT5 encoder representations. The end-of-sequence marker can be present in the attention mask. Remove it before pooling residues."
---

# ProtT5 / Prot-T5-XL

Extract ProtT5 encoder representations. The end-of-sequence marker can be present in the attention mask. Remove it before pooling residues.

## Before you start

Match code, pretrained weights, preprocessing and task head to the same release. Without weights, check the inputs and report inference as pending.

Fix model size, pretraining corpus and precision. Space residue tokens and log unknowns.

## Procedure

Read encoder hidden states only. Remove the end token and padding using the tokenizer metadata.

## Worked example

Take two residues from AG,EOS,PAD. **Expected result:** Two retained positions.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

An attention mask may still include EOS. Use both the mask and the original residue count.

Return per-residue features and pooled width with sequence IDs.

## Sources

[Erckes et al., 2026 — Text, p.11, ref. 74, 75](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://huggingface.co/Rostlab/prot_t5_xl_uniref50)
