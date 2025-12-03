# Banksy-Merged-V4 - Slideseq Analysis

**Pages:** 6

---

## slideseqv2_analysis_py.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/slideseqv2_analysis_py.html

**Examples:**

Example 1 (python):
```python
# %%
import os
import numpy as np
import warnings
warnings.filterwarnings("ignore")

import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1 # errors (0), warnings (1), info (2), hints (3)

import random
# Note that BANKSY itself is deterministic, here the seeds affect the umap clusters and leiden partition
seed = 0
np.random.seed(seed)
random.seed(seed)

# %%
# Define File paths
file_path = os.path.join("data", "slide_seq", "v2")
gcm_filename = "Cerebellum_MappedDGEForR.csv"

# (Optional) Arguments for load_data only if annadata is not present
locations_filename = "Cerebellum_BeadLocationsForR.csv"
adata_filename = "slideseqv2_cerebellum_adataraw.h5ad"

# %%
from banksy_utils.load_data import load_adata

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
# %%
adata.var_names_make_unique()
adata.var["mt"] = adata.var_names.str.startswith("MT-")

# Calulates QC metrics and put them in place to the adata object
sc.pp.calculate_qc_metrics(adata, 
                           qc_vars=["mt"], 
                           log1p=True, 
                           inplace=True)

# %%
from banksy_utils.plot_utils import plot_cell_positions

# %%
from banksy_utils.filter_utils import filter_cells

# Filter cells with each respective filters
adata = filter_cells(adata, 
             min_count=50, 
             max_count=2500, 
             MT_filter=20, 
             gene_filter=10)

# %%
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

# %%
from banksy_utils.filter_utils import normalize_total, filter_hvg
# Normalizes the anndata dataset
adata = normalize_total(adata)

# %%
adata, adata_allgenes = filter_hvg(adata,
            n_top_genes = 2000,
            flavor="seurat")

# %%
from banksy.main import median_dist_to_nearest_neighbour

# set params
# ==========
plot_graph_weights = True
k_geom = 15 # only for fixed type
max_m = 1 # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian" # can also be "reciprocal", "uniform" or "ranked"

# Find median distance to closest neighbours
nbrs = median_dist_to_nearest_neighbour(adata, key = coord_keys[2])

# %%
from banksy.initialize_banksy import initialize_banksy

banksy_dict = initialize_banksy(adata,
                coord_keys,
                k_geom,
                nbr_weight_decay = nbr_weight_decay,
                max_m = max_m,
                plt_edge_hist = True,
                plt_nbr_weights = True,
                plt_agf_angles = False 
                )


# %%
from banksy.main import concatenate_all
from banksy.embed_banksy import generate_banksy_matrix

# The following are the main hyperparameters for BANKSY
resolutions = [0.7,] # clustering resolution for UMAP
pca_dims = [20] # Dimensionality in which PCA reduces to
lambda_list = [0.2,] # list of lambda parameters

banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

# %%
banksy_dict["nonspatial"] = {
    # Here we simply append the nonspatial matrix (adata.X) to obtain the nonspatial clustering results
    0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }
}

print(banksy_dict['nonspatial'][0.0]['adata'])

# %%
from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims=pca_dims,
         add_umap=True)

# Note that by default, we recommend resolution-based clustering (i.e., `leiden` or `louvain`) if no prior information on the number of clusters known. However, if the number of clusters is known *a priori*, the user can use `mclust` (gaussian-mixture model) by specifying the number of clusters beforehand.

# %%
from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed= 1234,
    match_labels = True,
)

### Visualize the clustering results from BANKSY, including the clusters from the Umap embbedings

# %%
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
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True # Save Full Plot
)
```

Example 2 (python):
```python
# %%
import os
import numpy as np
import warnings
warnings.filterwarnings("ignore")

import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1 # errors (0), warnings (1), info (2), hints (3)

import random
# Note that BANKSY itself is deterministic, here the seeds affect the umap clusters and leiden partition
seed = 0
np.random.seed(seed)
random.seed(seed)

# %%
# Define File paths
file_path = os.path.join("data", "slide_seq", "v2")
gcm_filename = "Cerebellum_MappedDGEForR.csv"

# (Optional) Arguments for load_data only if annadata is not present
locations_filename = "Cerebellum_BeadLocationsForR.csv"
adata_filename = "slideseqv2_cerebellum_adataraw.h5ad"

# %%
from banksy_utils.load_data import load_adata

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
# %%
adata.var_names_make_unique()
adata.var["mt"] = adata.var_names.str.startswith("MT-")

# Calulates QC metrics and put them in place to the adata object
sc.pp.calculate_qc_metrics(adata, 
                           qc_vars=["mt"], 
                           log1p=True, 
                           inplace=True)

# %%
from banksy_utils.plot_utils import plot_cell_positions

# %%
from banksy_utils.filter_utils import filter_cells

# Filter cells with each respective filters
adata = filter_cells(adata, 
             min_count=50, 
             max_count=2500, 
             MT_filter=20, 
             gene_filter=10)

# %%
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

# %%
from banksy_utils.filter_utils import normalize_total, filter_hvg
# Normalizes the anndata dataset
adata = normalize_total(adata)

# %%
adata, adata_allgenes = filter_hvg(adata,
            n_top_genes = 2000,
            flavor="seurat")

# %%
from banksy.main import median_dist_to_nearest_neighbour

# set params
# ==========
plot_graph_weights = True
k_geom = 15 # only for fixed type
max_m = 1 # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian" # can also be "reciprocal", "uniform" or "ranked"

# Find median distance to closest neighbours
nbrs = median_dist_to_nearest_neighbour(adata, key = coord_keys[2])

# %%
from banksy.initialize_banksy import initialize_banksy

banksy_dict = initialize_banksy(adata,
                coord_keys,
                k_geom,
                nbr_weight_decay = nbr_weight_decay,
                max_m = max_m,
                plt_edge_hist = True,
                plt_nbr_weights = True,
                plt_agf_angles = False 
                )


# %%
from banksy.main import concatenate_all
from banksy.embed_banksy import generate_banksy_matrix

# The following are the main hyperparameters for BANKSY
resolutions = [0.7,] # clustering resolution for UMAP
pca_dims = [20] # Dimensionality in which PCA reduces to
lambda_list = [0.2,] # list of lambda parameters

banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

# %%
banksy_dict["nonspatial"] = {
    # Here we simply append the nonspatial matrix (adata.X) to obtain the nonspatial clustering results
    0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }
}

print(banksy_dict['nonspatial'][0.0]['adata'])

# %%
from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims=pca_dims,
         add_umap=True)

# Note that by default, we recommend resolution-based clustering (i.e., `leiden` or `louvain`) if no prior information on the number of clusters known. However, if the number of clusters is known *a priori*, the user can use `mclust` (gaussian-mixture model) by specifying the number of clusters beforehand.

# %%
from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed= 1234,
    match_labels = True,
)

### Visualize the clustering results from BANKSY, including the clusters from the Umap embbedings

# %%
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
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True # Save Full Plot
)
```

---

## slideseqv1_analysis_py.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/slideseqv1_analysis_py.html

**Examples:**

Example 1 (python):
```python
# %%
# %%
import os
import numpy as np
import warnings
warnings.filterwarnings("ignore")

import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1 # errors (0), warnings (1), info (2), hints (3)

import random
# Note that BANKSY itself is deterministic, here the seeds affect the umap clusters and leiden partition
seed = 0
np.random.seed(seed)
random.seed(seed)

# %%
# Define File paths
file_path = os.path.join("data", "slide_seq", "v1")
gcm_filename = "Cerebellum_MappedDGEForR.csv"

# (Optional) Arguments for load_data only if annadata is not present
locations_filename = "Cerebellum_BeadLocationsForR.csv"
adata_filename = "slideseqv1_cerebellum_adataraw.h5ad"

# %%
from banksy_utils.load_data import load_adata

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

# %%
adata.var_names_make_unique()
adata.var["mt"] = adata.var_names.str.startswith("MT-")

# Calulates QC metrics and put them in place to the adata object
sc.pp.calculate_qc_metrics(adata, 
                           qc_vars=["mt"], 
                           log1p=True, 
                           inplace=True)


# %%
from banksy_utils.filter_utils import filter_cells

# Filter cells with each respective filters
adata = filter_cells(adata, 
             min_count=40, 
             max_count=1000, 
             MT_filter=20, 
             gene_filter=10)

# %%
from banksy_utils.filter_utils import normalize_total, filter_hvg

# Normalizes the anndata dataset
adata = normalize_total(adata)

# %%
adata, adata_allgenes = filter_hvg(adata,
            n_top_genes = 2000,
            flavor="seurat")

# %%
from banksy.main import median_dist_to_nearest_neighbour

# set params
# ==========
plot_graph_weights = True
k_geom = 15 # only for fixed type
max_m = 1 # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian" # can also be "reciprocal", "uniform" or "ranked"

# Find median distance to closest neighbours, the median distance will be `sigma`
nbrs = median_dist_to_nearest_neighbour(adata, key = coord_keys[2])

from banksy.initialize_banksy import initialize_banksy

banksy_dict = initialize_banksy(adata,
                coord_keys,
                k_geom,
                nbr_weight_decay = nbr_weight_decay,
                max_m = max_m,
                plt_edge_hist = True,
                plt_nbr_weights = True,
                plt_agf_angles = False 
                )

from banksy.main import concatenate_all
from banksy.embed_banksy import generate_banksy_matrix

# The following are the main hyperparameters for BANKSY
resolutions = [0.7] # clustering resolution for UMAP
pca_dims = [20] # Dimensionality in which PCA reduces to
lambda_list = [0.2] # list of lambda parameters

banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

banksy_dict["nonspatial"] = {
    # Here we simply append the nonspatial matrix (adata.X) to obtain the nonspatial clustering results
    0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }
}

print(banksy_dict['nonspatial'][0.0]['adata'])

from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims = pca_dims,
         add_umap = True
         )


from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
)


from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map
weights_graph =  banksy_dict['scaled_gaussian']['weights'][1]

plot_results(
    results_df,
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'tmp_png'),
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True # Save Full Plot
)
```

Example 2 (python):
```python
# %%
# %%
import os
import numpy as np
import warnings
warnings.filterwarnings("ignore")

import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1 # errors (0), warnings (1), info (2), hints (3)

import random
# Note that BANKSY itself is deterministic, here the seeds affect the umap clusters and leiden partition
seed = 0
np.random.seed(seed)
random.seed(seed)

# %%
# Define File paths
file_path = os.path.join("data", "slide_seq", "v1")
gcm_filename = "Cerebellum_MappedDGEForR.csv"

# (Optional) Arguments for load_data only if annadata is not present
locations_filename = "Cerebellum_BeadLocationsForR.csv"
adata_filename = "slideseqv1_cerebellum_adataraw.h5ad"

# %%
from banksy_utils.load_data import load_adata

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

# %%
adata.var_names_make_unique()
adata.var["mt"] = adata.var_names.str.startswith("MT-")

# Calulates QC metrics and put them in place to the adata object
sc.pp.calculate_qc_metrics(adata, 
                           qc_vars=["mt"], 
                           log1p=True, 
                           inplace=True)


# %%
from banksy_utils.filter_utils import filter_cells

# Filter cells with each respective filters
adata = filter_cells(adata, 
             min_count=40, 
             max_count=1000, 
             MT_filter=20, 
             gene_filter=10)

# %%
from banksy_utils.filter_utils import normalize_total, filter_hvg

# Normalizes the anndata dataset
adata = normalize_total(adata)

# %%
adata, adata_allgenes = filter_hvg(adata,
            n_top_genes = 2000,
            flavor="seurat")

# %%
from banksy.main import median_dist_to_nearest_neighbour

# set params
# ==========
plot_graph_weights = True
k_geom = 15 # only for fixed type
max_m = 1 # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian" # can also be "reciprocal", "uniform" or "ranked"

# Find median distance to closest neighbours, the median distance will be `sigma`
nbrs = median_dist_to_nearest_neighbour(adata, key = coord_keys[2])

from banksy.initialize_banksy import initialize_banksy

banksy_dict = initialize_banksy(adata,
                coord_keys,
                k_geom,
                nbr_weight_decay = nbr_weight_decay,
                max_m = max_m,
                plt_edge_hist = True,
                plt_nbr_weights = True,
                plt_agf_angles = False 
                )

from banksy.main import concatenate_all
from banksy.embed_banksy import generate_banksy_matrix

# The following are the main hyperparameters for BANKSY
resolutions = [0.7] # clustering resolution for UMAP
pca_dims = [20] # Dimensionality in which PCA reduces to
lambda_list = [0.2] # list of lambda parameters

banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

banksy_dict["nonspatial"] = {
    # Here we simply append the nonspatial matrix (adata.X) to obtain the nonspatial clustering results
    0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }
}

print(banksy_dict['nonspatial'][0.0]['adata'])

from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims = pca_dims,
         add_umap = True
         )


from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
)


from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map
weights_graph =  banksy_dict['scaled_gaussian']['weights'][1]

plot_results(
    results_df,
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'tmp_png'),
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True # Save Full Plot
)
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

## slideseqv2_simplified.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/slideseqv2_simplified.html

**Examples:**

Example 1 (python):
```python
# This is the simplified python script that demonstrates how to directly run slide-seq v2 dataset with BANKSY

import os, time
import numpy as np
import warnings
from banksy_utils.color_lists import spagcn_color
warnings.filterwarnings("ignore") 

import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1 # errors (0), warnings (1), info (2), hints (3)

import random
# Note that BANKSY itself is deterministic, here the seeds affect the umap clusters and leiden partition
seed = 0
np.random.seed(seed)
random.seed(seed)
start = time.perf_counter_ns()

# Define File paths
file_path = os.path.join("data", "slide_seq", "v2")
gcm_filename = "Cerebellum_MappedDGEForR.csv"

# (Optional) Arguments for load_data only if annadata is not present
locations_filename = "Cerebellum_BeadLocationsForR.csv"
adata_filename = "slideseqv2_cerebellum_adataraw.h5ad"

# %%
from banksy_utils.load_data import load_adata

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

# %%
adata.var_names_make_unique()
adata.var["mt"] = adata.var_names.str.startswith("MT-")

# Calulates QC metrics and put them in place to the adata object
sc.pp.calculate_qc_metrics(adata, 
                           qc_vars=["mt"], 
                           log1p=True, 
                           inplace=True)


# %%
from banksy_utils.filter_utils import filter_cells

# Filter cells with each respective filters
adata = filter_cells(adata, 
             min_count=40, 
             max_count=1000, 
             MT_filter=20, 
             gene_filter=10)

# %%
from banksy_utils.filter_utils import normalize_total, filter_hvg
# Normalizes the anndata dataset
adata = normalize_total(adata)

# %%
adata, adata_allgenes = filter_hvg(adata,
            n_top_genes = 2000,
            flavor="seurat")

# %%
from banksy.main import median_dist_to_nearest_neighbour

# set params
# ==========
plot_graph_weights = True
k_geom = 15 # only for fixed type
max_m = 1 # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian" # can also be "reciprocal", "uniform" or "ranked"

# Find median distance to closest neighbours, the median distance will be `sigma`
nbrs = median_dist_to_nearest_neighbour(adata, key = coord_keys[2])

from banksy.initialize_banksy import initialize_banksy
from banksy.run_banksy import run_banksy_multiparam

banksy_dict = initialize_banksy(adata,
                coord_keys,
                k_geom,
                nbr_weight_decay = nbr_weight_decay,
                max_m = max_m,
                plt_edge_hist = True,
                plt_nbr_weights = True,
                plt_agf_angles = False 
                )

from banksy.embed_banksy import generate_banksy_matrix

# The following are the main hyperparameters for BANKSY
resolutions = [0.7] # clustering resolution for UMAP
pca_dims = [20] # Dimensionality in which PCA reduces to
lambda_list = [0.2] # list of lambda parameters

banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

output_folder = os.path.join(file_path, 'tmp_png')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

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
                    annotation_key = None,
                    max_labels = None,
                    cluster_algorithm = 'leiden',
                    match_labels = False,
                    savefig = True,
                    add_nonspatial = True,
                    variance_balance = False
                    )

## Save results
results_df.to_csv(os.path.join(output_folder, 'results.csv'))
```

Example 2 (python):
```python
# This is the simplified python script that demonstrates how to directly run slide-seq v2 dataset with BANKSY

import os, time
import numpy as np
import warnings
from banksy_utils.color_lists import spagcn_color
warnings.filterwarnings("ignore") 

import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1 # errors (0), warnings (1), info (2), hints (3)

import random
# Note that BANKSY itself is deterministic, here the seeds affect the umap clusters and leiden partition
seed = 0
np.random.seed(seed)
random.seed(seed)
start = time.perf_counter_ns()

# Define File paths
file_path = os.path.join("data", "slide_seq", "v2")
gcm_filename = "Cerebellum_MappedDGEForR.csv"

# (Optional) Arguments for load_data only if annadata is not present
locations_filename = "Cerebellum_BeadLocationsForR.csv"
adata_filename = "slideseqv2_cerebellum_adataraw.h5ad"

# %%
from banksy_utils.load_data import load_adata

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

# %%
adata.var_names_make_unique()
adata.var["mt"] = adata.var_names.str.startswith("MT-")

# Calulates QC metrics and put them in place to the adata object
sc.pp.calculate_qc_metrics(adata, 
                           qc_vars=["mt"], 
                           log1p=True, 
                           inplace=True)


# %%
from banksy_utils.filter_utils import filter_cells

# Filter cells with each respective filters
adata = filter_cells(adata, 
             min_count=40, 
             max_count=1000, 
             MT_filter=20, 
             gene_filter=10)

# %%
from banksy_utils.filter_utils import normalize_total, filter_hvg
# Normalizes the anndata dataset
adata = normalize_total(adata)

# %%
adata, adata_allgenes = filter_hvg(adata,
            n_top_genes = 2000,
            flavor="seurat")

# %%
from banksy.main import median_dist_to_nearest_neighbour

# set params
# ==========
plot_graph_weights = True
k_geom = 15 # only for fixed type
max_m = 1 # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian" # can also be "reciprocal", "uniform" or "ranked"

# Find median distance to closest neighbours, the median distance will be `sigma`
nbrs = median_dist_to_nearest_neighbour(adata, key = coord_keys[2])

from banksy.initialize_banksy import initialize_banksy
from banksy.run_banksy import run_banksy_multiparam

banksy_dict = initialize_banksy(adata,
                coord_keys,
                k_geom,
                nbr_weight_decay = nbr_weight_decay,
                max_m = max_m,
                plt_edge_hist = True,
                plt_nbr_weights = True,
                plt_agf_angles = False 
                )

from banksy.embed_banksy import generate_banksy_matrix

# The following are the main hyperparameters for BANKSY
resolutions = [0.7] # clustering resolution for UMAP
pca_dims = [20] # Dimensionality in which PCA reduces to
lambda_list = [0.2] # list of lambda parameters

banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

output_folder = os.path.join(file_path, 'tmp_png')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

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
                    annotation_key = None,
                    max_labels = None,
                    cluster_algorithm = 'leiden',
                    match_labels = False,
                    savefig = True,
                    add_nonspatial = True,
                    variance_balance = False
                    )

## Save results
results_df.to_csv(os.path.join(output_folder, 'results.csv'))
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

## slideseqv1_simplified.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/slideseqv1_simplified.html

**Examples:**

Example 1 (python):
```python
# This is the simplified python script that demonstrates how to directly run slide-seq v1 dataset with BANKSY
import os, time
import numpy as np
import warnings
from banksy_utils.color_lists import spagcn_color

warnings.filterwarnings("ignore")

import scanpy as sc

sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1  # errors (0), warnings (1), info (2), hints (3)

import random

# Note that BANKSY itself is deterministic, here the seeds affect the umap clusters and leiden partition
seed = 0
np.random.seed(seed)
random.seed(seed)
start = time.perf_counter_ns()

# %%
# Define File paths
file_path = os.path.join("data", "slide_seq", "v1")
gcm_filename = "Cerebellum_MappedDGEForR.csv"

# (Optional) Arguments for load_data only if annadata is not present
locations_filename = "Cerebellum_BeadLocationsForR.csv"
adata_filename = "slideseqv1_cerebellum_adataraw.h5ad"

# %%
from banksy_utils.load_data import load_adata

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

# %%
adata.var_names_make_unique()
adata.var["mt"] = adata.var_names.str.startswith("MT-")

# Calulates QC metrics and put them in place to the adata object
sc.pp.calculate_qc_metrics(adata,
                           qc_vars=["mt"],
                           log1p=True,
                           inplace=True)

# %%
from banksy_utils.filter_utils import filter_cells

# Filter cells with each respective filters
adata = filter_cells(adata,
                     min_count=40,
                     max_count=1000,
                     MT_filter=20,
                     gene_filter=10)

# %%
from banksy_utils.filter_utils import normalize_total, filter_hvg

# Normalizes the anndata dataset
adata = normalize_total(adata)

# %%
adata, adata_allgenes = filter_hvg(adata,
                                   n_top_genes=2000,
                                   flavor="seurat")

# %%
from banksy.main import median_dist_to_nearest_neighbour

# set params
# ==========
plot_graph_weights = True
k_geom = 15  # only for fixed type
max_m = 1  # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian"  # can also be "reciprocal", "uniform" or "ranked"

# Find median distance to closest neighbours, the median distance will be `sigma`
nbrs = median_dist_to_nearest_neighbour(adata, key=coord_keys[2])

from banksy.initialize_banksy import initialize_banksy
from banksy.run_banksy import run_banksy_multiparam

banksy_dict = initialize_banksy(adata,
                                coord_keys,
                                k_geom,
                                nbr_weight_decay=nbr_weight_decay,
                                max_m=max_m,
                                plt_edge_hist=True,
                                plt_nbr_weights=True,
                                plt_agf_angles=False
                                )

from banksy.embed_banksy import generate_banksy_matrix

# The following are the main hyperparameters for BANKSY
resolutions = [0.7]  # clustering resolution for UMAP
pca_dims = [20]  # Dimensionality in which PCA reduces to
lambda_list = [0.2]  # list of lambda parameters

banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

output_folder = os.path.join(file_path, 'tmp_png')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

results_df = run_banksy_multiparam(
    adata,
    banksy_dict,
    lambda_list,
    resolutions,
    color_list=spagcn_color,
    max_m=max_m,
    filepath=output_folder,
    key=coord_keys,
    pca_dims=pca_dims,
    annotation_key=None,
    max_labels=None,
    cluster_algorithm='leiden',
    match_labels=False,
    savefig=True,
    add_nonspatial=True,
    variance_balance=False
)

## Save results
results_df.to_csv(os.path.join(output_folder, 'results.csv'))
```

Example 2 (python):
```python
# This is the simplified python script that demonstrates how to directly run slide-seq v1 dataset with BANKSY
import os, time
import numpy as np
import warnings
from banksy_utils.color_lists import spagcn_color

warnings.filterwarnings("ignore")

import scanpy as sc

sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1  # errors (0), warnings (1), info (2), hints (3)

import random

# Note that BANKSY itself is deterministic, here the seeds affect the umap clusters and leiden partition
seed = 0
np.random.seed(seed)
random.seed(seed)
start = time.perf_counter_ns()

# %%
# Define File paths
file_path = os.path.join("data", "slide_seq", "v1")
gcm_filename = "Cerebellum_MappedDGEForR.csv"

# (Optional) Arguments for load_data only if annadata is not present
locations_filename = "Cerebellum_BeadLocationsForR.csv"
adata_filename = "slideseqv1_cerebellum_adataraw.h5ad"

# %%
from banksy_utils.load_data import load_adata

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

# %%
adata.var_names_make_unique()
adata.var["mt"] = adata.var_names.str.startswith("MT-")

# Calulates QC metrics and put them in place to the adata object
sc.pp.calculate_qc_metrics(adata,
                           qc_vars=["mt"],
                           log1p=True,
                           inplace=True)

# %%
from banksy_utils.filter_utils import filter_cells

# Filter cells with each respective filters
adata = filter_cells(adata,
                     min_count=40,
                     max_count=1000,
                     MT_filter=20,
                     gene_filter=10)

# %%
from banksy_utils.filter_utils import normalize_total, filter_hvg

# Normalizes the anndata dataset
adata = normalize_total(adata)

# %%
adata, adata_allgenes = filter_hvg(adata,
                                   n_top_genes=2000,
                                   flavor="seurat")

# %%
from banksy.main import median_dist_to_nearest_neighbour

# set params
# ==========
plot_graph_weights = True
k_geom = 15  # only for fixed type
max_m = 1  # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian"  # can also be "reciprocal", "uniform" or "ranked"

# Find median distance to closest neighbours, the median distance will be `sigma`
nbrs = median_dist_to_nearest_neighbour(adata, key=coord_keys[2])

from banksy.initialize_banksy import initialize_banksy
from banksy.run_banksy import run_banksy_multiparam

banksy_dict = initialize_banksy(adata,
                                coord_keys,
                                k_geom,
                                nbr_weight_decay=nbr_weight_decay,
                                max_m=max_m,
                                plt_edge_hist=True,
                                plt_nbr_weights=True,
                                plt_agf_angles=False
                                )

from banksy.embed_banksy import generate_banksy_matrix

# The following are the main hyperparameters for BANKSY
resolutions = [0.7]  # clustering resolution for UMAP
pca_dims = [20]  # Dimensionality in which PCA reduces to
lambda_list = [0.2]  # list of lambda parameters

banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

output_folder = os.path.join(file_path, 'tmp_png')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

results_df = run_banksy_multiparam(
    adata,
    banksy_dict,
    lambda_list,
    resolutions,
    color_list=spagcn_color,
    max_m=max_m,
    filepath=output_folder,
    key=coord_keys,
    pca_dims=pca_dims,
    annotation_key=None,
    max_labels=None,
    cluster_algorithm='leiden',
    match_labels=False,
    savefig=True,
    add_nonspatial=True,
    variance_balance=False
)

## Save results
results_df.to_csv(os.path.join(output_folder, 'results.csv'))
```

---
