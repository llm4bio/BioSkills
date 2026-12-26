import csv
import json
import sys
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

with open(sys.argv[1], encoding="utf-8-sig", newline="") as stream:
    header, *rows = csv.reader(stream)
if any(len(row) != len(header) for row in rows):
    raise ValueError("Rows must match the header width")
if len(set(header)) != len(header) or any(not field.strip() for field in header):
    raise ValueError("Expected unique, nonempty column names")
ids = [row[0].strip() for row in rows]
values = np.asarray([row[1:] for row in rows], dtype=float)
if len(set(ids)) != len(ids) or "" in ids or len(ids) < 3:
    raise ValueError("Need at least three distinct nonempty IDs with one row each")
if values.shape[1] != len(header) - 1 or values.shape[1] < 2 or not np.isfinite(values).all():
    raise ValueError("Check numeric features and header")
if not np.any(values.std(axis=0)):
    raise ValueError("All columns are constant")
matrix = StandardScaler().fit_transform(values)
output = {"ids": ids, "features": header[1:],
          "means": values.mean(axis=0).tolist(), "std": values.std(axis=0).tolist()}
model = PCA(n_components=2)
output["coordinates"] = model.fit_transform(matrix).tolist()
output["explained_fraction"] = model.explained_variance_ratio_.tolist()
output["axes"] = model.components_.tolist()
print(json.dumps(output, allow_nan=False))
