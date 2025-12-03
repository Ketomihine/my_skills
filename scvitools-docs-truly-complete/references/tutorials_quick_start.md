# Scvitools-Docs-Truly-Complete - Tutorials Quick Start

**Pages:** 2

---

## Data loading and preparation — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/quick_start/data_loading.html

**Contents:**
- Data loading and preparation
- Contents
- Data loading and preparation#
- Loading data#
  - PBMC3k#
  - PBMC5k#
  - Concatenate the datasets#
- Preprocessing the data#
- Register the data with scvi-tools#
  - Basic case#
  - CITE-seq case#
    - setup_mudata#
    - setup_anndata#
  - Viewing the scvi-tools data setup#

Here we walk through the necessary steps to get your data into ready for scvi-tools.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

scvi-tools supports the AnnData data format, which also underlies Scanpy. AnnData is quite similar to other popular single cell objects like that of Seurat and SingleCellExperiment. In particular, it allows cell-level and feature-level metadata to coexist in the same data structure as the molecular counts.

It’s also now possible to automatically convert these R-based objects to AnnData within a Jupyter notebook. See the following tutorial for more information.

scvi-tools has a number of convenience methods for loading data from .csv, .loom, and .h5ad formats. To load outputs from Cell Ranger, please use Scanpy’s reading functionality.

Let us now download an AnnData object (.h5ad format) and load it using scvi-tools.

This is a fairly simple object, it just contains the count data and the ENSEMBL ids for the genes.

As another example, let’s download a dataset from 10x Genomics. This data was obtained from a CITE-seq experiment, so it also contains protein count data.

We load this data using muon, which will load a MuData object containing both the RNA and protein data.

It’s often helpful to give the gene names unique names.

Notice that the resulting AnnData has a batch key in .obs.

It is common to remove outliers, and even perform feature selection before model fitting. We prefer the Scanpy preprocessing module at this stage.

As it is popular to normalize the data for many methods, we can use Scanpy for this; however, it’s important to keep the count information intact for scvi-tools models.

Now we can proceed with common normalization methods.

We can store the normalized values in .raw to keep them safe in the event the anndata gets subsetted feature-wise.

Alternatively, we can create a new MuData object where the normalized data are another “modality”. This workflow is ideal going forward as .raw in AnnData has an akward interface.

We denote axis=-1 when creating the MuData object to denote that both the obs and var axes are aligned across modalities.

Now that we have an AnnData object, we need to alert scvi-tools of all the interesting data in our object. For example, now that we have batches in our AnnData, we can alert the models that we’d like to perform batch correction. Also, because we have the count data in a layer, we can use the layer argument.

Normally, we set up the data right before using a model, thus we would call the setup_anndata method specific to that model. However, we are not using any particular model here since we are just demonstrating data usage and handling in this tutorial. We will use the SCVI model’s setup_anndata method here and in what follows for sake of example.

As PBMC5k is a CITE-seq dataset, we can use scvi-tools to register the protein abundance. Note that totalVI is the only current model that uses the protein abundance. The usage of registered items is model specific.

We have not preprocessed the pbmc5k object, which we do recommend. However, here we show how to setup this object for totalVI.

With CITE-seq data we can use a MuData or AnnData object. In the MuData case we use the modalities argument to specify which modality contains the RNA data and which contains the protein data. The None value of the layers indicates to use .X.

Therefore in the example below, the protein data will come from the "prot" modality’s .X, and likewise the RNA data will come from the "rna" modality’s .X.

After setup_anndata or setup_mudata has been run, the adata object should not be modified. The very next step in the workflow is to initialize and train the model of interest (e.g., scVI, totalVI). If you do modify the adata, it’s ok, just run setup_anndata or setup_mudata again – and then reinitialize the model.

Introduction to scvi-tools

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
setup_mudata
```

Example 2 (unknown):
```unknown
setup_anndata
```

Example 3 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 4 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 5 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 6 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 7 (python):
```python
import os
import tempfile

import anndata
import muon
import numpy as np
import pooch
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 8 (python):
```python
import os
import tempfile

import anndata
import muon
import numpy as np
import pooch
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 9 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 10 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 11 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 12 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 13 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 14 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 15 (python):
```python
pbmc3k_path = os.path.join(save_dir.name, "pbmc3k.h5ad")

pbmc3k = sc.read(filename=pbmc3k_path, backup_url="http://falexwolf.de/data/pbmc3k_raw.h5ad")
pbmc3k
```

Example 16 (python):
```python
pbmc3k_path = os.path.join(save_dir.name, "pbmc3k.h5ad")

pbmc3k = sc.read(filename=pbmc3k_path, backup_url="http://falexwolf.de/data/pbmc3k_raw.h5ad")
pbmc3k
```

Example 17 (unknown):
```unknown
AnnData object with n_obs × n_vars = 2700 × 32738
    var: 'gene_ids'
```

Example 18 (unknown):
```unknown
AnnData object with n_obs × n_vars = 2700 × 32738
    var: 'gene_ids'
```

Example 19 (unknown):
```unknown
pbmc3k.var.head()
```

Example 20 (unknown):
```unknown
pbmc3k.var.head()
```

Example 21 (python):
```python
def download_data(
    save_path: str, fname: str = "pbmc5k_protein_filtered_feature_bc_matrix.h5"
) -> str:
    """Download the data files."""
    return pooch.retrieve(
        url="https://cf.10xgenomics.com/samples/cell-exp/3.0.2/5k_pbmc_protein_v3/5k_pbmc_protein_v3_filtered_feature_bc_matrix.h5",
        known_hash="7695e6b1888bdae6f53b3a28a99f0a0cdf387d1685e330a597cdd4b5541f8abd",
        fname=fname,
        path=save_path,
    )
```

Example 22 (python):
```python
def download_data(
    save_path: str, fname: str = "pbmc5k_protein_filtered_feature_bc_matrix.h5"
) -> str:
    """Download the data files."""
    return pooch.retrieve(
        url="https://cf.10xgenomics.com/samples/cell-exp/3.0.2/5k_pbmc_protein_v3/5k_pbmc_protein_v3_filtered_feature_bc_matrix.h5",
        known_hash="7695e6b1888bdae6f53b3a28a99f0a0cdf387d1685e330a597cdd4b5541f8abd",
        fname=fname,
        path=save_path,
    )
```

Example 23 (unknown):
```unknown
h5_path = download_data(save_dir.name)
```

Example 24 (unknown):
```unknown
h5_path = download_data(save_dir.name)
```

Example 25 (unknown):
```unknown
pbmc5k = muon.read_10x_h5(h5_path)
```

Example 26 (unknown):
```unknown
pbmc5k = muon.read_10x_h5(h5_path)
```

Example 27 (unknown):
```unknown
MuData object with n_obs × n_vars = 5247 × 33570
  var:	'gene_ids', 'feature_types', 'genome', 'pattern', 'read', 'sequence'
  2 modalities
    rna:	5247 x 33538
      var:	'gene_ids', 'feature_types', 'genome', 'pattern', 'read', 'sequence'
    prot:	5247 x 32
      var:	'gene_ids', 'feature_types', 'genome', 'pattern', 'read', 'sequence'
```

Example 28 (unknown):
```unknown
pbmc5k.var_names_make_unique()
```

Example 29 (unknown):
```unknown
pbmc5k.var_names_make_unique()
```

Example 30 (python):
```python
adata = anndata.concat([pbmc3k, pbmc5k.mod["rna"]], join="inner", label="batch")
```

Example 31 (python):
```python
adata = anndata.concat([pbmc3k, pbmc5k.mod["rna"]], join="inner", label="batch")
```

Example 32 (python):
```python
adata.obs.sample(n=5)
```

Example 33 (python):
```python
adata.obs.sample(n=5)
```

Example 34 (python):
```python
print("# cells, # genes before filtering:", adata.shape)

sc.pp.filter_genes(adata, min_counts=3)
sc.pp.filter_cells(adata, min_counts=3)

print("# cells, # genes after filtering:", adata.shape)
```

Example 35 (python):
```python
print("# cells, # genes before filtering:", adata.shape)

sc.pp.filter_genes(adata, min_counts=3)
sc.pp.filter_cells(adata, min_counts=3)

print("# cells, # genes after filtering:", adata.shape)
```

Example 36 (unknown):
```unknown
# cells, # genes before filtering: (7947, 20453)
# cells, # genes after filtering: (7947, 14309)
```

Example 37 (unknown):
```unknown
# cells, # genes before filtering: (7947, 20453)
# cells, # genes after filtering: (7947, 14309)
```

Example 38 (python):
```python
adata.layers["counts"] = adata.X.copy()
```

Example 39 (python):
```python
adata.layers["counts"] = adata.X.copy()
```

Example 40 (python):
```python
sc.pp.normalize_total(adata)
sc.pp.log1p(adata)
```

Example 41 (python):
```python
sc.pp.normalize_total(adata)
sc.pp.log1p(adata)
```

Example 42 (python):
```python
adata.raw = adata
```

Example 43 (python):
```python
adata.raw = adata
```

Example 44 (python):
```python
mdata = muon.MuData({"rna": adata.copy(), "log_norm_rna": adata.copy()}, axis=-1)
# Now rna is count-based and log_norm_rna is log-normalized
mdata.mod["rna"].X = mdata.mod["rna"].layers["counts"]
del mdata.mod["rna"].raw
del mdata.mod["rna"].layers["counts"]
del mdata.mod["log_norm_rna"].layers["counts"]
mdata
```

Example 45 (python):
```python
mdata = muon.MuData({"rna": adata.copy(), "log_norm_rna": adata.copy()}, axis=-1)
# Now rna is count-based and log_norm_rna is log-normalized
mdata.mod["rna"].X = mdata.mod["rna"].layers["counts"]
del mdata.mod["rna"].raw
del mdata.mod["rna"].layers["counts"]
del mdata.mod["log_norm_rna"].layers["counts"]
mdata
```

Example 46 (unknown):
```unknown
MuData object with n_obs × n_vars = 7947 × 14309 (shared obs and var) 
  2 modalities
    rna:	7947 x 14309
      obs:	'batch', 'n_counts'
      var:	'n_counts'
      uns:	'log1p'
    log_norm_rna:	7947 x 14309
      obs:	'batch', 'n_counts'
      var:	'n_counts'
      uns:	'log1p'
```

Example 47 (unknown):
```unknown
setup_anndata
```

Example 48 (unknown):
```unknown
setup_anndata
```

Example 49 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
```

Example 50 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
```

Example 51 (unknown):
```unknown
setup_mudata
```

Example 52 (python):
```python
# totalVI requires dense protein data
pbmc5k.mod["prot"].X = (
    np.asarray(pbmc5k.mod["prot"].X.A)
    if hasattr(pbmc5k.mod["prot"].X, "A")
    else np.asarray(pbmc5k.mod["prot"].X.toarray())
)
scvi.model.TOTALVI.setup_mudata(
    pbmc5k,
    protein_layer=None,
    rna_layer=None,
    modalities={"protein_layer": "prot", "rna_layer": "rna"},
)
```

Example 53 (python):
```python
# totalVI requires dense protein data
pbmc5k.mod["prot"].X = (
    np.asarray(pbmc5k.mod["prot"].X.A)
    if hasattr(pbmc5k.mod["prot"].X, "A")
    else np.asarray(pbmc5k.mod["prot"].X.toarray())
)
scvi.model.TOTALVI.setup_mudata(
    pbmc5k,
    protein_layer=None,
    rna_layer=None,
    modalities={"protein_layer": "prot", "rna_layer": "rna"},
)
```

Example 54 (unknown):
```unknown
setup_anndata
```

Example 55 (python):
```python
adata_pbm5k = pbmc5k.mod["rna"]
adata_pbm5k.obsm["prot"] = pbmc5k.mod["prot"].to_df()

scvi.model.TOTALVI.setup_anndata(
    adata_pbm5k,
    protein_expression_obsm_key="prot",
)
```

Example 56 (python):
```python
adata_pbm5k = pbmc5k.mod["rna"]
adata_pbm5k.obsm["prot"] = pbmc5k.mod["prot"].to_df()

scvi.model.TOTALVI.setup_anndata(
    adata_pbm5k,
    protein_expression_obsm_key="prot",
)
```

Example 57 (python):
```python
INFO     Using column names from columns of adata.obsm['prot']
```

Example 58 (python):
```python
INFO     Using column names from columns of adata.obsm['prot']
```

Example 59 (unknown):
```unknown
setup_anndata
```

Example 60 (unknown):
```unknown
setup_mudata
```

Example 61 (unknown):
```unknown
setup_anndata
```

Example 62 (unknown):
```unknown
setup_mudata
```

Example 63 (python):
```python
model = scvi.model.TOTALVI(adata_pbm5k)
model.view_anndata_setup(adata_pbm5k)
```

Example 64 (python):
```python
model = scvi.model.TOTALVI(adata_pbm5k)
model.view_anndata_setup(adata_pbm5k)
```

Example 65 (unknown):
```unknown
INFO     Computing empirical prior initialization for protein background.
```

Example 66 (unknown):
```unknown
INFO     Computing empirical prior initialization for protein background.
```

Example 67 (unknown):
```unknown
Anndata setup with scvi-tools version 1.2.0.
```

Example 68 (unknown):
```unknown
Setup via `TOTALVI.setup_anndata` with arguments:
```

Example 69 (unknown):
```unknown
{
│   'protein_expression_obsm_key': 'prot',
│   'protein_names_uns_key': None,
│   'batch_key': None,
│   'layer': None,
│   'size_factor_key': None,
│   'categorical_covariate_keys': None,
│   'continuous_covariate_keys': None
}
```

Example 70 (unknown):
```unknown
Summary Statistics         
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃     Summary Stat Key     ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│         n_batch          │   1   │
│         n_cells          │ 5247  │
│ n_extra_categorical_covs │   0   │
│ n_extra_continuous_covs  │   0   │
│         n_labels         │   1   │
│        n_proteins        │  32   │
│          n_vars          │ 33538 │
└──────────────────────────┴───────┘
```

Example 71 (python):
```python
Data Registry                
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃    scvi-tools Location    ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│      X       │          adata.X          │
│    batch     │ adata.obs['_scvi_batch']  │
│    labels    │ adata.obs['_scvi_labels'] │
│   proteins   │    adata.obsm['prot']     │
└──────────────┴───────────────────────────┘
```

Example 72 (python):
```python
labels State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃      Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_labels'] │     0      │          0          │
└───────────────────────────┴────────────┴─────────────────────┘
```

Example 73 (python):
```python
batch State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃     Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_batch'] │     0      │          0          │
└──────────────────────────┴────────────┴─────────────────────┘
```

Example 74 (unknown):
```unknown
setup_mudata
```

Example 75 (unknown):
```unknown
setup_anndata
```

---

## Quick start — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/index_quick_start.html

**Contents:**
- Quick start
- Quick start#
    - Introduction to scvi-tools
    - Data loading and preparation

Introduction to scvi-tools Go through the typical steps of an scvi-tools workflow Quick start

Go through the typical steps of an scvi-tools workflow

Data loading and preparation Load, preprocess, and register data for use with scvi-tools Quick start

Load, preprocess, and register data for use with scvi-tools

Introduction to scvi-tools

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---
