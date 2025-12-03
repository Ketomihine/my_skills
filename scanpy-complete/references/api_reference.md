# Scanpy-Complete - Api Reference

**Pages:** 136

---

## scanpy.read_visium

**URL:** http://127.0.0.1:9090/generated/scanpy.read_visium.html

**Contents:**
- scanpy.read_visium
- Contents
- scanpy.read_visium#

Read 10x-Genomics-formatted visum dataset.

Deprecated since version 1.11.0: Use squidpy.read.visium() instead.

In addition to reading regular 10x output, this looks for the spatial folder and loads images, coordinates and scale factors. Based on the Space Ranger output docs.

See spatial() for a compatible plotting function.

Path to directory for visium datafiles.

Filter expression to genes within this genome.

Which file in the passed directory to use as the count file. Typically would be one of: ‘filtered_feature_bc_matrix.h5’ or ‘raw_feature_bc_matrix.h5’.

Identifier for the visium library. Can be modified when concatenating multiple adata objects.

Path to the high-resolution tissue image. Path will be included in .uns["spatial"][library_id]["metadata"]["source_image_path"].

Annotated data matrix, where observations/cells are named by their barcode and variables/genes by gene name. Stores the following information: XThe data matrix is stored obs_namesCell names var_namesGene names for a feature barcode matrix, probe names for a probe bc matrix var['gene_ids']Gene IDs var['feature_types']Feature types obs[filtered_barcodes]filtered barcodes if present in the matrix varAny additional metadata present in /matrix/features is read in. uns['spatial']Dict of spaceranger output files with ‘library_id’ as key uns['spatial'][library_id]['images']Dict of images ('hires' and 'lowres') uns['spatial'][library_id]['scalefactors']Scale factors for the spots uns['spatial'][library_id]['metadata']Files metadata: ‘chemistry_description’, ‘software_version’, ‘source_image_path’ obsm['spatial']Spatial spot coordinates, usable as basis by embedding().

Annotated data matrix, where observations/cells are named by their barcode and variables/genes by gene name. Stores the following information:

The data matrix is stored

Gene names for a feature barcode matrix, probe names for a probe bc matrix

filtered barcodes if present in the matrix

Any additional metadata present in /matrix/features is read in.

Dict of spaceranger output files with ‘library_id’ as key

Dict of images ('hires' and 'lowres')

Scale factors for the spots

Files metadata: ‘chemistry_description’, ‘software_version’, ‘source_image_path’

Spatial spot coordinates, usable as basis by embedding().

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
read_visium()
```

Example 2 (unknown):
```unknown
squidpy.read.visium()
```

Example 3 (unknown):
```unknown
'filtered_feature_bc_matrix.h5'
```

Example 4 (python):
```python
.uns["spatial"][library_id]["metadata"]["source_image_path"]
```

Example 5 (unknown):
```unknown
['gene_ids']
```

Example 6 (unknown):
```unknown
['feature_types']
```

Example 7 (unknown):
```unknown
[filtered_barcodes]
```

Example 8 (unknown):
```unknown
['spatial']
```

Example 9 (unknown):
```unknown
['spatial'][library_id]['images']
```

Example 10 (unknown):
```unknown
['spatial'][library_id]['scalefactors']
```

Example 11 (python):
```python
['spatial'][library_id]['metadata']
```

Example 12 (unknown):
```unknown
['spatial']
```

Example 13 (unknown):
```unknown
embedding()
```

Example 14 (unknown):
```unknown
read_visium()
```

---

## scanpy.tl.embedding_density

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.embedding_density.html

**Contents:**
- scanpy.tl.embedding_density
- Contents
- scanpy.tl.embedding_density#

Calculate the density of cells in an embedding (per condition).

Gaussian kernel density estimation is used to calculate the density of cells in an embedded space. This can be performed per category over a categorical cell annotation. The cell density can be plotted using the pl.embedding_density function.

Note that density values are scaled to be between 0 and 1. Thus, the density value at each cell is only comparable to densities in the same category.

Beware that the KDE estimate used (scipy.stats.gaussian_kde) becomes unreliable if you don’t have enough cells in a category.

This function was written by Sophie Tritschler and implemented into Scanpy by Malte Luecken.

The annotated data matrix.

The embedding over which the density will be calculated. This embedded representation is found in adata.obsm['X_[basis]']`.

Key for categorical observation/cell annotation for which densities are calculated per category.

Name of the .obs covariate that will be added with the density estimates.

The embedding dimensions over which the density should be calculated. This is limited to two components.

Sets the following fields (key_added defaults to [basis]_density_[groupby], where [basis] is one of umap, diffmap, pca, tsne, or draw_graph_fa and [groupby] denotes the parameter input): adata.obs[key_added]numpy.ndarray (dtype float)Embedding density values for each cell. adata.uns['[key_added]_params']dictA dict with the values for the parameters covariate (for the groupby parameter) and components.

Sets the following fields (key_added defaults to [basis]_density_[groupby], where [basis] is one of umap, diffmap, pca, tsne, or draw_graph_fa and [groupby] denotes the parameter input):

Embedding density values for each cell.

A dict with the values for the parameters covariate (for the groupby parameter) and components.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
embedding_density()
```

Example 2 (unknown):
```unknown
pl.embedding_density
```

Example 3 (unknown):
```unknown
scipy.stats.gaussian_kde
```

Example 4 (python):
```python
adata.obsm['X_[basis]']`
```

Example 5 (unknown):
```unknown
[basis]_density_[groupby]
```

Example 6 (unknown):
```unknown
draw_graph_fa
```

Example 7 (python):
```python
adata.obs[key_added]
```

Example 8 (unknown):
```unknown
numpy.ndarray
```

Example 9 (python):
```python
adata.uns['[key_added]_params']
```

Example 10 (python):
```python
import scanpy as sc
adata = sc.datasets.pbmc68k_reduced()
sc.tl.umap(adata)
sc.tl.embedding_density(adata, basis='umap', groupby='phase')
sc.pl.embedding_density(
    adata, basis='umap', key='umap_density_phase', group='G1'
)
```

Example 11 (python):
```python
sc.pl.embedding_density(
    adata, basis='umap', key='umap_density_phase', group='S'
)
```

Example 12 (unknown):
```unknown
pl.embedding_density
```

Example 13 (unknown):
```unknown
embedding_density()
```

---

## scanpy.tl.marker_gene_overlap

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.marker_gene_overlap.html

**Contents:**
- scanpy.tl.marker_gene_overlap
- Contents
- scanpy.tl.marker_gene_overlap#

Calculate an overlap score between data-derived marker genes and provided markers.

Marker gene overlap scores can be quoted as overlap counts, overlap coefficients, or jaccard indices. The method returns a pandas dataframe which can be used to annotate clusters based on marker gene overlaps.

This function was written by Malte Luecken.

The annotated data matrix.

A marker gene dictionary object. Keys should be strings with the cell identity name and values are sets or lists of strings which match format of adata.var_name.

The key in adata.uns where the rank_genes_groups output is stored. By default this is 'rank_genes_groups'.

(default: overlap_count) Method to calculate marker gene overlap. 'overlap_count' uses the intersection of the gene set, 'overlap_coef' uses the overlap coefficient, and 'jaccard' uses the Jaccard index.

Normalization option for the marker gene overlap output. This parameter can only be set when method is set to 'overlap_count'. 'reference' normalizes the data by the total number of marker genes given in the reference annotation per group. 'data' normalizes the data by the total number of marker genes used for each cluster.

The number of top data-derived marker genes to use. By default the top 100 marker genes are used. If adj_pval_threshold is set along with top_n_markers, then adj_pval_threshold is ignored.

A significance threshold on the adjusted p-values to select marker genes. This can only be used when adjusted p-values are calculated by sc.tl.rank_genes_groups(). If adj_pval_threshold is set along with top_n_markers, then adj_pval_threshold is ignored.

Name of the .uns field that will contain the marker overlap scores.

Return a marker gene dataframe or store it inplace in adata.uns.

Returns pandas.DataFrame if inplace=False, else returns an AnnData object where it sets the following field: adata.uns[key_added]pandas.DataFrame (dtype float)Marker gene overlap scores. Default for key_added is 'marker_gene_overlap'.

Returns pandas.DataFrame if inplace=False, else returns an AnnData object where it sets the following field:

Marker gene overlap scores. Default for key_added is 'marker_gene_overlap'.

scanpy.tl.filter_rank_genes_groups

scanpy.tl.score_genes

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
marker_gene_overlap()
```

Example 2 (python):
```python
adata.var_name
```

Example 3 (unknown):
```unknown
'rank_genes_groups'
```

Example 4 (unknown):
```unknown
'rank_genes_groups'
```

Example 5 (unknown):
```unknown
'overlap_count'
```

Example 6 (unknown):
```unknown
'overlap_coef'
```

Example 7 (unknown):
```unknown
'overlap_count'
```

Example 8 (unknown):
```unknown
overlap_count
```

Example 9 (unknown):
```unknown
'overlap_count'
```

Example 10 (unknown):
```unknown
'overlap_coef'
```

Example 11 (unknown):
```unknown
'reference'
```

Example 12 (unknown):
```unknown
'overlap_count'
```

Example 13 (unknown):
```unknown
'reference'
```

Example 14 (unknown):
```unknown
adj_pval_threshold
```

Example 15 (unknown):
```unknown
top_n_markers
```

Example 16 (unknown):
```unknown
adj_pval_threshold
```

Example 17 (python):
```python
sc.tl.rank_genes_groups()
```

Example 18 (unknown):
```unknown
adj_pval_threshold
```

Example 19 (unknown):
```unknown
top_n_markers
```

Example 20 (unknown):
```unknown
adj_pval_threshold
```

Example 21 (unknown):
```unknown
'marker_gene_overlap'
```

Example 22 (unknown):
```unknown
pandas.DataFrame
```

Example 23 (unknown):
```unknown
inplace=False
```

Example 24 (python):
```python
adata.uns[key_added]
```

Example 25 (unknown):
```unknown
pandas.DataFrame
```

Example 26 (unknown):
```unknown
'marker_gene_overlap'
```

Example 27 (python):
```python
>>> import scanpy as sc
>>> adata = sc.datasets.pbmc68k_reduced()
>>> sc.pp.pca(adata, svd_solver="arpack")
>>> sc.pp.neighbors(adata)
>>> sc.tl.leiden(adata)
>>> sc.tl.rank_genes_groups(adata, groupby="leiden")
>>> marker_genes = {
...     "CD4 T cells": {"IL7R"},
...     "CD14+ Monocytes": {"CD14", "LYZ"},
...     "B cells": {"MS4A1"},
...     "CD8 T cells": {"CD8A"},
...     "NK cells": {"GNLY", "NKG7"},
...     "FCGR3A+ Monocytes": {"FCGR3A", "MS4A7"},
...     "Dendritic Cells": {"FCER1A", "CST3"},
...     "Megakaryocytes": {"PPBP"},
... }
>>> marker_matches = sc.tl.marker_gene_overlap(adata, marker_genes)
```

Example 28 (unknown):
```unknown
marker_gene_overlap()
```

---

## scanpy.datasets.krumsiek11

**URL:** http://127.0.0.1:9090/generated/scanpy.datasets.krumsiek11.html

**Contents:**
- scanpy.datasets.krumsiek11
- Contents
- scanpy.datasets.krumsiek11#

Simulated myeloid progenitors [Krumsiek et al., 2011].

The literature-curated boolean network from Krumsiek et al. [2011] was used to simulate the data. It describes development to four cell fates annotated in obs["cell_type"]: “monocyte” (Mo), “erythrocyte” (Ery), “megakaryocyte” (Mk) and “neutrophil” (Neu).

See also the discussion of this data in Wolf et al. [2019].

Annotated data matrix.

scanpy.datasets.ebi_expression_atlas

scanpy.datasets.moignard15

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
krumsiek11()
```

Example 2 (unknown):
```unknown
["cell_type"]
```

Example 3 (python):
```python
>>> import scanpy as sc
>>> sc.datasets.krumsiek11()
UserWarning: Observation names are not unique. To make them unique, call `.obs_names_make_unique`.
    utils.warn_names_duplicates("obs")
AnnData object with n_obs × n_vars = 640 × 11
    obs: 'cell_type'
    uns: 'iroot', 'highlights'
```

Example 4 (unknown):
```unknown
krumsiek11()
```

---

## scanpy.tl.louvain

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.louvain.html

**Contents:**
- scanpy.tl.louvain
- Contents
- scanpy.tl.louvain#

Cluster cells into subgroups [Blondel et al., 2008, Levine et al., 2015, Traag, 2015].

Cluster cells using the Louvain algorithm [Blondel et al., 2008] in the implementation of Traag [2015]. The Louvain algorithm was proposed for single-cell analysis by Levine et al. [2015].

This requires having run neighbors() or bbknn() first, or explicitly passing a adjacency matrix.

The annotated data matrix.

For the default flavor ('vtraag') or for `RAPIDS`, you can provide a resolution (higher resolution means finding more and smaller clusters), which defaults to 1.0. See “Time as a resolution parameter” in Lambiotte et al. [2014].

Change the initialization of the optimization.

Restrict the clustering to the categories within the key for sample annotation, tuple needs to contain (obs_key, list_of_categories).

Key under which to add the cluster labels. (default: 'louvain')

Sparse adjacency matrix of the graph, defaults to neighbors connectivities.

Choose between to packages for computing the clustering. 'vtraag'Much more powerful than 'igraph', and the default. 'igraph'Built in igraph method. 'rapids'GPU accelerated implementation. Deprecated since version 1.10.0: Use rapids_singlecell.tl.louvain() instead.

Choose between to packages for computing the clustering.

Much more powerful than 'igraph', and the default.

Built in igraph method.

GPU accelerated implementation.

Deprecated since version 1.10.0: Use rapids_singlecell.tl.louvain() instead.

Interpret the adjacency matrix as directed graph?

Use weights from knn graph.

Type of partition to use. Only a valid argument if flavor is 'vtraag'.

Key word arguments to pass to partitioning, if vtraag method is being used.

Use neighbors connectivities as adjacency. If not specified, louvain looks .obsp[‘connectivities’] for connectivities (default storage place for pp.neighbors). If specified, louvain looks .obsp[.uns[neighbors_key][‘connectivities_key’]] for connectivities.

Use .obsp[obsp] as adjacency. You can’t specify both obsp and neighbors_key at the same time.

Copy adata or modify it inplace.

Returns None if copy=False, else returns an AnnData object. Sets the following fields: adata.obs['louvain' | key_added]pandas.Series (dtype category)Array of dim (number of samples) that stores the subgroup id ('0', '1', …) for each cell. adata.uns['louvain' | key_added]['params']dictA dict with the values for the parameters resolution, random_state, and n_iterations.

Returns None if copy=False, else returns an AnnData object. Sets the following fields:

Array of dim (number of samples) that stores the subgroup id ('0', '1', …) for each cell.

A dict with the values for the parameters resolution, random_state, and n_iterations.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
neighbors()
```

Example 2 (unknown):
```unknown
RandomState
```

Example 3 (unknown):
```unknown
(obs_key, list_of_categories)
```

Example 4 (unknown):
```unknown
rapids_singlecell.tl.louvain()
```

Example 5 (unknown):
```unknown
MutableVertexPartition
```

Example 6 (unknown):
```unknown
mappingproxy({})
```

Example 7 (unknown):
```unknown
neighbors_key
```

Example 8 (python):
```python
adata.obs['louvain' | key_added]
```

Example 9 (unknown):
```unknown
pandas.Series
```

Example 10 (python):
```python
adata.uns['louvain' | key_added]['params']
```

Example 11 (unknown):
```unknown
random_state
```

Example 12 (unknown):
```unknown
n_iterations
```

---

## scanpy.metrics.morans_i

**URL:** http://127.0.0.1:9090/generated/scanpy.metrics.morans_i.html

**Contents:**
- scanpy.metrics.morans_i
- Contents
- scanpy.metrics.morans_i#

Calculate Moran’s I Global Autocorrelation Statistic.

Moran’s I is a global autocorrelation statistic for some measure on a graph. It is commonly used in spatial data analysis to assess autocorrelation on a 2D grid. It is closely related to Geary’s C, but not identical. More info can be found here.

AnnData object containing a graph (see use_graph) or the graph itself. See the examples for more info.

Values to calculate Moran’s I for. If this is two dimensional, should be of shape (n_features, n_cells). Otherwise should be of shape (n_cells,). This matrix can be selected from elements of the anndata object by using key word arguments: layer, obsm, obsp, or use_raw.

Key to use for graph in anndata object. If not provided, default neighbors connectivities will be used instead.

Key for adata.layers to choose vals.

Key for adata.obsm to choose vals.

Key for adata.obsp to choose vals.

Whether to use adata.raw.X for vals.

If vals is two dimensional, returns a 1 dimensional ndarray array. Returns a scalar if vals is 1d.

Calculate Moran’s I for each components of a dimensionality reduction:

It’s equivalent to call the function directly on the underlying arrays:

scanpy.metrics.gearys_c

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
(n_features, n_cells)
```

Example 2 (python):
```python
adata.layers
```

Example 3 (python):
```python
adata.raw.X
```

Example 4 (python):
```python
import scanpy as sc, numpy as np

pbmc = sc.datasets.pbmc68k_processed()
pc_c = sc.metrics.morans_i(pbmc, obsm="X_pca")
```

Example 5 (python):
```python
alt = sc.metrics.morans_i(pbmc.obsp["connectivities"], pbmc.obsm["X_pca"].T)
np.testing.assert_array_equal(pc_c, alt)
```

---

## scanpy.settings.writedir

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.writedir.html

**Contents:**
- scanpy.settings.writedir
- Contents
- scanpy.settings.writedir#

Directory where the function scanpy.write writes to by default.

scanpy.settings.verbosity

scanpy.settings.set_figure_params

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.writedir
```

Example 2 (unknown):
```unknown
settings.writedir
```

---

## scanpy.tl.dpt

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.dpt.html

**Contents:**
- scanpy.tl.dpt
- Contents
- scanpy.tl.dpt#

Infer progression of cells through geodesic distance along the graph [Haghverdi et al., 2016, Wolf et al., 2019].

Reconstruct the progression of a biological process from snapshot data. Diffusion Pseudotime was introduced by Haghverdi et al. [2016] and implemented within Scanpy [Wolf et al., 2018]. Here, we use a further developed version, which is able to deal with disconnected graphs [Wolf et al., 2019] and can be run in a hierarchical mode by setting the parameter n_branchings>1. We recommend, however, to only use dpt() for computing pseudotime (n_branchings=0) and to detect branchings via paga(). For pseudotime, you need to annotate your data with a root cell. For instance:

This requires running neighbors(), first. In order to reproduce the original implementation of DPT, use method=='gauss'. Using the default method=='umap' only leads to minor quantitative differences, though.

Added in version 1.1.

dpt() also requires to run diffmap() first. As previously, dpt() came with a default parameter of n_dcs=10 but diffmap() has a default parameter of n_comps=15, you need to pass n_comps=10 in diffmap() in order to exactly reproduce previous dpt() results.

Annotated data matrix.

The number of diffusion components to use.

Number of branchings to detect.

During recursive splitting of branches (‘dpt groups’) for n_branchings > 1, do not consider groups that contain less than min_group_size data points. If a float, min_group_size refers to a fraction of the total number of data points.

If a very small branch is detected upon splitting, shift away from maximum correlation in Kendall tau criterion of Haghverdi et al. [2016] to stabilize the splitting.

If not specified, dpt looks in .uns[‘neighbors’] for neighbors settings and .obsp[‘connectivities’] and .obsp[‘distances’] for connectivities and distances, respectively (default storage places for pp.neighbors). If specified, dpt looks in .uns[neighbors_key] for neighbors settings and .obsp[.uns[neighbors_key][‘connectivities_key’]] and .obsp[.uns[neighbors_key][‘distances_key’]] for connectivities and distances, respectively.

Copy instance before computation and return a copy. Otherwise, perform computation inplace and return None.

Returns None if copy=False, else returns an AnnData object. Sets the following fields (If n_branchings==0, no field adata.obs['dpt_groups'] will be written): adata.obs['dpt_pseudotime']pandas.Series (dtype float)Array of dim (number of samples) that stores the pseudotime of each cell, that is, the DPT distance with respect to the root cell. adata.obs['dpt_groups']pandas.Series (dtype category)Array of dim (number of samples) that stores the subgroup id (‘0’, ‘1’, …) for each cell. The groups typically correspond to ‘progenitor cells’, ‘undecided cells’ or ‘branches’ of a process.

Returns None if copy=False, else returns an AnnData object. Sets the following fields (If n_branchings==0, no field adata.obs['dpt_groups'] will be written):

Array of dim (number of samples) that stores the pseudotime of each cell, that is, the DPT distance with respect to the root cell.

Array of dim (number of samples) that stores the subgroup id (‘0’, ‘1’, …) for each cell. The groups typically correspond to ‘progenitor cells’, ‘undecided cells’ or ‘branches’ of a process.

The tool is similar to the R package destiny of Angerer et al. [2015].

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Diffusion Pseudotime
```

Example 2 (unknown):
```unknown
hierarchical
```

Example 3 (unknown):
```unknown
n_branchings>1
```

Example 4 (unknown):
```unknown
n_branchings=0
```

Example 5 (python):
```python
adata.uns["iroot"] = np.flatnonzero(adata.obs["cell_types"] == "Stem")[0]
```

Example 6 (unknown):
```unknown
neighbors()
```

Example 7 (unknown):
```unknown
method=='gauss'
```

Example 8 (unknown):
```unknown
method=='umap'
```

Example 9 (unknown):
```unknown
n_branchings
```

Example 10 (unknown):
```unknown
min_group_size
```

Example 11 (unknown):
```unknown
min_group_size
```

Example 12 (unknown):
```unknown
n_branchings==0
```

Example 13 (python):
```python
adata.obs['dpt_groups']
```

Example 14 (python):
```python
adata.obs['dpt_pseudotime']
```

Example 15 (unknown):
```unknown
pandas.Series
```

Example 16 (python):
```python
adata.obs['dpt_groups']
```

Example 17 (unknown):
```unknown
pandas.Series
```

---

## scanpy.datasets.toggleswitch

**URL:** http://127.0.0.1:9090/generated/scanpy.datasets.toggleswitch.html

**Contents:**
- scanpy.datasets.toggleswitch
- Contents
- scanpy.datasets.toggleswitch#

Simulated toggleswitch.

Data obtained simulating a simple toggleswitch [Gardner et al., 2000]

Annotated data matrix.

scanpy.datasets.paul15

scanpy.datasets.visium_sge

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
toggleswitch()
```

Example 2 (python):
```python
>>> import scanpy as sc
>>> sc.datasets.toggleswitch()
UserWarning: Observation names are not unique. To make them unique, call `.obs_names_make_unique`.
    utils.warn_names_duplicates("obs")
AnnData object with n_obs × n_vars = 200 × 2
    uns: 'iroot'
```

Example 3 (unknown):
```unknown
toggleswitch()
```

---

## scanpy.external.pl.sam

**URL:** http://127.0.0.1:9090/generated/scanpy.external.pl.sam.html

**Contents:**
- scanpy.external.pl.sam
- Contents
- scanpy.external.pl.sam#

Scatter plot using the SAM projection or another input projection.

A case-sensitive string indicating the projection to display (a key in adata.obsm) or a 2D numpy array with cell coordinates. If None, projection defaults to UMAP.

Cell color values overlaid on the projection. Can be a string from adata.obs to overlay cluster assignments / annotations or a 1D numpy array.

Plot output to the specified, existing axes. If None, create new figure window.

all keyword arguments in matplotlib.pyplot.scatter are eligible.

scanpy.external.pl.trimap

scanpy.external.pl.wishbone_marker_trajectory

By Scanpy development team

© Copyright 2025, scverse.

---

## scanpy.queries.biomart_annotations

**URL:** http://127.0.0.1:9090/generated/scanpy.queries.biomart_annotations.html

**Contents:**
- scanpy.queries.biomart_annotations
- Contents
- scanpy.queries.biomart_annotations#

Retrieve gene annotations from ensembl biomart.

Organism to query. Must be an organism in ensembl biomart. “hsapiens”, “mmusculus”, “drerio”, etc.

Attributes to query biomart for.

A valid BioMart host URL. Alternative values include archive urls (like “grch37.ensembl.org”) or regional mirrors (like “useast.ensembl.org”).

Whether pybiomart should use a cache for requests. Will create a .pybiomart.sqlite file in current directory if used.

Dataframe containing annotations.

Retrieve genes coordinates and chromosomes

scanpy.queries.gene_coordinates

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
biomart_annotations()
```

Example 2 (unknown):
```unknown
'www.ensembl.org'
```

Example 3 (unknown):
```unknown
.pybiomart.sqlite
```

Example 4 (python):
```python
>>> import scanpy as sc
>>> annot = sc.queries.biomart_annotations(
...     "hsapiens",
...     ["ensembl_gene_id", "start_position", "end_position", "chromosome_name"],
... ).set_index("ensembl_gene_id")
>>> adata.var[annot.columns] = annot
```

Example 5 (unknown):
```unknown
biomart_annotations()
```

---

## scanpy.settings.autosave

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.autosave.html

**Contents:**
- scanpy.settings.autosave
- Contents
- scanpy.settings.autosave#

Automatically save figures in figdir (default False).

Do not show plots/figures interactively.

scanpy.settings.N_PCS

scanpy.settings.autoshow

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.autosave
```

Example 2 (unknown):
```unknown
settings.autosave
```

---

## scanpy.settings.figdir

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.figdir.html

**Contents:**
- scanpy.settings.figdir
- Contents
- scanpy.settings.figdir#

Directory for saving figures (default './figures/').

scanpy.settings.datasetdir

scanpy.settings.file_format_data

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.figdir
```

Example 2 (unknown):
```unknown
'./figures/'
```

Example 3 (unknown):
```unknown
settings.figdir
```

---

## scanpy.settings.N_PCS

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.N_PCS.html

**Contents:**
- scanpy.settings.N_PCS
- Contents
- scanpy.settings.N_PCS#

Default number of principal components to use.

scanpy.settings.autosave

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.N_PCS
```

Example 2 (unknown):
```unknown
settings.N_PCS
```

---

## scanpy.tl.paga

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.paga.html

**Contents:**
- scanpy.tl.paga
- Contents
- scanpy.tl.paga#

Map out the coarse-grained connectivity structures of complex manifolds [Wolf et al., 2019].

By quantifying the connectivity of partitions (groups, clusters) of the single-cell graph, partition-based graph abstraction (PAGA) generates a much simpler abstracted graph (PAGA graph) of partitions, in which edge weights represent confidence in the presence of connections. By thresholding this confidence in paga(), a much simpler representation of the manifold data is obtained, which is nonetheless faithful to the topology of the manifold.

The confidence should be interpreted as the ratio of the actual versus the expected value of connections under the null model of randomly connecting partitions. We do not provide a p-value as this null model does not precisely capture what one would consider “connected” in real data, hence it strongly overestimates the expected value. See an extensive discussion of this in Wolf et al. [2019].

Note that you can use the result of paga() in umap() and draw_graph() via init_pos='paga' to get single-cell embeddings that are typically more faithful to the global topology.

An annotated data matrix.

Key for categorical in adata.obs. You can pass your predefined groups by choosing any categorical annotation of observations. Default: The first present key of 'leiden' or 'louvain'.

Use RNA velocity to orient edges in the abstracted graph and estimate transitions. Requires that adata.uns contains a directed single-cell graph with key ['velocity_graph']. This feature might be subject to change in the future.

The PAGA connectivity model.

If not specified, paga looks .uns['neighbors'] for neighbors settings and .obsp['connectivities'], .obsp['distances'] for connectivities and distances respectively (default storage places for pp.neighbors). If specified, paga looks .uns[neighbors_key] for neighbors settings and .obsp[.uns[neighbors_key]['connectivities_key']], .obsp[.uns[neighbors_key]['distances_key']] for connectivities and distances respectively.

Copy adata before computation and return a copy. Otherwise, perform computation inplace and return None.

Returns None if copy=False, else returns an AnnData object. Sets the following fields: adata.uns['connectivities']numpy.ndarray (dtype float)The full adjacency matrix of the abstracted graph, weights correspond to confidence in the connectivities of partitions. adata.uns['connectivities_tree']scipy.sparse.csr_matrix (dtype float)The adjacency matrix of the tree-like subgraph that best explains the topology.

Returns None if copy=False, else returns an AnnData object. Sets the following fields:

The full adjacency matrix of the abstracted graph, weights correspond to confidence in the connectivities of partitions.

The adjacency matrix of the tree-like subgraph that best explains the topology.

Together with a random walk-based distance measure (e.g. scanpy.tl.dpt()) this generates a partial coordinatization of data useful for exploring and explaining its variation.

pl.paga, pl.paga_path, pl.paga_compare

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
draw_graph()
```

Example 2 (unknown):
```unknown
init_pos='paga'
```

Example 3 (unknown):
```unknown
['velocity_graph']
```

Example 4 (unknown):
```unknown
.uns['neighbors']
```

Example 5 (unknown):
```unknown
.obsp['connectivities']
```

Example 6 (unknown):
```unknown
.obsp['distances']
```

Example 7 (unknown):
```unknown
pp.neighbors
```

Example 8 (unknown):
```unknown
.uns[neighbors_key]
```

Example 9 (unknown):
```unknown
.obsp[.uns[neighbors_key]['connectivities_key']]
```

Example 10 (unknown):
```unknown
.obsp[.uns[neighbors_key]['distances_key']]
```

Example 11 (python):
```python
adata.uns['connectivities']
```

Example 12 (unknown):
```unknown
numpy.ndarray
```

Example 13 (python):
```python
adata.uns['connectivities_tree']
```

Example 14 (unknown):
```unknown
scipy.sparse.csr_matrix
```

Example 15 (unknown):
```unknown
scanpy.tl.dpt()
```

Example 16 (unknown):
```unknown
pl.paga_path
```

Example 17 (unknown):
```unknown
pl.paga_compare
```

---

## scanpy.settings.datasetdir

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.datasetdir.html

**Contents:**
- scanpy.settings.datasetdir
- Contents
- scanpy.settings.datasetdir#

Directory for example datasets (default './data/').

scanpy.settings.categories_to_ignore

scanpy.settings.figdir

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.datasetdir
```

Example 2 (unknown):
```unknown
settings.datasetdir
```

---

## scanpy.external.pp.hashsolo

**URL:** http://127.0.0.1:9090/generated/scanpy.external.pp.hashsolo.html

**Contents:**
- scanpy.external.pp.hashsolo
- Contents
- scanpy.external.pp.hashsolo#

Probabilistic demultiplexing of cell hashing data using HashSolo [Bernstein et al., 2020].

More information and bug reports here.

The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

.obs columns that contain cell hashing counts.

Prior probabilities of each hypothesis, in the order [negative, singlet, doublet]. The default is set to [0.01, 0.8, 0.19] assuming barcode counts are from cells that have passed QC in the transcriptome space, e.g. UMI counts, pct mito reads, etc.

The column in .obs containing pre-existing cluster assignments (e.g. Leiden clusters or cell types, but not batch assignments). If provided, demultiplexing will be performed separately for each cluster.

The number of barcodes used to create the noise distribution. Defaults to len(cell_hashing_columns) - 2.

Whether to update adata in-place or return a copy.

A copy of the input adata if inplace=False, otherwise the input adata. The following fields are added: .obs["most_likely_hypothesis"]Index of the most likely hypothesis, where 0 corresponds to negative, 1 to singlet, and 2 to doublet. .obs["cluster_feature"]The cluster assignments used for demultiplexing. .obs["negative_hypothesis_probability"]Probability of the negative hypothesis. .obs["singlet_hypothesis_probability"]Probability of the singlet hypothesis. .obs["doublet_hypothesis_probability"]Probability of the doublet hypothesis. .obs["Classification"]:Classification of the cell, one of the barcodes in cell_hashing_columns, "Negative", or "Doublet".

A copy of the input adata if inplace=False, otherwise the input adata. The following fields are added:

Index of the most likely hypothesis, where 0 corresponds to negative, 1 to singlet, and 2 to doublet.

The cluster assignments used for demultiplexing.

Probability of the negative hypothesis.

Probability of the singlet hypothesis.

Probability of the doublet hypothesis.

Classification of the cell, one of the barcodes in cell_hashing_columns, "Negative", or "Doublet".

scanpy.external.pp.scanorama_integrate

scanpy.external.pp.dca

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
(0.01, 0.8, 0.19)
```

Example 2 (unknown):
```unknown
[negative, singlet, doublet]
```

Example 3 (unknown):
```unknown
[0.01, 0.8, 0.19]
```

Example 4 (unknown):
```unknown
len(cell_hashing_columns) - 2
```

Example 5 (unknown):
```unknown
inplace=False
```

Example 6 (unknown):
```unknown
.obs["most_likely_hypothesis"]
```

Example 7 (unknown):
```unknown
.obs["cluster_feature"]
```

Example 8 (unknown):
```unknown
.obs["negative_hypothesis_probability"]
```

Example 9 (unknown):
```unknown
.obs["singlet_hypothesis_probability"]
```

Example 10 (unknown):
```unknown
.obs["doublet_hypothesis_probability"]
```

Example 11 (unknown):
```unknown
.obs["Classification"]
```

Example 12 (unknown):
```unknown
cell_hashing_columns
```

Example 13 (python):
```python
>>> import anndata
>>> import scanpy.external as sce
>>> adata = anndata.read_h5ad("data.h5ad")
>>> sce.pp.hashsolo(adata, ["Hash1", "Hash2", "Hash3"])
>>> adata.obs.head()
```

---

## scanpy.metrics.confusion_matrix

**URL:** http://127.0.0.1:9090/generated/scanpy.metrics.confusion_matrix.html

**Contents:**
- scanpy.metrics.confusion_matrix
- Contents
- scanpy.metrics.confusion_matrix#

Given an original and new set of labels, create a labelled confusion matrix.

Parameters orig and new can either be entries in data or categorical arrays of the same size.

Optional dataframe to fill entries from.

Should the confusion matrix be normalized?

scanpy.metrics.gearys_c

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
confusion_matrix()
```

Example 2 (python):
```python
import scanpy as sc; import seaborn as sns
pbmc = sc.datasets.pbmc68k_reduced()
cmtx = sc.metrics.confusion_matrix("bulk_labels", "louvain", pbmc.obs)
sns.heatmap(cmtx)
```

Example 3 (unknown):
```unknown
confusion_matrix()
```

---

## scanpy.pp.normalize_per_cell

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.normalize_per_cell.html

**Contents:**
- scanpy.pp.normalize_per_cell
- Contents
- scanpy.pp.normalize_per_cell#

Normalize total counts per cell.

Deprecated since version 1.3.7: Use normalize_total() instead. The new function is equivalent to the present function, except that

the new function doesn’t filter cells based on min_counts, use filter_cells() if filtering is needed.

some arguments were renamed

copy is replaced by inplace

Normalize each cell by total counts over all genes, so that every cell has the same total count after normalization.

Similar functions are used, for example, by Seurat [Satija et al., 2015], Cell Ranger [Zheng et al., 2017] or SPRING [Weinreb et al., 2017].

The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

If None, after normalization, each cell has a total count equal to the median of the counts_per_cell before normalization.

Precomputed counts per cell.

Name of the field in adata.obs where the total counts per cell are stored.

If an AnnData is passed, determines whether a copy is returned.

Cells with counts less than min_counts are filtered out during normalization.

AnnData | ndarray | csr_matrix | csc_matrix | None

Returns None if copy=False, else returns an updated AnnData object. Sets the following fields: adata.Xnumpy.ndarray | scipy.sparse.csr_matrix (dtype float)Normalized count data matrix.

Returns None if copy=False, else returns an updated AnnData object. Sets the following fields:

Normalized count data matrix.

scanpy.pp.filter_genes_dispersion

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
normalize_per_cell()
```

Example 2 (unknown):
```unknown
normalize_total()
```

Example 3 (unknown):
```unknown
filter_cells()
```

Example 4 (unknown):
```unknown
numpy.ndarray
```

Example 5 (unknown):
```unknown
scipy.sparse.csr_matrix
```

Example 6 (python):
```python
>>> import scanpy as sc
>>> adata = AnnData(np.array([[1, 0], [3, 0], [5, 6]], dtype=np.float32))
>>> print(adata.X.sum(axis=1))
[ 1.  3. 11.]
>>> sc.pp.normalize_per_cell(adata)
>>> print(adata.obs)
   n_counts
0       1.0
1       3.0
2      11.0
>>> print(adata.X.sum(axis=1))
[3. 3. 3.]
>>> sc.pp.normalize_per_cell(
...     adata,
...     counts_per_cell_after=1,
...     key_n_counts="n_counts2",
... )
>>> print(adata.obs)
   n_counts  n_counts2
0       1.0        3.0
1       3.0        3.0
2      11.0        3.0
>>> print(adata.X.sum(axis=1))
[1. 1. 1.]
```

Example 7 (unknown):
```unknown
normalize_per_cell()
```

---

## scanpy.Neighbors.eigen_basis

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.eigen_basis.html

**Contents:**
- scanpy.Neighbors.eigen_basis
- Contents
- scanpy.Neighbors.eigen_basis#

Eigen basis of transition matrix.

scanpy.Neighbors.distances_dpt

scanpy.Neighbors.eigen_values

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Neighbors.eigen_basis
```

Example 2 (unknown):
```unknown
Neighbors.eigen_basis
```

---

## scanpy.read_hdf

**URL:** http://127.0.0.1:9090/generated/scanpy.read_hdf.html

**Contents:**
- scanpy.read_hdf
- Contents
- scanpy.read_hdf#

Read .h5 (hdf5) file.

Note: Also looks for fields row_names and col_names.

Filename of data file.

Name of dataset in the file.

By Scanpy development team

© Copyright 2025, scverse.

---

## scanpy.external.exporting.cellbrowser

**URL:** http://127.0.0.1:9090/generated/scanpy.external.exporting.cellbrowser.html

**Contents:**
- scanpy.external.exporting.cellbrowser
- Contents
- scanpy.external.exporting.cellbrowser#

Export adata to a UCSC Cell Browser project directory.

If html_dir is set, subsequently build the html files from the project directory into html_dir. If port is set, start an HTTP server in the background and serve html_dir on port.

By default, export all gene expression data from adata.raw, the annotations louvain, percent_mito, n_genes and n_counts and the top nb_marker cluster markers. All existing files in data_dir are overwritten, except cellbrowser.conf.

See UCSC Cellbrowser for details.

Annotated data matrix

Path to directory for exported Cell Browser files. Usually these are the files exprMatrix.tsv.gz, meta.tsv, coordinate files like tsne.coords.tsv, and cluster marker gene lists like markers.tsv. A file cellbrowser.conf is also created with pointers to these files. As a result, each adata object should have its own project_dir.

Name of dataset in Cell Browser, a string without special characters. This is written to data_dir/cellbrowser.conf. Ideally this is a short unique name for the dataset, like "pbmc3k" or "tabulamuris".

2-D embeddings in adata.obsm to export. The prefix X_ or X_draw_graph_ is not necessary. Coordinates missing from adata are skipped. By default (or when specifying 'all' or None), these keys are tried: ["tsne", "umap", "pagaFa", "pagaFr", "pagaUmap", "phate", "fa", "fr", "kk", "drl", "rt", "trimap"]. For these, default display labels are automatically used. For other values, you can specify a mapping from coordinate name to display label, e.g. {"tsne": "t-SNE by Scanpy"}.

Annotations in adata.obsm to export. Can be a mapping from annotation column name to display label. Specify None for all available columns in .obs.

Do not export the matrix. If you had previously exported this adata into the same data_dir, then there is no need to export the whole matrix again. This option will make the export a lot faster, e.g. when only coordinates or meta data were changed.

If this variable is set, the export will build html files from data_dir to html_dir, creating html/js/json files. Usually there is one global html output directory for all datasets. Often, html_dir is located under a webserver’s (like Apache) htdocs directory or is copied to one. A directory html_dir/project_name will be created and an index.html will be created under html_dir for all subdirectories. Existing files will be overwritten. If do not to use html_dir, you can use the command line tool cbBuild to build the html directory.

If this variable and html_dir are set, Python’s built-in web server will be spawned as a daemon in the background and serve the files under html_dir. To kill the process, call cellbrowser.cellbrowser.stop().

Activate debugging output

scanpy.external.exporting.spring_project

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
cellbrowser()
```

Example 2 (unknown):
```unknown
percent_mito
```

Example 3 (unknown):
```unknown
cellbrowser.conf
```

Example 4 (unknown):
```unknown
exprMatrix.tsv.gz
```

Example 5 (unknown):
```unknown
tsne.coords.tsv
```

Example 6 (unknown):
```unknown
markers.tsv
```

Example 7 (unknown):
```unknown
cellbrowser.conf
```

Example 8 (unknown):
```unknown
data_dir/cellbrowser.conf
```

Example 9 (unknown):
```unknown
"tabulamuris"
```

Example 10 (unknown):
```unknown
X_draw_graph_
```

Example 11 (unknown):
```unknown
{"tsne": "t-SNE by Scanpy"}
```

Example 12 (unknown):
```unknown
('louvain', 'percent_mito', 'n_genes', 'n_counts')
```

Example 13 (unknown):
```unknown
project_name
```

Example 14 (unknown):
```unknown
cellbrowser.cellbrowser.stop()
```

Example 15 (unknown):
```unknown
cellbrowser()
```

---

## scanpy.external.pl.trimap

**URL:** http://127.0.0.1:9090/generated/scanpy.external.pl.trimap.html

**Contents:**
- scanpy.external.pl.trimap
- Contents
- scanpy.external.pl.trimap#

Scatter plot in TriMap basis.

Annotated data matrix.

Keys for annotations of observations/cells or variables/genes, e.g., 'ann1' or ['ann1', 'ann2'].

Column name in .var DataFrame that stores gene symbols. By default var_names refer to the index column of the .var DataFrame. Setting this option allows alternative names to be used.

Use .raw attribute of adata for coloring with gene expression. If None, defaults to True if layer isn’t provided and adata.raw is present.

Name of the AnnData object layer that wants to be plotted. By default adata.raw.X is plotted. If use_raw=False is set, then adata.X is plotted. If layer is set to a valid layer name, then the layer is plotted. layer takes precedence over use_raw.

Color of edges. See draw_networkx_edges().

Where to look for neighbors connectivities. If not specified, this looks .obsp[‘connectivities’] for connectivities (default storage place for pp.neighbors). If specified, this looks .obsp[.uns[neighbors_key][‘connectivities_key’]] for connectivities.

Show arrows (deprecated in favour of scvelo.pl.velocity_embedding).

For continuous annotations used as color parameter, plot data points with higher values on top of others.

Restrict to a few categories in categorical observation annotation. The default is not to restrict to any groups.

0-indexed dimensions of the embedding to plot as integers. E.g. [(0, 1), (1, 2)]. Unlike components, this argument is used in the same way as colors, e.g. is used to specify a single plot at a time. Will eventually replace the components argument.

For instance, ['1,2', '2,3']. To plot all available components use components='all'.

Projection of plot (default: '2d').

Location of legend, either 'on data', 'right margin', None, or a valid keyword for the loc parameter of Legend.

Numeric size in pt or string describing the size. See set_fontsize().

Legend font weight. A numeric value in range 0-1000 or a string. Defaults to 'bold' if legend_loc == 'on data', otherwise to 'normal'. See set_fontweight().

Line width of the legend font outline in pt. Draws a white outline using the path effect withStroke.

Where to place the colorbar for continous variables. If None, no colorbar is added.

Point size. If None, is automatically computed as 120000 / n_cells. Can be a sequence containing the size for each cell. The order should be the same as in adata.obs.

Color map to use for continous variables. Can be a name or a Colormap instance (e.g. "magma”, "viridis" or mpl.cm.cividis), see get_cmap(). If None, the value of mpl.rcParams["image.cmap"] is used. The default color_map can be set using set_figure_params().

Colors to use for plotting categorical annotation groups. The palette can be a valid ListedColormap name ('Set2', 'tab20', …), a Cycler object, a dict mapping categories to colors, or a sequence of colors. Colors must be valid to matplotlib. (see is_color_like()). If None, mpl.rcParams["axes.prop_cycle"] is used unless the categorical variable already has colors stored in adata.uns["{var}_colors"]. If provided, values of adata.uns["{var}_colors"] will be set.

Color to use for null or masked values. Can be anything matplotlib accepts as a color. Used for all points if color=None.

If there are missing values, whether they get an entry in the legend. Currently only implemented for categorical legends.

Draw a frame around the scatter plot. Defaults to value set in set_figure_params(), defaults to True.

Provide title for panels either as string or list of strings, e.g. ['title1', 'title2', ...].

The value representing the lower limit of the color scale. Values smaller than vmin are plotted with the same color as vmin. vmin can be a number, a string, a function or None. If vmin is a string and has the format pN, this is interpreted as a vmin=percentile(N). For example vmin=’p1.5’ is interpreted as the 1.5 percentile. If vmin is function, then vmin is interpreted as the return value of the function over the list of values to plot. For example to set vmin tp the mean of the values to plot, def my_vmin(values): return np.mean(values) and then set vmin=my_vmin. If vmin is None (default) an automatic minimum value is used as defined by matplotlib scatter function. When making multiple plots, vmin can be a list of values, one for each plot. For example vmin=[0.1, 'p1', None, my_vmin]

The value representing the upper limit of the color scale. The format is the same as for vmin.

The value representing the center of the color scale. Useful for diverging colormaps. The format is the same as for vmin. Example: sc.pl.umap(adata, color='TREM2', vcenter='p50', cmap='RdBu_r')

If set to True, this will add a thin border around groups of dots. In some situations this can enhance the aesthetics of the resulting image

Tuple with two valid color names used to adjust the add_outline. The first color is the border color (default: black), while the second color is a gap color between the border color and the scatter dot (default: white).

Tuple with two width numbers used to adjust the outline. The first value is the width of the border color as a fraction of the scatter dot size (default: 0.3). The second value is width of the gap color (default: 0.05).

Number of panels per row.

Adjust the width of the space between multiple panels.

Adjust the height of the space between multiple panels.

Return the matplotlib figure.

Arguments to pass to matplotlib.pyplot.scatter(), for instance: the maximum and minimum values (e.g. vmin=-2, vmax=5).

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {'.pdf', '.png', '.svg'}.

A matplotlib axes object. Only works if plotting a single component.

Axes | list[Axes] | None

If show==False a Axes or a list of it.

scanpy.external.pl.phate

scanpy.external.pl.sam

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
['ann1', 'ann2']
```

Example 2 (unknown):
```unknown
use_raw=False
```

Example 3 (unknown):
```unknown
draw_networkx_edges()
```

Example 4 (unknown):
```unknown
scvelo.pl.velocity_embedding
```

Example 5 (unknown):
```unknown
['1,2', '2,3']
```

Example 6 (unknown):
```unknown
components='all'
```

Example 7 (unknown):
```unknown
'right margin'
```

Example 8 (unknown):
```unknown
'on data export'
```

Example 9 (unknown):
```unknown
'upper right'
```

Example 10 (unknown):
```unknown
'upper left'
```

Example 11 (unknown):
```unknown
'lower left'
```

Example 12 (unknown):
```unknown
'lower right'
```

Example 13 (unknown):
```unknown
'center left'
```

Example 14 (unknown):
```unknown
'center right'
```

Example 15 (unknown):
```unknown
'lower center'
```

Example 16 (unknown):
```unknown
'upper center'
```

Example 17 (unknown):
```unknown
'right margin'
```

Example 18 (unknown):
```unknown
'right margin'
```

Example 19 (unknown):
```unknown
set_fontsize()
```

Example 20 (unknown):
```unknown
legend_loc == 'on data'
```

Example 21 (unknown):
```unknown
set_fontweight()
```

Example 22 (unknown):
```unknown
mpl.cm.cividis
```

Example 23 (unknown):
```unknown
mpl.rcParams["image.cmap"]
```

Example 24 (unknown):
```unknown
set_figure_params()
```

Example 25 (unknown):
```unknown
ListedColormap
```

Example 26 (unknown):
```unknown
is_color_like()
```

Example 27 (unknown):
```unknown
mpl.rcParams["axes.prop_cycle"]
```

Example 28 (python):
```python
adata.uns["{var}_colors"]
```

Example 29 (python):
```python
adata.uns["{var}_colors"]
```

Example 30 (unknown):
```unknown
'lightgray'
```

Example 31 (unknown):
```unknown
set_figure_params()
```

Example 32 (unknown):
```unknown
['title1', 'title2', ...]
```

Example 33 (python):
```python
def my_vmin(values): return
np.mean(values)
```

Example 34 (unknown):
```unknown
vmin=my_vmin
```

Example 35 (unknown):
```unknown
vmin=[0.1, 'p1', None, my_vmin]
```

Example 36 (python):
```python
sc.pl.umap(adata, color='TREM2', vcenter='p50', cmap='RdBu_r')
```

Example 37 (unknown):
```unknown
('black', 'white')
```

Example 38 (unknown):
```unknown
(0.3, 0.05)
```

Example 39 (python):
```python
matplotlib.pyplot.scatter()
```

Example 40 (unknown):
```unknown
vmin=-2, vmax=5
```

Example 41 (unknown):
```unknown
show==False
```

---

## scanpy.Neighbors.eigen_values

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.eigen_values.html

**Contents:**
- scanpy.Neighbors.eigen_values
- Contents
- scanpy.Neighbors.eigen_values#

Eigen values of transition matrix.

scanpy.Neighbors.eigen_basis

scanpy.Neighbors.rp_forest

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Neighbors.eigen_values
```

Example 2 (unknown):
```unknown
Neighbors.eigen_values
```

---

## scanpy.Neighbors.transitions_sym

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.transitions_sym.html

**Contents:**
- scanpy.Neighbors.transitions_sym
- Contents
- scanpy.Neighbors.transitions_sym#

Symmetrized transition matrix (sparse matrix).

Is conjugate to the transition matrix via:

where self.Z is the diagonal matrix storing the normalization of the underlying kernel matrix.

scanpy.Neighbors.transitions

scanpy.Neighbors.compute_eigen

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Neighbors.transitions_sym
```

Example 2 (unknown):
```unknown
self.transitions_sym = self.Z / self.transitions * self.Z
```

Example 3 (unknown):
```unknown
Neighbors.transitions_sym
```

---

## scanpy.settings.autoshow

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.autoshow.html

**Contents:**
- scanpy.settings.autoshow
- Contents
- scanpy.settings.autoshow#

Automatically show figures if autosave == False (default True).

There is no need to call the matplotlib pl.show() in this case.

scanpy.settings.autosave

scanpy.settings.cache_compression

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.autoshow
```

Example 2 (unknown):
```unknown
autosave == False
```

Example 3 (unknown):
```unknown
settings.autoshow
```

---

## scanpy.tl.draw_graph

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.draw_graph.html

**Contents:**
- scanpy.tl.draw_graph
- Contents
- scanpy.tl.draw_graph#

Force-directed graph drawing [Chippada, 2018, Islam et al., 2011, Jacomy et al., 2014].

An alternative to tSNE that often preserves the topology of the data better. This requires running neighbors(), first.

The default layout (‘fa’, ForceAtlas2, Jacomy et al. [2014]) uses the package fa2-modified [Chippada, 2018], which can be installed via pip install fa2-modified.

Force-directed graph drawing describes a class of long-established algorithms for visualizing graphs. It was suggested for visualizing single-cell data by Islam et al. [2011]. Many other layouts as implemented in igraph [Csárdi and Nepusz, 2006] are available. Similar approaches have been used by Zunder et al. [2015] or Weinreb et al. [2017].

Annotated data matrix.

‘fa’ (ForceAtlas2) or any valid igraph layout. Of particular interest are ‘fr’ (Fruchterman Reingold), ‘grid_fr’ (Grid Fruchterman Reingold, faster than ‘fr’), ‘kk’ (Kamadi Kawai’, slower than ‘fr’), ‘lgl’ (Large Graph, very fast), ‘drl’ (Distributed Recursive Layout, pretty fast) and ‘rt’ (Reingold Tilford tree layout).

Root for tree layouts.

For layouts with random initialization like ‘fr’, change this to use different intial states for the optimization. If None, no seed is set.

Sparse adjacency matrix of the graph, defaults to neighbors connectivities.

By default, append layout.

Continue computation, starting off with ‘X_draw_graph_`layout`’.

'paga'/True, None/False, or any valid 2d-.obsm key. Use precomputed coordinates for initialization. If False/None (the default), initialize randomly.

If not specified, draw_graph looks at .obsp[‘connectivities’] for connectivities (default storage place for pp.neighbors). If specified, draw_graph looks at .obsp[.uns[neighbors_key][‘connectivities_key’]] for connectivities.

Use .obsp[obsp] as adjacency. You can’t specify both obsp and neighbors_key at the same time.

Return a copy instead of writing to adata.

Parameters of chosen igraph layout. See e.g. layout_fruchterman_reingold() [Fruchterman and Reingold, 1991]. One of the most important ones is maxiter.

Returns None if copy=False, else returns an AnnData object. Sets the following fields: adata.obsm['X_draw_graph_[layout | key_added_ext]']numpy.ndarray (dtype float)Coordinates of graph layout. E.g. for layout='fa' (the default), the field is called 'X_draw_graph_fa'. key_added_ext overwrites layout. adata.uns['draw_graph']: dictdraw_graph parameters.

Returns None if copy=False, else returns an AnnData object. Sets the following fields:

Coordinates of graph layout. E.g. for layout='fa' (the default), the field is called 'X_draw_graph_fa'. key_added_ext overwrites layout.

draw_graph parameters.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
draw_graph()
```

Example 2 (unknown):
```unknown
neighbors()
```

Example 3 (unknown):
```unknown
ForceAtlas2
```

Example 4 (unknown):
```unknown
fa2-modified
```

Example 5 (unknown):
```unknown
pip install fa2-modified
```

Example 6 (unknown):
```unknown
'rt_circular'
```

Example 7 (unknown):
```unknown
ForceAtlas2
```

Example 8 (unknown):
```unknown
RandomState
```

Example 9 (unknown):
```unknown
neighbors_key
```

Example 10 (unknown):
```unknown
layout_fruchterman_reingold()
```

Example 11 (python):
```python
adata.obsm['X_draw_graph_[layout | key_added_ext]']
```

Example 12 (unknown):
```unknown
numpy.ndarray
```

Example 13 (unknown):
```unknown
layout='fa'
```

Example 14 (unknown):
```unknown
'X_draw_graph_fa'
```

Example 15 (unknown):
```unknown
key_added_ext
```

Example 16 (python):
```python
adata.uns['draw_graph']
```

Example 17 (unknown):
```unknown
draw_graph()
```

---

## scanpy.external.pl.phate

**URL:** http://127.0.0.1:9090/generated/scanpy.external.pl.phate.html

**Contents:**
- scanpy.external.pl.phate
- Contents
- scanpy.external.pl.phate#

Scatter plot in PHATE basis.

Annotated data matrix.

Keys for annotations of observations/cells or variables/genes, e.g., 'ann1' or ['ann1', 'ann2'].

Column name in .var DataFrame that stores gene symbols. By default var_names refer to the index column of the .var DataFrame. Setting this option allows alternative names to be used.

Use .raw attribute of adata for coloring with gene expression. If None, defaults to True if layer isn’t provided and adata.raw is present.

Name of the AnnData object layer that wants to be plotted. By default adata.raw.X is plotted. If use_raw=False is set, then adata.X is plotted. If layer is set to a valid layer name, then the layer is plotted. layer takes precedence over use_raw.

Color of edges. See draw_networkx_edges().

Where to look for neighbors connectivities. If not specified, this looks .obsp[‘connectivities’] for connectivities (default storage place for pp.neighbors). If specified, this looks .obsp[.uns[neighbors_key][‘connectivities_key’]] for connectivities.

Show arrows (deprecated in favour of scvelo.pl.velocity_embedding).

For continuous annotations used as color parameter, plot data points with higher values on top of others.

Restrict to a few categories in categorical observation annotation. The default is not to restrict to any groups.

0-indexed dimensions of the embedding to plot as integers. E.g. [(0, 1), (1, 2)]. Unlike components, this argument is used in the same way as colors, e.g. is used to specify a single plot at a time. Will eventually replace the components argument.

For instance, ['1,2', '2,3']. To plot all available components use components='all'.

Projection of plot (default: '2d').

Location of legend, either 'on data', 'right margin', None, or a valid keyword for the loc parameter of Legend.

Numeric size in pt or string describing the size. See set_fontsize().

Legend font weight. A numeric value in range 0-1000 or a string. Defaults to 'bold' if legend_loc == 'on data', otherwise to 'normal'. See set_fontweight().

Line width of the legend font outline in pt. Draws a white outline using the path effect withStroke.

Where to place the colorbar for continous variables. If None, no colorbar is added.

Point size. If None, is automatically computed as 120000 / n_cells. Can be a sequence containing the size for each cell. The order should be the same as in adata.obs.

Color map to use for continous variables. Can be a name or a Colormap instance (e.g. "magma”, "viridis" or mpl.cm.cividis), see get_cmap(). If None, the value of mpl.rcParams["image.cmap"] is used. The default color_map can be set using set_figure_params().

Colors to use for plotting categorical annotation groups. The palette can be a valid ListedColormap name ('Set2', 'tab20', …), a Cycler object, a dict mapping categories to colors, or a sequence of colors. Colors must be valid to matplotlib. (see is_color_like()). If None, mpl.rcParams["axes.prop_cycle"] is used unless the categorical variable already has colors stored in adata.uns["{var}_colors"]. If provided, values of adata.uns["{var}_colors"] will be set.

Color to use for null or masked values. Can be anything matplotlib accepts as a color. Used for all points if color=None.

If there are missing values, whether they get an entry in the legend. Currently only implemented for categorical legends.

Draw a frame around the scatter plot. Defaults to value set in set_figure_params(), defaults to True.

Provide title for panels either as string or list of strings, e.g. ['title1', 'title2', ...].

The value representing the lower limit of the color scale. Values smaller than vmin are plotted with the same color as vmin. vmin can be a number, a string, a function or None. If vmin is a string and has the format pN, this is interpreted as a vmin=percentile(N). For example vmin=’p1.5’ is interpreted as the 1.5 percentile. If vmin is function, then vmin is interpreted as the return value of the function over the list of values to plot. For example to set vmin tp the mean of the values to plot, def my_vmin(values): return np.mean(values) and then set vmin=my_vmin. If vmin is None (default) an automatic minimum value is used as defined by matplotlib scatter function. When making multiple plots, vmin can be a list of values, one for each plot. For example vmin=[0.1, 'p1', None, my_vmin]

The value representing the upper limit of the color scale. The format is the same as for vmin.

The value representing the center of the color scale. Useful for diverging colormaps. The format is the same as for vmin. Example: sc.pl.umap(adata, color='TREM2', vcenter='p50', cmap='RdBu_r')

If set to True, this will add a thin border around groups of dots. In some situations this can enhance the aesthetics of the resulting image

Tuple with two valid color names used to adjust the add_outline. The first color is the border color (default: black), while the second color is a gap color between the border color and the scatter dot (default: white).

Tuple with two width numbers used to adjust the outline. The first value is the width of the border color as a fraction of the scatter dot size (default: 0.3). The second value is width of the gap color (default: 0.05).

Number of panels per row.

Adjust the width of the space between multiple panels.

Adjust the height of the space between multiple panels.

Return the matplotlib figure.

Arguments to pass to matplotlib.pyplot.scatter(), for instance: the maximum and minimum values (e.g. vmin=-2, vmax=5).

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {'.pdf', '.png', '.svg'}.

A matplotlib axes object. Only works if plotting a single component.

If show==False, a list of Axes objects. Every second element corresponds to the ‘right margin’ drawing area for color bars and legends.

scanpy.external.pl.trimap

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
['ann1', 'ann2']
```

Example 2 (unknown):
```unknown
use_raw=False
```

Example 3 (unknown):
```unknown
draw_networkx_edges()
```

Example 4 (unknown):
```unknown
scvelo.pl.velocity_embedding
```

Example 5 (unknown):
```unknown
['1,2', '2,3']
```

Example 6 (unknown):
```unknown
components='all'
```

Example 7 (unknown):
```unknown
'right margin'
```

Example 8 (unknown):
```unknown
'on data export'
```

Example 9 (unknown):
```unknown
'upper right'
```

Example 10 (unknown):
```unknown
'upper left'
```

Example 11 (unknown):
```unknown
'lower left'
```

Example 12 (unknown):
```unknown
'lower right'
```

Example 13 (unknown):
```unknown
'center left'
```

Example 14 (unknown):
```unknown
'center right'
```

Example 15 (unknown):
```unknown
'lower center'
```

Example 16 (unknown):
```unknown
'upper center'
```

Example 17 (unknown):
```unknown
'right margin'
```

Example 18 (unknown):
```unknown
'right margin'
```

Example 19 (unknown):
```unknown
set_fontsize()
```

Example 20 (unknown):
```unknown
legend_loc == 'on data'
```

Example 21 (unknown):
```unknown
set_fontweight()
```

Example 22 (unknown):
```unknown
mpl.cm.cividis
```

Example 23 (unknown):
```unknown
mpl.rcParams["image.cmap"]
```

Example 24 (unknown):
```unknown
set_figure_params()
```

Example 25 (unknown):
```unknown
ListedColormap
```

Example 26 (unknown):
```unknown
is_color_like()
```

Example 27 (unknown):
```unknown
mpl.rcParams["axes.prop_cycle"]
```

Example 28 (python):
```python
adata.uns["{var}_colors"]
```

Example 29 (python):
```python
adata.uns["{var}_colors"]
```

Example 30 (unknown):
```unknown
'lightgray'
```

Example 31 (unknown):
```unknown
set_figure_params()
```

Example 32 (unknown):
```unknown
['title1', 'title2', ...]
```

Example 33 (python):
```python
def my_vmin(values): return
np.mean(values)
```

Example 34 (unknown):
```unknown
vmin=my_vmin
```

Example 35 (unknown):
```unknown
vmin=[0.1, 'p1', None, my_vmin]
```

Example 36 (python):
```python
sc.pl.umap(adata, color='TREM2', vcenter='p50', cmap='RdBu_r')
```

Example 37 (unknown):
```unknown
('black', 'white')
```

Example 38 (unknown):
```unknown
(0.3, 0.05)
```

Example 39 (python):
```python
matplotlib.pyplot.scatter()
```

Example 40 (unknown):
```unknown
vmin=-2, vmax=5
```

Example 41 (unknown):
```unknown
show==False
```

Example 42 (python):
```python
>>> from anndata import AnnData
>>> import scanpy.external as sce
>>> import phate
>>> data, branches = phate.tree.gen_dla(
...     n_dim=100,
...     n_branch=20,
...     branch_length=100,
... )
>>> data.shape
(2000, 100)
>>> adata = AnnData(data)
>>> adata.obs["branches"] = branches
>>> sce.tl.phate(adata, k=5, a=20, t=150)
>>> adata.obsm["X_phate"].shape
(2000, 2)
>>> sce.pl.phate(
...     adata,
...     color="branches",
...     color_map="tab20",
... )
```

---

## scanpy.external.pp.harmony_integrate

**URL:** http://127.0.0.1:9090/generated/scanpy.external.pp.harmony_integrate.html

**Contents:**
- scanpy.external.pp.harmony_integrate
- Contents
- scanpy.external.pp.harmony_integrate#

Use harmonypy [Korsunsky et al., 2019] to integrate different experiments.

Harmony [Korsunsky et al., 2019] is an algorithm for integrating single-cell data from multiple experiments. This function uses the python port of Harmony, harmonypy, to integrate single-cell data stored in an AnnData object. As Harmony works by adjusting the principal components, this function should be run after performing PCA but before computing the neighbor graph, as illustrated in the example below.

The annotated data matrix.

The name of the column in adata.obs that differentiates among experiments/batches. To integrate over two or more covariates, you can pass multiple column names as a list. See vars_use parameter of the harmonypy package for more details.

The name of the field in adata.obsm where the PCA table is stored. Defaults to 'X_pca', which is the default for sc.pp.pca().

The name of the field in adata.obsm where the adjusted PCA table will be stored after running this function. Defaults to X_pca_harmony.

Any additional arguments will be passed to harmonypy.run_harmony().

Updates adata with the field adata.obsm[obsm_out_field], containing principal components adjusted by Harmony such that different experiments are integrated.

First, load libraries and example dataset, and preprocess.

We now arbitrarily assign a batch metadata variable to each cell for the sake of example, but during real usage there would already be a column in adata.obs giving the experiment each cell came from.

Finally, run harmony. Afterwards, there will be a new table in adata.obsm containing the adjusted PC’s.

scanpy.external.pp.bbknn

scanpy.external.pp.mnn_correct

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
harmony_integrate()
```

Example 2 (python):
```python
sc.pp.pca()
```

Example 3 (unknown):
```unknown
'X_pca_harmony'
```

Example 4 (unknown):
```unknown
X_pca_harmony
```

Example 5 (unknown):
```unknown
harmonypy.run_harmony()
```

Example 6 (python):
```python
adata.obsm[obsm_out_field]
```

Example 7 (python):
```python
>>> import scanpy as sc
>>> import scanpy.external as sce
>>> adata = sc.datasets.pbmc3k()
>>> sc.pp.recipe_zheng17(adata)
>>> sc.pp.pca(adata)
```

Example 8 (python):
```python
>>> adata.obs["batch"] = 1350 * ["a"] + 1350 * ["b"]
```

Example 9 (python):
```python
>>> sce.pp.harmony_integrate(adata, "batch")
>>> "X_pca_harmony" in adata.obsm
True
```

Example 10 (unknown):
```unknown
harmony_integrate()
```

---

## scanpy.pl.ranking

**URL:** http://127.0.0.1:9090/generated/scanpy.pl.ranking.html

**Contents:**
- scanpy.pl.ranking
- Contents
- scanpy.pl.ranking#

See, for example, how this is used in pl.pca_loadings.

The attribute of AnnData that contains the score.

The scores to look up an array from the attribute of adata.

Returns matplotlib gridspec with access to the axes.

By Scanpy development team

© Copyright 2025, scverse.

---

## scanpy.pl.tracksplot

**URL:** http://127.0.0.1:9090/generated/scanpy.pl.tracksplot.html

**Contents:**
- scanpy.pl.tracksplot
- Contents
- scanpy.pl.tracksplot#

Compact plot of expression of a list of genes.

In this type of plot each var_name is plotted as a filled line plot where the y values correspond to the var_name values and x is each of the cells. Best results are obtained when using raw counts that are not log.

groupby is required to sort and order the values using the respective group and should be a categorical value.

Annotated data matrix.

var_names should be a valid subset of adata.var_names. If var_names is a mapping, then the key is used as label to group the values (see var_group_labels). The mapping values should be sequences of valid adata.var_names. In this case either coloring or ‘brackets’ are used for the grouping of var names depending on the plot. When var_names is a mapping, then the var_group_labels and var_group_positions are set.

The key of the observation grouping to consider.

Use raw attribute of adata if present.

Plot on logarithmic axis.

Only used if groupby observation is not categorical. This value determines the number of groups into which the groupby observation should be subdivided.

Order in which to show the categories. Note: add_dendrogram or add_totals can change the categories order.

Figure size when multi_panel=True. Otherwise the rcParam['figure.figsize] value is used. Format is (width, height)

If True or a valid dendrogram key, a dendrogram based on the hierarchical clustering between the groupby categories is added. The dendrogram information is computed using scanpy.tl.dendrogram(). If tl.dendrogram has not been called previously the function is called with default parameters.

Column name in .var DataFrame that stores gene symbols. By default var_names refer to the index column of the .var DataFrame. Setting this option allows alternative names to be used.

Use this parameter to highlight groups of var_names. This will draw a ‘bracket’ or a color block between the given start and end positions. If the parameter var_group_labels is set, the corresponding labels are added on top/left. E.g. var_group_positions=[(4,10)] will add a bracket between the fourth var_name and the tenth var_name. By giving more positions, more brackets/color blocks are drawn.

Labels for each of the var_group_positions that want to be highlighted.

Label rotation degrees. By default, labels larger than 4 characters are rotated 90 degrees.

Name of the AnnData object layer that wants to be plotted. By default adata.raw.X is plotted. If use_raw=False is set, then adata.X is plotted. If layer is set to a valid layer name, then the layer is plotted. layer takes precedence over use_raw.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {'.pdf', '.png', '.svg'}.

A matplotlib axes object. Only works if plotting a single component.

Are passed to heatmap().

dict[str, Axes] | None

Using var_names as list:

Using var_names as dict:

to plot marker genes identified using the rank_genes_groups() function.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
tracksplot()
```

Example 2 (python):
```python
adata.var_names
```

Example 3 (unknown):
```unknown
var_group_labels
```

Example 4 (python):
```python
adata.var_names
```

Example 5 (unknown):
```unknown
var_group_labels
```

Example 6 (unknown):
```unknown
var_group_positions
```

Example 7 (unknown):
```unknown
multi_panel=True
```

Example 8 (unknown):
```unknown
rcParam['figure.figsize]
```

Example 9 (unknown):
```unknown
scanpy.tl.dendrogram()
```

Example 10 (unknown):
```unknown
tl.dendrogram
```

Example 11 (unknown):
```unknown
var_group_labels
```

Example 12 (unknown):
```unknown
var_group_positions=[(4,10)]
```

Example 13 (unknown):
```unknown
var_group_positions
```

Example 14 (unknown):
```unknown
use_raw=False
```

Example 15 (python):
```python
import scanpy as sc
adata = sc.datasets.pbmc68k_reduced()
markers = ['C1QA', 'PSAP', 'CD79A', 'CD79B', 'CST3', 'LYZ']
sc.pl.tracksplot(adata, markers, groupby='bulk_labels', dendrogram=True)
```

Example 16 (python):
```python
markers = {'T-cell': 'CD3D', 'B-cell': 'CD79A', 'myeloid': 'CST3'}
sc.pl.tracksplot(adata, markers, groupby='bulk_labels', dendrogram=True)
```

Example 17 (unknown):
```unknown
pl.rank_genes_groups_tracksplot
```

Example 18 (unknown):
```unknown
rank_genes_groups()
```

Example 19 (unknown):
```unknown
tracksplot()
```

---

## scanpy.Neighbors.compute_transitions

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.compute_transitions.html

**Contents:**
- scanpy.Neighbors.compute_transitions
- Contents
- scanpy.Neighbors.compute_transitions#

Compute transition matrix.

The density rescaling of Coifman and Lafon (2006): Then only the geometry of the data matters, not the sampled density.

Makes attributes .transitions_sym and .transitions available.

scanpy.Neighbors.compute_neighbors

scanpy.Neighbors.to_igraph

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Neighbors.compute_transitions()
```

Example 2 (unknown):
```unknown
.transitions_sym
```

Example 3 (unknown):
```unknown
.transitions
```

Example 4 (unknown):
```unknown
Neighbors.compute_transitions()
```

---

## scanpy.settings.logpath

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.logpath.html

**Contents:**
- scanpy.settings.logpath
- Contents
- scanpy.settings.logpath#

The file path logfile was set to.

scanpy.settings.logfile

scanpy.settings.max_memory

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.logpath
```

Example 2 (unknown):
```unknown
settings.logpath
```

---

## scanpy.external.pp.dca

**URL:** http://127.0.0.1:9090/generated/scanpy.external.pp.dca.html

**Contents:**
- scanpy.external.pp.dca
- Contents
- scanpy.external.pp.dca#

Deep count autoencoder [Eraslan et al., 2019].

Fits a count autoencoder to the raw count data given in the anndata object in order to denoise the data and to capture hidden representation of cells in low dimensions. Type of the autoencoder and return values are determined by the parameters.

More information and bug reports here.

An anndata file with .raw attribute representing raw counts.

denoise overwrites adata.X with denoised expression values. In latent mode DCA adds adata.obsm['X_dca'] to given adata object. This matrix represent latent representation of cells via DCA.

Type of the autoencoder. Return values and the architecture is determined by the type e.g. nb does not provide dropout probabilities. Types that end with “-conddisp”, assumes that dispersion is mean dependant.

If true, library size normalization is performed using the sc.pp.normalize_per_cell function in Scanpy and saved into adata object. Mean layer is re-introduces library size differences by scaling the mean value of each cell in the output layer. See the manuscript for more details.

If true, the input of the autoencoder is centered using sc.pp.scale function of Scanpy. Note that the output is kept as raw counts as loss functions are designed for the count data.

If true, the input of the autoencoder is log transformed with a pseudocount of one using sc.pp.log1p function of Scanpy.

Width of hidden layers.

Probability of weight dropout in the autoencoder (per layer if list or tuple).

If true, batch normalization is performed.

Activation function of hidden layers.

Initialization method used to initialize weights.

Additional keyword arguments for the autoencoder.

Number of total epochs in training.

Reduces learning rate if validation loss does not improve in given number of epochs.

Stops training if validation loss does not improve in given number of epochs.

Number of samples in the batch used for SGD.

Type of optimization method used for training.

Seed for python, numpy and tensorflow.

Number of threads to use in training. All cores are used by default.

Learning rate to use in the training.

If true, prints additional information about training and architecture.

Additional keyword arguments for the training process.

If true, trained autoencoder object is returned. See “Returns”.

If true, all additional parameters of DCA are stored in adata.obsm such as dropout probabilities (obsm[‘X_dca_dropout’]) and estimated dispersion values (obsm[‘X_dca_dispersion’]), in case that autoencoder is of type zinb or zinb-conddisp.

If true, a copy of anndata is returned.

If copy is true and return_model is false, AnnData object is returned. In “denoise” mode, adata.X is overwritten with the denoised values. In “latent” mode, latent low dimensional representation of cells are stored in adata.obsm['X_dca'] and adata.X is not modified. Note that these values are not corrected for library size effects. If return_info is true, all estimated distribution parameters are stored in AnnData like this: .obsm["X_dca_dropout"]The mixture coefficient (pi) of the zero component in ZINB, i.e. dropout probability (if ae_type is zinb or zinb-conddisp). .obsm["X_dca_dispersion"]The dispersion parameter of NB. .uns["dca_loss_history"]The loss history of the training. See .history attribute of Keras History class for mode details. Finally, the raw counts are stored in .raw attribute of AnnData object. If return_model is given, trained model is returned. When both copy and return_model are true, a tuple of anndata and model is returned in that order.

If copy is true and return_model is false, AnnData object is returned.

In “denoise” mode, adata.X is overwritten with the denoised values. In “latent” mode, latent low dimensional representation of cells are stored in adata.obsm['X_dca'] and adata.X is not modified. Note that these values are not corrected for library size effects.

If return_info is true, all estimated distribution parameters are stored in AnnData like this:

The mixture coefficient (pi) of the zero component in ZINB, i.e. dropout probability (if ae_type is zinb or zinb-conddisp).

The dispersion parameter of NB.

The loss history of the training. See .history attribute of Keras History class for mode details.

Finally, the raw counts are stored in .raw attribute of AnnData object.

If return_model is given, trained model is returned. When both copy and return_model are true, a tuple of anndata and model is returned in that order.

scanpy.external.pp.hashsolo

scanpy.external.pp.magic

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (python):
```python
adata.obsm['X_dca']
```

Example 2 (unknown):
```unknown
'zinb-conddisp'
```

Example 3 (unknown):
```unknown
'nb-conddisp'
```

Example 4 (unknown):
```unknown
'nb-conddisp'
```

Example 5 (python):
```python
sc.pp.normalize_per_cell
```

Example 6 (python):
```python
sc.pp.scale
```

Example 7 (python):
```python
sc.pp.log1p
```

Example 8 (unknown):
```unknown
(64, 32, 64)
```

Example 9 (unknown):
```unknown
'glorot_uniform'
```

Example 10 (unknown):
```unknown
mappingproxy({})
```

Example 11 (unknown):
```unknown
RandomState
```

Example 12 (unknown):
```unknown
mappingproxy({})
```

Example 13 (unknown):
```unknown
return_model
```

Example 14 (python):
```python
adata.obsm['X_dca']
```

Example 15 (unknown):
```unknown
return_info
```

Example 16 (unknown):
```unknown
.obsm["X_dca_dropout"]
```

Example 17 (unknown):
```unknown
zinb-conddisp
```

Example 18 (unknown):
```unknown
.obsm["X_dca_dispersion"]
```

Example 19 (unknown):
```unknown
.uns["dca_loss_history"]
```

Example 20 (unknown):
```unknown
return_model
```

Example 21 (unknown):
```unknown
return_model
```

---

## scanpy.settings.max_memory

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.max_memory.html

**Contents:**
- scanpy.settings.max_memory
- Contents
- scanpy.settings.max_memory#

Maximum memory usage in Gigabyte.

Is currently not well respected…

scanpy.settings.logpath

scanpy.settings.n_jobs

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.max_memory
```

Example 2 (unknown):
```unknown
settings.max_memory
```

---

## scanpy.pp.filter_cells

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.filter_cells.html

**Contents:**
- scanpy.pp.filter_cells
- Contents
- scanpy.pp.filter_cells#

Filter cell outliers based on counts and numbers of genes expressed.

For instance, only keep cells with at least min_counts counts or min_genes genes expressed. This is to filter measurement outliers, i.e. “unreliable” observations.

Only provide one of the optional parameters min_counts, min_genes, max_counts, max_genes per call.

The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

Minimum number of counts required for a cell to pass filtering.

Minimum number of genes expressed required for a cell to pass filtering.

Maximum number of counts required for a cell to pass filtering.

Maximum number of genes expressed required for a cell to pass filtering.

Perform computation inplace or return result.

AnnData | tuple[ndarray, ndarray] | None

Depending on inplace, returns the following arrays or directly subsets and annotates the data matrix: cells_subsetndarrayBoolean index mask that does filtering. True means that the cell is kept. False means the cell is removed. number_per_cellndarrayDepending on what was thresholded (counts or genes), the array stores n_counts or n_cells per gene.

Depending on inplace, returns the following arrays or directly subsets and annotates the data matrix:

Boolean index mask that does filtering. True means that the cell is kept. False means the cell is removed.

Depending on what was thresholded (counts or genes), the array stores n_counts or n_cells per gene.

scanpy.pp.calculate_qc_metrics

scanpy.pp.filter_genes

By Scanpy development team

© Copyright 2025, scverse.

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
>>> int(adata.obs["n_genes"].min())
1
>>> # filter manually
>>> adata_copy = adata[adata.obs["n_genes"] >= 3]
>>> adata_copy.n_obs
554
>>> int(adata_copy.obs["n_genes"].min())
3
>>> # actually do some filtering
>>> sc.pp.filter_cells(adata, min_genes=3)
>>> adata.n_obs
554
>>> int(adata.obs["n_genes"].min())
3
```

Example 3 (unknown):
```unknown
filter_cells()
```

---

## scanpy.external.pl.wishbone_marker_trajectory

**URL:** http://127.0.0.1:9090/generated/scanpy.external.pl.wishbone_marker_trajectory.html

**Contents:**
- scanpy.external.pl.wishbone_marker_trajectory
- Contents
- scanpy.external.pl.wishbone_marker_trajectory#

Plot marker trends along trajectory, and return trajectory branches.

Intended for further analysis and visualization (heatmap, etc.).

Annotated data matrix.

Iterable of markers/genes to be plotted.

Logical indicating if the trends should be accompanied with variance.

Number of bins for calculating marker density.

Parameter controlling the degree of smoothing.

Minimum difference in marker expression after normalization to show separate trends for the two branches.

Return the matplotlib figure.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {'.pdf', '.png', '.svg'}.

A matplotlib axes object. Only works if plotting a single component.

Updates adata with the following fields: trunk_wishbonepandas.DataFrame (adata.uns)Computed values before branching branch1_wishbonepandas.DataFrame (adata.uns)Computed values for the first branch branch2_wishbonepandas.DataFrame (adata.uns)Computed values for the second branch.

Updates adata with the following fields:

Computed values before branching

Computed values for the first branch

Computed values for the second branch.

scanpy.external.pl.sam

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
wishbone_marker_trajectory()
```

Example 2 (unknown):
```unknown
trunk_wishbone
```

Example 3 (unknown):
```unknown
pandas.DataFrame
```

Example 4 (unknown):
```unknown
branch1_wishbone
```

Example 5 (unknown):
```unknown
pandas.DataFrame
```

Example 6 (unknown):
```unknown
branch2_wishbone
```

Example 7 (unknown):
```unknown
pandas.DataFrame
```

Example 8 (unknown):
```unknown
wishbone_marker_trajectory()
```

---

## scanpy.settings.file_format_data

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.file_format_data.html

**Contents:**
- scanpy.settings.file_format_data
- Contents
- scanpy.settings.file_format_data#

File format for saving AnnData objects.

scanpy.settings.figdir

scanpy.settings.file_format_figs

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.file_format_data
```

Example 2 (unknown):
```unknown
settings.file_format_data
```

---

## scanpy.get.rank_genes_groups_df

**URL:** http://127.0.0.1:9090/generated/scanpy.get.rank_genes_groups_df.html

**Contents:**
- scanpy.get.rank_genes_groups_df
- Contents
- scanpy.get.rank_genes_groups_df#

Get scanpy.tl.rank_genes_groups() results in the form of a DataFrame.

Object to get results from.

Which group (as in scanpy.tl.rank_genes_groups()’s groupby argument) to return results from. Can be a list. All groups are returned if groups is None.

Key differential expression groups were stored under.

Return only adjusted p-values below the cutoff.

Minimum logfc to return.

Maximum logfc to return.

Column name in .var DataFrame that stores gene symbols. Specifying this will add that column to the returned dataframe.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
rank_genes_groups_df()
```

Example 2 (unknown):
```unknown
scanpy.tl.rank_genes_groups()
```

Example 3 (unknown):
```unknown
scanpy.tl.rank_genes_groups()
```

Example 4 (unknown):
```unknown
'rank_genes_groups'
```

Example 5 (python):
```python
>>> import scanpy as sc
>>> pbmc = sc.datasets.pbmc68k_reduced()
>>> sc.tl.rank_genes_groups(pbmc, groupby="louvain", use_raw=True)
>>> dedf = sc.get.rank_genes_groups_df(pbmc, group="0")
```

Example 6 (unknown):
```unknown
rank_genes_groups_df()
```

---

## scanpy.pl.filter_genes_dispersion

**URL:** http://127.0.0.1:9090/generated/scanpy.pl.filter_genes_dispersion.html

**Contents:**
- scanpy.pl.filter_genes_dispersion
- Contents
- scanpy.pl.filter_genes_dispersion#

Plot dispersions versus means for genes.

Produces Supp. Fig. 5c of Zheng et al. (2017) and MeanVarPlot() of Seurat.

Result of filter_genes_dispersion().

Plot on logarithmic axes.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {{'.pdf', '.png', '.svg'}}.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
filter_genes_dispersion()
```

Example 2 (unknown):
```unknown
filter_genes_dispersion()
```

Example 3 (unknown):
```unknown
filter_genes_dispersion()
```

---

## scanpy.Verbosity.override

**URL:** http://127.0.0.1:9090/generated/scanpy.Verbosity.override.html

**Contents:**
- scanpy.Verbosity.override
- Contents
- scanpy.Verbosity.override#

Temporarily override verbosity.

Generator[Verbosity, None, None]

scanpy.Verbosity.debug

scanpy.logging.print_header

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Verbosity.override()
```

Example 2 (python):
```python
>>> import scanpy as sc
>>> sc.settings.verbosity = sc.Verbosity.info
>>> with sc.settings.verbosity.override(sc.settings.verbosity.debug):
...     sc.settings.verbosity
<Verbosity.debug: 4>
>>> sc.settings.verbosity
<Verbosity.info: 2>
```

Example 3 (unknown):
```unknown
Verbosity.override()
```

---

## scanpy.logging.print_header

**URL:** http://127.0.0.1:9090/generated/scanpy.logging.print_header.html

**Contents:**
- scanpy.logging.print_header
- Contents
- scanpy.logging.print_header#

Versions that might influence the numerical results.

Matplotlib and Seaborn are excluded from this.

Optional path for dependency output.

scanpy.Verbosity.override

scanpy.logging.print_versions

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
print_header()
```

Example 2 (unknown):
```unknown
print_header()
```

---

## scanpy.Verbosity.hint

**URL:** http://127.0.0.1:9090/generated/scanpy.Verbosity.hint.html

**Contents:**
- scanpy.Verbosity.hint
- Contents
- scanpy.Verbosity.hint#

scanpy.Verbosity.info

scanpy.Verbosity.debug

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Verbosity.hint
```

Example 2 (unknown):
```unknown
Verbosity.hint
```

---

## scanpy.external.pp.bbknn

**URL:** http://127.0.0.1:9090/generated/scanpy.external.pp.bbknn.html

**Contents:**
- scanpy.external.pp.bbknn
- Contents
- scanpy.external.pp.bbknn#

Batch balanced kNN [Polański et al., 2019].

Batch balanced kNN alters the kNN procedure to identify each cell’s top neighbours in each batch separately instead of the entire cell pool with no accounting for batch. The nearest neighbours for each batch are then merged to create a final list of neighbours for the cell. Aligns batches in a quick and lightweight manner.

For use in the scanpy workflow as an alternative to neighbors().

This is just a wrapper of bbknn.bbknn(): up to date docstring, more information and bug reports there.

Needs the PCA computed and stored in adata.obsm["X_pca"].

adata.obs column name discriminating between your batches.

The dimensionality reduction in .obsm to use for neighbour detection. Defaults to PCA.

If True, use approximate neighbour finding - annoy or PyNNDescent. This results in a quicker run time for large datasets while also potentially increasing the degree of batch correction.

Only used when approx=True. If True, will use annoy for neighbour finding. If False, will use pyNNDescent instead.

What distance metric to use. The options depend on the choice of neighbour algorithm. ”euclidean”, the default, is always available. Annoy supports “angular”, “manhattan” and “hamming”. PyNNDescent supports metrics listed in pynndescent.distances.named_distances and custom functions, including compiled Numba code. >>> import pynndescent >>> pynndescent.distances.named_distances.keys() dict_keys(['euclidean', 'l2', 'sqeuclidean', 'manhattan', 'taxicab', 'l1', 'chebyshev', 'linfinity', 'linfty', 'linf', 'minkowski', 'seuclidean', 'standardised_euclidean', 'wminkowski', ...]) KDTree supports members of sklearn.neighbors.KDTree’s valid_metrics list, or parameterised DistanceMetric objects: >>> import sklearn.neighbors >>> sklearn.neighbors.KDTree.valid_metrics ['euclidean', 'l2', 'minkowski', 'p', 'manhattan', 'cityblock', 'l1', 'chebyshev', 'infinity'] Note check the relevant documentation for up-to-date lists.

What distance metric to use. The options depend on the choice of neighbour algorithm.

”euclidean”, the default, is always available.

Annoy supports “angular”, “manhattan” and “hamming”.

PyNNDescent supports metrics listed in pynndescent.distances.named_distances and custom functions, including compiled Numba code.

KDTree supports members of sklearn.neighbors.KDTree’s valid_metrics list, or parameterised DistanceMetric objects:

check the relevant documentation for up-to-date lists.

If True, return a copy instead of writing to the supplied adata.

How many top neighbours to report for each batch; total number of neighbours in the initial k-nearest-neighbours computation will be this number times the number of batches. This then serves as the basis for the construction of a symmetrical matrix of connectivities.

How many dimensions (in case of PCA, principal components) to use in the analysis.

Trim the neighbours of each cell to these many top connectivities. May help with population independence and improve the tidiness of clustering. The lower the value the more independent the individual populations, at the cost of more conserved batch effect. If None, sets the parameter value automatically to 10 times neighbors_within_batch times the number of batches. Set to 0 to skip.

Only used with annoy neighbour identification. The number of trees to construct in the annoy forest. More trees give higher precision when querying, at the cost of increased run time and resource intensity.

Only used with pyNNDescent neighbour identification. The number of neighbours to include in the approximate neighbour graph. More neighbours give higher precision when querying, at the cost of increased run time and resource intensity.

Only used with pyNNDescent neighbour identification. The RNG seed to use when creating the graph.

If approx=False and the metric is “euclidean”, use the faiss package to compute nearest neighbours if installed. This improves performance at a minor cost to numerical precision as faiss operates on float32.

UMAP connectivity computation parameter, float between 0 and 1, controlling the blend between a connectivity matrix formed exclusively from mutual nearest neighbour pairs (0) and a union of all observed neighbour relationships with the mutual pairs emphasised (1)

UMAP connectivity computation parameter, how many nearest neighbors of each cell are assumed to be fully connected (and given a connectivity value of 1)

The adata with the batch-corrected graph.

scanpy.external.pp.harmony_integrate

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
neighbors()
```

Example 2 (unknown):
```unknown
bbknn.bbknn()
```

Example 3 (python):
```python
adata.obsm["X_pca"]
```

Example 4 (unknown):
```unknown
approx=True
```

Example 5 (unknown):
```unknown
DistanceMetric
```

Example 6 (unknown):
```unknown
'euclidean'
```

Example 7 (unknown):
```unknown
pynndescent.distances.named_distances
```

Example 8 (python):
```python
>>> import pynndescent
>>> pynndescent.distances.named_distances.keys()
dict_keys(['euclidean', 'l2', 'sqeuclidean', 'manhattan', 'taxicab', 'l1', 'chebyshev', 'linfinity',
'linfty', 'linf', 'minkowski', 'seuclidean', 'standardised_euclidean', 'wminkowski', ...])
```

Example 9 (unknown):
```unknown
sklearn.neighbors.KDTree
```

Example 10 (unknown):
```unknown
valid_metrics
```

Example 11 (unknown):
```unknown
DistanceMetric
```

Example 12 (python):
```python
>>> import sklearn.neighbors
>>> sklearn.neighbors.KDTree.valid_metrics
['euclidean', 'l2', 'minkowski', 'p', 'manhattan', 'cityblock', 'l1', 'chebyshev', 'infinity']
```

Example 13 (unknown):
```unknown
neighbors_within_batch
```

Example 14 (unknown):
```unknown
approx=False
```

---

## scanpy.settings.verbosity

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.verbosity.html

**Contents:**
- scanpy.settings.verbosity
- Contents
- scanpy.settings.verbosity#

Verbosity level (default Verbosity.warning).

scanpy.settings.plot_suffix

scanpy.settings.writedir

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.verbosity
```

Example 2 (unknown):
```unknown
Verbosity.warning
```

Example 3 (unknown):
```unknown
settings.verbosity
```

---

## scanpy.external.exporting.spring_project

**URL:** http://127.0.0.1:9090/generated/scanpy.external.exporting.spring_project.html

**Contents:**
- scanpy.external.exporting.spring_project
- Contents
- scanpy.external.exporting.spring_project#

Export to a SPRING project directory [Weinreb et al., 2017].

Visualize annotation present in adata. By default, export all gene expression data from adata.raw and categorical and continuous annotations present in adata.obs.

See SPRING or Weinreb et al. [2017] for details.

Annotated data matrix: adata.uns['neighbors'] needs to be present.

Path to directory for exported SPRING files.

Name of a 2-D embedding in adata.obsm

Name of subplot folder to be created at project_dir+"/"+subplot_name

Instead of importing all categorical annotations when None, pass a list of keys for adata.obs.

Specify specific adata.obs keys for continuous coloring.

Name of key for total transcript counts in adata.obs.

When True, existing counts matrices in project_dir are overwritten.

scanpy.external.exporting.cellbrowser

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
spring_project()
```

Example 2 (python):
```python
adata.uns['neighbors']
```

Example 3 (unknown):
```unknown
project_dir+"/"+subplot_name
```

Example 4 (unknown):
```unknown
project_dir
```

Example 5 (unknown):
```unknown
spring_project()
```

---

## scanpy.pp.pca

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.pca.html

**Contents:**
- scanpy.pp.pca
- Contents
- scanpy.pp.pca#

Principal component analysis [Pedregosa et al., 2011].

Computes PCA coordinates, loadings and variance decomposition. Uses the following implementations (and defaults for svd_solver):

ndarray, spmatrix, or sparray

chunked=False, zero_center=True

sklearn PCA ('arpack')

dense: dask-ml PCA[1] ('auto')

sparse or svd_solver='covariance_eigh': custom implementation ('covariance_eigh')

chunked=False, zero_center=False

sklearn TruncatedSVD ('randomized')

dask-ml TruncatedSVD[2] ('tsqr')

chunked=True (zero_center ignored)

sklearn IncrementalPCA ('auto')

dask-ml IncrementalPCA[3] ('auto')

Consider svd_solver='covariance_eigh' to reduce memory usage (see dask/dask-ml#985).

This implementation can not handle sparse chunks, try manually densifying them.

This implementation densifies sparse chunks and therefore has increased memory usage.

The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

Number of principal components to compute. Defaults to 50, or 1 - minimum dimension size of selected representation.

If provided, which element of layers to use for PCA.

If True, compute (or approximate) PCA from covariance matrix. If False, performa a truncated SVD instead of PCA. Our default PCA algorithms (see svd_solver) support implicit zero-centering, and therefore efficiently operating on sparse data.

If True, compute (or approximate) PCA from covariance matrix. If False, performa a truncated SVD instead of PCA.

Our default PCA algorithms (see svd_solver) support implicit zero-centering, and therefore efficiently operating on sparse data.

SVD solver to use. See table above to see which solver class is used based on chunked and zero_center, as well as the default solver for each class when svd_solver=None. Efficient computation of the principal components of a sparse matrix currently only works with the 'arpack’ or 'covariance_eigh’ solver. NoneChoose automatically based on solver class (see table above). 'arpack'ARPACK wrapper in SciPy (svds()). Not available for dask arrays. 'covariance_eigh'Classic eigendecomposition of the covariance matrix, suited for tall-and-skinny matrices. With dask, array must be CSR or dense and chunked as (N, adata.shape[1]). 'randomized'Randomized algorithm from Halko et al. [2009]. For dask arrays, this will use svd_compressed(). 'auto'Choose automatically depending on the size of the problem: Will use 'full' for small shapes and 'randomized' for large shapes. 'tsqr'“tall-and-skinny QR” algorithm from Benson et al. [2013]. Only available for dense dask arrays. Changed in version 1.9.3: Default value changed from 'arpack' to None. Changed in version 1.4.5: Default value changed from 'auto' to 'arpack'.

SVD solver to use. See table above to see which solver class is used based on chunked and zero_center, as well as the default solver for each class when svd_solver=None.

Efficient computation of the principal components of a sparse matrix currently only works with the 'arpack’ or 'covariance_eigh’ solver.

Choose automatically based on solver class (see table above).

ARPACK wrapper in SciPy (svds()). Not available for dask arrays.

Classic eigendecomposition of the covariance matrix, suited for tall-and-skinny matrices. With dask, array must be CSR or dense and chunked as (N, adata.shape[1]).

Randomized algorithm from Halko et al. [2009]. For dask arrays, this will use svd_compressed().

Choose automatically depending on the size of the problem: Will use 'full' for small shapes and 'randomized' for large shapes.

“tall-and-skinny QR” algorithm from Benson et al. [2013]. Only available for dense dask arrays.

Changed in version 1.9.3: Default value changed from 'arpack' to None.

Changed in version 1.4.5: Default value changed from 'auto' to 'arpack'.

If True, perform an incremental PCA on segments of chunk_size. Automatically zero centers and ignores settings of zero_center, random_seed and svd_solver. If False, perform a full PCA/truncated SVD (see svd_solver and zero_center). See table above for which solver class is used.

Number of observations to include in each chunk. Required if chunked=True was passed.

Change to use different initial states for the optimization.

Only relevant when not passing an AnnData: see “Returns”.

To run only on a certain set of genes given by a boolean array or a string referring to an array in var. By default, uses .var['highly_variable'] if available, else everything.

Whether to use highly variable genes only, stored in .var['highly_variable']. By default uses them if they have been determined beforehand. Deprecated since version 1.10.0: Use mask_var instead

Whether to use highly variable genes only, stored in .var['highly_variable']. By default uses them if they have been determined beforehand.

Deprecated since version 1.10.0: Use mask_var instead

Layer of adata to use as expression values.

Numpy data type string to which to convert the result.

If not specified, the embedding is stored as obsm['X_pca'], the loadings as varm['PCs'], and the the parameters in uns['pca']. If specified, the embedding is stored as obsm[key_added], the loadings as varm[key_added], and the the parameters in uns[key_added].

If an AnnData is passed, determines whether a copy is returned. Is ignored otherwise.

AnnData | ndarray | csr_matrix | csc_matrix | None

If data is array-like and return_info=False was passed, this function returns the PCA representation of data as an array of the same type as the input array. Otherwise, it returns None if copy=False, else an updated AnnData object. Sets the following fields: .obsm['X_pca' | key_added]csr_matrix | csc_matrix | ndarray (shape (adata.n_obs, n_comps))PCA representation of data. .varm['PCs' | key_added]ndarray (shape (adata.n_vars, n_comps))The principal components containing the loadings. .uns['pca' | key_added]['variance_ratio']ndarray (shape (n_comps,))Ratio of explained variance. .uns['pca' | key_added]['variance']ndarray (shape (n_comps,))Explained variance, equivalent to the eigenvalues of the covariance matrix.

If data is array-like and return_info=False was passed, this function returns the PCA representation of data as an array of the same type as the input array.

Otherwise, it returns None if copy=False, else an updated AnnData object. Sets the following fields:

PCA representation of data.

The principal components containing the loadings.

Ratio of explained variance.

Explained variance, equivalent to the eigenvalues of the covariance matrix.

scanpy.pp.normalize_total

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
dask.array.Array
```

Example 2 (unknown):
```unknown
chunked=False
```

Example 3 (unknown):
```unknown
zero_center=True
```

Example 4 (unknown):
```unknown
svd_solver='covariance_eigh'
```

Example 5 (unknown):
```unknown
'covariance_eigh'
```

Example 6 (unknown):
```unknown
chunked=False
```

Example 7 (unknown):
```unknown
zero_center=False
```

Example 8 (unknown):
```unknown
TruncatedSVD
```

Example 9 (unknown):
```unknown
'randomized'
```

Example 10 (unknown):
```unknown
TruncatedSVD
```

Example 11 (unknown):
```unknown
chunked=True
```

Example 12 (unknown):
```unknown
zero_center
```

Example 13 (unknown):
```unknown
IncrementalPCA
```

Example 14 (unknown):
```unknown
IncrementalPCA
```

Example 15 (unknown):
```unknown
svd_solver='covariance_eigh'
```

Example 16 (unknown):
```unknown
'randomized'
```

Example 17 (unknown):
```unknown
'randomized'
```

Example 18 (unknown):
```unknown
'randomized'
```

Example 19 (unknown):
```unknown
'covariance_eigh'
```

Example 20 (unknown):
```unknown
'randomized'
```

Example 21 (unknown):
```unknown
'covariance_eigh'
```

Example 22 (unknown):
```unknown
zero_center
```

Example 23 (unknown):
```unknown
svd_solver=None
```

Example 24 (unknown):
```unknown
'covariance_eigh
```

Example 25 (unknown):
```unknown
'covariance_eigh'
```

Example 26 (python):
```python
(N, adata.shape[1])
```

Example 27 (unknown):
```unknown
'randomized'
```

Example 28 (unknown):
```unknown
svd_compressed()
```

Example 29 (unknown):
```unknown
'randomized'
```

Example 30 (unknown):
```unknown
zero_center
```

Example 31 (unknown):
```unknown
random_seed
```

Example 32 (unknown):
```unknown
zero_center
```

Example 33 (unknown):
```unknown
chunked=True
```

Example 34 (unknown):
```unknown
RandomState
```

Example 35 (unknown):
```unknown
.var['highly_variable']
```

Example 36 (unknown):
```unknown
.var['highly_variable']
```

Example 37 (unknown):
```unknown
_SupportsDType
```

Example 38 (unknown):
```unknown
[key_added]
```

Example 39 (unknown):
```unknown
[key_added]
```

Example 40 (unknown):
```unknown
[key_added]
```

Example 41 (unknown):
```unknown
return_info=False
```

Example 42 (unknown):
```unknown
.obsm['X_pca' | key_added]
```

Example 43 (python):
```python
(adata.n_obs, n_comps)
```

Example 44 (unknown):
```unknown
.varm['PCs' | key_added]
```

Example 45 (python):
```python
(adata.n_vars, n_comps)
```

Example 46 (unknown):
```unknown
.uns['pca' | key_added]['variance_ratio']
```

Example 47 (unknown):
```unknown
.uns['pca' | key_added]['variance']
```

---

## scanpy.get.obs_df

**URL:** http://127.0.0.1:9090/generated/scanpy.get.obs_df.html

**Contents:**
- scanpy.get.obs_df
- Contents
- scanpy.get.obs_df#

Return values for observations in adata.

AnnData object to get values from.

Keys from either .var_names, .var[gene_symbols], or .obs.columns.

Tuples of (key from obsm, column index of obsm[key]).

Layer of adata to use as expression values.

Column of adata.var to search for keys in.

Whether to get expression values from adata.raw.

A dataframe with adata.obs_names as index, and values specified by keys and obsm_keys.

Getting value for plotting:

Calculating mean expression for marker genes by cluster:

Get object from AnnData: get

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
.var[gene_symbols]
```

Example 2 (unknown):
```unknown
.obs.columns
```

Example 3 (python):
```python
(key from obsm, column index of obsm[key])
```

Example 4 (python):
```python
adata.obs_names
```

Example 5 (python):
```python
>>> import scanpy as sc
>>> pbmc = sc.datasets.pbmc68k_reduced()
>>> plotdf = sc.get.obs_df(
...     pbmc, keys=["CD8B", "n_genes"], obsm_keys=[("X_umap", 0), ("X_umap", 1)]
... )
>>> plotdf.columns
Index(['CD8B', 'n_genes', 'X_umap-0', 'X_umap-1'], dtype='object')
>>> plotdf.plot.scatter("X_umap-0", "X_umap-1", c="CD8B")
<Axes: xlabel='X_umap-0', ylabel='X_umap-1'>
```

Example 6 (python):
```python
>>> pbmc = sc.datasets.pbmc68k_reduced()
>>> marker_genes = ["CD79A", "MS4A1", "CD8A", "CD8B", "LYZ"]
>>> genedf = sc.get.obs_df(pbmc, keys=["louvain", *marker_genes])
>>> grouped = genedf.groupby("louvain", observed=True)
>>> mean, var = grouped.mean(), grouped.var()
```

---

## scanpy.read_csv

**URL:** http://127.0.0.1:9090/generated/scanpy.read_csv.html

**Contents:**
- scanpy.read_csv
- Contents
- scanpy.read_csv#

Same as read_text() but with default delimiter ','.

Delimiter that separates data within text file. If None, will split at arbitrary number of white spaces, which is different from enforcing splitting at single white space ' '.

Assume the first column stores row names.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
read_text()
```

---

## scanpy.datasets.visium_sge

**URL:** http://127.0.0.1:9090/generated/scanpy.datasets.visium_sge.html

**Contents:**
- scanpy.datasets.visium_sge
- Contents
- scanpy.datasets.visium_sge#

Processed Visium Spatial Gene Expression data from 10x Genomics’ database.

Deprecated since version 1.11.0: Use squidpy.datasets.visium() instead.

The database can be browsed online to find the sample_id you want.

The ID of the data sample in 10x’s spatial database.

Download and include the high-resolution tissue image (tiff) in adata.uns["spatial"][sample_id]["metadata"]["source_image_path"].

Annotated data matrix.

scanpy.datasets.toggleswitch

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
visium_sge()
```

Example 2 (unknown):
```unknown
squidpy.datasets.visium()
```

Example 3 (unknown):
```unknown
'V1_Breast_Cancer_Block_A_Section_1'
```

Example 4 (unknown):
```unknown
'V1_Breast_Cancer_Block_A_Section_2'
```

Example 5 (unknown):
```unknown
'V1_Human_Heart'
```

Example 6 (unknown):
```unknown
'V1_Human_Lymph_Node'
```

Example 7 (unknown):
```unknown
'V1_Mouse_Kidney'
```

Example 8 (unknown):
```unknown
'V1_Adult_Mouse_Brain'
```

Example 9 (unknown):
```unknown
'V1_Mouse_Brain_Sagittal_Posterior'
```

Example 10 (unknown):
```unknown
'V1_Mouse_Brain_Sagittal_Posterior_Section_2'
```

Example 11 (unknown):
```unknown
'V1_Mouse_Brain_Sagittal_Anterior'
```

Example 12 (unknown):
```unknown
'V1_Mouse_Brain_Sagittal_Anterior_Section_2'
```

Example 13 (unknown):
```unknown
'V1_Human_Brain_Section_1'
```

Example 14 (unknown):
```unknown
'V1_Human_Brain_Section_2'
```

Example 15 (unknown):
```unknown
'V1_Adult_Mouse_Brain_Coronal_Section_1'
```

Example 16 (unknown):
```unknown
'V1_Adult_Mouse_Brain_Coronal_Section_2'
```

Example 17 (unknown):
```unknown
'Targeted_Visium_Human_Cerebellum_Neuroscience'
```

Example 18 (unknown):
```unknown
'Parent_Visium_Human_Cerebellum'
```

Example 19 (unknown):
```unknown
'Targeted_Visium_Human_SpinalCord_Neuroscience'
```

Example 20 (unknown):
```unknown
'Parent_Visium_Human_SpinalCord'
```

Example 21 (unknown):
```unknown
'Targeted_Visium_Human_Glioblastoma_Pan_Cancer'
```

Example 22 (unknown):
```unknown
'Parent_Visium_Human_Glioblastoma'
```

Example 23 (unknown):
```unknown
'Targeted_Visium_Human_BreastCancer_Immunology'
```

Example 24 (unknown):
```unknown
'Parent_Visium_Human_BreastCancer'
```

Example 25 (unknown):
```unknown
'Targeted_Visium_Human_OvarianCancer_Pan_Cancer'
```

Example 26 (unknown):
```unknown
'Targeted_Visium_Human_OvarianCancer_Immunology'
```

Example 27 (unknown):
```unknown
'Parent_Visium_Human_OvarianCancer'
```

Example 28 (unknown):
```unknown
'Targeted_Visium_Human_ColorectalCancer_GeneSignature'
```

Example 29 (unknown):
```unknown
'Parent_Visium_Human_ColorectalCancer'
```

Example 30 (unknown):
```unknown
'V1_Breast_Cancer_Block_A_Section_1'
```

Example 31 (python):
```python
adata.uns["spatial"][sample_id]["metadata"]["source_image_path"]
```

Example 32 (python):
```python
>>> import scanpy as sc
>>> sc.datasets.visium_sge(sample_id="V1_Breast_Cancer_Block_A_Section_1")
AnnData object with n_obs × n_vars = 3798 × 36601
    obs: 'in_tissue', 'array_row', 'array_col'
    var: 'gene_ids', 'feature_types', 'genome'
    uns: 'spatial'
    obsm: 'spatial'
```

Example 33 (unknown):
```unknown
visium_sge()
```

---

## scanpy.tl.leiden

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.leiden.html

**Contents:**
- scanpy.tl.leiden
- Contents
- scanpy.tl.leiden#

Cluster cells into subgroups [Traag et al., 2019].

Cluster cells using the Leiden algorithm [Traag et al., 2019], an improved version of the Louvain algorithm [Blondel et al., 2008]. It was proposed for single-cell analysis by Levine et al. [2015].

This requires having run neighbors() or bbknn() first.

The annotated data matrix.

A parameter value controlling the coarseness of the clustering. Higher values lead to more clusters. Set to None if overriding partition_type to one that doesn’t accept a resolution_parameter.

Change the initialization of the optimization.

Restrict the clustering to the categories within the key for sample annotation, tuple needs to contain (obs_key, list_of_categories).

adata.obs key under which to add the cluster labels.

Sparse adjacency matrix of the graph, defaults to neighbors connectivities.

Whether to treat the graph as directed or undirected.

If True, edge weights from the graph are used in the computation (placing more emphasis on stronger edges).

How many iterations of the Leiden clustering algorithm to perform. Positive values above 2 define the total number of iterations to perform, -1 has the algorithm run until it reaches its optimal clustering. 2 is faster and the default for underlying packages.

Type of partition to use. Defaults to RBConfigurationVertexPartition. For the available options, consult the documentation for find_partition().

Use neighbors connectivities as adjacency. If not specified, leiden looks at .obsp[‘connectivities’] for connectivities (default storage place for pp.neighbors). If specified, leiden looks at .obsp[.uns[neighbors_key][‘connectivities_key’]] for connectivities.

Use .obsp[obsp] as adjacency. You can’t specify both obsp and neighbors_key at the same time.

Whether to copy adata or modify it inplace.

Which package’s implementation to use.

Any further arguments to pass to find_partition() (which in turn passes arguments to the partition_type) or igraph.Graph.community_leiden() from igraph.

Returns None if copy=False, else returns an AnnData object. Sets the following fields: adata.obs['leiden' | key_added]pandas.Series (dtype category)Array of dim (number of samples) that stores the subgroup id ('0', '1', …) for each cell. adata.uns['leiden' | key_added]['params']dictA dict with the values for the parameters resolution, random_state, and n_iterations.

Returns None if copy=False, else returns an AnnData object. Sets the following fields:

Array of dim (number of samples) that stores the subgroup id ('0', '1', …) for each cell.

A dict with the values for the parameters resolution, random_state, and n_iterations.

scanpy.tl.embedding_density

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
neighbors()
```

Example 2 (unknown):
```unknown
partition_type
```

Example 3 (unknown):
```unknown
resolution_parameter
```

Example 4 (unknown):
```unknown
RandomState
```

Example 5 (unknown):
```unknown
(obs_key, list_of_categories)
```

Example 6 (unknown):
```unknown
MutableVertexPartition
```

Example 7 (unknown):
```unknown
RBConfigurationVertexPartition
```

Example 8 (unknown):
```unknown
find_partition()
```

Example 9 (unknown):
```unknown
neighbors_key
```

Example 10 (unknown):
```unknown
'leidenalg'
```

Example 11 (unknown):
```unknown
'leidenalg'
```

Example 12 (unknown):
```unknown
find_partition()
```

Example 13 (unknown):
```unknown
partition_type
```

Example 14 (unknown):
```unknown
igraph.Graph.community_leiden()
```

Example 15 (python):
```python
adata.obs['leiden' | key_added]
```

Example 16 (unknown):
```unknown
pandas.Series
```

Example 17 (python):
```python
adata.uns['leiden' | key_added]['params']
```

Example 18 (unknown):
```unknown
random_state
```

Example 19 (unknown):
```unknown
n_iterations
```

---

## scanpy.settings.cachedir

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.cachedir.html

**Contents:**
- scanpy.settings.cachedir
- Contents
- scanpy.settings.cachedir#

Directory for cache files (default './cache/').

scanpy.settings.cache_compression

scanpy.settings.categories_to_ignore

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.cachedir
```

Example 2 (unknown):
```unknown
settings.cachedir
```

---

## scanpy.pl.dendrogram

**URL:** http://127.0.0.1:9090/generated/scanpy.pl.dendrogram.html

**Contents:**
- scanpy.pl.dendrogram
- Contents
- scanpy.pl.dendrogram#

Plot a dendrogram of the categories defined in groupby.

Annotated data matrix.

Categorical data column used to create the dendrogram

Key under with the dendrogram information was stored. By default the dendrogram information is stored under .uns[f'dendrogram_{groupby}'].

Origin of the tree. Will grow into the opposite direction.

Don’t draw labels. Used e.g. by scanpy.pl.matrixplot() to annotate matrix columns/rows.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {'.pdf', '.png', '.svg'}.

A matplotlib axes object. Only works if plotting a single component.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
dendrogram()
```

Example 2 (unknown):
```unknown
dendrogram()
```

Example 3 (unknown):
```unknown
.uns[f'dendrogram_{groupby}']
```

Example 4 (unknown):
```unknown
scanpy.pl.matrixplot()
```

Example 5 (python):
```python
matplotlib.axes.Axes
```

Example 6 (python):
```python
import scanpy as sc
adata = sc.datasets.pbmc68k_reduced()
sc.tl.dendrogram(adata, 'bulk_labels')
sc.pl.dendrogram(adata, 'bulk_labels')
```

Example 7 (unknown):
```unknown
dendrogram()
```

---

## scanpy.Verbosity.warning

**URL:** http://127.0.0.1:9090/generated/scanpy.Verbosity.warning.html

**Contents:**
- scanpy.Verbosity.warning
- Contents
- scanpy.Verbosity.warning#

scanpy.Verbosity.error

scanpy.Verbosity.info

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Verbosity.warning
```

Example 2 (unknown):
```unknown
Verbosity.warning
```

---

## scanpy.read_mtx

**URL:** http://127.0.0.1:9090/generated/scanpy.read_mtx.html

**Contents:**
- scanpy.read_mtx
- Contents
- scanpy.read_mtx#

By Scanpy development team

© Copyright 2025, scverse.

---

## scanpy.pp.log1p

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.log1p.html

**Contents:**
- scanpy.pp.log1p
- Contents
- scanpy.pp.log1p#

Logarithmize the data matrix.

Computes \(X = \log(X + 1)\), where \(log\) denotes the natural logarithm unless a different base is given.

The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

Base of the logarithm. Natural logarithm is used by default.

If an AnnData is passed, determines whether a copy is returned.

Process the data matrix in chunks, which will save memory. Applies only to AnnData.

n_obs of the chunks to process the data in.

Entry of layers to transform.

Entry of obsm to transform.

AnnData | ndarray | csr_matrix | csc_matrix | None

Returns or updates data, depending on copy.

scanpy.pp.highly_variable_genes

By Scanpy development team

© Copyright 2025, scverse.

---

## scanpy.tl.ingest

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.ingest.html

**Contents:**
- scanpy.tl.ingest
- Contents
- scanpy.tl.ingest#

Map labels and embeddings from reference data to new data.

Integrating data using ingest and BBKNN

Integrates embeddings and annotations of an adata with a reference dataset adata_ref through projecting on a PCA (or alternate model) that has been fitted on the reference data. The function uses a knn classifier for mapping labels and the UMAP package [McInnes et al., 2018] for mapping the embeddings.

We refer to this asymmetric dataset integration as ingesting annotations from reference data to new data. This is different from learning a joint representation that integrates both datasets in an unbiased way, as CCA (e.g. in Seurat) or a conditional VAE (e.g. in scVI) would do.

You need to run neighbors() on adata_ref before passing it.

The annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes. This is the dataset without labels and embeddings.

The annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes. Variables (n_vars and var_names) of adata_ref should be the same as in adata. This is the dataset with labels and embeddings which need to be mapped to adata.

Labels’ keys in adata_ref.obs which need to be mapped to adata.obs (inferred for observation of adata).

Embeddings in adata_ref which need to be mapped to adata. The only supported values are ‘umap’ and ‘pca’.

The method to map labels in adata_ref.obs to adata.obs. The only supported value is ‘knn’.

If not specified, ingest looks at adata_ref.uns[‘neighbors’] for neighbors settings and adata_ref.obsp[‘distances’] for distances (default storage places for pp.neighbors). If specified, ingest looks at adata_ref.uns[neighbors_key] for neighbors settings and adata_ref.obsp[adata_ref.uns[neighbors_key][‘distances_key’]] for distances.

Only works if return_joint=False. Add labels and embeddings to the passed adata (if True) or return a copy of adata with mapped embeddings and labels.

Returns None if copy=False, else returns an AnnData object. Sets the following fields: adata.obs[obs]pandas.Series (dtype category)Mapped labels. adata.obsm['X_umap' | 'X_pca']numpy.ndarray (dtype float)Mapped embeddings. 'X_umap' if embedding_method is 'umap', 'X_pca' if embedding_method is 'pca'.

Returns None if copy=False, else returns an AnnData object. Sets the following fields:

Mapped embeddings. 'X_umap' if embedding_method is 'umap', 'X_pca' if embedding_method is 'pca'.

scanpy.tl.rank_genes_groups

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
neighbors()
```

Example 2 (python):
```python
adata_ref.obs
```

Example 3 (unknown):
```unknown
('umap', 'pca')
```

Example 4 (python):
```python
adata_ref.obs
```

Example 5 (unknown):
```unknown
return_joint=False
```

Example 6 (python):
```python
adata.obs[obs]
```

Example 7 (unknown):
```unknown
pandas.Series
```

Example 8 (python):
```python
adata.obsm['X_umap' | 'X_pca']
```

Example 9 (unknown):
```unknown
numpy.ndarray
```

Example 10 (unknown):
```unknown
embedding_method
```

Example 11 (unknown):
```unknown
embedding_method
```

Example 12 (python):
```python
>>> import scanpy as sc
>>> sc.pp.neighbors(adata_ref)
>>> sc.tl.umap(adata_ref)
>>> sc.tl.ingest(adata, adata_ref, obs="cell_type")
```

---

## scanpy.pp.filter_genes_dispersion

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.filter_genes_dispersion.html

**Contents:**
- scanpy.pp.filter_genes_dispersion
- Contents
- scanpy.pp.filter_genes_dispersion#

Extract highly variable genes [Satija et al., 2015, Zheng et al., 2017].

Deprecated since version 1.3.6: Use highly_variable_genes() instead. The new function is equivalent to the present function, except that

the new function always expects logarithmized data

subset=False in the new function, it suffices to merely annotate the genes, tools like pp.pca will detect the annotation

you can now call: sc.pl.highly_variable_genes(adata)

copy is replaced by inplace

If trying out parameters, pass the data matrix instead of AnnData.

Depending on flavor, this reproduces the R-implementations of Seurat [Satija et al., 2015] and Cell Ranger [Zheng et al., 2017].

The normalized dispersion is obtained by scaling with the mean and standard deviation of the dispersions for genes falling into a given bin for mean expression of genes. This means that for each bin of mean expression, highly variable genes are selected.

Use flavor='cell_ranger' with care and in the same way as in recipe_zheng17().

The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

Choose the flavor for computing normalized dispersion. If choosing ‘seurat’, this expects non-logarithmized data – the logarithm of mean and dispersion is taken internally when log is at its default value True. For ‘cell_ranger’, this is usually called for logarithmized data – in this case you should set log to False. In their default workflows, Seurat passes the cutoffs whereas Cell Ranger passes n_top_genes.

If n_top_genes unequals None, these cutoffs for the means and the normalized dispersions are ignored.

Number of bins for binning the mean gene expression. Normalization is done with respect to each bin. If just a single gene falls into a bin, the normalized dispersion is artificially set to 1. You’ll be informed about this if you set settings.verbosity = 4.

Number of highly-variable genes to keep.

Use the logarithm of the mean to variance ratio.

Keep highly-variable genes only (if True) else write a bool array for h ighly-variable genes while keeping all genes

If an AnnData is passed, determines whether a copy is returned.

AnnData | recarray | None

If an AnnData adata is passed, returns or updates adata depending on copy. It filters the adata and adds the annotations meansadata.varMeans per gene. Logarithmized when log is True. dispersionsadata.varDispersions per gene. Logarithmized when log is True. dispersions_normadata.varNormalized dispersions per gene. Logarithmized when log is True. If a data matrix X is passed, the annotation is returned as np.recarray with the same information stored in fields: gene_subset, means, dispersions, dispersion_norm.

If an AnnData adata is passed, returns or updates adata depending on copy. It filters the adata and adds the annotations

Means per gene. Logarithmized when log is True.

Dispersions per gene. Logarithmized when log is True.

Normalized dispersions per gene. Logarithmized when log is True.

If a data matrix X is passed, the annotation is returned as np.recarray with the same information stored in fields: gene_subset, means, dispersions, dispersion_norm.

scanpy.pp.normalize_per_cell

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
filter_genes_dispersion()
```

Example 2 (unknown):
```unknown
highly_variable_genes()
```

Example 3 (unknown):
```unknown
subset=False
```

Example 4 (python):
```python
sc.pl.highly_variable_genes(adata)
```

Example 5 (unknown):
```unknown
flavor='cell_ranger'
```

Example 6 (unknown):
```unknown
recipe_zheng17()
```

Example 7 (unknown):
```unknown
'cell_ranger'
```

Example 8 (unknown):
```unknown
n_top_genes
```

Example 9 (unknown):
```unknown
n_top_genes
```

Example 10 (unknown):
```unknown
settings.verbosity = 4
```

Example 11 (python):
```python
np.recarray
```

Example 12 (unknown):
```unknown
gene_subset
```

Example 13 (unknown):
```unknown
dispersions
```

Example 14 (unknown):
```unknown
dispersion_norm
```

Example 15 (unknown):
```unknown
filter_genes_dispersion()
```

---

## scanpy.pl.heatmap

**URL:** http://127.0.0.1:9090/generated/scanpy.pl.heatmap.html

**Contents:**
- scanpy.pl.heatmap
- Contents
- scanpy.pl.heatmap#

Heatmap of the expression values of genes.

If groupby is given, the heatmap is ordered by the respective group. For example, a list of marker genes can be plotted, ordered by clustering. If the groupby observation annotation is not categorical the observation annotation is turned into a categorical by binning the data into the number specified in num_categories.

Annotated data matrix.

var_names should be a valid subset of adata.var_names. If var_names is a mapping, then the key is used as label to group the values (see var_group_labels). The mapping values should be sequences of valid adata.var_names. In this case either coloring or ‘brackets’ are used for the grouping of var names depending on the plot. When var_names is a mapping, then the var_group_labels and var_group_positions are set.

The key of the observation grouping to consider.

Use raw attribute of adata if present.

Plot on logarithmic axis.

Only used if groupby observation is not categorical. This value determines the number of groups into which the groupby observation should be subdivided.

Order in which to show the categories. Note: add_dendrogram or add_totals can change the categories order.

Figure size when multi_panel=True. Otherwise the rcParam['figure.figsize] value is used. Format is (width, height)

If True or a valid dendrogram key, a dendrogram based on the hierarchical clustering between the groupby categories is added. The dendrogram information is computed using scanpy.tl.dendrogram(). If tl.dendrogram has not been called previously the function is called with default parameters.

Column name in .var DataFrame that stores gene symbols. By default var_names refer to the index column of the .var DataFrame. Setting this option allows alternative names to be used.

Use this parameter to highlight groups of var_names. This will draw a ‘bracket’ or a color block between the given start and end positions. If the parameter var_group_labels is set, the corresponding labels are added on top/left. E.g. var_group_positions=[(4,10)] will add a bracket between the fourth var_name and the tenth var_name. By giving more positions, more brackets/color blocks are drawn.

Labels for each of the var_group_positions that want to be highlighted.

Label rotation degrees. By default, labels larger than 4 characters are rotated 90 degrees.

Name of the AnnData object layer that wants to be plotted. By default adata.raw.X is plotted. If use_raw=False is set, then adata.X is plotted. If layer is set to a valid layer name, then the layer is plotted. layer takes precedence over use_raw.

Whether or not to standardize that dimension between 0 and 1, meaning for each variable or observation, subtract the minimum and divide each by its maximum.

By default, the x axis contains var_names (e.g. genes) and the y axis the groupby categories (if any). By setting swap_axes then x are the groupby categories and y the var_names.

By default gene labels are shown when there are 50 or less genes. Otherwise the labels are removed.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {'.pdf', '.png', '.svg'}.

A matplotlib axes object. Only works if plotting a single component.

The value representing the lower limit of the color scale. Values smaller than vmin are plotted with the same color as vmin.

The value representing the upper limit of the color scale. Values larger than vmax are plotted with the same color as vmax.

The value representing the center of the color scale. Useful for diverging colormaps.

Custom color normalization object from matplotlib. See Colormap normalization for details.

Are passed to matplotlib.pyplot.imshow().

dict[str, Axes] | None

pl.rank_genes_groups_heatmap, tl.rank_genes_groups

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
num_categories
```

Example 2 (python):
```python
adata.var_names
```

Example 3 (unknown):
```unknown
var_group_labels
```

Example 4 (python):
```python
adata.var_names
```

Example 5 (unknown):
```unknown
var_group_labels
```

Example 6 (unknown):
```unknown
var_group_positions
```

Example 7 (unknown):
```unknown
multi_panel=True
```

Example 8 (unknown):
```unknown
rcParam['figure.figsize]
```

Example 9 (unknown):
```unknown
scanpy.tl.dendrogram()
```

Example 10 (unknown):
```unknown
tl.dendrogram
```

Example 11 (unknown):
```unknown
var_group_labels
```

Example 12 (unknown):
```unknown
var_group_positions=[(4,10)]
```

Example 13 (unknown):
```unknown
var_group_positions
```

Example 14 (unknown):
```unknown
use_raw=False
```

Example 15 (python):
```python
matplotlib.pyplot.imshow()
```

Example 16 (python):
```python
import scanpy as sc
adata = sc.datasets.pbmc68k_reduced()
markers = ['C1QA', 'PSAP', 'CD79A', 'CD79B', 'CST3', 'LYZ']
sc.pl.heatmap(adata, markers, groupby='bulk_labels', swap_axes=True)
```

Example 17 (unknown):
```unknown
pl.rank_genes_groups_heatmap
```

Example 18 (unknown):
```unknown
tl.rank_genes_groups
```

---

## scanpy.queries.gene_coordinates

**URL:** http://127.0.0.1:9090/generated/scanpy.queries.gene_coordinates.html

**Contents:**
- scanpy.queries.gene_coordinates
- Contents
- scanpy.queries.gene_coordinates#

Retrieve gene coordinates for specific organism through BioMart.

Organism to query. Must be an organism in ensembl biomart. “hsapiens”, “mmusculus”, “drerio”, etc.

The gene symbol (e.g. “hgnc_symbol” for human) for which to retrieve coordinates.

The biomart attribute the gene symbol should show up for.

A list of chromosomes to exclude from query.

A valid BioMart host URL. Alternative values include archive urls (like “grch37.ensembl.org”) or regional mirrors (like “useast.ensembl.org”).

Whether pybiomart should use a cache for requests. Will create a .pybiomart.sqlite file in current directory if used.

Dataframe containing gene coordinates for the specified gene symbol.

scanpy.queries.biomart_annotations

scanpy.queries.mitochondrial_genes

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
gene_coordinates()
```

Example 2 (unknown):
```unknown
'external_gene_name'
```

Example 3 (unknown):
```unknown
'www.ensembl.org'
```

Example 4 (unknown):
```unknown
.pybiomart.sqlite
```

Example 5 (python):
```python
>>> import scanpy as sc
>>> sc.queries.gene_coordinates("hsapiens", "MT-TF")
```

Example 6 (unknown):
```unknown
gene_coordinates()
```

---

## scanpy.read

**URL:** http://127.0.0.1:9090/generated/scanpy.read.html

**Contents:**
- scanpy.read
- Contents
- scanpy.read#

Read file and return AnnData object.

To speed up reading, consider passing cache=True, which creates an hdf5 cache file.

If the filename has no file extension, it is interpreted as a key for generating a filename via sc.settings.writedir / (filename + sc.settings.file_format_data). This is the same behavior as in sc.read(filename, ...).

If 'r', load AnnData in backed mode instead of fully loading it into memory (memory mode). If you want to modify backed attributes of the AnnData object, you need to choose 'r+'.

Name of sheet/table in hdf5 or Excel file.

Extension that indicates the file type. If None, uses extension of filename.

Delimiter that separates data within text file. If None, will split at arbitrary number of white spaces, which is different from enforcing splitting at any single white space ' '.

Assume the first column stores row names. This is only necessary if these are not strings: strings in the first column are automatically assumed to be row names.

Retrieve the file from an URL if not present on disk.

If False, read from source, if True, read from fast ‘h5ad’ cache.

See the h5py Filter pipeline. (Default: settings.cache_compression)

Parameters passed to read_loom().

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (python):
```python
sc.settings.writedir / (filename +
sc.settings.file_format_data)
```

Example 2 (python):
```python
sc.read(filename, ...)
```

Example 3 (unknown):
```unknown
settings.cache_compression
```

Example 4 (unknown):
```unknown
read_loom()
```

---

## scanpy.pl.clustermap

**URL:** http://127.0.0.1:9090/generated/scanpy.pl.clustermap.html

**Contents:**
- scanpy.pl.clustermap
- Contents
- scanpy.pl.clustermap#

Hierarchically-clustered heatmap.

Wraps seaborn.clustermap() for AnnData.

Annotated data matrix.

Categorical annotation to plot with a different color map. Currently, only a single key is supported.

Whether to use raw attribute of adata. Defaults to True if .raw is present.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {'.pdf', '.png', '.svg'}.

A matplotlib axes object. Only works if plotting a single component.

Keyword arguments passed to clustermap().

If show is False, a ClusterGrid object (see clustermap()).

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
clustermap()
```

Example 2 (python):
```python
seaborn.clustermap()
```

Example 3 (unknown):
```unknown
clustermap()
```

Example 4 (unknown):
```unknown
ClusterGrid
```

Example 5 (unknown):
```unknown
ClusterGrid
```

Example 6 (unknown):
```unknown
clustermap()
```

Example 7 (python):
```python
import scanpy as sc
adata = sc.datasets.krumsiek11()
sc.pl.clustermap(adata)
```

Example 8 (python):
```python
sc.pl.clustermap(adata, obs_keys='cell_type')
```

Example 9 (unknown):
```unknown
clustermap()
```

---

## scanpy.pp.scale

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.scale.html

**Contents:**
- scanpy.pp.scale
- Contents
- scanpy.pp.scale#

Scale data to unit variance and zero mean.

Variables (genes) that do not display any variation (are constant across all observations) are retained and (for zero_center==True) set to 0 during this operation. In the future, they might be set to NaNs.

The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

If False, omit zero-centering variables, which allows to handle sparse input efficiently.

Clip (truncate) to this value after scaling. If None, do not clip.

Whether this function should be performed inplace. If an AnnData object is passed, this also determines if a copy is returned.

If provided, which element of layers to scale.

If provided, which element of obsm to scale.

Restrict both the derivation of scaling parameters and the scaling itself to a certain set of observations. The mask is specified as a boolean array or a string referring to an array in obs. This will transform data from csc to csr format if issparse(data).

Union[AnnData, TypeVar(_A, bound= csr_matrix | csc_matrix | ndarray | Array), None]

Returns None if copy=False, else returns an updated AnnData object. Sets the following fields: adata.X | adata.layers[layer]numpy.ndarray | scipy.sparse.csr_matrix (dtype float)Scaled count data matrix. adata.var['mean']pandas.Series (dtype float)Means per gene before scaling. adata.var['std']pandas.Series (dtype float)Standard deviations per gene before scaling. adata.var['var']pandas.Series (dtype float)Variances per gene before scaling.

Returns None if copy=False, else returns an updated AnnData object. Sets the following fields:

Scaled count data matrix.

Means per gene before scaling.

Standard deviations per gene before scaling.

Variances per gene before scaling.

scanpy.pp.regress_out

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
issparse(data)
```

Example 2 (python):
```python
adata.layers[layer]
```

Example 3 (unknown):
```unknown
numpy.ndarray
```

Example 4 (unknown):
```unknown
scipy.sparse.csr_matrix
```

Example 5 (python):
```python
adata.var['mean']
```

Example 6 (unknown):
```unknown
pandas.Series
```

Example 7 (python):
```python
adata.var['std']
```

Example 8 (unknown):
```unknown
pandas.Series
```

Example 9 (python):
```python
adata.var['var']
```

Example 10 (unknown):
```unknown
pandas.Series
```

---

## scanpy.pp.regress_out

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.regress_out.html

**Contents:**
- scanpy.pp.regress_out
- Contents
- scanpy.pp.regress_out#

Regress out (mostly) unwanted sources of variation.

Uses simple linear regression. This is inspired by Seurat’s regressOut function in R [Satija et al., 2015]. Note that this function tends to overcorrect in certain circumstances as described in #526.

The annotated data matrix.

Keys for observation annotation on which to regress on.

If provided, which element of layers to regress on.

Number of jobs for parallel computation. None means using scanpy.settings.n_jobs.

Determines whether a copy of adata is returned.

Returns None if copy=False, else returns an updated AnnData object. Sets the following fields: adata.X | adata.layers[layer]numpy.ndarray | scipy.sparse.csr_matrix (dtype float)Corrected count data matrix.

Returns None if copy=False, else returns an updated AnnData object. Sets the following fields:

Corrected count data matrix.

scanpy.pp.normalize_total

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
regress_out()
```

Example 2 (unknown):
```unknown
scanpy.settings.n_jobs
```

Example 3 (python):
```python
adata.layers[layer]
```

Example 4 (unknown):
```unknown
numpy.ndarray
```

Example 5 (unknown):
```unknown
scipy.sparse.csr_matrix
```

Example 6 (unknown):
```unknown
regress_out()
```

---

## scanpy.read_text

**URL:** http://127.0.0.1:9090/generated/scanpy.read_text.html

**Contents:**
- scanpy.read_text
- Contents
- scanpy.read_text#

Read .txt, .tab, .data (text) file.

Same as read_csv() but with default delimiter None.

Data file, filename or stream.

Delimiter that separates data within text file. If None, will split at arbitrary number of white spaces, which is different from enforcing splitting at single white space ' '.

Assume the first column stores row names.

scanpy.read_umi_tools

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
read_text()
```

Example 2 (unknown):
```unknown
read_text()
```

---

## scanpy.experimental.pp.normalize_pearson_residuals_pca

**URL:** http://127.0.0.1:9090/generated/scanpy.experimental.pp.normalize_pearson_residuals_pca.html

**Contents:**
- scanpy.experimental.pp.normalize_pearson_residuals_pca
- Contents
- scanpy.experimental.pp.normalize_pearson_residuals_pca#

Apply analytic Pearson residual normalization and PCA, based on Lause et al. [2021].

The residuals are based on a negative binomial offset model with overdispersion theta shared across genes. By default, residuals are clipped to sqrt(n_obs), overdispersion theta=100 is used, and PCA is run with 50 components.

Operates on the subset of highly variable genes in adata.var['highly_variable'] by default. Expects raw count input.

The annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

The negative binomial overdispersion parameter theta for Pearson residuals. Higher values correspond to less overdispersion (var = mean + mean^2/theta), and theta=np.inf corresponds to a Poisson model.

Determines if and how residuals are clipped: If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior). If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.inf for no clipping.

Determines if and how residuals are clipped:

If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior).

If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.inf for no clipping.

Number of principal components to compute in the PCA step.

Random seed for setting the initial states for the optimization in the PCA step.

Dictionary of further keyword arguments passed on to scanpy.pp.pca().

To run only on a certain set of genes given by a boolean array or a string referring to an array in var. By default, uses .var['highly_variable'] if available, else everything.

Whether to use highly variable genes only, stored in .var['highly_variable']. By default uses them if they have been determined beforehand. Deprecated since version 1.10.0: Use mask_var instead

Whether to use highly variable genes only, stored in .var['highly_variable']. By default uses them if they have been determined beforehand.

Deprecated since version 1.10.0: Use mask_var instead

If True, checks if counts in selected layer are integers as expected by this function, and return a warning if non-integers are found. Otherwise, proceed without checking. Setting this to False can speed up code for large datasets.

If True, update adata with results. Otherwise, return results. See below for details of what is returned.

If inplace=False, returns the Pearson residual-based PCA results (as AnnData object). If inplace=True, updates adata with the following fields: .uns['pearson_residuals_normalization']['pearson_residuals_df']The subset of highly variable genes, normalized by Pearson residuals. .uns['pearson_residuals_normalization']['theta']The used value of the overdisperion parameter theta. .uns['pearson_residuals_normalization']['clip']The used value of the clipping parameter. .obsm['X_pca']PCA representation of data after gene selection (if applicable) and Pearson residual normalization. .varm['PCs']The principal components containing the loadings. When inplace=True and use_highly_variable=True, this will contain empty rows for the genes not selected. .uns['pca']['variance_ratio']Ratio of explained variance. .uns['pca']['variance']Explained variance, equivalent to the eigenvalues of the covariance matrix.

If inplace=False, returns the Pearson residual-based PCA results (as AnnData object). If inplace=True, updates adata with the following fields:

The subset of highly variable genes, normalized by Pearson residuals.

The used value of the overdisperion parameter theta.

The used value of the clipping parameter.

PCA representation of data after gene selection (if applicable) and Pearson residual normalization.

The principal components containing the loadings. When inplace=True and use_highly_variable=True, this will contain empty rows for the genes not selected.

Ratio of explained variance.

Explained variance, equivalent to the eigenvalues of the covariance matrix.

scanpy.experimental.pp.normalize_pearson_residuals

scanpy.experimental.pp.highly_variable_genes

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
normalize_pearson_residuals_pca()
```

Example 2 (unknown):
```unknown
sqrt(n_obs)
```

Example 3 (python):
```python
adata.var['highly_variable']
```

Example 4 (unknown):
```unknown
var = mean + mean^2/theta
```

Example 5 (python):
```python
theta=np.inf
```

Example 6 (unknown):
```unknown
[-sqrt(n_obs), sqrt(n_obs)]
```

Example 7 (python):
```python
clip=np.inf
```

Example 8 (unknown):
```unknown
mappingproxy({})
```

Example 9 (unknown):
```unknown
scanpy.pp.pca()
```

Example 10 (unknown):
```unknown
.var['highly_variable']
```

Example 11 (unknown):
```unknown
.var['highly_variable']
```

Example 12 (unknown):
```unknown
inplace=False
```

Example 13 (unknown):
```unknown
inplace=True
```

Example 14 (unknown):
```unknown
.uns['pearson_residuals_normalization']['pearson_residuals_df']
```

Example 15 (unknown):
```unknown
.uns['pearson_residuals_normalization']['theta']
```

Example 16 (unknown):
```unknown
.uns['pearson_residuals_normalization']['clip']
```

Example 17 (unknown):
```unknown
.obsm['X_pca']
```

Example 18 (unknown):
```unknown
.varm['PCs']
```

Example 19 (unknown):
```unknown
inplace=True
```

Example 20 (unknown):
```unknown
use_highly_variable=True
```

Example 21 (unknown):
```unknown
.uns['pca']['variance_ratio']
```

Example 22 (unknown):
```unknown
.uns['pca']['variance']
```

Example 23 (unknown):
```unknown
normalize_pearson_residuals_pca()
```

---

## scanpy.read_excel

**URL:** http://127.0.0.1:9090/generated/scanpy.read_excel.html

**Contents:**
- scanpy.read_excel
- Contents
- scanpy.read_excel#

Read .xlsx (Excel) file.

Assumes that the first columns stores the row names and the first row the column names.

File name to read from.

Name of sheet in Excel file.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
read_excel()
```

Example 2 (unknown):
```unknown
read_excel()
```

---

## scanpy.tl.umap

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.umap.html

**Contents:**
- scanpy.tl.umap
- Contents
- scanpy.tl.umap#

Embed the neighborhood graph using UMAP [McInnes et al., 2018].

UMAP (Uniform Manifold Approximation and Projection) is a manifold learning technique suitable for visualizing high-dimensional data. Besides tending to be faster than tSNE, it optimizes the embedding such that it best reflects the topology of the data, which we represent throughout Scanpy using a neighborhood graph. tSNE, by contrast, optimizes the distribution of nearest-neighbor distances in the embedding such that these best match the distribution of distances in the high-dimensional space. We use the implementation of umap-learn [McInnes et al., 2018]. For a few comparisons of UMAP with tSNE, see Becht et al. [2018].

Annotated data matrix.

The effective minimum distance between embedded points. Smaller values will result in a more clustered/clumped embedding where nearby points on the manifold are drawn closer together, while larger values will result on a more even dispersal of points. The value should be set relative to the spread value, which determines the scale at which embedded points will be spread out. The default of in the umap-learn package is 0.1.

The effective scale of embedded points. In combination with min_dist this determines how clustered/clumped the embedded points are.

The number of dimensions of the embedding.

The number of iterations (epochs) of the optimization. Called n_epochs in the original UMAP.

The initial learning rate for the embedding optimization.

Weighting applied to negative samples in low dimensional embedding optimization. Values higher than one will result in greater weight being given to negative samples.

The number of negative edge/1-simplex samples to use per positive edge/1-simplex sample in optimizing the low dimensional embedding.

How to initialize the low dimensional embedding. Called init in the original UMAP. Options are: Any key for adata.obsm. ’paga’: positions from paga(). ’spectral’: use a spectral embedding of the graph. ’random’: assign initial embedding positions at random. A numpy array of initial embedding positions.

How to initialize the low dimensional embedding. Called init in the original UMAP. Options are:

Any key for adata.obsm.

’paga’: positions from paga().

’spectral’: use a spectral embedding of the graph.

’random’: assign initial embedding positions at random.

A numpy array of initial embedding positions.

If int, random_state is the seed used by the random number generator; If RandomState or Generator, random_state is the random number generator; If None, the random number generator is the RandomState instance used by np.random.

More specific parameters controlling the embedding. If None these values are set automatically as determined by min_dist and spread.

More specific parameters controlling the embedding. If None these values are set automatically as determined by min_dist and spread.

Chosen implementation. 'umap'Umap’s simplical set embedding. 'rapids'GPU accelerated implementation. Deprecated since version 1.10.0: Use rapids_singlecell.tl.umap() instead.

Chosen implementation.

Umap’s simplical set embedding.

GPU accelerated implementation.

Deprecated since version 1.10.0: Use rapids_singlecell.tl.umap() instead.

If not specified, the embedding is stored as obsm['X_umap'] and the the parameters in uns['umap']. If specified, the embedding is stored as obsm[key_added] and the the parameters in uns[key_added].

Umap looks in uns[neighbors_key] for neighbors settings and obsp[.uns[neighbors_key]['connectivities_key']] for connectivities.

Return a copy instead of writing to adata.

Returns None if copy=False, else returns an AnnData object. Sets the following fields: adata.obsm['X_umap' | key_added]numpy.ndarray (dtype float)UMAP coordinates of data. adata.uns['umap' | key_added]dictUMAP parameters.

Returns None if copy=False, else returns an AnnData object. Sets the following fields:

UMAP coordinates of data.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
RandomState
```

Example 2 (unknown):
```unknown
random_state
```

Example 3 (unknown):
```unknown
RandomState
```

Example 4 (unknown):
```unknown
random_state
```

Example 5 (unknown):
```unknown
RandomState
```

Example 6 (unknown):
```unknown
rapids_singlecell.tl.umap()
```

Example 7 (unknown):
```unknown
[key_added]
```

Example 8 (unknown):
```unknown
[key_added]
```

Example 9 (unknown):
```unknown
'neighbors'
```

Example 10 (unknown):
```unknown
[neighbors_key]
```

Example 11 (unknown):
```unknown
[.uns[neighbors_key]['connectivities_key']]
```

Example 12 (python):
```python
adata.obsm['X_umap' | key_added]
```

Example 13 (unknown):
```unknown
numpy.ndarray
```

Example 14 (python):
```python
adata.uns['umap' | key_added]
```

---

## scanpy.external.pp.scanorama_integrate

**URL:** http://127.0.0.1:9090/generated/scanpy.external.pp.scanorama_integrate.html

**Contents:**
- scanpy.external.pp.scanorama_integrate
- Contents
- scanpy.external.pp.scanorama_integrate#

Use Scanorama [Hie et al., 2019] to integrate different experiments.

Scanorama [Hie et al., 2019] is an algorithm for integrating single-cell data from multiple experiments stored in an AnnData object. This function should be run after performing PCA but before computing the neighbor graph, as illustrated in the example below.

This uses the implementation of scanorama [Hie et al., 2019].

The annotated data matrix.

The name of the column in adata.obs that differentiates among experiments/batches. Cells from the same batch must be contiguously stored in adata.

The name of the field in adata.obsm where the PCA table is stored. Defaults to 'X_pca', which is the default for sc.pp.pca().

The name of the field in adata.obsm where the integrated embeddings will be stored after running this function. Defaults to X_scanorama.

Number of nearest neighbors to use for matching.

Correction smoothing parameter on Gaussian kernel.

Use approximate nearest neighbors with Python annoy; greatly speeds up matching runtime.

Alignment score minimum cutoff.

The batch size used in the alignment vector computation. Useful when integrating very large (>100k samples) datasets. Set to large value that runs within available memory.

Any additional arguments will be passed to scanorama.assemble().

Updates adata with the field adata.obsm[adjusted_basis], containing Scanorama embeddings such that different experiments are integrated.

First, load libraries and example dataset, and preprocess.

We now arbitrarily assign a batch metadata variable to each cell for the sake of example, but during real usage there would already be a column in adata.obs giving the experiment each cell came from.

Finally, run Scanorama. Afterwards, there will be a new table in adata.obsm containing the Scanorama embeddings.

scanpy.external.pp.mnn_correct

scanpy.external.pp.hashsolo

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
scanorama_integrate()
```

Example 2 (python):
```python
sc.pp.pca()
```

Example 3 (unknown):
```unknown
'X_scanorama'
```

Example 4 (unknown):
```unknown
X_scanorama
```

Example 5 (unknown):
```unknown
scanorama.assemble()
```

Example 6 (python):
```python
adata.obsm[adjusted_basis]
```

Example 7 (python):
```python
>>> import scanpy as sc
>>> import scanpy.external as sce
>>> adata = sc.datasets.pbmc3k()
>>> sc.pp.recipe_zheng17(adata)
>>> sc.pp.pca(adata)
```

Example 8 (python):
```python
>>> adata.obs["batch"] = 1350 * ["a"] + 1350 * ["b"]
```

Example 9 (python):
```python
>>> sce.pp.scanorama_integrate(adata, "batch", verbose=1)
Processing datasets a <=> b
>>> "X_scanorama" in adata.obsm
True
```

Example 10 (unknown):
```unknown
scanorama_integrate()
```

---

## scanpy.tl.score_genes

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.score_genes.html

**Contents:**
- scanpy.tl.score_genes
- Contents
- scanpy.tl.score_genes#

Score a set of genes [Satija et al., 2015].

The score is the average expression of a set of genes after subtraction by the average expression of a reference set of genes. The reference set is randomly sampled from the gene_pool for each binned expression value.

This reproduces the approach in Seurat [Satija et al., 2015] and has been implemented for Scanpy by Davide Cittaro.

The annotated data matrix.

The list of gene names used for score calculation.

Allow the algorithm to use the control genes as reference. Will be changed to False in scanpy 2.0.

Number of reference genes to be sampled from each bin. If len(gene_list) is not too low, you can set ctrl_size=len(gene_list).

Genes for sampling the reference set. Default is all genes.

Number of expression level bins for sampling.

Name of the field to be added in .obs.

The random seed for sampling.

Copy adata or modify it inplace.

Whether to use raw attribute of adata. Defaults to True if .raw is present. Changed in version 1.4.5: Default value changed from False to None.

Whether to use raw attribute of adata. Defaults to True if .raw is present.

Changed in version 1.4.5: Default value changed from False to None.

Key from adata.layers whose value will be used to perform tests on.

Returns None if copy=False, else returns an AnnData object. Sets the following field: adata.obs[score_name]numpy.ndarray (dtype float)Scores of each cell.

Returns None if copy=False, else returns an AnnData object. Sets the following field:

scanpy.tl.marker_gene_overlap

scanpy.tl.score_genes_cell_cycle

By Scanpy development team

© Copyright 2025, scverse.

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

## scanpy.read_loom

**URL:** http://127.0.0.1:9090/generated/scanpy.read_loom.html

**Contents:**
- scanpy.read_loom
- Contents
- scanpy.read_loom#

Read .loom-formatted hdf5 file.

This reads the whole file into memory.

Beware that you have to explicitly state when you want to read the file as sparse data.

Whether to read the data matrix as sparse.

Whether to collapse all obs/var fields that only store one unique value into .uns['loom-.'].

Loompy key with which the data matrix X is initialized.

Loompy key where the observation/cell names are stored.

Loompy keys which will be constructed into observation matrices

Loompy key where the variable/gene names are stored.

Loompy keys which will be constructed into variable matrices

Arguments to loompy.connect

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
read_loom()
```

Example 2 (unknown):
```unknown
.uns['loom-.']
```

Example 3 (unknown):
```unknown
mappingproxy({})
```

Example 4 (unknown):
```unknown
mappingproxy({})
```

Example 5 (unknown):
```unknown
pbmc = anndata.io.read_loom(
    "pbmc.loom",
    sparse=True,
    X_name="lognorm",
    obs_names="cell_names",
    var_names="gene_names",
    obsm_mapping={
        "X_umap": ["umap_1", "umap_2"]
    }
)
```

Example 6 (unknown):
```unknown
read_loom()
```

---

## scanpy.Verbosity.error

**URL:** http://127.0.0.1:9090/generated/scanpy.Verbosity.error.html

**Contents:**
- scanpy.Verbosity.error
- Contents
- scanpy.Verbosity.error#

scanpy.Verbosity.level

scanpy.Verbosity.warning

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Verbosity.error
```

Example 2 (unknown):
```unknown
Verbosity.error
```

---

## scanpy.external.pp.magic

**URL:** http://127.0.0.1:9090/generated/scanpy.external.pp.magic.html

**Contents:**
- scanpy.external.pp.magic
- Contents
- scanpy.external.pp.magic#

Markov Affinity-based Graph Imputation of Cells (MAGIC) API [van Dijk et al., 2018].

MAGIC is an algorithm for denoising and transcript recover of single cells applied to single-cell sequencing data. MAGIC builds a graph from the data and uses diffusion to smooth out noise and recover the data manifold.

The algorithm implemented here has changed primarily in two ways compared to the algorithm described in van Dijk et al. [2018]. Firstly, we use the adaptive kernel described in Moon et al. [2019] for improved stability. Secondly, data diffusion is applied in the PCA space, rather than the data space, for speed and memory improvements.

More information and bug reports here. For help, visit <https://krishnaswamylab.org/get-help>.

An anndata file with .raw attribute representing raw counts.

Denoised genes to return. The default 'all_genes'/None may require a large amount of memory if the input data is sparse. Another possibility is 'pca_only'.

number of nearest neighbors on which to build kernel.

sets decay rate of kernel tails. If None, alpha decaying kernel is not used.

maximum number of nearest neighbors with nonzero connection. If None, will be set to 3 * knn.

power to which the diffusion operator is powered. This sets the level of diffusion. If ‘auto’, t is selected according to the Procrustes disparity of the diffused data.

Number of principal components to use for calculating neighborhoods. For extremely large datasets, using n_pca < 20 allows neighborhoods to be calculated in roughly log(n_samples) time. If None, no PCA is performed.

Which solver to use. “exact” uses the implementation described in van Dijk et al. [2018]. “approximate” uses a faster implementation that performs imputation in the PCA space and then projects back to the gene space. Note, the “approximate” solver may return negative values.

recommended values: ‘euclidean’, ‘cosine’, ‘precomputed’ Any metric from scipy.spatial.distance can be used distance metric for building kNN graph. If ‘precomputed’, data should be an n_samples x n_samples distance or affinity matrix.

Random seed. Defaults to the global numpy random number generator.

Number of threads to use in training. All cores are used by default.

If True or an integer >= 2, print status messages. If None, sc.settings.verbosity is used.

If true, a copy of anndata is returned. If None, copy is True if genes is not 'all_genes' or 'pca_only'. copy may only be False if genes is 'all_genes' or 'pca_only', as the resultant data will otherwise have different column names from the input data.

Additional arguments to magic.MAGIC.

If copy is True, AnnData object is returned. If subset_genes is not all_genes, PCA on MAGIC values of cells are stored in adata.obsm['X_magic'] and adata.X is not modified. The raw counts are stored in .raw attribute of AnnData object.

If copy is True, AnnData object is returned.

If subset_genes is not all_genes, PCA on MAGIC values of cells are stored in adata.obsm['X_magic'] and adata.X is not modified.

The raw counts are stored in .raw attribute of AnnData object.

scanpy.external.pp.dca

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
'all_genes'
```

Example 2 (unknown):
```unknown
'all_genes'
```

Example 3 (unknown):
```unknown
'approximate'
```

Example 4 (unknown):
```unknown
'euclidean'
```

Example 5 (unknown):
```unknown
scipy.spatial.distance
```

Example 6 (unknown):
```unknown
RandomState
```

Example 7 (python):
```python
sc.settings.verbosity
```

Example 8 (unknown):
```unknown
'all_genes'
```

Example 9 (unknown):
```unknown
'all_genes'
```

Example 10 (unknown):
```unknown
magic.MAGIC
```

Example 11 (unknown):
```unknown
subset_genes
```

Example 12 (python):
```python
adata.obsm['X_magic']
```

Example 13 (python):
```python
>>> import scanpy as sc
>>> import scanpy.external as sce
>>> adata = sc.datasets.paul15()
>>> sc.pp.normalize_per_cell(adata)
>>> sc.pp.sqrt(adata)  # or sc.pp.log1p(adata)
>>> adata_magic = sce.pp.magic(adata, name_list=["Mpo", "Klf1", "Ifitm1"], knn=5)
>>> adata_magic.shape
(2730, 3)
>>> sce.pp.magic(adata, name_list="pca_only", knn=5)
>>> adata.obsm["X_magic"].shape
(2730, 100)
>>> sce.pp.magic(adata, name_list="all_genes", knn=5)
>>> adata.X.shape
(2730, 3451)
```

---

## scanpy.Neighbors.distances_dpt

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.distances_dpt.html

**Contents:**
- scanpy.Neighbors.distances_dpt
- Contents
- scanpy.Neighbors.distances_dpt#

This is yields [Haghverdi et al., 2016], Eq. 15 from the supplement with the extensions of [Wolf et al., 2019], supplement on random-walk based distance measures.

scanpy.Neighbors.distances

scanpy.Neighbors.eigen_basis

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Neighbors.distances_dpt
```

Example 2 (unknown):
```unknown
Neighbors.distances_dpt
```

---

## scanpy.tl.diffmap

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.diffmap.html

**Contents:**
- scanpy.tl.diffmap
- Contents
- scanpy.tl.diffmap#

Diffusion Maps [Coifman et al., 2005, Haghverdi et al., 2015, Wolf et al., 2018].

Diffusion maps [Coifman et al., 2005] have been proposed for visualizing single-cell data by Haghverdi et al. [2015]. This tool uses the adapted Gaussian kernel suggested by Haghverdi et al. [2016] with the implementation of Wolf et al. [2018].

The width (“sigma”) of the connectivity kernel is implicitly determined by the number of neighbors used to compute the single-cell graph in neighbors(). To reproduce the original implementation using a Gaussian kernel, use method=='gauss' in neighbors(). To use an exponential kernel, use the default method=='umap'. Differences between these options shouldn’t usually be dramatic.

Annotated data matrix.

The number of dimensions of the representation.

If not specified, diffmap looks in .uns[‘neighbors’] for neighbors settings and .obsp[‘connectivities’] and .obsp[‘distances’] for connectivities and distances, respectively (default storage places for pp.neighbors). If specified, diffmap looks in .uns[neighbors_key] for neighbors settings and .obsp[.uns[neighbors_key][‘connectivities_key’]] and .obsp[.uns[neighbors_key][‘distances_key’]] for connectivities and distances, respectively.

Return a copy instead of writing to adata.

Returns None if copy=False, else returns an AnnData object. Sets the following fields: adata.obsm['X_diffmap']numpy.ndarray (dtype float)Diffusion map representation of data, which is the right eigen basis of the transition matrix with eigenvectors as columns. adata.uns['diffmap_evals']numpy.ndarray (dtype float)Array of size (number of eigen vectors). Eigenvalues of transition matrix.

Returns None if copy=False, else returns an AnnData object. Sets the following fields:

Diffusion map representation of data, which is the right eigen basis of the transition matrix with eigenvectors as columns.

Array of size (number of eigen vectors). Eigenvalues of transition matrix.

The 0-th column in adata.obsm["X_diffmap"] is the steady-state solution, which is non-informative in diffusion maps. Therefore, the first diffusion component is at index 1, e.g. adata.obsm["X_diffmap"][:,1]

scanpy.tl.embedding_density

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
neighbors()
```

Example 2 (unknown):
```unknown
method=='gauss'
```

Example 3 (unknown):
```unknown
neighbors()
```

Example 4 (unknown):
```unknown
method=='umap'
```

Example 5 (unknown):
```unknown
RandomState
```

Example 6 (python):
```python
adata.obsm['X_diffmap']
```

Example 7 (unknown):
```unknown
numpy.ndarray
```

Example 8 (python):
```python
adata.uns['diffmap_evals']
```

Example 9 (unknown):
```unknown
numpy.ndarray
```

Example 10 (python):
```python
adata.obsm["X_diffmap"]
```

Example 11 (python):
```python
adata.obsm["X_diffmap"][:,1]
```

---

## scanpy.experimental.pp.highly_variable_genes

**URL:** http://127.0.0.1:9090/generated/scanpy.experimental.pp.highly_variable_genes.html

**Contents:**
- scanpy.experimental.pp.highly_variable_genes
- Contents
- scanpy.experimental.pp.highly_variable_genes#

Select highly variable genes using analytic Pearson residuals [Lause et al., 2021].

In Lause et al. [2021], Pearson residuals of a negative binomial offset model are computed (with overdispersion theta shared across genes). By default, overdispersion theta=100 is used and residuals are clipped to sqrt(n_obs). Finally, genes are ranked by residual variance.

Expects raw count input.

The annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

The negative binomial overdispersion parameter theta for Pearson residuals. Higher values correspond to less overdispersion (var = mean + mean^2/theta), and theta=np.inf corresponds to a Poisson model.

Determines if and how residuals are clipped: If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior). If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.inf for no clipping.

Determines if and how residuals are clipped:

If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior).

If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.inf for no clipping.

Number of highly-variable genes to keep. Mandatory if flavor='seurat_v3' or flavor='pearson_residuals'.

If specified, highly-variable genes are selected within each batch separately and merged. This simple process avoids the selection of batch-specific genes and acts as a lightweight batch correction method. Genes are first sorted by how many batches they are a HVG. If flavor='pearson_residuals', ties are broken by the median rank (across batches) based on within-batch residual variance.

If flavor='pearson_residuals', this dertermines how many genes are processed at once while computing the residual variance. Choosing a smaller value will reduce the required memory.

Choose the flavor for identifying highly variable genes. In this experimental version, only ‘pearson_residuals’ is functional.

If True, checks if counts in selected layer are integers as expected by this function, and return a warning if non-integers are found. Otherwise, proceed without checking. Setting this to False can speed up code for large datasets.

Layer to use as input instead of X. If None, X is used.

If True, subset the data to highly-variable genes after finding them. Otherwise merely indicate highly variable genes in adata.var (see below).

If True, update adata with results. Otherwise, return results. See below for details of what is returned.

If inplace=True, adata.var is updated with the following fields. Otherwise, returns the same fields as DataFrame. highly_variableboolboolean indicator of highly-variable genes. meansfloatmeans per gene. variancesfloatvariance per gene. residual_variancesfloatFor flavor='pearson_residuals', residual variance per gene. Averaged in the case of multiple batches. highly_variable_rankfloatFor flavor='pearson_residuals', rank of the gene according to residual. variance, median rank in the case of multiple batches. highly_variable_nbatchesintIf batch_key given, denotes in how many batches genes are detected as HVG. highly_variable_intersectionboolIf batch_key given, denotes the genes that are highly variable in all batches.

If inplace=True, adata.var is updated with the following fields. Otherwise, returns the same fields as DataFrame.

boolean indicator of highly-variable genes.

For flavor='pearson_residuals', residual variance per gene. Averaged in the case of multiple batches.

For flavor='pearson_residuals', rank of the gene according to residual. variance, median rank in the case of multiple batches.

If batch_key given, denotes in how many batches genes are detected as HVG.

If batch_key given, denotes the genes that are highly variable in all batches.

Experimental version of sc.pp.highly_variable_genes()

scanpy.experimental.pp.normalize_pearson_residuals_pca

scanpy.experimental.pp.recipe_pearson_residuals

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
highly_variable_genes()
```

Example 2 (unknown):
```unknown
sqrt(n_obs)
```

Example 3 (unknown):
```unknown
var = mean + mean^2/theta
```

Example 4 (python):
```python
theta=np.inf
```

Example 5 (unknown):
```unknown
[-sqrt(n_obs), sqrt(n_obs)]
```

Example 6 (python):
```python
clip=np.inf
```

Example 7 (unknown):
```unknown
flavor='seurat_v3'
```

Example 8 (unknown):
```unknown
flavor='pearson_residuals'
```

Example 9 (unknown):
```unknown
flavor='pearson_residuals'
```

Example 10 (unknown):
```unknown
flavor='pearson_residuals'
```

Example 11 (unknown):
```unknown
'pearson_residuals'
```

Example 12 (unknown):
```unknown
'pearson_residuals'
```

Example 13 (unknown):
```unknown
inplace=True
```

Example 14 (unknown):
```unknown
flavor='pearson_residuals'
```

Example 15 (unknown):
```unknown
flavor='pearson_residuals'
```

Example 16 (python):
```python
sc.pp.highly_variable_genes()
```

Example 17 (unknown):
```unknown
highly_variable_genes()
```

---

## scanpy.tl.sim

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.sim.html

**Contents:**
- scanpy.tl.sim
- Contents
- scanpy.tl.sim#

Simulate dynamic gene expression data [Wittmann et al., 2009] [Wolf et al., 2018].

Sample from a stochastic differential equation model built from literature-curated boolean gene regulatory networks, as suggested by Wittmann et al. [2009]. The Scanpy implementation can be found in Wolf et al. [2018].

Model file in ‘sim_models’ directory.

Read default params from file.

Number of time steps per realization of time series.

Only write realizations that contain new branches.

Number of realizations.

Observatory/Measurement noise.

Interval for saving state of system.

Seed for generation of random numbers.

Path to directory for writing output files.

Annotated data matrix.

scanpy.tl.score_genes_cell_cycle

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
'krumsiek11'
```

Example 2 (unknown):
```unknown
'toggleswitch'
```

---

## scanpy.datasets.pbmc3k

**URL:** http://127.0.0.1:9090/generated/scanpy.datasets.pbmc3k.html

**Contents:**
- scanpy.datasets.pbmc3k
- Contents
- scanpy.datasets.pbmc3k#

3k PBMCs from 10x Genomics.

The data consists in 3k PBMCs from a Healthy Donor and is freely available from 10x Genomics (file from this webpage).

The exact same data is also used in Seurat’s basic clustering tutorial.

This downloads 5.9 MB of data upon the first call of the function and stores it in datasetdir/pbmc3k_raw.h5ad.

The following code was run to produce the file.

Annotated data matrix.

scanpy.datasets.moignard15

scanpy.datasets.pbmc3k_processed

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
/pbmc3k_raw.h5ad
```

Example 2 (python):
```python
adata = sc.read_10x_mtx(
    # the directory with the `.mtx` file
    './data/filtered_gene_bc_matrices/hg19/',
    # use gene symbols for the variable names (variables-axis index)
    var_names='gene_symbols',
    # write a cache file for faster subsequent reading
    cache=True,
)

adata.var_names_make_unique()  # this is unnecessary if using 'gene_ids'
adata.write('write/pbmc3k_raw.h5ad', compression='gzip')
```

Example 3 (python):
```python
>>> import scanpy as sc
>>> sc.datasets.pbmc3k()
AnnData object with n_obs × n_vars = 2700 × 32738
    var: 'gene_ids'
```

---

## scanpy.datasets.ebi_expression_atlas

**URL:** http://127.0.0.1:9090/generated/scanpy.datasets.ebi_expression_atlas.html

**Contents:**
- scanpy.datasets.ebi_expression_atlas
- Contents
- scanpy.datasets.ebi_expression_atlas#

Load a dataset from the EBI Single Cell Expression Atlas.

The atlas can be browsed online to find the accession you want. Downloaded datasets are saved in the directory specified by datasetdir.

Dataset accession. Like E-GEOD-98816 or E-MTAB-4888. This can be found in the url on the datasets page, for example E-GEOD-98816.

Dataset accession. Like E-GEOD-98816 or E-MTAB-4888. This can be found in the url on the datasets page, for example E-GEOD-98816.

Whether boring labels in .obs should be automatically removed, such as labels with a single or n_obs distinct values.

Annotated data matrix.

scanpy.datasets.blobs

scanpy.datasets.krumsiek11

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
ebi_expression_atlas()
```

Example 2 (unknown):
```unknown
E-GEOD-98816
```

Example 3 (unknown):
```unknown
E-MTAB-4888
```

Example 4 (python):
```python
>>> import scanpy as sc
>>> sc.datasets.ebi_expression_atlas("E-MTAB-4888")
AnnData object with n_obs × n_vars = 2261 × 23899
    obs: 'Sample Characteristic[organism]', 'Sample Characteristic Ontology Term[organism]', ..., 'Factor Value[cell type]', 'Factor Value Ontology Term[cell type]'
```

Example 5 (unknown):
```unknown
ebi_expression_atlas()
```

---

## scanpy.Neighbors.rp_forest

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.rp_forest.html

**Contents:**
- scanpy.Neighbors.rp_forest
- Contents
- scanpy.Neighbors.rp_forest#

scanpy.Neighbors.eigen_values

scanpy.Neighbors.transitions

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Neighbors.rp_forest
```

Example 2 (unknown):
```unknown
Neighbors.rp_forest
```

---

## scanpy.experimental.pp.recipe_pearson_residuals

**URL:** http://127.0.0.1:9090/generated/scanpy.experimental.pp.recipe_pearson_residuals.html

**Contents:**
- scanpy.experimental.pp.recipe_pearson_residuals
- Contents
- scanpy.experimental.pp.recipe_pearson_residuals#

Full pipeline for HVG selection and normalization by analytic Pearson residuals [Lause et al., 2021].

Applies gene selection based on Pearson residuals. On the resulting subset, Pearson residual normalization and PCA are performed.

Expects raw count input.

The annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

The negative binomial overdispersion parameter theta for Pearson residuals. Higher values correspond to less overdispersion (var = mean + mean^2/theta), and theta=np.inf corresponds to a Poisson model.

Determines if and how residuals are clipped: If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior). If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.inf for no clipping.

Determines if and how residuals are clipped:

If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior).

If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.inf for no clipping.

Number of highly-variable genes to keep. Mandatory if flavor='seurat_v3' or flavor='pearson_residuals'.

If specified, highly-variable genes are selected within each batch separately and merged. This simple process avoids the selection of batch-specific genes and acts as a lightweight batch correction method. Genes are first sorted by how many batches they are a HVG. If flavor='pearson_residuals', ties are broken by the median rank (across batches) based on within-batch residual variance.

If flavor='pearson_residuals', this dertermines how many genes are processed at once while computing the residual variance. Choosing a smaller value will reduce the required memory.

Number of principal components to compute in the PCA step.

Random seed for setting the initial states for the optimization in the PCA step.

Dictionary of further keyword arguments passed on to scanpy.pp.pca().

If True, checks if counts in selected layer are integers as expected by this function, and return a warning if non-integers are found. Otherwise, proceed without checking. Setting this to False can speed up code for large datasets.

If True, update adata with results. Otherwise, return results. See below for details of what is returned.

tuple[AnnData, DataFrame] | None

If inplace=False, separately returns the gene selection results (as DataFrame) and Pearson residual-based PCA results (as AnnData). If inplace=True, updates adata with the following fields for gene selection results: .var['highly_variable']boolboolean indicator of highly-variable genes. .var['means']floatmeans per gene. .var['variances']floatvariances per gene. .var['residual_variances']floatPearson residual variance per gene. Averaged in the case of multiple batches. .var['highly_variable_rank']floatRank of the gene according to residual variance, median rank in the case of multiple batches. .var['highly_variable_nbatches']intIf batch_key is given, this denotes in how many batches genes are detected as HVG. .var['highly_variable_intersection']boolIf batch_key is given, this denotes the genes that are highly variable in all batches. The following fields contain Pearson residual-based PCA results and normalization settings: .uns['pearson_residuals_normalization']['pearson_residuals_df']The subset of highly variable genes, normalized by Pearson residuals. .uns['pearson_residuals_normalization']['theta']The used value of the overdisperion parameter theta. .uns['pearson_residuals_normalization']['clip']The used value of the clipping parameter. .obsm['X_pca']PCA representation of data after gene selection and Pearson residual normalization. .varm['PCs']The principal components containing the loadings. When inplace=True this will contain empty rows for the genes not selected during HVG selection. .uns['pca']['variance_ratio']Ratio of explained variance. .uns['pca']['variance']Explained variance, equivalent to the eigenvalues of the covariance matrix.

If inplace=False, separately returns the gene selection results (as DataFrame) and Pearson residual-based PCA results (as AnnData). If inplace=True, updates adata with the following fields for gene selection results:

boolean indicator of highly-variable genes.

Pearson residual variance per gene. Averaged in the case of multiple batches.

Rank of the gene according to residual variance, median rank in the case of multiple batches.

If batch_key is given, this denotes in how many batches genes are detected as HVG.

If batch_key is given, this denotes the genes that are highly variable in all batches.

The following fields contain Pearson residual-based PCA results and normalization settings:

The subset of highly variable genes, normalized by Pearson residuals.

The used value of the overdisperion parameter theta.

The used value of the clipping parameter.

PCA representation of data after gene selection and Pearson residual normalization.

The principal components containing the loadings. When inplace=True this will contain empty rows for the genes not selected during HVG selection.

Ratio of explained variance.

Explained variance, equivalent to the eigenvalues of the covariance matrix.

scanpy.experimental.pp.highly_variable_genes

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
recipe_pearson_residuals()
```

Example 2 (unknown):
```unknown
var = mean + mean^2/theta
```

Example 3 (python):
```python
theta=np.inf
```

Example 4 (unknown):
```unknown
[-sqrt(n_obs), sqrt(n_obs)]
```

Example 5 (python):
```python
clip=np.inf
```

Example 6 (unknown):
```unknown
flavor='seurat_v3'
```

Example 7 (unknown):
```unknown
flavor='pearson_residuals'
```

Example 8 (unknown):
```unknown
flavor='pearson_residuals'
```

Example 9 (unknown):
```unknown
flavor='pearson_residuals'
```

Example 10 (unknown):
```unknown
mappingproxy({})
```

Example 11 (unknown):
```unknown
scanpy.pp.pca()
```

Example 12 (unknown):
```unknown
inplace=False
```

Example 13 (unknown):
```unknown
inplace=True
```

Example 14 (unknown):
```unknown
.var['highly_variable']
```

Example 15 (unknown):
```unknown
.var['means']
```

Example 16 (unknown):
```unknown
.var['variances']
```

Example 17 (unknown):
```unknown
.var['residual_variances']
```

Example 18 (unknown):
```unknown
.var['highly_variable_rank']
```

Example 19 (unknown):
```unknown
.var['highly_variable_nbatches']
```

Example 20 (unknown):
```unknown
.var['highly_variable_intersection']
```

Example 21 (unknown):
```unknown
.uns['pearson_residuals_normalization']['pearson_residuals_df']
```

Example 22 (unknown):
```unknown
.uns['pearson_residuals_normalization']['theta']
```

Example 23 (unknown):
```unknown
.uns['pearson_residuals_normalization']['clip']
```

Example 24 (unknown):
```unknown
.obsm['X_pca']
```

Example 25 (unknown):
```unknown
.varm['PCs']
```

Example 26 (unknown):
```unknown
inplace=True
```

Example 27 (unknown):
```unknown
.uns['pca']['variance_ratio']
```

Example 28 (unknown):
```unknown
.uns['pca']['variance']
```

Example 29 (unknown):
```unknown
recipe_pearson_residuals()
```

---

## scanpy.external.pp.mnn_correct

**URL:** http://127.0.0.1:9090/generated/scanpy.external.pp.mnn_correct.html

**Contents:**
- scanpy.external.pp.mnn_correct
- Contents
- scanpy.external.pp.mnn_correct#

Correct batch effects by matching mutual nearest neighbors [Haghverdi et al., 2018] [Kang, 2018].

This uses the implementation of mnnpy [Kang, 2018].

Depending on do_concatenate, returns matrices or AnnData objects in the original order containing corrected expression values or a concatenated matrix or AnnData object.

Be reminded that it is not advised to use the corrected data matrices for differential expression testing.

More information and bug reports here.

Expression matrices or AnnData objects. Matrices should be shaped like n_obs × n_vars (n_cell × n_gene) and have consistent number of columns. AnnData objects should have same number of variables.

The index (list of str) of vars (genes). Necessary when using only a subset of vars to perform MNN correction, and should be supplied with var_subset. When datas are AnnData objects, var_index is ignored.

The subset of vars (list of str) to be used when performing MNN correction. Typically, a list of highly variable genes (HVGs). When set to None, uses all vars.

The batch_key for concatenate(). Only valid when do_concatenate and supplying AnnData objects.

The index_unique for concatenate(). Only valid when do_concatenate and supplying AnnData objects.

The batch_categories for concatenate(). Only valid when do_concatenate and supplying AnnData objects.

Number of mutual nearest neighbors.

The bandwidth of the Gaussian smoothing kernel used to compute the correction vectors. Default is 1.

Whether cosine normalization should be performed on the input data prior to calculating distances between cells.

Whether cosine normalization should be performed prior to computing corrected expression values.

The number of dimensions to use for summarizing biological substructure within each batch. If None, biological components will not be removed from the correction vectors.

Whether to adjust variance of the correction vectors. Note this step takes most computing time.

Whether to compute the angle between each cell’s correction vector and the biological subspace of the reference batch.

The order in which batches are to be corrected. When set to None, datas are corrected sequentially.

'svd' computes SVD using a non-randomized SVD-via-ID algorithm, while 'rsvd' uses a randomized version. 'irlb' perfores truncated SVD by implicitly restarted Lanczos bidiagonalization (forked from airysen/irlbpy).

Whether to concatenate the corrected matrices or AnnData objects. Default is True.

Whether to save the original expression data in the raw attribute.

The number of jobs. When set to None, automatically uses scanpy.settings.n_jobs.

optional keyword arguments for irlb.

tuple[ndarray | AnnData, list[DataFrame], list[tuple[float | None, int]] | None]

datasndarray | AnnDataCorrected matrix/matrices or AnnData object/objects, depending on the input type and do_concatenate. mnn_listlist[DataFrame]A list containing MNN pairing information as DataFrames in each iteration step. angle_listlist[tuple[float | None, int]] | NoneA list containing angles of each batch.

Corrected matrix/matrices or AnnData object/objects, depending on the input type and do_concatenate.

A list containing MNN pairing information as DataFrames in each iteration step.

A list containing angles of each batch.

scanpy.external.pp.harmony_integrate

scanpy.external.pp.scanorama_integrate

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
mnn_correct()
```

Example 2 (unknown):
```unknown
do_concatenate
```

Example 3 (unknown):
```unknown
concatenate()
```

Example 4 (unknown):
```unknown
do_concatenate
```

Example 5 (unknown):
```unknown
index_unique
```

Example 6 (unknown):
```unknown
concatenate()
```

Example 7 (unknown):
```unknown
do_concatenate
```

Example 8 (unknown):
```unknown
batch_categories
```

Example 9 (unknown):
```unknown
concatenate()
```

Example 10 (unknown):
```unknown
do_concatenate
```

Example 11 (unknown):
```unknown
scanpy.settings.n_jobs
```

Example 12 (unknown):
```unknown
do_concatenate
```

Example 13 (unknown):
```unknown
mnn_correct()
```

---

## scanpy.tl.tsne

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.tsne.html

**Contents:**
- scanpy.tl.tsne
- Contents
- scanpy.tl.tsne#

t-SNE [Amir et al., 2013, Pedregosa et al., 2011, van der Maaten and Hinton, 2008].

t-distributed stochastic neighborhood embedding (tSNE, van der Maaten and Hinton [2008]) was proposed for visualizating single-cell data by Amir et al. [2013]. Here, by default, we use the implementation of scikit-learn [Pedregosa et al., 2011]. You can achieve a huge speedup and better convergence if you install Multicore-tSNE by Ulyanov [2016], which will be automatically detected by Scanpy.

Annotated data matrix.

Use this many PCs. If n_pcs==0 use .X if use_rep is None.

Use the indicated representation. 'X' or any key for .obsm is valid. If None, the representation is chosen automatically: For .n_vars < N_PCS (default: 50), .X is used, otherwise ‘X_pca’ is used. If ‘X_pca’ is not present, it’s computed with default parameters or n_pcs if present.

The perplexity is related to the number of nearest neighbors that is used in other manifold learning algorithms. Larger datasets usually require a larger perplexity. Consider selecting a value between 5 and 50. The choice is not extremely critical since t-SNE is quite insensitive to this parameter.

Distance metric calculate neighbors on.

Controls how tight natural clusters in the original space are in the embedded space and how much space will be between them. For larger values, the space between natural clusters will be larger in the embedded space. Again, the choice of this parameter is not very critical. If the cost function increases during initial optimization, the early exaggeration factor or the learning rate might be too high.

Note that the R-package “Rtsne” uses a default of 200. The learning rate can be a critical parameter. It should be between 100 and 1000. If the cost function increases during initial optimization, the early exaggeration factor or the learning rate might be too high. If the cost function gets stuck in a bad local minimum increasing the learning rate helps sometimes.

Change this to use different intial states for the optimization. If None, the initial state is not reproducible.

Number of jobs for parallel computation. None means using scanpy.settings.n_jobs.

If not specified, the embedding is stored as obsm['X_tsne'] and the the parameters in uns['tsne']. If specified, the embedding is stored as obsm[key_added] and the the parameters in uns[key_added].

Return a copy instead of writing to adata.

Returns None if copy=False, else returns an AnnData object. Sets the following fields: adata.obsm['X_tsne' | key_added]numpy.ndarray (dtype float)tSNE coordinates of data. adata.uns['tsne' | key_added]dicttSNE parameters.

Returns None if copy=False, else returns an AnnData object. Sets the following fields:

tSNE coordinates of data.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
use_rep is None
```

Example 2 (unknown):
```unknown
'euclidean'
```

Example 3 (unknown):
```unknown
RandomState
```

Example 4 (unknown):
```unknown
scanpy.settings.n_jobs
```

Example 5 (unknown):
```unknown
[key_added]
```

Example 6 (unknown):
```unknown
[key_added]
```

Example 7 (python):
```python
adata.obsm['X_tsne' | key_added]
```

Example 8 (unknown):
```unknown
numpy.ndarray
```

Example 9 (python):
```python
adata.uns['tsne' | key_added]
```

---

## scanpy.settings.n_jobs

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.n_jobs.html

**Contents:**
- scanpy.settings.n_jobs
- Contents
- scanpy.settings.n_jobs#

Default number of jobs/ CPUs to use for parallel computing.

Set to -1 in order to use all available cores. Not all algorithms support special behavior for numbers < -1, so make sure to leave this setting as >= -1.

scanpy.settings.max_memory

scanpy.settings.plot_suffix

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.n_jobs
```

Example 2 (unknown):
```unknown
settings.n_jobs
```

---

## scanpy.pp.calculate_qc_metrics

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.calculate_qc_metrics.html

**Contents:**
- scanpy.pp.calculate_qc_metrics
- Contents
- scanpy.pp.calculate_qc_metrics#

Calculate quality control metrics.

Calculates a number of qc metrics for an AnnData object, see section Returns for specifics. Largely based on calculateQCMetrics from scater [McCarthy et al., 2017]. Currently is most efficient on a sparse CSR or dense matrix.

Note that this method can take a while to compile on the first call. That result is then cached to disk to be used later.

Annotated data matrix.

Name of kind of values in X.

The kind of thing the variables are.

Keys for boolean columns of .var which identify variables you could want to control for (e.g. “ERCC” or “mito”).

List of ranks (where genes are ranked by expression) at which the cumulative proportion of expression will be reported as a percentage. This can be used to assess library complexity. Ranks are considered 1-indexed, and if empty or None don’t calculate. E.g. percent_top=[50] finds cumulative proportion to the 50th most expressed gene.

List of ranks (where genes are ranked by expression) at which the cumulative proportion of expression will be reported as a percentage. This can be used to assess library complexity. Ranks are considered 1-indexed, and if empty or None don’t calculate.

E.g. percent_top=[50] finds cumulative proportion to the 50th most expressed gene.

If provided, use adata.layers[layer] for expression values instead of adata.X.

If True, use adata.raw.X for expression values instead of adata.X.

Whether to place calculated metrics in adata’s .obs and .var.

Set to False to skip computing log1p transformed annotations.

tuple[DataFrame, DataFrame] | None

Depending on inplace returns calculated metrics (as DataFrame) or updates adata’s obs and var. Observation level metrics include: total_{var_type}_by_{expr_type}E.g. “total_genes_by_counts”. Number of genes with positive counts in a cell. total_{expr_type}E.g. “total_counts”. Total number of counts for a cell. pct_{expr_type}_in_top_{n}_{var_type} – for n in percent_topE.g. “pct_counts_in_top_50_genes”. Cumulative percentage of counts for 50 most expressed genes in a cell. total_{expr_type}_{qc_var} – for qc_var in qc_varsE.g. “total_counts_mito”. Total number of counts for variables in qc_vars. pct_{expr_type}_{qc_var} – for qc_var in qc_varsE.g. “pct_counts_mito”. Proportion of total counts for a cell which are mitochondrial. Variable level metrics include: total_{expr_type}E.g. “total_counts”. Sum of counts for a gene. n_genes_by_{expr_type}E.g. “n_genes_by_counts”. The number of genes with at least 1 count in a cell. Calculated for all cells. mean_{expr_type}E.g. “mean_counts”. Mean expression over all cells. n_cells_by_{expr_type}E.g. “n_cells_by_counts”. Number of cells this expression is measured in. pct_dropout_by_{expr_type}E.g. “pct_dropout_by_counts”. Percentage of cells this feature does not appear in.

Depending on inplace returns calculated metrics (as DataFrame) or updates adata’s obs and var.

Observation level metrics include:

E.g. “total_genes_by_counts”. Number of genes with positive counts in a cell.

E.g. “total_counts”. Total number of counts for a cell.

E.g. “pct_counts_in_top_50_genes”. Cumulative percentage of counts for 50 most expressed genes in a cell.

E.g. “total_counts_mito”. Total number of counts for variables in qc_vars.

E.g. “pct_counts_mito”. Proportion of total counts for a cell which are mitochondrial.

Variable level metrics include:

E.g. “total_counts”. Sum of counts for a gene.

E.g. “n_genes_by_counts”. The number of genes with at least 1 count in a cell. Calculated for all cells.

E.g. “mean_counts”. Mean expression over all cells.

E.g. “n_cells_by_counts”. Number of cells this expression is measured in.

E.g. “pct_dropout_by_counts”. Percentage of cells this feature does not appear in.

Calculate qc metrics for visualization.

scanpy.pp.filter_cells

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
calculate_qc_metrics()
```

Example 2 (unknown):
```unknown
calculateQCMetrics
```

Example 3 (unknown):
```unknown
(50, 100, 200, 500)
```

Example 4 (unknown):
```unknown
percent_top=[50]
```

Example 5 (python):
```python
adata.layers[layer]
```

Example 6 (python):
```python
adata.raw.X
```

Example 7 (unknown):
```unknown
total_{var_type}_by_{expr_type}
```

Example 8 (unknown):
```unknown
total_{expr_type}
```

Example 9 (unknown):
```unknown
pct_{expr_type}_in_top_{n}_{var_type}
```

Example 10 (unknown):
```unknown
percent_top
```

Example 11 (unknown):
```unknown
total_{expr_type}_{qc_var}
```

Example 12 (unknown):
```unknown
pct_{expr_type}_{qc_var}
```

Example 13 (unknown):
```unknown
total_{expr_type}
```

Example 14 (unknown):
```unknown
n_genes_by_{expr_type}
```

Example 15 (unknown):
```unknown
mean_{expr_type}
```

Example 16 (unknown):
```unknown
n_cells_by_{expr_type}
```

Example 17 (unknown):
```unknown
pct_dropout_by_{expr_type}
```

Example 18 (python):
```python
import scanpy as sc
import seaborn as sns

pbmc = sc.datasets.pbmc3k()
pbmc.var["mito"] = pbmc.var_names.str.startswith("MT-")
sc.pp.calculate_qc_metrics(pbmc, qc_vars=["mito"], inplace=True)
sns.jointplot(
    data=pbmc.obs,
    x="log1p_total_counts",
    y="log1p_n_genes_by_counts",
    kind="hex",
)
```

Example 19 (python):
```python
sns.histplot(pbmc.obs["pct_counts_mito"])
```

Example 20 (unknown):
```unknown
calculate_qc_metrics()
```

---

## scanpy.tl.rank_genes_groups

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.rank_genes_groups.html

**Contents:**
- scanpy.tl.rank_genes_groups
- Contents
- scanpy.tl.rank_genes_groups#

Rank genes for characterizing groups.

Expects logarithmized data.

Annotated data matrix.

The key of the observations grouping to consider.

Select subset of genes to use in statistical tests.

Use raw attribute of adata if present. The default behavior is to use raw if present.

Key from adata.layers whose value will be used to perform tests on.

Subset of groups, e.g. ['g1', 'g2', 'g3'], to which comparison shall be restricted, or 'all' (default), for all groups. Note that if reference='rest' all groups will still be used as the reference, not just those specified in groups.

If 'rest', compare each group to the union of the rest of the group. If a group identifier, compare with respect to this group.

The number of genes that appear in the returned tables. Defaults to all genes.

The default method is 't-test', 't-test_overestim_var' overestimates variance of each group, 'wilcoxon' uses Wilcoxon rank-sum, 'logreg' uses logistic regression. See Ntranos et al. [2019], here and here, for why this is meaningful.

p-value correction method. Used only for 't-test', 't-test_overestim_var', and 'wilcoxon'.

Use tie correction for 'wilcoxon' scores. Used only for 'wilcoxon'.

Rank genes by the absolute value of the score, not by the score. The returned scores are never the absolute values.

Compute the fraction of cells expressing the genes.

The key in adata.uns information is saved to.

Whether to copy adata or modify it inplace.

Are passed to test methods. Currently this affects only parameters that are passed to sklearn.linear_model.LogisticRegression. For instance, you can pass penalty='l1' to try to come up with a minimal set of genes that are good predictors (sparse solution meaning few non-zero fitted coefficients).

Returns None if copy=False, else returns an AnnData object. Sets the following fields: adata.uns['rank_genes_groups' | key_added]['names']structured numpy.ndarray (dtype object)Structured array to be indexed by group id storing the gene names. Ordered according to scores. adata.uns['rank_genes_groups' | key_added]['scores']structured numpy.ndarray (dtype object)Structured array to be indexed by group id storing the z-score underlying the computation of a p-value for each gene for each group. Ordered according to scores. adata.uns['rank_genes_groups' | key_added]['logfoldchanges']structured numpy.ndarray (dtype object)Structured array to be indexed by group id storing the log2 fold change for each gene for each group. Ordered according to scores. Only provided if method is ‘t-test’ like. Note: this is an approximation calculated from mean-log values. adata.uns['rank_genes_groups' | key_added]['pvals']structured numpy.ndarray (dtype float)p-values. adata.uns['rank_genes_groups' | key_added]['pvals_adj']structured numpy.ndarray (dtype float)Corrected p-values. adata.uns['rank_genes_groups' | key_added]['pts']pandas.DataFrame (dtype float)Fraction of cells expressing the genes for each group. adata.uns['rank_genes_groups' | key_added]['pts_rest']pandas.DataFrame (dtype float)Only if reference is set to 'rest'. Fraction of cells from the union of the rest of each group expressing the genes.

Returns None if copy=False, else returns an AnnData object. Sets the following fields:

Structured array to be indexed by group id storing the gene names. Ordered according to scores.

Structured array to be indexed by group id storing the z-score underlying the computation of a p-value for each gene for each group. Ordered according to scores.

Structured array to be indexed by group id storing the log2 fold change for each gene for each group. Ordered according to scores. Only provided if method is ‘t-test’ like. Note: this is an approximation calculated from mean-log values.

Fraction of cells expressing the genes for each group.

Only if reference is set to 'rest'. Fraction of cells from the union of the rest of each group expressing the genes.

There are slight inconsistencies depending on whether sparse or dense data are passed. See here.

scanpy.tl.filter_rank_genes_groups

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
rank_genes_groups()
```

Example 2 (python):
```python
adata.layers
```

Example 3 (unknown):
```unknown
reference='rest'
```

Example 4 (unknown):
```unknown
't-test_overestim_var'
```

Example 5 (unknown):
```unknown
't-test_overestim_var'
```

Example 6 (unknown):
```unknown
'benjamini-hochberg'
```

Example 7 (unknown):
```unknown
'bonferroni'
```

Example 8 (unknown):
```unknown
'benjamini-hochberg'
```

Example 9 (unknown):
```unknown
't-test_overestim_var'
```

Example 10 (unknown):
```unknown
sklearn.linear_model.LogisticRegression
```

Example 11 (unknown):
```unknown
penalty='l1'
```

Example 12 (python):
```python
adata.uns['rank_genes_groups' | key_added]['names']
```

Example 13 (unknown):
```unknown
numpy.ndarray
```

Example 14 (python):
```python
adata.uns['rank_genes_groups' | key_added]['scores']
```

Example 15 (unknown):
```unknown
numpy.ndarray
```

Example 16 (python):
```python
adata.uns['rank_genes_groups' | key_added]['logfoldchanges']
```

Example 17 (unknown):
```unknown
numpy.ndarray
```

Example 18 (python):
```python
adata.uns['rank_genes_groups' | key_added]['pvals']
```

Example 19 (unknown):
```unknown
numpy.ndarray
```

Example 20 (python):
```python
adata.uns['rank_genes_groups' | key_added]['pvals_adj']
```

Example 21 (unknown):
```unknown
numpy.ndarray
```

Example 22 (python):
```python
adata.uns['rank_genes_groups' | key_added]['pts']
```

Example 23 (unknown):
```unknown
pandas.DataFrame
```

Example 24 (python):
```python
adata.uns['rank_genes_groups' | key_added]['pts_rest']
```

Example 25 (unknown):
```unknown
pandas.DataFrame
```

Example 26 (python):
```python
>>> import scanpy as sc
>>> adata = sc.datasets.pbmc68k_reduced()
>>> sc.tl.rank_genes_groups(adata, "bulk_labels", method="wilcoxon")
>>> # to visualize the results
>>> sc.pl.rank_genes_groups(adata)
```

Example 27 (unknown):
```unknown
rank_genes_groups()
```

---

## scanpy.set_figure_params

**URL:** http://127.0.0.1:9090/generated/scanpy.set_figure_params.html

**Contents:**
- scanpy.set_figure_params
- Contents
- scanpy.set_figure_params#

Set resolution/size, styling and format of figures.

Init default values for matplotlib.rcParams suited for Scanpy.

Resolution of rendered figures – this influences the size of figures in notebooks.

Resolution of saved figures. This should typically be higher to achieve publication quality.

Add frames and axes labels to scatter plots.

Plot scatter plots using png backend even when exporting as pdf or svg.

Set the fontsize for several rcParams entries. Ignored if scanpy=False.

Set rcParams['figure.figsize'].

Convenience method for setting the default color map. Ignored if scanpy=False.

This sets the default format for saving figures: file_format_figs.

Sets backgrounds via rcParams['figure.facecolor'] = facecolor and rcParams['axes.facecolor'] = facecolor.

Save figures with transparent background. Sets rcParams['savefig.transparent'].

Only concerns the notebook/IPython environment; see matplotlib_inline.backend_inline.set_matplotlib_formats for details.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
set_figure_params()
```

Example 2 (python):
```python
matplotlib.rcParams
```

Example 3 (unknown):
```unknown
scanpy=False
```

Example 4 (unknown):
```unknown
rcParams['figure.figsize']
```

Example 5 (unknown):
```unknown
scanpy=False
```

Example 6 (unknown):
```unknown
file_format_figs
```

Example 7 (unknown):
```unknown
rcParams['figure.facecolor'] = facecolor
```

Example 8 (unknown):
```unknown
rcParams['axes.facecolor'] = facecolor
```

Example 9 (unknown):
```unknown
rcParams['savefig.transparent']
```

Example 10 (unknown):
```unknown
set_figure_params()
```

---

## scanpy.Verbosity

**URL:** http://127.0.0.1:9090/generated/scanpy.Verbosity.html

**Contents:**
- scanpy.Verbosity
- Contents
- scanpy.Verbosity#

Logging verbosity levels for scanpy.settings.verbosity.

The logging level corresponding to this verbosity level.

Temporarily override verbosity.

scanpy.settings.set_figure_params

scanpy.Verbosity.level

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
scanpy.settings.verbosity
```

---

## scanpy.write

**URL:** http://127.0.0.1:9090/generated/scanpy.write.html

**Contents:**
- scanpy.write
- Contents
- scanpy.write#

Write AnnData objects to file.

If the filename has no file extension, it is interpreted as a key for generating a filename via sc.settings.writedir / (filename + sc.settings.file_format_data). This is the same behavior as in read().

Annotated data matrix.

File extension from wich to infer file format. If None, defaults to sc.settings.file_format_data.

See https://docs.h5py.org/en/latest/high/dataset.html.

See https://docs.h5py.org/en/latest/high/dataset.html.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (python):
```python
sc.settings.writedir / (filename +
sc.settings.file_format_data)
```

Example 2 (python):
```python
sc.settings.file_format_data
```

---

## scanpy.metrics.gearys_c

**URL:** http://127.0.0.1:9090/generated/scanpy.metrics.gearys_c.html

**Contents:**
- scanpy.metrics.gearys_c
- Contents
- scanpy.metrics.gearys_c#

Specifically as used by VISION.

Geary’s C is a measure of autocorrelation for some measure on a graph. This can be to whether measures are correlated between neighboring cells. Lower values indicate greater correlation.

AnnData object containing a graph (see use_graph) or the graph itself. See the examples for more info.

Values to calculate Geary’s C for. If this is two dimensional, should be of shape (n_features, n_cells). Otherwise should be of shape (n_cells,). This matrix can be selected from elements of the anndata object by using key word arguments: layer, obsm, obsp, or use_raw.

Key to use for graph in anndata object. If not provided, default neighbors connectivities will be used instead.

Key for adata.layers to choose vals.

Key for adata.obsm to choose vals.

Key for adata.obsp to choose vals.

Whether to use adata.raw.X for vals.

If vals is two dimensional, returns a 1 dimensional ndarray array. Returns a scalar if vals is 1d.

Calculate Geary’s C for each components of a dimensionality reduction:

It’s equivalent to call the function directly on the underlying arrays:

scanpy.metrics.confusion_matrix

scanpy.metrics.morans_i

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
(n_features, n_cells)
```

Example 2 (python):
```python
adata.layers
```

Example 3 (python):
```python
adata.raw.X
```

Example 4 (python):
```python
import scanpy as sc, numpy as np

pbmc = sc.datasets.pbmc68k_processed()
pc_c = sc.metrics.gearys_c(pbmc, obsm="X_pca")
```

Example 5 (python):
```python
alt = sc.metrics.gearys_c(pbmc.obsp["connectivities"], pbmc.obsm["X_pca"].T)
np.testing.assert_array_equal(pc_c, alt)
```

---

## scanpy.tl.score_genes_cell_cycle

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.score_genes_cell_cycle.html

**Contents:**
- scanpy.tl.score_genes_cell_cycle
- Contents
- scanpy.tl.score_genes_cell_cycle#

Score cell cycle genes [Satija et al., 2015].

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

scanpy.tl.score_genes

By Scanpy development team

© Copyright 2025, scverse.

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

## scanpy.pp.sample

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.sample.html

**Contents:**
- scanpy.pp.sample
- Contents
- scanpy.pp.sample#

Sample observations or variables with or without replacement.

The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

Sample to this fraction of the number of observations or variables. (All of them, even if there are 0s/Falses in p.) This can be larger than 1.0, if replace=True. See axis and replace.

Sample to this number of observations or variables. See axis.

Random seed to change subsampling.

If an AnnData is passed, determines whether a copy is returned.

If True, samples are drawn with replacement.

Sample observations (axis 0) or variables (axis 1).

Drawing probabilities (floats) or mask (bools). Either an axis-sized array, or the name of a column. If p is an array of probabilities, it must sum to 1.

AnnData | None | tuple[ndarray | csr_matrix | csc_matrix | Array, ndarray[tuple[Any, ...], dtype[int64]]]

If isinstance(data, AnnData) and copy=False, this function returns None. Otherwise: data[indices, :] | data[:, indices] (depending on axis)If data is array-like or copy=True, returns the subset. indicesnumpy.ndarrayIf data is array-like, also returns the indices into the original.

If isinstance(data, AnnData) and copy=False, this function returns None. Otherwise:

If data is array-like or copy=True, returns the subset.

If data is array-like, also returns the indices into the original.

scanpy.pp.downsample_counts

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
replace=True
```

Example 2 (unknown):
```unknown
BitGenerator
```

Example 3 (unknown):
```unknown
SeedSequence
```

Example 4 (unknown):
```unknown
isinstance(data, AnnData)
```

Example 5 (unknown):
```unknown
data[indices, :]
```

Example 6 (unknown):
```unknown
data[:, indices]
```

---

## scanpy.pl.scatter

**URL:** http://127.0.0.1:9090/generated/scanpy.pl.scatter.html

**Contents:**
- scanpy.pl.scatter
- Contents
- scanpy.pl.scatter#

Scatter plot along observations or variables axes.

Color the plot using annotations of observations (.obs), variables (.var) or expression of genes (.var_names).

Annotated data matrix.

Keys for annotations of observations/cells or variables/genes, or a hex color specification, e.g., 'ann1', '#fe57a1', or ['ann1', 'ann2'].

Whether to use raw attribute of adata. Defaults to True if .raw is present.

Use the layers attribute of adata if present: specify the layer for x, y and color. If layers is a string, then it is expanded to (layers, layers, layers).

String that denotes a plotting tool that computed coordinates.

For continuous annotations used as color parameter, plot data points with higher values on top of others.

Restrict to a few categories in categorical observation annotation. The default is not to restrict to any groups.

0-indexed dimensions of the embedding to plot as integers. E.g. [(0, 1), (1, 2)]. Unlike components, this argument is used in the same way as colors, e.g. is used to specify a single plot at a time. Will eventually replace the components argument.

For instance, ['1,2', '2,3']. To plot all available components use components='all'.

Projection of plot (default: '2d').

Location of legend, either 'on data', 'right margin', None, or a valid keyword for the loc parameter of Legend.

Numeric size in pt or string describing the size. See set_fontsize().

Legend font weight. A numeric value in range 0-1000 or a string. Defaults to 'bold' if legend_loc == 'on data', otherwise to 'normal'. See set_fontweight().

Line width of the legend font outline in pt. Draws a white outline using the path effect withStroke.

Where to place the colorbar for continous variables. If None, no colorbar is added.

Point size. If None, is automatically computed as 120000 / n_cells. Can be a sequence containing the size for each cell. The order should be the same as in adata.obs.

Color map to use for continous variables. Can be a name or a Colormap instance (e.g. "magma”, "viridis" or mpl.cm.cividis), see get_cmap(). If None, the value of mpl.rcParams["image.cmap"] is used. The default color_map can be set using set_figure_params().

Colors to use for plotting categorical annotation groups. The palette can be a valid ListedColormap name ('Set2', 'tab20', …), a Cycler object, a dict mapping categories to colors, or a sequence of colors. Colors must be valid to matplotlib. (see is_color_like()). If None, mpl.rcParams["axes.prop_cycle"] is used unless the categorical variable already has colors stored in adata.uns["{var}_colors"]. If provided, values of adata.uns["{var}_colors"] will be set.

Color to use for null or masked values. Can be anything matplotlib accepts as a color. Used for all points if color=None.

If there are missing values, whether they get an entry in the legend. Currently only implemented for categorical legends.

Draw a frame around the scatter plot. Defaults to value set in set_figure_params(), defaults to True.

Provide title for panels either as string or list of strings, e.g. ['title1', 'title2', ...].

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {'.pdf', '.png', '.svg'}.

A matplotlib axes object. Only works if plotting a single component.

Axes | list[Axes] | None

If show==False a Axes or a list of it.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
['ann1', 'ann2']
```

Example 2 (unknown):
```unknown
(layers, layers, layers)
```

Example 3 (unknown):
```unknown
'draw_graph_fr'
```

Example 4 (unknown):
```unknown
['1,2', '2,3']
```

Example 5 (unknown):
```unknown
components='all'
```

Example 6 (unknown):
```unknown
'right margin'
```

Example 7 (unknown):
```unknown
'on data export'
```

Example 8 (unknown):
```unknown
'upper right'
```

Example 9 (unknown):
```unknown
'upper left'
```

Example 10 (unknown):
```unknown
'lower left'
```

Example 11 (unknown):
```unknown
'lower right'
```

Example 12 (unknown):
```unknown
'center left'
```

Example 13 (unknown):
```unknown
'center right'
```

Example 14 (unknown):
```unknown
'lower center'
```

Example 15 (unknown):
```unknown
'upper center'
```

Example 16 (unknown):
```unknown
'right margin'
```

Example 17 (unknown):
```unknown
'right margin'
```

Example 18 (unknown):
```unknown
set_fontsize()
```

Example 19 (unknown):
```unknown
legend_loc == 'on data'
```

Example 20 (unknown):
```unknown
set_fontweight()
```

Example 21 (unknown):
```unknown
mpl.cm.cividis
```

Example 22 (unknown):
```unknown
mpl.rcParams["image.cmap"]
```

Example 23 (unknown):
```unknown
set_figure_params()
```

Example 24 (unknown):
```unknown
ListedColormap
```

Example 25 (unknown):
```unknown
ListedColormap
```

Example 26 (unknown):
```unknown
is_color_like()
```

Example 27 (unknown):
```unknown
mpl.rcParams["axes.prop_cycle"]
```

Example 28 (python):
```python
adata.uns["{var}_colors"]
```

Example 29 (python):
```python
adata.uns["{var}_colors"]
```

Example 30 (unknown):
```unknown
set_figure_params()
```

Example 31 (unknown):
```unknown
['title1', 'title2', ...]
```

Example 32 (unknown):
```unknown
show==False
```

---

## scanpy.read_umi_tools

**URL:** http://127.0.0.1:9090/generated/scanpy.read_umi_tools.html

**Contents:**
- scanpy.read_umi_tools
- Contents
- scanpy.read_umi_tools#

Read a gzipped condensed count matrix from umi_tools.

File name to read from.

Get object from AnnData: get

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
read_umi_tools()
```

Example 2 (unknown):
```unknown
read_umi_tools()
```

---

## scanpy.queries.enrich

**URL:** http://127.0.0.1:9090/generated/scanpy.queries.enrich.html

**Contents:**
- scanpy.queries.enrich
- Contents
- scanpy.queries.enrich#

Get enrichment for DE results.

This is a thin convenience wrapper around the very useful gprofiler.

This method dispatches on the first argument, leading to the following two signatures:

Contains list of genes you’d like to search. If container is a dict all enrichment queries are made at once.

AnnData object whose group will be looked for.

The group whose genes should be used for enrichment.

Key in uns to find group under.

Organism to query. Must be an organism in ensembl biomart. “hsapiens”, “mmusculus”, “drerio”, etc.

Keyword arguments to pass to GProfiler.profile, see gprofiler. Some useful options are no_evidences=False which reports gene intersections, sources=['GO:BP'] which limits gene sets to only GO biological processes and all_results=True which returns all results including the non-significant ones.

All other keyword arguments are passed to sc.get.rank_genes_groups_df. E.g. pval_cutoff, log2fc_min.

Dataframe of enrichment results.

Using sc.queries.enrich on a list of genes:

Using sc.queries.enrich on an anndata.AnnData object:

scanpy.queries.mitochondrial_genes

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (python):
```python
enrich(container, ...)
enrich(adata: AnnData, group, key: str, ...)
```

Example 2 (python):
```python
enrich(adata, group, key, ...) = enrich(adata.uns[key]["names"][group], ...)
```

Example 3 (unknown):
```unknown
mappingproxy({})
```

Example 4 (unknown):
```unknown
GProfiler.profile
```

Example 5 (unknown):
```unknown
no_evidences=False
```

Example 6 (unknown):
```unknown
sources=['GO:BP']
```

Example 7 (unknown):
```unknown
all_results=True
```

Example 8 (python):
```python
sc.get.rank_genes_groups_df
```

Example 9 (python):
```python
sc.queries.enrich
```

Example 10 (python):
```python
>>> import scanpy as sc
>>> sc.queries.enrich(["KLF4", "PAX5", "SOX2", "NANOG"], org="hsapiens")
>>> sc.queries.enrich(
...     {"set1": ["KLF4", "PAX5"], "set2": ["SOX2", "NANOG"]}, org="hsapiens"
... )
```

Example 11 (python):
```python
sc.queries.enrich
```

Example 12 (unknown):
```unknown
anndata.AnnData
```

Example 13 (python):
```python
>>> pbmcs = sc.datasets.pbmc68k_reduced()
>>> sc.tl.rank_genes_groups(pbmcs, "bulk_labels")
>>> sc.queries.enrich(pbmcs, "CD34+")
```

---

## scanpy.pp.downsample_counts

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.downsample_counts.html

**Contents:**
- scanpy.pp.downsample_counts
- Contents
- scanpy.pp.downsample_counts#

Downsample counts from count matrix.

If counts_per_cell is specified, each cell will downsampled. If total_counts is specified, expression matrix will be downsampled to contain at most total_counts.

Annotated data matrix.

Target total counts per cell. If a cell has more than ‘counts_per_cell’, it will be downsampled to this number. Resulting counts can be specified on a per cell basis by passing an array.Should be an integer or integer ndarray with same length as number of obs.

Target total counts. If the count matrix has more than total_counts it will be downsampled to have this number.

Random seed for subsampling.

Whether to sample the counts with replacement.

Determines whether a copy of adata is returned.

Returns None if copy=False, else returns an AnnData object. Sets the following fields: adata.Xndarray | csr_matrix | csc_matrix (dtype float)Downsampled counts matrix.

Returns None if copy=False, else returns an AnnData object. Sets the following fields:

Downsampled counts matrix.

scanpy.pp.recipe_zheng17

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
downsample_counts()
```

Example 2 (unknown):
```unknown
counts_per_cell
```

Example 3 (unknown):
```unknown
total_counts
```

Example 4 (unknown):
```unknown
total_counts
```

Example 5 (unknown):
```unknown
total_counts
```

Example 6 (unknown):
```unknown
RandomState
```

Example 7 (unknown):
```unknown
downsample_counts()
```

---

## scanpy.settings.logfile

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.logfile.html

**Contents:**
- scanpy.settings.logfile
- Contents
- scanpy.settings.logfile#

The open file to write logs to.

Set it to a Path or str to open a new one. The default None corresponds to sys.stdout in jupyter notebooks and to sys.stderr otherwise.

For backwards compatibility, setting it to '' behaves like setting it to None.

scanpy.settings.file_format_figs

scanpy.settings.logpath

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.logfile
```

Example 2 (unknown):
```unknown
settings.logfile
```

---

## scanpy.settings.set_figure_params

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.set_figure_params.html

**Contents:**
- scanpy.settings.set_figure_params
- Contents
- scanpy.settings.set_figure_params#

scanpy.settings.writedir

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.set_figure_params()
```

Example 2 (unknown):
```unknown
settings.set_figure_params()
```

---

## scanpy.Neighbors.to_igraph

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.to_igraph.html

**Contents:**
- scanpy.Neighbors.to_igraph
- Contents
- scanpy.Neighbors.to_igraph#

Generate igraph from connectiviies.

scanpy.Neighbors.compute_transitions

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Neighbors.to_igraph()
```

Example 2 (unknown):
```unknown
Neighbors.to_igraph()
```

---

## scanpy.pl.matrixplot

**URL:** http://127.0.0.1:9090/generated/scanpy.pl.matrixplot.html

**Contents:**
- scanpy.pl.matrixplot
- Contents
- scanpy.pl.matrixplot#

Create a heatmap of the mean expression values per group of each var_names.

This function provides a convenient interface to the MatrixPlot class. If you need more flexibility, you should use MatrixPlot directly.

Annotated data matrix.

var_names should be a valid subset of adata.var_names. If var_names is a mapping, then the key is used as label to group the values (see var_group_labels). The mapping values should be sequences of valid adata.var_names. In this case either coloring or ‘brackets’ are used for the grouping of var names depending on the plot. When var_names is a mapping, then the var_group_labels and var_group_positions are set.

The key of the observation grouping to consider.

Use raw attribute of adata if present.

Plot on logarithmic axis.

Only used if groupby observation is not categorical. This value determines the number of groups into which the groupby observation should be subdivided.

Order in which to show the categories. Note: add_dendrogram or add_totals can change the categories order.

Figure size when multi_panel=True. Otherwise the rcParam['figure.figsize] value is used. Format is (width, height)

If True or a valid dendrogram key, a dendrogram based on the hierarchical clustering between the groupby categories is added. The dendrogram information is computed using scanpy.tl.dendrogram(). If tl.dendrogram has not been called previously the function is called with default parameters.

Column name in .var DataFrame that stores gene symbols. By default var_names refer to the index column of the .var DataFrame. Setting this option allows alternative names to be used.

Use this parameter to highlight groups of var_names. This will draw a ‘bracket’ or a color block between the given start and end positions. If the parameter var_group_labels is set, the corresponding labels are added on top/left. E.g. var_group_positions=[(4,10)] will add a bracket between the fourth var_name and the tenth var_name. By giving more positions, more brackets/color blocks are drawn.

Labels for each of the var_group_positions that want to be highlighted.

Label rotation degrees. By default, labels larger than 4 characters are rotated 90 degrees.

Name of the AnnData object layer that wants to be plotted. By default adata.raw.X is plotted. If use_raw=False is set, then adata.X is plotted. If layer is set to a valid layer name, then the layer is plotted. layer takes precedence over use_raw.

Title for the color bar. New line character (n) can be used.

String denoting matplotlib color map.

Whether or not to standardize the given dimension between 0 and 1, meaning for each variable or group, subtract the minimum and divide each by its maximum.

By default, the x axis contains var_names (e.g. genes) and the y axis the groupby categories. By setting swap_axes then x are the groupby categories and y the var_names.

Returns DotPlot object. Useful for fine-tuning the plot. Takes precedence over show=False.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {'.pdf', '.png', '.svg'}.

A matplotlib axes object. Only works if plotting a single component.

The value representing the lower limit of the color scale. Values smaller than vmin are plotted with the same color as vmin.

The value representing the upper limit of the color scale. Values larger than vmax are plotted with the same color as vmax.

The value representing the center of the color scale. Useful for diverging colormaps.

Custom color normalization object from matplotlib. See Colormap normalization for details.

Are passed to matplotlib.pyplot.pcolor().

MatrixPlot | dict[str, Axes] | None

If return_fig is True, returns a MatrixPlot object, else if show is false, return axes dict

The MatrixPlot class can be used to to control several visual parameters not available in this function.

to plot marker genes identified using the rank_genes_groups() function.

Using var_names as dict:

Get Matrix object for fine tuning:

The axes used can be obtained using the get_axes() method

scanpy.pl.stacked_violin

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
matrixplot()
```

Example 2 (python):
```python
adata.var_names
```

Example 3 (unknown):
```unknown
var_group_labels
```

Example 4 (python):
```python
adata.var_names
```

Example 5 (unknown):
```unknown
var_group_labels
```

Example 6 (unknown):
```unknown
var_group_positions
```

Example 7 (unknown):
```unknown
multi_panel=True
```

Example 8 (unknown):
```unknown
rcParam['figure.figsize]
```

Example 9 (unknown):
```unknown
scanpy.tl.dendrogram()
```

Example 10 (unknown):
```unknown
tl.dendrogram
```

Example 11 (unknown):
```unknown
var_group_labels
```

Example 12 (unknown):
```unknown
var_group_positions=[(4,10)]
```

Example 13 (unknown):
```unknown
var_group_positions
```

Example 14 (unknown):
```unknown
use_raw=False
```

Example 15 (unknown):
```unknown
'Mean expression\\nin group'
```

Example 16 (unknown):
```unknown
_AxesSubplot
```

Example 17 (python):
```python
matplotlib.pyplot.pcolor()
```

Example 18 (unknown):
```unknown
rank_genes_groups_matrixplot()
```

Example 19 (unknown):
```unknown
rank_genes_groups()
```

Example 20 (python):
```python
import scanpy as sc
adata = sc.datasets.pbmc68k_reduced()
markers = ['C1QA', 'PSAP', 'CD79A', 'CD79B', 'CST3', 'LYZ']
sc.pl.matrixplot(adata, markers, groupby='bulk_labels', dendrogram=True)
```

Example 21 (python):
```python
markers = {'T-cell': 'CD3D', 'B-cell': 'CD79A', 'myeloid': 'CST3'}
sc.pl.matrixplot(adata, markers, groupby='bulk_labels', dendrogram=True)
```

Example 22 (python):
```python
mp = sc.pl.matrixplot(adata, markers, 'bulk_labels', return_fig=True)
mp.add_totals().style(edge_color='black').show()
```

Example 23 (unknown):
```unknown
axes_dict = mp.get_axes()
```

Example 24 (unknown):
```unknown
matrixplot()
```

---

## scanpy.pl.dotplot

**URL:** http://127.0.0.1:9090/generated/scanpy.pl.dotplot.html

**Contents:**
- scanpy.pl.dotplot
- Contents
- scanpy.pl.dotplot#

Make a dot plot of the expression values of var_names.

For each var_name and each groupby category a dot is plotted. Each dot represents two values: mean expression within each category (visualized by color) and fraction of cells expressing the var_name in the category (visualized by the size of the dot). If groupby is not given, the dotplot assumes that all data belongs to a single category.

A gene is considered expressed if the expression value in the adata (or adata.raw) is above the specified threshold which is zero by default.

An example of dotplot usage is to visualize, for multiple marker genes, the mean value and the percentage of cells expressing the gene across multiple clusters.

This function provides a convenient interface to the DotPlot class. If you need more flexibility, you should use DotPlot directly.

Annotated data matrix.

var_names should be a valid subset of adata.var_names. If var_names is a mapping, then the key is used as label to group the values (see var_group_labels). The mapping values should be sequences of valid adata.var_names. In this case either coloring or ‘brackets’ are used for the grouping of var names depending on the plot. When var_names is a mapping, then the var_group_labels and var_group_positions are set.

The key of the observation grouping to consider.

Use raw attribute of adata if present.

Plot on logarithmic axis.

Only used if groupby observation is not categorical. This value determines the number of groups into which the groupby observation should be subdivided.

Order in which to show the categories. Note: add_dendrogram or add_totals can change the categories order.

Figure size when multi_panel=True. Otherwise the rcParam['figure.figsize] value is used. Format is (width, height)

If True or a valid dendrogram key, a dendrogram based on the hierarchical clustering between the groupby categories is added. The dendrogram information is computed using scanpy.tl.dendrogram(). If tl.dendrogram has not been called previously the function is called with default parameters.

Column name in .var DataFrame that stores gene symbols. By default var_names refer to the index column of the .var DataFrame. Setting this option allows alternative names to be used.

Use this parameter to highlight groups of var_names. This will draw a ‘bracket’ or a color block between the given start and end positions. If the parameter var_group_labels is set, the corresponding labels are added on top/left. E.g. var_group_positions=[(4,10)] will add a bracket between the fourth var_name and the tenth var_name. By giving more positions, more brackets/color blocks are drawn.

Labels for each of the var_group_positions that want to be highlighted.

Label rotation degrees. By default, labels larger than 4 characters are rotated 90 degrees.

Name of the AnnData object layer that wants to be plotted. By default adata.raw.X is plotted. If use_raw=False is set, then adata.X is plotted. If layer is set to a valid layer name, then the layer is plotted. layer takes precedence over use_raw.

Title for the color bar. New line character (n) can be used.

String denoting matplotlib color map.

Whether or not to standardize the given dimension between 0 and 1, meaning for each variable or group, subtract the minimum and divide each by its maximum.

By default, the x axis contains var_names (e.g. genes) and the y axis the groupby categories. By setting swap_axes then x are the groupby categories and y the var_names.

Returns DotPlot object. Useful for fine-tuning the plot. Takes precedence over show=False.

Title for the size legend. New line character (n) can be used.

Expression cutoff that is used for binarizing the gene expression and determining the fraction of cells expressing given genes. A gene is expressed only if the expression value is greater than this threshold.

If True, gene expression is averaged only over the cells expressing the given genes.

If None, the maximum dot size is set to the maximum fraction value found (e.g. 0.6). If given, the value should be a number between 0 and 1. All fractions larger than dot_max are clipped to this value.

If None, the minimum dot size is set to 0. If given, the value should be a number between 0 and 1. All fractions smaller than dot_min are clipped to this value.

All expression levels with dot_min are plotted with this size.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {'.pdf', '.png', '.svg'}.

A matplotlib axes object. Only works if plotting a single component.

The value representing the lower limit of the color scale. Values smaller than vmin are plotted with the same color as vmin.

The value representing the upper limit of the color scale. Values larger than vmax are plotted with the same color as vmax.

The value representing the center of the color scale. Useful for diverging colormaps.

Custom color normalization object from matplotlib. See Colormap normalization for details.

Are passed to matplotlib.pyplot.scatter().

DotPlot | dict | None

If return_fig is True, returns a DotPlot object, else if show is false, return axes dict

The DotPlot class can be used to to control several visual parameters not available in this function.

to plot marker genes identified using the rank_genes_groups() function.

Create a dot plot using the given markers and the PBMC example dataset grouped by the category ‘bulk_labels’.

Using var_names as dict:

Get DotPlot object for fine tuning

The axes used can be obtained using the get_axes() method

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (python):
```python
adata.var_names
```

Example 2 (unknown):
```unknown
var_group_labels
```

Example 3 (python):
```python
adata.var_names
```

Example 4 (unknown):
```unknown
var_group_labels
```

Example 5 (unknown):
```unknown
var_group_positions
```

Example 6 (unknown):
```unknown
multi_panel=True
```

Example 7 (unknown):
```unknown
rcParam['figure.figsize]
```

Example 8 (unknown):
```unknown
scanpy.tl.dendrogram()
```

Example 9 (unknown):
```unknown
tl.dendrogram
```

Example 10 (unknown):
```unknown
var_group_labels
```

Example 11 (unknown):
```unknown
var_group_positions=[(4,10)]
```

Example 12 (unknown):
```unknown
var_group_positions
```

Example 13 (unknown):
```unknown
use_raw=False
```

Example 14 (unknown):
```unknown
'Mean expression\\nin group'
```

Example 15 (unknown):
```unknown
'Fraction of cells\\nin group (%)'
```

Example 16 (unknown):
```unknown
_AxesSubplot
```

Example 17 (python):
```python
matplotlib.pyplot.scatter()
```

Example 18 (unknown):
```unknown
rank_genes_groups_dotplot()
```

Example 19 (unknown):
```unknown
rank_genes_groups()
```

Example 20 (python):
```python
import scanpy as sc
adata = sc.datasets.pbmc68k_reduced()
markers = ['C1QA', 'PSAP', 'CD79A', 'CD79B', 'CST3', 'LYZ']
sc.pl.dotplot(adata, markers, groupby='bulk_labels', dendrogram=True)
```

Example 21 (python):
```python
markers = {'T-cell': 'CD3D', 'B-cell': 'CD79A', 'myeloid': 'CST3'}
sc.pl.dotplot(adata, markers, groupby='bulk_labels', dendrogram=True)
```

Example 22 (python):
```python
dp = sc.pl.dotplot(adata, markers, 'bulk_labels', return_fig=True)
dp.add_totals().style(dot_edge_color='black', dot_edge_lw=0.5).show()
```

Example 23 (python):
```python
axes_dict = dp.get_axes()
print(axes_dict)
```

---

## scanpy.settings

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.html

**Contents:**
- scanpy.settings
- Contents
- scanpy.settings#

Default number of principal components to use.

Automatically save figures in figdir (default False).

Automatically show figures if autosave == False (default True).

Compression for sc.read(..., cache=True) (default 'lzf').

Directory for cache files (default './cache/').

Categories that are omitted in plotting etc.

Directory for example datasets (default './data/').

Directory for saving figures (default './figures/').

File format for saving AnnData objects.

File format for saving figures.

The open file to write logs to.

The file path logfile was set to.

Maximum memory usage in Gigabyte.

Default number of jobs/ CPUs to use for parallel computing.

Global suffix that is appended to figure filenames.

Verbosity level (default Verbosity.warning).

Directory where the function scanpy.write writes to by default.

set_figure_params(**kwargs)

scanpy.set_figure_params

scanpy.settings.N_PCS

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
autosave == False
```

Example 2 (unknown):
```unknown
cache_compression
```

Example 3 (python):
```python
sc.read(..., cache=True)
```

Example 4 (unknown):
```unknown
categories_to_ignore
```

Example 5 (unknown):
```unknown
'./figures/'
```

Example 6 (unknown):
```unknown
file_format_data
```

Example 7 (unknown):
```unknown
file_format_figs
```

Example 8 (unknown):
```unknown
plot_suffix
```

Example 9 (unknown):
```unknown
Verbosity.warning
```

Example 10 (unknown):
```unknown
set_figure_params
```

---

## scanpy.Verbosity.level

**URL:** http://127.0.0.1:9090/generated/scanpy.Verbosity.level.html

**Contents:**
- scanpy.Verbosity.level
- Contents
- scanpy.Verbosity.level#

The logging level corresponding to this verbosity level.

scanpy.Verbosity.error

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Verbosity.level
```

Example 2 (unknown):
```unknown
Verbosity.level
```

---

## scanpy.read_h5ad

**URL:** http://127.0.0.1:9090/generated/scanpy.read_h5ad.html

**Contents:**
- scanpy.read_h5ad
- Contents
- scanpy.read_h5ad#

Read .h5ad-formatted hdf5 file.

File name of data file.

If 'r', load AnnData in backed mode instead of fully loading it into memory (memory mode). If you want to modify backed attributes of the AnnData object, you need to choose 'r+'. Currently, backed only support updates to X. That means any changes to other slots like obs will not be written to disk in backed mode. If you would like save changes made to these slots of a backed AnnData, write them to a new file (see write()). For an example, see Partial reading of large data.

If 'r', load AnnData in backed mode instead of fully loading it into memory (memory mode). If you want to modify backed attributes of the AnnData object, you need to choose 'r+'.

Currently, backed only support updates to X. That means any changes to other slots like obs will not be written to disk in backed mode. If you would like save changes made to these slots of a backed AnnData, write them to a new file (see write()). For an example, see Partial reading of large data.

If an array was saved as dense, passing its name here will read it as a sparse_matrix, by chunk of size chunk_size.

Sparse format class to read elements from as_sparse in as.

Used only when loading sparse dataset that is stored as dense. Loading iterates through chunks of the dataset of this row size until it reads the whole dataset. Higher size means higher memory consumption and higher (to a point) loading speed.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
read_h5ad()
```

Example 2 (python):
```python
<class 'scipy.sparse._csr.csr_matrix'>
```

Example 3 (unknown):
```unknown
read_h5ad()
```

---

## scanpy.read_10x_h5

**URL:** http://127.0.0.1:9090/generated/scanpy.read_10x_h5.html

**Contents:**
- scanpy.read_10x_h5
- Contents
- scanpy.read_10x_h5#

Read 10x-Genomics-formatted hdf5 file.

Path to a 10x hdf5 file.

Filter expression to genes within this genome. For legacy 10x h5 files, this must be provided if the data contains more than one genome.

Only keep ‘Gene Expression’ data and ignore other feature types, e.g. ‘Antibody Capture’, ‘CRISPR Guide Capture’, or ‘Custom’

Retrieve the file from an URL if not present on disk.

Annotated data matrix, where observations/cells are named by their barcode and variables/genes by gene name. Stores the following information: XThe data matrix is stored obs_namesCell names var_namesGene names for a feature barcode matrix, probe names for a probe bc matrix var['gene_ids']Gene IDs var['feature_types']Feature types obs[filtered_barcodes]filtered barcodes if present in the matrix varAny additional metadata present in /matrix/features is read in.

Annotated data matrix, where observations/cells are named by their barcode and variables/genes by gene name. Stores the following information:

The data matrix is stored

Gene names for a feature barcode matrix, probe names for a probe bc matrix

filtered barcodes if present in the matrix

Any additional metadata present in /matrix/features is read in.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
read_10x_h5()
```

Example 2 (unknown):
```unknown
['gene_ids']
```

Example 3 (unknown):
```unknown
['feature_types']
```

Example 4 (unknown):
```unknown
[filtered_barcodes]
```

Example 5 (unknown):
```unknown
read_10x_h5()
```

---

## scanpy.settings.cache_compression

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.cache_compression.html

**Contents:**
- scanpy.settings.cache_compression
- Contents
- scanpy.settings.cache_compression#

Compression for sc.read(..., cache=True) (default 'lzf').

scanpy.settings.autoshow

scanpy.settings.cachedir

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.cache_compression
```

Example 2 (python):
```python
sc.read(..., cache=True)
```

Example 3 (unknown):
```unknown
settings.cache_compression
```

---

## scanpy.logging.print_versions

**URL:** http://127.0.0.1:9090/generated/scanpy.logging.print_versions.html

**Contents:**
- scanpy.logging.print_versions
- Contents
- scanpy.logging.print_versions#

Alias for print_header.

Deprecated since version 1.11.0: Use print_header() instead.

scanpy.logging.print_header

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
print_versions()
```

Example 2 (unknown):
```unknown
print_header
```

Example 3 (unknown):
```unknown
print_header()
```

Example 4 (unknown):
```unknown
SessionInfo
```

Example 5 (unknown):
```unknown
print_versions()
```

---

## scanpy.Neighbors.transitions

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.transitions.html

**Contents:**
- scanpy.Neighbors.transitions
- Contents
- scanpy.Neighbors.transitions#

Transition matrix (sparse matrix).

Is conjugate to the symmetrized transition matrix via:

where self.Z is the diagonal matrix storing the normalization of the underlying kernel matrix.

This has not been tested, in contrast to transitions_sym.

scanpy.Neighbors.rp_forest

scanpy.Neighbors.transitions_sym

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Neighbors.transitions
```

Example 2 (unknown):
```unknown
self.transitions = self.Z * self.transitions_sym / self.Z
```

Example 3 (unknown):
```unknown
transitions_sym
```

Example 4 (unknown):
```unknown
Neighbors.transitions
```

---

## scanpy.datasets.blobs

**URL:** http://127.0.0.1:9090/generated/scanpy.datasets.blobs.html

**Contents:**
- scanpy.datasets.blobs
- Contents
- scanpy.datasets.blobs#

Dimension of feature space.

Number of cluster centers.

Standard deviation of clusters.

Number of observations. By default, this is the same observation number as in scanpy.datasets.krumsiek11().

Determines random number generation for dataset creation.

Annotated data matrix containing a observation annotation ‘blobs’ that indicates cluster identity.

scanpy.datasets.ebi_expression_atlas

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
scanpy.datasets.krumsiek11()
```

Example 2 (unknown):
```unknown
RandomState
```

Example 3 (python):
```python
>>> import scanpy as sc
>>> sc.datasets.blobs()
AnnData object with n_obs × n_vars = 640 × 11
    obs: 'blobs'
```

---

## scanpy.datasets.paul15

**URL:** http://127.0.0.1:9090/generated/scanpy.datasets.paul15.html

**Contents:**
- scanpy.datasets.paul15
- Contents
- scanpy.datasets.paul15#

Development of Myeloid Progenitors [Paul et al., 2015].

Non-logarithmized raw data.

The data has been sent out by Email from the Amit Lab. An R version for loading the data can be found here.

Annotated data matrix.

scanpy.datasets.pbmc68k_reduced

scanpy.datasets.toggleswitch

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (python):
```python
>>> import scanpy as sc
>>> sc.datasets.paul15()
AnnData object with n_obs × n_vars = 2730 × 3451
    obs: 'paul15_clusters'
    uns: 'iroot'
```

---

## scanpy.pp.filter_genes

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.filter_genes.html

**Contents:**
- scanpy.pp.filter_genes
- Contents
- scanpy.pp.filter_genes#

Filter genes based on number of cells or counts.

Keep genes that have at least min_counts counts or are expressed in at least min_cells cells or have at most max_counts counts or are expressed in at most max_cells cells.

Only provide one of the optional parameters min_counts, min_cells, max_counts, max_cells per call.

An annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

Minimum number of counts required for a gene to pass filtering.

Minimum number of cells expressed required for a gene to pass filtering.

Maximum number of counts required for a gene to pass filtering.

Maximum number of cells expressed required for a gene to pass filtering.

Perform computation inplace or return result.

AnnData | tuple[ndarray, ndarray] | None

Depending on inplace, returns the following arrays or directly subsets and annotates the data matrix gene_subsetndarrayBoolean index mask that does filtering. True means that the gene is kept. False means the gene is removed. number_per_genendarrayDepending on what was thresholded (counts or cells), the array stores n_counts or n_cells per gene.

Depending on inplace, returns the following arrays or directly subsets and annotates the data matrix

Boolean index mask that does filtering. True means that the gene is kept. False means the gene is removed.

Depending on what was thresholded (counts or cells), the array stores n_counts or n_cells per gene.

scanpy.pp.filter_cells

scanpy.pp.highly_variable_genes

By Scanpy development team

© Copyright 2025, scverse.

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

## scanpy.pl.violin

**URL:** http://127.0.0.1:9090/generated/scanpy.pl.violin.html

**Contents:**
- scanpy.pl.violin
- Contents
- scanpy.pl.violin#

Wraps seaborn.violinplot() for AnnData.

Annotated data matrix.

Keys for accessing variables of .var_names or fields of .obs.

The key of the observation grouping to consider.

Plot on logarithmic axis.

Whether to use raw attribute of adata. Defaults to True if .raw is present.

Add a stripplot on top of the violin plot. See stripplot().

Add jitter to the stripplot (only when stripplot is True) See stripplot().

Size of the jitter points.

Name of the AnnData object layer that wants to be plotted. By default adata.raw.X is plotted. If use_raw=False is set, then adata.X is plotted. If layer is set to a valid layer name, then the layer is plotted. layer takes precedence over use_raw.

The method used to scale the width of each violin. If ‘width’ (the default), each violin will have the same width. If ‘area’, each violin will have the same area. If ‘count’, a violin’s width corresponds to the number of observations.

Order in which to show the categories.

Display keys in multiple panels also when groupby is not None.

Label of the x axis. Defaults to groupby if rotation is None, otherwise, no label is shown.

Label of the y axis. If None and groupby is None, defaults to 'value'. If None and groubpy is not None, defaults to keys.

Rotation of xtick labels.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {'.pdf', '.png', '.svg'}.

A matplotlib axes object. Only works if plotting a single component.

Are passed to violinplot().

Axes | FacetGrid | None

A Axes object if ax is None else None.

Plot by category. Rotate x-axis labels so that they do not overlap.

Set order of categories to be plotted or select specific categories to be plotted.

For large datasets consider omitting the overlaid scatter plot.

scanpy.pl.stacked_violin

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (python):
```python
seaborn.violinplot()
```

Example 2 (unknown):
```unknown
stripplot()
```

Example 3 (unknown):
```unknown
stripplot()
```

Example 4 (unknown):
```unknown
use_raw=False
```

Example 5 (unknown):
```unknown
groupby is not None
```

Example 6 (unknown):
```unknown
violinplot()
```

Example 7 (python):
```python
import scanpy as sc
adata = sc.datasets.pbmc68k_reduced()
sc.pl.violin(adata, keys='S_score')
```

Example 8 (python):
```python
sc.pl.violin(adata, keys='S_score', groupby='bulk_labels', rotation=90)
```

Example 9 (python):
```python
groupby_order = ['CD34+', 'CD19+ B']
sc.pl.violin(adata, keys='S_score', groupby='bulk_labels', rotation=90,
    order=groupby_order)
```

Example 10 (python):
```python
sc.pl.violin(adata, keys=['S_score', 'G2M_score'], groupby='bulk_labels',
    rotation=90)
```

Example 11 (python):
```python
sc.pl.violin(adata, keys='S_score', stripplot=False)
```

Example 12 (unknown):
```unknown
pl.stacked_violin
```

---

## scanpy.tl.dendrogram

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.dendrogram.html

**Contents:**
- scanpy.tl.dendrogram
- Contents
- scanpy.tl.dendrogram#

Compute a hierarchical clustering for the given groupby categories.

By default, the PCA representation is used unless .X has less than 50 variables.

Alternatively, a list of var_names (e.g. genes) can be given.

Average values of either var_names or components are used to compute a correlation matrix.

The hierarchical clustering can be visualized using scanpy.pl.dendrogram() or multiple other visualizations that can include a dendrogram: matrixplot(), heatmap(), dotplot(), and stacked_violin().

The computation of the hierarchical clustering is based on predefined groups and not per cell. The correlation matrix is computed using by default pearson but other methods are available.

Annotated data matrix

Use this many PCs. If n_pcs==0 use .X if use_rep is None.

Use the indicated representation. 'X' or any key for .obsm is valid. If None, the representation is chosen automatically: For .n_vars < N_PCS (default: 50), .X is used, otherwise ‘X_pca’ is used. If ‘X_pca’ is not present, it’s computed with default parameters or n_pcs if present.

List of var_names to use for computing the hierarchical clustering. If var_names is given, then use_rep and n_pcs are ignored.

Only when var_names is not None. Use raw attribute of adata if present.

Correlation method to use. Options are ‘pearson’, ‘kendall’, and ‘spearman’

Linkage method to use. See scipy.cluster.hierarchy.linkage() for more information.

Same as the optimal_ordering argument of scipy.cluster.hierarchy.linkage() which reorders the linkage matrix so that the distance between successive leaves is minimal.

By default, the dendrogram information is added to .uns[f'dendrogram_{groupby}']. Notice that the groupby information is added to the dendrogram.

If True, adds dendrogram information to adata.uns[key_added], else this function returns the information.

dict[str, Any] | None

Returns None if inplace=True, else returns a dict with dendrogram information. Sets the following field if inplace=True: adata.uns[f'dendrogram_{group_by}' | key_added]dictDendrogram information.

Returns None if inplace=True, else returns a dict with dendrogram information. Sets the following field if inplace=True:

Dendrogram information.

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
dendrogram()
```

Example 2 (unknown):
```unknown
scanpy.pl.dendrogram()
```

Example 3 (unknown):
```unknown
matrixplot()
```

Example 4 (unknown):
```unknown
stacked_violin()
```

Example 5 (unknown):
```unknown
use_rep is None
```

Example 6 (unknown):
```unknown
scipy.cluster.hierarchy.linkage()
```

Example 7 (unknown):
```unknown
scipy.cluster.hierarchy.linkage()
```

Example 8 (unknown):
```unknown
.uns[f'dendrogram_{groupby}']
```

Example 9 (python):
```python
adata.uns[key_added]
```

Example 10 (unknown):
```unknown
inplace=True
```

Example 11 (unknown):
```unknown
inplace=True
```

Example 12 (python):
```python
adata.uns[f'dendrogram_{group_by}' | key_added]
```

Example 13 (python):
```python
>>> import scanpy as sc
>>> adata = sc.datasets.pbmc68k_reduced()
>>> sc.tl.dendrogram(adata, groupby="bulk_labels")
>>> sc.pl.dendrogram(adata, groupby="bulk_labels")
<Axes: >
>>> markers = ["C1QA", "PSAP", "CD79A", "CD79B", "CST3", "LYZ"]
>>> sc.pl.dotplot(adata, markers, groupby="bulk_labels", dendrogram=True)
```

Example 14 (unknown):
```unknown
dendrogram()
```

---

## scanpy.pp.subsample

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.subsample.html

**Contents:**
- scanpy.pp.subsample
- Contents
- scanpy.pp.subsample#

Subsample to a fraction of the number of observations.

Deprecated since version 1.11.0: Use sample() instead.

The (annotated) data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

Subsample to this fraction of the number of observations.

Subsample to this number of observations.

Random seed to change subsampling.

If an AnnData is passed, determines whether a copy is returned.

AnnData | tuple[ndarray | csr_matrix | csc_matrix, ndarray[tuple[Any, ...], dtype[int64]]] | None

Returns X[obs_indices], obs_indices if data is array-like, otherwise subsamples the passed AnnData (copy == False) or returns a subsampled copy of it (copy == True).

scanpy.pp.normalize_per_cell

scanpy.pl.filter_genes_dispersion

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
subsample()
```

Example 2 (unknown):
```unknown
RandomState
```

Example 3 (unknown):
```unknown
X[obs_indices], obs_indices
```

Example 4 (unknown):
```unknown
copy == False
```

Example 5 (unknown):
```unknown
copy == True
```

Example 6 (unknown):
```unknown
subsample()
```

---

## scanpy.Neighbors.compute_eigen

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.compute_eigen.html

**Contents:**
- scanpy.Neighbors.compute_eigen
- Contents
- scanpy.Neighbors.compute_eigen#

Compute eigen decomposition of transition matrix.

Number of eigenvalues/vectors to be computed, set n_comps = 0 if you need all eigenvectors.

Instead of computing the eigendecomposition of the assymetric transition matrix, computed the eigendecomposition of the symmetric Ktilde matrix.

Writes the following attributes. eigen_valuesndarrayEigenvalues of transition matrix. eigen_basisndarrayMatrix of eigenvectors (stored in columns). .eigen_basis is projection of data matrix on right eigenvectors, that is, the projection on the diffusion components. these are simply the components of the right eigenvectors and can directly be used for plotting.

Writes the following attributes.

Eigenvalues of transition matrix.

Matrix of eigenvectors (stored in columns). .eigen_basis is projection of data matrix on right eigenvectors, that is, the projection on the diffusion components. these are simply the components of the right eigenvectors and can directly be used for plotting.

scanpy.Neighbors.transitions_sym

scanpy.Neighbors.compute_neighbors

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Neighbors.compute_eigen()
```

Example 2 (unknown):
```unknown
n_comps = 0
```

Example 3 (unknown):
```unknown
RandomState
```

Example 4 (unknown):
```unknown
.eigen_basis
```

Example 5 (unknown):
```unknown
Neighbors.compute_eigen()
```

---

## scanpy.Neighbors.connectivities

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.connectivities.html

**Contents:**
- scanpy.Neighbors.connectivities
- Contents
- scanpy.Neighbors.connectivities#

Connectivities between data points (sparse matrix).

scanpy.Neighbors.distances

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Neighbors.connectivities
```

Example 2 (unknown):
```unknown
Neighbors.connectivities
```

---

## scanpy.datasets.moignard15

**URL:** http://127.0.0.1:9090/generated/scanpy.datasets.moignard15.html

**Contents:**
- scanpy.datasets.moignard15
- Contents
- scanpy.datasets.moignard15#

Hematopoiesis in early mouse embryos [Moignard et al., 2015].

The data was obtained using qRT–PCR. X contains the normalized dCt values from supp. table 7 of the publication.

obs["exp_groups"] contains the stages derived by flow sorting and GFP marker status: “primitive streak” (PS), “neural plate” (NP), “head fold (HF), “four somite” blood/GFP⁺ (4SG), and “four somite” endothelial/GFP¯ (4SFG).

Annotated data matrix.

scanpy.datasets.krumsiek11

scanpy.datasets.pbmc3k

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
moignard15()
```

Example 2 (unknown):
```unknown
["exp_groups"]
```

Example 3 (python):
```python
>>> import scanpy as sc
>>> sc.datasets.moignard15()
AnnData object with n_obs × n_vars = 3934 × 42
    obs: 'exp_groups'
    uns: 'iroot', 'exp_groups_colors'
```

Example 4 (unknown):
```unknown
moignard15()
```

---

## scanpy.datasets.pbmc68k_reduced

**URL:** http://127.0.0.1:9090/generated/scanpy.datasets.pbmc68k_reduced.html

**Contents:**
- scanpy.datasets.pbmc68k_reduced
- Contents
- scanpy.datasets.pbmc68k_reduced#

Subsampled and processed 68k PBMCs.

PBMC 68k dataset from 10x Genomics.

The original PBMC 68k dataset was preprocessed with steps including normalize_total()[1] and scale(). It was saved keeping only 724 cells and 221 highly variable genes.

The saved file contains the annotation of cell types (key: 'bulk_labels'), UMAP coordinates, louvain clustering and gene rankings based on the bulk_labels.

Back when the dataset was created, normalize_per_cell() was used instead.

Annotated data matrix.

scanpy.datasets.pbmc3k_processed

scanpy.datasets.paul15

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
pbmc68k_reduced()
```

Example 2 (unknown):
```unknown
normalize_total()
```

Example 3 (unknown):
```unknown
'bulk_labels'
```

Example 4 (unknown):
```unknown
bulk_labels
```

Example 5 (unknown):
```unknown
normalize_per_cell()
```

Example 6 (python):
```python
>>> import scanpy as sc
>>> sc.datasets.pbmc68k_reduced()
AnnData object with n_obs × n_vars = 700 × 765
    obs: 'bulk_labels', 'n_genes', 'percent_mito', 'n_counts', 'S_score', 'G2M_score', 'phase', 'louvain'
    var: 'n_counts', 'means', 'dispersions', 'dispersions_norm', 'highly_variable'
    uns: 'bulk_labels_colors', 'louvain', 'louvain_colors', 'neighbors', 'pca', 'rank_genes_groups'
    obsm: 'X_pca', 'X_umap'
    varm: 'PCs'
    obsp: 'distances', 'connectivities'
```

Example 7 (unknown):
```unknown
pbmc68k_reduced()
```

---

## scanpy.Neighbors.distances

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.distances.html

**Contents:**
- scanpy.Neighbors.distances
- Contents
- scanpy.Neighbors.distances#

Distances between data points (sparse matrix).

scanpy.Neighbors.connectivities

scanpy.Neighbors.distances_dpt

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Neighbors.distances
```

Example 2 (unknown):
```unknown
Neighbors.distances
```

---

## scanpy.settings.categories_to_ignore

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.categories_to_ignore.html

**Contents:**
- scanpy.settings.categories_to_ignore
- Contents
- scanpy.settings.categories_to_ignore#

Categories that are omitted in plotting etc.

scanpy.settings.cachedir

scanpy.settings.datasetdir

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.categories_to_ignore
```

Example 2 (unknown):
```unknown
settings.categories_to_ignore
```

---

## scanpy.experimental.pp.normalize_pearson_residuals

**URL:** http://127.0.0.1:9090/generated/scanpy.experimental.pp.normalize_pearson_residuals.html

**Contents:**
- scanpy.experimental.pp.normalize_pearson_residuals
- Contents
- scanpy.experimental.pp.normalize_pearson_residuals#

Apply analytic Pearson residual normalization, based on Lause et al. [2021].

The residuals are based on a negative binomial offset model with overdispersion theta shared across genes. By default, residuals are clipped to sqrt(n_obs) and overdispersion theta=100 is used.

Expects raw count input.

The annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

The negative binomial overdispersion parameter theta for Pearson residuals. Higher values correspond to less overdispersion (var = mean + mean^2/theta), and theta=np.inf corresponds to a Poisson model.

Determines if and how residuals are clipped: If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior). If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.inf for no clipping.

Determines if and how residuals are clipped:

If None, residuals are clipped to the interval [-sqrt(n_obs), sqrt(n_obs)], where n_obs is the number of cells in the dataset (default behavior).

If any scalar c, residuals are clipped to the interval [-c, c]. Set clip=np.inf for no clipping.

If True, checks if counts in selected layer are integers as expected by this function, and return a warning if non-integers are found. Otherwise, proceed without checking. Setting this to False can speed up code for large datasets.

Layer to use as input instead of X. If None, X is used.

If True, update adata with results. Otherwise, return results. See below for details of what is returned.

If True, the function runs on a copy of the input object and returns the modified copy. Otherwise, the input object is modified direcly. Not compatible with inplace=False.

AnnData | dict[str, ndarray] | None

If inplace=True, adata.X or the selected layer in adata.layers is updated with the normalized values. adata.uns is updated with the following fields. If inplace=False, the same fields are returned as dictionary with the normalized values in results_dict['X']. .uns['pearson_residuals_normalization']['theta']The used value of the overdisperion parameter theta. .uns['pearson_residuals_normalization']['clip']The used value of the clipping parameter. .uns['pearson_residuals_normalization']['computed_on']The name of the layer on which the residuals were computed.

If inplace=True, adata.X or the selected layer in adata.layers is updated with the normalized values. adata.uns is updated with the following fields. If inplace=False, the same fields are returned as dictionary with the normalized values in results_dict['X'].

The used value of the overdisperion parameter theta.

The used value of the clipping parameter.

The name of the layer on which the residuals were computed.

scanpy.experimental.pp.normalize_pearson_residuals_pca

By Scanpy development team

© Copyright 2025, scverse.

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
var = mean + mean^2/theta
```

Example 4 (python):
```python
theta=np.inf
```

Example 5 (unknown):
```unknown
[-sqrt(n_obs), sqrt(n_obs)]
```

Example 6 (python):
```python
clip=np.inf
```

Example 7 (unknown):
```unknown
inplace=False
```

Example 8 (unknown):
```unknown
inplace=True
```

Example 9 (python):
```python
adata.layers
```

Example 10 (unknown):
```unknown
inplace=False
```

Example 11 (unknown):
```unknown
results_dict['X']
```

Example 12 (unknown):
```unknown
.uns['pearson_residuals_normalization']['theta']
```

Example 13 (unknown):
```unknown
.uns['pearson_residuals_normalization']['clip']
```

Example 14 (unknown):
```unknown
.uns['pearson_residuals_normalization']['computed_on']
```

Example 15 (unknown):
```unknown
normalize_pearson_residuals()
```

---

## scanpy.Verbosity.info

**URL:** http://127.0.0.1:9090/generated/scanpy.Verbosity.info.html

**Contents:**
- scanpy.Verbosity.info
- Contents
- scanpy.Verbosity.info#

scanpy.Verbosity.warning

scanpy.Verbosity.hint

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Verbosity.info
```

Example 2 (unknown):
```unknown
Verbosity.info
```

---

## scanpy.get.aggregate

**URL:** http://127.0.0.1:9090/generated/scanpy.get.aggregate.html

**Contents:**
- scanpy.get.aggregate
- Contents
- scanpy.get.aggregate#

Aggregate data matrix based on some categorical grouping.

This function is useful for pseudobulking as well as plotting.

Aggregation to perform is specified by func, which can be a single metric or a list of metrics. Each metric is computed over the group and results in a new layer in the output AnnData object.

If none of layer, obsm, or varm are passed in, X will be used for aggregation data.

AnnData to be aggregated.

Key of the column to be grouped-by.

Axis on which to find group by column.

Boolean mask (or key to column containing mask) to apply along the axis.

Degrees of freedom for variance. Defaults to 1.

If not None, key for aggregation data.

If not None, key for aggregation data.

If not None, key for aggregation data.

Calculating mean expression and number of nonzero entries per cluster:

We can group over multiple columns:

Note that this filters out any combination of groups that wasn’t present in the original data.

scanpy.get.rank_genes_groups_df

By Scanpy development team

© Copyright 2025, scverse.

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
>>> pbmc = sc.datasets.pbmc3k_processed().raw.to_adata()
>>> pbmc.shape
(2638, 13714)
>>> aggregated = sc.get.aggregate(
...     pbmc, by="louvain", func=["mean", "count_nonzero"]
... )
>>> aggregated
AnnData object with n_obs × n_vars = 8 × 13714
    obs: 'louvain'
    var: 'n_cells'
    layers: 'mean', 'count_nonzero'
```

Example 5 (python):
```python
>>> pbmc.obs["percent_mito_binned"] = pd.cut(pbmc.obs["percent_mito"], bins=5)
>>> sc.get.aggregate(
...     pbmc, by=["louvain", "percent_mito_binned"], func=["mean", "count_nonzero"]
... )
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

## scanpy.settings.plot_suffix

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.plot_suffix.html

**Contents:**
- scanpy.settings.plot_suffix
- Contents
- scanpy.settings.plot_suffix#

Global suffix that is appended to figure filenames.

scanpy.settings.n_jobs

scanpy.settings.verbosity

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.plot_suffix
```

Example 2 (unknown):
```unknown
settings.plot_suffix
```

---

## scanpy.Verbosity.debug

**URL:** http://127.0.0.1:9090/generated/scanpy.Verbosity.debug.html

**Contents:**
- scanpy.Verbosity.debug
- Contents
- scanpy.Verbosity.debug#

scanpy.Verbosity.hint

scanpy.Verbosity.override

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Verbosity.debug
```

Example 2 (unknown):
```unknown
Verbosity.debug
```

---

## scanpy.tl.filter_rank_genes_groups

**URL:** http://127.0.0.1:9090/generated/scanpy.tl.filter_rank_genes_groups.html

**Contents:**
- scanpy.tl.filter_rank_genes_groups
- Contents
- scanpy.tl.filter_rank_genes_groups#

Filter out genes based on two criteria.

fraction of genes expressing the gene within and outside the groupby categories.

See rank_genes_groups().

Results are stored in adata.uns[key_added] (default: ‘rank_genes_groups_filtered’).

To preserve the original structure of adata.uns[‘rank_genes_groups’], filtered genes are set to NaN.

If True, compare absolute values of log fold change with min_fold_change.

Same output as scanpy.tl.rank_genes_groups() but with filtered genes names set to nan

scanpy.tl.rank_genes_groups

scanpy.tl.marker_gene_overlap

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
filter_rank_genes_groups()
```

Example 2 (unknown):
```unknown
rank_genes_groups()
```

Example 3 (python):
```python
adata.uns[key_added]
```

Example 4 (unknown):
```unknown
'rank_genes_groups_filtered'
```

Example 5 (unknown):
```unknown
min_fold_change
```

Example 6 (unknown):
```unknown
scanpy.tl.rank_genes_groups()
```

Example 7 (python):
```python
>>> import scanpy as sc
>>> adata = sc.datasets.pbmc68k_reduced()
>>> sc.tl.rank_genes_groups(adata, "bulk_labels", method="wilcoxon")
>>> sc.tl.filter_rank_genes_groups(adata, min_fold_change=3)
>>> # visualize results
>>> sc.pl.rank_genes_groups(adata, key="rank_genes_groups_filtered")
>>> # visualize results using dotplot
>>> sc.pl.rank_genes_groups_dotplot(adata, key="rank_genes_groups_filtered")
```

Example 8 (unknown):
```unknown
filter_rank_genes_groups()
```

---

## scanpy.read_10x_mtx

**URL:** http://127.0.0.1:9090/generated/scanpy.read_10x_mtx.html

**Contents:**
- scanpy.read_10x_mtx
- Contents
- scanpy.read_10x_mtx#

Read 10x-Genomics-formatted mtx directory.

Path to directory for .mtx and .tsv files, e.g. ‘./filtered_gene_bc_matrices/hg19/’.

Whether to make the variables index unique by appending ‘-1’, ‘-2’ etc. or not.

If False, read from source, if True, read from fast ‘h5ad’ cache.

See the h5py Filter pipeline. (Default: settings.cache_compression)

Only keep ‘Gene Expression’ data and ignore other feature types, e.g. ‘Antibody Capture’, ‘CRISPR Guide Capture’, or ‘Custom’

Any prefix before matrix.mtx, genes.tsv and barcodes.tsv. For instance, if the files are named patientA_matrix.mtx, patientA_genes.tsv and patientA_barcodes.tsv the prefix is patientA_. (Default: no prefix)

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
read_10x_mtx()
```

Example 2 (unknown):
```unknown
'gene_symbols'
```

Example 3 (unknown):
```unknown
'gene_symbols'
```

Example 4 (unknown):
```unknown
settings.cache_compression
```

Example 5 (unknown):
```unknown
barcodes.tsv
```

Example 6 (unknown):
```unknown
patientA_matrix.mtx
```

Example 7 (unknown):
```unknown
patientA_genes.tsv
```

Example 8 (unknown):
```unknown
patientA_barcodes.tsv
```

Example 9 (unknown):
```unknown
read_10x_mtx()
```

---

## scanpy.Neighbors

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.html

**Contents:**
- scanpy.Neighbors
- Contents
- scanpy.Neighbors#

Data represented as graph of nearest neighbors.

Represent a data matrix as a graph of nearest neighbor relations (edges) among data points (nodes).

Annotated data object.

Number of diffusion components to use.

Where to look in .uns and .obsp for neighbors data

Connectivities between data points (sparse matrix).

Distances between data points (sparse matrix).

Eigen basis of transition matrix.

Eigen values of transition matrix.

Transition matrix (sparse matrix).

Symmetrized transition matrix (sparse matrix).

compute_eigen(*[, n_comps, sym, sort, ...])

Compute eigen decomposition of transition matrix.

compute_neighbors([n_neighbors, n_pcs, ...])

Compute distances and connectivities of neighbors.

compute_transitions(*[, density_normalize])

Compute transition matrix.

Generate igraph from connectiviies.

scanpy.Neighbors.connectivities

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
connectivities
```

Example 2 (unknown):
```unknown
distances_dpt
```

Example 3 (unknown):
```unknown
eigen_basis
```

Example 4 (unknown):
```unknown
eigen_values
```

Example 5 (unknown):
```unknown
transitions
```

Example 6 (unknown):
```unknown
transitions_sym
```

Example 7 (unknown):
```unknown
compute_eigen
```

Example 8 (unknown):
```unknown
compute_neighbors
```

Example 9 (unknown):
```unknown
compute_transitions
```

---

## scanpy.settings.file_format_figs

**URL:** http://127.0.0.1:9090/generated/scanpy.settings.file_format_figs.html

**Contents:**
- scanpy.settings.file_format_figs
- Contents
- scanpy.settings.file_format_figs#

File format for saving figures.

For example 'png', 'pdf' or 'svg'. Many other formats work as well (see matplotlib.pyplot.savefig()).

scanpy.settings.file_format_data

scanpy.settings.logfile

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
settings.file_format_figs
```

Example 2 (python):
```python
matplotlib.pyplot.savefig()
```

Example 3 (unknown):
```unknown
settings.file_format_figs
```

---

## scanpy.pp.highly_variable_genes

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.highly_variable_genes.html

**Contents:**
- scanpy.pp.highly_variable_genes
- Contents
- scanpy.pp.highly_variable_genes#

Annotate highly variable genes [Satija et al., 2015, Stuart et al., 2019, Zheng et al., 2017].

Expects logarithmized data, except when flavor='seurat_v3'/'seurat_v3_paper', in which count data is expected.

Depending on flavor, this reproduces the R-implementations of Seurat [Satija et al., 2015], Cell Ranger [Zheng et al., 2017], and Seurat v3 [Stuart et al., 2019].

'seurat_v3'/'seurat_v3_paper' requires scikit-misc package. If you plan to use this flavor, consider installing scanpy with this optional dependency: scanpy[skmisc].

For the dispersion-based methods (flavor='seurat' Satija et al. [2015] and flavor='cell_ranger' Zheng et al. [2017]), the normalized dispersion is obtained by scaling with the mean and standard deviation of the dispersions for genes falling into a given bin for mean expression of genes. This means that for each bin of mean expression, highly variable genes are selected.

For flavor='seurat_v3'/'seurat_v3_paper' [Stuart et al., 2019], a normalized variance for each gene is computed. First, the data are standardized (i.e., z-score normalization per feature) with a regularized standard deviation. Next, the normalized variance is computed as the variance of each gene after the transformation. Genes are ranked by the normalized variance. Only if batch_key is not None, the two flavors differ: For flavor='seurat_v3', genes are first sorted by the median (across batches) rank, with ties broken by the number of batches a gene is a HVG. For flavor='seurat_v3_paper', genes are first sorted by the number of batches a gene is a HVG, with ties broken by the median (across batches) rank.

The following may help when comparing to Seurat’s naming: If batch_key=None and flavor='seurat', this mimics Seurat’s FindVariableFeatures(…, method='mean.var.plot'). If batch_key=None and flavor='seurat_v3'/flavor='seurat_v3_paper', this mimics Seurat’s FindVariableFeatures(..., method='vst'). If batch_key is not None and flavor='seurat_v3_paper', this mimics Seurat’s SelectIntegrationFeatures.

See also scanpy.experimental.pp._highly_variable_genes for additional flavors (e.g. Pearson residuals).

The annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

If provided, use adata.layers[layer] for expression values instead of adata.X.

Number of highly-variable genes to keep. Mandatory if flavor='seurat_v3'.

If n_top_genes unequals None, this and all other cutoffs for the means and the normalized dispersions are ignored. Ignored if flavor='seurat_v3'.

If n_top_genes unequals None, this and all other cutoffs for the means and the normalized dispersions are ignored. Ignored if flavor='seurat_v3'.

If n_top_genes unequals None, this and all other cutoffs for the means and the normalized dispersions are ignored. Ignored if flavor='seurat_v3'.

If n_top_genes unequals None, this and all other cutoffs for the means and the normalized dispersions are ignored. Ignored if flavor='seurat_v3'.

The fraction of the data (cells) used when estimating the variance in the loess model fit if flavor='seurat_v3'.

Number of bins for binning the mean gene expression. Normalization is done with respect to each bin. If just a single gene falls into a bin, the normalized dispersion is artificially set to 1. You’ll be informed about this if you set settings.verbosity = 4.

Choose the flavor for identifying highly variable genes. For the dispersion based methods in their default workflows, Seurat passes the cutoffs whereas Cell Ranger passes n_top_genes.

Inplace subset to highly-variable genes if True otherwise merely indicate highly variable genes.

Whether to place calculated metrics in .var or return them.

If specified, highly-variable genes are selected within each batch separately and merged. This simple process avoids the selection of batch-specific genes and acts as a lightweight batch correction method. For all flavors, except seurat_v3, genes are first sorted by how many batches they are a HVG. For dispersion-based flavors ties are broken by normalized dispersion. For flavor = 'seurat_v3_paper', ties are broken by the median (across batches) rank based on within-batch normalized variance.

Check if counts in selected layer are integers. A Warning is returned if set to True. Only used if flavor='seurat_v3'/'seurat_v3_paper'.

Returns a pandas.DataFrame with calculated metrics if inplace=False, else returns an AnnData object where it sets the following field: adata.var['highly_variable']pandas.Series (dtype bool)boolean indicator of highly-variable genes adata.var['means']pandas.Series (dtype float)means per gene adata.var['dispersions']pandas.Series (dtype float)For dispersion-based flavors, dispersions per gene adata.var['dispersions_norm']pandas.Series (dtype float)For dispersion-based flavors, normalized dispersions per gene adata.var['variances']pandas.Series (dtype float)For flavor='seurat_v3'/'seurat_v3_paper', variance per gene adata.var['variances_norm']/'seurat_v3_paper'pandas.Series (dtype float)For flavor='seurat_v3'/'seurat_v3_paper', normalized variance per gene, averaged in the case of multiple batches adata.var['highly_variable_rank']pandas.Series (dtype float)For flavor='seurat_v3'/'seurat_v3_paper', rank of the gene according to normalized variance, in case of multiple batches description above adata.var['highly_variable_nbatches']pandas.Series (dtype int)If batch_key is given, this denotes in how many batches genes are detected as HVG adata.var['highly_variable_intersection']pandas.Series (dtype bool)If batch_key is given, this denotes the genes that are highly variable in all batches

Returns a pandas.DataFrame with calculated metrics if inplace=False, else returns an AnnData object where it sets the following field:

boolean indicator of highly-variable genes

For dispersion-based flavors, dispersions per gene

For dispersion-based flavors, normalized dispersions per gene

For flavor='seurat_v3'/'seurat_v3_paper', variance per gene

For flavor='seurat_v3'/'seurat_v3_paper', normalized variance per gene, averaged in the case of multiple batches

For flavor='seurat_v3'/'seurat_v3_paper', rank of the gene according to normalized variance, in case of multiple batches description above

If batch_key is given, this denotes in how many batches genes are detected as HVG

If batch_key is given, this denotes the genes that are highly variable in all batches

This function replaces filter_genes_dispersion().

scanpy.pp.filter_genes

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
highly_variable_genes()
```

Example 2 (unknown):
```unknown
flavor='seurat_v3'
```

Example 3 (unknown):
```unknown
'seurat_v3_paper'
```

Example 4 (unknown):
```unknown
'seurat_v3'
```

Example 5 (unknown):
```unknown
'seurat_v3_paper'
```

Example 6 (unknown):
```unknown
scikit-misc
```

Example 7 (unknown):
```unknown
scanpy[skmisc]
```

Example 8 (unknown):
```unknown
flavor='seurat'
```

Example 9 (unknown):
```unknown
flavor='cell_ranger'
```

Example 10 (unknown):
```unknown
flavor='seurat_v3'
```

Example 11 (unknown):
```unknown
'seurat_v3_paper'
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
batch_key=None
```

Example 15 (unknown):
```unknown
flavor='seurat'
```

Example 16 (unknown):
```unknown
FindVariableFeatures(…, method='mean.var.plot')
```

Example 17 (unknown):
```unknown
batch_key=None
```

Example 18 (unknown):
```unknown
flavor='seurat_v3'
```

Example 19 (unknown):
```unknown
flavor='seurat_v3_paper'
```

Example 20 (unknown):
```unknown
FindVariableFeatures(..., method='vst')
```

Example 21 (unknown):
```unknown
flavor='seurat_v3_paper'
```

Example 22 (unknown):
```unknown
SelectIntegrationFeatures
```

Example 23 (unknown):
```unknown
scanpy.experimental.pp._highly_variable_genes
```

Example 24 (python):
```python
adata.layers[layer]
```

Example 25 (unknown):
```unknown
flavor='seurat_v3'
```

Example 26 (unknown):
```unknown
n_top_genes
```

Example 27 (unknown):
```unknown
flavor='seurat_v3'
```

Example 28 (unknown):
```unknown
n_top_genes
```

Example 29 (unknown):
```unknown
flavor='seurat_v3'
```

Example 30 (unknown):
```unknown
n_top_genes
```

Example 31 (unknown):
```unknown
flavor='seurat_v3'
```

Example 32 (unknown):
```unknown
n_top_genes
```

Example 33 (unknown):
```unknown
flavor='seurat_v3'
```

Example 34 (unknown):
```unknown
flavor='seurat_v3'
```

Example 35 (unknown):
```unknown
settings.verbosity = 4
```

Example 36 (unknown):
```unknown
'cell_ranger'
```

Example 37 (unknown):
```unknown
'seurat_v3'
```

Example 38 (unknown):
```unknown
'seurat_v3_paper'
```

Example 39 (unknown):
```unknown
n_top_genes
```

Example 40 (unknown):
```unknown
flavor = 'seurat_v3_paper'
```

Example 41 (unknown):
```unknown
flavor='seurat_v3'
```

Example 42 (unknown):
```unknown
'seurat_v3_paper'
```

Example 43 (unknown):
```unknown
pandas.DataFrame
```

Example 44 (unknown):
```unknown
inplace=False
```

Example 45 (python):
```python
adata.var['highly_variable']
```

Example 46 (unknown):
```unknown
pandas.Series
```

Example 47 (python):
```python
adata.var['means']
```

Example 48 (unknown):
```unknown
pandas.Series
```

Example 49 (python):
```python
adata.var['dispersions']
```

Example 50 (unknown):
```unknown
pandas.Series
```

Example 51 (python):
```python
adata.var['dispersions_norm']
```

Example 52 (unknown):
```unknown
pandas.Series
```

Example 53 (python):
```python
adata.var['variances']
```

Example 54 (unknown):
```unknown
pandas.Series
```

Example 55 (unknown):
```unknown
flavor='seurat_v3'
```

Example 56 (unknown):
```unknown
'seurat_v3_paper'
```

Example 57 (python):
```python
adata.var['variances_norm']
```

Example 58 (unknown):
```unknown
'seurat_v3_paper'
```

Example 59 (unknown):
```unknown
pandas.Series
```

Example 60 (unknown):
```unknown
flavor='seurat_v3'
```

Example 61 (unknown):
```unknown
'seurat_v3_paper'
```

Example 62 (python):
```python
adata.var['highly_variable_rank']
```

Example 63 (unknown):
```unknown
pandas.Series
```

Example 64 (unknown):
```unknown
flavor='seurat_v3'
```

Example 65 (unknown):
```unknown
'seurat_v3_paper'
```

Example 66 (python):
```python
adata.var['highly_variable_nbatches']
```

Example 67 (unknown):
```unknown
pandas.Series
```

Example 68 (python):
```python
adata.var['highly_variable_intersection']
```

Example 69 (unknown):
```unknown
pandas.Series
```

Example 70 (unknown):
```unknown
filter_genes_dispersion()
```

Example 71 (unknown):
```unknown
highly_variable_genes()
```

---

## scanpy.get.var_df

**URL:** http://127.0.0.1:9090/generated/scanpy.get.var_df.html

**Contents:**
- scanpy.get.var_df
- Contents
- scanpy.get.var_df#

Return values for observations in adata.

AnnData object to get values from.

Keys from either .obs_names, or .var.columns.

Tuples of (key from varm, column index of varm[key]).

Layer of adata to use as expression values.

A dataframe with adata.var_names as index, and values specified by keys and varm_keys.

scanpy.get.rank_genes_groups_df

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
.var.columns
```

Example 2 (python):
```python
(key from varm, column index of varm[key])
```

Example 3 (python):
```python
adata.var_names
```

---

## scanpy.pp.normalize_total

**URL:** http://127.0.0.1:9090/generated/scanpy.pp.normalize_total.html

**Contents:**
- scanpy.pp.normalize_total
- Contents
- scanpy.pp.normalize_total#

Normalize counts per cell.

Normalize each cell by total counts over all genes, so that every cell has the same total count after normalization. If choosing target_sum=1e6, this is CPM normalization.

If exclude_highly_expressed=True, very highly expressed genes are excluded from the computation of the normalization factor (size factor) for each cell. This is meaningful as these can strongly influence the resulting normalized values for all other genes [Weinreb et al., 2017].

Similar functions are used, for example, by Seurat [Satija et al., 2015], Cell Ranger [Zheng et al., 2017] or SPRING [Weinreb et al., 2017].

When used with a Array in adata.X, this function will have to call functions that trigger .compute() on the Array if exclude_highly_expressed is True, layer_norm is not None, or if key_added is not None.

The annotated data matrix of shape n_obs × n_vars. Rows correspond to cells and columns to genes.

If None, after normalization, each observation (cell) has a total count equal to the median of total counts for observations (cells) before normalization.

Exclude (very) highly expressed genes for the computation of the normalization factor (size factor) for each cell. A gene is considered highly expressed, if it has more than max_fraction of the total counts in at least one cell. The not-excluded genes will sum up to target_sum. Providing this argument when adata.X is a Array will incur blocking .compute() calls on the array.

If exclude_highly_expressed=True, consider cells as highly expressed that have more counts than max_fraction of the original total counts in at least one cell.

Name of the field in adata.obs where the normalization factor is stored.

Layer to normalize instead of X. If None, X is normalized.

Whether to update adata or return dictionary with normalized copies of adata.X and adata.layers.

Whether to modify copied input object. Not compatible with inplace=False.

AnnData | dict[str, ndarray] | None

Returns dictionary with normalized copies of adata.X and adata.layers or updates adata with normalized version of the original adata.X and adata.layers, depending on inplace.

scanpy.pp.regress_out

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
normalize_total()
```

Example 2 (unknown):
```unknown
target_sum=1e6
```

Example 3 (unknown):
```unknown
exclude_highly_expressed=True
```

Example 4 (unknown):
```unknown
exclude_highly_expressed
```

Example 5 (unknown):
```unknown
max_fraction
```

Example 6 (unknown):
```unknown
exclude_highly_expressed=True
```

Example 7 (unknown):
```unknown
max_fraction
```

Example 8 (python):
```python
adata.layers
```

Example 9 (python):
```python
adata.layers
```

Example 10 (python):
```python
adata.layers
```

Example 11 (python):
```python
>>> import sys
>>> from anndata import AnnData
>>> import scanpy as sc
>>> sc.settings.verbosity = "info"
>>> sc.settings.logfile = sys.stdout  # for doctests
>>> np.set_printoptions(precision=2)
>>> adata = AnnData(
...     np.array(
...         [
...             [3, 3, 3, 6, 6],
...             [1, 1, 1, 2, 2],
...             [1, 22, 1, 2, 2],
...         ],
...         dtype="float32",
...     )
... )
>>> adata.X
array([[ 3.,  3.,  3.,  6.,  6.],
       [ 1.,  1.,  1.,  2.,  2.],
       [ 1., 22.,  1.,  2.,  2.]], dtype=float32)
>>> X_norm = sc.pp.normalize_total(adata, target_sum=1, inplace=False)["X"]
normalizing counts per cell
    finished (0:00:00)
>>> X_norm
array([[0.14, 0.14, 0.14, 0.29, 0.29],
       [0.14, 0.14, 0.14, 0.29, 0.29],
       [0.04, 0.79, 0.04, 0.07, 0.07]], dtype=float32)
>>> X_norm = sc.pp.normalize_total(
...     adata,
...     target_sum=1,
...     exclude_highly_expressed=True,
...     max_fraction=0.2,
...     inplace=False,
... )["X"]
normalizing counts per cell
The following highly-expressed genes are not considered during normalization factor computation:
['1', '3', '4']
    finished (0:00:00)
>>> X_norm
array([[ 0.5,  0.5,  0.5,  1. ,  1. ],
       [ 0.5,  0.5,  0.5,  1. ,  1. ],
       [ 0.5, 11. ,  0.5,  1. ,  1. ]], dtype=float32)
```

Example 12 (unknown):
```unknown
normalize_total()
```

---

## scanpy.pl.stacked_violin

**URL:** http://127.0.0.1:9090/generated/scanpy.pl.stacked_violin.html

**Contents:**
- scanpy.pl.stacked_violin
- Contents
- scanpy.pl.stacked_violin#

Stacked violin plots.

Makes a compact image composed of individual violin plots (from violinplot()) stacked on top of each other. Useful to visualize gene expression per cluster.

Wraps seaborn.violinplot() for AnnData.

This function provides a convenient interface to the StackedViolin class. If you need more flexibility, you should use StackedViolin directly.

Annotated data matrix.

var_names should be a valid subset of adata.var_names. If var_names is a mapping, then the key is used as label to group the values (see var_group_labels). The mapping values should be sequences of valid adata.var_names. In this case either coloring or ‘brackets’ are used for the grouping of var names depending on the plot. When var_names is a mapping, then the var_group_labels and var_group_positions are set.

The key of the observation grouping to consider.

Use raw attribute of adata if present.

Plot on logarithmic axis.

Only used if groupby observation is not categorical. This value determines the number of groups into which the groupby observation should be subdivided.

Order in which to show the categories. Note: add_dendrogram or add_totals can change the categories order.

Figure size when multi_panel=True. Otherwise the rcParam['figure.figsize] value is used. Format is (width, height)

If True or a valid dendrogram key, a dendrogram based on the hierarchical clustering between the groupby categories is added. The dendrogram information is computed using scanpy.tl.dendrogram(). If tl.dendrogram has not been called previously the function is called with default parameters.

Column name in .var DataFrame that stores gene symbols. By default var_names refer to the index column of the .var DataFrame. Setting this option allows alternative names to be used.

Use this parameter to highlight groups of var_names. This will draw a ‘bracket’ or a color block between the given start and end positions. If the parameter var_group_labels is set, the corresponding labels are added on top/left. E.g. var_group_positions=[(4,10)] will add a bracket between the fourth var_name and the tenth var_name. By giving more positions, more brackets/color blocks are drawn.

Labels for each of the var_group_positions that want to be highlighted.

Label rotation degrees. By default, labels larger than 4 characters are rotated 90 degrees.

Name of the AnnData object layer that wants to be plotted. By default adata.raw.X is plotted. If use_raw=False is set, then adata.X is plotted. If layer is set to a valid layer name, then the layer is plotted. layer takes precedence over use_raw.

Title for the color bar. New line character (n) can be used.

String denoting matplotlib color map.

Whether or not to standardize the given dimension between 0 and 1, meaning for each variable or group, subtract the minimum and divide each by its maximum.

By default, the x axis contains var_names (e.g. genes) and the y axis the groupby categories. By setting swap_axes then x are the groupby categories and y the var_names.

Returns DotPlot object. Useful for fine-tuning the plot. Takes precedence over show=False.

Add a stripplot on top of the violin plot. See stripplot().

Add jitter to the stripplot (only when stripplot is True) See stripplot().

Size of the jitter points.

The method used to scale the width of each violin. If ‘width’ (the default), each violin will have the same width. If ‘area’, each violin will have the same area. If ‘count’, a violin’s width corresponds to the number of observations.

Set to true to view the y tick labels.

Be default, median values are mapped to the violin color using a color map (see cmap argument). Alternatively, a ‘row_palette` can be given to color each violin plot row using a different colors. The value should be a valid seaborn or matplotlib palette name (see color_palette()). Alternatively, a single color name or hex value can be passed, e.g. 'red' or '#cc33ff'.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {'.pdf', '.png', '.svg'}.

A matplotlib axes object. Only works if plotting a single component.

The value representing the lower limit of the color scale. Values smaller than vmin are plotted with the same color as vmin.

The value representing the upper limit of the color scale. Values larger than vmax are plotted with the same color as vmax.

The value representing the center of the color scale. Useful for diverging colormaps.

Custom color normalization object from matplotlib. See Colormap normalization for details.

Are passed to violinplot().

StackedViolin | dict | None

If return_fig is True, returns a StackedViolin object, else if show is false, return axes dict

The StackedViolin class can be used to to control several visual parameters not available in this function.

using the rank_genes_groups() function.

Visualization of violin plots of a few genes grouped by the category bulk_labels:

Same visualization but passing var_names as dict, which adds a grouping of the genes on top of the image:

Get StackedViolin object for fine tuning

The axes used can be obtained using the get_axes() method:

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
stacked_violin()
```

Example 2 (unknown):
```unknown
violinplot()
```

Example 3 (python):
```python
seaborn.violinplot()
```

Example 4 (unknown):
```unknown
StackedViolin
```

Example 5 (unknown):
```unknown
StackedViolin
```

Example 6 (python):
```python
adata.var_names
```

Example 7 (unknown):
```unknown
var_group_labels
```

Example 8 (python):
```python
adata.var_names
```

Example 9 (unknown):
```unknown
var_group_labels
```

Example 10 (unknown):
```unknown
var_group_positions
```

Example 11 (unknown):
```unknown
multi_panel=True
```

Example 12 (unknown):
```unknown
rcParam['figure.figsize]
```

Example 13 (unknown):
```unknown
scanpy.tl.dendrogram()
```

Example 14 (unknown):
```unknown
tl.dendrogram
```

Example 15 (unknown):
```unknown
var_group_labels
```

Example 16 (unknown):
```unknown
var_group_positions=[(4,10)]
```

Example 17 (unknown):
```unknown
var_group_positions
```

Example 18 (unknown):
```unknown
use_raw=False
```

Example 19 (unknown):
```unknown
'Median expression\\nin group'
```

Example 20 (unknown):
```unknown
stripplot()
```

Example 21 (unknown):
```unknown
stripplot()
```

Example 22 (unknown):
```unknown
color_palette()
```

Example 23 (unknown):
```unknown
_AxesSubplot
```

Example 24 (unknown):
```unknown
violinplot()
```

Example 25 (unknown):
```unknown
StackedViolin
```

Example 26 (unknown):
```unknown
StackedViolin
```

Example 27 (unknown):
```unknown
StackedViolin
```

Example 28 (unknown):
```unknown
rank_genes_groups_stacked_violin()
```

Example 29 (unknown):
```unknown
rank_genes_groups()
```

Example 30 (unknown):
```unknown
bulk_labels
```

Example 31 (python):
```python
import scanpy as sc
adata = sc.datasets.pbmc68k_reduced()
markers = ['C1QA', 'PSAP', 'CD79A', 'CD79B', 'CST3', 'LYZ']
sc.pl.stacked_violin(adata, markers, groupby='bulk_labels', dendrogram=True)
```

Example 32 (python):
```python
markers = {'T-cell': 'CD3D', 'B-cell': 'CD79A', 'myeloid': 'CST3'}
sc.pl.stacked_violin(adata, markers, groupby='bulk_labels', dendrogram=True)
```

Example 33 (python):
```python
vp = sc.pl.stacked_violin(adata, markers, 'bulk_labels', return_fig=True)
vp.add_totals().style(ylim=(0,5)).show()
```

Example 34 (python):
```python
axes_dict = vp.get_axes()
print(axes_dict)
```

Example 35 (unknown):
```unknown
stacked_violin()
```

---

## scanpy.Neighbors.compute_neighbors

**URL:** http://127.0.0.1:9090/generated/scanpy.Neighbors.compute_neighbors.html

**Contents:**
- scanpy.Neighbors.compute_neighbors
- Contents
- scanpy.Neighbors.compute_neighbors#

Compute distances and connectivities of neighbors.

Use this number of nearest neighbors.

Use this many PCs. If n_pcs==0 use .X if use_rep is None.

Use the indicated representation. 'X' or any key for .obsm is valid. If None, the representation is chosen automatically: For .n_vars < N_PCS (default: 50), .X is used, otherwise ‘X_pca’ is used. If ‘X_pca’ is not present, it’s computed with default parameters or n_pcs if present.

Restrict result to n_neighbors nearest neighbors.

See scanpy.pp.neighbors(). If None, skip calculating connectivities.

Writes sparse graph attributes .distances and, if method is not None, .connectivities.

scanpy.Neighbors.compute_eigen

scanpy.Neighbors.compute_transitions

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
Neighbors.compute_neighbors()
```

Example 2 (unknown):
```unknown
use_rep is None
```

Example 3 (unknown):
```unknown
n_neighbors
```

Example 4 (unknown):
```unknown
scanpy.pp.neighbors()
```

Example 5 (unknown):
```unknown
.connectivities
```

Example 6 (unknown):
```unknown
Neighbors.compute_neighbors()
```

---

## scanpy.queries.mitochondrial_genes

**URL:** http://127.0.0.1:9090/generated/scanpy.queries.mitochondrial_genes.html

**Contents:**
- scanpy.queries.mitochondrial_genes
- Contents
- scanpy.queries.mitochondrial_genes#

Mitochondrial gene symbols for specific organism through BioMart.

Organism to query. Must be an organism in ensembl biomart. “hsapiens”, “mmusculus”, “drerio”, etc.

Biomart attribute field to return. Possible values include “external_gene_name”, “ensembl_gene_id”, “hgnc_symbol”, “mgi_symbol”, and “zfin_id_symbol”.

A valid BioMart host URL. Alternative values include archive urls (like “grch37.ensembl.org”) or regional mirrors (like “useast.ensembl.org”).

Whether pybiomart should use a cache for requests. Will create a .pybiomart.sqlite file in current directory if used.

Mitochrondrial chromosome name used in BioMart for organism.

Dataframe containing identifiers for mitochondrial genes.

scanpy.queries.gene_coordinates

scanpy.queries.enrich

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
mitochondrial_genes()
```

Example 2 (unknown):
```unknown
'external_gene_name'
```

Example 3 (unknown):
```unknown
'www.ensembl.org'
```

Example 4 (unknown):
```unknown
.pybiomart.sqlite
```

Example 5 (python):
```python
>>> import scanpy as sc
>>> mito_gene_names = sc.queries.mitochondrial_genes("hsapiens")
>>> mito_ensembl_ids = sc.queries.mitochondrial_genes(
...     "hsapiens", attrname="ensembl_gene_id"
... )
>>> mito_gene_names_fly = sc.queries.mitochondrial_genes(
...     "dmelanogaster", chromosome="mitochondrion_genome"
... )
```

Example 6 (unknown):
```unknown
mitochondrial_genes()
```

---

## scanpy.datasets.pbmc3k_processed

**URL:** http://127.0.0.1:9090/generated/scanpy.datasets.pbmc3k_processed.html

**Contents:**
- scanpy.datasets.pbmc3k_processed
- Contents
- scanpy.datasets.pbmc3k_processed#

Processed 3k PBMCs from 10x Genomics.

Processed using the basic tutorial Preprocessing and clustering 3k PBMCs (legacy workflow).

For preprocessing, cells are filtered out that have few gene counts or too high a percent_mito. The counts are logarithmized and only genes marked by highly_variable_genes() are retained. The obs variables n_counts and percent_mito are corrected for using regress_out(), and values are scaled and clipped by scale(). Finally, pca() and neighbors() are calculated.

As analysis steps, the embeddings tsne() and umap() are performed. Communities are identified using louvain() and marker genes using rank_genes_groups().

Annotated data matrix.

scanpy.datasets.pbmc3k

scanpy.datasets.pbmc68k_reduced

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
pbmc3k_processed()
```

Example 2 (unknown):
```unknown
percent_mito
```

Example 3 (unknown):
```unknown
highly_variable_genes()
```

Example 4 (unknown):
```unknown
percent_mito
```

Example 5 (unknown):
```unknown
regress_out()
```

Example 6 (unknown):
```unknown
neighbors()
```

Example 7 (unknown):
```unknown
rank_genes_groups()
```

Example 8 (python):
```python
>>> import scanpy as sc
>>> sc.datasets.pbmc3k_processed()
AnnData object with n_obs × n_vars = 2638 × 1838
    obs: 'n_genes', 'percent_mito', 'n_counts', 'louvain'
    var: 'n_cells'
    uns: 'draw_graph', 'louvain', 'louvain_colors', 'neighbors', 'pca', 'rank_genes_groups'
    obsm: 'X_pca', 'X_tsne', 'X_umap', 'X_draw_graph_fr'
    varm: 'PCs'
    obsp: 'distances', 'connectivities'
```

Example 9 (unknown):
```unknown
pbmc3k_processed()
```

---
