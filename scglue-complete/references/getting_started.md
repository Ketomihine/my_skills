# Scglue-Complete - Getting Started

**Pages:** 3

---

## Welcome to scglue’s documentation! — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/index.html

**Contents:**
- Welcome to scglue’s documentation!
- Indices and tables

scglue implements the GLUE (Graph Linked Unified Embedding) model, for unpaired single-cell multi-omics data integration.

GLUE is a flexible framework that utilizes prior knowledge about feature relations to bridge the gap between different feature spaces during unpaired multi-modal data integration.

In the context of single-cell multi-omics, the data modalities correspond to omics layers, e.g., scRNA-seq, scATAC-seq, snmC-seq, etc. “Unpaired” means that different omics layers are not probed in the same single cells, but rather independent samples of (presumably) the same cell population. Prior knowledge consists of prior regulatory interactions between omics features, e.g., RNA genes and ATAC peaks in the case of scRNA-seq and scATAC-seq integration. These interactions are compiled into a guidance graph, and utilized by GLUE to help orient the multi-omics integration.

To get started with scglue, check out the installation guide and tutorials.

For more details about the GLUE framework, please check out our publication.

For a Chinese version of this documentation, please visit https://scglue.readthedocs.io/zh_CN/latest/.

© Copyright Gao Lab, 2025.

---

## Stage 1: Data preprocessing — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/preprocessing.html

**Contents:**
- Stage 1: Data preprocessing
- Read data
- Preprocess scRNA-seq data
- Preprocess scATAC-seq data
- Construct prior regulatory graph
  - Obtain genomic coordinates
  - Graph construction
- Save preprocessed data files

In this tutorial, we will show how to prepare the necessary data for GLUE model training, using the SNARE-seq data (Chen, et al. 2019) as an example. The SNARE-seq data consists of paired scRNA-seq and scATAC-seq profiles, but we will treat them as unpaired and try to align these two omics layers using GLUE.

First, we need to prepare the scRNA-seq and scATAC-seq data into AnnData objects. AnnData is the standard data class we use in scglue. See their documentation for more details if you are unfamiliar, including how to construct AnnData objects from scratch, and how to read data in other formats (csv, mtx, loom, etc.) into AnnData objects.

Here we just load existing h5ad files, which is the native file format for AnnData. The h5ad files used in this tutorial can be downloaded from here:

http://download.gao-lab.org/GLUE/tutorial/Chen-2019-RNA.h5ad

http://download.gao-lab.org/GLUE/tutorial/Chen-2019-ATAC.h5ad

(Estimated time: ~2 min)

To begin with, the scRNA-seq expression matrix is supposed to contain raw UMI counts:

Before any preprocessing, we back up the raw UMI counts in a layer called “counts”. It will be used later during model training.

Then follow a minimal scanpy pipeline for data preprocessing (see their tutorial if you are unfamiliar).

First up we use the “seurat_v3” method to select 2,000 highly variable genes.

Then normalize, scale the data, and perform dimension reduction via PCA. By default, 100 principal components are used.

The PCA embedding will be used in stage 2 as the first encoder transformation to reduce model size.

Optionally, we can visualize the RNA domain with UMAP.

(Estimated time: ~2 min)

Similar to scRNA-seq, the scATAC-seq accessibility matrix is also supposed to contain raw counts.

For scATAC-seq, we apply the latent semantic indexing (LSI) for dimension reduction, using the function scglue.data.lsi. This is just a Python reimplementation of the LSI function in Signac. We also set the dimensionality to 100. The other keyword argument n_iter=15 is passed to sklearn.utils.extmath.randomized_svd. Setting it to larger values increases the precision of randomized SVD.

The LSI embedding will be used in stage 2 as the first encoder transformation to reduce model size.

Optionally, we may also visualize the ATAC domain with UMAP.

Estimated time: ~2 min

Next, we need to construct the guidance graph, which will be utilized by GLUE to orient the multi-omics alignment. The graph should contain omics features as nodes (e.g., genes for scRNA-seq, and peaks for scATAC-seq), and prior regulatory interactions as edges.

GLUE accepts guidance graph in the form of networkx graph objects (see this introduction if you are unfamilar). So, in principle, you can manually construct the guidance graph tailored to your need, as long as the graph complies to the following standards:

The graph nodes should cover all omics features in the datasets to be integrated.

The graph edges should contain “weight” and “sign” as edge attributes. Weights should have range (0, 1], and signs should take values of either 1 or -1.

The graph should contain a self-loop for each node, with weight = 1, and sign = 1.

It is recommended to use undirected graphs (Graph, MultiGraph), or symmetric directed graphs (DiGraph, MultiDiGraph).

Below, we show how to construct a guidance graph for scRNA-seq and scATAC-seq integration, using builtin functions in scglue.

The most commonly used prior information linking ATAC peaks with genes is genomic proximity. To do so, we need the genomic coordinates for peaks and genes, and store them as feature meta data in the var slot.

For typical scRNA-seq datasets, only the gene names/IDs are stored, but not their coordinates, as is the case here:

So, we provide a utility function scglue.data.get_gene_annotation to supplement the coordinate information from GTF files. The following usage assumes that the rna.var_names correspond to “gene_name” attribute in the GTF file. For other cases, please check the function documentation.

The GTF file used here can be downloaded from GENCODE.

Note that the coordinates have column names “chrom”, “chromStart” and “chromEnd”, corresponding to the first three columns of the BED format. These exact column names are required. Alternative names like “chr”, “start”, “end” are NOT recognized.

For the scATAC-seq data, the coordinates are already in var_names. We just need to extract them.

Now that we have the genomic coordinates for all omics features, we can use the scglue.genomics.rna_anchored_guidance_graph function to construct the guidance graph.

By default, an ATAC peak is connected to a gene if they overlap in either the gene body or promoter region. See the function documentation for adjustable settings.

We can verify that the obtained guidance graph complies to all of the previous standards using the scglue.graph.check_graph function.

In the meantime, note that highly variable features have been propagated to the ATAC domain, by marking peaks reachable from the highly variable genes in the guidance graph:

If the rna_anchored_guidance_graph function doesn’t meet the need (e.g., if you want to incorporate experimental regulatory evidences), you may need to construct the guidance graph manually. We also provide some lower-level utilities like to help (e.g., scglue.genomics.window_graph, scglue.graph.compose_multigraph, scglue.graph.reachable_vertices). Please refer to our case study for an example, where we combined genomic proximity with pcHi-C and eQTL evidences to construct a hybrid prior regulatory graph.

Finally, we save the preprocessed data, for use in stage 2.

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (python):
```python
import anndata as ad
import networkx as nx
import scanpy as sc
import scglue
from matplotlib import rcParams
```

Example 2 (unknown):
```unknown
scglue.plot.set_publication_params()
rcParams["figure.figsize"] = (4, 4)
```

Example 3 (unknown):
```unknown
rna = ad.read_h5ad("Chen-2019-RNA.h5ad")
rna
```

Example 4 (unknown):
```unknown
AnnData object with n_obs × n_vars = 9190 × 28930
    obs: 'domain', 'cell_type'
```

Example 5 (unknown):
```unknown
atac = ad.read_h5ad("Chen-2019-ATAC.h5ad")
atac
```

Example 6 (unknown):
```unknown
AnnData object with n_obs × n_vars = 9190 × 241757
    obs: 'domain', 'cell_type'
```

Example 7 (unknown):
```unknown
rna.X, rna.X.data
```

Example 8 (python):
```python
(<9190x28930 sparse matrix of type '<class 'numpy.float32'>'
        with 8633857 stored elements in Compressed Sparse Row format>,
 array([1., 1., 1., ..., 1., 1., 1.], dtype=float32))
```

Example 9 (unknown):
```unknown
rna.layers["counts"] = rna.X.copy()
```

Example 10 (python):
```python
sc.pp.highly_variable_genes(rna, n_top_genes=2000, flavor="seurat_v3")
```

Example 11 (python):
```python
sc.pp.normalize_total(rna)
sc.pp.log1p(rna)
sc.pp.scale(rna)
sc.tl.pca(rna, n_comps=100, svd_solver="auto")
```

Example 12 (python):
```python
sc.pp.neighbors(rna, metric="cosine")
sc.tl.umap(rna)
sc.pl.umap(rna, color="cell_type")
```

Example 13 (unknown):
```unknown
atac.X, atac.X.data
```

Example 14 (python):
```python
(<9190x241757 sparse matrix of type '<class 'numpy.float32'>'
        with 22575391 stored elements in Compressed Sparse Row format>,
 array([1., 1., 1., ..., 1., 1., 1.], dtype=float32))
```

Example 15 (unknown):
```unknown
scglue.data.lsi(atac, n_components=100, n_iter=15)
```

Example 16 (python):
```python
sc.pp.neighbors(atac, use_rep="X_lsi", metric="cosine")
sc.tl.umap(atac)
```

Example 17 (python):
```python
sc.pl.umap(atac, color="cell_type")
```

Example 18 (unknown):
```unknown
rna.var.head()
```

Example 19 (unknown):
```unknown
rna.var_names
```

Example 20 (unknown):
```unknown
scglue.data.get_gene_annotation(
    rna, gtf="gencode.vM25.chr_patch_hapl_scaff.annotation.gtf.gz",
    gtf_by="gene_name"
)
rna.var.loc[:, ["chrom", "chromStart", "chromEnd"]].head()
```

Example 21 (unknown):
```unknown
atac.var_names[:5]
```

Example 22 (unknown):
```unknown
Index(['chr1:3005833-3005982', 'chr1:3094772-3095489', 'chr1:3119556-3120739',
       'chr1:3121334-3121696', 'chr1:3134637-3135032'],
      dtype='object', name='peaks')
```

Example 23 (unknown):
```unknown
split = atac.var_names.str.split(r"[:-]")
atac.var["chrom"] = split.map(lambda x: x[0])
atac.var["chromStart"] = split.map(lambda x: x[1]).astype(int)
atac.var["chromEnd"] = split.map(lambda x: x[2]).astype(int)
atac.var.head()
```

Example 24 (unknown):
```unknown
guidance = scglue.genomics.rna_anchored_guidance_graph(rna, atac)
guidance
```

Example 25 (unknown):
```unknown
<networkx.classes.multidigraph.MultiDiGraph at 0x7f8e003f1610>
```

Example 26 (unknown):
```unknown
scglue.graph.check_graph(guidance, [rna, atac])
```

Example 27 (unknown):
```unknown
[INFO] check_graph: Checking variable coverage...
[INFO] check_graph: Checking edge attributes...
[INFO] check_graph: Checking self-loops...
[INFO] check_graph: Checking graph symmetry...
[INFO] check_graph: All checks passed!
```

Example 28 (unknown):
```unknown
atac.var.head()
```

Example 29 (unknown):
```unknown
rna.write("rna-pp.h5ad", compression="gzip")
atac.write("atac-pp.h5ad", compression="gzip")
nx.write_graphml(guidance, "guidance.graphml.gz")
```

---

## Installation guide — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/install.html

**Contents:**
- Installation guide
- Main package
- Optional dependencies

The scglue package can be installed via conda using one of the following commands:

Or, it can also be installed via pip:

To avoid potential dependency conflicts, installing within a conda environment is recommended.

Some functions in the scglue package use metacell aggregation via k-Means clustering, which can receive significant speed up with the faiss package.

You may install faiss following the official guide.

Now you are all set. Proceed to tutorials for how to use the scglue package.

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
1conda install -c conda-forge -c bioconda scglue  # CPU only
2conda install -c conda-forge -c bioconda scglue pytorch-gpu  # With GPU support
```

Example 2 (unknown):
```unknown
1pip install scglue
```

---
