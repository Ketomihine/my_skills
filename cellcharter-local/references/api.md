# Cellcharter-Local - Api

**Pages:** 23

---

## cellcharter.tl.elongation — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.tl.elongation.html

**Contents:**
- cellcharter.tl.elongation
- Contents
- cellcharter.tl.elongation#

Compute the elongation of the topological boundaries of sets of cells.

It computes the minimum bounding rectangle of the polygon and divides the length of the minor axis by the length of the major axis.

adata (AnnData) – Annotated data object.

cluster_key (str (default: 'component')) – Key in anndata.AnnData.obs where the cluster labels are stored.

out_key (str (default: 'elongation')) – Key in anndata.AnnData.obs where the metric values are stored if copy = False.

copy (bool (default: False)) – If True, return the result, otherwise save it to the adata object.

None | dict[int, float]

If copy = True, returns a dict with the cluster labels as keys and the elongation as values. Otherwise, modifies the adata with the following key: anndata.AnnData.uns ['shape_{{cluster_key}}']['{{out_key}}'] - - the above mentioned dict.

If copy = True, returns a dict with the cluster labels as keys and the elongation as values.

anndata.AnnData.uns ['shape_{{cluster_key}}']['{{out_key}}'] - - the above mentioned dict.

cellcharter.tl.linearity

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
elongation()
```

Example 2 (unknown):
```unknown
'component'
```

Example 3 (unknown):
```unknown
anndata.AnnData.obs
```

Example 4 (unknown):
```unknown
'elongation'
```

Example 5 (unknown):
```unknown
anndata.AnnData.obs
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
anndata.AnnData.uns
```

Example 9 (unknown):
```unknown
['shape_{{cluster_key}}']['{{out_key}}']
```

Example 10 (unknown):
```unknown
elongation()
```

---

## cellcharter.pl.diff_nhood_enrichment — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.pl.diff_nhood_enrichment.html

**Contents:**
- cellcharter.pl.diff_nhood_enrichment
- Contents
- cellcharter.pl.diff_nhood_enrichment#

Plot the difference in neighborhood enrichment between conditions.

The difference is computed by cellcharter.gr.diff_nhood_enrichment().

adata (AnnData) – Annotated data object.

cluster_key (str) – Key in anndata.AnnData.obs where clustering is stored.

condition_key (str) – Key in adata.obs that stores the sample condition (e.g., normal vs disease).

condition_groups (Optional[list[str]] (default: None)) – Restrict the conditions to these clusters. If None, all groups are plotted.

hspace (float (default: 0.25)) – Height space between panels.

wspace (Optional[float] (default: None)) – Width space between panels.

ncols (int (default: 1)) – Number of panels per row.

nhood_kwargs (Any) – Keyword arguments for cellcharter.pl.nhood_enrichment().

Nothing, just plots the figure and optionally saves the plot.

cellcharter.pl.autok_stability

cellcharter.pl.enrichment

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
diff_nhood_enrichment()
```

Example 2 (unknown):
```unknown
cellcharter.gr.diff_nhood_enrichment()
```

Example 3 (unknown):
```unknown
anndata.AnnData.obs
```

Example 4 (unknown):
```unknown
cellcharter.pl.nhood_enrichment()
```

Example 5 (unknown):
```unknown
diff_nhood_enrichment()
```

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

## cellcharter.pl.boundaries — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.pl.boundaries.html

**Contents:**
- cellcharter.pl.boundaries
- Contents
- cellcharter.pl.boundaries#

Plot the boundaries of the clusters.

adata (AnnData) – Annotated data object.

sample (str) – Sample to plot.

library_key (str (default: 'sample')) – Key in anndata.AnnData.obs where the sample labels are stored.

component_key (str (default: 'component')) – Key in anndata.AnnData.obs where the component labels are stored.

alpha_boundary (float (default: 0.5)) – Transparency of the boundaries.

show_cells (bool (default: True)) – Whether to show the cells or not.

Nothing, just plots the figure and optionally saves the plot.

cellcharter.pl.proportion

cellcharter.pl.shape_metrics

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
boundaries()
```

Example 2 (unknown):
```unknown
anndata.AnnData.obs
```

Example 3 (unknown):
```unknown
'component'
```

Example 4 (unknown):
```unknown
anndata.AnnData.obs
```

Example 5 (unknown):
```unknown
boundaries()
```

---

## cellcharter.tl.linearity — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.tl.linearity.html

**Contents:**
- cellcharter.tl.linearity
- Contents
- cellcharter.tl.linearity#

Compute the linearity of the topological boundaries of sets of cells.

It rasterizes the polygon and computes the skeleton of the rasterized image. Then, it computes the longest path in the skeleton and divides it by the total length of the skeleton. Branches that are shorter than min_ratio times the total length of the skeleton are removed because are not considered real branches.

adata (AnnData) – Annotated data object.

cluster_key (str (default: 'component')) – Key in anndata.AnnData.obs where the cluster labels are stored.

out_key (str (default: 'linearity')) – Key in anndata.AnnData.obs where the metric values are stored if copy = False.

height (int (default: 1000)) – Height of the rasterized image. The width is computed automatically to preserve the aspect ratio of the polygon. Higher values lead to more precise results but also higher memory usage.

min_ratio (float (default: 0.05)) – Minimum ratio between the length of a branch and the total length of the skeleton to be considered a real branch and not be removed.

copy (bool (default: False)) – If True, return the result, otherwise save it to the adata object.

None | dict[int, float]

If copy = True, returns a dict with the cluster labels as keys and the linearity as values. Otherwise, modifies the adata with the following key: anndata.AnnData.uns ['shape_{{cluster_key}}']['{{out_key}}'] - - the above mentioned dict.

If copy = True, returns a dict with the cluster labels as keys and the linearity as values.

anndata.AnnData.uns ['shape_{{cluster_key}}']['{{out_key}}'] - - the above mentioned dict.

cellcharter.tl.elongation

cellcharter.tl.purity

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
linearity()
```

Example 2 (unknown):
```unknown
'component'
```

Example 3 (unknown):
```unknown
anndata.AnnData.obs
```

Example 4 (unknown):
```unknown
'linearity'
```

Example 5 (unknown):
```unknown
anndata.AnnData.obs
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
anndata.AnnData.uns
```

Example 9 (unknown):
```unknown
['shape_{{cluster_key}}']['{{out_key}}']
```

Example 10 (unknown):
```unknown
linearity()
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

## cellcharter.pl.enrichment — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.pl.enrichment.html

**Contents:**
- cellcharter.pl.enrichment
- Contents
- cellcharter.pl.enrichment#

Plot a dotplot of the enrichment of label_key in group_key.

adata (AnnData) – Annotated data object.

group_key (str) – Key in anndata.AnnData.obs where groups are stored.

label_key (str) – Key in anndata.AnnData.obs where labels are stored.

dot_scale (float (default: 3)) – Scale of the dots.

group_cluster (bool (default: True)) – If True, display groups ordered according to hierarchical clustering.

label_cluster (bool (default: False)) – If True, display labels ordered according to hierarchical clustering.

groups (Optional[list] (default: None)) – The groups for which to show the enrichment.

labels (Optional[list] (default: None)) – The labels for which to show the enrichment.

show_pvalues (bool (default: False)) – If True, show p-values as colors.

significance (Optional[float] (default: None)) – If not None, show fold changes with a p-value above this threshold in a lighter color.

enriched_only (bool (default: True)) – If True, display only enriched values and hide depleted values.

significant_only (bool (default: False)) – If True, display only significant values and hide non-significant values.

size_threshold (Optional[float] (default: None)) – Threshold for the size of the dots. Enrichment or depletions with absolute value above this threshold will have all the same size.

palette (Union[str, ListedColormap, None] (default: None)) – Colormap for the enrichment values. It must be a diverging colormap.

figsize (tuple[float, float] | None (default: (7, 5))) – Size of the figure in inches.

save (Union[str, Path, None] (default: None)) – Whether to save the plot.

kwargs – Keyword arguments for matplotlib.pyplot.scatter().

cellcharter.pl.diff_nhood_enrichment

cellcharter.pl.nhood_enrichment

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
ListedColormap
```

Example 5 (python):
```python
matplotlib.pyplot.scatter()
```

Example 6 (unknown):
```unknown
enrichment()
```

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

## cellcharter.tl.purity — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.tl.purity.html

**Contents:**
- cellcharter.tl.purity
- Contents
- cellcharter.tl.purity#

Compute the purity of the topological boundaries of sets of cells.

It computes the purity of each cluster as the ratio between the number of cells of the cluster that are within the boundary and the total number of cells within the boundary.

adata (AnnData) – Annotated data object.

cluster_key (str (default: 'component')) – Key in anndata.AnnData.obs where the cluster labels are stored.

library_key (str (default: 'sample')) – Key in anndata.AnnData.obs where the sample labels are stored.

out_key (str (default: 'purity')) – Key in anndata.AnnData.obs where the metric values are stored if copy = False.

exterior (bool (default: False)) – If True, the computation of the purity ignores the polygon’s internal holes.

copy (bool (default: False)) – If True, return the result, otherwise save it to the adata object.

None | dict[int, float]

If copy = True, returns a dict with the cluster labels as keys and the purity as values. Otherwise, modifies the adata with the following key: anndata.AnnData.uns ['shape_{{cluster_key}}']['{{out_key}}'] - - the above mentioned dict.

If copy = True, returns a dict with the cluster labels as keys and the purity as values.

anndata.AnnData.uns ['shape_{{cluster_key}}']['{{out_key}}'] - - the above mentioned dict.

cellcharter.tl.linearity

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
'component'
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
anndata.AnnData.obs
```

Example 5 (unknown):
```unknown
copy = False
```

Example 6 (unknown):
```unknown
copy = True
```

Example 7 (unknown):
```unknown
anndata.AnnData.uns
```

Example 8 (unknown):
```unknown
['shape_{{cluster_key}}']['{{out_key}}']
```

---

## cellcharter.pl.shape_metrics — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.pl.shape_metrics.html

**Contents:**
- cellcharter.pl.shape_metrics
- Contents
- cellcharter.pl.shape_metrics#

Boxplots of the shape metrics between two conditions.

adata (AnnData) – Annotated data object.

condition_key (str) – Key in anndata.AnnData.obs where the condition labels are stored.

condition_groups (Optional[list[str]] (default: None)) – List of two conditions to compare. If None, all pairwise comparisons are made.

cluster_key (Optional[str] (default: None)) – Key in anndata.AnnData.obs where the cluster labels are stored. This is used to filter the clusters to plot.

cluster_id (Optional[list[str]] (default: None)) – List of clusters to plot. If None, all clusters are plotted.

component_key (str (default: 'component')) – Key in anndata.AnnData.obs where the component labels are stored.

metrics (str | tuple[str] | list[str] (default: ('linearity', 'curl'))) – List of metrics to plot. Available metrics are linearity, curl, elongation, purity.

figsize (tuple[float, float] (default: (8, 7))) – Figure size.

title (Optional[str] (default: None)) – Title of the plot.

Nothing, just plots the figure and optionally saves the plot.

cellcharter.pl.boundaries

Spatial clustering of CODEX spatial proteomics data

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
shape_metrics()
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
'component'
```

Example 5 (unknown):
```unknown
anndata.AnnData.obs
```

Example 6 (unknown):
```unknown
('linearity', 'curl')
```

Example 7 (unknown):
```unknown
shape_metrics()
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

## cellcharter.tl.ClusterAutoK — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.tl.ClusterAutoK.html

**Contents:**
- cellcharter.tl.ClusterAutoK
- Contents
- cellcharter.tl.ClusterAutoK#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Identify the best candidates for the number of clusters.

n_clusters (tuple[int, int] | list[int]) – Range for number of clusters (bounds included).

max_runs (int (default: 10)) – Maximum number of repetitions for each value of number of clusters.

convergence_tol (float (default: 0.01)) – Convergence tolerance for the clustering stability. If the Mean Absolute Percentage Error between consecutive iterations is below convergence_tol the algorithm stops without reaching max_runs.

model_class (Optional[type] (default: None)) – Class of the model to be used for clustering. It must accept as random_state and n_clusters as initialization parameters.

model_params (Optional[dict] (default: None)) – Keyword args for model_class

similarity_function (Optional[callable] (default: None)) – The similarity function used between clustering results. Defaults to sklearn.metrics.fowlkes_mallows_score().

The number of clusters with the highest stability.

Find the peaks in the stability curve.

persistent_attributes

Returns the list of fitted attributes that ought to be saved and loaded.

The cluster assignments for each repetition and number of clusters.

The stability values of all combinations of runs between K and K-1, and between K and K+1

fit(adata[, use_rep])

Cluster data multiple times for each number of clusters (K) in the selected range and compute the average stability for each them.

Returns the estimator's parameters as passed to the initializer.

Loads the estimator and (if available) the fitted model.

predict(adata[, use_rep, k])

Predict the labels for the data in use_rep using the fitted model.

Saves the ClusterAutoK object and the clustering models to the provided directory using pickle.

Sets the provided values.

The number of clusters with the highest stability.

Find the peaks in the stability curve.

Returns the list of fitted attributes that ought to be saved and loaded. By default, this encompasses all annotations.

The cluster assignments for each repetition and number of clusters.

The stability values of all combinations of runs between K and K-1, and between K and K+1

Cluster data multiple times for each number of clusters (K) in the selected range and compute the average stability for each them.

adata (AnnData) – Annotated data object.

use_rep (str (default: 'X_cellcharter')) – Key in anndata.AnnData.obsm to use as data to fit the clustering model. If None, uses anndata.AnnData.X.

Returns the estimator’s parameters as passed to the initializer.

deep – Ignored. For Scikit-learn compatibility.

The mapping from init parameters to values.

Loads the estimator and (if available) the fitted model.

This method should only be expected to work to load an estimator that has previously been saved via save().

path (Path) – The directory from which to load the estimator.

The loaded estimator, either fitted or not.

Predict the labels for the data in use_rep using the fitted model.

adata (AnnData) – Annotated data object.

use_rep (Optional[str] (default: None)) – Key in anndata.AnnData.obsm used as data to fit the clustering model. If None, uses anndata.AnnData.obsm['X_cellcharter'] if present, otherwise anndata.AnnData.X.

k (Optional[int] (default: None)) – Number of clusters to predict using the fitted model. If None, the number of clusters with the highest stability will be selected. If max_runs > 1, the model with the largest marginal likelihood will be used among the ones fitted on k.

Saves the ClusterAutoK object and the clustering models to the provided directory using pickle.

path (Union[str, PathLike[str]]) – The directory to which all files should be saved.

best_k (default: False) – Save only the best model out all number of clusters K. If false, save the best model for each value of K.

If the dictionary returned by get_params() is not JSON-serializable, this method uses pickle which is not necessarily backwards-compatible.

Sets the provided values. The estimator is returned as well, but the estimator on which this function is called is also modified.

values (Dict[str, Any]) – The values to set.

The estimator where the values have been set.

cellcharter.tl.Cluster

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
ClusterAutoK
```

Example 2 (unknown):
```unknown
ClusterAutoK.best_k
```

Example 3 (unknown):
```unknown
ClusterAutoK.peaks
```

Example 4 (unknown):
```unknown
ClusterAutoK.persistent_attributes
```

Example 5 (unknown):
```unknown
ClusterAutoK.labels
```

Example 6 (unknown):
```unknown
ClusterAutoK.stability
```

Example 7 (unknown):
```unknown
ClusterAutoK.fit()
```

Example 8 (unknown):
```unknown
ClusterAutoK.get_params()
```

Example 9 (unknown):
```unknown
ClusterAutoK.load()
```

Example 10 (unknown):
```unknown
ClusterAutoK.predict()
```

Example 11 (unknown):
```unknown
ClusterAutoK.save()
```

Example 12 (unknown):
```unknown
ClusterAutoK.set_params()
```

Example 13 (unknown):
```unknown
convergence_tol
```

Example 14 (unknown):
```unknown
random_state
```

Example 15 (unknown):
```unknown
model_class
```

Example 16 (unknown):
```unknown
sklearn.metrics.fowlkes_mallows_score()
```

Example 17 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> sq.gr.spatial_neighbors(adata, coord_type='generic', delaunay=True)
>>> cc.gr.remove_long_links(adata)
>>> cc.gr.aggregate_neighbors(adata, n_layers=3)
>>> model_params = {
        'random_state': 42,
        'trainer_params': {
            'accelerator':'cpu',
            'enable_progress_bar': False
        },
    }
>>> models = cc.tl.ClusterAutoK(n_clusters=(2,10), model_class=cc.tl.GaussianMixture, model_params=model_params, max_runs=5)
```

Example 18 (unknown):
```unknown
persistent_attributes
```

Example 19 (unknown):
```unknown
'X_cellcharter'
```

Example 20 (unknown):
```unknown
anndata.AnnData.obsm
```

Example 21 (unknown):
```unknown
anndata.AnnData.X
```

Example 22 (unknown):
```unknown
anndata.AnnData.obsm
```

Example 23 (unknown):
```unknown
anndata.AnnData.obsm['X_cellcharter']
```

Example 24 (unknown):
```unknown
anndata.AnnData.X
```

Example 25 (unknown):
```unknown
max_runs > 1
```

Example 26 (unknown):
```unknown
Categorical
```

Example 27 (unknown):
```unknown
get_params()
```

Example 28 (unknown):
```unknown
ClusterAutoK
```

Example 29 (unknown):
```unknown
ClusterAutoK.best_k
```

Example 30 (unknown):
```unknown
ClusterAutoK.peaks
```

Example 31 (unknown):
```unknown
ClusterAutoK.persistent_attributes
```

Example 32 (unknown):
```unknown
ClusterAutoK.labels
```

Example 33 (unknown):
```unknown
ClusterAutoK.stability
```

Example 34 (unknown):
```unknown
ClusterAutoK.fit()
```

Example 35 (unknown):
```unknown
ClusterAutoK.get_params()
```

Example 36 (unknown):
```unknown
ClusterAutoK.load()
```

Example 37 (unknown):
```unknown
ClusterAutoK.predict()
```

Example 38 (unknown):
```unknown
ClusterAutoK.save()
```

Example 39 (unknown):
```unknown
ClusterAutoK.set_params()
```

---

## cellcharter.tl.TRVAE — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.tl.TRVAE.html

**Contents:**
- cellcharter.tl.TRVAE
- Contents
- cellcharter.tl.TRVAE#
- Methods table#
- Methods#

scArches’s trVAE model adapted to image-based proteomics data.

The last ReLU layer of the neural network is removed to allow for continuous and real output values

adata (~anndata.AnnData) – Annotated data matrix. Has to be count data for ‘nb’ and ‘zinb’ loss and normalized log transformed data for ‘mse’ loss.

condition_key (String) – column name of conditions in adata.obs data frame.

conditions (List) – List of Condition names that the used data will contain to get the right encoding when used after reloading.

hidden_layer_sizes (List) – A list of hidden layer sizes for encoder network. Decoder network will be the reversed order.

latent_dim (Integer) – Bottleneck layer (z) size.

dr_rate (Float) – Dropout rate applied to all layers, if dr_rate==0 no dropout will be applied.

use_mmd (Boolean) – If ‘True’ an additional MMD loss will be calculated on the latent dim. ‘z’ or the first decoder layer ‘y’.

mmd_on (String) – Choose on which layer MMD loss will be calculated on if ‘use_mmd=True’: ‘z’ for latent dim or ‘y’ for first decoder layer.

mmd_boundary (Integer or None) – Choose on how many conditions the MMD loss should be calculated on. If ‘None’ MMD will be calculated on all conditions.

recon_loss (String) – Definition of Reconstruction-Loss-Method, ‘mse’, ‘nb’ or ‘zinb’.

beta (Float) – Scaling Factor for MMD loss

use_bn (Boolean) – If True batch normalization will be applied to layers.

use_ln (Boolean) – If True layer normalization will be applied to layers.

load(dir_path[, adata, map_location])

Instantiate a model from the saved output.

Instantiate a model from the saved output.

dir_path (str) – Path to saved outputs.

adata (Optional[AnnData] (default: None)) – AnnData object. If None, will check for and load anndata saved with the model.

map_location (Optional[str] (default: None)) – Location where all tensors should be loaded (e.g., torch.device('cpu'))

Model with loaded state dictionaries.

cellcharter.tl.purity

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
TRVAE.load()
```

Example 2 (unknown):
```unknown
~anndata.AnnData
```

Example 3 (unknown):
```unknown
torch.device('cpu')
```

Example 4 (unknown):
```unknown
TRVAE.load()
```

---

## cellcharter.pl.autok_stability — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.pl.autok_stability.html

**Contents:**
- cellcharter.pl.autok_stability
- Contents
- cellcharter.pl.autok_stability#

Plot the clustering stability.

The clustering stability is computed by cellcharter.tl.ClusterAutoK.

autok (ClusterAutoK) – The fitted cellcharter.tl.ClusterAutoK model.

save (Union[str, Path, None] (default: None)) – Whether to save the plot.

similarity_function – The similarity function to use. Defaults to sklearn.metrics.fowlkes_mallows_score().

Nothing, just plots the figure and optionally saves the plot.

cellcharter.pl.diff_nhood_enrichment

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
autok_stability()
```

Example 2 (unknown):
```unknown
cellcharter.tl.ClusterAutoK
```

Example 3 (unknown):
```unknown
ClusterAutoK
```

Example 4 (unknown):
```unknown
cellcharter.tl.ClusterAutoK
```

Example 5 (unknown):
```unknown
sklearn.metrics.fowlkes_mallows_score()
```

Example 6 (unknown):
```unknown
autok_stability()
```

---

## cellcharter.tl.boundaries — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.tl.boundaries.html

**Contents:**
- cellcharter.tl.boundaries
- Contents
- cellcharter.tl.boundaries#

Compute the topological boundaries of sets of cells.

adata (AnnData) – Annotated data object.

cluster_key (str (default: 'component')) – Key in anndata.AnnData.obs where the cluster labels are stored.

min_hole_area_ratio (float (default: 0.1)) – Minimum ratio between the area of a hole and the area of the boundary.

alpha_start (int (default: 2000)) – Starting value for the alpha parameter of the alpha shape algorithm.

copy (bool (default: False)) – If True, return the result, otherwise save it to the adata object.

None | dict[int, Polygon]

If copy = True, returns a dict with the cluster labels as keys and the boundaries as values. Otherwise, modifies the adata with the following key: anndata.AnnData.uns ['shape_{{cluster_key}}']['boundaries'] - the above mentioned dict.

If copy = True, returns a dict with the cluster labels as keys and the boundaries as values.

anndata.AnnData.uns ['shape_{{cluster_key}}']['boundaries'] - the above mentioned dict.

cellcharter.tl.Cluster

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
boundaries()
```

Example 2 (unknown):
```unknown
'component'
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
anndata.AnnData.uns
```

Example 6 (unknown):
```unknown
['shape_{{cluster_key}}']['boundaries']
```

Example 7 (unknown):
```unknown
boundaries()
```

---

## cellcharter.tl.curl — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.tl.curl.html

**Contents:**
- cellcharter.tl.curl
- Contents
- cellcharter.tl.curl#

Compute the curl score of the topological boundaries of sets of cells.

It computes the curl score of each cluster as one minues the ratio between the length of the major axis of the minimum bounding rectangle and the fiber length of the polygon.

adata (AnnData) – Annotated data object.

cluster_key (str (default: 'component')) – Key in anndata.AnnData.obs where the cluster labels are stored.

copy (bool (default: False)) – If True, return the result, otherwise save it to the adata object.

None | dict[int, float]

If copy = True, returns a dict with the cluster labels as keys and the curl score as values. Otherwise, modifies the adata with the following key: anndata.AnnData.uns ['shape_{{cluster_key}}']['{{out_key}}'] - - the above mentioned dict.

If copy = True, returns a dict with the cluster labels as keys and the curl score as values.

anndata.AnnData.uns ['shape_{{cluster_key}}']['{{out_key}}'] - - the above mentioned dict.

cellcharter.tl.ClusterAutoK

cellcharter.tl.elongation

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
'component'
```

Example 2 (unknown):
```unknown
anndata.AnnData.obs
```

Example 3 (unknown):
```unknown
copy = True
```

Example 4 (unknown):
```unknown
anndata.AnnData.uns
```

Example 5 (unknown):
```unknown
['shape_{{cluster_key}}']['{{out_key}}']
```

---

## cellcharter.tl.Cluster — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.tl.Cluster.html

**Contents:**
- cellcharter.tl.Cluster
- Contents
- cellcharter.tl.Cluster#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Cluster cells or spots based on the neighborhood aggregated features from CellCharter.

n_clusters (int (default: 1)) – The number of components in the GMM. The dimensionality of each component is automatically inferred from the data.

covariance_type (str (default: 'full')) – The type of covariance to assume for all Gaussian components.

init_strategy (str (default: 'kmeans')) – The strategy for initializing component means and covariances.

init_means (Optional[Tensor] (default: None)) – An optional initial guess for the means of the components. If provided, must be a tensor of shape [num_components, num_features]. If this is given, the init_strategy is ignored and the means are handled as if K-means initialization has been run.

convergence_tolerance (float (default: 0.001)) – The change in the per-datapoint negative log-likelihood which implies that training has converged.

covariance_regularization (float (default: 1e-06)) – A small value which is added to the diagonal of the covariance matrix to ensure that it is positive semi-definite.

batch_size (The batch size to use when fitting the model. If not provided, the full) – data will be used as a single batch. Set this if the full data does not fit into memory.

trainer_params (Optional[dict] (default: None)) – Initialization parameters to use when initializing a PyTorch Lightning trainer. By default, it disables various stdout logs unless TorchGMM is configured to do verbose logging. Checkpointing and logging are disabled regardless of the log level. This estimator further sets the following overridable defaults: - max_epochs=100.

random_state (Union[int, RandomState, None] (default: 0)) – Initialization seed.

persistent_attributes

Returns the list of fitted attributes that ought to be saved and loaded.

The fitted PyTorch module with all estimated parameters.

A boolean indicating whether the model converged during training.

The number of iterations the model was fitted for, excluding initialization.

The average per-datapoint negative log-likelihood at the last training step.

Clones the estimator without copying any fitted attributes.

fit(adata[, use_rep])

Fit data into n_clusters clusters.

Fits the estimator using the provided data and subsequently predicts the labels for the data using the fitted estimator.

Returns the estimator's parameters as passed to the initializer.

Loads the estimator and (if available) the fitted model.

load_attributes(path)

Loads the fitted attributes that are stored at the fitted path.

load_parameters(path)

Initializes this estimator by loading its parameters.

predict(adata[, use_rep])

Predict the labels for the data in use_rep using the fitted model.

Computes a distribution over the components for each of the provided datapoints.

sample(num_datapoints)

Samples datapoints from the fitted Gaussian mixture.

Saves the estimator to the provided directory.

save_attributes(path)

Saves the fitted attributes of this estimator.

save_parameters(path)

Saves the parameters of this estimator.

Computes the average negative log-likelihood (NLL) of the provided datapoints.

Computes the negative log-likelihood (NLL) of each of the provided datapoints.

Sets the provided values on the estimator.

Returns the trainer as configured by the estimator.

Returns the list of fitted attributes that ought to be saved and loaded.

By default, this encompasses all annotations.

The fitted PyTorch module with all estimated parameters.

A boolean indicating whether the model converged during training.

The number of iterations the model was fitted for, excluding initialization.

The average per-datapoint negative log-likelihood at the last training step.

Clones the estimator without copying any fitted attributes. All parameters of this estimator are copied via copy.deepcopy().

TypeVar(E, bound= BaseEstimator)

The cloned estimator with the same parameters.

Fit data into n_clusters clusters.

adata (AnnData) – Annotated data object.

use_rep (str (default: 'X_cellcharter')) – Key in anndata.AnnData.obsm to use as data to fit the clustering model.

Fits the estimator using the provided data and subsequently predicts the labels for the data using the fitted estimator. It simply chains calls to fit() and predict().

same type as for the fit() method.

TypeVar(R_co, covariant=True)

The predicted labels. Consult the predict() documentation for more information on the return type.

Returns the estimator’s parameters as passed to the initializer.

deep: Ignored. For Scikit-learn compatibility.

The mapping from init parameters to values.

Loads the estimator and (if available) the fitted model. This method should only be expected to work to load an estimator that has previously been saved via save().

path: The directory from which to load the estimator.

TypeVar(E, bound= BaseEstimator)

The loaded estimator, either fitted or not.

Loads the fitted attributes that are stored at the fitted path. If subclasses overwrite save_attributes(), this method should also be overwritten.

Typically, this method should not be called directly. It is called as part of load().

path: The directory from which the parameters should be loaded.

FileNotFoundError – If the no fitted attributes have been stored.:

Initializes this estimator by loading its parameters. If subclasses overwrite save_parameters(), this method should also be overwritten.

Typically, this method should not be called directly. It is called as part of load().

TypeVar(E, bound= BaseEstimator)

path: The directory from which the parameters should be loaded.

Predict the labels for the data in use_rep using the fitted model.

adata (AnnData) – Annotated data object.

use_rep (str (default: 'X_cellcharter')) – Key in anndata.AnnData.obsm used as data to fit the clustering model. If None, uses anndata.AnnData.X.

k – Number of clusters to predict using the fitted model. If None, the number of clusters with the highest stability will be selected. If max_runs > 1, the model with the largest marginal likelihood will be used among the ones fitted on k.

Computes a distribution over the components for each of the provided datapoints.

data (Union[ndarray[Any, dtype[float32]], Tensor]) – The datapoints for which to compute the component assignment probabilities.

A tensor of shape [num_datapoints, num_components] with the assignment probabilities for each component and datapoint. Note that each row of the vector sums to 1, i.e. the returned tensor provides a proper distribution over the components for each datapoint.

When calling this function in a multi-process environment, each process receives only a subset of the predictions. If you want to aggregate predictions, make sure to gather the values returned from this method.

Samples datapoints from the fitted Gaussian mixture.

num_datapoints: The number of datapoints to sample.

A tensor of shape [num_datapoints, dim] providing the samples. Note:This method does not parallelize across multiple processes, i.e. performs no synchronization.

A tensor of shape [num_datapoints, dim] providing the samples.

This method does not parallelize across multiple processes, i.e. performs no synchronization.

Saves the estimator to the provided directory. It saves a file named estimator.pickle for the configuration of the estimator and additional files for the fitted model (if applicable). For more information on the files saved for the fitted model or for more customization, look at get_params() and torchgmm.base.nn.Configurable.save().

path: The directory to which all files should be saved.

This method may be called regardless of whether the estimator has already been fitted.

If the dictionary returned by get_params() is not JSON-serializable, this method uses pickle which is not necessarily backwards-compatible.

Saves the fitted attributes of this estimator. By default, it uses JSON and falls back to pickle. Subclasses should overwrite this method if non-primitive attributes are fitted.

Typically, this method should not be called directly. It is called as part of save().

path: The directory to which the fitted attributed should be saved.

NotFittedError – If the estimator has not been fitted.:

Saves the parameters of this estimator. By default, it uses JSON and falls back to pickle. It subclasses use non-primitive types as parameters, they should overwrite this method.

Typically, this method should not be called directly. It is called as part of save().

path: The directory to which the parameters should be saved.

Computes the average negative log-likelihood (NLL) of the provided datapoints.

data: The datapoints for which to evaluate the NLL.

The average NLL of all datapoints. Note:See score_samples() to obtain NLL values for individual datapoints.

The average NLL of all datapoints.

See score_samples() to obtain NLL values for individual datapoints.

Computes the negative log-likelihood (NLL) of each of the provided datapoints.

data (Union[ndarray[Any, dtype[float32]], Tensor]) – The datapoints for which to compute the NLL.

A tensor of shape [num_datapoints] with the NLL for each datapoint.

When calling this function in a multi-process environment, each process receives only a subset of the predictions. If you want to aggregate predictions, make sure to gather the values returned from this method.

Sets the provided values on the estimator. The estimator is returned as well, but the estimator on which this function is called is also modified.

values: The values to set.

TypeVar(E, bound= BaseEstimator)

The estimator where the values have been set.

Returns the trainer as configured by the estimator. Typically, this method is only called by functions in the estimator.

initializer of the estimator.

A fully initialized PyTorch Lightning trainer. Note:This function should be preferred over initializing the trainer directly. It ensures that the returned trainer correctly deals with TorchGMM components that may be introduced in the future.

A fully initialized PyTorch Lightning trainer.

This function should be preferred over initializing the trainer directly. It ensures that the returned trainer correctly deals with TorchGMM components that may be introduced in the future.

cellcharter.tl.boundaries

cellcharter.tl.ClusterAutoK

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
Cluster.persistent_attributes
```

Example 2 (unknown):
```unknown
Cluster.model_
```

Example 3 (unknown):
```unknown
Cluster.converged_
```

Example 4 (unknown):
```unknown
Cluster.num_iter_
```

Example 5 (unknown):
```unknown
Cluster.nll_
```

Example 6 (unknown):
```unknown
Cluster.clone()
```

Example 7 (unknown):
```unknown
Cluster.fit()
```

Example 8 (unknown):
```unknown
Cluster.fit_predict()
```

Example 9 (unknown):
```unknown
Cluster.get_params()
```

Example 10 (unknown):
```unknown
Cluster.load()
```

Example 11 (unknown):
```unknown
Cluster.load_attributes()
```

Example 12 (unknown):
```unknown
Cluster.load_parameters()
```

Example 13 (unknown):
```unknown
Cluster.predict()
```

Example 14 (unknown):
```unknown
Cluster.predict_proba()
```

Example 15 (unknown):
```unknown
Cluster.sample()
```

Example 16 (unknown):
```unknown
Cluster.save()
```

Example 17 (unknown):
```unknown
Cluster.save_attributes()
```

Example 18 (unknown):
```unknown
Cluster.save_parameters()
```

Example 19 (unknown):
```unknown
Cluster.score()
```

Example 20 (unknown):
```unknown
Cluster.score_samples()
```

Example 21 (unknown):
```unknown
Cluster.set_params()
```

Example 22 (unknown):
```unknown
Cluster.trainer()
```

Example 23 (unknown):
```unknown
[num_components, num_features]
```

Example 24 (unknown):
```unknown
init_strategy
```

Example 25 (unknown):
```unknown
max_epochs=100
```

Example 26 (unknown):
```unknown
RandomState
```

Example 27 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> sq.gr.spatial_neighbors(adata, coord_type='generic', delaunay=True)
>>> cc.gr.remove_long_links(adata)
>>> cc.gr.aggregate_neighbors(adata, n_layers=3)
>>> model = cc.tl.Cluster(n_clusters=11)
>>> model.fit(adata, use_rep='X_cellcharter')
```

Example 28 (unknown):
```unknown
persistent_attributes
```

Example 29 (unknown):
```unknown
fit_predict
```

Example 30 (unknown):
```unknown
load_attributes
```

Example 31 (unknown):
```unknown
load_parameters
```

Example 32 (unknown):
```unknown
predict_proba
```

Example 33 (unknown):
```unknown
save_attributes
```

Example 34 (unknown):
```unknown
save_parameters
```

Example 35 (unknown):
```unknown
score_samples
```

Example 36 (unknown):
```unknown
GaussianMixtureModel
```

Example 37 (unknown):
```unknown
copy.deepcopy()
```

Example 38 (unknown):
```unknown
'X_cellcharter'
```

Example 39 (unknown):
```unknown
anndata.AnnData.obsm
```

Example 40 (unknown):
```unknown
save_attributes()
```

Example 41 (unknown):
```unknown
save_parameters()
```

Example 42 (unknown):
```unknown
'X_cellcharter'
```

Example 43 (unknown):
```unknown
anndata.AnnData.obsm
```

Example 44 (unknown):
```unknown
anndata.AnnData.X
```

Example 45 (unknown):
```unknown
max_runs > 1
```

Example 46 (unknown):
```unknown
Categorical
```

Example 47 (unknown):
```unknown
[num_datapoints, num_components]
```

Example 48 (unknown):
```unknown
[num_datapoints, dim]
```

Example 49 (unknown):
```unknown
estimator.pickle
```

Example 50 (unknown):
```unknown
get_params()
```

Example 51 (unknown):
```unknown
torchgmm.base.nn.Configurable.save()
```

Example 52 (unknown):
```unknown
get_params()
```

Example 53 (unknown):
```unknown
score_samples()
```

Example 54 (unknown):
```unknown
[num_datapoints]
```

Example 55 (unknown):
```unknown
Cluster.persistent_attributes
```

Example 56 (unknown):
```unknown
Cluster.model_
```

Example 57 (unknown):
```unknown
Cluster.converged_
```

Example 58 (unknown):
```unknown
Cluster.num_iter_
```

Example 59 (unknown):
```unknown
Cluster.nll_
```

Example 60 (unknown):
```unknown
Cluster.clone()
```

Example 61 (unknown):
```unknown
Cluster.fit()
```

Example 62 (unknown):
```unknown
Cluster.fit_predict()
```

Example 63 (unknown):
```unknown
Cluster.get_params()
```

Example 64 (unknown):
```unknown
Cluster.load()
```

Example 65 (unknown):
```unknown
Cluster.load_attributes()
```

Example 66 (unknown):
```unknown
Cluster.load_parameters()
```

Example 67 (unknown):
```unknown
Cluster.predict()
```

Example 68 (unknown):
```unknown
Cluster.predict_proba()
```

Example 69 (unknown):
```unknown
Cluster.sample()
```

Example 70 (unknown):
```unknown
Cluster.save()
```

Example 71 (unknown):
```unknown
Cluster.save_attributes()
```

Example 72 (unknown):
```unknown
Cluster.save_parameters()
```

Example 73 (unknown):
```unknown
Cluster.score()
```

Example 74 (unknown):
```unknown
Cluster.score_samples()
```

Example 75 (unknown):
```unknown
Cluster.set_params()
```

Example 76 (unknown):
```unknown
Cluster.trainer()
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

## cellcharter.pl.nhood_enrichment — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.pl.nhood_enrichment.html

**Contents:**
- cellcharter.pl.nhood_enrichment
- Contents
- cellcharter.pl.nhood_enrichment#

A modified version of squidpy’s function for plotting neighborhood enrichment.

The enrichment is computed by cellcharter.gr.nhood_enrichment().

adata (AnnData) – Annotated data object.

cluster_key (str) – Key in anndata.AnnData.obs where clustering is stored.

row_groups (Optional[list[str]] (default: None)) – Restrict the rows to these groups. If None, all groups are plotted.

col_groups (Optional[list[str]] (default: None)) – Restrict the columns to these groups. If None, all groups are plotted.

annotate (bool (default: False)) – Whether to annotate the cells of the heatmap.

method (Optional[str] (default: None)) – The linkage method to be used for dendrogram/clustering, see scipy.cluster.hierarchy.linkage().

title (str | None (default: 'Neighborhood enrichment')) – The title of the plot.

cmap (str (default: 'bwr')) – Continuous colormap to use.

cbar_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments for matplotlib.figure.Figure.colorbar().

palette (Union[str, ListedColormap, None] (default: None)) – Categorical colormap for the clusters. If None, use anndata.AnnData.uns ['{cluster_key}_colors'], if available.

figsize (Optional[tuple[float, float]] (default: None)) – Size of the figure in inches.

dpi (Optional[int] (default: None)) – Dots per inch.

save (Union[str, Path, None] (default: None)) – Whether to save the plot.

ax (Optional[Axes] (default: None)) – Axes, matplotlib.axes.Axes.

n_digits (int (default: 2)) – The number of digits of the number in the annotations.

significance (Optional[float] (default: None)) – Mark the values that are below this threshold with a star. If None, no significance is computed. It requires gr.nhood_enrichment to be run with pvalues=True.

kwargs (Any) – Keyword arguments for matplotlib.pyplot.text().

Nothing, just plots the figure and optionally saves the plot.

cellcharter.pl.enrichment

cellcharter.pl.proportion

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
nhood_enrichment()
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
scipy.cluster.hierarchy.linkage()
```

Example 5 (unknown):
```unknown
'Neighborhood enrichment'
```

Example 6 (unknown):
```unknown
mappingproxy({})
```

Example 7 (python):
```python
matplotlib.figure.Figure.colorbar()
```

Example 8 (unknown):
```unknown
ListedColormap
```

Example 9 (unknown):
```unknown
anndata.AnnData.uns
```

Example 10 (unknown):
```unknown
['{cluster_key}_colors']
```

Example 11 (python):
```python
matplotlib.axes.Axes
```

Example 12 (unknown):
```unknown
gr.nhood_enrichment
```

Example 13 (unknown):
```unknown
pvalues=True
```

Example 14 (python):
```python
matplotlib.pyplot.text()
```

Example 15 (unknown):
```unknown
nhood_enrichment()
```

---

## cellcharter.pl.proportion — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/generated/cellcharter.pl.proportion.html

**Contents:**
- cellcharter.pl.proportion
- Contents
- cellcharter.pl.proportion#

Plot the proportion of y_key in x_key.

adata (AnnData) – Annotated data object.

group_key (str) – Key in anndata.AnnData.obs where groups are stored.

label_key (str) – Key in anndata.AnnData.obs where labels are stored.

groups (Optional[list] (default: None)) – List of groups to plot.

labels (Optional[list] (default: None)) – List of labels to plot.

rotation_xlabel (int (default: 45)) – Rotation in degrees of the ticks of the x axis.

ncols (int (default: 1)) – Number of columns for the legend.

normalize (bool (default: True)) – If True use relative frequencies, outherwise use counts.

palette (Union[str, ListedColormap, None] (default: None)) – Categorical colormap for the clusters. If None, use anndata.AnnData.uns ['{{cluster_key}}_colors'], if available.

figsize (Optional[tuple[float, float]] (default: None)) – Size of the figure in inches.

dpi (Optional[int] (default: None)) – Dots per inch.

save (Union[str, Path, None] (default: None)) – Whether to save the plot.

kwargs – Keyword arguments for pandas.DataFrame.plot.bar().

Nothing, just plots the figure and optionally saves the plot.

cellcharter.pl.nhood_enrichment

cellcharter.pl.boundaries

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
proportion()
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
ListedColormap
```

Example 5 (unknown):
```unknown
anndata.AnnData.uns
```

Example 6 (unknown):
```unknown
['{{cluster_key}}_colors']
```

Example 7 (unknown):
```unknown
pandas.DataFrame.plot.bar()
```

Example 8 (unknown):
```unknown
proportion()
```

---
