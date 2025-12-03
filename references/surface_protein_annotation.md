# Sc-Best-Practices-Auto - Surface Protein Annotation

**Pages:** 1

---

## 37. Annotation — Single-cell best practices

**URL:** http://127.0.0.1:9172/sc_docs/surface_protein_annotation.html

**Contents:**
- Annotation
- Contents
- 37. Annotation#
- 37.1. Motivation#
- 37.2. Manual annotation#
- 37.3. Automated annotation#
- 37.4. References#
- 37.5. Contributors#
  - 37.5.1. Authors#
  - 37.5.2. Reviewers#

Preprocessing and visualization

Identifying cellular structure

Inferring trajectories

Dealing with conditions

Chromatin Accessibility

Adaptive immune receptor repertoire

Multimodal integration

Similar to RNA data, it is possible to annotate the ADT data based on surface protein markers. This can be very beneficial for the annotation of cells that are difficult to annotate in the RNA space such as immune cells. For example, although sequenced immune cells usually include CD45 cells, the CD45 gene is not always highly expressed and additional marker genes are used for the annotation. Even with the additional information these other markers provide, this approach may still lack resolution and power. This can be mitigated by annotating (additionally) on the ADT level.

The general annotation workflow makes use of the same functions as for RNA and no ADT specific functions are required.

First, we check the expression of CD45. CD45 is one of the most abundant proteins in the T-cell plasma membrane and required for TCR signaling. It activates Lck, which in turn is required to phosphorylate the TCR complex [Courtney et al., 2019].

The measured ADTs use a slightly different nomenclature due to name clashes with RNA genes. The var_names_make_unique function was used to separate gene names from protein names and the proteins might have -1 suffixes. We look up an example gene name (CD38) to exemplary find the exact nomenclature in our variable names:

We cluster the cells with a relatively low resolution to start with and similarly to RNA annotation, it is possible to increase the resolution for more fine-grained annotations.

To check which surface markers are present in which cell type, we use the scanpy rank genes groups function. We can already identify clusters 1,2 and 11 as T cell populations by CD3 expression, and cluster 4 as B cells by CD19 expression.

We’ll check a few known markers for major immune cell types.

As could be seen in the dotplot, cluster 4 expresses CD19 which is a B cell marker while 1 and 2 express CD3, which is a T cell marker.

Let’s look into the T cells in more detail and separate them into CD4 and CD8 cells.

It is technically possible to use cell type classifiers trained on ADT data and to map against ADT reference datasets. However, ADT specific methods are sparse if not non-existent, and we refer to the RNA annotation chapter for methodological details.

Adam H Courtney, Alexey A Shvets, Wen Lu, Gloria Griffante, Marianne Mollenauer, Veronika Horkova, Wan-Lin Lo, Steven Yu, Ondrej Stepanek, Arup K Chakraborty, and Arthur Weiss. Cd45 functions as a signaling gatekeeper in t cells. Sci. Signal., 12(604):eaaw8151, October 2019.

We gratefully acknowledge the contributions of:

Ciro Ramírez-Suástegui

38. Immune Receptor Profiling

By Lukas Heumos, Anna Schaar, single-cell best practices consortium

**Examples:**

Example 1 (python):
```python
import scanpy as sc

# setting visualization parameters
sc.settings.verbosity = 0
sc.settings.set_figure_params(
    dpi=80,
    facecolor="white",
    frameon=False,
)
```

Example 2 (python):
```python
adata = sc.read(
    "cite_preprocessed.h5ad",
    backup_url="https://figshare.com/ndownloader/files/42569866",
)
```

Example 3 (python):
```python
sc.pl.umap(adata, frameon=False, color="CD45")
```

Example 4 (unknown):
```unknown
var_names_make_unique
```

Example 5 (python):
```python
adata.var[adata.var.gene_ids.str.contains("CD38")]
```

Example 6 (python):
```python
sc.tl.leiden(adata, resolution=0.3)
```

Example 7 (python):
```python
sc.tl.rank_genes_groups(adata, groupby="leiden")
```

Example 8 (python):
```python
sc.pl.rank_genes_groups_dotplot(adata, n_genes=3, values_to_plot="logfoldchanges")
```

Example 9 (python):
```python
sc.pl.umap(adata, color="leiden")
```

Example 10 (python):
```python
# B cells
sc.pl.umap(adata, frameon=False, color=["CD19-1"])
```

Example 11 (python):
```python
# T cells
sc.pl.umap(adata, color=["CD3", "CD4-1", "CD8"])
```

Example 12 (python):
```python
# NKT cells are CD3+ and CD56+
# NK cells are CD3- and CD56+
sc.pl.umap(adata, color=["CD56"], frameon=False)
```

Example 13 (python):
```python
# Myeloid cells

sc.pl.umap(adata, color=["CD11b"], frameon=False)
sc.pl.umap(adata, color=["CD14-1"], frameon=False)
```

Example 14 (python):
```python
# Dendridic
sc.pl.umap(adata, color=["CD11c"], frameon=False)
```

Example 15 (python):
```python
# Neutrophil
sc.pl.umap(adata, color=["CD16", "CD32"], frameon=False)
```

Example 16 (unknown):
```unknown
AnnData object with n_obs × n_vars = 120502 × 136
    obs: 'donor', 'batch', 'n_genes_by_counts', 'log1p_n_genes_by_counts', 'total_counts', 'log1p_total_counts', 'n_counts', 'outliers', 'leiden'
    var: 'gene_ids', 'feature_types', 'n_cells_by_counts', 'mean_counts', 'log1p_mean_counts', 'pct_dropout_by_counts', 'total_counts', 'log1p_total_counts'
    uns: 'batch_colors', 'donor_colors', 'neighbors', 'pca', 'umap', 'leiden', 'rank_genes_groups', 'dendrogram_leiden', 'leiden_colors'
    obsm: 'X_isotypes', 'X_pca', 'X_pcahm', 'X_umap'
    varm: 'PCs'
    layers: 'counts'
    obsp: 'connectivities', 'distances'
```

---
