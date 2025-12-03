# Sc-Best-Practices-Auto - Surface Protein Doublet Detection

**Pages:** 1

---

## 34. Doublet detection — Single-cell best practices

**URL:** http://127.0.0.1:9172/sc_docs/surface_protein_doublet_detection.html

**Contents:**
- Doublet detection
- Contents
- 34. Doublet detection#
- 34.1. Motivation#
- 34.2. Environment setup#
- 34.3. Loading the data#
- 34.4. Doublets detected with cell type markers#
- 34.5. References#
- 34.6. Contributors#
  - 34.6.1. Authors#
  - 34.6.2. Reviewers#

Preprocessing and visualization

Identifying cellular structure

Inferring trajectories

Dealing with conditions

Chromatin Accessibility

Adaptive immune receptor repertoire

Multimodal integration

So far, we have removed cells that potentially reflect doublets based only on their high count content. We have also filtered based on sample-wise distribution. Now, we will focus on heterotypic doublets. With ADT data, we can detect them using cell type specific surface markers[].

We are now going to look at cell type markers that are mutually exclusive. Some examples are CD3 (T cell marker) vs CD19 (B cell marker) to identify T/B cells doublets. As cells expressing both specific B and T cell markers do not exist in the physiological condition, those droplets most likely contain more than one cell.

The same is true for cells both expressing T cell (CD3) and Monocyte (CD14) markers.

In this plot, we can see a large number of cells not expressing T or B cell markers in the lower left, cells expressing only one marker in the upper left and lower right as well as some cells expressing both markers (upper right).

The cells expressing both markers are most likely doublets and can be removed.

We can also use CD3 and CD14 to detect T/Monocytes doublets.

It looks like the change in distribution is around 2.5. We could use an expression level above 2.5 of at least two incompatible markers as our threshold to flag doublets.

We leave out cells expressing both markers.

Doublets usually have a higher count due to the presence of increased counts from more than one cell. We can see this effect in the cells classified as doublets using our markers.

We gratefully acknowledge the contributions of:

Ciro Ramírez-Suástegui

35. Dimensionality Reduction

By Lukas Heumos, Anna Schaar, single-cell best practices consortium

**Examples:**

Example 1 (python):
```python
import muon as mu
import pooch
import scanpy as sc

# setting visualization parameters
sc.settings.verbosity = 0
sc.settings.set_figure_params(
    dpi=80,
    facecolor="white",
    frameon=False,
)
```

Example 2 (unknown):
```unknown
cite_filtered = pooch.retrieve(
    url="https://figshare.com/ndownloader/files/41452443",
    fname="cite_normalization.h5mu",
    path=".",
    known_hash=None,
    progressbar=True,
)
```

Example 3 (unknown):
```unknown
mdata = mu.read("cite_normalization.h5mu")
```

Example 4 (unknown):
```unknown
MuData object with n_obs × n_vars = 120502 × 36741
  var:	'gene_ids', 'feature_types'
  2 modalities
    rna:	120502 x 36601
      obs:	'donor', 'batch'
      var:	'gene_ids', 'feature_types'
    prot:	120502 x 140
      obs:	'donor', 'batch', 'n_genes_by_counts', 'log1p_n_genes_by_counts', 'total_counts', 'log1p_total_counts', 'n_counts', 'outliers'
      var:	'gene_ids', 'feature_types', 'n_cells_by_counts', 'mean_counts', 'log1p_mean_counts', 'pct_dropout_by_counts', 'total_counts', 'log1p_total_counts'
      layers:	'counts'
```

Example 5 (python):
```python
sc.pl.scatter(mdata["prot"], x="CD3", y="CD19-1", color="log1p_total_counts")
```

Example 6 (python):
```python
sc.pl.scatter(mdata["prot"], x="CD3", y="CD14-1", color="log1p_total_counts")
```

Example 7 (unknown):
```unknown
genes2filter = ["CD3", "CD19-1", "CD14-1"]
temp = mdata["prot"][:, genes2filter].X.T.tolist()
```

Example 8 (python):
```python
mdata["prot"].obs["doublets_markers"] = [
    (temp[0][i] > 2.5 and temp[1][i] > 2.5) or (temp[0][i] > 2.5 and temp[2][i] > 2.5)
    for i in range(mdata.shape[0])
]
mdata["prot"].obs["doublets_markers"] = (
    mdata["prot"].obs["doublets_markers"].astype(str)
)
```

Example 9 (python):
```python
sc.pl.violin(mdata["prot"], keys="log1p_total_counts", groupby="doublets_markers")
```

Example 10 (unknown):
```unknown
mdata.update()
```

Example 11 (unknown):
```unknown
mdata = mdata[mdata.obs.loc[mdata["prot"].obs_names].index]
```

Example 12 (unknown):
```unknown
mdata = mdata[mdata["prot"].obs["doublets_markers"] == "False"].copy()
```

Example 13 (unknown):
```unknown
MuData object with n_obs × n_vars = 119837 × 36741
  var:	'gene_ids', 'feature_types'
  2 modalities
    rna:	119837 x 36601
      obs:	'donor', 'batch'
      var:	'gene_ids', 'feature_types'
    prot:	119837 x 140
      obs:	'donor', 'batch', 'n_genes_by_counts', 'log1p_n_genes_by_counts', 'total_counts', 'log1p_total_counts', 'n_counts', 'outliers', 'doublets_markers'
      var:	'gene_ids', 'feature_types', 'n_cells_by_counts', 'mean_counts', 'log1p_mean_counts', 'pct_dropout_by_counts', 'total_counts', 'log1p_total_counts'
      uns:	'doublets_markers_colors'
      layers:	'counts'
```

Example 14 (unknown):
```unknown
mdata.write("cite_doublet_removal_xdbt.h5mu")
```

---
