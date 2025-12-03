# Rapids-Singlecell-Complete - Api

**Pages:** 130

---

## Usage Principles — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_Usage_Principles.html

**Contents:**
- Usage Principles
- Contents
- Usage Principles#
- Import#
- Workflow#
  - AnnData setup#
  - Preprocessing#
  - Tools#
  - Decoupler-GPU#

The workflow of rapids-singlecell is basically the same as scanpy’s. The main difference is the speed at which rsc can analyze the data. For more information please checkout the notebooks and API documentation.

AnnData supports GPU arrays and Sparse Matrices.

Rapids-singlecell leverages this capability to perform analyses directly on GPU-enabled AnnData objects.

To get your AnnData object onto the GPU you can set X or each layers to a GPU based matrix.

You can also use rapids_singlecell.get to move arrays and matrices.

The preprocessing can be handled by the functions in pp. They offer accelerated versions of functions within scanpy.pp.

The functions provided in tl are designed to as near drop-in replacements for the functions in scanpy.tl, but offer significantly improved performance. Consequently, you can continue to use scanpy’s plotting API.

dcg offers accelerated drop in replacements for mlm(), ulm() and aucell()

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import rapids_singlecell as rsc
```

Example 2 (python):
```python
adata.X = cpx.scipy.sparse.csr_matrix(adata.X)  # moves `.X` to the GPU
adata.X = adata.X.get() # moves `.X` back to the CPU
```

Example 3 (unknown):
```unknown
rapids_singlecell.get
```

Example 4 (python):
```python
rsc.get.anndata_to_GPU(adata) # moves `.X` to the GPU
rsc.get.anndata_to_CPU(adata) # moves `.X` to the CPU
```

Example 5 (python):
```python
rsc.pp.highly_variable_genes(adata, n_top_genes=5000, flavor="seurat_v3", batch_key= "PatientNumber", layer = "counts")
adata = adata[:,adata.var["highly_variable"]==True]
rsc.pp.regress_out(adata,keys=["n_counts", "percent_MT"])
rsc.pp.scale(adata,max_value=10)
```

Example 6 (python):
```python
rsc.tl.tsne(adata)
sc.pl.tsne(adata, color="leiden")
```

Example 7 (python):
```python
import decoupler as dc
model = dc.op.resource("PanglaoDB", organism="human")
rsc.dcg.ulm(adata, model , tmin=3)
acts_mlm = dc.pp.get_obsm(adata, key="score_ulm")
sc.pl.umap(acts_mlm, color=['NK cells'], cmap='coolwarm', vcenter=0)
```

---

## decoupler-GPU: dcg — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/decoupler_gpu.html

**Contents:**
- decoupler-GPU: dcg
- decoupler-GPU: dcg#

decoupler.mt contains different statistical methods to extract biological activities. rapids_singlecell.dcg accelerates some of these methods.

Multivariate Linear Model (MLM).

Univariate Linear Model (ULM).

Area Under the Curve for set enrichment within single cells (AUCell).

Weighted Aggregate (WAGGR) :cite:`decoupler`.

Z-score (ZSCORE) :cite:`zscore`.

rapids_singlecell.gr.ligrec

rapids_singlecell.dcg.mlm

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
decoupler.mt
```

Example 2 (unknown):
```unknown
rapids_singlecell.dcg
```

---

## rapids_singlecell.tl.embedding_density — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.tl.embedding_density.html

**Contents:**
- rapids_singlecell.tl.embedding_density
- Contents
- rapids_singlecell.tl.embedding_density#

Calculate the density of cells in an embedding (per condition). Gaussian kernel density estimation is used to calculate the density of cells in an embedded space. This can be performed per category over a categorical cell annotation. The cell density can be plotted using the pl.embedding_density function. Note that density values are scaled to be between 0 and 1. Thus, the density value at each cell is only comparable to densities in the same category. This function was written by Sophie Tritschler and implemented into Scanpy by Malte Luecken. This function uses cuML’s KernelDensity. It returns log Likelihood as does sklearn’s implementation. scipy.stats implementation, used in scanpy, returns PDF.

The annotated data matrix.

The embedding over which the density will be calculated. This embedded representation should be found in adata.obsm['X_[basis]']`.

Key for categorical observation/cell annotation for which densities are calculated per category.

Name of the .obs covariate that will be added with the density estimates.

Number of cells that should be processed together.

The embedding dimensions over which the density should be calculated. This is limited to two components.

Updates adata.obs with an additional field specified by the key_added parameter. This parameter defaults to [basis]_density_[groupby], where [basis] is one of umap, diffmap, pca, tsne, or draw_graph_fa and [groupby] denotes the parameter input. Updates adata.uns with an additional field [key_added]_params.

Updates adata.obs with an additional field specified by the key_added parameter. This parameter defaults to [basis]_density_[groupby], where [basis] is one of umap, diffmap, pca, tsne, or draw_graph_fa and [groupby] denotes the parameter input.

Updates adata.uns with an additional field [key_added]_params.

rapids_singlecell.tl.mde

rapids_singlecell.tl.louvain

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
embedding_density()
```

Example 2 (unknown):
```unknown
pl.embedding_density
```

Example 3 (python):
```python
adata.obsm['X_[basis]']`
```

Example 4 (unknown):
```unknown
[basis]_density_[groupby]
```

Example 5 (unknown):
```unknown
draw_graph_fa
```

Example 6 (unknown):
```unknown
[key_added]_params
```

Example 7 (unknown):
```unknown
embedding_density()
```

---

## rapids_singlecell.pp.log1p — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.log1p.html

**Contents:**
- rapids_singlecell.pp.log1p
- Contents
- rapids_singlecell.pp.log1p#

Calculated the natural logarithm of one plus the sparse matrix.

Layer to normalize instead of X. If None, X is normalized.

Entry of .obsm to transform.

Whether to update adata or return the matrix.

Whether to return a copy or update adata. Not compatible with inplace=False.

Union[AnnData, spmatrix, ndarray, None]

The resulting sparse matrix after applying the natural logarithm of one plus the input matrix. If copy is set to True, returns the new sparse matrix. Otherwise, updates the adata object in-place and returns None.

rapids_singlecell.pp.normalize_total

rapids_singlecell.pp.highly_variable_genes

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
inplace=False
```

---

## Notebooks — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/notebooks.html

**Contents:**
- Notebooks
- Notebooks#

Sample notebooks for the rapids-singlecell package.

To get the datasets for the notebooks, please use this notebook

© Copyright 2025, Severin Dicks.

---

## rapids_singlecell.pp.scale — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.scale.html

**Contents:**
- rapids_singlecell.pp.scale
- Contents
- rapids_singlecell.pp.scale#

Scales matrix to unit variance and clips values

If False, omit zero-centering variables, which allows to handle sparse input efficiently.

Clip (truncate) to this value after scaling. If None, do not clip.

Whether this function should be performed inplace. If an AnnData object is passed, this also determines if a copy is returned.

If provided, which element of layers to scale.

If provided, which element of obsm to scale.

Restrict both the derivation of scaling parameters and the scaling itself to a certain set of observations. The mask is specified as a boolean array or a string referring to an array in obs. If the matrix is in csc format and a mask is provided, the matrix will be transformed to csr format.

If True, update AnnData with results. Otherwise, return results. See below for details of what is returned.

Union[spmatrix, ndarray, None]

Returns a scaled copy or updates adata with a scaled version of the original X and adata.layers['layer'], depending on inplace.

rapids_singlecell.pp.regress_out

rapids_singlecell.pp.pca

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
adata.layers['layer']
```

---

## decoupler-GPU: dcg — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_decoupler_gpu.html

**Contents:**
- decoupler-GPU: dcg
- decoupler-GPU: dcg#

decoupler.mt contains different statistical methods to extract biological activities. rapids_singlecell.dcg accelerates some of these methods.

Multivariate Linear Model (MLM).

Univariate Linear Model (ULM).

Area Under the Curve for set enrichment within single cells (AUCell).

Weighted Aggregate (WAGGR) :cite:`decoupler`.

Z-score (ZSCORE) :cite:`zscore`.

rapids_singlecell.gr.ligrec

rapids_singlecell.dcg.mlm

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
decoupler.mt
```

Example 2 (unknown):
```unknown
rapids_singlecell.dcg
```

---

## rapids_singlecell.get.X_to_CPU — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.get.X_to_CPU.html

**Contents:**
- rapids_singlecell.get.X_to_CPU
- Contents
- rapids_singlecell.get.X_to_CPU#

Transfers matrices and arrays from the GPU

Matrix or array to transfer to the host memory

Union[ndarray, csr_matrix, csc_matrix, Array]

rapids_singlecell.get.X_to_GPU

© Copyright 2025, Severin Dicks.

---

## rapids_singlecell.get.X_to_CPU — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.get.X_to_CPU.html

**Contents:**
- rapids_singlecell.get.X_to_CPU
- Contents
- rapids_singlecell.get.X_to_CPU#

Transfers matrices and arrays from the GPU

Matrix or array to transfer to the host memory

Union[ndarray, csr_matrix, csc_matrix, Array]

rapids_singlecell.get.X_to_GPU

© Copyright 2025, Severin Dicks.

---

## Ligrec Benchmark — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/notebooks/ligrec_benchmark.html

**Contents:**
- Ligrec Benchmark
- Contents
- Ligrec Benchmark#
- Load and Prepare Data#
- Ligrec Benchmark#

Author: Severin Dicks Copyright: scverse

This notebook benchmarks gr.ligrec for squidpy and rapids-singlecell.

To run this notebook please make sure you have a working rapids environment with all nessaray dependencies. Run the data_downloader notebook first to create the AnnData object we are working with. In this example workflow we’ll be looking at a dataset of ca. 90000 cells from Quin et al., Cell Research 2020.

We load the sparse count matrix from an h5ad file using Scanpy. The sparse count matrix will then be placed on the GPU and run basic preprocessing for rsc.gr.ligrec

First we download the interactions so that both function get evaluated in the same way

Next, we execute the function using both the rapids-singlecell and squidpy versions for comparison

1 Million Brain Cells

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import scanpy as sc
import squidpy as sq
import cupy as cp
import rapids_singlecell as rsc

import warnings

warnings.filterwarnings("ignore")
```

Example 2 (python):
```python
import rmm
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(
    managed_memory=False,  # Allows oversubscription
    pool_allocator=False,  # default is False
    devices=0,  # GPU device IDs to register. By default registers only GPU 0.
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 3 (python):
```python
rsc.gr.ligrec
```

Example 4 (python):
```python
%%time
adata = sc.read("h5/adata.raw.h5ad")
```

Example 5 (unknown):
```unknown
CPU times: user 2.09 s, sys: 147 ms, total: 2.23 s
Wall time: 2.23 s
```

Example 6 (python):
```python
rsc.get.anndata_to_GPU(adata)
```

Example 7 (unknown):
```unknown
(93575, 33694)
```

Example 8 (python):
```python
%%time
rsc.pp.flag_gene_family(adata, gene_family_name="MT", gene_family_prefix="MT-")
```

Example 9 (unknown):
```unknown
CPU times: user 4.78 ms, sys: 0 ns, total: 4.78 ms
Wall time: 4.77 ms
```

Example 10 (python):
```python
%%time
rsc.pp.calculate_qc_metrics(adata, qc_vars=["MT"])
```

Example 11 (unknown):
```unknown
CPU times: user 82.6 ms, sys: 0 ns, total: 82.6 ms
Wall time: 82.2 ms
```

Example 12 (python):
```python
%%time
adata = adata[adata.obs["n_genes_by_counts"] < 5000]
adata.shape
```

Example 13 (unknown):
```unknown
CPU times: user 107 ms, sys: 24.2 ms, total: 131 ms
Wall time: 130 ms
```

Example 14 (unknown):
```unknown
(92666, 33694)
```

Example 15 (python):
```python
%%time
adata = adata[adata.obs["pct_counts_MT"] < 20]
adata.shape
```

Example 16 (unknown):
```unknown
CPU times: user 9.85 ms, sys: 15.3 ms, total: 25.1 ms
Wall time: 24.7 ms
```

Example 17 (unknown):
```unknown
(91180, 33694)
```

Example 18 (python):
```python
%%time
rsc.pp.filter_genes(adata, min_cells=3)
```

Example 19 (unknown):
```unknown
filtered out 8034 genes based on n_cells_by_counts
CPU times: user 64.7 ms, sys: 32.2 ms, total: 96.9 ms
Wall time: 96.4 ms
```

Example 20 (python):
```python
%%time
rsc.pp.normalize_total(adata, target_sum=1e4)
```

Example 21 (unknown):
```unknown
CPU times: user 1.03 ms, sys: 319 µs, total: 1.35 ms
Wall time: 863 µs
```

Example 22 (python):
```python
%%time
rsc.pp.log1p(adata)
```

Example 23 (unknown):
```unknown
CPU times: user 0 ns, sys: 7 ms, total: 7 ms
Wall time: 6.58 ms
```

Example 24 (python):
```python
%%time
rsc.get.anndata_to_CPU(adata)
adata.raw = adata
```

Example 25 (unknown):
```unknown
CPU times: user 121 ms, sys: 36.2 ms, total: 157 ms
Wall time: 156 ms
```

Example 26 (unknown):
```unknown
AnnData object with n_obs × n_vars = 91180 × 25660
    obs: 'nGene', 'nUMI', 'CellFromTumor', 'PatientNumber', 'TumorType', 'TumorSite', 'CellType', 'n_genes_by_counts', 'total_counts', 'log1p_n_genes_by_counts', 'log1p_total_counts', 'total_counts_MT', 'pct_counts_MT', 'log1p_total_counts_MT'
    var: 'gene_ids', 'MT', 'n_cells_by_counts', 'total_counts', 'mean_counts', 'pct_dropout_by_counts', 'log1p_total_counts', 'log1p_mean_counts'
    uns: 'log1p'
```

Example 27 (python):
```python
interactions = rsc.squidpy_gpu._ligrec._get_interactions()
```

Example 28 (python):
```python
%%time
res_rsc = rsc.gr.ligrec(
    adata,
    n_perms=1000,
    interactions=interactions,
    cluster_key="CellType",
    copy=True,
    use_raw=True,
)
```

Example 29 (unknown):
```unknown
CPU times: user 3.45 s, sys: 316 ms, total: 3.77 s
Wall time: 3.77 s
```

Example 30 (unknown):
```unknown
res_rsc["means"].iloc[:10, :10]
```

Example 31 (unknown):
```unknown
res_rsc["pvalues"].iloc[:10, :10]
```

Example 32 (python):
```python
%%time
res_sq = sq.gr.ligrec(
    adata,
    n_perms=1000,
    interactions=interactions,
    cluster_key="CellType",
    copy=True,
    use_raw=True,
    n_jobs=32,
)
```

Example 33 (unknown):
```unknown
CPU times: user 20.4 s, sys: 2.02 s, total: 22.5 s
Wall time: 52.3 s
```

Example 34 (unknown):
```unknown
res_sq["means"].iloc[:10, :10]
```

Example 35 (unknown):
```unknown
res_sq["pvalues"].iloc[:10, :10]
```

---

## rapids_singlecell.pp.neighbors — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.neighbors.html

**Contents:**
- rapids_singlecell.pp.neighbors
- Contents
- rapids_singlecell.pp.neighbors#

Compute a neighborhood graph of observations with cuml.

The neighbor search efficiency of this heavily relies on cuml, which also provides a method for estimating connectivities of data points - the connectivity of the manifold.

Annotated data matrix.

The size of local neighborhood (in terms of number of neighboring data points) used for manifold approximation. Larger values result in more global views of the manifold, while smaller values result in more local data being preserved. In general values should be in the range 2 to 100.

Use this many PCs. If n_pcs==0 use .X if use_rep is None.

Use the indicated representation. 'X' or any key for .obsm is valid. If None, the representation is chosen automatically: For .n_vars < 50, .X is used, otherwise 'X_pca' is used. If 'X_pca' is not present, it’s computed with default parameters or n_pcs if present.

The query algorithm to use. Valid options are: 'brute'Brute-force search that computes distances to all data points, guaranteeing exact results. 'ivfflat'Uses inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells. 'ivfpq'Combines inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation. 'cagra'Employs the Compressed, Accurate Graph-based search to quickly find nearest neighbors by traversing a graph structure. 'nn_descent'Uses the NN-descent algorithm to approximate the k-nearest neighbors. Note: Performance may be degraded when Dask is active. 'all_neighbors'Uses the all-neighbors algorithm to approximate the k-nearest neighbors. Note: Performance may be degraded when Dask is active and algorithm is nn_descent. 'mg_ivfflat'Uses the Multi-GPU inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells. 'mg_ivfpq'Combines Multi-GPU inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation. Please ensure that the chosen algorithm is compatible with your dataset and the specific requirements of your search problem.

Brute-force search that computes distances to all data points, guaranteeing exact results.

Uses inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells.

Combines inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation.

Employs the Compressed, Accurate Graph-based search to quickly find nearest neighbors by traversing a graph structure.

Uses the NN-descent algorithm to approximate the k-nearest neighbors. Note: Performance may be degraded when Dask is active.

Uses the all-neighbors algorithm to approximate the k-nearest neighbors. Note: Performance may be degraded when Dask is active and algorithm is nn_descent.

Uses the Multi-GPU inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells.

Combines Multi-GPU inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation.

Please ensure that the chosen algorithm is compatible with your dataset and the specific requirements of your search problem.

A known metric’s name or a callable that returns a distance.

Options for the metric.

Options for the algorithm. For ivfflat and ivfpq algorithms, the following parameters can be specified: ’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)). ’n_probes’: Number of lists to probe during search. Default is 20. Higher values increase accuracy but reduce speed. For nn_descent algorithm, the following parameters can be specified: ’intermediate_graph_degree’: The degree of the intermediate graph. Default is None. It is recommended to set it to >= 1.5 * n_neighbors. For all_neighbors algorithm, the following parameters can be specified: ’algo’: The algorithm to use. Valid options are: ‘ivf_pq’ and ‘nn_descent’. Default is ‘nn_descent’. ’n_clusters’: Number of clusters/batches to partition the dataset into (> overlap_factor). Default is number of GPUs. ’overlap_factor’: Number of clusters each point is assigned to (must be < n_clusters). Default is 1. ’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)). Only available for ivf_pq algorithm. ’intermediate_graph_degree’: The degree of the intermediate graph. Default is None. It is recommended to set it to >= 1.5 * n_neighbors. Only available for nn_descent algorithm. For mg_ivfflat and mg_ivfpq algorithms, the following parameters can be specified: ’distribution_mode’: The distribution mode to use. Valid options are: ‘replicated’ and ‘shared’. Default is ‘replicated’. ’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)). ’n_probes’: Number of lists to probe during search. Default is 20. Higher values increase accuracy but reduce speed.

Options for the algorithm. For ivfflat and ivfpq algorithms, the following parameters can be specified:

’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)).

’n_probes’: Number of lists to probe during search. Default is 20. Higher values

increase accuracy but reduce speed.

For nn_descent algorithm, the following parameters can be specified:

’intermediate_graph_degree’: The degree of the intermediate graph. Default is None.

It is recommended to set it to >= 1.5 * n_neighbors.

For all_neighbors algorithm, the following parameters can be specified:

’algo’: The algorithm to use. Valid options are: ‘ivf_pq’ and ‘nn_descent’. Default is ‘nn_descent’.

’n_clusters’: Number of clusters/batches to partition the dataset into (> overlap_factor). Default is number of GPUs.

’overlap_factor’: Number of clusters each point is assigned to (must be < n_clusters). Default is 1.

’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)). Only available for ivf_pq algorithm.

’intermediate_graph_degree’: The degree of the intermediate graph. Default is None. It is recommended to set it to >= 1.5 * n_neighbors. Only available for nn_descent algorithm.

For mg_ivfflat and mg_ivfpq algorithms, the following parameters can be specified:

’distribution_mode’: The distribution mode to use. Valid options are: ‘replicated’ and ‘shared’. Default is ‘replicated’.

’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)).

’n_probes’: Number of lists to probe during search. Default is 20. Higher values

increase accuracy but reduce speed.

If not specified, the neighbors data is stored in .uns[‘neighbors’], distances and connectivities are stored in .obsp[‘distances’] and .obsp[‘connectivities’] respectively. If specified, the neighbors data is added to .uns[key_added], distances are stored in .obsp[key_added+’_distances’] and connectivities in .obsp[key_added+’_connectivities’].

Return a copy instead of writing to adata.

Depending on copy, updates or returns adata with the following: See key_added parameter description for the storage path of connectivities and distances. connectivitiessparse matrix of dtype float32.Weighted adjacency matrix of the neighborhood graph of data points. Weights should be interpreted as connectivities. distancessparse matrix of dtype float32.Instead of decaying weights, this stores distances for each pair of neighbors.

Depending on copy, updates or returns adata with the following:

See key_added parameter description for the storage path of connectivities and distances.

Weighted adjacency matrix of the neighborhood graph of data points. Weights should be interpreted as connectivities.

Instead of decaying weights, this stores distances for each pair of neighbors.

rapids_singlecell.pp.scrublet_simulate_doublets

rapids_singlecell.pp.bbknn

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
neighbors()
```

Example 2 (unknown):
```unknown
use_rep is None
```

Example 3 (unknown):
```unknown
RandomState
```

Example 4 (unknown):
```unknown
'nn_descent'
```

Example 5 (unknown):
```unknown
'all_neighbors'
```

Example 6 (unknown):
```unknown
'mg_ivfflat'
```

Example 7 (unknown):
```unknown
'nn_descent'
```

Example 8 (unknown):
```unknown
'all_neighbors'
```

Example 9 (unknown):
```unknown
'mg_ivfflat'
```

Example 10 (unknown):
```unknown
'chebyshev'
```

Example 11 (unknown):
```unknown
'manhattan'
```

Example 12 (unknown):
```unknown
'correlation'
```

Example 13 (unknown):
```unknown
'inner_product'
```

Example 14 (unknown):
```unknown
'euclidean'
```

Example 15 (unknown):
```unknown
'minkowski'
```

Example 16 (unknown):
```unknown
'jensenshannon'
```

Example 17 (unknown):
```unknown
'cityblock'
```

Example 18 (unknown):
```unknown
'haversine'
```

Example 19 (unknown):
```unknown
'sqeuclidean'
```

Example 20 (unknown):
```unknown
'chebyshev'
```

Example 21 (unknown):
```unknown
'cityblock'
```

Example 22 (unknown):
```unknown
'euclidean'
```

Example 23 (unknown):
```unknown
'hellinger'
```

Example 24 (unknown):
```unknown
'inner_product'
```

Example 25 (unknown):
```unknown
'manhattan'
```

Example 26 (unknown):
```unknown
'minkowski'
```

Example 27 (unknown):
```unknown
'euclidean'
```

Example 28 (unknown):
```unknown
mappingproxy({})
```

Example 29 (unknown):
```unknown
mappingproxy({})
```

Example 30 (unknown):
```unknown
>= 1.5 * n_neighbors
```

Example 31 (unknown):
```unknown
all_neighbors
```

Example 32 (unknown):
```unknown
>= 1.5 * n_neighbors
```

Example 33 (unknown):
```unknown
neighbors()
```

---

## rapids_singlecell.tl.embedding_density — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.tl.embedding_density.html

**Contents:**
- rapids_singlecell.tl.embedding_density
- Contents
- rapids_singlecell.tl.embedding_density#

Calculate the density of cells in an embedding (per condition). Gaussian kernel density estimation is used to calculate the density of cells in an embedded space. This can be performed per category over a categorical cell annotation. The cell density can be plotted using the pl.embedding_density function. Note that density values are scaled to be between 0 and 1. Thus, the density value at each cell is only comparable to densities in the same category. This function was written by Sophie Tritschler and implemented into Scanpy by Malte Luecken. This function uses cuML’s KernelDensity. It returns log Likelihood as does sklearn’s implementation. scipy.stats implementation, used in scanpy, returns PDF.

The annotated data matrix.

The embedding over which the density will be calculated. This embedded representation should be found in adata.obsm['X_[basis]']`.

Key for categorical observation/cell annotation for which densities are calculated per category.

Name of the .obs covariate that will be added with the density estimates.

Number of cells that should be processed together.

The embedding dimensions over which the density should be calculated. This is limited to two components.

Updates adata.obs with an additional field specified by the key_added parameter. This parameter defaults to [basis]_density_[groupby], where [basis] is one of umap, diffmap, pca, tsne, or draw_graph_fa and [groupby] denotes the parameter input. Updates adata.uns with an additional field [key_added]_params.

Updates adata.obs with an additional field specified by the key_added parameter. This parameter defaults to [basis]_density_[groupby], where [basis] is one of umap, diffmap, pca, tsne, or draw_graph_fa and [groupby] denotes the parameter input.

Updates adata.uns with an additional field [key_added]_params.

rapids_singlecell.tl.mde

rapids_singlecell.tl.louvain

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
embedding_density()
```

Example 2 (unknown):
```unknown
pl.embedding_density
```

Example 3 (python):
```python
adata.obsm['X_[basis]']`
```

Example 4 (unknown):
```unknown
[basis]_density_[groupby]
```

Example 5 (unknown):
```unknown
draw_graph_fa
```

Example 6 (unknown):
```unknown
[key_added]_params
```

Example 7 (unknown):
```unknown
embedding_density()
```

---

## rapids_singlecell.pp.log1p — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.log1p.html

**Contents:**
- rapids_singlecell.pp.log1p
- Contents
- rapids_singlecell.pp.log1p#

Calculated the natural logarithm of one plus the sparse matrix.

Layer to normalize instead of X. If None, X is normalized.

Entry of .obsm to transform.

Whether to update adata or return the matrix.

Whether to return a copy or update adata. Not compatible with inplace=False.

Union[AnnData, spmatrix, ndarray, None]

The resulting sparse matrix after applying the natural logarithm of one plus the input matrix. If copy is set to True, returns the new sparse matrix. Otherwise, updates the adata object in-place and returns None.

rapids_singlecell.pp.normalize_total

rapids_singlecell.pp.highly_variable_genes

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
inplace=False
```

---

## 1 Million Brain Cells — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/notebooks/demo_gpu-seuratv3-brain-1M.html

**Contents:**
- 1 Million Brain Cells
- Contents
- 1 Million Brain Cells#
- Load and Prepare Data#
- Preprocessing#
  - Quality Control#
  - Filter#
  - Normalize#
  - Select Most Variable Genes#
  - Scale#
  - Principal component analysis#
- Clustering and Visualization#
  - Computing the neighborhood graph and UMAP#
  - Clustering#
- TSNE#
- Differential expression analysis#
- Diffusion Maps#

Author: Severin Dicks Copyright: scverse

To run this notebook please make sure you have a working environment with all nessaray dependencies. Run the data_downloader notebook first to create the AnnData object we are working with. In this example workflow we’ll be looking at a dataset of 1000000 brain cells from Nvidia.

We load the sparse count matrix from an h5ad file using Scanpy. The sparse count matrix will then be placed on the GPU.

We now load the the AnnData object into VRAM.

Verify the shape of the resulting sparse matrix:

We perform a basic qulitiy control and plot the results

We filter the count matrix to remove cells with an extreme number of genes expressed. We also filter out cells with a mitchondrial countent of more than 20%.

Many python objects are not deallocated until garbage collection runs. When working with data that barely fits in memory (generally, >50%) you may need to manually trigger garbage collection to reclaim memory.

We also filter out genes that are expressed in less than 3 cells.

We store the raw expression counts in the .layer["counts"]

We normalize the count matrix so that the total counts in each cell sum to 1e4.

Next, we log transform the count matrix.

Now we search for highly variable genes. This function only supports the flavors cell_ranger seurat seurat_v3 and pearson_residuals. As you can in scanpy you can filter based on cutoffs or select the top n cells. You can also use a batch_key to reduce batcheffects.

In this example we use seurat_v3 for selecting highly variable genes based on the raw counts in .layer["counts"].

Now we safe this version of the AnnData as adata.raw.

Now we restrict our AnnData object to the highly variable genes.

Next we regress out effects of counts per cell and the mitochondrial content of the cells. As you can with scanpy you can use every numerical column in .obs for this.

Finally, we scale the count matrix to obtain a z-score and apply a cutoff value of 10 standard deviations.

We use PCA to reduce the dimensionality of the matrix to its top 100 principal components. We use the PCA implementation from cuml to run this. With use_highly_variable = False we save VRAM since we already subset the matrix to only HVGs.

We can use scanpy pca_variance_ratio plot to inspect the contribution of single PCs to the total variance in the data.

Now we move .X and .layers out of the GPU.

Next we compute the neighborhood graph using rsc.

Scanpy CPU implementation of nearest neighbor uses an approximation, while the GPU version calculates the exact graph. Both methods are valid, but you might see differences.

Next we calculate the UMAP embedding using rapdis.

Next, we use the Louvain and Leiden algorithm for graph-based clustering.

We now use logistic regression to compute a ranking for highly differential genes in each Louvaincluster.

After this you can use X_diffmap for sc.pp.neighbors and other functions.

Multi-GPU Showcase with persist

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import scanpy as sc
import cupy as cp

import time
import rapids_singlecell as rsc

import warnings

warnings.filterwarnings("ignore")
```

Example 2 (python):
```python
import rmm
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(
    managed_memory=False,  # Allows oversubscription
    pool_allocator=False,  # default is False
    devices=0,  # GPU device IDs to register. By default registers only GPU 0.
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 3 (unknown):
```unknown
data_load_start = time.time()
```

Example 4 (python):
```python
%%time
adata = sc.read("h5/nvidia_1.3M.h5ad")
adata.var_names_make_unique()
adata = adata[:1_000_000, :].copy()
```

Example 5 (unknown):
```unknown
CPU times: user 57.1 s, sys: 10.2 s, total: 1min 7s
Wall time: 1min 8s
```

Example 6 (python):
```python
%%time
rsc.get.anndata_to_GPU(adata)
```

Example 7 (unknown):
```unknown
CPU times: user 747 ms, sys: 3.4 s, total: 4.15 s
Wall time: 4.16 s
```

Example 8 (python):
```python
adata.shape
```

Example 9 (unknown):
```unknown
(1000000, 27998)
```

Example 10 (python):
```python
data_load_time = time.time()
print("Total data load and format time: %s" % (data_load_time - data_load_start))
```

Example 11 (unknown):
```unknown
Total data load and format time: 72.75754356384277
```

Example 12 (unknown):
```unknown
preprocess_start = time.time()
```

Example 13 (python):
```python
%%time
rsc.pp.flag_gene_family(adata, gene_family_name="MT", gene_family_prefix="mt-")
```

Example 14 (unknown):
```unknown
CPU times: user 4.99 ms, sys: 9 µs, total: 5 ms
Wall time: 5.02 ms
```

Example 15 (python):
```python
%%time
rsc.pp.calculate_qc_metrics(adata, qc_vars=["MT"])
```

Example 16 (unknown):
```unknown
CPU times: user 294 ms, sys: 10.8 ms, total: 305 ms
Wall time: 387 ms
```

Example 17 (python):
```python
%%time
sc.pl.scatter(adata, "total_counts", "pct_counts_MT")
sc.pl.scatter(adata, "total_counts", "n_genes_by_counts")
```

Example 18 (unknown):
```unknown
CPU times: user 3.64 s, sys: 365 ms, total: 4.01 s
Wall time: 3.69 s
```

Example 19 (python):
```python
%%time
sc.pl.violin(adata, keys="n_genes_by_counts")
sc.pl.violin(adata, keys="total_counts")
sc.pl.violin(adata, keys="pct_counts_MT")
```

Example 20 (unknown):
```unknown
CPU times: user 18.7 s, sys: 36 s, total: 54.8 s
Wall time: 12.5 s
```

Example 21 (python):
```python
%%time
adata = adata[
    (adata.obs["n_genes_by_counts"] < 5000)
    & (adata.obs["n_genes_by_counts"] > 500)
    & (adata.obs["pct_counts_MT"] < 20)
].copy()
```

Example 22 (unknown):
```unknown
CPU times: user 164 ms, sys: 26.2 ms, total: 190 ms
Wall time: 204 ms
```

Example 23 (unknown):
```unknown
%%time
gc.collect()
```

Example 24 (unknown):
```unknown
CPU times: user 116 ms, sys: 28 ms, total: 144 ms
Wall time: 144 ms
```

Example 25 (python):
```python
%%time
rsc.pp.filter_genes(adata, min_cells=3)
```

Example 26 (unknown):
```unknown
filtered out 5401 genes based on n_cells_by_counts
CPU times: user 813 ms, sys: 70.2 ms, total: 883 ms
Wall time: 3.04 s
```

Example 27 (unknown):
```unknown
.layer["counts"]
```

Example 28 (python):
```python
adata.layers["counts"] = adata.X.copy()
```

Example 29 (python):
```python
adata.shape
```

Example 30 (unknown):
```unknown
(982490, 22597)
```

Example 31 (python):
```python
%%time
rsc.pp.normalize_total(adata, target_sum=1e4)
```

Example 32 (unknown):
```unknown
CPU times: user 1.22 ms, sys: 0 ns, total: 1.22 ms
Wall time: 7.39 ms
```

Example 33 (python):
```python
%%time
rsc.pp.log1p(adata)
```

Example 34 (unknown):
```unknown
CPU times: user 70 ms, sys: 5.09 ms, total: 75.1 ms
Wall time: 173 ms
```

Example 35 (unknown):
```unknown
cell_ranger
```

Example 36 (unknown):
```unknown
pearson_residuals
```

Example 37 (unknown):
```unknown
.layer["counts"]
```

Example 38 (python):
```python
%%time
rsc.pp.highly_variable_genes(
    adata, n_top_genes=5000, flavor="seurat_v3", layer="counts"
)
```

Example 39 (unknown):
```unknown
CPU times: user 5.2 s, sys: 3.9 s, total: 9.1 s
Wall time: 5.92 s
```

Example 40 (python):
```python
%%time
rsc.get.anndata_to_CPU(adata, layer="counts")
```

Example 41 (unknown):
```unknown
CPU times: user 1.52 s, sys: 970 ms, total: 2.49 s
Wall time: 2.5 s
```

Example 42 (python):
```python
%%time
adata.raw = adata
```

Example 43 (unknown):
```unknown
CPU times: user 1.22 s, sys: 943 ms, total: 2.17 s
Wall time: 2.17 s
```

Example 44 (python):
```python
%%time
adata = adata[:, adata.var["highly_variable"]]
```

Example 45 (unknown):
```unknown
CPU times: user 678 ms, sys: 1 s, total: 1.68 s
Wall time: 1.69 s
```

Example 46 (python):
```python
adata.shape
```

Example 47 (unknown):
```unknown
(982490, 5000)
```

Example 48 (python):
```python
%%time
rsc.pp.regress_out(adata, keys=["total_counts", "pct_counts_MT"])
```

Example 49 (unknown):
```unknown
CPU times: user 11.1 s, sys: 3.27 s, total: 14.3 s
Wall time: 17.4 s
```

Example 50 (python):
```python
%%time
rsc.pp.scale(adata, max_value=10)
```

Example 51 (unknown):
```unknown
CPU times: user 476 ms, sys: 26.4 ms, total: 503 ms
Wall time: 1.51 s
```

Example 52 (unknown):
```unknown
use_highly_variable = False
```

Example 53 (python):
```python
%%time
rsc.pp.pca(adata, n_comps=100, use_highly_variable=False)
```

Example 54 (unknown):
```unknown
CPU times: user 5.27 s, sys: 86.4 ms, total: 5.36 s
Wall time: 6.88 s
```

Example 55 (unknown):
```unknown
pca_variance_ratio
```

Example 56 (python):
```python
sc.pl.pca_variance_ratio(adata, log=True, n_pcs=100)
```

Example 57 (python):
```python
%%time
rsc.get.anndata_to_CPU(adata)
```

Example 58 (unknown):
```unknown
CPU times: user 1.1 s, sys: 1.23 s, total: 2.33 s
Wall time: 2.33 s
```

Example 59 (python):
```python
preprocess_time = time.time()
print("Total Preprocessing time: %s" % (preprocess_time - preprocess_start))
```

Example 60 (unknown):
```unknown
Total Preprocessing time: 61.350332260131836
```

Example 61 (python):
```python
%%time
rsc.pp.neighbors(adata, n_neighbors=15, n_pcs=50)
```

Example 62 (unknown):
```unknown
CPU times: user 18.7 s, sys: 169 ms, total: 18.8 s
Wall time: 18.8 s
```

Example 63 (python):
```python
%%time
rsc.tl.umap(adata, min_dist=0.3)
```

Example 64 (unknown):
```unknown
CPU times: user 2.42 s, sys: 122 ms, total: 2.54 s
Wall time: 2.54 s
```

Example 65 (python):
```python
%%time
rsc.tl.louvain(adata, resolution=0.6)
```

Example 66 (unknown):
```unknown
CPU times: user 5.91 s, sys: 7.63 s, total: 13.5 s
Wall time: 17.8 s
```

Example 67 (python):
```python
%%time
rsc.tl.leiden(adata, resolution=1.0)
```

Example 68 (unknown):
```unknown
CPU times: user 1.93 s, sys: 4.78 s, total: 6.71 s
Wall time: 6.73 s
```

Example 69 (python):
```python
%%time
sc.pl.umap(adata, color=["louvain", "leiden"], legend_loc="on data")
```

Example 70 (unknown):
```unknown
CPU times: user 4.72 s, sys: 182 ms, total: 4.9 s
Wall time: 4.73 s
```

Example 71 (python):
```python
%%time
rsc.tl.tsne(adata, n_pcs=40)
```

Example 72 (unknown):
```unknown
[W] [17:15:19.868684] # of Nearest Neighbors should be at least 3 * perplexity. Your results might be a bit strange...
CPU times: user 22.4 s, sys: 9.33 s, total: 31.8 s
Wall time: 31.8 s
```

Example 73 (python):
```python
sc.pl.tsne(adata, color=["louvain", "leiden"], legend_loc="on data")
```

Example 74 (python):
```python
%%time
rsc.tl.rank_genes_groups_logreg(adata, groupby="louvain", use_raw=False)
```

Example 75 (unknown):
```unknown
[W] [17:16:57.048840] L-BFGS stopped, because the line search failed to advance (step delta = 0.000000)
CPU times: user 41.3 s, sys: 19.4 s, total: 1min
Wall time: 1min
```

Example 76 (python):
```python
%%time
sc.pl.rank_genes_groups(adata, n_genes=20)
```

Example 77 (unknown):
```unknown
CPU times: user 2.77 s, sys: 297 ms, total: 3.06 s
Wall time: 2.89 s
```

Example 78 (python):
```python
%%time
rsc.tl.diffmap(adata)
adata.obsm["X_diffmap"] = adata.obsm["X_diffmap"][:, 1:]
```

Example 79 (unknown):
```unknown
CPU times: user 7.37 s, sys: 25.8 s, total: 33.2 s
Wall time: 2.95 s
```

Example 80 (python):
```python
sc.pl.diffmap(adata, color="louvain")
```

Example 81 (python):
```python
sc.pp.neighbors
```

Example 82 (python):
```python
print("Total Processing time: %s" % (time.time() - preprocess_start))
```

Example 83 (unknown):
```unknown
Total Processing time: 217.8621642589569
```

---

## rapids_singlecell.pp.scrublet_simulate_doublets — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.scrublet_simulate_doublets.html

**Contents:**
- rapids_singlecell.pp.scrublet_simulate_doublets
- Contents
- rapids_singlecell.pp.scrublet_simulate_doublets#

Simulate doublets by adding the counts of random observed transcriptome pairs.

The annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes. Genes should have been filtered for expression and variability, and the object should contain raw expression of the same dimensions.

Layer of adata where raw values are stored, or ‘X’ if values are in .X.

Number of doublets to simulate relative to the number of observed transcriptomes. If None, self.sim_doublet_ratio is used.

Rate for sampling UMIs when creating synthetic doublets. If 1.0, each doublet is created by simply adding the UMIs from two randomly sampled observed transcriptomes. For values less than 1, the UMI counts are added and then randomly sampled at the specified rate.

adata : anndata.AnnData with simulated doublets in .X Adds fields to adata: .obsm['scrublet']['doublet_parents']Pairs of .obs_names used to generate each simulated doublet transcriptome .uns['scrublet']['parameters']Dictionary of Scrublet parameters

adata : anndata.AnnData with simulated doublets in .X Adds fields to adata:

Pairs of .obs_names used to generate each simulated doublet transcriptome

Dictionary of Scrublet parameters

Main way of running Scrublet, runs preprocessing, doublet simulation (this function) and calling.

Plot histogram of doublet scores for observed transcriptomes and simulated doublets.

rapids_singlecell.pp.scrublet

rapids_singlecell.pp.neighbors

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
scrublet_simulate_doublets()
```

Example 2 (unknown):
```unknown
.obsm['scrublet']['doublet_parents']
```

Example 3 (unknown):
```unknown
.uns['scrublet']['parameters']
```

Example 4 (unknown):
```unknown
scrublet_score_distribution()
```

Example 5 (unknown):
```unknown
scrublet_simulate_doublets()
```

---

## rapids_singlecell.tl.tsne — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.tl.tsne.html

**Contents:**
- rapids_singlecell.tl.tsne
- Contents
- rapids_singlecell.tl.tsne#

Performs t-distributed stochastic neighborhood embedding (tSNE) using cuml library.

Annotated data matrix.

Use this many PCs. If n_pcs==0 use .X if use_rep is None.

Use the indicated representation. 'X' or any key for .obsm is valid. If None, the representation is chosen automatically: For .n_vars < 50, .X is used, otherwise 'X_pca' is used. If 'X_pca' is not present, it’s computed with default parameters or n_pcs if present.

The perplexity is related to the number of nearest neighbors that is used in other manifold learning algorithms. Larger datasets usually require a larger perplexity. Consider selecting a value between 5 and 50. The choice is not extremely critical since t-SNE is quite insensitive to this parameter.

Controls how tight natural clusters in the original space are in the embedded space and how much space will be between them. For larger values, the space between natural clusters will be larger in the embedded space. Again, the choice of this parameter is not very critical. If the cost function increases during initial optimization, the early exaggeration factor or the learning rate might be too high.

Note that the R-package “Rtsne” and cuML uses a default of 200. The learning rate can be a critical parameter. It should be between 100 and 1000. If the cost function increases during initial optimization, the early exaggeration factor or the learning rate might be too high. If the cost function gets stuck in a bad local minimum increasing the learning rate helps sometimes.

‘barnes_hut’ and ‘fft’ are fast approximations. ‘exact’ is more accurate but slower.

Distance metric to use. Supported distances are [‘l1, ‘cityblock’, ‘manhattan’, ‘euclidean’, ‘l2’, ‘sqeuclidean’, ‘minkowski’, ‘chebyshev’, ‘cosine’, ‘correlation’]

If not specified, the embedding is stored as obsm['X_tsne'] and the the parameters in uns['tsne']. If specified, the embedding is stored as obsm[key_added] and the the parameters in uns[key_added].

Return a copy instead of writing to adata.

Depending on copy, returns or updates adata with the following fields. adata.obsm['X_tsne' | key_added]ndarray (dtype float)tSNE coordinates of data. adata.uns['tsne' | key_added]['params']dicttSNE parameters perplexity, early_exaggeration, learning_rate, method, metric, and use_rep.

Depending on copy, returns or updates adata with the following fields.

tSNE coordinates of data.

tSNE parameters perplexity, early_exaggeration, learning_rate, method, metric, and use_rep.

rapids_singlecell.tl.umap

rapids_singlecell.tl.diffmap

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
use_rep is None
```

Example 2 (unknown):
```unknown
'barnes_hut'
```

Example 3 (unknown):
```unknown
'euclidean'
```

Example 4 (unknown):
```unknown
[key_added]
```

Example 5 (unknown):
```unknown
[key_added]
```

Example 6 (python):
```python
adata.obsm['X_tsne' | key_added]
```

Example 7 (python):
```python
adata.uns['tsne' | key_added]['params']
```

Example 8 (unknown):
```unknown
early_exaggeration
```

Example 9 (unknown):
```unknown
learning_rate
```

---

## Get object from AnnData: get — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_get.html

**Contents:**
- Get object from AnnData: get
- Get object from AnnData: get#

These functions offer convineant ways to move arrays and matrices from and to the GPU.

get.aggregate(adata, by, func, *[, axis, ...])

Aggregate data matrix based on some categorical grouping.

get.anndata_to_GPU(adata[, layer, ...])

Transfers matrices and arrays to the GPU

get.anndata_to_CPU(adata[, layer, ...])

Transfers matrices and arrays from the GPU

get.X_to_GPU(X[, warning])

Transfers matrices and arrays to the GPU

Transfers matrices and arrays from the GPU

rapids_singlecell.dcg.zscore

rapids_singlecell.get.aggregate

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
get.aggregate
```

Example 2 (unknown):
```unknown
get.anndata_to_GPU
```

Example 3 (unknown):
```unknown
get.anndata_to_CPU
```

Example 4 (unknown):
```unknown
get.X_to_GPU
```

Example 5 (unknown):
```unknown
get.X_to_CPU
```

---

## rapids_singlecell.tl.score_genes_cell_cycle — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.tl.score_genes_cell_cycle.html

**Contents:**
- rapids_singlecell.tl.score_genes_cell_cycle
- Contents
- rapids_singlecell.tl.score_genes_cell_cycle#

Score cell cycle genes

Given two lists of genes associated to S phase and G2M phase, calculates scores and assigns a cell cycle phase (G1, S or G2M). See score_genes() for more explanation.

The annotated data matrix.

List of genes associated with S phase.

List of genes associated with G2M phase.

Copy adata or modify it inplace.

Are passed to score_genes(). ctrl_size is not possible, as it’s set as min(len(s_genes), len(g2m_genes)).

Returns None if copy=False, else returns an AnnData object. Sets the following fields: adata.obs['S_score']pandas.Series (dtype object)The score for S phase for each cell. adata.obs['G2M_score']pandas.Series (dtype object)The score for G2M phase for each cell. adata.obs['phase']pandas.Series (dtype object)The cell cycle phase (S, G2M or G1) for each cell.

Returns None if copy=False, else returns an AnnData object. Sets the following fields:

The score for S phase for each cell.

The score for G2M phase for each cell.

The cell cycle phase (S, G2M or G1) for each cell.

rapids_singlecell.tl.score_genes

rapids_singlecell.tl.rank_genes_groups_logreg

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
score_genes_cell_cycle()
```

Example 2 (unknown):
```unknown
score_genes()
```

Example 3 (unknown):
```unknown
score_genes()
```

Example 4 (unknown):
```unknown
min(len(s_genes), len(g2m_genes))
```

Example 5 (python):
```python
adata.obs['S_score']
```

Example 6 (unknown):
```unknown
pandas.Series
```

Example 7 (python):
```python
adata.obs['G2M_score']
```

Example 8 (unknown):
```unknown
pandas.Series
```

Example 9 (python):
```python
adata.obs['phase']
```

Example 10 (unknown):
```unknown
pandas.Series
```

Example 11 (unknown):
```unknown
score_genes
```

Example 12 (unknown):
```unknown
score_genes_cell_cycle()
```

---

## Pearson Residues Example — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/notebooks/03_demo_gpu-PR.html

**Contents:**
- Pearson Residues Example
- Contents
- Pearson Residues Example#
- Load and Prepare Data#
- Preprocessing#
  - Quality Control#
  - Filter#
  - Normalize#
  - Identifying Highly Variable Genes#
  - Normalize Pearson residuals#
  - Performing PCA on Pearson Residuals#

Author: Severin Dicks Copyright scverse

We load the sparse count matrix from an h5ad file using Scanpy. The sparse count matrix will then be placed on the GPU.

We calculate quality control (QC) metrics to assess cell and gene quality. These include:

Total counts per cell (library size)

Number of detected genes per cell

Percentage of counts from mitochondrial (MT) and ribosomal (RIBO) genes

Per gene metrics (gene space):

Total counts per gene

Number of cells expressing each gene

These metrics help identify low-quality or stressed cells and ensure a meaningful feature set for downstream analysis.

To visualize the quality control (QC) metrics, we generate the following plots:

Scatter plot: Total counts vs. Mitochondrial percentage

This plot shows the relationship between the total UMI counts per cell and the percentage of mitochondrial (MT) gene expression.

Cells with high mitochondrial percentages may indicate stressed or dying cells.

Scatter plot: Total counts vs. Number of detected genes

This plot displays the correlation between the total UMI counts per cell and the number of detected genes.

A strong correlation is expected, but outliers with low gene counts might indicate empty droplets or dead cells.

Violin plot: Number of detected genes per cell

This violin plot visualizes the distribution of the number of detected genes per cell.

It helps identify cells with abnormally low or high gene counts, which could be filtered out.

Violin plot: Total counts per cell

This plot shows the distribution of total counts per cell, indicating library size variation.

Extreme values may suggest low-quality or overly dominant cells.

Violin plot: Percentage of mitochondrial counts per cell

This plot illustrates the distribution of mitochondrial gene expression across all cells.

High mitochondrial content could be a sign of cell stress or apoptosis.

These visualizations help assess dataset quality and guide decisions on filtering low-quality cells.

We filter the count matrix to remove cells with an extreme number of genes expressed. We also filter out cells with a mitchondrial countent of more than 20%.

We also filter out genes that are expressed in less than 3 cells.

The size of our count matrix is now reduced.

Before performing further transformations on the data, we store the raw count matrix in the .layers attribute. This ensures that the original unnormalized expression values remain accessible for later analyses.

We normalize the count matrix so that the total counts in each cell sum to 1e4.

Next, we data transform the count matrix.

Next, we identify highly variable genes (HVGs), which capture the most biologically relevant variation in the dataset. These genes are selected based on their variance, helping to reduce noise and focus on meaningful signals.

We use the Pearson residuals method to detect HVGs while preserving statistical robustness

Now we restrict our AnnData object to the highly variable genes.

To correct for technical biases and overdispersion in single-cell data, we apply Pearson residual normalization, a method that stabilizes variance across genes.

This transformation enhances the detection of biological variation while reducing noise. We store the Pearson residuals in a separate layer to preserve the original data:

To reduce the dimensionality of the dataset while preserving meaningful variation, we perform Principal Component Analysis (PCA) using the Pearson residuals. This approach ensures that technical noise is minimized, allowing better downstream analysis.

We compute 100 principal components (PCs) from the normalized data

Now we move .X and .layers out of the GPU.

We have now finished the preprocessing of the data.

Decoupler-GPU: Accelerated Transcriptional Regulatory Analysis

Spatial Autocorrelation in Spatial Data

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import scanpy as sc
import cupy as cp

import time
import rapids_singlecell as rsc

import warnings

warnings.filterwarnings("ignore")
```

Example 2 (python):
```python
import rmm
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(
    managed_memory=False,  # Allows oversubscription
    pool_allocator=False,  # default is False
    devices=0,  # GPU device IDs to register. By default registers only GPU 0.
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 3 (unknown):
```unknown
data_load_start = time.time()
```

Example 4 (python):
```python
%%time
adata = sc.read("h5/dli_census.h5ad")
```

Example 5 (unknown):
```unknown
CPU times: user 354 ms, sys: 1.36 s, total: 1.71 s
Wall time: 1.71 s
```

Example 6 (python):
```python
%%time
rsc.get.anndata_to_GPU(adata)
```

Example 7 (unknown):
```unknown
CPU times: user 158 ms, sys: 2.23 s, total: 2.38 s
Wall time: 2.38 s
```

Example 8 (python):
```python
data_load_time = time.time()
print("Total data load and format time: %s" % (data_load_time - data_load_start))
```

Example 9 (unknown):
```unknown
Total data load and format time: 4.109776496887207
```

Example 10 (unknown):
```unknown
preprocess_start = time.time()
```

Example 11 (python):
```python
adata.var_names = adata.var.feature_name
```

Example 12 (python):
```python
%%time
rsc.pp.flag_gene_family(adata, gene_family_name="MT", gene_family_prefix="MT")
```

Example 13 (unknown):
```unknown
CPU times: user 6.71 ms, sys: 0 ns, total: 6.71 ms
Wall time: 6.65 ms
```

Example 14 (python):
```python
%%time
rsc.pp.flag_gene_family(adata, gene_family_name="RIBO", gene_family_prefix="RPS")
```

Example 15 (unknown):
```unknown
CPU times: user 6.2 ms, sys: 103 μs, total: 6.31 ms
Wall time: 6.22 ms
```

Example 16 (python):
```python
%%time
rsc.pp.calculate_qc_metrics(adata, qc_vars=["MT", "RIBO"])
```

Example 17 (unknown):
```unknown
CPU times: user 70.1 ms, sys: 8.1 ms, total: 78.2 ms
Wall time: 77.7 ms
```

Example 18 (python):
```python
sc.pl.scatter(adata, x="total_counts", y="pct_counts_MT")
sc.pl.scatter(adata, x="total_counts", y="n_genes_by_counts")
```

Example 19 (python):
```python
sc.pl.violin(adata, "n_genes_by_counts", jitter=0.4, groupby="assay")
sc.pl.violin(adata, "total_counts", jitter=0.4, groupby="assay")
sc.pl.violin(adata, "pct_counts_MT", jitter=0.4, groupby="assay")
```

Example 20 (python):
```python
%%time
adata = adata[adata.obs["n_genes_by_counts"] < 5000]
adata = adata[adata.obs["pct_counts_MT"] < 20]
```

Example 21 (unknown):
```unknown
CPU times: user 128 ms, sys: 16.2 ms, total: 144 ms
Wall time: 143 ms
```

Example 22 (python):
```python
%%time
rsc.pp.filter_genes(adata, min_cells=3)
```

Example 23 (unknown):
```unknown
filtered out 33823 genes that are detected in less than 3 cells
CPU times: user 392 ms, sys: 101 ms, total: 493 ms
Wall time: 625 ms
```

Example 24 (python):
```python
adata.shape
```

Example 25 (unknown):
```unknown
(213082, 28065)
```

Example 26 (python):
```python
adata.layers["counts"] = adata.X.copy()
```

Example 27 (python):
```python
%%time
rsc.pp.normalize_total(adata, target_sum=1e4)
```

Example 28 (unknown):
```unknown
CPU times: user 1.78 ms, sys: 97 μs, total: 1.87 ms
Wall time: 1.41 ms
```

Example 29 (python):
```python
%%time
rsc.pp.log1p(adata)
```

Example 30 (unknown):
```unknown
CPU times: user 35.6 ms, sys: 19.1 ms, total: 54.6 ms
Wall time: 54.1 ms
```

Example 31 (python):
```python
adata.raw = adata
```

Example 32 (python):
```python
%%time
rsc.pp.highly_variable_genes(
    adata, n_top_genes=5000, flavor="pearson_residuals", layer="counts"
)
```

Example 33 (unknown):
```unknown
CPU times: user 702 ms, sys: 60.5 ms, total: 762 ms
Wall time: 802 ms
```

Example 34 (python):
```python
%%time
rsc.pp.filter_highly_variable(adata)
```

Example 35 (unknown):
```unknown
CPU times: user 648 ms, sys: 400 ms, total: 1.05 s
Wall time: 1.27 s
```

Example 36 (python):
```python
adata.shape
```

Example 37 (unknown):
```unknown
(213082, 5000)
```

Example 38 (python):
```python
%%time
adata.layers["pearson_residuals"] = rsc.pp.normalize_pearson_residuals(
    adata, layer="counts", inplace=False
)
```

Example 39 (unknown):
```unknown
CPU times: user 152 ms, sys: 15 ms, total: 167 ms
Wall time: 167 ms
```

Example 40 (python):
```python
%%time
rsc.pp.pca(adata, n_comps=100, layer="pearson_residuals")
```

Example 41 (unknown):
```unknown
CPU times: user 1.27 s, sys: 116 ms, total: 1.39 s
Wall time: 1.59 s
```

Example 42 (python):
```python
sc.pl.pca_variance_ratio(adata, log=True, n_pcs=100)
```

Example 43 (python):
```python
%%time
rsc.get.anndata_to_CPU(adata, convert_all=True)
```

Example 44 (unknown):
```unknown
CPU times: user 445 ms, sys: 324 ms, total: 769 ms
Wall time: 768 ms
```

Example 45 (python):
```python
preprocess_time = time.time()
print("Total Preprocessing time: %s" % (preprocess_time - preprocess_start))
```

Example 46 (unknown):
```unknown
Total Preprocessing time: 10.96704626083374
```

---

## rapids_singlecell.get.anndata_to_CPU — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.get.anndata_to_CPU.html

**Contents:**
- rapids_singlecell.get.anndata_to_CPU
- Contents
- rapids_singlecell.get.anndata_to_CPU#

Transfers matrices and arrays from the GPU

Layer to use as input instead of X. If None, X is used.

If True, move all GPU based arrays and matrices to the host memory

Whether to return a copy or update adata.

Updates adata inplace or returns an updated copy

rapids_singlecell.get.anndata_to_GPU

rapids_singlecell.get.X_to_GPU

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata_to_CPU()
```

Example 2 (unknown):
```unknown
anndata_to_CPU()
```

---

## rapids_singlecell.pp.pca — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.pca.html

**Contents:**
- rapids_singlecell.pp.pca
- Contents
- rapids_singlecell.pp.pca#

Performs PCA using the cuml decomposition function.

Number of principal components to compute. Defaults to 50, or 1 - minimum dimension size of selected representation

If provided, use adata.layers[layer] for expression values instead of adata.X.

If True, compute standard PCA from covariance matrix. If False, omit zero-centering variables

Solver to use for the PCA computation. Must be one of {‘full’, ‘jacobi’, ‘auto’, ‘covariance_eigh’}. Defaults to ‘auto’. Sparse matrices will always use 'covariance_eigh'. 'covariance_eigh'Classic eigendecomposition of the covariance matrix, suited for tall-and-skinny matrices. Works with dask, array must be CSR or dense and chunked as (N, adata.shape[1]). 'full'From cuml for dense arrays uses a eigendecomposition of the covariance matrix then discards components. 'jacobi'From cuml for dense arrays. Jacobi is much faster as it iteratively corrects, but is less accurate. 'auto'Automatically chooses the best solver based on the shape of the data matrix. Will choose 'covariance_eigh' for dense dask arrays.

Solver to use for the PCA computation. Must be one of {‘full’, ‘jacobi’, ‘auto’, ‘covariance_eigh’}. Defaults to ‘auto’. Sparse matrices will always use 'covariance_eigh'.

Classic eigendecomposition of the covariance matrix, suited for tall-and-skinny matrices. Works with dask, array must be CSR or dense and chunked as (N, adata.shape[1]).

From cuml for dense arrays uses a eigendecomposition of the covariance matrix then discards components.

From cuml for dense arrays. Jacobi is much faster as it iteratively corrects, but is less accurate.

Automatically chooses the best solver based on the shape of the data matrix. Will choose 'covariance_eigh' for dense dask arrays.

Change to use different initial states for the optimization.

Mask to use for the PCA computation. If None, all variables are used. If np.ndarray, use the provided mask. If str, use the mask stored in adata.var[mask_var].

Whether to use highly variable genes only, stored in .var['highly_variable']. By default uses them if they have been determined beforehand.

Numpy data type string to which to convert the result.

If True, perform an incremental PCA on segments of chunk_size. The incremental PCA automatically zero centers and ignores settings of random_seed and svd_solver. If False, perform a full PCA.

Number of observations to include in each chunk. Required if chunked=True was passed.

If not specified, the embedding is stored as obsm['X_pca'], the loadings as varm['PCs'], and the the parameters in uns['pca']. If specified, the embedding is stored as obsm[key_added], the loadings as varm[key_added], and the the parameters in uns[key_added].

Whether to return a copy or update adata.

adds fields to adata: .obsm['X_pca' | key_added]PCA representation of data. .varm['PCs' | key_added]The principal components containing the loadings. .uns['pca' | key_added]['variance_ratio']Ratio of explained variance. .uns['pca' | key_added]['variance']Explained variance, equivalent to the eigenvalues of the covariance matrix.

adds fields to adata:

PCA representation of data.

The principal components containing the loadings.

Ratio of explained variance.

Explained variance, equivalent to the eigenvalues of the covariance matrix.

rapids_singlecell.pp.scale

rapids_singlecell.pp.normalize_pearson_residuals

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
adata.layers[layer]
```

Example 2 (unknown):
```unknown
'covariance_eigh'
```

Example 3 (unknown):
```unknown
'covariance_eigh'
```

Example 4 (python):
```python
(N, adata.shape[1])
```

Example 5 (unknown):
```unknown
'covariance_eigh'
```

Example 6 (python):
```python
adata.var[mask_var]
```

Example 7 (unknown):
```unknown
.var['highly_variable']
```

Example 8 (unknown):
```unknown
random_seed
```

Example 9 (unknown):
```unknown
chunked=True
```

Example 10 (unknown):
```unknown
[key_added]
```

Example 11 (unknown):
```unknown
[key_added]
```

Example 12 (unknown):
```unknown
[key_added]
```

Example 13 (unknown):
```unknown
.obsm['X_pca' | key_added]
```

Example 14 (unknown):
```unknown
.varm['PCs' | key_added]
```

Example 15 (unknown):
```unknown
.uns['pca' | key_added]['variance_ratio']
```

Example 16 (unknown):
```unknown
.uns['pca' | key_added]['variance']
```

---

## Installation — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/Installation.html

**Contents:**
- Installation
- Contents
- Installation#
- Conda#
- PyPI#
- Docker#
- System requirements#

The easiest way to install rapids-singlecell is to use one of the yaml file provided in the conda folder. These yaml files install everything needed to run the example notebooks and get you started.

RAPIDS currently doesn’t support channel_priority: strict; use channel_priority: flexible instead

rapids-singlecell is also on PyPI.

The default installer doesn’t cover RAPIDS nor CuPy. Information on how to install RAPIDS & CuPy can be found here.

If you want to use RAPIDS new PyPI packages, the whole library with all dependencies can be install with:

It is important to ensure that the CUDA environment is set up correctly so that RAPIDS and CuPy can locate the necessary libraries.

If you are using python=3.12 with uv, you might need to add the --index-strategy=unsafe-best-match flag to ensure compatibility.

We also offer a Docker container for rapids-singlecell. This container includes all the necessary dependencies, making it even easier to get started with rapids-singlecell.

To use the Docker container, first, ensure that you have Docker installed on your system and that Docker supports the NVIDIA Container Toolkit. Then, you can pull our Docker image using the following command:

To run the Docker container, use the following command:

The docker containers also work with apptainer (or singularity) on an HPC system.

First pull the container and wrap it in a .sif file:

Then run the following command to execute the container:

Most computations run on the GPU. See the Memory Management page for hardware guidance, managed memory, and known limits:

Welcome to the rapids-singlecell documentation

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
conda env create -f conda/rsc_rapids_25.08.yml #default CUDA-12.9 PYTHON-3.13
# or
mamba env create -f conda/rsc_rapids_25.10.yml #default CUDA-12.9 PYTHON-3.13
```

Example 2 (unknown):
```unknown
channel_priority: strict
```

Example 3 (unknown):
```unknown
channel_priority: flexible
```

Example 4 (unknown):
```unknown
pip install rapids-singlecell
```

Example 5 (unknown):
```unknown
uv pip install 'rapids-singlecell[rapids12]' --extra-index-url=https://pypi.nvidia.com #CUDA12
uv pip install 'rapids-singlecell[rapids13]' --extra-index-url=https://pypi.nvidia.com #CUDA13
```

Example 6 (unknown):
```unknown
python=3.12
```

Example 7 (unknown):
```unknown
--index-strategy=unsafe-best-match
```

Example 8 (unknown):
```unknown
rapids-singlecell
```

Example 9 (unknown):
```unknown
rapids-singlecell
```

Example 10 (unknown):
```unknown
docker pull ghcr.io/scverse/rapids_singlecell:latest
```

Example 11 (unknown):
```unknown
docker run --rm --gpus all ghcr.io/scverse/rapids_singlecell:latest
```

Example 12 (python):
```python
apptainer pull rsc.sif ghcr.io/scverse/rapids_singlecell:latest
```

Example 13 (python):
```python
apptainer run --nv rsc.sif
```

---

## rapids_singlecell.pp.scrublet — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.scrublet.html

**Contents:**
- rapids_singlecell.pp.scrublet
- Contents
- rapids_singlecell.pp.scrublet#

Predict doublets using Scrublet.

Predict cell doublets using a nearest-neighbor classifier of observed transcriptomes and simulated doublets. Works best if the input is a raw (unnormalized) counts matrix from a single sample or a collection of similar samples from the same experiment. This function is a wrapper around functions that pre-process using rapids-singlecell and directly call functions of Scrublet(). You may also undertake your own preprocessing, simulate doublets with scrublet_simulate_doublets(), and run the core scrublet function scrublet() with adata_sim set.

The annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes. Expected to be un-normalised where adata_sim is not supplied, in which case doublets will be simulated and pre-processing applied to both objects. If adata_sim is supplied, this should be the observed transcriptomes processed consistently (filtering, transform, normalisaton, hvg) with adata_sim.

(Advanced use case) Optional annData object generated by scrublet_simulate_doublets(), with same number of vars as adata. This should have been built from adata_obs after filtering genes and cells and selecting highly-variable genes.

Optional obs column name discriminating between batches.

Number of doublets to simulate relative to the number of observed transcriptomes.

Where adata_sim not supplied, the estimated doublet rate for the experiment.

Where adata_sim not supplied, uncertainty in the expected doublet rate.

Where adata_sim not supplied, rate for sampling UMIs when creating synthetic doublets. If 1.0, each doublet is created by simply adding the UMI counts from two randomly sampled observed transcriptomes. For values less than 1, the UMI counts are added and then randomly sampled at the specified rate.

Distance metric used when finding nearest neighbors. For list of valid values, see the documentation cuml.neighbors.NearestNeighbors.

If True, normalize the data such that each gene has a variance of 1. cuml.decomposition.tsvd.TruncatedSVD will be used for dimensionality reduction, unless mean_center is True.

Whether to use log1p() to log-transform the data prior to PCA.

If True, center the data such that each gene has a mean of 0. cuml.decomposition.pca.PCA will be used for dimensionality reduction.

Number of principal components used to embed the transcriptomes prior to k-nearest-neighbor graph construction.

Does not affect the results, just here to stay consistent with scanpy.pp.scrublet().

If True, return (in .uns) the parent transcriptomes that generated the doublet neighbors of each observed transcriptome. This information can be used to infer the cell states that generated a given doublet state.

Number of neighbors used to construct the KNN graph of observed transcriptomes and simulated doublets. If None, this is automatically set to np.round(0.5 * np.sqrt(n_obs)).

Doublet score threshold for calling a transcriptome a doublet. If None, this is set automatically by looking for the minimum between the two modes of the doublet_scores_sim_ histogram. It is best practice to check the threshold visually using the doublet_scores_sim_ histogram and/or based on co-localization of predicted doublets in a 2-D embedding.

If True, log progress updates.

If True, return a copy of the input adata with Scrublet results added. Otherwise, Scrublet results are added in place.

Initial state for doublet simulation and nearest neighbors.

if copy=True it returns or else adds fields to adata. Those fields: .obs['doublet_score']Doublet scores for each observed transcriptome .obs['predicted_doublet']Boolean indicating predicted doublet status .uns['scrublet']['doublet_scores_sim']Doublet scores for each simulated doublet transcriptome .uns['scrublet']['doublet_parents']Pairs of .obs_names used to generate each simulated doublet transcriptome .uns['scrublet']['parameters']Dictionary of Scrublet parameters

if copy=True it returns or else adds fields to adata. Those fields:

Doublet scores for each observed transcriptome

Boolean indicating predicted doublet status

Doublet scores for each simulated doublet transcriptome

Pairs of .obs_names used to generate each simulated doublet transcriptome

Dictionary of Scrublet parameters

Run Scrublet’s doublet simulation separately for advanced usage.

Plot histogram of doublet scores for observed transcriptomes and simulated doublets.

rapids_singlecell.pp.harmony_integrate

rapids_singlecell.pp.scrublet_simulate_doublets

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
scrublet_simulate_doublets()
```

Example 2 (unknown):
```unknown
scrublet_simulate_doublets()
```

Example 3 (unknown):
```unknown
'chebyshev'
```

Example 4 (unknown):
```unknown
'manhattan'
```

Example 5 (unknown):
```unknown
'correlation'
```

Example 6 (unknown):
```unknown
'inner_product'
```

Example 7 (unknown):
```unknown
'euclidean'
```

Example 8 (unknown):
```unknown
'minkowski'
```

Example 9 (unknown):
```unknown
'jensenshannon'
```

Example 10 (unknown):
```unknown
'cityblock'
```

Example 11 (unknown):
```unknown
'haversine'
```

Example 12 (unknown):
```unknown
'sqeuclidean'
```

Example 13 (unknown):
```unknown
'chebyshev'
```

Example 14 (unknown):
```unknown
'cityblock'
```

Example 15 (unknown):
```unknown
'euclidean'
```

Example 16 (unknown):
```unknown
'hellinger'
```

Example 17 (unknown):
```unknown
'inner_product'
```

Example 18 (unknown):
```unknown
'manhattan'
```

Example 19 (unknown):
```unknown
'minkowski'
```

Example 20 (unknown):
```unknown
'euclidean'
```

Example 21 (unknown):
```unknown
cuml.neighbors.NearestNeighbors
```

Example 22 (unknown):
```unknown
cuml.decomposition.tsvd.TruncatedSVD
```

Example 23 (unknown):
```unknown
mean_center
```

Example 24 (unknown):
```unknown
cuml.decomposition.pca.PCA
```

Example 25 (unknown):
```unknown
scanpy.pp.scrublet()
```

Example 26 (python):
```python
np.round(0.5 * np.sqrt(n_obs))
```

Example 27 (unknown):
```unknown
doublet_scores_sim_
```

Example 28 (unknown):
```unknown
doublet_scores_sim_
```

Example 29 (unknown):
```unknown
RandomState
```

Example 30 (unknown):
```unknown
.obs['doublet_score']
```

Example 31 (unknown):
```unknown
.obs['predicted_doublet']
```

Example 32 (unknown):
```unknown
.uns['scrublet']['doublet_scores_sim']
```

Example 33 (unknown):
```unknown
.uns['scrublet']['doublet_parents']
```

Example 34 (unknown):
```unknown
.uns['scrublet']['parameters']
```

Example 35 (unknown):
```unknown
scrublet_simulate_doublets()
```

Example 36 (unknown):
```unknown
scrublet_score_distribution()
```

---

## Welcome to the rapids-singlecell documentation — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/index.html

**Contents:**
- Welcome to the rapids-singlecell documentation
- Contents
- Welcome to the rapids-singlecell documentation#
- News#

rapids-singlecell provides GPU-accelerated single-cell analysis with an AnnData-first API. It is largely compatible with Scanpy and includes selected functionality from Squidpy and decoupler. Computations use CuPy and NVIDIA RAPIDS for performance on large datasets.

GPU acceleration: Common single-cell workflows on AnnData run on the GPU.

Ecosystem compatibility: Works with Scanpy APIs; includes pieces from Squidpy and decoupler.

Simple installation: Available via Conda and PyPI.

rapids-singlecell is part of the scverse® project (website, governance) and is fiscally sponsored by NumFOCUS. If you like scverse® and want to support our mission, please consider making a tax-deductible donation to help the project pay for developer time, professional services, travel, workshops, and a variety of other needs.

New to rapids-singlecell? Check out the installation guide.

The tutorials walk you through real-world applications of rapids-singlecell.

The API reference contains a detailed description of the rapids-singelcell API.

Find a bug? Interested in improving rapids-singlecell? Checkout our GitHub for the latest developments.

01.07.25 rapids-singlecell is now an scverse® core package

12.06.25 rapids-singlecell was highlighted in an other NVIDIA technical blog post

07.08.23 rapids-singlecell is now part of scverse® ecosystem.

04.08.23 Thanks to the great team at scverse® rapids-singlecell is now automatically tested with CI

27.06.23 I’m very honored to announce that I was invited to co-author a technical blog post that demonstrates the capabilities and performance of rapids-singlecell for NVIDIA.

© Copyright 2025, Severin Dicks.

---

## rapids_singlecell.dcg.aucell — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.dcg.aucell.html

**Contents:**
- rapids_singlecell.dcg.aucell
- Contents
- rapids_singlecell.dcg.aucell#

Area Under the Curve for set enrichment within single cells (AUCell).

Given a ranked list of features per observation, AUCell calculates the AUC by measuring how early the features in the set appear in this ranking. Specifically, the enrichment score \(ES\) is:

\(i\) is the observation

\(F\) is the feature set

\({RecoveryCurve}_{i, F}(r_i)\) is the proportion of features from \(F\) recovered in the top \(r_i\)-fraction of the ranked list for observation \(i\)

This method does not perform statistical testing on \(ES\) and therefore does not return \(p_{value}\).

AnnData instance, DataFrame or tuple of [matrix, samples, features].

Dataframe in long format. Must include source and target columns, and optionally a weight column.

Minimum number of targets per source. Sources with fewer targets will be removed.

Layer key name of an anndata.AnnData instance.

Whether to use the .raw attribute of anndata.AnnData.

Whether to remove empty observations (rows) or features (columns).

For large datasets in sparse format, this parameter controls how many observations are processed at once. Increasing this value speeds up computation but uses more memory.

Whether to display progress messages and additional execution details.

Whether to pre-load the data into memory. If True, the data will be pre-loaded into memory before processing.

Whether to use GPU for adjusting p-values.

Number of features to include in the AUC calculation. If None, the top 5% of features based on their magnitude are selected.

Enrichment scores \(ES\) and, if applicable, adjusted \(p_{value}\) by Benjamini-Hochberg.

rapids_singlecell.dcg.ulm

rapids_singlecell.dcg.waggr

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata.AnnData
```

Example 2 (unknown):
```unknown
anndata.AnnData
```

Example 3 (python):
```python
import decoupler as dc

adata, net = dc.ds.toy()
rsc.dcg.aucell(adata, net, tmin=3)
```

---

## rapids_singlecell.gr.spatial_autocorr — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.gr.spatial_autocorr.html

**Contents:**
- rapids_singlecell.gr.spatial_autocorr
- Contents
- rapids_singlecell.gr.spatial_autocorr#

Calculate spatial autocorrelation for genes in an AnnData object.

This function computes spatial autocorrelation scores (Moran’s I or Geary’s C) for each gene in an AnnData object. The function also calculates p-values and corrected p-values for multiple testing.

This implementation uses single-precision (float32) for calculations, which may result in decreased accuracy for weak correlations when compared to double-precision (float64) calculations. For strongly correlated data, the difference in p-values should be minimal. However, for weakly correlated data with I or C values close to their expected values, the lack of precision may lead to larger discrepancies in p-values.

Annotated data matrix.

Key of the connectivity matrix in adata.obsp, by default “spatial_connectivities”.

Genes for which to compute the autocorrelation scores. If None, all genes or highly variable genes will be used.

Spatial autocorrelation method to use, either “moran” or “geary”, by default “moran”.

If True, row-normalize the connectivity matrix, by default True.

Number of permutations for calculating p-values, by default None.

If True, calculate two-tailed p-values, by default False.

Multiple testing correction method to use, by default “fdr_bh”.

Layer in the AnnData object to use, by default None.

If True, use the raw data in the AnnData object, by default False.

If True, use a sparse representation for the input matrix vals when it is a sparse matrix, by default True.

If True, return the results as a DataFrame instead of storing them in adata.uns, by default False.

DataFrame containing the autocorrelation scores, p-values, and corrected p-values for each gene. If copy is False, the results are stored in adata.uns and None is returned.

rapids_singlecell.gr.co_occurrence

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
spatial_autocorr()
```

Example 2 (unknown):
```unknown
'spatial_connectivities'
```

Example 3 (unknown):
```unknown
spatial_autocorr()
```

---

## rapids_singlecell.gr.spatial_autocorr — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.gr.spatial_autocorr.html

**Contents:**
- rapids_singlecell.gr.spatial_autocorr
- Contents
- rapids_singlecell.gr.spatial_autocorr#

Calculate spatial autocorrelation for genes in an AnnData object.

This function computes spatial autocorrelation scores (Moran’s I or Geary’s C) for each gene in an AnnData object. The function also calculates p-values and corrected p-values for multiple testing.

This implementation uses single-precision (float32) for calculations, which may result in decreased accuracy for weak correlations when compared to double-precision (float64) calculations. For strongly correlated data, the difference in p-values should be minimal. However, for weakly correlated data with I or C values close to their expected values, the lack of precision may lead to larger discrepancies in p-values.

Annotated data matrix.

Key of the connectivity matrix in adata.obsp, by default “spatial_connectivities”.

Genes for which to compute the autocorrelation scores. If None, all genes or highly variable genes will be used.

Spatial autocorrelation method to use, either “moran” or “geary”, by default “moran”.

If True, row-normalize the connectivity matrix, by default True.

Number of permutations for calculating p-values, by default None.

If True, calculate two-tailed p-values, by default False.

Multiple testing correction method to use, by default “fdr_bh”.

Layer in the AnnData object to use, by default None.

If True, use the raw data in the AnnData object, by default False.

If True, use a sparse representation for the input matrix vals when it is a sparse matrix, by default True.

If True, return the results as a DataFrame instead of storing them in adata.uns, by default False.

DataFrame containing the autocorrelation scores, p-values, and corrected p-values for each gene. If copy is False, the results are stored in adata.uns and None is returned.

rapids_singlecell.gr.co_occurrence

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
spatial_autocorr()
```

Example 2 (unknown):
```unknown
'spatial_connectivities'
```

Example 3 (unknown):
```unknown
spatial_autocorr()
```

---

## rapids_singlecell.dcg.aucell — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.dcg.aucell.html

**Contents:**
- rapids_singlecell.dcg.aucell
- Contents
- rapids_singlecell.dcg.aucell#

Area Under the Curve for set enrichment within single cells (AUCell).

Given a ranked list of features per observation, AUCell calculates the AUC by measuring how early the features in the set appear in this ranking. Specifically, the enrichment score \(ES\) is:

\(i\) is the observation

\(F\) is the feature set

\({RecoveryCurve}_{i, F}(r_i)\) is the proportion of features from \(F\) recovered in the top \(r_i\)-fraction of the ranked list for observation \(i\)

This method does not perform statistical testing on \(ES\) and therefore does not return \(p_{value}\).

AnnData instance, DataFrame or tuple of [matrix, samples, features].

Dataframe in long format. Must include source and target columns, and optionally a weight column.

Minimum number of targets per source. Sources with fewer targets will be removed.

Layer key name of an anndata.AnnData instance.

Whether to use the .raw attribute of anndata.AnnData.

Whether to remove empty observations (rows) or features (columns).

For large datasets in sparse format, this parameter controls how many observations are processed at once. Increasing this value speeds up computation but uses more memory.

Whether to display progress messages and additional execution details.

Whether to pre-load the data into memory. If True, the data will be pre-loaded into memory before processing.

Whether to use GPU for adjusting p-values.

Number of features to include in the AUC calculation. If None, the top 5% of features based on their magnitude are selected.

Enrichment scores \(ES\) and, if applicable, adjusted \(p_{value}\) by Benjamini-Hochberg.

rapids_singlecell.dcg.ulm

rapids_singlecell.dcg.waggr

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata.AnnData
```

Example 2 (unknown):
```unknown
anndata.AnnData
```

Example 3 (python):
```python
import decoupler as dc

adata, net = dc.ds.toy()
rsc.dcg.aucell(adata, net, tmin=3)
```

---

## rapids_singlecell.pp.regress_out — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.regress_out.html

**Contents:**
- rapids_singlecell.pp.regress_out
- Contents
- rapids_singlecell.pp.regress_out#

Use linear regression to adjust for the effects of unwanted noise and variation.

Keys for numerical observation annotation on which to regress on.

Layer to regress instead of X. If None, X is regressed.

Whether to update adata or return the corrected matrix of adata.X and adata.layers.

Number of genes that should be processed together. If 'all' all genes will be processed together if .n_obs <100000. If None each gene will be analysed separately.

Print debugging information

Returns a corrected copy or updates adata with a corrected version of the original adata.X and adata.layers['layer'], depending on inplace.

rapids_singlecell.pp.highly_variable_genes

rapids_singlecell.pp.scale

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
regress_out()
```

Example 2 (python):
```python
adata.layers
```

Example 3 (python):
```python
adata.layers['layer']
```

Example 4 (unknown):
```unknown
regress_out()
```

---

## rapids_singlecell.tl.score_genes — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.tl.score_genes.html

**Contents:**
- rapids_singlecell.tl.score_genes
- Contents
- rapids_singlecell.tl.score_genes#

The score is the average expression of a set of genes subtracted with the average expression of a reference set of genes. The reference set is randomly sampled from the gene_pool for each binned expression value.

The annotated data matrix.

The list of gene names used for score calculation.

Allow the algorithm to use the control genes as reference. Will be changed to False in scanpy 2.0.

Number of reference genes to be sampled from each bin. If len(gene_list) is not too low, you can set ctrl_size=len(gene_list).

Genes for sampling the reference set. Default is all genes.

Number of expression level bins for sampling.

Name of the field to be added in .obs.

The random seed for sampling.

Copy adata or modify it inplace.

Whether to use raw attribute of adata. Defaults to True if .raw is present.

Key from adata.layers whose value will be used to perform tests on.

Returns None if copy=False, else returns an AnnData object. Sets the following field: adata.obs[score_name]numpy.ndarray (dtype float)Scores of each cell.

Returns None if copy=False, else returns an AnnData object. Sets the following field:

rapids_singlecell.tl.kmeans

rapids_singlecell.tl.score_genes_cell_cycle

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
score_genes()
```

Example 2 (unknown):
```unknown
len(gene_list)
```

Example 3 (unknown):
```unknown
ctrl_size=len(gene_list)
```

Example 4 (python):
```python
adata.layers
```

Example 5 (python):
```python
adata.obs[score_name]
```

Example 6 (unknown):
```unknown
numpy.ndarray
```

Example 7 (unknown):
```unknown
score_genes()
```

---

## Ligrec Benchmark — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_notebooks_ligrec_benchmark.html

**Contents:**
- Ligrec Benchmark
- Contents
- Ligrec Benchmark#
- Load and Prepare Data#
- Ligrec Benchmark#

Author: Severin Dicks Copyright: scverse

This notebook benchmarks gr.ligrec for squidpy and rapids-singlecell.

To run this notebook please make sure you have a working rapids environment with all nessaray dependencies. Run the data_downloader notebook first to create the AnnData object we are working with. In this example workflow we’ll be looking at a dataset of ca. 90000 cells from Quin et al., Cell Research 2020.

We load the sparse count matrix from an h5ad file using Scanpy. The sparse count matrix will then be placed on the GPU and run basic preprocessing for rsc.gr.ligrec

First we download the interactions so that both function get evaluated in the same way

Next, we execute the function using both the rapids-singlecell and squidpy versions for comparison

1 Million Brain Cells

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import scanpy as sc
import squidpy as sq
import cupy as cp
import rapids_singlecell as rsc

import warnings

warnings.filterwarnings("ignore")
```

Example 2 (python):
```python
import rmm
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(
    managed_memory=False,  # Allows oversubscription
    pool_allocator=False,  # default is False
    devices=0,  # GPU device IDs to register. By default registers only GPU 0.
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 3 (python):
```python
rsc.gr.ligrec
```

Example 4 (python):
```python
%%time
adata = sc.read("h5/adata.raw.h5ad")
```

Example 5 (unknown):
```unknown
CPU times: user 2.09 s, sys: 147 ms, total: 2.23 s
Wall time: 2.23 s
```

Example 6 (python):
```python
rsc.get.anndata_to_GPU(adata)
```

Example 7 (unknown):
```unknown
(93575, 33694)
```

Example 8 (python):
```python
%%time
rsc.pp.flag_gene_family(adata, gene_family_name="MT", gene_family_prefix="MT-")
```

Example 9 (unknown):
```unknown
CPU times: user 4.78 ms, sys: 0 ns, total: 4.78 ms
Wall time: 4.77 ms
```

Example 10 (python):
```python
%%time
rsc.pp.calculate_qc_metrics(adata, qc_vars=["MT"])
```

Example 11 (unknown):
```unknown
CPU times: user 82.6 ms, sys: 0 ns, total: 82.6 ms
Wall time: 82.2 ms
```

Example 12 (python):
```python
%%time
adata = adata[adata.obs["n_genes_by_counts"] < 5000]
adata.shape
```

Example 13 (unknown):
```unknown
CPU times: user 107 ms, sys: 24.2 ms, total: 131 ms
Wall time: 130 ms
```

Example 14 (unknown):
```unknown
(92666, 33694)
```

Example 15 (python):
```python
%%time
adata = adata[adata.obs["pct_counts_MT"] < 20]
adata.shape
```

Example 16 (unknown):
```unknown
CPU times: user 9.85 ms, sys: 15.3 ms, total: 25.1 ms
Wall time: 24.7 ms
```

Example 17 (unknown):
```unknown
(91180, 33694)
```

Example 18 (python):
```python
%%time
rsc.pp.filter_genes(adata, min_cells=3)
```

Example 19 (unknown):
```unknown
filtered out 8034 genes based on n_cells_by_counts
CPU times: user 64.7 ms, sys: 32.2 ms, total: 96.9 ms
Wall time: 96.4 ms
```

Example 20 (python):
```python
%%time
rsc.pp.normalize_total(adata, target_sum=1e4)
```

Example 21 (unknown):
```unknown
CPU times: user 1.03 ms, sys: 319 µs, total: 1.35 ms
Wall time: 863 µs
```

Example 22 (python):
```python
%%time
rsc.pp.log1p(adata)
```

Example 23 (unknown):
```unknown
CPU times: user 0 ns, sys: 7 ms, total: 7 ms
Wall time: 6.58 ms
```

Example 24 (python):
```python
%%time
rsc.get.anndata_to_CPU(adata)
adata.raw = adata
```

Example 25 (unknown):
```unknown
CPU times: user 121 ms, sys: 36.2 ms, total: 157 ms
Wall time: 156 ms
```

Example 26 (unknown):
```unknown
AnnData object with n_obs × n_vars = 91180 × 25660
    obs: 'nGene', 'nUMI', 'CellFromTumor', 'PatientNumber', 'TumorType', 'TumorSite', 'CellType', 'n_genes_by_counts', 'total_counts', 'log1p_n_genes_by_counts', 'log1p_total_counts', 'total_counts_MT', 'pct_counts_MT', 'log1p_total_counts_MT'
    var: 'gene_ids', 'MT', 'n_cells_by_counts', 'total_counts', 'mean_counts', 'pct_dropout_by_counts', 'log1p_total_counts', 'log1p_mean_counts'
    uns: 'log1p'
```

Example 27 (python):
```python
interactions = rsc.squidpy_gpu._ligrec._get_interactions()
```

Example 28 (python):
```python
%%time
res_rsc = rsc.gr.ligrec(
    adata,
    n_perms=1000,
    interactions=interactions,
    cluster_key="CellType",
    copy=True,
    use_raw=True,
)
```

Example 29 (unknown):
```unknown
CPU times: user 3.45 s, sys: 316 ms, total: 3.77 s
Wall time: 3.77 s
```

Example 30 (unknown):
```unknown
res_rsc["means"].iloc[:10, :10]
```

Example 31 (unknown):
```unknown
res_rsc["pvalues"].iloc[:10, :10]
```

Example 32 (python):
```python
%%time
res_sq = sq.gr.ligrec(
    adata,
    n_perms=1000,
    interactions=interactions,
    cluster_key="CellType",
    copy=True,
    use_raw=True,
    n_jobs=32,
)
```

Example 33 (unknown):
```unknown
CPU times: user 20.4 s, sys: 2.02 s, total: 22.5 s
Wall time: 52.3 s
```

Example 34 (unknown):
```unknown
res_sq["means"].iloc[:10, :10]
```

Example 35 (unknown):
```unknown
res_sq["pvalues"].iloc[:10, :10]
```

---

## rapids_singlecell.tl.diffmap — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.tl.diffmap.html

**Contents:**
- rapids_singlecell.tl.diffmap
- Contents
- rapids_singlecell.tl.diffmap#

Diffusion maps has been proposed for visualizing single-cell data.

This is a reimplementation of scanpys function.

The width (“sigma”) of the connectivity kernel is implicitly determined by the number of neighbors used to compute the single-cell graph in scanpy.pp.neighbors() or neighbors().

Annotated data matrix.

The number of dimensions of the representation.

If not specified, diffmap looks at .obsp['connectivities'] for neighbors connectivities If specified, diffmap looks at .obsp['neighbors_key_ connectivities'] for neighbors connectivities

Leave as is for the same behavior as sc.tl.diffmap

Leave as is for the same behavior as sc.tl.diffmap

updates adata with the following fields. X_diffmapnumpy.ndarray (adata.obsm)Diffusion map representation of data, which is the right eigen basis of the transition matrix with eigenvectors as columns. diffmap_evalsnumpy.ndarray (adata.uns)Array of size (number of eigen vectors). Eigenvalues of transition matrix.

updates adata with the following fields.

Diffusion map representation of data, which is the right eigen basis of the transition matrix with eigenvectors as columns.

Array of size (number of eigen vectors). Eigenvalues of transition matrix.

rapids_singlecell.tl.tsne

rapids_singlecell.tl.draw_graph

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
scanpy.pp.neighbors()
```

Example 2 (unknown):
```unknown
neighbors()
```

Example 3 (unknown):
```unknown
.obsp['connectivities']
```

Example 4 (unknown):
```unknown
.obsp['neighbors_key_ connectivities']
```

Example 5 (unknown):
```unknown
numpy.ndarray
```

Example 6 (unknown):
```unknown
diffmap_evals
```

Example 7 (unknown):
```unknown
numpy.ndarray
```

---

## rapids_singlecell.get.anndata_to_GPU — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.get.anndata_to_GPU.html

**Contents:**
- rapids_singlecell.get.anndata_to_GPU
- Contents
- rapids_singlecell.get.anndata_to_GPU#

Transfers matrices and arrays to the GPU

Layer to use as input instead of X. If None, X is used.

If True, move all supported arrays and matrices on the GPU

Whether to return a copy or update adata.

Updates adata inplace or returns an updated copy

rapids_singlecell.get.aggregate

rapids_singlecell.get.anndata_to_CPU

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata_to_GPU()
```

Example 2 (unknown):
```unknown
anndata_to_GPU()
```

---

## rapids_singlecell.pp.filter_cells — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.filter_cells.html

**Contents:**
- rapids_singlecell.pp.filter_cells
- Contents
- rapids_singlecell.pp.filter_cells#

Filter cell outliers based on counts and numbers of genes expressed.

For instance, only keep cells with at least min_counts counts or min_genes genes expressed. This is to filter measurement outliers, i.e. “unreliable” observations.

Only provide one of the optional parameters min_counts, min_genes, max_counts, max_genes per call.

The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

Minimum number of counts required for a cell to pass filtering.

Minimum number of genes expressed required for a cell to pass filtering.

Maximum number of counts required for a cell to pass filtering.

Maximum number of genes expressed required for a cell to pass filtering.

Perform computation inplace or return result.

Print number of discarded cells

tuple[ndarray, ndarray] | None

Depending on inplace, returns the following arrays or directly subsets and annotates the data matrix: cells_subsetndarrayBoolean index mask that does filtering. True means that the cell is kept. False means the cell is removed. number_per_cellndarrayDepending on what was thresholded (counts or genes), the array stores n_counts or n_cells per gene.

Depending on inplace, returns the following arrays or directly subsets and annotates the data matrix:

Boolean index mask that does filtering. True means that the cell is kept. False means the cell is removed.

Depending on what was thresholded (counts or genes), the array stores n_counts or n_cells per gene.

rapids_singlecell.pp.calculate_qc_metrics

rapids_singlecell.pp.filter_genes

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
filter_cells()
```

Example 2 (python):
```python
>>> import scanpy as sc
>>> adata = sc.datasets.krumsiek11()
UserWarning: Observation names are not unique. To make them unique, call `.obs_names_make_unique`.
    utils.warn_names_duplicates("obs")
>>> adata.obs_names_make_unique()
>>> adata.n_obs
640
>>> adata.var_names.tolist()  
['Gata2', 'Gata1', 'Fog1', 'EKLF', 'Fli1', 'SCL',
 'Cebpa', 'Pu.1', 'cJun', 'EgrNab', 'Gfi1']
>>> # add some true zeros
>>> adata.X[adata.X < 0.3] = 0
>>> # simply compute the number of genes per cell
>>> sc.pp.filter_cells(adata, min_genes=0)
>>> adata.n_obs
640
>>> int(adata.obs['n_genes'].min())
1
>>> # filter manually
>>> adata_copy = adata[adata.obs['n_genes'] >= 3]
>>> adata_copy.n_obs
554
>>> int(adata_copy.obs['n_genes'].min())
3
>>> # actually do some filtering
>>> sc.pp.filter_cells(adata, min_genes=3)
>>> adata.n_obs
554
>>> int(adata.obs['n_genes'].min())
3
```

Example 3 (unknown):
```unknown
filter_cells()
```

---

## rapids_singlecell.tl.louvain — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.tl.louvain.html

**Contents:**
- rapids_singlecell.tl.louvain
- Contents
- rapids_singlecell.tl.louvain#

Performs Louvain clustering using cuGraph, which implements the method described in:

Blondel, V.D., Guillaume, J.-L., Lambiotte, R., & Lefebvre, E. (2008). Fast unfolding of community hierarchies in large networks, J. Stat. Mech., P10008. DOI: 10.1088/1742-5468/2008/10/P10008

A parameter value controlling the coarseness of the clustering (called gamma in the modularity formula). Higher values lead to more clusters.

Restrict the clustering to the categories within the key for sample annotation, tuple needs to contain (obs_key, list_of_categories).

adata.obs key under which to add the cluster labels.

Sparse adjacency matrix of the graph, defaults to neighbors connectivities.

This controls the maximum number of levels/iterations of the Louvain algorithm. When specified the algorithm will terminate after no more than the specified number of iterations. No error occurs when the algorithm terminates early in this manner. Capped at 500 to prevent excessive runtime.

Modularity gain threshold for each level/iteration. If the gain of modularity between two levels of the algorithm is less than the given threshold then the algorithm stops and returns the resulting communities. Defaults to 1e-7.

If True, edge weights from the graph are used in the computation (placing more emphasis on stronger edges).

If not specified, louvain looks at .obsp['connectivities'] for neighbors connectivities. If specified, louvain looks at .obsp[.uns[neighbors_key]['connectivities_key']] for neighbors connectivities.

Use .obsp[obsp] as adjacency. You can’t specify both obsp and neighbors_key at the same time.

Data type to use for the adjacency matrix.

Whether to copy adata or modify it in place.

rapids_singlecell.tl.embedding_density

rapids_singlecell.tl.leiden

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
(obs_key, list_of_categories)
```

Example 2 (unknown):
```unknown
.obsp['connectivities']
```

Example 3 (unknown):
```unknown
.obsp[.uns[neighbors_key]['connectivities_key']]
```

Example 4 (unknown):
```unknown
.obsp[obsp]
```

Example 5 (unknown):
```unknown
neighbors_key
```

Example 6 (python):
```python
<class 'numpy.float32'>
```

---

## rapids_singlecell.pp.flag_gene_family — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.flag_gene_family.html

**Contents:**
- rapids_singlecell.pp.flag_gene_family
- Contents
- rapids_singlecell.pp.flag_gene_family#

Flags a gene or gene_family in .var with boolean. (e.g all mitochondrial genes). Please only choose gene_family prefix or gene_list

name of columns in .var where you want to store informationa as a boolean

prefix of the gene family (eg. mt- for all mitochondrial genes in mice)

list of genes to flag in .var

adds the boolean column in .var

rapids_singlecell.pp.normalize_pearson_residuals

rapids_singlecell.pp.filter_highly_variable

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
flag_gene_family()
```

Example 2 (unknown):
```unknown
flag_gene_family()
```

---

## rapids_singlecell.get.aggregate — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.get.aggregate.html

**Contents:**
- rapids_singlecell.get.aggregate
- Contents
- rapids_singlecell.get.aggregate#

Aggregate data matrix based on some categorical grouping.

This function is useful for pseudobulking as well as plotting.

Aggregation to perform is specified by func, which can be a single metric or a list of metrics. Each metric is computed over the group and results in a new layer in the output AnnData object.

If none of layer, obsm, or varm are passed in, X will be used for aggregation data. If func only has length 1 or is just an AggType, then aggregation data is written to X. Otherwise, it is written to layers or xxxm as appropriate for the dimensions of the aggregation data.

AnnData to be aggregated.

Key of the column to be grouped-by.

Axis on which to find group by column.

Boolean mask (or key to column containing mask) to apply along the axis.

Degrees of freedom for variance. Defaults to 1.

If not None, key for aggregation data.

If not None, key for aggregation data.

If not None, key for aggregation data.

Whether to return a sparse matrix. Only works for sparse input data.

Calculating mean expression and number of nonzero entries per cluster:

We can group over multiple columns:

Note that this filters out any combination of groups that wasn’t present in the original data.

Get object from AnnData: get

rapids_singlecell.get.anndata_to_GPU

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
aggregate()
```

Example 2 (unknown):
```unknown
'count_nonzero'
```

Example 3 (unknown):
```unknown
'count_nonzero'
```

Example 4 (python):
```python
>>> import scanpy as sc, pandas as pd
>>> import rapids_singlecell as rsc
>>> pbmc = sc.datasets.pbmc3k_processed().raw.to_adata()
>>> rsc.get.anndata_to_GPU(pbmc)
>>> pbmc.shape
(2638, 13714)
>>> aggregated = rsc.get.aggregate(pbmc, by="louvain", func=["mean", "count_nonzero"])
>>> aggregated
AnnData object with n_obs × n_vars = 8 × 13714
    obs: 'louvain'
    var: 'n_cells'
    layers: 'mean', 'count_nonzero'
```

Example 5 (python):
```python
>>> pbmc.obs["percent_mito_binned"] = pd.cut(pbmc.obs["percent_mito"], bins=5)
>>> rsc.get.aggregate(pbmc, by=["louvain", "percent_mito_binned"], func=["mean", "count_nonzero"])
AnnData object with n_obs × n_vars = 40 × 13714
    obs: 'louvain', 'percent_mito_binned'
    var: 'n_cells'
    layers: 'mean', 'count_nonzero'
```

Example 6 (unknown):
```unknown
aggregate()
```

---

## Multi-GPU Showcase with persist — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_notebooks_06-multi_gpu_show.html

**Contents:**
- Multi-GPU Showcase with persist
- Contents
- Multi-GPU Showcase with persist#
- Overview#
  - Key Advantages of Multi-GPU Computation#
  - Combining Multi-GPU with Out-of-Core Processing#
- Initializing a Multi-GPU Dask Cluster for RAPIDS#
  - Setting Up Memory Management with RMM#
  - Launching a Multi-GPU Dask Cluster#
  - Client
  - Cluster Info
  - LocalCUDACluster
  - Scheduler Info
  - Scheduler
  - Workers
    - Worker: 0
    - Worker: 1
    - Worker: 2
    - Worker: 3
    - Worker: 4
    - Worker: 5
    - Worker: 6
    - Worker: 7
- Loading Large Datasets into AnnData with Dask#
- Transferring AnnData to GPU and Persisting Data#
- Quality Control (QC) Metrics Calculation#
- Filtering Cells and Genes Without Additional Computation#
- Persisting and Optimizing Chunk Sizes After QC and Subsetting#
- Log Normalization (Fully Lazy Execution)#
- Storing the Processed Data in Memory#
- Selecting Highly Variable Genes#
- Rechunking the Expression Matrix for Multi-GPU Execution#
- Scaling Gene Expression (Requires Synchronization)#
- Principal Component Analysis (PCA) on GPU#

Author: Severin Dicks Copyright: scverse

In this notebook, we showcase the multi-GPU computation capabilities of rapids-singlecell using Dask, enabling the analysis of 11 million cells at unprecedented speed.

This notebook is run on a DGX system with 8 NVIDIA H100 GPUs, demonstrating how Dask can efficiently distribute computations across multiple GPUs.

By leveraging Dask and RAPIDS, we can:

Process massive single-cell datasets without exceeding memory limits.

Fully utilize all available GPUs, scaling performance across multiple devices.

Enable chunk-based execution, efficiently managing memory by loading only necessary data.

Multi-GPU processing and out-of-core execution can be combined to analyze even larger datasets that exceed GPU memory.

However, in this notebook, we focus purely on multi-GPU scaling without out-of-core execution.

This approach significantly accelerates large-scale single-cell analysis, making it feasible on high-performance hardware like DGX systems, while also being adaptable to multi-GPU workstations.

To fully utilize all 8 NVIDIA H100 GPUs on the DGX system, we initialize a multi-GPU Dask cluster and configure RAPIDS Memory Manager (RMM) for efficient memory handling across GPUs.

RAPIDS RMM (RAPIDS Memory Manager) helps optimize GPU memory usage by enabling managed memory, which improves memory efficiency when working with large-scale datasets.

We create a Dask CUDA cluster that utilizes all 8 GPUs for preprocessing and analysis.

rmm.reinitialize(managed_memory=True) → Enables unified memory management, allowing GPUs to handle memory allocation more dynamically.

cp.cuda.set_allocator(rmm_cupy_allocator) → Sets CuPy to use the RAPIDS memory allocator.

LocalCUDACluster(CUDA_VISIBLE_DEVICES=preprocessing_gpus)→ Launches a Dask cluster across all available GPUs.

client.run(set_mem) → Configures memory management on all worker nodes.

Client-1bf3fd3c-f2a6-11ef-bf2a-4a4018f16a38

Scheduler-3368ef1f-ea8b-4be5-9df6-dadffc3b36cd

To efficiently handle large-scale single-cell datasets, we load data directly from an HDF5 (h5) or Zarr file into an AnnData object using Dask arrays. This enables lazy loading, allowing data to be processed in chunks without exceeding memory limits.

We achieve this using read_elem_as_dask, which loads the expression matrix (X) as a Dask array

To leverage multi-GPU acceleration, we transfer the AnnData object to GPU memory and persist its Dask-backed expression matrix for efficient computation.

Step-by-Step Breakdown:

Move AnnData to GPU → rsc.get.anndata_to_GPU(adata)

Transfers all numerical data (.X) to GPU memory.

Persist the Expression Matrix → adata.X = adata.X.persist()

Keeps adata.X in memory across Dask workers, avoiding redundant recomputation.

Optimize Chunking → adata.X.compute_chunk_sizes()

Computes the exact chunk sizes for optimal Dask scheduling and memory usage.

Before proceeding with further analysis, we compute quality control (QC) metrics to assess dataset quality and filter out low-quality cells or genes.

We use rsc.pp.calculate_qc_metrics() to calculate key QC metrics

Although we are working with Dask-backed AnnData, this operation requires a synchronization step. This means that Dask computations must be evaluated immediately, so the process is not completely lazy like other out-of-core operations.

Instead of using sc.pp.filter_cells and sc.pp.filter_genes, we apply filtering directly using boolean indexing to avoid extra computation.

Why Use Direct Indexing Instead of Built-in Functions?

More Efficient with Dask → Avoids triggering additional computations.

Preserves Lazy Execution → Filtering is applied without forcing full dataset evaluation.

Copy is preferred → Using .copy() prevents views. Views slow down computations with Dask-backed AnnData.

After performing quality control (QC) and subsetting the dataset, we persist the Dask-backed expression matrix and optimize its chunk sizes for efficient multi-GPU execution. Persisting after filtering ensures that only high-quality, relevant data remains in memory.

Next, we apply log normalization to scale gene expression values. This step ensures that differences in sequencing depth across cells do not dominate downstream analysis.

After Log Normalization, we persist the updated expression matrix to store the new results in memory for efficient access.

To focus on the most informative features, we identify highly variable genes (HVGs) using the Cell Ranger method and subset the dataset accordingly.

Copy is preferred → Using .copy() prevents views. Views slow down computations with Dask-backed AnnData.

To optimize performance across 8 GPUs, we rechunk the expression matrix (adata.X) so that each GPU processes an equal portion of the dataset.

To standardize gene expression values, we apply feature scaling, We also persist the results to ensure fast accessibility

To reduce dimensionality while preserving meaningful variation, we perform Principal Component Analysis (PCA) using GPU acceleration.

Finalizing the Transformation with .compute() * After computing the principal components, the data remains lazy (Dask CuPy array). * Calling .compute() on adata.obsm["X_pca"] performs the final transformation, projecting the data onto the computed PCs and materializing the result as a fully computed CuPy array.

Out-of-Core Single-Cell Analysis with RAPIDS-SingleCell & Dask

1 Million Brain Cells

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import dask
import time


from dask_cuda import LocalCUDACluster
from dask.distributed import Client
```

Example 2 (unknown):
```unknown
rmm.reinitialize(managed_memory=True)
```

Example 3 (unknown):
```unknown
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 4 (unknown):
```unknown
LocalCUDACluster(CUDA_VISIBLE_DEVICES=preprocessing_gpus)
```

Example 5 (unknown):
```unknown
client.run(set_mem)
```

Example 6 (python):
```python
%%time
import rmm
import cupy as cp

from rmm.allocators.cupy import rmm_cupy_allocator

def set_mem():
    rmm.reinitialize(managed_memory=True)
    cp.cuda.set_allocator(rmm_cupy_allocator)

preprocessing_gpus="0,1,2,3,4,5,6,7"
cluster = LocalCUDACluster(CUDA_VISIBLE_DEVICES=preprocessing_gpus)

client = Client(cluster)

client.run(set_mem)

client
```

Example 7 (unknown):
```unknown
CPU times: user 857 ms, sys: 486 ms, total: 1.34 s
Wall time: 33.1 s
```

Example 8 (python):
```python
import rapids_singlecell as rsc
import anndata as ad
```

Example 9 (unknown):
```unknown
read_elem_as_dask
```

Example 10 (python):
```python
from packaging.version import parse as parse_version

if parse_version(ad.__version__) < parse_version("0.12.0rc1"):
    from anndata.experimental import read_elem_as_dask as read_dask
else:
    from anndata.experimental import read_elem_lazy as read_dask

import zarr

SPARSE_CHUNK_SIZE = 20_000
data_pth = "zarr/cell_atlas.zarr" #11Million Cells
#data_pth = "zarr/nvidia_1.3M.zarr" #1.3Million Cells

f = zarr.open(data_pth)
X = f["X"]
shape = X.attrs["shape"]
adata = ad.AnnData(
    X = read_dask(X, (SPARSE_CHUNK_SIZE, shape[1])),
    obs = ad.io.read_elem(f["obs"]),
    var = ad.io.read_elem(f["var"])
)
```

Example 11 (python):
```python
rsc.get.anndata_to_GPU(adata)
```

Example 12 (python):
```python
adata.X = adata.X.persist()
```

Example 13 (python):
```python
adata.X.compute_chunk_sizes()
```

Example 14 (python):
```python
%%time
rsc.get.anndata_to_GPU(adata)
adata.X = adata.X.persist()
adata.X.compute_chunk_sizes()
```

Example 15 (unknown):
```unknown
CPU times: user 6.85 s, sys: 3.28 s, total: 10.1 s
Wall time: 1min 23s
```

Example 16 (python):
```python
rsc.pp.calculate_qc_metrics()
```

Example 17 (python):
```python
%%time
rsc.pp.calculate_qc_metrics(adata)
```

Example 18 (unknown):
```unknown
CPU times: user 2.93 s, sys: 562 ms, total: 3.49 s
Wall time: 18.1 s
```

Example 19 (python):
```python
sc.pp.filter_cells
```

Example 20 (python):
```python
sc.pp.filter_genes
```

Example 21 (python):
```python
%%time
adata = adata[(adata.obs["n_genes_by_counts"]<=10000) 
            & (adata.obs["n_genes_by_counts"]>=200)].copy()
adata = adata[:,adata.var["n_cells_by_counts"]>=10].copy()
```

Example 22 (unknown):
```unknown
CPU times: user 20.4 s, sys: 3.58 s, total: 23.9 s
Wall time: 23.1 s
```

Example 23 (python):
```python
%%time
adata.X = adata.X.persist()
adata.X.compute_chunk_sizes()
```

Example 24 (unknown):
```unknown
CPU times: user 9.6 s, sys: 3.18 s, total: 12.8 s
Wall time: 1min 27s
```

Example 25 (python):
```python
%%time
rsc.pp.normalize_total(adata,target_sum = 10000)
rsc.pp.log1p(adata)
```

Example 26 (unknown):
```unknown
CPU times: user 7.11 ms, sys: 328 μs, total: 7.44 ms
Wall time: 5.67 ms
```

Example 27 (python):
```python
adata.X = adata.X.persist()
adata.X.compute_chunk_sizes()
```

Example 28 (python):
```python
%%time
rsc.pp.highly_variable_genes(adata,n_top_genes=5000, flavor="cell_ranger")
adata = adata[:,adata.var.highly_variable].copy()
```

Example 29 (unknown):
```unknown
CPU times: user 32.9 s, sys: 15.6 ms, total: 32.9 s
Wall time: 32.4 s
```

Example 30 (python):
```python
n_rows = adata.shape[0]
n_cols = adata.shape[1]
rows_per_worker = (n_rows+8-1)//8
adata.X = adata.X.rechunk((rows_per_worker, n_cols)).persist()

adata.X.compute_chunk_sizes()
```

Example 31 (python):
```python
%%time
rsc.pp.scale(adata, zero_center= False)
adata.X = adata.X.persist()
adata.X.compute_chunk_sizes()
```

Example 32 (unknown):
```unknown
CPU times: user 241 ms, sys: 207 ms, total: 448 ms
Wall time: 3.27 s
```

Example 33 (python):
```python
adata.obsm["X_pca"]
```

Example 34 (python):
```python
%%time
rsc.pp.pca(adata, n_comps = 100,mask_var=None)
adata.obsm["X_pca"]=adata.obsm["X_pca"].persist()
adata.obsm["X_pca"].compute_chunk_sizes()
```

Example 35 (unknown):
```unknown
CPU times: user 711 ms, sys: 302 ms, total: 1.01 s
Wall time: 6.76 s
```

---

## Index — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/genindex.html

**Contents:**
- Index
- A
- B
- C
- D
- E
- F
- H
- K
- L
- M
- N
- P
- R
- S
- T
- U
- W
- X
- Z

© Copyright 2025, Severin Dicks.

---

## rapids_singlecell.tl.mde — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.tl.mde.html

**Contents:**
- rapids_singlecell.tl.mde
- Contents
- rapids_singlecell.tl.mde#

Util to run pymde.preserve_neighbors() for visualization of single cell embeddings.

Annotated data matrix.

Whether to run on cpu or gpu (“cuda”). If None, tries to run on gpu if available.

use this many neighbors

use this obsm keys (defaults to X_pca)

Keyword args to pymde.preserve_neighbors()

Updates adata with the following fields. X_mdenp.ndarray (adata.obs, dtype float)X_mde coordinates of data.

Updates adata with the following fields.

X_mde coordinates of data.

This function is adapted from scvi-tools. The appropriateness of use of visualization of high-dimensional spaces in single- cell omics remains an open research questions. See: Chari, Tara, Joeyta Banerjee, and Lior Pachter. “The specious art of single-cell genomics.” bioRxiv (2021). If you use this function in your research, please cite: Agrawal, Akshay, Alnur Ali, and Stephen Boyd. “Minimum-distortion embedding.” arXiv preprint arXiv:2103.02559 (2021).

rapids_singlecell.tl.draw_graph

rapids_singlecell.tl.embedding_density

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
pymde.preserve_neighbors()
```

Example 2 (unknown):
```unknown
pymde.preserve_neighbors()
```

---

## rapids_singlecell.dcg.ulm — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.dcg.ulm.html

**Contents:**
- rapids_singlecell.dcg.ulm
- Contents
- rapids_singlecell.dcg.ulm#

Univariate Linear Model (ULM).

This approach uses the molecular features from one observation as the population of samples and it fits a linear model with a single covariate, which is the feature weights of a set \(F\).

\(y_i\) is the observed feature statistic (e.g. gene expression, \(log_{2}FC\), etc.) for feature \(i\)

\(x_i\) is the weight of feature \(i\) in feature set \(F\). For unweighted sets, membership in the set is indicated by 1, and non-membership by 0.

\(\beta_0\) is the intercept

\(\beta_1\) is the slope coefficient

\(\varepsilon\) is the error term for feature \(i\)

The enrichment score \(ES\) is then calculated as the t-value of the slope coefficient.

\(t_{\beta_1}\) is the t-value of the slope

\(\mathrm{SE}(\hat{\beta}_1)\) is the standard error of the slope

Next, \(p_{value}\) are obtained by evaluating the two-sided survival function (\(sf\)) of the Student’s t-distribution.

Finally, the obtained \(p_{value}\) are adjusted by Benjamini-Hochberg correction.

AnnData instance, DataFrame or tuple of [matrix, samples, features].

Dataframe in long format. Must include source and target columns, and optionally a weight column.

Minimum number of targets per source. Sources with fewer targets will be removed.

Layer key name of an anndata.AnnData instance.

Whether to use the .raw attribute of anndata.AnnData.

Whether to remove empty observations (rows) or features (columns).

For large datasets in sparse format, this parameter controls how many observations are processed at once. Increasing this value speeds up computation but uses more memory.

Whether to display progress messages and additional execution details.

Whether to pre-load the data into memory. If True, the data will be pre-loaded into memory before processing.

Whether to use GPU for adjusting p-values.

Whether to return the t-value (tval=True) the coefficient of the fitted model (tval=False).

Enrichment scores \(ES\) and, if applicable, adjusted \(p_{value}\) by Benjamini-Hochberg.

rapids_singlecell.dcg.mlm

rapids_singlecell.dcg.aucell

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata.AnnData
```

Example 2 (unknown):
```unknown
anndata.AnnData
```

Example 3 (python):
```python
import decoupler as dc

adata, net = dc.ds.toy()
rsc.dcg.ulm(adata, net, tmin=3)
```

---

## Get object from AnnData: get — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/get.html

**Contents:**
- Get object from AnnData: get
- Get object from AnnData: get#

These functions offer convineant ways to move arrays and matrices from and to the GPU.

get.aggregate(adata, by, func, *[, axis, ...])

Aggregate data matrix based on some categorical grouping.

get.anndata_to_GPU(adata[, layer, ...])

Transfers matrices and arrays to the GPU

get.anndata_to_CPU(adata[, layer, ...])

Transfers matrices and arrays from the GPU

get.X_to_GPU(X[, warning])

Transfers matrices and arrays to the GPU

Transfers matrices and arrays from the GPU

rapids_singlecell.dcg.zscore

rapids_singlecell.get.aggregate

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
get.aggregate
```

Example 2 (unknown):
```unknown
get.anndata_to_GPU
```

Example 3 (unknown):
```unknown
get.anndata_to_CPU
```

Example 4 (unknown):
```unknown
get.X_to_GPU
```

Example 5 (unknown):
```unknown
get.X_to_CPU
```

---

## rapids_singlecell.get.X_to_GPU — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.get.X_to_GPU.html

**Contents:**
- rapids_singlecell.get.X_to_GPU
- Contents
- rapids_singlecell.get.X_to_GPU#

Transfers matrices and arrays to the GPU

Matrix or array to transfer to the GPU

Warning message to display if the input is not supported

Union[ndarray, csr_matrix, csc_matrix, Array]

rapids_singlecell.get.anndata_to_CPU

rapids_singlecell.get.X_to_CPU

© Copyright 2025, Severin Dicks.

---

## rapids_singlecell.gr.co_occurrence — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.gr.co_occurrence.html

**Contents:**
- rapids_singlecell.gr.co_occurrence
- Contents
- rapids_singlecell.gr.co_occurrence#

Compute co-occurrence probability of clusters.

Annotated data object.

Key for the cluster labels.

Key for the spatial coordinates.

Distances interval at which co-occurrence is computed. If int, uniformly spaced interval of the given size will be used.

If True, return the co-occurrence probability and the distance thresholds intervals.

tuple[np.ndarray, np.ndarray] | None

If copy = True, returns the co-occurrence probability and the distance thresholds intervals. Otherwise, modifies the adata with the following keys: anndata.AnnData.uns ['{cluster_key}_co_occurrence']['occ'] - the co-occurrence probabilities across interval thresholds. - anndata.AnnData.uns ['{cluster_key}_co_occurrence']['interval'] - the distance thresholds computed at interval.

If copy = True, returns the co-occurrence probability and the distance thresholds intervals.

Otherwise, modifies the adata with the following keys:

anndata.AnnData.uns ['{cluster_key}_co_occurrence']['occ'] - the co-occurrence probabilities

across interval thresholds. - anndata.AnnData.uns ['{cluster_key}_co_occurrence']['interval'] - the distance thresholds computed at interval.

rapids_singlecell.gr.spatial_autocorr

rapids_singlecell.gr.ligrec

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
co_occurrence()
```

Example 2 (unknown):
```unknown
copy = True
```

Example 3 (unknown):
```unknown
anndata.AnnData.uns
```

Example 4 (unknown):
```unknown
['{cluster_key}_co_occurrence']['occ']
```

Example 5 (unknown):
```unknown
anndata.AnnData.uns
```

Example 6 (unknown):
```unknown
['{cluster_key}_co_occurrence']['interval']
```

Example 7 (unknown):
```unknown
co_occurrence()
```

---

## API — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_index.html

**Contents:**
- API
- API#

Import rapids-singlecell as:

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import rapids_singlecell as rsc
```

---

## rapids_singlecell.gr.ligrec — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.gr.ligrec.html

**Contents:**
- rapids_singlecell.gr.ligrec
- Contents
- rapids_singlecell.gr.ligrec#

Perform the permutation test as described in [Efremova et al., 2020].

Annotated data object.

Key in obs where clustering is stored.

Clusters from obs ['{cluster_key}']. Can be specified either as a sequence of tuple or just a sequence of cluster names, in which case all combinations considered.

Interaction to test. The type can be one of: pandas.DataFrame - must contain at least 2 columns named source and target. dict - dictionary with at least 2 keys named source and target. typing.Sequence - Either a sequence of str, in which case all combinations are produced, or a sequence of tuple of 2 str or a tuple of 2 sequences. If None, the interactions are extracted from omnipath. Protein complexes can be specified by delimiting the components with _, such as alpha_beta_gamma.

pandas.DataFrame - must contain at least 2 columns named source and target.

dict - dictionary with at least 2 keys named source and target.

typing.Sequence - Either a sequence of str, in which case all combinations are produced, or a sequence of tuple of 2 str or a tuple of 2 sequences.

If None, the interactions are extracted from omnipath. Protein complexes can be specified by delimiting the components with _, such as alpha_beta_gamma.

Policy on how to handle complexes. Valid options are: min - select gene with the minimum average expression. This is the same as in [Efremova et al., 2020]. all - select all possible combinations between source and target complexes.

min - select gene with the minimum average expression. This is the same as in [Efremova et al., 2020].

all - select all possible combinations between source and target complexes.

Do not perform permutation test if any of the interacting components is being expressed in less than threshold percent of cells within a given cluster.

Correction method for multiple testing. See statsmodels.stats.multitest.multipletests() for valid options.

Axis over which to perform the FDR correction. Only used when corr_method != None. Valid options are: interactions - correct interactions by performing FDR correction across the clusters. clusters - correct clusters by performing FDR correction across the interactions.

interactions - correct interactions by performing FDR correction across the clusters.

clusters - correct clusters by performing FDR correction across the interactions.

Significance level for FDR correction. Only used when corr_method != None.

Whether to access raw

If True, return the result, otherwise save it to the adata object.

Key in uns where the result is stored if copy = False. If None, ‘{cluster_key}_ligrec’ will be used.

Key in var to use instead of var_names.

Number of permutations for the permutation test.

Keyword arguments for omnipath.interactions.import_intercell_network() defining the interactions. These datasets from [Türei et al., 2016] are used by default: omnipath, pathwayextra, kinaseextra and ligrecextra.

Keyword arguments for omnipath.interactions.import_intercell_network() defining the transmitter side of intercellular connections.

Keyword arguments for omnipath.interactions.import_intercell_network() defining the receiver side of intercellular connections.

If copy = True, returns a dict with following keys: means -pandas.DataFrame containing the mean expression. pvalues -pandas.DataFrame containing the possibly corrected p-values. metadata -pandas.DataFrame containing interaction metadata. Otherwise, modifies the adata object with the following key: uns ['{key_added}'] -the above mentioned dict. NaN p-values mark combinations for which the mean expression of one of the interacting components was 0 or it didn’t pass the threshold percentage of cells being expressed within a given cluster.

pandas.DataFrame containing the mean expression.

pandas.DataFrame containing the possibly corrected p-values.

pandas.DataFrame containing interaction metadata.

the above mentioned dict.

NaN p-values mark combinations for which the mean expression of one of the interacting components was 0 or it didn’t pass the threshold percentage of cells being expressed within a given cluster.

rapids_singlecell.gr.co_occurrence

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
['{cluster_key}']
```

Example 2 (unknown):
```unknown
pandas.DataFrame
```

Example 3 (unknown):
```unknown
typing.Sequence
```

Example 4 (unknown):
```unknown
alpha_beta_gamma
```

Example 5 (unknown):
```unknown
statsmodels.stats.multitest.multipletests()
```

Example 6 (unknown):
```unknown
'interactions'
```

Example 7 (unknown):
```unknown
corr_method != None
```

Example 8 (unknown):
```unknown
interactions
```

Example 9 (unknown):
```unknown
corr_method != None
```

Example 10 (unknown):
```unknown
omnipath.interactions.import_intercell_network()
```

Example 11 (unknown):
```unknown
{'categories': 'ligand'}
```

Example 12 (unknown):
```unknown
omnipath.interactions.import_intercell_network()
```

Example 13 (unknown):
```unknown
{'categories': 'receptor'}
```

Example 14 (unknown):
```unknown
omnipath.interactions.import_intercell_network()
```

Example 15 (unknown):
```unknown
copy = True
```

Example 16 (unknown):
```unknown
pandas.DataFrame
```

Example 17 (unknown):
```unknown
pandas.DataFrame
```

Example 18 (unknown):
```unknown
pandas.DataFrame
```

Example 19 (unknown):
```unknown
['{key_added}']
```

---

## Acknowledgements — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_acknowledgements.html

**Contents:**
- Acknowledgements
- Acknowledgements#

This library has been made possible by the support and work of a lot of people and organizations. I feel a lot of gratitude towards them and would like to thank them this way:

The whole scverse team

Seulah Park for creating the rapids-singlecell logos

Prof. Melanie Börries IBSM Freiburg

Prof. Christian Rosenmund Charite

© Copyright 2025, Severin Dicks.

---

## Notebooks — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_notebooks.html

**Contents:**
- Notebooks
- Notebooks#

Sample notebooks for the rapids-singlecell package.

To get the datasets for the notebooks, please use this notebook

© Copyright 2025, Severin Dicks.

---

## rapids_singlecell.pp.calculate_qc_metrics — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.calculate_qc_metrics.html

**Contents:**
- rapids_singlecell.pp.calculate_qc_metrics
- Contents
- rapids_singlecell.pp.calculate_qc_metrics#

Calculates basic qc Parameters. Calculates number of genes per cell (n_genes) and number of counts per cell (n_counts). Loosely based on calculate_qc_metrics from scanpy [Wolf et al. 2018]. Updates obs and var with columns with qc data.

Name of kind of values in X.

The kind of thing the variables are.

Keys for boolean columns of var which identify variables you could want to control for (e.g. Mito). Run flag_gene_family first

Set to False to skip computing log1p transformed annotations.

If provided, use layers for expression values instead of X.

adds the following columns in obs : total_{var_type}_by_{expr_type}E.g. ‘total_genes_by_counts’. Number of genes with positive counts in a cell. total_{expr_type}E.g. ‘total_counts’. Total number of counts for a cell. for qc_var in qc_vars total_{expr_type}_{qc_var}number of counts per qc_var (e.g total counts mitochondrial genes) pct_{expr_type}_{qc_var}Proportion of counts of qc_var (percent of counts mitochondrial genes) adds the following columns in var : total_{expr_type}E.g. ‘total_counts’. Sum of counts for a gene. n_genes_by_{expr_type}E.g. ‘n_cells_by_counts’. Number of cells this expression is measured in. mean_{expr_type}E.g. “mean_counts”. Mean expression over all cells. pct_dropout_by_{expr_type}E.g. ‘pct_dropout_by_counts’. Percentage of cells this feature does not appear in.

E.g. ‘total_genes_by_counts’. Number of genes with positive counts in a cell.

E.g. ‘total_counts’. Total number of counts for a cell.

number of counts per qc_var (e.g total counts mitochondrial genes)

Proportion of counts of qc_var (percent of counts mitochondrial genes)

E.g. ‘total_counts’. Sum of counts for a gene.

E.g. ‘n_cells_by_counts’. Number of cells this expression is measured in.

E.g. “mean_counts”. Mean expression over all cells.

E.g. ‘pct_dropout_by_counts’. Percentage of cells this feature does not appear in.

rapids_singlecell.pp.filter_cells

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
calculate_qc_metrics()
```

Example 2 (unknown):
```unknown
total_{var_type}_by_{expr_type}
```

Example 3 (unknown):
```unknown
total_{expr_type}
```

Example 4 (unknown):
```unknown
total_{expr_type}_{qc_var}
```

Example 5 (unknown):
```unknown
pct_{expr_type}_{qc_var}
```

Example 6 (unknown):
```unknown
total_{expr_type}
```

Example 7 (unknown):
```unknown
n_genes_by_{expr_type}
```

Example 8 (unknown):
```unknown
mean_{expr_type}
```

Example 9 (unknown):
```unknown
pct_dropout_by_{expr_type}
```

Example 10 (unknown):
```unknown
calculate_qc_metrics()
```

---

## References — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_references.html

**Contents:**
- References
- References#

If you use this library, please cite:

Please also consider citing: rapids-single-cell-examples and scanpy

In addition to that please cite the methods’ original research articles in the scanpy documentation

If you use the accelerated decoupler functions please cite decoupler

© Copyright 2025, Severin Dicks.

---

## squidpy-GPU: gr — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_squidpy_gpu.html

**Contents:**
- squidpy-GPU: gr
- squidpy-GPU: gr#

squidpy.gr is a tool for the analysis of spatial molecular data. rapids_singlecell.gr accelerates some of these functions.

gr.spatial_autocorr(adata, *[, ...])

Calculate spatial autocorrelation for genes in an AnnData object.

gr.co_occurrence(adata, cluster_key, *[, ...])

Compute co-occurrence probability of clusters.

gr.ligrec(adata, cluster_key, *[, clusters, ...])

Perform the permutation test as described in [Efremova et al., 2020].

rapids_singlecell.tl.rank_genes_groups_logreg

rapids_singlecell.gr.spatial_autocorr

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
rapids_singlecell.gr
```

Example 2 (unknown):
```unknown
gr.spatial_autocorr
```

Example 3 (unknown):
```unknown
gr.co_occurrence
```

---

## rapids_singlecell.tl.kmeans — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.tl.kmeans.html

**Contents:**
- rapids_singlecell.tl.kmeans
- Contents
- rapids_singlecell.tl.kmeans#

KMeans is a basic but powerful clustering method which is optimized via Expectation Maximization. It randomly selects K data points in X, and computes which samples are close to these points. For every cluster of points, a mean is computed (hence the name), and this becomes the new centroid.

Annotated data matrix.

Number of clusters to compute

Use this many PCs. If n_pcs==0 use .X if use_rep is None.

Use the indicated representation. 'X' or any key for .obsm is valid. If None, the representation is chosen automatically: For .n_vars < 50, .X is used, otherwise 'X_pca' is used. If 'X_pca' is not present, it’s computed with default parameters or n_pcs if present.

Number of initializations to run the KMeans algorithm

if you want results to be the same when you restart Python, select a state.

adata.obs key under which to add the cluster labels.

Whether to copy adata or modify it in place.

Additional keyword arguments for KMeans.

rapids_singlecell.tl.leiden

rapids_singlecell.tl.score_genes

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
use_rep is None
```

---

## Basic Demo Workflow — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_notebooks_01_demo_gpu.html

**Contents:**
- Basic Demo Workflow
- Contents
- Basic Demo Workflow#
- Load and Prepare Data#
- Preprocessing#
  - Quality Control#
  - Filter#
  - Normalize#
  - Select Most Variable Genes#
  - Scale#
- Clustering and Visualization#
  - Principal component analysis#
  - Computing the neighborhood graph and UMAP#
  - Clustering#
  - Batch Correction#
  - TSNE#
- Differential expression analysis#
  - Diffusion Map Embedding#

Author: Severin Dicks Copyright scverse

In this notebook, we demonstrate the GPU-acceleration capabilities of rapids-SingleCell for efficient single-cell analysis. This tutorial showcases how to leverage GPU computing to significantly speed up your analysis workflow.

This method makes high-performance single-cell analysis accessible through straightforward GPU integration, transforming traditionally time-consuming analyses into rapid workflows.

We load the sparse count matrix from an h5ad file using Scanpy. The sparse count matrix will then be placed on the GPU.

We calculate quality control (QC) metrics to assess cell and gene quality. These include:

Total counts per cell (library size)

Number of detected genes per cell

Percentage of counts from mitochondrial (MT) and ribosomal (RIBO) genes

Per gene metrics (gene space):

Total counts per gene

Number of cells expressing each gene

These metrics help identify low-quality or stressed cells and ensure a meaningful feature set for downstream analysis.

To visualize the quality control (QC) metrics, we generate the following plots:

Scatter plot: Total counts vs. Mitochondrial percentage

This plot shows the relationship between the total UMI counts per cell and the percentage of mitochondrial (MT) gene expression.

Cells with high mitochondrial percentages may indicate stressed or dying cells.

Scatter plot: Total counts vs. Number of detected genes

This plot displays the correlation between the total UMI counts per cell and the number of detected genes.

A strong correlation is expected, but outliers with low gene counts might indicate empty droplets or dead cells.

Violin plot: Number of detected genes per cell

This violin plot visualizes the distribution of the number of detected genes per cell.

It helps identify cells with abnormally low or high gene counts, which could be filtered out.

Violin plot: Total counts per cell

This plot shows the distribution of total counts per cell, indicating library size variation.

Extreme values may suggest low-quality or overly dominant cells.

Violin plot: Percentage of mitochondrial counts per cell

This plot illustrates the distribution of mitochondrial gene expression across all cells.

High mitochondrial content could be a sign of cell stress or apoptosis.

These visualizations help assess dataset quality and guide decisions on filtering low-quality cells.

We filter the count matrix to remove cells with an extreme number of genes expressed. We also filter out cells with a mitchondrial countent of more than 20%.

We also filter out genes that are expressed in less than 3 cells.

The size of our count matrix is now reduced.

We normalize the count matrix so that the total counts in each cell sum to 1e4.

Next, we data transform the count matrix.

We now search for highly variable genes. This function supports the flavors cell_ranger, seurat, seurat_v3, and pearson_residuals. As in Scanpy, you can either filter based on variance cutoffs or select the n_top_genes. Additionally, you can use a batch_key to correct for batch effects.

In this example, we use the cell_ranger method, which selects highly variable genes based on the log-normalized counts stored in .X.

Now we safe this version of the AnnData as adata.raw.

We now restrict our AnnData object to only the highly variable genes. This step reduces the number of features, focusing the analysis on the most informative genes while improving computational efficiency.

Next, we regress out the effects of total counts per cell and mitochondrial content. This helps remove technical variation that could bias downstream analyses.

As in Scanpy, you can regress out any numerical column from .obs, allowing for the correction of batch effects, sequencing depth, or other confounding factors.

Finally, we scale the count matrix to obtain a z-score transformation, standardizing gene expression across cells. To prevent extreme values from dominating the analysis, we apply a cutoff of 10 standard deviations. This ensures that highly expressed genes do not disproportionately influence downstream computations.

Now we move .X out of the GPU.

We use Principal Component Analysis (PCA) to reduce the dimensionality of the gene expression matrix to its top 100 principal components. This step captures the most important sources of variation in the data while reducing computational complexity.

We use the GPU-accelerated PCA implementation from cuML, which significantly speeds up computation compared to CPU-based methods.

We can use scanpy pca_variance_ratio plot to inspect the contribution of single PCs to the total variance in the data.

Now, we transfer the .X matrix back to host (CPU) memory to free up GPU resources.

Since some downstream analyses or visualizations may not require GPU acceleration, this step helps optimize memory usage, preventing unnecessary GPU load while still keeping the processed data accessible for further analysis.

Next, we compute the neighborhood graph using rsc.

Scanpy’s CPU-based implementation of nearest neighbor search uses an approximation, while the GPU-accelerated RAPIDS implementation computes the exact graph. Both methods are valid, but small differences in results can occur.

The following approximate nearest neighbor (ANN) algorithms are also supported:

ivfflat: Uses an inverted file index for fast approximate search, suitable for very large datasets.

ivfpq: A variant of ivfflat that compresses data for even more efficient memory usage, trading off some accuracy.

cagra: A graph-based ANN method optimized for fast, high-accuracy queries on GPUs.

nn_descent: A graph-based method that incrementally refines the nearest neighbor search and works well for large, high-dimensional datasets.

Since our dataset is relatively small, we use brute-force (brute) search to ensure exact results.

Next, we calculate the UMAP embedding using RAPIDS.

UMAP (Uniform Manifold Approximation and Projection) is a dimensionality reduction technique that preserves local and global structure in the data. The RAPIDS implementation accelerates UMAP computation on GPUs, making it significantly faster than the standard CPU version.

Next, we use the Louvain and Leiden algorithms for graph-based clustering with RAPIDS.

Both methods detect communities (clusters) in the neighborhood graph by optimizing modularity:

Louvain: A hierarchical clustering algorithm that iteratively refines clusters for optimal modularity.

Leiden: An improved version of Louvain that guarantees well-connected, more stable clusters.

Using RAPIDS accelerates the clustering process on GPUs, making it significantly faster than traditional CPU implementations.

In the previous UMAP, we observed strong batch effects between assay types. To correct for this, we apply Harmony, a method that aligns different batches while preserving biological variation.

After applying Harmony, we will redo:

Neighborhood search to recompute the k-nearest neighbor graph

UMAP to visualize the corrected embedding

Graph-based clustering to identify cell populations without batch-driven artifacts

This ensures that batch effects do not drive clustering results while retaining meaningful biological structure.

Next, we use t-distributed Stochastic Neighbor Embedding (t-SNE) to visualize cells in two dimensions. t-SNE is a non-linear dimensionality reduction technique that preserves local structure and reveals complex patterns in the data.

We leverage the RAPIDS GPU implementation of t-SNE, which is significantly faster than CPU-based methods. This allows us to efficiently process large datasets while maintaining high-quality embeddings.

To identify key marker genes for each cell type, we use logistic regression to compute a ranking of highly differential genes. Unlike traditional statistical tests, logistic regression models the probability of a gene being highly expressed in a given cluster while accounting for all genes simultaneously, making it more robust for complex datasets.

We rank the top 50 genes that best distinguish each cell type, helping to characterize biological differences between clusters.

Next, we compute Diffusion Maps, a nonlinear dimensionality reduction method that preserves the continuous structure of the data. Unlike UMAP and t-SNE, Diffusion Maps are well-suited for capturing trajectory-like relationships in single-cell data.

We use the batch-corrected neighborhood graph (neighbors_key="harmony") to ensure that the embedding is not influenced by batch effects.

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import scanpy as sc
import cupy as cp

import time
import rapids_singlecell as rsc

import warnings

warnings.filterwarnings("ignore")
```

Example 2 (python):
```python
import rmm
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(
    managed_memory=False,  # Allows oversubscription
    pool_allocator=False,  # default is False
    devices=0,  # GPU device IDs to register. By default registers only GPU 0.
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 3 (unknown):
```unknown
data_load_start = time.time()
```

Example 4 (python):
```python
%%time
adata = sc.read("h5/dli_census.h5ad")
```

Example 5 (unknown):
```unknown
CPU times: user 344 ms, sys: 1.37 s, total: 1.71 s
Wall time: 1.71 s
```

Example 6 (python):
```python
%%time
rsc.get.anndata_to_GPU(adata)
```

Example 7 (unknown):
```unknown
CPU times: user 152 ms, sys: 2.2 s, total: 2.35 s
Wall time: 2.35 s
```

Example 8 (python):
```python
data_load_time = time.time()
print("Total data load and format time: %s" % (data_load_time - data_load_start))
```

Example 9 (unknown):
```unknown
Total data load and format time: 4.077548503875732
```

Example 10 (unknown):
```unknown
preprocess_start = time.time()
```

Example 11 (python):
```python
adata.var_names = adata.var.feature_name
```

Example 12 (python):
```python
%%time
rsc.pp.flag_gene_family(adata, gene_family_name="MT", gene_family_prefix="MT")
```

Example 13 (unknown):
```unknown
CPU times: user 6.75 ms, sys: 0 ns, total: 6.75 ms
Wall time: 6.71 ms
```

Example 14 (python):
```python
%%time
rsc.pp.flag_gene_family(adata, gene_family_name="RIBO", gene_family_prefix="RPS")
```

Example 15 (unknown):
```unknown
CPU times: user 6.3 ms, sys: 0 ns, total: 6.3 ms
Wall time: 6.22 ms
```

Example 16 (python):
```python
%%time
rsc.pp.calculate_qc_metrics(adata, qc_vars=["MT", "RIBO"])
```

Example 17 (unknown):
```unknown
CPU times: user 66.7 ms, sys: 7.9 ms, total: 74.6 ms
Wall time: 74.4 ms
```

Example 18 (python):
```python
sc.pl.scatter(adata, x="total_counts", y="pct_counts_MT")
sc.pl.scatter(adata, x="total_counts", y="n_genes_by_counts")
```

Example 19 (python):
```python
sc.pl.violin(adata, "n_genes_by_counts", jitter=0.4, groupby="assay")
sc.pl.violin(adata, "total_counts", jitter=0.4, groupby="assay")
sc.pl.violin(adata, "pct_counts_MT", jitter=0.4, groupby="assay")
```

Example 20 (python):
```python
%%time
adata = adata[adata.obs["n_genes_by_counts"] < 5000]
adata = adata[adata.obs["pct_counts_MT"] < 20]
```

Example 21 (unknown):
```unknown
CPU times: user 125 ms, sys: 16.1 ms, total: 141 ms
Wall time: 141 ms
```

Example 22 (python):
```python
%%time
rsc.pp.filter_genes(adata, min_cells=3)
```

Example 23 (unknown):
```unknown
filtered out 33823 genes that are detected in less than 3 cells
CPU times: user 411 ms, sys: 108 ms, total: 519 ms
Wall time: 749 ms
```

Example 24 (python):
```python
adata.shape
```

Example 25 (unknown):
```unknown
(213082, 28065)
```

Example 26 (python):
```python
%%time
rsc.pp.normalize_total(adata, target_sum=1e4)
```

Example 27 (unknown):
```unknown
CPU times: user 744 μs, sys: 86 μs, total: 830 μs
Wall time: 682 μs
```

Example 28 (python):
```python
%%time
rsc.pp.log1p(adata)
```

Example 29 (unknown):
```unknown
CPU times: user 9.37 ms, sys: 20.4 ms, total: 29.7 ms
Wall time: 92.2 ms
```

Example 30 (unknown):
```unknown
cell_ranger
```

Example 31 (unknown):
```unknown
pearson_residuals
```

Example 32 (unknown):
```unknown
n_top_genes
```

Example 33 (unknown):
```unknown
cell_ranger
```

Example 34 (python):
```python
%%time
rsc.pp.highly_variable_genes(adata, n_top_genes=5000, flavor="cell_ranger")
```

Example 35 (unknown):
```unknown
CPU times: user 204 ms, sys: 16.2 ms, total: 220 ms
Wall time: 218 ms
```

Example 36 (python):
```python
%%time
adata.raw = adata
```

Example 37 (unknown):
```unknown
CPU times: user 231 ms, sys: 146 ms, total: 377 ms
Wall time: 376 ms
```

Example 38 (python):
```python
%%time
rsc.pp.filter_highly_variable(adata)
```

Example 39 (unknown):
```unknown
CPU times: user 493 ms, sys: 318 ms, total: 811 ms
Wall time: 810 ms
```

Example 40 (python):
```python
%%time
rsc.pp.regress_out(adata, keys=["total_counts", "pct_counts_MT"])
```

Example 41 (unknown):
```unknown
CPU times: user 702 ms, sys: 808 ms, total: 1.51 s
Wall time: 1.51 s
```

Example 42 (python):
```python
%%time
rsc.pp.scale(adata, max_value=10)
```

Example 43 (unknown):
```unknown
CPU times: user 58.9 ms, sys: 852 μs, total: 59.8 ms
Wall time: 59.1 ms
```

Example 44 (python):
```python
preprocess_time = time.time()
print("Total Preprocessing time: %s" % (preprocess_time - preprocess_start))
```

Example 45 (unknown):
```unknown
Total Preprocessing time: 8.972412824630737
```

Example 46 (python):
```python
%%time
rsc.tl.pca(adata, n_comps=100)
```

Example 47 (unknown):
```unknown
CPU times: user 1.26 s, sys: 145 ms, total: 1.4 s
Wall time: 1.61 s
```

Example 48 (unknown):
```unknown
pca_variance_ratio
```

Example 49 (python):
```python
sc.pl.pca_variance_ratio(adata, log=True, n_pcs=100)
```

Example 50 (python):
```python
rsc.get.anndata_to_CPU(adata)
```

Example 51 (python):
```python
%%time
rsc.pp.neighbors(adata, n_neighbors=15, n_pcs=40)
```

Example 52 (unknown):
```unknown
CPU times: user 1.15 s, sys: 148 ms, total: 1.3 s
Wall time: 1.29 s
```

Example 53 (python):
```python
%%time
rsc.tl.umap(adata)
```

Example 54 (unknown):
```unknown
CPU times: user 287 ms, sys: 77.1 ms, total: 364 ms
Wall time: 362 ms
```

Example 55 (python):
```python
%%time
rsc.tl.louvain(adata, resolution=0.6)
```

Example 56 (unknown):
```unknown
CPU times: user 919 ms, sys: 1.24 s, total: 2.16 s
Wall time: 2.15 s
```

Example 57 (python):
```python
%%time
rsc.tl.leiden(adata, resolution=0.6)
```

Example 58 (unknown):
```unknown
CPU times: user 697 ms, sys: 1.13 s, total: 1.83 s
Wall time: 1.82 s
```

Example 59 (python):
```python
%%time
sc.pl.umap(adata, color=["louvain", "leiden"], legend_loc="on data")
```

Example 60 (unknown):
```unknown
CPU times: user 1.37 s, sys: 17.7 ms, total: 1.39 s
Wall time: 1.38 s
```

Example 61 (python):
```python
sc.pl.umap(adata, color=["cell_type", "assay"],ncols=1,)
```

Example 62 (python):
```python
import rmm
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(
    managed_memory=False,  # Allows oversubscription
    pool_allocator=True,  # default is False
    devices=0,  # GPU device IDs to register. By default registers only GPU 0.
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 63 (python):
```python
%%time
rsc.pp.harmony_integrate(adata, key="assay", dtype=cp.float32)
```

Example 64 (unknown):
```unknown
CPU times: user 4.41 s, sys: 117 ms, total: 4.53 s
Wall time: 4.53 s
```

Example 65 (python):
```python
%%time
rsc.pp.neighbors(adata, n_neighbors=15, n_pcs=40,use_rep="X_pca_harmony",key_added="harmony")
rsc.tl.umap(adata,neighbors_key="harmony",key_added="X_umap_harmony")
rsc.tl.louvain(adata, resolution=0.6,neighbors_key="harmony",key_added="louvain_harmony")
rsc.tl.leiden(adata, resolution=0.6,neighbors_key="harmony",key_added="leiden_harmony")
```

Example 66 (unknown):
```unknown
CPU times: user 2.12 s, sys: 632 ms, total: 2.75 s
Wall time: 2.75 s
```

Example 67 (python):
```python
%%time
sc.pl.embedding(adata,basis="X_umap_harmony", color=["louvain_harmony", "leiden_harmony"], legend_loc="on data")
```

Example 68 (unknown):
```unknown
CPU times: user 1.38 s, sys: 12 ms, total: 1.39 s
Wall time: 1.39 s
```

Example 69 (python):
```python
sc.pl.embedding(adata,basis="X_umap_harmony", color=["cell_type", "assay"], ncols=1)
```

Example 70 (python):
```python
%%time
rsc.tl.tsne(adata, n_pcs=40, perplexity=30, early_exaggeration=12, learning_rate=200, use_rep="X_pca_harmony")
```

Example 71 (unknown):
```unknown
[W] [16:13:09.501768] # of Nearest Neighbors should be at least 3 * perplexity. Your results might be a bit strange...
CPU times: user 2.31 s, sys: 2.29 s, total: 4.6 s
Wall time: 4.57 s
```

Example 72 (python):
```python
sc.pl.tsne(adata, color=["cell_type", "assay"], ncols=1)
```

Example 73 (python):
```python
%%time
rsc.tl.rank_genes_groups_logreg(adata, groupby="cell_type", use_raw=False)
```

Example 74 (unknown):
```unknown
[W] [16:13:33.249025] L-BFGS: max iterations reached
[W] [16:13:33.249241] Maximum iterations reached before solver is converged. To increase model accuracy you can increase the number of iterations (max_iter) or improve the scaling of the input data.
CPU times: user 11.1 s, sys: 6.64 s, total: 17.7 s
Wall time: 17.7 s
```

Example 75 (python):
```python
sc.pl.rank_genes_groups(adata)
```

Example 76 (unknown):
```unknown
post_time = time.time()
```

Example 77 (python):
```python
print("Total Postprocessing time: %s" % (post_time - preprocess_time))
```

Example 78 (unknown):
```unknown
Total Postprocessing time: 46.12144637107849
```

Example 79 (unknown):
```unknown
neighbors_key="harmony"
```

Example 80 (python):
```python
%%time
rsc.tl.diffmap(adata,neighbors_key="harmony")
#Due to an issue with plotting in Scanpy, we need to shift the first component of the diffusion map by removing the first column:
adata.obsm["X_diffmap"] = adata.obsm["X_diffmap"][:, 1:]
```

Example 81 (unknown):
```unknown
CPU times: user 1.54 s, sys: 261 μs, total: 1.54 s
Wall time: 1.54 s
```

Example 82 (python):
```python
sc.pl.diffmap(adata, color="cell_type")
```

Example 83 (python):
```python
print("Total Processing time: %s" % (time.time() - preprocess_start))
```

Example 84 (unknown):
```unknown
Total Processing time: 57.584962129592896
```

Example 85 (python):
```python
adata.write("h5/dli_decoupler.h5ad")
```

---

## Pearson Residues Example — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_notebooks_03_demo_gpu-PR.html

**Contents:**
- Pearson Residues Example
- Contents
- Pearson Residues Example#
- Load and Prepare Data#
- Preprocessing#
  - Quality Control#
  - Filter#
  - Normalize#
  - Identifying Highly Variable Genes#
  - Normalize Pearson residuals#
  - Performing PCA on Pearson Residuals#

Author: Severin Dicks Copyright scverse

We load the sparse count matrix from an h5ad file using Scanpy. The sparse count matrix will then be placed on the GPU.

We calculate quality control (QC) metrics to assess cell and gene quality. These include:

Total counts per cell (library size)

Number of detected genes per cell

Percentage of counts from mitochondrial (MT) and ribosomal (RIBO) genes

Per gene metrics (gene space):

Total counts per gene

Number of cells expressing each gene

These metrics help identify low-quality or stressed cells and ensure a meaningful feature set for downstream analysis.

To visualize the quality control (QC) metrics, we generate the following plots:

Scatter plot: Total counts vs. Mitochondrial percentage

This plot shows the relationship between the total UMI counts per cell and the percentage of mitochondrial (MT) gene expression.

Cells with high mitochondrial percentages may indicate stressed or dying cells.

Scatter plot: Total counts vs. Number of detected genes

This plot displays the correlation between the total UMI counts per cell and the number of detected genes.

A strong correlation is expected, but outliers with low gene counts might indicate empty droplets or dead cells.

Violin plot: Number of detected genes per cell

This violin plot visualizes the distribution of the number of detected genes per cell.

It helps identify cells with abnormally low or high gene counts, which could be filtered out.

Violin plot: Total counts per cell

This plot shows the distribution of total counts per cell, indicating library size variation.

Extreme values may suggest low-quality or overly dominant cells.

Violin plot: Percentage of mitochondrial counts per cell

This plot illustrates the distribution of mitochondrial gene expression across all cells.

High mitochondrial content could be a sign of cell stress or apoptosis.

These visualizations help assess dataset quality and guide decisions on filtering low-quality cells.

We filter the count matrix to remove cells with an extreme number of genes expressed. We also filter out cells with a mitchondrial countent of more than 20%.

We also filter out genes that are expressed in less than 3 cells.

The size of our count matrix is now reduced.

Before performing further transformations on the data, we store the raw count matrix in the .layers attribute. This ensures that the original unnormalized expression values remain accessible for later analyses.

We normalize the count matrix so that the total counts in each cell sum to 1e4.

Next, we data transform the count matrix.

Next, we identify highly variable genes (HVGs), which capture the most biologically relevant variation in the dataset. These genes are selected based on their variance, helping to reduce noise and focus on meaningful signals.

We use the Pearson residuals method to detect HVGs while preserving statistical robustness

Now we restrict our AnnData object to the highly variable genes.

To correct for technical biases and overdispersion in single-cell data, we apply Pearson residual normalization, a method that stabilizes variance across genes.

This transformation enhances the detection of biological variation while reducing noise. We store the Pearson residuals in a separate layer to preserve the original data:

To reduce the dimensionality of the dataset while preserving meaningful variation, we perform Principal Component Analysis (PCA) using the Pearson residuals. This approach ensures that technical noise is minimized, allowing better downstream analysis.

We compute 100 principal components (PCs) from the normalized data

Now we move .X and .layers out of the GPU.

We have now finished the preprocessing of the data.

Spatial Autocorrelation in Spatial Data

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import scanpy as sc
import cupy as cp

import time
import rapids_singlecell as rsc

import warnings

warnings.filterwarnings("ignore")
```

Example 2 (python):
```python
import rmm
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(
    managed_memory=False,  # Allows oversubscription
    pool_allocator=False,  # default is False
    devices=0,  # GPU device IDs to register. By default registers only GPU 0.
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 3 (unknown):
```unknown
data_load_start = time.time()
```

Example 4 (python):
```python
%%time
adata = sc.read("h5/dli_census.h5ad")
```

Example 5 (unknown):
```unknown
CPU times: user 354 ms, sys: 1.36 s, total: 1.71 s
Wall time: 1.71 s
```

Example 6 (python):
```python
%%time
rsc.get.anndata_to_GPU(adata)
```

Example 7 (unknown):
```unknown
CPU times: user 158 ms, sys: 2.23 s, total: 2.38 s
Wall time: 2.38 s
```

Example 8 (python):
```python
data_load_time = time.time()
print("Total data load and format time: %s" % (data_load_time - data_load_start))
```

Example 9 (unknown):
```unknown
Total data load and format time: 4.109776496887207
```

Example 10 (unknown):
```unknown
preprocess_start = time.time()
```

Example 11 (python):
```python
adata.var_names = adata.var.feature_name
```

Example 12 (python):
```python
%%time
rsc.pp.flag_gene_family(adata, gene_family_name="MT", gene_family_prefix="MT")
```

Example 13 (unknown):
```unknown
CPU times: user 6.71 ms, sys: 0 ns, total: 6.71 ms
Wall time: 6.65 ms
```

Example 14 (python):
```python
%%time
rsc.pp.flag_gene_family(adata, gene_family_name="RIBO", gene_family_prefix="RPS")
```

Example 15 (unknown):
```unknown
CPU times: user 6.2 ms, sys: 103 μs, total: 6.31 ms
Wall time: 6.22 ms
```

Example 16 (python):
```python
%%time
rsc.pp.calculate_qc_metrics(adata, qc_vars=["MT", "RIBO"])
```

Example 17 (unknown):
```unknown
CPU times: user 70.1 ms, sys: 8.1 ms, total: 78.2 ms
Wall time: 77.7 ms
```

Example 18 (python):
```python
sc.pl.scatter(adata, x="total_counts", y="pct_counts_MT")
sc.pl.scatter(adata, x="total_counts", y="n_genes_by_counts")
```

Example 19 (python):
```python
sc.pl.violin(adata, "n_genes_by_counts", jitter=0.4, groupby="assay")
sc.pl.violin(adata, "total_counts", jitter=0.4, groupby="assay")
sc.pl.violin(adata, "pct_counts_MT", jitter=0.4, groupby="assay")
```

Example 20 (python):
```python
%%time
adata = adata[adata.obs["n_genes_by_counts"] < 5000]
adata = adata[adata.obs["pct_counts_MT"] < 20]
```

Example 21 (unknown):
```unknown
CPU times: user 128 ms, sys: 16.2 ms, total: 144 ms
Wall time: 143 ms
```

Example 22 (python):
```python
%%time
rsc.pp.filter_genes(adata, min_cells=3)
```

Example 23 (unknown):
```unknown
filtered out 33823 genes that are detected in less than 3 cells
CPU times: user 392 ms, sys: 101 ms, total: 493 ms
Wall time: 625 ms
```

Example 24 (python):
```python
adata.shape
```

Example 25 (unknown):
```unknown
(213082, 28065)
```

Example 26 (python):
```python
adata.layers["counts"] = adata.X.copy()
```

Example 27 (python):
```python
%%time
rsc.pp.normalize_total(adata, target_sum=1e4)
```

Example 28 (unknown):
```unknown
CPU times: user 1.78 ms, sys: 97 μs, total: 1.87 ms
Wall time: 1.41 ms
```

Example 29 (python):
```python
%%time
rsc.pp.log1p(adata)
```

Example 30 (unknown):
```unknown
CPU times: user 35.6 ms, sys: 19.1 ms, total: 54.6 ms
Wall time: 54.1 ms
```

Example 31 (python):
```python
adata.raw = adata
```

Example 32 (python):
```python
%%time
rsc.pp.highly_variable_genes(
    adata, n_top_genes=5000, flavor="pearson_residuals", layer="counts"
)
```

Example 33 (unknown):
```unknown
CPU times: user 702 ms, sys: 60.5 ms, total: 762 ms
Wall time: 802 ms
```

Example 34 (python):
```python
%%time
rsc.pp.filter_highly_variable(adata)
```

Example 35 (unknown):
```unknown
CPU times: user 648 ms, sys: 400 ms, total: 1.05 s
Wall time: 1.27 s
```

Example 36 (python):
```python
adata.shape
```

Example 37 (unknown):
```unknown
(213082, 5000)
```

Example 38 (python):
```python
%%time
adata.layers["pearson_residuals"] = rsc.pp.normalize_pearson_residuals(
    adata, layer="counts", inplace=False
)
```

Example 39 (unknown):
```unknown
CPU times: user 152 ms, sys: 15 ms, total: 167 ms
Wall time: 167 ms
```

Example 40 (python):
```python
%%time
rsc.pp.pca(adata, n_comps=100, layer="pearson_residuals")
```

Example 41 (unknown):
```unknown
CPU times: user 1.27 s, sys: 116 ms, total: 1.39 s
Wall time: 1.59 s
```

Example 42 (python):
```python
sc.pl.pca_variance_ratio(adata, log=True, n_pcs=100)
```

Example 43 (python):
```python
%%time
rsc.get.anndata_to_CPU(adata, convert_all=True)
```

Example 44 (unknown):
```unknown
CPU times: user 445 ms, sys: 324 ms, total: 769 ms
Wall time: 768 ms
```

Example 45 (python):
```python
preprocess_time = time.time()
print("Total Preprocessing time: %s" % (preprocess_time - preprocess_start))
```

Example 46 (unknown):
```unknown
Total Preprocessing time: 10.96704626083374
```

---

## rapids_singlecell.pp.filter_genes — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.filter_genes.html

**Contents:**
- rapids_singlecell.pp.filter_genes
- Contents
- rapids_singlecell.pp.filter_genes#

Filter genes based on number of cells or counts.

Keep genes that have at least min_counts counts or are expressed in at least min_cells cells or have at most max_counts counts or are expressed in at most max_cells cells.

Only provide one of the optional parameters min_counts, min_cells, max_counts, max_cells per call.

An annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

Minimum number of counts required for a gene to pass filtering.

Minimum number of cells expressed required for a gene to pass filtering.

Maximum number of counts required for a gene to pass filtering.

Maximum number of cells expressed required for a gene to pass filtering.

Perform computation inplace or return result.

Print number of discarded genes

tuple[ndarray, ndarray] | None

Depending on inplace, returns the following arrays or directly subsets and annotates the data matrix gene_subsetndarrayBoolean index mask that does filtering. True means that the gene is kept. False means the gene is removed. number_per_genendarrayDepending on what was thresholded (counts or cells), the array stores n_counts or n_cells per gene.

Depending on inplace, returns the following arrays or directly subsets and annotates the data matrix

Boolean index mask that does filtering. True means that the gene is kept. False means the gene is removed.

Depending on what was thresholded (counts or cells), the array stores n_counts or n_cells per gene.

rapids_singlecell.pp.filter_cells

rapids_singlecell.pp.normalize_total

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
filter_genes()
```

Example 2 (unknown):
```unknown
filter_genes()
```

---

## rapids_singlecell.tl.rank_genes_groups_logreg — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.tl.rank_genes_groups_logreg.html

**Contents:**
- rapids_singlecell.tl.rank_genes_groups_logreg
- Contents
- rapids_singlecell.tl.rank_genes_groups_logreg#

Rank genes for characterizing groups.

Annotated data matrix.

The key of the observations grouping to consider.

Subset of groups, e.g. ['g1', 'g2', 'g3'], to which comparison shall be restricted, or 'all' (default), for all groups.

Use raw attribute of adata if present.

If 'rest', compare each group to the union of the rest of the group. If a group identifier, compare with respect to this group.

The number of genes that appear in the returned tables. Defaults to all genes.

Key from adata.layers whose value will be used to perform tests on.

Updates adata with the following fields. namesstructured np.ndarray (.uns['rank_genes_groups'])Structured array to be indexed by group id storing the gene names. Ordered according to scores. scoresstructured np.ndarray (.uns['rank_genes_groups'])Structured array to be indexed by group id storing the z-score underlying the computation of a p-value for each gene for each group. Ordered according to scores.

Updates adata with the following fields.

Structured array to be indexed by group id storing the gene names. Ordered according to scores.

Structured array to be indexed by group id storing the z-score underlying the computation of a p-value for each gene for each group. Ordered according to scores.

rapids_singlecell.tl.score_genes_cell_cycle

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
rank_genes_groups_logreg()
```

Example 2 (python):
```python
adata.layers
```

Example 3 (unknown):
```unknown
.uns['rank_genes_groups']
```

Example 4 (unknown):
```unknown
.uns['rank_genes_groups']
```

Example 5 (unknown):
```unknown
rank_genes_groups_logreg()
```

---

## Installation — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_Installation.html

**Contents:**
- Installation
- Contents
- Installation#
- Conda#
- PyPI#
- Docker#
- System requirements#

The easiest way to install rapids-singlecell is to use one of the yaml file provided in the conda folder. These yaml files install everything needed to run the example notebooks and get you started.

RAPIDS currently doesn’t support channel_priority: strict; use channel_priority: flexible instead

rapids-singlecell is also on PyPI.

The default installer doesn’t cover RAPIDS nor CuPy. Information on how to install RAPIDS & CuPy can be found here.

If you want to use RAPIDS new PyPI packages, the whole library with all dependencies can be install with:

It is important to ensure that the CUDA environment is set up correctly so that RAPIDS and CuPy can locate the necessary libraries.

If you are using python=3.12 with uv, you might need to add the --index-strategy=unsafe-best-match flag to ensure compatibility.

We also offer a Docker container for rapids-singlecell. This container includes all the necessary dependencies, making it even easier to get started with rapids-singlecell.

To use the Docker container, first, ensure that you have Docker installed on your system and that Docker supports the NVIDIA Container Toolkit. Then, you can pull our Docker image using the following command:

To run the Docker container, use the following command:

The docker containers also work with apptainer (or singularity) on an HPC system.

First pull the container and wrap it in a .sif file:

Then run the following command to execute the container:

Most computations run on the GPU. See the Memory Management page for hardware guidance, managed memory, and known limits:

Welcome to the rapids-singlecell documentation

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
conda env create -f conda/rsc_rapids_25.08.yml #default CUDA-12.9 PYTHON-3.13
# or
mamba env create -f conda/rsc_rapids_25.10.yml #default CUDA-12.9 PYTHON-3.13
```

Example 2 (unknown):
```unknown
channel_priority: strict
```

Example 3 (unknown):
```unknown
channel_priority: flexible
```

Example 4 (unknown):
```unknown
pip install rapids-singlecell
```

Example 5 (unknown):
```unknown
uv pip install 'rapids-singlecell[rapids12]' --extra-index-url=https://pypi.nvidia.com #CUDA12
uv pip install 'rapids-singlecell[rapids13]' --extra-index-url=https://pypi.nvidia.com #CUDA13
```

Example 6 (unknown):
```unknown
python=3.12
```

Example 7 (unknown):
```unknown
--index-strategy=unsafe-best-match
```

Example 8 (unknown):
```unknown
rapids-singlecell
```

Example 9 (unknown):
```unknown
rapids-singlecell
```

Example 10 (unknown):
```unknown
docker pull ghcr.io/scverse/rapids_singlecell:latest
```

Example 11 (unknown):
```unknown
docker run --rm --gpus all ghcr.io/scverse/rapids_singlecell:latest
```

Example 12 (python):
```python
apptainer pull rsc.sif ghcr.io/scverse/rapids_singlecell:latest
```

Example 13 (python):
```python
apptainer run --nv rsc.sif
```

---

## rapids_singlecell.pp.highly_variable_genes — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.highly_variable_genes.html

**Contents:**
- rapids_singlecell.pp.highly_variable_genes
- Contents
- rapids_singlecell.pp.highly_variable_genes#

Annotate highly variable genes. Expects logarithmized data, except when flavor='seurat_v3','seurat_v3_paper','pearson_residuals','poisson_gene_selection', in which count data is expected.

Reimplementation of scanpy’s function. Depending on flavor, this reproduces the R-implementations of Seurat, Cell Ranger, Seurat v3 and Pearson Residuals. Flavor poisson_gene_selection is an implementation of scvi, which is based on M3Drop. It requires gpu accelerated pytorch to be installed.

For these dispersion-based methods, the normalized dispersion is obtained by scaling with the mean and standard deviation of the dispersions for genes falling into a given bin for mean expression of genes. This means that for each bin of mean expression, highly variable genes are selected.

For flavor='seurat_v3'/'seurat_v3_paper', a normalized variance for each gene is computed. First, the data are standardized (i.e., z-score normalization per feature) with a regularized standard deviation. Next, the normalized variance is computed as the variance of each gene after the transformation. Genes are ranked by the normalized variance. Only if batch_key is not None, the two flavors differ: For flavor='seurat_v3', genes are first sorted by the median (across batches) rank, with ties broken by the number of batches a gene is a HVG. For flavor='seurat_v3_paper', genes are first sorted by the number of batches a gene is a HVG, with ties broken by the median (across batches) rank.

The following may help when comparing to Seurat’s naming: If batch_key=None and flavor='seurat', this mimics Seurat’s FindVariableFeatures(…, method='mean.var.plot'). If batch_key=None and flavor='seurat_v3'/flavor='seurat_v3_paper', this mimics Seurat’s FindVariableFeatures(..., method='vst'). If batch_key is not None and flavor='seurat_v3_paper', this mimics Seurat’s SelectIntegrationFeatures.

If provided, use adata.layers[layer] for expression values instead of adata.X.

If n_top_genes unequals None, this and all other cutoffs for the means and the normalized dispersions are ignored.

If n_top_genes unequals None, this and all other cutoffs for the means and the normalized dispersions are ignored.

If n_top_genes unequals None, this and all other cutoffs for the means and the normalized dispersions are ignored.

If n_top_genes unequals None, this and all other cutoffs for the means and the normalized dispersions are ignored.

Number of highly-variable genes to keep.

Choose the flavors for identifying highly variable genes. For the dispersion based methods in their default workflows, Seurat passes the cutoffs whereas Cell Ranger passes n_top_genes.

Number of bins for binning the mean gene expression. Normalization is done with respect to each bin. If just a single gene falls into a bin, the normalized dispersion is artificially set to 1.

The fraction of the data (cells) used when estimating the variance in the loess model fit if flavor='seurat_v3'.

Check if counts in selected layer are integers. A Warning is returned if set to True. Only used if flavor='seurat_v3' or 'pearson_residuals'.

The negative binomial overdispersion parameter theta for Pearson residuals. Higher values correspond to less overdispersion (var = mean + mean^2/theta), and theta=np.Inf corresponds to a Poisson model.

Only used if flavor='pearson_residuals'. Determines if and how residuals are clipped: If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior). If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.Inf for no clipping.

If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior).

If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.Inf for no clipping.

If 'poisson_gene_selection', this dertermines how many genes are processed at once. Choosing a smaller value will reduce the required memory.

The number of Binomial samples to use to estimate posterior probability of enrichment of zeros for each gene (only for flavor='poisson_gene_selection').

If specified, highly-variable genes are selected within each batch separately and merged.

updates adata.var with the following fields: highly_variableboolboolean indicator of highly-variable genes means: floatmeans per gene dispersions: floatFor dispersion-based flavors, dispersions per gene dispersions_norm: floatFor dispersion-based flavors, normalized dispersions per gene variances: floatFor flavor='seurat_v3','pearson_residuals', variance per gene variances_norm: floatFor flavor='seurat_v3', normalized variance per gene, averaged in the case of multiple batches residual_variancesfloatFor flavor='pearson_residuals', residual variance per gene. Averaged in the case of multiple batches. highly_variable_rankfloatFor flavor='seurat_v3','pearson_residuals', rank of the gene according to normalized variance, median rank in the case of multiple batches highly_variable_nbatchesintIf batch_key is given, this denotes in how many batches genes are detected as HVG highly_variable_intersectionboolIf batch_key is given, this denotes the genes that are highly variable in all batches

updates adata.var with the following fields:

boolean indicator of highly-variable genes

For dispersion-based flavors, dispersions per gene

For dispersion-based flavors, normalized dispersions per gene

For flavor='seurat_v3','pearson_residuals', variance per gene

For flavor='seurat_v3', normalized variance per gene, averaged in the case of multiple batches

For flavor='pearson_residuals', residual variance per gene. Averaged in the case of multiple batches.

For flavor='seurat_v3','pearson_residuals', rank of the gene according to normalized variance, median rank in the case of multiple batches

If batch_key is given, this denotes in how many batches genes are detected as HVG

If batch_key is given, this denotes the genes that are highly variable in all batches

rapids_singlecell.pp.log1p

rapids_singlecell.pp.regress_out

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
highly_variable_genes()
```

Example 2 (unknown):
```unknown
flavor='seurat_v3','seurat_v3_paper','pearson_residuals','poisson_gene_selection'
```

Example 3 (unknown):
```unknown
poisson_gene_selection
```

Example 4 (unknown):
```unknown
flavor='seurat_v3'
```

Example 5 (unknown):
```unknown
'seurat_v3_paper'
```

Example 6 (unknown):
```unknown
flavor='seurat_v3'
```

Example 7 (unknown):
```unknown
flavor='seurat_v3_paper'
```

Example 8 (unknown):
```unknown
batch_key=None
```

Example 9 (unknown):
```unknown
flavor='seurat'
```

Example 10 (unknown):
```unknown
FindVariableFeatures(…, method='mean.var.plot')
```

Example 11 (unknown):
```unknown
batch_key=None
```

Example 12 (unknown):
```unknown
flavor='seurat_v3'
```

Example 13 (unknown):
```unknown
flavor='seurat_v3_paper'
```

Example 14 (unknown):
```unknown
FindVariableFeatures(..., method='vst')
```

Example 15 (unknown):
```unknown
flavor='seurat_v3_paper'
```

Example 16 (unknown):
```unknown
SelectIntegrationFeatures
```

Example 17 (python):
```python
adata.layers[layer]
```

Example 18 (unknown):
```unknown
'cell_ranger'
```

Example 19 (unknown):
```unknown
'seurat_v3'
```

Example 20 (unknown):
```unknown
'seurat_v3_paper'
```

Example 21 (unknown):
```unknown
'pearson_residuals'
```

Example 22 (unknown):
```unknown
'poisson_gene_selection'
```

Example 23 (unknown):
```unknown
flavor='seurat_v3'
```

Example 24 (unknown):
```unknown
flavor='seurat_v3'
```

Example 25 (unknown):
```unknown
'pearson_residuals'
```

Example 26 (unknown):
```unknown
var = mean + mean^2/theta
```

Example 27 (python):
```python
theta=np.Inf
```

Example 28 (unknown):
```unknown
flavor='pearson_residuals'
```

Example 29 (unknown):
```unknown
[-sqrt(n_obs), sqrt(n_obs)]
```

Example 30 (python):
```python
clip=np.Inf
```

Example 31 (unknown):
```unknown
'poisson_gene_selection'
```

Example 32 (unknown):
```unknown
flavor='poisson_gene_selection'
```

Example 33 (unknown):
```unknown
highly_variable
```

Example 34 (unknown):
```unknown
dispersions
```

Example 35 (unknown):
```unknown
dispersions_norm
```

Example 36 (unknown):
```unknown
flavor='seurat_v3','pearson_residuals'
```

Example 37 (unknown):
```unknown
variances_norm
```

Example 38 (unknown):
```unknown
flavor='seurat_v3'
```

Example 39 (unknown):
```unknown
residual_variances
```

Example 40 (unknown):
```unknown
flavor='pearson_residuals'
```

Example 41 (unknown):
```unknown
highly_variable_rank
```

Example 42 (unknown):
```unknown
flavor='seurat_v3','pearson_residuals'
```

Example 43 (unknown):
```unknown
highly_variable_nbatches
```

Example 44 (unknown):
```unknown
highly_variable_intersection
```

Example 45 (unknown):
```unknown
highly_variable_genes()
```

---

## rapids_singlecell.tl.score_genes — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.tl.score_genes.html

**Contents:**
- rapids_singlecell.tl.score_genes
- Contents
- rapids_singlecell.tl.score_genes#

The score is the average expression of a set of genes subtracted with the average expression of a reference set of genes. The reference set is randomly sampled from the gene_pool for each binned expression value.

The annotated data matrix.

The list of gene names used for score calculation.

Allow the algorithm to use the control genes as reference. Will be changed to False in scanpy 2.0.

Number of reference genes to be sampled from each bin. If len(gene_list) is not too low, you can set ctrl_size=len(gene_list).

Genes for sampling the reference set. Default is all genes.

Number of expression level bins for sampling.

Name of the field to be added in .obs.

The random seed for sampling.

Copy adata or modify it inplace.

Whether to use raw attribute of adata. Defaults to True if .raw is present.

Key from adata.layers whose value will be used to perform tests on.

Returns None if copy=False, else returns an AnnData object. Sets the following field: adata.obs[score_name]numpy.ndarray (dtype float)Scores of each cell.

Returns None if copy=False, else returns an AnnData object. Sets the following field:

rapids_singlecell.tl.kmeans

rapids_singlecell.tl.score_genes_cell_cycle

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
score_genes()
```

Example 2 (unknown):
```unknown
len(gene_list)
```

Example 3 (unknown):
```unknown
ctrl_size=len(gene_list)
```

Example 4 (python):
```python
adata.layers
```

Example 5 (python):
```python
adata.obs[score_name]
```

Example 6 (unknown):
```unknown
numpy.ndarray
```

Example 7 (unknown):
```unknown
score_genes()
```

---

## rapids_singlecell.tl.leiden — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.tl.leiden.html

**Contents:**
- rapids_singlecell.tl.leiden
- Contents
- rapids_singlecell.tl.leiden#

Performs Leiden clustering using cuGraph, which implements the method described in:

Traag, V.A., Waltman, L., & van Eck, N.J. (2019). From Louvain to Leiden: guaranteeing well-connected communities. Sci. Rep., 9(1), 5233. DOI: 10.1038/s41598-019-41695-z

A parameter value controlling the coarseness of the clustering. (called gamma in the modularity formula). Higher values lead to more clusters.

Change the initialization of the optimization. Defaults to 0.

Called theta in the Leiden algorithm, this is used to scale modularity gain in Leiden refinement phase, to compute the probability of joining a random leiden community.

Restrict the clustering to the categories within the key for sample annotation, tuple needs to contain (obs_key, list_of_categories).

adata.obs key under which to add the cluster labels.

Sparse adjacency matrix of the graph, defaults to neighbors connectivities.

This controls the maximum number of levels/iterations of the Leiden algorithm. When specified, the algorithm will terminate after no more than the specified number of iterations. No error occurs when the algorithm terminates early in this manner.

If True, edge weights from the graph are used in the computation (placing more emphasis on stronger edges).

If not specified, leiden looks at .obsp['connectivities'] for neighbors connectivities. If specified, leiden looks at .obsp[.uns[neighbors_key]['connectivities_key']] for neighbors connectivities.

Use .obsp[obsp] as adjacency. You can’t specify both obsp and neighbors_key at the same time.

Data type to use for the adjacency matrix.

Whether to copy adata or modify it in place.

rapids_singlecell.tl.louvain

rapids_singlecell.tl.kmeans

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
(obs_key, list_of_categories)
```

Example 2 (unknown):
```unknown
.obsp['connectivities']
```

Example 3 (unknown):
```unknown
.obsp[.uns[neighbors_key]['connectivities_key']]
```

Example 4 (unknown):
```unknown
neighbors_key
```

Example 5 (python):
```python
<class 'numpy.float32'>
```

---

## rapids_singlecell.dcg.waggr — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.dcg.waggr.html

**Contents:**
- rapids_singlecell.dcg.waggr
- Contents
- rapids_singlecell.dcg.waggr#

Weighted Aggregate (WAGGR) :cite:`decoupler`.

This approach aggregates the molecular features \(x_i\) from one observation \(i\) with the feature weights \(w\) of a given feature set \(j\) into an enrichment score \(ES\).

This method can use any aggregation function, which by default is the weighted mean.

Another simpler option is the weighted sum.

Alternatively, this method can also take any defined function \(f\) as long at it aggregates \(x_i\) and \(w\) into a single \(ES\).

This functionality makes it relatively easy to implement and try new enrichment methods.

When multiple random permutations are done (times > 1), statistical significance is assessed via empirical testing.

\(ES_{rand}\) are the enrichment scores of the random permutations

\(P\) is the total number of permutations

Additionally, \(ES\) is updated to a normalized enrichment score \(NES\).

\(\sigma\) is the standard deviation

Finally, the obtained \(p_{value}\) are adjusted by Benjamini-Hochberg correction.

AnnData instance, DataFrame or tuple of [matrix, samples, features].

Dataframe in long format. Must include source and target columns, and optionally a weight column.

Minimum number of targets per source. Sources with fewer targets will be removed.

Layer key name of an anndata.AnnData instance.

Whether to use the .raw attribute of anndata.AnnData.

Whether to remove empty observations (rows) or features (columns).

For large datasets in sparse format, this parameter controls how many observations are processed at once. Increasing this value speeds up computation but uses more memory.

Whether to display progress messages and additional execution details.

Whether to pre-load the data into memory. If True, the data will be pre-loaded into memory before processing.

Whether to use GPU for adjusting p-values.

Function to compute enrichment statistic from omics readouts (x) and feature weights (w). Provided function must contain x and w arguments and output a single float. By default, ‘wmean’ and ‘wsum’ are implemented.

Number of random permutations to do.

Enrichment scores \(ES\) and, if applicable, adjusted \(p_{value}\) by Benjamini-Hochberg.

rapids_singlecell.dcg.aucell

rapids_singlecell.dcg.zscore

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata.AnnData
```

Example 2 (unknown):
```unknown
anndata.AnnData
```

Example 3 (python):
```python
import decoupler as dc

adata, net = dc.ds.toy()
dc.mt.waggr(adata, net, tmin=3)
```

---

## rapids_singlecell.dcg.mlm — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.dcg.mlm.html

**Contents:**
- rapids_singlecell.dcg.mlm
- Contents
- rapids_singlecell.dcg.mlm#

Multivariate Linear Model (MLM).

This approach uses the molecular features from one observation as the population of samples and it fits a linear model with with multiple covariates, which are the weights of all feature sets \(F\).

\(y^i\) is the observed feature statistic (e.g. gene expression, \(log_{2}FC\), etc.) for feature \(i\)

\(x_{p}^{i}\) is the weight of feature \(i\) in feature set \(F_p\). For unweighted sets, membership in the set is indicated by 1, and non-membership by 0.

\(\beta_0\) is the intercept

\(\beta_p\) is the slope coefficient for feature set \(F_p\)

\(\varepsilon\) is the error term for feature \(i\)

The enrichment score \(ES\) for each \(F\) is then calculated as the t-value of the slope coefficients.

\(t_{\beta_1}\) is the t-value of the slope

\(\mathrm{SE}(\hat{\beta}_1)\) is the standard error of the slope

Next, \(p_{value}\) are obtained by evaluating the two-sided survival function (\(sf\)) of the Student’s t-distribution.

AnnData instance, DataFrame or tuple of [matrix, samples, features].

Dataframe in long format. Must include source and target columns, and optionally a weight column.

Minimum number of targets per source. Sources with fewer targets will be removed.

Layer key name of an anndata.AnnData instance.

Whether to use the .raw attribute of anndata.AnnData.

Whether to remove empty observations (rows) or features (columns).

For large datasets in sparse format, this parameter controls how many observations are processed at once. Increasing this value speeds up computation but uses more memory.

Whether to display progress messages and additional execution details.

Whether to pre-load the data into memory. If True, the data will be pre-loaded into memory before processing.

Whether to use GPU for adjusting p-values.

Whether to return the t-value (tval=True) the coefficient of the fitted model (tval=False).

Enrichment scores \(ES\) and, if applicable, adjusted \(p_{value}\) by Benjamini-Hochberg.

rapids_singlecell.dcg.ulm

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata.AnnData
```

Example 2 (unknown):
```unknown
anndata.AnnData
```

Example 3 (python):
```python
import decoupler as dc

adata, net = dc.ds.toy()
rsc.dcg.mlm(adata, net, tmin=3)
```

---

## References — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/references.html

**Contents:**
- References
- References#

If you use this library, please cite:

Please also consider citing: rapids-single-cell-examples and scanpy

In addition to that please cite the methods’ original research articles in the scanpy documentation

If you use the accelerated decoupler functions please cite decoupler

© Copyright 2025, Severin Dicks.

---

## rapids_singlecell.tl.score_genes_cell_cycle — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.tl.score_genes_cell_cycle.html

**Contents:**
- rapids_singlecell.tl.score_genes_cell_cycle
- Contents
- rapids_singlecell.tl.score_genes_cell_cycle#

Score cell cycle genes

Given two lists of genes associated to S phase and G2M phase, calculates scores and assigns a cell cycle phase (G1, S or G2M). See score_genes() for more explanation.

The annotated data matrix.

List of genes associated with S phase.

List of genes associated with G2M phase.

Copy adata or modify it inplace.

Are passed to score_genes(). ctrl_size is not possible, as it’s set as min(len(s_genes), len(g2m_genes)).

Returns None if copy=False, else returns an AnnData object. Sets the following fields: adata.obs['S_score']pandas.Series (dtype object)The score for S phase for each cell. adata.obs['G2M_score']pandas.Series (dtype object)The score for G2M phase for each cell. adata.obs['phase']pandas.Series (dtype object)The cell cycle phase (S, G2M or G1) for each cell.

Returns None if copy=False, else returns an AnnData object. Sets the following fields:

The score for S phase for each cell.

The score for G2M phase for each cell.

The cell cycle phase (S, G2M or G1) for each cell.

rapids_singlecell.tl.score_genes

rapids_singlecell.tl.rank_genes_groups_logreg

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
score_genes_cell_cycle()
```

Example 2 (unknown):
```unknown
score_genes()
```

Example 3 (unknown):
```unknown
score_genes()
```

Example 4 (unknown):
```unknown
min(len(s_genes), len(g2m_genes))
```

Example 5 (python):
```python
adata.obs['S_score']
```

Example 6 (unknown):
```unknown
pandas.Series
```

Example 7 (python):
```python
adata.obs['G2M_score']
```

Example 8 (unknown):
```unknown
pandas.Series
```

Example 9 (python):
```python
adata.obs['phase']
```

Example 10 (unknown):
```unknown
pandas.Series
```

Example 11 (unknown):
```unknown
score_genes
```

Example 12 (unknown):
```unknown
score_genes_cell_cycle()
```

---

## rapids_singlecell.pp.filter_cells — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.filter_cells.html

**Contents:**
- rapids_singlecell.pp.filter_cells
- Contents
- rapids_singlecell.pp.filter_cells#

Filter cell outliers based on counts and numbers of genes expressed.

For instance, only keep cells with at least min_counts counts or min_genes genes expressed. This is to filter measurement outliers, i.e. “unreliable” observations.

Only provide one of the optional parameters min_counts, min_genes, max_counts, max_genes per call.

The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

Minimum number of counts required for a cell to pass filtering.

Minimum number of genes expressed required for a cell to pass filtering.

Maximum number of counts required for a cell to pass filtering.

Maximum number of genes expressed required for a cell to pass filtering.

Perform computation inplace or return result.

Print number of discarded cells

tuple[ndarray, ndarray] | None

Depending on inplace, returns the following arrays or directly subsets and annotates the data matrix: cells_subsetndarrayBoolean index mask that does filtering. True means that the cell is kept. False means the cell is removed. number_per_cellndarrayDepending on what was thresholded (counts or genes), the array stores n_counts or n_cells per gene.

Depending on inplace, returns the following arrays or directly subsets and annotates the data matrix:

Boolean index mask that does filtering. True means that the cell is kept. False means the cell is removed.

Depending on what was thresholded (counts or genes), the array stores n_counts or n_cells per gene.

rapids_singlecell.pp.calculate_qc_metrics

rapids_singlecell.pp.filter_genes

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
filter_cells()
```

Example 2 (python):
```python
>>> import scanpy as sc
>>> adata = sc.datasets.krumsiek11()
UserWarning: Observation names are not unique. To make them unique, call `.obs_names_make_unique`.
    utils.warn_names_duplicates("obs")
>>> adata.obs_names_make_unique()
>>> adata.n_obs
640
>>> adata.var_names.tolist()  
['Gata2', 'Gata1', 'Fog1', 'EKLF', 'Fli1', 'SCL',
 'Cebpa', 'Pu.1', 'cJun', 'EgrNab', 'Gfi1']
>>> # add some true zeros
>>> adata.X[adata.X < 0.3] = 0
>>> # simply compute the number of genes per cell
>>> sc.pp.filter_cells(adata, min_genes=0)
>>> adata.n_obs
640
>>> int(adata.obs['n_genes'].min())
1
>>> # filter manually
>>> adata_copy = adata[adata.obs['n_genes'] >= 3]
>>> adata_copy.n_obs
554
>>> int(adata_copy.obs['n_genes'].min())
3
>>> # actually do some filtering
>>> sc.pp.filter_cells(adata, min_genes=3)
>>> adata.n_obs
554
>>> int(adata.obs['n_genes'].min())
3
```

Example 3 (unknown):
```unknown
filter_cells()
```

---

## rapids_singlecell.tl.draw_graph — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.tl.draw_graph.html

**Contents:**
- rapids_singlecell.tl.draw_graph
- Contents
- rapids_singlecell.tl.draw_graph#

Force-directed graph drawing with cugraph’s implementation of Force Atlas 2. This is a reimplementation of scanpys function for GPU compute.

annData object with ‘neighbors’ field.

'paga'/True, None/False, or any valid 2d-.obsm key. Use precomputed coordinates for initialization. If False/None (the default), initialize randomly.

This controls the maximum number of levels/iterations of the Force Atlas algorithm. When specified the algorithm will terminate after no more than the specified number of iterations. No error occurs when the algorithm terminates in this manner. Good short-term quality can be achieved with 50-100 iterations. Above 1000 iterations is discouraged.

updates adata with the following fields. X_draw_graph_layout_faadata.obsmCoordinates of graph layout.

updates adata with the following fields.

Coordinates of graph layout.

rapids_singlecell.tl.diffmap

rapids_singlecell.tl.mde

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
draw_graph()
```

Example 2 (unknown):
```unknown
draw_graph()
```

---

## rapids_singlecell.get.X_to_GPU — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.get.X_to_GPU.html

**Contents:**
- rapids_singlecell.get.X_to_GPU
- Contents
- rapids_singlecell.get.X_to_GPU#

Transfers matrices and arrays to the GPU

Matrix or array to transfer to the GPU

Warning message to display if the input is not supported

Union[ndarray, csr_matrix, csc_matrix, Array]

rapids_singlecell.get.anndata_to_CPU

rapids_singlecell.get.X_to_CPU

© Copyright 2025, Severin Dicks.

---

## rapids_singlecell.pp.scrublet_simulate_doublets — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.scrublet_simulate_doublets.html

**Contents:**
- rapids_singlecell.pp.scrublet_simulate_doublets
- Contents
- rapids_singlecell.pp.scrublet_simulate_doublets#

Simulate doublets by adding the counts of random observed transcriptome pairs.

The annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes. Genes should have been filtered for expression and variability, and the object should contain raw expression of the same dimensions.

Layer of adata where raw values are stored, or ‘X’ if values are in .X.

Number of doublets to simulate relative to the number of observed transcriptomes. If None, self.sim_doublet_ratio is used.

Rate for sampling UMIs when creating synthetic doublets. If 1.0, each doublet is created by simply adding the UMIs from two randomly sampled observed transcriptomes. For values less than 1, the UMI counts are added and then randomly sampled at the specified rate.

adata : anndata.AnnData with simulated doublets in .X Adds fields to adata: .obsm['scrublet']['doublet_parents']Pairs of .obs_names used to generate each simulated doublet transcriptome .uns['scrublet']['parameters']Dictionary of Scrublet parameters

adata : anndata.AnnData with simulated doublets in .X Adds fields to adata:

Pairs of .obs_names used to generate each simulated doublet transcriptome

Dictionary of Scrublet parameters

Main way of running Scrublet, runs preprocessing, doublet simulation (this function) and calling.

Plot histogram of doublet scores for observed transcriptomes and simulated doublets.

rapids_singlecell.pp.scrublet

rapids_singlecell.pp.neighbors

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
scrublet_simulate_doublets()
```

Example 2 (unknown):
```unknown
.obsm['scrublet']['doublet_parents']
```

Example 3 (unknown):
```unknown
.uns['scrublet']['parameters']
```

Example 4 (unknown):
```unknown
scrublet_score_distribution()
```

Example 5 (unknown):
```unknown
scrublet_simulate_doublets()
```

---

## Acknowledgements — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/acknowledgements.html

**Contents:**
- Acknowledgements
- Acknowledgements#

This library has been made possible by the support and work of a lot of people and organizations. I feel a lot of gratitude towards them and would like to thank them this way:

The whole scverse team

Seulah Park for creating the rapids-singlecell logos

Prof. Melanie Börries IBSM Freiburg

Prof. Christian Rosenmund Charite

© Copyright 2025, Severin Dicks.

---

## Out-of-Core Single-Cell Analysis with RAPIDS-SingleCell & Dask — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_notebooks_05_out-of-core.html

**Contents:**
- Out-of-Core Single-Cell Analysis with RAPIDS-SingleCell & Dask
- Contents
- Out-of-Core Single-Cell Analysis with RAPIDS-SingleCell & Dask#
- Initializing a Dask Cluster for Out-of-Core Computation#
  - Client
  - Cluster Info
  - LocalCUDACluster
  - Scheduler Info
  - Scheduler
  - Workers
    - Worker: 0
- Loading Large Datasets into AnnData with Dask#
- Transferring AnnData to GPU for Accelerated Computation#
- Quality Control (QC) Metrics Calculation (Requires Synchronization)#
- Filtering Cells and Genes Without Additional Computation#
- Log Normalization (Fully Lazy Execution)#
- Selecting Highly Variable Genes (Requires Synchronization)#
- Scaling Gene Expression (Requires Synchronization)#
- Principal Component Analysis (PCA) on GPU (Two-Step Synchronization Process)#

Author: Severin Dicks Copyright scverse

In this notebook, we demonstrate the out-of-core computation capabilities of rapids-singlecell using Dask. This approach allows us to analyze 1.3 million cells efficiently, even on relatively small hardware.

By leveraging Dask, we can:

Process large-scale single-cell datasets without exceeding memory limits.

Enable chunk-based execution, loading only the necessary data into memory at any time.

This method makes large-scale single-cell analysis feasible on standard hardware setups, removing barriers to working with massive datasets.

To enable out-of-core computation and parallel processing, we initialize a Dask CUDA cluster, which distributes computations across available GPU resource.

We create a local GPU cluster with the following configuration:

Client-026ba3f3-f297-11ef-9917-4a4018f16a38

Scheduler-dcff23f7-5cd0-4f16-a96b-47b66729606c

To efficiently handle large-scale single-cell datasets, we load data directly from an HDF5 (h5) or Zarr file into an AnnData object using Dask arrays. This enables lazy loading, allowing data to be processed in chunks without exceeding memory limits.

We achieve this using read_elem_as_dask, which loads the expression matrix (X) as a Dask array

Once the dataset is loaded as a Dask-backed AnnData object, we transfer it to the GPU to leverage RAPIDS-SingleCell’s accelerated processing.

We use rsc.get.anndata_to_GPU(), which efficiently moves the AnnData object to GPU memory:

Before proceeding with further analysis, we compute quality control (QC) metrics to assess dataset quality and filter out low-quality cells or genes.

We use rsc.pp.calculate_qc_metrics() to calculate key QC metrics

Although we are working with Dask-backed AnnData, this operation requires a synchronization step. This means that Dask computations must be evaluated immediately, so the process is not completely lazy like other out-of-core operations.

Instead of using sc.pp.filter_cells and sc.pp.filter_genes, we apply filtering directly using boolean indexing to avoid extra computation.

Why Use Direct Indexing Instead of Built-in Functions?

More Efficient with Dask → Avoids triggering additional computations.

Preserves Lazy Execution → Filtering is applied without forcing full dataset evaluation.

Copy is preferred → Using .copy() prevents views. Views slow down computations with Dask-backed AnnData.

Next, we apply log normalization to scale gene expression values. This step ensures that differences in sequencing depth across cells do not dominate downstream analysis.

To focus on the most informative features, we identify highly variable genes (HVGs) using the Cell Ranger method and subset the dataset accordingly.

Important Considerations:

Requires Synchronization → Computing highly variable genes triggers evaluation, meaning this step is not fully lazy when using Dask.

Copy is preferred → Using .copy() prevents views.

To standardize gene expression values, we apply feature scaling, ensuring that all genes contribute equally to downstream analysis.

Important Considerations:

Requires Synchronization → Since the input matrix is in CSR format (Compressed Sparse Row), this step forces an immediate computation, meaning it is not fully lazy like earlier transformations.

Scaling → Divides each gene’s expression values by its standard deviation.

zero_center=False → Keeps the scaled values non-centered, which is beneficial for sparse matrices and GPU acceleration.

To reduce dimensionality while preserving meaningful variation, we perform Principal Component Analysis (PCA) using GPU acceleration.

Understanding the Two-Step Synchronization in PCA:

Mandatory Synchronization for Covariance & Mean Calculation

PCA requires computing the covariance matrix and mean vector, which must be explicitly synchronized before proceeding.

This step is handled automatically within rsc.pp.pca().

Finalizing the Transformation with .compute()

After computing the principal components, the data remains lazy (Dask CuPy array).

Calling .compute() on adata.obsm["X_pca"] performs the final transformation, projecting the data onto the computed PCs and materializing the result as a fully computed CuPy array.

The first synchronization (covariance & mean) ensures the PCA model is ready.

The second synchronization (compute()) ensures that the transformed data is fully realized for downstream analyses like clustering and UMAP.

Spatial Autocorrelation in Spatial Data

Multi-GPU Showcase with persist

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import dask
import time


from dask_cuda import LocalCUDACluster
from dask.distributed import Client
```

Example 2 (python):
```python
import rmm
import cupy as cp

from rmm.allocators.cupy import rmm_cupy_allocator
```

Example 3 (unknown):
```unknown
%%time
cluster = LocalCUDACluster(CUDA_VISIBLE_DEVICES="0", threads_per_worker=30)

client = Client(cluster)

client
```

Example 4 (unknown):
```unknown
CPU times: user 467 ms, sys: 227 ms, total: 694 ms
Wall time: 9.88 s
```

Example 5 (python):
```python
import rapids_singlecell as rsc
import anndata as ad
```

Example 6 (unknown):
```unknown
read_elem_as_dask
```

Example 7 (python):
```python
from packaging.version import parse as parse_version

if parse_version(ad.__version__) < parse_version("0.12.0rc1"):
    from anndata.experimental import read_elem_as_dask as read_dask
else:
    from anndata.experimental import read_elem_lazy as read_dask

import zarr

SPARSE_CHUNK_SIZE = 20_000
#data_pth = "zarr/cell_atlas.zarr" #11Million Cells
data_pth = "zarr/nvidia_1.3M.zarr" #1.3Million Cells

f = zarr.open(data_pth)
X = f["X"]
shape = X.attrs["shape"]
adata = ad.AnnData(
    X = read_dask(X, (SPARSE_CHUNK_SIZE, shape[1])),
    obs = ad.io.read_elem(f["obs"]),
    var = ad.io.read_elem(f["var"])
)
```

Example 8 (python):
```python
rsc.get.anndata_to_GPU()
```

Example 9 (python):
```python
rsc.get.anndata_to_GPU(adata)
```

Example 10 (python):
```python
rsc.pp.calculate_qc_metrics()
```

Example 11 (python):
```python
%%time
rsc.pp.calculate_qc_metrics(adata)
```

Example 12 (unknown):
```unknown
CPU times: user 681 ms, sys: 187 ms, total: 868 ms
Wall time: 26 s
```

Example 13 (python):
```python
sc.pp.filter_cells
```

Example 14 (python):
```python
sc.pp.filter_genes
```

Example 15 (python):
```python
adata = adata[(adata.obs["n_genes_by_counts"]<=10000) 
            & (adata.obs["n_genes_by_counts"]>=200)].copy()
```

Example 16 (python):
```python
%%time
rsc.pp.normalize_total(adata,target_sum = 10000)
rsc.pp.log1p(adata)
```

Example 17 (unknown):
```unknown
CPU times: user 4.37 ms, sys: 220 μs, total: 4.59 ms
Wall time: 4.16 ms
```

Example 18 (python):
```python
%%time
rsc.pp.highly_variable_genes(adata,n_top_genes=5000, flavor="cell_ranger")
adata = adata[:,adata.var.highly_variable].copy()
```

Example 19 (unknown):
```unknown
CPU times: user 282 ms, sys: 26.6 ms, total: 308 ms
Wall time: 1.76 s
```

Example 20 (python):
```python
%%time
rsc.pp.scale(adata, zero_center= False)
```

Example 21 (unknown):
```unknown
CPU times: user 247 ms, sys: 21.7 ms, total: 269 ms
Wall time: 1.76 s
```

Example 22 (python):
```python
rsc.pp.pca()
```

Example 23 (python):
```python
adata.obsm["X_pca"]
```

Example 24 (python):
```python
%%time
rsc.pp.pca(adata, n_comps = 100,mask_var=None)
adata.obsm["X_pca"]=adata.obsm["X_pca"].compute()
```

Example 25 (unknown):
```unknown
CPU times: user 1.08 s, sys: 757 ms, total: 1.83 s
Wall time: 4.05 s
```

---

## rapids_singlecell.pp.highly_variable_genes — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.highly_variable_genes.html

**Contents:**
- rapids_singlecell.pp.highly_variable_genes
- Contents
- rapids_singlecell.pp.highly_variable_genes#

Annotate highly variable genes. Expects logarithmized data, except when flavor='seurat_v3','seurat_v3_paper','pearson_residuals','poisson_gene_selection', in which count data is expected.

Reimplementation of scanpy’s function. Depending on flavor, this reproduces the R-implementations of Seurat, Cell Ranger, Seurat v3 and Pearson Residuals. Flavor poisson_gene_selection is an implementation of scvi, which is based on M3Drop. It requires gpu accelerated pytorch to be installed.

For these dispersion-based methods, the normalized dispersion is obtained by scaling with the mean and standard deviation of the dispersions for genes falling into a given bin for mean expression of genes. This means that for each bin of mean expression, highly variable genes are selected.

For flavor='seurat_v3'/'seurat_v3_paper', a normalized variance for each gene is computed. First, the data are standardized (i.e., z-score normalization per feature) with a regularized standard deviation. Next, the normalized variance is computed as the variance of each gene after the transformation. Genes are ranked by the normalized variance. Only if batch_key is not None, the two flavors differ: For flavor='seurat_v3', genes are first sorted by the median (across batches) rank, with ties broken by the number of batches a gene is a HVG. For flavor='seurat_v3_paper', genes are first sorted by the number of batches a gene is a HVG, with ties broken by the median (across batches) rank.

The following may help when comparing to Seurat’s naming: If batch_key=None and flavor='seurat', this mimics Seurat’s FindVariableFeatures(…, method='mean.var.plot'). If batch_key=None and flavor='seurat_v3'/flavor='seurat_v3_paper', this mimics Seurat’s FindVariableFeatures(..., method='vst'). If batch_key is not None and flavor='seurat_v3_paper', this mimics Seurat’s SelectIntegrationFeatures.

If provided, use adata.layers[layer] for expression values instead of adata.X.

If n_top_genes unequals None, this and all other cutoffs for the means and the normalized dispersions are ignored.

If n_top_genes unequals None, this and all other cutoffs for the means and the normalized dispersions are ignored.

If n_top_genes unequals None, this and all other cutoffs for the means and the normalized dispersions are ignored.

If n_top_genes unequals None, this and all other cutoffs for the means and the normalized dispersions are ignored.

Number of highly-variable genes to keep.

Choose the flavors for identifying highly variable genes. For the dispersion based methods in their default workflows, Seurat passes the cutoffs whereas Cell Ranger passes n_top_genes.

Number of bins for binning the mean gene expression. Normalization is done with respect to each bin. If just a single gene falls into a bin, the normalized dispersion is artificially set to 1.

The fraction of the data (cells) used when estimating the variance in the loess model fit if flavor='seurat_v3'.

Check if counts in selected layer are integers. A Warning is returned if set to True. Only used if flavor='seurat_v3' or 'pearson_residuals'.

The negative binomial overdispersion parameter theta for Pearson residuals. Higher values correspond to less overdispersion (var = mean + mean^2/theta), and theta=np.Inf corresponds to a Poisson model.

Only used if flavor='pearson_residuals'. Determines if and how residuals are clipped: If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior). If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.Inf for no clipping.

If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior).

If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.Inf for no clipping.

If 'poisson_gene_selection', this dertermines how many genes are processed at once. Choosing a smaller value will reduce the required memory.

The number of Binomial samples to use to estimate posterior probability of enrichment of zeros for each gene (only for flavor='poisson_gene_selection').

If specified, highly-variable genes are selected within each batch separately and merged.

updates adata.var with the following fields: highly_variableboolboolean indicator of highly-variable genes means: floatmeans per gene dispersions: floatFor dispersion-based flavors, dispersions per gene dispersions_norm: floatFor dispersion-based flavors, normalized dispersions per gene variances: floatFor flavor='seurat_v3','pearson_residuals', variance per gene variances_norm: floatFor flavor='seurat_v3', normalized variance per gene, averaged in the case of multiple batches residual_variancesfloatFor flavor='pearson_residuals', residual variance per gene. Averaged in the case of multiple batches. highly_variable_rankfloatFor flavor='seurat_v3','pearson_residuals', rank of the gene according to normalized variance, median rank in the case of multiple batches highly_variable_nbatchesintIf batch_key is given, this denotes in how many batches genes are detected as HVG highly_variable_intersectionboolIf batch_key is given, this denotes the genes that are highly variable in all batches

updates adata.var with the following fields:

boolean indicator of highly-variable genes

For dispersion-based flavors, dispersions per gene

For dispersion-based flavors, normalized dispersions per gene

For flavor='seurat_v3','pearson_residuals', variance per gene

For flavor='seurat_v3', normalized variance per gene, averaged in the case of multiple batches

For flavor='pearson_residuals', residual variance per gene. Averaged in the case of multiple batches.

For flavor='seurat_v3','pearson_residuals', rank of the gene according to normalized variance, median rank in the case of multiple batches

If batch_key is given, this denotes in how many batches genes are detected as HVG

If batch_key is given, this denotes the genes that are highly variable in all batches

rapids_singlecell.pp.log1p

rapids_singlecell.pp.regress_out

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
highly_variable_genes()
```

Example 2 (unknown):
```unknown
flavor='seurat_v3','seurat_v3_paper','pearson_residuals','poisson_gene_selection'
```

Example 3 (unknown):
```unknown
poisson_gene_selection
```

Example 4 (unknown):
```unknown
flavor='seurat_v3'
```

Example 5 (unknown):
```unknown
'seurat_v3_paper'
```

Example 6 (unknown):
```unknown
flavor='seurat_v3'
```

Example 7 (unknown):
```unknown
flavor='seurat_v3_paper'
```

Example 8 (unknown):
```unknown
batch_key=None
```

Example 9 (unknown):
```unknown
flavor='seurat'
```

Example 10 (unknown):
```unknown
FindVariableFeatures(…, method='mean.var.plot')
```

Example 11 (unknown):
```unknown
batch_key=None
```

Example 12 (unknown):
```unknown
flavor='seurat_v3'
```

Example 13 (unknown):
```unknown
flavor='seurat_v3_paper'
```

Example 14 (unknown):
```unknown
FindVariableFeatures(..., method='vst')
```

Example 15 (unknown):
```unknown
flavor='seurat_v3_paper'
```

Example 16 (unknown):
```unknown
SelectIntegrationFeatures
```

Example 17 (python):
```python
adata.layers[layer]
```

Example 18 (unknown):
```unknown
'cell_ranger'
```

Example 19 (unknown):
```unknown
'seurat_v3'
```

Example 20 (unknown):
```unknown
'seurat_v3_paper'
```

Example 21 (unknown):
```unknown
'pearson_residuals'
```

Example 22 (unknown):
```unknown
'poisson_gene_selection'
```

Example 23 (unknown):
```unknown
flavor='seurat_v3'
```

Example 24 (unknown):
```unknown
flavor='seurat_v3'
```

Example 25 (unknown):
```unknown
'pearson_residuals'
```

Example 26 (unknown):
```unknown
var = mean + mean^2/theta
```

Example 27 (python):
```python
theta=np.Inf
```

Example 28 (unknown):
```unknown
flavor='pearson_residuals'
```

Example 29 (unknown):
```unknown
[-sqrt(n_obs), sqrt(n_obs)]
```

Example 30 (python):
```python
clip=np.Inf
```

Example 31 (unknown):
```unknown
'poisson_gene_selection'
```

Example 32 (unknown):
```unknown
flavor='poisson_gene_selection'
```

Example 33 (unknown):
```unknown
highly_variable
```

Example 34 (unknown):
```unknown
dispersions
```

Example 35 (unknown):
```unknown
dispersions_norm
```

Example 36 (unknown):
```unknown
flavor='seurat_v3','pearson_residuals'
```

Example 37 (unknown):
```unknown
variances_norm
```

Example 38 (unknown):
```unknown
flavor='seurat_v3'
```

Example 39 (unknown):
```unknown
residual_variances
```

Example 40 (unknown):
```unknown
flavor='pearson_residuals'
```

Example 41 (unknown):
```unknown
highly_variable_rank
```

Example 42 (unknown):
```unknown
flavor='seurat_v3','pearson_residuals'
```

Example 43 (unknown):
```unknown
highly_variable_nbatches
```

Example 44 (unknown):
```unknown
highly_variable_intersection
```

Example 45 (unknown):
```unknown
highly_variable_genes()
```

---

## rapids_singlecell.pp.filter_highly_variable — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.filter_highly_variable.html

**Contents:**
- rapids_singlecell.pp.filter_highly_variable
- Contents
- rapids_singlecell.pp.filter_highly_variable#

Filters the AnnData object for highly_variable genes. Run highly_varible_genes first.

updates AnnData object to only contain highly variable genes.

rapids_singlecell.pp.flag_gene_family

rapids_singlecell.pp.harmony_integrate

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
filter_highly_variable()
```

Example 2 (unknown):
```unknown
filter_highly_variable()
```

---

## rapids_singlecell.pp.normalize_pearson_residuals — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.normalize_pearson_residuals.html

**Contents:**
- rapids_singlecell.pp.normalize_pearson_residuals
- Contents
- rapids_singlecell.pp.normalize_pearson_residuals#

Applies analytic Pearson residual normalization, based on Lause21. The residuals are based on a negative binomial offset model with overdispersion theta shared across genes. By default, residuals are clipped to sqrt(n_obs) and overdispersion theta=100 is used.

The negative binomial overdispersion parameter theta for Pearson residuals. Higher values correspond to less overdispersion (var = mean + mean^2/theta), and theta=np.Inf corresponds to a Poisson model.

Determines if and how residuals are clipped: If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior). If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.Inf for no clipping.

If True, checks if counts in selected layer are integers as expected by this function, and return a warning if non-integers are found. Otherwise, proceed without checking. Setting this to False can speed up code for large datasets.

Layer to use as input instead of X. If None, X is used.

If True, update AnnData with results. Otherwise, return results. See below for details of what is returned.

If inplace=True, X or the selected layer in layers is updated with the normalized values. If inplace=False the normalized matrix is returned.

rapids_singlecell.pp.pca

rapids_singlecell.pp.flag_gene_family

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
normalize_pearson_residuals()
```

Example 2 (unknown):
```unknown
sqrt(n_obs)
```

Example 3 (unknown):
```unknown
(var = mean + mean^2/theta)
```

Example 4 (python):
```python
theta=np.Inf
```

Example 5 (python):
```python
clip=np.Inf
```

Example 6 (unknown):
```unknown
inplace=True
```

Example 7 (unknown):
```unknown
inplace=False
```

Example 8 (unknown):
```unknown
normalize_pearson_residuals()
```

---

## Basic Demo Workflow — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/notebooks/01_demo_gpu.html

**Contents:**
- Basic Demo Workflow
- Contents
- Basic Demo Workflow#
- Load and Prepare Data#
- Preprocessing#
  - Quality Control#
  - Filter#
  - Normalize#
  - Select Most Variable Genes#
  - Scale#
- Clustering and Visualization#
  - Principal component analysis#
  - Computing the neighborhood graph and UMAP#
  - Clustering#
  - Batch Correction#
  - TSNE#
- Differential expression analysis#
  - Diffusion Map Embedding#

Author: Severin Dicks Copyright scverse

In this notebook, we demonstrate the GPU-acceleration capabilities of rapids-SingleCell for efficient single-cell analysis. This tutorial showcases how to leverage GPU computing to significantly speed up your analysis workflow.

This method makes high-performance single-cell analysis accessible through straightforward GPU integration, transforming traditionally time-consuming analyses into rapid workflows.

We load the sparse count matrix from an h5ad file using Scanpy. The sparse count matrix will then be placed on the GPU.

We calculate quality control (QC) metrics to assess cell and gene quality. These include:

Total counts per cell (library size)

Number of detected genes per cell

Percentage of counts from mitochondrial (MT) and ribosomal (RIBO) genes

Per gene metrics (gene space):

Total counts per gene

Number of cells expressing each gene

These metrics help identify low-quality or stressed cells and ensure a meaningful feature set for downstream analysis.

To visualize the quality control (QC) metrics, we generate the following plots:

Scatter plot: Total counts vs. Mitochondrial percentage

This plot shows the relationship between the total UMI counts per cell and the percentage of mitochondrial (MT) gene expression.

Cells with high mitochondrial percentages may indicate stressed or dying cells.

Scatter plot: Total counts vs. Number of detected genes

This plot displays the correlation between the total UMI counts per cell and the number of detected genes.

A strong correlation is expected, but outliers with low gene counts might indicate empty droplets or dead cells.

Violin plot: Number of detected genes per cell

This violin plot visualizes the distribution of the number of detected genes per cell.

It helps identify cells with abnormally low or high gene counts, which could be filtered out.

Violin plot: Total counts per cell

This plot shows the distribution of total counts per cell, indicating library size variation.

Extreme values may suggest low-quality or overly dominant cells.

Violin plot: Percentage of mitochondrial counts per cell

This plot illustrates the distribution of mitochondrial gene expression across all cells.

High mitochondrial content could be a sign of cell stress or apoptosis.

These visualizations help assess dataset quality and guide decisions on filtering low-quality cells.

We filter the count matrix to remove cells with an extreme number of genes expressed. We also filter out cells with a mitchondrial countent of more than 20%.

We also filter out genes that are expressed in less than 3 cells.

The size of our count matrix is now reduced.

We normalize the count matrix so that the total counts in each cell sum to 1e4.

Next, we data transform the count matrix.

We now search for highly variable genes. This function supports the flavors cell_ranger, seurat, seurat_v3, and pearson_residuals. As in Scanpy, you can either filter based on variance cutoffs or select the n_top_genes. Additionally, you can use a batch_key to correct for batch effects.

In this example, we use the cell_ranger method, which selects highly variable genes based on the log-normalized counts stored in .X.

Now we safe this version of the AnnData as adata.raw.

We now restrict our AnnData object to only the highly variable genes. This step reduces the number of features, focusing the analysis on the most informative genes while improving computational efficiency.

Next, we regress out the effects of total counts per cell and mitochondrial content. This helps remove technical variation that could bias downstream analyses.

As in Scanpy, you can regress out any numerical column from .obs, allowing for the correction of batch effects, sequencing depth, or other confounding factors.

Finally, we scale the count matrix to obtain a z-score transformation, standardizing gene expression across cells. To prevent extreme values from dominating the analysis, we apply a cutoff of 10 standard deviations. This ensures that highly expressed genes do not disproportionately influence downstream computations.

Now we move .X out of the GPU.

We use Principal Component Analysis (PCA) to reduce the dimensionality of the gene expression matrix to its top 100 principal components. This step captures the most important sources of variation in the data while reducing computational complexity.

We use the GPU-accelerated PCA implementation from cuML, which significantly speeds up computation compared to CPU-based methods.

We can use scanpy pca_variance_ratio plot to inspect the contribution of single PCs to the total variance in the data.

Now, we transfer the .X matrix back to host (CPU) memory to free up GPU resources.

Since some downstream analyses or visualizations may not require GPU acceleration, this step helps optimize memory usage, preventing unnecessary GPU load while still keeping the processed data accessible for further analysis.

Next, we compute the neighborhood graph using rsc.

Scanpy’s CPU-based implementation of nearest neighbor search uses an approximation, while the GPU-accelerated RAPIDS implementation computes the exact graph. Both methods are valid, but small differences in results can occur.

The following approximate nearest neighbor (ANN) algorithms are also supported:

ivfflat: Uses an inverted file index for fast approximate search, suitable for very large datasets.

ivfpq: A variant of ivfflat that compresses data for even more efficient memory usage, trading off some accuracy.

cagra: A graph-based ANN method optimized for fast, high-accuracy queries on GPUs.

nn_descent: A graph-based method that incrementally refines the nearest neighbor search and works well for large, high-dimensional datasets.

Since our dataset is relatively small, we use brute-force (brute) search to ensure exact results.

Next, we calculate the UMAP embedding using RAPIDS.

UMAP (Uniform Manifold Approximation and Projection) is a dimensionality reduction technique that preserves local and global structure in the data. The RAPIDS implementation accelerates UMAP computation on GPUs, making it significantly faster than the standard CPU version.

Next, we use the Louvain and Leiden algorithms for graph-based clustering with RAPIDS.

Both methods detect communities (clusters) in the neighborhood graph by optimizing modularity:

Louvain: A hierarchical clustering algorithm that iteratively refines clusters for optimal modularity.

Leiden: An improved version of Louvain that guarantees well-connected, more stable clusters.

Using RAPIDS accelerates the clustering process on GPUs, making it significantly faster than traditional CPU implementations.

In the previous UMAP, we observed strong batch effects between assay types. To correct for this, we apply Harmony, a method that aligns different batches while preserving biological variation.

After applying Harmony, we will redo:

Neighborhood search to recompute the k-nearest neighbor graph

UMAP to visualize the corrected embedding

Graph-based clustering to identify cell populations without batch-driven artifacts

This ensures that batch effects do not drive clustering results while retaining meaningful biological structure.

Next, we use t-distributed Stochastic Neighbor Embedding (t-SNE) to visualize cells in two dimensions. t-SNE is a non-linear dimensionality reduction technique that preserves local structure and reveals complex patterns in the data.

We leverage the RAPIDS GPU implementation of t-SNE, which is significantly faster than CPU-based methods. This allows us to efficiently process large datasets while maintaining high-quality embeddings.

To identify key marker genes for each cell type, we use logistic regression to compute a ranking of highly differential genes. Unlike traditional statistical tests, logistic regression models the probability of a gene being highly expressed in a given cluster while accounting for all genes simultaneously, making it more robust for complex datasets.

We rank the top 50 genes that best distinguish each cell type, helping to characterize biological differences between clusters.

Next, we compute Diffusion Maps, a nonlinear dimensionality reduction method that preserves the continuous structure of the data. Unlike UMAP and t-SNE, Diffusion Maps are well-suited for capturing trajectory-like relationships in single-cell data.

We use the batch-corrected neighborhood graph (neighbors_key="harmony") to ensure that the embedding is not influenced by batch effects.

Decoupler-GPU: Accelerated Transcriptional Regulatory Analysis

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import scanpy as sc
import cupy as cp

import time
import rapids_singlecell as rsc

import warnings

warnings.filterwarnings("ignore")
```

Example 2 (python):
```python
import rmm
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(
    managed_memory=False,  # Allows oversubscription
    pool_allocator=False,  # default is False
    devices=0,  # GPU device IDs to register. By default registers only GPU 0.
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 3 (unknown):
```unknown
data_load_start = time.time()
```

Example 4 (python):
```python
%%time
adata = sc.read("h5/dli_census.h5ad")
```

Example 5 (unknown):
```unknown
CPU times: user 344 ms, sys: 1.37 s, total: 1.71 s
Wall time: 1.71 s
```

Example 6 (python):
```python
%%time
rsc.get.anndata_to_GPU(adata)
```

Example 7 (unknown):
```unknown
CPU times: user 152 ms, sys: 2.2 s, total: 2.35 s
Wall time: 2.35 s
```

Example 8 (python):
```python
data_load_time = time.time()
print("Total data load and format time: %s" % (data_load_time - data_load_start))
```

Example 9 (unknown):
```unknown
Total data load and format time: 4.077548503875732
```

Example 10 (unknown):
```unknown
preprocess_start = time.time()
```

Example 11 (python):
```python
adata.var_names = adata.var.feature_name
```

Example 12 (python):
```python
%%time
rsc.pp.flag_gene_family(adata, gene_family_name="MT", gene_family_prefix="MT")
```

Example 13 (unknown):
```unknown
CPU times: user 6.75 ms, sys: 0 ns, total: 6.75 ms
Wall time: 6.71 ms
```

Example 14 (python):
```python
%%time
rsc.pp.flag_gene_family(adata, gene_family_name="RIBO", gene_family_prefix="RPS")
```

Example 15 (unknown):
```unknown
CPU times: user 6.3 ms, sys: 0 ns, total: 6.3 ms
Wall time: 6.22 ms
```

Example 16 (python):
```python
%%time
rsc.pp.calculate_qc_metrics(adata, qc_vars=["MT", "RIBO"])
```

Example 17 (unknown):
```unknown
CPU times: user 66.7 ms, sys: 7.9 ms, total: 74.6 ms
Wall time: 74.4 ms
```

Example 18 (python):
```python
sc.pl.scatter(adata, x="total_counts", y="pct_counts_MT")
sc.pl.scatter(adata, x="total_counts", y="n_genes_by_counts")
```

Example 19 (python):
```python
sc.pl.violin(adata, "n_genes_by_counts", jitter=0.4, groupby="assay")
sc.pl.violin(adata, "total_counts", jitter=0.4, groupby="assay")
sc.pl.violin(adata, "pct_counts_MT", jitter=0.4, groupby="assay")
```

Example 20 (python):
```python
%%time
adata = adata[adata.obs["n_genes_by_counts"] < 5000]
adata = adata[adata.obs["pct_counts_MT"] < 20]
```

Example 21 (unknown):
```unknown
CPU times: user 125 ms, sys: 16.1 ms, total: 141 ms
Wall time: 141 ms
```

Example 22 (python):
```python
%%time
rsc.pp.filter_genes(adata, min_cells=3)
```

Example 23 (unknown):
```unknown
filtered out 33823 genes that are detected in less than 3 cells
CPU times: user 411 ms, sys: 108 ms, total: 519 ms
Wall time: 749 ms
```

Example 24 (python):
```python
adata.shape
```

Example 25 (unknown):
```unknown
(213082, 28065)
```

Example 26 (python):
```python
%%time
rsc.pp.normalize_total(adata, target_sum=1e4)
```

Example 27 (unknown):
```unknown
CPU times: user 744 μs, sys: 86 μs, total: 830 μs
Wall time: 682 μs
```

Example 28 (python):
```python
%%time
rsc.pp.log1p(adata)
```

Example 29 (unknown):
```unknown
CPU times: user 9.37 ms, sys: 20.4 ms, total: 29.7 ms
Wall time: 92.2 ms
```

Example 30 (unknown):
```unknown
cell_ranger
```

Example 31 (unknown):
```unknown
pearson_residuals
```

Example 32 (unknown):
```unknown
n_top_genes
```

Example 33 (unknown):
```unknown
cell_ranger
```

Example 34 (python):
```python
%%time
rsc.pp.highly_variable_genes(adata, n_top_genes=5000, flavor="cell_ranger")
```

Example 35 (unknown):
```unknown
CPU times: user 204 ms, sys: 16.2 ms, total: 220 ms
Wall time: 218 ms
```

Example 36 (python):
```python
%%time
adata.raw = adata
```

Example 37 (unknown):
```unknown
CPU times: user 231 ms, sys: 146 ms, total: 377 ms
Wall time: 376 ms
```

Example 38 (python):
```python
%%time
rsc.pp.filter_highly_variable(adata)
```

Example 39 (unknown):
```unknown
CPU times: user 493 ms, sys: 318 ms, total: 811 ms
Wall time: 810 ms
```

Example 40 (python):
```python
%%time
rsc.pp.regress_out(adata, keys=["total_counts", "pct_counts_MT"])
```

Example 41 (unknown):
```unknown
CPU times: user 702 ms, sys: 808 ms, total: 1.51 s
Wall time: 1.51 s
```

Example 42 (python):
```python
%%time
rsc.pp.scale(adata, max_value=10)
```

Example 43 (unknown):
```unknown
CPU times: user 58.9 ms, sys: 852 μs, total: 59.8 ms
Wall time: 59.1 ms
```

Example 44 (python):
```python
preprocess_time = time.time()
print("Total Preprocessing time: %s" % (preprocess_time - preprocess_start))
```

Example 45 (unknown):
```unknown
Total Preprocessing time: 8.972412824630737
```

Example 46 (python):
```python
%%time
rsc.tl.pca(adata, n_comps=100)
```

Example 47 (unknown):
```unknown
CPU times: user 1.26 s, sys: 145 ms, total: 1.4 s
Wall time: 1.61 s
```

Example 48 (unknown):
```unknown
pca_variance_ratio
```

Example 49 (python):
```python
sc.pl.pca_variance_ratio(adata, log=True, n_pcs=100)
```

Example 50 (python):
```python
rsc.get.anndata_to_CPU(adata)
```

Example 51 (python):
```python
%%time
rsc.pp.neighbors(adata, n_neighbors=15, n_pcs=40)
```

Example 52 (unknown):
```unknown
CPU times: user 1.15 s, sys: 148 ms, total: 1.3 s
Wall time: 1.29 s
```

Example 53 (python):
```python
%%time
rsc.tl.umap(adata)
```

Example 54 (unknown):
```unknown
CPU times: user 287 ms, sys: 77.1 ms, total: 364 ms
Wall time: 362 ms
```

Example 55 (python):
```python
%%time
rsc.tl.louvain(adata, resolution=0.6)
```

Example 56 (unknown):
```unknown
CPU times: user 919 ms, sys: 1.24 s, total: 2.16 s
Wall time: 2.15 s
```

Example 57 (python):
```python
%%time
rsc.tl.leiden(adata, resolution=0.6)
```

Example 58 (unknown):
```unknown
CPU times: user 697 ms, sys: 1.13 s, total: 1.83 s
Wall time: 1.82 s
```

Example 59 (python):
```python
%%time
sc.pl.umap(adata, color=["louvain", "leiden"], legend_loc="on data")
```

Example 60 (unknown):
```unknown
CPU times: user 1.37 s, sys: 17.7 ms, total: 1.39 s
Wall time: 1.38 s
```

Example 61 (python):
```python
sc.pl.umap(adata, color=["cell_type", "assay"],ncols=1,)
```

Example 62 (python):
```python
import rmm
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(
    managed_memory=False,  # Allows oversubscription
    pool_allocator=True,  # default is False
    devices=0,  # GPU device IDs to register. By default registers only GPU 0.
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 63 (python):
```python
%%time
rsc.pp.harmony_integrate(adata, key="assay", dtype=cp.float32)
```

Example 64 (unknown):
```unknown
CPU times: user 4.41 s, sys: 117 ms, total: 4.53 s
Wall time: 4.53 s
```

Example 65 (python):
```python
%%time
rsc.pp.neighbors(adata, n_neighbors=15, n_pcs=40,use_rep="X_pca_harmony",key_added="harmony")
rsc.tl.umap(adata,neighbors_key="harmony",key_added="X_umap_harmony")
rsc.tl.louvain(adata, resolution=0.6,neighbors_key="harmony",key_added="louvain_harmony")
rsc.tl.leiden(adata, resolution=0.6,neighbors_key="harmony",key_added="leiden_harmony")
```

Example 66 (unknown):
```unknown
CPU times: user 2.12 s, sys: 632 ms, total: 2.75 s
Wall time: 2.75 s
```

Example 67 (python):
```python
%%time
sc.pl.embedding(adata,basis="X_umap_harmony", color=["louvain_harmony", "leiden_harmony"], legend_loc="on data")
```

Example 68 (unknown):
```unknown
CPU times: user 1.38 s, sys: 12 ms, total: 1.39 s
Wall time: 1.39 s
```

Example 69 (python):
```python
sc.pl.embedding(adata,basis="X_umap_harmony", color=["cell_type", "assay"], ncols=1)
```

Example 70 (python):
```python
%%time
rsc.tl.tsne(adata, n_pcs=40, perplexity=30, early_exaggeration=12, learning_rate=200, use_rep="X_pca_harmony")
```

Example 71 (unknown):
```unknown
[W] [16:13:09.501768] # of Nearest Neighbors should be at least 3 * perplexity. Your results might be a bit strange...
CPU times: user 2.31 s, sys: 2.29 s, total: 4.6 s
Wall time: 4.57 s
```

Example 72 (python):
```python
sc.pl.tsne(adata, color=["cell_type", "assay"], ncols=1)
```

Example 73 (python):
```python
%%time
rsc.tl.rank_genes_groups_logreg(adata, groupby="cell_type", use_raw=False)
```

Example 74 (unknown):
```unknown
[W] [16:13:33.249025] L-BFGS: max iterations reached
[W] [16:13:33.249241] Maximum iterations reached before solver is converged. To increase model accuracy you can increase the number of iterations (max_iter) or improve the scaling of the input data.
CPU times: user 11.1 s, sys: 6.64 s, total: 17.7 s
Wall time: 17.7 s
```

Example 75 (python):
```python
sc.pl.rank_genes_groups(adata)
```

Example 76 (unknown):
```unknown
post_time = time.time()
```

Example 77 (python):
```python
print("Total Postprocessing time: %s" % (post_time - preprocess_time))
```

Example 78 (unknown):
```unknown
Total Postprocessing time: 46.12144637107849
```

Example 79 (unknown):
```unknown
neighbors_key="harmony"
```

Example 80 (python):
```python
%%time
rsc.tl.diffmap(adata,neighbors_key="harmony")
#Due to an issue with plotting in Scanpy, we need to shift the first component of the diffusion map by removing the first column:
adata.obsm["X_diffmap"] = adata.obsm["X_diffmap"][:, 1:]
```

Example 81 (unknown):
```unknown
CPU times: user 1.54 s, sys: 261 μs, total: 1.54 s
Wall time: 1.54 s
```

Example 82 (python):
```python
sc.pl.diffmap(adata, color="cell_type")
```

Example 83 (python):
```python
print("Total Processing time: %s" % (time.time() - preprocess_start))
```

Example 84 (unknown):
```unknown
Total Processing time: 57.584962129592896
```

Example 85 (python):
```python
adata.write("h5/dli_decoupler.h5ad")
```

---

## Out-of-Core Single-Cell Analysis with RAPIDS-SingleCell & Dask — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/notebooks/05_out-of-core.html

**Contents:**
- Out-of-Core Single-Cell Analysis with RAPIDS-SingleCell & Dask
- Contents
- Out-of-Core Single-Cell Analysis with RAPIDS-SingleCell & Dask#
- Initializing a Dask Cluster for Out-of-Core Computation#
  - Client
  - Cluster Info
  - LocalCUDACluster
  - Scheduler Info
  - Scheduler
  - Workers
    - Worker: 0
- Loading Large Datasets into AnnData with Dask#
- Transferring AnnData to GPU for Accelerated Computation#
- Quality Control (QC) Metrics Calculation (Requires Synchronization)#
- Filtering Cells and Genes Without Additional Computation#
- Log Normalization (Fully Lazy Execution)#
- Selecting Highly Variable Genes (Requires Synchronization)#
- Scaling Gene Expression (Requires Synchronization)#
- Principal Component Analysis (PCA) on GPU (Two-Step Synchronization Process)#

Author: Severin Dicks Copyright scverse

In this notebook, we demonstrate the out-of-core computation capabilities of rapids-singlecell using Dask. This approach allows us to analyze 1.3 million cells efficiently, even on relatively small hardware.

By leveraging Dask, we can:

Process large-scale single-cell datasets without exceeding memory limits.

Enable chunk-based execution, loading only the necessary data into memory at any time.

This method makes large-scale single-cell analysis feasible on standard hardware setups, removing barriers to working with massive datasets.

To enable out-of-core computation and parallel processing, we initialize a Dask CUDA cluster, which distributes computations across available GPU resource.

We create a local GPU cluster with the following configuration:

Client-026ba3f3-f297-11ef-9917-4a4018f16a38

Scheduler-dcff23f7-5cd0-4f16-a96b-47b66729606c

To efficiently handle large-scale single-cell datasets, we load data directly from an HDF5 (h5) or Zarr file into an AnnData object using Dask arrays. This enables lazy loading, allowing data to be processed in chunks without exceeding memory limits.

We achieve this using read_elem_as_dask, which loads the expression matrix (X) as a Dask array

Once the dataset is loaded as a Dask-backed AnnData object, we transfer it to the GPU to leverage RAPIDS-SingleCell’s accelerated processing.

We use rsc.get.anndata_to_GPU(), which efficiently moves the AnnData object to GPU memory:

Before proceeding with further analysis, we compute quality control (QC) metrics to assess dataset quality and filter out low-quality cells or genes.

We use rsc.pp.calculate_qc_metrics() to calculate key QC metrics

Although we are working with Dask-backed AnnData, this operation requires a synchronization step. This means that Dask computations must be evaluated immediately, so the process is not completely lazy like other out-of-core operations.

Instead of using sc.pp.filter_cells and sc.pp.filter_genes, we apply filtering directly using boolean indexing to avoid extra computation.

Why Use Direct Indexing Instead of Built-in Functions?

More Efficient with Dask → Avoids triggering additional computations.

Preserves Lazy Execution → Filtering is applied without forcing full dataset evaluation.

Copy is preferred → Using .copy() prevents views. Views slow down computations with Dask-backed AnnData.

Next, we apply log normalization to scale gene expression values. This step ensures that differences in sequencing depth across cells do not dominate downstream analysis.

To focus on the most informative features, we identify highly variable genes (HVGs) using the Cell Ranger method and subset the dataset accordingly.

Important Considerations:

Requires Synchronization → Computing highly variable genes triggers evaluation, meaning this step is not fully lazy when using Dask.

Copy is preferred → Using .copy() prevents views.

To standardize gene expression values, we apply feature scaling, ensuring that all genes contribute equally to downstream analysis.

Important Considerations:

Requires Synchronization → Since the input matrix is in CSR format (Compressed Sparse Row), this step forces an immediate computation, meaning it is not fully lazy like earlier transformations.

Scaling → Divides each gene’s expression values by its standard deviation.

zero_center=False → Keeps the scaled values non-centered, which is beneficial for sparse matrices and GPU acceleration.

To reduce dimensionality while preserving meaningful variation, we perform Principal Component Analysis (PCA) using GPU acceleration.

Understanding the Two-Step Synchronization in PCA:

Mandatory Synchronization for Covariance & Mean Calculation

PCA requires computing the covariance matrix and mean vector, which must be explicitly synchronized before proceeding.

This step is handled automatically within rsc.pp.pca().

Finalizing the Transformation with .compute()

After computing the principal components, the data remains lazy (Dask CuPy array).

Calling .compute() on adata.obsm["X_pca"] performs the final transformation, projecting the data onto the computed PCs and materializing the result as a fully computed CuPy array.

The first synchronization (covariance & mean) ensures the PCA model is ready.

The second synchronization (compute()) ensures that the transformed data is fully realized for downstream analyses like clustering and UMAP.

Spatial Autocorrelation in Spatial Data

Multi-GPU Showcase with persist

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import dask
import time


from dask_cuda import LocalCUDACluster
from dask.distributed import Client
```

Example 2 (python):
```python
import rmm
import cupy as cp

from rmm.allocators.cupy import rmm_cupy_allocator
```

Example 3 (unknown):
```unknown
%%time
cluster = LocalCUDACluster(CUDA_VISIBLE_DEVICES="0", threads_per_worker=30)

client = Client(cluster)

client
```

Example 4 (unknown):
```unknown
CPU times: user 467 ms, sys: 227 ms, total: 694 ms
Wall time: 9.88 s
```

Example 5 (python):
```python
import rapids_singlecell as rsc
import anndata as ad
```

Example 6 (unknown):
```unknown
read_elem_as_dask
```

Example 7 (python):
```python
from packaging.version import parse as parse_version

if parse_version(ad.__version__) < parse_version("0.12.0rc1"):
    from anndata.experimental import read_elem_as_dask as read_dask
else:
    from anndata.experimental import read_elem_lazy as read_dask

import zarr

SPARSE_CHUNK_SIZE = 20_000
#data_pth = "zarr/cell_atlas.zarr" #11Million Cells
data_pth = "zarr/nvidia_1.3M.zarr" #1.3Million Cells

f = zarr.open(data_pth)
X = f["X"]
shape = X.attrs["shape"]
adata = ad.AnnData(
    X = read_dask(X, (SPARSE_CHUNK_SIZE, shape[1])),
    obs = ad.io.read_elem(f["obs"]),
    var = ad.io.read_elem(f["var"])
)
```

Example 8 (python):
```python
rsc.get.anndata_to_GPU()
```

Example 9 (python):
```python
rsc.get.anndata_to_GPU(adata)
```

Example 10 (python):
```python
rsc.pp.calculate_qc_metrics()
```

Example 11 (python):
```python
%%time
rsc.pp.calculate_qc_metrics(adata)
```

Example 12 (unknown):
```unknown
CPU times: user 681 ms, sys: 187 ms, total: 868 ms
Wall time: 26 s
```

Example 13 (python):
```python
sc.pp.filter_cells
```

Example 14 (python):
```python
sc.pp.filter_genes
```

Example 15 (python):
```python
adata = adata[(adata.obs["n_genes_by_counts"]<=10000) 
            & (adata.obs["n_genes_by_counts"]>=200)].copy()
```

Example 16 (python):
```python
%%time
rsc.pp.normalize_total(adata,target_sum = 10000)
rsc.pp.log1p(adata)
```

Example 17 (unknown):
```unknown
CPU times: user 4.37 ms, sys: 220 μs, total: 4.59 ms
Wall time: 4.16 ms
```

Example 18 (python):
```python
%%time
rsc.pp.highly_variable_genes(adata,n_top_genes=5000, flavor="cell_ranger")
adata = adata[:,adata.var.highly_variable].copy()
```

Example 19 (unknown):
```unknown
CPU times: user 282 ms, sys: 26.6 ms, total: 308 ms
Wall time: 1.76 s
```

Example 20 (python):
```python
%%time
rsc.pp.scale(adata, zero_center= False)
```

Example 21 (unknown):
```unknown
CPU times: user 247 ms, sys: 21.7 ms, total: 269 ms
Wall time: 1.76 s
```

Example 22 (python):
```python
rsc.pp.pca()
```

Example 23 (python):
```python
adata.obsm["X_pca"]
```

Example 24 (python):
```python
%%time
rsc.pp.pca(adata, n_comps = 100,mask_var=None)
adata.obsm["X_pca"]=adata.obsm["X_pca"].compute()
```

Example 25 (unknown):
```unknown
CPU times: user 1.08 s, sys: 757 ms, total: 1.83 s
Wall time: 4.05 s
```

---

## rapids_singlecell.get.anndata_to_CPU — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.get.anndata_to_CPU.html

**Contents:**
- rapids_singlecell.get.anndata_to_CPU
- Contents
- rapids_singlecell.get.anndata_to_CPU#

Transfers matrices and arrays from the GPU

Layer to use as input instead of X. If None, X is used.

If True, move all GPU based arrays and matrices to the host memory

Whether to return a copy or update adata.

Updates adata inplace or returns an updated copy

rapids_singlecell.get.anndata_to_GPU

rapids_singlecell.get.X_to_GPU

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata_to_CPU()
```

Example 2 (unknown):
```unknown
anndata_to_CPU()
```

---

## Memory Management — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_MM.html

**Contents:**
- Memory Management
- Contents
- Memory Management#
- Quick start#
- Managed Memory#
- Pool Allocator#
- Best Practices#
  - Troubleshooting#
- Further Reading#
- System requirements and limits#

In rapids-singlecell, efficient memory management is crucial for handling large-scale datasets. This is facilitated by the integration of the RAPIDS Memory Manager (rmm). rmm is automatically invoked upon importing rapids-singlecell, modifying the default allocator for cupy. Integrating rmm with rapids-singlecell slightly modifies the execution speed of cupy. This change typically results in a minimal performance trade-off. However, it’s crucial to be aware that certain specific functions, like harmony_integrate(), might experience a more significant impact on performance efficiency due to this integration. Users can overwrite the default behavior with rmm.reinitialize().

Pick one mode based on your dataset and hardware:

If your data fits in GPU VRAM: use the pool allocator for speed → see Pool Allocator.

If your data is larger than VRAM: use managed memory to spill to host RAM → see Managed Memory.

Why not both? Pool allocation and managed memory target different trade-offs. Pooling assumes you keep data in VRAM and optimizes allocation speed. Managed memory assumes you will exceed VRAM and optimizes for correctness by spilling to host RAM. Combining both can negate benefits and increase fragmentation, so choose one.

Purpose: use datasets larger than GPU VRAM by spilling to host RAM.

How it works: VRAM oversubscription; data migrates between GPU and host as needed.

Trade-off: slower than fully-in-VRAM; slowdown grows with how much you spill.

Good for: very large datasets that otherwise OOM; exploratory or batch runs where correctness matters more than peak speed.

Purpose: speed up allocations and reduce fragmentation when data fits in VRAM.

How it works: pre-allocates a pool; subsequent allocations come from the pool.

Trade-off: keeps memory reserved; needs sufficient VRAM.

Good for: allocation-heavy steps (e.g., neighbor graphs, harmony integration) and repeated runs.

To achieve optimal memory management in rapids-singlecell, consider the following guidelines:

Large-scale Data Analysis: Utilize managed_memory for datasets exceeding your VRAM’s capacity, keeping in mind the potential performance penalties.

Performance-Critical Operations: Choose pool_allocator when speed is critical and sufficient VRAM is available.

Do not enable both together: Pooling prefers staying in VRAM; managed memory prefers spilling when needed. Mixing them can lead to unexpected performance and memory fragmentation.

CUDA out-of-memory (OOM) while using the pool allocator → switch to Managed Memory or reduce dataset size.

Very slow runtime with managed memory → reduce oversubscription or switch back to Pool Allocator if VRAM allows.

For a more in-depth understanding of rmm and its functionalities, refer to the RAPIDS Memory Manager documentation.

rapids-singlecell performs most computations on the GPU. Ensure your system has a CUDA-capable GPU with sufficient VRAM for your datasets.

With an RTX 3090, analyzing around 200,000 cells is typically feasible.

With an A100 80GB, analyses with 1,000,000+ cells are possible.

For larger datasets, use rmm managed memory to oversubscribe GPU memory to host RAM (similar to SWAP). This may introduce a performance penalty but can still outperform CPU-only runs. See the Managed Memory section above for how to enable it.

Limit note: For GPU-backed AnnData, the upper limit is governed by the sparse matrix .nnz value of 2**31-1 (2,147,483,647). This is due to the maximum indptr size currently supported by cupy for sparse matrices.

rapids_singlecell.get.X_to_CPU

Out-of-core with Dask (GPU)

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
rapids-singlecell
```

Example 2 (unknown):
```unknown
rapids-singlecell
```

Example 3 (unknown):
```unknown
harmony_integrate()
```

Example 4 (unknown):
```unknown
rmm.reinitialize()
```

Example 5 (python):
```python
# Enable `managed_memory`
import rmm
import cupy as cp
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(managed_memory=True, pool_allocator=False)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 6 (python):
```python
# Enable `pool_allocator`
import rmm
import cupy as cp
from rmm.allocators.cupy import rmm_cupy_allocator
rmm.reinitialize(
    managed_memory=False,
    pool_allocator=True,
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 7 (unknown):
```unknown
managed_memory
```

Example 8 (unknown):
```unknown
pool_allocator
```

---

## rapids_singlecell.dcg.ulm — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.dcg.ulm.html

**Contents:**
- rapids_singlecell.dcg.ulm
- Contents
- rapids_singlecell.dcg.ulm#

Univariate Linear Model (ULM).

This approach uses the molecular features from one observation as the population of samples and it fits a linear model with a single covariate, which is the feature weights of a set \(F\).

\(y_i\) is the observed feature statistic (e.g. gene expression, \(log_{2}FC\), etc.) for feature \(i\)

\(x_i\) is the weight of feature \(i\) in feature set \(F\). For unweighted sets, membership in the set is indicated by 1, and non-membership by 0.

\(\beta_0\) is the intercept

\(\beta_1\) is the slope coefficient

\(\varepsilon\) is the error term for feature \(i\)

The enrichment score \(ES\) is then calculated as the t-value of the slope coefficient.

\(t_{\beta_1}\) is the t-value of the slope

\(\mathrm{SE}(\hat{\beta}_1)\) is the standard error of the slope

Next, \(p_{value}\) are obtained by evaluating the two-sided survival function (\(sf\)) of the Student’s t-distribution.

Finally, the obtained \(p_{value}\) are adjusted by Benjamini-Hochberg correction.

AnnData instance, DataFrame or tuple of [matrix, samples, features].

Dataframe in long format. Must include source and target columns, and optionally a weight column.

Minimum number of targets per source. Sources with fewer targets will be removed.

Layer key name of an anndata.AnnData instance.

Whether to use the .raw attribute of anndata.AnnData.

Whether to remove empty observations (rows) or features (columns).

For large datasets in sparse format, this parameter controls how many observations are processed at once. Increasing this value speeds up computation but uses more memory.

Whether to display progress messages and additional execution details.

Whether to pre-load the data into memory. If True, the data will be pre-loaded into memory before processing.

Whether to use GPU for adjusting p-values.

Whether to return the t-value (tval=True) the coefficient of the fitted model (tval=False).

Enrichment scores \(ES\) and, if applicable, adjusted \(p_{value}\) by Benjamini-Hochberg.

rapids_singlecell.dcg.mlm

rapids_singlecell.dcg.aucell

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata.AnnData
```

Example 2 (unknown):
```unknown
anndata.AnnData
```

Example 3 (python):
```python
import decoupler as dc

adata, net = dc.ds.toy()
rsc.dcg.ulm(adata, net, tmin=3)
```

---

## rapids_singlecell.pp.neighbors — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.neighbors.html

**Contents:**
- rapids_singlecell.pp.neighbors
- Contents
- rapids_singlecell.pp.neighbors#

Compute a neighborhood graph of observations with cuml.

The neighbor search efficiency of this heavily relies on cuml, which also provides a method for estimating connectivities of data points - the connectivity of the manifold.

Annotated data matrix.

The size of local neighborhood (in terms of number of neighboring data points) used for manifold approximation. Larger values result in more global views of the manifold, while smaller values result in more local data being preserved. In general values should be in the range 2 to 100.

Use this many PCs. If n_pcs==0 use .X if use_rep is None.

Use the indicated representation. 'X' or any key for .obsm is valid. If None, the representation is chosen automatically: For .n_vars < 50, .X is used, otherwise 'X_pca' is used. If 'X_pca' is not present, it’s computed with default parameters or n_pcs if present.

The query algorithm to use. Valid options are: 'brute'Brute-force search that computes distances to all data points, guaranteeing exact results. 'ivfflat'Uses inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells. 'ivfpq'Combines inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation. 'cagra'Employs the Compressed, Accurate Graph-based search to quickly find nearest neighbors by traversing a graph structure. 'nn_descent'Uses the NN-descent algorithm to approximate the k-nearest neighbors. Note: Performance may be degraded when Dask is active. 'all_neighbors'Uses the all-neighbors algorithm to approximate the k-nearest neighbors. Note: Performance may be degraded when Dask is active and algorithm is nn_descent. 'mg_ivfflat'Uses the Multi-GPU inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells. 'mg_ivfpq'Combines Multi-GPU inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation. Please ensure that the chosen algorithm is compatible with your dataset and the specific requirements of your search problem.

Brute-force search that computes distances to all data points, guaranteeing exact results.

Uses inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells.

Combines inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation.

Employs the Compressed, Accurate Graph-based search to quickly find nearest neighbors by traversing a graph structure.

Uses the NN-descent algorithm to approximate the k-nearest neighbors. Note: Performance may be degraded when Dask is active.

Uses the all-neighbors algorithm to approximate the k-nearest neighbors. Note: Performance may be degraded when Dask is active and algorithm is nn_descent.

Uses the Multi-GPU inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells.

Combines Multi-GPU inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation.

Please ensure that the chosen algorithm is compatible with your dataset and the specific requirements of your search problem.

A known metric’s name or a callable that returns a distance.

Options for the metric.

Options for the algorithm. For ivfflat and ivfpq algorithms, the following parameters can be specified: ’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)). ’n_probes’: Number of lists to probe during search. Default is 20. Higher values increase accuracy but reduce speed. For nn_descent algorithm, the following parameters can be specified: ’intermediate_graph_degree’: The degree of the intermediate graph. Default is None. It is recommended to set it to >= 1.5 * n_neighbors. For all_neighbors algorithm, the following parameters can be specified: ’algo’: The algorithm to use. Valid options are: ‘ivf_pq’ and ‘nn_descent’. Default is ‘nn_descent’. ’n_clusters’: Number of clusters/batches to partition the dataset into (> overlap_factor). Default is number of GPUs. ’overlap_factor’: Number of clusters each point is assigned to (must be < n_clusters). Default is 1. ’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)). Only available for ivf_pq algorithm. ’intermediate_graph_degree’: The degree of the intermediate graph. Default is None. It is recommended to set it to >= 1.5 * n_neighbors. Only available for nn_descent algorithm. For mg_ivfflat and mg_ivfpq algorithms, the following parameters can be specified: ’distribution_mode’: The distribution mode to use. Valid options are: ‘replicated’ and ‘shared’. Default is ‘replicated’. ’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)). ’n_probes’: Number of lists to probe during search. Default is 20. Higher values increase accuracy but reduce speed.

Options for the algorithm. For ivfflat and ivfpq algorithms, the following parameters can be specified:

’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)).

’n_probes’: Number of lists to probe during search. Default is 20. Higher values

increase accuracy but reduce speed.

For nn_descent algorithm, the following parameters can be specified:

’intermediate_graph_degree’: The degree of the intermediate graph. Default is None.

It is recommended to set it to >= 1.5 * n_neighbors.

For all_neighbors algorithm, the following parameters can be specified:

’algo’: The algorithm to use. Valid options are: ‘ivf_pq’ and ‘nn_descent’. Default is ‘nn_descent’.

’n_clusters’: Number of clusters/batches to partition the dataset into (> overlap_factor). Default is number of GPUs.

’overlap_factor’: Number of clusters each point is assigned to (must be < n_clusters). Default is 1.

’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)). Only available for ivf_pq algorithm.

’intermediate_graph_degree’: The degree of the intermediate graph. Default is None. It is recommended to set it to >= 1.5 * n_neighbors. Only available for nn_descent algorithm.

For mg_ivfflat and mg_ivfpq algorithms, the following parameters can be specified:

’distribution_mode’: The distribution mode to use. Valid options are: ‘replicated’ and ‘shared’. Default is ‘replicated’.

’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)).

’n_probes’: Number of lists to probe during search. Default is 20. Higher values

increase accuracy but reduce speed.

If not specified, the neighbors data is stored in .uns[‘neighbors’], distances and connectivities are stored in .obsp[‘distances’] and .obsp[‘connectivities’] respectively. If specified, the neighbors data is added to .uns[key_added], distances are stored in .obsp[key_added+’_distances’] and connectivities in .obsp[key_added+’_connectivities’].

Return a copy instead of writing to adata.

Depending on copy, updates or returns adata with the following: See key_added parameter description for the storage path of connectivities and distances. connectivitiessparse matrix of dtype float32.Weighted adjacency matrix of the neighborhood graph of data points. Weights should be interpreted as connectivities. distancessparse matrix of dtype float32.Instead of decaying weights, this stores distances for each pair of neighbors.

Depending on copy, updates or returns adata with the following:

See key_added parameter description for the storage path of connectivities and distances.

Weighted adjacency matrix of the neighborhood graph of data points. Weights should be interpreted as connectivities.

Instead of decaying weights, this stores distances for each pair of neighbors.

rapids_singlecell.pp.scrublet_simulate_doublets

rapids_singlecell.pp.bbknn

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
neighbors()
```

Example 2 (unknown):
```unknown
use_rep is None
```

Example 3 (unknown):
```unknown
RandomState
```

Example 4 (unknown):
```unknown
'nn_descent'
```

Example 5 (unknown):
```unknown
'all_neighbors'
```

Example 6 (unknown):
```unknown
'mg_ivfflat'
```

Example 7 (unknown):
```unknown
'nn_descent'
```

Example 8 (unknown):
```unknown
'all_neighbors'
```

Example 9 (unknown):
```unknown
'mg_ivfflat'
```

Example 10 (unknown):
```unknown
'chebyshev'
```

Example 11 (unknown):
```unknown
'manhattan'
```

Example 12 (unknown):
```unknown
'correlation'
```

Example 13 (unknown):
```unknown
'inner_product'
```

Example 14 (unknown):
```unknown
'euclidean'
```

Example 15 (unknown):
```unknown
'minkowski'
```

Example 16 (unknown):
```unknown
'jensenshannon'
```

Example 17 (unknown):
```unknown
'cityblock'
```

Example 18 (unknown):
```unknown
'haversine'
```

Example 19 (unknown):
```unknown
'sqeuclidean'
```

Example 20 (unknown):
```unknown
'chebyshev'
```

Example 21 (unknown):
```unknown
'cityblock'
```

Example 22 (unknown):
```unknown
'euclidean'
```

Example 23 (unknown):
```unknown
'hellinger'
```

Example 24 (unknown):
```unknown
'inner_product'
```

Example 25 (unknown):
```unknown
'manhattan'
```

Example 26 (unknown):
```unknown
'minkowski'
```

Example 27 (unknown):
```unknown
'euclidean'
```

Example 28 (unknown):
```unknown
mappingproxy({})
```

Example 29 (unknown):
```unknown
mappingproxy({})
```

Example 30 (unknown):
```unknown
>= 1.5 * n_neighbors
```

Example 31 (unknown):
```unknown
all_neighbors
```

Example 32 (unknown):
```unknown
>= 1.5 * n_neighbors
```

Example 33 (unknown):
```unknown
neighbors()
```

---

## Spatial Autocorrelation in Spatial Data — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_notebooks_04_spatial_autocorr.html

**Contents:**
- Spatial Autocorrelation in Spatial Data
- Contents
- Spatial Autocorrelation in Spatial Data#
- Constructing a Spatial Graph#
- Moran’s I#
- Geary’s C#

Author: Severin Dicks Copyright scverse

In this notebook, we explore spatial autocorrelation metrics, specifically Moran’s I and Geary’s C, to assess the spatial organization of gene expression patterns.

We demonstrate how to compute these metrics using Squidpy and rapids-singlecell, highlighting their application in detecting spatially structured genes within tissue sections.

Spatial autocorrelation helps reveal biological patterns such as niche-specific expression and spatial gradients, providing insights into tissue architecture.

Before computing spatial autocorrelation, we first need to build a spatial neighbors graph, which defines spatial relationships between cells or tissue spots.

We use Squidpy to compute the graph based on spatial coordinates stored in adata.obsm["spatial"]

To assess spatial structure in gene expression, we compute spatial autocorrelation, which measures how gene expression levels are spatially distributed across tissue sections.

18078 rows × 9 columns

In addition to Moran’s I, we compute Geary’s C, another spatial autocorrelation metric. While Moran’s I captures global spatial structure, Geary’s C is more sensitive to local differences, highlighting regions with abrupt expression changes.

use_sparse=True Enables sparse computation, preventing full matrix densification. This optimization is handled efficiently in the GPU kernel, significantly reducing memory usage. Moran’s I also supports use_sparse=True, allowing for efficient computation on large datasets.

18078 rows × 9 columns

To explore spatial patterns in gene expression, we use Squidpy’s spatial scatter plot, which overlays expression values onto the spatial coordinates of cells or tissue spots.

We visualize the expression of Mbp (myelin-associated) and Nrgn (neuronal marker):

Pearson Residues Example

Out-of-Core Single-Cell Analysis with RAPIDS-SingleCell & Dask

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import squidpy as sq
import rapids_singlecell as rsc
import cupy as cp
```

Example 2 (python):
```python
import rmm
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(
    managed_memory=False,  # Allows oversubscription
    pool_allocator=True,  # default is False
    devices=0,  # GPU device IDs to register. By default registers only GPU 0.
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 3 (python):
```python
adata = sq.datasets.visium_hne_adata()
```

Example 4 (python):
```python
adata.obsm["spatial"]
```

Example 5 (python):
```python
%%time
sq.gr.spatial_neighbors(adata)
```

Example 6 (unknown):
```unknown
CPU times: user 6 ms, sys: 89 μs, total: 6.08 ms
Wall time: 5.42 ms
```

Example 7 (python):
```python
genes = adata.var_names
```

Example 8 (python):
```python
%%time
rsc.gr.spatial_autocorr(adata, mode="moran", genes=genes, n_perms=100, use_sparse=False)
```

Example 9 (unknown):
```unknown
CPU times: user 396 ms, sys: 142 ms, total: 538 ms
Wall time: 533 ms
```

Example 10 (python):
```python
adata.uns["moranI"]
```

Example 11 (unknown):
```unknown
use_sparse=True
```

Example 12 (python):
```python
%%time
rsc.gr.spatial_autocorr(adata, mode="geary", genes=genes, n_perms=100, use_sparse=True)
```

Example 13 (unknown):
```unknown
CPU times: user 527 ms, sys: 40 ms, total: 567 ms
Wall time: 562 ms
```

Example 14 (python):
```python
adata.uns["gearyC"]
```

Example 15 (python):
```python
sq.pl.spatial_scatter(adata, color=["Mbp", "Nrgn"])
```

---

## rapids_singlecell.dcg.zscore — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.dcg.zscore.html

**Contents:**
- rapids_singlecell.dcg.zscore
- Contents
- rapids_singlecell.dcg.zscore#

Z-score (ZSCORE) :cite:`zscore`.

This approach computes the mean value of the molecular features for known targets, optionally subtracts the overall mean of all measured features, and normalizes the result by the standard deviation of all features and the square root of the number of targets.

This formulation was originally introduced in KSEA, which explicitly includes the subtraction of the global mean to compute the enrichment score \(ES\).

\(\mu_s\) is the mean of targets

\(\mu_p\) is the mean of all features

\(m\) is the number of targets

\(\sigma\) is the standard deviation of all features

However, in the RoKAI implementation, this global mean subtraction was omitted.

A two-sided \(p_{value}\) is then calculated from the consensus score using the survival function \(sf\) of the standard normal distribution.

Finally, the obtained \(p_{value}\) are adjusted by Benjamini-Hochberg correction.

AnnData instance, DataFrame or tuple of [matrix, samples, features].

Dataframe in long format. Must include source and target columns, and optionally a weight column.

Minimum number of targets per source. Sources with fewer targets will be removed.

Layer key name of an anndata.AnnData instance.

Whether to use the .raw attribute of anndata.AnnData.

Whether to remove empty observations (rows) or features (columns).

For large datasets in sparse format, this parameter controls how many observations are processed at once. Increasing this value speeds up computation but uses more memory.

Whether to display progress messages and additional execution details.

Whether to pre-load the data into memory. If True, the data will be pre-loaded into memory before processing.

Whether to use GPU for adjusting p-values.

Which flavor to use when calculating the z-score, either KSEA or RoKAI.

Enrichment scores \(ES\) and, if applicable, adjusted \(p_{value}\) by Benjamini-Hochberg.

rapids_singlecell.dcg.waggr

Get object from AnnData: get

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata.AnnData
```

Example 2 (unknown):
```unknown
anndata.AnnData
```

Example 3 (python):
```python
import decoupler as dc

adata, net = dc.ds.toy()
rsc.dcg.zscore(adata, net, tmin=3)
```

---

## Memory Management — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/MM.html

**Contents:**
- Memory Management
- Contents
- Memory Management#
- Quick start#
- Managed Memory#
- Pool Allocator#
- Best Practices#
  - Troubleshooting#
- Further Reading#
- System requirements and limits#

In rapids-singlecell, efficient memory management is crucial for handling large-scale datasets. This is facilitated by the integration of the RAPIDS Memory Manager (rmm). rmm is automatically invoked upon importing rapids-singlecell, modifying the default allocator for cupy. Integrating rmm with rapids-singlecell slightly modifies the execution speed of cupy. This change typically results in a minimal performance trade-off. However, it’s crucial to be aware that certain specific functions, like harmony_integrate(), might experience a more significant impact on performance efficiency due to this integration. Users can overwrite the default behavior with rmm.reinitialize().

Pick one mode based on your dataset and hardware:

If your data fits in GPU VRAM: use the pool allocator for speed → see Pool Allocator.

If your data is larger than VRAM: use managed memory to spill to host RAM → see Managed Memory.

Why not both? Pool allocation and managed memory target different trade-offs. Pooling assumes you keep data in VRAM and optimizes allocation speed. Managed memory assumes you will exceed VRAM and optimizes for correctness by spilling to host RAM. Combining both can negate benefits and increase fragmentation, so choose one.

Purpose: use datasets larger than GPU VRAM by spilling to host RAM.

How it works: VRAM oversubscription; data migrates between GPU and host as needed.

Trade-off: slower than fully-in-VRAM; slowdown grows with how much you spill.

Good for: very large datasets that otherwise OOM; exploratory or batch runs where correctness matters more than peak speed.

Purpose: speed up allocations and reduce fragmentation when data fits in VRAM.

How it works: pre-allocates a pool; subsequent allocations come from the pool.

Trade-off: keeps memory reserved; needs sufficient VRAM.

Good for: allocation-heavy steps (e.g., neighbor graphs, harmony integration) and repeated runs.

To achieve optimal memory management in rapids-singlecell, consider the following guidelines:

Large-scale Data Analysis: Utilize managed_memory for datasets exceeding your VRAM’s capacity, keeping in mind the potential performance penalties.

Performance-Critical Operations: Choose pool_allocator when speed is critical and sufficient VRAM is available.

Do not enable both together: Pooling prefers staying in VRAM; managed memory prefers spilling when needed. Mixing them can lead to unexpected performance and memory fragmentation.

CUDA out-of-memory (OOM) while using the pool allocator → switch to Managed Memory or reduce dataset size.

Very slow runtime with managed memory → reduce oversubscription or switch back to Pool Allocator if VRAM allows.

For a more in-depth understanding of rmm and its functionalities, refer to the RAPIDS Memory Manager documentation.

rapids-singlecell performs most computations on the GPU. Ensure your system has a CUDA-capable GPU with sufficient VRAM for your datasets.

With an RTX 3090, analyzing around 200,000 cells is typically feasible.

With an A100 80GB, analyses with 1,000,000+ cells are possible.

For larger datasets, use rmm managed memory to oversubscribe GPU memory to host RAM (similar to SWAP). This may introduce a performance penalty but can still outperform CPU-only runs. See the Managed Memory section above for how to enable it.

Limit note: For GPU-backed AnnData, the upper limit is governed by the sparse matrix .nnz value of 2**31-1 (2,147,483,647). This is due to the maximum indptr size currently supported by cupy for sparse matrices.

rapids_singlecell.get.X_to_CPU

Out-of-core with Dask (GPU)

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
rapids-singlecell
```

Example 2 (unknown):
```unknown
rapids-singlecell
```

Example 3 (unknown):
```unknown
harmony_integrate()
```

Example 4 (unknown):
```unknown
rmm.reinitialize()
```

Example 5 (python):
```python
# Enable `managed_memory`
import rmm
import cupy as cp
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(managed_memory=True, pool_allocator=False)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 6 (python):
```python
# Enable `pool_allocator`
import rmm
import cupy as cp
from rmm.allocators.cupy import rmm_cupy_allocator
rmm.reinitialize(
    managed_memory=False,
    pool_allocator=True,
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 7 (unknown):
```unknown
managed_memory
```

Example 8 (unknown):
```unknown
pool_allocator
```

---

## rapids_singlecell.pp.filter_highly_variable — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.filter_highly_variable.html

**Contents:**
- rapids_singlecell.pp.filter_highly_variable
- Contents
- rapids_singlecell.pp.filter_highly_variable#

Filters the AnnData object for highly_variable genes. Run highly_varible_genes first.

updates AnnData object to only contain highly variable genes.

rapids_singlecell.pp.flag_gene_family

rapids_singlecell.pp.harmony_integrate

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
filter_highly_variable()
```

Example 2 (unknown):
```unknown
filter_highly_variable()
```

---

## rapids_singlecell.pp.pca — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.pca.html

**Contents:**
- rapids_singlecell.pp.pca
- Contents
- rapids_singlecell.pp.pca#

Performs PCA using the cuml decomposition function.

Number of principal components to compute. Defaults to 50, or 1 - minimum dimension size of selected representation

If provided, use adata.layers[layer] for expression values instead of adata.X.

If True, compute standard PCA from covariance matrix. If False, omit zero-centering variables

Solver to use for the PCA computation. Must be one of {‘full’, ‘jacobi’, ‘auto’, ‘covariance_eigh’}. Defaults to ‘auto’. Sparse matrices will always use 'covariance_eigh'. 'covariance_eigh'Classic eigendecomposition of the covariance matrix, suited for tall-and-skinny matrices. Works with dask, array must be CSR or dense and chunked as (N, adata.shape[1]). 'full'From cuml for dense arrays uses a eigendecomposition of the covariance matrix then discards components. 'jacobi'From cuml for dense arrays. Jacobi is much faster as it iteratively corrects, but is less accurate. 'auto'Automatically chooses the best solver based on the shape of the data matrix. Will choose 'covariance_eigh' for dense dask arrays.

Solver to use for the PCA computation. Must be one of {‘full’, ‘jacobi’, ‘auto’, ‘covariance_eigh’}. Defaults to ‘auto’. Sparse matrices will always use 'covariance_eigh'.

Classic eigendecomposition of the covariance matrix, suited for tall-and-skinny matrices. Works with dask, array must be CSR or dense and chunked as (N, adata.shape[1]).

From cuml for dense arrays uses a eigendecomposition of the covariance matrix then discards components.

From cuml for dense arrays. Jacobi is much faster as it iteratively corrects, but is less accurate.

Automatically chooses the best solver based on the shape of the data matrix. Will choose 'covariance_eigh' for dense dask arrays.

Change to use different initial states for the optimization.

Mask to use for the PCA computation. If None, all variables are used. If np.ndarray, use the provided mask. If str, use the mask stored in adata.var[mask_var].

Whether to use highly variable genes only, stored in .var['highly_variable']. By default uses them if they have been determined beforehand.

Numpy data type string to which to convert the result.

If True, perform an incremental PCA on segments of chunk_size. The incremental PCA automatically zero centers and ignores settings of random_seed and svd_solver. If False, perform a full PCA.

Number of observations to include in each chunk. Required if chunked=True was passed.

If not specified, the embedding is stored as obsm['X_pca'], the loadings as varm['PCs'], and the the parameters in uns['pca']. If specified, the embedding is stored as obsm[key_added], the loadings as varm[key_added], and the the parameters in uns[key_added].

Whether to return a copy or update adata.

adds fields to adata: .obsm['X_pca' | key_added]PCA representation of data. .varm['PCs' | key_added]The principal components containing the loadings. .uns['pca' | key_added]['variance_ratio']Ratio of explained variance. .uns['pca' | key_added]['variance']Explained variance, equivalent to the eigenvalues of the covariance matrix.

adds fields to adata:

PCA representation of data.

The principal components containing the loadings.

Ratio of explained variance.

Explained variance, equivalent to the eigenvalues of the covariance matrix.

rapids_singlecell.pp.scale

rapids_singlecell.pp.normalize_pearson_residuals

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
adata.layers[layer]
```

Example 2 (unknown):
```unknown
'covariance_eigh'
```

Example 3 (unknown):
```unknown
'covariance_eigh'
```

Example 4 (python):
```python
(N, adata.shape[1])
```

Example 5 (unknown):
```unknown
'covariance_eigh'
```

Example 6 (python):
```python
adata.var[mask_var]
```

Example 7 (unknown):
```unknown
.var['highly_variable']
```

Example 8 (unknown):
```unknown
random_seed
```

Example 9 (unknown):
```unknown
chunked=True
```

Example 10 (unknown):
```unknown
[key_added]
```

Example 11 (unknown):
```unknown
[key_added]
```

Example 12 (unknown):
```unknown
[key_added]
```

Example 13 (unknown):
```unknown
.obsm['X_pca' | key_added]
```

Example 14 (unknown):
```unknown
.varm['PCs' | key_added]
```

Example 15 (unknown):
```unknown
.uns['pca' | key_added]['variance_ratio']
```

Example 16 (unknown):
```unknown
.uns['pca' | key_added]['variance']
```

---

## rapids_singlecell.get.aggregate — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.get.aggregate.html

**Contents:**
- rapids_singlecell.get.aggregate
- Contents
- rapids_singlecell.get.aggregate#

Aggregate data matrix based on some categorical grouping.

This function is useful for pseudobulking as well as plotting.

Aggregation to perform is specified by func, which can be a single metric or a list of metrics. Each metric is computed over the group and results in a new layer in the output AnnData object.

If none of layer, obsm, or varm are passed in, X will be used for aggregation data. If func only has length 1 or is just an AggType, then aggregation data is written to X. Otherwise, it is written to layers or xxxm as appropriate for the dimensions of the aggregation data.

AnnData to be aggregated.

Key of the column to be grouped-by.

Axis on which to find group by column.

Boolean mask (or key to column containing mask) to apply along the axis.

Degrees of freedom for variance. Defaults to 1.

If not None, key for aggregation data.

If not None, key for aggregation data.

If not None, key for aggregation data.

Whether to return a sparse matrix. Only works for sparse input data.

Calculating mean expression and number of nonzero entries per cluster:

We can group over multiple columns:

Note that this filters out any combination of groups that wasn’t present in the original data.

Get object from AnnData: get

rapids_singlecell.get.anndata_to_GPU

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
aggregate()
```

Example 2 (unknown):
```unknown
'count_nonzero'
```

Example 3 (unknown):
```unknown
'count_nonzero'
```

Example 4 (python):
```python
>>> import scanpy as sc, pandas as pd
>>> import rapids_singlecell as rsc
>>> pbmc = sc.datasets.pbmc3k_processed().raw.to_adata()
>>> rsc.get.anndata_to_GPU(pbmc)
>>> pbmc.shape
(2638, 13714)
>>> aggregated = rsc.get.aggregate(pbmc, by="louvain", func=["mean", "count_nonzero"])
>>> aggregated
AnnData object with n_obs × n_vars = 8 × 13714
    obs: 'louvain'
    var: 'n_cells'
    layers: 'mean', 'count_nonzero'
```

Example 5 (python):
```python
>>> pbmc.obs["percent_mito_binned"] = pd.cut(pbmc.obs["percent_mito"], bins=5)
>>> rsc.get.aggregate(pbmc, by=["louvain", "percent_mito_binned"], func=["mean", "count_nonzero"])
AnnData object with n_obs × n_vars = 40 × 13714
    obs: 'louvain', 'percent_mito_binned'
    var: 'n_cells'
    layers: 'mean', 'count_nonzero'
```

Example 6 (unknown):
```unknown
aggregate()
```

---

## rapids_singlecell.tl.tsne — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.tl.tsne.html

**Contents:**
- rapids_singlecell.tl.tsne
- Contents
- rapids_singlecell.tl.tsne#

Performs t-distributed stochastic neighborhood embedding (tSNE) using cuml library.

Annotated data matrix.

Use this many PCs. If n_pcs==0 use .X if use_rep is None.

Use the indicated representation. 'X' or any key for .obsm is valid. If None, the representation is chosen automatically: For .n_vars < 50, .X is used, otherwise 'X_pca' is used. If 'X_pca' is not present, it’s computed with default parameters or n_pcs if present.

The perplexity is related to the number of nearest neighbors that is used in other manifold learning algorithms. Larger datasets usually require a larger perplexity. Consider selecting a value between 5 and 50. The choice is not extremely critical since t-SNE is quite insensitive to this parameter.

Controls how tight natural clusters in the original space are in the embedded space and how much space will be between them. For larger values, the space between natural clusters will be larger in the embedded space. Again, the choice of this parameter is not very critical. If the cost function increases during initial optimization, the early exaggeration factor or the learning rate might be too high.

Note that the R-package “Rtsne” and cuML uses a default of 200. The learning rate can be a critical parameter. It should be between 100 and 1000. If the cost function increases during initial optimization, the early exaggeration factor or the learning rate might be too high. If the cost function gets stuck in a bad local minimum increasing the learning rate helps sometimes.

‘barnes_hut’ and ‘fft’ are fast approximations. ‘exact’ is more accurate but slower.

Distance metric to use. Supported distances are [‘l1, ‘cityblock’, ‘manhattan’, ‘euclidean’, ‘l2’, ‘sqeuclidean’, ‘minkowski’, ‘chebyshev’, ‘cosine’, ‘correlation’]

If not specified, the embedding is stored as obsm['X_tsne'] and the the parameters in uns['tsne']. If specified, the embedding is stored as obsm[key_added] and the the parameters in uns[key_added].

Return a copy instead of writing to adata.

Depending on copy, returns or updates adata with the following fields. adata.obsm['X_tsne' | key_added]ndarray (dtype float)tSNE coordinates of data. adata.uns['tsne' | key_added]['params']dicttSNE parameters perplexity, early_exaggeration, learning_rate, method, metric, and use_rep.

Depending on copy, returns or updates adata with the following fields.

tSNE coordinates of data.

tSNE parameters perplexity, early_exaggeration, learning_rate, method, metric, and use_rep.

rapids_singlecell.tl.umap

rapids_singlecell.tl.diffmap

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
use_rep is None
```

Example 2 (unknown):
```unknown
'barnes_hut'
```

Example 3 (unknown):
```unknown
'euclidean'
```

Example 4 (unknown):
```unknown
[key_added]
```

Example 5 (unknown):
```unknown
[key_added]
```

Example 6 (python):
```python
adata.obsm['X_tsne' | key_added]
```

Example 7 (python):
```python
adata.uns['tsne' | key_added]['params']
```

Example 8 (unknown):
```unknown
early_exaggeration
```

Example 9 (unknown):
```unknown
learning_rate
```

---

## rapids_singlecell.pp.filter_genes — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.filter_genes.html

**Contents:**
- rapids_singlecell.pp.filter_genes
- Contents
- rapids_singlecell.pp.filter_genes#

Filter genes based on number of cells or counts.

Keep genes that have at least min_counts counts or are expressed in at least min_cells cells or have at most max_counts counts or are expressed in at most max_cells cells.

Only provide one of the optional parameters min_counts, min_cells, max_counts, max_cells per call.

An annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

Minimum number of counts required for a gene to pass filtering.

Minimum number of cells expressed required for a gene to pass filtering.

Maximum number of counts required for a gene to pass filtering.

Maximum number of cells expressed required for a gene to pass filtering.

Perform computation inplace or return result.

Print number of discarded genes

tuple[ndarray, ndarray] | None

Depending on inplace, returns the following arrays or directly subsets and annotates the data matrix gene_subsetndarrayBoolean index mask that does filtering. True means that the gene is kept. False means the gene is removed. number_per_genendarrayDepending on what was thresholded (counts or cells), the array stores n_counts or n_cells per gene.

Depending on inplace, returns the following arrays or directly subsets and annotates the data matrix

Boolean index mask that does filtering. True means that the gene is kept. False means the gene is removed.

Depending on what was thresholded (counts or cells), the array stores n_counts or n_cells per gene.

rapids_singlecell.pp.filter_cells

rapids_singlecell.pp.normalize_total

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
filter_genes()
```

Example 2 (unknown):
```unknown
filter_genes()
```

---

## Release notes — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/release-notes/index.html

**Contents:**
- Release notes
- Contents
- Release notes#
- Version 0.13.0#
  - 0.13.4 the-future#
  - 0.13.3 2025-10-21#
  - 0.13.2 2025-09-02#
  - 0.13.1 2025-08-13#
  - 0.13.0 2025-08-06#
- Version 0.12.0#
  - 0.12.7 2025-06-10#
  - 0.12.6 2025-05-27#
  - 0.12.5 2025-05-23#
  - 0.12.4 2025-05-07#
  - 0.12.3 2025-04-11#
  - 0.12.2 2025-04-11#
  - 0.12.1 2025-03-10#
  - 0.12.0 2025-03-03#
- Version 0.11.0#
  - 0.11.1 2025-01-21#
  - 0.11.0 2024-12-19#
- Version 0.10.0#
  - 0.10.11 2024-11-12#
  - 0.10.10 2024-10-08#
  - 0.10.9 2024-10-01#
  - 0.10.8 2024-08-09#
  - 0.10.7 2024-07-23#
  - 0.10.6 2024-06-25#
  - 0.10.5 2024-06-11#
  - 0.10.4 2024-05-14#
  - 0.10.3 2024-05-13#
  - 0.10.2 2024-04-15#
  - 0.10.1 2024-04-03#
  - 0.10.0 2024-03-26#
- Version 0.9.0#
  - 0.9.6#
  - 0.9.5#
  - 0.9.4#
  - 0.9.3#
  - 0.9.2#
  - 0.9.1#
  - 0.9.0#
- Version 0.8.0#
  - 0.8.1#
  - 0.8.0#

Added rsc.dcg.waggr function for decoupler-GPU pr469 M Cheng

Added rsc.dcg.zscore function for decoupler-GPU pr470 S Kharuk

Support isolated vertices in nearest neighbors graph for tl.leiden and tl.louvain. pr476 J Pintar

In pp.neighbors set self-distances to zero where this is definitionally required by the metric, but non-zero distances are potentially returned by cuvs/cuml due to FP32 rounding. pr477 J Pintar

Add Multi-GPU support for pp.neighbors (requires cuvs >= 25.10) with the new algorithms mg_ivfflat, mg_ivfpq, and all_neighbors. pr465 S Dicks

make dcg.aucell faster using a single rank pass algorithm pr448 S Dicks

make FDR calculation faster and more scalable offering a new CPU and updated GPU path for dcg. pr450 S Dicks

Updates tl.embedding_density to work with rapids-25.10 pr464 S Dicks

Allow for UMAP to run on larger than int32 connectivity graphspr465 S Dicks

Deprecate CUDA-11 and add support for CUDA-13 pr441 S Dicks

adds support for sparse Truncated SVD in PCA pr438 S Dicks

adds support for Truncated SVD in PCA with Dask arrays (sparse and dense) pr438 S Dicks

enables out-of-core execution for dense Dask PCA with svd_solver = 'covariance_eigh' the new default pr438 S Dicks

fixes a potential bug where unsorted CSR matrices could lead to instabilities pr438 S Dicks

Fixes a small issue with harmony pr444 S Dicks

All of pp.harmony_integrate’s run options are now tested against harmonypy pr444 S Dicks

adds support for tl.umap to support init_pos in the form of ndarray, paga or obsm[key] pr427 S Dicks

speed up _get_mean_var for the minor axis of csx matrices pr423 S Dicks

speed up gr.co_occurrence using a csr-based scheme pr424 S Dicks

speed up adj_PV calculation for decoupler_gpu pr429 S Dicks

Fixes a bug where decoupler_gpu would not work for np.ndarray pr429 S Dicks

refactors testing_utils pr427 S Dicks

updates to RAPIDS-25.08 pr428 S Dicks

expand documentation on out-of-core workloads and Dask pr432 S Dicks

Add support for aggregate operations on CSC matrices, Fortran-ordered arrays, and Dask with sparse CSR and dense matrices pr395 S Dicks

Adds dask support for tl.score_genes & tl.score_genes_cell_cycle pr408 S Dicks

Adds dask support for tl.rank_genes_groups_logreg pr413 S Dicks

Updates dcg to work Decoupler 2.0.0 pr418 S Dicks

speed up pp.harmony_integrate for smaller datasets pr421 S Dicks

Fixes a bug for _get_mean_var with dask chunk sizes pr408 S Dicks

Removes wsum pr418 S Dicks

Update decoupler-GPU demo notebook pr419 S Dicks

Adds algorithm_kwds to pp.neighbors & pp.bbknn to fine-tune ivfflat, ivfpq & nn_descent pr381 S Dicks

Speed up pp.harmony_integrate even more pr379 S Dicks

key_added will now be used as the key for .uns for tl.leiden and tl.louvain pr378 S Dicks

Update the docker to use python=3.13 and rapids-25.06 pr383 S Dicks

Update CI to run with rapids-25.06 & rapids-25.06-alpha pr383 S Dicks

Allow for tl.leiden and tl.louvain to use float64 bit weights pr374 S Dicks

Fix the bug causing pp.harmony_integrate to use the heuristic implementation instead of the benchmark one when colsum_algo is set to "benchmark" pr375 S Dicks

Optimize performance of pp.harmony_integrate with integrated benchmarking for colsum_algo pr373 S Dicks

Make pp.regress_out more memory efficient pr370 S Dicks

Improves performance of pp.harmony_integrate even more for larger datasets pr373 S Dicks

remove random_state from cuml’s PCA and TruncatedSVD pr368 S Dicks

fixes a error with pp.harmony_integrate where E didn’t update correctly pr373 S Dicks

adds tests for RAPIDS upcoming release pr368 S Dicks

theta in pp.harmony_integrate can now be a list or array pr353 S Dicks

replace adata._sanitize for pp.highly_variable_genes. Now only batch_key column will be categorized pr355 S Dicks

replace adata._sanitize for tl.embedding_density. Now only groupby column will be categorized pr355 S Dicks

Refactored pp.harmony_integrate to be more memory efficient and faster. pr353 S Dicks

Fixes get.X_to_CPU for dask.array pr360 S Dicks

Update notebooks for anndata>0.11.4 pr356 S Dicks

Fixed harmony_integrate breakage caused by undocumented changes to fused kernel float handling in CuPy 13.4.1 pr351 S Dicks

Adds gr.co_occurrence pr342 S Dicks

rsc is now tested with RAPIDS-25.04 pr349 S Dicks

rapids-singlecell now installs with RAPIDS-25.04 pr349 S Dicks

Updates the docker for RAPIDS-25.04 pr349 S Dicks

Adds nn_descent algorithm for pp.neighbors pr325 S Dicks

Adds theta to tl.leiden pr338 S Dicks

Fixes a bug with tl.kmeans pr338 S Dicks

Updates Notebooks pr325 S Dicks

Adds support for rapids-25.02 pr329 S Dicks

Updates the docker for rapids-25.02 pr329 S Dicks

Handles logging for rapids-25.02 pr337 S Dicks

Updates pp.filter_genes & pp.filter_cells API to be closer to the scanpy implementation pr324 S Dicks

Fixes a dtype issue with decoupler nets for optimal compatibility pr331 S Dicks

Pin numba<0.61.0 pr319 S Dicks

Update Docker to rapids-24.12 and python-3.12 pr318 S Dicks

Adds support for Multi-GPU out-of-core support through Dask pr179 S Dicks, I Gold & P Angerer

use cuvs over raft for pp.neighbors for rapids>=24.12 pr304 S Dicks

switched to a different implementation of pp.harmony_integrate pr308 S Dicks

Update get_random_state for scrublet pr301 S Dicks

Adds trim to pp.bbknn to restrict the connectivities pr285 S Dicks & P Angerer

make trim for pp.bbknn even faster without needing to transpose pr290 S Dicks

Adds support for Numpy-2.0 pr277 S Dicks

Adds support for rapids-24.10 pr277 S Dicks

Updates testing to use rapids-24.10 pr277 S Dicks

Updates docker image to use rapids-24.10 pr277 S Dicks

tl.UMAP now uses simplicial_set_embedding for rapids>=24.10 pr278 S Dicks

Updates docker image to use the default ENTRYPOINT pr292 N Trummer

fixes a bug with the parameter dict for pp.neighbors pr270 G Pires

fixes a bug with the parameter dict for pp.bbknn pr271 S Dicks

add key_added parameter to tl.pca, tl.tsne, and tl.umap that allows to control where to put the output within the AnnData object pr244 P Angerer

adds pp.bbknn using raft and cuml as the backend pr264 S Dicks

refactor docstrings to work better in RTD pr242 S Dicks

remove Conda from CI pr247 S Dicks

add cupy as rapids dependency pr254 S Dicks

refactored pp.neighbors pr264 S Dicks

adds tl.score_genes pr235 S Dicks

adds tl.score_genes_cell_cycle pr235 S Dicks

adds get.X_to_GPU and get.X_to_CPU pr235 S Dicks

adds dcg.run_aucell pr236 S Dicks

updates tests to run on rapids-24.08 pr241 S Dicks

updates docker to on rapids-24.08 pr241 S Dicks

updates docker to run with cuda-12 pr241 S Dicks

adds decoupler_gpu.run_ulm pr224 S Dicks

adds _sparse2dense for better performance pr220 S Dicks

refactors regress_out pr222 S Dicks

refactors decoupler_gpu dataloading pr224 S Dicks

updates regress_out for better memory use pr227 S Dicks

avoid .toarray() in sparse PCA transform pr228 S Dicks

Removes support for older rapids with tl.louvain that cause issues pr226 S Dicks

removes .A to be compatible with scipy 1.14.0 pr214 S Dicks

updates tests to work without scanpy.testing pr215 S Dicks

fixes an issue with tl.umap and init_pos pr197 S Dicks

fixes an issue with pp.highly_variable_genes for flavor = 'seurat_v3' with sparse csc pr199 S Dicks

adds AnyRandom to _utils pr200 S Dicks

updates installer for rapids-24.06 pr205 S Dicks

fixes the creation of the docker container on release pr193 T Korten (HZDR/Helmholtz AI)

adds the flavor seurat_v3_paper to pp.highly_variable_genes pr170 S Dicks

build docker images in github CI pr177 T Korten (HZDR/Helmholtz AI)

updates the qc_kernel for sparse matrixes to only write once for each major axis pr169 S Dicks

replaces sparse matrix operations with an element-wise kernel for seurat_v3 and seurat_v3_paper. This should use less memory. pr172 S Dicks

pp.scale now uses cp.clip for all clipping pr173 S Dicks

updates pp.highly_variable_genes for the flavors seurat and cell_ranger pr183 S Dicks

pp.scale now uses RawKernels for dense and csr pr185 S Dicks

updates gr.spatial_autocorr to use a preallocation during the iterations pr188 S Dicks

_get_mean_var for dense input now uses cupy.ReductionKernel to improve precision and speed pr190 S Dicks

fixes a bug where the pp.scale would have issues with int64 indexing pr187 S Dicks

adds the option to return the results for get.aggregate as sparse matrices if the input is sparse pr160 S Dicks

adds support for rapids-24.04 pr166 S Dicks

for pp.scale replaces array operation with an elementwise kernel to improve memory footprint pr159 S Dicks

fixes small bugs with pandas in ligrec pr166 S Dicks

moves the notebooks from docs into a submodule pr164 S Dicks

moves tests to rapids-24.04 pr166 S Dicks

unpinned pandas version pr166 S Dicks

updates the behavior of _check_gpu_X for require_cf. It now only works for pearson_residuals calcs and corrects instead of throwing an error pr154 S Dicks

Fixes the behavior of pp.scale with mask_obs and max_value. Now only the masked part gets clipped pr158 S Dicks

Updates CI to work with uv pr149 S Dicks

Adds Codespell pr155 S Dicks

added get module pr100 S Dicks

switch utils functions to get pr100 S Dicks

added get.aggregated to create condensed anndata objects pr100 S Dicks

added pp.scrublet and pp.scrublet_simulate_doublets pr129 S Dicks

adds the option to return a copied AnnData for get.anndata_to_CPU & get.anndata_to_GPU pr134 S Dicks

adds mask argument to pp.scale and pp.pca pr135 S Dicks

adds the option to run pp.scale on sparse matrixes zero_center = False without densification pr135 S Dicks

updated ruff and now requires parameters by name/keyword in all public APIs pr140 S Dicks

adds the option to run pp.harmony with np.float32 pr145 S Dicks

Fixes an issue where pp.normalize and pp.log1p now use copy and inplace correctly pr129 S Dicks

changes the graph constructor for tl.leiden and tl.louvain pr143 S Dicks

Added a test to handle zero features, that caused issues in the sparse pp.pca pr144 S Dicks

Added a test to check if sparse matrices are in canonical format. For now this only affects pp.highly_variable_genes, pp.scale and pp.normalize_pearson_residuals. pr146 S Dicks

Removed cunnData which was deprecated in 0.9.0. Please use AnnData from now on. pr130 S Dicks

louvain() and leiden() now works with next version of scanpy pr127 S Dicks

Updates Conda yaml file to work with rapids-24.02 pr128 S Dicks

louvain() now has backward compatibility with older rapids versions pr114 S Dicks

Updates Conda yaml file to work with rapids-23.12 pr114 S Dicks

leiden() now provides random_state parameter for initializing the optimization pr102 J Pintar & S Dicks

louvain() now provides threshold parameter for setting the minimum modularity gain between levels pr103 J Pintar & S Dicks

added a kernel for sparse sum along the major axis pr112 S Dicks

calculate_qc_metrics() now uses less atomics and global memory during kernels pr113 S Dicks

neighbors now works with raft and better supports approximate search with cagra, ivfpq and ivfflat pr89 S Dicks

spatial_autocorr now works with sparse data matrices without densifying. It will use the sparse matrix by default. pr93 S Dicks

Fixes an issue where pca didn’t write all parameters pr91 S Dicks

Fixes implicit conversion issue for Umap and neighbors pr82 S Dicks

added batchsize for embedding_density() pr67 S Dicks

adds subclustering and brings leiden() and louvain() closer to feature parity with scanpy pr68 S Dicks

Can now be installed against CUDA11 and CUDA12 with pip pr72 S Dicks

added support for GPU enabled AnnData pr60 S Dicks

added support for dense cupy.ndarray pr60 S Dicks

added support for 64 bit floats pr60 S Dicks

added rapids_singlecell.utils to help with AnnData GPU conversion pr60 S Dicks

renamed cunndata_funcs to pp pr60 S Dicks

renamed scanpy_gpu to tl pr60 S Dicks

switched neighbors() to pp pr60 S Dicks

switched harmony_integrate() to pp pr60 S Dicks

deprecated rapids_singlecell.cunnData.cunnData pr60 S Dicks

updated Usage_Principles pr60 L Heumos & S Dicks

added a release-notes pr60 P Angerer & S Dicks

changed notebooks to work with anndata pr60 S Dicks

Fix rapids_singlecell.preprocessing._utils._get_mean_var pr60 S Dicks

Fix harmony_integrate() reproducibility pr60 S Dicks

Fix dcg to work with decoupler version 1.5.0 pr60 S Dicks

tests now work with anndata

fixed rsc.tl.neighbors for rapids-23.08 pr55 S Dicks

switched testing to rapids-23.08 with cuda-11.8

added support for umap() pr47 S Dicks

added support for neighbors pr50 S Dicks

Fixed filter_highly_variable() pr51 S Dicks

Out-of-core with Dask (GPU)

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
rsc.dcg.waggr
```

Example 2 (python):
```python
rsc.dcg.zscore
```

Example 3 (unknown):
```unknown
pp.neighbors
```

Example 4 (unknown):
```unknown
pp.neighbors
```

Example 5 (unknown):
```unknown
cuvs >= 25.10
```

Example 6 (unknown):
```unknown
all_neighbors
```

Example 7 (unknown):
```unknown
tl.embedding_density
```

Example 8 (unknown):
```unknown
rapids-25.10
```

Example 9 (unknown):
```unknown
svd_solver = 'covariance_eigh'
```

Example 10 (unknown):
```unknown
pp.harmony_integrate
```

Example 11 (unknown):
```unknown
_get_mean_var
```

Example 12 (unknown):
```unknown
gr.co_occurrence
```

Example 13 (unknown):
```unknown
decoupler_gpu
```

Example 14 (unknown):
```unknown
decoupler_gpu
```

Example 15 (unknown):
```unknown
testing_utils
```

Example 16 (unknown):
```unknown
RAPIDS-25.08
```

Example 17 (unknown):
```unknown
tl.score_genes
```

Example 18 (unknown):
```unknown
tl.score_genes_cell_cycle
```

Example 19 (unknown):
```unknown
tl.rank_genes_groups_logreg
```

Example 20 (unknown):
```unknown
Decoupler 2.0.0
```

Example 21 (unknown):
```unknown
pp.harmony_integrate
```

Example 22 (unknown):
```unknown
_get_mean_var
```

Example 23 (unknown):
```unknown
decoupler-GPU
```

Example 24 (unknown):
```unknown
algorithm_kwds
```

Example 25 (unknown):
```unknown
pp.neighbors
```

Example 26 (unknown):
```unknown
pp.harmony_integrate
```

Example 27 (unknown):
```unknown
python=3.13
```

Example 28 (unknown):
```unknown
rapids-25.06
```

Example 29 (unknown):
```unknown
rapids-25.06
```

Example 30 (unknown):
```unknown
rapids-25.06-alpha
```

Example 31 (unknown):
```unknown
pp.harmony_integrate
```

Example 32 (unknown):
```unknown
colsum_algo
```

Example 33 (unknown):
```unknown
"benchmark"
```

Example 34 (unknown):
```unknown
pp.harmony_integrate
```

Example 35 (unknown):
```unknown
colsum_algo
```

Example 36 (unknown):
```unknown
pp.regress_out
```

Example 37 (unknown):
```unknown
pp.harmony_integrate
```

Example 38 (unknown):
```unknown
random_state
```

Example 39 (unknown):
```unknown
TruncatedSVD
```

Example 40 (unknown):
```unknown
pp.harmony_integrate
```

Example 41 (unknown):
```unknown
pp.harmony_integrate
```

Example 42 (python):
```python
adata._sanitize
```

Example 43 (unknown):
```unknown
pp.highly_variable_genes
```

Example 44 (python):
```python
adata._sanitize
```

Example 45 (unknown):
```unknown
tl.embedding_density
```

Example 46 (unknown):
```unknown
pp.harmony_integrate
```

Example 47 (unknown):
```unknown
get.X_to_CPU
```

Example 48 (unknown):
```unknown
anndata>0.11.4
```

Example 49 (unknown):
```unknown
harmony_integrate
```

Example 50 (unknown):
```unknown
CuPy 13.4.1
```

Example 51 (unknown):
```unknown
gr.co_occurrence
```

Example 52 (unknown):
```unknown
RAPIDS-25.04
```

Example 53 (unknown):
```unknown
RAPIDS-25.04
```

Example 54 (unknown):
```unknown
RAPIDS-25.04
```

Example 55 (unknown):
```unknown
pp.neighbors
```

Example 56 (unknown):
```unknown
rapids-25.02
```

Example 57 (unknown):
```unknown
rapids-25.02
```

Example 58 (unknown):
```unknown
rapids-25.02
```

Example 59 (unknown):
```unknown
pp.filter_genes
```

Example 60 (unknown):
```unknown
pp.filter_cells
```

Example 61 (unknown):
```unknown
numba<0.61.0
```

Example 62 (unknown):
```unknown
rapids-24.12
```

Example 63 (unknown):
```unknown
python-3.12
```

Example 64 (unknown):
```unknown
pp.neighbors
```

Example 65 (unknown):
```unknown
rapids>=24.12
```

Example 66 (unknown):
```unknown
pp.harmony_integrate
```

Example 67 (unknown):
```unknown
get_random_state
```

Example 68 (unknown):
```unknown
connectivities
```

Example 69 (unknown):
```unknown
rapids-24.10
```

Example 70 (unknown):
```unknown
rapids-24.10
```

Example 71 (unknown):
```unknown
rapids-24.10
```

Example 72 (unknown):
```unknown
simplicial_set_embedding
```

Example 73 (unknown):
```unknown
rapids>=24.10
```

Example 74 (unknown):
```unknown
pp.neighbors
```

Example 75 (unknown):
```unknown
pp.neighbors
```

Example 76 (unknown):
```unknown
tl.score_genes
```

Example 77 (unknown):
```unknown
tl.score_genes_cell_cycle
```

Example 78 (unknown):
```unknown
get.X_to_GPU
```

Example 79 (unknown):
```unknown
get.X_to_CPU
```

Example 80 (unknown):
```unknown
dcg.run_aucell
```

Example 81 (unknown):
```unknown
decoupler_gpu.run_ulm
```

Example 82 (unknown):
```unknown
_sparse2dense
```

Example 83 (unknown):
```unknown
regress_out
```

Example 84 (unknown):
```unknown
decoupler_gpu
```

Example 85 (unknown):
```unknown
regress_out
```

Example 86 (unknown):
```unknown
scanpy.testing
```

Example 87 (unknown):
```unknown
pp.highly_variable_genes
```

Example 88 (unknown):
```unknown
flavor = 'seurat_v3'
```

Example 89 (unknown):
```unknown
rapids-24.06
```

Example 90 (unknown):
```unknown
seurat_v3_paper
```

Example 91 (unknown):
```unknown
pp.highly_variable_genes
```

Example 92 (unknown):
```unknown
seurat_v3_paper
```

Example 93 (unknown):
```unknown
pp.highly_variable_genes
```

Example 94 (unknown):
```unknown
cell_ranger
```

Example 95 (unknown):
```unknown
gr.spatial_autocorr
```

Example 96 (unknown):
```unknown
_get_mean_var
```

Example 97 (unknown):
```unknown
cupy.ReductionKernel
```

Example 98 (unknown):
```unknown
get.aggregate
```

Example 99 (unknown):
```unknown
rapids-24.04
```

Example 100 (unknown):
```unknown
_check_gpu_X
```

Example 101 (unknown):
```unknown
pearson_residuals
```

Example 102 (unknown):
```unknown
get.aggregated
```

Example 103 (unknown):
```unknown
pp.scrublet
```

Example 104 (unknown):
```unknown
pp.scrublet_simulate_doublets
```

Example 105 (unknown):
```unknown
get.anndata_to_CPU
```

Example 106 (unknown):
```unknown
get.anndata_to_GPU
```

Example 107 (unknown):
```unknown
zero_center = False
```

Example 108 (unknown):
```unknown
pp.normalize
```

Example 109 (unknown):
```unknown
canonical format
```

Example 110 (unknown):
```unknown
pp.highly_variable_genes
```

Example 111 (unknown):
```unknown
pp.normalize_pearson_residuals
```

Example 112 (unknown):
```unknown
random_state
```

Example 113 (unknown):
```unknown
calculate_qc_metrics()
```

Example 114 (unknown):
```unknown
spatial_autocorr
```

Example 115 (unknown):
```unknown
embedding_density()
```

Example 116 (unknown):
```unknown
cupy.ndarray
```

Example 117 (unknown):
```unknown
rapids_singlecell.utils
```

Example 118 (unknown):
```unknown
cunndata_funcs
```

Example 119 (unknown):
```unknown
neighbors()
```

Example 120 (unknown):
```unknown
harmony_integrate()
```

Example 121 (unknown):
```unknown
rapids_singlecell.cunnData.cunnData
```

Example 122 (unknown):
```unknown
rapids_singlecell.preprocessing._utils._get_mean_var
```

Example 123 (unknown):
```unknown
harmony_integrate()
```

Example 124 (python):
```python
rsc.tl.neighbors
```

Example 125 (unknown):
```unknown
filter_highly_variable()
```

---

## rapids_singlecell.dcg.zscore — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.dcg.zscore.html

**Contents:**
- rapids_singlecell.dcg.zscore
- Contents
- rapids_singlecell.dcg.zscore#

Z-score (ZSCORE) :cite:`zscore`.

This approach computes the mean value of the molecular features for known targets, optionally subtracts the overall mean of all measured features, and normalizes the result by the standard deviation of all features and the square root of the number of targets.

This formulation was originally introduced in KSEA, which explicitly includes the subtraction of the global mean to compute the enrichment score \(ES\).

\(\mu_s\) is the mean of targets

\(\mu_p\) is the mean of all features

\(m\) is the number of targets

\(\sigma\) is the standard deviation of all features

However, in the RoKAI implementation, this global mean subtraction was omitted.

A two-sided \(p_{value}\) is then calculated from the consensus score using the survival function \(sf\) of the standard normal distribution.

Finally, the obtained \(p_{value}\) are adjusted by Benjamini-Hochberg correction.

AnnData instance, DataFrame or tuple of [matrix, samples, features].

Dataframe in long format. Must include source and target columns, and optionally a weight column.

Minimum number of targets per source. Sources with fewer targets will be removed.

Layer key name of an anndata.AnnData instance.

Whether to use the .raw attribute of anndata.AnnData.

Whether to remove empty observations (rows) or features (columns).

For large datasets in sparse format, this parameter controls how many observations are processed at once. Increasing this value speeds up computation but uses more memory.

Whether to display progress messages and additional execution details.

Whether to pre-load the data into memory. If True, the data will be pre-loaded into memory before processing.

Whether to use GPU for adjusting p-values.

Which flavor to use when calculating the z-score, either KSEA or RoKAI.

Enrichment scores \(ES\) and, if applicable, adjusted \(p_{value}\) by Benjamini-Hochberg.

rapids_singlecell.dcg.waggr

Get object from AnnData: get

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata.AnnData
```

Example 2 (unknown):
```unknown
anndata.AnnData
```

Example 3 (python):
```python
import decoupler as dc

adata, net = dc.ds.toy()
rsc.dcg.zscore(adata, net, tmin=3)
```

---

## rapids_singlecell.tl.umap — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.tl.umap.html

**Contents:**
- rapids_singlecell.tl.umap
- Contents
- rapids_singlecell.tl.umap#

Embed the neighborhood graph using UMAP’s cuml implementation.

UMAP (Uniform Manifold Approximation and Projection) is a manifold learning technique suitable for visualizing high-dimensional data. Besides tending to be faster than tSNE, it optimizes the embedding such that it best reflects the topology of the data, which we represent throughout rapids-singlecell using a neighborhood graph. tSNE, by contrast, optimizes the distribution of nearest-neighbor distances in the embedding such that these best match the distribution of distances in the high-dimensional space.

Annotated data matrix.

The effective minimum distance between embedded points. Smaller values will result in a more clustered/clumped embedding where nearby points on the manifold are drawn closer together, while larger values will result on a more even dispersal of points. The value should be set relative to the spread value, which determines the scale at which embedded points will be spread out.

The effective scale of embedded points. In combination with min_dist this determines how clustered/clumped the embedded points are.

The number of dimensions of the embedding.

The number of iterations (epochs) of the optimization. Called n_epochs in the original UMAP.

The initial learning rate for the embedding optimization.

The number of negative edge/1-simplex samples to use per positive edge/1-simplex sample in optimizing the low dimensional embedding.

How to initialize the low dimensional embedding. Called init in the original UMAP. Options are: ’auto’: chooses ‘spectral’ for 'n_samples' < 1000000, ‘random’ otherwise. ’spectral’: use a spectral embedding of the graph. ’random’: assign initial embedding positions at random. ’paga’: use the paga() layout as initial embedding positions. Array of shape (n_obs, 2) Any key for obsm Note If your embedding looks odd it’s recommended setting init_pos to ‘random’.

How to initialize the low dimensional embedding. Called init in the original UMAP. Options are:

’auto’: chooses ‘spectral’ for 'n_samples' < 1000000, ‘random’ otherwise.

’spectral’: use a spectral embedding of the graph.

’random’: assign initial embedding positions at random.

’paga’: use the paga() layout as initial embedding positions.

Array of shape (n_obs, 2)

If your embedding looks odd it’s recommended setting init_pos to ‘random’.

int, random_state is the seed used by the random number generator

More specific parameters controlling the embedding. If None these values are set automatically as determined by min_dist and spread.

More specific parameters controlling the embedding. If None these values are set automatically as determined by min_dist and spread.

If not specified, the embedding is stored as obsm['X_umap'] and the the parameters in uns['umap']. If specified, the embedding is stored as obsm[key_added] and the the parameters in uns[key_added].

If not specified, umap looks .uns[‘neighbors’] for neighbors settings and .obsp[‘connectivities’] for connectivities (default storage places for pp.neighbors). If specified, umap looks .uns[neighbors_key] for neighbors settings and .obsp[.uns[neighbors_key][‘connectivities_key’]] for connectivities.

Return a copy instead of writing to adata.

Depending on copy, returns or updates adata with the following fields. adata.obsm['X_umap' | key_added]ndarray (dtype float)UMAP coordinates of data. adata.uns['umap' | key_added]['params']dictUMAP parameters a, b, and random_state (if specified).

Depending on copy, returns or updates adata with the following fields.

UMAP coordinates of data.

UMAP parameters a, b, and random_state (if specified).

rapids_singlecell.pp.bbknn

rapids_singlecell.tl.tsne

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
'n_samples' < 1000000
```

Example 2 (unknown):
```unknown
random_state
```

Example 3 (unknown):
```unknown
[key_added]
```

Example 4 (unknown):
```unknown
[key_added]
```

Example 5 (python):
```python
adata.obsm['X_umap' | key_added]
```

Example 6 (python):
```python
adata.uns['umap' | key_added]['params']
```

Example 7 (unknown):
```unknown
random_state
```

---

## rapids_singlecell.pp.normalize_total — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.normalize_total.html

**Contents:**
- rapids_singlecell.pp.normalize_total
- Contents
- rapids_singlecell.pp.normalize_total#

Normalizes rows in matrix so they sum to target_sum.

If None, after normalization, each observation (cell) has a total count equal to the median of total counts for observations (cells) before normalization.

Layer to normalize instead of X. If None, X is normalized.

Whether to update adata or return the matrix.

Whether to return a copy or update adata. Not compatible with inplace=False.

Union[AnnData, csr_matrix, ndarray, None]

Returns a normalized copy or updates adata with a normalized version of the original adata.X and adata.layers['layer'], depending on inplace.

rapids_singlecell.pp.filter_genes

rapids_singlecell.pp.log1p

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
normalize_total()
```

Example 2 (python):
```python
adata.layers['layer']
```

Example 3 (unknown):
```unknown
normalize_total()
```

---

## squidpy-GPU: gr — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/squidpy_gpu.html

**Contents:**
- squidpy-GPU: gr
- squidpy-GPU: gr#

squidpy.gr is a tool for the analysis of spatial molecular data. rapids_singlecell.gr accelerates some of these functions.

gr.spatial_autocorr(adata, *[, ...])

Calculate spatial autocorrelation for genes in an AnnData object.

gr.co_occurrence(adata, cluster_key, *[, ...])

Compute co-occurrence probability of clusters.

gr.ligrec(adata, cluster_key, *[, clusters, ...])

Perform the permutation test as described in [Efremova et al., 2020].

rapids_singlecell.tl.rank_genes_groups_logreg

rapids_singlecell.gr.spatial_autocorr

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
rapids_singlecell.gr
```

Example 2 (unknown):
```unknown
gr.spatial_autocorr
```

Example 3 (unknown):
```unknown
gr.co_occurrence
```

---

## rapids_singlecell.pp.harmony_integrate — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.harmony_integrate.html

**Contents:**
- rapids_singlecell.pp.harmony_integrate
- Contents
- rapids_singlecell.pp.harmony_integrate#

Use harmonypy to integrate different experiments. Harmony is an algorithm for integrating single-cell data from multiple experiments. This function uses the python gpu-computing based port of Harmony, to integrate single-cell data stored in an AnnData object. As Harmony works by adjusting the principal components, this function should be run after performing PCA but before computing the neighbor graph.

The annotated data matrix.

The key(s) of the column(s) in adata.obs that differentiates among experiments/batches.

The name of the field in adata.obsm where the PCA table is stored. Defaults to 'X_pca', which is the default for sc.tl.pca().

The name of the field in adata.obsm where the adjusted PCA table will be stored after running this function. Defaults to X_pca_harmony.

The data type to use for the Harmony. If you use 32-bit you may experience numerical instability.

Choose which method for the correction step: original for original method, fast for improved method.

If True, use a One-Hot-Encoding Matrix and GEMM to compute Harmony. If False use a label vector. A label vector is more memory efficient and faster for large datasets with a large number of batches.

Choose which algorithm to use for column sums. If None, choose the algorithm based on the number of rows and columns. If 'benchmark', benchmark all algorithms and choose the best one.

Any additional arguments will be passed to _harmony.harmonize.

Updates adata with the field adata.obsm[adjusted_basis], containing principal components adjusted by Harmony such that different experiments are integrated.

rapids_singlecell.pp.filter_highly_variable

rapids_singlecell.pp.scrublet

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
harmony_integrate()
```

Example 2 (python):
```python
sc.tl.pca()
```

Example 3 (unknown):
```unknown
'X_pca_harmony'
```

Example 4 (unknown):
```unknown
X_pca_harmony
```

Example 5 (python):
```python
<class 'numpy.float64'>
```

Example 6 (unknown):
```unknown
'benchmark'
```

Example 7 (unknown):
```unknown
'benchmark'
```

Example 8 (unknown):
```unknown
_harmony.harmonize
```

Example 9 (python):
```python
adata.obsm[adjusted_basis]
```

Example 10 (unknown):
```unknown
harmony_integrate()
```

---

## rapids_singlecell.pp.bbknn — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.bbknn.html

**Contents:**
- rapids_singlecell.pp.bbknn
- Contents
- rapids_singlecell.pp.bbknn#

Batch balanced KNN, altering the KNN procedure to identify each cell’s top neighbours in each batch separately instead of the entire cell pool with no accounting for batch. The nearest neighbours for each batch are then merged to create a final list of neighbours for the cell.

Annotated data matrix.

How many top neighbours to report for each batch; total number of neighbours in the initial k-nearest-neighbours computation will be this number times the number of batches. This then serves as the basis for the construction of a symmetrical matrix of connectivities.

Use this many PCs. If n_pcs==0 and use_rep is None, use .X.

Use the indicated representation. 'X' or any key for .obsm is valid. If None, the representation is chosen automatically: For .n_vars < 50, .X is used, otherwise 'X_pca' is used. If 'X_pca' is not present, it’s computed with default parameters or n_pcs if present.

The query algorithm to use. Valid options are: 'brute'Brute-force search that computes distances to all data points, guaranteeing exact results. 'ivfflat'Uses inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells. 'ivfpq'Combines inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation. 'cagra'Employs the Compressed, Accurate Graph-based search to quickly find nearest neighbors by traversing a graph structure. 'mg_ivfflat'Uses the Multi-GPU inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells. 'mg_ivfpq'Combines Multi-GPU inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation. Please ensure that the chosen algorithm is compatible with your dataset and the specific requirements of your search problem.

The query algorithm to use. Valid options are:

Brute-force search that computes distances to all data points, guaranteeing exact results.

Uses inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells.

Combines inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation.

Employs the Compressed, Accurate Graph-based search to quickly find nearest neighbors by traversing a graph structure.

Uses the Multi-GPU inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells.

Combines Multi-GPU inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation.

Please ensure that the chosen algorithm is compatible with your dataset and the specific requirements of your search problem.

A known metric’s name or a callable that returns a distance.

Options for the metric.

Options for the algorithm. For ivfflat and ivfpq algorithms, the following parameters can be specified: ’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)). ’nprobes’: Number of lists to probe during search. Default is 1. Higher values increase accuracy but reduce speed. For mg_ivfflat and mg_ivfpq algorithms, the following parameters can be specified: ’distribution_mode’: The distribution mode to use. Valid options are: ‘replicated’ and ‘shared’. Default is ‘replicated’. ’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)). ’n_probes’: Number of lists to probe during search. Default is 20. Higher values increase accuracy but reduce speed.

Options for the algorithm. For ivfflat and ivfpq algorithms, the following parameters can be specified:

’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)).

’nprobes’: Number of lists to probe during search. Default is 1. Higher values increase accuracy but reduce speed.

For mg_ivfflat and mg_ivfpq algorithms, the following parameters can be specified:

’distribution_mode’: The distribution mode to use. Valid options are: ‘replicated’ and ‘shared’. Default is ‘replicated’.

’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)).

’n_probes’: Number of lists to probe during search. Default is 20. Higher values

increase accuracy but reduce speed.

Trim the neighbours of each cell to these many top connectivities. May help with population independence and improve the tidiness of clustering. The lower the value the more independent the individual populations, at the cost of more conserved batch effect. If None, sets the parameter value automatically to 10 times neighbors_within_batch times the number of batches. Set to 0 to skip.

If not specified, the neighbors data is stored in .uns['neighbors'], distances and connectivities are stored in .obsp['distances'] and .obsp['connectivities'] respectively. If specified, the neighbors data is added to .uns[key_added], distances are stored in .obsp[f'{key_added}_distances'] and connectivities in .obsp[f'{key_added}_connectivities'].

Return a copy instead of writing to adata.

Depending on copy, updates or returns adata with the following: connectivitiessparse matrix of dtype float32.Weighted adjacency matrix of the neighborhood graph of data points. Weights should be interpreted as connectivities. distancessparse matrix of dtype float32.Instead of decaying weights, this stores distances for each pair of neighbors. See key_added parameter description for the storage path of connectivities and distances.

Depending on copy, updates or returns adata with the following:

Weighted adjacency matrix of the neighborhood graph of data points. Weights should be interpreted as connectivities.

Instead of decaying weights, this stores distances for each pair of neighbors.

See key_added parameter description for the storage path of connectivities and distances.

rapids_singlecell.pp.neighbors

rapids_singlecell.tl.umap

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
use_rep is None
```

Example 2 (unknown):
```unknown
.n_vars < 50
```

Example 3 (unknown):
```unknown
RandomState
```

Example 4 (unknown):
```unknown
'mg_ivfflat'
```

Example 5 (unknown):
```unknown
'mg_ivfflat'
```

Example 6 (unknown):
```unknown
'chebyshev'
```

Example 7 (unknown):
```unknown
'manhattan'
```

Example 8 (unknown):
```unknown
'correlation'
```

Example 9 (unknown):
```unknown
'inner_product'
```

Example 10 (unknown):
```unknown
'euclidean'
```

Example 11 (unknown):
```unknown
'minkowski'
```

Example 12 (unknown):
```unknown
'jensenshannon'
```

Example 13 (unknown):
```unknown
'cityblock'
```

Example 14 (unknown):
```unknown
'haversine'
```

Example 15 (unknown):
```unknown
'sqeuclidean'
```

Example 16 (unknown):
```unknown
'chebyshev'
```

Example 17 (unknown):
```unknown
'cityblock'
```

Example 18 (unknown):
```unknown
'euclidean'
```

Example 19 (unknown):
```unknown
'hellinger'
```

Example 20 (unknown):
```unknown
'inner_product'
```

Example 21 (unknown):
```unknown
'manhattan'
```

Example 22 (unknown):
```unknown
'minkowski'
```

Example 23 (unknown):
```unknown
'euclidean'
```

Example 24 (unknown):
```unknown
mappingproxy({})
```

Example 25 (unknown):
```unknown
mappingproxy({})
```

Example 26 (unknown):
```unknown
neighbors_within_batch
```

Example 27 (unknown):
```unknown
.uns['neighbors']
```

Example 28 (unknown):
```unknown
.obsp['distances']
```

Example 29 (unknown):
```unknown
.obsp['connectivities']
```

Example 30 (unknown):
```unknown
.uns[key_added]
```

Example 31 (unknown):
```unknown
.obsp[f'{key_added}_distances']
```

Example 32 (unknown):
```unknown
.obsp[f'{key_added}_connectivities']
```

---

## rapids_singlecell.dcg.mlm — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.dcg.mlm.html

**Contents:**
- rapids_singlecell.dcg.mlm
- Contents
- rapids_singlecell.dcg.mlm#

Multivariate Linear Model (MLM).

This approach uses the molecular features from one observation as the population of samples and it fits a linear model with with multiple covariates, which are the weights of all feature sets \(F\).

\(y^i\) is the observed feature statistic (e.g. gene expression, \(log_{2}FC\), etc.) for feature \(i\)

\(x_{p}^{i}\) is the weight of feature \(i\) in feature set \(F_p\). For unweighted sets, membership in the set is indicated by 1, and non-membership by 0.

\(\beta_0\) is the intercept

\(\beta_p\) is the slope coefficient for feature set \(F_p\)

\(\varepsilon\) is the error term for feature \(i\)

The enrichment score \(ES\) for each \(F\) is then calculated as the t-value of the slope coefficients.

\(t_{\beta_1}\) is the t-value of the slope

\(\mathrm{SE}(\hat{\beta}_1)\) is the standard error of the slope

Next, \(p_{value}\) are obtained by evaluating the two-sided survival function (\(sf\)) of the Student’s t-distribution.

AnnData instance, DataFrame or tuple of [matrix, samples, features].

Dataframe in long format. Must include source and target columns, and optionally a weight column.

Minimum number of targets per source. Sources with fewer targets will be removed.

Layer key name of an anndata.AnnData instance.

Whether to use the .raw attribute of anndata.AnnData.

Whether to remove empty observations (rows) or features (columns).

For large datasets in sparse format, this parameter controls how many observations are processed at once. Increasing this value speeds up computation but uses more memory.

Whether to display progress messages and additional execution details.

Whether to pre-load the data into memory. If True, the data will be pre-loaded into memory before processing.

Whether to use GPU for adjusting p-values.

Whether to return the t-value (tval=True) the coefficient of the fitted model (tval=False).

Enrichment scores \(ES\) and, if applicable, adjusted \(p_{value}\) by Benjamini-Hochberg.

rapids_singlecell.dcg.ulm

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata.AnnData
```

Example 2 (unknown):
```unknown
anndata.AnnData
```

Example 3 (python):
```python
import decoupler as dc

adata, net = dc.ds.toy()
rsc.dcg.mlm(adata, net, tmin=3)
```

---

## rapids_singlecell.pp.bbknn — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.bbknn.html

**Contents:**
- rapids_singlecell.pp.bbknn
- Contents
- rapids_singlecell.pp.bbknn#

Batch balanced KNN, altering the KNN procedure to identify each cell’s top neighbours in each batch separately instead of the entire cell pool with no accounting for batch. The nearest neighbours for each batch are then merged to create a final list of neighbours for the cell.

Annotated data matrix.

How many top neighbours to report for each batch; total number of neighbours in the initial k-nearest-neighbours computation will be this number times the number of batches. This then serves as the basis for the construction of a symmetrical matrix of connectivities.

Use this many PCs. If n_pcs==0 and use_rep is None, use .X.

Use the indicated representation. 'X' or any key for .obsm is valid. If None, the representation is chosen automatically: For .n_vars < 50, .X is used, otherwise 'X_pca' is used. If 'X_pca' is not present, it’s computed with default parameters or n_pcs if present.

The query algorithm to use. Valid options are: 'brute'Brute-force search that computes distances to all data points, guaranteeing exact results. 'ivfflat'Uses inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells. 'ivfpq'Combines inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation. 'cagra'Employs the Compressed, Accurate Graph-based search to quickly find nearest neighbors by traversing a graph structure. 'mg_ivfflat'Uses the Multi-GPU inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells. 'mg_ivfpq'Combines Multi-GPU inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation. Please ensure that the chosen algorithm is compatible with your dataset and the specific requirements of your search problem.

The query algorithm to use. Valid options are:

Brute-force search that computes distances to all data points, guaranteeing exact results.

Uses inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells.

Combines inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation.

Employs the Compressed, Accurate Graph-based search to quickly find nearest neighbors by traversing a graph structure.

Uses the Multi-GPU inverted file indexing to partition the dataset into coarse quantizer cells and performs the search within the relevant cells.

Combines Multi-GPU inverted file indexing with product quantization to encode sub-vectors of the dataset, facilitating faster distance computation.

Please ensure that the chosen algorithm is compatible with your dataset and the specific requirements of your search problem.

A known metric’s name or a callable that returns a distance.

Options for the metric.

Options for the algorithm. For ivfflat and ivfpq algorithms, the following parameters can be specified: ’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)). ’nprobes’: Number of lists to probe during search. Default is 1. Higher values increase accuracy but reduce speed. For mg_ivfflat and mg_ivfpq algorithms, the following parameters can be specified: ’distribution_mode’: The distribution mode to use. Valid options are: ‘replicated’ and ‘shared’. Default is ‘replicated’. ’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)). ’n_probes’: Number of lists to probe during search. Default is 20. Higher values increase accuracy but reduce speed.

Options for the algorithm. For ivfflat and ivfpq algorithms, the following parameters can be specified:

’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)).

’nprobes’: Number of lists to probe during search. Default is 1. Higher values increase accuracy but reduce speed.

For mg_ivfflat and mg_ivfpq algorithms, the following parameters can be specified:

’distribution_mode’: The distribution mode to use. Valid options are: ‘replicated’ and ‘shared’. Default is ‘replicated’.

’n_lists’: Number of inverted lists for IVF indexing. Default is 2 * next_power_of_2(sqrt(n_samples)).

’n_probes’: Number of lists to probe during search. Default is 20. Higher values

increase accuracy but reduce speed.

Trim the neighbours of each cell to these many top connectivities. May help with population independence and improve the tidiness of clustering. The lower the value the more independent the individual populations, at the cost of more conserved batch effect. If None, sets the parameter value automatically to 10 times neighbors_within_batch times the number of batches. Set to 0 to skip.

If not specified, the neighbors data is stored in .uns['neighbors'], distances and connectivities are stored in .obsp['distances'] and .obsp['connectivities'] respectively. If specified, the neighbors data is added to .uns[key_added], distances are stored in .obsp[f'{key_added}_distances'] and connectivities in .obsp[f'{key_added}_connectivities'].

Return a copy instead of writing to adata.

Depending on copy, updates or returns adata with the following: connectivitiessparse matrix of dtype float32.Weighted adjacency matrix of the neighborhood graph of data points. Weights should be interpreted as connectivities. distancessparse matrix of dtype float32.Instead of decaying weights, this stores distances for each pair of neighbors. See key_added parameter description for the storage path of connectivities and distances.

Depending on copy, updates or returns adata with the following:

Weighted adjacency matrix of the neighborhood graph of data points. Weights should be interpreted as connectivities.

Instead of decaying weights, this stores distances for each pair of neighbors.

See key_added parameter description for the storage path of connectivities and distances.

rapids_singlecell.pp.neighbors

rapids_singlecell.tl.umap

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
use_rep is None
```

Example 2 (unknown):
```unknown
.n_vars < 50
```

Example 3 (unknown):
```unknown
RandomState
```

Example 4 (unknown):
```unknown
'mg_ivfflat'
```

Example 5 (unknown):
```unknown
'mg_ivfflat'
```

Example 6 (unknown):
```unknown
'chebyshev'
```

Example 7 (unknown):
```unknown
'manhattan'
```

Example 8 (unknown):
```unknown
'correlation'
```

Example 9 (unknown):
```unknown
'inner_product'
```

Example 10 (unknown):
```unknown
'euclidean'
```

Example 11 (unknown):
```unknown
'minkowski'
```

Example 12 (unknown):
```unknown
'jensenshannon'
```

Example 13 (unknown):
```unknown
'cityblock'
```

Example 14 (unknown):
```unknown
'haversine'
```

Example 15 (unknown):
```unknown
'sqeuclidean'
```

Example 16 (unknown):
```unknown
'chebyshev'
```

Example 17 (unknown):
```unknown
'cityblock'
```

Example 18 (unknown):
```unknown
'euclidean'
```

Example 19 (unknown):
```unknown
'hellinger'
```

Example 20 (unknown):
```unknown
'inner_product'
```

Example 21 (unknown):
```unknown
'manhattan'
```

Example 22 (unknown):
```unknown
'minkowski'
```

Example 23 (unknown):
```unknown
'euclidean'
```

Example 24 (unknown):
```unknown
mappingproxy({})
```

Example 25 (unknown):
```unknown
mappingproxy({})
```

Example 26 (unknown):
```unknown
neighbors_within_batch
```

Example 27 (unknown):
```unknown
.uns['neighbors']
```

Example 28 (unknown):
```unknown
.obsp['distances']
```

Example 29 (unknown):
```unknown
.obsp['connectivities']
```

Example 30 (unknown):
```unknown
.uns[key_added]
```

Example 31 (unknown):
```unknown
.obsp[f'{key_added}_distances']
```

Example 32 (unknown):
```unknown
.obsp[f'{key_added}_connectivities']
```

---

## 1 Million Brain Cells — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_notebooks_demo_gpu-seuratv3-brain-1M.html

**Contents:**
- 1 Million Brain Cells
- Contents
- 1 Million Brain Cells#
- Load and Prepare Data#
- Preprocessing#
  - Quality Control#
  - Filter#
  - Normalize#
  - Select Most Variable Genes#
  - Scale#
  - Principal component analysis#
- Clustering and Visualization#
  - Computing the neighborhood graph and UMAP#
  - Clustering#
- TSNE#
- Differential expression analysis#
- Diffusion Maps#

Author: Severin Dicks Copyright: scverse

To run this notebook please make sure you have a working environment with all nessaray dependencies. Run the data_downloader notebook first to create the AnnData object we are working with. In this example workflow we’ll be looking at a dataset of 1000000 brain cells from Nvidia.

We load the sparse count matrix from an h5ad file using Scanpy. The sparse count matrix will then be placed on the GPU.

We now load the the AnnData object into VRAM.

Verify the shape of the resulting sparse matrix:

We perform a basic qulitiy control and plot the results

We filter the count matrix to remove cells with an extreme number of genes expressed. We also filter out cells with a mitchondrial countent of more than 20%.

Many python objects are not deallocated until garbage collection runs. When working with data that barely fits in memory (generally, >50%) you may need to manually trigger garbage collection to reclaim memory.

We also filter out genes that are expressed in less than 3 cells.

We store the raw expression counts in the .layer["counts"]

We normalize the count matrix so that the total counts in each cell sum to 1e4.

Next, we log transform the count matrix.

Now we search for highly variable genes. This function only supports the flavors cell_ranger seurat seurat_v3 and pearson_residuals. As you can in scanpy you can filter based on cutoffs or select the top n cells. You can also use a batch_key to reduce batcheffects.

In this example we use seurat_v3 for selecting highly variable genes based on the raw counts in .layer["counts"].

Now we safe this version of the AnnData as adata.raw.

Now we restrict our AnnData object to the highly variable genes.

Next we regress out effects of counts per cell and the mitochondrial content of the cells. As you can with scanpy you can use every numerical column in .obs for this.

Finally, we scale the count matrix to obtain a z-score and apply a cutoff value of 10 standard deviations.

We use PCA to reduce the dimensionality of the matrix to its top 100 principal components. We use the PCA implementation from cuml to run this. With use_highly_variable = False we save VRAM since we already subset the matrix to only HVGs.

We can use scanpy pca_variance_ratio plot to inspect the contribution of single PCs to the total variance in the data.

Now we move .X and .layers out of the GPU.

Next we compute the neighborhood graph using rsc.

Scanpy CPU implementation of nearest neighbor uses an approximation, while the GPU version calculates the exact graph. Both methods are valid, but you might see differences.

Next we calculate the UMAP embedding using rapdis.

Next, we use the Louvain and Leiden algorithm for graph-based clustering.

We now use logistic regression to compute a ranking for highly differential genes in each Louvaincluster.

After this you can use X_diffmap for sc.pp.neighbors and other functions.

Multi-GPU Showcase with persist

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import scanpy as sc
import cupy as cp

import time
import rapids_singlecell as rsc

import warnings

warnings.filterwarnings("ignore")
```

Example 2 (python):
```python
import rmm
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(
    managed_memory=False,  # Allows oversubscription
    pool_allocator=False,  # default is False
    devices=0,  # GPU device IDs to register. By default registers only GPU 0.
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 3 (unknown):
```unknown
data_load_start = time.time()
```

Example 4 (python):
```python
%%time
adata = sc.read("h5/nvidia_1.3M.h5ad")
adata.var_names_make_unique()
adata = adata[:1_000_000, :].copy()
```

Example 5 (unknown):
```unknown
CPU times: user 57.1 s, sys: 10.2 s, total: 1min 7s
Wall time: 1min 8s
```

Example 6 (python):
```python
%%time
rsc.get.anndata_to_GPU(adata)
```

Example 7 (unknown):
```unknown
CPU times: user 747 ms, sys: 3.4 s, total: 4.15 s
Wall time: 4.16 s
```

Example 8 (python):
```python
adata.shape
```

Example 9 (unknown):
```unknown
(1000000, 27998)
```

Example 10 (python):
```python
data_load_time = time.time()
print("Total data load and format time: %s" % (data_load_time - data_load_start))
```

Example 11 (unknown):
```unknown
Total data load and format time: 72.75754356384277
```

Example 12 (unknown):
```unknown
preprocess_start = time.time()
```

Example 13 (python):
```python
%%time
rsc.pp.flag_gene_family(adata, gene_family_name="MT", gene_family_prefix="mt-")
```

Example 14 (unknown):
```unknown
CPU times: user 4.99 ms, sys: 9 µs, total: 5 ms
Wall time: 5.02 ms
```

Example 15 (python):
```python
%%time
rsc.pp.calculate_qc_metrics(adata, qc_vars=["MT"])
```

Example 16 (unknown):
```unknown
CPU times: user 294 ms, sys: 10.8 ms, total: 305 ms
Wall time: 387 ms
```

Example 17 (python):
```python
%%time
sc.pl.scatter(adata, "total_counts", "pct_counts_MT")
sc.pl.scatter(adata, "total_counts", "n_genes_by_counts")
```

Example 18 (unknown):
```unknown
CPU times: user 3.64 s, sys: 365 ms, total: 4.01 s
Wall time: 3.69 s
```

Example 19 (python):
```python
%%time
sc.pl.violin(adata, keys="n_genes_by_counts")
sc.pl.violin(adata, keys="total_counts")
sc.pl.violin(adata, keys="pct_counts_MT")
```

Example 20 (unknown):
```unknown
CPU times: user 18.7 s, sys: 36 s, total: 54.8 s
Wall time: 12.5 s
```

Example 21 (python):
```python
%%time
adata = adata[
    (adata.obs["n_genes_by_counts"] < 5000)
    & (adata.obs["n_genes_by_counts"] > 500)
    & (adata.obs["pct_counts_MT"] < 20)
].copy()
```

Example 22 (unknown):
```unknown
CPU times: user 164 ms, sys: 26.2 ms, total: 190 ms
Wall time: 204 ms
```

Example 23 (unknown):
```unknown
%%time
gc.collect()
```

Example 24 (unknown):
```unknown
CPU times: user 116 ms, sys: 28 ms, total: 144 ms
Wall time: 144 ms
```

Example 25 (python):
```python
%%time
rsc.pp.filter_genes(adata, min_cells=3)
```

Example 26 (unknown):
```unknown
filtered out 5401 genes based on n_cells_by_counts
CPU times: user 813 ms, sys: 70.2 ms, total: 883 ms
Wall time: 3.04 s
```

Example 27 (unknown):
```unknown
.layer["counts"]
```

Example 28 (python):
```python
adata.layers["counts"] = adata.X.copy()
```

Example 29 (python):
```python
adata.shape
```

Example 30 (unknown):
```unknown
(982490, 22597)
```

Example 31 (python):
```python
%%time
rsc.pp.normalize_total(adata, target_sum=1e4)
```

Example 32 (unknown):
```unknown
CPU times: user 1.22 ms, sys: 0 ns, total: 1.22 ms
Wall time: 7.39 ms
```

Example 33 (python):
```python
%%time
rsc.pp.log1p(adata)
```

Example 34 (unknown):
```unknown
CPU times: user 70 ms, sys: 5.09 ms, total: 75.1 ms
Wall time: 173 ms
```

Example 35 (unknown):
```unknown
cell_ranger
```

Example 36 (unknown):
```unknown
pearson_residuals
```

Example 37 (unknown):
```unknown
.layer["counts"]
```

Example 38 (python):
```python
%%time
rsc.pp.highly_variable_genes(
    adata, n_top_genes=5000, flavor="seurat_v3", layer="counts"
)
```

Example 39 (unknown):
```unknown
CPU times: user 5.2 s, sys: 3.9 s, total: 9.1 s
Wall time: 5.92 s
```

Example 40 (python):
```python
%%time
rsc.get.anndata_to_CPU(adata, layer="counts")
```

Example 41 (unknown):
```unknown
CPU times: user 1.52 s, sys: 970 ms, total: 2.49 s
Wall time: 2.5 s
```

Example 42 (python):
```python
%%time
adata.raw = adata
```

Example 43 (unknown):
```unknown
CPU times: user 1.22 s, sys: 943 ms, total: 2.17 s
Wall time: 2.17 s
```

Example 44 (python):
```python
%%time
adata = adata[:, adata.var["highly_variable"]]
```

Example 45 (unknown):
```unknown
CPU times: user 678 ms, sys: 1 s, total: 1.68 s
Wall time: 1.69 s
```

Example 46 (python):
```python
adata.shape
```

Example 47 (unknown):
```unknown
(982490, 5000)
```

Example 48 (python):
```python
%%time
rsc.pp.regress_out(adata, keys=["total_counts", "pct_counts_MT"])
```

Example 49 (unknown):
```unknown
CPU times: user 11.1 s, sys: 3.27 s, total: 14.3 s
Wall time: 17.4 s
```

Example 50 (python):
```python
%%time
rsc.pp.scale(adata, max_value=10)
```

Example 51 (unknown):
```unknown
CPU times: user 476 ms, sys: 26.4 ms, total: 503 ms
Wall time: 1.51 s
```

Example 52 (unknown):
```unknown
use_highly_variable = False
```

Example 53 (python):
```python
%%time
rsc.pp.pca(adata, n_comps=100, use_highly_variable=False)
```

Example 54 (unknown):
```unknown
CPU times: user 5.27 s, sys: 86.4 ms, total: 5.36 s
Wall time: 6.88 s
```

Example 55 (unknown):
```unknown
pca_variance_ratio
```

Example 56 (python):
```python
sc.pl.pca_variance_ratio(adata, log=True, n_pcs=100)
```

Example 57 (python):
```python
%%time
rsc.get.anndata_to_CPU(adata)
```

Example 58 (unknown):
```unknown
CPU times: user 1.1 s, sys: 1.23 s, total: 2.33 s
Wall time: 2.33 s
```

Example 59 (python):
```python
preprocess_time = time.time()
print("Total Preprocessing time: %s" % (preprocess_time - preprocess_start))
```

Example 60 (unknown):
```unknown
Total Preprocessing time: 61.350332260131836
```

Example 61 (python):
```python
%%time
rsc.pp.neighbors(adata, n_neighbors=15, n_pcs=50)
```

Example 62 (unknown):
```unknown
CPU times: user 18.7 s, sys: 169 ms, total: 18.8 s
Wall time: 18.8 s
```

Example 63 (python):
```python
%%time
rsc.tl.umap(adata, min_dist=0.3)
```

Example 64 (unknown):
```unknown
CPU times: user 2.42 s, sys: 122 ms, total: 2.54 s
Wall time: 2.54 s
```

Example 65 (python):
```python
%%time
rsc.tl.louvain(adata, resolution=0.6)
```

Example 66 (unknown):
```unknown
CPU times: user 5.91 s, sys: 7.63 s, total: 13.5 s
Wall time: 17.8 s
```

Example 67 (python):
```python
%%time
rsc.tl.leiden(adata, resolution=1.0)
```

Example 68 (unknown):
```unknown
CPU times: user 1.93 s, sys: 4.78 s, total: 6.71 s
Wall time: 6.73 s
```

Example 69 (python):
```python
%%time
sc.pl.umap(adata, color=["louvain", "leiden"], legend_loc="on data")
```

Example 70 (unknown):
```unknown
CPU times: user 4.72 s, sys: 182 ms, total: 4.9 s
Wall time: 4.73 s
```

Example 71 (python):
```python
%%time
rsc.tl.tsne(adata, n_pcs=40)
```

Example 72 (unknown):
```unknown
[W] [17:15:19.868684] # of Nearest Neighbors should be at least 3 * perplexity. Your results might be a bit strange...
CPU times: user 22.4 s, sys: 9.33 s, total: 31.8 s
Wall time: 31.8 s
```

Example 73 (python):
```python
sc.pl.tsne(adata, color=["louvain", "leiden"], legend_loc="on data")
```

Example 74 (python):
```python
%%time
rsc.tl.rank_genes_groups_logreg(adata, groupby="louvain", use_raw=False)
```

Example 75 (unknown):
```unknown
[W] [17:16:57.048840] L-BFGS stopped, because the line search failed to advance (step delta = 0.000000)
CPU times: user 41.3 s, sys: 19.4 s, total: 1min
Wall time: 1min
```

Example 76 (python):
```python
%%time
sc.pl.rank_genes_groups(adata, n_genes=20)
```

Example 77 (unknown):
```unknown
CPU times: user 2.77 s, sys: 297 ms, total: 3.06 s
Wall time: 2.89 s
```

Example 78 (python):
```python
%%time
rsc.tl.diffmap(adata)
adata.obsm["X_diffmap"] = adata.obsm["X_diffmap"][:, 1:]
```

Example 79 (unknown):
```unknown
CPU times: user 7.37 s, sys: 25.8 s, total: 33.2 s
Wall time: 2.95 s
```

Example 80 (python):
```python
sc.pl.diffmap(adata, color="louvain")
```

Example 81 (python):
```python
sc.pp.neighbors
```

Example 82 (python):
```python
print("Total Processing time: %s" % (time.time() - preprocess_start))
```

Example 83 (unknown):
```unknown
Total Processing time: 217.8621642589569
```

---

## Out-of-core with Dask (GPU) — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_Out_of_core.html

**Contents:**
- Out-of-core with Dask (GPU)
- Contents
- Out-of-core with Dask (GPU)#
- Start a Dask CUDA cluster#
  - A) NVLink / Performance preset (UCX + RMM pool, no managed memory)#
  - B) Capacity / Robustness preset (TCP + Managed memory)#
  - Notes#
- Loading AnnData lazily from Zarr (from the multi-GPU notebook)#
- Example: out-of-core preprocessing pipeline#
- Computing results explicitly#
- Persist and chunk sizes#
- Multi-GPU notes#
- Functions that support Dask#
- Troubleshooting#
- References#

Process datasets larger than GPU memory by chunking work with Dask while keeping arrays on the GPU via CuPy. Chunking also mitigates the CuPy sparse limit of .nnz ≤ 2**31-1 by operating on smaller blocks.

Choose one of these presets:

Best when the data fits across GPUs and you want fast P2P.

Best when you need to stretch VRAM (slower P2P, but fewer OOMs).

threads_per_worker=1 is recommended for GPU workloads. More threads can be faster but often increase temporary allocations, causing VRAM spikes/overflows; some dask-cuda releases also showed leaks with multi-threaded workers. With row chunks around ~20,000, 4–5 threads can still work on many GPUs.

For capacity over speed, enable RMM managed memory (see {doc}MM). For highest peer-to-peer (NVLink) performance, prefer the RMM pool allocator and avoid managed memory.

Multi-GPU transport: use UCX (protocol="ucx") to enable NVLink. UCX typically uses more memory; TCP is more stable but slower.

UCX is not compatible with CUDA managed memory. For UCX/NVLink, disable managed memory. TCP can be used with managed memory.

Load AnnData from a Zarr store with X as a Dask array, and obs/var read eagerly. Chunk by rows.

Most functions operate lazily; use .compute() only when you need concrete values on the client. Operations with reductions (e.g., scaling, HVG selection, PCA) synchronize and may call compute() internally.

Persist after major transformations or filtering to materialize results in worker memory and shorten later graphs.

Recompute chunk sizes to help Dask plan evenly across workers.

Persisting loads data into GPU memory across workers. This can quickly cause OOM if the dataset does not fit. On sufficiently large clusters, persisting can be extremely fast and effective.

Use LocalCUDACluster(CUDA_VISIBLE_DEVICES="0,1,2,3") to scale across GPUs.

Ensure chunks are large enough to amortize scheduling but small enough to fit per-worker VRAM.

Combine with RMM pool allocator for speed, or managed memory for capacity (see Memory Management).

NVLink: peer-to-peer performance is best with the RMM pool allocator. Managed memory can reduce or prevent effective NVLink use.

The functions below are implemented to run on Dask‑backed AnnData with GPU arrays. Most steps are lazy; reduction steps may synchronize internally. This covers the most common out‑of‑core workflows and will expand over time.

calculate_qc_metrics()

highly_variable_genes() (flavors: cell_ranger, seurat_v3)

rank_genes_groups_logreg()

CUDA OOM while running: reduce chunk size, enable RMM managed memory, or filter earlier.

VRAM spikes or leaks: set threads_per_worker=1; limit task concurrency; consider TCP instead of UCX; restart workers to clear allocator state if needed.

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
.nnz ≤ 2**31-1
```

Example 2 (python):
```python
from dask.distributed import Client
from dask_cuda import LocalCUDACluster

# Example: use 8 local GPUs
cluster = LocalCUDACluster(
    CUDA_VISIBLE_DEVICES="0,1,2,3,4,5,6,7",
    protocol="ucx",
    threads_per_worker=1,           # GPU-safe default
    rmm_pool_size="80%",            # per-worker pool; % of free VRAM at start
    rmm_managed_memory=False,       # avoid UM to maximize P2P
    rmm_allocator_external_lib="cupy",  # auto-patch CuPy to use RMM
)
client = Client(cluster)
```

Example 3 (python):
```python
from dask.distributed import Client
from dask_cuda import LocalCUDACluster

cluster = LocalCUDACluster(
    CUDA_VISIBLE_DEVICES="0,1",     # scale as needed
    protocol="tcp",                 # TCP is often more predictable with UVM
    threads_per_worker=1,
    rmm_managed_memory=True,        # allow oversubscription (paging)
    rmm_allocator_external_lib="cupy",
)
client = Client(cluster)
```

Example 4 (unknown):
```unknown
threads_per_worker=1
```

Example 5 (unknown):
```unknown
protocol="ucx"
```

Example 6 (python):
```python
import anndata as ad
from packaging.version import parse as parse_version

if parse_version(ad.__version__) < parse_version("0.12.0rc1"):
    from anndata.experimental import read_elem_as_dask as read_dask
else:
    from anndata.experimental import read_elem_lazy as read_dask

import zarr

SPARSE_CHUNK_SIZE = 20_000
data_pth = "zarr/cell_atlas.zarr"  # example zarr path

f = zarr.open(data_pth)
X = f["X"]
shape = X.attrs["shape"]

adata = ad.AnnData(
    X=read_dask(X, (SPARSE_CHUNK_SIZE, shape[1])),
    obs=ad.io.read_elem(f["obs"]),
    var=ad.io.read_elem(f["var"]),
)
```

Example 7 (python):
```python
import rapids_singlecell as rsc
rsc.get.anndata_to_GPU(adata)
# Normalize and transform
rsc.pp.normalize_total(adata)
rsc.pp.log1p(adata)

# HVG selection
rsc.pp.highly_variable_genes(adata)
adata = adata[:, adata.var["highly_variable"]].copy()

# Scale and PCA
rsc.pp.scale(adata, zero_center=True, max_value=10)
rsc.pp.pca(adata, n_comps=50)
```

Example 8 (python):
```python
# Dense dask+cupy matrix → cupy
X_gpu = adata.X.compute()
```

Example 9 (python):
```python
# After filtering or transformations
adata.X = adata.X.persist()
adata.X.compute_chunk_sizes()
```

Example 10 (unknown):
```unknown
LocalCUDACluster(CUDA_VISIBLE_DEVICES="0,1,2,3")
```

Example 11 (unknown):
```unknown
calculate_qc_metrics()
```

Example 12 (unknown):
```unknown
normalize_total()
```

Example 13 (unknown):
```unknown
highly_variable_genes()
```

Example 14 (unknown):
```unknown
cell_ranger
```

Example 15 (unknown):
```unknown
score_genes()
```

Example 16 (unknown):
```unknown
rank_genes_groups_logreg()
```

Example 17 (unknown):
```unknown
aggregate()
```

Example 18 (unknown):
```unknown
threads_per_worker=1
```

---

## rapids_singlecell.pp.calculate_qc_metrics — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.calculate_qc_metrics.html

**Contents:**
- rapids_singlecell.pp.calculate_qc_metrics
- Contents
- rapids_singlecell.pp.calculate_qc_metrics#

Calculates basic qc Parameters. Calculates number of genes per cell (n_genes) and number of counts per cell (n_counts). Loosely based on calculate_qc_metrics from scanpy [Wolf et al. 2018]. Updates obs and var with columns with qc data.

Name of kind of values in X.

The kind of thing the variables are.

Keys for boolean columns of var which identify variables you could want to control for (e.g. Mito). Run flag_gene_family first

Set to False to skip computing log1p transformed annotations.

If provided, use layers for expression values instead of X.

adds the following columns in obs : total_{var_type}_by_{expr_type}E.g. ‘total_genes_by_counts’. Number of genes with positive counts in a cell. total_{expr_type}E.g. ‘total_counts’. Total number of counts for a cell. for qc_var in qc_vars total_{expr_type}_{qc_var}number of counts per qc_var (e.g total counts mitochondrial genes) pct_{expr_type}_{qc_var}Proportion of counts of qc_var (percent of counts mitochondrial genes) adds the following columns in var : total_{expr_type}E.g. ‘total_counts’. Sum of counts for a gene. n_genes_by_{expr_type}E.g. ‘n_cells_by_counts’. Number of cells this expression is measured in. mean_{expr_type}E.g. “mean_counts”. Mean expression over all cells. pct_dropout_by_{expr_type}E.g. ‘pct_dropout_by_counts’. Percentage of cells this feature does not appear in.

E.g. ‘total_genes_by_counts’. Number of genes with positive counts in a cell.

E.g. ‘total_counts’. Total number of counts for a cell.

number of counts per qc_var (e.g total counts mitochondrial genes)

Proportion of counts of qc_var (percent of counts mitochondrial genes)

E.g. ‘total_counts’. Sum of counts for a gene.

E.g. ‘n_cells_by_counts’. Number of cells this expression is measured in.

E.g. “mean_counts”. Mean expression over all cells.

E.g. ‘pct_dropout_by_counts’. Percentage of cells this feature does not appear in.

rapids_singlecell.pp.filter_cells

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
calculate_qc_metrics()
```

Example 2 (unknown):
```unknown
total_{var_type}_by_{expr_type}
```

Example 3 (unknown):
```unknown
total_{expr_type}
```

Example 4 (unknown):
```unknown
total_{expr_type}_{qc_var}
```

Example 5 (unknown):
```unknown
pct_{expr_type}_{qc_var}
```

Example 6 (unknown):
```unknown
total_{expr_type}
```

Example 7 (unknown):
```unknown
n_genes_by_{expr_type}
```

Example 8 (unknown):
```unknown
mean_{expr_type}
```

Example 9 (unknown):
```unknown
pct_dropout_by_{expr_type}
```

Example 10 (unknown):
```unknown
calculate_qc_metrics()
```

---

## rapids_singlecell.gr.ligrec — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.gr.ligrec.html

**Contents:**
- rapids_singlecell.gr.ligrec
- Contents
- rapids_singlecell.gr.ligrec#

Perform the permutation test as described in [Efremova et al., 2020].

Annotated data object.

Key in obs where clustering is stored.

Clusters from obs ['{cluster_key}']. Can be specified either as a sequence of tuple or just a sequence of cluster names, in which case all combinations considered.

Interaction to test. The type can be one of: pandas.DataFrame - must contain at least 2 columns named source and target. dict - dictionary with at least 2 keys named source and target. typing.Sequence - Either a sequence of str, in which case all combinations are produced, or a sequence of tuple of 2 str or a tuple of 2 sequences. If None, the interactions are extracted from omnipath. Protein complexes can be specified by delimiting the components with _, such as alpha_beta_gamma.

pandas.DataFrame - must contain at least 2 columns named source and target.

dict - dictionary with at least 2 keys named source and target.

typing.Sequence - Either a sequence of str, in which case all combinations are produced, or a sequence of tuple of 2 str or a tuple of 2 sequences.

If None, the interactions are extracted from omnipath. Protein complexes can be specified by delimiting the components with _, such as alpha_beta_gamma.

Policy on how to handle complexes. Valid options are: min - select gene with the minimum average expression. This is the same as in [Efremova et al., 2020]. all - select all possible combinations between source and target complexes.

min - select gene with the minimum average expression. This is the same as in [Efremova et al., 2020].

all - select all possible combinations between source and target complexes.

Do not perform permutation test if any of the interacting components is being expressed in less than threshold percent of cells within a given cluster.

Correction method for multiple testing. See statsmodels.stats.multitest.multipletests() for valid options.

Axis over which to perform the FDR correction. Only used when corr_method != None. Valid options are: interactions - correct interactions by performing FDR correction across the clusters. clusters - correct clusters by performing FDR correction across the interactions.

interactions - correct interactions by performing FDR correction across the clusters.

clusters - correct clusters by performing FDR correction across the interactions.

Significance level for FDR correction. Only used when corr_method != None.

Whether to access raw

If True, return the result, otherwise save it to the adata object.

Key in uns where the result is stored if copy = False. If None, ‘{cluster_key}_ligrec’ will be used.

Key in var to use instead of var_names.

Number of permutations for the permutation test.

Keyword arguments for omnipath.interactions.import_intercell_network() defining the interactions. These datasets from [Türei et al., 2016] are used by default: omnipath, pathwayextra, kinaseextra and ligrecextra.

Keyword arguments for omnipath.interactions.import_intercell_network() defining the transmitter side of intercellular connections.

Keyword arguments for omnipath.interactions.import_intercell_network() defining the receiver side of intercellular connections.

If copy = True, returns a dict with following keys: means -pandas.DataFrame containing the mean expression. pvalues -pandas.DataFrame containing the possibly corrected p-values. metadata -pandas.DataFrame containing interaction metadata. Otherwise, modifies the adata object with the following key: uns ['{key_added}'] -the above mentioned dict. NaN p-values mark combinations for which the mean expression of one of the interacting components was 0 or it didn’t pass the threshold percentage of cells being expressed within a given cluster.

pandas.DataFrame containing the mean expression.

pandas.DataFrame containing the possibly corrected p-values.

pandas.DataFrame containing interaction metadata.

the above mentioned dict.

NaN p-values mark combinations for which the mean expression of one of the interacting components was 0 or it didn’t pass the threshold percentage of cells being expressed within a given cluster.

rapids_singlecell.gr.co_occurrence

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
['{cluster_key}']
```

Example 2 (unknown):
```unknown
pandas.DataFrame
```

Example 3 (unknown):
```unknown
typing.Sequence
```

Example 4 (unknown):
```unknown
alpha_beta_gamma
```

Example 5 (unknown):
```unknown
statsmodels.stats.multitest.multipletests()
```

Example 6 (unknown):
```unknown
'interactions'
```

Example 7 (unknown):
```unknown
corr_method != None
```

Example 8 (unknown):
```unknown
interactions
```

Example 9 (unknown):
```unknown
corr_method != None
```

Example 10 (unknown):
```unknown
omnipath.interactions.import_intercell_network()
```

Example 11 (unknown):
```unknown
{'categories': 'ligand'}
```

Example 12 (unknown):
```unknown
omnipath.interactions.import_intercell_network()
```

Example 13 (unknown):
```unknown
{'categories': 'receptor'}
```

Example 14 (unknown):
```unknown
omnipath.interactions.import_intercell_network()
```

Example 15 (unknown):
```unknown
copy = True
```

Example 16 (unknown):
```unknown
pandas.DataFrame
```

Example 17 (unknown):
```unknown
pandas.DataFrame
```

Example 18 (unknown):
```unknown
pandas.DataFrame
```

Example 19 (unknown):
```unknown
['{key_added}']
```

---

## rapids_singlecell.pp.scale — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.scale.html

**Contents:**
- rapids_singlecell.pp.scale
- Contents
- rapids_singlecell.pp.scale#

Scales matrix to unit variance and clips values

If False, omit zero-centering variables, which allows to handle sparse input efficiently.

Clip (truncate) to this value after scaling. If None, do not clip.

Whether this function should be performed inplace. If an AnnData object is passed, this also determines if a copy is returned.

If provided, which element of layers to scale.

If provided, which element of obsm to scale.

Restrict both the derivation of scaling parameters and the scaling itself to a certain set of observations. The mask is specified as a boolean array or a string referring to an array in obs. If the matrix is in csc format and a mask is provided, the matrix will be transformed to csr format.

If True, update AnnData with results. Otherwise, return results. See below for details of what is returned.

Union[spmatrix, ndarray, None]

Returns a scaled copy or updates adata with a scaled version of the original X and adata.layers['layer'], depending on inplace.

rapids_singlecell.pp.regress_out

rapids_singlecell.pp.pca

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
adata.layers['layer']
```

---

## scanpy-GPU — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/scanpy_gpu.html

**Contents:**
- scanpy-GPU
- Contents
- scanpy-GPU#
- Preprocessing pp#
  - Basic Preprocessing#
  - Batch effect correction#
  - Doublet detection#
  - Neighbors#
- Tools: tl#
  - Embedding#
  - Clustering#
  - Gene scores, Cell cycle#
  - Marker genes#
- Plotting#

These functions offer accelerated near drop-in replacements for common tools provided by scanpy.

Filtering of highly-variable genes, batch-effect correction, per-cell normalization.

Any transformation of the data matrix that is not a tool. Other than tools, preprocessing steps usually don’t return an easily interpretable annotation, but perform a basic transformation on the data matrix.

pp.calculate_qc_metrics(adata, *[, ...])

Calculates basic qc Parameters.

pp.filter_cells(data, *[, min_counts, ...])

Filter cell outliers based on counts and numbers of genes expressed.

pp.filter_genes(data, *[, min_counts, ...])

Filter genes based on number of cells or counts.

pp.normalize_total(adata, *[, target_sum, ...])

Normalizes rows in matrix so they sum to target_sum.

pp.log1p(adata, *[, layer, obsm, inplace, copy])

Calculated the natural logarithm of one plus the sparse matrix.

pp.highly_variable_genes(adata, *[, layer, ...])

Annotate highly variable genes.

pp.regress_out(adata, keys, *[, layer, ...])

Use linear regression to adjust for the effects of unwanted noise and variation.

pp.scale(adata, *[, zero_center, max_value, ...])

Scales matrix to unit variance and clips values

pp.pca(adata[, n_comps, layer, zero_center, ...])

Performs PCA using the cuml decomposition function.

pp.normalize_pearson_residuals(adata, *[, ...])

Applies analytic Pearson residual normalization, based on Lause21.

pp.flag_gene_family(adata, *, gene_family_name)

Flags a gene or gene_family in .var with boolean.

pp.filter_highly_variable(adata)

Filters the AnnData object for highly_variable genes.

pp.harmony_integrate(adata, key, *[, basis, ...])

Use harmonypy to integrate different experiments.

pp.scrublet(adata[, adata_sim, batch_key, ...])

Predict doublets using Scrublet.

pp.scrublet_simulate_doublets(adata, *[, ...])

Simulate doublets by adding the counts of random observed transcriptome pairs.

pp.neighbors(adata[, n_neighbors, n_pcs, ...])

Compute a neighborhood graph of observations with cuml.

pp.bbknn(adata[, neighbors_within_batch, ...])

Batch balanced KNN, altering the KNN procedure to identify each cell's top neighbours in each batch separately instead of the entire cell pool with no accounting for batch.

tools offers tools for the accelerated processing of AnnData. For visualization use scanpy.pl.

tl.umap(adata, *[, min_dist, spread, ...])

Embed the neighborhood graph using UMAP's cuml implementation.

tl.tsne(adata[, n_pcs, use_rep, perplexity, ...])

Performs t-distributed stochastic neighborhood embedding (tSNE) using cuml library.

tl.diffmap(adata[, n_comps, neighbors_key, ...])

Diffusion maps has been proposed for visualizing single-cell data.

tl.draw_graph(adata, *[, init_pos, max_iter])

Force-directed graph drawing with cugraph's implementation of Force Atlas 2.

tl.mde(adata, *[, device, n_neighbors, ...])

Util to run pymde.preserve_neighbors() for visualization of single cell embeddings.

tl.embedding_density(adata[, basis, ...])

Calculate the density of cells in an embedding (per condition).

tl.louvain(adata[, resolution, restrict_to, ...])

Performs Louvain clustering using cuGraph, which implements the method described in:

tl.leiden(adata[, resolution, random_state, ...])

Performs Leiden clustering using cuGraph, which implements the method described in:

tl.kmeans(adata[, n_clusters, n_pcs, ...])

KMeans is a basic but powerful clustering method which is optimized via Expectation Maximization.

tl.score_genes(adata, gene_list, *[, ...])

tl.score_genes_cell_cycle(adata, *, s_genes, ...)

Score cell cycle genes

tl.rank_genes_groups_logreg(adata, groupby, *)

Rank genes for characterizing groups.

For plotting please use scanpy’s plotting API scanpy.pl.

rapids_singlecell.pp.calculate_qc_metrics

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
pp.calculate_qc_metrics
```

Example 2 (unknown):
```unknown
pp.filter_cells
```

Example 3 (unknown):
```unknown
pp.filter_genes
```

Example 4 (unknown):
```unknown
pp.normalize_total
```

Example 5 (unknown):
```unknown
pp.highly_variable_genes
```

Example 6 (unknown):
```unknown
pp.regress_out
```

Example 7 (unknown):
```unknown
pp.normalize_pearson_residuals
```

Example 8 (unknown):
```unknown
pp.flag_gene_family
```

Example 9 (unknown):
```unknown
pp.filter_highly_variable
```

Example 10 (unknown):
```unknown
pp.harmony_integrate
```

Example 11 (unknown):
```unknown
pp.scrublet
```

Example 12 (unknown):
```unknown
pp.scrublet_simulate_doublets
```

Example 13 (unknown):
```unknown
pp.neighbors
```

Example 14 (unknown):
```unknown
tl.draw_graph
```

Example 15 (unknown):
```unknown
pymde.preserve_neighbors()
```

Example 16 (unknown):
```unknown
tl.embedding_density
```

Example 17 (unknown):
```unknown
tl.score_genes
```

Example 18 (unknown):
```unknown
tl.score_genes_cell_cycle
```

Example 19 (unknown):
```unknown
tl.rank_genes_groups_logreg
```

---

## Spatial Autocorrelation in Spatial Data — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/notebooks/04_spatial_autocorr.html

**Contents:**
- Spatial Autocorrelation in Spatial Data
- Contents
- Spatial Autocorrelation in Spatial Data#
- Constructing a Spatial Graph#
- Moran’s I#
- Geary’s C#

Author: Severin Dicks Copyright scverse

In this notebook, we explore spatial autocorrelation metrics, specifically Moran’s I and Geary’s C, to assess the spatial organization of gene expression patterns.

We demonstrate how to compute these metrics using Squidpy and rapids-singlecell, highlighting their application in detecting spatially structured genes within tissue sections.

Spatial autocorrelation helps reveal biological patterns such as niche-specific expression and spatial gradients, providing insights into tissue architecture.

Before computing spatial autocorrelation, we first need to build a spatial neighbors graph, which defines spatial relationships between cells or tissue spots.

We use Squidpy to compute the graph based on spatial coordinates stored in adata.obsm["spatial"]

To assess spatial structure in gene expression, we compute spatial autocorrelation, which measures how gene expression levels are spatially distributed across tissue sections.

18078 rows × 9 columns

In addition to Moran’s I, we compute Geary’s C, another spatial autocorrelation metric. While Moran’s I captures global spatial structure, Geary’s C is more sensitive to local differences, highlighting regions with abrupt expression changes.

use_sparse=True Enables sparse computation, preventing full matrix densification. This optimization is handled efficiently in the GPU kernel, significantly reducing memory usage. Moran’s I also supports use_sparse=True, allowing for efficient computation on large datasets.

18078 rows × 9 columns

To explore spatial patterns in gene expression, we use Squidpy’s spatial scatter plot, which overlays expression values onto the spatial coordinates of cells or tissue spots.

We visualize the expression of Mbp (myelin-associated) and Nrgn (neuronal marker):

Pearson Residues Example

Out-of-Core Single-Cell Analysis with RAPIDS-SingleCell & Dask

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import squidpy as sq
import rapids_singlecell as rsc
import cupy as cp
```

Example 2 (python):
```python
import rmm
from rmm.allocators.cupy import rmm_cupy_allocator

rmm.reinitialize(
    managed_memory=False,  # Allows oversubscription
    pool_allocator=True,  # default is False
    devices=0,  # GPU device IDs to register. By default registers only GPU 0.
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 3 (python):
```python
adata = sq.datasets.visium_hne_adata()
```

Example 4 (python):
```python
adata.obsm["spatial"]
```

Example 5 (python):
```python
%%time
sq.gr.spatial_neighbors(adata)
```

Example 6 (unknown):
```unknown
CPU times: user 6 ms, sys: 89 μs, total: 6.08 ms
Wall time: 5.42 ms
```

Example 7 (python):
```python
genes = adata.var_names
```

Example 8 (python):
```python
%%time
rsc.gr.spatial_autocorr(adata, mode="moran", genes=genes, n_perms=100, use_sparse=False)
```

Example 9 (unknown):
```unknown
CPU times: user 396 ms, sys: 142 ms, total: 538 ms
Wall time: 533 ms
```

Example 10 (python):
```python
adata.uns["moranI"]
```

Example 11 (unknown):
```unknown
use_sparse=True
```

Example 12 (python):
```python
%%time
rsc.gr.spatial_autocorr(adata, mode="geary", genes=genes, n_perms=100, use_sparse=True)
```

Example 13 (unknown):
```unknown
CPU times: user 527 ms, sys: 40 ms, total: 567 ms
Wall time: 562 ms
```

Example 14 (python):
```python
adata.uns["gearyC"]
```

Example 15 (python):
```python
sq.pl.spatial_scatter(adata, color=["Mbp", "Nrgn"])
```

---

## rapids_singlecell.pp.normalize_total — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.normalize_total.html

**Contents:**
- rapids_singlecell.pp.normalize_total
- Contents
- rapids_singlecell.pp.normalize_total#

Normalizes rows in matrix so they sum to target_sum.

If None, after normalization, each observation (cell) has a total count equal to the median of total counts for observations (cells) before normalization.

Layer to normalize instead of X. If None, X is normalized.

Whether to update adata or return the matrix.

Whether to return a copy or update adata. Not compatible with inplace=False.

Union[AnnData, csr_matrix, ndarray, None]

Returns a normalized copy or updates adata with a normalized version of the original adata.X and adata.layers['layer'], depending on inplace.

rapids_singlecell.pp.filter_genes

rapids_singlecell.pp.log1p

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
normalize_total()
```

Example 2 (python):
```python
adata.layers['layer']
```

Example 3 (unknown):
```unknown
normalize_total()
```

---

## rapids_singlecell.tl.draw_graph — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.tl.draw_graph.html

**Contents:**
- rapids_singlecell.tl.draw_graph
- Contents
- rapids_singlecell.tl.draw_graph#

Force-directed graph drawing with cugraph’s implementation of Force Atlas 2. This is a reimplementation of scanpys function for GPU compute.

annData object with ‘neighbors’ field.

'paga'/True, None/False, or any valid 2d-.obsm key. Use precomputed coordinates for initialization. If False/None (the default), initialize randomly.

This controls the maximum number of levels/iterations of the Force Atlas algorithm. When specified the algorithm will terminate after no more than the specified number of iterations. No error occurs when the algorithm terminates in this manner. Good short-term quality can be achieved with 50-100 iterations. Above 1000 iterations is discouraged.

updates adata with the following fields. X_draw_graph_layout_faadata.obsmCoordinates of graph layout.

updates adata with the following fields.

Coordinates of graph layout.

rapids_singlecell.tl.diffmap

rapids_singlecell.tl.mde

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
draw_graph()
```

Example 2 (unknown):
```unknown
draw_graph()
```

---

## rapids_singlecell.gr.co_occurrence — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.gr.co_occurrence.html

**Contents:**
- rapids_singlecell.gr.co_occurrence
- Contents
- rapids_singlecell.gr.co_occurrence#

Compute co-occurrence probability of clusters.

Annotated data object.

Key for the cluster labels.

Key for the spatial coordinates.

Distances interval at which co-occurrence is computed. If int, uniformly spaced interval of the given size will be used.

If True, return the co-occurrence probability and the distance thresholds intervals.

tuple[np.ndarray, np.ndarray] | None

If copy = True, returns the co-occurrence probability and the distance thresholds intervals. Otherwise, modifies the adata with the following keys: anndata.AnnData.uns ['{cluster_key}_co_occurrence']['occ'] - the co-occurrence probabilities across interval thresholds. - anndata.AnnData.uns ['{cluster_key}_co_occurrence']['interval'] - the distance thresholds computed at interval.

If copy = True, returns the co-occurrence probability and the distance thresholds intervals.

Otherwise, modifies the adata with the following keys:

anndata.AnnData.uns ['{cluster_key}_co_occurrence']['occ'] - the co-occurrence probabilities

across interval thresholds. - anndata.AnnData.uns ['{cluster_key}_co_occurrence']['interval'] - the distance thresholds computed at interval.

rapids_singlecell.gr.spatial_autocorr

rapids_singlecell.gr.ligrec

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
co_occurrence()
```

Example 2 (unknown):
```unknown
copy = True
```

Example 3 (unknown):
```unknown
anndata.AnnData.uns
```

Example 4 (unknown):
```unknown
['{cluster_key}_co_occurrence']['occ']
```

Example 5 (unknown):
```unknown
anndata.AnnData.uns
```

Example 6 (unknown):
```unknown
['{cluster_key}_co_occurrence']['interval']
```

Example 7 (unknown):
```unknown
co_occurrence()
```

---

## rapids_singlecell.tl.diffmap — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.tl.diffmap.html

**Contents:**
- rapids_singlecell.tl.diffmap
- Contents
- rapids_singlecell.tl.diffmap#

Diffusion maps has been proposed for visualizing single-cell data.

This is a reimplementation of scanpys function.

The width (“sigma”) of the connectivity kernel is implicitly determined by the number of neighbors used to compute the single-cell graph in scanpy.pp.neighbors() or neighbors().

Annotated data matrix.

The number of dimensions of the representation.

If not specified, diffmap looks at .obsp['connectivities'] for neighbors connectivities If specified, diffmap looks at .obsp['neighbors_key_ connectivities'] for neighbors connectivities

Leave as is for the same behavior as sc.tl.diffmap

Leave as is for the same behavior as sc.tl.diffmap

updates adata with the following fields. X_diffmapnumpy.ndarray (adata.obsm)Diffusion map representation of data, which is the right eigen basis of the transition matrix with eigenvectors as columns. diffmap_evalsnumpy.ndarray (adata.uns)Array of size (number of eigen vectors). Eigenvalues of transition matrix.

updates adata with the following fields.

Diffusion map representation of data, which is the right eigen basis of the transition matrix with eigenvectors as columns.

Array of size (number of eigen vectors). Eigenvalues of transition matrix.

rapids_singlecell.tl.tsne

rapids_singlecell.tl.draw_graph

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
scanpy.pp.neighbors()
```

Example 2 (unknown):
```unknown
neighbors()
```

Example 3 (unknown):
```unknown
.obsp['connectivities']
```

Example 4 (unknown):
```unknown
.obsp['neighbors_key_ connectivities']
```

Example 5 (unknown):
```unknown
numpy.ndarray
```

Example 6 (unknown):
```unknown
diffmap_evals
```

Example 7 (unknown):
```unknown
numpy.ndarray
```

---

## Decoupler-GPU: Accelerated Transcriptional Regulatory Analysis — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/notebooks/02_decoupler.html

**Contents:**
- Decoupler-GPU: Accelerated Transcriptional Regulatory Analysis
- Contents
- Decoupler-GPU: Accelerated Transcriptional Regulatory Analysis#
- Retrieving Transcription Factor (TF) Regulons with Dorothea#
- Transcription Factor Activity Inference with ULM#
- Transcription Factor Activity Inference with MLM#
- Transcription Factor Activity Inference with AUCell#
- Retrieving Pathway Activity Models with PROGENy#
- Pathway Activity Inference with Weighted Sum (WSUM)#

Author: Severin Dicks Copyright scverse

In this notebook, we explore the updated Decoupler functions for inferring transcriptional regulatory activity, leveraging the GPU-accelerated implementation from rapids-singlecell.

By running these analyses on GPUs, we achieve faster computation and scalability for large single-cell datasets. We will apply Decoupler methods to estimate transcription factor (TF) activity and pathway activity, utilizing curated regulatory networks such as Dorothea and PROGENy.

We start by retrieving the Dorothea gene regulatory network, which provides curated transcription factor (TF) target interactions. Dorothea assigns confidence levels (A, B, C, D, E), where A represents the highest confidence interactions. Here, we filter for high-confidence (A, B, C) interactions in human data:

To infer transcription factor (TF) activity, we use the Univariate Linear Model (ULM) from Decoupler. ULM estimates the regulatory influence of TFs on gene expression by fitting a linear model for each TF-gene interaction.

We apply ULM using the Dorothea regulatory network retrieved earlier.

Next, we infer transcription factor (TF) activity using the Multivariate Linear Model (MLM) from Decoupler. Unlike ULM, which considers each TF independently, MLM accounts for multiple TFs simultaneously, providing a more comprehensive estimation of regulatory influences.

Next, we infer transcription factor (TF) activity using AUCell from Decoupler. AUCell estimates TF activity based on the enrichment of TF target genes within the top-expressed genes in each cell. Unlike regression-based methods (ULM, MLM), AUCell is a rank-based approach that does not assume linear relationships.

To assess pathway activity, we use PROGENy, a curated model that links gene expression to pathway activity scores. PROGENy provides a data-driven approach to infer the activity of major signaling pathways by leveraging transcriptional signatures derived from perturbation experiments.

We retrieve the top 100 most informative target genes for each pathway in human data

Next, we infer pathway activity using the Weighted Sum (WSUM) method from Decoupler. WSUM estimates pathway activity by computing a weighted sum of target gene expression values, where gene weights reflect their importance in the pathway model (e.g., from PROGENy).

Pearson Residues Example

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import rapids_singlecell as rsc
import scanpy as sc
import rmm
import cupy as cp
import decoupler as dc
from rmm.allocators.cupy import rmm_cupy_allocator
rmm.reinitialize(
    managed_memory=False, # Allows oversubscription
    pool_allocator=True, # default is False
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 2 (python):
```python
adata = sc.read_h5ad("h5/dli_decoupler.h5ad")
```

Example 3 (python):
```python
adata = adata.raw.to_adata()
```

Example 4 (python):
```python
rsc.get.anndata_to_GPU(adata)
```

Example 5 (unknown):
```unknown
net = dc.get_dorothea(organism='human', levels=['A','B','C'])
```

Example 6 (python):
```python
%%time
rsc.dcg.run_ulm(mat=adata, net=net, source='source', target='target', weight='weight', verbose=True, use_raw = False, pre_load=True)
```

Example 7 (unknown):
```unknown
Running ulm on mat with 213082 samples and 28065 targets for 296 sources.
CPU times: user 12.3 s, sys: 128 ms, total: 12.4 s
Wall time: 12.4 s
```

Example 8 (python):
```python
acts = dc.get_acts(adata, obsm_key='ulm_estimate')
```

Example 9 (python):
```python
sc.pl.embedding(acts,basis="X_umap_harmony", color=["cell_type", "GATA3"], cmap='RdBu_r',ncols=1)
sc.pl.violin(acts, keys=['GATA3'], groupby='cell_type', rotation=90, size = 0)
```

Example 10 (python):
```python
%%time
rsc.dcg.run_mlm(mat=adata, net=net, source='source', target='target', weight='weight', verbose=True, use_raw = False, pre_load=True)
```

Example 11 (unknown):
```unknown
Running mlm on mat with 213082 samples and 28065 targets for 296 sources.
CPU times: user 13.1 s, sys: 285 ms, total: 13.4 s
Wall time: 13.3 s
```

Example 12 (python):
```python
%%time
rsc.dcg.run_aucell(mat=adata, net=net, source='source', target='target', verbose=True, use_raw = False, pre_load=True)
```

Example 13 (unknown):
```unknown
Running aucell on mat with 213082 samples and 28065 targets for 296 sources.
CPU times: user 33 s, sys: 224 ms, total: 33.2 s
Wall time: 33 s
```

Example 14 (python):
```python
acts = dc.get_acts(adata, obsm_key='aucell_estimate')
```

Example 15 (python):
```python
sc.pl.embedding(acts,basis="X_umap_harmony", color=["cell_type", "GATA3"], cmap='RdBu_r',ncols=1)
sc.pl.violin(acts, keys=['GATA3'], groupby='cell_type', rotation=90, size = 0)
```

Example 16 (unknown):
```unknown
model = dc.get_progeny(organism="human", top=100)
```

Example 17 (python):
```python
%%time
rsc.dcg.run_wsum(mat=adata, net=model, source='source', target='target', weight='weight', verbose=True, use_raw = False, pre_load=True)
```

Example 18 (unknown):
```unknown
Running wsum on mat with 213082 samples and 28065 targets for 14 sources.
CPU times: user 39 s, sys: 209 ms, total: 39.2 s
Wall time: 38.9 s
```

---

## rapids_singlecell.pp.flag_gene_family — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.flag_gene_family.html

**Contents:**
- rapids_singlecell.pp.flag_gene_family
- Contents
- rapids_singlecell.pp.flag_gene_family#

Flags a gene or gene_family in .var with boolean. (e.g all mitochondrial genes). Please only choose gene_family prefix or gene_list

name of columns in .var where you want to store informationa as a boolean

prefix of the gene family (eg. mt- for all mitochondrial genes in mice)

list of genes to flag in .var

adds the boolean column in .var

rapids_singlecell.pp.normalize_pearson_residuals

rapids_singlecell.pp.filter_highly_variable

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
flag_gene_family()
```

Example 2 (unknown):
```unknown
flag_gene_family()
```

---

## rapids_singlecell.pp.normalize_pearson_residuals — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.pp.normalize_pearson_residuals.html

**Contents:**
- rapids_singlecell.pp.normalize_pearson_residuals
- Contents
- rapids_singlecell.pp.normalize_pearson_residuals#

Applies analytic Pearson residual normalization, based on Lause21. The residuals are based on a negative binomial offset model with overdispersion theta shared across genes. By default, residuals are clipped to sqrt(n_obs) and overdispersion theta=100 is used.

The negative binomial overdispersion parameter theta for Pearson residuals. Higher values correspond to less overdispersion (var = mean + mean^2/theta), and theta=np.Inf corresponds to a Poisson model.

Determines if and how residuals are clipped: If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior). If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.Inf for no clipping.

If True, checks if counts in selected layer are integers as expected by this function, and return a warning if non-integers are found. Otherwise, proceed without checking. Setting this to False can speed up code for large datasets.

Layer to use as input instead of X. If None, X is used.

If True, update AnnData with results. Otherwise, return results. See below for details of what is returned.

If inplace=True, X or the selected layer in layers is updated with the normalized values. If inplace=False the normalized matrix is returned.

rapids_singlecell.pp.pca

rapids_singlecell.pp.flag_gene_family

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
normalize_pearson_residuals()
```

Example 2 (unknown):
```unknown
sqrt(n_obs)
```

Example 3 (unknown):
```unknown
(var = mean + mean^2/theta)
```

Example 4 (python):
```python
theta=np.Inf
```

Example 5 (python):
```python
clip=np.Inf
```

Example 6 (unknown):
```unknown
inplace=True
```

Example 7 (unknown):
```unknown
inplace=False
```

Example 8 (unknown):
```unknown
normalize_pearson_residuals()
```

---

## rapids_singlecell.pp.scrublet — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.scrublet.html

**Contents:**
- rapids_singlecell.pp.scrublet
- Contents
- rapids_singlecell.pp.scrublet#

Predict doublets using Scrublet.

Predict cell doublets using a nearest-neighbor classifier of observed transcriptomes and simulated doublets. Works best if the input is a raw (unnormalized) counts matrix from a single sample or a collection of similar samples from the same experiment. This function is a wrapper around functions that pre-process using rapids-singlecell and directly call functions of Scrublet(). You may also undertake your own preprocessing, simulate doublets with scrublet_simulate_doublets(), and run the core scrublet function scrublet() with adata_sim set.

The annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes. Expected to be un-normalised where adata_sim is not supplied, in which case doublets will be simulated and pre-processing applied to both objects. If adata_sim is supplied, this should be the observed transcriptomes processed consistently (filtering, transform, normalisaton, hvg) with adata_sim.

(Advanced use case) Optional annData object generated by scrublet_simulate_doublets(), with same number of vars as adata. This should have been built from adata_obs after filtering genes and cells and selecting highly-variable genes.

Optional obs column name discriminating between batches.

Number of doublets to simulate relative to the number of observed transcriptomes.

Where adata_sim not supplied, the estimated doublet rate for the experiment.

Where adata_sim not supplied, uncertainty in the expected doublet rate.

Where adata_sim not supplied, rate for sampling UMIs when creating synthetic doublets. If 1.0, each doublet is created by simply adding the UMI counts from two randomly sampled observed transcriptomes. For values less than 1, the UMI counts are added and then randomly sampled at the specified rate.

Distance metric used when finding nearest neighbors. For list of valid values, see the documentation cuml.neighbors.NearestNeighbors.

If True, normalize the data such that each gene has a variance of 1. cuml.decomposition.tsvd.TruncatedSVD will be used for dimensionality reduction, unless mean_center is True.

Whether to use log1p() to log-transform the data prior to PCA.

If True, center the data such that each gene has a mean of 0. cuml.decomposition.pca.PCA will be used for dimensionality reduction.

Number of principal components used to embed the transcriptomes prior to k-nearest-neighbor graph construction.

Does not affect the results, just here to stay consistent with scanpy.pp.scrublet().

If True, return (in .uns) the parent transcriptomes that generated the doublet neighbors of each observed transcriptome. This information can be used to infer the cell states that generated a given doublet state.

Number of neighbors used to construct the KNN graph of observed transcriptomes and simulated doublets. If None, this is automatically set to np.round(0.5 * np.sqrt(n_obs)).

Doublet score threshold for calling a transcriptome a doublet. If None, this is set automatically by looking for the minimum between the two modes of the doublet_scores_sim_ histogram. It is best practice to check the threshold visually using the doublet_scores_sim_ histogram and/or based on co-localization of predicted doublets in a 2-D embedding.

If True, log progress updates.

If True, return a copy of the input adata with Scrublet results added. Otherwise, Scrublet results are added in place.

Initial state for doublet simulation and nearest neighbors.

if copy=True it returns or else adds fields to adata. Those fields: .obs['doublet_score']Doublet scores for each observed transcriptome .obs['predicted_doublet']Boolean indicating predicted doublet status .uns['scrublet']['doublet_scores_sim']Doublet scores for each simulated doublet transcriptome .uns['scrublet']['doublet_parents']Pairs of .obs_names used to generate each simulated doublet transcriptome .uns['scrublet']['parameters']Dictionary of Scrublet parameters

if copy=True it returns or else adds fields to adata. Those fields:

Doublet scores for each observed transcriptome

Boolean indicating predicted doublet status

Doublet scores for each simulated doublet transcriptome

Pairs of .obs_names used to generate each simulated doublet transcriptome

Dictionary of Scrublet parameters

Run Scrublet’s doublet simulation separately for advanced usage.

Plot histogram of doublet scores for observed transcriptomes and simulated doublets.

rapids_singlecell.pp.harmony_integrate

rapids_singlecell.pp.scrublet_simulate_doublets

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
scrublet_simulate_doublets()
```

Example 2 (unknown):
```unknown
scrublet_simulate_doublets()
```

Example 3 (unknown):
```unknown
'chebyshev'
```

Example 4 (unknown):
```unknown
'manhattan'
```

Example 5 (unknown):
```unknown
'correlation'
```

Example 6 (unknown):
```unknown
'inner_product'
```

Example 7 (unknown):
```unknown
'euclidean'
```

Example 8 (unknown):
```unknown
'minkowski'
```

Example 9 (unknown):
```unknown
'jensenshannon'
```

Example 10 (unknown):
```unknown
'cityblock'
```

Example 11 (unknown):
```unknown
'haversine'
```

Example 12 (unknown):
```unknown
'sqeuclidean'
```

Example 13 (unknown):
```unknown
'chebyshev'
```

Example 14 (unknown):
```unknown
'cityblock'
```

Example 15 (unknown):
```unknown
'euclidean'
```

Example 16 (unknown):
```unknown
'hellinger'
```

Example 17 (unknown):
```unknown
'inner_product'
```

Example 18 (unknown):
```unknown
'manhattan'
```

Example 19 (unknown):
```unknown
'minkowski'
```

Example 20 (unknown):
```unknown
'euclidean'
```

Example 21 (unknown):
```unknown
cuml.neighbors.NearestNeighbors
```

Example 22 (unknown):
```unknown
cuml.decomposition.tsvd.TruncatedSVD
```

Example 23 (unknown):
```unknown
mean_center
```

Example 24 (unknown):
```unknown
cuml.decomposition.pca.PCA
```

Example 25 (unknown):
```unknown
scanpy.pp.scrublet()
```

Example 26 (python):
```python
np.round(0.5 * np.sqrt(n_obs))
```

Example 27 (unknown):
```unknown
doublet_scores_sim_
```

Example 28 (unknown):
```unknown
doublet_scores_sim_
```

Example 29 (unknown):
```unknown
RandomState
```

Example 30 (unknown):
```unknown
.obs['doublet_score']
```

Example 31 (unknown):
```unknown
.obs['predicted_doublet']
```

Example 32 (unknown):
```unknown
.uns['scrublet']['doublet_scores_sim']
```

Example 33 (unknown):
```unknown
.uns['scrublet']['doublet_parents']
```

Example 34 (unknown):
```unknown
.uns['scrublet']['parameters']
```

Example 35 (unknown):
```unknown
scrublet_simulate_doublets()
```

Example 36 (unknown):
```unknown
scrublet_score_distribution()
```

---

## Welcome to the rapids-singlecell documentation — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_index.html

**Contents:**
- Welcome to the rapids-singlecell documentation
- Contents
- Welcome to the rapids-singlecell documentation#
- News#

rapids-singlecell provides GPU-accelerated single-cell analysis with an AnnData-first API. It is largely compatible with Scanpy and includes selected functionality from Squidpy and decoupler. Computations use CuPy and NVIDIA RAPIDS for performance on large datasets.

GPU acceleration: Common single-cell workflows on AnnData run on the GPU.

Ecosystem compatibility: Works with Scanpy APIs; includes pieces from Squidpy and decoupler.

Simple installation: Available via Conda and PyPI.

rapids-singlecell is part of the scverse® project (website, governance) and is fiscally sponsored by NumFOCUS. If you like scverse® and want to support our mission, please consider making a tax-deductible donation to help the project pay for developer time, professional services, travel, workshops, and a variety of other needs.

New to rapids-singlecell? Check out the installation guide.

The tutorials walk you through real-world applications of rapids-singlecell.

The API reference contains a detailed description of the rapids-singelcell API.

Find a bug? Interested in improving rapids-singlecell? Checkout our GitHub for the latest developments.

01.07.25 rapids-singlecell is now an scverse® core package

12.06.25 rapids-singlecell was highlighted in an other NVIDIA technical blog post

07.08.23 rapids-singlecell is now part of scverse® ecosystem.

04.08.23 Thanks to the great team at scverse® rapids-singlecell is now automatically tested with CI

27.06.23 I’m very honored to announce that I was invited to co-author a technical blog post that demonstrates the capabilities and performance of rapids-singlecell for NVIDIA.

© Copyright 2025, Severin Dicks.

---

## rapids_singlecell.tl.kmeans — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.tl.kmeans.html

**Contents:**
- rapids_singlecell.tl.kmeans
- Contents
- rapids_singlecell.tl.kmeans#

KMeans is a basic but powerful clustering method which is optimized via Expectation Maximization. It randomly selects K data points in X, and computes which samples are close to these points. For every cluster of points, a mean is computed (hence the name), and this becomes the new centroid.

Annotated data matrix.

Number of clusters to compute

Use this many PCs. If n_pcs==0 use .X if use_rep is None.

Use the indicated representation. 'X' or any key for .obsm is valid. If None, the representation is chosen automatically: For .n_vars < 50, .X is used, otherwise 'X_pca' is used. If 'X_pca' is not present, it’s computed with default parameters or n_pcs if present.

Number of initializations to run the KMeans algorithm

if you want results to be the same when you restart Python, select a state.

adata.obs key under which to add the cluster labels.

Whether to copy adata or modify it in place.

Additional keyword arguments for KMeans.

rapids_singlecell.tl.leiden

rapids_singlecell.tl.score_genes

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
use_rep is None
```

---

## Search - rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/search.html

**Contents:**
- Search

Please activate JavaScript to enable the search functionality.

© Copyright 2025, Severin Dicks.

---

## rapids_singlecell.pp.regress_out — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.regress_out.html

**Contents:**
- rapids_singlecell.pp.regress_out
- Contents
- rapids_singlecell.pp.regress_out#

Use linear regression to adjust for the effects of unwanted noise and variation.

Keys for numerical observation annotation on which to regress on.

Layer to regress instead of X. If None, X is regressed.

Whether to update adata or return the corrected matrix of adata.X and adata.layers.

Number of genes that should be processed together. If 'all' all genes will be processed together if .n_obs <100000. If None each gene will be analysed separately.

Print debugging information

Returns a corrected copy or updates adata with a corrected version of the original adata.X and adata.layers['layer'], depending on inplace.

rapids_singlecell.pp.highly_variable_genes

rapids_singlecell.pp.scale

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
regress_out()
```

Example 2 (python):
```python
adata.layers
```

Example 3 (python):
```python
adata.layers['layer']
```

Example 4 (unknown):
```unknown
regress_out()
```

---

## Decoupler-GPU — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_notebooks_02_decoupler.html

**Contents:**
- Decoupler-GPU
- Contents
- Decoupler-GPU#
- CollecTRI network#
- Transcription Factor Activity Inference with ULM#
- Transcription Factor Activity Inference with MLM#
- Transcription Factor Activity Inference with AUCell#

Accelerated Transcriptional Regulatory Analysis

Author: Severin Dicks Copyright scverse

In this notebook, we explore the updated Decoupler functions for inferring transcriptional regulatory activity, leveraging the GPU-accelerated implementation from rapids-singlecell.

By running these analyses on GPUs, we achieve faster computation and scalability for large single-cell datasets. We will apply Decoupler methods to estimate transcription factor (TF) activity and pathway activity, utilizing curated regulatory networks such as CollecTRI.

CollecTRI is a comprehensive resource containing a curated collection of TFs and their transcriptional targets compiled from 12 different resources. This collection provides an increased coverage of transcription factors and a superior performance in identifying perturbed TFs compared to other literature based GRNs such as DoRothEA. Similar to DoRothEA, interactions are weighted by their mode of regulation (activation or inhibition).

To infer transcription factor (TF) activity, we use the Univariate Linear Model (ULM) from Decoupler. ULM estimates the regulatory influence of TFs on gene expression by fitting a linear model for each TF-gene interaction.

We apply ULM using the Dorothea regulatory network retrieved earlier.

Next, we infer transcription factor (TF) activity using the Multivariate Linear Model (MLM) from Decoupler. Unlike ULM, which considers each TF independently, MLM accounts for multiple TFs simultaneously, providing a more comprehensive estimation of regulatory influences.

Next, we infer transcription factor (TF) activity using AUCell from Decoupler. AUCell estimates TF activity based on the enrichment of TF target genes within the top-expressed genes in each cell. Unlike regression-based methods (ULM, MLM), AUCell is a rank-based approach that does not assume linear relationships.

Pearson Residues Example

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import rapids_singlecell as rsc
import scanpy as sc
import rmm
import cupy as cp
import pandas as pd
import anndata as ad
import decoupler as dc
from rmm.allocators.cupy import rmm_cupy_allocator
rmm.reinitialize(
    managed_memory=False, # Allows oversubscription
    pool_allocator=True, # default is False
)
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 2 (python):
```python
adata = sc.read_h5ad("h5/dli_decoupler.h5ad")
```

Example 3 (python):
```python
adata = adata.raw.to_adata()
```

Example 4 (python):
```python
rsc.get.anndata_to_GPU(adata)
```

Example 5 (unknown):
```unknown
collectri = dc.op.collectri(organism="human",license="commercial")
```

Example 6 (python):
```python
%%time
rsc.dcg.ulm(data=adata, net=collectri, verbose = True, raw=False, bsize=10000, tmin=3)
```

Example 7 (unknown):
```unknown
CPU times: user 16.4 s, sys: 610 ms, total: 17 s
Wall time: 17 s
```

Example 8 (python):
```python
score = dc.pp.get_obsm(adata=adata, key="score_ulm")
```

Example 9 (python):
```python
sc.pl.embedding(score,basis="X_umap_harmony", color=["cell_type", "GATA3"], cmap='RdBu_r',ncols=1)
sc.pl.violin(score, keys=['GATA3'], groupby='cell_type', rotation=90, size = 0)
```

Example 10 (python):
```python
%%time
rsc.dcg.mlm(data=adata, net=collectri, verbose = True, raw=False, bsize=10000, tmin=3)
```

Example 11 (unknown):
```unknown
CPU times: user 14.1 s, sys: 1.19 s, total: 15.3 s
Wall time: 15.2 s
```

Example 12 (python):
```python
%%time
rsc.dcg.aucell(data=adata, net=collectri, verbose = True, raw=False, bsize=5000, tmin=3)
```

Example 13 (unknown):
```unknown
CPU times: user 31.2 s, sys: 152 ms, total: 31.4 s
Wall time: 31.3 s
```

Example 14 (python):
```python
score = dc.pp.get_obsm(adata=adata, key="score_aucell")
```

Example 15 (python):
```python
sc.pl.embedding(score,basis="X_umap_harmony", color=["cell_type", "GATA3"], cmap='RdBu_r',ncols=1)
sc.pl.violin(score, keys=['GATA3'], groupby='cell_type', rotation=90, size = 0)
```

Example 16 (python):
```python
model = pd.read_parquet("nets/progeny.parquet")
```

---

## rapids_singlecell.dcg.waggr — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.dcg.waggr.html

**Contents:**
- rapids_singlecell.dcg.waggr
- Contents
- rapids_singlecell.dcg.waggr#

Weighted Aggregate (WAGGR) :cite:`decoupler`.

This approach aggregates the molecular features \(x_i\) from one observation \(i\) with the feature weights \(w\) of a given feature set \(j\) into an enrichment score \(ES\).

This method can use any aggregation function, which by default is the weighted mean.

Another simpler option is the weighted sum.

Alternatively, this method can also take any defined function \(f\) as long at it aggregates \(x_i\) and \(w\) into a single \(ES\).

This functionality makes it relatively easy to implement and try new enrichment methods.

When multiple random permutations are done (times > 1), statistical significance is assessed via empirical testing.

\(ES_{rand}\) are the enrichment scores of the random permutations

\(P\) is the total number of permutations

Additionally, \(ES\) is updated to a normalized enrichment score \(NES\).

\(\sigma\) is the standard deviation

Finally, the obtained \(p_{value}\) are adjusted by Benjamini-Hochberg correction.

AnnData instance, DataFrame or tuple of [matrix, samples, features].

Dataframe in long format. Must include source and target columns, and optionally a weight column.

Minimum number of targets per source. Sources with fewer targets will be removed.

Layer key name of an anndata.AnnData instance.

Whether to use the .raw attribute of anndata.AnnData.

Whether to remove empty observations (rows) or features (columns).

For large datasets in sparse format, this parameter controls how many observations are processed at once. Increasing this value speeds up computation but uses more memory.

Whether to display progress messages and additional execution details.

Whether to pre-load the data into memory. If True, the data will be pre-loaded into memory before processing.

Whether to use GPU for adjusting p-values.

Function to compute enrichment statistic from omics readouts (x) and feature weights (w). Provided function must contain x and w arguments and output a single float. By default, ‘wmean’ and ‘wsum’ are implemented.

Number of random permutations to do.

Enrichment scores \(ES\) and, if applicable, adjusted \(p_{value}\) by Benjamini-Hochberg.

rapids_singlecell.dcg.aucell

rapids_singlecell.dcg.zscore

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata.AnnData
```

Example 2 (unknown):
```unknown
anndata.AnnData
```

Example 3 (python):
```python
import decoupler as dc

adata, net = dc.ds.toy()
dc.mt.waggr(adata, net, tmin=3)
```

---

## rapids_singlecell.tl.umap — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.tl.umap.html

**Contents:**
- rapids_singlecell.tl.umap
- Contents
- rapids_singlecell.tl.umap#

Embed the neighborhood graph using UMAP’s cuml implementation.

UMAP (Uniform Manifold Approximation and Projection) is a manifold learning technique suitable for visualizing high-dimensional data. Besides tending to be faster than tSNE, it optimizes the embedding such that it best reflects the topology of the data, which we represent throughout rapids-singlecell using a neighborhood graph. tSNE, by contrast, optimizes the distribution of nearest-neighbor distances in the embedding such that these best match the distribution of distances in the high-dimensional space.

Annotated data matrix.

The effective minimum distance between embedded points. Smaller values will result in a more clustered/clumped embedding where nearby points on the manifold are drawn closer together, while larger values will result on a more even dispersal of points. The value should be set relative to the spread value, which determines the scale at which embedded points will be spread out.

The effective scale of embedded points. In combination with min_dist this determines how clustered/clumped the embedded points are.

The number of dimensions of the embedding.

The number of iterations (epochs) of the optimization. Called n_epochs in the original UMAP.

The initial learning rate for the embedding optimization.

The number of negative edge/1-simplex samples to use per positive edge/1-simplex sample in optimizing the low dimensional embedding.

How to initialize the low dimensional embedding. Called init in the original UMAP. Options are: ’auto’: chooses ‘spectral’ for 'n_samples' < 1000000, ‘random’ otherwise. ’spectral’: use a spectral embedding of the graph. ’random’: assign initial embedding positions at random. ’paga’: use the paga() layout as initial embedding positions. Array of shape (n_obs, 2) Any key for obsm Note If your embedding looks odd it’s recommended setting init_pos to ‘random’.

How to initialize the low dimensional embedding. Called init in the original UMAP. Options are:

’auto’: chooses ‘spectral’ for 'n_samples' < 1000000, ‘random’ otherwise.

’spectral’: use a spectral embedding of the graph.

’random’: assign initial embedding positions at random.

’paga’: use the paga() layout as initial embedding positions.

Array of shape (n_obs, 2)

If your embedding looks odd it’s recommended setting init_pos to ‘random’.

int, random_state is the seed used by the random number generator

More specific parameters controlling the embedding. If None these values are set automatically as determined by min_dist and spread.

More specific parameters controlling the embedding. If None these values are set automatically as determined by min_dist and spread.

If not specified, the embedding is stored as obsm['X_umap'] and the the parameters in uns['umap']. If specified, the embedding is stored as obsm[key_added] and the the parameters in uns[key_added].

If not specified, umap looks .uns[‘neighbors’] for neighbors settings and .obsp[‘connectivities’] for connectivities (default storage places for pp.neighbors). If specified, umap looks .uns[neighbors_key] for neighbors settings and .obsp[.uns[neighbors_key][‘connectivities_key’]] for connectivities.

Return a copy instead of writing to adata.

Depending on copy, returns or updates adata with the following fields. adata.obsm['X_umap' | key_added]ndarray (dtype float)UMAP coordinates of data. adata.uns['umap' | key_added]['params']dictUMAP parameters a, b, and random_state (if specified).

Depending on copy, returns or updates adata with the following fields.

UMAP coordinates of data.

UMAP parameters a, b, and random_state (if specified).

rapids_singlecell.pp.bbknn

rapids_singlecell.tl.tsne

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
'n_samples' < 1000000
```

Example 2 (unknown):
```unknown
random_state
```

Example 3 (unknown):
```unknown
[key_added]
```

Example 4 (unknown):
```unknown
[key_added]
```

Example 5 (python):
```python
adata.obsm['X_umap' | key_added]
```

Example 6 (python):
```python
adata.uns['umap' | key_added]['params']
```

Example 7 (unknown):
```unknown
random_state
```

---

## Out-of-core with Dask (GPU) — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/Out_of_core.html

**Contents:**
- Out-of-core with Dask (GPU)
- Contents
- Out-of-core with Dask (GPU)#
- Start a Dask CUDA cluster#
  - A) NVLink / Performance preset (UCX + RMM pool, no managed memory)#
  - B) Capacity / Robustness preset (TCP + Managed memory)#
  - Notes#
- Loading AnnData lazily from Zarr (from the multi-GPU notebook)#
- Example: out-of-core preprocessing pipeline#
- Computing results explicitly#
- Persist and chunk sizes#
- Multi-GPU notes#
- Functions that support Dask#
- Troubleshooting#
- References#

Process datasets larger than GPU memory by chunking work with Dask while keeping arrays on the GPU via CuPy. Chunking also mitigates the CuPy sparse limit of .nnz ≤ 2**31-1 by operating on smaller blocks.

Choose one of these presets:

Best when the data fits across GPUs and you want fast P2P.

Best when you need to stretch VRAM (slower P2P, but fewer OOMs).

threads_per_worker=1 is recommended for GPU workloads. More threads can be faster but often increase temporary allocations, causing VRAM spikes/overflows; some dask-cuda releases also showed leaks with multi-threaded workers. With row chunks around ~20,000, 4–5 threads can still work on many GPUs.

For capacity over speed, enable RMM managed memory (see {doc}MM). For highest peer-to-peer (NVLink) performance, prefer the RMM pool allocator and avoid managed memory.

Multi-GPU transport: use UCX (protocol="ucx") to enable NVLink. UCX typically uses more memory; TCP is more stable but slower.

UCX is not compatible with CUDA managed memory. For UCX/NVLink, disable managed memory. TCP can be used with managed memory.

Load AnnData from a Zarr store with X as a Dask array, and obs/var read eagerly. Chunk by rows.

Most functions operate lazily; use .compute() only when you need concrete values on the client. Operations with reductions (e.g., scaling, HVG selection, PCA) synchronize and may call compute() internally.

Persist after major transformations or filtering to materialize results in worker memory and shorten later graphs.

Recompute chunk sizes to help Dask plan evenly across workers.

Persisting loads data into GPU memory across workers. This can quickly cause OOM if the dataset does not fit. On sufficiently large clusters, persisting can be extremely fast and effective.

Use LocalCUDACluster(CUDA_VISIBLE_DEVICES="0,1,2,3") to scale across GPUs.

Ensure chunks are large enough to amortize scheduling but small enough to fit per-worker VRAM.

Combine with RMM pool allocator for speed, or managed memory for capacity (see Memory Management).

NVLink: peer-to-peer performance is best with the RMM pool allocator. Managed memory can reduce or prevent effective NVLink use.

The functions below are implemented to run on Dask‑backed AnnData with GPU arrays. Most steps are lazy; reduction steps may synchronize internally. This covers the most common out‑of‑core workflows and will expand over time.

calculate_qc_metrics()

highly_variable_genes() (flavors: cell_ranger, seurat_v3)

rank_genes_groups_logreg()

CUDA OOM while running: reduce chunk size, enable RMM managed memory, or filter earlier.

VRAM spikes or leaks: set threads_per_worker=1; limit task concurrency; consider TCP instead of UCX; restart workers to clear allocator state if needed.

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
.nnz ≤ 2**31-1
```

Example 2 (python):
```python
from dask.distributed import Client
from dask_cuda import LocalCUDACluster

# Example: use 8 local GPUs
cluster = LocalCUDACluster(
    CUDA_VISIBLE_DEVICES="0,1,2,3,4,5,6,7",
    protocol="ucx",
    threads_per_worker=1,           # GPU-safe default
    rmm_pool_size="80%",            # per-worker pool; % of free VRAM at start
    rmm_managed_memory=False,       # avoid UM to maximize P2P
    rmm_allocator_external_lib="cupy",  # auto-patch CuPy to use RMM
)
client = Client(cluster)
```

Example 3 (python):
```python
from dask.distributed import Client
from dask_cuda import LocalCUDACluster

cluster = LocalCUDACluster(
    CUDA_VISIBLE_DEVICES="0,1",     # scale as needed
    protocol="tcp",                 # TCP is often more predictable with UVM
    threads_per_worker=1,
    rmm_managed_memory=True,        # allow oversubscription (paging)
    rmm_allocator_external_lib="cupy",
)
client = Client(cluster)
```

Example 4 (unknown):
```unknown
threads_per_worker=1
```

Example 5 (unknown):
```unknown
protocol="ucx"
```

Example 6 (python):
```python
import anndata as ad
from packaging.version import parse as parse_version

if parse_version(ad.__version__) < parse_version("0.12.0rc1"):
    from anndata.experimental import read_elem_as_dask as read_dask
else:
    from anndata.experimental import read_elem_lazy as read_dask

import zarr

SPARSE_CHUNK_SIZE = 20_000
data_pth = "zarr/cell_atlas.zarr"  # example zarr path

f = zarr.open(data_pth)
X = f["X"]
shape = X.attrs["shape"]

adata = ad.AnnData(
    X=read_dask(X, (SPARSE_CHUNK_SIZE, shape[1])),
    obs=ad.io.read_elem(f["obs"]),
    var=ad.io.read_elem(f["var"]),
)
```

Example 7 (python):
```python
import rapids_singlecell as rsc
rsc.get.anndata_to_GPU(adata)
# Normalize and transform
rsc.pp.normalize_total(adata)
rsc.pp.log1p(adata)

# HVG selection
rsc.pp.highly_variable_genes(adata)
adata = adata[:, adata.var["highly_variable"]].copy()

# Scale and PCA
rsc.pp.scale(adata, zero_center=True, max_value=10)
rsc.pp.pca(adata, n_comps=50)
```

Example 8 (python):
```python
# Dense dask+cupy matrix → cupy
X_gpu = adata.X.compute()
```

Example 9 (python):
```python
# After filtering or transformations
adata.X = adata.X.persist()
adata.X.compute_chunk_sizes()
```

Example 10 (unknown):
```unknown
LocalCUDACluster(CUDA_VISIBLE_DEVICES="0,1,2,3")
```

Example 11 (unknown):
```unknown
calculate_qc_metrics()
```

Example 12 (unknown):
```unknown
normalize_total()
```

Example 13 (unknown):
```unknown
highly_variable_genes()
```

Example 14 (unknown):
```unknown
cell_ranger
```

Example 15 (unknown):
```unknown
score_genes()
```

Example 16 (unknown):
```unknown
rank_genes_groups_logreg()
```

Example 17 (unknown):
```unknown
aggregate()
```

Example 18 (unknown):
```unknown
threads_per_worker=1
```

---

## Multi-GPU Showcase with persist — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/notebooks/06-multi_gpu_show.html

**Contents:**
- Multi-GPU Showcase with persist
- Contents
- Multi-GPU Showcase with persist#
- Overview#
  - Key Advantages of Multi-GPU Computation#
  - Combining Multi-GPU with Out-of-Core Processing#
- Initializing a Multi-GPU Dask Cluster for RAPIDS#
  - Setting Up Memory Management with RMM#
  - Launching a Multi-GPU Dask Cluster#
  - Client
  - Cluster Info
  - LocalCUDACluster
  - Scheduler Info
  - Scheduler
  - Workers
    - Worker: 0
    - Worker: 1
    - Worker: 2
    - Worker: 3
    - Worker: 4
    - Worker: 5
    - Worker: 6
    - Worker: 7
- Loading Large Datasets into AnnData with Dask#
- Transferring AnnData to GPU and Persisting Data#
- Quality Control (QC) Metrics Calculation#
- Filtering Cells and Genes Without Additional Computation#
- Persisting and Optimizing Chunk Sizes After QC and Subsetting#
- Log Normalization (Fully Lazy Execution)#
- Storing the Processed Data in Memory#
- Selecting Highly Variable Genes#
- Rechunking the Expression Matrix for Multi-GPU Execution#
- Scaling Gene Expression (Requires Synchronization)#
- Principal Component Analysis (PCA) on GPU#

Author: Severin Dicks Copyright: scverse

In this notebook, we showcase the multi-GPU computation capabilities of rapids-singlecell using Dask, enabling the analysis of 11 million cells at unprecedented speed.

This notebook is run on a DGX system with 8 NVIDIA H100 GPUs, demonstrating how Dask can efficiently distribute computations across multiple GPUs.

By leveraging Dask and RAPIDS, we can:

Process massive single-cell datasets without exceeding memory limits.

Fully utilize all available GPUs, scaling performance across multiple devices.

Enable chunk-based execution, efficiently managing memory by loading only necessary data.

Multi-GPU processing and out-of-core execution can be combined to analyze even larger datasets that exceed GPU memory.

However, in this notebook, we focus purely on multi-GPU scaling without out-of-core execution.

This approach significantly accelerates large-scale single-cell analysis, making it feasible on high-performance hardware like DGX systems, while also being adaptable to multi-GPU workstations.

To fully utilize all 8 NVIDIA H100 GPUs on the DGX system, we initialize a multi-GPU Dask cluster and configure RAPIDS Memory Manager (RMM) for efficient memory handling across GPUs.

RAPIDS RMM (RAPIDS Memory Manager) helps optimize GPU memory usage by enabling managed memory, which improves memory efficiency when working with large-scale datasets.

We create a Dask CUDA cluster that utilizes all 8 GPUs for preprocessing and analysis.

rmm.reinitialize(managed_memory=True) → Enables unified memory management, allowing GPUs to handle memory allocation more dynamically.

cp.cuda.set_allocator(rmm_cupy_allocator) → Sets CuPy to use the RAPIDS memory allocator.

LocalCUDACluster(CUDA_VISIBLE_DEVICES=preprocessing_gpus)→ Launches a Dask cluster across all available GPUs.

client.run(set_mem) → Configures memory management on all worker nodes.

Client-1bf3fd3c-f2a6-11ef-bf2a-4a4018f16a38

Scheduler-3368ef1f-ea8b-4be5-9df6-dadffc3b36cd

To efficiently handle large-scale single-cell datasets, we load data directly from an HDF5 (h5) or Zarr file into an AnnData object using Dask arrays. This enables lazy loading, allowing data to be processed in chunks without exceeding memory limits.

We achieve this using read_elem_as_dask, which loads the expression matrix (X) as a Dask array

To leverage multi-GPU acceleration, we transfer the AnnData object to GPU memory and persist its Dask-backed expression matrix for efficient computation.

Step-by-Step Breakdown:

Move AnnData to GPU → rsc.get.anndata_to_GPU(adata)

Transfers all numerical data (.X) to GPU memory.

Persist the Expression Matrix → adata.X = adata.X.persist()

Keeps adata.X in memory across Dask workers, avoiding redundant recomputation.

Optimize Chunking → adata.X.compute_chunk_sizes()

Computes the exact chunk sizes for optimal Dask scheduling and memory usage.

Before proceeding with further analysis, we compute quality control (QC) metrics to assess dataset quality and filter out low-quality cells or genes.

We use rsc.pp.calculate_qc_metrics() to calculate key QC metrics

Although we are working with Dask-backed AnnData, this operation requires a synchronization step. This means that Dask computations must be evaluated immediately, so the process is not completely lazy like other out-of-core operations.

Instead of using sc.pp.filter_cells and sc.pp.filter_genes, we apply filtering directly using boolean indexing to avoid extra computation.

Why Use Direct Indexing Instead of Built-in Functions?

More Efficient with Dask → Avoids triggering additional computations.

Preserves Lazy Execution → Filtering is applied without forcing full dataset evaluation.

Copy is preferred → Using .copy() prevents views. Views slow down computations with Dask-backed AnnData.

After performing quality control (QC) and subsetting the dataset, we persist the Dask-backed expression matrix and optimize its chunk sizes for efficient multi-GPU execution. Persisting after filtering ensures that only high-quality, relevant data remains in memory.

Next, we apply log normalization to scale gene expression values. This step ensures that differences in sequencing depth across cells do not dominate downstream analysis.

After Log Normalization, we persist the updated expression matrix to store the new results in memory for efficient access.

To focus on the most informative features, we identify highly variable genes (HVGs) using the Cell Ranger method and subset the dataset accordingly.

Copy is preferred → Using .copy() prevents views. Views slow down computations with Dask-backed AnnData.

To optimize performance across 8 GPUs, we rechunk the expression matrix (adata.X) so that each GPU processes an equal portion of the dataset.

To standardize gene expression values, we apply feature scaling, We also persist the results to ensure fast accessibility

To reduce dimensionality while preserving meaningful variation, we perform Principal Component Analysis (PCA) using GPU acceleration.

Finalizing the Transformation with .compute() * After computing the principal components, the data remains lazy (Dask CuPy array). * Calling .compute() on adata.obsm["X_pca"] performs the final transformation, projecting the data onto the computed PCs and materializing the result as a fully computed CuPy array.

Out-of-Core Single-Cell Analysis with RAPIDS-SingleCell & Dask

1 Million Brain Cells

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import dask
import time


from dask_cuda import LocalCUDACluster
from dask.distributed import Client
```

Example 2 (unknown):
```unknown
rmm.reinitialize(managed_memory=True)
```

Example 3 (unknown):
```unknown
cp.cuda.set_allocator(rmm_cupy_allocator)
```

Example 4 (unknown):
```unknown
LocalCUDACluster(CUDA_VISIBLE_DEVICES=preprocessing_gpus)
```

Example 5 (unknown):
```unknown
client.run(set_mem)
```

Example 6 (python):
```python
%%time
import rmm
import cupy as cp

from rmm.allocators.cupy import rmm_cupy_allocator

def set_mem():
    rmm.reinitialize(managed_memory=True)
    cp.cuda.set_allocator(rmm_cupy_allocator)

preprocessing_gpus="0,1,2,3,4,5,6,7"
cluster = LocalCUDACluster(CUDA_VISIBLE_DEVICES=preprocessing_gpus)

client = Client(cluster)

client.run(set_mem)

client
```

Example 7 (unknown):
```unknown
CPU times: user 857 ms, sys: 486 ms, total: 1.34 s
Wall time: 33.1 s
```

Example 8 (python):
```python
import rapids_singlecell as rsc
import anndata as ad
```

Example 9 (unknown):
```unknown
read_elem_as_dask
```

Example 10 (python):
```python
from packaging.version import parse as parse_version

if parse_version(ad.__version__) < parse_version("0.12.0rc1"):
    from anndata.experimental import read_elem_as_dask as read_dask
else:
    from anndata.experimental import read_elem_lazy as read_dask

import zarr

SPARSE_CHUNK_SIZE = 20_000
data_pth = "zarr/cell_atlas.zarr" #11Million Cells
#data_pth = "zarr/nvidia_1.3M.zarr" #1.3Million Cells

f = zarr.open(data_pth)
X = f["X"]
shape = X.attrs["shape"]
adata = ad.AnnData(
    X = read_dask(X, (SPARSE_CHUNK_SIZE, shape[1])),
    obs = ad.io.read_elem(f["obs"]),
    var = ad.io.read_elem(f["var"])
)
```

Example 11 (python):
```python
rsc.get.anndata_to_GPU(adata)
```

Example 12 (python):
```python
adata.X = adata.X.persist()
```

Example 13 (python):
```python
adata.X.compute_chunk_sizes()
```

Example 14 (python):
```python
%%time
rsc.get.anndata_to_GPU(adata)
adata.X = adata.X.persist()
adata.X.compute_chunk_sizes()
```

Example 15 (unknown):
```unknown
CPU times: user 6.85 s, sys: 3.28 s, total: 10.1 s
Wall time: 1min 23s
```

Example 16 (python):
```python
rsc.pp.calculate_qc_metrics()
```

Example 17 (python):
```python
%%time
rsc.pp.calculate_qc_metrics(adata)
```

Example 18 (unknown):
```unknown
CPU times: user 2.93 s, sys: 562 ms, total: 3.49 s
Wall time: 18.1 s
```

Example 19 (python):
```python
sc.pp.filter_cells
```

Example 20 (python):
```python
sc.pp.filter_genes
```

Example 21 (python):
```python
%%time
adata = adata[(adata.obs["n_genes_by_counts"]<=10000) 
            & (adata.obs["n_genes_by_counts"]>=200)].copy()
adata = adata[:,adata.var["n_cells_by_counts"]>=10].copy()
```

Example 22 (unknown):
```unknown
CPU times: user 20.4 s, sys: 3.58 s, total: 23.9 s
Wall time: 23.1 s
```

Example 23 (python):
```python
%%time
adata.X = adata.X.persist()
adata.X.compute_chunk_sizes()
```

Example 24 (unknown):
```unknown
CPU times: user 9.6 s, sys: 3.18 s, total: 12.8 s
Wall time: 1min 27s
```

Example 25 (python):
```python
%%time
rsc.pp.normalize_total(adata,target_sum = 10000)
rsc.pp.log1p(adata)
```

Example 26 (unknown):
```unknown
CPU times: user 7.11 ms, sys: 328 μs, total: 7.44 ms
Wall time: 5.67 ms
```

Example 27 (python):
```python
adata.X = adata.X.persist()
adata.X.compute_chunk_sizes()
```

Example 28 (python):
```python
%%time
rsc.pp.highly_variable_genes(adata,n_top_genes=5000, flavor="cell_ranger")
adata = adata[:,adata.var.highly_variable].copy()
```

Example 29 (unknown):
```unknown
CPU times: user 32.9 s, sys: 15.6 ms, total: 32.9 s
Wall time: 32.4 s
```

Example 30 (python):
```python
n_rows = adata.shape[0]
n_cols = adata.shape[1]
rows_per_worker = (n_rows+8-1)//8
adata.X = adata.X.rechunk((rows_per_worker, n_cols)).persist()

adata.X.compute_chunk_sizes()
```

Example 31 (python):
```python
%%time
rsc.pp.scale(adata, zero_center= False)
adata.X = adata.X.persist()
adata.X.compute_chunk_sizes()
```

Example 32 (unknown):
```unknown
CPU times: user 241 ms, sys: 207 ms, total: 448 ms
Wall time: 3.27 s
```

Example 33 (python):
```python
adata.obsm["X_pca"]
```

Example 34 (python):
```python
%%time
rsc.pp.pca(adata, n_comps = 100,mask_var=None)
adata.obsm["X_pca"]=adata.obsm["X_pca"].persist()
adata.obsm["X_pca"].compute_chunk_sizes()
```

Example 35 (unknown):
```unknown
CPU times: user 711 ms, sys: 302 ms, total: 1.01 s
Wall time: 6.76 s
```

---

## rapids_singlecell.tl.leiden — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.tl.leiden.html

**Contents:**
- rapids_singlecell.tl.leiden
- Contents
- rapids_singlecell.tl.leiden#

Performs Leiden clustering using cuGraph, which implements the method described in:

Traag, V.A., Waltman, L., & van Eck, N.J. (2019). From Louvain to Leiden: guaranteeing well-connected communities. Sci. Rep., 9(1), 5233. DOI: 10.1038/s41598-019-41695-z

A parameter value controlling the coarseness of the clustering. (called gamma in the modularity formula). Higher values lead to more clusters.

Change the initialization of the optimization. Defaults to 0.

Called theta in the Leiden algorithm, this is used to scale modularity gain in Leiden refinement phase, to compute the probability of joining a random leiden community.

Restrict the clustering to the categories within the key for sample annotation, tuple needs to contain (obs_key, list_of_categories).

adata.obs key under which to add the cluster labels.

Sparse adjacency matrix of the graph, defaults to neighbors connectivities.

This controls the maximum number of levels/iterations of the Leiden algorithm. When specified, the algorithm will terminate after no more than the specified number of iterations. No error occurs when the algorithm terminates early in this manner.

If True, edge weights from the graph are used in the computation (placing more emphasis on stronger edges).

If not specified, leiden looks at .obsp['connectivities'] for neighbors connectivities. If specified, leiden looks at .obsp[.uns[neighbors_key]['connectivities_key']] for neighbors connectivities.

Use .obsp[obsp] as adjacency. You can’t specify both obsp and neighbors_key at the same time.

Data type to use for the adjacency matrix.

Whether to copy adata or modify it in place.

rapids_singlecell.tl.louvain

rapids_singlecell.tl.kmeans

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
(obs_key, list_of_categories)
```

Example 2 (unknown):
```unknown
.obsp['connectivities']
```

Example 3 (unknown):
```unknown
.obsp[.uns[neighbors_key]['connectivities_key']]
```

Example 4 (unknown):
```unknown
neighbors_key
```

Example 5 (python):
```python
<class 'numpy.float32'>
```

---

## rapids_singlecell.tl.louvain — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.tl.louvain.html

**Contents:**
- rapids_singlecell.tl.louvain
- Contents
- rapids_singlecell.tl.louvain#

Performs Louvain clustering using cuGraph, which implements the method described in:

Blondel, V.D., Guillaume, J.-L., Lambiotte, R., & Lefebvre, E. (2008). Fast unfolding of community hierarchies in large networks, J. Stat. Mech., P10008. DOI: 10.1088/1742-5468/2008/10/P10008

A parameter value controlling the coarseness of the clustering (called gamma in the modularity formula). Higher values lead to more clusters.

Restrict the clustering to the categories within the key for sample annotation, tuple needs to contain (obs_key, list_of_categories).

adata.obs key under which to add the cluster labels.

Sparse adjacency matrix of the graph, defaults to neighbors connectivities.

This controls the maximum number of levels/iterations of the Louvain algorithm. When specified the algorithm will terminate after no more than the specified number of iterations. No error occurs when the algorithm terminates early in this manner. Capped at 500 to prevent excessive runtime.

Modularity gain threshold for each level/iteration. If the gain of modularity between two levels of the algorithm is less than the given threshold then the algorithm stops and returns the resulting communities. Defaults to 1e-7.

If True, edge weights from the graph are used in the computation (placing more emphasis on stronger edges).

If not specified, louvain looks at .obsp['connectivities'] for neighbors connectivities. If specified, louvain looks at .obsp[.uns[neighbors_key]['connectivities_key']] for neighbors connectivities.

Use .obsp[obsp] as adjacency. You can’t specify both obsp and neighbors_key at the same time.

Data type to use for the adjacency matrix.

Whether to copy adata or modify it in place.

rapids_singlecell.tl.embedding_density

rapids_singlecell.tl.leiden

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
(obs_key, list_of_categories)
```

Example 2 (unknown):
```unknown
.obsp['connectivities']
```

Example 3 (unknown):
```unknown
.obsp[.uns[neighbors_key]['connectivities_key']]
```

Example 4 (unknown):
```unknown
.obsp[obsp]
```

Example 5 (unknown):
```unknown
neighbors_key
```

Example 6 (python):
```python
<class 'numpy.float32'>
```

---

## rapids_singlecell.get.anndata_to_GPU — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.get.anndata_to_GPU.html

**Contents:**
- rapids_singlecell.get.anndata_to_GPU
- Contents
- rapids_singlecell.get.anndata_to_GPU#

Transfers matrices and arrays to the GPU

Layer to use as input instead of X. If None, X is used.

If True, move all supported arrays and matrices on the GPU

Whether to return a copy or update adata.

Updates adata inplace or returns an updated copy

rapids_singlecell.get.aggregate

rapids_singlecell.get.anndata_to_CPU

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
anndata_to_GPU()
```

Example 2 (unknown):
```unknown
anndata_to_GPU()
```

---

## rapids_singlecell.tl.rank_genes_groups_logreg — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.tl.rank_genes_groups_logreg.html

**Contents:**
- rapids_singlecell.tl.rank_genes_groups_logreg
- Contents
- rapids_singlecell.tl.rank_genes_groups_logreg#

Rank genes for characterizing groups.

Annotated data matrix.

The key of the observations grouping to consider.

Subset of groups, e.g. ['g1', 'g2', 'g3'], to which comparison shall be restricted, or 'all' (default), for all groups.

Use raw attribute of adata if present.

If 'rest', compare each group to the union of the rest of the group. If a group identifier, compare with respect to this group.

The number of genes that appear in the returned tables. Defaults to all genes.

Key from adata.layers whose value will be used to perform tests on.

Updates adata with the following fields. namesstructured np.ndarray (.uns['rank_genes_groups'])Structured array to be indexed by group id storing the gene names. Ordered according to scores. scoresstructured np.ndarray (.uns['rank_genes_groups'])Structured array to be indexed by group id storing the z-score underlying the computation of a p-value for each gene for each group. Ordered according to scores.

Updates adata with the following fields.

Structured array to be indexed by group id storing the gene names. Ordered according to scores.

Structured array to be indexed by group id storing the z-score underlying the computation of a p-value for each gene for each group. Ordered according to scores.

rapids_singlecell.tl.score_genes_cell_cycle

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
rank_genes_groups_logreg()
```

Example 2 (python):
```python
adata.layers
```

Example 3 (unknown):
```unknown
.uns['rank_genes_groups']
```

Example 4 (unknown):
```unknown
.uns['rank_genes_groups']
```

Example 5 (unknown):
```unknown
rank_genes_groups_logreg()
```

---

## Release notes — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_release-notes_index.html

**Contents:**
- Release notes
- Contents
- Release notes#
- Version 0.13.0#
  - 0.13.4 the-future#
  - 0.13.3 2025-10-21#
  - 0.13.2 2025-09-02#
  - 0.13.1 2025-08-13#
  - 0.13.0 2025-08-06#
- Version 0.12.0#
  - 0.12.7 2025-06-10#
  - 0.12.6 2025-05-27#
  - 0.12.5 2025-05-23#
  - 0.12.4 2025-05-07#
  - 0.12.3 2025-04-11#
  - 0.12.2 2025-04-11#
  - 0.12.1 2025-03-10#
  - 0.12.0 2025-03-03#
- Version 0.11.0#
  - 0.11.1 2025-01-21#
  - 0.11.0 2024-12-19#
- Version 0.10.0#
  - 0.10.11 2024-11-12#
  - 0.10.10 2024-10-08#
  - 0.10.9 2024-10-01#
  - 0.10.8 2024-08-09#
  - 0.10.7 2024-07-23#
  - 0.10.6 2024-06-25#
  - 0.10.5 2024-06-11#
  - 0.10.4 2024-05-14#
  - 0.10.3 2024-05-13#
  - 0.10.2 2024-04-15#
  - 0.10.1 2024-04-03#
  - 0.10.0 2024-03-26#
- Version 0.9.0#
  - 0.9.6#
  - 0.9.5#
  - 0.9.4#
  - 0.9.3#
  - 0.9.2#
  - 0.9.1#
  - 0.9.0#
- Version 0.8.0#
  - 0.8.1#
  - 0.8.0#

Added rsc.dcg.waggr function for decoupler-GPU pr469 M Cheng

Added rsc.dcg.zscore function for decoupler-GPU pr470 S Kharuk

Support isolated vertices in nearest neighbors graph for tl.leiden and tl.louvain. pr476 J Pintar

In pp.neighbors set self-distances to zero where this is definitionally required by the metric, but non-zero distances are potentially returned by cuvs/cuml due to FP32 rounding. pr477 J Pintar

Add Multi-GPU support for pp.neighbors (requires cuvs >= 25.10) with the new algorithms mg_ivfflat, mg_ivfpq, and all_neighbors. pr465 S Dicks

make dcg.aucell faster using a single rank pass algorithm pr448 S Dicks

make FDR calculation faster and more scalable offering a new CPU and updated GPU path for dcg. pr450 S Dicks

Updates tl.embedding_density to work with rapids-25.10 pr464 S Dicks

Allow for UMAP to run on larger than int32 connectivity graphspr465 S Dicks

Deprecate CUDA-11 and add support for CUDA-13 pr441 S Dicks

adds support for sparse Truncated SVD in PCA pr438 S Dicks

adds support for Truncated SVD in PCA with Dask arrays (sparse and dense) pr438 S Dicks

enables out-of-core execution for dense Dask PCA with svd_solver = 'covariance_eigh' the new default pr438 S Dicks

fixes a potential bug where unsorted CSR matrices could lead to instabilities pr438 S Dicks

Fixes a small issue with harmony pr444 S Dicks

All of pp.harmony_integrate’s run options are now tested against harmonypy pr444 S Dicks

adds support for tl.umap to support init_pos in the form of ndarray, paga or obsm[key] pr427 S Dicks

speed up _get_mean_var for the minor axis of csx matrices pr423 S Dicks

speed up gr.co_occurrence using a csr-based scheme pr424 S Dicks

speed up adj_PV calculation for decoupler_gpu pr429 S Dicks

Fixes a bug where decoupler_gpu would not work for np.ndarray pr429 S Dicks

refactors testing_utils pr427 S Dicks

updates to RAPIDS-25.08 pr428 S Dicks

expand documentation on out-of-core workloads and Dask pr432 S Dicks

Add support for aggregate operations on CSC matrices, Fortran-ordered arrays, and Dask with sparse CSR and dense matrices pr395 S Dicks

Adds dask support for tl.score_genes & tl.score_genes_cell_cycle pr408 S Dicks

Adds dask support for tl.rank_genes_groups_logreg pr413 S Dicks

Updates dcg to work Decoupler 2.0.0 pr418 S Dicks

speed up pp.harmony_integrate for smaller datasets pr421 S Dicks

Fixes a bug for _get_mean_var with dask chunk sizes pr408 S Dicks

Removes wsum pr418 S Dicks

Update decoupler-GPU demo notebook pr419 S Dicks

Adds algorithm_kwds to pp.neighbors & pp.bbknn to fine-tune ivfflat, ivfpq & nn_descent pr381 S Dicks

Speed up pp.harmony_integrate even more pr379 S Dicks

key_added will now be used as the key for .uns for tl.leiden and tl.louvain pr378 S Dicks

Update the docker to use python=3.13 and rapids-25.06 pr383 S Dicks

Update CI to run with rapids-25.06 & rapids-25.06-alpha pr383 S Dicks

Allow for tl.leiden and tl.louvain to use float64 bit weights pr374 S Dicks

Fix the bug causing pp.harmony_integrate to use the heuristic implementation instead of the benchmark one when colsum_algo is set to "benchmark" pr375 S Dicks

Optimize performance of pp.harmony_integrate with integrated benchmarking for colsum_algo pr373 S Dicks

Make pp.regress_out more memory efficient pr370 S Dicks

Improves performance of pp.harmony_integrate even more for larger datasets pr373 S Dicks

remove random_state from cuml’s PCA and TruncatedSVD pr368 S Dicks

fixes a error with pp.harmony_integrate where E didn’t update correctly pr373 S Dicks

adds tests for RAPIDS upcoming release pr368 S Dicks

theta in pp.harmony_integrate can now be a list or array pr353 S Dicks

replace adata._sanitize for pp.highly_variable_genes. Now only batch_key column will be categorized pr355 S Dicks

replace adata._sanitize for tl.embedding_density. Now only groupby column will be categorized pr355 S Dicks

Refactored pp.harmony_integrate to be more memory efficient and faster. pr353 S Dicks

Fixes get.X_to_CPU for dask.array pr360 S Dicks

Update notebooks for anndata>0.11.4 pr356 S Dicks

Fixed harmony_integrate breakage caused by undocumented changes to fused kernel float handling in CuPy 13.4.1 pr351 S Dicks

Adds gr.co_occurrence pr342 S Dicks

rsc is now tested with RAPIDS-25.04 pr349 S Dicks

rapids-singlecell now installs with RAPIDS-25.04 pr349 S Dicks

Updates the docker for RAPIDS-25.04 pr349 S Dicks

Adds nn_descent algorithm for pp.neighbors pr325 S Dicks

Adds theta to tl.leiden pr338 S Dicks

Fixes a bug with tl.kmeans pr338 S Dicks

Updates Notebooks pr325 S Dicks

Adds support for rapids-25.02 pr329 S Dicks

Updates the docker for rapids-25.02 pr329 S Dicks

Handles logging for rapids-25.02 pr337 S Dicks

Updates pp.filter_genes & pp.filter_cells API to be closer to the scanpy implementation pr324 S Dicks

Fixes a dtype issue with decoupler nets for optimal compatibility pr331 S Dicks

Pin numba<0.61.0 pr319 S Dicks

Update Docker to rapids-24.12 and python-3.12 pr318 S Dicks

Adds support for Multi-GPU out-of-core support through Dask pr179 S Dicks, I Gold & P Angerer

use cuvs over raft for pp.neighbors for rapids>=24.12 pr304 S Dicks

switched to a different implementation of pp.harmony_integrate pr308 S Dicks

Update get_random_state for scrublet pr301 S Dicks

Adds trim to pp.bbknn to restrict the connectivities pr285 S Dicks & P Angerer

make trim for pp.bbknn even faster without needing to transpose pr290 S Dicks

Adds support for Numpy-2.0 pr277 S Dicks

Adds support for rapids-24.10 pr277 S Dicks

Updates testing to use rapids-24.10 pr277 S Dicks

Updates docker image to use rapids-24.10 pr277 S Dicks

tl.UMAP now uses simplicial_set_embedding for rapids>=24.10 pr278 S Dicks

Updates docker image to use the default ENTRYPOINT pr292 N Trummer

fixes a bug with the parameter dict for pp.neighbors pr270 G Pires

fixes a bug with the parameter dict for pp.bbknn pr271 S Dicks

add key_added parameter to tl.pca, tl.tsne, and tl.umap that allows to control where to put the output within the AnnData object pr244 P Angerer

adds pp.bbknn using raft and cuml as the backend pr264 S Dicks

refactor docstrings to work better in RTD pr242 S Dicks

remove Conda from CI pr247 S Dicks

add cupy as rapids dependency pr254 S Dicks

refactored pp.neighbors pr264 S Dicks

adds tl.score_genes pr235 S Dicks

adds tl.score_genes_cell_cycle pr235 S Dicks

adds get.X_to_GPU and get.X_to_CPU pr235 S Dicks

adds dcg.run_aucell pr236 S Dicks

updates tests to run on rapids-24.08 pr241 S Dicks

updates docker to on rapids-24.08 pr241 S Dicks

updates docker to run with cuda-12 pr241 S Dicks

adds decoupler_gpu.run_ulm pr224 S Dicks

adds _sparse2dense for better performance pr220 S Dicks

refactors regress_out pr222 S Dicks

refactors decoupler_gpu dataloading pr224 S Dicks

updates regress_out for better memory use pr227 S Dicks

avoid .toarray() in sparse PCA transform pr228 S Dicks

Removes support for older rapids with tl.louvain that cause issues pr226 S Dicks

removes .A to be compatible with scipy 1.14.0 pr214 S Dicks

updates tests to work without scanpy.testing pr215 S Dicks

fixes an issue with tl.umap and init_pos pr197 S Dicks

fixes an issue with pp.highly_variable_genes for flavor = 'seurat_v3' with sparse csc pr199 S Dicks

adds AnyRandom to _utils pr200 S Dicks

updates installer for rapids-24.06 pr205 S Dicks

fixes the creation of the docker container on release pr193 T Korten (HZDR/Helmholtz AI)

adds the flavor seurat_v3_paper to pp.highly_variable_genes pr170 S Dicks

build docker images in github CI pr177 T Korten (HZDR/Helmholtz AI)

updates the qc_kernel for sparse matrixes to only write once for each major axis pr169 S Dicks

replaces sparse matrix operations with an element-wise kernel for seurat_v3 and seurat_v3_paper. This should use less memory. pr172 S Dicks

pp.scale now uses cp.clip for all clipping pr173 S Dicks

updates pp.highly_variable_genes for the flavors seurat and cell_ranger pr183 S Dicks

pp.scale now uses RawKernels for dense and csr pr185 S Dicks

updates gr.spatial_autocorr to use a preallocation during the iterations pr188 S Dicks

_get_mean_var for dense input now uses cupy.ReductionKernel to improve precision and speed pr190 S Dicks

fixes a bug where the pp.scale would have issues with int64 indexing pr187 S Dicks

adds the option to return the results for get.aggregate as sparse matrices if the input is sparse pr160 S Dicks

adds support for rapids-24.04 pr166 S Dicks

for pp.scale replaces array operation with an elementwise kernel to improve memory footprint pr159 S Dicks

fixes small bugs with pandas in ligrec pr166 S Dicks

moves the notebooks from docs into a submodule pr164 S Dicks

moves tests to rapids-24.04 pr166 S Dicks

unpinned pandas version pr166 S Dicks

updates the behavior of _check_gpu_X for require_cf. It now only works for pearson_residuals calcs and corrects instead of throwing an error pr154 S Dicks

Fixes the behavior of pp.scale with mask_obs and max_value. Now only the masked part gets clipped pr158 S Dicks

Updates CI to work with uv pr149 S Dicks

Adds Codespell pr155 S Dicks

added get module pr100 S Dicks

switch utils functions to get pr100 S Dicks

added get.aggregated to create condensed anndata objects pr100 S Dicks

added pp.scrublet and pp.scrublet_simulate_doublets pr129 S Dicks

adds the option to return a copied AnnData for get.anndata_to_CPU & get.anndata_to_GPU pr134 S Dicks

adds mask argument to pp.scale and pp.pca pr135 S Dicks

adds the option to run pp.scale on sparse matrixes zero_center = False without densification pr135 S Dicks

updated ruff and now requires parameters by name/keyword in all public APIs pr140 S Dicks

adds the option to run pp.harmony with np.float32 pr145 S Dicks

Fixes an issue where pp.normalize and pp.log1p now use copy and inplace correctly pr129 S Dicks

changes the graph constructor for tl.leiden and tl.louvain pr143 S Dicks

Added a test to handle zero features, that caused issues in the sparse pp.pca pr144 S Dicks

Added a test to check if sparse matrices are in canonical format. For now this only affects pp.highly_variable_genes, pp.scale and pp.normalize_pearson_residuals. pr146 S Dicks

Removed cunnData which was deprecated in 0.9.0. Please use AnnData from now on. pr130 S Dicks

louvain() and leiden() now works with next version of scanpy pr127 S Dicks

Updates Conda yaml file to work with rapids-24.02 pr128 S Dicks

louvain() now has backward compatibility with older rapids versions pr114 S Dicks

Updates Conda yaml file to work with rapids-23.12 pr114 S Dicks

leiden() now provides random_state parameter for initializing the optimization pr102 J Pintar & S Dicks

louvain() now provides threshold parameter for setting the minimum modularity gain between levels pr103 J Pintar & S Dicks

added a kernel for sparse sum along the major axis pr112 S Dicks

calculate_qc_metrics() now uses less atomics and global memory during kernels pr113 S Dicks

neighbors now works with raft and better supports approximate search with cagra, ivfpq and ivfflat pr89 S Dicks

spatial_autocorr now works with sparse data matrices without densifying. It will use the sparse matrix by default. pr93 S Dicks

Fixes an issue where pca didn’t write all parameters pr91 S Dicks

Fixes implicit conversion issue for Umap and neighbors pr82 S Dicks

added batchsize for embedding_density() pr67 S Dicks

adds subclustering and brings leiden() and louvain() closer to feature parity with scanpy pr68 S Dicks

Can now be installed against CUDA11 and CUDA12 with pip pr72 S Dicks

added support for GPU enabled AnnData pr60 S Dicks

added support for dense cupy.ndarray pr60 S Dicks

added support for 64 bit floats pr60 S Dicks

added rapids_singlecell.utils to help with AnnData GPU conversion pr60 S Dicks

renamed cunndata_funcs to pp pr60 S Dicks

renamed scanpy_gpu to tl pr60 S Dicks

switched neighbors() to pp pr60 S Dicks

switched harmony_integrate() to pp pr60 S Dicks

deprecated rapids_singlecell.cunnData.cunnData pr60 S Dicks

updated Usage_Principles pr60 L Heumos & S Dicks

added a release-notes pr60 P Angerer & S Dicks

changed notebooks to work with anndata pr60 S Dicks

Fix rapids_singlecell.preprocessing._utils._get_mean_var pr60 S Dicks

Fix harmony_integrate() reproducibility pr60 S Dicks

Fix dcg to work with decoupler version 1.5.0 pr60 S Dicks

tests now work with anndata

fixed rsc.tl.neighbors for rapids-23.08 pr55 S Dicks

switched testing to rapids-23.08 with cuda-11.8

added support for umap() pr47 S Dicks

added support for neighbors pr50 S Dicks

Fixed filter_highly_variable() pr51 S Dicks

Out-of-core with Dask (GPU)

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
rsc.dcg.waggr
```

Example 2 (python):
```python
rsc.dcg.zscore
```

Example 3 (unknown):
```unknown
pp.neighbors
```

Example 4 (unknown):
```unknown
pp.neighbors
```

Example 5 (unknown):
```unknown
cuvs >= 25.10
```

Example 6 (unknown):
```unknown
all_neighbors
```

Example 7 (unknown):
```unknown
tl.embedding_density
```

Example 8 (unknown):
```unknown
rapids-25.10
```

Example 9 (unknown):
```unknown
svd_solver = 'covariance_eigh'
```

Example 10 (unknown):
```unknown
pp.harmony_integrate
```

Example 11 (unknown):
```unknown
_get_mean_var
```

Example 12 (unknown):
```unknown
gr.co_occurrence
```

Example 13 (unknown):
```unknown
decoupler_gpu
```

Example 14 (unknown):
```unknown
decoupler_gpu
```

Example 15 (unknown):
```unknown
testing_utils
```

Example 16 (unknown):
```unknown
RAPIDS-25.08
```

Example 17 (unknown):
```unknown
tl.score_genes
```

Example 18 (unknown):
```unknown
tl.score_genes_cell_cycle
```

Example 19 (unknown):
```unknown
tl.rank_genes_groups_logreg
```

Example 20 (unknown):
```unknown
Decoupler 2.0.0
```

Example 21 (unknown):
```unknown
pp.harmony_integrate
```

Example 22 (unknown):
```unknown
_get_mean_var
```

Example 23 (unknown):
```unknown
decoupler-GPU
```

Example 24 (unknown):
```unknown
algorithm_kwds
```

Example 25 (unknown):
```unknown
pp.neighbors
```

Example 26 (unknown):
```unknown
pp.harmony_integrate
```

Example 27 (unknown):
```unknown
python=3.13
```

Example 28 (unknown):
```unknown
rapids-25.06
```

Example 29 (unknown):
```unknown
rapids-25.06
```

Example 30 (unknown):
```unknown
rapids-25.06-alpha
```

Example 31 (unknown):
```unknown
pp.harmony_integrate
```

Example 32 (unknown):
```unknown
colsum_algo
```

Example 33 (unknown):
```unknown
"benchmark"
```

Example 34 (unknown):
```unknown
pp.harmony_integrate
```

Example 35 (unknown):
```unknown
colsum_algo
```

Example 36 (unknown):
```unknown
pp.regress_out
```

Example 37 (unknown):
```unknown
pp.harmony_integrate
```

Example 38 (unknown):
```unknown
random_state
```

Example 39 (unknown):
```unknown
TruncatedSVD
```

Example 40 (unknown):
```unknown
pp.harmony_integrate
```

Example 41 (unknown):
```unknown
pp.harmony_integrate
```

Example 42 (python):
```python
adata._sanitize
```

Example 43 (unknown):
```unknown
pp.highly_variable_genes
```

Example 44 (python):
```python
adata._sanitize
```

Example 45 (unknown):
```unknown
tl.embedding_density
```

Example 46 (unknown):
```unknown
pp.harmony_integrate
```

Example 47 (unknown):
```unknown
get.X_to_CPU
```

Example 48 (unknown):
```unknown
anndata>0.11.4
```

Example 49 (unknown):
```unknown
harmony_integrate
```

Example 50 (unknown):
```unknown
CuPy 13.4.1
```

Example 51 (unknown):
```unknown
gr.co_occurrence
```

Example 52 (unknown):
```unknown
RAPIDS-25.04
```

Example 53 (unknown):
```unknown
RAPIDS-25.04
```

Example 54 (unknown):
```unknown
RAPIDS-25.04
```

Example 55 (unknown):
```unknown
pp.neighbors
```

Example 56 (unknown):
```unknown
rapids-25.02
```

Example 57 (unknown):
```unknown
rapids-25.02
```

Example 58 (unknown):
```unknown
rapids-25.02
```

Example 59 (unknown):
```unknown
pp.filter_genes
```

Example 60 (unknown):
```unknown
pp.filter_cells
```

Example 61 (unknown):
```unknown
numba<0.61.0
```

Example 62 (unknown):
```unknown
rapids-24.12
```

Example 63 (unknown):
```unknown
python-3.12
```

Example 64 (unknown):
```unknown
pp.neighbors
```

Example 65 (unknown):
```unknown
rapids>=24.12
```

Example 66 (unknown):
```unknown
pp.harmony_integrate
```

Example 67 (unknown):
```unknown
get_random_state
```

Example 68 (unknown):
```unknown
connectivities
```

Example 69 (unknown):
```unknown
rapids-24.10
```

Example 70 (unknown):
```unknown
rapids-24.10
```

Example 71 (unknown):
```unknown
rapids-24.10
```

Example 72 (unknown):
```unknown
simplicial_set_embedding
```

Example 73 (unknown):
```unknown
rapids>=24.10
```

Example 74 (unknown):
```unknown
pp.neighbors
```

Example 75 (unknown):
```unknown
pp.neighbors
```

Example 76 (unknown):
```unknown
tl.score_genes
```

Example 77 (unknown):
```unknown
tl.score_genes_cell_cycle
```

Example 78 (unknown):
```unknown
get.X_to_GPU
```

Example 79 (unknown):
```unknown
get.X_to_CPU
```

Example 80 (unknown):
```unknown
dcg.run_aucell
```

Example 81 (unknown):
```unknown
decoupler_gpu.run_ulm
```

Example 82 (unknown):
```unknown
_sparse2dense
```

Example 83 (unknown):
```unknown
regress_out
```

Example 84 (unknown):
```unknown
decoupler_gpu
```

Example 85 (unknown):
```unknown
regress_out
```

Example 86 (unknown):
```unknown
scanpy.testing
```

Example 87 (unknown):
```unknown
pp.highly_variable_genes
```

Example 88 (unknown):
```unknown
flavor = 'seurat_v3'
```

Example 89 (unknown):
```unknown
rapids-24.06
```

Example 90 (unknown):
```unknown
seurat_v3_paper
```

Example 91 (unknown):
```unknown
pp.highly_variable_genes
```

Example 92 (unknown):
```unknown
seurat_v3_paper
```

Example 93 (unknown):
```unknown
pp.highly_variable_genes
```

Example 94 (unknown):
```unknown
cell_ranger
```

Example 95 (unknown):
```unknown
gr.spatial_autocorr
```

Example 96 (unknown):
```unknown
_get_mean_var
```

Example 97 (unknown):
```unknown
cupy.ReductionKernel
```

Example 98 (unknown):
```unknown
get.aggregate
```

Example 99 (unknown):
```unknown
rapids-24.04
```

Example 100 (unknown):
```unknown
_check_gpu_X
```

Example 101 (unknown):
```unknown
pearson_residuals
```

Example 102 (unknown):
```unknown
get.aggregated
```

Example 103 (unknown):
```unknown
pp.scrublet
```

Example 104 (unknown):
```unknown
pp.scrublet_simulate_doublets
```

Example 105 (unknown):
```unknown
get.anndata_to_CPU
```

Example 106 (unknown):
```unknown
get.anndata_to_GPU
```

Example 107 (unknown):
```unknown
zero_center = False
```

Example 108 (unknown):
```unknown
pp.normalize
```

Example 109 (unknown):
```unknown
canonical format
```

Example 110 (unknown):
```unknown
pp.highly_variable_genes
```

Example 111 (unknown):
```unknown
pp.normalize_pearson_residuals
```

Example 112 (unknown):
```unknown
random_state
```

Example 113 (unknown):
```unknown
calculate_qc_metrics()
```

Example 114 (unknown):
```unknown
spatial_autocorr
```

Example 115 (unknown):
```unknown
embedding_density()
```

Example 116 (unknown):
```unknown
cupy.ndarray
```

Example 117 (unknown):
```unknown
rapids_singlecell.utils
```

Example 118 (unknown):
```unknown
cunndata_funcs
```

Example 119 (unknown):
```unknown
neighbors()
```

Example 120 (unknown):
```unknown
harmony_integrate()
```

Example 121 (unknown):
```unknown
rapids_singlecell.cunnData.cunnData
```

Example 122 (unknown):
```unknown
rapids_singlecell.preprocessing._utils._get_mean_var
```

Example 123 (unknown):
```unknown
harmony_integrate()
```

Example 124 (python):
```python
rsc.tl.neighbors
```

Example 125 (unknown):
```unknown
filter_highly_variable()
```

---

## API — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/index.html

**Contents:**
- API
- API#

Import rapids-singlecell as:

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import rapids_singlecell as rsc
```

---

## Usage Principles — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/Usage_Principles.html

**Contents:**
- Usage Principles
- Contents
- Usage Principles#
- Import#
- Workflow#
  - AnnData setup#
  - Preprocessing#
  - Tools#
  - Decoupler-GPU#

The workflow of rapids-singlecell is basically the same as scanpy’s. The main difference is the speed at which rsc can analyze the data. For more information please checkout the notebooks and API documentation.

AnnData supports GPU arrays and Sparse Matrices.

Rapids-singlecell leverages this capability to perform analyses directly on GPU-enabled AnnData objects.

To get your AnnData object onto the GPU you can set X or each layers to a GPU based matrix.

You can also use rapids_singlecell.get to move arrays and matrices.

The preprocessing can be handled by the functions in pp. They offer accelerated versions of functions within scanpy.pp.

The functions provided in tl are designed to as near drop-in replacements for the functions in scanpy.tl, but offer significantly improved performance. Consequently, you can continue to use scanpy’s plotting API.

dcg offers accelerated drop in replacements for mlm(), ulm() and aucell()

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (python):
```python
import rapids_singlecell as rsc
```

Example 2 (python):
```python
adata.X = cpx.scipy.sparse.csr_matrix(adata.X)  # moves `.X` to the GPU
adata.X = adata.X.get() # moves `.X` back to the CPU
```

Example 3 (unknown):
```unknown
rapids_singlecell.get
```

Example 4 (python):
```python
rsc.get.anndata_to_GPU(adata) # moves `.X` to the GPU
rsc.get.anndata_to_CPU(adata) # moves `.X` to the CPU
```

Example 5 (python):
```python
rsc.pp.highly_variable_genes(adata, n_top_genes=5000, flavor="seurat_v3", batch_key= "PatientNumber", layer = "counts")
adata = adata[:,adata.var["highly_variable"]==True]
rsc.pp.regress_out(adata,keys=["n_counts", "percent_MT"])
rsc.pp.scale(adata,max_value=10)
```

Example 6 (python):
```python
rsc.tl.tsne(adata)
sc.pl.tsne(adata, color="leiden")
```

Example 7 (python):
```python
import decoupler as dc
model = dc.op.resource("PanglaoDB", organism="human")
rsc.dcg.ulm(adata, model , tmin=3)
acts_mlm = dc.pp.get_obsm(adata, key="score_ulm")
sc.pl.umap(acts_mlm, color=['NK cells'], cmap='coolwarm', vcenter=0)
```

---

## scanpy-GPU — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_scanpy_gpu.html

**Contents:**
- scanpy-GPU
- Contents
- scanpy-GPU#
- Preprocessing pp#
  - Basic Preprocessing#
  - Batch effect correction#
  - Doublet detection#
  - Neighbors#
- Tools: tl#
  - Embedding#
  - Clustering#
  - Gene scores, Cell cycle#
  - Marker genes#
- Plotting#

These functions offer accelerated near drop-in replacements for common tools provided by scanpy.

Filtering of highly-variable genes, batch-effect correction, per-cell normalization.

Any transformation of the data matrix that is not a tool. Other than tools, preprocessing steps usually don’t return an easily interpretable annotation, but perform a basic transformation on the data matrix.

pp.calculate_qc_metrics(adata, *[, ...])

Calculates basic qc Parameters.

pp.filter_cells(data, *[, min_counts, ...])

Filter cell outliers based on counts and numbers of genes expressed.

pp.filter_genes(data, *[, min_counts, ...])

Filter genes based on number of cells or counts.

pp.normalize_total(adata, *[, target_sum, ...])

Normalizes rows in matrix so they sum to target_sum.

pp.log1p(adata, *[, layer, obsm, inplace, copy])

Calculated the natural logarithm of one plus the sparse matrix.

pp.highly_variable_genes(adata, *[, layer, ...])

Annotate highly variable genes.

pp.regress_out(adata, keys, *[, layer, ...])

Use linear regression to adjust for the effects of unwanted noise and variation.

pp.scale(adata, *[, zero_center, max_value, ...])

Scales matrix to unit variance and clips values

pp.pca(adata[, n_comps, layer, zero_center, ...])

Performs PCA using the cuml decomposition function.

pp.normalize_pearson_residuals(adata, *[, ...])

Applies analytic Pearson residual normalization, based on Lause21.

pp.flag_gene_family(adata, *, gene_family_name)

Flags a gene or gene_family in .var with boolean.

pp.filter_highly_variable(adata)

Filters the AnnData object for highly_variable genes.

pp.harmony_integrate(adata, key, *[, basis, ...])

Use harmonypy to integrate different experiments.

pp.scrublet(adata[, adata_sim, batch_key, ...])

Predict doublets using Scrublet.

pp.scrublet_simulate_doublets(adata, *[, ...])

Simulate doublets by adding the counts of random observed transcriptome pairs.

pp.neighbors(adata[, n_neighbors, n_pcs, ...])

Compute a neighborhood graph of observations with cuml.

pp.bbknn(adata[, neighbors_within_batch, ...])

Batch balanced KNN, altering the KNN procedure to identify each cell's top neighbours in each batch separately instead of the entire cell pool with no accounting for batch.

tools offers tools for the accelerated processing of AnnData. For visualization use scanpy.pl.

tl.umap(adata, *[, min_dist, spread, ...])

Embed the neighborhood graph using UMAP's cuml implementation.

tl.tsne(adata[, n_pcs, use_rep, perplexity, ...])

Performs t-distributed stochastic neighborhood embedding (tSNE) using cuml library.

tl.diffmap(adata[, n_comps, neighbors_key, ...])

Diffusion maps has been proposed for visualizing single-cell data.

tl.draw_graph(adata, *[, init_pos, max_iter])

Force-directed graph drawing with cugraph's implementation of Force Atlas 2.

tl.mde(adata, *[, device, n_neighbors, ...])

Util to run pymde.preserve_neighbors() for visualization of single cell embeddings.

tl.embedding_density(adata[, basis, ...])

Calculate the density of cells in an embedding (per condition).

tl.louvain(adata[, resolution, restrict_to, ...])

Performs Louvain clustering using cuGraph, which implements the method described in:

tl.leiden(adata[, resolution, random_state, ...])

Performs Leiden clustering using cuGraph, which implements the method described in:

tl.kmeans(adata[, n_clusters, n_pcs, ...])

KMeans is a basic but powerful clustering method which is optimized via Expectation Maximization.

tl.score_genes(adata, gene_list, *[, ...])

tl.score_genes_cell_cycle(adata, *, s_genes, ...)

Score cell cycle genes

tl.rank_genes_groups_logreg(adata, groupby, *)

Rank genes for characterizing groups.

For plotting please use scanpy’s plotting API scanpy.pl.

rapids_singlecell.pp.calculate_qc_metrics

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
pp.calculate_qc_metrics
```

Example 2 (unknown):
```unknown
pp.filter_cells
```

Example 3 (unknown):
```unknown
pp.filter_genes
```

Example 4 (unknown):
```unknown
pp.normalize_total
```

Example 5 (unknown):
```unknown
pp.highly_variable_genes
```

Example 6 (unknown):
```unknown
pp.regress_out
```

Example 7 (unknown):
```unknown
pp.normalize_pearson_residuals
```

Example 8 (unknown):
```unknown
pp.flag_gene_family
```

Example 9 (unknown):
```unknown
pp.filter_highly_variable
```

Example 10 (unknown):
```unknown
pp.harmony_integrate
```

Example 11 (unknown):
```unknown
pp.scrublet
```

Example 12 (unknown):
```unknown
pp.scrublet_simulate_doublets
```

Example 13 (unknown):
```unknown
pp.neighbors
```

Example 14 (unknown):
```unknown
tl.draw_graph
```

Example 15 (unknown):
```unknown
pymde.preserve_neighbors()
```

Example 16 (unknown):
```unknown
tl.embedding_density
```

Example 17 (unknown):
```unknown
tl.score_genes
```

Example 18 (unknown):
```unknown
tl.score_genes_cell_cycle
```

Example 19 (unknown):
```unknown
tl.rank_genes_groups_logreg
```

---

## rapids_singlecell.pp.harmony_integrate — rapids-singlecell

**URL:** http://127.0.0.1:9080/en_latest_api_generated_rapids_singlecell.pp.harmony_integrate.html

**Contents:**
- rapids_singlecell.pp.harmony_integrate
- Contents
- rapids_singlecell.pp.harmony_integrate#

Use harmonypy to integrate different experiments. Harmony is an algorithm for integrating single-cell data from multiple experiments. This function uses the python gpu-computing based port of Harmony, to integrate single-cell data stored in an AnnData object. As Harmony works by adjusting the principal components, this function should be run after performing PCA but before computing the neighbor graph.

The annotated data matrix.

The key(s) of the column(s) in adata.obs that differentiates among experiments/batches.

The name of the field in adata.obsm where the PCA table is stored. Defaults to 'X_pca', which is the default for sc.tl.pca().

The name of the field in adata.obsm where the adjusted PCA table will be stored after running this function. Defaults to X_pca_harmony.

The data type to use for the Harmony. If you use 32-bit you may experience numerical instability.

Choose which method for the correction step: original for original method, fast for improved method.

If True, use a One-Hot-Encoding Matrix and GEMM to compute Harmony. If False use a label vector. A label vector is more memory efficient and faster for large datasets with a large number of batches.

Choose which algorithm to use for column sums. If None, choose the algorithm based on the number of rows and columns. If 'benchmark', benchmark all algorithms and choose the best one.

Any additional arguments will be passed to _harmony.harmonize.

Updates adata with the field adata.obsm[adjusted_basis], containing principal components adjusted by Harmony such that different experiments are integrated.

rapids_singlecell.pp.filter_highly_variable

rapids_singlecell.pp.scrublet

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
harmony_integrate()
```

Example 2 (python):
```python
sc.tl.pca()
```

Example 3 (unknown):
```unknown
'X_pca_harmony'
```

Example 4 (unknown):
```unknown
X_pca_harmony
```

Example 5 (python):
```python
<class 'numpy.float64'>
```

Example 6 (unknown):
```unknown
'benchmark'
```

Example 7 (unknown):
```unknown
'benchmark'
```

Example 8 (unknown):
```unknown
_harmony.harmonize
```

Example 9 (python):
```python
adata.obsm[adjusted_basis]
```

Example 10 (unknown):
```unknown
harmony_integrate()
```

---

## rapids_singlecell.tl.mde — rapids-singlecell

**URL:** http://127.0.0.1:9080/en/latest/api/generated/rapids_singlecell.tl.mde.html

**Contents:**
- rapids_singlecell.tl.mde
- Contents
- rapids_singlecell.tl.mde#

Util to run pymde.preserve_neighbors() for visualization of single cell embeddings.

Annotated data matrix.

Whether to run on cpu or gpu (“cuda”). If None, tries to run on gpu if available.

use this many neighbors

use this obsm keys (defaults to X_pca)

Keyword args to pymde.preserve_neighbors()

Updates adata with the following fields. X_mdenp.ndarray (adata.obs, dtype float)X_mde coordinates of data.

Updates adata with the following fields.

X_mde coordinates of data.

This function is adapted from scvi-tools. The appropriateness of use of visualization of high-dimensional spaces in single- cell omics remains an open research questions. See: Chari, Tara, Joeyta Banerjee, and Lior Pachter. “The specious art of single-cell genomics.” bioRxiv (2021). If you use this function in your research, please cite: Agrawal, Akshay, Alnur Ali, and Stephen Boyd. “Minimum-distortion embedding.” arXiv preprint arXiv:2103.02559 (2021).

rapids_singlecell.tl.draw_graph

rapids_singlecell.tl.embedding_density

© Copyright 2025, Severin Dicks.

**Examples:**

Example 1 (unknown):
```unknown
pymde.preserve_neighbors()
```

Example 2 (unknown):
```unknown
pymde.preserve_neighbors()
```

---
