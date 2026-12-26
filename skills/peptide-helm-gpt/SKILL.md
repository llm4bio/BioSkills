---
name: peptide-helm-gpt
description: "HELM-GPT — Check HELM-GPT outputs for complete notation and score coverage. Generated text can end midway through a polymer. Syntax is the first check before building a graph."
---

# HELM-GPT

Check HELM-GPT outputs for complete notation and score coverage. Generated text can end midway through a polymer. Syntax is the first check before building a graph.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Inspect generate.py exports for truncated sections, unknown monomers and link endpoints.

## Procedure

Track syntactically complete records, successful graph reconstructions and scored molecules separately.

## Worked example

Compare a complete AG chain with an incomplete string. **Expected result:** One parses.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

A missing closing brace prevents the parser from completing the chain. Separate syntax failures from scoring failures.

Return failure stages and independent KRAS and permeability fields with units or score direction.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 41](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/charlesxu90/helm-gpt)
