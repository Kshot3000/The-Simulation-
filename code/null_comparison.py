"""How well do maps of two UNRELATED sources match after alignment?
Baseline for the 0.990 observer agreement in the paper."""
import numpy as np
from space_from_entanglement import align, distances, ground_correlations, mds, mutual_information

rng = np.random.default_rng(7)

def random_map():
    A = rng.normal(size=(50, 50))
    return mds(distances(mutual_information(ground_correlations(A + A.T))))[0]

r = [align(random_map(), random_map())[2] for _ in range(200)]
print(f"mean {np.mean(r):.2f}, max {np.max(r):.2f} over {len(r)} pairs")
