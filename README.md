# BET-104: Law of Large Numbers Pipeline

Snakemake pipeline that demonstrates the **Law of Large Numbers** graphically.

Given a range 1 to `n`, it samples `k` integers from it repeatedly and shows
that the sample mean gets closer and closer to the true mean `(n+1)/2` as `k` grows.

---

## How the pipeline works

I split the logic into **3 rules**:

```
run_sim  →  merge  →  boxplot
```

- `run_sim` runs once per value of k, drawing k integers from [1,n] a total of `repeats`
  times and saving the means to a CSV (`simulations/n{n}/draws_k{k}.csv`)
- `merge` concatenates all per-k CSVs into one clean file (`simulations/n{n}/combined.csv`)
- `boxplot` reads the combined file and saves the plot

The reason for the separate merge step is that it makes the plotting script simpler —
it only needs to read one file rather than loop through a folder.

---

## File structure

```
.
├── Snakefile
├── config.yaml
├── scripts/
│   ├── run_sim.py      # simulation (one CSV per k)
│   ├── merge.py        # concatenates per-k CSVs
│   └── boxplot.py      # draws the plot
├── output/
│   └── lln_n2000.png   # final plot (n=2000)
└── simulations/        # auto-created, not pushed to git
```

---

## Requirements

```
pip install snakemake pandas matplotlib seaborn
```

or with conda:

```
conda install -c conda-forge -c bioconda snakemake pandas matplotlib seaborn
```

---

## Running the pipeline

```bash
snakemake --cores 1
```

Do a dry-run first to see what Snakemake plans to execute:

```bash
snakemake --cores 1 -n
```

---

## Changing parameters

Everything is controlled from `config.yaml`. No Python edits needed.

**Change n:**
```yaml
n: 5000   # now tests range 1–5000
```

**Add a new k value:**
```yaml
k_values:
  - 5
  - 10
  - ...
  - 5000    # just add this line
```

Re-run and Snakemake will only generate the new CSV and replot.

---

## Output (n = 2000)

The dashed red line marks the true mean of 1000.5. You can see the boxes
tighten around it as k increases — that's the Law of Large Numbers.

![plot](output/lln_n2000.png)
