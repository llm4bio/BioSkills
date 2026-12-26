---
name: peptide-livedesign
description: "LiveDesign — Compare macrocycles in LiveDesign. A head-to-tail cycle can start at any residue without changing its directed connectivity."
---

# LiveDesign

Compare macrocycles in LiveDesign. A head-to-tail cycle can start at any residue without changing its directed connectivity.

## Before you start

Use an authorized workspace or a project export. With an export alone, limit conclusions to the fields it contains.

Check project monomer definitions and linkage chemistry. Preserve original residue numbering.

## Procedure

Normalize cyclic starting positions and test a rotated copy in the multiple alignment view. Keep chain direction fixed.

## Worked example

Compare AGS and GSA as simple directed cycles. **Expected result:** Same rotation class.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Moving A from the beginning to the end rotates this simple ring. This rule assumes unchanged edge chemistry and direction.

Export aligned positions and activity from comparable assays with the original index mapping.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 121](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://www.schrodinger.com/platform/products/livedesign/)
