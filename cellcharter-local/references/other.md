# Cellcharter-Local - Other

**Pages:** 4

---

## Graph — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/graph.html

**Contents:**
- Graph
- Graph#

gr.aggregate_neighbors(adata, n_layers[, ...])

Aggregate the features from each neighborhood layers and concatenate them, and optionally with the cells' features, into a single vector.

gr.connected_components(adata[, ...])

Compute the connected components of the spatial graph.

gr.diff_nhood_enrichment(adata, cluster_key, ...)

Differential neighborhood enrichment between conditions.

gr.enrichment(adata, group_key, label_key[, ...])

Compute the enrichment of label_key in group_key.

gr.nhood_enrichment(adata, cluster_key[, ...])

A modified version of squidpy's neighborhood enrichment.

gr.remove_long_links(adata[, ...])

Remove links between cells at a distance bigger than a certain percentile of all positive distances.

gr.remove_intra_cluster_links(adata, cluster_key)

Remove links between cells that belong to the same cluster.

cellcharter.gr.aggregate_neighbors

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
gr.aggregate_neighbors
```

Example 2 (unknown):
```unknown
gr.connected_components
```

Example 3 (unknown):
```unknown
gr.diff_nhood_enrichment
```

Example 4 (unknown):
```unknown
gr.enrichment
```

Example 5 (unknown):
```unknown
gr.nhood_enrichment
```

Example 6 (unknown):
```unknown
gr.remove_long_links
```

Example 7 (unknown):
```unknown
gr.remove_intra_cluster_links
```

---

## Search - cellcharter

**URL:** http://127.0.0.1:9150/en/latest/search.html

**Contents:**
- Search

Please activate JavaScript to enable the search functionality.

© Copyright 2024, CSO group..

---

## Index — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/genindex.html

**Contents:**
- Index
- A
- B
- C
- D
- E
- F
- G
- L
- M
- N
- P
- R
- S
- T

© Copyright 2024, CSO group..

---

## Background — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/index.html

**Contents:**
- Background
- Contents
- Background#
- Features#
- Getting started#
- Installation#
- Contribution#

A Python package for the identification, characterization and comparison of spatial clusters from spatial -omics data.

Documentation • Examples • Paper • Preprint

Spatial clustering (or spatial domain identification) determines cellular niches characterized by specific admixing of these populations. It assigns cells to clusters based on both their intrinsic features (e.g., protein or mRNA expression), and the features of neighboring cells in the tissue.

CellCharter is able to automatically identify spatial domains, and offers a suite of approaches for cluster characterization and comparison.

Identify niches for multiple samples: By combining the power of scVI and scArches, CellCharter can identify domains for multiple samples simultaneously, even with in presence of batch effects.

Scalability: CellCharter can handle large datasets with millions of cells and thousands of features. The possibility to run it on GPUs makes it even faster

Flexibility: CellCharter can be used with different types of spatial -omics data, such as spatial transcriptomics, proteomics, epigenomics and multiomics data. The only difference is the method used for dimensionality reduction and batch effect removal.

Spatial transcriptomics: CellCharter has been tested on scVI with Zero-inflated negative binomial distribution.

Spatial proteomics: CellCharter has been tested on a version of scArches, modified to be use Mean Squared Error loss instead of the default Negative Binomial loss.

Spatial epigenomics: CellCharter has been tested on scVI with Poisson distribution.

Spatial multiomics: it’s possible to use multi-omics models such as MultiVI, or use the concatenativo of the results from the different models.

Best candidates for number of domains: CellCharter offers a method to find multiple best candidates for the number of domains, based on the stability of a certain number of domains across multiple runs.

Domain characterization: CellCharter provides a set of tools to characterize and compare the spatial domains, such as domain proportion, cell type enrichment, (differential) neighborhood enrichment, domain shape characterization.

Since CellCharter 0.3.0, we moved the implementation of Gaussian Mixture Model (GMM) from PyCave, not mainted anymmore, to TorchGMM, a fork of PyCave mantained by the CSOgroup. This change allows us to have a more stable and mantained implementation of GMM that is compatible with the most recent versions of PyTorch.

Please refer to the documentation. In particular, the

Create a conda or pyenv environment

Install Python >= 3.8 and PyTorch >= 1.12.0. If you are planning to use a GPU, make sure to download and install the correct version of PyTorch first from here.

Install the library used for dimensionality reduction and batch effect removal according the data type you are planning to analyze:

scVI for spatial transcriptomics and/or epigenomics data such as 10x Visium and Xenium, Nanostring CosMx, Vizgen MERSCOPE, Stereo-seq, DBiT-seq, MERFISH and seqFISH data.

A modified version of scArches’s TRVAE model for spatial proteomics data such as Akoya CODEX, Lunaphore COMET, CyCIF, IMC and MIBI-TOF data.

Install CellCharter using pip:

We suggest using mamba to install the dependencies. Installing the latest version of the dependencies (in particular scvi-tools and spatialdata) may lead to dependency conflicts. However, this should not be a problem because CellCharter doesn’t use any of the mismatching features.

We report here an example of an installation aimed at analyzing spatial transcriptomics data (and thus installing scvi-tools). This example is based on a Linux CentOS 7 system with an NVIDIA A100 GPU.

Note: a different system may require different commands to install PyTorch and JAX. Refer to their respective documentation for more details.

If you found a bug or you want to propose a new feature, please use the issue tracker.

© Copyright 2024, CSO group..

**Examples:**

Example 1 (unknown):
```unknown
pip install cellcharter
```

Example 2 (unknown):
```unknown
spatialdata
```

Example 3 (unknown):
```unknown
conda create -n cellcharter-env -c conda-forge python mamba
conda activate cellcharter-env
mamba install pytorch torchvision torchaudio pytorch-cuda=12.4 -c pytorch -c nvidia
pip install scvi-tools
pip install cellcharter
```

---
