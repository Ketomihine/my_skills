# Scvitools-Docs-Truly-Complete - Tutorials Hub

**Pages:** 6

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

import scanpy as sc
import scvi
import seaborn as sns
import torch
```

Example 6 (python):
```python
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
Last run with scvi-tools version: 1.2.0
```

Example 10 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 11 (python):
```python
sc.set_figure_params(figsize=(4, 4), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor" : "w"}
%config InlineBackend.figure_format="retina"
```

Example 12 (python):
```python
sc.set_figure_params(figsize=(4, 4), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor" : "w"}
%config InlineBackend.figure_format="retina"
```

Example 13 (python):
```python
import scvi.hub
```

Example 14 (unknown):
```unknown
huggingface_hub
```

Example 15 (unknown):
```unknown
scvi.model.SCVI
```

Example 16 (unknown):
```unknown
setup_anndata
```

Example 17 (unknown):
```unknown
scvi.model.SCVI
```

Example 18 (unknown):
```unknown
training_data_url
```

Example 19 (unknown):
```unknown
scvi.hub.HubModel
```

Example 20 (unknown):
```unknown
HubModel.model
```

Example 21 (python):
```python
HubModel.adata
```

Example 22 (unknown):
```unknown
training_data_url
```

Example 23 (unknown):
```unknown
scvi.hub.HubModelCardHelper
```

Example 24 (python):
```python
scvi.hub.HubMetadata
```

Example 25 (unknown):
```unknown
HubModelCardHelper
```

Example 26 (python):
```python
from scvi.hub import HubModel
```

Example 27 (python):
```python
from scvi.hub import HubModel
```

Example 28 (unknown):
```unknown
hmo = HubModel.pull_from_huggingface_hub(
    repo_name="scvi-tools/test-scvi",
    cache_dir=save_dir.name,
    revision="main",
)
```

Example 29 (unknown):
```unknown
hmo = HubModel.pull_from_huggingface_hub(
    repo_name="scvi-tools/test-scvi",
    cache_dir=save_dir.name,
    revision="main",
)
```

Example 30 (unknown):
```unknown
hmo.local_dir
```

Example 31 (unknown):
```unknown
hmo = HubModel.pull_from_huggingface_hub(repo_name="scvi-tools/demo-model", cache_dir="/path/to/cache/dir")
```

Example 32 (unknown):
```unknown
INFO     Loading model...
INFO     File                                                                                                      
         /tmp/tmpdeoa2o0b/models--scvi-tools--test-scvi/snapshots/b3ccecbd96f46b722cb6abae5c1d38d6198fd8c8/model.pt
         already downloaded
```

Example 33 (unknown):
```unknown
INFO     Loading model...
INFO     File                                                                                                      
         /tmp/tmpdeoa2o0b/models--scvi-tools--test-scvi/snapshots/b3ccecbd96f46b722cb6abae5c1d38d6198fd8c8/model.pt
         already downloaded
```

Example 34 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: False
```

Example 35 (python):
```python
INFO     Reading adata...
```

Example 36 (python):
```python
INFO     Reading adata...
```

Example 37 (unknown):
```unknown
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels', '_scvi_batch', '_scvi_labels'
    uns: '_scvi_manager_uuid', '_scvi_uuid', 'protein_names'
    obsm: 'accessibility', 'protein_expression'
```

Example 38 (unknown):
```unknown
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels', '_scvi_batch', '_scvi_labels'
    uns: '_scvi_manager_uuid', '_scvi_uuid', 'protein_names'
    obsm: 'accessibility', 'protein_expression'
```

Example 39 (unknown):
```unknown
HubModel.load_model
```

Example 40 (unknown):
```unknown
hmo.load_model()
```

Example 41 (python):
```python
hmo.read_adata()
```

Example 42 (python):
```python
hmo.large_training_adata
```

Example 43 (python):
```python
hmo.read_large_training_adata()
```

Example 44 (unknown):
```unknown
hmo.load_model()
```

Example 45 (python):
```python
hmo.read_adata()
```

Example 46 (python):
```python
hmo.large_training_adata
```

Example 47 (python):
```python
hmo.read_large_training_adata()
```

Example 48 (unknown):
```unknown
hmo.load_model()
```

Example 49 (python):
```python
hmo.read_adata()
```

Example 50 (python):
```python
hmo.large_training_adata
```

Example 51 (python):
```python
hmo.read_large_training_adata()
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
import scanpy as sc
import scvi
import seaborn as sns
import torch
from scvi.hub import HubMetadata, HubModel, HubModelCardHelper
```

Example 6 (python):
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
model_path = os.path.join(save_dir.name, "scvi_hub_upload")

adata = scvi.data.synthetic_iid()
scvi.model.SCVI.setup_anndata(adata)
model = scvi.model.SCVI(adata)
model.train(1)
model.save(model_path, save_anndata=True, overwrite=True)
```

Example 14 (python):
```python
model_path = os.path.join(save_dir.name, "scvi_hub_upload")

adata = scvi.data.synthetic_iid()
scvi.model.SCVI.setup_anndata(adata)
model = scvi.model.SCVI(adata)
model.train(1)
model.save(model_path, save_anndata=True, overwrite=True)
```

Example 15 (unknown):
```unknown
push_to_huggingface_hub
```

Example 16 (python):
```python
HubMetadata
```

Example 17 (unknown):
```unknown
HubModelCardHelper
```

Example 18 (unknown):
```unknown
HubModelCardHelper
```

Example 19 (python):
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

Example 20 (python):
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

Example 21 (unknown):
```unknown
INFO     File /tmp/tmp9ep5qg92/scvi_hub_upload/model.pt already downloaded
INFO     File /tmp/tmp9ep5qg92/scvi_hub_upload/model.pt already downloaded
```

Example 22 (unknown):
```unknown
INFO     File /tmp/tmp9ep5qg92/scvi_hub_upload/model.pt already downloaded
INFO     File /tmp/tmp9ep5qg92/scvi_hub_upload/model.pt already downloaded
```

Example 23 (python):
```python
print(hmch.model_card.content)
```

Example 24 (python):
```python
print(hmch.model_card.content)
```

Example 25 (python):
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

Example 26 (python):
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

Example 27 (unknown):
```unknown
hmch.model_card.save(
    "local/my_model_card.md"
)  # then change the markdown file on disk...
```

Example 28 (unknown):
```unknown
hmch.model_card.save(
    "local/my_model_card.md"
)  # then change the markdown file on disk...
```

Example 29 (python):
```python
hmo = HubModel(model_path, metadata=hm, model_card=hmch)
hmo
```

Example 30 (python):
```python
hmo = HubModel(model_path, metadata=hm, model_card=hmch)
hmo
```

Example 31 (python):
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

Example 32 (python):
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

Example 33 (python):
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

Example 34 (unknown):
```unknown
hmo.push_to_huggingface_hub(
    repo_name=repo_name, repo_token=repo_token, repo_create=True
)
```

Example 35 (unknown):
```unknown
hmo.push_to_huggingface_hub(
    repo_name=repo_name, repo_token=repo_token, repo_create=True
)
```

Example 36 (unknown):
```unknown
repo_create
```

Example 37 (python):
```python
model.adata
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

Example 6 (python):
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
hubmodel = HubModel.pull_from_huggingface_hub(
    "scvi-tools/human-lung-cell-atlas-scanvi", cache_dir=save_dir.name
)
adata = hubmodel.adata
model = hubmodel.model
```

Example 14 (python):
```python
hubmodel = HubModel.pull_from_huggingface_hub(
    "scvi-tools/human-lung-cell-atlas-scanvi", cache_dir=save_dir.name
)
adata = hubmodel.adata
model = hubmodel.model
```

Example 15 (python):
```python
INFO     Reading adata...                                                                                          
INFO     Loading model...                                                                                          
INFO     File                                                                                                      
         /tmp/tmpd0b597to/models--scvi-tools--human-lung-cell-atlas-scanvi/snapshots/dcb6d4947c81824af166b645fa4024
         4d0cb7ea6c/model.pt already downloaded
```

Example 16 (python):
```python
INFO     Reading adata...                                                                                          
INFO     Loading model...                                                                                          
INFO     File                                                                                                      
         /tmp/tmpd0b597to/models--scvi-tools--human-lung-cell-atlas-scanvi/snapshots/dcb6d4947c81824af166b645fa4024
         4d0cb7ea6c/model.pt already downloaded
```

Example 17 (python):
```python
AnnData object with n_obs × n_vars = 584944 × 2000
    obs: 'suspension_type', 'donor_id', 'is_primary_data', 'assay_ontology_term_id', 'cell_type_ontology_term_id', 'development_stage_ontology_term_id', 'disease_ontology_term_id', 'self_reported_ethnicity_ontology_term_id', 'tissue_ontology_term_id', 'organism_ontology_term_id', 'sex_ontology_term_id', 'BMI', 'age_or_mean_of_age_range', 'age_range', 'anatomical_region_ccf_score', 'ann_coarse_for_GWAS_and_modeling', 'ann_finest_level', 'ann_level_1', 'ann_level_2', 'ann_level_3', 'ann_level_4', 'ann_level_5', 'cause_of_death', 'dataset', 'entropy_dataset_leiden_3', 'entropy_original_ann_level_1_leiden_3', 'entropy_original_ann_level_2_clean_leiden_3', 'entropy_original_ann_level_3_clean_leiden_3', 'entropy_subject_ID_leiden_3', 'fresh_or_frozen', 'leiden_1', 'leiden_2', 'leiden_3', 'leiden_4', 'leiden_5', 'log10_total_counts', 'lung_condition', 'mixed_ancestry', 'n_genes_detected', 'original_ann_highest_res', 'original_ann_level_1', 'original_ann_level_2', 'original_ann_level_3', 'original_ann_level_4', 'original_ann_level_5', 'original_ann_nonharmonized', 'reannotation_type', 'reference_genome', 'sample', 'scanvi_label', 'sequencing_platform', 'size_factors', 'smoking_status', 'study', 'subject_type', 'tissue_dissociation_protocol', 'tissue_level_2', 'tissue_level_3', 'tissue_sampling_method', 'tissue_type', 'cell_type', 'assay', 'disease', 'organism', 'sex', 'tissue', 'self_reported_ethnicity', 'development_stage', 'observation_joinid', '_scvi_batch', '_scvi_labels', 'cv_cell', 'observed_lib_size'
    var: 'feature_name', 'feature_length', 'cv_gene'
    uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
    obsm: 'X_scanvi_emb', 'X_umap', 'scanvi_latent_qzm', 'scanvi_latent_qzv'
    varm: 'lfc_model', 'lfc_raw'
    obsp: 'connectivities', 'distances'
```

Example 18 (python):
```python
AnnData object with n_obs × n_vars = 584944 × 2000
    obs: 'suspension_type', 'donor_id', 'is_primary_data', 'assay_ontology_term_id', 'cell_type_ontology_term_id', 'development_stage_ontology_term_id', 'disease_ontology_term_id', 'self_reported_ethnicity_ontology_term_id', 'tissue_ontology_term_id', 'organism_ontology_term_id', 'sex_ontology_term_id', 'BMI', 'age_or_mean_of_age_range', 'age_range', 'anatomical_region_ccf_score', 'ann_coarse_for_GWAS_and_modeling', 'ann_finest_level', 'ann_level_1', 'ann_level_2', 'ann_level_3', 'ann_level_4', 'ann_level_5', 'cause_of_death', 'dataset', 'entropy_dataset_leiden_3', 'entropy_original_ann_level_1_leiden_3', 'entropy_original_ann_level_2_clean_leiden_3', 'entropy_original_ann_level_3_clean_leiden_3', 'entropy_subject_ID_leiden_3', 'fresh_or_frozen', 'leiden_1', 'leiden_2', 'leiden_3', 'leiden_4', 'leiden_5', 'log10_total_counts', 'lung_condition', 'mixed_ancestry', 'n_genes_detected', 'original_ann_highest_res', 'original_ann_level_1', 'original_ann_level_2', 'original_ann_level_3', 'original_ann_level_4', 'original_ann_level_5', 'original_ann_nonharmonized', 'reannotation_type', 'reference_genome', 'sample', 'scanvi_label', 'sequencing_platform', 'size_factors', 'smoking_status', 'study', 'subject_type', 'tissue_dissociation_protocol', 'tissue_level_2', 'tissue_level_3', 'tissue_sampling_method', 'tissue_type', 'cell_type', 'assay', 'disease', 'organism', 'sex', 'tissue', 'self_reported_ethnicity', 'development_stage', 'observation_joinid', '_scvi_batch', '_scvi_labels', 'cv_cell', 'observed_lib_size'
    var: 'feature_name', 'feature_length', 'cv_gene'
    uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
    obsm: 'X_scanvi_emb', 'X_umap', 'scanvi_latent_qzm', 'scanvi_latent_qzv'
    varm: 'lfc_model', 'lfc_raw'
    obsp: 'connectivities', 'distances'
```

Example 19 (python):
```python
ScanVI Model with the following params: 
unlabeled_category: unlabeled, n_hidden: 128, n_latent: 30, n_layers: 2, dropout_rate: 0.1, dispersion: gene, 
gene_likelihood: nb
Training status: Trained
Model's adata is minified?: True
```

Example 20 (unknown):
```unknown
model.view_anndata_setup()
```

Example 21 (unknown):
```unknown
model.view_anndata_setup()
```

Example 22 (unknown):
```unknown
Anndata setup with scvi-tools version 1.2.1.
```

Example 23 (unknown):
```unknown
Setup via `SCANVI.setup_anndata` with arguments:
```

Example 24 (unknown):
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

Example 25 (unknown):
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

Example 26 (python):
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

Example 27 (python):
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

Example 28 (python):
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

Example 29 (unknown):
```unknown
PyNNDescent
```

Example 30 (unknown):
```unknown
PyNNDescent
```

Example 31 (python):
```python
X_train = adata.obsm["scanvi_latent_qzm"]
ref_nn_index = pynndescent.NNDescent(X_train)
ref_nn_index.prepare()
```

Example 32 (python):
```python
X_train = adata.obsm["scanvi_latent_qzm"]
ref_nn_index = pynndescent.NNDescent(X_train)
ref_nn_index.prepare()
```

Example 33 (unknown):
```unknown
query_data.obs["dataset"]
```

Example 34 (unknown):
```unknown
query_data.obs["scanvi_label"] = "unlabeled"
```

Example 35 (python):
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

Example 36 (python):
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

Example 37 (python):
```python
query_data_path, query_metadata_path = download_data(save_dir.name)

query_adata = sc.read_10x_h5(query_data_path)
query_metadata = pd.read_csv(query_metadata_path, index_col=0)
```

Example 38 (python):
```python
query_data_path, query_metadata_path = download_data(save_dir.name)

query_adata = sc.read_10x_h5(query_data_path)
query_metadata = pd.read_csv(query_metadata_path, index_col=0)
```

Example 39 (python):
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

Example 40 (python):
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

Example 41 (unknown):
```unknown
prepare_query_anndata
```

Example 42 (python):
```python
scvi.model.SCANVI.prepare_query_anndata(query_adata, model)
```

Example 43 (python):
```python
scvi.model.SCANVI.prepare_query_anndata(query_adata, model)
```

Example 44 (unknown):
```unknown
INFO     Found 99.65% reference vars in query data.
```

Example 45 (unknown):
```unknown
INFO     Found 99.65% reference vars in query data.
```

Example 46 (unknown):
```unknown
"scanvi_label"
```

Example 47 (python):
```python
query_adata.obs["scanvi_label"] = "unlabeled"
```

Example 48 (python):
```python
query_adata.obs["scanvi_label"] = "unlabeled"
```

Example 49 (python):
```python
query_model = scvi.model.SCANVI.load_query_data(query_adata, model)
```

Example 50 (python):
```python
query_model = scvi.model.SCANVI.load_query_data(query_adata, model)
```

Example 51 (unknown):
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

Example 52 (unknown):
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

Example 53 (unknown):
```unknown
query_model.train(max_epochs=surgery_epochs, **train_kwargs_surgery)
```

Example 54 (unknown):
```unknown
query_model.train(max_epochs=surgery_epochs, **train_kwargs_surgery)
```

Example 55 (unknown):
```unknown
INFO     Training for 500 epochs.
Monitored metric elbo_train did not improve in the last 10 records. Best score: 513.520. Signaling Trainer to stop.
```

Example 56 (unknown):
```unknown
INFO     Training for 500 epochs.
Monitored metric elbo_train did not improve in the last 10 records. Best score: 513.520. Signaling Trainer to stop.
```

Example 57 (unknown):
```unknown
query_model_path = os.path.join(save_dir.name, "query_model")
query_model.save(query_model_path, overwrite=True)
```

Example 58 (unknown):
```unknown
query_model_path = os.path.join(save_dir.name, "query_model")
query_model.save(query_model_path, overwrite=True)
```

Example 59 (python):
```python
query_emb = anndata.AnnData(query_model.get_latent_representation())
query_emb.obs_names = query_adata.obs_names
```

Example 60 (python):
```python
query_emb = anndata.AnnData(query_model.get_latent_representation())
query_emb.obs_names = query_adata.obs_names
```

Example 61 (python):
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

Example 62 (python):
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

Example 63 (python):
```python
uncertainty_threshold = 0.2
for l in label_keys:
    mask = query_emb.obs[l + "_uncertainty"] > 0.2
    print(f"{l}: {sum(mask) / len(mask)} unknown")
    query_emb.obs[l + "_pred"].loc[mask] = "Unknown"
```

Example 64 (python):
```python
uncertainty_threshold = 0.2
for l in label_keys:
    mask = query_emb.obs[l + "_uncertainty"] > 0.2
    print(f"{l}: {sum(mask) / len(mask)} unknown")
    query_emb.obs[l + "_pred"].loc[mask] = "Unknown"
```

Example 65 (unknown):
```unknown
ann_level_1: 0.004479283314669653 unknown
ann_level_2: 0.007838745800671893 unknown
ann_level_3: 0.07334826427771557 unknown
ann_level_4: 0.36114221724524076 unknown
ann_level_5: 0.009518477043673012 unknown
ann_finest_level: 0.38353863381858905 unknown
```

Example 66 (unknown):
```unknown
ann_level_1: 0.004479283314669653 unknown
ann_level_2: 0.007838745800671893 unknown
ann_level_3: 0.07334826427771557 unknown
ann_level_4: 0.36114221724524076 unknown
ann_level_5: 0.009518477043673012 unknown
ann_finest_level: 0.38353863381858905 unknown
```

Example 67 (unknown):
```unknown
query_emb.obs["dataset"] = "test_dataset_delorey_regev"
```

Example 68 (unknown):
```unknown
query_emb.obs["dataset"] = "test_dataset_delorey_regev"
```

Example 69 (python):
```python
ref_emb = anndata.AnnData(X_train, obs=adata.obs)
ref_emb
```

Example 70 (python):
```python
ref_emb = anndata.AnnData(X_train, obs=adata.obs)
ref_emb
```

Example 71 (unknown):
```unknown
AnnData object with n_obs × n_vars = 584944 × 30
    obs: 'suspension_type', 'donor_id', 'is_primary_data', 'assay_ontology_term_id', 'cell_type_ontology_term_id', 'development_stage_ontology_term_id', 'disease_ontology_term_id', 'self_reported_ethnicity_ontology_term_id', 'tissue_ontology_term_id', 'organism_ontology_term_id', 'sex_ontology_term_id', 'BMI', 'age_or_mean_of_age_range', 'age_range', 'anatomical_region_ccf_score', 'ann_coarse_for_GWAS_and_modeling', 'ann_finest_level', 'ann_level_1', 'ann_level_2', 'ann_level_3', 'ann_level_4', 'ann_level_5', 'cause_of_death', 'dataset', 'entropy_dataset_leiden_3', 'entropy_original_ann_level_1_leiden_3', 'entropy_original_ann_level_2_clean_leiden_3', 'entropy_original_ann_level_3_clean_leiden_3', 'entropy_subject_ID_leiden_3', 'fresh_or_frozen', 'leiden_1', 'leiden_2', 'leiden_3', 'leiden_4', 'leiden_5', 'log10_total_counts', 'lung_condition', 'mixed_ancestry', 'n_genes_detected', 'original_ann_highest_res', 'original_ann_level_1', 'original_ann_level_2', 'original_ann_level_3', 'original_ann_level_4', 'original_ann_level_5', 'original_ann_nonharmonized', 'reannotation_type', 'reference_genome', 'sample', 'scanvi_label', 'sequencing_platform', 'size_factors', 'smoking_status', 'study', 'subject_type', 'tissue_dissociation_protocol', 'tissue_level_2', 'tissue_level_3', 'tissue_sampling_method', 'tissue_type', 'cell_type', 'assay', 'disease', 'organism', 'sex', 'tissue', 'self_reported_ethnicity', 'development_stage', 'observation_joinid', '_scvi_batch', '_scvi_labels', 'cv_cell', 'observed_lib_size'
```

Example 72 (unknown):
```unknown
AnnData object with n_obs × n_vars = 584944 × 30
    obs: 'suspension_type', 'donor_id', 'is_primary_data', 'assay_ontology_term_id', 'cell_type_ontology_term_id', 'development_stage_ontology_term_id', 'disease_ontology_term_id', 'self_reported_ethnicity_ontology_term_id', 'tissue_ontology_term_id', 'organism_ontology_term_id', 'sex_ontology_term_id', 'BMI', 'age_or_mean_of_age_range', 'age_range', 'anatomical_region_ccf_score', 'ann_coarse_for_GWAS_and_modeling', 'ann_finest_level', 'ann_level_1', 'ann_level_2', 'ann_level_3', 'ann_level_4', 'ann_level_5', 'cause_of_death', 'dataset', 'entropy_dataset_leiden_3', 'entropy_original_ann_level_1_leiden_3', 'entropy_original_ann_level_2_clean_leiden_3', 'entropy_original_ann_level_3_clean_leiden_3', 'entropy_subject_ID_leiden_3', 'fresh_or_frozen', 'leiden_1', 'leiden_2', 'leiden_3', 'leiden_4', 'leiden_5', 'log10_total_counts', 'lung_condition', 'mixed_ancestry', 'n_genes_detected', 'original_ann_highest_res', 'original_ann_level_1', 'original_ann_level_2', 'original_ann_level_3', 'original_ann_level_4', 'original_ann_level_5', 'original_ann_nonharmonized', 'reannotation_type', 'reference_genome', 'sample', 'scanvi_label', 'sequencing_platform', 'size_factors', 'smoking_status', 'study', 'subject_type', 'tissue_dissociation_protocol', 'tissue_level_2', 'tissue_level_3', 'tissue_sampling_method', 'tissue_type', 'cell_type', 'assay', 'disease', 'organism', 'sex', 'tissue', 'self_reported_ethnicity', 'development_stage', 'observation_joinid', '_scvi_batch', '_scvi_labels', 'cv_cell', 'observed_lib_size'
```

Example 73 (unknown):
```unknown
AnnData object with n_obs × n_vars = 1786 × 30
    obs: 'ann_level_1_pred', 'ann_level_1_uncertainty', 'ann_level_2_pred', 'ann_level_2_uncertainty', 'ann_level_3_pred', 'ann_level_3_uncertainty', 'ann_level_4_pred', 'ann_level_4_uncertainty', 'ann_level_5_pred', 'ann_level_5_uncertainty', 'ann_finest_level_pred', 'ann_finest_level_uncertainty', 'dataset'
```

Example 74 (unknown):
```unknown
AnnData object with n_obs × n_vars = 1786 × 30
    obs: 'ann_level_1_pred', 'ann_level_1_uncertainty', 'ann_level_2_pred', 'ann_level_2_uncertainty', 'ann_level_3_pred', 'ann_level_3_uncertainty', 'ann_level_4_pred', 'ann_level_4_uncertainty', 'ann_level_5_pred', 'ann_level_5_uncertainty', 'ann_finest_level_pred', 'ann_finest_level_uncertainty', 'dataset'
```

Example 75 (unknown):
```unknown
combined_emb = ref_emb.concatenate(query_emb)
```

Example 76 (unknown):
```unknown
combined_emb = ref_emb.concatenate(query_emb)
```

Example 77 (unknown):
```unknown
LATENT_KEY = "X_scanVI"
combined_emb.obsm[LATENT_KEY] = combined_emb.X
```

Example 78 (unknown):
```unknown
LATENT_KEY = "X_scanVI"
combined_emb.obsm[LATENT_KEY] = combined_emb.X
```

Example 79 (python):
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

Example 80 (python):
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

Example 81 (python):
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

Example 82 (python):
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

Example 83 (python):
```python
sc.pl.umap(
    combined_emb,
    color="ann_finest_level",
    ncols=1,
    size=0.5,
    frameon=False,
)
```

Example 84 (python):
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

## Model hub — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/index_hub.html

**Contents:**
- Model hub
- Model hub#
    - Using scvi-hub to download pretrained scvi-tools models
    - Using scvi-hub to upload pretrained scvi-tools models
    - Use pretrained models of scVI-hub for CELLxGENE
    - Querying the Human Lung Cell Atlas
    - Use pretrained models of scVI-hub for Tahoe100M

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

Mapping human lymph node cell types to 10X Visium with Cell2location

Using scvi-hub to download pretrained scvi-tools models

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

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

Example 3 (python):
```python
!pip install --quiet scvi-colab
!pip install --quiet cellxgene-census
!pip install --quiet pybiomart
from scvi_colab import install

install()
```

Example 4 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

ERROR: pip's dependency resolver does not currently take into account all the packages that are installed. This behaviour is the source of the following dependency conflicts.
boto3 1.35.24 requires botocore<1.36.0,>=1.35.24, but you have botocore 1.35.23 which is incompatible.
spatialdata 0.2.2 requires fsspec<=2023.6, but you have fsspec 2024.9.0 which is incompatible.
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 5 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

ERROR: pip's dependency resolver does not currently take into account all the packages that are installed. This behaviour is the source of the following dependency conflicts.
boto3 1.35.24 requires botocore<1.36.0,>=1.35.24, but you have botocore 1.35.23 which is incompatible.
spatialdata 0.2.2 requires fsspec<=2023.6, but you have fsspec 2024.9.0 which is incompatible.
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 6 (python):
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

Example 7 (python):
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

Example 15 (python):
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

Example 16 (python):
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

Example 17 (python):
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

Example 18 (python):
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

Example 19 (python):
```python
(AnnData object with n_obs × n_vars = 117463 × 8000
     obs: 'soma_joinid', 'dataset_id', 'assay', 'assay_ontology_term_id', 'cell_type', 'cell_type_ontology_term_id', 'development_stage', 'development_stage_ontology_term_id', 'disease', 'disease_ontology_term_id', 'donor_id', 'is_primary_data', 'self_reported_ethnicity', 'self_reported_ethnicity_ontology_term_id', 'sex', 'sex_ontology_term_id', 'suspension_type', 'tissue', 'tissue_ontology_term_id', 'tissue_general', 'tissue_general_ontology_term_id', 'raw_sum', 'nnz', 'raw_mean_nnz', 'raw_variance_nnz', 'n_measured_vars', 'batch', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size'
     var: 'soma_joinid', 'feature_name', 'feature_length', 'nnz', 'n_measured_obs'
     uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
     obsm: '_scvi_latent_qzm', '_scvi_latent_qzv',
 )
```

Example 20 (python):
```python
(AnnData object with n_obs × n_vars = 117463 × 8000
     obs: 'soma_joinid', 'dataset_id', 'assay', 'assay_ontology_term_id', 'cell_type', 'cell_type_ontology_term_id', 'development_stage', 'development_stage_ontology_term_id', 'disease', 'disease_ontology_term_id', 'donor_id', 'is_primary_data', 'self_reported_ethnicity', 'self_reported_ethnicity_ontology_term_id', 'sex', 'sex_ontology_term_id', 'suspension_type', 'tissue', 'tissue_ontology_term_id', 'tissue_general', 'tissue_general_ontology_term_id', 'raw_sum', 'nnz', 'raw_mean_nnz', 'raw_variance_nnz', 'n_measured_vars', 'batch', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size'
     var: 'soma_joinid', 'feature_name', 'feature_length', 'nnz', 'n_measured_obs'
     uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
     obsm: '_scvi_latent_qzm', '_scvi_latent_qzv',
 )
```

Example 21 (python):
```python
del adata.uns["_scvi_adata_minify_type"]
model.load_model(adata=adata[adata.obs["is_primary_data"]].copy())
census_model = model.model
```

Example 22 (python):
```python
del adata.uns["_scvi_adata_minify_type"]
model.load_model(adata=adata[adata.obs["is_primary_data"]].copy())
census_model = model.model
```

Example 23 (unknown):
```unknown
INFO     Loading model...
INFO     File /tmp/tmp3gyd_s7l/model.pt already downloaded
```

Example 24 (unknown):
```unknown
INFO     Loading model...
INFO     File /tmp/tmp3gyd_s7l/model.pt already downloaded
```

Example 25 (python):
```python
census_model_all = scvi.model.SCVI.load_query_data(adata, census_model)
```

Example 26 (python):
```python
census_model_all = scvi.model.SCVI.load_query_data(adata, census_model)
```

Example 27 (python):
```python
adata.obs["is_primary_data"].value_counts()
```

Example 28 (python):
```python
adata.obs["is_primary_data"].value_counts()
```

Example 29 (unknown):
```unknown
is_primary_data
False    67707
True     49756
Name: count, dtype: int64
```

Example 30 (unknown):
```unknown
is_primary_data
False    67707
True     49756
Name: count, dtype: int64
```

Example 31 (python):
```python
census_model.adata, census_model_all.adata
```

Example 32 (python):
```python
census_model.adata, census_model_all.adata
```

Example 33 (unknown):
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

Example 34 (unknown):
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

Example 35 (python):
```python
census_model.minify_adata(
    use_latent_qzm_key="_scvi_latent_qzm", use_latent_qzv_key="_scvi_latent_qzv"
)
```

Example 36 (python):
```python
census_model.minify_adata(
    use_latent_qzm_key="_scvi_latent_qzm", use_latent_qzv_key="_scvi_latent_qzv"
)
```

Example 37 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
INFO     Generating sequential column names
INFO     Generating sequential column names
```

Example 38 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
INFO     Generating sequential column names
INFO     Generating sequential column names
```

Example 39 (python):
```python
sc.pp.neighbors(census_model.adata, n_neighbors=20, use_rep="_scvi_latent_qzm")
sc.tl.umap(census_model.adata)
sc.pl.umap(census_model.adata, color=["tissue", "cell_type", "assay", "disease"], ncols=1)
```

Example 40 (python):
```python
sc.pp.neighbors(census_model.adata, n_neighbors=20, use_rep="_scvi_latent_qzm")
sc.tl.umap(census_model.adata)
sc.pl.umap(census_model.adata, color=["tissue", "cell_type", "assay", "disease"], ncols=1)
```

Example 41 (python):
```python
# let's take a look at abundances of different cell types
print(
    census_model.adata.obs["cell_type"].value_counts(),
    "\n\n\n\n",
    census_model.adata.obs["tissue"].value_counts(),
)
```

Example 42 (python):
```python
# let's take a look at abundances of different cell types
print(
    census_model.adata.obs["cell_type"].value_counts(),
    "\n\n\n\n",
    census_model.adata.obs["tissue"].value_counts(),
)
```

Example 43 (unknown):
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

Example 44 (unknown):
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

Example 45 (python):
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

Example 46 (python):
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

Example 47 (python):
```python
11547 cells from tissue spinal cord
9161 cells of type cervical spinal cord white matter
```

Example 48 (python):
```python
11547 cells from tissue spinal cord
9161 cells of type cervical spinal cord white matter
```

Example 49 (unknown):
```unknown
de_change = census_model.differential_expression(idx1=cell_idx1, idx2=cell_idx2, all_stats=False)
```

Example 50 (unknown):
```unknown
de_change = census_model.differential_expression(idx1=cell_idx1, idx2=cell_idx2, all_stats=False)
```

Example 51 (unknown):
```unknown
differential_expression
```

Example 52 (python):
```python
de_change["log10_pscore"] = np.log10(de_change["proba_not_de"] + 1e-6)
de_change = de_change.join(census_model.adata.var, how="inner")
de_change = de_change.loc[np.max(de_change[["scale1", "scale2"]], axis=1) > 1e-4]
de_change["feature_id"] = de_change.index
de_change.index = de_change["feature_name"]
de_change.head(20)
```

Example 53 (python):
```python
de_change["log10_pscore"] = np.log10(de_change["proba_not_de"] + 1e-6)
de_change = de_change.join(census_model.adata.var, how="inner")
de_change = de_change.loc[np.max(de_change[["scale1", "scale2"]], axis=1) > 1e-4]
de_change["feature_id"] = de_change.index
de_change.index = de_change["feature_name"]
de_change.head(20)
```

Example 54 (python):
```python
gene_annotations = sc.queries.biomart_annotations(
    org="hsapiens",
    attrs=["ensembl_gene_id", "gene_biotype"],
)
```

Example 55 (python):
```python
gene_annotations = sc.queries.biomart_annotations(
    org="hsapiens",
    attrs=["ensembl_gene_id", "gene_biotype"],
)
```

Example 56 (unknown):
```unknown
gene_annotations.index = gene_annotations["ensembl_gene_id"]
gene_annotation_dict = gene_annotations["gene_biotype"].to_dict()
de_change["Biotype"] = [
    gene_annotation_dict.pop(i, "Unannotated") for i in de_change["feature_id"]
]
de_change["Biotype"].value_counts()
```

Example 57 (unknown):
```unknown
gene_annotations.index = gene_annotations["ensembl_gene_id"]
gene_annotation_dict = gene_annotations["gene_biotype"].to_dict()
de_change["Biotype"] = [
    gene_annotation_dict.pop(i, "Unannotated") for i in de_change["feature_id"]
]
de_change["Biotype"].value_counts()
```

Example 58 (unknown):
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

Example 59 (unknown):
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

Example 60 (unknown):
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

Example 61 (unknown):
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

Example 62 (unknown):
```unknown
upregulated_genes = de_change.loc[
    de_change["lfc_median"] > 0, ["feature_id", "feature_name"]
].head(4)
```

Example 63 (unknown):
```unknown
upregulated_genes = de_change.loc[
    de_change["lfc_median"] > 0, ["feature_id", "feature_name"]
].head(4)
```

Example 64 (python):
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

Example 65 (python):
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

Example 66 (python):
```python
# here we do a 1-vs-all DE test, which compares each cell type with all others
# this returns the concatenation of all 1 vs all results, contained in a DataFrame
change_per_cluster_de = census_model.differential_expression(
    adata=census_model.adata[census_model.adata.obs["assay"] == "10x 3' v3"],
    groupby="cell_type",
    all_stats=False,
)
```

Example 67 (python):
```python
# here we do a 1-vs-all DE test, which compares each cell type with all others
# this returns the concatenation of all 1 vs all results, contained in a DataFrame
change_per_cluster_de = census_model.differential_expression(
    adata=census_model.adata[census_model.adata.obs["assay"] == "10x 3' v3"],
    groupby="cell_type",
    all_stats=False,
)
```

Example 68 (unknown):
```unknown
INFO     Received view of anndata, making copy.
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 69 (unknown):
```unknown
INFO     Received view of anndata, making copy.
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 70 (python):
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

Example 71 (python):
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

Example 72 (python):
```python
change_per_cluster_de = change_per_cluster_de.join(census_model.adata.var, how="inner")
change_per_cluster_de = change_per_cluster_de[
    change_per_cluster_de[["scale1", "scale2"]].max(axis=1) > 1e-4
]
change_per_cluster_de.head(20)
```

Example 73 (python):
```python
change_per_cluster_de = change_per_cluster_de.join(census_model.adata.var, how="inner")
change_per_cluster_de = change_per_cluster_de[
    change_per_cluster_de[["scale1", "scale2"]].max(axis=1) > 1e-4
]
change_per_cluster_de.head(20)
```

Example 74 (python):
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

Example 75 (python):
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

Example 76 (unknown):
```unknown
census = cellxgene_census.open_soma(census_version="2023-12-15")
```

Example 77 (unknown):
```unknown
census = cellxgene_census.open_soma(census_version="2023-12-15")
```

Example 78 (python):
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

Example 79 (python):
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

Example 80 (python):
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

Example 81 (python):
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

Example 82 (unknown):
```unknown
[2024-09-22 12:28:20.596] [tiledbsoma] [Process: 154] [Thread: 2320] [warning] [TileDB-SOMA::ManagedQuery] [obs] Invalid column selected: observation_joinid
```

Example 83 (unknown):
```unknown
[2024-09-22 12:28:20.596] [tiledbsoma] [Process: 154] [Thread: 2320] [warning] [TileDB-SOMA::ManagedQuery] [obs] Invalid column selected: observation_joinid
```

Example 84 (python):
```python
adata.var.index = adata.var["feature_id"]
```

Example 85 (python):
```python
adata.var.index = adata.var["feature_id"]
```

Example 86 (python):
```python
np.all(
    adata.obs["dataset_id"].values
    == census_model.adata.obs.loc[census_model.adata.obs["assay"] == "10x 3' v3", "dataset_id"]
)
```

Example 87 (python):
```python
np.all(
    adata.obs["dataset_id"].values
    == census_model.adata.obs.loc[census_model.adata.obs["assay"] == "10x 3' v3", "dataset_id"]
)
```

Example 88 (python):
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

Example 89 (python):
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

Example 3 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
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
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 9 (unknown):
```unknown
tahoe_hubmodel = scvi.hub.HubModel.pull_from_huggingface_hub(
    repo_name="vevotx/Tahoe-100M-SCVI-v1", cache_dir="."
)
```

Example 10 (unknown):
```unknown
tahoe_hubmodel = scvi.hub.HubModel.pull_from_huggingface_hub(
    repo_name="vevotx/Tahoe-100M-SCVI-v1", cache_dir="."
)
```

Example 11 (unknown):
```unknown
# This will be a bit long to scroll, but has all the info
# tahoe_hubmodel
```

Example 12 (unknown):
```unknown
# This will be a bit long to scroll, but has all the info
# tahoe_hubmodel
```

Example 13 (unknown):
```unknown
tahoe = tahoe_hubmodel.model
tahoe
```

Example 14 (unknown):
```unknown
tahoe = tahoe_hubmodel.model
tahoe
```

Example 15 (unknown):
```unknown
INFO     Loading model...                                                                                          
INFO     File ./models--vevotx--Tahoe-100M-SCVI-v1/snapshots/b5283a73fbbed812a95264ace360da538b20af89/model.pt     
         already downloaded
```

Example 16 (unknown):
```unknown
INFO     Loading model...                                                                                          
INFO     File ./models--vevotx--Tahoe-100M-SCVI-v1/snapshots/b5283a73fbbed812a95264ace360da538b20af89/model.pt     
         already downloaded
```

Example 17 (python):
```python
SCVI model with the following parameters: 
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: nb, 
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: True
```

Example 18 (python):
```python
tahoe.adata
```

Example 19 (python):
```python
tahoe.adata
```

Example 20 (python):
```python
AnnData object with n_obs × n_vars = 95624334 × 62710
    obs: 'sample', 'species', 'gene_count', 'tscp_count', 'mread_count', 'bc1_wind', 'bc2_wind', 'bc3_wind', 'bc1_well', 'bc2_well', 'bc3_well', 'id', 'drugname_drugconc', 'drug', 'INT_ID', 'NUM.SNPS', 'NUM.READS', 'demuxlet_call', 'BEST.LLK', 'NEXT.LLK', 'DIFF.LLK.BEST.NEXT', 'BEST.POSTERIOR', 'SNG.POSTERIOR', 'SNG.BEST.LLK', 'SNG.NEXT.LLK', 'SNG.ONLY.POSTERIOR', 'DBL.BEST.LLK', 'DIFF.LLK.SNG.DBL', 'sublibrary', 'BARCODE', 'pcnt_mito', 'S_score', 'G2M_score', 'phase', 'pass_filter', 'dataset', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size', 'plate', 'Cell_Name_Vevo', 'Cell_ID_Cellosaur', 'observed_lib_size'
    var: 'gene_id', 'genome', 'SUB_LIB_ID'
    uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
    obsm: 'X_latent_qzm', 'X_latent_qzv', 'scvi_latent_qzm', 'scvi_latent_qzv'
    layers: 'counts'
```

Example 21 (python):
```python
AnnData object with n_obs × n_vars = 95624334 × 62710
    obs: 'sample', 'species', 'gene_count', 'tscp_count', 'mread_count', 'bc1_wind', 'bc2_wind', 'bc3_wind', 'bc1_well', 'bc2_well', 'bc3_well', 'id', 'drugname_drugconc', 'drug', 'INT_ID', 'NUM.SNPS', 'NUM.READS', 'demuxlet_call', 'BEST.LLK', 'NEXT.LLK', 'DIFF.LLK.BEST.NEXT', 'BEST.POSTERIOR', 'SNG.POSTERIOR', 'SNG.BEST.LLK', 'SNG.NEXT.LLK', 'SNG.ONLY.POSTERIOR', 'DBL.BEST.LLK', 'DIFF.LLK.SNG.DBL', 'sublibrary', 'BARCODE', 'pcnt_mito', 'S_score', 'G2M_score', 'phase', 'pass_filter', 'dataset', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size', 'plate', 'Cell_Name_Vevo', 'Cell_ID_Cellosaur', 'observed_lib_size'
    var: 'gene_id', 'genome', 'SUB_LIB_ID'
    uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
    obsm: 'X_latent_qzm', 'X_latent_qzv', 'scvi_latent_qzm', 'scvi_latent_qzv'
    layers: 'counts'
```

Example 22 (unknown):
```unknown
tahoe.view_anndata_setup()
```

Example 23 (unknown):
```unknown
tahoe.view_anndata_setup()
```

Example 24 (unknown):
```unknown
Anndata setup with scvi-tools version 1.3.2.
```

Example 25 (unknown):
```unknown
Setup via `SCVI.setup_anndata` with arguments:
```

Example 26 (unknown):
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

Example 27 (unknown):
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

Example 28 (python):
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

Example 29 (python):
```python
batch State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃     Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_batch'] │     0      │          0          │
└──────────────────────────┴────────────┴─────────────────────┘
```

Example 30 (python):
```python
labels State Registry                      
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃      Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_labels'] │     0      │          0          │
└───────────────────────────┴────────────┴─────────────────────┘
```

Example 31 (python):
```python
# from pprint import pprint
# pprint(tahoe.registry)
```

Example 32 (python):
```python
# from pprint import pprint
# pprint(tahoe.registry)
```

Example 33 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
latent = tahoe.get_latent_representation()
tahoe.adata.obsm[SCVI_LATENT_KEY] = latent
latent.shape
```

Example 34 (python):
```python
SCVI_LATENT_KEY = "X_scVI"
latent = tahoe.get_latent_representation()
tahoe.adata.obsm[SCVI_LATENT_KEY] = latent
latent.shape
```

Example 35 (unknown):
```unknown
(95624334, 10)
```

Example 36 (unknown):
```unknown
(95624334, 10)
```

Example 37 (python):
```python
# we visualize a subset of the results to avoid meaningless overplotting.
subset_adata = tahoe.adata[np.random.randint(0, tahoe.adata.shape[0], (1_000_000,))]
subset_adata
```

Example 38 (python):
```python
# we visualize a subset of the results to avoid meaningless overplotting.
subset_adata = tahoe.adata[np.random.randint(0, tahoe.adata.shape[0], (1_000_000,))]
subset_adata
```

Example 39 (python):
```python
View of AnnData object with n_obs × n_vars = 1000000 × 62710
    obs: 'sample', 'species', 'gene_count', 'tscp_count', 'mread_count', 'bc1_wind', 'bc2_wind', 'bc3_wind', 'bc1_well', 'bc2_well', 'bc3_well', 'id', 'drugname_drugconc', 'drug', 'INT_ID', 'NUM.SNPS', 'NUM.READS', 'demuxlet_call', 'BEST.LLK', 'NEXT.LLK', 'DIFF.LLK.BEST.NEXT', 'BEST.POSTERIOR', 'SNG.POSTERIOR', 'SNG.BEST.LLK', 'SNG.NEXT.LLK', 'SNG.ONLY.POSTERIOR', 'DBL.BEST.LLK', 'DIFF.LLK.SNG.DBL', 'sublibrary', 'BARCODE', 'pcnt_mito', 'S_score', 'G2M_score', 'phase', 'pass_filter', 'dataset', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size', 'plate', 'Cell_Name_Vevo', 'Cell_ID_Cellosaur', 'observed_lib_size'
    var: 'gene_id', 'genome', 'SUB_LIB_ID'
    uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
    obsm: 'X_latent_qzm', 'X_latent_qzv', 'scvi_latent_qzm', 'scvi_latent_qzv', 'X_scVI'
    layers: 'counts'
```

Example 40 (python):
```python
View of AnnData object with n_obs × n_vars = 1000000 × 62710
    obs: 'sample', 'species', 'gene_count', 'tscp_count', 'mread_count', 'bc1_wind', 'bc2_wind', 'bc3_wind', 'bc1_well', 'bc2_well', 'bc3_well', 'id', 'drugname_drugconc', 'drug', 'INT_ID', 'NUM.SNPS', 'NUM.READS', 'demuxlet_call', 'BEST.LLK', 'NEXT.LLK', 'DIFF.LLK.BEST.NEXT', 'BEST.POSTERIOR', 'SNG.POSTERIOR', 'SNG.BEST.LLK', 'SNG.NEXT.LLK', 'SNG.ONLY.POSTERIOR', 'DBL.BEST.LLK', 'DIFF.LLK.SNG.DBL', 'sublibrary', 'BARCODE', 'pcnt_mito', 'S_score', 'G2M_score', 'phase', 'pass_filter', 'dataset', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size', 'plate', 'Cell_Name_Vevo', 'Cell_ID_Cellosaur', 'observed_lib_size'
    var: 'gene_id', 'genome', 'SUB_LIB_ID'
    uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
    obsm: 'X_latent_qzm', 'X_latent_qzv', 'scvi_latent_qzm', 'scvi_latent_qzv', 'X_scVI'
    layers: 'counts'
```

Example 41 (python):
```python
subset_adata.X.shape
```

Example 42 (python):
```python
subset_adata.X.shape
```

Example 43 (unknown):
```unknown
(1000000, 62710)
```

Example 44 (unknown):
```unknown
(1000000, 62710)
```

Example 45 (python):
```python
import gc

gc.collect()
```

Example 46 (python):
```python
import gc

gc.collect()
```

Example 47 (python):
```python
tahoe.adata.obs.head()
```

Example 48 (python):
```python
tahoe.adata.obs.head()
```

Example 49 (python):
```python
# confuison table of plates and cell type (they are spread evently)
pd.crosstab(subset_adata.obs.plate, subset_adata.obs.Cell_ID_Cellosaur)
```

Example 50 (python):
```python
# confuison table of plates and cell type (they are spread evently)
pd.crosstab(subset_adata.obs.plate, subset_adata.obs.Cell_ID_Cellosaur)
```

Example 51 (python):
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

Example 52 (python):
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

Example 53 (unknown):
```unknown
Text(0, 0.5, 'drug')
```

Example 54 (unknown):
```unknown
Text(0, 0.5, 'drug')
```

Example 55 (unknown):
```unknown
gc.collect()
```

Example 56 (unknown):
```unknown
gc.collect()
```

Example 57 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(subset_adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(subset_adata, min_dist=0.3)
```

Example 58 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(subset_adata, use_rep=SCVI_LATENT_KEY)
sc.tl.umap(subset_adata, min_dist=0.3)
```

Example 59 (python):
```python
# because we have so many drugs, we wont plot the umap here
# sc.pl.umap(
#    subset_adata,
#    color=["drug"],
#    frameon=False,
# )
```

Example 60 (python):
```python
# because we have so many drugs, we wont plot the umap here
# sc.pl.umap(
#    subset_adata,
#    color=["drug"],
#    frameon=False,
# )
```

Example 61 (python):
```python
sc.pl.umap(
    subset_adata,
    color=["plate", "Cell_ID_Cellosaur"],
    ncols=2,
    frameon=False,
)
```

Example 62 (python):
```python
sc.pl.umap(
    subset_adata,
    color=["plate", "Cell_ID_Cellosaur"],
    ncols=2,
    frameon=False,
)
```

Example 63 (python):
```python
subset_adata2 = subset_adata[np.random.randint(0, subset_adata.shape[0], (100_000,))]
subset_adata2
```

Example 64 (python):
```python
subset_adata2 = subset_adata[np.random.randint(0, subset_adata.shape[0], (100_000,))]
subset_adata2
```

Example 65 (python):
```python
View of AnnData object with n_obs × n_vars = 100000 × 62710
    obs: 'sample', 'species', 'gene_count', 'tscp_count', 'mread_count', 'bc1_wind', 'bc2_wind', 'bc3_wind', 'bc1_well', 'bc2_well', 'bc3_well', 'id', 'drugname_drugconc', 'drug', 'INT_ID', 'NUM.SNPS', 'NUM.READS', 'demuxlet_call', 'BEST.LLK', 'NEXT.LLK', 'DIFF.LLK.BEST.NEXT', 'BEST.POSTERIOR', 'SNG.POSTERIOR', 'SNG.BEST.LLK', 'SNG.NEXT.LLK', 'SNG.ONLY.POSTERIOR', 'DBL.BEST.LLK', 'DIFF.LLK.SNG.DBL', 'sublibrary', 'BARCODE', 'pcnt_mito', 'S_score', 'G2M_score', 'phase', 'pass_filter', 'dataset', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size', 'plate', 'Cell_Name_Vevo', 'Cell_ID_Cellosaur', 'observed_lib_size'
    var: 'gene_id', 'genome', 'SUB_LIB_ID'
    uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid', 'neighbors', 'umap', 'plate_colors', 'Cell_ID_Cellosaur_colors'
    obsm: 'X_latent_qzm', 'X_latent_qzv', 'scvi_latent_qzm', 'scvi_latent_qzv', 'X_scVI', 'X_umap'
    layers: 'counts'
    obsp: 'distances', 'connectivities'
```

Example 66 (python):
```python
View of AnnData object with n_obs × n_vars = 100000 × 62710
    obs: 'sample', 'species', 'gene_count', 'tscp_count', 'mread_count', 'bc1_wind', 'bc2_wind', 'bc3_wind', 'bc1_well', 'bc2_well', 'bc3_well', 'id', 'drugname_drugconc', 'drug', 'INT_ID', 'NUM.SNPS', 'NUM.READS', 'demuxlet_call', 'BEST.LLK', 'NEXT.LLK', 'DIFF.LLK.BEST.NEXT', 'BEST.POSTERIOR', 'SNG.POSTERIOR', 'SNG.BEST.LLK', 'SNG.NEXT.LLK', 'SNG.ONLY.POSTERIOR', 'DBL.BEST.LLK', 'DIFF.LLK.SNG.DBL', 'sublibrary', 'BARCODE', 'pcnt_mito', 'S_score', 'G2M_score', 'phase', 'pass_filter', 'dataset', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size', 'plate', 'Cell_Name_Vevo', 'Cell_ID_Cellosaur', 'observed_lib_size'
    var: 'gene_id', 'genome', 'SUB_LIB_ID'
    uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid', 'neighbors', 'umap', 'plate_colors', 'Cell_ID_Cellosaur_colors'
    obsm: 'X_latent_qzm', 'X_latent_qzv', 'scvi_latent_qzm', 'scvi_latent_qzv', 'X_scVI', 'X_umap'
    layers: 'counts'
    obsp: 'distances', 'connectivities'
```

Example 67 (python):
```python
# run PCA then generate UMAP plots (here no results will be shown as no raw data exists)
sc.tl.pca(subset_adata2)
sc.pp.neighbors(subset_adata2, n_pcs=50, n_neighbors=50)
sc.tl.umap(subset_adata2, min_dist=0.1)
```

Example 68 (python):
```python
# run PCA then generate UMAP plots (here no results will be shown as no raw data exists)
sc.tl.pca(subset_adata2)
sc.pp.neighbors(subset_adata2, n_pcs=50, n_neighbors=50)
sc.tl.umap(subset_adata2, min_dist=0.1)
```

Example 69 (python):
```python
# sc.pl.umap(
#    subset_adata2,
#    color=["plate", "Cell_ID_Cellosaur"],
#    frameon=False,
# )
```

Example 70 (python):
```python
# sc.pl.umap(
#    subset_adata2,
#    color=["plate", "Cell_ID_Cellosaur"],
#    frameon=False,
# )
```

Example 71 (python):
```python
# neighbors were already computed using scVI
SCVI_CLUSTERS_KEY = "leiden_scVI"
sc.tl.leiden(subset_adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)
```

Example 72 (python):
```python
# neighbors were already computed using scVI
SCVI_CLUSTERS_KEY = "leiden_scVI"
sc.tl.leiden(subset_adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)
```

Example 73 (python):
```python
sc.pl.umap(
    subset_adata,
    color=[SCVI_CLUSTERS_KEY],
    frameon=False,
)
```

Example 74 (python):
```python
sc.pl.umap(
    subset_adata,
    color=[SCVI_CLUSTERS_KEY],
    frameon=False,
)
```

Example 75 (python):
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

Example 76 (python):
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

Example 77 (unknown):
```unknown
Text(0, 0.5, 'leiden_scVI')
```

Example 78 (unknown):
```unknown
Text(0, 0.5, 'leiden_scVI')
```

Example 79 (unknown):
```unknown
gc.collect()
```

Example 80 (unknown):
```unknown
gc.collect()
```

Example 81 (unknown):
```unknown
tahoe.save("tahoe_tmp", save_anndata=True, overwrite=True)
```

Example 82 (unknown):
```unknown
tahoe.save("tahoe_tmp", save_anndata=True, overwrite=True)
```

Example 83 (python):
```python
tahoe_loaded = scvi.model.SCVI.load("tahoe_tmp", adata=tahoe.adata)
```

Example 84 (python):
```python
tahoe_loaded = scvi.model.SCVI.load("tahoe_tmp", adata=tahoe.adata)
```

Example 85 (unknown):
```unknown
INFO     File tahoe_tmp/model.pt already downloaded
```

Example 86 (unknown):
```unknown
INFO     File tahoe_tmp/model.pt already downloaded
```

Example 87 (python):
```python
tahoe_loaded.minify_adata(minified_data_type="latent_posterior_parameters_with_counts")
```

Example 88 (python):
```python
tahoe_loaded.minify_adata(minified_data_type="latent_posterior_parameters_with_counts")
```

Example 89 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup                             
INFO     Generating sequential column names                                                                        
INFO     Generating sequential column names
```

Example 90 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup                             
INFO     Generating sequential column names                                                                        
INFO     Generating sequential column names
```

Example 91 (unknown):
```unknown
# predict on drug?
tahoe_scanvi = scvi.model.SCANVI.from_scvi_model(
    tahoe_loaded,
    unlabeled_category="Unknown",
    labels_key="drug",
)
```

Example 92 (unknown):
```unknown
# predict on drug?
tahoe_scanvi = scvi.model.SCANVI.from_scvi_model(
    tahoe_loaded,
    unlabeled_category="Unknown",
    labels_key="drug",
)
```

Example 93 (python):
```python
tahoe_loaded.adata.X
```

Example 94 (python):
```python
tahoe_loaded.adata.X
```

Example 95 (unknown):
```unknown
<Compressed Sparse Row sparse matrix of dtype 'float64'
	with 0 stored elements and shape (95624334, 62710)>
```

Example 96 (unknown):
```unknown
<Compressed Sparse Row sparse matrix of dtype 'float64'
	with 0 stored elements and shape (95624334, 62710)>
```

Example 97 (unknown):
```unknown
# tahoe_scanvi.train(max_epochs=5,batch_size=64) #this fails in the workstation
```

Example 98 (unknown):
```unknown
# tahoe_scanvi.train(max_epochs=5,batch_size=64) #this fails in the workstation
```

Example 99 (python):
```python
predictions = tahoe_scanvi.predict(subset_adata)
subset_adata.obs["predictions_scanvi"] = predictions
# predictions
```

Example 100 (python):
```python
predictions = tahoe_scanvi.predict(subset_adata)
subset_adata.obs["predictions_scanvi"] = predictions
# predictions
```

Example 101 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 102 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 103 (python):
```python
df = subset_adata.obs.groupby(["drug", "predictions_scanvi"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
```

Example 104 (python):
```python
df = subset_adata.obs.groupby(["drug", "predictions_scanvi"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
```

Example 105 (python):
```python
print("The overall Accuracy is:", np.round(np.trace(norm_df), 2))
```

Example 106 (python):
```python
print("The overall Accuracy is:", np.round(np.trace(norm_df), 2))
```

Example 107 (unknown):
```unknown
The overall Accuracy is: 0.63
```

Example 108 (unknown):
```unknown
The overall Accuracy is: 0.63
```

Example 109 (python):
```python
SCANVI_LATENT_KEY = "X_scanVI"
# latent_scanvi = tahoe_scanvi.get_latent_representation(subset_adata2)
# subset_adata2.obsm[SCANVI_LATENT_KEY] = latent_scanvi
```

Example 110 (python):
```python
SCANVI_LATENT_KEY = "X_scanVI"
# latent_scanvi = tahoe_scanvi.get_latent_representation(subset_adata2)
# subset_adata2.obsm[SCANVI_LATENT_KEY] = latent_scanvi
```

Example 111 (python):
```python
# use scVI latent space for UMAP generation
# sc.pp.neighbors(subset_adata2, use_rep=SCANVI_LATENT_KEY)
# sc.tl.umap(subset_adata2, min_dist=0.3)
```

Example 112 (python):
```python
# use scVI latent space for UMAP generation
# sc.pp.neighbors(subset_adata2, use_rep=SCANVI_LATENT_KEY)
# sc.tl.umap(subset_adata2, min_dist=0.3)
```

Example 113 (python):
```python
# sc.pl.umap(
#    subset_adata2,
#    color=["plate", "Cell_ID_Cellosaur"],
#    ncols=2,
#    frameon=False,
# )
```

Example 114 (python):
```python
# sc.pl.umap(
#    subset_adata2,
#    color=["plate", "Cell_ID_Cellosaur"],
#    ncols=2,
#    frameon=False,
# )
```

Example 115 (python):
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

Example 116 (python):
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

Example 117 (unknown):
```unknown
INFO     50 clusters consist of a single batch or are too small. Skip.
INFO     50 clusters consist of a single batch or are too small. Skip.
```

Example 118 (unknown):
```unknown
INFO     50 clusters consist of a single batch or are too small. Skip.
INFO     50 clusters consist of a single batch or are too small. Skip.
```

Example 119 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 120 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 121 (unknown):
```unknown
<plottable.table.Table at 0x7f036c17d670>
```

Example 122 (unknown):
```unknown
<plottable.table.Table at 0x7f036c17d670>
```

Example 123 (python):
```python
tahoe.adata.obs["drug"].value_counts().head()
```

Example 124 (python):
```python
tahoe.adata.obs["drug"].value_counts().head()
```

Example 125 (unknown):
```unknown
drug
DMSO_TF                    2205786
Adagrasib                  1433284
Afatinib                    696323
Almonertinib (mesylate)     592031
Cytarabine                  551715
Name: count, dtype: int64
```

Example 126 (unknown):
```unknown
drug
DMSO_TF                    2205786
Adagrasib                  1433284
Afatinib                    696323
Almonertinib (mesylate)     592031
Cytarabine                  551715
Name: count, dtype: int64
```

Example 127 (python):
```python
tahoe.adata.obs["Cell_ID_Cellosaur"].value_counts().head()
```

Example 128 (python):
```python
tahoe.adata.obs["Cell_ID_Cellosaur"].value_counts().head()
```

Example 129 (unknown):
```unknown
Cell_ID_Cellosaur
CVCL_0546    6040371
CVCL_0459    5736238
CVCL_0480    4089586
CVCL_1285    3307302
CVCL_0399    3013246
Name: count, dtype: int64
```

Example 130 (unknown):
```unknown
Cell_ID_Cellosaur
CVCL_0546    6040371
CVCL_0459    5736238
CVCL_0480    4089586
CVCL_1285    3307302
CVCL_0399    3013246
Name: count, dtype: int64
```

Example 131 (python):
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

Example 132 (python):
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

Example 133 (python):
```python
17297 cells from drug Harringtonine
126345 cells of drug DMSO_TF
```

Example 134 (python):
```python
17297 cells from drug Harringtonine
126345 cells of drug DMSO_TF
```

Example 135 (unknown):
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

Example 136 (unknown):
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

Example 137 (python):
```python
de_change["log10_pscore"] = np.log10(de_change["proba_not_de"] + 1e-6)
de_change = de_change.join(tahoe.adata.var, how="inner")
de_change = de_change.loc[np.max(de_change[["scale1", "scale2"]], axis=1) > 1e-4]
de_change.head()
```

Example 138 (python):
```python
de_change["log10_pscore"] = np.log10(de_change["proba_not_de"] + 1e-6)
de_change = de_change.join(tahoe.adata.var, how="inner")
de_change = de_change.loc[np.max(de_change[["scale1", "scale2"]], axis=1) > 1e-4]
de_change.head()
```

Example 139 (python):
```python
gene_annotations = sc.queries.biomart_annotations(
    org="hsapiens",
    attrs=["ensembl_gene_id", "gene_biotype"],
)
```

Example 140 (python):
```python
gene_annotations = sc.queries.biomart_annotations(
    org="hsapiens",
    attrs=["ensembl_gene_id", "gene_biotype"],
)
```

Example 141 (unknown):
```unknown
gene_annotations.index = gene_annotations["ensembl_gene_id"]
gene_annotation_dict = gene_annotations["gene_biotype"].to_dict()
```

Example 142 (unknown):
```unknown
gene_annotations.index = gene_annotations["ensembl_gene_id"]
gene_annotation_dict = gene_annotations["gene_biotype"].to_dict()
```

Example 143 (unknown):
```unknown
# gene_annotations.head()
```

Example 144 (unknown):
```unknown
# gene_annotations.head()
```

Example 145 (unknown):
```unknown
de_change["Biotype"] = [gene_annotation_dict.pop(i, "Unannotated") for i in de_change["gene_id"]]
de_change["Biotype"].value_counts()
```

Example 146 (unknown):
```unknown
de_change["Biotype"] = [gene_annotation_dict.pop(i, "Unannotated") for i in de_change["gene_id"]]
de_change["Biotype"].value_counts()
```

Example 147 (unknown):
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

Example 148 (unknown):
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

Example 149 (python):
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

Example 150 (python):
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

Example 151 (unknown):
```unknown
upregulated_genes = de_change.loc[de_change["lfc_median"] > 0, ["gene_id"]].head(4)
```

Example 152 (unknown):
```unknown
upregulated_genes = de_change.loc[de_change["lfc_median"] > 0, ["gene_id"]].head(4)
```

Example 153 (unknown):
```unknown
upregulated_genes
```

Example 154 (unknown):
```unknown
upregulated_genes
```

Example 155 (unknown):
```unknown
upregulated_genes.index
```

Example 156 (unknown):
```unknown
upregulated_genes.index
```

Example 157 (unknown):
```unknown
Index(['CXCL3', 'KLF10', 'PIM3', 'NFKBIB'], dtype='object', name='gene_name')
```

Example 158 (unknown):
```unknown
Index(['CXCL3', 'KLF10', 'PIM3', 'NFKBIB'], dtype='object', name='gene_name')
```

Example 159 (python):
```python
# get the generated expression from the minified model (will take very long time)
# tahoe.adata[:, upregulated_genes.index] = tahoe.get_normalized_expression(
#    gene_list=list(upregulated_genes.index), n_samples=10
# )
```

Example 160 (python):
```python
# get the generated expression from the minified model (will take very long time)
# tahoe.adata[:, upregulated_genes.index] = tahoe.get_normalized_expression(
#    gene_list=list(upregulated_genes.index), n_samples=10
# )
```

---
