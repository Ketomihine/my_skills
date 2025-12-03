# Cellcharter-Local-Optimized - Tutorials

**Pages:** 2

---

## Spatial clustering of Nanostring CosMx spatial transcriptomics data — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/notebooks/cosmx_human_nsclc.html

**Contents:**
- Spatial clustering of Nanostring CosMx spatial transcriptomics data
- Contents
- Spatial clustering of Nanostring CosMx spatial transcriptomics data#
- Data preprocessing#
- Dimensionality reduction#
- CellCharter’s spatial clustering#

This tutorial shows an example of spatial clustering of a subset of the CosMx dataset of Non-Small Cell Lung Cancer (NSCLC) from He et al., 2022 using CellCharter. It is a single-cell spatial transcriptomics dataset composed of 8 samples from 5 different patients for a total of more than 800k cells assyed for around 960 genes. We are going to use two samples from non-adjacent sections of patient 9. We are going to use scVI for dimensionality reduction and CellCharter to compute the spatial clusters of all samples together.

Let’s first load the packages that will be necessary for the analysis and download the data from Nanostring’s webiste.

We are going to analyze both samples together to show common cellular niches between the two sections. Hence, we create a list of the 2 anndata associated with each sample and we concatenate it into a single anndata.

We normalize the data similarly to what is done in the non-spatial single-cell case.

In case of transcriptomics data, it’s better to reduce the dimensionality of the data before computing the spatial clusters. We found that scVI is a good method for this task and it can scale to large datasets and it can also be used to reduce batch effects through the batch_key parameter. We are going to use the default parameters of scVI and reduce the dimensionality from 960 to 10 features, but you can find more information about the parameters in the scVI documentation.

It’s now time to compute the spatial clusters. CellCharter encodes all cells of each sample as a network. Every cell is a node and two cells are connected by an edge if they are physically close to each other in the tissue. We can obtain this network using squidpy’s gr.spatial_neighbors function. As shown in the CODEX notebook, the Delaunay triangulation has the drawback of generating connections between distant cells. We remove this long links using CellCharter’s gr.remove_long_links function.

The next step is the neighborhood aggregation, that incorporates the features of a cell’s environment (i.e. neighbors) into the features of the cell itself. It consists of concatenating the features of every cell with the features aggregated from neighbors ad increasing layers from the considered cell, up to a certain layer n_layers. Aggregation functions are used to obtain a single feature vector from the vectors of multiple neighbors, with the default being the mean function.

In this case we use 3 layers of neighbors, so we obtain, for each cell, a feature vector of length 40. That is the cell’s reduced vector size from scVI (10) plus the 3 aggregated vectors of length 10 each, from the 3 layers of neighbors.

Now we can cluster cells based on these features that merge the information of each cell with its neighbors. If already have a specific number of clusters in mind, you can use the tl.Cluster class as shown in the CODEX notebook. However, if you want to use CellCharter’s stability analysis to suggest the best candidates for the number of clusters, you can use the tl.ClusterAutoK class. It is going to repeat max_runs times the clustering for each value K in the range provided in the n_clusters parameter and it will compute the stability between adjacent Ks, as described in CellCharter’s paper. If the stability curve between two runs doesn’t change by more than the convergence_tol parameter, the process will complete early without running the full max_runs times.

Of course, this will increase the computational time, but the scalability of CellCharter’s clustering step makes this analysis tractable even for large-scale datasets.

The best candidates for the number of clusters are the ones associated with peaks of stability. In this case, 8 is a good candidate.

If we omit the k parameter in autok.predict, CellCharter will automatically cluster cells with the number of clusters assoiated with the highest stability. We can still choose the number of clusters by setting the k parameter to the desired value.

Spatial clustering of CODEX spatial proteomics data

© Copyright 2024, CSO group..

**Examples:**

Example 1 (python):
```python
import anndata as ad
import squidpy as sq
import cellcharter as cc
import pandas as pd
import scanpy as sc
import scvi
import numpy as np
import matplotlib.pyplot as plt
from lightning.pytorch import seed_everything

seed_everything(12345)
scvi.settings.seed = 12345
```

Example 2 (unknown):
```unknown
!mkdir tutorial_data
!mkdir tutorial_data/nanostring_data
!wget -P tutorial_data/nanostring_data https://nanostring-public-share.s3.us-west-2.amazonaws.com/SMI-Compressed/Lung9_Rep1/Lung9_Rep1+SMI+Flat+data.tar.gz
!wget -P tutorial_data/nanostring_data https://nanostring-public-share.s3.us-west-2.amazonaws.com/SMI-Compressed/Lung9_Rep2/Lung9_Rep2+SMI+Flat+data.tar.gz
!tar -xzf tutorial_data/nanostring_data/Lung9_Rep1+SMI+Flat+data.tar.gz -C tutorial_data/nanostring_data/.
!tar -xzf tutorial_data/nanostring_data/Lung9_Rep2+SMI+Flat+data.tar.gz -C tutorial_data/nanostring_data/.
```

Example 3 (javascript):
```javascript
mkdir: cannot create directory ‘tutorial_data’: File exists
mkdir: cannot create directory ‘tutorial_data/nanostring_data’: File exists
--2024-08-21 17:07:52--  https://nanostring-public-share.s3.us-west-2.amazonaws.com/SMI-Compressed/Lung9_Rep1/Lung9_Rep1+SMI+Flat+data.tar.gz
Resolving nanostring-public-share.s3.us-west-2.amazonaws.com (nanostring-public-share.s3.us-west-2.amazonaws.com)... 3.5.84.124, 52.218.221.89, 3.5.77.73, ...
Connecting to nanostring-public-share.s3.us-west-2.amazonaws.com (nanostring-public-share.s3.us-west-2.amazonaws.com)|3.5.84.124|:443... connected.
HTTP request sent, awaiting response... 200 OK
Length: 1078783664 (1.0G) [binary/octet-stream]
Saving to: ‘tutorial_data/nanostring_data/Lung9_Rep1+SMI+Flat+data.tar.gz.9’

Lung9_Rep1+SMI+Flat 100%[===================>]   1.00G  17.4MB/s    in 61s     

2024-08-21 17:08:54 (16.8 MB/s) - ‘tutorial_data/nanostring_data/Lung9_Rep1+SMI+Flat+data.tar.gz.9’ saved [1078783664/1078783664]

--2024-08-21 17:08:55--  https://nanostring-public-share.s3.us-west-2.amazonaws.com/SMI-Compressed/Lung9_Rep2/Lung9_Rep2+SMI+Flat+data.tar.gz
Resolving nanostring-public-share.s3.us-west-2.amazonaws.com (nanostring-public-share.s3.us-west-2.amazonaws.com)... 52.92.234.210, 52.218.228.97, 52.92.233.82, ...
Connecting to nanostring-public-share.s3.us-west-2.amazonaws.com (nanostring-public-share.s3.us-west-2.amazonaws.com)|52.92.234.210|:443... connected.
HTTP request sent, awaiting response... 200 OK
Length: 1769589563 (1.6G) [binary/octet-stream]
Saving to: ‘tutorial_data/nanostring_data/Lung9_Rep2+SMI+Flat+data.tar.gz.10’

Lung9_Rep2+SMI+Flat 100%[===================>]   1.65G  13.4MB/s    in 2m 17s  

2024-08-21 17:11:13 (12.3 MB/s) - ‘tutorial_data/nanostring_data/Lung9_Rep2+SMI+Flat+data.tar.gz.10’ saved [1769589563/1769589563]
```

Example 4 (python):
```python
adata_list = []
for sample in ['Lung9_Rep1', 'Lung9_Rep2']:
    adata = sq.read.nanostring(
        path=f'tutorial_data/nanostring_data/{sample}/{sample}-Flat_files_and_images', 
        counts_file=f'{sample}_exprMat_file.csv',
        meta_file=f'{sample}_metadata_file.csv',
        fov_file=f'{sample}_fov_positions_file.csv'
    )

    # Flip y axis
    adata.obsm['spatial_fov'][:, 1] = np.max(adata.obsm['spatial_fov'][:, 1]) - adata.obsm['spatial_fov'][:, 1]

    # Remove negative probes
    adata = adata[:, [c for c in adata.var_names if 'NegPrb' not in c]].copy()
    
    adata.obs['sample'] = sample
    adata_list.append(adata)
```

Example 5 (python):
```python
adata = ad.concat(adata_list, axis=0, merge='same', pairwise=True, index_unique='_')

# 'spatial_fov' refers to global coordinates of the cells.
# Thus, we are going to use 'spatial_fov' and not 'spatial' as spatial coordinates.
adata.uns['spatial_fov'] = {s: {} for s in adata.obs['sample'].unique()}
adata.obs['sample'] = pd.Categorical(adata.obs['sample'])
adata
```

Example 6 (unknown):
```unknown
AnnData object with n_obs × n_vars = 242476 × 960
    obs: 'fov', 'Area', 'AspectRatio', 'CenterX_global_px', 'CenterY_global_px', 'Width', 'Height', 'Mean.MembraneStain', 'Max.MembraneStain', 'Mean.PanCK', 'Max.PanCK', 'Mean.CD45', 'Max.CD45', 'Mean.CD3', 'Max.CD3', 'Mean.DAPI', 'Max.DAPI', 'cell_ID', 'sample'
    uns: 'spatial_fov'
    obsm: 'spatial', 'spatial_fov'
```

Example 7 (python):
```python
sc.pp.filter_genes(adata, min_counts=3)
sc.pp.filter_cells(adata, min_counts=3)
```

Example 8 (python):
```python
adata.layers["counts"] = adata.X.copy()

sc.pp.normalize_total(adata, target_sum=1e6)
sc.pp.log1p(adata)
```

Example 9 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata, 
    layer="counts", 
    batch_key='sample',
)

model = scvi.model.SCVI(adata)
```

Example 10 (unknown):
```unknown
model.train(early_stopping=True, enable_progress_bar=True)
```

Example 11 (unknown):
```unknown
Epoch 33/33: 100%|██████████| 33/33 [15:04<00:00, 27.03s/it, v_num=1, train_loss_step=321, train_loss_epoch=343]
Epoch 33/33: 100%|██████████| 33/33 [15:04<00:00, 27.40s/it, v_num=1, train_loss_step=321, train_loss_epoch=343]
```

Example 12 (python):
```python
adata.obsm['X_scVI'] = model.get_latent_representation(adata).astype(np.float32)
```

Example 13 (unknown):
```unknown
gr.spatial_neighbors
```

Example 14 (unknown):
```unknown
gr.remove_long_links
```

Example 15 (python):
```python
sq.gr.spatial_neighbors(adata, library_key='sample', coord_type='generic', delaunay=True, spatial_key='spatial_fov', percentile=99)
```

Example 16 (python):
```python
cc.gr.aggregate_neighbors(adata, n_layers=3, use_rep='X_scVI', out_key='X_cellcharter', sample_key='sample')
```

Example 17 (unknown):
```unknown
tl.ClusterAutoK
```

Example 18 (unknown):
```unknown
convergence_tol
```

Example 19 (unknown):
```unknown
autok = cc.tl.ClusterAutoK(
    n_clusters=(2,10), 
    max_runs=10,
    convergence_tol=0.001
)
```

Example 20 (python):
```python
autok.fit(adata, use_rep='X_cellcharter')
```

Example 21 (unknown):
```unknown
Iteration 1/10
Iteration 2/10
Iteration 3/10
Iteration 4/10
Iteration 5/10
Iteration 6/10
Iteration 7/10
Iteration 8/10
Iteration 9/10
Iteration 10/10
```

Example 22 (unknown):
```unknown
cc.pl.autok_stability(autok)
```

Example 23 (unknown):
```unknown
autok.predict
```

Example 24 (python):
```python
adata.obs['cluster_cellcharter'] = autok.predict(adata, use_rep='X_cellcharter')
```

Example 25 (python):
```python
sq.pl.spatial_scatter(
    adata, 
    color=['cluster_cellcharter'], 
    library_key='sample',  
    size=30, 
    img=None,
    spatial_key='spatial_fov',
    palette='Set2',
    figsize=(5,5),
    ncols=1,
    library_id=['Lung9_Rep1'],
)
```

Example 26 (python):
```python
sq.pl.spatial_scatter(
    adata, 
    color=['cluster_cellcharter'], 
    library_key='sample',  
    size=30, 
    img=None,
    spatial_key='spatial_fov',
    figsize=(5,5),
    ncols=1,
    library_id=['Lung9_Rep2'],
)
```

---

## Spatial clustering of CODEX spatial proteomics data — cellcharter

**URL:** http://127.0.0.1:9150/en/latest/notebooks/codex_mouse_spleen.html

**Contents:**
- Spatial clustering of CODEX spatial proteomics data
- Contents
- Spatial clustering of CODEX spatial proteomics data#
- Data preprocessing#
- Dimensionality reduction#
- CellCharter’s spatial clustering#
- Proximity analysis#
- Shape characterization#

This tutorial shows an example of spatial clustering of a CODEX dataset of mouse spleens from Goltsev et al., 2018 using CellCharter. The dataset is composed of 3 healthy samples (BALBc-1 to BALBc-3) and 6 samples from mice with the systmeic lupus erythematosus disease (MRL-4 to MRL-9) for a total of more than 700k cells assyed for around 30 protein markers. We are going to use trVAE for dimensionality reduction and CellCharter to compute the spatial clusters of all samples together.

IMPORTANT: to decrease the amount of time required to run the notebook, we are running the analysis on the same dataset but with parameters different from the original publication. Hence, the results may slightly differ from the ones reported in the paper.

Let’s first load the packages that will be necessary for the analysis.

We can download the full dataset directly through CellCharter.

We are now going to scale the intensity values of each marker individually using scanpy’s pp.scale function.

First, we save the unscaled data in the raw version of our anndata object, so that we can retrieve it any time. Then, each sample will be scaled indepenendently. However, scanpy does not implement this functionality, so we will do it manually.

Given the limited number of markers in current spatial proteomics technologies, dimensionality reduction is not stricly necessary. However, we noticed that it can help in reducing noise and speed up the clustering step. This is crucial especially in the cluster stability analysis, that, to suggest the best candidates for the number of clusters, repeats the clustering multiple times.

We are going to use a trVAE model already pretrained on this dataset. First we load the model. In map_location you can specify the device in which you want to load the model. This allows to load, for example, to load on CPU a model trained on a GPU. In fact, this model was trained on a GPU, but we are going to load it on the CPU.

Then we are going to extract the dimensionality-reduced embeddings for all cells of the dataset. We use the dataset labels, which are the same for all cells of this dataset, as condition, because there was no need to correct for batch effects.

If you are using a different dataset, you will have to train your own trVAE model. You can do it using cc.tl.TRVAE, a slightly modified version of the original trVAE model from scArches.

Apart from internal changes, the model has the same interface as the original one, so you can rely on the documentation of the original model for any further information.

It’s now time to compute the spatial clusters. CellCharter encodes all cells of each sample as a network. Every cell is a node and two cells are connected by an edge if they are physically close to each other in the tissue. We can obtain this network using squidpy’s gr.spatial_neighbors function.

However, the Delaunay triangulation used by squidpy has the drawback of generating connections between distant cells. We can see it by zooming in one area of the BALBc-3 sample.

One could decide a maximum radius and pass it as a parameter to the function, but it depends from dataset to dataset based on the spatial resolution of the data. We developed a method called gr.remove_longLinks that removes links that have a distance greater than a certain percentile (the default is the 99th percentile). We can see that it greatly reduces the long links without affecting the rest.

The next step is the neighborhood aggregation. It consists of concatenating the features of every cell with the features aggregated from neighbors ad increasing layers from the considered cell, up to a certain layer n_layers. Aggregation functions are used to obtain a single feature vector from the vectors of multiple neighbors, with the default being the mean function.

In this case we use 3 layers of neighbors, so we obtain, for each cell, a feature vector of length 40. That is the cell’s reduced vector size from trVAE (10) plus the 3 aggregated vectors of length 10 each, from the 3 layers of neighbors.

We create the Gaussian Mixture model, specifying 11 as desired number of clusters. This value was obtained from the cluster stability analysis. For more details, you can check our paper.

Then we fit the model to the data and predict the cluster label of all cells.

We can visualize the spatial clusters for some samples. In this case, we chose a healthy sample, and samples from the early, intermediate and late stage.

The next step is to describe the relative arrangement of spatial clusters in the samples and observe whether the relative proximity between spatial clusters changes between the healthy and disease condition. We extract the condition labels from the sample labels.

We compute select the samples associated with the healthy condition and compute the neighborhood enrichment between the spatial clusters.

We repeat the analysis for the lupus condition.

While it would be possible to compare the differences in neighborhood enrichment by placing one plot next to the other, it is more convenient to use a single plot that shows the difference between the two conditions (i.e. differential neighborhood enrichment).

This is what diff_nhood_enrichment does. Optionally, we also decided to compute pvalues for each pair of clusters and set a threshold for significance. This increases the computational time of the function because it requires performing permutations to compute the pvalues, in this case n_perms=100 permutations.

Luckily our implementation of an analytical version of the non-differential neighborhood enrichment that we just ran is very fast, otherwise we would have to run permutations of permutations. diff_nhood_enrichment also leverages multiprocessing, with the number of cores used being set by the n_jobs parameter.

Similarly as in the paper, we can see that the B-follicles (C8 in pink) lose de adjacency with marginal zones (C7 in dark blue) in the lupus spleen.

The order in the parameter condition_groups controls which condition is the observed one and which is the expected. So, if we invert the order, we see exactly the opposite trend.

Another way to characterize changes in the spatial architecture of tissue samples is by measuring changes in shape of spatial clusters that are in common between the two conditions.

Since a spatial cluster may be repeated in multiple areas of the same sample, we need to find individual local clusters by computing the connected components of the spatial network.

Then, we compute the boundaries around each local cluster.

In CellCharter we implemented four metrics described in the paper: linearity, curl, elongation and purity. In this example we are going to compare only the first two.

As we can see, the spatial cluster that is located between the B-follicles and the PALS tends to become less organized. This is reflected in a decrease of the linear shapes that characterized it, but more importantly in an increase in curl.

cellcharter.pl.shape_metrics

Spatial clustering of Nanostring CosMx spatial transcriptomics data

© Copyright 2024, CSO group..

**Examples:**

Example 1 (python):
```python
import squidpy as sq
import cellcharter as cc
import scanpy as sc
from lightning.pytorch import seed_everything
seed_everything(0)
```

Example 2 (python):
```python
adata = cc.datasets.codex_mouse_spleen('./data/codex_mouse_spleen.h5ad')
adata
```

Example 3 (unknown):
```unknown
AnnData object with n_obs × n_vars = 707474 × 29
    obs: 'cell_type', 'i-niche', 'tile', 'area', 'dataset', 'stage', 'sample'
    uns: 'spatial', 'spatial_cluster_colors'
    obsm: 'blanks', 'spatial'
```

Example 4 (python):
```python
adata.raw = adata.copy()
for sample in adata.obs['sample'].cat.categories:
    adata.X[adata.obs['sample'] == sample, :] = sc.pp.scale(adata[adata.obs['sample'] == sample], copy=True).X
```

Example 5 (unknown):
```unknown
map_location
```

Example 6 (python):
```python
model = cc.tl.TRVAE.load('./tutorial_models/codex_mouse_spleen_trvae', adata, map_location='cpu')
```

Example 7 (unknown):
```unknown
AnnData object with n_obs × n_vars = 707474 × 29
    obs: 'cell_type', 'i-niche', 'tile', 'area', 'dataset', 'stage', 'sample'
    uns: 'spatial', 'spatial_cluster_colors'
    obsm: 'blanks', 'spatial'

INITIALIZING NEW NETWORK..............
Encoder Architecture:
	Input Layer in, out and cond: 29 128 1
	Hidden Layer 1 in/out: 128 128
	Mean/Var Layer in/out: 128 10
Decoder Architecture:
	First Layer in, out and cond:  10 128 1
	Hidden Layer 1 in/out: 128 128
	Output Layer in/out:  128 29
```

Example 8 (python):
```python
adata.obsm['X_trVAE'] = model.get_latent(adata.X, adata.obs['dataset'])
```

Example 9 (unknown):
```unknown
cc.tl.TRVAE
```

Example 10 (unknown):
```unknown
gr.spatial_neighbors
```

Example 11 (python):
```python
sq.gr.spatial_neighbors(adata, library_key='sample', coord_type='generic', delaunay=True)
```

Example 12 (python):
```python
sq.pl.spatial_scatter(
    adata, 
    color='sample', 
    library_key='sample', 
    img=None, 
    title=['BALBc-3'],
    size=2500,
    connectivity_key='spatial_connectivities',
    edges_width=0.3,
    legend_loc=None,
    crop_coord=(900000, 900000, 1700000, 1700000 ),
    library_id=['BALBc-3']
    )
```

Example 13 (python):
```python
cc.gr.remove_long_links(adata)
```

Example 14 (python):
```python
sq.pl.spatial_scatter(
    adata, 
    color='sample', 
    library_key='sample', 
    img=None, 
    title=['BALBc-3'],
    size=2500,
    connectivity_key='spatial_connectivities',
    edges_width=0.3,
    legend_loc=None,
    crop_coord=(900000, 900000, 1700000, 1700000 ),
    library_id=['BALBc-3']
    )
```

Example 15 (python):
```python
cc.gr.aggregate_neighbors(adata, n_layers=3, use_rep='X_trVAE')
```

Example 16 (unknown):
```unknown
gmm = cc.tl.Cluster(
    n_clusters=11, 
    random_state=12345,
    # If running on GPU
    #trainer_params=dict(accelerator='gpu', devices=1)
)
```

Example 17 (python):
```python
gmm.fit(adata, use_rep='X_cellcharter')
adata.obs['spatial_cluster'] = gmm.predict(adata, use_rep='X_cellcharter')
```

Example 18 (unknown):
```unknown
Epoch 45: 100%|██████████| 1/1 [00:00<00:00,  1.12it/s, nll=21.30]
Predicting DataLoader 0: 100%|██████████| 1/1 [00:00<00:00,  2.57it/s]
```

Example 19 (python):
```python
sq.pl.spatial_scatter(
    adata, 
    color='spatial_cluster', 
    library_key='sample', 
    img=None, 
    title=['BALBc-1', 'MRL-4 (early)', 'MRL-8 (intermediate)', 'MRL-9 (late)'],
    size=2500,
    ncols=1,
    library_id=['BALBc-1', 'MRL-4', 'MRL-8', 'MRL-9'],
)
```

Example 20 (python):
```python
cc.gr.enrichment(adata, group_key='spatial_cluster', label_key='cell_type')
cc.pl.enrichment(adata, group_key='spatial_cluster', label_key='cell_type', figsize=(4,4), fontsize=6, dot_scale=1)
```

Example 21 (python):
```python
adata.obs['condition'] = adata.obs['sample'].str.split('-').str[0].astype('category')
```

Example 22 (python):
```python
adata_balbc = adata[adata.obs['condition'] == 'BALBc']
cc.gr.nhood_enrichment(
    adata_balbc,
    cluster_key='spatial_cluster',
)

cc.pl.nhood_enrichment(
    adata_balbc,
    cluster_key='spatial_cluster',
    annotate=True,
    vmin=-1,
    vmax=1,
    figsize=(3,3),
    fontsize=5,
)
```

Example 23 (python):
```python
adata_mrl = adata[adata.obs['condition'] == 'MRL']
cc.gr.nhood_enrichment(
    adata_mrl,
    cluster_key='spatial_cluster',
)

cc.pl.nhood_enrichment(
    adata_mrl,
    cluster_key='spatial_cluster',
    annotate=True,
    vmin=-1,
    vmax=1,
    figsize=(3,3),
    fontsize=5,
)
```

Example 24 (unknown):
```unknown
diff_nhood_enrichment
```

Example 25 (unknown):
```unknown
n_perms=100
```

Example 26 (unknown):
```unknown
diff_nhood_enrichment
```

Example 27 (python):
```python
cc.gr.diff_nhood_enrichment(
    adata,
    cluster_key='spatial_cluster',
    condition_key='condition',
    library_key='sample',
    pvalues=True,
    n_jobs=15,
    n_perms=100
)
```

Example 28 (python):
```python
cc.pl.diff_nhood_enrichment(
    adata,
    cluster_key='spatial_cluster',
    condition_key='condition',
    condition_groups=['MRL', 'BALBc'],
    annotate=True,
    figsize=(3,3),
    significance=0.05,
    fontsize=5
)
```

Example 29 (unknown):
```unknown
condition_groups
```

Example 30 (python):
```python
cc.pl.diff_nhood_enrichment(
    adata,
    cluster_key='spatial_cluster',
    condition_key='condition',
    condition_groups=['BALBc', 'MRL'],
    annotate=True,
    figsize=(3,3),
    significance=0.05,
    fontsize=5
)
```

Example 31 (python):
```python
cc.gr.connected_components(adata, cluster_key='spatial_cluster')
```

Example 32 (python):
```python
cc.tl.boundaries(adata, min_hole_area_ratio=0.1)
```

Example 33 (python):
```python
cc.tl.linearity(adata)
cc.tl.curl(adata)
```

Example 34 (python):
```python
cc.pl.shape_metrics(
    adata,
    condition_key='condition', 
    condition_groups=['BALBc', 'MRL'],
    cluster_key='spatial_cluster', 
    cluster_id=[10], 
    title='C4 - B-PALS shape',
    figsize=(4,3),
    fontsize=6
)
```

---
