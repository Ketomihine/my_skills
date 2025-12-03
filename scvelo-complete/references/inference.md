# Scvelo-Complete - Inference

**Pages:** 5

---

## scvelo.inference.get_labeling_times — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.inference.get_labeling_times.html

**Contents:**
- scvelo.inference.get_labeling_times

Get labeling times in dataset.

See [Weiler et al., 2024].

adata – AnnData object.

time_key – Column of adata.obs containing labeling time information.

List of labeling times.

© Copyright 2024, Theislab.

---

## scvelo.inference.get_n_neighbors — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.inference.get_n_neighbors.html

**Contents:**
- scvelo.inference.get_n_neighbors

Get number of neighbors required to include n_nontrivial_counts counts per labeling time.

See [Weiler et al., 2024].

adata – AnnData object.

labeling_time_mask (Dict[float, ndarray]) – Dictionary with labeling times as keys and masks to subset to relevant observations as values.

obs_dist_argsort (Dict[float, ndarray]) – Dictionary with argsorted pairwise distances per labeling_time_point.

n_nontrivial_counts (int) – Number of non-trivial counts to consider for each labeling time point.

use_rep – Representation to use for identifying number of neighbors.

sparse_op (bool) – Boolean flag to run operations on sparse or dense matrix.

Number of neighbors to use for each gene and cell. Returned as a dictionary with variable names as keys and Pandas DataFrame of size (n_obs x n_labeling_times) as values.

Number of neighbors to use for each gene and cell. Returned as a dictionary with variable names as keys

and Pandas DataFrame of size (n_obs x n_labeling_times) as values.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (unknown):
```unknown
n_nontrivial_counts
```

Example 2 (unknown):
```unknown
(n_obs x n_labeling_times)
```

---

## scvelo.inference.get_labeling_time_mask — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.inference.get_labeling_time_mask.html

**Contents:**
- scvelo.inference.get_labeling_time_mask

Get number of neighbors required to include n_nontrivial_counts counts per labeling time.

See [Weiler et al., 2024].

adata (AnnData) – AnnData object.

time_key (str) – Column in adata.obs containing labeling time of each observation.

labeling_times (List[float]) – List of labeling times.

Dictionary with labeling times as keys and masks to subset to relevant observations as values.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (unknown):
```unknown
n_nontrivial_counts
```

---

## scvelo.inference.get_parameters — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.inference.get_parameters.html

**Contents:**
- scvelo.inference.get_parameters

Estimates parameters of splicing kinetics from metabolic labeling data.

See [Weiler et al., 2024].

adata (AnnData) – AnnData object containing data.

use_rep (Optional[str]) – Layer name containing labeled mRNA data.

time_key (str) – Column in adata.obs with labeling time of observations.

experiment_key (str) – Column in adata.obs with experimt type of observations.

x0 (List[float]) – The initial parameter estimate to use if provided.

n_job – Number of optimization problems to solve in parallel.

Estimated parameters alpha (transcription rate), gamma (degradation rate), r0 (initial GEX if data from chase experiment is included), and success (flag if optimization ran successfully).

© Copyright 2024, Theislab.

---

## scvelo.inference.get_obs_dist_argsort — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.inference.get_obs_dist_argsort.html

**Contents:**
- scvelo.inference.get_obs_dist_argsort

Calculate argsorted pairwise distances per labeling_time_point.

See [Weiler et al., 2024].

adata (AnnData) – AnnData object.

labeling_time_mask (Dict[float, ndarray]) – Dictionary assigning each labeling time a mask to subset observations.

Dictionary argsorted pairwise distances per labeling_time_point.

© Copyright 2024, Theislab.

---
