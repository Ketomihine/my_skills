# Scvitools-Complete - Api Data

**Pages:** 2

---

## scvi.data.synthetic_iid — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.synthetic_iid.html

**Contents:**
- scvi.data.synthetic_iid
- Contents
- scvi.data.synthetic_iid#

Synthetic multimodal dataset.

RNA and accessibility data are generated from a zero-inflated negative binomial, while protein data is generated from a negative binomial distribution. This dataset is just for testing purposes and not meant for modeling or research. Each value is independently and identically distributed.

batch_size (int (default: 200)) – The number of cells per batch such that the total number of cells in the data is batch_size * n_batches.

n_genes (int (default: 100)) – The number of genes to generate.

n_proteins (int (default: 100)) – The number of proteins to generate.

n_regions (int (default: 100)) – The number of accessibility regions to generate.

n_batches (int (default: 2)) – The number of batches to generate.

n_labels (int (default: 3)) – The number of cell type labels, distributed uniformly across batches.

sparse – Whether to store ZINB generated data as a scipy.sparse.csr_matrix.

dropout_ratio (float (default: 0.7)) – The expected percentage of zeros artificially added into the data for RNA and accessibility data.

sparse_format (str | None (default: None)) – Whether to store RNA, accessibility, and protein data as sparse arrays. One of the following: None: Store as a dense numpy.ndarray. ”csr_matrix”: Store as a scipy.sparse.csr_matrix. ”csc_matrix”: Store as a scipy.sparse.csc_matrix.

Whether to store RNA, accessibility, and protein data as sparse arrays. One of the following:

None: Store as a dense numpy.ndarray.

”csr_matrix”: Store as a scipy.sparse.csr_matrix.

”csc_matrix”: Store as a scipy.sparse.csc_matrix.

generate_coordinates (bool (default: False)) – Whether to generate spatial coordinates for the cells.

return_mudata (bool (default: False)) – Returns a MuData if True, else AnnData.

AnnData (if return_mudata=False) with the following fields: .obs[“batch”]: Categorical batch labels in the format batch_{i}. .obs[“labels”]: Categorical cell type labels in the format label_{i}. .obsm[“protein_expression”]: Protein expression matrix. .uns[“protein_names”]: Array of protein names. .obsm[“accessibility”]: Accessibility expression matrix. .obsm[“coordinates”]: Spatial coordinates for the cells if generate_coordinates is True. MuData (if return_mudata=True) with the following fields: .obs[“batch”]: Categorical batch labels in the format batch_{i}. .obs[“labels”]: Categorical cell type labels in the format label_{i}. .mod[“rna”]: RNA expression data. .mod[“protein_expression”]: Protein expression data. .mod[“accessibility”]: Accessibility expression data. .obsm[“coordinates”]: Spatial coordinates for the cells if generate_coordinates is True.

AnnData (if return_mudata=False) with the following fields:

.obs[“batch”]: Categorical batch labels in the format batch_{i}.

.obs[“labels”]: Categorical cell type labels in the format label_{i}.

.obsm[“protein_expression”]: Protein expression matrix.

.uns[“protein_names”]: Array of protein names.

.obsm[“accessibility”]: Accessibility expression matrix.

.obsm[“coordinates”]: Spatial coordinates for the cells if generate_coordinates is True.

MuData (if return_mudata=True) with the following fields:

.obs[“batch”]: Categorical batch labels in the format batch_{i}.

.obs[“labels”]: Categorical cell type labels in the format label_{i}.

.mod[“rna”]: RNA expression data.

.mod[“protein_expression”]: Protein expression data.

.mod[“accessibility”]: Accessibility expression data.

.obsm[“coordinates”]: Spatial coordinates for the cells if generate_coordinates is True.

scvi.data.breast_cancer_dataset

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
synthetic_iid()
```

Example 2 (unknown):
```unknown
scipy.sparse.csr_matrix
```

Example 3 (unknown):
```unknown
numpy.ndarray
```

Example 4 (unknown):
```unknown
scipy.sparse.csr_matrix
```

Example 5 (unknown):
```unknown
scipy.sparse.csc_matrix
```

Example 6 (unknown):
```unknown
generate_coordinates
```

Example 7 (unknown):
```unknown
generate_coordinates
```

Example 8 (python):
```python
>>> import scvi
>>> adata = scvi.data.synthetic_iid()
```

Example 9 (unknown):
```unknown
synthetic_iid()
```

---

## Datasets — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/datasets.html

**Contents:**
- Datasets
- Contents
- Datasets#
- Built in data#

Import scvi-tools as:

Here we host some published datasets that are useful for benchmarking and testing models.

Loads a file from cellxgene portal.

data.pbmc_seurat_v4_cite_seq

Dataset of PBMCs measured with CITE-seq (161764 cells).

data.spleen_lymph_cite_seq

Immune cells from the murine spleen and lymph nodes [Gayoso et al., 2021].

data.heart_cell_atlas_subsampled

Combined single cell and single nuclei RNA-Seq data of 485K cardiac cells with annotations.

data.pbmcs_10x_cite_seq

Filtered PBMCs from 10x Genomics profiled with RNA and protein.

data.purified_pbmc_dataset

Purified PBMC dataset.

Loads a file from 10x website.

data.brainlarge_dataset

Loads brain-large dataset.

Loads cortex dataset.

Loads osmFISH data of mouse cortex cells from the Linarsson lab.

Synthetic multimodal dataset.

data.breast_cancer_dataset

Loads breast cancer dataset.

data.mouse_ob_dataset

Loads mouse ob dataset.

Loads retina dataset.

data.prefrontalcortex_starmap

Loads a starMAP dataset of mouse pre-frontal cortex (Wang et al., 2018).

data.frontalcortex_dropseq

Load the cells from the mouse frontal cortex (Saunders et al., 2018).

scvi.external.decipher.utils.Trajectory

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
import scvi
```

Example 2 (unknown):
```unknown
data.cellxgene
```

Example 3 (unknown):
```unknown
data.pbmc_seurat_v4_cite_seq
```

Example 4 (unknown):
```unknown
data.spleen_lymph_cite_seq
```

Example 5 (unknown):
```unknown
data.heart_cell_atlas_subsampled
```

Example 6 (unknown):
```unknown
data.pbmcs_10x_cite_seq
```

Example 7 (unknown):
```unknown
data.purified_pbmc_dataset
```

Example 8 (unknown):
```unknown
data.dataset_10x
```

Example 9 (unknown):
```unknown
data.brainlarge_dataset
```

Example 10 (unknown):
```unknown
data.pbmc_dataset
```

Example 11 (unknown):
```unknown
data.cortex
```

Example 12 (unknown):
```unknown
data.smfish
```

Example 13 (unknown):
```unknown
data.synthetic_iid
```

Example 14 (unknown):
```unknown
data.breast_cancer_dataset
```

Example 15 (unknown):
```unknown
data.mouse_ob_dataset
```

Example 16 (unknown):
```unknown
data.retina
```

Example 17 (unknown):
```unknown
data.prefrontalcortex_starmap
```

Example 18 (unknown):
```unknown
data.frontalcortex_dropseq
```

---
