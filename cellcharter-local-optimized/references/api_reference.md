# Cellcharter-Local-Optimized - Api Reference

**Pages:** 1

---

## API — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/api.html

**Contents:**
- API
- Contents
- API#
- Graph#
- Tools#
- Plotting#

gr.aggregate_neighbors(adata, n_layers[, ...])

Aggregate the features from each neighborhood layers and concatenate them, and optionally with the cells' features, into a single vector.

gr.nhood_enrichment(adata, cluster_key[, ...])

A modified version of squidpy's neighborhood enrichment.

gr.remove_long_links(adata[, ...])

Remove links between cells at a distance bigger than a certain percentile of all positive distances.

gr.remove_intra_cluster_links(adata, cluster_key)

Remove links between cells that belong to the same cluster.

tl.Cluster([n_clusters, covariance_type, ...])

Cluster cells or spots based on the neighborhood aggregated features from CellCharter.

tl.ClusterAutoK(n_clusters[, max_runs, ...])

Identify the best candidates for the number of clusters.

tl.TRVAE(adata[, condition_key, conditions, ...])

scArches's trVAE model adapted to image-based proteomics data.

pl.autok_stability(autok[, save, return_ax])

Plot the clustering stability.

pl.nhood_enrichment(adata, cluster_key[, ...])

A modified version of squidpy's function for plotting neighborhood enrichment.

pl.proportion(adata, group_key, label_key[, ...])

Plot the proportion of y_key in x_key.

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
gr.aggregate_neighbors
```

Example 2 (unknown):
```unknown
gr.nhood_enrichment
```

Example 3 (unknown):
```unknown
gr.remove_long_links
```

Example 4 (unknown):
```unknown
gr.remove_intra_cluster_links
```

Example 5 (unknown):
```unknown
tl.ClusterAutoK
```

Example 6 (unknown):
```unknown
pl.autok_stability
```

Example 7 (unknown):
```unknown
pl.nhood_enrichment
```

Example 8 (unknown):
```unknown
pl.proportion
```

---
