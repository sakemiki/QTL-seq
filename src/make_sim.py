# coding: UTF-8
"""
Generate the SNP-index confidence-interval table ({RIL|F2|BC1F1}_{N}_sim.txt)
for the selected bulk type and bulk number only.

Same model and output format as sim_range.py (simulation/script), but vectorised
with numpy so that one table (depth 1-300, 10,000 replicates) takes about a second.

Model (per replicate, per bulk):
  - a pool of 2N alleles is made from N individuals
      F2   : each individual has 2 independent alleles (0/1)
      RIL  : each individual has 1 allele (0/1), duplicated (homozygous)
      BC1F1: each individual has allele 0 and 1 independent allele (0/1)
  - `depth` reads are drawn from the pool with replacement
    -> number of "1" reads ~ Binomial(depth, k / 2N), k = number of 1 alleles
  - SNP-index = count / depth, delta SNP-index = bulk1 - bulk2
Columns: depth, 99% low, 99% high, 95% low, 95% high (SNP-index),
         then the same four for delta SNP-index.
"""
import os
import sys
import numpy as np

BULK_TYPE_NAME = {1: "RIL", 2: "F2", 3: "BC1F1"}

SIM_REPLICATION = 10000
MIN_DEPTH = 1
MAX_DEPTH = 300


def _allele_one_counts(rng, generation, n, reps):
    """Number of '1' alleles in the 2N-allele pool for each replicate."""
    if generation == "F2":
        return rng.binomial(2 * n, 0.5, size=reps)
    if generation == "RIL":
        return 2 * rng.binomial(n, 0.5, size=reps)
    if generation == "BC1F1":
        return rng.binomial(n, 0.5, size=reps)
    raise ValueError(f"Unknown generation: {generation}")


def _trunc6(x):
    # same as int(x * 1000000) / 1000000 in sim_range.py
    return int(float(x) * 1000000) / 1000000


def make_sim(output_folder, bulk_number, bulk_type,
             sim_replication=SIM_REPLICATION,
             mindepth=MIN_DEPTH, maxdepth=MAX_DEPTH, seed=None):
    """Write {generation}_{bulk_number}_sim.txt into output_folder and return its path.

    bulk_type: 1 = RIL, 2 = F2, 3 = BC1F1 (same codes as the GUI).
    seed: fixed per bulk type / bulk number by default, so the same settings
          always give the same table.
    """
    generation = BULK_TYPE_NAME.get(int(bulk_type))
    if generation is None:
        raise ValueError("Invalid bulk type. Please specify 1 for RIL, 2 for F2, or 3 for BC1F1.")
    n = int(bulk_number)
    if n < 1:
        raise ValueError("bulk number must be 1 or more.")

    if seed is None:
        seed = int(bulk_type) * 100000 + n
    rng = np.random.default_rng(seed)

    reps = int(sim_replication)
    p99_d = int(reps * 0.005)
    p99_u = int(reps * 0.995)
    p95_d = int(reps * 0.025)
    p95_u = int(reps * 0.975)

    out_path = os.path.join(output_folder, f"{generation}_{n}_sim.txt")
    with open(out_path, "w") as out:
        for depth in range(int(mindepth), int(maxdepth) + 1):
            # allele pools are drawn anew for every depth and replicate, as in sim_range.py
            k1 = _allele_one_counts(rng, generation, n, reps)
            k2 = _allele_one_counts(rng, generation, n, reps)
            c1 = rng.binomial(depth, k1 / (2 * n))
            c2 = rng.binomial(depth, k2 / (2 * n))

            index = np.sort(c1 / depth)
            dindex = np.sort(c1 / depth - c2 / depth)

            values = [index[p99_d], index[p99_u], index[p95_d], index[p95_u],
                      dindex[p99_d], dindex[p99_u], dindex[p95_d], dindex[p95_u]]
            out.write(str(depth) + "\t" + "\t".join(str(_trunc6(v)) for v in values) + "\n")

    return out_path


def main(output_folder, bulk_number, bulk_type):
    return make_sim(output_folder, bulk_number, bulk_type)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python make_sim.py <output_folder> <bulk_number> <bulk_type(1=RIL,2=F2,3=BC1F1)>")
    else:
        print(main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3])))
