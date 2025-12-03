# Scarches-Complete - Getting Started

**Pages:** 4

---

## Installation - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/installation.html

**Contents:**
- Installation
- PyPI
- Conda Environment
- Development
- Dependencies

scArches requires Python 3.7 or 3.8. We recommend to use Miniconda.

The easiest way to get scArches is through pip using the following command:

You can also use our environment file. This will create the conda environment ‘scarches’ with the required dependencies:

You can also get the latest development version of scArches from Github using the following steps: First, clone scArches using git:

Then, cd to the scArches folder and run the install command:

On Windows machines you may need to download a C++ compiler if you wish to build from source yourself.

The list of dependencies for scArches can be found in the requirements.txt file in the repository.

If you run into issues, do not hesitate to approach us or raise a GitHub issue.

**Examples:**

Example 1 (unknown):
```unknown
sudo pip install -U scarches
```

Example 2 (unknown):
```unknown
git clone https://github.com/theislab/scarches
cd scarches
conda env create -f envs/scarches_linux.yaml
conda activate scarches
```

Example 3 (unknown):
```unknown
git clone https://github.com/theislab/scarches
```

Example 4 (unknown):
```unknown
cd scarches
python3 setup.py install
```

---

## scArches (PyTorch) - single-cell architecture surgery - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/about.html

**Contents:**
- scArches (PyTorch) - single-cell architecture surgery
- What can you do with scArches?
- What are the different models?
- Where to start?
- Reference

scArches is a package to integrate newly produced single-cell datasets into integrated reference atlases. Our method can facilitate large collaborative projects with decentralized training and integration of multiple datasets by different groups. scArches is compatible with scanpy. and hosts efficient implementations of all conditional generative models for single-cell data.

expiMap has been added to scArches code base. It allows interpretable representation learning from scRNA-seq data and also reference mapping. Try it in the tutorial section.

Construct single or multi-modal (CITE-seq) reference atlases and share the trained model and the data (if possible).

Download a pre-trained model for your atlas of interest, update it with new datasets and share with your collaborators.

Project and integrate query datasets on the top of a reference and use latent representation for downstream tasks, e.g.:diff testing, clustering, classification

scArches is itself an algorithm to map to project query on the top of reference datasets and applies to different models. Here we provide a short explanation and hints on when to use which model. Our models are:

scVI (Lopez et al., 2018): Requires access to raw counts values for data integration and assumes count distribution on the data (NB, ZINB, Poisson).

trVAE (Lotfollahi et al.,2020): It supports both normalized log-transformed or count data as input and applies additional MMD loss to have better merging in the latent space.

scANVI (Xu et al., 2019): It needs cell type labels for reference data. Your query data can be either unlabeled or labeled. In the case of unlabeled query data, you can use this method also to classify your query cells using reference labels.

scGen (Lotfollahi et al., 2019): This method requires cell-type labels for both reference building and Mapping. The reference mapping for this method solely relies on the integrated reference and requires no fine-tuning.

expiMap (Lotfollahi*, Rybakov* et al., 2023): This method takes prior knowledge from gene sets databases or users allowing to analyze your query data in the context of known gene programs.

totalVI (Gayoso al., 2019): This model can be used to build multi-modal CITE-seq reference atalses.

treeArches (Michielsen*, Lotfollahi* et al., 2022): This model builds a hierarchical tree for cell-types in the reference atlas and when mapping the query data can annotate and also identify novel cell-states and populations present in the query data.

SageNet (Heidari et al., 2022): This model allows constrcution of a spatial atlas by mapping query dissociated single cells/spots (e.g., from scRNAseq or visium datasets) into a common coordinate framework using one or more spatially resolved reference datasets.

mvTCR (Drost et al., 2022): Using this model you will be able to integrate T-cell receptor (TCR, treated as a sequence) and scRNA-seq dataset across multiple donors into a joint representation capturing information from both modalities.

scPoli (De Donno et al., 2022): This model allows data integration of scRNA-seq dataset, prototype-based label transfer and reference mapping. scPoli learns both sample embeddings and integrated cell embeddings, thus providing the user with a multi-scale view of the data, especially useful in the case of many samples to integrate.

To get a sense of how the model works please go through this tutorial. To find out how to construct and share or use pre-trained models example sections.

If scArches is useful in your research, please consider citing the paper.

---

## API - scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/api/index.html

**Contents:**
- API

The API reference contains detailed descriptions of the different end-user classes, functions, methods, etc.

This API reference only contains end-user documentation. If you are looking to hack away at scArches’ internals, you will find more detailed comments in the source code.

After reading the data (sca.data.read), you can you can instantiate one of the implemented models from sca.models module (currently we support trVAE, scVI, scANVI, and TotalVI) and train it on your dataset.

**Examples:**

Example 1 (python):
```python
import scarches as sca
```

Example 2 (unknown):
```unknown
sca.data.read
```

Example 3 (unknown):
```unknown
label_encoder()
```

Example 4 (unknown):
```unknown
remove_sparsity()
```

Example 5 (unknown):
```unknown
trVAEDataset
```

Example 6 (unknown):
```unknown
plot_abs_bfs()
```

Example 7 (unknown):
```unknown
sankey_diagram()
```

Example 8 (unknown):
```unknown
add_annotations()
```

Example 9 (unknown):
```unknown
weighted_knn_trainer()
```

Example 10 (unknown):
```unknown
weighted_knn_transfer()
```

Example 11 (unknown):
```unknown
download_model()
```

Example 12 (unknown):
```unknown
upload_model()
```

---

## scArches documentation

**URL:** http://127.0.0.1:9180/en/latest/index.html

**Contents:**
- What is scArches?

scArches allows your single-cell query data to be analyzed by integrating it into a reference atlas. To map your data, you need an integrated atlas using one of the reference-building methods for different applications that are supported by scArches which are, including:

Annotating a single-cell dataset using a reference atlas: You can check following models/tutorials using scPoli (De Donno et al., 2022) or scANVI (Xu et al., 2019 ).

Identify novel cell states present in your data by mapping to an atlas: If you want to detect cell-states affected by disease or novel subpopulations see treeArches (Michielsen*, Lotfollahi* et al., 2022) and also similar use case by mapping to Human Lung cell atlas.

Multimodal single-cell atlases: You can check the tutorial for Multigrate (Litinetskaya*, Lotfollahi* et al., 2022) to work with CITE-seq + Multiome (ATAC+ RNA). Additionally, you can check mvTCR (Drost et al., 2022) for joint analysis of T-cell Receptor (TCR) and scRNAseq data. To impute missing surface proteins for your query single-cell RNAseq data using a CITE-seq reference, see totalVI (Gayoso et al., 2019).

Data integration/batch correction: For integration of multiple scRNAseq datasets see scVI (Lopez et al, 2018) or trVAE (Lotfollahi et al, 2020). In case of strong batch effect and access to cell-type labels, consider using scGen (Lotfollahi et al., 2019).

Spatial transcriptomics: To map scRNAseq data to a spatial reference and infer spatial locations check SageNet (Heidari et al., 2022).

Querying gene programs in single-cell atlases: Using gene programs (GPs), you can embed your datasets into known subspaces (e.g., interferon signaling) and see the activity of your query dataset within desired GPs. You can use available GP databases (e.g, GO pathways) or your curated GPs, see expiMap (Lotfollahi*, Rybakov* et al., 2023). One can also learn novel GPs as shown here.

Links to the papers can be found here.

---
