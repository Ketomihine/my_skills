# Scvitools-Docs-Truly-Complete - Reference Meta

**Pages:** 6

---

## Frequently asked questions — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/faq.html

**Contents:**
- Frequently asked questions
- Contents
- Frequently asked questions#
- What is the difference between batch_key and categorical_covariate_keys?#
- My model errors out during training due to NaNs - how can I fix this?#

This section contains answers to frequently asked questions. Don’t see what you’re looking for here? Feel free to check out our Discourse or chat with us directly on Zulip.

While both batch_key and categorical_covariate_keys are meant to be used for categorical covariates whose effects we want to regress out, they have support for different features. batch_key generally supports more features and should be used before categorical_covariate_keys if possible. In particular, batch_key supports the following compared to categorical_covariate_keys:

Used to specify the main technical effect in the data, such as the sequencing lab, lane, sequencing type, or dataset of origin, for example.

Support for per-category dispersion parameters by specifying dispersion="gene-batch" for models such as SCVI.

Support for flexible embedding modeling by specifying batch_representation="embedding".

Support for counterfactual decoding by specifying the transform_batch argument in methods such as get_normalized_expression.

For models where use_observed_lib_size=False can be set, the model will treat the library size as a learned parameter, where the variational prior is set to a normal distribution with mean and variance computed per-batch.

On the other hand, categorical_covariate_keys supports the following features compared to batch_key:

Definition of multiple covariates at once (e.g., categorical_covariate_keys=["assay_type", "donor"]).

They also share some features:

One-hot encoded by default

Only passed into the decoder by default, and have the same behavior when specifying encode_covariates and deeply_inject_covariates.

Meant to capture technical nuisance effects.

There is no straightforward solution since these are usually caused by numerical instabilities, but here are several factors to consider:

Data quality: Ensure that the data is appropriately preprocessed (e.g. removing cells/spots with low counts).

Data distribution: Ensure that, if the model expects raw counts (e.g. scVI), the data is not normalized or transformed in any way. This often means passing in the correct layer argument to the setup_anndata method.

Training parameters: You may need to adjust parameters such as the learning rate or batch size to stabilize training, or use gradient clipping to prevent exploding gradients.

Model activations: Some models contain exponential activations due to reproducibility reasons, which may be sometimes numrically unstable. Consider using another activation such as the softplus for more stability.

Adversarial training: For models with adversarial training (e.g. totalVI), consider turning off the component to see if the issue is resolved.

Using SaveCheckpoint Callback: Starting v1.3.0, we added the on_exception option to the callback, that in case of model error exception during training, will save the best model up to this point. The user will be able to load it back and continue the analysis. Obviously, failing for the first few epochs probably means basic issues with model.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
categorical_covariate_keys
```

Example 2 (unknown):
```unknown
categorical_covariate_keys
```

Example 3 (unknown):
```unknown
categorical_covariate_keys
```

Example 4 (unknown):
```unknown
categorical_covariate_keys
```

Example 5 (unknown):
```unknown
categorical_covariate_keys
```

Example 6 (unknown):
```unknown
dispersion="gene-batch"
```

Example 7 (unknown):
```unknown
batch_representation="embedding"
```

Example 8 (unknown):
```unknown
transform_batch
```

Example 9 (unknown):
```unknown
get_normalized_expression
```

Example 10 (unknown):
```unknown
use_observed_lib_size=False
```

Example 11 (unknown):
```unknown
categorical_covariate_keys
```

Example 12 (unknown):
```unknown
categorical_covariate_keys=["assay_type", "donor"]
```

Example 13 (unknown):
```unknown
encode_covariates
```

Example 14 (unknown):
```unknown
deeply_inject_covariates
```

Example 15 (unknown):
```unknown
setup_anndata
```

Example 16 (unknown):
```unknown
categorical_covariate_keys
```

---

## User — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/user.html

**Contents:**
- User
- Contents
- User#
- Model#
- External models#
- Data loading#
- Basic preprocessing#
- Model hyperparameter tuning#
- Model hub#
- Model criticism#
- Utilities#
- Configuration#

Import scvi-tools as:

Automatic identification of zero-inflated genes [Clivio et al., 2019].

Conditional version of single-cell Variational Inference.

Multi-resolution deconvolution of Spatial Transcriptomics data (DestVI) [Lopez et al., 2022].

Linearly-decoded VAE [Svensson et al., 2020].

Peak Variational Inference for chromatin accessilibity analysis [Ashuach et al., 2022].

Single-cell annotation using variational inference [Xu et al., 2021].

single-cell Variational Inference [Lopez et al., 2018].

total Variational Inference [Gayoso et al., 2021].

Integration of multi-modal and single-modality data [Ashuach et al., 2023].

Amortized Latent Dirichlet Allocation [Blei et al., 2003].

single-cell Variational Inference [Lopez et al., 2018], but with JAX.

Reimplementation of CellAssign for reference-based annotation [Zhang et al., 2019].

Variational inference for cytometry (CytoVI).

Joint VAE for imputing missing genes in spatial data [Lopez et al., 2019].

external.RNAStereoscope

Reimplementation of Stereoscope [Andersson et al., 2020].

external.SpatialStereoscope

Reimplementation of Stereoscope [Andersson et al., 2020].

Doublet detection in scRNA-seq [Bernstein et al., 2020].

Ambient RNA removal in scRNA-seq data [Sheng et al., 2022].

Reimplementation of Tangram [Biancalani et al., 2021].

Reimplementation of scBasset [Yuan and Kelley, 2022].

external.ContrastiveVI

contrastive variational inference [Weinberger et al., 2023].

Peak Variational Inference using a Poisson distribution [Martens et al., 2023].

Velocity Variational Inference [Gayoso et al., 2023].

Multi-resolution Variational Inference (MrVI).

Multi-resolution Variational Inference (MrVI) [Boyeau et al., 2024].

Multi-resolution Variational Inference (MrVI) [Boyeau et al., 2024].

Model class for methylVI [Weinberger and Lee, 2023]

Methylation annotation using variational inference [Weinberger et al., 2023].

Decipher model for single-cell data analysis [Nazaret et al., 2024].

total Variational Inference [Gayoso et al., 2021].

ResolVI addresses noise and bias in single-cell resolved spatial transcriptomics data.

Integration with cVAE & optional VampPrior and latent cycle-consistency.

scVIVA: variational auto-encoder with niche decoders for ST:cite:p:Levy25.

scvi-tools relies entirely on the AnnData format. For convenience, we have included data loaders from the AnnData API. Scanpy also has utilities to load data that are outputted by 10x’s Cell Ranger software.

Read .h5ad-formatted hdf5 file.

Read .loom-formatted hdf5 file.

Read .txt, .tab, .data (text) file.

Read scATAC-seq data outputted by 10x Genomics software.

data.read_10x_multiome

Read Multiome (scRNA + scATAC) data outputted by 10x Genomics software.

For general single-cell preprocessing, we defer to our friends at Scanpy, and specifically their preprocessing module (scanpy.pp).

All scvi-tools models require raw UMI count data. The count data can be safely stored in an AnnData layer as one of the first steps of a Scanpy single-cell workflow:

Here we maintain a few package specific utilities for feature selection, etc.

data.poisson_gene_selection

Rank and select genes based on the enrichment of zero counts.

data.organize_cite_seq_10x

Organize anndata object loaded from 10x for scvi models.

data.organize_multiome_anndatas

Concatenate multiome and single-modality input anndata objects.

data.add_dna_sequence

Add DNA sequence to AnnData object.

data.reads_to_fragments

Convert scATAC-seq read counts to appoximate fragment counts.

scvi-tools supports automatic model hyperparameter tuning using Ray Tune.

autotune.run_autotune

Run a hyperparameter sweep.

autotune.AutotuneExperiment

Track hyperparameter tuning experiments.

We have a hub for pre-trained scvi-tools models that is hosted on huggingface. Using the functionality that scvi-tools provides, users can download pre-trained scvi-tools models (and datasets) from this platform, and model generators can upload their own pre-trained scvi-tools models to this platform.

Encapsulates the required metadata for scvi-tools hub models.

hub.HubModelCardHelper

A helper for creating a ModelCard for scvi-tools hub models.

Wrapper for BaseModelClass backed by HuggingFace Hub.

criticism.PosteriorPredictiveCheck

Posterior predictive checks for comparing scRNA-seq generative models.

Here we maintain miscellaneous general methods.

model.utils.get_minified_adata_scrna

Returns a minified AnnData.

An instance of the ScviConfig is available as scvi.settings and allows configuring scvi-tools.

Config manager for scvi-tools.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
import scvi
```

Example 2 (python):
```python
import scvi
```

Example 3 (unknown):
```unknown
model.AUTOZI
```

Example 4 (unknown):
```unknown
model.CondSCVI
```

Example 5 (unknown):
```unknown
model.DestVI
```

Example 6 (unknown):
```unknown
model.LinearSCVI
```

Example 7 (unknown):
```unknown
model.PEAKVI
```

Example 8 (unknown):
```unknown
model.SCANVI
```

Example 9 (unknown):
```unknown
model.TOTALVI
```

Example 10 (unknown):
```unknown
model.MULTIVI
```

Example 11 (unknown):
```unknown
model.AmortizedLDA
```

Example 12 (unknown):
```unknown
model.JaxSCVI
```

Example 13 (unknown):
```unknown
external.CellAssign
```

Example 14 (unknown):
```unknown
external.CYTOVI
```

Example 15 (unknown):
```unknown
external.GIMVI
```

Example 16 (unknown):
```unknown
external.RNAStereoscope
```

Example 17 (unknown):
```unknown
external.SpatialStereoscope
```

Example 18 (unknown):
```unknown
external.SOLO
```

Example 19 (unknown):
```unknown
external.SCAR
```

Example 20 (unknown):
```unknown
external.Tangram
```

Example 21 (unknown):
```unknown
external.SCBASSET
```

Example 22 (unknown):
```unknown
external.ContrastiveVI
```

Example 23 (unknown):
```unknown
external.POISSONVI
```

Example 24 (unknown):
```unknown
external.VELOVI
```

Example 25 (unknown):
```unknown
external.MRVI
```

Example 26 (unknown):
```unknown
external.TorchMRVI
```

Example 27 (unknown):
```unknown
external.JaxMRVI
```

Example 28 (unknown):
```unknown
external.METHYLVI
```

Example 29 (unknown):
```unknown
external.METHYLANVI
```

Example 30 (unknown):
```unknown
external.Decipher
```

Example 31 (unknown):
```unknown
external.TOTALANVI
```

Example 32 (unknown):
```unknown
external.RESOLVI
```

Example 33 (unknown):
```unknown
external.SysVI
```

Example 34 (unknown):
```unknown
external.SCVIVA
```

Example 35 (unknown):
```unknown
data.read_h5ad
```

Example 36 (unknown):
```unknown
data.read_csv
```

Example 37 (unknown):
```unknown
data.read_loom
```

Example 38 (unknown):
```unknown
data.read_text
```

Example 39 (unknown):
```unknown
data.read_10x_atac
```

Example 40 (unknown):
```unknown
data.read_10x_multiome
```

Example 41 (python):
```python
adata.layers["counts"] = adata.X.copy()
```

Example 42 (python):
```python
adata.layers["counts"] = adata.X.copy()
```

Example 43 (unknown):
```unknown
data.poisson_gene_selection
```

Example 44 (unknown):
```unknown
data.organize_cite_seq_10x
```

Example 45 (unknown):
```unknown
data.organize_multiome_anndatas
```

Example 46 (unknown):
```unknown
data.add_dna_sequence
```

Example 47 (unknown):
```unknown
data.reads_to_fragments
```

Example 48 (unknown):
```unknown
autotune.run_autotune
```

Example 49 (unknown):
```unknown
autotune.AutotuneExperiment
```

Example 50 (python):
```python
hub.HubMetadata
```

Example 51 (unknown):
```unknown
hub.HubModelCardHelper
```

Example 52 (unknown):
```unknown
hub.HubModel
```

Example 53 (unknown):
```unknown
BaseModelClass
```

Example 54 (unknown):
```unknown
criticism.PosteriorPredictiveCheck
```

Example 55 (python):
```python
model.utils.get_minified_adata_scrna
```

Example 56 (unknown):
```unknown
scvi.settings
```

Example 57 (unknown):
```unknown
_settings.ScviConfig
```

---

## Search - scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/search.html

**Contents:**
- Search

Please activate JavaScript to enable the search functionality.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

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

Example 2 (python):
```python
import scvi
```

Example 3 (unknown):
```unknown
data.cellxgene
```

Example 4 (unknown):
```unknown
data.pbmc_seurat_v4_cite_seq
```

Example 5 (unknown):
```unknown
data.spleen_lymph_cite_seq
```

Example 6 (unknown):
```unknown
data.heart_cell_atlas_subsampled
```

Example 7 (unknown):
```unknown
data.pbmcs_10x_cite_seq
```

Example 8 (unknown):
```unknown
data.purified_pbmc_dataset
```

Example 9 (unknown):
```unknown
data.dataset_10x
```

Example 10 (unknown):
```unknown
data.brainlarge_dataset
```

Example 11 (unknown):
```unknown
data.pbmc_dataset
```

Example 12 (unknown):
```unknown
data.cortex
```

Example 13 (unknown):
```unknown
data.smfish
```

Example 14 (unknown):
```unknown
data.synthetic_iid
```

Example 15 (unknown):
```unknown
data.breast_cancer_dataset
```

Example 16 (unknown):
```unknown
data.mouse_ob_dataset
```

Example 17 (unknown):
```unknown
data.retina
```

Example 18 (unknown):
```unknown
data.prefrontalcortex_starmap
```

Example 19 (unknown):
```unknown
data.frontalcortex_dropseq
```

---

## References — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/references.html

**Contents:**
- References
- References#

Alma Andersson, Joseph Bergenstråhle, Michaela Asp, Ludvig Bergenstråhle, Aleksandra Jurek, José Fernández Navarro, and Joakim Lundeberg. Single-cell and spatial transcriptomics enables probabilistic inference of cell type topography. Communications Biology, October 2020. doi:10.1038/s42003-020-01247-y.

Tal Ashuach, Mariano I. Gabitto, Rohan V. Koodli, Giuseppe-Antonio Saldi, Michael I. Jordan, and Nir Yosef. Multivi: deep generative model for the integration of multimodal data. Nature Methods, June 2023. doi:10.1038/s41592-023-01909-9.

Tal Ashuach, Daniel A. Reidenbach, Adam Gayoso, and Nir Yosef. Peakvi: a deep generative model for single-cell chromatin accessibility analysis. Cell Reports Methods, 2(3):100182, 2022. doi:10.1016/j.crmeth.2022.100182.

Nicholas J. Bernstein, Nicole L. Fong, Irene Lam, Margaret A. Roy, David G. Hendrickson, and David R. Kelley. Solo: doublet identification in single-cell RNA-seq via semi-supervised deep learning. Cell Systems, 11(1):95–101.e5, July 2020. doi:10.1016/j.cels.2020.05.010.

Tommaso Biancalani, Gabriele Scalia, Lorenzo Buffoni, Raghav Avasthi, Ziqing Lu, Aman Sanger, Nerim Tokcan, Charles R. Vanderburg, Åsa Segerstolpe, Meng Zhang, Inbal Avraham-Davidi, Sanja Vickovic, Mor Nitzan, Sai Ma, Ayshwarya Subramanian, Michal Lipinski, Jason Buenrostro, Nik Bear Brown, Duccio Fanelli, Xiaowei Zhuang, Evan Z. Macosko, and Aviv Regev. Deep learning and alignment of spatially resolved single-cell transcriptomes with tangram. Nature Methods, 18(11):1352–1362, 2021.

David M. Blei, Andrew Y. Ng, and Michael I. Jordan. Latent dirichlet allocation. Journal of Machine Learning Research, 3:993–1022, March 2003.

Pierre Boyeau, Justin Hong, Adam Gayoso, Martin Kim, Jose L. McFaline-Figueroa, Michael I. Jordan, Elham Azizi, Can Ergen, and Nir Yosef. Deep generative modeling of sample-level heterogeneity in single-cell genomics. bioRxiv, May 2024. doi:10.1101/2022.10.04.510898.

Pierre Boyeau, Romain Lopez, Jeffrey Regier, Adam Gayoso, Michael I. Jordan, and Nir Yosef. Deep generative models for detecting differential expression in single cells. Machine Learning in Computational Biology, October 2019. doi:10.1101/794289.

Oscar Clivio, Romain Lopez, Jeffrey Regier, Adam Gayoso, Michael I. Jordan, and Nir Yosef. Detecting zero-inflated genes in single-cell transcriptomics data. Machine Learning in Computational Biology, October 2019. doi:10.1101/794875.

Can Ergen and Nir Yosef. Resolvi - addressing noise and bias in spatial transcriptomics. biorxiv, January 2025. doi:10.1101/2025.01.20.634005.

Adam Gayoso, Zoë Steier, Romain Lopez, Jeffrey Regier, Kristopher L. Nazor, Aaron Streets, and Nir Yosef. Joint probabilistic modeling of single-cell multi-omic data with totalVI. Nature Methods, 18(3):272–282, February 2021. doi:10.1038/s41592-020-01050-x.

Adam Gayoso, Philipp Weiler, Mohammad Lotfollahi, Dominik Klein, Justin Hong, Aaron Streets, Fabian J. Theis, and Nir Yosef. Deep generative modeling of transcriptional dynamics for rna velocity analysis in single cells. Nature Methods, 21:50–59, September 2023. doi:10.1038/s41592-023-01994-w.

Karin Hrovatin, Amir Ali Moinfar, Luke Zappia, Alejandro Tejada Lapuerta, Ben Lengerich, Manolis Kellis, and Fabian J. Theis. Integrating single-cell rna-seq datasets with substantial batch effects. bioRxiv, November 2023. doi:10.1101/2023.11.03.565463.

Florian Ingelfinger, Nathan Levy, Can Ergen, Artemy Bakulin, Alexander Becker, Pierre Boyeau, Martin Kim, Diana Ditz, Jan Dirks, Jonas Maaskola, Tobias Wertheimer, Robert Zeiser, Corinne C. Widmer, Ido Amit, and Nir Yosef. Cytovi: deep generative modeling of antibody-based single cell technologies. biorxiv, September 2025. doi:10.1101/2025.09.07.674699.

Edward L. Ionides. Truncated importance sampling. Journal of Computational and Graphical Statistics, 17(2):295–311, 2008.

Nathan Levy, Florian Ingelfinger, Artemii Bakulin, Giacomo Cinnirella, Pierre Boyeau, Boaz Nadler, Can Ergen, and Nir Yosef. Scviva: a probabilistic framework for representation of cells and their environments in spatial transcriptomics. biorxiv, June 2025. doi:10.1101/2025.06.01.657182.

Romain Lopez, Baoguo Li, Hadas Keren-Shaul, Pierre Boyeau, Merav Kedmi, David Pilzer, Adam Jelinski, Ido Yofe, Eyal David, Allon Wagner, Yoseph Addadi, Ofra Golani, Franca Ronchese, Michael I. Jordan, Ido Amit, and Nir Yosef. Destvi identifies continuums of cell types in spatial transcriptomics data. Nature Biotechnology, April 2022. doi:10.1038/s41587-022-01272-8.

Romain Lopez, Achille Nazaret, Maxime Langevin, Jules Samaran, Jeffrey Regier, Michael I. Jordan, and Nir Yosef. A joint model of unpaired data from scrna-seq and spatial transcriptomics for imputing missing gene expression measurements. ICML Workshop on Computational Biology, 2019. doi:10.48550/ARXIV.1905.02269.

Romain Lopez, Jeffrey Regier, Michael B. Cole, Michael I. Jordan, and Nir Yosef. Deep generative modeling for single-cell transcriptomics. Nature Methods, 15(12):1053–1058, November 2018. doi:10.1038/s41592-018-0229-2.

Mohammad Lotfollahi, Mohsen Naghipourfar, Malte D. Luecken, Matin Khajavi, Maren Büttner, Marco Wagenstetter, Žiga Avsec, Adam Gayoso, Nir Yosef, Marta Interlandi, Sergei Rybakov, Alexander V. Misharin, and Fabian J. Theis. Mapping single-cell data to reference atlases by transfer learning. Nature Biotechnology, 40(1):121–130, August 2021. doi:10.1038/s41587-021-01001-7.

Aaron T. L. Lun, Samantha Riesenfeld, Tallulah Andrews, The Phuong Dao, Tomas Gomes, and John C. Marioni. Emptydrops: distinguishing cells from empty droplets in droplet-based single-cell RNA sequencing data. Genome Biology, March 2019. doi:10.1186/s13059-019-1662-y.

Laura D. Martens, David S. Fischer, Vicente A. Yépez, Fabian J. Theis, and Julien Gagneur. Modeling fragment counts improves single-cell ATAC-seq analysis. Nature Methods, December 2023. doi:10.1038/s41592-023-02112-6.

Achille Nazaret, Joy Linyue Fan, Vincent-Philippe Lavallée, Cassandra Burdziak, Andrew E Cornish, Vaidotas Kiseliovas, Robert L Bowman, Ignas Masilionis, Jaeyoung Chun, Shira E Eisman, and others. Joint representation and visualization of derailed cell states with decipher. bioRxiv, pages 2023–11, 2024. doi:10.1101/2023.11.11.566719.

Caibin Sheng, Rui Lopes, Gang Li, Sven Schuierer, Annick Waldt, Rachel Cuttat, Slavica Dimitrieva, Audrey Kauffmann, Eric Durand, Giorgio G. Galli, Guglielmo Roma, and Antoine de Weck. Probabilistic machine learning ensures accurate ambient denoising in droplet-based single-cell omics. bioRxiv, January 2022. doi:10.1101/2022.01.14.476312.

Valentine Svensson, Adam Gayoso, Nir Yosef, and Lior Pachter. Interpretable factor models of single-cell RNA-seq via variational autoencoders. Bioinformatics, 36(11):3418–3421, March 2020. doi:10.1093/bioinformatics/btaa169.

Ethan Weinberger and Su-In Lee. A deep generative model of single-cell methylomic data. In NeurIPS 2023 Generative AI and Biology (GenBio) Workshop. 2023. URL: https://openreview.net/forum?id=Mg2DM0F3AY.

Ethan Weinberger, Chris Lin, and Su-In Lee. Isolating salient variations of interest in single-cell data with contrastivevi. Nature Methods, 20(9):1336–1345, August 2023. doi:10.1038/s41592-023-01955-3.

Chenling Xu, Romain Lopez, Edouard Mehlman, Jeffrey Regier, Michael I. Jordan, and Nir Yosef. Probabilistic harmonization and annotation of single-cell transcriptomics data with deep generative models. Molecular Systems Biology, January 2021. doi:10.15252/msb.20209620.

Han Yuan and David R. Kelley. Scbasset: sequence-based modeling of single-cell atac-seq using convolutional neural networks. Nature Methods, 19(9):1088–1096, 2022.

Allen W. Zhang, Ciara O'Flanagan, Elizabeth A. Chavez, Jamie L. P. Lim, Nicholas Ceglia, Andrew McPherson, Matt Wiens, Pascale Walters, Tim Chan, Brittany Hewitson, Daniel Lai, Anja Mottok, Clementine Sarkozy, Lauren Chong, Tomohiro Aoki, Xuehai Wang, Andrew P Weng, Jessica N. McAlpine, Samuel Aparicio, Christian Steidl, Kieran R. Campbell, and Sohrab P. Shah. Probabilistic cell-type assignment of single-cell RNA-seq for tumor microenvironment profiling. Nature Methods, 16(10):1007–1015, September 2019. doi:10.1038/s41592-019-0529-1.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Release notes — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/changelog.html

**Contents:**
- Release notes
- Contents
- Release notes#
- Version 1.4#
  - 1.4.1 (2025-XX-XX)#
    - Added#
    - Fixed#
    - Changed#
    - Removed#
  - 1.4.0 (2025-09-14)#
    - Added#
    - Fixed#
    - Changed#
    - Removed#
- Version 1.3#
  - 1.3.3 (2025-07-23)#
    - Added#
    - Fixed#
    - Changed#
    - Removed#
  - 1.3.2 (2025-06-22)#
    - Added#
    - Fixed#
    - Changed#
    - Removed#
  - 1.3.1 (2025-05-15)#
    - Added#
    - Fixed#
    - Changed#
    - Removed#
  - 1.3.0 (2025-02-28)#
    - Added#
    - Fixed#
    - Changed#
    - Removed#
- Version 1.2#
  - 1.2.2 (2024-12-31)#
    - Added#
    - Fixed#
    - Changed#
    - Removed#
  - 1.2.1 (2024-12-04)#
    - Added#
    - Fixed#
    - Changed#
    - Removed#
  - 1.2.0 (2024-09-26)#
    - Added#
    - Changed#
    - Fixed#
    - Removed#
- Version 1.1#
  - 1.1.6 (2024-08-19)#
    - Fixed#
  - 1.1.5 (2024-06-30)#
  - 1.1.4 (2024-06-30)#
    - Added#
  - 1.1.3 (2024-06-26)#
    - Fixed#
  - 1.1.2 (2024-03-01)#
    - Changed#
  - 1.1.1 (2024-02-19)#
    - Fixed#
  - 1.1.0 (2024-02-13)#
    - Added#
    - Fixed#
    - Changed#
    - Removed#
- Version 1.0#
  - 1.0.4 (2023-10-13)#
  - Added#
  - 1.0.3 (2023-08-13)#
    - Changed#
    - Fixed#
  - 1.0.2 (2023-07-05)#
    - Fixed#
  - 1.0.1 (2023-07-04)#
    - Added#
    - Changed#
  - 1.0.0 (2023-06-02)#
    - Added#
    - Fixed#
    - Changed#
    - Removed#
- Version 0.20#
  - 0.20.3 (2023-03-21)#
    - Fixed#
    - Changed#
  - 0.20.2 (2023-03-10)#
    - Fixed#
    - Changed#
  - 0.20.1 (2023-02-21)#
    - Fixed#
  - New in 0.20.0 (2023-02-01)#
    - Major changes#
    - Minor changes#
    - Breaking changes#
    - Bug Fixes#
    - Contributors#
- Version 0.19#
  - New in 0.19.0 (2022-10-31)#
    - Major Changes#
    - Minor changes#
    - Breaking changes#
    - Bug Fixes#
    - Contributors#
- Version 0.18#
  - New in 0.18.0 (2022-10-12)#
    - Major Changes#
    - Minor changes#
    - Breaking changes#
    - Bug Fixes#
    - Contributors#
- Version 0.17#
  - New in 0.17.4 (2021-09-20)#
    - Changes#
    - Bug Fixes#
    - Contributors#
  - New in 0.17.3 (2022-08-26)#
    - Changes#
    - Contributors#
  - New in 0.17.2 (2022-08-26)#
    - Changes#
    - Bug Fixes#
    - Breaking Changes#
    - Contributors#
  - New in 0.17.1 (2022-07-14)#
    - Contributors#
  - New in 0.17.0 (2022-07-14)#
    - Major Changes#
    - Minor changes#
    - Breaking changes#
    - Bug Fixes#
    - Contributors#
- Version 0.16#
  - New in 0.16.4 (2022-06-14)#
    - Changes#
    - Breaking changes#
    - Bug Fixes#
    - Contributors#
  - New in 0.16.3 (2022-06-04)#
    - Changes#
    - Breaking changes#
    - Bug Fixes#
    - Contributors#
  - New in 0.16.2 (2022-05-10)#
    - Changes#
    - Breaking changes#
    - Bug Fixes#
    - Contributors#
  - New in 0.16.1 (2022-04-22)#
    - Changes#
    - Breaking changes#
    - Bug Fixes#
    - Contributors#
  - New in 0.16.0 (2022-04-12)#
    - Changes#
    - Breaking changes#
    - Bug Fixes#
    - Contributors#
- Version 0.15#
  - New in 0.15.5 (2022-04-06)#
    - Changes#
    - Bug fixes#
    - Contributors#
  - New in 0.15.4 (2022-03-28)#
    - Changes#
    - Bug fixes#
    - Contributors#
  - New in 0.15.3 (2022-03-24)#
    - Changes#
    - Bug fixes#
    - Contributors#
  - New in 0.15.2 (2022-03-15)#
    - Changes#
    - Bug fixes#
    - Contributors#
  - New in 0.15.1 (2022-03-11)#
    - Changes#
    - Bug fixes#
    - Contributors#
  - New in 0.15.0 (2022-02-28)#
    - Changes#
    - Breaking changes#
    - Contributors#
- Version 0.14#
  - New in 0.14.6 (2021-02-05)#
    - Changes#
    - Contributors#
  - New in 0.14.5 (2021-11-22)#
    - Changes#
    - Contributors#
  - New in 0.14.4 (2021-11-16)#
    - Changes#
    - Contributors#
  - New in 0.14.3 (2021-10-19)#
    - Changes#
    - Contributors#
  - New in 0.14.2 (2021-10-18)#
    - Changes#
    - Contributors#
  - New in 0.14.1 (2021-10-11)#
    - Changes#
    - Contributors#
  - New in 0.14.0 (2021-10-07)#
    - Changes#
    - Breaking changes#
    - Contributors#
- Version 0.13#
  - New in 0.13.0 (2021-08-23)#
    - Changes#
    - Breaking changes#
    - Contributors#
- Version 0.12#
  - New in 0.12.2 (2021-08-11)#
    - Changes#
    - Breaking changes#
    - Contributors#
  - New in 0.12.1 (2021-07-29)#
    - Changes#
    - Breaking changes#
    - Contributors#
  - New in 0.12.0 (2021-07-15)#
    - Enchancements#
    - Changes#
    - Bug fixes#
    - Breaking changes#
    - Contributors#
- Version 0.11#
  - New in 0.11.0 (2021-05-23)#
    - Changes#
    - Bug fixes#
    - Breaking changes#
    - Contributors#
- Version 0.10#
  - New in 0.10.1 (2021-05-04)#
    - Changes#
    - Contributors#
  - New in 0.10.0 (2021-04-20)#
    - Changes#
    - Bug fixes#
    - Contributors#
- Version 0.9#
  - New in 0.9.1 (2021-03-20)#
    - Changes#
    - Contributors#
  - New in 0.9.0 (2021-03-03)#
    - Important changes#
      - Breaking change: The train method#
      - Breaking change: GPU handling#
      - Breaking change: SCANVI#
    - New Model Implementations#
    - Enhancements#
    - Contributors#
- Version 0.8#
  - New in 0.8.1 (2020-12-23)#
    - Enhancements#
  - New in 0.8.0 (2020-12-17)#
    - Enhancements#
      - Online updates of SCVI, SCANVI, and TOTALVI with the scArches method #
      - Empirical initialization of protein background parameters with totalVI#
      - Use observed library size option#
    - Important changes#
    - Bug fixes#
- Version 0.7#
  - New in 0.7.1 (2020-10-20)#
  - New in 0.7.0 (2020-10-14)#
- Pre-Version 0.7#
  - scvi History#
    - Contributors#
    - 0.6.7 (2020-8-05)#
    - 0.6.6 (2020-7-08)#
    - 0.6.5 (2020-5-10)#
    - 0.6.4 (2020-4-14)#
    - 0.6.3 (2020-4-01)#
    - 0.6.2 (2020-4-01)#
    - 0.6.1 (2020-3-13)#
    - 0.6.0 (2020-2-28)#
    - 0.5.0 (2019-10-17)#
    - 0.4.1 (2019-08-03)#
    - 0.4.0 (2019-07-25)#
    - 0.3.0 (2019-05-03)#
    - 0.2.4 (2018-12-20)#
    - 0.2.2 (2018-11-08)#
    - 0.2.0 (2018-09-04)#
    - 0.1.6 (2018-08-08)#
    - 0.1.5 (2018-07-24)#
    - 0.1.3 (2018-06-22)#
    - 0.1.2 (2018-06-13)#
    - 0.1.0 (2017-09-05)#

Starting from version 0.20.1, this format is based on Keep a Changelog, and this project adheres to Semantic Versioning. Full commit history is available in the commit logs.

Add support for mudata during ray autotune, #3545.

Add a PyTorch implementation of scvi.external.MRVI, #3304.

Add checkpointing with scvi.autotune.AutotuneExperiment, #3452.

Add Downstream Analysis functions multi GPU support, #3443.

Add scvi.external.CYTOVI for dealing with cytometry data #3456.

Add scArches support for scvi.external.SCVIVA, #3494.

Add a backend parameter and making the class scvi.external.MRVI a wrapper to the Jax or Torch implementations, #3498.

Add lightning checkpointing to trainer fit, #3501.

Add MuData Minification option to MULTIVI #3039.

Add solver parameter for SVD stability in scvi.autotune.AutotuneExperiment, #3524.

Fix in non multiGPU training to have history in memory, and not on disk by default, #3543.

Fix scvi.model.TOTALVI convert_legacy_save function with updated model parameters, #3561.

Fix in library size calculation in scvi.model.TOTALVI, #3452.

Fix scarches surgery in scvi.external.SysVI, #3466.

Fix VAE load size mismatch when using extra covariates with custom datamodule, #3461.

Fix in POISSONVI differential_accessibility, #3473.

Fix missing model history for multiGPU training, and added option to log on step, #3516.

Made the Jax dependency optional in scvi-tools #3426.

Remove the support for Python 3.10, #3441.

Remove the support for setup_anndata in MULTIVI, #3486.

Removed graceful shutdown from Jupyter notebook, #3556.

Add support for using AnnCollection scvi.dataloaders.CollectionAdapter dataloader for scvi.model.SCVI and scvi.model.SCANVI, #3362.

Add a fix to differential_expression(), #3418.

Add scvi.module.base.SupervisedModuleClass to the classifier, #3430.

Temporary pinned Jax version to <0.7.0 to be able to install numpyro.

Removed a bad legacy code in scvi.model.base.ArchesMixin, #3417.

Removed Deprecated scvi.train.SaveBestState from code #3420.

Added posterior predictive samples batch projection. #3369.

Added getting protein probabilities in MULTIVI #3341.

Add scvi.external.SCVIVA for representation of cells and their environments in spatial transcriptomics #3172.

Add support for Python 3.13 #3247.

Fix bug in scvi.external.TOTALANVI scarches. #3355.

Fix bug in scvi.external.MRVI down stream analysis use of external adata. #3324.

Fix bug in perplexity calculation in scvi.model.AmortizedLDA. #3373.

Update Read the docs tutorials with one main preprocessing tutorial #3363.

Removed default arguments from test function parameters due to ruff pre-commit v0.12.0 with PT028 rule #3393.

Add scvi.external.METHYLANVI for modeling methylation labelled data from single-cell bisulfite sequencing (scBS-seq) #3066.

Add supervised module class scvi.module.base.SupervisedModuleClass. #3237.

Add get normalized function model property for any generative model #3238 and changed get_accessibility_estimates to get_normalized_accessibility, where needed.

Add scvi.external.TOTALANVI. #3259 for modeling of single-cell RNA and CITE-seq protein data that integrates semi-supervised cell type annotations to jointly infer both protein expression and cell states

Add Custom Dataloaders registry support, #2932.

Add support for using Census and LaminAI custom dataloaders for scvi.model.SCVI and scvi.model.SCANVI, #2932.

Add Early stopping KL warmup steps. #3262.

Add Minification option to LinearSCVI #3294.

Update Read the docs tutorials index page with interactive filterable options #3276.

Add consideration for missing monitor set during early stopping. #3226.

Fix bug in scvi.external.SysVI get_normalized_expression function. #3255.

Add support for IntegratedGradients for multimodal models. #3264.

Fix bug in resolVI get_normalized expression function. #3308.

Fix bug in resolVI gene-assay dispersion. #3308.

Updated Scvi-Tools AWS hub to Weizmann instead of Berkeley. #3246.

Updated resolVI to use rapids-singlecell. #3308.

Removed Jax version constraint for mrVI training. #3309.

Add scvi.external.Decipher for dimensionality reduction and interpretable representation learning in single-cell RNA sequencing data #3015, #3091.

Add multiGPU support for SCVI, SCANVI, CondSCVI and LinearSCVI, TOTALVI, MULTIVI and PEAKVI. #3125.

Add an exception callback to scvi.train._callbacks.SaveCheckpoint in order to save optimal model during training, in case of failure because of Nan’s in gradients. #3159.

Add get_normalized_expression() for models: PEAKVI, POISSONVI, CondSCVI, AUTOZI, CellAssign and GIMVI. #3121.

Add scvi.external.RESOLVI for bias correction in single-cell resolved spatial transcriptomics #3144.

Add semisupervised training mixin class scvi.model.base.SemisupervisedTrainingMixin. #3164.

Add scib-metrics support for scvi.autotune.AutotuneExperiment and scvi.train._callbacks.ScibCallback for autotune for scib metrics #3168.

Add Support of dask arrays in AnnTorchDataset. #3193.

Add a common use cases section in the docs user guide. #3200.

Add scvi.external.SysVI for cycle consistency loss and VampPrior #3195.

Fixed bug in distributed scvi.dataloaders.ConcatDataLoader #3053.

Fixed bug when loading Pyro-based models and scArches support for Pyro #3138

Fixed disable vmap in scvi.external.MRVI for large sample sizes to avoid out-of-memory errors. Store distance matrices as numpy array in xarray to reduce memory usage #3146.

Fixed scvi.external.MRVI MixtureSameFamily log probability calculation #3189.

Updated the CI workflow with multiGPU tests #3053.

Set mode="change" as default DE method. Compute positive and negative LFC separately by default (test_mode="three"). Corrected computation of pseudocounts and make if default to add a pseudocounts for genes not expressed (pseudocount=None). According to Eq. 10 of Boyeau et al, PNAS 2023 #2826

Add MuData Minification option to TOTALVI #3061.

Add Support for MPS usage in mac #3100.

Add support for torch.compile before train (EXPERIMENTAL) #2931.

Add support for Numpy 2.0 #2842.

Changed scvi-hub ModelCard and add criticism metrics to the card #3078.

MuData support for MULTIVI via the method setup_mudata() #3038.

Fixed batch_size pop to get in scvi.dataloaders.DataSplitter #3128.

Updated the CI workflow with internet, private and optional tests #3082.

Changed loompy stored files to anndata #2842.

Address AnnData >= 0.11 deprecation warning for anndata.experimental by replacing instances to anndata.abc and anndata.io #3085.

Removed the support for loompy and local mde function #2842.

Added adaptive handling for last training minibatch of 1-2 cells in case of datasplitter_kwargs={"drop_last": False} and train_size = None by moving them into validation set, if available. #3036.

Add batch_key and labels_key to scvi.external.SCAR.setup_anndata(). #3045.

Implemented variance of ZINB distribution. #3044.

Support for minified mode while retaining counts to skip the encoder.

New Trainingplan argument update_only_decoder to use stored latent codes and skip training of the encoder.

Refactored code for minified models. #2883.

Add scvi.external.METHYLVI for modeling methylation data from single-cell bisulfite sequencing (scBS-seq) experiments #2834.

Breaking Change: Fix get_outlier_cell_sample_pairs function in scvi.external.MRVI to correctly compute the maxmimum log-density across in-sample cells rather than the aggregated posterior log-density #3007.

Fix references to scvi.external in scvi.external.SCAR.setup_anndata().

Fix gimVI to append mini batches first into CPU during get_imputed and get_latent operations #3058.

Add support for Python 3.12 #2966.

Add support for categorial covariates in scArches in scvi.model.base.ArchesMixin #2936.

Add assertion error in cellAssign for checking duplicates in celltype markers #2951.

Add scvi.external.POISSONVI.get_region_factors() #2940.

scvi.settings.dl_persistent_workers allows using persistent workers in scvi.dataloaders.AnnDataLoader #2924.

Add option for using external indexes in data splitting classes that are under scvi.dataloaders by passing external_indexing=list[train_idx,valid_idx,test_idx] as well as in all models available #2902.

Add warning if creating data splits in scvi.dataloaders that create last batch with less than 3 cells #2916.

Add new experimental functional API for hyperparameter tuning with scvi.autotune.run_autotune() and scvi.autotune.AutotuneExperiment to replace scvi.autotune.ModelTuner, scvi.autotune.TunerManager, and scvi.autotune.TuneAnalysis #2561.

Add experimental class scvi.nn.Embedding implementing methods for extending embeddings #2574.

Add experimental support for representing batches with continuously-valued embeddings by passing in batch_representation="embedding" to scvi.model.SCVI #2576.

Add experimental mixin classes scvi.model.base.EmbeddingMixin and scvi.module.base.EmbeddingModuleMixin #2576.

Add option to generate synthetic spatial coordinates in scvi.data.synthetic_iid() with argument generate_coordinates #2603.

Add experimental support for using custom lightning.pytorch.core.LightningDataModules in scvi.autotune.run_autotune() #2605.

Add scvi.external.VELOVI for RNA velocity estimation using variational inference #2611.

Add unsigned argument to scvi.hub.HubModel.pull_from_s3() to allow for unsigned downloads of models from AWS S3 #2615.

Add support for batch_key in scvi.model.CondSCVI.setup_anndata() #2626.

Add support for scvi.model.base.RNASeqMixin() in scvi.model.CondSCVI #2915.

Add load_best_on_end argument to scvi.train.SaveCheckpoint to load the best model state at the end of training #2672.

Add experimental class scvi.distributions.BetaBinomial implementing the Beta-Binomial distribution with mean-dispersion parameterization for modeling scBS-seq methylation data #2692.

Add support for custom dataloaders in scvi.model.base.VAEMixin methods by specifying the dataloader argument #2748.

Add option to use a normal distribution in the generative model of scvi.model.SCVI by passing in gene_likelihood="normal" #2780.

Add scvi.external.MRVI for modeling sample-level heterogeneity in single-cell RNA-seq data #2756.

Add support for reference mapping with mudata.MuData models to scvi.model.base.ArchesMixin #2578.

Add argument return_mean to scvi.model.base.VAEMixin.get_reconstruction_error() and scvi.model.base.VAEMixin.get_elbo() to allow computation without averaging across cells #2362.

Add support for setting weights="importance" in scvi.model.SCANVI.differential_expression() #2362.

Deprecate scvi.data.cellxgene(), to be removed in v1.3. Please directly use the cellxgene-census instead #2542.

Deprecate scvi.nn.one_hot(), to be removed in v1.3. Please directly use the one_hot function in PyTorch instead #2608.

Deprecate scvi.train.SaveBestState, to be removed in v1.3. Please use scvi.train.SaveCheckpoint instead #2673.

Deprecate save_best argument in scvi.model.PEAKVI.train() and scvi.model.MULTIVI.train(), to be removed in v1.3. Please pass in enable_checkpointing or specify a custom checkpointing procedure with scvi.train.SaveCheckpoint instead #2673.

Move scvi.model.base._utils._load_legacy_saved_files() to scvi.model.base._save_load._load_legacy_saved_files() #2731.

Move scvi.model.base._utils._load_saved_files() to scvi.model.base._save_load._load_saved_files() #2731.

Move scvi.model.base._utils._initialize_model() to scvi.model.base._save_load._initialize_model() #2731.

Move scvi.model.base._utils._validate_var_names() to scvi.model.base._save_load._validate_var_names() #2731.

Move scvi.model.base._utils._prepare_obs() to scvi.model.base._de_core._prepare_obs() #2731.

Move scvi.model.base._utils._de_core() to scvi.model.base._de_core._de_core() #2731.

Move scvi.model.base._utils._fdr_de_prediction() to scvi.model.base._de_core_._fdr_de_prediction() #2731.

scvi.data.synthetic_iid() now generates unique variable names for protein and accessibility data #2739.

The data_module argument in scvi.model.base.UnsupervisedTrainingMixin.train() has been renamed to datamodule for consistency #2749.

Change the default saving method of variable names for mudata.MuData based models (e.g. scvi.model.TOTALVI) to a dictionary of per-mod variable names instead of a concatenated array of all variable names. Users may replicate the previous behavior by passing in legacy_mudata_format=True to scvi.model.base.BaseModelClass.save() #2769.

Changed internal activation function in scvi.nn.DecoderTOTALVI to Softplus to increase numerical stability. This is the new default for new models. Previously trained models will be loaded with exponential activation function #2913.

Fix logging of accuracy for cases with 1 sample per class in scANVI #2938.

Disable adversarial classifier if training with a single batch. Previously this raised a None error #2914.

get_normalized_expression() fixed for Poisson distribution and Negative Binomial with latent_library_size #2915.

Fix scvi.module.VAE.marginal_ll() when n_mc_samples_per_pass=1 #2362.

scvi.module.VAE.marginal_ll() when n_mc_samples_per_pass=1 #2362.

Enable option to drop_last minibatch during training by datasplitter_kwargs={"drop_last": True} #2926.

Fix JAX to be deterministic on CUDA when seed is manually set #2923.

Remove scvi.autotune.ModelTuner, scvi.autotune.TunerManager, and scvi.autotune.TuneAnalysis in favor of new experimental functional API with scvi.autotune.run_autotune() and scvi.autotune.AutotuneExperiment #2561.

Remove feed_labels argument and corresponding code paths in scvi.module.SCANVAE.loss() #2644.

Remove scvi.train._callbacks.MetricsCallback and argument additional_val_metrics in scvi.train.Trainer #2646.

Breaking change: In scvi.autotune._manager we changed the parameter in RunConfig from local_dir to storage_path see issue 2908 #2689.

Add argument return_logits to scvi.external.SOLO.predict() that allows returning logits instead of probabilities when passing in soft=True to replicate the buggy behavior previous to v1.1.3 #2870.

Breaking change: Fix scvi.external.SOLO.predict() to correctly return probabiities instead of logits when passing in soft=True (the default option) #2689.

Breaking change: Fix scvi.dataloaders.SemiSupervisedDataSplitter to properly sample unlabeled observations without replacement #2816.

Address AnnData >= 0.10 deprecation warning for anndata.read() by replacing instances with anndata.read_h5ad() #2531.

Address AnnData >= 0.10 deprecation warning for anndata._core.sparse_dataset.SparseDataset by replacing instances with anndata.abc.CSCDataset and anndata.abc.CSRDataset #2531.

Correctly apply non-default user parameters in scvi.external.POISSONVI #2522.

Add scvi.external.ContrastiveVI for contrastiveVI #2242.

Add scvi.dataloaders.BatchDistributedSampler for distributed training #2102.

Add additional_val_metrics argument to scvi.train.Trainer, allowing to specify additional metrics to compute and log during the validation loop using scvi.train._callbacks.MetricsCallback #2136.

Expose accelerator and device arguments in scvi.hub.HubModel.load_model() pr{2166}.

Add load_sparse_tensor argument in scvi.data.AnnTorchDataset for directly loading SciPy CSR and CSC data structures to their PyTorch counterparts, leading to faster data loading depending on the sparsity of the data #2158.

Add per-group LFC information to scvi.criticism.PosteriorPredictiveCheck.differential_expression(). metrics["diff_exp"] is now a dictionary where summary stores the summary dataframe, and lfc_per_model_per_group stores the per-group LFC #2173.

Expose torch.save() keyword arguments in scvi.model.base.BaseModelClass.save and scvi.external.GIMVI.save #2200.

Add model_kwargs and train_kwargs arguments to scvi.autotune.ModelTuner.fit() #2203.

Add datasplitter_kwargs to model train methods #2204.

Add use_posterior_mean argument to scvi.model.SCANVI.predict() for stochastic prediction of celltype labels #2224.

Add support for Python 3.10+ type annotations in scvi.autotune.ModelTuner #2239.

Add option to log device statistics in scvi.autotune.ModelTuner.fit() with argument monitor_device_stats #2260.

Add option to pass in a random seed to scvi.autotune.ModelTuner.fit() with argument seed #2260.

Automatically log the learning rate when reduce_lr_on_plateau=True in training plans #2280.

Add scvi.external.POISSONVI to model scATAC-seq fragment counts with a Poisson distribution #2249

scvi.train.SemiSupervisedTrainingPlan now logs the classifier calibration error #2299.

Passing enable_checkpointing=True into train methods is now compatible with our model saves. Additional options can be specified by initializing with scvi.train.SaveCheckpoint #2317.

scvi.settings.dl_num_workers is now correctly applied as the default num_workers in scvi.dataloaders.AnnDataLoader #2322.

Passing in indices to scvi.criticism.PosteriorPredictiveCheck allows for running metrics on a subset of the data #2361.

Add seed argument to scvi.model.utils.mde() for reproducibility #2373.

Add scvi.hub.HubModel.save() and scvi.hub.HubMetadata.save() #2382.

Add support for Optax 0.1.8 by renaming instances of optax.additive_weight_decay() to optax.add_weight_decay() #2396.

Add support for hosting scvi.hub.HubModel on AWS S3 via scvi.hub.HubModel.pull_from_s3() and scvi.hub.HubModel.push_to_s3() #2378.

Add clearer error message for scvi.data.poisson_gene_selection() when input data does not contain raw counts #2422.

Add API for using custom dataloaders with scvi.model.SCVI by making adata argument optional on initialization and adding optional argument data_module to scvi.model.base.UnsupervisedTrainingMixin.train() #2467.

Add support for Ray 2.8-2.9 in scvi.autotune.ModelTuner #2478.

Fix bug where n_hidden was not being passed into scvi.nn.Encoder in scvi.model.AmortizedLDA #2229

Fix bug in scvi.module.SCANVAE where classifier probabilities were interpreted as logits. This is backwards compatible as loading older models will use the old code path #2301.

Fix bug in scvi.external.GIMVI where batch_size was not properly used in inference methods #2366.

Fix error message formatting in scvi.data.fields.LayerField.transfer_field() #2368.

Fix ambiguous error raised in scvi.distributions.NegativeBinomial.log_prob() and scvi.distributions.ZeroInflatedNegativeBinomial.log_prob() when scale not passed in and value not in support #2395.

Fix initialization of scvi.distributions.NegativeBinomial and scvi.distributions.ZeroInflatedNegativeBinomial when validate_args=True and optional parameters not passed in #2395.

Fix error when re-initializing scvi.external.GIMVI with the same datasets #2446.

Replace sparse with sparse_format argument in scvi.data.synthetic_iid() for increased flexibility over dataset format #2163.

Revalidate devices when automatically switching from MPS to CPU accelerator in scvi.model._utils.parse_device_args() #2247.

Refactor scvi.data.AnnTorchDataset, now loads continuous data as numpy.float32 and categorical data as numpy.int64 by default #2250.

Support fractional GPU usage in scvi.autotune.ModelTuner pr{2252}.

Tensorboard is now the default logger in scvi.autotune.ModelTuner pr{2260}.

Match momentum and epsilon in scvi.module.JaxVAE to the default values in PyTorch #2309.

Change scvi.train.SemiSupervisedTrainingPlan and scvi.train.ClassifierTrainingPlan accuracy and F1 score computations to use "micro" reduction rather than "macro" #2339.

Internal refactoring of scvi.module.VAE.sample() and scvi.model.base.RNASeqMixin.posterior_predictive_sample() #2377.

Change xarray and sparse from mandatory to optional dependencies #2480.

Use anndata.abc.CSCDataset and anndata.abc.CSRDataset instead of the deprecated anndata._core.sparse_dataset.SparseDataset for type checks #2485.

Make use_observed_lib_size argument adjustable in scvi.module.LDVAE pr{2494}.

Remove deprecated use_gpu argument in favor of PyTorch Lightning arguments accelerator and devices #2114.

Remove deprecated scvi._compat.Literal class #2115.

Remove chex dependency #2482.

Add support for AnnData 0.10.0 #2271.

Disable the default selection of MPS when accelerator="auto" in Lightning #2167.

Change JAX models to use dict instead of flax.core.FrozenDict according to the Flax migration guide google/flax#3191 #2222.

Fix bug in scvi.model.base.PyroSviTrainMixin where training_plan argument is ignored #2162.

Fix missing docstring for unlabeled_category in scvi.model.SCANVI.setup_anndata and reorder arguments #2189.

Fix Pandas 2.0 unpickling error in scvi.model.base.BaseModelClas.convert_legacy_save() by switching to pandas.read_pickle() for the setup dictionary #2212.

Fix link to Scanpy preprocessing in introduction tutorial #2154.

Fix link to Ray Tune search API in autotune tutorial #2154.

Add support for Python 3.11 #1977.

Upper bound Chex dependency to 0.1.8 due to NumPy installation conflicts #2132.

Add scvi.criticism.PosteriorPredictiveCheck for model evaluation #2058.

Add scvi.data.reads_to_fragments() for scATAC data #1946

Add default stacklevel for warnings in scvi.settings #1971.

Add scBasset motif injection procedure #2010.

Add importance sampling based differential expression procedure #1872.

Raise clearer error when initializing scvi.external.SOLO from scvi.model.SCVI with extra categorical or continuous covariates #2027.

Add option to generate mudata.MuData in scvi.data.synthetic_iid() #2028.

Add option for disabling shuffling prior to splitting data in scvi.dataloaders.DataSplitter #2037.

Add scvi.data.AnnDataManager.create_torch_dataset() and expose custom sampler ability #2036.

Log training loss through Lightning’s progress bar #2043.

Filter Jax undetected GPU warnings #2044.

Raise warning if MPS backend is selected for PyTorch, see pytorch/pytorch#77764 #2045.

Add deregister_manager function to scvi.model.base.BaseModelClass, allowing to clear scvi.data.AnnDataManager instances from memory #2060.

Add option to use a linear classifier in scvi.model.SCANVI #2063.

Add lower bound 0.12.1 for Numpyro dependency #2078.

Add new section in scBasset tutorial for motif scoring #2079.

Fix creation of minified adata by copying original uns dict #2000. This issue arises with anndata>=0.9.0.

Fix scvi.model.TOTALVI scvi.model.MULTIVI handling of missing protein values #2009.

Fix bug in scvi.distributions.NegativeBinomialMixture.sample() where theta and mu arguments were switched around #2024.

Fix bug in scvi.dataloaders.SemiSupervisedDataLoader.resample_labels() where the labeled dataloader was not being reinitialized on subsample #2032.

Fix typo in scvi.model.JaxSCVI example snippet #2075.

Use sphinx book theme for documentation #1673.

scvi.model.base.RNASeqMixin.posterior_predictive_sample() now outputs 3-d sparse.GCXS matrices #1902.

Add an option to specify dropout_ratio in scvi.data.synthetic_iid() #1920.

Update to lightning 2.0 #1961

Hyperopt is new default searcher for tuner #1961

scvi.train.AdversarialTrainingPlan no longer encodes data twice during a training step, instead uses same latent for both optimizers #1961, #1980

Switch back to using sphinx autodoc typehints #1970.

Disable default seed, run scvi.settings.seed after import for reproducibility #1976.

Deprecate use_gpu in favor of PyTorch Lightning arguments accelerator and devices, to be removed in v1.1 #1978.

Docs organization #1983.

Validate training data and code URLs for scvi.hub.HubMetadata and scvi.hub.HubModelCardHelper #1985.

Keyword arguments for encoders and decoders can now be passed in from the model level #1986.

Expose local_dir as a public property in scvi.hub.HubModel #1994.

Use anndata.concat() internally inside scvi.external.SOLO.from_scvi_model() #2013.

scvi.train.SemiSupervisedTrainingPlan and scvi.train.ClassifierTrainingPlan now log accuracy, F1 score, and AUROC metrics #2023.

Switch to cellxgene census for backend for cellxgene data function #2030.

Change default max_cells and truncation in scvi.model.base.RNASeqMixin.get_importance_weights() #2064.

Refactor heuristic for default max_epochs as a separate function scvi.model._utils.get_max_epochs_heuristic() #2083.

Remove ability to set up ST data in from_rna_model, which was deprecated. ST data should be set up using setup_anndata #1949.

Remove custom reusable doc decorator which was used for de docs #1970.

Remove drop_last as an integer from AnnDataLoader, add typing and code cleanup #1975.

Remove seqfish and seqfish plus datasets #2017.

Remove support for Python 3.8 (NEP 29) #2021.

Fix totalVI differential expression when integer sequential protein names are automatically used #1951.

Fix peakVI scArches test case #1962.

Allow passing in map_location into from_dir() and from_dir() and set default to "cpu" #1960.

Updated tutorials #1966.

Fix return_dist docstring of scvi.model.base.VAEMixin.get_latent_representation() #1932.

Fix hyperlink to pymde docs #1944

Use ruff for fixing and linting #1921, #1941.

Use sphinx autodoc instead of sphinx-autodoc-typehints #1941.

Remove .flake8 and .prospector files #1923.

Log individual loss terms in scvi.module.MULTIVAE.loss() #1936.

Setting up ST data in from_rna_model is deprecated. ST data should be set up using setup_anndata #1803.

Fixed computation of ELBO during training plan logging when using global kl terms. #1895

Fixed usage of scvi.train.SaveBestState callback, which affected scvi.model.PEAKVI training. If using PEAKVI, please upgrade. #1913

Fixed original seed for jax-based models to work with jax 0.4.4. #1907, #1909

Model hyperparameter tuning is available through ModelTuner (beta) #1785,#1802,#1831.

Pre-trained models can now be uploaded to and downloaded from Hugging Face models using the hub module #1779,#1812,#1828,#1841, #1851,#1862.

AnnData .var and .varm attributes can now be registered through new fields in fields #1830,#1839.

SCBASSET, a reimplementation of the original scBasset model, is available for representation learning of scATAC-seq data (experimental) #1839,#1844, #1867,#1874,#1882.

LowLevelPyroTrainingPlan and PyroModelGuideWarmup added to allow the use of vanilla PyTorch optimization on Pyro models #1845,#1847.

Add scvi.data.cellxgene() function to download cellxgene datasets #1880.

Latent mode support changed so that user data is no longer edited in-place #1756.

Minimum supported PyTorch Lightning version is now 1.9 #1795,#1833,#1863.

Minimum supported Python version is now 3.8 #1819.

Poetry removed in favor of Hatch for builds and publishing #1823.

setup_anndata docstrings fixed, setup_mudata docstrings added #1834,#1837.

add_dna_sequence() adds DNA sequences to AnnData objects using genomepy #1839,#1842.

Update tutorial formatting with pre-commit #1850

Expose accelerators and devices arguments in Trainer #1864.

Development in GitHub Codespaces is now supported #1836.

LossRecorder has been removed in favor of LossOutput #1869.

JaxTrainingPlan now correctly updates global_step through PyTorch Lightning by using a dummy optimizer. #1791.

CUDA compatibility issue fixed in sample() #1813.

Device-backed AnnTorchDataset fixed to work with sparse data #1824.

Fix bug compute_reconstruction_error() causing the first batch to be ignored, see more details in #1854 #1857.

TrainingPlan allows custom PyTorch optimizers #1747.

Improvements to JaxTrainingPlan #1747 #1749.

LossRecorder is deprecated. Please substitute with LossOutput #1749

All training plans require keyword args after the first positional argument #1749

JaxBaseModuleClass absorbed features from the JaxModuleWrapper, rendering the JaxModuleWrapper obsolote, so it was removed. #1751

Add scvi.external.Tangram and scvi.external.tangram.TangramMapper that implement Tangram for mapping scRNA-seq data to spatial data #1743.

Remove confusing warning about kl warmup, log kl weight instead #1773

LossRecorder no longer allows access to dictionaries of values if provided during initialization #1749.

JaxModuleWrapper removed. #1751

Fix n_proteins usage in MULTIVI #1737.

Remove unused param in MULTIVI #1741.

Fix random seed handling for Jax models #1751.

Add latent mode support in SCVI #1672. This allows for loading a model using latent representations only (i.e. without the full counts). Not only does this speed up inference by using the cached latent distribution parameters (thus skipping the encoding step), but this also helps in scenarios where the full counts are not available but cached latent parameters are. We provide utility functions and methods to dynamically convert a model to latent mode.

Added SCAR as an external model for ambient RNA removal #1683.

Faster inference in PyTorch with torch.inference_mode #1695.

Upgrade to Lightning 1.6 #1719.

Update CI workflow to separate static code checking from pytest #1710.

Add Python 3.10 to CI workflow #1711.

Add register_new_fields() #1689.

Use sphinxcontrib-bibtex for references #1731.

get_latent_representation(): more explicit and better docstring #1732.

Replace custom attrdict with ml_collections implementation #1696.

Add weight support to MULTIVI #1697. Old models can’t be loaded anymore.

Fix links for breast cancer and mouse datasets #1709.

fix quick start notebooks not showing #1733.

Support for PyTorch Lightning 1.7 #1622.

Allow flax to use any mutable states used by a model generically with TrainStateWithState #1665, #1700.

Update publication links in README #1667.

Docs now include floating window cross references with hoverxref, external links with linkcode, and grid #1678.

Fix get_likelihood_parameters() failure when gene_likelihood != "zinb" in RNASeqMixin #1618.

Fix exception logic when not using the observed library size in VAE initialization #1660.

Replace instances of super().__init__() with an argument in super(), causing autoreload extension to throw errors #1671.

Change cell2location tutorial causing docs build to fail #1674.

Replace instances of max_epochs as ints for new PyTorch Lightning #1686.

Catch case when torch.backends.mps is not implemented #1692.

Fix Poisson sampling in sample() #1702.

Pin sphinx_gallery to fix tutorial cards on docs #1657

Use latest tutorials in release #1657

Move training argument in JaxVAE constructor to a keyword argument into the call method. This simplifies the JaxModuleWrapper logic and avoids the reinstantiation of JaxVAE during evaluation #1580.

Add a static method on the BaseModelClass to return the AnnDataManger’s full registry #1617.

Clarify docstrings for continuous and categorical covariate keys #1637.

Remove poetry lock, use newer build system #1645.

Fix CellAssign to accept extra categorical covariates #1629.

Fix an issue where max_epochs is never determined heuristically for totalvi, instead it would always default to 400 #1639.

Fix an issue where max_epochs is never determined heuristically for totalvi, instead it would always default to 400 #1639.

Make sure notebooks are up to date for real this time :).

Experimental MuData support for TOTALVI via the method setup_mudata(). For several of the existing AnnDataField classes, there is now a MuData counterpart with an additional mod_key argument used to indicate the modality where the data lives (e.g. LayerField to MuDataLayerField). These modified classes are simply wrapped versions of the original AnnDataField code via the new scvi.data.fields.MuDataWrapper method #1474.

Modification of the generative() method’s outputs to return prior and likelihood properties as Distribution objects. Concerned modules are AmortizedLDAPyroModule, AutoZIVAE, MULTIVAE, PEAKVAE, TOTALVAE, SCANVAE, VAE, and VAEC. This allows facilitating the manipulation of these distributions for model training and inference #1356.

Major changes to Jax support for scvi-tools models to generalize beyond JaxSCVI. Support for Jax remains experimental and is subject to breaking changes:

Consistent module interface for Flax modules (Jax-backed) via JaxModuleWrapper, such that they are compatible with the existing BaseModelClass #1506.

JaxTrainingPlan now leverages Pytorch Lightning to factor out Jax-specific training loop implementation #1506.

Enable basic device management in Jax-backed modules #1585.

Add on_load() callback which is called on load() prior to loading the module state dict #1542.

Refactor metrics code and use MetricCollection to update metrics in bulk #1529.

Add max_kl_weight and min_kl_weight to TrainingPlan #1595.

Add a warning to UnsupervisedTrainingMixin that is raised if max_kl_weight is not reached during training #1595.

Any methods relying on the output of inference and generative from existing scvi-tools models (e.g. SCVI, SCANVI) will need to be modified to accept torch.Distribution objects rather than tensors for each parameter (e.g. px_m, px_v) #1356.

The signature of compute_and_log_metrics() has changed to support the use of MetricCollection. The typical modification required will look like changing self.compute_and_log_metrics(scvi_loss, self.elbo_train) to self.compute_and_log_metrics(scvi_loss, self.train_metrics, "train"). The same is necessary for validation metrics except with self.val_metrics and the mode "validation" #1529.

Fix issue with get_normalized_expression() with multiple samples and additional continuous covariates. This bug originated from generative() failing to match the dimensions of the continuous covariates with the input when n_samples>1 in inference() in multiple module classes #1548.

Add support for padding layers in prepare_query_anndata() which is necessary to run load_query_data() for a model setup with a layer instead of X #1575.

Note: When applying any model using the AdversarialTrainingPlan (e.g. TOTALVI, MULTIVI), you should make sure to use v0.16.4 instead of v0.16.3 or v0.16.2. This release fixes a critical bug in the training plan.

Fix critical issue in AdversarialTrainingPlan where kl_weight was overwritten to 0 at each step (#1566). Users should avoid using v0.16.2 and v0.16.3 which both include this bug.

Removes sphinx max version and removes jinja dependency (#1555).

Upper bounds protobuf due to pytorch lightning incompatibilities (#1556). Note that #1556 has unique changes as PyTorch Lightning >=1.6.4 adds the upper bound in their requirements.

Raise appropriate error when backup_url is not provided and file is missing on load() (#1527).

Pipe loss_kwargs properly in AdversarialTrainingPlan, and fix incorrectly piped kwargs in TOTALVI and MULTIVI (#1532).

Update scArches Pancreas tutorial, DestVI tutorial (#1520).

SemiSupervisedDataLoader and SemiSupervisedDataSplitter no longer take unlabeled_category as an initial argument. Instead, the unlabeled_category is fetched from the labels state registry, assuming that the AnnDataManager object is registered with a LabelsWithUnlabeledObsField (#1515).

Bug fixed in SCANVI where self._labeled_indices was being improperly set (#1515).

Fix issue where load_query_data would not properly add an obs column with the unlabeled category when the labels_key was not present in the query data.

Disable extension of categories for labels in load_query_data (#1519).

Fix an issue with prepare_query_data() to ensure it does nothing when genes are completely matched (#1520).

This release features a refactor of DestVI (#1457):

Bug fix in cell type amortization, which leads to on par performance of cell type amortization V_encoder with free parameter for cell type proportions V.

Bug fix in library size in CondSCVI, that lead to downstream dependency between sum over cell type proportions v_ind and library size library in DestVI.

neg_log_likelihood_prior is not computed anymore on random subset of single cells but cell type specific subclustering using cluster variance var_vprior, cluster mean mean_vprior and cluster mixture proportion mp_vprior for computation. This leads to more stable results and faster computation time. Setting vamp_prior_p in from_rna_model() to the expected resolution is critical in this algorithm.

The new default is to also use dropout dropout during the decoder of CondSCVI and subsequently dropout_decoder in DestVI, we found this to be beneficial after bug fixes listed above.

We changed the weighting of the loss on the variances of beta and the prior of eta.

Due to bug fixes listed above this version of DestVI is not backwards compatible. Despite instability in training in the outdated version, we were able to reproduce results generated with this code. We therefore do not strictly encourage to rerun old experiments.

We published a new tutorial. This new tutorial incorporates a new utility package destvi_utils that generates exploratory plots of the results of DestVI. We refer to the manual of this package for further documentation.

Docs changes (installation #1498, DestVI user guide #1501 and #1508, dark mode code cells #1499).

Add backup_url to the load() method of each model class, enabling automatic downloading of model save file (#1505).

Support for loading legacy loading is removed from load(). Utility to convert old files to the new file as been added convert_legacy_save() (#1505).

Breaking changes to DestVI as specified above (#1457).

get_likelihood_parameters() fix for n_samples > 1 and dispersion="gene_cell" #1504.

Fix backwards compatibility for legacy TOTALVI models #1502.

Add common types file #1467.

New default is to not pin memory during training when using a GPU. This is much better for shared GPU environments without any performance regression #1473.

Fix LDA user guide bugs #1479.

Fix unnecessary warnings, double logging #1475.

Add peakVI publication reference #1463.

Update notebooks with new install functionality for Colab #1466.

Simplify changing the training plan for pyro #1470.

Optionally scale ELBO by a scalar in PyroTrainingPlan #1469.

Raise NotImplementedError when categorical_covariate_keys are used with scvi.model.SCANVI.load_query_data(). (#1458).

Fix behavior when continuous_covariate_keys are used with scvi.model.SCANVI.classify(). (#1458).

Unlabeled category values are automatically populated when scvi.model.SCANVI.load_query_data() run on adata_target missing labels column. (#1458).

Fix dataframe rendering in dark mode docs (#1448)

Fix variance constraint in AmortizedLDA that set an artifical bound on latent topic variance (#1445).

Fix scvi.model.base.ArchesMixin.prepare_query_data() to work cross device (e.g., model trained on cuda but method used on cpu; see #1451).

Remove setuptools pinned requirement due to new PyTorch 1.11 fix (#1436).

Switch to myst-parsed markdown for docs (#1435).

Add prepare_query_data(adata, reference_model) to ArchesMixin to enable query data cleaning prior to reference mapping (#1441).

Add Human Lung Cell Atlas tutorial (#1442).

Errors when arbitrary kwargs are passed into setup_anndata() (#1439).

Fix scvi.external.SOLO to use train_size=0.9 by default, which enables early stopping to work properly (#1438).

Fix scArches version warning (#1431).

Fix backwards compat for SCANVI loading (#1441).

Remove labels_key from MULTIVI as it is not used in the model (#1393).

Use scvi-tools mean/inv_disp parameterization of negative binomial for JaxSCVI likelihood (#1386).

Use setup for Flax-based modules (#1403).

Reimplement JaxVAE using inference/generative paradigm with JaxBaseModuleClass (#1406).

Use multiple particles optionally in JaxSCVI (#1385).

SOLO no longer warns about count data (#1411).

Class docs are now one page on docs site (#1415).

Copied AnnData objects are assigned a new uuid and transfer is attempted (#1416).

Fix an issue with using gene lists and proteins lists as well as transform_batch for TOTALVI (#1413).

Error gracefully when NaNs present in CategoricalJointObsmField (#1417).

In this release, we have completely refactored the logic behind our data handling strategy (i.e. setup_anndata) to allow for:

Readable data handling for existing models.

Modular code for easy addition of custom data fields to incorporate into models.

Avoidance of unexpected edge cases when more than one model is instantiated in one session.

Important Note: This change will not break pipelines for model users (with the exception of a small change to SCANVI). However, there are several breaking changes for model developers. The data handling tutorial goes over these changes in detail.

This refactor is centered around the new AnnDataManager class which orchestrates any data processing necessary for scvi-tools and stores necessary information, rather than adding additional fields to the AnnData input.

Schematic of data handling strategy with AnnDataManager#

We also have an exciting new experimental Jax-based scVI implementation via JaxSCVI. While this implementation has limited functionality, we have found it to be substantially faster than the PyTorch-based implementation. For example, on a 10-core Intel CPU, Jax on only a CPU can be as fast as PyTorch with a GPU (RTX3090). We will be planning further Jax integrations in the next releases.

Major refactor to data handling strategy with the introduction of AnnDataManager (#1237).

Prevent clobbering between models using the same AnnData object with model instance specific AnnDataManager mappings (#1342).

Add size_factor_key to SCVI, MULTIVI, SCANVI, and TOTALVI (#1334).

Add references to the scvi-tools journal publication to the README (#1338, #1339).

Addition of scvi.model.utils.mde() (#1372) for accelerated visualization of scvi-tools embeddings.

Documentation and user guide fixes (#1364, #1361)

Fix for SOLO when SCVI was setup with a labels_key (#1354)

Updates to tutorials (#1369, #1371)

Furo docs theme (#1290)

Add scvi.model.JaxSCVI and scvi.module.JaxVAE, drop Numba dependency for checking if data is count data (#1367).

The keyword argument run_setup_anndata has been removed from built-in datasets since there is no longer a model-agnostic setup_anndata method (#1237).

The function scvi.model._metrics.clustering_scores has been removed due to incompatbility with new data handling (#1237).

SCANVI now takes unlabeled_category as an argument to setup_anndata() rather than on initialization (#1237).

setup_anndata is now a class method on model classes and requires specific function calls to ensure proper AnnDataManager setup and model save/load. Any model inheriting from BaseModelClass will need to re-implement this method (#1237).

To adapt existing custom models to v0.15.0, one can references the guidelines below. For some examples of how this was done for the existing models in the codebase, please reference the following PRs: (#1301, #1302).

scvi._CONSTANTS has been changed to scvi.REGISTRY_KEYS.

setup_anndata() functions are now class functions and follow a specific structure. Please refer to setup_anndata() for an example.

scvi.data.get_from_registry() has been removed. This method can be replaced by scvi.data.AnnDataManager.get_from_registry().

The setup dict stored directly on the AnnData object, adata["_scvi"], has been deprecated. Instead, this information now lives in scvi.data.AnnDataManager.registry.

The data registry can be accessed at scvi.data.AnnDataManager.data_registry.

Summary stats can be accessed at scvi.data.AnnDataManager.summary_stats.

Any field-specific information (e.g. adata.obs["categorical_mappings"]) now lives in field-specific state registries. These can be retrieved via the function get_state_registry().

register_tensor_from_anndata() has been removed. To register tensors with no relevant AnnDataField subclass, create a new a new subclass of BaseAnnDataField and add it to appropriate model’s setup_anndata() function.

Bug fixes, minor improvements of docs, code formatting.

Update black formatting to stable release (#1324)

Refresh readme, move tasks image to docs (#1311).

Add 0.14.5 release note to index (#1296).

Add test to ensure extra SCANVI training of a pre-trained SCVI model does not change original model weights (#1284).

Fix issue in TOTALVI protein background prior initialization to not include protein measurements that are known to be missing (#1282).

Upper bound setuptools due to PyTorch import bug (#1309).

Bug fixes, new tutorials.

Fix kl_weight floor for Pytorch-based models (#1269).

Add support for more Pyro guides (#1267).

Update scArches, harmonization tutorials, add basic R tutorial, tabula muris label transfer tutorial (#1274).

Bug fixes, some tutorial improvements.

kl_weight handling for Pyro-based models (#1242).

Allow override of missing protein inference in TOTALVI (#1251). This allows to treat all 0s in a particular batch for one protein as biologically valid.

Fix load documentation (e.g., load(), load()) (#1253).

Fix model history on load with Pyro-based models (#1255).

Model construction tutorial uses new static setup anndata (#1257).

Add codebase overview figure to docs (#1231).

Bug fix to BaseModelClass() to retain tensors registered by register_tensor_from_anndata (#1235).

Expose an instance of our DocstringProcessor to aid in documenting derived implementations of setup_anndata method (#1235).

Bug fix and new tutorial.

Bug fix in RNAStereoscope where loss was computed with mean for a minibatch instead of sum. This ensures reproducibility with the original implementation (#1228).

New Cell2location contributed tutorial (#1232).

Filter out mitochrondrial genes as a preprocessing step in the Amortized LDA tutorial (#1213)

Remove verbose=True argument from early stopping callback (#1216)

In this release, we have completely revamped the scvi-tools documentation website by creating a new set of user guides that provide:

The math behind each method (in a succinct, online methods-like way)

The relationship between the math and the functions associated with each model

The relationship between math variables and code variables

Our previous User Guide guide has been renamed to Tutorials and contains all of our existing tutorials (including tutorials for developers).

Another noteworthy addition in this release is the implementation of the (amortized) Latent Dirichlet Allocation (aka LDA) model applied to single-cell gene expression data. We have also prepared a tutorial that demonstrates how to use this model, using a PBMC 10K dataset from 10x Genomics as an example application.

Lastly, in this release we have made a change to reduce user and developer confusion by making the previously global setup_anndata method a static class-specific method instead. This provides more clarity on which parameters are applicable for this call, for each model class. Below is a before/after for the DESTVI and TOTALVI model classes:

setup_anndata before and after#

Added fixes to support PyTorch Lightning 1.4 (#1103)

Simplified data handling in R tutorials with sceasy and addressed bugs in package installation (#1122).

Moved library size distribution computation to model init (#1123)

Updated Contribution docs to describe how we backport patches (#1129)

Implemented Latent Dirichlet Allocation as a PyroModule (#1132)

Made setup_anndata a static method on model classes rather than one global function (#1150)

Used Pytorch Lightning’s seed_everything method to set seed (#1151)

Fixed a bug in PyroSampleMixin for posterior sampling (#1158)

Added CITE-Seq datasets (#1182)

Added user guides to our documentation (#1127, #1157, #1180, #1193, #1183, #1204)

Early stopping now prints the reason for stopping when applicable (#1208)

setup_anndata is now an abstract method on model classes. Any model inheriting from BaseModelClass will need to implement this method (#1150)

Added MULTIVI (#1115, #1118).

Documentation CSS tweaks (#1116).

Updated OrderedDict typing import to support all Python 3.7 versions (#1114).

Update Pytorch Lightning version dependency to >=1.3,<1.4 (#1104).

This release adds features for tighter integration with Pyro for model development, fixes for SOLO, and other enhancements. Users of SOLO are strongly encouraged to upgrade as previous bugs will affect performance.

Add scvi.model.base.PyroSampleMixin for easier posterior sampling with Pyro (#1059).

Add scvi.model.base.PyroSviTrainMixin for automated training of Pyro models (#1059).

Ability to pass kwargs to Classifier when using SOLO (#1078).

Ability to get doublet predictions for simulated doublets in SOLO (#1076).

Add “comparison” column to differential expression results (#1074).

Clarify CellAssign size factor usage. See class docstring.

Update minimum Python version to 3.7.2 (#1082).

Slight interface changes to PyroTrainingPlan. "elbo_train" and "elbo_test" are now the average over minibatches as ELBO should be on scale of full data and optim_kwargs can be set on initialization of training plan (#1059, #1101).

Use pandas read pickle function for pbmc dataset metadata loading (#1099).

Adds n_samples_overall parameter to functions for denoised expression/accesibility/etc. This is used in during differential expression (#1090).

Ignore configure optimizers warning when training Pyro-based models (#1064).

Fix scale of library size for simulated doublets and expression in SOLO when using observed library size to train original SCVI model (#1078, #1085). Currently, library sizes in this case are not appropriately put on the log scale.

Fix issue where anndata setup with a layer led to errors in SOLO (#1098).

Fix adata parameter of scvi.external.SOLO.from_scvi_model(), which previously did nothing (#1078).

Fix default max_epochs of SCANVI when initializing using pre-trained model of SCVI (#1079).

Fix bug in predict() function of SCANVI, which only occurred for soft predictions (#1100).

From the user perspective, this release features the new differential expression functionality (to be described in a manuscript). For now, it is accessible from differential_expression(). From the developer perspective, we made changes with respect to scvi.dataloaders.DataSplitter and surrounding the Pyro backend. Finally, we also made changes to adapt our code to PyTorch Lightning version 1.3.

Pass n_labels to VAE from SCVI (#1055).

Require PyTorch lightning > 1.3, add relevant fixes (#1054).

Add DestVI reference (#1060).

Add PeakVI links to README (#1046).

Automatic delta and eps computation in differential expression (#1043).

Allow doublet ratio parameter to be changed for used in SOLO (#1066).

Fix an issue where transform_batch options in TOTALVI was accidentally altering the batch encoding in the encoder, which leads to poor results (#1072). This bug was introduced in version 0.9.0.

These breaking changes do not affect the user API; though will impact model developers.

Use PyTorch Lightning data modules for scvi.dataloaders.DataSplitter (#1061). This induces a breaking change in the way the data splitter is used. It is no longer callable and now has a setup method. See TrainRunner and its source code, which is straightforward.

No longer require training plans to be initialized with n_obs_training argument (#1061). n_obs_training is now a property that can be set before actual training to rescale the loss.

Log Pyro loss as train_elbo and sum over steps (#1071)

Includes new optional variance parameterization for the Encoder module (#1037).

Provides new way to select subpopulations for DE using Pandas queries (#1041).

Update reference to peakVI (#1046).

Pin Pytorch Lightning version to <1.3

PeakVI minor enhancements to differential accessibility and fix scArches support (#1019)

Add DestVI to the codebase (#1011)

Versioned tutorial links (#1005)

Remove old VAEC (#1006)

Use .numpy() to convert torch tensors to numpy ndarrays (#1016)

Support backed AnnData (#1017), just load anndata with scvi.data.read_h5ad(path, backed='r+')

Solo interface enhancements (#1009)

Updated README (#1028)

Use Python warnings instead of logger warnings (#1021)

Change totalVI protein background default to False is fewer than 10 proteins used (#1034)

Fix SaveBestState warning (#1024)

New default SCANVI max epochs if loaded with pretrained SCVI model (#1025), restores old <v0.9 behavior.

Fix marginal log likelihood computation, which was only being computed on final minibatch of a dataloader. This bug was introduced in the 0.9.X versions (#1033).

Fix bug where extra categoricals were not properly extended in transfer_anndata_setup (#1030).

Update Pyro module backend to better enfore usage of model and guide, automate passing of number of training examples to Pyro modules (#990)

Minimum Pyro version bumped (#988)

Improve docs clarity (#989)

Add glossary to developer user guide (#999)

Add num threads config option to scvi.settings (#1001)

Add CellAssign tutorial (#1004)

This release features our new software development kit for building new probabilistic models. Our hope is that others will be able to develop new models by importing scvi-tools into their own packages.

From the user perspective, there are two package-wide API breaking changes and one SCANVI specific breaking change enumerated below. From the method developer perspective, the entire model backend has been revamped using PyTorch Lightning, and no old code will be compatible with this and future versions. Also, we dropped support for Python 3.6.

n_epochs is now max_epochs for consistency with PytorchLightning and to better relect the functionality of the parameter.

use_cuda is now use_gpu for consistency with PytorchLightning.

frequency is now check_val_every_n_epoch for consistency with PytorchLightning.

train_fun_kwargs and kwargs throughout the train() methods in the codebase have been removed and various arguments have been reorganized into plan_kwargs and trainer_kwargs. Generally speaking, plan_kwargs deal with model optimization like kl warmup, while trainer_kwargs deal with the actual training loop like early stopping.

use_cuda was removed from the init of each model and was not replaced by use_gpu. By default every model is intialized on CPU but can be moved to a device via model.to_device(). If a model is trained with use_gpu=True the model will remain on the GPU after training.

When loading saved models, scvi-tools will always attempt to load the model on GPU unless otherwise specified.

We now support specifying which GPU device to use if there are multiple available GPUs.

SCANVI no longer pretrains an SCVI model by default. This functionality however is preserved via the new from_scvi_model() method.

n_epochs_unsupervised and n_epochs_semisupervised have been removed from train. It has been replaced with max_epochs for semisupervised training.

n_samples_per_label is a new argument which will subsample the number of labelled training examples to train on per label each epoch.

PEAKVI implementation (#877, #921)

SOLO implementation (#923, #933)

CellAssign implementation (#940)

RNAStereoscope and SpatialStereoscope implementation (#889, #959)

Pyro integration via PyroBaseModuleClass (#895 #903, #927, #931)

SCANVI bug fixes (#879)

GIMVI moved to external api (#885)

TOTALVI, SCVI, and SCANVI now support multiple covariates (#886)

Added callback for saving the best state of a model (#887)

Option to disable progress bar (#905)

load() documentation improvements (#913)

updated tutorials, guides, documentation (#924, #925, #929, #934, #947, #971)

track is now public (#938)

SCANVI now logs classficiation loss (#966)

get_likelihood_parameter() bug (#967)

model.history are now pandas DataFrames (#949)

freeze_classifier option in load_query_data() for the case when

weight_decay passed to train() also passes to ClassifierTrainer

It is now possible to iteratively update these models with new samples, without altering the model for the “reference” population. Here we use the scArches method. For usage, please see the tutorial in the user guide.

To enable scArches in our models, we added a few new options. The first is encode_covariates, which is an SCVI option to encode the one-hotted batch covariate. We also allow users to exchange batch norm in the encoder and decoder with layer norm, which can be though of as batch norm but per cell. As the layer norm we use has no parameters, it’s a bit faster than models with batch norm. We don’t find many differences between using batch norm or layer norm in our models, though we have kept defaults the same in this case. To run scArches effectively, batch norm should be exhanged with layer norm.

The learned prior parameters for the protein background were randomly initialized. Now, they can be set with the empirical_protein_background_prior option in TOTALVI. This option fits a two-component Gaussian mixture model per cell, separating those proteins that are background for the cell and those that are foreground, and aggregates the learned mean and variance of the smaller component across cells. This computation is done per batch, if the batch_key was registered. We emphasize this is just for the initialization of a learned parameter in the model.

Many of our models like SCVI, SCANVI, and TOTALVI learn a latent library size variable. The option use_observed_lib_size may now be passed on model initialization. We have set this as True by default, as we see no regression in performance, and training is a bit faster.

To facilitate these enhancements, saved TOTALVI models from previous versions will not load properly. This is due to an architecture change of the totalVI encoder, related to latent library size handling.

The default latent distribtuion for TOTALVI is now "normal".

Autotune was removed from this release. We could not maintain the code given the new API changes and we will soon have alternative ways to tune hyperparameters.

Protein names during setup_anndata are now stored in adata.uns["_scvi"]["protein_names"], instead of adata.uns["scvi_protein_names"].

Fixed an issue where the unlabeled category affected the SCANVI architecture prior distribution. Unfortunately, by fixing this bug, loading previously trained (<v0.8.0) SCANVI models will fail.

This small update provides access to our new Discourse forum from the documentation.

scvi is now scvi-tools. Version 0.7 introduces many breaking changes. The best way to learn how to use scvi-tools is with our documentation and tutorials.

New high-level API and data loading, please see tutorials and examples for usage.

GeneExpressionDataset and associated classes have been removed.

Built-in datasets now return AnnData objects.

scvi-tools now relies entirely on the [AnnData] format.

scvi.models has been moved to scvi.core.module.

Posterior classes have been reduced to wrappers on DataLoaders

scvi.inference has been split to scvi.core.data_loaders for AnnDataLoader classes and scvi.core.trainers for trainer classes.

Usage of classes like Trainer and AnnDataLoader now require the AnnData data object as input.

The scvi-tools package used to be scvi. This page commemorates all the hard work on the scvi package by our numerous contributors.

downgrade anndata>=0.7 and scanpy>=1.4.6 @galen

make loompy optional, raise sckmisc import error @adam

fix PBMCDataset download bug @galen

fix AnnDatasetFromAnnData _X in adata.obs bug @galen

add tqdm to within cluster DE genes @adam

restore tqdm to use simple bar instead of ipywidget @adam

move to numpydoc for doctstrings @adam

update issues templates @adam

Poisson variable gene selection @valentine-svensson

BrainSmallDataset set defualt save_path_10X @gokcen-eraslan

train_size must be float between 0.0 and 1.0 @galen

bump dependency versions @galen

remove reproducibility notebook @galen

fix scanVI dataloading @pierre

updates to totalVI posterior functions and notebooks @adam

update seurat v3 HVG selection now using skmisc loess @adam

add back Python 3.6 support @adam

get_sample_scale() allows gene selection @valentine-svensson

bug fix to the dataset to anndata method with how cell measurements are stored @adam

fix requirements @adam

bug in version for Louvian in setup.py @adam

update highly variable gene selection to handle sparse matrices @adam

update DE docstrings @pierre

improve posterior save load to also handle subclasses @pierre

Create NB and ZINB distributions with torch and refactor code accordingly @pierre

typos in autozivae @achille

bug in csc sparse matrices in anndata data loader @adam

handles gene and cell attributes with the same name @han-yuan

fixes anndata overwriting when loading @adam, @pierre

formatting in basic tutorial @adam

updates on TotalVI and LDVAE @adam

fix documentation, compatibility and diverse bugs @adam, @pierre @romain

fix for external module on scanpy @galen

do not automatically upper case genes @adam

Made the intro tutorial more user friendly @adam

Tests for LDVAE notebook @adam

black codebase @achille @gabriel @adam

fix compatibility issues with sklearn and numba @romain

fix Anndata @francesco-brundu

docstring, totalVI, totalVI notebook and CITE-seq data @adam

fix type @eduardo-beltrame

fixing installation guide @jeff

improved error message for dispersion @stephen-flemming

differential expression @oscar @pierre

synthetic correlated datasets, fixed bug in marginal log likelihood @oscar

autotune, dataset enhancements @gabriel

more consistent posterior API, docstring, validation set @adam

fix anndataset @michael-raevsky

linearly decoded VAE @valentine-svensson

support for scanpy, fixed bugs, dataset enhancements @achille

fix filtering bug, synthetic correlated datasets, docstring, differential expression @pierre

better docstring @jamie-morton

classifier based on library size for doublet detection @david-kelley

corrected notebook @jules

added UMAP and updated harmonization code @chenling @romain

support for batch indices in csvdataset @primoz-godec

speeding up likelihood computations @william-yang

better anndata interop @casey-greene

early stopping based on classifier accuracy @david-kelley

updated to torch v1 @jules

added stress tests for harmonization @chenling

fixed autograd breaking @romain

make removal of empty cells more efficient @john-reid

switch to os.path.join @casey-greene

added baselines and datasets for sMFISH imputation @jules

added harmonization content @chenling

fixing bugs on DE @romain

annotation notebook @eddie

Memory footprint management @jeff

updated early stopping @max

docstring @james-webber

MMD and adversarial inference wrapper @eddie

smFISH data imputation @max

Dataset additions @eddie

Documentation @yining

updated early stopping @max

Notebook enhancement @yining

Semi-supervision @eddie

First release on PyPi

Skeleton code & dependencies @jeff

PyTorch implementation of scVI @eddie @max

Dataset preprocessing @eddie @max @yining

First scVI TensorFlow version @romain

Frequently asked questions

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
scvi.external.MRVI
```

Example 2 (unknown):
```unknown
scvi.autotune.AutotuneExperiment
```

Example 3 (unknown):
```unknown
scvi.external.CYTOVI
```

Example 4 (unknown):
```unknown
scvi.external.SCVIVA
```

Example 5 (unknown):
```unknown
scvi.external.MRVI
```

Example 6 (unknown):
```unknown
scvi.autotune.AutotuneExperiment
```

Example 7 (unknown):
```unknown
scvi.model.TOTALVI
```

Example 8 (unknown):
```unknown
scvi.model.TOTALVI
```

Example 9 (unknown):
```unknown
scvi.external.SysVI
```

Example 10 (unknown):
```unknown
scvi.dataloaders.CollectionAdapter
```

Example 11 (unknown):
```unknown
scvi.model.SCVI
```

Example 12 (unknown):
```unknown
scvi.model.SCANVI
```

Example 13 (unknown):
```unknown
differential_expression()
```

Example 14 (unknown):
```unknown
scvi.module.base.SupervisedModuleClass
```

Example 15 (unknown):
```unknown
scvi.model.base.ArchesMixin
```

Example 16 (unknown):
```unknown
scvi.train.SaveBestState
```

Example 17 (unknown):
```unknown
scvi.external.SCVIVA
```

Example 18 (unknown):
```unknown
scvi.external.TOTALANVI
```

Example 19 (unknown):
```unknown
scvi.external.MRVI
```

Example 20 (unknown):
```unknown
scvi.model.AmortizedLDA
```

Example 21 (unknown):
```unknown
scvi.external.METHYLANVI
```

Example 22 (unknown):
```unknown
scvi.module.base.SupervisedModuleClass
```

Example 23 (unknown):
```unknown
scvi.external.TOTALANVI
```

Example 24 (unknown):
```unknown
scvi.model.SCVI
```

Example 25 (unknown):
```unknown
scvi.model.SCANVI
```

Example 26 (unknown):
```unknown
scvi.external.SysVI
```

Example 27 (unknown):
```unknown
scvi.external.Decipher
```

Example 28 (unknown):
```unknown
scvi.train._callbacks.SaveCheckpoint
```

Example 29 (unknown):
```unknown
get_normalized_expression()
```

Example 30 (unknown):
```unknown
scvi.external.RESOLVI
```

Example 31 (unknown):
```unknown
scvi.model.base.SemisupervisedTrainingMixin
```

Example 32 (unknown):
```unknown
scvi.autotune.AutotuneExperiment
```

Example 33 (unknown):
```unknown
scvi.train._callbacks.ScibCallback
```

Example 34 (unknown):
```unknown
scvi.external.SysVI
```

Example 35 (unknown):
```unknown
scvi.dataloaders.ConcatDataLoader
```

Example 36 (unknown):
```unknown
scvi.external.MRVI
```

Example 37 (unknown):
```unknown
scvi.external.MRVI
```

Example 38 (unknown):
```unknown
mode="change"
```

Example 39 (unknown):
```unknown
test_mode="three"
```

Example 40 (unknown):
```unknown
pseudocount=None
```

Example 41 (unknown):
```unknown
setup_mudata()
```

Example 42 (unknown):
```unknown
scvi.dataloaders.DataSplitter
```

Example 43 (unknown):
```unknown
anndata.experimental
```

Example 44 (unknown):
```unknown
anndata.abc
```

Example 45 (unknown):
```unknown
datasplitter_kwargs={"drop_last": False}
```

Example 46 (unknown):
```unknown
train_size = None
```

Example 47 (unknown):
```unknown
scvi.external.SCAR.setup_anndata()
```

Example 48 (unknown):
```unknown
update_only_decoder
```

Example 49 (unknown):
```unknown
scvi.external.METHYLVI
```

Example 50 (unknown):
```unknown
get_outlier_cell_sample_pairs
```

Example 51 (unknown):
```unknown
scvi.external.MRVI
```

Example 52 (unknown):
```unknown
scvi.external
```

Example 53 (unknown):
```unknown
scvi.external.SCAR.setup_anndata()
```

Example 54 (unknown):
```unknown
scvi.model.base.ArchesMixin
```

Example 55 (unknown):
```unknown
scvi.external.POISSONVI.get_region_factors()
```

Example 56 (unknown):
```unknown
scvi.settings.dl_persistent_workers
```

Example 57 (unknown):
```unknown
scvi.dataloaders.AnnDataLoader
```

Example 58 (unknown):
```unknown
scvi.dataloaders
```

Example 59 (unknown):
```unknown
external_indexing=list[train_idx,valid_idx,test_idx]
```

Example 60 (unknown):
```unknown
scvi.dataloaders
```

Example 61 (unknown):
```unknown
scvi.autotune.run_autotune()
```

Example 62 (unknown):
```unknown
scvi.autotune.AutotuneExperiment
```

Example 63 (unknown):
```unknown
scvi.autotune.ModelTuner
```

Example 64 (unknown):
```unknown
scvi.autotune.TunerManager
```

Example 65 (unknown):
```unknown
scvi.autotune.TuneAnalysis
```

Example 66 (unknown):
```unknown
scvi.nn.Embedding
```

Example 67 (unknown):
```unknown
batch_representation="embedding"
```

Example 68 (unknown):
```unknown
scvi.model.SCVI
```

Example 69 (unknown):
```unknown
scvi.model.base.EmbeddingMixin
```

Example 70 (unknown):
```unknown
scvi.module.base.EmbeddingModuleMixin
```

Example 71 (unknown):
```unknown
scvi.data.synthetic_iid()
```

Example 72 (unknown):
```unknown
generate_coordinates
```

Example 73 (unknown):
```unknown
lightning.pytorch.core.LightningDataModule
```

Example 74 (unknown):
```unknown
scvi.autotune.run_autotune()
```

Example 75 (unknown):
```unknown
scvi.external.VELOVI
```

Example 76 (unknown):
```unknown
scvi.hub.HubModel.pull_from_s3()
```

Example 77 (unknown):
```unknown
scvi.model.CondSCVI.setup_anndata()
```

Example 78 (unknown):
```unknown
scvi.model.base.RNASeqMixin()
```

Example 79 (unknown):
```unknown
scvi.model.CondSCVI
```

Example 80 (unknown):
```unknown
load_best_on_end
```

Example 81 (unknown):
```unknown
scvi.train.SaveCheckpoint
```

Example 82 (unknown):
```unknown
scvi.distributions.BetaBinomial
```

Example 83 (unknown):
```unknown
scvi.model.base.VAEMixin
```

Example 84 (unknown):
```unknown
scvi.model.SCVI
```

Example 85 (unknown):
```unknown
gene_likelihood="normal"
```

Example 86 (unknown):
```unknown
scvi.external.MRVI
```

Example 87 (unknown):
```unknown
mudata.MuData
```

Example 88 (unknown):
```unknown
scvi.model.base.ArchesMixin
```

Example 89 (unknown):
```unknown
return_mean
```

Example 90 (unknown):
```unknown
scvi.model.base.VAEMixin.get_reconstruction_error()
```

Example 91 (unknown):
```unknown
scvi.model.base.VAEMixin.get_elbo()
```

Example 92 (unknown):
```unknown
weights="importance"
```

Example 93 (unknown):
```unknown
scvi.model.SCANVI.differential_expression()
```

Example 94 (unknown):
```unknown
scvi.data.cellxgene()
```

Example 95 (unknown):
```unknown
scvi.nn.one_hot()
```

Example 96 (unknown):
```unknown
scvi.train.SaveBestState
```

Example 97 (unknown):
```unknown
scvi.train.SaveCheckpoint
```

Example 98 (unknown):
```unknown
scvi.model.PEAKVI.train()
```

Example 99 (unknown):
```unknown
scvi.model.MULTIVI.train()
```

Example 100 (unknown):
```unknown
enable_checkpointing
```

Example 101 (unknown):
```unknown
scvi.train.SaveCheckpoint
```

Example 102 (unknown):
```unknown
scvi.model.base._utils._load_legacy_saved_files()
```

Example 103 (unknown):
```unknown
scvi.model.base._save_load._load_legacy_saved_files()
```

Example 104 (unknown):
```unknown
scvi.model.base._utils._load_saved_files()
```

Example 105 (unknown):
```unknown
scvi.model.base._save_load._load_saved_files()
```

Example 106 (unknown):
```unknown
scvi.model.base._utils._initialize_model()
```

Example 107 (unknown):
```unknown
scvi.model.base._save_load._initialize_model()
```

Example 108 (unknown):
```unknown
scvi.model.base._utils._validate_var_names()
```

Example 109 (unknown):
```unknown
scvi.model.base._save_load._validate_var_names()
```

Example 110 (unknown):
```unknown
scvi.model.base._utils._prepare_obs()
```

Example 111 (unknown):
```unknown
scvi.model.base._de_core._prepare_obs()
```

Example 112 (unknown):
```unknown
scvi.model.base._utils._de_core()
```

Example 113 (unknown):
```unknown
scvi.model.base._de_core._de_core()
```

Example 114 (unknown):
```unknown
scvi.model.base._utils._fdr_de_prediction()
```

Example 115 (unknown):
```unknown
scvi.model.base._de_core_._fdr_de_prediction()
```

Example 116 (unknown):
```unknown
scvi.data.synthetic_iid()
```

Example 117 (unknown):
```unknown
data_module
```

Example 118 (unknown):
```unknown
scvi.model.base.UnsupervisedTrainingMixin.train()
```

Example 119 (unknown):
```unknown
mudata.MuData
```

Example 120 (unknown):
```unknown
scvi.model.TOTALVI
```

Example 121 (unknown):
```unknown
legacy_mudata_format=True
```

Example 122 (unknown):
```unknown
scvi.model.base.BaseModelClass.save()
```

Example 123 (unknown):
```unknown
scvi.nn.DecoderTOTALVI
```

Example 124 (unknown):
```unknown
get_normalized_expression()
```

Example 125 (unknown):
```unknown
scvi.module.VAE.marginal_ll()
```

Example 126 (unknown):
```unknown
n_mc_samples_per_pass=1
```

Example 127 (unknown):
```unknown
scvi.module.VAE.marginal_ll()
```

Example 128 (unknown):
```unknown
n_mc_samples_per_pass=1
```

Example 129 (unknown):
```unknown
datasplitter_kwargs={"drop_last": True}
```

Example 130 (unknown):
```unknown
scvi.autotune.ModelTuner
```

Example 131 (unknown):
```unknown
scvi.autotune.TunerManager
```

Example 132 (unknown):
```unknown
scvi.autotune.TuneAnalysis
```

Example 133 (unknown):
```unknown
scvi.autotune.run_autotune()
```

Example 134 (unknown):
```unknown
scvi.autotune.AutotuneExperiment
```

Example 135 (unknown):
```unknown
feed_labels
```

Example 136 (unknown):
```unknown
scvi.module.SCANVAE.loss()
```

Example 137 (unknown):
```unknown
scvi.train._callbacks.MetricsCallback
```

Example 138 (unknown):
```unknown
additional_val_metrics
```

Example 139 (unknown):
```unknown
scvi.train.Trainer
```

Example 140 (unknown):
```unknown
scvi.autotune._manager
```

Example 141 (unknown):
```unknown
storage_path
```

Example 142 (unknown):
```unknown
return_logits
```

Example 143 (unknown):
```unknown
scvi.external.SOLO.predict()
```

Example 144 (unknown):
```unknown
scvi.external.SOLO.predict()
```

Example 145 (unknown):
```unknown
scvi.dataloaders.SemiSupervisedDataSplitter
```

Example 146 (unknown):
```unknown
anndata.read()
```

Example 147 (unknown):
```unknown
anndata.read_h5ad()
```

Example 148 (unknown):
```unknown
anndata._core.sparse_dataset.SparseDataset
```

Example 149 (unknown):
```unknown
anndata.abc.CSCDataset
```

Example 150 (unknown):
```unknown
anndata.abc.CSRDataset
```

Example 151 (unknown):
```unknown
scvi.external.POISSONVI
```

Example 152 (unknown):
```unknown
scvi.external.ContrastiveVI
```

Example 153 (unknown):
```unknown
scvi.dataloaders.BatchDistributedSampler
```

Example 154 (unknown):
```unknown
additional_val_metrics
```

Example 155 (unknown):
```unknown
scvi.train.Trainer
```

Example 156 (unknown):
```unknown
scvi.train._callbacks.MetricsCallback
```

Example 157 (unknown):
```unknown
accelerator
```

Example 158 (unknown):
```unknown
scvi.hub.HubModel.load_model()
```

Example 159 (unknown):
```unknown
load_sparse_tensor
```

Example 160 (unknown):
```unknown
scvi.data.AnnTorchDataset
```

Example 161 (unknown):
```unknown
scvi.criticism.PosteriorPredictiveCheck.differential_expression()
```

Example 162 (unknown):
```unknown
metrics["diff_exp"]
```

Example 163 (unknown):
```unknown
lfc_per_model_per_group
```

Example 164 (unknown):
```unknown
torch.save()
```

Example 165 (unknown):
```unknown
scvi.model.base.BaseModelClass.save
```

Example 166 (unknown):
```unknown
scvi.external.GIMVI.save
```

Example 167 (unknown):
```unknown
model_kwargs
```

Example 168 (unknown):
```unknown
train_kwargs
```

Example 169 (unknown):
```unknown
scvi.autotune.ModelTuner.fit()
```

Example 170 (unknown):
```unknown
datasplitter_kwargs
```

Example 171 (unknown):
```unknown
use_posterior_mean
```

Example 172 (unknown):
```unknown
scvi.model.SCANVI.predict()
```

Example 173 (unknown):
```unknown
scvi.autotune.ModelTuner
```

Example 174 (unknown):
```unknown
scvi.autotune.ModelTuner.fit()
```

Example 175 (unknown):
```unknown
monitor_device_stats
```

Example 176 (unknown):
```unknown
scvi.autotune.ModelTuner.fit()
```

Example 177 (unknown):
```unknown
reduce_lr_on_plateau=True
```

Example 178 (unknown):
```unknown
scvi.external.POISSONVI
```

Example 179 (unknown):
```unknown
scvi.train.SemiSupervisedTrainingPlan
```

Example 180 (unknown):
```unknown
enable_checkpointing=True
```

Example 181 (unknown):
```unknown
scvi.train.SaveCheckpoint
```

Example 182 (unknown):
```unknown
scvi.settings.dl_num_workers
```

Example 183 (unknown):
```unknown
num_workers
```

Example 184 (unknown):
```unknown
scvi.dataloaders.AnnDataLoader
```

Example 185 (unknown):
```unknown
scvi.criticism.PosteriorPredictiveCheck
```

Example 186 (unknown):
```unknown
scvi.model.utils.mde()
```

Example 187 (unknown):
```unknown
scvi.hub.HubModel.save()
```

Example 188 (python):
```python
scvi.hub.HubMetadata.save()
```

Example 189 (unknown):
```unknown
optax.additive_weight_decay()
```

Example 190 (unknown):
```unknown
optax.add_weight_decay()
```

Example 191 (unknown):
```unknown
scvi.hub.HubModel
```

Example 192 (unknown):
```unknown
scvi.hub.HubModel.pull_from_s3()
```

Example 193 (unknown):
```unknown
scvi.hub.HubModel.push_to_s3()
```

Example 194 (unknown):
```unknown
scvi.data.poisson_gene_selection()
```

Example 195 (unknown):
```unknown
scvi.model.SCVI
```

Example 196 (unknown):
```unknown
data_module
```

Example 197 (unknown):
```unknown
scvi.model.base.UnsupervisedTrainingMixin.train()
```

Example 198 (unknown):
```unknown
scvi.autotune.ModelTuner
```

Example 199 (unknown):
```unknown
scvi.nn.Encoder
```

Example 200 (unknown):
```unknown
scvi.model.AmortizedLDA
```

Example 201 (unknown):
```unknown
scvi.module.SCANVAE
```

Example 202 (unknown):
```unknown
scvi.external.GIMVI
```

Example 203 (unknown):
```unknown
scvi.data.fields.LayerField.transfer_field()
```

Example 204 (unknown):
```unknown
scvi.distributions.NegativeBinomial.log_prob()
```

Example 205 (unknown):
```unknown
scvi.distributions.ZeroInflatedNegativeBinomial.log_prob()
```

Example 206 (unknown):
```unknown
scvi.distributions.NegativeBinomial
```

Example 207 (unknown):
```unknown
scvi.distributions.ZeroInflatedNegativeBinomial
```

Example 208 (unknown):
```unknown
validate_args=True
```

Example 209 (unknown):
```unknown
scvi.external.GIMVI
```

Example 210 (unknown):
```unknown
sparse_format
```

Example 211 (unknown):
```unknown
scvi.data.synthetic_iid()
```

Example 212 (unknown):
```unknown
scvi.model._utils.parse_device_args()
```

Example 213 (unknown):
```unknown
scvi.data.AnnTorchDataset
```

Example 214 (unknown):
```unknown
numpy.float32
```

Example 215 (unknown):
```unknown
numpy.int64
```

Example 216 (unknown):
```unknown
scvi.autotune.ModelTuner
```

Example 217 (unknown):
```unknown
scvi.autotune.ModelTuner
```

Example 218 (unknown):
```unknown
scvi.module.JaxVAE
```

Example 219 (unknown):
```unknown
scvi.train.SemiSupervisedTrainingPlan
```

Example 220 (unknown):
```unknown
scvi.train.ClassifierTrainingPlan
```

Example 221 (unknown):
```unknown
scvi.module.VAE.sample()
```

Example 222 (unknown):
```unknown
scvi.model.base.RNASeqMixin.posterior_predictive_sample()
```

Example 223 (unknown):
```unknown
anndata.abc.CSCDataset
```

Example 224 (unknown):
```unknown
anndata.abc.CSRDataset
```

Example 225 (unknown):
```unknown
anndata._core.sparse_dataset.SparseDataset
```

Example 226 (unknown):
```unknown
use_observed_lib_size
```

Example 227 (unknown):
```unknown
scvi.module.LDVAE
```

Example 228 (unknown):
```unknown
accelerator
```

Example 229 (unknown):
```unknown
scvi._compat.Literal
```

Example 230 (unknown):
```unknown
accelerator="auto"
```

Example 231 (unknown):
```unknown
flax.core.FrozenDict
```

Example 232 (unknown):
```unknown
scvi.model.base.PyroSviTrainMixin
```

Example 233 (unknown):
```unknown
training_plan
```

Example 234 (unknown):
```unknown
unlabeled_category
```

Example 235 (unknown):
```unknown
scvi.model.SCANVI.setup_anndata
```

Example 236 (unknown):
```unknown
scvi.model.base.BaseModelClas.convert_legacy_save()
```

Example 237 (unknown):
```unknown
pandas.read_pickle()
```

Example 238 (unknown):
```unknown
scvi.criticism.PosteriorPredictiveCheck
```

Example 239 (unknown):
```unknown
scvi.data.reads_to_fragments()
```

Example 240 (unknown):
```unknown
scvi.settings
```

Example 241 (unknown):
```unknown
scvi.external.SOLO
```

Example 242 (unknown):
```unknown
scvi.model.SCVI
```

Example 243 (unknown):
```unknown
mudata.MuData
```

Example 244 (unknown):
```unknown
scvi.data.synthetic_iid()
```

Example 245 (unknown):
```unknown
scvi.dataloaders.DataSplitter
```

Example 246 (unknown):
```unknown
scvi.data.AnnDataManager.create_torch_dataset()
```

Example 247 (unknown):
```unknown
deregister_manager
```

Example 248 (unknown):
```unknown
scvi.model.base.BaseModelClass
```

Example 249 (unknown):
```unknown
scvi.data.AnnDataManager
```

Example 250 (unknown):
```unknown
scvi.model.SCANVI
```

Example 251 (unknown):
```unknown
scvi.model.TOTALVI
```

Example 252 (unknown):
```unknown
scvi.model.MULTIVI
```

Example 253 (unknown):
```unknown
scvi.distributions.NegativeBinomialMixture.sample()
```

Example 254 (unknown):
```unknown
scvi.dataloaders.SemiSupervisedDataLoader.resample_labels()
```

Example 255 (unknown):
```unknown
scvi.model.JaxSCVI
```

Example 256 (unknown):
```unknown
scvi.model.base.RNASeqMixin.posterior_predictive_sample()
```

Example 257 (unknown):
```unknown
sparse.GCXS
```

Example 258 (unknown):
```unknown
dropout_ratio
```

Example 259 (unknown):
```unknown
scvi.data.synthetic_iid()
```

Example 260 (unknown):
```unknown
scvi.train.AdversarialTrainingPlan
```

Example 261 (unknown):
```unknown
scvi.settings.seed
```

Example 262 (unknown):
```unknown
accelerator
```

Example 263 (python):
```python
scvi.hub.HubMetadata
```

Example 264 (unknown):
```unknown
scvi.hub.HubModelCardHelper
```

Example 265 (unknown):
```unknown
scvi.hub.HubModel
```

Example 266 (unknown):
```unknown
anndata.concat()
```

Example 267 (unknown):
```unknown
scvi.external.SOLO.from_scvi_model()
```

Example 268 (unknown):
```unknown
scvi.train.SemiSupervisedTrainingPlan
```

Example 269 (unknown):
```unknown
scvi.train.ClassifierTrainingPlan
```

Example 270 (unknown):
```unknown
scvi.model.base.RNASeqMixin.get_importance_weights()
```

Example 271 (unknown):
```unknown
scvi.model._utils.get_max_epochs_heuristic()
```

Example 272 (unknown):
```unknown
from_rna_model
```

Example 273 (unknown):
```unknown
setup_anndata
```

Example 274 (unknown):
```unknown
AnnDataLoader
```

Example 275 (unknown):
```unknown
map_location
```

Example 276 (unknown):
```unknown
return_dist
```

Example 277 (unknown):
```unknown
scvi.model.base.VAEMixin.get_latent_representation()
```

Example 278 (unknown):
```unknown
scvi.module.MULTIVAE.loss()
```

Example 279 (unknown):
```unknown
from_rna_model
```

Example 280 (unknown):
```unknown
setup_anndata
```

Example 281 (unknown):
```unknown
scvi.train.SaveBestState
```

Example 282 (unknown):
```unknown
scvi.model.PEAKVI
```

Example 283 (unknown):
```unknown
LowLevelPyroTrainingPlan
```

Example 284 (unknown):
```unknown
PyroModelGuideWarmup
```

Example 285 (unknown):
```unknown
scvi.data.cellxgene()
```

Example 286 (unknown):
```unknown
setup_anndata
```

Example 287 (unknown):
```unknown
setup_mudata
```

Example 288 (unknown):
```unknown
add_dna_sequence()
```

Example 289 (unknown):
```unknown
accelerators
```

Example 290 (unknown):
```unknown
LossRecorder
```

Example 291 (unknown):
```unknown
JaxTrainingPlan
```

Example 292 (unknown):
```unknown
global_step
```

Example 293 (unknown):
```unknown
AnnTorchDataset
```

Example 294 (unknown):
```unknown
compute_reconstruction_error()
```

Example 295 (unknown):
```unknown
TrainingPlan
```

Example 296 (unknown):
```unknown
JaxTrainingPlan
```

Example 297 (unknown):
```unknown
LossRecorder
```

Example 298 (unknown):
```unknown
JaxBaseModuleClass
```

Example 299 (unknown):
```unknown
JaxModuleWrapper
```

Example 300 (unknown):
```unknown
JaxModuleWrapper
```

Example 301 (unknown):
```unknown
scvi.external.Tangram
```

Example 302 (unknown):
```unknown
scvi.external.tangram.TangramMapper
```

Example 303 (unknown):
```unknown
LossRecorder
```

Example 304 (unknown):
```unknown
JaxModuleWrapper
```

Example 305 (unknown):
```unknown
torch.inference_mode
```

Example 306 (unknown):
```unknown
register_new_fields()
```

Example 307 (unknown):
```unknown
get_latent_representation()
```

Example 308 (unknown):
```unknown
ml_collections
```

Example 309 (unknown):
```unknown
TrainStateWithState
```

Example 310 (unknown):
```unknown
get_likelihood_parameters()
```

Example 311 (unknown):
```unknown
gene_likelihood != "zinb"
```

Example 312 (unknown):
```unknown
RNASeqMixin
```

Example 313 (unknown):
```unknown
super().__init__()
```

Example 314 (unknown):
```unknown
torch.backends.mps
```

Example 315 (unknown):
```unknown
JaxModuleWrapper
```

Example 316 (unknown):
```unknown
setup_mudata()
```

Example 317 (unknown):
```unknown
AnnDataField
```

Example 318 (unknown):
```unknown
MuDataLayerField
```

Example 319 (unknown):
```unknown
AnnDataField
```

Example 320 (unknown):
```unknown
scvi.data.fields.MuDataWrapper
```

Example 321 (unknown):
```unknown
generative()
```

Example 322 (unknown):
```unknown
Distribution
```

Example 323 (unknown):
```unknown
AmortizedLDAPyroModule
```

Example 324 (unknown):
```unknown
JaxModuleWrapper
```

Example 325 (unknown):
```unknown
BaseModelClass
```

Example 326 (unknown):
```unknown
JaxTrainingPlan
```

Example 327 (unknown):
```unknown
MetricCollection
```

Example 328 (unknown):
```unknown
max_kl_weight
```

Example 329 (unknown):
```unknown
min_kl_weight
```

Example 330 (unknown):
```unknown
TrainingPlan
```

Example 331 (unknown):
```unknown
UnsupervisedTrainingMixin
```

Example 332 (unknown):
```unknown
max_kl_weight
```

Example 333 (unknown):
```unknown
torch.Distribution
```

Example 334 (unknown):
```unknown
compute_and_log_metrics()
```

Example 335 (unknown):
```unknown
MetricCollection
```

Example 336 (unknown):
```unknown
self.compute_and_log_metrics(scvi_loss, self.elbo_train)
```

Example 337 (unknown):
```unknown
self.compute_and_log_metrics(scvi_loss, self.train_metrics, "train")
```

Example 338 (unknown):
```unknown
self.val_metrics
```

Example 339 (unknown):
```unknown
"validation"
```

Example 340 (unknown):
```unknown
get_normalized_expression()
```

Example 341 (unknown):
```unknown
generative()
```

Example 342 (unknown):
```unknown
n_samples>1
```

Example 343 (unknown):
```unknown
inference()
```

Example 344 (unknown):
```unknown
prepare_query_anndata()
```

Example 345 (unknown):
```unknown
load_query_data()
```

Example 346 (unknown):
```unknown
AdversarialTrainingPlan
```

Example 347 (unknown):
```unknown
AdversarialTrainingPlan
```

Example 348 (unknown):
```unknown
loss_kwargs
```

Example 349 (unknown):
```unknown
AdversarialTrainingPlan
```

Example 350 (unknown):
```unknown
SemiSupervisedDataLoader
```

Example 351 (unknown):
```unknown
SemiSupervisedDataSplitter
```

Example 352 (unknown):
```unknown
unlabeled_category
```

Example 353 (unknown):
```unknown
unlabeled_category
```

Example 354 (unknown):
```unknown
AnnDataManager
```

Example 355 (unknown):
```unknown
LabelsWithUnlabeledObsField
```

Example 356 (unknown):
```unknown
self._labeled_indices
```

Example 357 (unknown):
```unknown
load_query_data
```

Example 358 (unknown):
```unknown
load_query_data
```

Example 359 (unknown):
```unknown
prepare_query_data()
```

Example 360 (unknown):
```unknown
neg_log_likelihood_prior
```

Example 361 (unknown):
```unknown
mean_vprior
```

Example 362 (unknown):
```unknown
vamp_prior_p
```

Example 363 (unknown):
```unknown
from_rna_model()
```

Example 364 (unknown):
```unknown
dropout_decoder
```

Example 365 (unknown):
```unknown
convert_legacy_save()
```

Example 366 (unknown):
```unknown
get_likelihood_parameters()
```

Example 367 (unknown):
```unknown
n_samples > 1
```

Example 368 (unknown):
```unknown
dispersion="gene_cell"
```

Example 369 (unknown):
```unknown
PyroTrainingPlan
```

Example 370 (unknown):
```unknown
NotImplementedError
```

Example 371 (unknown):
```unknown
categorical_covariate_keys
```

Example 372 (unknown):
```unknown
scvi.model.SCANVI.load_query_data()
```

Example 373 (unknown):
```unknown
continuous_covariate_keys
```

Example 374 (unknown):
```unknown
scvi.model.SCANVI.classify()
```

Example 375 (unknown):
```unknown
scvi.model.SCANVI.load_query_data()
```

Example 376 (python):
```python
adata_target
```

Example 377 (unknown):
```unknown
AmortizedLDA
```

Example 378 (unknown):
```unknown
scvi.model.base.ArchesMixin.prepare_query_data()
```

Example 379 (python):
```python
prepare_query_data(adata, reference_model)
```

Example 380 (unknown):
```unknown
ArchesMixin
```

Example 381 (unknown):
```unknown
setup_anndata()
```

Example 382 (unknown):
```unknown
scvi.external.SOLO
```

Example 383 (unknown):
```unknown
train_size=0.9
```

Example 384 (unknown):
```unknown
JaxBaseModuleClass
```

Example 385 (unknown):
```unknown
transform_batch
```

Example 386 (unknown):
```unknown
CategoricalJointObsmField
```

Example 387 (unknown):
```unknown
setup_anndata
```

Example 388 (unknown):
```unknown
AnnDataManager
```

Example 389 (unknown):
```unknown
AnnDataManager
```

Example 390 (unknown):
```unknown
AnnDataManager
```

Example 391 (unknown):
```unknown
AnnDataManager
```

Example 392 (unknown):
```unknown
size_factor_key
```

Example 393 (unknown):
```unknown
scvi.model.utils.mde()
```

Example 394 (unknown):
```unknown
scvi.model.JaxSCVI
```

Example 395 (unknown):
```unknown
scvi.module.JaxVAE
```

Example 396 (unknown):
```unknown
run_setup_anndata
```

Example 397 (unknown):
```unknown
setup_anndata
```

Example 398 (unknown):
```unknown
scvi.model._metrics.clustering_scores
```

Example 399 (unknown):
```unknown
unlabeled_category
```

Example 400 (unknown):
```unknown
setup_anndata()
```

Example 401 (unknown):
```unknown
setup_anndata
```

Example 402 (unknown):
```unknown
AnnDataManager
```

Example 403 (unknown):
```unknown
BaseModelClass
```

Example 404 (unknown):
```unknown
scvi._CONSTANTS
```

Example 405 (unknown):
```unknown
scvi.REGISTRY_KEYS
```

Example 406 (unknown):
```unknown
setup_anndata()
```

Example 407 (unknown):
```unknown
setup_anndata()
```

Example 408 (unknown):
```unknown
scvi.data.get_from_registry()
```

Example 409 (unknown):
```unknown
scvi.data.AnnDataManager.get_from_registry()
```

Example 410 (python):
```python
adata["_scvi"]
```

Example 411 (unknown):
```unknown
scvi.data.AnnDataManager.registry
```

Example 412 (unknown):
```unknown
scvi.data.AnnDataManager.data_registry
```

Example 413 (unknown):
```unknown
scvi.data.AnnDataManager.summary_stats
```

Example 414 (python):
```python
adata.obs["categorical_mappings"]
```

Example 415 (unknown):
```unknown
get_state_registry()
```

Example 416 (unknown):
```unknown
register_tensor_from_anndata()
```

Example 417 (unknown):
```unknown
AnnDataField
```

Example 418 (unknown):
```unknown
BaseAnnDataField
```

Example 419 (unknown):
```unknown
setup_anndata()
```

Example 420 (unknown):
```unknown
BaseModelClass()
```

Example 421 (unknown):
```unknown
register_tensor_from_anndata
```

Example 422 (unknown):
```unknown
DocstringProcessor
```

Example 423 (unknown):
```unknown
setup_anndata
```

Example 424 (unknown):
```unknown
RNAStereoscope
```

Example 425 (unknown):
```unknown
verbose=True
```

Example 426 (unknown):
```unknown
setup_anndata
```

Example 427 (unknown):
```unknown
setup_anndata
```

Example 428 (unknown):
```unknown
setup_anndata
```

Example 429 (unknown):
```unknown
seed_everything
```

Example 430 (unknown):
```unknown
PyroSampleMixin
```

Example 431 (unknown):
```unknown
setup_anndata
```

Example 432 (unknown):
```unknown
BaseModelClass
```

Example 433 (unknown):
```unknown
OrderedDict
```

Example 434 (unknown):
```unknown
scvi.model.base.PyroSampleMixin
```

Example 435 (unknown):
```unknown
scvi.model.base.PyroSviTrainMixin
```

Example 436 (unknown):
```unknown
PyroTrainingPlan
```

Example 437 (unknown):
```unknown
"elbo_train"
```

Example 438 (unknown):
```unknown
"elbo_test"
```

Example 439 (unknown):
```unknown
optim_kwargs
```

Example 440 (unknown):
```unknown
n_samples_overall
```

Example 441 (unknown):
```unknown
scvi.external.SOLO.from_scvi_model()
```

Example 442 (unknown):
```unknown
differential_expression()
```

Example 443 (unknown):
```unknown
scvi.dataloaders.DataSplitter
```

Example 444 (unknown):
```unknown
transform_batch
```

Example 445 (unknown):
```unknown
scvi.dataloaders.DataSplitter
```

Example 446 (unknown):
```unknown
TrainRunner
```

Example 447 (unknown):
```unknown
n_obs_training
```

Example 448 (unknown):
```unknown
n_obs_training
```

Example 449 (unknown):
```unknown
scvi.data.read_h5ad(path, backed='r+')
```

Example 450 (unknown):
```unknown
SaveBestState
```

Example 451 (unknown):
```unknown
transfer_anndata_setup
```

Example 452 (unknown):
```unknown
scvi.settings
```

Example 453 (unknown):
```unknown
check_val_every_n_epoch
```

Example 454 (unknown):
```unknown
train_fun_kwargs
```

Example 455 (unknown):
```unknown
plan_kwargs
```

Example 456 (unknown):
```unknown
trainer_kwargs
```

Example 457 (unknown):
```unknown
plan_kwargs
```

Example 458 (unknown):
```unknown
trainer_kwargs
```

Example 459 (unknown):
```unknown
model.to_device()
```

Example 460 (unknown):
```unknown
use_gpu=True
```

Example 461 (unknown):
```unknown
from_scvi_model()
```

Example 462 (unknown):
```unknown
n_epochs_unsupervised
```

Example 463 (unknown):
```unknown
n_epochs_semisupervised
```

Example 464 (unknown):
```unknown
n_samples_per_label
```

Example 465 (unknown):
```unknown
RNAStereoscope
```

Example 466 (unknown):
```unknown
SpatialStereoscope
```

Example 467 (unknown):
```unknown
PyroBaseModuleClass
```

Example 468 (unknown):
```unknown
freeze_classifier
```

Example 469 (unknown):
```unknown
load_query_data()
```

Example 470 (unknown):
```unknown
weight_decay
```

Example 471 (unknown):
```unknown
ClassifierTrainer
```

Example 472 (unknown):
```unknown
encode_covariates
```

Example 473 (unknown):
```unknown
empirical_protein_background_prior
```

Example 474 (unknown):
```unknown
use_observed_lib_size
```

Example 475 (unknown):
```unknown
setup_anndata
```

Example 476 (python):
```python
adata.uns["_scvi"]["protein_names"]
```

Example 477 (python):
```python
adata.uns["scvi_protein_names"]
```

Example 478 (unknown):
```unknown
GeneExpressionDataset
```

Example 479 (unknown):
```unknown
scvi.models
```

Example 480 (unknown):
```unknown
scvi.core.module
```

Example 481 (unknown):
```unknown
DataLoaders
```

Example 482 (unknown):
```unknown
scvi.inference
```

Example 483 (unknown):
```unknown
scvi.core.data_loaders
```

Example 484 (unknown):
```unknown
AnnDataLoader
```

Example 485 (unknown):
```unknown
scvi.core.trainers
```

Example 486 (unknown):
```unknown
AnnDataLoader
```

---
