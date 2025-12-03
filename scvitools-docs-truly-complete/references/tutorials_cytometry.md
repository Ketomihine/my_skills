# Scvitools-Docs-Truly-Complete - Tutorials Cytometry

**Pages:** 3

---

## Cytometry — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/index_cytometry.html

**Contents:**
- Cytometry
- Cytometry#
    - Quick start tutorial for CytoVI
    - Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI

Quick start tutorial for CytoVI Correct batch effects in cytometry data experiments with cytoVI Cytometry

Correct batch effects in cytometry data experiments with cytoVI

Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI Perform multi-panel integration and downstream advanced analysis with CytoVI Cytometry

Perform multi-panel integration and downstream advanced analysis with CytoVI

scBasset: Batch correction of scATACseq data

Quick start tutorial for CytoVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Quick start tutorial for CytoVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/cytometry/CytoVI_batch_correction_tutorial.html

**Contents:**
- Quick start tutorial for CytoVI
- Contents
- Quick start tutorial for CytoVI#
- Loading the data#
- Preprocessing the data and quality control#
- Training a CytoVI model#
- Visualizing and clustering the CytoVI latent space#
- Quantifying the abundance of immune cells present in the PBMCs#

In this tutorial, we go through the steps of training CytoVI, a deep generative model that leverages antibody-based single-cell profiles to learn a biologically meaningful latent representation of each cell. CytoVI is designed for protein expression measurements (from flow cytometry, mass cytometry or CITE-seq data) and captures both technical and biological variation, enabling the generation of denoised marker intensities and interpretable low-dimensional embeddings.

In this tutorial, we go through the steps of training a CytoVI model using full spectrum cytometry data of peripheral blood mononuclear cells (PBMCs). We will analyze two repeated measurements of cryopreserved PBMCs from the same biological donor that were thawed and analyzed on two consecutive days (and thereby only differ in technical variation). We will demonstrate how CytoVI yields a joint cell state representation across these two measurements and effectively mitigates technical variation. We will then utilize this shared cell representation to annotate the immune subsets present in the PBMCs and quantify their abundance.

Plan for this tutorial:

Preprocessing the data and quality control

Training a CytoVI model

Visualizing and clustering the CytoVI latent space

Quantifying the abundance of immune cells present in the PBMCs

For this tutorial we will use full spectrum cytometry data of a single antibody-panel targeting 35 protein parameters and additional morphological features for FSC and SSC from the SARS-CoV-2 vaccine study from Nuñez, Schmid & Power et al. 2023 (Nature Immunology, https://doi.org/10.1038/s41590-023-01499-w). We will download a subset of the data comprising one donor that was measured in two different batches and thus served as a internal batch normalization control of the original study. Importantly, these data have already been corrected for fluorescent spillover and live single cells were exported.

We will read the fcs files and store the cytometry data as an AnnData object, similarly as common practice in scRNAseq and spatial transcriptomics analyses. If you are unfamilliar with AnnData, you can get a quick start here: https://anndata.readthedocs.io/en/latest/tutorials/notebooks/getting-started.html.

When reading the fcs files we will omit variables that are not informative for downstream processing remove_markers=['Time', 'LD', '-']. By default we store the raw protein expression in adata.X and adata.layers['raw'].

Before training CytoVI, we need to transform and normalize the cytometry data to make it more suitable for modeling.

Full spectrum cytometry produces fluorescence intensities that span several orders of magnitude. Because antibody-based single-cell measurements are relative by nature, preprocessing of the data is commonly performed before visualization or modeling. Cytometry data are typically transformed using functions like the hyperbolic arcsin, logicle, or biexponential to compress dynamic range and stabilize variance. This is usually followed by feature-wise scaling to ensure marker expression values are on comparable scales across all channels (more information can be found e.g. at Liechti et al. 2021, Nature Immunology, https://doi.org/10.1038/s41590-021-01006-z).

While CytoVI is capable of handling cytometry data preprocessed with any of these transformations, we here follow a simple two-step preprocessing strategy commonly used for cytometry:

Arcsinh transformation: This transformation is widely used in flow cytometry to stabilize variance and improve comparability across markers. It behaves linearly at low intensities and logarithmically at high intensities.

Feature-wise min-max scaling: After transformation, we rescale each marker (feature) individually to the [0, 1] range to account for differences in brightness across different fluorophores or differences in antibody affinities.

The choice of the arcsinh cofactor can influence the representation of the data. However, we have observed that CytoVI is relatively robust to the choice of the arcsinh cofactor and recommend a global_scaling_factor for all markers within an assay. The following arcsinh cofactors are commonly used as a starting point:

2000 for full spectrum cytometry (recommended here)

100 for conventional PMT-based flow cytometry

5 for mass cytometry (CyTOF and CITE-seq)

Users can specify feature-specific arcsinh cofactors by providing a scaling_dict to cytovi.transform_arcsinh(). By default cytovi.transform_arcsinh() will take the adata.layers['raw'] as input and write the arcsinh transformed expression into adata.layers['transformed'], while cytovi.scale will save the scaled expression in adata.layers['scaled'].

After processing each batch separately, we will combine the two batches using cytovi.merge_batches(). This will automatically register a batch_key in adata.obs. In case of differences in antibody panels between the batches, this function will automatically register a nan_layer that will handle the modeling of missing markers under the hood.

For the ease of handling the data, we will subsample the combined data to 10 000 cells per batch.

We can then inspect the scaled protein expression for all the markers in both batches using histograms or biaxial plots.

Inspection of these diagnostic plots indicates already the presence of technical variation between both batches. We will assess how this affects downstream analysis by computing a UMAP from the data without controlling for technical variation. Throughout this tutorial we will use the GPU-accellerated scanpy implementations to compute a nearest neighbor graph, UMAP and leiden clustering, which will lead to performance improvements when working with large datasets.

We observe that the technical variability between the two different batches virtually obsecurs a joint downstream analysis. Therefore, we will next train a CytoVI model that explicitly controls for the technical variation between batches. For this we will register the scaled layer as the input expression to the model and the batch_key.

Optionally, the user can specify a label_key during AnnData setup, that can be used to weakly inform the model about a priori known cell type labels or we can specify a sample_key, indicating which cell came e.g. from which donor. Here we will showcase the simplest case of only specifying a batch_key.

We can print the model to get some important summary statistics about the CytoVI model.

We can then assess the training dynamics of the model to see whether it has converged.

Next we visualize the learnt latent representation of each cell that controls for the technical variability between batches. For this we access the latent space via get_latent_representation and compute an UMAP of the latent space.

We observe that this latent representation of the cells virtually removed the technical variation between the two batches. Next, we will compute the denoised (and batch corrected) protein expression.

Next, we can visualize the uncorrected and corrected protein expression for two markers that showed a strong batch effect.

We see that CytoVI has mitigated the majority of technical variation between the two replicates. Next we visualize the denoised expression on the CytoVI latent space to explore the cell types present in the PBMCs.

To identify cell states and cell types we apply leiden clustering to the CytoVI latent space. If users are looking for more fine grained clusters, increasing the resolution parameter in sc.tl.leiden will yield a higher number of clusters.

Next we will inspect the protein expression of each cluster of the latent space and use these expression profiles to annotate our clusters. Note: depending on the runtime environment used to execute the notebook, there may be slight adaptations needed for the manual annotations of the clusters.

Now we can visualize the expression profiles of the annotated cell types using key markers.

Next, we compute the relative frequencies of the cell types in the PBMCs.

We can now save the processed AnnData to disk or export the corrected fcs files using cytovi.write_fcs() for further downstream analyses. Here, we will export the AnnData as an h5ad file.

Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
# Install from GitHub for now
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (python):
```python
# Install from GitHub for now
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (python):
```python
import os
import random
import tempfile

import matplotlib.pyplot as plt  # type: ignore
import numpy as np  # type: ignore
import requests
import scanpy as sc  # type: ignore
import scvi
import torch  # type: ignore
from rich import print  # type: ignore
from scvi.external import cytovi  # type: ignore

os.environ["SCIPY_ARRAY_API"] = "1"

sc.set_figure_params(figsize=(4, 4))

scvi.settings.seed = 0
random.seed(42)
np.random.seed(42)
torch.manual_seed(42)
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (python):
```python
import os
import random
import tempfile

import matplotlib.pyplot as plt  # type: ignore
import numpy as np  # type: ignore
import requests
import scanpy as sc  # type: ignore
import scvi
import torch  # type: ignore
from rich import print  # type: ignore
from scvi.external import cytovi  # type: ignore

os.environ["SCIPY_ARRAY_API"] = "1"

sc.set_figure_params(figsize=(4, 4))

scvi.settings.seed = 0
random.seed(42)
np.random.seed(42)
torch.manual_seed(42)
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 6 (unknown):
```unknown
temp_dir_obj = tempfile.TemporaryDirectory()
data_dir = temp_dir_obj.name

urls = [
    "https://figshare.com/ndownloader/files/55982654",
    "https://figshare.com/ndownloader/files/55982657",
]

downloaded_files = []
for url in urls:
    response = requests.get(url)
    response.raise_for_status()
    cd = response.headers.get("Content-Disposition", "")
    if "filename=" in cd:
        filename = cd.split("filename=")[1].strip("\"'")
    else:
        filename = os.path.basename(url)
    file_path = os.path.join(data_dir, filename)
    with open(file_path, "wb") as f:
        f.write(response.content)
    downloaded_files.append(file_path)

downloaded_files
```

Example 7 (unknown):
```unknown
temp_dir_obj = tempfile.TemporaryDirectory()
data_dir = temp_dir_obj.name

urls = [
    "https://figshare.com/ndownloader/files/55982654",
    "https://figshare.com/ndownloader/files/55982657",
]

downloaded_files = []
for url in urls:
    response = requests.get(url)
    response.raise_for_status()
    cd = response.headers.get("Content-Disposition", "")
    if "filename=" in cd:
        filename = cd.split("filename=")[1].strip("\"'")
    else:
        filename = os.path.basename(url)
    file_path = os.path.join(data_dir, filename)
    with open(file_path, "wb") as f:
        f.write(response.content)
    downloaded_files.append(file_path)

downloaded_files
```

Example 8 (unknown):
```unknown
['/tmp/tmprzdyr5_y/Nunez_PBMCs_batch1.fcs',
 '/tmp/tmprzdyr5_y/Nunez_PBMCs_batch2.fcs']
```

Example 9 (unknown):
```unknown
['/tmp/tmprzdyr5_y/Nunez_PBMCs_batch1.fcs',
 '/tmp/tmprzdyr5_y/Nunez_PBMCs_batch2.fcs']
```

Example 10 (unknown):
```unknown
remove_markers=['Time', 'LD', '-']
```

Example 11 (python):
```python
adata.layers['raw']
```

Example 12 (python):
```python
adata_batch1 = cytovi.read_fcs(downloaded_files[0], remove_markers=["Time", "LD", "-"])
adata_batch2 = cytovi.read_fcs(downloaded_files[1], remove_markers=["Time", "LD", "-"])

adata_batch1
```

Example 13 (python):
```python
adata_batch1 = cytovi.read_fcs(downloaded_files[0], remove_markers=["Time", "LD", "-"])
adata_batch2 = cytovi.read_fcs(downloaded_files[1], remove_markers=["Time", "LD", "-"])

adata_batch1
```

Example 14 (unknown):
```unknown
AnnData object with n_obs × n_vars = 100000 × 41
    obs: 'filename', 'sample_id'
    layers: 'raw'
```

Example 15 (unknown):
```unknown
AnnData object with n_obs × n_vars = 100000 × 41
    obs: 'filename', 'sample_id'
    layers: 'raw'
```

Example 16 (unknown):
```unknown
global_scaling_factor
```

Example 17 (unknown):
```unknown
scaling_dict
```

Example 18 (unknown):
```unknown
cytovi.transform_arcsinh()
```

Example 19 (unknown):
```unknown
cytovi.transform_arcsinh()
```

Example 20 (python):
```python
adata.layers['raw']
```

Example 21 (python):
```python
adata.layers['transformed']
```

Example 22 (unknown):
```unknown
cytovi.scale
```

Example 23 (python):
```python
adata.layers['scaled']
```

Example 24 (python):
```python
cytovi.transform_arcsinh(adata_batch1, global_scaling_factor=2000)
cytovi.scale(adata_batch1)

cytovi.transform_arcsinh(adata_batch2, global_scaling_factor=2000)
cytovi.scale(adata_batch2)
```

Example 25 (python):
```python
cytovi.transform_arcsinh(adata_batch1, global_scaling_factor=2000)
cytovi.scale(adata_batch1)

cytovi.transform_arcsinh(adata_batch2, global_scaling_factor=2000)
cytovi.scale(adata_batch2)
```

Example 26 (unknown):
```unknown
cytovi.merge_batches()
```

Example 27 (python):
```python
adata = cytovi.merge_batches([adata_batch1, adata_batch2])
adata
```

Example 28 (python):
```python
adata = cytovi.merge_batches([adata_batch1, adata_batch2])
adata
```

Example 29 (unknown):
```unknown
AnnData object with n_obs × n_vars = 200000 × 41
    obs: 'filename', 'sample_id', 'batch'
    layers: 'raw', 'transformed', 'scaled'
```

Example 30 (unknown):
```unknown
AnnData object with n_obs × n_vars = 200000 × 41
    obs: 'filename', 'sample_id', 'batch'
    layers: 'raw', 'transformed', 'scaled'
```

Example 31 (python):
```python
adata = cytovi.subsample(adata, n_obs=20000, groupby="batch")
adata
```

Example 32 (python):
```python
adata = cytovi.subsample(adata, n_obs=20000, groupby="batch")
adata
```

Example 33 (unknown):
```unknown
AnnData object with n_obs × n_vars = 20000 × 41
    obs: 'filename', 'sample_id', 'batch'
    layers: 'raw', 'transformed', 'scaled'
```

Example 34 (unknown):
```unknown
AnnData object with n_obs × n_vars = 20000 × 41
    obs: 'filename', 'sample_id', 'batch'
    layers: 'raw', 'transformed', 'scaled'
```

Example 35 (python):
```python
cytovi.plot_histogram(adata, marker="all", groupby="batch", layer_key="scaled")
cytovi.plot_biaxial(adata, marker_x="CD3", marker_y="CD4", color="batch", layer_key="scaled")
```

Example 36 (python):
```python
cytovi.plot_histogram(adata, marker="all", groupby="batch", layer_key="scaled")
cytovi.plot_biaxial(adata, marker_x="CD3", marker_y="CD4", color="batch", layer_key="scaled")
```

Example 37 (python):
```python
adata.X = adata.layers["scaled"]
sc.pp.neighbors(adata, use_rep="X", transformer="pynndescent")
sc.tl.umap(adata)
sc.pl.umap(adata, color="batch")
```

Example 38 (python):
```python
adata.X = adata.layers["scaled"]
sc.pp.neighbors(adata, use_rep="X", transformer="pynndescent")
sc.tl.umap(adata)
sc.pl.umap(adata, color="batch")
```

Example 39 (python):
```python
cytovi.CYTOVI.setup_anndata(adata, layer="scaled", batch_key="batch")
model = cytovi.CYTOVI(adata)
model.train(n_epochs_kl_warmup=50)
```

Example 40 (python):
```python
cytovi.CYTOVI.setup_anndata(adata, layer="scaled", batch_key="batch")
model = cytovi.CYTOVI(adata)
model.train(n_epochs_kl_warmup=50)
```

Example 41 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 30 records. Best score: -66.610. Signaling Trainer to stop.
```

Example 42 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 30 records. Best score: -66.610. Signaling Trainer to stop.
```

Example 43 (unknown):
```unknown
CytoVI Model with the following params: 
n_hidden: 128, n_latent: 20, n_layers: 1, dropout_rate: 0.1, 
protein_likelihood: normal, latent_distribution: normal, 
MoG prior: True, n_labels 1, n_proteins: 41, 
Impute missing markers: False
Training status: Trained
```

Example 44 (python):
```python
plt.plot(model.history["elbo_train"], label="Train")
plt.plot(model.history["elbo_validation"], label="Validation")
plt.xlabel("Epochs")
plt.ylabel("ELBO")
plt.legend()
plt.title("Training vs Validation ELBO")
plt.show()
```

Example 45 (python):
```python
plt.plot(model.history["elbo_train"], label="Train")
plt.plot(model.history["elbo_validation"], label="Validation")
plt.xlabel("Epochs")
plt.ylabel("ELBO")
plt.legend()
plt.title("Training vs Validation ELBO")
plt.show()
```

Example 46 (unknown):
```unknown
get_latent_representation
```

Example 47 (python):
```python
adata.obsm["X_CytoVI"] = model.get_latent_representation()
sc.pp.neighbors(adata, use_rep="X_CytoVI", transformer="pynndescent")
sc.tl.umap(adata)
sc.pl.umap(adata, color="batch")
```

Example 48 (python):
```python
adata.obsm["X_CytoVI"] = model.get_latent_representation()
sc.pp.neighbors(adata, use_rep="X_CytoVI", transformer="pynndescent")
sc.tl.umap(adata)
sc.pl.umap(adata, color="batch")
```

Example 49 (python):
```python
adata.layers["imputed"] = model.get_normalized_expression()
```

Example 50 (python):
```python
adata.layers["imputed"] = model.get_normalized_expression()
```

Example 51 (python):
```python
g = cytovi.plot_histogram(
    adata, marker=["CD127", "TBET"], layer_key="scaled", groupby="batch", return_plot=True
)
g.fig.suptitle("Uncorrected expression", fontsize=16)

h = cytovi.plot_histogram(
    adata, marker=["CD127", "TBET"], layer_key="imputed", groupby="batch", return_plot=True
)
h.fig.suptitle("Corrected expression", fontsize=16)
```

Example 52 (python):
```python
g = cytovi.plot_histogram(
    adata, marker=["CD127", "TBET"], layer_key="scaled", groupby="batch", return_plot=True
)
g.fig.suptitle("Uncorrected expression", fontsize=16)

h = cytovi.plot_histogram(
    adata, marker=["CD127", "TBET"], layer_key="imputed", groupby="batch", return_plot=True
)
h.fig.suptitle("Corrected expression", fontsize=16)
```

Example 53 (unknown):
```unknown
Text(0.5, 0.98, 'Corrected expression')
```

Example 54 (unknown):
```unknown
Text(0.5, 0.98, 'Corrected expression')
```

Example 55 (python):
```python
sc.pl.umap(adata, color=adata.var_names, layer="imputed", ncols=5, cmap="mako")
```

Example 56 (python):
```python
sc.pl.umap(adata, color=adata.var_names, layer="imputed", ncols=5, cmap="mako")
```

Example 57 (python):
```python
sc.tl.leiden
```

Example 58 (python):
```python
sc.tl.leiden(adata, resolution=0.4, key_added="leiden_CytoVI", flavor="igraph")
sc.pl.umap(adata, color="leiden_CytoVI")
```

Example 59 (python):
```python
sc.tl.leiden(adata, resolution=0.4, key_added="leiden_CytoVI", flavor="igraph")
sc.pl.umap(adata, color="leiden_CytoVI")
```

Example 60 (python):
```python
sc.pl.matrixplot(
    adata,
    var_names=adata.var_names,
    groupby="leiden_CytoVI",
    layer="imputed",
    dendrogram=True,
    standard_scale="var",
    cmap="mako",
)
```

Example 61 (python):
```python
sc.pl.matrixplot(
    adata,
    var_names=adata.var_names,
    groupby="leiden_CytoVI",
    layer="imputed",
    dendrogram=True,
    standard_scale="var",
    cmap="mako",
)
```

Example 62 (python):
```python
WARNING: dendrogram data not found (using key=dendrogram_leiden_CytoVI). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.
```

Example 63 (python):
```python
WARNING: dendrogram data not found (using key=dendrogram_leiden_CytoVI). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.
```

Example 64 (python):
```python
cell_annotation_dict = {
    "0": "B cells",
    "1": "Naive CD4 T cells",
    "2": "Memory CD4 T cells",
    "3": "Dendritic cells",
    "4": "Classical monocytes",
    "5": "Non-classical monocytes",
    "6": "Natural killer cells",
    "7": "Memory CD8 T cells",
    "8": "Naive CD8 T cells",
    "9": "Regulatory T cells",
    "10": "Plasmacytoid dendritic cells",
}

adata.obs["cell_type"] = adata.obs["leiden_CytoVI"].map(cell_annotation_dict)
sc.pl.umap(adata, color="cell_type")
```

Example 65 (python):
```python
cell_annotation_dict = {
    "0": "B cells",
    "1": "Naive CD4 T cells",
    "2": "Memory CD4 T cells",
    "3": "Dendritic cells",
    "4": "Classical monocytes",
    "5": "Non-classical monocytes",
    "6": "Natural killer cells",
    "7": "Memory CD8 T cells",
    "8": "Naive CD8 T cells",
    "9": "Regulatory T cells",
    "10": "Plasmacytoid dendritic cells",
}

adata.obs["cell_type"] = adata.obs["leiden_CytoVI"].map(cell_annotation_dict)
sc.pl.umap(adata, color="cell_type")
```

Example 66 (python):
```python
markers_to_plot = [
    "CD3",
    "CD4",
    "CD8",
    "FOXP3",
    "CD56",
    "CD45RA",
    "CD14",
    "CD16",
    "CD19",
    "CD123",
    "CD1C",
]
sc.pl.matrixplot(
    adata,
    var_names=markers_to_plot,
    groupby="cell_type",
    layer="imputed",
    dendrogram=True,
    standard_scale="var",
    cmap="mako",
)
```

Example 67 (python):
```python
markers_to_plot = [
    "CD3",
    "CD4",
    "CD8",
    "FOXP3",
    "CD56",
    "CD45RA",
    "CD14",
    "CD16",
    "CD19",
    "CD123",
    "CD1C",
]
sc.pl.matrixplot(
    adata,
    var_names=markers_to_plot,
    groupby="cell_type",
    layer="imputed",
    dendrogram=True,
    standard_scale="var",
    cmap="mako",
)
```

Example 68 (python):
```python
WARNING: dendrogram data not found (using key=dendrogram_cell_type). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.
```

Example 69 (python):
```python
WARNING: dendrogram data not found (using key=dendrogram_cell_type). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.
```

Example 70 (python):
```python
cluster_counts = adata.obs["cell_type"].value_counts(normalize=True) * 100
cluster_counts = cluster_counts.sort_values(ascending=True)
cluster_counts
```

Example 71 (python):
```python
cluster_counts = adata.obs["cell_type"].value_counts(normalize=True) * 100
cluster_counts = cluster_counts.sort_values(ascending=True)
cluster_counts
```

Example 72 (unknown):
```unknown
cell_type
Regulatory T cells          1.480
Dendritic cells             2.080
Classical monocytes         2.560
Natural killer cells        7.640
B cells                     9.035
Memory CD8 T cells         10.630
Naive CD8 T cells          11.890
Non-classical monocytes    13.620
Naive CD4 T cells          20.410
Memory CD4 T cells         20.655
Name: proportion, dtype: float64
```

Example 73 (unknown):
```unknown
cell_type
Regulatory T cells          1.480
Dendritic cells             2.080
Classical monocytes         2.560
Natural killer cells        7.640
B cells                     9.035
Memory CD8 T cells         10.630
Naive CD8 T cells          11.890
Non-classical monocytes    13.620
Naive CD4 T cells          20.410
Memory CD4 T cells         20.655
Name: proportion, dtype: float64
```

Example 74 (python):
```python
celltype_colors = dict(
    zip(adata.obs["cell_type"].cat.categories, adata.uns["cell_type_colors"], strict=False)
)

colors = [celltype_colors[ct] for ct in cluster_counts.index]

cluster_counts.plot(kind="barh", color=colors, figsize=(6, 5))
plt.xlabel("Relative Abundance (%)")
plt.title("Cell Type Composition")
plt.tight_layout()
plt.show()
```

Example 75 (python):
```python
celltype_colors = dict(
    zip(adata.obs["cell_type"].cat.categories, adata.uns["cell_type_colors"], strict=False)
)

colors = [celltype_colors[ct] for ct in cluster_counts.index]

cluster_counts.plot(kind="barh", color=colors, figsize=(6, 5))
plt.xlabel("Relative Abundance (%)")
plt.title("Cell Type Composition")
plt.tight_layout()
plt.show()
```

Example 76 (unknown):
```unknown
cytovi.write_fcs()
```

Example 77 (python):
```python
adata.write(f"{data_dir}/Nunez_et_al_PBMCs_annotated.h5ad")
```

Example 78 (python):
```python
adata.write(f"{data_dir}/Nunez_et_al_PBMCs_annotated.h5ad")
```

---

## Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/cytometry/CytoVI_advanced_tutorial.html

**Contents:**
- Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI
- Contents
- Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI#
- Loading the data#
- Training a CytoVI model#
- Visualize the joint latent space#
- Impute non-overlapping protein markers#
- Label transfer#
- Differential expression#
- Label-free differential abundance#

In this tutorial, we demonstrate advanced functionality of CytoVI, a deep generative model for protein expression measurements from technologies such as flow cytometry, mass cytometry, or CITE-seq. Building on the quick start tutorial, we now explore how CytoVI can be used to integrate multiple cytometry panels, impute missing markers, transfer annotations between datasets, and uncover biological differences through differential expression and abundance analysis.

If you are new to CytoVI or unfamiliar with data loading, preprocessing, or training the model, we recommend starting with the quick start tutorial where these fundamental steps are introduced in detail. In this tutorial, we will work with preprocessed and partially annotated data to focus on the advanced use cases of the model.

Specifically, we analyze conventional flow cytometry data of tumor-infiltrating T cells obtained from patients with B-cell non-Hodgkin lymphoma (BNHL). These samples were profiled using two distinct antibody panels, which share a subset of common markers. Using CytoVI, we will integrate both panels into a shared representation space, infer missing marker expression, and perform downstream biological analysis to gain insights into T cell heterogeneity across patients.

Plan for this tutorial:

Load and inspect preprocessed data

Train a CytoVI model that integrates both antibody panels

Visualize the joint latent space and evaluate panel integration

Impute non-overlapping protein markers and assess imputation quality

Automatically annotate immune cell types via label transfer

Quantify differential protein expression across clusters

Detect disease-associated T cell states using label-free differential abundance analysis

In this tutorial, we will work with a curated, lightweight subset of flow cytometry data from the BNHL study by Roider et al. 2024 (Nature Cell Biology, https://doi.org/10.1038/s41556-024-01358-2). The dataset includes flow cytometry measurements of T cells from 33 donors across two distinct antibody panels, each profiling 12 protein markers along with morphological features such as forward and side scatter (FSC and SSC). Samples were acquired across four independent experimental batches. For ease of use, the data have been preprocessed to correct for fluorescent spillover, restricted to live single-cell events, and transformed using a hyperbolic arcsin transformation, scaled and subsampled to ~5000 cells per panel. We will access the dataset as preprocessed .h5ad files. For demonstration purposes data from one of the panels comes with cell type annotations.

As the data has been preprocessed already, we can directly merge the two panels into one anndata object using cytovi.merge_batches(). This will automatically register a nan_layer that will handle the modeling of missing markers under the hood.

Inspection of the histograms for each marker demonstrates that some proteins, such as CD4, CD3, CD45RA, CD69, were detected in both antibody panels, while four markers were unique to batch one (e.g. CD25, CXCR5) and four additional markers were unique to batch two (e.g. CD244 and TIM-3).

Additionally, we see that CD69 demonstrates a batch effect in one of the four batches.

In the next step, we will train a CytoVI model to control for technical variation between the batches. As our dataset consists of multiple patients of different B cell lymphoma diagnoses, we will additionally specify a sample_key, which will be used for downstream application such as performing differential expression across patients or for the identification of disease-associated T cell states. If using CytoVI’s cytovi.merge_batches function to combine both panels, CytoVI will automatically register a nan_layer and handle imputation of missing proteins. In this case only the shared backbone markers are encoded into the latent representation, while the decoder network reconstructs the full protein panel.

Next, we get the latent representation of our cells while controlling for batch and panel variation and visualize the joint latent space using UMAP.

We can see that this latent representation effectively controlled for batch and panel variation and yielded a cell representation that still maintains the variability between the different disease entities.

Next, we obtain the batch corrected protein expression from the CytoVI model that automatically imputes non-overlapping protein markers. Here, we will sample ten times from the posterior distribution and generate the imputed protein expression ten times in order to assess the imputation uncertainty. We take the mean over these ten samples as our estimate for the imputed protein expression.

Inspection of the marker histograms now shows the complete imputed protein expression for all proteins present in the combined set of the two antibody panels. Additionally, we can now query markers that were unique for each of the panels, and display for example the expression of the costimulatory protein CD244 versus the IL-2 high affinity chain CD25.

Next, we compute the coefficient of variation across the ten imputed expression estimates as a measure of uncertainty of the posterior samples and visualize the uncertainty across the cell and feature axes to judge imputation performance.

This analysis demonstrated that the model was less certain when imputing Ki67 expression (even though it was measured in both of the panels) compared to CD25 or CD244 that were only measured in one of the panels.

Visualizing the aggregated imputation uncertainty per cell provides an estimate of how reliably missing markers can be imputed. In this example, the uncertainty plot reveals that the model is especially uncertain for cells in regions of CytoVI’s latent space where batch representation is imbalanced. This underscores the importance of imputing markers only when integrating biologically comparable studies. We can also query and visualize the imputation uncertainty of individual markers to judge how much we can trust the imputation results in downstream analyses.

In our example, cells from one antibody panel were already annotated, whereas data from the second panel lacked annotations. We will demonstrate how the integrated CytoVI latent space can be used to transfer labels—such as cell type annotations—from the annotated panel to the unannotated dataset.

Since both antibody panels were applied to the same patients we expect a similar proportion of cell types across both panels and can use this as a quick sanity check.

We can then visualize the expression profile of the transferred cell type labels across the combined marker space of both antibody panels.

We can now directly query the generative model to find differentially expressed proteins for each of the transferred cell type labels in relation to all other cells.

234 rows × 16 columns

These results demonstrate that CD45RA is enriched in Naive T helper cells versus all other cells, while PD-1 is decreased, which is in line with our understanding of these marker proteins.

Next, we will use CytoVI’s label-free differential abundance analysis to automatically detect positions in latent space that are associated with a covariate of interest. In this case we will apply the model.differential_abundance method to identify T cell states that are associated with the different lymphoma entities (one versus all). This will for each cell and each lymphoma entity yield a differential abundance (DA) score that estimates how strongly the cell is associated with the respective lymphoma entity compared to all other entities. We can then visualize the DA scores on the latent space to identify regions characteristic for disease.

9966 rows × 5 columns

In a next step we want to use these DA scores to determine differentially abundant clusters that are associated with disease. For this we will concatenate the DA scores for each tumor entity to the CytoVI latent space and perform Kmeans clustering.

Next, we will compute the relative frequency of the DA clusters per patient and test for differential abundance compared to the control group using a Mann-Whitney U test. We will do this for the cluster that showed highest DA scores for follicular lymphoma (FL) patients. Note: in this case it is cluster 0 but it can change depending on the runtime environment of the notebook.

This analysis demonstrates that we indeed retrieved T cell states that were differentially abundant for the lymphoma entity. In a last step we compute the confusion matrix with the predicted cell type labels in order to assign these cells to a canonical T cell lineage.

This analysis demonstrates that the differentially abundant T cell cluster we identified using our label-free DA analysis appear to be mainly comprised of T follicular helper cells - a subpopulation of T helper cells that stimulate B cell responses and has been associated with Follicular Lymphoma in the original study by Roider et al.

Quick start tutorial for CytoVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
# Install from GitHub for now
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (python):
```python
# Install from GitHub for now
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (python):
```python
import os
import random
import tempfile

import matplotlib.pyplot as plt  # type: ignore
import numpy as np  # type: ignore
import pandas as pd  # type: ignore
import scanpy as sc  # type: ignore
import scvi
import seaborn as sns  # type: ignore
import torch  # type: ignore
from rich import print  # type: ignore
from scipy.stats import mannwhitneyu
from scvi.external import cytovi  # type: ignore
from sklearn.cluster import KMeans  # type: ignore

os.environ["SCIPY_ARRAY_API"] = "1"

sc.set_figure_params(figsize=(4, 4))

scvi.settings.seed = 0
random.seed(42)
np.random.seed(42)
torch.manual_seed(42)
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (python):
```python
import os
import random
import tempfile

import matplotlib.pyplot as plt  # type: ignore
import numpy as np  # type: ignore
import pandas as pd  # type: ignore
import scanpy as sc  # type: ignore
import scvi
import seaborn as sns  # type: ignore
import torch  # type: ignore
from rich import print  # type: ignore
from scipy.stats import mannwhitneyu
from scvi.external import cytovi  # type: ignore
from sklearn.cluster import KMeans  # type: ignore

os.environ["SCIPY_ARRAY_API"] = "1"

sc.set_figure_params(figsize=(4, 4))

scvi.settings.seed = 0
random.seed(42)
np.random.seed(42)
torch.manual_seed(42)
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 6 (python):
```python
temp_dir_obj = tempfile.TemporaryDirectory()

adata_p1_path = os.path.join(temp_dir_obj.name, "Roider_et_al_BNHL_panel1.h5ad")
adata_p1 = sc.read(adata_p1_path, backup_url="https://figshare.com/ndownloader/files/56891468")

adata_p2_path = os.path.join(temp_dir_obj.name, "Roider_et_al_BNHL_panel2.h5ad")
adata_p2 = sc.read(adata_p2_path, backup_url="https://figshare.com/ndownloader/files/56891471")
```

Example 7 (python):
```python
temp_dir_obj = tempfile.TemporaryDirectory()

adata_p1_path = os.path.join(temp_dir_obj.name, "Roider_et_al_BNHL_panel1.h5ad")
adata_p1 = sc.read(adata_p1_path, backup_url="https://figshare.com/ndownloader/files/56891468")

adata_p2_path = os.path.join(temp_dir_obj.name, "Roider_et_al_BNHL_panel2.h5ad")
adata_p2 = sc.read(adata_p2_path, backup_url="https://figshare.com/ndownloader/files/56891471")
```

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4983 × 14
    obs: 'sample_id', 'PatientID', 'batch', 'panel', 'Entity', 'cell_type'
    layers: '_nan_mask', 'raw', 'scaled', 'transformed'
```

Example 9 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4983 × 14
    obs: 'sample_id', 'PatientID', 'batch', 'panel', 'Entity', 'cell_type'
    layers: '_nan_mask', 'raw', 'scaled', 'transformed'
```

Example 10 (unknown):
```unknown
cytovi.merge_batches()
```

Example 11 (python):
```python
adata = cytovi.merge_batches([adata_p1, adata_p2], batch_key="panel_batch")
adata
```

Example 12 (python):
```python
adata = cytovi.merge_batches([adata_p1, adata_p2], batch_key="panel_batch")
adata
```

Example 13 (unknown):
```unknown
AnnData object with n_obs × n_vars = 9966 × 18
    obs: 'sample_id', 'PatientID', 'batch', 'panel', 'Entity', 'cell_type', 'panel_batch'
    var: '_batch_0', '_batch_1'
    layers: '_nan_mask', 'raw', 'scaled', 'transformed'
```

Example 14 (unknown):
```unknown
AnnData object with n_obs × n_vars = 9966 × 18
    obs: 'sample_id', 'PatientID', 'batch', 'panel', 'Entity', 'cell_type', 'panel_batch'
    var: '_batch_0', '_batch_1'
    layers: '_nan_mask', 'raw', 'scaled', 'transformed'
```

Example 15 (python):
```python
cytovi.plot_histogram(adata, layer_key="scaled", groupby="panel")
```

Example 16 (python):
```python
cytovi.plot_histogram(adata, layer_key="scaled", groupby="panel")
```

Example 17 (python):
```python
cytovi.plot_biaxial(adata, marker_x="CD69", marker_y="CD4", layer_key="scaled", color="batch")
```

Example 18 (python):
```python
cytovi.plot_biaxial(adata, marker_x="CD69", marker_y="CD4", layer_key="scaled", color="batch")
```

Example 19 (unknown):
```unknown
cytovi.merge_batches
```

Example 20 (python):
```python
cytovi.CYTOVI.setup_anndata(adata, layer="scaled", batch_key="batch", sample_key="PatientID")
model = cytovi.CYTOVI(adata)
model.train(n_epochs_kl_warmup=50)
```

Example 21 (python):
```python
cytovi.CYTOVI.setup_anndata(adata, layer="scaled", batch_key="batch", sample_key="PatientID")
model = cytovi.CYTOVI(adata)
model.train(n_epochs_kl_warmup=50)
```

Example 22 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 30 records. Best score: -14.932. Signaling Trainer to stop.
```

Example 23 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 30 records. Best score: -14.932. Signaling Trainer to stop.
```

Example 24 (unknown):
```unknown
CytoVI Model with the following params: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, 
protein_likelihood: normal, latent_distribution: normal, 
MoG prior: True, n_labels 1, n_proteins: 18, 
Impute missing markers: True, 
Backbone markers: CD3, CD4, CD45RA, CD69, CD8, FSC-A, FoxP3, Ki67, PD1, SSC-A
Training status: Trained
```

Example 25 (python):
```python
plt.plot(model.history["elbo_train"], label="Train")
plt.plot(model.history["elbo_validation"], label="Validation")
plt.xlabel("Epochs")
plt.ylabel("ELBO")
plt.legend()
plt.title("Training vs Validation ELBO")
plt.show()
```

Example 26 (python):
```python
plt.plot(model.history["elbo_train"], label="Train")
plt.plot(model.history["elbo_validation"], label="Validation")
plt.xlabel("Epochs")
plt.ylabel("ELBO")
plt.legend()
plt.title("Training vs Validation ELBO")
plt.show()
```

Example 27 (python):
```python
adata.obsm["X_CytoVI"] = model.get_latent_representation()
sc.pp.neighbors(adata, use_rep="X_CytoVI", transformer="pynndescent")
sc.tl.umap(adata, min_dist=0.4)
sc.pl.umap(adata, color=["batch", "panel", "Entity"])
```

Example 28 (python):
```python
adata.obsm["X_CytoVI"] = model.get_latent_representation()
sc.pp.neighbors(adata, use_rep="X_CytoVI", transformer="pynndescent")
sc.tl.umap(adata, min_dist=0.4)
sc.pl.umap(adata, color=["batch", "panel", "Entity"])
```

Example 29 (python):
```python
imp_expr = model.get_normalized_expression(n_samples=10, return_mean=False)
adata.layers["imputed"] = imp_expr.mean(axis=0).copy()
```

Example 30 (python):
```python
imp_expr = model.get_normalized_expression(n_samples=10, return_mean=False)
adata.layers["imputed"] = imp_expr.mean(axis=0).copy()
```

Example 31 (python):
```python
cytovi.plot_histogram(adata, layer_key="imputed", groupby="panel")
```

Example 32 (python):
```python
cytovi.plot_histogram(adata, layer_key="imputed", groupby="panel")
```

Example 33 (python):
```python
cytovi.plot_biaxial(adata, marker_x="CD25", marker_y="CD244", layer_key="imputed", color="panel")
```

Example 34 (python):
```python
cytovi.plot_biaxial(adata, marker_x="CD25", marker_y="CD244", layer_key="imputed", color="panel")
```

Example 35 (python):
```python
adata.layers["imputed_cv"] = 100 * imp_expr.std(axis=0).copy() / imp_expr.mean(axis=0).copy()

adata.var["var_imp_uncertainty"] = adata.layers["imputed_cv"].mean(axis=0).copy()
adata.obs["obs_imp_uncertainty"] = adata.layers["imputed_cv"].mean(axis=1).copy()
```

Example 36 (python):
```python
adata.layers["imputed_cv"] = 100 * imp_expr.std(axis=0).copy() / imp_expr.mean(axis=0).copy()

adata.var["var_imp_uncertainty"] = adata.layers["imputed_cv"].mean(axis=0).copy()
adata.obs["obs_imp_uncertainty"] = adata.layers["imputed_cv"].mean(axis=1).copy()
```

Example 37 (python):
```python
uncertainty = adata.var["var_imp_uncertainty"].sort_values()

plt.figure(figsize=(6, 5))
plt.barh(uncertainty.index, uncertainty.values, color="steelblue")
plt.xlabel("Imputation Uncertainty")
plt.ylabel("Protein")
plt.title("Imputation Uncertainty per Protein")
plt.tight_layout()
plt.show()
```

Example 38 (python):
```python
uncertainty = adata.var["var_imp_uncertainty"].sort_values()

plt.figure(figsize=(6, 5))
plt.barh(uncertainty.index, uncertainty.values, color="steelblue")
plt.xlabel("Imputation Uncertainty")
plt.ylabel("Protein")
plt.title("Imputation Uncertainty per Protein")
plt.tight_layout()
plt.show()
```

Example 39 (python):
```python
sc.pl.umap(adata, color=["obs_imp_uncertainty", "batch"])
```

Example 40 (python):
```python
sc.pl.umap(adata, color=["obs_imp_uncertainty", "batch"])
```

Example 41 (python):
```python
sc.pl.umap(adata, color="Ki67", layer="imputed", title="Imputed Ki67 Expression")
sc.pl.umap(adata, color="Ki67", layer="imputed_cv", title="Uncertainty of Ki67 Imputation")
```

Example 42 (python):
```python
sc.pl.umap(adata, color="Ki67", layer="imputed", title="Imputed Ki67 Expression")
sc.pl.umap(adata, color="Ki67", layer="imputed_cv", title="Uncertainty of Ki67 Imputation")
```

Example 43 (python):
```python
for panel in adata.obs["panel"].drop_duplicates():
    adata_panel = adata[adata.obs["panel"] == panel].copy()
    sc.pl.umap(adata_panel, color="cell_type", title=panel)
```

Example 44 (python):
```python
for panel in adata.obs["panel"].drop_duplicates():
    adata_panel = adata[adata.obs["panel"] == panel].copy()
    sc.pl.umap(adata_panel, color="cell_type", title=panel)
```

Example 45 (python):
```python
adata_ref = adata[adata.obs["panel"] == "panel1"].copy()
adata.obs["cell_type_predicted"] = model.impute_categories_from_reference(
    adata_reference=adata_ref, cat_key="cell_type"
)
```

Example 46 (python):
```python
adata_ref = adata[adata.obs["panel"] == "panel1"].copy()
adata.obs["cell_type_predicted"] = model.impute_categories_from_reference(
    adata_reference=adata_ref, cat_key="cell_type"
)
```

Example 47 (python):
```python
sc.pl.umap(adata, color="cell_type_predicted")
```

Example 48 (python):
```python
sc.pl.umap(adata, color="cell_type_predicted")
```

Example 49 (python):
```python
adata.obs.groupby(["panel", "cell_type_predicted"]).size().unstack().plot(kind="bar", stacked=True)
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.show()
```

Example 50 (python):
```python
adata.obs.groupby(["panel", "cell_type_predicted"]).size().unstack().plot(kind="bar", stacked=True)
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.show()
```

Example 51 (python):
```python
sc.pl.matrixplot(
    adata,
    var_names=adata.var_names,
    groupby="cell_type_predicted",
    layer="imputed",
    dendrogram=True,
    standard_scale="var",
    cmap="mako",
)
```

Example 52 (python):
```python
sc.pl.matrixplot(
    adata,
    var_names=adata.var_names,
    groupby="cell_type_predicted",
    layer="imputed",
    dendrogram=True,
    standard_scale="var",
    cmap="mako",
)
```

Example 53 (python):
```python
WARNING: dendrogram data not found (using key=dendrogram_cell_type_predicted). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.
```

Example 54 (python):
```python
WARNING: dendrogram data not found (using key=dendrogram_cell_type_predicted). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.
```

Example 55 (unknown):
```unknown
de_res = model.differential_expression(groupby="cell_type_predicted", delta=0.1)
```

Example 56 (unknown):
```unknown
de_res = model.differential_expression(groupby="cell_type_predicted", delta=0.1)
```

Example 57 (unknown):
```unknown
model.differential_abundance
```

Example 58 (unknown):
```unknown
da_res = model.differential_abundance(groupby="Entity")
```

Example 59 (unknown):
```unknown
da_res = model.differential_abundance(groupby="Entity")
```

Example 60 (python):
```python
adata.obs = pd.concat(
    [adata.obs, pd.DataFrame(da_res.values, columns=da_res.columns, index=adata.obs.index)], axis=1
)
sc.pl.umap(adata, color=da_res.columns, cmap="icefire", ncols=3, vmin=-3, vmax=3)
```

Example 61 (python):
```python
adata.obs = pd.concat(
    [adata.obs, pd.DataFrame(da_res.values, columns=da_res.columns, index=adata.obs.index)], axis=1
)
sc.pl.umap(adata, color=da_res.columns, cmap="icefire", ncols=3, vmin=-3, vmax=3)
```

Example 62 (python):
```python
da_latent = np.hstack((da_res, adata.obsm["X_CytoVI"]))

kmeans = KMeans(n_clusters=13, random_state=0).fit(da_latent)
adata.obs["da_cluster"] = kmeans.labels_.astype("str")
```

Example 63 (python):
```python
da_latent = np.hstack((da_res, adata.obsm["X_CytoVI"]))

kmeans = KMeans(n_clusters=13, random_state=0).fit(da_latent)
adata.obs["da_cluster"] = kmeans.labels_.astype("str")
```

Example 64 (python):
```python
sc.pl.umap(adata, color="da_cluster", title="Differential Abundance Clusters")
```

Example 65 (python):
```python
sc.pl.umap(adata, color="da_cluster", title="Differential Abundance Clusters")
```

Example 66 (python):
```python
freq_table = adata.obs.groupby(["PatientID", "da_cluster"]).size().unstack(fill_value=0)
freq_table_normalized = freq_table.div(freq_table.sum(axis=1), axis=0) * 100
res = pd.merge(
    freq_table_normalized.reset_index("PatientID"),
    adata.obs[["PatientID", "Entity"]].drop_duplicates(),
    on="PatientID",
)
```

Example 67 (python):
```python
freq_table = adata.obs.groupby(["PatientID", "da_cluster"]).size().unstack(fill_value=0)
freq_table_normalized = freq_table.div(freq_table.sum(axis=1), axis=0) * 100
res = pd.merge(
    freq_table_normalized.reset_index("PatientID"),
    adata.obs[["PatientID", "Entity"]].drop_duplicates(),
    on="PatientID",
)
```

Example 68 (python):
```python
cluster_oi = "0"
control = "rLN"
group_order = ["rLN", "DLBCL", "MCL", "FL", "MZL"]
control_vals = res.loc[res["Entity"] == control, cluster_oi]

plt.figure(figsize=(6, 4))
sns.violinplot(res, x="Entity", y=cluster_oi, hue="Entity", inner="box", order=group_order)
plt.ylim(0, None)
plt.ylabel(f"Frequency of cluster {cluster_oi} (%)")

y_max = res[cluster_oi].max()
for i, entity in enumerate(group_order):
    if entity != control:
        p = mannwhitneyu(control_vals, res.loc[res["Entity"] == entity, cluster_oi]).pvalue
        if p < 0.05:
            plt.text(i, y_max + 2, f"p={p:.3e}", ha="center", fontsize=8)

plt.tight_layout()
plt.show()
```

Example 69 (python):
```python
cluster_oi = "0"
control = "rLN"
group_order = ["rLN", "DLBCL", "MCL", "FL", "MZL"]
control_vals = res.loc[res["Entity"] == control, cluster_oi]

plt.figure(figsize=(6, 4))
sns.violinplot(res, x="Entity", y=cluster_oi, hue="Entity", inner="box", order=group_order)
plt.ylim(0, None)
plt.ylabel(f"Frequency of cluster {cluster_oi} (%)")

y_max = res[cluster_oi].max()
for i, entity in enumerate(group_order):
    if entity != control:
        p = mannwhitneyu(control_vals, res.loc[res["Entity"] == entity, cluster_oi]).pvalue
        if p < 0.05:
            plt.text(i, y_max + 2, f"p={p:.3e}", ha="center", fontsize=8)

plt.tight_layout()
plt.show()
```

Example 70 (python):
```python
conf_mtx = sc.metrics.confusion_matrix(adata.obs["cell_type_predicted"], adata.obs["da_cluster"])
conf_clust_oi = conf_mtx[cluster_oi].sort_values()

plt.figure(figsize=(6, 4))
plt.barh(conf_clust_oi.index, conf_clust_oi.values)
plt.xlabel("Cluster Cverlap")
plt.ylabel("Predicted Cell Type Label")
plt.title(f"Cell Type Correspondence of Cluster {cluster_oi}")
plt.tight_layout()
plt.show()
```

Example 71 (python):
```python
conf_mtx = sc.metrics.confusion_matrix(adata.obs["cell_type_predicted"], adata.obs["da_cluster"])
conf_clust_oi = conf_mtx[cluster_oi].sort_values()

plt.figure(figsize=(6, 4))
plt.barh(conf_clust_oi.index, conf_clust_oi.values)
plt.xlabel("Cluster Cverlap")
plt.ylabel("Predicted Cell Type Label")
plt.title(f"Cell Type Correspondence of Cluster {cluster_oi}")
plt.tight_layout()
plt.show()
```

---
