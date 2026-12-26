---
name: peptide-uniref
description: "UniRef — Check UniRef cluster membership and sequence provenance. A cluster may contain many proteins. A short peptide can be shared by more than one parent."
---

# UniRef

Check UniRef cluster membership and sequence provenance. A cluster may contain many proteins. A short peptide can be shared by more than one parent.

## Before you start

Record the release, search terms, access date and stable identifiers. Preserve raw matches so that ambiguous records can be revisited.

Specify a release and UniRef100, UniRef90 or UniRef50. Query by protein accession.

## Procedure

Separate the representative sequence from member accessions. Check whether short fragments map to multiple parents.

## Worked example

Locate AG in parents MAG and AGS. **Expected result:** Two potential parents.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Both parent sequences contain the query. Retain both accessions until another field resolves the match.

Return cluster IDs, release and unresolved mappings.

## Sources

[Erckes et al., 2026 — Text, p.11, ref. 76](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://www.uniprot.org/uniref)
