# Nichecompass-Docs-Local - Other

**Pages:** 7

---

## Installation — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/installation.html

**Contents:**
- Installation
- Additional Libraries
- Installation via PyPi

NicheCompass is available for Python 3.10. We recommend to train NicheCompass models on a device with GPU support. Apple silicon or multi-GPU training is not yet supported.

We do not recommend installation on your system Python. Please set up a virtual environment, e.g. via conda through the Mambaforge distribution or python-venv, or create a Docker image.

If you want to train NicheCompass on multimodal data, we recommend to use conda. For the fastest installation experience for unimodal training, use the uv package manager within a python-venv environment. For example, run:

where ${/path/to/new/virtual/environment} should be replaced with the path where you want to install the virtual environment.

To use NicheCompass, you first need to install some external libraries. These include:

Bedtools is only required for multimodal training including paired ATAC-seq data.

We recommend to install the PyTorch libraries with GPU support. If you have CUDA, this can be done as:

where ${TORCH} and ${CUDA} should be replaced by the specific PyTorch and CUDA versions, respectively.

For example, for PyTorch 2.6.0 and CUDA 12.4, type:

If you want to install bedtools, we recommend to use conda:

Alternatively, we have provided a conda environment file with all required external libraries for PyTorch 2.0.0 and CUDA 11.7, which you can use as:

Subsequently, install NicheCompass via pip:

Or install optional dependencies required for benchmarking, multimodal analysis, running tutorials etc. with:

To enable GPU support for JAX (recommended for benchmarking), after the installation run:

where ${CUDA} should be replaced by your major CUDA version. For example:

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
python3 -m venv ${/path/to/new/virtual/environment}
source ${/path/to/new/virtual/environment}/bin/activate
pip install uv
```

Example 2 (unknown):
```unknown
${/path/to/new/virtual/environment}
```

Example 3 (unknown):
```unknown
uv pip install torch==${TORCH}+${CUDA} --extra-index-url https://download.pytorch.org/whl/${CUDA}
uv pip install pyg_lib torch_scatter torch_sparse -f https://data.pyg.org/whl/torch-${TORCH}+${CUDA}.html
```

Example 4 (unknown):
```unknown
uv pip install torch --index-url https://download.pytorch.org/whl/cu124
uv pip install pyg_lib torch_scatter torch_sparse -f https://data.pyg.org/whl/torch-2.6.0+cu124.html
```

Example 5 (unknown):
```unknown
conda install bedtools=2.30.0 -c bioconda
```

Example 6 (unknown):
```unknown
conda env create -f environment.yaml
```

Example 7 (unknown):
```unknown
uv pip install nichecompass
```

Example 8 (unknown):
```unknown
uv pip install nichecompass[all]
```

Example 9 (unknown):
```unknown
uv pip install jax[cuda${CUDA}]
```

Example 10 (unknown):
```unknown
uv pip install jax[cuda12]
```

---

## Documentation — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/index.html

**Contents:**
- Documentation

NicheCompass (Niche Identification based on Cellular grapH Embeddings of COMmunication Programs Aligned across Spatial Samples) is a package for end-to-end analysis of spatial multi-omics data, including spatial atlas building, niche identification & characterization, cell-cell communication inference and spatial reference mapping. It is built on top of PyG and AnnData. The package is developed and maintained by the Lotfollahi Lab at the Wellcome Sanger Institute.

Check out the installation guide.

Learn by following example applications of NicheCompass.

Review good practices for training NicheCompass models on your own data.

Find a detailed description of NicheCompass APIs.

Follow the latest changes to NicheCompass.

Help improve NicheCompass.

If you find NicheCompass useful for your research, please consider citing the NicheCompass manuscript.

© Copyright 2025, Sebastian Birk..

---

## Contributing — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/contributing.html

**Contents:**
- Contributing

This will be added shortly.

© Copyright 2025, Sebastian Birk..

---

## References — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/references.html

**Contents:**
- References

© Copyright 2025, Sebastian Birk..

---

## User guide — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/user_guide/index.html

**Contents:**
- User guide
- Hyperparameter selection

We conducted various ablation experiments on both simulated and real spatial transcriptomics data to evaluate important model design choices and hyperparameters. The detailed results and interpretations can be found in the NicheCompass manuscript.

In summary, we recommend the following:

Regarding the loss, we observed that finding a balance between gene expression and edge reconstruction is a key element for good niche identification (NID) and GP recovery (GPR) performance, while regularization of de novo GP weights is essential for GPR. The loss weights have been specified in the NicheCompass package accordingly and in most cases do not need to be changed by the user.

With respect to size of the KNN neighborhood graph, a smaller number of neighbors is more efficient in NID and de novo GP detection while a larger number of neighbors can facilitate GPR of prior GPs. Here, we recommend users to specify a neighborhood size based on the expected range of interactions in the tissue. Empirically, we observed a neighborhood size between 4 and 12 to work well.

The inclusion of de novo GPs is crucial for GPR. However, the number of de novo GPs should not be too high as important genes might be split across multiple GPs. The default in the NicheCompass package is 100 and we do not recommend to increase this number.

GP pruning can slighlty improve GPR and NID while reducing the embedding size of the model; we therefore recommend users to use the default setting of weak GP pruning.

We recommend that users define prior GPs solely based on the biology that they are interested in (as opposed to including as many prior GPs as possible).

We recommend users to use a GATv2 encoder layer (as opposed to a GCNConv encoder layer) unless performance is a bottleneck or niche characterization is not a priority and the data has single-cell resolution.

Since the use of prior GPs can significantly improve NID compared to a scenario without prior GPs, we recommend users to use the default set of prior GPs even if interpretability is not a main objective.

© Copyright 2025, Sebastian Birk..

---

## Release notes — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/release_notes/index.html

**Contents:**
- Release notes
- 0.3.2 (04.11.2025)
- 0.3.1 (04.11.2025)
- 0.3.0 (07.08.2025)
- 0.2.4 (02.08.2025)
- 0.2.3 (17.02.2025)
- 0.2.2 (09.01.2025)
- 0.2.1 (15.10.2024)
- 0.2.0 (22.08.2024)
- 0.1.2 (13.02.2024)
- 0.1.1 (13.02.2024)
- 0.1.0 (13.02.2024)

All notable changes to this project will be documented in this file. The format is based on keep a changelog, and this project adheres to Semantic Versioning. Full commit history is available in the commit logs.

Remove fixed versioning of package dependencies for uv installation with jax CUDA 12.4 support. @sebastianbirk

Fixed issue in retrieval of omnipath gene programs due to omnipath db version update. @sebastianbirk

Fixed dependency issues in optional dependencies and updated decoupler to version 2.0.0. @sebastianbirk

Fixed issue in pyproject.toml that prevented “pip install nichecompass[all]” from installing optional dependencies. @sebastianbirk

Added numpy<2 dependency as version upgrade of NumPy to major version 2 breaks required scanpy version. @sebastianbirk

Synced repository with Zenodo to mint DOI for publication. @sebastianbirk

Added a user guide to the package documentation. @sebastianbirk

Fixed a bug in the configuration of random seeds.

Fixed a bug in the definition of MEBOCOST prior gene programs.

Raised the default quality filter threshold for the retrieval of OmniPath gene programs.

Modified the GP filtering logic to combine GPs with the same source genes and drop GPs that do not have source genes if they have a specified overlap in target genes with other GPs.

Changed the default hyperparameters for model training based on ablation experiments. @sebastianbirk

The version was incremented due to package upload requirements. @sebastianbirk

The version was incremented due to package upload requirements. @sebastianbirk

First NicheCompass version. @sebastianbirk

© Copyright 2025, Sebastian Birk..

---

## Index — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/genindex.html

**Contents:**
- Index
- A
- B
- C
- E
- F
- G
- I
- L
- M
- N
- O
- P
- R
- S
- T
- V

© Copyright 2025, Sebastian Birk..

---
