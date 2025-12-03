# Banksy-Merged-V3 - Notebooks

**Pages:** 7

---

## DLPFC_harmony_multisample

**URL:** http://127.0.0.1:9001/banksy_merged/references/notebooks_html/DLPFC_harmony_multisample.html

**Contents:**
- Pre-process data¶
- Load sample¶
- Stagger the spatial coordinates across the samples, so that spots from different samples do not overlap (sample specific treatment)¶
- Data Preprocessing¶
  - Subset to 2000 HVGs¶
- Running BANKSY (with AGF)¶
  - Calculate Banksy matrix¶
- Dimensionality Reduction and Harmony¶
- Run Banksy Clustering¶
- Plot Banksy clustering result¶
- Compute ARI¶
  - Identify banksy output matching target num_labels¶
  - Plot banksy results¶
  - Refined banksy labels¶

Load multiple samples into a single AnnData object. Note: Assume common genes across all samples

R derived HVGs are used to match results in Banksy R vignette

Finally we run BANKSY using the following (default) parameters for cell-typing:

From, the BANKSY embeddings, we then

**Examples:**

Example 1 (python):
```python
import platform
platform.python_version()
```

Example 2 (python):
```python
import os,csv,re
import pandas as pd
import numpy as np

import math
from scipy.sparse import issparse
import random 
import warnings
warnings.filterwarnings("ignore")

import matplotlib.pyplot as plt

import scanpy as sc
import anndata as ad

# opencv for reading in images only
import cv2

import time
```

Example 3 (python):
```python
seeds = [0]
random.seed(seeds[0])
np.random.seed(seeds[0])
```

Example 4 (python):
```python
print(f" numpy: {np.__version__}, pandas: {pd.__version__} scanpy: {sc.__version__}")
print(f"cv2: {cv2.__version__}")

def print_adata_minmax(adata):
    print(f"minimum value: {np.amax(adata.X):0.3f}, maximum value: {np.amin(adata.X):0.3f}\n")
```

Example 5 (python):
```python
from sklearn.metrics.cluster import adjusted_rand_score

def calc_ari(adata, manual:str, predicted:str):
    return adjusted_rand_score(
        adata.obs[manual].cat.codes, 
        adata.obs[predicted].cat.codes
    )
```

Example 6 (python):
```python
from scanpy import read_10x_h5

samples = [
    "151507","151669","151673"
]

num_clusters_list = [7,5,7]

samples_data = {}
```

Example 7 (python):
```python
from banksy_utils import filter_utils
from banksy.embed_banksy import convert2dense
    
def load_multisamples_as_one(sample):
    ### data loading ###
    data_path = os.path.join("data","DLPFC", sample)
    expr_path = os.path.join(data_path, f"{sample}_raw_feature_bc_matrix.h5")
    spatial_path = os.path.join(data_path, f"tissue_positions_list.txt")
    manual_path = os.path.join("data","DLPFC","barcode_level_layer_map.tsv")

    # load data
    adata = read_10x_h5(expr_path)
    spatial = pd.read_csv(spatial_path, sep=",", header=None,
                          na_filter=False, index_col=0)
    spatial = pd.merge(adata.obs, spatial, how='left', left_index=True, right_index=True) #match order in adata object

    # load manual annotations
    manual = pd.read_csv(manual_path, sep="\t", header=None,
                         names=["sample_no", "layer"],
                         na_filter=False, index_col=0)
    manual = manual.loc[manual["sample_no"] == int(sample), :]
    manual = pd.merge(adata.obs, manual, how='left', left_index=True, right_index=True) #match order in adata object

    adata.var_names_make_unique(join = ".")

    # include coordinates information
    adata.obs["x1"] = spatial[1]
    adata.obs["x_array"] = spatial[2]
    adata.obs["y_array"] = spatial[3]
    adata.obs["x_pixel"] = spatial[4]
    adata.obs["y_pixel"] = spatial[5]

    # include manual annotation
    adata.obs["manual_annotations"] = manual["layer"]
    adata.obs["manual_annotations"].fillna(value="other", inplace=True)

    adata.obs["manual_annotations"] = adata.obs["manual_annotations"].astype("category")

    # Select captured samples
    adata.var_names = [i.upper() for i in list(adata.var_names)]
    adata.var["genename"] = adata.var.index.astype("str")
    return adata
```

Example 8 (python):
```python
for sample in samples:
    if sample == samples[0]:
        adata = load_multisamples_as_one(sample)
        adata.obs['sample'] = sample
        print('*'*10 + str(sample) + '*'*10)
        print(adata)
    else:
        adata_temp = load_multisamples_as_one(sample)
        adata_temp.obs['sample'] = sample
        adata_temp_obs = pd.concat([adata.obs, adata_temp.obs])
        adata = ad.concat([adata, adata_temp], label="sample",  join="outer")
        adata.obs = adata_temp_obs
        print('*'*10 + str(sample) + '*'*10)
        print(adata)

# remove unannotated spots
adata = adata[adata.obs["manual_annotations"] != "other", :]

tar_sum = np.median(adata.X.sum(axis=1).A1)
```

Example 9 (python):
```python
# Before staggering the spatial coordinates
fig  = plt.figure(figsize=(9, 6) , constrained_layout=True)
scatterplot = plt.scatter(adata.obs['x_pixel'],
                          adata.obs['y_pixel'],
                          c=[int(x) for x in adata.obs['sample']])
```

Example 10 (python):
```python
# Staggering
coords_df = pd.DataFrame(adata.obs[['x_pixel', 'y_pixel', 'sample']])
coords_df['x_pixel'] = coords_df.groupby('sample')['x_pixel'].transform(lambda x: x - x.min())
global_max_x = max(coords_df['x_pixel']) * 1.5
```

Example 11 (python):
```python
#Turn samples into factors
coords_df['sample_no'] = pd.Categorical(coords_df['sample']).codes

#Update x coordinates
coords_df['x_pixel'] = coords_df['x_pixel'] + coords_df['sample_no'] * global_max_x
coords_df
```

Example 12 (python):
```python
#Update staggered coords to AnnData object
adata.obs['x_pixel'] = coords_df['x_pixel']
adata.obs['y_pixel'] = coords_df['y_pixel']
```

Example 13 (python):
```python
# AFTER staggering the spatial coordinates
fig  = plt.figure(figsize=(24, 6) , constrained_layout=True)
scatterplot = plt.scatter(adata.obs['x_pixel'],
                          adata.obs['y_pixel'],
                          c=[int(x) for x in adata.obs['sample']],
                          s=3)
```

Example 14 (python):
```python
# normalization
adata = filter_utils.normalize_total(adata, method = 'RC', target_sum=tar_sum)
```

Example 15 (python):
```python
r_hvg = pd.read_csv(os.path.join("data","DLPFC", "harmony", "Rvig_harmony2k.csv")) #HVGs Union of all 4 samples 
r_hvg
r_hvg['hvgs'] = r_hvg['hvgs'].str.upper()
r_hvg = r_hvg.astype(str)
adata = adata[:, r_hvg['hvgs']]
```

Example 16 (unknown):
```unknown
cell-typing
```

Example 17 (python):
```python
## banksy parameters ##
from banksy.initialize_banksy import initialize_banksy
coord_keys = ('x_pixel', 'y_pixel', 'coord_xy')
nbr_weight_decay = 'scaled_gaussian'
k_geom = 18
x_coord, y_coord, xy_coord = coord_keys[0], coord_keys[1], coord_keys[2]


from banksy.main import concatenate_all
from banksy.embed_banksy import generate_banksy_matrix
resolutions = [0.40] # clustering resolution for UMAP
pca_dims = [20] # Dimensionality in which PCA reduces to
lambda_list = [0.2] # list of lambda parameters
m = 1
from banksy_utils.umap_pca import pca_umap
from banksy.cluster_methods import run_Leiden_partition
from banksy.plot_banksy import plot_results
c_map =  'tab20' # specify color map


### run banksy ###


# Include spatial coordinates information
raw_y, raw_x = adata.obs[y_coord], adata.obs[x_coord]
adata.obsm[xy_coord] = np.vstack((adata.obs[x_coord].values, adata.obs[y_coord].values)).T

banksy_dict = initialize_banksy(adata,
                                coord_keys,
                                k_geom,
                                nbr_weight_decay=nbr_weight_decay,
                                max_m=m,
                                plt_edge_hist= True,
                                plt_nbr_weights= True,
                                plt_agf_angles=False,
                                plt_theta=False
                               )

banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m=m)


banksy_dict["nonspatial"] = {
    # Here we simply append the nonspatial matrix (adata.X) to obtain the nonspatial clustering results
    0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }
}

print(banksy_dict['nonspatial'][0.0]['adata'])
```

Example 18 (unknown):
```unknown
pca_umap(banksy_dict,
         pca_dims=pca_dims,
         add_umap=False
        )
```

Example 19 (python):
```python
from harmony import harmonize
import umap

for pca_dim in pca_dims:
    # Run Harmony on PCA
    Z = harmonize(banksy_dict[nbr_weight_decay][0.2]["adata"].obsm[f'reduced_pc_{pca_dim}'], 
                  banksy_dict[nbr_weight_decay][0.2]["adata"].obs, batch_key = 'sample')
    
    print(f'Replacing adata.obsm["reduced_pc_{pca_dim}"] with harmony corrected embeddings.')
    banksy_dict[nbr_weight_decay][0.2]["adata"].obsm[f'reduced_pc_{pca_dim}'] = Z
    
    # Run UMAP
    reducer = umap.UMAP(transform_seed = 42)
    umap_embedding = reducer.fit_transform(Z)
    banksy_dict[nbr_weight_decay][0.2]["adata"].obsm[f"reduced_pc_{pca_dim}_umap"] = umap_embedding
```

Example 20 (python):
```python
from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
)
```

Example 21 (python):
```python
fig  = plt.figure(figsize=(12, 6) , constrained_layout=True)
grid = fig.add_gridspec(ncols=3, nrows=2) #modify columns and row of final plot base on expected output figure 

for counter, sample in enumerate(samples):
    for params_name in results_df.index:
        if params_name == 'scaled_gaussian_pc20_nc0.20_r0.40': 
            tmp_df = results_df
            tmp_label = tmp_df.loc[params_name, "labels"]
            tmp_adata = tmp_df.loc[params_name, "adata"].copy()

            # If label information is not stored in anndata object 
            tmp_adata.obs['labels_' + params_name] = pd.Categorical(tmp_label.dense)
        
            adata_plt_temp = tmp_adata[tmp_adata.obs['sample'] == sample]
            
            # plot refined spatial plot
            ax_locs1 = fig.add_subplot(grid[0, counter])
            scatterplot = ax_locs1.scatter(adata_plt_temp.obs[coord_keys[0]],
                                          adata_plt_temp.obs[coord_keys[1]],
                                          c=adata_plt_temp.obs['labels_' + params_name],
                                          cmap=c_map,
                                          vmin=0, vmax=max_num_labels - 1,
                                          s=3, alpha=1.0)
            ax_locs1.set_aspect('equal', 'datalim')
            ax_locs1.set_title(f'BANKSY {sample} Labels', fontsize=8, fontweight="bold", )
```

Example 22 (python):
```python
ari = []
num_clus = []
sample_series = []
index_series = []

for counter, sample in enumerate(samples):
    for params_name in results_df.index:
        tmp_df = results_df
        tmp_label = tmp_df.loc[params_name, "labels"]
        tmp_adata = tmp_df.loc[params_name, "adata"].copy()

        
        # If label information is not stored in anndata object 
        tmp_adata.obs['labels_' + params_name] = pd.Categorical(tmp_label.dense)
        
        adata_ari_temp = tmp_adata[tmp_adata.obs['sample'] == sample]
        adata_ari_temp.obs["manual_annotations"] = adata_ari_temp.obs["manual_annotations"].astype("category") # convert to categorical data for ARI computation

        ari.append(calc_ari(adata_ari_temp, "manual_annotations", 'labels_' + params_name))
        num_clus.append(results_df.loc[params_name, "num_labels"])
        sample_series.append(sample)
        index_series.append(params_name)

ari_df = pd.DataFrame(ari)
ari_df['num_labels'] = num_clus
ari_df['sample'] = sample_series
ari_df['df_index'] = index_series
```

Example 23 (python):
```python
for i, sample in enumerate(samples):
    tar_clus = num_clusters_list[i]
    print(ari_df[(ari_df['num_labels']==tar_clus) & (ari_df['sample'] == sample) & (ari_df['df_index'].str.contains('scaled_gaussian_'))])
    print(np.median(ari_df[0][(ari_df['num_labels']==tar_clus) & (ari_df['sample'] == sample) & (ari_df['df_index'].str.contains('scaled_gaussian_'))]))
```

Example 24 (python):
```python
target_params = ['scaled_gaussian_pc20_nc0.20_r0.40' ]

fig  = plt.figure(figsize=(12,8), constrained_layout=True)
grid = fig.add_gridspec(ncols=3, nrows=2)

for counter, sample in enumerate(samples):
    for counter2, params_name in enumerate(target_params):
        tmp_df = results_df
        tmp_label = tmp_df.loc[params_name, "labels"]
        tmp_adata = tmp_df.loc[params_name, "adata"].copy()

        
        # If label information is not stored in anndata object 
        tmp_adata.obs['labels_' + params_name] = pd.Categorical(tmp_label.dense)
        
        adata_ari_temp = tmp_adata[tmp_adata.obs['sample'] == sample]
        print_ari = ari_df[(ari_df['sample'] == sample) & (ari_df['df_index'].str.contains(params_name))][0].values[0]
       
        ## plot spatial location
        ax_locs1 = fig.add_subplot(grid[counter2*2, counter])
        weights_graph =  banksy_dict['scaled_gaussian']['weights'][0]
        scatterplot = ax_locs1.scatter(adata_ari_temp.obs[coord_keys[0]],
                                       adata_ari_temp.obs[coord_keys[1]],
                                       c=adata_ari_temp.obs['labels_' + params_name],
                                       cmap=c_map,
                                       vmin=0, vmax=max_num_labels - 1,
                                       s=3, alpha=1.0)
        ax_locs1.set_aspect('equal')
        ax_locs1.set_title(f'BANKSY {sample} Labels ARI= {print_ari:.5f}', fontsize=8, fontweight="bold", )
        
        # plot  UMAP
        ax_locs2 = fig.add_subplot(grid[1+counter2*2, counter])
        scatterplot = ax_locs2.scatter(adata_ari_temp.obsm['reduced_pc_20_umap'][:,0],
                                       adata_ari_temp.obsm['reduced_pc_20_umap'][:,1],
                                       c=adata_ari_temp.obs['labels_' + params_name],
                                       cmap=c_map,
                                       s=3, alpha=1.0)
        ax_locs2.set_aspect('equal')
        ax_locs2.set_title(f'BANKSY {sample} ({params_name})', fontsize=6, fontweight="bold", )
```

Example 25 (python):
```python
from banksy_utils.refine_clusters import refine_once

target_params = ['scaled_gaussian_pc20_nc0.20_r0.40' ]

fig  = plt.figure(figsize=(12,8) , constrained_layout=True)
grid = fig.add_gridspec(ncols=3, nrows=2)

for counter, sample in enumerate(samples):
    for counter2, params_name in enumerate(target_params):
        tmp_df = results_df
        tmp_label = tmp_df.loc[params_name, "labels"]
        tmp_adata = tmp_df.loc[params_name, "adata"].copy()

        # If label information is not stored in anndata object
        tmp_adata.obs['labels_' + params_name] = pd.Categorical(tmp_label.dense)

        adata_ari_temp = tmp_adata[tmp_adata.obs['sample'] == sample]
        adata_ari_temp.obs["manual_annotations"] = adata_ari_temp.obs["manual_annotations"].astype("category") # convert to categorical data for ARI computation


        ### refine labeling results
        adata_ari_temp.obsm['coord_xy'] = adata.obsm['coord_xy'][adata.obs['sample']==sample]
        refine_label, refine_ari, total_entropy = refine_once(adata_ari_temp,
                                      raw_labels = adata_ari_temp.obs['labels_' + params_name],
                                      truth_labels = adata_ari_temp.obs['manual_annotations'].values,
                                      coord_keys = coord_keys,
                                      num_neigh = k_geom)

        # plot refined spatial plot
        ax_locs1 = fig.add_subplot(grid[counter2*2, counter])
        scatterplot = ax_locs1.scatter(adata_ari_temp.obs[coord_keys[0]],
                                      adata_ari_temp.obs[coord_keys[1]],
                                      c=refine_label,
                                      cmap=c_map,
                                      vmin=0, vmax=max_num_labels - 1,
                                      s=3, alpha=1.0)
        ax_locs1.set_aspect('equal')
        ax_locs1.set_title(f'BANKSY {sample} refined Labels ARI= {refine_ari:.5f}', fontsize=8, fontweight="bold", )
        
        # plot refined UMAP
        ax_locs2 = fig.add_subplot(grid[1+counter2*2, counter])
        scatterplot = ax_locs2.scatter(adata_ari_temp.obsm['reduced_pc_20_umap'][:,0],
                                       adata_ari_temp.obsm['reduced_pc_20_umap'][:,1],
                                       c=refine_label,
                                       cmap=c_map,
                                       s=3, alpha=1.0)
        ax_locs2.set_aspect('equal')
        ax_locs2.set_title(f'BANKSY {sample} ({params_name})', fontsize=6, fontweight="bold", )
```

---

## CODEX_B012_tissue_segmentation

**URL:** http://127.0.0.1:9001/banksy_merged/references/notebooks_html/CODEX_B012_tissue_segmentation.html

**Contents:**
  - Analysis for CODEX¶
  - Create AnnData object¶
  - Pre-process the loaded data¶
  - Preliminary Analysis¶
- Running BANKSY¶
  - Initalize the weighted neighbourhood graphs for BANKSY¶
- Create BANKSY Matrix¶
  - Perform Dimensionality Reduction¶
- Run Leiden Parition and plot the results¶
  - BANKSY's labels show good agreement with annotated Neighbourhoods¶

CODEX dataset: This dataset contains samples from all donors. Here, we focus on identifying tissue segments from the transverse segment for donor B008. This can be accessed via meta_df['unique_region'] == B008_Trans

Finally we run BANKSY using the following (default) parameters for cell-typing:

From, the BANKSY embeddings, we then

**Examples:**

Example 1 (python):
```python
# This is the simplified python script that demonstrates how to directly run slide-seq v1 dataset with BANKSY
import os, time, random, gc
import anndata
from anndata import AnnData
import numpy as np
import pandas as pd
import warnings
from banksy_utils.color_lists import spagcn_color
warnings.filterwarnings("ignore")
import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1  # errors (0), warnings (1), info (2), hints (3)

seed = 0
np.random.seed(seed)
random.seed(seed)
start = time.perf_counter_ns()
```

Example 2 (unknown):
```unknown
GSM7423_09_CODEX_HuBMAP_alldata_Dryad_merged.csv
```

Example 3 (unknown):
```unknown
data/CODEX/23_09_CODEX_HuBMAP_alldata_Dryad_merged
```

Example 4 (python):
```python
file_path = os.path.join("data", "CODEX","CODEX_csv_data")
metadata_file = "23_09_CODEX_HuBMAP_alldata_Dryad_merged.csv"
meta_df = pd.read_csv(os.path.join(file_path, metadata_file), index_col=0)
```

Example 5 (unknown):
```unknown
meta_df['unique_region'] == B008_Trans
```

Example 6 (unknown):
```unknown
# See all unique regions availale for clustering
meta_df['unique_region'].unique()
```

Example 7 (unknown):
```unknown
unique_regions = ["B012_Ileum", "B012_Right", "B012_Trans"]
meta_df = meta_df.loc[meta_df['unique_region'].isin(unique_regions)]
meta_df
```

Example 8 (unknown):
```unknown
cell-expression matrix
```

Example 9 (python):
```python
right_df =  meta_df.loc[meta_df['unique_region'] == 'B012_Right']
adata = AnnData(X = np.array(right_df.iloc[:, :47]), obs = right_df.iloc[:, 47:])
adata.var_names_make_unique()

gc.collect()
```

Example 10 (python):
```python
adata.obsm['coord_xy']
```

Example 11 (python):
```python
# Stack coordinate array
coord_keys = ('Xcorr', 'Ycorr', 'coord_xy')
adata.obsm[coord_keys[2]] = np.vstack((adata.obs[coord_keys[0]].values,adata.obs[coord_keys[1]].values)).T

adata.obs
```

Example 12 (unknown):
```unknown
B006_ascending
```

Example 13 (unknown):
```unknown
communities
```

Example 14 (python):
```python
import matplotlib.pyplot as plt
plt.rcParams["figure.figsize"] = (10,10)
cmap = plt.get_cmap('tab20')
sc.pl.scatter(adata, x='Xcorr', y='Ycorr', color='Tissue Segment',  color_map=cmap, title=f"Tissue segments in region {unique_regions}", show = False,size = 5)
plt.show()
```

Example 15 (unknown):
```unknown
cell-typing
```

Example 16 (python):
```python
from banksy.main import median_dist_to_nearest_neighbour
from banksy.initialize_banksy import initialize_banksy
from banksy.embed_banksy import generate_banksy_matrix
from banksy.main import concatenate_all

k_geom = 15  # only for fixed type
max_m = 1  # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian"  # can also be "reciprocal", "uniform" or "ranked"
resolutions = list(np.arange(0.08, 0.1, 0.005))#[0.08]  # clustering resolution for leiden algorithm
max_labels = None # Number of clusters for tissue segmentation
pca_dims = [20]  # Dimensionality in which PCA reduces to
lambda_list = [0.8]
```

Example 17 (python):
```python
nbrs = median_dist_to_nearest_neighbour(adata, key=coord_keys[2])
banksy_dict = initialize_banksy(adata,
                                coord_keys,
                                k_geom,
                                nbr_weight_decay=nbr_weight_decay,
                                max_m=max_m,
                                plt_edge_hist=False,
                                plt_nbr_weights=True,
                                plt_agf_angles=False,
                                plt_theta=False
                                )
```

Example 18 (python):
```python
banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

# Create output folder path if not done so
output_folder = os.path.join(file_path, 'BANKSY-Results')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)
```

Example 19 (python):
```python
from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims = pca_dims,
         add_umap = True
         )
```

Example 20 (python):
```python
from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
    max_labels = max_labels,
)
```

Example 21 (unknown):
```unknown
results_df[results_df['num_labels']==3]
```

Example 22 (python):
```python
from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map
weights_graph =  banksy_dict['scaled_gaussian']['weights'][1]

plot_results(
    #results_df,
    results_df[results_df['num_labels']==3],
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'BANKSY-Results'),
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True, # Save Full Plot
    dataset_name = f"CODEX-{unique_regions}",
    save_labels=True
)
results_df.to_csv(os.path.join(file_path, "Summary.csv"))
```

Example 23 (python):
```python
# We can access the clusters from banksy using the following command
banksy_spatial_clusters = results_df.labels[results_df.index[0]]
banksy_spatial_clusters.dense
```

Example 24 (python):
```python
from sklearn.metrics import adjusted_rand_score as ari, adjusted_mutual_info_score as ami
from sklearn.metrics import matthews_corrcoef as mcc
def calculate_metrics(cluster_labels, annotated_labels, verbose=True):
    # A custom function to calcualte all metrics
    ari_score  = ari(cluster_labels, annotated_labels)
    ami_score =   ami(cluster_labels, annotated_labels)

    if isinstance(annotated_labels.dtype, pd.CategoricalDtype):
        print("Converting annotations to required 'int' type for computing MCC")
        annotated_labels = annotated_labels.cat.codes

    mcc_score =  mcc(cluster_labels,annotated_labels)
    if verbose:
        print("--- Summarizing metrics ---")
        print(f"ARI: {ari_score:.3f}")
        print(f"AMI: {ami_score:.3f}")
        print(f"MCC: {mcc_score:.3f}")
    return ari_score, ami_score, mcc_score

banksy_ari, banksy_ami, banksy_mcc = calculate_metrics(banksy_spatial_clusters.dense, adata.obs['Tissue Segment'])
#nonspatial_ari, nonspatial_ami, nonspatial_mcc = calculate_metrics(nonspatial_clusters.dense, adata.obs['Community'])
```

---

## slideseqv1_analysis

**URL:** http://127.0.0.1:9001/banksy_merged/references/notebooks_html/slideseqv1_analysis.html

**Contents:**
- Load Slide-seq Dataset¶
  - Loading anndata file or converting raw files to anndata format (h5ad)¶
  - Display Anndata Object¶
  - Preprocessing the Data using Scanpy¶
  - Get preview of the preprocessed data:¶
- Visualize the histogram plot of total_counts and n_genes (Optional)¶
- Do an initial filter of cells by their cell counts, MT count and gene counts¶
  - We can then first filter cells by their counts, MT and gene filters.¶
  - Show summary of data after filtering by cell counts and MT¶
  - Plot the Histograms of the filtered dataset¶
  - Visualize the position of cells using a scatter plot¶
- Normalize & Filter highly variable genes (HVG)¶
  - Normalize data matrix using normalize_total¶
  - Filter by Highly Variable Genes (HVG) using a specified threshold¶
  - Check genes and cells annotations¶
- Generate spatial weights graph¶
    - In BANKSY, we imagine edges / connections in the graph to represent neighbour relationships between cells¶
  - Construction of the spatial $k_{geom}$ Nearest-Neighbour graph¶
  - Generate spatial weights from distance¶
  - Optional Visualization of Weights and edge graphs¶
- Generate BANKSY matrix¶
  - Append Non-spatial results to the banksy_dict for comparsion¶
- Reduce dimensions of each data matrix¶
  - Cluster cells using a partition algorithm¶
- Plot results¶
  - Visualize the clustering results from BANKSY, including the clusters from the Umap embbedings¶
  - (Data Analysis) Analyzing Results from BANKSY¶
  - DE analysis of self genes (only) from BANKSY clustering¶
  - Show connection grid¶
- Plot DE genes of clusters from scRNAseq reference atlas¶
  - Get scRNA-seq reference marker genes and compute metagene¶
  - Comparison between spatial, nonspatial and RCTD weights¶

Allocate path to folder and the file name of the designated AnnaData Object (in .h5ad format)

Use display_adata to show summary of anndata object

We then preprocess the raw data as follows:

Display the qc-metrics under its observations and variables

We can visualize the unfiltered and filtered histograms for total_counts and n_genes variables in the adata object

The filtered histograms are plotted after filtering by the upper threshold of total counts total_counts_cuttoff, the upper threshold of n_genes n_genes_high_cutoff, and the lower threshold of n_genes

For slideseq_v2, we customize the plot with a puck_center

We use the raw count data (flavor = "seurat_v3") or log-transformed data (flavor = "seurat"). Here, we recommend using the default seurat flavor from Scanpy.

Here we keep the original AnnData object (adata_allgenes) for the analysis of the results produced by BANKSY if nessecary. However, we will mostly be running banksy with the filtered AnnData object (adata)

Display attribute of the filtered data after filtering steps and HVG analysis

In doing so, the banksy algorithm requires the following specifications in the main BANKSY algorithm:

The number of spatial neighbours num_neighbours, this is also known as the $k_{geom}$ parameter in the manuscript.

Assigning weights (dependent on inter-cell spatial distances) to edges in the connected spatial graph. By default, we use the gaussian decay option, where weights decay as a function of distnace to the index cell with $\sigma$ = sigma. As default, we set $\sigma$ to be the median distance between cells, and do not prescribe any cutoff-radius p_outside (no cutoff is conducted).

The Azumithal Gabor Filter parameter max_m which indicates whether to use the AGF (max_m = 1) or just the mean expression (max_m = 0). By default, we set max_m = 1.

We represent connections between cells and its neighbours in a graph $G = \{N,E,W\}$, comprising of a set of nodes $n \in N$. edges representing connectivity between cells $e \in E$, the edges are be weighted $w \in W$ as a function of the spatial distance between cells.

Weight of edges can be represented by uniform distance (i.e., a closer neighbour will have a higher weight), or using reciprocal ($\frac{1}{r})$. As mentioned above, BANKSY by default applies a gaussian envelope function to map the distance (between nodes) to the weights the connection of cell-to-neighbor

Here, we generate the spatial weights using the gaussian decay function from the median distance to the k-th nearest neighbours as specified earlier.

The utility functions plot_edge_histograms, plot_weights, plot_theta_graph can be used to visualize the characteristics of the edges, weights and theta (from the AGF) respectively.

(1) Visualize the edge histogram to show the histogram of distances between cells and the weights between cells by setting plt_edge_hist = True

(2) Visualize weights by plotting the connections. Line thickness is proportional to edge weight (normalized by highest weight across all edges) by setting plt_weights = True

(3) Visualize weights with Azimuthal angles. Visualizing the azimuthal angles computed by the AGF by colour, the azimuthal connectivities are annotated in red. Warning: this plot many take a few minutes to compute for large datasets. By default, plt_agf_angles = False

(4) Visualize angles around random cell. Plot points around a random index cell, annotated with angles from the index cell. plot_theta = True

To generate the BANKSY matrix, we proceed with the following:

Here, we save all the results in the dictionary (banksy_dict), which contains the results from the subsequent operations for BANKSY.

We utilize two common methods for dimensionality reduction:

For the purpose of this dataset, we cluster cells using the leiden algorithm (use !pip install leidenalg if package missing) partition methods. Other clustering algorithms include louvain (another resolution based clustering algorithm), or mclust (a clustering based on gaussian mixture model).

Note that by default, we recommend resolution-based clustering (i.e., leiden or louvain) if no prior information on the number of clusters known. However, if the number of clusters is known a priori, the user can use mclust (gaussian-mixture model) by specifying the number of clusters beforehand.

We manually annotate the cluster layers generated by BANKSY and analyze its generated clusters. However, note that the clusters may differ slightly between versions of different modules due to the randomness in the leiden partition. The annotations below are exclusive to the analysis obtained from our environnment only.

combine 2 Granular layer clusters, merge all unknown clusters

Show heatmap representing how intermingled each cluster is with each other cluster. Arrange clusters (each corresponding to a cell type) in order of layers of the cerebellum, from MLI to Oligo.

compare spatial map of selected clusters side by side:

Note this requires the RCTD weights from the dropviz.org webpage

Marker genes are obtained from reference scRNA-seq dataset available at dropviz.org.

DE genes are compared against rest of cerebellum with parameters (default):

Marker genes filtered out in preprocessing are not included.

Note: Figure in paper was generated using older version of scanpy, where the MLI and Purkinje layer were merged into a single cluster. Non-spatial finds more clusters this version (latest versions of Scanpy and other packages), but is still much less accurate than BANKSY

**Examples:**

Example 1 (python):
```python
import os, re
import numpy as np
import pandas as pd
from IPython.display import display
import warnings
warnings.filterwarnings("ignore") 

import scipy.sparse as sparse
from scipy.io import mmread
from scipy.stats import pearsonr, pointbiserialr

import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.lines import Line2D

import seaborn as sns
import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1 # errors (0), warnings (1), info (2), hints (3)
plt.rcParams["font.family"] = "Arial"
sns.set_style("white")

import random
# Note that BANKSY itself is deterministic, here the seeds affect the umap clusters and leiden partition
seed = 1234
np.random.seed(seed)
random.seed(seed)
```

Example 2 (python):
```python
# Define File paths
file_path = os.path.join("data", "slide_seq", "v1")
gcm_filename = "Cerebellum_MappedDGEForR.csv"

# (Optional) Arguments for load_data only if annadata is not present
locations_filename = "Cerebellum_BeadLocationsForR.csv"
adata_filename = "slideseqv1_cerebellum_adataraw.h5ad"
```

Example 3 (python):
```python
load_adata_directly
```

Example 4 (python):
```python
from banksy_utils.load_data import load_adata, display_adata

# To either load data from .h5ad directly or convert raw data to .h5ad format
load_adata_directly = True

# Keys to specify coordinate indexes in the anndata Object
coord_keys = ('xcoord', 'ycoord', 'coord_xy')

raw_y, raw_x, adata = load_adata(file_path,
                                     load_adata_directly, 
                                     adata_filename, 
                                     gcm_filename, 
                                     locations_filename,
                                     coord_keys)
```

Example 5 (python):
```python
display_adata
```

Example 6 (python):
```python
display_adata(adata)
```

Example 7 (python):
```python
sc.pp.calculate_qc_metrics
```

Example 8 (python):
```python
adata.var_names_make_unique()
adata.var["mt"] = adata.var_names.str.startswith("MT-")

# Calulates QC metrics and put them in place to the adata object
sc.pp.calculate_qc_metrics(adata, 
                           qc_vars=["mt"], 
                           log1p=True, 
                           inplace=True)
```

Example 9 (python):
```python
display(adata.obs, adata.var)
```

Example 10 (unknown):
```unknown
total_counts
```

Example 11 (unknown):
```unknown
total_counts
```

Example 12 (unknown):
```unknown
total_counts_cuttoff
```

Example 13 (unknown):
```unknown
n_genes_high_cutoff
```

Example 14 (python):
```python
from banksy_utils.plot_utils import plot_qc_hist, plot_cell_positions

# bin options for fomratting histograms
# Here, we set 'auto' for 1st figure, 80 bins for 2nd figure. and so on
hist_bin_options = ['auto', 80, 80, 100]

plot_qc_hist(adata, 
         total_counts_cutoff = 300, # for visualization
         n_genes_high_cutoff = 1000, # for visualization
         n_genes_low_cutoff = 0, # for visualization
         bin_options = hist_bin_options)
```

Example 15 (python):
```python
from banksy_utils.filter_utils import filter_cells

# Filter cells with each respective filters
adata = filter_cells(adata, 
             min_count=40, 
             max_count=1000, 
             MT_filter=20, 
             gene_filter=10)
```

Example 16 (python):
```python
display_adata(adata)
```

Example 17 (python):
```python
hist_bin_options = ['auto', 100, 60, 100]

plot_qc_hist(adata,
        total_counts_cutoff=2000,
        n_genes_high_cutoff=2000, 
        n_genes_low_cutoff= 0,
        bin_options = hist_bin_options)
```

Example 18 (unknown):
```unknown
slideseq_v2
```

Example 19 (python):
```python
# Visualize cell positions in puck
plot_cell_positions(adata,
            raw_x,
            raw_y,
            coord_keys=coord_keys,
            fig_size = (6,6))
```

Example 20 (unknown):
```unknown
normalize_total
```

Example 21 (python):
```python
from banksy_utils.filter_utils import normalize_total, filter_hvg, print_max_min

# Normalizes the anndata dataset
adata = normalize_total(adata)
```

Example 22 (unknown):
```unknown
"seurat_v3"
```

Example 23 (python):
```python
adata_allgenes
```

Example 24 (python):
```python
adata, adata_allgenes = filter_hvg(adata,
            n_top_genes = 2000,
            flavor="seurat")
```

Example 25 (python):
```python
display_adata(adata)
```

Example 26 (unknown):
```unknown
num_neighbours
```

Example 27 (unknown):
```unknown
gaussian decay
```

Example 28 (python):
```python
from banksy.main import median_dist_to_nearest_neighbour

# set params
# ==========
plot_graph_weights = True
k_geom = 15 # only for fixed type
max_m = 1 # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian" # can also be "reciprocal", "uniform" or "ranked"

# Find median distance to closest neighbours, the median distance will be `sigma`
nbrs = median_dist_to_nearest_neighbour(adata, key = coord_keys[2])
```

Example 29 (unknown):
```unknown
plot_edge_histograms
```

Example 30 (unknown):
```unknown
plot_weights
```

Example 31 (unknown):
```unknown
plot_theta_graph
```

Example 32 (unknown):
```unknown
plt_edge_hist = True
```

Example 33 (unknown):
```unknown
plt_weights = True
```

Example 34 (unknown):
```unknown
plt_agf_angles = False
```

Example 35 (unknown):
```unknown
plot_theta = True
```

Example 36 (python):
```python
from banksy.initialize_banksy import initialize_banksy

banksy_dict = initialize_banksy(
    adata,
    coord_keys,
    k_geom,
    nbr_weight_decay=nbr_weight_decay,
    max_m=max_m,
    plt_edge_hist=True,
    plt_nbr_weights=True,
    plt_agf_angles=False, # takes long time to plot
    plt_theta=True,
)
```

Example 37 (unknown):
```unknown
horizontal_concat(cell_mat, nbr_mat, agf_mat)
```

Example 38 (unknown):
```unknown
banksy_dict
```

Example 39 (python):
```python
from banksy.embed_banksy import generate_banksy_matrix

# The following are the main hyperparameters for BANKSY
resolutions = [0.7] # clustering resolution for UMAP
pca_dims = [20] # Dimensionality in which PCA reduces to
lambda_list = [0.2] # list of lambda parameters

banksy_dict, banksy_matrix = generate_banksy_matrix(adata, banksy_dict, lambda_list, max_m)
```

Example 40 (unknown):
```unknown
banksy_dict
```

Example 41 (python):
```python
from banksy.main import concatenate_all

banksy_dict["nonspatial"] = {
    # Here we simply append the nonspatial matrix (adata.X) to obtain the nonspatial clustering results
    0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }
}

print(banksy_dict['nonspatial'][0.0]['adata'])
```

Example 42 (unknown):
```unknown
scikit-learn
```

Example 43 (python):
```python
from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims = pca_dims,
         add_umap = True,
         plt_remaining_var = False,
         )
```

Example 44 (unknown):
```unknown
!pip install leidenalg
```

Example 45 (python):
```python
from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = seed,
    match_labels = True,
)
```

Example 46 (python):
```python
from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map
weights_graph =  banksy_dict['scaled_gaussian']['weights'][0]

plot_results(
    results_df,
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'tmp_png'),
    save_fig = True, # save the spatial map of all clusters
    save_seperate_fig = True, # save the figure of all clusters plotted seperately
)
```

Example 47 (python):
```python
from banksy_utils.cluster_utils import pad_clusters, create_spatial_nonspatial_adata,  refine_cell_types

# Here we manually assign clusters to their identity using a dictionary (Based on cell location shown in manual script) 
cluster2annotation_spatial = {
    "0" : "Granular Layer",
    "2" : "Purkinje/Bergmann",
    "3" : "Molecular layer interneurons",
    "5" : "Oligodendrocyte/Polydendrocyte",
}

pad_clusters(cluster2annotation_spatial, list(range(max_num_labels)))
```

Example 48 (python):
```python
cluster2annotation_nonspatial = {
    "0" : "Granular Layer",
    "2" : "Purkinje/Bergmann",
    "3" : "Molecular layer interneurons",
    "5" : "Oligodendrocyte/Polydendrocyte",
}

print(cluster2annotation_spatial,"\n", cluster2annotation_nonspatial)

# save annotations in two different anndata objects (adata_spatial and adata_nonspatial)

adata_spatial, adata_nonspatial = create_spatial_nonspatial_adata(results_df,
                                    pca_dims,
                                    lambda_list, 
                                    resolutions,
                                    cluster2annotation_spatial,
                                    cluster2annotation_nonspatial)
```

Example 49 (python):
```python
from banksy_utils.plot_utils import plot_DE_genes, plot_DE_genes_refined, plot_connection_grid, plot_clusters

cluster2annotation_refine = {
    "RBC" : "other",
}

adata_spatial_filtered, adata_nonspatial_filtered = refine_cell_types(adata_spatial, 
                                                                      adata_nonspatial,
                                                                      cluster2annotation_refine
                                                                      )
```

Example 50 (python):
```python
adata_self = plot_DE_genes_refined(adata_spatial_filtered, plot_heatmap = False, save_fig = False)
```

Example 51 (python):
```python
cell_types = ["Molecular layer interneurons", 
              "Purkinje/Bergmann", 
              "Granular Layer",
              "Oligodendrocyte/Polydendrocyte",]

plot_connection_grid(
    banksy_dict["scaled_gaussian"]["weights"][0].copy(),
    adata_nonspatial,
    adata_spatial,
    cell_types= cell_types,
    save_fig=False
)
```

Example 52 (python):
```python
# choose colours for each cluster
colors_dict = {
    "Granular Layer": "tab:blue",
    "Molecular layer interneurons": "tab:orange",
    "Purkinje/Bergmann": "tab:red",
    "Oligodendrocyte/Polydendrocyte": "tab:green",
}

plot_clusters(
    adata_spatial,
    adata_nonspatial,
    colors_dict,
)
```

Example 53 (python):
```python
# display(adata_allgenes)
print_max_min(adata_allgenes)

# z-score the unfiltered gene-cell matrix
# ---------------------------------------
sc.pp.scale(adata_allgenes)
# display(adata_allgenes)
print_max_min(adata_allgenes)
```

Example 54 (python):
```python
# Metagene Dataframe
from banksy_utils.cluster_utils import create_metagene_df

metagene_df = create_metagene_df(adata_allgenes, coord_keys)
metagene_df.head()
```

Example 55 (python):
```python
from banksy_utils.plot_utils import plot_markergene_sets

# load weights and locations (need to load locations because filtered seperately)
rctd_coord_filename = "slideseqv1_mc_coords_filtered.csv"
rctd_weights_filename = "slideseqv1_mc_RCTDweights.txt"
rctd_coord = pd.read_csv(os.path.join(file_path, rctd_coord_filename), index_col=0)
rctd_weights = mmread(os.path.join(file_path, rctd_weights_filename)).todense()

plot_markergene_sets(metagene_df,
                     rctd_coord,
                     rctd_weights,
                     coord_keys,
                     save_fig=False)
```

Example 56 (python):
```python
from banksy_utils.plot_utils import plot_weights_comparsion

# We use the layers args to indicate which layers to plot
# Here the layers are [nonspatial, spatial, RCTD, marker-genes]
layers1 = [
    [("Granular Layer", "Granular Layer"), 
     ("Granular Layer", "Granular Layer"),
     ("GranularNeuron_Gabra6",), 
     ("GranularNeuron_Gabra6",)
    ],
]

plot_weights_comparsion(
    adata_spatial,
    adata_nonspatial,
    adata_allgenes,
    layers1,
    colors_dict,
    rctd_coord=rctd_coord,
    rctd_weights=rctd_weights,
    save_fig=False,
    file_path=file_path,
    save_png_name="subplots_layers_sseqcerebellum_v1.png"
)
```

Example 57 (python):
```python
layers2 = [
    [("Purkinje/Bergmann",), 
     ("Purkinje/Bergmann",), 
     ("PurkinjeNeuron_Pcp2",),
     ("PurkinjeNeuron_Pcp2",),
    ],
    [("Molecular layer interneurons",),
     ("Molecular layer interneurons",), 
     ("Interneurons_Pvalb",),
     ("Interneurons_Pvalb",)
    ],
    [("Oligodendrocyte/Polydendrocyte"),
     ("Oligodendrocyte/Polydendrocyte"), 
     ("Oligodendrocyte_Polydendrocyte_Tfr_Tnr",),
     ("Oligodendrocyte_Polydendrocyte_Tfr_Tnr",)
    ],
]

plot_weights_comparsion(
    adata_spatial,
    adata_nonspatial,
    adata_allgenes,
    layers2,
    colors_dict,
    rctd_coord=rctd_coord,
    rctd_weights=rctd_weights,
    save_fig=False,
    file_path=file_path,
    save_png_name="subplots_layers_sseqcerebellum_v1.png"
)
```

---

## slideseqv2_analysis

**URL:** http://127.0.0.1:9001/banksy_merged/references/notebooks_html/slideseqv2_analysis.html

**Contents:**
- Load Slide-seq Dataset¶
  - Loading anndata file or converting raw files to anndata format (h5ad)¶
  - Display Anndata Object¶
  - Preprocess AnnData Object¶
  - Display the preprocessed adata with added qc_metrics¶
- Visualize the histogram plot of total_counts and n_genes¶
- Do an initial filter of cells by their cell counts, MT count and gene counts¶
  - Plot the Histograms of the filtered dataset¶
  - Visualize the position of cells using a scatter plot¶
- Normalize & Filter highly variable genes (HVG)¶
  - Normalize data matrix using normalize_total¶
  - Filter by Highly Variable Genes (HVG) using a specified threshold¶
  - Check genes and cells annotations¶
- Generate spatial weights graph¶
    - In BANKSY, we imagine edges / connections in the graph to represent neighbour relationships between cells¶
  - Construction of the spatial $k_{geom}$ Nearest-Neighbour graph¶
  - Generate spatial weights from distance¶
    - Optional Visualization of Weights and edge graphs¶
- Generate BANKSY matrix¶
  - Append Non-spatial results to the banksy_dict for comparsion¶
- Reduce dimensions of each data matrix¶
  - Cluster cells using a partition algorithm¶
- Plot results¶
  - Visualize the clustering results from BANKSY, including the clusters from the Umap embbedings¶

Allocate path to folder and the file name of the designated AnnaData Object (in .h5ad format)

If the specified anndata file is present in the directory, the annadata file .h5ad in the file path can be read directly by setting the load_adata_directly to True Otherwise, load_data can convert the raw data of GCM and locations in .csv format to .h5ad directly if Annadata file is not present

Use display_adata to show summary of anndata object

We then preprocess the raw adata file with preprocess_data, which calculates the QC metrics using scanpy's built-in function sc.pp.calculate_qc_metrics and adding them in-place in the anndata object

Now the anndata contains qc_metric under its variables (adata.var)

We can visualize the unfiltered and filtered histograms for total_counts and n_genes variables in the adata object

The filtered histograms are plotted after filtering by the upper threshold of total counts total_counts_cuttoff, the upper threshold of n_genes n_genes_high_cutoff, and the lower threshold of n_genes

We can then first filter cells by their counts, MT and gene filters.

Show summary of adata after filtering by cell counts

For slideseq_v2, we customize the plot with a puck_center

We use the raw count data (flavor = "seurat_v3") or log-transformed data (flavor = "seurat"). Here, we recommend using the default seurat flavor from Scanpy.

Here we keep the original AnnData object (adata_allgenes) for the analysis of the results produced by BANKSY if nessecary. However, we will mostly be running banksy with the filtered AnnData object (adata)

Display attribute of the filtered data after filtering steps and HVG analysis

In doing so, the banksy algorithm requires the following specifications in the main BANKSY algorithm:

The number of spatial neighbours num_neighbours, this is also known as the $k_{geom}$ parameter in the manuscript.

Assigning weights (dependent on inter-cell spatial distances) to edges in the connected spatial graph. By default, we use the gaussian decay option, where weights decay as a function of distnace to the index cell with $\sigma$ = sigma. As default, we set $\sigma$ to be the median distance between cells, and do not prescribe any cutoff-radius p_outside (no cutoff is conducted).

The Azumithal Gabor Filter parameter max_m which indicates whether to use the AGF (max_m = 1) or just the mean expression (max_m = 0). By default, we set max_m = 1.

We represent connections between cells and its neighbours in a graph $G = \{N,E,W\}$, comprising of a set of nodes $n \in N$. edges representing connectivity between cells $e \in E$, the edges are be weighted $w \in W$ as a function of the spatial distance between cells.

Weight of edges can be represented by uniform distance (i.e., a closer neighbour will have a higher weight), or using reciprocal ($\frac{1}{r})$. As mentioned above, BANKSY by default applies a gaussian envelope function to map the distance (between nodes) to the weights the connection of cell-to-neighbor

Here, we generate the spatial weights using the gaussian decay function from the median distance to the k-th nearest neighbours as specified earlier.

The utility functions plot_edge_histograms, plot_weights, plot_theta_graph can be used to visualize the characteristics of the edges, weights and theta (from the AGF) respectively.

(1) Visualize the edge histogram to show the histogram of distances between cells and the weights between cells by setting plt_edge_hist = True

(2) Visualize weights by plotting the connections. Line thickness is proportional to edge weight (normalized by highest weight across all edges) by setting plt_weights = True

(3) Visualize weights with Azimuthal angles. Visualizing the azimuthal angles computed by the AGF by colour, the azimuthal connectivities are annotated in red. Warning: this plot many take a few minutes to compute for large datasets. plt_agf_angles = False

(4) Visualize angles around random cell. Plot points around a random index cell, annotated with angles from the index cell. plot_theta = True

To generate the BANKSY matrix, we proceed with the following:

Here, we save all the results in the dictionary (banksy_dict), which contains the results from the subsequent operations for BANKSY.

We utilize two common methods for dimensionality reduction:

For the purpose of this dataset, we conduct cluster cells using the leiden algorithm (use !pip install leidenalg if package missing) partition methods. Other clustering algorithms include louvain (another resolution based clustering algorithm), or mclust (a clustering based on gaussian mixture model).

Note that by default, we recommend resolution-based clustering (i.e., leiden or louvain) if no prior information on the number of clusters known. However, if the number of clusters is known a priori, the user can use mclust (gaussian-mixture model) by specifying the number of clusters beforehand.

**Examples:**

Example 1 (python):
```python
import os, re
import numpy as np
import pandas as pd
from IPython.display import display
import warnings
warnings.filterwarnings("ignore") 

import scipy.sparse as sparse
from scipy.io import mmread
from scipy.stats import pearsonr, pointbiserialr

import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.lines import Line2D

import seaborn as sns
import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1 # errors (0), warnings (1), info (2), hints (3)
plt.rcParams["font.family"] = "Arial"
sns.set_style("white")

import random
# Note that BANKSY itself is deterministic, here the seeds affect the umap clusters and leiden partition
seed = 1234
np.random.seed(seed)
random.seed(seed)
```

Example 2 (python):
```python
# Define File paths
file_path = os.path.join("data", "slide_seq", "v2")
gcm_filename = "Cerebellum_MappedDGEForR.csv"

# (Optional) Arguments for load_data only if annadata is not present
locations_filename = "slideseqv2_mc_coords_filtered.csv"
adata_filename = "slideseqv2_cerebellum_adataraw.h5ad"
```

Example 3 (python):
```python
load_adata_directly
```

Example 4 (python):
```python
from banksy_utils.load_data import load_adata, display_adata

# To either load data from .h5ad directly or convert raw data to .h5ad format
load_adata_directly = True

# Keys to specify coordinate indexes in the anndata Object
coord_keys = ('xcoord', 'ycoord', 'coord_xy')

raw_y, raw_x, adata = load_adata(file_path,
                                     load_adata_directly, 
                                     adata_filename, 
                                     gcm_filename, 
                                     locations_filename,
                                     coord_keys)
```

Example 5 (python):
```python
display_adata
```

Example 6 (python):
```python
display_adata(adata)
```

Example 7 (unknown):
```unknown
preprocess_data
```

Example 8 (python):
```python
sc.pp.calculate_qc_metrics
```

Example 9 (python):
```python
adata.var_names_make_unique()
adata.var["mt"] = adata.var_names.str.startswith("MT-")

# Calulates QC metrics and put them in place to the adata object
sc.pp.calculate_qc_metrics(adata, 
                           qc_vars=["mt"], 
                           log1p=True, 
                           inplace=True)
```

Example 10 (python):
```python
display(adata.obs, adata.var)
```

Example 11 (unknown):
```unknown
total_counts
```

Example 12 (unknown):
```unknown
total_counts
```

Example 13 (unknown):
```unknown
total_counts_cuttoff
```

Example 14 (unknown):
```unknown
n_genes_high_cutoff
```

Example 15 (python):
```python
from banksy_utils.plot_utils import plot_qc_hist, plot_cell_positions

# bin options for fomratting histograms
# Here, we set 'auto' for 1st figure, 80 bins for 2nd figure. and so on
hist_bin_options = ['auto', 80, 80, 100]

plot_qc_hist(adata, 
         total_counts_cutoff=150, 
         n_genes_high_cutoff=2500, 
         n_genes_low_cutoff=800,
         bin_options = hist_bin_options)
```

Example 16 (python):
```python
from banksy_utils.filter_utils import filter_cells

# Filter cells with each respective filters
adata = filter_cells(adata, 
             min_count=50, 
             max_count=2500, 
             MT_filter=20, 
             gene_filter=10)
```

Example 17 (python):
```python
display_adata(adata)
```

Example 18 (python):
```python
hist_bin_options = ['auto', 100, 60, 100]

plot_qc_hist(adata,
        total_counts_cutoff=2000,
        n_genes_high_cutoff=2000, 
        n_genes_low_cutoff= 0,
        bin_options = hist_bin_options)
```

Example 19 (python):
```python
# Filter out beads outside the puck
puck_center = (3330,3180) # (x,y)
puck_radius = 2550
puck_mask = np.sqrt((adata.obs["ycoord"] - puck_center[1])**2 + (adata.obs["xcoord"] - puck_center[0])**2) < puck_radius
adata = adata[puck_mask,:]

# Visualize cell positions in puck
plot_cell_positions(adata,
            raw_x,
            raw_y,
            coord_keys=coord_keys,
            fig_size = (6,6),
            add_circle=True,
            puck_center=puck_center,
            puck_radius=puck_radius)
```

Example 20 (unknown):
```unknown
normalize_total
```

Example 21 (python):
```python
from banksy_utils.filter_utils import normalize_total, filter_hvg, print_max_min

import anndata
# Normalizes the anndata dataset
adata = normalize_total(adata)
```

Example 22 (unknown):
```unknown
"seurat_v3"
```

Example 23 (python):
```python
adata_allgenes
```

Example 24 (python):
```python
adata, adata_allgenes = filter_hvg(
    adata,
    n_top_genes=2000,
    flavor="seurat"
)
```

Example 25 (python):
```python
display_adata(adata)
```

Example 26 (unknown):
```unknown
num_neighbours
```

Example 27 (unknown):
```unknown
gaussian decay
```

Example 28 (python):
```python
from banksy.main import median_dist_to_nearest_neighbour

# set params
# ==========
plot_graph_weights = True
k_geom = 15 # number of spatial neighbours
max_m = 1 # use both mean and AFT
nbr_weight_decay = "scaled_gaussian" # can also choose "reciprocal", "uniform" or "ranked"

# Find median distance to closest neighbours
nbrs = median_dist_to_nearest_neighbour(adata, key = coord_keys[2])
```

Example 29 (unknown):
```unknown
plot_edge_histograms
```

Example 30 (unknown):
```unknown
plot_weights
```

Example 31 (unknown):
```unknown
plot_theta_graph
```

Example 32 (unknown):
```unknown
plt_edge_hist = True
```

Example 33 (unknown):
```unknown
plt_weights = True
```

Example 34 (unknown):
```unknown
plt_agf_angles = False
```

Example 35 (unknown):
```unknown
plot_theta = True
```

Example 36 (python):
```python
from banksy.initialize_banksy import initialize_banksy

banksy_dict = initialize_banksy(
    adata,
    coord_keys,
    k_geom,
    nbr_weight_decay=nbr_weight_decay,
    max_m=max_m,
    plt_edge_hist=True,
    plt_nbr_weights=True,
    plt_agf_angles=False, # takes long time to plot
    plt_theta=True,
)
```

Example 37 (unknown):
```unknown
horizontal_concat(cell_mat, nbr_mat, agf_mat)
```

Example 38 (unknown):
```unknown
banksy_dict
```

Example 39 (python):
```python
from banksy.embed_banksy import generate_banksy_matrix

# The following are the main hyperparameters for BANKSY
# -----------------------------------------------------
resolutions = [0.7]  # clustering resolution for UMAP
pca_dims = [20]  # Dimensionality in which PCA reduces to
lambda_list = [0.2]  # list of lambda parameters

banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)
```

Example 40 (unknown):
```unknown
banksy_dict
```

Example 41 (python):
```python
from banksy.main import concatenate_all

banksy_dict["nonspatial"] = {
    # Here we simply append the nonspatial matrix (adata.X) to obtain the nonspatial clustering results
    0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }
}

print(banksy_dict['nonspatial'][0.0]['adata'])
```

Example 42 (unknown):
```unknown
scikit-learn
```

Example 43 (python):
```python
from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims = pca_dims,
         add_umap = True,
         plt_remaining_var = False,
         )
```

Example 44 (unknown):
```unknown
!pip install leidenalg
```

Example 45 (python):
```python
from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50, # k_expr: number of neighbours in expression (BANKSY embedding or non-spatial) space
    num_iterations = -1, # run to convergenece
    partition_seed = seed,
    match_labels = True,
)
```

Example 46 (python):
```python
from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map
weights_graph =  banksy_dict['scaled_gaussian']['weights'][0]

plot_results(
    results_df,
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'tmp_png'),
    save_fig = True
)
```

---

## starmap_analysis

**URL:** http://127.0.0.1:9001/banksy_merged/references/notebooks_html/starmap_analysis.html

**Contents:**
- Input-Ouput (IO) Options¶
- Initial Round of filtering by cell-count and gene counts (Skipped)¶
  - Load Manual annotations from datafile¶
- Specifying parameters for BANKSY¶
- Initialize Banksy Object¶
- Run BANKSY using defined parameters¶
- Modify banksy parameters¶
- Refined parameters¶

Note that: For STARmap, we skip this step as the data matrix loaded has already been preprocessed using the ipython script provided by the authors

**Examples:**

Example 1 (python):
```python
import warnings
warnings.filterwarnings("ignore") 
import os, time
import pandas as pd
import numpy as np
import random
import scipy.sparse as sparse
from scipy.sparse import csr_matrix, issparse

from banksy.initialize_banksy import initialize_banksy
from banksy.run_banksy import run_banksy_multiparam
from banksy_utils.color_lists import spagcn_color

start = time.perf_counter_ns()
random_seed = 1234
cluster_algorithm = 'leiden'
np.random.seed(random_seed)
random.seed(random_seed)
```

Example 2 (python):
```python
from banksy_utils.load_data import load_adata

'''Main tunable variation in running the BANKSY algorithm'''

'''Input File'''
file_path = os.path.join("data", "starmap")
adata_filename = "starmap_BY3_1k.h5ad"

gcm_filename = ""
locations_filename = ""

load_adata_directly = True

'''Saving output figures'''
save_fig = False

output_folder = os.path.join(os.getcwd(), 'data', 'starmap', 'tmp_png', f'{cluster_algorithm}', f'seed{random_seed}')

# Colour map
c_map = 'tab20'

coord_keys = ('x', 'y', 'spatial')
num_clusters = 7
sample = 'starmap'

raw_y, raw_x, adata = load_adata(file_path,
                                 load_adata_directly,
                                 adata_filename,
                                 gcm_filename,
                                 locations_filename,
                                 coord_keys)

adata.var_names_make_unique()
```

Example 3 (python):
```python
'''Load manual annotations'''
adata = adata[adata.obs["cluster_name"].notnull()]

annotations =  pd.read_csv(os.path.join(file_path, "Starmap_BY3_1k_meta_annotated_18oct22.csv"))

manual_labels =  "smoothed_manual" # Ground truth annotations in pd.DataFrame
annotation_key = 'manual_annotations' # Key to access annotations in adata.obs[annotation_keys]

print(annotations.loc[:,manual_labels ])
adata.obs[annotation_key] = annotations.loc[:,manual_labels ].values
adata.obs[annotation_key] = adata.obs[annotation_key].astype('category')
print(adata.obs[annotation_key])

# Add spatial coordinates to '.obsm' attribute
adata.obsm[coord_keys[2]] = pd.concat([adata.obs[coord_keys[0]], adata.obs[coord_keys[1]]], axis=1).to_numpy()
```

Example 4 (unknown):
```unknown
resolutions = [0.8] # clustering resolution for Leiden clustering

pca_dims = [20] # number of dimensions to keep after PCA

lambda_list = [.8] # lambda

k_geom = 15 #spatial neighbours

max_m = 1 # use AGF

nbr_weight_decay = "scaled_gaussian" # can also be "reciprocal", "uniform" or "ranked"
```

Example 5 (python):
```python
banksy_dict = initialize_banksy(
    adata,
    coord_keys,
    k_geom,
    nbr_weight_decay=nbr_weight_decay,
    max_m=max_m,
    plt_edge_hist=True,
    plt_nbr_weights=True,
    plt_agf_angles=False,
    plt_theta=False,
)
```

Example 6 (python):
```python
results_df = run_banksy_multiparam(
    adata,
    banksy_dict,
    lambda_list,
    resolutions,
    color_list = spagcn_color,
    max_m = max_m,
    filepath = output_folder,
    key = coord_keys,
    pca_dims = pca_dims,
    annotation_key = annotation_key,
    max_labels = num_clusters,
    cluster_algorithm = cluster_algorithm,
    match_labels = False,
    savefig = False,
    add_nonspatial = False,
    variance_balance = False,
)
```

Example 7 (python):
```python
from banksy_utils.refine_clusters import refine_clusters

results_df = refine_clusters(adata,
                             results_df,
                             coord_keys=coord_keys,
                             color_list=spagcn_color,
                             savefig=True,
                             output_folder=output_folder,
                             refine_method='once',
                             annotation_key=annotation_key,
                             num_neigh=6)

run_time = (time.perf_counter_ns() - start) * 1e-9
print(f"BANKSY runtime = {round(run_time / 60, 3)} mins")
results_df.to_csv(os.path.join(output_folder, 'results.csv'))
```

Example 8 (unknown):
```unknown
resolutions = [.9] # clustering resolution for Leiden clustering

pca_dims = [20] # number of dimensions to keep after PCA

lambda_list = [.8] # lambda

k_geom = 8 #spatial neighbours

max_m = 1 # use AGF

nbr_weight_decay = "scaled_gaussian" # can also be "reciprocal", "uniform" or "ranked"
```

Example 9 (python):
```python
banksy_dict_modi = initialize_banksy(
    adata,
    coord_keys,
    k_geom,
    nbr_weight_decay=nbr_weight_decay,
    max_m=max_m,
    plt_edge_hist=True,
    plt_nbr_weights=True,
    plt_agf_angles=False,
    plt_theta=False,
)
```

Example 10 (python):
```python
results_df_modi = run_banksy_multiparam(
    adata,
    banksy_dict_modi,
    lambda_list,
    resolutions,
    color_list = spagcn_color,
    max_m = max_m,
    filepath = output_folder,
    key = coord_keys,
    pca_dims = pca_dims,
    annotation_key = annotation_key,
    max_labels = num_clusters,
    cluster_algorithm = cluster_algorithm,
    match_labels = False,
    savefig = False,
    add_nonspatial = False,
    variance_balance = False,
)
```

Example 11 (unknown):
```unknown
results_df_modi
```

Example 12 (python):
```python
results_df_modi = refine_clusters(adata,
                             results_df_modi,
                             coord_keys=coord_keys,
                             color_list=spagcn_color,
                             savefig=True,
                             output_folder=output_folder,
                             refine_method='once',
                             annotation_key=annotation_key,
                             num_neigh=6)

run_time = (time.perf_counter_ns() - start) * 1e-9
print(f"BANKSY runtime = {round(run_time / 60, 3)} mins")
results_df.to_csv(os.path.join(output_folder, 'results.csv'))
```

---

## DLPFC_concatenate_multisample

**URL:** http://127.0.0.1:9001/banksy_merged/references/notebooks_html/DLPFC_concatenate_multisample.html

**Contents:**
- Preprocess data¶
  - read r derived hvgs¶
- Running BANKSY¶
  - Simple concatenation of different samples¶
  - Run PCA and UMAP¶
  - Run BANKSY clustering¶
  - Compute ARI to given labels¶
  - Identify banksy output matching target num_labels¶
    - Plot banksy results¶
- Refine label clusters¶

Finally we run BANKSY using the following (default) parameters for cell-typing:

From, the BANKSY embeddings, we then

**Examples:**

Example 1 (python):
```python
import platform
platform.python_version()
```

Example 2 (python):
```python
import os,csv,re
import pandas as pd
import numpy as np

import math
from scipy.sparse import issparse
import random 
import warnings
warnings.filterwarnings("ignore")

import matplotlib.colors as clr
import matplotlib.pyplot as plt

import scanpy as sc

# opencv for reading in images only
import cv2

import time
```

Example 3 (python):
```python
seeds = [0]
random.seed(seeds[0])
np.random.seed(seeds[0])
```

Example 4 (python):
```python
print(f" numpy: {np.__version__}, pandas: {pd.__version__} scanpy: {sc.__version__}")
print(f"cv2: {cv2.__version__}")

def print_adata_minmax(adata):
    print(f"minimum value: {np.amax(adata.X):0.3f}, maximum value: {np.amin(adata.X):0.3f}\n")
```

Example 5 (python):
```python
from scanpy import read_10x_h5

samples = [
    "151673","151674","151675","151676",
]

num_clusters_list = [7,7,7,7] # target cluster number
```

Example 6 (python):
```python
from sklearn.metrics.cluster import adjusted_rand_score

def calc_ari(adata, manual:str, predicted:str):
    return adjusted_rand_score(
        adata.obs[manual].cat.codes, 
        adata.obs[predicted].cat.codes
    )
```

Example 7 (unknown):
```unknown
#Set colors used
plot_color = [
    "#F56867",
    "#FEB915",
    "#C798EE",
    "#59BE86",
    "#7495D3",
    "#D1D1D1",
    "#6D1A9C",
    "#15821E",
    "#3A84E6",
    "#997273",
    "#787878",
    "#DB4C6C",
    "#9E7A7A",
    "#554236",
    "#AF5F3C",
    "#93796C",
    "#F9BD3F",
    "#DAB370",
    "#877F6C",
    "#268785"
]
```

Example 8 (python):
```python
from banksy_utils import filter_utils


def normalization_and_hvg_cal (sample):
    
    print('######## Analysing ' + sample + '########')

    ### data loading ###
    data_path = os.path.join("data","DLPFC", sample)
    expr_path = os.path.join(data_path, f"{sample}_raw_feature_bc_matrix.h5")
    spatial_path = os.path.join(data_path, f"tissue_positions_list.txt")
    manual_path = os.path.join("data","DLPFC","barcode_level_layer_map.tsv")

    # load data
    adata = read_10x_h5(expr_path)
    spatial = pd.read_csv(spatial_path, sep=",", header=None,
                          na_filter=False, index_col=0)

    # load manual annotations
    manual = pd.read_csv(manual_path, sep="\t", header=None,
                         names=["sample_no", "layer"],
                         na_filter=False, index_col=0)
    manual = manual.loc[manual["sample_no"] == int(sample), :]

    adata.var_names_make_unique(join = ".")

    # include coordinates information
    adata.obs["x1"] = spatial[1]
    adata.obs["x_array"] = spatial[2]
    adata.obs["y_array"] = spatial[3]
    adata.obs["x_pixel"] = spatial[4]
    adata.obs["y_pixel"] = spatial[5]

    # include manual annotation
    adata.obs["manual_annotations"] = manual["layer"]
    adata.obs["manual_annotations"].fillna(value="other", inplace=True)

    adata.obs["manual_annotations"] = adata.obs["manual_annotations"].astype("category")

    # Select captured samples
    adata.var_names = [i.upper() for i in list(adata.var_names)]
    adata.var["genename"] = adata.var.index.astype("str")

    ### Data PRocessing ###
    
    # remove unannotated spots
    adata = adata[adata.obs["manual_annotations"] != "other", :]
    
    # Normalize data
    adata = filter_utils.normalize_total(adata, target_sum=5000)

    return adata
```

Example 9 (python):
```python
r_hvg = pd.read_csv(os.path.join("data","DLPFC", "simple_concat", "output_hvg_median_library.csv")) #HVGs Union of all 4 samples 
r_hvg[r_hvg.columns[0]] = r_hvg[r_hvg.columns[0]].str.upper()
r_hvg = r_hvg.astype(str)
```

Example 10 (python):
```python
# Load sample
adata_list = {} # store multiple samples in dictionary

for n, sample in enumerate(samples):
    adata_list[sample] = normalization_and_hvg_cal(sample)
    # subset adata object to union of all r derived hvgs
    adata_list[sample] = adata_list[sample][:, r_hvg['hvgs']]
```

Example 11 (unknown):
```unknown
cell-typing
```

Example 12 (python):
```python
## banksy parameters ##
from banksy.initialize_banksy import initialize_banksy
banksy_dict = {}
coord_keys = ('x_pixel', 'y_pixel', 'coord_xy')
nbr_weight_decay = 'scaled_gaussian'
k_geom = 6
x_coord, y_coord, xy_coord = coord_keys[0], coord_keys[1], coord_keys[2]


from banksy.main import concatenate_all
from banksy.embed_banksy import generate_banksy_matrix
resolutions = [0.60] # clustering resolution for UMAP
pca_dims = [20] # Dimensionality in which PCA reduces to
lambda_list = [0.2] # list of lambda parameters
m = 0
from banksy_utils.umap_pca import pca_umap
from banksy.cluster_methods import run_Leiden_partition
results_df = {}
max_num_labels = {}
from banksy.plot_banksy import plot_results
c_map =  'tab20' # specify color map


### run banksy ###

for sample in samples:
    # Include spatial coordinates information
    raw_y, raw_x = adata_list[sample].obs[y_coord], adata_list[sample].obs[x_coord]
    adata_list[sample].obsm[xy_coord] = np.vstack((adata_list[sample].obs[x_coord].values, adata_list[sample].obs[y_coord].values)).T

    banksy_dict[sample] = initialize_banksy(adata_list[sample],
                                            coord_keys,
                                            k_geom,
                                            nbr_weight_decay=nbr_weight_decay,
                                            max_m=m,
                                            plt_edge_hist= False,
                                            plt_nbr_weights= True,
                                            plt_agf_angles=False,
                                            plt_theta=False
                                            )
    banksy_dict[sample], banksy_matrix = generate_banksy_matrix(adata_list[sample],
                                                                banksy_dict[sample],
                                                                lambda_list,
                                                                max_m=m)
    banksy_dict[sample]["nonspatial"] = {
        # Here we simply append the nonspatial matrix (adata.X) to obtain the nonspatial clustering results
        0.0: {"adata": concatenate_all([adata_list[sample].X], 0, adata=adata_list[sample]), }
    }
    print(banksy_dict[sample]['nonspatial'][0.0]['adata'])
```

Example 13 (python):
```python
import anndata as ad
np.random.seed(seeds[0])

banksy_dict_concat = {}
df_obs = pd.DataFrame()
df_var = pd.DataFrame()

for sample in samples:
        for nbr_wd in banksy_dict[sample]:
            if sample == samples[0]:
                banksy_dict_concat[nbr_wd] ={}
        
            for lambda_param in banksy_dict[sample][nbr_wd]:
            
                if isinstance(lambda_param, str):
                    continue # skip weights matrices

                if sample == samples[0]:
                    banksy_dict_concat[nbr_wd][lambda_param] ={}
                
                # Retrieve anndata object
                # -----------------------
            
                adata_temp = banksy_dict[sample][nbr_wd][lambda_param]["adata"]
                
                #Concatenate by genes 
                adata_temp.obs['sample'] = sample
                adata_temp.obs_names = [f"{cell}{sample}" for cell in adata_temp.obs_names]

                if sample == samples[0]:
                    
                    banksy_dict_concat[nbr_wd][lambda_param]["adata"] = adata_temp
                    
                else:
                    
                    df_obs = pd.concat([banksy_dict_concat[nbr_wd][lambda_param]['adata'].obs, adata_temp.obs]) 
                    
                    banksy_dict_concat[nbr_wd][lambda_param]['adata'] = ad.concat([banksy_dict_concat[nbr_wd][lambda_param]['adata'] , adata_temp], 
                                                                                  label="sample",  join="outer")
                    

                    banksy_dict_concat[nbr_wd][lambda_param]['adata'].obs = df_obs
```

Example 14 (unknown):
```unknown
banksy_dict_concat
```

Example 15 (unknown):
```unknown
pca_umap(banksy_dict_concat,
         pca_dims=pca_dims,
         add_umap=True
        )
```

Example 16 (python):
```python
from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict_concat,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
)
```

Example 17 (python):
```python
ari = []
num_clus = []
sample_series = []
index_series = []

for counter, sample in enumerate(samples):
    for params_name in results_df.index:
        tmp_df = results_df
        tmp_label = tmp_df.loc[params_name, "labels"]
        tmp_adata = tmp_df.loc[params_name, "adata"].copy()

        
        # If label information is not stored in anndata object 
        tmp_adata.obs['labels_' + params_name] = pd.Categorical(tmp_label.dense)
        
        adata_ari_temp = tmp_adata[tmp_adata.obs['sample'] == sample]

        ari.append(calc_ari(adata_ari_temp, "manual_annotations", 'labels_' + params_name))
        num_clus.append(results_df.loc[params_name, "num_labels"])
        sample_series.append(sample)
        index_series.append(params_name)

ari_df = pd.DataFrame(ari)
ari_df['num_labels'] = num_clus
ari_df['sample'] = sample_series
ari_df['df_index'] = index_series
```

Example 18 (python):
```python
for i, sample in enumerate(samples):
    tar_clus = num_clusters_list[i]
    print(ari_df[(ari_df['num_labels']==tar_clus) & (ari_df['sample'] == sample) & (ari_df['df_index'].str.contains('scaled_gaussian_'))])
    print(np.median(ari_df[0][(ari_df['num_labels']==tar_clus) & (ari_df['sample'] == sample) & (ari_df['df_index'].str.contains('scaled_gaussian_'))]))
```

Example 19 (python):
```python
target_params = ['scaled_gaussian_pc20_nc0.20_r0.60']

fig  = plt.figure(figsize=(12, 6) , constrained_layout=True)
grid = fig.add_gridspec(ncols=4, nrows=2)

for counter, sample in enumerate(samples):
    for params_name in target_params:
        tmp_df = results_df
        tmp_label = tmp_df.loc[params_name, "labels"]
        tmp_adata = tmp_df.loc[params_name, "adata"].copy()

        
        # If label information is not stored in anndata object 
        tmp_adata.obs['labels_' + params_name] = pd.Categorical(tmp_label.dense)
        
        adata_ari_temp = tmp_adata[tmp_adata.obs['sample'] == sample]
        print_ari = ari_df[(ari_df['sample'] == sample) & (ari_df['df_index'].str.contains(params_name))][0].values[0]
        
        ## plot spatial location
        ax_locs1 = fig.add_subplot(grid[0, counter])
        weights_graph =  banksy_dict[sample]['scaled_gaussian']['weights'][0]
        scatterplot = ax_locs1.scatter(adata_ari_temp.obs[coord_keys[0]],
                                       adata_ari_temp.obs[coord_keys[1]],
                                       c=adata_ari_temp.obs['labels_' + params_name],
                                       cmap=c_map,
                                       vmin=0, vmax=max_num_labels - 1,
                                       s=3, alpha=1.0)
        ax_locs1.set_aspect('equal', 'datalim')
        ax_locs1.set_title(f'BANKSY {sample} Labels ARI= {print_ari:.5f}', fontsize=8, fontweight="bold", )
        
        # plot refined UMAP
        ax_locs2 = fig.add_subplot(grid[1, counter])
        scatterplot = ax_locs2.scatter(adata_ari_temp.obsm['reduced_pc_20_umap'][:,0],
                                       adata_ari_temp.obsm['reduced_pc_20_umap'][:,1],
                                       c=adata_ari_temp.obs['labels_' + params_name],
                                       cmap=c_map,
                                       s=3, alpha=1.0)
        ax_locs2.set_aspect('equal')
        ax_locs2.set_title(f'BANKSY {sample} ({params_name})', fontsize=6, fontweight="bold", )
```

Example 20 (python):
```python
from banksy_utils.refine_clusters import refine_once

target_params = ['scaled_gaussian_pc20_nc0.20_r0.60']
fig  = plt.figure(figsize=(12, 6) , constrained_layout=True)
grid = fig.add_gridspec(ncols=4, nrows=2)

for counter, sample in enumerate(samples):
    for params_name in target_params:
        tmp_df = results_df
        tmp_label = tmp_df.loc[params_name, "labels"]
        tmp_adata = tmp_df.loc[params_name, "adata"].copy()

        # If label information is not stored in anndata object
        tmp_adata.obs['labels_' + params_name] = pd.Categorical(tmp_label.dense)

        adata_ari_temp = tmp_adata[tmp_adata.obs['sample'] == sample]

        ### refine labeling results
        adata_ari_temp.obsm['coord_xy'] = adata_list[sample].obsm['coord_xy']
        refine_label, refine_ari, total_entropy = refine_once(adata_ari_temp,
                                      raw_labels = adata_ari_temp.obs['labels_' + params_name],
                                      truth_labels = adata_ari_temp.obs['manual_annotations'].values,
                                      coord_keys = coord_keys,
                                      num_neigh = k_geom)

        # plot refined spatial plot
        ax_locs1 = fig.add_subplot(grid[0, counter])
        scatterplot = ax_locs1.scatter(adata_ari_temp.obs[coord_keys[0]],
                                      adata_ari_temp.obs[coord_keys[1]],
                                      c=refine_label,
                                      cmap=c_map,
                                      vmin=0, vmax=max_num_labels - 1,
                                      s=3, alpha=1.0)
        ax_locs1.set_aspect('equal', 'datalim')
        ax_locs1.set_title(f'BANKSY {sample} refined Labels ARI= {refine_ari:.5f}', fontsize=8, fontweight="bold", )
        
        # plot refined UMAP
        ax_locs2 = fig.add_subplot(grid[1, counter])
        scatterplot = ax_locs2.scatter(adata_ari_temp.obsm['reduced_pc_20_umap'][:,0],
                                       adata_ari_temp.obsm['reduced_pc_20_umap'][:,1],
                                       c=refine_label,
                                       cmap=c_map,
                                       s=3, alpha=1.0)
        ax_locs2.set_aspect('equal')
        ax_locs2.set_title(f'BANKSY {sample} ({params_name})', fontsize=6, fontweight="bold", )
```

---

## CODEX_B006_ascending

**URL:** http://127.0.0.1:9001/banksy_merged/references/notebooks_html/CODEX_B006_ascending.html

**Contents:**
  - Analysis for CODEX¶
  - CODEX dataset Analysis¶
    - Access ascending region for patient B006¶
  - Create AnnData object¶
  - Having a feel for the adata object¶
- Running BANKSY¶
  - Initalize the weighted neighbourhood graphs for BANKSY¶
- Create BANKSY Matrix¶
  - Perform Dimensionality Reduction¶
- Run Leiden Parition and plot the results¶
- Perform nonspatial clustering (for comparsion)¶
- Compare similarity between BANKSY clusters and CODEX communities¶
  - Access clustering results from BANKSY in domain segmentation mode using banksy_df.labels[{label_index}]¶
  - Access clustering results from nonspatial clustering in a similar way¶
  - Compare the similarity between clusters from BANKSY vs nonspatial clusters and the annotated communities¶
  - Calculate the similarity between BANKSY labels and annotated communities¶
  - Plot bar chart comparing their similarities¶

This dataset contains samples from all donors. Here, we focus on identifying tissue segments from the transverse segment for donor B008. This can be accessed via meta_df['unique_region'] == B006_Ascending

The dataset can be split into the cell-expression matrix (indexed from columns 1 to 47) and rest of the metadata (indexed from columns 47 onwards) this also including the position of cells under XCorr and YCorr.

Add the position array under adata.obsm['coord_xy']

As a demonstration to identify the communities, we run BANKSY using the following (default) parameters for domain segmentation:

From, the BANKSY embeddings, we then

**Examples:**

Example 1 (python):
```python
# This is the simplified python script that demonstrates how to directly run slide-seq v1 dataset with BANKSY
import os, time, random, gc
import anndata
from anndata import AnnData
import numpy as np
import pandas as pd
import warnings
from banksy_utils.color_lists import spagcn_color
warnings.filterwarnings("ignore")
import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1  # errors (0), warnings (1), info (2), hints (3)

seed = 0
np.random.seed(seed)
random.seed(seed)
start = time.perf_counter_ns()
```

Example 2 (unknown):
```unknown
GSM7423_09_CODEX_HuBMAP_alldata_Dryad_merged.csv
```

Example 3 (unknown):
```unknown
data/CODEX/23_09_CODEX_HuBMAP_alldata_Dryad_merged
```

Example 4 (python):
```python
file_path = os.path.join("data", "CODEX","CODEX_csv_data")
metadata_file = "23_09_CODEX_HuBMAP_alldata_Dryad_merged.csv"
meta_df = pd.read_csv(os.path.join(file_path, metadata_file), index_col=0)
```

Example 5 (unknown):
```unknown
meta_df['unique_region'] == B006_Ascending
```

Example 6 (unknown):
```unknown
# See all unique regions availale for clustering
meta_df['unique_region'].unique()
```

Example 7 (unknown):
```unknown
unique_regions = ["B006_Ascending"]
meta_df = meta_df.loc[meta_df['unique_region'].isin(unique_regions)]
meta_df
```

Example 8 (unknown):
```unknown
cell-expression matrix
```

Example 9 (python):
```python
adata = AnnData(X = np.array(meta_df.iloc[:, :47]), obs = meta_df.iloc[:, 47:])
adata.var_names_make_unique()
# Just to save RAM
del meta_df
gc.collect()
```

Example 10 (python):
```python
adata.obsm['coord_xy']
```

Example 11 (python):
```python
# Stack coordinate array
coord_keys = ('Xcorr', 'Ycorr', 'coord_xy')
adata.obsm[coord_keys[2]] = np.vstack((adata.obs[coord_keys[0]].values,adata.obs[coord_keys[1]].values)).T

# See the adata.obs for this sample
adata.obs
```

Example 12 (python):
```python
import matplotlib.pyplot as plt
plt.rcParams["figure.figsize"] = (10,10)
cmap = plt.get_cmap('tab20')
sc.pl.scatter(adata, x='Xcorr', y='Ycorr', color='Community',  color_map=cmap, title=f"Tissue segments in region {unique_regions}", size = 5)#show = False, size = 5)
plt.show()
```

Example 13 (unknown):
```unknown
domain segmentation
```

Example 14 (python):
```python
from banksy.main import median_dist_to_nearest_neighbour
from banksy.initialize_banksy import initialize_banksy
from banksy.embed_banksy import generate_banksy_matrix
from banksy.main import concatenate_all

k_geom = 15  # only for fixed type
max_m = 1  # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian"  # can also be "reciprocal", "uniform" or "ranked"
resolutions = None  # clustering resolution for leiden algorithm
max_labels = 8 # Number of clusters for tissue segmentation
pca_dims = [20]  # Dimensionality in which PCA reduces to
lambda_list = [0.8]
```

Example 15 (python):
```python
nbrs = median_dist_to_nearest_neighbour(adata, key=coord_keys[2])
banksy_dict = initialize_banksy(adata,
                                coord_keys,
                                k_geom,
                                nbr_weight_decay=nbr_weight_decay,
                                max_m=max_m,
                                plt_edge_hist=False,
                                plt_nbr_weights=True,
                                plt_agf_angles=False,
                                plt_theta=False
                                )
```

Example 16 (python):
```python
banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

# Create output folder path if not done so
output_folder = os.path.join(file_path, 'BANKSY-Results')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)
```

Example 17 (python):
```python
from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims = pca_dims,
         add_umap = True
         )
```

Example 18 (python):
```python
from banksy.cluster_methods import run_Leiden_partition

banksy_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
    max_labels = max_labels,
)

from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map
weights_graph =  banksy_dict['scaled_gaussian']['weights'][1]

plot_results(
    banksy_df,
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'BANKSY-Results'),
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True, # Save Full Plot
    dataset_name = f"CODEX-{unique_regions}",
    save_labels=True
)
banksy_df.to_csv(os.path.join(file_path, f"CODEX-{unique_regions}_BANKSY.csv"))
```

Example 19 (python):
```python
# Add nonspatial clustering
nonspatial_dict = {"nonspatial" : {0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), } } }

pca_umap(nonspatial_dict, pca_dims = pca_dims, add_umap = True )

from banksy.cluster_methods import run_Leiden_partition

nonspatial_df, max_num_labels = run_Leiden_partition(
    nonspatial_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
    max_labels = max_labels,
)

from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map

plot_results(
    nonspatial_df,
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'BANKSY-Results'),
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True, # Save Full Plot
    dataset_name = f"CODEX-{unique_regions}",
    save_labels=True
)
```

Example 20 (python):
```python
from sklearn.metrics import adjusted_rand_score as ari, adjusted_mutual_info_score as ami
from sklearn.metrics import matthews_corrcoef as mcc
# See the visualize the communities that we want to detect
adata.obs['Community']
```

Example 21 (unknown):
```unknown
banksy_df.labels[{label_index}]
```

Example 22 (python):
```python
# We can access the clusters from banksy using the following command
banksy_spatial_clusters = banksy_df.labels[banksy_df.index[0]]
banksy_spatial_clusters.dense
```

Example 23 (python):
```python
# We can access the clusters from banksy using the following command
nonspatial_clusters = nonspatial_df.labels[nonspatial_df.index[0]]
nonspatial_clusters.dense
```

Example 24 (python):
```python
def calculate_metrics(cluster_labels, annotated_labels):
    # A custom function to calcualte all metrics
    ari_score  = ari(cluster_labels, annotated_labels)
    ami_score =   ami(cluster_labels, annotated_labels)

    if isinstance(annotated_labels.dtype, pd.CategoricalDtype):
        print("Converting annotations to required 'int' type for computing MCC")
        annotated_labels = annotated_labels.cat.codes

    mcc_score =  mcc(cluster_labels,annotated_labels )
    return ari_score, ami_score, mcc_score

nonspatial_ari, nonspatial_ami, nonspatial_mcc = calculate_metrics(nonspatial_clusters.dense, adata.obs['Community'])
```

Example 25 (python):
```python
banksy_ari, banksy_ami, banksy_mcc = calculate_metrics(banksy_spatial_clusters.dense, adata.obs['Community'])
```

Example 26 (python):
```python
def bar_plot(metrics, methods):
    ''' Custom function to generate bar chart comparing metrices of labels produced by different methods'''
    fig, ax = plt.subplots(figsize=(8,8),layout='constrained')
    x = np.arange(len(methods))  # the label locations
    width = 0.25  # the width of the bars
    multiplier = 0
    # method is banksy, nonspatial,
    # metric is ari, ami, mcc
    for method, metric  in metrics.items():
        offset = width * multiplier
        print(metric)
        rects = ax.bar(x + offset, metric, width, label=method)
        ax.bar_label(rects, padding=3)
        multiplier += 1

    # Add some text for labels, title and custom x-axis tick labels, etc.
    ax.set_ylabel('Metrices', fontsize=18)
    ax.set_title("Similarity between BANKSY labels and annotated communities", fontsize=20)
    ax.set_xticks(x + width, methods, fontsize=16)
    ax.legend(loc='upper left', fontsize=18)
    fig.show()

### Plot the similarity between BANKSY labels and annotated communities
methods = ('Non-spatial labels', 'BANKSY labels')
metrics = {
    'Adjusted Rand Index' : (nonspatial_ari, banksy_ari),
    'Adjusted Mutual Information': (nonspatial_ami, banksy_ami),
    'Matthew Correlation Coefficient': (nonspatial_mcc,banksy_mcc ),
}
bar_plot(metrics, methods)
```

---
