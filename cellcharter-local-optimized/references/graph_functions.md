# Cellcharter-Local-Optimized - Graph Functions

**Pages:** 7

---

## cellcharter.gr.remove_long_links — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.gr.remove_long_links.html

**Contents:**
- cellcharter.gr.remove_long_links
- Contents
- cellcharter.gr.remove_long_links#

Remove links between cells at a distance bigger than a certain percentile of all positive distances.

It is designed for data with generic coordinates.

adata (AnnData) – Annotated data object.

distance_percentile (float (default: 99.0)) – Percentile of the distances between cells over which links are trimmed after the network is built.

connectivity_key (Optional[str] (default: None)) – Key in anndata.AnnData.obsp where spatial connectivities are stored. Default is: anndata.AnnData.obsp ['spatial_connectivities'].

distances_key (Optional[str] (default: None)) – Key in anndata.AnnData.obsp where spatial distances are stored. Default is: anndata.AnnData.obsp ['{{Key.obsp.spatial_dist()}}'].

neighs_key (Optional[str] (default: None)) – Key in anndata.AnnData.uns where the parameters from gr.spatial_neighbors are stored. Default is: anndata.AnnData.uns ['{{Key.uns.spatial_neighs()}}'].

copy (bool (default: False)) – If True, return the result, otherwise save it to the adata object.

tuple[csr_matrix, csr_matrix] | None

If copy = True, returns a tuple with the new spatial connectivities and distances matrices. Otherwise, modifies the adata with the following keys: anndata.AnnData.obsp ['{{connectivity_key}}'] - the new spatial connectivities. anndata.AnnData.obsp ['{{distances_key}}'] - the new spatial distances. anndata.AnnData.uns ['{{neighs_key}}'] - dict containing parameters.

If copy = True, returns a tuple with the new spatial connectivities and distances matrices.

anndata.AnnData.obsp ['{{connectivity_key}}'] - the new spatial connectivities.

anndata.AnnData.obsp ['{{distances_key}}'] - the new spatial distances.

anndata.AnnData.uns ['{{neighs_key}}'] - dict containing parameters.

cellcharter.gr.nhood_enrichment

cellcharter.gr.remove_intra_cluster_links

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
remove_long_links()
```

Example 2 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 3 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 4 (unknown):
```unknown
['spatial_connectivities']
```

Example 5 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 6 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 7 (unknown):
```unknown
['{{Key.obsp.spatial_dist()}}']
```

Example 8 (unknown):
```unknown
anndata.AnnData.uns
```

Example 9 (unknown):
```unknown
anndata.AnnData.uns
```

Example 10 (unknown):
```unknown
['{{Key.uns.spatial_neighs()}}']
```

Example 11 (unknown):
```unknown
copy = True
```

Example 12 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 13 (unknown):
```unknown
['{{connectivity_key}}']
```

Example 14 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 15 (unknown):
```unknown
['{{distances_key}}']
```

Example 16 (unknown):
```unknown
anndata.AnnData.uns
```

Example 17 (unknown):
```unknown
['{{neighs_key}}']
```

Example 18 (unknown):
```unknown
remove_long_links()
```

---

## cellcharter.gr.diff_nhood_enrichment — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.gr.diff_nhood_enrichment.html

**Contents:**
- cellcharter.gr.diff_nhood_enrichment
- Contents
- cellcharter.gr.diff_nhood_enrichment#

Differential neighborhood enrichment between conditions.

adata (AnnData) – Annotated data object.

cluster_key (str) – Key in anndata.AnnData.obs where clustering is stored.

condition_key (str) – Key in anndata.AnnData.obs where the sample condition is stored.

condition_groups (Optional[tuple[str, str]] (default: None)) – The condition groups to compare. If None, all conditions in condition_key will be used.

connectivity_key (Optional[str] (default: None)) – Key in anndata.AnnData.obsp where spatial connectivities are stored. Default is: anndata.AnnData.obsp ['spatial_connectivities'].

pvalues (bool (default: False)) – If True, compute the p-values for each differential neighborhood enrichment through permutation of the condition key for each Z-dimension.

library_key (str | None (default: 'library_id')) – If multiple library_id, column in anndata.AnnData.obs which stores mapping between library_id and obs. Used only if pvalues is True to permute the condition labels.

n_perms (int (default: 1000)) – Number of permutations to use to compute the expected neighborhood enrichment if pvalues is True.

n_jobs (Optional[int] (default: None)) – Number of jobs to run in parallel if pvalues is True. -1 means using all processors.

copy (bool (default: False)) – If True, return the result, otherwise save it to the adata object.

nhood_kwargs – Keyword arguments for gr.nhood_enrichment(). The following arguments are not allowed: n_perms pvalues n_jobs

If copy = True, returns a dict of all pairwise differential neighborhood enrichments between conditions stored as {condition1}_{condition2}. The differential neighborhood enrichment is a dict with the following keys: 'enrichment' - the differential neighborhood enrichment. 'pvalue' - the enrichment pvalues (if pvalues is True).

If copy = True, returns a dict of all pairwise differential neighborhood enrichments between conditions stored as {condition1}_{condition2}. The differential neighborhood enrichment is a dict with the following keys:

'enrichment' - the differential neighborhood enrichment.

'pvalue' - the enrichment pvalues (if pvalues is True).

cellcharter.gr.connected_components

cellcharter.gr.enrichment

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
diff_nhood_enrichment()
```

Example 2 (unknown):
```unknown
anndata.AnnData.obs
```

Example 3 (unknown):
```unknown
anndata.AnnData.obs
```

Example 4 (unknown):
```unknown
condition_key
```

Example 5 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 6 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 7 (unknown):
```unknown
['spatial_connectivities']
```

Example 8 (unknown):
```unknown
'library_id'
```

Example 9 (unknown):
```unknown
gr.nhood_enrichment()
```

Example 10 (unknown):
```unknown
copy = True
```

Example 11 (unknown):
```unknown
{condition1}_{condition2}
```

Example 12 (unknown):
```unknown
'enrichment'
```

Example 13 (unknown):
```unknown
diff_nhood_enrichment()
```

---

## cellcharter.gr.enrichment — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.gr.enrichment.html

**Contents:**
- cellcharter.gr.enrichment
- Contents
- cellcharter.gr.enrichment#

Compute the enrichment of label_key in group_key.

adata (AnnData) – Annotated data object.

group_key (str) – Key in anndata.AnnData.obs where groups are stored.

label_key (str) – Key in anndata.AnnData.obs where labels are stored.

pvalues (bool (default: False)) – If True, compute empirical p-values by permutation. It will result in a slower computation.

n_perms (int (default: 1000)) – Number of permutations to compute empirical p-values.

log (bool (default: True)) – If True use log2 fold change, otherwise use fold change.

observed_expected (bool (default: False)) – If True, return also the observed and expected proportions.

copy (bool (default: False)) – If True, return the result, otherwise save it to the adata object.

DataFrame | tuple[DataFrame, DataFrame, DataFrame] | None

If copy = True, returns a dict with the following keys: 'enrichment' - the enrichment values. 'pvalue' - the enrichment pvalues (if pvalues is True). 'observed' - the observed proportions (if observed_expected is True). 'expected' - the expected proportions (if observed_expected is True). Otherwise, modifies the adata with the following keys: anndata.AnnData.uns ['{group_key}_{label_key}_nhood_enrichment'] - the above mentioned dict. anndata.AnnData.uns ['{group_key}_{label_key}_nhood_enrichment']['params'] - the parameters used.

'enrichment' - the enrichment values.

'pvalue' - the enrichment pvalues (if pvalues is True).

'observed' - the observed proportions (if observed_expected is True).

'expected' - the expected proportions (if observed_expected is True).

anndata.AnnData.uns ['{group_key}_{label_key}_nhood_enrichment'] - the above mentioned dict.

anndata.AnnData.uns ['{group_key}_{label_key}_nhood_enrichment']['params'] - the parameters used.

cellcharter.gr.diff_nhood_enrichment

cellcharter.gr.nhood_enrichment

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
enrichment()
```

Example 2 (unknown):
```unknown
anndata.AnnData.obs
```

Example 3 (unknown):
```unknown
anndata.AnnData.obs
```

Example 4 (unknown):
```unknown
copy = True
```

Example 5 (unknown):
```unknown
'enrichment'
```

Example 6 (unknown):
```unknown
pvalues is True
```

Example 7 (unknown):
```unknown
observed_expected is True
```

Example 8 (unknown):
```unknown
observed_expected is True
```

Example 9 (unknown):
```unknown
anndata.AnnData.uns
```

Example 10 (unknown):
```unknown
['{group_key}_{label_key}_nhood_enrichment']
```

Example 11 (unknown):
```unknown
anndata.AnnData.uns
```

Example 12 (unknown):
```unknown
['{group_key}_{label_key}_nhood_enrichment']['params']
```

Example 13 (unknown):
```unknown
enrichment()
```

---

## cellcharter.gr.remove_intra_cluster_links — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.gr.remove_intra_cluster_links.html

**Contents:**
- cellcharter.gr.remove_intra_cluster_links
- Contents
- cellcharter.gr.remove_intra_cluster_links#

Remove links between cells that belong to the same cluster.

Used in cellcharter.gr.nhood_enrichment() to consider only interactions between cells of different clusters.

adata (AnnData) – Annotated data object.

cluster_key (str) – Key in anndata.AnnData.obs of the cluster labeling to consider.

connectivity_key (Optional[str] (default: None)) – Key in anndata.AnnData.obsp where spatial connectivities are stored. Default is: anndata.AnnData.obsp ['spatial_connectivities'].

distances_key (Optional[str] (default: None)) – Key in anndata.AnnData.obsp where spatial distances are stored. Default is: anndata.AnnData.obsp ['{{Key.obsp.spatial_dist()}}'].

copy (bool (default: False)) – If True, return the result, otherwise save it to the adata object.

tuple[csr_matrix, csr_matrix] | None

If copy = True, returns a tuple with the new spatial connectivities and distances matrices. Otherwise, modifies the adata with the following keys: anndata.AnnData.obsp ['{{connectivity_key}}'] - the new spatial connectivities. anndata.AnnData.obsp ['{{distances_key}}'] - the new spatial distances.

If copy = True, returns a tuple with the new spatial connectivities and distances matrices.

anndata.AnnData.obsp ['{{connectivity_key}}'] - the new spatial connectivities.

anndata.AnnData.obsp ['{{distances_key}}'] - the new spatial distances.

cellcharter.gr.remove_long_links

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
remove_intra_cluster_links()
```

Example 2 (unknown):
```unknown
cellcharter.gr.nhood_enrichment()
```

Example 3 (unknown):
```unknown
anndata.AnnData.obs
```

Example 4 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 5 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 6 (unknown):
```unknown
['spatial_connectivities']
```

Example 7 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 8 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 9 (unknown):
```unknown
['{{Key.obsp.spatial_dist()}}']
```

Example 10 (unknown):
```unknown
copy = True
```

Example 11 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 12 (unknown):
```unknown
['{{connectivity_key}}']
```

Example 13 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 14 (unknown):
```unknown
['{{distances_key}}']
```

Example 15 (unknown):
```unknown
remove_intra_cluster_links()
```

---

## cellcharter.gr.aggregate_neighbors — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.gr.aggregate_neighbors.html

**Contents:**
- cellcharter.gr.aggregate_neighbors
- Contents
- cellcharter.gr.aggregate_neighbors#

Aggregate the features from each neighborhood layers and concatenate them, and optionally with the cells’ features, into a single vector.

adata (AnnData) – Annotated data object.

n_layers (Union[int, list]) – Which neighborhood layers to aggregate from. If int, the output vector includes the cells’ features and the aggregated features of the neighbors until the layer at distance n_layers, i.e. cells | 1-hop neighbors | … | n_layers-hop. If list, every element corresponds to the distances at which the neighbors’ features will be aggregated and concatenated. For example, [0, 1, 3] corresponds to cells|1-hop neighbors|3-hop neighbors.

aggregations (Union[str, list, None] (default: 'mean')) – Which functions to use to aggregate the neighbors features. Default: `mean.

connectivity_key (Optional[str] (default: None)) – Key in anndata.AnnData.obsp where spatial connectivities are stored.

use_rep (Optional[str] (default: None)) – Key of the features. If None, adata.X is used. Else, the key is used to access the field in the AnnData .obsm mapping.

sample_key (Optional[str] (default: None)) – Key in anndata.AnnData.obs where the sample labels are stored. Must be different from None if adata contains multiple samples.

out_key (Optional[str] (default: 'X_cellcharter')) – Key in anndata.AnnData.obsm where the output matrix is stored if copy = False.

copy (bool (default: False)) – If True, return the result, otherwise save it to the adata object.

If copy = True, returns a numpy.ndarray of the features aggregated and concatenated. Otherwise, modifies the adata with the following key: anndata.AnnData.obsm ['{{out_key}}'] - the above mentioned numpy.ndarray.

If copy = True, returns a numpy.ndarray of the features aggregated and concatenated.

anndata.AnnData.obsm ['{{out_key}}'] - the above mentioned numpy.ndarray.

cellcharter.gr.connected_components

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
aggregate_neighbors()
```

Example 2 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 3 (unknown):
```unknown
anndata.AnnData.obs
```

Example 4 (unknown):
```unknown
'X_cellcharter'
```

Example 5 (unknown):
```unknown
anndata.AnnData.obsm
```

Example 6 (unknown):
```unknown
copy = False
```

Example 7 (unknown):
```unknown
copy = True
```

Example 8 (unknown):
```unknown
numpy.ndarray
```

Example 9 (unknown):
```unknown
anndata.AnnData.obsm
```

Example 10 (unknown):
```unknown
['{{out_key}}']
```

Example 11 (unknown):
```unknown
numpy.ndarray
```

Example 12 (unknown):
```unknown
aggregate_neighbors()
```

---

## cellcharter.gr.connected_components — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.gr.connected_components.html

**Contents:**
- cellcharter.gr.connected_components
- Contents
- cellcharter.gr.connected_components#

Compute the connected components of the spatial graph.

adata (AnnData) – Annotated data object.

cluster_key (Optional[str] (default: None)) – Key in anndata.AnnData.obs where the cluster labels are stored. If None, the connected components are computed on the whole dataset.

min_cells (int (default: 250)) – Minimum number of cells for a connected component to be considered.

connectivity_key (Optional[str] (default: None)) – Key in anndata.AnnData.obsp where spatial connectivities are stored. Default is: anndata.AnnData.obsp ['spatial_connectivities'].

out_key (str (default: 'component')) – Key in anndata.AnnData.obs where the output matrix is stored if copy = False.

copy (bool (default: False)) – If True, return the result, otherwise save it to the adata object.

If copy = True, returns a numpy.ndarray with the connected components labels. Otherwise, modifies the adata with the following key: anndata.AnnData.obs ['{{out_key}}'] - - the above mentioned numpy.ndarray.

If copy = True, returns a numpy.ndarray with the connected components labels.

anndata.AnnData.obs ['{{out_key}}'] - - the above mentioned numpy.ndarray.

cellcharter.gr.aggregate_neighbors

cellcharter.gr.diff_nhood_enrichment

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
connected_components()
```

Example 2 (unknown):
```unknown
anndata.AnnData.obs
```

Example 3 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 4 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 5 (unknown):
```unknown
['spatial_connectivities']
```

Example 6 (unknown):
```unknown
'component'
```

Example 7 (unknown):
```unknown
anndata.AnnData.obs
```

Example 8 (unknown):
```unknown
copy = False
```

Example 9 (unknown):
```unknown
copy = True
```

Example 10 (unknown):
```unknown
numpy.ndarray
```

Example 11 (unknown):
```unknown
anndata.AnnData.obs
```

Example 12 (unknown):
```unknown
['{{out_key}}']
```

Example 13 (unknown):
```unknown
numpy.ndarray
```

Example 14 (unknown):
```unknown
connected_components()
```

---

## cellcharter.gr.nhood_enrichment — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.gr.nhood_enrichment.html

**Contents:**
- cellcharter.gr.nhood_enrichment
- Contents
- cellcharter.gr.nhood_enrichment#

A modified version of squidpy’s neighborhood enrichment.

This function computes the neighborhood enrichment between clusters in the spatial graph. It allows for the computation of the expected neighborhood enrichment using the analytical formula or by permutation. The analytical version is much faster, but the version based on permutation allows to estimate p-values for each enrichment value.

Setting the symmetric parameter to False allows to compute the neighborhood enrichment between cell1 and cell2 as the ratio between the number of links between cell1 and cell2 and the total number of links of cell1. This results in enrichment values that are not symmetric, i.e. the neighborhood enrichment between cell1 and cell2 is not equal to the enrichment between cell2 and cell1.

adata (AnnData) – Annotated data object.

cluster_key (str) – Key in anndata.AnnData.obs where clustering is stored.

connectivity_key (Optional[str] (default: None)) – Key in anndata.AnnData.obsp where spatial connectivities are stored. Default is: anndata.AnnData.obsp ['spatial_connectivities'].

only_inter (bool (default: True)) – Consider only links between cells that belong to the different clusters.

symmetric (bool (default: False)) – If True, the neighborhood enrichment between cell1 and cell2 is equal to the enrichment between cell2 and cell1.

pvalues (bool (default: False)) – If True, compute the p-values for each neighborhood enrichment value using permutation of the cluster labels.

n_perms (int (default: 1000)) – Number of permutations to use to compute the expected neighborhood enrichment if pvalues is True.

n_jobs (int (default: 1)) – Number of jobs to run in parallel if pvalues is True.

batch_size (int (default: 10)) – Number of permutations to run in each batch if pvalues is True.

copy (bool (default: False)) – If True, return the result, otherwise save it to the adata object.

observed_expected (bool (default: False)) – If True, return the observed and expected neighborhood proportions.

If copy = True, returns a dict with the following keys: 'enrichment' - the neighborhood enrichment. 'pvalue' - the enrichment pvalues (if pvalues is True). 'observed' - the observed neighborhood proportions (if observed_expected is True). 'expected' - the expected neighborhood proportions (if observed_expected is True). Otherwise, modifies the adata with the following key: anndata.AnnData.uns ['{cluster_key}_nhood_enrichment'] - the above mentioned dict. anndata.AnnData.uns ['{cluster_key}_nhood_enrichment']['params'] - the parameters used.

'enrichment' - the neighborhood enrichment.

'pvalue' - the enrichment pvalues (if pvalues is True).

'observed' - the observed neighborhood proportions (if observed_expected is True).

'expected' - the expected neighborhood proportions (if observed_expected is True).

anndata.AnnData.uns ['{cluster_key}_nhood_enrichment'] - the above mentioned dict.

anndata.AnnData.uns ['{cluster_key}_nhood_enrichment']['params'] - the parameters used.

cellcharter.gr.enrichment

cellcharter.gr.remove_long_links

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
nhood_enrichment()
```

Example 2 (unknown):
```unknown
anndata.AnnData.obs
```

Example 3 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 4 (unknown):
```unknown
anndata.AnnData.obsp
```

Example 5 (unknown):
```unknown
['spatial_connectivities']
```

Example 6 (unknown):
```unknown
copy = True
```

Example 7 (unknown):
```unknown
'enrichment'
```

Example 8 (unknown):
```unknown
observed_expected is True
```

Example 9 (unknown):
```unknown
observed_expected is True
```

Example 10 (unknown):
```unknown
anndata.AnnData.uns
```

Example 11 (unknown):
```unknown
['{cluster_key}_nhood_enrichment']
```

Example 12 (unknown):
```unknown
anndata.AnnData.uns
```

Example 13 (unknown):
```unknown
['{cluster_key}_nhood_enrichment']['params']
```

Example 14 (unknown):
```unknown
nhood_enrichment()
```

---
