import csv
import json
import sys
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

seed = int(sys.argv[3]) if len(sys.argv) > 3 else 42
with open(sys.argv[1], encoding="utf-8-sig", newline="") as stream:
    reader = csv.reader(stream)
    header = [field.strip() for field in next(reader, [])]
    rows = list(reader)
if any(len(row) != len(header) for row in rows):
    raise ValueError("Rows must match the header width")
if len(header) < 3 or len(set(header)) != len(header) or not all(header):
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
clusters = int(sys.argv[2])
if not 1 < clusters <= len(np.unique(matrix, axis=0)):
    raise ValueError("Check requested clusters against distinct rows")
output["seed"] = seed
model = KMeans(n_clusters=clusters, n_init=10, random_state=seed)
labels = model.fit_predict(matrix)
distances = model.transform(matrix)
output["clusters"] = labels.tolist()
output["sizes"] = np.bincount(labels).tolist()
output["representatives"] = []
for cluster, column in enumerate(distances.T):
    members = np.flatnonzero(labels == cluster)
    nearest = members[np.argmin(column[members])]
    output["representatives"].append(ids[nearest])
print(json.dumps(output, allow_nan=False))
