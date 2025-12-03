# Scvitools - Getting Started

**Pages:** 3

---

## Introduction to gimVI

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/spatial/gimvi_tutorial.html

**Contents:**
- Introduction to gimVI
- Contents
- Introduction to gimVI#
- Imputing missing genes in spatial data from sequencing data with gimVI#
- Preparing the data#
- Creating the model and training#
- Analyzing the results#
  - Getting the latent representations and plotting UMAPs#
  - Getting Imputation Score#
  - Plot imputation for Lamp5, which should have been hidden in the training#

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

In this section, we hold out some of the genes in the spatial dataset in order to test the imputation results

imputation_score() returns the median spearman r correlation over all the cells

Multi-resolution deconvolution of spatial transcriptomics

Spatial mapping with Tangram

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
```python
import tempfile

import anndata
import matplotlib.pyplot as plt
import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scipy.stats import spearmanr
from scvi.data import cortex, smfish
from scvi.external import GIMVI
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Installation

**URL:** https://docs.scvi-tools.org/en/stable/installation.html

**Contents:**
- Installation
- Contents
- Installation#
- Quick install#
- Prerequisites#
  - Virtual environment#
  - GPU support with PyTorch and JAX#
- Optional dependencies#
- Docker#
- R#

scvi-tools can be installed via conda or pip. We recommend installing into a fresh virtual environment to avoid conflicts with other packages and compatibility issues.

For the basic CPU version run:

In order to install scvi-tools with Nvidia GPU CUDA support, for Linux Systems (such as Ubuntu or RedHat) use:

And for Apple Silicon metal (MPS) support:

Don’t know how to get started with virtual environments or conda/pip? Check out the prerequisites section.

A virtual environment can be created with either conda or venv. We recommend using a fresh conda environment. We currently support Python 3.11 - 3.13.

For conda, we recommend using the Miniforge or Mamba distribution, which are generally lighter & faster than the official distribution and comes with conda-forge as the default channel (where scvi-tools is hosted).

For venv, we recommend using uv, which is a high-performance Python package manager and installer written in Rust.

scvi-tools depends on PyTorch for accelerated computing (and optionally on Jax). If you don’t plan on using an accelerated device, we recommend installing scvi-tools directly and letting these dependencies be installed automatically by your package manager of choice.

If you plan on taking advantage of an accelerated device (e.g. Nvidia GPU or Apple Silicon), which is likely, scvi-tools supports it and you should install with the GPU support dependency of scvi-tools.

However, there might be cases where the GPU HW is not supporting the latest installation of PyTorch and Jax. In this case we recommend installing PyTorch and JAX before installing scvi-tools. Please follow the respective installation instructions for PyTorch and JAX compatible with your system and device type.

scvi-tools is installed in its lightest form by default. It has many optional dependencies, which expand its capabilities:

autotune - in order to run scvi.autotune

hub - in order to use scvi.hub

regseq - in order to run scvi.data.add_dna_sequence

file_sharing - for convenient files sharing

parallel - for parallelization engine

interpretability - for supervised models interpretability

dataloaders - for custom dataloaders use

jax - for Jax support

tests - in order to be able to perform tests

editing - for code editing

dev - for development purposes

cuda - for linux based OS GPU support

metal - for Apple Silicon metal (MPS) support

docsbuild - in order to create docs

The easiest way to install these is with pip. In order to install capability X run: pip install scvi-tools[X]

You can install several capabilities together, e.g: To install scvi-tools with JAX support for GPU on Ubuntu: pip install scvi-tools[cuda,jax]

To install all tutorial dependencies:

To install all optional dependencies (e.g. jax support, custom dataloaders, autotune, criticism, model hub):

To install development dependencies, including pre-commit and testing dependencies:

And to install all capabilites of scvi-tools, simply run:

If you plan on running scvi-tools in a containerized environment, we provide various Docker images hosted on GHCR.

scvi-tools can be called from R via Reticulate.

This is only recommended for basic functionality (getting the latent space, normalized expression, differential expression). For more involved analyses with scvi-tools, we highly recommend using it from Python.

The easiest way to install scvi-tools for R is via conda.

Install conda prerequisites.

Install R and reticulate in the conda environment:

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
pip install -U scvi-tools
```

Example 2 (unknown):
```unknown
conda install scvi-tools -c conda-forge
```

Example 3 (unknown):
```unknown
pip install -U scvi-tools[cuda]
```

Example 4 (unknown):
```unknown
pip install -U scvi-tools[metal]
```

---

## Introduction to scvi-tools

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/quick_start/api_overview.html

**Contents:**
- Introduction to scvi-tools
- Contents
- Introduction to scvi-tools#
- Loading and preparing data#
- Creating and training a model#
  - Saving and loading#
- Obtaining model outputs#
- Interoperability with Scanpy#
  - Visualization without batch correction#
  - Visualization with batch correction (scVI)#

In this introductory tutorial, we go through the different steps of an scvi-tools workflow.

While we focus on scVI in this tutorial, the API is consistent across all models.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

Let us first load a subsampled version of the heart cell atlas dataset described in Litviňuková et al. (2020). scvi-tools has many “built-in” datasets as well as support for loading arbitrary .csv, .loom, and .h5ad (AnnData) files. Please see our tutorial on data loading for more examples.

Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., … & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472.

All scvi-tools models require AnnData objects as input.

Now we preprocess the data to remove, for example, genes that are very lowly expressed and other outliers. For these tasks we prefer the Scanpy preprocessing module.

In scRNA-seq analysis, it’s popular to normalize the data. These values are not used by scvi-tools, but given their popularity in other tasks as well as for visualization, we store them in the anndata object separately (via the .raw attribute).

Unless otherwise specified, scvi-tools models require the raw counts (not log library size normalized). scvi-tools models will run for non-negative real-valued data, but we strongly suggest checking that these possibly non-count values are intended to represent pseudocounts (e.g. SoupX-corrected counts), and not some other normalized data, in which the variance/covariance structure of the data has changed dramatically.

Finally, we perform feature selection, to reduce the number of features (genes in this case) used as input to the scvi-tools model. For best practices of how/when to perform feature selection, please refer to the model-specific tutorial. For scVI, we recommend anywhere from 1,000 to 10,000 HVGs, but it will be context-dependent.

Now it’s time to run setup_anndata(), which alerts scvi-tools to the locations of various matrices inside the anndata. It’s important to run this function with the correct arguments so scvi-tools is notified that your dataset has batches, annotations, etc. For example, if batches are registered with scvi-tools, the subsequent model will correct for batch effects. See the full documentation for details.

In this dataset, there is a “cell_source” categorical covariate, and within each “cell_source”, multiple “donors”, “gender” and “age_group”. There are also two continuous covariates we’d like to correct for: “percent_mito” and “percent_ribo”. These covariates can be registered using the categorical_covariate_keys argument. If you only have one categorical covariate, you can also use the batch_key argument instead.

If the adata is modified after running setup_anndata, please run setup_anndata again, before creating an instance of a model.

While we highlight the scVI model here, the API is consistent across all scvi-tools models and is inspired by that of scikit-learn. For a full list of options, see the scvi documentation.

We can see an overview of the model by printing it.

All scvi-tools models run faster when using a GPU. By default, scvi-tools will use a GPU if one is found to be available. Please see the installation page for more information about installing scvi-tools when a GPU is available.

Saving consists of saving the model neural network weights, as well as parameters used to initialize the model.

It’s often useful to store the outputs of scvi-tools back into the original anndata, as it permits interoperability with Scanpy.

The model.get...() functions default to using the AnnData that was used to initialize the model. It’s possible to also query a subset of the anndata, or even use a completely independent anndata object as long as the anndata is organized in an equivalent fashion.

Let’s store the normalized values back in the anndata.

Scanpy is a powerful python library for visualization and downstream analysis of scRNA-seq data. We show here how to feed the objects produced by scvi-tools into a scanpy workflow.

We use UMAP to qualitatively assess our low-dimension embeddings of cells. We do not advise using UMAP or any similar approach quantitatively. We do recommend using the embeddings produced by scVI as a plug-in replacement of what you would get from PCA, as we show below.

First, we demonstrate the presence of nuisance variation with respect to nuclei/whole cell, age group, and donor by plotting the UMAP results of the top 30 PCA components for the raw count data.

We see that while the cell types are generally well separated, nuisance variation plays a large part in the variation of the data.

Now, let us try using the scVI latent space to generate the same UMAP plots to see if scVI successfully accounts for batch effects in the data.

We can see that scVI was able to correct for nuisance variation due to nuclei/whole cell, age group, and donor, while maintaining separation of cell types.

The user will note that we imported curated labels from the original publication. Our interface with scanpy makes it easy to cluster the data with scanpy from scVI’s latent space and then reinject them into scVI (e.g., for differential expression).

We can also use many scvi-tools models for differential expression. For further details on the methods underlying these functions as well as additional options, please see the API docs.

For example, a 1-vs-1 DE test is as simple as:

We can also do a 1-vs-all DE test, which compares each cell type with the rest of the dataset:

We now extract top markers for each cluster using the DE results.

We can also visualize the scVI normalized gene expression values with the layer option.

Verbosity varies in the following way:

logger.setLevel(logging.WARNING) will show a progress bar.

logger.setLevel(logging.INFO) will show global logs including the number of jobs done.

logger.setLevel(logging.DEBUG) will show detailed logs for each training (e.g the parameters tested).

This function’s behaviour can be customized, please refer to its documentation for information about the different parameters available.

In general, you can use scvi.settings.verbosity to set the verbosity of the scvi package. Note that verbosity corresponds to the logging levels of the standard python logging module. By default, that verbosity level is set to INFO (=20). As a reminder the logging levels are:

Data loading and preparation

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
import os
import tempfile

import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 3 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (unknown):
```unknown
Last run with scvi-tools version: 1.3.0
```

---
