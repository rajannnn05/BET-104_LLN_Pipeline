"""
run_sim.py
Uses the Snakemake `script:` directive, so parameters come from the
`snakemake` object rather than argparse.

For a given k and n:
  - draw k integers uniformly from [1, n], `reps` times
  - record the mean of each draw
  - save to a CSV with columns: k, mean
"""

import random
import pandas as pd
import os

upper    = snakemake.params.upper       # n (range 1..n)
num_draws = snakemake.params.num_draws  # k (how many integers per draw)
reps     = snakemake.params.reps        # number of repeats

rows = []
for _ in range(reps):
    sample = [random.randint(1, upper) for _ in range(num_draws)]
    rows.append({"k": num_draws, "mean": sum(sample) / len(sample)})

df = pd.DataFrame(rows)

os.makedirs(os.path.dirname(snakemake.output[0]), exist_ok=True)
df.to_csv(snakemake.output[0], index=False)
