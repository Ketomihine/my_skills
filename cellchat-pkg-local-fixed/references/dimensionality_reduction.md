# Cellchat-Pkg-Local-Fixed - Dimensionality Reduction

**Pages:** 3

---

## Dimension reduction using PCA

**URL:** http://127.0.0.1:9160/man_html/runPCA.html

**Contents:**
- Dimension reduction using PCA
  - Description
  - Usage
  - Arguments

Dimension reduction using PCA

input data (samples in rows, features in columns)

the number of components to keep

whether use weighted pc.scores

**Examples:**

Example 1 (unknown):
```unknown
runPCA(data.use, do.fast = T, dimPC = 50, seed.use = 42, weight.by.var = T)
```

Example 2 (R):
```R
runPCA(data.use, do.fast = T, dimPC = 50, seed.use = 42, weight.by.var = T)
```

Example 3 (unknown):
```unknown
weight.by.var
```

---

## Compute the eigengap of a given matrix for inferring the number of clusters

**URL:** http://127.0.0.1:9160/man_html/computeEigengap.html

**Contents:**
- Compute the eigengap of a given matrix for inferring the number of clusters
  - Description
  - Usage
  - Arguments

Compute the eigengap of a given matrix for inferring the number of clusters

truncated consensus matrix

**Examples:**

Example 1 (unknown):
```unknown
computeEigengap(CM, tau = NULL, tol = 0.01)
```

Example 2 (R):
```R
computeEigengap(CM, tau = NULL, tol = 0.01)
```

---

## Run UMAP

**URL:** http://127.0.0.1:9160/man_html/runUMAP.html

**Contents:**
- Run UMAP
  - Description
  - Usage
  - Arguments

This determines the number of neighboring points used in local approximations of manifold structure. Larger values will result in more global structure being preserved at the loss of detailed local structure. In general this parameter should often be in the range 5 to 50.

The dimension of the space to embed into.

This determines the choice of metric used to measure distance in the input space.

the number of training epochs to be used in optimizing the low dimensional embedding. Larger values result in more accurate embeddings. If NULL is specified, a value will be selected based on the size of the input dataset (200 for large datasets, 500 for small).

The initial learning rate for the embedding optimization.

This controls how tightly the embedding is allowed compress points together. Larger values ensure embedded points are moreevenly distributed, while smaller values allow the algorithm to optimise more accurately with regard to local structure. Sensible values are in the range 0.001 to 0.5.

he effective scale of embedded points. In combination with min.dist this determines how clustered/clumped the embedded points are.

Interpolate between (fuzzy) union and intersection as the set operation used to combine local fuzzy simplicial sets to obtain a global fuzzy simplicial sets.

The local connectivity required - i.e. the number of nearest neighbors that should be assumed to be connected at a local level. The higher this value the more connected the manifold becomes locally. In practice this should be not more than the local intrinsic dimension of the manifold.

Weighting applied to negative samples in low dimensional embedding optimization. Values higher than one will result in greater weight being given to negative samples.

The number of negative samples to select per positive sample in the optimization process. Increasing this value will result in greater repulsive force being applied, greater optimization cost, but slightly more accuracy.

More specific parameters controlling the embedding. If NULL, these values are set automatically as determined by min. dist and spread.

More specific parameters controlling the embedding. If NULL, these values are set automatically as determined by min. dist and spread.

Set a random seed. By default, sets the seed to 42.

other parameters used in UMAP

**Examples:**

Example 1 (unknown):
```unknown
runUMAP(
  data.use,
  n_neighbors = 30L,
  n_components = 2L,
  metric = "correlation",
  n_epochs = NULL,
  learning_rate = 1,
  min_dist = 0.3,
  spread = 1,
  set_op_mix_ratio = 1,
  local_connectivity = 1L,
  repulsion_strength = 1,
  negative_sample_rate = 5,
  a = NULL,
  b = NULL,
  seed.use = 42L,
  metric_kwds = NULL,
  angular_rp_forest = FALSE,
  verbose = FALSE
)
```

Example 2 (R):
```R
runUMAP(
  data.use,
  n_neighbors = 30L,
  n_components = 2L,
  metric = "correlation",
  n_epochs = NULL,
  learning_rate = 1,
  min_dist = 0.3,
  spread = 1,
  set_op_mix_ratio = 1,
  local_connectivity = 1L,
  repulsion_strength = 1,
  negative_sample_rate = 5,
  a = NULL,
  b = NULL,
  seed.use = 42L,
  metric_kwds = NULL,
  angular_rp_forest = FALSE,
  verbose = FALSE
)
```

Example 3 (unknown):
```unknown
n_neighbors
```

Example 4 (unknown):
```unknown
n_components
```

Example 5 (unknown):
```unknown
learning_rate
```

Example 6 (unknown):
```unknown
set_op_mix_ratio
```

Example 7 (unknown):
```unknown
local_connectivity
```

Example 8 (unknown):
```unknown
repulsion_strength
```

Example 9 (unknown):
```unknown
negative_sample_rate
```

Example 10 (unknown):
```unknown
metric_kwds
```

Example 11 (unknown):
```unknown
angular_rp_forest
```

---
