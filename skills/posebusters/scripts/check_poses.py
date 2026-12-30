#!/usr/bin/env python3
"""Fail-closed PoseBusters batch reporting for local SDF records."""
# /// script
# requires-python = ">=3.10"
# dependencies = ["posebusters==0.7.1", "rdkit==2025.9.6"]
# ///
import argparse
import csv
import hashlib
import json
import sys
from importlib.metadata import version
from pathlib import Path

import numpy as np
from posebusters import PoseBusters

ROLES = {"mol": (), "dock": ("mol_cond",), "redock": ("mol_cond", "mol_true"),
         "gen": ("mol_cond", "mol_true"), "regen": ("mol_true",)}
FILES = ("mol_pred", "mol_cond", "mol_true")


def digest(path):
    with path.open("rb") as stream:
        h = hashlib.sha256()
        for block in iter(lambda: stream.read(1048576), b""):
            h.update(block)
        return h.hexdigest()


def audit(job, base, runner, profile):
    info = {"id": job["id"], "profile": profile}
    try:
        args = {}
        for key in ("mol_pred", *ROLES[profile.removesuffix("_fast")]):
            name = (job.get(key) or "").strip()
            if not name:
                raise ValueError(f"Missing {key}")
            path = base / Path(name).expanduser()
            info[key] = name
            info[f"{key}_sha256"] = digest(path)
            args[key] = path
        ligand = args["mol_pred"]
        if ligand.suffix.lower() != ".sdf":
            raise ValueError("Supply an uncompressed SDF with explicit topology")
        with ligand.open("rb") as src:
            total, tail = 0, False
            for line in src:
                if line.strip() == b"$$$$":
                    total += 1
                    tail = False
                elif line.strip():
                    tail = True
        if not total or tail:
            raise ValueError("Empty or unterminated SDF")
        df = runner.bust(**args, full_report=False)
        nchecks = sum(len(m.get("chosen_binary_test_output", [])) for m in runner.config["modules"])
        if len(df) != total or list(df.index.get_level_values("position")) != list(range(total)):
            raise ValueError(f"Expected {total} ordered SDF records, received {len(df)}")
        if not nchecks or len(df.columns) != nchecks or not df.columns.is_unique:
            raise ValueError("Unexpected binary test schema")
        if any(digest(path) != info[key + "_sha256"] for key, path in args.items()):
            raise ValueError("Input changed during evaluation")
        rows = []
        for (_, _, pos), data in df.iterrows():
            tests = {key: bool(v) if isinstance(v, (bool, np.bool_)) else None
                     for key, v in data.items()}
            failed = [key for key, v in tests.items() if v is False]
            unknown = [key for key, v in tests.items() if v is None]
            state = "INCOMPLETE" if unknown else ("FAIL" if failed else "PASS")
            rows.append(dict(info, position=int(pos), status=state, failed=failed,
                             missing=unknown, tests=tests))
        return rows
    except Exception as exc:
        return [dict(info, position=None, status="ERROR", error=f"{type(exc).__name__}: {exc}",
                     failed=[], missing=[], tests={})]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--manifest", type=Path, help="CSV with id,mol_pred[,mol_cond,mol_true]")
    source.add_argument("--ligand")
    p.add_argument("--protein")
    p.add_argument("--reference")
    p.add_argument("--profile", choices=[name+s for name in ROLES for s in ("", "_fast")],
                   default="dock")
    p.add_argument("--out", required=True, type=Path, help="New directory for results")
    a = p.parse_args()
    if a.manifest:
        if a.protein or a.reference:
            p.error("Provide all manifest paths in the CSV")
        base = a.manifest.resolve().parent
        with a.manifest.open(encoding="utf-8-sig", newline="") as stream:
            jobs = list(csv.DictReader(stream))
    else:
        base = Path.cwd()
        jobs = [dict(id="input", mol_pred=a.ligand, mol_cond=a.protein, mol_true=a.reference)]
    ids = [(r.get("id") or "").strip() for r in jobs]
    if not ids or not all(ids) or len(set(ids)) != len(ids):
        p.error("Expected non-empty jobs with unique non-empty IDs")
    for job, ident in zip(jobs, ids):
        job["id"] = ident
        for k in FILES[1:]:
            if job.get(k) and k not in ROLES[a.profile.removesuffix("_fast")]:
                p.error(f"Profile {a.profile} does not assess {k}")
    if a.out.exists():
        p.error("Choose a new output directory to protect earlier results")
    runner = PoseBusters(config=a.profile, max_workers=0)
    results = [row for job in jobs for row in audit(job, base, runner, a.profile)]
    counts = {s: sum(row["status"] == s for row in results)
              for s in ("PASS", "FAIL", "INCOMPLETE", "ERROR")}
    report = dict(versions={k: version(k) for k in ("posebusters", "rdkit", "numpy", "pandas")},
                  profile=a.profile, jobs=len(jobs), counts=counts, results=results)
    a.out.mkdir(parents=True)
    (a.out/"report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n", encoding="utf8")
    names = sorted({test for row in results for test in row["tests"]})
    cols = ["id", "position", "status", "profile", "failed", "missing", "error"]
    cols += [f + "_sha256" for f in FILES] + names
    with (a.out/"checks.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=cols, extrasaction="ignore")
        writer.writeheader()
        for row in results:
            flat = dict(row, failed="|".join(row["failed"]), missing="|".join(row["missing"]),
                        **row["tests"])
            for key, value in flat.items():
                if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
                    flat[key] = "'" + value
            writer.writerow(flat)
    print(json.dumps(counts))
    if counts["ERROR"] or counts["INCOMPLETE"]:
        return 2
    return int(counts["FAIL"] > 0)


if __name__ == "__main__":
    sys.exit(main())
