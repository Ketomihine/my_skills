# Scvitools - Tutorials

**Pages:** 60

---

## Topic Modeling with Amortized LDA

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/amortized_lda.html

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

Example 3 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 4 (unknown):
```unknown
import os
import tempfile

import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

---

## ScBasset: Analyzing scATACseq data

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/atac/scbasset.html

**Contents:**
- ScBasset: Analyzing scATACseq data
- Contents
- ScBasset: Analyzing scATACseq data#
- Loading data and preprocessing#
- Creating and training the model#
- Visualizing and analyzing the latent space#
- Score TF activity#

SCBASSET’s development is still in progress. The current version may not fully reproduce the original implementation’s results.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

Throughout this tutorial, we use sample multiome data from 10X of 10K PBMCs.

We can use scanpy functions to handle, filter, and manipulate the data. In our case, we might want to filter out peaks that are rarely detected, to make the model train faster:

37054 rows × 5 columns

37054 rows × 8 columns

37042 rows × 1344 columns

We can now set up the AnnData object, which will ensure everything the model needs is in place for training.

This is also the stage where we can condition the model on additional covariates, which encourages the model to remove the impact of those covariates from the learned latent space. Our sample data is a single batch, so we won’t demonstrate this directly, but it can be done simply by setting the batch_key argument to the annotation to be used as a batch covariate (must be a valid key in adata.obs) .

We can now create a scBasset model object and train it!

The default max epochs is set to 1000, but in practice scBasset stops early once the model converges, which especially for large datasets (which require fewer epochs to converge, since each epoch includes letting the model view more data).

Here we are using 16 bit precision which uses less memory without sacrificing performance.

We can now use the trained model to visualize, cluster, and analyze the data. We first extract the latent representation from the model, and save it back into our AnnData object:

We can now use scanpy functions to cluster and visualize our latent space:

We will now use the motif injection procedure to infer the activity of human transcription factors using their motifs.

This process involves downloading a library of (1) random dinucleotide shuffled sequences and (2) random sequences with a known motif injected. We infer the accessibility of all the random sequences and all the motif injected sequences in every cell using the SCBASSET model. We then compute the difference in activity for the motif injected sequences and the random sequences. This difference serves as an estimate for the likelihood that a given motif is accessible in each cell, and therefore an estimate of a corresponding transcription factor’s activity.

Any library with sequences of the appropriate size can be used. By default, we provide the human TF motif library used in the scBasset paper. The library is downloaded to a local folder (default: ./scbasset_motifs). Each motif is stored in a specific FASTA file in the {library_path}/shuffled_peaks_motifs subdirectory. To see all available motifs, simply glob the path (e.g. Path("./scbasset_motifs/shuffled_peaks_motifs").glob("*.fasta")).

PoissonVI: Analyzing quantitative scATAC-seq fragment counts

scBasset: Batch correction of scATACseq data

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
import tempfile

import matplotlib.pyplot as plt
import muon
import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 3 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (unknown):
```unknown
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

---

## ResolVI to address noise and biases in spatial transcriptomics

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/spatial/resolVI_tutorial.html

**Contents:**
- ResolVI to address noise and biases in spatial transcriptomics
- Contents
- ResolVI to address noise and biases in spatial transcriptomics#
- Data Loading#
- Train resolVI model#
- Query transfer#

In this tutorial, we go through the steps of training resolVI for correction in cellular-resolved spatial transcriptomics. This addresses erroneous co-expression pattern after cellular segmentation as well as unspecific background in these technologies. We highly recommend to optimize cell segmentation before running resolVI as a better cell segmentation will also yield better downstream results and both steps are complementary.

Plan for this tutorial:

Training an unsupervised and (semi-)supervised resolVI model

Visualizing the latent space

Generating corrected counts and perform DE analysis

For the purposes of this notebook, we will be loading a Xenium dataset of a mouse brain. We will use the left hemisphere for model training and the right hemisphere for transfer mapping. The data was originally labeled using Leiden clustering of an optimized segmentation using the ProSeg algorithm, which is a scalable algorithm for transcriptome-informed segmentation.

We computed a UMAP after transfering labels using the ProSeg segmented dataset and the UMAP serves as ground truth.

We use this dataset to set up a semisupervised and an unsupervised model in resolVI and train these. We split the dataset into right and left hemisphere to demonstrate query mapping.

As in the scANVI notebook, we need to register the AnnData object for use in resolVI. Namely, we can ignore the batch parameter because those cells don’t have much batch effect to begin with as they are derived from a single slice. However, we will give the celltype labels for resolVI to use. Setting up AnnData computes spatial neighbors within each batch. This step might take minutes for very large datasets. It is important that different slices are used as batch covariate.

We use here only 20 epochs to speed up running the tutorial. We would recommend using 100 epochs here.

Now we can predict the cell type labels using the trained model, and get the latent space. ResolVI uses pyro. Pyro stores parameters in a pyro_param_store. It is necessary that only a single model is used at a time, e.g. after query training only the query model is valid and the reference model gets overwritten.

Again, we may visualize the latent space as well as the inferred labels

We can use the trained model to perform differential expression of two groups of cells. We compute here genes differentially expressed between neurons in two distinct layers. This uses a similar test to the scVI DE test. Please keep in mind this test doesn’t test for differences in the mean between two groups but tests for differences between random pairs of single cell.

We can use the trained model to perform differential abundance of cell states in the neighborhood of two groups of cells. We find here that excitatory neurons in thalamus and cortex preferentially colocalize with themselves as well as adjacent layer neurons. This uses a similar test to the scVI DE test.

We can also generate counts that are corrected for counts from neighboring cells wrongly assigned due to missegmentation as well as unspecific background. We use custom parameters for num_samples and and summary_fun to accelerate computation. “px_rate” of model_corrected generates corrected count data. “mixture_proportions” of model_residuals generates the amount of diffusion and background for each cell. Batch steps defines how many batches are accumulated before computing summary statistics. To increase the amount of correction, use lower quantiles instead of median.

We can train the reference model on query data to reannotate this data. We rely on the observation names for non-amortized parameters in resolVI. It is important to make sure cells have unique names between query and reference dataset. We set the cell-type to unknown, so that resolVI needs to predict the celltype leveraging the reference model.

Again, we may visualize the latent space as well as the inferred labels

We can now concatenate the datasets again and find good integration and accurate cell-type information.

Spatial transcriptomics

scVIVA for representing cells and their environment in spatial transcriptomics

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
# Install from GitHub for now
!pip install --quiet scvi-colab
!pip install --quiet decoupler
!pip install --quiet adjustText
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
import os
import tempfile

import decoupler as dc
import matplotlib.pyplot as plt
import numpy as np
import scanpy as sc
import scvi

sc.set_figure_params(figsize=(4, 4))
save_dir = tempfile.TemporaryDirectory()
%config InlineBackend.print_figure_kwargs={'facecolor' : "w"}
%config InlineBackend.figure_format='retina'

scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 3 (unknown):
```unknown
Last run with scvi-tools version: 1.3.0
```

Example 4 (unknown):
```unknown
# Quickly check the correct folder is used.
scvi.__file__
```

---

## Using SHAP values and IntegratedGradients for cell type classification interpretability

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/interpretability.html

**Contents:**
- Using SHAP values and IntegratedGradients for cell type classification interpretability
- Contents
- Using SHAP values and IntegratedGradients for cell type classification interpretability#
- Load data and train scanvi#
- Inspect scanvi training and test performance#
- Integrated Gradients#
- SHAP#

Previously we saw semi-supervised models, like SCANVI being used for tasks like cell type classification, enabling researchers to uncover complex biological patterns. However, as these models become more sophisticated, it is essential to understand not just the predictions they make, but why they make them. This is where interpretability methods like SHAP (SHapley Additive exPlanations) and CAPTUM IntegratedGradients come into play. By providing insights into the influence of individual features on model predictions, these methods help us trust and validate our models in critical biological contexts.

In this tutorial, we’ll explore the significance of interpretability techniques in supervised cell classification using ScanVI, which are now avialble as part of SCVI-Tools.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

In this tutorial we will be using the dataset of peripheral blood mononuclear cells from 10x Genomics, PBMC dataset

Next we will apply the 2 techniques for features interpretability and compare between them

Integrated Gradients is a robust interpretability technique that attributes the output of a model to its input features by calculating the cumulative sum of gradients along a path from a baseline (typically zero or a neutral input) to the actual input. This approach provides a way to measure how each feature contributes to the model’s output in a smooth and consistent manner.

It is availble for any semi supervised model in SCVI-Tools by passing the ig_interpretability=True flag to the predict function.

The method works relatievely fast and we can then plot the gene table with their importnace mean and variance, overall for all cell - types

We can repeat for specific class (‘Dendritic Cells’):

As expected, for a specific class, we can see different important genes, altough S100A4 is still the top contributer

More generally we would like to see a more general view of top genes to contribute to our celltype groups classification.

And we can also show the positive contribution of each gene being aggregated per cell type group

SHAP (SHapley Additive exPlanations) values are a popular interpretability technique based on cooperative game theory. The core idea is to fairly allocate the “credit” for a model’s prediction to each feature, by considering all possible combinations of features and their impact on the prediction. SHAP values are additive, meaning the sum of the SHAP values for all features equals the difference between the model’s output and the average prediction. This method works for any model type, providing a consistent way to explain individual predictions, making it highly versatile and widely applicable. Deep SHAP is an extension of the SHAP method designed specifically for deep learning models, such as the ones in SCVI-Tools. For more information see this

Calcualtion of SHAP for SC data usually takes a lot of time. In SCVI-Tools we are running an approximation of FastSHAP in order to reduce runtime, where we train a shallow surrogate model to imitate the original model prediction and than run the SHAP over the surrogate model. See this

We repeat the same figure plot like the previous case:

And we can see some overlapping genes from the 2 methods for this specific group of cells

As for SCVI-tools v1.3 Work on SHAP is still in progress: please check back in the next release!

Train a scVI model using multiGPU

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch

torch.set_float32_matmul_precision("high")
```

Example 3 (unknown):
```unknown
adata = scvi.data.pbmc_dataset()
adata.layers["counts"] = adata.X.copy()
adata.obs["batch"] = adata.obs["batch"].astype("category")
adata
```

Example 4 (unknown):
```unknown
INFO     File data/gene_info_pbmc.csv already downloaded                                                           
INFO     File data/pbmc_metadata.pickle already downloaded                                                         
INFO     File data/pbmc8k/filtered_gene_bc_matrices.tar.gz already downloaded                                      
INFO     Extracting tar file                                                                                       
INFO     Removing extracted data at data/pbmc8k/filtered_gene_bc_matrices                                          
INFO     File data/pbmc4k/filtered_gene_bc_matrices.tar.gz already downloaded                                      
INFO     Extracting tar file                                                                                       
INFO     Removing extracted data at data/pbmc4k/filtered_gene_bc_matrices
```

---

## Train a scVI model using Census data

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/custom_dl/tiledb.html

**Contents:**
- Train a scVI model using Census data
- Contents
- Train a scVI model using Census data#
- Plan for this tutorial#
- Training the model#
- Generate cell embeddings#
- Analyzing the results#
- SCANVI#
- Compare to regular SCANVI#
- Compute integration metrics#

This notebook demonstrates a scalable approach to training an scVI model on Census data. The scvi-tools library is built around PyTorch Lightning. TileDB-SOMA-ML assists with streaming Census query results to PyTorch in batches, allowing for training datasets larger than available RAM.

Generate cell embeddings

Analyzing the results

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

Let’s start by importing the necessary dependencies.

We’ll now prepare the necessary parameters for running a training pass of the model.

For this notebook, we’ll use a stable version of the Census:

We’ll also do two types of filtering.

For cells, we will apply a filter to only select primary cells, with at least 300 expressed genes (nnz >= 300). For notebook demonstration purposes, we will also apply a tissue filtering so that the training can happen on a laptop. The same approach can be used on datasets much larger than available RAM. (A GPU is recommended, though.)

For genes, we will apply a filter so that only the top highly variable genes (HVG) are included in the training. This is a commonly used dimensionality reduction approach and is recommended on production models as well.

Let’s define a few parameters:

We define the batch to be a multivariate parameters

For HVG, we can use the highly_variable_genes function provided in cellxgene_census, which can compute HVGs in constant memory:

Once we know the id’s of the HVG’s we can select only them using the tiledb query mechanism

We will now introduce a helper class TileDBDataModule to connect SCVI with TileDB-SOMA-ML with PyTorch Lightning. It subclasses LightningDataModule and:

Uses TileDB-SOMA-ML to prepare a DataLoader for the results of a SOMA ExperimentAxisQuery on the Census.

Derives each cell’s scVI batch label as a tuple of obs attributes: dataset_id, donor_id.

Don’t confuse each cell’s label for scVI “batch” integration with a training data “batch” generated by the DataLoader.

Converts the RNA counts and batch labels to a dict of tensors for each training data batch, as scVI expects.

Most parameters to TileDBDataModule are passed through to the tiledbsoma_ml.ExperimentDataset initializer; see that documentation to understand how it can be tuned.

In particular, here are some parameters of interest:

shuffle: shuffles the result cell order, which is often advisable for model training.

batch_size: controls the size (number of cells) in each training data batch, in turn controlling memory usage.

dataloader_kwargs: DataLoader tuning, for example controlling parallelization.

We can now create the scVI model object:

Then, we can invoke the .train method which will start the training loop.

We can now save the trained model. As of the current writing, scvi-tools doesn’t support saving a model that wasn’t generated through an AnnData loader, so we’ll use some custom code:

We will now load the model back and use it to generate cell embeddings (the latent space), which can then be used for further analysis. Loading the model similarly involves some custom code.

We will now generate the cell embeddings for this model, using the get_latent_representation function available in scvi-tools.

We can use another instance of the SCVIDataModule for the forward pass, so we don’t need to load the whole dataset in memory. This will have shuffling disabled to make it easier to join the embeddings later. We also want to restore the list of scVI batch labels from the training data, ensuring our forward pass will map batch labels to tensors in the expected way (although this specific example would work regardless, since it reuses the same query).

To feed the data to get_latent_representation, we operate inference_datamodule as PyTorch Lightning would during training:

We successfully trained the model and generated embeddings using limited memory. Even on the full Census, this has been tested to run with less than 30G of memory.

We will now take a look at the UMAP for the generated embedding. Note that we need to extract the adata out of the census data.

In order to do this, we’ll use scanpy which accepts an AnnData object, so we’ll generate one using the get_anndata utility function:

Add the generated embedding (stored in latent) in the obsm slot of the AnnData object:

We can now generate the neighbors and the UMAP.

lets train the actual adata that we extracted the normal way in order to see the integration

We will repeat the same analysis, but this time with SCANVI model for predicting cell type labels

Extracting Embedding and creaTing UMAPs

Calculate Predictions

As expected SCANVI outperforms the SCVI using the labels data, however as can be seen the regular use of Anndataloader dataloader gives 5% better integration results that the census dataloader

Train a scVI model using Lamin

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
import warnings

import cellxgene_census
import numpy as np
import scanpy as sc
import scvi
import tiledbsoma as soma
from cellxgene_census.experimental.pp import highly_variable_genes
from scvi.dataloaders import TileDBDataModule

warnings.filterwarnings("ignore")
```

Example 3 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection_scanvi
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Integration of CITE-seq and scRNA-seq data

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/cite_scrna_integration_w_totalVI.html

**Contents:**
- Integration of CITE-seq and scRNA-seq data
- Contents
- Integration of CITE-seq and scRNA-seq data#
- Imports and data loading#
- Prepare and run model#
- Analyze outputs#
- Imputed vs denoised correlations#

Here we demonstrate how to integrate CITE-seq and scRNA-seq datasets with totalVI. The same principles here can be used to integrate CITE-seq datasets with different sets of measured proteins.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

Here we focus on two CITE-seq datasets of peripheral blood mononuclear cells from 10x Genomics and used in the totalVI manuscript. We have already filtered these datasets for doublets and low-quality cells and genes.

The quality of totalVI’s protein imputation is somewhat reliant on how well the datasets mix in the latent space. In other words, it’s assumed here the datasets largely share the same cell subpopulations.

Now we hold-out the proteins of the 5k dataset. To do so, we can replace all the values with 0s. We will store the original values to validate after training.

scvi-tools will automatically detect proteins as missing in a certain batch if the protein has 0 counts for each cell in the batch. In other words, to indicate a protein is missing in a certain batch, please set it to 0 for each cell.

Again, we rely on Scanpy.

transform_batch is a powerful parameter. Setting this allows one to predict the expression of cells as if they came from the inputted batch. In this case, we’ve observed protein expression in batch “PBMC10k” (batch categories from original adata object), but we have no protein expression in batch “PBMC5k”. We’d like to take the cells of batch “PBMC5k” and make a counterfactual prediction: “What would the expression look like if my batch “PBMC5k” cells came from batch “PBMC10k”?”

The following is for illustrative purposes. In the code blocks above, we have the denoised protein values for each cell. These values have the expected protein background component removed. However, to compare to the held out protein values, we must include both protein foreground and background. We recommend using the values above for downstream tasks.

We notice that CD15 has a really low correlation (imputation accuracy). Recall that imputation involves a counterfactual query – “what would the protein expression have been for these cells if they came from the PBMC10k dataset?” Thus, any technical issues with proteins in CD15 in PBMC10k will be reflected in the imputed values. It’s the case here that CD15 was not captured as well in the PBMC10k dataset compared to the PBMC5k dataset.

CITE-seq reference mapping with totalVI

Joint analysis of paired and unpaired multiomic data with MultiVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
```python
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotnine as p9
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scipy.stats import pearsonr
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## scBasset: Batch correction of scATACseq data

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/atac/scbasset_batch.html

**Contents:**
- scBasset: Batch correction of scATACseq data
- Contents
- scBasset: Batch correction of scATACseq data#
- Loading the dataset#
- Preprocessing the dataset#
- Setting up and training the model#
- Visualizing the batch-corrected latent space#
- Quantifying integration performance#

SCBASSET’s development is still in progress. The current version may not fully reproduce the original implementation’s results.

In addition to performing representation learning on scATAC-seq data, scBasset can also be used to integrate data across several samples. This tutorial walks through the following:

Preprocessing the dataset with scanpy

Setting up and training the model

Visualizing the batch-corrected latent space with scanpy

Quantifying integration performance with scib-metrics

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

We will use the dataset from Buenrostro et al., 2018 throughout this tutorial, which contains single-cell chromatin accessibility profiles across 10 populations of human hematopoietic cell types.

We see that batch information is stored in adata.obs["batch"]. In this case, batches correspond to different donors.

We also have author-provided cell type labels available.

We now use scanpy to preprocess the data before giving it to the model. In our case, we filter out peaks that are rarely detected (detected in less than 5% of cells) in order to make the model train faster.

Taking a look at adata.var, we see that this dataset has already been processed to include the start and end positions of each peak, as well as the chromosomes on which they are located.

We will use this information to add DNA sequences into adata.varm. This can be performed in-place with scvi.data.add_dna_sequence.

The function adds two new fields into adata.varm: dna_sequence, containing bases for each position, and dna_code, containing bases encoded as integers.

33247 rows × 1344 columns

Now, we are readyto register our data with scvi. We set up our data with the model using setup_anndata, which will ensure everything the model needs is in place for training.

In this stage, we can condition the model on covariates, which encourages the model to remove the impact of those covariates from the learned latent space. Since we are integrating our data across donors, we set the batch_key argument to the key in adata.obs that contains donor information (in our case, just "batch").

Additionally, since scBasset considers training mini-batches across regions rather than observations, we transpose the data prior to giving it to the model. The model also expects binary accessibility data, so we add a new layer with binary information.

We now create the model. We use a non-default argument (l2_reg_cell_embedding), which is designed to aid integration of scATAC-seq data.

After training, we retrieve the integrated latent space and save it into adata.obsm.

Now, we use scanpy to visualize the latent space by first computing the k-nearest-neighbor graph and then computing its TSNE representation with parameters to reproduce the original scBasset tutorial for this dataset.

Here we use the scib-metrics package, which contains scalable implementations of the metrics used in the scIB benchmarking suite. We can use these metrics to assess the quality of the integration.

ScBasset: Analyzing scATACseq data

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
scib-metrics
```

Example 2 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv
```

Example 4 (python):
```python
import tempfile

import matplotlib.pyplot as plt
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scib_metrics.benchmark import Benchmarker

scvi.settings.seed = 0
sc.set_figure_params(figsize=(4, 4), frameon=False)
%config InlineBackend.print_figure_kwargs={'facecolor' : "w"}
%config InlineBackend.figure_format='retina'
```

---

## MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/custom_dl/Tahoe100_mrVI_lamin.html

**Contents:**
- MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader
- Contents
- MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader#
- Get the data#
- Train mrVI with LaminDB#
- Compare results#

MrVI (Multi-resolution Variational Inference) is a model for analyzing multi-sample single-cell RNA-seq data. This tutorial show how to do run MrVI in PyTorch version over the Tahoe100M cells dataset and perform basic analysis, using Lamin custom dataloader.

We start by downloading the model from its hub in order to use its metadata Note that the model is very large therefore it will take time to being download.

In the next part we are creating artifacts from a subset of 1M cells per plate (and 5 plates) from the dataset and unite them to a collection. Artifacts and collections are the ways lamindb interactes with the data. From this point forward we will not use adatas again. The tutorial assumed those files were already ready (see for how to here)

we can now define the batch and data loader which replaces the default AnnDataloder of and use that on MRVI model.

We will initialize the MRVI model with its “pytorch” backend. A JAX backend version can be also be used using backend=”jax”.

We removed the count layer from the adata therefore we cant run PCA like before

We also didnt use the metadata

Train a scVI model using Anncollection dataloader wrapper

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
import gc
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import scvi.hub
import seaborn as sns
import torch
from scvi.dataloaders import MappedCollectionDataModule
from scvi.external import MRVI

run_autotune = False
```

Example 3 (unknown):
```unknown
# import inspect
# print(inspect.getsource(MRVI))
```

Example 4 (unknown):
```unknown
# os.system("lamin init --storage ./lamindb_collection")
import lamindb as ln
# ln.setup.init()
```

---

## Data loading and preparation

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/quick_start/data_loading.html

**Contents:**
- Data loading and preparation
- Contents
- Data loading and preparation#
- Loading data#
  - PBMC3k#
  - PBMC5k#
  - Concatenate the datasets#
- Preprocessing the data#
- Register the data with scvi-tools#
  - Basic case#

Here we walk through the necessary steps to get your data into ready for scvi-tools.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

scvi-tools supports the AnnData data format, which also underlies Scanpy. AnnData is quite similar to other popular single cell objects like that of Seurat and SingleCellExperiment. In particular, it allows cell-level and feature-level metadata to coexist in the same data structure as the molecular counts.

It’s also now possible to automatically convert these R-based objects to AnnData within a Jupyter notebook. See the following tutorial for more information.

scvi-tools has a number of convenience methods for loading data from .csv, .loom, and .h5ad formats. To load outputs from Cell Ranger, please use Scanpy’s reading functionality.

Let us now download an AnnData object (.h5ad format) and load it using scvi-tools.

This is a fairly simple object, it just contains the count data and the ENSEMBL ids for the genes.

As another example, let’s download a dataset from 10x Genomics. This data was obtained from a CITE-seq experiment, so it also contains protein count data.

We load this data using muon, which will load a MuData object containing both the RNA and protein data.

It’s often helpful to give the gene names unique names.

Notice that the resulting AnnData has a batch key in .obs.

It is common to remove outliers, and even perform feature selection before model fitting. We prefer the Scanpy preprocessing module at this stage.

As it is popular to normalize the data for many methods, we can use Scanpy for this; however, it’s important to keep the count information intact for scvi-tools models.

Now we can proceed with common normalization methods.

We can store the normalized values in .raw to keep them safe in the event the anndata gets subsetted feature-wise.

Alternatively, we can create a new MuData object where the normalized data are another “modality”. This workflow is ideal going forward as .raw in AnnData has an akward interface.

We denote axis=-1 when creating the MuData object to denote that both the obs and var axes are aligned across modalities.

Now that we have an AnnData object, we need to alert scvi-tools of all the interesting data in our object. For example, now that we have batches in our AnnData, we can alert the models that we’d like to perform batch correction. Also, because we have the count data in a layer, we can use the layer argument.

Normally, we set up the data right before using a model, thus we would call the setup_anndata method specific to that model. However, we are not using any particular model here since we are just demonstrating data usage and handling in this tutorial. We will use the SCVI model’s setup_anndata method here and in what follows for sake of example.

As PBMC5k is a CITE-seq dataset, we can use scvi-tools to register the protein abundance. Note that totalVI is the only current model that uses the protein abundance. The usage of registered items is model specific.

We have not preprocessed the pbmc5k object, which we do recommend. However, here we show how to setup this object for totalVI.

With CITE-seq data we can use a MuData or AnnData object. In the MuData case we use the modalities argument to specify which modality contains the RNA data and which contains the protein data. The None value of the layers indicates to use .X.

Therefore in the example below, the protein data will come from the "prot" modality’s .X, and likewise the RNA data will come from the "rna" modality’s .X.

After setup_anndata or setup_mudata has been run, the adata object should not be modified. The very next step in the workflow is to initialize and train the model of interest (e.g., scVI, totalVI). If you do modify the adata, it’s ok, just run setup_anndata or setup_mudata again – and then reinitialize the model.

Introduction to scvi-tools

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
setup_mudata
```

Example 2 (unknown):
```unknown
setup_anndata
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

---

## Atlas-level integration of lung data

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/harmonization.html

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

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.


[notice] A new release of pip is available: 25.0.1 -> 25.1.1
[notice] To update, run: pip install --upgrade pip
```

Example 3 (python):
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

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## scVIVA for representing cells and their environment in spatial transcriptomics

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/spatial/scVIVA_tutorial.html

**Contents:**
- scVIVA for representing cells and their environment in spatial transcriptomics
- Contents
- scVIVA for representing cells and their environment in spatial transcriptomics#
- Data loading#
- Train scVIVA model#
- Differential expression analysis#

In this tutorial, we go through the steps of training scVIVA, a deep generative model that leverages both cell-intrinsic and neighboring gene expression profiles to produce stochastic embeddings of cell states as well as normalized gene expression profiles. We show how to obtain informative fine-grained partitions of cells that reflects both their internal state and the surrounding tissue and use the generative model to test hypotheses of differential expression between tissue niches.

Plan for this tutorial:

Training a scVIVA model

Visualizing the latent space

Perform DE analysis across niches

In this tutorial we load a human breast cancer section, generated with 10X Xenium. The cell segmentation originally performed on this data resulted in many erroneously assigned transcripts and therefore re-segmented the cells using the ProSeg algorithm, which is a scalable algorithm for transcriptome-informed segmentation.

The authors identified distinct tumor domains in this specimen, corresponding to in situ ductal carcinoma (DCIS) and invasive tumor:

We first define the neighborhood of each cell using a k-nn graph. We set \(k=20\). Then, the environment features are defined in two ways - the first is the cell-type composition of its cellular neighborhood. The second is the average gene expression state of neighboring cells, with a separate profile for each of the present cell types. These cell-intrinsic gene expression states can be learned with a spatially unaware model such as scANVI, or with resolVI.

Here we assume that scANVI has already been trained on the data, and that the embeddings are stored in the AnnData object. We refer to the scANVI tutorial for training the model.

Environment features computations occur in the preprocessing_anndata method, that adds the relevant keys to the AnnData object.

Then, as in all scvi-tools model, we need to register the AnnData.

We instantiate a scVIVA model:

We can plot the training curves:

Let’s plot for instance the validation ELBO, niche composition and state losses:

After training the model, we can compute and store the latent space:

We may visualize the latent space in UMAP coordinates, coloring by cell type.

We now use the generative model to test hypotheses of differential expression between the niches. We’ll focus on endothelial cells.

We perform coarse Leiden clustering on the endothelial latent space, in a bid to find spatially confined populations of endothelial cells.

We focus on clusters 0 and 1, which are located in the stromal and tumor regions, respectively. We then perform differential expression analysis between these two clusters.

We now run the differential expression function, between the cell groups \(\textit{G1}=tumor~endothelial\) and \(\textit{G2}=stromal~endothelial\). We first set the number of nearest neighbors to compute the non-endothelial neighbors of \(\textit{G1}\) and \(\textit{G2}\), called \(\textit{N1}\) and \(\textit{N2}\), respectively.

Setting niche_mode=True, we compute 4 different DE tests: \(\{\textit{G1}~vs~\textit{G2}\}\), \(\{\textit{G1}~vs~\textit{N1}\}\), \(\{\textit{N1}~vs~\textit{G2}\}\) and \(\{\textit{N1}~vs~\textit{N2}\}\) (in this order). We set a test-specific treshold for significant log-fold change DELTA.

Other parameters include the number of samples to draw from the posterior N_SAMPLES_DE, PSEUDOCOUNTS for stability and FDR for the FDR correction. More details can be found in Boyeau et al. PNAS 2023.

Let’s analysize the DE test: \(\textit{G1}=tumor~endothelial\) vs \(\textit{G2}=stromal~endothelial\). The DE function returns a Dataclass object DE_1_0.

We can access the Gaussian process classifier properties with the gpc attribute:

The \(\textit{G1}\) vs \(\textit{G2}\) differential expression results are stored in the g1_g2 attribute:

313 rows × 23 columns

Where the probability of true DE according to the Gaussian process classifier is stored in the proba_de_g1_n1 column:

We may also access the other tests results in the same way: DE_1_0.g1_n1, DE_1_0.n1_g2 and DE_1_0.n1_n2.

We can then filter genes to upregulated genes, i.e. such that the median Log-Fold Change over the samples is positive, and the proba_de (ratio of LFC greater than the defined delta treshold over the total number of posterior samples) is greater than a given filter - here we set it to 0.8.

We then display the results: median Log-Fold Change (LFC) of upregulated genes in \(\textit{G1}\) vs \(\textit{G2}\) displayed on the x-axis, while we compare differential expression computed between \(\textit{N1}\) and \(\textit{G2}\) on the y-axis.

Genes are colored by their marker label (yellow=significantly upregulated in \(\textit{G1}\) vs \(\textit{N1}\), green otherwise).

We also display the classifier decision boundary (the predicted probability of being in the yellow class).

You can select the marker genes (positive class for the classifier, yellow in the plot):

We can also check the predicted class probabilities of the Gaussian process classifier:

Then we can further filter the confident gene list, by setting a treshold on the classifier predictions - for instance 0.9:

Finally, we can plot spatial maps of the selected genes. We first compute global percentiles of the gene expression values to set an upper bound for the color scale.

We display ESM1, KDR, SNAI1, critical genes for angiogenesis in invasive cancer. We aslo display FOXA1, that is both upregulated in \(\textit{G1}\) and \(\textit{N1}\), to show how our procedure can filter such genes.

We first plot these genes in endothelial cells:

Then in all cells but endothelial:

ResolVI to address noise and biases in spatial transcriptomics

Multi-resolution deconvolution of spatial transcriptomics

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
%load_ext autoreload
%autoreload 2
```

Example 2 (python):
```python
# Install from GitHub for now
!pip install --quiet scvi-colab
!pip install --quiet adjustText
from scvi_colab import install

install()
```

Example 3 (python):
```python
import os
import random
import tempfile

import numpy as np  # type: ignore
import scanpy as sc  # type: ignore
import scvi  # type: ignore
import torch  # type: ignore
from rich import print  # type: ignore

sc.set_figure_params(figsize=(4, 4))
save_dir = tempfile.TemporaryDirectory()
%config InlineBackend.print_figure_kwargs={'facecolor' : "w"}
%config InlineBackend.figure_format='retina'

scvi.settings.seed = 0
random.seed(42)
np.random.seed(42)
torch.manual_seed(42)
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (unknown):
```unknown
# Quickly check the correct folder is used.
scvi.__file__
```

---

## Constructing a probabilistic module

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/dev/module_user_guide.html

**Contents:**
- Constructing a probabilistic module
- Contents
- Constructing a probabilistic module#
- A simpler scVI model and its inference recipe#
  - The generative model#
  - The inference mechanism#
- Drafting the inner components (neural nets)#
- Crafting the Module in vanilla PyTorch#
- Crafting the Module in Pyro#

In our previous tutorial, we went over the principle of a dataloader, and how scvi-tools interacts natively with AnnData. In this tutorial, we will go in further details towards the creation of a novel statistical method for single-cell omics data. The gist of a method is essentially summarized in two components:

A generative model, that aims at efficiently mimicking the underlying data distribution. Ideally, a generative model fits the data well, while making use of informative and interpretable latent variables that summarize certain aspects of the data. For example, scVI aims at summarizing the biological signal of the gene expression \(x_{n}\) of a cell \(n\) into a latent variable \(z_n\) that represents cell-specific transcriptomic states.

An inference method, that aims at “guessing” the latent variables (and/or the parameters of the model), based on the data.

scvi-tools proposes two different backends for the developement of such probabilistic programs, both being built on top of PyTorch Lightning:

A vanilla PyTorch interface, on which most of the models are implemented. We expect this interface to be useful when the objective function (likelihood or evidence lower bound) may be easily written in PyTorch, or when ad-hoc stochastic variational inference procedures are needed.

A Pyro interface, which we expect to be useful when working with large hierarchical Bayesian models or when the inference used relies on a clear algorithmic recipe (ADVI, VAEs).

In this tutorial, we shall present how to create a new Module to reimplement a simple version of scVI from scratch. We will proceed as follow:

Brief introduction to the scVI model and its inference recipe

Drafting the inner components (neural nets and likelihood functions)

Crafting the Module in vanilla PyTorch

Crafting the Module in Pyro

We work here with a simpler version of scVI to highlight how easy it is to craft new modules inside of scvi-tools.

be a latent random vector representing the transcriptomic state of cell \(n\), tyipically low-dimensional (e.g., dimension 10). Let \(l_{n}\) be the number of captured unique molecule identifier in cell \(n\), that we assume to be an observed random variable. The gene expression of a gene \(g\) in a cell \(n\), \(x_{ng}\) is obtained as:

where \(f\) is a function mapping the latent space to the simplex of the gene expression space. \(\theta_g\) is a positive parameter to be learned: the dispersion parameter of the negative binomial distribution.

The scvi-tools codebase is expected to work with many different inference mecanisms (e.g., AEVB, VI, EM, MAP, MLE, etc.). In this precise tutorial, we focus on auto-encoding variational Bayes. AEVB is part of the family of variational inference recipes, in which one seeks to maximize a lower-bound of the likelihood (when the likelihood itself is intractable).

In our case, we aim at finding the parameters \(\Theta = \{\theta, f\}\) that maximize the log-likelihood of the data \(\log p_\Theta(x)\) (we identify the function \(f\) to its parameters). As the likelihood is intractable, we optimize instead a lower-bound:

in which the distribution \(q(z \mid x)\) is named the variational distribution.

There are two important things to mention. First, we must specify a parameterization for the variational distribution. In AEVB, \(q(z \mid x)\) is specified via a pair of neural networks:

Second, optimizing the lower bound cannot be done in closed-form. Instead, gradients are approximated by sampling from the variational distribution using the reparameterization trick.

A great advantage of the Pyro API is that only the specification of the parameterization of the inference networks is required (this is called the guide), while our vanilla pytorch API requires the implementation of the reparameterization trick, as well as the evidence lower bound.

Great, now let’s start coding!

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

We aim here at creating all the elementary stochastic computation units needed to describe the generative model, as well as performing inference. We will then craft those units together into a Module (either in vanilla Pytorch or in Pyro).

Our model includes one neural network, that we will refer to as the decoder. Our inference recipe includes two neural networks (the encoders). Because each neural network will have a specific output non-linearity to handle the different cases, we will create a generic class. The class inherits from the torch.nn.Module class so that it’s parameters are automatically optimized during inference.

We can instantiate and immediately test out this elementary unit, that may be used for any of the three neural networks needed for our implementation.

All of our vanilla Pytorch modules inherit from the BaseModuleClass, and must implement the following methods:

_get_generative_input(): selecting the registered tensors from the AnnData, as well as the latent variables (from inference) used in the model

generative(): mapping the generative inputs to the parameters of the data likelihood function

_get_inference_input(): selecting the registered tensors from the AnnData used in the inference

inference(): mapping the inference inputs to the parameters of the variational distribution

loss(): the log-likelihood or its lower bound

sample() [Optional]: this signature may be used to sample new datapoints (prior predictive or posterior predictive), outside of this tutorial’s topic

The BaseModuleClass has already implemented a .forward() method that will be used by the Trainer. The schematic of the method is as follows:

Get the tensors for inference, and feed them through the inference method to recover the latent variables

Get the tensors used for describing the generative model, and feed the through the generative method to recover the parameters of the data likelihood

Evaluate the data fit in the loss method.

The Trainer then calculates the gradients of the loss with respect to the model and the inference parameters to update them.

You’ll notice that the return type of the loss method is LossOutput, which is a dataclass that contains the loss and the tensors that are used to calculate the loss. While we define keys that are generally used for AEVB (the reconstruction loss and KL divergence), additional loss terms can be added with the extra_metrics key.

The Pyro Module has less code, as it is not needed to write the evidence lower bound. Still, one must implement the following to inherit from our PyroModuleClass:

A static method _get_fn_args_from_batch(): a function that extracts the necessary tensors to be sent to the generative model and the inference (called a guide in Pyro). In the Pyro case, both functions must have the same signature.

A model() method: that simulates the data generating process using the Pyro syntax.

A guide() method: that explicitly tells Pyro how to perform inference. Pyro has some automatic guides in the context of ADVI, but for AEVB we will write our own guide with neural networks.

Let’s sum up what we learned:

How does the Module work in scvi-tools

How is Pyro integrated into scvi-tools

In the next tutorial, you will learn how to train these modules, by wrapping them into a Model!

Data handling in scvi-tools

Constructing a high-level model

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
```python
import tempfile
from typing import Literal

import pyro
import pyro.distributions as dist
import scvi
import torch
from scvi import REGISTRY_KEYS
from scvi.module.base import (
    BaseModuleClass,
    LossOutput,
    PyroBaseModuleClass,
    auto_move_data,
)
from torch.distributions import NegativeBinomial, Normal
from torch.distributions import kl_divergence as kl
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Integration of scRNA-seq data with substantial batch effects using sysVI

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/sysVI.html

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

Example 4 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
```

---

## PoissonVI: Analyzing quantitative scATAC-seq fragment counts

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/atac/PoissonVI.html

**Contents:**
- PoissonVI: Analyzing quantitative scATAC-seq fragment counts
- Contents
- PoissonVI: Analyzing quantitative scATAC-seq fragment counts#
- Download and preprocess data#
- Set up, train, save, and load the model#
- Visualizing and analyzing the latent space#
- Differential accessibility#

PoissonVI is used for analyzing scATAC-seq data using quantitative fragment counts. This tutorial walks through how to read, set-up and train the model, accessing and visualizing the latent space, and differential accessibility. We use the 5kPBMC sample dataset from 10x but these steps can be easily adjusted for other datasets.

If you use PoissonVI, please consider citing:

Martens, L. D., Fischer, D. S., Yépez, V. A., Theis, F. J., & Gagneur, J. (2023). Modeling fragment counts improves single-cell ATAC-seq analysis. Nature Methods.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

First we need to download the sample data - we will use the pooch package to do this.

For general pre-processing for various datatypes used by scvi-tools models, see the preprocessing tutorial.

PoissonVI expects as input an AnnData object with a cell-by-region matrix. There are various pipelines that handle preprocessing of scATAC-seq to obtain this matrix from the sequencing data. If the data was generated by 10x genomics, this matrix is among the standard outputs of CellRanger. Other pipelines, like SnapATAC and ArchR, also generate similar matrices.

In each of these approaches, a read count matrix is generated which has more even counts than uneven counts. Due to this, the matrix can not easily be modeled with a standard count distribution. As an alternative, we recommend modeling the fragment counts, which are monotonic decreasing. We suggest a straightforward method to convert read counts to fragment counts: round the read counts to the nearest even count and divide by two- which in most cases is very close to the true fragment counts. If you do not want to use the approximation, counting fragments overlapping a peak can be achieved using methods such as the FeatureMatrix function in Signac, which specifically counts fragments.

In the case of 10x data, scvi has a special reader function scvi.data.read_10x_atac that reads the files and creates an AnnData object, demonstrated below.

Throughout this tutorial, we use sample scATACseq data from 10X of 5K PBMCs.

A rapid method for discerning whether a count matrix contains read counts or fragment counts involves a simple count of ones and twos within the matrix. If we have a read count matrix, we expect a higher number of even counts, resulting in a higher frequency of twos compared to ones.

We can see that we have more twos than ones, which means that we have a read count matrix. In this tutorial, we will use the described approximation to convert them to fragment counts using the scvi.data.reads_to_fragments which will store the fragment counts in adata.layers['fragments']

If we test again the number of ones and twos for the fragment count layer, we see that we do have more ones that twos:

We can use Scanpy to further handle, filter, and manipulate the data. In our case, we might want to filter out peaks that are rarely detected, to make the model train faster:

We can now set up the AnnData object with PoissonVI, which will ensure everything the model needs is in place for training.

This is also the stage where we can condition the model on additional covariates, which encourages the model to remove the impact of those covariates from the learned latent space. Our sample data is a single batch, so we won’t demonstrate this directly, but it can be done simply by setting the batch_key argument to the annotation to be used as a batch covariate (must be a valid key in adata.obs). As the count layer, we will choose the fragments layer which contains our converted counts.

We can now create a PoissonVI model object and train it!

The default max_epochs is set to 500, but in practice PoissonVI stops early once the model converges (we quantify convergence with the model’s validation reconstruction loss). This is especially the case for larger datasets, which require fewer training epochs to converge since each epoch lets the model view more data.

This means that the estimated training runtime is usually an overestimate of the actual runtime. For the data used in this tutorial, it typically converges with around half of max_epochs!

Since training a model can take a while, we recommend saving the trained model after training, just in case.

We can then load the model later, which require providing an AnnData object that is structured similarly to the one used for training (or, in most cases, the same one):

We can now use the trained model to visualize, cluster, and analyze the data. We first extract the latent representation from the model, and save it back into our AnnData object:

We can now use Scanpy to cluster and visualize our latent space:

Finally, we can use PoissonVI to identify regions that are differentially accessible. There are many different ways to run this analysis, but the simplest is comparing one cluster against all others, or comparing two clusters to each other. In this case we’ll be looking for marker-regions, so we’ll mostly want a one-sided test (the significant regions will only be the ones preferentially accessible in our target cluster).

If the data includes multiple batches, we encourage setting batch_correction=True so the model will sample from multiple batches when computing the differential signal.

We will filter the results for peaks that are accessible in the cluster by filtering for peaks that are at least present in 5% of the cells in the cluster (emp_prob1 > 0.05).

We can visualize the marker peaks of cluster 3:

PeakVI: Analyzing scATACseq data

ScBasset: Analyzing scATACseq data

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
```python
import os
import tempfile
from pathlib import Path

import pooch
import scanpy as sc
import scvi
import torch
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Linearly decoded VAE

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/linear_decoder.html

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

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (unknown):
```unknown
import os
import tempfile

import matplotlib.pyplot as plt
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Minification

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/minification.html

**Contents:**
- Minification
- Contents
- Minification#
- Get the data and model#
- Minify#
- Save and load#
- Support#

Minification refers to the process of reducing the amount of content in your dataset in a smart way. This can be useful for various sorts of reasons and there can be different ways you might want to do this (we call these minification types). Currently, the only type of minification we support is one where we replace the count data with the parameters of the latent posterior distribution, estimated by a trained model. We will focus this tutorial on this type of minification.

There are multiple motivations for minifying the data in this way:

The data is more compact, so it takes up less space on disk and in memory.

Data transfer (share, upload, download) is more smooth owing to the smaller data size.

By using the latent posterior parameters, we can skip the encoder network and save on computation time.

The reason why this is that most post-training routines for scvi-tools models do not in fact require the full counts. Once your model is trained, you essentially only need the model weights and the pre-computed embeddings to carry out analyses. There are certain exceptions to this, but those routines will alert you if you try to call them with a minified dataset.

Moreover, you can actually use the latent posterior and the decoder network to estimate the original counts! This is of course not the exact same thing as using your actual full counts, but we can show that it is a good approximation using posterior predictive metrics (paper link tbd).

Let’s now see how to minify a dataset and use the corresponding model.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

Here we use the data and pre-trained model obtained from running this scvi-tools tutorial.

The dataset used is a subset of the heart cell atlas dataset: Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., … & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472.

Let’s train the model as usual. Also save the model and data on disk as we’ll need them later.

Note that, as expected, “Model’s adata is minified” is False.

Notice that in addition to adata.X, we also have a layer (counts) and a raw attribute.

Let’s also save a reference to model.adata. We’ll see later that this remains unchanged because minification is not an inplace procedure.

To minify the data, all we need to do is:

get the latent representation and store it in the adata

call model.minify_adata()

As expected, “Model’s adata is minified” is now True. Also, we can check the model’s minified_data_type:

Let’s check out the data now:

First, let’s check that the original adata was not modified (minification is not inplace):

Next, we see that we still have the same number of obs and vars: 18641 × 1200. This seems strange! Didn’t we say we minized the data? We did. The way we did that is we “emptied” the contents of adata.X, adata.layers["counts"], and adata.raw. Instead, we cached the much smaller latent posterior parameters in adata.obsm["_scvi_latent_qzm"] and adata.obsm["_scvi_latent_qzv"]. Let’s double check that:

Everything else is the same, all the other metadata is there.

But is the data really smaller now? Let’s check:

We also see a a new uns key called _scvi_adata_minify_type. This specifies the type of minification. It’s the same as model.minified_data_type. In fact this is a quick way to tell if your data is minified. We also expose a utility function to check that quickly.

Last but not least, you might have noticed that there is a new obs columns called _scvi_observed_lib_size. We add the pre-computed per-cell library sizes to this column and use it during inference, because the minified data is deprived of the full counts.

Another claim we made earlier is that analysis functions are faster if you use the minified data. Let’s time how much they take. Here we’ll look at the get_likelihood_parameters method.

Time savings are not very sharp in the case of this dataset, but there are some marginal savings regardless.

Just like a regular model, you can save the model and its minified data, and load them back in:

Next, let’s load the model with a non-minified data.

So if you want to “undo” the minification procedure, so to speak, you can always load your model with the non-minified data (if you still have it), or any other non-minified data for that matter, as long as it’s compatible with the model of course.

Last but not least, let’s see what happens if we try to load a model whose adata was not minified, with a dataset that is minified:

As we see, this is not allowed. This is because when you try to load a model with another dataset, we try to validate that dataset against the model’s registry. In this case, the data is not compatible with the model registry because it has attributes pertaining to minification, which this model is not aware of.

Minification is not supported for all models yet. A model supports this functionality if and only if it inherits from the BaseMinifiedModeModelClass class. A model that does not support this:

does not have a minify_adata() method

cannot be loaded with a minified data. If you try to do this you will see this error: “The MyModel model currently does not support minified data.”

To support minification for your own model, inherit your model class from the BaseMinifiedModeModelClass and your module class from the BaseMinifiedModeModuleClass.

Model hyperparameter tuning with scVI

Using SHAP values and IntegratedGradients for cell type classification interpretability

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (unknown):
```unknown
import os
import tempfile

import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## MrVI analysis over Tahoe100M cells dataset

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/Tahoe100_mrVI.html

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

Example 3 (unknown):
```unknown
# import inspect
# print(inspect.getsource(MRVI))
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## scvi.module.base.BaseModuleClass

**URL:** https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html

**Contents:**
- scvi.module.base.BaseModuleClass
- Contents
- scvi.module.base.BaseModuleClass#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Abstract class for scvi-tools modules.

See further usage examples in the following tutorials:

Constructing a probabilistic module

forward(tensors[, ...])

Forward pass through the network.

generative(*args, **kwargs)

Run the generative model.

inference(*args, **kwargs)

Run the recognition model.

loss(*args, **kwargs)

Compute the loss for a minibatch of data.

on_load(model, **kwargs)

Callback function run in load().

sample(*args, **kwargs)

Generate samples from the learned model.

Forward pass through the network.

tensors – tensors to pass through

get_inference_input_kwargs (dict | None (default: None)) – Keyword args for _get_inference_input()

get_generative_input_kwargs (dict | None (default: None)) – Keyword args for _get_generative_input()

inference_kwargs (dict | None (default: None)) – Keyword args for inference()

generative_kwargs (dict | None (default: None)) – Keyword args for generative()

loss_kwargs (dict | None (default: None)) – Keyword args for loss()

compute_loss (default: True) – Whether to compute loss on forward pass. This adds another return value.

tuple[Tensor, Tensor] | tuple[Tensor, Tensor, LossOutput]

Run the generative model.

This function should return the parameters associated with the likelihood of the data. This is typically written as \(p(x|z)\).

This function should return a dictionary with str keys and Tensor values.

dict[str, Tensor | Distribution]

Run the recognition model.

In the case of variational inference, this function will perform steps related to computing variational distribution parameters. In a VAE, this will involve running data through encoder networks.

This function should return a dictionary with str keys and Tensor values.

dict[str, Tensor | Distribution]

Compute the loss for a minibatch of data.

This function uses the outputs of the inference and generative functions to compute a loss. This many optionally include other penalty terms, which should be computed here.

This function should return an object of type LossOutput.

Callback function run in load().

Generate samples from the learned model.

scvi.external.sysvi.SysVAE

scvi.module.base.BaseMinifiedModeModuleClass

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
BaseModuleClass
```

Example 2 (unknown):
```unknown
BaseModuleClass.device
```

Example 3 (unknown):
```unknown
BaseModuleClass.training
```

Example 4 (unknown):
```unknown
BaseModuleClass.forward()
```

---

## Benchmarking the scANVI fix

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/scanvi_fix.html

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

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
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

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version", scvi.__version__)
```

---

## Data handling in scvi-tools

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/dev/data_tutorial.html

**Contents:**
- Data handling in scvi-tools
- Contents
- Data handling in scvi-tools#
- Recording AnnData state with object registration#
  - Data Registry#
  - State Registries#
  - Summary Stats#
- AnnDataManager and AnnDataFields#
- DataLoaders#
  - Using the DataLoader#

In this tutorial we will cover how data is handled in scvi-tools.

Introduction to the registry comprised of data_registry, state_registry, and summary_stats.

Explanation of AnnDataField classes and how they populate the registry via the AnnDataManager.

Data loading with AnnDataLoader() outside of scvi-tools models.

Writing a setup_anndata() function for an scvi-tools model.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

Scvi-tools knows what subset of AnnData to load into models during training/inference via a data registration process handled by setup_anndata().

This setup process is orchestrated by an AnnDataManager object which wraps the AnnData object and creates a corresponding registry.

In this section we enumerate the fields in the registry object. The registry takes the form of a nested dictionary and is stored as an instance variable of an AnnDataManager object, adata_manager.registry.

The top level of the registry contains the following keys:

scvi_version keeps track of the version of scvi-tools used to setup the AnnData Object.

model_name and setup_args keep track of the model and arguments used to run setup_anndata(). These fields are optional, since the AnnDataManager can also be created outside of a setup_anndata() function.

field_registries is dictionary which maps registry keys (e.g. batch, labels) to additional field-specific information.

Within each field registry, there the following three keys:

data_registry contains the location of data to load. This is what is used by the DataLoaders to iterate over the AnnData.

state_registry contains any state (e.g. categorical mappings for batch) relevant to the field during register_field().

summary_stats contains summary statistics relevant to the field.

Here we construct an AnnDataManager and create a registry via register_fields. In the next section, we will breakdown how the registry is populated as a function of the AnnDataFields. We can visualize the contents of the registry via the function view_registry().

The above summary incorporates all three of the components making up each field registry as mentioned before.

First, lets turn our attention to the data_registry.

This is used by the AnnDataLoader during training to

Access the correct “slots” of AnnData

Minibatch the data, while optionally densifying sparse-formatted data

Each key of the data_registry is the name of tensor and is used to retreive the data from the dataloader output.

All the data registered via register_fields() have registry keys associated with them, as defined in the AnnDataField class.

The value of each key in the data_registry is a dictionary with two keys: attr_name and attr_key.

attr_name is the attribute of adata to load data from eg. obs, obsm, layers.

attr_key is the key of the attribute to access the data.

For example, based off the following data_registry, batch information is loaded from adata.obs['_scvi_batch'] and will be accessible via batch.

While the data registry dictionary is stored within the registry, the AnnDataManager provides a helper method, adata_manager.data_registry, which coalesces the full data registry across each of the fields. This helper method additionally wraps the dictionary in a custom attrdict class which allows dictionary access via dot notation (e.g. data_registry.batch.attr_name).

During the data registration process, we also keep track of additional information from the registration process, necessary for model initialization or downstream functionality. For example, for the batch field, scvi-tools keeps track of the location of the original data as well as the categorical to integer mappings.

The batch state registry holds the following two keys:

original_key is the original key passed in by the user to load the data.

categorical_mapping is the categorical to integer mapping of the data. The index of the category is its corresponding integer representation.

We can access a state registry via the function AnnDataManager.get_state_registry() which takes a registry key.

Lastly, we have the summary stats dictionary which is a dictionary meant to store summary statistics frequently used in models, to avoid redundancy and for summarization in view_registry(). Like the other two components, the AnnDataManager has a helper method in the form of the property adata_manager.summary_stats.

Now that we have gone over the registered state of an AnnDataManager, we can go over how the underlying logic is organized.

While the AnnDataManager provides the main interface to the data registration components, the logic specific to each field is encapsulated in AnnDataField classes (any child class of BaseAnnDataField).

An AnnDataField class contains four main functions to be implemented:

register_field sets up the relevant field on the AnnData object and returns the state registry for this field.

validate_field is a function called before register_field. E.g. checks if the data field is present on the AnnData object.

transfer_field is a function similar to register_field, but additionally takes a source state_registry which can modify the behavior of registration. E.g. for categorical fields we may want to maintain the source categories and append any additional categories on the target AnnData object for downstream transfer learning.

get_summary_stats is a function that takes a state_registry and outputs the summary stat dictionary. Note, this means the summary statistics must be a function of what is stored in state_registry.

Together, the set of AnnDataFields produces the registry detailed in part 1.

Notice how in this case the batch field’s register_field() function adds an additional .obs field that stores an encoded version of the adata.obs['batch'] column. The categorical mapping array order corresponds to the integer encoding of the category.

Adding data inplace to an AnnData object should be done with care. Most fields do not add any data; however, for categorical data it is faster to encode the categories inplace instead of on-the-fly during data loading.

adata_manager.transfer_fields() can be used to produce a new AnnDataManager for a target AnnData object that follows the same structure as the original AnnData. This can be useful in models that are trained with an AnnData object, then used to make predictions on new query data. Under the hood, this calls the transfer_field() function of each field in the AnnDataManager.

In the example below, we try to transfer the batch field onto a new AnnData object with an extra batch category. In this case, the CategoricalObsField.transfer_field() function is parameterized with a extend_categories kwarg which, when True, will extend the batch category set as necessary. If marked extend_categories=False, transfer_field() will raise an error, which may be desired behavior in cases where we want to ensure that query data does not contain any batch categories missing from the train data.

AnnDataLoader is the base dataloader for scvi-tools. In this section we show how the data registered is loaded by AnnDataLoader.

Parameters of AnnDataLoader:

adata_manager: AnnDataManager object to load data from.

shuffle: if True will shuffle the data beforehand.

indices: can provide a subset of indices to load from (Useful when doing train/test splits).

data_and_attributes: a dictionary where the key corresponds to its key in the data_registry and the value is the numpy data type. By default, all data is passed to the model as np.float32.

data_loader_kwargs: additional arguments from torch.utils.data.DataLoader.

First, we construct an AnnDataLoader and get the first batch. Then we will enumerate all the values in the batch. The variable data_batch contains the first batch of data. It is a dictionary whose values are the tensors registered in the previous section via register_fields().

Notice that the keys in data_batch are the same as the keys in the data_registry.

If we look at the labels for the first batch from the data loader, it corresponds to the labels of the first 10 cells of our AnnData.

By default, all the data loaded in scvi-tools is np.float32. If you wish to load as a different datatype, you can pass in a dictionary where the key corresponds to a key in the data registry and the value is the datatype.

In the following snippet, we load some continuous data as np.float64 and integer data as np.long32.

To specify the datatype of each key, we can use the data_and_attributes parameter of AnnDataLoader. Here we make make X an np.long and our cat_covs an np.float64, but keep everything else as np.float32.

Finally, if the data_and_attributes parameter is used, it will only load the keys of the passed in dictionary. For example, if the only key in the dictionary passed in to data_and_attributes is X, the data loader will only load X.

Below we demonstrate a toy use case where we can take advantage of the AnnDataLoader to minibatch data from our AnnData object into a model. In this example, we train a simple linear regression model.

The DataLoader will not move data to a device (e.g., GPU). This is the responsibility of the user. Alternatively, frameworks like PyTorch Lightning will do this autmoatically for users.

Scvi-tools models produce an AnnDataManager instance in the setup_anndata() function for the purpose of data registration.

setup_anndata() is used to setup data fields specific to each model.

Here we will go over the parameters of one instance of a setup_anndata() method, scvi.model.SCVI.setup_anndata():

adata is the input AnnData object.

layer is the key in adata.layers to use for the input data matrix. By default, this is None and the input data matrix will be pulled from adata.X.

batch_key is the key in adata.obs for batch information. If this is None, will assume that all the data is the same batch.

labels_key is the key in adata.obs for label information. If this is None, will assume that all the data has the same label.

size_factor_key is the key in adata.obs that optionally stores size factors for computing the likelihood. If this is None, the library size is used to compute the size factor.

categorical_covariate_keys is a list of keys in adata.obs for categorical covariates.

continuous_covariate_key is a list of keys in adata.obs for continuous covariates.

For all categorical data (batch, labels, categorical covariates), scvi will automatically compute a mapping from values to integers. Eg. ['a','b','c','a'] will become [0,1,2,0].

For data fields registered with scvi.model.SCVI.setup_anndata(), scvi will copy the data to a seperate field in the anndata.

batch_key is copied to scvi.obs['_scvi_batch'] with its integer encoding

labels_key is copied to scvi.obs['_scvi_labels'] with its integer encoding

keys in categorical_covariate_keys are concatenated and saved as a pandas DataFrame and stored in adata.obsm['_scvi_extra_categorical_covs'] with its integer encoding.

keys in continuous_covariate_keys are concatenated and saved as a pandas DataFrame and stored in adata.obsm['_scvi_extra_continuous_covs']

In the following code, we first format an example AnnData Object to setup for scvi-tools, then call scvi.model.SCVI.setup_anndata() to register all the tensors we want to load to the model during training. For our example AnnData Object, we build off the synthetic_iid() dataset, copy X to a layer, and add continuous and categorical covariates to the AnnData.

Under the hood, this method creates an AnnDataManager instance and stores it in a model-specific manager store until a model is initialized with the same AnnData object. We can visualize the resulting registry via view_anndata_setup(). This calls view_registry() under the hood.

Each model defines a set of appropriate AnnDataFields and orchestrates calls to these functions and stores the resulting registry as an instance variable. As mentioned before, the AnnDataManager is constructed during setup_anndata() and retrieved during model initialization.

Here we have an abbreviated version of a setup_anndata() implementation for a model that only takes a layer kwarg and a batch_key:

The setup_anndata() function itself is quite simple since any complexity in preprocessing is contained within the AnnDataField functions. By factorizing the preprocessing steps into each subclass, model developers can easily extend and reuse logic across models and fields.

In SCVI, custom dataloaders allow you to create a tailored data pipeline that can handle unique formats or complex datasets not covered by the default loaders. A custom dataloader can be useful when you have a specific structure for your data or need to preprocess it in a particular way before feeding it into the model, in order to gain some advantage. See more here

In SCVI-tools a custom dataloader class is a LightningDataModule inherited class which should create batches of data from an external source and feed them into a scvi pytorch model during training and inference.

Beucase it is tailored made for a specific data source, custom dataloders differ from each other. Nevertheless, there are some common bulding blocks that are required in order to create it:

a ‘linkage’ to the data source that the custom data loder need to query from.

batch_key is the key for batch information.

labels_key is the key for label information.

unlabeled_category is the key for the unlabeled groyp information.

train_dataloader a function to create a training set pytorch Dataloder

val_dataloader a function to create a validation set pytorch Dataloder

registry its the manual implementaion of the scvi tools registry as a dict filled with information taken from the datamodule itself. Note that each datamodule will have its own registry implementation and also it should be extended to work with other models (currently only SCVI and SCANVI are supported, but it should be generic enough to work with any model)

Constructing a probabilistic module

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
data_registry
```

Example 2 (unknown):
```unknown
state_registry
```

Example 3 (unknown):
```unknown
summary_stats
```

Example 4 (unknown):
```unknown
AnnDataField
```

---

## Using Python in R with reticulate

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/python_in_R.html

**Contents:**
- Using Python in R with reticulate
- Contents
- Using Python in R with reticulate#
- Import Libraries#
- Operating between Python and R#
- Import Python libraries#
- Load Dataset with SeuratData#
- Session Info#

In this tutorial, we will demonstrate how to perform basic Python operations in R using the library reticulate. This includes converting between R and Python dataframe objects and running python functions. Since scvi-tools is written in Python, such an interface is necessary to take advantage of these models within the R environment.

First, we will create a dummy list, and convert between R and Python. Note that R is 1-indexed while Python is 0-indexed, so when retrieiving elements the user should be conscious of what kind of object they are operating on.

We will convert this R list to a Python list via a function provided by the reticulate library called r_to_py(). This works for various fundamental R types like vectors, lists, arrays, data frames, functions, and primitives. Any python object will have typeof(obj) as environment. To see the Python type, we can call class(obj) instead.

We can call instance functions of a Python object by replacing the usual dot notation with $ instead. So something like lst.append(5) would become lst$append(5).

Note, arguments passed into these functions can either be Python or R objects. R objects passed in as arguments will automatically converted to the corresponding Python type via the r_to_py() function. However, this can sometimes result in unexpected results. For example, 0 in R will be automatically inferred as a float, which can result in an error when trying to pop an element below. We workaround this by explictly casting the R term to an integer with as.integer(0) or using the 0L syntax, which results in the proper type conversion.

Finally, we will convert back into an R list with the function py_to_r() which executes the inverse of r_to_py().

Now, we load the scanpy library via reticulate using the import() function. The convert boolean argument determines whether the output of Python functions is automatically converted to an R object equivalent via the py_to_r() function. Here, we set it to FALSE intentionally since often times we would like to retain the Python format for further manipulation in Python (e.g. with scanpy). Additionally, this keeps data type conversion more explicit, avoiding type confusion.

In order to make use of scvi-tools, we use a third-party library called sceasy to convert the SeuratObject into an AnnData object, the primary format used by scanpy and scvi-tools.

We can access the AnnData fields in the same way we call instance functions, with the $ syntax.

Above, we loaded the anndata R library. It is important to know when dealing with a Python AnnData object and an R AnnDataR6 Object. We can distinguish these by using the class() method, then using the py_to_r(), r_to_py() functions to interoperate between the two. Generally, it is recommended to use the R AnnDataR6 object to manipulate fields.

We can set fields in the AnnData object using the $ syntax. Here, we run CPM normalization using scanpy and save it to a new layer in the AnnData object. For the sake of demonstration, we do not use the inplace update option that scanpy provides. Note, this only works well if using the AnnDataR6 object.

Now you should be comfortable interoperating between R and Python. Once you configure your AnnData object to contain all the necessary fields for your model of choice, you can intialize and train with the AnnData object. Visit our tutorials page for examples of running scvi-tools in R.

Integrating datasets with scVI in R

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
library(reticulate)
library(anndata)
library(sceasy)

library(Seurat)
library(SeuratData)
```

Example 2 (unknown):
```unknown
lst <- list(1, 2, 3)
print(lst)
print(typeof(lst))
```

Example 3 (unknown):
```unknown
[[1]]
[1] 1

[[2]]
[1] 2

[[3]]
[1] 3

[1] "list"
```

Example 4 (unknown):
```unknown
typeof(obj)
```

---

## CITE-seq analysis in R

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/totalvi_in_R.html

**Contents:**
- CITE-seq analysis in R
- Contents
- CITE-seq analysis in R#
- Loading and processing data with Bioconductor#
- Pre-processing and quality control#
- Normalization#
- Data conversion (SCE -> AnnData)#
- Run totalVI for dimensionality reduction#
- Clustering#

In this brief tutorial, we go over how to use scvi-tools functionality in R for analyzing CITE-seq data. We will closely follow the Bioconductor PBMC tutorial, using totalVI when appropriate.

This tutorial requires Reticulate. Please check out our installation guide for instructions on installing Reticulate and scvi-tools.

For general pre-processing for various datatypes used by scvi-tools models, see the preprocessing tutorial.

While we normalize the data here using standard Bioconductor practices, we will use the counts later for totalVI.

We use sceasy for conversion, and load the necessary Python packages for later.

We make two AnnData objects, one per modality, and then store the protein counts in the canonical location for scvi-tools.

totalVI will output a low-dimensional representation of cells that captures information from both the RNA and protein. Here we show how to use totalVI for only dimensionality reduction, though totalVI can perform other tasks that are shown in the Python-based tutorials. The intention here is to provide some examples of how to use totalVI from R.

Integrating datasets with scVI in R

ATAC-seq analysis in R

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
library(BiocFileCache)
bfc <- BiocFileCache(ask=FALSE)
exprs.data <- bfcrpath(bfc, file.path(
    "http://cf.10xgenomics.com/samples/cell-vdj/3.1.0",
    "vdj_v1_hs_pbmc3",
    "vdj_v1_hs_pbmc3_filtered_feature_bc_matrix.tar.gz"))
untar(exprs.data, exdir=tempdir())

library(DropletUtils)
sce.pbmc <- read10xCounts(file.path(tempdir(), "filtered_feature_bc_matrix"))
sce.pbmc <- splitAltExps(sce.pbmc, rowData(sce.pbmc)$Type)
```

Example 2 (unknown):
```unknown
unfiltered <- sce.pbmc
```

Example 3 (unknown):
```unknown
library(scater)
is.mito <- grep("^MT-", rowData(sce.pbmc)$Symbol)
stats <- perCellQCMetrics(sce.pbmc, subsets=list(Mito=is.mito))

high.mito <- isOutlier(stats$subsets_Mito_percent, type="higher")
low.adt <- stats$`altexps_Antibody Capture_detected` < nrow(altExp(sce.pbmc))/2

discard <- high.mito | low.adt
sce.pbmc <- sce.pbmc[,!discard]
```

Example 4 (unknown):
```unknown
summary(high.mito)
```

---

## Use pretrained models of scVI-hub for CELLxGENE

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/cellxgene_census_model.html

**Contents:**
- Use pretrained models of scVI-hub for CELLxGENE
- Contents
- Use pretrained models of scVI-hub for CELLxGENE#
- Setup minified model#
- Get the latent space and compute UMAP#
- Performing Differential Expression in scVI#
  - Selecting cell subpopulations to compare#
  - Running DE analyses#
  - Volcano plot with p-values#
- Performing differential expression and yield expression from census#

This notebook was contributed by Can Ergen and Martin Kim.

Original article: Scvi-hub: an actionable repository for model-driven single cell analysis

https://www.biorxiv.org/content/10.1101/2024.03.01.582887

The anndata object we’re using here is a subset of the full CELLxGENE census data. Use: s3://cellxgene-contrib-public/models/scvi/2024-02-12/mus_musculus/adata_minified.h5ad

Loading the minified data from AWS

Setting up minified model with minified data

Visualize the latent space

Perform differential expression and visualize with interactive volcano plot and heatmap using Plotly

This notebook was designed to be run in Google Colab.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

We download a toy example here (all cells from the spinal cord). To download the full census use backup_url: https://cellxgene-contrib-public.s3.amazonaws.com/models/scvi/2024-02-12/homo_sapiens/adata_minified.h5ad. Expect that the download of the full census takes ~30 minutes with a high bandwidth internet connection.

We share models for mouse at https://cellxgene-contrib-public.s3.amazonaws.com/models/scvi/2024-02-12/mus_musculus (same folder structure).

Census was trained on all primary cells. We don’t encode covariates so inference and generating latent codes works without retraining on these batches. We have to subset to all training batches. The setup will be optimized in a future version of scvi-tools.

For spinal cord less than a half of cells is labeled as primary cells, while the other cells are duplicated from this dataset. census_model_all contains all cells while census_model only contains primary cells.

By default scvi-tools loads models as not minified. We set up the model here with minified data, so we minify the model using the respective obsm fields.

While we only have access to the minified data, we can still perform downstream analysis using the generative part of the model.

Differential expression (DE) analysis is used to quantify the differences in gene expression across subpopulations of genes. If we have two sets of cells \(A\) and \(B\), a DE test is typically used to predict two things for each gene:

Whether the gene’s expression levels are significantly different in the A and B sets of cells.

An effect size that quantifies the strength of the differential expression.

Once trained, scVI can natively perform both of these tasks. Additionally, its differential expression module can account for batch effects and filter DE genes expected to be of little relevance.

scVI provides several options to identify the two populations of interest.

A simple DE analysis can then be performed using the following command

This method returns a pandas DataFrame, where each row corresponds to a gene. The most important columns of this dataframe are the following. proba_de, which captures the posterior probability of \(M_{2, g}\) that the gene is differentially expressed. Values close to one indicate that the gene is DE; lfc_mean and lfc_median, respectively denoting the mean and the median of the posterior distribution of \(\beta_g\). Positive values of the LFC signify that the gene is upregulated in idx1; is_de_fdr_0.05 is True when the gene is tagged DE after FDR correction at target level \(\alpha=0.05\). The target level can be adjusted by specifying fdr_target in the differential_expression method.

Display generated counts from scVI model

Now we perform DE between each cell type vs all other cells and make a dotplot of the result.

We can download the raw expression only for cells and genes of interest from CELLxGENE census. This drastically improves runtime. It is important to use the same census version used for training the model

Check that census download yields the same cells

Using scvi-hub to upload pretrained scvi-tools models

Querying the Human Lung Cell Atlas

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
Scvi-hub: an actionable repository for model-driven single cell analysis
```

Example 2 (python):
```python
!pip install --quiet scvi-colab
!pip install --quiet cellxgene-census
!pip install --quiet pybiomart
from scvi_colab import install

install()
```

Example 3 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

ERROR: pip's dependency resolver does not currently take into account all the packages that are installed. This behaviour is the source of the following dependency conflicts.
boto3 1.35.24 requires botocore<1.36.0,>=1.35.24, but you have botocore 1.35.23 which is incompatible.
spatialdata 0.2.2 requires fsspec<=2023.6, but you have fsspec 2024.9.0 which is incompatible.
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 4 (python):
```python
import os
import tempfile

import botocore
import cellxgene_census
import numpy as np
import plotnine as p9
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.hub import HubModel
```

---

## Integration and label transfer with Tabula Muris

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/tabula_muris.html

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

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (unknown):
```unknown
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

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Multi-resolution deconvolution of spatial transcriptomics in R

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/DestVI_in_R.html

**Contents:**
- Multi-resolution deconvolution of spatial transcriptomics in R
- Contents
- Multi-resolution deconvolution of spatial transcriptomics in R#
- Loading and processing data with Seurat#
- Data conversion (Seurat -> AnnData)#
- Fit the scLVM#
- Deconvolution with stLVM#
- Cell type proportions#
- Intra cell type information#
- Session Info#

In this brief tutorial, we go over how to use scvi-tools functionality in R for analyzing spatial datasets. We will load spatial data following this Seurat tutorial, subsequently analyzing the data using DestVI.

This tutorial requires Reticulate. Please check out our installation guide for instructions on installing Reticulate and scvi-tools.

For general pre-processing for various datatypes used by scvi-tools models, see the preprocessing tutorial.

First, we load the reference SMART-seq2 dataset of mouse brain. This dataset contains about 14,000 cells.

Now, we subset the data in the same way that was done in the Seurat vignette, to match the cortex single-cell reference we are using.

We use sceasy for conversion, and load the necessary Python packages for later.

We make two AnnData objects, one for the single-cell reference and one for the spatial transcriptomics data, and then move the measurement coordinates to the appropriate attribute of the spatial AnnData.

Here we would like to reweight each measurement by a scalar factor (e.g., the inverse proportion) in the loss of the model so that lowly abundant cell types get better fit by the model.

At the heart of DestVI is a multitude of latent variables (5 per cell type per spots). We refer to them as “gamma”, and we may manually examine them for downstream analysis.

Because those values may be hard to examine for end-users, we presented several methods for prioritizing the study of different cell types (based on PCA and Hotspot). If you’d like to use those methods, please refer to our DestVI reproducibility repository. If you have suggestions to improve those, and would like to see them in the main codebase, reach out to us.

In this tutorial, we assume that the user have identified key gene modules that vary within one cell type in the single-cell RNA sequencing data (e.g., using Hotspot). We provide here a code snippet for imputing the spatial pattern of the cell type specific gene expression, using the example of the PLP1 gene in Endothelial cells.

ATAC-seq analysis in R

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
# install.packages("Seurat")
# install.packages("reticulate")
# install.packages("anndata")
# install.packages("devtools")
# devtools::install_github("satijalab/seurat-data")

# if (!requireNamespace("BiocManager", quietly = TRUE))
#     install.packages("BiocManager")

# BiocManager::install(c("LoomExperiment", "SingleCellExperiment"))
# devtools::install_github("cellgeni/sceasy")
```

Example 2 (unknown):
```unknown
library(Seurat)
library(SeuratData)
library(ggplot2)
```

Example 3 (unknown):
```unknown
cortex_sc_data <- readRDS(url("https://www.dropbox.com/s/cuowvm4vrf65pvq/allen_cortex.rds?dl=1"))
```

Example 4 (unknown):
```unknown
InstallData("stxBrain")
```

---

## Constructing a high-level model

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/dev/model_user_guide.html

**Contents:**
- Constructing a high-level model
- Contents
- Constructing a high-level model#
- A simple model class#
  - Sketch of BaseModelClass#
  - Baseline version of SCVI class#
  - More AnnDataManager Details#
  - The train method#
  - Using External Indices#
  - Save and load#

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

At this point we have covered

Data registration via setup_anndata and dataloaders via AnnDataLoader

Building a probabilistic model by subclassing BaseModuleClass

In this tutorial, we will cover the highest-level classes in scvi-tools: the model classes. The main purpose of these classes (e.g., scvi.model.SCVI) is to wrap the actions of module instantiation, training, and subsequent posterior queries of our module into a convenient interface. These model classes are the fundamental objects driving scientific analysis of data with scvi-tools. Out of convention, we will refer to these objects as “models” and the lower-level objects presented in the previous tutorial as “modules”.

Here we will walkthrough an example of building the scvi.model.SCVI class. We will progressively add functionality to the class.

Let us start by providing a high level overview of BaseModelClass that we will inherit. Note that this is pseudocode to provide intuition. We see that BaseModelClass contains some unverisally applicable methods, and some private methods (conventionally starting with _ in Python) that will become useful after training the model.

Let’s now create the simplest possible version of the SCVI class. We inherit the BaseModelClass, and write our __init__ method.

We take care to do the following:

Set the module attribute to be equal to our VAE module, which here is the torch-level version of scVI.

Add a _model_summary_string attr, which will be used as a representation for the model.

Run self.init_params_ = self._get_init_params(locals()), which stores the arguments used to initialize the model, facilitating saving/loading of the model later.

To initialize the VAE, we can use the information in self.summary_stats, which is information that was stored in the anndata object at setup_anndata() time. In this example, we have only exposed n_latent to users through SCVI. In practice, we try to expose only the most relevant parameters, as all other parameters can be accessed by passing model_kwargs.

Finally, we write the setup_anndata class method, which is used to register the appropriate matrices inside the anndata that we will use to load data into the model. This method uses the AnnDataManager class to orchestrate the data registration process. More details about the AnnDataManager can be learned in our data handling tutorial.

Now we explore what we can and cannot do with this model. Let’s get some data and initialize a SCVI instance. Of note, for testing purposes we like to use scvi.data.synthetic_iid() which returns a simple, small anndata object that was already run through setup_anndata().

Above we saw in the setup_anndata() implementation that we ended the function with cls.register_manager(adata_manager). This function stores the newly created AnnDataManager instance in a class-specific dictionary called _setup_adata_manager_store. Specifically, this maps from UUIDs (specific to each AnnData object; stored on adata.uns["_scvi_uuid"]) to AnnDataManager instances instantiated by that class’s setup_anndata() function.

On model initialization, the model instance retrieves the AnnDataManager object specific to the passed in adata.

The AnnDataManager class stores state on data registered with scvi-tools. Since each manager is specific to a single AnnData, each model instance has an AnnDataManager instance for every AnnData object it has interfaced with. In addition to setup_anndata(), new AnnDataManager objects are created via the _validate_anndata() method when called on new AnnData objects (not the AnnData the model instance was initialized with). _validate_anndata() should be called in any method that references data on the AnnData object, via the scvi-tools data handling strategy (e.g. get_latent_representation()). Any instance-specific AnnDataManager objects are stored in a separate class-specific manager store called _per_instance_manager_store, which maps model instance UUIDs (assigned on initialization) and AnnData UUIDs to AnnDataManager instances. This avoids the issue of incorrect AnnDataManager retrieval when working with two model instances working over the same AnnData object.

Additionally, the data registration process can modify or add data on the AnnData object directly. As a result, if calls between two models are interleaved, it is possible that we refer to fields created by another model instance’s data registration incorrectly. In order to avoid this, _validate_anndata() additionally checks the AnnData object for an AnnDataManager-specific UUID stored in adata.uns['_scvi_manager_uuid']. If this UUID is inconsistent with the AnnDataManager fetched from the manager store, this means the data registration must be replayed on the AnnData object before referencing any data on the AnnData. This is automatically done in _validate_anndata().

As a result, we can interleave method calls on two model instances without worrying about this clobbering issue.

A model can be trained simply by calling the train method.

We were able to train this model, as this method is inherited in the class. Let us now take a look at psedocode of the train method of UnsupervisedTrainingMixin. The function of each of these objects is described in the API reference.

We notice two new things:

A training plan (training_plan)

A train runner (runner)

The TrainRunner is a lightweight wrapper of the PyTorch lightning’s Trainer, which is a completely black-box method once a TrainingPlan is defined. So what does the TrainingPlan do?

Configures optimizers (e.g., Adam), learning rate schedulers.

Defines the training step, which runs a minibatch of data through the model and records the loss.

Defines the validation step, same as training step, but for validation data.

Records relevant metrics, such as the ELBO.

In scvi-tools we have scvi.lightning.TrainingPlan, which should cover many use cases, from VAEs and VI, to MLE and MAP estimation. Developers may find that they need a custom TrainingPlan for e.g,. multiple optimizers and complex training scheme. These can be written and used by the model class.

Developers may also overwrite this train method to add custom functionality like Early Stopping (see TOTALVI’s train method). In most cases the higher-level train method can call super().train(), which would be the BaseModelClass train method.

In the previous example, we saw that by selecting the train size proportion in our data, as well as maybe the validation size of it, we automatically got the train / valid/ test splits that will be used during our model training and inference.

However, this is not always the case and we might want to pre-specified our splitting indices. This can be the case for reproducibility reasons or if we want to increase the abundance of rare cell types so we will converge quicker. So it actually matters to have custom indices on a limited compute budget.

There are 2 options to use external indices during model train:

By creating a DataSplitter pre model train

Directly as input to model train using the model datasplitter_kwargs Both methods are practically the same

The input of it is a list of 3 np.arrays (train/valid/test) of integer indices of the data. The train split is always mandatory but the validation and test splits are not (and can be left empty or None), and in any case there must not be duplicates and it should cover the whole data.

If external indices are used it will bypass any tain or valid size or proportion.

train_ind=np.array([1,2,3]) valid_ind=np.array([4,5,6]) test_ind=np.array(None)

We can also save and load this model object, as it follows the expected structure.

So we have a model that wraps a module that has been trained. How can we get information out of the module and present in cleanly to our users? Let’s implement a simple example: getting the latent representation out of the VAE.

This method has the following structure:

Validate the user-supplied data

Iterate over the data loader and feed into the VAE, getting the tensor of interest out of the VAE.

Validating the anndata is critical to the user experience. If None is passed it just returns the anndata used to initialize the model, but if a different object is passed, it checks that this new object is equivalent in structure to the anndata passed to the model. We took great care in engineering this function so as to allow passing anndata objects with potentially missing categories (e.g., model was trained on batches ["A", "B", "C"], but the passed anndata only has ["B", "C"]). These sorts of checks will ensure that your module will see data that it expects, and the user will get the results they expect without advanced data manipulations.

As a convention, we like to keep the module code as bare as possible and leave all posterior manipulation of module tensors to the model class methods. However, it would have been possible to write a get_z method in the module, and just have the model class that method.

We have a number of Mixin classes that can add functionality to your model through inheritance. Here we demonstrate the VAEMixin class.

Let’s try to get the latent representation from the object we already created.

This method becomes avaialble once the VAEMixin is inherited. Here’s an overview of the mixin methods, which are coded generally enough that they should be broadly useful to those building VAEs.

Let’s now inherit the mixin into our SCVI class.

We learned the structure of the high-level model classes in scvi-tools, and learned how a simple version of SCVI is implemented.

Questions? Comments? Keep the discussion going on our forum

Constructing a probabilistic module

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
BaseModelClass
```

Example 2 (unknown):
```unknown
AnnDataManager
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

---

## Differential expression on C. elegans data

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/scVI_DE_worm.html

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

Example 3 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 4 (unknown):
```unknown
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

---

## Identification of zero-inflated genes

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/AutoZI_tutorial.html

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

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
```python
import tempfile

import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scipy.stats import beta
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Model hyperparameter tuning with scVI

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/autotune_scvi.html

**Contents:**
- Model hyperparameter tuning with scVI
- Contents
- Model hyperparameter tuning with scVI#
- Installing required packages#
- Loading and preprocessing the dataset#
- Defining the tuner and discovering hyperparameters#
- Running the tuner#
  - Tune Status
  - System Info
  - Trial Status

scvi.autotune development is still in progress. The API is subject to change.

Finding an effective set of model hyperparameters (e.g. learning rate, number of hidden layers, etc.) is an important component in training a model as its performance can be highly dependent on these non-trainable parameters. Manually tuning a model often involves picking a set of hyperparameters to search over and then evaluating different configurations over a validation set for a desired metric. This process can be time consuming and can require some prior intuition about a model and dataset pair, which is not always feasible.

In this tutorial, we show how to use scvi’s autotune module, which allows us to automatically find a good set of model hyperparameters using Ray Tune. We will use SCVI and a subsample of the heart cell atlas for the task of batch correction, but the principles outlined here can be applied to any model and dataset. In particular, we will go through the following steps:

Installing required packages

Loading and preprocessing the dataset

Defining the tuner and discovering hyperparameters

Comparing latent spaces

Optional: Monitoring progress with Tensorboard

Optional: Tuning over integration metrics with scib-metrics

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

The only preprocessing step we will perform in this case will be to subsample the dataset for 2000 highly variable genes using scanpy for faster model training.

The first part of our workflow is the same as the standard scvi-tools workflow: we start with our desired model class, and we register our dataset with it using setup_anndata. All datasets must be registered prior to hyperparameter tuning. It important that batch_key and labels_key will be explicitly defined to use it scib-autotune (later on).

Our main entry point to the autotune module is the ModelTuner class, a wrapper around ray.tune.Tuner with additional functionality specific to scvi-tools. We can define a new ModelTuner by providing it with our model class.

ModelTuner will register all tunable hyperparameters in SCVI and all of them are accessible to tune starting version 1.2.0.

Now that we know what hyperparameters are available to us, we can define a search space using the search space API in ray.tune. For this tutorial, we choose a simple search space with two model hyperparameters and one training plan hyperparameter. These can all be combined into a single dictionary that we pass into the fit method.

There are a couple more arguments we should be aware of before fitting the tuner:

num_samples: The total number of hyperparameter sets to sample from ``. This is the total number of models that will be trained.

For example, if we set num_samples=2, based on the above search space, we might sample two models with the following hyperparameter configurations:

max_epochs: The maximum number of epochs to train each model for.

Note: This does not mean that each model will be trained for max_epochs. Depending on the scheduler used, some trials are likely to be stopped early.

resources: A dictionary of maximum resources to allocate for the whole experiment. This allows us to run concurrent trials on limited hardware.

Now, we can call fit on the tuner to start the hyperparameter sweep. This will return a TuneAnalysis dataclass, which will contain the best set of hyperparameters, as well as other information.

Ray by default plots the metrics and results into tensorboard. It can be accessed usually under http://localhost:6006/ once the optimization is done

Starting SCVI-Tools v1.3 we are now able to hyperparameter tune for optimal scib-metrics of any choice. This is currently works only for SCVI and SCANVI models. Note that youll need to update for the recent scib-metrics jax based package.

The idea in performing this is very much the same as before, we just need to select a metric that can be optimize from the pool of metrics that scib-metrics holds as seen in the following list: “Silhouette label”, “Silhouette batch/BRAS”, “Isolated labels”, “Leiden NMI”, “Leiden ARI”, “KMeans NMI”, “KMeans ARI”, “cLISI”, “iLISI”, “KBET”, “Graph connectivity”, “PCR comparison”, “Batch correction”, “Bio conservation”, “Total” The last 3 are the aggegative metrics that are average of the relevant group.

Those metrics are the columns names of the output result table of scib metrics. For all metrics, higher means better and range [0..1]. For more information about those metrics see the scib-metric docs

Note that usually in order to compare bio conservation metrics we need to apply a semi supervised model. Also note that in order to save run time we select a random number of cells to calculate the scib metrics. The default is 100 but it can be changed with the parameter scib_subsample_rows, like in the following example: Here we apply the hyper parameter tuning for the same model in the previous example, while optimizing for global batch correction metric, see here)

The second run ended with a higher score. We can visualize the different UMAPs to see that indeed the 2nd choice gives a better integration for cell source than the other:

Preprocessing datasets for analysis with scvi-tools

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
scib-metrics
```

Example 2 (unknown):
```unknown
scvi.autotune
```

Example 3 (unknown):
```unknown
scib-metrics
```

Example 4 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

---

## Mapping human lymph node cell types to 10X Visium with Cell2location

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/spatial/cell2location_lymph_node_spatial_tutorial.html

**Contents:**
- Mapping human lymph node cell types to 10X Visium with Cell2location
- Contents
- Mapping human lymph node cell types to 10X Visium with Cell2location#
- Workflow diagram#
- Loading packages #
- Loading Visium and scRNA-seq reference data #
- Estimation of reference cell type signatures (NB regression) #
- Cell2location: spatial mapping #
- Visualising cell abundance in spatial coordinates #

This contributed tutorial shows how to use cell2location method for spatially resolving fine-grained cell types by integrating 10X Visium data with scRNA-seq reference of cell types. Cell2location is a principled Bayesian model that estimates which combination of cell types in which cell abundance could have given the mRNA counts in the spatial data, while modelling technical effects (platform/technology effect, contaminating RNA, unexplained variance).

Cell2location is accessible via its own package, but is powered by scvi-tools. Please visit https://cell2location.readthedocs.io/en/latest/.

In this tutorial, we analyse a publicly available Visium dataset of the human lymph node from 10X Genomics, and spatially map a comprehensive atlas of 34 reference cell types derived by integration of scRNA-seq datasets from human secondary lymphoid organs.

Cell2location provides high sensitivity and resolution by borrowing statistical strength across locations. This is achieved by modelling similarity of location patterns between cell types using a hierarchical factorisation of cell abundance into tissue zones as a prior (see paper methods).

Using our statistical method based on Negative Binomial regression to robustly combine scRNA-seq reference data across technologies and batches results in improved spatial mapping accuracy. Given cell type annotation for each cell, the corresponding reference cell type signatures \(g_{f,g}\), which represent the average mRNA count of each gene \(g\) in each cell type \(f\), can be estimated from sc/snRNA-seq data using either 1) NB regression or 2) a hard-coded computation of per-cluster average mRNA counts for individual genes. We generally recommend using NB regression. This notebook shows use a dataset composed on multiple batches and technologies.When the batch effects are small, a faster hard-coded method of computing per cluster averages provides similarly high accuracy. We also recommend the hard-coded method for non-UMI technologies such as Smart-Seq 2.

Cell2location needs untransformed unnormalised spatial mRNA counts as input.

You also need to provide cell2location with the expected average cell abundance per location which is used as a prior to guide estimation of absolute cell abundance. This value depends on the tissue and can be estimated by counting nuclei for a few locations in the paired histology image but can be approximate (see paper methods for more guidance).

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

First, let’s define where we save the results of our analysis:

First let’s read spatial Visium data from 10X Space Ranger output. Here we use lymph node data generated by 10X and presented in Kleshchevnikov et al (section 4, Fig 4). This dataset can be conveniently downloaded and imported using scanpy. See this tutorial for a more extensive and practical example of data loading (multiple visium samples).

You can still plot gene expression by name using standard scanpy functions as follows:

Mitochondia-encoded genes (gene names start with prefix mt- or MT-) are irrelevant for spatial mapping because their expression represents technical artifacts in the single cell and nucleus data rather than biological abundance of mitochondria. Yet these genes compose 15-40% of mRNA in each location. Hence, to avoid mapping artifacts we strongly recommend removing mitochondrial genes.

Published scRNA-seq datasets of lymph nodes have typically lacked an adequate representation of germinal centre-associated immune cell populations due to age of patient donors. We, therefore, include scRNA-seq datasets spanning lymph nodes, spleen and tonsils in our single-cell reference to ensure that we captured the full diversity of immune cell states likely to exist in the spatial transcriptomic dataset.

Here we download this dataset, import into anndata and change variable names to ENSEMBL gene identifiers.

Here we rename genes to ENSEMBL ID for correct matching between single cell and spatial data.

Before we estimate the reference cell type signature we recommend to perform very permissive genes selection. We prefer this to standard highly-variable-gene selection because our procedure keeps markers of rare genes while removing most of the uninformative genes.

In this 2D histogram, orange rectangle highlights genes excluded based on the combination of number of cells expressing that gene (Y-axis) and average RNA count for cells where the gene was detected (X-axis).

In this case, the downloaded dataset was already filtered using this method, hence no density under the orange rectangle (to be changed in the future version of the tutorial).

The signatures are estimated from scRNA-seq data, accounting for batch effect, using a Negative Binomial regression model.

Here, we plot ELBO loss history during training, removing first 20 epochs from the plot. This plot should have a decreasing trend and level off by the end of training. If it is still decreasing, increase max_epochs.

Reconstruction accuracy to assess if there are any issues with inference.

The estimated expression signatures are distinct from mean expression in each cluster because of batch effects. For scRNA-seq datasets which do not suffer from batch effect (this dataset does), cluster average expression can be used instead of estimating signatures with a model. When this plot is very different from a diagonal plot (e.g. very low values on Y-axis, density everywhere) it indicates problems with signature estimation.

The model and output h5ad can be loaded later like this:

To use cell2location spatial mapping model, you need to specify 2 user-provided hyperparameters (N_cells_per_location and detection_alpha) - for detailed guidance on setting these hyperparameters and their impact see the flow diagram and the note.

Choosing hyperparameter N_cells_per_location! It is useful to adapt the expected cell abundance N_cells_per_location to every tissue. This value can be estimated from paired histology images and as described in the note above. Change the value presented in this tutorial (N_cells_per_location=30) to the value observed in your your tissue.

Choosing hyperparameter detection_alpha! You can often use the default value of detection_alpha hyperparameter (detection_alpha=200), but for datasets where you observe within-batch variation in total RNA count that cannot be explained by tissue containing more cells (histological examination) use detection_alpha=20.

The model and output h5ad can be loaded later like this:

When intergrating multiple spatial batches and when working with datasets that have substantial variation of detected RNA within slides (that cannot be explained by high cellular density in the histology), it is important to assess whether cell2location normalised those effects. You expect to see similar total cell abundance across batches but distinct RNA detection sensitivity (both estimated by cell2location). You expect total cell abundance to mirror high cellular density in the histology.

We use 5% quantile of the posterior distribution, representing the value of cell abundance that the model has high confidence in (aka ‘at least this amount is present’).

Stereoscope applied to left ventricule data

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
import tempfile

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
from cell2location.models import Cell2location, RegressionModel
from cell2location.plt import plot_spatial
from cell2location.utils import select_slide
from cell2location.utils.filtering import filter_genes
```

Example 3 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

---

## Stereoscope applied to left ventricule data

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/spatial/stereoscope_heart_LV_tutorial.html

**Contents:**
- Stereoscope applied to left ventricule data
- Contents
- Stereoscope applied to left ventricule data#
- Download single-cell data#
- Preprocess single-cell data#
- Read in visium data#
- Learn cell-type specific gene expression from scRNA-seq data#
- Infer proportion for spatial data#
- Deconvolution results#
  - Visualise populations#

Developed by Carlos Talavera-López Ph.D, WSI, edited by Romain Lopez

In this notebook, we present the workflow to run Stereoscope within the scvi-tools codebase. We map the adult heart cell atlas data from Litviňuková et al (2020). This experiment takes around one hour to run on Colab.

You can access the raw count matrices as ‘anndata’ objects at www.heartcellatlas.org.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

Read in expression data. This is a subset of the data you want to map. Here I use a balanced subset of cells from the left ventricle (~ 50K). You can create your own subset according to what you are interested in.

Remove mitochondrial genes

Normalize data on a different layer, because Stereoscope works with raw counts. We did not see better results by using all the genes, so for computational purposed we cut here to 7,000 genes.

Examine the cell type labels

Clean up data based on QC values

Filter genes to be the same on the spatial data

Setup the AnnData object

Train the scRNA-Seq model

Et voilá, we have now an anndata object that contains the inferred proportions on each Visium spot for each cell type in our single cell reference dataset.

In this example we can observe how nicely the arterial endotehlial cells (EC5_art) and the venous endothelial cells (EC6_ven) are highlighted in the areas were we expect to see cardiac vessels based on the histology of the sample.

Spatial mapping with Tangram

Mapping human lymph node cell types to 10X Visium with Cell2location

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
```python
import os
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.external import RNAStereoscope, SpatialStereoscope
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Decipher Quick Start Tutorial

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/decipher_tutorial.html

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

Example 3 (unknown):
```unknown
Last run with scvi-tools version: 1.3.0
```

Example 4 (unknown):
```unknown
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

---

## Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/cytometry/CytoVI_advanced_tutorial.html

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

Example 3 (unknown):
```unknown
temp_dir_obj = tempfile.TemporaryDirectory()

adata_p1_path = os.path.join(temp_dir_obj.name, "Roider_et_al_BNHL_panel1.h5ad")
adata_p1 = sc.read(adata_p1_path, backup_url="https://figshare.com/ndownloader/files/56891468")

adata_p2_path = os.path.join(temp_dir_obj.name, "Roider_et_al_BNHL_panel2.h5ad")
adata_p2 = sc.read(adata_p2_path, backup_url="https://figshare.com/ndownloader/files/56891471")
```

Example 4 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4983 × 14
    obs: 'sample_id', 'PatientID', 'batch', 'panel', 'Entity', 'cell_type'
    layers: '_nan_mask', 'raw', 'scaled', 'transformed'
```

---

## Isolating perturbation-induced variations with contrastiveVI

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/contrastiveVI_tutorial.html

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

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (unknown):
```unknown
import os
import tempfile

import numpy as np
import requests
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Spatial mapping with Tangram

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/spatial/tangram_scvi_tools.html

**Contents:**
- Spatial mapping with Tangram
- Contents
- Spatial mapping with Tangram#
- Load and preprocess data with squidpy#
  - Find genes for mapping#
  - Add training objects to mudata#
- Run Tangram#

This tutorial demonstrates how to use Tangram (original code) to map spatial transcriptomics data. Here, we follow the corresponding tutorial at Squidpy. We do not provide much explanation, and instead refer to the original tutorial.

In scvi-tools, the "cells" and "constrained" modes of Tangram are implemented. In the "cells" mode, the priors will need to be calculated manually. We show this below.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

Here we compute all the density priors we need to run Tangram.

Here we run the constrained mode; however, we could have set constrained=False, target_count=None, and density_prior_key="rna_count_based_density" to recover Tangram’s "cells" mode.

Introduction to gimVI

Stereoscope applied to left ventricule data

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
"constrained"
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
import mudata
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import squidpy as sq
from scvi.external import Tangram
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Train a scVI model using Lamin

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/custom_dl/lamin.html

**Contents:**
- Train a scVI model using Lamin
- Contents
- Train a scVI model using Lamin#
- Preprocessing of the data#
- scanvi#
- Run regulary using adata and compare#
- scanvi (regular)#
- Compare results#

This notebook demonstrates a scalable approach to training an scVI model on Census data using Lamin dataloader. LaminDB is a database system based on its MappedCollection designed to support efficient storage, management, and querying of scientific data, particularly in machine learning, bioinformatics, and data science applications. It allows for the easy organization, sharing, and querying of complex datasets, such as those involved in research, experiments, or models. See here for more information

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

Well start by init the lamindb backend and read the known PBMC data

In this case we read 2 PBMC data so that we will later show the integration power. We will select the intersection of those 2 datasets gene names, and consolidate cell types names so that they will be alligned

The list of different cell types for the first dataaset can be seen

We will repeat for the other dataset

In the next part we are creating artifacts from those adata’s and unite them to a collection. Artifacts and collections are the ways lamindb interactes with the data. From this point forward we will not use adatas again.

we can now define the batch and data loader which replaces the default AnnDataloder of SCVI.

From here we continue like always, define the model (with the registry and not AnnDataManager ) and train it

164084 rows × 3 columns

We will repeat the process just did for SCVI to run a SCANVI model

Beucase its a scanvi model we can also produce the cell type predictions now

We will use the adata we already extracted and train an SCVI and SCANVI models under the same conditions as was done for Lamin, in order to compare the results

164084 rows × 4 columns

We can see that under same conditions, lamin training was faster by about 10% than using the AnnDataLoader

Compute integration metrics

As expected SCANVI outperforms the SCVI using the labels data, however as can be seen the regular use of Anndataloader dataloader gives 5% better integration results comparing to the lamin dataloader

Train a scVI model using Census data

Train a scVI model using Anncollection dataloader wrapper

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
import time

import scanpy as sc
import scvi
from scvi.dataloaders import MappedCollectionDataModule
```

Example 3 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection_scanvi
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Train a scVI model using Anncollection dataloader wrapper

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/custom_dl/ann_collection.html

**Contents:**
- Train a scVI model using Anncollection dataloader wrapper
- Contents
- Train a scVI model using Anncollection dataloader wrapper#
- Preprocessing of the data#
- Reload data after preprocessing into an AnndataCollection#
  - Build a wrapper AnnData around the collection#
- Compare results#

In this tutorial we will show how to apply the annCollection wrapper in scvi-tools to load and train SCANVI model on several adata’s that are stored on disk

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

We will use 2 types of datasets : PBMC and Covid data, both from SCVI datasets repo

Note covid datasets has more genes than the pbmc. We manualy inersect the correct genes.

But in this case we will run HVG selection first for both adatas together

we will do the usuall HVG selection and count transformation on the data

We can now save the adatas to disk to be used in anncollection

Note that our count data is in a sparse form, which is the only one supported currently when using the AnnCollection Wrapper in SCVI-Tools

Generate predictions that will include the covid unknown cells types

Lets compare the PCA vs SCANVI Integrations UMAP results. In order to show the UMAP’s we will save the generated embeddings in the adatas object.

And for SCANVI Intgeration

Train a scVI model using Lamin

MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader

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
import tempfile
from pathlib import Path

import anndata
import gdown
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch
from anndata.experimental import AnnCollection
from scipy import sparse as sp
from scvi.dataloaders import CollectionAdapter
```

Example 3 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

---

## scvi.model.base.BaseModelClass

**URL:** https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html

**Contents:**
- scvi.model.base.BaseModelClass
- Contents
- scvi.model.base.BaseModelClass#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Abstract class for scvi-tools models.

See further usage examples in the following tutorials:

Constructing a high-level model

Data attached to model instance.

Manager instance associated with self.adata.

The current device that the module's params are on.

get_normalized_function_name

What the get normalized functions name is

Returns computed metrics during training.

Whether the model has been trained.

Data attached to model instance.

Summary string of the model.

Observations that are in test set.

Observations that are in train set.

Observations that are in validation set.

convert_legacy_save(dir_path, output_dir_path)

Converts a legacy saved model (<v0.15.0) to the updated save format.

data_registry(registry_key)

Returns the object in AnnData associated with the key in the data registry.

deregister_manager([adata])

Deregisters the AnnDataManager instance associated with adata.

get_anndata_manager(adata[, required])

Retrieves the AnnDataManager for a given AnnData object.

get_from_registry(adata, registry_key)

Returns the object in AnnData associated with the key in the data registry.

get_normalized_expression(*args, **kwargs)

get_setup_arg(setup_arg)

Returns the string provided to setup of a specific setup_arg.

get_state_registry(registry_key)

Returns the state registry for the AnnDataField registered with this instance.

get_var_names([legacy_mudata_format])

Variable names of input data.

load(dir_path[, adata, accelerator, device, ...])

Instantiate a model from the saved output.

load_registry(dir_path[, prefix])

Return the full registry saved with the model.

register_manager(adata_manager)

Registers an AnnDataManager instance with this model class.

save(dir_path[, prefix, overwrite, ...])

Save the state of the model.

setup_anndata(adata, *args, **kwargs)

Sets up the AnnData object for this model.

Move model to device.

transfer_fields(adata, **kwargs)

Transfer fields from a model to an AnnData object.

update_setup_method_args(setup_method_args)

Update setup method args.

view_anndata_setup([adata, ...])

Print summary of the setup for the initial AnnData or a given AnnData object.

view_registry([hide_state_registries])

Prints summary of the registry.

view_setup_args(dir_path[, prefix])

Print args used to setup a saved model.

view_setup_method_args()

Prints setup kwargs used to produce a given registry.

Data attached to model instance.

Manager instance associated with self.adata.

The current device that the module’s params are on.

What the get normalized functions name is

Returns computed metrics during training.

Whether the model has been trained.

Data attached to model instance.

Summary string of the model.

Observations that are in test set.

Observations that are in train set.

Observations that are in validation set.

Converts a legacy saved model (<v0.15.0) to the updated save format.

dir_path (str) – Path to directory where legacy model is saved.

output_dir_path (str) – Path to save converted save files.

overwrite (bool (default: False)) – Overwrite existing data or not. If False and directory already exists at output_dir_path, error will be raised.

prefix (str | None (default: None)) – Prefix of saved file names.

**save_kwargs – Keyword arguments passed into save().

Returns the object in AnnData associated with the key in the data registry.

registry_key (str) – key of object to get from self.data_registry

Deregisters the AnnDataManager instance associated with adata.

If adata is None, deregisters all AnnDataManager instances in both the class and instance-specific manager stores, except for the one associated with this model instance.

Retrieves the AnnDataManager for a given AnnData object.

Requires self.id has been set. Checks for an AnnDataManager specific to this model instance.

adata (AnnData | MuData) – AnnData object to find manager instance for.

required (bool (default: False)) – If True, errors on missing manager. Otherwise, returns None when manager is missing.

AnnDataManager | None

Returns the object in AnnData associated with the key in the data registry.

AnnData object should be registered with the model prior to calling this function via the self._validate_anndata method.

registry_key (str) – key of object to get from data registry.

adata (AnnData | MuData) – AnnData to pull data from.

The requested data as a NumPy array.

Returns the string provided to setup of a specific setup_arg.

Returns the state registry for the AnnDataField registered with this instance.

Variable names of input data.

Instantiate a model from the saved output.

dir_path (str) – Path to saved outputs.

adata (AnnData | MuData | None (default: None)) – AnnData organized in the same way as data used to train model. It is not necessary to run setup_anndata, as AnnData is validated against the saved scvi setup dictionary. If None, will check for and load anndata saved with the model. If False, will load the model without AnnData.

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

device (int | str (default: 'auto')) – The device to use. Can be set to a non-negative index (int or str) or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then device will be set to the first available device.

prefix (str | None (default: None)) – Prefix of saved file names.

backup_url (str | None (default: None)) – URL to retrieve saved outputs from if not present on disk.

datamodule (LightningDataModule | None (default: None)) – EXPERIMENTAL A LightningDataModule instance to use for training in place of the default DataSplitter. Can only be passed in if the model was not initialized with AnnData.

allowed_classes_names_list (list[str] | None (default: None)) – list of allowed classes names to be loaded (besides the original class name)

Model with loaded state dictionaries.

Return the full registry saved with the model.

dir_path (str) – Path to saved outputs.

prefix (str | None (default: None)) – Prefix of saved file names.

The full registry saved with the model

Registers an AnnDataManager instance with this model class.

Stores the AnnDataManager reference in a class-specific manager store. Intended for use in the setup_anndata() class method followed up by retrieval of the AnnDataManager via the _get_most_recent_anndata_manager() method in the model init method.

Subsequent calls to this method with an AnnDataManager instance referring to the same underlying AnnData object will overwrite the reference to previous AnnDataManager.

Save the state of the model.

Neither the trainer optimizer state nor the trainer history are saved. Model files are not expected to be reproducibly saved and loaded across versions until we reach version 1.0.

dir_path (str) – Path to a directory.

prefix (str | None (default: None)) – Prefix to prepend to saved file names.

overwrite (bool (default: False)) – Overwrite existing data or not. If False and directory already exists at dir_path, error will be raised.

save_anndata (bool (default: False)) – If True, also saves the anndata

save_kwargs (dict | None (default: None)) – Keyword arguments passed into save().

legacy_mudata_format (bool (default: False)) – If True, saves the model var_names in the legacy format if the model was trained with a MuData object. The legacy format is a flat array with variable names across all modalities concatenated, while the new format is a dictionary with keys corresponding to the modality names and values corresponding to the variable names for each modality.

datamodule (LightningDataModule | None (default: None)) – EXPERIMENTAL A LightningDataModule instance to use for training in place of the default DataSplitter. Can only be passed in if the model was not initialized with AnnData.

anndata_write_kwargs – Kwargs for write()

Sets up the AnnData object for this model.

A mapping will be created between data fields used by this model to their respective locations in adata. None of the data in adata are modified. Only adds fields to adata.

Each model class deriving from this class provides parameters to this method according to its needs. To operate correctly with the model initialization, the implementation must call register_manager() on a model-specific instance of AnnDataManager.

Move model to device.

device (str | int) – Device to move model to. Options: ‘cpu’ for CPU, integer GPU index (eg. 0), or ‘cuda:X’ where X is the GPU index (eg. ‘cuda:0’). See torch.device for more info.

Transfer fields from a model to an AnnData object.

Update setup method args.

setup_method_args (dict) – This is a bit of a misnomer, this is a dict representing kwargs of the setup method that will be used to update the existing values in the registry of this instance.

Print summary of the setup for the initial AnnData or a given AnnData object.

adata (AnnData | MuData | None (default: None)) – AnnData object setup with setup_anndata or transfer_fields().

hide_state_registries (bool (default: False)) – If True, prints a shortened summary without details of each state registry.

Prints summary of the registry.

hide_state_registries (bool (default: False)) – If True, prints a shortened summary without details of each state registry.

Print args used to setup a saved model.

dir_path (str) – Path to saved outputs.

prefix (str | None (default: None)) – Prefix of saved file names.

Prints setup kwargs used to produce a given registry.

registry – Registry produced by an AnnDataManager.

scvi.distributions.BetaBinomial

scvi.model.base.BaseMinifiedModeModelClass

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
BaseModelClass
```

Example 2 (unknown):
```unknown
BaseModelClass.adata
```

Example 3 (unknown):
```unknown
BaseModelClass.adata_manager
```

Example 4 (unknown):
```unknown
BaseModelClass.device
```

---

## MrVI Quick Start Tutorial

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/MrVI_tutorial.html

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

Example 3 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
```

Example 4 (unknown):
```unknown
# import inspect
# print(inspect.getsource(MRVI))
```

---

## Quick start

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/index_quick_start.html

**Contents:**
- Quick start
- Quick start#
    - Introduction to scvi-tools
    - Data loading and preparation

Introduction to scvi-tools Go through the typical steps of an scvi-tools workflow Quick start

Go through the typical steps of an scvi-tools workflow

Data loading and preparation Load, preprocess, and register data for use with scvi-tools Quick start

Load, preprocess, and register data for use with scvi-tools

Introduction to scvi-tools

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Querying the Human Lung Cell Atlas

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/query_hlca_knn.html

**Contents:**
- Querying the Human Lung Cell Atlas
- Contents
- Querying the Human Lung Cell Atlas#
- Download the reference files#
- Learn a neighbors index on reference latent space#
- Download query data#
- Loading the query model from the reference files#
- Combine embeddings#
- Visualize embeddings and predictions#

Here we demonstrate how to query the Human Lung Cell Atlas using scANVI, scArches, and scvi-hub.

Sikkema, Lisa, et al. “An integrated cell atlas of the human lung in health and disease.” bioRxiv (2022).

If you use this tutorial in your research we recommend citing the HLCA as well as scANVI, scArches, and scvi-tools, which can be found on the references page at Gayoso22, Lotfollahi21, Xu21 respectively.

This tutorial is adapted from a similar one presented by the HLCA authors.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

First we download the pre-trained scANVI model from the HuggingFace repo.

Here we create the neighbors index using PyNNDescent. We will use this later to classify query cells. PyNNDescent is an extremely fast approximate neighbors technique.

In the case of the HubModel instance above, we see that the data is in minified mode, meaning the count data is not actually in the object, and we only store a minified representation of the data. We see that we can access the mean of the embedding (latent_qzm) above.

In this tutorial we use the fresh, single-cell sample from the following publication:

Delorey, Toni M., et al. “COVID-19 tissue atlases reveal SARS-CoV-2 pathology and cellular targets.” Nature 595.7865 (2021): 107-113.

In principle at this stage you may load your own data. There are few important notes though:

Using the HLCA requires using Gene IDs for the query data

The query data should include batches in query_data.obs["dataset"]

It’s necessary to run query_data.obs["scanvi_label"] = "unlabeled" so that scvi-tools can properly register the query data.

Here we run prepare_query_anndata, which reorders the genes and pads any missing genes with 0s. This should generally be run before reference mapping with scArches to ensure data correctness.

Below we use the path to the model we downloaded from HuggingFace. While in most cases the model instance can be used instead of the path, here the reference model’s adata is in minified mode.

From above, we see that the model is expecting a labels key with the name "scanvi_label".

Here we use scArches/scANVI-specific query training arguments.

Now let’s store the predictions in the query embedding object. We reuse the PyNNDescent index from before, converting distances to affinities, and weighting the predictions using these affinities.

This follows the same approach used in the HLCA.

Now let’s filter our predictions on the uncertainty threshold, which is discussed in the HLCA manuscript.

In order for the notebook to run faster here, we recomment to swtich to RAPIDS (see https://docs.rapids.ai/install/). In this tutorial we will show how to visualrize the embeddings using UMAPs

Use pretrained models of scVI-hub for CELLxGENE

Use pretrained models of scVI-hub for Tahoe100M

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
```python
import os
import tempfile

import anndata
import numba
import numpy as np
import pandas as pd
import pooch
import pynndescent
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.hub import HubModel
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Train a scVI model using multiGPU

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/multiGPU.html

**Contents:**
- Train a scVI model using multiGPU
- Train a scVI model using multiGPU#

In this simple tutorial, we will show hot to train an scvi-tools model using multiGPU.

SCVI-Tools v1.3.0 now support training on a multi GPU system, which can significantly speed up training and allow you to handle larger datasets. It is supported only on Nvidia GPUs and DDP with CUDA backend.

We will start by downloading sample dataset and perform the standrad preprocessing

Lets compare the runtime of a single vs multigpu (X2) train for this small dataset (2 sessions of ddp cant be run in same session so we present the result of running single GPU here)

Here we will set specific parameters (accelerator, devices and strategy) to be able to run this tutorial in an interactive environment such as jupyter or colab notebooks

Model was trained and as can be seen faster than the single GPU version. If the data was larger we would have seen this gap increase. We will continue the down stream analysis in the same manner as was previously done in other tutorials (get the latent representation, save and load the model and plot umaps of the embeddings.

Using SHAP values and IntegratedGradients for cell type classification interpretability

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
import tempfile

import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.model import SCVI
```

Example 2 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection
```

Example 3 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

---

## Preprocessing datasets for analysis with scvi-tools

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/preprocessing.html

**Contents:**
- Preprocessing datasets for analysis with scvi-tools
- Contents
- Preprocessing datasets for analysis with scvi-tools#
- Dependencies#
- Imports and preparing files#
- scRNA-seq#
  - Relevant scRNA-seq Tutorials:#
  - Preprocessing#
- scATAC-seq#
  - Relevant scATAC-seq tutorials:#

In this tutorial, we go over several preprocessing techniques for different types of data used with scvi-tools models. Each section of this tutorial is independent from the other sections, and is relevant to other scvi-tools tutorials which use the same type of dataset. For example, the preprocessing techniques used in the scRNA-seq section of this tutorial are generally used in the scvi-tools scRNA-seq related tutorials. Relevant tutorials are linked in each section.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

You can modify file_name below to the name of the dataset you would like to preprocess. This file will end with .h5ad or .h5 depending on which model you plan to use.

The following tutorial uses the exact preprocessed dataset that results from this section:

Atlas-level integration of lung data

The following tutorials may not use the exact dataset, but the preprocessing steps should be very similar to what is covered in this section:

MrVI Quick Start Tutorial

Differential expression on C. elegans data

Annotation with CellAssign

Isolating perturbation-induced variations with contrastiveVI

Topic Modeling with Amortized LDA

Identification of zero-inflated genes

Integration of scRNA-seq data with substantial batch effects using sysVI

Seed labeling with scANVI

Benchmarking the scANVI fix

Integration and label transfer with Tabula Muris

Reference mapping with scvi-tools

Querying the Human Lung Cell Atlas

Decipher Quick Start Tutorial

Variational inference for RNA velocity with VeloVI

Here we demonstrate preprocessing of an scRNA-seq dataset using cells from the lung atlas integration task from the scIB manuscript.

This dataset was already processed as described in the scIB manuscript. Generally, models in scvi-tools expect data that has been filtered/aggregated in the same fashion as one would do with Scanpy/Seurat.

Another important thing to keep in mind is highly-variable gene selection. While scVI and scANVI both accomodate using all genes in terms of runtime, we usually recommend filtering genes for best integration performance. This will, among other things, remove batch-specific variation due to batch-specific gene expression.

We perform this gene selection using the Scanpy pipeline while keeping the full dimension normalized data in the adata.raw object. We obtain variable genes from each dataset and take their intersections.

This dataset already has counts stored in layers, and adata.X contains log transformed scran normalized expression. If this is not the case for your dataset, you can preserve the raw counts, then normalize and log transform them with

Below we perform gene selection while keeping the full dimension normalized data in adata.raw. We obtain variable genes from each dataset and take their intersections.

We see a warning about the data not containing counts. This is due to some of the samples in this dataset containing SoupX-corrected counts. scvi-tools models will run for non-negative real-valued data, but we strongly suggest checking that these possibly non-count values are intended to represent pseudocounts, and not some other normalized data, in which the variance/covariance structure of the data has changed dramatically.

The following tutorial uses the exact preprocessed dataset that results from this section:

PeakVI: Analyzing scATACseq data

The following tutorials may not use the exact dataset, but the preprocessing steps should be very similar to what is covered in this section:

PoissonVI: Analyzing quantitative scATAC-seq fragment counts

ScBasset: Analyzing scATACseq data

scBasset: Batch correction of scATACseq data

To demonstrate preprocessing of scATAC-seq data, we use a 5k PBMC sample dataset from 10X. We use the pooch package to download the data.

PeakVI expects as input an AnnData object with a cell-by-region matrix. There are various pipelines that handle preprocessing of scATACseq to obtain this matrix from the sequencing data. If the data was generated by 10X genomics, this matrix is among the standard outputs of CellRanger. Other pipelines, like SnapATAC and ArchR, also generate similar matrices.

In the case of 10X data, PeakVI has a special reader function scvi.data.read_10x_atac that reads the files and creates an AnnData object, demonstrated below. For conveniece, we also demonstrate how to initialize an AnnData object from scratch.

Throughout this tutorial, we use sample scATACseq data from 10X of 5K PBMCs.

We use Scanpy here to filter out peaks that are rarely detected, so that the model trains faster:

The following tutorial uses the exact preprocessed dataset that results from this section:

CITE-seq analysis with totalVI

The following tutorials may not use the exact dataset, but the preprocessing steps should be very similar to what is covered in this section:

CITE-seq reference mapping with totalVI

Integration of CITE-seq and scRNA-seq data

Here we demonstrate preprocessing of CITE-seq data on integrated PBMC10k and PBMC5k datasets available from 10X Genomics. We will subset to the 17 proteins shared between the datasets.

We make var names unique, store raw counts in layers, and normalize and log transform counts. Then we perform gene selection.

The following tutorials may not use the exact dataset, but the preprocessing steps should be very similar to what is covered in this section:

Joint analysis of paired and unpaired multiomic data with MultiVI

First we download three datasets from 10X to use in this section of the tutorial: multiome, scRNA-seq, and scATAC-seq. Importantly, MultiVI assumes that there are shared features between the datasets. This is trivial for gene expression datasets, which generally use the same set of genes as features. For ATAC-seq peaks, this is less trivial, and often requires preprocessing steps with other tools to get all datasets to use a shared set of peaks. That can be achieved with tools like SnapATAC, ArchR, and CellRanger in the case of 10X data.

MultiVI requires the datasets to use shared features. scATAC-seq datasets need to be processed to use a shared set of peaks.

Below we download 2 PBMC datasets from 10X:

Because mdata_expr only has one modality, we will add an atac modality, filled with zeros, so that when we concatenate the mudatas, the rna modality will be padded to have the same number of observations as the atac modality. MultiVI requires that all modalities are fully paired.

Below, we filter features for both modalities

The following tutorial uses the exact preprocessed dataset that results from this section:

Multi-resolution deconvolution of spatial transcriptomics

The following tutorials may not use the exact dataset, but the preprocessing steps should be very similar to what is covered in this section:

ResolVI to address noise and biases in spatial transcriptomics

Introduction to gimVI

Spatial mapping with Tangram

Stereoscope applied to left ventricule data

Mapping human lymph node cell types to 10X Visium with Cell2location

To demonstrate preprocessing for spatial transcriptomics, we use data from a comparative study of murine lymph nodes, comparing wild-type with a stimulation after injection of a mycobacteria. We have at disposal a 10x Visium dataset as well as a matching scRNA-seq dataset from the same tissue.

First, let’s load the single-cell data. We profiled immune cells from murine lymph nodes with 10x Chromium, as a control / case study to study the immune response to exposure to a mycobacteria (refer to DestVI paper for more info). It contains the raw counts (DestVI always takes raw counts as input).

Load the spatial data

Here we must ensure that the two datasets have a common gene subset.

Common Modelling Use Cases

Model hyperparameter tuning with scVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
INFO     scvi-colab: Installing scvi-tools.                                                                        
INFO     scvi-colab: Install successful. Testing import.
```

Example 3 (python):
```python
import os
import tempfile
from pathlib import Path

import anndata as ad
import mudata as md
import muon
import numpy as np
import pooch
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Using scvi-hub to upload pretrained scvi-tools models

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/scvi_hub_upload_and_large_files.html

**Contents:**
- Using scvi-hub to upload pretrained scvi-tools models
- Contents
- Using scvi-hub to upload pretrained scvi-tools models#
- Imports#
- Pretrain a demo model#
- Model Card and Metadata#
- Create a HubModel and upload it#
- Large training data#
- Model evaluation#

In this tutorial, we will see how to use scvi-tools to upload pretrained models onto Hugging Face. We will also see how to handle large training datasets.

If you have not already, make sure to refer to our scvi_hub_into_and_download tutorial, which is a pre-requisite to this one. It introduces Hugging Face (HF) and the scvi-hub, and describes how to use them for downloading pre-trained models from the HF Model Hub.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

Let’s start by adding the Python imports we need.

Let’s pretrain a model on some synthetic data which we’ll use to upload to the scvi-hub later.

To upload pretrained models, you’ll need to create an instance of the HubModel class and then simply call its push_to_huggingface_hub method.

As you can see from the API reference, the HubModel init function requires metadata and a Model Card. There are a few ways you can provide these:

The metadata can be either an instance of the HubMetadata class that contains the required metadata for this model, or a path to a JSON file on disk where this metadata can be read from.

The Model Card can be an instance of the HubModelCardHelper class created for this model, or an instance of the HF Model Card object, or a path to a Markdown file on disk where the model card can be read from.

You can also use the HubModelCardHelper class to create a Model Card from the scvi-tools template, then save it on disk and change it as you wish before passing its path into the HubModel class.

Here we’ll see how to create the HubMetadata and a Model Card from the data on disk.

Note: Suppose I wanted to change the content a little bit. To do that, I’d save the card to disk, change it manually as I wish, and then pass its path to HubModel.

Now we can create the HubModel and push it to the HF Model Hub:

To upload, you need to call:

We won’t do it here but will explain the parameters you need to pass:

repo_name: The name/id of your repo.

repo_token: The token you need to authenticate yourself to the HF Model Hub. It must have “write” permissions. You can get this from your HF account page. Read this article to find out how.

The token can either be passed in as plain text or as the full path to a file on disk where the token is stored.

repo_create: Whether you want scvi-tools to create the repo for you. If you want to create the repo yourself on the HF Model Hub or if it already exists, you can set this to False.

So far, all models we’ve seen have contained the dataset in the HF Hub Model object. However, in some cases, this is not possible — or desirable — if the training data is too large. For all files large than 5GB, you are prompted to store your training data on a separate storage and provide its URL to the HubModel. This will alert scvi-tools as to where to pull the data from when loading it (or the model) into memory.

There are four possible scenarios. Here we’re assuming that the minified data is <5GB which is very likely to not be the case.

Your training data is <5GB and it is not minified. 👉 In this case, both your model and data will be uploaded to the same HF Model.

Your training data is <5GB and it is minified. 👉 In this case, both your model and minified data will be uploaded to the same HF Model. Optionally, you can provide a link to your full (i.e., non-minified) training data.

Your training data is >=5GB and it is not minified. 👉 In this case, only your model will be uploaded to the HF Model. If you want to use your training data, then it is required to provide a link to it (this must be in the required metadata file, and can be present in the model card as well). When needed, scvi-tools will automatically download your training data from the link you registered.

Your training data is >=5GB and it is minified. 👉 In this case, both your model and minified data will be uploaded to the same HF Model. Optionally, you can provide a link to your full (i.e., non-minified) training data.

It is highly recommended to try to minify your data if possible. Please refer to our Minification tutorial for how to do that.

It is always possible to use another dataset than your training data. You can set model.adata prior to saving. However, the convention with scvi-hub is to provide access to the training data (full or minified form), so that users can reproduce the results of the model and perform their own analyses on the same data.

We recommend that you include some evaluation results in your Model Card. One way to do this is by using our scvi-criticism Python package. It provides a simple API to evaluate the goodness of fit of your model and generate various visualizations. Read more about it in the scvi-criticism documentation.

Using scvi-hub to download pretrained scvi-tools models

Use pretrained models of scVI-hub for CELLxGENE

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
```python
import os
import tempfile

import anndata
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.hub import HubMetadata, HubModel, HubModelCardHelper
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## ATAC-seq analysis in R

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/peakvi_in_R.html

**Contents:**
- ATAC-seq analysis in R
- Contents
- ATAC-seq analysis in R#
- Loading and processing data with Signac#
- Pre-processing#
- Computing QC metrics#
- Dimensionality reduction (PeakVI)#
  - Creating an AnnData object#
  - Run the standard PeakVI workflow#
- Create a gene activity matrix#

In this tutorial, we go over how to use scvi-tools functionality in R for analyzing ATAC-seq data. We will closely follow the PBMC tutorial from Signac, using scvi-tools when appropriate. In particular, we will

Use PeakVI for dimensionality reduction and differential accessiblity for the ATAC-seq data

Use scVI to integrate the unpaired ATAC-seq dataset with a match scRNA-seq dataset of PBMCs

This tutorial requires Reticulate. Please check out our installation guide for instructions on installing Reticulate and scvi-tools.

We follow the original tutorial to create the Seurat object with ATAC data.

For general pre-processing for various datatypes used by scvi-tools models, see the preprocessing tutorial.

We add gene annotation information to facilitate downstream functionality.

We compute the same QC metrics as the original tutorial. We leave it to the reader to follow the excellent Signac tutorial for understanding what these quantities represent.

We follow the standard workflow for converting between Seurat and AnnData.

The gene activity is used as an approximation of a gene expression matrix such that unpaired ATAC data can be integrated with RNA data. We recommend using this approach only for this unpaired case. Better results can be acheived if there is partially paired data, in which case MultiVI can be used.

We can integrate the gene activity matrix with annotated scRNA-seq data using scANVI.

First we download the Seurat-processed PBMC 10k dataset (as in their tutorial).

And we convert it to AnnData using sceasy again. Subsequently, we follow the standard scANVI workflow: pretraining with scVI then running scANVI.

We concatenated the RNA expression with the activity matrix using AnnData. Now we can see the last column is called “batch” and denotes which dataset each cell originated from.

Here we only use the prediction functionality of scANVI, but we also could have viewed an integrated representation of the ATAC and RNA using UMAP.

These labels should only serve as a starting point. Further inspection should always be performed. We leave this to the user, but will continue with these labels as a demonstration.

As PeakVI learns uncertainty around the observed data, it can be leveraged for differential accessibility analysis. First, let’s store the seurat cluster information back inside the AnnData.

Using our trained PEAKVI model, we call the differential_accessibility() (DA) method We pass predicted_ct to the groupby argument and compare between naive CD4s and CD14 monocytes.

The output of DA is a DataFrame with the bayes factors. Bayes factors > 3 have high probability of being differentially expressed. You can also set fdr_target, which will return the differentially expressed genes based on the posteior expected FDR.

CITE-seq analysis in R

Multi-resolution deconvolution of spatial transcriptomics in R

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
system("wget https://cf.10xgenomics.com/samples/cell-atac/1.0.1/atac_v1_pbmc_10k/atac_v1_pbmc_10k_filtered_peak_bc_matrix.h5")
system("wget https://cf.10xgenomics.com/samples/cell-atac/1.0.1/atac_v1_pbmc_10k/atac_v1_pbmc_10k_singlecell.csv")
system("wget https://cf.10xgenomics.com/samples/cell-atac/1.0.1/atac_v1_pbmc_10k/atac_v1_pbmc_10k_fragments.tsv.gz")
system("wget https://cf.10xgenomics.com/samples/cell-atac/1.0.1/atac_v1_pbmc_10k/atac_v1_pbmc_10k_fragments.tsv.gz.tbi")
```

Example 2 (unknown):
```unknown
library(Signac)
library(Seurat)
library(GenomeInfoDb)
library(EnsDb.Hsapiens.v75)
library(ggplot2)
library(patchwork)
set.seed(1234)
```

Example 3 (unknown):
```unknown
counts <- Read10X_h5(filename = "atac_v1_pbmc_10k_filtered_peak_bc_matrix.h5")
metadata <- read.csv(
  file = "atac_v1_pbmc_10k_singlecell.csv",
  header = TRUE,
  row.names = 1
)

chrom_assay <- CreateChromatinAssay(
  counts = counts,
  sep = c(":", "-"),
  genome = 'hg19',
  fragments = 'atac_v1_pbmc_10k_fragments.tsv.gz',
  min.cells = 10,
  min.features = 200
)

pbmc <- CreateSeuratObject(
  counts = chrom_assay,
  assay = "peaks",
  meta.data = metadata
)
```

Example 4 (unknown):
```unknown
An object of class Seurat 
87561 features across 8728 samples within 1 assay 
Active assay: peaks (87561 features, 0 variable features)
```

---

## Multi-resolution deconvolution of spatial transcriptomics

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/spatial/DestVI_tutorial.html

**Contents:**
- Multi-resolution deconvolution of spatial transcriptomics
- Contents
- Multi-resolution deconvolution of spatial transcriptomics#
- Data loading & processing#
- Fit the scLVM#
- Deconvolution with stLVM#
- Cell type proportions#
- Intra cell type information#
- Example with B cells; and differential expression#

In this tutorial, we through the steps of applying DestVI for deconvolution of 10x Visium spatial transcriptomics profiles using an accompanying single-cell RNA sequencing data.

Spatial transcriptomics technologies are currently limited, because their resolution is limited to niches (spots) of sizes well beyond that of a single cell. Although several pipelines proposed joint analysis with single-cell RNA-sequencing (scRNA-seq) to alleviate this problem they are limited to a discrete view of cell type proportion inside every spot. This limitation becomes critical in the common case where, even within a cell type, there is a continuum of cell states. We present Deconvolution of Spatial Transcriptomics profiles using Variational Inference (DestVI), a probabilistic method for multi-resolution analysis for spatial transcriptomics that explicitly models continuous variation within cell types.

Plan for this tutorial:

Training the single-cell model (scLVM) to learn a basis of gene expression on the scRNA-seq data

Training the spatial model (stLVM) to perform the deconvolution

Visualize the learned cell type proportions

Run our automated pipeline

Dig into the intra cell type information

Run cell-type specific differential expression

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

First, let’s load the single-cell data. We profiled immune cells from murine lymph nodes with 10x Chromium, as a control / case study to study the immune response to exposure to a mycobacteria (refer to our paper for more info). We provide the preprocessed data from our reproducibility repository: it contains the raw counts (DestVI always takes raw counts as input).

Let’s download our data from a comparative study of murine lymph nodes, comparing wild-type with a stimulation after injection of a mycobacteria. We have at disposal a 10x Visium dataset as well as a matching scRNA-seq dataset from the same tissue.

Below we download the already preprocessed datasets. To see the exact preprocssing procedure on these datasets, please see the spatial section of the preprocessing tutorial:

preprocessing tutorial

We clustered the single-cell data by major immune cell types. DestVI can resolve beyond discrete clusters, but need to work with an existing level of clustering. A rule of thumb to keep in mind while clsutering is that DestVI assumes only a single state from each cell type exists in each spot. For example, resting and inflammed monocytes cannot co-exist in one unique spot according to our assumption. Users may cluster their data so that this modeling assumption is as accurate as possible.

In order to learn cell state specific gene expression patterns, we will fit the single-cell Latent Variable Model (scLVM) to single-cell RNA sequencing data from the same tissue.

As a first step, we embed our data using a cell type conditional VAE. We pass the layer containing the raw counts and the labels key. We train this model without reweighting the loss by the cell type abundance. Training will take around 5 minutes in a Colab GPU session.

Note that model converges quickly. Over experimentation with the model drastically reducing the number of epochs leads to decreased performance and performance deteriorates as max_epochs<200.

As a second step, we train our deconvolution model: spatial transcriptomics Latent Variable Model (stLVM). We setup the DestVI model using the counts layer in st_adata that contains the raw counts. We then pass the trained CondSCVI model and generate a new model based on st_adata and sc_model using DestVI.from_rna_model.

The decoder network architecture will be generated from sc_model. Two neural networks are initiated for cell type proportions and gamma value amortization. Training will take around 5 minutes in a Colab GPU session.

Potential adaptations of DestVI.from_rna_model are:

increasing vamp_prior_p leads to less gradual changes in gamma values

more discretized values. Increasing l1_sparsity will lead to sparser results for cell type proportions.

Although we recommend using similar sequencing technology for both assays, consider changing beta_weighting_prior otherwise.

Technical Note: During inference, we adopt a variational mixture of posterior as a prior to enforce gamma values in stLVM match scLVM (see details in original publication). This empirical prior is based on cell type specific subclustering (using k-means to find vamp_prior_p clusters) of the posterior distribution in latent space for every cell.

Note that model converges quickly. Over experimentation with the model drastically reducing the number of epochs leads to decreased performance and we advocate against max_epochs<1000.

The output of DestVI has two resolution. At the broader resolution, DestVI returns the cell type proportion in every spot. At the more granular resolution, DestVI can impute cell type specific gene expression in every spot.

We extract the computed cell type proportions and display them in spatial embedding. These values are directly calculated by normalized the spot-level parameters from the stLVM model.

Because the inference of cell type specific gene expression is prone to error when the cell type is not present in a spot, and because the cell type proportion values estimated by stLVM are not sparse, we provide an automated way of thresholding them. For follow-up analysis we recommend checking these threshold values and adjust them for each cell type.

This part of the software is not directly available in scvi-tools, but instead in the util package destvi_utils (installable from GitHub; refer to the top of this tutorial).

The destvi_utils package is not compatable with the current version of scvi-tools. This will be fixed in an upcoming release. Until then, the dest_utils dependent code will not run.

ct_thresholds = destvi_utils.automatic_proportion_threshold( st_adata, ct_list=ct_list, kind_threshold=”secondary” )

In terms of cell type location, we observe a strong compartimentalization of the cell types in the lymph node (B cells / T cells), as expected. We also observe a differential localization of the monocytes (refer to the paper for further details).

At the heart of DestVI is a multitude of latent variables (5 per cell type per spots). We refer to them as “gamma”, and we may manually examine them for downstream analysis

Because those values may be hard to examine manually for end-users, we presented in the manuscript several methods for prioritizing the study of different cell types (based on spatially-weighted PCA and Hotspot). Below we provide the result of our automated pipeline with the spatially-weighted PCA.

More precisely, for de novo detection of spatial patterns, we study the gamma space and use a spatially-informed PCA to find the spatial axis of variation in this gamma space. We use EnrichR to functionally annotate these genes. In particular, we recover enrichment of IFN genes across monocytes as well as B cells

The function explore_gamma_space operates as follow, for each cell type individually:

Select all the spots with proportions beyond the magnitude threshold,

Calculate the spot-specific cell-type-specific embeddings gamma,

Calculate the first two principal vectors of those gamma values, weighted by the spatial coordinates,

Project all the embeddings (considered spots, and single-cell profiles) onto this 2D space,

Map each spot (or cell) to a specific color via its 2d coordinate, using the cmap2d package

Plot (A) the color of every spot in spatial coordinates (B) the color of every spot in sPC space (C) the color of every single cell in sPC space

Calculate genes enriched in each direction and group into pathways with EnrichR

destvi_utils.explore_gamma_space( st_model, sc_model, ct_list=ct_list, ct_thresholds=ct_thresholds)

We anticipate this to be a valuable ressource for formulating scientific hypotheses from ST data.

First, we display the genes identified via the pipeline as well as Hotspot (see manuscript), using the B-cell-specific gene expression values imputed by DestVI.

Second, we apply a Kolmogorov-Smirnov test on the generated counts to study the differential expression of B cells in the exposed lymph nodes, between the interfollicular area (IFA) and the rest. We display the identified IFN genes in a Volcano plot and see significant upregulation in the IFA area of exposed lymph nodes.

ct = “B cells” imputation = st_model.get_scale_for_ct(ct) color = np.log(1 + 1e5 * imputation[“Ifit3”].values) threshold = 4

mask = np.logical_and( np.logical_or(st_adata.obs[“LN”] == “TC”, st_adata.obs[“LN”] == “BD”), color > threshold, ).values

mask2 = np.logical_and( np.logical_or(st_adata.obs[“LN”] == “TC”, st_adata.obs[“LN”] == “BD”), color < threshold, ).values

_ = destvi_utils.de_genes( st_model, mask=mask, mask2=mask2, threshold=ct_thresholds[ct], ct=ct, key=”IFN_rich” )

display(st_adata.uns[“IFN_rich”][“de_results”].head(10))

destvi_utils.plot_de_genes( st_adata, interesting_genes=[“Ifit3”, “Ifit3b”, “Ifit1”, “Isg15”, “Oas3”, “Usp18”, “Isg20”], key=”IFN_rich”, )

scVIVA for representing cells and their environment in spatial transcriptomics

Introduction to gimVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
#!pip install --quiet git+https://github.com/yoseflab/destvi_utils.git@main
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

[notice] A new release of pip is available: 25.0.1 -> 25.1.1
[notice] To update, run: pip install --upgrade pip
```

Example 3 (python):
```python
import os
import tempfile

# import destvi_utils
import matplotlib.pyplot as plt
import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.model import CondSCVI, DestVI
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Variational inference for RNA velocity with VeloVI

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/velovi.html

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
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvelo as scv
import seaborn as sns
import torch
from velovi import VELOVI, preprocess_data
```

Example 3 (unknown):
```unknown
adata = scv.datasets.pancreas()
```

Example 4 (unknown):
```unknown
scv.pp.filter_and_normalize(adata, min_shared_counts=30, n_top_genes=2000)
scv.pp.moments(adata, n_pcs=30, n_neighbors=30)
```

---

## Use pretrained models of scVI-hub for Tahoe100M

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/Tahoe100.html

**Contents:**
- Use pretrained models of scVI-hub for Tahoe100M
- Contents
- Use pretrained models of scVI-hub for Tahoe100M#
- Get the data#
- Get the latent space#
- Exploritory Analysis#
  - Visualization with batch correction (scVI)#
  - Visualization PCA#
  - Clustering on the scVI latent space#
  - SCANVI#

This notebook represent an example of how to perform downstream anaylsis on a pretrained SCVI model that was minified and saved in a model hub. In this case we use the model that was trained based on the Tahoe100M dataset , by Vevo Therapuetics. See link to model hub here

Loading the minified data from AWS

Setting up minified model with minified data

Visualize the latent space

Perform differential expression and visualize with interactive volcano plot and heatmap using Plotly

We start by downloading the model from its hub. Note that the model is very large therefore it will take time to being download.

We can see the model card

We will extract he model and the minifed adata

In order to save time we will subset the data even further

Running scanvi from the scvi model will require the original counts matrix and cant be done, as count matrix is all 0.

See the predictions confusion matrix

We create the scanvi embeddings as well (if model was trained)

While we only have access to the minified data, we can still perform downstream analysis using the generative part of the model. For example here, we will do it on a cluster of DMSO_TF controls vs the drug Harringtonine that is used for protein synthesis inhibitor per the cell line CVCL_0459 which is typicaly associated with Lung large cell carcinoma, a sub type of NSCLC. We also choose to use the sub group of G2M cell cycle phase.

scVI provides several options to identify the two populations of interest.

A simple DE analysis can then be performed using the following command

Volcano plot with p-values

We will use external gene annotations data base to extend our data

display volcano plot Harringtonine vs controls volcano plot for a specific cell line and cycle

Display generated counts from scVI model, for top 4 genes

Perform DE between each cell line and/or drug vs all other cell lines and/or drigs and make a dotplot of the result. In order to do this we will have to use a subset of data (both cells and genes) to save time.

Run advance models on this data such as SCANVI, MrVI using the AnnCollector dataloader.

Querying the Human Lung Cell Atlas

Common Modelling Use Cases

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import scvi.hub
import seaborn as sns
import torch
```

Example 2 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 3 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 4 (unknown):
```unknown
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

---

## Quick start tutorial for CytoVI

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/cytometry/CytoVI_batch_correction_tutorial.html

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

Example 3 (unknown):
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

Example 4 (unknown):
```unknown
['/tmp/tmprzdyr5_y/Nunez_PBMCs_batch1.fcs',
 '/tmp/tmprzdyr5_y/Nunez_PBMCs_batch2.fcs']
```

---

## Joint analysis of paired and unpaired multiomic data with MultiVI

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/MultiVI_tutorial.html

**Contents:**
- Joint analysis of paired and unpaired multiomic data with MultiVI
- Contents
- Joint analysis of paired and unpaired multiomic data with MultiVI#
- Data acquisition#
- Setup and Training MultiVI#
- Save and Load MultiVI models#
- Extracting and visualizing the latent space#
- Impute missing modalities#

MultiVI is used for the joint analysis of scRNA and scATAC-seq datasets that were jointly profiled (multiomic / paired) and single-modality datasets (only scRNA or only scATAC). MultiVI uses the paired data as an anchor to align and merge the latent spaces learned from each individual modality.

This tutorial walks through how to read multiomic data, create a joint object with paired and unpaired data, set-up and train a MultiVI model, visualize the resulting latent space, and run differential analyses.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

First we download a sample multiome dataset from 10X, which we have preprocessed in a way similar to what is demonstrated in the scvi-tools preprocessing tutorial (Note: the exact dataset was not used in the preprocessing tutorial). We’ll use this throughout this tutorial. Importantly, MultiVI assumes that there are shared features between the datasets. This is trivial for gene expression datasets, which generally use the same set of genes as features. For ATAC-seq peaks, this is less trivial, and often requires preprocessing steps with other tools to get all datasets to use a shared set of peaks. That can be achieved with tools like SnapATAC, ArchR, and CellRanger in the case of 10X data.

MultiVI requires the datasets to use shared features. scATAC-seq datasets need to be processed to use a shared set of peaks.

The original 10X dataset has been modified to remove some modality specific data such that 1/3 of the cells contain just gene expression data, 1/3 contain both gene expression and peaks data, and the remaining 1/3 of cells contain just peaks. The modification was done in order to demonstrate MultiVI’s ability to mix multimodal and single-modal data. The dataset has 12012 cells total

Below we download the already preprocessed dataset.

MultiVI requires the features to be ordered so that genes appear before genomic regions. This must be enforced by the user.

We can now set up and train the MultiVI model!

First, we need to setup the Anndata object using the setup_mudata function. At this point we specify any batch annotation that the model would account for. Importantly, the main batch annotation, specific by batch_key, should correspond to the modality of the cells.

Other batch annotations (e.g if there are multiple ATAC batches) should be provided using the categorical_covariate_keys.

The actual values of categorical covariates (include batch_key) are not important, as long as they are different for different samples. I.e it is not important to call the expression-only samples “expression”, as long as they are called something different than the multi-modal and accessibility-only samples.

MultiVI requires the main batch annotation to correspond to the modality of the samples. Other batch annotation, such as in the case of multiple RNA-only batches, can be specified using categorical_covariate_keys.

When creating the object, we need to specify how many of the features are genes, and how many are genomic regions. This is so MultiVI can determine the exact architecture for each modality.

Saving and loading models is similar to all other scvi-tools models, and is very straight forward:

We can now use the get_latent_representation to get the latent space from the trained model, and visualize it using scanpy functions:

In a well-mixed space, MultiVI can seamlessly impute the missing modalities for single-modality cells. First, imputing expression and accessibility is done with get_normalized_expression and get_accessibility_estimates, respectively.

We’ll demonstrate this by imputing gene expression for all cells in the dataset (including those that are ATAC-only cells):

We can demonstrate this on some known marker genes:

First, T-cell marker CD3.

Next, NK-Cell marker gene NCAM1 (CD56):

Finally, B-Cell Marker MS4A1:

All three marker genes clearly identify their respective populations. Importantly, the imputed gene expression profiles are stable and consistent within that population, even though many of those cells only measured the ATAC profile of those cells.

Integration of CITE-seq and scRNA-seq data

Spatial transcriptomics

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

[notice] A new release of pip is available: 25.0.1 -> 25.1.1
[notice] To update, run: pip install --upgrade pip
```

Example 3 (unknown):
```unknown
import os
import tempfile

import muon
import numpy as np
import requests
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Integrating datasets with scVI in R

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/scvi_in_R.html

**Contents:**
- Integrating datasets with scVI in R
- Contents
- Integrating datasets with scVI in R#
- Loading and processing data with Seurat#
- Converting Seurat object to AnnData#
- Setup our AnnData for training#
- Getting the latent represenation and visualization#
- Finding differentially expressed genes with scVI latent space#
- Integrating datasets with scVI#
  - Session Info Summary#

In this tutorial, we go over how to use basic scvi-tools functionality in R. However, for more involved analyses, we suggest using scvi-tools from Python. Checkout the Scanpy_in_R tutorial for instructions on converting Seurat objects to anndata.

This tutorial requires Reticulate. Please check out our installation guide for instructions on installing Reticulate and scvi-tools.

We follow the basic Seurat tutorial for loading data and selecting highly variable genes.

Note: scvi-tools requires raw gene expression

scvi-tools relies on the AnnData object. Here we show how to convert our Seurat object to anndata for scvi-tools.

Reticulate allows us to call Python code from R, giving the ability to use all of scvi-tools in R. We encourage you to checkout their documentation and specifically the section on type conversions in order to pass arguments to Python functions.

In this section, we show how to setup the AnnData for scvi-tools, create the model, train the model, and get the latent representation. For a more in depth description of setting up the data, you can checkout our introductory tutorial as well as our data loading tutorial.

Here we get the latent representation of the model and save it back in our Seurat object. Then we run UMAP and visualize.

First, we put the seurat clusters into our original anndata.

Using our trained SCVI model, we call the differential_expression() method We pass seurat_clusters to the groupby argument and compare between cluster 1 and cluster 2.

The output of DE is a DataFrame with the bayes factors. Bayes factors > 3 have high probability of being differentially expressed. You can also set fdr_target, which will return the differentially expressed genes based on the posteior expected FDR.

Here we integrate two datasets from Seurat’s Immune Alignment Vignette.

Using Python in R with reticulate

CITE-seq analysis in R

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
# install.packages("Seurat")
# install.packages("reticulate")
# install.packages("cowplot")
# install.packages("devtools")

# devtools::install_github("satijalab/seurat-data")
# SeuratData::InstallData("pbmc3k")
# install.packages("https://seurat.nygenome.org/src/contrib/ifnb.SeuratData_3.0.0.tar.gz", repos = NULL, type = "source") 
# SeuratData::InstallData("ifnb")

# devtools::install_github("cellgeni/sceasy")
```

Example 2 (unknown):
```unknown
# We will work within the Seurat framework
library(Seurat)
library(SeuratData)
data("pbmc3k")
pbmc <- pbmc3k

pbmc <- NormalizeData(pbmc, normalization.method = "LogNormalize", scale.factor = 10000)
pbmc[["percent.mt"]] <- PercentageFeatureSet(pbmc, pattern = "^MT-")
pbmc <- subset(pbmc, subset = nFeature_RNA > 200 & nFeature_RNA < 2500 & percent.mt < 5)
pbmc <- FindVariableFeatures(pbmc, selection.method = "vst", nfeatures = 2000)
top2000 <- head(VariableFeatures(pbmc), 2000)
pbmc <- pbmc[top2000]


print(pbmc) # Seurat object
```

Example 3 (unknown):
```unknown
An object of class Seurat 
2000 features across 2638 samples within 1 assay 
Active assay: RNA (2000 features, 2000 variable features)
```

Example 4 (unknown):
```unknown
library(reticulate)
library(sceasy)

sc <- import("scanpy", convert = FALSE)
scvi <- import("scvi", convert = FALSE)
```

---

## CITE-seq analysis with totalVI

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/totalVI.html

**Contents:**
- CITE-seq analysis with totalVI
- Contents
- CITE-seq analysis with totalVI#
- Imports and data loading#
  - Load mudata#
  - Setup mudata#
- Prepare and run model#
- Analyze outputs#
  - Visualize denoised protein values#
  - Visualize probability of foreground#

With totalVI, we can produce a joint latent representation of cells, denoised data for both protein and RNA, integrate datasets, and compute differential expression of RNA and protein. Here we demonstrate this functionality with an integrated analysis of PBMC10k and PBMC5k, datasets of peripheral blood mononuclear cells publicly available from 10X Genomics subset to the 14 shared proteins between them. The same pipeline would generally be used to analyze a single CITE-seq dataset.

If you use totalVI, please consider citing:

Gayoso, A., Steier, Z., Lopez, R., Regier, J., Nazor, K. L., Streets, A., & Yosef, N. (2021). Joint probabilistic modeling of single-cell multi-omic data with totalVI. Nature Methods, 18(3), 272-282.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

For this tutorial we use an integrated PBMC10k and PBMC5k dataset available from 10X Genomics. To see the exact preprocessing that was done, or to preprocess your own CITE-seq dataset for use with scvi-tools models, see our preprocessing tutorial.

Now we run setup_mudata, which is the MuData analog to setup_anndata. The caveat of this workflow is that we need to provide this function which modality of the mdata object contains each piece of data. So for example, the batch information is in mdata.mod["rna"].obs["batch"]. Therefore, in the modalities argument below we specify that the batch_key can be found in the "rna_subset" modality of the MuData object.

Notably, we provide protein_layer=None. This means scvi-tools will pull information from .X from the modality specified in modalities ("protein" in this case). In the case of RNA, we want to use the counts, which we stored in mdata.mod["rna"].layers["counts"].

Note: wasn’t sure if I should combine two datasets similar to the current tutorial. Otherwise I assume I don’t specify a batch key if there’s just one dataset?

Specify the modality of each argument via the modalities dictionary, which maps layer/key arguments to MuData modalities.

For the rest of this tutorial we will use the model with the external data we loaded.

We will plot the loss curves for training and validation using auto alignment for the yaxis

We use Scanpy and muon for clustering and visualization after running totalVI. It’s also possible to save totalVI outputs for an R-based workflow.

Now we can compute clusters and visualize the latent space.

We can now use muon plotting functions which can pull data from either modality of the MuData object. We will show the umap of the model embeddings with leiden clusters (and batch inegration of the datasets if exists). Following that we will show the denoised protein values and the foreground probability of the 14 protein listed.

Here we visualize the probability of foreground for the first 14 proteins in the list and cell (projected on UMAP). Some proteins are easier to disentangle than others. Some proteins end up being “all background”. For example, CD15 does not appear to be captured well, when looking at the denoised values above we see little localization in the monocytes.

While the foreground probability could theoretically be used to identify cell populations, we recommend using the denoised protein expression, which accounts for the foreground/background probability, but preserves the dynamic range of the protein measurements. Consequently, the denoised values are on the same scale as the raw data and it may be desirable to take a transformation like log or square root.

By viewing the foreground probability, we can get a feel for the types of cells in our dataset. For example, it’s very easy to see a population of monocytes based on the CD14 foregroud probability.

Here we do a one-vs-all DE test, where each cluster is tested against all cells not in that cluster. The results for each of the one-vs-all tests is concatenated into one DataFrame object. Inividual tests can be sliced using the “comparison” column. Genes and proteins are included in the same DataFrame.

We do not recommend using totalVI denoised values in other differential expression tools, as denoised values are a summary of a random quantity. The totalVI DE test takes into account the full uncertainty of the denoised quantities.

We can also use general scanpy visualization functions

Matrix plot displays totalVI denoised protein expression per leiden cluster.

This is a selection of some of the markers that turned up in the RNA DE test.

Reference mapping with SCVI-Tools

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet "scipy==1.14"
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

[notice] A new release of pip is available: 25.0.1 -> 25.1.1
[notice] To update, run: pip install --upgrade pip
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

[notice] A new release of pip is available: 25.0.1 -> 25.1.1
[notice] To update, run: pip install --upgrade pip
```

Example 3 (unknown):
```unknown
import os
import tempfile

import matplotlib.pyplot as plt
import muon
import numpy as np
import requests
import scanpy as sc
import scipy
import scvi
import seaborn as sns
import torch
```

Example 4 (unknown):
```unknown
scipy.__version__
```

---

## CITE-seq reference mapping with totalVI

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/totalVI_reference_mapping.html

**Contents:**
- CITE-seq reference mapping with totalVI
- Contents
- CITE-seq reference mapping with totalVI#
- Building a reference model#
  - Prepare and run model#
  - Train a classifier on the latent space#
  - Inspect reference model#
- Map query data#
  - Preprocessing#
  - Query model training#

With totalVI, we can train a reference model that can be used for mapping new query data. Here we dive into this functionality.

If you use totalVI, please consider citing:

Gayoso, A., Steier, Z., Lopez, R., Regier, J., Nazor, K. L., Streets, A., & Yosef, N. (2021). Joint probabilistic modeling of single-cell multi-omic data with totalVI. Nature Methods, 18(3), 272-282.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

This dataset was filtered as described in the scvi-tools manuscript (low quality cells, doublets, lowly expressed genes, etc.).

Here we use the argument mask_protein_batches=5. What this does is treats the protein data in 5/24 of the batches in this dataset as missing. This will help totalVI integrate query data that has a subset of the proteins measured in this dataset or no proteins at all (i.e., just scRNA-seq data).

Here we use the scArches-specific totalVI parameters, as shown in the scArches tutorial.

Rather than training the model here, which would take 1 hour, we instead download a pretrained object.

The representation of the reference data will not change when the model gets updated with query data. Therefore, we can train any simple classifier on the latent space. Here we use a Random Forest from scikit-learn.

By storing the classifier object in our totalVI instance (and giving it an attribute that ends with _), we can automatically save and load this classifier along with our model.

We can view the latent space using UMAP and plot the study-derived cell type labels.

Here we use the umap API instead of scanpy so that we can later use the same umap object on the query data.

Now we download our query data and cover the preprocessing necessary to map with our reference model.

In this case our query data are also PBMCs and come from the following study:

Arunachalam, Prabhu S., et al. “Systems biological assessment of immunity to mild versus severe COVID-19 infection in humans.” Science 369.6508 (2020): 1210-1220.

This dataset is also CITE-seq, but contains a subset of the proteins of the reference data.

First we remove any doublets from the query dataset using Scrublet. This has to be run per batch, which in this dataset is denoted with "set".

Next we do the following:

Store the counts in a layer, perform standard preprocessing

Add blank metadata that we will later fill in with predicted labels

Rename the batch key to correspond to the reference data

Add proteins with all 0 counts for the missing proteins in this query dataset

For later visualization, we add some metadata to denote whether the dataset is reference of query

And now we retrieve the latent representation for the query data

We can use the random forest that we previously trained using the latent representation of the query data in the updated model!

Now we plot the predicted labels and the labels from the query study (here denoted as "final_clust_review") on the UMAP coordinated used in the query study. We can see that we have an overall strong concordance, but also some important differences. For example, the study found a population of monocytes with interferon signaling, but as the reference contains no such cell type, it can only predict them to be CD14 monocytes.

We can also use the same UMAP operator from the reference step to visualize our query data.

And finally we can combine the umaps together and visualize jointly.

Reference mapping with SCVI-Tools

Integration of CITE-seq and scRNA-seq data

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv
```

Example 3 (python):
```python
import os
import tempfile
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pooch
import scanpy as sc
import scrublet as scr
import scvi
import seaborn as sns
import torch
import umap
from scvi.model import TOTALVI
from sklearn.ensemble import RandomForestClassifier
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Tutorials

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/index.html

**Contents:**
- Tutorials
- Tutorials#
    - Introduction to scvi-tools
    - Data loading and preparation
    - Atlas-level integration of lung data
    - MrVI Quick Start Tutorial
    - Notebook not found, path tried: /home/docs/checkouts/readthedocs.org/user_builds/scvi/checkouts/stable/docs/tutorials/notebooks/scrna/MrVI_tutorial_torch.ipynb
    - Benchmarking the scANVI fix
    - Seed labeling with scANVI
    - Integration and label transfer with Tabula Muris

The easiest way to get familiar with scvi-tools is to follow along with our tutorials. Many are also designed to work seamlessly in Google Colab, a free cloud computing platform. Tutorials by default work with the latest installable version of scvi-tools. To view older tutorials, change the documentation version using the tab at the bottom of the left sidebar.

For questions about using scvi-tools, or broader questions about modeling data, please use our forum. Checkout the ecosystem for additional models powered by scvi-tools.

Introduction to scvi-tools Go through the typical steps of an scvi-tools workflow Quick start

Go through the typical steps of an scvi-tools workflow

Data loading and preparation Load, preprocess, and register data for use with scvi-tools Quick start

Load, preprocess, and register data for use with scvi-tools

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

PeakVI: Analyzing scATACseq data Go through the PeakVI workflow to analyze a scATAC-seq dataset ATAC-seq

Go through the PeakVI workflow to analyze a scATAC-seq dataset

PoissonVI: Analyzing quantitative scATAC-seq fragment counts Go through the PoissonVI workflow to analyze scATAC-seq data using quantitative fragment counts ATAC-seq

Go through the PoissonVI workflow to analyze scATAC-seq data using quantitative fragment counts

ScBasset: Analyzing scATACseq data Go through the scBasset workflow to analyze a scATAC-seq dataset ATAC-seq

Go through the scBasset workflow to analyze a scATAC-seq dataset

scBasset: Batch correction of scATACseq data Use scBasset to integrate data across several samples ATAC-seq

Use scBasset to integrate data across several samples

Integrating single-cell methylation data from different scBS-seq experiments with methylVI Correct batch effects in across different scBS-seq experiments with methylVI scBS-seq

Correct batch effects in across different scBS-seq experiments with methylVI

CITE-seq analysis with totalVI Go through the totalVI workflow to analyze CITE-seq datasets Multimodal

Go through the totalVI workflow to analyze CITE-seq datasets

Reference mapping with SCVI-Tools Map cells from a query dataset to the latent space of a reference dataset with the scArches method Multimodal

Map cells from a query dataset to the latent space of a reference dataset with the scArches method

CITE-seq reference mapping with totalVI Use totalVI to train a reference model and map CITE-seq query data Multimodal

Use totalVI to train a reference model and map CITE-seq query data

Integration of CITE-seq and scRNA-seq data Use totalVI to integrate CITE-seq and scRNA-seq datasets Multimodal

Use totalVI to integrate CITE-seq and scRNA-seq datasets

Joint analysis of paired and unpaired multiomic data with MultiVI Go through the MultiVI workflow to perform joint analysis of paired and unpaired multi omic data Multimodal

Go through the MultiVI workflow to perform joint analysis of paired and unpaired multi omic data

ResolVI to address noise and biases in spatial transcriptomics Use resolVI to correct cellular-resolved spatial transcriptomics data. Spatial transcriptomics

Use resolVI to correct cellular-resolved spatial transcriptomics data.

Spatial transcriptomics

scVIVA for representing cells and their environment in spatial transcriptomics Stratify spatial transcriptomics data into niche-aware cell states with scVIVA Spatial transcriptomics

Stratify spatial transcriptomics data into niche-aware cell states with scVIVA

Spatial transcriptomics

Multi-resolution deconvolution of spatial transcriptomics Perform multi-resolution analysis on spatial transcriptomics data with DestVI Spatial transcriptomics

Perform multi-resolution analysis on spatial transcriptomics data with DestVI

Spatial transcriptomics

Introduction to gimVI Use gimVI to impute missing genes in spatial data Spatial transcriptomics

Use gimVI to impute missing genes in spatial data

Spatial transcriptomics

Spatial mapping with Tangram Use Tangram to map spatial transcriptomics data Spatial transcriptomics

Use Tangram to map spatial transcriptomics data

Spatial transcriptomics

Stereoscope applied to left ventricule data Go through the Stereoscope workflow to map single-cell data Spatial transcriptomics

Go through the Stereoscope workflow to map single-cell data

Spatial transcriptomics

Mapping human lymph node cell types to 10X Visium with Cell2location Spatially map lymph node cell types using Cell2location Spatial transcriptomics

Spatially map lymph node cell types using Cell2location

Spatial transcriptomics

Quick start tutorial for CytoVI Correct batch effects in cytometry data experiments with cytoVI Cytometry

Correct batch effects in cytometry data experiments with cytoVI

Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI Perform multi-panel integration and downstream advanced analysis with CytoVI Cytometry

Perform multi-panel integration and downstream advanced analysis with CytoVI

Using scvi-hub to download pretrained scvi-tools models Learn how to use Hugging Face and scvi-hub to download pretrained scvi-tools models Model hub

Learn how to use Hugging Face and scvi-hub to download pretrained scvi-tools models

Using scvi-hub to upload pretrained scvi-tools models Learn how to upload pretrained scvi-tools models to Hugging Face Model hub

Learn how to upload pretrained scvi-tools models to Hugging Face

Use pretrained models of scVI-hub for CELLxGENE Perform analysis of a CELLxGENE dataset using a pretrained model from scVI-hub Model hub

Perform analysis of a CELLxGENE dataset using a pretrained model from scVI-hub

Querying the Human Lung Cell Atlas Use scANVI, scArches, and scvi-hub to query the Human Lung Cell Atlas Model hub

Use scANVI, scArches, and scvi-hub to query the Human Lung Cell Atlas

Use pretrained models of scVI-hub for Tahoe100M Query pre-trained SCVI model that was trained over Tahoe100M cells dataset and stored on hub Model hub

Query pre-trained SCVI model that was trained over Tahoe100M cells dataset and stored on hub

Preprocessing datasets for analysis with scvi-tools Learn how to preprocess various types of data for use with scvi-tools models. Common Modelling Use Cases

Learn how to preprocess various types of data for use with scvi-tools models.

Common Modelling Use Cases

Model hyperparameter tuning with scVI Automatically find optimal set of hyperparameters using autotune. Common Modelling Use Cases

Automatically find optimal set of hyperparameters using autotune.

Common Modelling Use Cases

Minification Minify a dataset by replacing count data with the model’s estimated parameters of the latent posterior distribution Common Modelling Use Cases

Minify a dataset by replacing count data with the model’s estimated parameters of the latent posterior distribution

Common Modelling Use Cases

Using SHAP values and IntegratedGradients for cell type classification interpretability Use integrated gradient or SHAP values for model explainability Common Modelling Use Cases

Use integrated gradient or SHAP values for model explainability

Common Modelling Use Cases

Train a scVI model using multiGPU Example of how to train an SCVI model using multi GPU settings Common Modelling Use Cases

Example of how to train an SCVI model using multi GPU settings

Common Modelling Use Cases

Using Python in R with `reticulate` Perform basic Python operations in an R environment R Tutorials

Perform basic Python operations in an R environment

Integrating datasets with scVI in R Use basic scvi-tools functionality in R including integration of datasets R Tutorials

Use basic scvi-tools functionality in R including integration of datasets

CITE-seq analysis in R Use scvi-tools functionality in R to analyze CITE-seq data R Tutorials

Use scvi-tools functionality in R to analyze CITE-seq data

ATAC-seq analysis in R Use scvi-tools functionality in R to analyze scATAC-seq data R Tutorials

Use scvi-tools functionality in R to analyze scATAC-seq data

Multi-resolution deconvolution of spatial transcriptomics in R Use scvi-tools functionality in R to analyze spatial transcriptomics datasets R Tutorials

Use scvi-tools functionality in R to analyze spatial transcriptomics datasets

Data handling in scvi-tools Learn about how data is handled in scvi-tools Development

Learn about how data is handled in scvi-tools

Constructing a probabilistic module Implement a novel statistical method for single-cell omics data as a module Development

Implement a novel statistical method for single-cell omics data as a module

Constructing a high-level model Implement an scvi-tools model class to provide a convenient interface for the lower-level module objects Development

Implement an scvi-tools model class to provide a convenient interface for the lower-level module objects

Train a scVI model using Census data Learn a scalable approach using TileDBDataModule dataloader to training an scVI model on Census data. Custom Data Loaders

Learn a scalable approach using TileDBDataModule dataloader to training an scVI model on Census data.

Train a scVI model using Lamin Use the Lamin MappedCollectionDataModule for a scalable approach to training an scVI model on multiple adata's. Custom Data Loaders

Use the Lamin MappedCollectionDataModule for a scalable approach to training an scVI model on multiple adata's.

Train a scVI model using Anncollection dataloader wrapper Use the AnnCollection dataloader for a scalable approach to training an scVI model on multiple adata's. Custom Data Loaders

Use the AnnCollection dataloader for a scalable approach to training an scVI model on multiple adata's.

MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader Use the Lamin Custom Dataloader to train mrVI torch model over Tahoe100M cells dataset Custom Data Loaders

Use the Lamin Custom Dataloader to train mrVI torch model over Tahoe100M cells dataset

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Annotation with CellAssign

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/cellassign_tutorial.html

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

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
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

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Seed labeling with scANVI

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/seed_labeling.html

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

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (unknown):
```unknown
import tempfile

import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Reference mapping with SCVI-Tools

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/scarches_scvi_tools.html

**Contents:**
- Reference mapping with SCVI-Tools
- Contents
- Reference mapping with SCVI-Tools#
- Imports and scvi-tools installation (colab)#
- Reference mapping with SCVI#
  - Train reference#
  - Update with query#
  - Visualize reference and query#
- Reference mapping with SCANVI#
  - Train reference#

This tutorial covers the usage of the scArches method with SCVI, SCANVI, and TOTALVI.

This particular workflow is useful in the case where a model is trained on some data (called reference here) and new samples are received (called query). The goal is to analyze these samples in the context of the reference, by mapping the query cells to the same reference latent space. This workflow may also be used in the scarches package, but here we demonstrate using only scvi-tools.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

Here we use the pancreas dataset described in the scIB manuscript, that is also widely used to benchmark integration methods.

We consider the SS2 and CelSeq2 samples as query, and all the others as reference.

We run highly variable gene selection on the reference data and use these same genes for the query data.

We train the reference using the standard SCVI workflow, except we add a few non-default parameters that were identified to work well with scArches. It is essential to encode covariates here as this allows scArches to map new batches in the encoder to the existing data and thereby provides batch integration.

Now we obtain the latent representation, and use Scanpy to visualize with UMAP.

We can load a new model with the query data either using

The saved reference model

The instance of the reference model

First we validate that our query data is ready to be loaded into the reference model. Here we run prepare_query_anndata, which reorders the genes and pads any missing genes with 0s. This should generally be run before reference mapping with scArches to ensure data correctness. In the case of this tutorial, nothing happens as the query data is already “correct”.

Now we create the new query model instance.

This is a typical SCVI object, and after training, can be used in any defined way.

For training the query data, we recommend using a weight_decay of 0.0. This ensures the latent representation of the reference cells will remain exactly the same if passing them through this new query model.

The concatenated object has the latent representations of both reference and query, but we are also able to reobtain these values using the query model.

We’ll use the same Pancreas dataset, this time we set it up such that we register that the dataset has labels.

The advantage of SCANVI is that we’ll be able to predict the cell type labels of the query dataset. In the case of SCVI, a separate classifier (e.g., nearest-neighbor, random forest, etc.) would have to be trained on the reference latent space.

SCANVI tends to perform better in situations where it has been initialized using a pre-trained SCVI model. In this case, we will use vae_ref that we have already trained above. In other words, a typical SCANVI workflow will be:

SCANVI.from_scvi_model will also run setup_anndata. It will use the batch_key and layer used with SCVI, but here we add the labels_key.

For this part of the tutorial, we will create a new labels key in the reference anndata object to reflect the common scenario of having no labels for the query data.

Applying this workflow in the context of this tutorial:

Notice that adata_query.obs["labels_scanvi"] does not exist. The load_query_data method detects this and fills it in adata_query with the unlabeled category (here "Unknown").

This just makes a column in the anndata corresponding to if the data come from the reference or query sets.

This workflow works very similarly for TOTALVI. Here we demonstrate how to build a CITE-seq reference and use scRNA-seq only data as the query.

For totalVI, we will treat two CITE-seq PBMC datasets from 10X Genomics as the reference. These datasets were already filtered for outliers like doublets, as described in the totalVI manuscript. There are 14 proteins in the reference.

In general, there will be some necessary data wrangling. For example, we need to provide totalVI with some protein data – and when it’s all zeros, totalVI identifies that the protein data is missing in this “batch”.

It could have also been the case that only some of the protein data was missing, in which case we would add zeros for each of the missing proteins.

We do some light QC filtering on the query dataset (doublets, mitochondrial, etc.)

Now to concatenate the objects, which intersects the genes properly.

And split them back up into reference and query (but now genes are properly aligned between objects).

We run gene selection on the reference, because that’s all that will be avaialble to us at first.

Finally, we use these selected genes for the query dataset as well.

Now that we have updated with the query, we can impute the proteins that were observed in the reference, using the transform_batch parameter.

Very quickly we can identify the major expected subpopulations of B cells, CD4 T cells, CD8 T cells, monocytes, etc.

CITE-seq analysis with totalVI

CITE-seq reference mapping with totalVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (javascript):
```javascript
import os
import tempfile

import anndata
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scrublet as scr
import scvi
import seaborn as sns
import torch
```

Example 3 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (unknown):
```unknown
Last run with scvi-tools version: 1.0.3
```

---

## PeakVI: Analyzing scATACseq data

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/atac/PeakVI.html

**Contents:**
- PeakVI: Analyzing scATACseq data
- Contents
- PeakVI: Analyzing scATACseq data#
- Download and preprocess data#
- Set up, train, save, and load the model#
- Visualizing and analyzing the latent space#
- Differential accessibility#

PeakVI is used for analyzing scATACseq data. This tutorial walks through how to read, set-up and train the model, accessing and visualizing the latent space, and differential accessibility. We use the 5kPBMC sample dataset from 10X but these steps can be easily adjusted for other datasets.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

In this tutorial, we use an already preprocessed dataset of 5k PBMCs from 10X Genomics. To see the exact preprocessing that was done, or to preprocess your own scATAC-seq dataset for use with scvi-tools models, see our preprocessing tutorial.

We can now set up the AnnData object with PeakVI, which will ensure everything the model needs is in place for training.

This is also the stage where we can condition the model on additional covariates, which encourages the model to remove the impact of those covariates from the learned latent space. Our sample data is a single batch, so we won’t demonstrate this directly, but it can be done simply by setting the batch_key argument to the annotation to be used as a batch covariate (must be a valid key in adata.obs) .

We can now create a PeakVI model object and train it!

The default max_epochs is set to 500, but in practice PeakVI stops early once the model converges (we quantify convergence with the model’s validation reconstruction loss). This is especially the case for larger datasets, which require fewer training epochs to converge since each epoch lets the model view more data.

This means that the estimated training runtime is usually an overestimate of the actual runtime. For the data used in this tutorial, it typically converges with around half of max_epochs!

Since training a model can take a while, we recommend saving the trained model after training, just in case.

We can then load the model later, which require providing an AnnData object that is structured similarly to the one used for training (or, in most cases, the same one):

We can now use the trained model to visualize, cluster, and analyze the data. We first extract the latent representation from the model, and save it back into our AnnData object:

We can now use Scanpy to cluster and visualize our latent space:

Finally, we can use PeakVI to identify regions that are differentially accessible. There are many different ways to run this analysis, but the simplest is comparing one cluster against all others, or comparing two clusters to each other. In the first case we’ll be looking for marker-regions, so we’ll mostly want a one-sided test (the significant regions will only be the ones preferentially accessible in our target cluster). In the second case we’ll use a two-sided test to find regions that are differentially accessible, regardless of direction.

We demonstrate both of these next, and do this in two different ways: (1) more convenient but less flexible: using an existing factor to group the cells, and then comparing groups. (2) more flexible: using cell indices directly.

If the data includes multiple batches, we encourage setting batch_correction=True so the model will sample from multiple batches when computing the differential signal. We do this below despite the data only having a single batch, as a demonstration.

Note that da_res11 and da_res21 are equivalent, as are da_res12 and da_res22. The return value is a pandas DataFrame with the differential results and basic properties of the comparison:

prob_da in our case is the probability of cells from cluster 0 being more than 0.05 (the default minimal effect) more accessible than cells from the rest of the data.

is_da_fdr is a conservative classification (True/False) of whether a region is differential accessible. This is one way to threshold the results.

bayes_factor is a statistical significance score. It doesn’t have a commonly acceptable threshold (e.g 0.05 for p-values), bu we demonstrate below that it’s well calibrated to the effect size.

effect_size is the effect size, calculated as est_prob2 - est_prob1.

emp_effect is the empirical effect size, calculated as emp_prob2 - emp_prob1.

est_prob{1,2} are the estimated probabilities of accessibility in group1 and group2.

emp_prob{1,2} are the empirical probabilities of detection (how many cells in group X was the region detected in).

We can make sure the probability of DA is well calibrated, and look at the regions that are identified as differentially accessible:

We can now examine these regions to understand what is happening in the data, using various different annotation and enrichment methods. For instance, chr11:60222766-60223569, one of the regions preferentially accessible in cluster 0, is the promoter region of MS4A1, also known as CD20, a known B-cell surface marker, indicating that cluster 0 are probably B-cells.

PoissonVI: Analyzing quantitative scATAC-seq fragment counts

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

[notice] A new release of pip is available: 25.0.1 -> 25.1.1
[notice] To update, run: pip install --upgrade pip
```

Example 3 (unknown):
```unknown
import os
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import scanpy as sc
import scvi
import torch
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Integrating single-cell methylation data from different scBS-seq experiments with methylVI

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scbs/MethylVI_batch.html

**Contents:**
- Integrating single-cell methylation data from different scBS-seq experiments with methylVI
- Contents
- Integrating single-cell methylation data from different scBS-seq experiments with methylVI#
- Imports and Data Loading#
- Prepare and run model#

A common problem when analyzing single-cell omics datasets across multiple experiments is the presence of batch effects (i.e., systematic variations due to differences in sequencing platform). Here we demonstrate how methylVI can be used to integrate data from different single-cell bisulfite sequencing platforms. As an example, we’ll consider single-cell methylomes from the dentate gyrus region of the brain collected in “DNA methylation atlas of the mouse brain at single-cell resolution” (Liu et al., Nature, 2021) using two sequencing protocols: snmC-seq2 and snm-3C-seq.

If you use methylVI in your work, please consider citing

Weinberger, E. and Lee, S.I. A deep generative model of single-cell methylomic data. NeurIPS 2023 Generative AI and Biology (GenBio) Workshop.

You can modify save_dir below to change where the data files for this tutorial are saved.

This dataset was preprocessed as described in the methylVI manuscript. In particular ALLC files containing methylation reads at individual cytosines were aggregated into gene body methylation features using ALLCools. Due to their distinct regulatory roles, CpG methylation and CpH methylation (i.e., non-CpG methylation) were considered separately. The resulting methylation count features were stored in a MuData object with separate modality fields for each methylation context: mCG (for CpG methylation) and mCH for CpH methylation.

Within the modality-specific AnnData objects, the coverage (i.e., number of measured cytosines) within each gene body region for a cell can be found in the cov layer, while the number of methylated cytosines can be found in the mc layer.

Finally, normalized methylation counts for each region (computed using the add_mc_frac function in ALLCools) can be found in the AnnData objects’ .X fields.

Now we’ll briefly explore our data. To do so, we’ll follow the ALLCools workflow detailed here to combine information from the two methylation contexts (i.e., CpG and CpH methylation). In particular, we’ll apply principal component analysis (PCA) to each modality, and then aggregate the resulting PCs.

Now we’ll visualize our data with UMAP. We find that there exist clear batch effects between the two sequencing protocols, with clear separation by protocol (left) in addition to variations due to cell type differences (right).

In the next section, we’ll see how methylVI can alleviate these issues.

Before training our model, we’ll use methylVI’s setup_mudata function to prepare our MuData object for training.

First, we need to tell methylVI which modalities in our MuData object to consider via the methylation_contexts argument. Here we’ll jointly model both CpG and non-CpG methylation features, so we’ll set this argument to a list containing the names of both modalities. Next, methylVI directly models the total coverage and number of methylated cytosines in each region. Thus, for each modality in our MuData object, we need layers containing the coverage in each region (specified by cov_layer) and layers with the number of methylated cytosines (specified by mc_layer). Finally, we’ll provide methylVI with a categorical covariate specifying the sequencing protocol used for each cell.

Specify the modality of each argument via the modalities dictionary, which maps layer/key arguments to MuData modalities. In our case, both the mCG and mCH modalities contain the all of the fields specified in the categorical_covariate_keys argument (i.e., Protocol) in their respective .obs, so we arbitrarily choose mCG here

Next, we declare a METHYLVI model object with 20 latent variables as done in the methylVI manuscript, and train our model with early stopping.

Now that our model is trained, we’ll obtain latent representations of each cell.

Visualizing these representations, we find that cells now mix across protocol (left) while separating by cell type (right).

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.


[notice] A new release of pip is available: 24.2 -> 24.3.1
[notice] To update, run: pip install --upgrade pip
```

Example 3 (python):
```python
import tempfile

import matplotlib.pyplot as plt
import mudata
import numpy as np
import pooch
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.external import METHYLVI
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---

## Using scvi-hub to download pretrained scvi-tools models

**URL:** https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/scvi_hub_intro_and_download.html

**Contents:**
- Using scvi-hub to download pretrained scvi-tools models
- Contents
- Using scvi-hub to download pretrained scvi-tools models#
- Overview#
  - What is Hugging Face 🤗?#
  - What is scvi-hub?#
  - Anatomy of a pretrained scvi-tools model on the HF model hub#
  - _scvi_required_metadata.json#
  - Glossary#
  - Code overview#

In this tutorial, we will learn about Hugging Face and the scvi-hub, and how you can use it to download pretrained scvi-tools models.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

TL;DR: Hugging Face is a Cloud-based platform that’s ideal for storage and sharing of pre-trained ML models. We provide an interface to it in scvi-tools and store pre-trained scvi-tools models on the Hugging Face Model Hub. Read on for more details or jump here for practical examples.

Hugging Face (HF for short) is a suite of tools for building ML-based applications.

The Hugging Face Hub is a platform for sharing and using pretrained models, as well as other entities such as datasets and demo apps (called Spaces). The Model Hub — the HF Hub for pretained models — includes models trained on a variety of tasks including but not limited to NLP, computer vision, audio, and many other domains. You can find more information about the HF Hub here and about the HF Model Hub here.

Here are a few interesting characteristics of the HF Model Hub that make it ideal for model-sharing:

Git-based. The hub is built on top of Github. This means that you can use all the features of Github to manage your models. For example, you can use Github’s pull requests to review changes before committing them. This also means that you can use Github’s version control to track changes to your models.

Community Tab. Models feature a Community Tab that allows users to ask questions and report issues. This is a great way to get feedback on your models and to help others who are using your models.

Model Cards. All models have a uniform UI that makes it easy to find information about the model, without being overly prescriptive. This is realized in the form of a README.md file that serves as the Model Card. The Model Card is a great way to document your model and to provide information about how to use it. You can find more information about the Model Card here.

Discoverability. You can tag models with a variety of tags to make it easier for users to find your model. For example, you can tag your model with the task it was trained on, the language it uses, the framework it was trained with, and more, including custom tags. These can then be used by users when searching for your model. You can also use the search bar to search for models by name.

scvi-hub, accessible via import scvi.hub, allows programmatic access to Hugging Face for uploading (pushing) and downloading (pulling) pretrained model. Under the hood, scvi-hub uses the huggingface_hub Python API to interact with the HF Model Hub.

A few ways in which scvi-hub is useful:

Enables HF upload/download operations directly from scvi-tools, so you don’t have to learn how to use the huggingface_hub API

Lazily loads data and models into memory by deferring loading — and in some cases large data downloads — unless and until you need them

Provides helpers for creating Model Cards and Hub Models given only the directory where your pretrained model is stored. This way we’ll pull out all the interesting info from the model/data objects and populate the Model Card with it so you don’t have to.

Provides a common template for the Model Card that you’re encouraged — but not required — to use. This makes most scvi-tools models look consistent on the HF Model Hub. However this is a convenience and not a requirement. You can always create your own Model Card. scvi-tools does not take any dependency on the contents of the Model Card (including the tags). More on this later.

The second thing the term scvi-hub designates is the collection of pretrained scvi-tools models that are hosted on the HF Model Hub. Currently you can see all such models by clicking here. Soon, scvi-tools will be a first-class citizen library on the HF Model Hub, which means that you will be able to find all scvi-tools models by clicking on ths scvi-tools library button as shown below.

Here is an example of a scvi-tools model pretrained on synthetic data. Below we highlight its different components.

Most of our model tags and Model Card sections are self-explanatory. Nonetheless, below we provide a brief description for each of them.

Library name. “scvi-tools” for all scvi-tools models.

Model class name. The name of the scvi-tools model class that was used to train the model. For example, “SCVI” for a scvi.model.SCVI model.

scvi-tools version. The version of scvi-tools that was used to train the model.

anndata version. The version of anndata that was used when training the model.

Modalities. The modalities that were used to train the model. For example, “modality:rna” for a model trained on RNA-seq data only.

Tissues. The tissues present in the data that was used to train the model. For example, “tissue:skin”.

Annotated. Whether the data contains curated annotations (cell types).

Description. A brief description of the model.

Model init params. The parameters that were used to initialize the model, i.e, passed into the model’s __init__ method.

Model setup_anndata args. The parameters that were used to call this model’s setup_anndata method.

Model summary stats. A table containing summary statistics for the anndata object registered for this model.

Model data registry. A table containing the data registry for the anndata object registered for this model.

Model parent module. The name of the scvi-tools module that contains the model class. For example “scvi.model” for a scvi.model.SCVI model.

Data is minified. Whether the data is minified or not.

Training data. An optional url to where the training data is stored if it is too large to host on the Hugging Face Model hub. More on this in a future section.

Training code. An optional url to a script describing how the model was trained.

If you have been exploring the demo model, you might have noticed a file under “Files and versions” named _scvi_required_metadata.json. As its name implies, this file contains metadata that is required for scvi-tools to be able to accomplish certain tasks such as loading your model. As we will see in the scvi-hub upload tutorial, we provide utilities to auto-generate this file, much like we do for the Model Card.

You might notice that certain attributes in this file coincide with Model Card content/metadata. However, we chose to store these in a separate file (despite the minor duplication), so as to avoid building dependency on the Model Card. This way, you are free to have the Model Card content that you desire your users to see, all the while still being able to use scvi-tools to interact with your model.

Two things are important to keep in mind with respect to the required metadata file:

For the most part you don’t need to worry about this file. However, you should still know what is in it so that if you modify certain things, you update the metadata file accordingly. For instance, the metadata file currently includes the training_data_url. So if you change where the training data is stored, you should update this field or else scvi-tools will fail to load the model/data.

Other than cases such as the above, please do not tamper with this file nor remove it.

A vocabulary reference that you might find useful:

Hugging Face/HF: a suite of tools for building ML-based applications.

HF Hub: a platform for sharing/using ML-related products by the community, including pretrained models, datasets, and demo apps (called HF Spaces)

HF Model Hub: the HF Hub for pretained models

HF Hub Model: a pretrained model hosted on the HF Model Hub

Repository: a collection of files that are tracked by Git. You hear this in Github parlance, but it’s also used with HF, because as we saw earlier each HF Model is essentially a Git repository. So sometimes, you’ll hear people refer to a HF Hub Model as a repository or a Model repository.

scvi-tools: Y’all know and love it already 😊

a submodule of scvi-tools (scvi.hub) that handles interaction with HF

this term also refers to the collection of pretrained scvi-tools models hosted on the HF Model Hub

Below we provide a brief overview of the main classes and functions that you will be interacting with. You can of course read more in our scvi-tools API docs.

scvi.hub.HubModel. This class represents a pretrained scvi-tools model on the HF Model Hub. For example the demo-model we saw earlier would be abstracted as a HubModel. You will mainly use this class to:

Push a new model to the HF Model Hub.

Pull an existing model from the HF Model Hub.

Load the pretrained model into memory. This is done by invoking the HubModel.model property which will automatically load the model into memory if it is not already loaded. This will also load the data; see below for what that does.

Load the data that was used to train the model into memory. This is done by invoking the HubModel.adata property which will automatically load the data into memory if it is not already loaded. This will also download the data from the given training_data_url if needed. We will learn more about large data handling in the scvi-hub upload tutorial.

scvi.hub.HubModelCardHelper. As its name indicates, this class helps in generating a Model Card that works for most scvi-tools models. You can do so by calling its from_dir class method which will automatically populate the Model Card with relevant information from the model and data objects, located at the given directory. You can also give it some more metadata that cannot be auto-inferred (such as license). The corresponding HF Model Card object is accessible via the model_card property.

scvi.hub.HubMetadata. This class encapsulates the metadata that is present in the _scvi_required_metadata.json file. Like HubModelCardHelper, it has a from_dir class method that can be used to auto-generate it using the model and data objects located at a given directory.

Before we move on to downloading models, let’s first add the Python imports we need.

Now, let’s use scvi-tools to download a model. We’ll use the demo-model we saw previously.

Notice the local directory property hmo.local_dir. This where Hugging Face caches the data it downloads. Hugging Face uses a heuristic to determine the location (more here). As we did above, you can override it by calling:

hmo = HubModel.pull_from_huggingface_hub(repo_name="scvi-tools/demo-model", cache_dir="/path/to/cache/dir")

Next we can see the metadata and the model card. We also see that the model and data are not yet loaded into memory. We can load them by calling hmo.model, and hmo.adata respectively.

It is always possible to use another dataset than the data associated with the model. You may do so by calling HubModel.load_model and providing the adata parameter. This workflow follows the same rules as in regular scvi-tools – your data is validated against the data the model was trained on.

Depending on the size of the dataset used to train the model, there can be different scenarios, described below.

The model and its full training data are stored in the HF Hub Model. 👉 In this case: hmo.model and hmo.load_model() will load the model using the full training data. hmo.adata and hmo.read_adata() will load the full training data. hmo.large_training_adata and hmo.read_large_training_adata() will no-op (and return None) since there is no link to the full training data.

The model and a minification of the training data are stored in the HF Hub Model. Optionally, there may be a link to the full (i.e., non-minified) training data in the Hub Model metadata. 👉 In this case: hmo.model and hmo.load_model() will load the model using the minified data. hmo.adata and hmo.read_adata() will load the minified data. hmo.large_training_adata and hmo.read_large_training_adata() will download and load into memory the full training data if there is a link to it, else it will no-op (and return None).

Only the model is stored in the HF Hub Model. There should be a link to the full training data in the Hub Model metadata. 👉 In this case: hmo.model and hmo.load_model() will download the full training data and load the model using the latter. hmo.adata and hmo.read_adata() will no-op (and return None). hmo.large_training_adata and hmo.read_large_training_adata() will download and load into memory the full training data.

HF uses Git to seamlessly handle versioning. So if you want to download a specific version of a model, you can do so by specifying the commit hash. You can pass this into the pull function via the revision argument.

Though the “revision” argument is not required to allow flexibility, we highly recommend that you always provide it. This is because files might get updated on the HF Hub Model (e.g., by other collaborators or model maintainers), and if you don’t specify a revision, you might end up with a different version of the model than you intended.

So what’s next? Well you can now use the model to do whatever you want, as if you had trained a model yourself using the scvi-tools API. For example, you can use the model to generate latent representations of your data, or to perform differential expression analysis. Additionally, for certain models, you can fine-tune them on your own data.

Please browse the scvi-tools tutorials for explicit examples using scvi-hub in workflows.

Using scvi-hub to upload pretrained scvi-tools models

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (unknown):
```unknown
import tempfile

import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 4 (unknown):
```unknown
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

---
