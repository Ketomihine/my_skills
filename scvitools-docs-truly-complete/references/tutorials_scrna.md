# Scvitools-Docs-Truly-Complete - Tutorials Scrna

**Pages:** 16

---

## Annotation with CellAssign — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/cellassign_tutorial.html

**Contents:**
- Annotation with CellAssign
- Contents
- Annotation with CellAssign#
- Assigning single-cell RNA-seq data to known cell types#
- Follicular Lymphoma Data#
  - Create and fit CellAssign model#
  - Predict and plot assigned cell types#
  - Model reproducibility#
- HGSC Data#
  - Create and fit CellAssign model#
  - Predict and plot assigned cell types#
  - Model reproducibility#

CellAssign is a probabilistic model that uses prior knowledge of cell-type marker genes to annotate scRNA data into predefined cell types. Unlike other methods for assigning cell types, CellAssign does not require labeled single cell data and only needs to know whether or not each given gene is a marker of each cell type. The original paper and R code are linked below.

Paper: Probabilistic cell-type assignment of single-cell RNA-seq for tumor microenvironment profiling, Nature Methods 2019

Code: https://github.com/Irrationone/cellassign

This notebook will demonstrate how to use CellAssign on follicular lymphoma and HGSC scRNA data.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

To demonstrate CellAssign, we use the data from the original publication, which we converted into h5ad format. The data are originally available from here:

https://zenodo.org/record/3372746

Load follicular lymphoma data and marker gene matrix (see Supplementary Table 2 from the original paper).

The anndata object and cell type marker matrix should contain the same genes, so we index into adata to include only the genes from marker_gene_mat.

Then we setup anndata and initialize a CellAssign model. Here we set the size_factor_key to “size_factor”, which is a column in bdata.obs.

A size factor may be defined manually as scaled library size (total UMI count) and should not be placed on the log scale, as the model will do this manually. The library size should be computed before any gene subsetting (in this case, technically, a few notebook cells up).

This can be acheived as follows:

Inspecting the convergence:

Predict the soft cell type assignment probability for each cell.

We can visualize the probabilities of assignment with a heatmap that returns the probability matrix for each cell and cell type.

We then create a UMAP plot labeled by maximum probability assignments from the CellAssign model. The left plot contains the true cell types and the right plot contains our model’s predictions.

We see that the scvi-tools implementation highly reproduces the original implementation’s predictions.

We can repeat the same process for HGSC data.

Differential expression on C. elegans data

Isolating perturbation-induced variations with contrastiveVI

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
import os
import tempfile

import matplotlib.pyplot as plt
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.external import CellAssign
```

Example 6 (python):
```python
import os
import tempfile

import matplotlib.pyplot as plt
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.external import CellAssign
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

Example 13 (python):
```python
sce_follicular_path = os.path.join(save_dir.name, "sce_follicular.h5ad")
sce_hgsc_path = os.path.join(save_dir.name, "sce_hgsc.h5ad")
fl_celltype_path = os.path.join(save_dir.name, "fl_celltype.csv")
hgsc_celltype_path = os.path.join(save_dir.name, "hgsc_celltype.csv")
```

Example 14 (python):
```python
sce_follicular_path = os.path.join(save_dir.name, "sce_follicular.h5ad")
sce_hgsc_path = os.path.join(save_dir.name, "sce_hgsc.h5ad")
fl_celltype_path = os.path.join(save_dir.name, "fl_celltype.csv")
hgsc_celltype_path = os.path.join(save_dir.name, "hgsc_celltype.csv")
```

Example 15 (unknown):
```unknown
os.system("wget -q https://ndownloader.figshare.com/files/27458798 -O " + sce_follicular_path)
os.system("wget -q https://ndownloader.figshare.com/files/27458822 -O " + sce_hgsc_path)
os.system("wget -q https://ndownloader.figshare.com/files/27458828 -O " + hgsc_celltype_path)
os.system("wget -q https://ndownloader.figshare.com/files/27458831 -O " + fl_celltype_path)
```

Example 16 (unknown):
```unknown
os.system("wget -q https://ndownloader.figshare.com/files/27458798 -O " + sce_follicular_path)
os.system("wget -q https://ndownloader.figshare.com/files/27458822 -O " + sce_hgsc_path)
os.system("wget -q https://ndownloader.figshare.com/files/27458828 -O " + hgsc_celltype_path)
os.system("wget -q https://ndownloader.figshare.com/files/27458831 -O " + fl_celltype_path)
```

Example 17 (python):
```python
follicular_adata = sc.read(sce_follicular_path)
fl_celltype_markers = pd.read_csv(fl_celltype_path, index_col=0)

follicular_adata.obs.index = follicular_adata.obs.index.astype("str")
follicular_adata.var.index = follicular_adata.var.index.astype("str")
follicular_adata.var_names_make_unique()
follicular_adata.obs_names_make_unique()

follicular_adata
```

Example 18 (python):
```python
follicular_adata = sc.read(sce_follicular_path)
fl_celltype_markers = pd.read_csv(fl_celltype_path, index_col=0)

follicular_adata.obs.index = follicular_adata.obs.index.astype("str")
follicular_adata.var.index = follicular_adata.var.index.astype("str")
follicular_adata.var_names_make_unique()
follicular_adata.obs_names_make_unique()

follicular_adata
```

Example 19 (unknown):
```unknown
AnnData object with n_obs × n_vars = 9156 × 33694
    obs: 'Sample', 'dataset', 'patient', 'timepoint', 'progression_status', 'patient_progression', 'sample_barcode', 'is_cell_control', 'total_features_by_counts', 'log10_total_features_by_counts', 'total_counts', 'log10_total_counts', 'pct_counts_in_top_50_features', 'pct_counts_in_top_100_features', 'pct_counts_in_top_200_features', 'pct_counts_in_top_500_features', 'total_features_by_counts_endogenous', 'log10_total_features_by_counts_endogenous', 'total_counts_endogenous', 'log10_total_counts_endogenous', 'pct_counts_endogenous', 'pct_counts_in_top_50_features_endogenous', 'pct_counts_in_top_100_features_endogenous', 'pct_counts_in_top_200_features_endogenous', 'pct_counts_in_top_500_features_endogenous', 'total_features_by_counts_feature_control', 'log10_total_features_by_counts_feature_control', 'total_counts_feature_control', 'log10_total_counts_feature_control', 'pct_counts_feature_control', 'pct_counts_in_top_50_features_feature_control', 'pct_counts_in_top_100_features_feature_control', 'pct_counts_in_top_200_features_feature_control', 'pct_counts_in_top_500_features_feature_control', 'total_features_by_counts_mitochondrial', 'log10_total_features_by_counts_mitochondrial', 'total_counts_mitochondrial', 'log10_total_counts_mitochondrial', 'pct_counts_mitochondrial', 'pct_counts_in_top_50_features_mitochondrial', 'pct_counts_in_top_100_features_mitochondrial', 'pct_counts_in_top_200_features_mitochondrial', 'pct_counts_in_top_500_features_mitochondrial', 'total_features_by_counts_ribosomal', 'log10_total_features_by_counts_ribosomal', 'total_counts_ribosomal', 'log10_total_counts_ribosomal', 'pct_counts_ribosomal', 'pct_counts_in_top_50_features_ribosomal', 'pct_counts_in_top_100_features_ribosomal', 'pct_counts_in_top_200_features_ribosomal', 'pct_counts_in_top_500_features_ribosomal', 'size_factor', 'cellassign_cluster_broad', 'cellassign_cluster_specific', 'B.cells..broad.', 'T.cells..broad.', 'other..broad.', 'B.cells', 'Cytotoxic.T.cells', 'CD4.T.cells', 'Tfh', 'other', 'celltype', 'malignant_status_manual', 'celltype_full', 'G1', 'S', 'G2M', 'Cell_Cycle', 't_seurat_cluster', 't_seurat_0.8_cluster', 't_phenograph_cluster', 't_cluster', 'malignant_seurat_cluster', 'malignant_seurat_0.8_cluster', 'malignant_phenograph_cluster', 'malignant_cluster', 'b_seurat_cluster', 'b_seurat_0.8_cluster', 'b_phenograph_cluster', 'b_cluster', 'all_seurat_cluster', 'all_seurat_0.8_cluster', 'all_seurat_1.2_cluster', 'all_sc3_cluster', 'all_SC3_cluster', 'all_cluster', 'all_subset_seurat_cluster', 'all_subset_seurat_0.8_cluster', 'all_subset_seurat_1.2_cluster', 'all_subset_cluster'
    var: 'ID', 'is_feature_control', 'is_feature_control_mitochondrial', 'is_feature_control_ribosomal', 'mean_counts', 'log10_mean_counts', 'n_cells_by_counts', 'pct_dropout_by_counts', 'total_counts', 'log10_total_counts'
    uns: 'log.exprs.offset'
    obsm: 'X_pca', 'X_tsne', 'X_umap'
    layers: 'logcounts'
```

Example 20 (unknown):
```unknown
AnnData object with n_obs × n_vars = 9156 × 33694
    obs: 'Sample', 'dataset', 'patient', 'timepoint', 'progression_status', 'patient_progression', 'sample_barcode', 'is_cell_control', 'total_features_by_counts', 'log10_total_features_by_counts', 'total_counts', 'log10_total_counts', 'pct_counts_in_top_50_features', 'pct_counts_in_top_100_features', 'pct_counts_in_top_200_features', 'pct_counts_in_top_500_features', 'total_features_by_counts_endogenous', 'log10_total_features_by_counts_endogenous', 'total_counts_endogenous', 'log10_total_counts_endogenous', 'pct_counts_endogenous', 'pct_counts_in_top_50_features_endogenous', 'pct_counts_in_top_100_features_endogenous', 'pct_counts_in_top_200_features_endogenous', 'pct_counts_in_top_500_features_endogenous', 'total_features_by_counts_feature_control', 'log10_total_features_by_counts_feature_control', 'total_counts_feature_control', 'log10_total_counts_feature_control', 'pct_counts_feature_control', 'pct_counts_in_top_50_features_feature_control', 'pct_counts_in_top_100_features_feature_control', 'pct_counts_in_top_200_features_feature_control', 'pct_counts_in_top_500_features_feature_control', 'total_features_by_counts_mitochondrial', 'log10_total_features_by_counts_mitochondrial', 'total_counts_mitochondrial', 'log10_total_counts_mitochondrial', 'pct_counts_mitochondrial', 'pct_counts_in_top_50_features_mitochondrial', 'pct_counts_in_top_100_features_mitochondrial', 'pct_counts_in_top_200_features_mitochondrial', 'pct_counts_in_top_500_features_mitochondrial', 'total_features_by_counts_ribosomal', 'log10_total_features_by_counts_ribosomal', 'total_counts_ribosomal', 'log10_total_counts_ribosomal', 'pct_counts_ribosomal', 'pct_counts_in_top_50_features_ribosomal', 'pct_counts_in_top_100_features_ribosomal', 'pct_counts_in_top_200_features_ribosomal', 'pct_counts_in_top_500_features_ribosomal', 'size_factor', 'cellassign_cluster_broad', 'cellassign_cluster_specific', 'B.cells..broad.', 'T.cells..broad.', 'other..broad.', 'B.cells', 'Cytotoxic.T.cells', 'CD4.T.cells', 'Tfh', 'other', 'celltype', 'malignant_status_manual', 'celltype_full', 'G1', 'S', 'G2M', 'Cell_Cycle', 't_seurat_cluster', 't_seurat_0.8_cluster', 't_phenograph_cluster', 't_cluster', 'malignant_seurat_cluster', 'malignant_seurat_0.8_cluster', 'malignant_phenograph_cluster', 'malignant_cluster', 'b_seurat_cluster', 'b_seurat_0.8_cluster', 'b_phenograph_cluster', 'b_cluster', 'all_seurat_cluster', 'all_seurat_0.8_cluster', 'all_seurat_1.2_cluster', 'all_sc3_cluster', 'all_SC3_cluster', 'all_cluster', 'all_subset_seurat_cluster', 'all_subset_seurat_0.8_cluster', 'all_subset_seurat_1.2_cluster', 'all_subset_cluster'
    var: 'ID', 'is_feature_control', 'is_feature_control_mitochondrial', 'is_feature_control_ribosomal', 'mean_counts', 'log10_mean_counts', 'n_cells_by_counts', 'pct_dropout_by_counts', 'total_counts', 'log10_total_counts'
    uns: 'log.exprs.offset'
    obsm: 'X_pca', 'X_tsne', 'X_umap'
    layers: 'logcounts'
```

Example 21 (unknown):
```unknown
marker_gene_mat
```

Example 22 (python):
```python
follicular_bdata = follicular_adata[:, fl_celltype_markers.index].copy()
```

Example 23 (python):
```python
follicular_bdata = follicular_adata[:, fl_celltype_markers.index].copy()
```

Example 24 (unknown):
```unknown
size_factor_key
```

Example 25 (python):
```python
lib_size = adata.X.sum(1)
adata.obs["size_factor"] = lib_size / np.mean(lib_size)
```

Example 26 (python):
```python
lib_size = adata.X.sum(1)
adata.obs["size_factor"] = lib_size / np.mean(lib_size)
```

Example 27 (unknown):
```unknown
scvi.external.CellAssign.setup_anndata(follicular_bdata, size_factor_key="size_factor")
```

Example 28 (unknown):
```unknown
scvi.external.CellAssign.setup_anndata(follicular_bdata, size_factor_key="size_factor")
```

Example 29 (unknown):
```unknown
follicular_model = CellAssign(follicular_bdata, fl_celltype_markers)
follicular_model.train()
```

Example 30 (unknown):
```unknown
follicular_model = CellAssign(follicular_bdata, fl_celltype_markers)
follicular_model.train()
```

Example 31 (unknown):
```unknown
follicular_model.history["elbo_validation"].plot()
```

Example 32 (unknown):
```unknown
follicular_model.history["elbo_validation"].plot()
```

Example 33 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 34 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 35 (unknown):
```unknown
predictions = follicular_model.predict()
predictions.head()
```

Example 36 (unknown):
```unknown
predictions = follicular_model.predict()
predictions.head()
```

Example 37 (python):
```python
sns.clustermap(predictions, cmap="viridis")
```

Example 38 (python):
```python
sns.clustermap(predictions, cmap="viridis")
```

Example 39 (python):
```python
<seaborn.matrix.ClusterGrid at 0x7445c763a270>
```

Example 40 (python):
```python
<seaborn.matrix.ClusterGrid at 0x7445c763a270>
```

Example 41 (python):
```python
follicular_bdata.obs["cellassign_predictions"] = predictions.idxmax(axis=1).values
```

Example 42 (python):
```python
follicular_bdata.obs["cellassign_predictions"] = predictions.idxmax(axis=1).values
```

Example 43 (python):
```python
# celltype is the original CellAssign prediction
sc.pl.umap(
    follicular_bdata,
    color=["celltype", "cellassign_predictions"],
    frameon=False,
    ncols=1,
)
```

Example 44 (python):
```python
# celltype is the original CellAssign prediction
sc.pl.umap(
    follicular_bdata,
    color=["celltype", "cellassign_predictions"],
    frameon=False,
    ncols=1,
)
```

Example 45 (python):
```python
df = follicular_bdata.obs
confusion_matrix = pd.crosstab(
    df["cellassign_predictions"],
    df["celltype"],
    rownames=["cellassign_predictions"],
    colnames=["Original predictions"],
)
confusion_matrix /= confusion_matrix.sum(1).ravel().reshape(-1, 1)
fig, ax = plt.subplots(figsize=(5, 4))
sns.heatmap(
    confusion_matrix,
    cmap=sns.diverging_palette(245, 320, s=60, as_cmap=True),
    ax=ax,
    square=True,
    cbar_kws={"shrink": 0.4, "aspect": 12},
)
```

Example 46 (python):
```python
df = follicular_bdata.obs
confusion_matrix = pd.crosstab(
    df["cellassign_predictions"],
    df["celltype"],
    rownames=["cellassign_predictions"],
    colnames=["Original predictions"],
)
confusion_matrix /= confusion_matrix.sum(1).ravel().reshape(-1, 1)
fig, ax = plt.subplots(figsize=(5, 4))
sns.heatmap(
    confusion_matrix,
    cmap=sns.diverging_palette(245, 320, s=60, as_cmap=True),
    ax=ax,
    square=True,
    cbar_kws={"shrink": 0.4, "aspect": 12},
)
```

Example 47 (unknown):
```unknown
<Axes: xlabel='Original predictions', ylabel='cellassign_predictions'>
```

Example 48 (unknown):
```unknown
<Axes: xlabel='Original predictions', ylabel='cellassign_predictions'>
```

Example 49 (python):
```python
hgsc_adata = scvi.data.read_h5ad(sce_hgsc_path)
hgsc_celltype_markers = pd.read_csv(hgsc_celltype_path, index_col=0)

hgsc_adata.var_names_make_unique()
hgsc_adata.obs_names_make_unique()

hgsc_adata
```

Example 50 (python):
```python
hgsc_adata = scvi.data.read_h5ad(sce_hgsc_path)
hgsc_celltype_markers = pd.read_csv(hgsc_celltype_path, index_col=0)

hgsc_adata.var_names_make_unique()
hgsc_adata.obs_names_make_unique()

hgsc_adata
```

Example 51 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4848 × 33694
    obs: 'Sample', 'dataset', 'patient', 'timepoint', 'site', 'sample_barcode', 'is_cell_control', 'total_features_by_counts', 'log10_total_features_by_counts', 'total_counts', 'log10_total_counts', 'pct_counts_in_top_50_features', 'pct_counts_in_top_100_features', 'pct_counts_in_top_200_features', 'pct_counts_in_top_500_features', 'total_features_by_counts_endogenous', 'log10_total_features_by_counts_endogenous', 'total_counts_endogenous', 'log10_total_counts_endogenous', 'pct_counts_endogenous', 'pct_counts_in_top_50_features_endogenous', 'pct_counts_in_top_100_features_endogenous', 'pct_counts_in_top_200_features_endogenous', 'pct_counts_in_top_500_features_endogenous', 'total_features_by_counts_feature_control', 'log10_total_features_by_counts_feature_control', 'total_counts_feature_control', 'log10_total_counts_feature_control', 'pct_counts_feature_control', 'pct_counts_in_top_50_features_feature_control', 'pct_counts_in_top_100_features_feature_control', 'pct_counts_in_top_200_features_feature_control', 'pct_counts_in_top_500_features_feature_control', 'total_features_by_counts_mitochondrial', 'log10_total_features_by_counts_mitochondrial', 'total_counts_mitochondrial', 'log10_total_counts_mitochondrial', 'pct_counts_mitochondrial', 'pct_counts_in_top_50_features_mitochondrial', 'pct_counts_in_top_100_features_mitochondrial', 'pct_counts_in_top_200_features_mitochondrial', 'pct_counts_in_top_500_features_mitochondrial', 'total_features_by_counts_ribosomal', 'log10_total_features_by_counts_ribosomal', 'total_counts_ribosomal', 'log10_total_counts_ribosomal', 'pct_counts_ribosomal', 'pct_counts_in_top_50_features_ribosomal', 'pct_counts_in_top_100_features_ribosomal', 'pct_counts_in_top_200_features_ribosomal', 'pct_counts_in_top_500_features_ribosomal', 'size_factor', 'cellassign_cluster_broad', 'cellassign_cluster_specific', 'B.cells..broad.', 'T.cells..broad.', 'Monocyte.Macrophage..broad.', 'Epithelial.cells..broad.', 'Ovarian.stromal.cells..broad.', 'Ovarian.myofibroblast..broad.', 'Vascular.smooth.muscle.cells..broad.', 'Endothelial.cells..broad.', 'other..broad.', 'B.cells', 'CD4.T.cells', 'Cytotoxic.T.cells', 'Monocyte.Macrophage', 'Epithelial.cells', 'Ovarian.stromal.cells', 'Ovarian.myofibroblast', 'Vascular.smooth.muscle.cells', 'Endothelial.cells', 'other', 'celltype', 'G1', 'S', 'G2M', 'Cell_Cycle', 'epithelial_seurat_cluster', 'epithelial_seurat_0.2_cluster', 'epithelial_phenograph_cluster', 'epithelial_sc3_cluster', 'epithelial_SC3_cluster', 'epithelial_cluster', 'all_seurat_cluster', 'all_seurat_0.8_cluster', 'all_seurat_1.2_cluster', 'all_sc3_cluster', 'all_SC3_cluster', 'all_cluster', 'all_subset_seurat_cluster', 'all_subset_seurat_0.8_cluster', 'all_subset_seurat_1.2_cluster', 'all_subset_cluster'
    var: 'ID', 'is_feature_control', 'is_feature_control_mitochondrial', 'is_feature_control_ribosomal', 'mean_counts', 'log10_mean_counts', 'n_cells_by_counts', 'pct_dropout_by_counts', 'total_counts', 'log10_total_counts'
    uns: 'log.exprs.offset'
    obsm: 'X_pca', 'X_tsne', 'X_umap'
    layers: 'logcounts'
```

Example 52 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4848 × 33694
    obs: 'Sample', 'dataset', 'patient', 'timepoint', 'site', 'sample_barcode', 'is_cell_control', 'total_features_by_counts', 'log10_total_features_by_counts', 'total_counts', 'log10_total_counts', 'pct_counts_in_top_50_features', 'pct_counts_in_top_100_features', 'pct_counts_in_top_200_features', 'pct_counts_in_top_500_features', 'total_features_by_counts_endogenous', 'log10_total_features_by_counts_endogenous', 'total_counts_endogenous', 'log10_total_counts_endogenous', 'pct_counts_endogenous', 'pct_counts_in_top_50_features_endogenous', 'pct_counts_in_top_100_features_endogenous', 'pct_counts_in_top_200_features_endogenous', 'pct_counts_in_top_500_features_endogenous', 'total_features_by_counts_feature_control', 'log10_total_features_by_counts_feature_control', 'total_counts_feature_control', 'log10_total_counts_feature_control', 'pct_counts_feature_control', 'pct_counts_in_top_50_features_feature_control', 'pct_counts_in_top_100_features_feature_control', 'pct_counts_in_top_200_features_feature_control', 'pct_counts_in_top_500_features_feature_control', 'total_features_by_counts_mitochondrial', 'log10_total_features_by_counts_mitochondrial', 'total_counts_mitochondrial', 'log10_total_counts_mitochondrial', 'pct_counts_mitochondrial', 'pct_counts_in_top_50_features_mitochondrial', 'pct_counts_in_top_100_features_mitochondrial', 'pct_counts_in_top_200_features_mitochondrial', 'pct_counts_in_top_500_features_mitochondrial', 'total_features_by_counts_ribosomal', 'log10_total_features_by_counts_ribosomal', 'total_counts_ribosomal', 'log10_total_counts_ribosomal', 'pct_counts_ribosomal', 'pct_counts_in_top_50_features_ribosomal', 'pct_counts_in_top_100_features_ribosomal', 'pct_counts_in_top_200_features_ribosomal', 'pct_counts_in_top_500_features_ribosomal', 'size_factor', 'cellassign_cluster_broad', 'cellassign_cluster_specific', 'B.cells..broad.', 'T.cells..broad.', 'Monocyte.Macrophage..broad.', 'Epithelial.cells..broad.', 'Ovarian.stromal.cells..broad.', 'Ovarian.myofibroblast..broad.', 'Vascular.smooth.muscle.cells..broad.', 'Endothelial.cells..broad.', 'other..broad.', 'B.cells', 'CD4.T.cells', 'Cytotoxic.T.cells', 'Monocyte.Macrophage', 'Epithelial.cells', 'Ovarian.stromal.cells', 'Ovarian.myofibroblast', 'Vascular.smooth.muscle.cells', 'Endothelial.cells', 'other', 'celltype', 'G1', 'S', 'G2M', 'Cell_Cycle', 'epithelial_seurat_cluster', 'epithelial_seurat_0.2_cluster', 'epithelial_phenograph_cluster', 'epithelial_sc3_cluster', 'epithelial_SC3_cluster', 'epithelial_cluster', 'all_seurat_cluster', 'all_seurat_0.8_cluster', 'all_seurat_1.2_cluster', 'all_sc3_cluster', 'all_SC3_cluster', 'all_cluster', 'all_subset_seurat_cluster', 'all_subset_seurat_0.8_cluster', 'all_subset_seurat_1.2_cluster', 'all_subset_cluster'
    var: 'ID', 'is_feature_control', 'is_feature_control_mitochondrial', 'is_feature_control_ribosomal', 'mean_counts', 'log10_mean_counts', 'n_cells_by_counts', 'pct_dropout_by_counts', 'total_counts', 'log10_total_counts'
    uns: 'log.exprs.offset'
    obsm: 'X_pca', 'X_tsne', 'X_umap'
    layers: 'logcounts'
```

Example 53 (python):
```python
hgsc_bdata = hgsc_adata[:, hgsc_celltype_markers.index].copy()
```

Example 54 (python):
```python
hgsc_bdata = hgsc_adata[:, hgsc_celltype_markers.index].copy()
```

Example 55 (unknown):
```unknown
scvi.external.CellAssign.setup_anndata(hgsc_bdata, "size_factor")
```

Example 56 (unknown):
```unknown
scvi.external.CellAssign.setup_anndata(hgsc_bdata, "size_factor")
```

Example 57 (unknown):
```unknown
hgsc_model = CellAssign(hgsc_bdata, hgsc_celltype_markers)
hgsc_model.train()
```

Example 58 (unknown):
```unknown
hgsc_model = CellAssign(hgsc_bdata, hgsc_celltype_markers)
hgsc_model.train()
```

Example 59 (unknown):
```unknown
hgsc_model.history["elbo_validation"].plot()
```

Example 60 (unknown):
```unknown
hgsc_model.history["elbo_validation"].plot()
```

Example 61 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 62 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 63 (unknown):
```unknown
predictions_hgsc = hgsc_model.predict()
```

Example 64 (unknown):
```unknown
predictions_hgsc = hgsc_model.predict()
```

Example 65 (unknown):
```unknown
predictions.head()
```

Example 66 (unknown):
```unknown
predictions.head()
```

Example 67 (python):
```python
sns.clustermap(predictions_hgsc, cmap="viridis")
```

Example 68 (python):
```python
sns.clustermap(predictions_hgsc, cmap="viridis")
```

Example 69 (python):
```python
<seaborn.matrix.ClusterGrid at 0x7445b35ea4e0>
```

Example 70 (python):
```python
<seaborn.matrix.ClusterGrid at 0x7445b35ea4e0>
```

Example 71 (python):
```python
hgsc_bdata.obs["cellassign_predictions"] = predictions_hgsc.idxmax(axis=1).values
```

Example 72 (python):
```python
hgsc_bdata.obs["cellassign_predictions"] = predictions_hgsc.idxmax(axis=1).values
```

Example 73 (python):
```python
sc.pl.umap(
    hgsc_bdata,
    color=["celltype", "cellassign_predictions"],
    ncols=1,
    frameon=False,
)
```

Example 74 (python):
```python
sc.pl.umap(
    hgsc_bdata,
    color=["celltype", "cellassign_predictions"],
    ncols=1,
    frameon=False,
)
```

Example 75 (python):
```python
df = hgsc_bdata.obs
confusion_matrix = pd.crosstab(
    df["cellassign_predictions"],
    df["celltype"],
    rownames=["cellassign_predictions"],
    colnames=["Original predictions"],
)
confusion_matrix /= confusion_matrix.sum(1).ravel().reshape(-1, 1)
fig, ax = plt.subplots(figsize=(5, 4))
sns.heatmap(
    confusion_matrix,
    cmap=sns.diverging_palette(245, 320, s=60, as_cmap=True),
    ax=ax,
    square=True,
    cbar_kws={"shrink": 0.4, "aspect": 12},
)
```

Example 76 (python):
```python
df = hgsc_bdata.obs
confusion_matrix = pd.crosstab(
    df["cellassign_predictions"],
    df["celltype"],
    rownames=["cellassign_predictions"],
    colnames=["Original predictions"],
)
confusion_matrix /= confusion_matrix.sum(1).ravel().reshape(-1, 1)
fig, ax = plt.subplots(figsize=(5, 4))
sns.heatmap(
    confusion_matrix,
    cmap=sns.diverging_palette(245, 320, s=60, as_cmap=True),
    ax=ax,
    square=True,
    cbar_kws={"shrink": 0.4, "aspect": 12},
)
```

Example 77 (unknown):
```unknown
<Axes: xlabel='Original predictions', ylabel='cellassign_predictions'>
```

Example 78 (unknown):
```unknown
<Axes: xlabel='Original predictions', ylabel='cellassign_predictions'>
```

---

## scRNA-seq — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/index_scrna.html

**Contents:**
- scRNA-seq
- scRNA-seq#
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

Data loading and preparation

Atlas-level integration of lung data

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## MrVI Quick Start Tutorial — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/MrVI_tutorial.html

**Contents:**
- MrVI Quick Start Tutorial
- Contents
- MrVI Quick Start Tutorial#
- Preprocessing and model fitting#
- Visualize cell embeddings and sample distances#
- Differential expression and differential abundance analysis#

MrVI (Multi-resolution Variational Inference) is a model for analyzing multi-sample single-cell RNA-seq data. This tutorial will guide you through the main features of MrVI. MrVI is particularly suited for single-cell RNA sequencing datasets with comparable observations across many samples. By comparable, we mean observations derived from the same tissue or from the same cell line. This ensures that MrVI can provide accurate, single-cell-resolution estimates.

For general pre-processing for various datatypes used by scvi-tools models, see the preprocessing tutorial.

For this tutorial, we will use a subset of the COVID-19 single-cell RNA dataset from Stephenson et al. 2021 (Nature Medicine, https://doi.org/10.1038/s41591-021-01329-2) for the purpose of demonstrating the functionality of MrVI. Specifically, this subset includes PBMCs from 16 donors in the Newcastle cohort (one of the sites comprising the dataset), randomly subsetted to 30,000 cells.

Before training, we need to specify which covariates in obs should be used as target (sample_key) and nuisance variables (batch_key). In this tutorial, we will use donor IDs (patient_id) as the target variable, and leave the batch variable empty since the data is already subsetted to the Newcastle cohort (denoted in Site).

Otherwise, we will focus on the following obs keys for the analysis:

initial_clustering: coarse cell-type annotations from the original study.

Status: whether the donor had COVID-19 or was healthy.

Days_from_onset: how many days it had been since the onset of symptoms before the sample was taken.

We will initialize the MRVI model with its “pytorch” backend. A JAX backend version can be also be used using backend=”jax”.

Once trained, we can plot the ELBO of the model to check if the model has converged.

The latent representations of the cells can also be accessed and visualized using the get_latent_representation method. MrVI learns two latent representations: u and z. u is designed to capture broad cell states invariant to sample and nuisance covariates, while z augments u with sample-specific effects but remains corrected for nuisance covariate effects.

Sample distances can be computed using the get_local_sample_distances method, which characterizes sample relationships for any cell in the dataset. This method can return cell-specific distances (keep_cell=True), as well as averaged distances within cell subpopulations, characterized by the groupby argument. Specifying keep_cell=False will ensure that cell-specific distances are not returned, which can reduce the memory footprint of the returned object in the case where many samples are present.

The following cell provides useful utility functions to perform hierarchical clustering based on sample distances, as well as to extract sample metadata of interest to visualize the distance matrices

In this section of the tutorial, we will explore how to compute differential expression (DE) estimates that are linked to specific covariates of interest at the sample level. For a list of target covariates, MrVI will return covariate-specific effect sizes and p-values for each cell. This allows for a detailed analysis of how different covariates influence gene expression across different cell types. Additionally, you can visualize a summary of the overall effect size of a covariate, which helps in understanding the magnitude of the estimated latent effects of each covariate on the gene expression.

For the cell types with large effect sizes corresponding to the COVID status, we can look into which genes had the highest average LFCs.

Next, we will demonstrate how MrVI can be used to estimate local, covariate-linked differential abundance (DA) in single-cell data. Provided with sample-level target covariates, MrVI will return log likelihood values corresponding cell state abundance for each covariate. Differential abundance refers to the change in cellular composition correlated with target covariates, in this case, cellular composition defined over the u space.

We can take the difference between the log likelihood values to get a log likelihood ratio between two sample covariate groups. In this case, a positive value corresponds to an enrichment of a certain cell state for donors with COVID. We see that B cells, despite being low for DE attributed to COVID, are enriched in COVID patients.

Atlas-level integration of lung data

Benchmarking the scANVI fix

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

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
from scvi.external import MRVI

scvi.settings.seed = 0  # optional: ensures reproducibility
print("Last run with scvi-tools version:", scvi.__version__)
save_dir = tempfile.TemporaryDirectory()
```

Example 4 (python):
```python
import os
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
from scvi.external import MRVI

scvi.settings.seed = 0  # optional: ensures reproducibility
print("Last run with scvi-tools version:", scvi.__version__)
save_dir = tempfile.TemporaryDirectory()
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
```

Example 6 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
```

Example 7 (python):
```python
# import inspect
# print(inspect.getsource(MRVI))
```

Example 8 (python):
```python
# import inspect
# print(inspect.getsource(MRVI))
```

Example 9 (python):
```python
adata_path = os.path.join(save_dir.name, "haniffa_tutorial_subset.h5ad")

adata = sc.read(adata_path, backup_url="https://figshare.com/ndownloader/files/46017615")
sc.pp.highly_variable_genes(
    adata, n_top_genes=10000, inplace=True, subset=True, flavor="seurat_v3"
)
adata
```

Example 10 (python):
```python
adata_path = os.path.join(save_dir.name, "haniffa_tutorial_subset.h5ad")

adata = sc.read(adata_path, backup_url="https://figshare.com/ndownloader/files/46017615")
sc.pp.highly_variable_genes(
    adata, n_top_genes=10000, inplace=True, subset=True, flavor="seurat_v3"
)
adata
```

Example 11 (unknown):
```unknown
AnnData object with n_obs × n_vars = 30000 × 10000
    obs: 'sample_id', 'n_genes', 'n_genes_by_counts', 'total_counts', 'total_counts_mt', 'pct_counts_mt', 'full_clustering', 'initial_clustering', 'Resample', 'Collection_Day', 'Sex', 'Age_interval', 'Swab_result', 'Status', 'Smoker', 'Status_on_day_collection', 'Status_on_day_collection_summary', 'Days_from_onset', 'Site', 'time_after_LPS', 'Worst_Clinical_Status', 'Outcome', 'patient_id', 'age_int'
    var: 'feature_types', 'n_cells', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
    uns: 'hvg'
```

Example 12 (unknown):
```unknown
AnnData object with n_obs × n_vars = 30000 × 10000
    obs: 'sample_id', 'n_genes', 'n_genes_by_counts', 'total_counts', 'total_counts_mt', 'pct_counts_mt', 'full_clustering', 'initial_clustering', 'Resample', 'Collection_Day', 'Sex', 'Age_interval', 'Swab_result', 'Status', 'Smoker', 'Status_on_day_collection', 'Status_on_day_collection_summary', 'Days_from_onset', 'Site', 'time_after_LPS', 'Worst_Clinical_Status', 'Outcome', 'patient_id', 'age_int'
    var: 'feature_types', 'n_cells', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
    uns: 'hvg'
```

Example 13 (unknown):
```unknown
initial_clustering
```

Example 14 (unknown):
```unknown
Days_from_onset
```

Example 15 (python):
```python
sample_key = "patient_id"  # target covariate
# batch_key="Site"  # nuisance variable identifier
MRVI.setup_anndata(adata, sample_key=sample_key, backend="torch")
```

Example 16 (python):
```python
sample_key = "patient_id"  # target covariate
# batch_key="Site"  # nuisance variable identifier
MRVI.setup_anndata(adata, sample_key=sample_key, backend="torch")
```

Example 17 (python):
```python
model = MRVI(adata, backend="torch")
model.train(max_epochs=400)
```

Example 18 (python):
```python
model = MRVI(adata, backend="torch")
model.train(max_epochs=400)
```

Example 19 (python):
```python
plt.plot(model.history["elbo_validation"].iloc[5:])
plt.xlabel("Epoch")
plt.ylabel("Validation ELBO")
plt.show()
```

Example 20 (python):
```python
plt.plot(model.history["elbo_validation"].iloc[5:])
plt.xlabel("Epoch")
plt.ylabel("Validation ELBO")
plt.show()
```

Example 21 (python):
```python
plt.plot(model.history["elbo_train"])
plt.xlabel("Epoch")
plt.ylabel("Training ELBO")
plt.show()
```

Example 22 (python):
```python
plt.plot(model.history["elbo_train"])
plt.xlabel("Epoch")
plt.ylabel("Training ELBO")
plt.show()
```

Example 23 (unknown):
```unknown
get_latent_representation
```

Example 24 (python):
```python
u = model.get_latent_representation()
adata.obsm["u"] = u
sc.pp.neighbors(adata, use_rep="u")
sc.tl.umap(adata, min_dist=0.3)
```

Example 25 (python):
```python
u = model.get_latent_representation()
adata.obsm["u"] = u
sc.pp.neighbors(adata, use_rep="u")
sc.tl.umap(adata, min_dist=0.3)
```

Example 26 (python):
```python
sc.pl.umap(
    adata,
    color=["initial_clustering", "Status"],
    frameon=False,
    ncols=1,
)
```

Example 27 (python):
```python
sc.pl.umap(
    adata,
    color=["initial_clustering", "Status"],
    frameon=False,
    ncols=1,
)
```

Example 28 (unknown):
```unknown
get_local_sample_distances
```

Example 29 (unknown):
```unknown
keep_cell=True
```

Example 30 (unknown):
```unknown
keep_cell=False
```

Example 31 (unknown):
```unknown
dists = model.get_local_sample_distances(
    keep_cell=False, groupby="initial_clustering", batch_size=32
)
d1 = dists.loc[{"initial_clustering_name": "CD16"}].initial_clustering
```

Example 32 (unknown):
```unknown
dists = model.get_local_sample_distances(
    keep_cell=False, groupby="initial_clustering", batch_size=32
)
d1 = dists.loc[{"initial_clustering_name": "CD16"}].initial_clustering
```

Example 33 (python):
```python
from matplotlib.colors import to_hex
from scipy.cluster.hierarchy import linkage, optimal_leaf_ordering
from scipy.spatial.distance import squareform


def get_sample_colors():
    cmap = sns.color_palette("viridis", as_cmap=True)

    def get_onset_colors(x):
        if x == "Healthy":
            return to_hex(np.array([0.5, 0.5, 0.5, 1.0]))
        else:
            x_ = int(x) / 30.0
            return to_hex(cmap(x_))

    covid_map = {
        "Covid": "red",
        "Healthy": "green",
    }
    sample_info = model.sample_info.set_index("sample_id")
    covid_colors = sample_info.Status.map(covid_map).values
    onset_colors = sample_info.Days_from_onset.map(get_onset_colors)
    colors = pd.DataFrame(
        {
            "covid": covid_colors,
            "onset": onset_colors,
        }
    )
    return colors


def get_dendrogram(dists):
    ds = squareform(dists)
    Z = linkage(ds, method="ward")
    Z = optimal_leaf_ordering(Z, ds)
    return Z
```

Example 34 (python):
```python
from matplotlib.colors import to_hex
from scipy.cluster.hierarchy import linkage, optimal_leaf_ordering
from scipy.spatial.distance import squareform


def get_sample_colors():
    cmap = sns.color_palette("viridis", as_cmap=True)

    def get_onset_colors(x):
        if x == "Healthy":
            return to_hex(np.array([0.5, 0.5, 0.5, 1.0]))
        else:
            x_ = int(x) / 30.0
            return to_hex(cmap(x_))

    covid_map = {
        "Covid": "red",
        "Healthy": "green",
    }
    sample_info = model.sample_info.set_index("sample_id")
    covid_colors = sample_info.Status.map(covid_map).values
    onset_colors = sample_info.Days_from_onset.map(get_onset_colors)
    colors = pd.DataFrame(
        {
            "covid": covid_colors,
            "onset": onset_colors,
        }
    )
    return colors


def get_dendrogram(dists):
    ds = squareform(dists)
    Z = linkage(ds, method="ward")
    Z = optimal_leaf_ordering(Z, ds)
    return Z
```

Example 35 (python):
```python
Z = get_dendrogram(d1)
colors = get_sample_colors()

sns.clustermap(
    d1.to_pandas(),
    row_linkage=Z,
    col_linkage=Z,
    xticklabels=False,
    yticklabels=False,
    row_colors=colors,
)
```

Example 36 (python):
```python
Z = get_dendrogram(d1)
colors = get_sample_colors()

sns.clustermap(
    d1.to_pandas(),
    row_linkage=Z,
    col_linkage=Z,
    xticklabels=False,
    yticklabels=False,
    row_colors=colors,
)
```

Example 37 (python):
```python
<seaborn.matrix.ClusterGrid at 0x79170411a240>
```

Example 38 (python):
```python
<seaborn.matrix.ClusterGrid at 0x79170411a240>
```

Example 39 (unknown):
```unknown
sample_cov_keys = ["Status"]  # Replace with your sample covariate of interest
model.sample_info["Status"] = model.sample_info["Status"].cat.reorder_categories(
    ["Healthy", "Covid"]
)  # Reorder categories such that the coefficient corresponds to Covid
de_res = model.differential_expression(
    sample_cov_keys=sample_cov_keys,
    store_lfc=True,
)
```

Example 40 (unknown):
```unknown
sample_cov_keys = ["Status"]  # Replace with your sample covariate of interest
model.sample_info["Status"] = model.sample_info["Status"].cat.reorder_categories(
    ["Healthy", "Covid"]
)  # Reorder categories such that the coefficient corresponds to Covid
de_res = model.differential_expression(
    sample_cov_keys=sample_cov_keys,
    store_lfc=True,
)
```

Example 41 (python):
```python
adata.obs["Covid_DE_eff_size"] = de_res.effect_size.sel(covariate="Status_Covid").values
sc.pl.umap(
    adata,
    color=["initial_clustering", "Covid_DE_eff_size"],
    frameon=False,
    ncols=1,
    vmax=np.quantile(de_res.effect_size.values, 0.95),
    cmap="viridis",
)
```

Example 42 (python):
```python
adata.obs["Covid_DE_eff_size"] = de_res.effect_size.sel(covariate="Status_Covid").values
sc.pl.umap(
    adata,
    color=["initial_clustering", "Covid_DE_eff_size"],
    frameon=False,
    ncols=1,
    vmax=np.quantile(de_res.effect_size.values, 0.95),
    cmap="viridis",
)
```

Example 43 (python):
```python
cell_types = ["CD16", "DCs", "CD14"]
top_genes_per_cell_type = {}

for cell_type in cell_types:
    cell_idxs = adata[(adata.obs["initial_clustering"] == cell_type)].obs.index
    top_genes = set(
        de_res.sel(cell_name=cell_idxs, covariate="Status_Covid")
        .mean(dim="cell_name")
        .lfc.to_pandas()
        .abs()
        .nlargest(5)
        .index
    )
    top_genes_per_cell_type[cell_type] = top_genes

all_top_genes = list(set.union(*top_genes_per_cell_type.values()))

# Add B Cells for comparison
cell_types.append("B_cell")

avg_lfcs = []
for cell_type in cell_types:
    cell_idxs = adata[(adata.obs["initial_clustering"] == cell_type)].obs.index
    avg_lfcs.append(
        de_res.sel(cell_name=cell_idxs, gene=all_top_genes).mean(dim="cell_name").lfc.values
    )

heatmap_data = pd.DataFrame(
    np.concatenate(avg_lfcs, axis=0), index=cell_types, columns=all_top_genes
)

plt.figure(figsize=(10, 8))
sns.clustermap(heatmap_data, annot=True, cmap="viridis", fmt=".2f")
plt.title("Average LFCs attributed to Covid Status")
plt.xlabel("Cell Type")
plt.ylabel("Gene")
plt.show()
```

Example 44 (python):
```python
cell_types = ["CD16", "DCs", "CD14"]
top_genes_per_cell_type = {}

for cell_type in cell_types:
    cell_idxs = adata[(adata.obs["initial_clustering"] == cell_type)].obs.index
    top_genes = set(
        de_res.sel(cell_name=cell_idxs, covariate="Status_Covid")
        .mean(dim="cell_name")
        .lfc.to_pandas()
        .abs()
        .nlargest(5)
        .index
    )
    top_genes_per_cell_type[cell_type] = top_genes

all_top_genes = list(set.union(*top_genes_per_cell_type.values()))

# Add B Cells for comparison
cell_types.append("B_cell")

avg_lfcs = []
for cell_type in cell_types:
    cell_idxs = adata[(adata.obs["initial_clustering"] == cell_type)].obs.index
    avg_lfcs.append(
        de_res.sel(cell_name=cell_idxs, gene=all_top_genes).mean(dim="cell_name").lfc.values
    )

heatmap_data = pd.DataFrame(
    np.concatenate(avg_lfcs, axis=0), index=cell_types, columns=all_top_genes
)

plt.figure(figsize=(10, 8))
sns.clustermap(heatmap_data, annot=True, cmap="viridis", fmt=".2f")
plt.title("Average LFCs attributed to Covid Status")
plt.xlabel("Cell Type")
plt.ylabel("Gene")
plt.show()
```

Example 45 (unknown):
```unknown
<Figure size 1000x800 with 0 Axes>
```

Example 46 (unknown):
```unknown
<Figure size 1000x800 with 0 Axes>
```

Example 47 (unknown):
```unknown
da_res = model.differential_abundance(sample_cov_keys=sample_cov_keys)
covid_log_probs = da_res.Status_log_probs.loc[{"Status": "Covid"}]
healthy_log_probs = da_res.Status_log_probs.loc[{"Status": "Healthy"}]
covid_healthy_log_prob_ratio = covid_log_probs - healthy_log_probs
```

Example 48 (unknown):
```unknown
da_res = model.differential_abundance(sample_cov_keys=sample_cov_keys)
covid_log_probs = da_res.Status_log_probs.loc[{"Status": "Covid"}]
healthy_log_probs = da_res.Status_log_probs.loc[{"Status": "Healthy"}]
covid_healthy_log_prob_ratio = covid_log_probs - healthy_log_probs
```

Example 49 (python):
```python
adata.obs["Covid_DA_lfc"] = covid_healthy_log_prob_ratio.values
sc.pl.umap(
    adata,
    color=["initial_clustering", "Covid_DA_lfc"],
    frameon=False,
    ncols=1,
    vmin=-1,
    vmax=1,
    cmap="coolwarm",
)
```

Example 50 (python):
```python
adata.obs["Covid_DA_lfc"] = covid_healthy_log_prob_ratio.values
sc.pl.umap(
    adata,
    color=["initial_clustering", "Covid_DA_lfc"],
    frameon=False,
    ncols=1,
    vmin=-1,
    vmax=1,
    cmap="coolwarm",
)
```

---

## MrVI analysis over Tahoe100M cells dataset — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/Tahoe100_mrVI.html

**Contents:**
- MrVI analysis over Tahoe100M cells dataset
- Contents
- MrVI analysis over Tahoe100M cells dataset#
- Get the data#
  - Init the model#
- Train mrVI#
- Visualize cell embeddings and sample distances#
- Train regular SCVI model for comparison#
- Compare results#

MrVI (Multi-resolution Variational Inference) is a model for analyzing multi-sample single-cell RNA-seq data. This tutorial show how to do run MrVI in PyTorch version over the Tahoe100M cells dataset and perform basic analysis.

We start by downloading the model from its hub in order to use its metadata Note that the model is very large therefore it will take time to being download.

We use a subset of data, show the plates stratification and perform HVG filtering following by merging the metadata and split to train and test

We will initialize the MRVI model with its “pytorch” backend. A JAX backend version can be also be used using backend=”jax”.

The latent representations of the cells can also be accessed and visualized using the get_latent_representation method. MrVI learns two latent representations: u and z. u is designed to capture broad cell states invariant to sample and nuisance covariates, while z augments u with sample-specific effects but remains corrected for nuisance covariate effects.

Variational inference for RNA velocity with VeloVI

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
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import scvi.hub
import seaborn as sns
import torch
from scvi.external import MRVI

run_autotune = False
```

Example 4 (python):
```python
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import scvi.hub
import seaborn as sns
import torch
from scvi.external import MRVI

run_autotune = False
```

Example 5 (python):
```python
# import inspect
# print(inspect.getsource(MRVI))
```

Example 6 (python):
```python
# import inspect
# print(inspect.getsource(MRVI))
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
Last run with scvi-tools version: 1.3.3
```

Example 10 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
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

Example 13 (python):
```python
pd.set_option("display.max_rows", 50)
pd.set_option("display.max_columns", 50)
pd.set_option("display.width", 1000)
```

Example 14 (python):
```python
pd.set_option("display.max_rows", 50)
pd.set_option("display.max_columns", 50)
pd.set_option("display.width", 1000)
```

Example 15 (unknown):
```unknown
# get the hub data
tahoe_hubmodel = scvi.hub.HubModel.pull_from_huggingface_hub(
    repo_name="vevotx/Tahoe-100M-SCVI-v1", cache_dir="."
)
```

Example 16 (unknown):
```unknown
# get the hub data
tahoe_hubmodel = scvi.hub.HubModel.pull_from_huggingface_hub(
    repo_name="vevotx/Tahoe-100M-SCVI-v1", cache_dir="."
)
```

Example 17 (python):
```python
tahoe_hubmodel.model.adata.obs.head()
```

Example 18 (python):
```python
tahoe_hubmodel.model.adata.obs.head()
```

Example 19 (unknown):
```unknown
INFO     Loading model...                                                                                          
INFO     File ./models--vevotx--Tahoe-100M-SCVI-v1/snapshots/b5283a73fbbed812a95264ace360da538b20af89/model.pt     
         already downloaded
```

Example 20 (unknown):
```unknown
INFO     Loading model...                                                                                          
INFO     File ./models--vevotx--Tahoe-100M-SCVI-v1/snapshots/b5283a73fbbed812a95264ace360da538b20af89/model.pt     
         already downloaded
```

Example 21 (python):
```python
# Load Cell Line Metadata
cell_lines = pd.read_csv(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/cell_line_metadata.h5ad"
)
cell_lines.head()
```

Example 22 (python):
```python
# Load Cell Line Metadata
cell_lines = pd.read_csv(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/cell_line_metadata.h5ad"
)
cell_lines.head()
```

Example 23 (python):
```python
# Load the .h5ad file
adata = sc.read_h5ad(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_100000_rand.h5ad"
)
adata.obs.head()
```

Example 24 (python):
```python
# Load the .h5ad file
adata = sc.read_h5ad(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_100000_rand.h5ad"
)
adata.obs.head()
```

Example 25 (python):
```python
adata.obs.plate.value_counts()
```

Example 26 (python):
```python
adata.obs.plate.value_counts()
```

Example 27 (unknown):
```unknown
plate
plate4    28225
plate8    28225
plate3    28224
plate7    15326
Name: count, dtype: int64
```

Example 28 (unknown):
```unknown
plate
plate4    28225
plate8    28225
plate3    28224
plate7    15326
Name: count, dtype: int64
```

Example 29 (python):
```python
# HVG filtering
sc.pp.highly_variable_genes(
    adata, n_top_genes=15000, inplace=True, subset=True, flavor="seurat_v3", batch_key="plate"
)
adata
```

Example 30 (python):
```python
# HVG filtering
sc.pp.highly_variable_genes(
    adata, n_top_genes=15000, inplace=True, subset=True, flavor="seurat_v3", batch_key="plate"
)
adata
```

Example 31 (unknown):
```unknown
AnnData object with n_obs × n_vars = 100000 × 15000
    obs: 'drug', 'sample', 'BARCODE_SUB_LIB_ID', 'cell_line_id', 'moa-fine', 'canonical_smiles', 'pubchem_cid', 'plate', 'mean_gene_count', 'mean_tscp_count', 'mean_mread_count', 'mean_pcnt_mito', 'drugname_drugconc', 'targets', 'moa-broad', 'human-approved', 'clinical-trials', 'gpt-notes-approval'
    var: 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'hvg'
```

Example 32 (unknown):
```unknown
AnnData object with n_obs × n_vars = 100000 × 15000
    obs: 'drug', 'sample', 'BARCODE_SUB_LIB_ID', 'cell_line_id', 'moa-fine', 'canonical_smiles', 'pubchem_cid', 'plate', 'mean_gene_count', 'mean_tscp_count', 'mean_mread_count', 'mean_pcnt_mito', 'drugname_drugconc', 'targets', 'moa-broad', 'human-approved', 'clinical-trials', 'gpt-notes-approval'
    var: 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'hvg'
```

Example 33 (python):
```python
# merge metadata
adata.obs = adata.obs.merge(
    tahoe_hubmodel.model.adata.obs[
        [
            "Cell_Name_Vevo",
            "dataset",
            "phase",
            "observed_lib_size",
            "S_score",
            "G2M_score",
            "sublibrary",
        ]
    ],
    how="left",
    left_on="BARCODE_SUB_LIB_ID",
    right_index=True,
)
```

Example 34 (python):
```python
# merge metadata
adata.obs = adata.obs.merge(
    tahoe_hubmodel.model.adata.obs[
        [
            "Cell_Name_Vevo",
            "dataset",
            "phase",
            "observed_lib_size",
            "S_score",
            "G2M_score",
            "sublibrary",
        ]
    ],
    how="left",
    left_on="BARCODE_SUB_LIB_ID",
    right_index=True,
)
```

Example 35 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 36 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 37 (python):
```python
from sklearn.model_selection import train_test_split

train_ind, valid_ind = train_test_split(
    adata.obs.plate.index.astype(int), test_size=0.9, stratify=adata.obs.plate
)
```

Example 38 (python):
```python
from sklearn.model_selection import train_test_split

train_ind, valid_ind = train_test_split(
    adata.obs.plate.index.astype(int), test_size=0.9, stratify=adata.obs.plate
)
```

Example 39 (python):
```python
sample_key = "sample"  # target covariate sample/cell_line_id
batch_key = "plate"  # nuisance variable identifier
MRVI.setup_anndata(
    adata, sample_key=sample_key, batch_key=batch_key, layer="counts", backend="torch"
)
```

Example 40 (python):
```python
sample_key = "sample"  # target covariate sample/cell_line_id
batch_key = "plate"  # nuisance variable identifier
MRVI.setup_anndata(
    adata, sample_key=sample_key, batch_key=batch_key, layer="counts", backend="torch"
)
```

Example 41 (python):
```python
import gc
import time

gc.collect()
start = time.time()
model = MRVI(adata, backend="torch")
model.train(
    max_epochs=400,
    early_stopping=True,
    plan_kwargs={"lr": 1e-3, "n_epochs_kl_warmup": 40},
    batch_size=512,
    early_stopping_patience=5,
    check_val_every_n_epoch=1,
    datasplitter_kwargs={"external_indexing": [np.array(train_ind), np.array(valid_ind)]},
)
end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
```

Example 42 (python):
```python
import gc
import time

gc.collect()
start = time.time()
model = MRVI(adata, backend="torch")
model.train(
    max_epochs=400,
    early_stopping=True,
    plan_kwargs={"lr": 1e-3, "n_epochs_kl_warmup": 40},
    batch_size=512,
    early_stopping_patience=5,
    check_val_every_n_epoch=1,
    datasplitter_kwargs={"external_indexing": [np.array(train_ind), np.array(valid_ind)]},
)
end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
```

Example 43 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 5 records. Best score: 1306.802. Signaling Trainer to stop.
Elapsed time: 340.90 seconds
```

Example 44 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 5 records. Best score: 1306.802. Signaling Trainer to stop.
Elapsed time: 340.90 seconds
```

Example 45 (unknown):
```unknown
Index([12671, 38287, 63621, 80870,  1403, 26510, 88553, 19564, 38816, 33316,
       ...
       41111, 87852, 54111, 79936, 61032,  1657, 72773, 28364, 96382, 16134], dtype='int64', length=10000)
```

Example 46 (unknown):
```unknown
Index([12671, 38287, 63621, 80870,  1403, 26510, 88553, 19564, 38816, 33316,
       ...
       41111, 87852, 54111, 79936, 61032,  1657, 72773, 28364, 96382, 16134], dtype='int64', length=10000)
```

Example 47 (unknown):
```unknown
Index([37550, 90863, 33241, 24035, 10737, 21757, 92804, 99954, 43105, 33898,
       ...
       74013, 65779, 83502, 95378,  2676, 88516, 70633, 13290, 17217,  2395], dtype='int64', length=90000)
```

Example 48 (unknown):
```unknown
Index([37550, 90863, 33241, 24035, 10737, 21757, 92804, 99954, 43105, 33898,
       ...
       74013, 65779, 83502, 95378,  2676, 88516, 70633, 13290, 17217,  2395], dtype='int64', length=90000)
```

Example 49 (python):
```python
plt.plot(model.history["elbo_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation ELBO")
plt.show()
```

Example 50 (python):
```python
plt.plot(model.history["elbo_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation ELBO")
plt.show()
```

Example 51 (python):
```python
plt.plot(model.history["reconstruction_loss_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation reconstruction_loss")
plt.show()
```

Example 52 (python):
```python
plt.plot(model.history["reconstruction_loss_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation reconstruction_loss")
plt.show()
```

Example 53 (python):
```python
plt.plot(model.history["kl_local_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation KL")
plt.show()
```

Example 54 (python):
```python
plt.plot(model.history["kl_local_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation KL")
plt.show()
```

Example 55 (python):
```python
plt.plot(model.history["elbo_train"])
plt.xlabel("Epoch")
plt.ylabel("Training ELBO")
plt.show()
```

Example 56 (python):
```python
plt.plot(model.history["elbo_train"])
plt.xlabel("Epoch")
plt.ylabel("Training ELBO")
plt.show()
```

Example 57 (python):
```python
plt.plot(model.history["kl_local_train"])
plt.xlabel("Epoch")
plt.ylabel("Training KL")
plt.show()
```

Example 58 (python):
```python
plt.plot(model.history["kl_local_train"])
plt.xlabel("Epoch")
plt.ylabel("Training KL")
plt.show()
```

Example 59 (python):
```python
# run PCA then generate UMAP plots
sc.tl.pca(adata)
sc.pp.neighbors(adata, n_pcs=50, n_neighbors=50)
sc.tl.umap(adata, min_dist=0.1)
```

Example 60 (python):
```python
# run PCA then generate UMAP plots
sc.tl.pca(adata)
sc.pp.neighbors(adata, n_pcs=50, n_neighbors=50)
sc.tl.umap(adata, min_dist=0.1)
```

Example 61 (python):
```python
sc.pl.umap(
    adata,
    color=["plate", "cell_line_id"],
    ncols=2,
    frameon=False,
)
```

Example 62 (python):
```python
sc.pl.umap(
    adata,
    color=["plate", "cell_line_id"],
    ncols=2,
    frameon=False,
)
```

Example 63 (python):
```python
u = model.get_latent_representation()
adata.obsm["X_mrVI_Torch"] = u
sc.pp.neighbors(adata, use_rep="X_mrVI_Torch")
sc.tl.umap(adata, min_dist=0.3)
```

Example 64 (python):
```python
u = model.get_latent_representation()
adata.obsm["X_mrVI_Torch"] = u
sc.pp.neighbors(adata, use_rep="X_mrVI_Torch")
sc.tl.umap(adata, min_dist=0.3)
```

Example 65 (unknown):
```unknown
(100000, 10)
```

Example 66 (unknown):
```unknown
(100000, 10)
```

Example 67 (python):
```python
sc.pl.umap(
    adata,
    color=["plate", "cell_line_id"],
    frameon=False,
    ncols=2,
)
```

Example 68 (python):
```python
sc.pl.umap(
    adata,
    color=["plate", "cell_line_id"],
    frameon=False,
    ncols=2,
)
```

Example 69 (python):
```python
sc.pl.umap(
    adata,
    color=["moa-broad", "phase"],
    frameon=False,
    ncols=2,
)
```

Example 70 (python):
```python
sc.pl.umap(
    adata,
    color=["moa-broad", "phase"],
    frameon=False,
    ncols=2,
)
```

Example 71 (python):
```python
sc.pl.umap(
    adata,
    color=["observed_lib_size", "S_score", "G2M_score"],
    frameon=False,
    ncols=3,
)
```

Example 72 (python):
```python
sc.pl.umap(
    adata,
    color=["observed_lib_size", "S_score", "G2M_score"],
    frameon=False,
    ncols=3,
)
```

Example 73 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key=batch_key)
```

Example 74 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key=batch_key)
```

Example 75 (python):
```python
model_scvi = scvi.model.SCVI(adata)
```

Example 76 (python):
```python
model_scvi = scvi.model.SCVI(adata)
```

Example 77 (python):
```python
model_scvi.train(
    max_epochs=100,
    early_stopping=True,
    check_val_every_n_epoch=1,
    datasplitter_kwargs={"external_indexing": [np.array(train_ind), np.array(valid_ind)]},
)
```

Example 78 (python):
```python
model_scvi.train(
    max_epochs=100,
    early_stopping=True,
    check_val_every_n_epoch=1,
    datasplitter_kwargs={"external_indexing": [np.array(train_ind), np.array(valid_ind)]},
)
```

Example 79 (python):
```python
plt.plot(model_scvi.history["elbo_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation ELBO")
plt.show()
```

Example 80 (python):
```python
plt.plot(model_scvi.history["elbo_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation ELBO")
plt.show()
```

Example 81 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
latent = model_scvi.get_latent_representation()
adata.obsm[SCVI_LATENT_KEY] = latent
latent.shape
```

Example 82 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
latent = model_scvi.get_latent_representation()
adata.obsm[SCVI_LATENT_KEY] = latent
latent.shape
```

Example 83 (unknown):
```unknown
(100000, 10)
```

Example 84 (unknown):
```unknown
(100000, 10)
```

Example 85 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 86 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 87 (python):
```python
sc.pl.umap(
    adata,
    color=["plate", "cell_line_id"],
    title=["Plate ID SCVI", "Cell Line ID SCVI"],
    ncols=2,
    frameon=False,
)
```

Example 88 (python):
```python
sc.pl.umap(
    adata,
    color=["plate", "cell_line_id"],
    title=["Plate ID SCVI", "Cell Line ID SCVI"],
    ncols=2,
    frameon=False,
)
```

Example 89 (python):
```python
sc.pl.umap(
    adata,
    color=["moa-broad", "phase"],
    frameon=False,
    ncols=2,
)
```

Example 90 (python):
```python
sc.pl.umap(
    adata,
    color=["moa-broad", "phase"],
    frameon=False,
    ncols=2,
)
```

Example 91 (python):
```python
sc.pl.umap(
    adata,
    color=["observed_lib_size", "S_score", "G2M_score"],
    frameon=False,
    ncols=3,
)
```

Example 92 (python):
```python
sc.pl.umap(
    adata,
    color=["observed_lib_size", "S_score", "G2M_score"],
    frameon=False,
    ncols=3,
)
```

Example 93 (python):
```python
from scib_metrics.benchmark import BatchCorrection, Benchmarker, BioConservation
```

Example 94 (python):
```python
from scib_metrics.benchmark import BatchCorrection, Benchmarker, BioConservation
```

Example 95 (python):
```python
bm = Benchmarker(
    adata[list(np.random.choice(np.arange(adata.n_obs), size=1000, replace=False)), :],
    batch_key="plate",
    bio_conservation_metrics=BioConservation(
        isolated_labels=True,
        nmi_ari_cluster_labels_leiden=True,
        silhouette_label=True,
        clisi_knn=True,
        nmi_ari_cluster_labels_kmeans=True,
    ),
    batch_correction_metrics=BatchCorrection(
        bras=True,
        pcr_comparison=True,
        kbet_per_label=True,
        graph_connectivity=False,
        ilisi_knn=True,
    ),
    label_key="cell_line_id",
    embedding_obsm_keys=["X_pca", "X_scVI", "X_mrVI_Torch"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 96 (python):
```python
bm = Benchmarker(
    adata[list(np.random.choice(np.arange(adata.n_obs), size=1000, replace=False)), :],
    batch_key="plate",
    bio_conservation_metrics=BioConservation(
        isolated_labels=True,
        nmi_ari_cluster_labels_leiden=True,
        silhouette_label=True,
        clisi_knn=True,
        nmi_ari_cluster_labels_kmeans=True,
    ),
    batch_correction_metrics=BatchCorrection(
        bras=True,
        pcr_comparison=True,
        kbet_per_label=True,
        graph_connectivity=False,
        ilisi_knn=True,
    ),
    label_key="cell_line_id",
    embedding_obsm_keys=["X_pca", "X_scVI", "X_mrVI_Torch"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 97 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 98 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

---

## Decipher Quick Start Tutorial — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/decipher_tutorial.html

**Contents:**
- Decipher Quick Start Tutorial
- Contents
- Decipher Quick Start Tutorial#
- Preprocessing and model fitting#
- Visualize the latent representation#

Decipher is a model for jointly analyzing single-cell RNA-seq samples from distinct conditions (e.g. normal vs perturbed samples). This tutorial will guide you through the steps to use Decipher to analyze a dataset.

Note: This tutorial currently only features a basic Decipher model. A more fleshed out implemention aligned with the original implementation is currently in development and will be released soon along with updates to this tutorial.

For this tutorial, we will use a subset of the AML data from the Decipher preprint for the purpose of demonstrating how to use Decipher with scvi-tools.

Decipher does not require any additional covariates, and only optionally takes a layer indicating which layer of the AnnData object contains the raw count data.

Now we are ready to fit the model.

Now that we have confirmed the model has converged, we can visualize the latent representation.

Notably, Decipher has two latent representations: v and z. v is a 2-dimensional latent representation which is amenable to direct visualization, while z is a higher-dimensional latent representation which is designed to capture more refined cell state information such as transitional intermediates.

Integration of scRNA-seq data with substantial batch effects using sysVI

Variational inference for RNA velocity with VeloVI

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

import matplotlib.pyplot as plt
import scanpy as sc
import scvi
from scvi.external import Decipher

scvi.settings.seed = 0  # optional: ensures reproducibility
print("Last run with scvi-tools version:", scvi.__version__)
save_dir = tempfile.TemporaryDirectory()
```

Example 4 (python):
```python
import os
import tempfile

import matplotlib.pyplot as plt
import scanpy as sc
import scvi
from scvi.external import Decipher

scvi.settings.seed = 0  # optional: ensures reproducibility
print("Last run with scvi-tools version:", scvi.__version__)
save_dir = tempfile.TemporaryDirectory()
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.3.0
```

Example 6 (unknown):
```unknown
Last run with scvi-tools version: 1.3.0
```

Example 7 (python):
```python
adata_path = os.path.join(save_dir.name, "decipher_tutorial_data.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://github.com/azizilab/decipher_data/raw/refs/heads/main/data_decipher_tutorial.h5ad",
)
adata = adata[
    ~adata.obs["cell_type"].isin(["mep", "ery", "lympho"])
].copy()  # subset to only include relevant cell types

adata
```

Example 8 (python):
```python
adata_path = os.path.join(save_dir.name, "decipher_tutorial_data.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://github.com/azizilab/decipher_data/raw/refs/heads/main/data_decipher_tutorial.h5ad",
)
adata = adata[
    ~adata.obs["cell_type"].isin(["mep", "ery", "lympho"])
].copy()  # subset to only include relevant cell types

adata
```

Example 9 (unknown):
```unknown
AnnData object with n_obs × n_vars = 16627 × 3130
    obs: 'cell_type', 'origin', 'NPM1 mutation vs wild type'
    uns: 'color_palette', 'decipher'
    obsm: 'X_pca', 'X_tsne', 'decipher_v', 'decipher_z'
    varm: 'PCs'
    obsp: 'connectivities', 'distances'
```

Example 10 (unknown):
```unknown
AnnData object with n_obs × n_vars = 16627 × 3130
    obs: 'cell_type', 'origin', 'NPM1 mutation vs wild type'
    uns: 'color_palette', 'decipher'
    obsm: 'X_pca', 'X_tsne', 'decipher_v', 'decipher_z'
    varm: 'PCs'
    obsp: 'connectivities', 'distances'
```

Example 11 (python):
```python
Decipher.setup_anndata(adata)
```

Example 12 (python):
```python
Decipher.setup_anndata(adata)
```

Example 13 (python):
```python
model = Decipher(adata)
model.train(
    max_epochs=100,
    batch_size=64,
    early_stopping=True,
    early_stopping_patience=10,
)
```

Example 14 (python):
```python
model = Decipher(adata)
model.train(
    max_epochs=100,
    batch_size=64,
    early_stopping=True,
    early_stopping_patience=10,
)
```

Example 15 (unknown):
```unknown
Monitored metric nll_validation did not improve in the last 10 records. Best score: 3489.798. Signaling Trainer to stop.
```

Example 16 (unknown):
```unknown
Monitored metric nll_validation did not improve in the last 10 records. Best score: 3489.798. Signaling Trainer to stop.
```

Example 17 (python):
```python
# save load functionality
save_path = f"./_decipher_models/test_notebook_model_{scvi.settings.seed}"
model.save(save_path, overwrite=True)
model = Decipher.load(save_path, adata)
```

Example 18 (python):
```python
# save load functionality
save_path = f"./_decipher_models/test_notebook_model_{scvi.settings.seed}"
model.save(save_path, overwrite=True)
model = Decipher.load(save_path, adata)
```

Example 19 (unknown):
```unknown
INFO     File ./_decipher_models/test_notebook_model_0/model.pt already downloaded
```

Example 20 (unknown):
```unknown
INFO     File ./_decipher_models/test_notebook_model_0/model.pt already downloaded
```

Example 21 (python):
```python
# Plot training and validation ELBO history
plt.figure(figsize=(10, 6))
plt.plot(model.history_["elbo_train"][5:], label="Training ELBO")
plt.plot(model.history_["elbo_validation"][5:], label="Validation ELBO")
plt.plot(model.history_["nll_validation"][5:], label="Validation NLL")
plt.xlabel("Epoch")
plt.ylabel("ELBO")
plt.title("Training and Validation ELBO History")
plt.legend()
plt.grid(True)
plt.show()
```

Example 22 (python):
```python
# Plot training and validation ELBO history
plt.figure(figsize=(10, 6))
plt.plot(model.history_["elbo_train"][5:], label="Training ELBO")
plt.plot(model.history_["elbo_validation"][5:], label="Validation ELBO")
plt.plot(model.history_["nll_validation"][5:], label="Validation NLL")
plt.xlabel("Epoch")
plt.ylabel("ELBO")
plt.title("Training and Validation ELBO History")
plt.legend()
plt.grid(True)
plt.show()
```

Example 23 (python):
```python
v = model.get_latent_representation()
# Plot v and color by cell type
cell_type_mapping = adata.obs["cell_type"].astype("category").cat
plt.figure(figsize=(10, 8))
scatter = plt.scatter(v[:, 0], v[:, 1], c=cell_type_mapping.codes, cmap="tab10", alpha=0.7, s=3)

plt.legend(
    scatter.legend_elements()[0],
    cell_type_mapping.categories,
    title="Cell Type",
    loc="center left",
    bbox_to_anchor=(1, 0.5),
)

plt.title("Visualization of v colored by cell type")
plt.xlabel("v1")
plt.ylabel("v2")
plt.show()
```

Example 24 (python):
```python
v = model.get_latent_representation()
# Plot v and color by cell type
cell_type_mapping = adata.obs["cell_type"].astype("category").cat
plt.figure(figsize=(10, 8))
scatter = plt.scatter(v[:, 0], v[:, 1], c=cell_type_mapping.codes, cmap="tab10", alpha=0.7, s=3)

plt.legend(
    scatter.legend_elements()[0],
    cell_type_mapping.categories,
    title="Cell Type",
    loc="center left",
    bbox_to_anchor=(1, 0.5),
)

plt.title("Visualization of v colored by cell type")
plt.xlabel("v1")
plt.ylabel("v2")
plt.show()
```

Example 25 (python):
```python
z = model.get_latent_representation(give_z=True)
adata.obsm["z"] = z
sc.pp.neighbors(adata, use_rep="z")
sc.tl.umap(adata, min_dist=0.3)
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=True,
    palette="tab10",
    ncols=1,
    title="UMAP colored by cell type",
)
```

Example 26 (python):
```python
z = model.get_latent_representation(give_z=True)
adata.obsm["z"] = z
sc.pp.neighbors(adata, use_rep="z")
sc.tl.umap(adata, min_dist=0.3)
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=True,
    palette="tab10",
    ncols=1,
    title="UMAP colored by cell type",
)
```

---

## Isolating perturbation-induced variations with contrastiveVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/contrastiveVI_tutorial.html

**Contents:**
- Isolating perturbation-induced variations with contrastiveVI
- Contents
- Isolating perturbation-induced variations with contrastiveVI#
- Imports and data loading#
- Prepare and run model#

Perturb-seq is a platform for conducting large scale CRISPR-mediated gene perturbation screens in single-cells. A major goal of Perturb-seq experiments is to gain new insights as to gene functions (e.g. pathway membership) and the relationships between different genes. Unfortunately, analyzing the effects of CRISPR perturbation in Perturb-seq experiments can be confounded by sources of variation shared with control cells (e.g. cell-cycle-related variations).

Here we illustrate how contrastiveVI’s explicit deconvolution of shared and perturbed-cell-specific variations can overcome such challenges in the analysis of Perturb-seq data. For this case study, we’ll consider data from a large-scale Perturb-seq experiment originally collected in Norman et al. In this study the authors assessed the effects of 284 different CRISPR-mediated perturbations on the growth of K562 cells, where each perturbation induced the overexpression of a single gene or a pair of genes.

If you use contrastiveVI in your work, please consider citing:

Weinberger, E., Lin, C. & Lee, SI. Isolating salient variations of interest in single-cell data with contrastiveVI. Nature Methods 20, 1336–1345 (2023).

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

This dataset was filtered as described in the contrastiveVI manuscript (low quality cells filtered out, high variable gene selection, etc.). Normalized, log-transformed values can be found in adata.X, while raw counts can be found in adata.layers['count'].

As an extra preprocessing step, we’ll calculate cell cycle labels to be used later in our analysis:

Now let’s briefly take a look at our data. In their original work Norman et al. labeled groups of perturbations with similar induced gene programs (e.g. inducing expression of megakaryocyte markers). Thus, we would expect perturbed cells to separate by these program labels (found in adata.obs['gene_program']).

However, contrary to our prior knowledge, we find that perturbed cells do not clearly separate by our gene program labels, and instead separate by confounding variations shared with controls, such as cell cycle phase.

In the next section, we’ll see how to use contrastiveVI to alleviate such issues

contrastiveVI explicitly isolates perturbed-cell-specific variations from variations shared with controls by assuming that the data is generated from two sets of latent variables. The first, called the background variables, are shared across perturbed and control cells. The second, called the salient variables, are only active in perturbed cells and are fixed at 0 for controls.

Because contrastiveVI uses a single decoder network to reconstruct all cells, the background variables are naturally encouraged during training to capture patterns shared across all cells, while the salient variables instead pick up the remaining perturbed-cell-specific variations (see the contrastiveVI manuscript for additional details).

Before training, we thus need to tell contrastiveVI which cells are only generated from background (i.e., control cells), and which cells are our target (i.e., perturbed cells).

Now let’s get the salient representation of our perturbed cells.

Visualizing these salient representations, we find that they’re invariant to the confounding cell-cycle-related variations and now separate clearly by gene program label as desired.

Annotation with CellAssign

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
import os
import tempfile

import numpy as np
import requests
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 6 (python):
```python
import os
import tempfile

import numpy as np
import requests
import scanpy as sc
import scvi
import seaborn as sns
import torch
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
Last run with scvi-tools version: 1.1.6
```

Example 10 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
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

Example 13 (python):
```python
adata.layers['count']
```

Example 14 (python):
```python
adata_path = os.path.join(save_dir.name, "norman_2019.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://figshare.com/ndownloader/files/43390776",
)
adata.var_names = adata.var["gene_name"]

del adata.raw  # Save memory to stay within Colab free tier limits
```

Example 15 (python):
```python
adata_path = os.path.join(save_dir.name, "norman_2019.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://figshare.com/ndownloader/files/43390776",
)
adata.var_names = adata.var["gene_name"]

del adata.raw  # Save memory to stay within Colab free tier limits
```

Example 16 (python):
```python
def get_cell_cycle_genes() -> list:
    # Canonical list of cell cycle genes
    url = "https://raw.githubusercontent.com/scverse/scanpy_usage/master/180209_cell_cycle/data/regev_lab_cell_cycle_genes.txt"
    cell_cycle_genes = requests.get(url).text.split("\n")[:-1]
    return cell_cycle_genes
```

Example 17 (python):
```python
def get_cell_cycle_genes() -> list:
    # Canonical list of cell cycle genes
    url = "https://raw.githubusercontent.com/scverse/scanpy_usage/master/180209_cell_cycle/data/regev_lab_cell_cycle_genes.txt"
    cell_cycle_genes = requests.get(url).text.split("\n")[:-1]
    return cell_cycle_genes
```

Example 18 (python):
```python
cell_cycle_genes = get_cell_cycle_genes()

s_genes = cell_cycle_genes[:43]
g2m_genes = cell_cycle_genes[43:]
cell_cycle_genes = [x for x in cell_cycle_genes if x in adata.var_names]

sc.tl.score_genes_cell_cycle(adata, s_genes=s_genes, g2m_genes=g2m_genes, use_raw=False)
```

Example 19 (python):
```python
cell_cycle_genes = get_cell_cycle_genes()

s_genes = cell_cycle_genes[:43]
g2m_genes = cell_cycle_genes[43:]
cell_cycle_genes = [x for x in cell_cycle_genes if x in adata.var_names]

sc.tl.score_genes_cell_cycle(adata, s_genes=s_genes, g2m_genes=g2m_genes, use_raw=False)
```

Example 20 (unknown):
```unknown
WARNING: genes are not in var_names and ignored: Index(['MCM2', 'MCM4', 'RRM1', 'MCM6', 'CDCA7', 'PRIM1', 'UHRF1', 'MLF1IP',
       'RPA2', 'WDR76', 'CCNE2', 'UBR7', 'POLD3', 'MSH2', 'RAD51', 'TIPIN',
       'DSCC1', 'BLM', 'CASP8AP2', 'USP1', 'POLA1', 'CHAF1B', 'BRIP1', 'E2F8'],
      dtype='object')
WARNING: genes are not in var_names and ignored: Index(['UBE2C', 'TMPO', 'FAM64A', 'TTK', 'RANGAP1', 'NCAPD2', 'LBR', 'CTCF',
       'GAS2L3', 'CBX5'],
      dtype='object')
```

Example 21 (unknown):
```unknown
WARNING: genes are not in var_names and ignored: Index(['MCM2', 'MCM4', 'RRM1', 'MCM6', 'CDCA7', 'PRIM1', 'UHRF1', 'MLF1IP',
       'RPA2', 'WDR76', 'CCNE2', 'UBR7', 'POLD3', 'MSH2', 'RAD51', 'TIPIN',
       'DSCC1', 'BLM', 'CASP8AP2', 'USP1', 'POLA1', 'CHAF1B', 'BRIP1', 'E2F8'],
      dtype='object')
WARNING: genes are not in var_names and ignored: Index(['UBE2C', 'TMPO', 'FAM64A', 'TTK', 'RANGAP1', 'NCAPD2', 'LBR', 'CTCF',
       'GAS2L3', 'CBX5'],
      dtype='object')
```

Example 22 (python):
```python
adata.obs['gene_program']
```

Example 23 (python):
```python
perturbed_adata = adata[adata.obs["gene_program"] != "Ctrl"]  # Only consider perturbed cells

sc.pp.neighbors(perturbed_adata)
sc.tl.umap(perturbed_adata)
sc.pl.umap(perturbed_adata, color=["phase", "gene_program"])
```

Example 24 (python):
```python
perturbed_adata = adata[adata.obs["gene_program"] != "Ctrl"]  # Only consider perturbed cells

sc.pp.neighbors(perturbed_adata)
sc.tl.umap(perturbed_adata)
sc.pl.umap(perturbed_adata, color=["phase", "gene_program"])
```

Example 25 (python):
```python
scvi.external.ContrastiveVI.setup_anndata(adata, layer="count")
```

Example 26 (python):
```python
scvi.external.ContrastiveVI.setup_anndata(adata, layer="count")
```

Example 27 (python):
```python
contrastive_vi_model = scvi.external.ContrastiveVI(
    adata, n_salient_latent=10, n_background_latent=10, use_observed_lib_size=False
)
```

Example 28 (python):
```python
contrastive_vi_model = scvi.external.ContrastiveVI(
    adata, n_salient_latent=10, n_background_latent=10, use_observed_lib_size=False
)
```

Example 29 (python):
```python
background_indices = np.where(adata.obs["gene_program"] == "Ctrl")[0]
target_indices = np.where(adata.obs["gene_program"] != "Ctrl")[0]
```

Example 30 (python):
```python
background_indices = np.where(adata.obs["gene_program"] == "Ctrl")[0]
target_indices = np.where(adata.obs["gene_program"] != "Ctrl")[0]
```

Example 31 (unknown):
```unknown
contrastive_vi_model.train(
    background_indices=background_indices,
    target_indices=target_indices,
    early_stopping=True,
    max_epochs=500,
)
```

Example 32 (unknown):
```unknown
contrastive_vi_model.train(
    background_indices=background_indices,
    target_indices=target_indices,
    early_stopping=True,
    max_epochs=500,
)
```

Example 33 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 45 records. Best score: 2876.768. Signaling Trainer to stop.
```

Example 34 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 45 records. Best score: 2876.768. Signaling Trainer to stop.
```

Example 35 (python):
```python
perturbed_adata.obsm["salient_rep"] = contrastive_vi_model.get_latent_representation(
    perturbed_adata, representation_kind="salient"
)
```

Example 36 (python):
```python
perturbed_adata.obsm["salient_rep"] = contrastive_vi_model.get_latent_representation(
    perturbed_adata, representation_kind="salient"
)
```

Example 37 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 38 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 39 (python):
```python
sc.pp.neighbors(perturbed_adata, use_rep="salient_rep")
sc.tl.umap(perturbed_adata)
sc.pl.umap(perturbed_adata, color=["phase", "gene_program"])
```

Example 40 (python):
```python
sc.pp.neighbors(perturbed_adata, use_rep="salient_rep")
sc.tl.umap(perturbed_adata)
sc.pl.umap(perturbed_adata, color=["phase", "gene_program"])
```

---

## Variational inference for RNA velocity with VeloVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/velovi.html

**Contents:**
- Variational inference for RNA velocity with VeloVI
- Contents
- Variational inference for RNA velocity with VeloVI#
- Load and preprocess data#
- Train and apply model#
  - Get model outputs#
  - Intrinsic uncertainty#
  - Extrinsic uncertainty#
  - Permutation score#

Decipher Quick Start Tutorial

MrVI analysis over Tahoe100M cells dataset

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
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvelo as scv
import seaborn as sns
import torch
from velovi import VELOVI, preprocess_data
```

Example 4 (python):
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvelo as scv
import seaborn as sns
import torch
from velovi import VELOVI, preprocess_data
```

Example 5 (python):
```python
adata = scv.datasets.pancreas()
```

Example 6 (python):
```python
adata = scv.datasets.pancreas()
```

Example 7 (python):
```python
scv.pp.filter_and_normalize(adata, min_shared_counts=30, n_top_genes=2000)
scv.pp.moments(adata, n_pcs=30, n_neighbors=30)
```

Example 8 (python):
```python
scv.pp.filter_and_normalize(adata, min_shared_counts=30, n_top_genes=2000)
scv.pp.moments(adata, n_pcs=30, n_neighbors=30)
```

Example 9 (python):
```python
Filtered out 21611 genes that are detected 30 counts (shared).
Normalized count data: X, spliced, unspliced.
Extracted 2000 highly variable genes.
Logarithmized X.
computing neighbors
    finished (0:00:03) --> added 
    'distances' and 'connectivities', weighted adjacency matrices (adata.obsp)
computing moments based on connectivities
    finished (0:00:00) --> added 
    'Ms' and 'Mu', moments of un/spliced abundances (adata.layers)
```

Example 10 (python):
```python
Filtered out 21611 genes that are detected 30 counts (shared).
Normalized count data: X, spliced, unspliced.
Extracted 2000 highly variable genes.
Logarithmized X.
computing neighbors
    finished (0:00:03) --> added 
    'distances' and 'connectivities', weighted adjacency matrices (adata.obsp)
computing moments based on connectivities
    finished (0:00:00) --> added 
    'Ms' and 'Mu', moments of un/spliced abundances (adata.layers)
```

Example 11 (python):
```python
adata = preprocess_data(adata)
```

Example 12 (python):
```python
adata = preprocess_data(adata)
```

Example 13 (python):
```python
computing velocities
    finished (0:00:00) --> added 
    'velocity', velocity vectors for each individual cell (adata.layers)
```

Example 14 (python):
```python
computing velocities
    finished (0:00:00) --> added 
    'velocity', velocity vectors for each individual cell (adata.layers)
```

Example 15 (python):
```python
VELOVI.setup_anndata(adata, spliced_layer="Ms", unspliced_layer="Mu")
vae = VELOVI(adata)
vae.train()
```

Example 16 (python):
```python
VELOVI.setup_anndata(adata, spliced_layer="Ms", unspliced_layer="Mu")
vae = VELOVI(adata)
vae.train()
```

Example 17 (unknown):
```unknown
Epoch 405/500:  81%|████████  | 405/500 [01:16<00:17,  5.31it/s, loss=-2.4e+03, v_num=1] 
Monitored metric elbo_validation did not improve in the last 45 records. Best score: -2330.793. Signaling Trainer to stop.
```

Example 18 (unknown):
```unknown
Epoch 405/500:  81%|████████  | 405/500 [01:16<00:17,  5.31it/s, loss=-2.4e+03, v_num=1] 
Monitored metric elbo_validation did not improve in the last 45 records. Best score: -2330.793. Signaling Trainer to stop.
```

Example 19 (python):
```python
fig, ax = plt.subplots()
vae.history["elbo_train"].iloc[20:].plot(ax=ax, label="train")
vae.history["elbo_validation"].iloc[20:].plot(ax=ax, label="validation")
plt.legend()
```

Example 20 (python):
```python
fig, ax = plt.subplots()
vae.history["elbo_train"].iloc[20:].plot(ax=ax, label="train")
vae.history["elbo_validation"].iloc[20:].plot(ax=ax, label="validation")
plt.legend()
```

Example 21 (python):
```python
<matplotlib.legend.Legend at 0x7f8ddba28d90>
```

Example 22 (python):
```python
<matplotlib.legend.Legend at 0x7f8ddba28d90>
```

Example 23 (python):
```python
def add_velovi_outputs_to_adata(adata, vae):
    latent_time = vae.get_latent_time(n_samples=25)
    velocities = vae.get_velocity(n_samples=25, velo_statistic="mean")

    t = latent_time
    scaling = 20 / t.max(0)

    adata.layers["velocity"] = velocities / scaling
    adata.layers["latent_time_velovi"] = latent_time

    adata.var["fit_alpha"] = vae.get_rates()["alpha"] / scaling
    adata.var["fit_beta"] = vae.get_rates()["beta"] / scaling
    adata.var["fit_gamma"] = vae.get_rates()["gamma"] / scaling
    adata.var["fit_t_"] = (
        torch.nn.functional.softplus(vae.module.switch_time_unconstr).detach().cpu().numpy()
    ) * scaling
    adata.layers["fit_t"] = latent_time.values * scaling[np.newaxis, :]
    adata.var["fit_scaling"] = 1.0


add_velovi_outputs_to_adata(adata, vae)
```

Example 24 (python):
```python
def add_velovi_outputs_to_adata(adata, vae):
    latent_time = vae.get_latent_time(n_samples=25)
    velocities = vae.get_velocity(n_samples=25, velo_statistic="mean")

    t = latent_time
    scaling = 20 / t.max(0)

    adata.layers["velocity"] = velocities / scaling
    adata.layers["latent_time_velovi"] = latent_time

    adata.var["fit_alpha"] = vae.get_rates()["alpha"] / scaling
    adata.var["fit_beta"] = vae.get_rates()["beta"] / scaling
    adata.var["fit_gamma"] = vae.get_rates()["gamma"] / scaling
    adata.var["fit_t_"] = (
        torch.nn.functional.softplus(vae.module.switch_time_unconstr).detach().cpu().numpy()
    ) * scaling
    adata.layers["fit_t"] = latent_time.values * scaling[np.newaxis, :]
    adata.var["fit_scaling"] = 1.0


add_velovi_outputs_to_adata(adata, vae)
```

Example 25 (python):
```python
scv.tl.velocity_graph(adata)
```

Example 26 (python):
```python
scv.tl.velocity_graph(adata)
```

Example 27 (python):
```python
computing velocity graph (using 1/20 cores)
    finished (0:00:05) --> added 
    'velocity_graph', sparse matrix with cosine correlations (adata.uns)
```

Example 28 (python):
```python
computing velocity graph (using 1/20 cores)
    finished (0:00:05) --> added 
    'velocity_graph', sparse matrix with cosine correlations (adata.uns)
```

Example 29 (python):
```python
scv.pl.velocity_embedding_stream(adata, basis="umap")
```

Example 30 (python):
```python
scv.pl.velocity_embedding_stream(adata, basis="umap")
```

Example 31 (python):
```python
computing velocity embedding
    finished (0:00:00) --> added
    'velocity_umap', embedded velocity vectors (adata.obsm)
```

Example 32 (python):
```python
computing velocity embedding
    finished (0:00:00) --> added
    'velocity_umap', embedded velocity vectors (adata.obsm)
```

Example 33 (unknown):
```unknown
uncertainty_df, _ = vae.get_directional_uncertainty(n_samples=100)
uncertainty_df.head()
```

Example 34 (unknown):
```unknown
uncertainty_df, _ = vae.get_directional_uncertainty(n_samples=100)
uncertainty_df.head()
```

Example 35 (python):
```python
INFO     velovi: Sampling from model...                                                      
INFO     velovi: Computing the uncertainties...
```

Example 36 (python):
```python
INFO     velovi: Sampling from model...                                                      
INFO     velovi: Computing the uncertainties...
```

Example 37 (python):
```python
for c in uncertainty_df.columns:
    adata.obs[c] = np.log10(uncertainty_df[c].values)
```

Example 38 (python):
```python
for c in uncertainty_df.columns:
    adata.obs[c] = np.log10(uncertainty_df[c].values)
```

Example 39 (python):
```python
sc.pl.umap(
    adata,
    color="directional_cosine_sim_variance",
    cmap="Greys",
    vmin="p1",
    vmax="p99",
)
```

Example 40 (python):
```python
sc.pl.umap(
    adata,
    color="directional_cosine_sim_variance",
    cmap="Greys",
    vmin="p1",
    vmax="p99",
)
```

Example 41 (python):
```python
def compute_extrinisic_uncertainty(adata, vae, n_samples=25) -> pd.DataFrame:
    import io
    from contextlib import redirect_stdout

    from scvi.utils import track
    from velovi._model import _compute_directional_statistics_tensor

    extrapolated_cells_list = []
    for i in track(range(n_samples)):
        with io.StringIO() as buf, redirect_stdout(buf):
            vkey = f"velocities_velovi_{i}"
            v = vae.get_velocity(n_samples=1, velo_statistic="mean")
            adata.layers[vkey] = v
            scv.tl.velocity_graph(adata, vkey=vkey, sqrt_transform=False, approx=True)
            t_mat = scv.utils.get_transition_matrix(
                adata, vkey=vkey, self_transitions=True, use_negative_cosines=True
            )
            extrapolated_cells = np.asarray(t_mat @ adata.layers["Ms"])
            extrapolated_cells_list.append(extrapolated_cells)
    extrapolated_cells = np.stack(extrapolated_cells_list)
    df = _compute_directional_statistics_tensor(extrapolated_cells, n_jobs=-1, n_cells=adata.n_obs)
    return df
```

Example 42 (python):
```python
def compute_extrinisic_uncertainty(adata, vae, n_samples=25) -> pd.DataFrame:
    import io
    from contextlib import redirect_stdout

    from scvi.utils import track
    from velovi._model import _compute_directional_statistics_tensor

    extrapolated_cells_list = []
    for i in track(range(n_samples)):
        with io.StringIO() as buf, redirect_stdout(buf):
            vkey = f"velocities_velovi_{i}"
            v = vae.get_velocity(n_samples=1, velo_statistic="mean")
            adata.layers[vkey] = v
            scv.tl.velocity_graph(adata, vkey=vkey, sqrt_transform=False, approx=True)
            t_mat = scv.utils.get_transition_matrix(
                adata, vkey=vkey, self_transitions=True, use_negative_cosines=True
            )
            extrapolated_cells = np.asarray(t_mat @ adata.layers["Ms"])
            extrapolated_cells_list.append(extrapolated_cells)
    extrapolated_cells = np.stack(extrapolated_cells_list)
    df = _compute_directional_statistics_tensor(extrapolated_cells, n_jobs=-1, n_cells=adata.n_obs)
    return df
```

Example 43 (python):
```python
ext_uncertainty_df = compute_extrinisic_uncertainty(adata, vae)
```

Example 44 (python):
```python
ext_uncertainty_df = compute_extrinisic_uncertainty(adata, vae)
```

Example 45 (unknown):
```unknown
Working...:   0%|          | 0/25 [00:00<?, ?it/s]
Working...:   4%|▍         | 1/25 [00:01<00:36,  1.53s/it]
Working...:   8%|▊         | 2/25 [00:03<00:35,  1.55s/it]
Working...:  12%|█▏        | 3/25 [00:04<00:33,  1.54s/it]
Working...:  16%|█▌        | 4/25 [00:06<00:32,  1.54s/it]
Working...:  20%|██        | 5/25 [00:07<00:31,  1.56s/it]
Working...:  24%|██▍       | 6/25 [00:09<00:29,  1.56s/it]
Working...:  28%|██▊       | 7/25 [00:10<00:28,  1.56s/it]
Working...:  32%|███▏      | 8/25 [00:12<00:26,  1.56s/it]
Working...:  36%|███▌      | 9/25 [00:14<00:24,  1.56s/it]
Working...:  40%|████      | 10/25 [00:15<00:23,  1.54s/it]
Working...:  44%|████▍     | 11/25 [00:17<00:21,  1.55s/it]
Working...:  48%|████▊     | 12/25 [00:18<00:20,  1.61s/it]
Working...:  52%|█████▏    | 13/25 [00:20<00:18,  1.57s/it]
Working...:  56%|█████▌    | 14/25 [00:21<00:17,  1.55s/it]
Working...:  60%|██████    | 15/25 [00:23<00:15,  1.53s/it]
Working...:  64%|██████▍   | 16/25 [00:24<00:13,  1.51s/it]
Working...:  68%|██████▊   | 17/25 [00:26<00:12,  1.50s/it]
Working...:  72%|███████▏  | 18/25 [00:27<00:10,  1.50s/it]
Working...:  76%|███████▌  | 19/25 [00:29<00:08,  1.50s/it]
Working...:  80%|████████  | 20/25 [00:30<00:07,  1.47s/it]
Working...:  84%|████████▍ | 21/25 [00:32<00:05,  1.47s/it]
Working...:  88%|████████▊ | 22/25 [00:33<00:04,  1.45s/it]
Working...:  92%|█████████▏| 23/25 [00:34<00:02,  1.44s/it]
Working...:  96%|█████████▌| 24/25 [00:36<00:01,  1.45s/it]
Working...: 100%|██████████| 25/25 [00:37<00:00,  1.51s/it]
INFO     velovi: Computing the uncertainties...
```

Example 46 (unknown):
```unknown
Working...:   0%|          | 0/25 [00:00<?, ?it/s]
Working...:   4%|▍         | 1/25 [00:01<00:36,  1.53s/it]
Working...:   8%|▊         | 2/25 [00:03<00:35,  1.55s/it]
Working...:  12%|█▏        | 3/25 [00:04<00:33,  1.54s/it]
Working...:  16%|█▌        | 4/25 [00:06<00:32,  1.54s/it]
Working...:  20%|██        | 5/25 [00:07<00:31,  1.56s/it]
Working...:  24%|██▍       | 6/25 [00:09<00:29,  1.56s/it]
Working...:  28%|██▊       | 7/25 [00:10<00:28,  1.56s/it]
Working...:  32%|███▏      | 8/25 [00:12<00:26,  1.56s/it]
Working...:  36%|███▌      | 9/25 [00:14<00:24,  1.56s/it]
Working...:  40%|████      | 10/25 [00:15<00:23,  1.54s/it]
Working...:  44%|████▍     | 11/25 [00:17<00:21,  1.55s/it]
Working...:  48%|████▊     | 12/25 [00:18<00:20,  1.61s/it]
Working...:  52%|█████▏    | 13/25 [00:20<00:18,  1.57s/it]
Working...:  56%|█████▌    | 14/25 [00:21<00:17,  1.55s/it]
Working...:  60%|██████    | 15/25 [00:23<00:15,  1.53s/it]
Working...:  64%|██████▍   | 16/25 [00:24<00:13,  1.51s/it]
Working...:  68%|██████▊   | 17/25 [00:26<00:12,  1.50s/it]
Working...:  72%|███████▏  | 18/25 [00:27<00:10,  1.50s/it]
Working...:  76%|███████▌  | 19/25 [00:29<00:08,  1.50s/it]
Working...:  80%|████████  | 20/25 [00:30<00:07,  1.47s/it]
Working...:  84%|████████▍ | 21/25 [00:32<00:05,  1.47s/it]
Working...:  88%|████████▊ | 22/25 [00:33<00:04,  1.45s/it]
Working...:  92%|█████████▏| 23/25 [00:34<00:02,  1.44s/it]
Working...:  96%|█████████▌| 24/25 [00:36<00:01,  1.45s/it]
Working...: 100%|██████████| 25/25 [00:37<00:00,  1.51s/it]
INFO     velovi: Computing the uncertainties...
```

Example 47 (python):
```python
for c in ext_uncertainty_df.columns:
    adata.obs[c + "_extrinisic"] = np.log10(ext_uncertainty_df[c].values)
```

Example 48 (python):
```python
for c in ext_uncertainty_df.columns:
    adata.obs[c + "_extrinisic"] = np.log10(ext_uncertainty_df[c].values)
```

Example 49 (python):
```python
sc.pl.umap(
    adata,
    color="directional_cosine_sim_variance_extrinisic",
    vmin="p1",
    vmax="p99",
)
```

Example 50 (python):
```python
sc.pl.umap(
    adata,
    color="directional_cosine_sim_variance_extrinisic",
    vmin="p1",
    vmax="p99",
)
```

Example 51 (python):
```python
perm_df, _ = vae.get_permutation_scores(labels_key="clusters")
adata.var["permutation_score"] = perm_df.max(1).values
```

Example 52 (python):
```python
perm_df, _ = vae.get_permutation_scores(labels_key="clusters")
adata.var["permutation_score"] = perm_df.max(1).values
```

Example 53 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup       
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 54 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup       
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 55 (python):
```python
sns.kdeplot(data=adata.var, x="permutation_score")
```

Example 56 (python):
```python
sns.kdeplot(data=adata.var, x="permutation_score")
```

Example 57 (unknown):
```unknown
<AxesSubplot:xlabel='permutation_score', ylabel='Density'>
```

Example 58 (unknown):
```unknown
<AxesSubplot:xlabel='permutation_score', ylabel='Density'>
```

---

## Atlas-level integration of lung data — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/harmonization.html

**Contents:**
- Atlas-level integration of lung data
- Contents
- Atlas-level integration of lung data#
- Dataset Preprocessing#
- Integration with scVI#
- Integration with scANVI#
  - Compute integration metrics#

An important task of single-cell analysis is the integration of several samples, which we can perform with scVI. For integration, scVI treats the data as unlabelled. When our dataset is fully labelled (perhaps in independent studies, or independent analysis pipelines), we can obtain an integration that better preserves biology using scANVI, which incorporates cell type annotation information. Here we demonstrate this functionality with an integrated analysis of cells from the lung atlas integration task from the scIB manuscript. The same pipeline would generally be used to analyze any collection of scRNA-seq datasets.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

For this tutorial we use an already preprocessed dataset from the lung atlas integration task in the scIB manuscript. To see the exact preprocessing that was done, or to preprocess your own scRNA dataset for use with scvi-tools models, see our preprocessing tutorial.

As a first step, we assume that the data is completely unlabelled and we wish to find common axes of variation between the two datasets. There are many methods available in scanpy for this purpose (BBKNN, Scanorama, etc.). In this notebook we present scVI. To run scVI, we simply need to:

Register the AnnData object with the correct key to identify the sample and the layer key with the count data.

Create an SCVI model object.

We note that these parameters are non-default; however, they have been verified to generally work well in the integration task.

Now we train scVI. This should take a couple of minutes on a Colab session

Once the training is done, we can evaluate the latent representation of each cell in the dataset and add it to the AnnData object

Finally, we can cluster the dataset and visualize it the scVI latent space.

To visualize the scVI’s learned embeddings, we use UMAP.

Because this data has been used for benchmarking, we have access here to curated annotations. We can use those to assess whether the integration worked reasonably well.

At a quick glance, it looks like the integration worked well. Indeed, the two datasets are relatively mixed in latent space and the cell types cluster together. We see that this dataset is quite complex, where only some batches contain certain cell types.

Below we quantify the performance.

Previously, we used scVI as we assumed we did not have any cell type annotations available to guide us. Consequently, after the previous analysis, one would have to annotate clusters using differential expression, or by other means.

Now, we assume that all of our data is annotated. This can lead to a more accurate integration result when using scANVI, i.e., our latent data manifold is better suited to downstream tasks like visualization, trajectory inference, or nearest-neighbor-based tasks. scANVI requires:

the sample identifier for each cell (as in scVI)

the cell type/state for each cell

scANVI can also be used for label transfer and we recommend checking out the other scANVI tutorials to see explore this functionality.

Since we’ve already trained an scVI model on our data, we will use it to initialize scANVI. When initializing scANVI, we provide it the labels_key. As scANVI can also be used for datasets with partially-observed annotations, we need to give it the name of the category that corresponds to unlabeled cells. As we have no unlabeled cells, we can give it any random name that is not the name of an exisiting cell type.

scANVI should be initialized from a scVI model pre-trained on the same exact data.

Now we can retrieve the latent space

Again, we may visualize the latent space as well as the inferred labels

Here we use the scib-metrics package, which contains scalable implementations of the metrics used in the scIB benchmarking suite. We can use these metrics to assess the quality of the integration.

We can see that the additional training with label information and scANVI improved the metrics that capture bio conservation (cLISI, Silhouette labels) without sacrificing too much batch correction power (iLISI, Silhouette batch)

MrVI Quick Start Tutorial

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
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.


[notice] A new release of pip is available: 25.0.1 -> 25.1.1
[notice] To update, run: pip install --upgrade pip
```

Example 4 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.


[notice] A new release of pip is available: 25.0.1 -> 25.1.1
[notice] To update, run: pip install --upgrade pip
```

Example 5 (python):
```python
import os
import tempfile

import scanpy as sc
import scvi
import seaborn as sns
import torch
from rich import print
from scib_metrics.benchmark import Benchmarker
```

Example 6 (python):
```python
import os
import tempfile

import scanpy as sc
import scvi
import seaborn as sns
import torch
from rich import print
from scib_metrics.benchmark import Benchmarker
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
Last run with scvi-tools version: 1.3.2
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
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 12 (python):
```python
# download preprocessed dataset
adata_path = os.path.join(save_dir.name, "lung_atlas_preprocessed.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://figshare.com/ndownloader/files/52859312",
)
adata
```

Example 13 (python):
```python
# download preprocessed dataset
adata_path = os.path.join(save_dir.name, "lung_atlas_preprocessed.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://figshare.com/ndownloader/files/52859312",
)
adata
```

Example 14 (unknown):
```unknown
AnnData object with n_obs × n_vars = 32472 × 2000
    obs: 'dataset', 'location', 'nGene', 'nUMI', 'patientGroup', 'percent.mito', 'protocol', 'sanger_type', 'size_factors', 'sampling_method', 'batch', 'cell_type', 'donor'
    var: 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'hvg'
    layers: 'counts'
```

Example 15 (unknown):
```unknown
AnnData object with n_obs × n_vars = 32472 × 2000
    obs: 'dataset', 'location', 'nGene', 'nUMI', 'patientGroup', 'percent.mito', 'protocol', 'sanger_type', 'size_factors', 'sampling_method', 'batch', 'cell_type', 'donor'
    var: 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'hvg'
    layers: 'counts'
```

Example 16 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
```

Example 17 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
```

Example 18 (python):
```python
model = scvi.model.SCVI(adata, n_layers=2, n_latent=30, gene_likelihood="nb")
```

Example 19 (python):
```python
model = scvi.model.SCVI(adata, n_layers=2, n_latent=30, gene_likelihood="nb")
```

Example 20 (unknown):
```unknown
model.train()
```

Example 21 (unknown):
```unknown
model.train()
```

Example 22 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
adata.obsm[SCVI_LATENT_KEY] = model.get_latent_representation()
```

Example 23 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
adata.obsm[SCVI_LATENT_KEY] = model.get_latent_representation()
```

Example 24 (python):
```python
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.leiden(adata)
```

Example 25 (python):
```python
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.leiden(adata)
```

Example 26 (python):
```python
sc.tl.umap(adata, min_dist=0.3)
sc.pl.umap(
    adata,
    color=["batch", "leiden"],
    frameon=False,
    ncols=1,
)
```

Example 27 (python):
```python
sc.tl.umap(adata, min_dist=0.3)
sc.pl.umap(
    adata,
    color=["batch", "leiden"],
    frameon=False,
    ncols=1,
)
```

Example 28 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
    ncols=1,
)
```

Example 29 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
    ncols=1,
)
```

Example 30 (python):
```python
scanvi_model = scvi.model.SCANVI.from_scvi_model(
    model,
    adata=adata,
    labels_key="cell_type",
    unlabeled_category="Unknown",
)
```

Example 31 (python):
```python
scanvi_model = scvi.model.SCANVI.from_scvi_model(
    model,
    adata=adata,
    labels_key="cell_type",
    unlabeled_category="Unknown",
)
```

Example 32 (unknown):
```unknown
scanvi_model.train(max_epochs=20, n_samples_per_label=100)
```

Example 33 (unknown):
```unknown
scanvi_model.train(max_epochs=20, n_samples_per_label=100)
```

Example 34 (unknown):
```unknown
INFO     Training for 20 epochs.
```

Example 35 (unknown):
```unknown
INFO     Training for 20 epochs.
```

Example 36 (python):
```python
SCANVI_LATENT_KEY = "X_scANVI"
adata.obsm[SCANVI_LATENT_KEY] = scanvi_model.get_latent_representation(adata)
```

Example 37 (python):
```python
SCANVI_LATENT_KEY = "X_scANVI"
adata.obsm[SCANVI_LATENT_KEY] = scanvi_model.get_latent_representation(adata)
```

Example 38 (python):
```python
sc.pp.neighbors(adata, use_rep=SCANVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 39 (python):
```python
sc.pp.neighbors(adata, use_rep=SCANVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 40 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
    ncols=1,
)
```

Example 41 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
    ncols=1,
)
```

Example 42 (unknown):
```unknown
cLISI, Silhouette labels
```

Example 43 (unknown):
```unknown
iLISI, Silhouette batch
```

Example 44 (python):
```python
bm = Benchmarker(
    adata,
    batch_key="batch",
    label_key="cell_type",
    embedding_obsm_keys=["X_pca", SCVI_LATENT_KEY, SCANVI_LATENT_KEY],
    n_jobs=-1,
)
bm.benchmark()
```

Example 45 (python):
```python
bm = Benchmarker(
    adata,
    batch_key="batch",
    label_key="cell_type",
    embedding_obsm_keys=["X_pca", SCVI_LATENT_KEY, SCANVI_LATENT_KEY],
    n_jobs=-1,
)
bm.benchmark()
```

Example 46 (unknown):
```unknown
INFO     17 clusters consist of a single batch or are too small. Skip.
INFO     17 clusters consist of a single batch or are too small. Skip.
INFO     17 clusters consist of a single batch or are too small. Skip.
```

Example 47 (unknown):
```unknown
INFO     17 clusters consist of a single batch or are too small. Skip.
INFO     17 clusters consist of a single batch or are too small. Skip.
INFO     17 clusters consist of a single batch or are too small. Skip.
```

Example 48 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 49 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 50 (unknown):
```unknown
<plottable.table.Table at 0x735f99073ef0>
```

Example 51 (unknown):
```unknown
<plottable.table.Table at 0x735f99073ef0>
```

Example 52 (python):
```python
df = bm.get_results(min_max_scale=False)
print(df)
```

Example 53 (python):
```python
df = bm.get_results(min_max_scale=False)
print(df)
```

Example 54 (unknown):
```unknown
Isolated labels        KMeans NMI        KMeans ARI  \
Embedding                                                           
X_pca                0.485849          0.676374          0.468682   
X_scVI               0.485849          0.639282           0.47145   
X_scANVI             0.485849          0.787692          0.674549   
Metric Type  Bio conservation  Bio conservation  Bio conservation   

             Silhouette label             cLISI  Silhouette batch  \
Embedding                                                           
X_pca                0.393077               1.0          0.640224   
X_scVI               0.393077          0.993761          0.640221   
X_scANVI             0.393077               1.0          0.640218   
Metric Type  Bio conservation  Bio conservation  Batch correction   

                        iLISI              KBET Graph connectivity  \
Embedding                                                            
X_pca                0.003442               NaN           0.728504   
X_scVI               0.112937               NaN           0.909104   
X_scANVI             0.084524               NaN           0.938025   
Metric Type  Batch correction  Batch correction   Batch correction   

               PCR comparison Batch correction Bio conservation  \
Embedding                                                         
X_pca                     0.0         0.343042         0.604797   
X_scVI               0.886549         0.637202         0.596684   
X_scANVI             0.734729         0.599374         0.668233   
Metric Type  Batch correction  Aggregate score  Aggregate score   

                       Total  
Embedding                     
X_pca               0.500095  
X_scVI              0.612891  
X_scANVI             0.64069  
Metric Type  Aggregate score
```

---

## Integration and label transfer with Tabula Muris — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/tabula_muris.html

**Contents:**
- Integration and label transfer with Tabula Muris
- Contents
- Integration and label transfer with Tabula Muris#
- Dataset preprocessing#
  - Normalize Smartseq2 matrix by gene length#
  - Dataset concatenation and gene selection#
- Integration with scVI#
- Transfer of annotations with scANVI#
  - scANVI labels#

Following the general tutorial on atlas-level integration, here we show using scVI and scANVI for label transfer. In this setting we have:

Fully-labeled reference dataset

Unlabeled query dataset

We will demonstrate this functionality using Tabula Muris:

Tabula Muris Consortium. “Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris.” Nature 562.7727 (2018): 367-372.

It is important to note that this tutorial covers de novo integration. With scvi-tools you can also perform online or sequential integration (i.e., reference mapping). Please see the scArches tutorial for more details.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

We supply Scanpy’s read function with a backup url, which covers automatic data download.

We subset to labelled bone marrow cells from female mice because it is a reasonably sized dataset that will allow us to validate our method’s ability to transfer labels from one dataset to another. In Tabula Muris, we are provided data collected using 10x Chromium, as well as SmartSeq2 data.

We apply gene-length normalization because the number of reads representing a transcript is proportional to the lenght of the transcript, unless UMIs are used (as in 10x). A discussion of this phenomenon can be found in this 2017 paper by Phipson B. Other than the gene length normalization, no other normalization is needed. scVI or scANVI is designed to handle sequencing depth and does not need cell-wise normalization. Normalizing and scaling the data will be detrimental to the performance of scVI and scANVI since they model explicitly the count data.

The gene length file here is computed by taking the average length of alal transcripts corresponding to a mouse gene recorded in the ensembl dataabase.

For general pre-processing for various datatypes used by scvi-tools models, see the preprocessing tutorial.

Another important thing to keep in mind is highly-variable gene selection. While scVI and scANVI both accomodate for large gene sets in terms of runtime, we usually recommend filtering genes for best performance when the dataset has few number of cells. As a rule of thumb, performance starts to decrease when number of cells and number of genes are comparable. This point is emphasized in this comparative analysis of data integration algorithms for scRNA-seq data.

We perform this gene selection using the Scanpy pipeline while keeping the raw data in the adata.raw object. We obtain variable genes from each dataset and take their intersections via the Scanpy function.

As a first step, we assume that the data is completely unlabelled and we wish to find common axes of variation between the two datasets. There are many methods available in scanpy for this purpose (BBKNN, Scanorama, etc.). In this notebook we present scVI. To run scVI, we simply need to:

Register the AnnData object with the correct key to identify the sample.

Create an SCVI model object.

Now we train scVI. This should take a couple of minutes on a Colab session

Once the training is done, we can evaluate the latent representation of each cell in the dataset and add it to the AnnData object

Finally, we visualize the learned scVI embeddings.

Because this combination of datasets is used for benchmarking purposes, we have access here to curated annotations. We can use those to assess whether the harmonization worked reasonably well.

From a quick glance, it looks like the integration worked well. Indeed, the two datasets are relatively mixed in latent space and the cell types cluster together. A more refined analysis may be done at the level of markers.

With scVI alone, we can train a classifier (e.g., RandomForestClassifer) on the latent representation of the labeled data and then obtain predictions for the query data. For example, we can imagine the 10x data is unannotated and then proceed to transfer labels using the latent reprsentation of the SS2 data.

We can also try to obtain a better latent representation/predictions by using the labels to inform the latent space. This is where scANVI comes in. scANVI uses semi-supervised learning to improve the model learned with scVI, allowing us to transfer our cell type knowledge from the reference to the query data. For this, we simply need to indicate to scANVI:

the sample identifier for each cell (as in scVI), which in this case is the technology (10x vs SS2)

the cell type, or an unnassigned label for each cell

We assume that the SS2 data is annotated and the 10X data is not. Only the labels of the cells from the labelled SS2 dataset will be kept in the adata.obs column 'celltype_scanvi'. All the 10X cells will have 'celltype_scanvi' of value ‘Unknown’.

Since we’ve already trained an scVI model on our data, we will use it as a pretrained model to scANVI.

Now we can predict the missing cell types, and get the latent space

Again, we may visualize the latent space as well as the inferred labels

Now we can observe scANVI’s performance using a confusion matrix.

As we see in this, scANVI’s latent space separates all cell types and performs well at classifying major cell types. Since the 10X data is labelled at lower resolution, the transferred labels are not always identical with the original label. However, biologically, the transferred labels are subsets of the original labels.

Seed labeling with scANVI

Differential expression on C. elegans data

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
import os
import tempfile

import anndata
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 6 (python):
```python
import os
import tempfile

import anndata
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch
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

Example 13 (python):
```python
tm_droplet_path = os.path.join(save_dir.name, "TM_droplet.h5ad")
tm_facs_path = os.path.join(save_dir.name, "TM_facs.h5ad")

tm_droplet = sc.read(
    tm_droplet_path,
    backup_url="https://figshare.com/ndownloader/files/23938934",
)
tm_facs = sc.read(
    tm_facs_path,
    backup_url="https://figshare.com/ndownloader/files/23939711",
)
```

Example 14 (python):
```python
tm_droplet_path = os.path.join(save_dir.name, "TM_droplet.h5ad")
tm_facs_path = os.path.join(save_dir.name, "TM_facs.h5ad")

tm_droplet = sc.read(
    tm_droplet_path,
    backup_url="https://figshare.com/ndownloader/files/23938934",
)
tm_facs = sc.read(
    tm_facs_path,
    backup_url="https://figshare.com/ndownloader/files/23939711",
)
```

Example 15 (javascript):
```javascript
tm_droplet = tm_droplet[
    (tm_droplet.obs.tissue == "Marrow")
    & (~tm_droplet.obs.cell_ontology_class.isna())
    & (tm_droplet.obs.sex == "female")
].copy()
tm_facs = tm_facs[
    (tm_facs.obs.tissue == "Marrow")
    & (~tm_facs.obs.cell_ontology_class.isna())
    & (tm_facs.obs.sex == "female")
].copy()

tm_droplet.obs["tech"] = "10x"
tm_facs.obs["tech"] = "SS2"
```

Example 16 (javascript):
```javascript
tm_droplet = tm_droplet[
    (tm_droplet.obs.tissue == "Marrow")
    & (~tm_droplet.obs.cell_ontology_class.isna())
    & (tm_droplet.obs.sex == "female")
].copy()
tm_facs = tm_facs[
    (tm_facs.obs.tissue == "Marrow")
    & (~tm_facs.obs.cell_ontology_class.isna())
    & (tm_facs.obs.sex == "female")
].copy()

tm_droplet.obs["tech"] = "10x"
tm_facs.obs["tech"] = "SS2"
```

Example 17 (python):
```python
tm_droplet.shape, tm_facs.shape
```

Example 18 (python):
```python
tm_droplet.shape, tm_facs.shape
```

Example 19 (unknown):
```unknown
((11707, 20138), (4200, 22966))
```

Example 20 (unknown):
```unknown
((11707, 20138), (4200, 22966))
```

Example 21 (python):
```python
gene_len = pd.read_csv(
    "https://raw.githubusercontent.com/chenlingantelope/HarmonizationSCANVI/master/data/gene_len.txt",
    delimiter=" ",
    header=None,
    index_col=0,
)
gene_len.head()
```

Example 22 (python):
```python
gene_len = pd.read_csv(
    "https://raw.githubusercontent.com/chenlingantelope/HarmonizationSCANVI/master/data/gene_len.txt",
    delimiter=" ",
    header=None,
    index_col=0,
)
gene_len.head()
```

Example 23 (python):
```python
gene_len = gene_len.reindex(tm_facs.var.index).dropna()
tm_facs = tm_facs[:, gene_len.index]
assert (tm_facs.var.index == gene_len.index).sum() == tm_facs.shape[1]
tm_facs.X = tm_facs.X / gene_len[1].values * np.median(gene_len[1].values)
# round to integer
tm_facs.X = np.rint(tm_facs.X)
```

Example 24 (python):
```python
gene_len = gene_len.reindex(tm_facs.var.index).dropna()
tm_facs = tm_facs[:, gene_len.index]
assert (tm_facs.var.index == gene_len.index).sum() == tm_facs.shape[1]
tm_facs.X = tm_facs.X / gene_len[1].values * np.median(gene_len[1].values)
# round to integer
tm_facs.X = np.rint(tm_facs.X)
```

Example 25 (python):
```python
adata = anndata.concat([tm_droplet, tm_facs])
adata.layers["counts"] = adata.X.copy()
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # keep full dimension safe
sc.pp.highly_variable_genes(
    adata,
    flavor="seurat_v3",
    n_top_genes=2000,
    layer="counts",
    batch_key="tech",
    subset=True,
)
```

Example 26 (python):
```python
adata = anndata.concat([tm_droplet, tm_facs])
adata.layers["counts"] = adata.X.copy()
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # keep full dimension safe
sc.pp.highly_variable_genes(
    adata,
    flavor="seurat_v3",
    n_top_genes=2000,
    layer="counts",
    batch_key="tech",
    subset=True,
)
```

Example 27 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="tech")
```

Example 28 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="tech")
```

Example 29 (python):
```python
scvi_model = scvi.model.SCVI(adata, n_layers=2, n_latent=30)
```

Example 30 (python):
```python
scvi_model = scvi.model.SCVI(adata, n_layers=2, n_latent=30)
```

Example 31 (unknown):
```unknown
scvi_model.train()
```

Example 32 (unknown):
```unknown
scvi_model.train()
```

Example 33 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
adata.obsm[SCVI_LATENT_KEY] = scvi_model.get_latent_representation()
```

Example 34 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
adata.obsm[SCVI_LATENT_KEY] = scvi_model.get_latent_representation()
```

Example 35 (python):
```python
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 36 (python):
```python
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 37 (python):
```python
sc.pl.umap(
    adata,
    color=["tech"],
    frameon=False,
    ncols=1,
)
sc.pl.umap(
    adata,
    color=["cell_ontology_class"],
    frameon=False,
    ncols=1,
)
```

Example 38 (python):
```python
sc.pl.umap(
    adata,
    color=["tech"],
    frameon=False,
    ncols=1,
)
sc.pl.umap(
    adata,
    color=["cell_ontology_class"],
    frameon=False,
    ncols=1,
)
```

Example 39 (unknown):
```unknown
RandomForestClassifer
```

Example 40 (unknown):
```unknown
'celltype_scanvi'
```

Example 41 (unknown):
```unknown
'celltype_scanvi'
```

Example 42 (python):
```python
SCANVI_CELLTYPE_KEY = "celltype_scanvi"

adata.obs[SCANVI_CELLTYPE_KEY] = "Unknown"
ss2_mask = adata.obs["tech"] == "SS2"
adata.obs[SCANVI_CELLTYPE_KEY][ss2_mask] = adata.obs.cell_ontology_class[ss2_mask].values
```

Example 43 (python):
```python
SCANVI_CELLTYPE_KEY = "celltype_scanvi"

adata.obs[SCANVI_CELLTYPE_KEY] = "Unknown"
ss2_mask = adata.obs["tech"] == "SS2"
adata.obs[SCANVI_CELLTYPE_KEY][ss2_mask] = adata.obs.cell_ontology_class[ss2_mask].values
```

Example 44 (python):
```python
np.unique(adata.obs[SCANVI_CELLTYPE_KEY], return_counts=True)
```

Example 45 (python):
```python
np.unique(adata.obs[SCANVI_CELLTYPE_KEY], return_counts=True)
```

Example 46 (unknown):
```unknown
(array(['CD4-positive, alpha-beta T cell', 'NK cell', 'Unknown',
        'basophil', 'early pro-B cell', 'granulocyte',
        'granulocyte monocyte progenitor cell', 'granulocytopoietic cell',
        'hematopoietic stem cell', 'immature B cell', 'late pro-B cell',
        'lymphoid progenitor cell', 'macrophage',
        'mature alpha-beta T cell',
        'megakaryocyte-erythroid progenitor cell', 'naive B cell',
        'precursor B cell', 'promonocyte'], dtype=object),
 array([  107,   139, 11707,    26,    24,   773,    52,    67,   894,
          281,   132,    13,   136,   150,    22,   740,   321,   323]))
```

Example 47 (unknown):
```unknown
(array(['CD4-positive, alpha-beta T cell', 'NK cell', 'Unknown',
        'basophil', 'early pro-B cell', 'granulocyte',
        'granulocyte monocyte progenitor cell', 'granulocytopoietic cell',
        'hematopoietic stem cell', 'immature B cell', 'late pro-B cell',
        'lymphoid progenitor cell', 'macrophage',
        'mature alpha-beta T cell',
        'megakaryocyte-erythroid progenitor cell', 'naive B cell',
        'precursor B cell', 'promonocyte'], dtype=object),
 array([  107,   139, 11707,    26,    24,   773,    52,    67,   894,
          281,   132,    13,   136,   150,    22,   740,   321,   323]))
```

Example 48 (python):
```python
scanvi_model = scvi.model.SCANVI.from_scvi_model(
    scvi_model,
    adata=adata,
    unlabeled_category="Unknown",
    labels_key=SCANVI_CELLTYPE_KEY,
)
```

Example 49 (python):
```python
scanvi_model = scvi.model.SCANVI.from_scvi_model(
    scvi_model,
    adata=adata,
    unlabeled_category="Unknown",
    labels_key=SCANVI_CELLTYPE_KEY,
)
```

Example 50 (unknown):
```unknown
scanvi_model.train(max_epochs=20, n_samples_per_label=100)
```

Example 51 (unknown):
```unknown
scanvi_model.train(max_epochs=20, n_samples_per_label=100)
```

Example 52 (unknown):
```unknown
INFO     Training for 20 epochs.
```

Example 53 (unknown):
```unknown
INFO     Training for 20 epochs.
```

Example 54 (python):
```python
SCANVI_LATENT_KEY = "X_scANVI"
SCANVI_PREDICTION_KEY = "C_scANVI"

adata.obsm[SCANVI_LATENT_KEY] = scanvi_model.get_latent_representation(adata)
adata.obs[SCANVI_PREDICTION_KEY] = scanvi_model.predict(adata)
```

Example 55 (python):
```python
SCANVI_LATENT_KEY = "X_scANVI"
SCANVI_PREDICTION_KEY = "C_scANVI"

adata.obsm[SCANVI_LATENT_KEY] = scanvi_model.get_latent_representation(adata)
adata.obs[SCANVI_PREDICTION_KEY] = scanvi_model.predict(adata)
```

Example 56 (python):
```python
sc.pp.neighbors(adata, use_rep=SCANVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 57 (python):
```python
sc.pp.neighbors(adata, use_rep=SCANVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 58 (python):
```python
# in order to make colors matchup
adata.obs.C_scANVI = pd.Categorical(
    adata.obs.C_scANVI.values, categories=adata.obs.cell_ontology_class.cat.categories
)
```

Example 59 (python):
```python
# in order to make colors matchup
adata.obs.C_scANVI = pd.Categorical(
    adata.obs.C_scANVI.values, categories=adata.obs.cell_ontology_class.cat.categories
)
```

Example 60 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_ontology_class", SCANVI_PREDICTION_KEY],
    frameon=False,
    ncols=1,
    palette=adata.uns["cell_ontology_class_colors"],
)
```

Example 61 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_ontology_class", SCANVI_PREDICTION_KEY],
    frameon=False,
    ncols=1,
    palette=adata.uns["cell_ontology_class_colors"],
)
```

Example 62 (python):
```python
df = adata.obs.groupby(["cell_ontology_class", SCANVI_PREDICTION_KEY]).size().unstack(fill_value=0)
```

Example 63 (python):
```python
df = adata.obs.groupby(["cell_ontology_class", SCANVI_PREDICTION_KEY]).size().unstack(fill_value=0)
```

Example 64 (python):
```python
conf_mat = df / df.sum(axis=1).values[:, np.newaxis]
```

Example 65 (python):
```python
conf_mat = df / df.sum(axis=1).values[:, np.newaxis]
```

Example 66 (python):
```python
plt.figure(figsize=(8, 8))
_ = plt.pcolor(conf_mat)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 67 (python):
```python
plt.figure(figsize=(8, 8))
_ = plt.pcolor(conf_mat)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 68 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 69 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

---

## Differential expression on C. elegans data — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/scVI_DE_worm.html

**Contents:**
- Differential expression on C. elegans data
- Contents
- Differential expression on C. elegans data#
- Take a look at the gene descriptions#
- Selecting genes and loading data#
- Define and train the model#
- Get the latent space and compute UMAP#
- Performing Differential Expression in scVI#
  - Selecting cell subpopulations to compare#
  - Basic principle#
    - DE and log fold-changes#
    - DE testing#
  - Running DE analyses#
    - Running and understanding a DE run#
    - Main hyperparameters#
  - Volcano plot of change mode DE with p-values#
  - Heatmap of top expressed genes#

This notebook was contributed by Eduardo Beltrame @Munfred and edited by Romain Lopez, Adam Gayoso, and Pierre Boyeau.

Processing and visualizing 89k cells from Packer et al. 2019 C. elegans 10xv2 single cell data

Original article: A lineage-resolved molecular atlas of C. elegans embryogenesis at single-cell resolution

https://science.sciencemag.org/content/365/6459/eaax1971.long

The anndata object we provide has 89,701 cells and 20,222 genes. It includes short gene descriptions from WormBase that will show up when mousing over the interactive plots.

Loading the data from anndata containing cell labels and gene descriptions

Training the model with batch labels for integration with scVI

Retrieving the scVI latent space and imputed values

Visualize the latent space with an interactive t-SNE plot using Plotly

Perform differential expression and visualize with interactive volcano plot and heatmap using Plotly

This notebook was designed to be run in Google Colab.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

The gene descriptions were taken using the WormBase API.

We use the utility scvi.data.poisson_gene_selection to select genes according to their dropout rate, which is a simple and scalable approach to select genes.

This method was described by Andrews & Hemberg in the article M3Drop: dropout-based feature selection for scRNASeq : https://academic.oup.com/bioinformatics/article/35/16/2865/5258099

This method modifies the adata to add the following fields:

Gene selection is an important step to obtain relevant cell representations with scVI. Generally, selecting the top few thousands top-ranking genes predicted by a gene selection tool suffice to obtain good performance.

Increasing the number of selected genes may be required in some applications, e.g., to increase the number of considered genes for differential expression. Note, however, that this will increase the time required to reach convergence and GPU memory load. It may also require to tune scVI’s model hyperparameters (see the autotune tutorial)

Alternatives to the Poisson gene selection can be used, e.g., via scanpy or seurat.

For general pre-processing for various datatypes used by scvi-tools models, see the preprocessing tutorial.

Differential expression (DE) analysis is used to quantify the differences in gene expression across subpopulations of genes. If we have two sets of cells \(A\) and \(B\), a DE test is typically used to predict two things for each gene:

Whether the gene’s expression levels are significantly different in the A and B sets of cells.

An effect size that quantifies the strength of the differential expression.

Once trained, scVI can natively perform both of these tasks. Additionally, its differential expression module can account for batch effects and filter DE genes expected to be of little relevance.

scVI provides several options to identify the two populations of interest.

scVI can natively be used to perform differential expression analyses to compare populations of cells, as described here and there. It achieves this by estimating the posterior distribution of the log fold-change (LFC) between subpopulations \(A\) and \(B\). Specifically, for a given gene g, scVI calculates the LFC as the difference between the logarithm of its expression level in population A, denoted by \(h_g^A\), and the logarithm of its expression level in population B, denoted by \(h_g^B\).

The resulting value, denoted by \(\beta_g\), provides insights into the expression patterns of gene \(g\). Values close to zero indicate that the gene is expressed similarly in both populations, positive values suggest upregulation in population A and negative values indicate downregulation in population A. This information can be used to better understand the biological mechanisms underlying the differences between the two cell populations.

In addition to estimating the LFC, scVI can also detect which genes have significant expression patterns. To tag which genes are differentially expressed, scVI tests the following competing hypotheses \(M_{1, g}: \beta_g \in [-\delta, \delta]\) and \(M_{2, g}: \beta_g \in (-\infty, -\delta) \cup (\delta, \infty)\). Here, \(\delta\) denotes a small LFC threshold, such that \(\beta_g \in [-\delta, \delta]\) is evidence that the gene is equally expressed in the two subpopulations.

Differentially expressed genes are identified by computing the posterior probability of \(M_{2, g}\).

A simple DE analysis can then be performed using the following command

4000 rows × 19 columns

This method returns a pandas DataFrame, where each row corresponds to a gene. The most important columns of this dataframe are the following. proba_de, which captures the posterior probability of \(M_{2, g}\) that the gene is differentially expressed. Values close to one indicate that the gene is DE; lfc_mean and lfc_median, respectively denoting the mean and the median of the posterior distribution of \(\beta_g\). Positive values of the LFC signify that the gene is upregulated in idx1; is_de_fdr_0.05 is True when the gene is tagged DE after FDR correction at target level \(\alpha=0.05\). The target level can be adjusted by specifying fdr_target in the differential_expression method.

Additional parameters can be tuned in specific applications.

weights, which can correspond to ”uniform” or ”importance” specify how normalized gene expressions in the two subpopulations are computed. The ”importance” flavor is specifically designed to provide FDR-calibrated gene sets, but may be overkill if you only aim to rank genes (via their LFC for instance).

filter_outlier_cells filters out outlier cells prior to computing normalized gene expressions. It is important to set this parameter to True when weights='importance'.

delta allows to specify \(\delta\), which is used to detect differentially expressed genes. It can also be set automatically using delta=None

pseudocounts, which is zero by default, but can be set to a small value (e.g., 1e-6) when many detected DE genes are seldom expressed in the compared populations.

batch_correction, which should be set to True to account for batch effects. This only makes sense when idx1 and idx2 denote cells coming from overlapping batches.

The exact function of these parameters is described here.

Contrary to the uniform flavor, the importance flavor returns sharper posterior probability scores (posterior probability near 0 or 1, respectively in case of equal expression or differential expression).

Now we perform DE between each cell type vs all other cells and make a heatmap of the result.

We focus on cell-types with at least 500 cells, and which have annotations to facilitate heatmap visualization

Integration and label transfer with Tabula Muris

Annotation with CellAssign

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
A lineage-resolved molecular atlas of C. elegans embryogenesis at single-cell resolution
```

Example 2 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 4 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 5 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 6 (python):
```python
import os
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotnine as p9
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 7 (python):
```python
import os
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotnine as p9
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 8 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 9 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 10 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
```

Example 11 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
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
adata_path = os.path.join(save_dir.name, "packer2019.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://github.com/Munfred/wormcells-site/releases/download/packer2019/packer2019.h5ad",
)
adata
```

Example 15 (python):
```python
adata_path = os.path.join(save_dir.name, "packer2019.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://github.com/Munfred/wormcells-site/releases/download/packer2019/packer2019.h5ad",
)
adata
```

Example 16 (unknown):
```unknown
AnnData object with n_obs × n_vars = 89701 × 20222
    obs: 'cell', 'numi', 'time_point', 'batch', 'size_factor', 'cell_type', 'cell_subtype', 'plot_cell_type', 'raw_embryo_time', 'embryo_time', 'embryo_time_bin', 'raw_embryo_time_bin', 'lineage', 'passed_qc'
    var: 'gene_id', 'gene_name', 'gene_description'
```

Example 17 (unknown):
```unknown
AnnData object with n_obs × n_vars = 89701 × 20222
    obs: 'cell', 'numi', 'time_point', 'batch', 'size_factor', 'cell_type', 'cell_subtype', 'plot_cell_type', 'raw_embryo_time', 'embryo_time', 'embryo_time_bin', 'raw_embryo_time_bin', 'lineage', 'passed_qc'
    var: 'gene_id', 'gene_name', 'gene_description'
```

Example 18 (python):
```python
display(adata.var.head().style.set_properties(subset=["gene_description"], **{"width": "600px"}))
```

Example 19 (python):
```python
display(adata.var.head().style.set_properties(subset=["gene_description"], **{"width": "600px"}))
```

Example 20 (unknown):
```unknown
scvi.data.poisson_gene_selection
```

Example 21 (unknown):
```unknown
M3Drop: dropout-based feature selection for scRNASeq
```

Example 22 (unknown):
```unknown
highly_variable                   # boolean true for chosen genes
observed_fraction_zeros	       # fraction of observed zeros per gene
expected_fraction_zeros	       # expected fraction of observed zeros per gene
prob_zero_enriched_nbatches	   # If batch_key is given, this denotes in how many batches genes are detected as zero enriched
prob_zero_enrichment	          # Probability of zero enrichment, median across batches in the case of multiple batches
prob_zero_enrichment_rank         # Rank of the gene according to probability of zero enrichment
```

Example 23 (unknown):
```unknown
highly_variable                   # boolean true for chosen genes
observed_fraction_zeros	       # fraction of observed zeros per gene
expected_fraction_zeros	       # expected fraction of observed zeros per gene
prob_zero_enriched_nbatches	   # If batch_key is given, this denotes in how many batches genes are detected as zero enriched
prob_zero_enrichment	          # Probability of zero enrichment, median across batches in the case of multiple batches
prob_zero_enrichment_rank         # Rank of the gene according to probability of zero enrichment
```

Example 24 (python):
```python
scvi.data.poisson_gene_selection(adata)
adata.var.head()
```

Example 25 (python):
```python
scvi.data.poisson_gene_selection(adata)
adata.var.head()
```

Example 26 (python):
```python
adata = adata[:, adata.var["highly_variable"]]  # focus on selected genes
adata.layers["counts"] = adata.X.copy().tocsr()  # converts to CSR format, preserve counts

scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")  # prepare data for scVI
```

Example 27 (python):
```python
adata = adata[:, adata.var["highly_variable"]]  # focus on selected genes
adata.layers["counts"] = adata.X.copy().tocsr()  # converts to CSR format, preserve counts

scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")  # prepare data for scVI
```

Example 28 (python):
```python
model = scvi.model.SCVI(
    adata, gene_likelihood="nb"
)  # We use Negative Binomial count likelihoods, following Boyeau et al., 2023.
model.train(
    check_val_every_n_epoch=1,
    max_epochs=400,
    early_stopping=True,
    early_stopping_patience=20,
    early_stopping_monitor="elbo_validation",
)
```

Example 29 (python):
```python
model = scvi.model.SCVI(
    adata, gene_likelihood="nb"
)  # We use Negative Binomial count likelihoods, following Boyeau et al., 2023.
model.train(
    check_val_every_n_epoch=1,
    max_epochs=400,
    early_stopping=True,
    early_stopping_patience=20,
    early_stopping_monitor="elbo_validation",
)
```

Example 30 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 20 records. Best score: 2076.785. Signaling Trainer to stop.
```

Example 31 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 20 records. Best score: 2076.785. Signaling Trainer to stop.
```

Example 32 (python):
```python
# Ensure convergence
train_test_results = model.history["elbo_train"]
train_test_results["elbo_validation"] = model.history["elbo_validation"]
train_test_results.iloc[10:].plot(logy=True)  # exclude first 10 epochs
plt.show()
```

Example 33 (python):
```python
# Ensure convergence
train_test_results = model.history["elbo_train"]
train_test_results["elbo_validation"] = model.history["elbo_validation"]
train_test_results.iloc[10:].plot(logy=True)  # exclude first 10 epochs
plt.show()
```

Example 34 (python):
```python
SCVI_LATENT_KEY = "X_scVI"

latent = model.get_latent_representation()
adata.obsm[SCVI_LATENT_KEY] = latent
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata)
sc.pl.umap(adata, color="cell_type")
```

Example 35 (python):
```python
SCVI_LATENT_KEY = "X_scVI"

latent = model.get_latent_representation()
adata.obsm[SCVI_LATENT_KEY] = latent
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata)
sc.pl.umap(adata, color="cell_type")
```

Example 36 (python):
```python
# let's take a look at abundances of different cell types
adata.obs["cell_type"].value_counts()
```

Example 37 (python):
```python
# let's take a look at abundances of different cell types
adata.obs["cell_type"].value_counts()
```

Example 38 (unknown):
```unknown
cell_type
nan                               35052
Body_wall_muscle                  17520
Hypodermis                         7746
Ciliated_amphid_neuron             6090
Ciliated_non_amphid_neuron         4468
Seam_cell                          2766
Pharyngeal_muscle                  2562
Glia                               1857
Intestine                          1732
Pharyngeal_neuron                  1471
Pharyngeal_marginal_cell            911
Coelomocyte                         787
Pharyngeal_gland                    786
GLR                                 768
Intestinal_and_rectal_muscle        568
Germline                            499
Pharyngeal_intestinal_valve         493
Arcade_cell                         434
Z1_Z4                               372
Rectal_cell                         327
M_cell                              315
ABarpaaa_lineage                    273
Rectal_gland                        265
Excretory_cell                      215
Excretory_gland                     205
hmc                                 189
hmc_homolog                         155
T                                   141
hmc_and_homolog                     122
Parent_of_exc_gland_AVK             114
hyp1V_and_ant_arc_V                 112
Excretory_duct_and_pore              91
Parent_of_hyp1V_and_ant_arc_V        75
G2_and_W_blasts                      72
Excretory_cell_parent                62
Parent_of_exc_duct_pore_DB_1_3       61
XXX                                  25
Name: count, dtype: int64
```

Example 39 (unknown):
```unknown
cell_type
nan                               35052
Body_wall_muscle                  17520
Hypodermis                         7746
Ciliated_amphid_neuron             6090
Ciliated_non_amphid_neuron         4468
Seam_cell                          2766
Pharyngeal_muscle                  2562
Glia                               1857
Intestine                          1732
Pharyngeal_neuron                  1471
Pharyngeal_marginal_cell            911
Coelomocyte                         787
Pharyngeal_gland                    786
GLR                                 768
Intestinal_and_rectal_muscle        568
Germline                            499
Pharyngeal_intestinal_valve         493
Arcade_cell                         434
Z1_Z4                               372
Rectal_cell                         327
M_cell                              315
ABarpaaa_lineage                    273
Rectal_gland                        265
Excretory_cell                      215
Excretory_gland                     205
hmc                                 189
hmc_homolog                         155
T                                   141
hmc_and_homolog                     122
Parent_of_exc_gland_AVK             114
hyp1V_and_ant_arc_V                 112
Excretory_duct_and_pore              91
Parent_of_hyp1V_and_ant_arc_V        75
G2_and_W_blasts                      72
Excretory_cell_parent                62
Parent_of_exc_duct_pore_DB_1_3       61
XXX                                  25
Name: count, dtype: int64
```

Example 40 (python):
```python
cell_type_1 = "Ciliated_non_amphid_neuron"
cell_idx1 = adata.obs["cell_type"] == cell_type_1
print(sum(cell_idx1), "cells of type", cell_type_1)

cell_type_2 = "Intestine"
cell_idx2 = adata.obs["cell_type"] == cell_type_2
print(sum(cell_idx2), "cells of type", cell_type_2)

# or equivalently, provide a string of the form "my_celltype_column == 'desired_celltype'"
# cell_idx1 = "cell_type == 'Ciliated_non_amphid_neuron'"
# cell_idx2 = "cell_type == 'Intestine'"
```

Example 41 (python):
```python
cell_type_1 = "Ciliated_non_amphid_neuron"
cell_idx1 = adata.obs["cell_type"] == cell_type_1
print(sum(cell_idx1), "cells of type", cell_type_1)

cell_type_2 = "Intestine"
cell_idx2 = adata.obs["cell_type"] == cell_type_2
print(sum(cell_idx2), "cells of type", cell_type_2)

# or equivalently, provide a string of the form "my_celltype_column == 'desired_celltype'"
# cell_idx1 = "cell_type == 'Ciliated_non_amphid_neuron'"
# cell_idx2 = "cell_type == 'Intestine'"
```

Example 42 (unknown):
```unknown
4468 cells of type Ciliated_non_amphid_neuron
1732 cells of type Intestine
```

Example 43 (unknown):
```unknown
4468 cells of type Ciliated_non_amphid_neuron
1732 cells of type Intestine
```

Example 44 (unknown):
```unknown
de_change = model.differential_expression(idx1=cell_idx1, idx2=cell_idx2, mode="change")
de_change
```

Example 45 (unknown):
```unknown
de_change = model.differential_expression(idx1=cell_idx1, idx2=cell_idx2, mode="change")
de_change
```

Example 46 (unknown):
```unknown
differential_expression
```

Example 47 (unknown):
```unknown
weights='importance'
```

Example 48 (python):
```python
de_change_uniform = model.differential_expression(
    idx1=cell_idx1,  # we use the same cells as chosen before
    idx2=cell_idx2,
    weights="uniform",
    batch_correction=True,
    mode="change",
)

# manipulate the DE results for plotting
de_change_uniform["log10_pscore"] = np.log10(de_change_uniform["proba_not_de"])
de_change_uniform = de_change_uniform.join(adata.var, how="inner")
de_change_uniform.head()
```

Example 49 (python):
```python
de_change_uniform = model.differential_expression(
    idx1=cell_idx1,  # we use the same cells as chosen before
    idx2=cell_idx2,
    weights="uniform",
    batch_correction=True,
    mode="change",
)

# manipulate the DE results for plotting
de_change_uniform["log10_pscore"] = np.log10(de_change_uniform["proba_not_de"])
de_change_uniform = de_change_uniform.join(adata.var, how="inner")
de_change_uniform.head()
```

Example 50 (python):
```python
de_change_importance = model.differential_expression(
    idx1=cell_idx1,  # we use the same cells as chosen before
    idx2=cell_idx2,
    weights="importance",
    filter_outlier_cells=True,
    batch_correction=True,
    mode="change",
)

# manipulate the DE results for plotting
de_change_importance["log10_pscore"] = np.log10(de_change_importance["proba_not_de"])
de_change_importance = de_change_importance.join(adata.var, how="inner")
```

Example 51 (python):
```python
de_change_importance = model.differential_expression(
    idx1=cell_idx1,  # we use the same cells as chosen before
    idx2=cell_idx2,
    weights="importance",
    filter_outlier_cells=True,
    batch_correction=True,
    mode="change",
)

# manipulate the DE results for plotting
de_change_importance["log10_pscore"] = np.log10(de_change_importance["proba_not_de"])
de_change_importance = de_change_importance.join(adata.var, how="inner")
```

Example 52 (python):
```python
de_comp = pd.concat(
    [
        de_change_importance.assign(flavor="importance"),
        de_change_uniform.assign(flavor="uniform"),
    ]
)
de_comp["gene_type"] = "Other"
de_comp.loc[lambda x: x["gene_name"].str.contains("rpl-"), "gene_type"] = "RPL"
de_comp.loc[lambda x: x["gene_name"].str.contains("ceh-"), "gene_type"] = "CEH"
de_comp.loc[lambda x: x["gene_name"].str.contains("flp-"), "gene_type"] = "FPL"

(
    p9.ggplot(de_comp, p9.aes("lfc_mean", "-log10_pscore", color="gene_type"))
    + p9.geom_point(
        de_comp.query("gene_type == 'Other'"), alpha=0.5
    )  # Plot other genes with transparence
    + p9.geom_point(de_comp.query("gene_type != 'Other'"))
    + p9.labs(x="LFC mean", y="Significance score (higher is more significant)")
    + p9.facet_wrap("flavor")
)
```

Example 53 (python):
```python
de_comp = pd.concat(
    [
        de_change_importance.assign(flavor="importance"),
        de_change_uniform.assign(flavor="uniform"),
    ]
)
de_comp["gene_type"] = "Other"
de_comp.loc[lambda x: x["gene_name"].str.contains("rpl-"), "gene_type"] = "RPL"
de_comp.loc[lambda x: x["gene_name"].str.contains("ceh-"), "gene_type"] = "CEH"
de_comp.loc[lambda x: x["gene_name"].str.contains("flp-"), "gene_type"] = "FPL"

(
    p9.ggplot(de_comp, p9.aes("lfc_mean", "-log10_pscore", color="gene_type"))
    + p9.geom_point(
        de_comp.query("gene_type == 'Other'"), alpha=0.5
    )  # Plot other genes with transparence
    + p9.geom_point(de_comp.query("gene_type != 'Other'"))
    + p9.labs(x="LFC mean", y="Significance score (higher is more significant)")
    + p9.facet_wrap("flavor")
)
```

Example 54 (unknown):
```unknown
# here we do a 1-vs-all DE test, which compares each cell type with all others
# this returns the concatenation of all 1vsall results, contained in a DataFrame
change_per_cluster_de = model.differential_expression(groupby="cell_type", mode="change")
```

Example 55 (unknown):
```unknown
# here we do a 1-vs-all DE test, which compares each cell type with all others
# this returns the concatenation of all 1vsall results, contained in a DataFrame
change_per_cluster_de = model.differential_expression(groupby="cell_type", mode="change")
```

Example 56 (python):
```python
cell_types = (
    adata.obs["cell_type"]
    .value_counts()
    # .loc[lambda x: (x >= 500) & (x.index != "nan")]
    .loc[lambda x: x.index != "nan"]
    .to_frame("n_cells")
)
cell_types.loc[:, "associated_test"] = cell_types.index.astype(str) + " vs Rest"
```

Example 57 (python):
```python
cell_types = (
    adata.obs["cell_type"]
    .value_counts()
    # .loc[lambda x: (x >= 500) & (x.index != "nan")]
    .loc[lambda x: x.index != "nan"]
    .to_frame("n_cells")
)
cell_types.loc[:, "associated_test"] = cell_types.index.astype(str) + " vs Rest"
```

Example 58 (python):
```python
# This cell extracts list of top 5 upregulated genes for every cell-type
marker_genes = (
    change_per_cluster_de.reset_index()
    .loc[lambda x: x.comparison.isin(cell_types.associated_test.values)]
    .groupby("comparison")
    .apply(
        lambda x: x.sort_values("lfc_mean", ascending=False).iloc[:5]
    )  # Select top 5 DE genes per comparison
    .reset_index(drop=True)["index"]
    .unique()
)
```

Example 59 (python):
```python
# This cell extracts list of top 5 upregulated genes for every cell-type
marker_genes = (
    change_per_cluster_de.reset_index()
    .loc[lambda x: x.comparison.isin(cell_types.associated_test.values)]
    .groupby("comparison")
    .apply(
        lambda x: x.sort_values("lfc_mean", ascending=False).iloc[:5]
    )  # Select top 5 DE genes per comparison
    .reset_index(drop=True)["index"]
    .unique()
)
```

Example 60 (python):
```python
adata_log = adata[adata.obs.cell_type.isin(cell_types.index.values)].copy()
sc.pp.normalize_total(adata_log)
sc.pp.log1p(adata_log)
sc.pl.dotplot(adata_log, marker_genes, groupby="cell_type")
```

Example 61 (python):
```python
adata_log = adata[adata.obs.cell_type.isin(cell_types.index.values)].copy()
sc.pp.normalize_total(adata_log)
sc.pp.log1p(adata_log)
sc.pl.dotplot(adata_log, marker_genes, groupby="cell_type")
```

---

## Identification of zero-inflated genes — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/AutoZI_tutorial.html

**Contents:**
- Identification of zero-inflated genes
- Contents
- Identification of zero-inflated genes#
- Imports, data loading and preparation#
- Analyze gene-specific ZI#
- Analyze gene-cell-type-specific ZI#

AutoZI is a deep generative model adapted from scVI allowing a gene-specific treatment of zero-inflation. For each gene \(g\), AutoZI notably learns the distribution of a random variable \(\delta_g\) which denotes the probability that gene \(g\) is not zero-inflated. In this notebook, we present the use of the model on a PBMC dataset.

More details about AutoZI can be found in : https://www.biorxiv.org/content/10.1101/794875v2

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

In AutoZI, all \(\delta_g\)’s follow a common \(\text{Beta}(\alpha,\beta)\) prior distribution where \(\alpha,\beta \in (0,1)\) and the zero-inflation probability in the ZINB component is bounded below by \(\tau_{\text{dropout}} \in (0,1)\). AutoZI is encoded by the AutoZIVAE class whose inputs, besides the size of the dataset, are \(\alpha\) (alpha_prior), \(\beta\) (beta_prior), \(\tau_{\text{dropout}}\) (minimal_dropout). By default, we set \(\alpha = 0.5, \beta = 0.5, \tau_{\text{dropout}} = 0.01\).

Note : we can learn \(\alpha,\beta\) in an Empirical Bayes fashion, which is possible by setting alpha_prior = None and beta_prior = None

We fit, for each gene \(g\), an approximate posterior distribution \(q(\delta_g) = \text{Beta}(\alpha^g,\beta^g)\) (with \(\alpha^g,\beta^g \in (0,1)\)) on which we rely. We retrieve \(\alpha^g,\beta^g\) for all genes \(g\) (and \(\alpha,\beta\), if learned) as numpy arrays using the method get_alphas_betas of AutoZIVAE.

Now that we obtained fitted \(\alpha^g,\beta^g\), different metrics are possible. Bayesian decision theory suggests us the posterior probability of the zero-inflation hypothesis \(q(\delta_g < 0.5)\), but also other metrics such as the mean wrt \(q\) of \(\delta_g\) are possible. We focus on the former. We decide that gene \(g\) is ZI if and only if \(q(\delta_g < 0.5)\) is greater than a given threshold, say \(0.5\). We may note that it is equivalent to \(\alpha^g < \beta^g\). From this we can deduce the fraction of predicted ZI genes in the dataset.

We noted that predictions were less accurate for genes \(g\) whose average expressions - or predicted NB means, equivalently - were low. Indeed, genes assumed not to be ZI were more often predicted as ZI for such low average expressions. A threshold of 1 proved reasonable to separate genes predicted with more or less accuracy. Hence we may want to focus on predictions for genes with average expression above 1.

One may argue that zero-inflation should also be treated on the cell-type (or ‘label’) level, in addition to the gene level. AutoZI can be extended by assuming a random variable \(\delta_{gc}\) for each gene \(g\) and cell type \(c\) which denotes the probability that gene \(g\) is not zero-inflated in cell-type \(c\). The analysis above can be extended to this new scale.

Topic Modeling with Amortized LDA

Integration of scRNA-seq data with substantial batch effects using sysVI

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

import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scipy.stats import beta
```

Example 6 (python):
```python
import tempfile

import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scipy.stats import beta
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

Example 13 (python):
```python
adata = scvi.data.pbmc_dataset(save_path=save_dir.name)
adata.layers["counts"] = adata.X.copy()
scvi.data.poisson_gene_selection(
    adata,
    n_top_genes=1000,
    batch_key="batch",
    subset=True,
    layer="counts",
)
scvi.model.AUTOZI.setup_anndata(
    adata,
    labels_key="str_labels",
    batch_key="batch",
    layer="counts",
)
```

Example 14 (python):
```python
adata = scvi.data.pbmc_dataset(save_path=save_dir.name)
adata.layers["counts"] = adata.X.copy()
scvi.data.poisson_gene_selection(
    adata,
    n_top_genes=1000,
    batch_key="batch",
    subset=True,
    layer="counts",
)
scvi.model.AUTOZI.setup_anndata(
    adata,
    labels_key="str_labels",
    batch_key="batch",
    layer="counts",
)
```

Example 15 (python):
```python
INFO     Downloading file at /tmp/tmp81rsicr0/gene_info_pbmc.csv
INFO     Downloading file at /tmp/tmp81rsicr0/pbmc_metadata.pickle
INFO     Downloading file at /tmp/tmp81rsicr0/pbmc8k/filtered_gene_bc_matrices.tar.gz
INFO     Extracting tar file
INFO     Removing extracted data at /tmp/tmp81rsicr0/pbmc8k/filtered_gene_bc_matrices
INFO     Downloading file at /tmp/tmp81rsicr0/pbmc4k/filtered_gene_bc_matrices.tar.gz
INFO     Extracting tar file
INFO     Removing extracted data at /tmp/tmp81rsicr0/pbmc4k/filtered_gene_bc_matrices
```

Example 16 (python):
```python
INFO     Downloading file at /tmp/tmp81rsicr0/gene_info_pbmc.csv
INFO     Downloading file at /tmp/tmp81rsicr0/pbmc_metadata.pickle
INFO     Downloading file at /tmp/tmp81rsicr0/pbmc8k/filtered_gene_bc_matrices.tar.gz
INFO     Extracting tar file
INFO     Removing extracted data at /tmp/tmp81rsicr0/pbmc8k/filtered_gene_bc_matrices
INFO     Downloading file at /tmp/tmp81rsicr0/pbmc4k/filtered_gene_bc_matrices.tar.gz
INFO     Extracting tar file
INFO     Removing extracted data at /tmp/tmp81rsicr0/pbmc4k/filtered_gene_bc_matrices
```

Example 17 (unknown):
```unknown
alpha_prior
```

Example 18 (unknown):
```unknown
minimal_dropout
```

Example 19 (unknown):
```unknown
alpha_prior = None
```

Example 20 (unknown):
```unknown
beta_prior = None
```

Example 21 (python):
```python
model = scvi.model.AUTOZI(adata)
```

Example 22 (python):
```python
model = scvi.model.AUTOZI(adata)
```

Example 23 (unknown):
```unknown
get_alphas_betas
```

Example 24 (unknown):
```unknown
model.train(max_epochs=200, plan_kwargs={"lr": 1e-2})
```

Example 25 (unknown):
```unknown
model.train(max_epochs=200, plan_kwargs={"lr": 1e-2})
```

Example 26 (unknown):
```unknown
outputs = model.get_alphas_betas()
alpha_posterior = outputs["alpha_posterior"]
beta_posterior = outputs["beta_posterior"]
```

Example 27 (unknown):
```unknown
outputs = model.get_alphas_betas()
alpha_posterior = outputs["alpha_posterior"]
beta_posterior = outputs["beta_posterior"]
```

Example 28 (python):
```python
# Threshold (or Kzinb/Knb+Kzinb in paper)
threshold = 0.5

# q(delta_g < 0.5) probabilities
zi_probs = beta.cdf(0.5, alpha_posterior, beta_posterior)

# ZI genes
is_zi_pred = zi_probs > threshold

print("Fraction of predicted ZI genes :", is_zi_pred.mean())
```

Example 29 (python):
```python
# Threshold (or Kzinb/Knb+Kzinb in paper)
threshold = 0.5

# q(delta_g < 0.5) probabilities
zi_probs = beta.cdf(0.5, alpha_posterior, beta_posterior)

# ZI genes
is_zi_pred = zi_probs > threshold

print("Fraction of predicted ZI genes :", is_zi_pred.mean())
```

Example 30 (unknown):
```unknown
Fraction of predicted ZI genes : 0.842
```

Example 31 (unknown):
```unknown
Fraction of predicted ZI genes : 0.842
```

Example 32 (python):
```python
mask_sufficient_expression = (np.array(adata.X.mean(axis=0)) > 1.0).reshape(-1)
print("Fraction of genes with avg expression > 1 :", mask_sufficient_expression.mean())
print(
    "Fraction of predicted ZI genes with avg expression > 1 :",
    is_zi_pred[mask_sufficient_expression].mean(),
)
```

Example 33 (python):
```python
mask_sufficient_expression = (np.array(adata.X.mean(axis=0)) > 1.0).reshape(-1)
print("Fraction of genes with avg expression > 1 :", mask_sufficient_expression.mean())
print(
    "Fraction of predicted ZI genes with avg expression > 1 :",
    is_zi_pred[mask_sufficient_expression].mean(),
)
```

Example 34 (unknown):
```unknown
Fraction of genes with avg expression > 1 : 0.104
Fraction of predicted ZI genes with avg expression > 1 : 0.47115384615384615
```

Example 35 (unknown):
```unknown
Fraction of genes with avg expression > 1 : 0.104
Fraction of predicted ZI genes with avg expression > 1 : 0.47115384615384615
```

Example 36 (python):
```python
# Model definition
model_genelabel = scvi.model.AUTOZI(adata, dispersion="gene-label", zero_inflation="gene-label")

# Training
model_genelabel.train(max_epochs=200, plan_kwargs={"lr": 1e-2})

# Retrieve posterior distribution parameters
outputs_genelabel = model_genelabel.get_alphas_betas()
alpha_posterior_genelabel = outputs_genelabel["alpha_posterior"]
beta_posterior_genelabel = outputs_genelabel["beta_posterior"]
```

Example 37 (python):
```python
# Model definition
model_genelabel = scvi.model.AUTOZI(adata, dispersion="gene-label", zero_inflation="gene-label")

# Training
model_genelabel.train(max_epochs=200, plan_kwargs={"lr": 1e-2})

# Retrieve posterior distribution parameters
outputs_genelabel = model_genelabel.get_alphas_betas()
alpha_posterior_genelabel = outputs_genelabel["alpha_posterior"]
beta_posterior_genelabel = outputs_genelabel["beta_posterior"]
```

Example 38 (python):
```python
# q(delta_g < 0.5) probabilities
zi_probs_genelabel = beta.cdf(0.5, alpha_posterior_genelabel, beta_posterior_genelabel)

# ZI gene-cell-types
is_zi_pred_genelabel = zi_probs_genelabel > threshold

ct = adata.obs.str_labels.astype("category")
codes = np.unique(ct.cat.codes)
cats = ct.cat.categories
for ind_cell_type, cell_type in zip(codes, cats, strict=False):
    is_zi_pred_genelabel_here = is_zi_pred_genelabel[:, ind_cell_type]
    print(
        f"Fraction of predicted ZI genes for cell type {cell_type} :",
        is_zi_pred_genelabel_here.mean(),
        "\n",
    )
```

Example 39 (python):
```python
# q(delta_g < 0.5) probabilities
zi_probs_genelabel = beta.cdf(0.5, alpha_posterior_genelabel, beta_posterior_genelabel)

# ZI gene-cell-types
is_zi_pred_genelabel = zi_probs_genelabel > threshold

ct = adata.obs.str_labels.astype("category")
codes = np.unique(ct.cat.codes)
cats = ct.cat.categories
for ind_cell_type, cell_type in zip(codes, cats, strict=False):
    is_zi_pred_genelabel_here = is_zi_pred_genelabel[:, ind_cell_type]
    print(
        f"Fraction of predicted ZI genes for cell type {cell_type} :",
        is_zi_pred_genelabel_here.mean(),
        "\n",
    )
```

Example 40 (unknown):
```unknown
Fraction of predicted ZI genes for cell type B cells : 0.587 

Fraction of predicted ZI genes for cell type CD14+ Monocytes : 0.622 

Fraction of predicted ZI genes for cell type CD4 T cells : 0.613 

Fraction of predicted ZI genes for cell type CD8 T cells : 0.527 

Fraction of predicted ZI genes for cell type Dendritic Cells : 0.587 

Fraction of predicted ZI genes for cell type FCGR3A+ Monocytes : 0.539 

Fraction of predicted ZI genes for cell type Megakaryocytes : 0.616 

Fraction of predicted ZI genes for cell type NK cells : 0.524 

Fraction of predicted ZI genes for cell type Other : 0.648
```

Example 41 (unknown):
```unknown
Fraction of predicted ZI genes for cell type B cells : 0.587 

Fraction of predicted ZI genes for cell type CD14+ Monocytes : 0.622 

Fraction of predicted ZI genes for cell type CD4 T cells : 0.613 

Fraction of predicted ZI genes for cell type CD8 T cells : 0.527 

Fraction of predicted ZI genes for cell type Dendritic Cells : 0.587 

Fraction of predicted ZI genes for cell type FCGR3A+ Monocytes : 0.539 

Fraction of predicted ZI genes for cell type Megakaryocytes : 0.616 

Fraction of predicted ZI genes for cell type NK cells : 0.524 

Fraction of predicted ZI genes for cell type Other : 0.648
```

Example 42 (python):
```python
# With avg expressions > 1
for ind_cell_type, cell_type in zip(codes, cats, strict=False):
    mask_sufficient_expression = (
        np.array(adata.X[adata.obs.str_labels.values.reshape(-1) == cell_type, :].mean(axis=0))
        > 1.0
    ).reshape(-1)
    print(
        f"Fraction of genes with avg expression > 1 for cell type {cell_type} :",
        mask_sufficient_expression.mean(),
    )
    is_zi_pred_genelabel_here = is_zi_pred_genelabel[mask_sufficient_expression, ind_cell_type]
    print(
        f"Fraction of predicted ZI genes with avg expression > 1 for cell type {cell_type} :",
        is_zi_pred_genelabel_here.mean(),
        "\n",
    )
```

Example 43 (python):
```python
# With avg expressions > 1
for ind_cell_type, cell_type in zip(codes, cats, strict=False):
    mask_sufficient_expression = (
        np.array(adata.X[adata.obs.str_labels.values.reshape(-1) == cell_type, :].mean(axis=0))
        > 1.0
    ).reshape(-1)
    print(
        f"Fraction of genes with avg expression > 1 for cell type {cell_type} :",
        mask_sufficient_expression.mean(),
    )
    is_zi_pred_genelabel_here = is_zi_pred_genelabel[mask_sufficient_expression, ind_cell_type]
    print(
        f"Fraction of predicted ZI genes with avg expression > 1 for cell type {cell_type} :",
        is_zi_pred_genelabel_here.mean(),
        "\n",
    )
```

Example 44 (unknown):
```unknown
Fraction of genes with avg expression > 1 for cell type B cells : 0.044
Fraction of predicted ZI genes with avg expression > 1 for cell type B cells : 0.2727272727272727 

Fraction of genes with avg expression > 1 for cell type CD14+ Monocytes : 0.123
Fraction of predicted ZI genes with avg expression > 1 for cell type CD14+ Monocytes : 0.24390243902439024 

Fraction of genes with avg expression > 1 for cell type CD4 T cells : 0.066
Fraction of predicted ZI genes with avg expression > 1 for cell type CD4 T cells : 0.21212121212121213 

Fraction of genes with avg expression > 1 for cell type CD8 T cells : 0.08
Fraction of predicted ZI genes with avg expression > 1 for cell type CD8 T cells : 0.2875 

Fraction of genes with avg expression > 1 for cell type Dendritic Cells : 0.397
Fraction of predicted ZI genes with avg expression > 1 for cell type Dendritic Cells : 0.41309823677581864 

Fraction of genes with avg expression > 1 for cell type FCGR3A+ Monocytes : 0.234
Fraction of predicted ZI genes with avg expression > 1 for cell type FCGR3A+ Monocytes : 0.34615384615384615 

Fraction of genes with avg expression > 1 for cell type Megakaryocytes : 0.231
Fraction of predicted ZI genes with avg expression > 1 for cell type Megakaryocytes : 0.45021645021645024 

Fraction of genes with avg expression > 1 for cell type NK cells : 0.106
Fraction of predicted ZI genes with avg expression > 1 for cell type NK cells : 0.20754716981132076 

Fraction of genes with avg expression > 1 for cell type Other : 0.21
Fraction of predicted ZI genes with avg expression > 1 for cell type Other : 0.42857142857142855
```

Example 45 (unknown):
```unknown
Fraction of genes with avg expression > 1 for cell type B cells : 0.044
Fraction of predicted ZI genes with avg expression > 1 for cell type B cells : 0.2727272727272727 

Fraction of genes with avg expression > 1 for cell type CD14+ Monocytes : 0.123
Fraction of predicted ZI genes with avg expression > 1 for cell type CD14+ Monocytes : 0.24390243902439024 

Fraction of genes with avg expression > 1 for cell type CD4 T cells : 0.066
Fraction of predicted ZI genes with avg expression > 1 for cell type CD4 T cells : 0.21212121212121213 

Fraction of genes with avg expression > 1 for cell type CD8 T cells : 0.08
Fraction of predicted ZI genes with avg expression > 1 for cell type CD8 T cells : 0.2875 

Fraction of genes with avg expression > 1 for cell type Dendritic Cells : 0.397
Fraction of predicted ZI genes with avg expression > 1 for cell type Dendritic Cells : 0.41309823677581864 

Fraction of genes with avg expression > 1 for cell type FCGR3A+ Monocytes : 0.234
Fraction of predicted ZI genes with avg expression > 1 for cell type FCGR3A+ Monocytes : 0.34615384615384615 

Fraction of genes with avg expression > 1 for cell type Megakaryocytes : 0.231
Fraction of predicted ZI genes with avg expression > 1 for cell type Megakaryocytes : 0.45021645021645024 

Fraction of genes with avg expression > 1 for cell type NK cells : 0.106
Fraction of predicted ZI genes with avg expression > 1 for cell type NK cells : 0.20754716981132076 

Fraction of genes with avg expression > 1 for cell type Other : 0.21
Fraction of predicted ZI genes with avg expression > 1 for cell type Other : 0.42857142857142855
```

---

## Integration of scRNA-seq data with substantial batch effects using sysVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/sysVI.html

**Contents:**
- Integration of scRNA-seq data with substantial batch effects using sysVI
- Contents
- Integration of scRNA-seq data with substantial batch effects using sysVI#
- Prepare data for integration#
  - Prepare features#
  - Prepare covariates#
- Train the model#
  - Inspect the losses to assess if the training was succesful#
- Integrated embedding#
- Reference mapping#
  - Build the model for reference mapping of the query data#
  - Reference-mapped embedding#
    - Reference-only embedding#

This tutorial shows how to integrate scRNA-seq datasets with substantial batch effects (here referred to as systems), such as cross-species, cross-technology (e.g. cells and nuclei), and primary tissue and in vitro model system (e.g. organoid) datasets. In this tutorial, we use the sysVI model that combines VampPrior and latent cycle-consistency loss on top of a cVAE to improve integration.

For more details on this method please see our paper Integrating single-cell RNA-seq datasets with substantial batch effects.

While sysVI is implemented in Python, users may decide to call it from R via the reticulate package as shown in the scvi-tools R-tutorials or to convert their data objects between R and Python with packages anndata2ri and zellkonverter to make use of sysVI directly in Python.

In general, it is important that the feature characteristics match across systems, as this is key for successful integration. For example, if you used the model on scRNA-seq data it needs to be correctly preprocessed, as described below, and similarly, if you tested it on other data types, such as image features, good preprocessing is likewise vital. Furthermore, please keep in mind that the model assumes Gaussian noise distribution of features.

For scRNA-seq data the integration should be performed on normalized and log-transformed data, with normalization being set to a fixed number of counts per cell. We recomend that data should be subsetted to HVGs before integration. In our paper we selected HVGs per system (e.g. species) with Scanpy function pp.highly_variable_genes using within-system batches as the batch_key, starting with genes present in all systems. Then, we took the intersection of HVGs across systems to obtain ~2000 shared HVGs. The here-used example data was already preprocessed accordingly and has normalized data in X.

For integration we must define covariates to be corrected for by the model. The batch_key covariate should represent the covariate capturing the substantial batch effects, also referred to as “system” in our publication. Besides system covariate, any other relatively weaker batch effects of a continuous or categorical nature can be corrected for as part of the standard conditioning within cVAE training. This can be for example samples within systems, denoted by obs column “batch” in the below example.

If you have more than one type of system, such as species and technology, you can try to set the system to their combination. For example, if integrating cell and nuclei data from mouse and human the systems should be: mouse-nuclei, mouse-cell, human-nuclei, human-cell. This system grouping should be likewise used for data preprocessing, such as HVG selection.

If the number of categories in additional categorical covariates is extensive, the one-hot encoding would lead to large memory usage. In this case, categorical covariates should be embedded by setting embed_cat = True during Model initialization, as explained below.

To embedd categorical covariates, the model can be initialized with embed_categorical_covariates=True as shown below. This will embed all categorical covariates, including batch_key.

We suggest that the model with the VampPrior and latent cycle-consistency is used, as shown below. However, if desired, the prior can be changed to standard normal distribution or the number of prior components for VampPrior can be modified during Model initialization. To disable cycle-consistency you can set the z_distance_cycle_weight to zero via plan_kwargs in train, which will then correspond to vanilla cVAE with the chosen prior.

To increase batch correction you can increase cycle-consistency loss weight and to improve biological preservation you can decrease the KL loss weight or also cycle-consistency loss weight. In a few cases we observed the best integration performance with cycle-consistency loss weight as high as 50, although the range of 2-10 was usually preferred.

The number of epochs can be reduced when using a dataset with more cells. Please inspect the loss plots below to confirm that the number of epochs is sufficient for the loss to stabilize.

Another thing to keep in mind is that model performance may vary depending on the used random seed, as reported in our paper. Thus, it may be beneficial to run a few (e.g. three) models with different random seeds and pick the best one. Random seed for scvi-tools can be set as shown below, before training the model.

Training loss is plotted in blue and validation loss (held out random cells) in orange. The two losses will be similar due to the cells being randomly sampled into training/validation set without any stratification that would create truly distinct training/validation cell populations.

The top row shows the whole training history while the bottom row shows a zoom-in into the epochs at the end of the training.

Below we show how to obtain the integrated embedding after the model is trained and visually assess cell type preservation and system integration. For more detailed evaluation examples and integration metrics see our paper.

Plot the integrated embedding with system and cell type information to assess the integration quality.

To inspect cell type preservation and system integration in more detail we suggest plotting cell types separately per system.

If some of the integrated datasets are missing cell type labels, they can be transferred with a KNN-based approach as shown in this tutorial.

This tutorial shows how to perform reference mapping with the sysVI model.

For more details about training a reference model, refer to the above sections. For more details about reference mapping, refer to the general tutorial for reference mapping with scvi-tools.

The sysVI model allows reference mapping with query containing new categories of additional covariates (categorical_covariate_keys), but not with new system categories (batch_key).

For the purpose of this tutorial the example dataset will be split into two parts: reference and query. Thus, a new reference model will be trained on the reference subset before performing mapping of the query.

First build a reference model. For more details on this refer to the above sections.

To build a reference mapping model the query data first needs to be prepared and subsequently used to set-up a new model, both of which is based on the reference data and model. The new model should be trained with query data. - The information about the reference data is automatically transferred from the reference model.

Inspect the training of the reference mapping model to confirm that the model was successfully trained.

The newly trained reference-mapping model can be used to predict the joint embeddings of the query and the reference data.

To inspect reference-mapping quality in more detail, we suggest plotting cell types separately per system and query/reference origin.

As a comparison, the below plots show how the reference embedding obtained with the reference-only model looks like.

Identification of zero-inflated genes

Decipher Quick Start Tutorial

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
zellkonverter
```

Example 2 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 4 (python):
```python
import os
import tempfile

import matplotlib.pyplot as plt
import scanpy as sc

# Reproducibility
import scvi
from scvi.external import SysVI

scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (python):
```python
import os
import tempfile

import matplotlib.pyplot as plt
import scanpy as sc

# Reproducibility
import scvi
from scvi.external import SysVI

scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 6 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
```

Example 7 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
```

Example 8 (unknown):
```unknown
pp.highly_variable_genes
```

Example 9 (unknown):
```unknown
embed_cat = True
```

Example 10 (python):
```python
# Load data
# Save dir may be changed as desired
save_dir = tempfile.TemporaryDirectory()
adata_path = os.path.join(save_dir.name, "mouse-human_pancreas_subset10000.h5ad")
adata = sc.read(
    adata_path,
    backup_url="https://github.com/theislab/cross_system_integration/raw/main/tutorials/data/mouse-human_pancreas_subset10000.h5ad",
)
adata
```

Example 11 (python):
```python
# Load data
# Save dir may be changed as desired
save_dir = tempfile.TemporaryDirectory()
adata_path = os.path.join(save_dir.name, "mouse-human_pancreas_subset10000.h5ad")
adata = sc.read(
    adata_path,
    backup_url="https://github.com/theislab/cross_system_integration/raw/main/tutorials/data/mouse-human_pancreas_subset10000.h5ad",
)
adata
```

Example 12 (unknown):
```unknown
AnnData object with n_obs × n_vars = 10000 × 1768
    obs: 'batch', 'mm_study', 'mm_sex', 'mm_age', 'mm_study_sample_design', 'mm_hc_gene_programs_parsed', 'mm_leiden_r1.5_parsed', 'cell_type_eval', 'system', 'hs_Sex', 'hs_Diabetes Status', 'leiden_system'
    var: 'gs_mm', 'gs_hs'
    obsm: 'X_pca_system'
    layers: 'counts'
```

Example 13 (unknown):
```unknown
AnnData object with n_obs × n_vars = 10000 × 1768
    obs: 'batch', 'mm_study', 'mm_sex', 'mm_age', 'mm_study_sample_design', 'mm_hc_gene_programs_parsed', 'mm_leiden_r1.5_parsed', 'cell_type_eval', 'system', 'hs_Sex', 'hs_Diabetes Status', 'leiden_system'
    var: 'gs_mm', 'gs_hs'
    obsm: 'X_pca_system'
    layers: 'counts'
```

Example 14 (python):
```python
# Setup adata for training
SysVI.setup_anndata(
    adata=adata,
    batch_key="system",
    categorical_covariate_keys=["batch"],
)
```

Example 15 (python):
```python
# Setup adata for training
SysVI.setup_anndata(
    adata=adata,
    batch_key="system",
    categorical_covariate_keys=["batch"],
)
```

Example 16 (unknown):
```unknown
embed_categorical_covariates=True
```

Example 17 (python):
```python
# Example showing how to turn on embedding of all categorical covariates
model = SysVI(
    adata=adata,
    embed_categorical_covariates=True,
)
```

Example 18 (python):
```python
# Example showing how to turn on embedding of all categorical covariates
model = SysVI(
    adata=adata,
    embed_categorical_covariates=True,
)
```

Example 19 (unknown):
```unknown
z_distance_cycle_weight
```

Example 20 (unknown):
```unknown
plan_kwargs
```

Example 21 (unknown):
```unknown
# Example showing how to adjust loss weights
model.train(
    plan_kwargs={
        "kl_weight": 1,
        "z_distance_cycle_weight": 0
        # Add additional parameters, such as number of epochs
    }
)
```

Example 22 (unknown):
```unknown
# Example showing how to adjust loss weights
model.train(
    plan_kwargs={
        "kl_weight": 1,
        "z_distance_cycle_weight": 0
        # Add additional parameters, such as number of epochs
    }
)
```

Example 23 (python):
```python
# Change the seed
scvi.settings.seed = 1

# Now initialise and train the model
model = SysVI(adata=adata)
model.train()
```

Example 24 (python):
```python
# Change the seed
scvi.settings.seed = 1

# Now initialise and train the model
model = SysVI(adata=adata)
model.train()
```

Example 25 (python):
```python
# Initialise the model
model = SysVI(adata=adata)
# Train
max_epochs = 200
model.train(
    max_epochs=max_epochs, check_val_every_n_epoch=1, plan_kwargs={"z_distance_cycle_weight": 5}
)
```

Example 26 (python):
```python
# Initialise the model
model = SysVI(adata=adata)
# Train
max_epochs = 200
model.train(
    max_epochs=max_epochs, check_val_every_n_epoch=1, plan_kwargs={"z_distance_cycle_weight": 5}
)
```

Example 27 (unknown):
```unknown
INFO     The model has been initialized
```

Example 28 (unknown):
```unknown
INFO     The model has been initialized
```

Example 29 (python):
```python
# Plot loses
# The plotting code below was specifically adapted to the above-specified model and its training
# If changing the model or training the plotting functions may need to be adapted accordingly

# Make detailed plot after N epochs
epochs_detail_plot = 100

# Losses to plot
losses = [
    "reconstruction_loss_train",
    "kl_local_train",
    "cycle_loss_train",
]
fig, axs = plt.subplots(2, len(losses), figsize=(len(losses) * 3, 4))
for ax_i, l_train in enumerate(losses):
    l_val = l_train.replace("_train", "_validation")
    l_name = l_train.replace("_train", "")
    # Change idx of epochs to start with 1
    l_val_values = model.trainer.logger.history[l_val].copy()
    l_val_values.index = l_val_values.index + 1
    l_train_values = model.trainer.logger.history[l_train].copy()
    l_train_values.index = l_train_values.index + 1
    for l_values, c, alpha, dp in [
        (l_train_values, "tab:blue", 1, epochs_detail_plot),
        (l_val_values, "tab:orange", 0.5, epochs_detail_plot),
    ]:
        axs[0, ax_i].plot(l_values.index, l_values.values.ravel(), c=c, alpha=alpha)
        axs[0, ax_i].set_title(l_name)
        axs[1, ax_i].plot(l_values.index[dp:], l_values.values.ravel()[dp:], c=c, alpha=alpha)

fig.tight_layout()
```

Example 30 (python):
```python
# Plot loses
# The plotting code below was specifically adapted to the above-specified model and its training
# If changing the model or training the plotting functions may need to be adapted accordingly

# Make detailed plot after N epochs
epochs_detail_plot = 100

# Losses to plot
losses = [
    "reconstruction_loss_train",
    "kl_local_train",
    "cycle_loss_train",
]
fig, axs = plt.subplots(2, len(losses), figsize=(len(losses) * 3, 4))
for ax_i, l_train in enumerate(losses):
    l_val = l_train.replace("_train", "_validation")
    l_name = l_train.replace("_train", "")
    # Change idx of epochs to start with 1
    l_val_values = model.trainer.logger.history[l_val].copy()
    l_val_values.index = l_val_values.index + 1
    l_train_values = model.trainer.logger.history[l_train].copy()
    l_train_values.index = l_train_values.index + 1
    for l_values, c, alpha, dp in [
        (l_train_values, "tab:blue", 1, epochs_detail_plot),
        (l_val_values, "tab:orange", 0.5, epochs_detail_plot),
    ]:
        axs[0, ax_i].plot(l_values.index, l_values.values.ravel(), c=c, alpha=alpha)
        axs[0, ax_i].set_title(l_name)
        axs[1, ax_i].plot(l_values.index[dp:], l_values.values.ravel()[dp:], c=c, alpha=alpha)

fig.tight_layout()
```

Example 31 (python):
```python
# Get embedding - save it into X of new AnnData
embed = model.get_latent_representation(adata=adata)
embed = sc.AnnData(embed, obs=adata.obs)
# Make system categorical for plotting below
embed.obs["system"] = embed.obs["system"].map({0: "mouse", 1: "human"})
```

Example 32 (python):
```python
# Get embedding - save it into X of new AnnData
embed = model.get_latent_representation(adata=adata)
embed = sc.AnnData(embed, obs=adata.obs)
# Make system categorical for plotting below
embed.obs["system"] = embed.obs["system"].map({0: "mouse", 1: "human"})
```

Example 33 (python):
```python
# Compute UMAP
sc.pp.neighbors(embed, use_rep="X")
sc.tl.umap(embed)
```

Example 34 (python):
```python
# Compute UMAP
sc.pp.neighbors(embed, use_rep="X")
sc.tl.umap(embed)
```

Example 35 (python):
```python
# Plot UMAP embedding

# Obs columns to color by
cols = ["system", "cell_type_eval"]

# One plot per obs column used for coloring
fig, axs = plt.subplots(len(cols), 1, figsize=(3, 3 * len(cols)))
for col, ax in zip(cols, axs, strict=False):
    sc.pl.embedding(
        embed,
        "X_umap",
        color=col,
        s=10,
        ax=ax,
        show=False,
        sort_order=False,
        frameon=False,
    )
```

Example 36 (python):
```python
# Plot UMAP embedding

# Obs columns to color by
cols = ["system", "cell_type_eval"]

# One plot per obs column used for coloring
fig, axs = plt.subplots(len(cols), 1, figsize=(3, 3 * len(cols)))
for col, ax in zip(cols, axs, strict=False):
    sc.pl.embedding(
        embed,
        "X_umap",
        color=col,
        s=10,
        ax=ax,
        show=False,
        sort_order=False,
        frameon=False,
    )
```

Example 37 (python):
```python
# Plot UMAP embedding per system
systems = sorted(embed.obs.system.unique())
ncols = len(systems)
# Plot systms side by side
fig, axs = plt.subplots(1, ncols, figsize=(3 * ncols, 3))
for i, system in enumerate(systems):
    ax = axs[i]
    # Plot all cells as background and on top cells from one system colored by cell type
    sc.pl.umap(embed, ax=ax, show=False, s=5, frameon=False)
    sc.pl.umap(
        embed[embed.obs.system == system, :],
        color="cell_type_eval",
        ax=ax,
        show=False,
        s=10,
        frameon=False,
        title=system,
    )
    # Keep legend only on the last plot (assuming this legend contains all categories)
    if i != ncols - 1:
        ax.get_legend().remove()
```

Example 38 (python):
```python
# Plot UMAP embedding per system
systems = sorted(embed.obs.system.unique())
ncols = len(systems)
# Plot systms side by side
fig, axs = plt.subplots(1, ncols, figsize=(3 * ncols, 3))
for i, system in enumerate(systems):
    ax = axs[i]
    # Plot all cells as background and on top cells from one system colored by cell type
    sc.pl.umap(embed, ax=ax, show=False, s=5, frameon=False)
    sc.pl.umap(
        embed[embed.obs.system == system, :],
        color="cell_type_eval",
        ax=ax,
        show=False,
        s=10,
        frameon=False,
        title=system,
    )
    # Keep legend only on the last plot (assuming this legend contains all categories)
    if i != ncols - 1:
        ax.get_legend().remove()
```

Example 39 (unknown):
```unknown
categorical_covariate_keys
```

Example 40 (python):
```python
# Load data
# Save dir may be changed as desired
save_dir = tempfile.TemporaryDirectory()
adata_path = os.path.join(save_dir.name, "mouse-human_pancreas_subset10000.h5ad")
adata = sc.read(
    adata_path,
    backup_url="https://github.com/theislab/cross_system_integration/raw/main/tutorials/data/mouse-human_pancreas_subset10000.h5ad",
)
adata
```

Example 41 (python):
```python
# Load data
# Save dir may be changed as desired
save_dir = tempfile.TemporaryDirectory()
adata_path = os.path.join(save_dir.name, "mouse-human_pancreas_subset10000.h5ad")
adata = sc.read(
    adata_path,
    backup_url="https://github.com/theislab/cross_system_integration/raw/main/tutorials/data/mouse-human_pancreas_subset10000.h5ad",
)
adata
```

Example 42 (unknown):
```unknown
AnnData object with n_obs × n_vars = 10000 × 1768
    obs: 'batch', 'mm_study', 'mm_sex', 'mm_age', 'mm_study_sample_design', 'mm_hc_gene_programs_parsed', 'mm_leiden_r1.5_parsed', 'cell_type_eval', 'system', 'hs_Sex', 'hs_Diabetes Status', 'leiden_system'
    var: 'gs_mm', 'gs_hs'
    obsm: 'X_pca_system'
    layers: 'counts'
```

Example 43 (unknown):
```unknown
AnnData object with n_obs × n_vars = 10000 × 1768
    obs: 'batch', 'mm_study', 'mm_sex', 'mm_age', 'mm_study_sample_design', 'mm_hc_gene_programs_parsed', 'mm_leiden_r1.5_parsed', 'cell_type_eval', 'system', 'hs_Sex', 'hs_Diabetes Status', 'leiden_system'
    var: 'gs_mm', 'gs_hs'
    obsm: 'X_pca_system'
    layers: 'counts'
```

Example 44 (python):
```python
# Split into query and reference for the purpose of the tutorial
# The split is based on study from which the data originates
# Each study contains multiple samples used as additional categorical covariates
adata_q = adata[adata.obs.mm_study == "VSG"].copy()
adata_r = adata[adata.obs.mm_study != "VSG"].copy()
```

Example 45 (python):
```python
# Split into query and reference for the purpose of the tutorial
# The split is based on study from which the data originates
# Each study contains multiple samples used as additional categorical covariates
adata_q = adata[adata.obs.mm_study == "VSG"].copy()
adata_r = adata[adata.obs.mm_study != "VSG"].copy()
```

Example 46 (python):
```python
# Build reference model

# Setup reference data for training
SysVI.setup_anndata(
    adata=adata_r,
    batch_key="system",
    categorical_covariate_keys=["batch"],
)
# Initialise the reference model
model_r = SysVI(adata=adata_r)
# Train the reference model
max_epochs = 200
model_r.train(
    max_epochs=max_epochs,
    check_val_every_n_epoch=1,
    plan_kwargs={"z_distance_cycle_weight": 2},
)
```

Example 47 (python):
```python
# Build reference model

# Setup reference data for training
SysVI.setup_anndata(
    adata=adata_r,
    batch_key="system",
    categorical_covariate_keys=["batch"],
)
# Initialise the reference model
model_r = SysVI(adata=adata_r)
# Train the reference model
max_epochs = 200
model_r.train(
    max_epochs=max_epochs,
    check_val_every_n_epoch=1,
    plan_kwargs={"z_distance_cycle_weight": 2},
)
```

Example 48 (unknown):
```unknown
INFO     The model has been initialized
```

Example 49 (unknown):
```unknown
INFO     The model has been initialized
```

Example 50 (python):
```python
# Build the model for reference mapping of the query data

# Setup query data for training
SysVI.prepare_query_anndata(adata_q, model_r)
# Initialise the model for reference mapping of the query data
model_q = SysVI.load_query_data(adata_q, model_r)
# Train the model
model_q.train(
    max_epochs=max_epochs, check_val_every_n_epoch=1, plan_kwargs={"z_distance_cycle_weight": 2}
)
```

Example 51 (python):
```python
# Build the model for reference mapping of the query data

# Setup query data for training
SysVI.prepare_query_anndata(adata_q, model_r)
# Initialise the model for reference mapping of the query data
model_q = SysVI.load_query_data(adata_q, model_r)
# Train the model
model_q.train(
    max_epochs=max_epochs, check_val_every_n_epoch=1, plan_kwargs={"z_distance_cycle_weight": 2}
)
```

Example 52 (unknown):
```unknown
INFO     Found 100.0% reference vars in query data.                                                                
INFO     The model has been initialized
```

Example 53 (unknown):
```unknown
INFO     Found 100.0% reference vars in query data.                                                                
INFO     The model has been initialized
```

Example 54 (python):
```python
# Plot loses
# The plotting code below was specifically adapted to the above-specified model and its training
# If changing the model or training the plotting functions may need to be adapted accordingly

# Make detailed plot after N epochs
epochs_detail_plot = 100

# Losses to plot
losses = [
    "reconstruction_loss_train",
    "kl_local_train",
    "cycle_loss_train",
]
fig, axs = plt.subplots(2, len(losses), figsize=(len(losses) * 3, 4))
for ax_i, l_train in enumerate(losses):
    l_val = l_train.replace("_train", "_validation")
    l_name = l_train.replace("_train", "")
    # Change idx of epochs to start with 1
    l_val_values = model_q.trainer.logger.history[l_val].copy()
    l_val_values.index = l_val_values.index + 1
    l_train_values = model_q.trainer.logger.history[l_train].copy()
    l_train_values.index = l_train_values.index + 1
    for l_values, c, alpha, dp in [
        (l_train_values, "tab:blue", 1, epochs_detail_plot),
        (l_val_values, "tab:orange", 0.5, epochs_detail_plot),
    ]:
        axs[0, ax_i].plot(l_values.index, l_values.values.ravel(), c=c, alpha=alpha)
        axs[0, ax_i].set_title(l_name)
        axs[1, ax_i].plot(l_values.index[dp:], l_values.values.ravel()[dp:], c=c, alpha=alpha)

fig.tight_layout()
```

Example 55 (python):
```python
# Plot loses
# The plotting code below was specifically adapted to the above-specified model and its training
# If changing the model or training the plotting functions may need to be adapted accordingly

# Make detailed plot after N epochs
epochs_detail_plot = 100

# Losses to plot
losses = [
    "reconstruction_loss_train",
    "kl_local_train",
    "cycle_loss_train",
]
fig, axs = plt.subplots(2, len(losses), figsize=(len(losses) * 3, 4))
for ax_i, l_train in enumerate(losses):
    l_val = l_train.replace("_train", "_validation")
    l_name = l_train.replace("_train", "")
    # Change idx of epochs to start with 1
    l_val_values = model_q.trainer.logger.history[l_val].copy()
    l_val_values.index = l_val_values.index + 1
    l_train_values = model_q.trainer.logger.history[l_train].copy()
    l_train_values.index = l_train_values.index + 1
    for l_values, c, alpha, dp in [
        (l_train_values, "tab:blue", 1, epochs_detail_plot),
        (l_val_values, "tab:orange", 0.5, epochs_detail_plot),
    ]:
        axs[0, ax_i].plot(l_values.index, l_values.values.ravel(), c=c, alpha=alpha)
        axs[0, ax_i].set_title(l_name)
        axs[1, ax_i].plot(l_values.index[dp:], l_values.values.ravel()[dp:], c=c, alpha=alpha)

fig.tight_layout()
```

Example 56 (python):
```python
# Get embedding of the whole dataset (query and reference) using the reference-mapping model
# Save it into X of new AnnData
embed = model_q.get_latent_representation(adata=adata)
embed = sc.AnnData(embed, obs=adata.obs)

# Add information on query and reference cells
embed.obs["query"] = embed.obs_names.isin(adata_q.obs_names)
# Make system categorical for plotting below
embed.obs["system"] = embed.obs["system"].map({0: "mouse", 1: "human"})
```

Example 57 (python):
```python
# Get embedding of the whole dataset (query and reference) using the reference-mapping model
# Save it into X of new AnnData
embed = model_q.get_latent_representation(adata=adata)
embed = sc.AnnData(embed, obs=adata.obs)

# Add information on query and reference cells
embed.obs["query"] = embed.obs_names.isin(adata_q.obs_names)
# Make system categorical for plotting below
embed.obs["system"] = embed.obs["system"].map({0: "mouse", 1: "human"})
```

Example 58 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 59 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 60 (python):
```python
# Compute UMAP
sc.pp.neighbors(embed, use_rep="X")
sc.tl.umap(embed)
```

Example 61 (python):
```python
# Compute UMAP
sc.pp.neighbors(embed, use_rep="X")
sc.tl.umap(embed)
```

Example 62 (python):
```python
# Plot UMAP embedding

# Obs columns to color by
cols = ["query", "system", "cell_type_eval"]

# One plot per obs column used for coloring
fig, axs = plt.subplots(len(cols), 1, figsize=(3, 3 * len(cols)))
for col, ax in zip(cols, axs, strict=False):
    sc.pl.embedding(
        embed,
        "X_umap",
        color=col,
        s=10,
        ax=ax,
        show=False,
        sort_order=False,
        frameon=False,
    )
```

Example 63 (python):
```python
# Plot UMAP embedding

# Obs columns to color by
cols = ["query", "system", "cell_type_eval"]

# One plot per obs column used for coloring
fig, axs = plt.subplots(len(cols), 1, figsize=(3, 3 * len(cols)))
for col, ax in zip(cols, axs, strict=False):
    sc.pl.embedding(
        embed,
        "X_umap",
        color=col,
        s=10,
        ax=ax,
        show=False,
        sort_order=False,
        frameon=False,
    )
```

Example 64 (python):
```python
# Plot UMAP embedding per system and query/reference status
systems = sorted(embed.obs.system.unique())
ncols = len(systems)
nrows = 2
# Plot systms side by side
fig, axs = plt.subplots(nrows, ncols, figsize=(3 * ncols, 3 * nrows))
for i, system in enumerate(systems):
    for j, query in enumerate([True, False]):
        ax = axs[j, i]
        # Plot all cells as background and
        # on top cells from one system and query/reference colored by cell type
        sc.pl.umap(embed, ax=ax, show=False, s=5, frameon=False)
        sc.pl.umap(
            embed[
                (embed.obs["system"] == system).values & (embed.obs["query"] == query).values, :
            ],
            color="cell_type_eval",
            ax=ax,
            show=False,
            s=10,
            frameon=False,
            title=f"{system} - {'query' if query else 'reference'}",
        )
        # Keep legend only on one plot (assuming this legend contains all categories)
        if i != ncols - 1 or j == 0:
            ax.get_legend().remove()
```

Example 65 (python):
```python
# Plot UMAP embedding per system and query/reference status
systems = sorted(embed.obs.system.unique())
ncols = len(systems)
nrows = 2
# Plot systms side by side
fig, axs = plt.subplots(nrows, ncols, figsize=(3 * ncols, 3 * nrows))
for i, system in enumerate(systems):
    for j, query in enumerate([True, False]):
        ax = axs[j, i]
        # Plot all cells as background and
        # on top cells from one system and query/reference colored by cell type
        sc.pl.umap(embed, ax=ax, show=False, s=5, frameon=False)
        sc.pl.umap(
            embed[
                (embed.obs["system"] == system).values & (embed.obs["query"] == query).values, :
            ],
            color="cell_type_eval",
            ax=ax,
            show=False,
            s=10,
            frameon=False,
            title=f"{system} - {'query' if query else 'reference'}",
        )
        # Keep legend only on one plot (assuming this legend contains all categories)
        if i != ncols - 1 or j == 0:
            ax.get_legend().remove()
```

Example 66 (python):
```python
# Get embedding of the reference dataset with the reference model
# Save it into X of new AnnData
embed = model_r.get_latent_representation(adata=adata_r)
embed = sc.AnnData(embed, obs=adata_r.obs)

# Make system categorical for plotting below
embed.obs["system"] = embed.obs["system"].map({0: "mouse", 1: "human"})
```

Example 67 (python):
```python
# Get embedding of the reference dataset with the reference model
# Save it into X of new AnnData
embed = model_r.get_latent_representation(adata=adata_r)
embed = sc.AnnData(embed, obs=adata_r.obs)

# Make system categorical for plotting below
embed.obs["system"] = embed.obs["system"].map({0: "mouse", 1: "human"})
```

Example 68 (python):
```python
# Compute UMAP
sc.pp.neighbors(embed, use_rep="X")
sc.tl.umap(embed)
```

Example 69 (python):
```python
# Compute UMAP
sc.pp.neighbors(embed, use_rep="X")
sc.tl.umap(embed)
```

Example 70 (python):
```python
# Plot UMAP embedding

# Obs columns to color by
cols = ["system", "cell_type_eval"]

# One plot per obs column used for coloring
fig, axs = plt.subplots(len(cols), 1, figsize=(3, 3 * len(cols)))
for col, ax in zip(cols, axs, strict=False):
    sc.pl.embedding(
        embed,
        "X_umap",
        color=col,
        s=10,
        ax=ax,
        show=False,
        sort_order=False,
        frameon=False,
    )
```

Example 71 (python):
```python
# Plot UMAP embedding

# Obs columns to color by
cols = ["system", "cell_type_eval"]

# One plot per obs column used for coloring
fig, axs = plt.subplots(len(cols), 1, figsize=(3, 3 * len(cols)))
for col, ax in zip(cols, axs, strict=False):
    sc.pl.embedding(
        embed,
        "X_umap",
        color=col,
        s=10,
        ax=ax,
        show=False,
        sort_order=False,
        frameon=False,
    )
```

Example 72 (python):
```python
# Plot UMAP embedding per system
systems = sorted(embed.obs.system.unique())
ncols = len(systems)
# Plot systms side by side
fig, axs = plt.subplots(1, ncols, figsize=(3 * ncols, 3))
for i, system in enumerate(systems):
    ax = axs[i]
    # Plot all cells as background and on top cells from one system colored by cell type
    sc.pl.umap(embed, ax=ax, show=False, s=5, frameon=False)
    sc.pl.umap(
        embed[embed.obs.system == system, :],
        color="cell_type_eval",
        ax=ax,
        show=False,
        s=10,
        frameon=False,
        title=system,
    )
    # Keep legend only on the last plot (assuming this legend contains all categories)
    if i != ncols - 1:
        ax.get_legend().remove()
```

Example 73 (python):
```python
# Plot UMAP embedding per system
systems = sorted(embed.obs.system.unique())
ncols = len(systems)
# Plot systms side by side
fig, axs = plt.subplots(1, ncols, figsize=(3 * ncols, 3))
for i, system in enumerate(systems):
    ax = axs[i]
    # Plot all cells as background and on top cells from one system colored by cell type
    sc.pl.umap(embed, ax=ax, show=False, s=5, frameon=False)
    sc.pl.umap(
        embed[embed.obs.system == system, :],
        color="cell_type_eval",
        ax=ax,
        show=False,
        s=10,
        frameon=False,
        title=system,
    )
    # Keep legend only on the last plot (assuming this legend contains all categories)
    if i != ncols - 1:
        ax.get_legend().remove()
```

Example 74 (python):
```python
SysVI.setup_anndata(
    adata=adata,
    batch_key="system",
    categorical_covariate_keys=["batch"],
)
```

Example 75 (python):
```python
SysVI.setup_anndata(
    adata=adata,
    batch_key="system",
    categorical_covariate_keys=["batch"],
)
```

---

## Seed labeling with scANVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/seed_labeling.html

**Contents:**
- Seed labeling with scANVI
- Contents
- Seed labeling with scANVI#
- Data Loading#
- Automatic annotation using seed labels#
  - Transfer of annotation with scANVI#

In this tutorial, we go through the steps of training scANVI for seed annotation. This is useful for when we have ground truth labels for a few cells and want to annotate unlabelled cells. For more information, please refer to the original scANVI publication.

Plan for this tutorial:

Creating the seed labels: groundtruth for a small fraction of cells

Training the scANVI model: transferring annotation to the whole dataset

Visualizing the latent space and predicted labels

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

For the purposes of this notebook, we will be labeling 4 cell types in a dataset of purified peripheral blood mononuclear cells from 10x Genomics:

CD4 Regulatory T cells

From now on, we assume that cell type information for each cell is unavailable to us, and we seek to retrieve it.

In this section we hand curate and select cells which will serve as our ground truth labels.

We start by putting together a list of curated marker genes, from which we aim at identifying our ground truth cell types. These are extracted from the scANVI publication.

Then, we assign a score to every cell as a function of its cell type signature. In order to compute these scores, we need to normalize the data. Because this is not the case of scVI or scANVI, we proceed with a copy of the dataset for this step.

Now, here we have two helper functions that will help in scoring the cells, as well as taking the most confident cells with respect to these scores.

We run those function to identify highly confident cells, that we aim at using as seed labels

We can observe what seed label information we have now

As expected, we use 50 cells for each cell type!

As in the harmonization notebook, we need to register the AnnData object for use in scANVI. Namely, we can ignore the batch parameter because those cells don’t have much batch effect to begin with. However, we will give the seed labels for scANVI to use.

Now we can train scANVI and transfer the labels!

Now we can predict the missing cell types, and get the latent space

Again, we may visualize the latent space as well as the inferred labels

From this, we can see that it is relatively easy for scANVI to separate the CD4 T cells from the CD8 T cells (in latent space, as well as for the classifier). The regulatory CD4 T cells are sometimes missclassified into CD4 Naive, but this stays a minor phenomenon. Also, we expect that better results may be obtained by careful hyperparameter selection for the classifier. Learn about all of this in our documentation.

Benchmarking the scANVI fix

Integration and label transfer with Tabula Muris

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

import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 6 (python):
```python
import tempfile

import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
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

Example 13 (python):
```python
adata = scvi.data.purified_pbmc_dataset(
    save_path=save_dir.name,
    subset_datasets=["regulatory_t", "naive_t", "memory_t", "naive_cytotoxic"],
)
```

Example 14 (python):
```python
adata = scvi.data.purified_pbmc_dataset(
    save_path=save_dir.name,
    subset_datasets=["regulatory_t", "naive_t", "memory_t", "naive_cytotoxic"],
)
```

Example 15 (unknown):
```unknown
INFO     Downloading file at /tmp/tmpes1ugsnz/PurifiedPBMCDataset.h5ad
```

Example 16 (unknown):
```unknown
INFO     Downloading file at /tmp/tmpes1ugsnz/PurifiedPBMCDataset.h5ad
```

Example 17 (unknown):
```unknown
gene_subset = [
    "CD4",
    "FOXP3",
    "TNFRSF18",
    "IL2RA",
    "CTLA4",
    "CD44",
    "TCF7",
    "CD8B",
    "CCR7",
    "CD69",
    "PTPRC",
    "S100A4",
]
```

Example 18 (unknown):
```unknown
gene_subset = [
    "CD4",
    "FOXP3",
    "TNFRSF18",
    "IL2RA",
    "CTLA4",
    "CD44",
    "TCF7",
    "CD8B",
    "CCR7",
    "CD69",
    "PTPRC",
    "S100A4",
]
```

Example 19 (python):
```python
normalized = adata.copy()
sc.pp.normalize_total(normalized, target_sum=1e4)
sc.pp.log1p(normalized)

normalized = normalized[:, gene_subset].copy()
sc.pp.scale(normalized)
```

Example 20 (python):
```python
normalized = adata.copy()
sc.pp.normalize_total(normalized, target_sum=1e4)
sc.pp.log1p(normalized)

normalized = normalized[:, gene_subset].copy()
sc.pp.scale(normalized)
```

Example 21 (python):
```python
def get_score(normalized_adata, gene_set):
    """Returns the score per cell given a dictionary of + and - genes.

    Parameters
    ----------
    normalized_adata
      anndata dataset that has been log normalized and scaled to mean 0, std 1
    gene_set
      a dictionary with two keys: 'positive' and 'negative'
      each key should contain a list of genes
      for each gene in gene_set['positive'], its expression will be added to the score
      for each gene in gene_set['negative'], its expression will be subtracted from its score

    Returns
    -------
    array of length of n_cells containing the score per cell
    """
    score = np.zeros(normalized_adata.n_obs)
    for gene in gene_set["positive"]:
        expression = np.array(normalized_adata[:, gene].X)
        score += expression.flatten()
    for gene in gene_set["negative"]:
        expression = np.array(normalized_adata[:, gene].X)
        score -= expression.flatten()
    return score


def get_cell_mask(normalized_adata, gene_set):
    """Get cell mask.

    Calculates the score per cell for a list of genes, then returns a mask for
    the cells with the highest 50 scores.

    Parameters
    ----------
    normalized_adata
      anndata dataset that has been log normalized and scaled to mean 0, std 1
    gene_set
      a dictionary with two keys: 'positive' and 'negative'
      each key should contain a list of genes
      for each gene in gene_set['positive'], its expression will be added to the score
      for each gene in gene_set['negative'], its expression will be subtracted from its score

    Returns
    -------
    Mask for the cells with the top 50 scores over the entire dataset
    """
    score = get_score(normalized_adata, gene_set)
    cell_idx = score.argsort()[-50:]
    mask = np.zeros(normalized_adata.n_obs)
    mask[cell_idx] = 1
    return mask.astype(bool)
```

Example 22 (python):
```python
def get_score(normalized_adata, gene_set):
    """Returns the score per cell given a dictionary of + and - genes.

    Parameters
    ----------
    normalized_adata
      anndata dataset that has been log normalized and scaled to mean 0, std 1
    gene_set
      a dictionary with two keys: 'positive' and 'negative'
      each key should contain a list of genes
      for each gene in gene_set['positive'], its expression will be added to the score
      for each gene in gene_set['negative'], its expression will be subtracted from its score

    Returns
    -------
    array of length of n_cells containing the score per cell
    """
    score = np.zeros(normalized_adata.n_obs)
    for gene in gene_set["positive"]:
        expression = np.array(normalized_adata[:, gene].X)
        score += expression.flatten()
    for gene in gene_set["negative"]:
        expression = np.array(normalized_adata[:, gene].X)
        score -= expression.flatten()
    return score


def get_cell_mask(normalized_adata, gene_set):
    """Get cell mask.

    Calculates the score per cell for a list of genes, then returns a mask for
    the cells with the highest 50 scores.

    Parameters
    ----------
    normalized_adata
      anndata dataset that has been log normalized and scaled to mean 0, std 1
    gene_set
      a dictionary with two keys: 'positive' and 'negative'
      each key should contain a list of genes
      for each gene in gene_set['positive'], its expression will be added to the score
      for each gene in gene_set['negative'], its expression will be subtracted from its score

    Returns
    -------
    Mask for the cells with the top 50 scores over the entire dataset
    """
    score = get_score(normalized_adata, gene_set)
    cell_idx = score.argsort()[-50:]
    mask = np.zeros(normalized_adata.n_obs)
    mask[cell_idx] = 1
    return mask.astype(bool)
```

Example 23 (unknown):
```unknown
# hand curated list of genes for identifying ground truth


cd4_reg_geneset = {
    "positive": ["TNFRSF18", "CTLA4", "FOXP3", "IL2RA"],
    "negative": ["S100A4", "PTPRC", "CD8B"],
}

cd8_naive_geneset = {"positive": ["CD8B", "CCR7"], "negative": ["CD4"]}

cd4_naive_geneset = {
    "positive": ["CCR7", "CD4"],
    "negative": ["S100A4", "PTPRC", "FOXP3", "IL2RA", "CD69"],
}

cd4_mem_geneset = {
    "positive": ["S100A4"],
    "negative": ["IL2RA", "FOXP3", "TNFRSF18", "CCR7"],
}
```

Example 24 (unknown):
```unknown
# hand curated list of genes for identifying ground truth


cd4_reg_geneset = {
    "positive": ["TNFRSF18", "CTLA4", "FOXP3", "IL2RA"],
    "negative": ["S100A4", "PTPRC", "CD8B"],
}

cd8_naive_geneset = {"positive": ["CD8B", "CCR7"], "negative": ["CD4"]}

cd4_naive_geneset = {
    "positive": ["CCR7", "CD4"],
    "negative": ["S100A4", "PTPRC", "FOXP3", "IL2RA", "CD69"],
}

cd4_mem_geneset = {
    "positive": ["S100A4"],
    "negative": ["IL2RA", "FOXP3", "TNFRSF18", "CCR7"],
}
```

Example 25 (unknown):
```unknown
cd4_reg_mask = get_cell_mask(
    normalized,
    cd4_reg_geneset,
)
cd8_naive_mask = get_cell_mask(
    normalized,
    cd8_naive_geneset,
)
cd4_naive_mask = get_cell_mask(
    normalized,
    cd4_naive_geneset,
)
cd4_mem_mask = get_cell_mask(
    normalized,
    cd4_mem_geneset,
)
```

Example 26 (unknown):
```unknown
cd4_reg_mask = get_cell_mask(
    normalized,
    cd4_reg_geneset,
)
cd8_naive_mask = get_cell_mask(
    normalized,
    cd8_naive_geneset,
)
cd4_naive_mask = get_cell_mask(
    normalized,
    cd4_naive_geneset,
)
cd4_mem_mask = get_cell_mask(
    normalized,
    cd4_mem_geneset,
)
```

Example 27 (python):
```python
seed_labels = np.array(cd4_mem_mask.shape[0] * ["Unknown"])
seed_labels[cd8_naive_mask] = "CD8 Naive T cell"
seed_labels[cd4_naive_mask] = "CD4 Naive T cell"
seed_labels[cd4_mem_mask] = "CD4 Memory T cell"
seed_labels[cd4_reg_mask] = "CD4 Regulatory T cell"

adata.obs["seed_labels"] = seed_labels
```

Example 28 (python):
```python
seed_labels = np.array(cd4_mem_mask.shape[0] * ["Unknown"])
seed_labels[cd8_naive_mask] = "CD8 Naive T cell"
seed_labels[cd4_naive_mask] = "CD4 Naive T cell"
seed_labels[cd4_mem_mask] = "CD4 Memory T cell"
seed_labels[cd4_reg_mask] = "CD4 Regulatory T cell"

adata.obs["seed_labels"] = seed_labels
```

Example 29 (python):
```python
adata.obs.seed_labels.value_counts()
```

Example 30 (python):
```python
adata.obs.seed_labels.value_counts()
```

Example 31 (unknown):
```unknown
seed_labels
Unknown    42719
CD4 Reg       50
CD4 Nai       50
CD4 Mem       50
CD8 Nai       50
Name: count, dtype: int64
```

Example 32 (unknown):
```unknown
seed_labels
Unknown    42719
CD4 Reg       50
CD4 Nai       50
CD4 Mem       50
CD8 Nai       50
Name: count, dtype: int64
```

Example 33 (python):
```python
scvi.model.SCVI.setup_anndata(adata, batch_key=None, labels_key="seed_labels")
```

Example 34 (python):
```python
scvi.model.SCVI.setup_anndata(adata, batch_key=None, labels_key="seed_labels")
```

Example 35 (python):
```python
scvi_model = scvi.model.SCVI(adata, n_latent=30, n_layers=2)
```

Example 36 (python):
```python
scvi_model = scvi.model.SCVI(adata, n_latent=30, n_layers=2)
```

Example 37 (unknown):
```unknown
scvi_model.train(100)
```

Example 38 (unknown):
```unknown
scvi_model.train(100)
```

Example 39 (unknown):
```unknown
scanvi_model = scvi.model.SCANVI.from_scvi_model(scvi_model, "Unknown")
```

Example 40 (unknown):
```unknown
scanvi_model = scvi.model.SCANVI.from_scvi_model(scvi_model, "Unknown")
```

Example 41 (unknown):
```unknown
scanvi_model.train(25)
```

Example 42 (unknown):
```unknown
scanvi_model.train(25)
```

Example 43 (unknown):
```unknown
INFO     Training for 25 epochs.
```

Example 44 (unknown):
```unknown
INFO     Training for 25 epochs.
```

Example 45 (python):
```python
SCANVI_LATENT_KEY = "X_scANVI"
SCANVI_PREDICTIONS_KEY = "C_scANVI"

adata.obsm[SCANVI_LATENT_KEY] = scanvi_model.get_latent_representation(adata)
adata.obs[SCANVI_PREDICTIONS_KEY] = scanvi_model.predict(adata)
```

Example 46 (python):
```python
SCANVI_LATENT_KEY = "X_scANVI"
SCANVI_PREDICTIONS_KEY = "C_scANVI"

adata.obsm[SCANVI_LATENT_KEY] = scanvi_model.get_latent_representation(adata)
adata.obs[SCANVI_PREDICTIONS_KEY] = scanvi_model.predict(adata)
```

Example 47 (python):
```python
sc.pp.neighbors(adata, use_rep=SCANVI_LATENT_KEY)
sc.tl.umap(adata)
```

Example 48 (python):
```python
sc.pp.neighbors(adata, use_rep=SCANVI_LATENT_KEY)
sc.tl.umap(adata)
```

Example 49 (python):
```python
sc.pl.umap(adata, color=["labels", SCANVI_PREDICTIONS_KEY])
```

Example 50 (python):
```python
sc.pl.umap(adata, color=["labels", SCANVI_PREDICTIONS_KEY])
```

---

## Topic Modeling with Amortized LDA — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/amortized_lda.html

**Contents:**
- Topic Modeling with Amortized LDA
- Contents
- Topic Modeling with Amortized LDA#
- Load and process data#
- Create and fit AmortizedLDA model#
- Visualizing learned topics#
  - Plot UMAP#
  - Color UMAP by topic proportions#
  - Plot UMAP in topic space#
  - Find top genes per topic#

In this tutorial, we will explore how to run the amortized Latent Dirichlet Allocation (LDA) model implementation in scvi-tools. LDA is a topic modelling method first introduced in the natural language processing field. By treating each cell as a document and each gene expression count as a word, we can carry over the method to the single-cell biology field.

Below, we will train the model over a dataset, plot the topics over a UMAP of the reference set, and inspect the topics for characteristic gene sets.

As an example, we use the PBMC 10K dataset from 10x Genomics.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

Load the 10x genomics PBMC dataset. Generally, it is good practice for LDA to remove ubiquitous genes, to prevent the model from modeling these genes as a separate topic. Here, we first filter out all mitochrondrial genes, then select the top 1000 variable genes with seurat_v3 method from the remaining genes.

Here, we initialize and fit an AmortizedLDA model on the dataset. We pick 10 topics to model in this case.

By default we train with KL annealing which means the effective loss will generally not decrease steadily in the beginning. Our Pyro implementations present this train loss term as the elbo_train in the progress bar which is misleading. We plan on correcting this in the future.

By calling model.get_latent_representation(), the model will compute a Monte Carlo estimate of the topic proportions for each cell. Since we use a logistic-Normal distribution to approximate the Dirichlet distribution, the model cannot compute the analytic mean. The number of samples used to compute the latent representation can be configured with the optional argument n_samples.

By coloring by UMAP by topic proportions, we find that the learned topics are generally dominant in cells close together in the UMAP space. In some cases, a topic is dominant in multiple clusters in the UMAP, which indicates similarilty between these clusters despite being far apart in the plot. This is not surprising considering that UMAP does not preserve local relationships beyond a certain threshold.

Similar to the topic proportions, model.get_feature_by_topic() returns a Monte Carlo estimate of the gene by topic matrix, which contains the proportion that a gene is weighted in each topic. This is also due to another approximation of the Dirichlet with a logistic-Normal distribution. We can inspect each topic in this matrix and sort by proportion allocated to each gene to determine top genes characterizing each topic.

Identification of zero-inflated genes

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
AmortizedLDA
```

Example 2 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 4 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 5 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 6 (python):
```python
import os
import tempfile

import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 7 (python):
```python
import os
import tempfile

import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 8 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 9 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 10 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
```

Example 11 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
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
adata_path = os.path.join(save_dir.name, "pbmc_10k_protein_v3.h5ad")
adata = sc.read(
    adata_path,
    backup_url="https://github.com/YosefLab/scVI-data/raw/master/pbmc_10k_protein_v3.h5ad?raw=true",
)

adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=10e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`

adata = adata[:, ~adata.var_names.str.startswith("MT-")]
sc.pp.highly_variable_genes(
    adata, flavor="seurat_v3", layer="counts", n_top_genes=1000, subset=True
)
```

Example 15 (python):
```python
adata_path = os.path.join(save_dir.name, "pbmc_10k_protein_v3.h5ad")
adata = sc.read(
    adata_path,
    backup_url="https://github.com/YosefLab/scVI-data/raw/master/pbmc_10k_protein_v3.h5ad?raw=true",
)

adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=10e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`

adata = adata[:, ~adata.var_names.str.startswith("MT-")]
sc.pp.highly_variable_genes(
    adata, flavor="seurat_v3", layer="counts", n_top_genes=1000, subset=True
)
```

Example 16 (unknown):
```unknown
AmortizedLDA
```

Example 17 (unknown):
```unknown
AmortizedLDA
```

Example 18 (python):
```python
n_topics = 10

scvi.model.AmortizedLDA.setup_anndata(adata, layer="counts")
model = scvi.model.AmortizedLDA(adata, n_topics=n_topics)
```

Example 19 (python):
```python
n_topics = 10

scvi.model.AmortizedLDA.setup_anndata(adata, layer="counts")
model = scvi.model.AmortizedLDA(adata, n_topics=n_topics)
```

Example 20 (unknown):
```unknown
model.train()
```

Example 21 (unknown):
```unknown
model.train()
```

Example 22 (unknown):
```unknown
model.get_latent_representation()
```

Example 23 (unknown):
```unknown
topic_prop = model.get_latent_representation()
topic_prop.head()
```

Example 24 (unknown):
```unknown
topic_prop = model.get_latent_representation()
topic_prop.head()
```

Example 25 (python):
```python
# Save topic proportions in obsm and obs columns.
adata.obsm["X_LDA"] = topic_prop
for i in range(n_topics):
    adata.obs[f"LDA_topic_{i}"] = topic_prop[[f"topic_{i}"]]
```

Example 26 (python):
```python
# Save topic proportions in obsm and obs columns.
adata.obsm["X_LDA"] = topic_prop
for i in range(n_topics):
    adata.obs[f"LDA_topic_{i}"] = topic_prop[[f"topic_{i}"]]
```

Example 27 (python):
```python
sc.tl.pca(adata, svd_solver="arpack")
sc.pp.neighbors(adata, n_pcs=30, n_neighbors=20)
sc.tl.umap(adata)
sc.tl.leiden(adata, key_added="leiden_scVI", resolution=0.8)

# Save UMAP to custom .obsm field.
adata.obsm["raw_counts_umap"] = adata.obsm["X_umap"].copy()
```

Example 28 (python):
```python
sc.tl.pca(adata, svd_solver="arpack")
sc.pp.neighbors(adata, n_pcs=30, n_neighbors=20)
sc.tl.umap(adata)
sc.tl.leiden(adata, key_added="leiden_scVI", resolution=0.8)

# Save UMAP to custom .obsm field.
adata.obsm["raw_counts_umap"] = adata.obsm["X_umap"].copy()
```

Example 29 (python):
```python
sc.pl.embedding(adata, "raw_counts_umap", color=["leiden_scVI"], frameon=False)
```

Example 30 (python):
```python
sc.pl.embedding(adata, "raw_counts_umap", color=["leiden_scVI"], frameon=False)
```

Example 31 (python):
```python
sc.pl.embedding(
    adata,
    "raw_counts_umap",
    color=[f"LDA_topic_{i}" for i in range(n_topics)],
    frameon=False,
)
```

Example 32 (python):
```python
sc.pl.embedding(
    adata,
    "raw_counts_umap",
    color=[f"LDA_topic_{i}" for i in range(n_topics)],
    frameon=False,
)
```

Example 33 (python):
```python
sc.pp.neighbors(adata, use_rep="X_LDA", n_neighbors=20, metric="hellinger")
sc.tl.umap(adata)

# Save UMAP to custom .obsm field.
adata.obsm["topic_space_umap"] = adata.obsm["X_umap"].copy()
```

Example 34 (python):
```python
sc.pp.neighbors(adata, use_rep="X_LDA", n_neighbors=20, metric="hellinger")
sc.tl.umap(adata)

# Save UMAP to custom .obsm field.
adata.obsm["topic_space_umap"] = adata.obsm["X_umap"].copy()
```

Example 35 (python):
```python
sc.pl.embedding(
    adata,
    "topic_space_umap",
    color=[f"LDA_topic_{i}" for i in range(n_topics)],
    frameon=False,
)
```

Example 36 (python):
```python
sc.pl.embedding(
    adata,
    "topic_space_umap",
    color=[f"LDA_topic_{i}" for i in range(n_topics)],
    frameon=False,
)
```

Example 37 (unknown):
```unknown
model.get_feature_by_topic()
```

Example 38 (unknown):
```unknown
feature_by_topic = model.get_feature_by_topic()
feature_by_topic.head()
```

Example 39 (unknown):
```unknown
feature_by_topic = model.get_feature_by_topic()
feature_by_topic.head()
```

Example 40 (python):
```python
rank_by_topic = pd.DataFrame()
for i in range(n_topics):
    topic_name = f"topic_{i}"
    topic = feature_by_topic[topic_name].sort_values(ascending=False)
    rank_by_topic[topic_name] = topic.index
    rank_by_topic[f"{topic_name}_prop"] = topic.values
```

Example 41 (python):
```python
rank_by_topic = pd.DataFrame()
for i in range(n_topics):
    topic_name = f"topic_{i}"
    topic = feature_by_topic[topic_name].sort_values(ascending=False)
    rank_by_topic[topic_name] = topic.index
    rank_by_topic[f"{topic_name}_prop"] = topic.values
```

Example 42 (unknown):
```unknown
rank_by_topic.head()
```

Example 43 (unknown):
```unknown
rank_by_topic.head()
```

Example 44 (unknown):
```unknown
AmortizedLDA
```

---

## Benchmarking the scANVI fix — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/scanvi_fix.html

**Contents:**
- Benchmarking the scANVI fix
- Contents
- Benchmarking the scANVI fix#
- Imports and downloading data#
- Preprocessing data#
- Model setup and training scVI#
- Training models for comparison#
- Plotting loss curves#
- Plotting confusion matrices#
- Visualizing the embeddings#
- Comparing integration metrics#

As of the scvi-tools 1.1.0 release, we have included a critical bug fix for scANVI, which is used for semi-supervised modeling of single-cell transcriptomics data. In previous versions, the classifier portion of the model incorrectly treated logits outputs as probabilities, generally leading to the following consequences:

Increased number of training epochs required for the convergence of the classification loss

Accuracy, F1 score, and calibration error indicative of a poorly performing classifier

Inferior performance in label transferring to query data

Latent space with conservation of cell-type variability

Users may refer to the corresponding pull request for more details about the fix.

In this tutorial, we use the data and preprocessing steps in Atlas-level integration of lung data, while comparing the previous and fixed models. In addition to these, we include in our comparison a version of the fixed model with a simpler, linear classifier. We hypothesize that the previous (more complex) MLP classifier was necessary since the model specification was incorrect.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

Note that this dataset has the counts already separated in a layer. Here, adata.X contains log transformed scran normalized expression.

For general pre-processing for various datatypes used by scvi-tools models, see the preprocessing tutorial.

This dataset was already processed as described in the scIB manuscript. Generally, models in scvi-tools expect data that has been filtered/aggregated in the same fashion as one would do with Scanpy/Seurat.

Another important thing to keep in mind is highly-variable gene selection. While scVI and scANVI both accomodate using all genes in terms of runtime, we usually recommend filtering genes for best integration performance. This will, among other things, remove batch-specific variation due to batch-specific gene expression.

We perform this gene selection using the Scanpy pipeline while keeping the full dimension normalized data in the adata.raw object. We obtain variable genes from each dataset and take their intersections.

We see a warning about the data not containing counts. This is due to some of the samples in this dataset containing SoupX-corrected counts. scvi-tools models will run for non-negative real-valued data, but we strongly suggest checking that these possibly non-count values are intended to represent pseudocounts, and not some other normalized data, in which the variance/covariance structure of the data has changed dramatically.

As a first step, we assume that the data is completely unlabelled and we wish to find common axes of variation between the two datasets. There are many methods available in scanpy for this purpose (BBKNN, Scanorama, etc.). In this notebook we present scVI. To run scVI, we simply need to:

Register the AnnData object with the correct key to identify the sample and the layer key with the count data.

Create an SCVI model object.

We note that these parameters are non-default; however, they have been verified to generally work well in the integration task.

Now that we have our pre-trained scVI model available, we can initialize our three comparison scANVI models:

Pre-fix model: Users may replicate the (buggy) behavior in previous releases by passing in classifier_parameters={"logits": False} to the SCANVI constructor

Fixed model: With scvi-tools>=1.1.0, the fix is included as the default

Fixed model with linear classifier: By passing in linear_classifier=True, we replace the MLP classifier with a single linear layer

Note that we keep all other parameters the same between the models (e.g. max_epochs) so that the comparison is fair.

In order to compare the three models, we start by plotting three metrics:

Classification loss: The loss value directly optimized for cell-type prediction in the scANVI classifier, i.e., the cross-entropy loss

Expected calibration error: A measure of how well the classifier is calibrated, i.e., is the classifier confident when it is correct and unconfident when it is incorrect?

Accuracy: The proportion of labeled observations whose cell-type label the classifier is able to correctly predict

In this case, we’re not as interested in whether the models convergence at the end of 100 epochs as much as how stable the curves seem and whether the validation metrics diverge. The following function will plot the values of these metrics across training epochs for each of the models.

Looking at the top row, we can immediately notice that the pre-fix model has a classification loss a magnitude larger than the other two (smaller is better). The curves don’t seem as dramatic since the validation loss does not seem to diverge that much (i.e. the validation loss stays fairly close to the training loss), so we might incorrectly assume that the no fix model classifier is training with stability.

However, once we take a look at the calibration error and accuracy, the problem is clear: in later epochs, these metrics increase (in the case of calibration error) or decrease (in the case of accuracy) sharply, indicating something wrong with model training.

This is not the case for the fixed models, where the classification loss is much lower throughout training, and both the calibration error and accuracy curves are much more stable. There does not seem to be too much of a difference between the fixed and fixed-linear model other than the linear one seeming a bit more “smooth”.

Next, we plot confusion matrices for the validation observations. We are interested in just the validation split since the classifier will tend to overfit on the training set, so we’d like to see how it performs on unseen data.

The x-axis indicates predicted labels, the y-axis observed labels, and the intensity of each square indicates the overlap between these two. In other words, if the square corresponding to “B cell observed” and “B cell predicted” has a value of 1 (bright yellow), this means that 100% of cells that the model classified as B cells have a ground truth label of B cells, and vice versa. A perfect classifier, then, would only have values of 1 along the diagonal and 0 elsewhere.

Qualitatively, we can appreciate that the no fix model performs very poorly, with, for example, almost no B cells being predicted by the model. On the other hand, the two fixed models seem to be performing well, with only slight differences between the two.

Visualizing the embeddings using UMAPS can be another useful qualitative check for evaluating how informative the model embeddings are of cell-type variability as well as batch integration performance.

Once again, visually inspecting the embeddings confirms that the no fix model suffers from poor cell type identification (e.g. B cells and Type 2 cells are poorly separated).

Finally, we can compute various integration metrics on the model embeddings to quantitatively assess their performance on biological conservation and batch integration. We rely on the scib-metrics package for this. We start by computing the latent representations of each of these models.

While batch integration performance seems to degrade slightly from the pre-fix to fixed models, the difference is very small compared to the increased performance in bio-conservation. Particularly, we note a noticeable increase with using the linear classifier.

MrVI Quick Start Tutorial

Seed labeling with scANVI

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
import os
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scib_metrics.benchmark import Benchmarker
```

Example 6 (python):
```python
import os
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scib_metrics.benchmark import Benchmarker
```

Example 7 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version", scvi.__version__)
```

Example 8 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version", scvi.__version__)
```

Example 9 (unknown):
```unknown
Last run with scvi-tools version 1.2.1
```

Example 10 (unknown):
```unknown
Last run with scvi-tools version 1.2.1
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

Example 13 (python):
```python
adata_path = os.path.join(save_dir.name, "lung_atlas.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://figshare.com/ndownloader/files/24539942",
)
adata
```

Example 14 (python):
```python
adata_path = os.path.join(save_dir.name, "lung_atlas.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://figshare.com/ndownloader/files/24539942",
)
adata
```

Example 15 (unknown):
```unknown
AnnData object with n_obs × n_vars = 32472 × 15148
    obs: 'dataset', 'location', 'nGene', 'nUMI', 'patientGroup', 'percent.mito', 'protocol', 'sanger_type', 'size_factors', 'sampling_method', 'batch', 'cell_type', 'donor'
    layers: 'counts'
```

Example 16 (unknown):
```unknown
AnnData object with n_obs × n_vars = 32472 × 15148
    obs: 'dataset', 'location', 'nGene', 'nUMI', 'patientGroup', 'percent.mito', 'protocol', 'sanger_type', 'size_factors', 'sampling_method', 'batch', 'cell_type', 'donor'
    layers: 'counts'
```

Example 17 (python):
```python
adata.raw = adata  # keep full dimension safe
print(f"Number of genes before HVG selection: {adata.n_vars}")
sc.pp.highly_variable_genes(
    adata,
    flavor="seurat_v3",
    n_top_genes=2000,
    layer="counts",
    batch_key="batch",
    subset=True,
)
print(f"Number of genes after HVG selection: {adata.n_vars}")
```

Example 18 (python):
```python
adata.raw = adata  # keep full dimension safe
print(f"Number of genes before HVG selection: {adata.n_vars}")
sc.pp.highly_variable_genes(
    adata,
    flavor="seurat_v3",
    n_top_genes=2000,
    layer="counts",
    batch_key="batch",
    subset=True,
)
print(f"Number of genes after HVG selection: {adata.n_vars}")
```

Example 19 (unknown):
```unknown
Number of genes before HVG selection: 15148
Number of genes after HVG selection: 2000
```

Example 20 (unknown):
```unknown
Number of genes before HVG selection: 15148
Number of genes after HVG selection: 2000
```

Example 21 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
scvi_model = scvi.model.SCVI(adata, n_layers=2, n_latent=30, gene_likelihood="nb")
scvi_model.train(max_epochs=300)
```

Example 22 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
scvi_model = scvi.model.SCVI(adata, n_layers=2, n_latent=30, gene_likelihood="nb")
scvi_model.train(max_epochs=300)
```

Example 23 (unknown):
```unknown
classifier_parameters={"logits": False}
```

Example 24 (unknown):
```unknown
scvi-tools>=1.1.0
```

Example 25 (unknown):
```unknown
linear_classifier=True
```

Example 26 (python):
```python
model_no_fix = scvi.model.SCANVI.from_scvi_model(
    scvi_model,
    adata=adata,
    labels_key="cell_type",
    unlabeled_category="Unknown",
    classifier_parameters={"logits": False},
)
model_no_fix.train(max_epochs=100, check_val_every_n_epoch=1)
```

Example 27 (python):
```python
model_no_fix = scvi.model.SCANVI.from_scvi_model(
    scvi_model,
    adata=adata,
    labels_key="cell_type",
    unlabeled_category="Unknown",
    classifier_parameters={"logits": False},
)
model_no_fix.train(max_epochs=100, check_val_every_n_epoch=1)
```

Example 28 (unknown):
```unknown
INFO     Training for 100 epochs.
```

Example 29 (unknown):
```unknown
INFO     Training for 100 epochs.
```

Example 30 (python):
```python
model_fix = scvi.model.SCANVI.from_scvi_model(
    scvi_model,
    adata=adata,
    labels_key="cell_type",
    unlabeled_category="Unknown",
)
model_fix.train(max_epochs=100, check_val_every_n_epoch=1)
```

Example 31 (python):
```python
model_fix = scvi.model.SCANVI.from_scvi_model(
    scvi_model,
    adata=adata,
    labels_key="cell_type",
    unlabeled_category="Unknown",
)
model_fix.train(max_epochs=100, check_val_every_n_epoch=1)
```

Example 32 (unknown):
```unknown
INFO     Training for 100 epochs.
```

Example 33 (unknown):
```unknown
INFO     Training for 100 epochs.
```

Example 34 (python):
```python
model_fix_linear = scvi.model.SCANVI.from_scvi_model(
    scvi_model,
    adata=adata,
    labels_key="cell_type",
    unlabeled_category="Unknown",
    linear_classifier=True,
)
model_fix_linear.train(max_epochs=100, check_val_every_n_epoch=1)
```

Example 35 (python):
```python
model_fix_linear = scvi.model.SCANVI.from_scvi_model(
    scvi_model,
    adata=adata,
    labels_key="cell_type",
    unlabeled_category="Unknown",
    linear_classifier=True,
)
model_fix_linear.train(max_epochs=100, check_val_every_n_epoch=1)
```

Example 36 (unknown):
```unknown
INFO     Training for 100 epochs.
```

Example 37 (unknown):
```unknown
INFO     Training for 100 epochs.
```

Example 38 (python):
```python
def plot_classification_metrics(
    model_no_fix: scvi.model.SCANVI,
    model_fix: scvi.model.SCANVI,
    model_fix_linear: scvi.model.SCANVI,
):
    fig, axes = plt.subplots(nrows=3, ncols=3, figsize=(10.5, 7), sharey=False, sharex=True)

    def plot_metric(ax, metric, model, title, ylim, lw=1.25):
        ax.plot(
            model.history[f"train_{metric}"],
            label="train",
            color="darkgreen",
            linewidth=lw,
        )
        ax.plot(
            model.history[f"validation_{metric}"],
            label="validation",
            color="firebrick",
            linewidth=lw,
        )
        ax.set_ylim(ylim)
        ax.legend()
        ax.set_title(title)

    metrics = ["classification_loss", "calibration_error", "accuracy"]
    ylims = [(-0.1, 2.3), (-0.01, 0.18), (0.8, 1.0)]
    models = [model_no_fix, model_fix, model_fix_linear]
    model_names = ["No fix", "Fix", "Fix linear"]

    for i, (metric, ylim) in enumerate(zip(metrics, ylims, strict=False)):
        for j, (model, model_name) in enumerate(zip(models, model_names, strict=False)):
            plot_metric(axes[i, j], metric, model, model_name, ylim=ylim)

    fig.text(-0.01, 0.8, "Classification loss", va="center", rotation="vertical")
    fig.text(-0.01, 0.5, "Calibration error", va="center", rotation="vertical")
    fig.text(-0.01, 0.2, "Accuracy", va="center", rotation="vertical")
    fig.text(0.5, -0.01, "Epoch", ha="center")
    fig.tight_layout()
```

Example 39 (python):
```python
def plot_classification_metrics(
    model_no_fix: scvi.model.SCANVI,
    model_fix: scvi.model.SCANVI,
    model_fix_linear: scvi.model.SCANVI,
):
    fig, axes = plt.subplots(nrows=3, ncols=3, figsize=(10.5, 7), sharey=False, sharex=True)

    def plot_metric(ax, metric, model, title, ylim, lw=1.25):
        ax.plot(
            model.history[f"train_{metric}"],
            label="train",
            color="darkgreen",
            linewidth=lw,
        )
        ax.plot(
            model.history[f"validation_{metric}"],
            label="validation",
            color="firebrick",
            linewidth=lw,
        )
        ax.set_ylim(ylim)
        ax.legend()
        ax.set_title(title)

    metrics = ["classification_loss", "calibration_error", "accuracy"]
    ylims = [(-0.1, 2.3), (-0.01, 0.18), (0.8, 1.0)]
    models = [model_no_fix, model_fix, model_fix_linear]
    model_names = ["No fix", "Fix", "Fix linear"]

    for i, (metric, ylim) in enumerate(zip(metrics, ylims, strict=False)):
        for j, (model, model_name) in enumerate(zip(models, model_names, strict=False)):
            plot_metric(axes[i, j], metric, model, model_name, ylim=ylim)

    fig.text(-0.01, 0.8, "Classification loss", va="center", rotation="vertical")
    fig.text(-0.01, 0.5, "Calibration error", va="center", rotation="vertical")
    fig.text(-0.01, 0.2, "Accuracy", va="center", rotation="vertical")
    fig.text(0.5, -0.01, "Epoch", ha="center")
    fig.tight_layout()
```

Example 40 (unknown):
```unknown
plot_classification_metrics(model_no_fix, model_fix, model_fix_linear)
```

Example 41 (unknown):
```unknown
plot_classification_metrics(model_no_fix, model_fix, model_fix_linear)
```

Example 42 (python):
```python
def plot_confusion_matrices(
    model_no_fix: scvi.model.SCANVI,
    model_fix: scvi.model.SCANVI,
    model_fix_linear: scvi.model.SCANVI,
    subset: str | None = None,
    prediction_key: str = "_prediction",
    labels_key: str = "cell_type",
):
    fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(18, 6.375), sharey=False, sharex=False)

    def plot_confusion_matrix(ax, model, title, subset):
        adata = model.adata
        adata.obs[prediction_key] = model.predict()

        if subset == "validation":
            adata = adata[model.validation_indices].copy()
        elif subset == "train":
            adata = adata[model.train_indices].copy()

        df = adata.obs.groupby([labels_key, prediction_key]).size().unstack(fill_value=0)
        conf_mat = df / df.sum(axis=1).values[:, np.newaxis]

        _ = ax.pcolor(conf_mat, cmap="cividis", vmin=0, vmax=1)
        _ = ax.set_xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
        _ = ax.set_yticks(np.arange(0.5, len(df.index), 1), df.index)
        ax.set_title(title)

    models = [model_no_fix, model_fix, model_fix_linear]
    model_names = ["No fix", "Fix", "Fix linear"]

    for model, model_name, ax in zip(models, model_names, axes, strict=False):
        plot_confusion_matrix(ax, model, model_name, subset)

    fig.text(0.0, 0.5, "Observed", va="center", rotation="vertical")
    fig.text(0.5, 0.0, "Predicted", ha="center")
    fig.tight_layout()
```

Example 43 (python):
```python
def plot_confusion_matrices(
    model_no_fix: scvi.model.SCANVI,
    model_fix: scvi.model.SCANVI,
    model_fix_linear: scvi.model.SCANVI,
    subset: str | None = None,
    prediction_key: str = "_prediction",
    labels_key: str = "cell_type",
):
    fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(18, 6.375), sharey=False, sharex=False)

    def plot_confusion_matrix(ax, model, title, subset):
        adata = model.adata
        adata.obs[prediction_key] = model.predict()

        if subset == "validation":
            adata = adata[model.validation_indices].copy()
        elif subset == "train":
            adata = adata[model.train_indices].copy()

        df = adata.obs.groupby([labels_key, prediction_key]).size().unstack(fill_value=0)
        conf_mat = df / df.sum(axis=1).values[:, np.newaxis]

        _ = ax.pcolor(conf_mat, cmap="cividis", vmin=0, vmax=1)
        _ = ax.set_xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
        _ = ax.set_yticks(np.arange(0.5, len(df.index), 1), df.index)
        ax.set_title(title)

    models = [model_no_fix, model_fix, model_fix_linear]
    model_names = ["No fix", "Fix", "Fix linear"]

    for model, model_name, ax in zip(models, model_names, axes, strict=False):
        plot_confusion_matrix(ax, model, model_name, subset)

    fig.text(0.0, 0.5, "Observed", va="center", rotation="vertical")
    fig.text(0.5, 0.0, "Predicted", ha="center")
    fig.tight_layout()
```

Example 44 (unknown):
```unknown
plot_confusion_matrices(model_no_fix, model_fix, model_fix_linear, subset="validation")
```

Example 45 (unknown):
```unknown
plot_confusion_matrices(model_no_fix, model_fix, model_fix_linear, subset="validation")
```

Example 46 (python):
```python
def plot_latent_umaps(
    model_no_fix: scvi.model.SCANVI,
    model_fix: scvi.model.SCANVI,
    model_fix_linear: scvi.model.SCANVI,
    color: list | str | None = None,
    subset: str | None = None,
    latent_key: str = "_latent",
):
    fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(11, 3), sharey=False, sharex=False)

    def plot_latent_umap(ax, model, title, subset, legend_loc):
        adata = model.adata
        adata.obsm[latent_key] = model.get_latent_representation()
        sc.pp.neighbors(adata, use_rep=latent_key)

        if subset == "validation":
            adata = model.adata[model.validation_indices].copy()
        elif subset == "train":
            adata = model.adata[model.train_indices].copy()

        sc.tl.umap(adata, min_dist=0.3)
        sc.pl.umap(
            adata,
            color=color,
            frameon=False,
            ncols=1,
            ax=ax,
            show=False,
            legend_loc=legend_loc,
        )
        ax.set_title(title)

    models = [model_no_fix, model_fix, model_fix_linear]
    model_names = ["No fix", "Fix", "Fix linear"]
    legend_loc = ["none", "none", "right margin"]

    for model, model_name, ax, leg_loc in zip(models, model_names, axes, legend_loc, strict=False):
        plot_latent_umap(ax, model, model_name, subset, leg_loc)

    fig.text(0.0, 0.5, "UMAP_2", va="center", rotation="vertical")
    fig.text(0.5, 0.0, "UMAP_1", ha="center")
    fig.tight_layout()
```

Example 47 (python):
```python
def plot_latent_umaps(
    model_no_fix: scvi.model.SCANVI,
    model_fix: scvi.model.SCANVI,
    model_fix_linear: scvi.model.SCANVI,
    color: list | str | None = None,
    subset: str | None = None,
    latent_key: str = "_latent",
):
    fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(11, 3), sharey=False, sharex=False)

    def plot_latent_umap(ax, model, title, subset, legend_loc):
        adata = model.adata
        adata.obsm[latent_key] = model.get_latent_representation()
        sc.pp.neighbors(adata, use_rep=latent_key)

        if subset == "validation":
            adata = model.adata[model.validation_indices].copy()
        elif subset == "train":
            adata = model.adata[model.train_indices].copy()

        sc.tl.umap(adata, min_dist=0.3)
        sc.pl.umap(
            adata,
            color=color,
            frameon=False,
            ncols=1,
            ax=ax,
            show=False,
            legend_loc=legend_loc,
        )
        ax.set_title(title)

    models = [model_no_fix, model_fix, model_fix_linear]
    model_names = ["No fix", "Fix", "Fix linear"]
    legend_loc = ["none", "none", "right margin"]

    for model, model_name, ax, leg_loc in zip(models, model_names, axes, legend_loc, strict=False):
        plot_latent_umap(ax, model, model_name, subset, leg_loc)

    fig.text(0.0, 0.5, "UMAP_2", va="center", rotation="vertical")
    fig.text(0.5, 0.0, "UMAP_1", ha="center")
    fig.tight_layout()
```

Example 48 (unknown):
```unknown
plot_latent_umaps(model_no_fix, model_fix, model_fix_linear, color="cell_type")
```

Example 49 (unknown):
```unknown
plot_latent_umaps(model_no_fix, model_fix, model_fix_linear, color="cell_type")
```

Example 50 (python):
```python
X_SCVI_KEY = "X_scvi"
X_SCANVI_NO_FIX_KEY = "X_scanvi_no_fix"
X_SCANVI_FIX_KEY = "X_scanvi_fix"
X_SCANVI_FIX_LINEAR_KEY = "X_scanvi_fix_linear"

adata.obsm[X_SCVI_KEY] = scvi_model.get_latent_representation()
adata.obsm[X_SCANVI_NO_FIX_KEY] = model_no_fix.get_latent_representation()
adata.obsm[X_SCANVI_FIX_KEY] = model_fix.get_latent_representation()
adata.obsm[X_SCANVI_FIX_LINEAR_KEY] = model_fix_linear.get_latent_representation()
```

Example 51 (python):
```python
X_SCVI_KEY = "X_scvi"
X_SCANVI_NO_FIX_KEY = "X_scanvi_no_fix"
X_SCANVI_FIX_KEY = "X_scanvi_fix"
X_SCANVI_FIX_LINEAR_KEY = "X_scanvi_fix_linear"

adata.obsm[X_SCVI_KEY] = scvi_model.get_latent_representation()
adata.obsm[X_SCANVI_NO_FIX_KEY] = model_no_fix.get_latent_representation()
adata.obsm[X_SCANVI_FIX_KEY] = model_fix.get_latent_representation()
adata.obsm[X_SCANVI_FIX_LINEAR_KEY] = model_fix_linear.get_latent_representation()
```

Example 52 (python):
```python
bm = Benchmarker(
    adata,
    batch_key="batch",
    label_key="cell_type",
    embedding_obsm_keys=[
        "X_pca",
        X_SCVI_KEY,
        X_SCANVI_NO_FIX_KEY,
        X_SCANVI_FIX_KEY,
        X_SCANVI_FIX_LINEAR_KEY,
    ],
    n_jobs=-1,
)
bm.benchmark()
```

Example 53 (python):
```python
bm = Benchmarker(
    adata,
    batch_key="batch",
    label_key="cell_type",
    embedding_obsm_keys=[
        "X_pca",
        X_SCVI_KEY,
        X_SCANVI_NO_FIX_KEY,
        X_SCANVI_FIX_KEY,
        X_SCANVI_FIX_LINEAR_KEY,
    ],
    n_jobs=-1,
)
bm.benchmark()
```

Example 54 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 55 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 56 (unknown):
```unknown
<plottable.table.Table at 0x744a72bb0170>
```

Example 57 (unknown):
```unknown
<plottable.table.Table at 0x744a72bb0170>
```

---

## Linearly decoded VAE — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scrna/linear_decoder.html

**Contents:**
- Linearly decoded VAE
- Contents
- Linearly decoded VAE#
- Initialization#
- Create and fit LDVAE model#
- Extract and plot latent dimensions for cells#

This notebook shows how to use the ‘linearly decoded VAE’ model which explicitly links latent variables of cells to genes.

The scVI model learns low-dimensional latent representations of cells which get mapped to parameters of probability distributions which can generate counts consistent to what is observed from data. In the standard version of scVI these parameters for each gene and cell arise from applying neural networks to the latent variables. Neural networks are flexible and can represent non-linearities in the data. This comes at a price, there is no direct link between a latent variable dimension and any potential set of genes which would covary across it.

The LDVAE model replaces the neural networks with linear functions. Now a higher value along a latent dimension will directly correspond to higher expression of the genes with high weights assigned to that dimension.

This leads to a generative model comparable to probabilistic PCA or factor analysis, but generates counts rather than real numbers. Using the framework of scVI also allows variational inference which scales to very large datasets and can make use of GPUs for additional speed.

This notebook demonstrates how to fit an LDVAE model to scRNA-seq data, plot the latent variables, and interpret which genes are linked to latent variables.

As an example, we use the PBMC 10K from 10x Genomics.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

Load data and select the top 1000 variable genes with seurat_v3 method

First subsample 1,000 genes from the original data.

Then we initialize an LinearSCVI model. Here we set the latent space to have 10 dimensions.

Inspecting the convergence

From the fitted model we extract the (mean) values for the latent dimensions. We store the values in the AnnData object for convenience.

Now we can plot the latent dimension coordinates for each cell. A quick (albeit not complete) way to view these is to make a series of 2D scatter plots that cover all the dimensions. Since we are representing the cells by 10 dimensions, this leads to 5 scatter plots.

The question now is how does the latent dimensions link to genes?

For a given cell x, the expression of the gene g is proportional to x_g = w_(1, g) * z_1 + … + w_(10, g) * z_10. Moving from low values to high values in z_1 will mostly affect expression of genes with large w_(1, :) weights. We can extract these weights from the LDVAE model, and identify which genes have high weights for each latent dimension.

For every latent variable Z, we extract the genes with largest magnitude, and separate genes with large negative values from genes with large positive values. We print out the top 5 genes in each direction for each latent variable.

It is important to keep in mind that unlike traditional PCA, these latent variables are not ordered. Z_0 does not necessarily explain more variance than Z_1.

These top genes can be interpreted as following most of the structural variation in the data.

The LinearSCVI model further supports the same scVI functionality as the SCVI model, so all posterior methods work the same. Here we show how to use scanpy to visualize the latent space.

Isolating perturbation-induced variations with contrastiveVI

Topic Modeling with Amortized LDA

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
import os
import tempfile

import matplotlib.pyplot as plt
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 6 (python):
```python
import os
import tempfile

import matplotlib.pyplot as plt
import scanpy as sc
import scvi
import seaborn as sns
import torch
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
Last run with scvi-tools version: 1.1.6
```

Example 10 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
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

Example 13 (python):
```python
adata_path = os.path.join(save_dir.name, "pbmc_10k_protein_v3.h5ad")
adata = sc.read(
    adata_path,
    backup_url="https://github.com/YosefLab/scVI-data/raw/master/pbmc_10k_protein_v3.h5ad?raw=true",
)

adata
```

Example 14 (python):
```python
adata_path = os.path.join(save_dir.name, "pbmc_10k_protein_v3.h5ad")
adata = sc.read(
    adata_path,
    backup_url="https://github.com/YosefLab/scVI-data/raw/master/pbmc_10k_protein_v3.h5ad?raw=true",
)

adata
```

Example 15 (unknown):
```unknown
AnnData object with n_obs × n_vars = 6855 × 16727
    obs: 'n_genes', 'percent_mito', 'n_counts'
    var: 'n_cells', 'highly_variable', 'encode', 'hvg_encode'
    uns: 'protein_names'
    obsm: 'protein_expression'
```

Example 16 (unknown):
```unknown
AnnData object with n_obs × n_vars = 6855 × 16727
    obs: 'n_genes', 'percent_mito', 'n_counts'
    var: 'n_cells', 'highly_variable', 'encode', 'hvg_encode'
    uns: 'protein_names'
    obsm: 'protein_expression'
```

Example 17 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=10e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`

sc.pp.highly_variable_genes(
    adata, flavor="seurat_v3", layer="counts", n_top_genes=1000, subset=True
)
```

Example 18 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=10e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`

sc.pp.highly_variable_genes(
    adata, flavor="seurat_v3", layer="counts", n_top_genes=1000, subset=True
)
```

Example 19 (python):
```python
scvi.model.LinearSCVI.setup_anndata(adata, layer="counts")
model = scvi.model.LinearSCVI(adata, n_latent=10)
```

Example 20 (python):
```python
scvi.model.LinearSCVI.setup_anndata(adata, layer="counts")
model = scvi.model.LinearSCVI(adata, n_latent=10)
```

Example 21 (unknown):
```unknown
model.train(max_epochs=250, plan_kwargs={"lr": 5e-3}, check_val_every_n_epoch=10)
```

Example 22 (unknown):
```unknown
model.train(max_epochs=250, plan_kwargs={"lr": 5e-3}, check_val_every_n_epoch=10)
```

Example 23 (unknown):
```unknown
train_elbo = model.history["elbo_train"][1:]
test_elbo = model.history["elbo_validation"]

ax = train_elbo.plot()
test_elbo.plot(ax=ax)
```

Example 24 (unknown):
```unknown
train_elbo = model.history["elbo_train"][1:]
test_elbo = model.history["elbo_validation"]

ax = train_elbo.plot()
test_elbo.plot(ax=ax)
```

Example 25 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 26 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 27 (python):
```python
Z_hat = model.get_latent_representation()
for i, z in enumerate(Z_hat.T):
    adata.obs[f"Z_{i}"] = z
```

Example 28 (python):
```python
Z_hat = model.get_latent_representation()
for i, z in enumerate(Z_hat.T):
    adata.obs[f"Z_{i}"] = z
```

Example 29 (python):
```python
fig = plt.figure(figsize=(12, 8))

for f in range(0, 9, 2):
    plt.subplot(2, 3, int(f / 2) + 1)

    plt.scatter(adata.obs[f"Z_{f}"], adata.obs[f"Z_{f + 1}"], marker=".", s=4, label="Cells")

    plt.xlabel(f"Z_{f}")
    plt.ylabel(f"Z_{f + 1}")

plt.subplot(2, 3, 6)
plt.scatter(adata.obs[f"Z_{f}"], adata.obs[f"Z_{f + 1}"], marker=".", label="Cells", s=4)
plt.scatter(adata.obs[f"Z_{f}"], adata.obs[f"Z_{f + 1}"], c="w", label=None)
plt.gca().set_frame_on(False)
plt.gca().axis("off")

lgd = plt.legend(scatterpoints=3, loc="upper left")
for handle in lgd.legend_handles:
    handle.set_sizes([200])


plt.tight_layout()
```

Example 30 (python):
```python
fig = plt.figure(figsize=(12, 8))

for f in range(0, 9, 2):
    plt.subplot(2, 3, int(f / 2) + 1)

    plt.scatter(adata.obs[f"Z_{f}"], adata.obs[f"Z_{f + 1}"], marker=".", s=4, label="Cells")

    plt.xlabel(f"Z_{f}")
    plt.ylabel(f"Z_{f + 1}")

plt.subplot(2, 3, 6)
plt.scatter(adata.obs[f"Z_{f}"], adata.obs[f"Z_{f + 1}"], marker=".", label="Cells", s=4)
plt.scatter(adata.obs[f"Z_{f}"], adata.obs[f"Z_{f + 1}"], c="w", label=None)
plt.gca().set_frame_on(False)
plt.gca().axis("off")

lgd = plt.legend(scatterpoints=3, loc="upper left")
for handle in lgd.legend_handles:
    handle.set_sizes([200])


plt.tight_layout()
```

Example 31 (unknown):
```unknown
loadings = model.get_loadings()
loadings.head()
```

Example 32 (unknown):
```unknown
loadings = model.get_loadings()
loadings.head()
```

Example 33 (python):
```python
print(
    "Top loadings by magnitude\n------------------------------------------------------------------"
    "---------------------"
)
for clmn_ in loadings:
    loading_ = loadings[clmn_].sort_values()
    fstr = clmn_ + ":\t"
    fstr += "\t".join([f"{i}, {loading_[i]:.2}" for i in loading_.head(5).index])
    fstr += "\n\t...\n\t"
    fstr += "\t".join([f"{i}, {loading_[i]:.2}" for i in loading_.tail(5).index])
    print(
        fstr
        + "\n-------------------------------------------------------------------------------------"
        "--\n"
    )
```

Example 34 (python):
```python
print(
    "Top loadings by magnitude\n------------------------------------------------------------------"
    "---------------------"
)
for clmn_ in loadings:
    loading_ = loadings[clmn_].sort_values()
    fstr = clmn_ + ":\t"
    fstr += "\t".join([f"{i}, {loading_[i]:.2}" for i in loading_.head(5).index])
    fstr += "\n\t...\n\t"
    fstr += "\t".join([f"{i}, {loading_[i]:.2}" for i in loading_.tail(5).index])
    print(
        fstr
        + "\n-------------------------------------------------------------------------------------"
        "--\n"
    )
```

Example 35 (unknown):
```unknown
Top loadings by magnitude
---------------------------------------------------------------------------------------
Z_0:	PTGDS, -1.0	GNLY, -1.0	CES1, -1.0	LMNA, -0.96	TYROBP, -0.83
	...
	LMO7-AS1, 1.8	IGHD, 1.8	CD8B, 1.9	CCR7, 1.9	LRRN3, 2.0
---------------------------------------------------------------------------------------

Z_1:	IGLL5, -0.89	LYPD2, -0.73	MEG3, -0.7	PLD4, -0.69	AL139020.1, -0.66
	...
	CLU, 1.4	PMCH, 1.4	EMP1, 1.4	LMNA, 1.6	ZNF683, 1.9
---------------------------------------------------------------------------------------

Z_2:	LINC02446, -1.0	CD160, -1.0	HBA1, -1.0	LCNL1, -0.93	CLIC3, -0.89
	...
	COL5A3, 1.2	FOXP3, 1.2	CTLA4, 1.2	DUSP4, 1.4	IFI27, 1.6
---------------------------------------------------------------------------------------

Z_3:	C1QA, -1.8	FPR3, -1.7	C1QB, -1.6	TRDC, -1.6	GFRA2, -1.5
	...
	IGHG1, 0.81	SERPINB2, 0.83	COCH, 0.9	IGLV1-51, 0.93	IGLV6-57, 1.0
---------------------------------------------------------------------------------------

Z_4:	EGR3, -1.3	GZMK, -1.3	TRBV14, -1.1	SPTSSB, -0.86	SLC4A10, -0.86
	...
	PPBP, 0.87	PTCRA, 0.94	AC007240.1, 0.94	TRIM58, 1.0	PF4, 1.1
---------------------------------------------------------------------------------------

Z_5:	CERS3, -1.2	TSHZ2, -1.0	CD40LG, -0.94	EGR3, -0.94	CCR10, -0.92
	...
	XCL2, 1.5	CCL5, 1.6	GZMK, 1.9	KLRC1, 2.1	KLRC2, 2.4
---------------------------------------------------------------------------------------

Z_6:	LPL, -1.0	HBA1, -1.0	ARG1, -0.97	TNFAIP6, -0.95	ACSS3, -0.9
	...
	AXL, 1.2	FCER1A, 1.3	PPP1R14A, 1.3	MME, 1.3	LILRA4, 1.4
---------------------------------------------------------------------------------------

Z_7:	CXCL10, -1.7	GP9, -1.2	TTC36, -1.0	FCRL5, -0.98	PF4, -0.96
	...
	BIRC5, 1.1	CCNB2, 1.1	CAVIN3, 1.2	ENHO, 1.2	FCER1A, 1.5
---------------------------------------------------------------------------------------

Z_8:	SHISA8, -1.4	SDR16C5, -1.3	HLA-DQA1, -1.2	KCNG1, -1.2	ARG1, -1.2
	...
	KRT86, 1.0	UHRF1, 1.1	C7ORF57, 1.1	KLRC1, 1.2	S100B, 1.7
---------------------------------------------------------------------------------------

Z_9:	TMEM176B, -1.7	NRG1, -1.6	S100A8, -1.6	S100A9, -1.6	LYZ, -1.6
	...
	TRGC1, 2.3	CXCR3, 2.4	KLRB1, 2.5	TRGC2, 2.5	TRDC, 2.5
---------------------------------------------------------------------------------------
```

Example 36 (unknown):
```unknown
Top loadings by magnitude
---------------------------------------------------------------------------------------
Z_0:	PTGDS, -1.0	GNLY, -1.0	CES1, -1.0	LMNA, -0.96	TYROBP, -0.83
	...
	LMO7-AS1, 1.8	IGHD, 1.8	CD8B, 1.9	CCR7, 1.9	LRRN3, 2.0
---------------------------------------------------------------------------------------

Z_1:	IGLL5, -0.89	LYPD2, -0.73	MEG3, -0.7	PLD4, -0.69	AL139020.1, -0.66
	...
	CLU, 1.4	PMCH, 1.4	EMP1, 1.4	LMNA, 1.6	ZNF683, 1.9
---------------------------------------------------------------------------------------

Z_2:	LINC02446, -1.0	CD160, -1.0	HBA1, -1.0	LCNL1, -0.93	CLIC3, -0.89
	...
	COL5A3, 1.2	FOXP3, 1.2	CTLA4, 1.2	DUSP4, 1.4	IFI27, 1.6
---------------------------------------------------------------------------------------

Z_3:	C1QA, -1.8	FPR3, -1.7	C1QB, -1.6	TRDC, -1.6	GFRA2, -1.5
	...
	IGHG1, 0.81	SERPINB2, 0.83	COCH, 0.9	IGLV1-51, 0.93	IGLV6-57, 1.0
---------------------------------------------------------------------------------------

Z_4:	EGR3, -1.3	GZMK, -1.3	TRBV14, -1.1	SPTSSB, -0.86	SLC4A10, -0.86
	...
	PPBP, 0.87	PTCRA, 0.94	AC007240.1, 0.94	TRIM58, 1.0	PF4, 1.1
---------------------------------------------------------------------------------------

Z_5:	CERS3, -1.2	TSHZ2, -1.0	CD40LG, -0.94	EGR3, -0.94	CCR10, -0.92
	...
	XCL2, 1.5	CCL5, 1.6	GZMK, 1.9	KLRC1, 2.1	KLRC2, 2.4
---------------------------------------------------------------------------------------

Z_6:	LPL, -1.0	HBA1, -1.0	ARG1, -0.97	TNFAIP6, -0.95	ACSS3, -0.9
	...
	AXL, 1.2	FCER1A, 1.3	PPP1R14A, 1.3	MME, 1.3	LILRA4, 1.4
---------------------------------------------------------------------------------------

Z_7:	CXCL10, -1.7	GP9, -1.2	TTC36, -1.0	FCRL5, -0.98	PF4, -0.96
	...
	BIRC5, 1.1	CCNB2, 1.1	CAVIN3, 1.2	ENHO, 1.2	FCER1A, 1.5
---------------------------------------------------------------------------------------

Z_8:	SHISA8, -1.4	SDR16C5, -1.3	HLA-DQA1, -1.2	KCNG1, -1.2	ARG1, -1.2
	...
	KRT86, 1.0	UHRF1, 1.1	C7ORF57, 1.1	KLRC1, 1.2	S100B, 1.7
---------------------------------------------------------------------------------------

Z_9:	TMEM176B, -1.7	NRG1, -1.6	S100A8, -1.6	S100A9, -1.6	LYZ, -1.6
	...
	TRGC1, 2.3	CXCR3, 2.4	KLRB1, 2.5	TRGC2, 2.5	TRDC, 2.5
---------------------------------------------------------------------------------------
```

Example 37 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
SCVI_CLUSTERS_KEY = "leiden_scVI"

adata.obsm[SCVI_LATENT_KEY] = Z_hat
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY, n_neighbors=20)
sc.tl.umap(adata, min_dist=0.3)
sc.tl.leiden(adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.8)
```

Example 38 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
SCVI_CLUSTERS_KEY = "leiden_scVI"

adata.obsm[SCVI_LATENT_KEY] = Z_hat
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY, n_neighbors=20)
sc.tl.umap(adata, min_dist=0.3)
sc.tl.leiden(adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.8)
```

Example 39 (python):
```python
sc.pl.umap(adata, color=[SCVI_CLUSTERS_KEY])
```

Example 40 (python):
```python
sc.pl.umap(adata, color=[SCVI_CLUSTERS_KEY])
```

Example 41 (python):
```python
zs = [f"Z_{i}" for i in range(model.n_latent)]
sc.pl.umap(adata, color=zs, ncols=3)
```

Example 42 (python):
```python
zs = [f"Z_{i}" for i in range(model.n_latent)]
sc.pl.umap(adata, color=zs, ncols=3)
```

---
