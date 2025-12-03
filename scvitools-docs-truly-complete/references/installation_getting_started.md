# Scvitools-Docs-Truly-Complete - Installation Getting Started

**Pages:** 14

---

## Models — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/models/index.html

**Contents:**
- Models
- Models#

Train SCVI model with callbacks

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Index — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/genindex.html

**Contents:**
- Index
- A
- B
- C
- D
- E
- F
- G
- H
- I
- J
- K
- L
- M
- N
- O
- P
- Q
- R
- S
- T
- U
- V
- W
- Z

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## User guide — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/index.html

**Contents:**
- User guide
- Contents
- User guide#
- scRNA-seq analysis#
- ATAC-seq analysis#
- BS-seq analysis#
- Cytometry analysis#
- Multimodal analysis#
  - CITE-seq#
  - Multiome#
- Spatial transcriptomics analysis#
- General purpose analysis#
- Glossary#

scvi-tools is composed of models that can perform one or many analysis tasks. In the user guide, we provide an overview of each model with emphasis on the math behind the model, how it connects to the code, and how the code connects to analysis.

Dimensionality reduction, removal of unwanted variation, integration across replicates, donors, and technologies, differential expression, imputation, normalization of other cell- and sample-level confounding factors

scVI tasks with cell type transfer from reference, seed labeling

scVI tasks with linear decoder

[Svensson et al., 2020]

for assessing gene-specific levels of zero-inflation in scRNA-seq data

[Clivio et al., 2019]

Marker-based automated annotation

[Bernstein et al., 2020]

scVI tasks with contrastive analysis

[Weinberger et al., 2023]

Characterization of sample-level heterogeneity

[Boyeau et al., 2024]

Integrating single-cell RNA-seq datasets with substantial batch effects

[Hrovatin et al., 2023]

Joint representation and visualization of derailed cell states with Decipher

[Nazaret et al., 2024]

Deep generative modeling of transcriptional dynamics for RNA velocity analysis in single cells

[Gayoso et al., 2023]

Dimensionality reduction, removal of unwanted variation, integration across replicates, donors, and technologies, differential expression, imputation, normalization of other cell- and sample-level confounding factors

[Ashuach et al., 2022]

Representation learning on scATAC-seq data, integration of data across several samples

[Yuan and Kelley, 2022]

Analyzing scATAC-seq data using quantitative fragment counts

[Martens et al., 2023]

Anlaysis of single-cell bisulfite data from several sequencing platforms

[Weinberger and Lee, 2023]

MethylVI tasks along with cell type label transfer from reference, seed labeling

[Weinberger and Lee, 2023]

Correct batch effects, perform integration and downstream analysis in cytometry data

[Ingelfinger et al., 2025]

Dimensionality reduction, removal of unwanted variation, integration across replicates, donors, and technologies, differential expression, protein imputation, imputation, normalization of other cell- and sample-level confounding factors

[Gayoso et al., 2021]

A probabilistic generative model for single-cell RNA and CITE-seq protein data that integrates semi-supervised cell type annotations to jointly infer both protein expression and cell states

Integration of paired/unpaired multiome data, missing modality imputation, normalization of other cell- and sample-level confounding factors

[Ashuach et al., 2023]

Multi-resolution deconvolution, cell-type-specific gene expression imputation, comparative analysis

[Andersson et al., 2020]

Imputation of missing spatial genes

Deconvolution, single cell spatial mapping

[Biancalani et al., 2021]

Generative model of single-cell resolved spatial transcriptomics

[Ergen and Yosef, 2025]

Representation of cells and their environments in spatial transcriptomics

A Model class inherits BaseModelClass and is the user-facing object for interacting with a module. The model has a train method that learns the parameters of the module, and also contains methods for users to retrieve information from the module, like the latent representation of cells in a VAE. Conventionally, the post-inference model methods should not store data into the AnnData object, but instead return “standard” Python objects, like numpy arrays or pandas dataframes.

A module is the lower-level object that defines a generative model and inference scheme. A module will either inherit BaseModuleClass or PyroBaseModuleClass. Consequently, a module can either be implemented with PyTorch alone, or Pyro. In the PyTorch only case, the generative process and inference scheme are implemented respectively in the generative and inference methods, while the loss method computes the loss, e.g, ELBO in the case of variational inference.

The training plan is a PyTorch Lightning Module that is initialized with a scvi-tools module object. It configures the optimizers, defines the training step and validation step, and computes metrics to be recorded during training. The training step and validation step are functions that take data, run it through the model and return the loss, which will then be used to optimize the model parameters in the Trainer. Overall, custom training plans can be used to develop complex inference schemes on top of modules.

The Trainer is a lightweight wrapper of the PyTorch Lightning Trainer. It takes as input the training plan, a training data loader, and a validation dataloader. It performs the actual training loop, in which parameters are optimized, as well as the validation loop to monitor metrics. It automatically handles moving data to the correct device (CPU/GPU).

Constructing a high-level model

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
BaseModelClass
```

Example 2 (unknown):
```unknown
BaseModuleClass
```

Example 3 (unknown):
```unknown
PyroBaseModuleClass
```

---

## Developer documentation — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/developer/index.html

**Contents:**
- Developer documentation
- Developer documentation#

Contributions are welcome, and they are greatly appreciated! Every little bit helps, and credit will always be given. There are several ways to contribute, including:

Answering questions in our forum

Improving or expanding our [documentation], including the tutorials

Contributing to the codebase, including bug reports and feature requests

Contributing in any of the ways listed above for scverse projects

The section below includes guides for developers who wish to contribute to the project as well as a guide on maintaining the project.

scvi.data.frontalcortex_dropseq

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## API — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/index.html

**Contents:**
- API
- API#

Import scvi-tools as:

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
import scvi
```

Example 2 (python):
```python
import scvi
```

---

## Background — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/background/index.html

**Contents:**
- Background
- Background#

Overview of the scvi-tools codebase

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Introduction to scvi-tools — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/quick_start/api_overview.html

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
  - Clustering on the scVI latent space#
- Differential expression#
- Logging information#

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

Example 2 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (python):
```python
import os
import tempfile

import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 4 (python):
```python
import os
import tempfile

import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 5 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 6 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 7 (unknown):
```unknown
Last run with scvi-tools version: 1.3.0
```

Example 8 (unknown):
```unknown
Last run with scvi-tools version: 1.3.0
```

Example 9 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 10 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 11 (python):
```python
adata = scvi.data.heart_cell_atlas_subsampled(save_path=save_dir.name)
adata
```

Example 12 (python):
```python
adata = scvi.data.heart_cell_atlas_subsampled(save_path=save_dir.name)
adata
```

Example 13 (unknown):
```unknown
INFO     Downloading file at /tmp/tmp83raou5f/hca_subsampled_20k.h5ad
```

Example 14 (unknown):
```unknown
INFO     Downloading file at /tmp/tmp83raou5f/hca_subsampled_20k.h5ad
```

Example 15 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 26662
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts'
    uns: 'cell_type_colors'
```

Example 16 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 26662
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts'
    uns: 'cell_type_colors'
```

Example 17 (python):
```python
sc.pp.filter_genes(adata, min_counts=3)
```

Example 18 (python):
```python
sc.pp.filter_genes(adata, min_counts=3)
```

Example 19 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 20 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 21 (python):
```python
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=1200,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="cell_source",
)
```

Example 22 (python):
```python
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=1200,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="cell_source",
)
```

Example 23 (unknown):
```unknown
setup_anndata()
```

Example 24 (unknown):
```unknown
categorical_covariate_keys
```

Example 25 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    categorical_covariate_keys=["cell_source", "donor"],
    continuous_covariate_keys=["percent_mito", "percent_ribo"],
)
```

Example 26 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    categorical_covariate_keys=["cell_source", "donor"],
    continuous_covariate_keys=["percent_mito", "percent_ribo"],
)
```

Example 27 (unknown):
```unknown
setup_anndata
```

Example 28 (unknown):
```unknown
setup_anndata
```

Example 29 (python):
```python
model = scvi.model.SCVI(adata)
```

Example 30 (python):
```python
model = scvi.model.SCVI(adata)
```

Example 31 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Not Trained
Model's adata is minified?: False
```

Example 32 (unknown):
```unknown
model.train()
```

Example 33 (unknown):
```unknown
model.train()
```

Example 34 (unknown):
```unknown
model_dir = os.path.join(save_dir.name, "scvi_model")
model.save(model_dir, overwrite=True)
```

Example 35 (unknown):
```unknown
model_dir = os.path.join(save_dir.name, "scvi_model")
model.save(model_dir, overwrite=True)
```

Example 36 (python):
```python
model = scvi.model.SCVI.load(model_dir, adata=adata)
```

Example 37 (python):
```python
model = scvi.model.SCVI.load(model_dir, adata=adata)
```

Example 38 (unknown):
```unknown
INFO     File /tmp/tmp83raou5f/scvi_model/model.pt already downloaded
```

Example 39 (unknown):
```unknown
INFO     File /tmp/tmp83raou5f/scvi_model/model.pt already downloaded
```

Example 40 (python):
```python
SCVI_LATENT_KEY = "X_scVI"

latent = model.get_latent_representation()
adata.obsm[SCVI_LATENT_KEY] = latent
latent.shape
```

Example 41 (python):
```python
SCVI_LATENT_KEY = "X_scVI"

latent = model.get_latent_representation()
adata.obsm[SCVI_LATENT_KEY] = latent
latent.shape
```

Example 42 (unknown):
```unknown
(18641, 10)
```

Example 43 (unknown):
```unknown
(18641, 10)
```

Example 44 (unknown):
```unknown
model.get...()
```

Example 45 (python):
```python
adata_subset = adata[adata.obs.cell_type == "Fibroblast"]
latent_subset = model.get_latent_representation(adata_subset)
latent_subset.shape
```

Example 46 (python):
```python
adata_subset = adata[adata.obs.cell_type == "Fibroblast"]
latent_subset = model.get_latent_representation(adata_subset)
latent_subset.shape
```

Example 47 (unknown):
```unknown
INFO     Received view of anndata, making copy.                                                                    
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 48 (unknown):
```unknown
INFO     Received view of anndata, making copy.                                                                    
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 49 (python):
```python
denoised = model.get_normalized_expression(adata_subset, library_size=1e4)
denoised.iloc[:5, :5]
```

Example 50 (python):
```python
denoised = model.get_normalized_expression(adata_subset, library_size=1e4)
denoised.iloc[:5, :5]
```

Example 51 (python):
```python
SCVI_NORMALIZED_KEY = "scvi_normalized"

adata.layers[SCVI_NORMALIZED_KEY] = model.get_normalized_expression(library_size=10e4)
```

Example 52 (python):
```python
SCVI_NORMALIZED_KEY = "scvi_normalized"

adata.layers[SCVI_NORMALIZED_KEY] = model.get_normalized_expression(library_size=10e4)
```

Example 53 (python):
```python
# run PCA then generate UMAP plots
sc.tl.pca(adata)
sc.pp.neighbors(adata, n_pcs=30, n_neighbors=20)
sc.tl.umap(adata, min_dist=0.3)
```

Example 54 (python):
```python
# run PCA then generate UMAP plots
sc.tl.pca(adata)
sc.pp.neighbors(adata, n_pcs=30, n_neighbors=20)
sc.tl.umap(adata, min_dist=0.3)
```

Example 55 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
)
sc.pl.umap(
    adata,
    color=["donor", "cell_source"],
    ncols=2,
    frameon=False,
)
```

Example 56 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
)
sc.pl.umap(
    adata,
    color=["donor", "cell_source"],
    ncols=2,
    frameon=False,
)
```

Example 57 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 58 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 59 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
)
sc.pl.umap(
    adata,
    color=["donor", "cell_source"],
    ncols=2,
    frameon=False,
)
```

Example 60 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
)
sc.pl.umap(
    adata,
    color=["donor", "cell_source"],
    ncols=2,
    frameon=False,
)
```

Example 61 (python):
```python
# neighbors were already computed using scVI
SCVI_CLUSTERS_KEY = "leiden_scVI"
sc.tl.leiden(adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)
```

Example 62 (python):
```python
# neighbors were already computed using scVI
SCVI_CLUSTERS_KEY = "leiden_scVI"
sc.tl.leiden(adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)
```

Example 63 (python):
```python
sc.pl.umap(
    adata,
    color=[SCVI_CLUSTERS_KEY],
    frameon=False,
)
```

Example 64 (python):
```python
sc.pl.umap(
    adata,
    color=[SCVI_CLUSTERS_KEY],
    frameon=False,
)
```

Example 65 (python):
```python
adata.obs.cell_type.head()
```

Example 66 (python):
```python
adata.obs.cell_type.head()
```

Example 67 (unknown):
```unknown
AACTCCCCACGAGAGT-1-HCAHeart7844001                      Myeloid
ATAACGCAGAGCTGGT-1-HCAHeart7829979    Ventricular_Cardiomyocyte
GTCAAGTCATGCCACG-1-HCAHeart7702879                   Fibroblast
GGTGATTCAAATGAGT-1-HCAHeart8102858                  Endothelial
AGAGAATTCTTAGCAG-1-HCAHeart8102863                  Endothelial
Name: cell_type, dtype: category
Categories (11, object): ['Adipocytes', 'Atrial_Cardiomyocyte', 'Endothelial', 'Fibroblast', ..., 'Neuronal', 'Pericytes', 'Smooth_muscle_cells', 'Ventricular_Cardiomyocyte']
```

Example 68 (unknown):
```unknown
AACTCCCCACGAGAGT-1-HCAHeart7844001                      Myeloid
ATAACGCAGAGCTGGT-1-HCAHeart7829979    Ventricular_Cardiomyocyte
GTCAAGTCATGCCACG-1-HCAHeart7702879                   Fibroblast
GGTGATTCAAATGAGT-1-HCAHeart8102858                  Endothelial
AGAGAATTCTTAGCAG-1-HCAHeart8102863                  Endothelial
Name: cell_type, dtype: category
Categories (11, object): ['Adipocytes', 'Atrial_Cardiomyocyte', 'Endothelial', 'Fibroblast', ..., 'Neuronal', 'Pericytes', 'Smooth_muscle_cells', 'Ventricular_Cardiomyocyte']
```

Example 69 (unknown):
```unknown
de_df = model.differential_expression(
    groupby="cell_type", group1="Endothelial", group2="Fibroblast"
)
de_df.head()
```

Example 70 (unknown):
```unknown
de_df = model.differential_expression(
    groupby="cell_type", group1="Endothelial", group2="Fibroblast"
)
de_df.head()
```

Example 71 (unknown):
```unknown
de_df = model.differential_expression(groupby="cell_type", mode="change")
de_df.head()
```

Example 72 (unknown):
```unknown
de_df = model.differential_expression(groupby="cell_type", mode="change")
de_df.head()
```

Example 73 (python):
```python
markers = {}
cats = adata.obs.cell_type.cat.categories
for c in cats:
    cid = f"{c} vs Rest"
    cell_type_df = de_df.loc[de_df.comparison == cid]

    cell_type_df = cell_type_df[cell_type_df.lfc_mean > 0]

    cell_type_df = cell_type_df[cell_type_df["bayes_factor"] > 3]
    cell_type_df = cell_type_df[cell_type_df["non_zeros_proportion1"] > 0.1]

    markers[c] = cell_type_df.index.tolist()[:3]
```

Example 74 (python):
```python
markers = {}
cats = adata.obs.cell_type.cat.categories
for c in cats:
    cid = f"{c} vs Rest"
    cell_type_df = de_df.loc[de_df.comparison == cid]

    cell_type_df = cell_type_df[cell_type_df.lfc_mean > 0]

    cell_type_df = cell_type_df[cell_type_df["bayes_factor"] > 3]
    cell_type_df = cell_type_df[cell_type_df["non_zeros_proportion1"] > 0.1]

    markers[c] = cell_type_df.index.tolist()[:3]
```

Example 75 (python):
```python
sc.tl.dendrogram(adata, groupby="cell_type", use_rep="X_scVI")
```

Example 76 (python):
```python
sc.tl.dendrogram(adata, groupby="cell_type", use_rep="X_scVI")
```

Example 77 (python):
```python
sc.pl.dotplot(
    adata,
    markers,
    groupby="cell_type",
    dendrogram=True,
    color_map="Blues",
    swap_axes=True,
    use_raw=True,
    standard_scale="var",
)
```

Example 78 (python):
```python
sc.pl.dotplot(
    adata,
    markers,
    groupby="cell_type",
    dendrogram=True,
    color_map="Blues",
    swap_axes=True,
    use_raw=True,
    standard_scale="var",
)
```

Example 79 (python):
```python
sc.pl.heatmap(
    adata,
    markers,
    groupby="cell_type",
    layer="scvi_normalized",
    standard_scale="var",
    dendrogram=True,
    figsize=(8, 12),
)
```

Example 80 (python):
```python
sc.pl.heatmap(
    adata,
    markers,
    groupby="cell_type",
    layer="scvi_normalized",
    standard_scale="var",
    dendrogram=True,
    figsize=(8, 12),
)
```

Example 81 (unknown):
```unknown
logger.setLevel(logging.WARNING)
```

Example 82 (unknown):
```unknown
logger.setLevel(logging.INFO)
```

Example 83 (unknown):
```unknown
logger.setLevel(logging.DEBUG)
```

Example 84 (unknown):
```unknown
scvi.settings.verbosity
```

---

## Installation — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/installation.html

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
pip install -U scvi-tools
```

Example 3 (unknown):
```unknown
conda install scvi-tools -c conda-forge
```

Example 4 (unknown):
```unknown
conda install scvi-tools -c conda-forge
```

Example 5 (unknown):
```unknown
pip install -U scvi-tools[cuda]
```

Example 6 (unknown):
```unknown
pip install -U scvi-tools[cuda]
```

Example 7 (unknown):
```unknown
pip install -U scvi-tools[metal]
```

Example 8 (unknown):
```unknown
pip install -U scvi-tools[metal]
```

Example 9 (unknown):
```unknown
conda create -n scvi-env python=3.13  # any python 3.11 to 3.13
conda activate scvi-env
```

Example 10 (unknown):
```unknown
conda create -n scvi-env python=3.13  # any python 3.11 to 3.13
conda activate scvi-env
```

Example 11 (unknown):
```unknown
pip install -U uv
uv venv .scvi-env
source .scvi-env/bin/activate  # for macOS and Linux
.scvi-env\Scripts\activate  # for Windows
```

Example 12 (unknown):
```unknown
pip install -U uv
uv venv .scvi-env
source .scvi-env/bin/activate  # for macOS and Linux
.scvi-env\Scripts\activate  # for Windows
```

Example 13 (unknown):
```unknown
pip install -U scvi-tools[tutorials]
```

Example 14 (unknown):
```unknown
pip install -U scvi-tools[tutorials]
```

Example 15 (unknown):
```unknown
pip install -U scvi-tools[optional]
```

Example 16 (unknown):
```unknown
pip install -U scvi-tools[optional]
```

Example 17 (unknown):
```unknown
pip install -U scvi-tools[dev]
```

Example 18 (unknown):
```unknown
pip install -U scvi-tools[dev]
```

Example 19 (unknown):
```unknown
pip install -U scvi-tools[all]
```

Example 20 (unknown):
```unknown
pip install -U scvi-tools[all]
```

Example 21 (unknown):
```unknown
conda install -c conda-forge r-base r-essentials r-reticulate
```

Example 22 (unknown):
```unknown
conda install -c conda-forge r-base r-essentials r-reticulate
```

Example 23 (unknown):
```unknown
library(reticulate)
```

Example 24 (unknown):
```unknown
library(reticulate)
```

---

## Documentation — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/index.html

**Contents:**
- Documentation
- Documentation#

scvi-tools (single-cell variational inference tools) is a package for end-to-end analysis of single-cell omics data primarily developed and maintained by the Yosef Lab at the Weizmann Institute of Science. scvi-tools has two components:

Interface for easy use of a range of probabilistic models for single-cell omics (e.g., scVI, scANVI, totalVI).

Tools to build new probabilistic models, which are powered by PyTorch, PyTorch Lightning, and Pyro.

If you find a model useful for your research, please consider citing the scvi-tools manuscript as well as the publication describing the model, which can be found in the corresponding documentation.

scvi-tools is part of the scverse® project (website, governance) and is fiscally sponsored by NumFOCUS. If you like scverse® and want to support our mission, please consider making a tax-deductible donation to help the project pay for developer time, professional services, travel, workshops, and a variety of other needs.

New to scvi-tools? Check out the installation guide.

The user guide provides distilled mathematical descriptions of the models implemented in scvi-tools and connects the math with the code.

The API reference contains a detailed description of the scvi-tools API.

The tutorials walk you through real-world applications of scvi-tools models. Developer tutorials help you build new probabilistic models.

Need help? Reach out on our forum to get your questions answered!

Find a bug? Interested in improving scvi-tools? Checkout our GitHub for the latest developments.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Use Cases — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/use_case/index.html

**Contents:**
- Use Cases
- Use Cases#

Variational Inference

Train SCVI model with custom dataloaders

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Introduction to gimVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/spatial/gimvi_tutorial.html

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

Example 2 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 4 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 5 (python):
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

Example 6 (python):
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

Example 7 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 8 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 9 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 10 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 11 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 12 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 13 (unknown):
```unknown
train_size = 0.8
spatial_data = smfish(save_path=save_dir.name)
seq_data = cortex(save_path=save_dir.name)
```

Example 14 (unknown):
```unknown
train_size = 0.8
spatial_data = smfish(save_path=save_dir.name)
seq_data = cortex(save_path=save_dir.name)
```

Example 15 (python):
```python
INFO     Downloading file at /tmp/tmpyybvtiax/osmFISH_SScortex_mouse_all_cell.loom
INFO     Loading smFISH dataset
INFO     Downloading file at /tmp/tmpyybvtiax/expression.bin
INFO     Loading Cortex data from /tmp/tmpyybvtiax/expression.bin
INFO     Finished loading Cortex data
```

Example 16 (python):
```python
INFO     Downloading file at /tmp/tmpyybvtiax/osmFISH_SScortex_mouse_all_cell.loom
INFO     Loading smFISH dataset
INFO     Downloading file at /tmp/tmpyybvtiax/expression.bin
INFO     Loading Cortex data from /tmp/tmpyybvtiax/expression.bin
INFO     Finished loading Cortex data
```

Example 17 (python):
```python
# only use genes in both datasets
seq_data = seq_data[:, spatial_data.var_names].copy()

seq_gene_names = seq_data.var_names
n_genes = seq_data.n_vars
n_train_genes = int(n_genes * train_size)

# randomly select training_genes
rand_train_gene_idx = np.random.choice(range(n_genes), n_train_genes, replace=False)
rand_test_gene_idx = sorted(set(range(n_genes)) - set(rand_train_gene_idx))
rand_train_genes = seq_gene_names[rand_train_gene_idx]
rand_test_genes = seq_gene_names[rand_test_gene_idx]

# spatial_data_partial has a subset of the genes to train on
spatial_data_partial = spatial_data[:, rand_train_genes].copy()

# remove cells with no counts
sc.pp.filter_cells(spatial_data_partial, min_counts=1)
sc.pp.filter_cells(seq_data, min_counts=1)

# setup_anndata for spatial and sequencing data
GIMVI.setup_anndata(spatial_data_partial, labels_key="labels", batch_key="batch")
GIMVI.setup_anndata(seq_data, labels_key="labels")

# spatial_data should use the same cells as our training data
# cells may have been removed by scanpy.pp.filter_cells()
spatial_data = spatial_data[spatial_data_partial.obs_names]
```

Example 18 (python):
```python
# only use genes in both datasets
seq_data = seq_data[:, spatial_data.var_names].copy()

seq_gene_names = seq_data.var_names
n_genes = seq_data.n_vars
n_train_genes = int(n_genes * train_size)

# randomly select training_genes
rand_train_gene_idx = np.random.choice(range(n_genes), n_train_genes, replace=False)
rand_test_gene_idx = sorted(set(range(n_genes)) - set(rand_train_gene_idx))
rand_train_genes = seq_gene_names[rand_train_gene_idx]
rand_test_genes = seq_gene_names[rand_test_gene_idx]

# spatial_data_partial has a subset of the genes to train on
spatial_data_partial = spatial_data[:, rand_train_genes].copy()

# remove cells with no counts
sc.pp.filter_cells(spatial_data_partial, min_counts=1)
sc.pp.filter_cells(seq_data, min_counts=1)

# setup_anndata for spatial and sequencing data
GIMVI.setup_anndata(spatial_data_partial, labels_key="labels", batch_key="batch")
GIMVI.setup_anndata(seq_data, labels_key="labels")

# spatial_data should use the same cells as our training data
# cells may have been removed by scanpy.pp.filter_cells()
spatial_data = spatial_data[spatial_data_partial.obs_names]
```

Example 19 (unknown):
```unknown
model = GIMVI(seq_data, spatial_data_partial)
model.train(max_epochs=200)
```

Example 20 (unknown):
```unknown
model = GIMVI(seq_data, spatial_data_partial)
model.train(max_epochs=200)
```

Example 21 (python):
```python
# get the latent representations for the sequencing and spatial data
latent_seq, latent_spatial = model.get_latent_representation()

# concatenate to one latent representation
latent_representation = np.concatenate([latent_seq, latent_spatial])
latent_adata = anndata.AnnData(latent_representation)

# labels which cells were from the sequencing dataset and which were from the spatial dataset
latent_labels = (["seq"] * latent_seq.shape[0]) + (["spatial"] * latent_spatial.shape[0])
latent_adata.obs["labels"] = latent_labels

# compute umap
sc.pp.neighbors(latent_adata, use_rep="X")
sc.tl.umap(latent_adata)

# save umap representations to original seq and spatial_datasets
seq_data.obsm["X_umap"] = latent_adata.obsm["X_umap"][: seq_data.shape[0]]
spatial_data.obsm["X_umap"] = latent_adata.obsm["X_umap"][seq_data.shape[0] :]
```

Example 22 (python):
```python
# get the latent representations for the sequencing and spatial data
latent_seq, latent_spatial = model.get_latent_representation()

# concatenate to one latent representation
latent_representation = np.concatenate([latent_seq, latent_spatial])
latent_adata = anndata.AnnData(latent_representation)

# labels which cells were from the sequencing dataset and which were from the spatial dataset
latent_labels = (["seq"] * latent_seq.shape[0]) + (["spatial"] * latent_spatial.shape[0])
latent_adata.obs["labels"] = latent_labels

# compute umap
sc.pp.neighbors(latent_adata, use_rep="X")
sc.tl.umap(latent_adata)

# save umap representations to original seq and spatial_datasets
seq_data.obsm["X_umap"] = latent_adata.obsm["X_umap"][: seq_data.shape[0]]
spatial_data.obsm["X_umap"] = latent_adata.obsm["X_umap"][seq_data.shape[0] :]
```

Example 23 (python):
```python
# umap of the combined latent space
sc.pl.umap(latent_adata, color="labels", show=True)
```

Example 24 (python):
```python
# umap of the combined latent space
sc.pl.umap(latent_adata, color="labels", show=True)
```

Example 25 (python):
```python
# umap of sequencing dataset
sc.pl.umap(seq_data, color="cell_type")
```

Example 26 (python):
```python
# umap of sequencing dataset
sc.pl.umap(seq_data, color="cell_type")
```

Example 27 (python):
```python
# umap of spatial dataset
sc.pl.umap(spatial_data, color="str_labels")
```

Example 28 (python):
```python
# umap of spatial dataset
sc.pl.umap(spatial_data, color="str_labels")
```

Example 29 (python):
```python
# utility function for scoring the imputation


def imputation_score(model, data_spatial, gene_ids_test, normalized=True):
    _, fish_imputation = model.get_imputed_values(normalized=normalized)
    original, imputed = (
        data_spatial.X[:, gene_ids_test],
        fish_imputation[:, gene_ids_test],
    )

    if normalized:
        original = original / data_spatial.X.sum(axis=1).reshape(-1, 1)

    spearman_gene = []
    for g in range(imputed.shape[1]):
        if np.all(imputed[:, g] == 0):
            correlation = 0
        else:
            correlation = spearmanr(original[:, g], imputed[:, g])[0]
        spearman_gene.append(correlation)
    return np.median(np.array(spearman_gene))


imputation_score(model, spatial_data, rand_test_gene_idx, True)
```

Example 30 (python):
```python
# utility function for scoring the imputation


def imputation_score(model, data_spatial, gene_ids_test, normalized=True):
    _, fish_imputation = model.get_imputed_values(normalized=normalized)
    original, imputed = (
        data_spatial.X[:, gene_ids_test],
        fish_imputation[:, gene_ids_test],
    )

    if normalized:
        original = original / data_spatial.X.sum(axis=1).reshape(-1, 1)

    spearman_gene = []
    for g in range(imputed.shape[1]):
        if np.all(imputed[:, g] == 0):
            correlation = 0
        else:
            correlation = spearmanr(original[:, g], imputed[:, g])[0]
        spearman_gene.append(correlation)
    return np.median(np.array(spearman_gene))


imputation_score(model, spatial_data, rand_test_gene_idx, True)
```

Example 31 (unknown):
```unknown
0.2054094104047183
```

Example 32 (unknown):
```unknown
0.2054094104047183
```

Example 33 (python):
```python
def plot_gene_spatial(model, data_spatial, gene):
    data_seq = model.adatas[0]
    data_fish = data_spatial

    fig, (ax_gt, ax) = plt.subplots(1, 2)

    if isinstance(gene, str):
        gene_id = list(data_seq.gene_names).index(gene)
    else:
        gene_id = gene

    x_coord = data_fish.obs["x_coord"]
    y_coord = data_fish.obs["y_coord"]

    def order_by_strenght(x, y, z):
        ind = np.argsort(z)
        return x[ind], y[ind], z[ind]

    s = 20

    def transform(data):
        return np.log(1 + 100 * data)

    # Plot groundtruth
    x, y, z = order_by_strenght(
        x_coord, y_coord, data_fish.X[:, gene_id] / (data_fish.X.sum(axis=1) + 1)
    )
    ax_gt.scatter(x, y, c=transform(z), s=s, edgecolors="none", marker="s", cmap="Reds")
    ax_gt.set_title("Groundtruth")
    ax_gt.axis("off")

    _, imputed = model.get_imputed_values(normalized=True)
    x, y, z = order_by_strenght(x_coord, y_coord, imputed[:, gene_id])
    ax.scatter(x, y, c=transform(z), s=s, edgecolors="none", marker="s", cmap="Reds")
    ax.set_title("Imputed")
    ax.axis("off")
    plt.tight_layout()
    plt.show()


assert "Lamp5" in rand_test_genes
plot_gene_spatial(model, spatial_data, 9)
```

Example 34 (python):
```python
def plot_gene_spatial(model, data_spatial, gene):
    data_seq = model.adatas[0]
    data_fish = data_spatial

    fig, (ax_gt, ax) = plt.subplots(1, 2)

    if isinstance(gene, str):
        gene_id = list(data_seq.gene_names).index(gene)
    else:
        gene_id = gene

    x_coord = data_fish.obs["x_coord"]
    y_coord = data_fish.obs["y_coord"]

    def order_by_strenght(x, y, z):
        ind = np.argsort(z)
        return x[ind], y[ind], z[ind]

    s = 20

    def transform(data):
        return np.log(1 + 100 * data)

    # Plot groundtruth
    x, y, z = order_by_strenght(
        x_coord, y_coord, data_fish.X[:, gene_id] / (data_fish.X.sum(axis=1) + 1)
    )
    ax_gt.scatter(x, y, c=transform(z), s=s, edgecolors="none", marker="s", cmap="Reds")
    ax_gt.set_title("Groundtruth")
    ax_gt.axis("off")

    _, imputed = model.get_imputed_values(normalized=True)
    x, y, z = order_by_strenght(x_coord, y_coord, imputed[:, gene_id])
    ax.scatter(x, y, c=transform(z), s=s, edgecolors="none", marker="s", cmap="Reds")
    ax.set_title("Imputed")
    ax.axis("off")
    plt.tight_layout()
    plt.show()


assert "Lamp5" in rand_test_genes
plot_gene_spatial(model, spatial_data, 9)
```

---

## Tutorials — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/index.html

**Contents:**
- Tutorials
- Tutorials#
    - Introduction to scvi-tools
    - Data loading and preparation
    - Atlas-level integration of lung data
    - MrVI Quick Start Tutorial
    - Notebook not found, path tried: /home/docs/checkouts/readthedocs.org/user_builds/scvi/checkouts/stable/docs/tutorials/notebooks/scrna/MrVI_tutorial_torch.ipynb
    - Benchmarking the scANVI fix
    - Seed labeling with scANVI
    - Integration and label transfer with Tabula Muris
    - Differential expression on C. elegans data
    - Annotation with CellAssign
    - Isolating perturbation-induced variations with contrastiveVI
    - Linearly decoded VAE
    - Topic Modeling with Amortized LDA
    - Identification of zero-inflated genes
    - Integration of scRNA-seq data with substantial batch effects using sysVI
    - Decipher Quick Start Tutorial
    - Variational inference for RNA velocity with VeloVI
    - MrVI analysis over Tahoe100M cells dataset
    - Notebook not found, path tried: /home/docs/checkouts/readthedocs.org/user_builds/scvi/checkouts/stable/docs/tutorials/notebooks/scrna/Tahoe100_mrVI_Jax.ipynb
    - PeakVI: Analyzing scATACseq data
    - PoissonVI: Analyzing quantitative scATAC-seq fragment counts
    - ScBasset: Analyzing scATACseq data
    - scBasset: Batch correction of scATACseq data
    - Integrating single-cell methylation data from different scBS-seq experiments with methylVI
    - CITE-seq analysis with totalVI
    - Reference mapping with SCVI-Tools
    - CITE-seq reference mapping with totalVI
    - Integration of CITE-seq and scRNA-seq data
    - Joint analysis of paired and unpaired multiomic data with MultiVI
    - ResolVI to address noise and biases in spatial transcriptomics
    - scVIVA for representing cells and their environment in spatial transcriptomics
    - Multi-resolution deconvolution of spatial transcriptomics
    - Introduction to gimVI
    - Spatial mapping with Tangram
    - Stereoscope applied to left ventricule data
    - Mapping human lymph node cell types to 10X Visium with Cell2location
    - Quick start tutorial for CytoVI
    - Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI
    - Using scvi-hub to download pretrained scvi-tools models
    - Using scvi-hub to upload pretrained scvi-tools models
    - Use pretrained models of scVI-hub for CELLxGENE
    - Querying the Human Lung Cell Atlas
    - Use pretrained models of scVI-hub for Tahoe100M
    - Preprocessing datasets for analysis with scvi-tools
    - Model hyperparameter tuning with scVI
    - Minification
    - Using SHAP values and IntegratedGradients for cell type classification interpretability
    - Train a scVI model using multiGPU
    - Using Python in R with `reticulate`
    - Integrating datasets with scVI in R
    - CITE-seq analysis in R
    - ATAC-seq analysis in R
    - Multi-resolution deconvolution of spatial transcriptomics in R
    - Data handling in scvi-tools
    - Constructing a probabilistic module
    - Constructing a high-level model
    - Train a scVI model using Census data
    - Train a scVI model using Lamin
    - Train a scVI model using Anncollection dataloader wrapper
    - MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader

The easiest way to get familiar with scvi-tools is to follow along with our tutorials. Many are also designed to work seamlessly in Google Colab, a free cloud computing platform. Tutorials by default work with the latest installable version of scvi-tools. To view older tutorials, change the documentation version using the tab at the bottom of the left sidebar.

For questions about using scvi-tools, or broader questions about modeling data, please use our forum. Checkout the ecosystem for additional models powered by scvi-tools.

Introduction to scvi-tools Go through the typical steps of an scvi-tools workflow Quick start

Go through the typical steps of an scvi-tools workflow

Data loading and preparation Load, preprocess, and register data for use with scvi-tools Quick start

Load, preprocess, and register data for use with scvi-tools

Atlas-level integration of lung data Perform integration of multiple scRNA-seq datasets both with and without cell type annotation (scVI and scANVI) scRNA-seq

Perform integration of multiple scRNA-seq datasets both with and without cell type annotation (scVI and scANVI)

MrVI Quick Start Tutorial Analyze multi-sample scRNA-seq data with MrVI in Jax scRNA-seq

Analyze multi-sample scRNA-seq data with MrVI in Jax

Notebook not found, path tried: /home/docs/checkouts/readthedocs.org/user_builds/scvi/checkouts/stable/docs/tutorials/notebooks/scrna/MrVI_tutorial_torch.ipynb Analyze multi-sample scRNA-seq data with MrVI in PyTorch scRNA-seq

Analyze multi-sample scRNA-seq data with MrVI in PyTorch

Benchmarking the scANVI fix Compare scANVI to other models following a bug fix in scvi-tools 1.1.0 scRNA-seq

Compare scANVI to other models following a bug fix in scvi-tools 1.1.0

Seed labeling with scANVI Create seed labels and transfer cell type annotations to an entire dataset scRNA-seq

Create seed labels and transfer cell type annotations to an entire dataset

Integration and label transfer with Tabula Muris Perform de novo integration of a labeled reference dataset with an unlabeled query dataset (label transfer) scRNA-seq

Perform de novo integration of a labeled reference dataset with an unlabeled query dataset (label transfer)

Differential expression on C. elegans data Perform DE analysis on C. elegans data with scVI to quantify differences in gene expression between groups of cells scRNA-seq

Perform DE analysis on C. elegans data with scVI to quantify differences in gene expression between groups of cells

Annotation with CellAssign Use CellAssign to assign cell types using only knowledge of marker genes scRNA-seq

Use CellAssign to assign cell types using only knowledge of marker genes

Isolating perturbation-induced variations with contrastiveVI Use contrastiveVI to isolate perturbation-induced variation in Perturb-seq data scRNA-seq

Use contrastiveVI to isolate perturbation-induced variation in Perturb-seq data

Linearly decoded VAE Fit an LDVAE model to scRNA-seq data and interpret how genes are linked to latent variables of cells scRNA-seq

Fit an LDVAE model to scRNA-seq data and interpret how genes are linked to latent variables of cells

Topic Modeling with Amortized LDA Run the amortized Latent Dirichlet Allocation model in scvi-tools to learn topics of an scRNA-seq dataset scRNA-seq

Run the amortized Latent Dirichlet Allocation model in scvi-tools to learn topics of an scRNA-seq dataset

Identification of zero-inflated genes Use the AutoZI model to enable gene-specific treatment of zero-inflation scRNA-seq

Use the AutoZI model to enable gene-specific treatment of zero-inflation

Integration of scRNA-seq data with substantial batch effects using sysVI Integrate scRNA-seq datasets with substantial batch effects. scRNA-seq

Integrate scRNA-seq datasets with substantial batch effects.

Decipher Quick Start Tutorial Use Decipher to jointly analyze samples from distinct conditions. scRNA-seq

Use Decipher to jointly analyze samples from distinct conditions.

Variational inference for RNA velocity with VeloVI Use VeloVI to estimate RNA velocity. scRNA-seq

Use VeloVI to estimate RNA velocity.

MrVI analysis over Tahoe100M cells dataset Analyze Tahoe100M cells dataset with MrVI in PyTorch scRNA-seq

Analyze Tahoe100M cells dataset with MrVI in PyTorch

Notebook not found, path tried: /home/docs/checkouts/readthedocs.org/user_builds/scvi/checkouts/stable/docs/tutorials/notebooks/scrna/Tahoe100_mrVI_Jax.ipynb Analyze Tahoe100M cells dataset with MrVI in Jax scRNA-seq

Analyze Tahoe100M cells dataset with MrVI in Jax

PeakVI: Analyzing scATACseq data Go through the PeakVI workflow to analyze a scATAC-seq dataset ATAC-seq

Go through the PeakVI workflow to analyze a scATAC-seq dataset

PoissonVI: Analyzing quantitative scATAC-seq fragment counts Go through the PoissonVI workflow to analyze scATAC-seq data using quantitative fragment counts ATAC-seq

Go through the PoissonVI workflow to analyze scATAC-seq data using quantitative fragment counts

ScBasset: Analyzing scATACseq data Go through the scBasset workflow to analyze a scATAC-seq dataset ATAC-seq

Go through the scBasset workflow to analyze a scATAC-seq dataset

scBasset: Batch correction of scATACseq data Use scBasset to integrate data across several samples ATAC-seq

Use scBasset to integrate data across several samples

Integrating single-cell methylation data from different scBS-seq experiments with methylVI Correct batch effects in across different scBS-seq experiments with methylVI scBS-seq

Correct batch effects in across different scBS-seq experiments with methylVI

CITE-seq analysis with totalVI Go through the totalVI workflow to analyze CITE-seq datasets Multimodal

Go through the totalVI workflow to analyze CITE-seq datasets

Reference mapping with SCVI-Tools Map cells from a query dataset to the latent space of a reference dataset with the scArches method Multimodal

Map cells from a query dataset to the latent space of a reference dataset with the scArches method

CITE-seq reference mapping with totalVI Use totalVI to train a reference model and map CITE-seq query data Multimodal

Use totalVI to train a reference model and map CITE-seq query data

Integration of CITE-seq and scRNA-seq data Use totalVI to integrate CITE-seq and scRNA-seq datasets Multimodal

Use totalVI to integrate CITE-seq and scRNA-seq datasets

Joint analysis of paired and unpaired multiomic data with MultiVI Go through the MultiVI workflow to perform joint analysis of paired and unpaired multi omic data Multimodal

Go through the MultiVI workflow to perform joint analysis of paired and unpaired multi omic data

ResolVI to address noise and biases in spatial transcriptomics Use resolVI to correct cellular-resolved spatial transcriptomics data. Spatial transcriptomics

Use resolVI to correct cellular-resolved spatial transcriptomics data.

Spatial transcriptomics

scVIVA for representing cells and their environment in spatial transcriptomics Stratify spatial transcriptomics data into niche-aware cell states with scVIVA Spatial transcriptomics

Stratify spatial transcriptomics data into niche-aware cell states with scVIVA

Spatial transcriptomics

Multi-resolution deconvolution of spatial transcriptomics Perform multi-resolution analysis on spatial transcriptomics data with DestVI Spatial transcriptomics

Perform multi-resolution analysis on spatial transcriptomics data with DestVI

Spatial transcriptomics

Introduction to gimVI Use gimVI to impute missing genes in spatial data Spatial transcriptomics

Use gimVI to impute missing genes in spatial data

Spatial transcriptomics

Spatial mapping with Tangram Use Tangram to map spatial transcriptomics data Spatial transcriptomics

Use Tangram to map spatial transcriptomics data

Spatial transcriptomics

Stereoscope applied to left ventricule data Go through the Stereoscope workflow to map single-cell data Spatial transcriptomics

Go through the Stereoscope workflow to map single-cell data

Spatial transcriptomics

Mapping human lymph node cell types to 10X Visium with Cell2location Spatially map lymph node cell types using Cell2location Spatial transcriptomics

Spatially map lymph node cell types using Cell2location

Spatial transcriptomics

Quick start tutorial for CytoVI Correct batch effects in cytometry data experiments with cytoVI Cytometry

Correct batch effects in cytometry data experiments with cytoVI

Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI Perform multi-panel integration and downstream advanced analysis with CytoVI Cytometry

Perform multi-panel integration and downstream advanced analysis with CytoVI

Using scvi-hub to download pretrained scvi-tools models Learn how to use Hugging Face and scvi-hub to download pretrained scvi-tools models Model hub

Learn how to use Hugging Face and scvi-hub to download pretrained scvi-tools models

Using scvi-hub to upload pretrained scvi-tools models Learn how to upload pretrained scvi-tools models to Hugging Face Model hub

Learn how to upload pretrained scvi-tools models to Hugging Face

Use pretrained models of scVI-hub for CELLxGENE Perform analysis of a CELLxGENE dataset using a pretrained model from scVI-hub Model hub

Perform analysis of a CELLxGENE dataset using a pretrained model from scVI-hub

Querying the Human Lung Cell Atlas Use scANVI, scArches, and scvi-hub to query the Human Lung Cell Atlas Model hub

Use scANVI, scArches, and scvi-hub to query the Human Lung Cell Atlas

Use pretrained models of scVI-hub for Tahoe100M Query pre-trained SCVI model that was trained over Tahoe100M cells dataset and stored on hub Model hub

Query pre-trained SCVI model that was trained over Tahoe100M cells dataset and stored on hub

Preprocessing datasets for analysis with scvi-tools Learn how to preprocess various types of data for use with scvi-tools models. Common Modelling Use Cases

Learn how to preprocess various types of data for use with scvi-tools models.

Common Modelling Use Cases

Model hyperparameter tuning with scVI Automatically find optimal set of hyperparameters using autotune. Common Modelling Use Cases

Automatically find optimal set of hyperparameters using autotune.

Common Modelling Use Cases

Minification Minify a dataset by replacing count data with the model’s estimated parameters of the latent posterior distribution Common Modelling Use Cases

Minify a dataset by replacing count data with the model’s estimated parameters of the latent posterior distribution

Common Modelling Use Cases

Using SHAP values and IntegratedGradients for cell type classification interpretability Use integrated gradient or SHAP values for model explainability Common Modelling Use Cases

Use integrated gradient or SHAP values for model explainability

Common Modelling Use Cases

Train a scVI model using multiGPU Example of how to train an SCVI model using multi GPU settings Common Modelling Use Cases

Example of how to train an SCVI model using multi GPU settings

Common Modelling Use Cases

Using Python in R with `reticulate` Perform basic Python operations in an R environment R Tutorials

Perform basic Python operations in an R environment

Integrating datasets with scVI in R Use basic scvi-tools functionality in R including integration of datasets R Tutorials

Use basic scvi-tools functionality in R including integration of datasets

CITE-seq analysis in R Use scvi-tools functionality in R to analyze CITE-seq data R Tutorials

Use scvi-tools functionality in R to analyze CITE-seq data

ATAC-seq analysis in R Use scvi-tools functionality in R to analyze scATAC-seq data R Tutorials

Use scvi-tools functionality in R to analyze scATAC-seq data

Multi-resolution deconvolution of spatial transcriptomics in R Use scvi-tools functionality in R to analyze spatial transcriptomics datasets R Tutorials

Use scvi-tools functionality in R to analyze spatial transcriptomics datasets

Data handling in scvi-tools Learn about how data is handled in scvi-tools Development

Learn about how data is handled in scvi-tools

Constructing a probabilistic module Implement a novel statistical method for single-cell omics data as a module Development

Implement a novel statistical method for single-cell omics data as a module

Constructing a high-level model Implement an scvi-tools model class to provide a convenient interface for the lower-level module objects Development

Implement an scvi-tools model class to provide a convenient interface for the lower-level module objects

Train a scVI model using Census data Learn a scalable approach using TileDBDataModule dataloader to training an scVI model on Census data. Custom Data Loaders

Learn a scalable approach using TileDBDataModule dataloader to training an scVI model on Census data.

Train a scVI model using Lamin Use the Lamin MappedCollectionDataModule for a scalable approach to training an scVI model on multiple adata's. Custom Data Loaders

Use the Lamin MappedCollectionDataModule for a scalable approach to training an scVI model on multiple adata's.

Train a scVI model using Anncollection dataloader wrapper Use the AnnCollection dataloader for a scalable approach to training an scVI model on multiple adata's. Custom Data Loaders

Use the AnnCollection dataloader for a scalable approach to training an scVI model on multiple adata's.

MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader Use the Lamin Custom Dataloader to train mrVI torch model over Tahoe100M cells dataset Custom Data Loaders

Use the Lamin Custom Dataloader to train mrVI torch model over Tahoe100M cells dataset

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Data handling in scvi-tools — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/dev/data_tutorial.html

**Contents:**
- Data handling in scvi-tools
- Contents
- Data handling in scvi-tools#
- Recording AnnData state with object registration#
  - Data Registry#
  - State Registries#
  - Summary Stats#
- AnnDataManager and AnnDataFields#
- DataLoaders#
  - Using the DataLoader#
- scvi-tools Data Registration#
- Custom DataLoaders#

In this tutorial we will cover how data is handled in scvi-tools.

Introduction to the registry comprised of data_registry, state_registry, and summary_stats.

Explanation of AnnDataField classes and how they populate the registry via the AnnDataManager.

Data loading with AnnDataLoader() outside of scvi-tools models.

Writing a setup_anndata() function for an scvi-tools model.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

Scvi-tools knows what subset of AnnData to load into models during training/inference via a data registration process handled by setup_anndata().

This setup process is orchestrated by an AnnDataManager object which wraps the AnnData object and creates a corresponding registry.

In this section we enumerate the fields in the registry object. The registry takes the form of a nested dictionary and is stored as an instance variable of an AnnDataManager object, adata_manager.registry.

The top level of the registry contains the following keys:

scvi_version keeps track of the version of scvi-tools used to setup the AnnData Object.

model_name and setup_args keep track of the model and arguments used to run setup_anndata(). These fields are optional, since the AnnDataManager can also be created outside of a setup_anndata() function.

field_registries is dictionary which maps registry keys (e.g. batch, labels) to additional field-specific information.

Within each field registry, there the following three keys:

data_registry contains the location of data to load. This is what is used by the DataLoaders to iterate over the AnnData.

state_registry contains any state (e.g. categorical mappings for batch) relevant to the field during register_field().

summary_stats contains summary statistics relevant to the field.

Here we construct an AnnDataManager and create a registry via register_fields. In the next section, we will breakdown how the registry is populated as a function of the AnnDataFields. We can visualize the contents of the registry via the function view_registry().

The above summary incorporates all three of the components making up each field registry as mentioned before.

First, lets turn our attention to the data_registry.

This is used by the AnnDataLoader during training to

Access the correct “slots” of AnnData

Minibatch the data, while optionally densifying sparse-formatted data

Each key of the data_registry is the name of tensor and is used to retreive the data from the dataloader output.

All the data registered via register_fields() have registry keys associated with them, as defined in the AnnDataField class.

The value of each key in the data_registry is a dictionary with two keys: attr_name and attr_key.

attr_name is the attribute of adata to load data from eg. obs, obsm, layers.

attr_key is the key of the attribute to access the data.

For example, based off the following data_registry, batch information is loaded from adata.obs['_scvi_batch'] and will be accessible via batch.

While the data registry dictionary is stored within the registry, the AnnDataManager provides a helper method, adata_manager.data_registry, which coalesces the full data registry across each of the fields. This helper method additionally wraps the dictionary in a custom attrdict class which allows dictionary access via dot notation (e.g. data_registry.batch.attr_name).

During the data registration process, we also keep track of additional information from the registration process, necessary for model initialization or downstream functionality. For example, for the batch field, scvi-tools keeps track of the location of the original data as well as the categorical to integer mappings.

The batch state registry holds the following two keys:

original_key is the original key passed in by the user to load the data.

categorical_mapping is the categorical to integer mapping of the data. The index of the category is its corresponding integer representation.

We can access a state registry via the function AnnDataManager.get_state_registry() which takes a registry key.

Lastly, we have the summary stats dictionary which is a dictionary meant to store summary statistics frequently used in models, to avoid redundancy and for summarization in view_registry(). Like the other two components, the AnnDataManager has a helper method in the form of the property adata_manager.summary_stats.

Now that we have gone over the registered state of an AnnDataManager, we can go over how the underlying logic is organized.

While the AnnDataManager provides the main interface to the data registration components, the logic specific to each field is encapsulated in AnnDataField classes (any child class of BaseAnnDataField).

An AnnDataField class contains four main functions to be implemented:

register_field sets up the relevant field on the AnnData object and returns the state registry for this field.

validate_field is a function called before register_field. E.g. checks if the data field is present on the AnnData object.

transfer_field is a function similar to register_field, but additionally takes a source state_registry which can modify the behavior of registration. E.g. for categorical fields we may want to maintain the source categories and append any additional categories on the target AnnData object for downstream transfer learning.

get_summary_stats is a function that takes a state_registry and outputs the summary stat dictionary. Note, this means the summary statistics must be a function of what is stored in state_registry.

Together, the set of AnnDataFields produces the registry detailed in part 1.

Notice how in this case the batch field’s register_field() function adds an additional .obs field that stores an encoded version of the adata.obs['batch'] column. The categorical mapping array order corresponds to the integer encoding of the category.

Adding data inplace to an AnnData object should be done with care. Most fields do not add any data; however, for categorical data it is faster to encode the categories inplace instead of on-the-fly during data loading.

adata_manager.transfer_fields() can be used to produce a new AnnDataManager for a target AnnData object that follows the same structure as the original AnnData. This can be useful in models that are trained with an AnnData object, then used to make predictions on new query data. Under the hood, this calls the transfer_field() function of each field in the AnnDataManager.

In the example below, we try to transfer the batch field onto a new AnnData object with an extra batch category. In this case, the CategoricalObsField.transfer_field() function is parameterized with a extend_categories kwarg which, when True, will extend the batch category set as necessary. If marked extend_categories=False, transfer_field() will raise an error, which may be desired behavior in cases where we want to ensure that query data does not contain any batch categories missing from the train data.

AnnDataLoader is the base dataloader for scvi-tools. In this section we show how the data registered is loaded by AnnDataLoader.

Parameters of AnnDataLoader:

adata_manager: AnnDataManager object to load data from.

shuffle: if True will shuffle the data beforehand.

indices: can provide a subset of indices to load from (Useful when doing train/test splits).

data_and_attributes: a dictionary where the key corresponds to its key in the data_registry and the value is the numpy data type. By default, all data is passed to the model as np.float32.

data_loader_kwargs: additional arguments from torch.utils.data.DataLoader.

First, we construct an AnnDataLoader and get the first batch. Then we will enumerate all the values in the batch. The variable data_batch contains the first batch of data. It is a dictionary whose values are the tensors registered in the previous section via register_fields().

Notice that the keys in data_batch are the same as the keys in the data_registry.

If we look at the labels for the first batch from the data loader, it corresponds to the labels of the first 10 cells of our AnnData.

By default, all the data loaded in scvi-tools is np.float32. If you wish to load as a different datatype, you can pass in a dictionary where the key corresponds to a key in the data registry and the value is the datatype.

In the following snippet, we load some continuous data as np.float64 and integer data as np.long32.

To specify the datatype of each key, we can use the data_and_attributes parameter of AnnDataLoader. Here we make make X an np.long and our cat_covs an np.float64, but keep everything else as np.float32.

Finally, if the data_and_attributes parameter is used, it will only load the keys of the passed in dictionary. For example, if the only key in the dictionary passed in to data_and_attributes is X, the data loader will only load X.

Below we demonstrate a toy use case where we can take advantage of the AnnDataLoader to minibatch data from our AnnData object into a model. In this example, we train a simple linear regression model.

The DataLoader will not move data to a device (e.g., GPU). This is the responsibility of the user. Alternatively, frameworks like PyTorch Lightning will do this autmoatically for users.

Scvi-tools models produce an AnnDataManager instance in the setup_anndata() function for the purpose of data registration.

setup_anndata() is used to setup data fields specific to each model.

Here we will go over the parameters of one instance of a setup_anndata() method, scvi.model.SCVI.setup_anndata():

adata is the input AnnData object.

layer is the key in adata.layers to use for the input data matrix. By default, this is None and the input data matrix will be pulled from adata.X.

batch_key is the key in adata.obs for batch information. If this is None, will assume that all the data is the same batch.

labels_key is the key in adata.obs for label information. If this is None, will assume that all the data has the same label.

size_factor_key is the key in adata.obs that optionally stores size factors for computing the likelihood. If this is None, the library size is used to compute the size factor.

categorical_covariate_keys is a list of keys in adata.obs for categorical covariates.

continuous_covariate_key is a list of keys in adata.obs for continuous covariates.

For all categorical data (batch, labels, categorical covariates), scvi will automatically compute a mapping from values to integers. Eg. ['a','b','c','a'] will become [0,1,2,0].

For data fields registered with scvi.model.SCVI.setup_anndata(), scvi will copy the data to a seperate field in the anndata.

batch_key is copied to scvi.obs['_scvi_batch'] with its integer encoding

labels_key is copied to scvi.obs['_scvi_labels'] with its integer encoding

keys in categorical_covariate_keys are concatenated and saved as a pandas DataFrame and stored in adata.obsm['_scvi_extra_categorical_covs'] with its integer encoding.

keys in continuous_covariate_keys are concatenated and saved as a pandas DataFrame and stored in adata.obsm['_scvi_extra_continuous_covs']

In the following code, we first format an example AnnData Object to setup for scvi-tools, then call scvi.model.SCVI.setup_anndata() to register all the tensors we want to load to the model during training. For our example AnnData Object, we build off the synthetic_iid() dataset, copy X to a layer, and add continuous and categorical covariates to the AnnData.

Under the hood, this method creates an AnnDataManager instance and stores it in a model-specific manager store until a model is initialized with the same AnnData object. We can visualize the resulting registry via view_anndata_setup(). This calls view_registry() under the hood.

Each model defines a set of appropriate AnnDataFields and orchestrates calls to these functions and stores the resulting registry as an instance variable. As mentioned before, the AnnDataManager is constructed during setup_anndata() and retrieved during model initialization.

Here we have an abbreviated version of a setup_anndata() implementation for a model that only takes a layer kwarg and a batch_key:

The setup_anndata() function itself is quite simple since any complexity in preprocessing is contained within the AnnDataField functions. By factorizing the preprocessing steps into each subclass, model developers can easily extend and reuse logic across models and fields.

In SCVI, custom dataloaders allow you to create a tailored data pipeline that can handle unique formats or complex datasets not covered by the default loaders. A custom dataloader can be useful when you have a specific structure for your data or need to preprocess it in a particular way before feeding it into the model, in order to gain some advantage. See more here

In SCVI-tools a custom dataloader class is a LightningDataModule inherited class which should create batches of data from an external source and feed them into a scvi pytorch model during training and inference.

Beucase it is tailored made for a specific data source, custom dataloders differ from each other. Nevertheless, there are some common bulding blocks that are required in order to create it:

a ‘linkage’ to the data source that the custom data loder need to query from.

batch_key is the key for batch information.

labels_key is the key for label information.

unlabeled_category is the key for the unlabeled groyp information.

train_dataloader a function to create a training set pytorch Dataloder

val_dataloader a function to create a validation set pytorch Dataloder

registry its the manual implementaion of the scvi tools registry as a dict filled with information taken from the datamodule itself. Note that each datamodule will have its own registry implementation and also it should be extended to work with other models (currently only SCVI and SCANVI are supported, but it should be generic enough to work with any model)

Constructing a probabilistic module

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
data_registry
```

Example 2 (unknown):
```unknown
state_registry
```

Example 3 (unknown):
```unknown
summary_stats
```

Example 4 (unknown):
```unknown
AnnDataField
```

Example 5 (unknown):
```unknown
AnnDataManager
```

Example 6 (unknown):
```unknown
AnnDataLoader()
```

Example 7 (unknown):
```unknown
setup_anndata()
```

Example 8 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 9 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 10 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 11 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 12 (python):
```python
import numpy as np
import scvi
import torch.nn
from scvi.data import AnnDataManager
from scvi.data.fields import CategoricalObsField, LayerField
from scvi.dataloaders import AnnDataLoader
```

Example 13 (python):
```python
import numpy as np
import scvi
import torch.nn
from scvi.data import AnnDataManager
from scvi.data.fields import CategoricalObsField, LayerField
from scvi.dataloaders import AnnDataLoader
```

Example 14 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 15 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 16 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 17 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 18 (unknown):
```unknown
setup_anndata()
```

Example 19 (unknown):
```unknown
AnnDataManager
```

Example 20 (unknown):
```unknown
AnnDataManager
```

Example 21 (python):
```python
adata_manager.registry
```

Example 22 (unknown):
```unknown
scvi_version
```

Example 23 (unknown):
```unknown
setup_anndata()
```

Example 24 (unknown):
```unknown
AnnDataManager
```

Example 25 (unknown):
```unknown
setup_anndata()
```

Example 26 (unknown):
```unknown
field_registries
```

Example 27 (unknown):
```unknown
data_registry
```

Example 28 (unknown):
```unknown
state_registry
```

Example 29 (unknown):
```unknown
register_field()
```

Example 30 (unknown):
```unknown
summary_stats
```

Example 31 (unknown):
```unknown
AnnDataManager
```

Example 32 (unknown):
```unknown
register_fields
```

Example 33 (unknown):
```unknown
AnnDataFields
```

Example 34 (unknown):
```unknown
view_registry()
```

Example 35 (python):
```python
adata = scvi.data.synthetic_iid()

anndata_fields = [
    LayerField(registry_key="x", layer=None, is_count_data=True),
    CategoricalObsField(registry_key="batch", attr_key="batch"),
]
adata_manager = AnnDataManager(fields=anndata_fields)
adata_manager.register_fields(adata)
print(adata_manager.registry.keys())
```

Example 36 (python):
```python
adata = scvi.data.synthetic_iid()

anndata_fields = [
    LayerField(registry_key="x", layer=None, is_count_data=True),
    CategoricalObsField(registry_key="batch", attr_key="batch"),
]
adata_manager = AnnDataManager(fields=anndata_fields)
adata_manager.register_fields(adata)
print(adata_manager.registry.keys())
```

Example 37 (unknown):
```unknown
dict_keys(['scvi_version', 'model_name', 'setup_args', 'field_registries', '_scvi_uuid'])
```

Example 38 (unknown):
```unknown
dict_keys(['scvi_version', 'model_name', 'setup_args', 'field_registries', '_scvi_uuid'])
```

Example 39 (python):
```python
adata_manager.view_registry()
```

Example 40 (python):
```python
adata_manager.view_registry()
```

Example 41 (unknown):
```unknown
Anndata setup with scvi-tools version 1.2.0.
```

Example 42 (unknown):
```unknown
Summary Statistics     
┏━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃ Summary Stat Key ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│     n_batch      │   2   │
│       n_x        │  100  │
└──────────────────┴───────┘
```

Example 43 (python):
```python
Data Registry               
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃   scvi-tools Location    ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│    batch     │ adata.obs['_scvi_batch'] │
│      x       │         adata.X          │
└──────────────┴──────────────────────────┘
```

Example 44 (python):
```python
batch State Registry                   
┏━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃  Source Location   ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['batch'] │  batch_0   │          0          │
│                    │  batch_1   │          1          │
└────────────────────┴────────────┴─────────────────────┘
```

Example 45 (unknown):
```unknown
data_registry
```

Example 46 (unknown):
```unknown
AnnDataLoader
```

Example 47 (unknown):
```unknown
data_registry
```

Example 48 (unknown):
```unknown
register_fields()
```

Example 49 (unknown):
```unknown
AnnDataField
```

Example 50 (unknown):
```unknown
data_registry
```

Example 51 (python):
```python
adata.obs['_scvi_batch']
```

Example 52 (unknown):
```unknown
AnnDataManager
```

Example 53 (python):
```python
adata_manager.data_registry
```

Example 54 (unknown):
```unknown
data_registry.batch.attr_name
```

Example 55 (python):
```python
data_registry = adata_manager.data_registry
data_registry
```

Example 56 (python):
```python
data_registry = adata_manager.data_registry
data_registry
```

Example 57 (unknown):
```unknown
batch:
  attr_key: _scvi_batch
  attr_name: obs
x:
  attr_key: null
  attr_name: X
```

Example 58 (unknown):
```unknown
batch:
  attr_key: _scvi_batch
  attr_name: obs
x:
  attr_key: null
  attr_name: X
```

Example 59 (python):
```python
print(data_registry["batch"])
print(data_registry.batch.attr_key)
```

Example 60 (python):
```python
print(data_registry["batch"])
print(data_registry.batch.attr_key)
```

Example 61 (unknown):
```unknown
attr_key: _scvi_batch
attr_name: obs

_scvi_batch
```

Example 62 (unknown):
```unknown
attr_key: _scvi_batch
attr_name: obs

_scvi_batch
```

Example 63 (unknown):
```unknown
original_key
```

Example 64 (unknown):
```unknown
categorical_mapping
```

Example 65 (unknown):
```unknown
AnnDataManager.get_state_registry()
```

Example 66 (python):
```python
batch_state_registry = adata_manager.get_state_registry("batch")
print(batch_state_registry.keys())

print(f"Categorical mapping: {batch_state_registry.categorical_mapping}")
print(f"Original key: {batch_state_registry.original_key}")
```

Example 67 (python):
```python
batch_state_registry = adata_manager.get_state_registry("batch")
print(batch_state_registry.keys())

print(f"Categorical mapping: {batch_state_registry.categorical_mapping}")
print(f"Original key: {batch_state_registry.original_key}")
```

Example 68 (unknown):
```unknown
['categorical_mapping', 'original_key']
Categorical mapping: ['batch_0' 'batch_1']
Original key: batch
```

Example 69 (unknown):
```unknown
['categorical_mapping', 'original_key']
Categorical mapping: ['batch_0' 'batch_1']
Original key: batch
```

Example 70 (unknown):
```unknown
view_registry()
```

Example 71 (unknown):
```unknown
AnnDataManager
```

Example 72 (python):
```python
adata_manager.summary_stats
```

Example 73 (python):
```python
adata_manager.summary_stats
```

Example 74 (python):
```python
adata_manager.summary_stats
```

Example 75 (unknown):
```unknown
n_batch: 2
n_x: 100
```

Example 76 (unknown):
```unknown
n_batch: 2
n_x: 100
```

Example 77 (unknown):
```unknown
AnnDataManager
```

Example 78 (unknown):
```unknown
AnnDataManager
```

Example 79 (unknown):
```unknown
AnnDataField
```

Example 80 (unknown):
```unknown
BaseAnnDataField
```

Example 81 (unknown):
```unknown
AnnDataField
```

Example 82 (unknown):
```unknown
register_field
```

Example 83 (unknown):
```unknown
validate_field
```

Example 84 (unknown):
```unknown
register_field
```

Example 85 (unknown):
```unknown
transfer_field
```

Example 86 (unknown):
```unknown
register_field
```

Example 87 (unknown):
```unknown
state_registry
```

Example 88 (unknown):
```unknown
get_summary_stats
```

Example 89 (unknown):
```unknown
state_registry
```

Example 90 (unknown):
```unknown
state_registry
```

Example 91 (unknown):
```unknown
AnnDataField
```

Example 92 (python):
```python
print(adata_manager.fields)
```

Example 93 (python):
```python
print(adata_manager.fields)
```

Example 94 (unknown):
```unknown
[<scvi.data.fields._layer_field.LayerField object at 0x74b0421e72f0>, <scvi.data.fields._dataframe_field.CategoricalObsField object at 0x74adf7f5fd70>]
```

Example 95 (unknown):
```unknown
[<scvi.data.fields._layer_field.LayerField object at 0x74b0421e72f0>, <scvi.data.fields._dataframe_field.CategoricalObsField object at 0x74adf7f5fd70>]
```

Example 96 (python):
```python
adata2 = scvi.data.synthetic_iid()
batch_field = adata_manager.fields[1]
print("Before register_field:")
print(adata2)
print()

batch_state_registry = batch_field.register_field(adata2)
print("After register_field:")
print(adata2)
print()
print(f"State registry: {batch_state_registry}")
```

Example 97 (python):
```python
adata2 = scvi.data.synthetic_iid()
batch_field = adata_manager.fields[1]
print("Before register_field:")
print(adata2)
print()

batch_state_registry = batch_field.register_field(adata2)
print("After register_field:")
print(adata2)
print()
print(f"State registry: {batch_state_registry}")
```

Example 98 (unknown):
```unknown
Before register_field:
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels'
    uns: 'protein_names'
    obsm: 'protein_expression', 'accessibility'

After register_field:
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels', '_scvi_batch'
    uns: 'protein_names'
    obsm: 'protein_expression', 'accessibility'

State registry: {'categorical_mapping': array(['batch_0', 'batch_1'], dtype=object), 'original_key': 'batch'}
```

Example 99 (unknown):
```unknown
Before register_field:
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels'
    uns: 'protein_names'
    obsm: 'protein_expression', 'accessibility'

After register_field:
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels', '_scvi_batch'
    uns: 'protein_names'
    obsm: 'protein_expression', 'accessibility'

State registry: {'categorical_mapping': array(['batch_0', 'batch_1'], dtype=object), 'original_key': 'batch'}
```

Example 100 (unknown):
```unknown
register_field()
```

Example 101 (python):
```python
adata.obs['batch']
```

Example 102 (python):
```python
adata_manager.transfer_fields()
```

Example 103 (unknown):
```unknown
AnnDataManager
```

Example 104 (unknown):
```unknown
transfer_field()
```

Example 105 (unknown):
```unknown
AnnDataManager
```

Example 106 (unknown):
```unknown
CategoricalObsField.transfer_field()
```

Example 107 (unknown):
```unknown
extend_categories
```

Example 108 (unknown):
```unknown
extend_categories=False
```

Example 109 (unknown):
```unknown
transfer_field()
```

Example 110 (python):
```python
adata3 = scvi.data.synthetic_iid(n_batches=3)
try:
    adata_manager.transfer_fields(adata_target=adata3)
except ValueError as e:
    print(e)  # Errors due to additional batch_2 category absent from adata_manager.adata
```

Example 111 (python):
```python
adata3 = scvi.data.synthetic_iid(n_batches=3)
try:
    adata_manager.transfer_fields(adata_target=adata3)
except ValueError as e:
    print(e)  # Errors due to additional batch_2 category absent from adata_manager.adata
```

Example 112 (unknown):
```unknown
Category batch_2 not found in source registry. Cannot transfer setup without `extend_categories = True`.
```

Example 113 (unknown):
```unknown
Category batch_2 not found in source registry. Cannot transfer setup without `extend_categories = True`.
```

Example 114 (python):
```python
adata3_manager = adata_manager.transfer_fields(adata_target=adata3, extend_categories=True)
adata3_manager.view_registry()  # batch_2 appended to the batch category mapping
```

Example 115 (python):
```python
adata3_manager = adata_manager.transfer_fields(adata_target=adata3, extend_categories=True)
adata3_manager.view_registry()  # batch_2 appended to the batch category mapping
```

Example 116 (unknown):
```unknown
Anndata setup with scvi-tools version 1.2.0.
```

Example 117 (unknown):
```unknown
Summary Statistics     
┏━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃ Summary Stat Key ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│     n_batch      │   3   │
│       n_x        │  100  │
└──────────────────┴───────┘
```

Example 118 (python):
```python
Data Registry               
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃   scvi-tools Location    ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│    batch     │ adata.obs['_scvi_batch'] │
│      x       │         adata.X          │
└──────────────┴──────────────────────────┘
```

Example 119 (python):
```python
batch State Registry                   
┏━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃  Source Location   ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['batch'] │  batch_0   │          0          │
│                    │  batch_1   │          1          │
│                    │  batch_2   │          2          │
└────────────────────┴────────────┴─────────────────────┘
```

Example 120 (unknown):
```unknown
AnnDataLoader
```

Example 121 (unknown):
```unknown
AnnDataLoader
```

Example 122 (unknown):
```unknown
AnnDataLoader
```

Example 123 (python):
```python
adata_manager
```

Example 124 (unknown):
```unknown
AnnDataManager
```

Example 125 (unknown):
```unknown
data_and_attributes
```

Example 126 (unknown):
```unknown
data_registry
```

Example 127 (unknown):
```unknown
data_loader_kwargs
```

Example 128 (unknown):
```unknown
torch.utils.data.DataLoader
```

Example 129 (unknown):
```unknown
AnnDataLoader
```

Example 130 (unknown):
```unknown
register_fields()
```

Example 131 (python):
```python
# initialize an AnnDataLoader which will iterate over our anndata
adl = AnnDataLoader(adata_manager, shuffle=False, batch_size=10)

# get the first batch of data
data_batch = next(iter(adl))
```

Example 132 (python):
```python
# initialize an AnnDataLoader which will iterate over our anndata
adl = AnnDataLoader(adata_manager, shuffle=False, batch_size=10)

# get the first batch of data
data_batch = next(iter(adl))
```

Example 133 (unknown):
```unknown
data_registry
```

Example 134 (python):
```python
print("data_batch_keys:")
print(data_batch.keys())
```

Example 135 (python):
```python
print("data_batch_keys:")
print(data_batch.keys())
```

Example 136 (unknown):
```unknown
data_batch_keys:
dict_keys(['batch', 'x'])
```

Example 137 (unknown):
```unknown
data_batch_keys:
dict_keys(['batch', 'x'])
```

Example 138 (python):
```python
adata_manager.data_registry.keys()
```

Example 139 (python):
```python
adata_manager.data_registry.keys()
```

Example 140 (unknown):
```unknown
['batch', 'x']
```

Example 141 (unknown):
```unknown
['batch', 'x']
```

Example 142 (python):
```python
adata.obs["batch"][:10]
```

Example 143 (python):
```python
adata.obs["batch"][:10]
```

Example 144 (unknown):
```unknown
0    batch_0
1    batch_0
2    batch_0
3    batch_0
4    batch_0
5    batch_0
6    batch_0
7    batch_0
8    batch_0
9    batch_0
Name: batch, dtype: category
Categories (2, object): ['batch_0', 'batch_1']
```

Example 145 (unknown):
```unknown
0    batch_0
1    batch_0
2    batch_0
3    batch_0
4    batch_0
5    batch_0
6    batch_0
7    batch_0
8    batch_0
9    batch_0
Name: batch, dtype: category
Categories (2, object): ['batch_0', 'batch_1']
```

Example 146 (unknown):
```unknown
# CategoricalObsField.register_field() automatically encoded the categorical labels as integers
data_batch["batch"]
```

Example 147 (unknown):
```unknown
# CategoricalObsField.register_field() automatically encoded the categorical labels as integers
data_batch["batch"]
```

Example 148 (unknown):
```unknown
tensor([[0],
        [0],
        [0],
        [0],
        [0],
        [0],
        [0],
        [0],
        [0],
        [0]])
```

Example 149 (unknown):
```unknown
tensor([[0],
        [0],
        [0],
        [0],
        [0],
        [0],
        [0],
        [0],
        [0],
        [0]])
```

Example 150 (python):
```python
print(data_batch["x"].shape)  # shape is batch_size x n_genes
print(data_batch["batch"].shape)  # shape is batch_size x 1
```

Example 151 (python):
```python
print(data_batch["x"].shape)  # shape is batch_size x n_genes
print(data_batch["batch"].shape)  # shape is batch_size x 1
```

Example 152 (unknown):
```unknown
torch.Size([10, 100])
torch.Size([10, 1])
```

Example 153 (unknown):
```unknown
torch.Size([10, 100])
torch.Size([10, 1])
```

Example 154 (python):
```python
adl = AnnDataLoader(adata_manager, shuffle=False, batch_size=10)
data_batch = next(iter(adl))

# by default data has the dtype np.float32
print(data_batch["x"].dtype)
print(data_batch["batch"].dtype)
```

Example 155 (python):
```python
adl = AnnDataLoader(adata_manager, shuffle=False, batch_size=10)
data_batch = next(iter(adl))

# by default data has the dtype np.float32
print(data_batch["x"].dtype)
print(data_batch["batch"].dtype)
```

Example 156 (unknown):
```unknown
torch.float32
torch.int64
```

Example 157 (unknown):
```unknown
torch.float32
torch.int64
```

Example 158 (unknown):
```unknown
data_batch.keys()
```

Example 159 (unknown):
```unknown
data_batch.keys()
```

Example 160 (unknown):
```unknown
dict_keys(['batch', 'x'])
```

Example 161 (unknown):
```unknown
dict_keys(['batch', 'x'])
```

Example 162 (unknown):
```unknown
data_and_attributes
```

Example 163 (python):
```python
# the keys of data_and_attributes should correspond to keys in the data registry
data_registry_keys = adata_manager.data_registry.keys()
print("Data Registry keys:", data_registry_keys)
```

Example 164 (python):
```python
# the keys of data_and_attributes should correspond to keys in the data registry
data_registry_keys = adata_manager.data_registry.keys()
print("Data Registry keys:", data_registry_keys)
```

Example 165 (unknown):
```unknown
Data Registry keys: ['batch', 'x']
```

Example 166 (unknown):
```unknown
Data Registry keys: ['batch', 'x']
```

Example 167 (python):
```python
data_and_attributes = {}
for key in data_registry_keys:
    if key == "x":
        data_and_attributes[key] = np.int64
    else:
        data_and_attributes[key] = np.float32
print(data_and_attributes)
```

Example 168 (python):
```python
data_and_attributes = {}
for key in data_registry_keys:
    if key == "x":
        data_and_attributes[key] = np.int64
    else:
        data_and_attributes[key] = np.float32
print(data_and_attributes)
```

Example 169 (python):
```python
{'batch': <class 'numpy.float32'>, 'x': <class 'numpy.int64'>}
```

Example 170 (python):
```python
{'batch': <class 'numpy.float32'>, 'x': <class 'numpy.int64'>}
```

Example 171 (python):
```python
adl = AnnDataLoader(
    adata_manager, shuffle=False, batch_size=10, data_and_attributes=data_and_attributes
)
data_batch = next(tensors for tensors in adl)

# by default data has the dtype np.float32
print(data_batch["x"].dtype)
print(data_batch["batch"].dtype)
```

Example 172 (python):
```python
adl = AnnDataLoader(
    adata_manager, shuffle=False, batch_size=10, data_and_attributes=data_and_attributes
)
data_batch = next(tensors for tensors in adl)

# by default data has the dtype np.float32
print(data_batch["x"].dtype)
print(data_batch["batch"].dtype)
```

Example 173 (unknown):
```unknown
torch.int64
torch.float32
```

Example 174 (unknown):
```unknown
torch.int64
torch.float32
```

Example 175 (unknown):
```unknown
data_and_attributes
```

Example 176 (unknown):
```unknown
data_and_attributes
```

Example 177 (python):
```python
data_and_attributes = {"x": float}
adl = AnnDataLoader(
    adata_manager, shuffle=False, batch_size=10, data_and_attributes=data_and_attributes
)
data_batch = next(iter(adl))

print(data_batch.keys())
```

Example 178 (python):
```python
data_and_attributes = {"x": float}
adl = AnnDataLoader(
    adata_manager, shuffle=False, batch_size=10, data_and_attributes=data_and_attributes
)
data_batch = next(iter(adl))

print(data_batch.keys())
```

Example 179 (unknown):
```unknown
dict_keys(['x'])
```

Example 180 (unknown):
```unknown
dict_keys(['x'])
```

Example 181 (unknown):
```unknown
AnnDataLoader
```

Example 182 (python):
```python
# Initialize synthetic_iid data and register with an AnnDataManager
n_genes, n_labels = 10, 3
adata = scvi.data.synthetic_iid(n_genes=n_genes, n_labels=n_labels)
anndata_fields = [
    LayerField(registry_key="x", layer=None, is_count_data=True),
    CategoricalObsField(registry_key="labels", attr_key="labels"),
]
adata_manager = AnnDataManager(fields=anndata_fields)
adata_manager.register_fields(adata)

# Regression model
linear_reg_model = torch.nn.Linear(n_genes, 1)

# Define loss and optimize
loss_fn = torch.nn.MSELoss(reduction="sum")
optim = torch.optim.Adam(linear_reg_model.parameters(), lr=0.05)


def train(x, labels):
    labels = labels.float()
    # run the model forward on the data
    label_pred = linear_reg_model(x).squeeze(-1)
    # calculate the mse loss
    loss = loss_fn(label_pred, labels.squeeze())
    # initialize gradients to zero
    optim.zero_grad()
    # backpropagate
    loss.backward()
    # take a gradient step
    optim.step()
    return loss


# Create AnnDataLoader
# drop a minibatch if it has 3 or fewer observations
data_loader = AnnDataLoader(
    adata_manager,
    batch_size=128,
    shuffle=True,
)

for i in range(5):
    for data in data_loader:
        loss = train(data["x"], data["labels"])
    print(f"[iteration {i + 1}] loss: {loss.item()}")
```

Example 183 (python):
```python
# Initialize synthetic_iid data and register with an AnnDataManager
n_genes, n_labels = 10, 3
adata = scvi.data.synthetic_iid(n_genes=n_genes, n_labels=n_labels)
anndata_fields = [
    LayerField(registry_key="x", layer=None, is_count_data=True),
    CategoricalObsField(registry_key="labels", attr_key="labels"),
]
adata_manager = AnnDataManager(fields=anndata_fields)
adata_manager.register_fields(adata)

# Regression model
linear_reg_model = torch.nn.Linear(n_genes, 1)

# Define loss and optimize
loss_fn = torch.nn.MSELoss(reduction="sum")
optim = torch.optim.Adam(linear_reg_model.parameters(), lr=0.05)


def train(x, labels):
    labels = labels.float()
    # run the model forward on the data
    label_pred = linear_reg_model(x).squeeze(-1)
    # calculate the mse loss
    loss = loss_fn(label_pred, labels.squeeze())
    # initialize gradients to zero
    optim.zero_grad()
    # backpropagate
    loss.backward()
    # take a gradient step
    optim.step()
    return loss


# Create AnnDataLoader
# drop a minibatch if it has 3 or fewer observations
data_loader = AnnDataLoader(
    adata_manager,
    batch_size=128,
    shuffle=True,
)

for i in range(5):
    for data in data_loader:
        loss = train(data["x"], data["labels"])
    print(f"[iteration {i + 1}] loss: {loss.item()}")
```

Example 184 (unknown):
```unknown
[iteration 1] loss: 338.4956970214844
[iteration 2] loss: 94.9266357421875
[iteration 3] loss: 101.34790802001953
[iteration 4] loss: 73.22296142578125
[iteration 5] loss: 10.789596557617188
```

Example 185 (unknown):
```unknown
[iteration 1] loss: 338.4956970214844
[iteration 2] loss: 94.9266357421875
[iteration 3] loss: 101.34790802001953
[iteration 4] loss: 73.22296142578125
[iteration 5] loss: 10.789596557617188
```

Example 186 (unknown):
```unknown
AnnDataManager
```

Example 187 (unknown):
```unknown
setup_anndata()
```

Example 188 (unknown):
```unknown
setup_anndata()
```

Example 189 (unknown):
```unknown
setup_anndata()
```

Example 190 (unknown):
```unknown
scvi.model.SCVI.setup_anndata()
```

Example 191 (python):
```python
adata.layers
```

Example 192 (unknown):
```unknown
size_factor_key
```

Example 193 (unknown):
```unknown
categorical_covariate_keys
```

Example 194 (unknown):
```unknown
continuous_covariate_key
```

Example 195 (unknown):
```unknown
['a','b','c','a']
```

Example 196 (unknown):
```unknown
scvi.model.SCVI.setup_anndata()
```

Example 197 (unknown):
```unknown
scvi.obs['_scvi_batch']
```

Example 198 (unknown):
```unknown
scvi.obs['_scvi_labels']
```

Example 199 (unknown):
```unknown
categorical_covariate_keys
```

Example 200 (python):
```python
adata.obsm['_scvi_extra_categorical_covs']
```

Example 201 (unknown):
```unknown
continuous_covariate_keys
```

Example 202 (python):
```python
adata.obsm['_scvi_extra_continuous_covs']
```

Example 203 (unknown):
```unknown
scvi.model.SCVI.setup_anndata()
```

Example 204 (unknown):
```unknown
synthetic_iid()
```

Example 205 (python):
```python
adata = scvi.data.synthetic_iid()
adata.layers["raw_counts"] = adata.X.copy()
adata.obs["my_categorical_covariate"] = ["A"] * 200 + ["B"] * 200
adata.obs["my_continuous_covariate"] = np.random.randint(0, 100, 400)
print(adata)
```

Example 206 (python):
```python
adata = scvi.data.synthetic_iid()
adata.layers["raw_counts"] = adata.X.copy()
adata.obs["my_categorical_covariate"] = ["A"] * 200 + ["B"] * 200
adata.obs["my_continuous_covariate"] = np.random.randint(0, 100, 400)
print(adata)
```

Example 207 (unknown):
```unknown
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels', 'my_categorical_covariate', 'my_continuous_covariate'
    uns: 'protein_names'
    obsm: 'protein_expression', 'accessibility'
    layers: 'raw_counts'
```

Example 208 (unknown):
```unknown
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels', 'my_categorical_covariate', 'my_continuous_covariate'
    uns: 'protein_names'
    obsm: 'protein_expression', 'accessibility'
    layers: 'raw_counts'
```

Example 209 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata,
    batch_key="batch",
    labels_key="labels",
    layer="raw_counts",
    categorical_covariate_keys=["my_categorical_covariate"],
    continuous_covariate_keys=["my_continuous_covariate"],
)
```

Example 210 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata,
    batch_key="batch",
    labels_key="labels",
    layer="raw_counts",
    categorical_covariate_keys=["my_categorical_covariate"],
    continuous_covariate_keys=["my_continuous_covariate"],
)
```

Example 211 (unknown):
```unknown
AnnDataManager
```

Example 212 (unknown):
```unknown
view_anndata_setup()
```

Example 213 (unknown):
```unknown
view_registry()
```

Example 214 (python):
```python
model = scvi.model.SCVI(adata)
model.view_anndata_setup()
```

Example 215 (python):
```python
model = scvi.model.SCVI(adata)
model.view_anndata_setup()
```

Example 216 (unknown):
```unknown
Anndata setup with scvi-tools version 1.2.0.
```

Example 217 (unknown):
```unknown
Setup via `SCVI.setup_anndata` with arguments:
```

Example 218 (unknown):
```unknown
{
│   'layer': 'raw_counts',
│   'batch_key': 'batch',
│   'labels_key': 'labels',
│   'size_factor_key': None,
│   'categorical_covariate_keys': ['my_categorical_covariate'],
│   'continuous_covariate_keys': ['my_continuous_covariate']
}
```

Example 219 (unknown):
```unknown
Summary Statistics         
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃     Summary Stat Key     ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│         n_batch          │   2   │
│         n_cells          │  400  │
│ n_extra_categorical_covs │   1   │
│ n_extra_continuous_covs  │   1   │
│         n_labels         │   3   │
│          n_vars          │  100  │
└──────────────────────────┴───────┘
```

Example 220 (python):
```python
Data Registry                             
┏━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃      Registry Key      ┃            scvi-tools Location             ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│           X            │         adata.layers['raw_counts']         │
│         batch          │          adata.obs['_scvi_batch']          │
│ extra_categorical_covs │ adata.obsm['_scvi_extra_categorical_covs'] │
│ extra_continuous_covs  │ adata.obsm['_scvi_extra_continuous_covs']  │
│         labels         │         adata.obs['_scvi_labels']          │
└────────────────────────┴────────────────────────────────────────────┘
```

Example 221 (python):
```python
batch State Registry                   
┏━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃  Source Location   ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['batch'] │  batch_0   │          0          │
│                    │  batch_1   │          1          │
└────────────────────┴────────────┴─────────────────────┘
```

Example 222 (python):
```python
labels State Registry                   
┏━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃   Source Location   ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['labels'] │  label_0   │          0          │
│                     │  label_1   │          1          │
│                     │  label_2   │          2          │
└─────────────────────┴────────────┴─────────────────────┘
```

Example 223 (python):
```python
extra_categorical_covs State Registry                    
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃            Source Location            ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['my_categorical_covariate'] │     A      │          0          │
│                                       │     B      │          1          │
│                                       │            │                     │
└───────────────────────────────────────┴────────────┴─────────────────────┘
```

Example 224 (python):
```python
extra_continuous_covs State Registry  
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃           Source Location            ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['my_continuous_covariate'] │
└──────────────────────────────────────┘
```

Example 225 (unknown):
```unknown
AnnDataField
```

Example 226 (unknown):
```unknown
AnnDataManager
```

Example 227 (unknown):
```unknown
setup_anndata()
```

Example 228 (unknown):
```unknown
setup_anndata()
```

Example 229 (python):
```python
@classmethod
def setup_anndata(
    cls,
    adata: AnnData,
    layer: Optional[str] = None,
    batch_key: Optional[str] = None,
    **kwargs,  # Used when loading a model with a new AnnData object.
):
    setup_method_args = cls._get_setup_method_args(
        **locals()
    )  # Used for saving/loading purposes.
    anndata_fields = [
        LayerField(REGISTRY_KEYS.X_KEY, layer, is_count_data=True),
        CategoricalObsField(REGISTRY_KEYS.BATCH_KEY, batch_key),
    ]
    adata_manager = AnnDataManager(
        fields=anndata_fields, setup_method_args=setup_method_args
    )
    adata_manager.register_fields(adata, **kwargs)
    cls.register_manager(
        adata_manager
    )  # Stores the AnnDataManager in a class-specific manager store.
```

Example 230 (python):
```python
@classmethod
def setup_anndata(
    cls,
    adata: AnnData,
    layer: Optional[str] = None,
    batch_key: Optional[str] = None,
    **kwargs,  # Used when loading a model with a new AnnData object.
):
    setup_method_args = cls._get_setup_method_args(
        **locals()
    )  # Used for saving/loading purposes.
    anndata_fields = [
        LayerField(REGISTRY_KEYS.X_KEY, layer, is_count_data=True),
        CategoricalObsField(REGISTRY_KEYS.BATCH_KEY, batch_key),
    ]
    adata_manager = AnnDataManager(
        fields=anndata_fields, setup_method_args=setup_method_args
    )
    adata_manager.register_fields(adata, **kwargs)
    cls.register_manager(
        adata_manager
    )  # Stores the AnnDataManager in a class-specific manager store.
```

Example 231 (unknown):
```unknown
setup_anndata()
```

Example 232 (unknown):
```unknown
AnnDataField
```

Example 233 (unknown):
```unknown
unlabeled_category
```

Example 234 (unknown):
```unknown
train_dataloader
```

Example 235 (unknown):
```unknown
val_dataloader
```

---

## scvi.utils.setup_anndata_dsp — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.utils.setup_anndata_dsp.html

**Contents:**
- scvi.utils.setup_anndata_dsp
- Contents
- scvi.utils.setup_anndata_dsp#

Class that is intended to process docstrings.

It is, but only to minor extends, inspired by the matplotlib.docstring.Substitution class.

Create docstring processor via:

And then use it as a decorator to process the docstring:

Use the get_sections() method to extract Parameter sections (or others) form the docstring for later usage (and make sure, that the docstring is dedented):

Another example uses non-dedented docstrings:

These sections must then be used with the with_indent() method to indent the inserted parameters:

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
setup_anndata_dsp
```

Example 2 (python):
```python
matplotlib.docstring.Substitution
```

Example 3 (python):
```python
>>> from docrep import DocstringProcessor
>>> d = DocstringProcessor(doc_key='My doc string')
```

Example 4 (python):
```python
>>> from docrep import DocstringProcessor
>>> d = DocstringProcessor(doc_key='My doc string')
```

Example 5 (python):
```python
>>> @d
... def doc_test():
...     '''That's %(doc_key)s'''
...     pass

>>> print(doc_test.__doc__)
That's My doc string
```

Example 6 (python):
```python
>>> @d
... def doc_test():
...     '''That's %(doc_key)s'''
...     pass

>>> print(doc_test.__doc__)
That's My doc string
```

Example 7 (unknown):
```unknown
get_sections()
```

Example 8 (python):
```python
>>> @d.get_sections(base='docstring_example',
...                 sections=['Parameters', 'Examples'])
... @d.dedent
... def doc_test(a=1, b=2):
...     '''
...     That's %(doc_key)s
...
...     Parameters
...     ----------
...     a: int, optional
...         A dummy parameter description
...     b: int, optional
...         A second dummy parameter
...
...     Examples
...     --------
...     Some dummy example doc'''
...     print(a)

>>> @d.dedent
... def second_test(a=1, b=2):
...     '''
...     My second function where I want to use the docstring from
...     above
...
...     Parameters
...     ----------
...     %(docstring_example.parameters)s
...
...     Examples
...     --------
...     %(docstring_example.examples)s'''
...     pass

>>> print(second_test.__doc__)
My second function where I want to use the docstring from
above

Parameters
----------
a: int, optional
    A dummy parameter description
b: int, optional
    A second dummy parameter

Examples
--------
Some dummy example doc
```

Example 9 (python):
```python
>>> @d.get_sections(base='docstring_example',
...                 sections=['Parameters', 'Examples'])
... @d.dedent
... def doc_test(a=1, b=2):
...     '''
...     That's %(doc_key)s
...
...     Parameters
...     ----------
...     a: int, optional
...         A dummy parameter description
...     b: int, optional
...         A second dummy parameter
...
...     Examples
...     --------
...     Some dummy example doc'''
...     print(a)

>>> @d.dedent
... def second_test(a=1, b=2):
...     '''
...     My second function where I want to use the docstring from
...     above
...
...     Parameters
...     ----------
...     %(docstring_example.parameters)s
...
...     Examples
...     --------
...     %(docstring_example.examples)s'''
...     pass

>>> print(second_test.__doc__)
My second function where I want to use the docstring from
above

Parameters
----------
a: int, optional
    A dummy parameter description
b: int, optional
    A second dummy parameter

Examples
--------
Some dummy example doc
```

Example 10 (python):
```python
>>> @d.get_sections(base='not_dedented')
... def doc_test2(a=1):
...     '''That's the summary
...
...     Parameters
...     ----------
...     a: int, optional
...         A dummy parameter description'''
...     print(a)
```

Example 11 (python):
```python
>>> @d.get_sections(base='not_dedented')
... def doc_test2(a=1):
...     '''That's the summary
...
...     Parameters
...     ----------
...     a: int, optional
...         A dummy parameter description'''
...     print(a)
```

Example 12 (unknown):
```unknown
with_indent()
```

Example 13 (python):
```python
>>> @d.with_indent(4)
... def second_test2(a=1):
...     '''
...     My second function where I want to use the docstring from
...     above
...
...     Parameters
...     ----------
...     %(not_dedented.parameters)s'''
...     pass
```

Example 14 (python):
```python
>>> @d.with_indent(4)
... def second_test2(a=1):
...     '''
...     My second function where I want to use the docstring from
...     above
...
...     Parameters
...     ----------
...     %(not_dedented.parameters)s'''
...     pass
```

Example 15 (unknown):
```unknown
setup_anndata_dsp
```

---
