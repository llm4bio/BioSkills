---
name: peptide-pubchem-fp
description: "PubChem Fingerprint — Read the 881-bit PubChem structural fingerprint. The fingerprint includes a length header and padding. Counting the header as structure data shifts all keys."
---

# PubChem Fingerprint

Read the 881-bit PubChem structural fingerprint. The fingerprint includes a length header and padding. Counting the header as structure data shifts all keys.

## Before you start

Retrieve the cited definitions before reproducing the full method. Record deviations, especially missing dictionaries or model parameters.

Match CID to the intended stereo form and request Fingerprint2D. Retain the original Base64 string.

## Procedure

Decode Base64. Interpret the first four bytes as a big-endian bit length. Require 881 bits and 111 payload bytes.

## Worked example

Decode a synthetic 881-bit header and 111-byte payload. **Expected result:** 881 useful bits and seven padding bits.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The payload contains 888 bits. The first 881 carry features, and the last seven are unused.

Read the payload most significant bit first and discard the final seven padding bits. Record CID and retrieval date.

## Sources

[Erckes et al., 2026 — Text, p.9, ref. 48](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://pubchem.ncbi.nlm.nih.gov/)
