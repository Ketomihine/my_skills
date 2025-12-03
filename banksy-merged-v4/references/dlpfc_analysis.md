# Banksy-Merged-V4 - Dlpfc Analysis

**Pages:** 2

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
