# Scvitools-Complete - Tutorials

**Pages:** 59

---

## Using scvi-hub to download pretrained scvi-tools models — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/hub/scvi_hub_intro_and_download.html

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
- Download models#
- Large training data#
- Versioning#
- Next steps#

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

Example 3 (python):
```python
import tempfile

import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(4, 4), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor" : "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
import scvi.hub
```

Example 8 (unknown):
```unknown
huggingface_hub
```

Example 9 (unknown):
```unknown
scvi.model.SCVI
```

Example 10 (unknown):
```unknown
setup_anndata
```

Example 11 (unknown):
```unknown
scvi.model.SCVI
```

Example 12 (unknown):
```unknown
training_data_url
```

Example 13 (unknown):
```unknown
scvi.hub.HubModel
```

Example 14 (unknown):
```unknown
HubModel.model
```

Example 15 (python):
```python
HubModel.adata
```

Example 16 (unknown):
```unknown
training_data_url
```

Example 17 (unknown):
```unknown
scvi.hub.HubModelCardHelper
```

Example 18 (python):
```python
scvi.hub.HubMetadata
```

Example 19 (unknown):
```unknown
HubModelCardHelper
```

Example 20 (python):
```python
from scvi.hub import HubModel
```

Example 21 (unknown):
```unknown
hmo = HubModel.pull_from_huggingface_hub(
    repo_name="scvi-tools/test-scvi",
    cache_dir=save_dir.name,
    revision="main",
)
```

Example 22 (unknown):
```unknown
hmo.local_dir
```

Example 23 (unknown):
```unknown
hmo = HubModel.pull_from_huggingface_hub(repo_name="scvi-tools/demo-model", cache_dir="/path/to/cache/dir")
```

Example 24 (unknown):
```unknown
INFO     Loading model...
INFO     File                                                                                                      
         /tmp/tmpdeoa2o0b/models--scvi-tools--test-scvi/snapshots/b3ccecbd96f46b722cb6abae5c1d38d6198fd8c8/model.pt
         already downloaded
```

Example 25 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: False
```

Example 26 (python):
```python
INFO     Reading adata...
```

Example 27 (unknown):
```unknown
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels', '_scvi_batch', '_scvi_labels'
    uns: '_scvi_manager_uuid', '_scvi_uuid', 'protein_names'
    obsm: 'accessibility', 'protein_expression'
```

Example 28 (unknown):
```unknown
HubModel.load_model
```

Example 29 (unknown):
```unknown
hmo.load_model()
```

Example 30 (python):
```python
hmo.read_adata()
```

Example 31 (python):
```python
hmo.large_training_adata
```

Example 32 (python):
```python
hmo.read_large_training_adata()
```

Example 33 (unknown):
```unknown
hmo.load_model()
```

Example 34 (python):
```python
hmo.read_adata()
```

Example 35 (python):
```python
hmo.large_training_adata
```

Example 36 (python):
```python
hmo.read_large_training_adata()
```

Example 37 (unknown):
```unknown
hmo.load_model()
```

Example 38 (python):
```python
hmo.read_adata()
```

Example 39 (python):
```python
hmo.large_training_adata
```

Example 40 (python):
```python
hmo.read_large_training_adata()
```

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

Example 6 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 7 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
```

Example 8 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()
scvi.settings.logging_dir = save_dir.name

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 9 (python):
```python
adata = scvi.data.heart_cell_atlas_subsampled(save_path=save_dir.name)
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.filter_genes(adata, min_counts=3)
adata
```

Example 10 (unknown):
```unknown
INFO     Downloading file at /tmp/tmpm39z7l16/hca_subsampled_20k.h5ad
```

Example 11 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 26469
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts'
    uns: 'cell_type_colors'
    layers: 'counts'
```

Example 12 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 13 (python):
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

Example 14 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'cell_type_colors', 'log1p', 'hvg'
    layers: 'counts'
```

Example 15 (unknown):
```unknown
setup_anndata
```

Example 16 (python):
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

Example 17 (unknown):
```unknown
ray.tune.Tuner
```

Example 18 (unknown):
```unknown
search_space = {
    "model_params": {"n_hidden": tune.choice([64, 128, 256]), "n_layers": tune.choice([1, 2, 3])},
    "train_params": {"max_epochs": 100, "plan_kwargs": {"lr": tune.loguniform(1e-4, 1e-2)}},
}
```

Example 19 (unknown):
```unknown
num_samples
```

Example 20 (unknown):
```unknown
num_samples=2
```

Example 21 (unknown):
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

Example 22 (unknown):
```unknown
TuneAnalysis
```

Example 23 (unknown):
```unknown
ray.init(log_to_driver=False)
```

Example 24 (python):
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

Example 25 (python):
```python
print(results.result_grid)
```

Example 26 (unknown):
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

Example 27 (unknown):
```unknown
scib-metrics
```

Example 28 (unknown):
```unknown
search_space_scib = {
    "model_params": {"n_hidden": tune.choice([64, 128, 256]), "n_layers": tune.choice([1, 2, 3])},
    "train_params": {"max_epochs": 100, "plan_kwargs": {"lr": tune.loguniform(1e-4, 1e-2)}},
}
```

Example 29 (python):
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

Example 30 (python):
```python
model1 = scvi.model.SCVI(adata, n_hidden=128, n_layers=1)
model1.train(max_epochs=100, plan_kwargs={"lr": 0.0005})
adata.obsm["X_scVI1"] = model1.get_latent_representation()
```

Example 31 (python):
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

Example 32 (python):
```python
model2 = scvi.model.SCVI(adata, n_hidden=256, n_layers=3)
model2.train(max_epochs=100, plan_kwargs={"lr": 0.0025})
adata.obsm["X_scVI2"] = model2.get_latent_representation()
```

Example 33 (python):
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

Example 34 (python):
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

Example 35 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 36 (unknown):
```unknown
<plottable.table.Table at 0x76ab564252b0>
```

Example 37 (unknown):
```unknown
scib-metrics
```

---

## MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/custom_dl/Tahoe100_mrVI_lamin.html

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

Example 3 (python):
```python
# import inspect
# print(inspect.getsource(MRVI))
```

Example 4 (python):
```python
# os.system("lamin init --storage ./lamindb_collection")
import lamindb as ln
# ln.setup.init()
```

Example 5 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection
```

Example 6 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 7 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
```

Example 8 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 9 (python):
```python
pd.set_option("display.max_rows", 50)
pd.set_option("display.max_columns", 50)
pd.set_option("display.width", 1000)
```

Example 10 (unknown):
```unknown
# get the hub data
tahoe_hubmodel = scvi.hub.HubModel.pull_from_huggingface_hub(
    repo_name="vevotx/Tahoe-100M-SCVI-v1", cache_dir="."
)
```

Example 11 (python):
```python
tahoe_hubmodel.model.adata.obs.head()
```

Example 12 (unknown):
```unknown
INFO     Loading model...                                                                                          
INFO     File ./models--vevotx--Tahoe-100M-SCVI-v1/snapshots/b5283a73fbbed812a95264ace360da538b20af89/model.pt     
         already downloaded
```

Example 13 (python):
```python
# Load Cell Line Metadata
cell_lines = pd.read_csv(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/cell_line_metadata.h5ad"
)
cell_lines.head()
```

Example 14 (unknown):
```unknown
# Init Lamin instance
ln.track()
```

Example 15 (unknown):
```unknown
→ loaded Transform('GMYJf4FqDHnZ0000'), re-started Run('5FGprgCv...') at 2025-08-20 15:14:06 UTC
• recommendation: to identify the notebook across renames, pass the uid: ln.track("GMYJf4FqDHnZ")
```

Example 16 (python):
```python
# We make a collection of artifactos from files that are stored on disk
artifact1 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_plate1.h5ad",
    key="part_1.h5ad",
).save()
artifact2 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_plate2.h5ad",
    key="part_2.h5ad",
).save()
artifact3 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_plate3.h5ad",
    key="part_3.h5ad",
).save()
artifact4 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_plate4.h5ad",
    key="part_4.h5ad",
).save()
artifact5 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_rand.h5ad",
    key="part_5.h5ad",
).save()
```

Example 17 (unknown):
```unknown
! calling anonymously, will miss private instances
→ returning existing artifact with same hash: Artifact(uid='sBdR09Afz0MqbLu50002', is_latest=True, key='part_1.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=17933581240, hash='fmr6LyB4ySH0Q7vA_zCZMy', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:24:38 UTC); to track this artifact as an input, use: ln.Artifact.get()
→ returning existing artifact with same hash: Artifact(uid='6PuwYTVC0rc8ik9h0002', is_latest=True, key='part_2.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=19205241784, hash='Kd0DjdW_GFI2QXzeaFePJ2', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:24:49 UTC); to track this artifact as an input, use: ln.Artifact.get()
→ returning existing artifact with same hash: Artifact(uid='Y4Ht6CkaiGsXWWTJ0000', is_latest=True, key='part_3.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=15146243320, hash='f3_p_AkcSfh-P2aKlmOkeC', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:25:00 UTC); to track this artifact as an input, use: ln.Artifact.get()
→ returning existing artifact with same hash: Artifact(uid='GBKhWVRoRltw7UZk0001', is_latest=True, key='part_4.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=15207127144, hash='rJLJdKpkSvkvB-ks7A2z3e', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:25:11 UTC); to track this artifact as an input, use: ln.Artifact.get()
→ returning existing artifact with same hash: Artifact(uid='NBFiWx43U3hNm4dR0001', is_latest=True, key='part_5.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=17240836184, hash='7RX84cxLdX92Sb9Cu74ZjF', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:25:20 UTC); to track this artifact as an input, use: ln.Artifact.get()
```

Example 18 (unknown):
```unknown
collection = ln.Collection([artifact1, artifact2, artifact3, artifact4, artifact5], key="gather")
collection.save()
```

Example 19 (unknown):
```unknown
! returning existing collection with same hash: Collection(uid='6IASvDXmFbji3Uzu000Q', is_latest=True, key='gather', hash='5K17S6WOKo9udA6RiGW4Lw', branch_id=1, space_id=1, created_by_id=1, run_id=2, created_at=2025-08-07 13:25:33 UTC); if you intended to query to track this collection as an input, use: ln.Collection.get()
```

Example 20 (unknown):
```unknown
Collection(uid='6IASvDXmFbji3Uzu000Q', is_latest=True, key='gather', hash='5K17S6WOKo9udA6RiGW4Lw', branch_id=1, space_id=1, created_by_id=1, run_id=2, created_at=2025-08-07 13:25:33 UTC)
```

Example 21 (unknown):
```unknown
# We load the collection to see it consists of many h5ad files
artifacts = collection.artifacts.all()
artifacts.df()
```

Example 22 (unknown):
```unknown
datamodule = MappedCollectionDataModule(
    collection,
    batch_key="plate",
    sample_key="sample",
    batch_size=1024,
    shuffle=True,
    join="inner",
    model_name="TorchMRVI",
    collection_val=collection,
)
```

Example 23 (python):
```python
print(datamodule.n_obs, datamodule.n_vars, datamodule.n_batch)
```

Example 24 (unknown):
```unknown
5000000 62710 14
```

Example 25 (unknown):
```unknown
# Init the model
model = MRVI(registry=datamodule.registry, backend="torch")
```

Example 26 (python):
```python
# Training the model (for 5M cells will take 1 day+ with early stopping - better to cancel it)
import time

gc.collect()
start = time.time()
model.train(
    max_epochs=50,
    # early_stopping=True,
    plan_kwargs={"lr": 1e-3, "n_epochs_kl_warmup": 40},
    datamodule=datamodule,
    batch_size=1024,
    # early_stopping_patience=5,
    # check_val_every_n_epoch=1,
    # datasplitter_kwargs={
    #    "external_indexing": [np.array(train_ind), np.array(valid_ind)]
    # }
)
end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
```

Example 27 (unknown):
```unknown
Elapsed time: 75375.09 seconds
```

Example 28 (unknown):
```unknown
model.history.keys()
```

Example 29 (unknown):
```unknown
dict_keys(['kl_weight', 'train_loss_step', 'validation_loss', 'elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation', 'kl_global_validation', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train'])
```

Example 30 (python):
```python
plt.plot(model.history["elbo_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation ELBO")
plt.show()
```

Example 31 (python):
```python
plt.plot(model.history["reconstruction_loss_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation reconstruction_loss")
plt.show()
```

Example 32 (python):
```python
plt.plot(model.history["kl_local_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation KL")
plt.show()
```

Example 33 (python):
```python
plt.plot(model.history["elbo_train"])
plt.xlabel("Epoch")
plt.ylabel("Training ELBO")
plt.show()
```

Example 34 (python):
```python
plt.plot(model.history["kl_local_train"])
plt.xlabel("Epoch")
plt.ylabel("Training KL")
plt.show()
```

Example 35 (unknown):
```unknown
# Save the model
model.save(
    "mrvi_torch_tahoe100_lamin_model", save_anndata=False, overwrite=True, datamodule=datamodule
)
```

Example 36 (python):
```python
# Load the model
# model = MRVI.load("mrvi_torch_tahoe100_lamin_model", adata=False)
```

Example 37 (python):
```python
# We extract the adata of the model, to be able to use it for plot umaps
# To save time we could also select a sub set of it
adata = collection.load(join="inner")
adata
```

Example 38 (unknown):
```unknown
AnnData object with n_obs × n_vars = 5000000 × 62710
    obs: 'drug', 'sample', 'BARCODE_SUB_LIB_ID', 'cell_line_id', 'moa-fine', 'canonical_smiles', 'pubchem_cid', 'plate', 'mean_gene_count', 'mean_tscp_count', 'mean_mread_count', 'mean_pcnt_mito', 'drugname_drugconc', 'targets', 'moa-broad', 'human-approved', 'clinical-trials', 'gpt-notes-approval', 'artifact_uid'
```

Example 39 (python):
```python
adata.obs.plate.value_counts()
```

Example 40 (unknown):
```unknown
plate
plate4     1141125
plate2     1084672
plate3     1056448
plate1     1028224
plate5      125045
plate10     112896
plate12     112896
plate11      84672
plate9       56450
plate7       56450
plate14      56448
plate6       28225
plate8       28225
plate13      28224
Name: count, dtype: int64
```

Example 41 (python):
```python
# merge metadata (will add memory)
# adata.obs = adata.obs.merge(tahoe_hubmodel.model.adata.obs[["Cell_Name_Vevo",
# "dataset","phase","observed_lib_size","S_score","G2M_score","sublibrary"]],
# how='left', left_on='BARCODE_SUB_LIB_ID', right_index=True)
```

Example 42 (unknown):
```unknown
AnnData object with n_obs × n_vars = 5000000 × 62710
    obs: 'drug', 'sample', 'BARCODE_SUB_LIB_ID', 'cell_line_id', 'moa-fine', 'canonical_smiles', 'pubchem_cid', 'plate', 'mean_gene_count', 'mean_tscp_count', 'mean_mread_count', 'mean_pcnt_mito', 'drugname_drugconc', 'targets', 'moa-broad', 'human-approved', 'clinical-trials', 'gpt-notes-approval', 'artifact_uid'
```

Example 43 (python):
```python
# In order to save memory for the sake of this tutorial we drop the
# count matrix from this adata (like done during minification)
from scipy.sparse import csr_matrix

del adata.raw
adata.X = csr_matrix(adata.X.shape)
```

Example 44 (unknown):
```unknown
# The way to extract the internal model analysis is by the inference_dataloader
# Datamodule will always require to pass it into all downstream functions.
inference_dataloader = datamodule.inference_dataloader(
    batch_size=1024, parallel_cpu_count=5, shuffle=False
)
```

Example 45 (unknown):
```unknown
gc.collect()
```

Example 46 (unknown):
```unknown
latent_representation = model.get_latent_representation(
    give_z=False, dataloader=inference_dataloader
)
```

Example 47 (python):
```python
latent_representation.shape
```

Example 48 (unknown):
```unknown
(5000000, 10)
```

Example 49 (python):
```python
# adata.layers["counts"] = adata.X.copy()  # preserve counts
# sc.pp.normalize_total(adata, target_sum=1e4)
# sc.pp.log1p(adata)
# adata.raw = adata  # freeze the state in `.raw`
```

Example 50 (python):
```python
# run PCA then generate UMAP plots
# sc.tl.pca(adata)
# sc.pp.neighbors(adata)
# sc.tl.umap(adata, min_dist=0.1)
```

Example 51 (python):
```python
# sc.pl.umap(
#    adata,
#    color=["plate", "cell_line_id"],
#    ncols=2,
#    frameon=False,
# )
```

Example 52 (python):
```python
adata.obsm["X_mrVI_Torch_Lamin"] = latent_representation
```

Example 53 (python):
```python
# Subsample the adata to save time and memory
adata_subsampled = adata[
    list(np.random.choice(np.arange(adata.n_obs), size=100000, replace=False)), :
].copy()
```

Example 54 (python):
```python
adata_subsampled.obsm["X_mrVI_Torch_Lamin"].shape
```

Example 55 (unknown):
```unknown
(100000, 10)
```

Example 56 (python):
```python
sc.pp.neighbors(adata_subsampled, use_rep="X_mrVI_Torch_Lamin")
sc.tl.umap(adata_subsampled, min_dist=0.3)
```

Example 57 (python):
```python
sc.pl.umap(
    adata_subsampled,
    color=["plate", "cell_line_id"],
    frameon=False,
    ncols=2,
)
```

Example 58 (python):
```python
# sc.pl.umap(
#    adata,
#    color=["moa-broad","phase"],
#    frameon=False,
#    ncols=2,
# )
```

Example 59 (python):
```python
# sc.pl.umap(
#    adata,
#    color=["observed_lib_size","S_score","G2M_score"],
#    frameon=False,
#    ncols=3,
# )
```

Example 60 (python):
```python
from scib_metrics.benchmark import BatchCorrection, Benchmarker, BioConservation
```

Example 61 (python):
```python
bm = Benchmarker(
    adata[list(np.random.choice(np.arange(adata.n_obs), size=10000, replace=False)), :],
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
    embedding_obsm_keys=["X_mrVI_Torch_Lamin"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 62 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
sce_follicular_path = os.path.join(save_dir.name, "sce_follicular.h5ad")
sce_hgsc_path = os.path.join(save_dir.name, "sce_hgsc.h5ad")
fl_celltype_path = os.path.join(save_dir.name, "fl_celltype.csv")
hgsc_celltype_path = os.path.join(save_dir.name, "hgsc_celltype.csv")
```

Example 8 (unknown):
```unknown
os.system("wget -q https://ndownloader.figshare.com/files/27458798 -O " + sce_follicular_path)
os.system("wget -q https://ndownloader.figshare.com/files/27458822 -O " + sce_hgsc_path)
os.system("wget -q https://ndownloader.figshare.com/files/27458828 -O " + hgsc_celltype_path)
os.system("wget -q https://ndownloader.figshare.com/files/27458831 -O " + fl_celltype_path)
```

Example 9 (python):
```python
follicular_adata = sc.read(sce_follicular_path)
fl_celltype_markers = pd.read_csv(fl_celltype_path, index_col=0)

follicular_adata.obs.index = follicular_adata.obs.index.astype("str")
follicular_adata.var.index = follicular_adata.var.index.astype("str")
follicular_adata.var_names_make_unique()
follicular_adata.obs_names_make_unique()

follicular_adata
```

Example 10 (unknown):
```unknown
AnnData object with n_obs × n_vars = 9156 × 33694
    obs: 'Sample', 'dataset', 'patient', 'timepoint', 'progression_status', 'patient_progression', 'sample_barcode', 'is_cell_control', 'total_features_by_counts', 'log10_total_features_by_counts', 'total_counts', 'log10_total_counts', 'pct_counts_in_top_50_features', 'pct_counts_in_top_100_features', 'pct_counts_in_top_200_features', 'pct_counts_in_top_500_features', 'total_features_by_counts_endogenous', 'log10_total_features_by_counts_endogenous', 'total_counts_endogenous', 'log10_total_counts_endogenous', 'pct_counts_endogenous', 'pct_counts_in_top_50_features_endogenous', 'pct_counts_in_top_100_features_endogenous', 'pct_counts_in_top_200_features_endogenous', 'pct_counts_in_top_500_features_endogenous', 'total_features_by_counts_feature_control', 'log10_total_features_by_counts_feature_control', 'total_counts_feature_control', 'log10_total_counts_feature_control', 'pct_counts_feature_control', 'pct_counts_in_top_50_features_feature_control', 'pct_counts_in_top_100_features_feature_control', 'pct_counts_in_top_200_features_feature_control', 'pct_counts_in_top_500_features_feature_control', 'total_features_by_counts_mitochondrial', 'log10_total_features_by_counts_mitochondrial', 'total_counts_mitochondrial', 'log10_total_counts_mitochondrial', 'pct_counts_mitochondrial', 'pct_counts_in_top_50_features_mitochondrial', 'pct_counts_in_top_100_features_mitochondrial', 'pct_counts_in_top_200_features_mitochondrial', 'pct_counts_in_top_500_features_mitochondrial', 'total_features_by_counts_ribosomal', 'log10_total_features_by_counts_ribosomal', 'total_counts_ribosomal', 'log10_total_counts_ribosomal', 'pct_counts_ribosomal', 'pct_counts_in_top_50_features_ribosomal', 'pct_counts_in_top_100_features_ribosomal', 'pct_counts_in_top_200_features_ribosomal', 'pct_counts_in_top_500_features_ribosomal', 'size_factor', 'cellassign_cluster_broad', 'cellassign_cluster_specific', 'B.cells..broad.', 'T.cells..broad.', 'other..broad.', 'B.cells', 'Cytotoxic.T.cells', 'CD4.T.cells', 'Tfh', 'other', 'celltype', 'malignant_status_manual', 'celltype_full', 'G1', 'S', 'G2M', 'Cell_Cycle', 't_seurat_cluster', 't_seurat_0.8_cluster', 't_phenograph_cluster', 't_cluster', 'malignant_seurat_cluster', 'malignant_seurat_0.8_cluster', 'malignant_phenograph_cluster', 'malignant_cluster', 'b_seurat_cluster', 'b_seurat_0.8_cluster', 'b_phenograph_cluster', 'b_cluster', 'all_seurat_cluster', 'all_seurat_0.8_cluster', 'all_seurat_1.2_cluster', 'all_sc3_cluster', 'all_SC3_cluster', 'all_cluster', 'all_subset_seurat_cluster', 'all_subset_seurat_0.8_cluster', 'all_subset_seurat_1.2_cluster', 'all_subset_cluster'
    var: 'ID', 'is_feature_control', 'is_feature_control_mitochondrial', 'is_feature_control_ribosomal', 'mean_counts', 'log10_mean_counts', 'n_cells_by_counts', 'pct_dropout_by_counts', 'total_counts', 'log10_total_counts'
    uns: 'log.exprs.offset'
    obsm: 'X_pca', 'X_tsne', 'X_umap'
    layers: 'logcounts'
```

Example 11 (unknown):
```unknown
marker_gene_mat
```

Example 12 (python):
```python
follicular_bdata = follicular_adata[:, fl_celltype_markers.index].copy()
```

Example 13 (unknown):
```unknown
size_factor_key
```

Example 14 (python):
```python
lib_size = adata.X.sum(1)
adata.obs["size_factor"] = lib_size / np.mean(lib_size)
```

Example 15 (unknown):
```unknown
scvi.external.CellAssign.setup_anndata(follicular_bdata, size_factor_key="size_factor")
```

Example 16 (unknown):
```unknown
follicular_model = CellAssign(follicular_bdata, fl_celltype_markers)
follicular_model.train()
```

Example 17 (unknown):
```unknown
follicular_model.history["elbo_validation"].plot()
```

Example 18 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 19 (unknown):
```unknown
predictions = follicular_model.predict()
predictions.head()
```

Example 20 (python):
```python
sns.clustermap(predictions, cmap="viridis")
```

Example 21 (python):
```python
<seaborn.matrix.ClusterGrid at 0x7445c763a270>
```

Example 22 (python):
```python
follicular_bdata.obs["cellassign_predictions"] = predictions.idxmax(axis=1).values
```

Example 23 (python):
```python
# celltype is the original CellAssign prediction
sc.pl.umap(
    follicular_bdata,
    color=["celltype", "cellassign_predictions"],
    frameon=False,
    ncols=1,
)
```

Example 24 (python):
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

Example 25 (unknown):
```unknown
<Axes: xlabel='Original predictions', ylabel='cellassign_predictions'>
```

Example 26 (python):
```python
hgsc_adata = scvi.data.read_h5ad(sce_hgsc_path)
hgsc_celltype_markers = pd.read_csv(hgsc_celltype_path, index_col=0)

hgsc_adata.var_names_make_unique()
hgsc_adata.obs_names_make_unique()

hgsc_adata
```

Example 27 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4848 × 33694
    obs: 'Sample', 'dataset', 'patient', 'timepoint', 'site', 'sample_barcode', 'is_cell_control', 'total_features_by_counts', 'log10_total_features_by_counts', 'total_counts', 'log10_total_counts', 'pct_counts_in_top_50_features', 'pct_counts_in_top_100_features', 'pct_counts_in_top_200_features', 'pct_counts_in_top_500_features', 'total_features_by_counts_endogenous', 'log10_total_features_by_counts_endogenous', 'total_counts_endogenous', 'log10_total_counts_endogenous', 'pct_counts_endogenous', 'pct_counts_in_top_50_features_endogenous', 'pct_counts_in_top_100_features_endogenous', 'pct_counts_in_top_200_features_endogenous', 'pct_counts_in_top_500_features_endogenous', 'total_features_by_counts_feature_control', 'log10_total_features_by_counts_feature_control', 'total_counts_feature_control', 'log10_total_counts_feature_control', 'pct_counts_feature_control', 'pct_counts_in_top_50_features_feature_control', 'pct_counts_in_top_100_features_feature_control', 'pct_counts_in_top_200_features_feature_control', 'pct_counts_in_top_500_features_feature_control', 'total_features_by_counts_mitochondrial', 'log10_total_features_by_counts_mitochondrial', 'total_counts_mitochondrial', 'log10_total_counts_mitochondrial', 'pct_counts_mitochondrial', 'pct_counts_in_top_50_features_mitochondrial', 'pct_counts_in_top_100_features_mitochondrial', 'pct_counts_in_top_200_features_mitochondrial', 'pct_counts_in_top_500_features_mitochondrial', 'total_features_by_counts_ribosomal', 'log10_total_features_by_counts_ribosomal', 'total_counts_ribosomal', 'log10_total_counts_ribosomal', 'pct_counts_ribosomal', 'pct_counts_in_top_50_features_ribosomal', 'pct_counts_in_top_100_features_ribosomal', 'pct_counts_in_top_200_features_ribosomal', 'pct_counts_in_top_500_features_ribosomal', 'size_factor', 'cellassign_cluster_broad', 'cellassign_cluster_specific', 'B.cells..broad.', 'T.cells..broad.', 'Monocyte.Macrophage..broad.', 'Epithelial.cells..broad.', 'Ovarian.stromal.cells..broad.', 'Ovarian.myofibroblast..broad.', 'Vascular.smooth.muscle.cells..broad.', 'Endothelial.cells..broad.', 'other..broad.', 'B.cells', 'CD4.T.cells', 'Cytotoxic.T.cells', 'Monocyte.Macrophage', 'Epithelial.cells', 'Ovarian.stromal.cells', 'Ovarian.myofibroblast', 'Vascular.smooth.muscle.cells', 'Endothelial.cells', 'other', 'celltype', 'G1', 'S', 'G2M', 'Cell_Cycle', 'epithelial_seurat_cluster', 'epithelial_seurat_0.2_cluster', 'epithelial_phenograph_cluster', 'epithelial_sc3_cluster', 'epithelial_SC3_cluster', 'epithelial_cluster', 'all_seurat_cluster', 'all_seurat_0.8_cluster', 'all_seurat_1.2_cluster', 'all_sc3_cluster', 'all_SC3_cluster', 'all_cluster', 'all_subset_seurat_cluster', 'all_subset_seurat_0.8_cluster', 'all_subset_seurat_1.2_cluster', 'all_subset_cluster'
    var: 'ID', 'is_feature_control', 'is_feature_control_mitochondrial', 'is_feature_control_ribosomal', 'mean_counts', 'log10_mean_counts', 'n_cells_by_counts', 'pct_dropout_by_counts', 'total_counts', 'log10_total_counts'
    uns: 'log.exprs.offset'
    obsm: 'X_pca', 'X_tsne', 'X_umap'
    layers: 'logcounts'
```

Example 28 (python):
```python
hgsc_bdata = hgsc_adata[:, hgsc_celltype_markers.index].copy()
```

Example 29 (unknown):
```unknown
scvi.external.CellAssign.setup_anndata(hgsc_bdata, "size_factor")
```

Example 30 (unknown):
```unknown
hgsc_model = CellAssign(hgsc_bdata, hgsc_celltype_markers)
hgsc_model.train()
```

Example 31 (unknown):
```unknown
hgsc_model.history["elbo_validation"].plot()
```

Example 32 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 33 (unknown):
```unknown
predictions_hgsc = hgsc_model.predict()
```

Example 34 (unknown):
```unknown
predictions.head()
```

Example 35 (python):
```python
sns.clustermap(predictions_hgsc, cmap="viridis")
```

Example 36 (python):
```python
<seaborn.matrix.ClusterGrid at 0x7445b35ea4e0>
```

Example 37 (python):
```python
hgsc_bdata.obs["cellassign_predictions"] = predictions_hgsc.idxmax(axis=1).values
```

Example 38 (python):
```python
sc.pl.umap(
    hgsc_bdata,
    color=["celltype", "cellassign_predictions"],
    ncols=1,
    frameon=False,
)
```

Example 39 (python):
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

Example 40 (unknown):
```unknown
<Axes: xlabel='Original predictions', ylabel='cellassign_predictions'>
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

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
```python
import os
import tempfile

import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
adata = scvi.data.heart_cell_atlas_subsampled(save_path=save_dir.name)
```

Example 8 (unknown):
```unknown
INFO     Downloading file at /tmp/tmpyhtb3zgo/hca_subsampled_20k.h5ad
```

Example 9 (python):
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

Example 10 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    categorical_covariate_keys=["cell_source", "donor"],
    continuous_covariate_keys=["percent_mito", "percent_ribo"],
)
model = scvi.model.SCVI(adata)
```

Example 11 (unknown):
```unknown
model.train(max_epochs=20)
```

Example 12 (unknown):
```unknown
model_path = os.path.join(save_dir.name, "scvi_hca")
model.save(model_path, save_anndata=True, overwrite=True)
```

Example 13 (unknown):
```unknown
model = scvi.model.SCVI.load(model_path)
model
```

Example 14 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca/model.pt already downloaded
```

Example 15 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: False
```

Example 16 (python):
```python
model.adata
```

Example 17 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used', '_scvi_batch', '_scvi_labels'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: '_scvi_manager_uuid', '_scvi_uuid', 'cell_type_colors', 'hvg', 'log1p'
    obsm: '_scvi_extra_categorical_covs', '_scvi_extra_continuous_covs'
    layers: 'counts'
```

Example 18 (python):
```python
model.adata.raw
```

Example 19 (unknown):
```unknown
<anndata._core.raw.Raw at 0x7a7222581640>
```

Example 20 (python):
```python
model.adata
```

Example 21 (python):
```python
bdata = model.adata
bdata is model.adata  # this should be True because we didn't copy the anndata object
```

Example 22 (python):
```python
model.minify_adata()
```

Example 23 (python):
```python
qzm, qzv = model.get_latent_representation(give_mean=False, return_dist=True)
model.adata.obsm["X_latent_qzm"] = qzm
model.adata.obsm["X_latent_qzv"] = qzv

model.minify_adata()
```

Example 24 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
INFO     Generating sequential column names
INFO     Generating sequential column names
```

Example 25 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: True
```

Example 26 (unknown):
```unknown
minified_data_type
```

Example 27 (unknown):
```unknown
model.minified_data_type
```

Example 28 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 29 (python):
```python
model.adata
```

Example 30 (python):
```python
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: '_scvi_manager_uuid', 'cell_type_colors', 'hvg', 'log1p', '_scvi_adata_minify_type', '_scvi_uuid'
    obsm: '_scvi_extra_categorical_covs', '_scvi_extra_continuous_covs', 'X_latent_qzm', 'X_latent_qzv', '_scvi_latent_qzm', '_scvi_latent_qzv'
    layers: 'counts'
```

Example 31 (python):
```python
model.adata is bdata
```

Example 32 (python):
```python
adata.layers["counts"]
```

Example 33 (python):
```python
adata.obsm["_scvi_latent_qzm"]
```

Example 34 (python):
```python
adata.obsm["_scvi_latent_qzv"]
```

Example 35 (python):
```python
model.adata.X
```

Example 36 (unknown):
```unknown
<Compressed Sparse Row sparse matrix of dtype 'float64'
	with 0 stored elements and shape (18641, 1200)>
```

Example 37 (python):
```python
model.adata.layers["counts"]
```

Example 38 (unknown):
```unknown
<Compressed Sparse Row sparse matrix of dtype 'float64'
	with 0 stored elements and shape (18641, 1200)>
```

Example 39 (python):
```python
model.adata.raw is None
```

Example 40 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used', '_scvi_batch', '_scvi_labels'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: '_scvi_manager_uuid', '_scvi_uuid', 'cell_type_colors', 'hvg', 'log1p'
    obsm: '_scvi_extra_categorical_covs', '_scvi_extra_continuous_covs', 'X_latent_qzm', 'X_latent_qzv'
    layers: 'counts'
```

Example 41 (unknown):
```unknown
minified_model_path = os.path.join(save_dir.name, "scvi_hca_minified")
model.save(minified_model_path, save_anndata=True, overwrite=True)
```

Example 42 (python):
```python
before = os.path.getsize(os.path.join(model_path, "adata.h5ad")) // (1024 * 1024)
after = os.path.getsize(os.path.join(minified_model_path, "adata.h5ad")) // (1024 * 1024)

print(f"AnnData size before minification: {before} MB")
print(f"AnnData size after minification: {after} MB")
```

Example 43 (unknown):
```unknown
AnnData size before minification: 212 MB
AnnData size after minification: 8 MB
```

Example 44 (python):
```python
_scvi_adata_minify_type
```

Example 45 (unknown):
```unknown
model.minified_data_type
```

Example 46 (python):
```python
model.adata.uns["_scvi_adata_minify_type"]
```

Example 47 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 48 (python):
```python
scvi.data._utils._is_minified(model.adata)
```

Example 49 (unknown):
```unknown
_scvi_observed_lib_size
```

Example 50 (unknown):
```unknown
get_likelihood_parameters
```

Example 51 (python):
```python
model_orig = scvi.model.SCVI.load(model_path)

print("Running `get_likelihood_parameters` without minified data...")
%timeit model_orig.get_likelihood_parameters(n_samples=3, give_mean=True)
```

Example 52 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca/model.pt already downloaded
Running `get_likelihood_parameters` without minified data...
2.19 s ± 30.4 ms per loop (mean ± std. dev. of 7 runs, 1 loop each)
```

Example 53 (python):
```python
print("Running `get_likelihood_parameters` with minified data...")
%timeit model.get_likelihood_parameters(n_samples=3, give_mean=True)
```

Example 54 (unknown):
```unknown
Running `get_likelihood_parameters` with minified data...
2.28 s ± 76.2 ms per loop (mean ± std. dev. of 7 runs, 1 loop each)
```

Example 55 (python):
```python
model.save(minified_model_path, overwrite=True, save_anndata=True)

# load saved model with saved (minified) adata
loaded_model = scvi.model.SCVI.load(minified_model_path)
loaded_model
```

Example 56 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca_minified/model.pt already downloaded
```

Example 57 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: True
```

Example 58 (python):
```python
loaded_model = scvi.model.SCVI.load(model_path, adata=bdata)
loaded_model
```

Example 59 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca/model.pt already downloaded
```

Example 60 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: False
```

Example 61 (python):
```python
scvi.data._utils._is_minified(model.adata)
```

Example 62 (python):
```python
try:
    scvi.model.SCVI.load(model_path, adata=model.adata)
except KeyError as e:
    print("KeyError: " + str(e))
```

Example 63 (unknown):
```unknown
INFO     File /tmp/tmpyhtb3zgo/scvi_hca/model.pt already downloaded
KeyError: 'state_registry'
```

Example 64 (unknown):
```unknown
BaseMinifiedModeModelClass
```

Example 65 (python):
```python
minify_adata()
```

Example 66 (unknown):
```unknown
BaseMinifiedModeModelClass
```

Example 67 (unknown):
```unknown
BaseMinifiedModeModuleClass
```

---

## scVIVA for representing cells and their environment in spatial transcriptomics — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/spatial/scVIVA_tutorial.html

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
Last run with scvi-tools version: 1.3.1
```

Example 5 (unknown):
```unknown
# Quickly check the correct folder is used.
scvi.__file__
```

Example 6 (unknown):
```unknown
'/home/nathanl/scvi-tools-main/src/scvi/__init__.py'
```

Example 7 (python):
```python
adata_path = os.path.join(save_dir.name, "xenium_tutorial.h5ad")
adata = sc.read(
    adata_path,
    backup_url="https://figshare.com/ndownloader/files/53178338",
)
adata
```

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 117305 × 313
    obs: 'sample', 'x', 'y', 'z', 'observed_x', 'observed_y', 'observed_z', 'fov', 'n_counts', 'index', 'cell_type'
    var: 'mt'
    uns: '_scvi_manager_uuid', '_scvi_uuid', 'log1p', 'pca'
    obsm: 'X_pca', 'X_scANVI', 'spatial'
    varm: 'PCs'
    layers: 'counts', 'counts_log1p', 'counts_wo_bg', 'min_max_scaled', 'min_max_scaled_raw'
```

Example 9 (python):
```python
sc.pl.spatial(adata, color="cell_type", spot_size=30)
```

Example 10 (python):
```python
adata.obs["cell_type"].value_counts()
```

Example 11 (unknown):
```unknown
cell_type
Stromal                    32426
Invasive_Tumor             18185
DCIS                       15993
CD4+_T_Cells                9387
Macrophages_1               8644
CD8+_T_Cells                7493
Endothelial                 7000
B_Cells                     5359
Myoepi_ACTA2+               5324
Myoepi_KRT15+               2636
Macrophages_2               2616
Perivascular-Like            817
Unlabeled                    516
IRF7+_DCs                    454
LAMP3+_DCs                   218
Mast_Cells                   203
Stromal_&_T_Cell_Hybrid       28
T_Cell_&_Tumor_Hybrid          6
Name: count, dtype: int64
```

Example 12 (unknown):
```unknown
preprocessing_anndata
```

Example 13 (python):
```python
setup_kwargs = {
    "sample_key": "sample",  # column in adata.obs that contains the individual slide ID
    "labels_key": "cell_type",  # column in adata.obs that contains the cell type labels
    "cell_coordinates_key": "spatial",  # spatial coordinates key in adata.obsm
    "expression_embedding_key": "X_scANVI",  # expression embedding key in adata.obsm
}
```

Example 14 (python):
```python
scvi.external.SCVIVA.preprocessing_anndata(
    adata,
    k_nn=20,  # number of nearest neighbors for spatial graph construction
    **setup_kwargs,
)
```

Example 15 (python):
```python
Saved niche_indexes and niche_distances in adata.obsm
```

Example 16 (python):
```python
Saved niche_composition in adata.obsm
```

Example 17 (python):
```python
Saved niche_activation in adata.obsm
```

Example 18 (python):
```python
scvi.external.SCVIVA.setup_anndata(
    adata,
    layer="counts",  # adata layer that contains the raw counts
    batch_key="sample",  # column in adata.obs that contains the batch covariate
    **setup_kwargs,
)
```

Example 19 (python):
```python
INFO     Using column names from columns of adata.obsm['niche_composition']                                        
INFO     Generating sequential column names                                                                        
INFO     Generating sequential column names                                                                        
INFO     Generating sequential column names                                                                        
INFO     Generating sequential column names                                                                        
INFO     Generating sequential column names
```

Example 20 (python):
```python
nichevae = scvi.external.SCVIVA(adata)

nichevae
```

Example 21 (python):
```python
scVIVA model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: poisson, 
latent_distribution: normal.
Training status: Not Trained
Model's adata is minified?: False
```

Example 22 (unknown):
```unknown
nichevae.train(
    max_epochs=600,
    early_stopping=True,
    check_val_every_n_epoch=1,
    batch_size=512,
    plan_kwargs={
        "lr": 5e-4,
    },
)
```

Example 23 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 45 records. Best score: 238.879. Signaling Trainer to stop.
```

Example 24 (unknown):
```unknown
nichevae.history.keys()
```

Example 25 (unknown):
```unknown
dict_keys(['kl_weight', 'train_loss_step', 'validation_loss', 'elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation', 'kl_global_validation', 'niche_compo_validation', 'niche_reconst_validation', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train', 'niche_compo_train', 'niche_reconst_train'])
```

Example 26 (unknown):
```unknown
nichevae.history["elbo_validation"].plot()
```

Example 27 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 28 (unknown):
```unknown
nichevae.history["niche_compo_validation"].plot()
```

Example 29 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 30 (unknown):
```unknown
nichevae.history["niche_reconst_validation"].plot()
```

Example 31 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 32 (unknown):
```unknown
nichevae.history["kl_local_validation"].plot()
```

Example 33 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 34 (unknown):
```unknown
nichevae.history["reconstruction_loss_validation"].plot()
```

Example 35 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 36 (python):
```python
adata.obsm["X_scVIVA"] = nichevae.get_latent_representation()
```

Example 37 (python):
```python
sc.pp.neighbors(adata, use_rep="X_scVIVA", n_neighbors=30)
sc.tl.umap(adata)

sc.pl.umap(adata, color="cell_type", frameon=False)
```

Example 38 (python):
```python
adata_endothelial = adata[adata.obs["cell_type"] == "Endothelial"].copy()
adata_not_endo = adata[adata.obs["cell_type"] != "Endothelial"].copy()

print(adata_endothelial)
```

Example 39 (unknown):
```unknown
AnnData object with n_obs × n_vars = 7000 × 313
    obs: 'sample', 'x', 'y', 'z', 'observed_x', 'observed_y', 'observed_z', 'fov', 'n_counts', 'index', 
'cell_type', '_scvi_batch', '_scvi_labels', '_scvi_sample'
    var: 'mt'
    uns: '_scvi_manager_uuid', '_scvi_uuid', 'log1p', 'pca', 'cell_type_colors', 'neighbors', 'umap'
    obsm: 'X_pca', 'X_scANVI', 'spatial', 'niche_indexes', 'niche_distances', 'niche_composition', 
'niche_activation', 'X_scVIVA', 'X_umap'
    varm: 'PCs'
    layers: 'counts', 'counts_log1p', 'counts_wo_bg', 'min_max_scaled', 'min_max_scaled_raw'
    obsp: 'distances', 'connectivities'
```

Example 40 (python):
```python
sc.pp.neighbors(adata_endothelial, use_rep="X_scVIVA", n_neighbors=30, random_state=42)
sc.tl.umap(adata_endothelial)
sc.tl.leiden(
    adata_endothelial,
    key_added="leiden_scVIVA",
    resolution=0.3,
    flavor="igraph",
    n_iterations=-1,
    random_state=42,
)
```

Example 41 (python):
```python
adata_endothelial.obs["leiden_scVIVA"].unique()  # check the number of clusters
```

Example 42 (unknown):
```unknown
['0', '1', '4', '2', '3']
Categories (5, object): ['0', '1', '2', '3', '4']
```

Example 43 (python):
```python
sc.pl.spatial(
    adata_endothelial,
    color="leiden_scVIVA",
    spot_size=80,
    groups=["1", "0"],
)
```

Example 44 (python):
```python
adata.obs["leiden_scVIVA"] = "Unknown"
adata.obs.loc[adata.obs["cell_type"] == "Endothelial", "leiden_scVIVA"] = adata_endothelial.obs[
    "leiden_scVIVA"
]
```

Example 45 (python):
```python
adata.obs["leiden_scVIVA"].value_counts()
```

Example 46 (unknown):
```unknown
leiden_scVIVA
Unknown    110305
1            2473
2            2350
3            1419
0             478
4             280
Name: count, dtype: int64
```

Example 47 (unknown):
```unknown
niche_mode=True
```

Example 48 (unknown):
```unknown
N_SAMPLES_DE
```

Example 49 (unknown):
```unknown
PSEUDOCOUNTS
```

Example 50 (python):
```python
delta_niches = 0.05  # smaller delta for niche comparison
delta_markers = 0.15  # bigger delta for G1-N1 comparison
DELTA = [delta_niches, delta_markers, delta_niches, delta_niches]


K_NN_DE = 6

GROUP = "leiden_scVIVA"
G1 = "1"
G2 = "0"
PSEUDOCOUNTS = 1e-4
N_SAMPLES_DE = 1e5
FDR = 0.2

DE_1_0 = nichevae.differential_expression(
    adata,
    groupby=GROUP,
    group1=G1,
    group2=G2,
    k_nn=K_NN_DE,
    delta=DELTA,
    niche_mode=True,
    n_samples_overall=N_SAMPLES_DE,
    fdr_target=FDR,
    pseudocounts=PSEUDOCOUNTS,
)
```

Example 51 (unknown):
```unknown
Computing adjusted nearest neighbors...
```

Example 52 (unknown):
```unknown
Using 1 samples
```

Example 53 (unknown):
```unknown
Mean number of neighbors: 3.3 ± 2.1
```

Example 54 (unknown):
```unknown
Computing DE...
```

Example 55 (unknown):
```unknown
Running DE for group1_group2
```

Example 56 (unknown):
```unknown
Running DE for group1_neighbors1
```

Example 57 (unknown):
```unknown
Running DE for neighbors1_group2
```

Example 58 (unknown):
```unknown
Running DE for neighbors1_neighbors2
```

Example 59 (unknown):
```unknown
Computing g1 confidence scores...
```

Example 60 (unknown):
```unknown
GaussianProcessClassifier(kernel=1**2 * RationalQuadratic(alpha=0.1, length_scale=10),
                          n_restarts_optimizer=10, random_state=0)
```

Example 61 (unknown):
```unknown
GaussianProcessClassifier(kernel=1**2 * RationalQuadratic(alpha=0.1, length_scale=10),
                          n_restarts_optimizer=10, random_state=0)
```

Example 62 (unknown):
```unknown
DE_1_0.gpc_info()
```

Example 63 (unknown):
```unknown
Training score:  0.9186991869918699
```

Example 64 (unknown):
```unknown
Marginal likelihood:  -31.533618109438233
```

Example 65 (unknown):
```unknown
Kernel:  28.7**2 * RationalQuadratic(alpha=1, length_scale=10)
```

Example 66 (unknown):
```unknown
DE_1_0.g1_g2
```

Example 67 (unknown):
```unknown
proba_de_g1_n1
```

Example 68 (unknown):
```unknown
DE_1_0.g1_g2["proba_de_g1_n1"]
```

Example 69 (unknown):
```unknown
LEP         0.000000
ADIPOQ      0.000000
ADH1B       0.000000
AKR1C1      0.000000
TIMP4       0.000000
              ...   
SELL        0.005004
APOBEC3A    0.000000
CSF3        0.000000
PIGR        0.000000
TCL1A       0.000000
Name: proba_de_g1_n1, Length: 313, dtype: float64
```

Example 70 (unknown):
```unknown
DE_1_0.g1_n1
```

Example 71 (unknown):
```unknown
DE_1_0.n1_g2
```

Example 72 (unknown):
```unknown
DE_1_0.n1_n2
```

Example 73 (unknown):
```unknown
PROBA_TRES = 0.8

g1_g3_genes = DE_1_0.g1_g2[
    (DE_1_0.g1_g2["lfc_median"] > 0) & (DE_1_0.g1_g2["proba_de"] > PROBA_TRES)
].index
```

Example 74 (unknown):
```unknown
PLOT_MARGIN = 0.2

DE_1_0.plot(
    filter=g1_g3_genes,  # selected genes to plot
    # path_to_save="DE_plot.svg",
    margin=PLOT_MARGIN,  # margin around the plot
    legend_loc="upper right",  # location of the legend
)
```

Example 75 (unknown):
```unknown
DE_1_0.gpc.confident_genes
```

Example 76 (unknown):
```unknown
Index(['ESM1', 'TCIM', 'PRDM1', 'ZEB1', 'OXTR', 'DNTTIP1', 'HDC', 'NDUFA4L2',
       'FBLIM1', 'SVIL', 'RAMP2', 'CDC42EP1', 'SOX18', 'KDR', 'DAPK3', 'FOXC2',
       'CLEC14A', 'IL3RA', 'CCPG1', 'TCF4', 'SNAI1', 'MYLK'],
      dtype='object')
```

Example 77 (unknown):
```unknown
DE_1_0.g1_g2["proba_de_g1_n1"].loc[DE_1_0.gpc.confident_genes]
```

Example 78 (unknown):
```unknown
ESM1        0.934383
TCIM        0.953926
PRDM1       0.433566
ZEB1        0.982689
OXTR        0.824434
DNTTIP1     0.174576
HDC         0.190277
NDUFA4L2    0.996999
FBLIM1      0.986999
SVIL        0.597059
RAMP2       0.972285
CDC42EP1    0.927882
SOX18       0.991716
KDR         0.970605
DAPK3       0.563717
FOXC2       0.928722
CLEC14A     0.965617
IL3RA       0.994964
CCPG1       0.672706
TCF4        0.990279
SNAI1       0.996836
MYLK        0.991079
Name: proba_de_g1_n1, dtype: float64
```

Example 79 (unknown):
```unknown
DE_1_0.g1_g2["proba_de_g1_n1"].loc[DE_1_0.gpc.confident_genes][
    DE_1_0.g1_g2["proba_de_g1_n1"].loc[DE_1_0.gpc.confident_genes] > 0.9
].index
```

Example 80 (unknown):
```unknown
Index(['ESM1', 'TCIM', 'ZEB1', 'NDUFA4L2', 'FBLIM1', 'RAMP2', 'CDC42EP1',
       'SOX18', 'KDR', 'FOXC2', 'CLEC14A', 'IL3RA', 'TCF4', 'SNAI1', 'MYLK'],
      dtype='object')
```

Example 81 (python):
```python
def get_gene_percentiles_list(adata, gene_list, p, layer=None):
    """
    Calculate the p-percentile of gene expression for a list of genes in an AnnData object.

    Parameters
    ----------
        adata (AnnData): The AnnData object containing expression data.
        gene_list (list): List of gene names for which to compute percentiles.
        p (float): Percentile to compute (between 0 and 100).
        layer (str or None): The layer from which to retrieve expression data.
                             If None, uses `adata.X`.

    Returns
    -------
        list: A list of p-percentile values for the genes, in the same order as gene_list.
              If a gene is not found, its value will be `None`.
    """
    percentiles = []

    for gene in gene_list:
        if gene in adata.var_names:
            if layer:
                data = adata[:, gene].layers[layer].flatten()
            else:
                data = adata[:, gene].X.flatten()

            # Compute the percentile
            percentiles.append(np.percentile(data, p))
        else:
            percentiles.append(None)  # Handle genes not in adata.var_names

    return percentiles
```

Example 82 (python):
```python
gene_list_invasive = ["ESM1", "KDR", "SNAI1", "FOXA1"]
percentiles_invasive = get_gene_percentiles_list(
    adata, gene_list_invasive, 99.9, layer="min_max_scaled"
)
```

Example 83 (python):
```python
plot_endo = True

sc.pl.spatial(
    adata=adata_endothelial if plot_endo else adata_not_endo,
    spot_size=100 if plot_endo else 40,
    color=gene_list_invasive,
    frameon=False,
    use_raw=False,
    wspace=0.4,
    vmax=percentiles_invasive,
    layer="min_max_scaled",
    cmap="plasma",
)
```

Example 84 (python):
```python
plot_endo = False

sc.pl.spatial(
    adata=adata_endothelial if plot_endo else adata_not_endo,
    spot_size=100 if plot_endo else 40,
    color=gene_list_invasive,
    frameon=False,
    use_raw=False,
    wspace=0.4,
    vmax=percentiles_invasive,
    layer="min_max_scaled",
    cmap="plasma",
)
```

---

## Integrating single-cell methylation data from different scBS-seq experiments with methylVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/scbs/MethylVI_batch.html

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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.2.1
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (unknown):
```unknown
mdata = mudata.read_h5mu(
    pooch.retrieve(
        url="https://figshare.com/ndownloader/files/49632108",
        known_hash="9fc5980fa807151ce983309af1011949fa0b2b746c13c2960f4b4768b0a3172c",
        fname="Liu2021_batch.h5mu",
        path=save_dir.name,
        progressbar=True,
    )
)
```

Example 8 (unknown):
```unknown
MuData
├─ mCG AnnData (10726 x 2500)
└─ mCH AnnData (10726 x 2500)
```

Example 9 (unknown):
```unknown
mdata["mCG"].layers
```

Example 10 (unknown):
```unknown
Layers with keys: cov, mc
```

Example 11 (unknown):
```unknown
add_mc_frac
```

Example 12 (unknown):
```unknown
mdata["mCG"].X
```

Example 13 (unknown):
```unknown
array([[ 0.        ,  0.        , -0.34459764, ...,  0.        ,
         0.        ,  0.        ],
       [ 0.62912544,  0.96123438,  0.90394941, ...,  0.        ,
         0.        ,  0.        ],
       [ 0.        ,  0.        , -1.88005841, ...,  0.        ,
         0.        ,  0.        ],
       ...,
       [ 0.        ,  0.        ,  0.87361881, ...,  0.        ,
         0.        ,  0.        ],
       [ 1.10159167,  0.        ,  0.48925986, ...,  0.        ,
         0.        ,  0.        ],
       [ 0.        ,  0.        ,  0.367354  , ...,  0.        ,
         0.        ,  0.        ]])
```

Example 14 (python):
```python
sc.tl.pca(mdata["mCG"])
sc.tl.pca(mdata["mCH"])

ch_pcs = mdata["mCH"].obsm["X_pca"]
cg_pcs = mdata["mCG"].obsm["X_pca"]

# standardize the values of PCs from both modalities
cg_pcs = cg_pcs / cg_pcs.std()
ch_pcs = ch_pcs / ch_pcs.std()

# total_pcs
total_pcs = np.hstack([ch_pcs, cg_pcs])

mdata.obsm["X_pca"] = total_pcs
```

Example 15 (python):
```python
sc.pp.neighbors(mdata)
sc.tl.umap(mdata)

fig, ax = plt.subplots(1, 2, figsize=(11, 5))

sc.pl.umap(mdata, color="mCG:Platform", ax=ax[0], show=False, title="Sequencing protocol")
sc.pl.umap(mdata, color="mCG:CoarseType", ax=ax[1], show=False, title="Cell type")

plt.subplots_adjust(wspace=0.5)
```

Example 16 (unknown):
```unknown
setup_mudata
```

Example 17 (unknown):
```unknown
methylation_contexts
```

Example 18 (unknown):
```unknown
METHYLVI.setup_mudata(
    mdata,
    mc_layer="mc",
    cov_layer="cov",
    methylation_contexts=["mCG", "mCH"],
    categorical_covariate_keys=["Protocol"],
    modalities={"categorical_covariate_keys": "mCG"},
)
```

Example 19 (unknown):
```unknown
categorical_covariate_keys
```

Example 20 (unknown):
```unknown
model = METHYLVI(
    mdata,
    n_latent=20,
)

model.train(max_epochs=500, early_stopping=True)
```

Example 21 (unknown):
```unknown
INFO     The model has been initialized
Monitored metric elbo_validation did not improve in the last 45 records. Best score: 5524.801. Signaling Trainer to stop.
```

Example 22 (unknown):
```unknown
mdata.obsm["methylVI"] = model.get_latent_representation()
```

Example 23 (python):
```python
sc.pp.neighbors(mdata, use_rep="methylVI")
sc.tl.umap(mdata)

fig, ax = plt.subplots(1, 2, figsize=(11, 5))

sc.pl.umap(mdata, color="mCG:Platform", ax=ax[0], show=False, title="Sequencing protocol")
sc.pl.umap(mdata, color="mCG:CoarseType", ax=ax[1], show=False, title="Cell type")

plt.subplots_adjust(wspace=0.5)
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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.3.1.post1
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
adata_path = os.path.join(save_dir.name, "lung_atlas.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://figshare.com/ndownloader/files/24539942",
)
adata
```

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 32472 × 15148
    obs: 'dataset', 'location', 'nGene', 'nUMI', 'patientGroup', 'percent.mito', 'protocol', 'sanger_type', 'size_factors', 'sampling_method', 'batch', 'cell_type', 'donor'
    layers: 'counts'
```

Example 9 (python):
```python
adata.layers["counts"] = adata.X.copy()
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
```

Example 10 (python):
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

Example 11 (python):
```python
# Save preprocessed data for later use
adata.write_h5ad("lung_atlas_preprocessed.h5ad")
```

Example 12 (python):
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

Example 13 (unknown):
```unknown
data_path = download_data(save_dir.name)
```

Example 14 (unknown):
```unknown
scvi.data.read_10x_atac
```

Example 15 (python):
```python
adata = scvi.data.read_10x_atac(data_path)
adata
```

Example 16 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4585 × 115554
    obs: 'batch_id'
    var: 'chr', 'start', 'end'
```

Example 17 (python):
```python
print("# regions before filtering:", adata.shape[-1])

# compute the threshold: 5% of the cells
min_cells = int(adata.shape[0] * 0.05)
# in-place filtering of regions
sc.pp.filter_genes(adata, min_cells=min_cells)

print("# regions after filtering:", adata.shape[-1])
```

Example 18 (unknown):
```unknown
# regions before filtering: 115554
# regions after filtering: 33142
```

Example 19 (python):
```python
adata.write_h5ad("atac_pbmc_5k_preprocessed.h5ad")
```

Example 20 (python):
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

Example 21 (unknown):
```unknown
data_path1 = download_data(save_dir.name)
data_path2 = download_data(save_dir.name, "CITE-seq_pbmc_5k")
```

Example 22 (unknown):
```unknown
mdata1 = muon.read_10x_mtx(data_path1)
mdata2 = muon.read_10x_mtx(data_path2)
```

Example 23 (unknown):
```unknown
# Create batch annotations
mdata1.mod["rna"].obs["batch"] = "10kpbmc"
mdata2.mod["rna"].obs["batch"] = "5kpbmc"
```

Example 24 (unknown):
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

Example 25 (unknown):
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

Example 26 (unknown):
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

Example 27 (unknown):
```unknown
MuData object with n_obs × n_vars = 13112 × 33555
  2 modalities
    rna:	13112 x 33538
      obs:	'batch'
    prot:	13112 x 17
```

Example 28 (python):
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

Example 29 (unknown):
```unknown
mdata = filter_pbmc(mdata)
```

Example 30 (unknown):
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

Example 31 (unknown):
```unknown
mdata.write("CITE-seq_pbmc_combined_preprocessed.h5mu")
```

Example 32 (python):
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

Example 33 (unknown):
```unknown
mdata_multiome = load_10x_mudata(
    url="https://cf.10xgenomics.com/samples/cell-arc/2.0.0/10k_PBMC_Multiome_nextgem_Chromium_X/10k_PBMC_Multiome_nextgem_Chromium_X_filtered_feature_bc_matrix.h5",
    hash="md5:cee000a98c8a05d0456add3ff864cdb0",
    cache_dir=save_dir.name,
)
```

Example 34 (python):
```python
Added `interval` annotation for features from /tmp/tmpqnuvt5cb/10k_PBMC_Multiome_nextgem_Chromium_X_filtered_feature_bc_matrix.h5
```

Example 35 (unknown):
```unknown
mdata_expr = load_10x_mudata(
    url="https://cf.10xgenomics.com/samples/cell-exp/9.0.0/5k_Human_Donor3_PBMC_3p_gem-x_5k_Human_Donor3_PBMC_3p_gem-x/5k_Human_Donor3_PBMC_3p_gem-x_5k_Human_Donor3_PBMC_3p_gem-x_count_sample_filtered_feature_bc_matrix.h5",
    hash="md5:be6fbc95481d813c8113b696ca3c3efd",
    cache_dir=save_dir.name,
)
```

Example 36 (unknown):
```unknown
mdata_multiome
```

Example 37 (unknown):
```unknown
MuData object with n_obs × n_vars = 10970 × 148344
  var:	'gene_ids', 'feature_types', 'genome', 'interval'
  2 modalities
    rna:	10970 x 36601
      var:	'gene_ids', 'feature_types', 'genome', 'interval'
    atac:	10970 x 111743
      var:	'gene_ids', 'feature_types', 'genome', 'interval'
```

Example 38 (unknown):
```unknown
MuData object with n_obs × n_vars = 4782 × 38606
  var:	'gene_ids', 'feature_types', 'genome'
  1 modality
    rna:	4782 x 38606
      var:	'gene_ids', 'feature_types', 'genome'
```

Example 39 (unknown):
```unknown
# Make var names unique
for m in [mdata_expr, mdata_multiome]:
    m.var_names_make_unique()
    m.update()
```

Example 40 (python):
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

Example 41 (unknown):
```unknown
mdata = md.concat([mdata_multiome, mdata_expr], label="dataset")
```

Example 42 (unknown):
```unknown
MuData object with n_obs × n_vars = 15752 × 135155
  obs:	'dataset'
  2 modalities
    atac:	15752 x 111743
      obs:	'dataset'
    rna:	15752 x 23412
      obs:	'dataset'
```

Example 43 (python):
```python
print(mdata.mod["rna"].shape)
sc.pp.filter_genes(mdata.mod["rna"], min_cells=int(mdata.mod["rna"].shape[0] * 0.1))
print(mdata.mod["rna"].shape)
```

Example 44 (unknown):
```unknown
(15752, 23412)
(15752, 5947)
```

Example 45 (python):
```python
print(mdata.mod["atac"].shape)
sc.pp.filter_genes(mdata.mod["atac"], min_cells=int(mdata.mod["atac"].shape[0] * 0.1))
print(mdata.mod["atac"].shape)
```

Example 46 (unknown):
```unknown
(15752, 111743)
(15752, 15678)
```

Example 47 (unknown):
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

Example 48 (unknown):
```unknown
# save preprocessed data
mdata.write("pbmc_multi_preprocessed.h5mu")
```

Example 49 (unknown):
```unknown
url1 = "https://github.com/romain-lopez/DestVI-reproducibility/blob/master/lymph_node/deconvolution/ST-LN-compressed.h5ad?raw=true"
url2 = "https://github.com/romain-lopez/DestVI-reproducibility/blob/master/lymph_node/deconvolution/scRNA-LN-compressed.h5ad?raw=true"
out1 = "data/ST-LN-compressed.h5ad"
out2 = "data/scRNA-LN-compressed.h5ad"
```

Example 50 (python):
```python
sc_adata = sc.read(out2, backup_url=url2)
```

Example 51 (python):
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

Example 52 (python):
```python
st_adata = sc.read(out1, backup_url=url1)
```

Example 53 (python):
```python
st_adata.layers["counts"] = st_adata.X.copy()
st_adata.obsm["spatial"] = st_adata.obsm["location"]

sc.pp.normalize_total(st_adata, target_sum=10e4)
sc.pp.log1p(st_adata)
st_adata.raw = st_adata
```

Example 54 (python):
```python
# filter genes to be the same on the spatial data
intersect = np.intersect1d(sc_adata.var_names, st_adata.var_names)
st_adata = st_adata[:, intersect].copy()
sc_adata = sc_adata[:, intersect].copy()
G = len(intersect)
```

Example 55 (python):
```python
st_adata.write_h5ad("st_lymph_node_preprocessed.h5ad")
sc_adata.write_h5ad("sc_lymph_node_preprocessed.h5ad")
```

---

## Using scvi-hub to upload pretrained scvi-tools models — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/hub/scvi_hub_upload_and_large_files.html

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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
model_path = os.path.join(save_dir.name, "scvi_hub_upload")

adata = scvi.data.synthetic_iid()
scvi.model.SCVI.setup_anndata(adata)
model = scvi.model.SCVI(adata)
model.train(1)
model.save(model_path, save_anndata=True, overwrite=True)
```

Example 8 (unknown):
```unknown
push_to_huggingface_hub
```

Example 9 (python):
```python
HubMetadata
```

Example 10 (unknown):
```unknown
HubModelCardHelper
```

Example 11 (unknown):
```unknown
HubModelCardHelper
```

Example 12 (python):
```python
hm = HubMetadata.from_dir(model_path, anndata_version=anndata.__version__)

hmch = HubModelCardHelper.from_dir(
    model_path,
    license_info="cc-by-4.0",
    anndata_version=anndata.__version__,
    data_modalities=["rna", "protein"],
    data_is_annotated=False,
    description="This is a demo model used during upload demo.",
    references="None.",
)
```

Example 13 (unknown):
```unknown
INFO     File /tmp/tmp9ep5qg92/scvi_hub_upload/model.pt already downloaded
INFO     File /tmp/tmp9ep5qg92/scvi_hub_upload/model.pt already downloaded
```

Example 14 (python):
```python
print(hmch.model_card.content)
```

Example 15 (python):
```python
---
library_name: scvi-tools
license: cc-by-4.0
tags:
- biology
- genomics
- single-cell
- model_cls_name:SCVI
- scvi_version:1.2.0
- anndata_version:0.10.9
- modality:rna
- modality:protein
- annotated:False
---

# Description

This is a demo model used during upload demo.

# Model properties

Many model properties are in the model tags. Some more are listed below.

**model_init_params**:
```json
{
    "n_hidden": 128,
    "n_latent": 10,
    "n_layers": 1,
    "dropout_rate": 0.1,
    "dispersion": "gene",
    "gene_likelihood": "zinb",
    "latent_distribution": "normal"
}
```

**model_setup_anndata_args**:
```json
{
    "layer": null,
    "batch_key": null,
    "labels_key": null,
    "size_factor_key": null,
    "categorical_covariate_keys": null,
    "continuous_covariate_keys": null
}
```

**model_summary_stats**:
|     Summary Stat Key     | Value |
|--------------------------|-------|
|         n_batch          |   1   |
|         n_cells          |  400  |
| n_extra_categorical_covs |   0   |
| n_extra_continuous_covs  |   0   |
|         n_labels         |   1   |
|          n_vars          |  100  |

**model_data_registry**:
| Registry Key |    scvi-tools Location    |
|--------------|---------------------------|
|      X       |          adata.X          |
|    batch     | adata.obs['_scvi_batch']  |
|    labels    | adata.obs['_scvi_labels'] |

**model_parent_module**: scvi.model

**data_is_minified**: False

# Training data

This is an optional link to where the training data is stored if it is too large
to host on the huggingface Model hub.

<!-- If your model is not uploaded with any data (e.g., minified data) on the Model Hub, then make
sure to provide this field if you want users to be able to access your training data. See the
scvi-tools documentation for details. -->

Training data url: N/A

# Training code

This is an optional link to the code used to train the model.

Training code url: N/A

# References

None.
```

Example 16 (unknown):
```unknown
hmch.model_card.save(
    "local/my_model_card.md"
)  # then change the markdown file on disk...
```

Example 17 (python):
```python
hmo = HubModel(model_path, metadata=hm, model_card=hmch)
hmo
```

Example 18 (python):
```python
HubModel with:
local_dir: /tmp/tmp9ep5qg92/scvi_hub_upload
model loaded? No
adata loaded? No
large_training_adata loaded? No
metadata:
HubMetadata(scvi_version='1.2.0', anndata_version='0.10.9', model_cls_name='SCVI', training_data_url=None, model_parent_module='scvi.model')
model_card:
```

Example 19 (python):
```python
───────────────────────────────────────────────────────────────────────────────────────────────────────────────────
library_name: scvi-tools                                                                                           

license: cc-by-4.0                                                                                                 

tags:                                                                                                              

 • biology                                                                                                         
 • genomics                                                                                                        
 • single-cell                                                                                                     
 • model_cls_name:SCVI                                                                                             
 • scvi_version:1.2.0                                                                                              
 • anndata_version:0.10.9                                                                                          
 • modality:rna                                                                                                    
 • modality:protein                                                                                                
 • annotated:False                                                                                                 

───────────────────────────────────────────────────────────────────────────────────────────────────────────────────
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                   Description                                                   ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

This is a demo model used during upload demo.                                                                      

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                Model properties                                                 ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

Many model properties are in the model tags. Some more are listed below.                                           

model_init_params:                                                                                                 

                                                                                                                   
                                                                                                                   
 {                                                                                                                 
                                                                                                                   
     "n_hidden": 128,                                                                                              
                                                                                                                   
     "n_latent": 10,                                                                                               
                                                                                                                   
     "n_layers": 1,                                                                                                
                                                                                                                   
     "dropout_rate": 0.1,                                                                                          
                                                                                                                   
     "dispersion": "gene",                                                                                         
                                                                                                                   
     "gene_likelihood": "zinb",                                                                                    
                                                                                                                   
     "latent_distribution": "normal"                                                                               
                                                                                                                   
 }                                                                                                                 
                                                                                                                   

model_setup_anndata_args:                                                                                          

                                                                                                                   
                                                                                                                   
 {                                                                                                                 
                                                                                                                   
     "layer": null,                                                                                                
                                                                                                                   
     "batch_key": null,                                                                                            
                                                                                                                   
     "labels_key": null,                                                                                           
                                                                                                                   
     "size_factor_key": null,                                                                                      
                                                                                                                   
     "categorical_covariate_keys": null,                                                                           
                                                                                                                   
     "continuous_covariate_keys": null                                                                             
                                                                                                                   
 }                                                                                                                 
                                                                                                                   

model_summary_stats:                                                                                               

|[1m [0m[1m    Summary Stat Key    [0m[1m [0m|[1m [0m[1mValue[0m[1m [0m|                                           

|--------------------------|-------|                                                                               

|[94m [0m[94m        n_batch         [0m[94m [0m|[35m [0m[35m  1  [0m[35m [0m|                                     

|[94m [0m[94m        n_cells         [0m[94m [0m|[35m [0m[35m 400 [0m[35m [0m|                                     

|[94m [0m[94mn_extra_categorical_covs[0m[94m [0m|[35m [0m[35m  0  [0m[35m [0m|                                     

|[94m [0m[94mn_extra_continuous_covs [0m[94m [0m|[35m [0m[35m  0  [0m[35m [0m|                                     

|[94m [0m[94m        n_labels        [0m[94m [0m|[35m [0m[35m  1  [0m[35m [0m|                                     

|[94m [0m[94m         n_vars         [0m[94m [0m|[35m [0m[35m 100 [0m[35m [0m|                                     

model_data_registry:                                                                                               

|[1m [0m[1mRegistry Key[0m[1m [0m|[1m [0m[1m   scvi-tools Location   [0m[1m [0m|                                   

|--------------|---------------------------|                                                                       

|[94m [0m[94m     X      [0m[94m [0m|[35m [0m[35m         adata.X         [0m[35m [0m|                             

|[94m [0m[94m   batch    [0m[94m [0m|[35m [0m[35madata.obs['_scvi_batch'] [0m[35m [0m|                             

|[94m [0m[94m   labels   [0m[94m [0m|[35m [0m[35madata.obs['_scvi_labels'][0m[35m [0m|                             

model_parent_module: scvi.model                                                                                    

data_is_minified: False                                                                                            

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                  Training data                                                  ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

This is an optional link to where the training data is stored if it is too large                                   

to host on the huggingface Model hub.                                                                              


Training data url: N/A                                                                                             

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                  Training code                                                  ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

This is an optional link to the code used to train the model.                                                      

Training code url: N/A                                                                                             

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                   References                                                    ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

None.
```

Example 20 (unknown):
```unknown
hmo.push_to_huggingface_hub(
    repo_name=repo_name, repo_token=repo_token, repo_create=True
)
```

Example 21 (unknown):
```unknown
repo_create
```

Example 22 (python):
```python
model.adata
```

---

## scvi.model.base.BaseModelClass — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.BaseModelClass.html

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

Example 2 (python):
```python
BaseModelClass.adata
```

Example 3 (python):
```python
BaseModelClass.adata_manager
```

Example 4 (unknown):
```unknown
BaseModelClass.device
```

Example 5 (unknown):
```unknown
BaseModelClass.get_normalized_function_name
```

Example 6 (unknown):
```unknown
BaseModelClass.history
```

Example 7 (unknown):
```unknown
BaseModelClass.is_trained
```

Example 8 (unknown):
```unknown
BaseModelClass.registry
```

Example 9 (unknown):
```unknown
BaseModelClass.summary_string
```

Example 10 (unknown):
```unknown
BaseModelClass.test_indices
```

Example 11 (unknown):
```unknown
BaseModelClass.train_indices
```

Example 12 (unknown):
```unknown
BaseModelClass.validation_indices
```

Example 13 (unknown):
```unknown
BaseModelClass.convert_legacy_save()
```

Example 14 (unknown):
```unknown
BaseModelClass.data_registry()
```

Example 15 (unknown):
```unknown
BaseModelClass.deregister_manager()
```

Example 16 (unknown):
```unknown
BaseModelClass.get_anndata_manager()
```

Example 17 (unknown):
```unknown
BaseModelClass.get_from_registry()
```

Example 18 (unknown):
```unknown
BaseModelClass.get_normalized_expression()
```

Example 19 (unknown):
```unknown
BaseModelClass.get_setup_arg()
```

Example 20 (unknown):
```unknown
BaseModelClass.get_state_registry()
```

Example 21 (unknown):
```unknown
BaseModelClass.get_var_names()
```

Example 22 (unknown):
```unknown
BaseModelClass.load()
```

Example 23 (unknown):
```unknown
BaseModelClass.load_registry()
```

Example 24 (unknown):
```unknown
BaseModelClass.register_manager()
```

Example 25 (unknown):
```unknown
BaseModelClass.save()
```

Example 26 (unknown):
```unknown
BaseModelClass.setup_anndata()
```

Example 27 (unknown):
```unknown
BaseModelClass.to_device()
```

Example 28 (unknown):
```unknown
BaseModelClass.train()
```

Example 29 (unknown):
```unknown
BaseModelClass.transfer_fields()
```

Example 30 (unknown):
```unknown
BaseModelClass.update_setup_method_args()
```

Example 31 (unknown):
```unknown
BaseModelClass.view_anndata_setup()
```

Example 32 (unknown):
```unknown
BaseModelClass.view_registry()
```

Example 33 (unknown):
```unknown
BaseModelClass.view_setup_args()
```

Example 34 (unknown):
```unknown
BaseModelClass.view_setup_method_args()
```

Example 35 (python):
```python
adata_manager
```

Example 36 (unknown):
```unknown
get_normalized_function_name
```

Example 37 (unknown):
```unknown
summary_string
```

Example 38 (unknown):
```unknown
test_indices
```

Example 39 (unknown):
```unknown
train_indices
```

Example 40 (unknown):
```unknown
validation_indices
```

Example 41 (unknown):
```unknown
convert_legacy_save
```

Example 42 (unknown):
```unknown
data_registry
```

Example 43 (unknown):
```unknown
deregister_manager
```

Example 44 (unknown):
```unknown
AnnDataManager
```

Example 45 (unknown):
```unknown
get_anndata_manager
```

Example 46 (unknown):
```unknown
AnnDataManager
```

Example 47 (unknown):
```unknown
get_from_registry
```

Example 48 (unknown):
```unknown
get_normalized_expression
```

Example 49 (unknown):
```unknown
get_setup_arg
```

Example 50 (unknown):
```unknown
get_state_registry
```

Example 51 (unknown):
```unknown
get_var_names
```

Example 52 (unknown):
```unknown
load_registry
```

Example 53 (unknown):
```unknown
register_manager
```

Example 54 (unknown):
```unknown
AnnDataManager
```

Example 55 (unknown):
```unknown
setup_anndata
```

Example 56 (unknown):
```unknown
transfer_fields
```

Example 57 (unknown):
```unknown
update_setup_method_args
```

Example 58 (unknown):
```unknown
view_anndata_setup
```

Example 59 (unknown):
```unknown
view_registry
```

Example 60 (unknown):
```unknown
view_setup_args
```

Example 61 (unknown):
```unknown
view_setup_method_args
```

Example 62 (unknown):
```unknown
output_dir_path
```

Example 63 (unknown):
```unknown
self.data_registry
```

Example 64 (unknown):
```unknown
AnnDataManager
```

Example 65 (unknown):
```unknown
AnnDataManager
```

Example 66 (unknown):
```unknown
AnnDataManager
```

Example 67 (unknown):
```unknown
AnnDataManager
```

Example 68 (unknown):
```unknown
AnnDataManager
```

Example 69 (unknown):
```unknown
self._validate_anndata
```

Example 70 (unknown):
```unknown
LightningDataModule
```

Example 71 (unknown):
```unknown
EXPERIMENTAL
```

Example 72 (unknown):
```unknown
LightningDataModule
```

Example 73 (unknown):
```unknown
DataSplitter
```

Example 74 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 75 (unknown):
```unknown
AnnDataManager
```

Example 76 (unknown):
```unknown
AnnDataManager
```

Example 77 (unknown):
```unknown
setup_anndata()
```

Example 78 (unknown):
```unknown
AnnDataManager
```

Example 79 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 80 (unknown):
```unknown
AnnDataManager
```

Example 81 (unknown):
```unknown
AnnDataManager
```

Example 82 (unknown):
```unknown
LightningDataModule
```

Example 83 (unknown):
```unknown
EXPERIMENTAL
```

Example 84 (unknown):
```unknown
LightningDataModule
```

Example 85 (unknown):
```unknown
DataSplitter
```

Example 86 (unknown):
```unknown
register_manager()
```

Example 87 (unknown):
```unknown
AnnDataManager
```

Example 88 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 89 (unknown):
```unknown
setup_anndata
```

Example 90 (unknown):
```unknown
transfer_fields()
```

Example 91 (unknown):
```unknown
BaseModelClass
```

Example 92 (python):
```python
BaseModelClass.adata
```

Example 93 (python):
```python
BaseModelClass.adata_manager
```

Example 94 (unknown):
```unknown
BaseModelClass.device
```

Example 95 (unknown):
```unknown
BaseModelClass.get_normalized_function_name
```

Example 96 (unknown):
```unknown
BaseModelClass.history
```

Example 97 (unknown):
```unknown
BaseModelClass.is_trained
```

Example 98 (unknown):
```unknown
BaseModelClass.registry
```

Example 99 (unknown):
```unknown
BaseModelClass.summary_string
```

Example 100 (unknown):
```unknown
BaseModelClass.test_indices
```

Example 101 (unknown):
```unknown
BaseModelClass.train_indices
```

Example 102 (unknown):
```unknown
BaseModelClass.validation_indices
```

Example 103 (unknown):
```unknown
BaseModelClass.convert_legacy_save()
```

Example 104 (unknown):
```unknown
BaseModelClass.data_registry()
```

Example 105 (unknown):
```unknown
BaseModelClass.deregister_manager()
```

Example 106 (unknown):
```unknown
BaseModelClass.get_anndata_manager()
```

Example 107 (unknown):
```unknown
BaseModelClass.get_from_registry()
```

Example 108 (unknown):
```unknown
BaseModelClass.get_normalized_expression()
```

Example 109 (unknown):
```unknown
BaseModelClass.get_setup_arg()
```

Example 110 (unknown):
```unknown
BaseModelClass.get_state_registry()
```

Example 111 (unknown):
```unknown
BaseModelClass.get_var_names()
```

Example 112 (unknown):
```unknown
BaseModelClass.load()
```

Example 113 (unknown):
```unknown
BaseModelClass.load_registry()
```

Example 114 (unknown):
```unknown
BaseModelClass.register_manager()
```

Example 115 (unknown):
```unknown
BaseModelClass.save()
```

Example 116 (unknown):
```unknown
BaseModelClass.setup_anndata()
```

Example 117 (unknown):
```unknown
BaseModelClass.to_device()
```

Example 118 (unknown):
```unknown
BaseModelClass.train()
```

Example 119 (unknown):
```unknown
BaseModelClass.transfer_fields()
```

Example 120 (unknown):
```unknown
BaseModelClass.update_setup_method_args()
```

Example 121 (unknown):
```unknown
BaseModelClass.view_anndata_setup()
```

Example 122 (unknown):
```unknown
BaseModelClass.view_registry()
```

Example 123 (unknown):
```unknown
BaseModelClass.view_setup_args()
```

Example 124 (unknown):
```unknown
BaseModelClass.view_setup_method_args()
```

---

## CITE-seq reference mapping with totalVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/multimodal/totalVI_reference_mapping.html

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
  - Query cell type prediction#
  - Evaluate label transfer#
  - Use reference UMAP#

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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.1.0
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (unknown):
```unknown
mask_protein_batches=5
```

Example 8 (python):
```python
adata = scvi.data.pbmc_seurat_v4_cite_seq(
    save_path=save_dir.name,
    mask_protein_batches=5,
)
```

Example 9 (python):
```python
adata.layers["counts"] = adata.X.copy()
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata
```

Example 10 (python):
```python
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=4000,
    flavor="seurat_v3",
    batch_key="orig.ident",
    subset=True,
    layer="counts",
)
adata
```

Example 11 (unknown):
```unknown
AnnData object with n_obs × n_vars = 152094 × 4000
    obs: 'nCount_ADT', 'nFeature_ADT', 'nCount_RNA', 'nFeature_RNA', 'orig.ident', 'lane', 'donor', 'time', 'celltype.l1', 'celltype.l2', 'celltype.l3', 'Phase', 'nCount_SCT', 'nFeature_SCT', 'X_index', 'total_counts', 'total_counts_mt', 'pct_counts_mt', 'Protein log library size', 'Number proteins detected', 'RNA log library size'
    var: 'mt', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'log1p', 'hvg'
    obsm: 'protein_counts'
    layers: 'counts'
```

Example 12 (python):
```python
TOTALVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="orig.ident",
    protein_expression_obsm_key="protein_counts",
)
```

Example 13 (python):
```python
INFO     Using column names from columns of adata.obsm['protein_counts']
INFO     Found batches with missing protein expression
```

Example 14 (python):
```python
# arches_params = dict(
#     use_layer_norm="both",
#     use_batch_norm="none",
#     n_layers_decoder=2,
#     n_layers_encoder=2,
# )

# model = TOTALVI(adata, **arches_params)
# model.train(max_epochs=250)

# model_dir = os.path.join(save_dir.name, "seurat_reference_model")
# model.save(model_dir, overwrite=True)
```

Example 15 (python):
```python
def download_model(save_path: str, fname: str = "legacy_seurat_reference_model"):
    """Download the pre-trained model."""
    paths = pooch.retrieve(
        url="https://figshare.com/ndownloader/files/30929902",
        known_hash="422706d6af4ec6b3b91f547d7e8c97812b86a548e0d19b1d85d9cfed686a5130",
        fname=fname,
        path=save_path,
        processor=pooch.Unzip(),
    )
    paths.sort()
    return str(Path(paths[0]).parent)
```

Example 16 (python):
```python
legacy_model_dir = download_model(save_dir.name)
model_dir = os.path.join(save_dir.name, "seurat_reference_model")
TOTALVI.convert_legacy_save(legacy_model_dir, model_dir)

model = TOTALVI.load(model_dir, adata=adata)
```

Example 17 (unknown):
```unknown
INFO     File /tmp/tmpkyrakh_v/seurat_reference_model/model.pt already downloaded
INFO     Found batches with missing protein expression
INFO     Computing empirical prior initialization for protein background.
```

Example 18 (unknown):
```unknown
model.view_anndata_setup()
```

Example 19 (unknown):
```unknown
Anndata setup with scvi-tools version 1.1.0.
```

Example 20 (unknown):
```unknown
Setup via `TOTALVI.setup_anndata` with arguments:
```

Example 21 (unknown):
```unknown
{
│   'protein_expression_obsm_key': 'protein_counts',
│   'protein_names_uns_key': '_protein_names',
│   'batch_key': 'orig.ident',
│   'layer': 'counts',
│   'size_factor_key': None,
│   'categorical_covariate_keys': None,
│   'continuous_covariate_keys': None
}
```

Example 22 (unknown):
```unknown
Summary Statistics          
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┓
┃     Summary Stat Key     ┃ Value  ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━┩
│         n_batch          │   24   │
│         n_cells          │ 152094 │
│ n_extra_categorical_covs │   0    │
│ n_extra_continuous_covs  │   0    │
│         n_labels         │   1    │
│        n_proteins        │  217   │
│          n_vars          │  4000  │
└──────────────────────────┴────────┘
```

Example 23 (python):
```python
Data Registry                 
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃     scvi-tools Location      ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│      X       │    adata.layers['counts']    │
│    batch     │   adata.obs['_scvi_batch']   │
│    labels    │  adata.obs['_scvi_labels']   │
│   proteins   │ adata.obsm['protein_counts'] │
└──────────────┴──────────────────────────────┘
```

Example 24 (python):
```python
labels State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃      Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_labels'] │     0      │          0          │
└───────────────────────────┴────────────┴─────────────────────┘
```

Example 25 (python):
```python
batch State Registry                     
┏━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃     Source Location     ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['orig.ident'] │    P1_0    │          0          │
│                         │    P1_3    │          1          │
│                         │    P1_7    │          2          │
│                         │    P2_0    │          3          │
│                         │    P2_3    │          4          │
│                         │    P2_7    │          5          │
│                         │    P3_0    │          6          │
│                         │    P3_3    │          7          │
│                         │    P3_7    │          8          │
│                         │    P4_0    │          9          │
│                         │    P4_3    │         10          │
│                         │    P4_7    │         11          │
│                         │    P5_0    │         12          │
│                         │    P5_3    │         13          │
│                         │    P5_7    │         14          │
│                         │    P6_0    │         15          │
│                         │    P6_3    │         16          │
│                         │    P6_7    │         17          │
│                         │    P7_0    │         18          │
│                         │    P7_3    │         19          │
│                         │    P7_7    │         20          │
│                         │    P8_0    │         21          │
│                         │    P8_3    │         22          │
│                         │    P8_7    │         23          │
└─────────────────────────┴────────────┴─────────────────────┘
```

Example 26 (python):
```python
plt.plot(model.history["elbo_train"].iloc[10:], label="train")
plt.plot(model.history["elbo_validation"].iloc[10:], label="validation")
plt.title("Negative ELBO over training epochs")
plt.legend()
```

Example 27 (python):
```python
<matplotlib.legend.Legend at 0x7f1ff9e52ad0>
```

Example 28 (python):
```python
TOTALVI_LATENT_KEY = "X_totalvi"

adata.obsm[TOTALVI_LATENT_KEY] = model.get_latent_representation()
```

Example 29 (python):
```python
y_train = adata.obs["celltype.l2"].astype("category").cat.codes.to_numpy()
X_train = adata.obsm[TOTALVI_LATENT_KEY]
clf = RandomForestClassifier(
    random_state=1,
    class_weight="balanced_subsample",
    verbose=1,
    n_jobs=-1,
)
clf.fit(X_train, y_train)

model.latent_space_classifer_ = clf
```

Example 30 (python):
```python
TOTALVI_UMAP_KEY = "X_umap"

X = adata.obsm[TOTALVI_LATENT_KEY]
trans = umap.UMAP(
    n_neighbors=10,
    random_state=42,
    min_dist=0.4,
)
adata.obsm[TOTALVI_UMAP_KEY] = trans.fit_transform(X)

model.umap_op_ = trans
```

Example 31 (python):
```python
sc.pl.umap(
    adata,
    color=["celltype.l2", "orig.ident"],
    frameon=False,
    ncols=1,
)
```

Example 32 (python):
```python
query_path = os.path.join(save_dir.name, "covid_cite.h5ad")

query = sc.read(query_path, backup_url="https://ndownloader.figshare.com/files/27458837")
```

Example 33 (python):
```python
query.obs["doublet_scores"] = 0
query.obs["predicted_doublets"] = True
for s in np.unique(query.obs["set"]):
    mask = query.obs["set"] == s
    counts_matrix = query[mask].X.copy()
    scrub = scr.Scrublet(counts_matrix)
    doublet_scores, predicted_doublets = scrub.scrub_doublets()
    query.obs["doublet_scores"].iloc[mask] = doublet_scores
    query.obs["predicted_doublets"].iloc[mask] = predicted_doublets
```

Example 34 (javascript):
```javascript
Preprocessing...
Simulating doublets...
Embedding transcriptomes using PCA...
Calculating doublet scores...
Automatically set threshold at doublet score = 0.37
Detected doublet rate = 3.6%
Estimated detectable doublet fraction = 40.3%
Overall doublet rate:
	Expected   = 10.0%
	Estimated  = 8.9%
Elapsed time: 33.0 seconds
Preprocessing...
Simulating doublets...
Embedding transcriptomes using PCA...
Calculating doublet scores...
Automatically set threshold at doublet score = 0.25
Detected doublet rate = 6.2%
Estimated detectable doublet fraction = 56.4%
Overall doublet rate:
	Expected   = 10.0%
	Estimated  = 11.0%
Elapsed time: 35.9 seconds
```

Example 35 (python):
```python
query.layers["counts"] = query.X.copy()
sc.pp.normalize_total(query, target_sum=1e4)
sc.pp.log1p(query)
query.raw = query
# subset to reference vars
query = query[:, adata.var_names].copy()

query.obsm["protein_counts"] = query.obsm["pro_exp"].copy()
query.obs["celltype.l2"] = "Unknown"
query.obs["orig.ident"] = query.obs["set"]
query.obsm["X_umap"] = query.obs[["UMAP1", "UMAP2"]].values

# reorganize query proteins, missing proteins become all 0
for p in adata.obsm["protein_counts"].columns:
    if p not in query.obsm["protein_counts"].columns:
        query.obsm["protein_counts"][p] = 0.0
# ensure columns are in same order
query.obsm["protein_counts"] = query.obsm["protein_counts"].loc[
    :, adata.obsm["protein_counts"].columns
]
```

Example 36 (python):
```python
adata.obs["dataset_name"] = "Reference"
query.obs["dataset_name"] = "Query"
```

Example 37 (unknown):
```unknown
query_model = TOTALVI.load_query_data(query, model)
query_model.train(
    max_epochs=150,
    plan_kwargs={"weight_decay": 0.0, "scale_adversarial_loss": 0.0},
)
```

Example 38 (unknown):
```unknown
TOTALVI_QUERY_LATENT_KEY = "X_totalvi_scarches"

query.obsm[TOTALVI_QUERY_LATENT_KEY] = query_model.get_latent_representation(query)
```

Example 39 (python):
```python
# predict cell types of query
predictions = query_model.latent_space_classifer_.predict(query.obsm[TOTALVI_QUERY_LATENT_KEY])
categories = adata.obs["celltype.l2"].astype("category").cat.categories
cat_preds = [categories[i] for i in predictions]
query.obs["celltype.l2"] = cat_preds
query.obs["predicted_l2_scarches"] = cat_preds
```

Example 40 (unknown):
```unknown
"final_clust_review"
```

Example 41 (python):
```python
sc.pl.umap(
    query,
    color=["celltype.l2", "final_clust_review"],
    frameon=False,
    ncols=1,
)
```

Example 42 (unknown):
```unknown
TOTALVI_UMAP_PROJECT_KEY = "X_umap_project"

query.obsm[TOTALVI_UMAP_PROJECT_KEY] = query_model.umap_op_.transform(
    query.obsm[TOTALVI_QUERY_LATENT_KEY]
)
```

Example 43 (python):
```python
sc.pl.embedding(
    query,
    TOTALVI_UMAP_PROJECT_KEY,
    color=["celltype.l2", "final_clust_review"],
    frameon=False,
    ncols=1,
)
```

Example 44 (python):
```python
umap_adata = sc.AnnData(
    np.concatenate(
        [
            query.obsm["X_umap_project"],
            adata.obsm["X_umap"],
        ],
        axis=0,
    )
)
umap_adata.obs["celltype"] = np.concatenate(
    [query.obs["celltype.l2"].values, adata.obs["celltype.l2"].values]
)
umap_adata.obs["dataset"] = np.concatenate(
    [query.shape[0] * ["query"], adata.shape[0] * ["reference"]]
)
umap_adata.obsm["X_umap"] = umap_adata.X
```

Example 45 (python):
```python
inds = np.random.permutation(np.arange(umap_adata.shape[0]))
sc.pl.umap(
    umap_adata[inds],
    color=["celltype", "dataset"],
    frameon=False,
    ncols=1,
)
```

---

## Train a scVI model using Anncollection dataloader wrapper — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/custom_dl/ann_collection.html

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

Example 3 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 5 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 6 (python):
```python
# the data is from this scvi reproducibility notebook
# https://yoseflab.github.io/scvi-tools-reproducibility/scarches_totalvi_seurat_data/
if Path("./pbmc_seurat_v4.h5ad").exists() and Path("./covid_cite.h5ad").exists():
    print("Data already downloaded")
else:
    gdown.download(
        url="https://drive.google.com/uc?id=1X5N9rOaIqiGxZRyr1fyZ6NpDPeATXoaC",
        output="pbmc_seurat_v4.h5ad",
        quiet=False,
    )
    gdown.download(
        url="https://drive.google.com/uc?id=1JgaXNwNeoEqX7zJL-jJD3cfXDGurMrq9",
        output="covid_cite.h5ad",
        quiet=False,
    )
```

Example 7 (unknown):
```unknown
Data already downloaded
```

Example 8 (python):
```python
covid = sc.read("covid_cite.h5ad")
pbmc = sc.read("pbmc_seurat_v4.h5ad")
```

Example 9 (unknown):
```unknown
pbmc.obs["dataset"] = "pbmc"
```

Example 10 (unknown):
```unknown
covid.obs["dataset"] = "covid"
```

Example 11 (python):
```python
# take annotations from the `pbmc` dataset and leave annotations in `covid` as an Unknown (test)
covid.obs["celltype.l1"] = "Unknown"
```

Example 12 (unknown):
```unknown
covid = covid[:, list(pbmc.var.index)]
```

Example 13 (unknown):
```unknown
# create a fake counts layer to test training
covid.layers["test"] = covid.X.copy()
pbmc.layers["test"] = pbmc.X.copy()
covid.raw = covid
pbmc.raw = pbmc
```

Example 14 (unknown):
```unknown
AnnData object with n_obs × n_vars = 57669 × 20729
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'RNA_snn_res.0.4', 'seurat_clusters', 'set', 'Resp', 'disease', 'subj_code', 'covidpt_orhealth', 'mito', 'ncount', 'nfeat', 'bust_21', 'og_clust', 'severmod_other', 'og_clusts', 'nCount_ADT', 'nFeature_ADT', 'UMAP1', 'UMAP2', 'final_clust', 'final_clust_v2', 'new_pt_id', 'Resp_og', 'final_clust_withnum', 'final_clust_review', 'Age', 'Gender', 'Gender_num', 'dataset', 'celltype.l1'
    obsm: 'pro_exp'
    layers: 'test'
```

Example 15 (unknown):
```unknown
AnnData object with n_obs × n_vars = 161764 × 20729
    obs: 'nCount_ADT', 'nFeature_ADT', 'nCount_RNA', 'nFeature_RNA', 'orig.ident', 'lane', 'donor', 'time', 'celltype.l1', 'celltype.l2', 'celltype.l3', 'Phase', 'nCount_SCT', 'nFeature_SCT', 'X_index', 'dataset'
    obsm: 'protein_counts'
    layers: 'test'
```

Example 16 (python):
```python
# create an AnnCollection on a subset of the data
# we're subsetting purely for speed
adata = AnnCollection(
    [covid, pbmc],
    join_vars="inner",
    join_obs="inner",
    label="dataset",
)
adata
```

Example 17 (python):
```python
AnnCollection object with n_obs × n_vars = 219433 × 20729
  constructed from 2 AnnData objects
    view of layers: 'test'
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
```

Example 18 (python):
```python
collection_adapter = CollectionAdapter(adata)
collection_adapter
```

Example 19 (python):
```python
Adapter for:
AnnCollection object with n_obs × n_vars = 219433 × 20729
  constructed from 2 AnnData objects
    view of layers: 'test'
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
```

Example 20 (python):
```python
collection_adapter.adatas[0].X
```

Example 21 (unknown):
```unknown
<Compressed Sparse Row sparse matrix of dtype 'float32'
	with 119919378 stored elements and shape (57669, 20729)>
```

Example 22 (python):
```python
# have an object of 2 adatas from the collection concatenated together
adatas = anndata.concat([collection_adapter.adatas[0], collection_adapter.adatas[1]])
```

Example 23 (python):
```python
sc.pp.filter_genes(adatas, min_counts=3)
```

Example 24 (python):
```python
sc.pp.normalize_total(adatas, target_sum=1e4)
sc.pp.log1p(adatas)
```

Example 25 (python):
```python
sc.pp.highly_variable_genes(
    adatas,
    n_top_genes=1000,
    subset=True,
    layer="test",
    flavor="seurat_v3",
    batch_key="dataset",
)
```

Example 26 (unknown):
```unknown
AnnData object with n_obs × n_vars = 219433 × 1000
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
    var: 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'log1p', 'hvg'
    layers: 'test'
```

Example 27 (python):
```python
adatas[adatas.obs.dataset == "covid"]
```

Example 28 (unknown):
```unknown
View of AnnData object with n_obs × n_vars = 57669 × 1000
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
    var: 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'log1p', 'hvg'
    layers: 'test'
```

Example 29 (python):
```python
adatas[adatas.obs.dataset == "pbmc"].write("pbmc_subset.h5ad")
```

Example 30 (python):
```python
adatas[adatas.obs.dataset == "covid"].write("covid_subset.h5ad")
```

Example 31 (python):
```python
# we load the adataq in backed disk mode
covid_subset = sc.read("covid_subset.h5ad", backed="r")
pbmc_subset = sc.read("pbmc_subset.h5ad", backed="r")
```

Example 32 (python):
```python
# create an AnnCollection on a subset of the adata's
adata = AnnCollection(
    [covid_subset, pbmc_subset],
    join_vars="inner",
    join_obs="inner",
    label="dataset",
)
print(adata)
```

Example 33 (python):
```python
AnnCollection object with n_obs × n_vars = 219433 × 1000
  constructed from 2 AnnData objects
    view of layers: 'test'
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
```

Example 34 (python):
```python
collection_adapter = CollectionAdapter(adata)
collection_adapter
```

Example 35 (python):
```python
Adapter for:
AnnCollection object with n_obs × n_vars = 219433 × 1000
  constructed from 2 AnnData objects
    view of layers: 'test'
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
```

Example 36 (unknown):
```unknown
sp.issparse(collection_adapter.layers["test"])
```

Example 37 (unknown):
```unknown
scvi.model.SCANVI.setup_anndata(
    collection_adapter,
    layer="test",
    batch_key="dataset",
    labels_key="celltype.l1",
    unlabeled_category="Unknown",
)
```

Example 38 (unknown):
```unknown
model = scvi.model.SCANVI(collection_adapter, n_latent=10)
```

Example 39 (unknown):
```unknown
# we're only training for a few epochs to show it works
model.train(max_epochs=25, early_stopping=True)
```

Example 40 (unknown):
```unknown
INFO     Training for 5 epochs.
```

Example 41 (python):
```python
SCANVI_LATENT_KEY = "X_scanVI"
latent = model.get_latent_representation()
latent.shape
```

Example 42 (unknown):
```unknown
(219433, 10)
```

Example 43 (python):
```python
adatas.obsm[SCANVI_LATENT_KEY] = latent
```

Example 44 (unknown):
```unknown
predictions = model.predict(collection_adapter)
```

Example 45 (python):
```python
adatas.obs["predictions_scanvi"] = predictions
```

Example 46 (python):
```python
adata.obs["predictions_scanvi"] = predictions
```

Example 47 (unknown):
```unknown
collection_adapter.obs["predictions_scanvi"] = predictions
```

Example 48 (python):
```python
# run PCA then generate UMAP plots
sc.tl.pca(adatas)
sc.pp.neighbors(adatas, n_pcs=30, n_neighbors=20)
sc.tl.umap(adatas, min_dist=0.3)
```

Example 49 (python):
```python
sc.pl.umap(
    adatas,
    color=["predictions_scanvi", "dataset"],
    frameon=False,
)
```

Example 50 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adatas, use_rep=SCANVI_LATENT_KEY)
sc.tl.umap(adatas, min_dist=0.3)
```

Example 51 (python):
```python
sc.pl.umap(
    adatas,
    color=["predictions_scanvi", "dataset"],
    frameon=False,
)
```

Example 52 (python):
```python
# neighbors were already computed using scVI
SCVI_CLUSTERS_KEY = "leiden_scVI"
sc.tl.leiden(adatas, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)
```

Example 53 (python):
```python
sc.pl.umap(
    adatas,
    color=[SCVI_CLUSTERS_KEY],
    frameon=False,
)
```

Example 54 (python):
```python
df = adatas.obs.groupby(["celltype.l1", "predictions_scanvi"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 55 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 56 (python):
```python
pd.crosstab(adatas.obs["celltype.l1"], adatas.obs["predictions_scanvi"])
```

Example 57 (python):
```python
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adatas[list(np.random.choice(np.arange(adatas.n_obs), size=10000, replace=False)), :],
    batch_key="dataset",
    label_key="predictions_scanvi",
    embedding_obsm_keys=["X_pca", "X_scanVI"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 58 (unknown):
```unknown
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
```

Example 59 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 60 (unknown):
```unknown
<plottable.table.Table at 0x7bd284b92990>
```

Example 61 (python):
```python
model.save("model_scanvi_anncollection", save_anndata=False, overwrite=True)

# Load model again
loaded_model = scvi.model.SCANVI.load("model_scanvi_anncollection", adata=collection_adapter)
loaded_model
```

Example 62 (unknown):
```unknown
INFO     File model_scanvi_anncollection/model.pt already downloaded
```

Example 63 (python):
```python
ScanVI Model with the following params: 
unlabeled_category: Unknown, n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, 
gene_likelihood: zinb
Training status: Trained
Model's adata is minified?: False
```

Example 64 (unknown):
```unknown
# We can continue training the loaded model
loaded_model.train(max_epochs=1)
```

Example 65 (unknown):
```unknown
INFO     Training for 1 epochs.
```

Example 66 (unknown):
```unknown
# loaded_model.registry
```

---

## Querying the Human Lung Cell Atlas — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/hub/query_hlca_knn.html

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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.2.1
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
hubmodel = HubModel.pull_from_huggingface_hub(
    "scvi-tools/human-lung-cell-atlas-scanvi", cache_dir=save_dir.name
)
adata = hubmodel.adata
model = hubmodel.model
```

Example 8 (python):
```python
INFO     Reading adata...                                                                                          
INFO     Loading model...                                                                                          
INFO     File                                                                                                      
         /tmp/tmpd0b597to/models--scvi-tools--human-lung-cell-atlas-scanvi/snapshots/dcb6d4947c81824af166b645fa4024
         4d0cb7ea6c/model.pt already downloaded
```

Example 9 (python):
```python
AnnData object with n_obs × n_vars = 584944 × 2000
    obs: 'suspension_type', 'donor_id', 'is_primary_data', 'assay_ontology_term_id', 'cell_type_ontology_term_id', 'development_stage_ontology_term_id', 'disease_ontology_term_id', 'self_reported_ethnicity_ontology_term_id', 'tissue_ontology_term_id', 'organism_ontology_term_id', 'sex_ontology_term_id', 'BMI', 'age_or_mean_of_age_range', 'age_range', 'anatomical_region_ccf_score', 'ann_coarse_for_GWAS_and_modeling', 'ann_finest_level', 'ann_level_1', 'ann_level_2', 'ann_level_3', 'ann_level_4', 'ann_level_5', 'cause_of_death', 'dataset', 'entropy_dataset_leiden_3', 'entropy_original_ann_level_1_leiden_3', 'entropy_original_ann_level_2_clean_leiden_3', 'entropy_original_ann_level_3_clean_leiden_3', 'entropy_subject_ID_leiden_3', 'fresh_or_frozen', 'leiden_1', 'leiden_2', 'leiden_3', 'leiden_4', 'leiden_5', 'log10_total_counts', 'lung_condition', 'mixed_ancestry', 'n_genes_detected', 'original_ann_highest_res', 'original_ann_level_1', 'original_ann_level_2', 'original_ann_level_3', 'original_ann_level_4', 'original_ann_level_5', 'original_ann_nonharmonized', 'reannotation_type', 'reference_genome', 'sample', 'scanvi_label', 'sequencing_platform', 'size_factors', 'smoking_status', 'study', 'subject_type', 'tissue_dissociation_protocol', 'tissue_level_2', 'tissue_level_3', 'tissue_sampling_method', 'tissue_type', 'cell_type', 'assay', 'disease', 'organism', 'sex', 'tissue', 'self_reported_ethnicity', 'development_stage', 'observation_joinid', '_scvi_batch', '_scvi_labels', 'cv_cell', 'observed_lib_size'
    var: 'feature_name', 'feature_length', 'cv_gene'
    uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
    obsm: 'X_scanvi_emb', 'X_umap', 'scanvi_latent_qzm', 'scanvi_latent_qzv'
    varm: 'lfc_model', 'lfc_raw'
    obsp: 'connectivities', 'distances'
```

Example 10 (python):
```python
ScanVI Model with the following params: 
unlabeled_category: unlabeled, n_hidden: 128, n_latent: 30, n_layers: 2, dropout_rate: 0.1, dispersion: gene, 
gene_likelihood: nb
Training status: Trained
Model's adata is minified?: True
```

Example 11 (unknown):
```unknown
model.view_anndata_setup()
```

Example 12 (unknown):
```unknown
Anndata setup with scvi-tools version 1.2.1.
```

Example 13 (unknown):
```unknown
Setup via `SCANVI.setup_anndata` with arguments:
```

Example 14 (unknown):
```unknown
{
│   'labels_key': 'scanvi_label',
│   'unlabeled_category': 'unlabeled',
│   'layer': None,
│   'batch_key': 'dataset',
│   'size_factor_key': None,
│   'categorical_covariate_keys': None,
│   'continuous_covariate_keys': None,
│   'use_minified': True
}
```

Example 15 (unknown):
```unknown
Summary Statistics          
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┓
┃     Summary Stat Key     ┃ Value  ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━┩
│         n_batch          │   14   │
│         n_cells          │ 584944 │
│ n_extra_categorical_covs │   0    │
│ n_extra_continuous_covs  │   0    │
│         n_labels         │   29   │
│       n_latent_qzm       │   30   │
│       n_latent_qzv       │   30   │
│          n_vars          │  2000  │
└──────────────────────────┴────────┘
```

Example 16 (python):
```python
Data Registry                        
┏━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃   Registry Key    ┃         scvi-tools Location          ┃
┡━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│         X         │               adata.X                │
│       batch       │       adata.obs['_scvi_batch']       │
│      labels       │      adata.obs['_scvi_labels']       │
│    latent_qzm     │   adata.obsm['scanvi_latent_qzm']    │
│    latent_qzv     │   adata.obsm['scanvi_latent_qzv']    │
│    minify_type    │ adata.uns['_scvi_adata_minify_type'] │
│ observed_lib_size │    adata.obs['observed_lib_size']    │
└───────────────────┴──────────────────────────────────────┘
```

Example 17 (python):
```python
batch State Registry                           
┏━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃   Source Location    ┃        Categories         ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['dataset'] │   Banovich_Kropski_2020   │          0          │
│                      │     Barbry_Leroy_2020     │          1          │
│                      │ Jain_Misharin_2021_10Xv1  │          2          │
│                      │ Jain_Misharin_2021_10Xv2  │          3          │
│                      │       Krasnow_2020        │          4          │
│                      │ Lafyatis_Rojas_2019_10Xv1 │          5          │
│                      │ Lafyatis_Rojas_2019_10Xv2 │          6          │
│                      │        Meyer_2019         │          7          │
│                      │       Misharin_2021       │          8          │
│                      │  Misharin_Budinger_2018   │          9          │
│                      │        Nawijn_2021        │         10          │
│                      │    Seibold_2020_10Xv2     │         11          │
│                      │    Seibold_2020_10Xv3     │         12          │
│                      │   Teichmann_Meyer_2019    │         13          │
└──────────────────────┴───────────────────────────┴─────────────────────┘
```

Example 18 (python):
```python
labels State Registry                            
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃      Source Location      ┃       Categories        ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['scanvi_label'] │           AT1           │          0          │
│                           │           AT2           │          1          │
│                           │       Arterial EC       │          2          │
│                           │     B cell lineage      │          3          │
│                           │          Basal          │          4          │
│                           │   Bronchial Vessel 1    │          5          │
│                           │   Bronchial Vessel 2    │          6          │
│                           │        Capillary        │          7          │
│                           │        Ciliated         │          8          │
│                           │     Dendritic cells     │          9          │
│                           │   Fibroblast lineage    │         10          │
│                           │ KRT5- KRT17+ epithelial │         11          │
│                           │      Lymphatic EC       │         12          │
│                           │       Macrophages       │         13          │
│                           │       Mast cells        │         14          │
│                           │     Megakaryocytes      │         15          │
│                           │       Mesothelium       │         16          │
│                           │        Monocytes        │         17          │
│                           │      Neutrophilic       │         18          │
│                           │      Non-T/B cells      │         19          │
│                           │   Proliferating cells   │         20          │
│                           │          Rare           │         21          │
│                           │        Secretory        │         22          │
│                           │      Smooth Muscle      │         23          │
│                           │        Squamous         │         24          │
│                           │  Submucosal Secretory   │         25          │
│                           │     T cell lineage      │         26          │
│                           │         Venous          │         27          │
│                           │        unlabeled        │         28          │
└───────────────────────────┴─────────────────────────┴─────────────────────┘
```

Example 19 (unknown):
```unknown
PyNNDescent
```

Example 20 (unknown):
```unknown
PyNNDescent
```

Example 21 (python):
```python
X_train = adata.obsm["scanvi_latent_qzm"]
ref_nn_index = pynndescent.NNDescent(X_train)
ref_nn_index.prepare()
```

Example 22 (unknown):
```unknown
query_data.obs["dataset"]
```

Example 23 (unknown):
```unknown
query_data.obs["scanvi_label"] = "unlabeled"
```

Example 24 (python):
```python
def download_data(save_path: str):
    """Download and cache the query data."""
    data_path = pooch.retrieve(
        url="https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM5230nnn/GSM5230027/suppl/GSM5230027_04-P103142-S149-R01_raw_feature_bc_matrix.h5.gz",
        known_hash="3b7f8318059d655ea774752b6d8b13381323f5018e9f3868ffc53674f94f537f",
        fname="query_data.h5.gz",
        path=save_path,
        processor=pooch.Decompress(),
        progressbar=True,
    )
    metadata_path = pooch.retrieve(
        url="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE171nnn/GSE171668/suppl/GSE171668_lung_metadata.csv.gz",
        known_hash="290b0ac86e85183e65eefb68670ad27fc5156866144d9ac6f2eb27f34e31e79e",
        fname="query_metadata.csv.gz",
        path=save_path,
        processor=pooch.Decompress(),
        progressbar=True,
    )
    return data_path, metadata_path
```

Example 25 (python):
```python
query_data_path, query_metadata_path = download_data(save_dir.name)

query_adata = sc.read_10x_h5(query_data_path)
query_metadata = pd.read_csv(query_metadata_path, index_col=0)
```

Example 26 (python):
```python
# clean up .var.index (gene names)
query_adata.var["gene_names"] = query_adata.var.index
query_adata.var.index = [idx.split("___")[-1] for idx in query_adata.var.gene_ids]
# clean up cell barcodes:
query_adata.obs.index = query_adata.obs.index.str.rstrip("-1")
# read in metadata (to select only cells of interest and remove empty drops)
# subset to cells from our sample
query_metadata = query_metadata.loc[query_metadata.donor == "D12_4", :].copy()
# clean up barcodes:
query_metadata.index = [idx.split("-")[-1] for idx in query_metadata.index]
# subset adata to cells in metadata:
query_adata = query_adata[query_metadata.index, :].copy()
# add dataset information:
query_adata.obs["dataset"] = "test_dataset_delorey_regev"
```

Example 27 (unknown):
```unknown
prepare_query_anndata
```

Example 28 (python):
```python
scvi.model.SCANVI.prepare_query_anndata(query_adata, model)
```

Example 29 (unknown):
```unknown
INFO     Found 99.65% reference vars in query data.
```

Example 30 (unknown):
```unknown
"scanvi_label"
```

Example 31 (python):
```python
query_adata.obs["scanvi_label"] = "unlabeled"
```

Example 32 (python):
```python
query_model = scvi.model.SCANVI.load_query_data(query_adata, model)
```

Example 33 (unknown):
```unknown
surgery_epochs = 500
train_kwargs_surgery = {
    "early_stopping": True,
    "early_stopping_monitor": "elbo_train",
    "early_stopping_patience": 10,
    "early_stopping_min_delta": 0.001,
    "plan_kwargs": {"weight_decay": 0.0},
}
```

Example 34 (unknown):
```unknown
query_model.train(max_epochs=surgery_epochs, **train_kwargs_surgery)
```

Example 35 (unknown):
```unknown
INFO     Training for 500 epochs.
Monitored metric elbo_train did not improve in the last 10 records. Best score: 513.520. Signaling Trainer to stop.
```

Example 36 (unknown):
```unknown
query_model_path = os.path.join(save_dir.name, "query_model")
query_model.save(query_model_path, overwrite=True)
```

Example 37 (python):
```python
query_emb = anndata.AnnData(query_model.get_latent_representation())
query_emb.obs_names = query_adata.obs_names
```

Example 38 (python):
```python
ref_neighbors, ref_distances = ref_nn_index.query(query_emb.X)

# convert distances to affinities
stds = np.std(ref_distances, axis=1)
stds = (2.0 / stds) ** 2
stds = stds.reshape(-1, 1)
ref_distances_tilda = np.exp(-np.true_divide(ref_distances, stds))
weights = ref_distances_tilda / np.sum(ref_distances_tilda, axis=1, keepdims=True)


@numba.njit
def weighted_prediction(weights, ref_cats):
    """Get highest weight category."""
    N = len(weights)
    predictions = np.zeros((N,), dtype=ref_cats.dtype)
    uncertainty = np.zeros((N,))
    for i in range(N):
        obs_weights = weights[i]
        obs_cats = ref_cats[i]
        best_prob = 0
        for c in np.unique(obs_cats):
            cand_prob = np.sum(obs_weights[obs_cats == c])
            if cand_prob > best_prob:
                best_prob = cand_prob
                predictions[i] = c
                uncertainty[i] = max(1 - best_prob, 0)

    return predictions, uncertainty


# for each annotation level, get prediction and uncertainty
label_keys = [f"ann_level_{i}" for i in range(1, 6)] + ["ann_finest_level"]
for l in label_keys:
    ref_cats = adata.obs[l].cat.codes.to_numpy()[ref_neighbors]
    p, u = weighted_prediction(weights, ref_cats)
    p = np.asarray(adata.obs[l].cat.categories)[p]
    query_emb.obs[l + "_pred"], query_emb.obs[l + "_uncertainty"] = p, u
```

Example 39 (python):
```python
uncertainty_threshold = 0.2
for l in label_keys:
    mask = query_emb.obs[l + "_uncertainty"] > 0.2
    print(f"{l}: {sum(mask) / len(mask)} unknown")
    query_emb.obs[l + "_pred"].loc[mask] = "Unknown"
```

Example 40 (unknown):
```unknown
ann_level_1: 0.004479283314669653 unknown
ann_level_2: 0.007838745800671893 unknown
ann_level_3: 0.07334826427771557 unknown
ann_level_4: 0.36114221724524076 unknown
ann_level_5: 0.009518477043673012 unknown
ann_finest_level: 0.38353863381858905 unknown
```

Example 41 (unknown):
```unknown
query_emb.obs["dataset"] = "test_dataset_delorey_regev"
```

Example 42 (python):
```python
ref_emb = anndata.AnnData(X_train, obs=adata.obs)
ref_emb
```

Example 43 (unknown):
```unknown
AnnData object with n_obs × n_vars = 584944 × 30
    obs: 'suspension_type', 'donor_id', 'is_primary_data', 'assay_ontology_term_id', 'cell_type_ontology_term_id', 'development_stage_ontology_term_id', 'disease_ontology_term_id', 'self_reported_ethnicity_ontology_term_id', 'tissue_ontology_term_id', 'organism_ontology_term_id', 'sex_ontology_term_id', 'BMI', 'age_or_mean_of_age_range', 'age_range', 'anatomical_region_ccf_score', 'ann_coarse_for_GWAS_and_modeling', 'ann_finest_level', 'ann_level_1', 'ann_level_2', 'ann_level_3', 'ann_level_4', 'ann_level_5', 'cause_of_death', 'dataset', 'entropy_dataset_leiden_3', 'entropy_original_ann_level_1_leiden_3', 'entropy_original_ann_level_2_clean_leiden_3', 'entropy_original_ann_level_3_clean_leiden_3', 'entropy_subject_ID_leiden_3', 'fresh_or_frozen', 'leiden_1', 'leiden_2', 'leiden_3', 'leiden_4', 'leiden_5', 'log10_total_counts', 'lung_condition', 'mixed_ancestry', 'n_genes_detected', 'original_ann_highest_res', 'original_ann_level_1', 'original_ann_level_2', 'original_ann_level_3', 'original_ann_level_4', 'original_ann_level_5', 'original_ann_nonharmonized', 'reannotation_type', 'reference_genome', 'sample', 'scanvi_label', 'sequencing_platform', 'size_factors', 'smoking_status', 'study', 'subject_type', 'tissue_dissociation_protocol', 'tissue_level_2', 'tissue_level_3', 'tissue_sampling_method', 'tissue_type', 'cell_type', 'assay', 'disease', 'organism', 'sex', 'tissue', 'self_reported_ethnicity', 'development_stage', 'observation_joinid', '_scvi_batch', '_scvi_labels', 'cv_cell', 'observed_lib_size'
```

Example 44 (unknown):
```unknown
AnnData object with n_obs × n_vars = 1786 × 30
    obs: 'ann_level_1_pred', 'ann_level_1_uncertainty', 'ann_level_2_pred', 'ann_level_2_uncertainty', 'ann_level_3_pred', 'ann_level_3_uncertainty', 'ann_level_4_pred', 'ann_level_4_uncertainty', 'ann_level_5_pred', 'ann_level_5_uncertainty', 'ann_finest_level_pred', 'ann_finest_level_uncertainty', 'dataset'
```

Example 45 (unknown):
```unknown
combined_emb = ref_emb.concatenate(query_emb)
```

Example 46 (unknown):
```unknown
LATENT_KEY = "X_scanVI"
combined_emb.obsm[LATENT_KEY] = combined_emb.X
```

Example 47 (python):
```python
sc.pp.neighbors(combined_emb, use_rep=LATENT_KEY)
sc.tl.umap(combined_emb, min_dist=0.3)
colors = [l + "_uncertainty" for l in label_keys]
sc.pl.umap(
    combined_emb,
    color=colors,
    ncols=2,
    frameon=False,
)
```

Example 48 (python):
```python
colors = [l + "_pred" for l in label_keys]
sc.pl.umap(
    combined_emb,
    color=colors,
    ncols=1,
    size=0.5,
    frameon=False,
)
```

Example 49 (python):
```python
sc.pl.umap(
    combined_emb,
    color="ann_finest_level",
    ncols=1,
    size=0.5,
    frameon=False,
)
```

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

Example 4 (python):
```python
# import inspect
# print(inspect.getsource(MRVI))
```

Example 5 (python):
```python
adata_path = os.path.join(save_dir.name, "haniffa_tutorial_subset.h5ad")

adata = sc.read(adata_path, backup_url="https://figshare.com/ndownloader/files/46017615")
sc.pp.highly_variable_genes(
    adata, n_top_genes=10000, inplace=True, subset=True, flavor="seurat_v3"
)
adata
```

Example 6 (unknown):
```unknown
AnnData object with n_obs × n_vars = 30000 × 10000
    obs: 'sample_id', 'n_genes', 'n_genes_by_counts', 'total_counts', 'total_counts_mt', 'pct_counts_mt', 'full_clustering', 'initial_clustering', 'Resample', 'Collection_Day', 'Sex', 'Age_interval', 'Swab_result', 'Status', 'Smoker', 'Status_on_day_collection', 'Status_on_day_collection_summary', 'Days_from_onset', 'Site', 'time_after_LPS', 'Worst_Clinical_Status', 'Outcome', 'patient_id', 'age_int'
    var: 'feature_types', 'n_cells', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
    uns: 'hvg'
```

Example 7 (unknown):
```unknown
initial_clustering
```

Example 8 (unknown):
```unknown
Days_from_onset
```

Example 9 (python):
```python
sample_key = "patient_id"  # target covariate
# batch_key="Site"  # nuisance variable identifier
MRVI.setup_anndata(adata, sample_key=sample_key, backend="torch")
```

Example 10 (python):
```python
model = MRVI(adata, backend="torch")
model.train(max_epochs=400)
```

Example 11 (python):
```python
plt.plot(model.history["elbo_validation"].iloc[5:])
plt.xlabel("Epoch")
plt.ylabel("Validation ELBO")
plt.show()
```

Example 12 (python):
```python
plt.plot(model.history["elbo_train"])
plt.xlabel("Epoch")
plt.ylabel("Training ELBO")
plt.show()
```

Example 13 (unknown):
```unknown
get_latent_representation
```

Example 14 (python):
```python
u = model.get_latent_representation()
adata.obsm["u"] = u
sc.pp.neighbors(adata, use_rep="u")
sc.tl.umap(adata, min_dist=0.3)
```

Example 15 (python):
```python
sc.pl.umap(
    adata,
    color=["initial_clustering", "Status"],
    frameon=False,
    ncols=1,
)
```

Example 16 (unknown):
```unknown
get_local_sample_distances
```

Example 17 (unknown):
```unknown
keep_cell=True
```

Example 18 (unknown):
```unknown
keep_cell=False
```

Example 19 (unknown):
```unknown
dists = model.get_local_sample_distances(
    keep_cell=False, groupby="initial_clustering", batch_size=32
)
d1 = dists.loc[{"initial_clustering_name": "CD16"}].initial_clustering
```

Example 20 (python):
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

Example 21 (python):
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

Example 22 (python):
```python
<seaborn.matrix.ClusterGrid at 0x79170411a240>
```

Example 23 (unknown):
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

Example 24 (python):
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

Example 25 (python):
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

Example 26 (unknown):
```unknown
<Figure size 1000x800 with 0 Axes>
```

Example 27 (unknown):
```unknown
da_res = model.differential_abundance(sample_cov_keys=sample_cov_keys)
covid_log_probs = da_res.Status_log_probs.loc[{"Status": "Covid"}]
healthy_log_probs = da_res.Status_log_probs.loc[{"Status": "Healthy"}]
covid_healthy_log_prob_ratio = covid_log_probs - healthy_log_probs
```

Example 28 (python):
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

Example 3 (python):
```python
# import inspect
# print(inspect.getsource(MRVI))
```

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
pd.set_option("display.max_rows", 50)
pd.set_option("display.max_columns", 50)
pd.set_option("display.width", 1000)
```

Example 8 (unknown):
```unknown
# get the hub data
tahoe_hubmodel = scvi.hub.HubModel.pull_from_huggingface_hub(
    repo_name="vevotx/Tahoe-100M-SCVI-v1", cache_dir="."
)
```

Example 9 (python):
```python
tahoe_hubmodel.model.adata.obs.head()
```

Example 10 (unknown):
```unknown
INFO     Loading model...                                                                                          
INFO     File ./models--vevotx--Tahoe-100M-SCVI-v1/snapshots/b5283a73fbbed812a95264ace360da538b20af89/model.pt     
         already downloaded
```

Example 11 (python):
```python
# Load Cell Line Metadata
cell_lines = pd.read_csv(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/cell_line_metadata.h5ad"
)
cell_lines.head()
```

Example 12 (python):
```python
# Load the .h5ad file
adata = sc.read_h5ad(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_100000_rand.h5ad"
)
adata.obs.head()
```

Example 13 (python):
```python
adata.obs.plate.value_counts()
```

Example 14 (unknown):
```unknown
plate
plate4    28225
plate8    28225
plate3    28224
plate7    15326
Name: count, dtype: int64
```

Example 15 (python):
```python
# HVG filtering
sc.pp.highly_variable_genes(
    adata, n_top_genes=15000, inplace=True, subset=True, flavor="seurat_v3", batch_key="plate"
)
adata
```

Example 16 (unknown):
```unknown
AnnData object with n_obs × n_vars = 100000 × 15000
    obs: 'drug', 'sample', 'BARCODE_SUB_LIB_ID', 'cell_line_id', 'moa-fine', 'canonical_smiles', 'pubchem_cid', 'plate', 'mean_gene_count', 'mean_tscp_count', 'mean_mread_count', 'mean_pcnt_mito', 'drugname_drugconc', 'targets', 'moa-broad', 'human-approved', 'clinical-trials', 'gpt-notes-approval'
    var: 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'hvg'
```

Example 17 (python):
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

Example 18 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 19 (python):
```python
from sklearn.model_selection import train_test_split

train_ind, valid_ind = train_test_split(
    adata.obs.plate.index.astype(int), test_size=0.9, stratify=adata.obs.plate
)
```

Example 20 (python):
```python
sample_key = "sample"  # target covariate sample/cell_line_id
batch_key = "plate"  # nuisance variable identifier
MRVI.setup_anndata(
    adata, sample_key=sample_key, batch_key=batch_key, layer="counts", backend="torch"
)
```

Example 21 (python):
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

Example 22 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 5 records. Best score: 1306.802. Signaling Trainer to stop.
Elapsed time: 340.90 seconds
```

Example 23 (unknown):
```unknown
Index([12671, 38287, 63621, 80870,  1403, 26510, 88553, 19564, 38816, 33316,
       ...
       41111, 87852, 54111, 79936, 61032,  1657, 72773, 28364, 96382, 16134], dtype='int64', length=10000)
```

Example 24 (unknown):
```unknown
Index([37550, 90863, 33241, 24035, 10737, 21757, 92804, 99954, 43105, 33898,
       ...
       74013, 65779, 83502, 95378,  2676, 88516, 70633, 13290, 17217,  2395], dtype='int64', length=90000)
```

Example 25 (python):
```python
plt.plot(model.history["elbo_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation ELBO")
plt.show()
```

Example 26 (python):
```python
plt.plot(model.history["reconstruction_loss_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation reconstruction_loss")
plt.show()
```

Example 27 (python):
```python
plt.plot(model.history["kl_local_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation KL")
plt.show()
```

Example 28 (python):
```python
plt.plot(model.history["elbo_train"])
plt.xlabel("Epoch")
plt.ylabel("Training ELBO")
plt.show()
```

Example 29 (python):
```python
plt.plot(model.history["kl_local_train"])
plt.xlabel("Epoch")
plt.ylabel("Training KL")
plt.show()
```

Example 30 (python):
```python
# run PCA then generate UMAP plots
sc.tl.pca(adata)
sc.pp.neighbors(adata, n_pcs=50, n_neighbors=50)
sc.tl.umap(adata, min_dist=0.1)
```

Example 31 (python):
```python
sc.pl.umap(
    adata,
    color=["plate", "cell_line_id"],
    ncols=2,
    frameon=False,
)
```

Example 32 (python):
```python
u = model.get_latent_representation()
adata.obsm["X_mrVI_Torch"] = u
sc.pp.neighbors(adata, use_rep="X_mrVI_Torch")
sc.tl.umap(adata, min_dist=0.3)
```

Example 33 (unknown):
```unknown
(100000, 10)
```

Example 34 (python):
```python
sc.pl.umap(
    adata,
    color=["plate", "cell_line_id"],
    frameon=False,
    ncols=2,
)
```

Example 35 (python):
```python
sc.pl.umap(
    adata,
    color=["moa-broad", "phase"],
    frameon=False,
    ncols=2,
)
```

Example 36 (python):
```python
sc.pl.umap(
    adata,
    color=["observed_lib_size", "S_score", "G2M_score"],
    frameon=False,
    ncols=3,
)
```

Example 37 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key=batch_key)
```

Example 38 (python):
```python
model_scvi = scvi.model.SCVI(adata)
```

Example 39 (python):
```python
model_scvi.train(
    max_epochs=100,
    early_stopping=True,
    check_val_every_n_epoch=1,
    datasplitter_kwargs={"external_indexing": [np.array(train_ind), np.array(valid_ind)]},
)
```

Example 40 (python):
```python
plt.plot(model_scvi.history["elbo_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation ELBO")
plt.show()
```

Example 41 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
latent = model_scvi.get_latent_representation()
adata.obsm[SCVI_LATENT_KEY] = latent
latent.shape
```

Example 42 (unknown):
```unknown
(100000, 10)
```

Example 43 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 44 (python):
```python
sc.pl.umap(
    adata,
    color=["plate", "cell_line_id"],
    title=["Plate ID SCVI", "Cell Line ID SCVI"],
    ncols=2,
    frameon=False,
)
```

Example 45 (python):
```python
sc.pl.umap(
    adata,
    color=["moa-broad", "phase"],
    frameon=False,
    ncols=2,
)
```

Example 46 (python):
```python
sc.pl.umap(
    adata,
    color=["observed_lib_size", "S_score", "G2M_score"],
    frameon=False,
    ncols=3,
)
```

Example 47 (python):
```python
from scib_metrics.benchmark import BatchCorrection, Benchmarker, BioConservation
```

Example 48 (python):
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

Example 49 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

---

## scvi.module.base.BaseModuleClass — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.base.BaseModuleClass.html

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

Example 5 (unknown):
```unknown
BaseModuleClass.generative()
```

Example 6 (unknown):
```unknown
BaseModuleClass.inference()
```

Example 7 (unknown):
```unknown
BaseModuleClass.loss()
```

Example 8 (unknown):
```unknown
BaseModuleClass.on_load()
```

Example 9 (unknown):
```unknown
BaseModuleClass.sample()
```

Example 10 (unknown):
```unknown
_get_inference_input()
```

Example 11 (unknown):
```unknown
_get_generative_input()
```

Example 12 (unknown):
```unknown
inference()
```

Example 13 (unknown):
```unknown
generative()
```

Example 14 (unknown):
```unknown
Distribution
```

Example 15 (unknown):
```unknown
Distribution
```

Example 16 (unknown):
```unknown
BaseModuleClass
```

Example 17 (unknown):
```unknown
BaseModuleClass.device
```

Example 18 (unknown):
```unknown
BaseModuleClass.training
```

Example 19 (unknown):
```unknown
BaseModuleClass.forward()
```

Example 20 (unknown):
```unknown
BaseModuleClass.generative()
```

Example 21 (unknown):
```unknown
BaseModuleClass.inference()
```

Example 22 (unknown):
```unknown
BaseModuleClass.loss()
```

Example 23 (unknown):
```unknown
BaseModuleClass.on_load()
```

Example 24 (unknown):
```unknown
BaseModuleClass.sample()
```

---

## Joint analysis of paired and unpaired multiomic data with MultiVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/multimodal/MultiVI_tutorial.html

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

Example 3 (python):
```python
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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
# download preprocessed dataset
mdata_path = os.path.join(save_dir.name, "pbmc_10k_preprocessed.h5mu")

# Figshare direct download URL
url = "https://figshare.com/ndownloader/files/54794234"

# Download only if file doesn't already exist
if not os.path.exists(mdata_path):
    print(f"Downloading MuData file to {mdata_path}...")
    r = requests.get(url)
    with open(mdata_path, "wb") as f:
        f.write(r.content)

# Load the MuData object
mdata = muon.read_h5mu(mdata_path)
```

Example 8 (unknown):
```unknown
Downloading MuData file to /tmp/tmp37yox4v4/pbmc_10k_preprocessed.h5mu...
```

Example 9 (unknown):
```unknown
setup_mudata
```

Example 10 (unknown):
```unknown
categorical_covariate_keys
```

Example 11 (unknown):
```unknown
categorical_covariate_keys
```

Example 12 (unknown):
```unknown
MuData object with n_obs × n_vars = 12012 × 8000
  var:	'gene_ids', 'feature_types', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
  2 modalities
    rna_subset:	12012 x 4000
      var:	'gene_ids', 'feature_types', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:	'hvg'
    atac_subset:	12012 x 4000
      var:	'gene_ids', 'feature_types', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:	'hvg'
```

Example 13 (unknown):
```unknown
scvi.model.MULTIVI.setup_mudata(
    mdata,
    modalities={
        "rna_layer": "rna_subset",
        "atac_layer": "atac_subset",
    },
)
```

Example 14 (unknown):
```unknown
model = scvi.model.MULTIVI(
    mdata,
    n_genes=len(mdata.mod["rna_subset"].var),
    n_regions=len(mdata.mod["atac_subset"].var),
)

model.view_anndata_setup()
```

Example 15 (unknown):
```unknown
Anndata setup with scvi-tools version 1.3.2.
```

Example 16 (unknown):
```unknown
Setup via `MULTIVI.setup_anndata` with arguments:
```

Example 17 (unknown):
```unknown
{
│   'rna_layer': None,
│   'atac_layer': None,
│   'protein_layer': None,
│   'batch_key': None,
│   'size_factor_key': None,
│   'categorical_covariate_keys': None,
│   'continuous_covariate_keys': None,
│   'idx_layer': None,
│   'modalities': {'rna_layer': 'rna_subset', 'atac_layer': 'atac_subset'}
}
```

Example 18 (unknown):
```unknown
Summary Statistics         
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃     Summary Stat Key     ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│          n_atac          │ 4000  │
│         n_batch          │   1   │
│         n_cells          │ 12012 │
│ n_extra_categorical_covs │   0   │
│ n_extra_continuous_covs  │   0   │
│         n_labels         │   1   │
│      n_size_factor       │   0   │
│          n_vars          │ 4000  │
└──────────────────────────┴───────┘
```

Example 19 (python):
```python
Data Registry                
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃    scvi-tools Location     ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│      X       │ adata.mod['rna_subset'].X  │
│     atac     │ adata.mod['atac_subset'].X │
│    batch     │  adata.obs['_scvi_batch']  │
│    ind_x     │   adata.obs['_indices']    │
│    labels    │ adata.obs['_scvi_labels']  │
└──────────────┴────────────────────────────┘
```

Example 20 (python):
```python
batch State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃     Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_batch'] │     0      │          0          │
└──────────────────────────┴────────────┴─────────────────────┘
```

Example 21 (python):
```python
labels State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃      Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_labels'] │     0      │          0          │
└───────────────────────────┴────────────┴─────────────────────┘
```

Example 22 (unknown):
```unknown
# For our sparse matrices, we want CSR rather than CSC as training will be faster
# We convert here since our downloaded dataset uses CSC (might not be the case for other datasets)
mdata.mod["rna_subset"].X = mdata.mod["rna_subset"].X.tocsr()
mdata.mod["atac_subset"].X = mdata.mod["atac_subset"].X.tocsr()
mdata.update()
```

Example 23 (unknown):
```unknown
model.train()
```

Example 24 (unknown):
```unknown
Monitored metric reconstruction_loss_validation did not improve in the last 50 records. Best score: 928.342. Signaling Trainer to stop.
```

Example 25 (unknown):
```unknown
model_dir = os.path.join(save_dir.name, "multivi_pbmc10k")

model.save(model_dir, overwrite=True)
```

Example 26 (python):
```python
model = scvi.model.MULTIVI.load(model_dir, adata=mdata)
```

Example 27 (unknown):
```unknown
INFO     File /tmp/tmp37yox4v4/multivi_pbmc10k/model.pt already downloaded
```

Example 28 (python):
```python
mdata = model.adata
```

Example 29 (python):
```python
model = scvi.model.MULTIVI.load(model_dir, adata=mdata)
```

Example 30 (unknown):
```unknown
INFO     File /tmp/tmp37yox4v4/multivi_pbmc10k/model.pt already downloaded
```

Example 31 (unknown):
```unknown
MuData object with n_obs × n_vars = 12012 × 8000
  obs:	'_indices', '_scvi_batch', '_scvi_labels'
  var:	'gene_ids', 'feature_types', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
  uns:	'_scvi_uuid', '_scvi_manager_uuid'
  2 modalities
    rna_subset:	12012 x 4000
      var:	'gene_ids', 'feature_types', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:	'hvg'
    atac_subset:	12012 x 4000
      var:	'gene_ids', 'feature_types', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:	'hvg'
```

Example 32 (unknown):
```unknown
get_latent_representation
```

Example 33 (python):
```python
# Below we an cell annotations for modality, so we can color the UMAP

MULTIVI_LATENT_KEY = "X_multivi"

mdata.obsm[MULTIVI_LATENT_KEY] = model.get_latent_representation()
sc.pp.neighbors(mdata, use_rep=MULTIVI_LATENT_KEY)
sc.tl.umap(mdata, min_dist=0.2)

n = mdata.n_obs // 3

# initialize the column first
mdata.obs["modality"] = ""

# set modality of first third to rna
mdata.obs.iloc[:n, mdata.obs.columns.get_loc("modality")] = "expression"

# set modality of second third to both
mdata.obs.iloc[n : 2 * n, mdata.obs.columns.get_loc("modality")] = "paired"

# set modality of last third to atac
mdata.obs.iloc[2 * n :, mdata.obs.columns.get_loc("modality")] = "accessibility"

sc.pl.umap(mdata, color="modality")
```

Example 34 (unknown):
```unknown
get_normalized_expression
```

Example 35 (unknown):
```unknown
get_accessibility_estimates
```

Example 36 (unknown):
```unknown
imputed_expression = model.get_normalized_expression()
```

Example 37 (unknown):
```unknown
mdata.mod["rna_subset"].var.index
```

Example 38 (unknown):
```unknown
Index(['PLEKHN1', 'HES4', 'ISG15', 'TNFRSF18', 'TNFRSF4', 'TAS1R3', 'ANKRD65',
       'PRDM16', 'SMIM1', 'AJAP1',
       ...
       'SRPK3', 'SSR4', 'RPL10', 'CLIC2', 'LINC00278', 'PRKY', 'UTY', 'TTTY14',
       'EIF1AY', 'AC233755.2'],
      dtype='object', length=4000)
```

Example 39 (python):
```python
np.where(mdata.mod["rna_subset"].var.index == "CD3G")
```

Example 40 (unknown):
```unknown
(array([2489]),)
```

Example 41 (python):
```python
gene_idx = np.where(mdata.mod["rna_subset"].var.index == "CD3G")[0]
mdata.obs["CD3G_imputed"] = imputed_expression.iloc[:, gene_idx]
sc.pl.umap(mdata, color="CD3G_imputed")
```

Example 42 (python):
```python
gene_idx = np.where(mdata.var.index == "NCAM1")[0]
mdata.obs["NCAM1_imputed"] = imputed_expression.iloc[:, gene_idx]
sc.pl.umap(mdata, color="NCAM1_imputed")
```

Example 43 (python):
```python
gene_idx = np.where(mdata.var.index == "MS4A1")[0]
mdata.obs["MS4A1_imputed"] = imputed_expression.iloc[:, gene_idx]
sc.pl.umap(mdata, color="MS4A1_imputed")
```

---

## PoissonVI: Analyzing quantitative scATAC-seq fragment counts — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/atac/PoissonVI.html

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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(4, 4), frameon=False)
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor" : "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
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

Example 8 (unknown):
```unknown
data_path = download_data(save_dir.name)
```

Example 9 (unknown):
```unknown
FeatureMatrix
```

Example 10 (unknown):
```unknown
scvi.data.read_10x_atac
```

Example 11 (python):
```python
adata = scvi.data.read_10x_atac(data_path)
adata
```

Example 12 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4585 × 115554
    obs: 'batch_id'
    var: 'chr', 'start', 'end'
```

Example 13 (python):
```python
(adata.X == 1).sum()
```

Example 14 (python):
```python
(adata.X == 2).sum()
```

Example 15 (unknown):
```unknown
scvi.data.reads_to_fragments
```

Example 16 (python):
```python
adata.layers['fragments']
```

Example 17 (python):
```python
scvi.data.reads_to_fragments(adata)
```

Example 18 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4585 × 115554
    obs: 'batch_id'
    var: 'chr', 'start', 'end'
    layers: 'fragments'
```

Example 19 (python):
```python
(adata.layers["fragments"] == 1).sum()
```

Example 20 (python):
```python
(adata.layers["fragments"] == 2).sum()
```

Example 21 (python):
```python
print("# regions before filtering:", adata.shape[-1])

# compute the threshold: 5% of the cells
min_cells = int(adata.shape[0] * 0.05)
# in-place filtering of regions
sc.pp.filter_genes(adata, min_cells=min_cells)

print("# regions after filtering:", adata.shape[-1])
```

Example 22 (unknown):
```unknown
# regions before filtering: 115554
# regions after filtering: 33142
```

Example 23 (python):
```python
scvi.external.POISSONVI.setup_anndata(adata, layer="fragments")
```

Example 24 (python):
```python
model = scvi.external.POISSONVI(adata)
model.train()
```

Example 25 (unknown):
```unknown
Monitored metric reconstruction_loss_validation did not improve in the last 50 records. Best score: 18673.984. Signaling Trainer to stop.
```

Example 26 (unknown):
```unknown
model_dir = os.path.join(save_dir.name, "poissonvi_pbmc")
```

Example 27 (unknown):
```unknown
model.save(model_dir, overwrite=True)
```

Example 28 (python):
```python
model = scvi.external.POISSONVI.load(model_dir, adata=adata)
```

Example 29 (unknown):
```unknown
INFO     File /tmp/tmp5z2p_o5x/poissonvi_pbmc/model.pt already downloaded
```

Example 30 (python):
```python
POISSONVI_LATENT_KEY = "X_poissonvi"

latent = model.get_latent_representation()
adata.obsm[POISSONVI_LATENT_KEY] = latent
latent.shape
```

Example 31 (python):
```python
POISSONVI_CLUSTERS_KEY = "clusters_poissonvi"

# compute the k-nearest-neighbor graph that is used in both clustering and umap algorithms
sc.pp.neighbors(adata, use_rep=POISSONVI_LATENT_KEY)
# compute the umap
sc.tl.umap(adata, min_dist=0.2)
# cluster the space (we use a lower resolution to get fewer clusters than the default)
sc.tl.leiden(adata, key_added=POISSONVI_CLUSTERS_KEY, resolution=0.2)
```

Example 32 (python):
```python
sc.pl.umap(adata, color=POISSONVI_CLUSTERS_KEY)
```

Example 33 (unknown):
```unknown
batch_correction=True
```

Example 34 (python):
```python
da_peaks = model.differential_accessibility(
    adata, groupby=POISSONVI_CLUSTERS_KEY, group1="3", mode="vanilla", two_sided=False
)
```

Example 35 (unknown):
```unknown
emp_prob1 > 0.05
```

Example 36 (unknown):
```unknown
da_peaks_filt = da_peaks[(da_peaks.emp_prob1 >= 0.05)]
```

Example 37 (unknown):
```unknown
da_peaks_filt.head(10)
```

Example 38 (python):
```python
sc.pl.umap(adata, color=da_peaks_filt.index[:4], layer="fragments", vmax="p99.0")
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

Example 4 (python):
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

Example 5 (unknown):
```unknown
AnnData object with n_obs × n_vars = 16627 × 3130
    obs: 'cell_type', 'origin', 'NPM1 mutation vs wild type'
    uns: 'color_palette', 'decipher'
    obsm: 'X_pca', 'X_tsne', 'decipher_v', 'decipher_z'
    varm: 'PCs'
    obsp: 'connectivities', 'distances'
```

Example 6 (python):
```python
Decipher.setup_anndata(adata)
```

Example 7 (python):
```python
model = Decipher(adata)
model.train(
    max_epochs=100,
    batch_size=64,
    early_stopping=True,
    early_stopping_patience=10,
)
```

Example 8 (unknown):
```unknown
Monitored metric nll_validation did not improve in the last 10 records. Best score: 3489.798. Signaling Trainer to stop.
```

Example 9 (python):
```python
# save load functionality
save_path = f"./_decipher_models/test_notebook_model_{scvi.settings.seed}"
model.save(save_path, overwrite=True)
model = Decipher.load(save_path, adata)
```

Example 10 (unknown):
```unknown
INFO     File ./_decipher_models/test_notebook_model_0/model.pt already downloaded
```

Example 11 (python):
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

Example 12 (python):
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

Example 13 (python):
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

## CITE-seq analysis in R — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/r/totalvi_in_R.html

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

Example 5 (unknown):
```unknown
Mode   FALSE    TRUE 
logical    6660     571
```

Example 6 (unknown):
```unknown
colData(unfiltered) <- cbind(colData(unfiltered), stats)
unfiltered$discard <- discard

gridExtra::grid.arrange(
    plotColData(unfiltered, y="sum", colour_by="discard") +
        scale_y_log10() + ggtitle("Total count"),
    plotColData(unfiltered, y="detected", colour_by="discard") +
        scale_y_log10() + ggtitle("Detected features"),
    plotColData(unfiltered, y="subsets_Mito_percent",
        colour_by="discard") + ggtitle("Mito percent"),
    plotColData(unfiltered, y="altexps_Antibody Capture_detected",
        colour_by="discard") + ggtitle("ADT detected"),
    ncol=2
)
```

Example 7 (unknown):
```unknown
plotColData(unfiltered, x="sum", y="subsets_Mito_percent",
    colour_by="discard") + scale_x_log10()
```

Example 8 (unknown):
```unknown
library(scran)

set.seed(1000)
clusters <- quickCluster(sce.pbmc)
sce.pbmc <- computeSumFactors(sce.pbmc, cluster=clusters)
altExp(sce.pbmc) <- computeMedianFactors(altExp(sce.pbmc))
sce.pbmc <- logNormCounts(sce.pbmc, use_altexps=TRUE)
```

Example 9 (python):
```python
library(reticulate)
library(sceasy)
library(anndata)
use_python("/home/adam/.pyenv/versions/3.9.7/bin/python", required = TRUE)
sc <- import("scanpy", convert = FALSE)
scvi <- import("scvi", convert = FALSE)
sys <- import ("sys", convert = FALSE)
```

Example 10 (python):
```python
adata <- convertFormat(sce.pbmc, from="sce", to="anndata", main_layer="counts", drop_single_values=FALSE)
adata_protein <- convertFormat(altExp(sce.pbmc), from="sce", to="anndata", main_layer="counts", drop_single_values=FALSE)
adata$obsm["protein"] <- adata_protein$to_df()
```

Example 11 (unknown):
```unknown
AnnData object with n_obs × n_vars = 6660 × 33538
    obs: 'Sample', 'Barcode', 'sizeFactor'
    var: 'ID', 'Symbol', 'Type'
    obsm: 'protein'
```

Example 12 (python):
```python
scvi$model$TOTALVI$setup_anndata(adata, protein_expression_obsm_key="protein")
```

Example 13 (python):
```python
vae <- scvi$model$TOTALVI(adata)
vae$train()
```

Example 14 (unknown):
```unknown
reducedDims(sce.pbmc) <- list(TOTALVI=py_to_r(vae$get_latent_representation()))
sce.pbmc <- runUMAP(sce.pbmc, dimred="TOTALVI")
sce.pbmc <- runTSNE(sce.pbmc, dimred="TOTALVI")
```

Example 15 (unknown):
```unknown
g <- buildSNNGraph(sce.pbmc, k=10, use.dimred = 'TOTALVI')
clust <- igraph::cluster_walktrap(g)$membership
colLabels(sce.pbmc) <- factor(clust)
```

Example 16 (unknown):
```unknown
plotUMAP(sce.pbmc, colour_by="label")
```

Example 17 (unknown):
```unknown
plotTSNE(sce.pbmc, colour_by="label")
```

Example 18 (python):
```python
sI <- sessionInfo()
sI$loadedOnly <- NULL
print(sI, locale=FALSE)
```

Example 19 (unknown):
```unknown
R version 4.1.0 (2021-05-18)
Platform: x86_64-pc-linux-gnu (64-bit)
Running under: Ubuntu 20.04.2 LTS

Matrix products: default
BLAS:   /usr/lib/x86_64-linux-gnu/blas/libblas.so.3.9.0
LAPACK: /usr/lib/x86_64-linux-gnu/lapack/liblapack.so.3.9.0

attached base packages:
[1] stats4    stats     graphics  grDevices utils     datasets  methods  
[8] base     

other attached packages:
 [1] anndata_0.7.5.3             sceasy_0.0.6               
 [3] reticulate_1.20             scran_1.21.3               
 [5] scater_1.21.3               ggplot2_3.3.5              
 [7] scuttle_1.3.1               DropletUtils_1.13.2        
 [9] SingleCellExperiment_1.15.2 SummarizedExperiment_1.23.4
[11] Biobase_2.53.0              GenomicRanges_1.45.0       
[13] GenomeInfoDb_1.29.8         IRanges_2.27.2             
[15] S4Vectors_0.31.3            BiocGenerics_0.39.2        
[17] MatrixGenerics_1.5.4        matrixStats_0.60.1         
[19] BiocFileCache_2.1.1         dbplyr_2.1.1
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

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
adata.layers['count']
```

Example 8 (python):
```python
adata_path = os.path.join(save_dir.name, "norman_2019.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://figshare.com/ndownloader/files/43390776",
)
adata.var_names = adata.var["gene_name"]

del adata.raw  # Save memory to stay within Colab free tier limits
```

Example 9 (python):
```python
def get_cell_cycle_genes() -> list:
    # Canonical list of cell cycle genes
    url = "https://raw.githubusercontent.com/scverse/scanpy_usage/master/180209_cell_cycle/data/regev_lab_cell_cycle_genes.txt"
    cell_cycle_genes = requests.get(url).text.split("\n")[:-1]
    return cell_cycle_genes
```

Example 10 (python):
```python
cell_cycle_genes = get_cell_cycle_genes()

s_genes = cell_cycle_genes[:43]
g2m_genes = cell_cycle_genes[43:]
cell_cycle_genes = [x for x in cell_cycle_genes if x in adata.var_names]

sc.tl.score_genes_cell_cycle(adata, s_genes=s_genes, g2m_genes=g2m_genes, use_raw=False)
```

Example 11 (unknown):
```unknown
WARNING: genes are not in var_names and ignored: Index(['MCM2', 'MCM4', 'RRM1', 'MCM6', 'CDCA7', 'PRIM1', 'UHRF1', 'MLF1IP',
       'RPA2', 'WDR76', 'CCNE2', 'UBR7', 'POLD3', 'MSH2', 'RAD51', 'TIPIN',
       'DSCC1', 'BLM', 'CASP8AP2', 'USP1', 'POLA1', 'CHAF1B', 'BRIP1', 'E2F8'],
      dtype='object')
WARNING: genes are not in var_names and ignored: Index(['UBE2C', 'TMPO', 'FAM64A', 'TTK', 'RANGAP1', 'NCAPD2', 'LBR', 'CTCF',
       'GAS2L3', 'CBX5'],
      dtype='object')
```

Example 12 (python):
```python
adata.obs['gene_program']
```

Example 13 (python):
```python
perturbed_adata = adata[adata.obs["gene_program"] != "Ctrl"]  # Only consider perturbed cells

sc.pp.neighbors(perturbed_adata)
sc.tl.umap(perturbed_adata)
sc.pl.umap(perturbed_adata, color=["phase", "gene_program"])
```

Example 14 (python):
```python
scvi.external.ContrastiveVI.setup_anndata(adata, layer="count")
```

Example 15 (python):
```python
contrastive_vi_model = scvi.external.ContrastiveVI(
    adata, n_salient_latent=10, n_background_latent=10, use_observed_lib_size=False
)
```

Example 16 (python):
```python
background_indices = np.where(adata.obs["gene_program"] == "Ctrl")[0]
target_indices = np.where(adata.obs["gene_program"] != "Ctrl")[0]
```

Example 17 (unknown):
```unknown
contrastive_vi_model.train(
    background_indices=background_indices,
    target_indices=target_indices,
    early_stopping=True,
    max_epochs=500,
)
```

Example 18 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 45 records. Best score: 2876.768. Signaling Trainer to stop.
```

Example 19 (python):
```python
perturbed_adata.obsm["salient_rep"] = contrastive_vi_model.get_latent_representation(
    perturbed_adata, representation_kind="salient"
)
```

Example 20 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 21 (python):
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
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvelo as scv
import seaborn as sns
import torch
from velovi import VELOVI, preprocess_data
```

Example 3 (python):
```python
adata = scv.datasets.pancreas()
```

Example 4 (python):
```python
scv.pp.filter_and_normalize(adata, min_shared_counts=30, n_top_genes=2000)
scv.pp.moments(adata, n_pcs=30, n_neighbors=30)
```

Example 5 (python):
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

Example 6 (python):
```python
adata = preprocess_data(adata)
```

Example 7 (python):
```python
computing velocities
    finished (0:00:00) --> added 
    'velocity', velocity vectors for each individual cell (adata.layers)
```

Example 8 (python):
```python
VELOVI.setup_anndata(adata, spliced_layer="Ms", unspliced_layer="Mu")
vae = VELOVI(adata)
vae.train()
```

Example 9 (unknown):
```unknown
Epoch 405/500:  81%|████████  | 405/500 [01:16<00:17,  5.31it/s, loss=-2.4e+03, v_num=1] 
Monitored metric elbo_validation did not improve in the last 45 records. Best score: -2330.793. Signaling Trainer to stop.
```

Example 10 (python):
```python
fig, ax = plt.subplots()
vae.history["elbo_train"].iloc[20:].plot(ax=ax, label="train")
vae.history["elbo_validation"].iloc[20:].plot(ax=ax, label="validation")
plt.legend()
```

Example 11 (python):
```python
<matplotlib.legend.Legend at 0x7f8ddba28d90>
```

Example 12 (python):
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

Example 13 (python):
```python
scv.tl.velocity_graph(adata)
```

Example 14 (python):
```python
computing velocity graph (using 1/20 cores)
    finished (0:00:05) --> added 
    'velocity_graph', sparse matrix with cosine correlations (adata.uns)
```

Example 15 (python):
```python
scv.pl.velocity_embedding_stream(adata, basis="umap")
```

Example 16 (python):
```python
computing velocity embedding
    finished (0:00:00) --> added
    'velocity_umap', embedded velocity vectors (adata.obsm)
```

Example 17 (unknown):
```unknown
uncertainty_df, _ = vae.get_directional_uncertainty(n_samples=100)
uncertainty_df.head()
```

Example 18 (python):
```python
INFO     velovi: Sampling from model...                                                      
INFO     velovi: Computing the uncertainties...
```

Example 19 (python):
```python
for c in uncertainty_df.columns:
    adata.obs[c] = np.log10(uncertainty_df[c].values)
```

Example 20 (python):
```python
sc.pl.umap(
    adata,
    color="directional_cosine_sim_variance",
    cmap="Greys",
    vmin="p1",
    vmax="p99",
)
```

Example 21 (python):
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

Example 22 (python):
```python
ext_uncertainty_df = compute_extrinisic_uncertainty(adata, vae)
```

Example 23 (unknown):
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

Example 24 (python):
```python
for c in ext_uncertainty_df.columns:
    adata.obs[c + "_extrinisic"] = np.log10(ext_uncertainty_df[c].values)
```

Example 25 (python):
```python
sc.pl.umap(
    adata,
    color="directional_cosine_sim_variance_extrinisic",
    vmin="p1",
    vmax="p99",
)
```

Example 26 (python):
```python
perm_df, _ = vae.get_permutation_scores(labels_key="clusters")
adata.var["permutation_score"] = perm_df.max(1).values
```

Example 27 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup       
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 28 (python):
```python
sns.kdeplot(data=adata.var, x="permutation_score")
```

Example 29 (unknown):
```unknown
<AxesSubplot:xlabel='permutation_score', ylabel='Density'>
```

---

## Use pretrained models of scVI-hub for CELLxGENE — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/hub/cellxgene_census_model.html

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
  - Performing differential expression#
  - Download raw counts for these genes from CELLxGENE census#
    - Confirm results of downloading cells and dotplot#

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

Example 5 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 6 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
```

Example 7 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 8 (python):
```python
adata_path = os.path.join(save_dir.name, "adata-spinal-cord-minified.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://cellxgene-contrib-public.s3.amazonaws.com/models/scvi/2024-02-12/homo_sapiens/adata-spinal-cord-minified.h5ad",
)

model = HubModel.pull_from_s3(
    s3_bucket="cellxgene-contrib-public",
    s3_path="models/scvi/2024-02-12/homo_sapiens/modelhub",
    pull_anndata=False,
    config=botocore.config.Config(signature_version=botocore.UNSIGNED),
)

adata, model
```

Example 9 (python):
```python
HubModel with:
local_dir: /tmp/tmp3gyd_s7l
model loaded? No
adata loaded? No
large_training_adata loaded? No
metadata:
HubMetadata(scvi_version='1.0.4', anndata_version='0.8.0', model_cls_name='SCVI', training_data_url=None, model_parent_module='scvi.model')
model_card:
```

Example 10 (python):
```python
───────────────────────────────────────────────────────────────────────────────────────────────────────────────────
library_name: scvi-tools                                                                                           

license: cc-by-4.0                                                                                                 

tags:                                                                                                              

 • biology                                                                                                         
 • genomics                                                                                                        
 • single-cell                                                                                                     
 • model_cls_name:SCVI                                                                                             
 • scvi_version:1.0.4                                                                                              
 • anndata_version:0.8.0                                                                                           

───────────────────────────────────────────────────────────────────────────────────────────────────────────────────
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                   Description                                                   ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

SCVI model trained on the homo_sapiens data of the CELLxGENE Discover Census.                                      

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                Model properties                                                 ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

Many model properties are in the model tags. Some more are listed below.                                           

model_init_params:                                                                                                 

                                                                                                                   
                                                                                                                   
 {                                                                                                                 
                                                                                                                   
     "n_hidden": 128,                                                                                              
                                                                                                                   
     "n_latent": 50,                                                                                               
                                                                                                                   
     "n_layers": 2,                                                                                                
                                                                                                                   
     "dropout_rate": 0.1,                                                                                          
                                                                                                                   
     "dispersion": "gene",                                                                                         
                                                                                                                   
     "gene_likelihood": "nb",                                                                                      
                                                                                                                   
     "latent_distribution": "normal",                                                                              
                                                                                                                   
     "encode_covariates": false                                                                                    
                                                                                                                   
 }                                                                                                                 
                                                                                                                   

model_setup_anndata_args:                                                                                          

                                                                                                                   
                                                                                                                   
 {                                                                                                                 
                                                                                                                   
     "layer": null,                                                                                                
                                                                                                                   
     "batch_key": "batch",                                                                                         
                                                                                                                   
     "labels_key": null,                                                                                           
                                                                                                                   
     "size_factor_key": null,                                                                                      
                                                                                                                   
     "categorical_covariate_keys": null,                                                                           
                                                                                                                   
     "continuous_covariate_keys": null                                                                             
                                                                                                                   
 }                                                                                                                 
                                                                                                                   

model_summary_stats:                                                                                               

|     Summary Stat Key     |   Value  |                                                                            

|--------------------------|----------|                                                                            

|         n_batch          |   6006   |                                                                            

|         n_cells          | 34544157 |                                                                            

| n_extra_categorical_covs |    0     |                                                                            

| n_extra_continuous_covs  |    0     |                                                                            

|         n_labels         |    1     |                                                                            

|          n_vars          |  8000    |                                                                            

model_data_registry:                                                                                               

|   Registry Key    |         scvi-tools Location          |                                                       

|-------------------|--------------------------------------|                                                       

|         X         |               adata.X                |                                                       

|       batch       |       adata.obs['_scvi_batch']       |                                                       

|      labels       |      adata.obs['_scvi_labels']       |                                                       

model_parent_module: scvi.model                                                                                    

data_is_minified: To be added...                                                                                   

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                  Training data                                                  ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

This is an optional link to where the training data is stored if it is too large                                   

to host on the huggingface Model hub.                                                                              


Training data url: N/A                                                                                             

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                  Training code                                                  ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

This is an optional link to the code used to train the model.                                                      

Training code url: N/A                                                                                             

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                   References                                                    ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

To be added...
```

Example 11 (python):
```python
(AnnData object with n_obs × n_vars = 117463 × 8000
     obs: 'soma_joinid', 'dataset_id', 'assay', 'assay_ontology_term_id', 'cell_type', 'cell_type_ontology_term_id', 'development_stage', 'development_stage_ontology_term_id', 'disease', 'disease_ontology_term_id', 'donor_id', 'is_primary_data', 'self_reported_ethnicity', 'self_reported_ethnicity_ontology_term_id', 'sex', 'sex_ontology_term_id', 'suspension_type', 'tissue', 'tissue_ontology_term_id', 'tissue_general', 'tissue_general_ontology_term_id', 'raw_sum', 'nnz', 'raw_mean_nnz', 'raw_variance_nnz', 'n_measured_vars', 'batch', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size'
     var: 'soma_joinid', 'feature_name', 'feature_length', 'nnz', 'n_measured_obs'
     uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
     obsm: '_scvi_latent_qzm', '_scvi_latent_qzv',
 )
```

Example 12 (python):
```python
del adata.uns["_scvi_adata_minify_type"]
model.load_model(adata=adata[adata.obs["is_primary_data"]].copy())
census_model = model.model
```

Example 13 (unknown):
```unknown
INFO     Loading model...
INFO     File /tmp/tmp3gyd_s7l/model.pt already downloaded
```

Example 14 (python):
```python
census_model_all = scvi.model.SCVI.load_query_data(adata, census_model)
```

Example 15 (python):
```python
adata.obs["is_primary_data"].value_counts()
```

Example 16 (unknown):
```unknown
is_primary_data
False    67707
True     49756
Name: count, dtype: int64
```

Example 17 (python):
```python
census_model.adata, census_model_all.adata
```

Example 18 (unknown):
```unknown
(AnnData object with n_obs × n_vars = 49756 × 8000
     obs: 'soma_joinid', 'dataset_id', 'assay', 'assay_ontology_term_id', 'cell_type', 'cell_type_ontology_term_id', 'development_stage', 'development_stage_ontology_term_id', 'disease', 'disease_ontology_term_id', 'donor_id', 'is_primary_data', 'self_reported_ethnicity', 'self_reported_ethnicity_ontology_term_id', 'sex', 'sex_ontology_term_id', 'suspension_type', 'tissue', 'tissue_ontology_term_id', 'tissue_general', 'tissue_general_ontology_term_id', 'raw_sum', 'nnz', 'raw_mean_nnz', 'raw_variance_nnz', 'n_measured_vars', 'batch', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size'
     var: 'soma_joinid', 'feature_name', 'feature_length', 'nnz', 'n_measured_obs'
     uns: '_scvi_manager_uuid', '_scvi_uuid'
     obsm: '_scvi_latent_qzm', '_scvi_latent_qzv',
 AnnData object with n_obs × n_vars = 117463 × 8000
     obs: 'soma_joinid', 'dataset_id', 'assay', 'assay_ontology_term_id', 'cell_type', 'cell_type_ontology_term_id', 'development_stage', 'development_stage_ontology_term_id', 'disease', 'disease_ontology_term_id', 'donor_id', 'is_primary_data', 'self_reported_ethnicity', 'self_reported_ethnicity_ontology_term_id', 'sex', 'sex_ontology_term_id', 'suspension_type', 'tissue', 'tissue_ontology_term_id', 'tissue_general', 'tissue_general_ontology_term_id', 'raw_sum', 'nnz', 'raw_mean_nnz', 'raw_variance_nnz', 'n_measured_vars', 'batch', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size'
     var: 'soma_joinid', 'feature_name', 'feature_length', 'nnz', 'n_measured_obs'
     uns: '_scvi_manager_uuid', '_scvi_uuid'
     obsm: '_scvi_latent_qzm', '_scvi_latent_qzv')
```

Example 19 (python):
```python
census_model.minify_adata(
    use_latent_qzm_key="_scvi_latent_qzm", use_latent_qzv_key="_scvi_latent_qzv"
)
```

Example 20 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
INFO     Generating sequential column names
INFO     Generating sequential column names
```

Example 21 (python):
```python
sc.pp.neighbors(census_model.adata, n_neighbors=20, use_rep="_scvi_latent_qzm")
sc.tl.umap(census_model.adata)
sc.pl.umap(census_model.adata, color=["tissue", "cell_type", "assay", "disease"], ncols=1)
```

Example 22 (python):
```python
# let's take a look at abundances of different cell types
print(
    census_model.adata.obs["cell_type"].value_counts(),
    "\n\n\n\n",
    census_model.adata.obs["tissue"].value_counts(),
)
```

Example 23 (unknown):
```unknown
cell_type
oligodendrocyte                                        20708
neuron                                                  7831
astrocyte                                               4449
oligodendrocyte precursor cell                          3191
microglial cell                                         1864
GABAergic neuron                                        1790
central nervous system macrophage                       1777
erythroid lineage cell                                  1684
capillary endothelial cell                               915
mural cell                                               879
neutrophil                                               708
erythroid progenitor cell                                606
glutamatergic neuron                                     576
leukocyte                                                542
endothelial cell of artery                               330
endothelial cell                                         247
mesenchymal stem cell                                    238
cerebellar granule cell                                  236
macrophage                                               159
ependymal cell                                           147
professional antigen presenting cell                     140
vascular associated smooth muscle cell                   125
cord blood hematopoietic stem cell                        87
pericyte                                                  78
differentiation-committed oligodendrocyte precursor       75
fibroblast                                                69
monocyte                                                  54
dendritic cell                                            52
B cell                                                    35
T cell                                                    33
chondrocyte                                               32
epithelial cell                                           29
renal intercalated cell                                   16
primordial germ cell                                      11
stromal cell                                              11
plasma cell                                                8
Bergmann glial cell                                        7
alternatively activated macrophage                         4
kidney loop of Henle epithelial cell                       3
cell of skeletal muscle                                    3
embryonic stem cell                                        2
choroid plexus epithelial cell                             1
endocrine cell                                             1
enterocyte                                                 1
stratified epithelial cell                                 1
smooth muscle cell                                         1
Name: count, dtype: int64 



 tissue
spinal cord                          30106
cervical spinal cord white matter    19650
Name: count, dtype: int64
```

Example 24 (python):
```python
cell_type = "oligodendrocyte"
tissue1 = "spinal cord"
cell_idx1 = np.logical_and(
    census_model.adata.obs["cell_type"] == cell_type,
    census_model.adata.obs["tissue"] == tissue1,
)
print(sum(cell_idx1), "cells from tissue", tissue1)

tissue2 = "cervical spinal cord white matter"
cell_idx2 = np.logical_and(
    census_model.adata.obs["cell_type"] == cell_type,
    census_model.adata.obs["tissue"] == tissue2,
)
print(sum(cell_idx2), "cells of type", tissue2)

# or equivalently, provide a string of the form "my_celltype_column == 'desired_celltype'"
# cell_idx1 = "cell_type == 'Ciliated_non_amphid_neuron'"
# cell_idx2 = "cell_type == 'Intestine'"
```

Example 25 (python):
```python
11547 cells from tissue spinal cord
9161 cells of type cervical spinal cord white matter
```

Example 26 (unknown):
```unknown
de_change = census_model.differential_expression(idx1=cell_idx1, idx2=cell_idx2, all_stats=False)
```

Example 27 (unknown):
```unknown
differential_expression
```

Example 28 (python):
```python
de_change["log10_pscore"] = np.log10(de_change["proba_not_de"] + 1e-6)
de_change = de_change.join(census_model.adata.var, how="inner")
de_change = de_change.loc[np.max(de_change[["scale1", "scale2"]], axis=1) > 1e-4]
de_change["feature_id"] = de_change.index
de_change.index = de_change["feature_name"]
de_change.head(20)
```

Example 29 (python):
```python
gene_annotations = sc.queries.biomart_annotations(
    org="hsapiens",
    attrs=["ensembl_gene_id", "gene_biotype"],
)
```

Example 30 (unknown):
```unknown
gene_annotations.index = gene_annotations["ensembl_gene_id"]
gene_annotation_dict = gene_annotations["gene_biotype"].to_dict()
de_change["Biotype"] = [
    gene_annotation_dict.pop(i, "Unannotated") for i in de_change["feature_id"]
]
de_change["Biotype"].value_counts()
```

Example 31 (unknown):
```unknown
Biotype
protein_coding                        814
lncRNA                                 71
transcribed_unprocessed_pseudogene      7
Unannotated                             3
Mt_rRNA                                 2
transcribed_unitary_pseudogene          1
Name: count, dtype: int64
```

Example 32 (unknown):
```unknown
(
    p9.ggplot(de_change, p9.aes("lfc_mean", "-log10_pscore", color="Biotype"))
    + p9.geom_point(
        de_change.query("Biotype == 'protein_coding'"), alpha=0.5
    )  # Plot other genes with transparence
    + p9.xlim(-10, 10)  # Set x limits
    + p9.ylim(0, 7)  # Set y limits
    + p9.geom_point(de_change.query("Biotype != 'protein_coding'"))
    + p9.labs(x="LFC mean", y="Significance score (higher is more significant)")
)
```

Example 33 (unknown):
```unknown
upregulated_genes = de_change.loc[
    de_change["lfc_median"] > 0, ["feature_id", "feature_name"]
].head(4)
```

Example 34 (python):
```python
census_model.adata[:, upregulated_genes["feature_id"]] = census_model.get_normalized_expression(
    gene_list=list(upregulated_genes["feature_id"]), n_samples=10
)
sc.pl.umap(
    census_model.adata,
    color=upregulated_genes["feature_name"],
    gene_symbols="feature_name",
    cmap="viridis",
)
```

Example 35 (python):
```python
# here we do a 1-vs-all DE test, which compares each cell type with all others
# this returns the concatenation of all 1 vs all results, contained in a DataFrame
change_per_cluster_de = census_model.differential_expression(
    adata=census_model.adata[census_model.adata.obs["assay"] == "10x 3' v3"],
    groupby="cell_type",
    all_stats=False,
)
```

Example 36 (unknown):
```unknown
INFO     Received view of anndata, making copy.
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 37 (python):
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

Example 38 (python):
```python
change_per_cluster_de = change_per_cluster_de.join(census_model.adata.var, how="inner")
change_per_cluster_de = change_per_cluster_de[
    change_per_cluster_de[["scale1", "scale2"]].max(axis=1) > 1e-4
]
change_per_cluster_de.head(20)
```

Example 39 (python):
```python
# This cell extracts list of top 5 upregulated genes for every cell-type
marker_genes = (
    change_per_cluster_de.reset_index()
    .loc[lambda x: x.comparison.isin(cell_types.associated_test.values)]
    .groupby("comparison")
    .apply(
        lambda x: x.sort_values("lfc_mean", ascending=False).iloc[:5]
    )  # Select top 5 DE genes per comparison
    .reset_index(drop=True)[["feature_name", "soma_joinid"]]
    .drop_duplicates()
)
```

Example 40 (unknown):
```unknown
census = cellxgene_census.open_soma(census_version="2023-12-15")
```

Example 41 (python):
```python
# This cell extracts list of top 5 upregulated genes for every cell-type
marker_genes = (
    change_per_cluster_de.reset_index()
    .loc[lambda x: x.comparison.isin(cell_types.associated_test.values)]
    .groupby("comparison")
    .apply(
        lambda x: x.sort_values("lfc_mean", ascending=False).iloc[:5]
    )  # Select top 5 DE genes per comparison
    .reset_index(drop=True)[["feature_name", "soma_joinid"]]
    .drop_duplicates()
)
```

Example 42 (python):
```python
adata = cellxgene_census.get_anndata(
    census=census,
    organism="Homo sapiens",
    var_coords=marker_genes["soma_joinid"].to_list(),
    obs_coords=census_model.adata.obs.loc[
        census_model.adata.obs["assay"] == "10x 3' v3", "soma_joinid"
    ].to_list(),
    column_names={
        "obs": [
            "soma_joinid",
            "dataset_id",
            "assay",
            "cell_type",
            "disease",
            "donor_id",
            "observation_joinid",
            "sex",
            "suspension_type",
            "tissue",
            "raw_sum",
            "nnz",
            "raw_mean_nnz",
            "raw_variance_nnz",
            "n_measured_vars",
        ]
    },
)
```

Example 43 (unknown):
```unknown
[2024-09-22 12:28:20.596] [tiledbsoma] [Process: 154] [Thread: 2320] [warning] [TileDB-SOMA::ManagedQuery] [obs] Invalid column selected: observation_joinid
```

Example 44 (python):
```python
adata.var.index = adata.var["feature_id"]
```

Example 45 (python):
```python
np.all(
    adata.obs["dataset_id"].values
    == census_model.adata.obs.loc[census_model.adata.obs["assay"] == "10x 3' v3", "dataset_id"]
)
```

Example 46 (python):
```python
adata_log = adata[adata.obs.cell_type.isin(cell_types.index.values)].copy()
sc.pp.normalize_total(adata_log)
sc.pp.log1p(adata_log)
sc.pl.dotplot(
    adata_log,
    marker_genes["feature_name"].to_list(),
    groupby="cell_type",
    gene_symbols="feature_name",
    standard_scale="var",
)
```

---

## Integrating datasets with scVI in R — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/r/scvi_in_R.html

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

Example 2 (python):
```python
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

Example 3 (python):
```python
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

Example 5 (python):
```python
adata <- convertFormat(pbmc, from="seurat", to="anndata", main_layer="counts", drop_single_values=FALSE)
print(adata) # Note generally in Python, dataset conventions are obs x var
```

Example 6 (unknown):
```unknown
AnnData object with n_obs × n_vars = 2638 × 2000
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'seurat_annotations', 'percent.mt'
    var: 'vst.mean', 'vst.variance', 'vst.variance.expected', 'vst.variance.standardized', 'vst.variable'
```

Example 7 (python):
```python
# run setup_anndata
scvi$model$SCVI$setup_anndata(adata)

# create the model
model = scvi$model$SCVI(adata)

# train the model
model$train()

# to specify the number of epochs when training:
# model$train(max_epochs = as.integer(400))
```

Example 8 (unknown):
```unknown
# get the latent represenation
latent = model$get_latent_representation()

# put it back in our original Seurat object
latent <- as.matrix(latent)
rownames(latent) = colnames(pbmc)
pbmc[["scvi"]] <- CreateDimReducObject(embeddings = latent, key = "scvi_", assay = DefaultAssay(pbmc))
```

Example 9 (unknown):
```unknown
# Find clusters, then run UMAP, and visualize
pbmc <- FindNeighbors(pbmc, dims = 1:10, reduction = "scvi")
pbmc <- FindClusters(pbmc, resolution =1)

pbmc <- RunUMAP(pbmc, dims = 1:10, reduction = "scvi", n.components = 2)

DimPlot(pbmc, reduction = "umap", pt.size = 3)
```

Example 10 (unknown):
```unknown
Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck

Number of nodes: 2638
Number of edges: 91574

Running Louvain algorithm...
Maximum modularity in 10 random starts: 0.7180
Number of communities: 9
Elapsed time: 0 seconds
```

Example 11 (python):
```python
adata$obs$insert(adata$obs$shape[1], "seurat_clusters", pbmc[["seurat_clusters"]][,1])
```

Example 12 (unknown):
```unknown
differential_expression()
```

Example 13 (unknown):
```unknown
seurat_clusters
```

Example 14 (python):
```python
DE <- model$differential_expression(adata, groupby="seurat_clusters", group1 = "1", group2 = "2")
```

Example 15 (python):
```python
print(DE$head())
```

Example 16 (unknown):
```unknown
proba_de  proba_not_de  bayes_factor        scale1    scale2  ...  raw_normalized_mean2  is_de_fdr_0.05  comparison  group1  group2
S100A9    1.0000        0.0000     18.420681  4.506278e-04  0.032313  ...            402.134918            True      1 vs 2       1       2
LTB       1.0000        0.0000     18.420681  1.823797e-02  0.000625  ...              4.501131            True      1 vs 2       1       2
TNNT1     0.9998        0.0002      8.516943  5.922994e-07  0.000195  ...              0.781376            True      1 vs 2       1       2
TYMP      0.9998        0.0002      8.516943  4.944333e-04  0.004283  ...             46.068295            True      1 vs 2       1       2
IL7R      0.9998        0.0002      8.516943  4.791361e-03  0.000243  ...              1.657865            True      1 vs 2       1       2

[5 rows x 22 columns]
```

Example 17 (unknown):
```unknown
data("ifnb")

# use seurat for variable gene selection 
ifnb <- NormalizeData(ifnb, normalization.method = "LogNormalize", scale.factor = 10000)
ifnb[["percent.mt"]] <- PercentageFeatureSet(ifnb, pattern = "^MT-")
ifnb <- subset(ifnb, subset = nFeature_RNA > 200 & nFeature_RNA < 2500 & percent.mt < 5)
ifnb <- FindVariableFeatures(ifnb, selection.method = "vst", nfeatures = 2000)
top2000 <- head(VariableFeatures(ifnb), 2000)
ifnb <- ifnb[top2000]
```

Example 18 (python):
```python
adata <- convertFormat(ifnb, from="seurat", to="anndata", main_layer="counts", drop_single_values=FALSE)
print(adata)
```

Example 19 (unknown):
```unknown
AnnData object with n_obs × n_vars = 13997 × 2000
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'stim', 'seurat_annotations', 'percent.mt'
    var: 'vst.mean', 'vst.variance', 'vst.variance.expected', 'vst.variance.standardized', 'vst.variable'
```

Example 20 (unknown):
```unknown
AnnData object with n_obs × n_vars = 13997 × 2000
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'stim', 'seurat_annotations', 'percent.mt'
    var: 'vst.mean', 'vst.variance', 'vst.variance.expected', 'vst.variance.standardized', 'vst.variable'
```

Example 21 (python):
```python
# run setup_anndata, use column stim for batch
scvi$model$SCVI$setup_anndata(adata, batch_key = 'stim')

# create the model
model = scvi$model$SCVI(adata)

# train the model
model$train()

# to specify the number of epochs when training:
# model$train(max_epochs = as.integer(400))
```

Example 22 (unknown):
```unknown
# get the latent represenation
latent = model$get_latent_representation()

# put it back in our original Seurat object
latent <- as.matrix(latent)
rownames(latent) = colnames(ifnb)
ifnb[["scvi"]] <- CreateDimReducObject(embeddings = latent, key = "scvi_", assay = DefaultAssay(ifnb))
```

Example 23 (unknown):
```unknown
library(cowplot)
# for jupyter notebook
options(repr.plot.width=10, repr.plot.height=8)

ifnb <- RunUMAP(ifnb, dims = 1:10, reduction = "scvi", n.components = 2)
p1 <- DimPlot(ifnb, reduction = "umap", group.by = "stim", pt.size=2)
plot_grid(p1)
```

Example 24 (unknown):
```unknown
options(repr.plot.width=12, repr.plot.height=10)

FeaturePlot(ifnb, features = c("SELL", "CREM", "CD8A", "GNLY", "CD79A", "FCGR3A", 
    "CCL2", "PPBP"), min.cutoff = "q9")
```

Example 25 (unknown):
```unknown
FeaturePlot(ifnb, features = c("GNLY", "IFI6"), split.by = "stim", max.cutoff = 3, 
    cols = c("grey", "red"))
```

Example 26 (python):
```python
sI <- sessionInfo()
sI$loadedOnly <- NULL
print(sI, locale=FALSE)
```

Example 27 (unknown):
```unknown
R version 4.0.3 (2020-10-10)
Platform: x86_64-conda-linux-gnu (64-bit)
Running under: Ubuntu 16.04.6 LTS

Matrix products: default
BLAS/LAPACK: /data/yosef2/users/jhong/miniconda3/envs/r_tutorial/lib/libopenblasp-r0.3.12.so

attached base packages:
[1] stats     graphics  grDevices utils     datasets  methods   base     

other attached packages:
[1] cowplot_1.1.1             sceasy_0.0.6             
[3] reticulate_1.22           stxBrain.SeuratData_0.1.1
[5] pbmc3k.SeuratData_3.1.4   ifnb.SeuratData_3.0.0    
[7] SeuratData_0.2.1          SeuratObject_4.0.2       
[9] Seurat_4.0.4
```

---

## Use pretrained models of scVI-hub for Tahoe100M — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/hub/Tahoe100.html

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
  - Perform Integration Analysis#
- Performing Differential Expression in scVI#
- Future Work#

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

Example 1 (python):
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
```

Example 2 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 3 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 4 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 5 (unknown):
```unknown
tahoe_hubmodel = scvi.hub.HubModel.pull_from_huggingface_hub(
    repo_name="vevotx/Tahoe-100M-SCVI-v1", cache_dir="."
)
```

Example 6 (unknown):
```unknown
# This will be a bit long to scroll, but has all the info
# tahoe_hubmodel
```

Example 7 (unknown):
```unknown
tahoe = tahoe_hubmodel.model
tahoe
```

Example 8 (unknown):
```unknown
INFO     Loading model...                                                                                          
INFO     File ./models--vevotx--Tahoe-100M-SCVI-v1/snapshots/b5283a73fbbed812a95264ace360da538b20af89/model.pt     
         already downloaded
```

Example 9 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: nb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: True
```

Example 10 (python):
```python
tahoe.adata
```

Example 11 (python):
```python
AnnData object with n_obs × n_vars = 95624334 × 62710
    obs: 'sample', 'species', 'gene_count', 'tscp_count', 'mread_count', 'bc1_wind', 'bc2_wind', 'bc3_wind', 'bc1_well', 'bc2_well', 'bc3_well', 'id', 'drugname_drugconc', 'drug', 'INT_ID', 'NUM.SNPS', 'NUM.READS', 'demuxlet_call', 'BEST.LLK', 'NEXT.LLK', 'DIFF.LLK.BEST.NEXT', 'BEST.POSTERIOR', 'SNG.POSTERIOR', 'SNG.BEST.LLK', 'SNG.NEXT.LLK', 'SNG.ONLY.POSTERIOR', 'DBL.BEST.LLK', 'DIFF.LLK.SNG.DBL', 'sublibrary', 'BARCODE', 'pcnt_mito', 'S_score', 'G2M_score', 'phase', 'pass_filter', 'dataset', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size', 'plate', 'Cell_Name_Vevo', 'Cell_ID_Cellosaur', 'observed_lib_size'
    var: 'gene_id', 'genome', 'SUB_LIB_ID'
    uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
    obsm: 'X_latent_qzm', 'X_latent_qzv', 'scvi_latent_qzm', 'scvi_latent_qzv'
    layers: 'counts'
```

Example 12 (unknown):
```unknown
tahoe.view_anndata_setup()
```

Example 13 (unknown):
```unknown
Anndata setup with scvi-tools version 1.3.2.
```

Example 14 (unknown):
```unknown
Setup via `SCVI.setup_anndata` with arguments:
```

Example 15 (unknown):
```unknown
{
│   'layer': 'counts',
│   'batch_key': None,
│   'labels_key': None,
│   'size_factor_key': 'tscp_count',
│   'categorical_covariate_keys': None,
│   'continuous_covariate_keys': None
}
```

Example 16 (unknown):
```unknown
Summary Statistics           
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━┓
┃     Summary Stat Key     ┃  Value   ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━┩
│         n_batch          │    1     │
│         n_cells          │ 95624334 │
│ n_extra_categorical_covs │    0     │
│ n_extra_continuous_covs  │    0     │
│         n_labels         │    1     │
│       n_latent_qzm       │    10    │
│       n_latent_qzv       │    10    │
│          n_vars          │  62710   │
└──────────────────────────┴──────────┘
```

Example 17 (python):
```python
Data Registry                        
┏━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃   Registry Key    ┃         scvi-tools Location          ┃
┡━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│         X         │        adata.layers['counts']        │
│       batch       │       adata.obs['_scvi_batch']       │
│      labels       │      adata.obs['_scvi_labels']       │
│    latent_qzm     │    adata.obsm['scvi_latent_qzm']     │
│    latent_qzv     │    adata.obsm['scvi_latent_qzv']     │
│    minify_type    │ adata.uns['_scvi_adata_minify_type'] │
│ observed_lib_size │    adata.obs['observed_lib_size']    │
│    size_factor    │       adata.obs['tscp_count']        │
└───────────────────┴──────────────────────────────────────┘
```

Example 18 (python):
```python
batch State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃     Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_batch'] │     0      │          0          │
└──────────────────────────┴────────────┴─────────────────────┘
```

Example 19 (python):
```python
labels State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃      Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_labels'] │     0      │          0          │
└───────────────────────────┴────────────┴─────────────────────┘
```

Example 20 (python):
```python
# from pprint import pprint
# pprint(tahoe.registry)
```

Example 21 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
latent = tahoe.get_latent_representation()
tahoe.adata.obsm[SCVI_LATENT_KEY] = latent
latent.shape
```

Example 22 (unknown):
```unknown
(95624334, 10)
```

Example 23 (python):
```python
# we visualize a subset of the results to avoid meaningless overplotting.
subset_adata = tahoe.adata[np.random.randint(0, tahoe.adata.shape[0], (1_000_000,))]
subset_adata
```

Example 24 (python):
```python
View of AnnData object with n_obs × n_vars = 1000000 × 62710
    obs: 'sample', 'species', 'gene_count', 'tscp_count', 'mread_count', 'bc1_wind', 'bc2_wind', 'bc3_wind', 'bc1_well', 'bc2_well', 'bc3_well', 'id', 'drugname_drugconc', 'drug', 'INT_ID', 'NUM.SNPS', 'NUM.READS', 'demuxlet_call', 'BEST.LLK', 'NEXT.LLK', 'DIFF.LLK.BEST.NEXT', 'BEST.POSTERIOR', 'SNG.POSTERIOR', 'SNG.BEST.LLK', 'SNG.NEXT.LLK', 'SNG.ONLY.POSTERIOR', 'DBL.BEST.LLK', 'DIFF.LLK.SNG.DBL', 'sublibrary', 'BARCODE', 'pcnt_mito', 'S_score', 'G2M_score', 'phase', 'pass_filter', 'dataset', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size', 'plate', 'Cell_Name_Vevo', 'Cell_ID_Cellosaur', 'observed_lib_size'
    var: 'gene_id', 'genome', 'SUB_LIB_ID'
    uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
    obsm: 'X_latent_qzm', 'X_latent_qzv', 'scvi_latent_qzm', 'scvi_latent_qzv', 'X_scVI'
    layers: 'counts'
```

Example 25 (python):
```python
subset_adata.X.shape
```

Example 26 (unknown):
```unknown
(1000000, 62710)
```

Example 27 (python):
```python
import gc

gc.collect()
```

Example 28 (python):
```python
tahoe.adata.obs.head()
```

Example 29 (python):
```python
# confuison table of plates and cell type (they are spread evently)
pd.crosstab(subset_adata.obs.plate, subset_adata.obs.Cell_ID_Cellosaur)
```

Example 30 (python):
```python
# integration of drugs and cell type (certain type of cancer are given certian type of drugs)
df = subset_adata.obs.groupby(["drug", "Cell_ID_Cellosaur"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Cell_ID_Cellosaur")
plt.ylabel("drug")
```

Example 31 (unknown):
```unknown
Text(0, 0.5, 'drug')
```

Example 32 (unknown):
```unknown
gc.collect()
```

Example 33 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(subset_adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(subset_adata, min_dist=0.3)
```

Example 34 (python):
```python
# because we have so many drugs, we wont plot the umap here
# sc.pl.umap(
#    subset_adata,
#    color=["drug"],
#    frameon=False,
# )
```

Example 35 (python):
```python
sc.pl.umap(
    subset_adata,
    color=["plate", "Cell_ID_Cellosaur"],
    ncols=2,
    frameon=False,
)
```

Example 36 (python):
```python
subset_adata2 = subset_adata[np.random.randint(0, subset_adata.shape[0], (100_000,))]
subset_adata2
```

Example 37 (python):
```python
View of AnnData object with n_obs × n_vars = 100000 × 62710
    obs: 'sample', 'species', 'gene_count', 'tscp_count', 'mread_count', 'bc1_wind', 'bc2_wind', 'bc3_wind', 'bc1_well', 'bc2_well', 'bc3_well', 'id', 'drugname_drugconc', 'drug', 'INT_ID', 'NUM.SNPS', 'NUM.READS', 'demuxlet_call', 'BEST.LLK', 'NEXT.LLK', 'DIFF.LLK.BEST.NEXT', 'BEST.POSTERIOR', 'SNG.POSTERIOR', 'SNG.BEST.LLK', 'SNG.NEXT.LLK', 'SNG.ONLY.POSTERIOR', 'DBL.BEST.LLK', 'DIFF.LLK.SNG.DBL', 'sublibrary', 'BARCODE', 'pcnt_mito', 'S_score', 'G2M_score', 'phase', 'pass_filter', 'dataset', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size', 'plate', 'Cell_Name_Vevo', 'Cell_ID_Cellosaur', 'observed_lib_size'
    var: 'gene_id', 'genome', 'SUB_LIB_ID'
    uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid', 'neighbors', 'umap', 'plate_colors', 'Cell_ID_Cellosaur_colors'
    obsm: 'X_latent_qzm', 'X_latent_qzv', 'scvi_latent_qzm', 'scvi_latent_qzv', 'X_scVI', 'X_umap'
    layers: 'counts'
    obsp: 'distances', 'connectivities'
```

Example 38 (python):
```python
# run PCA then generate UMAP plots (here no results will be shown as no raw data exists)
sc.tl.pca(subset_adata2)
sc.pp.neighbors(subset_adata2, n_pcs=50, n_neighbors=50)
sc.tl.umap(subset_adata2, min_dist=0.1)
```

Example 39 (python):
```python
# sc.pl.umap(
#    subset_adata2,
#    color=["plate", "Cell_ID_Cellosaur"],
#    frameon=False,
# )
```

Example 40 (python):
```python
# neighbors were already computed using scVI
SCVI_CLUSTERS_KEY = "leiden_scVI"
sc.tl.leiden(subset_adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)
```

Example 41 (python):
```python
sc.pl.umap(
    subset_adata,
    color=[SCVI_CLUSTERS_KEY],
    frameon=False,
)
```

Example 42 (python):
```python
# integration of leiden clsuters and cell type
df = subset_adata.obs.groupby(["leiden_scVI", "Cell_ID_Cellosaur"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Cell_ID_Cellosaur")
plt.ylabel("leiden_scVI")
```

Example 43 (unknown):
```unknown
Text(0, 0.5, 'leiden_scVI')
```

Example 44 (unknown):
```unknown
gc.collect()
```

Example 45 (unknown):
```unknown
tahoe.save("tahoe_tmp", save_anndata=True, overwrite=True)
```

Example 46 (python):
```python
tahoe_loaded = scvi.model.SCVI.load("tahoe_tmp", adata=tahoe.adata)
```

Example 47 (unknown):
```unknown
INFO     File tahoe_tmp/model.pt already downloaded
```

Example 48 (python):
```python
tahoe_loaded.minify_adata(minified_data_type="latent_posterior_parameters_with_counts")
```

Example 49 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup                             
INFO     Generating sequential column names                                                                        
INFO     Generating sequential column names
```

Example 50 (unknown):
```unknown
# predict on drug?
tahoe_scanvi = scvi.model.SCANVI.from_scvi_model(
    tahoe_loaded,
    unlabeled_category="Unknown",
    labels_key="drug",
)
```

Example 51 (python):
```python
tahoe_loaded.adata.X
```

Example 52 (unknown):
```unknown
<Compressed Sparse Row sparse matrix of dtype 'float64'
	with 0 stored elements and shape (95624334, 62710)>
```

Example 53 (unknown):
```unknown
# tahoe_scanvi.train(max_epochs=5,batch_size=64) #this fails in the workstation
```

Example 54 (python):
```python
predictions = tahoe_scanvi.predict(subset_adata)
subset_adata.obs["predictions_scanvi"] = predictions
# predictions
```

Example 55 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 56 (python):
```python
df = subset_adata.obs.groupby(["drug", "predictions_scanvi"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
```

Example 57 (python):
```python
print("The overall Accuracy is:", np.round(np.trace(norm_df), 2))
```

Example 58 (unknown):
```unknown
The overall Accuracy is: 0.63
```

Example 59 (python):
```python
SCANVI_LATENT_KEY = "X_scanVI"
# latent_scanvi = tahoe_scanvi.get_latent_representation(subset_adata2)
# subset_adata2.obsm[SCANVI_LATENT_KEY] = latent_scanvi
```

Example 60 (python):
```python
# use scVI latent space for UMAP generation
# sc.pp.neighbors(subset_adata2, use_rep=SCANVI_LATENT_KEY)
# sc.tl.umap(subset_adata2, min_dist=0.3)
```

Example 61 (python):
```python
# sc.pl.umap(
#    subset_adata2,
#    color=["plate", "Cell_ID_Cellosaur"],
#    ncols=2,
#    frameon=False,
# )
```

Example 62 (python):
```python
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    subset_adata2,
    batch_key="plate",
    label_key="Cell_ID_Cellosaur",
    embedding_obsm_keys=["X_pca", "X_scVI"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 63 (unknown):
```unknown
INFO     50 clusters consist of a single batch or are too small. Skip.
INFO     50 clusters consist of a single batch or are too small. Skip.
```

Example 64 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 65 (unknown):
```unknown
<plottable.table.Table at 0x7f036c17d670>
```

Example 66 (python):
```python
tahoe.adata.obs["drug"].value_counts().head()
```

Example 67 (unknown):
```unknown
drug
DMSO_TF                    2205786
Adagrasib                  1433284
Afatinib                    696323
Almonertinib (mesylate)     592031
Cytarabine                  551715
Name: count, dtype: int64
```

Example 68 (python):
```python
tahoe.adata.obs["Cell_ID_Cellosaur"].value_counts().head()
```

Example 69 (unknown):
```unknown
Cell_ID_Cellosaur
CVCL_0546    6040371
CVCL_0459    5736238
CVCL_0480    4089586
CVCL_1285    3307302
CVCL_0399    3013246
Name: count, dtype: int64
```

Example 70 (python):
```python
cell_line = "CVCL_0459"
cell_cycle = "G2M"

drug1 = "Harringtonine"
cell_idx1 = np.logical_and(
    tahoe.adata.obs["Cell_ID_Cellosaur"] == cell_line,
    tahoe.adata.obs["drug"] == drug1,
    tahoe.adata.obs["phase"] == cell_cycle,
)
print(sum(cell_idx1), "cells from drug", drug1)

drug2 = "DMSO_TF"
cell_idx2 = np.logical_and(
    tahoe.adata.obs["Cell_ID_Cellosaur"] == cell_line,
    tahoe.adata.obs["drug"] == drug2,
    tahoe.adata.obs["phase"] == cell_cycle,
)
print(sum(cell_idx2), "cells of drug", drug2)
```

Example 71 (python):
```python
17297 cells from drug Harringtonine
126345 cells of drug DMSO_TF
```

Example 72 (unknown):
```unknown
de_change = tahoe.differential_expression(
    idx1=cell_idx1,
    idx2=cell_idx2,
    all_stats=True,
    batch_correction=True,
    mode="change",
    delta=0.05,
    pseudocounts=1e-12,
)
```

Example 73 (python):
```python
de_change["log10_pscore"] = np.log10(de_change["proba_not_de"] + 1e-6)
de_change = de_change.join(tahoe.adata.var, how="inner")
de_change = de_change.loc[np.max(de_change[["scale1", "scale2"]], axis=1) > 1e-4]
de_change.head()
```

Example 74 (python):
```python
gene_annotations = sc.queries.biomart_annotations(
    org="hsapiens",
    attrs=["ensembl_gene_id", "gene_biotype"],
)
```

Example 75 (unknown):
```unknown
gene_annotations.index = gene_annotations["ensembl_gene_id"]
gene_annotation_dict = gene_annotations["gene_biotype"].to_dict()
```

Example 76 (unknown):
```unknown
# gene_annotations.head()
```

Example 77 (unknown):
```unknown
de_change["Biotype"] = [gene_annotation_dict.pop(i, "Unannotated") for i in de_change["gene_id"]]
de_change["Biotype"].value_counts()
```

Example 78 (unknown):
```unknown
Biotype
protein_coding                        2763
lncRNA                                  89
transcribed_unprocessed_pseudogene       4
Unannotated                              3
Mt_rRNA                                  2
misc_RNA                                 1
transcribed_unitary_pseudogene           1
Name: count, dtype: int64
```

Example 79 (python):
```python
import plotnine as p9

(
    p9.ggplot(de_change, p9.aes("lfc_mean", "-log10_pscore", color="Biotype"))
    + p9.geom_point(
        de_change.query("Biotype == 'protein_coding'"), alpha=0.5
    )  # Plot other genes with transparence
    + p9.xlim(-5, 5)  # Set x limits
    + p9.ylim(0, 2.5)  # Set y limits
    + p9.geom_point(de_change.query("Biotype != 'protein_coding'"))
    + p9.labs(x="LFC mean", y="Significance score (higher is more significant)")
)
```

Example 80 (unknown):
```unknown
upregulated_genes = de_change.loc[de_change["lfc_median"] > 0, ["gene_id"]].head(4)
```

Example 81 (unknown):
```unknown
upregulated_genes
```

Example 82 (unknown):
```unknown
upregulated_genes.index
```

Example 83 (unknown):
```unknown
Index(['CXCL3', 'KLF10', 'PIM3', 'NFKBIB'], dtype='object', name='gene_name')
```

Example 84 (python):
```python
# get the generated expression from the minified model (will take very long time)
# tahoe.adata[:, upregulated_genes.index] = tahoe.get_normalized_expression(
#    gene_list=list(upregulated_genes.index), n_samples=10
# )
```

---

## Train a scVI model using Lamin — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/custom_dl/lamin.html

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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (python):
```python
# os.system("lamin init --storage ./lamindb_collection")
import lamindb as ln
# ln.setup.init()
```

Example 6 (unknown):
```unknown
pbmc_dataset = scvi.data.pbmc_dataset(
    save_path=".",
    remove_extracted_data=True,
)
```

Example 7 (python):
```python
INFO     File ./gene_info_pbmc.csv already downloaded                                                              
INFO     File ./pbmc_metadata.pickle already downloaded                                                            
INFO     File ./pbmc8k/filtered_gene_bc_matrices.tar.gz already downloaded                                         
INFO     Extracting tar file                                                                                       
INFO     Removing extracted data at ./pbmc8k/filtered_gene_bc_matrices                                             
INFO     File ./pbmc4k/filtered_gene_bc_matrices.tar.gz already downloaded                                         
INFO     Extracting tar file                                                                                       
INFO     Removing extracted data at ./pbmc4k/filtered_gene_bc_matrices
```

Example 8 (unknown):
```unknown
pbmc_seurat_v4_cite_seq = scvi.data.pbmc_seurat_v4_cite_seq(save_path=".")
```

Example 9 (unknown):
```unknown
INFO     File ./pbmc_seurat_v4.h5ad already downloaded
```

Example 10 (unknown):
```unknown
pbmc_seurat_v4_cite_seq.obs["batch"] = pbmc_seurat_v4_cite_seq.obs.Phase
```

Example 11 (unknown):
```unknown
pbmc_seurat_v4_cite_seq.obs["batch"] = pbmc_seurat_v4_cite_seq.obs["batch"].astype("str")
pbmc_dataset.obs["batch"] = pbmc_dataset.obs["batch"].astype("str")
```

Example 12 (python):
```python
import numpy as np

gene_intersection = np.intersect1d(
    pbmc_dataset.var.gene_symbols.values, pbmc_seurat_v4_cite_seq.var.index.values
)
pbmc_dataset_filtered = pbmc_dataset[:, pbmc_dataset.var["gene_symbols"].isin(gene_intersection)]
pbmc_seurat_v4_cite_seq_filtered = pbmc_seurat_v4_cite_seq[
    :, pbmc_seurat_v4_cite_seq.var_names.isin(gene_intersection)
]
```

Example 13 (python):
```python
pbmc_dataset_filtered.var_names = pbmc_dataset_filtered.var["gene_symbols"].values
```

Example 14 (unknown):
```unknown
pbmc_dataset_filtered.obs["cell_type"] = pbmc_dataset_filtered.obs["str_labels"].astype("str")
pbmc_dataset_filtered.obs.loc[
    pbmc_dataset_filtered.obs["cell_type"] == "FCGR3A+ Monocytes", "cell_type"
] = "Monocytes"
pbmc_dataset_filtered.obs.loc[
    pbmc_dataset_filtered.obs["cell_type"] == "CD14+ Monocytes", "cell_type"
] = "Monocytes"
pbmc_dataset_filtered.obs.loc[
    pbmc_dataset_filtered.obs["cell_type"] == "Megakaryocytes", "cell_type"
] = "Other"
```

Example 15 (unknown):
```unknown
pbmc_dataset_filtered
```

Example 16 (unknown):
```unknown
AnnData object with n_obs × n_vars = 11990 × 3315
    obs: 'n_counts', 'batch', 'labels', 'str_labels', 'cell_type'
    var: 'gene_symbols', 'n_counts-0', 'n_counts-1', 'n_counts'
    uns: 'cell_types'
    obsm: 'design', 'raw_qc', 'normalized_qc', 'qc_pc'
```

Example 17 (unknown):
```unknown
pbmc_dataset_filtered.obs["cell_type"].value_counts()
```

Example 18 (unknown):
```unknown
cell_type
CD4 T cells        4996
Monocytes          2578
B cells            1621
CD8 T cells        1448
Other               551
NK cells            457
Dendritic Cells     339
Name: count, dtype: int64
```

Example 19 (unknown):
```unknown
pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] = pbmc_seurat_v4_cite_seq_filtered.obs[
    "celltype.l1"
].astype("str")
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "other", "cell_type"
] = "Other"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "B", "cell_type"
] = "B cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "DC", "cell_type"
] = "Dendritic Cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "NK", "cell_type"
] = "NK cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "CD4 T", "cell_type"
] = "CD4 T cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "CD8 T", "cell_type"
] = "CD8 T cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "Mono", "cell_type"
] = "Monocytes"
```

Example 20 (unknown):
```unknown
pbmc_seurat_v4_cite_seq_filtered
```

Example 21 (unknown):
```unknown
AnnData object with n_obs × n_vars = 152094 × 3315
    obs: 'nCount_ADT', 'nFeature_ADT', 'nCount_RNA', 'nFeature_RNA', 'orig.ident', 'lane', 'donor', 'time', 'celltype.l1', 'celltype.l2', 'celltype.l3', 'Phase', 'nCount_SCT', 'nFeature_SCT', 'X_index', 'total_counts', 'total_counts_mt', 'pct_counts_mt', 'Protein log library size', 'Number proteins detected', 'RNA log library size', 'batch', 'cell_type'
    var: 'mt'
    obsm: 'protein_counts'
```

Example 22 (unknown):
```unknown
pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"].value_counts()
```

Example 23 (unknown):
```unknown
cell_type
Monocytes          47217
CD4 T cells        40245
CD8 T cells        24399
NK cells           15384
B cells            13192
other T             5828
Dendritic Cells     3488
Other               2341
Name: count, dtype: int64
```

Example 24 (unknown):
```unknown
→ created Transform('hUtoQ4gffICo0000'), started new Run('miLp7BSR...') at 2025-05-08 09:03:42 UTC
```

Example 25 (unknown):
```unknown
artifact1 = ln.Artifact.from_anndata(pbmc_dataset_filtered, key="part_one1.h5ad").save()
artifact2 = ln.Artifact.from_anndata(pbmc_seurat_v4_cite_seq_filtered, key="part_two1.h5ad").save()

collection = ln.Collection([artifact1, artifact2], key="gather")
collection.save()
```

Example 26 (unknown):
```unknown
Collection(uid='WYhawczHOi6K1dYG0004', is_latest=True, key='gather', hash='wPM0DpO-bWnuNH5Kqd1zEA', space_id=1, created_by_id=1, run_id=1, created_at=2025-05-08 09:03:45 UTC)
```

Example 27 (unknown):
```unknown
# We load the collection to see it consists of many h5ad files
artifacts = collection.artifacts.all()
artifacts.df()
```

Example 28 (unknown):
```unknown
batch_keys = "batch"
datamodule = MappedCollectionDataModule(
    collection,
    batch_key=batch_keys,
    batch_size=1024,
    shuffle=True,
    join="inner",
)
```

Example 29 (python):
```python
print(datamodule.n_obs, datamodule.n_vars, datamodule.n_batch)
```

Example 30 (unknown):
```unknown
164084 3315 5
```

Example 31 (unknown):
```unknown
# Init the model
model = scvi.model.SCVI(registry=datamodule.registry)
```

Example 32 (python):
```python
# Training the model
import gc

gc.collect()
start = time.time()
model.train(
    max_epochs=100,
    batch_size=1024,
    plan_kwargs={"lr": 0.003, "compile": False},
    early_stopping=False,
    datamodule=datamodule.inference_dataloader(),
)
end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
```

Example 33 (unknown):
```unknown
Elapsed time: 485.27 seconds
```

Example 34 (unknown):
```unknown
model.history["elbo_train"].tail()
```

Example 35 (unknown):
```unknown
# Save the model
model.save("lamin_model", save_anndata=False, overwrite=True, datamodule=datamodule)
```

Example 36 (unknown):
```unknown
model.history.keys()
```

Example 37 (unknown):
```unknown
dict_keys(['kl_weight', 'train_loss_step', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train'])
```

Example 38 (unknown):
```unknown
# The way to extract the internal model analysis is by the inference_dataloader
# Datamodule will always require to pass it into all downstream functions.
inference_dataloader = datamodule.inference_dataloader()
latent = model.get_latent_representation(dataloader=inference_dataloader)
```

Example 39 (python):
```python
# We extract the adata of the model, to be able to use it for plot umaps
# To save time we could also select a sub set of it
adata = collection.load(join="inner")
```

Example 40 (python):
```python
adata.obsm["scvi"] = latent
```

Example 41 (python):
```python
# We can now generate the neighbors and the UMAP.
sc.pp.neighbors(adata, use_rep="scvi", key_added="scvi")
sc.tl.umap(adata, neighbors_key="scvi")
```

Example 42 (python):
```python
sc.pl.umap(adata, color=batch_keys, title="batch_SCVI")
```

Example 43 (python):
```python
sc.pl.umap(adata, color="cell_type", title="cell_type_SCVI")
```

Example 44 (unknown):
```unknown
labels_keys = "cell_type"
datamodule_scanvi = MappedCollectionDataModule(
    collection,
    batch_key=batch_keys,
    label_key=labels_keys,
    batch_size=1024,
    shuffle=True,
    model_name="SCANVI",
    join="inner",
)
```

Example 45 (unknown):
```unknown
164084 3315 5 9
```

Example 46 (python):
```python
print(
    datamodule_scanvi.n_obs,
    datamodule_scanvi.n_vars,
    datamodule_scanvi.n_batch,
    datamodule_scanvi.n_labels,
)
```

Example 47 (python):
```python
# We can now create the scanVI model object and train it:
datamodule_scanvi.setup(stage="train")
model_scanvi = scvi.model.SCANVI(
    adata=None,
    registry=datamodule_scanvi.registry,
    datamodule=datamodule_scanvi,
)
```

Example 48 (python):
```python
# Training the model
import gc

gc.collect()
start3 = time.time()
model_scanvi.train(
    max_epochs=20,
    batch_size=1024,
    plan_kwargs={"lr": 0.01, "compile": False},
    early_stopping=False,
    n_samples_per_label=100,
    datamodule=datamodule_scanvi,
)
end3 = time.time()
print(f"Elapsed time: {end3 - start3:.2f} seconds")
```

Example 49 (unknown):
```unknown
INFO     Training for 20 epochs.
Elapsed time: 135.02 seconds
```

Example 50 (unknown):
```unknown
# Save the model
model_scanvi.save(
    "lamin_scanvi_model", save_anndata=False, overwrite=True, datamodule=datamodule_scanvi
)
```

Example 51 (unknown):
```unknown
model_scanvi.history.keys()
```

Example 52 (unknown):
```unknown
dict_keys(['train_loss_step', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train', 'train_classification_loss', 'train_accuracy', 'train_f1_score', 'train_calibration_error'])
```

Example 53 (unknown):
```unknown
model_scanvi.history["train_accuracy"].tail()
```

Example 54 (unknown):
```unknown
# The way to extract the internal model analysis is by the inference_dataloader
# Datamodule will always require to pass it into all downstream functions.
inference_scanvi_dataloader = datamodule_scanvi.inference_dataloader()
latent_scanvi = model_scanvi.get_latent_representation(dataloader=inference_scanvi_dataloader)
```

Example 55 (python):
```python
adata.obsm["scanvi"] = latent_scanvi
```

Example 56 (python):
```python
# We can now generate the neighbors and the UMAP.
sc.pp.neighbors(adata, use_rep="scanvi", key_added="scanvi")
sc.tl.umap(adata, neighbors_key="scanvi")
```

Example 57 (python):
```python
sc.pl.umap(adata, color=batch_keys, title="batch_SCANVI")
```

Example 58 (python):
```python
sc.pl.umap(adata, color="cell_type", title="cell_type_SCANVI")
```

Example 59 (python):
```python
adata.obs["predictions_scanvi"] = model_scanvi.predict(
    dataloader=inference_scanvi_dataloader, batch_size=1024
)
```

Example 60 (python):
```python
df = adata.obs.groupby(["cell_type", "predictions_scanvi"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 61 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 62 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 63 (python):
```python
scvi.model.SCVI.setup_anndata(adata, batch_key="batch", layer="counts")
```

Example 64 (python):
```python
# model_census3 = scvi.model.SCVI.load("census_model", adata=adata)
model_census3 = scvi.model.SCVI(adata)
```

Example 65 (python):
```python
start2 = time.time()
model_census3.train(
    max_epochs=100,
)
end2 = time.time()
print(f"Elapsed time: {end2 - start2:.2f} seconds")
```

Example 66 (unknown):
```unknown
Elapsed time: 548.92 seconds
```

Example 67 (unknown):
```unknown
model_census3.history["elbo_train"].tail()
```

Example 68 (python):
```python
adata.obsm["scvi_non_dataloder"] = model_census3.get_latent_representation()
```

Example 69 (python):
```python
sc.pp.neighbors(adata, use_rep="scvi_non_dataloder", key_added="scvi_non_dataloder")
sc.tl.umap(adata, neighbors_key="scvi_non_dataloder")
```

Example 70 (python):
```python
sc.pl.umap(adata, color="batch", title="batch_SCVI_adata")
```

Example 71 (python):
```python
sc.pl.umap(adata, color="cell_type", title="cell_type_SCVI_adata")
```

Example 72 (unknown):
```unknown
AnnData object with n_obs × n_vars = 164084 × 3315
    obs: 'batch', 'cell_type', 'artifact_uid', 'predictions_scanvi', '_scvi_batch', '_scvi_labels'
    uns: 'scvi', 'umap', 'batch_colors', 'cell_type_colors', 'scanvi', 'log1p', '_scvi_uuid', '_scvi_manager_uuid', 'scvi_non_dataloder'
    obsm: 'scvi', 'X_umap', 'scanvi', 'scvi_non_dataloder'
    layers: 'counts'
    obsp: 'scvi_distances', 'scvi_connectivities', 'scanvi_distances', 'scanvi_connectivities', 'scvi_non_dataloder_distances', 'scvi_non_dataloder_connectivities'
```

Example 73 (python):
```python
scvi.model.SCANVI.setup_anndata(
    adata,
    layer="counts",
    labels_key="cell_type",
    unlabeled_category="label_0",
    batch_key=batch_keys,
)
```

Example 74 (python):
```python
# model_census4 = scvi.model.SCVI.load("census_model", adata=adata)
model_census4 = scvi.model.SCANVI(adata)
```

Example 75 (python):
```python
start4 = time.time()
model_census4.train(
    max_epochs=100,
)
end4 = time.time()
print(f"Elapsed time: {end4 - start4:.2f} seconds")
```

Example 76 (unknown):
```unknown
INFO     Training for 100 epochs.
Elapsed time: 1110.17 seconds
```

Example 77 (unknown):
```unknown
model_census4.history["train_accuracy"].tail()
```

Example 78 (python):
```python
adata.obsm["scanvi_non_dataloder"] = model_census4.get_latent_representation()
```

Example 79 (python):
```python
sc.pp.neighbors(adata, use_rep="scanvi_non_dataloder", key_added="scanvi_non_dataloder")
sc.tl.umap(adata, neighbors_key="scanvi_non_dataloder")
```

Example 80 (python):
```python
sc.pl.umap(adata, color=["batch"], title=["SCANVI__non_dataloder_" + x for x in ["batch"]])
```

Example 81 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCANVI_non_dataloder")
```

Example 82 (python):
```python
adata.obs["predictions_scanvi_non_dataloder"] = model_census4.predict()
```

Example 83 (python):
```python
df = (
    adata.obs.groupby(["cell_type", "predictions_scanvi_non_dataloder"])
    .size()
    .unstack(fill_value=0)
)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 84 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 85 (python):
```python
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adata,
    batch_key="batch",
    label_key="cell_type",
    embedding_obsm_keys=["X_pca", "scvi", "scanvi", "scvi_non_dataloder", "scanvi_non_dataloder"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 86 (unknown):
```unknown
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
```

Example 87 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 88 (unknown):
```unknown
<plottable.table.Table at 0x7438a6749940>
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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
# download preprocessed dataset
adata_path = os.path.join(save_dir.name, "lung_atlas_preprocessed.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://figshare.com/ndownloader/files/52859312",
)
adata
```

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 32472 × 2000
    obs: 'dataset', 'location', 'nGene', 'nUMI', 'patientGroup', 'percent.mito', 'protocol', 'sanger_type', 'size_factors', 'sampling_method', 'batch', 'cell_type', 'donor'
    var: 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'hvg'
    layers: 'counts'
```

Example 9 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
```

Example 10 (python):
```python
model = scvi.model.SCVI(adata, n_layers=2, n_latent=30, gene_likelihood="nb")
```

Example 11 (unknown):
```unknown
model.train()
```

Example 12 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
adata.obsm[SCVI_LATENT_KEY] = model.get_latent_representation()
```

Example 13 (python):
```python
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.leiden(adata)
```

Example 14 (python):
```python
sc.tl.umap(adata, min_dist=0.3)
sc.pl.umap(
    adata,
    color=["batch", "leiden"],
    frameon=False,
    ncols=1,
)
```

Example 15 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
    ncols=1,
)
```

Example 16 (python):
```python
scanvi_model = scvi.model.SCANVI.from_scvi_model(
    model,
    adata=adata,
    labels_key="cell_type",
    unlabeled_category="Unknown",
)
```

Example 17 (unknown):
```unknown
scanvi_model.train(max_epochs=20, n_samples_per_label=100)
```

Example 18 (unknown):
```unknown
INFO     Training for 20 epochs.
```

Example 19 (python):
```python
SCANVI_LATENT_KEY = "X_scANVI"
adata.obsm[SCANVI_LATENT_KEY] = scanvi_model.get_latent_representation(adata)
```

Example 20 (python):
```python
sc.pp.neighbors(adata, use_rep=SCANVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 21 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_type"],
    frameon=False,
    ncols=1,
)
```

Example 22 (unknown):
```unknown
cLISI, Silhouette labels
```

Example 23 (unknown):
```unknown
iLISI, Silhouette batch
```

Example 24 (python):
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

Example 25 (unknown):
```unknown
INFO     17 clusters consist of a single batch or are too small. Skip.
INFO     17 clusters consist of a single batch or are too small. Skip.
INFO     17 clusters consist of a single batch or are too small. Skip.
```

Example 26 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 27 (unknown):
```unknown
<plottable.table.Table at 0x735f99073ef0>
```

Example 28 (python):
```python
df = bm.get_results(min_max_scale=False)
print(df)
```

Example 29 (unknown):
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

## Reference mapping with SCVI-Tools — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/multimodal/scarches_scvi_tools.html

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
  - Update with query#
  - Analyze reference and query#
- Reference mapping with TOTALVI#
  - Assemble data#
  - Train reference#
  - Update with query#
  - Impute protein data for query and visualize#
  - Visualize reference and query#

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

Example 2 (python):
```python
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

Example 3 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (unknown):
```unknown
Last run with scvi-tools version: 1.0.3
```

Example 5 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 6 (python):
```python
pancreas_adata_path = os.path.join(save_dir.name, "pancreas.h5ad")

pancreas_adata = sc.read(
    pancreas_adata_path,
    backup_url="https://figshare.com/ndownloader/files/24539828",
)
pancreas_adata
```

Example 7 (unknown):
```unknown
AnnData object with n_obs × n_vars = 16382 × 19093
    obs: 'tech', 'celltype', 'size_factors'
    layers: 'counts'
```

Example 8 (python):
```python
pancreas_adata.obs["tech"].value_counts()
```

Example 9 (unknown):
```unknown
tech
inDrop3       3605
smartseq2     2394
celseq2       2285
inDrop1       1937
inDrop2       1724
smarter       1492
inDrop4       1303
celseq        1004
fluidigmc1     638
Name: count, dtype: int64
```

Example 10 (python):
```python
query_mask = np.array([s in ["smartseq2", "celseq2"] for s in pancreas_adata.obs["tech"]])

pancreas_ref = pancreas_adata[~query_mask].copy()
pancreas_query = pancreas_adata[query_mask].copy()
```

Example 11 (python):
```python
sc.pp.highly_variable_genes(pancreas_ref, n_top_genes=2000, batch_key="tech", subset=True)

pancreas_query = pancreas_query[:, pancreas_ref.var_names].copy()
```

Example 12 (unknown):
```unknown
scvi.model.SCVI.setup_anndata(pancreas_ref, batch_key="tech", layer="counts")
```

Example 13 (unknown):
```unknown
scvi_ref = scvi.model.SCVI(
    pancreas_ref,
    use_layer_norm="both",
    use_batch_norm="none",
    encode_covariates=True,
    dropout_rate=0.2,
    n_layers=2,
)
scvi_ref.train()
```

Example 14 (unknown):
```unknown
Epoch 1/400:   0%|          | 0/400 [00:00<?, ?it/s]
Epoch 2/400:   0%|          | 1/400 [00:00<06:28,  1.03it/s, v_num=1, train_loss_step=971, train_loss_epoch=1.3e+3]
Epoch 400/400: 100%|██████████| 400/400 [03:10<00:00,  2.08it/s, v_num=1, train_loss_step=696, train_loss_epoch=787]
Epoch 400/400: 100%|██████████| 400/400 [03:10<00:00,  2.10it/s, v_num=1, train_loss_step=696, train_loss_epoch=787]
```

Example 15 (python):
```python
SCVI_LATENT_KEY = "X_scVI"

pancreas_ref.obsm[SCVI_LATENT_KEY] = scvi_ref.get_latent_representation()
sc.pp.neighbors(pancreas_ref, use_rep=SCVI_LATENT_KEY)
sc.tl.leiden(pancreas_ref)
sc.tl.umap(pancreas_ref)
```

Example 16 (python):
```python
sc.pl.umap(
    pancreas_ref,
    color=["tech", "celltype"],
    frameon=False,
    ncols=1,
)
```

Example 17 (unknown):
```unknown
scvi_ref_path = os.path.join(save_dir.name, "pancreas_scvi_ref")
scvi_ref.save(scvi_ref_path, overwrite=True)
```

Example 18 (unknown):
```unknown
prepare_query_anndata
```

Example 19 (unknown):
```unknown
# both are valid
scvi.model.SCVI.prepare_query_anndata(pancreas_query, scvi_ref_path)
scvi.model.SCVI.prepare_query_anndata(pancreas_query, scvi_ref)
```

Example 20 (unknown):
```unknown
INFO     File /tmp/tmp2qkhcse5/pancreas_scvi_ref/model.pt already downloaded                                       
INFO     Found 100.0% reference vars in query data.                                                                
INFO     Found 100.0% reference vars in query data.
```

Example 21 (unknown):
```unknown
# both are valid
scvi_query = scvi.model.SCVI.load_query_data(
    pancreas_query,
    scvi_ref_path,
)
scvi_query = scvi.model.SCVI.load_query_data(
    pancreas_query,
    scvi_ref,
)
```

Example 22 (unknown):
```unknown
INFO     File /tmp/tmp2qkhcse5/pancreas_scvi_ref/model.pt already downloaded
```

Example 23 (unknown):
```unknown
weight_decay
```

Example 24 (unknown):
```unknown
scvi_query.train(max_epochs=200, plan_kwargs={"weight_decay": 0.0})
pancreas_query.obsm[SCVI_LATENT_KEY] = scvi_query.get_latent_representation()
```

Example 25 (unknown):
```unknown
Epoch 1/200:   0%|          | 1/200 [00:00<00:37,  5.25it/s, v_num=1, train_loss_step=1.98e+3, train_loss_epoch=1.94e+3]
Epoch 2/200:   0%|          | 1/200 [00:00<00:37,  5.25it/s, v_num=1, train_loss_step=1.98e+3, train_loss_epoch=1.94e+3]
Epoch 4/200:   2%|▏         | 3/200 [00:00<00:37,  5.26it/s, v_num=1, train_loss_step=1.91e+3, train_loss_epoch=1.88e+3]Epoch 200/200: 100%|██████████| 200/200 [00:37<00:00,  5.32it/s, v_num=1, train_loss_step=1.87e+3, train_loss_epoch=1.75e+3]
Epoch 200/200: 100%|██████████| 200/200 [00:37<00:00,  5.31it/s, v_num=1, train_loss_step=1.87e+3, train_loss_epoch=1.75e+3]
```

Example 26 (python):
```python
sc.pp.neighbors(pancreas_query, use_rep=SCVI_LATENT_KEY)
sc.tl.leiden(pancreas_query)
sc.tl.umap(pancreas_query)
```

Example 27 (python):
```python
sc.pl.umap(
    pancreas_query,
    color=["tech", "celltype"],
    frameon=False,
    ncols=1,
)
```

Example 28 (unknown):
```unknown
pancreas_full = anndata.concat([pancreas_query, pancreas_ref])
pancreas_full
```

Example 29 (unknown):
```unknown
AnnData object with n_obs × n_vars = 16382 × 2000
    obs: 'tech', 'celltype', 'size_factors', '_scvi_batch', '_scvi_labels', 'leiden'
    obsm: 'X_scVI', 'X_umap'
    layers: 'counts'
```

Example 30 (unknown):
```unknown
pancreas_full.obsm[SCVI_LATENT_KEY] = scvi_query.get_latent_representation(pancreas_full)
```

Example 31 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 32 (python):
```python
sc.pp.neighbors(pancreas_full, use_rep=SCVI_LATENT_KEY)
sc.tl.leiden(pancreas_full)
sc.tl.umap(pancreas_full)
```

Example 33 (python):
```python
sc.pl.umap(
    pancreas_full,
    color=["tech", "celltype"],
    frameon=False,
    ncols=1,
)
```

Example 34 (python):
```python
scvi_model = SCVI(adata_ref, **arches_params)
scvi_model.train()
scanvi_model = SCANVI.from_scvi_model(scvi_model, unlabeled_category="Unknown")
scanvi_model.train()
```

Example 35 (unknown):
```unknown
SCANVI.from_scvi_model
```

Example 36 (unknown):
```unknown
setup_anndata
```

Example 37 (python):
```python
SCANVI_LABELS_KEY = "labels_scanvi"

pancreas_ref.obs[SCANVI_LABELS_KEY] = pancreas_ref.obs["celltype"].values
```

Example 38 (python):
```python
# unlabeled category does not exist in adata.obs[labels_key]
# so all cells are treated as labeled
scanvi_ref = scvi.model.SCANVI.from_scvi_model(
    scvi_ref,
    unlabeled_category="Unknown",
    labels_key=SCANVI_LABELS_KEY,
)
```

Example 39 (unknown):
```unknown
scanvi_ref.train(max_epochs=20, n_samples_per_label=100)
```

Example 40 (unknown):
```unknown
INFO     Training for 20 epochs.
Epoch 1/20:   0%|          | 0/20 [00:00<?, ?it/s]
Epoch 2/20:   5%|▌         | 1/20 [00:01<00:20,  1.08s/it, v_num=1, train_loss_step=969, train_loss_epoch=896]
Epoch 20/20: 100%|██████████| 20/20 [00:21<00:00,  1.11s/it, v_num=1, train_loss_step=811, train_loss_epoch=864]
Epoch 20/20: 100%|██████████| 20/20 [00:21<00:00,  1.10s/it, v_num=1, train_loss_step=811, train_loss_epoch=864]
```

Example 41 (python):
```python
SCANVI_LATENT_KEY = "X_scANVI"

pancreas_ref.obsm[SCANVI_LATENT_KEY] = scanvi_ref.get_latent_representation()
sc.pp.neighbors(pancreas_ref, use_rep=SCANVI_LATENT_KEY)
sc.tl.leiden(pancreas_ref)
sc.tl.umap(pancreas_ref)
```

Example 42 (python):
```python
sc.pl.umap(
    pancreas_ref,
    color=["tech", "celltype"],
    frameon=False,
    ncols=1,
)
```

Example 43 (unknown):
```unknown
scanvi_ref_path = os.path.join(save_dir.name, "pancreas_scanvi_ref")
scanvi_ref.save(scanvi_ref_path, overwrite=True)
```

Example 44 (unknown):
```unknown
# again a no-op in this tutorial, but good practice to use
scvi.model.SCANVI.prepare_query_anndata(pancreas_query, scanvi_ref_path)
```

Example 45 (unknown):
```unknown
INFO     File /tmp/tmp2qkhcse5/pancreas_scanvi_ref/model.pt already downloaded                                     
INFO     Found 100.0% reference vars in query data.
```

Example 46 (python):
```python
adata_query.obs["labels_scanvi"]
```

Example 47 (unknown):
```unknown
load_query_data
```

Example 48 (python):
```python
adata_query
```

Example 49 (unknown):
```unknown
scanvi_query = scvi.model.SCANVI.load_query_data(pancreas_query, scanvi_ref_path)
```

Example 50 (unknown):
```unknown
INFO     File /tmp/tmp2qkhcse5/pancreas_scanvi_ref/model.pt already downloaded
```

Example 51 (unknown):
```unknown
scanvi_query.train(
    max_epochs=100,
    plan_kwargs={"weight_decay": 0.0},
    check_val_every_n_epoch=10,
)
```

Example 52 (unknown):
```unknown
INFO     Training for 100 epochs.
Epoch 1/100:   0%|          | 0/100 [00:00<?, ?it/s]
Epoch 2/100:   1%|          | 1/100 [00:00<00:30,  3.21it/s, v_num=1, train_loss_step=2e+3, train_loss_epoch=1.95e+3]
Epoch 11/100:  10%|█         | 10/100 [00:03<00:29,  3.05it/s, v_num=1, train_loss_step=1.77e+3, train_loss_epoch=1.81e+3]
Epoch 100/100: 100%|██████████| 100/100 [00:31<00:00,  3.02it/s, v_num=1, train_loss_step=1.76e+3, train_loss_epoch=1.75e+3]
Epoch 100/100: 100%|██████████| 100/100 [00:31<00:00,  3.19it/s, v_num=1, train_loss_step=1.76e+3, train_loss_epoch=1.75e+3]
```

Example 53 (unknown):
```unknown
SCANVI_PREDICTIONS_KEY = "predictions_scanvi"

pancreas_query.obsm[SCANVI_LATENT_KEY] = scanvi_query.get_latent_representation()
pancreas_query.obs[SCANVI_PREDICTIONS_KEY] = scanvi_query.predict()
```

Example 54 (python):
```python
df = pancreas_query.obs.groupby(["celltype", SCANVI_PREDICTIONS_KEY]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 55 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 56 (unknown):
```unknown
pancreas_full = anndata.concat([pancreas_query, pancreas_ref], label="batch")
pancreas_full
```

Example 57 (unknown):
```unknown
AnnData object with n_obs × n_vars = 16382 × 2000
    obs: 'tech', 'celltype', 'size_factors', '_scvi_batch', '_scvi_labels', 'leiden', 'labels_scanvi', 'batch'
    obsm: 'X_scVI', 'X_umap', 'X_scANVI'
    layers: 'counts'
```

Example 58 (unknown):
```unknown
pancreas_full.obs["batch"] = pancreas_full.obs["batch"].cat.rename_categories(
    ["Query", "Reference"]
)
```

Example 59 (python):
```python
full_predictions = scanvi_query.predict(pancreas_full)
print(f"Acc: {np.mean(full_predictions == pancreas_full.obs['celltype'])}")

pancreas_full.obs[SCANVI_PREDICTIONS_KEY] = full_predictions
```

Example 60 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
Acc: 0.9717372726162862
```

Example 61 (python):
```python
sc.pp.neighbors(pancreas_full, use_rep=SCANVI_LATENT_KEY)
sc.tl.leiden(pancreas_full)
sc.tl.umap(pancreas_full)
```

Example 62 (python):
```python
sc.pl.umap(
    pancreas_full,
    color=["tech", "celltype"],
    frameon=False,
    ncols=1,
)
```

Example 63 (python):
```python
ax = sc.pl.umap(
    pancreas_full,
    frameon=False,
    show=False,
)
sc.pl.umap(
    pancreas_full[: pancreas_query.n_obs],
    color=[SCANVI_PREDICTIONS_KEY],
    frameon=False,
    title="Query predictions",
    ax=ax,
    alpha=0.7,
)

ax = sc.pl.umap(
    pancreas_full,
    frameon=False,
    show=False,
)
sc.pl.umap(
    pancreas_full[: pancreas_query.n_obs],
    color=["celltype"],
    frameon=False,
    title="Query observed cell types",
    ax=ax,
    alpha=0.7,
)
```

Example 64 (unknown):
```unknown
pbmc_ref = scvi.data.pbmcs_10x_cite_seq(save_path=save_dir.name)
```

Example 65 (unknown):
```unknown
INFO     Downloading file at /tmp/tmp2qkhcse5/pbmc_10k_protein_v3.h5ad                                             
Downloading...: 24938it [00:00, 99295.94it/s]                              
INFO     Downloading file at /tmp/tmp2qkhcse5/pbmc_5k_protein_v3.h5ad                                              
Downloading...: 100%|██████████| 18295/18295.0 [00:00<00:00, 89430.22it/s]
```

Example 66 (python):
```python
pbmc_query = scvi.data.dataset_10x("pbmc_10k_v3", save_path=save_dir.name)
pbmc_query.obs["batch"] = "PBMC 10k (RNA only)"
# put matrix of zeros for protein expression (considered missing)
pro_exp = pbmc_ref.obsm["protein_expression"]
data = np.zeros((pbmc_query.n_obs, pro_exp.shape[1]))
pbmc_query.obsm["protein_expression"] = pd.DataFrame(
    columns=pro_exp.columns, index=pbmc_query.obs_names, data=data
)
```

Example 67 (unknown):
```unknown
INFO     Downloading file at /tmp/tmp2qkhcse5/pbmc_10k_v3/filtered_feature_bc_matrix.h5                            
Downloading...: 37492it [00:02, 15069.46it/s]
```

Example 68 (python):
```python
scrub = scr.Scrublet(pbmc_query.X)
doublet_scores, predicted_doublets = scrub.scrub_doublets()
pbmc_query = pbmc_query[~predicted_doublets].copy()

pbmc_query.var["mt"] = pbmc_query.var_names.str.startswith(
    "MT-"
)  # annotate the group of mitochondrial genes as 'mt'
sc.pp.calculate_qc_metrics(pbmc_query, qc_vars=["mt"], percent_top=None, log1p=False, inplace=True)
pbmc_query = pbmc_query[pbmc_query.obs.pct_counts_mt < 15, :].copy()
```

Example 69 (javascript):
```javascript
Preprocessing...
Simulating doublets...
Embedding transcriptomes using PCA...
Calculating doublet scores...
Automatically set threshold at doublet score = 0.32
Detected doublet rate = 4.9%
Estimated detectable doublet fraction = 56.4%
Overall doublet rate:
	Expected   = 10.0%
	Estimated  = 8.8%
Elapsed time: 10.2 seconds
```

Example 70 (unknown):
```unknown
pbmc_full = anndata.concat([pbmc_ref, pbmc_query])
```

Example 71 (python):
```python
pbmc_ref = pbmc_full[
    np.logical_or(pbmc_full.obs.batch == "PBMC5k", pbmc_full.obs.batch == "PBMC10k")
].copy()
pbmc_query = pbmc_full[pbmc_full.obs.batch == "PBMC 10k (RNA only)"].copy()
```

Example 72 (python):
```python
sc.pp.highly_variable_genes(
    pbmc_ref,
    n_top_genes=4000,
    flavor="seurat_v3",
    batch_key="batch",
    subset=True,
)
```

Example 73 (unknown):
```unknown
pbmc_query = pbmc_query[:, pbmc_ref.var_names].copy()
```

Example 74 (unknown):
```unknown
scvi.model.TOTALVI.setup_anndata(
    pbmc_ref, batch_key="batch", protein_expression_obsm_key="protein_expression"
)
```

Example 75 (python):
```python
INFO     Using column names from columns of adata.obsm['protein_expression']
```

Example 76 (unknown):
```unknown
totalvi_ref = scvi.model.TOTALVI(pbmc_ref, use_layer_norm="both", use_batch_norm="none")
```

Example 77 (unknown):
```unknown
INFO     Computing empirical prior initialization for protein background.
```

Example 78 (unknown):
```unknown
totalvi_ref.train()
```

Example 79 (unknown):
```unknown
Epoch 16/400:   4%|▍         | 15/400 [00:06<02:32,  2.52it/s, v_num=1, train_loss_step=1.2e+3, train_loss_epoch=1.27e+3] Epoch 400/400: 100%|██████████| 400/400 [02:42<00:00,  2.42it/s, v_num=1, train_loss_step=1.23e+3, train_loss_epoch=1.23e+3]
Epoch 400/400: 100%|██████████| 400/400 [02:42<00:00,  2.47it/s, v_num=1, train_loss_step=1.23e+3, train_loss_epoch=1.23e+3]
```

Example 80 (python):
```python
TOTALVI_LATENT_KEY = "X_totalVI"

pbmc_ref.obsm[TOTALVI_LATENT_KEY] = totalvi_ref.get_latent_representation()
sc.pp.neighbors(pbmc_ref, use_rep=TOTALVI_LATENT_KEY)
sc.tl.umap(pbmc_ref, min_dist=0.4)
```

Example 81 (python):
```python
sc.pl.umap(pbmc_ref, color=["batch"], frameon=False, ncols=1, title="Reference")
```

Example 82 (unknown):
```unknown
totalvi_ref_path = os.path.join(save_dir.name, "pbmc_totalvi_ref")
totalvi_ref.save(totalvi_ref_path, overwrite=True)
```

Example 83 (unknown):
```unknown
scvi.model.TOTALVI.prepare_query_anndata(pbmc_query, totalvi_ref_path)
totalvi_query = scvi.model.TOTALVI.load_query_data(
    pbmc_query,
    totalvi_ref_path,
)
```

Example 84 (unknown):
```unknown
INFO     File /tmp/tmp2qkhcse5/pbmc_totalvi_ref/model.pt already downloaded                                        
INFO     Found 100.0% reference vars in query data.                                                                
INFO     File /tmp/tmp2qkhcse5/pbmc_totalvi_ref/model.pt already downloaded                                        
INFO     Found batches with missing protein expression                                                             
INFO     Computing empirical prior initialization for protein background.
```

Example 85 (unknown):
```unknown
totalvi_query.train(200, plan_kwargs={"weight_decay": 0.0})
```

Example 86 (unknown):
```unknown
Epoch 7/200:   3%|▎         | 6/200 [00:02<01:33,  2.08it/s, v_num=1, train_loss_step=1.53e+3, train_loss_epoch=1.6e+3] Epoch 147/200:  73%|███████▎  | 146/200 [01:07<00:23,  2.28it/s, v_num=1, train_loss_step=1.58e+3, train_loss_epoch=1.51e+3]Epoch 00147: reducing learning rate of group 0 to 2.4000e-03.
Epoch 161/200:  80%|████████  | 161/200 [01:14<00:18,  2.17it/s, v_num=1, train_loss_step=1.49e+3, train_loss_epoch=1514.25]
Monitored metric elbo_validation did not improve in the last 45 records. Best score: 1500.559. Signaling Trainer to stop.
```

Example 87 (python):
```python
pbmc_query.obsm[TOTALVI_LATENT_KEY] = totalvi_query.get_latent_representation()
sc.pp.neighbors(pbmc_query, use_rep=TOTALVI_LATENT_KEY)
sc.tl.umap(pbmc_query, min_dist=0.4)
```

Example 88 (unknown):
```unknown
transform_batch
```

Example 89 (unknown):
```unknown
_, imputed_proteins = totalvi_query.get_normalized_expression(
    pbmc_query,
    n_samples=10,
    return_mean=True,
    transform_batch=["PBMC10k", "PBMC5k"],
)
```

Example 90 (python):
```python
pbmc_query.obs = pd.concat([pbmc_query.obs, imputed_proteins], axis=1)

sc.pl.umap(
    pbmc_query,
    color=imputed_proteins.columns,
    frameon=False,
    ncols=3,
)
```

Example 91 (unknown):
```unknown
pbmc_full = anndata.concat([pbmc_query, pbmc_ref])
```

Example 92 (python):
```python
pbmc_full.obsm[TOTALVI_LATENT_KEY] = totalvi_query.get_latent_representation(pbmc_full)
sc.pp.neighbors(pbmc_full, use_rep=TOTALVI_LATENT_KEY)
sc.tl.umap(pbmc_full, min_dist=0.3)
```

Example 93 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup                             
INFO     Found batches with missing protein expression
```

Example 94 (unknown):
```unknown
_, imputed_proteins_all = totalvi_query.get_normalized_expression(
    pbmc_full,
    n_samples=10,
    return_mean=True,
    transform_batch=["PBMC10k", "PBMC5k"],
)

for p in imputed_proteins_all.columns:
    pbmc_full.obs[p] = imputed_proteins_all[p].to_numpy().copy()
```

Example 95 (python):
```python
perm_inds = np.random.permutation(np.arange(pbmc_full.n_obs))
sc.pl.umap(
    pbmc_full[perm_inds],
    color=["batch"],
    frameon=False,
    ncols=1,
    title="Reference and query",
)
```

Example 96 (python):
```python
ax = sc.pl.umap(
    pbmc_full,
    color="batch",
    groups=["PBMC 10k (RNA only)"],
    frameon=False,
    ncols=1,
    title="Reference and query",
    alpha=0.4,
)
```

Example 97 (python):
```python
sc.pl.umap(
    pbmc_full,
    color=imputed_proteins_all.columns,
    frameon=False,
    ncols=3,
    vmax="p99",
)
```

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

Example 2 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection
```

Example 3 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 5 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 6 (python):
```python
adata = scvi.data.heart_cell_atlas_subsampled(save_path=".")
```

Example 7 (unknown):
```unknown
INFO     File ./hca_subsampled_20k.h5ad already downloaded
```

Example 8 (python):
```python
sc.pp.filter_genes(adata, min_counts=3)
```

Example 9 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 10 (python):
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

Example 11 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 1200
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'cell_type_colors', 'log1p', 'hvg'
    layers: 'counts'
```

Example 12 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    categorical_covariate_keys=["cell_source", "donor"],
    continuous_covariate_keys=["percent_mito", "percent_ribo"],
)
```

Example 13 (python):
```python
# model_no_multigpu = SCVI(adata)
```

Example 14 (python):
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

Example 15 (python):
```python
model = SCVI(adata)
```

Example 16 (unknown):
```unknown
datasplitter_kwargs = {}
datasplitter_kwargs["drop_dataset_tail"] = True
datasplitter_kwargs["drop_last"] = False
```

Example 17 (python):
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

Example 18 (unknown):
```unknown
multi GPU SCVI train
done
Elapsed time: 40.88 seconds
```

Example 19 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: False
```

Example 20 (unknown):
```unknown
assert model.is_trained
```

Example 21 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
latent = model.get_latent_representation()
adata.obsm[SCVI_LATENT_KEY] = latent
latent.shape
```

Example 22 (unknown):
```unknown
(18641, 10)
```

Example 23 (unknown):
```unknown
model.save("scvi_model", overwrite=True)
```

Example 24 (python):
```python
model = scvi.model.SCVI.load("scvi_model", adata=adata)
```

Example 25 (unknown):
```unknown
INFO     File scvi_model/model.pt already downloaded
```

Example 26 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: False
```

Example 27 (python):
```python
# run PCA then generate UMAP plots
sc.tl.pca(adata)
sc.pp.neighbors(adata, n_pcs=30, n_neighbors=20)
sc.tl.umap(adata, min_dist=0.3)
```

Example 28 (python):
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

Example 29 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 30 (python):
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

Example 31 (python):
```python
# neighbors were already computed using scVI
SCVI_CLUSTERS_KEY = "leiden_scVI"
sc.tl.leiden(adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)
```

Example 32 (python):
```python
sc.pl.umap(
    adata,
    color=[SCVI_CLUSTERS_KEY],
    frameon=False,
)
```

---

## CITE-seq analysis with totalVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/multimodal/totalVI.html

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
- Differential expression#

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

Example 3 (python):
```python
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

Example 5 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 6 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 7 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 8 (python):
```python
mdata_path = os.path.join(save_dir.name, "CITE-seq_pbmc_combined_preprocessed.h5mu")

# Figshare direct download URL
url = "https://figshare.com/ndownloader/files/55028843"

# Download only if file doesn't already exist
if not os.path.exists(mdata_path):
    print(f"Downloading MuData file to {mdata_path}...")
    r = requests.get(url)
    with open(mdata_path, "wb") as f:
        f.write(r.content)

# Load the MuData object
mdata = muon.read_h5mu(mdata_path)
```

Example 9 (unknown):
```unknown
Downloading MuData file to /tmp/tmp515jpgba/CITE-seq_pbmc_combined_preprocessed.h5mu...
```

Example 10 (unknown):
```unknown
setup_mudata
```

Example 11 (unknown):
```unknown
setup_anndata
```

Example 12 (unknown):
```unknown
mdata.mod["rna"].obs["batch"]
```

Example 13 (unknown):
```unknown
"rna_subset"
```

Example 14 (unknown):
```unknown
protein_layer=None
```

Example 15 (unknown):
```unknown
mdata.mod["rna"].layers["counts"]
```

Example 16 (unknown):
```unknown
MuData object with n_obs × n_vars = 13112 × 37555
  3 modalities
    rna:	13112 x 33538
      obs:	'batch'
      var:	'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:	'hvg', 'log1p'
      layers:	'counts'
    prot:	13112 x 17
    rna_subset:	13112 x 4000
      obs:	'batch'
      var:	'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:	'hvg', 'log1p'
      layers:	'counts'
```

Example 17 (unknown):
```unknown
# we need to work with dense, not sparse matricies
mdata["prot"].X = mdata["prot"].X.toarray()
mdata["rna_subset"].X = mdata["rna_subset"].X.toarray()
mdata.mod["rna_subset"].layers["counts"] = mdata.mod["rna_subset"].layers["counts"].toarray()
```

Example 18 (unknown):
```unknown
scvi.model.TOTALVI.setup_mudata(
    mdata,
    rna_layer="counts",
    protein_layer=None,
    batch_key="batch",
    modalities={
        "rna_layer": "rna_subset",
        "protein_layer": "prot",
        "batch_key": "rna_subset",
    },
)
```

Example 19 (unknown):
```unknown
model = scvi.model.TOTALVI(mdata)
```

Example 20 (unknown):
```unknown
INFO     Computing empirical prior initialization for protein background.
```

Example 21 (unknown):
```unknown
MuData object with n_obs × n_vars = 13112 × 37555
  obs:	'_scvi_labels'
  uns:	'_scvi_uuid', '_scvi_manager_uuid'
  3 modalities
    rna:	13112 x 33538
      obs:	'batch'
      var:	'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:	'hvg', 'log1p'
      layers:	'counts'
    prot:	13112 x 17
      obs:	'_scvi_batch'
    rna_subset:	13112 x 4000
      obs:	'batch', '_scvi_batch'
      var:	'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:	'hvg', 'log1p'
      layers:	'counts'
```

Example 22 (unknown):
```unknown
model.train(early_stopping=True)
```

Example 23 (python):
```python
last_val_valid = np.array(model.history["elbo_validation"])[-1]
last_val_train = np.array(model.history["elbo_train"])[-1]
global_min_loss = min(
    np.min(model.history["elbo_train"]), np.min(model.history["elbo_validation"])
)
last_max_loss = max(last_val_train, last_val_valid)[0]
global_max_loss = max(
    np.max(model.history["elbo_train"]), np.max(model.history["elbo_validation"])
)
```

Example 24 (unknown):
```unknown
# Compute the min and max of both train and validation losses
min_loss = min(min(last_val_train, last_val_valid), global_min_loss)
max_loss = max(max(last_val_train, last_val_valid), global_max_loss)
ylim_min = 0.995 * min_loss  # 0.5% below the minimum
ylim_max = min(
    global_max_loss, ylim_min + (last_max_loss - ylim_min) * 4
)  # keep it under the 25% part of figure
```

Example 25 (python):
```python
fig, ax = plt.subplots(1, 1)
model.history["elbo_train"].plot(ax=ax, label="train")
model.history["elbo_validation"].plot(ax=ax, label="validation")
if isinstance(ylim_min, (int | float)) and isinstance(ylim_max, (int | float)):
    ax.set(title="Negative ELBO over training epochs", ylim=(ylim_min, ylim_max))
else:
    ax.set(title="Negative ELBO over training epochs")
ax.legend()
```

Example 26 (python):
```python
<matplotlib.legend.Legend at 0x7fb3f10e3dd0>
```

Example 27 (unknown):
```unknown
rna = mdata.mod["rna_subset"]
protein = mdata.mod["prot"]
```

Example 28 (unknown):
```unknown
# arbitrarily store latent in rna modality
TOTALVI_LATENT_KEY = "X_totalVI"
rna.obsm[TOTALVI_LATENT_KEY] = model.get_latent_representation()
```

Example 29 (unknown):
```unknown
rna_denoised, protein_denoised = model.get_normalized_expression(n_samples=25, return_mean=True)
rna.layers["denoised_rna"] = rna_denoised
protein.layers["denoised_protein"] = protein_denoised

protein.layers["protein_foreground_prob"] = 100 * model.get_protein_foreground_probability(
    n_samples=25, return_mean=True
)
parsed_protein_names = [p.split("_")[0] for p in protein.var_names]
protein.var["clean_names"] = parsed_protein_names
mdata.update()
```

Example 30 (python):
```python
TOTALVI_CLUSTERS_KEY = "leiden_totalVI"

sc.pp.neighbors(rna, use_rep=TOTALVI_LATENT_KEY)
sc.tl.umap(rna)
sc.tl.leiden(rna, key_added=TOTALVI_CLUSTERS_KEY)
```

Example 31 (unknown):
```unknown
mdata.update()
```

Example 32 (unknown):
```unknown
MuData object with n_obs × n_vars = 13112 × 37555
  obs:	'_scvi_labels'
  uns:	'_scvi_uuid', '_scvi_manager_uuid'
  3 modalities
    rna:	13112 x 33538
      obs:	'batch'
      var:	'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:	'hvg', 'log1p'
      layers:	'counts'
    prot:	13112 x 17
      obs:	'_scvi_batch'
      var:	'clean_names'
      layers:	'denoised_protein', 'protein_foreground_prob'
    rna_subset:	13112 x 4000
      obs:	'batch', '_scvi_batch', 'leiden_totalVI'
      var:	'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:	'hvg', 'log1p', 'neighbors', 'umap', 'leiden_totalVI'
      obsm:	'X_totalVI', 'X_umap'
      layers:	'counts', 'denoised_rna'
      obsp:	'distances', 'connectivities'
```

Example 33 (unknown):
```unknown
muon.pl.embedding(
    mdata,
    basis="rna_subset:X_umap",
    color=[f"rna_subset:{TOTALVI_CLUSTERS_KEY}", "rna_subset:batch"],
    frameon=False,
    ncols=1,
)
```

Example 34 (unknown):
```unknown
max_prot_to_plot = 14
protein.var_names[:max_prot_to_plot]
```

Example 35 (unknown):
```unknown
Index(['CD3_TotalSeqB', 'CD4_TotalSeqB', 'CD8a_TotalSeqB', 'CD14_TotalSeqB',
       'CD15_TotalSeqB', 'CD16_TotalSeqB', 'CD56_TotalSeqB', 'CD19_TotalSeqB',
       'CD25_TotalSeqB', 'CD45RA_TotalSeqB', 'CD45RO_TotalSeqB',
       'PD-1_TotalSeqB', 'TIGIT_TotalSeqB', 'CD127_TotalSeqB'],
      dtype='object')
```

Example 36 (unknown):
```unknown
muon.pl.embedding(
    mdata,
    basis="rna_subset:X_umap",
    color=protein.var_names[:max_prot_to_plot],
    frameon=False,
    ncols=3,
    vmax="p99",
    wspace=0.1,
    layer="denoised_protein",
)
```

Example 37 (unknown):
```unknown
muon.pl.embedding(
    mdata,
    basis="rna_subset:X_umap",
    layer="protein_foreground_prob",
    color=protein.var_names[:max_prot_to_plot],
    frameon=False,
    ncols=3,
    vmax="p99",
    wspace=0.1,
    color_map="cividis",
)
```

Example 38 (unknown):
```unknown
de_df = model.differential_expression(
    groupby="rna_subset:leiden_totalVI", delta=0.5, batch_correction=True
)
de_df.head(5)
```

Example 39 (unknown):
```unknown
filtered_pro = {}
filtered_rna = {}
cats = rna.obs[TOTALVI_CLUSTERS_KEY].cat.categories
for c in cats:
    cid = f"{c} vs Rest"
    cell_type_df = de_df.loc[de_df.comparison == cid]
    cell_type_df = cell_type_df.sort_values("lfc_median", ascending=False)

    cell_type_df = cell_type_df[cell_type_df.lfc_median > 0]

    pro_rows = cell_type_df.index.str.contains("TotalSeqB")
    data_pro = cell_type_df.iloc[pro_rows]
    data_pro = data_pro[data_pro["bayes_factor"] > 0.7]

    data_rna = cell_type_df.iloc[~pro_rows]
    data_rna = data_rna[data_rna["bayes_factor"] > 3]
    data_rna = data_rna[data_rna["non_zeros_proportion1"] > 0.1]

    filtered_pro[c] = data_pro.index.tolist()[:3]
    filtered_rna[c] = data_rna.index.tolist()[:2]
```

Example 40 (python):
```python
sc.tl.dendrogram(rna, groupby=TOTALVI_CLUSTERS_KEY, use_rep=TOTALVI_LATENT_KEY)
# This is a bit of a hack to be able to use scanpy dendrogram with the protein data
protein.obs[TOTALVI_CLUSTERS_KEY] = rna.obs[TOTALVI_CLUSTERS_KEY]
protein.obsm[TOTALVI_LATENT_KEY] = rna.obsm[TOTALVI_LATENT_KEY]
sc.tl.dendrogram(protein, groupby=TOTALVI_CLUSTERS_KEY, use_rep=TOTALVI_LATENT_KEY)
```

Example 41 (python):
```python
sc.pl.matrixplot(
    protein,
    protein.var["clean_names"],
    groupby=TOTALVI_CLUSTERS_KEY,
    gene_symbols="clean_names",
    dendrogram=True,
    swap_axes=True,
    layer="denoised_protein",
    cmap="Greens",
    standard_scale="var",
)
```

Example 42 (python):
```python
sc.pl.umap(
    rna,
    color=[
        TOTALVI_CLUSTERS_KEY,
        "IGHD",
        "FCER1A",
        "SCT",
        "GZMH",
        "NOG",
        "FOXP3",
        "C1QA",
        "SIGLEC1",
        "XCL2",
        "GZMK",
    ],
    legend_loc="on data",
    frameon=False,
    ncols=3,
    layer="denoised_rna",
    wspace=0.2,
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
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch

torch.set_float32_matmul_precision("high")
```

Example 3 (python):
```python
adata = scvi.data.pbmc_dataset()
adata.layers["counts"] = adata.X.copy()
adata.obs["batch"] = adata.obs["batch"].astype("category")
adata
```

Example 4 (python):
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

Example 5 (unknown):
```unknown
AnnData object with n_obs × n_vars = 11990 × 3346
    obs: 'n_counts', 'batch', 'labels', 'str_labels'
    var: 'gene_symbols', 'n_counts-0', 'n_counts-1', 'n_counts'
    uns: 'cell_types'
    obsm: 'design', 'raw_qc', 'normalized_qc', 'qc_pc'
    layers: 'counts'
```

Example 6 (python):
```python
adata.var_names = adata.var["gene_symbols"]
```

Example 7 (python):
```python
adata.obs.str_labels.value_counts()  # list of classes and their observations
```

Example 8 (unknown):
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

Example 9 (python):
```python
print("# cells, # genes before filtering:", adata.shape)

sc.pp.filter_genes(adata, min_counts=3)
sc.pp.filter_cells(adata, min_counts=3)
```

Example 10 (unknown):
```unknown
# cells, # genes before filtering: (11990, 3346)
```

Example 11 (python):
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

Example 12 (unknown):
```unknown
# cells, # genes after filtering: (11990, 200)
```

Example 13 (python):
```python
scvi.model.SCANVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="batch",
    labels_key="str_labels",
    unlabeled_category="unknown",
)
```

Example 14 (python):
```python
model = scvi.model.SCANVI(adata)
model
```

Example 15 (python):
```python
ScanVI Model with the following params: 
unlabeled_category: unknown, n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, 
gene_likelihood: zinb
Training status: Not Trained
Model's adata is minified?: False
```

Example 16 (unknown):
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

Example 17 (unknown):
```unknown
INFO     Training for 100 epochs.
```

Example 18 (python):
```python
adata.obsm["X_scANVI"] = model.get_latent_representation()
```

Example 19 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adata, use_rep="X_scANVI", n_neighbors=30)
```

Example 20 (python):
```python
sc.tl.umap(adata, min_dist=0.3)
```

Example 21 (python):
```python
sc.pl.umap(adata, color=["str_labels", "batch"], ncols=2, wspace=0.4)
```

Example 22 (unknown):
```unknown
predictions, attributions = model.predict(ig_interpretability=True)
```

Example 23 (unknown):
```unknown
n_plot = 15
attributions.head(n_plot)
```

Example 24 (python):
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

Example 25 (python):
```python
predictions_class, attributions_class = model.predict(
    indices=np.where(adata.obs.str_labels == "Dendritic Cells")[0].tolist(),
    ig_interpretability=True,
)
```

Example 26 (unknown):
```unknown
attributions_class.head(n_plot)
```

Example 27 (python):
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

Example 28 (python):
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

Example 29 (python):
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

Example 30 (python):
```python
import torch.nn as nn
from scvi.utils import FastSHAP, Surrogate
from scvi.utils.fastshap import KLDivLoss, MaskLayer1d
```

Example 31 (unknown):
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

Example 32 (python):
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

Example 33 (unknown):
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

Example 34 (python):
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

Example 35 (unknown):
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

Example 36 (python):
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

Example 37 (python):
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

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.2.1
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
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

Example 8 (javascript):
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

Example 9 (python):
```python
tm_droplet.shape, tm_facs.shape
```

Example 10 (unknown):
```unknown
((11707, 20138), (4200, 22966))
```

Example 11 (python):
```python
gene_len = pd.read_csv(
    "https://raw.githubusercontent.com/chenlingantelope/HarmonizationSCANVI/master/data/gene_len.txt",
    delimiter=" ",
    header=None,
    index_col=0,
)
gene_len.head()
```

Example 12 (python):
```python
gene_len = gene_len.reindex(tm_facs.var.index).dropna()
tm_facs = tm_facs[:, gene_len.index]
assert (tm_facs.var.index == gene_len.index).sum() == tm_facs.shape[1]
tm_facs.X = tm_facs.X / gene_len[1].values * np.median(gene_len[1].values)
# round to integer
tm_facs.X = np.rint(tm_facs.X)
```

Example 13 (python):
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

Example 14 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="tech")
```

Example 15 (python):
```python
scvi_model = scvi.model.SCVI(adata, n_layers=2, n_latent=30)
```

Example 16 (unknown):
```unknown
scvi_model.train()
```

Example 17 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
adata.obsm[SCVI_LATENT_KEY] = scvi_model.get_latent_representation()
```

Example 18 (python):
```python
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 19 (python):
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

Example 20 (unknown):
```unknown
RandomForestClassifer
```

Example 21 (unknown):
```unknown
'celltype_scanvi'
```

Example 22 (unknown):
```unknown
'celltype_scanvi'
```

Example 23 (python):
```python
SCANVI_CELLTYPE_KEY = "celltype_scanvi"

adata.obs[SCANVI_CELLTYPE_KEY] = "Unknown"
ss2_mask = adata.obs["tech"] == "SS2"
adata.obs[SCANVI_CELLTYPE_KEY][ss2_mask] = adata.obs.cell_ontology_class[ss2_mask].values
```

Example 24 (python):
```python
np.unique(adata.obs[SCANVI_CELLTYPE_KEY], return_counts=True)
```

Example 25 (unknown):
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

Example 26 (python):
```python
scanvi_model = scvi.model.SCANVI.from_scvi_model(
    scvi_model,
    adata=adata,
    unlabeled_category="Unknown",
    labels_key=SCANVI_CELLTYPE_KEY,
)
```

Example 27 (unknown):
```unknown
scanvi_model.train(max_epochs=20, n_samples_per_label=100)
```

Example 28 (unknown):
```unknown
INFO     Training for 20 epochs.
```

Example 29 (python):
```python
SCANVI_LATENT_KEY = "X_scANVI"
SCANVI_PREDICTION_KEY = "C_scANVI"

adata.obsm[SCANVI_LATENT_KEY] = scanvi_model.get_latent_representation(adata)
adata.obs[SCANVI_PREDICTION_KEY] = scanvi_model.predict(adata)
```

Example 30 (python):
```python
sc.pp.neighbors(adata, use_rep=SCANVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 31 (python):
```python
# in order to make colors matchup
adata.obs.C_scANVI = pd.Categorical(
    adata.obs.C_scANVI.values, categories=adata.obs.cell_ontology_class.cat.categories
)
```

Example 32 (python):
```python
sc.pl.umap(
    adata,
    color=["cell_ontology_class", SCANVI_PREDICTION_KEY],
    frameon=False,
    ncols=1,
    palette=adata.uns["cell_ontology_class_colors"],
)
```

Example 33 (python):
```python
df = adata.obs.groupby(["cell_ontology_class", SCANVI_PREDICTION_KEY]).size().unstack(fill_value=0)
```

Example 34 (python):
```python
conf_mat = df / df.sum(axis=1).values[:, np.newaxis]
```

Example 35 (python):
```python
plt.figure(figsize=(8, 8))
_ = plt.pcolor(conf_mat)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 36 (unknown):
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

Example 3 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 4 (python):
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

Example 5 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 6 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
```

Example 7 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 8 (python):
```python
adata_path = os.path.join(save_dir.name, "packer2019.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://github.com/Munfred/wormcells-site/releases/download/packer2019/packer2019.h5ad",
)
adata
```

Example 9 (unknown):
```unknown
AnnData object with n_obs × n_vars = 89701 × 20222
    obs: 'cell', 'numi', 'time_point', 'batch', 'size_factor', 'cell_type', 'cell_subtype', 'plot_cell_type', 'raw_embryo_time', 'embryo_time', 'embryo_time_bin', 'raw_embryo_time_bin', 'lineage', 'passed_qc'
    var: 'gene_id', 'gene_name', 'gene_description'
```

Example 10 (python):
```python
display(adata.var.head().style.set_properties(subset=["gene_description"], **{"width": "600px"}))
```

Example 11 (unknown):
```unknown
scvi.data.poisson_gene_selection
```

Example 12 (unknown):
```unknown
M3Drop: dropout-based feature selection for scRNASeq
```

Example 13 (unknown):
```unknown
highly_variable                   # boolean true for chosen genes
observed_fraction_zeros	       # fraction of observed zeros per gene
expected_fraction_zeros	       # expected fraction of observed zeros per gene
prob_zero_enriched_nbatches	   # If batch_key is given, this denotes in how many batches genes are detected as zero enriched
prob_zero_enrichment	          # Probability of zero enrichment, median across batches in the case of multiple batches
prob_zero_enrichment_rank         # Rank of the gene according to probability of zero enrichment
```

Example 14 (python):
```python
scvi.data.poisson_gene_selection(adata)
adata.var.head()
```

Example 15 (python):
```python
adata = adata[:, adata.var["highly_variable"]]  # focus on selected genes
adata.layers["counts"] = adata.X.copy().tocsr()  # converts to CSR format, preserve counts

scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")  # prepare data for scVI
```

Example 16 (python):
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

Example 17 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 20 records. Best score: 2076.785. Signaling Trainer to stop.
```

Example 18 (python):
```python
# Ensure convergence
train_test_results = model.history["elbo_train"]
train_test_results["elbo_validation"] = model.history["elbo_validation"]
train_test_results.iloc[10:].plot(logy=True)  # exclude first 10 epochs
plt.show()
```

Example 19 (python):
```python
SCVI_LATENT_KEY = "X_scVI"

latent = model.get_latent_representation()
adata.obsm[SCVI_LATENT_KEY] = latent
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata)
sc.pl.umap(adata, color="cell_type")
```

Example 20 (python):
```python
# let's take a look at abundances of different cell types
adata.obs["cell_type"].value_counts()
```

Example 21 (unknown):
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

Example 22 (python):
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

Example 23 (unknown):
```unknown
4468 cells of type Ciliated_non_amphid_neuron
1732 cells of type Intestine
```

Example 24 (unknown):
```unknown
de_change = model.differential_expression(idx1=cell_idx1, idx2=cell_idx2, mode="change")
de_change
```

Example 25 (unknown):
```unknown
differential_expression
```

Example 26 (unknown):
```unknown
weights='importance'
```

Example 27 (python):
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

Example 28 (python):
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

Example 29 (python):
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

Example 30 (unknown):
```unknown
# here we do a 1-vs-all DE test, which compares each cell type with all others
# this returns the concatenation of all 1vsall results, contained in a DataFrame
change_per_cluster_de = model.differential_expression(groupby="cell_type", mode="change")
```

Example 31 (python):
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

Example 32 (python):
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

Example 33 (python):
```python
adata_log = adata[adata.obs.cell_type.isin(cell_types.index.values)].copy()
sc.pp.normalize_total(adata_log)
sc.pp.log1p(adata_log)
sc.pl.dotplot(adata_log, marker_genes, groupby="cell_type")
```

---

## Mapping human lymph node cell types to 10X Visium with Cell2location — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/spatial/cell2location_lymph_node_spatial_tutorial.html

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

Example 3 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 5 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 6 (unknown):
```unknown
results_folder = "./results/lymph_nodes_analysis/"

# create paths and names to results folders for reference regression and cell2location models
ref_run_name = f"{results_folder}/reference_signatures"
run_name = f"{results_folder}/cell2location_map"
```

Example 7 (python):
```python
adata_vis = sc.datasets.visium_sge(sample_id="V1_Human_Lymph_Node")
adata_vis.obs["sample"] = list(adata_vis.uns["spatial"].keys())[0]
```

Example 8 (python):
```python
sc.pl.spatial(color="PTPRC", gene_symbols="SYMBOL", ...)
```

Example 9 (python):
```python
adata_vis.var["SYMBOL"] = adata_vis.var_names
adata_vis.var.set_index("gene_ids", drop=True, inplace=True)
```

Example 10 (python):
```python
# find mitochondria-encoded (MT) genes
adata_vis.var["MT_gene"] = [gene.startswith("MT-") for gene in adata_vis.var["SYMBOL"]]

# remove MT genes for spatial mapping (keeping their counts in the object)
adata_vis.obsm["MT"] = adata_vis[:, adata_vis.var["MT_gene"].values].X.toarray()
adata_vis = adata_vis[:, ~adata_vis.var["MT_gene"].values]
```

Example 11 (python):
```python
# Read data
adata_ref = sc.read(
    "./data/sc.h5ad",
    backup_url="https://cell2location.cog.sanger.ac.uk/paper/integrated_lymphoid_organ_scrna/RegressionNBV4Torch_57covariates_73260cells_10237genes/sc.h5ad",
)
```

Example 12 (python):
```python
adata_ref.var["SYMBOL"] = adata_ref.var.index
adata_ref.var.set_index("GeneID-2", drop=True, inplace=True)

# delete unnecessary raw slot (to be removed in a future version of the tutorial)
del adata_ref.raw
```

Example 13 (python):
```python
selected = filter_genes(
    adata_ref, cell_count_cutoff=5, cell_percentage_cutoff2=0.03, nonz_mean_cutoff=1.12
)

# filter the object
adata_ref = adata_ref[:, selected].copy()
```

Example 14 (python):
```python
# prepare anndata for the regression model
RegressionModel.setup_anndata(
    adata=adata_ref,
    # 10X reaction / sample / batch
    batch_key="Sample",
    # cell type, covariate used for constructing signatures
    labels_key="Subset",
    # multiplicative technical effects (platform, 3' vs 5', donor effect)
    categorical_covariate_keys=["Method"],
)
mod = RegressionModel(adata_ref)
mod.view_anndata_setup()

# Use all data for training (validation not implemented yet, train_size=1)
mod.train(
    max_epochs=250,
    batch_size=2500,
    train_size=1,
    lr=0.002,
)
```

Example 15 (unknown):
```unknown
Anndata setup with scvi-tools version 1.2.0.
```

Example 16 (unknown):
```unknown
Setup via `RegressionModel.setup_anndata` with arguments:
```

Example 17 (unknown):
```unknown
{
│   'layer': None,
│   'batch_key': 'Sample',
│   'labels_key': 'Subset',
│   'categorical_covariate_keys': ['Method'],
│   'continuous_covariate_keys': None
}
```

Example 18 (unknown):
```unknown
Summary Statistics         
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃     Summary Stat Key     ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│         n_batch          │  23   │
│         n_cells          │ 73260 │
│ n_extra_categorical_covs │   1   │
│ n_extra_continuous_covs  │   0   │
│         n_labels         │  34   │
│          n_vars          │ 10237 │
└──────────────────────────┴───────┘
```

Example 19 (python):
```python
Data Registry                             
┏━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃      Registry Key      ┃            scvi-tools Location             ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│           X            │                  adata.X                   │
│         batch          │          adata.obs['_scvi_batch']          │
│ extra_categorical_covs │ adata.obsm['_scvi_extra_categorical_covs'] │
│         ind_x          │           adata.obs['_indices']            │
│         labels         │         adata.obs['_scvi_labels']          │
└────────────────────────┴────────────────────────────────────────────┘
```

Example 20 (python):
```python
batch State Registry                         
┏━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃   Source Location   ┃       Categories       ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['Sample'] │    4861STDY7135913     │          0          │
│                     │    4861STDY7135914     │          1          │
│                     │    4861STDY7208412     │          2          │
│                     │    4861STDY7208413     │          3          │
│                     │    4861STDY7462253     │          4          │
│                     │    4861STDY7462254     │          5          │
│                     │    4861STDY7462255     │          6          │
│                     │    4861STDY7462256     │          7          │
│                     │    4861STDY7528597     │          8          │
│                     │    4861STDY7528598     │          9          │
│                     │    4861STDY7528599     │         10          │
│                     │    4861STDY7528600     │         11          │
│                     │      BCP002_Total      │         12          │
│                     │      BCP003_Total      │         13          │
│                     │      BCP004_Total      │         14          │
│                     │      BCP005_Total      │         15          │
│                     │      BCP006_Total      │         16          │
│                     │      BCP008_Total      │         17          │
│                     │      BCP009_Total      │         18          │
│                     │ Human_colon_16S7255677 │         19          │
│                     │ Human_colon_16S7255678 │         20          │
│                     │ Human_colon_16S8000484 │         21          │
│                     │      Pan_T7935494      │         22          │
└─────────────────────┴────────────────────────┴─────────────────────┘
```

Example 21 (python):
```python
labels State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃   Source Location   ┃    Categories    ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['Subset'] │    B_Cycling     │          0          │
│                     │     B_GC_DZ      │          1          │
│                     │     B_GC_LZ      │          2          │
│                     │    B_GC_prePB    │          3          │
│                     │      B_IFN       │          4          │
│                     │   B_activated    │          5          │
│                     │      B_mem       │          6          │
│                     │     B_naive      │          7          │
│                     │     B_plasma     │          8          │
│                     │     B_preGC      │          9          │
│                     │     DC_CCR7+     │         10          │
│                     │     DC_cDC1      │         11          │
│                     │     DC_cDC2      │         12          │
│                     │      DC_pDC      │         13          │
│                     │       Endo       │         14          │
│                     │       FDC        │         15          │
│                     │       ILC        │         16          │
│                     │  Macrophages_M1  │         17          │
│                     │  Macrophages_M2  │         18          │
│                     │       Mast       │         19          │
│                     │    Monocytes     │         20          │
│                     │        NK        │         21          │
│                     │       NKT        │         22          │
│                     │      T_CD4+      │         23          │
│                     │    T_CD4+_TfH    │         24          │
│                     │  T_CD4+_TfH_GC   │         25          │
│                     │   T_CD4+_naive   │         26          │
│                     │  T_CD8+_CD161+   │         27          │
│                     │ T_CD8+_cytotoxic │         28          │
│                     │   T_CD8+_naive   │         29          │
│                     │     T_TIM3+      │         30          │
│                     │      T_TfR       │         31          │
│                     │      T_Treg      │         32          │
│                     │       VSMC       │         33          │
└─────────────────────┴──────────────────┴─────────────────────┘
```

Example 22 (python):
```python
extra_categorical_covs State Registry           
┏━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃   Source Location   ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['Method'] │    3GEX    │          0          │
│                     │    5GEX    │          1          │
│                     │            │                     │
└─────────────────────┴────────────┴─────────────────────┘
```

Example 23 (unknown):
```unknown
mod.plot_history(20)
```

Example 24 (python):
```python
# In this section, we export the estimated cell abundance
# (summary of the posterior distribution).
adata_ref = mod.export_posterior(
    adata_ref,
    sample_kwargs={"num_samples": 1000, "batch_size": 2500},
)

# Save model
mod.save(f"{ref_run_name}", overwrite=True)

# Save anndata object with results
adata_file = f"{ref_run_name}/sc.h5ad"
adata_ref.write(adata_file)
adata_file
```

Example 25 (python):
```python
'./results/lymph_nodes_analysis//reference_signatures/sc.h5ad'
```

Example 26 (unknown):
```unknown
mod.plot_QC()
```

Example 27 (python):
```python
mod = cell2location.models.RegressionModel.load(f"{ref_run_name}", adata_ref)
adata_file = f"{ref_run_name}/sc.h5ad"
adata_ref = sc.read_h5ad(adata_file)
```

Example 28 (python):
```python
# export estimated expression in each cluster
if "means_per_cluster_mu_fg" in adata_ref.varm.keys():
    inf_aver = adata_ref.varm["means_per_cluster_mu_fg"][
        [f"means_per_cluster_mu_fg_{i}" for i in adata_ref.uns["mod"]["factor_names"]]
    ].copy()
else:
    inf_aver = adata_ref.var[
        [f"means_per_cluster_mu_fg_{i}" for i in adata_ref.uns["mod"]["factor_names"]]
    ].copy()
inf_aver.columns = adata_ref.uns["mod"]["factor_names"]
inf_aver.iloc[0:5, 0:5]
```

Example 29 (python):
```python
# find shared genes and subset both anndata and reference signatures
intersect = np.intersect1d(adata_vis.var_names, inf_aver.index)
adata_vis = adata_vis[:, intersect].copy()
inf_aver = inf_aver.loc[intersect, :].copy()
```

Example 30 (unknown):
```unknown
N_cells_per_location
```

Example 31 (unknown):
```unknown
detection_alpha
```

Example 32 (unknown):
```unknown
N_cells_per_location
```

Example 33 (unknown):
```unknown
N_cells_per_location
```

Example 34 (unknown):
```unknown
N_cells_per_location=30
```

Example 35 (unknown):
```unknown
detection_alpha
```

Example 36 (unknown):
```unknown
detection_alpha
```

Example 37 (unknown):
```unknown
detection_alpha=200
```

Example 38 (unknown):
```unknown
detection_alpha=20
```

Example 39 (python):
```python
Cell2location.setup_anndata(adata=adata_vis, batch_key="sample")

mod = Cell2location(
    adata_vis,
    cell_state_df=inf_aver,
    # the expected average cell abundance: tissue-dependent
    # hyper-prior which can be estimated from paired histology:
    N_cells_per_location=30,
    # hyperparameter controlling normalisation of
    # within-experiment variation in RNA detection (using default here):
    detection_alpha=200,
)
mod.view_anndata_setup()

mod.train(
    max_epochs=30000,
    # train using full data (batch_size=None)
    batch_size=None,
    # use all data points in training because
    # we need to estimate cell abundance at all locations
    train_size=1,
)

# plot ELBO loss history during training, removing first 100 epochs from the plot
mod.plot_history(1000)
plt.legend(labels=["full data training"]);
```

Example 40 (unknown):
```unknown
Anndata setup with scvi-tools version 1.2.0.
```

Example 41 (unknown):
```unknown
Setup via `Cell2location.setup_anndata` with arguments:
```

Example 42 (unknown):
```unknown
{
│   'layer': None,
│   'batch_key': 'sample',
│   'labels_key': None,
│   'categorical_covariate_keys': None,
│   'continuous_covariate_keys': None
}
```

Example 43 (unknown):
```unknown
Summary Statistics         
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃     Summary Stat Key     ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│         n_batch          │   1   │
│         n_cells          │ 4035  │
│ n_extra_categorical_covs │   0   │
│ n_extra_continuous_covs  │   0   │
│         n_labels         │   1   │
│          n_vars          │ 10217 │
└──────────────────────────┴───────┘
```

Example 44 (python):
```python
Data Registry                
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃    scvi-tools Location    ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│      X       │          adata.X          │
│    batch     │ adata.obs['_scvi_batch']  │
│    ind_x     │   adata.obs['_indices']   │
│    labels    │ adata.obs['_scvi_labels'] │
└──────────────┴───────────────────────────┘
```

Example 45 (python):
```python
batch State Registry                        
┏━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃   Source Location   ┃     Categories      ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['sample'] │ V1_Human_Lymph_Node │          0          │
└─────────────────────┴─────────────────────┴─────────────────────┘
```

Example 46 (python):
```python
labels State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃      Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_labels'] │     0      │          0          │
└───────────────────────────┴────────────┴─────────────────────┘
```

Example 47 (python):
```python
# In this section, we export the estimated cell abundance (summary of the posterior distribution).
adata_vis = mod.export_posterior(
    adata_vis,
    sample_kwargs={"num_samples": 1000, "batch_size": mod.adata.n_obs},
)

# Save model
mod.save(f"{run_name}", overwrite=True)

# mod = cell2location.models.Cell2location.load(f"{run_name}", adata_vis)

# Save anndata object with results
adata_file = f"{run_name}/sp.h5ad"
adata_vis.write(adata_file)
adata_file
```

Example 48 (unknown):
```unknown
'./results/lymph_nodes_analysis//cell2location_map/sp.h5ad'
```

Example 49 (python):
```python
mod = cell2location.models.Cell2location.load(f"{run_name}", adata_vis)
adata_file = f"{run_name}/sp.h5ad"
adata_vis = sc.read_h5ad(adata_file)
```

Example 50 (unknown):
```unknown
mod.plot_QC()
```

Example 51 (unknown):
```unknown
fig = mod.plot_spatial_QC_across_batches()
```

Example 52 (python):
```python
# add 5% quantile, representing confident cell abundance, 'at least this amount is present',
# to adata.obs with nice names for plotting
adata_vis.obs[adata_vis.uns["mod"]["factor_names"]] = adata_vis.obsm["q05_cell_abundance_w_sf"]


slide = select_slide(adata_vis, "V1_Human_Lymph_Node")

# plot in spatial coordinates
with mpl.rc_context({"axes.facecolor": "black", "figure.figsize": [4.5, 5]}):
    colors = [
        "B_Cycling",
        "B_GC_LZ",
        "T_CD4+_TfH_GC",
        "FDC",
        "B_naive",
        "T_CD4+_naive",
        "B_plasma",
        "Endo",
    ]
    sc.pl.spatial(
        slide,
        cmap="magma",
        # show first 8 cell types
        color=colors,
        ncols=2,
        size=1.3,
        img_key="hires",
        # limit color scale at 99.2% quantile of cell abundance
        vmin=0,
        vmax="p99.2",
    )
```

Example 53 (python):
```python
# select up to 6 clusters
clust_labels = ["T_CD4+_naive", "B_naive", "FDC"]
clust_col = ["" + str(i) for i in clust_labels]  # in case column names differ from labels

slide = select_slide(adata_vis, "V1_Human_Lymph_Node")

with mpl.rc_context({"figure.figsize": (15, 15)}):
    fig = plot_spatial(
        adata=slide,
        # labels to show on a plot
        color=clust_col,
        labels=clust_labels,
        show_img=True,
        # 'fast' (white background) or 'dark_background'
        style="fast",
        # limit color scale at 99.2% quantile of cell abundance
        max_color_quantile=0.992,
        # size of locations (adjust depending on figure size)
        circle_diameter=6,
        colorbar_position="right",
    )
```

---

## Introduction to scvi-tools — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/quick_start/api_overview.html

**Contents:**
- Introduction to scvi-tools
- Contents
- Introduction to scvi-tools#
- Loading and preparing data#
- Creating and training a model#
  - Saving and loading#
- Obtaining model outputs#
- Interoperability with Scanpy#
  - Visualization without batch correction#
  - Visualization with batch correction (scVI)#
  - Clustering on the scVI latent space#
- Differential expression#
- Logging information#

In this introductory tutorial, we go through the different steps of an scvi-tools workflow.

While we focus on scVI in this tutorial, the API is consistent across all models.

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

Let us first load a subsampled version of the heart cell atlas dataset described in Litviňuková et al. (2020). scvi-tools has many “built-in” datasets as well as support for loading arbitrary .csv, .loom, and .h5ad (AnnData) files. Please see our tutorial on data loading for more examples.

Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., … & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472.

All scvi-tools models require AnnData objects as input.

Now we preprocess the data to remove, for example, genes that are very lowly expressed and other outliers. For these tasks we prefer the Scanpy preprocessing module.

In scRNA-seq analysis, it’s popular to normalize the data. These values are not used by scvi-tools, but given their popularity in other tasks as well as for visualization, we store them in the anndata object separately (via the .raw attribute).

Unless otherwise specified, scvi-tools models require the raw counts (not log library size normalized). scvi-tools models will run for non-negative real-valued data, but we strongly suggest checking that these possibly non-count values are intended to represent pseudocounts (e.g. SoupX-corrected counts), and not some other normalized data, in which the variance/covariance structure of the data has changed dramatically.

Finally, we perform feature selection, to reduce the number of features (genes in this case) used as input to the scvi-tools model. For best practices of how/when to perform feature selection, please refer to the model-specific tutorial. For scVI, we recommend anywhere from 1,000 to 10,000 HVGs, but it will be context-dependent.

Now it’s time to run setup_anndata(), which alerts scvi-tools to the locations of various matrices inside the anndata. It’s important to run this function with the correct arguments so scvi-tools is notified that your dataset has batches, annotations, etc. For example, if batches are registered with scvi-tools, the subsequent model will correct for batch effects. See the full documentation for details.

In this dataset, there is a “cell_source” categorical covariate, and within each “cell_source”, multiple “donors”, “gender” and “age_group”. There are also two continuous covariates we’d like to correct for: “percent_mito” and “percent_ribo”. These covariates can be registered using the categorical_covariate_keys argument. If you only have one categorical covariate, you can also use the batch_key argument instead.

If the adata is modified after running setup_anndata, please run setup_anndata again, before creating an instance of a model.

While we highlight the scVI model here, the API is consistent across all scvi-tools models and is inspired by that of scikit-learn. For a full list of options, see the scvi documentation.

We can see an overview of the model by printing it.

All scvi-tools models run faster when using a GPU. By default, scvi-tools will use a GPU if one is found to be available. Please see the installation page for more information about installing scvi-tools when a GPU is available.

Saving consists of saving the model neural network weights, as well as parameters used to initialize the model.

It’s often useful to store the outputs of scvi-tools back into the original anndata, as it permits interoperability with Scanpy.

The model.get...() functions default to using the AnnData that was used to initialize the model. It’s possible to also query a subset of the anndata, or even use a completely independent anndata object as long as the anndata is organized in an equivalent fashion.

Let’s store the normalized values back in the anndata.

Scanpy is a powerful python library for visualization and downstream analysis of scRNA-seq data. We show here how to feed the objects produced by scvi-tools into a scanpy workflow.

We use UMAP to qualitatively assess our low-dimension embeddings of cells. We do not advise using UMAP or any similar approach quantitatively. We do recommend using the embeddings produced by scVI as a plug-in replacement of what you would get from PCA, as we show below.

First, we demonstrate the presence of nuisance variation with respect to nuclei/whole cell, age group, and donor by plotting the UMAP results of the top 30 PCA components for the raw count data.

We see that while the cell types are generally well separated, nuisance variation plays a large part in the variation of the data.

Now, let us try using the scVI latent space to generate the same UMAP plots to see if scVI successfully accounts for batch effects in the data.

We can see that scVI was able to correct for nuisance variation due to nuclei/whole cell, age group, and donor, while maintaining separation of cell types.

The user will note that we imported curated labels from the original publication. Our interface with scanpy makes it easy to cluster the data with scanpy from scVI’s latent space and then reinject them into scVI (e.g., for differential expression).

We can also use many scvi-tools models for differential expression. For further details on the methods underlying these functions as well as additional options, please see the API docs.

For example, a 1-vs-1 DE test is as simple as:

We can also do a 1-vs-all DE test, which compares each cell type with the rest of the dataset:

We now extract top markers for each cluster using the DE results.

We can also visualize the scVI normalized gene expression values with the layer option.

Verbosity varies in the following way:

logger.setLevel(logging.WARNING) will show a progress bar.

logger.setLevel(logging.INFO) will show global logs including the number of jobs done.

logger.setLevel(logging.DEBUG) will show detailed logs for each training (e.g the parameters tested).

This function’s behaviour can be customized, please refer to its documentation for information about the different parameters available.

In general, you can use scvi.settings.verbosity to set the verbosity of the scvi package. Note that verbosity corresponds to the logging levels of the standard python logging module. By default, that verbosity level is set to INFO (=20). As a reminder the logging levels are:

Data loading and preparation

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

import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 3 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (unknown):
```unknown
Last run with scvi-tools version: 1.3.0
```

Example 5 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 6 (python):
```python
adata = scvi.data.heart_cell_atlas_subsampled(save_path=save_dir.name)
adata
```

Example 7 (unknown):
```unknown
INFO     Downloading file at /tmp/tmp83raou5f/hca_subsampled_20k.h5ad
```

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 18641 × 26662
    obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts'
    uns: 'cell_type_colors'
```

Example 9 (python):
```python
sc.pp.filter_genes(adata, min_counts=3)
```

Example 10 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 11 (python):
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

Example 12 (unknown):
```unknown
setup_anndata()
```

Example 13 (unknown):
```unknown
categorical_covariate_keys
```

Example 14 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    categorical_covariate_keys=["cell_source", "donor"],
    continuous_covariate_keys=["percent_mito", "percent_ribo"],
)
```

Example 15 (unknown):
```unknown
setup_anndata
```

Example 16 (unknown):
```unknown
setup_anndata
```

Example 17 (python):
```python
model = scvi.model.SCVI(adata)
```

Example 18 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Not Trained
Model's adata is minified?: False
```

Example 19 (unknown):
```unknown
model.train()
```

Example 20 (unknown):
```unknown
model_dir = os.path.join(save_dir.name, "scvi_model")
model.save(model_dir, overwrite=True)
```

Example 21 (python):
```python
model = scvi.model.SCVI.load(model_dir, adata=adata)
```

Example 22 (unknown):
```unknown
INFO     File /tmp/tmp83raou5f/scvi_model/model.pt already downloaded
```

Example 23 (python):
```python
SCVI_LATENT_KEY = "X_scVI"

latent = model.get_latent_representation()
adata.obsm[SCVI_LATENT_KEY] = latent
latent.shape
```

Example 24 (unknown):
```unknown
(18641, 10)
```

Example 25 (unknown):
```unknown
model.get...()
```

Example 26 (python):
```python
adata_subset = adata[adata.obs.cell_type == "Fibroblast"]
latent_subset = model.get_latent_representation(adata_subset)
latent_subset.shape
```

Example 27 (unknown):
```unknown
INFO     Received view of anndata, making copy.                                                                    
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 28 (python):
```python
denoised = model.get_normalized_expression(adata_subset, library_size=1e4)
denoised.iloc[:5, :5]
```

Example 29 (python):
```python
SCVI_NORMALIZED_KEY = "scvi_normalized"

adata.layers[SCVI_NORMALIZED_KEY] = model.get_normalized_expression(library_size=10e4)
```

Example 30 (python):
```python
# run PCA then generate UMAP plots
sc.tl.pca(adata)
sc.pp.neighbors(adata, n_pcs=30, n_neighbors=20)
sc.tl.umap(adata, min_dist=0.3)
```

Example 31 (python):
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

Example 32 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.3)
```

Example 33 (python):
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

Example 34 (python):
```python
# neighbors were already computed using scVI
SCVI_CLUSTERS_KEY = "leiden_scVI"
sc.tl.leiden(adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)
```

Example 35 (python):
```python
sc.pl.umap(
    adata,
    color=[SCVI_CLUSTERS_KEY],
    frameon=False,
)
```

Example 36 (python):
```python
adata.obs.cell_type.head()
```

Example 37 (unknown):
```unknown
AACTCCCCACGAGAGT-1-HCAHeart7844001                      Myeloid
ATAACGCAGAGCTGGT-1-HCAHeart7829979    Ventricular_Cardiomyocyte
GTCAAGTCATGCCACG-1-HCAHeart7702879                   Fibroblast
GGTGATTCAAATGAGT-1-HCAHeart8102858                  Endothelial
AGAGAATTCTTAGCAG-1-HCAHeart8102863                  Endothelial
Name: cell_type, dtype: category
Categories (11, object): ['Adipocytes', 'Atrial_Cardiomyocyte', 'Endothelial', 'Fibroblast', ..., 'Neuronal', 'Pericytes', 'Smooth_muscle_cells', 'Ventricular_Cardiomyocyte']
```

Example 38 (unknown):
```unknown
de_df = model.differential_expression(
    groupby="cell_type", group1="Endothelial", group2="Fibroblast"
)
de_df.head()
```

Example 39 (unknown):
```unknown
de_df = model.differential_expression(groupby="cell_type", mode="change")
de_df.head()
```

Example 40 (python):
```python
markers = {}
cats = adata.obs.cell_type.cat.categories
for c in cats:
    cid = f"{c} vs Rest"
    cell_type_df = de_df.loc[de_df.comparison == cid]

    cell_type_df = cell_type_df[cell_type_df.lfc_mean > 0]

    cell_type_df = cell_type_df[cell_type_df["bayes_factor"] > 3]
    cell_type_df = cell_type_df[cell_type_df["non_zeros_proportion1"] > 0.1]

    markers[c] = cell_type_df.index.tolist()[:3]
```

Example 41 (python):
```python
sc.tl.dendrogram(adata, groupby="cell_type", use_rep="X_scVI")
```

Example 42 (python):
```python
sc.pl.dotplot(
    adata,
    markers,
    groupby="cell_type",
    dendrogram=True,
    color_map="Blues",
    swap_axes=True,
    use_raw=True,
    standard_scale="var",
)
```

Example 43 (python):
```python
sc.pl.heatmap(
    adata,
    markers,
    groupby="cell_type",
    layer="scvi_normalized",
    standard_scale="var",
    dendrogram=True,
    figsize=(8, 12),
)
```

Example 44 (unknown):
```unknown
logger.setLevel(logging.WARNING)
```

Example 45 (unknown):
```unknown
logger.setLevel(logging.INFO)
```

Example 46 (unknown):
```unknown
logger.setLevel(logging.DEBUG)
```

Example 47 (unknown):
```unknown
scvi.settings.verbosity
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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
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

Example 8 (python):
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

Example 9 (unknown):
```unknown
alpha_prior
```

Example 10 (unknown):
```unknown
minimal_dropout
```

Example 11 (unknown):
```unknown
alpha_prior = None
```

Example 12 (unknown):
```unknown
beta_prior = None
```

Example 13 (python):
```python
model = scvi.model.AUTOZI(adata)
```

Example 14 (unknown):
```unknown
get_alphas_betas
```

Example 15 (unknown):
```unknown
model.train(max_epochs=200, plan_kwargs={"lr": 1e-2})
```

Example 16 (unknown):
```unknown
outputs = model.get_alphas_betas()
alpha_posterior = outputs["alpha_posterior"]
beta_posterior = outputs["beta_posterior"]
```

Example 17 (python):
```python
# Threshold (or Kzinb/Knb+Kzinb in paper)
threshold = 0.5

# q(delta_g < 0.5) probabilities
zi_probs = beta.cdf(0.5, alpha_posterior, beta_posterior)

# ZI genes
is_zi_pred = zi_probs > threshold

print("Fraction of predicted ZI genes :", is_zi_pred.mean())
```

Example 18 (unknown):
```unknown
Fraction of predicted ZI genes : 0.842
```

Example 19 (python):
```python
mask_sufficient_expression = (np.array(adata.X.mean(axis=0)) > 1.0).reshape(-1)
print("Fraction of genes with avg expression > 1 :", mask_sufficient_expression.mean())
print(
    "Fraction of predicted ZI genes with avg expression > 1 :",
    is_zi_pred[mask_sufficient_expression].mean(),
)
```

Example 20 (unknown):
```unknown
Fraction of genes with avg expression > 1 : 0.104
Fraction of predicted ZI genes with avg expression > 1 : 0.47115384615384615
```

Example 21 (python):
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

Example 22 (python):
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

Example 23 (unknown):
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

Example 24 (python):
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

Example 25 (unknown):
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

## ResolVI to address noise and biases in spatial transcriptomics — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/spatial/resolVI_tutorial.html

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

Example 2 (python):
```python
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

Example 5 (unknown):
```unknown
'/home/access/.conda/envs/scvi/lib/python3.12/site-packages/scvi/__init__.py'
```

Example 6 (python):
```python
adata_path = os.path.join(save_dir.name, "xenium_tutorial.h5ad")
adata = sc.read(adata_path, backup_url="https://figshare.com/ndownloader/files/49710699")
adata
```

Example 7 (unknown):
```unknown
AnnData object with n_obs × n_vars = 130604 × 248
    obs: 'x_centroid', 'y_centroid', 'transcript_counts', 'control_probe_counts', 'control_codeword_counts', 'total_counts', 'cell_area', 'nucleus_area', 'fov', 'predicted_celltype'
    var: 'gene_ids', 'feature_types', 'genome'
    uns: 'log1p'
    obsm: 'X_resolvi_transferred', 'X_spatial', 'X_umap_transferred'
    layers: 'counts'
```

Example 8 (python):
```python
adata.obsm["X_umap"] = adata.obsm["X_umap_transferred"]
sc.pl.umap(adata, color="predicted_celltype")
sc.pl.spatial(adata, color="predicted_celltype", spot_size=30)
```

Example 9 (python):
```python
adata.obs["predicted_celltype"].value_counts()
```

Example 10 (unknown):
```unknown
predicted_celltype
Astrocytes                            17315
Oligodendrocyte                       14567
Fibroblast                            10070
Endothelial Cells                      9775
Inhibitory Neurons Hypothalamus        9284
Excitatory Neurons Amygdala            8640
Excitatory Neurons Thalamus            7947
Excitatory Neurons L5                  7004
Excitatory Neurons L2/3                6393
Inhibitory Neurons Putamen             5753
Inhibitory Neurons Cortical            5711
Excitatory Neurons L4                  5500
Excitatory Neurons L6                  5052
Microglia                              4141
Oligodendrocyte Precursor Cells        3872
Excitatory Neurons Dentate Gyrus       3283
Excitatory Neurons Cornu ammonis       2787
Ependymal Cells                        2202
Inhibitory Neurons Pallidum             658
Excitatory Neurons Amygdala medial      650
Name: count, dtype: int64
```

Example 11 (python):
```python
adata.obs["hemisphere"] = ["right" if x > 5000 else "left" for x in adata.obsm["X_spatial"][:, 0]]
sc.pl.spatial(adata, color="hemisphere", spot_size=30)
```

Example 12 (python):
```python
ref_adata = adata[adata.obs["hemisphere"] == "left"].copy()
query_adata = adata[adata.obs["hemisphere"] == "right"].copy()
```

Example 13 (python):
```python
scvi.external.RESOLVI.setup_anndata(ref_adata, labels_key="predicted_celltype", layer="counts")
```

Example 14 (unknown):
```unknown
INFO     Generating sequential column names                                                                        
INFO     Generating sequential column names
```

Example 15 (python):
```python
supervised_resolvi = scvi.external.RESOLVI(ref_adata, semisupervised=True)
```

Example 16 (unknown):
```unknown
supervised_resolvi.train(max_epochs=50)
```

Example 17 (unknown):
```unknown
AnnData object with n_obs × n_vars = 66457 × 248
    obs: 'x_centroid', 'y_centroid', 'transcript_counts', 'control_probe_counts', 'control_codeword_counts', 'total_counts', 'cell_area', 'nucleus_area', 'fov', 'predicted_celltype', 'hemisphere', '_indices', '_scvi_batch', '_scvi_ind_x', '_scvi_labels'
    var: 'gene_ids', 'feature_types', 'genome'
    uns: 'log1p', 'predicted_celltype_colors', 'hemisphere_colors', '_scvi_uuid', '_scvi_manager_uuid'
    obsm: 'X_resolvi_transferred', 'X_spatial', 'X_umap_transferred', 'X_umap', 'index_neighbor', 'distance_neighbor'
    layers: 'counts'
```

Example 18 (python):
```python
ref_adata.obsm["resolvi_celltypes"] = supervised_resolvi.predict(
    ref_adata, num_samples=3, soft=True
)
```

Example 19 (python):
```python
ref_adata.obs["resolvi_predicted"] = ref_adata.obsm["resolvi_celltypes"].idxmax(axis=1)
ref_adata.obsm["X_resolVI"] = supervised_resolvi.get_latent_representation(ref_adata)
```

Example 20 (python):
```python
sc.pp.neighbors(ref_adata, use_rep="X_resolVI")
sc.tl.umap(ref_adata)
```

Example 21 (unknown):
```unknown
AnnData object with n_obs × n_vars = 66457 × 248
    obs: 'x_centroid', 'y_centroid', 'transcript_counts', 'control_probe_counts', 'control_codeword_counts', 'total_counts', 'cell_area', 'nucleus_area', 'fov', 'predicted_celltype', 'hemisphere', '_indices', '_scvi_batch', '_scvi_ind_x', '_scvi_labels', 'resolvi_predicted'
    var: 'gene_ids', 'feature_types', 'genome'
    uns: 'log1p', 'predicted_celltype_colors', 'hemisphere_colors', '_scvi_uuid', '_scvi_manager_uuid', 'neighbors', 'umap'
    obsm: 'X_resolvi_transferred', 'X_spatial', 'X_umap_transferred', 'X_umap', 'index_neighbor', 'distance_neighbor', 'resolvi_celltypes', 'X_resolVI'
    layers: 'counts'
    obsp: 'distances', 'connectivities'
```

Example 22 (python):
```python
sc.pl.umap(ref_adata, color=["predicted_celltype", "resolvi_predicted"])
sc.pl.spatial(ref_adata, color=["predicted_celltype", "resolvi_predicted"], spot_size=30)
```

Example 23 (python):
```python
de_result_importance = supervised_resolvi.differential_expression(
    ref_adata,
    groupby="resolvi_predicted",
    group1="Excitatory Neurons L6",
    group2="Excitatory Neurons L5",
    weights="importance",
    pseudocounts=1e-2,
    delta=0.05,
    filter_outlier_cells=True,
    mode="change",
    test_mode="three",
)
de_result_importance.head(5)
```

Example 24 (python):
```python
dc.plot_volcano_df(
    de_result_importance,
    x="lfc_mean",
    y="proba_not_de",
    sign_thr=0.1,
    lFCs_thr=0.4,
    top=30,
    figsize=(10, 10),
)
plt.show()
```

Example 25 (unknown):
```unknown
da = supervised_resolvi.differential_niche_abundance(
    groupby="resolvi_predicted",
    group1="Excitatory Neurons L4",
    group2="Excitatory Neurons Thalamus",
    neighbor_key="index_neighbor",
    test_mode="three",
    delta=0.05,
    pseudocounts=3e-2,
)
da.head(5)
```

Example 26 (python):
```python
dc.plot_volcano_df(
    da,
    x="lfc_mean",
    y="proba_not_de",
    sign_thr=0.1,
    lFCs_thr=0.5,
    top=30,
    figsize=(10, 10),
)
plt.show()
```

Example 27 (python):
```python
import pandas as pd
```

Example 28 (python):
```python
samples_corr = supervised_resolvi.sample_posterior(
    model=supervised_resolvi.module.model_corrected,
    return_sites=["px_rate"],
    summary_fun={"post_sample_q50": np.median},
    num_samples=3,
    summary_frequency=30,
)
samples_corr = pd.DataFrame(samples_corr).T
```

Example 29 (python):
```python
samples = supervised_resolvi.sample_posterior(
    model=supervised_resolvi.module.model_residuals,
    return_sites=["mixture_proportions"],
    summary_fun={"post_sample_means": np.mean},
    num_samples=3,
    summary_frequency=100,
)
samples = pd.DataFrame(samples).T
```

Example 30 (python):
```python
ref_adata.obs[["true_proportion", "diffusion_proportion", "background_proportion"]] = samples.loc[
    "post_sample_means", "mixture_proportions"
]
```

Example 31 (python):
```python
sc.pl.umap(
    ref_adata,
    color=["total_counts", "true_proportion", "diffusion_proportion", "background_proportion"],
)
```

Example 32 (python):
```python
ref_adata.layers["generated_expression"] = samples_corr.loc["post_sample_q50", "px_rate"]
```

Example 33 (python):
```python
sc.pl.umap(ref_adata, color=["resolvi_predicted", "Slc17a6"], layer="counts", vmax="p98")
sc.pl.umap(
    ref_adata, color=["resolvi_predicted", "Slc17a6"], layer="generated_expression", vmax="p98"
)
```

Example 34 (python):
```python
query_adata.obs["predicted_celltype"] = "unknown"
query_adata.obs_names = [f"query_{i}" for i in query_adata.obs_names]
```

Example 35 (python):
```python
supervised_resolvi.prepare_query_anndata(query_adata, reference_model=supervised_resolvi)
query_resolvi = supervised_resolvi.load_query_data(query_adata, reference_model=supervised_resolvi)
```

Example 36 (unknown):
```unknown
INFO     Found 100.0% reference vars in query data.
```

Example 37 (unknown):
```unknown
query_resolvi.train(max_epochs=20)
```

Example 38 (unknown):
```unknown
Running scArches. Set lr to 0 and blocking variables.
```

Example 39 (python):
```python
query_adata.obs["resolvi_predicted"] = query_resolvi.predict(
    query_adata, num_samples=3, soft=False
)
query_adata.obsm["X_resolVI"] = query_resolvi.get_latent_representation(query_adata)
```

Example 40 (python):
```python
sc.pp.neighbors(query_adata, use_rep="X_resolVI")
sc.tl.umap(query_adata)
```

Example 41 (python):
```python
sc.pl.umap(query_adata, color=["predicted_celltype", "resolvi_predicted"])
sc.pl.spatial(query_adata, color=["predicted_celltype", "resolvi_predicted"], spot_size=30)
```

Example 42 (python):
```python
full_adata = ref_adata.concatenate(
    query_adata, batch_key="source", batch_categories=["reference", "query"]
)
```

Example 43 (python):
```python
sc.pp.neighbors(full_adata, use_rep="X_resolVI")
sc.tl.umap(full_adata)
```

Example 44 (python):
```python
sc.pl.umap(full_adata, color=["source", "resolvi_predicted"])
sc.pl.spatial(full_adata, color=["source", "resolvi_predicted"], spot_size=30)
```

---

## Multi-resolution deconvolution of spatial transcriptomics in R — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/r/DestVI_in_R.html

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

Example 5 (unknown):
```unknown
brain_st_data <- LoadData("stxBrain", type = "anterior1")
```

Example 6 (unknown):
```unknown
brain_st_data <- SCTransform(brain_st_data, assay = "Spatial", verbose = FALSE)
brain_st_data <- RunPCA(brain_st_data, assay = "SCT", verbose = FALSE)
brain_st_data <- FindNeighbors(brain_st_data, reduction = "pca", dims = 1:30)
brain_st_data <- FindClusters(brain_st_data, verbose = FALSE)
brain_st_data <- RunUMAP(brain_st_data, reduction = "pca", dims = 1:30)

cortex_st_data <- subset(brain_st_data, idents = c(1, 2, 3, 4, 6, 7))
cortex_st_data <- subset(cortex_st_data, anterior1_imagerow > 400 | anterior1_imagecol < 150, invert = TRUE)
cortex_st_data <- subset(cortex_st_data, anterior1_imagerow > 275 & anterior1_imagecol > 370, invert = TRUE)
cortex_st_data <- subset(cortex_st_data, anterior1_imagerow > 250 & anterior1_imagecol > 440, invert = TRUE)
```

Example 7 (unknown):
```unknown
cortex_sc_data
```

Example 8 (python):
```python
An object of class Seurat 
34617 features across 14249 samples within 1 assay 
Active assay: RNA (34617 features, 0 variable features)
```

Example 9 (unknown):
```unknown
cortex_st_data
```

Example 10 (python):
```python
An object of class Seurat 
48721 features across 1073 samples within 2 assays 
Active assay: SCT (17668 features, 3000 variable features)
 1 other assay present: Spatial
 2 dimensional reductions calculated: pca, umap
```

Example 11 (unknown):
```unknown
cortex_sc_data <- NormalizeData(cortex_sc_data, normalization.method = "LogNormalize", scale.factor = 10000)
cortex_sc_data <- FindVariableFeatures(cortex_sc_data, selection.method = "vst", nfeatures = 2000)
top2000 <- head(VariableFeatures(cortex_sc_data), 2000)
top2000intersect <- intersect(rownames(cortex_st_data), top2000)
```

Example 12 (unknown):
```unknown
cortex_sc_data <- cortex_sc_data[top2000intersect]
cortex_st_data <- cortex_st_data[top2000intersect]
G <- length(top2000intersect)
G
```

Example 13 (unknown):
```unknown
SpatialFeaturePlot(cortex_st_data, features = "nCount_Spatial") + theme(legend.position = "right")
```

Example 14 (unknown):
```unknown
library(reticulate)
library(sceasy)
library(anndata)

sc <- import("scanpy", convert = FALSE)
scvi <- import("scvi", convert = FALSE)
```

Example 15 (python):
```python
cortex_sc_adata <- convertFormat(cortex_sc_data, from="seurat", to="anndata", main_layer="counts", drop_single_values=FALSE)
cortex_st_adata <- convertFormat(cortex_st_data, from="seurat", to="anndata", assay="Spatial", main_layer="counts", drop_single_values=FALSE)
```

Example 16 (python):
```python
scvi$model$CondSCVI$setup_anndata(cortex_sc_adata, labels_key="subclass")
```

Example 17 (python):
```python
sclvm <- scvi$model$CondSCVI(cortex_sc_adata, weight_obs=TRUE)
sclvm$train(max_epochs=as.integer(250))
```

Example 18 (unknown):
```unknown
# Make plot smaller.
saved <- options(repr.plot.width=6, repr.plot.height=5)

sclvm_elbo <- py_to_r(sclvm$history["elbo_train"]$astype("float64"))
ggplot(data = sclvm_elbo, mapping = aes(x=as.numeric(rownames(sclvm_elbo)), y=elbo_train)) + geom_line() + xlab("Epoch") + ylab("ELBO") + xlim(10, NA)

# Revert plot settings.
options(saved)
```

Example 19 (python):
```python
scvi$model$DestVI$setup_anndata(cortex_st_adata)
```

Example 20 (python):
```python
stlvm <- scvi$model$DestVI$from_rna_model(cortex_st_adata, sclvm)
stlvm$train(max_epochs=as.integer(2500))
```

Example 21 (unknown):
```unknown
# Make plot smaller.
saved <- options(repr.plot.width=6, repr.plot.height=5)

stlvm_elbo <- py_to_r(stlvm$history["elbo_train"]$astype("float64"))
ggplot(data = stlvm_elbo, mapping = aes(x=as.numeric(rownames(stlvm_elbo)), y=elbo_train)) + geom_line() + xlab("Epoch") + ylab("ELBO") + xlim(10, NA)

# Revert plot settings.
options(saved)
```

Example 22 (python):
```python
cortex_st_adata$obsm["proportions"] <- stlvm$get_proportions()
```

Example 23 (python):
```python
head(py_to_r(cortex_st_adata$obsm$get("proportions")))
```

Example 24 (python):
```python
cortex_st_data[["predictions"]] <- CreateAssayObject(data = t(py_to_r(cortex_st_adata$obsm$get("proportions"))))
```

Example 25 (unknown):
```unknown
DefaultAssay(cortex_st_data) <- "predictions"
SpatialFeaturePlot(cortex_st_data, features = c("L2/3 IT", "L4"), pt.size.factor = 1.6, ncol = 2, crop = TRUE)
```

Example 26 (unknown):
```unknown
for (cell_type_gamma in iterate(stlvm$get_gamma()$items())) {
    cell_type <- cell_type_gamma[0]
    gamma_df <- cell_type_gamma[1]
    cortex_st_data[[paste(cell_type, "_gamma", sep = "")]] <- CreateAssayObject(data = t(py_to_r(gamma_df)))
}
```

Example 27 (unknown):
```unknown
head(GetAssayData(cortex_st_data))
```

Example 28 (unknown):
```unknown
ct_name <- "L6 IT"
gene_name <- "Plp1"

# filter for spots with low abundance
indices <- which(GetAssayData(cortex_st_data$predictions)[ct_name,] > 0.03)

# impute gene
specific_expression <- stlvm$get_scale_for_ct(ct_name, indices = r_to_py(as.integer(indices - 1)))[[gene_name]]
specific_expression <- 1 + 1e4 * py_to_r(specific_expression$to_frame())
```

Example 29 (unknown):
```unknown
filtered_st_data <- cortex_st_data[, indices]
filtered_st_data[["imputation"]] <- CreateAssayObject(data = t(specific_expression))
```

Example 30 (unknown):
```unknown
DefaultAssay(filtered_st_data) <- "imputation"
SpatialFeaturePlot(filtered_st_data, features = gene_name)
```

Example 31 (python):
```python
sI <- sessionInfo()
sI$loadedOnly <- NULL
print(sI, locale=FALSE)
```

Example 32 (unknown):
```unknown
R version 4.0.3 (2020-10-10)
Platform: x86_64-conda-linux-gnu (64-bit)
Running under: Ubuntu 16.04.6 LTS

Matrix products: default
BLAS/LAPACK: /data/yosef2/users/jhong/miniconda3/envs/r_tutorial/lib/libopenblasp-r0.3.12.so

attached base packages:
[1] stats     graphics  grDevices utils     datasets  methods   base     

other attached packages:
 [1] anndata_0.7.5.3           sceasy_0.0.6             
 [3] reticulate_1.22           ggplot2_3.3.5            
 [5] stxBrain.SeuratData_0.1.1 pbmc3k.SeuratData_3.1.4  
 [7] ifnb.SeuratData_3.0.0     SeuratData_0.2.1         
 [9] SeuratObject_4.0.2        Seurat_4.0.4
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

Example 5 (unknown):
```unknown
pp.highly_variable_genes
```

Example 6 (unknown):
```unknown
embed_cat = True
```

Example 7 (python):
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

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 10000 × 1768
    obs: 'batch', 'mm_study', 'mm_sex', 'mm_age', 'mm_study_sample_design', 'mm_hc_gene_programs_parsed', 'mm_leiden_r1.5_parsed', 'cell_type_eval', 'system', 'hs_Sex', 'hs_Diabetes Status', 'leiden_system'
    var: 'gs_mm', 'gs_hs'
    obsm: 'X_pca_system'
    layers: 'counts'
```

Example 9 (python):
```python
# Setup adata for training
SysVI.setup_anndata(
    adata=adata,
    batch_key="system",
    categorical_covariate_keys=["batch"],
)
```

Example 10 (unknown):
```unknown
embed_categorical_covariates=True
```

Example 11 (python):
```python
# Example showing how to turn on embedding of all categorical covariates
model = SysVI(
    adata=adata,
    embed_categorical_covariates=True,
)
```

Example 12 (unknown):
```unknown
z_distance_cycle_weight
```

Example 13 (unknown):
```unknown
plan_kwargs
```

Example 14 (unknown):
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

Example 15 (python):
```python
# Change the seed
scvi.settings.seed = 1

# Now initialise and train the model
model = SysVI(adata=adata)
model.train()
```

Example 16 (python):
```python
# Initialise the model
model = SysVI(adata=adata)
# Train
max_epochs = 200
model.train(
    max_epochs=max_epochs, check_val_every_n_epoch=1, plan_kwargs={"z_distance_cycle_weight": 5}
)
```

Example 17 (unknown):
```unknown
INFO     The model has been initialized
```

Example 18 (python):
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

Example 19 (python):
```python
# Get embedding - save it into X of new AnnData
embed = model.get_latent_representation(adata=adata)
embed = sc.AnnData(embed, obs=adata.obs)
# Make system categorical for plotting below
embed.obs["system"] = embed.obs["system"].map({0: "mouse", 1: "human"})
```

Example 20 (python):
```python
# Compute UMAP
sc.pp.neighbors(embed, use_rep="X")
sc.tl.umap(embed)
```

Example 21 (python):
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

Example 22 (python):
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

Example 23 (unknown):
```unknown
categorical_covariate_keys
```

Example 24 (python):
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

Example 25 (unknown):
```unknown
AnnData object with n_obs × n_vars = 10000 × 1768
    obs: 'batch', 'mm_study', 'mm_sex', 'mm_age', 'mm_study_sample_design', 'mm_hc_gene_programs_parsed', 'mm_leiden_r1.5_parsed', 'cell_type_eval', 'system', 'hs_Sex', 'hs_Diabetes Status', 'leiden_system'
    var: 'gs_mm', 'gs_hs'
    obsm: 'X_pca_system'
    layers: 'counts'
```

Example 26 (python):
```python
# Split into query and reference for the purpose of the tutorial
# The split is based on study from which the data originates
# Each study contains multiple samples used as additional categorical covariates
adata_q = adata[adata.obs.mm_study == "VSG"].copy()
adata_r = adata[adata.obs.mm_study != "VSG"].copy()
```

Example 27 (python):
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

Example 28 (unknown):
```unknown
INFO     The model has been initialized
```

Example 29 (python):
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

Example 30 (unknown):
```unknown
INFO     Found 100.0% reference vars in query data.                                                                
INFO     The model has been initialized
```

Example 31 (python):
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

Example 32 (python):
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

Example 33 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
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

Example 36 (python):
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

Example 37 (python):
```python
# Get embedding of the reference dataset with the reference model
# Save it into X of new AnnData
embed = model_r.get_latent_representation(adata=adata_r)
embed = sc.AnnData(embed, obs=adata_r.obs)

# Make system categorical for plotting below
embed.obs["system"] = embed.obs["system"].map({0: "mouse", 1: "human"})
```

Example 38 (python):
```python
# Compute UMAP
sc.pp.neighbors(embed, use_rep="X")
sc.tl.umap(embed)
```

Example 39 (python):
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

Example 40 (python):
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

Example 41 (python):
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
```

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
adata = scvi.data.purified_pbmc_dataset(
    save_path=save_dir.name,
    subset_datasets=["regulatory_t", "naive_t", "memory_t", "naive_cytotoxic"],
)
```

Example 8 (unknown):
```unknown
INFO     Downloading file at /tmp/tmpes1ugsnz/PurifiedPBMCDataset.h5ad
```

Example 9 (unknown):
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

Example 10 (python):
```python
normalized = adata.copy()
sc.pp.normalize_total(normalized, target_sum=1e4)
sc.pp.log1p(normalized)

normalized = normalized[:, gene_subset].copy()
sc.pp.scale(normalized)
```

Example 11 (python):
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

Example 12 (unknown):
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

Example 13 (unknown):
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

Example 14 (python):
```python
seed_labels = np.array(cd4_mem_mask.shape[0] * ["Unknown"])
seed_labels[cd8_naive_mask] = "CD8 Naive T cell"
seed_labels[cd4_naive_mask] = "CD4 Naive T cell"
seed_labels[cd4_mem_mask] = "CD4 Memory T cell"
seed_labels[cd4_reg_mask] = "CD4 Regulatory T cell"

adata.obs["seed_labels"] = seed_labels
```

Example 15 (python):
```python
adata.obs.seed_labels.value_counts()
```

Example 16 (unknown):
```unknown
seed_labels
Unknown    42719
CD4 Reg       50
CD4 Nai       50
CD4 Mem       50
CD8 Nai       50
Name: count, dtype: int64
```

Example 17 (python):
```python
scvi.model.SCVI.setup_anndata(adata, batch_key=None, labels_key="seed_labels")
```

Example 18 (python):
```python
scvi_model = scvi.model.SCVI(adata, n_latent=30, n_layers=2)
```

Example 19 (unknown):
```unknown
scvi_model.train(100)
```

Example 20 (unknown):
```unknown
scanvi_model = scvi.model.SCANVI.from_scvi_model(scvi_model, "Unknown")
```

Example 21 (unknown):
```unknown
scanvi_model.train(25)
```

Example 22 (unknown):
```unknown
INFO     Training for 25 epochs.
```

Example 23 (python):
```python
SCANVI_LATENT_KEY = "X_scANVI"
SCANVI_PREDICTIONS_KEY = "C_scANVI"

adata.obsm[SCANVI_LATENT_KEY] = scanvi_model.get_latent_representation(adata)
adata.obs[SCANVI_PREDICTIONS_KEY] = scanvi_model.predict(adata)
```

Example 24 (python):
```python
sc.pp.neighbors(adata, use_rep=SCANVI_LATENT_KEY)
sc.tl.umap(adata)
```

Example 25 (python):
```python
sc.pl.umap(adata, color=["labels", SCANVI_PREDICTIONS_KEY])
```

---

## Integration of CITE-seq and scRNA-seq data — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/multimodal/cite_scrna_integration_w_totalVI.html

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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
adata = scvi.data.pbmcs_10x_cite_seq(save_path=save_dir.name)
```

Example 8 (unknown):
```unknown
INFO     Downloading file at /tmp/tmpg1z68alw/pbmc_10k_protein_v3.h5ad
INFO     Downloading file at /tmp/tmpg1z68alw/pbmc_5k_protein_v3.h5ad
```

Example 9 (python):
```python
# batch 0 corresponds to dataset_10k, batch 1 corresponds to dataset_5k
batch = adata.obs.batch.values.ravel()
adata.obs.batch
```

Example 10 (unknown):
```unknown
index
AAACCCAAGATTGTGA-1    PBMC10k
AAACCCACATCGGTTA-1    PBMC10k
AAACCCAGTACCGCGT-1    PBMC10k
AAACCCAGTATCGAAA-1    PBMC10k
AAACCCAGTCGTCATA-1    PBMC10k
                       ...   
TTTGGTTGTACGAGTG-1     PBMC5k
TTTGTTGAGTTAACAG-1     PBMC5k
TTTGTTGCAGCACAAG-1     PBMC5k
TTTGTTGCAGTCTTCC-1     PBMC5k
TTTGTTGCATTGCCGG-1     PBMC5k
Name: batch, Length: 10849, dtype: object
```

Example 11 (python):
```python
held_out_proteins = adata.obsm["protein_expression"][batch == "PBMC5k"].copy()
adata.obsm["protein_expression"].loc[batch == "PBMC5k"] = np.zeros_like(
    adata.obsm["protein_expression"][batch == "PBMC5k"]
)
```

Example 12 (python):
```python
sc.pp.highly_variable_genes(
    adata, batch_key="batch", flavor="seurat_v3", n_top_genes=4000, subset=True
)
```

Example 13 (python):
```python
scvi.model.TOTALVI.setup_anndata(
    adata, batch_key="batch", protein_expression_obsm_key="protein_expression"
)
```

Example 14 (python):
```python
INFO     Using column names from columns of adata.obsm['protein_expression']
INFO     Found batches with missing protein expression
```

Example 15 (python):
```python
model = scvi.model.TOTALVI(adata, latent_distribution="normal", n_layers_decoder=2)
```

Example 16 (unknown):
```unknown
INFO     Computing empirical prior initialization for protein background.
```

Example 17 (unknown):
```unknown
model.train()
```

Example 18 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 45 records. Best score: 1215.001. Signaling Trainer to stop.
```

Example 19 (python):
```python
plt.plot(model.history["elbo_train"], label="train")
plt.plot(model.history["elbo_validation"], label="val")
plt.title("Negative ELBO over training epochs")
plt.ylim(1100, 1500)
plt.legend()
```

Example 20 (python):
```python
<matplotlib.legend.Legend at 0x730f585e5d30>
```

Example 21 (python):
```python
TOTALVI_LATENT_KEY = "X_totalVI"
PROTEIN_FG_KEY = "protein_fg_prob"

adata.obsm[TOTALVI_LATENT_KEY] = model.get_latent_representation()
adata.obsm[PROTEIN_FG_KEY] = model.get_protein_foreground_probability(transform_batch="PBMC10k")

rna, protein = model.get_normalized_expression(
    transform_batch="PBMC10k", n_samples=25, return_mean=True
)
```

Example 22 (unknown):
```unknown
transform_batch
```

Example 23 (unknown):
```unknown
protein.iloc[:5, :5]
```

Example 24 (unknown):
```unknown
_, protein_means = model.get_normalized_expression(
    n_samples=25,
    transform_batch="PBMC10k",
    include_protein_background=True,
    sample_protein_mixing=False,
    return_mean=True,
)
```

Example 25 (python):
```python
TOTALVI_CLUSTERS_KEY = "leiden_totalVI"

sc.pp.neighbors(adata, use_rep=TOTALVI_LATENT_KEY)
sc.tl.umap(adata, min_dist=0.4)
sc.tl.leiden(adata, key_added=TOTALVI_CLUSTERS_KEY)
```

Example 26 (python):
```python
perm_inds = np.random.permutation(len(adata))
sc.pl.umap(
    adata[perm_inds],
    color=[TOTALVI_CLUSTERS_KEY, "batch"],
    ncols=1,
    frameon=False,
)
```

Example 27 (python):
```python
batch = adata.obs.batch.values.ravel()
combined_protein = np.concatenate(
    [adata.obsm["protein_expression"].values[batch == "PBMC10k"], held_out_proteins],
    axis=0,
)

# cleaner protein names
parsed_protein_names = [p.split("_")[0] for p in adata.obsm["protein_expression"].columns]
for i, p in enumerate(parsed_protein_names):
    adata.obs[f"{p} imputed"] = protein_means.iloc[:, i]
    adata.obs[f"{p} observed"] = combined_protein[:, i]
```

Example 28 (python):
```python
viz_keys = []
for p in parsed_protein_names:
    viz_keys.append(p + " imputed")
    viz_keys.append(p + " observed")

sc.pl.umap(
    adata[adata.obs.batch == "PBMC5k"],
    color=viz_keys,
    ncols=2,
    vmax="p99",
    frameon=False,
    add_outline=True,
    wspace=0.1,
)
```

Example 29 (python):
```python
imputed_pros = protein_means[batch == "PBMC5k"]
held_vs_denoised = pd.DataFrame()
held_vs_denoised["Observed (log)"] = np.log1p(held_out_proteins.values.ravel())
held_vs_denoised["Imputed (log)"] = np.log1p(imputed_pros.to_numpy().ravel())
protein_names_corrs = []
for i in range(len(parsed_protein_names)):
    protein_names_corrs.append(
        parsed_protein_names[i]
        + ": Corr="
        + str(np.round(pearsonr(held_out_proteins.values[:, i], imputed_pros.iloc[:, i])[0], 3))
    )
held_vs_denoised["Protein"] = protein_names_corrs * len(held_out_proteins)
held_vs_denoised.head()
```

Example 30 (unknown):
```unknown
p9.theme_set(p9.theme_classic)
(
    p9.ggplot(held_vs_denoised, p9.aes("Observed (log)", "Imputed (log)"))
    + p9.geom_point(size=0.5)
    + p9.facet_wrap("~Protein", scales="free")
    + p9.theme(
        figure_size=(10, 10),
        panel_spacing=0.05,
    )
)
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

Example 3 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 4 (python):
```python
import os
import tempfile

import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 5 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 6 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
```

Example 7 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 8 (python):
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

Example 9 (unknown):
```unknown
AmortizedLDA
```

Example 10 (unknown):
```unknown
AmortizedLDA
```

Example 11 (python):
```python
n_topics = 10

scvi.model.AmortizedLDA.setup_anndata(adata, layer="counts")
model = scvi.model.AmortizedLDA(adata, n_topics=n_topics)
```

Example 12 (unknown):
```unknown
model.train()
```

Example 13 (unknown):
```unknown
model.get_latent_representation()
```

Example 14 (unknown):
```unknown
topic_prop = model.get_latent_representation()
topic_prop.head()
```

Example 15 (python):
```python
# Save topic proportions in obsm and obs columns.
adata.obsm["X_LDA"] = topic_prop
for i in range(n_topics):
    adata.obs[f"LDA_topic_{i}"] = topic_prop[[f"topic_{i}"]]
```

Example 16 (python):
```python
sc.tl.pca(adata, svd_solver="arpack")
sc.pp.neighbors(adata, n_pcs=30, n_neighbors=20)
sc.tl.umap(adata)
sc.tl.leiden(adata, key_added="leiden_scVI", resolution=0.8)

# Save UMAP to custom .obsm field.
adata.obsm["raw_counts_umap"] = adata.obsm["X_umap"].copy()
```

Example 17 (python):
```python
sc.pl.embedding(adata, "raw_counts_umap", color=["leiden_scVI"], frameon=False)
```

Example 18 (python):
```python
sc.pl.embedding(
    adata,
    "raw_counts_umap",
    color=[f"LDA_topic_{i}" for i in range(n_topics)],
    frameon=False,
)
```

Example 19 (python):
```python
sc.pp.neighbors(adata, use_rep="X_LDA", n_neighbors=20, metric="hellinger")
sc.tl.umap(adata)

# Save UMAP to custom .obsm field.
adata.obsm["topic_space_umap"] = adata.obsm["X_umap"].copy()
```

Example 20 (python):
```python
sc.pl.embedding(
    adata,
    "topic_space_umap",
    color=[f"LDA_topic_{i}" for i in range(n_topics)],
    frameon=False,
)
```

Example 21 (unknown):
```unknown
model.get_feature_by_topic()
```

Example 22 (unknown):
```unknown
feature_by_topic = model.get_feature_by_topic()
feature_by_topic.head()
```

Example 23 (python):
```python
rank_by_topic = pd.DataFrame()
for i in range(n_topics):
    topic_name = f"topic_{i}"
    topic = feature_by_topic[topic_name].sort_values(ascending=False)
    rank_by_topic[topic_name] = topic.index
    rank_by_topic[f"{topic_name}_prop"] = topic.values
```

Example 24 (unknown):
```unknown
rank_by_topic.head()
```

Example 25 (unknown):
```unknown
AmortizedLDA
```

---

## Introduction to gimVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/spatial/gimvi_tutorial.html

**Contents:**
- Introduction to gimVI
- Contents
- Introduction to gimVI#
- Imputing missing genes in spatial data from sequencing data with gimVI#
- Preparing the data#
- Creating the model and training#
- Analyzing the results#
  - Getting the latent representations and plotting UMAPs#
  - Getting Imputation Score#
  - Plot imputation for Lamp5, which should have been hidden in the training#

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

In this section, we hold out some of the genes in the spatial dataset in order to test the imputation results

imputation_score() returns the median spearman r correlation over all the cells

Multi-resolution deconvolution of spatial transcriptomics

Spatial mapping with Tangram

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

import anndata
import matplotlib.pyplot as plt
import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scipy.stats import spearmanr
from scvi.data import cortex, smfish
from scvi.external import GIMVI
```

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (unknown):
```unknown
train_size = 0.8
spatial_data = smfish(save_path=save_dir.name)
seq_data = cortex(save_path=save_dir.name)
```

Example 8 (python):
```python
INFO     Downloading file at /tmp/tmpyybvtiax/osmFISH_SScortex_mouse_all_cell.loom
INFO     Loading smFISH dataset
INFO     Downloading file at /tmp/tmpyybvtiax/expression.bin
INFO     Loading Cortex data from /tmp/tmpyybvtiax/expression.bin
INFO     Finished loading Cortex data
```

Example 9 (python):
```python
# only use genes in both datasets
seq_data = seq_data[:, spatial_data.var_names].copy()

seq_gene_names = seq_data.var_names
n_genes = seq_data.n_vars
n_train_genes = int(n_genes * train_size)

# randomly select training_genes
rand_train_gene_idx = np.random.choice(range(n_genes), n_train_genes, replace=False)
rand_test_gene_idx = sorted(set(range(n_genes)) - set(rand_train_gene_idx))
rand_train_genes = seq_gene_names[rand_train_gene_idx]
rand_test_genes = seq_gene_names[rand_test_gene_idx]

# spatial_data_partial has a subset of the genes to train on
spatial_data_partial = spatial_data[:, rand_train_genes].copy()

# remove cells with no counts
sc.pp.filter_cells(spatial_data_partial, min_counts=1)
sc.pp.filter_cells(seq_data, min_counts=1)

# setup_anndata for spatial and sequencing data
GIMVI.setup_anndata(spatial_data_partial, labels_key="labels", batch_key="batch")
GIMVI.setup_anndata(seq_data, labels_key="labels")

# spatial_data should use the same cells as our training data
# cells may have been removed by scanpy.pp.filter_cells()
spatial_data = spatial_data[spatial_data_partial.obs_names]
```

Example 10 (unknown):
```unknown
model = GIMVI(seq_data, spatial_data_partial)
model.train(max_epochs=200)
```

Example 11 (python):
```python
# get the latent representations for the sequencing and spatial data
latent_seq, latent_spatial = model.get_latent_representation()

# concatenate to one latent representation
latent_representation = np.concatenate([latent_seq, latent_spatial])
latent_adata = anndata.AnnData(latent_representation)

# labels which cells were from the sequencing dataset and which were from the spatial dataset
latent_labels = (["seq"] * latent_seq.shape[0]) + (["spatial"] * latent_spatial.shape[0])
latent_adata.obs["labels"] = latent_labels

# compute umap
sc.pp.neighbors(latent_adata, use_rep="X")
sc.tl.umap(latent_adata)

# save umap representations to original seq and spatial_datasets
seq_data.obsm["X_umap"] = latent_adata.obsm["X_umap"][: seq_data.shape[0]]
spatial_data.obsm["X_umap"] = latent_adata.obsm["X_umap"][seq_data.shape[0] :]
```

Example 12 (python):
```python
# umap of the combined latent space
sc.pl.umap(latent_adata, color="labels", show=True)
```

Example 13 (python):
```python
# umap of sequencing dataset
sc.pl.umap(seq_data, color="cell_type")
```

Example 14 (python):
```python
# umap of spatial dataset
sc.pl.umap(spatial_data, color="str_labels")
```

Example 15 (python):
```python
# utility function for scoring the imputation


def imputation_score(model, data_spatial, gene_ids_test, normalized=True):
    _, fish_imputation = model.get_imputed_values(normalized=normalized)
    original, imputed = (
        data_spatial.X[:, gene_ids_test],
        fish_imputation[:, gene_ids_test],
    )

    if normalized:
        original = original / data_spatial.X.sum(axis=1).reshape(-1, 1)

    spearman_gene = []
    for g in range(imputed.shape[1]):
        if np.all(imputed[:, g] == 0):
            correlation = 0
        else:
            correlation = spearmanr(original[:, g], imputed[:, g])[0]
        spearman_gene.append(correlation)
    return np.median(np.array(spearman_gene))


imputation_score(model, spatial_data, rand_test_gene_idx, True)
```

Example 16 (unknown):
```unknown
0.2054094104047183
```

Example 17 (python):
```python
def plot_gene_spatial(model, data_spatial, gene):
    data_seq = model.adatas[0]
    data_fish = data_spatial

    fig, (ax_gt, ax) = plt.subplots(1, 2)

    if isinstance(gene, str):
        gene_id = list(data_seq.gene_names).index(gene)
    else:
        gene_id = gene

    x_coord = data_fish.obs["x_coord"]
    y_coord = data_fish.obs["y_coord"]

    def order_by_strenght(x, y, z):
        ind = np.argsort(z)
        return x[ind], y[ind], z[ind]

    s = 20

    def transform(data):
        return np.log(1 + 100 * data)

    # Plot groundtruth
    x, y, z = order_by_strenght(
        x_coord, y_coord, data_fish.X[:, gene_id] / (data_fish.X.sum(axis=1) + 1)
    )
    ax_gt.scatter(x, y, c=transform(z), s=s, edgecolors="none", marker="s", cmap="Reds")
    ax_gt.set_title("Groundtruth")
    ax_gt.axis("off")

    _, imputed = model.get_imputed_values(normalized=True)
    x, y, z = order_by_strenght(x_coord, y_coord, imputed[:, gene_id])
    ax.scatter(x, y, c=transform(z), s=s, edgecolors="none", marker="s", cmap="Reds")
    ax.set_title("Imputed")
    ax.axis("off")
    plt.tight_layout()
    plt.show()


assert "Lamp5" in rand_test_genes
plot_gene_spatial(model, spatial_data, 9)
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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version 1.2.1
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
adata_path = os.path.join(save_dir.name, "lung_atlas.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://figshare.com/ndownloader/files/24539942",
)
adata
```

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 32472 × 15148
    obs: 'dataset', 'location', 'nGene', 'nUMI', 'patientGroup', 'percent.mito', 'protocol', 'sanger_type', 'size_factors', 'sampling_method', 'batch', 'cell_type', 'donor'
    layers: 'counts'
```

Example 9 (python):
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

Example 10 (unknown):
```unknown
Number of genes before HVG selection: 15148
Number of genes after HVG selection: 2000
```

Example 11 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
scvi_model = scvi.model.SCVI(adata, n_layers=2, n_latent=30, gene_likelihood="nb")
scvi_model.train(max_epochs=300)
```

Example 12 (unknown):
```unknown
classifier_parameters={"logits": False}
```

Example 13 (unknown):
```unknown
scvi-tools>=1.1.0
```

Example 14 (unknown):
```unknown
linear_classifier=True
```

Example 15 (python):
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

Example 16 (unknown):
```unknown
INFO     Training for 100 epochs.
```

Example 17 (python):
```python
model_fix = scvi.model.SCANVI.from_scvi_model(
    scvi_model,
    adata=adata,
    labels_key="cell_type",
    unlabeled_category="Unknown",
)
model_fix.train(max_epochs=100, check_val_every_n_epoch=1)
```

Example 18 (unknown):
```unknown
INFO     Training for 100 epochs.
```

Example 19 (python):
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

Example 20 (unknown):
```unknown
INFO     Training for 100 epochs.
```

Example 21 (python):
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

Example 22 (unknown):
```unknown
plot_classification_metrics(model_no_fix, model_fix, model_fix_linear)
```

Example 23 (python):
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

Example 24 (unknown):
```unknown
plot_confusion_matrices(model_no_fix, model_fix, model_fix_linear, subset="validation")
```

Example 25 (python):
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

Example 26 (unknown):
```unknown
plot_latent_umaps(model_no_fix, model_fix, model_fix_linear, color="cell_type")
```

Example 27 (python):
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

Example 28 (python):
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

Example 29 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 30 (unknown):
```unknown
<plottable.table.Table at 0x744a72bb0170>
```

---

## Spatial mapping with Tangram — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/spatial/tangram_scvi_tools.html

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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
adata_sp = sq.datasets.visium_fluo_adata_crop("data/visium_fluo_adata_crop.h5ad")
adata_sp = adata_sp[adata_sp.obs.cluster.isin([f"Cortex_{i}" for i in np.arange(1, 5)])].copy()
img = sq.datasets.visium_fluo_image_crop("data/visium_fluo_image_crop.h5ad")

adata_sc = sq.datasets.sc_mouse_cortex("data/sc_mouse_cortex.h5ad")

sc.pp.filter_genes(adata_sp, min_cells=1)
sc.pp.filter_genes(adata_sc, min_cells=1)
```

Example 8 (python):
```python
fig, axs = plt.subplots(1, 2, figsize=(12, 4))
sq.pl.spatial_scatter(adata_sp, color="cluster", alpha=0.7, frameon=False, ax=axs[0])
sc.pl.umap(adata_sc, color="cell_subclass", size=10, frameon=False, ax=axs[1])
```

Example 9 (python):
```python
mdata = mudata.MuData(
    {
        "sp": adata_sp,
        "sc": adata_sc,
    }
)
```

Example 10 (python):
```python
sq.im.process(img=img, layer="image", method="smooth")
sq.im.segment(
    img=img,
    layer="image_smooth",
    method="watershed",
    channel=0,
)
# define image layer to use for segmentation
features_kwargs = {
    "segmentation": {
        "label_layer": "segmented_watershed",
        "props": ["label", "centroid"],
        "channels": [1, 2],
    }
}
# calculate segmentation features
sq.im.calculate_image_features(
    adata_sp,
    img,
    layer="image",
    key_added="image_features",
    features_kwargs=features_kwargs,
    features="segmentation",
    mask_circle=True,
)
```

Example 11 (python):
```python
adata_sp.obs["cell_count"] = adata_sp.obsm["image_features"]["segmentation_label"]
sq.pl.spatial_scatter(adata_sp, color=["cluster", "cell_count"], frameon=False, wspace=0.01)
```

Example 12 (python):
```python
sc.tl.rank_genes_groups(adata_sc, groupby="cell_subclass", use_raw=False)
```

Example 13 (python):
```python
markers_df = pd.DataFrame(adata_sc.uns["rank_genes_groups"]["names"]).iloc[0:100, :]
genes_sc = np.unique(markers_df.melt().value.values)
genes_st = adata_sp.var_names.values
genes = list(set(genes_sc).intersection(set(genes_st)))
len(genes)
```

Example 14 (python):
```python
target_count = adata_sp.obs.cell_count.sum()
adata_sp.obs["density_prior"] = np.asarray(adata_sp.obs.cell_count) / target_count
rna_count_per_spot = np.asarray(adata_sp.X.sum(axis=1)).squeeze()
adata_sp.obs["rna_count_based_density"] = rna_count_per_spot / np.sum(rna_count_per_spot)
adata_sp.obs["uniform_density"] = np.ones(adata_sp.X.shape[0]) / adata_sp.X.shape[0]
adata_sp.var_names_make_unique()
mdata.mod["sp"].var_names_make_unique()
mdata.mod["sc"].var_names_make_unique()
mdata.mod["sp_train"] = mdata.mod["sp"][:, genes].copy()
mdata.mod["sc_train"] = mdata.mod["sc"][:, genes].copy()
mdata.update()
```

Example 15 (unknown):
```unknown
constrained=False
```

Example 16 (unknown):
```unknown
target_count=None
```

Example 17 (unknown):
```unknown
density_prior_key="rna_count_based_density"
```

Example 18 (python):
```python
Tangram.setup_mudata(
    mdata,
    density_prior_key="density_prior",
    modalities={
        "density_prior_key": "sp_train",
        "sc_layer": "sc_train",
        "sp_layer": "sp_train",
    },
)
model = Tangram(mdata, constrained=True, target_count=target_count)
model.train()
mapper = model.get_mapper_matrix()
mdata.mod["sc"].obsm["tangram_mapper"] = mapper
labels = mdata.mod["sc"].obs.cell_subclass
mdata.mod["sp"].obsm["tangram_ct_pred"] = model.project_cell_annotations(
    mdata.mod["sc"], mdata.mod["sp"], mapper, labels
)
mdata.mod["sp_sc_projection"] = model.project_genes(mdata.mod["sc"], mdata.mod["sp"], mapper)
adata_sp.obs = adata_sp.obs.join(adata_sp.obsm["tangram_ct_pred"])
```

Example 19 (unknown):
```unknown
INFO     Jax module moved to TFRT_CPU_0.Note: Pytorch lightning will show GPU is not being used for the Trainer.
```

Example 20 (python):
```python
sq.pl.spatial_scatter(
    adata_sp,
    color=["L2/3 IT", "L4", "L5 IT", "L5 PT", "L6 CT", "L6 IT", "L6b"],
    wspace=0.01,
    ncols=2,
)
```

---

## Using Python in R with reticulate — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/r/python_in_R.html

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

Example 2 (python):
```python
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

Example 5 (unknown):
```unknown
environment
```

Example 6 (python):
```python
py_lst <- r_to_py(lst)
print(py_lst)
print(typeof(py_lst))
print(class(py_lst))
```

Example 7 (unknown):
```unknown
[1.0, 2.0, 3.0]
[1] "environment"
[1] "python.builtin.list"   "python.builtin.object"
```

Example 8 (unknown):
```unknown
lst.append(5)
```

Example 9 (unknown):
```unknown
lst$append(5)
```

Example 10 (python):
```python
py_lst$append(5)
print(py_lst)
```

Example 11 (unknown):
```unknown
[1.0, 2.0, 3.0, 5.0]
```

Example 12 (unknown):
```unknown
as.integer(0)
```

Example 13 (unknown):
```unknown
# This will fail.
py_lst$pop(0)
```

Example 14 (unknown):
```unknown
Error in py_call_impl(callable, dots$args, dots$keywords): TypeError: integer argument expected, got float
Traceback:

1. py_lst$pop(0)
2. py_call_impl(callable, dots$args, dots$keywords)
```

Example 15 (python):
```python
py_lst$pop(0L)
print(py_lst)
```

Example 16 (unknown):
```unknown
[2.0, 3.0, 5.0]
```

Example 17 (python):
```python
lst <- py_to_r(py_lst)
print(lst)
```

Example 18 (unknown):
```unknown
sc <- import('scanpy', convert = FALSE)
```

Example 19 (unknown):
```unknown
data("pbmc3k")
pbmc <- pbmc3k
```

Example 20 (python):
```python
An object of class Seurat 
13714 features across 2700 samples within 1 assay 
Active assay: RNA (13714 features, 0 variable features)
```

Example 21 (python):
```python
adata <- convertFormat(pbmc, from="seurat", to="anndata", main_layer="counts", drop_single_values=FALSE)
adata
```

Example 22 (unknown):
```unknown
AnnData object with n_obs × n_vars = 2700 × 13714
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'seurat_annotations'
    var: 'name'
```

Example 23 (python):
```python
adata$obs$head()
```

Example 24 (unknown):
```unknown
orig.ident  nCount_RNA  nFeature_RNA seurat_annotations
AAACATACAACCAC     pbmc3k      2419.0           779       Memory CD4 T
AAACATTGAGCTAC     pbmc3k      4903.0          1352                  B
AAACATTGATCAGC     pbmc3k      3147.0          1129       Memory CD4 T
AAACCGTGCTTCCG     pbmc3k      2639.0           960         CD14+ Mono
AAACCGTGTATGCG     pbmc3k       980.0           521                 NK
```

Example 25 (python):
```python
class(adata$obs)
```

Example 26 (python):
```python
head(py_to_r(adata$obs))
```

Example 27 (unknown):
```unknown
py_to_r(), r_to_py()
```

Example 28 (python):
```python
class(adata)
```

Example 29 (python):
```python
class(py_to_r(adata))
```

Example 30 (python):
```python
# Convert adata object to R AnnDataR6 object.
adata <- py_to_r(adata)
```

Example 31 (python):
```python
X_norm <- sc$pp$normalize_total(adata, target_sum = 1e+09, inplace = FALSE)["X"]
adata$layers["X_norm"] <- X_norm
```

Example 32 (python):
```python
head(as.data.frame(adata$layers["X_norm"]))
```

Example 33 (python):
```python
sI <- sessionInfo()
sI$loadedOnly <- NULL
print(sI, locale=FALSE)
```

Example 34 (unknown):
```unknown
R version 4.0.3 (2020-10-10)
Platform: x86_64-conda-linux-gnu (64-bit)
Running under: Ubuntu 16.04.6 LTS

Matrix products: default
BLAS/LAPACK: /data/yosef2/users/jhong/miniconda3/envs/r_tutorial/lib/libopenblasp-r0.3.12.so

attached base packages:
[1] stats     graphics  grDevices utils     datasets  methods   base     

other attached packages:
[1] stxBrain.SeuratData_0.1.1 pbmc3k.SeuratData_3.1.4  
[3] ifnb.SeuratData_3.0.0     SeuratData_0.2.1         
[5] SeuratObject_4.0.2        Seurat_4.0.4             
[7] sceasy_0.0.6              anndata_0.7.5.3          
[9] reticulate_1.22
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

Example 2 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 3 (python):
```python
import os
import tempfile

import matplotlib.pyplot as plt
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
adata_path = os.path.join(save_dir.name, "pbmc_10k_protein_v3.h5ad")
adata = sc.read(
    adata_path,
    backup_url="https://github.com/YosefLab/scVI-data/raw/master/pbmc_10k_protein_v3.h5ad?raw=true",
)

adata
```

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 6855 × 16727
    obs: 'n_genes', 'percent_mito', 'n_counts'
    var: 'n_cells', 'highly_variable', 'encode', 'hvg_encode'
    uns: 'protein_names'
    obsm: 'protein_expression'
```

Example 9 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=10e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`

sc.pp.highly_variable_genes(
    adata, flavor="seurat_v3", layer="counts", n_top_genes=1000, subset=True
)
```

Example 10 (python):
```python
scvi.model.LinearSCVI.setup_anndata(adata, layer="counts")
model = scvi.model.LinearSCVI(adata, n_latent=10)
```

Example 11 (unknown):
```unknown
model.train(max_epochs=250, plan_kwargs={"lr": 5e-3}, check_val_every_n_epoch=10)
```

Example 12 (unknown):
```unknown
train_elbo = model.history["elbo_train"][1:]
test_elbo = model.history["elbo_validation"]

ax = train_elbo.plot()
test_elbo.plot(ax=ax)
```

Example 13 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 14 (python):
```python
Z_hat = model.get_latent_representation()
for i, z in enumerate(Z_hat.T):
    adata.obs[f"Z_{i}"] = z
```

Example 15 (python):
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

Example 16 (unknown):
```unknown
loadings = model.get_loadings()
loadings.head()
```

Example 17 (python):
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

Example 18 (unknown):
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

Example 19 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
SCVI_CLUSTERS_KEY = "leiden_scVI"

adata.obsm[SCVI_LATENT_KEY] = Z_hat
sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY, n_neighbors=20)
sc.tl.umap(adata, min_dist=0.3)
sc.tl.leiden(adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.8)
```

Example 20 (python):
```python
sc.pl.umap(adata, color=[SCVI_CLUSTERS_KEY])
```

Example 21 (python):
```python
zs = [f"Z_{i}" for i in range(model.n_latent)]
sc.pl.umap(adata, color=zs, ncols=3)
```

---

## Data loading and preparation — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/quick_start/data_loading.html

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
  - CITE-seq case#
    - setup_mudata#
    - setup_anndata#
  - Viewing the scvi-tools data setup#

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

Example 5 (python):
```python
import os
import tempfile

import anndata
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
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 7 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 8 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 9 (python):
```python
pbmc3k_path = os.path.join(save_dir.name, "pbmc3k.h5ad")

pbmc3k = sc.read(filename=pbmc3k_path, backup_url="http://falexwolf.de/data/pbmc3k_raw.h5ad")
pbmc3k
```

Example 10 (unknown):
```unknown
AnnData object with n_obs × n_vars = 2700 × 32738
    var: 'gene_ids'
```

Example 11 (unknown):
```unknown
pbmc3k.var.head()
```

Example 12 (python):
```python
def download_data(
    save_path: str, fname: str = "pbmc5k_protein_filtered_feature_bc_matrix.h5"
) -> str:
    """Download the data files."""
    return pooch.retrieve(
        url="https://cf.10xgenomics.com/samples/cell-exp/3.0.2/5k_pbmc_protein_v3/5k_pbmc_protein_v3_filtered_feature_bc_matrix.h5",
        known_hash="7695e6b1888bdae6f53b3a28a99f0a0cdf387d1685e330a597cdd4b5541f8abd",
        fname=fname,
        path=save_path,
    )
```

Example 13 (unknown):
```unknown
h5_path = download_data(save_dir.name)
```

Example 14 (unknown):
```unknown
pbmc5k = muon.read_10x_h5(h5_path)
```

Example 15 (unknown):
```unknown
MuData object with n_obs × n_vars = 5247 × 33570
  var:	'gene_ids', 'feature_types', 'genome', 'pattern', 'read', 'sequence'
  2 modalities
    rna:	5247 x 33538
      var:	'gene_ids', 'feature_types', 'genome', 'pattern', 'read', 'sequence'
    prot:	5247 x 32
      var:	'gene_ids', 'feature_types', 'genome', 'pattern', 'read', 'sequence'
```

Example 16 (unknown):
```unknown
pbmc5k.var_names_make_unique()
```

Example 17 (python):
```python
adata = anndata.concat([pbmc3k, pbmc5k.mod["rna"]], join="inner", label="batch")
```

Example 18 (python):
```python
adata.obs.sample(n=5)
```

Example 19 (python):
```python
print("# cells, # genes before filtering:", adata.shape)

sc.pp.filter_genes(adata, min_counts=3)
sc.pp.filter_cells(adata, min_counts=3)

print("# cells, # genes after filtering:", adata.shape)
```

Example 20 (unknown):
```unknown
# cells, # genes before filtering: (7947, 20453)
# cells, # genes after filtering: (7947, 14309)
```

Example 21 (python):
```python
adata.layers["counts"] = adata.X.copy()
```

Example 22 (python):
```python
sc.pp.normalize_total(adata)
sc.pp.log1p(adata)
```

Example 23 (python):
```python
adata.raw = adata
```

Example 24 (python):
```python
mdata = muon.MuData({"rna": adata.copy(), "log_norm_rna": adata.copy()}, axis=-1)
# Now rna is count-based and log_norm_rna is log-normalized
mdata.mod["rna"].X = mdata.mod["rna"].layers["counts"]
del mdata.mod["rna"].raw
del mdata.mod["rna"].layers["counts"]
del mdata.mod["log_norm_rna"].layers["counts"]
mdata
```

Example 25 (unknown):
```unknown
MuData object with n_obs × n_vars = 7947 × 14309 (shared obs and var) 
  2 modalities
    rna:	7947 x 14309
      obs:	'batch', 'n_counts'
      var:	'n_counts'
      uns:	'log1p'
    log_norm_rna:	7947 x 14309
      obs:	'batch', 'n_counts'
      var:	'n_counts'
      uns:	'log1p'
```

Example 26 (unknown):
```unknown
setup_anndata
```

Example 27 (unknown):
```unknown
setup_anndata
```

Example 28 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
```

Example 29 (unknown):
```unknown
setup_mudata
```

Example 30 (python):
```python
# totalVI requires dense protein data
pbmc5k.mod["prot"].X = (
    np.asarray(pbmc5k.mod["prot"].X.A)
    if hasattr(pbmc5k.mod["prot"].X, "A")
    else np.asarray(pbmc5k.mod["prot"].X.toarray())
)
scvi.model.TOTALVI.setup_mudata(
    pbmc5k,
    protein_layer=None,
    rna_layer=None,
    modalities={"protein_layer": "prot", "rna_layer": "rna"},
)
```

Example 31 (unknown):
```unknown
setup_anndata
```

Example 32 (python):
```python
adata_pbm5k = pbmc5k.mod["rna"]
adata_pbm5k.obsm["prot"] = pbmc5k.mod["prot"].to_df()

scvi.model.TOTALVI.setup_anndata(
    adata_pbm5k,
    protein_expression_obsm_key="prot",
)
```

Example 33 (python):
```python
INFO     Using column names from columns of adata.obsm['prot']
```

Example 34 (unknown):
```unknown
setup_anndata
```

Example 35 (unknown):
```unknown
setup_mudata
```

Example 36 (unknown):
```unknown
setup_anndata
```

Example 37 (unknown):
```unknown
setup_mudata
```

Example 38 (python):
```python
model = scvi.model.TOTALVI(adata_pbm5k)
model.view_anndata_setup(adata_pbm5k)
```

Example 39 (unknown):
```unknown
INFO     Computing empirical prior initialization for protein background.
```

Example 40 (unknown):
```unknown
Anndata setup with scvi-tools version 1.2.0.
```

Example 41 (unknown):
```unknown
Setup via `TOTALVI.setup_anndata` with arguments:
```

Example 42 (unknown):
```unknown
{
│   'protein_expression_obsm_key': 'prot',
│   'protein_names_uns_key': None,
│   'batch_key': None,
│   'layer': None,
│   'size_factor_key': None,
│   'categorical_covariate_keys': None,
│   'continuous_covariate_keys': None
}
```

Example 43 (unknown):
```unknown
Summary Statistics         
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃     Summary Stat Key     ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│         n_batch          │   1   │
│         n_cells          │ 5247  │
│ n_extra_categorical_covs │   0   │
│ n_extra_continuous_covs  │   0   │
│         n_labels         │   1   │
│        n_proteins        │  32   │
│          n_vars          │ 33538 │
└──────────────────────────┴───────┘
```

Example 44 (python):
```python
Data Registry                
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃    scvi-tools Location    ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│      X       │          adata.X          │
│    batch     │ adata.obs['_scvi_batch']  │
│    labels    │ adata.obs['_scvi_labels'] │
│   proteins   │    adata.obsm['prot']     │
└──────────────┴───────────────────────────┘
```

Example 45 (python):
```python
labels State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃      Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_labels'] │     0      │          0          │
└───────────────────────────┴────────────┴─────────────────────┘
```

Example 46 (python):
```python
batch State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃     Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_batch'] │     0      │          0          │
└──────────────────────────┴────────────┴─────────────────────┘
```

Example 47 (unknown):
```unknown
setup_mudata
```

Example 48 (unknown):
```unknown
setup_anndata
```

---

## PeakVI: Analyzing scATACseq data — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/atac/PeakVI.html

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

Example 3 (python):
```python
import os
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import scanpy as sc
import scvi
import torch
```

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(4, 4), frameon=False)
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor" : "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
# download preprocessed dataset
adata_path = os.path.join(save_dir.name, "lung_atlas_preprocessed.h5ad")

adata = sc.read(
    adata_path,
    backup_url="https://figshare.com/ndownloader/files/52859288",
)
adata
```

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4585 × 33142
    obs: 'batch_id'
    var: 'chr', 'start', 'end', 'n_cells'
```

Example 9 (python):
```python
scvi.model.PEAKVI.setup_anndata(adata)
```

Example 10 (python):
```python
model = scvi.model.PEAKVI(adata)
model.train()
```

Example 11 (unknown):
```unknown
Monitored metric reconstruction_loss_validation did not improve in the last 50 records. Best score: 13005.790. Signaling Trainer to stop.
```

Example 12 (unknown):
```unknown
model_dir = os.path.join(save_dir.name, "peakvi_pbmc")
model.save(model_dir, overwrite=True)
```

Example 13 (python):
```python
model = scvi.model.PEAKVI.load(model_dir, adata=adata)
```

Example 14 (unknown):
```unknown
INFO     File /tmp/tmpc1ydr4c2/peakvi_pbmc/model.pt already downloaded
```

Example 15 (python):
```python
PEAKVI_LATENT_KEY = "X_peakvi"

latent = model.get_latent_representation()
adata.obsm[PEAKVI_LATENT_KEY] = latent
latent.shape
```

Example 16 (python):
```python
PEAKVI_CLUSTERS_KEY = "clusters_peakvi"

# compute the k-nearest-neighbor graph that is used in both clustering and umap algorithms
sc.pp.neighbors(adata, use_rep=PEAKVI_LATENT_KEY)
# compute the umap
sc.tl.umap(adata, min_dist=0.2)
# cluster the space (we use a lower resolution to get fewer clusters than the default)
sc.tl.leiden(adata, key_added=PEAKVI_CLUSTERS_KEY, resolution=0.2)
```

Example 17 (python):
```python
sc.pl.umap(adata, color=PEAKVI_CLUSTERS_KEY)
```

Example 18 (unknown):
```unknown
batch_correction=True
```

Example 19 (python):
```python
# (1.1) using a known factor to compare two clusters
da_res11 = model.differential_accessibility(
    groupby=PEAKVI_CLUSTERS_KEY, group1="3", group2="0", test_mode="two"
)

# (1.2) using a known factor to compare a cluster against all other clusters
## if we only provide group1, group2 is all other cells by default
da_res12 = model.differential_accessibility(groupby=PEAKVI_CLUSTERS_KEY, group1="3")

# (2.1) using indices to compare two clusters
## we can use boolean masks or integer indices for the `idx1` and `idx2` arguments
da_res21 = model.differential_accessibility(
    idx1=adata.obs[PEAKVI_CLUSTERS_KEY] == "3",
    idx2=adata.obs[PEAKVI_CLUSTERS_KEY] == "0",
    test_mode="two",
)
# (2.2) using indices to compare a cluster against all other clusters
## if we don't provide idx2, it uses all other cells as the contrast
da_res22 = model.differential_accessibility(
    idx1=np.where(adata.obs[PEAKVI_CLUSTERS_KEY] == "3"),
)

da_res22.head()
```

Example 20 (unknown):
```unknown
bayes_factor
```

Example 21 (unknown):
```unknown
effect_size
```

Example 22 (unknown):
```unknown
est_prob2 - est_prob1
```

Example 23 (unknown):
```unknown
emp_prob2 - emp_prob1
```

Example 24 (unknown):
```unknown
est_prob{1,2}
```

Example 25 (unknown):
```unknown
emp_prob{1,2}
```

Example 26 (python):
```python
plt.scatter(da_res22.effect_size, da_res22.prob_da, s=1)
plt.xlabel("effect size")
plt.ylabel("probability of DA")
plt.show()

da_res22.loc[da_res22.is_da_fdr].sort_values("prob_da", ascending=False).head(10)
```

Example 27 (unknown):
```unknown
chr11:60222766-60223569
```

---

## Stereoscope applied to left ventricule data — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/spatial/stereoscope_heart_LV_tutorial.html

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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.1.6
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
adata_path = os.path.join(save_dir.name, "adata.h5ad")

sc_adata = sc.read(
    adata_path,
    backup_url="https://ndownloader.figshare.com/files/26153564",
)
sc_adata
```

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 35928 × 33538
    obs: 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'version', 'cell_states'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45'
    obsm: 'X_pca', 'X_umap'
```

Example 9 (python):
```python
sc.pp.filter_genes(sc_adata, min_counts=10)
sc_adata
```

Example 10 (unknown):
```unknown
AnnData object with n_obs × n_vars = 35928 × 25145
    obs: 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'version', 'cell_states'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts'
    obsm: 'X_pca', 'X_umap'
```

Example 11 (python):
```python
sc_adata.obs["combined"] = [
    sc_adata.obs.loc[i, "cell_source"] + sc_adata.obs.loc[i, "donor"] for i in sc_adata.obs_names
]
sc_adata
```

Example 12 (unknown):
```unknown
AnnData object with n_obs × n_vars = 35928 × 25145
    obs: 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'version', 'cell_states', 'combined'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts'
    obsm: 'X_pca', 'X_umap'
```

Example 13 (python):
```python
non_mito_genes_list = [name for name in sc_adata.var_names if not name.startswith("MT-")]
sc_adata = sc_adata[:, non_mito_genes_list]
sc_adata
```

Example 14 (unknown):
```unknown
View of AnnData object with n_obs × n_vars = 35928 × 25132
    obs: 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'version', 'cell_states', 'combined'
    var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts'
    obsm: 'X_pca', 'X_umap'
```

Example 15 (python):
```python
sc_adata.layers["counts"] = sc_adata.X.copy()
sc.pp.normalize_total(sc_adata, target_sum=1e5)
sc.pp.log1p(sc_adata)
sc_adata.raw = sc_adata
```

Example 16 (python):
```python
sc.pp.highly_variable_genes(
    sc_adata,
    n_top_genes=7000,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="combined",
    span=1,
)
```

Example 17 (python):
```python
sc_adata.obs["cell_states"].value_counts()
```

Example 18 (unknown):
```unknown
cell_states
EC2_cap        2000
EC5_art        2000
EC1_cap        2000
SMC1_basic     2000
FB1            2000
PC1_vent       2000
vCM1           2000
vCM3           2000
vCM4           2000
vCM2           2000
PC3_str        2000
FB4            1912
EC3_cap        1712
EC6_ven        1292
DOCK4+MØ1       970
EC4_immune      751
CD4+T_cytox     642
NC1             524
Mast            453
FB3             436
CD8+T_cytox     429
LYVE1+MØ1       394
LYVE1+MØ2       390
CD8+T_tem       368
SMC2_art        323
NK              322
FB2             308
FB5             245
vCM5            235
CD16+Mo         234
Mo_pi           227
NKT             224
LYVE1+MØ3       223
CD4+T_tem       170
DC              143
CD14+Mo         132
Adip1           126
MØ_AgP          116
B_cells         112
NC2             102
DOCK4+MØ2        99
EC8_ln           90
NC4              59
MØ_mod           48
NC3              39
Meso             30
Adip2            15
Adip4            11
Adip3             8
NØ                7
IL17RA+Mo         3
NC5               2
NC6               2
Name: count, dtype: int64
```

Example 19 (python):
```python
st_adata = sc.datasets.visium_sge(sample_id="V1_Human_Heart")
st_adata.var_names_make_unique()
```

Example 20 (python):
```python
st_adata.var["mt"] = st_adata.var_names.str.startswith("MT-")
sc.pp.calculate_qc_metrics(st_adata, qc_vars=["mt"], inplace=True)
st_adata
```

Example 21 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4247 × 36601
    obs: 'in_tissue', 'array_row', 'array_col', 'n_genes_by_counts', 'log1p_n_genes_by_counts', 'total_counts', 'log1p_total_counts', 'pct_counts_in_top_50_genes', 'pct_counts_in_top_100_genes', 'pct_counts_in_top_200_genes', 'pct_counts_in_top_500_genes', 'total_counts_mt', 'log1p_total_counts_mt', 'pct_counts_mt'
    var: 'gene_ids', 'feature_types', 'genome', 'mt', 'n_cells_by_counts', 'mean_counts', 'log1p_mean_counts', 'pct_dropout_by_counts', 'total_counts', 'log1p_total_counts'
    uns: 'spatial'
    obsm: 'spatial'
```

Example 22 (python):
```python
fig, axs = plt.subplots(1, 4, figsize=(10, 2))
sns.distplot(st_adata.obs["total_counts"], kde=False, ax=axs[0])
sns.distplot(
    st_adata.obs["total_counts"][st_adata.obs["total_counts"] < 20000],
    kde=False,
    bins=60,
    ax=axs[1],
)
sns.distplot(st_adata.obs["n_genes_by_counts"], kde=False, bins=60, ax=axs[2])
sns.distplot(
    st_adata.obs["n_genes_by_counts"][st_adata.obs["n_genes_by_counts"] < 1000],
    kde=False,
    bins=60,
    ax=axs[3],
)
plt.tight_layout()
plt.show()
```

Example 23 (python):
```python
sc.pp.filter_cells(st_adata, min_counts=500)
sc.pp.filter_cells(st_adata, min_genes=500)
sc.pl.violin(
    st_adata,
    ["n_genes_by_counts", "total_counts", "pct_counts_mt"],
    jitter=0.25,
    multi_panel=True,
)
st_adata
```

Example 24 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4218 × 36601
    obs: 'in_tissue', 'array_row', 'array_col', 'n_genes_by_counts', 'log1p_n_genes_by_counts', 'total_counts', 'log1p_total_counts', 'pct_counts_in_top_50_genes', 'pct_counts_in_top_100_genes', 'pct_counts_in_top_200_genes', 'pct_counts_in_top_500_genes', 'total_counts_mt', 'log1p_total_counts_mt', 'pct_counts_mt', 'n_counts', 'n_genes'
    var: 'gene_ids', 'feature_types', 'genome', 'mt', 'n_cells_by_counts', 'mean_counts', 'log1p_mean_counts', 'pct_dropout_by_counts', 'total_counts', 'log1p_total_counts'
    uns: 'spatial'
    obsm: 'spatial'
```

Example 25 (python):
```python
sc.pl.spatial(st_adata, img_key="hires", color=["TTN"])
```

Example 26 (python):
```python
intersect = np.intersect1d(sc_adata.var_names, st_adata.var_names)
st_adata = st_adata[:, intersect].copy()
sc_adata = sc_adata[:, intersect].copy()
```

Example 27 (python):
```python
RNAStereoscope.setup_anndata(sc_adata, layer="counts", labels_key="cell_states")
```

Example 28 (python):
```python
sc_model_path = os.path.join(save_dir.name, "sc_model")

sc_model = RNAStereoscope(sc_adata)
sc_model.train(max_epochs=100)
sc_model.history["elbo_train"][10:].plot()
sc_model.save(sc_model_path, overwrite=True)
```

Example 29 (python):
```python
st_adata.layers["counts"] = st_adata.X.copy()
SpatialStereoscope.setup_anndata(st_adata, layer="counts")
```

Example 30 (python):
```python
spatial_model_path = os.path.join(save_dir.name, "spatial_model")

spatial_model = SpatialStereoscope.from_rna_model(st_adata, sc_model)
spatial_model.train(max_epochs=2000)
spatial_model.history["elbo_train"][10:].plot()
spatial_model.save(spatial_model_path, overwrite=True)
```

Example 31 (python):
```python
st_adata.obsm["deconvolution"] = spatial_model.get_proportions()

# also copy as single field in the anndata for visualization
for ct in st_adata.obsm["deconvolution"].columns:
    st_adata.obs[ct] = st_adata.obsm["deconvolution"][ct]
```

Example 32 (python):
```python
# low dpi for uploading to github
sc.settings.set_figure_params(
    dpi=60, color_map="RdPu", dpi_save=200, vector_friendly=True, format="svg"
)
sc.pl.spatial(
    st_adata,
    img_key="hires",
    color=["EC5_art", "EC6_ven"],
    size=1.2,
    color_map="inferno",
)
```

---

## scBasset: Batch correction of scATACseq data — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/atac/scbasset_batch.html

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

Example 5 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 6 (unknown):
```unknown
Last run with scvi-tools version: 1.1.0
```

Example 7 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 8 (python):
```python
adata = sc.read(
    "data/buen_ad_sc.h5ad",
    backup_url="https://storage.googleapis.com/scbasset_tutorial_data/buen_ad_sc.h5ad",
)
adata
```

Example 9 (unknown):
```unknown
AnnData object with n_obs × n_vars = 2034 × 103151
    obs: 'cell_barcode', 'label', 'batch'
    var: 'chr', 'start', 'end', 'n_cells'
    uns: 'label_colors'
```

Example 10 (python):
```python
adata.obs["batch"]
```

Example 11 (python):
```python
BATCH_KEY = "batch"
adata.obs[BATCH_KEY].value_counts()
```

Example 12 (unknown):
```unknown
batch
BM0828    533
BM1077    507
BM1137    402
BM1214    298
BM0106    203
other      91
Name: count, dtype: int64
```

Example 13 (python):
```python
LABEL_KEY = "label"
adata.obs[LABEL_KEY].value_counts()
```

Example 14 (unknown):
```unknown
label
CMP     502
GMP     402
HSC     347
LMPP    160
MPP     142
pDC     141
MEP     138
CLP      78
mono     64
UNK      60
Name: count, dtype: int64
```

Example 15 (python):
```python
print("before filtering:", adata.shape)
min_cells = int(adata.n_obs * 0.05)  # threshold: 5% of cells
sc.pp.filter_genes(adata, min_cells=min_cells)  # in-place filtering of regions
print("after filtering:", adata.shape)
```

Example 16 (unknown):
```unknown
before filtering: (2034, 103151)
after filtering: (2034, 33247)
```

Example 17 (python):
```python
adata.var.sample(10)
```

Example 18 (unknown):
```unknown
scvi.data.add_dna_sequence
```

Example 19 (python):
```python
scvi.data.add_dna_sequence(
    adata,
    chr_var_key="chr",
    start_var_key="start",
    end_var_key="end",
    genome_name="hg19",
    genome_dir="data",
)
adata
```

Example 20 (unknown):
```unknown
Working...: 100%|██████████| 24/24 [00:01<00:00, 13.53it/s]
```

Example 21 (unknown):
```unknown
AnnData object with n_obs × n_vars = 2034 × 33247
    obs: 'cell_barcode', 'label', 'batch'
    var: 'chr', 'start', 'end', 'n_cells'
    uns: 'label_colors'
    varm: 'dna_sequence', 'dna_code'
```

Example 22 (unknown):
```unknown
dna_sequence
```

Example 23 (python):
```python
adata.varm["dna_sequence"]
```

Example 24 (unknown):
```unknown
setup_anndata
```

Example 25 (python):
```python
bdata = adata.transpose()
bdata.layers["binary"] = (bdata.X.copy() > 0).astype(float)
scvi.external.SCBASSET.setup_anndata(
    bdata, layer="binary", dna_code_key="dna_code", batch_key=BATCH_KEY
)
```

Example 26 (python):
```python
INFO     Using column names from columns of adata.obsm['dna_code']
```

Example 27 (unknown):
```unknown
l2_reg_cell_embedding
```

Example 28 (unknown):
```unknown
model = scvi.external.SCBASSET(bdata, l2_reg_cell_embedding=1e-8)
model.view_anndata_setup()
```

Example 29 (unknown):
```unknown
Anndata setup with scvi-tools version 1.1.0.
```

Example 30 (unknown):
```unknown
Setup via `SCBASSET.setup_anndata` with arguments:
```

Example 31 (unknown):
```unknown
{'dna_code_key': 'dna_code', 'layer': 'binary', 'batch_key': 'batch'}
```

Example 32 (unknown):
```unknown
Summary Statistics     
┏━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃ Summary Stat Key ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│     n_batch      │   6   │
│     n_cells      │ 33247 │
│    n_dna_code    │ 1344  │
│      n_vars      │ 2034  │
└──────────────────┴───────┘
```

Example 33 (python):
```python
Data Registry               
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃   scvi-tools Location    ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│      X       │  adata.layers['binary']  │
│    batch     │ adata.var['_scvi_batch'] │
│   dna_code   │  adata.obsm['dna_code']  │
└──────────────┴──────────────────────────┘
```

Example 34 (python):
```python
batch State Registry                   
┏━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃  Source Location   ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.var['batch'] │   BM0106   │          0          │
│                    │   BM0828   │          1          │
│                    │   BM1077   │          2          │
│                    │   BM1137   │          3          │
│                    │   BM1214   │          4          │
│                    │   other    │          5          │
└────────────────────┴────────────┴─────────────────────┘
```

Example 35 (unknown):
```unknown
model.train()
```

Example 36 (unknown):
```unknown
Epoch 1/1000:   0%|          | 0/1000 [00:00<?, ?it/s]
Epoch 1000/1000: 100%|██████████| 1000/1000 [3:04:42<00:00, 11.02s/it, v_num=1, train_loss_step=0.316, train_loss_epoch=0.319]
Epoch 1000/1000: 100%|██████████| 1000/1000 [3:04:42<00:00, 11.08s/it, v_num=1, train_loss_step=0.316, train_loss_epoch=0.319]
```

Example 37 (python):
```python
fig, ax = plt.subplots()
model.history_["auroc_train"].plot(ax=ax)
model.history_["auroc_validation"].plot(ax=ax)
```

Example 38 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 39 (python):
```python
LATENT_KEY = "X_scbasset"
adata.obsm[LATENT_KEY] = model.get_latent_representation()
adata.obsm[LATENT_KEY].shape
```

Example 40 (python):
```python
sc.pp.neighbors(adata, use_rep=LATENT_KEY)
sc.tl.umap(adata, min_dist=1.0)
```

Example 41 (python):
```python
sc.pl.umap(adata, color=LABEL_KEY)
```

Example 42 (python):
```python
sc.pl.umap(adata, color=BATCH_KEY)
```

Example 43 (python):
```python
bm = Benchmarker(
    adata,
    batch_key=BATCH_KEY,
    label_key=LABEL_KEY,
    embedding_obsm_keys=[LATENT_KEY],
    n_jobs=-1,
)
bm.benchmark()
```

Example 44 (unknown):
```unknown
INFO     UNK consists of a single batch or is too small. Skip.                                                     
INFO     mono consists of a single batch or is too small. Skip.
```

Example 45 (unknown):
```unknown
df = bm.get_results(min_max_scale=False)
df
```

---

## Data handling in scvi-tools — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/dev/data_tutorial.html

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
- scvi-tools Data Registration#
- Custom DataLoaders#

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

Example 5 (unknown):
```unknown
AnnDataManager
```

Example 6 (unknown):
```unknown
AnnDataLoader()
```

Example 7 (unknown):
```unknown
setup_anndata()
```

Example 8 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 9 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 10 (python):
```python
import numpy as np
import scvi
import torch.nn
from scvi.data import AnnDataManager
from scvi.data.fields import CategoricalObsField, LayerField
from scvi.dataloaders import AnnDataLoader
```

Example 11 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 12 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 13 (unknown):
```unknown
setup_anndata()
```

Example 14 (unknown):
```unknown
AnnDataManager
```

Example 15 (unknown):
```unknown
AnnDataManager
```

Example 16 (python):
```python
adata_manager.registry
```

Example 17 (unknown):
```unknown
scvi_version
```

Example 18 (unknown):
```unknown
setup_anndata()
```

Example 19 (unknown):
```unknown
AnnDataManager
```

Example 20 (unknown):
```unknown
setup_anndata()
```

Example 21 (unknown):
```unknown
field_registries
```

Example 22 (unknown):
```unknown
data_registry
```

Example 23 (unknown):
```unknown
state_registry
```

Example 24 (unknown):
```unknown
register_field()
```

Example 25 (unknown):
```unknown
summary_stats
```

Example 26 (unknown):
```unknown
AnnDataManager
```

Example 27 (unknown):
```unknown
register_fields
```

Example 28 (unknown):
```unknown
AnnDataFields
```

Example 29 (unknown):
```unknown
view_registry()
```

Example 30 (python):
```python
adata = scvi.data.synthetic_iid()

anndata_fields = [
    LayerField(registry_key="x", layer=None, is_count_data=True),
    CategoricalObsField(registry_key="batch", attr_key="batch"),
]
adata_manager = AnnDataManager(fields=anndata_fields)
adata_manager.register_fields(adata)
print(adata_manager.registry.keys())
```

Example 31 (unknown):
```unknown
dict_keys(['scvi_version', 'model_name', 'setup_args', 'field_registries', '_scvi_uuid'])
```

Example 32 (python):
```python
adata_manager.view_registry()
```

Example 33 (unknown):
```unknown
Anndata setup with scvi-tools version 1.2.0.
```

Example 34 (unknown):
```unknown
Summary Statistics     
┏━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃ Summary Stat Key ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│     n_batch      │   2   │
│       n_x        │  100  │
└──────────────────┴───────┘
```

Example 35 (python):
```python
Data Registry               
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃   scvi-tools Location    ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│    batch     │ adata.obs['_scvi_batch'] │
│      x       │         adata.X          │
└──────────────┴──────────────────────────┘
```

Example 36 (python):
```python
batch State Registry                   
┏━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃  Source Location   ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['batch'] │  batch_0   │          0          │
│                    │  batch_1   │          1          │
└────────────────────┴────────────┴─────────────────────┘
```

Example 37 (unknown):
```unknown
data_registry
```

Example 38 (unknown):
```unknown
AnnDataLoader
```

Example 39 (unknown):
```unknown
data_registry
```

Example 40 (unknown):
```unknown
register_fields()
```

Example 41 (unknown):
```unknown
AnnDataField
```

Example 42 (unknown):
```unknown
data_registry
```

Example 43 (python):
```python
adata.obs['_scvi_batch']
```

Example 44 (unknown):
```unknown
AnnDataManager
```

Example 45 (python):
```python
adata_manager.data_registry
```

Example 46 (unknown):
```unknown
data_registry.batch.attr_name
```

Example 47 (python):
```python
data_registry = adata_manager.data_registry
data_registry
```

Example 48 (unknown):
```unknown
batch:
  attr_key: _scvi_batch
  attr_name: obs
x:
  attr_key: null
  attr_name: X
```

Example 49 (python):
```python
print(data_registry["batch"])
print(data_registry.batch.attr_key)
```

Example 50 (unknown):
```unknown
attr_key: _scvi_batch
attr_name: obs

_scvi_batch
```

Example 51 (unknown):
```unknown
original_key
```

Example 52 (unknown):
```unknown
categorical_mapping
```

Example 53 (unknown):
```unknown
AnnDataManager.get_state_registry()
```

Example 54 (python):
```python
batch_state_registry = adata_manager.get_state_registry("batch")
print(batch_state_registry.keys())

print(f"Categorical mapping: {batch_state_registry.categorical_mapping}")
print(f"Original key: {batch_state_registry.original_key}")
```

Example 55 (unknown):
```unknown
['categorical_mapping', 'original_key']
Categorical mapping: ['batch_0' 'batch_1']
Original key: batch
```

Example 56 (unknown):
```unknown
view_registry()
```

Example 57 (unknown):
```unknown
AnnDataManager
```

Example 58 (python):
```python
adata_manager.summary_stats
```

Example 59 (python):
```python
adata_manager.summary_stats
```

Example 60 (unknown):
```unknown
n_batch: 2
n_x: 100
```

Example 61 (unknown):
```unknown
AnnDataManager
```

Example 62 (unknown):
```unknown
AnnDataManager
```

Example 63 (unknown):
```unknown
AnnDataField
```

Example 64 (unknown):
```unknown
BaseAnnDataField
```

Example 65 (unknown):
```unknown
AnnDataField
```

Example 66 (unknown):
```unknown
register_field
```

Example 67 (unknown):
```unknown
validate_field
```

Example 68 (unknown):
```unknown
register_field
```

Example 69 (unknown):
```unknown
transfer_field
```

Example 70 (unknown):
```unknown
register_field
```

Example 71 (unknown):
```unknown
state_registry
```

Example 72 (unknown):
```unknown
get_summary_stats
```

Example 73 (unknown):
```unknown
state_registry
```

Example 74 (unknown):
```unknown
state_registry
```

Example 75 (unknown):
```unknown
AnnDataField
```

Example 76 (python):
```python
print(adata_manager.fields)
```

Example 77 (unknown):
```unknown
[<scvi.data.fields._layer_field.LayerField object at 0x74b0421e72f0>, <scvi.data.fields._dataframe_field.CategoricalObsField object at 0x74adf7f5fd70>]
```

Example 78 (python):
```python
adata2 = scvi.data.synthetic_iid()
batch_field = adata_manager.fields[1]
print("Before register_field:")
print(adata2)
print()

batch_state_registry = batch_field.register_field(adata2)
print("After register_field:")
print(adata2)
print()
print(f"State registry: {batch_state_registry}")
```

Example 79 (unknown):
```unknown
Before register_field:
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels'
    uns: 'protein_names'
    obsm: 'protein_expression', 'accessibility'

After register_field:
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels', '_scvi_batch'
    uns: 'protein_names'
    obsm: 'protein_expression', 'accessibility'

State registry: {'categorical_mapping': array(['batch_0', 'batch_1'], dtype=object), 'original_key': 'batch'}
```

Example 80 (unknown):
```unknown
register_field()
```

Example 81 (python):
```python
adata.obs['batch']
```

Example 82 (python):
```python
adata_manager.transfer_fields()
```

Example 83 (unknown):
```unknown
AnnDataManager
```

Example 84 (unknown):
```unknown
transfer_field()
```

Example 85 (unknown):
```unknown
AnnDataManager
```

Example 86 (unknown):
```unknown
CategoricalObsField.transfer_field()
```

Example 87 (unknown):
```unknown
extend_categories
```

Example 88 (unknown):
```unknown
extend_categories=False
```

Example 89 (unknown):
```unknown
transfer_field()
```

Example 90 (python):
```python
adata3 = scvi.data.synthetic_iid(n_batches=3)
try:
    adata_manager.transfer_fields(adata_target=adata3)
except ValueError as e:
    print(e)  # Errors due to additional batch_2 category absent from adata_manager.adata
```

Example 91 (unknown):
```unknown
Category batch_2 not found in source registry. Cannot transfer setup without `extend_categories = True`.
```

Example 92 (python):
```python
adata3_manager = adata_manager.transfer_fields(adata_target=adata3, extend_categories=True)
adata3_manager.view_registry()  # batch_2 appended to the batch category mapping
```

Example 93 (unknown):
```unknown
Anndata setup with scvi-tools version 1.2.0.
```

Example 94 (unknown):
```unknown
Summary Statistics     
┏━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃ Summary Stat Key ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│     n_batch      │   3   │
│       n_x        │  100  │
└──────────────────┴───────┘
```

Example 95 (python):
```python
Data Registry               
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃   scvi-tools Location    ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│    batch     │ adata.obs['_scvi_batch'] │
│      x       │         adata.X          │
└──────────────┴──────────────────────────┘
```

Example 96 (python):
```python
batch State Registry                   
┏━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃  Source Location   ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['batch'] │  batch_0   │          0          │
│                    │  batch_1   │          1          │
│                    │  batch_2   │          2          │
└────────────────────┴────────────┴─────────────────────┘
```

Example 97 (unknown):
```unknown
AnnDataLoader
```

Example 98 (unknown):
```unknown
AnnDataLoader
```

Example 99 (unknown):
```unknown
AnnDataLoader
```

Example 100 (python):
```python
adata_manager
```

Example 101 (unknown):
```unknown
AnnDataManager
```

Example 102 (unknown):
```unknown
data_and_attributes
```

Example 103 (unknown):
```unknown
data_registry
```

Example 104 (unknown):
```unknown
data_loader_kwargs
```

Example 105 (unknown):
```unknown
torch.utils.data.DataLoader
```

Example 106 (unknown):
```unknown
AnnDataLoader
```

Example 107 (unknown):
```unknown
register_fields()
```

Example 108 (python):
```python
# initialize an AnnDataLoader which will iterate over our anndata
adl = AnnDataLoader(adata_manager, shuffle=False, batch_size=10)

# get the first batch of data
data_batch = next(iter(adl))
```

Example 109 (unknown):
```unknown
data_registry
```

Example 110 (python):
```python
print("data_batch_keys:")
print(data_batch.keys())
```

Example 111 (unknown):
```unknown
data_batch_keys:
dict_keys(['batch', 'x'])
```

Example 112 (python):
```python
adata_manager.data_registry.keys()
```

Example 113 (unknown):
```unknown
['batch', 'x']
```

Example 114 (python):
```python
adata.obs["batch"][:10]
```

Example 115 (unknown):
```unknown
0    batch_0
1    batch_0
2    batch_0
3    batch_0
4    batch_0
5    batch_0
6    batch_0
7    batch_0
8    batch_0
9    batch_0
Name: batch, dtype: category
Categories (2, object): ['batch_0', 'batch_1']
```

Example 116 (unknown):
```unknown
# CategoricalObsField.register_field() automatically encoded the categorical labels as integers
data_batch["batch"]
```

Example 117 (unknown):
```unknown
tensor([[0],
        [0],
        [0],
        [0],
        [0],
        [0],
        [0],
        [0],
        [0],
        [0]])
```

Example 118 (python):
```python
print(data_batch["x"].shape)  # shape is batch_size x n_genes
print(data_batch["batch"].shape)  # shape is batch_size x 1
```

Example 119 (unknown):
```unknown
torch.Size([10, 100])
torch.Size([10, 1])
```

Example 120 (python):
```python
adl = AnnDataLoader(adata_manager, shuffle=False, batch_size=10)
data_batch = next(iter(adl))

# by default data has the dtype np.float32
print(data_batch["x"].dtype)
print(data_batch["batch"].dtype)
```

Example 121 (unknown):
```unknown
torch.float32
torch.int64
```

Example 122 (unknown):
```unknown
data_batch.keys()
```

Example 123 (unknown):
```unknown
dict_keys(['batch', 'x'])
```

Example 124 (unknown):
```unknown
data_and_attributes
```

Example 125 (python):
```python
# the keys of data_and_attributes should correspond to keys in the data registry
data_registry_keys = adata_manager.data_registry.keys()
print("Data Registry keys:", data_registry_keys)
```

Example 126 (unknown):
```unknown
Data Registry keys: ['batch', 'x']
```

Example 127 (python):
```python
data_and_attributes = {}
for key in data_registry_keys:
    if key == "x":
        data_and_attributes[key] = np.int64
    else:
        data_and_attributes[key] = np.float32
print(data_and_attributes)
```

Example 128 (python):
```python
{'batch': <class 'numpy.float32'>, 'x': <class 'numpy.int64'>}
```

Example 129 (python):
```python
adl = AnnDataLoader(
    adata_manager, shuffle=False, batch_size=10, data_and_attributes=data_and_attributes
)
data_batch = next(tensors for tensors in adl)

# by default data has the dtype np.float32
print(data_batch["x"].dtype)
print(data_batch["batch"].dtype)
```

Example 130 (unknown):
```unknown
torch.int64
torch.float32
```

Example 131 (unknown):
```unknown
data_and_attributes
```

Example 132 (unknown):
```unknown
data_and_attributes
```

Example 133 (python):
```python
data_and_attributes = {"x": float}
adl = AnnDataLoader(
    adata_manager, shuffle=False, batch_size=10, data_and_attributes=data_and_attributes
)
data_batch = next(iter(adl))

print(data_batch.keys())
```

Example 134 (unknown):
```unknown
dict_keys(['x'])
```

Example 135 (unknown):
```unknown
AnnDataLoader
```

Example 136 (python):
```python
# Initialize synthetic_iid data and register with an AnnDataManager
n_genes, n_labels = 10, 3
adata = scvi.data.synthetic_iid(n_genes=n_genes, n_labels=n_labels)
anndata_fields = [
    LayerField(registry_key="x", layer=None, is_count_data=True),
    CategoricalObsField(registry_key="labels", attr_key="labels"),
]
adata_manager = AnnDataManager(fields=anndata_fields)
adata_manager.register_fields(adata)

# Regression model
linear_reg_model = torch.nn.Linear(n_genes, 1)

# Define loss and optimize
loss_fn = torch.nn.MSELoss(reduction="sum")
optim = torch.optim.Adam(linear_reg_model.parameters(), lr=0.05)


def train(x, labels):
    labels = labels.float()
    # run the model forward on the data
    label_pred = linear_reg_model(x).squeeze(-1)
    # calculate the mse loss
    loss = loss_fn(label_pred, labels.squeeze())
    # initialize gradients to zero
    optim.zero_grad()
    # backpropagate
    loss.backward()
    # take a gradient step
    optim.step()
    return loss


# Create AnnDataLoader
# drop a minibatch if it has 3 or fewer observations
data_loader = AnnDataLoader(
    adata_manager,
    batch_size=128,
    shuffle=True,
)

for i in range(5):
    for data in data_loader:
        loss = train(data["x"], data["labels"])
    print(f"[iteration {i + 1}] loss: {loss.item()}")
```

Example 137 (unknown):
```unknown
[iteration 1] loss: 338.4956970214844
[iteration 2] loss: 94.9266357421875
[iteration 3] loss: 101.34790802001953
[iteration 4] loss: 73.22296142578125
[iteration 5] loss: 10.789596557617188
```

Example 138 (unknown):
```unknown
AnnDataManager
```

Example 139 (unknown):
```unknown
setup_anndata()
```

Example 140 (unknown):
```unknown
setup_anndata()
```

Example 141 (unknown):
```unknown
setup_anndata()
```

Example 142 (unknown):
```unknown
scvi.model.SCVI.setup_anndata()
```

Example 143 (python):
```python
adata.layers
```

Example 144 (unknown):
```unknown
size_factor_key
```

Example 145 (unknown):
```unknown
categorical_covariate_keys
```

Example 146 (unknown):
```unknown
continuous_covariate_key
```

Example 147 (unknown):
```unknown
['a','b','c','a']
```

Example 148 (unknown):
```unknown
scvi.model.SCVI.setup_anndata()
```

Example 149 (unknown):
```unknown
scvi.obs['_scvi_batch']
```

Example 150 (unknown):
```unknown
scvi.obs['_scvi_labels']
```

Example 151 (unknown):
```unknown
categorical_covariate_keys
```

Example 152 (python):
```python
adata.obsm['_scvi_extra_categorical_covs']
```

Example 153 (unknown):
```unknown
continuous_covariate_keys
```

Example 154 (python):
```python
adata.obsm['_scvi_extra_continuous_covs']
```

Example 155 (unknown):
```unknown
scvi.model.SCVI.setup_anndata()
```

Example 156 (unknown):
```unknown
synthetic_iid()
```

Example 157 (python):
```python
adata = scvi.data.synthetic_iid()
adata.layers["raw_counts"] = adata.X.copy()
adata.obs["my_categorical_covariate"] = ["A"] * 200 + ["B"] * 200
adata.obs["my_continuous_covariate"] = np.random.randint(0, 100, 400)
print(adata)
```

Example 158 (unknown):
```unknown
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels', 'my_categorical_covariate', 'my_continuous_covariate'
    uns: 'protein_names'
    obsm: 'protein_expression', 'accessibility'
    layers: 'raw_counts'
```

Example 159 (python):
```python
scvi.model.SCVI.setup_anndata(
    adata,
    batch_key="batch",
    labels_key="labels",
    layer="raw_counts",
    categorical_covariate_keys=["my_categorical_covariate"],
    continuous_covariate_keys=["my_continuous_covariate"],
)
```

Example 160 (unknown):
```unknown
AnnDataManager
```

Example 161 (unknown):
```unknown
view_anndata_setup()
```

Example 162 (unknown):
```unknown
view_registry()
```

Example 163 (python):
```python
model = scvi.model.SCVI(adata)
model.view_anndata_setup()
```

Example 164 (unknown):
```unknown
Anndata setup with scvi-tools version 1.2.0.
```

Example 165 (unknown):
```unknown
Setup via `SCVI.setup_anndata` with arguments:
```

Example 166 (unknown):
```unknown
{
│   'layer': 'raw_counts',
│   'batch_key': 'batch',
│   'labels_key': 'labels',
│   'size_factor_key': None,
│   'categorical_covariate_keys': ['my_categorical_covariate'],
│   'continuous_covariate_keys': ['my_continuous_covariate']
}
```

Example 167 (unknown):
```unknown
Summary Statistics         
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃     Summary Stat Key     ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│         n_batch          │   2   │
│         n_cells          │  400  │
│ n_extra_categorical_covs │   1   │
│ n_extra_continuous_covs  │   1   │
│         n_labels         │   3   │
│          n_vars          │  100  │
└──────────────────────────┴───────┘
```

Example 168 (python):
```python
Data Registry                             
┏━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃      Registry Key      ┃            scvi-tools Location             ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│           X            │         adata.layers['raw_counts']         │
│         batch          │          adata.obs['_scvi_batch']          │
│ extra_categorical_covs │ adata.obsm['_scvi_extra_categorical_covs'] │
│ extra_continuous_covs  │ adata.obsm['_scvi_extra_continuous_covs']  │
│         labels         │         adata.obs['_scvi_labels']          │
└────────────────────────┴────────────────────────────────────────────┘
```

Example 169 (python):
```python
batch State Registry                   
┏━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃  Source Location   ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['batch'] │  batch_0   │          0          │
│                    │  batch_1   │          1          │
└────────────────────┴────────────┴─────────────────────┘
```

Example 170 (python):
```python
labels State Registry                   
┏━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃   Source Location   ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['labels'] │  label_0   │          0          │
│                     │  label_1   │          1          │
│                     │  label_2   │          2          │
└─────────────────────┴────────────┴─────────────────────┘
```

Example 171 (python):
```python
extra_categorical_covs State Registry                    
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃            Source Location            ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['my_categorical_covariate'] │     A      │          0          │
│                                       │     B      │          1          │
│                                       │            │                     │
└───────────────────────────────────────┴────────────┴─────────────────────┘
```

Example 172 (python):
```python
extra_continuous_covs State Registry  
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃           Source Location            ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['my_continuous_covariate'] │
└──────────────────────────────────────┘
```

Example 173 (unknown):
```unknown
AnnDataField
```

Example 174 (unknown):
```unknown
AnnDataManager
```

Example 175 (unknown):
```unknown
setup_anndata()
```

Example 176 (unknown):
```unknown
setup_anndata()
```

Example 177 (python):
```python
@classmethod
def setup_anndata(
    cls,
    adata: AnnData,
    layer: Optional[str] = None,
    batch_key: Optional[str] = None,
    **kwargs,  # Used when loading a model with a new AnnData object.
):
    setup_method_args = cls._get_setup_method_args(
        **locals()
    )  # Used for saving/loading purposes.
    anndata_fields = [
        LayerField(REGISTRY_KEYS.X_KEY, layer, is_count_data=True),
        CategoricalObsField(REGISTRY_KEYS.BATCH_KEY, batch_key),
    ]
    adata_manager = AnnDataManager(
        fields=anndata_fields, setup_method_args=setup_method_args
    )
    adata_manager.register_fields(adata, **kwargs)
    cls.register_manager(
        adata_manager
    )  # Stores the AnnDataManager in a class-specific manager store.
```

Example 178 (unknown):
```unknown
setup_anndata()
```

Example 179 (unknown):
```unknown
AnnDataField
```

Example 180 (unknown):
```unknown
unlabeled_category
```

Example 181 (unknown):
```unknown
train_dataloader
```

Example 182 (unknown):
```unknown
val_dataloader
```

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
Last run with scvi-tools version: 1.3.2
```

Example 4 (unknown):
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

Example 5 (unknown):
```unknown
['/tmp/tmprzdyr5_y/Nunez_PBMCs_batch1.fcs',
 '/tmp/tmprzdyr5_y/Nunez_PBMCs_batch2.fcs']
```

Example 6 (unknown):
```unknown
remove_markers=['Time', 'LD', '-']
```

Example 7 (python):
```python
adata.layers['raw']
```

Example 8 (python):
```python
adata_batch1 = cytovi.read_fcs(downloaded_files[0], remove_markers=["Time", "LD", "-"])
adata_batch2 = cytovi.read_fcs(downloaded_files[1], remove_markers=["Time", "LD", "-"])

adata_batch1
```

Example 9 (unknown):
```unknown
AnnData object with n_obs × n_vars = 100000 × 41
    obs: 'filename', 'sample_id'
    layers: 'raw'
```

Example 10 (unknown):
```unknown
global_scaling_factor
```

Example 11 (unknown):
```unknown
scaling_dict
```

Example 12 (unknown):
```unknown
cytovi.transform_arcsinh()
```

Example 13 (unknown):
```unknown
cytovi.transform_arcsinh()
```

Example 14 (python):
```python
adata.layers['raw']
```

Example 15 (python):
```python
adata.layers['transformed']
```

Example 16 (unknown):
```unknown
cytovi.scale
```

Example 17 (python):
```python
adata.layers['scaled']
```

Example 18 (python):
```python
cytovi.transform_arcsinh(adata_batch1, global_scaling_factor=2000)
cytovi.scale(adata_batch1)

cytovi.transform_arcsinh(adata_batch2, global_scaling_factor=2000)
cytovi.scale(adata_batch2)
```

Example 19 (unknown):
```unknown
cytovi.merge_batches()
```

Example 20 (python):
```python
adata = cytovi.merge_batches([adata_batch1, adata_batch2])
adata
```

Example 21 (unknown):
```unknown
AnnData object with n_obs × n_vars = 200000 × 41
    obs: 'filename', 'sample_id', 'batch'
    layers: 'raw', 'transformed', 'scaled'
```

Example 22 (python):
```python
adata = cytovi.subsample(adata, n_obs=20000, groupby="batch")
adata
```

Example 23 (unknown):
```unknown
AnnData object with n_obs × n_vars = 20000 × 41
    obs: 'filename', 'sample_id', 'batch'
    layers: 'raw', 'transformed', 'scaled'
```

Example 24 (python):
```python
cytovi.plot_histogram(adata, marker="all", groupby="batch", layer_key="scaled")
cytovi.plot_biaxial(adata, marker_x="CD3", marker_y="CD4", color="batch", layer_key="scaled")
```

Example 25 (python):
```python
adata.X = adata.layers["scaled"]
sc.pp.neighbors(adata, use_rep="X", transformer="pynndescent")
sc.tl.umap(adata)
sc.pl.umap(adata, color="batch")
```

Example 26 (python):
```python
cytovi.CYTOVI.setup_anndata(adata, layer="scaled", batch_key="batch")
model = cytovi.CYTOVI(adata)
model.train(n_epochs_kl_warmup=50)
```

Example 27 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 30 records. Best score: -66.610. Signaling Trainer to stop.
```

Example 28 (unknown):
```unknown
CytoVI Model with the following params: 
n_hidden: 128, n_latent: 20, n_layers: 1, dropout_rate: 0.1, 
protein_likelihood: normal, latent_distribution: normal, 
MoG prior: True, n_labels 1, n_proteins: 41, 
Impute missing markers: False
Training status: Trained
```

Example 29 (python):
```python
plt.plot(model.history["elbo_train"], label="Train")
plt.plot(model.history["elbo_validation"], label="Validation")
plt.xlabel("Epochs")
plt.ylabel("ELBO")
plt.legend()
plt.title("Training vs Validation ELBO")
plt.show()
```

Example 30 (unknown):
```unknown
get_latent_representation
```

Example 31 (python):
```python
adata.obsm["X_CytoVI"] = model.get_latent_representation()
sc.pp.neighbors(adata, use_rep="X_CytoVI", transformer="pynndescent")
sc.tl.umap(adata)
sc.pl.umap(adata, color="batch")
```

Example 32 (python):
```python
adata.layers["imputed"] = model.get_normalized_expression()
```

Example 33 (python):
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

Example 34 (unknown):
```unknown
Text(0.5, 0.98, 'Corrected expression')
```

Example 35 (python):
```python
sc.pl.umap(adata, color=adata.var_names, layer="imputed", ncols=5, cmap="mako")
```

Example 36 (python):
```python
sc.tl.leiden
```

Example 37 (python):
```python
sc.tl.leiden(adata, resolution=0.4, key_added="leiden_CytoVI", flavor="igraph")
sc.pl.umap(adata, color="leiden_CytoVI")
```

Example 38 (python):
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

Example 39 (python):
```python
WARNING: dendrogram data not found (using key=dendrogram_leiden_CytoVI). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.
```

Example 40 (python):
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

Example 41 (python):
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

Example 42 (python):
```python
WARNING: dendrogram data not found (using key=dendrogram_cell_type). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.
```

Example 43 (python):
```python
cluster_counts = adata.obs["cell_type"].value_counts(normalize=True) * 100
cluster_counts = cluster_counts.sort_values(ascending=True)
cluster_counts
```

Example 44 (unknown):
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

Example 45 (python):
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

Example 46 (unknown):
```unknown
cytovi.write_fcs()
```

Example 47 (python):
```python
adata.write(f"{data_dir}/Nunez_et_al_PBMCs_annotated.h5ad")
```

---

## Maintenance guide — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/developer/maintenance.html

**Contents:**
- Maintenance guide
- Contents
- Maintenance guide#
- Updating tutorials#
- Releases#
  - Release branches#
  - Backporting#
    - Automatic backporting with MeeseeksDev#
    - Manual backporting#
  - Making a release#
    - (Optional) creating a release branch#
    - Bumping the version#
    - (Optional) Re-run the tutorials#
    - Publish a release off the tutorials repository#
    - Updating the tutorials#
    - Run the release workflow#
    - (Optional) Manual release#
    - Updating the conda-forge feedstock#
    - Update Docker images#
- Continuous integration#
- Documentation#
- Conventional commits#

This guide includes various sections that are applicable to maintainers of the project.

The tutorials repository is included as a git submodule in the main repository under docs/tutorials/notebooks. This allows us to lower the size of the main repository as the notebooks can be quite large. This also means that changes committed to the tutorials repository are not immediately reflected in the main repository. In order to update the tutorials in the main repository (and subsequently the documentation), run the update tutorials workflow, which will create a PR updating the head reference of the submodule to the latest commit in the tutorials repository.

We follow Semantic Versioning for naming releases. In short, this means that each release is tagged with a version number in the format MAJOR.MINOR.PATCH.

We create release branches for each increment in the major or minor version, formatted as MAJOR.MINOR.x, e.g., 1.0.x. This means that all patch releases (e.g. 1.0.1, 1.0.2, etc.) will be made from the 1.0.x branch.

This allows us to merge new features and/or breaking changes into the main branch without affecting the release branches. We can then backport bug fixes and other changes to the release branches as needed.

The development branch is the main branch, and we create release branches off it. Since pull requests only come into the main branch, backporting is used to bring new changes into release branches.

See the diagram below for an example of how this works:

MeeseeksDev is a GitHub bot that handles automatic backporting. It is configured to backport a pull request if one of the following conditions is met:

The pull request contains a label with the title and body set to on-merge: backport to MAJOR.MINOR.x, where MAJOR.MINOR.x is an existing release branch. The PR must be labeled before it is merged in order to trigger the backport.

The pull request contains a comment with the following text:

where MAJOR.MINOR.x is an existing release branch. This comment must be added after the PR is merged.

Once the bot is triggered, it will create a new pull request into the specified release branch with the changes from the original pull request. This will be done from a fork of the repository, so it must be approved and merged by a maintainer.

Note that this process can be repeated for multiple release branches, if, for example, a patch change is needed for multiple versions.

It is possible that an automatic backport fails due to merge conflicts or other issues. In this case, the bot will attach a Still Needs Manual Backport label and will include a comment in the original pull request with instructions on how to manually backport the changes. You can see an example of this in #2584.

Follow the instructions and remove the Still Needs Manual Backport label once the backport is complete!

For convenience, we have a release checklist that outlines the steps to take when making a new release. It is recommended to create an issue from this template to track the progress of the release (see #2327 for an example). This section provides an overview of the steps involved.

As mentioned above, if the release increments the major or minor version, a new release branch should be created from main. This branch should be named according to the new version, with the literal x in place of the patch version, e.g., 1.0.x. Our GitHub rulesets will automatically protect this branch from direct pushes and will require pull requests for changes.

The next step is to bump the version in the pyproject.toml file. This should be done via a PR into main and then an appropriate backport into the release branch.

It is recommended to re-run all the tutorials for major and minor releases, and affected tutorials for patch releases. This ensures that the tutorials are up-to-date with the latest changes.

First, trigger a Docker image build targeting the release branch. This will build and upload an image to the registry with the new changes.

Then, run the tutorials using the new image. This will create individual PRs for each tutorial that has changed, which must be reviewed and merged. For convenience, there is a tutorial checklist for tracking the progress of the tutorials (see #210 for an example).

It is possible that there are new bugs or issues in the tutorials revealed when running these automated updates. Any new bugs should be addressed, and the tutorials re-run until they pass successfully.

Once all relevant tutorials have been updated and merged, create a new release on the tutorials repository targeting main. This release should be named according to the new version, e.g., 1.0.0.

Then, update the tutorials submodule in the main repository using the update tutorials workflow.

Once the version is bumped in pyproject.toml and the tutorials have been updated, it is time to run the release workflow. To run the workflow, you will need to provide two arguments: the semantic versioning tag (e.g. 1.1.5) and the release branch name (e.g., 1.0.x). The workflow will fail if the version tag does not match the one in pyproject.toml.

The workflow will build the package, tag the version with Git, publish the release on GitHub with a default body, and upload the package to PyPI.

At this point, check that the version updates correctly on PyPI. If necessary, follow the instructions in the next section. Additionally, check that Read the Docs builds correctly and tags with the stable version.

Once a particular version tag is published to PyPI, it cannot be republished, even if the release is yanked or deleted. This is a constraint of PyPI, so it is important to ensure that the version is correct before publishing.

If a mistake is made, the version should be incremented and a new release created and published. Yanking should only be used in exceptional circumstances, but note that this will not remove the version from the PyPI index.

If the release workflow fails for any reason, it is possible to manually build and upload the package to PyPI. This can be done by running the following commands:

Our package is also available on the conda-forge channel. The feedstock repository contains the recipe for building the package.

Typically a PR into the [feedstock] will be automatically created a couple of days after the PyPI release (see #32 for an example) and will be automatically merged.

If there are any issues with the recipe (e.g. due to dependency changes), it may need to be updated manually. This can be done by following the instructions in the PR (see #38 for an example).

Finally, build new Docker images with the correct branch tag using the Docker image build.

We use a combination of GitHub-hosted and self-hosted runners for our continuous integration (CI) workflows. The GitHub-hosted runners are used for most of our workflows, while the self-hosted runners are used for workflows that require a GPU.

Each .yaml file under .github/workflows/ corresponds to a specific workflow, where the tags under on: specify the events that trigger the workflow. Additionally, our branch rulesets (Settings > Rules > Rulesets) specify which workflows are required to pass before merging into a branch.

build: Runs on pushes and pull requests into main and release branches. This workflow attempts to build the package.

release: Triggered by a new release on GitHub, this workflow builds the package and uploads it to PyPI

test: Runs the test suite on Ubuntu using a GitHub-hosted runner. This workflow is triggered on pushes and pull requests into main and release branches, as well as based on a cron schedule and manual triggers.

test (cuda): Same as the test workflow, but runs on a self-hosted runner with a GPU. This workflow is only triggered on pull requests with the cuda tests or all tests labels, which can only be added by maintainers.

test (private): Runs on a GitHub-hosted runner for tests that require authentication (e.g., downloading and uploading to AWS S3). This workflow is triggered on pull requests with the private tests or all tests labels, which can only be added by maintainers.

test (resolution): Optionally triggered on pull requests with the resolution tests or all tests labels, this workflow runs for various package resolution settings (e.g., pre-releases, lowest suppported dependencies). Useful for catching dependency issues early if packages have pre-releases.

test (macos): Runs the test suite on a GitHub-hosted macOS runner. Useful for catching macOS-specific issues.

test (windows): Runs the test suite on a GitHub-hosted Windows runner. Useful for catching Windows-specific issues.

Documentation is built and hosted on Read the Docs (RTD), and the configuration can be found in .readthedocs.yaml. While the documentation will be automatically built for pull requests into main and release branches, it can be useful to build the documentation locally since RTD only allows one build at a time.

Make sure to install the documentation dependencies first:

Run the following command to build the documentation locally from the root of the repository:

The documentation can be viewed by opening docs/_build/index.html in a web browser.

Starting with version 1.2, we use conventional commits for commits into the main branch. We support the following types (loosely based on the Angular convention):

build: Changes that primarily affect depdenencies

ci: Changes to our CI configuration files and scripts, typically in the .github/ directory

docs: Documentation changes, typically in the docs/ directory

misc: Changes that don’t fit into any other category

perf: A code change that improves performance

refactor: A code change that neither fixes a bug nor adds a feature

release: Changes necessary for a release

style: Changes that do not affect the meaning of the code (e.g. whitespace, formatting changes in pre-commit configurations)

test: Changes that primarily add or modify tests

We support the following scopes, based on our top-level package structure:

autotune: Changes primarly affecting scvi.autotune

criticism: Changes primarily affecting scvi.criticism

data: Changes primarily affecting scvi.data

dataloaders: Changes primarily affecting scvi.dataloaders

distributions: Changes primarily affecting scvi.distributions

external: Changes primarily affecting scvi.external

hub: Changes primarily affecting scvi.hub

model: Changes primarily affecting scvi.model

module: Changes primarily affecting scvi.module

nn: Changes primarily affecting scvi.nn

train: Changes primarily affecting scvi.train

utils: Changes primarily affecting scvi.utils

We use the BREAKING CHANGE footer to indicate that a commit introduces a breaking change.

Frequently asked questions

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
docs/tutorials/notebooks
```

Example 2 (unknown):
```unknown
MAJOR.MINOR.PATCH
```

Example 3 (unknown):
```unknown
MAJOR.MINOR.x
```

Example 4 (python):
```python
feature foo <- head of branch main, main development branch
|
bug fix
|
feature bar <- head of branch 0.14.x, release branch for the 0.14.x release series
\
  my hotfix <- backported from main
  |
  my other hotfix <- backported from main, tagged as v0.14.1 (release)
|
feature baz
|
my hotfix
|
another bug fix
|
my other hotfix
```

Example 5 (unknown):
```unknown
on-merge: backport to MAJOR.MINOR.x
```

Example 6 (unknown):
```unknown
MAJOR.MINOR.x
```

Example 7 (unknown):
```unknown
@meeseeksdev backport to MAJOR.MINOR.x
```

Example 8 (unknown):
```unknown
MAJOR.MINOR.x
```

Example 9 (unknown):
```unknown
Still Needs Manual Backport
```

Example 10 (unknown):
```unknown
Still Needs Manual Backport
```

Example 11 (unknown):
```unknown
pyproject.toml
```

Example 12 (unknown):
```unknown
pyproject.toml
```

Example 13 (unknown):
```unknown
pyproject.toml
```

Example 14 (unknown):
```unknown
hatch build
hatch publish
```

Example 15 (unknown):
```unknown
.github/workflows/
```

Example 16 (unknown):
```unknown
Settings > Rules > Rulesets
```

Example 17 (unknown):
```unknown
test (cuda)
```

Example 18 (unknown):
```unknown
test (private)
```

Example 19 (unknown):
```unknown
private tests
```

Example 20 (unknown):
```unknown
test (resolution)
```

Example 21 (unknown):
```unknown
resolution tests
```

Example 22 (unknown):
```unknown
test (macos)
```

Example 23 (unknown):
```unknown
test (windows)
```

Example 24 (unknown):
```unknown
.readthedocs.yaml
```

Example 25 (unknown):
```unknown
pip install -e ".[docsbuild]"
```

Example 26 (unknown):
```unknown
python -m sphinx -b html docs docs/_build
```

Example 27 (unknown):
```unknown
docs/_build/index.html
```

Example 28 (unknown):
```unknown
scvi.autotune
```

Example 29 (unknown):
```unknown
scvi.criticism
```

Example 30 (unknown):
```unknown
dataloaders
```

Example 31 (unknown):
```unknown
scvi.dataloaders
```

Example 32 (unknown):
```unknown
distributions
```

Example 33 (unknown):
```unknown
scvi.distributions
```

Example 34 (unknown):
```unknown
scvi.external
```

Example 35 (unknown):
```unknown
scvi.module
```

Example 36 (unknown):
```unknown
BREAKING CHANGE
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
Last run with scvi-tools version: 1.3.2
```

Example 4 (python):
```python
temp_dir_obj = tempfile.TemporaryDirectory()

adata_p1_path = os.path.join(temp_dir_obj.name, "Roider_et_al_BNHL_panel1.h5ad")
adata_p1 = sc.read(adata_p1_path, backup_url="https://figshare.com/ndownloader/files/56891468")

adata_p2_path = os.path.join(temp_dir_obj.name, "Roider_et_al_BNHL_panel2.h5ad")
adata_p2 = sc.read(adata_p2_path, backup_url="https://figshare.com/ndownloader/files/56891471")
```

Example 5 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4983 × 14
    obs: 'sample_id', 'PatientID', 'batch', 'panel', 'Entity', 'cell_type'
    layers: '_nan_mask', 'raw', 'scaled', 'transformed'
```

Example 6 (unknown):
```unknown
cytovi.merge_batches()
```

Example 7 (python):
```python
adata = cytovi.merge_batches([adata_p1, adata_p2], batch_key="panel_batch")
adata
```

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 9966 × 18
    obs: 'sample_id', 'PatientID', 'batch', 'panel', 'Entity', 'cell_type', 'panel_batch'
    var: '_batch_0', '_batch_1'
    layers: '_nan_mask', 'raw', 'scaled', 'transformed'
```

Example 9 (python):
```python
cytovi.plot_histogram(adata, layer_key="scaled", groupby="panel")
```

Example 10 (python):
```python
cytovi.plot_biaxial(adata, marker_x="CD69", marker_y="CD4", layer_key="scaled", color="batch")
```

Example 11 (unknown):
```unknown
cytovi.merge_batches
```

Example 12 (python):
```python
cytovi.CYTOVI.setup_anndata(adata, layer="scaled", batch_key="batch", sample_key="PatientID")
model = cytovi.CYTOVI(adata)
model.train(n_epochs_kl_warmup=50)
```

Example 13 (unknown):
```unknown
Monitored metric elbo_validation did not improve in the last 30 records. Best score: -14.932. Signaling Trainer to stop.
```

Example 14 (unknown):
```unknown
CytoVI Model with the following params: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, 
protein_likelihood: normal, latent_distribution: normal, 
MoG prior: True, n_labels 1, n_proteins: 18, 
Impute missing markers: True, 
Backbone markers: CD3, CD4, CD45RA, CD69, CD8, FSC-A, FoxP3, Ki67, PD1, SSC-A
Training status: Trained
```

Example 15 (python):
```python
plt.plot(model.history["elbo_train"], label="Train")
plt.plot(model.history["elbo_validation"], label="Validation")
plt.xlabel("Epochs")
plt.ylabel("ELBO")
plt.legend()
plt.title("Training vs Validation ELBO")
plt.show()
```

Example 16 (python):
```python
adata.obsm["X_CytoVI"] = model.get_latent_representation()
sc.pp.neighbors(adata, use_rep="X_CytoVI", transformer="pynndescent")
sc.tl.umap(adata, min_dist=0.4)
sc.pl.umap(adata, color=["batch", "panel", "Entity"])
```

Example 17 (python):
```python
imp_expr = model.get_normalized_expression(n_samples=10, return_mean=False)
adata.layers["imputed"] = imp_expr.mean(axis=0).copy()
```

Example 18 (python):
```python
cytovi.plot_histogram(adata, layer_key="imputed", groupby="panel")
```

Example 19 (python):
```python
cytovi.plot_biaxial(adata, marker_x="CD25", marker_y="CD244", layer_key="imputed", color="panel")
```

Example 20 (python):
```python
adata.layers["imputed_cv"] = 100 * imp_expr.std(axis=0).copy() / imp_expr.mean(axis=0).copy()

adata.var["var_imp_uncertainty"] = adata.layers["imputed_cv"].mean(axis=0).copy()
adata.obs["obs_imp_uncertainty"] = adata.layers["imputed_cv"].mean(axis=1).copy()
```

Example 21 (python):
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

Example 22 (python):
```python
sc.pl.umap(adata, color=["obs_imp_uncertainty", "batch"])
```

Example 23 (python):
```python
sc.pl.umap(adata, color="Ki67", layer="imputed", title="Imputed Ki67 Expression")
sc.pl.umap(adata, color="Ki67", layer="imputed_cv", title="Uncertainty of Ki67 Imputation")
```

Example 24 (python):
```python
for panel in adata.obs["panel"].drop_duplicates():
    adata_panel = adata[adata.obs["panel"] == panel].copy()
    sc.pl.umap(adata_panel, color="cell_type", title=panel)
```

Example 25 (python):
```python
adata_ref = adata[adata.obs["panel"] == "panel1"].copy()
adata.obs["cell_type_predicted"] = model.impute_categories_from_reference(
    adata_reference=adata_ref, cat_key="cell_type"
)
```

Example 26 (python):
```python
sc.pl.umap(adata, color="cell_type_predicted")
```

Example 27 (python):
```python
adata.obs.groupby(["panel", "cell_type_predicted"]).size().unstack().plot(kind="bar", stacked=True)
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.show()
```

Example 28 (python):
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

Example 29 (python):
```python
WARNING: dendrogram data not found (using key=dendrogram_cell_type_predicted). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.
```

Example 30 (unknown):
```unknown
de_res = model.differential_expression(groupby="cell_type_predicted", delta=0.1)
```

Example 31 (unknown):
```unknown
model.differential_abundance
```

Example 32 (unknown):
```unknown
da_res = model.differential_abundance(groupby="Entity")
```

Example 33 (python):
```python
adata.obs = pd.concat(
    [adata.obs, pd.DataFrame(da_res.values, columns=da_res.columns, index=adata.obs.index)], axis=1
)
sc.pl.umap(adata, color=da_res.columns, cmap="icefire", ncols=3, vmin=-3, vmax=3)
```

Example 34 (python):
```python
da_latent = np.hstack((da_res, adata.obsm["X_CytoVI"]))

kmeans = KMeans(n_clusters=13, random_state=0).fit(da_latent)
adata.obs["da_cluster"] = kmeans.labels_.astype("str")
```

Example 35 (python):
```python
sc.pl.umap(adata, color="da_cluster", title="Differential Abundance Clusters")
```

Example 36 (python):
```python
freq_table = adata.obs.groupby(["PatientID", "da_cluster"]).size().unstack(fill_value=0)
freq_table_normalized = freq_table.div(freq_table.sum(axis=1), axis=0) * 100
res = pd.merge(
    freq_table_normalized.reset_index("PatientID"),
    adata.obs[["PatientID", "Entity"]].drop_duplicates(),
    on="PatientID",
)
```

Example 37 (python):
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

Example 38 (python):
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

## Train a scVI model using Census data — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/custom_dl/tiledb.html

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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
census = cellxgene_census.open_soma(census_version="2023-12-15")
```

Example 6 (unknown):
```unknown
experiment_name = "mus_musculus"
```

Example 7 (unknown):
```unknown
obs_val_filt = (
    "is_primary_data == True and "
    'cell_type in ["B cell", "T cell", "macrophage", "fibroblast", "endothelial", '
    '"myeloid", "lymphocyte", "natural killer cell", "CD4-positive, alpha-beta T cell", '
    '"CD8-positive, alpha-beta T cell"] and '
    'donor_id not in ["pooled"] and '
    'dataset_id in ["58b01044-c5e5-4b0f-8a2d-6ebf951e01ff", '
    '"48b37086-25f7-4ecd-be66-f5bb378e3aea"] and '
    'tissue_general not in ["vasculature", "skeletal system", "skin of body"] and '
    "nnz >= 300"
)
```

Example 8 (unknown):
```unknown
batch_keys = [
    "dataset_id",
    "donor_id",
    "assay",
    "tissue_general",
]
```

Example 9 (unknown):
```unknown
highly_variable_genes
```

Example 10 (unknown):
```unknown
cellxgene_census
```

Example 11 (unknown):
```unknown
top_n_hvg = 5000
hvgs_df = highly_variable_genes(
    census["census_data"][experiment_name].axis_query(
        measurement_name="RNA", obs_query=soma.AxisQuery(value_filter=obs_val_filt)
    ),
    n_top_genes=top_n_hvg,
    batch_key=batch_keys,
)
hv = hvgs_df.highly_variable
hv_idx = hv[hv].index
```

Example 12 (unknown):
```unknown
hvg_query = census["census_data"][experiment_name].axis_query(
    measurement_name="RNA",
    obs_query=soma.AxisQuery(value_filter=obs_val_filt),
    var_query=soma.AxisQuery(coords=(list(hv_idx),)),
)
```

Example 13 (unknown):
```unknown
TileDBDataModule
```

Example 14 (unknown):
```unknown
LightningDataModule
```

Example 15 (unknown):
```unknown
ExperimentAxisQuery
```

Example 16 (python):
```python
datamodule = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_size=1024,
    shuffle=True,
    seed=42,
    batch_column_names=batch_keys,
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
    accelerator="gpu",
    device=1,
    return_sparse_X=False,
)
print(datamodule.n_obs, datamodule.n_vars, datamodule.n_batch)
```

Example 17 (unknown):
```unknown
99861 5000 148
```

Example 18 (unknown):
```unknown
TileDBDataModule
```

Example 19 (unknown):
```unknown
tiledbsoma_ml.ExperimentDataset
```

Example 20 (unknown):
```unknown
dataloader_kwargs
```

Example 21 (python):
```python
n_layers = 1
n_latent = 10
datamodule.setup()
model = scvi.model.SCVI(
    adata=None,
    registry=datamodule.registry,
    n_layers=n_layers,
    n_latent=n_latent,
)
```

Example 22 (python):
```python
import gc

gc.collect()
```

Example 23 (python):
```python
import time

start = time.time()
model.train(
    datamodule=datamodule,
    max_epochs=40,
    batch_size=1024,
    plan_kwargs={"lr": 2e-2},
    early_stopping=False,
)
end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
```

Example 24 (unknown):
```unknown
Elapsed time: 11299.79 seconds
```

Example 25 (unknown):
```unknown
model.history.keys()
```

Example 26 (unknown):
```unknown
dict_keys(['kl_weight', 'train_loss_step', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train'])
```

Example 27 (unknown):
```unknown
model.history["elbo_train"].tail()
```

Example 28 (unknown):
```unknown
model.save("census_model", save_anndata=False, overwrite=True, datamodule=datamodule)
```

Example 29 (python):
```python
# scvi.model.SCVI.load("census_model", adata=False)
```

Example 30 (unknown):
```unknown
get_latent_representation
```

Example 31 (unknown):
```unknown
SCVIDataModule
```

Example 32 (unknown):
```unknown
inference_datamodule = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_labels=datamodule.batch_labels,
    batch_size=1024,
    shuffle=False,
    batch_column_names=batch_keys,
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
)
inference_datamodule.setup()
```

Example 33 (unknown):
```unknown
get_latent_representation
```

Example 34 (unknown):
```unknown
inference_datamodule
```

Example 35 (python):
```python
latent = model.get_latent_representation(dataloader=inference_datamodule.inference_dataloader())
latent.shape
```

Example 36 (unknown):
```unknown
(99861, 10)
```

Example 37 (unknown):
```unknown
get_anndata
```

Example 38 (python):
```python
adata = cellxgene_census.get_anndata(
    census,
    organism=experiment_name,
    obs_value_filter=obs_val_filt,
)
```

Example 39 (python):
```python
# verify cell order:
assert np.array_equal(
    np.array(adata.obs["soma_joinid"]), inference_datamodule.train_dataset.query_ids.obs_joinids
)

adata.obsm["scvi"] = latent
```

Example 40 (python):
```python
sc.pp.neighbors(adata, use_rep="scvi", key_added="scvi")
sc.tl.umap(adata, neighbors_key="scvi")
```

Example 41 (python):
```python
sc.pl.umap(
    adata,
    color=["dataset_id", "donor_id"],
    title=["SCVI_" + x for x in ["dataset_id", "donor_id"]],
)
```

Example 42 (python):
```python
sc.pl.umap(
    adata,
    color=["assay", "tissue_general"],
    title=["SCVI_" + x for x in ["assay", "tissue_general"]],
)
```

Example 43 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCVI")
```

Example 44 (python):
```python
adata.obs["batch"] = adata.obs[batch_keys].agg("//".join, axis=1).astype("category")
```

Example 45 (python):
```python
adata.obs["batch"].nunique()
```

Example 46 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 47 (python):
```python
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=top_n_hvg,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="dataset_id",
)
```

Example 48 (unknown):
```unknown
AnnData object with n_obs × n_vars = 99861 × 5000
    obs: 'soma_joinid', 'dataset_id', 'assay', 'assay_ontology_term_id', 'cell_type', 'cell_type_ontology_term_id', 'development_stage', 'development_stage_ontology_term_id', 'disease', 'disease_ontology_term_id', 'donor_id', 'is_primary_data', 'self_reported_ethnicity', 'self_reported_ethnicity_ontology_term_id', 'sex', 'sex_ontology_term_id', 'suspension_type', 'tissue', 'tissue_ontology_term_id', 'tissue_general', 'tissue_general_ontology_term_id', 'raw_sum', 'nnz', 'raw_mean_nnz', 'raw_variance_nnz', 'n_measured_vars', 'batch'
    var: 'soma_joinid', 'feature_id', 'feature_name', 'feature_length', 'nnz', 'n_measured_obs', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'scvi', 'umap', 'dataset_id_colors', 'donor_id_colors', 'assay_colors', 'tissue_general_colors', 'cell_type_colors', 'log1p', 'hvg'
    obsm: 'scvi', 'X_umap'
    layers: 'counts'
    obsp: 'scvi_distances', 'scvi_connectivities'
```

Example 49 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", categorical_covariate_keys=batch_keys)
```

Example 50 (python):
```python
# model_census3 = scvi.model.SCVI.load("census_model", adata=adata)
model_census3 = scvi.model.SCVI(adata)
```

Example 51 (python):
```python
start2 = time.time()
model_census3.train(
    max_epochs=100,
)
end2 = time.time()
print(f"Elapsed time: {end2 - start2:.2f} seconds")
```

Example 52 (unknown):
```unknown
Elapsed time: 315.05 seconds
```

Example 53 (unknown):
```unknown
model_census3.history["elbo_train"].tail()
```

Example 54 (python):
```python
adata.obsm["scvi_non_dataloder"] = model_census3.get_latent_representation()
```

Example 55 (python):
```python
sc.pp.neighbors(adata, use_rep="scvi_non_dataloder", key_added="scvi_non_dataloder")
sc.tl.umap(adata, neighbors_key="scvi_non_dataloder")
```

Example 56 (python):
```python
sc.pl.umap(
    adata,
    color=["dataset_id", "donor_id"],
    title=["SCVI_adata_" + x for x in ["dataset_id", "donor_id"]],
)
```

Example 57 (python):
```python
sc.pl.umap(
    adata,
    color=["assay", "tissue_general"],
    title=["SCVI_adata_" + x for x in ["assay", "tissue_general"]],
)
```

Example 58 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCVI_adata")
```

Example 59 (python):
```python
import gc

gc.collect()
```

Example 60 (python):
```python
label_keys = ["cell_type"]
datamodule_scanvi = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_size=8192,
    shuffle=True,
    seed=42,
    batch_column_names=batch_keys,
    label_keys=label_keys,
    unlabeled_category="label_0",
    model_name="SCANVI",
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
)
print(
    datamodule_scanvi.n_obs,
    datamodule_scanvi.n_vars,
    datamodule_scanvi.n_batch,
    datamodule_scanvi.n_labels,
)
```

Example 61 (unknown):
```unknown
99861 5000 148 9
```

Example 62 (unknown):
```unknown
datamodule_scanvi.label_keys
```

Example 63 (unknown):
```unknown
['cell_type']
```

Example 64 (python):
```python
# We can now create the scanVI model object and train it:
datamodule_scanvi.setup()
model_scanvi = scvi.model.SCANVI(
    adata=None,
    registry=datamodule_scanvi.registry,
    n_layers=n_layers,
    n_latent=n_latent,
    gene_likelihood="nb",
    encode_covariates=False,
    datamodule=datamodule_scanvi,
)
```

Example 65 (python):
```python
start3 = time.time()
model_scanvi.train(
    datamodule=datamodule_scanvi,
    max_epochs=100,
    batch_size=1024,
    plan_kwargs={"lr": 1e-3},
    early_stopping=False,
    n_samples_per_label=100,
)
end3 = time.time()
print(f"Elapsed time: {end3 - start3:.2f} seconds")
```

Example 66 (unknown):
```unknown
INFO     Training for 100 epochs.
Elapsed time: 26865.80 seconds
```

Example 67 (unknown):
```unknown
model_scanvi.history.keys()
```

Example 68 (unknown):
```unknown
dict_keys(['train_loss_step', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train', 'train_classification_loss', 'train_accuracy', 'train_f1_score', 'train_calibration_error'])
```

Example 69 (unknown):
```unknown
model_scanvi.history["train_accuracy"].tail()
```

Example 70 (unknown):
```unknown
model_scanvi.history["train_f1_score"].tail()
```

Example 71 (unknown):
```unknown
model_scanvi.save(
    "census_model_scanvi", save_anndata=False, overwrite=True, datamodule=datamodule_scanvi
)
```

Example 72 (unknown):
```unknown
['cell_type']
```

Example 73 (unknown):
```unknown
# Generate cell embeddings
inference_datamodule_scanvi = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_labels=datamodule_scanvi.batch_labels,
    batch_size=1024,
    shuffle=False,
    batch_column_names=batch_keys,
    label_keys=label_keys,
    unlabeled_category="label_0",
    model_name="SCANVI",
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
)
inference_datamodule_scanvi.setup()
```

Example 74 (python):
```python
# verify cell order:
assert np.array_equal(
    np.array(adata.obs["soma_joinid"]),
    inference_datamodule_scanvi.train_dataset.query_ids.obs_joinids,
)
```

Example 75 (python):
```python
latent_scanvi = model_scanvi.get_latent_representation(
    dataloader=inference_datamodule_scanvi.inference_dataloader()
)
latent_scanvi.shape
```

Example 76 (unknown):
```unknown
(99861, 10)
```

Example 77 (python):
```python
adata.obsm["scanvi"] = latent_scanvi
```

Example 78 (python):
```python
sc.pp.neighbors(adata, use_rep="scanvi", key_added="scanvi")
sc.tl.umap(adata, neighbors_key="scanvi")
```

Example 79 (python):
```python
sc.pl.umap(
    adata,
    color=["dataset_id", "donor_id"],
    title=["SCANVI_" + x for x in ["dataset_id", "donor_id"]],
)
```

Example 80 (python):
```python
sc.pl.umap(
    adata,
    color=["assay", "tissue_general"],
    title=["SCANVI_" + x for x in ["assay", "tissue_general"]],
)
```

Example 81 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCANVI")
```

Example 82 (python):
```python
adata.obs["predictions_scanvi"] = model_scanvi.predict(
    dataloader=inference_datamodule_scanvi.inference_dataloader()
)
```

Example 83 (python):
```python
adata.obs["cell_type"].value_counts()
```

Example 84 (unknown):
```unknown
cell_type
B cell                             53571
macrophage                         16210
T cell                             11354
CD8-positive, alpha-beta T cell     6867
natural killer cell                 4575
CD4-positive, alpha-beta T cell     3919
fibroblast                          1813
lymphocyte                          1552
Name: count, dtype: int64
```

Example 85 (python):
```python
adata.obs["predictions_scanvi"].value_counts()
```

Example 86 (unknown):
```unknown
predictions_scanvi
B cell                             53555
lymphocyte                         16239
T cell                             11350
CD8-positive, alpha-beta T cell     6885
macrophage                          4601
CD4-positive, alpha-beta T cell     3891
fibroblast                          1820
label_0                             1520
Name: count, dtype: int64
```

Example 87 (python):
```python
df = adata.obs.groupby(["cell_type", "predictions_scanvi"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 88 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 89 (python):
```python
scvi.model.SCANVI.setup_anndata(
    adata,
    layer="counts",
    labels_key="cell_type",
    unlabeled_category="label_0",
    categorical_covariate_keys=batch_keys,
)
```

Example 90 (python):
```python
# model_census4 = scvi.model.SCVI.load("census_model", adata=adata)
model_census4 = scvi.model.SCANVI(adata)
```

Example 91 (python):
```python
start4 = time.time()
model_census4.train(
    max_epochs=100,
)
end4 = time.time()
print(f"Elapsed time: {end4 - start4:.2f} seconds")
```

Example 92 (unknown):
```unknown
INFO     Training for 100 epochs.
Elapsed time: 769.57 seconds
```

Example 93 (unknown):
```unknown
model_census4.history["train_accuracy"].tail()
```

Example 94 (python):
```python
adata.obsm["scanvi_non_dataloder"] = model_census4.get_latent_representation()
```

Example 95 (python):
```python
sc.pp.neighbors(adata, use_rep="scanvi_non_dataloder", key_added="scanvi_non_dataloder")
sc.tl.umap(adata, neighbors_key="scanvi_non_dataloder")
```

Example 96 (python):
```python
sc.pl.umap(
    adata,
    color=["dataset_id", "donor_id"],
    title=["SCANVI__non_dataloder_" + x for x in ["dataset_id", "donor_id"]],
)
```

Example 97 (python):
```python
sc.pl.umap(
    adata,
    color=["assay", "tissue_general"],
    title=["SCANVI__non_dataloder_" + x for x in ["assay", "tissue_general"]],
)
```

Example 98 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCANVI_non_dataloder")
```

Example 99 (python):
```python
adata.obs["predictions_scanvi_non_dataloder"] = model_census4.predict()
```

Example 100 (python):
```python
df = (
    adata.obs.groupby(["cell_type", "predictions_scanvi_non_dataloder"])
    .size()
    .unstack(fill_value=0)
)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 101 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 102 (python):
```python
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adata,
    batch_key="batch",
    label_key="cell_type",
    embedding_obsm_keys=["X_pca", "scvi", "scvi_non_dataloder", "scanvi", "scanvi_non_dataloder"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 103 (unknown):
```unknown
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
```

Example 104 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 105 (unknown):
```unknown
<plottable.table.Table at 0x74954413b110>
```

---

## ATAC-seq analysis in R — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/r/peakvi_in_R.html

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
- Integrating with scRNA-seq data (scANVI)#
- Finding differentially accessible peaks between clusters#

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

Example 3 (python):
```python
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

Example 4 (python):
```python
An object of class Seurat 
87561 features across 8728 samples within 1 assay 
Active assay: peaks (87561 features, 0 variable features)
```

Example 5 (unknown):
```unknown
pbmc[['peaks']]
```

Example 6 (unknown):
```unknown
ChromatinAssay data with 87561 features for 8728 cells
Variable features: 0 
Genome: hg19 
Annotation present: FALSE 
Motifs present: FALSE 
Fragment files: 1
```

Example 7 (python):
```python
# extract gene annotations from EnsDb
annotations <- GetGRangesFromEnsDb(ensdb = EnsDb.Hsapiens.v75)

# change to UCSC style since the data was mapped to hg19
seqlevelsStyle(annotations) <- 'UCSC'
genome(annotations) <- "hg19"

# add the gene information to the object
Annotation(pbmc) <- annotations
```

Example 8 (unknown):
```unknown
# compute nucleosome signal score per cell
pbmc <- NucleosomeSignal(object = pbmc)

# compute TSS enrichment score per cell
pbmc <- TSSEnrichment(object = pbmc, fast = FALSE)

# add blacklist ratio and fraction of reads in peaks
pbmc$pct_reads_in_peaks <- pbmc$peak_region_fragments / pbmc$passed_filters * 100
pbmc$blacklist_ratio <- pbmc$blacklist_region_fragments / pbmc$peak_region_fragments
```

Example 9 (unknown):
```unknown
options(repr.plot.width=14, repr.plot.height=4)
VlnPlot(
  object = pbmc,
  features = c('pct_reads_in_peaks', 'peak_region_fragments',
               'TSS.enrichment', 'blacklist_ratio', 'nucleosome_signal'),
  pt.size = 0.1,
  ncol = 5
)
```

Example 10 (unknown):
```unknown
pbmc <- subset(
  x = pbmc,
  subset = peak_region_fragments > 3000 &
    peak_region_fragments < 20000 &
    pct_reads_in_peaks > 15 &
    blacklist_ratio < 0.05 &
    nucleosome_signal < 4 &
    TSS.enrichment > 2
)
pbmc
```

Example 11 (python):
```python
An object of class Seurat 
87561 features across 7060 samples within 1 assay 
Active assay: peaks (87561 features, 0 variable features)
```

Example 12 (unknown):
```unknown
library(reticulate)
library(sceasy)
use_python("/home/adam/.pyenv/versions/3.9.7/bin/python", required = TRUE)
sc <- import("scanpy", convert = FALSE)
scvi <- import("scvi", convert = FALSE)
```

Example 13 (python):
```python
adata <- convertFormat(pbmc, from="seurat", to="anndata", main_layer="counts", assay="peaks", drop_single_values=FALSE)
print(adata) # Note generally in Python, dataset conventions are obs x var
```

Example 14 (unknown):
```unknown
AnnData object with n_obs × n_vars = 7060 × 87561
    obs: 'orig.ident', 'nCount_peaks', 'nFeature_peaks', 'total', 'duplicate', 'chimeric', 'unmapped', 'lowmapq', 'mitochondrial', 'passed_filters', 'cell_id', 'is__cell_barcode', 'TSS_fragments', 'DNase_sensitive_region_fragments', 'enhancer_region_fragments', 'promoter_region_fragments', 'on_target_fragments', 'blacklist_region_fragments', 'peak_region_fragments', 'nucleosome_signal', 'nucleosome_percentile', 'TSS.enrichment', 'TSS.percentile', 'pct_reads_in_peaks', 'blacklist_ratio'
    var: 'count', 'percentile'
```

Example 15 (python):
```python
scvi$model$PEAKVI$setup_anndata(adata)
```

Example 16 (python):
```python
pvi <- scvi$model$PEAKVI(adata)
pvi$train()
```

Example 17 (unknown):
```unknown
# get the latent represenation
latent = pvi$get_latent_representation()

# put it back in our original Seurat object
latent <- as.matrix(latent)
rownames(latent) = colnames(pbmc)
ndims <- ncol(latent)
pbmc[["peakvi"]] <- CreateDimReducObject(embeddings = latent, key = "peakvi_", assay = "peaks")
```

Example 18 (unknown):
```unknown
# Find clusters, then run UMAP, and visualize
pbmc <- FindNeighbors(pbmc, reduction = "peakvi", dims=1:ndims)
pbmc <- FindClusters(pbmc, resolution = 1)

pbmc <- RunUMAP(pbmc, reduction = "peakvi", dims=1:ndims)

options(repr.plot.width=7, repr.plot.height=7)
DimPlot(object = pbmc, label = TRUE) + NoLegend()
```

Example 19 (unknown):
```unknown
Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck

Number of nodes: 7060
Number of edges: 220834

Running Louvain algorithm...
Maximum modularity in 10 random starts: 0.8544
Number of communities: 18
Elapsed time: 0 seconds
```

Example 20 (unknown):
```unknown
gene.activities <- GeneActivity(pbmc)

# add the gene activity matrix to the Seurat object as a new assay and normalize it
pbmc[['RNA']] <- CreateAssayObject(counts = gene.activities)
pbmc <- NormalizeData(
  object = pbmc,
  assay = 'RNA',
  normalization.method = 'LogNormalize',
  scale.factor = median(pbmc$nCount_RNA)
)
```

Example 21 (unknown):
```unknown
options(repr.plot.width=12, repr.plot.height=10)

DefaultAssay(pbmc) <- 'RNA'

FeaturePlot(
  object = pbmc,
  features = c('MS4A1', 'CD3D', 'LEF1', 'NKG7', 'TREM1', 'LYZ'),
  pt.size = 0.1,
  max.cutoff = 'q95',
  ncol = 3
)
```

Example 22 (unknown):
```unknown
system("wget https://www.dropbox.com/s/zn6khirjafoyyxl/pbmc_10k_v3.rds?dl=1 -O pbmc_10k_v3.rds")
```

Example 23 (unknown):
```unknown
pbmc_rna <- readRDS("pbmc_10k_v3.rds")
```

Example 24 (python):
```python
adata_rna <- convertFormat(pbmc_rna, from="seurat", to="anndata", main_layer="counts", assay="RNA", drop_single_values=FALSE)
adata_atac_act <- convertFormat(pbmc, from="seurat", to="anndata", main_layer="counts", assay="RNA", drop_single_values=FALSE)

# provide adata_atac_act unknown cell type labels
adata_atac_act$obs$insert(adata_atac_act$obs$shape[1], "celltype", "Unknown")

adata_both <- adata_rna$concatenate(adata_atac_act)
```

Example 25 (python):
```python
head(py_to_r(adata_both$obs))
```

Example 26 (python):
```python
sc$pp$highly_variable_genes(
    adata_both, 
    flavor="seurat_v3", 
    n_top_genes=r_to_py(3000), 
    batch_key="batch", 
    subset=TRUE
)
scvi$model$SCVI$setup_anndata(adata_both, labels_key="celltype", batch_key="batch")
```

Example 27 (python):
```python
model <- scvi$model$SCVI(adata_both, gene_likelihood="nb", dispersion="gene-batch")
model$train()
```

Example 28 (python):
```python
lvae <- scvi$model$SCANVI$from_scvi_model(model, "Unknown", adata=adata_both)
lvae$train(max_epochs = as.integer(100), n_samples_per_label = as.integer(100))
```

Example 29 (python):
```python
adata_both$obs$insert(adata_both$obs$shape[1], "predicted.labels", lvae$predict())
df <- py_to_r(adata_both$obs)
df <- subset(df, batch == 1)[, c("predicted.labels")]
pbmc <- AddMetaData(object = pbmc, metadata = df, col.name="predicted.labels")
```

Example 30 (unknown):
```unknown
options(repr.plot.width=12, repr.plot.height=5)

plot1 <- DimPlot(
  object = pbmc_rna,
  group.by = 'celltype',
  label = TRUE,
  repel = TRUE) + NoLegend() + ggtitle('scRNA-seq')

plot2 <- DimPlot(
  object = pbmc,
  group.by = 'predicted.labels',
  label = TRUE,
  repel = TRUE) + ggtitle('scATAC-seq')

plot1 + plot2
```

Example 31 (python):
```python
adata$obs$insert(adata$obs$shape[1], "predicted_ct", pbmc[["predicted.labels"]][,1])
```

Example 32 (unknown):
```unknown
differential_accessibility()
```

Example 33 (unknown):
```unknown
predicted_ct
```

Example 34 (python):
```python
DA <- pvi$differential_accessibility(adata, groupby="predicted_ct", group1 = "CD4 Naive", group2 = "CD14+ Monocytes")
DA <- py_to_r(DA)
head(DA)
```

Example 35 (unknown):
```unknown
# sort by proba_da and effect_size
DA <- DA[order(-DA[, 1], -DA[, 4]), ]
head(DA)
```

Example 36 (unknown):
```unknown
options(repr.plot.width=10, repr.plot.height=5)

DefaultAssay(pbmc) <- 'peaks'
Idents(pbmc) <- pbmc[["predicted.labels"]]

plot1 <- VlnPlot(
  object = pbmc,
  features = rownames(DA)[1],
  pt.size = 0.1,
  idents = c("CD4 Naive","CD14+ Monocytes")
)
plot2 <- FeaturePlot(
  object = pbmc,
  features = rownames(DA)[1],
  pt.size = 0.1
)

plot1 | plot2
```

Example 37 (python):
```python
sI <- sessionInfo()
sI$loadedOnly <- NULL
print(sI, locale=FALSE)
```

Example 38 (unknown):
```unknown
R version 4.1.0 (2021-05-18)
Platform: x86_64-pc-linux-gnu (64-bit)
Running under: Ubuntu 20.04.2 LTS

Matrix products: default
BLAS:   /usr/lib/x86_64-linux-gnu/blas/libblas.so.3.9.0
LAPACK: /usr/lib/x86_64-linux-gnu/lapack/liblapack.so.3.9.0

attached base packages:
[1] stats4    stats     graphics  grDevices utils     datasets  methods  
[8] base     

other attached packages:
 [1] sceasy_0.0.6              reticulate_1.20          
 [3] patchwork_1.1.1           ggplot2_3.3.5            
 [5] EnsDb.Hsapiens.v75_2.99.0 ensembldb_2.17.4         
 [7] AnnotationFilter_1.17.1   GenomicFeatures_1.45.2   
 [9] AnnotationDbi_1.55.1      Biobase_2.53.0           
[11] GenomicRanges_1.45.0      GenomeInfoDb_1.29.8      
[13] IRanges_2.27.2            S4Vectors_0.31.3         
[15] BiocGenerics_0.39.2       SeuratObject_4.0.2       
[17] Seurat_4.0.4              Signac_1.3.0
```

---

## ScBasset: Analyzing scATACseq data — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/atac/scbasset.html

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

Example 2 (python):
```python
import tempfile

import matplotlib.pyplot as plt
import muon
import numpy as np
import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 3 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 4 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 5 (unknown):
```unknown
url = "https://cf.10xgenomics.com/samples/cell-arc/2.0.0/10k_PBMC_Multiome_nextgem_Chromium_X/10k_PBMC_Multiome_nextgem_Chromium_X_filtered_feature_bc_matrix.h5"
mdata = muon.read_10x_h5("data/multiome10k.h5mu", backup_url=url)
```

Example 6 (python):
```python
Added `interval` annotation for features from data/multiome10k.h5mu
```

Example 7 (unknown):
```unknown
MuData object with n_obs × n_vars = 10970 × 148344
  var:	'gene_ids', 'feature_types', 'genome', 'interval'
  2 modalities
    rna:	10970 x 36601
      var:	'gene_ids', 'feature_types', 'genome', 'interval'
    atac:	10970 x 111743
      var:	'gene_ids', 'feature_types', 'genome', 'interval'
```

Example 8 (python):
```python
adata = mdata.mod["atac"]
```

Example 9 (python):
```python
print(adata.shape)
# compute the threshold: 5% of the cells
min_cells = int(adata.shape[0] * 0.05)
# in-place filtering of regions
sc.pp.filter_genes(adata, min_cells=min_cells)
print(adata.shape)
```

Example 10 (unknown):
```unknown
(10970, 111743)
(10970, 37054)
```

Example 11 (python):
```python
split_interval = adata.var["gene_ids"].str.split(":", expand=True)
adata.var["chr"] = split_interval[0]
split_start_end = split_interval[1].str.split("-", expand=True)
adata.var["start"] = split_start_end[0].astype(int)
adata.var["end"] = split_start_end[1].astype(int)
adata.var
```

Example 12 (python):
```python
# Filter out non-chromosomal regions
mask = adata.var["chr"].str.startswith("chr")
adata = adata[:, mask].copy()
```

Example 13 (python):
```python
scvi.data.add_dna_sequence(
    adata,
    genome_name="GRCh38",
    genome_dir="data",
    chr_var_key="chr",
    start_var_key="start",
    end_var_key="end",
)
adata
```

Example 14 (unknown):
```unknown
Working...: 100%|██████████| 24/24 [00:02<00:00, 10.90it/s]
```

Example 15 (unknown):
```unknown
AnnData object with n_obs × n_vars = 10970 × 37042
    var: 'gene_ids', 'feature_types', 'genome', 'interval', 'n_cells', 'chr', 'start', 'end'
    varm: 'dna_sequence', 'dna_code'
```

Example 16 (python):
```python
adata.varm["dna_sequence"]
```

Example 17 (python):
```python
bdata = adata.transpose()
bdata.layers["binary"] = (bdata.X.copy() > 0).astype(float)
scvi.external.SCBASSET.setup_anndata(bdata, layer="binary", dna_code_key="dna_code")
```

Example 18 (python):
```python
INFO     Using column names from columns of adata.obsm['dna_code']
```

Example 19 (unknown):
```unknown
bas = scvi.external.SCBASSET(bdata)
bas.train(precision=16)
```

Example 20 (unknown):
```unknown
Epoch 724/1000:  72%|███████▏  | 724/1000 [1:18:18<29:51,  6.49s/it, v_num=1, train_loss_step=0.399, train_loss_epoch=0.362]
Monitored metric auroc_train did not improve in the last 45 records. Best score: 0.846. Signaling Trainer to stop.
```

Example 21 (python):
```python
fig, ax = plt.subplots()
bas.history_["train_loss_epoch"].plot(ax=ax)
bas.history_["validation_loss"].plot(ax=ax)
```

Example 22 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 23 (python):
```python
fig, ax = plt.subplots()
bas.history_["auroc_train"].plot(ax=ax)
bas.history_["auroc_validation"].plot(ax=ax)
```

Example 24 (unknown):
```unknown
<Axes: xlabel='epoch'>
```

Example 25 (python):
```python
latent = bas.get_latent_representation()
adata.obsm["X_scbasset"] = latent

print(latent.shape)
```

Example 26 (unknown):
```unknown
(10970, 32)
```

Example 27 (python):
```python
sns.scatterplot(
    x=bas.get_cell_bias(),
    y=np.log10(np.asarray(adata.X.sum(1))).ravel(),
    s=3,
)
plt.xlabel("Cell bias")
plt.ylabel("log10(UMI count)")
```

Example 28 (unknown):
```unknown
Text(0, 0.5, 'log10(UMI count)')
```

Example 29 (python):
```python
# compute the k-nearest-neighbor graph that is used in both clustering and umap algorithms
sc.pp.neighbors(adata, use_rep="X_scbasset")
# compute the umap
sc.tl.umap(adata)
sc.tl.leiden(adata, key_added="leiden_scbasset")
```

Example 30 (python):
```python
sc.pl.umap(adata, color="leiden_scbasset")
```

Example 31 (unknown):
```unknown
./scbasset_motifs
```

Example 32 (unknown):
```unknown
{library_path}/shuffled_peaks_motifs
```

Example 33 (unknown):
```unknown
Path("./scbasset_motifs/shuffled_peaks_motifs").glob("*.fasta")
```

Example 34 (python):
```python
tfs = ["PAX5", "TCF7", "RXRA"]

for tf in tfs:
    adata.obs[f"bas_{tf}"] = bas.get_tf_activity(
        tf=tf,
        motif_dir="data/motifs",
    )
```

Example 35 (unknown):
```unknown
INFO     Downloading motif set to: data/motifs                                                                     
INFO     Downloading file at data/motifs/human_motifs.tar.gz                                                       
Downloading...: 100%|██████████| 306466/306466.0 [00:06<00:00, 45712.42it/s]
INFO     Download and extraction complete.
```

Example 36 (python):
```python
sc.pl.umap(
    adata,
    color=[f"bas_{tf}" for tf in tfs],
    cmap="PRGn_r",
    vmin=-2,
    vmax=2,
)
```

---

## Multi-resolution deconvolution of spatial transcriptomics — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/spatial/DestVI_tutorial.html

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

Example 4 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 5 (unknown):
```unknown
Last run with scvi-tools version: 1.3.1.post1
```

Example 6 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 7 (python):
```python
st_adata_path = os.path.join(save_dir.name, "st_lymph_node_preprocessed.h5ad")

st_adata = sc.read(
    st_adata_path,
    backup_url="https://figshare.com/ndownloader/files/52947032",
)
st_adata
```

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 1092 × 1888
    obs: 'in_tissue', 'array_row', 'array_col', 'batch', 'LN', 'n_genes_by_counts', 'log1p_n_genes_by_counts', 'total_counts', 'log1p_total_counts', 'pct_counts_in_top_50_genes', 'pct_counts_in_top_100_genes', 'pct_counts_in_top_200_genes', 'pct_counts_in_top_500_genes', 'total_counts_mt', 'log1p_total_counts_mt', 'pct_counts_mt', 'n_counts', 'leiden', 'lymph_node'
    var: 'gene_ids', 'feature_types', 'genome', 'mt', 'n_cells_by_counts', 'mean_counts', 'log1p_mean_counts', 'pct_dropout_by_counts', 'total_counts', 'log1p_total_counts', 'n_cells'
    uns: 'LN_colors', 'log1p'
    obsm: 'X_pca', 'X_umap', 'location', 'modules', 'spatial'
    layers: 'counts'
```

Example 9 (python):
```python
sc_adata_path = os.path.join(save_dir.name, "sc_lymph_node_preprocessed.h5ad")

sc_adata = sc.read(
    sc_adata_path,
    backup_url="https://figshare.com/ndownloader/files/52947086",
)
sc_adata
```

Example 10 (unknown):
```unknown
AnnData object with n_obs × n_vars = 14989 × 1888
    obs: 'n_genes', 'cell_types', 'batch', 'n_genes_by_counts', 'total_counts', 'total_counts_mt', 'pct_counts_mt', 'pred_cell_types', 'doublet_scores', 'doublet_predictions', 'MS', 'louvain_r0.5', 'louvain_r0.7', 'louvain_r1.0', 'leiden_r0.5', 'leiden_r0.7', 'leiden_r1.0', 'DC_A', 'DC_B', 'mono_1', 'mono_2', 'louvain_sub_0.1', 'louvain_sub_0.2', 'louvain_sub_0.3', 'louvain_sub', 'louvain_sub_1', 'louvain_sub_2', 'louvain_sub_3', 'SCANVI_pred_cell_types', 'SCVI_pred_cell_types', 'broad_cell_types'
    var: 'gene_ids-0', 'genome-0', 'n_cells', 'mt', 'n_cells_by_counts', 'mean_counts', 'pct_dropout_by_counts', 'total_counts', 'highly_variable', 'n_counts', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
    uns: 'batch_colors', 'hvg', 'leiden', 'leiden_r1.0_colors', 'log1p', 'louvain', 'louvain_r0.5_colors', 'louvain_r0.7_colors', 'louvain_r1.0_colors', 'louvain_sub_0.2_colors', 'louvain_sub_0.3_colors', 'louvain_sub_1_colors', 'neighbors', 'pred_cell_types_colors', 'umap'
    obsm: 'X_scVI', 'X_umap'
    layers: 'counts'
    obsp: 'connectivities', 'distances'
```

Example 11 (python):
```python
sc.pl.umap(sc_adata, color="broad_cell_types")
```

Example 12 (python):
```python
G = len(sc_adata.var_names)
```

Example 13 (python):
```python
sc.pl.embedding(st_adata, basis="spatial", color="lymph_node", s=80)
```

Example 14 (python):
```python
CondSCVI.setup_anndata(sc_adata, layer="counts", labels_key="broad_cell_types")
```

Example 15 (python):
```python
sc_model = CondSCVI(sc_adata, weight_obs=False)
sc_model.view_anndata_setup()
```

Example 16 (unknown):
```unknown
Anndata setup with scvi-tools version 1.3.1.post1.
```

Example 17 (unknown):
```unknown
Setup via `CondSCVI.setup_anndata` with arguments:
```

Example 18 (unknown):
```unknown
{'labels_key': 'broad_cell_types', 'layer': 'counts', 'batch_key': None}
```

Example 19 (unknown):
```unknown
Summary Statistics     
┏━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃ Summary Stat Key ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│     n_batch      │   1   │
│     n_cells      │ 14989 │
│     n_labels     │  12   │
│      n_vars      │ 1888  │
└──────────────────┴───────┘
```

Example 20 (python):
```python
Data Registry                
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃    scvi-tools Location    ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│      X       │  adata.layers['counts']   │
│    batch     │ adata.obs['_scvi_batch']  │
│    labels    │ adata.obs['_scvi_labels'] │
└──────────────┴───────────────────────────┘
```

Example 21 (python):
```python
labels State Registry                         
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃        Source Location        ┃  Categories   ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['broad_cell_types'] │    B cells    │          0          │
│                               │  CD4 T cells  │          1          │
│                               │  CD8 T cells  │          2          │
│                               │  GD T cells   │          3          │
│                               │  Macrophages  │          4          │
│                               │ Migratory DCs │          5          │
│                               │   Monocytes   │          6          │
│                               │   NK cells    │          7          │
│                               │     Tregs     │          8          │
│                               │     cDC1s     │          9          │
│                               │     cDC2s     │         10          │
│                               │     pDCs      │         11          │
└───────────────────────────────┴───────────────┴─────────────────────┘
```

Example 22 (python):
```python
batch State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃     Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_batch'] │     0      │          0          │
└──────────────────────────┴────────────┴─────────────────────┘
```

Example 23 (unknown):
```unknown
sc_model.train()
```

Example 24 (python):
```python
sc_model.history["elbo_train"].iloc[5:].plot()
plt.show()
```

Example 25 (unknown):
```unknown
DestVI.from_rna_model
```

Example 26 (unknown):
```unknown
DestVI.from_rna_model
```

Example 27 (unknown):
```unknown
vamp_prior_p
```

Example 28 (unknown):
```unknown
l1_sparsity
```

Example 29 (unknown):
```unknown
beta_weighting_prior
```

Example 30 (unknown):
```unknown
vamp_prior_p
```

Example 31 (python):
```python
DestVI.setup_anndata(st_adata, layer="counts")
```

Example 32 (python):
```python
st_model = DestVI.from_rna_model(st_adata, sc_model)
st_model.view_anndata_setup()
```

Example 33 (unknown):
```unknown
Anndata setup with scvi-tools version 1.3.1.post1.
```

Example 34 (unknown):
```unknown
Setup via `DestVI.setup_anndata` with arguments:
```

Example 35 (unknown):
```unknown
{'layer': 'counts'}
```

Example 36 (unknown):
```unknown
Summary Statistics     
┏━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃ Summary Stat Key ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│     n_cells      │ 1092  │
│      n_vars      │ 1888  │
└──────────────────┴───────┘
```

Example 37 (python):
```python
Data Registry              
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃  scvi-tools Location   ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━┩
│      X       │ adata.layers['counts'] │
│    ind_x     │ adata.obs['_indices']  │
└──────────────┴────────────────────────┘
```

Example 38 (unknown):
```unknown
st_model.train(max_epochs=2500)
```

Example 39 (python):
```python
st_model.history["elbo_train"].iloc[10:].plot()
plt.show()
```

Example 40 (python):
```python
st_adata.obsm["proportions"] = st_model.get_proportions()
```

Example 41 (python):
```python
st_adata.obsm["proportions"].head(5)
```

Example 42 (python):
```python
ct_list = ["B cells", "CD8 T cells", "Monocytes"]
for ct in ct_list:
    data = st_adata.obsm["proportions"][ct].values
    st_adata.obs[ct] = np.clip(data, 0, np.quantile(data, 0.99))
```

Example 43 (python):
```python
sc.pl.embedding(st_adata, basis="spatial", color=ct_list, cmap="Reds", s=80)
```

Example 44 (unknown):
```unknown
destvi_utils
```

Example 45 (python):
```python
# more globally, the values of the gamma are all summarized in this dictionary of data frames
for ct, g in st_model.get_gamma().items():
    st_adata.obsm[f"{ct}_gamma"] = g
```

Example 46 (python):
```python
st_adata.obsm["B cells_gamma"].head(5)
```

Example 47 (unknown):
```unknown
explore_gamma_space
```

Example 48 (python):
```python
plt.figure(figsize=(8, 8))

ct_name = "B cells"
gene_name = ["Ifit3", "Ifit3b", "Ifit1", "Isg15", "Oas3", "Usp18", "Isg20"]

# we must filter spots with low abundance (consult the paper for an automatic procedure)
indices = np.where(st_adata.obsm["proportions"][ct_name].values > 0.2)[0]

# impute genes and combine them
specific_expression = np.sum(st_model.get_scale_for_ct(ct_name, indices=indices)[gene_name], 1)
specific_expression = np.log(1 + 1e4 * specific_expression)

# plot (i) background (ii) g
plt.scatter(st_adata.obsm["location"][:, 0], st_adata.obsm["location"][:, 1], alpha=0.05)
plt.scatter(
    st_adata.obsm["location"][indices][:, 0],
    st_adata.obsm["location"][indices][:, 1],
    c=specific_expression,
    s=10,
    cmap="Reds",
)
plt.colorbar()
plt.title(f"Imputation of {gene_name} in {ct_name}")
plt.show()
```

---
