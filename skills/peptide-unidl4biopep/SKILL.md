---
name: peptide-unidl4biopep
description: "UniDL4BioPep — Align ESM-2 features with UniDL4BioPep CNN input. The language model supplies vectors and the classifier consumes them. Padding must not influence the mean."
---

# UniDL4BioPep

Align ESM-2 features with UniDL4BioPep CNN input. The language model supplies vectors and the classifier consumes them. Padding must not influence the mean.

## Before you start

Match code, pretrained weights, preprocessing and task head to the same release. Without weights, check the inputs and report inference as pending.

Open Pretrained_model_usage_template.ipynb. Match task weights and ESM layer.

## Procedure

Exclude padding and special tokens. Verify pooled dimensions against the classifier input.

## Worked example

Pool values 2,4 and a padded 0. **Expected result:** Masked mean 3.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Average only the two real values. Including padding would lower the mean from three to two.

Map class scores to original sample order and document the positive class.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 79](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/dzjxzyd/UniDL4BioPep)
