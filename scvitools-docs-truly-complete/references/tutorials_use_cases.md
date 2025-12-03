# Scvitools-Docs-Truly-Complete - Tutorials Use Cases

**Pages:** 6

---

## Model hyperparameter tuning with scVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/use_cases/autotune_scvi.html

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
- Monitoring progress with Tensorboard#
- Tuning over integration metrics with scib-metrics#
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

Example 5 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 6 (python):
```python
import os
import tempfile

import ray
import scanpy as sc
import scvi
import seaborn as sns
import torch
from ray import tune
from scvi import autotune

os.environ["JAX_PLATFORMS"] = "cpu"
os.environ["TUNE_DISABLE_STRICT_METRIC_CHECKING"] = "1"
```

Example 7 (python):
```python
import os
import tempfile

import ray
import scanpy as sc
import scvi
import seaborn as sns
import torch
from ray import tune
from scvi import autotune

os.environ["JAX_PLATFORMS"] = "cpu"
os.environ["TUNE_DISABLE_STRICT_METRIC_CHECKING"] = "1"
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
Last run with scvi-tools version: 1.3.3
```

Example 11 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
```

Example 12 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()
scvi.settings.logging_dir = save_dir.name

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 13 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()
scvi.settings.logging_dir = save_dir.name

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 14 (python):
```python
adata = scvi.data.heart_cell_atlas_subsampled(save_path=save_dir.name)
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.filter_genes(adata, min_counts=3)
adata
```

Example 15 (python):
```python
adata = scvi.data.heart_cell_atlas_subsampled(save_path=save_dir.name)
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.filter_genes(adata, min_counts=3)
adata
```

Example 16 (unknown):
```unknown
INFO     Downloading file at /tmp/tmpm39z7l16/hca_subsampled_20k.h5ad
```

Example 17 (unknown):
```unknown
INFO     Downloading file at /tmp/tmpm39z7l16/hca_subsampled_20k.h5ad
```

Example 18 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 26469
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts'
    uns: 'cell_type_colors'
    layers: 'counts'
```

Example 19 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 26469
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts'
    uns: 'cell_type_colors'
    layers: 'counts'
```

Example 20 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 21 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 22 (python):
```python
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=1200,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="cell_source",
)
adata
```

Example 23 (python):
```python
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=1200,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="cell_source",
)
adata
```

Example 24 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'cell_type_colors', 'log1p', 'hvg'
    layers: 'counts'
```

Example 25 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'cell_type_colors', 'log1p', 'hvg'
    layers: 'counts'
```

Example 26 (unknown):
```unknown
setup_anndata
```

Example 27 (python):
```python
model_cls = scvi.model.SCVI
model_cls.setup_anndata(
    adata,
    layer="counts",
    labels_key="cell_type",
    batch_key="cell_source",
    categorical_covariate_keys=["donor"],
    continuous_covariate_keys=["percent_mito", "percent_ribo"],
)
```

Example 28 (python):
```python
model_cls = scvi.model.SCVI
model_cls.setup_anndata(
    adata,
    layer="counts",
    labels_key="cell_type",
    batch_key="cell_source",
    categorical_covariate_keys=["donor"],
    continuous_covariate_keys=["percent_mito", "percent_ribo"],
)
```

Example 29 (unknown):
```unknown
ray.tune.Tuner
```

Example 30 (unknown):
```unknown
search_space = {
    "model_params": {"n_hidden": tune.choice([64, 128, 256]), "n_layers": tune.choice([1, 2, 3])},
    "train_params": {"max_epochs": 100, "plan_kwargs": {"lr": tune.loguniform(1e-4, 1e-2)}},
}
```

Example 31 (unknown):
```unknown
search_space = {
    "model_params": {"n_hidden": tune.choice([64, 128, 256]), "n_layers": tune.choice([1, 2, 3])},
    "train_params": {"max_epochs": 100, "plan_kwargs": {"lr": tune.loguniform(1e-4, 1e-2)}},
}
```

Example 32 (unknown):
```unknown
num_samples
```

Example 33 (unknown):
```unknown
num_samples=2
```

Example 34 (unknown):
```unknown
model1 = {
    "n_hidden": 64,
    "n_layers": 1,
    "lr": 0.001,
}
model2 = {
    "n_hidden": 64,
    "n_layers": 3,
    "lr": 0.0001,
}
```

Example 35 (unknown):
```unknown
model1 = {
    "n_hidden": 64,
    "n_layers": 1,
    "lr": 0.001,
}
model2 = {
    "n_hidden": 64,
    "n_layers": 3,
    "lr": 0.0001,
}
```

Example 36 (unknown):
```unknown
TuneAnalysis
```

Example 37 (unknown):
```unknown
ray.init(log_to_driver=False)
```

Example 38 (unknown):
```unknown
ray.init(log_to_driver=False)
```

Example 39 (python):
```python
results = autotune.run_autotune(
    model_cls,
    data=adata,
    mode="min",
    metrics="validation_loss",
    search_space=search_space,
    num_samples=5,
    resources={"cpu": 10, "gpu": 1},
    ignore_reinit_error=True,
)
```

Example 40 (python):
```python
results = autotune.run_autotune(
    model_cls,
    data=adata,
    mode="min",
    metrics="validation_loss",
    search_space=search_space,
    num_samples=5,
    resources={"cpu": 10, "gpu": 1},
    ignore_reinit_error=True,
)
```

Example 41 (python):
```python
print(results.result_grid)
```

Example 42 (python):
```python
print(results.result_grid)
```

Example 43 (unknown):
```unknown
ResultGrid<[
  Result(
    metrics={'validation_loss': 285.8315124511719},
    path='/tmp/tmpm39z7l16/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/_trainable_16e0a480_1_n_hidden=128,n_layers=1,max_epochs=100,lr=0.0006_2025-09-12_12-33-00',
    filesystem='local',
    checkpoint=None
  ),
  Result(
    metrics={'validation_loss': 284.8199768066406},
    path='/tmp/tmpm39z7l16/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/_trainable_98233ae0_2_n_hidden=256,n_layers=3,max_epochs=100,lr=0.0025_2025-09-12_12-33-08',
    filesystem='local',
    checkpoint=None
  ),
  Result(
    metrics={'validation_loss': 285.11407470703125},
    path='/tmp/tmpm39z7l16/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/_trainable_032afea4_3_n_hidden=128,n_layers=2,max_epochs=100,lr=0.0015_2025-09-12_12-34-17',
    filesystem='local',
    checkpoint=None
  ),
  Result(
    metrics={'validation_loss': 499.2536315917969},
    path='/tmp/tmpm39z7l16/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/_trainable_b53bbb59_4_n_hidden=64,n_layers=2,max_epochs=100,lr=0.0004_2025-09-12_12-35-11',
    filesystem='local',
    checkpoint=None
  ),
  Result(
    metrics={'validation_loss': 284.6092834472656},
    path='/tmp/tmpm39z7l16/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/_trainable_4cc54ef4_5_n_hidden=256,n_layers=3,max_epochs=100,lr=0.0031_2025-09-12_12-36-25',
    filesystem='local',
    checkpoint=None
  )
]>
```

Example 44 (unknown):
```unknown
ResultGrid<[
  Result(
    metrics={'validation_loss': 285.8315124511719},
    path='/tmp/tmpm39z7l16/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/_trainable_16e0a480_1_n_hidden=128,n_layers=1,max_epochs=100,lr=0.0006_2025-09-12_12-33-00',
    filesystem='local',
    checkpoint=None
  ),
  Result(
    metrics={'validation_loss': 284.8199768066406},
    path='/tmp/tmpm39z7l16/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/_trainable_98233ae0_2_n_hidden=256,n_layers=3,max_epochs=100,lr=0.0025_2025-09-12_12-33-08',
    filesystem='local',
    checkpoint=None
  ),
  Result(
    metrics={'validation_loss': 285.11407470703125},
    path='/tmp/tmpm39z7l16/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/_trainable_032afea4_3_n_hidden=128,n_layers=2,max_epochs=100,lr=0.0015_2025-09-12_12-34-17',
    filesystem='local',
    checkpoint=None
  ),
  Result(
    metrics={'validation_loss': 499.2536315917969},
    path='/tmp/tmpm39z7l16/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/_trainable_b53bbb59_4_n_hidden=64,n_layers=2,max_epochs=100,lr=0.0004_2025-09-12_12-35-11',
    filesystem='local',
    checkpoint=None
  ),
  Result(
    metrics={'validation_loss': 284.6092834472656},
    path='/tmp/tmpm39z7l16/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/scvi_3475b89a-aafc-47f9-81ec-f81c730d6f3a/_trainable_4cc54ef4_5_n_hidden=256,n_layers=3,max_epochs=100,lr=0.0031_2025-09-12_12-36-25',
    filesystem='local',
    checkpoint=None
  )
]>
```

Example 45 (unknown):
```unknown
scib-metrics
```

Example 46 (unknown):
```unknown
search_space_scib = {
    "model_params": {"n_hidden": tune.choice([64, 128, 256]), "n_layers": tune.choice([1, 2, 3])},
    "train_params": {"max_epochs": 100, "plan_kwargs": {"lr": tune.loguniform(1e-4, 1e-2)}},
}
```

Example 47 (unknown):
```unknown
search_space_scib = {
    "model_params": {"n_hidden": tune.choice([64, 128, 256]), "n_layers": tune.choice([1, 2, 3])},
    "train_params": {"max_epochs": 100, "plan_kwargs": {"lr": tune.loguniform(1e-4, 1e-2)}},
}
```

Example 48 (python):
```python
results_scib = autotune.run_autotune(
    model_cls,
    data=adata,
    metrics="Batch correction",
    mode="max",
    search_space=search_space_scib,
    num_samples=2,
    seed=0,
    scheduler="asha",
    searcher="hyperopt",
    resources={"cpu": 20, "gpu": 0},
    scib_subsample_rows=10000,
    local_mode=True,
    ignore_reinit_error=True,
    solver="randomized",
)
```

Example 49 (python):
```python
results_scib = autotune.run_autotune(
    model_cls,
    data=adata,
    metrics="Batch correction",
    mode="max",
    search_space=search_space_scib,
    num_samples=2,
    seed=0,
    scheduler="asha",
    searcher="hyperopt",
    resources={"cpu": 20, "gpu": 0},
    scib_subsample_rows=10000,
    local_mode=True,
    ignore_reinit_error=True,
    solver="randomized",
)
```

Example 50 (python):
```python
model1 = scvi.model.SCVI(adata, n_hidden=128, n_layers=1)
model1.train(max_epochs=100, plan_kwargs={"lr": 0.0005})
adata.obsm["X_scVI1"] = model1.get_latent_representation()
```

Example 51 (python):
```python
model1 = scvi.model.SCVI(adata, n_hidden=128, n_layers=1)
model1.train(max_epochs=100, plan_kwargs={"lr": 0.0005})
adata.obsm["X_scVI1"] = model1.get_latent_representation()
```

Example 52 (python):
```python
sc.pp.neighbors(adata, use_rep="X_scVI1")
sc.tl.umap(adata, min_dist=0.3)
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
)
sc.pl.umap(
    adata,
    color=["cell_source"],
    ncols=2,
    frameon=False,
)
```

Example 53 (python):
```python
sc.pp.neighbors(adata, use_rep="X_scVI1")
sc.tl.umap(adata, min_dist=0.3)
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
)
sc.pl.umap(
    adata,
    color=["cell_source"],
    ncols=2,
    frameon=False,
)
```

Example 54 (python):
```python
model2 = scvi.model.SCVI(adata, n_hidden=256, n_layers=3)
model2.train(max_epochs=100, plan_kwargs={"lr": 0.0025})
adata.obsm["X_scVI2"] = model2.get_latent_representation()
```

Example 55 (python):
```python
model2 = scvi.model.SCVI(adata, n_hidden=256, n_layers=3)
model2.train(max_epochs=100, plan_kwargs={"lr": 0.0025})
adata.obsm["X_scVI2"] = model2.get_latent_representation()
```

Example 56 (python):
```python
sc.pp.neighbors(adata, use_rep="X_scVI2")
sc.tl.umap(adata, min_dist=0.3)
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
)
sc.pl.umap(
    adata,
    color=["cell_source"],
    ncols=2,
    frameon=False,
)
```

Example 57 (python):
```python
sc.pp.neighbors(adata, use_rep="X_scVI2")
sc.tl.umap(adata, min_dist=0.3)
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
)
sc.pl.umap(
    adata,
    color=["cell_source"],
    ncols=2,
    frameon=False,
)
```

Example 58 (python):
```python
# Manual Check:
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adata,
    batch_key="cell_source",
    label_key="cell_type",
    embedding_obsm_keys=["X_pca", "X_scVI1", "X_scVI2"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 59 (python):
```python
# Manual Check:
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adata,
    batch_key="cell_source",
    label_key="cell_type",
    embedding_obsm_keys=["X_pca", "X_scVI1", "X_scVI2"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 60 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 61 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 62 (unknown):
```unknown
<plottable.table.Table at 0x76ab564252b0>
```

Example 63 (unknown):
```unknown
<plottable.table.Table at 0x76ab564252b0>
```

Example 64 (unknown):
```unknown
scib-metrics
```

---

## Minification — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/use_cases/minification.html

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

import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 6 (python):
```python
import os
import tempfile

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
adata = scvi.data.heart_cell_atlas_subsampled(save_path=save_dir.name)
```

Example 14 (python):
```python
adata = scvi.data.heart_cell_atlas_subsampled(save_path=save_dir.name)
```

Example 15 (unknown):
```unknown
INFO     Downloading file at /tmp/tmpyhtb3zgo/hca_subsampled_20k.h5ad
```

Example 16 (unknown):
```unknown
INFO     Downloading file at /tmp/tmpyhtb3zgo/hca_subsampled_20k.h5ad
```

Example 17 (python):
```python
sc.pp.filter_genes(adata, min_counts=3)
adata.layers["counts"] = adata.X.copy()
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=1200,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="cell_source",
)
```

Example 18 (python):
```python
sc.pp.filter_genes(adata, min_counts=3)
adata.layers["counts"] = adata.X.copy()
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=1200,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="cell_source",
)
```

Example 19 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    categorical_covariate_keys=["cell_source", "donor"],
    continuous_covariate_keys=["percent_mito", "percent_ribo"],
)
model = scvi.model.SCVI(adata)
```

Example 20 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    categorical_covariate_keys=["cell_source", "donor"],
    continuous_covariate_keys=["percent_mito", "percent_ribo"],
)
model = scvi.model.SCVI(adata)
```

Example 21 (unknown):
```unknown
model.train(max_epochs=20)
```

Example 22 (unknown):
```unknown
model.train(max_epochs=20)
```

Example 23 (unknown):
```unknown
model_path = os.path.join(save_dir.name, "scvi_hca")
model.save(model_path, save_anndata=True, overwrite=True)
```

Example 24 (unknown):
```unknown
model_path = os.path.join(save_dir.name, "scvi_hca")
model.save(model_path, save_anndata=True, overwrite=True)
```

Example 25 (unknown):
```unknown
model = scvi.model.SCVI.load(model_path)
model
```

Example 26 (unknown):
```unknown
model = scvi.model.SCVI.load(model_path)
model
```

Example 27 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca/model.pt already downloaded
```

Example 28 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca/model.pt already downloaded
```

Example 29 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: False
```

Example 30 (python):
```python
model.adata
```

Example 31 (python):
```python
model.adata
```

Example 32 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used', '_scvi_batch', '_scvi_labels'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: '_scvi_manager_uuid', '_scvi_uuid', 'cell_type_colors', 'hvg', 'log1p'
    obsm: '_scvi_extra_categorical_covs', '_scvi_extra_continuous_covs'
    layers: 'counts'
```

Example 33 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used', '_scvi_batch', '_scvi_labels'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: '_scvi_manager_uuid', '_scvi_uuid', 'cell_type_colors', 'hvg', 'log1p'
    obsm: '_scvi_extra_categorical_covs', '_scvi_extra_continuous_covs'
    layers: 'counts'
```

Example 34 (python):
```python
model.adata.raw
```

Example 35 (python):
```python
model.adata.raw
```

Example 36 (unknown):
```unknown
<anndata._core.raw.Raw at 0x7a7222581640>
```

Example 37 (unknown):
```unknown
<anndata._core.raw.Raw at 0x7a7222581640>
```

Example 38 (python):
```python
model.adata
```

Example 39 (python):
```python
bdata = model.adata
bdata is model.adata  # this should be True because we didn't copy the anndata object
```

Example 40 (python):
```python
bdata = model.adata
bdata is model.adata  # this should be True because we didn't copy the anndata object
```

Example 41 (python):
```python
model.minify_adata()
```

Example 42 (python):
```python
qzm, qzv = model.get_latent_representation(give_mean=False, return_dist=True)
model.adata.obsm["X_latent_qzm"] = qzm
model.adata.obsm["X_latent_qzv"] = qzv

model.minify_adata()
```

Example 43 (python):
```python
qzm, qzv = model.get_latent_representation(give_mean=False, return_dist=True)
model.adata.obsm["X_latent_qzm"] = qzm
model.adata.obsm["X_latent_qzv"] = qzv

model.minify_adata()
```

Example 44 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
INFO     Generating sequential column names
INFO     Generating sequential column names
```

Example 45 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
INFO     Generating sequential column names
INFO     Generating sequential column names
```

Example 46 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: True
```

Example 47 (unknown):
```unknown
minified_data_type
```

Example 48 (unknown):
```unknown
model.minified_data_type
```

Example 49 (unknown):
```unknown
model.minified_data_type
```

Example 50 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 51 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 52 (python):
```python
model.adata
```

Example 53 (python):
```python
model.adata
```

Example 54 (python):
```python
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: '_scvi_manager_uuid', 'cell_type_colors', 'hvg', 'log1p', '_scvi_adata_minify_type', '_scvi_uuid'
    obsm: '_scvi_extra_categorical_covs', '_scvi_extra_continuous_covs', 'X_latent_qzm', 'X_latent_qzv', '_scvi_latent_qzm', '_scvi_latent_qzv'
    layers: 'counts'
```

Example 55 (python):
```python
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: '_scvi_manager_uuid', 'cell_type_colors', 'hvg', 'log1p', '_scvi_adata_minify_type', '_scvi_uuid'
    obsm: '_scvi_extra_categorical_covs', '_scvi_extra_continuous_covs', 'X_latent_qzm', 'X_latent_qzv', '_scvi_latent_qzm', '_scvi_latent_qzv'
    layers: 'counts'
```

Example 56 (python):
```python
model.adata is bdata
```

Example 57 (python):
```python
model.adata is bdata
```

Example 58 (python):
```python
adata.layers["counts"]
```

Example 59 (python):
```python
adata.obsm["_scvi_latent_qzm"]
```

Example 60 (python):
```python
adata.obsm["_scvi_latent_qzv"]
```

Example 61 (python):
```python
model.adata.X
```

Example 62 (python):
```python
model.adata.X
```

Example 63 (unknown):
```unknown
<Compressed Sparse Row sparse matrix of dtype 'float64'
	with 0 stored elements and shape (18641, 1200)>
```

Example 64 (unknown):
```unknown
<Compressed Sparse Row sparse matrix of dtype 'float64'
	with 0 stored elements and shape (18641, 1200)>
```

Example 65 (python):
```python
model.adata.layers["counts"]
```

Example 66 (python):
```python
model.adata.layers["counts"]
```

Example 67 (unknown):
```unknown
<Compressed Sparse Row sparse matrix of dtype 'float64'
	with 0 stored elements and shape (18641, 1200)>
```

Example 68 (unknown):
```unknown
<Compressed Sparse Row sparse matrix of dtype 'float64'
	with 0 stored elements and shape (18641, 1200)>
```

Example 69 (python):
```python
model.adata.raw is None
```

Example 70 (python):
```python
model.adata.raw is None
```

Example 71 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used', '_scvi_batch', '_scvi_labels'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: '_scvi_manager_uuid', '_scvi_uuid', 'cell_type_colors', 'hvg', 'log1p'
    obsm: '_scvi_extra_categorical_covs', '_scvi_extra_continuous_covs', 'X_latent_qzm', 'X_latent_qzv'
    layers: 'counts'
```

Example 72 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used', '_scvi_batch', '_scvi_labels'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: '_scvi_manager_uuid', '_scvi_uuid', 'cell_type_colors', 'hvg', 'log1p'
    obsm: '_scvi_extra_categorical_covs', '_scvi_extra_continuous_covs', 'X_latent_qzm', 'X_latent_qzv'
    layers: 'counts'
```

Example 73 (unknown):
```unknown
minified_model_path = os.path.join(save_dir.name, "scvi_hca_minified")
model.save(minified_model_path, save_anndata=True, overwrite=True)
```

Example 74 (unknown):
```unknown
minified_model_path = os.path.join(save_dir.name, "scvi_hca_minified")
model.save(minified_model_path, save_anndata=True, overwrite=True)
```

Example 75 (python):
```python
before = os.path.getsize(os.path.join(model_path, "adata.h5ad")) // (1024 * 1024)
after = os.path.getsize(os.path.join(minified_model_path, "adata.h5ad")) // (1024 * 1024)

print(f"AnnData size before minification: {before} MB")
print(f"AnnData size after minification: {after} MB")
```

Example 76 (python):
```python
before = os.path.getsize(os.path.join(model_path, "adata.h5ad")) // (1024 * 1024)
after = os.path.getsize(os.path.join(minified_model_path, "adata.h5ad")) // (1024 * 1024)

print(f"AnnData size before minification: {before} MB")
print(f"AnnData size after minification: {after} MB")
```

Example 77 (unknown):
```unknown
AnnData size before minification: 212 MB
AnnData size after minification: 8 MB
```

Example 78 (unknown):
```unknown
AnnData size before minification: 212 MB
AnnData size after minification: 8 MB
```

Example 79 (python):
```python
_scvi_adata_minify_type
```

Example 80 (unknown):
```unknown
model.minified_data_type
```

Example 81 (python):
```python
model.adata.uns["_scvi_adata_minify_type"]
```

Example 82 (python):
```python
model.adata.uns["_scvi_adata_minify_type"]
```

Example 83 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 84 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 85 (python):
```python
scvi.data._utils._is_minified(model.adata)
```

Example 86 (python):
```python
scvi.data._utils._is_minified(model.adata)
```

Example 87 (unknown):
```unknown
_scvi_observed_lib_size
```

Example 88 (unknown):
```unknown
get_likelihood_parameters
```

Example 89 (python):
```python
model_orig = scvi.model.SCVI.load(model_path)

print("Running `get_likelihood_parameters` without minified data...")
%timeit model_orig.get_likelihood_parameters(n_samples=3, give_mean=True)
```

Example 90 (python):
```python
model_orig = scvi.model.SCVI.load(model_path)

print("Running `get_likelihood_parameters` without minified data...")
%timeit model_orig.get_likelihood_parameters(n_samples=3, give_mean=True)
```

Example 91 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca/model.pt already downloaded
Running `get_likelihood_parameters` without minified data...
2.19 s ± 30.4 ms per loop (mean ± std. dev. of 7 runs, 1 loop each)
```

Example 92 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca/model.pt already downloaded
Running `get_likelihood_parameters` without minified data...
2.19 s ± 30.4 ms per loop (mean ± std. dev. of 7 runs, 1 loop each)
```

Example 93 (python):
```python
print("Running `get_likelihood_parameters` with minified data...")
%timeit model.get_likelihood_parameters(n_samples=3, give_mean=True)
```

Example 94 (python):
```python
print("Running `get_likelihood_parameters` with minified data...")
%timeit model.get_likelihood_parameters(n_samples=3, give_mean=True)
```

Example 95 (unknown):
```unknown
Running `get_likelihood_parameters` with minified data...
2.28 s ± 76.2 ms per loop (mean ± std. dev. of 7 runs, 1 loop each)
```

Example 96 (unknown):
```unknown
Running `get_likelihood_parameters` with minified data...
2.28 s ± 76.2 ms per loop (mean ± std. dev. of 7 runs, 1 loop each)
```

Example 97 (python):
```python
model.save(minified_model_path, overwrite=True, save_anndata=True)

# load saved model with saved (minified) adata
loaded_model = scvi.model.SCVI.load(minified_model_path)
loaded_model
```

Example 98 (python):
```python
model.save(minified_model_path, overwrite=True, save_anndata=True)

# load saved model with saved (minified) adata
loaded_model = scvi.model.SCVI.load(minified_model_path)
loaded_model
```

Example 99 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca_minified/model.pt already downloaded
```

Example 100 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca_minified/model.pt already downloaded
```

Example 101 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: True
```

Example 102 (python):
```python
loaded_model = scvi.model.SCVI.load(model_path, adata=bdata)
loaded_model
```

Example 103 (python):
```python
loaded_model = scvi.model.SCVI.load(model_path, adata=bdata)
loaded_model
```

Example 104 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca/model.pt already downloaded
```

Example 105 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca/model.pt already downloaded
```

Example 106 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: False
```

Example 107 (python):
```python
scvi.data._utils._is_minified(model.adata)
```

Example 108 (python):
```python
scvi.data._utils._is_minified(model.adata)
```

Example 109 (python):
```python
try:
    scvi.model.SCVI.load(model_path, adata=model.adata)
except KeyError as e:
    print("KeyError: " + str(e))
```

Example 110 (python):
```python
try:
    scvi.model.SCVI.load(model_path, adata=model.adata)
except KeyError as e:
    print("KeyError: " + str(e))
```

Example 111 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca/model.pt already downloaded
KeyError: 'state_registry'
```

Example 112 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca/model.pt already downloaded
KeyError: 'state_registry'
```

Example 113 (unknown):
```unknown
BaseMinifiedModeModelClass
```

Example 114 (python):
```python
minify_adata()
```

Example 115 (unknown):
```unknown
BaseMinifiedModeModelClass
```

Example 116 (unknown):
```unknown
BaseMinifiedModeModuleClass
```

---

## Preprocessing datasets for analysis with scvi-tools — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/use_cases/preprocessing.html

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
  - Preprocessing#
- CITE-seq#
  - Relevant CITE-seq Tutorials#
  - Preprocessing#
- Multiome#
  - Relevant Multiome Tutorials#
  - Preprocessing#
- Spatial transciptomics#
  - Relevant Spatial transciptomics Tutorials#
  - Preprocessing#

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

Example 2 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (unknown):
```unknown
INFO     scvi-colab: Installing scvi-tools.                                                                        
INFO     scvi-colab: Install successful. Testing import.
```

Example 4 (unknown):
```unknown
INFO     scvi-colab: Installing scvi-tools.                                                                        
INFO     scvi-colab: Install successful. Testing import.
```

Example 5 (python):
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

Example 6 (python):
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
Last run with scvi-tools version: 1.3.1.post1
```

Example 10 (unknown):
```unknown
Last run with scvi-tools version: 1.3.1.post1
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
adata.layers["counts"] = adata.X.copy()
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
```

Example 18 (python):
```python
adata.layers["counts"] = adata.X.copy()
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
```

Example 19 (python):
```python
adata.raw = adata  # keep full dimension safe
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=2000,
    flavor="seurat_v3",
    layer="counts",
    subset=True,
    batch_key="batch",  # Change depending on the batch key for your dataset
)
```

Example 20 (python):
```python
adata.raw = adata  # keep full dimension safe
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=2000,
    flavor="seurat_v3",
    layer="counts",
    subset=True,
    batch_key="batch",  # Change depending on the batch key for your dataset
)
```

Example 21 (python):
```python
# Save preprocessed data for later use
adata.write_h5ad("lung_atlas_preprocessed.h5ad")
```

Example 22 (python):
```python
# Save preprocessed data for later use
adata.write_h5ad("lung_atlas_preprocessed.h5ad")
```

Example 23 (python):
```python
def download_data(save_path: str, fname: str = "atac_pbmc_5k") -> str:
    """Download the data files."""
    data_paths = pooch.retrieve(
        url="https://cf.10xgenomics.com/samples/cell-atac/1.2.0/atac_pbmc_5k_nextgem/atac_pbmc_5k_nextgem_filtered_peak_bc_matrix.tar.gz",
        known_hash="78e536a1508108fa5bd3b411a7484809c011f3403800369b20db05bdbfeb2284",
        fname=fname,
        path=save_path,
        processor=pooch.Untar(),
        progressbar=True,
    )
    return str(Path(data_paths[0]).parent)
```

Example 24 (python):
```python
def download_data(save_path: str, fname: str = "atac_pbmc_5k") -> str:
    """Download the data files."""
    data_paths = pooch.retrieve(
        url="https://cf.10xgenomics.com/samples/cell-atac/1.2.0/atac_pbmc_5k_nextgem/atac_pbmc_5k_nextgem_filtered_peak_bc_matrix.tar.gz",
        known_hash="78e536a1508108fa5bd3b411a7484809c011f3403800369b20db05bdbfeb2284",
        fname=fname,
        path=save_path,
        processor=pooch.Untar(),
        progressbar=True,
    )
    return str(Path(data_paths[0]).parent)
```

Example 25 (unknown):
```unknown
data_path = download_data(save_dir.name)
```

Example 26 (unknown):
```unknown
data_path = download_data(save_dir.name)
```

Example 27 (unknown):
```unknown
scvi.data.read_10x_atac
```

Example 28 (python):
```python
adata = scvi.data.read_10x_atac(data_path)
adata
```

Example 29 (python):
```python
adata = scvi.data.read_10x_atac(data_path)
adata
```

Example 30 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4585 × 115554
    obs: 'batch_id'
    var: 'chr', 'start', 'end'
```

Example 31 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4585 × 115554
    obs: 'batch_id'
    var: 'chr', 'start', 'end'
```

Example 32 (python):
```python
print("# regions before filtering:", adata.shape[-1])

# compute the threshold: 5% of the cells
min_cells = int(adata.shape[0] * 0.05)
# in-place filtering of regions
sc.pp.filter_genes(adata, min_cells=min_cells)

print("# regions after filtering:", adata.shape[-1])
```

Example 33 (python):
```python
print("# regions before filtering:", adata.shape[-1])

# compute the threshold: 5% of the cells
min_cells = int(adata.shape[0] * 0.05)
# in-place filtering of regions
sc.pp.filter_genes(adata, min_cells=min_cells)

print("# regions after filtering:", adata.shape[-1])
```

Example 34 (unknown):
```unknown
# regions before filtering: 115554
# regions after filtering: 33142
```

Example 35 (unknown):
```unknown
# regions before filtering: 115554
# regions after filtering: 33142
```

Example 36 (python):
```python
adata.write_h5ad("atac_pbmc_5k_preprocessed.h5ad")
```

Example 37 (python):
```python
adata.write_h5ad("atac_pbmc_5k_preprocessed.h5ad")
```

Example 38 (python):
```python
def download_data(save_path: str, fname: str = "CITE-seq_pbmc_10k") -> str:
    """Download the data files."""
    if fname == "CITE-seq_pbmc_10k":
        hash = "md5:26d53ffe08b5f7d3b28df61b592d51fb"
        url = "https://cf.10xgenomics.com/samples/cell-exp/3.0.0/pbmc_10k_protein_v3/pbmc_10k_protein_v3_filtered_feature_bc_matrix.tar.gz"
    else:
        hash = "md5:9be3d672b0445b944ca06a507c3d780b"
        url = "https://cf.10xgenomics.com/samples/cell-exp/3.1.0/5k_pbmc_protein_v3/5k_pbmc_protein_v3_filtered_feature_bc_matrix.tar.gz"

    data_paths = pooch.retrieve(
        url=url,
        known_hash=hash,
        fname=fname,
        path=save_path,
        processor=pooch.Untar(),
        progressbar=True,
    )
    return str(Path(data_paths[0]).parent)
```

Example 39 (python):
```python
def download_data(save_path: str, fname: str = "CITE-seq_pbmc_10k") -> str:
    """Download the data files."""
    if fname == "CITE-seq_pbmc_10k":
        hash = "md5:26d53ffe08b5f7d3b28df61b592d51fb"
        url = "https://cf.10xgenomics.com/samples/cell-exp/3.0.0/pbmc_10k_protein_v3/pbmc_10k_protein_v3_filtered_feature_bc_matrix.tar.gz"
    else:
        hash = "md5:9be3d672b0445b944ca06a507c3d780b"
        url = "https://cf.10xgenomics.com/samples/cell-exp/3.1.0/5k_pbmc_protein_v3/5k_pbmc_protein_v3_filtered_feature_bc_matrix.tar.gz"

    data_paths = pooch.retrieve(
        url=url,
        known_hash=hash,
        fname=fname,
        path=save_path,
        processor=pooch.Untar(),
        progressbar=True,
    )
    return str(Path(data_paths[0]).parent)
```

Example 40 (unknown):
```unknown
data_path1 = download_data(save_dir.name)
data_path2 = download_data(save_dir.name, "CITE-seq_pbmc_5k")
```

Example 41 (unknown):
```unknown
data_path1 = download_data(save_dir.name)
data_path2 = download_data(save_dir.name, "CITE-seq_pbmc_5k")
```

Example 42 (unknown):
```unknown
mdata1 = muon.read_10x_mtx(data_path1)
mdata2 = muon.read_10x_mtx(data_path2)
```

Example 43 (unknown):
```unknown
mdata1 = muon.read_10x_mtx(data_path1)
mdata2 = muon.read_10x_mtx(data_path2)
```

Example 44 (unknown):
```unknown
# Create batch annotations
mdata1.mod["rna"].obs["batch"] = "10kpbmc"
mdata2.mod["rna"].obs["batch"] = "5kpbmc"
```

Example 45 (unknown):
```unknown
# Create batch annotations
mdata1.mod["rna"].obs["batch"] = "10kpbmc"
mdata2.mod["rna"].obs["batch"] = "5kpbmc"
```

Example 46 (unknown):
```unknown
MuData object with n_obs × n_vars = 7865 × 33555
  var:	'gene_ids', 'feature_types'
  2 modalities
    rna:	7865 x 33538
      obs:	'batch'
      var:	'gene_ids', 'feature_types'
    prot:	7865 x 17
      var:	'gene_ids', 'feature_types'
```

Example 47 (unknown):
```unknown
MuData object with n_obs × n_vars = 5247 × 33570
  var:	'gene_ids', 'feature_types'
  2 modalities
    rna:	5247 x 33538
      obs:	'batch'
      var:	'gene_ids', 'feature_types'
    prot:	5247 x 32
      var:	'gene_ids', 'feature_types'
```

Example 48 (unknown):
```unknown
# Make variable names unique
mdata1.mod["rna"].var_names_make_unique()
mdata2.mod["rna"].var_names_make_unique()

# Filter to shared genes and proteins between the two datasets with an inner join
rna_c = ad.concat([mdata1.mod["rna"], mdata2.mod["rna"]])
rna_c.obs_names_make_unique()

prot_c = ad.concat([mdata1.mod["prot"], mdata2.mod["prot"]])
prot_c.obs_names_make_unique()
mdata = md.MuData({"rna": rna_c, "prot": prot_c})
```

Example 49 (unknown):
```unknown
# Make variable names unique
mdata1.mod["rna"].var_names_make_unique()
mdata2.mod["rna"].var_names_make_unique()

# Filter to shared genes and proteins between the two datasets with an inner join
rna_c = ad.concat([mdata1.mod["rna"], mdata2.mod["rna"]])
rna_c.obs_names_make_unique()

prot_c = ad.concat([mdata1.mod["prot"], mdata2.mod["prot"]])
prot_c.obs_names_make_unique()
mdata = md.MuData({"rna": rna_c, "prot": prot_c})
```

Example 50 (unknown):
```unknown
MuData object with n_obs × n_vars = 13112 × 33555
  2 modalities
    rna:	13112 x 33538
      obs:	'batch'
    prot:	13112 x 17
```

Example 51 (python):
```python
def filter_pbmc(mdata):
    # mdata.mod["rna"].var_names_make_unique()
    mdata.mod["rna"].layers["counts"] = mdata.mod["rna"].X.copy()
    sc.pp.normalize_total(mdata.mod["rna"])
    sc.pp.log1p(mdata.mod["rna"])

    sc.pp.highly_variable_genes(
        mdata.mod["rna"],
        n_top_genes=4000,
        flavor="seurat_v3",
        layer="counts",
    )
    # Place subsetted counts in a new modality
    mdata.mod["rna_subset"] = mdata.mod["rna"][:, mdata.mod["rna"].var["highly_variable"]].copy()
    mdata = md.MuData(mdata.mod)

    return mdata
```

Example 52 (python):
```python
def filter_pbmc(mdata):
    # mdata.mod["rna"].var_names_make_unique()
    mdata.mod["rna"].layers["counts"] = mdata.mod["rna"].X.copy()
    sc.pp.normalize_total(mdata.mod["rna"])
    sc.pp.log1p(mdata.mod["rna"])

    sc.pp.highly_variable_genes(
        mdata.mod["rna"],
        n_top_genes=4000,
        flavor="seurat_v3",
        layer="counts",
    )
    # Place subsetted counts in a new modality
    mdata.mod["rna_subset"] = mdata.mod["rna"][:, mdata.mod["rna"].var["highly_variable"]].copy()
    mdata = md.MuData(mdata.mod)

    return mdata
```

Example 53 (unknown):
```unknown
mdata = filter_pbmc(mdata)
```

Example 54 (unknown):
```unknown
mdata = filter_pbmc(mdata)
```

Example 55 (unknown):
```unknown
MuData object with n_obs × n_vars = 13112 × 37555
  3 modalities
    rna:	13112 x 33538
      obs:	'batch'
      var:	'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:	'log1p', 'hvg'
      layers:	'counts'
    prot:	13112 x 17
    rna_subset:	13112 x 4000
      obs:	'batch'
      var:	'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:	'log1p', 'hvg'
      layers:	'counts'
```

Example 56 (unknown):
```unknown
mdata.write("CITE-seq_pbmc_combined_preprocessed.h5mu")
```

Example 57 (unknown):
```unknown
mdata.write("CITE-seq_pbmc_combined_preprocessed.h5mu")
```

Example 58 (python):
```python
def load_10x_mudata(url, filename=None, cache_dir=None, hash=None):
    if filename is None:
        filename = url.split("/")[-1]
    path = pooch.retrieve(
        url=url,
        known_hash=hash,
        fname=filename,
        path=cache_dir,
    )
    mdata = muon.read_10x_h5(path)

    return mdata
```

Example 59 (python):
```python
def load_10x_mudata(url, filename=None, cache_dir=None, hash=None):
    if filename is None:
        filename = url.split("/")[-1]
    path = pooch.retrieve(
        url=url,
        known_hash=hash,
        fname=filename,
        path=cache_dir,
    )
    mdata = muon.read_10x_h5(path)

    return mdata
```

Example 60 (unknown):
```unknown
mdata_multiome = load_10x_mudata(
    url="https://cf.10xgenomics.com/samples/cell-arc/2.0.0/10k_PBMC_Multiome_nextgem_Chromium_X/10k_PBMC_Multiome_nextgem_Chromium_X_filtered_feature_bc_matrix.h5",
    hash="md5:cee000a98c8a05d0456add3ff864cdb0",
    cache_dir=save_dir.name,
)
```

Example 61 (unknown):
```unknown
mdata_multiome = load_10x_mudata(
    url="https://cf.10xgenomics.com/samples/cell-arc/2.0.0/10k_PBMC_Multiome_nextgem_Chromium_X/10k_PBMC_Multiome_nextgem_Chromium_X_filtered_feature_bc_matrix.h5",
    hash="md5:cee000a98c8a05d0456add3ff864cdb0",
    cache_dir=save_dir.name,
)
```

Example 62 (python):
```python
Added `interval` annotation for features from /tmp/tmpqnuvt5cb/10k_PBMC_Multiome_nextgem_Chromium_X_filtered_feature_bc_matrix.h5
```

Example 63 (python):
```python
Added `interval` annotation for features from /tmp/tmpqnuvt5cb/10k_PBMC_Multiome_nextgem_Chromium_X_filtered_feature_bc_matrix.h5
```

Example 64 (unknown):
```unknown
mdata_expr = load_10x_mudata(
    url="https://cf.10xgenomics.com/samples/cell-exp/9.0.0/5k_Human_Donor3_PBMC_3p_gem-x_5k_Human_Donor3_PBMC_3p_gem-x/5k_Human_Donor3_PBMC_3p_gem-x_5k_Human_Donor3_PBMC_3p_gem-x_count_sample_filtered_feature_bc_matrix.h5",
    hash="md5:be6fbc95481d813c8113b696ca3c3efd",
    cache_dir=save_dir.name,
)
```

Example 65 (unknown):
```unknown
mdata_expr = load_10x_mudata(
    url="https://cf.10xgenomics.com/samples/cell-exp/9.0.0/5k_Human_Donor3_PBMC_3p_gem-x_5k_Human_Donor3_PBMC_3p_gem-x/5k_Human_Donor3_PBMC_3p_gem-x_5k_Human_Donor3_PBMC_3p_gem-x_count_sample_filtered_feature_bc_matrix.h5",
    hash="md5:be6fbc95481d813c8113b696ca3c3efd",
    cache_dir=save_dir.name,
)
```

Example 66 (unknown):
```unknown
mdata_multiome
```

Example 67 (unknown):
```unknown
mdata_multiome
```

Example 68 (unknown):
```unknown
MuData object with n_obs × n_vars = 10970 × 148344
  var:	'gene_ids', 'feature_types', 'genome', 'interval'
  2 modalities
    rna:	10970 x 36601
      var:	'gene_ids', 'feature_types', 'genome', 'interval'
    atac:	10970 x 111743
      var:	'gene_ids', 'feature_types', 'genome', 'interval'
```

Example 69 (unknown):
```unknown
MuData object with n_obs × n_vars = 4782 × 38606
  var:	'gene_ids', 'feature_types', 'genome'
  1 modality
    rna:	4782 x 38606
      var:	'gene_ids', 'feature_types', 'genome'
```

Example 70 (unknown):
```unknown
# Make var names unique
for m in [mdata_expr, mdata_multiome]:
    m.var_names_make_unique()
    m.update()
```

Example 71 (unknown):
```unknown
# Make var names unique
for m in [mdata_expr, mdata_multiome]:
    m.var_names_make_unique()
    m.update()
```

Example 72 (python):
```python
# Create a zero-filled ATAC AnnData with same variables as multiome ATAC
empty_atac = ad.AnnData(
    X=np.zeros((mdata_expr.n_obs, mdata_multiome.mod["atac"].n_vars)),
    var=mdata_multiome.mod["atac"].var.copy(),
    obs=mdata_expr.obs.copy(),
)

# Add ATAC modality to the RNA-only MuData
mdata_expr.mod["atac"] = empty_atac
```

Example 73 (python):
```python
# Create a zero-filled ATAC AnnData with same variables as multiome ATAC
empty_atac = ad.AnnData(
    X=np.zeros((mdata_expr.n_obs, mdata_multiome.mod["atac"].n_vars)),
    var=mdata_multiome.mod["atac"].var.copy(),
    obs=mdata_expr.obs.copy(),
)

# Add ATAC modality to the RNA-only MuData
mdata_expr.mod["atac"] = empty_atac
```

Example 74 (unknown):
```unknown
mdata = md.concat([mdata_multiome, mdata_expr], label="dataset")
```

Example 75 (unknown):
```unknown
mdata = md.concat([mdata_multiome, mdata_expr], label="dataset")
```

Example 76 (unknown):
```unknown
MuData object with n_obs × n_vars = 15752 × 135155
  obs:	'dataset'
  2 modalities
    atac:	15752 x 111743
      obs:	'dataset'
    rna:	15752 x 23412
      obs:	'dataset'
```

Example 77 (python):
```python
print(mdata.mod["rna"].shape)
sc.pp.filter_genes(mdata.mod["rna"], min_cells=int(mdata.mod["rna"].shape[0] * 0.1))
print(mdata.mod["rna"].shape)
```

Example 78 (python):
```python
print(mdata.mod["rna"].shape)
sc.pp.filter_genes(mdata.mod["rna"], min_cells=int(mdata.mod["rna"].shape[0] * 0.1))
print(mdata.mod["rna"].shape)
```

Example 79 (unknown):
```unknown
(15752, 23412)
(15752, 5947)
```

Example 80 (unknown):
```unknown
(15752, 23412)
(15752, 5947)
```

Example 81 (python):
```python
print(mdata.mod["atac"].shape)
sc.pp.filter_genes(mdata.mod["atac"], min_cells=int(mdata.mod["atac"].shape[0] * 0.1))
print(mdata.mod["atac"].shape)
```

Example 82 (python):
```python
print(mdata.mod["atac"].shape)
sc.pp.filter_genes(mdata.mod["atac"], min_cells=int(mdata.mod["atac"].shape[0] * 0.1))
print(mdata.mod["atac"].shape)
```

Example 83 (unknown):
```unknown
(15752, 111743)
(15752, 15678)
```

Example 84 (unknown):
```unknown
(15752, 111743)
(15752, 15678)
```

Example 85 (unknown):
```unknown
MuData object with n_obs × n_vars = 15752 × 135155
  obs:	'dataset'
  2 modalities
    atac:	15752 x 15678
      obs:	'dataset'
      var:	'n_cells'
    rna:	15752 x 5947
      obs:	'dataset'
      var:	'n_cells'
```

Example 86 (unknown):
```unknown
# save preprocessed data
mdata.write("pbmc_multi_preprocessed.h5mu")
```

Example 87 (unknown):
```unknown
# save preprocessed data
mdata.write("pbmc_multi_preprocessed.h5mu")
```

Example 88 (unknown):
```unknown
url1 = "https://github.com/romain-lopez/DestVI-reproducibility/blob/master/lymph_node/deconvolution/ST-LN-compressed.h5ad?raw=true"
url2 = "https://github.com/romain-lopez/DestVI-reproducibility/blob/master/lymph_node/deconvolution/scRNA-LN-compressed.h5ad?raw=true"
out1 = "data/ST-LN-compressed.h5ad"
out2 = "data/scRNA-LN-compressed.h5ad"
```

Example 89 (unknown):
```unknown
url1 = "https://github.com/romain-lopez/DestVI-reproducibility/blob/master/lymph_node/deconvolution/ST-LN-compressed.h5ad?raw=true"
url2 = "https://github.com/romain-lopez/DestVI-reproducibility/blob/master/lymph_node/deconvolution/scRNA-LN-compressed.h5ad?raw=true"
out1 = "data/ST-LN-compressed.h5ad"
out2 = "data/scRNA-LN-compressed.h5ad"
```

Example 90 (python):
```python
sc_adata = sc.read(out2, backup_url=url2)
```

Example 91 (python):
```python
sc_adata = sc.read(out2, backup_url=url2)
```

Example 92 (python):
```python
# let us filter some genes
G = 2000
sc.pp.filter_genes(sc_adata, min_counts=10)

sc_adata.layers["counts"] = sc_adata.X.copy()

sc.pp.highly_variable_genes(
    sc_adata, n_top_genes=G, subset=True, layer="counts", flavor="seurat_v3"
)

sc.pp.normalize_total(sc_adata, target_sum=10e4)
sc.pp.log1p(sc_adata)
sc_adata.raw = sc_adata
```

Example 93 (python):
```python
# let us filter some genes
G = 2000
sc.pp.filter_genes(sc_adata, min_counts=10)

sc_adata.layers["counts"] = sc_adata.X.copy()

sc.pp.highly_variable_genes(
    sc_adata, n_top_genes=G, subset=True, layer="counts", flavor="seurat_v3"
)

sc.pp.normalize_total(sc_adata, target_sum=10e4)
sc.pp.log1p(sc_adata)
sc_adata.raw = sc_adata
```

Example 94 (python):
```python
st_adata = sc.read(out1, backup_url=url1)
```

Example 95 (python):
```python
st_adata = sc.read(out1, backup_url=url1)
```

Example 96 (python):
```python
st_adata.layers["counts"] = st_adata.X.copy()
st_adata.obsm["spatial"] = st_adata.obsm["location"]

sc.pp.normalize_total(st_adata, target_sum=10e4)
sc.pp.log1p(st_adata)
st_adata.raw = st_adata
```

Example 97 (python):
```python
st_adata.layers["counts"] = st_adata.X.copy()
st_adata.obsm["spatial"] = st_adata.obsm["location"]

sc.pp.normalize_total(st_adata, target_sum=10e4)
sc.pp.log1p(st_adata)
st_adata.raw = st_adata
```

Example 98 (python):
```python
# filter genes to be the same on the spatial data
intersect = np.intersect1d(sc_adata.var_names, st_adata.var_names)
st_adata = st_adata[:, intersect].copy()
sc_adata = sc_adata[:, intersect].copy()
G = len(intersect)
```

Example 99 (python):
```python
# filter genes to be the same on the spatial data
intersect = np.intersect1d(sc_adata.var_names, st_adata.var_names)
st_adata = st_adata[:, intersect].copy()
sc_adata = sc_adata[:, intersect].copy()
G = len(intersect)
```

Example 100 (python):
```python
st_adata.write_h5ad("st_lymph_node_preprocessed.h5ad")
sc_adata.write_h5ad("sc_lymph_node_preprocessed.h5ad")
```

Example 101 (python):
```python
st_adata.write_h5ad("st_lymph_node_preprocessed.h5ad")
sc_adata.write_h5ad("sc_lymph_node_preprocessed.h5ad")
```

---

## Common Modelling Use Cases — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/index_use_cases.html

**Contents:**
- Common Modelling Use Cases
- Common Modelling Use Cases#
    - Preprocessing datasets for analysis with scvi-tools
    - Model hyperparameter tuning with scVI
    - Minification
    - Using SHAP values and IntegratedGradients for cell type classification interpretability
    - Train a scVI model using multiGPU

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

Use pretrained models of scVI-hub for Tahoe100M

Preprocessing datasets for analysis with scvi-tools

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Train a scVI model using multiGPU — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/use_cases/multiGPU.html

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

Example 2 (python):
```python
import tempfile

import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.model import SCVI
```

Example 3 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection
```

Example 4 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection
```

Example 5 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 6 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 7 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 8 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 9 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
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
adata = scvi.data.heart_cell_atlas_subsampled(save_path=".")
```

Example 12 (python):
```python
adata = scvi.data.heart_cell_atlas_subsampled(save_path=".")
```

Example 13 (unknown):
```unknown
INFO     File ./hca_subsampled_20k.h5ad already downloaded
```

Example 14 (unknown):
```unknown
INFO     File ./hca_subsampled_20k.h5ad already downloaded
```

Example 15 (python):
```python
sc.pp.filter_genes(adata, min_counts=3)
```

Example 16 (python):
```python
sc.pp.filter_genes(adata, min_counts=3)
```

Example 17 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 18 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 19 (python):
```python
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=1200,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="cell_source",
)
```

Example 20 (python):
```python
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=1200,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="cell_source",
)
```

Example 21 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'cell_type_colors', 'log1p', 'hvg'
    layers: 'counts'
```

Example 22 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'cell_type_colors', 'log1p', 'hvg'
    layers: 'counts'
```

Example 23 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    categorical_covariate_keys=["cell_source", "donor"],
    continuous_covariate_keys=["percent_mito", "percent_ribo"],
)
```

Example 24 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    categorical_covariate_keys=["cell_source", "donor"],
    continuous_covariate_keys=["percent_mito", "percent_ribo"],
)
```

Example 25 (python):
```python
# model_no_multigpu = SCVI(adata)
```

Example 26 (python):
```python
# model_no_multigpu = SCVI(adata)
```

Example 27 (python):
```python
# import time
# print("Single GPU SCVI train")
# start = time.time()
# model_no_multigpu.train(
#    max_epochs=100,
#    check_val_every_n_epoch=1,
# )
# print("done")
# end = time.time()
# print(f"Elapsed time: {end - start:.2f} seconds")
# Elapsed time: 62.12 seconds
```

Example 28 (python):
```python
# import time
# print("Single GPU SCVI train")
# start = time.time()
# model_no_multigpu.train(
#    max_epochs=100,
#    check_val_every_n_epoch=1,
# )
# print("done")
# end = time.time()
# print(f"Elapsed time: {end - start:.2f} seconds")
# Elapsed time: 62.12 seconds
```

Example 29 (python):
```python
model = SCVI(adata)
```

Example 30 (python):
```python
model = SCVI(adata)
```

Example 31 (unknown):
```unknown
datasplitter_kwargs = {}
datasplitter_kwargs["drop_dataset_tail"] = True
datasplitter_kwargs["drop_last"] = False
```

Example 32 (unknown):
```unknown
datasplitter_kwargs = {}
datasplitter_kwargs["drop_dataset_tail"] = True
datasplitter_kwargs["drop_last"] = False
```

Example 33 (python):
```python
import time

print("multi GPU SCVI train")
start2 = time.time()
model.train(
    max_epochs=100,
    check_val_every_n_epoch=1,
    accelerator="gpu",
    devices=-1,
    datasplitter_kwargs=datasplitter_kwargs,
    strategy="ddp_notebook_find_unused_parameters_true",
)
print("done")
end2 = time.time()
print(f"Elapsed time: {end2 - start2:.2f} seconds")
```

Example 34 (python):
```python
import time

print("multi GPU SCVI train")
start2 = time.time()
model.train(
    max_epochs=100,
    check_val_every_n_epoch=1,
    accelerator="gpu",
    devices=-1,
    datasplitter_kwargs=datasplitter_kwargs,
    strategy="ddp_notebook_find_unused_parameters_true",
)
print("done")
end2 = time.time()
print(f"Elapsed time: {end2 - start2:.2f} seconds")
```

Example 35 (unknown):
```unknown
multi GPU SCVI train
done
Elapsed time: 40.88 seconds
```

Example 36 (unknown):
```unknown
multi GPU SCVI train
done
Elapsed time: 40.88 seconds
```

Example 37 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: False
```

Example 38 (unknown):
```unknown
assert model.is_trained
```

Example 39 (unknown):
```unknown
assert model.is_trained
```

Example 40 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
latent = model.get_latent_representation()
adata.obsm[SCVI_LATENT_KEY] = latent
latent.shape
```

Example 41 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
latent = model.get_latent_representation()
adata.obsm[SCVI_LATENT_KEY] = latent
latent.shape
```

Example 42 (unknown):
```unknown
(18641, 10)
```

Example 43 (unknown):
```unknown
(18641, 10)
```

Example 44 (unknown):
```unknown
model.save("scvi_model", overwrite=True)
```

Example 45 (unknown):
```unknown
model.save("scvi_model", overwrite=True)
```

Example 46 (python):
```python
model = scvi.model.SCVI.load("scvi_model", adata=adata)
```

Example 47 (python):
```python
model = scvi.model.SCVI.load("scvi_model", adata=adata)
```

Example 48 (unknown):
```unknown
INFO     File scvi_model/model.pt already downloaded
```

Example 49 (unknown):
```unknown
INFO     File scvi_model/model.pt already downloaded
```

Example 50 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: False
```

Example 51 (python):
```python
# run PCA then generate UMAP plots
sc.tl.pca(adata)
sc.pp.neighbors(adata, n_pcs=30, n_neighbors=20)
sc.tl.umap(adata, min_dist=0.3)
```

Example 52 (python):
```python
# run PCA then generate UMAP plots
sc.tl.pca(adata)
sc.pp.neighbors(adata, n_pcs=30, n_neighbors=20)
sc.tl.umap(adata, min_dist=0.3)
```

Example 53 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
)
sc.pl.umap(
    adata,
    color=["donor", "cell_source"],
    ncols=2,
    frameon=False,
)
```

Example 54 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
)
sc.pl.umap(
    adata,
    color=["donor", "cell_source"],
    ncols=2,
    frameon=False,
)
```

Example 55 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 56 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 57 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
)
sc.pl.umap(
    adata,
    color=["donor", "cell_source"],
    ncols=2,
    frameon=False,
)
```

Example 58 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
)
sc.pl.umap(
    adata,
    color=["donor", "cell_source"],
    ncols=2,
    frameon=False,
)
```

Example 59 (python):
```python
# neighbors were already computed using scVI
SCVI_CLUSTERS_KEY = "leiden_scVI"
sc.tl.leiden(adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)
```

Example 60 (python):
```python
# neighbors were already computed using scVI
SCVI_CLUSTERS_KEY = "leiden_scVI"
sc.tl.leiden(adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)
```

Example 61 (python):
```python
sc.pl.umap(
    adata,
    color=[SCVI_CLUSTERS_KEY],
    frameon=False,
)
```

Example 62 (python):
```python
sc.pl.umap(
    adata,
    color=[SCVI_CLUSTERS_KEY],
    frameon=False,
)
```

---

## Using SHAP values and IntegratedGradients for cell type classification interpretability — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/use_cases/interpretability.html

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
import scvi
import seaborn as sns
import torch

torch.set_float32_matmul_precision("high")
```

Example 4 (python):
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch

torch.set_float32_matmul_precision("high")
```

Example 5 (python):
```python
adata = scvi.data.pbmc_dataset()
adata.layers["counts"] = adata.X.copy()
adata.obs["batch"] = adata.obs["batch"].astype("category")
adata
```

Example 6 (python):
```python
adata = scvi.data.pbmc_dataset()
adata.layers["counts"] = adata.X.copy()
adata.obs["batch"] = adata.obs["batch"].astype("category")
adata
```

Example 7 (python):
```python
INFO     File data/gene_info_pbmc.csv already downloaded                                                           
INFO     File data/pbmc_metadata.pickle already downloaded                                                         
INFO     File data/pbmc8k/filtered_gene_bc_matrices.tar.gz already downloaded                                      
INFO     Extracting tar file                                                                                       
INFO     Removing extracted data at data/pbmc8k/filtered_gene_bc_matrices                                          
INFO     File data/pbmc4k/filtered_gene_bc_matrices.tar.gz already downloaded                                      
INFO     Extracting tar file                                                                                       
INFO     Removing extracted data at data/pbmc4k/filtered_gene_bc_matrices
```

Example 8 (python):
```python
INFO     File data/gene_info_pbmc.csv already downloaded                                                           
INFO     File data/pbmc_metadata.pickle already downloaded                                                         
INFO     File data/pbmc8k/filtered_gene_bc_matrices.tar.gz already downloaded                                      
INFO     Extracting tar file                                                                                       
INFO     Removing extracted data at data/pbmc8k/filtered_gene_bc_matrices                                          
INFO     File data/pbmc4k/filtered_gene_bc_matrices.tar.gz already downloaded                                      
INFO     Extracting tar file                                                                                       
INFO     Removing extracted data at data/pbmc4k/filtered_gene_bc_matrices
```

Example 9 (unknown):
```unknown
AnnData object with n_obs × n_vars = 11990 × 3346
    obs: 'n_counts', 'batch', 'labels', 'str_labels'
    var: 'gene_symbols', 'n_counts-0', 'n_counts-1', 'n_counts'
    uns: 'cell_types'
    obsm: 'design', 'raw_qc', 'normalized_qc', 'qc_pc'
    layers: 'counts'
```

Example 10 (unknown):
```unknown
AnnData object with n_obs × n_vars = 11990 × 3346
    obs: 'n_counts', 'batch', 'labels', 'str_labels'
    var: 'gene_symbols', 'n_counts-0', 'n_counts-1', 'n_counts'
    uns: 'cell_types'
    obsm: 'design', 'raw_qc', 'normalized_qc', 'qc_pc'
    layers: 'counts'
```

Example 11 (python):
```python
adata.var_names = adata.var["gene_symbols"]
```

Example 12 (python):
```python
adata.var_names = adata.var["gene_symbols"]
```

Example 13 (python):
```python
adata.obs.str_labels.value_counts()  # list of classes and their observations
```

Example 14 (python):
```python
adata.obs.str_labels.value_counts()  # list of classes and their observations
```

Example 15 (unknown):
```unknown
str_labels
CD4 T cells          4996
CD14+ Monocytes      2227
B cells              1621
CD8 T cells          1448
Other                 463
NK cells              457
FCGR3A+ Monocytes     351
Dendritic Cells       339
Megakaryocytes         88
Name: count, dtype: int64
```

Example 16 (unknown):
```unknown
str_labels
CD4 T cells          4996
CD14+ Monocytes      2227
B cells              1621
CD8 T cells          1448
Other                 463
NK cells              457
FCGR3A+ Monocytes     351
Dendritic Cells       339
Megakaryocytes         88
Name: count, dtype: int64
```

Example 17 (python):
```python
print("# cells, # genes before filtering:", adata.shape)

sc.pp.filter_genes(adata, min_counts=3)
sc.pp.filter_cells(adata, min_counts=3)
```

Example 18 (python):
```python
print("# cells, # genes before filtering:", adata.shape)

sc.pp.filter_genes(adata, min_counts=3)
sc.pp.filter_cells(adata, min_counts=3)
```

Example 19 (unknown):
```unknown
# cells, # genes before filtering: (11990, 3346)
```

Example 20 (unknown):
```unknown
# cells, # genes before filtering: (11990, 3346)
```

Example 21 (python):
```python
# We select a small number of genes here, so our later interpretability analysis will be fast
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=200,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="batch",
)
print("# cells, # genes after filtering:", adata.shape)
```

Example 22 (python):
```python
# We select a small number of genes here, so our later interpretability analysis will be fast
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=200,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="batch",
)
print("# cells, # genes after filtering:", adata.shape)
```

Example 23 (unknown):
```unknown
# cells, # genes after filtering: (11990, 200)
```

Example 24 (unknown):
```unknown
# cells, # genes after filtering: (11990, 200)
```

Example 25 (python):
```python
scvi.model.SCANVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="batch",
    labels_key="str_labels",
    unlabeled_category="unknown",
)
```

Example 26 (python):
```python
scvi.model.SCANVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="batch",
    labels_key="str_labels",
    unlabeled_category="unknown",
)
```

Example 27 (python):
```python
model = scvi.model.SCANVI(adata)
model
```

Example 28 (python):
```python
model = scvi.model.SCANVI(adata)
model
```

Example 29 (python):
```python
ScanVI Model with the following params: 
unlabeled_category: unknown, n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, 
gene_likelihood: zinb
Training status: Not Trained
Model's adata is minified?: False
```

Example 30 (unknown):
```unknown
model.train(
    max_epochs=100,
    early_stopping=True,
    check_val_every_n_epoch=1,
    train_size=0.8,
    validation_size=0.2,
    # accelerator="gpu",
    # devices=-1,
    # strategy="ddp_notebook_find_unused_parameters_true",
)
```

Example 31 (unknown):
```unknown
model.train(
    max_epochs=100,
    early_stopping=True,
    check_val_every_n_epoch=1,
    train_size=0.8,
    validation_size=0.2,
    # accelerator="gpu",
    # devices=-1,
    # strategy="ddp_notebook_find_unused_parameters_true",
)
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
adata.obsm["X_scANVI"] = model.get_latent_representation()
```

Example 35 (python):
```python
adata.obsm["X_scANVI"] = model.get_latent_representation()
```

Example 36 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adata, use_rep="X_scANVI", n_neighbors=30)
```

Example 37 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adata, use_rep="X_scANVI", n_neighbors=30)
```

Example 38 (python):
```python
sc.tl.umap(adata, min_dist=0.3)
```

Example 39 (python):
```python
sc.tl.umap(adata, min_dist=0.3)
```

Example 40 (python):
```python
sc.pl.umap(adata, color=["str_labels", "batch"], ncols=2, wspace=0.4)
```

Example 41 (python):
```python
sc.pl.umap(adata, color=["str_labels", "batch"], ncols=2, wspace=0.4)
```

Example 42 (unknown):
```unknown
predictions, attributions = model.predict(ig_interpretability=True)
```

Example 43 (unknown):
```unknown
predictions, attributions = model.predict(ig_interpretability=True)
```

Example 44 (unknown):
```unknown
n_plot = 15
attributions.head(n_plot)
```

Example 45 (unknown):
```unknown
n_plot = 15
attributions.head(n_plot)
```

Example 46 (python):
```python
df = attributions.head(n_plot)
ci = 1.96 * df["attribution_std"] / np.sqrt(df["cells"])
fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(5, 2), dpi=200)
sns.barplot(ax=ax, data=df, x="gene", y="attribution_mean", hue="gene", dodge=False)
ax.set_yticks([])
plt.tick_params(axis="x", which="major", labelsize=8, labelrotation=90)
ax.errorbar(
    df["gene"].values,
    df["attribution_mean"].values,
    yerr=ci,
    ecolor="black",
    fmt="none",
)
if ax.get_legend() is not None:
    ax.get_legend().remove()
```

Example 47 (python):
```python
df = attributions.head(n_plot)
ci = 1.96 * df["attribution_std"] / np.sqrt(df["cells"])
fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(5, 2), dpi=200)
sns.barplot(ax=ax, data=df, x="gene", y="attribution_mean", hue="gene", dodge=False)
ax.set_yticks([])
plt.tick_params(axis="x", which="major", labelsize=8, labelrotation=90)
ax.errorbar(
    df["gene"].values,
    df["attribution_mean"].values,
    yerr=ci,
    ecolor="black",
    fmt="none",
)
if ax.get_legend() is not None:
    ax.get_legend().remove()
```

Example 48 (python):
```python
predictions_class, attributions_class = model.predict(
    indices=np.where(adata.obs.str_labels == "Dendritic Cells")[0].tolist(),
    ig_interpretability=True,
)
```

Example 49 (python):
```python
predictions_class, attributions_class = model.predict(
    indices=np.where(adata.obs.str_labels == "Dendritic Cells")[0].tolist(),
    ig_interpretability=True,
)
```

Example 50 (unknown):
```unknown
attributions_class.head(n_plot)
```

Example 51 (unknown):
```unknown
attributions_class.head(n_plot)
```

Example 52 (python):
```python
df_class = attributions_class.head(n_plot)
ci = 1.96 * df_class["attribution_std"] / np.sqrt(df_class["cells"])
fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(5, 2), dpi=200)
sns.barplot(ax=ax, data=df_class, x="gene", y="attribution_mean", hue="gene", dodge=False)
ax.set_yticks([])
plt.tick_params(axis="x", which="major", labelsize=8, labelrotation=90)
ax.errorbar(
    df_class["gene"].values,
    df_class["attribution_mean"].values,
    yerr=ci,
    ecolor="black",
    fmt="none",
)
if ax.get_legend() is not None:
    ax.get_legend().remove()
```

Example 53 (python):
```python
df_class = attributions_class.head(n_plot)
ci = 1.96 * df_class["attribution_std"] / np.sqrt(df_class["cells"])
fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(5, 2), dpi=200)
sns.barplot(ax=ax, data=df_class, x="gene", y="attribution_mean", hue="gene", dodge=False)
ax.set_yticks([])
plt.tick_params(axis="x", which="major", labelsize=8, labelrotation=90)
ax.errorbar(
    df_class["gene"].values,
    df_class["attribution_mean"].values,
    yerr=ci,
    ecolor="black",
    fmt="none",
)
if ax.get_legend() is not None:
    ax.get_legend().remove()
```

Example 54 (python):
```python
classes = adata.obs.str_labels.cat.categories
features = adata.var_names
attributions_class_pos_agg = pd.DataFrame()
n_cols = 3
top_n = 5
nrows = round(classes.size / n_cols)
fig, ax = plt.subplots(nrows, n_cols, sharex=False, figsize=(20, 20))
for idx, ct in enumerate(classes):
    _, attributions_class = model.predict(
        indices=np.where(adata.obs.str_labels == ct)[0].tolist(),
        ig_interpretability=True,
    )
    positive = attributions_class.head(top_n)
    positive["contribution"] = "positive"
    negative = attributions_class.tail(top_n)
    negative["contribution"] = "negative"
    avg = pd.concat([positive, negative])
    title = f"IG importance for: {ct}"

    # also keep the positive contributions
    attributions_class_pos = attributions_class[attributions_class.attribution_mean > 0]
    attributions_class_pos["class"] = ct
    attributions_class_pos_agg = pd.concat([attributions_class_pos_agg, attributions_class_pos])

    sns.barplot(
        x="attribution_mean",
        y="gene",
        hue="contribution",
        palette=["blue", "red"],
        data=avg,
        ax=ax[idx // n_cols, idx % n_cols],
    )

    ax[idx // n_cols, idx % n_cols].set_title(title)
    ax[idx // n_cols, idx % n_cols].legend(title="IG Contribution", loc="lower right")

_ = [fig.delaxes(ax_) for ax_ in ax.flatten() if not ax_.has_data()]

fig.tight_layout()
```

Example 55 (python):
```python
classes = adata.obs.str_labels.cat.categories
features = adata.var_names
attributions_class_pos_agg = pd.DataFrame()
n_cols = 3
top_n = 5
nrows = round(classes.size / n_cols)
fig, ax = plt.subplots(nrows, n_cols, sharex=False, figsize=(20, 20))
for idx, ct in enumerate(classes):
    _, attributions_class = model.predict(
        indices=np.where(adata.obs.str_labels == ct)[0].tolist(),
        ig_interpretability=True,
    )
    positive = attributions_class.head(top_n)
    positive["contribution"] = "positive"
    negative = attributions_class.tail(top_n)
    negative["contribution"] = "negative"
    avg = pd.concat([positive, negative])
    title = f"IG importance for: {ct}"

    # also keep the positive contributions
    attributions_class_pos = attributions_class[attributions_class.attribution_mean > 0]
    attributions_class_pos["class"] = ct
    attributions_class_pos_agg = pd.concat([attributions_class_pos_agg, attributions_class_pos])

    sns.barplot(
        x="attribution_mean",
        y="gene",
        hue="contribution",
        palette=["blue", "red"],
        data=avg,
        ax=ax[idx // n_cols, idx % n_cols],
    )

    ax[idx // n_cols, idx % n_cols].set_title(title)
    ax[idx // n_cols, idx % n_cols].legend(title="IG Contribution", loc="lower right")

_ = [fig.delaxes(ax_) for ax_ in ax.flatten() if not ax_.has_data()]

fig.tight_layout()
```

Example 56 (python):
```python
top_n = 20
# Pivot the data so that each group becomes a column for stacking
pivot_df = attributions_class_pos_agg.pivot_table(
    index="gene", columns="class", values="attribution_mean", aggfunc="sum"
)

# Sort by the total sum of each feature (sum across all groups)
pivot_df["total"] = pivot_df.sum(axis=1)  # Calculate the total sum for each feature
pivot_df = pivot_df.sort_values(by="total", ascending=False)  # Sort by the total value
pivot_df = pivot_df.head(top_n)  # Select the top 10 features

# Plotting the horizontal stacked bar plot
ax = pivot_df.drop("total", axis=1).plot(
    kind="barh", stacked=True, figsize=(10, 6), colormap="tab20"
)

# Add labels and title
ax.set_xlabel("IG Contribution Value")
ax.set_ylabel("Gene")
ax.set_title("Top 10 Stacked IG Contributions by Cell Type per Gene")

# Display the plot
plt.tight_layout()
plt.show()
```

Example 57 (python):
```python
top_n = 20
# Pivot the data so that each group becomes a column for stacking
pivot_df = attributions_class_pos_agg.pivot_table(
    index="gene", columns="class", values="attribution_mean", aggfunc="sum"
)

# Sort by the total sum of each feature (sum across all groups)
pivot_df["total"] = pivot_df.sum(axis=1)  # Calculate the total sum for each feature
pivot_df = pivot_df.sort_values(by="total", ascending=False)  # Sort by the total value
pivot_df = pivot_df.head(top_n)  # Select the top 10 features

# Plotting the horizontal stacked bar plot
ax = pivot_df.drop("total", axis=1).plot(
    kind="barh", stacked=True, figsize=(10, 6), colormap="tab20"
)

# Add labels and title
ax.set_xlabel("IG Contribution Value")
ax.set_ylabel("Gene")
ax.set_title("Top 10 Stacked IG Contributions by Cell Type per Gene")

# Display the plot
plt.tight_layout()
plt.show()
```

Example 58 (python):
```python
import torch.nn as nn
from scvi.utils import FastSHAP, Surrogate
from scvi.utils.fastshap import KLDivLoss, MaskLayer1d
```

Example 59 (python):
```python
import torch.nn as nn
from scvi.utils import FastSHAP, Surrogate
from scvi.utils.fastshap import KLDivLoss, MaskLayer1d
```

Example 60 (unknown):
```unknown
num_features = len(features)
num_classes = len(classes)
surr = nn.Sequential(
    MaskLayer1d(value=0, append=True),
    nn.Linear(2 * num_features, 128),
    nn.ELU(inplace=True),
    nn.Linear(128, 128),
    nn.ELU(inplace=True),
    nn.Linear(128, num_classes),
).to(model.device)
```

Example 61 (unknown):
```unknown
num_features = len(features)
num_classes = len(classes)
surr = nn.Sequential(
    MaskLayer1d(value=0, append=True),
    nn.Linear(2 * num_features, 128),
    nn.ELU(inplace=True),
    nn.Linear(128, 128),
    nn.ELU(inplace=True),
    nn.Linear(128, num_classes),
).to(model.device)
```

Example 62 (python):
```python
# Set up surrogate object
surrogate = Surrogate(surr, num_features)
# Train Surrogate
surrogate.train_original_model(
    train_data=adata.X.toarray()[model.train_indices],
    val_data=adata.X.toarray()[model.validation_indices],
    original_model=model.shap_adata_predict,
    batch_size=64,
    max_epochs=10,
    loss_fn=KLDivLoss(),
    validation_samples=10,
    validation_batch_size=10000,
    verbose=True,
)
```

Example 63 (python):
```python
# Set up surrogate object
surrogate = Surrogate(surr, num_features)
# Train Surrogate
surrogate.train_original_model(
    train_data=adata.X.toarray()[model.train_indices],
    val_data=adata.X.toarray()[model.validation_indices],
    original_model=model.shap_adata_predict,
    batch_size=64,
    max_epochs=10,
    loss_fn=KLDivLoss(),
    validation_samples=10,
    validation_batch_size=10000,
    verbose=True,
)
```

Example 64 (unknown):
```unknown
# Train FastSHAP
# Create explainer model
explainer = nn.Sequential(
    nn.Linear(num_features, 128),
    nn.ReLU(inplace=True),
    nn.Linear(128, 128),
    nn.ReLU(inplace=True),
    nn.Linear(128, num_classes * num_features),
).to(model.device)
```

Example 65 (unknown):
```unknown
# Train FastSHAP
# Create explainer model
explainer = nn.Sequential(
    nn.Linear(num_features, 128),
    nn.ReLU(inplace=True),
    nn.Linear(128, 128),
    nn.ReLU(inplace=True),
    nn.Linear(128, num_classes * num_features),
).to(model.device)
```

Example 66 (python):
```python
# Set up FastSHAP object
fastshap = FastSHAP(explainer, surrogate, normalization="additive", link=nn.Softmax(dim=-1))
# Train
fastshap.train(
    train_data=adata.X.toarray()[model.train_indices],
    val_data=adata.X.toarray()[model.validation_indices],
    batch_size=32,
    num_samples=32,
    max_epochs=100,
    validation_samples=128,
    verbose=True,
)
```

Example 67 (python):
```python
# Set up FastSHAP object
fastshap = FastSHAP(explainer, surrogate, normalization="additive", link=nn.Softmax(dim=-1))
# Train
fastshap.train(
    train_data=adata.X.toarray()[model.train_indices],
    val_data=adata.X.toarray()[model.validation_indices],
    batch_size=32,
    num_samples=32,
    max_epochs=100,
    validation_samples=128,
    verbose=True,
)
```

Example 68 (unknown):
```unknown
----- Epoch = 1 -----
Val loss = 5.208660

New best epoch, loss = 5.208660

----- Epoch = 2 -----
Val loss = 1.557097

New best epoch, loss = 1.557097

----- Epoch = 3 -----
Val loss = 0.361534

New best epoch, loss = 0.361534

----- Epoch = 4 -----
Val loss = 0.076193

New best epoch, loss = 0.076193

----- Epoch = 5 -----
Val loss = 0.025957

New best epoch, loss = 0.025957

----- Epoch = 6 -----
Val loss = 0.017574

New best epoch, loss = 0.017574

----- Epoch = 7 -----
Val loss = 0.015273

New best epoch, loss = 0.015273

----- Epoch = 8 -----
Val loss = 0.014053

New best epoch, loss = 0.014053

----- Epoch = 9 -----
Val loss = 0.013188

New best epoch, loss = 0.013188

----- Epoch = 10 -----
Val loss = 0.012649

New best epoch, loss = 0.012649

----- Epoch = 11 -----
Val loss = 0.012275

New best epoch, loss = 0.012275

----- Epoch = 12 -----
Val loss = 0.012005

New best epoch, loss = 0.012005

----- Epoch = 13 -----
Val loss = 0.011791

New best epoch, loss = 0.011791

----- Epoch = 14 -----
Val loss = 0.011636

New best epoch, loss = 0.011636

----- Epoch = 15 -----
Val loss = 0.011542

New best epoch, loss = 0.011542

----- Epoch = 16 -----
Val loss = 0.011452

New best epoch, loss = 0.011452

----- Epoch = 17 -----
Val loss = 0.011388

New best epoch, loss = 0.011388

----- Epoch = 18 -----
Val loss = 0.011344

New best epoch, loss = 0.011344

----- Epoch = 19 -----
Val loss = 0.011303

New best epoch, loss = 0.011303

----- Epoch = 20 -----
Val loss = 0.011292

New best epoch, loss = 0.011292

----- Epoch = 21 -----
Val loss = 0.011278

New best epoch, loss = 0.011278

----- Epoch = 22 -----
Val loss = 0.011252

New best epoch, loss = 0.011252

----- Epoch = 23 -----
Val loss = 0.011260

----- Epoch = 24 -----
Val loss = 0.011253

----- Epoch = 25 -----
Val loss = 0.011250

New best epoch, loss = 0.011250

----- Epoch = 26 -----
Val loss = 0.011243

New best epoch, loss = 0.011243

----- Epoch = 27 -----
Val loss = 0.011241

New best epoch, loss = 0.011241

----- Epoch = 28 -----
Val loss = 0.011233

New best epoch, loss = 0.011233

----- Epoch = 29 -----
Val loss = 0.011236

----- Epoch = 30 -----
Val loss = 0.011229

New best epoch, loss = 0.011229

----- Epoch = 31 -----
Val loss = 0.011229

New best epoch, loss = 0.011229

----- Epoch = 32 -----
Val loss = 0.011239

----- Epoch = 33 -----
Val loss = 0.011232

----- Epoch = 34 -----
Val loss = 0.011167

New best epoch, loss = 0.011167

----- Epoch = 35 -----
Val loss = 0.011160

New best epoch, loss = 0.011160

----- Epoch = 36 -----
Val loss = 0.011163

----- Epoch = 37 -----
Val loss = 0.011170

----- Epoch = 38 -----
Val loss = 0.011168

----- Epoch = 39 -----
Val loss = 0.011133

New best epoch, loss = 0.011133

----- Epoch = 40 -----
Val loss = 0.011129

New best epoch, loss = 0.011129

----- Epoch = 41 -----
Val loss = 0.011131

----- Epoch = 42 -----
Val loss = 0.011133

----- Epoch = 43 -----
Val loss = 0.011128

New best epoch, loss = 0.011128

----- Epoch = 44 -----
Val loss = 0.011136

----- Epoch = 45 -----
Val loss = 0.011136

----- Epoch = 46 -----
Val loss = 0.011137

----- Epoch = 47 -----
Val loss = 0.011119

New best epoch, loss = 0.011119

----- Epoch = 48 -----
Val loss = 0.011114

New best epoch, loss = 0.011114

----- Epoch = 49 -----
Val loss = 0.011113

New best epoch, loss = 0.011113

----- Epoch = 50 -----
Val loss = 0.011115

----- Epoch = 51 -----
Val loss = 0.011115

----- Epoch = 52 -----
Val loss = 0.011108

New best epoch, loss = 0.011108

----- Epoch = 53 -----
Val loss = 0.011101

New best epoch, loss = 0.011101

----- Epoch = 54 -----
Val loss = 0.011103

----- Epoch = 55 -----
Val loss = 0.011102

----- Epoch = 56 -----
Val loss = 0.011101

New best epoch, loss = 0.011101

----- Epoch = 57 -----
Val loss = 0.011100

New best epoch, loss = 0.011100

----- Epoch = 58 -----
Val loss = 0.011099

New best epoch, loss = 0.011099

----- Epoch = 59 -----
Val loss = 0.011098

New best epoch, loss = 0.011098

----- Epoch = 60 -----
Val loss = 0.011100

----- Epoch = 61 -----
Val loss = 0.011100

----- Epoch = 62 -----
Val loss = 0.011100

----- Epoch = 63 -----
Val loss = 0.011099

----- Epoch = 64 -----
Val loss = 0.011100

Stopping early at epoch = 63
```

Example 69 (unknown):
```unknown
----- Epoch = 1 -----
Val loss = 5.208660

New best epoch, loss = 5.208660

----- Epoch = 2 -----
Val loss = 1.557097

New best epoch, loss = 1.557097

----- Epoch = 3 -----
Val loss = 0.361534

New best epoch, loss = 0.361534

----- Epoch = 4 -----
Val loss = 0.076193

New best epoch, loss = 0.076193

----- Epoch = 5 -----
Val loss = 0.025957

New best epoch, loss = 0.025957

----- Epoch = 6 -----
Val loss = 0.017574

New best epoch, loss = 0.017574

----- Epoch = 7 -----
Val loss = 0.015273

New best epoch, loss = 0.015273

----- Epoch = 8 -----
Val loss = 0.014053

New best epoch, loss = 0.014053

----- Epoch = 9 -----
Val loss = 0.013188

New best epoch, loss = 0.013188

----- Epoch = 10 -----
Val loss = 0.012649

New best epoch, loss = 0.012649

----- Epoch = 11 -----
Val loss = 0.012275

New best epoch, loss = 0.012275

----- Epoch = 12 -----
Val loss = 0.012005

New best epoch, loss = 0.012005

----- Epoch = 13 -----
Val loss = 0.011791

New best epoch, loss = 0.011791

----- Epoch = 14 -----
Val loss = 0.011636

New best epoch, loss = 0.011636

----- Epoch = 15 -----
Val loss = 0.011542

New best epoch, loss = 0.011542

----- Epoch = 16 -----
Val loss = 0.011452

New best epoch, loss = 0.011452

----- Epoch = 17 -----
Val loss = 0.011388

New best epoch, loss = 0.011388

----- Epoch = 18 -----
Val loss = 0.011344

New best epoch, loss = 0.011344

----- Epoch = 19 -----
Val loss = 0.011303

New best epoch, loss = 0.011303

----- Epoch = 20 -----
Val loss = 0.011292

New best epoch, loss = 0.011292

----- Epoch = 21 -----
Val loss = 0.011278

New best epoch, loss = 0.011278

----- Epoch = 22 -----
Val loss = 0.011252

New best epoch, loss = 0.011252

----- Epoch = 23 -----
Val loss = 0.011260

----- Epoch = 24 -----
Val loss = 0.011253

----- Epoch = 25 -----
Val loss = 0.011250

New best epoch, loss = 0.011250

----- Epoch = 26 -----
Val loss = 0.011243

New best epoch, loss = 0.011243

----- Epoch = 27 -----
Val loss = 0.011241

New best epoch, loss = 0.011241

----- Epoch = 28 -----
Val loss = 0.011233

New best epoch, loss = 0.011233

----- Epoch = 29 -----
Val loss = 0.011236

----- Epoch = 30 -----
Val loss = 0.011229

New best epoch, loss = 0.011229

----- Epoch = 31 -----
Val loss = 0.011229

New best epoch, loss = 0.011229

----- Epoch = 32 -----
Val loss = 0.011239

----- Epoch = 33 -----
Val loss = 0.011232

----- Epoch = 34 -----
Val loss = 0.011167

New best epoch, loss = 0.011167

----- Epoch = 35 -----
Val loss = 0.011160

New best epoch, loss = 0.011160

----- Epoch = 36 -----
Val loss = 0.011163

----- Epoch = 37 -----
Val loss = 0.011170

----- Epoch = 38 -----
Val loss = 0.011168

----- Epoch = 39 -----
Val loss = 0.011133

New best epoch, loss = 0.011133

----- Epoch = 40 -----
Val loss = 0.011129

New best epoch, loss = 0.011129

----- Epoch = 41 -----
Val loss = 0.011131

----- Epoch = 42 -----
Val loss = 0.011133

----- Epoch = 43 -----
Val loss = 0.011128

New best epoch, loss = 0.011128

----- Epoch = 44 -----
Val loss = 0.011136

----- Epoch = 45 -----
Val loss = 0.011136

----- Epoch = 46 -----
Val loss = 0.011137

----- Epoch = 47 -----
Val loss = 0.011119

New best epoch, loss = 0.011119

----- Epoch = 48 -----
Val loss = 0.011114

New best epoch, loss = 0.011114

----- Epoch = 49 -----
Val loss = 0.011113

New best epoch, loss = 0.011113

----- Epoch = 50 -----
Val loss = 0.011115

----- Epoch = 51 -----
Val loss = 0.011115

----- Epoch = 52 -----
Val loss = 0.011108

New best epoch, loss = 0.011108

----- Epoch = 53 -----
Val loss = 0.011101

New best epoch, loss = 0.011101

----- Epoch = 54 -----
Val loss = 0.011103

----- Epoch = 55 -----
Val loss = 0.011102

----- Epoch = 56 -----
Val loss = 0.011101

New best epoch, loss = 0.011101

----- Epoch = 57 -----
Val loss = 0.011100

New best epoch, loss = 0.011100

----- Epoch = 58 -----
Val loss = 0.011099

New best epoch, loss = 0.011099

----- Epoch = 59 -----
Val loss = 0.011098

New best epoch, loss = 0.011098

----- Epoch = 60 -----
Val loss = 0.011100

----- Epoch = 61 -----
Val loss = 0.011100

----- Epoch = 62 -----
Val loss = 0.011100

----- Epoch = 63 -----
Val loss = 0.011099

----- Epoch = 64 -----
Val loss = 0.011100

Stopping early at epoch = 63
```

Example 70 (python):
```python
classes = adata.obs.str_labels.cat.categories
features = adata.var_names
attributions_class_pos_agg = pd.DataFrame()
n_cols = 3
top_n = 5
nrows = round(classes.size / n_cols)
fig, ax = plt.subplots(nrows, n_cols, sharex=False, figsize=(20, 20))
for idx, ct in enumerate(classes):
    sum_shap_per_class = [0] * num_features
    for ind in np.where(adata.obs.str_labels == ct)[0].tolist():
        sum_shap_per_class += fastshap.shap_values(np.array([adata.X[ind].toarray()]))[0][:, 0]
    attributions_class = pd.DataFrame(
        {"gene": features, "mean_shap": sum_shap_per_class / num_features, "class": ct}
    ).sort_values("mean_shap", ascending=False)

    positive = attributions_class.head(top_n)
    positive["contribution"] = "positive"
    negative = attributions_class.tail(top_n)
    negative["contribution"] = "negative"
    avg = pd.concat([positive, negative])
    title = f"IG importance for: {ct}"

    # also keep the positive contributions
    attributions_class_pos = attributions_class[attributions_class.mean_shap > 0]
    attributions_class_pos["class"] = ct
    attributions_class_pos_agg = pd.concat([attributions_class_pos_agg, attributions_class_pos])

    sns.barplot(
        x="mean_shap",
        y="gene",
        hue="contribution",
        palette=["blue", "red"],
        data=avg,
        ax=ax[idx // n_cols, idx % n_cols],
    )

    ax[idx // n_cols, idx % n_cols].set_title(title)
    ax[idx // n_cols, idx % n_cols].legend(title="SHAP Contribution", loc="lower right")

_ = [fig.delaxes(ax_) for ax_ in ax.flatten() if not ax_.has_data()]

fig.tight_layout()
```

Example 71 (python):
```python
classes = adata.obs.str_labels.cat.categories
features = adata.var_names
attributions_class_pos_agg = pd.DataFrame()
n_cols = 3
top_n = 5
nrows = round(classes.size / n_cols)
fig, ax = plt.subplots(nrows, n_cols, sharex=False, figsize=(20, 20))
for idx, ct in enumerate(classes):
    sum_shap_per_class = [0] * num_features
    for ind in np.where(adata.obs.str_labels == ct)[0].tolist():
        sum_shap_per_class += fastshap.shap_values(np.array([adata.X[ind].toarray()]))[0][:, 0]
    attributions_class = pd.DataFrame(
        {"gene": features, "mean_shap": sum_shap_per_class / num_features, "class": ct}
    ).sort_values("mean_shap", ascending=False)

    positive = attributions_class.head(top_n)
    positive["contribution"] = "positive"
    negative = attributions_class.tail(top_n)
    negative["contribution"] = "negative"
    avg = pd.concat([positive, negative])
    title = f"IG importance for: {ct}"

    # also keep the positive contributions
    attributions_class_pos = attributions_class[attributions_class.mean_shap > 0]
    attributions_class_pos["class"] = ct
    attributions_class_pos_agg = pd.concat([attributions_class_pos_agg, attributions_class_pos])

    sns.barplot(
        x="mean_shap",
        y="gene",
        hue="contribution",
        palette=["blue", "red"],
        data=avg,
        ax=ax[idx // n_cols, idx % n_cols],
    )

    ax[idx // n_cols, idx % n_cols].set_title(title)
    ax[idx // n_cols, idx % n_cols].legend(title="SHAP Contribution", loc="lower right")

_ = [fig.delaxes(ax_) for ax_ in ax.flatten() if not ax_.has_data()]

fig.tight_layout()
```

Example 72 (python):
```python
top_n = 20
# Pivot the data so that each group becomes a column for stacking
pivot_df = attributions_class_pos_agg.pivot_table(
    index="gene", columns="class", values="mean_shap", aggfunc="sum"
)

# Sort by the total sum of each feature (sum across all groups)
pivot_df["total"] = pivot_df.sum(axis=1)  # Calculate the total sum for each feature
pivot_df = pivot_df.sort_values(by="total", ascending=False)  # Sort by the total value
pivot_df = pivot_df.head(top_n)  # Select the top 10 features

# Plotting the horizontal stacked bar plot
ax = pivot_df.drop("total", axis=1).plot(
    kind="barh", stacked=True, figsize=(10, 6), colormap="tab20"
)

# Add labels and title
ax.set_xlabel("SHAP Contribution Value")
ax.set_ylabel("Gene")
ax.set_title("Top 10 Stacked SHAP Contributions by Cell Type per Gene")

# Display the plot
plt.tight_layout()
plt.show()
```

Example 73 (python):
```python
top_n = 20
# Pivot the data so that each group becomes a column for stacking
pivot_df = attributions_class_pos_agg.pivot_table(
    index="gene", columns="class", values="mean_shap", aggfunc="sum"
)

# Sort by the total sum of each feature (sum across all groups)
pivot_df["total"] = pivot_df.sum(axis=1)  # Calculate the total sum for each feature
pivot_df = pivot_df.sort_values(by="total", ascending=False)  # Sort by the total value
pivot_df = pivot_df.head(top_n)  # Select the top 10 features

# Plotting the horizontal stacked bar plot
ax = pivot_df.drop("total", axis=1).plot(
    kind="barh", stacked=True, figsize=(10, 6), colormap="tab20"
)

# Add labels and title
ax.set_xlabel("SHAP Contribution Value")
ax.set_ylabel("Gene")
ax.set_title("Top 10 Stacked SHAP Contributions by Cell Type per Gene")

# Display the plot
plt.tight_layout()
plt.show()
```

---
