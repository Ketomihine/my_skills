# Scvelo-Complete - Preprocessing

**Pages:** 7

---

## scvelo.pp.filter_genes — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pp.filter_genes.html

**Contents:**
- scvelo.pp.filter_genes

Filter genes based on number of cells or counts.

Keep genes that have at least min_counts counts or are expressed in at least min_cells cells or have at most max_counts counts or are expressed in at most max_cells cells. Only provide one of the optional parameters min_counts, min_cells, max_counts, max_cells per call.

data (AnnData, np.ndarray, sp.spmatrix) – The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

min_counts (int, optional (default: None)) – Minimum number of counts required for a gene to pass filtering.

min_cells (int, optional (default: None)) – Minimum number of cells expressed required for a gene to pass filtering.

max_counts (int, optional (default: None)) – Maximum number of counts required for a gene to pass filtering.

max_cells (int, optional (default: None)) – Maximum number of cells expressed required for a gene to pass filtering.

min_counts_u (int, optional (default: None)) – Minimum number of unspliced counts required for a gene to pass filtering.

min_cells_u (int, optional (default: None)) – Minimum number of unspliced cells expressed required to pass filtering.

max_counts_u (int, optional (default: None)) – Maximum number of unspliced counts required for a gene to pass filtering.

max_cells_u (int, optional (default: None)) – Maximum number of unspliced cells expressed required to pass filtering.

min_shared_counts (int, optional (default: None)) – Minimum number of counts (both unspliced and spliced) required for a gene.

min_shared_cells (int, optional (default: None)) – Minimum number of cells required to be expressed (both unspliced and spliced).

retain_genes (list, optional (default: None)) – List of gene names to be retained independent of thresholds.

copy (bool, optional (default: False)) – Determines whether a copy is returned.

Filters the object and adds n_counts to adata.var.

© Copyright 2024, Theislab.

---

## scvelo.pp.filter_and_normalize — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pp.filter_and_normalize.html

**Contents:**
- scvelo.pp.filter_and_normalize

Filtering, normalization and log transform.

Expects non-logarithmized data. If using logarithmized data, pass log=False.

Runs the following steps

data (AnnData) – Annotated data matrix.

min_counts (int (default: None)) – Minimum number of counts required for a gene to pass filtering (spliced).

min_counts_u (int (default: None)) – Minimum number of counts required for a gene to pass filtering (unspliced).

min_cells (int (default: None)) – Minimum number of cells expressed required to pass filtering (spliced).

min_cells_u (int (default: None)) – Minimum number of cells expressed required to pass filtering (unspliced).

min_shared_counts (int, optional (default: None)) – Minimum number of counts (both unspliced and spliced) required for a gene.

min_shared_cells (int, optional (default: None)) – Minimum number of cells required to be expressed (both unspliced and spliced).

n_top_genes (int (default: None)) – Number of genes to keep.

retain_genes (list, optional (default: None)) – List of gene names to be retained independent of thresholds.

subset_highly_variable (bool (default: True)) – Whether to subset highly variable genes or to store in .var[‘highly_variable’].

flavor ({'seurat', 'cell_ranger', 'svr'}, optional (default: 'seurat')) – Choose the flavor for computing normalized dispersion. If choosing ‘seurat’, this expects non-logarithmized data.

log (bool (default: True)) – Take logarithm.

layers_normalize (list of str (default: None)) – List of layers to be normalized. If set to None, the layers {‘X’, ‘spliced’, ‘unspliced’} are considered for normalization upon testing whether they have already been normalized (by checking type of entries: int -> unprocessed, float -> processed).

copy (bool (default: False)) – Return a copy of adata instead of updating it.

**kwargs – Keyword arguments passed to pp.normalize_per_cell (e.g. counts_per_cell).

Returns or updates adata depending on copy.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (python):
```python
scv.pp.filter_genes(adata)
scv.pp.normalize_per_cell(adata)
if n_top_genes is not None:
    scv.pp.filter_genes_dispersion(adata)
if log:
    scv.pp.log1p(adata)
```

---

## scvelo.pp.log1p — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pp.log1p.html

**Contents:**
- scvelo.pp.log1p

Logarithmize the data matrix.

Computes \(X = \log(X + 1)\), where \(log\) denotes the natural logarithm.

data (AnnData) – Annotated data matrix.

copy (bool (default: False)) – Return a copy of adata instead of updating it.

Returns or updates adata depending on copy.

© Copyright 2024, Theislab.

---

## scvelo.pp.filter_genes_dispersion — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pp.filter_genes_dispersion.html

**Contents:**
- scvelo.pp.filter_genes_dispersion

Extract highly variable genes.

Expects non-logarithmized data. The normalized dispersion is obtained by scaling with the mean and standard deviation of the dispersions for genes falling into a given bin for mean expression of genes. This means that for each bin of mean expression, highly variable genes are selected.

data (AnnData, np.ndarray, sp.sparse) – The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

flavor ({'seurat', 'cell_ranger', 'svr'}, optional (default: 'seurat')) – Choose the flavor for computing normalized dispersion. If choosing ‘seurat’, this expects non-logarithmized data - the logarithm of mean and dispersion is taken internally when log is at its default value True. For ‘cell_ranger’, this is usually called for logarithmized data - in this case you should set log to False. In their default workflows, Seurat passes the cutoffs whereas Cell Ranger passes n_top_genes.

min_mean=0.0125 (float, optional) – If n_top_genes unequals None, these cutoffs for the means and the normalized dispersions are ignored.

max_mean=3 (float, optional) – If n_top_genes unequals None, these cutoffs for the means and the normalized dispersions are ignored.

min_disp=0.5 (float, optional) – If n_top_genes unequals None, these cutoffs for the means and the normalized dispersions are ignored.

max_disp=`None` (float, optional) – If n_top_genes unequals None, these cutoffs for the means and the normalized dispersions are ignored.

n_bins (int (default: 20)) – Number of bins for binning the mean gene expression. Normalization is done with respect to each bin. If just a single gene falls into a bin, the normalized dispersion is artificially set to 1. You’ll be informed about this if you set settings.verbosity = 4.

n_top_genes (int or None (default: None)) – Number of highly-variable genes to keep.

retain_genes (list, optional (default: None)) – List of gene names to be retained independent of thresholds.

log (bool, optional (default: True)) – Use the logarithm of the mean to variance ratio.

subset (bool, optional (default: True)) – Keep highly-variable genes only (if True) else write a bool array for highly-variable genes while keeping all genes.

copy (bool, optional (default: False)) – If an AnnData is passed, determines whether a copy is returned.

If an AnnData adata is passed, returns or updates adata depending on copy. It filters the adata and adds the annotations

© Copyright 2024, Theislab.

---

## scvelo.pp.normalize_per_cell — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pp.normalize_per_cell.html

**Contents:**
- scvelo.pp.normalize_per_cell

Normalize each cell by total counts over all genes.

data (AnnData, np.ndarray, sp.sparse) – The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

counts_per_cell_after (float or None, optional (default: None)) – If None, after normalization, each cell has a total count equal to the median of the counts_per_cell before normalization.

counts_per_cell (np.array, optional (default: None)) – Precomputed counts per cell.

key_n_counts (str, optional (default: ‘n_counts’)) – Name of the field in adata.obs where the total counts per cell are stored.

max_proportion_per_cell (int (default: None)) – Exclude genes counts that account for more than a specific proportion of cell size, e.g. 0.05.

use_initial_size (bool (default: True)) – Whether to use initial cell sizes oder actual cell sizes.

layers (str or list (default: [‘spliced’, ‘unspliced’])) – Keys for layers to be also considered for normalization.

copy (bool, optional (default: False)) – If an AnnData is passed, determines whether a copy is returned.

Returns or updates adata with normalized counts.

© Copyright 2024, Theislab.

---

## scvelo.pp.moments — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pp.moments.html

**Contents:**
- scvelo.pp.moments

Computes moments for velocity estimation.

First-/second-order moments are computed for each cell across its nearest neighbors, where the neighbor graph is obtained from euclidean distances in PCA space.

data (AnnData) – Annotated data matrix.

n_neighbors (int (default: 30)) – Number of neighbors to use.

n_pcs (int (default: None)) – Number of principal components to use. If not specified, the full space is used of a pre-computed PCA, or 30 components are used when PCA is computed internally.

mode (‘connectivities’ or ‘distances’ (default: ‘connectivities’)) – Distance metric to use for moment computation.

method ({{‘umap’, ‘hnsw’, ‘sklearn’, None}} (default: ‘umap’)) – Method to compute neighbors, only differs in runtime. Connectivities are computed with adaptive kernel width as proposed in [Haghverdi et al., 2016].

use_rep (None, ‘X’ or any key for .obsm (default: None)) – Use the indicated representation. If None, the representation is chosen automatically: for .n_vars < 50, .X is used, otherwise ‘X_pca’ is used.

use_highly_variable (bool (default: True)) – Whether to use highly variable genes only, stored in .var[‘highly_variable’].

copy (bool (default: False)) – Return a copy instead of writing to adata.

Ms (.layers) – dense matrix with first order moments of spliced counts. Mu (.layers) – dense matrix with first order moments of unspliced counts.

Ms (.layers) – dense matrix with first order moments of spliced counts.

Mu (.layers) – dense matrix with first order moments of unspliced counts.

© Copyright 2024, Theislab.

---

## scvelo.pp.neighbors — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pp.neighbors.html

**Contents:**
- scvelo.pp.neighbors

Compute a neighborhood graph of observations.

The neighbor graph methods (umap, hnsw, sklearn) only differ in runtime and yield the same result as Scanpy [Wolf et al., 2018]. Connectivities are computed with adaptive kernel width as proposed in [Haghverdi et al., 2016].

adata (AnnData) – Annotated data matrix.

n_neighbors (int) – The size of local neighborhood (in terms of number of neighboring data points) used for manifold approximation. Larger values result in more global views of the manifold, while smaller values result in more local data being preserved. In general values should be in the range 2 to 100. If knn is True, number of nearest neighbors to be searched. If knn is False, a Gaussian kernel width is set to the distance of the n_neighbors neighbor.

n_pcs (int or None (default: None)) – Number of principal components to use. If not specified, the full space is used of a pre-computed PCA, or 30 components are used when PCA is computed internally.

use_rep (None, ‘X’ or any key for .obsm (default: None)) – Use the indicated representation. If None, the representation is chosen automatically: for .n_vars < 50, .X is used, otherwise ‘X_pca’ is used.

use_highly_variable (bool (default: True)) – Whether to use highly variable genes only, stored in .var[‘highly_variable’].

knn (bool) – If True, use a hard threshold to restrict the number of neighbors to n_neighbors, that is, consider a knn graph. Otherwise, use a Gaussian Kernel to assign low weights to neighbors more distant than the n_neighbors nearest neighbor.

random_state (int) – A numpy random seed.

method ({{‘umap’, ‘hnsw’, ‘sklearn’}} (default: ‘umap’)) – Method to compute neighbors, only differs in runtime. The ‘hnsw’ method is most efficient and requires to pip install hnswlib. Connectivities are computed with adaptive kernel.

metric (str) – A known metric’s name or a callable that returns a distance.

metric_kwds (Optional[Dict]) – Options for the metric.

num_threads (int) – Number of threads to be used (for runtime).

copy (bool) – Return a copy instead of writing to adata.

connectivities (.obsp) – Sparse weighted adjacency matrix of the neighborhood graph of data points. Weights should be interpreted as connectivities. distances (.obsp) – Sparse matrix of distances for each pair of neighbors.

connectivities (.obsp) – Sparse weighted adjacency matrix of the neighborhood graph of data points. Weights should be interpreted as connectivities.

distances (.obsp) – Sparse matrix of distances for each pair of neighbors.

© Copyright 2024, Theislab.

---
