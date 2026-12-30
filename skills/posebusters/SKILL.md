---
name: posebusters
description: Run PoseBusters on local 3D ligand or cyclic peptide SDF poses to check molecular validity, bond geometry, steric clashes, receptor overlap, and reference agreement. Use for docking QC, PB-valid reports, or screening every structure shown in a molecular movie. Supports single complexes and batch manifests. 适用于配体或环肽的成键、原子冲突、对接构象和视频逐帧质检。
---

# PoseBusters

## Prepare the files

Work on copies. Keep coordinates in ångströms and retain the protein and pose in the same coordinate frame. Do not upload inputs. Record the source model, chains, alternate conformations and handling of waters, metals and cofactors.

- Use one or more complete 3D SDF records in `mol_pred`. Preserve bond orders, protonation, formal charges and stereochemistry. Compare connectivity against a trusted chemical template. A coordinate-only PDB can lose critical bond information.
- For a cyclic peptide, verify the intended closure and both termini in a separate covalent graph check. Confirm stereocenters against the design. Record the atom mapping and compare every exported coordinate to the source. Never guess a closure from proximity.
- For docking, put the conditioning protein in `mol_cond` as a PDB, excluding the ligand under test. Select the correct biological assembly. A duplicated ligand or a superposed competitor can cause a false clash. Keep any genuine binding-site cofactors needed for the task.
- Supply `mol_true` only for a matching reference task. Use an SDF with the same frame and documented provenance. Check that the reference and conditioning structures agree.
- Stop and document limitations for covalent receptor adducts, unsupported chemistry, or unresolved atom mappings. Default intermolecular checks may flag intentional covalent contacts.

## Choose a profile

| Profile | Required input | Use |
|---|---|---|
| `mol` | predicted SDF | Isolated chemical and geometric checks |
| `dock` | predicted SDF, protein | Bound poses without a matched reference |
| `redock` | predicted SDF, protein, reference | Same-ligand redocking including pose agreement |
| `gen` | predicted SDF, protein, reference | Reference-based generation in a pocket |
| `regen` | predicted SDF, reference | Reference-based checks without a protein |

Use the full profile by default. The corresponding `_fast` profiles skip the conformer-based internal energy comparison. For large screening batches or difficult macrocycles, explicitly name that omission when reporting fast results. Never silently switch profiles or relax a threshold after a failure.

## Run locally

Resolve `SKILL_DIR` to the directory containing this file. Reuse the pinned environment if available. On macOS, check `$HOME/Library/Caches/codex-skills/posebusters/bin/python` first. With uv, the script carries inline dependencies.

```sh
uv run --script "$SKILL_DIR/scripts/check_poses.py" --ligand ligand.sdf --protein receptor.pdb --profile dock --out audit-01
```

Alternatively use a dedicated Python 3.12 environment. Create it only if missing.

```sh
python3.12 -m venv .venv-pb
.venv-pb/bin/python -m pip install 'posebusters==0.7.1' 'rdkit==2025.9.6'
.venv-pb/bin/python "$SKILL_DIR/scripts/check_poses.py" --manifest poses.csv --profile dock_fast --out audit-02
```

For a single reference case, add `--reference reference.sdf` and select the appropriate reference profile. Use a fresh output directory per run. A batch CSV has unique IDs, with paths relative to its own directory. Add a `mol_true` column if required by the profile.

```csv
id,mol_pred,mol_cond
frame-0001,poses/0001.sdf,proteins/0001.pdb
frame-0002,poses/0002.sdf,proteins/0002.pdb
```

## Decide what can be shown

1. Inspect `report.json` for versions, input paths, SHA-256, per-record results and errors. Use `checks.csv` for the full binary test matrix. SDF positions start at zero. A job error can represent an entire unreadable file.
2. Only release rows with `status=PASS` and a complete set of boolean results. Exit 0 means all passed, 1 means failed tests, and 2 indicates invalid input, execution errors or incomplete results. Treat any missing report, unexpected exit, skipped job or unaccounted record as unresolved.
3. For a movie, use a separate matched receptor file for each changed receptor geometry. Map each displayed frame to a verified coordinate set. Reused images can reference the same pose. Validate all interpolated molecular coordinates or omit interpolation. Recheck after every coordinate edit, including minimization.
4. For protein interiors and explicit hydrogen clashes, use an additional all-atom validator such as [Probe](https://github.com/rlabduke/probe). Document hydrogen preparation and the overlap threshold. Verify the renderer preserves the intended bonds. Quarantine failures and name the failing tests.
5. Report the profile, versions, input counts, records assessed, failures, incomplete jobs and retained poses. A passing check supports plausibility under the selected tests. It cannot establish binding, affinity, confidence, absolute absence of clashes or correct peptide topology.

See the [official documentation](https://posebusters.readthedocs.io/en/latest/), [source and profile definitions](https://github.com/maabuu/posebusters) and [PoseBusters paper](https://doi.org/10.1039/D3SC04185A). This skill is an independent wrapper. Dependency licenses apply separately.
