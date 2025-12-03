# Scvitools-Docs-Truly-Complete - Core Api Hub

**Pages:** 3

---

## scvi.hub.HubMetadata — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.hub.HubMetadata.html

**Contents:**
- scvi.hub.HubMetadata
- Contents
- scvi.hub.HubMetadata#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Encapsulates the required metadata for scvi-tools hub models.

scvi_version (str) – The version of scvi-tools that the model was trained with.

anndata_version (str) – The version of anndata used during model training.

model_cls_name (str) – The name of the model class.

training_data_url (str | None (default: None)) – Link to the training data used to train the model, if it is too large to be uploaded to the hub. This can be a cellxgene explorer session url. However it cannot be a self-hosted session – it must be from the cellxgene portal (https://cellxgene.cziscience.com/).

model_parent_module (str (default: 'scvi.model')) – The parent module of the model class. Defaults to scvi.model. Change this if you are using a model class that is not in the scvi.model module, for example, if you are using a model class from a custom module.

from_dir(local_dir, anndata_version[, ...])

Create a HubMetadata object from a local directory.

save(save_path[, overwrite])

Save the metadata to a JSON file.

Create a HubMetadata object from a local directory.

local_dir (str) – The local directory containing the model files.

anndata_version (str) – The version of anndata used during model training.

map_location (device | str | dict | None (default: 'cpu')) – The device to map model tensors to, passed into load().

kwargs – Additional keyword arguments to pass to the HubMetadata initializer.

Save the metadata to a JSON file.

save_path (str) – The path to which to save the metadata as a JSON file.

overwrite (bool (default: False)) – Whether to overwrite the file if it already exists.

scvi.autotune.AutotuneExperiment

scvi.hub.HubModelCardHelper

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
HubMetadata
```

Example 2 (python):
```python
HubMetadata.model_parent_module
```

Example 3 (python):
```python
HubMetadata.training_data_url
```

Example 4 (python):
```python
HubMetadata.scvi_version
```

Example 5 (python):
```python
HubMetadata.anndata_version
```

Example 6 (python):
```python
HubMetadata.model_cls_name
```

Example 7 (python):
```python
HubMetadata.from_dir()
```

Example 8 (python):
```python
HubMetadata.save()
```

Example 9 (unknown):
```unknown
'scvi.model'
```

Example 10 (unknown):
```unknown
model_parent_module
```

Example 11 (unknown):
```unknown
training_data_url
```

Example 12 (unknown):
```unknown
scvi_version
```

Example 13 (unknown):
```unknown
anndata_version
```

Example 14 (unknown):
```unknown
model_cls_name
```

Example 15 (python):
```python
HubMetadata
```

Example 16 (python):
```python
HubMetadata.model_parent_module
```

Example 17 (python):
```python
HubMetadata.training_data_url
```

Example 18 (python):
```python
HubMetadata.scvi_version
```

Example 19 (python):
```python
HubMetadata.anndata_version
```

Example 20 (python):
```python
HubMetadata.model_cls_name
```

Example 21 (python):
```python
HubMetadata.from_dir()
```

Example 22 (python):
```python
HubMetadata.save()
```

---

## scvi.hub.HubModelCardHelper — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.hub.HubModelCardHelper.html

**Contents:**
- scvi.hub.HubModelCardHelper
- Contents
- scvi.hub.HubModelCardHelper#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

A helper for creating a ModelCard for scvi-tools hub models.

license_info (str) – The license information for the model.

model_cls_name (str) – The name of the model class.

model_init_params (dict) – The model initialization parameters.

model_setup_anndata_args (dict) – The arguments used to call setup_anndata during model training.

model_summary_stats (dict) – The model summary statistics.

model_data_registry (dict) – The model data registry.

scvi_version (str) – The version of scvi-tools that the model was trained with.

anndata_version (str) – The version of anndata used during model training.

data_modalities (list[str] (default: <factory>)) – The modalities of the training data.

tissues (list[str] (default: <factory>)) – The tissues of the training data.

data_is_annotated (bool | None (default: None)) – Whether the training data is annotated.

data_is_minified (bool | None (default: None)) – Whether the training data uploaded with the model has been minified.

training_data_url (str | None (default: None)) – Link to the training data used to train the model, if it is too large to be uploaded to the hub. This can be a cellxgene explorer session url. However it cannot be a self-hosted session – it must be from the cellxgene portal (https://cellxgene.cziscience.com/).

training_code_url (str | None (default: None)) – Link to the code used to train the model.

model_parent_module (str (default: 'scvi.model')) – The parent module of the model class. Defaults to scvi.model. Change this if you are using a model class that is not in the scvi.model module, for example, if you are using a model class from a custom module.

description (str (default: 'To be added...')) – A description of the model.

references – A list of references for the model.

metrics_report (str | None (default: None)) – A dictionary containing the metrics report for the model.

It is not required to use this class to create a ModelCard. But this helps you do so in a way that is consistent with most other scvi-tools hub models. You can think of this as a template. The actual template string used can be found in scvi.template. The resulting huggingface ModelCard can be accessed via the model_card() property.

model_setup_anndata_args

from_dir(local_dir, license_info, ...[, ...])

Create a HubModelCardHelper object from a local directory.

Create a HubModelCardHelper object from a local directory.

local_dir (str) – The local directory containing the model files.

license_info (str) – The license information for the model.

anndata_version (str) – The version of anndata used during model training.

metrics_report (str | None (default: None)) – Path to the json with stored metrics report.

data_is_minified (bool | None (default: None)) – Whether the training data uploaded with the model has been minified.

map_location (device | str | dict | None (default: 'cpu')) – The device to map model tensors to, passed into load().

kwargs – Additional keyword arguments to pass to the HubModelCardHelper initializer.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
HubModelCardHelper
```

Example 2 (unknown):
```unknown
HubModelCardHelper.data_is_annotated
```

Example 3 (unknown):
```unknown
HubModelCardHelper.data_is_minified
```

Example 4 (unknown):
```unknown
HubModelCardHelper.description
```

Example 5 (unknown):
```unknown
HubModelCardHelper.metrics_report
```

Example 6 (unknown):
```unknown
HubModelCardHelper.model_parent_module
```

Example 7 (unknown):
```unknown
HubModelCardHelper.references
```

Example 8 (unknown):
```unknown
HubModelCardHelper.training_code_url
```

Example 9 (unknown):
```unknown
HubModelCardHelper.training_data_url
```

Example 10 (unknown):
```unknown
HubModelCardHelper.license_info
```

Example 11 (unknown):
```unknown
HubModelCardHelper.model_cls_name
```

Example 12 (unknown):
```unknown
HubModelCardHelper.model_init_params
```

Example 13 (unknown):
```unknown
HubModelCardHelper.model_setup_anndata_args
```

Example 14 (unknown):
```unknown
HubModelCardHelper.model_summary_stats
```

Example 15 (unknown):
```unknown
HubModelCardHelper.model_data_registry
```

Example 16 (unknown):
```unknown
HubModelCardHelper.scvi_version
```

Example 17 (unknown):
```unknown
HubModelCardHelper.anndata_version
```

Example 18 (unknown):
```unknown
HubModelCardHelper.data_modalities
```

Example 19 (unknown):
```unknown
HubModelCardHelper.tissues
```

Example 20 (unknown):
```unknown
HubModelCardHelper.from_dir()
```

Example 21 (unknown):
```unknown
setup_anndata
```

Example 22 (unknown):
```unknown
'scvi.model'
```

Example 23 (unknown):
```unknown
'To be added...'
```

Example 24 (unknown):
```unknown
scvi.template
```

Example 25 (unknown):
```unknown
model_card()
```

Example 26 (unknown):
```unknown
data_is_annotated
```

Example 27 (unknown):
```unknown
data_is_minified
```

Example 28 (unknown):
```unknown
description
```

Example 29 (unknown):
```unknown
metrics_report
```

Example 30 (unknown):
```unknown
model_parent_module
```

Example 31 (unknown):
```unknown
training_code_url
```

Example 32 (unknown):
```unknown
training_data_url
```

Example 33 (unknown):
```unknown
license_info
```

Example 34 (unknown):
```unknown
model_cls_name
```

Example 35 (unknown):
```unknown
model_init_params
```

Example 36 (unknown):
```unknown
model_setup_anndata_args
```

Example 37 (unknown):
```unknown
model_summary_stats
```

Example 38 (unknown):
```unknown
model_data_registry
```

Example 39 (unknown):
```unknown
scvi_version
```

Example 40 (unknown):
```unknown
anndata_version
```

Example 41 (unknown):
```unknown
data_modalities
```

Example 42 (unknown):
```unknown
HubModelCardHelper
```

Example 43 (unknown):
```unknown
HubModelCardHelper.data_is_annotated
```

Example 44 (unknown):
```unknown
HubModelCardHelper.data_is_minified
```

Example 45 (unknown):
```unknown
HubModelCardHelper.description
```

Example 46 (unknown):
```unknown
HubModelCardHelper.metrics_report
```

Example 47 (unknown):
```unknown
HubModelCardHelper.model_parent_module
```

Example 48 (unknown):
```unknown
HubModelCardHelper.references
```

Example 49 (unknown):
```unknown
HubModelCardHelper.training_code_url
```

Example 50 (unknown):
```unknown
HubModelCardHelper.training_data_url
```

Example 51 (unknown):
```unknown
HubModelCardHelper.license_info
```

Example 52 (unknown):
```unknown
HubModelCardHelper.model_cls_name
```

Example 53 (unknown):
```unknown
HubModelCardHelper.model_init_params
```

Example 54 (unknown):
```unknown
HubModelCardHelper.model_setup_anndata_args
```

Example 55 (unknown):
```unknown
HubModelCardHelper.model_summary_stats
```

Example 56 (unknown):
```unknown
HubModelCardHelper.model_data_registry
```

Example 57 (unknown):
```unknown
HubModelCardHelper.scvi_version
```

Example 58 (unknown):
```unknown
HubModelCardHelper.anndata_version
```

Example 59 (unknown):
```unknown
HubModelCardHelper.data_modalities
```

Example 60 (unknown):
```unknown
HubModelCardHelper.tissues
```

Example 61 (unknown):
```unknown
HubModelCardHelper.from_dir()
```

---

## scvi.hub.HubModel — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.hub.HubModel.html

**Contents:**
- scvi.hub.HubModel
- Contents
- scvi.hub.HubModel#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Wrapper for BaseModelClass backed by HuggingFace Hub.

repo_name (str | None (default: None)) – ID of the huggingface repo where this model is uploaded

local_dir (str) – Local directory where the data and pre-trained model reside.

metadata (HubMetadata | str | None (default: None)) – Either an instance of HubMetadata that contains the required metadata for this model, or a path to a file on disk where this metadata can be read from.

model_card (HubModelCardHelper | ModelCard | str | None (default: None)) – The model card for this pre-trained model. Model card is a markdown file that describes the pre-trained model/data and is displayed on HuggingFace. This can be either an instance of ModelCard or an instance of HubModelCardHelper that wraps the model card or a path to a file on disk where the model card can be read from.

See further usage examples in the following tutorials:

Using scvi-hub to download pretrained scvi-tools models

Using scvi-hub to upload pretrained scvi-tools models

Returns the data for this model.

Returns the training data for this model.

The local directory where the data and pre-trained model reside.

The metadata for this model.

Returns the model object for this hub model.

The model card for this model.

The local directory where the data and pre-trained model reside.

load_model([adata, accelerator, device])

pull_from_huggingface_hub(repo_name[, ...])

Download the given model repo from huggingface.

pull_from_s3(cls, s3_bucket, s3_path[, ...])

Download a HubModel from an S3 bucket.

push_to_huggingface_hub(repo_name[, ...])

Push this model to huggingface.

push_to_s3(s3_bucket, s3_path[, push_anndata])

Upload the HubModel to an S3 bucket.

Reads the data from disk (self._adata_path).

read_large_training_adata()

Downloads the large training adata.

Reads the data from disk (self._mudata_path).

Save the model card and metadata to the model directory.

Returns the data for this model.

If the data has not been loaded yet, this will call read_adata(). Otherwise, it will simply return the loaded data.

Returns the training data for this model.

If the data has not been loaded yet, this will call read_large_training_adata(), which will attempt to download from the source url. Otherwise, it will simply return the loaded data.

The local directory where the data and pre-trained model reside.

The metadata for this model.

Returns the model object for this hub model.

If the model has not been loaded yet, this will call load_model(). Otherwise, it will simply return the loaded model.

The model card for this model.

The local directory where the data and pre-trained model reside.

adata (AnnData | None (default: None)) – The data to load the model with, if not None. If None, we’ll try to load the model using the data at self._adata_path. If that file does not exist, we’ll try to load the model using large_training_adata(). If that does not exist either, we’ll error out.

%(param_accelerator)s

Download the given model repo from huggingface.

The model, its card, data, metadata are downloaded to a cached location on disk selected by huggingface and an instance of this class is created with that info and returned.

repo_name (str) – ID of the huggingface repo where this model needs to be uploaded

cache_dir (str | None (default: None)) – The directory where the downloaded model artifacts will be cached

revision (str | None (default: None)) – The revision to pull from the repo. This can be a branch name, a tag, or a full-length commit hash. If None, the default (latest) revision is pulled.

pull_anndata (bool (default: True)) – Whether to pull the AnnData object associated with the model. If True but the file does not exist, will fail silently.

kwargs – Additional keyword arguments to pass to snapshot_download().

Download a HubModel from an S3 bucket.

Requires boto3 to be installed.

s3_bucket (str) – The S3 bucket from which to download the model.

s3_path (str) – The S3 path to the saved model.

pull_anndata (bool (default: True)) – Whether to pull the AnnData object associated with the model.

cache_dir (str | None (default: None)) – The directory where the downloaded model files will be cached. Defaults to a temporary directory created with tempfile.mkdtemp().

unsigned (bool (default: False)) – Whether to use unsigned requests. If True and config is passed in kwargs, config will be overwritten.

**kwargs – Keyword arguments passed into client().

The pretrained model specified by the given S3 bucket and path.

Push this model to huggingface.

If the dataset is too large to upload to huggingface, this will raise an exception prompting the user to upload the data elsewhere. Otherwise, the data, model card, and metadata are all uploaded to the given model repo.

repo_name (str) – ID of the huggingface repo where this model needs to be uploaded

repo_token (str | None (default: None)) – huggingface API token with write permissions if None uses token in HfFolder.get_token()

repo_create (bool (default: False)) – Whether to create the repo

repo_create_kwargs (dict | None (default: None)) – Keyword arguments passed into create_repo() if repo_create=True.

collection_name (str | None (default: None)) – The name of the collection to which the model belongs.

push_anndata (bool (default: True)) – Whether to push the AnnData object associated with the model.

**kwargs – Additional keyword arguments passed into upload_file().

Upload the HubModel to an S3 bucket.

Requires boto3 to be installed.

s3_bucket (str) – The S3 bucket to which to upload the model.

s3_path (str) – The S3 path where the model will be saved.

push_anndata (bool (default: True)) – Whether to push the AnnData object associated with the model.

**kwargs – Keyword arguments passed into client().

Reads the data from disk (self._adata_path).

Reads if it exists. Otherwise, this is a no-op.

Downloads the large training adata.

If it exists, then load it into memory. Otherwise, this is a no-op.

The large training data url can be a cellxgene explorer session url. However it cannot be a self-hosted session. In other words, it must be from the cellxgene portal (https://cellxgene.cziscience.com/).

Reads the data from disk (self._mudata_path).

Reads if it exists. Otherwise, this is a no-op.

Save the model card and metadata to the model directory.

overwrite (bool (default: False)) – Whether to overwrite existing files.

scvi.hub.HubModelCardHelper

scvi.criticism.PosteriorPredictiveCheck

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
HubModel.adata
```

Example 2 (python):
```python
HubModel.large_training_adata
```

Example 3 (unknown):
```unknown
HubModel.local_dir
```

Example 4 (python):
```python
HubModel.metadata
```

Example 5 (unknown):
```unknown
HubModel.model
```

Example 6 (unknown):
```unknown
HubModel.model_card
```

Example 7 (unknown):
```unknown
HubModel.repo_name
```

Example 8 (unknown):
```unknown
HubModel.load_model()
```

Example 9 (unknown):
```unknown
HubModel.pull_from_huggingface_hub()
```

Example 10 (unknown):
```unknown
HubModel.pull_from_s3()
```

Example 11 (unknown):
```unknown
HubModel.push_to_huggingface_hub()
```

Example 12 (unknown):
```unknown
HubModel.push_to_s3()
```

Example 13 (python):
```python
HubModel.read_adata()
```

Example 14 (python):
```python
HubModel.read_large_training_adata()
```

Example 15 (unknown):
```unknown
HubModel.read_mudata()
```

Example 16 (unknown):
```unknown
HubModel.save()
```

Example 17 (unknown):
```unknown
BaseModelClass
```

Example 18 (python):
```python
HubMetadata
```

Example 19 (python):
```python
HubMetadata
```

Example 20 (unknown):
```unknown
HubModelCardHelper
```

Example 21 (unknown):
```unknown
HubModelCardHelper
```

Example 22 (python):
```python
large_training_adata
```

Example 23 (unknown):
```unknown
pull_from_huggingface_hub
```

Example 24 (unknown):
```unknown
pull_from_s3
```

Example 25 (unknown):
```unknown
push_to_huggingface_hub
```

Example 26 (python):
```python
self._adata_path
```

Example 27 (python):
```python
read_large_training_adata
```

Example 28 (unknown):
```unknown
read_mudata
```

Example 29 (unknown):
```unknown
self._mudata_path
```

Example 30 (python):
```python
read_adata()
```

Example 31 (python):
```python
read_large_training_adata()
```

Example 32 (unknown):
```unknown
load_model()
```

Example 33 (python):
```python
self._adata_path
```

Example 34 (python):
```python
large_training_adata()
```

Example 35 (unknown):
```unknown
snapshot_download()
```

Example 36 (unknown):
```unknown
tempfile.mkdtemp()
```

Example 37 (unknown):
```unknown
create_repo()
```

Example 38 (unknown):
```unknown
repo_create=True
```

Example 39 (unknown):
```unknown
upload_file()
```

Example 40 (python):
```python
self._adata_path
```

Example 41 (unknown):
```unknown
self._mudata_path
```

Example 42 (python):
```python
HubModel.adata
```

Example 43 (python):
```python
HubModel.large_training_adata
```

Example 44 (unknown):
```unknown
HubModel.local_dir
```

Example 45 (python):
```python
HubModel.metadata
```

Example 46 (unknown):
```unknown
HubModel.model
```

Example 47 (unknown):
```unknown
HubModel.model_card
```

Example 48 (unknown):
```unknown
HubModel.repo_name
```

Example 49 (unknown):
```unknown
HubModel.load_model()
```

Example 50 (unknown):
```unknown
HubModel.pull_from_huggingface_hub()
```

Example 51 (unknown):
```unknown
HubModel.pull_from_s3()
```

Example 52 (unknown):
```unknown
HubModel.push_to_huggingface_hub()
```

Example 53 (unknown):
```unknown
HubModel.push_to_s3()
```

Example 54 (python):
```python
HubModel.read_adata()
```

Example 55 (python):
```python
HubModel.read_large_training_adata()
```

Example 56 (unknown):
```unknown
HubModel.read_mudata()
```

Example 57 (unknown):
```unknown
HubModel.save()
```

---
