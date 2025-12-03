# Scvitools-Docs-Truly-Complete - User Guide Use Cases

**Pages:** 7

---

## SCVI Criticism — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/use_case/scvi_criticism.html

**Contents:**
- SCVI Criticism
- Contents
- SCVI Criticism#
- There are few metrics we calculate in order to achieve that:#
- Example of use:#
- Creating Report:#

This page is under construction.

SCVI-Criticism is a tool in the scvi-tools ecosystem that helps assess the performance and quality of single-cell RNA sequencing (scRNA-seq) data analysis using generative models like scVI (single-cell Variational Inference). It provides a framework for evaluating the models’ predictions and helps researchers understand the strengths and weaknesses of their models. One of its main advantages is that it allows for robust evaluation using real or simulated datasets, offering insight into model robustness, overfitting, and predictive performance.

Underneath the hood it uses posterior predictive checks or PPC (scvi.criticism.PosteriorPredictiveCheck) for comparing scRNA-seq generative models.

The method works well for any SCVI model out of the box to provide insights into the quality of predictions and model evaluation.

Cell Wise Coefficient of variation: The cell-wise coefficient of variation summarizes how well variation between different cells is preserved by the generated model expression. Below a squared Pearson correlation coefficient of 0.4 , we would recommend not to use generated data for downstream analysis, while the generated latent space might still be useful for analysis.

Gene Wise Coefficient of variation: The gene-wise coefficient of variation summarizes how well variation between different genes is preserved by the generated model expression. This value is usually quite high.

Differential expression metric: The differential expression metric provides a summary of the differential expression analysis between cell types or input clusters. We provide the F1-score, Pearson Correlation Coefficient of Log-Foldchanges, Spearman Correlation Coefficient, and Area Under the Precision Recall Curve (AUPRC) for the differential expression analysis using Wilcoxon Rank Sum test for each cell-type.

We can compute and compare 2 models PPC’s by:

A good practice will be to save this report together with the model, just like we do for weights and adata. For example, for all our SCVI-Hub models we attached the SCVI criticism reports.

We can create the criticism report simply by:

Saving and loading SCVI models

Train SCVI model with callbacks

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
scvi.criticism.PosteriorPredictiveCheck
```

Example 2 (python):
```python
models_dict = {"model1": model1, "model2": model2}
ppc = PPC(adata, models_dict)
```

Example 3 (python):
```python
models_dict = {"model1": model1, "model2": model2}
ppc = PPC(adata, models_dict)
```

Example 4 (unknown):
```unknown
create_criticism_report(model)
```

Example 5 (unknown):
```unknown
create_criticism_report(model)
```

---

## Saving and loading SCVI models — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/use_case/saving_and_loading_models.html

**Contents:**
- Saving and loading SCVI models
- Saving and loading SCVI models#

In scvi-tools (Single-Cell Variational Inference), saving and loading models is straightforward and allows you to store your trained models for later use or share them with others. To save a model, you use the save method, which saves the model’s state to a file in the .pt format and optionally includes the data used for training. You can then load the saved model using the load() method, which reloads the model’s state from the saved file, allowing you to continue training or perform inference without retraining from scratch. Here’s an example:

There are several common use cases that require us to save and load a model, besides the general case:

Saving and loading a model to/from scvi-hub, perhaps after doing minification, which reduces the disk space required by the training data.

Saving a model and use it as a reference mapping for transfer learning, see our SCVI Arches tutorial Reference mapping with SCVI-Tools

Directly create models from a stored scvi-tools models, like in SCANVI, where we init a model with weights from a pretrained SCVI model.

Train SCVI model with multi GPU support

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
# Saving a model
model.save("my_model.pt")

# Loading a model
model = scvi.model.SCVI.load("my_model.pt")
```

Example 2 (unknown):
```unknown
# Saving a model
model.save("my_model.pt")

# Loading a model
model = scvi.model.SCVI.load("my_model.pt")
```

---

## Train SCVI model with multi GPU support — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/use_case/multi_gpu_training.html

**Contents:**
- Train SCVI model with multi GPU support
- Contents
- Train SCVI model with multi GPU support#
- Some of the benfits of using MultiGPU training#
  - 1. Faster Training#
  - 2. Efficiency with DDP#
  - 3. Memory Utilization#
- Using MultiGPU training in SCVI-Tools#

In order to run scvi-tools with mulyi-GPU support, use: pip install scvi-tools[cuda]

SCVI-Tools v1.3.0 now support training on a multi GPU system, which can significantly speed up training and allow you to handle larger datasets. It is supported only on Nvidia GPUs and DDP with CUDA backend.

CUDA (Compute Unified Device Architecture) is used to enable high-performance parallel computing on NVIDIA GPUs. DDP (Distributed Data Parallel) is a popular backend for training models on multiple GPUs simultaneously.

Using CUDA with DDP for multi-GPU training can significantly boost the performance and scalability of your model training, especially with large datasets and models. However, it also comes with its own set of challenges, such as the need for proper configuration, higher hardware costs, and potential software compatibility issues.

Train a scVI model using multiGPU

Parallel Processing: Using multiple GPUs allows you to parallelize the training process, meaning different GPUs can work on different batches of data simultaneously, leading to faster training times.

Scalability: As you add more GPUs to the system, the training can scale up, further reducing the time it takes to train large models.

Larger Models and Datasets: With multiple GPUs, you can train models that are too large to fit into a single GPU’s memory. You can also work with larger datasets more efficiently.

See the following figure which shows the training time (y-axis) of a PBMC data, SCVI model with and without the use of multiGPU vs different sizes of cells in different adata (x-axis), going from smallest to largest: We can see the advantage with larger data, while for the small data, there’s no much advantage due to multiGPU overhead needed.

Data Parallelism: DDP splits your data into smaller chunks, distributes them across multiple GPUs, and then aggregates the results. This allows for better use of available hardware resources.

Synchronization: DDP efficiently synchronizes gradients and updates between GPUs after each batch, ensuring that each GPU works in sync with the others without much manual intervention.

Automatic Handling of Distributed Work: DDP abstracts much of the complexity of managing multiple GPUs, so you don’t have to manually manage how data is split or how results are aggregated.

Larger Memory Pool: When using multiple GPUs, each GPU can hold a part of the model and data, effectively creating a larger memory pool. This allows for larger batch sizes or more complex models.

Currently, multiGPU training is supported for the following models:

How to use it: during the model train command, we need to use the strategy parameter and its value depends on whether we are running from command line/script or from an interactive session like jupyter notebook/colab:

From non-interactive session:

From interactive session (e.g. jupyter notebook):

There are a few caveats with the current implementation:

During interactive session, like in jupyter notebook, we can only train 1 model in multi GPU mode, per session. It means that we cant train SCANVI model from SCVI model, if the SCVI model was trained in the same notebook. Therefore, need to train and save the SCVI model in another session and load it in the other session. This is a torch lightning caveat.

It cant run with early stopping right now (and some models, like totalvi, use early stopping by default), so we disable early stopping once running with DDP. the reason is that validation loop should be running on 1 device only and not multiGPU. Those caveats fixes are still under development as to SCVI-Tools v1.3.

Optimize SCVI model with hyperparameter tuning

Saving and loading SCVI models

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
model.train(
    ..., accelerator="gpu", devices=-1, strategy="ddp_find_unused_parameters_true"
)
```

Example 2 (unknown):
```unknown
model.train(
    ..., accelerator="gpu", devices=-1, strategy="ddp_find_unused_parameters_true"
)
```

Example 3 (unknown):
```unknown
model.train(
    ...,
    accelerator="gpu",
    devices=-1,
    strategy="ddp_notebook_find_unused_parameters_true",
)
```

Example 4 (unknown):
```unknown
model.train(
    ...,
    accelerator="gpu",
    devices=-1,
    strategy="ddp_notebook_find_unused_parameters_true",
)
```

---

## Train SCVI model with custom dataloaders — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/use_case/custom_dataloaders.html

**Contents:**
- Train SCVI model with custom dataloaders
- Train SCVI model with custom dataloaders#

This page is under construction.

In order to run scvi-tools with custom dataloaders support, use: pip install scvi-tools[dataloaders]

In SCVI, custom dataloaders allow you to create a tailored data pipeline that can handle unique formats or complex datasets not covered by the default loaders. A custom dataloader can be useful when you have a specific structure for your data or need to preprocess it in a particular way before feeding it into the model, in order to gain some advantage.

For example, we offer custom dataloaders that do not necessarily store the data on memory while training, thus enable us to expand the sizes of dataset that we can train our models based on while not being limited by the amount of memory that we have. Without dataloader large data can be on disk but inefficient. We increase efficiency for data on disk and enable data on cloud storage.

Train a scVI model using Census data

Train a scVI model using Lamin

Train a scVI model using Anncollection dataloader wrapper

In SCVI, we work with several collaborators in order to construct efficient custom dataloaders:

lamin.ai custom dataloader is based on scvi.dataloaders.MappedCollectionDataModule and can run a collection of adata based on lamindb backend.

LamindDB is a key-value store designed specifically for machine learning, particularly focusing on making it easier to manage large-scale training datasets. It is optimized for storing and querying tabular data, providing fast read and write access. LamindDB’s design allows for efficient handling of large datasets with a focus on machine learning workflows, such as those used in SCVI.

Fast Retrieval: LamindDB provides fast access to tabular data, which can be beneficial for training large machine learning models like SCVI on single-cell RNA-seq data.

Simplicity: Since LamindDB is designed with machine learning in mind, it may offer a simpler interface for managing and querying tabular data compared to TileDB.

Optimized for ML Workflows: If your dataset is structured as tables (rows and columns), LamindDB’s format aligns well with SCVI’s expectations, potentially reducing the need for complex transformations.

LamindDB may not be as efficient or flexible as TileDB for handling complex multi-dimensional data

CZI based tiledb custom dataloader is based on scvi.dataloaders.TileDBDataModule and can run a large multi-dimensional datasets that are stored in TileDB’s format.

TileDB is a general-purpose, multi-dimensional array storage engine designed for high-performance, scalable data access. It supports various data types, including dense and sparse arrays, and is optimized for handling large datasets efficiently. TileDB’s strength lies in its ability to store and query data across multiple dimensions and scale efficiently with large volumes of data.

Efficient Data Access: With TileDB, you can query and access specific subsets of your data without needing to load the entire dataset into memory, improving performance. Scalability: Handles large datasets that exceed your system’s memory capacity, making it ideal for single-cell RNA-seq datasets with millions of cells.

Flexibility: Supports multi-dimensional data storage, which can be useful for storing gene expression data across multiple conditions or time points.

Note that using categorical covariates with TileDB require them to be non-integer (even when saved as string in the adata).

In addition to those we also added a scvi.dataloaders.CollectionAdapter dataloader which is an scvi-tools wrapper for AnnData’s AnnCollection. This API is intended for training models on a set of AnnData files. AnnCollection creates a layy concatenation of disk-backed files. The dataloader jointly subsets these datasets along the observations axis. This wrapper mimics the standard API, soo in practice, users wrap their collection objects then proceed with the scvi-tools workflow as normal and not using the custom dataloader workflow. Note that in order to use it count data should be in sparse form (sparse.csr_matrix).

Key Differences between Lamin and TileDb in terms of Custom Dataloaders:

TileDB is more flexible for handling complex, multi-dimensional datasets (like sparse matrices with many dimensions), making it ideal for large-scale genomics data that don’t fit neatly into a simple table format.

LamindDB is optimized for tabular datasets (rows and columns), so it’s better suited for single-cell RNA-seq data that is already structured in this way.

TileDB is highly optimized for large, sparse datasets and supports sophisticated indexing, making it ideal for querying and accessing large portions of a dataset efficiently, even across multiple dimensions.

LamindDB is optimized for fast tabular data access and may be easier to set up and use in machine learning workflows when dealing with simple table-based data.

TileDB requires more effort to integrate into a custom dataloader, as it’s more complex and can involve handling multi-dimensional data storage.

LamindDB offers a simpler integration for custom dataloaders when dealing with tabular data and might be more intuitive for machine learning tasks.

TileDB is ideal when your data is large, multi-dimensional, and potentially sparse, requiring advanced indexing and querying capabilities.

LamindDB is a better choice when you’re working with large, structured tabular data and need fast, efficient access for machine learning models like SCVI.

Writing custom dataloaders requires a good understanding of PyTorch’s DataLoader class and how to integrate it with SCVI, which may be difficult for beginners. It will also requite maintenance: If the data format or preprocessing needs change, you’ll have to modify and maintain the custom dataloader code, But it can be a greate addition to the model pipeline, in terms of runtime and how much data we can digest.

See relevant tutorials in this subject for further examples.

As for SCVI-Tools v1.3.0 Custom Dataloaders are experimental and only supported for SCVI and SCANVI models (although extension should be straightforward)

Perform downstream analysis tasks of SCVI models

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
scvi.dataloaders.MappedCollectionDataModule
```

Example 2 (python):
```python
import lamindb as ln
from scvi.dataloaders import MappedCollectionDataModule
import scvi
import os

os.system("lamin init --storage ./test-registries")

ln.setup.init(name="lamindb_instance_name", storage=save_path)

# a test for mapped collection
collection = ln.Collection.using("laminlabs/cellxgene").get(name="covid_normal_lung")
artifacts = collection.artifacts.all()
artifacts.df()

datamodule = MappedCollectionDataModule(
    collection,
    batch_key="assay",
    batch_size=1024,
    join="inner",
    shuffle=True,
)
model = scvi.model.SCVI(adata=None, registry=datamodule.registry)
model.train(max_epochs=1, batch_size=1024, datamodule=datamodule.inference_dataloader())
...
```

Example 3 (python):
```python
import lamindb as ln
from scvi.dataloaders import MappedCollectionDataModule
import scvi
import os

os.system("lamin init --storage ./test-registries")

ln.setup.init(name="lamindb_instance_name", storage=save_path)

# a test for mapped collection
collection = ln.Collection.using("laminlabs/cellxgene").get(name="covid_normal_lung")
artifacts = collection.artifacts.all()
artifacts.df()

datamodule = MappedCollectionDataModule(
    collection,
    batch_key="assay",
    batch_size=1024,
    join="inner",
    shuffle=True,
)
model = scvi.model.SCVI(adata=None, registry=datamodule.registry)
model.train(max_epochs=1, batch_size=1024, datamodule=datamodule.inference_dataloader())
...
```

Example 4 (unknown):
```unknown
scvi.dataloaders.TileDBDataModule
```

Example 5 (python):
```python
import cellxgene_census
import tiledbsoma as soma
import tiledbsoma_ml
from scvi.dataloaders import TileDBDataModule
import numpy as np
import scvi

# this test checks the local custom dataloder made by CZI and run several tests with it
census = cellxgene_census.open_soma(census_version="stable")

experiment_name = "mus_musculus"
obs_value_filter = (
    'is_primary_data == True and tissue_general in ["kidney"] and nnz >= 3000'
)

hv_idx = np.arange(100)  # just ot make it smaller and faster for debug

# For HVG, we can use the highly_variable_genes function provided in cellxgene_census,
# which can compute HVGs in constant memory:
hvg_query = census["census_data"][experiment_name].axis_query(
    measurement_name="RNA",
    obs_query=soma.AxisQuery(value_filter=obs_value_filter),
    var_query=soma.AxisQuery(coords=(list(hv_idx),)),
)

# this is CZI part to be taken once all is ready
batch_keys = ["dataset_id", "assay", "suspension_type", "donor_id"]
label_keys = ["tissue_general"]
datamodule = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_size=1024,
    shuffle=True,
    seed=42,
    batch_column_names=batch_keys,
    label_keys=label_keys,
    train_size=0.9,
    unlabeled_category="label_0",
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
)

# We can now create the scVI model object and train it:
model = scvi.model.SCVI(
    adata=None,
    registry=datamodule.registry,
    gene_likelihood="nb",
    encode_covariates=False,
)

# creating the dataloader for trainset
datamodule.setup()

model.train(
    datamodule=datamodule,
    max_epochs=1,
    batch_size=1024,
    train_size=0.9,
    early_stopping=False,
)
...
```

Example 6 (python):
```python
import cellxgene_census
import tiledbsoma as soma
import tiledbsoma_ml
from scvi.dataloaders import TileDBDataModule
import numpy as np
import scvi

# this test checks the local custom dataloder made by CZI and run several tests with it
census = cellxgene_census.open_soma(census_version="stable")

experiment_name = "mus_musculus"
obs_value_filter = (
    'is_primary_data == True and tissue_general in ["kidney"] and nnz >= 3000'
)

hv_idx = np.arange(100)  # just ot make it smaller and faster for debug

# For HVG, we can use the highly_variable_genes function provided in cellxgene_census,
# which can compute HVGs in constant memory:
hvg_query = census["census_data"][experiment_name].axis_query(
    measurement_name="RNA",
    obs_query=soma.AxisQuery(value_filter=obs_value_filter),
    var_query=soma.AxisQuery(coords=(list(hv_idx),)),
)

# this is CZI part to be taken once all is ready
batch_keys = ["dataset_id", "assay", "suspension_type", "donor_id"]
label_keys = ["tissue_general"]
datamodule = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_size=1024,
    shuffle=True,
    seed=42,
    batch_column_names=batch_keys,
    label_keys=label_keys,
    train_size=0.9,
    unlabeled_category="label_0",
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
)

# We can now create the scVI model object and train it:
model = scvi.model.SCVI(
    adata=None,
    registry=datamodule.registry,
    gene_likelihood="nb",
    encode_covariates=False,
)

# creating the dataloader for trainset
datamodule.setup()

model.train(
    datamodule=datamodule,
    max_epochs=1,
    batch_size=1024,
    train_size=0.9,
    early_stopping=False,
)
...
```

Example 7 (unknown):
```unknown
scvi.dataloaders.CollectionAdapter
```

---

## Train SCVI model with callbacks — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/use_case/using_callbacks.html

**Contents:**
- Train SCVI model with callbacks
- Train SCVI model with callbacks#

In PyTorch Lightning, callbacks are special functions that let you execute custom actions during the training process, like saving checkpoints, adjusting learning rates, or early stopping based on performance. To use callbacks, you first create a callback class that defines what should happen at specific points in training (e.g., at the end of an epoch or batch). Then, when setting up your Trainer, you simply pass a list of these callbacks. For example, if you want to save the best model during training, you can use ModelCheckpoint to automatically store the model when it achieves the best validation score.

In scvi-tools we provide two custom callbacks based on that:

Early Stopping callback: scvi.train._callbacks.LoudEarlyStopping

With this callback, training will stop when its monitored metric is reaching an optimal point for and did not improve for several epochs. There are several common parameters that can be controlled when running this callback:

early_stopping: A boolean on whether to activate the early stopping callback.

monitor: There are several metric keys we automatically record while training: “elbo_validation”, “reconstruction_loss_validation”, “kl_local_validation”, “elbo_train”, “reconstruction_loss_train”, “kl_local_train”, “validation_classification_loss”, “validation_accuracy”, “validation_f1_score”, “validation_calibration_error”. Those, per model, can be selected as a monitored metric.

min_delta: minimum change in the monitored quantity to qualify as an improvement, i.e. an absolute change of less than or equal to min_delta, will count as no improvement.

patience: number of checks with no improvement after which training will be stopped. Under the default configuration, one check happens after every training epoch. However, the frequency of validation can be modified by setting various parameters on the Trainer, for example check_val_every_n_epoch and val_check_interval. by default, if not set, check_val_every_n_epoch will be 1, thus adding computation overhead to the training step.

mode: one of 'min', 'max'. In 'min' mode, training will stop when the quantity monitored has stopped decreasing and in 'max' mode it will stop when the quantity monitored has stopped increasing.

Several models will be trained with early stopping by default, e.g TOTALVI, MULTIVI and others. Consider disabling it when there is no need.

Model Checkpoint Callback: scvi.train._callbacks.SaveCheckpoint

Saves model checkpoints based on a monitored metric. The best model saved and best model score based on monitor can be accessed post-training with the best_model_path and best_model_score attributes, respectively. Starting in scvi-tools 1.3.0, we added the on_exception option to this callback, which in case of model error exceptions during training, resulting from Nan’s in loss or gradients, will save the best model (“best” in terms of what is the monitored metric). It does not gracefully shutdown, but it is the user responsibility to load this model and continue the analysis, e.g., user can take the optimal model that was saved, or continue training it with perhaps different training parameters, to prevent the model from failing to train. Note this option will add some overhead to the training time.

It can be used by adding the following parameter to the train function:

or just by adding “enable_checkpointing”= True to the model training command

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
scvi.train._callbacks.LoudEarlyStopping
```

Example 2 (unknown):
```unknown
check_val_every_n_epoch
```

Example 3 (unknown):
```unknown
val_check_interval
```

Example 4 (unknown):
```unknown
check_val_every_n_epoch
```

Example 5 (unknown):
```unknown
early_stopping_kwargs = {
    "early_stopping": True,
    "early_stopping_monitor": "elbo_validation",
    "early_stopping_patience": 10,
    "early_stopping_min_delta": 0.0,
    "check_val_every_n_epoch": 1,
}
model.train(..., **early_stopping_kwargs)
```

Example 6 (unknown):
```unknown
early_stopping_kwargs = {
    "early_stopping": True,
    "early_stopping_monitor": "elbo_validation",
    "early_stopping_patience": 10,
    "early_stopping_min_delta": 0.0,
    "check_val_every_n_epoch": 1,
}
model.train(..., **early_stopping_kwargs)
```

Example 7 (unknown):
```unknown
scvi.train._callbacks.SaveCheckpoint
```

Example 8 (unknown):
```unknown
best_model_path
```

Example 9 (unknown):
```unknown
best_model_score
```

Example 10 (unknown):
```unknown
model.train(
    ...,
    callbacks=[
        SaveCheckpoint(
            monitor="elbo_validation", load_best_on_end=True, check_nan_gradients=True
        )
    ],
)
```

Example 11 (unknown):
```unknown
model.train(
    ...,
    callbacks=[
        SaveCheckpoint(
            monitor="elbo_validation", load_best_on_end=True, check_nan_gradients=True
        )
    ],
)
```

---

## Perform downstream analysis tasks of SCVI models — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/use_case/downstream_analysis_tasks.html

**Contents:**
- Perform downstream analysis tasks of SCVI models
- Perform downstream analysis tasks of SCVI models#

In order to run scvi-tools with scanpy support, use: pip install scvi-tools[scanpy]

SCVI provides useful tools for exploring and understanding the learned latent representations, as well as for interpreting various aspects of your single-cell dataset.

Latent Space Exploration Visualization: You can visualize the learned latent representation of cells to observe patterns, clusters, and structure in the data. We usually apply scanpy’s UMAP; These dimensionality reduction techniques can be applied to the model’s latent space to visualize how cells are grouped in 2D or 3D.

Clustering: After visualizing the latent space, you can perform clustering (e.g., leiden, k-means, hierarchical clustering) to identify distinct groups of cells with similar gene expression profiles.

Differential Expression (DE) Analysis Gene Expression Comparisons: SCVI allows you to perform differential expression analysis between different clusters or conditions (e.g., different cell types or experimental conditions). You can compare the expression of genes between clusters to identify which genes are differentially expressed. See more information here

Log-fold Change (LFC) and p-values are typically used to assess which genes have significant expression differences between groups. Refer to SCVI-Hub for use cases of DE. 3. Cell Type Identification Mapping to Known Labels: After training a model with SCVI, you can use the latent space to assign cells to known or predicted cell types. You can compare how well SCVI clusters cells by their latent representations and match them to known biological annotations. If you have labeled data (e.g., cell types), you can assess how well the model’s clusters correspond to these labels.

Latent Factor Analysis Study Latent Factors: SCVI learns a set of latent variables (such as cell-level and gene-level factors), which can be analyzed to understand the underlying biological drivers of gene expression. You can analyze latent factors to identify cell-specific effects or other latent variables that might represent biological signals such as cell cycle phases, batch effects, or experimental conditions. See scvi.module.LDVAE

Predictive Modeling and Imputation Gene Expression/Protein Imputation: SCVI can be used to impute missing or dropout gene expression values. This is useful when dealing with sparse data, as SCVI can recover hidden information based on the patterns it learns in the data. Prediction: After training, SCVI can also be used to predict gene expression under different conditions or experimental setups. We can get those with get_normalized_expression function, exists for most models, and plot it, per gene over the already generated latent embedding umap.

Batch Effect Removal Identifying and Correcting Batch Effects: SCVI allows you to account for and remove batch effects during training. You can use the model to test if there is any batch-related structure in the latent space or gene expression. You can evaluate how much of the variability in gene expression is due to biological factors versus technical factors like batch.

Trajectory Inference Cell Fate Mapping: For datasets that span multiple conditions or time points, you can use the learned latent space to infer the trajectory of cells through developmental processes or dynamic processes like differentiation. While SCVI doesn’t directly model dynamic trajectories, the latent representation it learns can be used as input for trajectory inference methods (like Monocle or Slingshot) to infer cell differentiation paths.

Custom Annotations and Metadata Incorporating Metadata: After training, SCVI allows you to associate external metadata (such as cell type annotations or experimental conditions) with your cells and then visualize how these factors influence gene expression or the latent space. You can annotate cells with additional biological or experimental information and analyze how they correlate with the learned latent variables.

Evaluation of Model Performance Log-Likelihood: SCVI models the data through a probabilistic framework, so you can evaluate the model by looking at its log-likelihood to assess how well it fits the data. Cross-validation: Perform cross-validation to check for overfitting and assess the model’s generalizability.

Model Comparison Comparing SCVI Models: You can compare different SCVI models trained with different configurations or hyperparameters to assess which model performs better. This is especially useful in selecting the best model for downstream tasks like differential expression or clustering. We usually use to run scib-metrics to compare different models bio conservation and batch correction metrics.

In summary: SCVI provides a broad set of downstream analysis capabilities, including differential expression analysis, cell type identification, latent factor exploration, trajectory inference, and batch effect correction, among others. By using SCVI’s probabilistic framework, you can explore complex patterns in single-cell RNA-seq data, visualize latent representations, impute missing data, and integrate metadata to gain deeper insights into cellular behaviors. These tools are crucial for understanding biological processes, making SCVI a versatile tool for single-cell genomics analysis.

Train SCVI model with custom dataloaders

Optimize SCVI model with hyperparameter tuning

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
differential_expression = scvi.model.SCVI().differential_expression()
```

Example 2 (unknown):
```unknown
differential_expression = scvi.model.SCVI().differential_expression()
```

Example 3 (unknown):
```unknown
Marker Gene Identification: By identifying highly variable genes or differential expression, you can associate particular clusters with specific biological markers.
```

Example 4 (unknown):
```unknown
Marker Gene Identification: By identifying highly variable genes or differential expression, you can associate particular clusters with specific biological markers.
```

Example 5 (unknown):
```unknown
scvi.module.LDVAE
```

---

## Optimize SCVI model with hyperparameter tuning — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/use_case/hyper_parameters_tuning.html

**Contents:**
- Optimize SCVI model with hyperparameter tuning
- Optimize SCVI model with hyperparameter tuning#

In order to run scvi-tools with hyperparameters tuning support, use: pip install scvi-tools[autotune]

Hyperparameter tuning is the process of adjusting the parameters that control the training process of a machine learning model to find the best configuration for achieving optimal performance. These hyperparameters could include learning rate, batch size, the number of layers, and more. In PyTorch Lightning, when using Ray for hyperparameter tuning, you can leverage Ray Tune, which is a scalable library for distributed hyperparameter optimization. To perform hyperparameter tuning in PyTorch Lightning with Ray, you first define a search space for the hyperparameters you want to tune (such as learning rate or batch size). Then, you set up a TuneReportCallback to track the performance of each training run and report the results back to Ray Tune. Ray will then automatically run multiple trials with different hyperparameter combinations and help you find the best-performing set.

Model hyperparameter tuning with scVI

There are several common parameters that need to be entered when running hyper parameters tuning with ray:

model_cls: Model class on which to tune hyperparameters.

metrics: Either a single metric or a list of metrics to track during the experiment and select the best hyperparamters based on. We typically use a metric that is one from the common metrics we calculate at each step, like “elbo_validation”. Starting scvi-tools v1.3, we are now able to search for optimal scib-metrics of any choice (metrics that can qualify the quality of the batch correction and bio conservation results, or a mixture between them). This currently works only for SCVI and SCANVI models, while other models will be implemented based on user adoption.

num_samples: Total number of hyperparameter configurations to sample from the search space.

search_space: Dictionary of hyperparameter names and their respective search spaces. can contain any parameter from the model’s parameter (parameters to pass to the model constructor) and any from the trainining parameters (parameters to pass to the model’s train method)

mode: one of 'min', 'max'. Is a model preferable that minimizes or maximizes the metrics?

data: the data that we are using and was setup with the model.

Example of running an autotune experiement for a SCVI model, with a search space of max_epochs and n_hidden:

For a more end to end example, see our scvi autotune tutorial Model hyperparameter tuning with scVI

Perform downstream analysis tasks of SCVI models

Train SCVI model with multi GPU support

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
adata = synthetic_iid()
SCVI.setup_anndata(adata)

experiment = run_autotune(
    model_cls=SCVI,
    data=adata,
    metrics=["elbo_validation"],
    mode="min",
    search_space={
        "model_params": {
            "n_hidden": tune.choice([1, 2]),
        },
        "train_params": {
            "max_epochs": tune.choice([1, 20]),
        },
    },
    num_samples=2,
    seed=0,
    scheduler="asha",
    searcher="hyperopt",
)
```

Example 2 (python):
```python
adata = synthetic_iid()
SCVI.setup_anndata(adata)

experiment = run_autotune(
    model_cls=SCVI,
    data=adata,
    metrics=["elbo_validation"],
    mode="min",
    search_space={
        "model_params": {
            "n_hidden": tune.choice([1, 2]),
        },
        "train_params": {
            "max_epochs": tune.choice([1, 20]),
        },
    },
    num_samples=2,
    seed=0,
    scheduler="asha",
    searcher="hyperopt",
)
```

---
