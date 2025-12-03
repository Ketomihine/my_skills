# Cellcharter-Local-Optimized - Plotting Functions

**Pages:** 7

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
