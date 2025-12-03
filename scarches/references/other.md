# Scarches - Other

**Pages:** 1

---

## Tutorial for mvTCR

**URL:** https://docs.scarches.org/en/latest/mvTCR_borcherding.html

**Contents:**
- Tutorial for mvTCR
- Download dataset
- Import libraries
- Set hyperparameters
- Load Data
- Train model on atlas dataset
- Finetune model on query
- Get latent representation and visualize using UMAP
- Use latent representation for downstream task

In this tutorial, we create an atlas for tumor-infiltrating lymphocytes (TIL). The dataset is collected by Borcherding and contains ~750,000 samples from 11 cancer types and 6 tissue sources. In this example we use a subsampled version of Lung cancer specific studies. We use mvTCR to build the atlas and later integrate a heldout query into it. After the data integration, we use it to infer the tissue origin from the heldout dataset using a simple kNN trained on the learned latent representation.

mvTCR is a multi-modal generative integration method for transcriptome and T-cell receptor (TCR) data. For more information on mvTCR please refer to Drost 2022

First we download the mvTCR package and the preprocessed Tumor-infiltrating Lymphocyte (TIL) dataset. The unpreprocessed dataset can be downloaded at https://github.com/ncborcherding/utility

Here the hyperparameters can be set

We load the data using scanpy

The model is initialized and trained on the atlas dataset until convergence, for early stopping we subsample 20% from the training dataset as validation dataset

To finetune the model, we load the pretrained model with best pseudo metric performance from the previous step. Then we initizalize additional embedding vectors for the query datasets and freeze all weights except the embedding layer, before further training on the query dataset

After finetuning, we take a first qualitative look on the latent representation by using UMAP to visualize them

We can now use the latent representation for downstream tasks, such as clustering, analysis or imputation. In this example we show how to use a simple kNN classifier to predict the cancer type of the holdout data.

**Examples:**

Example 1 (unknown):
```unknown
%%capture
!pip install mvtcr
```

Example 2 (unknown):
```unknown
import gdown
import os
url = 'https://drive.google.com/uc?id=1Lw9hytk3BiZ8aOucvnhRr9qyeMeNTs4v'
output = 'borcherding_subsampled.h5ad'
if not os.path.exists(output):
    gdown.download(url, output, quiet=False)
```

Example 3 (python):
```python
import torch
import scanpy as sc
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import f1_score
```

Example 4 (unknown):
```unknown
%%capture
import scarches as sca
```

---
