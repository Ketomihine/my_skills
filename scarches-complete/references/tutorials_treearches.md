# Scarches-Complete - Tutorials Treearches

**Pages:** 2

---

## treeArches: learning and updating a cell-type hierarchy (basic tutorial) - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/treeArches_pbmc.html

**Contents:**
- treeArches: learning and updating a cell-type hierarchy (basic tutorial)
- Download raw Dataset
- Create scVI model and train it on reference dataset
- Construct hierarchy for the reference using scHPL
- Use pretrained reference model and apply surgery with a new query dataset to get a bigger reference atlas
- Updating the hierarchy using scHPL
- Predicting cell-type labels using scHPL

In this tutorial, we explain the different functionalities of treeArches. We show how to:

Step 1: Integrate reference datasets using scVI

Step 2: Match the cell-types in the reference datasets to learn the cell-type hierarchy of the reference datasets using scHPL

Step 3: Apply architural surgery to extend the reference dataset using scArches

Step 4a: Update the learned hierarchy with the cell-types from the query dataset using scHPL (useful when the query dataset is labeled)

Step 4b: Predict the labels of the cells in the query dataset using scHPL (useful when the query dataset is unlabeled)

We now split the data into reference and query dataset to simulate the building process. Here we use the ‘10X’ batch as query data.

For a better model performance it is necessary to select HVGs. We are doing this by applying the function scanpy.pp.highly_variable_genes(). The parameter n_top_genes is set to 2000 here. However, for more complicated datasets you might have to increase number of genes to capture more diversity in the data.

For consistency we set adata.X to be raw counts. In other datasets that may be already the case

Remember: The adata object has to have count data in adata.X for scVI/scANVI if not further specified.

The scVI model uses the zero-inflated negative binomial (ZINB) loss by default. Insert gene_likelihood='nb' to change the reconstruction loss to negative binomial (NB) loss.

The resulting latent representation of the data can then be visualized with UMAP

The colorblind color map only contains 10 different colors. To visualize the different cell-types, we rename some cells to a lower resolution.

We can also visualize the cell-types per dataset.

After pretraining the model can be saved for later use or also be uploaded for other researchers with via Zenodo. For the second option please also have a look at the Zenodo notebook.

First, we concatenate all cell type labels with the study labels. This way, we ensure that the cell types of the different studies are seen as unique.

Warning: Always ensure that the cell type labels of each dataset are unique!

Now, we are ready to learn the cell-type hierarchy. In this example we use the classifier='knn', this can be changed to either a linear SVM ('svm') or a one-class SVM ('svm_occ'). We recommend to use the kNN classifier when the dimensionality is low since the cell-types are not linearly separable anymore.

The option dynamic_neighbors=True implies that the number of neighbors changes depending on the number of cells in the dataset. If a cell-type is small, the number of neighbors used will also be lower. The number of neighbors can also be set manually using n_neighbors.

During each step of scHPL, a classifier is trained on the datasets we want to match and the labels are cross-predicted. If you’re interested in the confusion matrices used for the matching, set print_conf=True. The confusion matrices are also saved to .csv files then.

For more details about other parameters, take a look at the scHPL GitHub

Since the model requires the datasets to have the same genes we also filter the query dataset to have the same genes as the reference dataset.

We then can apply the model surgery with the new query dataset:

And again we can save or upload the retrained model for later use or additional extensions.

Get latent representation of reference + query dataset and compute UMAP

If the cells in the query dataset are labeled, we can update the hierarchy using scHPL. If the cells are unlabeled, we can predict their label (see section below).

Again, we first have to ensure that the labels of the cell-types are unique

Now, we are ready to update the cell-type hierarchy. It is important to use the same classifier settings here as used before. Furthermore, it is important to indicate which batches are already in the tree (batch_added) and which you want to add to the tree (batch_order).

If the cells in the query dataset are unlabeled or if you’re interested in comparing the transferred labels to your own annotations without updating the hierarchy, you can predict the labels with scHPL.

Using the evaluate.heatmap() function, the predictions can be compared to other annotations

**Examples:**

Example 1 (python):
```python
import os
import warnings
warnings.simplefilter(action='ignore', category=FutureWarning)
warnings.simplefilter(action='ignore', category=UserWarning)
```

Example 2 (python):
```python
import scanpy as sc
import torch
import scarches as sca
from scarches.dataset.trvae.data_handling import remove_sparsity
import matplotlib.pyplot as plt
import numpy as np
import gdown
import copy as cp
import seaborn as sns
```

Example 3 (unknown):
```unknown
WARNING:root:In order to use the mouse gastrulation seqFISH datsets, please install squidpy (see https://github.com/scverse/squidpy).
WARNING:root:In order to use sagenet models, please install pytorch geometric (see https://pytorch-geometric.readthedocs.io) and
 captum (see https://github.com/pytorch/captum).
WARNING:root:mvTCR is not installed. To use mvTCR models, please install it first using "pip install mvtcr"
WARNING:root:multigrate is not installed. To use multigrate models, please install it first using "pip install multigrate".
```

Example 4 (python):
```python
sc.settings.set_figure_params(dpi=1000, frameon=False)
sc.set_figure_params(dpi=1000)
sc.set_figure_params(figsize=(7,7))
torch.set_printoptions(precision=3, sci_mode=False, edgeitems=7)

import matplotlib
matplotlib.rcParams['pdf.fonttype'] = 42
```

Example 5 (unknown):
```unknown
url = 'https://drive.google.com/uc?id=1LaYOadbotGC6gXAlo-aKfHz-spoFnawk'
output = 'pbmc.h5ad'
gdown.download(url, output, quiet=False)
```

Example 6 (unknown):
```unknown
Downloading...
From: https://drive.google.com/uc?id=1LaYOadbotGC6gXAlo-aKfHz-spoFnawk
To: /Users/chelseaalexandra.bright/theislab/scarches/notebooks/pbmc.h5ad
100%|██████████| 2.06G/2.06G [00:41<00:00, 49.6MB/s]
```

Example 7 (unknown):
```unknown
'pbmc.h5ad'
```

Example 8 (python):
```python
adata = sc.read('pbmc.h5ad')
```

Example 9 (python):
```python
adata.X = adata.layers["counts"].copy()
```

Example 10 (python):
```python
adata = adata[adata.obs.study != "Villani"]
```

Example 11 (python):
```python
target_conditions = ["10X"]
source_adata = adata[~adata.obs.study.isin(target_conditions)].copy()
target_adata = adata[adata.obs.study.isin(target_conditions)].copy()
print(source_adata)
print(target_adata)
```

Example 12 (unknown):
```unknown
AnnData object with n_obs × n_vars = 21757 × 12303
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue'
    layers: 'counts'
AnnData object with n_obs × n_vars = 10727 × 12303
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue'
    layers: 'counts'
```

Example 13 (unknown):
```unknown
scanpy.pp.highly_variable_genes()
```

Example 14 (unknown):
```unknown
n_top_genes
```

Example 15 (python):
```python
source_adata.raw = source_adata
```

Example 16 (python):
```python
source_adata
```

Example 17 (unknown):
```unknown
AnnData object with n_obs × n_vars = 21757 × 12303
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue'
    layers: 'counts'
```

Example 18 (python):
```python
sc.pp.normalize_total(source_adata)
```

Example 19 (python):
```python
sc.pp.log1p(source_adata)
```

Example 20 (python):
```python
sc.pp.highly_variable_genes(
    source_adata,
    n_top_genes=2000,
    batch_key="study",
    subset=True)
```

Example 21 (python):
```python
source_adata.X = source_adata.raw[:, source_adata.var_names].X
```

Example 22 (python):
```python
sca.models.SCVI.setup_anndata(source_adata, batch_key="batch")
```

Example 23 (unknown):
```unknown
gene_likelihood='nb'
```

Example 24 (python):
```python
vae = sca.models.SCVI(
    source_adata,
    n_layers=2,
    encode_covariates=True,
    deeply_inject_covariates=True,
    use_layer_norm="both",
    use_batch_norm="none",
)
```

Example 25 (unknown):
```unknown
vae.train(max_epochs=80)
```

Example 26 (unknown):
```unknown
GPU available: True, used: True
TPU available: False, using: 0 TPU cores
IPU available: False, using: 0 IPUs
LOCAL_RANK: 0 - CUDA_VISIBLE_DEVICES: [0]
```

Example 27 (unknown):
```unknown
Epoch 80/80: 100%|██████████████████| 80/80 [01:34<00:00,  1.18s/it, loss=565, v_num=1]
```

Example 28 (python):
```python
reference_latent = sc.AnnData(vae.get_latent_representation())
reference_latent.obs["cell_type"] = source_adata.obs["final_annotation"].tolist()
reference_latent.obs["batch"] = source_adata.obs["batch"].tolist()
reference_latent.obs["study"] = source_adata.obs["study"].tolist()
```

Example 29 (python):
```python
sc.pp.neighbors(reference_latent, n_neighbors=8)
sc.tl.leiden(reference_latent)
sc.tl.umap(reference_latent)
```

Example 30 (unknown):
```unknown
reference_latent.obs['study'] = reference_latent.obs['study'].astype('category')

# Reorder categories, so smallest dataset is plotted on top
reference_latent.obs['study'].cat.reorder_categories(['Oetjen', 'Sun', 'Freytag'], inplace=True)
```

Example 31 (python):
```python
sc.pl.umap(reference_latent,
           color=['study'],
           frameon=False,
           wspace=0.6, s=25,
           palette=sns.color_palette('colorblind', as_cmap=True)[:3]
           )
```

Example 32 (unknown):
```unknown
reference_latent.obs['ct_low'] = 0

idx = ((reference_latent.obs.cell_type == 'CD4+ T cells') |
       (reference_latent.obs.cell_type == 'CD8+ T cells'))
reference_latent.obs['ct_low'][idx] = 'T cells'

idx = ((reference_latent.obs.cell_type == 'CD10+ B cells') |
       (reference_latent.obs.cell_type == 'CD20+ B cells'))
reference_latent.obs['ct_low'][idx] = 'B cells'

idx = ((reference_latent.obs.cell_type == 'CD14+ Monocytes') |
       (reference_latent.obs.cell_type == 'CD16+ Monocytes') |
       (reference_latent.obs.cell_type == 'Monocyte progenitors'))
reference_latent.obs['ct_low'][idx] = 'Monocytes'

idx = ((reference_latent.obs.cell_type == 'Erythrocytes') |
       (reference_latent.obs.cell_type == 'Erythroid progenitors'))
reference_latent.obs['ct_low'][idx] = 'Erythrocytes'

idx = ((reference_latent.obs.cell_type == 'Monocyte-derived dendritic cells') |
       (reference_latent.obs.cell_type == 'Plasmacytoid dendritic cells'))
reference_latent.obs['ct_low'][idx] = 'Dendritic cells'

idx = reference_latent.obs.cell_type == 'HSPCs'
reference_latent.obs['ct_low'][idx] = 'HSPCs'

idx = reference_latent.obs.cell_type == 'Megakaryocyte progenitors'
reference_latent.obs['ct_low'][idx] = 'Megakaryocyte progenitors'

idx = reference_latent.obs.cell_type == 'NK cells'
reference_latent.obs['ct_low'][idx] = 'NK cells'

idx = reference_latent.obs.cell_type == 'NKT cells'
reference_latent.obs['ct_low'][idx] = 'NKT cells'

idx = reference_latent.obs.cell_type == 'Plasma cells'
reference_latent.obs['ct_low'][idx] = 'Plasma cells'
```

Example 33 (python):
```python
/tmp/ipykernel_1063462/4260835584.py:5: SettingWithCopyWarning:
A value is trying to be set on a copy of a slice from a DataFrame

See the caveats in the documentation: https://pandas.pydata.org/pandas-docs/stable/user_guide/indexing.html#returning-a-view-versus-a-copy
  reference_latent.obs['ct_low'][idx] = 'T cells'
```

Example 34 (python):
```python
sc.pl.umap(reference_latent,
           color=['ct_low'],
           frameon=False,
           wspace=0.6, s=60,
           palette=sns.color_palette('colorblind', as_cmap=True)
           )
```

Example 35 (python):
```python
for s in np.unique(reference_latent.obs.study):
    ref_s = cp.deepcopy(reference_latent)
    ref_s.obs.ct_low[reference_latent.obs.study != s] = np.nan

    sc.pl.umap(ref_s,
               color=['ct_low'],
               frameon=False,
               wspace=0.6, s=60,
               palette=sns.color_palette('colorblind', as_cmap=True), title=s,
               save=s+'.pdf'
               )
```

Example 36 (unknown):
```unknown
WARNING: saving figure to file figures/umapFreytag.pdf
```

Example 37 (unknown):
```unknown
WARNING: saving figure to file figures/umapOetjen.pdf
```

Example 38 (unknown):
```unknown
WARNING: saving figure to file figures/umapSun.pdf
```

Example 39 (unknown):
```unknown
ref_path = 'ref_model/'
vae.save(ref_path, overwrite=True)
reference_latent.write(ref_path + 'ref_latent.h5ad')
```

Example 40 (python):
```python
reference_latent.obs['celltype_batch'] = np.char.add(np.char.add(np.array(reference_latent.obs['cell_type'], dtype= str), '-'),
                                             np.array(reference_latent.obs['study'], dtype=str))
```

Example 41 (unknown):
```unknown
classifier='knn'
```

Example 42 (unknown):
```unknown
dynamic_neighbors=True
```

Example 43 (unknown):
```unknown
n_neighbors
```

Example 44 (unknown):
```unknown
print_conf=True
```

Example 45 (unknown):
```unknown
tree_ref, mp_ref = sca.classifiers.scHPL.learn_tree(data = reference_latent,
                batch_key = 'study',
                batch_order = ['Freytag', 'Oetjen', 'Sun'],
                cell_type_key='celltype_batch',
                classifier = 'knn', dynamic_neighbors=True,
                dimred = False, print_conf= False)
```

Example 46 (unknown):
```unknown
Starting tree:
```

Example 47 (unknown):
```unknown
Adding dataset Oetjen to the tree

Updated tree:
```

Example 48 (unknown):
```unknown
Adding dataset Sun to the tree

Updated tree:
```

Example 49 (python):
```python
target_adata = target_adata[:, source_adata.var_names]
target_adata
```

Example 50 (unknown):
```unknown
View of AnnData object with n_obs × n_vars = 10727 × 2000
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue'
    layers: 'counts'
```

Example 51 (python):
```python
target_adata = target_adata.copy()
```

Example 52 (python):
```python
model = sca.models.SCVI.load_query_data(
    target_adata,
    ref_path,
    freeze_dropout = True,
)
```

Example 53 (unknown):
```unknown
INFO     File ref_model/model.pt already downloaded
```

Example 54 (unknown):
```unknown
model.train(max_epochs=50)
```

Example 55 (unknown):
```unknown
GPU available: True, used: True
TPU available: False, using: 0 TPU cores
IPU available: False, using: 0 IPUs
LOCAL_RANK: 0 - CUDA_VISIBLE_DEVICES: [0]
```

Example 56 (unknown):
```unknown
Epoch 50/50: 100%|██████████████████| 50/50 [00:26<00:00,  1.89it/s, loss=975, v_num=1]
```

Example 57 (python):
```python
query_latent = sc.AnnData(model.get_latent_representation())
query_latent.obs['cell_type'] = target_adata.obs["final_annotation"].tolist()
query_latent.obs['batch'] = target_adata.obs["batch"].tolist()
```

Example 58 (unknown):
```unknown
surgery_path = 'surgery_model'
model.save(surgery_path, overwrite=True)
query_latent.write('query_latent.h5ad')
```

Example 59 (python):
```python
target_adata.obs.study = "10X"
```

Example 60 (python):
```python
target_adata
```

Example 61 (unknown):
```unknown
AnnData object with n_obs × n_vars = 10727 × 2000
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue', '_scvi_batch', '_scvi_labels'
    uns: '_scvi_uuid', '_scvi_manager_uuid'
    layers: 'counts'
```

Example 62 (python):
```python
adata_full = source_adata.concatenate(target_adata, batch_key="ref_query")
adata_full
```

Example 63 (unknown):
```unknown
AnnData object with n_obs × n_vars = 32484 × 2000
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue', '_scvi_batch', '_scvi_labels', 'ref_query'
    var: 'highly_variable-0', 'means-0', 'dispersions-0', 'dispersions_norm-0', 'highly_variable_nbatches-0', 'highly_variable_intersection-0'
    layers: 'counts'
```

Example 64 (python):
```python
full_latent = sc.AnnData(model.get_latent_representation(adata=adata_full))
full_latent.obs['cell_type'] = adata_full.obs["final_annotation"].tolist()
full_latent.obs['batch'] = adata_full.obs["batch"].tolist()
full_latent.obs['study'] = adata_full.obs["study"].tolist()
```

Example 65 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 66 (python):
```python
sc.pp.neighbors(full_latent)
sc.tl.leiden(full_latent)
sc.tl.umap(full_latent)
```

Example 67 (python):
```python
full_latent.obs['study'] = full_latent.obs['study'].astype('category')
full_latent.obs['study'].cat.add_categories(['0'], inplace=True)
full_latent.obs['study'].cat.reorder_categories(['Oetjen', 'Sun', 'Freytag', '0', '10X'], inplace=True)

sc.pl.umap(full_latent,
           color=['study'],
           frameon=False,
           wspace=0.6, s=25,
           palette=sns.color_palette('colorblind', as_cmap=True)[:5],
           save='study_query.pdf'
           )
```

Example 68 (unknown):
```unknown
WARNING: saving figure to file figures/umapstudy_query.pdf
```

Example 69 (unknown):
```unknown
full_latent.obs['ct_low'] = 0

idx = ((full_latent.obs.cell_type == 'CD4+ T cells') |
       (full_latent.obs.cell_type == 'CD8+ T cells'))
full_latent.obs['ct_low'][idx] = 'T cells'

idx = ((full_latent.obs.cell_type == 'CD10+ B cells') |
       (full_latent.obs.cell_type == 'CD20+ B cells'))
full_latent.obs['ct_low'][idx] = 'B cells'

idx = ((full_latent.obs.cell_type == 'CD14+ Monocytes') |
       (full_latent.obs.cell_type == 'CD16+ Monocytes') |
       (full_latent.obs.cell_type == 'Monocyte progenitors'))
full_latent.obs['ct_low'][idx] = 'Monocytes'

idx = ((full_latent.obs.cell_type == 'Erythrocytes') |
       (full_latent.obs.cell_type == 'Erythroid progenitors'))
full_latent.obs['ct_low'][idx] = 'Erythrocytes'

idx = ((full_latent.obs.cell_type == 'Monocyte-derived dendritic cells') |
       (full_latent.obs.cell_type == 'Plasmacytoid dendritic cells'))
full_latent.obs['ct_low'][idx] = 'Dendritic cells'

idx = full_latent.obs.cell_type == 'HSPCs'
full_latent.obs['ct_low'][idx] = 'HSPCs'

idx = full_latent.obs.cell_type == 'Megakaryocyte progenitors'
full_latent.obs['ct_low'][idx] = 'Megakaryocyte progenitors'

idx = full_latent.obs.cell_type == 'NK cells'
full_latent.obs['ct_low'][idx] = 'NK cells'

idx = full_latent.obs.cell_type == 'NKT cells'
full_latent.obs['ct_low'][idx] = 'NKT cells'

idx = full_latent.obs.cell_type == 'Plasma cells'
full_latent.obs['ct_low'][idx] = 'Plasma cells'
```

Example 70 (python):
```python
/tmp/ipykernel_1063462/1546695568.py:5: SettingWithCopyWarning:
A value is trying to be set on a copy of a slice from a DataFrame

See the caveats in the documentation: https://pandas.pydata.org/pandas-docs/stable/user_guide/indexing.html#returning-a-view-versus-a-copy
  full_latent.obs['ct_low'][idx] = 'T cells'
```

Example 71 (python):
```python
sc.pl.umap(full_latent,
           color=['ct_low'],
           frameon=False,
           wspace=0.6, s=60,
           palette=sns.color_palette('colorblind', as_cmap=True),
           save='cp_query.pdf'
           )
```

Example 72 (unknown):
```unknown
WARNING: saving figure to file figures/umapcp_query.pdf
```

Example 73 (python):
```python
for s in np.unique(full_latent.obs.study):
    ref_s = cp.deepcopy(full_latent)
    ref_s.obs.ct_low[full_latent.obs.study != s] = np.nan

    sc.pl.umap(ref_s,
               color=['ct_low'],
               frameon=False,
               wspace=0.6, s=60,
               palette=sns.color_palette('colorblind', as_cmap=True), title=s,
               save=s+'_query.pdf'
               )
```

Example 74 (unknown):
```unknown
WARNING: saving figure to file figures/umap10X_query.pdf
```

Example 75 (unknown):
```unknown
WARNING: saving figure to file figures/umapFreytag_query.pdf
```

Example 76 (unknown):
```unknown
WARNING: saving figure to file figures/umapOetjen_query.pdf
```

Example 77 (unknown):
```unknown
WARNING: saving figure to file figures/umapSun_query.pdf
```

Example 78 (python):
```python
full_latent.obs['celltype_batch'] = np.char.add(np.char.add(np.array(full_latent.obs['cell_type'], dtype= str), '-'),
                                             np.array(full_latent.obs['study'], dtype=str))
```

Example 79 (unknown):
```unknown
batch_added
```

Example 80 (unknown):
```unknown
batch_order
```

Example 81 (unknown):
```unknown
# First make a deep copy of the original classifier to ensure we do not overwrite it
tree_rq = cp.deepcopy(tree_ref)

tree_rq, mp_rq = sca.classifiers.scHPL.learn_tree(data = full_latent, batch_key = 'study',
                 batch_order = ['10X'],
                 batch_added = ['Oetjen', 'Freytag', 'Sun'],
                 cell_type_key='celltype_batch',
                 tree = tree_rq, retrain = False,
                classifier = 'knn',
                dimred = False)
```

Example 82 (unknown):
```unknown
Starting tree:
```

Example 83 (unknown):
```unknown
Adding dataset 10X to the tree

Updated tree:
```

Example 84 (unknown):
```unknown
query_pred = sca.classifiers.scHPL.predict_labels(query_latent.X, tree=tree_ref)
```

Example 85 (unknown):
```unknown
evaluate.heatmap()
```

Example 86 (unknown):
```unknown
sca.classifiers.scHPL.evaluate.heatmap(query_latent.obs['cell_type'], query_pred, shape=[8,5])
```

---

## treeArches: identifying new cell types (advanced tutorial) - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/treeArches_identifying_new_ct.html

**Contents:**
- treeArches: identifying new cell types (advanced tutorial)
- Load reference and cell type hierarchy
- Load query embedding and annotations
- Updating the cell type hierarchy
- Predict cell type labels

In this more advanced tutorial, we will show how to use a reference atlas and corresponding cell type hierarchy to detect new cell types in your query dataset. Here, we assume that the query dataset is labeled. If the query dataset is unlabeled, you can just predict the labels of the cells (see previous basic tutorial) and check which cells are rejected. Here, we’ll focus more on complete cell types or clusters instead of individual cells.

In this tutorial we’ll show two ways to detect new (sub)types:

Option 1: detecting a complete new cell type. We will update the reference cell type hierarchy with the query labels. A new cell type is detected if a cell type from the query is not matched to a cell type in the reference hierarchy.

Option 2: detecting a new subtype. Sometimes a query cell type matches a cell type in the hierarchy, but still a lot of cells are rejected. This could indicate that part of that query cell type is a different subtype that is not detected yet. We will show that you can detect this by comparing the updated hierarchy to the predictions made.

In this tutorial, we will use the human lung cell atlas (HLCA) as reference. The embeddings for the reference and IPF (query) data we use, can be downloaded here. These embeddings were created with scArches. The trained classifier can be downloaded from Zenodo. There are two classifier here: one trained with the FAISS library and one without. The FAISS library makes the model faster but only works on Linux and with a gpu. More information about installation can be found here.

If you want to train the classifier for the cell type hierarchy yourself, you can find a tutorial here.

We will use a dataset consisting of healthy and IPF (Idiopathic Pulmonary Fibrosis) cells as query dataset. The query embeddings can be downloaded here. The data with annotations can be downloaded here.

Before we can update the cell-type hierarchy. We have to preprocess the reference and query embeddings a bit. First, we concatenate the cell type labels with the condition labels. This way, we ensure that we can differentiate between the healthy and IPF cells.

Prepare query embeddings

Prepare reference embeddings

Concatenate the reference and query data

Remove cell types that are smaller than 10 cells from the data.

Before updating the hierarchy, we subsample the data (otherwise it takes long to run) and make a UMAP.

In the UMAP, we can for instance see where the healthy and IPF cells are with respect to the reference

The reference data contains many cell types. Therefore, we visualize the second annotation level here instead of the most detailed level.

Update the cell type hierarchy with the query cell types. In the updated hierarchy, we see that for instance the ‘Transitioning epithelial cells’ are added as a new cell type to the tree. This cell type was indeed not in the reference and thus correctly discovered as new.

In this part, we will show how to detect a subtype. First, we use the original tree to predict the labels of the query data.

Here, we will zoom in on the macrophages to see how they are predicted. Since, we’re also interested in marker genes, we need the count data. The count data for the reference can be downloaded here.

We normalize the IPF data

Select the macrophages

treeArches contains three types of rejection options (based on the distance, posterior probability and the reconstruction error). Here, we will rename these different types all to ‘Rejected’.

Here, we visualize the predictions for the IPF and healthy data separately using a Sankey diagram. The python function can be found here. An alternative would be to visualize the predictions using scHPL.evaluate.heatmap() (see the treeArches basic tutorial).

In the Sankey plot, we notice that many of the Md-M fibrosis IPF cells are rejected, but that this is not the case for the healthy cells.

Next, we show how to verify the results by doing some downstream analysis. We split the Md-M fibrosis IPF cells in two groups: the rejected and not rejected cells, and we find differentially expression genes between the two.

When we visualize this marker gene, we see that it is only expressed in the Md-M IPF rejected cells. According to literature, SPP1 is known to be a hallmark for IPF pathogenesis 1, 2.

**Examples:**

Example 1 (python):
```python
import scanpy as sc
import scHPL
import numpy as np
import pickle
import time as tm
import copy as cp
import pandas as pd
import matplotlib
import seaborn as sns
```

Example 2 (python):
```python
sc.settings.set_figure_params(dpi=1000, frameon=False)
sc.set_figure_params(dpi=1000)
sc.set_figure_params(figsize=(7,7))

matplotlib.rcParams['pdf.fonttype'] = 42
```

Example 3 (python):
```python
LCA = sc.read('HLCA_emb_and_metadata.h5ad')
file_to_read = open("tree_HCLA_FAISS_withRE.pickle", "rb")
HLCA_tree = pickle.load(file_to_read)
file_to_read.close()
```

Example 4 (python):
```python
emb_ipf = sc.read('HLCA_extended_models_and_embs/surgery_output_embeddings/Sheppard_2020_emb_LCAv2.h5ad')
```

Example 5 (python):
```python
data_IPF = sc.read('Sheppard_2020_noSC_finalAnno.h5ad')
```

Example 6 (python):
```python
data_IPF.obs['ct-batch'] = np.char.add(np.char.add(np.array(data_IPF.obs['anno_final'], dtype=str), '-'), np.array(data_IPF.obs['condition']))
```

Example 7 (unknown):
```unknown
emb_ipf = emb_ipf[data_IPF.obs_names]
emb_ipf.obs['ct-batch'] = data_IPF.obs['ct-batch']
emb_ipf.obs['batch'] = 'Query'
emb_ipf.obs['batch2'] = data_IPF.obs['condition']
```

Example 8 (unknown):
```unknown
/tmp/ipykernel_2427513/1399860873.py:2: ImplicitModificationWarning: Trying to modify attribute `.obs` of view, initializing view as actual.
  emb_ipf.obs['ct-batch'] = data_IPF.obs['ct-batch']
```

Example 9 (unknown):
```unknown
LCA.obs['ct-batch'] = LCA.obs['ann_finest_level']
LCA.obs['batch'] = 'Reference'
LCA.obs['batch2'] = 'Reference'
```

Example 10 (python):
```python
LCA_IPF = sc.concat([LCA, emb_ipf])
LCA_IPF.obs['ct-batch'] = LCA_IPF.obs['ct-batch'].str.replace('_',' ')
```

Example 11 (python):
```python
xx = LCA_IPF.obs.groupby(['ct-batch']).count()
cp_toremove = xx[xx['batch'] < 10].index
idx_tokeep = np.isin(LCA_IPF.obs['ct-batch'], cp_toremove) == False
LCA_IPF = LCA_IPF[idx_tokeep]
LCA_IPF
```

Example 12 (unknown):
```unknown
View of AnnData object with n_obs × n_vars = 646445 × 30
    obs: 'ct-batch', 'batch', 'batch2'
```

Example 13 (python):
```python
LCA_IPF_subs = sc.pp.subsample(LCA_IPF, fraction=0.25, copy=True)

sc.pp.neighbors(LCA_IPF_subs)
sc.tl.leiden(LCA_IPF_subs)
sc.tl.umap(LCA_IPF_subs)
```

Example 14 (python):
```python
sc.pl.umap(LCA_IPF_subs,
           color=['batch2'], groups = ['Healthy', 'IPF'],
           frameon=False,
           wspace=0.6, s=10, palette=sns.color_palette('colorblind', as_cmap=True)
           )
```

Example 15 (python):
```python
/exports/humgen/lmichielsen/miniconda3_v2/envs/scarches2/lib/python3.8/site-packages/scanpy/plotting/_tools/scatterplots.py:1171: FutureWarning: Categorical.replace is deprecated and will be removed in a future version. Use Series.replace directly instead.
  values = values.replace(values.categories.difference(groups), np.nan)
```

Example 16 (python):
```python
LCA_IPF_subs.obs['ann_level_2'] = LCA.obs.ann_level_2

sc.pl.umap(LCA_IPF_subs, color=['ann_level_2'],
           groups = ['Airway epithelium', 'Alveolar epithelium',
                     'Blood vessels', 'Fibroblast lineage', 'Lymphatic EC',
                     'Lymphoid', 'Mesothelium', 'Myeloid', 'Smooth muscle',
                     'Submucosal Gland'],
           frameon=False,
           wspace=0.6, s=10, palette=sns.color_palette('colorblind', as_cmap=True)
           )
```

Example 17 (python):
```python
/exports/humgen/lmichielsen/miniconda3_v2/envs/scarches2/lib/python3.8/site-packages/scanpy/plotting/_tools/scatterplots.py:1171: FutureWarning: Categorical.replace is deprecated and will be removed in a future version. Use Series.replace directly instead.
  values = values.replace(values.categories.difference(groups), np.nan)
```

Example 18 (unknown):
```unknown
## Since the data contains >600.000 cells, this step can take a while to run (~1 hour)
HLCA_tree = scHPL.learn.learn_tree(LCA_IPF,
                                     batch_key = 'batch',
                                     batch_order = ['Query'],
                                     cell_type_key = 'ct-batch',
                                     tree = HLCA_tree,
                                     retrain = False, useRE=True,
                                     batch_added = ['Reference']
                                    )
```

Example 19 (unknown):
```unknown
Starting tree:
```

Example 20 (python):
```python
Adding dataset Query to the tree
These populations are missing from the tree:
['2 Smooth muscle-Healthy']

Updated tree:
```

Example 21 (unknown):
```unknown
file_to_read = open("tree_HCLA_FAISS_withRE.pickle", "rb")
HLCA_ref = pickle.load(file_to_read)
file_to_read.close()

y_pred = scHPL.predict.predict_labels(emb_ipf.X,
               tree = HLCA_ref,
               threshold = 0.5)

emb_ipf.obs['scHPL_pred'] = y_pred
```

Example 22 (python):
```python
data_LCA = sc.read_h5ad('local.h5ad')
data_LCA.var_names = np.asarray(data_LCA.var['feature_name'], dtype=str)
```

Example 23 (python):
```python
sc.pp.normalize_total(data_IPF)
sc.pp.log1p(data_IPF)
```

Example 24 (python):
```python
data_all = sc.concat([data_LCA, data_IPF])
data_all
```

Example 25 (unknown):
```unknown
/exports/humgen/lmichielsen/miniconda3_v2/envs/scarches2/lib/python3.8/site-packages/anndata/_core/merge.py:942: UserWarning: Only some AnnData objects have `.raw` attribute, not concatenating `.raw` attributes.
  warn(
```

Example 26 (unknown):
```unknown
AnnData object with n_obs × n_vars = 646487 × 1897
    obs: 'sample', 'study', 'subject_ID', 'smoking_status', 'BMI', 'condition', 'sample_type', 'dataset', 'age', 'original_ann_level_1', 'original_ann_level_2', 'original_ann_level_3', 'original_ann_level_4', 'original_ann_level_5', 'original_ann_nonharmonized', 'sex', 'ethnicity'
    obsm: 'X_scanvi_emb'
```

Example 27 (unknown):
```unknown
data_all.obs['ann_level_3'] = data_LCA.obs.ann_level_3
data_all.obs['ann_finest_level'] = data_LCA.obs.ann_finest_level
data_all.obs['anno_final'] = data_IPF.obs.anno_final
data_all.obs['scHPL_pred'] = data_IPF.obs.scHPL_pred
data_all.obs['condition'] = data_IPF.obs.condition
```

Example 28 (python):
```python
idx_macro = ((data_all.obs['ann_level_3'] == 'Macrophages') |
             np.isin(data_all.obs.anno_final, ['4_Alveolar macrophages', 'Alveolar Mφ CCL3+',
                                               'Alveolar Mφ proliferating',
                                                'Interstitial Mφ perivascular', 'Md-M (fibrosis)']))
data_macro = data_all[idx_macro]
data_macro
```

Example 29 (unknown):
```unknown
View of AnnData object with n_obs × n_vars = 117425 × 1897
    obs: 'sample', 'study', 'subject_ID', 'smoking_status', 'BMI', 'condition', 'sample_type', 'dataset', 'age', 'original_ann_level_1', 'original_ann_level_2', 'original_ann_level_3', 'original_ann_level_4', 'original_ann_level_5', 'original_ann_nonharmonized', 'sex', 'ethnicity', 'ann_level_3', 'anno_final', 'scHPL_pred', 'ann_finest_level'
    obsm: 'X_scanvi_emb'
```

Example 30 (python):
```python
idx_rej = ((data_macro.obs['scHPL_pred'] == 'Rejection (dist)') | (data_macro.obs['scHPL_pred'] == 'Rejected (RE)'))
data_macro.obs['scHPL_pred'] = data_macro.obs['scHPL_pred'].cat.add_categories('Rejected')
data_macro.obs['scHPL_pred'].values[idx_rej] = 'Rejected'
```

Example 31 (unknown):
```unknown
/tmp/ipykernel_2427513/617128616.py:2: ImplicitModificationWarning: Trying to modify attribute `.obs` of view, initializing view as actual.
  data_macro.obs['scHPL_pred'] = data_macro.obs['scHPL_pred'].cat.add_categories('Rejected')
```

Example 32 (unknown):
```unknown
scHPL.evaluate.heatmap()
```

Example 33 (python):
```python
import sankey

idx1 = (data_macro.obs.study == 'Sheppard_2020') & (data_macro.obs.condition == 'IPF')
idx2 = (data_macro.obs.study == 'Sheppard_2020') & (data_macro.obs.condition == 'Healthy')

x = sankey.sankey( data_macro.obs['anno_final'][idx1],
                  data_macro.obs['scHPL_pred'][idx1], save=True,
                  name_file='sankey_IPF', title="IPF", title_left="Annotated",
                  title_right="Predicted", alpha=0.7,
                  left_order=['Md-M (fibrosis)',
                             '4_Alveolar macrophages',
                              'Alveolar Mφ CCL3+',
                              'Alveolar Mφ MT-positive',
                              'Alveolar Mφ proliferating',
                              'Interstitial Mφ perivascular'
                             ], fontsize='medium')

x = sankey.sankey( data_macro.obs['anno_final'][idx2],
                  data_macro.obs['scHPL_pred'][idx2], save=True,
                  name_file='sankey_NML', title="Healthy", title_left="Annotated",
                  title_right="Predicted", alpha=0.7,
                  left_order=['Md-M (fibrosis)',
                             '4_Alveolar macrophages',
                              'Alveolar Mφ CCL3+',
                              'Alveolar Mφ MT-positive',
                              'Alveolar Mφ proliferating',
                              'Interstitial Mφ perivascular'
                             ], fontsize='medium')
```

Example 34 (python):
```python
### Do DE
# Group 1: anno_final = Md-M (fibrosis), scHPL_pred = Monocyte-derived macro, condition=IPF
# Group 2: anno_final = Md-M (fibrosis), scHPL_pred = Rejected, condition=IPF
MdM = (data_macro.obs.condition == 'IPF') & (data_macro.obs.anno_final == 'Md-M (fibrosis)') & ((data_macro.obs.scHPL_pred == 'Rejected') | (data_macro.obs.scHPL_pred == 'Monocyte-derived Mφ'))
data_MdM = data_macro[MdM]

sc.pp.normalize_total(data_MdM)
sc.pp.log1p(data_MdM)

sc.tl.rank_genes_groups(data_MdM, 'scHPL_pred', method='t-test')
sc.pl.rank_genes_groups(data_MdM, n_genes=25, sharey=False)
```

Example 35 (python):
```python
/exports/humgen/lmichielsen/miniconda3_v2/envs/scarches2/lib/python3.8/site-packages/scanpy/preprocessing/_normalization.py:170: UserWarning: Received a view of an AnnData. Making a copy.
  view_to_actual(adata)
```

Example 36 (python):
```python
data_macro.obs['ann_toplot'] = np.char.add(np.array(data_macro.obs.ann_finest_level, dtype=str),'-Reference')
data_macro.obs.ann_toplot[data_macro.obs.study == 'Sheppard_2020'] = np.char.add(np.char.add(np.array(data_macro.obs.anno_final, dtype=str), '-'), np.array(data_macro.obs.condition, dtype=str))
idx = (data_macro.obs.ann_toplot == 'Md-M (fibrosis)-IPF') & (data_macro.obs.scHPL_pred == 'Rejected')
data_macro.obs['ann_toplot'][idx] = 'Md-M (fibrosis)-IPF-(Rejected)'
```

Example 37 (python):
```python
/tmp/ipykernel_2427513/3849917173.py:2: SettingWithCopyWarning:
A value is trying to be set on a copy of a slice from a DataFrame

See the caveats in the documentation: https://pandas.pydata.org/pandas-docs/stable/user_guide/indexing.html#returning-a-view-versus-a-copy
  data_macro.obs.ann_toplot[data_macro.obs.study == 'Sheppard_2020'] = np.char.add(np.char.add(np.array(data_macro.obs.anno_final, dtype=str), '-'), np.array(data_macro.obs.condition, dtype=str))
/tmp/ipykernel_2427513/3849917173.py:4: SettingWithCopyWarning:
A value is trying to be set on a copy of a slice from a DataFrame

See the caveats in the documentation: https://pandas.pydata.org/pandas-docs/stable/user_guide/indexing.html#returning-a-view-versus-a-copy
  data_macro.obs['ann_toplot'][idx] = 'Md-M (fibrosis)-IPF-(Rejected)'
```

Example 38 (python):
```python
sc.pl.dotplot(data_macro, ['SPP1'], groupby='ann_toplot',
             categories_order=[
                 'Alveolar macrophages-Reference',
                 'Alveolar Mφ CCL3+-Reference',
                 'Alveolar Mφ MT-positive-Reference',
                 'Alveolar Mφ proliferating-Reference',
                 'Interstitial Mφ perivascular-Reference',
                 'Monocyte-derived Mφ-Reference',

                 '4_Alveolar macrophages-Healthy',
                 'Alveolar Mφ CCL3+-Healthy',
                 'Alveolar Mφ proliferating-Healthy',
                 'Interstitial Mφ perivascular-Healthy',
                 'Md-M (fibrosis)-Healthy',

                 '4_Alveolar macrophages-IPF',
                 'Alveolar Mφ CCL3+-IPF',
                 'Alveolar Mφ proliferating-IPF',
                 'Interstitial Mφ perivascular-IPF',
                 'Md-M (fibrosis)-IPF',
                 'Md-M (fibrosis)-IPF-(Rejected)'
             ], figsize=(2,5), save='_IPF_SPP1.pdf')
```

Example 39 (unknown):
```unknown
WARNING: saving figure to file figures/dotplot__IPF_SPP1.pdf
```

---
