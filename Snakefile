configfile: "config.yaml"

# pipeline entry point: ask for the final boxplot
rule all:
    input:
        expand("output/lln_n{n}.png", n=config["n"])

# rule 1: run the simulation for one value of k, write a CSV
rule run_sim:
    output:
        "simulations/n{n}/draws_k{k}.csv"
    params:
        upper = lambda wildcards: int(wildcards.n),
        num_draws = lambda wildcards: int(wildcards.k),
        reps = config["repeats"]
    script:
        "scripts/run_sim.py"

# rule 2: merge all CSVs for a given n into one combined file
rule merge:
    input:
        csvs = lambda wildcards: expand(
            "simulations/n{n}/draws_k{k}.csv",
            n=wildcards.n,
            k=config["k_values"]
        )
    output:
        "simulations/n{n}/combined.csv"
    script:
        "scripts/merge.py"

# rule 3: generate the boxplot from the combined CSV
rule boxplot:
    input:
        "simulations/n{n}/combined.csv"
    output:
        "output/lln_n{n}.png"
    params:
        n = lambda wildcards: int(wildcards.n)
    script:
        "scripts/boxplot.py"
