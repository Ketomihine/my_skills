# Scarches-Complete - Api Reference

**Pages:** 10

---

## Zenodo - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/api/zenodo.html

**Contents:**
- Zenodo
- Deposition helpers
- File Helpers

Downloads the zip file of the model in the link and saves it in save_path and extracts.

link (str) – Direct downloadable link.

save_path (str) – Directory path for downloaded file

make_dir (bool) – Whether to make the save_path if it does not exist in the system.

extract_dir – Full path to the folder of the model.

Uploads trained model to Zenodo.

model (TRVAE, SCVI, SCANVI, TOTALVI, str) – An instance of one of classes defined in scarches.models module or a path to a saved model.

deposition_id (str) – ID of a deposition in your Zenodo account.

access_token (str) – Your Zenodo access token.

model_name (str) – An optional name of the model to upload

download_link – Generated direct download link for the uploaded model in the deposition. Please Note that the link is usable after your published your deposition.

Creates a deposition in your Zenodo account.

access_token (str) – Your Zenodo access token.

deposition_id – ID of the created deposition.

Deletes the existing deposition with deposition_id in your Zenodo account.

deposition_id (str) – ID of a deposition in your Zenodo account.

access_token (str) – Your Zenodo Access token.

Gets list of all of deposition IDs existed in your Zenodo account.

access_token (str) – Your Zenodo access token.

deposition_ids – List of deposition IDs.

Publishes the existing deposition with deposition_id in your Zenodo account.

deposition_id (str) – ID of a deposition in your Zenodo account.

access_token (str) – Your Zenodo access token.

download_link – Generated direct download link for the uploaded model in the deposition. Please Note that the link is usable after your published your deposition.

Updates the existing deposition with deposition_id in your Zenodo account.

deposition_id (str) – ID of a deposition in your Zenodo account.

access_token (str) – Your Zenodo access token.

Downloads the file in the link and saves it in save_path.

link (str) – Direct downloadable link.

save_path (str) – Path with the name and extension of downloaded file.

make_dir (bool) – Whether to make the save_path if it does not exist in the system.

file_path (str) – Full path with name and extension of downloaded file. http_response (HTTPMessage) – HttpMessage object containing status code and information about the http request.

file_path (str) – Full path with name and extension of downloaded file.

http_response (HTTPMessage) – HttpMessage object containing status code and information about the http request.

Downloads the file in the link and saves it in save_path.

file_path (str) – Full path with the name and extension of the file you want to upload.

deposition_id (str) – ID of a deposition in your Zenodo account.

access_token (str) – Your Zenodo Access token.

file_path (str) – Full path with name and extension of downloaded file. http_response (HTTPMessage) – HttpMessage object containing status code and information about the http request.

file_path (str) – Full path with name and extension of downloaded file.

http_response (HTTPMessage) – HttpMessage object containing status code and information about the http request.

**Examples:**

Example 1 (unknown):
```unknown
scarches.models
```

Example 2 (unknown):
```unknown
deposition_id
```

Example 3 (unknown):
```unknown
deposition_id
```

Example 4 (unknown):
```unknown
deposition_id
```

Example 5 (unknown):
```unknown
HTTPMessage
```

Example 6 (unknown):
```unknown
HttpMessage
```

Example 7 (unknown):
```unknown
HTTPMessage
```

Example 8 (unknown):
```unknown
HttpMessage
```

Example 9 (unknown):
```unknown
download_model()
```

Example 10 (unknown):
```unknown
upload_model()
```

Example 11 (unknown):
```unknown
create_deposition()
```

Example 12 (unknown):
```unknown
delete_deposition()
```

Example 13 (unknown):
```unknown
get_all_deposition_ids()
```

Example 14 (unknown):
```unknown
publish_deposition()
```

Example 15 (unknown):
```unknown
update_deposition()
```

Example 16 (unknown):
```unknown
download_file()
```

Example 17 (unknown):
```unknown
upload_file()
```

---

## Utils - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/api/utils.html

**Contents:**
- Utils

Add annotations to an AnnData object from files.

adata – Annotated data matrix.

files – Paths to text files with annotations. The function considers rows to be gene sets with name of a gene set in the first column followed by names of genes.

min_genes – Only include gene sets which have the total number of genes in adata greater than this value.

max_genes – Only include gene sets which have the total number of genes in adata less than this value.

varm_key – Store the binary array I of size n_vars x number of annotated terms in files in adata.varm[varm_key]. if I[i,j]=1 then the gene i is present in the annotation j.

uns_key – Sore gene sets’ names in adata.uns[uns_key].

clean – If ‘True’, removes the word before the first underscore for each term name (like ‘REACTOME_’) and cuts the name to the first thirty symbols.

genes_use_upper – if ‘True’, converts genes’ names from files and adata to uppercase for comparison.

Trains a weighted KNN classifier on train_adata. :param train_adata: Annotated dataset to be used to train KNN classifier with label_key as the target variable. :type train_adata: AnnData :param train_adata_emb: Name of the obsm layer to be used for calculation of neighbors. If set to “X”, anndata.X will be

n_neighbors (int) – Number of nearest neighbors in KNN classifier.

Annotates query_adata cells with an input trained weighted KNN classifier. :param query_adata: Annotated dataset to be used to queryate KNN classifier. Embedding to be used :type query_adata: AnnData :param query_adata_emb: Name of the obsm layer to be used for label transfer. If set to “X”,

query_adata.X will be used

ref_adata_obs (pd.DataFrame) – obs of ref Anndata

label_keys (str) – Names of the columns to be used as target variables (e.g. cell_type) in query_adata.

knn_model (KNeighborsTransformer) – knn model trained on reference adata with weighted_knn_trainer function

threshold (float) – Threshold of uncertainty used to annotating cells as “Unknown”. cells with uncertainties higher than this value will be annotated as “Unknown”. Set to 1 to keep all predictions. This enables one to later on play with thresholds.

pred_unknown (bool) – False by default. Whether to annotate any cell as “unknown” or not. If False, threshold will not be used and each cell will be annotated with the label which is the most common in its n_neighbors nearest cells.

mode (str) – Has to be one of “paper” or “package”. If mode is set to “package”, uncertainties will be 1 - P(pred_label), otherwise it will be 1 - P(true_label).

**Examples:**

Example 1 (python):
```python
train_adata
```

Example 2 (python):
```python
query_adata
```

Example 3 (python):
```python
pd.DataFrame
```

Example 4 (python):
```python
query_adata
```

Example 5 (unknown):
```unknown
KNeighborsTransformer
```

Example 6 (unknown):
```unknown
n_neighbors
```

Example 7 (unknown):
```unknown
add_annotations()
```

Example 8 (unknown):
```unknown
weighted_knn_trainer()
```

Example 9 (unknown):
```unknown
weighted_knn_transfer()
```

---

## Basic tutorial for query to reference maping using expiMap - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/expimap_surgery_pipeline_basic.html

**Contents:**
- Basic tutorial for query to reference maping using expiMap
- Download reference and do preprocessing
- Create expiMap model and train it on reference dataset
- Downaload the query dataset for reference mapping
- Initlizling the model for query training
- Get latent representation of reference + query dataset

Also see the advanced tutorial to learn about adding constrained and unconstrained extension nodes to the query to capture new sources of variation, that is new and de novo gene programs, not in the reference dataset.

.X should contain raw counts.

Read the Reactome annotations, make a binary matrix where rows represent gene symbols and columns represent the terms, and add the annotations matrix to the reference dataset. The binary matrix of annotations is stored in adata.varm['I']. Note that only terms with minimum of 12 genes in the reference dataset are retained.

Remove all genes which are not present in the Reactome annotations.

For a better model performance it is necessary to select HVGs. We are doing this by applying the scanpy.pp function highly_variable_genes(). The n_top_genes is set to 2000 here. However, for more complicated datasets you might have to increase number of genes to capture more diversity in the data.

Filter out all annotations (terms) with less than 12 genes.

Filter out genes not present in any of the terms after selection of HVGs.

Put the counts data back to adata.X.

Set the alpha hyperparameter. This regulates the strength of group lasso regularization of annotations (terms). Higher value means that a larger number of latent variables corresponding to annotations will be deactivated during training depending on their contribution to the reconstruction loss.

See also https://docs.scarches.org/en/latest/training_tips.html for the recommendation on hyperparameter choice.

Plot the latent space of the reference.

The Kang dataset contains control and IFN-beta stimulated cells. We use this as the query dataset.

Calculate directions of upregulation for each latent score and put them to kang_pbmc.uns['directions'].

Do gene set enrichment test for condition in reference + query using Bayes Factors.

As expected, INTERFERON_ALPHA_BETA_SIGNALING is the top differential program in stimulated compared to control cells.

Plot the latent variables for query + reference corresponding to the annotations ‘INTERFERON_SIGNALING’, ‘SIGNALING_BY_THE_B_CELL_RECEPTOR’, ‘INTERFERON_ALPHA_BETA_SIGNALING’.

Multiplying the latent varibales by the calculated directons to ensure positive latent scores corresponf to upregulation.

**Examples:**

Example 1 (python):
```python
import warnings
warnings.simplefilter(action='ignore')
```

Example 2 (python):
```python
import scanpy as sc
import torch
import scarches as sca
import numpy as np
import gdown
```

Example 3 (unknown):
```unknown
Global seed set to 0
```

Example 4 (python):
```python
sc.set_figure_params(frameon=False)
sc.set_figure_params(dpi=200)
sc.set_figure_params(figsize=(4, 4))
torch.set_printoptions(precision=3, sci_mode=False, edgeitems=7)
```

Example 5 (unknown):
```unknown
url = 'https://drive.google.com/uc?id=1Rnm-XKEqPLdOq3lpa3ka2aV4bOXVCLP0'
output = 'pbmc_tutorial.h5ad'
gdown.download(url, output, quiet=False)
```

Example 6 (unknown):
```unknown
Downloading...
From: https://drive.google.com/uc?id=1Rnm-XKEqPLdOq3lpa3ka2aV4bOXVCLP0
To: C:\Users\sergei.rybakov\projects\notebooks\pbmc_tutorial.h5ad
100%|███████████████████████████████████████████████████████████████████████████████| 231M/231M [00:42<00:00, 5.39MB/s]
```

Example 7 (unknown):
```unknown
'pbmc_tutorial.h5ad'
```

Example 8 (python):
```python
adata = sc.read('pbmc_tutorial.h5ad')
```

Example 9 (python):
```python
adata.X = adata.layers["counts"].copy()
```

Example 10 (python):
```python
adata.varm['I']
```

Example 11 (unknown):
```unknown
url = 'https://drive.google.com/uc?id=1136LntaVr92G1MphGeMVcmpE0AqcqM6c'
output = 'reactome.gmt'
gdown.download(url, output, quiet=False)
```

Example 12 (python):
```python
sca.utils.add_annotations(adata, 'reactome.gmt', min_genes=12, clean=True)
```

Example 13 (python):
```python
adata._inplace_subset_var(adata.varm['I'].sum(1)>0)
```

Example 14 (unknown):
```unknown
highly_variable_genes()
```

Example 15 (unknown):
```unknown
n_top_genes
```

Example 16 (python):
```python
sc.pp.normalize_total(adata)
```

Example 17 (python):
```python
sc.pp.log1p(adata)
```

Example 18 (python):
```python
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=2000,
    batch_key="batch",
    subset=True)
```

Example 19 (python):
```python
select_terms = adata.varm['I'].sum(0)>12
```

Example 20 (python):
```python
adata.uns['terms'] = np.array(adata.uns['terms'])[select_terms].tolist()
```

Example 21 (python):
```python
adata.varm['I'] = adata.varm['I'][:, select_terms]
```

Example 22 (python):
```python
adata._inplace_subset_var(adata.varm['I'].sum(1)>0)
```

Example 23 (python):
```python
adata.X = adata.layers["counts"].copy()
```

Example 24 (python):
```python
intr_cvae = sca.models.EXPIMAP(
    adata=adata,
    condition_key='study',
    hidden_layer_sizes=[256, 256, 256],
    recon_loss='nb'
)
```

Example 25 (unknown):
```unknown
INITIALIZING NEW NETWORK..............
Encoder Architecture:
        Input Layer in, out and cond: 1972 256 4
        Hidden Layer 1 in/out: 256 256
        Hidden Layer 2 in/out: 256 256
        Mean/Var Layer in/out: 256 282
Decoder Architecture:
        Masked linear layer in, ext_m, ext, cond, out:  282 0 0 4 1972
        with hard mask.
Last Decoder layer: softmax
```

Example 26 (unknown):
```unknown
ALPHA = 0.7
```

Example 27 (unknown):
```unknown
early_stopping_kwargs = {
    "early_stopping_metric": "val_unweighted_loss", # val_unweighted_loss
    "threshold": 0,
    "patience": 50,
    "reduce_lr": True,
    "lr_patience": 13,
    "lr_factor": 0.1,
}
intr_cvae.train(
    n_epochs=400,
    alpha_epoch_anneal=100,
    alpha=ALPHA,
    alpha_kl=0.5,
    weight_decay=0.,
    early_stopping_kwargs=early_stopping_kwargs,
    use_early_stopping=True,
    monitor_only_val=False,
    seed=2020,
)
```

Example 28 (unknown):
```unknown
Init the group lasso proximal operator for the main terms.
 |████████------------| 41.8%  - epoch_loss: 875.0875513335 - epoch_recon_loss: 849.8969689248 - epoch_kl_loss: 50.3811637679 - val_loss: 938.5590139536 - val_recon_loss: 912.9722806490 - val_kl_loss: 51.17346543531427418
ADJUSTED LR
 |█████████-----------| 46.0%  - epoch_loss: 867.2534920638 - epoch_recon_loss: 842.2286955321 - epoch_kl_loss: 50.0495922638 - val_loss: 939.3953810472 - val_recon_loss: 913.6503906250 - val_kl_loss: 51.4899893541
ADJUSTED LR
 |██████████----------| 50.5%  - epoch_loss: 868.1691942506 - epoch_recon_loss: 843.1531918455 - epoch_kl_loss: 50.0320032611 - val_loss: 937.6233802209 - val_recon_loss: 911.8207420936 - val_kl_loss: 51.6052835905
ADJUSTED LR
 |████████████--------| 60.2%  - epoch_loss: 874.0884924476 - epoch_recon_loss: 848.9184943453 - epoch_kl_loss: 50.3399958715 - val_loss: 938.2763272799 - val_recon_loss: 912.5495535044 - val_kl_loss: 51.4535569411
ADJUSTED LR
 |████████████--------| 63.5%  - epoch_loss: 871.6074394659 - epoch_recon_loss: 846.5056099038 - epoch_kl_loss: 50.2036596073 - val_loss: 938.8283644456 - val_recon_loss: 913.1071777344 - val_kl_loss: 51.4423753298
ADJUSTED LR
 |█████████████-------| 66.8%  - epoch_loss: 872.8487410233 - epoch_recon_loss: 847.7790292798 - epoch_kl_loss: 50.1394200054 - val_loss: 938.3776691143 - val_recon_loss: 912.6276245117 - val_kl_loss: 51.5000856840
ADJUSTED LR
 |█████████████-------| 69.5%  - epoch_loss: 872.2917062018 - epoch_recon_loss: 847.1418017258 - epoch_kl_loss: 50.2998066532 - val_loss: 943.0606759878 - val_recon_loss: 917.2311988244 - val_kl_loss: 51.6589726668
Stopping early: no improvement of more than 0 nats in 50 epochs
If the early stopping criterion is too strong, please instantiate it with different parameters in the train method.
Saving best state of network...
Best State was in Epoch 226
```

Example 29 (unknown):
```unknown
MEAN = False
```

Example 30 (python):
```python
adata.obsm['X_cvae'] = intr_cvae.get_latent(mean=MEAN, only_active=True)
```

Example 31 (python):
```python
sc.pp.neighbors(adata, use_rep='X_cvae')
```

Example 32 (python):
```python
sc.tl.umap(adata)
```

Example 33 (python):
```python
sc.pl.umap(adata, color=['study', 'cell_type'], frameon=False)
```

Example 34 (unknown):
```unknown
url = 'https://drive.google.com/uc?id=1t3oMuUfueUz_caLm5jmaEYjBxVNSsfxG'
output = 'kang_tutorial.h5ad'
gdown.download(url, output, quiet=False)
```

Example 35 (python):
```python
kang = sc.read('kang_tutorial.h5ad')[:, adata.var_names].copy()
```

Example 36 (unknown):
```unknown
kang.obs['study'] = 'Kang'
```

Example 37 (python):
```python
kang.uns['terms'] = adata.uns['terms']
```

Example 38 (unknown):
```unknown
q_intr_cvae = sca.models.EXPIMAP.load_query_data(kang, intr_cvae)
```

Example 39 (unknown):
```unknown
INITIALIZING NEW NETWORK..............
Encoder Architecture:
        Input Layer in, out and cond: 1972 256 5
        Hidden Layer 1 in/out: 256 256
        Hidden Layer 2 in/out: 256 256
        Mean/Var Layer in/out: 256 282
Decoder Architecture:
        Masked linear layer in, ext_m, ext, cond, out:  282 0 0 5 1972
        with hard mask.
Last Decoder layer: softmax
```

Example 40 (unknown):
```unknown
q_intr_cvae.train(n_epochs=400, alpha_epoch_anneal=100, weight_decay=0., alpha_kl=0.1, seed=2020, use_early_stopping=True)
```

Example 41 (unknown):
```unknown
|████████------------| 41.2%  - val_loss: 519.4205793901 - val_recon_loss: 512.4798778187 - val_kl_loss: 69.40706010300
ADJUSTED LR
 |████████------------| 43.0%  - val_loss: 520.2541309703 - val_recon_loss: 513.2979486639 - val_kl_loss: 69.5618133545
Stopping early: no improvement of more than 0 nats in 20 epochs
If the early stopping criterion is too strong, please instantiate it with different parameters in the train method.
Saving best state of network...
Best State was in Epoch 150
```

Example 42 (unknown):
```unknown
q_intr_cvae.save('query_kang_tutorial')
```

Example 43 (python):
```python
kang_pbmc = sc.AnnData.concatenate(adata, kang, batch_key='batch_join', uns_merge='same')
```

Example 44 (unknown):
```unknown
kang_pbmc.obsm['X_cvae'] = q_intr_cvae.get_latent(kang_pbmc.X, kang_pbmc.obs['study'], mean=MEAN, only_active=True)
```

Example 45 (python):
```python
sc.pp.neighbors(kang_pbmc, use_rep='X_cvae')
sc.tl.umap(kang_pbmc)
```

Example 46 (unknown):
```unknown
kang_pbmc.obs['condition_joint'] = kang_pbmc.obs.condition.astype(str)
kang_pbmc.obs['condition_joint'][kang_pbmc.obs['condition_joint'].astype(str)=='nan']='control'
```

Example 47 (python):
```python
sc.pl.umap(kang_pbmc, color=['study', 'cell_type'], frameon=False, wspace=0.6)
```

Example 48 (unknown):
```unknown
... storing 'batch' as categorical
... storing 'chemistry' as categorical
... storing 'data_type' as categorical
... storing 'final_annotation' as categorical
... storing 'sample_ID' as categorical
... storing 'species' as categorical
... storing 'study' as categorical
... storing 'tissue' as categorical
... storing 'cell_type' as categorical
... storing 'orig.ident' as categorical
... storing 'stim' as categorical
... storing 'seurat_annotations' as categorical
... storing 'condition' as categorical
... storing 'condition_joint' as categorical
```

Example 49 (python):
```python
sc.pl.umap(kang_pbmc, color='condition_joint', frameon=False, wspace=0.6)
```

Example 50 (unknown):
```unknown
kang_pbmc.uns['directions']
```

Example 51 (python):
```python
q_intr_cvae.latent_directions(adata=kang_pbmc)
```

Example 52 (python):
```python
q_intr_cvae.latent_enrich(groups='condition_joint', comparison='control', use_directions=True, adata=kang_pbmc)
```

Example 53 (unknown):
```unknown
fig = sca.plotting.plot_abs_bfs(kang_pbmc, yt_step=0.8, scale_y=2.5, fontsize=7)
```

Example 54 (unknown):
```unknown
INTERFERON_ALPHA_BETA_SIGNALING
```

Example 55 (unknown):
```unknown
terms = kang_pbmc.uns['terms']
select_terms = ['INTERFERON_SIGNALING', 'INTERFERON_ALPHA_BETA_SIGNALIN', 'SIGNALING_BY_THE_B_CELL_RECEPT']
idx = [terms.index(term) for term in select_terms]
```

Example 56 (unknown):
```unknown
latents = (q_intr_cvae.get_latent(kang_pbmc.X, kang_pbmc.obs['study'], mean=MEAN) * kang_pbmc.uns['directions'])[:, idx]
```

Example 57 (unknown):
```unknown
kang_pbmc.obs['INTERFERON_SIGNALING'] = latents[:, 0]
kang_pbmc.obs['INTERFERON_ALPHA_BETA_SIGNALIN'] = latents[:, 1]

kang_pbmc.obs['SIGNALING_BY_THE_B_CELL_RECEPT'] = latents[:, 2]
```

Example 58 (python):
```python
sc.pl.scatter(kang_pbmc, x='INTERFERON_ALPHA_BETA_SIGNALIN', y='SIGNALING_BY_THE_B_CELL_RECEPT', color='condition_joint', size=10)
```

Example 59 (python):
```python
sc.pl.scatter(kang_pbmc, x='INTERFERON_SIGNALING', y='SIGNALING_BY_THE_B_CELL_RECEPT', color='condition_joint', size=10)
```

Example 60 (python):
```python
sc.pl.scatter(kang_pbmc, x='INTERFERON_ALPHA_BETA_SIGNALIN', y='SIGNALING_BY_THE_B_CELL_RECEPT', color='cell_type', size=10)
```

---

## Reference maping using scGen - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/scgen_map_query.html

**Contents:**
- Reference maping using scGen
- set relevant anndata.obs labels and training hyperparameters
- Download Dataset and split into reference dataset and query dataset
- original uncorrected data UMAP
- Create scGen model and train it on reference dataset
  - Correct batches in reference data
- Project query on top of the reference
- Plot the latent space of integrated query and reference
- Plot corrected gene expression space of integrated query and reference

In this tutorial, we are going to build a reference atlas using scGen and also map two new query datasets on the top of the reference atlas.

Note: scGen requires cell-type labels for data integration. The method outputs both corrected gene expression and also latent space.

Imortant note : scGen requires normalized and log-transformed data in ``adata.X``

As observed above these Pancreas studies are seperated accroding to source of study

Here we use the CelSeq2 and SS2 studies as query data and the other 3 studies to build as reference atlas.

Create the scgen model instance

This function returns corrected gene expression in adata.X, raw uncorrected data in adata.obsm["original_data"]. Also it returns uncorrected data in adata.layers["original_data"].

The low-dimensional corrected latent space in adata.obsm["latent_corrected"]

Corrected gene expression

We an also use low-dim corrected reference data

After training, the model can be saved for later use and projection of new query studies

query data needs to be preprocessed same way as reference data with same genes

This function need pretrained reference model, corrected gene expression from reference data and incorrected query data

**Examples:**

Example 1 (python):
```python
import os
import sys
sys.path.insert(0, "../")

import warnings
warnings.simplefilter(action='ignore', category=FutureWarning)
warnings.simplefilter(action='ignore', category=UserWarning)
```

Example 2 (python):
```python
import scanpy as sc
import scarches as sca
from scarches.dataset.trvae.data_handling import remove_sparsity
import matplotlib.pyplot as plt
import numpy as np
import gdown
```

Example 3 (python):
```python
sc.settings.set_figure_params(dpi=200, frameon=False)
sc.set_figure_params(dpi=200)
sc.set_figure_params(figsize=(4, 4))
```

Example 4 (unknown):
```unknown
condition_key = 'study'
cell_type_key = 'cell_type'
target_conditions = ['Pancreas CelSeq2', 'Pancreas SS2']


epoch = 50

early_stopping_kwargs = {
    "early_stopping_metric": "val_loss",
    "patience": 20,
    "threshold": 0,
    "reduce_lr": True,
    "lr_patience": 13,
    "lr_factor": 0.1,
}
```

Example 5 (unknown):
```unknown
url = 'https://drive.google.com/uc?id=1ehxgfHTsMZXy6YzlFKGJOsBKQ5rrvMnd'
output = 'pancreas.h5ad'
gdown.download(url, output, quiet=False)
```

Example 6 (unknown):
```unknown
Downloading...
From: https://drive.google.com/uc?id=1ehxgfHTsMZXy6YzlFKGJOsBKQ5rrvMnd
To: /home/mo/projects/scarches/notebooks/pancreas.h5ad
126MB [00:01, 102MB/s]
```

Example 7 (unknown):
```unknown
'pancreas.h5ad'
```

Example 8 (python):
```python
adata = sc.read('pancreas.h5ad')
```

Example 9 (python):
```python
sc.pp.neighbors(adata)
```

Example 10 (python):
```python
WARNING: You’re trying to run this on 1000 dimensions of `.X`, if you really want this, set `use_rep='X'`.
         Falling back to preprocessing with `sc.pp.pca` and default params.
```

Example 11 (python):
```python
sc.tl.umap(adata)
```

Example 12 (python):
```python
sc.pl.umap(adata, color=['study', 'cell_type'],
           frameon=False, wspace=0.6)
```

Example 13 (python):
```python
adata = remove_sparsity(adata) # remove sparsity
source_adata = adata[~adata.obs[condition_key].isin(target_conditions)].copy()
target_adata = adata[adata.obs[condition_key].isin(target_conditions)].copy()
```

Example 14 (python):
```python
network = sca.models.scgen(adata = source_adata,
                           hidden_layer_sizes=[256,128])
```

Example 15 (unknown):
```unknown
INITIALIZING NEW NETWORK..............
Encoder Architecture:
        Input Layer in, out: 1000 256
        Hidden Layer 1 in/out: 256 128
        Mean/Var Layer in/out: 128 10
Decoder Architecture:
        First Layer in, out 10 128
        Hidden Layer 1 in/out: 128 256
        Output Layer in/out:  256 1000
```

Example 16 (unknown):
```unknown
network.train(n_epochs=epoch, early_stopping_kwargs = early_stopping_kwargs)
```

Example 17 (unknown):
```unknown
|████████████████████| 100.0%  - epoch_loss: 1.9351395184 - val_loss: 1.8963928728
Saving best state of network...
Best State was in Epoch 87
```

Example 18 (python):
```python
adata.obsm["original_data"]
```

Example 19 (python):
```python
adata.layers["original_data"]
```

Example 20 (python):
```python
adata.obsm["latent_corrected"]
```

Example 21 (python):
```python
corrected_reference_adata = network.batch_removal(source_adata, batch_key="study", cell_label_key="cell_type",return_latent=True)
```

Example 22 (python):
```python
sc.pp.neighbors(corrected_reference_adata)
sc.tl.umap(corrected_reference_adata)
sc.pl.umap(corrected_reference_adata, color=["study", "cell_type"], wspace=.5, frameon=False)
```

Example 23 (python):
```python
WARNING: You’re trying to run this on 1000 dimensions of `.X`, if you really want this, set `use_rep='X'`.
         Falling back to preprocessing with `sc.pp.pca` and default params.
... storing 'cell_type' as categorical
```

Example 24 (python):
```python
sc.pp.neighbors(corrected_reference_adata, use_rep="latent_corrected")
sc.tl.umap(corrected_reference_adata)
sc.pl.umap(corrected_reference_adata,
           color=['study', 'cell_type'],
           frameon=False,
           wspace=0.6,
           )
```

Example 25 (unknown):
```unknown
ref_path = './ref_model/'
network.save(ref_path, overwrite=True)
```

Example 26 (unknown):
```unknown
os.getcwd()
```

Example 27 (unknown):
```unknown
'/home/mo/projects/scarches/notebooks'
```

Example 28 (python):
```python
# here we pass the saved model from a file to the map query
integrated_query = sca.models.scgen.map_query_data(reference_model = network,
                                                   corrected_reference = corrected_reference_adata,
                                                   query = target_adata,
                                                   batch_key = 'study',
                                                   return_latent=True)
```

Example 29 (unknown):
```unknown
INITIALIZING NEW NETWORK..............
Encoder Architecture:
        Input Layer in, out: 1000 256
        Hidden Layer 1 in/out: 256 128
        Mean/Var Layer in/out: 128 10
Decoder Architecture:
        First Layer in, out 10 128
        Hidden Layer 1 in/out: 128 256
        Output Layer in/out:  256 1000
```

Example 30 (python):
```python
sc.pp.neighbors(integrated_query, use_rep="latent_corrected")
sc.tl.umap(integrated_query)
sc.pl.umap(
    integrated_query,
    color=["study", "cell_type"],
    frameon=False,
    wspace=0.6)
```

Example 31 (unknown):
```unknown
... storing 'batch' as categorical
... storing 'study' as categorical
... storing 'cell_type' as categorical
... storing 'original_batch' as categorical
```

Example 32 (python):
```python
sc.pp.neighbors(integrated_query)
sc.tl.umap(integrated_query)
sc.pl.umap(
    integrated_query,
    color=["study", "cell_type"],
    frameon=False,
    wspace=0.6)
```

Example 33 (python):
```python
WARNING: You’re trying to run this on 1000 dimensions of `.X`, if you really want this, set `use_rep='X'`.
         Falling back to preprocessing with `sc.pp.pca` and default params.
```

---

## Plotting - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/api/plotting.html

**Contents:**
- Plotting

plot_latent([show, save, dir_path, ...])

get_classification_accuracy

name = ‘scanvi_latent.png’

name = f’{dir_path}.png’

Plot the absolute bayes scores rankings.

Draws Sankey diagram for the given data. :param data: array with 2 columns. One for predictions and another for true values. :type data: ndarray :param save_path: Path to save the drawn Sankey diagram. if None, the diagram will not be saved. :type save_path: str :param show: if True will show the diagram. :type show: bool :param kwargs: additional arguments for diagram configuration. See _alluvial.plot function.

**Examples:**

Example 1 (unknown):
```unknown
plot_latent
```

Example 2 (unknown):
```unknown
_alluvial.plot
```

Example 3 (unknown):
```unknown
SCVI_EVAL.get_asw()
```

Example 4 (unknown):
```unknown
SCVI_EVAL.get_classification_accuracy()
```

Example 5 (unknown):
```unknown
SCVI_EVAL.get_ebm()
```

Example 6 (unknown):
```unknown
SCVI_EVAL.get_f1_score()
```

Example 7 (unknown):
```unknown
SCVI_EVAL.get_knn_purity()
```

Example 8 (unknown):
```unknown
SCVI_EVAL.get_latent_score()
```

Example 9 (unknown):
```unknown
SCVI_EVAL.get_model_arch()
```

Example 10 (unknown):
```unknown
SCVI_EVAL.get_nmi()
```

Example 11 (unknown):
```unknown
SCVI_EVAL.latent_as_anndata()
```

Example 12 (unknown):
```unknown
SCVI_EVAL.plot_history()
```

Example 13 (unknown):
```unknown
SCVI_EVAL.plot_latent()
```

Example 14 (unknown):
```unknown
TRVAE_EVAL.get_asw()
```

Example 15 (unknown):
```unknown
TRVAE_EVAL.get_ebm()
```

Example 16 (unknown):
```unknown
TRVAE_EVAL.get_knn_purity()
```

Example 17 (unknown):
```unknown
TRVAE_EVAL.get_latent_score()
```

Example 18 (unknown):
```unknown
TRVAE_EVAL.get_model_arch()
```

Example 19 (unknown):
```unknown
TRVAE_EVAL.get_nmi()
```

Example 20 (unknown):
```unknown
TRVAE_EVAL.latent_as_anndata()
```

Example 21 (unknown):
```unknown
TRVAE_EVAL.plot_history()
```

Example 22 (unknown):
```unknown
TRVAE_EVAL.plot_latent()
```

Example 23 (unknown):
```unknown
plot_abs_bfs()
```

Example 24 (unknown):
```unknown
sankey_diagram()
```

---

## Advanced tutorial for query to reference mapping using expiMap with de novo learned gene programs - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/expimap_surgery_pipeline_advanced.html

**Contents:**
- Advanced tutorial for query to reference mapping using expiMap with de novo learned gene programs
- Download reference and do preprocessing
- Example with constrained and unconstrained extension nodes
- Train the reference.
- Referece mapping while learning new varation from query data with extension nodes
- Analysis of the extension nodes for reference + query dataset

.X should contain raw counts.

Read the Reactome annotations, make a binary matrix where rows represent gene symbols and columns represent the terms, and add the annotations matrix to the reference dataset. The binary matrix of annotations is stored in adata.varm['I']. Note that only terms with minimum of 12 genes in the reference dataset are retained.

Remove all genes which are not present in the Reactome annotations.

For a better model performance it is necessary to select HVGs. We are doing this by applying the scanpy.pp function highly_variable_genes(). The n_top_genes is set to 2000 here. However, for more complicated datasets you might have to increase number of genes to capture more diversity in the data.

Filter out any annotations (terms) with less than 12 genes.

Filter out genes not present in any retained terms after selection of HVGs.

Put the count data back to adata.X.

Later, we will use a query dataset that contains IFN-beta stimulated and unstimulated PBMC cells.

Here, we remove some Interferon beta and B cell specific signals from the reference by dropping some related terms from the annotation matrix. The signals corresponding to these terms will be recovered later with the extension nodes added in the query at the surgery step.

Select the interferon beta annotations from the loaded Reactome pathway database for removal.

Select the annotations related to B cells for removal.

Store the ‘SIGNALING_BY_THE_B_CELL_RECEPT’ annotation separately.

Remove the selected annotations.

Remove B cells from the reference.

See https://docs.scarches.org/en/latest/training_tips.html for the recommendation on hyperparameter choice.

The Kang dataset contains control and IFN-beta stimulated cells. We use this as the query dataset.

Add 3 unconstrained (to capture de novo programs) and one constrained nodes, where the constrain represents the ‘SIGNALING_BY_THE_B_CELL_RECEPT’ term. Note that this term was dropped when the reference model was learned. Also use HSIC regularization for the unconstrained nodes to encourge independence of learned de novo gene programs.

Train with hypeparameters:

gamma_ext - L1 regularization coefficient for the new unconstrained nodes. Specifies the strength of sparcity enforcement for these nodes.

gamma_epoch_anneal - number of epochs for gamma_ext annealing.

alpha_l1 - L1 regularization coefficient for the soft mask of the new constrained node.

beta - HSIC regularization coefficient for the unconstrained nodes, enforces their independence from the old reference nodes and from each other if hsic_one_vs_all=True.

This adds extension nodes’ names to kang_pbmc.uns['terms'].

Do gene set enrichment test for condition in reference + query using Bayes Factors.

Do gene set enrichment test for cell types in reference + query control using Bayes Factors.

Plot the latent variables for query + reference corresponding to the constrained and unconstrained extension nodes.

Note that the signal associated with the program learned by unconstrained_2 was enriched in stimulated condition compared to control. Here, the cells are separated by their latent scores for unconstrained_2, which suggests that this node is indeed capturing the variation induced by IFN-beta stimulation.

Recall that unconstrained_1 was differentially enriched in CD14+ Monocytes. Therefore, this node is capturing the CD14+ Monocyte cell type variation.

Get genes from extension nodes sorted by their absolute weights in the decoder. Higher absolute value of the weight means that this gene is affected more by the gene program.

Note that unconstrained_2 was capturing the variation induced by IFN-beta stimulation. Here, the genes from the Interferon Induced Protein gene family have the largest absolute weights in the program captured by this unconstrained node, certifying that the learned program is indeed capturing variations in gene expression due to activity of the inteferon signalling, which was induced by IFN-beta stimulation.

**Examples:**

Example 1 (python):
```python
import warnings
warnings.simplefilter(action='ignore')
```

Example 2 (python):
```python
import scanpy as sc
import torch
import scarches as sca
import numpy as np
import gdown
```

Example 3 (unknown):
```unknown
Global seed set to 0
```

Example 4 (python):
```python
sc.set_figure_params(frameon=False)
sc.set_figure_params(dpi=200)
sc.set_figure_params(figsize=(4, 4))
torch.set_printoptions(precision=3, sci_mode=False, edgeitems=7)
```

Example 5 (unknown):
```unknown
url = 'https://drive.google.com/uc?id=1Rnm-XKEqPLdOq3lpa3ka2aV4bOXVCLP0'
output = 'pbmc_tutorial.h5ad'
gdown.download(url, output, quiet=False)
```

Example 6 (unknown):
```unknown
Downloading...
From: https://drive.google.com/uc?id=1Rnm-XKEqPLdOq3lpa3ka2aV4bOXVCLP0
To: C:\Users\sergei.rybakov\projects\notebooks\pbmc_tutorial.h5ad
100%|███████████████████████████████████████████████████████████████████████████████| 231M/231M [00:42<00:00, 5.39MB/s]
```

Example 7 (unknown):
```unknown
'pbmc_tutorial.h5ad'
```

Example 8 (python):
```python
adata = sc.read('pbmc_tutorial.h5ad')
```

Example 9 (python):
```python
adata.X = adata.layers["counts"].copy()
```

Example 10 (python):
```python
adata.varm['I']
```

Example 11 (unknown):
```unknown
url = 'https://drive.google.com/uc?id=1136LntaVr92G1MphGeMVcmpE0AqcqM6c'
output = 'reactome.gmt'
gdown.download(url, output, quiet=False)
```

Example 12 (python):
```python
sca.utils.add_annotations(adata, 'reactome.gmt', min_genes=12, clean=True)
```

Example 13 (python):
```python
adata._inplace_subset_var(adata.varm['I'].sum(1)>0)
```

Example 14 (unknown):
```unknown
highly_variable_genes()
```

Example 15 (unknown):
```unknown
n_top_genes
```

Example 16 (python):
```python
sc.pp.normalize_total(adata)
```

Example 17 (python):
```python
sc.pp.log1p(adata)
```

Example 18 (python):
```python
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=2000,
    batch_key="batch",
    subset=True)
```

Example 19 (python):
```python
select_terms = adata.varm['I'].sum(0)>12
```

Example 20 (python):
```python
adata.uns['terms'] = np.array(adata.uns['terms'])[select_terms].tolist()
```

Example 21 (python):
```python
adata.varm['I'] = adata.varm['I'][:, select_terms]
```

Example 22 (python):
```python
adata._inplace_subset_var(adata.varm['I'].sum(1)>0)
```

Example 23 (python):
```python
adata.X = adata.layers["counts"].copy()
```

Example 24 (unknown):
```unknown
rm_terms = ['INTERFERON_SIGNALING', 'INTERFERON_ALPHA_BETA_SIGNALIN',
            'CYTOKINE_SIGNALING_IN_IMMUNE_S', 'ANTIVIRAL_MECHANISM_BY_IFN_STI']
```

Example 25 (unknown):
```unknown
rm_terms += ['SIGNALING_BY_THE_B_CELL_RECEPT', 'MHC_CLASS_II_ANTIGEN_PRESENTAT']
```

Example 26 (python):
```python
ix_f = []
for t in rm_terms:
    ix_f.append(adata.uns['terms'].index(t))
```

Example 27 (python):
```python
query_mask = adata.varm['I'][:, ix_f[4]][:, None].copy()
```

Example 28 (python):
```python
adata.varm['I'] = np.delete(adata.varm['I'], ix_f, axis=1)
```

Example 29 (python):
```python
adata.uns['terms'] = [term for term in adata.uns['terms'] if term not in rm_terms]
```

Example 30 (unknown):
```unknown
rm_b = ["B", "CD10+ B cells"]
```

Example 31 (python):
```python
adata = adata[~adata.obs['cell_type'].isin(rm_b)].copy()
```

Example 32 (python):
```python
intr_cvae = sca.models.EXPIMAP(
    adata=adata,
    condition_key='study',
    hidden_layer_sizes=[300, 300, 300],
    recon_loss='nb'
)
```

Example 33 (unknown):
```unknown
INITIALIZING NEW NETWORK..............
Encoder Architecture:
        Input Layer in, out and cond: 1972 300 4
        Hidden Layer 1 in/out: 300 300
        Hidden Layer 2 in/out: 300 300
        Mean/Var Layer in/out: 300 276
Decoder Architecture:
        Masked linear layer in, ext_m, ext, cond, out:  276 0 0 4 1972
        with hard mask.
Last Decoder layer: softmax
```

Example 34 (unknown):
```unknown
ALPHA = 0.7
```

Example 35 (unknown):
```unknown
early_stopping_kwargs = {
    "early_stopping_metric": "val_unweighted_loss",
    "threshold": 0,
    "patience": 50,
    "reduce_lr": True,
    "lr_patience": 13,
    "lr_factor": 0.1,
}
intr_cvae.train(
    n_epochs=400,
    alpha_epoch_anneal=100,
    alpha=ALPHA,
    alpha_kl=0.5,
    weight_decay=0.,
    early_stopping_kwargs=early_stopping_kwargs,
    use_early_stopping=True,
    seed=2020
)
```

Example 36 (unknown):
```unknown
Init the group lasso proximal operator for the main terms.
 |██████████████------| 72.2%  - val_loss: 935.2109799592 - val_recon_loss: 909.6967879586 - val_kl_loss: 51.0283828404208
ADJUSTED LR
 |███████████████-----| 76.8%  - val_loss: 934.3165150518 - val_recon_loss: 908.9699786642 - val_kl_loss: 50.6930810680
ADJUSTED LR
 |████████████████----| 80.2%  - val_loss: 934.5560806938 - val_recon_loss: 909.1601987092 - val_kl_loss: 50.7917618130
ADJUSTED LR
 |████████████████----| 83.5%  - val_loss: 934.7631597104 - val_recon_loss: 909.4011548913 - val_kl_loss: 50.7240132871
ADJUSTED LR
 |█████████████████---| 86.8%  - val_loss: 934.5707238239 - val_recon_loss: 909.2114868164 - val_kl_loss: 50.7184793224
ADJUSTED LR
 |█████████████████---| 89.5%  - val_loss: 934.3915139903 - val_recon_loss: 909.0323433254 - val_kl_loss: 50.7183265686
Stopping early: no improvement of more than 0 nats in 50 epochs
If the early stopping criterion is too strong, please instantiate it with different parameters in the train method.
Saving best state of network...
Best State was in Epoch 306
```

Example 37 (unknown):
```unknown
url = 'https://drive.google.com/uc?id=1t3oMuUfueUz_caLm5jmaEYjBxVNSsfxG'
output = 'kang_tutorial.h5ad'
gdown.download(url, output, quiet=False)
```

Example 38 (python):
```python
kang = sc.read('kang_tutorial.h5ad')[:, adata.var_names].copy()
```

Example 39 (unknown):
```unknown
kang.obs['study'] = 'Kang'
```

Example 40 (python):
```python
kang.uns['terms'] = adata.uns['terms']
```

Example 41 (unknown):
```unknown
q_intr_cvae = sca.models.EXPIMAP.load_query_data(kang, intr_cvae,
                                                 unfreeze_ext=True,
                                                 new_n_ext=3,
                                                 new_n_ext_m=1,
                                                 new_ext_mask=query_mask.T,
                                                 new_soft_ext_mask=True,
                                                 use_hsic=True,
                                                 hsic_one_vs_all=True
                                                )
```

Example 42 (unknown):
```unknown
INITIALIZING NEW NETWORK..............
Encoder Architecture:
        Input Layer in, out and cond: 1972 300 5
        Hidden Layer 1 in/out: 300 300
        Hidden Layer 2 in/out: 300 300
        Mean/Var Layer in/out: 300 276
        Expanded Mean/Var Layer in/out: 300 4
Decoder Architecture:
        Masked linear layer in, ext_m, ext, cond, out:  276 1 3 5 1972
        with hard mask.
Last Decoder layer: softmax
```

Example 43 (unknown):
```unknown
gamma_epoch_anneal
```

Example 44 (unknown):
```unknown
hsic_one_vs_all=True
```

Example 45 (unknown):
```unknown
q_intr_cvae.train(
    n_epochs=250,
    alpha_epoch_anneal=120,
    alpha_kl=0.22,
    weight_decay=0.,
    alpha_l1=0.96,
    gamma_ext=0.7,
    gamma_epoch_anneal=50,
    beta=3.,
    seed=2020,
    use_early_stopping=False
)
```

Example 46 (unknown):
```unknown
Init the L1 proximal operator for the unannotated extension.
Init the soft mask proximal operator for the annotated extension.
 |████████████████████| 100.0%  - val_hsic_loss: 0.2133808624 - val_loss: 517.5771179199 - val_recon_loss: 501.4962740811 - val_kl_loss: 70.1850114302
```

Example 47 (python):
```python
kang_pbmc = sc.AnnData.concatenate(adata, kang, batch_key='batch_join', uns_merge='same')
```

Example 48 (unknown):
```unknown
kang_pbmc.obs['condition_joint'] = kang_pbmc.obs.condition.astype(str)
kang_pbmc.obs['condition_joint'][kang_pbmc.obs['condition_joint'].astype(str)=='nan']='control'
```

Example 49 (unknown):
```unknown
kang_pbmc.uns['terms']
```

Example 50 (python):
```python
q_intr_cvae.update_terms(adata=kang_pbmc)
```

Example 51 (python):
```python
q_intr_cvae.latent_directions(adata=kang_pbmc)
```

Example 52 (python):
```python
q_intr_cvae.latent_enrich(groups='condition_joint', comparison='control', use_directions=True, adata=kang_pbmc)
```

Example 53 (unknown):
```unknown
fig = sca.plotting.plot_abs_bfs(kang_pbmc, yt_step=0.8, scale_y=2.5, fontsize=7)
```

Example 54 (python):
```python
kang_pbmc_control = kang_pbmc[kang_pbmc.obs['condition_joint']=='control'].copy()

q_intr_cvae.latent_enrich(groups='cell_type', use_directions=True, adata=kang_pbmc_control, n_sample=10000)
```

Example 55 (unknown):
```unknown
fig = sca.plotting.plot_abs_bfs(kang_pbmc_control, n_cols=3, scale_y=2.6, yt_step=0.6)
```

Example 56 (unknown):
```unknown
fig.set_size_inches(16, 34)
```

Example 57 (unknown):
```unknown
terms = kang_pbmc.uns['terms']
select_terms = ['constrained_0', 'unconstrained_0', 'unconstrained_1', 'unconstrained_2']
idx = [terms.index(term) for term in select_terms]
```

Example 58 (unknown):
```unknown
latents = (q_intr_cvae.get_latent(kang_pbmc.X, kang_pbmc.obs['study'], mean=False) * kang_pbmc.uns['directions'])[:, idx]
```

Example 59 (unknown):
```unknown
kang_pbmc.obs['constrained_0'] = latents[:, 0]

kang_pbmc.obs['unconstrained_0'] = latents[:, 1]
kang_pbmc.obs['unconstrained_1'] = latents[:, 2]
kang_pbmc.obs['unconstrained_2'] = latents[:, 3]
```

Example 60 (python):
```python
sc.pl.scatter(kang_pbmc, x='unconstrained_2', y='constrained_0', color='condition_joint', size=10)
```

Example 61 (unknown):
```unknown
unconstrained_2
```

Example 62 (unknown):
```unknown
unconstrained_2
```

Example 63 (python):
```python
sc.pl.scatter(kang_pbmc, x='unconstrained_2', y='constrained_0', color='cell_type', size=10)
```

Example 64 (python):
```python
sc.pl.scatter(kang_pbmc, x='unconstrained_1', y='unconstrained_0', color='cell_type', size=10)
```

Example 65 (unknown):
```unknown
unconstrained_1
```

Example 66 (unknown):
```unknown
q_intr_cvae.term_genes('constrained_0', terms=kang_pbmc.uns['terms'])
```

Example 67 (unknown):
```unknown
q_intr_cvae.term_genes('unconstrained_1', terms=kang_pbmc.uns['terms'])
```

Example 68 (unknown):
```unknown
q_intr_cvae.term_genes('unconstrained_2', terms=kang_pbmc.uns['terms'])
```

Example 69 (unknown):
```unknown
unconstrained_2
```

---

## Build reference atlas from scratch - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/reference_building_from_scratch.html

**Contents:**
- Build reference atlas from scratch
- Download raw Dataset
- Create SCVI model and train it on reference dataset
- Use pretrained reference model and apply surgery with a new query dataset to get a bigger reference atlas
- Get latent representation of reference + query dataset and compute UMAP

We now split the data into reference and query dataset to simulate the building process. Here we use the ‘10X’ batch as query data.

For a better model performance it is necessary to select HVGs. We are doing this by applying the scanpy.pp function highly_variable_genes(). The n_top_genes is set to 2000 here. However, if you have more complicated datasets you might have to increase number of genes to capture more diversity in the data.

For consistency we set adata.X to be raw counts. In other datasets that may be already the case

Remember that the adata file has to have count data in adata.X for SCVI/SCANVI if not further specified.

Create the SCVI model instance with ZINB loss as default. Insert “gene_likelihood=’nb’,” to change the reconstruction loss to NB loss.

The resulting latent representation of the data can then be visualized with UMAP

After pretraining the model can be saved for later use or also be uploaded for other researchers with via Zenodo. For the second option please also have a look at the Zenodo notebook.

Since the model requires the datasets to have the same genes we also filter the query dataset to have the same genes as the reference dataset.

We then can apply the model surgery with the new query dataset:

And again we can save or upload the retrained model for later use or additional extensions.

**Examples:**

Example 1 (python):
```python
import os
os.chdir('../')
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
sc.settings.set_figure_params(dpi=200, frameon=False)
sc.set_figure_params(dpi=200)
sc.set_figure_params(figsize=(4, 4))
torch.set_printoptions(precision=3, sci_mode=False, edgeitems=7)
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
To: /Users/chelseaalexandra.bright/theislab/scarches/pbmc.h5ad
100%|██████████| 2.06G/2.06G [01:13<00:00, 28.0MB/s]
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
target_conditions = ["10X"]
source_adata = adata[~adata.obs.study.isin(target_conditions)].copy()
target_adata = adata[adata.obs.study.isin(target_conditions)].copy()
print(source_adata)
print(target_adata)
```

Example 11 (unknown):
```unknown
AnnData object with n_obs × n_vars = 22779 × 12303
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue'
    layers: 'counts'
AnnData object with n_obs × n_vars = 10727 × 12303
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue'
    layers: 'counts'
```

Example 12 (python):
```python
source_adata.raw = source_adata
```

Example 13 (python):
```python
source_adata
```

Example 14 (unknown):
```unknown
AnnData object with n_obs × n_vars = 22779 × 12303
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue'
    layers: 'counts'
```

Example 15 (python):
```python
sc.pp.normalize_total(source_adata)
```

Example 16 (python):
```python
sc.pp.log1p(source_adata)
```

Example 17 (python):
```python
sc.pp.highly_variable_genes(
    source_adata,
    n_top_genes=2000,
    batch_key="batch",
    subset=True)
```

Example 18 (python):
```python
source_adata.X = source_adata.raw[:, source_adata.var_names].X
```

Example 19 (python):
```python
source_adata
```

Example 20 (unknown):
```unknown
AnnData object with n_obs × n_vars = 22779 × 2000
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue'
    var: 'highly_variable', 'means', 'dispersions', 'dispersions_norm', 'highly_variable_nbatches', 'highly_variable_intersection'
    uns: 'log1p', 'hvg'
    layers: 'counts'
```

Example 21 (python):
```python
sca.models.SCVI.setup_anndata(source_adata, batch_key="batch")
```

Example 22 (python):
```python
INFO     Using batches from adata.obs["batch"]
INFO     No label_key inputted, assuming all cells have same label
INFO     Using data from adata.X
INFO     Computing library size prior per batch
INFO     Successfully registered anndata object containing 22779 cells, 2000 vars, 9 batches,
         1 labels, and 0 proteins. Also registered 0 extra categorical covariates and 0 extra
         continuous covariates.
INFO     Please do not further modify adata until model is trained.
```

Example 23 (python):
```python
vae = sca.models.SCVI(
    source_adata,
    n_layers=2,
    encode_covariates=True,
    deeply_inject_covariates=False,
    use_layer_norm="both",
    use_batch_norm="none",
)
```

Example 24 (unknown):
```unknown
early_stopping_kwargs = {
    "early_stopping_metric": "elbo",
    "save_best_state_metric": "elbo",
    "patience": 10,
    "threshold": 0,
    "reduce_lr_on_plateau": True,
    "lr_patience": 8,
    "lr_factor": 0.1,
}
vae.train(n_epochs=500, frequency=1, early_stopping_kwargs=early_stopping_kwargs)
```

Example 25 (unknown):
```unknown
INFO     Training for 500 epochs
INFO     KL warmup for 400 epochs
Training...:  19%|█▊        | 93/500 [02:04<09:08,  1.35s/it]INFO     Reducing LR on epoch 93.
Training...:  27%|██▋       | 133/500 [02:58<08:23,  1.37s/it]INFO     Reducing LR on epoch 133.
Training...:  38%|███▊      | 188/500 [04:13<06:59,  1.34s/it]INFO     Reducing LR on epoch 188.
Training...:  40%|███▉      | 198/500 [04:26<06:41,  1.33s/it]INFO     Reducing LR on epoch 198.
Training...:  42%|████▏     | 208/500 [04:39<06:31,  1.34s/it]INFO     Reducing LR on epoch 208.
Training...:  42%|████▏     | 210/500 [04:42<06:25,  1.33s/it]INFO    
         Stopping early: no improvement of more than 0 nats in 10 epochs
INFO     If the early stopping criterion is too strong, please instantiate it with different
         parameters in the train method.
Training...:  42%|████▏     | 210/500 [04:43<06:32,  1.35s/it]
INFO     Training is still in warming up phase. If your applications rely on the posterior
         quality, consider training for more epochs or reducing the kl warmup.
INFO     Training time:  201 s. / 500 epochs
```

Example 26 (python):
```python
reference_latent = sc.AnnData(vae.get_latent_representation())
reference_latent.obs["cell_type"] = source_adata.obs["final_annotation"].tolist()
reference_latent.obs["batch"] = source_adata.obs["batch"].tolist()
```

Example 27 (python):
```python
sc.pp.neighbors(reference_latent, n_neighbors=8)
sc.tl.leiden(reference_latent)
sc.tl.umap(reference_latent)
sc.pl.umap(reference_latent,
           color=['batch', 'cell_type'],
           frameon=False,
           wspace=0.6,
           )
```

Example 28 (unknown):
```unknown
... storing 'cell_type' as categorical
... storing 'batch' as categorical
```

Example 29 (unknown):
```unknown
ref_path = 'ref_model/'
vae.save(ref_path, overwrite=True)
```

Example 30 (python):
```python
target_adata
```

Example 31 (unknown):
```unknown
AnnData object with n_obs × n_vars = 10727 × 12303
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue'
    layers: 'counts'
```

Example 32 (python):
```python
target_adata = target_adata[:, source_adata.var_names]
target_adata
```

Example 33 (unknown):
```unknown
View of AnnData object with n_obs × n_vars = 10727 × 2000
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue'
    layers: 'counts'
```

Example 34 (python):
```python
model = sca.models.SCVI.load_query_data(
    target_adata,
    ref_path,
    freeze_dropout = True,
)
```

Example 35 (unknown):
```unknown
Trying to set attribute `.uns` of view, copying.
```

Example 36 (python):
```python
INFO     .obs[_scvi_labels] not found in target, assuming every cell is same category
INFO     Using data from adata.X
INFO     Computing library size prior per batch
INFO     Registered keys:['X', 'batch_indices', 'local_l_mean', 'local_l_var', 'labels']
INFO     Successfully registered anndata object containing 10727 cells, 2000 vars, 10
         batches, 1 labels, and 0 proteins. Also registered 0 extra categorical covariates
         and 0 extra continuous covariates.
```

Example 37 (unknown):
```unknown
model.train(n_epochs=500, frequency=1, early_stopping_kwargs=early_stopping_kwargs, weight_decay=0)
```

Example 38 (unknown):
```unknown
INFO     Training for 500 epochs
INFO     KL warmup for 400 epochs
Training...:  12%|█▏        | 61/500 [00:33<04:03,  1.80it/s]INFO     Reducing LR on epoch 61.
Training...:  14%|█▍        | 72/500 [00:39<03:52,  1.84it/s]INFO     Reducing LR on epoch 72.
Training...:  15%|█▍        | 74/500 [00:40<03:52,  1.83it/s]INFO    
         Stopping early: no improvement of more than 0 nats in 10 epochs
INFO     If the early stopping criterion is too strong, please instantiate it with different
         parameters in the train method.
Training...:  15%|█▍        | 74/500 [00:41<03:58,  1.79it/s]
INFO     Training is still in warming up phase. If your applications rely on the posterior
         quality, consider training for more epochs or reducing the kl warmup.
INFO     Training time:  26 s. / 500 epochs
```

Example 39 (python):
```python
query_latent = sc.AnnData(model.get_latent_representation())
query_latent.obs['cell_type'] = target_adata.obs["final_annotation"].tolist()
query_latent.obs['batch'] = target_adata.obs["batch"].tolist()
```

Example 40 (python):
```python
sc.pp.neighbors(query_latent)
sc.tl.leiden(query_latent)
sc.tl.umap(query_latent)
plt.figure()
sc.pl.umap(
    query_latent,
    color=["batch", "cell_type"],
    frameon=False,
    wspace=0.6,
)
```

Example 41 (unknown):
```unknown
... storing 'cell_type' as categorical
... storing 'batch' as categorical
```

Example 42 (unknown):
```unknown
<Figure size 320x320 with 0 Axes>
```

Example 43 (unknown):
```unknown
surgery_path = 'surgery_model'
model.save(surgery_path, overwrite=True)
```

Example 44 (python):
```python
adata_full = source_adata.concatenate(target_adata, batch_key="ref_query")
adata_full
```

Example 45 (unknown):
```unknown
AnnData object with n_obs × n_vars = 33506 × 2000
    obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue', '_scvi_batch', '_scvi_labels', '_scvi_local_l_mean', '_scvi_local_l_var', 'ref_query'
    var: 'highly_variable-0', 'means-0', 'dispersions-0', 'dispersions_norm-0', 'highly_variable_nbatches-0', 'highly_variable_intersection-0'
    layers: 'counts'
```

Example 46 (python):
```python
full_latent = sc.AnnData(model.get_latent_representation(adata=adata_full))
full_latent.obs['cell_type'] = adata_full.obs["final_annotation"].tolist()
full_latent.obs['batch'] = adata_full.obs["batch"].tolist()
```

Example 47 (python):
```python
INFO     Input adata not setup with scvi. attempting to transfer anndata setup
INFO     Using data from adata.X
INFO     Computing library size prior per batch
INFO     Registered keys:['X', 'batch_indices', 'local_l_mean', 'local_l_var', 'labels']
INFO     Successfully registered anndata object containing 33506 cells, 2000 vars, 10
         batches, 1 labels, and 0 proteins. Also registered 0 extra categorical covariates
         and 0 extra continuous covariates.
```

Example 48 (python):
```python
sc.pp.neighbors(full_latent)
sc.tl.leiden(full_latent)
sc.tl.umap(full_latent)
plt.figure()
sc.pl.umap(
    full_latent,
    color=["batch", "cell_type"],
    frameon=False,
    wspace=0.6,
)
```

Example 49 (unknown):
```unknown
... storing 'cell_type' as categorical
... storing 'batch' as categorical
```

Example 50 (unknown):
```unknown
<Figure size 320x320 with 0 Axes>
```

---

## Models - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/api/models.html

**Contents:**
- Models
- trVAE
- expiMap
- scPoli
- scVI
- scANVI
- TotalVI

Bases: BaseMixin, SurgeryMixin, CVAELatentsMixin

Model for scArches class. This class contains the implementation of Conditional Variational Auto-encoder.

adata (: ~anndata.AnnData) – Annotated data matrix. Has to be count data for ‘nb’ and ‘zinb’ loss and normalized log transformed data for ‘mse’ loss.

condition_key (String) – column name of conditions in adata.obs data frame.

conditions (List) – List of Condition names that the used data will contain to get the right encoding when used after reloading.

hidden_layer_sizes (List) – A list of hidden layer sizes for encoder network. Decoder network will be the reversed order.

latent_dim (Integer) – Bottleneck layer (z) size.

dr_rate (Float) – Dropput rate applied to all layers, if `dr_rate`==0 no dropout will be applied.

use_mmd (Boolean) – If ‘True’ an additional MMD loss will be calculated on the latent dim. ‘z’ or the first decoder layer ‘y’.

mmd_on (String) – Choose on which layer MMD loss will be calculated on if ‘use_mmd=True’: ‘z’ for latent dim or ‘y’ for first decoder layer.

mmd_boundary (Integer or None) – Choose on how many conditions the MMD loss should be calculated on. If ‘None’ MMD will be calculated on all conditions.

recon_loss (String) – Definition of Reconstruction-Loss-Method, ‘mse’, ‘nb’ or ‘zinb’.

beta (Float) – Scaling Factor for MMD loss

use_bn (Boolean) – If True batch normalization will be applied to layers.

use_ln (Boolean) – If True layer normalization will be applied to layers.

get_latent([x, c, mean, mean_var])

Map x in to the latent space. This function will feed data in encoder and return z for each sample in data. :param x: Numpy nd-array to be mapped to latent space. x has to be in shape [n_obs, input_dim]. If None, then self.adata.X is used. :param c: numpy nd-array of original (unencoded) desired labels for each sample. :param mean: return mean instead of random sample from the latent space :param mean_var: return mean and variance instead of random sample from the latent space if mean=False.

Map x in to the latent space.

load(dir_path[, adata, map_location])

Instantiate a model from the saved output. :param dir_path: Path to saved outputs. :param adata: AnnData object. If None, will check for and load anndata saved with the model. :param map_location: a function, torch.device, string or a dict specifying how to remap storage locations.

load_query_data(adata, reference_model[, ...])

Transfer Learning function for new data.

save(dir_path[, overwrite, save_anndata])

Save the state of the model. Neither the trainer optimizer state nor the trainer history are saved. :param dir_path: Path to a directory. :param overwrite: Overwrite existing data or not. If False and directory already exists at dir_path, error will be raised. :param save_anndata: If True, also saves the anndata :param anndata_write_kwargs: Kwargs for anndata write function.

train([n_epochs, lr, eps])

n_epochs – Number of epochs for training the model.

lr – Learning rate for training the model.

eps – torch.optim.Adam eps parameter

kwargs – kwargs for the TrVAE trainer.

Bases: BaseMixin, SurgeryMixin, CVAELatentsMixin

Model for scArches class. This class contains the implementation of Conditional Variational Auto-encoder.

adata (: ~anndata.AnnData) – Annotated data matrix. Has to be count data for ‘nb’ and ‘zinb’ loss and normalized log transformed data for ‘mse’ loss.

condition_key (String) – column name of conditions in adata.obs data frame.

conditions (List) – List of Condition names that the used data will contain to get the right encoding when used after reloading.

hidden_layer_sizes (List) – A list of hidden layer sizes for encoder network. Decoder network will be the reversed order.

latent_dim (Integer) – Bottleneck layer (z) size.

dr_rate (Float) – Dropput rate applied to all layers, if `dr_rate`==0 no dropout will be applied.

recon_loss (String) – Definition of Reconstruction-Loss-Method, ‘mse’ or ‘nb’.

use_l_encoder (Boolean) – If True and `decoder_last_layer`=’softmax’, libary size encoder is used.

use_bn (Boolean) – If True batch normalization will be applied to layers.

use_ln (Boolean) – If True layer normalization will be applied to layers.

mask (Array or List) – if not None, an array of 0s and 1s from utils.add_annotations to create VAE with a masked linear decoder.

mask_key (String) – A key in adata.varm for the mask if the mask is not provided.

decoder_last_layer (String or None) – The last layer of the decoder. Must be ‘softmax’ (default for ‘nb’ loss), identity(default for ‘mse’ loss), ‘softplus’, ‘exp’ or ‘relu’.

soft_mask (Boolean) – Use soft mask option. If True, the model will enforce mask with L1 regularization instead of multipling weight of the linear decoder by the binary mask.

n_ext (Integer) – Number of unconstarined extension terms. Used for query mapping.

n_ext_m (Integer) – Number of constrained extension terms. Used for query mapping.

use_hsic (Boolean) – If True, add HSIC regularization for unconstarined extension terms. Used for query mapping.

hsic_one_vs_all (Boolean) – If True, calculates the sum of HSIC losses for each unconstarined term vs the other terms. If False, calculates HSIC for all unconstarined terms vs the other terms. Used for query mapping.

ext_mask (Array or List) – Mask (similar to the mask argument) for unconstarined extension terms. Used for query mapping.

soft_ext_mask (Boolean) – Use the soft mask mode for training with the constarined extension terms. Used for query mapping.

get_latent([x, c, only_active, mean, mean_var])

Map x in to the latent space.

Map x in to the latent space.

latent_directions([method, get_confidence, ...])

Get directions of upregulation for each latent dimension.

latent_enrich(groups[, comparison, ...])

Gene set enrichment test for the latent space.

load(dir_path[, adata, map_location])

Instantiate a model from the saved output. :param dir_path: Path to saved outputs. :param adata: AnnData object. If None, will check for and load anndata saved with the model. :param map_location: a function, torch.device, string or a dict specifying how to remap storage locations.

load_query_data(adata, reference_model[, ...])

Transfer Learning function for new data.

Return lists of genes belonging to the terms in the mask.

Return indices of active terms.

save(dir_path[, overwrite, save_anndata])

Save the state of the model. Neither the trainer optimizer state nor the trainer history are saved. :param dir_path: Path to a directory. :param overwrite: Overwrite existing data or not. If False and directory already exists at dir_path, error will be raised. :param save_anndata: If True, also saves the anndata :param anndata_write_kwargs: Kwargs for anndata write function.

term_genes(term[, terms])

Return the dataframe with genes belonging to the term after training sorted by absolute weights in the decoder.

train([n_epochs, lr, eps, alpha, omega])

update_terms([terms, adata])

Add extension terms' names to the terms.

Map x in to the latent space. This function will feed data in encoder and return z for each sample in data.

x – Numpy nd-array to be mapped to latent space. x has to be in shape [n_obs, input_dim]. If None, then self.adata.X is used.

c – numpy nd-array of original (unencoded) desired labels for each sample.

only_active – Return only the latent variables which correspond to active terms, i.e terms that were not deactivated by the group lasso regularization.

mean – return mean instead of random sample from the latent space

mean_var – return mean and variance instead of random sample from the latent space if mean=False.

Returns array containing latent space encoding of ‘x’.

Get directions of upregulation for each latent dimension. Multipling this by raw latent scores ensures positive latent scores correspond to upregulation.

method (String) – Method of calculation, it should be ‘sum’ or ‘counts’.

get_confidence (Boolean) – Only for method=’counts’. If ‘True’, also calculate confidence of the directions.

adata (AnnData) – An AnnData object to store dimensions. If ‘None’, self.adata is used.

key_added (String) – key of adata.uns where to put the dimensions.

Gene set enrichment test for the latent space. Test the hypothesis that latent scores for each term in one group (z_1) is bigger than in the other group (z_2).

Puts results to adata.uns[key_added]. Results are a dictionary with p_h0 - probability that z_1 > z_2, p_h1 = 1-p_h0 and bf - bayes factors equal to log(p_h0/p_h1).

groups (String or Dict) – A string with the key in adata.obs to look for categories or a dictionary with categories as keys and lists of cell names as values.

comparison (String) – The category name to compare against. If ‘rest’, then compares each category against all others.

n_sample (Integer) – Number of random samples to draw for each category.

use_directions (Boolean) – If ‘True’, multiplies the latent scores by directions in adata.

directions_key (String) – The key in adata.uns for directions.

select_terms (Array) – If not ‘None’, then an index of terms to select for the test. Only does the test for these terms.

adata (AnnData) – An AnnData object to use. If ‘None’, uses self.adata.

exact (Boolean) – Use exact probabilities for comparisons.

key_added (String) – key of adata.uns where to put the results of the test.

Transfer Learning function for new data. Uses old trained model and expands it for new conditions.

adata – Query anndata object.

reference_model – A model to expand or a path to a model folder.

freeze (Boolean) – If ‘True’ freezes every part of the network except the first layers of encoder/decoder.

freeze_expression (Boolean) – If ‘True’ freeze every weight in first layers except the condition weights.

remove_dropout (Boolean) – If ‘True’ remove Dropout for Transfer Learning.

unfreeze_ext (Boolean) – If ‘True’ do not freeze weights for new constrained and unconstrained extension terms.

new_n_ext (Integer) – Number of new unconstarined extension terms to add to the reference model. Used for query mapping.

new_n_ext_m (Integer) – Number of new constrained extension terms to add to the reference model. Used for query mapping.

new_ext_mask (Array or List) – Mask (similar to the mask argument) for new unconstarined extension terms.

new_soft_ext_mask (Boolean) – Use the soft mask mode for training with the constarined extension terms.

kwargs – kwargs for the initialization of the EXPIMAP class for the query model.

New (query) model to train on query data.

Return lists of genes belonging to the terms in the mask.

Return indices of active terms. Active terms are the terms which were not deactivated by the group lasso regularization.

Return the dataframe with genes belonging to the term after training sorted by absolute weights in the decoder.

n_epochs (Integer) – Number of epochs for training the model.

lr (Float) – Learning rate for training the model.

eps (Float) – torch.optim.Adam eps parameter

alpha_kl (Float) – Multiplies the KL divergence part of the loss. Set to 0.35 by default.

alpha_epoch_anneal (Integer or None) – If not ‘None’, the KL Loss scaling factor (alpha_kl) will be annealed from 0 to 1 every epoch until the input integer is reached. By default is set to 130 epochs or to n_epochs if n_epochs < 130.

alpha (Float) – Group Lasso regularization coefficient

omega (Tensor or None) – If not ‘None’, vector of coefficients for each group

alpha_l1 (Float) – L1 regularization coefficient for the soft mask of reference (old) and new constrained terms. Specifies the strength for deactivating the genes which are not in the corresponding annotations groups in the mask.

alpha_l1_epoch_anneal (Integer) – If not ‘None’, the alpha_l1 scaling factor will be annealed from 0 to 1 every ‘alpha_l1_anneal_each’ epochs until the input integer is reached.

alpha_l1_anneal_each (Integer) – Anneal alpha_l1 every alpha_l1_anneal_each’th epoch, i.e. for 5 (default) do annealing every 5th epoch.

gamma_ext (Float) – L1 regularization coefficient for the new unconstrained terms. Specifies the strength of sparcity enforcement.

gamma_epoch_anneal (Integer) – If not ‘None’, the gamma_ext scaling factor will be annealed from 0 to 1 every ‘gamma_anneal_each’ epochs until the input integer is reached.

gamma_anneal_each (Integer) – Anneal gamma_ext every gamma_anneal_each’th epoch, i.e. for 5 (default) do annealing every 5th epoch.

beta (Float) – HSIC regularization coefficient for the unconstrained terms. Multiplies the HSIC loss terms if not ‘None’.

kwargs – kwargs for the expiMap trainer.

Add extension terms’ names to the terms.

Model for scPoli class. This class contains the methods and functionalities for label transfer and prototype training.

adata (: ~anndata.AnnData) – Annotated data matrix.

share_metadata (Bool) – Whether or not to share metadata associated with samples. The metadata is aggregated using the condition_keys. First element is taken. Consider manually adding an .obs_metadata attribute if you need more flexibility.

condition_keys (String) – column name of conditions in adata.obs data frame.

conditions (List) – List of Condition names that the used data will contain to get the right encoding when used after reloading.

cell_type_keys (List or str) – List or string of obs columns to use as cell type annotation for prototypes.

cell_types (Dictionary) – Dictionary of cell types. Keys are cell types and values are cell_type_keys. Needed for surgery.

unknown_ct_names (List) – List of strings with the names of cell clusters to be ignored for prototypes computation.

labeled_indices (List) – List of integers with the indices of the labeled cells.

prototypes_labeled (Dictionary) – Dictionary with keys mean, cov and the respective mean or covariate matrices for prototypes.

prototypes_unlabeled (Dictionary) – Dictionary with keys mean and the respective mean for unlabeled prototypes.

hidden_layer_sizes (List) – A list of hidden layer sizes for encoder network. Decoder network will be the reversed order.

latent_dim (Integer) – Bottleneck layer (z) size.

embedding_dim (Integer) – Conditional embedding size.

embedding_max_norm – Max norm allowed for conditional embeddings.

dr_rate (Float) – Dropput rate applied to all layers, if `dr_rate`==0 no dropout will be applied.

use_mmd (Boolean) – If ‘True’ an additional MMD loss will be calculated on the latent dim. ‘z’ or the first decoder layer ‘y’.

mmd_on (String) – Choose on which layer MMD loss will be calculated on if ‘use_mmd=True’: ‘z’ for latent dim or ‘y’ for first decoder layer.

mmd_boundary (Integer or None) – Choose on how many conditions the MMD loss should be calculated on. If ‘None’ MMD will be calculated on all conditions.

recon_loss (String) – Definition of Reconstruction-Loss-Method, ‘mse’, ‘nb’ or ‘zinb’.

beta (Float) – Scaling Factor for MMD loss

use_bn (Boolean) – If True batch normalization will be applied to layers.

use_ln (Boolean) – If True layer normalization will be applied to layers.

add_new_cell_type(cell_type_name, obs_key, ...)

Function used to add new annotation for a novel cell type.

classify(adata[, prototype, p, get_prob, ...])

Classifies unlabeled cells using the prototypes obtained during training.

get_conditional_embeddings()

Returns anndata object of the conditional embeddings

get_latent(adata[, mean])

Map x in to the latent space.

get_prototypes_info([prototype_set])

Generates anndata file with prototype features and annotations.

load(dir_path[, adata, map_location])

Instantiate a model from the saved output. :param dir_path: Path to saved outputs. :param adata: AnnData object. If None, will check for and load anndata saved with the model. :param map_location: a function, torch.device, string or a dict specifying how to remap storage locations.

load_query_data(adata, reference_model[, ...])

Transfer Learning function for new data.

save(dir_path[, overwrite, save_anndata])

Save the state of the model. Neither the trainer optimizer state nor the trainer history are saved. :param dir_path: Path to a directory. :param overwrite: Overwrite existing data or not. If False and directory already exists at dir_path, error will be raised. :param save_anndata: If True, also saves the anndata :param anndata_write_kwargs: Kwargs for anndata write function.

train([n_epochs, pretraining_epochs, eta, ...])

Function used to add new annotation for a novel cell type.

cell_type_name (str) – Name of the new cell type

obs_key (str) – Obs column key to define the hierarchy level of celltype annotation.

prototypes (list) – List of indices of the unlabeled prototypes that correspond to the new cell type

x (np.ndarray) – Features to be classified. If None the stored model’s adata is used.

c (np.ndarray) – Condition vector. If None the stored model’s condition vector is used.

Classifies unlabeled cells using the prototypes obtained during training. Data handling before call to model’s classify method.

Features to be classified. If None the stored model’s adata is used.

Condition vector, or dictionary when the model is conditioned on multiple batch covariates.

Boolean whether to classify the gene features or prototypes stored stored in the model.

Returns anndata object of the conditional embeddings

Map x in to the latent space. This function will feed data in encoder and return z for each sample in data.

Numpy nd-array to be mapped to latent space. x has to be in shape [n_obs, input_dim].

numpy nd-array of original (unencoded) desired labels for each sample.

return mean instead of random sample from the latent space

Generates anndata file with prototype features and annotations.

cell_type_name (str) – Name of the new cell type

prototypes (list) – List of indices of the unlabeled prototypes that correspond to the new cell type

Transfer Learning function for new data. Uses old trained model and expands it for new conditions.

adata – Query anndata object.

reference_model – SCPOLI model to expand or a path to SCPOLI model folder.

labeled_indices (List) – List of integers with the indices of the labeled cells.

unknown_ct_names (List) – List of strings with the names of cell clusters to be ignored for prototypes computation.

freeze (Boolean) – If ‘True’ freezes every part of the network except the first layers of encoder/decoder.

freeze_expression (Boolean) – If ‘True’ freeze every weight in first layers except the condition weights.

remove_dropout (Boolean) – If ‘True’ remove Dropout for Transfer Learning.

map_location – map_location to remap storage locations (as in ‘.load’) of ‘reference_model’. Only taken into account if ‘reference_model’ is a path to a model on disk.

new_model – New SCPOLI model to train on query data.

n_epochs – Number of epochs for training the model.

lr – Learning rate for training the model.

eps – torch.optim.Adam eps parameter

kwargs – kwargs for the scPoli trainer.

Bases: RNASeqMixin, VAEMixin, ArchesMixin, UnsupervisedTrainingMixin, BaseMinifiedModeModelClass

single-cell Variational Inference :cite:p:`Lopez18`.

adata – AnnData object that has been registered via setup_anndata(). If None, then the underlying module will not be initialized until training, and a LightningDataModule must be passed in during training (EXPERIMENTAL).

n_hidden – Number of nodes per hidden layer.

n_latent – Dimensionality of the latent space.

n_layers – Number of hidden layers used for encoder and decoder NNs.

dropout_rate – Dropout rate for neural networks.

dispersion – One of the following: 'gene' - dispersion parameter of NB is constant per gene across cells 'gene-batch' - dispersion can differ between different batches 'gene-label' - dispersion can differ between different labels 'gene-cell' - dispersion can differ for every gene in every cell

One of the following:

'gene' - dispersion parameter of NB is constant per gene across cells

'gene-batch' - dispersion can differ between different batches

'gene-label' - dispersion can differ between different labels

'gene-cell' - dispersion can differ for every gene in every cell

gene_likelihood – One of: 'nb' - Negative binomial distribution 'zinb' - Zero-inflated negative binomial distribution 'poisson' - Poisson distribution

'nb' - Negative binomial distribution

'zinb' - Zero-inflated negative binomial distribution

'poisson' - Poisson distribution

latent_distribution – One of: 'normal' - Normal distribution 'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

'normal' - Normal distribution

'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

**kwargs – Additional keyword arguments for VAE.

See further usage examples in the following tutorials:

/tutorials/notebooks/quick_start/api_overview

/tutorials/notebooks/scrna/harmonization

/tutorials/notebooks/scrna/scarches_scvi_tools

/tutorials/notebooks/scrna/scvi_in_R

Data attached to model instance.

Manager instance associated with self.adata.

The current device that the module’s params are on.

Returns computed metrics during training.

Whether the model has been trained.

The type of minified data associated with this model, if applicable.

Summary string of the model.

Observations that are in test set.

Observations that are in train set.

Observations that are in validation set.

convert_legacy_save(dir_path, output_dir_path)

Converts a legacy saved model (<v0.15.0) to the updated save format.

deregister_manager([adata])

Deregisters the AnnDataManager instance associated with adata.

differential_expression([adata, groupby, ...])

A unified method for differential expression analysis.

get_anndata_manager(adata[, required])

Retrieves the AnnDataManager for a given AnnData object.

get_elbo([adata, indices, batch_size])

Return the ELBO for the data.

get_feature_correlation_matrix([adata, ...])

Generate gene-gene correlation matrix using scvi uncertainty and expression.

get_from_registry(adata, registry_key)

Returns the object in AnnData associated with the key in the data registry.

get_latent_library_size([adata, indices, ...])

Returns the latent library size for each cell.

get_latent_representation([adata, indices, ...])

Return the latent representation for each cell.

get_likelihood_parameters([adata, indices, ...])

Estimates for the parameters of the likelihood \(p(x \mid z)\).

get_marginal_ll([adata, indices, ...])

Return the marginal LL for the data.

get_normalized_expression([adata, indices, ...])

Returns the normalized (decoded) gene expression.

get_reconstruction_error([adata, indices, ...])

Return the reconstruction error for the data.

load(dir_path[, adata, accelerator, device, ...])

Instantiate a model from the saved output.

load_query_data(adata, reference_model[, ...])

Online update of a reference model with scArches algorithm :cite:p:`Lotfollahi21`.

load_registry(dir_path[, prefix])

Return the full registry saved with the model.

minify_adata([minified_data_type, ...])

Minifies the model's adata.

posterior_predictive_sample([adata, ...])

Generate predictive samples from the posterior predictive distribution.

prepare_query_anndata(adata, reference_model)

Prepare data for query integration.

register_manager(adata_manager)

Registers an AnnDataManager instance with this model class.

save(dir_path[, prefix, overwrite, ...])

Save the state of the model.

setup_anndata(adata[, layer, batch_key, ...])

Sets up the AnnData object for this model.

Move model to device.

train([max_epochs, accelerator, devices, ...])

view_anndata_setup([adata, ...])

Print summary of the setup for the initial AnnData or a given AnnData object.

view_setup_args(dir_path[, prefix])

Print args used to setup a saved model.

Minifies the model’s adata.

Minifies the adata, and registers new anndata fields: latent qzm, latent qzv, adata uns containing minified-adata type, and library size. This also sets the appropriate property on the module to indicate that the adata is minified.

minified_data_type – How to minify the data. Currently only supports latent_posterior_parameters. If minified_data_type == latent_posterior_parameters: the original count data is removed (adata.X, adata.raw, and any layers) the parameters of the latent representation of the original data is stored everything else is left untouched

How to minify the data. Currently only supports latent_posterior_parameters. If minified_data_type == latent_posterior_parameters:

the original count data is removed (adata.X, adata.raw, and any layers)

the parameters of the latent representation of the original data is stored

everything else is left untouched

use_latent_qzm_key – Key to use in adata.obsm where the latent qzm params are stored

use_latent_qzv_key – Key to use in adata.obsm where the latent qzv params are stored

The modification is not done inplace – instead the model is assigned a new (minified) version of the adata.

Sets up the AnnData object for this model.

A mapping will be created between data fields used by this model to their respective locations in adata. None of the data in adata are modified. Only adds fields to adata.

adata – AnnData object. Rows represent cells, columns represent features.

layer – if not None, uses this as the key in adata.layers for raw count data.

batch_key – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

labels_key – key in adata.obs for label information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_labels’]. If None, assigns the same label to all the data.

size_factor_key – key in adata.obs for size factor information. Instead of using library size as a size factor, the provided size factor column will be used as offset in the mean of the likelihood. Assumed to be on linear scale.

categorical_covariate_keys – keys in adata.obs that correspond to categorical data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

continuous_covariate_keys – keys in adata.obs that correspond to continuous data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

Bases: RNASeqMixin, VAEMixin, ArchesMixin, BaseMinifiedModeModelClass

Single-cell annotation using variational inference :cite:p:`Xu21`.

Inspired from M1 + M2 model, as described in (https://arxiv.org/pdf/1406.5298.pdf).

adata – AnnData object that has been registered via setup_anndata().

n_hidden – Number of nodes per hidden layer.

n_latent – Dimensionality of the latent space.

n_layers – Number of hidden layers used for encoder and decoder NNs.

dropout_rate – Dropout rate for neural networks.

dispersion – One of the following: 'gene' - dispersion parameter of NB is constant per gene across cells 'gene-batch' - dispersion can differ between different batches 'gene-label' - dispersion can differ between different labels 'gene-cell' - dispersion can differ for every gene in every cell

One of the following:

'gene' - dispersion parameter of NB is constant per gene across cells

'gene-batch' - dispersion can differ between different batches

'gene-label' - dispersion can differ between different labels

'gene-cell' - dispersion can differ for every gene in every cell

gene_likelihood – One of: 'nb' - Negative binomial distribution 'zinb' - Zero-inflated negative binomial distribution 'poisson' - Poisson distribution

'nb' - Negative binomial distribution

'zinb' - Zero-inflated negative binomial distribution

'poisson' - Poisson distribution

linear_classifier – If True, uses a single linear layer for classification instead of a multi-layer perceptron.

**model_kwargs – Keyword args for SCANVAE

See further usage examples in the following tutorials:

/tutorials/notebooks/scrna/harmonization

/tutorials/notebooks/scrna/scarches_scvi_tools

/tutorials/notebooks/scrna/seed_labeling

Data attached to model instance.

Manager instance associated with self.adata.

The current device that the module’s params are on.

Returns computed metrics during training.

Whether the model has been trained.

The type of minified data associated with this model, if applicable.

Summary string of the model.

Observations that are in test set.

Observations that are in train set.

Observations that are in validation set.

convert_legacy_save(dir_path, output_dir_path)

Converts a legacy saved model (<v0.15.0) to the updated save format.

deregister_manager([adata])

Deregisters the AnnDataManager instance associated with adata.

differential_expression([adata, groupby, ...])

A unified method for differential expression analysis.

from_scvi_model(scvi_model, unlabeled_category)

Initialize scanVI model with weights from pretrained SCVI model.

get_anndata_manager(adata[, required])

Retrieves the AnnDataManager for a given AnnData object.

get_elbo([adata, indices, batch_size])

Return the ELBO for the data.

get_feature_correlation_matrix([adata, ...])

Generate gene-gene correlation matrix using scvi uncertainty and expression.

get_from_registry(adata, registry_key)

Returns the object in AnnData associated with the key in the data registry.

get_latent_library_size([adata, indices, ...])

Returns the latent library size for each cell.

get_latent_representation([adata, indices, ...])

Return the latent representation for each cell.

get_likelihood_parameters([adata, indices, ...])

Estimates for the parameters of the likelihood \(p(x \mid z)\).

get_marginal_ll([adata, indices, ...])

Return the marginal LL for the data.

get_normalized_expression([adata, indices, ...])

Returns the normalized (decoded) gene expression.

get_reconstruction_error([adata, indices, ...])

Return the reconstruction error for the data.

load(dir_path[, adata, accelerator, device, ...])

Instantiate a model from the saved output.

load_query_data(adata, reference_model[, ...])

Online update of a reference model with scArches algorithm :cite:p:`Lotfollahi21`.

load_registry(dir_path[, prefix])

Return the full registry saved with the model.

minify_adata([minified_data_type, ...])

Minifies the model's adata.

posterior_predictive_sample([adata, ...])

Generate predictive samples from the posterior predictive distribution.

predict([adata, indices, soft, batch_size, ...])

Return cell label predictions.

prepare_query_anndata(adata, reference_model)

Prepare data for query integration.

register_manager(adata_manager)

Registers an AnnDataManager instance with this model class.

save(dir_path[, prefix, overwrite, ...])

Save the state of the model.

setup_anndata(adata, labels_key, ...[, ...])

Sets up the AnnData object for this model.

Move model to device.

train([max_epochs, n_samples_per_label, ...])

view_anndata_setup([adata, ...])

Print summary of the setup for the initial AnnData or a given AnnData object.

view_setup_args(dir_path[, prefix])

Print args used to setup a saved model.

Initialize scanVI model with weights from pretrained SCVI model.

scvi_model – Pretrained scvi model

labels_key – key in adata.obs for label information. Label categories can not be different if labels_key was used to setup the SCVI model. If None, uses the labels_key used to setup the SCVI model. If that was None, and error is raised.

unlabeled_category – Value used for unlabeled cells in labels_key used to setup AnnData with scvi.

adata – AnnData object that has been registered via setup_anndata().

scanvi_kwargs – kwargs for scANVI model

Minifies the model’s adata.

Minifies the adata, and registers new anndata fields: latent qzm, latent qzv, adata uns containing minified-adata type, and library size. This also sets the appropriate property on the module to indicate that the adata is minified.

minified_data_type – How to minify the data. Currently only supports latent_posterior_parameters. If minified_data_type == latent_posterior_parameters: the original count data is removed (adata.X, adata.raw, and any layers) the parameters of the latent representation of the original data is stored everything else is left untouched

How to minify the data. Currently only supports latent_posterior_parameters. If minified_data_type == latent_posterior_parameters:

the original count data is removed (adata.X, adata.raw, and any layers)

the parameters of the latent representation of the original data is stored

everything else is left untouched

use_latent_qzm_key – Key to use in adata.obsm where the latent qzm params are stored

use_latent_qzv_key – Key to use in adata.obsm where the latent qzv params are stored

The modification is not done inplace – instead the model is assigned a new (minified) version of the adata.

Return cell label predictions.

adata – AnnData object that has been registered via setup_anndata().

indices – Return probabilities for each class label.

soft – If True, returns per class probabilities

batch_size – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

use_posterior_mean – If True, uses the mean of the posterior distribution to predict celltype labels. Otherwise, uses a sample from the posterior distribution - this means that the predictions will be stochastic.

Sets up the AnnData object for this model.

A mapping will be created between data fields used by this model to their respective locations in adata. None of the data in adata are modified. Only adds fields to adata.

adata – AnnData object. Rows represent cells, columns represent features.

labels_key – key in adata.obs for label information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_labels’]. If None, assigns the same label to all the data.

unlabeled_category – value in adata.obs[labels_key] that indicates unlabeled observations.

layer – if not None, uses this as the key in adata.layers for raw count data.

batch_key – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

size_factor_key – key in adata.obs for size factor information. Instead of using library size as a size factor, the provided size factor column will be used as offset in the mean of the likelihood. Assumed to be on linear scale.

categorical_covariate_keys – keys in adata.obs that correspond to categorical data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

continuous_covariate_keys – keys in adata.obs that correspond to continuous data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

max_epochs – Number of passes through the dataset for semisupervised training.

n_samples_per_label – Number of subsamples for each label class to sample per epoch. By default, there is no label subsampling.

check_val_every_n_epoch – Frequency with which metrics are computed on the data for validation set for both the unsupervised and semisupervised trainers. If you’d like a different frequency for the semisupervised trainer, set check_val_every_n_epoch in semisupervised_train_kwargs.

train_size – Size of training set in the range [0.0, 1.0].

validation_size – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set.

shuffle_set_split – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

batch_size – Minibatch size to use during training.

accelerator – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices – The devices to use. Can be set to a non-negative index (int or str), a sequence of device indices (list or comma-separated str), the value -1 to indicate all available devices, or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then devices will be set to the first available device.

datasplitter_kwargs – Additional keyword arguments passed into SemiSupervisedDataSplitter.

plan_kwargs – Keyword args for SemiSupervisedTrainingPlan. Keyword arguments passed to train() will overwrite values present in plan_kwargs, when appropriate.

**trainer_kwargs – Other keyword args for Trainer.

Bases: RNASeqMixin, VAEMixin, ArchesMixin, BaseModelClass

total Variational Inference :cite:p:`GayosoSteier21`.

adata – AnnData object that has been registered via setup_anndata().

n_latent – Dimensionality of the latent space.

gene_dispersion – One of the following: 'gene' - genes_dispersion parameter of NB is constant per gene across cells 'gene-batch' - genes_dispersion can differ between different batches 'gene-label' - genes_dispersion can differ between different labels

One of the following:

'gene' - genes_dispersion parameter of NB is constant per gene across cells

'gene-batch' - genes_dispersion can differ between different batches

'gene-label' - genes_dispersion can differ between different labels

protein_dispersion – One of the following: 'protein' - protein_dispersion parameter is constant per protein across cells 'protein-batch' - protein_dispersion can differ between different batches NOT TESTED 'protein-label' - protein_dispersion can differ between different labels NOT TESTED

One of the following:

'protein' - protein_dispersion parameter is constant per protein across cells

'protein-batch' - protein_dispersion can differ between different batches NOT TESTED

'protein-label' - protein_dispersion can differ between different labels NOT TESTED

gene_likelihood – One of: 'nb' - Negative binomial distribution 'zinb' - Zero-inflated negative binomial distribution

'nb' - Negative binomial distribution

'zinb' - Zero-inflated negative binomial distribution

latent_distribution – One of: 'normal' - Normal distribution 'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

'normal' - Normal distribution

'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

empirical_protein_background_prior – Set the initialization of protein background prior empirically. This option fits a GMM for each of 100 cells per batch and averages the distributions. Note that even with this option set to True, this only initializes a parameter that is learned during inference. If False, randomly initializes. The default (None), sets this to True if greater than 10 proteins are used.

override_missing_proteins – If True, will not treat proteins with all 0 expression in a particular batch as missing.

**model_kwargs – Keyword args for TOTALVAE

See further usage examples in the following tutorials:

/tutorials/notebooks/multimodal/totalVI

/tutorials/notebooks/multimodal/cite_scrna_integration_w_totalVI

/tutorials/notebooks/scrna/scarches_scvi_tools

Data attached to model instance.

Manager instance associated with self.adata.

The current device that the module’s params are on.

Returns computed metrics during training.

Whether the model has been trained.

Summary string of the model.

Observations that are in test set.

Observations that are in train set.

Observations that are in validation set.

convert_legacy_save(dir_path, output_dir_path)

Converts a legacy saved model (<v0.15.0) to the updated save format.

deregister_manager([adata])

Deregisters the AnnDataManager instance associated with adata.

differential_expression([adata, groupby, ...])

A unified method for differential expression analysis.

get_anndata_manager(adata[, required])

Retrieves the AnnDataManager for a given AnnData object.

get_elbo([adata, indices, batch_size])

Return the ELBO for the data.

get_feature_correlation_matrix([adata, ...])

Generate gene-gene correlation matrix using scvi uncertainty and expression.

get_from_registry(adata, registry_key)

Returns the object in AnnData associated with the key in the data registry.

get_latent_library_size([adata, indices, ...])

Returns the latent library size for each cell.

get_latent_representation([adata, indices, ...])

Return the latent representation for each cell.

get_likelihood_parameters([adata, indices, ...])

Estimates for the parameters of the likelihood \(p(x, y \mid z)\).

get_marginal_ll([adata, indices, ...])

Return the marginal LL for the data.

get_normalized_expression([adata, indices, ...])

Returns the normalized gene expression and protein expression.

get_protein_background_mean(adata, indices, ...)

Get protein background mean.

get_protein_foreground_probability([adata, ...])

Returns the foreground probability for proteins.

get_reconstruction_error([adata, indices, ...])

Return the reconstruction error for the data.

load(dir_path[, adata, accelerator, device, ...])

Instantiate a model from the saved output.

load_query_data(adata, reference_model[, ...])

Online update of a reference model with scArches algorithm :cite:p:`Lotfollahi21`.

load_registry(dir_path[, prefix])

Return the full registry saved with the model.

posterior_predictive_sample([adata, ...])

Generate observation samples from the posterior predictive distribution.

prepare_query_anndata(adata, reference_model)

Prepare data for query integration.

register_manager(adata_manager)

Registers an AnnDataManager instance with this model class.

save(dir_path[, prefix, overwrite, ...])

Save the state of the model.

setup_anndata(adata, protein_expression_obsm_key)

Sets up the AnnData object for this model.

setup_mudata(mdata[, rna_layer, ...])

Sets up the MuData object for this model.

Move model to device.

train([max_epochs, lr, accelerator, ...])

Trains the model using amortized variational inference.

view_anndata_setup([adata, ...])

Print summary of the setup for the initial AnnData or a given AnnData object.

view_setup_args(dir_path[, prefix])

Print args used to setup a saved model.

A unified method for differential expression analysis.

Implements “vanilla” DE :cite:p:`Lopez18`. and “change” mode DE :cite:p:`Boyeau19`.

adata – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

groupby – The key of the observations grouping to consider.

group1 – Subset of groups, e.g. [‘g1’, ‘g2’, ‘g3’], to which comparison shall be restricted, or all groups in groupby (default).

group2 – If None, compare each group in group1 to the union of the rest of the groups in groupby. If a group identifier, compare with respect to this group.

idx1 – idx1 and idx2 can be used as an alternative to the AnnData keys. Custom identifier for group1 that can be of three sorts: (1) a boolean mask, (2) indices, or (3) a string. If it is a string, then it will query indices that verifies conditions on adata.obs, as described in pandas.DataFrame.query() If idx1 is not None, this option overrides group1 and group2.

idx2 – Custom identifier for group2 that has the same properties as idx1. By default, includes all cells not specified in idx1.

mode – Method for differential expression. See user guide for full explanation.

delta – specific case of region inducing differential expression. In this case, we suppose that \(R \setminus [-\delta, \delta]\) does not induce differential expression (change model default case).

batch_size – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

all_stats – Concatenate count statistics (e.g., mean expression group 1) to DE results.

batch_correction – Whether to correct for batch effects in DE inference.

batchid1 – Subset of categories from batch_key registered in setup_anndata, e.g. [‘batch1’, ‘batch2’, ‘batch3’], for group1. Only used if batch_correction is True, and by default all categories are used.

batchid2 – Same as batchid1 for group2. batchid2 must either have null intersection with batchid1, or be exactly equal to batchid1. When the two sets are exactly equal, cells are compared by decoding on the same batch. When sets have null intersection, cells from group1 and group2 are decoded on each group in group1 and group2, respectively.

fdr_target – Tag features as DE based on posterior expected false discovery rate.

silent – If True, disables the progress bar. Default: False.

protein_prior_count – Prior count added to protein expression before LFC computation

scale_protein – Force protein values to sum to one in every single cell (post-hoc normalization)

sample_protein_mixing – Sample the protein mixture component, i.e., use the parameter to sample a Bernoulli that determines if expression is from foreground/background.

include_protein_background – Include the protein background component as part of the protein expression

**kwargs – Keyword args for scvi.model.base.DifferentialComputation.get_bayes_factors()

Differential expression DataFrame.

Generate gene-gene correlation matrix using scvi uncertainty and expression.

adata – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices – Indices of cells in adata to use. If None, all cells are used.

n_samples – Number of posterior samples to use for estimation.

batch_size – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

rna_size_factor – size factor for RNA prior to sampling gamma distribution

transform_batch – Batches to condition on. If transform_batch is: None, then real observed batch is used int, then batch transform_batch is used list of int, then values are averaged over provided batches.

Batches to condition on. If transform_batch is:

None, then real observed batch is used

int, then batch transform_batch is used

list of int, then values are averaged over provided batches.

correlation_type – One of “pearson”, “spearman”.

log_transform – Whether to log transform denoised values prior to correlation calculation.

Gene-protein-gene-protein correlation matrix

Returns the latent library size for each cell.

This is denoted as \(\ell_n\) in the totalVI paper.

adata – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices – Indices of cells in adata to use. If None, all cells are used.

give_mean – Return the mean or a sample from the posterior distribution.

batch_size – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

Estimates for the parameters of the likelihood \(p(x, y \mid z)\).

adata – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices – Indices of cells in adata to use. If None, all cells are used.

n_samples – Number of posterior samples to use for estimation.

give_mean – Return expected value of parameters or a samples

batch_size – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

Returns the normalized gene expression and protein expression.

This is denoted as \(\rho_n\) in the totalVI paper for genes, and TODO for proteins, \((1-\pi_{nt})\alpha_{nt}\beta_{nt}\).

adata – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices – Indices of cells in adata to use. If None, all cells are used.

n_samples_overall – Number of samples to use in total

transform_batch – Batch to condition on. If transform_batch is: None, then real observed batch is used int, then batch transform_batch is used List[int], then average over batches in list

Batch to condition on. If transform_batch is:

None, then real observed batch is used

int, then batch transform_batch is used

List[int], then average over batches in list

gene_list – Return frequencies of expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

protein_list – Return protein expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

library_size – Scale the expression frequencies to a common library size. This allows gene expression levels to be interpreted on a common scale of relevant magnitude.

n_samples – Get sample scale from multiple samples.

sample_protein_mixing – Sample mixing bernoulli, setting background to zero

scale_protein – Make protein expression sum to 1

include_protein_background – Include background component for protein expression

batch_size – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

return_mean – Whether to return the mean of the samples.

return_numpy – Return a np.ndarray instead of a pd.DataFrame. Includes gene names as columns. If either n_samples=1 or return_mean=True, defaults to False. Otherwise, it defaults to True.

- **gene_normalized_expression* - normalized expression for RNA* - **protein_normalized_expression* - normalized expression for proteins* If n_samples > 1 and return_mean is False, then the shape is (samples, cells, genes). Otherwise, shape is (cells, genes). Return type is pd.DataFrame unless return_numpy is True.

- **gene_normalized_expression* - normalized expression for RNA*

- **protein_normalized_expression* - normalized expression for proteins*

If n_samples > 1 and return_mean is False, then the shape is

(samples, cells, genes). Otherwise, shape is (cells, genes). Return type is

pd.DataFrame unless return_numpy is True.

Get protein background mean.

Returns the foreground probability for proteins.

This is denoted as \((1 - \pi_{nt})\) in the totalVI paper.

adata – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices – Indices of cells in adata to use. If None, all cells are used.

transform_batch – Batch to condition on. If transform_batch is: None, then real observed batch is used int, then batch transform_batch is used List[int], then average over batches in list

Batch to condition on. If transform_batch is:

None, then real observed batch is used

int, then batch transform_batch is used

List[int], then average over batches in list

protein_list – Return protein expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

n_samples – Number of posterior samples to use for estimation.

batch_size – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

return_mean – Whether to return the mean of the samples.

return_numpy – Return a ndarray instead of a DataFrame. DataFrame includes gene names as columns. If either n_samples=1 or return_mean=True, defaults to False. Otherwise, it defaults to True.

- **foreground_probability* - probability foreground for each protein* If n_samples > 1 and return_mean is False, then the shape is (samples, cells, genes). Otherwise, shape is (cells, genes). In this case, return type is DataFrame unless return_numpy is True.

- **foreground_probability* - probability foreground for each protein*

If n_samples > 1 and return_mean is False, then the shape is (samples, cells, genes).

Otherwise, shape is (cells, genes). In this case, return type is

DataFrame unless return_numpy is True.

Generate observation samples from the posterior predictive distribution.

The posterior predictive distribution is written as \(p(\hat{x}, \hat{y} \mid x, y)\).

adata – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices – Indices of cells in adata to use. If None, all cells are used.

n_samples – Number of required samples for each cell

batch_size – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

gene_list – Names of genes of interest

protein_list – Names of proteins of interest

x_new – tensor with shape (n_cells, n_genes, n_samples)

Sets up the AnnData object for this model.

A mapping will be created between data fields used by this model to their respective locations in adata. None of the data in adata are modified. Only adds fields to adata.

adata – AnnData object. Rows represent cells, columns represent features.

protein_expression_obsm_key – key in adata.obsm for protein expression data.

protein_names_uns_key – key in adata.uns for protein names. If None, will use the column names of adata.obsm[protein_expression_obsm_key] if it is a DataFrame, else will assign sequential names to proteins.

batch_key – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

layer – if not None, uses this as the key in adata.layers for raw count data.

size_factor_key – key in adata.obs for size factor information. Instead of using library size as a size factor, the provided size factor column will be used as offset in the mean of the likelihood. Assumed to be on linear scale.

categorical_covariate_keys – keys in adata.obs that correspond to categorical data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

continuous_covariate_keys – keys in adata.obs that correspond to continuous data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

None. Adds the following fields .uns[‘_scvi’] – scvi setup dictionary .obs[‘_scvi_labels’] – labels encoded as integers .obs[‘_scvi_batch’] – batch encoded as integers

None. Adds the following fields

.uns[‘_scvi’] – scvi setup dictionary

.obs[‘_scvi_labels’] – labels encoded as integers

.obs[‘_scvi_batch’] – batch encoded as integers

Sets up the MuData object for this model.

A mapping will be created between data fields used by this model to their respective locations in adata. None of the data in adata are modified. Only adds fields to adata.

mdata – MuData object. Rows represent cells, columns represent features.

rna_layer – RNA layer key. If None, will use .X of specified modality key.

protein_layer – Protein layer key. If None, will use .X of specified modality key.

batch_key – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

size_factor_key – key in adata.obs for size factor information. Instead of using library size as a size factor, the provided size factor column will be used as offset in the mean of the likelihood. Assumed to be on linear scale.

categorical_covariate_keys – keys in adata.obs that correspond to categorical data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

continuous_covariate_keys – keys in adata.obs that correspond to continuous data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

modalities – Dictionary mapping parameters to modalities.

Trains the model using amortized variational inference.

max_epochs – Number of passes through the dataset.

lr – Learning rate for optimization.

accelerator – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices – The devices to use. Can be set to a non-negative index (int or str), a sequence of device indices (list or comma-separated str), the value -1 to indicate all available devices, or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then devices will be set to the first available device.

train_size – Size of training set in the range [0.0, 1.0].

validation_size – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set.

shuffle_set_split – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

batch_size – Minibatch size to use during training.

early_stopping – Whether to perform early stopping with respect to the validation set.

check_val_every_n_epoch – Check val every n train epochs. By default, val is not checked, unless early_stopping is True or reduce_lr_on_plateau is True. If either of the latter conditions are met, val is checked every epoch.

reduce_lr_on_plateau – Reduce learning rate on plateau of validation metric (default is ELBO).

n_steps_kl_warmup – Number of training steps (minibatches) to scale weight on KL divergences from 0 to 1. Only activated when n_epochs_kl_warmup is set to None. If None, defaults to floor(0.75 * adata.n_obs).

n_epochs_kl_warmup – Number of epochs to scale weight on KL divergences from 0 to 1. Overrides n_steps_kl_warmup when both are not None.

adversarial_classifier – Whether to use adversarial classifier in the latent space. This helps mixing when there are missing proteins in any of the batches. Defaults to True is missing proteins are detected.

datasplitter_kwargs – Additional keyword arguments passed into DataSplitter.

plan_kwargs – Keyword args for AdversarialTrainingPlan. Keyword arguments passed to train() will overwrite values present in plan_kwargs, when appropriate.

**kwargs – Other keyword args for Trainer.

**Examples:**

Example 1 (unknown):
```unknown
SurgeryMixin
```

Example 2 (unknown):
```unknown
CVAELatentsMixin
```

Example 3 (unknown):
```unknown
load_query_data
```

Example 4 (unknown):
```unknown
SurgeryMixin
```

Example 5 (unknown):
```unknown
CVAELatentsMixin
```

Example 6 (unknown):
```unknown
latent_directions
```

Example 7 (unknown):
```unknown
latent_enrich
```

Example 8 (unknown):
```unknown
load_query_data
```

Example 9 (unknown):
```unknown
nonzero_terms
```

Example 10 (unknown):
```unknown
update_terms
```

Example 11 (unknown):
```unknown
add_new_cell_type
```

Example 12 (unknown):
```unknown
get_conditional_embeddings
```

Example 13 (unknown):
```unknown
get_prototypes_info
```

Example 14 (unknown):
```unknown
load_query_data
```

Example 15 (unknown):
```unknown
RNASeqMixin
```

Example 16 (unknown):
```unknown
ArchesMixin
```

Example 17 (unknown):
```unknown
UnsupervisedTrainingMixin
```

Example 18 (unknown):
```unknown
BaseMinifiedModeModelClass
```

Example 19 (unknown):
```unknown
setup_anndata()
```

Example 20 (unknown):
```unknown
LightningDataModule
```

Example 21 (unknown):
```unknown
EXPERIMENTAL
```

Example 22 (unknown):
```unknown
'gene-batch'
```

Example 23 (unknown):
```unknown
'gene-label'
```

Example 24 (unknown):
```unknown
'gene-cell'
```

Example 25 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.SCVI.setup_anndata(adata, batch_key="batch")
>>> vae = scvi.model.SCVI(adata)
>>> vae.train()
>>> adata.obsm["X_scVI"] = vae.get_latent_representation()
>>> adata.obsm["X_normalized_scVI"] = vae.get_normalized_expression()
```

Example 26 (python):
```python
adata_manager
```

Example 27 (unknown):
```unknown
minified_data_type
```

Example 28 (unknown):
```unknown
summary_string
```

Example 29 (unknown):
```unknown
test_indices
```

Example 30 (unknown):
```unknown
train_indices
```

Example 31 (unknown):
```unknown
validation_indices
```

Example 32 (unknown):
```unknown
convert_legacy_save
```

Example 33 (unknown):
```unknown
deregister_manager
```

Example 34 (unknown):
```unknown
AnnDataManager
```

Example 35 (unknown):
```unknown
differential_expression
```

Example 36 (unknown):
```unknown
get_anndata_manager
```

Example 37 (unknown):
```unknown
AnnDataManager
```

Example 38 (unknown):
```unknown
get_feature_correlation_matrix
```

Example 39 (unknown):
```unknown
get_from_registry
```

Example 40 (unknown):
```unknown
get_latent_library_size
```

Example 41 (unknown):
```unknown
get_latent_representation
```

Example 42 (unknown):
```unknown
get_likelihood_parameters
```

Example 43 (unknown):
```unknown
get_marginal_ll
```

Example 44 (unknown):
```unknown
get_normalized_expression
```

Example 45 (unknown):
```unknown
get_reconstruction_error
```

Example 46 (unknown):
```unknown
load_query_data
```

Example 47 (unknown):
```unknown
load_registry
```

Example 48 (python):
```python
minify_adata
```

Example 49 (unknown):
```unknown
posterior_predictive_sample
```

Example 50 (unknown):
```unknown
prepare_query_anndata
```

Example 51 (unknown):
```unknown
register_manager
```

Example 52 (unknown):
```unknown
AnnDataManager
```

Example 53 (unknown):
```unknown
setup_anndata
```

Example 54 (unknown):
```unknown
view_anndata_setup
```

Example 55 (unknown):
```unknown
view_setup_args
```

Example 56 (unknown):
```unknown
RNASeqMixin
```

Example 57 (unknown):
```unknown
ArchesMixin
```

Example 58 (unknown):
```unknown
BaseMinifiedModeModelClass
```

Example 59 (unknown):
```unknown
setup_anndata()
```

Example 60 (unknown):
```unknown
'gene-batch'
```

Example 61 (unknown):
```unknown
'gene-label'
```

Example 62 (unknown):
```unknown
'gene-cell'
```

Example 63 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.SCANVI.setup_anndata(adata, batch_key="batch", labels_key="labels")
>>> vae = scvi.model.SCANVI(adata, "Unknown")
>>> vae.train()
>>> adata.obsm["X_scVI"] = vae.get_latent_representation()
>>> adata.obs["pred_label"] = vae.predict()
```

Example 64 (python):
```python
adata_manager
```

Example 65 (unknown):
```unknown
minified_data_type
```

Example 66 (unknown):
```unknown
summary_string
```

Example 67 (unknown):
```unknown
test_indices
```

Example 68 (unknown):
```unknown
train_indices
```

Example 69 (unknown):
```unknown
validation_indices
```

Example 70 (unknown):
```unknown
convert_legacy_save
```

Example 71 (unknown):
```unknown
deregister_manager
```

Example 72 (unknown):
```unknown
AnnDataManager
```

Example 73 (unknown):
```unknown
differential_expression
```

Example 74 (unknown):
```unknown
from_scvi_model
```

Example 75 (unknown):
```unknown
get_anndata_manager
```

Example 76 (unknown):
```unknown
AnnDataManager
```

Example 77 (unknown):
```unknown
get_feature_correlation_matrix
```

Example 78 (unknown):
```unknown
get_from_registry
```

Example 79 (unknown):
```unknown
get_latent_library_size
```

Example 80 (unknown):
```unknown
get_latent_representation
```

Example 81 (unknown):
```unknown
get_likelihood_parameters
```

Example 82 (unknown):
```unknown
get_marginal_ll
```

Example 83 (unknown):
```unknown
get_normalized_expression
```

Example 84 (unknown):
```unknown
get_reconstruction_error
```

Example 85 (unknown):
```unknown
load_query_data
```

Example 86 (unknown):
```unknown
load_registry
```

Example 87 (python):
```python
minify_adata
```

Example 88 (unknown):
```unknown
posterior_predictive_sample
```

Example 89 (unknown):
```unknown
prepare_query_anndata
```

Example 90 (unknown):
```unknown
register_manager
```

Example 91 (unknown):
```unknown
AnnDataManager
```

Example 92 (unknown):
```unknown
setup_anndata
```

Example 93 (unknown):
```unknown
view_anndata_setup
```

Example 94 (unknown):
```unknown
view_setup_args
```

Example 95 (unknown):
```unknown
setup_anndata()
```

Example 96 (unknown):
```unknown
setup_anndata()
```

Example 97 (unknown):
```unknown
SemiSupervisedDataSplitter
```

Example 98 (unknown):
```unknown
SemiSupervisedTrainingPlan
```

Example 99 (unknown):
```unknown
RNASeqMixin
```

Example 100 (unknown):
```unknown
ArchesMixin
```

Example 101 (unknown):
```unknown
BaseModelClass
```

Example 102 (unknown):
```unknown
setup_anndata()
```

Example 103 (unknown):
```unknown
'gene-batch'
```

Example 104 (unknown):
```unknown
'gene-label'
```

Example 105 (unknown):
```unknown
'protein-batch'
```

Example 106 (unknown):
```unknown
'protein-label'
```

Example 107 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.TOTALVI.setup_anndata(
        adata, batch_key="batch", protein_expression_obsm_key="protein_expression"
    )
>>> vae = scvi.model.TOTALVI(adata)
>>> vae.train()
>>> adata.obsm["X_totalVI"] = vae.get_latent_representation()
```

Example 108 (python):
```python
adata_manager
```

Example 109 (unknown):
```unknown
summary_string
```

Example 110 (unknown):
```unknown
test_indices
```

Example 111 (unknown):
```unknown
train_indices
```

Example 112 (unknown):
```unknown
validation_indices
```

Example 113 (unknown):
```unknown
convert_legacy_save
```

Example 114 (unknown):
```unknown
deregister_manager
```

Example 115 (unknown):
```unknown
AnnDataManager
```

Example 116 (unknown):
```unknown
differential_expression
```

Example 117 (unknown):
```unknown
get_anndata_manager
```

Example 118 (unknown):
```unknown
AnnDataManager
```

Example 119 (unknown):
```unknown
get_feature_correlation_matrix
```

Example 120 (unknown):
```unknown
get_from_registry
```

Example 121 (unknown):
```unknown
get_latent_library_size
```

Example 122 (unknown):
```unknown
get_latent_representation
```

Example 123 (unknown):
```unknown
get_likelihood_parameters
```

Example 124 (unknown):
```unknown
get_marginal_ll
```

Example 125 (unknown):
```unknown
get_normalized_expression
```

Example 126 (unknown):
```unknown
get_protein_background_mean
```

Example 127 (unknown):
```unknown
get_protein_foreground_probability
```

Example 128 (unknown):
```unknown
get_reconstruction_error
```

Example 129 (unknown):
```unknown
load_query_data
```

Example 130 (unknown):
```unknown
load_registry
```

Example 131 (unknown):
```unknown
posterior_predictive_sample
```

Example 132 (unknown):
```unknown
prepare_query_anndata
```

Example 133 (unknown):
```unknown
register_manager
```

Example 134 (unknown):
```unknown
AnnDataManager
```

Example 135 (unknown):
```unknown
setup_anndata
```

Example 136 (unknown):
```unknown
setup_mudata
```

Example 137 (unknown):
```unknown
view_anndata_setup
```

Example 138 (unknown):
```unknown
view_setup_args
```

Example 139 (unknown):
```unknown
pandas.DataFrame.query()
```

Example 140 (unknown):
```unknown
setup_anndata
```

Example 141 (unknown):
```unknown
scvi.model.base.DifferentialComputation.get_bayes_factors()
```

Example 142 (unknown):
```unknown
return_mean
```

Example 143 (unknown):
```unknown
(samples, cells, genes)
```

Example 144 (unknown):
```unknown
(cells, genes)
```

Example 145 (python):
```python
pd.DataFrame
```

Example 146 (unknown):
```unknown
return_numpy
```

Example 147 (unknown):
```unknown
>>> mdata = muon.read_10x_h5("pbmc_10k_protein_v3_filtered_feature_bc_matrix.h5")
>>> scvi.model.TOTALVI.setup_mudata(
        mdata, modalities={"rna_layer": "rna": "protein_layer": "prot"}
    )
>>> vae = scvi.model.TOTALVI(mdata)
```

Example 148 (unknown):
```unknown
DataSplitter
```

Example 149 (unknown):
```unknown
AdversarialTrainingPlan
```

Example 150 (unknown):
```unknown
TRVAE.train()
```

Example 151 (unknown):
```unknown
EXPIMAP.get_latent()
```

Example 152 (unknown):
```unknown
EXPIMAP.latent_directions()
```

Example 153 (unknown):
```unknown
EXPIMAP.latent_enrich()
```

Example 154 (unknown):
```unknown
EXPIMAP.load_query_data()
```

Example 155 (unknown):
```unknown
EXPIMAP.mask_genes()
```

Example 156 (unknown):
```unknown
EXPIMAP.nonzero_terms()
```

Example 157 (unknown):
```unknown
EXPIMAP.term_genes()
```

Example 158 (unknown):
```unknown
EXPIMAP.train()
```

Example 159 (unknown):
```unknown
EXPIMAP.update_terms()
```

Example 160 (unknown):
```unknown
scPoli.add_new_cell_type()
```

Example 161 (unknown):
```unknown
scPoli.classify()
```

Example 162 (unknown):
```unknown
scPoli.get_conditional_embeddings()
```

Example 163 (unknown):
```unknown
scPoli.get_latent()
```

Example 164 (unknown):
```unknown
scPoli.get_prototypes_info()
```

Example 165 (unknown):
```unknown
scPoli.get_recon_loss()
```

Example 166 (unknown):
```unknown
scPoli.load_query_data()
```

Example 167 (unknown):
```unknown
scPoli.shot_surgery()
```

Example 168 (unknown):
```unknown
scPoli.train()
```

Example 169 (python):
```python
SCVI.minify_adata()
```

Example 170 (unknown):
```unknown
SCVI.setup_anndata()
```

Example 171 (unknown):
```unknown
SCANVI.from_scvi_model()
```

Example 172 (python):
```python
SCANVI.minify_adata()
```

Example 173 (unknown):
```unknown
SCANVI.predict()
```

Example 174 (unknown):
```unknown
SCANVI.setup_anndata()
```

Example 175 (unknown):
```unknown
SCANVI.train()
```

Example 176 (unknown):
```unknown
TOTALVI.differential_expression()
```

Example 177 (unknown):
```unknown
TOTALVI.get_feature_correlation_matrix()
```

Example 178 (unknown):
```unknown
TOTALVI.get_latent_library_size()
```

Example 179 (unknown):
```unknown
TOTALVI.get_likelihood_parameters()
```

Example 180 (unknown):
```unknown
TOTALVI.get_normalized_expression()
```

Example 181 (unknown):
```unknown
TOTALVI.get_protein_background_mean()
```

Example 182 (unknown):
```unknown
TOTALVI.get_protein_foreground_probability()
```

Example 183 (unknown):
```unknown
TOTALVI.posterior_predictive_sample()
```

Example 184 (unknown):
```unknown
TOTALVI.setup_anndata()
```

Example 185 (unknown):
```unknown
TOTALVI.setup_mudata()
```

Example 186 (unknown):
```unknown
TOTALVI.train()
```

---

## Integration and reference mapping with multigrate - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/multigrate.html

**Contents:**
- Integration and reference mapping with multigrate
- Data preprocessing
  - RNA preprocessing
  - ADT preprocessing
  - ATAC preprocessing
  - Add harmonized cell type labels
  - Subset to reference and query
- Prep the input AnnData object
- Initialize the model
- Train the model
- Inference
- Query mapping

In this notebook, we demonstrate how to use Multigrate with scArches: we build a trimodal reference atlas with Multigrate by integrating CITE-seq and multiome data, and map unimodal as well as multimodal queries onto the reference. We use publically available datasets from NeurIPS 2021 workshop https://openproblems.bio/neurips_2021/.

First, we download the datasets and split them into AnnData objects corresponding to individual modalities: gene expression (RNA) and protein abundance (ADT) for CITE-seq, and gene expression (RNA) and chromatin opennes (ATAC) for multiome.

Multigrate model can work with raw counts modelled with negative binomial (NB loss) distribution or normalized counts modelled with Gaussian (MSE loss). We also subset the genes to the top 4000 highly variable genes to speed up calculations. Hence, we need concatenate both RNA objects, normalize the counts per cell, subset the genes to the batch-aware highly variable genes and split the object back into two, correpsonding to the two experiments. Note that in this notebook we will work with raw counts for RNA-seq data but we need normalized counts to select highly variable genes.

For ADT modality, Multigrate requires normalized counts, so we normalize the raw counts using the CLR transformation.

We recommend log-normalized or tf-idf transformed ATAC counts with Multigrate. Similarly to RNA-seq, we subset the features to the top 20,000 highly variable features to speed up integration.

Since the cell type annotations are not harmonized in the original data, we rename some of the cell types so they align between CITE-seq and multiome datasets.

We split the dataset into a reference (3 batches) and a query (2 batches).

First, we need to organize AnnData objects correspoding to different datasets and modalities into 1 AnnData object. In this example we have 1 CITE-seq dataset and 1 multiome dataset, hence we input 4 anndata objects: 2 (RNA and ADT) for CITE-seq and 2 (RNA and ATAC) for multiome.

paired datasets have to have the same .obs_names, i.e. index;

each sublist in adatas, layers parameters corresponds to one modality. If you have multiple objects per modality, append them to the corresponding list;

objects in each sublist have to have the same set of features: if you want to integrate multiple RNA objects, we recommend first concatenating full objects and then subsetting to 2000-4000 highly variable genes; for ADT modality, we take the intersection of available proteins (double check the naming conventions, as that can vary a lot from one dataset to another, so .var_names can have almost no intersection but if you align the protein names, then there is an overlap);

layers parameter specifies which layer the model should take the counts from. If None, then defaults to .X. The distribution of the input data should be the same within a modality, e.g. here we use raw counts for RNA-seq modality.

From now on, we work with one concatenated anndata object adata.

If using raw counts for scRNA, we recommend using NB loss (or ZINB), thus we need to calculate size_factors by specifying the rna_indices_end parameter. If using normalized counts and MSE for scRNA, rna_indices_end does not need to be specified. Here we also want to correct for batch effects, so we specify Samplename as a categorical covariate. Since we want to integrate 2 different modalities, we need to register Modality as an additional covariate.

Next, we initialize the model. If using raw counts for RNA-seq, use NB loss, if normalized counts, use MSE. For ADT we use CLR-normalized counts and MSE loss. We need to specify mmd='marginal' and set the coeficient to the integration loss if we want to later map unimodal data onto this reference.

You can specify the number of epochs by setting max_epochs parameter, default is 200. The default batch size is set to batch_size = 256, adjust if needed.

Next, we get the latent representation for all the cells and save them in .obsm['latent_ref'] as .obsm['latent'] will be later overwritten when we fine-tune the model on the query.

Visualize the integrated latent embedding.

We repeat the same steps for the setting up the query as for the reference before.

We imitate a unimodal RNA-seq query by masking with zeros the ADT part of one CITE-seq batch and RNA part of one multiome batch.

We update the model by adding new weights to the new batches in the query and fine-tune those weights.

We obtain the latent representation for the query and the reference from the updated model. Note that the representation of the reference is the same as before up to sampling noise.

Finally, we concatentae the reference and the query, and visualize both on a UMAP.

We also can take a look at separate multimodal and unimodal queries.

**Examples:**

Example 1 (python):
```python
import scarches as sca
import scanpy as sc
import anndata as ad
import numpy as np
import muon
import gdown
import json

import warnings
warnings.filterwarnings("ignore")

sc.set_figure_params(figsize=(4, 4), fontsize=8)
```

Example 2 (python):
```python
WARNING:root:In order to use the mouse gastrulation seqFISH datsets, please install squidpy (see https://github.com/scverse/squidpy).
WARNING:root:In order to use sagenet models, please install pytorch geometric (see https://pytorch-geometric.readthedocs.io) and
 captum (see https://github.com/pytorch/captum).
INFO:pytorch_lightning.utilities.seed:Global seed set to 0
/lustre/groups/ml01/workspace/anastasia.litinetskaya/miniconda3/envs/scarches/lib/python3.9/site-packages/pytorch_lightning/utilities/warnings.py:53: LightningDeprecationWarning: pytorch_lightning.utilities.warnings.rank_zero_deprecation has been deprecated in v1.6 and will be removed in v1.8. Use the equivalent function from the pytorch_lightning.utilities.rank_zero module instead.
  new_rank_zero_deprecation(
/lustre/groups/ml01/workspace/anastasia.litinetskaya/miniconda3/envs/scarches/lib/python3.9/site-packages/pytorch_lightning/utilities/warnings.py:58: LightningDeprecationWarning: The `pytorch_lightning.loggers.base.rank_zero_experiment` is deprecated in v1.7 and will be removed in v1.9. Please use `pytorch_lightning.loggers.logger.rank_zero_experiment` instead.
  return new_rank_zero_deprecation(*args, **kwargs)
WARNING:root:mvTCR is not installed. To use mvTCR models, please install it first using "pip install mvtcr"
```

Example 3 (unknown):
```unknown
# download
!wget 'ftp://ftp.ncbi.nlm.nih.gov/geo/series/GSE194nnn/GSE194122/suppl/GSE194122_openproblems_neurips2021_cite_BMMC_processed.h5ad.gz'
!wget 'ftp://ftp.ncbi.nlm.nih.gov/geo/series/GSE194nnn/GSE194122/suppl/GSE194122_openproblems_neurips2021_multiome_BMMC_processed.h5ad.gz'
# unzip
!gzip -d GSE194122_openproblems_neurips2021_cite_BMMC_processed.h5ad.gz
!gzip -d GSE194122_openproblems_neurips2021_multiome_BMMC_processed.h5ad.gz
```

Example 4 (javascript):
```javascript
--2022-11-24 18:09:53--  ftp://ftp.ncbi.nlm.nih.gov/geo/series/GSE194nnn/GSE194122/suppl/GSE194122_openproblems_neurips2021_cite_BMMC_processed.h5ad.gz
           => 'GSE194122_openproblems_neurips2021_cite_BMMC_processed.h5ad.gz'
Resolving ftp.ncbi.nlm.nih.gov (ftp.ncbi.nlm.nih.gov)... 165.112.9.228, 165.112.9.229, 2607:f220:41e:250::11, ...
Connecting to ftp.ncbi.nlm.nih.gov (ftp.ncbi.nlm.nih.gov)|165.112.9.228|:21... connected.
Logging in as anonymous ... Logged in!
==> SYST ... done.    ==> PWD ... done.
==> TYPE I ... done.  ==> CWD (1) /geo/series/GSE194nnn/GSE194122/suppl ... done.
==> SIZE GSE194122_openproblems_neurips2021_cite_BMMC_processed.h5ad.gz ... 615842052
==> PASV ... done.    ==> RETR GSE194122_openproblems_neurips2021_cite_BMMC_processed.h5ad.gz ... done.
Length: 615842052 (587M) (unauthoritative)

100%[======================================>] 615,842,052 10.2MB/s   in 75s

2022-11-24 18:11:10 (7.81 MB/s) - 'GSE194122_openproblems_neurips2021_cite_BMMC_processed.h5ad.gz' saved [615842052]

--2022-11-24 18:11:11--  ftp://ftp.ncbi.nlm.nih.gov/geo/series/GSE194nnn/GSE194122/suppl/GSE194122_openproblems_neurips2021_multiome_BMMC_processed.h5ad.gz
           => 'GSE194122_openproblems_neurips2021_multiome_BMMC_processed.h5ad.gz'
Resolving ftp.ncbi.nlm.nih.gov (ftp.ncbi.nlm.nih.gov)... 165.112.9.228, 165.112.9.229, 2607:f220:41e:250::11, ...
Connecting to ftp.ncbi.nlm.nih.gov (ftp.ncbi.nlm.nih.gov)|165.112.9.228|:21... connected.
Logging in as anonymous ... Logged in!
==> SYST ... done.    ==> PWD ... done.
==> TYPE I ... done.  ==> CWD (1) /geo/series/GSE194nnn/GSE194122/suppl ... done.
==> SIZE GSE194122_openproblems_neurips2021_multiome_BMMC_processed.h5ad.gz ... 2917117242
==> PASV ... done.    ==> RETR GSE194122_openproblems_neurips2021_multiome_BMMC_processed.h5ad.gz ... done.
Length: 2917117242 (2.7G) (unauthoritative)

100%[====================================>] 2,917,117,242 7.98MB/s   in 5m 52s

2022-11-24 18:17:04 (7.91 MB/s) - 'GSE194122_openproblems_neurips2021_multiome_BMMC_processed.h5ad.gz' saved [2917117242]
```

Example 5 (python):
```python
cite = sc.read('GSE194122_openproblems_neurips2021_cite_BMMC_processed.h5ad')
cite
```

Example 6 (unknown):
```unknown
AnnData object with n_obs × n_vars = 90261 × 14087
    obs: 'GEX_n_genes_by_counts', 'GEX_pct_counts_mt', 'GEX_size_factors', 'GEX_phase', 'ADT_n_antibodies_by_counts', 'ADT_total_counts', 'ADT_iso_count', 'cell_type', 'batch', 'ADT_pseudotime_order', 'GEX_pseudotime_order', 'Samplename', 'Site', 'DonorNumber', 'Modality', 'VendorLot', 'DonorID', 'DonorAge', 'DonorBMI', 'DonorBloodType', 'DonorRace', 'Ethnicity', 'DonorGender', 'QCMeds', 'DonorSmoker', 'is_train'
    var: 'feature_types', 'gene_id'
    uns: 'dataset_id', 'genome', 'organism'
    obsm: 'ADT_X_pca', 'ADT_X_umap', 'ADT_isotype_controls', 'GEX_X_pca', 'GEX_X_umap'
    layers: 'counts'
```

Example 7 (python):
```python
rna_cite = cite[:, cite.var['feature_types'] == 'GEX'].copy()
adt = cite[:, cite.var['feature_types'] == 'ADT'].copy()
rna_cite.shape, adt.shape
```

Example 8 (unknown):
```unknown
((90261, 13953), (90261, 134))
```

Example 9 (python):
```python
multiome = sc.read('GSE194122_openproblems_neurips2021_multiome_BMMC_processed.h5ad')
multiome
```

Example 10 (unknown):
```unknown
AnnData object with n_obs × n_vars = 69249 × 129921
    obs: 'GEX_pct_counts_mt', 'GEX_n_counts', 'GEX_n_genes', 'GEX_size_factors', 'GEX_phase', 'ATAC_nCount_peaks', 'ATAC_atac_fragments', 'ATAC_reads_in_peaks_frac', 'ATAC_blacklist_fraction', 'ATAC_nucleosome_signal', 'cell_type', 'batch', 'ATAC_pseudotime_order', 'GEX_pseudotime_order', 'Samplename', 'Site', 'DonorNumber', 'Modality', 'VendorLot', 'DonorID', 'DonorAge', 'DonorBMI', 'DonorBloodType', 'DonorRace', 'Ethnicity', 'DonorGender', 'QCMeds', 'DonorSmoker'
    var: 'feature_types', 'gene_id'
    uns: 'ATAC_gene_activity_var_names', 'dataset_id', 'genome', 'organism'
    obsm: 'ATAC_gene_activity', 'ATAC_lsi_full', 'ATAC_lsi_red', 'ATAC_umap', 'GEX_X_pca', 'GEX_X_umap'
    layers: 'counts'
```

Example 11 (python):
```python
rna_multiome = multiome[:, multiome.var['feature_types'] == 'GEX'].copy()
atac = multiome[:, multiome.var['feature_types'] == 'ATAC'].copy()
rna_multiome.shape, atac.shape
```

Example 12 (unknown):
```unknown
((69249, 13431), (69249, 116490))
```

Example 13 (python):
```python
# concat
rna = ad.concat([rna_cite, rna_multiome])
# normalize
rna.X = rna.layers['counts'].copy()
sc.pp.normalize_total(rna, target_sum=1e4)
sc.pp.log1p(rna)
# subset to hvg
sc.pp.highly_variable_genes(rna, n_top_genes=4000, batch_key='Samplename')
rna = rna[:, rna.var.highly_variable].copy()
# split again
rna_cite = rna[rna.obs['Modality'] == 'cite'].copy()
rna_multiome = rna[rna.obs['Modality'] == 'multiome'].copy()
rna_multiome.shape, rna_cite.shape
```

Example 14 (unknown):
```unknown
((69249, 4000), (90261, 4000))
```

Example 15 (unknown):
```unknown
adt.X = adt.layers['counts'].copy()
muon.prot.pp.clr(adt)
adt.layers['clr'] = adt.X.copy()
adt
```

Example 16 (unknown):
```unknown
AnnData object with n_obs × n_vars = 90261 × 134
    obs: 'GEX_n_genes_by_counts', 'GEX_pct_counts_mt', 'GEX_size_factors', 'GEX_phase', 'ADT_n_antibodies_by_counts', 'ADT_total_counts', 'ADT_iso_count', 'cell_type', 'batch', 'ADT_pseudotime_order', 'GEX_pseudotime_order', 'Samplename', 'Site', 'DonorNumber', 'Modality', 'VendorLot', 'DonorID', 'DonorAge', 'DonorBMI', 'DonorBloodType', 'DonorRace', 'Ethnicity', 'DonorGender', 'QCMeds', 'DonorSmoker', 'is_train'
    var: 'feature_types', 'gene_id'
    uns: 'dataset_id', 'genome', 'organism'
    obsm: 'ADT_X_pca', 'ADT_X_umap', 'ADT_isotype_controls', 'GEX_X_pca', 'GEX_X_umap'
    layers: 'counts', 'clr'
```

Example 17 (python):
```python
atac.X = atac.layers['counts'].copy()
sc.pp.normalize_total(atac, target_sum=1e4)
sc.pp.log1p(atac)
atac.layers['log-norm'] = atac.X.copy()
atac
```

Example 18 (unknown):
```unknown
AnnData object with n_obs × n_vars = 69249 × 116490
    obs: 'GEX_pct_counts_mt', 'GEX_n_counts', 'GEX_n_genes', 'GEX_size_factors', 'GEX_phase', 'ATAC_nCount_peaks', 'ATAC_atac_fragments', 'ATAC_reads_in_peaks_frac', 'ATAC_blacklist_fraction', 'ATAC_nucleosome_signal', 'cell_type', 'batch', 'ATAC_pseudotime_order', 'GEX_pseudotime_order', 'Samplename', 'Site', 'DonorNumber', 'Modality', 'VendorLot', 'DonorID', 'DonorAge', 'DonorBMI', 'DonorBloodType', 'DonorRace', 'Ethnicity', 'DonorGender', 'QCMeds', 'DonorSmoker'
    var: 'feature_types', 'gene_id'
    uns: 'ATAC_gene_activity_var_names', 'dataset_id', 'genome', 'organism', 'log1p'
    obsm: 'ATAC_gene_activity', 'ATAC_lsi_full', 'ATAC_lsi_red', 'ATAC_umap', 'GEX_X_pca', 'GEX_X_umap'
    layers: 'counts', 'log-norm'
```

Example 19 (python):
```python
sc.pp.highly_variable_genes(atac, n_top_genes=20000, batch_key='batch')
atac = atac[:, atac.var.highly_variable].copy()
atac
```

Example 20 (unknown):
```unknown
AnnData object with n_obs × n_vars = 69249 × 20000
    obs: 'GEX_pct_counts_mt', 'GEX_n_counts', 'GEX_n_genes', 'GEX_size_factors', 'GEX_phase', 'ATAC_nCount_peaks', 'ATAC_atac_fragments', 'ATAC_reads_in_peaks_frac', 'ATAC_blacklist_fraction', 'ATAC_nucleosome_signal', 'cell_type', 'batch', 'ATAC_pseudotime_order', 'GEX_pseudotime_order', 'Samplename', 'Site', 'DonorNumber', 'Modality', 'VendorLot', 'DonorID', 'DonorAge', 'DonorBMI', 'DonorBloodType', 'DonorRace', 'Ethnicity', 'DonorGender', 'QCMeds', 'DonorSmoker'
    var: 'feature_types', 'gene_id', 'highly_variable', 'means', 'dispersions', 'dispersions_norm', 'highly_variable_nbatches', 'highly_variable_intersection'
    uns: 'ATAC_gene_activity_var_names', 'dataset_id', 'genome', 'organism', 'log1p', 'hvg'
    obsm: 'ATAC_gene_activity', 'ATAC_lsi_full', 'ATAC_lsi_red', 'ATAC_umap', 'GEX_X_pca', 'GEX_X_umap'
    layers: 'counts', 'log-norm'
```

Example 21 (unknown):
```unknown
gdown.download("https://drive.google.com/u/1/uc?id=1D54P3jURwkdA3goPqYuby0qx6RzKqcP2")
```

Example 22 (unknown):
```unknown
Downloading...
From: https://drive.google.com/u/1/uc?id=1D54P3jURwkdA3goPqYuby0qx6RzKqcP2
To: /lustre/groups/ml01/workspace/anastasia.litinetskaya/code/scarches/notebooks/cellttype_harmonize.json
100%|██████████| 4.77k/4.77k [00:00<00:00, 3.71MB/s]
```

Example 23 (unknown):
```unknown
'cellttype_harmonize.json'
```

Example 24 (unknown):
```unknown
with open('cellttype_harmonize.json', 'r') as f:
    harmonized_celltypes = json.load(f)
harmonized_celltypes.keys()
```

Example 25 (unknown):
```unknown
dict_keys(['cite_ct_l1_map', 'cite_ct_l2_map', 'multi_ct_l1_map', 'multi_ct_l2_map'])
```

Example 26 (unknown):
```unknown
rna_multiome.obs['l1_cell_type'] = rna_multiome.obs['cell_type'].map(harmonized_celltypes['multi_ct_l1_map'])
rna_multiome.obs['l2_cell_type'] = rna_multiome.obs['cell_type'].map(harmonized_celltypes['multi_ct_l2_map'])

atac.obs['l1_cell_type'] = atac.obs['cell_type'].map(harmonized_celltypes['multi_ct_l1_map'])
atac.obs['l2_cell_type'] = atac.obs['cell_type'].map(harmonized_celltypes['multi_ct_l2_map'])

rna_cite.obs['l1_cell_type'] = rna_cite.obs['cell_type'].map(harmonized_celltypes['cite_ct_l1_map'])
rna_cite.obs['l2_cell_type'] = rna_cite.obs['cell_type'].map(harmonized_celltypes['cite_ct_l2_map'])

adt.obs['l1_cell_type'] = adt.obs['cell_type'].map(harmonized_celltypes['cite_ct_l1_map'])
adt.obs['l2_cell_type'] = adt.obs['cell_type'].map(harmonized_celltypes['cite_ct_l2_map'])
```

Example 27 (unknown):
```unknown
# define the reference and the query batches
cite_reference_batches = ['s1d1', 's1d2', 's1d3']
multiome_reference_batches = ['s1d1', 's1d2', 's1d3']
cite_query_batches = ['s2d1', 's2d4']
multiome_query_batches = ['s2d1', 's2d4']
# query
rna_multiome_query = rna_multiome[rna_multiome.obs['batch'].isin(multiome_query_batches)].copy()
atac_query = atac[atac.obs['batch'].isin(multiome_query_batches)].copy()
rna_cite_query = rna_cite[rna_cite.obs['batch'].isin(cite_query_batches)].copy()
adt_query = adt[adt.obs['batch'].isin(cite_query_batches)].copy()
# reference
rna_multiome = rna_multiome[rna_multiome.obs['batch'].isin(multiome_reference_batches)].copy()
atac = atac[atac.obs['batch'].isin(multiome_reference_batches)].copy()
rna_cite = rna_cite[rna_cite.obs['batch'].isin(cite_reference_batches)].copy()
adt = adt[adt.obs['batch'].isin(cite_reference_batches)].copy()
```

Example 28 (python):
```python
adata = sca.models.organize_multiome_anndatas(
    adatas = [[rna_cite, rna_multiome], [None, atac], [adt, None]],    # a list of anndata objects per modality, RNA-seq always goes first
    layers = [['counts', 'counts'], [None, 'log-norm'], ['clr', None]], # if need to use data from .layers, if None use .X
)
adata
```

Example 29 (unknown):
```unknown
AnnData object with n_obs × n_vars = 33554 × 24134
    obs: 'GEX_pct_counts_mt', 'GEX_size_factors', 'GEX_phase', 'cell_type', 'batch', 'GEX_pseudotime_order', 'Samplename', 'Site', 'DonorNumber', 'Modality', 'VendorLot', 'DonorID', 'DonorAge', 'DonorBMI', 'DonorBloodType', 'DonorRace', 'Ethnicity', 'DonorGender', 'QCMeds', 'DonorSmoker', 'l1_cell_type', 'l2_cell_type', 'group', 'ADT_iso_count', 'ADT_n_antibodies_by_counts', 'ADT_pseudotime_order', 'ADT_total_counts', 'GEX_n_genes_by_counts', 'is_train', 'ATAC_atac_fragments', 'ATAC_blacklist_fraction', 'ATAC_nCount_peaks', 'ATAC_nucleosome_signal', 'ATAC_pseudotime_order', 'ATAC_reads_in_peaks_frac', 'GEX_n_counts', 'GEX_n_genes'
    var: 'modality'
    uns: 'modality_lengths'
    layers: 'counts'
```

Example 30 (unknown):
```unknown
size_factors
```

Example 31 (unknown):
```unknown
rna_indices_end
```

Example 32 (unknown):
```unknown
rna_indices_end
```

Example 33 (python):
```python
sca.models.MultiVAE.setup_anndata(
    adata,
    categorical_covariate_keys=['Modality', 'Samplename'],
    rna_indices_end=4000,
)
```

Example 34 (unknown):
```unknown
WARNING:jax._src.lib.xla_bridge:No GPU/TPU found, falling back to CPU. (Set TF_CPP_MIN_LOG_LEVEL=0 and rerun for more info.)
```

Example 35 (unknown):
```unknown
mmd='marginal'
```

Example 36 (python):
```python
model = sca.models.MultiVAE(
    adata,
    losses=['nb', 'mse', 'mse'],
    loss_coefs={'kl': 1e-1,
               'integ': 3000,
               },
    integrate_on='Modality',
    mmd='marginal',
)
```

Example 37 (unknown):
```unknown
batch_size = 256
```

Example 38 (unknown):
```unknown
model.train()
```

Example 39 (unknown):
```unknown
INFO:pytorch_lightning.utilities.rank_zero:GPU available: True (cuda), used: True
INFO:pytorch_lightning.utilities.rank_zero:TPU available: False, using: 0 TPU cores
INFO:pytorch_lightning.utilities.rank_zero:IPU available: False, using: 0 IPUs
INFO:pytorch_lightning.utilities.rank_zero:HPU available: False, using: 0 HPUs
INFO:pytorch_lightning.accelerators.cuda:LOCAL_RANK: 0 - CUDA_VISIBLE_DEVICES: [0]
```

Example 40 (unknown):
```unknown
Epoch 200/200: 100%|██████████| 200/200 [27:27<00:00,  8.04s/it, loss=1.88e+03, v_num=1]
```

Example 41 (unknown):
```unknown
INFO:pytorch_lightning.utilities.rank_zero:`Trainer.fit` stopped: `max_epochs=200` reached.
```

Example 42 (unknown):
```unknown
Epoch 200/200: 100%|██████████| 200/200 [27:28<00:00,  8.24s/it, loss=1.88e+03, v_num=1]
```

Example 43 (unknown):
```unknown
.obsm['latent_ref']
```

Example 44 (unknown):
```unknown
.obsm['latent']
```

Example 45 (python):
```python
model.get_latent_representation()
adata.obsm['latent_ref'] = adata.obsm['latent'].copy()
adata
```

Example 46 (unknown):
```unknown
AnnData object with n_obs × n_vars = 33554 × 24134
    obs: 'GEX_pct_counts_mt', 'GEX_size_factors', 'GEX_phase', 'cell_type', 'batch', 'GEX_pseudotime_order', 'Samplename', 'Site', 'DonorNumber', 'Modality', 'VendorLot', 'DonorID', 'DonorAge', 'DonorBMI', 'DonorBloodType', 'DonorRace', 'Ethnicity', 'DonorGender', 'QCMeds', 'DonorSmoker', 'l1_cell_type', 'l2_cell_type', 'group', 'ADT_iso_count', 'ADT_n_antibodies_by_counts', 'ADT_pseudotime_order', 'ADT_total_counts', 'GEX_n_genes_by_counts', 'is_train', 'ATAC_atac_fragments', 'ATAC_blacklist_fraction', 'ATAC_nCount_peaks', 'ATAC_nucleosome_signal', 'ATAC_pseudotime_order', 'ATAC_reads_in_peaks_frac', 'GEX_n_counts', 'GEX_n_genes', 'size_factors', '_scvi_batch'
    var: 'modality'
    uns: 'modality_lengths', '_scvi_uuid', '_scvi_manager_uuid'
    obsm: '_scvi_extra_categorical_covs', 'latent', 'latent_ref'
    layers: 'counts'
```

Example 47 (python):
```python
sc.pp.neighbors(adata, use_rep='latent')
sc.tl.umap(adata)
```

Example 48 (python):
```python
sc.pl.umap(adata, color=['l1_cell_type', 'l2_cell_type', 'Modality', 'Samplename'], frameon=False, ncols=1)
```

Example 49 (python):
```python
query = sca.models.organize_multiome_anndatas(
    adatas = [[rna_cite_query, rna_multiome_query], [None, atac_query], [adt_query, None]],
    layers = [['counts', 'counts'], [None, 'log-norm'], ['clr', None]],
)
```

Example 50 (unknown):
```unknown
sca.models.MultiVAE.setup_anndata(
    query,
    categorical_covariate_keys=['Modality', 'Samplename'],
    rna_indices_end=4000,
)
```

Example 51 (python):
```python
idx_atac_query = query.obs['Samplename'] == 'site2_donor4_multiome'
idx_scrna_query = query.obs['Samplename'] == 'site2_donor1_cite'

idx_mutiome_query = query.obs['Samplename'] == 'site2_donor1_multiome'
idx_cite_query = query.obs['Samplename'] == 'site2_donor4_cite'

np.sum(idx_atac_query), np.sum(idx_scrna_query), np.sum(idx_mutiome_query), np.sum(idx_cite_query)
```

Example 52 (unknown):
```unknown
(6111, 10465, 4220, 5584)
```

Example 53 (unknown):
```unknown
query[idx_atac_query, :4000].X = 0
query[idx_scrna_query, 4000:].X = 0
```

Example 54 (unknown):
```unknown
q_model = sca.models.MultiVAE.load_query_data(query, model)
```

Example 55 (unknown):
```unknown
q_model.train(weight_decay=0)
```

Example 56 (unknown):
```unknown
INFO:pytorch_lightning.utilities.rank_zero:GPU available: True (cuda), used: True
INFO:pytorch_lightning.utilities.rank_zero:TPU available: False, using: 0 TPU cores
INFO:pytorch_lightning.utilities.rank_zero:IPU available: False, using: 0 IPUs
INFO:pytorch_lightning.utilities.rank_zero:HPU available: False, using: 0 HPUs
INFO:pytorch_lightning.accelerators.cuda:LOCAL_RANK: 0 - CUDA_VISIBLE_DEVICES: [0]
```

Example 57 (unknown):
```unknown
Epoch 200/200: 100%|██████████| 200/200 [20:35<00:00,  6.21s/it, loss=1.38e+03, v_num=1]
```

Example 58 (unknown):
```unknown
INFO:pytorch_lightning.utilities.rank_zero:`Trainer.fit` stopped: `max_epochs=200` reached.
```

Example 59 (unknown):
```unknown
Epoch 200/200: 100%|██████████| 200/200 [20:35<00:00,  6.18s/it, loss=1.38e+03, v_num=1]
```

Example 60 (python):
```python
q_model.get_latent_representation(adata=query)
q_model.get_latent_representation(adata=adata)
```

Example 61 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 62 (python):
```python
adata.obs['reference'] = 'reference'
query.obs['reference'] = 'query'

adata.obs['type_of_query'] = 'reference'
query.obs.loc[idx_atac_query, 'type_of_query'] = 'ATAC query'
query.obs.loc[idx_scrna_query, 'type_of_query'] = 'scRNA query'
query.obs.loc[idx_mutiome_query, 'type_of_query'] = 'multiome query'
query.obs.loc[idx_cite_query, 'type_of_query'] = 'CITE-seq query'
```

Example 63 (python):
```python
adata_both = ad.concat([adata, query])
```

Example 64 (python):
```python
sc.pp.neighbors(adata_both, use_rep='latent')
sc.tl.umap(adata_both)
```

Example 65 (python):
```python
sc.pl.umap(adata_both, color=['l1_cell_type', 'l2_cell_type', 'reference', 'Modality', 'Samplename'], ncols=1, frameon=False)
```

Example 66 (python):
```python
sc.pl.umap(
    adata_both,
    color='type_of_query',
    ncols=1,
    frameon=False,
    groups=['CITE-seq query']
)
```

Example 67 (python):
```python
sc.pl.umap(
    adata_both,
    color='type_of_query',
    ncols=1,
    frameon=False,
    groups=['multiome query']
)
```

Example 68 (python):
```python
sc.pl.umap(
    adata_both,
    color='type_of_query',
    ncols=1,
    frameon=False,
    groups=['scRNA query']
)
```

Example 69 (python):
```python
sc.pl.umap(
    adata_both,
    color='type_of_query',
    ncols=1,
    frameon=False,
    groups=['ATAC query']
)
```

---

## Data Processing - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/api/dataset.html

**Contents:**
- Data Processing

Encode labels of Annotated adata matrix. :param adata: Annotated data matrix. :type adata: : ~anndata.AnnData :param encoder: dictionary of encoded labels. :type encoder: Dict :param condition_key: column name of conditions in adata.obs data frame. :type condition_key: String

labels (~numpy.ndarray) – Array of encoded labels label_encoder (Dict) – dictionary with labels and encoded labels as key, value pairs.

labels (~numpy.ndarray) – Array of encoded labels

label_encoder (Dict) – dictionary with labels and encoded labels as key, value pairs.

If adata.X is a sparse matrix, this will convert it in to normal matrix. :param adata: Annotated data matrix. :type adata: AnnData

adata – Annotated dataset.

alias of AnnotatedDataset

**Examples:**

Example 1 (unknown):
```unknown
AnnotatedDataset
```

Example 2 (unknown):
```unknown
label_encoder()
```

Example 3 (unknown):
```unknown
remove_sparsity()
```

Example 4 (unknown):
```unknown
trVAEDataset
```

---
