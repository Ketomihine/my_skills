# Scvitools-Docs-Truly-Complete - Tutorials Scbs

**Pages:** 2

---

## Integrating single-cell methylation data from different scBS-seq experiments with methylVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scbs/MethylVI_batch.html

**Contents:**
- Integrating single-cell methylation data from different scBS-seq experiments with methylVI
- Contents
- Integrating single-cell methylation data from different scBS-seq experiments with methylVI#
- Imports and Data Loading#
- Prepare and run model#

A common problem when analyzing single-cell omics datasets across multiple experiments is the presence of batch effects (i.e., systematic variations due to differences in sequencing platform). Here we demonstrate how methylVI can be used to integrate data from different single-cell bisulfite sequencing platforms. As an example, we’ll consider single-cell methylomes from the dentate gyrus region of the brain collected in “DNA methylation atlas of the mouse brain at single-cell resolution” (Liu et al., Nature, 2021) using two sequencing protocols: snmC-seq2 and snm-3C-seq.

If you use methylVI in your work, please consider citing

Weinberger, E. and Lee, S.I. A deep generative model of single-cell methylomic data. NeurIPS 2023 Generative AI and Biology (GenBio) Workshop.

You can modify save_dir below to change where the data files for this tutorial are saved.

This dataset was preprocessed as described in the methylVI manuscript. In particular ALLC files containing methylation reads at individual cytosines were aggregated into gene body methylation features using ALLCools. Due to their distinct regulatory roles, CpG methylation and CpH methylation (i.e., non-CpG methylation) were considered separately. The resulting methylation count features were stored in a MuData object with separate modality fields for each methylation context: mCG (for CpG methylation) and mCH for CpH methylation.

Within the modality-specific AnnData objects, the coverage (i.e., number of measured cytosines) within each gene body region for a cell can be found in the cov layer, while the number of methylated cytosines can be found in the mc layer.

Finally, normalized methylation counts for each region (computed using the add_mc_frac function in ALLCools) can be found in the AnnData objects’ .X fields.

Now we’ll briefly explore our data. To do so, we’ll follow the ALLCools workflow detailed here to combine information from the two methylation contexts (i.e., CpG and CpH methylation). In particular, we’ll apply principal component analysis (PCA) to each modality, and then aggregate the resulting PCs.

Now we’ll visualize our data with UMAP. We find that there exist clear batch effects between the two sequencing protocols, with clear separation by protocol (left) in addition to variations due to cell type differences (right).

In the next section, we’ll see how methylVI can alleviate these issues.

Before training our model, we’ll use methylVI’s setup_mudata function to prepare our MuData object for training.

First, we need to tell methylVI which modalities in our MuData object to consider via the methylation_contexts argument. Here we’ll jointly model both CpG and non-CpG methylation features, so we’ll set this argument to a list containing the names of both modalities. Next, methylVI directly models the total coverage and number of methylated cytosines in each region. Thus, for each modality in our MuData object, we need layers containing the coverage in each region (specified by cov_layer) and layers with the number of methylated cytosines (specified by mc_layer). Finally, we’ll provide methylVI with a categorical covariate specifying the sequencing protocol used for each cell.

Specify the modality of each argument via the modalities dictionary, which maps layer/key arguments to MuData modalities. In our case, both the mCG and mCH modalities contain the all of the fields specified in the categorical_covariate_keys argument (i.e., Protocol) in their respective .obs, so we arbitrarily choose mCG here

Next, we declare a METHYLVI model object with 20 latent variables as done in the methylVI manuscript, and train our model with early stopping.

Now that our model is trained, we’ll obtain latent representations of each cell.

Visualizing these representations, we find that cells now mix across protocol (left) while separating by cell type (right).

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


[notice] A new release of pip is available: 24.2 -> 24.3.1
[notice] To update, run: pip install --upgrade pip
```

Example 4 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.


[notice] A new release of pip is available: 24.2 -> 24.3.1
[notice] To update, run: pip install --upgrade pip
```

Example 5 (python):
```python
import tempfile

import matplotlib.pyplot as plt
import mudata
import numpy as np
import pooch
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.external import METHYLVI
```

Example 6 (python):
```python
import tempfile

import matplotlib.pyplot as plt
import mudata
import numpy as np
import pooch
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.external import METHYLVI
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
Last run with scvi-tools version: 1.2.1
```

Example 10 (unknown):
```unknown
Last run with scvi-tools version: 1.2.1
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
mdata = mudata.read_h5mu(
    pooch.retrieve(
        url="https://figshare.com/ndownloader/files/49632108",
        known_hash="9fc5980fa807151ce983309af1011949fa0b2b746c13c2960f4b4768b0a3172c",
        fname="Liu2021_batch.h5mu",
        path=save_dir.name,
        progressbar=True,
    )
)
```

Example 14 (unknown):
```unknown
mdata = mudata.read_h5mu(
    pooch.retrieve(
        url="https://figshare.com/ndownloader/files/49632108",
        known_hash="9fc5980fa807151ce983309af1011949fa0b2b746c13c2960f4b4768b0a3172c",
        fname="Liu2021_batch.h5mu",
        path=save_dir.name,
        progressbar=True,
    )
)
```

Example 15 (unknown):
```unknown
MuData
├─ mCG AnnData (10726 x 2500)
└─ mCH AnnData (10726 x 2500)
```

Example 16 (unknown):
```unknown
MuData
├─ mCG AnnData (10726 x 2500)
└─ mCH AnnData (10726 x 2500)
```

Example 17 (unknown):
```unknown
mdata["mCG"].layers
```

Example 18 (unknown):
```unknown
mdata["mCG"].layers
```

Example 19 (unknown):
```unknown
Layers with keys: cov, mc
```

Example 20 (unknown):
```unknown
Layers with keys: cov, mc
```

Example 21 (unknown):
```unknown
add_mc_frac
```

Example 22 (unknown):
```unknown
mdata["mCG"].X
```

Example 23 (unknown):
```unknown
mdata["mCG"].X
```

Example 24 (unknown):
```unknown
array([[ 0.        ,  0.        , -0.34459764, ...,  0.        ,
         0.        ,  0.        ],
       [ 0.62912544,  0.96123438,  0.90394941, ...,  0.        ,
         0.        ,  0.        ],
       [ 0.        ,  0.        , -1.88005841, ...,  0.        ,
         0.        ,  0.        ],
       ...,
       [ 0.        ,  0.        ,  0.87361881, ...,  0.        ,
         0.        ,  0.        ],
       [ 1.10159167,  0.        ,  0.48925986, ...,  0.        ,
         0.        ,  0.        ],
       [ 0.        ,  0.        ,  0.367354  , ...,  0.        ,
         0.        ,  0.        ]])
```

Example 25 (unknown):
```unknown
array([[ 0.        ,  0.        , -0.34459764, ...,  0.        ,
         0.        ,  0.        ],
       [ 0.62912544,  0.96123438,  0.90394941, ...,  0.        ,
         0.        ,  0.        ],
       [ 0.        ,  0.        , -1.88005841, ...,  0.        ,
         0.        ,  0.        ],
       ...,
       [ 0.        ,  0.        ,  0.87361881, ...,  0.        ,
         0.        ,  0.        ],
       [ 1.10159167,  0.        ,  0.48925986, ...,  0.        ,
         0.        ,  0.        ],
       [ 0.        ,  0.        ,  0.367354  , ...,  0.        ,
         0.        ,  0.        ]])
```

Example 26 (python):
```python
sc.tl.pca(mdata["mCG"])
sc.tl.pca(mdata["mCH"])

ch_pcs = mdata["mCH"].obsm["X_pca"]
cg_pcs = mdata["mCG"].obsm["X_pca"]

# standardize the values of PCs from both modalities
cg_pcs = cg_pcs / cg_pcs.std()
ch_pcs = ch_pcs / ch_pcs.std()

# total_pcs
total_pcs = np.hstack([ch_pcs, cg_pcs])

mdata.obsm["X_pca"] = total_pcs
```

Example 27 (python):
```python
sc.tl.pca(mdata["mCG"])
sc.tl.pca(mdata["mCH"])

ch_pcs = mdata["mCH"].obsm["X_pca"]
cg_pcs = mdata["mCG"].obsm["X_pca"]

# standardize the values of PCs from both modalities
cg_pcs = cg_pcs / cg_pcs.std()
ch_pcs = ch_pcs / ch_pcs.std()

# total_pcs
total_pcs = np.hstack([ch_pcs, cg_pcs])

mdata.obsm["X_pca"] = total_pcs
```

Example 28 (python):
```python
sc.pp.neighbors(mdata)
sc.tl.umap(mdata)

fig, ax = plt.subplots(1, 2, figsize=(11, 5))

sc.pl.umap(mdata, color="mCG:Platform", ax=ax[0], show=False, title="Sequencing protocol")
sc.pl.umap(mdata, color="mCG:CoarseType", ax=ax[1], show=False, title="Cell type")

plt.subplots_adjust(wspace=0.5)
```

Example 29 (python):
```python
sc.pp.neighbors(mdata)
sc.tl.umap(mdata)

fig, ax = plt.subplots(1, 2, figsize=(11, 5))

sc.pl.umap(mdata, color="mCG:Platform", ax=ax[0], show=False, title="Sequencing protocol")
sc.pl.umap(mdata, color="mCG:CoarseType", ax=ax[1], show=False, title="Cell type")

plt.subplots_adjust(wspace=0.5)
```

Example 30 (unknown):
```unknown
setup_mudata
```

Example 31 (unknown):
```unknown
methylation_contexts
```

Example 32 (unknown):
```unknown
METHYLVI.setup_mudata(
    mdata,
    mc_layer="mc",
    cov_layer="cov",
    methylation_contexts=["mCG", "mCH"],
    categorical_covariate_keys=["Protocol"],
    modalities={"categorical_covariate_keys": "mCG"},
)
```

Example 33 (unknown):
```unknown
METHYLVI.setup_mudata(
    mdata,
    mc_layer="mc",
    cov_layer="cov",
    methylation_contexts=["mCG", "mCH"],
    categorical_covariate_keys=["Protocol"],
    modalities={"categorical_covariate_keys": "mCG"},
)
```

Example 34 (unknown):
```unknown
categorical_covariate_keys
```

Example 35 (unknown):
```unknown
model = METHYLVI(
    mdata,
    n_latent=20,
)

model.train(max_epochs=500, early_stopping=True)
```

Example 36 (unknown):
```unknown
model = METHYLVI(
    mdata,
    n_latent=20,
)

model.train(max_epochs=500, early_stopping=True)
```

Example 37 (unknown):
```unknown
INFO     The model has been initialized
Monitored metric elbo_validation did not improve in the last 45 records. Best score: 5524.801. Signaling Trainer to stop.
```

Example 38 (unknown):
```unknown
INFO     The model has been initialized
Monitored metric elbo_validation did not improve in the last 45 records. Best score: 5524.801. Signaling Trainer to stop.
```

Example 39 (unknown):
```unknown
mdata.obsm["methylVI"] = model.get_latent_representation()
```

Example 40 (unknown):
```unknown
mdata.obsm["methylVI"] = model.get_latent_representation()
```

Example 41 (python):
```python
sc.pp.neighbors(mdata, use_rep="methylVI")
sc.tl.umap(mdata)

fig, ax = plt.subplots(1, 2, figsize=(11, 5))

sc.pl.umap(mdata, color="mCG:Platform", ax=ax[0], show=False, title="Sequencing protocol")
sc.pl.umap(mdata, color="mCG:CoarseType", ax=ax[1], show=False, title="Cell type")

plt.subplots_adjust(wspace=0.5)
```

Example 42 (python):
```python
sc.pp.neighbors(mdata, use_rep="methylVI")
sc.tl.umap(mdata)

fig, ax = plt.subplots(1, 2, figsize=(11, 5))

sc.pl.umap(mdata, color="mCG:Platform", ax=ax[0], show=False, title="Sequencing protocol")
sc.pl.umap(mdata, color="mCG:CoarseType", ax=ax[1], show=False, title="Cell type")

plt.subplots_adjust(wspace=0.5)
```

---

## scBS-seq — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/index_scbs.html

**Contents:**
- scBS-seq
- scBS-seq#
    - Integrating single-cell methylation data from different scBS-seq experiments with methylVI

Integrating single-cell methylation data from different scBS-seq experiments with methylVI Correct batch effects in across different scBS-seq experiments with methylVI scBS-seq

Correct batch effects in across different scBS-seq experiments with methylVI

Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI

Integrating single-cell methylation data from different scBS-seq experiments with methylVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---
