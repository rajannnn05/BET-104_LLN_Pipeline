"""
merge.py
Concatenates all per-k CSVs into a single combined CSV.
Having one clean combined file makes the plotting step simpler
and means you can inspect all results in one place.
"""

import pandas as pd

frames = [pd.read_csv(f) for f in snakemake.input.csvs]
combined = pd.concat(frames, ignore_index=True)

# sort by k so the boxplot x-axis is in order
combined = combined.sort_values("k").reset_index(drop=True)

combined.to_csv(snakemake.output[0], index=False)
