# Cellcharter-Local - Guides

**Pages:** 2

---

## Tools — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/tools.html

**Contents:**
- Tools
- Tools#

tl.boundaries(adata[, cluster_key, ...])

Compute the topological boundaries of sets of cells.

tl.Cluster([n_clusters, covariance_type, ...])

Cluster cells or spots based on the neighborhood aggregated features from CellCharter.

tl.ClusterAutoK(n_clusters[, max_runs, ...])

Identify the best candidates for the number of clusters.

tl.curl(adata[, cluster_key, out_key, copy])

Compute the curl score of the topological boundaries of sets of cells.

tl.elongation(adata[, cluster_key, out_key, ...])

Compute the elongation of the topological boundaries of sets of cells.

tl.linearity(adata[, cluster_key, out_key, ...])

Compute the linearity of the topological boundaries of sets of cells.

tl.purity(adata[, cluster_key, library_key, ...])

Compute the purity of the topological boundaries of sets of cells.

tl.TRVAE(adata[, condition_key, conditions, ...])

scArches's trVAE model adapted to image-based proteomics data.

cellcharter.gr.remove_intra_cluster_links

cellcharter.tl.boundaries

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
tl.boundaries
```

Example 2 (unknown):
```unknown
tl.ClusterAutoK
```

Example 3 (unknown):
```unknown
tl.elongation
```

Example 4 (unknown):
```unknown
tl.linearity
```

---

## Plotting — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/plotting.html

**Contents:**
- Plotting
- Plotting#

pl.autok_stability(autok[, save, return_ax])

Plot the clustering stability.

pl.diff_nhood_enrichment(adata, cluster_key, ...)

Plot the difference in neighborhood enrichment between conditions.

pl.enrichment(adata, group_key, label_key[, ...])

Plot a dotplot of the enrichment of label_key in group_key.

pl.nhood_enrichment(adata, cluster_key[, ...])

A modified version of squidpy's function for plotting neighborhood enrichment.

pl.proportion(adata, group_key, label_key[, ...])

Plot the proportion of y_key in x_key.

pl.boundaries(adata, sample[, library_key, ...])

Plot the boundaries of the clusters.

pl.shape_metrics(adata, condition_key[, ...])

Boxplots of the shape metrics between two conditions.

cellcharter.pl.autok_stability

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
pl.autok_stability
```

Example 2 (unknown):
```unknown
pl.diff_nhood_enrichment
```

Example 3 (unknown):
```unknown
pl.enrichment
```

Example 4 (unknown):
```unknown
pl.nhood_enrichment
```

Example 5 (unknown):
```unknown
pl.proportion
```

Example 6 (unknown):
```unknown
pl.boundaries
```

Example 7 (python):
```python
pl.shape_metrics
```

---
