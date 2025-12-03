# Scvitools-Docs-Truly-Complete - Core Api Data

**Pages:** 68

---

## scvi.data.pbmc_seurat_v4_cite_seq — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.pbmc_seurat_v4_cite_seq.html

**Contents:**
- scvi.data.pbmc_seurat_v4_cite_seq
- Contents
- scvi.data.pbmc_seurat_v4_cite_seq#

Dataset of PBMCs measured with CITE-seq (161764 cells).

This dataset was first presented in the Seurat v4 paper:

https://doi.org/10.1016/j.cell.2021.04.048

It contains 8 volunteers in an HIV vaccine trial measured at 3 time points; thus, there are 24 batches in this dataset.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

apply_filters (bool (default: True)) – Apply filters at cell and protein level. At the cell level, this filters on protein library size, number proteins detected, percent mito, and removes cells labeled as doublets.

aggregate_proteins (bool (default: True)) – Antibodies targeting the same surface protein are added together, and isotype controls are removed. See the source code for full details.

mask_protein_batches (int (default: 0)) – Set proteins in this many batches to be all zero (considered missing for TOTALVI.). This improves transfer learning with this dataset.

This is not the same exact dataset as can be downloaded from:

https://satijalab.org/seurat/articles/multimodal_reference_mapping.html

This is due to the fact that the object linked in the tutorial above does not contain the actual UMI count data for RNA. UMI counts had to be separately downloaded from GEO (GSE164378). The counts in that object are an output of the scTransform method and should not be treated like UMI counts.

scvi.data.spleen_lymph_cite_seq

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
pbmc_seurat_v4_cite_seq()
```

Example 2 (python):
```python
>>> import scvi
>>> adata = scvi.data.pbmc_seurat_v4_cite_seq()
```

Example 3 (python):
```python
>>> import scvi
>>> adata = scvi.data.pbmc_seurat_v4_cite_seq()
```

Example 4 (unknown):
```unknown
pbmc_seurat_v4_cite_seq()
```

---

## scvi.data.read_h5ad — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.read_h5ad.html

**Contents:**
- scvi.data.read_h5ad
- Contents
- scvi.data.read_h5ad#

Read .h5ad-formatted hdf5 file.

filename (PathLike[str] | str) – File name of data file.

backed (Union[Literal['r', 'r+'], bool, None] (default: None)) – If ‘r’, load AnnData in backed mode instead of fully loading it into memory (memory mode). If you want to modify backed attributes of the AnnData object, you need to choose ‘r+’. Currently, backed only support updates to X. That means any changes to other slots like obs will not be written to disk in backed mode. If you would like save changes made to these slots of a backed AnnData, write them to a new file (see write()). For an example, see Partial reading of large data.

If ‘r’, load AnnData in backed mode instead of fully loading it into memory (memory mode). If you want to modify backed attributes of the AnnData object, you need to choose ‘r+’.

Currently, backed only support updates to X. That means any changes to other slots like obs will not be written to disk in backed mode. If you would like save changes made to these slots of a backed AnnData, write them to a new file (see write()). For an example, see Partial reading of large data.

as_sparse (Sequence[str] (default: ())) – If an array was saved as dense, passing its name here will read it as a sparse_matrix, by chunk of size chunk_size.

as_sparse_fmt (type[csr_matrix | csc_matrix] (default: <class 'scipy.sparse._csr.csr_matrix'>)) – Sparse format class to read elements from as_sparse in as.

chunk_size (int (default: 6000)) – Used only when loading sparse dataset that is stored as dense. Loading iterates through chunks of the dataset of this row size until it reads the whole dataset. Higher size means higher memory consumption and higher (to a point) loading speed.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
read_h5ad()
```

Example 2 (python):
```python
<class 'scipy.sparse._csr.csr_matrix'>
```

Example 3 (unknown):
```unknown
read_h5ad()
```

---

## scvi.data.fields.MuDataLayerField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataLayerField.html

**Contents:**
- scvi.data.fields.MuDataLayerField
- Contents
- scvi.data.fields.MuDataLayerField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.MuDataWrapper

scvi.data.fields.MuDataProteinLayerField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataLayerField
```

Example 2 (python):
```python
MuDataLayerField.adata_field
```

Example 3 (unknown):
```unknown
MuDataLayerField.attr_key
```

Example 4 (unknown):
```unknown
MuDataLayerField.attr_name
```

Example 5 (unknown):
```unknown
MuDataLayerField.is_empty
```

Example 6 (unknown):
```unknown
MuDataLayerField.mod_key
```

Example 7 (unknown):
```unknown
MuDataLayerField.registry_key
```

Example 8 (unknown):
```unknown
MuDataLayerField.get_data_registry()
```

Example 9 (unknown):
```unknown
MuDataLayerField.get_field_data()
```

Example 10 (unknown):
```unknown
MuDataLayerField.get_modality()
```

Example 11 (unknown):
```unknown
MuDataLayerField.get_summary_stats()
```

Example 12 (unknown):
```unknown
MuDataLayerField.preregister()
```

Example 13 (unknown):
```unknown
MuDataLayerField.register_field()
```

Example 14 (unknown):
```unknown
MuDataLayerField.transfer_field()
```

Example 15 (unknown):
```unknown
MuDataLayerField.validate_field()
```

Example 16 (unknown):
```unknown
MuDataLayerField.view_state_registry()
```

Example 17 (python):
```python
adata_field
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_modality
```

Example 22 (unknown):
```unknown
self.mod_key
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
preregister
```

Example 25 (unknown):
```unknown
register_field
```

Example 26 (unknown):
```unknown
transfer_field
```

Example 27 (unknown):
```unknown
validate_field
```

Example 28 (unknown):
```unknown
view_state_registry
```

Example 29 (unknown):
```unknown
self.mod_key
```

Example 30 (unknown):
```unknown
register_field()
```

Example 31 (unknown):
```unknown
transfer_field()
```

Example 32 (unknown):
```unknown
MuDataLayerField
```

Example 33 (python):
```python
MuDataLayerField.adata_field
```

Example 34 (unknown):
```unknown
MuDataLayerField.attr_key
```

Example 35 (unknown):
```unknown
MuDataLayerField.attr_name
```

Example 36 (unknown):
```unknown
MuDataLayerField.is_empty
```

Example 37 (unknown):
```unknown
MuDataLayerField.mod_key
```

Example 38 (unknown):
```unknown
MuDataLayerField.registry_key
```

Example 39 (unknown):
```unknown
MuDataLayerField.get_data_registry()
```

Example 40 (unknown):
```unknown
MuDataLayerField.get_field_data()
```

Example 41 (unknown):
```unknown
MuDataLayerField.get_modality()
```

Example 42 (unknown):
```unknown
MuDataLayerField.get_summary_stats()
```

Example 43 (unknown):
```unknown
MuDataLayerField.preregister()
```

Example 44 (unknown):
```unknown
MuDataLayerField.register_field()
```

Example 45 (unknown):
```unknown
MuDataLayerField.transfer_field()
```

Example 46 (unknown):
```unknown
MuDataLayerField.validate_field()
```

Example 47 (unknown):
```unknown
MuDataLayerField.view_state_registry()
```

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

Example 9 (python):
```python
>>> import scvi
>>> adata = scvi.data.synthetic_iid()
```

Example 10 (unknown):
```unknown
synthetic_iid()
```

---

## scvi.dataloaders.CollectionAdapter — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.dataloaders.CollectionAdapter.html

**Contents:**
- scvi.dataloaders.CollectionAdapter
- Contents
- scvi.dataloaders.CollectionAdapter#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Allow an AnnCollection to pretend to be an AnnData in SCVI-Tools

scvi.dataloaders.AnnTorchDataset

scvi.dataloaders.ConcatDataLoader

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
CollectionAdapter
```

Example 2 (unknown):
```unknown
CollectionAdapter.SPECIAL_ATTRS
```

Example 3 (unknown):
```unknown
CollectionAdapter.is_view
```

Example 4 (unknown):
```unknown
CollectionAdapter.isbacked
```

Example 5 (unknown):
```unknown
CollectionAdapter.layers
```

Example 6 (unknown):
```unknown
CollectionAdapter.uns
```

Example 7 (unknown):
```unknown
SPECIAL_ATTRS
```

Example 8 (unknown):
```unknown
CollectionAdapter
```

Example 9 (unknown):
```unknown
CollectionAdapter.SPECIAL_ATTRS
```

Example 10 (unknown):
```unknown
CollectionAdapter.is_view
```

Example 11 (unknown):
```unknown
CollectionAdapter.isbacked
```

Example 12 (unknown):
```unknown
CollectionAdapter.layers
```

Example 13 (unknown):
```unknown
CollectionAdapter.uns
```

---

## scvi.dataloaders.SemiSupervisedDataSplitter — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataSplitter.html

**Contents:**
- scvi.dataloaders.SemiSupervisedDataSplitter
- Contents
- scvi.dataloaders.SemiSupervisedDataSplitter#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Creates data loaders train_set, validation_set, test_set.

If train_size + validation_set < 1 then test_set is non-empty. The ratio between labeled and unlabeled data in adata will be preserved in the train/test/val sets.

adata_manager (AnnDataManager | None (default: None)) – AnnDataManager object that has been created via setup_anndata.

train_size (float | None (default: None)) – float, or None (default is None, which is practicaly 0.9 and potentially adding small last batch to validation cells)

validation_size (float | None (default: None)) – float, or None (default is None)

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

n_samples_per_label (int | None (default: None)) – Number of subsamples for each label class to sample per epoch

pin_memory (bool (default: False)) – Whether to copy tensors into device-pinned memory before returning them. Passed into AnnDataLoader.

external_indexing (list[array, array, array] | None (default: None)) – A list of data split indices in the order of training, validation, and test sets. Validation and test set are not required and can be left empty. Note that per group (train,valid,test) it will cover both the labeled and unlebeled parts

**kwargs – Keyword args for data loader. If adata has labeled data, data loader class is SemiSupervisedDataLoader, else data loader class is AnnDataLoader.

CHECKPOINT_HYPER_PARAMS_KEY

CHECKPOINT_HYPER_PARAMS_NAME

CHECKPOINT_HYPER_PARAMS_TYPE

The collection of hyperparameters saved with save_hyperparameters().

The collection of hyperparameters saved with save_hyperparameters().

from_datasets([train_dataset, val_dataset, ...])

Create an instance from torch.utils.data.Dataset.

load_from_checkpoint(checkpoint_path[, ...])

Primary way of loading a datamodule from a checkpoint.

load_state_dict(state_dict)

Called when loading a checkpoint, implement to reload datamodule state given datamodule state_dict.

on_after_batch_transfer(batch, dataloader_idx)

Override to alter or apply batch augmentations to your batch after it is transferred to the device.

on_before_batch_transfer(batch, dataloader_idx)

Override to alter or apply batch augmentations to your batch before it is transferred to the device.

on_exception(exception)

Called when the trainer execution is interrupted by an exception.

An iterable or collection of iterables specifying prediction samples.

Use this to download and prepare data.

save_hyperparameters(*args[, ignore, frame, ...])

Save arguments to hparams attribute.

Split indices in train/test/val sets.

Called when saving a checkpoint, implement to generate and save datamodule state.

Called at the end of fit (train + validate), validate, test, or predict.

Create the test data loader.

Create the train data loader.

transfer_batch_to_device(batch, device, ...)

Override this hook if your DataLoader returns tensors wrapped in a custom data structure.

Create the validation data loader.

The collection of hyperparameters saved with save_hyperparameters(). It is mutable by the user. For the frozen set of initial hyperparameters, use hparams_initial.

Mutable hyperparameters dictionary

The collection of hyperparameters saved with save_hyperparameters(). These contents are read-only. Manual updates to the saved hyperparameters can instead be performed through hparams.

immutable initial hyperparameters

Create an instance from torch.utils.data.Dataset.

train_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for train_dataloader()

val_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for val_dataloader()

test_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for test_dataloader()

predict_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for predict_dataloader()

batch_size (int (default: 1)) – Batch size to use for each dataloader. Default is 1. This parameter gets forwarded to the __init__ if the datamodule has such a name defined in its signature.

num_workers (int (default: 0)) – Number of subprocesses to use for data loading. 0 means that the data will be loaded in the main process. Number of CPUs available. This parameter gets forwarded to the __init__ if the datamodule has such a name defined in its signature.

**datamodule_kwargs (Any) – Additional parameters that get passed down to the datamodule’s __init__.

Primary way of loading a datamodule from a checkpoint. When Lightning saves a checkpoint it stores the arguments passed to __init__ in the checkpoint under "datamodule_hyper_parameters".

Any arguments specified through **kwargs will override args stored in "datamodule_hyper_parameters".

checkpoint_path (Union[str, Path, IO]) – Path to checkpoint. This can also be a URL, or file-like object

map_location (Union[device, str, int, Callable[[UntypedStorage, str], Optional[UntypedStorage]], dict[Union[device, str, int], Union[device, str, int]], None] (default: None)) – If your checkpoint saved a GPU model and you now load on CPUs or a different number of GPUs, use this to map to the new setup. The behaviour is the same as in torch.load().

hparams_file (Union[str, Path, None] (default: None)) – Optional path to a .yaml or .csv file with hierarchical structure as in this example: dataloader: batch_size: 32 You most likely won’t need this since Lightning will always save the hyperparameters to the checkpoint. However, if your checkpoint weights don’t have the hyperparameters saved, use this method to pass in a .yaml file with the hparams you’d like to use. These will be converted into a dict and passed into your LightningDataModule for use. If your datamodule’s hparams argument is Namespace and .yaml file has hierarchical structure, you need to refactor your datamodule to treat hparams as dict.

Optional path to a .yaml or .csv file with hierarchical structure as in this example:

You most likely won’t need this since Lightning will always save the hyperparameters to the checkpoint. However, if your checkpoint weights don’t have the hyperparameters saved, use this method to pass in a .yaml file with the hparams you’d like to use. These will be converted into a dict and passed into your LightningDataModule for use.

If your datamodule’s hparams argument is Namespace and .yaml file has hierarchical structure, you need to refactor your datamodule to treat hparams as dict.

**kwargs (Any) – Any extra keyword args needed to init the datamodule. Can also be used to override saved hyperparameter values.

LightningDataModule instance with loaded weights and hyperparameters (if available).

load_from_checkpoint is a class method. You must use your LightningDataModule class to call it instead of the LightningDataModule instance, or a TypeError will be raised.

Called when loading a checkpoint, implement to reload datamodule state given datamodule state_dict.

state_dict (dict[str, Any]) – the datamodule state returned by state_dict.

Override to alter or apply batch augmentations to your batch after it is transferred to the device.

To check the current state of execution of this hook you can use self.trainer.training/testing/validating/predicting so that you can add different logic as per your requirement.

batch (Any) – A batch of data that needs to be altered or augmented.

dataloader_idx (int) – The index of the dataloader to which the batch belongs.

on_before_batch_transfer()

transfer_batch_to_device()

Override to alter or apply batch augmentations to your batch before it is transferred to the device.

To check the current state of execution of this hook you can use self.trainer.training/testing/validating/predicting so that you can add different logic as per your requirement.

batch (Any) – A batch of data that needs to be altered or augmented.

dataloader_idx (int) – The index of the dataloader to which the batch belongs.

on_after_batch_transfer()

transfer_batch_to_device()

Called when the trainer execution is interrupted by an exception.

An iterable or collection of iterables specifying prediction samples.

For more information about multiple dataloaders, see this section.

It’s recommended that all data downloads and preparation happen in prepare_data().

Lightning tries to add the correct sampler for distributed and arbitrary hardware There is no need to set it yourself.

A torch.utils.data.DataLoader or a sequence of them specifying prediction samples.

Use this to download and prepare data. Downloading and saving data with multiple processes (distributed settings) will result in corrupted data. Lightning ensures this method is called only within a single process, so you can safely add your downloading logic within.

DO NOT set state to the model (use setup instead) since this is NOT called on every device

In a distributed environment, prepare_data can be called in two ways (using prepare_data_per_node)

Once per node. This is the default and is only called on LOCAL_RANK=0.

Once in total. Only called on GLOBAL_RANK=0.

This is called before requesting the dataloaders:

Save arguments to hparams attribute.

args (Any) – single object of dict, NameSpace or OmegaConf or string names or arguments from class __init__

ignore (Union[Sequence[str], str, None] (default: None)) – an argument name or a list of argument names from class __init__ to be ignored

frame (Optional[FrameType] (default: None)) – a frame object. Default is None

logger (bool (default: True)) – Whether to send the hyperparameters to the logger. Default: True

Split indices in train/test/val sets.

Called when saving a checkpoint, implement to generate and save datamodule state.

A dictionary containing datamodule state.

Called at the end of fit (train + validate), validate, test, or predict.

stage (str) – either 'fit', 'validate', 'test', or 'predict'

Create the test data loader.

Create the train data loader.

Override this hook if your DataLoader returns tensors wrapped in a custom data structure.

The data types listed below (and any arbitrary nesting of them) are supported out of the box:

torch.Tensor or anything that implements .to(…)

For anything else, you need to define how the data is moved to the target device (CPU, GPU, TPU, …).

This hook should only transfer the data and not modify it, nor should it move the data to any other device than the one passed in as argument (unless you know what you are doing). To check the current state of execution of this hook you can use self.trainer.training/testing/validating/predicting so that you can add different logic as per your requirement.

batch (Any) – A batch of data that needs to be transferred to a new device.

device (device) – The target device as defined in PyTorch.

dataloader_idx (int) – The index of the dataloader to which the batch belongs.

A reference to the data on the new device.

move_data_to_device()

apply_to_collection()

Create the validation data loader.

scvi.dataloaders.SemiSupervisedDataLoader

scvi.dataloaders.BatchDistributedSampler

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
SemiSupervisedDataSplitter
```

Example 2 (unknown):
```unknown
SemiSupervisedDataSplitter.CHECKPOINT_HYPER_PARAMS_KEY
```

Example 3 (unknown):
```unknown
SemiSupervisedDataSplitter.CHECKPOINT_HYPER_PARAMS_NAME
```

Example 4 (unknown):
```unknown
SemiSupervisedDataSplitter.CHECKPOINT_HYPER_PARAMS_TYPE
```

Example 5 (unknown):
```unknown
SemiSupervisedDataSplitter.hparams
```

Example 6 (unknown):
```unknown
SemiSupervisedDataSplitter.hparams_initial
```

Example 7 (unknown):
```unknown
SemiSupervisedDataSplitter.name
```

Example 8 (unknown):
```unknown
SemiSupervisedDataSplitter.from_datasets()
```

Example 9 (unknown):
```unknown
SemiSupervisedDataSplitter.load_from_checkpoint()
```

Example 10 (unknown):
```unknown
SemiSupervisedDataSplitter.load_state_dict()
```

Example 11 (unknown):
```unknown
SemiSupervisedDataSplitter.on_after_batch_transfer()
```

Example 12 (unknown):
```unknown
SemiSupervisedDataSplitter.on_before_batch_transfer()
```

Example 13 (unknown):
```unknown
SemiSupervisedDataSplitter.on_exception()
```

Example 14 (unknown):
```unknown
SemiSupervisedDataSplitter.predict_dataloader()
```

Example 15 (unknown):
```unknown
SemiSupervisedDataSplitter.prepare_data()
```

Example 16 (unknown):
```unknown
SemiSupervisedDataSplitter.save_hyperparameters()
```

Example 17 (unknown):
```unknown
SemiSupervisedDataSplitter.setup()
```

Example 18 (unknown):
```unknown
SemiSupervisedDataSplitter.state_dict()
```

Example 19 (unknown):
```unknown
SemiSupervisedDataSplitter.teardown()
```

Example 20 (unknown):
```unknown
SemiSupervisedDataSplitter.test_dataloader()
```

Example 21 (unknown):
```unknown
SemiSupervisedDataSplitter.train_dataloader()
```

Example 22 (unknown):
```unknown
SemiSupervisedDataSplitter.transfer_batch_to_device()
```

Example 23 (unknown):
```unknown
SemiSupervisedDataSplitter.val_dataloader()
```

Example 24 (unknown):
```unknown
validation_set
```

Example 25 (unknown):
```unknown
train_size + validation_set < 1
```

Example 26 (unknown):
```unknown
AnnDataManager
```

Example 27 (unknown):
```unknown
AnnDataManager
```

Example 28 (unknown):
```unknown
setup_anndata
```

Example 29 (unknown):
```unknown
AnnDataLoader
```

Example 30 (unknown):
```unknown
SemiSupervisedDataLoader
```

Example 31 (unknown):
```unknown
AnnDataLoader
```

Example 32 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> scvi.model.SCVI.setup_anndata(adata, labels_key="labels")
>>> adata_manager = scvi.model.SCVI(adata).adata_manager
>>> unknown_label = "label_0"
>>> splitter = SemiSupervisedDataSplitter(adata, unknown_label)
>>> splitter.setup()
>>> train_dl = splitter.train_dataloader()
```

Example 33 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> scvi.model.SCVI.setup_anndata(adata, labels_key="labels")
>>> adata_manager = scvi.model.SCVI(adata).adata_manager
>>> unknown_label = "label_0"
>>> splitter = SemiSupervisedDataSplitter(adata, unknown_label)
>>> splitter.setup()
>>> train_dl = splitter.train_dataloader()
```

Example 34 (unknown):
```unknown
CHECKPOINT_HYPER_PARAMS_KEY
```

Example 35 (unknown):
```unknown
CHECKPOINT_HYPER_PARAMS_NAME
```

Example 36 (unknown):
```unknown
CHECKPOINT_HYPER_PARAMS_TYPE
```

Example 37 (unknown):
```unknown
save_hyperparameters()
```

Example 38 (unknown):
```unknown
hparams_initial
```

Example 39 (unknown):
```unknown
save_hyperparameters()
```

Example 40 (unknown):
```unknown
from_datasets
```

Example 41 (unknown):
```unknown
load_from_checkpoint
```

Example 42 (unknown):
```unknown
load_state_dict
```

Example 43 (unknown):
```unknown
on_after_batch_transfer
```

Example 44 (unknown):
```unknown
on_before_batch_transfer
```

Example 45 (unknown):
```unknown
on_exception
```

Example 46 (unknown):
```unknown
predict_dataloader
```

Example 47 (unknown):
```unknown
prepare_data
```

Example 48 (unknown):
```unknown
save_hyperparameters
```

Example 49 (unknown):
```unknown
test_dataloader
```

Example 50 (unknown):
```unknown
train_dataloader
```

Example 51 (unknown):
```unknown
transfer_batch_to_device
```

Example 52 (unknown):
```unknown
val_dataloader
```

Example 53 (unknown):
```unknown
save_hyperparameters()
```

Example 54 (unknown):
```unknown
hparams_initial
```

Example 55 (unknown):
```unknown
save_hyperparameters()
```

Example 56 (unknown):
```unknown
LightningDataModule
```

Example 57 (unknown):
```unknown
"datamodule_hyper_parameters"
```

Example 58 (unknown):
```unknown
"datamodule_hyper_parameters"
```

Example 59 (unknown):
```unknown
UntypedStorage
```

Example 60 (unknown):
```unknown
UntypedStorage
```

Example 61 (unknown):
```unknown
torch.load()
```

Example 62 (unknown):
```unknown
dataloader:
    batch_size: 32
```

Example 63 (unknown):
```unknown
dataloader:
    batch_size: 32
```

Example 64 (unknown):
```unknown
LightningDataModule
```

Example 65 (unknown):
```unknown
LightningDataModule
```

Example 66 (unknown):
```unknown
load_from_checkpoint
```

Example 67 (unknown):
```unknown
LightningDataModule
```

Example 68 (unknown):
```unknown
LightningDataModule
```

Example 69 (python):
```python
# load weights without mapping ...
datamodule = MyLightningDataModule.load_from_checkpoint('path/to/checkpoint.ckpt')

# or load weights and hyperparameters from separate files.
datamodule = MyLightningDataModule.load_from_checkpoint(
    'path/to/checkpoint.ckpt',
    hparams_file='/path/to/hparams_file.yaml'
)

# override some of the params with new values
datamodule = MyLightningDataModule.load_from_checkpoint(
    PATH,
    batch_size=32,
    num_workers=10,
)
```

Example 70 (python):
```python
# load weights without mapping ...
datamodule = MyLightningDataModule.load_from_checkpoint('path/to/checkpoint.ckpt')

# or load weights and hyperparameters from separate files.
datamodule = MyLightningDataModule.load_from_checkpoint(
    'path/to/checkpoint.ckpt',
    hparams_file='/path/to/hparams_file.yaml'
)

# override some of the params with new values
datamodule = MyLightningDataModule.load_from_checkpoint(
    PATH,
    batch_size=32,
    num_workers=10,
)
```

Example 71 (unknown):
```unknown
self.trainer.training/testing/validating/predicting
```

Example 72 (python):
```python
def on_after_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = gpu_transforms(batch['x'])
    return batch
```

Example 73 (python):
```python
def on_after_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = gpu_transforms(batch['x'])
    return batch
```

Example 74 (unknown):
```unknown
on_before_batch_transfer()
```

Example 75 (unknown):
```unknown
transfer_batch_to_device()
```

Example 76 (unknown):
```unknown
self.trainer.training/testing/validating/predicting
```

Example 77 (python):
```python
def on_before_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = transforms(batch['x'])
    return batch
```

Example 78 (python):
```python
def on_before_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = transforms(batch['x'])
    return batch
```

Example 79 (unknown):
```unknown
on_after_batch_transfer()
```

Example 80 (unknown):
```unknown
transfer_batch_to_device()
```

Example 81 (unknown):
```unknown
prepare_data()
```

Example 82 (unknown):
```unknown
prepare_data()
```

Example 83 (unknown):
```unknown
torch.utils.data.DataLoader
```

Example 84 (python):
```python
def prepare_data(self):
    # good
    download_data()
    tokenize()
    etc()

    # bad
    self.split = data_split
    self.some_state = some_other_state()
```

Example 85 (python):
```python
def prepare_data(self):
    # good
    download_data()
    tokenize()
    etc()

    # bad
    self.split = data_split
    self.some_state = some_other_state()
```

Example 86 (unknown):
```unknown
prepare_data
```

Example 87 (python):
```python
# DEFAULT
# called once per node on LOCAL_RANK=0 of that node
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = True


# call on GLOBAL_RANK=0 (great for shared file systems)
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = False
```

Example 88 (python):
```python
# DEFAULT
# called once per node on LOCAL_RANK=0 of that node
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = True


# call on GLOBAL_RANK=0 (great for shared file systems)
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = False
```

Example 89 (unknown):
```unknown
model.prepare_data()
initialize_distributed()
model.setup(stage)
model.train_dataloader()
model.val_dataloader()
model.test_dataloader()
model.predict_dataloader()
```

Example 90 (unknown):
```unknown
model.prepare_data()
initialize_distributed()
model.setup(stage)
model.train_dataloader()
model.val_dataloader()
model.test_dataloader()
model.predict_dataloader()
```

Example 91 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # manually assign arguments
...         self.save_hyperparameters('arg1', 'arg3')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 92 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # manually assign arguments
...         self.save_hyperparameters('arg1', 'arg3')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 93 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class AutomaticArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # equivalent automatic
...         self.save_hyperparameters()
...     def forward(self, *args, **kwargs):
...         ...
>>> model = AutomaticArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg2": abc
"arg3": 3.14
```

Example 94 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class AutomaticArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # equivalent automatic
...         self.save_hyperparameters()
...     def forward(self, *args, **kwargs):
...         ...
>>> model = AutomaticArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg2": abc
"arg3": 3.14
```

Example 95 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class SingleArgModel(HyperparametersMixin):
...     def __init__(self, params):
...         super().__init__()
...         # manually assign single argument
...         self.save_hyperparameters(params)
...     def forward(self, *args, **kwargs):
...         ...
>>> model = SingleArgModel(Namespace(p1=1, p2='abc', p3=3.14))
>>> model.hparams
"p1": 1
"p2": abc
"p3": 3.14
```

Example 96 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class SingleArgModel(HyperparametersMixin):
...     def __init__(self, params):
...         super().__init__()
...         # manually assign single argument
...         self.save_hyperparameters(params)
...     def forward(self, *args, **kwargs):
...         ...
>>> model = SingleArgModel(Namespace(p1=1, p2='abc', p3=3.14))
>>> model.hparams
"p1": 1
"p2": abc
"p3": 3.14
```

Example 97 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # pass argument(s) to ignore as a string or in a list
...         self.save_hyperparameters(ignore='arg2')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 98 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # pass argument(s) to ignore as a string or in a list
...         self.save_hyperparameters(ignore='arg2')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 99 (unknown):
```unknown
torch.Tensor
```

Example 100 (unknown):
```unknown
self.trainer.training/testing/validating/predicting
```

Example 101 (python):
```python
def transfer_batch_to_device(self, batch, device, dataloader_idx):
    if isinstance(batch, CustomBatch):
        # move all tensors in your custom data structure to the device
        batch.samples = batch.samples.to(device)
        batch.targets = batch.targets.to(device)
    elif dataloader_idx == 0:
        # skip device transfer for the first dataloader or anything you wish
        pass
    else:
        batch = super().transfer_batch_to_device(batch, device, dataloader_idx)
    return batch
```

Example 102 (python):
```python
def transfer_batch_to_device(self, batch, device, dataloader_idx):
    if isinstance(batch, CustomBatch):
        # move all tensors in your custom data structure to the device
        batch.samples = batch.samples.to(device)
        batch.targets = batch.targets.to(device)
    elif dataloader_idx == 0:
        # skip device transfer for the first dataloader or anything you wish
        pass
    else:
        batch = super().transfer_batch_to_device(batch, device, dataloader_idx)
    return batch
```

Example 103 (unknown):
```unknown
move_data_to_device()
```

Example 104 (unknown):
```unknown
apply_to_collection()
```

Example 105 (unknown):
```unknown
SemiSupervisedDataSplitter
```

Example 106 (unknown):
```unknown
SemiSupervisedDataSplitter.CHECKPOINT_HYPER_PARAMS_KEY
```

Example 107 (unknown):
```unknown
SemiSupervisedDataSplitter.CHECKPOINT_HYPER_PARAMS_NAME
```

Example 108 (unknown):
```unknown
SemiSupervisedDataSplitter.CHECKPOINT_HYPER_PARAMS_TYPE
```

Example 109 (unknown):
```unknown
SemiSupervisedDataSplitter.hparams
```

Example 110 (unknown):
```unknown
SemiSupervisedDataSplitter.hparams_initial
```

Example 111 (unknown):
```unknown
SemiSupervisedDataSplitter.name
```

Example 112 (unknown):
```unknown
SemiSupervisedDataSplitter.from_datasets()
```

Example 113 (unknown):
```unknown
SemiSupervisedDataSplitter.load_from_checkpoint()
```

Example 114 (unknown):
```unknown
SemiSupervisedDataSplitter.load_state_dict()
```

Example 115 (unknown):
```unknown
SemiSupervisedDataSplitter.on_after_batch_transfer()
```

Example 116 (unknown):
```unknown
SemiSupervisedDataSplitter.on_before_batch_transfer()
```

Example 117 (unknown):
```unknown
SemiSupervisedDataSplitter.on_exception()
```

Example 118 (unknown):
```unknown
SemiSupervisedDataSplitter.predict_dataloader()
```

Example 119 (unknown):
```unknown
SemiSupervisedDataSplitter.prepare_data()
```

Example 120 (unknown):
```unknown
SemiSupervisedDataSplitter.save_hyperparameters()
```

Example 121 (unknown):
```unknown
SemiSupervisedDataSplitter.setup()
```

Example 122 (unknown):
```unknown
SemiSupervisedDataSplitter.state_dict()
```

Example 123 (unknown):
```unknown
SemiSupervisedDataSplitter.teardown()
```

Example 124 (unknown):
```unknown
SemiSupervisedDataSplitter.test_dataloader()
```

Example 125 (unknown):
```unknown
SemiSupervisedDataSplitter.train_dataloader()
```

Example 126 (unknown):
```unknown
SemiSupervisedDataSplitter.transfer_batch_to_device()
```

Example 127 (unknown):
```unknown
SemiSupervisedDataSplitter.val_dataloader()
```

---

## scvi.data.AnnDataManager — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.AnnDataManager.html

**Contents:**
- scvi.data.AnnDataManager
- Contents
- scvi.data.AnnDataManager#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Provides an interface to validate and process an AnnData object for use in scvi-tools.

A class which wraps a collection of AnnDataField instances and provides an interface to validate and process an AnnData object with respect to the fields.

fields (list[type[BaseAnnDataField]] | None (default: None)) – List of AnnDataFields to intialize with.

setup_method_args (dict | None (default: None)) – Dictionary describing the model and arguments passed in by the user to setup this AnnDataManager.

validation_checks (AnnDataManagerValidationCheck | None (default: None)) – DataClass specifying which global validation checks to run on the data object.

This class is not initialized with a specific AnnData object, but later sets self.adata via register_fields(). This decouples the generalized definition of the scvi-tools interface with the registration of an instance of data.

See further usage examples in the following tutorials:

Data handling in scvi-tools

Returns the UUID for the AnnData object registered with this instance.

Returns the data registry for the AnnData object registered with this instance.

Returns the top-level registry dictionary for the AnnData object.

Returns the summary stats for the AnnData object registered with this instance.

create_torch_dataset([indices, ...])

Creates a torch dataset from the AnnData object registered with this instance.

get_from_registry(registry_key)

Returns the object in AnnData associated with the key in the data registry.

get_state_registry(registry_key)

Returns the state registry for the AnnDataField registered with this instance.

register_fields(adata[, source_registry])

Registers each field associated with this instance with the AnnData object.

register_new_fields(fields)

Register new fields to a manager instance.

transfer_fields(adata_target, **kwargs)

Transfers an existing setup to each field associated with this instance.

update_setup_method_args(setup_method_args)

Update setup method args.

Checks if AnnData was last setup with this AnnDataManager instanc.

view_registry([hide_state_registries])

Prints summary of the registry.

view_setup_method_args(registry)

Prints setup kwargs used to produce a given registry.

Returns the UUID for the AnnData object registered with this instance.

Returns the data registry for the AnnData object registered with this instance.

Returns the top-level registry dictionary for the AnnData object.

Returns the summary stats for the AnnData object registered with this instance.

Creates a torch dataset from the AnnData object registered with this instance.

indices (Sequence[int] | Sequence[bool] (default: None)) – The indices of the observations in the adata to use

data_and_attributes (list[str] | dict[str, dtype] | None (default: None)) – Dictionary with keys representing keys in data registry (adata_manager.data_registry) and value equal to desired numpy loading type (later made into torch tensor) or list of such keys. A list can be used to subset to certain keys in the event that more tensors than needed have been registered. If None, defaults to all registered data.

load_sparse_tensor (bool (default: False)) – EXPERIMENTAL If True, loads data with sparse CSR or CSC layout as a Tensor with the same layout. Can lead to speedups in data transfers to GPUs, depending on the sparsity of the data.

Returns the object in AnnData associated with the key in the data registry.

registry_key (str) – key of object to get from self.data_registry

Returns the state registry for the AnnDataField registered with this instance.

Registers each field associated with this instance with the AnnData object.

Either registers or transfers the setup from source_setup_dict if passed in. Sets self.adata.

adata (AnnData | MuData) – AnnData object to be registered.

source_registry (dict | None (default: None)) – Registry created after registering an AnnData using an AnnDataManager object.

transfer_kwargs – Additional keywords which modify transfer behavior. Only applicable if source_registry is set.

Register new fields to a manager instance.

This is useful to augment the functionality of an existing manager.

fields (list[type[BaseAnnDataField]]) – List of AnnDataFields to register

Transfers an existing setup to each field associated with this instance.

Creates a new AnnDataManager instance with the same set of fields. Then, registers the fields with a target AnnData object, incorporating details of the source registry where necessary (e.g. for validation or modified data setup).

adata_target (AnnData | MuData) – AnnData object to be registered.

kwargs – Additional keywords which modify transfer behavior.

Update setup method args.

setup_method_args (dict) – This is a bit of a misnomer, this is a dict representing kwargs of the setup method that will be used to update the existing values in the registry of this instance.

Checks if AnnData was last setup with this AnnDataManager instanc.

Reregisters it if not.

Prints summary of the registry.

hide_state_registries (bool (default: False)) – If True, prints a shortened summary without details of each state registry.

Prints setup kwargs used to produce a given registry.

registry (dict) – Registry produced by an AnnDataManager.

scvi.data.AnnDataManagerValidationCheck

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
AnnDataManager
```

Example 2 (python):
```python
AnnDataManager.adata_uuid
```

Example 3 (unknown):
```unknown
AnnDataManager.data_registry
```

Example 4 (unknown):
```unknown
AnnDataManager.registry
```

Example 5 (unknown):
```unknown
AnnDataManager.summary_stats
```

Example 6 (unknown):
```unknown
AnnDataManager.create_torch_dataset()
```

Example 7 (unknown):
```unknown
AnnDataManager.get_from_registry()
```

Example 8 (unknown):
```unknown
AnnDataManager.get_state_registry()
```

Example 9 (unknown):
```unknown
AnnDataManager.register_fields()
```

Example 10 (unknown):
```unknown
AnnDataManager.register_new_fields()
```

Example 11 (unknown):
```unknown
AnnDataManager.transfer_fields()
```

Example 12 (unknown):
```unknown
AnnDataManager.update_setup_method_args()
```

Example 13 (unknown):
```unknown
AnnDataManager.validate()
```

Example 14 (unknown):
```unknown
AnnDataManager.view_registry()
```

Example 15 (unknown):
```unknown
AnnDataManager.view_setup_method_args()
```

Example 16 (unknown):
```unknown
BaseAnnDataField
```

Example 17 (unknown):
```unknown
AnnDataManagerValidationCheck
```

Example 18 (python):
```python
>>> fields = [LayerField("counts", "raw_counts")]
>>> adata_manager = AnnDataManager(fields=fields)
>>> adata_manager.register_fields(adata)
```

Example 19 (python):
```python
>>> fields = [LayerField("counts", "raw_counts")]
>>> adata_manager = AnnDataManager(fields=fields)
>>> adata_manager.register_fields(adata)
```

Example 20 (unknown):
```unknown
register_fields()
```

Example 21 (unknown):
```unknown
data_registry
```

Example 22 (unknown):
```unknown
summary_stats
```

Example 23 (unknown):
```unknown
create_torch_dataset
```

Example 24 (unknown):
```unknown
get_from_registry
```

Example 25 (unknown):
```unknown
get_state_registry
```

Example 26 (unknown):
```unknown
register_fields
```

Example 27 (unknown):
```unknown
register_new_fields
```

Example 28 (unknown):
```unknown
transfer_fields
```

Example 29 (unknown):
```unknown
update_setup_method_args
```

Example 30 (unknown):
```unknown
view_registry
```

Example 31 (unknown):
```unknown
view_setup_method_args
```

Example 32 (python):
```python
adata_manager.data_registry
```

Example 33 (unknown):
```unknown
EXPERIMENTAL
```

Example 34 (unknown):
```unknown
AnnTorchDataset
```

Example 35 (unknown):
```unknown
AnnTorchDataset
```

Example 36 (unknown):
```unknown
self.data_registry
```

Example 37 (unknown):
```unknown
AnnDataManager
```

Example 38 (unknown):
```unknown
source_registry
```

Example 39 (unknown):
```unknown
BaseAnnDataField
```

Example 40 (unknown):
```unknown
AnnDataManager
```

Example 41 (unknown):
```unknown
AnnDataManager
```

Example 42 (unknown):
```unknown
AnnDataManager
```

Example 43 (python):
```python
AnnDataManager.adata_uuid
```

Example 44 (unknown):
```unknown
AnnDataManager.data_registry
```

Example 45 (unknown):
```unknown
AnnDataManager.registry
```

Example 46 (unknown):
```unknown
AnnDataManager.summary_stats
```

Example 47 (unknown):
```unknown
AnnDataManager.create_torch_dataset()
```

Example 48 (unknown):
```unknown
AnnDataManager.get_from_registry()
```

Example 49 (unknown):
```unknown
AnnDataManager.get_state_registry()
```

Example 50 (unknown):
```unknown
AnnDataManager.register_fields()
```

Example 51 (unknown):
```unknown
AnnDataManager.register_new_fields()
```

Example 52 (unknown):
```unknown
AnnDataManager.transfer_fields()
```

Example 53 (unknown):
```unknown
AnnDataManager.update_setup_method_args()
```

Example 54 (unknown):
```unknown
AnnDataManager.validate()
```

Example 55 (unknown):
```unknown
AnnDataManager.view_registry()
```

Example 56 (unknown):
```unknown
AnnDataManager.view_setup_method_args()
```

---

## scvi.data.pbmc_dataset — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.pbmc_dataset.html

**Contents:**
- scvi.data.pbmc_dataset
- Contents
- scvi.data.pbmc_dataset#

We considered scRNA-seq data from two batches of peripheral blood mononuclear cells (PBMCs) from a healthy donor (4K PBMCs and 8K PBMCs). We derived quality control metrics using the cellrangerRkit R package (v. 1.1.0). Quality metrics were extracted from CellRanger throughout the molecule specific information file. After filtering, we extract 12,039 cells with 10,310 sampled genes and get biologically meaningful clusters with the software Seurat. We then filter genes that we could not match with the bulk data used for differential expression to be left with g = 3346.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

remove_extracted_data (bool (default: True)) – If true, will remove the folder the data was extracted to

AnnData with batch info (.obs['batch']), label info (.obs['labels'])

scvi.data.brainlarge_dataset

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
pbmc_dataset()
```

Example 2 (unknown):
```unknown
.obs['batch']
```

Example 3 (unknown):
```unknown
.obs['labels']
```

Example 4 (python):
```python
>>> import scvi
>>> adata = scvi.data.pbmc_dataset()
```

Example 5 (python):
```python
>>> import scvi
>>> adata = scvi.data.pbmc_dataset()
```

Example 6 (unknown):
```unknown
pbmc_dataset()
```

---

## scvi.data.poisson_gene_selection — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.poisson_gene_selection.html

**Contents:**
- scvi.data.poisson_gene_selection
- Contents
- scvi.data.poisson_gene_selection#

Rank and select genes based on the enrichment of zero counts.

Enrichment is considered by comparing data to a Poisson count model. This is based on M3Drop: tallulandrews/M3Drop The method accounts for library size internally, a raw count matrix should be provided.

Instead of Z-test, enrichment of zeros is quantified by posterior probabilites from a binomial model, computed through sampling.

adata – AnnData object (with sparse X matrix).

layer (str | None (default: None)) – If provided, use adata.layers[layer] for expression values instead of adata.X.

n_top_genes (int (default: 4000)) – How many variable genes to select.

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

device (int | str (default: 'auto')) – The device to use. Can be set to a non-negative index (int or str) or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then device will be set to the first available device.

subset (bool (default: False)) – Inplace subset to highly-variable genes if True otherwise merely indicate highly variable genes.

inplace (bool (default: True)) – Whether to place calculated metrics in .var or return them.

n_samples (int (default: 10000)) – The number of Binomial samples to use to estimate posterior probability of enrichment of zeros for each gene.

batch_key (str (default: None)) – key in adata.obs that contains batch info. If None, do not use batch info. Defatult: None.

silent (bool (default: False)) – If True, disables the progress bar.

minibatch_size (int (default: 5000)) – Size of temporary matrix for incremental calculation. Larger is faster but requires more RAM or GPU memory. (The default should be fine unless there are hundreds of millions cells or millions of genes.)

Depending on inplace returns calculated metrics (DataFrame) or updates .var with the following fields -highly_variable (bool)boolean indicator of highly-variable genes observed_fraction_zerosfraction of observed zeros per gene expected_fraction_zerosexpected fraction of observed zeros per gene -prob_zero_enrichment (float)Probability of zero enrichment, median across batches in the case of multiple batches -prob_zero_enrichment_rank (float)Rank of the gene according to probability of zero enrichment, median rank in the case of multiple batches -prob_zero_enriched_nbatches (int)If batch_key is given, this denotes in how many batches genes are detected as zero enriched

Depending on inplace returns calculated metrics (DataFrame) or updates .var with the following fields

boolean indicator of highly-variable genes

fraction of observed zeros per gene

expected fraction of observed zeros per gene

Probability of zero enrichment, median across batches in the case of multiple batches

Rank of the gene according to probability of zero enrichment, median rank in the case of multiple batches

If batch_key is given, this denotes in how many batches genes are detected as zero enriched

scvi.data.read_10x_multiome

scvi.data.organize_cite_seq_10x

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
poisson_gene_selection()
```

Example 2 (unknown):
```unknown
poisson_gene_selection()
```

---

## scvi.data.read_text — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.read_text.html

**Contents:**
- scvi.data.read_text
- Contents
- scvi.data.read_text#

Read .txt, .tab, .data (text) file.

Same as read_csv() but with default delimiter None.

filename (PathLike[str] | str | Iterator[str]) – Data file, filename or stream.

delimiter (str | None (default: None)) – Delimiter that separates data within text file. If None, will split at arbitrary number of white spaces, which is different from enforcing splitting at single white space ‘ ‘.

first_column_names (bool | None (default: None)) – Assume the first column stores row names.

dtype (str (default: 'float32')) – Numpy data type.

scvi.data.read_10x_atac

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
read_text()
```

Example 2 (unknown):
```unknown
read_text()
```

---

## scvi.data.fields.NumericalJointObsField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.NumericalJointObsField.html

**Contents:**
- scvi.data.fields.NumericalJointObsField
- Contents
- scvi.data.fields.NumericalJointObsField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

An AnnDataField for a collection of numerical .obs fields in the AnnData data structure.

The key of the data field within the relevant AnnData attribute.

List of .obs or .var keys that make up this joint field.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(_state_registry)

register_field(adata)

transfer_field(state_registry, adata_target, ...)

validate_field(adata)

view_state_registry(state_registry)

View the state registry.

List of .obs or .var keys that make up this joint field.

The modality key of the data field within the MuData (if applicable).

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

View the state registry.

scvi.data.fields.CategoricalVarField

scvi.data.fields.NumericalJointVarField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
NumericalJointObsField
```

Example 2 (unknown):
```unknown
NumericalJointObsField.COLUMNS_KEY
```

Example 3 (unknown):
```unknown
NumericalJointObsField.attr_key
```

Example 4 (unknown):
```unknown
NumericalJointObsField.attr_keys
```

Example 5 (unknown):
```unknown
NumericalJointObsField.attr_name
```

Example 6 (unknown):
```unknown
NumericalJointObsField.is_empty
```

Example 7 (unknown):
```unknown
NumericalJointObsField.mod_key
```

Example 8 (unknown):
```unknown
NumericalJointObsField.registry_key
```

Example 9 (unknown):
```unknown
NumericalJointObsField.required
```

Example 10 (unknown):
```unknown
NumericalJointObsField.source_attr_name
```

Example 11 (unknown):
```unknown
NumericalJointObsField.get_data_registry()
```

Example 12 (unknown):
```unknown
NumericalJointObsField.get_field_data()
```

Example 13 (unknown):
```unknown
NumericalJointObsField.get_summary_stats()
```

Example 14 (unknown):
```unknown
NumericalJointObsField.register_field()
```

Example 15 (unknown):
```unknown
NumericalJointObsField.transfer_field()
```

Example 16 (unknown):
```unknown
NumericalJointObsField.validate_field()
```

Example 17 (unknown):
```unknown
NumericalJointObsField.view_state_registry()
```

Example 18 (unknown):
```unknown
COLUMNS_KEY
```

Example 19 (unknown):
```unknown
registry_key
```

Example 20 (unknown):
```unknown
source_attr_name
```

Example 21 (unknown):
```unknown
get_data_registry
```

Example 22 (unknown):
```unknown
get_field_data
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
register_field
```

Example 25 (unknown):
```unknown
transfer_field
```

Example 26 (unknown):
```unknown
validate_field
```

Example 27 (unknown):
```unknown
view_state_registry
```

Example 28 (unknown):
```unknown
NumericalJointObsField
```

Example 29 (unknown):
```unknown
NumericalJointObsField.COLUMNS_KEY
```

Example 30 (unknown):
```unknown
NumericalJointObsField.attr_key
```

Example 31 (unknown):
```unknown
NumericalJointObsField.attr_keys
```

Example 32 (unknown):
```unknown
NumericalJointObsField.attr_name
```

Example 33 (unknown):
```unknown
NumericalJointObsField.is_empty
```

Example 34 (unknown):
```unknown
NumericalJointObsField.mod_key
```

Example 35 (unknown):
```unknown
NumericalJointObsField.registry_key
```

Example 36 (unknown):
```unknown
NumericalJointObsField.required
```

Example 37 (unknown):
```unknown
NumericalJointObsField.source_attr_name
```

Example 38 (unknown):
```unknown
NumericalJointObsField.get_data_registry()
```

Example 39 (unknown):
```unknown
NumericalJointObsField.get_field_data()
```

Example 40 (unknown):
```unknown
NumericalJointObsField.get_summary_stats()
```

Example 41 (unknown):
```unknown
NumericalJointObsField.register_field()
```

Example 42 (unknown):
```unknown
NumericalJointObsField.transfer_field()
```

Example 43 (unknown):
```unknown
NumericalJointObsField.validate_field()
```

Example 44 (unknown):
```unknown
NumericalJointObsField.view_state_registry()
```

---

## scvi.dataloaders.BatchDistributedSampler — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.dataloaders.BatchDistributedSampler.html

**Contents:**
- scvi.dataloaders.BatchDistributedSampler
- Contents
- scvi.dataloaders.BatchDistributedSampler#
- Methods table#
- Methods#

EXPERIMENTAL Sampler that restricts to loading from a subset of the dataset.

In contrast to DistributedSampler, retrieves a minibatch of data with one call to the dataset’s __getitem__ for efficient access to sparse data.

dataset (Dataset) – Dataset instance to sample from.

batch_size (int (default: 128)) – Minibatch size to load each iteration for each replica. Thus, the effective minibatch size is batch_size * num_replicas.

drop_last (bool (default: False)) – If True and the dataset is not evenly divisible by batch_size, the last incomplete batch is dropped. If False and the dataset is not evenly divisible by batch_size, then the last batch will be smaller than batch_size.

drop_dataset_tail (bool (default: False)) – If True the sampler will drop the tail of the dataset to make it evenly divisible by the number of replicas. If False, then the sampler will add extra indices to make the dataset evenly divisible by the number of replicas.

**kwargs – Additional keyword arguments passed into DistributedSampler.

Set the epoch for this sampler.

Set the epoch for this sampler.

When shuffle=True, this ensures all replicas use a different random ordering for each epoch. Otherwise, the next iteration of this sampler will yield the same ordering.

epoch (int) – Epoch number.

scvi.dataloaders.SemiSupervisedDataSplitter

scvi.dataloaders.MappedCollectionDataModule

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
BatchDistributedSampler
```

Example 2 (unknown):
```unknown
BatchDistributedSampler.set_epoch()
```

Example 3 (unknown):
```unknown
EXPERIMENTAL
```

Example 4 (unknown):
```unknown
DistributedSampler
```

Example 5 (unknown):
```unknown
DistributedSampler
```

Example 6 (unknown):
```unknown
shuffle=True
```

Example 7 (unknown):
```unknown
BatchDistributedSampler
```

Example 8 (unknown):
```unknown
BatchDistributedSampler.set_epoch()
```

---

## scvi.data.breast_cancer_dataset — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.breast_cancer_dataset.html

**Contents:**
- scvi.data.breast_cancer_dataset
- Contents
- scvi.data.breast_cancer_dataset#

Loads breast cancer dataset.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

AnnData with batch info (.obs['batch']) and label info (.obs['labels'])

scvi.data.synthetic_iid

scvi.data.mouse_ob_dataset

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
breast_cancer_dataset()
```

Example 2 (unknown):
```unknown
.obs['batch']
```

Example 3 (unknown):
```unknown
.obs['labels']
```

Example 4 (python):
```python
>>> import scvi
>>> adata = scvi.data.breast_cancer_dataset()
```

Example 5 (python):
```python
>>> import scvi
>>> adata = scvi.data.breast_cancer_dataset()
```

Example 6 (unknown):
```unknown
breast_cancer_dataset()
```

---

## scvi.data.dataset_10x — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.dataset_10x.html

**Contents:**
- scvi.data.dataset_10x
- Contents
- scvi.data.dataset_10x#

Loads a file from 10x website.

dataset_name (str | None (default: None)) – Name of the dataset file. Has to be one of: “frozen_pbmc_donor_a”, “frozen_pbmc_donor_b”, “frozen_pbmc_donor_c”, “fresh_68k_pbmc_donor_a”, “cd14_monocytes”, “b_cells”, “cd34”, “cd56_nk”, “cd4_t_helper”, “regulatory_t”, “naive_t”, “memory_t”, “cytotoxic_t”, “naive_cytotoxic”, “pbmc8k”, “pbmc4k”, “t_3k”, “t_4k”, “neuron_9k”, “pbmc_1k_protein_v3”, “pbmc_10k_protein_v3”, “malt_10k_protein_v3”, “pbmc_1k_v2”, “pbmc_1k_v3”, “pbmc_10k_v3”, “hgmm_1k_v2”, “hgmm_1k_v3”, “hgmm_5k_v3”, “hgmm_10k_v3”, “neuron_1k_v2”, “neuron_1k_v3”, “neuron_10k_v3”, “heart_1k_v2”, “heart_1k_v3”, “heart_10k_v3”, 5k_pbmc_protein_v3”, “5k_pbmc_protein_v3_nextgem”, 1M_neurons”.

filename (str | None (default: None)) – manual override of the filename to write to.

save_path (str (default: 'data/10X')) – Location to use when saving/loading the data.

url (str (default: None)) – manual override of the download remote location. Note that we already provide urls for most 10X datasets, which are automatically formed only using the dataset_name.

return_filtered (bool (default: True)) – Either filtered data or raw data.

remove_extracted_data (bool (default: False)) – Whether to remove extracted archives in the case of .tar.gz downloads.

**scanpy_read_10x_kwargs – Kwargs for scanpy’s read_10x function

adata initialized with 10x data

scvi.data.purified_pbmc_dataset

scvi.data.brainlarge_dataset

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
dataset_10x()
```

Example 2 (unknown):
```unknown
dataset_name
```

Example 3 (python):
```python
>>> import scvi
>>> neuron = scvi.data.dataset10X("neuron_9k")
```

Example 4 (python):
```python
>>> import scvi
>>> neuron = scvi.data.dataset10X("neuron_9k")
```

Example 5 (unknown):
```unknown
dataset_10x()
```

---

## scvi.data.fields.MuDataCategoricalVarField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataCategoricalVarField.html

**Contents:**
- scvi.data.fields.MuDataCategoricalVarField
- Contents
- scvi.data.fields.MuDataCategoricalVarField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.MuDataCategoricalObsField

scvi.data.fields.MuDataObsmField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataCategoricalVarField
```

Example 2 (python):
```python
MuDataCategoricalVarField.adata_field
```

Example 3 (unknown):
```unknown
MuDataCategoricalVarField.attr_key
```

Example 4 (unknown):
```unknown
MuDataCategoricalVarField.attr_name
```

Example 5 (unknown):
```unknown
MuDataCategoricalVarField.is_empty
```

Example 6 (unknown):
```unknown
MuDataCategoricalVarField.mod_key
```

Example 7 (unknown):
```unknown
MuDataCategoricalVarField.registry_key
```

Example 8 (unknown):
```unknown
MuDataCategoricalVarField.get_data_registry()
```

Example 9 (unknown):
```unknown
MuDataCategoricalVarField.get_field_data()
```

Example 10 (unknown):
```unknown
MuDataCategoricalVarField.get_modality()
```

Example 11 (unknown):
```unknown
MuDataCategoricalVarField.get_summary_stats()
```

Example 12 (unknown):
```unknown
MuDataCategoricalVarField.preregister()
```

Example 13 (unknown):
```unknown
MuDataCategoricalVarField.register_field()
```

Example 14 (unknown):
```unknown
MuDataCategoricalVarField.transfer_field()
```

Example 15 (unknown):
```unknown
MuDataCategoricalVarField.validate_field()
```

Example 16 (unknown):
```unknown
MuDataCategoricalVarField.view_state_registry()
```

Example 17 (python):
```python
adata_field
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_modality
```

Example 22 (unknown):
```unknown
self.mod_key
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
preregister
```

Example 25 (unknown):
```unknown
register_field
```

Example 26 (unknown):
```unknown
transfer_field
```

Example 27 (unknown):
```unknown
validate_field
```

Example 28 (unknown):
```unknown
view_state_registry
```

Example 29 (unknown):
```unknown
self.mod_key
```

Example 30 (unknown):
```unknown
register_field()
```

Example 31 (unknown):
```unknown
transfer_field()
```

Example 32 (unknown):
```unknown
MuDataCategoricalVarField
```

Example 33 (python):
```python
MuDataCategoricalVarField.adata_field
```

Example 34 (unknown):
```unknown
MuDataCategoricalVarField.attr_key
```

Example 35 (unknown):
```unknown
MuDataCategoricalVarField.attr_name
```

Example 36 (unknown):
```unknown
MuDataCategoricalVarField.is_empty
```

Example 37 (unknown):
```unknown
MuDataCategoricalVarField.mod_key
```

Example 38 (unknown):
```unknown
MuDataCategoricalVarField.registry_key
```

Example 39 (unknown):
```unknown
MuDataCategoricalVarField.get_data_registry()
```

Example 40 (unknown):
```unknown
MuDataCategoricalVarField.get_field_data()
```

Example 41 (unknown):
```unknown
MuDataCategoricalVarField.get_modality()
```

Example 42 (unknown):
```unknown
MuDataCategoricalVarField.get_summary_stats()
```

Example 43 (unknown):
```unknown
MuDataCategoricalVarField.preregister()
```

Example 44 (unknown):
```unknown
MuDataCategoricalVarField.register_field()
```

Example 45 (unknown):
```unknown
MuDataCategoricalVarField.transfer_field()
```

Example 46 (unknown):
```unknown
MuDataCategoricalVarField.validate_field()
```

Example 47 (unknown):
```unknown
MuDataCategoricalVarField.view_state_registry()
```

---

## scvi.dataloaders.TileDBDataModule — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.dataloaders.TileDBDataModule.html

**Contents:**
- scvi.dataloaders.TileDBDataModule
- Contents
- scvi.dataloaders.TileDBDataModule#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

PyTorch Lightning DataModule for training scVI models from SOMA data

Wraps a tiledbsoma_ml.ExperimentDataset to stream the results of a SOMA ExperimentAxisQuery, exposing a DataLoader to generate tensors ready for scVI model training. Also handles deriving the scVI batch label as a tuple of obs columns.

CHECKPOINT_HYPER_PARAMS_KEY

CHECKPOINT_HYPER_PARAMS_NAME

CHECKPOINT_HYPER_PARAMS_TYPE

extra_categorical_covs

extra_continuous_covs

The collection of hyperparameters saved with save_hyperparameters().

The collection of hyperparameters saved with save_hyperparameters().

Fraction of data to use for training.

String assigned to unlabeled cells.

Fraction of data to use for validation.

from_datasets([train_dataset, val_dataset, ...])

Create an instance from torch.utils.data.Dataset.

inference_dataloader()

Dataloader for inference with on_before_batch_transfer applied.

load_from_checkpoint(checkpoint_path[, ...])

Primary way of loading a datamodule from a checkpoint.

load_state_dict(state_dict)

Called when loading a checkpoint, implement to reload datamodule state given datamodule state_dict.

on_after_batch_transfer(batch, dataloader_idx)

Override to alter or apply batch augmentations to your batch after it is transferred to the device.

on_before_batch_transfer(batch, dataloader_idx)

Override to alter or apply batch augmentations to your batch before it is transferred to the device.

on_exception(exception)

Called when the trainer execution is interrupted by an exception.

An iterable or collection of iterables specifying prediction samples.

Use this to download and prepare data.

save_hyperparameters(*args[, ignore, frame, ...])

Save arguments to hparams attribute.

Called at the beginning of fit (train + validate), validate, test, or predict.

Called when saving a checkpoint, implement to generate and save datamodule state.

Called at the end of fit (train + validate), validate, test, or predict.

An iterable or collection of iterables specifying test samples.

An iterable or collection of iterables specifying training samples.

transfer_batch_to_device(batch, device, ...)

Override this hook if your DataLoader returns tensors wrapped in a custom data structure.

An iterable or collection of iterables specifying validation samples.

The collection of hyperparameters saved with save_hyperparameters(). It is mutable by the user. For the frozen set of initial hyperparameters, use hparams_initial.

Mutable hyperparameters dictionary

The collection of hyperparameters saved with save_hyperparameters(). These contents are read-only. Manual updates to the saved hyperparameters can instead be performed through hparams.

immutable initial hyperparameters

Fraction of data to use for training.

String assigned to unlabeled cells.

Fraction of data to use for validation.

Create an instance from torch.utils.data.Dataset.

train_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for train_dataloader()

val_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for val_dataloader()

test_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for test_dataloader()

predict_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for predict_dataloader()

batch_size (int (default: 1)) – Batch size to use for each dataloader. Default is 1. This parameter gets forwarded to the __init__ if the datamodule has such a name defined in its signature.

num_workers (int (default: 0)) – Number of subprocesses to use for data loading. 0 means that the data will be loaded in the main process. Number of CPUs available. This parameter gets forwarded to the __init__ if the datamodule has such a name defined in its signature.

**datamodule_kwargs (Any) – Additional parameters that get passed down to the datamodule’s __init__.

Dataloader for inference with on_before_batch_transfer applied.

Primary way of loading a datamodule from a checkpoint. When Lightning saves a checkpoint it stores the arguments passed to __init__ in the checkpoint under "datamodule_hyper_parameters".

Any arguments specified through **kwargs will override args stored in "datamodule_hyper_parameters".

checkpoint_path (Union[str, Path, IO]) – Path to checkpoint. This can also be a URL, or file-like object

map_location (Union[device, str, int, Callable[[UntypedStorage, str], Optional[UntypedStorage]], dict[Union[device, str, int], Union[device, str, int]], None] (default: None)) – If your checkpoint saved a GPU model and you now load on CPUs or a different number of GPUs, use this to map to the new setup. The behaviour is the same as in torch.load().

hparams_file (Union[str, Path, None] (default: None)) – Optional path to a .yaml or .csv file with hierarchical structure as in this example: dataloader: batch_size: 32 You most likely won’t need this since Lightning will always save the hyperparameters to the checkpoint. However, if your checkpoint weights don’t have the hyperparameters saved, use this method to pass in a .yaml file with the hparams you’d like to use. These will be converted into a dict and passed into your LightningDataModule for use. If your datamodule’s hparams argument is Namespace and .yaml file has hierarchical structure, you need to refactor your datamodule to treat hparams as dict.

Optional path to a .yaml or .csv file with hierarchical structure as in this example:

You most likely won’t need this since Lightning will always save the hyperparameters to the checkpoint. However, if your checkpoint weights don’t have the hyperparameters saved, use this method to pass in a .yaml file with the hparams you’d like to use. These will be converted into a dict and passed into your LightningDataModule for use.

If your datamodule’s hparams argument is Namespace and .yaml file has hierarchical structure, you need to refactor your datamodule to treat hparams as dict.

**kwargs (Any) – Any extra keyword args needed to init the datamodule. Can also be used to override saved hyperparameter values.

LightningDataModule instance with loaded weights and hyperparameters (if available).

load_from_checkpoint is a class method. You must use your LightningDataModule class to call it instead of the LightningDataModule instance, or a TypeError will be raised.

Called when loading a checkpoint, implement to reload datamodule state given datamodule state_dict.

state_dict (dict[str, Any]) – the datamodule state returned by state_dict.

Override to alter or apply batch augmentations to your batch after it is transferred to the device.

To check the current state of execution of this hook you can use self.trainer.training/testing/validating/predicting so that you can add different logic as per your requirement.

batch (Any) – A batch of data that needs to be altered or augmented.

dataloader_idx (int) – The index of the dataloader to which the batch belongs.

on_before_batch_transfer()

transfer_batch_to_device()

Override to alter or apply batch augmentations to your batch before it is transferred to the device.

To check the current state of execution of this hook you can use self.trainer.training/testing/validating/predicting so that you can add different logic as per your requirement.

batch – A batch of data that needs to be altered or augmented.

dataloader_idx (int) – The index of the dataloader to which the batch belongs.

dict[str, Tensor | None]

on_after_batch_transfer()

transfer_batch_to_device()

Called when the trainer execution is interrupted by an exception.

An iterable or collection of iterables specifying prediction samples.

For more information about multiple dataloaders, see this section.

It’s recommended that all data downloads and preparation happen in prepare_data().

Lightning tries to add the correct sampler for distributed and arbitrary hardware There is no need to set it yourself.

A torch.utils.data.DataLoader or a sequence of them specifying prediction samples.

Use this to download and prepare data. Downloading and saving data with multiple processes (distributed settings) will result in corrupted data. Lightning ensures this method is called only within a single process, so you can safely add your downloading logic within.

DO NOT set state to the model (use setup instead) since this is NOT called on every device

In a distributed environment, prepare_data can be called in two ways (using prepare_data_per_node)

Once per node. This is the default and is only called on LOCAL_RANK=0.

Once in total. Only called on GLOBAL_RANK=0.

This is called before requesting the dataloaders:

Save arguments to hparams attribute.

args (Any) – single object of dict, NameSpace or OmegaConf or string names or arguments from class __init__

ignore (Union[Sequence[str], str, None] (default: None)) – an argument name or a list of argument names from class __init__ to be ignored

frame (Optional[FrameType] (default: None)) – a frame object. Default is None

logger (bool (default: True)) – Whether to send the hyperparameters to the logger. Default: True

Called at the beginning of fit (train + validate), validate, test, or predict. This is a good hook when you need to build models dynamically or adjust something about them. This hook is called on every process when using DDP.

stage (str | None (default: None)) – either 'fit', 'validate', 'test', or 'predict'

Called when saving a checkpoint, implement to generate and save datamodule state.

A dictionary containing datamodule state.

Called at the end of fit (train + validate), validate, test, or predict.

stage (str) – either 'fit', 'validate', 'test', or 'predict'

An iterable or collection of iterables specifying test samples.

For more information about multiple dataloaders, see this section.

For data processing use the following pattern:

download in prepare_data()

process and split in setup()

However, the above are only necessary for distributed processing.

do not assign state in prepare_data

Lightning tries to add the correct sampler for distributed and arbitrary hardware. There is no need to set it yourself.

If you don’t need a test dataset and a test_step(), you don’t need to implement this method.

An iterable or collection of iterables specifying training samples.

For more information about multiple dataloaders, see this section.

The dataloader you return will not be reloaded unless you set :paramref:`~lightning.pytorch.trainer.trainer.Trainer.reload_dataloaders_every_n_epochs` to a positive integer.

For data processing use the following pattern:

download in prepare_data()

process and split in setup()

However, the above are only necessary for distributed processing.

do not assign state in prepare_data

Lightning tries to add the correct sampler for distributed and arbitrary hardware. There is no need to set it yourself.

Override this hook if your DataLoader returns tensors wrapped in a custom data structure.

The data types listed below (and any arbitrary nesting of them) are supported out of the box:

torch.Tensor or anything that implements .to(…)

For anything else, you need to define how the data is moved to the target device (CPU, GPU, TPU, …).

This hook should only transfer the data and not modify it, nor should it move the data to any other device than the one passed in as argument (unless you know what you are doing). To check the current state of execution of this hook you can use self.trainer.training/testing/validating/predicting so that you can add different logic as per your requirement.

batch (Any) – A batch of data that needs to be transferred to a new device.

device (device) – The target device as defined in PyTorch.

dataloader_idx (int) – The index of the dataloader to which the batch belongs.

A reference to the data on the new device.

move_data_to_device()

apply_to_collection()

An iterable or collection of iterables specifying validation samples.

For more information about multiple dataloaders, see this section.

The dataloader you return will not be reloaded unless you set :paramref:`~lightning.pytorch.trainer.trainer.Trainer.reload_dataloaders_every_n_epochs` to a positive integer.

It’s recommended that all data downloads and preparation happen in prepare_data().

Lightning tries to add the correct sampler for distributed and arbitrary hardware There is no need to set it yourself.

If you don’t need a validation dataset and a validation_step(), you don’t need to implement this method.

scvi.dataloaders.MappedCollectionDataModule

scvi.distributions.Poisson

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
TileDBDataModule
```

Example 2 (unknown):
```unknown
TileDBDataModule.CHECKPOINT_HYPER_PARAMS_KEY
```

Example 3 (unknown):
```unknown
TileDBDataModule.CHECKPOINT_HYPER_PARAMS_NAME
```

Example 4 (unknown):
```unknown
TileDBDataModule.CHECKPOINT_HYPER_PARAMS_TYPE
```

Example 5 (unknown):
```unknown
TileDBDataModule.extra_categorical_covs
```

Example 6 (unknown):
```unknown
TileDBDataModule.extra_continuous_covs
```

Example 7 (unknown):
```unknown
TileDBDataModule.hparams
```

Example 8 (unknown):
```unknown
TileDBDataModule.hparams_initial
```

Example 9 (unknown):
```unknown
TileDBDataModule.labels_mapping
```

Example 10 (unknown):
```unknown
TileDBDataModule.n_batch
```

Example 11 (unknown):
```unknown
TileDBDataModule.n_labels
```

Example 12 (unknown):
```unknown
TileDBDataModule.n_obs
```

Example 13 (unknown):
```unknown
TileDBDataModule.n_samples
```

Example 14 (unknown):
```unknown
TileDBDataModule.n_vars
```

Example 15 (unknown):
```unknown
TileDBDataModule.name
```

Example 16 (unknown):
```unknown
TileDBDataModule.registry
```

Example 17 (unknown):
```unknown
TileDBDataModule.samples_mapping
```

Example 18 (unknown):
```unknown
TileDBDataModule.split_seed
```

Example 19 (unknown):
```unknown
TileDBDataModule.train_size
```

Example 20 (unknown):
```unknown
TileDBDataModule.unlabeled_category
```

Example 21 (unknown):
```unknown
TileDBDataModule.validation_size
```

Example 22 (unknown):
```unknown
TileDBDataModule.from_datasets()
```

Example 23 (unknown):
```unknown
TileDBDataModule.inference_dataloader()
```

Example 24 (unknown):
```unknown
TileDBDataModule.load_from_checkpoint()
```

Example 25 (unknown):
```unknown
TileDBDataModule.load_state_dict()
```

Example 26 (unknown):
```unknown
TileDBDataModule.on_after_batch_transfer()
```

Example 27 (unknown):
```unknown
TileDBDataModule.on_before_batch_transfer()
```

Example 28 (unknown):
```unknown
TileDBDataModule.on_exception()
```

Example 29 (unknown):
```unknown
TileDBDataModule.predict_dataloader()
```

Example 30 (unknown):
```unknown
TileDBDataModule.prepare_data()
```

Example 31 (unknown):
```unknown
TileDBDataModule.save_hyperparameters()
```

Example 32 (unknown):
```unknown
TileDBDataModule.setup()
```

Example 33 (unknown):
```unknown
TileDBDataModule.state_dict()
```

Example 34 (unknown):
```unknown
TileDBDataModule.teardown()
```

Example 35 (unknown):
```unknown
TileDBDataModule.test_dataloader()
```

Example 36 (unknown):
```unknown
TileDBDataModule.train_dataloader()
```

Example 37 (unknown):
```unknown
TileDBDataModule.transfer_batch_to_device()
```

Example 38 (unknown):
```unknown
TileDBDataModule.val_dataloader()
```

Example 39 (unknown):
```unknown
CHECKPOINT_HYPER_PARAMS_KEY
```

Example 40 (unknown):
```unknown
CHECKPOINT_HYPER_PARAMS_NAME
```

Example 41 (unknown):
```unknown
CHECKPOINT_HYPER_PARAMS_TYPE
```

Example 42 (unknown):
```unknown
extra_categorical_covs
```

Example 43 (unknown):
```unknown
extra_continuous_covs
```

Example 44 (unknown):
```unknown
save_hyperparameters()
```

Example 45 (unknown):
```unknown
hparams_initial
```

Example 46 (unknown):
```unknown
save_hyperparameters()
```

Example 47 (unknown):
```unknown
labels_mapping
```

Example 48 (unknown):
```unknown
samples_mapping
```

Example 49 (unknown):
```unknown
unlabeled_category
```

Example 50 (unknown):
```unknown
validation_size
```

Example 51 (unknown):
```unknown
from_datasets
```

Example 52 (unknown):
```unknown
inference_dataloader
```

Example 53 (unknown):
```unknown
load_from_checkpoint
```

Example 54 (unknown):
```unknown
load_state_dict
```

Example 55 (unknown):
```unknown
on_after_batch_transfer
```

Example 56 (unknown):
```unknown
on_before_batch_transfer
```

Example 57 (unknown):
```unknown
on_exception
```

Example 58 (unknown):
```unknown
predict_dataloader
```

Example 59 (unknown):
```unknown
prepare_data
```

Example 60 (unknown):
```unknown
save_hyperparameters
```

Example 61 (unknown):
```unknown
test_dataloader
```

Example 62 (unknown):
```unknown
train_dataloader
```

Example 63 (unknown):
```unknown
transfer_batch_to_device
```

Example 64 (unknown):
```unknown
val_dataloader
```

Example 65 (unknown):
```unknown
save_hyperparameters()
```

Example 66 (unknown):
```unknown
hparams_initial
```

Example 67 (unknown):
```unknown
save_hyperparameters()
```

Example 68 (unknown):
```unknown
LightningDataModule
```

Example 69 (unknown):
```unknown
"datamodule_hyper_parameters"
```

Example 70 (unknown):
```unknown
"datamodule_hyper_parameters"
```

Example 71 (unknown):
```unknown
UntypedStorage
```

Example 72 (unknown):
```unknown
UntypedStorage
```

Example 73 (unknown):
```unknown
torch.load()
```

Example 74 (unknown):
```unknown
dataloader:
    batch_size: 32
```

Example 75 (unknown):
```unknown
dataloader:
    batch_size: 32
```

Example 76 (unknown):
```unknown
LightningDataModule
```

Example 77 (unknown):
```unknown
LightningDataModule
```

Example 78 (unknown):
```unknown
load_from_checkpoint
```

Example 79 (unknown):
```unknown
LightningDataModule
```

Example 80 (unknown):
```unknown
LightningDataModule
```

Example 81 (python):
```python
# load weights without mapping ...
datamodule = MyLightningDataModule.load_from_checkpoint('path/to/checkpoint.ckpt')

# or load weights and hyperparameters from separate files.
datamodule = MyLightningDataModule.load_from_checkpoint(
    'path/to/checkpoint.ckpt',
    hparams_file='/path/to/hparams_file.yaml'
)

# override some of the params with new values
datamodule = MyLightningDataModule.load_from_checkpoint(
    PATH,
    batch_size=32,
    num_workers=10,
)
```

Example 82 (python):
```python
# load weights without mapping ...
datamodule = MyLightningDataModule.load_from_checkpoint('path/to/checkpoint.ckpt')

# or load weights and hyperparameters from separate files.
datamodule = MyLightningDataModule.load_from_checkpoint(
    'path/to/checkpoint.ckpt',
    hparams_file='/path/to/hparams_file.yaml'
)

# override some of the params with new values
datamodule = MyLightningDataModule.load_from_checkpoint(
    PATH,
    batch_size=32,
    num_workers=10,
)
```

Example 83 (unknown):
```unknown
self.trainer.training/testing/validating/predicting
```

Example 84 (python):
```python
def on_after_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = gpu_transforms(batch['x'])
    return batch
```

Example 85 (python):
```python
def on_after_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = gpu_transforms(batch['x'])
    return batch
```

Example 86 (unknown):
```unknown
on_before_batch_transfer()
```

Example 87 (unknown):
```unknown
transfer_batch_to_device()
```

Example 88 (unknown):
```unknown
self.trainer.training/testing/validating/predicting
```

Example 89 (python):
```python
def on_before_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = transforms(batch['x'])
    return batch
```

Example 90 (python):
```python
def on_before_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = transforms(batch['x'])
    return batch
```

Example 91 (unknown):
```unknown
on_after_batch_transfer()
```

Example 92 (unknown):
```unknown
transfer_batch_to_device()
```

Example 93 (unknown):
```unknown
prepare_data()
```

Example 94 (unknown):
```unknown
prepare_data()
```

Example 95 (unknown):
```unknown
torch.utils.data.DataLoader
```

Example 96 (python):
```python
def prepare_data(self):
    # good
    download_data()
    tokenize()
    etc()

    # bad
    self.split = data_split
    self.some_state = some_other_state()
```

Example 97 (python):
```python
def prepare_data(self):
    # good
    download_data()
    tokenize()
    etc()

    # bad
    self.split = data_split
    self.some_state = some_other_state()
```

Example 98 (unknown):
```unknown
prepare_data
```

Example 99 (python):
```python
# DEFAULT
# called once per node on LOCAL_RANK=0 of that node
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = True


# call on GLOBAL_RANK=0 (great for shared file systems)
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = False
```

Example 100 (python):
```python
# DEFAULT
# called once per node on LOCAL_RANK=0 of that node
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = True


# call on GLOBAL_RANK=0 (great for shared file systems)
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = False
```

Example 101 (unknown):
```unknown
model.prepare_data()
initialize_distributed()
model.setup(stage)
model.train_dataloader()
model.val_dataloader()
model.test_dataloader()
model.predict_dataloader()
```

Example 102 (unknown):
```unknown
model.prepare_data()
initialize_distributed()
model.setup(stage)
model.train_dataloader()
model.val_dataloader()
model.test_dataloader()
model.predict_dataloader()
```

Example 103 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # manually assign arguments
...         self.save_hyperparameters('arg1', 'arg3')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 104 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # manually assign arguments
...         self.save_hyperparameters('arg1', 'arg3')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 105 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class AutomaticArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # equivalent automatic
...         self.save_hyperparameters()
...     def forward(self, *args, **kwargs):
...         ...
>>> model = AutomaticArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg2": abc
"arg3": 3.14
```

Example 106 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class AutomaticArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # equivalent automatic
...         self.save_hyperparameters()
...     def forward(self, *args, **kwargs):
...         ...
>>> model = AutomaticArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg2": abc
"arg3": 3.14
```

Example 107 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class SingleArgModel(HyperparametersMixin):
...     def __init__(self, params):
...         super().__init__()
...         # manually assign single argument
...         self.save_hyperparameters(params)
...     def forward(self, *args, **kwargs):
...         ...
>>> model = SingleArgModel(Namespace(p1=1, p2='abc', p3=3.14))
>>> model.hparams
"p1": 1
"p2": abc
"p3": 3.14
```

Example 108 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class SingleArgModel(HyperparametersMixin):
...     def __init__(self, params):
...         super().__init__()
...         # manually assign single argument
...         self.save_hyperparameters(params)
...     def forward(self, *args, **kwargs):
...         ...
>>> model = SingleArgModel(Namespace(p1=1, p2='abc', p3=3.14))
>>> model.hparams
"p1": 1
"p2": abc
"p3": 3.14
```

Example 109 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # pass argument(s) to ignore as a string or in a list
...         self.save_hyperparameters(ignore='arg2')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 110 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # pass argument(s) to ignore as a string or in a list
...         self.save_hyperparameters(ignore='arg2')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 111 (python):
```python
class LitModel(...):
    def __init__(self):
        self.l1 = None

    def prepare_data(self):
        download_data()
        tokenize()

        # don't do this
        self.something = else

    def setup(self, stage):
        data = load_data(...)
        self.l1 = nn.Linear(28, data.num_classes)
```

Example 112 (python):
```python
class LitModel(...):
    def __init__(self):
        self.l1 = None

    def prepare_data(self):
        download_data()
        tokenize()

        # don't do this
        self.something = else

    def setup(self, stage):
        data = load_data(...)
        self.l1 = nn.Linear(28, data.num_classes)
```

Example 113 (unknown):
```unknown
prepare_data()
```

Example 114 (unknown):
```unknown
prepare_data()
```

Example 115 (unknown):
```unknown
test_step()
```

Example 116 (unknown):
```unknown
prepare_data()
```

Example 117 (unknown):
```unknown
prepare_data()
```

Example 118 (unknown):
```unknown
torch.Tensor
```

Example 119 (unknown):
```unknown
self.trainer.training/testing/validating/predicting
```

Example 120 (python):
```python
def transfer_batch_to_device(self, batch, device, dataloader_idx):
    if isinstance(batch, CustomBatch):
        # move all tensors in your custom data structure to the device
        batch.samples = batch.samples.to(device)
        batch.targets = batch.targets.to(device)
    elif dataloader_idx == 0:
        # skip device transfer for the first dataloader or anything you wish
        pass
    else:
        batch = super().transfer_batch_to_device(batch, device, dataloader_idx)
    return batch
```

Example 121 (python):
```python
def transfer_batch_to_device(self, batch, device, dataloader_idx):
    if isinstance(batch, CustomBatch):
        # move all tensors in your custom data structure to the device
        batch.samples = batch.samples.to(device)
        batch.targets = batch.targets.to(device)
    elif dataloader_idx == 0:
        # skip device transfer for the first dataloader or anything you wish
        pass
    else:
        batch = super().transfer_batch_to_device(batch, device, dataloader_idx)
    return batch
```

Example 122 (unknown):
```unknown
move_data_to_device()
```

Example 123 (unknown):
```unknown
apply_to_collection()
```

Example 124 (unknown):
```unknown
prepare_data()
```

Example 125 (unknown):
```unknown
prepare_data()
```

Example 126 (unknown):
```unknown
validation_step()
```

Example 127 (unknown):
```unknown
TileDBDataModule
```

Example 128 (unknown):
```unknown
TileDBDataModule.CHECKPOINT_HYPER_PARAMS_KEY
```

Example 129 (unknown):
```unknown
TileDBDataModule.CHECKPOINT_HYPER_PARAMS_NAME
```

Example 130 (unknown):
```unknown
TileDBDataModule.CHECKPOINT_HYPER_PARAMS_TYPE
```

Example 131 (unknown):
```unknown
TileDBDataModule.extra_categorical_covs
```

Example 132 (unknown):
```unknown
TileDBDataModule.extra_continuous_covs
```

Example 133 (unknown):
```unknown
TileDBDataModule.hparams
```

Example 134 (unknown):
```unknown
TileDBDataModule.hparams_initial
```

Example 135 (unknown):
```unknown
TileDBDataModule.labels_mapping
```

Example 136 (unknown):
```unknown
TileDBDataModule.n_batch
```

Example 137 (unknown):
```unknown
TileDBDataModule.n_labels
```

Example 138 (unknown):
```unknown
TileDBDataModule.n_obs
```

Example 139 (unknown):
```unknown
TileDBDataModule.n_samples
```

Example 140 (unknown):
```unknown
TileDBDataModule.n_vars
```

Example 141 (unknown):
```unknown
TileDBDataModule.name
```

Example 142 (unknown):
```unknown
TileDBDataModule.registry
```

Example 143 (unknown):
```unknown
TileDBDataModule.samples_mapping
```

Example 144 (unknown):
```unknown
TileDBDataModule.split_seed
```

Example 145 (unknown):
```unknown
TileDBDataModule.train_size
```

Example 146 (unknown):
```unknown
TileDBDataModule.unlabeled_category
```

Example 147 (unknown):
```unknown
TileDBDataModule.validation_size
```

Example 148 (unknown):
```unknown
TileDBDataModule.from_datasets()
```

Example 149 (unknown):
```unknown
TileDBDataModule.inference_dataloader()
```

Example 150 (unknown):
```unknown
TileDBDataModule.load_from_checkpoint()
```

Example 151 (unknown):
```unknown
TileDBDataModule.load_state_dict()
```

Example 152 (unknown):
```unknown
TileDBDataModule.on_after_batch_transfer()
```

Example 153 (unknown):
```unknown
TileDBDataModule.on_before_batch_transfer()
```

Example 154 (unknown):
```unknown
TileDBDataModule.on_exception()
```

Example 155 (unknown):
```unknown
TileDBDataModule.predict_dataloader()
```

Example 156 (unknown):
```unknown
TileDBDataModule.prepare_data()
```

Example 157 (unknown):
```unknown
TileDBDataModule.save_hyperparameters()
```

Example 158 (unknown):
```unknown
TileDBDataModule.setup()
```

Example 159 (unknown):
```unknown
TileDBDataModule.state_dict()
```

Example 160 (unknown):
```unknown
TileDBDataModule.teardown()
```

Example 161 (unknown):
```unknown
TileDBDataModule.test_dataloader()
```

Example 162 (unknown):
```unknown
TileDBDataModule.train_dataloader()
```

Example 163 (unknown):
```unknown
TileDBDataModule.transfer_batch_to_device()
```

Example 164 (unknown):
```unknown
TileDBDataModule.val_dataloader()
```

---

## scvi.data.fields.LabelsWithUnlabeledObsField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.LabelsWithUnlabeledObsField.html

**Contents:**
- scvi.data.fields.LabelsWithUnlabeledObsField
- Contents
- scvi.data.fields.LabelsWithUnlabeledObsField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

An AnnDataField for labels which include explicitly unlabeled cells.

Remaps the unlabeled category to the final index if present in labels. The unlabeled category is a specific category name specified by the user.

registry_key (str) – Key to register field under in data registry.

obs_key (str | None) – Key to access the field in the AnnData obs mapping. If None, defaults to registry_key.

unlabeled_category (str | int | float) – Value assigned to unlabeled cells.

CATEGORICAL_MAPPING_KEY

The key of the data field within the relevant AnnData attribute.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(state_registry)

register_field(adata)

transfer_field(state_registry, adata_target)

validate_field(adata)

view_state_registry(state_registry)

The modality key of the data field within the MuData (if applicable).

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

scvi.data.fields.StringUnsField

scvi.data.fields.BaseMuDataWrapperClass

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
LabelsWithUnlabeledObsField
```

Example 2 (unknown):
```unknown
LabelsWithUnlabeledObsField.CATEGORICAL_MAPPING_KEY
```

Example 3 (unknown):
```unknown
LabelsWithUnlabeledObsField.ORIGINAL_ATTR_KEY
```

Example 4 (unknown):
```unknown
LabelsWithUnlabeledObsField.UNLABELED_CATEGORY
```

Example 5 (unknown):
```unknown
LabelsWithUnlabeledObsField.attr_key
```

Example 6 (unknown):
```unknown
LabelsWithUnlabeledObsField.attr_name
```

Example 7 (unknown):
```unknown
LabelsWithUnlabeledObsField.is_empty
```

Example 8 (unknown):
```unknown
LabelsWithUnlabeledObsField.mod_key
```

Example 9 (unknown):
```unknown
LabelsWithUnlabeledObsField.registry_key
```

Example 10 (unknown):
```unknown
LabelsWithUnlabeledObsField.get_data_registry()
```

Example 11 (unknown):
```unknown
LabelsWithUnlabeledObsField.get_field_data()
```

Example 12 (unknown):
```unknown
LabelsWithUnlabeledObsField.get_summary_stats()
```

Example 13 (unknown):
```unknown
LabelsWithUnlabeledObsField.register_field()
```

Example 14 (unknown):
```unknown
LabelsWithUnlabeledObsField.transfer_field()
```

Example 15 (unknown):
```unknown
LabelsWithUnlabeledObsField.validate_field()
```

Example 16 (unknown):
```unknown
LabelsWithUnlabeledObsField.view_state_registry()
```

Example 17 (unknown):
```unknown
CATEGORICAL_MAPPING_KEY
```

Example 18 (unknown):
```unknown
ORIGINAL_ATTR_KEY
```

Example 19 (unknown):
```unknown
UNLABELED_CATEGORY
```

Example 20 (unknown):
```unknown
registry_key
```

Example 21 (unknown):
```unknown
get_data_registry
```

Example 22 (unknown):
```unknown
get_field_data
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
register_field
```

Example 25 (unknown):
```unknown
transfer_field
```

Example 26 (unknown):
```unknown
validate_field
```

Example 27 (unknown):
```unknown
view_state_registry
```

Example 28 (unknown):
```unknown
LabelsWithUnlabeledObsField
```

Example 29 (unknown):
```unknown
LabelsWithUnlabeledObsField.CATEGORICAL_MAPPING_KEY
```

Example 30 (unknown):
```unknown
LabelsWithUnlabeledObsField.ORIGINAL_ATTR_KEY
```

Example 31 (unknown):
```unknown
LabelsWithUnlabeledObsField.UNLABELED_CATEGORY
```

Example 32 (unknown):
```unknown
LabelsWithUnlabeledObsField.attr_key
```

Example 33 (unknown):
```unknown
LabelsWithUnlabeledObsField.attr_name
```

Example 34 (unknown):
```unknown
LabelsWithUnlabeledObsField.is_empty
```

Example 35 (unknown):
```unknown
LabelsWithUnlabeledObsField.mod_key
```

Example 36 (unknown):
```unknown
LabelsWithUnlabeledObsField.registry_key
```

Example 37 (unknown):
```unknown
LabelsWithUnlabeledObsField.get_data_registry()
```

Example 38 (unknown):
```unknown
LabelsWithUnlabeledObsField.get_field_data()
```

Example 39 (unknown):
```unknown
LabelsWithUnlabeledObsField.get_summary_stats()
```

Example 40 (unknown):
```unknown
LabelsWithUnlabeledObsField.register_field()
```

Example 41 (unknown):
```unknown
LabelsWithUnlabeledObsField.transfer_field()
```

Example 42 (unknown):
```unknown
LabelsWithUnlabeledObsField.validate_field()
```

Example 43 (unknown):
```unknown
LabelsWithUnlabeledObsField.view_state_registry()
```

---

## scvi.dataloaders.SemiSupervisedDataLoader — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataLoader.html

**Contents:**
- scvi.dataloaders.SemiSupervisedDataLoader
- Contents
- scvi.dataloaders.SemiSupervisedDataLoader#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

DataLoader that supports semisupervised training.

adata_manager (AnnDataManager) – AnnDataManager object that has been created via setup_anndata.

n_samples_per_label (int | None (default: None)) – Number of subsamples for each label class to sample per epoch. By default, there is no label subsampling.

indices (list[int] | None (default: None)) – The indices of the observations in the adata to load

shuffle (bool (default: False)) – Whether the data should be shuffled

batch_size (int (default: 128)) – minibatch size to load each iteration

data_and_attributes (dict | None (default: None)) – Dictionary with keys representing keys in data registry (adata_manager.data_registry) and value equal to desired numpy loading type (later made into torch tensor). If None, defaults to all registered data.

data_loader_kwargs – Keyword arguments for DataLoader

multiprocessing_context

check_worker_number_rationality()

Resamples the labeled data.

Subsamples each label class by taking up to n_samples_per_label samples per class.

Resamples the labeled data.

Subsamples each label class by taking up to n_samples_per_label samples per class.

scvi.dataloaders.DataSplitter

scvi.dataloaders.SemiSupervisedDataSplitter

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
SemiSupervisedDataLoader
```

Example 2 (unknown):
```unknown
SemiSupervisedDataLoader.multiprocessing_context
```

Example 3 (unknown):
```unknown
SemiSupervisedDataLoader.dataset
```

Example 4 (unknown):
```unknown
SemiSupervisedDataLoader.batch_size
```

Example 5 (unknown):
```unknown
SemiSupervisedDataLoader.num_workers
```

Example 6 (unknown):
```unknown
SemiSupervisedDataLoader.pin_memory
```

Example 7 (unknown):
```unknown
SemiSupervisedDataLoader.drop_last
```

Example 8 (unknown):
```unknown
SemiSupervisedDataLoader.timeout
```

Example 9 (unknown):
```unknown
SemiSupervisedDataLoader.sampler
```

Example 10 (unknown):
```unknown
SemiSupervisedDataLoader.pin_memory_device
```

Example 11 (unknown):
```unknown
SemiSupervisedDataLoader.prefetch_factor
```

Example 12 (unknown):
```unknown
SemiSupervisedDataLoader.check_worker_number_rationality()
```

Example 13 (unknown):
```unknown
SemiSupervisedDataLoader.resample_labels()
```

Example 14 (unknown):
```unknown
SemiSupervisedDataLoader.subsample_labels()
```

Example 15 (unknown):
```unknown
AnnDataManager
```

Example 16 (unknown):
```unknown
AnnDataManager
```

Example 17 (unknown):
```unknown
setup_anndata
```

Example 18 (unknown):
```unknown
multiprocessing_context
```

Example 19 (unknown):
```unknown
num_workers
```

Example 20 (unknown):
```unknown
pin_memory_device
```

Example 21 (unknown):
```unknown
prefetch_factor
```

Example 22 (unknown):
```unknown
check_worker_number_rationality
```

Example 23 (unknown):
```unknown
resample_labels
```

Example 24 (unknown):
```unknown
subsample_labels
```

Example 25 (unknown):
```unknown
SemiSupervisedDataLoader
```

Example 26 (unknown):
```unknown
SemiSupervisedDataLoader.multiprocessing_context
```

Example 27 (unknown):
```unknown
SemiSupervisedDataLoader.dataset
```

Example 28 (unknown):
```unknown
SemiSupervisedDataLoader.batch_size
```

Example 29 (unknown):
```unknown
SemiSupervisedDataLoader.num_workers
```

Example 30 (unknown):
```unknown
SemiSupervisedDataLoader.pin_memory
```

Example 31 (unknown):
```unknown
SemiSupervisedDataLoader.drop_last
```

Example 32 (unknown):
```unknown
SemiSupervisedDataLoader.timeout
```

Example 33 (unknown):
```unknown
SemiSupervisedDataLoader.sampler
```

Example 34 (unknown):
```unknown
SemiSupervisedDataLoader.pin_memory_device
```

Example 35 (unknown):
```unknown
SemiSupervisedDataLoader.prefetch_factor
```

Example 36 (unknown):
```unknown
SemiSupervisedDataLoader.check_worker_number_rationality()
```

Example 37 (unknown):
```unknown
SemiSupervisedDataLoader.resample_labels()
```

Example 38 (unknown):
```unknown
SemiSupervisedDataLoader.subsample_labels()
```

---

## scvi.data.fields.CategoricalObsField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.CategoricalObsField.html

**Contents:**
- scvi.data.fields.CategoricalObsField
- Contents
- scvi.data.fields.CategoricalObsField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

An AnnDataField for categorical .obs attributes in the AnnData data structure.

CATEGORICAL_MAPPING_KEY

The key of the data field within the relevant AnnData attribute.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(state_registry)

register_field(adata)

transfer_field(state_registry, adata_target)

Transfer field from registry to target AnnData.

validate_field(adata)

view_state_registry(state_registry)

The modality key of the data field within the MuData (if applicable).

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Transfer field from registry to target AnnData.

scvi.data.fields.LayerField

scvi.data.fields.CategoricalVarField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
CategoricalObsField
```

Example 2 (unknown):
```unknown
CategoricalObsField.CATEGORICAL_MAPPING_KEY
```

Example 3 (unknown):
```unknown
CategoricalObsField.ORIGINAL_ATTR_KEY
```

Example 4 (unknown):
```unknown
CategoricalObsField.attr_key
```

Example 5 (unknown):
```unknown
CategoricalObsField.attr_name
```

Example 6 (unknown):
```unknown
CategoricalObsField.is_empty
```

Example 7 (unknown):
```unknown
CategoricalObsField.mod_key
```

Example 8 (unknown):
```unknown
CategoricalObsField.registry_key
```

Example 9 (unknown):
```unknown
CategoricalObsField.get_data_registry()
```

Example 10 (unknown):
```unknown
CategoricalObsField.get_field_data()
```

Example 11 (unknown):
```unknown
CategoricalObsField.get_summary_stats()
```

Example 12 (unknown):
```unknown
CategoricalObsField.register_field()
```

Example 13 (unknown):
```unknown
CategoricalObsField.transfer_field()
```

Example 14 (unknown):
```unknown
CategoricalObsField.validate_field()
```

Example 15 (unknown):
```unknown
CategoricalObsField.view_state_registry()
```

Example 16 (unknown):
```unknown
CATEGORICAL_MAPPING_KEY
```

Example 17 (unknown):
```unknown
ORIGINAL_ATTR_KEY
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_summary_stats
```

Example 22 (unknown):
```unknown
register_field
```

Example 23 (unknown):
```unknown
transfer_field
```

Example 24 (unknown):
```unknown
validate_field
```

Example 25 (unknown):
```unknown
view_state_registry
```

Example 26 (unknown):
```unknown
CategoricalObsField
```

Example 27 (unknown):
```unknown
CategoricalObsField.CATEGORICAL_MAPPING_KEY
```

Example 28 (unknown):
```unknown
CategoricalObsField.ORIGINAL_ATTR_KEY
```

Example 29 (unknown):
```unknown
CategoricalObsField.attr_key
```

Example 30 (unknown):
```unknown
CategoricalObsField.attr_name
```

Example 31 (unknown):
```unknown
CategoricalObsField.is_empty
```

Example 32 (unknown):
```unknown
CategoricalObsField.mod_key
```

Example 33 (unknown):
```unknown
CategoricalObsField.registry_key
```

Example 34 (unknown):
```unknown
CategoricalObsField.get_data_registry()
```

Example 35 (unknown):
```unknown
CategoricalObsField.get_field_data()
```

Example 36 (unknown):
```unknown
CategoricalObsField.get_summary_stats()
```

Example 37 (unknown):
```unknown
CategoricalObsField.register_field()
```

Example 38 (unknown):
```unknown
CategoricalObsField.transfer_field()
```

Example 39 (unknown):
```unknown
CategoricalObsField.validate_field()
```

Example 40 (unknown):
```unknown
CategoricalObsField.view_state_registry()
```

---

## scvi.data.AnnTorchDataset — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.AnnTorchDataset.html

**Contents:**
- scvi.data.AnnTorchDataset
- Contents
- scvi.data.AnnTorchDataset#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Extension of Dataset for AnnData objects.

adata_manager (AnnDataManager) – AnnDataManager object with a registered AnnData object.

getitem_tensors (list | dict[str, type] | None (default: None)) – Specifies the keys in the data registry (adata_manager.data_registry) to return in __getitem__. One of the following: dict: Keys correspond to keys in the data registry and values correspond to the desired dtype of the returned data. * list: Elements correspond to keys in the data registry. Continuous data will be returned as float32 and discrete data will be returned as int64. * None: All registered data will be returned. Continuous data will be returned as float32 and discrete data will be returned as int64.

Specifies the keys in the data registry (adata_manager.data_registry) to return in __getitem__. One of the following:

dict: Keys correspond to keys in the data registry and values correspond to the

desired dtype of the returned data. * list: Elements correspond to keys in the data registry. Continuous data will be returned as float32 and discrete data will be returned as int64. * None: All registered data will be returned. Continuous data will be returned as float32 and discrete data will be returned as int64.

load_sparse_tensor (bool (default: False)) – EXPERIMENTAL If True, loads data with sparse CSR or CSC layout as a Tensor with the same layout. Can lead to speedups in data transfers to GPUs, depending on the sparsity of the data.

Dictionary of data tensors.

Keys and corresponding dtype of data to fetch in __getitem__.

Keys in the data registry.

Dictionary of data tensors.

First time this is accessed, data is fetched from the underlying AnnData object. Subsequent accesses will return the cached dictionary.

Keys and corresponding dtype of data to fetch in __getitem__.

Keys in the data registry.

scvi.data.fields.MuDataCategoricalJointVarField

scvi.dataloaders.AnnDataLoader

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
AnnTorchDataset
```

Example 2 (unknown):
```unknown
AnnTorchDataset.data
```

Example 3 (unknown):
```unknown
AnnTorchDataset.keys_and_dtypes
```

Example 4 (unknown):
```unknown
AnnTorchDataset.registered_keys
```

Example 5 (unknown):
```unknown
AnnDataManager
```

Example 6 (unknown):
```unknown
AnnDataManager
```

Example 7 (python):
```python
adata_manager.data_registry
```

Example 8 (unknown):
```unknown
__getitem__
```

Example 9 (unknown):
```unknown
EXPERIMENTAL
```

Example 10 (unknown):
```unknown
keys_and_dtypes
```

Example 11 (unknown):
```unknown
__getitem__
```

Example 12 (unknown):
```unknown
registered_keys
```

Example 13 (unknown):
```unknown
__getitem__
```

Example 14 (unknown):
```unknown
AnnTorchDataset
```

Example 15 (unknown):
```unknown
AnnTorchDataset.data
```

Example 16 (unknown):
```unknown
AnnTorchDataset.keys_and_dtypes
```

Example 17 (unknown):
```unknown
AnnTorchDataset.registered_keys
```

---

## scvi.data.fields.CategoricalJointVarField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.CategoricalJointVarField.html

**Contents:**
- scvi.data.fields.CategoricalJointVarField
- Contents
- scvi.data.fields.CategoricalJointVarField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

An AnnDataField for a collection of categorical .var fields in AnnData.

The key of the data field within the relevant AnnData attribute.

List of .obs or .var keys that make up this joint field.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(_state_registry)

register_field(adata)

transfer_field(state_registry, adata_target)

validate_field(adata)

view_state_registry(state_registry)

View the state registry.

List of .obs or .var keys that make up this joint field.

The modality key of the data field within the MuData (if applicable).

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

View the state registry.

scvi.data.fields.CategoricalJointObsField

scvi.data.fields.ObsmField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
CategoricalJointVarField
```

Example 2 (unknown):
```unknown
CategoricalJointVarField.FIELD_KEYS_KEY
```

Example 3 (unknown):
```unknown
CategoricalJointVarField.MAPPINGS_KEY
```

Example 4 (unknown):
```unknown
CategoricalJointVarField.N_CATS_PER_KEY
```

Example 5 (unknown):
```unknown
CategoricalJointVarField.attr_key
```

Example 6 (unknown):
```unknown
CategoricalJointVarField.attr_keys
```

Example 7 (unknown):
```unknown
CategoricalJointVarField.attr_name
```

Example 8 (unknown):
```unknown
CategoricalJointVarField.is_empty
```

Example 9 (unknown):
```unknown
CategoricalJointVarField.mod_key
```

Example 10 (unknown):
```unknown
CategoricalJointVarField.registry_key
```

Example 11 (unknown):
```unknown
CategoricalJointVarField.required
```

Example 12 (unknown):
```unknown
CategoricalJointVarField.source_attr_name
```

Example 13 (unknown):
```unknown
CategoricalJointVarField.get_data_registry()
```

Example 14 (unknown):
```unknown
CategoricalJointVarField.get_field_data()
```

Example 15 (unknown):
```unknown
CategoricalJointVarField.get_summary_stats()
```

Example 16 (unknown):
```unknown
CategoricalJointVarField.register_field()
```

Example 17 (unknown):
```unknown
CategoricalJointVarField.transfer_field()
```

Example 18 (unknown):
```unknown
CategoricalJointVarField.validate_field()
```

Example 19 (unknown):
```unknown
CategoricalJointVarField.view_state_registry()
```

Example 20 (unknown):
```unknown
FIELD_KEYS_KEY
```

Example 21 (unknown):
```unknown
MAPPINGS_KEY
```

Example 22 (unknown):
```unknown
N_CATS_PER_KEY
```

Example 23 (unknown):
```unknown
registry_key
```

Example 24 (unknown):
```unknown
source_attr_name
```

Example 25 (unknown):
```unknown
get_data_registry
```

Example 26 (unknown):
```unknown
get_field_data
```

Example 27 (unknown):
```unknown
get_summary_stats
```

Example 28 (unknown):
```unknown
register_field
```

Example 29 (unknown):
```unknown
transfer_field
```

Example 30 (unknown):
```unknown
validate_field
```

Example 31 (unknown):
```unknown
view_state_registry
```

Example 32 (unknown):
```unknown
CategoricalJointVarField
```

Example 33 (unknown):
```unknown
CategoricalJointVarField.FIELD_KEYS_KEY
```

Example 34 (unknown):
```unknown
CategoricalJointVarField.MAPPINGS_KEY
```

Example 35 (unknown):
```unknown
CategoricalJointVarField.N_CATS_PER_KEY
```

Example 36 (unknown):
```unknown
CategoricalJointVarField.attr_key
```

Example 37 (unknown):
```unknown
CategoricalJointVarField.attr_keys
```

Example 38 (unknown):
```unknown
CategoricalJointVarField.attr_name
```

Example 39 (unknown):
```unknown
CategoricalJointVarField.is_empty
```

Example 40 (unknown):
```unknown
CategoricalJointVarField.mod_key
```

Example 41 (unknown):
```unknown
CategoricalJointVarField.registry_key
```

Example 42 (unknown):
```unknown
CategoricalJointVarField.required
```

Example 43 (unknown):
```unknown
CategoricalJointVarField.source_attr_name
```

Example 44 (unknown):
```unknown
CategoricalJointVarField.get_data_registry()
```

Example 45 (unknown):
```unknown
CategoricalJointVarField.get_field_data()
```

Example 46 (unknown):
```unknown
CategoricalJointVarField.get_summary_stats()
```

Example 47 (unknown):
```unknown
CategoricalJointVarField.register_field()
```

Example 48 (unknown):
```unknown
CategoricalJointVarField.transfer_field()
```

Example 49 (unknown):
```unknown
CategoricalJointVarField.validate_field()
```

Example 50 (unknown):
```unknown
CategoricalJointVarField.view_state_registry()
```

---

## scvi.data.add_dna_sequence — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.add_dna_sequence.html

**Contents:**
- scvi.data.add_dna_sequence
- Contents
- scvi.data.add_dna_sequence#

Add DNA sequence to AnnData object.

Uses genomepy under the hood to download the genome.

adata (AnnData) – AnnData object with chromatin accessiblity data

seq_len (int (default: 1344)) – Length of DNA sequence to extract around peak center. Defaults to value used in scBasset.

genome_name (str (default: 'hg38')) – Name of genome to use, installed with genomepy

genome_dir (Path | None (default: None)) – Directory to install genome to, if not already installed

genome_provider (str | None (default: None)) – Provider of genome, passed to genomepy

install_genome (bool (default: True)) – Install the genome with genomepy. If False, genome_provider is not used, and a genome is loaded with genomepy.Genome(genome_name, genomes_dir=genome_dir)

chr_var_key (str (default: 'chr')) – Key in .var for chromosome

start_var_key (str (default: 'start')) – Key in .var for start position

end_var_key (str (default: 'end')) – Key in .var for end position

sequence_varm_key (str (default: 'dna_sequence')) – Key in .varm for added DNA sequence

code_varm_key (str (default: 'dna_code')) – Key in .varm for added DNA sequence, encoded as integers

None Adds fields to .varm:sequence_varm_key: DNA sequence code_varm_key: DNA sequence, encoded as integers

sequence_varm_key: DNA sequence code_varm_key: DNA sequence, encoded as integers

scvi.data.organize_multiome_anndatas

scvi.data.reads_to_fragments

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
add_dna_sequence()
```

Example 2 (unknown):
```unknown
'dna_sequence'
```

Example 3 (unknown):
```unknown
add_dna_sequence()
```

---

## scvi.data.reads_to_fragments — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.reads_to_fragments.html

**Contents:**
- scvi.data.reads_to_fragments
- Contents
- scvi.data.reads_to_fragments#

Convert scATAC-seq read counts to appoximate fragment counts.

adata (AnnData) – AnnData object that contains read counts.

read_layer (str | None (default: None)) – Key in`.layer` that the read counts are stored in.

fragment_layer (str (default: 'fragments')) – Key in`.layer` that the fragment counts will be stored in.

Adds layer with fragment counts in .layers[fragment_layer].

scvi.data.add_dna_sequence

scvi.autotune.run_autotune

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
reads_to_fragments()
```

Example 2 (unknown):
```unknown
'fragments'
```

Example 3 (unknown):
```unknown
reads_to_fragments()
```

---

## scvi.data.read_10x_atac — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.read_10x_atac.html

**Contents:**
- scvi.data.read_10x_atac
- Contents
- scvi.data.read_10x_atac#

Read scATAC-seq data outputted by 10x Genomics software.

base_path (str | Path) – Path to directory with matrix, bed file, etc.

scvi.data.read_10x_multiome

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
read_10x_atac()
```

Example 2 (unknown):
```unknown
read_10x_atac()
```

---

## scvi.data.fields.ObsmField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.ObsmField.html

**Contents:**
- scvi.data.fields.ObsmField
- Contents
- scvi.data.fields.ObsmField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

An AnnDataField for an .obsm field in the AnnData data structure.

The key of the data field within the relevant AnnData attribute.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(state_registry)

register_field(adata)

transfer_field(state_registry, adata_target, ...)

validate_field(adata)

view_state_registry(state_registry)

View the state registry.

The modality key of the data field within the MuData (if applicable).

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

View the state registry.

scvi.data.fields.CategoricalJointVarField

scvi.data.fields.VarmField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
ObsmField.COLUMN_NAMES_KEY
```

Example 2 (unknown):
```unknown
ObsmField.attr_key
```

Example 3 (unknown):
```unknown
ObsmField.attr_name
```

Example 4 (unknown):
```unknown
ObsmField.is_empty
```

Example 5 (unknown):
```unknown
ObsmField.mod_key
```

Example 6 (unknown):
```unknown
ObsmField.registry_key
```

Example 7 (unknown):
```unknown
ObsmField.get_data_registry()
```

Example 8 (unknown):
```unknown
ObsmField.get_field_data()
```

Example 9 (unknown):
```unknown
ObsmField.get_summary_stats()
```

Example 10 (unknown):
```unknown
ObsmField.register_field()
```

Example 11 (unknown):
```unknown
ObsmField.transfer_field()
```

Example 12 (unknown):
```unknown
ObsmField.validate_field()
```

Example 13 (unknown):
```unknown
ObsmField.view_state_registry()
```

Example 14 (unknown):
```unknown
COLUMN_NAMES_KEY
```

Example 15 (unknown):
```unknown
registry_key
```

Example 16 (unknown):
```unknown
get_data_registry
```

Example 17 (unknown):
```unknown
get_field_data
```

Example 18 (unknown):
```unknown
get_summary_stats
```

Example 19 (unknown):
```unknown
register_field
```

Example 20 (unknown):
```unknown
transfer_field
```

Example 21 (unknown):
```unknown
validate_field
```

Example 22 (unknown):
```unknown
view_state_registry
```

Example 23 (unknown):
```unknown
ObsmField.COLUMN_NAMES_KEY
```

Example 24 (unknown):
```unknown
ObsmField.attr_key
```

Example 25 (unknown):
```unknown
ObsmField.attr_name
```

Example 26 (unknown):
```unknown
ObsmField.is_empty
```

Example 27 (unknown):
```unknown
ObsmField.mod_key
```

Example 28 (unknown):
```unknown
ObsmField.registry_key
```

Example 29 (unknown):
```unknown
ObsmField.get_data_registry()
```

Example 30 (unknown):
```unknown
ObsmField.get_field_data()
```

Example 31 (unknown):
```unknown
ObsmField.get_summary_stats()
```

Example 32 (unknown):
```unknown
ObsmField.register_field()
```

Example 33 (unknown):
```unknown
ObsmField.transfer_field()
```

Example 34 (unknown):
```unknown
ObsmField.validate_field()
```

Example 35 (unknown):
```unknown
ObsmField.view_state_registry()
```

---

## scvi.data.brainlarge_dataset — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.brainlarge_dataset.html

**Contents:**
- scvi.data.brainlarge_dataset
- Contents
- scvi.data.brainlarge_dataset#

Loads brain-large dataset.

This dataset contains 1.3 million brain cells from 10x Genomics. We randomly shuffle the data to get a 1M subset of cells and order genes by variance to retain first 10,000 and then 720 sampled variable genes. This dataset is then sampled multiple times in cells for the runtime and goodness-of-fit analysis. We report imputation scores on the 10k cells and 720 genes samples only.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

sample_size_gene_var (int (default: 10000)) – Number of cells to use to estimate gene variances.

max_cells_to_keep (int | None (default: None)) – Maximum number of cells to keep.

n_genes_to_keep (int (default: 720)) – Number of genes to keep, ordered by decreasing variance.

loading_batch_size (int (default: 100000)) – Number of cells to use for each chunk loaded.

AnnData with batch info (.obs['batch']) and label info (.obs['labels'])

scvi.data.dataset_10x

scvi.data.pbmc_dataset

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
brainlarge_dataset()
```

Example 2 (unknown):
```unknown
.obs['batch']
```

Example 3 (unknown):
```unknown
.obs['labels']
```

Example 4 (python):
```python
>>> import scvi
>>> adata = scvi.data.brainlarge_dataset()
```

Example 5 (python):
```python
>>> import scvi
>>> adata = scvi.data.brainlarge_dataset()
```

Example 6 (unknown):
```unknown
brainlarge_dataset()
```

---

## scvi.data.fields.MuDataProteinLayerField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataProteinLayerField.html

**Contents:**
- scvi.data.fields.MuDataProteinLayerField
- Contents
- scvi.data.fields.MuDataProteinLayerField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.MuDataLayerField

scvi.data.fields.MuDataNumericalObsField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataProteinLayerField
```

Example 2 (python):
```python
MuDataProteinLayerField.adata_field
```

Example 3 (unknown):
```unknown
MuDataProteinLayerField.attr_key
```

Example 4 (unknown):
```unknown
MuDataProteinLayerField.attr_name
```

Example 5 (unknown):
```unknown
MuDataProteinLayerField.is_empty
```

Example 6 (unknown):
```unknown
MuDataProteinLayerField.mod_key
```

Example 7 (unknown):
```unknown
MuDataProteinLayerField.registry_key
```

Example 8 (unknown):
```unknown
MuDataProteinLayerField.get_data_registry()
```

Example 9 (unknown):
```unknown
MuDataProteinLayerField.get_field_data()
```

Example 10 (unknown):
```unknown
MuDataProteinLayerField.get_modality()
```

Example 11 (unknown):
```unknown
MuDataProteinLayerField.get_summary_stats()
```

Example 12 (unknown):
```unknown
MuDataProteinLayerField.preregister()
```

Example 13 (unknown):
```unknown
MuDataProteinLayerField.register_field()
```

Example 14 (unknown):
```unknown
MuDataProteinLayerField.transfer_field()
```

Example 15 (unknown):
```unknown
MuDataProteinLayerField.validate_field()
```

Example 16 (unknown):
```unknown
MuDataProteinLayerField.view_state_registry()
```

Example 17 (python):
```python
adata_field
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_modality
```

Example 22 (unknown):
```unknown
self.mod_key
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
preregister
```

Example 25 (unknown):
```unknown
register_field
```

Example 26 (unknown):
```unknown
transfer_field
```

Example 27 (unknown):
```unknown
validate_field
```

Example 28 (unknown):
```unknown
view_state_registry
```

Example 29 (unknown):
```unknown
self.mod_key
```

Example 30 (unknown):
```unknown
register_field()
```

Example 31 (unknown):
```unknown
transfer_field()
```

Example 32 (unknown):
```unknown
MuDataProteinLayerField
```

Example 33 (python):
```python
MuDataProteinLayerField.adata_field
```

Example 34 (unknown):
```unknown
MuDataProteinLayerField.attr_key
```

Example 35 (unknown):
```unknown
MuDataProteinLayerField.attr_name
```

Example 36 (unknown):
```unknown
MuDataProteinLayerField.is_empty
```

Example 37 (unknown):
```unknown
MuDataProteinLayerField.mod_key
```

Example 38 (unknown):
```unknown
MuDataProteinLayerField.registry_key
```

Example 39 (unknown):
```unknown
MuDataProteinLayerField.get_data_registry()
```

Example 40 (unknown):
```unknown
MuDataProteinLayerField.get_field_data()
```

Example 41 (unknown):
```unknown
MuDataProteinLayerField.get_modality()
```

Example 42 (unknown):
```unknown
MuDataProteinLayerField.get_summary_stats()
```

Example 43 (unknown):
```unknown
MuDataProteinLayerField.preregister()
```

Example 44 (unknown):
```unknown
MuDataProteinLayerField.register_field()
```

Example 45 (unknown):
```unknown
MuDataProteinLayerField.transfer_field()
```

Example 46 (unknown):
```unknown
MuDataProteinLayerField.validate_field()
```

Example 47 (unknown):
```unknown
MuDataProteinLayerField.view_state_registry()
```

---

## scvi.data.read_loom — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.read_loom.html

**Contents:**
- scvi.data.read_loom
- Contents
- scvi.data.read_loom#

Read .loom-formatted hdf5 file.

This reads the whole file into memory.

Beware that you have to explicitly state when you want to read the file as sparse data.

filename (PathLike[str] | str) – The filename.

sparse (bool (default: True)) – Whether to read the data matrix as sparse.

cleanup (bool (default: False)) – Whether to collapse all obs/var fields that only store one unique value into .uns[‘loom-.’].

X_name (str (default: 'spliced')) – Loompy key with which the data matrix X is initialized.

obs_names (str (default: 'CellID')) – Loompy key where the observation/cell names are stored.

obsm_mapping (Mapping[str, Iterable[str]] (default: mappingproxy({}))) – Loompy keys which will be constructed into observation matrices

var_names (str (default: 'Gene')) – Loompy key where the variable/gene names are stored.

varm_mapping (Mapping[str, Iterable[str]] (default: mappingproxy({}))) – Loompy keys which will be constructed into variable matrices

**kwargs – Arguments to loompy.connect

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
read_loom()
```

Example 2 (unknown):
```unknown
mappingproxy({})
```

Example 3 (unknown):
```unknown
mappingproxy({})
```

Example 4 (unknown):
```unknown
pbmc = anndata.io.read_loom(
    "pbmc.loom",
    sparse=True,
    X_name="lognorm",
    obs_names="cell_names",
    var_names="gene_names",
    obsm_mapping={
        "X_umap": ["umap_1", "umap_2"]
    }
)
```

Example 5 (unknown):
```unknown
pbmc = anndata.io.read_loom(
    "pbmc.loom",
    sparse=True,
    X_name="lognorm",
    obs_names="cell_names",
    var_names="gene_names",
    obsm_mapping={
        "X_umap": ["umap_1", "umap_2"]
    }
)
```

Example 6 (unknown):
```unknown
read_loom()
```

---

## scvi.dataloaders.AnnDataLoader — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.dataloaders.AnnDataLoader.html

**Contents:**
- scvi.dataloaders.AnnDataLoader
- Contents
- scvi.dataloaders.AnnDataLoader#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

DataLoader for loading tensors from AnnData objects.

adata_manager (AnnDataManager) – AnnDataManager object with a registered AnnData object.

indices (list[int] | list[bool] | None (default: None)) – The indices of the observations in adata_manager.adata to load.

batch_size (int (default: 128)) – Minibatch size to load each iteration. If distributed_sampler is True, refers to the minibatch size per replica. Thus, the effective minibatch size is batch_size * num_replicas.

shuffle (bool (default: False)) – Whether the dataset should be shuffled prior to sampling.

sampler (Sampler | None (default: None)) – Defines the strategy to draw samples from the dataset. Can be any Iterable with __len__ implemented. If specified, shuffle must not be specified. By default, we use a custom sampler that is designed to get a minibatch of data with one call to __getitem__.

drop_last (bool (default: False)) – If True and the dataset is not evenly divisible by batch_size, the last incomplete batch is dropped. If False and the dataset is not evenly divisible by batch_size, then the last batch will be smaller than batch_size.

drop_dataset_tail (bool (default: False)) – Only used if distributed_sampler is True. If True the sampler will drop the tail of the dataset to make it evenly divisible by the number of replicas. If False, then the sampler will add extra indices to make the dataset evenly divisible by the number of replicas.

data_and_attributes (list[str] | dict[str, dtype] | None (default: None)) – Dictionary with keys representing keys in data registry (adata_manager.data_registry) and value equal to desired numpy loading type (later made into torch tensor) or list of such keys. A list can be used to subset to certain keys in the event that more tensors than needed have been registered. If None, defaults to all registered data.

iter_ndarray (bool (default: False)) – Whether to iterate over numpy arrays instead of torch tensors

distributed_sampler (bool (default: False)) – EXPERIMENTAL Whether to use BatchDistributedSampler as the sampler. If True, sampler must be None.

load_sparse_tensor (bool (default: False)) – EXPERIMENTAL If True, loads data with sparse CSR or CSC layout as a Tensor with the same layout. Can lead to speedups in data transfers to GPUs, depending on the sparsity of the data.

**kwargs – Additional keyword arguments passed into DataLoader.

If sampler is not specified, a BatchSampler instance is passed in as the sampler, which retrieves a minibatch of data with one call to __getitem__(). This is useful for fast access to sparse matrices as retrieving single observations and then collating is inefficient.

multiprocessing_context

check_worker_number_rationality()

scvi.data.AnnTorchDataset

scvi.dataloaders.AnnTorchDataset

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
AnnDataLoader
```

Example 2 (unknown):
```unknown
AnnDataLoader.multiprocessing_context
```

Example 3 (unknown):
```unknown
AnnDataLoader.dataset
```

Example 4 (unknown):
```unknown
AnnDataLoader.batch_size
```

Example 5 (unknown):
```unknown
AnnDataLoader.num_workers
```

Example 6 (unknown):
```unknown
AnnDataLoader.pin_memory
```

Example 7 (unknown):
```unknown
AnnDataLoader.drop_last
```

Example 8 (unknown):
```unknown
AnnDataLoader.timeout
```

Example 9 (unknown):
```unknown
AnnDataLoader.sampler
```

Example 10 (unknown):
```unknown
AnnDataLoader.pin_memory_device
```

Example 11 (unknown):
```unknown
AnnDataLoader.prefetch_factor
```

Example 12 (unknown):
```unknown
AnnDataLoader.check_worker_number_rationality()
```

Example 13 (unknown):
```unknown
AnnDataManager
```

Example 14 (unknown):
```unknown
AnnDataManager
```

Example 15 (python):
```python
adata_manager.data_registry
```

Example 16 (unknown):
```unknown
EXPERIMENTAL
```

Example 17 (unknown):
```unknown
BatchDistributedSampler
```

Example 18 (unknown):
```unknown
EXPERIMENTAL
```

Example 19 (unknown):
```unknown
BatchSampler
```

Example 20 (unknown):
```unknown
__getitem__()
```

Example 21 (unknown):
```unknown
multiprocessing_context
```

Example 22 (unknown):
```unknown
num_workers
```

Example 23 (unknown):
```unknown
pin_memory_device
```

Example 24 (unknown):
```unknown
prefetch_factor
```

Example 25 (unknown):
```unknown
check_worker_number_rationality
```

Example 26 (unknown):
```unknown
AnnDataLoader
```

Example 27 (unknown):
```unknown
AnnDataLoader.multiprocessing_context
```

Example 28 (unknown):
```unknown
AnnDataLoader.dataset
```

Example 29 (unknown):
```unknown
AnnDataLoader.batch_size
```

Example 30 (unknown):
```unknown
AnnDataLoader.num_workers
```

Example 31 (unknown):
```unknown
AnnDataLoader.pin_memory
```

Example 32 (unknown):
```unknown
AnnDataLoader.drop_last
```

Example 33 (unknown):
```unknown
AnnDataLoader.timeout
```

Example 34 (unknown):
```unknown
AnnDataLoader.sampler
```

Example 35 (unknown):
```unknown
AnnDataLoader.pin_memory_device
```

Example 36 (unknown):
```unknown
AnnDataLoader.prefetch_factor
```

Example 37 (unknown):
```unknown
AnnDataLoader.check_worker_number_rationality()
```

---

## scvi.data.fields.VarmField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.VarmField.html

**Contents:**
- scvi.data.fields.VarmField
- Contents
- scvi.data.fields.VarmField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

An AnnDataField for a .varm field in the AnnData data structure.

The key of the data field within the relevant AnnData attribute.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(state_registry)

register_field(adata)

transfer_field(state_registry, adata_target, ...)

validate_field(adata)

view_state_registry(state_registry)

View the state registry.

The modality key of the data field within the MuData (if applicable).

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

View the state registry.

scvi.data.fields.ObsmField

scvi.data.fields.ProteinObsmField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
VarmField.COLUMN_NAMES_KEY
```

Example 2 (unknown):
```unknown
VarmField.attr_key
```

Example 3 (unknown):
```unknown
VarmField.attr_name
```

Example 4 (unknown):
```unknown
VarmField.is_empty
```

Example 5 (unknown):
```unknown
VarmField.mod_key
```

Example 6 (unknown):
```unknown
VarmField.registry_key
```

Example 7 (unknown):
```unknown
VarmField.get_data_registry()
```

Example 8 (unknown):
```unknown
VarmField.get_field_data()
```

Example 9 (unknown):
```unknown
VarmField.get_summary_stats()
```

Example 10 (unknown):
```unknown
VarmField.register_field()
```

Example 11 (unknown):
```unknown
VarmField.transfer_field()
```

Example 12 (unknown):
```unknown
VarmField.validate_field()
```

Example 13 (unknown):
```unknown
VarmField.view_state_registry()
```

Example 14 (unknown):
```unknown
COLUMN_NAMES_KEY
```

Example 15 (unknown):
```unknown
registry_key
```

Example 16 (unknown):
```unknown
get_data_registry
```

Example 17 (unknown):
```unknown
get_field_data
```

Example 18 (unknown):
```unknown
get_summary_stats
```

Example 19 (unknown):
```unknown
register_field
```

Example 20 (unknown):
```unknown
transfer_field
```

Example 21 (unknown):
```unknown
validate_field
```

Example 22 (unknown):
```unknown
view_state_registry
```

Example 23 (unknown):
```unknown
VarmField.COLUMN_NAMES_KEY
```

Example 24 (unknown):
```unknown
VarmField.attr_key
```

Example 25 (unknown):
```unknown
VarmField.attr_name
```

Example 26 (unknown):
```unknown
VarmField.is_empty
```

Example 27 (unknown):
```unknown
VarmField.mod_key
```

Example 28 (unknown):
```unknown
VarmField.registry_key
```

Example 29 (unknown):
```unknown
VarmField.get_data_registry()
```

Example 30 (unknown):
```unknown
VarmField.get_field_data()
```

Example 31 (unknown):
```unknown
VarmField.get_summary_stats()
```

Example 32 (unknown):
```unknown
VarmField.register_field()
```

Example 33 (unknown):
```unknown
VarmField.transfer_field()
```

Example 34 (unknown):
```unknown
VarmField.validate_field()
```

Example 35 (unknown):
```unknown
VarmField.view_state_registry()
```

---

## scvi.data.fields.MuDataCategoricalObsField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataCategoricalObsField.html

**Contents:**
- scvi.data.fields.MuDataCategoricalObsField
- Contents
- scvi.data.fields.MuDataCategoricalObsField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.MuDataNumericalVarField

scvi.data.fields.MuDataCategoricalVarField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataCategoricalObsField
```

Example 2 (python):
```python
MuDataCategoricalObsField.adata_field
```

Example 3 (unknown):
```unknown
MuDataCategoricalObsField.attr_key
```

Example 4 (unknown):
```unknown
MuDataCategoricalObsField.attr_name
```

Example 5 (unknown):
```unknown
MuDataCategoricalObsField.is_empty
```

Example 6 (unknown):
```unknown
MuDataCategoricalObsField.mod_key
```

Example 7 (unknown):
```unknown
MuDataCategoricalObsField.registry_key
```

Example 8 (unknown):
```unknown
MuDataCategoricalObsField.get_data_registry()
```

Example 9 (unknown):
```unknown
MuDataCategoricalObsField.get_field_data()
```

Example 10 (unknown):
```unknown
MuDataCategoricalObsField.get_modality()
```

Example 11 (unknown):
```unknown
MuDataCategoricalObsField.get_summary_stats()
```

Example 12 (unknown):
```unknown
MuDataCategoricalObsField.preregister()
```

Example 13 (unknown):
```unknown
MuDataCategoricalObsField.register_field()
```

Example 14 (unknown):
```unknown
MuDataCategoricalObsField.transfer_field()
```

Example 15 (unknown):
```unknown
MuDataCategoricalObsField.validate_field()
```

Example 16 (unknown):
```unknown
MuDataCategoricalObsField.view_state_registry()
```

Example 17 (python):
```python
adata_field
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_modality
```

Example 22 (unknown):
```unknown
self.mod_key
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
preregister
```

Example 25 (unknown):
```unknown
register_field
```

Example 26 (unknown):
```unknown
transfer_field
```

Example 27 (unknown):
```unknown
validate_field
```

Example 28 (unknown):
```unknown
view_state_registry
```

Example 29 (unknown):
```unknown
self.mod_key
```

Example 30 (unknown):
```unknown
register_field()
```

Example 31 (unknown):
```unknown
transfer_field()
```

Example 32 (unknown):
```unknown
MuDataCategoricalObsField
```

Example 33 (python):
```python
MuDataCategoricalObsField.adata_field
```

Example 34 (unknown):
```unknown
MuDataCategoricalObsField.attr_key
```

Example 35 (unknown):
```unknown
MuDataCategoricalObsField.attr_name
```

Example 36 (unknown):
```unknown
MuDataCategoricalObsField.is_empty
```

Example 37 (unknown):
```unknown
MuDataCategoricalObsField.mod_key
```

Example 38 (unknown):
```unknown
MuDataCategoricalObsField.registry_key
```

Example 39 (unknown):
```unknown
MuDataCategoricalObsField.get_data_registry()
```

Example 40 (unknown):
```unknown
MuDataCategoricalObsField.get_field_data()
```

Example 41 (unknown):
```unknown
MuDataCategoricalObsField.get_modality()
```

Example 42 (unknown):
```unknown
MuDataCategoricalObsField.get_summary_stats()
```

Example 43 (unknown):
```unknown
MuDataCategoricalObsField.preregister()
```

Example 44 (unknown):
```unknown
MuDataCategoricalObsField.register_field()
```

Example 45 (unknown):
```unknown
MuDataCategoricalObsField.transfer_field()
```

Example 46 (unknown):
```unknown
MuDataCategoricalObsField.validate_field()
```

Example 47 (unknown):
```unknown
MuDataCategoricalObsField.view_state_registry()
```

---

## scvi.data.fields.NumericalJointVarField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.NumericalJointVarField.html

**Contents:**
- scvi.data.fields.NumericalJointVarField
- Contents
- scvi.data.fields.NumericalJointVarField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

An AnnDataField for a collection of numerical .var fields in the AnnData data structure.

The key of the data field within the relevant AnnData attribute.

List of .obs or .var keys that make up this joint field.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(_state_registry)

register_field(adata)

transfer_field(state_registry, adata_target, ...)

validate_field(adata)

view_state_registry(state_registry)

View the state registry.

List of .obs or .var keys that make up this joint field.

The modality key of the data field within the MuData (if applicable).

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

View the state registry.

scvi.data.fields.NumericalJointObsField

scvi.data.fields.CategoricalJointObsField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
NumericalJointVarField
```

Example 2 (unknown):
```unknown
NumericalJointVarField.COLUMNS_KEY
```

Example 3 (unknown):
```unknown
NumericalJointVarField.attr_key
```

Example 4 (unknown):
```unknown
NumericalJointVarField.attr_keys
```

Example 5 (unknown):
```unknown
NumericalJointVarField.attr_name
```

Example 6 (unknown):
```unknown
NumericalJointVarField.is_empty
```

Example 7 (unknown):
```unknown
NumericalJointVarField.mod_key
```

Example 8 (unknown):
```unknown
NumericalJointVarField.registry_key
```

Example 9 (unknown):
```unknown
NumericalJointVarField.required
```

Example 10 (unknown):
```unknown
NumericalJointVarField.source_attr_name
```

Example 11 (unknown):
```unknown
NumericalJointVarField.get_data_registry()
```

Example 12 (unknown):
```unknown
NumericalJointVarField.get_field_data()
```

Example 13 (unknown):
```unknown
NumericalJointVarField.get_summary_stats()
```

Example 14 (unknown):
```unknown
NumericalJointVarField.register_field()
```

Example 15 (unknown):
```unknown
NumericalJointVarField.transfer_field()
```

Example 16 (unknown):
```unknown
NumericalJointVarField.validate_field()
```

Example 17 (unknown):
```unknown
NumericalJointVarField.view_state_registry()
```

Example 18 (unknown):
```unknown
COLUMNS_KEY
```

Example 19 (unknown):
```unknown
registry_key
```

Example 20 (unknown):
```unknown
source_attr_name
```

Example 21 (unknown):
```unknown
get_data_registry
```

Example 22 (unknown):
```unknown
get_field_data
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
register_field
```

Example 25 (unknown):
```unknown
transfer_field
```

Example 26 (unknown):
```unknown
validate_field
```

Example 27 (unknown):
```unknown
view_state_registry
```

Example 28 (unknown):
```unknown
NumericalJointVarField
```

Example 29 (unknown):
```unknown
NumericalJointVarField.COLUMNS_KEY
```

Example 30 (unknown):
```unknown
NumericalJointVarField.attr_key
```

Example 31 (unknown):
```unknown
NumericalJointVarField.attr_keys
```

Example 32 (unknown):
```unknown
NumericalJointVarField.attr_name
```

Example 33 (unknown):
```unknown
NumericalJointVarField.is_empty
```

Example 34 (unknown):
```unknown
NumericalJointVarField.mod_key
```

Example 35 (unknown):
```unknown
NumericalJointVarField.registry_key
```

Example 36 (unknown):
```unknown
NumericalJointVarField.required
```

Example 37 (unknown):
```unknown
NumericalJointVarField.source_attr_name
```

Example 38 (unknown):
```unknown
NumericalJointVarField.get_data_registry()
```

Example 39 (unknown):
```unknown
NumericalJointVarField.get_field_data()
```

Example 40 (unknown):
```unknown
NumericalJointVarField.get_summary_stats()
```

Example 41 (unknown):
```unknown
NumericalJointVarField.register_field()
```

Example 42 (unknown):
```unknown
NumericalJointVarField.transfer_field()
```

Example 43 (unknown):
```unknown
NumericalJointVarField.validate_field()
```

Example 44 (unknown):
```unknown
NumericalJointVarField.view_state_registry()
```

---

## scvi.data.fields.StringUnsField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.StringUnsField.html

**Contents:**
- scvi.data.fields.StringUnsField
- Contents
- scvi.data.fields.StringUnsField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

An AnnDataField for string .uns attributes in the AnnData data structure.

The key of the data field within the relevant AnnData attribute.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(_state_registry)

register_field(adata)

transfer_field(state_registry, adata_target, ...)

validate_field(adata)

view_state_registry(_state_registry)

View the state registry.

The modality key of the data field within the MuData (if applicable).

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

View the state registry.

scvi.data.fields.ProteinObsmField

scvi.data.fields.LabelsWithUnlabeledObsField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
StringUnsField
```

Example 2 (unknown):
```unknown
StringUnsField.attr_key
```

Example 3 (unknown):
```unknown
StringUnsField.attr_name
```

Example 4 (unknown):
```unknown
StringUnsField.is_empty
```

Example 5 (unknown):
```unknown
StringUnsField.mod_key
```

Example 6 (unknown):
```unknown
StringUnsField.registry_key
```

Example 7 (unknown):
```unknown
StringUnsField.get_data_registry()
```

Example 8 (unknown):
```unknown
StringUnsField.get_field_data()
```

Example 9 (unknown):
```unknown
StringUnsField.get_summary_stats()
```

Example 10 (unknown):
```unknown
StringUnsField.register_field()
```

Example 11 (unknown):
```unknown
StringUnsField.transfer_field()
```

Example 12 (unknown):
```unknown
StringUnsField.validate_field()
```

Example 13 (unknown):
```unknown
StringUnsField.view_state_registry()
```

Example 14 (unknown):
```unknown
registry_key
```

Example 15 (unknown):
```unknown
get_data_registry
```

Example 16 (unknown):
```unknown
get_field_data
```

Example 17 (unknown):
```unknown
get_summary_stats
```

Example 18 (unknown):
```unknown
register_field
```

Example 19 (unknown):
```unknown
transfer_field
```

Example 20 (unknown):
```unknown
validate_field
```

Example 21 (unknown):
```unknown
view_state_registry
```

Example 22 (unknown):
```unknown
StringUnsField
```

Example 23 (unknown):
```unknown
StringUnsField.attr_key
```

Example 24 (unknown):
```unknown
StringUnsField.attr_name
```

Example 25 (unknown):
```unknown
StringUnsField.is_empty
```

Example 26 (unknown):
```unknown
StringUnsField.mod_key
```

Example 27 (unknown):
```unknown
StringUnsField.registry_key
```

Example 28 (unknown):
```unknown
StringUnsField.get_data_registry()
```

Example 29 (unknown):
```unknown
StringUnsField.get_field_data()
```

Example 30 (unknown):
```unknown
StringUnsField.get_summary_stats()
```

Example 31 (unknown):
```unknown
StringUnsField.register_field()
```

Example 32 (unknown):
```unknown
StringUnsField.transfer_field()
```

Example 33 (unknown):
```unknown
StringUnsField.validate_field()
```

Example 34 (unknown):
```unknown
StringUnsField.view_state_registry()
```

---

## scvi.data.fields.BaseAnnDataField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.BaseAnnDataField.html

**Contents:**
- scvi.data.fields.BaseAnnDataField
- Contents
- scvi.data.fields.BaseAnnDataField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Abstract class for a single AnnData/MuData field.

A Field class defines how scvi-tools will map a data field used by a model to an attribute in an AnnData/MuData object.

The key of the data field within the relevant AnnData attribute.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(state_registry)

Returns a dictionary comprising of summary statistics relevant to the field.

register_field(adata)

Sets up the AnnData/MuData object and creates a mapping for scvi-tools models to use.

transfer_field(state_registry, adata_target, ...)

Takes an existing setup dictionary and transfers the same setup to the target AnnData.

validate_field(adata)

Validates whether an AnnData/MuData object is compatible with this field definition.

view_state_registry(state_registry)

Returns a rich.table.Table summarizing a state registry produced by this field.

The key of the data field within the relevant AnnData attribute.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

A field can be empty if it is composed of a collection of variables, and for a given instance of a model, the collection is empty. If empty, the field will be omitted from the registry, but included in the summary stats dictionary.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Returns a dictionary comprising of summary statistics relevant to the field.

state_registry (dict) – Dictionary returned by register_field(). Summary stats should always be a function of information stored in this dictionary.

summary_stats_dict The dictionary is of the form {summary_stat_name: summary_stat_value}. This mapping is then combined with the mappings of other fields to make up the summary stats mapping.

Sets up the AnnData/MuData object and creates a mapping for scvi-tools models to use.

dict A dictionary containing any additional state required for scvi-tools models not stored directly on the AnnData/MuData object.

Takes an existing setup dictionary and transfers the same setup to the target AnnData.

Used when one is running a pretrained model on a new AnnData object, which requires the mapping from the original data to be applied to the new AnnData object.

state_registry (dict) – state_registry dictionary created after registering an AnnData using an AnnDataManager object.

adata_target (AnnData | MuData) – AnnData/MuData object that is being registered.

**kwargs – Keyword arguments to modify transfer behavior.

dict A dictionary containing any additional state required for scvi-tools models not stored directly on the AnnData object.

Validates whether an AnnData/MuData object is compatible with this field definition.

Returns a rich.table.Table summarizing a state registry produced by this field.

state_registry (dict) – Dictionary returned by register_field(). Printed summary should always be a function of information stored in this dictionary.

state_registry_summary Optional rich.table.Table summarizing the state_registry.

scvi.data.AnnDataManagerValidationCheck

scvi.data.fields.LayerField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
BaseAnnDataField
```

Example 2 (unknown):
```unknown
BaseAnnDataField.attr_key
```

Example 3 (unknown):
```unknown
BaseAnnDataField.attr_name
```

Example 4 (unknown):
```unknown
BaseAnnDataField.is_empty
```

Example 5 (unknown):
```unknown
BaseAnnDataField.mod_key
```

Example 6 (unknown):
```unknown
BaseAnnDataField.registry_key
```

Example 7 (unknown):
```unknown
BaseAnnDataField.get_data_registry()
```

Example 8 (unknown):
```unknown
BaseAnnDataField.get_field_data()
```

Example 9 (unknown):
```unknown
BaseAnnDataField.get_summary_stats()
```

Example 10 (unknown):
```unknown
BaseAnnDataField.register_field()
```

Example 11 (unknown):
```unknown
BaseAnnDataField.transfer_field()
```

Example 12 (unknown):
```unknown
BaseAnnDataField.validate_field()
```

Example 13 (unknown):
```unknown
BaseAnnDataField.view_state_registry()
```

Example 14 (unknown):
```unknown
registry_key
```

Example 15 (unknown):
```unknown
get_data_registry
```

Example 16 (unknown):
```unknown
get_field_data
```

Example 17 (unknown):
```unknown
get_summary_stats
```

Example 18 (unknown):
```unknown
register_field
```

Example 19 (unknown):
```unknown
transfer_field
```

Example 20 (unknown):
```unknown
validate_field
```

Example 21 (unknown):
```unknown
view_state_registry
```

Example 22 (unknown):
```unknown
rich.table.Table
```

Example 23 (unknown):
```unknown
register_field()
```

Example 24 (unknown):
```unknown
AnnDataManager
```

Example 25 (unknown):
```unknown
rich.table.Table
```

Example 26 (unknown):
```unknown
register_field()
```

Example 27 (unknown):
```unknown
rich.table.Table
```

Example 28 (unknown):
```unknown
state_registry
```

Example 29 (unknown):
```unknown
BaseAnnDataField
```

Example 30 (unknown):
```unknown
BaseAnnDataField.attr_key
```

Example 31 (unknown):
```unknown
BaseAnnDataField.attr_name
```

Example 32 (unknown):
```unknown
BaseAnnDataField.is_empty
```

Example 33 (unknown):
```unknown
BaseAnnDataField.mod_key
```

Example 34 (unknown):
```unknown
BaseAnnDataField.registry_key
```

Example 35 (unknown):
```unknown
BaseAnnDataField.get_data_registry()
```

Example 36 (unknown):
```unknown
BaseAnnDataField.get_field_data()
```

Example 37 (unknown):
```unknown
BaseAnnDataField.get_summary_stats()
```

Example 38 (unknown):
```unknown
BaseAnnDataField.register_field()
```

Example 39 (unknown):
```unknown
BaseAnnDataField.transfer_field()
```

Example 40 (unknown):
```unknown
BaseAnnDataField.validate_field()
```

Example 41 (unknown):
```unknown
BaseAnnDataField.view_state_registry()
```

---

## scvi.data.smfish — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.smfish.html

**Contents:**
- scvi.data.smfish
- Contents
- scvi.data.smfish#

Loads osmFISH data of mouse cortex cells from the Linarsson lab.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

use_high_level_cluster (bool (default: True)) – If True, use higher-level agglomerate clusters. The resulting cell types are “Astrocytes”, “Endothelials”, “Inhibitory”, “Microglias”, “Oligodendrocytes” and “Pyramidals”.

AnnData with batch info (.obs['batch']), label info (.obs['labels']), spatial info (.obs['x_coord'], .obs['y_coord'])

scvi.data.synthetic_iid

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
.obs['batch']
```

Example 2 (unknown):
```unknown
.obs['labels']
```

Example 3 (unknown):
```unknown
.obs['x_coord']
```

Example 4 (unknown):
```unknown
.obs['y_coord']
```

Example 5 (python):
```python
>>> import scvi
>>> adata = scvi.data.smfish()
```

Example 6 (python):
```python
>>> import scvi
>>> adata = scvi.data.smfish()
```

---

## scvi.data.prefrontalcortex_starmap — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.prefrontalcortex_starmap.html

**Contents:**
- scvi.data.prefrontalcortex_starmap
- Contents
- scvi.data.prefrontalcortex_starmap#

Loads a starMAP dataset of mouse pre-frontal cortex (Wang et al., 2018).

3,704 cells and 166 genes.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

AnnData with batch info (.obs['batch']), label info (.obs['labels']), spatial info (.obs['x_coord'], .obs['y_coord'])

scvi.data.frontalcortex_dropseq

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
prefrontalcortex_starmap()
```

Example 2 (unknown):
```unknown
.obs['batch']
```

Example 3 (unknown):
```unknown
.obs['labels']
```

Example 4 (unknown):
```unknown
.obs['x_coord']
```

Example 5 (unknown):
```unknown
.obs['y_coord']
```

Example 6 (python):
```python
>>> import scvi
>>> adata = scvi.data.prefrontalcortex_starmap()
```

Example 7 (python):
```python
>>> import scvi
>>> adata = scvi.data.prefrontalcortex_starmap()
```

Example 8 (unknown):
```unknown
prefrontalcortex_starmap()
```

---

## scvi.data.mouse_ob_dataset — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.mouse_ob_dataset.html

**Contents:**
- scvi.data.mouse_ob_dataset
- Contents
- scvi.data.mouse_ob_dataset#

Loads mouse ob dataset.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

AnnData with batch info (.obs['batch']) and label info (.obs['labels'])

scvi.data.breast_cancer_dataset

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
mouse_ob_dataset()
```

Example 2 (unknown):
```unknown
.obs['batch']
```

Example 3 (unknown):
```unknown
.obs['labels']
```

Example 4 (python):
```python
>>> import scvi
>>> adata = scvi.data.mouse_ob_dataset()
```

Example 5 (python):
```python
>>> import scvi
>>> adata = scvi.data.mouse_ob_dataset()
```

Example 6 (unknown):
```unknown
mouse_ob_dataset()
```

---

## scvi.data.organize_multiome_anndatas — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.organize_multiome_anndatas.html

**Contents:**
- scvi.data.organize_multiome_anndatas
- Contents
- scvi.data.organize_multiome_anndatas#

Concatenate multiome and single-modality input anndata objects.

These anndata objects should already have been preprocessed so that both single-modality objects use a subset of the features used in the multiome object. The feature names (index of .var) should match between the objects.

multi_anndata (AnnData) – AnnData object with Multiome data (Gene Expression and Chromatin Accessibility)

rna_anndata (AnnData | None (default: None)) – AnnData object with gene expression data

atac_anndata (AnnData | None (default: None)) – AnnData object with chromatin accessibility data

modality_key (str (default: 'modality')) – The key to add to the resulting AnnData .obs, indicating the modality each cell originated from. Default is “modality”.

Features that exist in either rna_anndata or atac_anndata but do not exist in multi_anndata will be discarded.

An AnnData object with all cells in the input objects

scvi.data.organize_cite_seq_10x

scvi.data.add_dna_sequence

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
organize_multiome_anndatas()
```

Example 2 (unknown):
```unknown
organize_multiome_anndatas()
```

---

## scvi.data.purified_pbmc_dataset — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.purified_pbmc_dataset.html

**Contents:**
- scvi.data.purified_pbmc_dataset
- Contents
- scvi.data.purified_pbmc_dataset#

Purified PBMC dataset.

From: “Massively parallel digital transcriptional profiling of single cells”.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

subset_datasets (list[str] | None (default: None)) – index for subsetting the follwing list of datasets which are used to form the PurifiedPBMCDataset: “cd4_t_helper”, “regulatory_t”, “naive_t”, “memory_t”, “cytotoxic_t”, “naive_cytotoxic”, “b_cells”, “cd4_t_helper”, “cd34”, “cd56_nk”, “cd14_monocytes”.

AnnData with batch info (.obs['batch']) and label info (.obs['labels'])

scvi.data.pbmcs_10x_cite_seq

scvi.data.dataset_10x

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
purified_pbmc_dataset()
```

Example 2 (unknown):
```unknown
PurifiedPBMCDataset
```

Example 3 (unknown):
```unknown
.obs['batch']
```

Example 4 (unknown):
```unknown
.obs['labels']
```

Example 5 (python):
```python
>>> import scvi
>>> adata = scvi.data.purified_pbmc_dataset()
```

Example 6 (python):
```python
>>> import scvi
>>> adata = scvi.data.purified_pbmc_dataset()
```

Example 7 (unknown):
```unknown
purified_pbmc_dataset()
```

---

## scvi.data.organize_cite_seq_10x — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.organize_cite_seq_10x.html

**Contents:**
- scvi.data.organize_cite_seq_10x
- Contents
- scvi.data.organize_cite_seq_10x#

Organize anndata object loaded from 10x for scvi models.

adata (AnnData) – AnnData object with RNA and protein data in .X

copy (bool (default: False)) – Whether to copy the anndata object

If copy is True, returns anndata object organized for input to scvi models Else, updates the anndata inplace

If copy is True, returns anndata object organized for input to scvi models

Else, updates the anndata inplace

scvi.data.poisson_gene_selection

scvi.data.organize_multiome_anndatas

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
organize_cite_seq_10x()
```

Example 2 (python):
```python
>>> adata = scanpy.read_10x_h5(<path_to_10x_h5_file>, gex_only=False)
>>> adata
AnnData object with n_obs × n_vars = 713 × 33555
    var: 'gene_ids', 'feature_types', 'genome'
>>> organize_cite_seq_10x(adata)
>>> adata
AnnData object with n_obs × n_vars = 713 × 33538
    var: 'gene_ids', 'feature_types', 'genome'
    obsm: 'protein_expression'
```

Example 3 (python):
```python
>>> adata = scanpy.read_10x_h5(<path_to_10x_h5_file>, gex_only=False)
>>> adata
AnnData object with n_obs × n_vars = 713 × 33555
    var: 'gene_ids', 'feature_types', 'genome'
>>> organize_cite_seq_10x(adata)
>>> adata
AnnData object with n_obs × n_vars = 713 × 33538
    var: 'gene_ids', 'feature_types', 'genome'
    obsm: 'protein_expression'
```

Example 4 (unknown):
```unknown
organize_cite_seq_10x()
```

---

## scvi.data.pbmcs_10x_cite_seq — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.pbmcs_10x_cite_seq.html

**Contents:**
- scvi.data.pbmcs_10x_cite_seq
- Contents
- scvi.data.pbmcs_10x_cite_seq#

Filtered PBMCs from 10x Genomics profiled with RNA and protein.

Datasets were filtered for doublets and other outliers as in YosefLab/totalVI_reproducibility

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

protein_join (str (default: 'inner')) – Whether to take an inner join or outer join of proteins

AnnData with batch info (.obs['batch']), and protein expression (.obsm["protein_expression"]) Missing protein values are zero, when protein_join == "outer and are identified during AnnData setup.

AnnData with batch info (.obs['batch']), and protein expression (.obsm["protein_expression"])

Missing protein values are zero, when protein_join == "outer and are identified during AnnData setup.

scvi.data.heart_cell_atlas_subsampled

scvi.data.purified_pbmc_dataset

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
pbmcs_10x_cite_seq()
```

Example 2 (unknown):
```unknown
.obs['batch']
```

Example 3 (unknown):
```unknown
.obsm["protein_expression"]
```

Example 4 (unknown):
```unknown
protein_join == "outer
```

Example 5 (python):
```python
>>> import scvi
>>> adata = scvi.data.pbmcs_10x_cite_seq()
```

Example 6 (python):
```python
>>> import scvi
>>> adata = scvi.data.pbmcs_10x_cite_seq()
```

Example 7 (unknown):
```unknown
pbmcs_10x_cite_seq()
```

---

## scvi.dataloaders.AnnTorchDataset — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.dataloaders.AnnTorchDataset.html

**Contents:**
- scvi.dataloaders.AnnTorchDataset
- Contents
- scvi.dataloaders.AnnTorchDataset#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Extension of Dataset for AnnData objects.

adata_manager (AnnDataManager) – AnnDataManager object with a registered AnnData object.

getitem_tensors (list | dict[str, type] | None (default: None)) – Specifies the keys in the data registry (adata_manager.data_registry) to return in __getitem__. One of the following: dict: Keys correspond to keys in the data registry and values correspond to the desired dtype of the returned data. * list: Elements correspond to keys in the data registry. Continuous data will be returned as float32 and discrete data will be returned as int64. * None: All registered data will be returned. Continuous data will be returned as float32 and discrete data will be returned as int64.

Specifies the keys in the data registry (adata_manager.data_registry) to return in __getitem__. One of the following:

dict: Keys correspond to keys in the data registry and values correspond to the

desired dtype of the returned data. * list: Elements correspond to keys in the data registry. Continuous data will be returned as float32 and discrete data will be returned as int64. * None: All registered data will be returned. Continuous data will be returned as float32 and discrete data will be returned as int64.

load_sparse_tensor (bool (default: False)) – EXPERIMENTAL If True, loads data with sparse CSR or CSC layout as a Tensor with the same layout. Can lead to speedups in data transfers to GPUs, depending on the sparsity of the data.

Dictionary of data tensors.

Keys and corresponding dtype of data to fetch in __getitem__.

Keys in the data registry.

Dictionary of data tensors.

First time this is accessed, data is fetched from the underlying AnnData object. Subsequent accesses will return the cached dictionary.

Keys and corresponding dtype of data to fetch in __getitem__.

Keys in the data registry.

scvi.dataloaders.AnnDataLoader

scvi.dataloaders.CollectionAdapter

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
AnnTorchDataset
```

Example 2 (unknown):
```unknown
AnnTorchDataset.data
```

Example 3 (unknown):
```unknown
AnnTorchDataset.keys_and_dtypes
```

Example 4 (unknown):
```unknown
AnnTorchDataset.registered_keys
```

Example 5 (unknown):
```unknown
AnnDataManager
```

Example 6 (unknown):
```unknown
AnnDataManager
```

Example 7 (python):
```python
adata_manager.data_registry
```

Example 8 (unknown):
```unknown
__getitem__
```

Example 9 (unknown):
```unknown
EXPERIMENTAL
```

Example 10 (unknown):
```unknown
keys_and_dtypes
```

Example 11 (unknown):
```unknown
__getitem__
```

Example 12 (unknown):
```unknown
registered_keys
```

Example 13 (unknown):
```unknown
__getitem__
```

Example 14 (unknown):
```unknown
AnnTorchDataset
```

Example 15 (unknown):
```unknown
AnnTorchDataset.data
```

Example 16 (unknown):
```unknown
AnnTorchDataset.keys_and_dtypes
```

Example 17 (unknown):
```unknown
AnnTorchDataset.registered_keys
```

---

## scvi.data.fields.MuDataWrapper — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataWrapper.html

**Contents:**
- scvi.data.fields.MuDataWrapper
- Contents
- scvi.data.fields.MuDataWrapper#

Wraps an AnnDataField with BaseMuDataWrapperClass.

adata_field_cls (type[BaseAnnDataField]) – AnnDataField class to wrap.

preregister_fn (Callable | None (default: None)) – Function that will be called at the beginning of register_field() and transfer_field().

type[BaseAnnDataField]

scvi.data.fields.BaseMuDataWrapperClass

scvi.data.fields.MuDataLayerField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataWrapper()
```

Example 2 (unknown):
```unknown
BaseMuDataWrapperClass
```

Example 3 (unknown):
```unknown
BaseAnnDataField
```

Example 4 (unknown):
```unknown
register_field()
```

Example 5 (unknown):
```unknown
transfer_field()
```

Example 6 (unknown):
```unknown
BaseAnnDataField
```

Example 7 (unknown):
```unknown
MuDataWrapper()
```

---

## scvi.data.fields.MuDataNumericalJointVarField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataNumericalJointVarField.html

**Contents:**
- scvi.data.fields.MuDataNumericalJointVarField
- Contents
- scvi.data.fields.MuDataNumericalJointVarField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.MuDataNumericalJointObsField

scvi.data.fields.MuDataCategoricalJointObsField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataNumericalJointVarField
```

Example 2 (python):
```python
MuDataNumericalJointVarField.adata_field
```

Example 3 (unknown):
```unknown
MuDataNumericalJointVarField.attr_key
```

Example 4 (unknown):
```unknown
MuDataNumericalJointVarField.attr_name
```

Example 5 (unknown):
```unknown
MuDataNumericalJointVarField.is_empty
```

Example 6 (unknown):
```unknown
MuDataNumericalJointVarField.mod_key
```

Example 7 (unknown):
```unknown
MuDataNumericalJointVarField.registry_key
```

Example 8 (unknown):
```unknown
MuDataNumericalJointVarField.get_data_registry()
```

Example 9 (unknown):
```unknown
MuDataNumericalJointVarField.get_field_data()
```

Example 10 (unknown):
```unknown
MuDataNumericalJointVarField.get_modality()
```

Example 11 (unknown):
```unknown
MuDataNumericalJointVarField.get_summary_stats()
```

Example 12 (unknown):
```unknown
MuDataNumericalJointVarField.preregister()
```

Example 13 (unknown):
```unknown
MuDataNumericalJointVarField.register_field()
```

Example 14 (unknown):
```unknown
MuDataNumericalJointVarField.transfer_field()
```

Example 15 (unknown):
```unknown
MuDataNumericalJointVarField.validate_field()
```

Example 16 (unknown):
```unknown
MuDataNumericalJointVarField.view_state_registry()
```

Example 17 (python):
```python
adata_field
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_modality
```

Example 22 (unknown):
```unknown
self.mod_key
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
preregister
```

Example 25 (unknown):
```unknown
register_field
```

Example 26 (unknown):
```unknown
transfer_field
```

Example 27 (unknown):
```unknown
validate_field
```

Example 28 (unknown):
```unknown
view_state_registry
```

Example 29 (unknown):
```unknown
self.mod_key
```

Example 30 (unknown):
```unknown
register_field()
```

Example 31 (unknown):
```unknown
transfer_field()
```

Example 32 (unknown):
```unknown
MuDataNumericalJointVarField
```

Example 33 (python):
```python
MuDataNumericalJointVarField.adata_field
```

Example 34 (unknown):
```unknown
MuDataNumericalJointVarField.attr_key
```

Example 35 (unknown):
```unknown
MuDataNumericalJointVarField.attr_name
```

Example 36 (unknown):
```unknown
MuDataNumericalJointVarField.is_empty
```

Example 37 (unknown):
```unknown
MuDataNumericalJointVarField.mod_key
```

Example 38 (unknown):
```unknown
MuDataNumericalJointVarField.registry_key
```

Example 39 (unknown):
```unknown
MuDataNumericalJointVarField.get_data_registry()
```

Example 40 (unknown):
```unknown
MuDataNumericalJointVarField.get_field_data()
```

Example 41 (unknown):
```unknown
MuDataNumericalJointVarField.get_modality()
```

Example 42 (unknown):
```unknown
MuDataNumericalJointVarField.get_summary_stats()
```

Example 43 (unknown):
```unknown
MuDataNumericalJointVarField.preregister()
```

Example 44 (unknown):
```unknown
MuDataNumericalJointVarField.register_field()
```

Example 45 (unknown):
```unknown
MuDataNumericalJointVarField.transfer_field()
```

Example 46 (unknown):
```unknown
MuDataNumericalJointVarField.validate_field()
```

Example 47 (unknown):
```unknown
MuDataNumericalJointVarField.view_state_registry()
```

---

## scvi.data.AnnDataManagerValidationCheck — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.AnnDataManagerValidationCheck.html

**Contents:**
- scvi.data.AnnDataManagerValidationCheck
- Contents
- scvi.data.AnnDataManagerValidationCheck#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Validation checks for AnnOrMudata scvi-tools compat.

check_if_view (bool (default: True)) – If True, checks if AnnData is a view.

check_fully_paired_mudata (bool (default: True)) – If True, checks if MuData is fully paired across mods.

check_fully_paired_mudata

scvi.data.AnnDataManager

scvi.data.fields.BaseAnnDataField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
AnnDataManagerValidationCheck
```

Example 2 (unknown):
```unknown
AnnDataManagerValidationCheck.check_fully_paired_mudata
```

Example 3 (unknown):
```unknown
AnnDataManagerValidationCheck.check_if_view
```

Example 4 (unknown):
```unknown
check_fully_paired_mudata
```

Example 5 (unknown):
```unknown
check_if_view
```

Example 6 (unknown):
```unknown
AnnDataManagerValidationCheck
```

Example 7 (unknown):
```unknown
AnnDataManagerValidationCheck.check_fully_paired_mudata
```

Example 8 (unknown):
```unknown
AnnDataManagerValidationCheck.check_if_view
```

---

## scvi.data.fields.LayerField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.LayerField.html

**Contents:**
- scvi.data.fields.LayerField
- Contents
- scvi.data.fields.LayerField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

An AnnDataField for layer or X attributes in the AnnData data structure.

registry_key (str) – Key to register field under in data registry.

layer (str | None) – Key to access the field in the AnnData layers mapping. If None, uses the data in .X.

is_count_data (bool (default: True)) – If True, checks if the data are counts during validation.

correct_data_format (bool (default: True)) – If True, checks and corrects that the AnnData field is C_CONTIGUOUS and csr if it is dense numpy or sparse respectively.

save_column_names – If True, saves var names to the associated state registry as column_names.

The key of the data field within the relevant AnnData attribute.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(state_registry)

register_field(adata)

transfer_field(state_registry, adata_target, ...)

validate_field(adata)

view_state_registry(_state_registry)

View the state registry.

The modality key of the data field within the MuData (if applicable).

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

View the state registry.

scvi.data.fields.BaseAnnDataField

scvi.data.fields.CategoricalObsField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
LayerField.COLUMN_NAMES_KEY
```

Example 2 (unknown):
```unknown
LayerField.N_CELLS_KEY
```

Example 3 (unknown):
```unknown
LayerField.N_OBS_KEY
```

Example 4 (unknown):
```unknown
LayerField.N_VARS_KEY
```

Example 5 (unknown):
```unknown
LayerField.attr_key
```

Example 6 (unknown):
```unknown
LayerField.attr_name
```

Example 7 (unknown):
```unknown
LayerField.is_empty
```

Example 8 (unknown):
```unknown
LayerField.mod_key
```

Example 9 (unknown):
```unknown
LayerField.registry_key
```

Example 10 (unknown):
```unknown
LayerField.get_data_registry()
```

Example 11 (unknown):
```unknown
LayerField.get_field_data()
```

Example 12 (unknown):
```unknown
LayerField.get_summary_stats()
```

Example 13 (unknown):
```unknown
LayerField.register_field()
```

Example 14 (unknown):
```unknown
LayerField.transfer_field()
```

Example 15 (unknown):
```unknown
LayerField.validate_field()
```

Example 16 (unknown):
```unknown
LayerField.view_state_registry()
```

Example 17 (unknown):
```unknown
column_names
```

Example 18 (unknown):
```unknown
COLUMN_NAMES_KEY
```

Example 19 (unknown):
```unknown
N_CELLS_KEY
```

Example 20 (unknown):
```unknown
registry_key
```

Example 21 (unknown):
```unknown
get_data_registry
```

Example 22 (unknown):
```unknown
get_field_data
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
register_field
```

Example 25 (unknown):
```unknown
transfer_field
```

Example 26 (unknown):
```unknown
validate_field
```

Example 27 (unknown):
```unknown
view_state_registry
```

Example 28 (unknown):
```unknown
LayerField.COLUMN_NAMES_KEY
```

Example 29 (unknown):
```unknown
LayerField.N_CELLS_KEY
```

Example 30 (unknown):
```unknown
LayerField.N_OBS_KEY
```

Example 31 (unknown):
```unknown
LayerField.N_VARS_KEY
```

Example 32 (unknown):
```unknown
LayerField.attr_key
```

Example 33 (unknown):
```unknown
LayerField.attr_name
```

Example 34 (unknown):
```unknown
LayerField.is_empty
```

Example 35 (unknown):
```unknown
LayerField.mod_key
```

Example 36 (unknown):
```unknown
LayerField.registry_key
```

Example 37 (unknown):
```unknown
LayerField.get_data_registry()
```

Example 38 (unknown):
```unknown
LayerField.get_field_data()
```

Example 39 (unknown):
```unknown
LayerField.get_summary_stats()
```

Example 40 (unknown):
```unknown
LayerField.register_field()
```

Example 41 (unknown):
```unknown
LayerField.transfer_field()
```

Example 42 (unknown):
```unknown
LayerField.validate_field()
```

Example 43 (unknown):
```unknown
LayerField.view_state_registry()
```

---

## scvi.data.fields.MuDataNumericalJointObsField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataNumericalJointObsField.html

**Contents:**
- scvi.data.fields.MuDataNumericalJointObsField
- Contents
- scvi.data.fields.MuDataNumericalJointObsField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.MuDataVarmField

scvi.data.fields.MuDataNumericalJointVarField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataNumericalJointObsField
```

Example 2 (python):
```python
MuDataNumericalJointObsField.adata_field
```

Example 3 (unknown):
```unknown
MuDataNumericalJointObsField.attr_key
```

Example 4 (unknown):
```unknown
MuDataNumericalJointObsField.attr_name
```

Example 5 (unknown):
```unknown
MuDataNumericalJointObsField.is_empty
```

Example 6 (unknown):
```unknown
MuDataNumericalJointObsField.mod_key
```

Example 7 (unknown):
```unknown
MuDataNumericalJointObsField.registry_key
```

Example 8 (unknown):
```unknown
MuDataNumericalJointObsField.get_data_registry()
```

Example 9 (unknown):
```unknown
MuDataNumericalJointObsField.get_field_data()
```

Example 10 (unknown):
```unknown
MuDataNumericalJointObsField.get_modality()
```

Example 11 (unknown):
```unknown
MuDataNumericalJointObsField.get_summary_stats()
```

Example 12 (unknown):
```unknown
MuDataNumericalJointObsField.preregister()
```

Example 13 (unknown):
```unknown
MuDataNumericalJointObsField.register_field()
```

Example 14 (unknown):
```unknown
MuDataNumericalJointObsField.transfer_field()
```

Example 15 (unknown):
```unknown
MuDataNumericalJointObsField.validate_field()
```

Example 16 (unknown):
```unknown
MuDataNumericalJointObsField.view_state_registry()
```

Example 17 (python):
```python
adata_field
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_modality
```

Example 22 (unknown):
```unknown
self.mod_key
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
preregister
```

Example 25 (unknown):
```unknown
register_field
```

Example 26 (unknown):
```unknown
transfer_field
```

Example 27 (unknown):
```unknown
validate_field
```

Example 28 (unknown):
```unknown
view_state_registry
```

Example 29 (unknown):
```unknown
self.mod_key
```

Example 30 (unknown):
```unknown
register_field()
```

Example 31 (unknown):
```unknown
transfer_field()
```

Example 32 (unknown):
```unknown
MuDataNumericalJointObsField
```

Example 33 (python):
```python
MuDataNumericalJointObsField.adata_field
```

Example 34 (unknown):
```unknown
MuDataNumericalJointObsField.attr_key
```

Example 35 (unknown):
```unknown
MuDataNumericalJointObsField.attr_name
```

Example 36 (unknown):
```unknown
MuDataNumericalJointObsField.is_empty
```

Example 37 (unknown):
```unknown
MuDataNumericalJointObsField.mod_key
```

Example 38 (unknown):
```unknown
MuDataNumericalJointObsField.registry_key
```

Example 39 (unknown):
```unknown
MuDataNumericalJointObsField.get_data_registry()
```

Example 40 (unknown):
```unknown
MuDataNumericalJointObsField.get_field_data()
```

Example 41 (unknown):
```unknown
MuDataNumericalJointObsField.get_modality()
```

Example 42 (unknown):
```unknown
MuDataNumericalJointObsField.get_summary_stats()
```

Example 43 (unknown):
```unknown
MuDataNumericalJointObsField.preregister()
```

Example 44 (unknown):
```unknown
MuDataNumericalJointObsField.register_field()
```

Example 45 (unknown):
```unknown
MuDataNumericalJointObsField.transfer_field()
```

Example 46 (unknown):
```unknown
MuDataNumericalJointObsField.validate_field()
```

Example 47 (unknown):
```unknown
MuDataNumericalJointObsField.view_state_registry()
```

---

## scvi.data.fields.BaseMuDataWrapperClass — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.BaseMuDataWrapperClass.html

**Contents:**
- scvi.data.fields.BaseMuDataWrapperClass
- Contents
- scvi.data.fields.BaseMuDataWrapperClass#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

A wrapper class that adds MuData support for an AnnDataField.

The wrapper class makes calls to the self.adata_field instance using the appropriate modality and allows for manipulation at the MuData object level.

mod_key (str | None (default: None)) – Modality key where data is stored. If None, uses the top level MuData object attributes.

mod_required (bool (default: False)) – If True, raises ValueError when mod_key is None.

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.LabelsWithUnlabeledObsField

scvi.data.fields.MuDataWrapper

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
BaseMuDataWrapperClass
```

Example 2 (python):
```python
BaseMuDataWrapperClass.adata_field
```

Example 3 (unknown):
```unknown
BaseMuDataWrapperClass.attr_key
```

Example 4 (unknown):
```unknown
BaseMuDataWrapperClass.attr_name
```

Example 5 (unknown):
```unknown
BaseMuDataWrapperClass.is_empty
```

Example 6 (unknown):
```unknown
BaseMuDataWrapperClass.mod_key
```

Example 7 (unknown):
```unknown
BaseMuDataWrapperClass.registry_key
```

Example 8 (unknown):
```unknown
BaseMuDataWrapperClass.get_data_registry()
```

Example 9 (unknown):
```unknown
BaseMuDataWrapperClass.get_field_data()
```

Example 10 (unknown):
```unknown
BaseMuDataWrapperClass.get_modality()
```

Example 11 (unknown):
```unknown
BaseMuDataWrapperClass.get_summary_stats()
```

Example 12 (unknown):
```unknown
BaseMuDataWrapperClass.preregister()
```

Example 13 (unknown):
```unknown
BaseMuDataWrapperClass.register_field()
```

Example 14 (unknown):
```unknown
BaseMuDataWrapperClass.transfer_field()
```

Example 15 (unknown):
```unknown
BaseMuDataWrapperClass.validate_field()
```

Example 16 (unknown):
```unknown
BaseMuDataWrapperClass.view_state_registry()
```

Example 17 (python):
```python
self.adata_field
```

Example 18 (python):
```python
adata_field
```

Example 19 (unknown):
```unknown
registry_key
```

Example 20 (unknown):
```unknown
get_data_registry
```

Example 21 (unknown):
```unknown
get_field_data
```

Example 22 (unknown):
```unknown
get_modality
```

Example 23 (unknown):
```unknown
self.mod_key
```

Example 24 (unknown):
```unknown
get_summary_stats
```

Example 25 (unknown):
```unknown
preregister
```

Example 26 (unknown):
```unknown
register_field
```

Example 27 (unknown):
```unknown
transfer_field
```

Example 28 (unknown):
```unknown
validate_field
```

Example 29 (unknown):
```unknown
view_state_registry
```

Example 30 (unknown):
```unknown
self.mod_key
```

Example 31 (unknown):
```unknown
register_field()
```

Example 32 (unknown):
```unknown
transfer_field()
```

Example 33 (unknown):
```unknown
BaseMuDataWrapperClass
```

Example 34 (python):
```python
BaseMuDataWrapperClass.adata_field
```

Example 35 (unknown):
```unknown
BaseMuDataWrapperClass.attr_key
```

Example 36 (unknown):
```unknown
BaseMuDataWrapperClass.attr_name
```

Example 37 (unknown):
```unknown
BaseMuDataWrapperClass.is_empty
```

Example 38 (unknown):
```unknown
BaseMuDataWrapperClass.mod_key
```

Example 39 (unknown):
```unknown
BaseMuDataWrapperClass.registry_key
```

Example 40 (unknown):
```unknown
BaseMuDataWrapperClass.get_data_registry()
```

Example 41 (unknown):
```unknown
BaseMuDataWrapperClass.get_field_data()
```

Example 42 (unknown):
```unknown
BaseMuDataWrapperClass.get_modality()
```

Example 43 (unknown):
```unknown
BaseMuDataWrapperClass.get_summary_stats()
```

Example 44 (unknown):
```unknown
BaseMuDataWrapperClass.preregister()
```

Example 45 (unknown):
```unknown
BaseMuDataWrapperClass.register_field()
```

Example 46 (unknown):
```unknown
BaseMuDataWrapperClass.transfer_field()
```

Example 47 (unknown):
```unknown
BaseMuDataWrapperClass.validate_field()
```

Example 48 (unknown):
```unknown
BaseMuDataWrapperClass.view_state_registry()
```

---

## scvi.data.fields.MuDataVarmField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataVarmField.html

**Contents:**
- scvi.data.fields.MuDataVarmField
- Contents
- scvi.data.fields.MuDataVarmField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.MuDataObsmField

scvi.data.fields.MuDataNumericalJointObsField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataVarmField
```

Example 2 (python):
```python
MuDataVarmField.adata_field
```

Example 3 (unknown):
```unknown
MuDataVarmField.attr_key
```

Example 4 (unknown):
```unknown
MuDataVarmField.attr_name
```

Example 5 (unknown):
```unknown
MuDataVarmField.is_empty
```

Example 6 (unknown):
```unknown
MuDataVarmField.mod_key
```

Example 7 (unknown):
```unknown
MuDataVarmField.registry_key
```

Example 8 (unknown):
```unknown
MuDataVarmField.get_data_registry()
```

Example 9 (unknown):
```unknown
MuDataVarmField.get_field_data()
```

Example 10 (unknown):
```unknown
MuDataVarmField.get_modality()
```

Example 11 (unknown):
```unknown
MuDataVarmField.get_summary_stats()
```

Example 12 (unknown):
```unknown
MuDataVarmField.preregister()
```

Example 13 (unknown):
```unknown
MuDataVarmField.register_field()
```

Example 14 (unknown):
```unknown
MuDataVarmField.transfer_field()
```

Example 15 (unknown):
```unknown
MuDataVarmField.validate_field()
```

Example 16 (unknown):
```unknown
MuDataVarmField.view_state_registry()
```

Example 17 (python):
```python
adata_field
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_modality
```

Example 22 (unknown):
```unknown
self.mod_key
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
preregister
```

Example 25 (unknown):
```unknown
register_field
```

Example 26 (unknown):
```unknown
transfer_field
```

Example 27 (unknown):
```unknown
validate_field
```

Example 28 (unknown):
```unknown
view_state_registry
```

Example 29 (unknown):
```unknown
self.mod_key
```

Example 30 (unknown):
```unknown
register_field()
```

Example 31 (unknown):
```unknown
transfer_field()
```

Example 32 (unknown):
```unknown
MuDataVarmField
```

Example 33 (python):
```python
MuDataVarmField.adata_field
```

Example 34 (unknown):
```unknown
MuDataVarmField.attr_key
```

Example 35 (unknown):
```unknown
MuDataVarmField.attr_name
```

Example 36 (unknown):
```unknown
MuDataVarmField.is_empty
```

Example 37 (unknown):
```unknown
MuDataVarmField.mod_key
```

Example 38 (unknown):
```unknown
MuDataVarmField.registry_key
```

Example 39 (unknown):
```unknown
MuDataVarmField.get_data_registry()
```

Example 40 (unknown):
```unknown
MuDataVarmField.get_field_data()
```

Example 41 (unknown):
```unknown
MuDataVarmField.get_modality()
```

Example 42 (unknown):
```unknown
MuDataVarmField.get_summary_stats()
```

Example 43 (unknown):
```unknown
MuDataVarmField.preregister()
```

Example 44 (unknown):
```unknown
MuDataVarmField.register_field()
```

Example 45 (unknown):
```unknown
MuDataVarmField.transfer_field()
```

Example 46 (unknown):
```unknown
MuDataVarmField.validate_field()
```

Example 47 (unknown):
```unknown
MuDataVarmField.view_state_registry()
```

---

## scvi.data.fields.MuDataNumericalObsField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataNumericalObsField.html

**Contents:**
- scvi.data.fields.MuDataNumericalObsField
- Contents
- scvi.data.fields.MuDataNumericalObsField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.MuDataProteinLayerField

scvi.data.fields.MuDataNumericalVarField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataNumericalObsField
```

Example 2 (python):
```python
MuDataNumericalObsField.adata_field
```

Example 3 (unknown):
```unknown
MuDataNumericalObsField.attr_key
```

Example 4 (unknown):
```unknown
MuDataNumericalObsField.attr_name
```

Example 5 (unknown):
```unknown
MuDataNumericalObsField.is_empty
```

Example 6 (unknown):
```unknown
MuDataNumericalObsField.mod_key
```

Example 7 (unknown):
```unknown
MuDataNumericalObsField.registry_key
```

Example 8 (unknown):
```unknown
MuDataNumericalObsField.get_data_registry()
```

Example 9 (unknown):
```unknown
MuDataNumericalObsField.get_field_data()
```

Example 10 (unknown):
```unknown
MuDataNumericalObsField.get_modality()
```

Example 11 (unknown):
```unknown
MuDataNumericalObsField.get_summary_stats()
```

Example 12 (unknown):
```unknown
MuDataNumericalObsField.preregister()
```

Example 13 (unknown):
```unknown
MuDataNumericalObsField.register_field()
```

Example 14 (unknown):
```unknown
MuDataNumericalObsField.transfer_field()
```

Example 15 (unknown):
```unknown
MuDataNumericalObsField.validate_field()
```

Example 16 (unknown):
```unknown
MuDataNumericalObsField.view_state_registry()
```

Example 17 (python):
```python
adata_field
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_modality
```

Example 22 (unknown):
```unknown
self.mod_key
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
preregister
```

Example 25 (unknown):
```unknown
register_field
```

Example 26 (unknown):
```unknown
transfer_field
```

Example 27 (unknown):
```unknown
validate_field
```

Example 28 (unknown):
```unknown
view_state_registry
```

Example 29 (unknown):
```unknown
self.mod_key
```

Example 30 (unknown):
```unknown
register_field()
```

Example 31 (unknown):
```unknown
transfer_field()
```

Example 32 (unknown):
```unknown
MuDataNumericalObsField
```

Example 33 (python):
```python
MuDataNumericalObsField.adata_field
```

Example 34 (unknown):
```unknown
MuDataNumericalObsField.attr_key
```

Example 35 (unknown):
```unknown
MuDataNumericalObsField.attr_name
```

Example 36 (unknown):
```unknown
MuDataNumericalObsField.is_empty
```

Example 37 (unknown):
```unknown
MuDataNumericalObsField.mod_key
```

Example 38 (unknown):
```unknown
MuDataNumericalObsField.registry_key
```

Example 39 (unknown):
```unknown
MuDataNumericalObsField.get_data_registry()
```

Example 40 (unknown):
```unknown
MuDataNumericalObsField.get_field_data()
```

Example 41 (unknown):
```unknown
MuDataNumericalObsField.get_modality()
```

Example 42 (unknown):
```unknown
MuDataNumericalObsField.get_summary_stats()
```

Example 43 (unknown):
```unknown
MuDataNumericalObsField.preregister()
```

Example 44 (unknown):
```unknown
MuDataNumericalObsField.register_field()
```

Example 45 (unknown):
```unknown
MuDataNumericalObsField.transfer_field()
```

Example 46 (unknown):
```unknown
MuDataNumericalObsField.validate_field()
```

Example 47 (unknown):
```unknown
MuDataNumericalObsField.view_state_registry()
```

---

## scvi.data.fields.MuDataCategoricalJointVarField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataCategoricalJointVarField.html

**Contents:**
- scvi.data.fields.MuDataCategoricalJointVarField
- Contents
- scvi.data.fields.MuDataCategoricalJointVarField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.MuDataCategoricalJointObsField

scvi.data.AnnTorchDataset

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataCategoricalJointVarField
```

Example 2 (python):
```python
MuDataCategoricalJointVarField.adata_field
```

Example 3 (unknown):
```unknown
MuDataCategoricalJointVarField.attr_key
```

Example 4 (unknown):
```unknown
MuDataCategoricalJointVarField.attr_name
```

Example 5 (unknown):
```unknown
MuDataCategoricalJointVarField.is_empty
```

Example 6 (unknown):
```unknown
MuDataCategoricalJointVarField.mod_key
```

Example 7 (unknown):
```unknown
MuDataCategoricalJointVarField.registry_key
```

Example 8 (unknown):
```unknown
MuDataCategoricalJointVarField.get_data_registry()
```

Example 9 (unknown):
```unknown
MuDataCategoricalJointVarField.get_field_data()
```

Example 10 (unknown):
```unknown
MuDataCategoricalJointVarField.get_modality()
```

Example 11 (unknown):
```unknown
MuDataCategoricalJointVarField.get_summary_stats()
```

Example 12 (unknown):
```unknown
MuDataCategoricalJointVarField.preregister()
```

Example 13 (unknown):
```unknown
MuDataCategoricalJointVarField.register_field()
```

Example 14 (unknown):
```unknown
MuDataCategoricalJointVarField.transfer_field()
```

Example 15 (unknown):
```unknown
MuDataCategoricalJointVarField.validate_field()
```

Example 16 (unknown):
```unknown
MuDataCategoricalJointVarField.view_state_registry()
```

Example 17 (python):
```python
adata_field
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_modality
```

Example 22 (unknown):
```unknown
self.mod_key
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
preregister
```

Example 25 (unknown):
```unknown
register_field
```

Example 26 (unknown):
```unknown
transfer_field
```

Example 27 (unknown):
```unknown
validate_field
```

Example 28 (unknown):
```unknown
view_state_registry
```

Example 29 (unknown):
```unknown
self.mod_key
```

Example 30 (unknown):
```unknown
register_field()
```

Example 31 (unknown):
```unknown
transfer_field()
```

Example 32 (unknown):
```unknown
MuDataCategoricalJointVarField
```

Example 33 (python):
```python
MuDataCategoricalJointVarField.adata_field
```

Example 34 (unknown):
```unknown
MuDataCategoricalJointVarField.attr_key
```

Example 35 (unknown):
```unknown
MuDataCategoricalJointVarField.attr_name
```

Example 36 (unknown):
```unknown
MuDataCategoricalJointVarField.is_empty
```

Example 37 (unknown):
```unknown
MuDataCategoricalJointVarField.mod_key
```

Example 38 (unknown):
```unknown
MuDataCategoricalJointVarField.registry_key
```

Example 39 (unknown):
```unknown
MuDataCategoricalJointVarField.get_data_registry()
```

Example 40 (unknown):
```unknown
MuDataCategoricalJointVarField.get_field_data()
```

Example 41 (unknown):
```unknown
MuDataCategoricalJointVarField.get_modality()
```

Example 42 (unknown):
```unknown
MuDataCategoricalJointVarField.get_summary_stats()
```

Example 43 (unknown):
```unknown
MuDataCategoricalJointVarField.preregister()
```

Example 44 (unknown):
```unknown
MuDataCategoricalJointVarField.register_field()
```

Example 45 (unknown):
```unknown
MuDataCategoricalJointVarField.transfer_field()
```

Example 46 (unknown):
```unknown
MuDataCategoricalJointVarField.validate_field()
```

Example 47 (unknown):
```unknown
MuDataCategoricalJointVarField.view_state_registry()
```

---

## scvi.dataloaders.DataSplitter — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.dataloaders.DataSplitter.html

**Contents:**
- scvi.dataloaders.DataSplitter
- Contents
- scvi.dataloaders.DataSplitter#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Creates data loaders train_set, validation_set, test_set.

If train_size + validation_set < 1 then test_set is non-empty.

adata_manager (AnnDataManager) – AnnDataManager object that has been created via setup_anndata.

train_size (float | None (default: None)) – float, or None (default is None, which is practicaly 0.9 and potentially adding small last batch to validation cells)

validation_size (float | None (default: None)) – float, or None (default is None)

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

load_sparse_tensor (bool (default: False)) – EXPERIMENTAL If True, loads sparse CSR or CSC arrays in the input dataset as sparse Tensor with the same layout. Can lead to significant speedups in transferring data to GPUs, depending on the sparsity of the data.

pin_memory (bool (default: False)) – Whether to copy tensors into device-pinned memory before returning them. Passed into AnnDataLoader.

external_indexing (list[array, array, array] | None (default: None)) – A list of data split indices in the order of training, validation, and test sets. Validation and test set are not required and can be left empty.

**kwargs – Keyword args for data loader. If adata has labeled data, data loader class is SemiSupervisedDataLoader, else data loader class is AnnDataLoader.

CHECKPOINT_HYPER_PARAMS_KEY

CHECKPOINT_HYPER_PARAMS_NAME

CHECKPOINT_HYPER_PARAMS_TYPE

The collection of hyperparameters saved with save_hyperparameters().

The collection of hyperparameters saved with save_hyperparameters().

from_datasets([train_dataset, val_dataset, ...])

Create an instance from torch.utils.data.Dataset.

load_from_checkpoint(checkpoint_path[, ...])

Primary way of loading a datamodule from a checkpoint.

load_state_dict(state_dict)

Called when loading a checkpoint, implement to reload datamodule state given datamodule state_dict.

on_after_batch_transfer(batch, dataloader_idx)

Converts sparse tensors to dense if necessary.

on_before_batch_transfer(batch, dataloader_idx)

Override to alter or apply batch augmentations to your batch before it is transferred to the device.

on_exception(exception)

Called when the trainer execution is interrupted by an exception.

An iterable or collection of iterables specifying prediction samples.

Use this to download and prepare data.

save_hyperparameters(*args[, ignore, frame, ...])

Save arguments to hparams attribute.

Split indices in train/test/val sets.

Called when saving a checkpoint, implement to generate and save datamodule state.

Called at the end of fit (train + validate), validate, test, or predict.

Create test data loader.

Create train data loader.

transfer_batch_to_device(batch, device, ...)

Override this hook if your DataLoader returns tensors wrapped in a custom data structure.

Create validation data loader.

The collection of hyperparameters saved with save_hyperparameters(). It is mutable by the user. For the frozen set of initial hyperparameters, use hparams_initial.

Mutable hyperparameters dictionary

The collection of hyperparameters saved with save_hyperparameters(). These contents are read-only. Manual updates to the saved hyperparameters can instead be performed through hparams.

immutable initial hyperparameters

Create an instance from torch.utils.data.Dataset.

train_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for train_dataloader()

val_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for val_dataloader()

test_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for test_dataloader()

predict_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for predict_dataloader()

batch_size (int (default: 1)) – Batch size to use for each dataloader. Default is 1. This parameter gets forwarded to the __init__ if the datamodule has such a name defined in its signature.

num_workers (int (default: 0)) – Number of subprocesses to use for data loading. 0 means that the data will be loaded in the main process. Number of CPUs available. This parameter gets forwarded to the __init__ if the datamodule has such a name defined in its signature.

**datamodule_kwargs (Any) – Additional parameters that get passed down to the datamodule’s __init__.

Primary way of loading a datamodule from a checkpoint. When Lightning saves a checkpoint it stores the arguments passed to __init__ in the checkpoint under "datamodule_hyper_parameters".

Any arguments specified through **kwargs will override args stored in "datamodule_hyper_parameters".

checkpoint_path (Union[str, Path, IO]) – Path to checkpoint. This can also be a URL, or file-like object

map_location (Union[device, str, int, Callable[[UntypedStorage, str], Optional[UntypedStorage]], dict[Union[device, str, int], Union[device, str, int]], None] (default: None)) – If your checkpoint saved a GPU model and you now load on CPUs or a different number of GPUs, use this to map to the new setup. The behaviour is the same as in torch.load().

hparams_file (Union[str, Path, None] (default: None)) – Optional path to a .yaml or .csv file with hierarchical structure as in this example: dataloader: batch_size: 32 You most likely won’t need this since Lightning will always save the hyperparameters to the checkpoint. However, if your checkpoint weights don’t have the hyperparameters saved, use this method to pass in a .yaml file with the hparams you’d like to use. These will be converted into a dict and passed into your LightningDataModule for use. If your datamodule’s hparams argument is Namespace and .yaml file has hierarchical structure, you need to refactor your datamodule to treat hparams as dict.

Optional path to a .yaml or .csv file with hierarchical structure as in this example:

You most likely won’t need this since Lightning will always save the hyperparameters to the checkpoint. However, if your checkpoint weights don’t have the hyperparameters saved, use this method to pass in a .yaml file with the hparams you’d like to use. These will be converted into a dict and passed into your LightningDataModule for use.

If your datamodule’s hparams argument is Namespace and .yaml file has hierarchical structure, you need to refactor your datamodule to treat hparams as dict.

**kwargs (Any) – Any extra keyword args needed to init the datamodule. Can also be used to override saved hyperparameter values.

LightningDataModule instance with loaded weights and hyperparameters (if available).

load_from_checkpoint is a class method. You must use your LightningDataModule class to call it instead of the LightningDataModule instance, or a TypeError will be raised.

Called when loading a checkpoint, implement to reload datamodule state given datamodule state_dict.

state_dict (dict[str, Any]) – the datamodule state returned by state_dict.

Converts sparse tensors to dense if necessary.

Override to alter or apply batch augmentations to your batch before it is transferred to the device.

To check the current state of execution of this hook you can use self.trainer.training/testing/validating/predicting so that you can add different logic as per your requirement.

batch (Any) – A batch of data that needs to be altered or augmented.

dataloader_idx (int) – The index of the dataloader to which the batch belongs.

on_after_batch_transfer()

transfer_batch_to_device()

Called when the trainer execution is interrupted by an exception.

An iterable or collection of iterables specifying prediction samples.

For more information about multiple dataloaders, see this section.

It’s recommended that all data downloads and preparation happen in prepare_data().

Lightning tries to add the correct sampler for distributed and arbitrary hardware There is no need to set it yourself.

A torch.utils.data.DataLoader or a sequence of them specifying prediction samples.

Use this to download and prepare data. Downloading and saving data with multiple processes (distributed settings) will result in corrupted data. Lightning ensures this method is called only within a single process, so you can safely add your downloading logic within.

DO NOT set state to the model (use setup instead) since this is NOT called on every device

In a distributed environment, prepare_data can be called in two ways (using prepare_data_per_node)

Once per node. This is the default and is only called on LOCAL_RANK=0.

Once in total. Only called on GLOBAL_RANK=0.

This is called before requesting the dataloaders:

Save arguments to hparams attribute.

args (Any) – single object of dict, NameSpace or OmegaConf or string names or arguments from class __init__

ignore (Union[Sequence[str], str, None] (default: None)) – an argument name or a list of argument names from class __init__ to be ignored

frame (Optional[FrameType] (default: None)) – a frame object. Default is None

logger (bool (default: True)) – Whether to send the hyperparameters to the logger. Default: True

Split indices in train/test/val sets.

Called when saving a checkpoint, implement to generate and save datamodule state.

A dictionary containing datamodule state.

Called at the end of fit (train + validate), validate, test, or predict.

stage (str) – either 'fit', 'validate', 'test', or 'predict'

Create test data loader.

Create train data loader.

Override this hook if your DataLoader returns tensors wrapped in a custom data structure.

The data types listed below (and any arbitrary nesting of them) are supported out of the box:

torch.Tensor or anything that implements .to(…)

For anything else, you need to define how the data is moved to the target device (CPU, GPU, TPU, …).

This hook should only transfer the data and not modify it, nor should it move the data to any other device than the one passed in as argument (unless you know what you are doing). To check the current state of execution of this hook you can use self.trainer.training/testing/validating/predicting so that you can add different logic as per your requirement.

batch (Any) – A batch of data that needs to be transferred to a new device.

device (device) – The target device as defined in PyTorch.

dataloader_idx (int) – The index of the dataloader to which the batch belongs.

A reference to the data on the new device.

move_data_to_device()

apply_to_collection()

Create validation data loader.

scvi.dataloaders.ConcatDataLoader

scvi.dataloaders.SemiSupervisedDataLoader

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
DataSplitter
```

Example 2 (unknown):
```unknown
DataSplitter.CHECKPOINT_HYPER_PARAMS_KEY
```

Example 3 (unknown):
```unknown
DataSplitter.CHECKPOINT_HYPER_PARAMS_NAME
```

Example 4 (unknown):
```unknown
DataSplitter.CHECKPOINT_HYPER_PARAMS_TYPE
```

Example 5 (unknown):
```unknown
DataSplitter.hparams
```

Example 6 (unknown):
```unknown
DataSplitter.hparams_initial
```

Example 7 (unknown):
```unknown
DataSplitter.name
```

Example 8 (unknown):
```unknown
DataSplitter.from_datasets()
```

Example 9 (unknown):
```unknown
DataSplitter.load_from_checkpoint()
```

Example 10 (unknown):
```unknown
DataSplitter.load_state_dict()
```

Example 11 (unknown):
```unknown
DataSplitter.on_after_batch_transfer()
```

Example 12 (unknown):
```unknown
DataSplitter.on_before_batch_transfer()
```

Example 13 (unknown):
```unknown
DataSplitter.on_exception()
```

Example 14 (unknown):
```unknown
DataSplitter.predict_dataloader()
```

Example 15 (unknown):
```unknown
DataSplitter.prepare_data()
```

Example 16 (unknown):
```unknown
DataSplitter.save_hyperparameters()
```

Example 17 (unknown):
```unknown
DataSplitter.setup()
```

Example 18 (unknown):
```unknown
DataSplitter.state_dict()
```

Example 19 (unknown):
```unknown
DataSplitter.teardown()
```

Example 20 (unknown):
```unknown
DataSplitter.test_dataloader()
```

Example 21 (unknown):
```unknown
DataSplitter.train_dataloader()
```

Example 22 (unknown):
```unknown
DataSplitter.transfer_batch_to_device()
```

Example 23 (unknown):
```unknown
DataSplitter.val_dataloader()
```

Example 24 (unknown):
```unknown
validation_set
```

Example 25 (unknown):
```unknown
train_size + validation_set < 1
```

Example 26 (unknown):
```unknown
AnnDataManager
```

Example 27 (unknown):
```unknown
AnnDataManager
```

Example 28 (unknown):
```unknown
setup_anndata
```

Example 29 (unknown):
```unknown
EXPERIMENTAL
```

Example 30 (unknown):
```unknown
AnnDataLoader
```

Example 31 (unknown):
```unknown
SemiSupervisedDataLoader
```

Example 32 (unknown):
```unknown
AnnDataLoader
```

Example 33 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> scvi.model.SCVI.setup_anndata(adata)
>>> adata_manager = scvi.model.SCVI(adata).adata_manager
>>> splitter = DataSplitter(adata)
>>> splitter.setup()
>>> train_dl = splitter.train_dataloader()
```

Example 34 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> scvi.model.SCVI.setup_anndata(adata)
>>> adata_manager = scvi.model.SCVI(adata).adata_manager
>>> splitter = DataSplitter(adata)
>>> splitter.setup()
>>> train_dl = splitter.train_dataloader()
```

Example 35 (unknown):
```unknown
CHECKPOINT_HYPER_PARAMS_KEY
```

Example 36 (unknown):
```unknown
CHECKPOINT_HYPER_PARAMS_NAME
```

Example 37 (unknown):
```unknown
CHECKPOINT_HYPER_PARAMS_TYPE
```

Example 38 (unknown):
```unknown
save_hyperparameters()
```

Example 39 (unknown):
```unknown
hparams_initial
```

Example 40 (unknown):
```unknown
save_hyperparameters()
```

Example 41 (unknown):
```unknown
from_datasets
```

Example 42 (unknown):
```unknown
load_from_checkpoint
```

Example 43 (unknown):
```unknown
load_state_dict
```

Example 44 (unknown):
```unknown
on_after_batch_transfer
```

Example 45 (unknown):
```unknown
on_before_batch_transfer
```

Example 46 (unknown):
```unknown
on_exception
```

Example 47 (unknown):
```unknown
predict_dataloader
```

Example 48 (unknown):
```unknown
prepare_data
```

Example 49 (unknown):
```unknown
save_hyperparameters
```

Example 50 (unknown):
```unknown
test_dataloader
```

Example 51 (unknown):
```unknown
train_dataloader
```

Example 52 (unknown):
```unknown
transfer_batch_to_device
```

Example 53 (unknown):
```unknown
val_dataloader
```

Example 54 (unknown):
```unknown
save_hyperparameters()
```

Example 55 (unknown):
```unknown
hparams_initial
```

Example 56 (unknown):
```unknown
save_hyperparameters()
```

Example 57 (unknown):
```unknown
LightningDataModule
```

Example 58 (unknown):
```unknown
"datamodule_hyper_parameters"
```

Example 59 (unknown):
```unknown
"datamodule_hyper_parameters"
```

Example 60 (unknown):
```unknown
UntypedStorage
```

Example 61 (unknown):
```unknown
UntypedStorage
```

Example 62 (unknown):
```unknown
torch.load()
```

Example 63 (unknown):
```unknown
dataloader:
    batch_size: 32
```

Example 64 (unknown):
```unknown
dataloader:
    batch_size: 32
```

Example 65 (unknown):
```unknown
LightningDataModule
```

Example 66 (unknown):
```unknown
LightningDataModule
```

Example 67 (unknown):
```unknown
load_from_checkpoint
```

Example 68 (unknown):
```unknown
LightningDataModule
```

Example 69 (unknown):
```unknown
LightningDataModule
```

Example 70 (python):
```python
# load weights without mapping ...
datamodule = MyLightningDataModule.load_from_checkpoint('path/to/checkpoint.ckpt')

# or load weights and hyperparameters from separate files.
datamodule = MyLightningDataModule.load_from_checkpoint(
    'path/to/checkpoint.ckpt',
    hparams_file='/path/to/hparams_file.yaml'
)

# override some of the params with new values
datamodule = MyLightningDataModule.load_from_checkpoint(
    PATH,
    batch_size=32,
    num_workers=10,
)
```

Example 71 (python):
```python
# load weights without mapping ...
datamodule = MyLightningDataModule.load_from_checkpoint('path/to/checkpoint.ckpt')

# or load weights and hyperparameters from separate files.
datamodule = MyLightningDataModule.load_from_checkpoint(
    'path/to/checkpoint.ckpt',
    hparams_file='/path/to/hparams_file.yaml'
)

# override some of the params with new values
datamodule = MyLightningDataModule.load_from_checkpoint(
    PATH,
    batch_size=32,
    num_workers=10,
)
```

Example 72 (unknown):
```unknown
self.trainer.training/testing/validating/predicting
```

Example 73 (python):
```python
def on_before_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = transforms(batch['x'])
    return batch
```

Example 74 (python):
```python
def on_before_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = transforms(batch['x'])
    return batch
```

Example 75 (unknown):
```unknown
on_after_batch_transfer()
```

Example 76 (unknown):
```unknown
transfer_batch_to_device()
```

Example 77 (unknown):
```unknown
prepare_data()
```

Example 78 (unknown):
```unknown
prepare_data()
```

Example 79 (unknown):
```unknown
torch.utils.data.DataLoader
```

Example 80 (python):
```python
def prepare_data(self):
    # good
    download_data()
    tokenize()
    etc()

    # bad
    self.split = data_split
    self.some_state = some_other_state()
```

Example 81 (python):
```python
def prepare_data(self):
    # good
    download_data()
    tokenize()
    etc()

    # bad
    self.split = data_split
    self.some_state = some_other_state()
```

Example 82 (unknown):
```unknown
prepare_data
```

Example 83 (python):
```python
# DEFAULT
# called once per node on LOCAL_RANK=0 of that node
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = True


# call on GLOBAL_RANK=0 (great for shared file systems)
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = False
```

Example 84 (python):
```python
# DEFAULT
# called once per node on LOCAL_RANK=0 of that node
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = True


# call on GLOBAL_RANK=0 (great for shared file systems)
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = False
```

Example 85 (unknown):
```unknown
model.prepare_data()
initialize_distributed()
model.setup(stage)
model.train_dataloader()
model.val_dataloader()
model.test_dataloader()
model.predict_dataloader()
```

Example 86 (unknown):
```unknown
model.prepare_data()
initialize_distributed()
model.setup(stage)
model.train_dataloader()
model.val_dataloader()
model.test_dataloader()
model.predict_dataloader()
```

Example 87 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # manually assign arguments
...         self.save_hyperparameters('arg1', 'arg3')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 88 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # manually assign arguments
...         self.save_hyperparameters('arg1', 'arg3')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 89 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class AutomaticArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # equivalent automatic
...         self.save_hyperparameters()
...     def forward(self, *args, **kwargs):
...         ...
>>> model = AutomaticArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg2": abc
"arg3": 3.14
```

Example 90 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class AutomaticArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # equivalent automatic
...         self.save_hyperparameters()
...     def forward(self, *args, **kwargs):
...         ...
>>> model = AutomaticArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg2": abc
"arg3": 3.14
```

Example 91 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class SingleArgModel(HyperparametersMixin):
...     def __init__(self, params):
...         super().__init__()
...         # manually assign single argument
...         self.save_hyperparameters(params)
...     def forward(self, *args, **kwargs):
...         ...
>>> model = SingleArgModel(Namespace(p1=1, p2='abc', p3=3.14))
>>> model.hparams
"p1": 1
"p2": abc
"p3": 3.14
```

Example 92 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class SingleArgModel(HyperparametersMixin):
...     def __init__(self, params):
...         super().__init__()
...         # manually assign single argument
...         self.save_hyperparameters(params)
...     def forward(self, *args, **kwargs):
...         ...
>>> model = SingleArgModel(Namespace(p1=1, p2='abc', p3=3.14))
>>> model.hparams
"p1": 1
"p2": abc
"p3": 3.14
```

Example 93 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # pass argument(s) to ignore as a string or in a list
...         self.save_hyperparameters(ignore='arg2')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 94 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # pass argument(s) to ignore as a string or in a list
...         self.save_hyperparameters(ignore='arg2')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 95 (unknown):
```unknown
torch.Tensor
```

Example 96 (unknown):
```unknown
self.trainer.training/testing/validating/predicting
```

Example 97 (python):
```python
def transfer_batch_to_device(self, batch, device, dataloader_idx):
    if isinstance(batch, CustomBatch):
        # move all tensors in your custom data structure to the device
        batch.samples = batch.samples.to(device)
        batch.targets = batch.targets.to(device)
    elif dataloader_idx == 0:
        # skip device transfer for the first dataloader or anything you wish
        pass
    else:
        batch = super().transfer_batch_to_device(batch, device, dataloader_idx)
    return batch
```

Example 98 (python):
```python
def transfer_batch_to_device(self, batch, device, dataloader_idx):
    if isinstance(batch, CustomBatch):
        # move all tensors in your custom data structure to the device
        batch.samples = batch.samples.to(device)
        batch.targets = batch.targets.to(device)
    elif dataloader_idx == 0:
        # skip device transfer for the first dataloader or anything you wish
        pass
    else:
        batch = super().transfer_batch_to_device(batch, device, dataloader_idx)
    return batch
```

Example 99 (unknown):
```unknown
move_data_to_device()
```

Example 100 (unknown):
```unknown
apply_to_collection()
```

Example 101 (unknown):
```unknown
DataSplitter
```

Example 102 (unknown):
```unknown
DataSplitter.CHECKPOINT_HYPER_PARAMS_KEY
```

Example 103 (unknown):
```unknown
DataSplitter.CHECKPOINT_HYPER_PARAMS_NAME
```

Example 104 (unknown):
```unknown
DataSplitter.CHECKPOINT_HYPER_PARAMS_TYPE
```

Example 105 (unknown):
```unknown
DataSplitter.hparams
```

Example 106 (unknown):
```unknown
DataSplitter.hparams_initial
```

Example 107 (unknown):
```unknown
DataSplitter.name
```

Example 108 (unknown):
```unknown
DataSplitter.from_datasets()
```

Example 109 (unknown):
```unknown
DataSplitter.load_from_checkpoint()
```

Example 110 (unknown):
```unknown
DataSplitter.load_state_dict()
```

Example 111 (unknown):
```unknown
DataSplitter.on_after_batch_transfer()
```

Example 112 (unknown):
```unknown
DataSplitter.on_before_batch_transfer()
```

Example 113 (unknown):
```unknown
DataSplitter.on_exception()
```

Example 114 (unknown):
```unknown
DataSplitter.predict_dataloader()
```

Example 115 (unknown):
```unknown
DataSplitter.prepare_data()
```

Example 116 (unknown):
```unknown
DataSplitter.save_hyperparameters()
```

Example 117 (unknown):
```unknown
DataSplitter.setup()
```

Example 118 (unknown):
```unknown
DataSplitter.state_dict()
```

Example 119 (unknown):
```unknown
DataSplitter.teardown()
```

Example 120 (unknown):
```unknown
DataSplitter.test_dataloader()
```

Example 121 (unknown):
```unknown
DataSplitter.train_dataloader()
```

Example 122 (unknown):
```unknown
DataSplitter.transfer_batch_to_device()
```

Example 123 (unknown):
```unknown
DataSplitter.val_dataloader()
```

---

## scvi.data.fields.MuDataNumericalVarField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataNumericalVarField.html

**Contents:**
- scvi.data.fields.MuDataNumericalVarField
- Contents
- scvi.data.fields.MuDataNumericalVarField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.MuDataNumericalObsField

scvi.data.fields.MuDataCategoricalObsField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataNumericalVarField
```

Example 2 (python):
```python
MuDataNumericalVarField.adata_field
```

Example 3 (unknown):
```unknown
MuDataNumericalVarField.attr_key
```

Example 4 (unknown):
```unknown
MuDataNumericalVarField.attr_name
```

Example 5 (unknown):
```unknown
MuDataNumericalVarField.is_empty
```

Example 6 (unknown):
```unknown
MuDataNumericalVarField.mod_key
```

Example 7 (unknown):
```unknown
MuDataNumericalVarField.registry_key
```

Example 8 (unknown):
```unknown
MuDataNumericalVarField.get_data_registry()
```

Example 9 (unknown):
```unknown
MuDataNumericalVarField.get_field_data()
```

Example 10 (unknown):
```unknown
MuDataNumericalVarField.get_modality()
```

Example 11 (unknown):
```unknown
MuDataNumericalVarField.get_summary_stats()
```

Example 12 (unknown):
```unknown
MuDataNumericalVarField.preregister()
```

Example 13 (unknown):
```unknown
MuDataNumericalVarField.register_field()
```

Example 14 (unknown):
```unknown
MuDataNumericalVarField.transfer_field()
```

Example 15 (unknown):
```unknown
MuDataNumericalVarField.validate_field()
```

Example 16 (unknown):
```unknown
MuDataNumericalVarField.view_state_registry()
```

Example 17 (python):
```python
adata_field
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_modality
```

Example 22 (unknown):
```unknown
self.mod_key
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
preregister
```

Example 25 (unknown):
```unknown
register_field
```

Example 26 (unknown):
```unknown
transfer_field
```

Example 27 (unknown):
```unknown
validate_field
```

Example 28 (unknown):
```unknown
view_state_registry
```

Example 29 (unknown):
```unknown
self.mod_key
```

Example 30 (unknown):
```unknown
register_field()
```

Example 31 (unknown):
```unknown
transfer_field()
```

Example 32 (unknown):
```unknown
MuDataNumericalVarField
```

Example 33 (python):
```python
MuDataNumericalVarField.adata_field
```

Example 34 (unknown):
```unknown
MuDataNumericalVarField.attr_key
```

Example 35 (unknown):
```unknown
MuDataNumericalVarField.attr_name
```

Example 36 (unknown):
```unknown
MuDataNumericalVarField.is_empty
```

Example 37 (unknown):
```unknown
MuDataNumericalVarField.mod_key
```

Example 38 (unknown):
```unknown
MuDataNumericalVarField.registry_key
```

Example 39 (unknown):
```unknown
MuDataNumericalVarField.get_data_registry()
```

Example 40 (unknown):
```unknown
MuDataNumericalVarField.get_field_data()
```

Example 41 (unknown):
```unknown
MuDataNumericalVarField.get_modality()
```

Example 42 (unknown):
```unknown
MuDataNumericalVarField.get_summary_stats()
```

Example 43 (unknown):
```unknown
MuDataNumericalVarField.preregister()
```

Example 44 (unknown):
```unknown
MuDataNumericalVarField.register_field()
```

Example 45 (unknown):
```unknown
MuDataNumericalVarField.transfer_field()
```

Example 46 (unknown):
```unknown
MuDataNumericalVarField.validate_field()
```

Example 47 (unknown):
```unknown
MuDataNumericalVarField.view_state_registry()
```

---

## scvi.data.heart_cell_atlas_subsampled — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.heart_cell_atlas_subsampled.html

**Contents:**
- scvi.data.heart_cell_atlas_subsampled
- Contents
- scvi.data.heart_cell_atlas_subsampled#

Combined single cell and single nuclei RNA-Seq data of 485K cardiac cells with annotations.

Dataset was filtered down randomly to 20k cells using subsample(). The original data can be downloaded from https://www.heartcellatlas.org/#DataSources.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

remove_nuisance_clusters (bool (default: True)) – Remove doublets and unsassigned cells

The data were filtered using the following sequence:

scvi.data.spleen_lymph_cite_seq

scvi.data.pbmcs_10x_cite_seq

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
heart_cell_atlas_subsampled()
```

Example 2 (unknown):
```unknown
subsample()
```

Example 3 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> bdata = sc.pp.subsample(adata, n_obs=20000, copy=True)
>>> sc.pp.filter_genes(bdata, min_counts=3)
>>> bdata.write_h5ad(path, compression="gzip")
```

Example 4 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> bdata = sc.pp.subsample(adata, n_obs=20000, copy=True)
>>> sc.pp.filter_genes(bdata, min_counts=3)
>>> bdata.write_h5ad(path, compression="gzip")
```

Example 5 (python):
```python
>>> import scvi
>>> adata = scvi.data.heart_cell_atlas_subsampled()
```

Example 6 (python):
```python
>>> import scvi
>>> adata = scvi.data.heart_cell_atlas_subsampled()
```

Example 7 (unknown):
```unknown
heart_cell_atlas_subsampled()
```

---

## scvi.dataloaders.ConcatDataLoader — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.dataloaders.ConcatDataLoader.html

**Contents:**
- scvi.dataloaders.ConcatDataLoader
- Contents
- scvi.dataloaders.ConcatDataLoader#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

DataLoader that supports a list of list of indices to load.

adata_manager (AnnDataManager) – AnnDataManager object that has been created via setup_anndata.

indices_list (list[list[int]]) – List where each element is a list of indices in the adata to load

shuffle (bool (default: False)) – Whether the data should be shuffled

batch_size (int (default: 128)) – minibatch size to load each iteration

data_and_attributes (dict | None (default: None)) – Dictionary with keys representing keys in data registry (adata_manager.data_registry) and value equal to desired numpy loading type (later made into torch tensor). If None, defaults to all registered data.

drop_last (bool | int (default: False)) – If True and the dataset is not evenly divisible by batch_size, the last incomplete batch is dropped. If False and the dataset is not evenly divisible by batch_size, then the last batch will be smaller than batch_size.

distributed_sampler (bool (default: False)) – EXPERIMENTAL Whether to use BatchDistributedSampler as the sampler. If True, sampler must be None.

data_loader_kwargs – Keyword arguments for DataLoader

multiprocessing_context

check_worker_number_rationality()

scvi.dataloaders.CollectionAdapter

scvi.dataloaders.DataSplitter

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
ConcatDataLoader
```

Example 2 (unknown):
```unknown
ConcatDataLoader.multiprocessing_context
```

Example 3 (unknown):
```unknown
ConcatDataLoader.dataset
```

Example 4 (unknown):
```unknown
ConcatDataLoader.batch_size
```

Example 5 (unknown):
```unknown
ConcatDataLoader.num_workers
```

Example 6 (unknown):
```unknown
ConcatDataLoader.pin_memory
```

Example 7 (unknown):
```unknown
ConcatDataLoader.drop_last
```

Example 8 (unknown):
```unknown
ConcatDataLoader.timeout
```

Example 9 (unknown):
```unknown
ConcatDataLoader.sampler
```

Example 10 (unknown):
```unknown
ConcatDataLoader.pin_memory_device
```

Example 11 (unknown):
```unknown
ConcatDataLoader.prefetch_factor
```

Example 12 (unknown):
```unknown
ConcatDataLoader.check_worker_number_rationality()
```

Example 13 (unknown):
```unknown
AnnDataManager
```

Example 14 (unknown):
```unknown
AnnDataManager
```

Example 15 (unknown):
```unknown
setup_anndata
```

Example 16 (python):
```python
adata_manager.data_registry
```

Example 17 (unknown):
```unknown
EXPERIMENTAL
```

Example 18 (unknown):
```unknown
BatchDistributedSampler
```

Example 19 (unknown):
```unknown
multiprocessing_context
```

Example 20 (unknown):
```unknown
num_workers
```

Example 21 (unknown):
```unknown
pin_memory_device
```

Example 22 (unknown):
```unknown
prefetch_factor
```

Example 23 (unknown):
```unknown
check_worker_number_rationality
```

Example 24 (unknown):
```unknown
ConcatDataLoader
```

Example 25 (unknown):
```unknown
ConcatDataLoader.multiprocessing_context
```

Example 26 (unknown):
```unknown
ConcatDataLoader.dataset
```

Example 27 (unknown):
```unknown
ConcatDataLoader.batch_size
```

Example 28 (unknown):
```unknown
ConcatDataLoader.num_workers
```

Example 29 (unknown):
```unknown
ConcatDataLoader.pin_memory
```

Example 30 (unknown):
```unknown
ConcatDataLoader.drop_last
```

Example 31 (unknown):
```unknown
ConcatDataLoader.timeout
```

Example 32 (unknown):
```unknown
ConcatDataLoader.sampler
```

Example 33 (unknown):
```unknown
ConcatDataLoader.pin_memory_device
```

Example 34 (unknown):
```unknown
ConcatDataLoader.prefetch_factor
```

Example 35 (unknown):
```unknown
ConcatDataLoader.check_worker_number_rationality()
```

---

## scvi.data.fields.MuDataCategoricalJointObsField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataCategoricalJointObsField.html

**Contents:**
- scvi.data.fields.MuDataCategoricalJointObsField
- Contents
- scvi.data.fields.MuDataCategoricalJointObsField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.MuDataNumericalJointVarField

scvi.data.fields.MuDataCategoricalJointVarField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataCategoricalJointObsField
```

Example 2 (python):
```python
MuDataCategoricalJointObsField.adata_field
```

Example 3 (unknown):
```unknown
MuDataCategoricalJointObsField.attr_key
```

Example 4 (unknown):
```unknown
MuDataCategoricalJointObsField.attr_name
```

Example 5 (unknown):
```unknown
MuDataCategoricalJointObsField.is_empty
```

Example 6 (unknown):
```unknown
MuDataCategoricalJointObsField.mod_key
```

Example 7 (unknown):
```unknown
MuDataCategoricalJointObsField.registry_key
```

Example 8 (unknown):
```unknown
MuDataCategoricalJointObsField.get_data_registry()
```

Example 9 (unknown):
```unknown
MuDataCategoricalJointObsField.get_field_data()
```

Example 10 (unknown):
```unknown
MuDataCategoricalJointObsField.get_modality()
```

Example 11 (unknown):
```unknown
MuDataCategoricalJointObsField.get_summary_stats()
```

Example 12 (unknown):
```unknown
MuDataCategoricalJointObsField.preregister()
```

Example 13 (unknown):
```unknown
MuDataCategoricalJointObsField.register_field()
```

Example 14 (unknown):
```unknown
MuDataCategoricalJointObsField.transfer_field()
```

Example 15 (unknown):
```unknown
MuDataCategoricalJointObsField.validate_field()
```

Example 16 (unknown):
```unknown
MuDataCategoricalJointObsField.view_state_registry()
```

Example 17 (python):
```python
adata_field
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_modality
```

Example 22 (unknown):
```unknown
self.mod_key
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
preregister
```

Example 25 (unknown):
```unknown
register_field
```

Example 26 (unknown):
```unknown
transfer_field
```

Example 27 (unknown):
```unknown
validate_field
```

Example 28 (unknown):
```unknown
view_state_registry
```

Example 29 (unknown):
```unknown
self.mod_key
```

Example 30 (unknown):
```unknown
register_field()
```

Example 31 (unknown):
```unknown
transfer_field()
```

Example 32 (unknown):
```unknown
MuDataCategoricalJointObsField
```

Example 33 (python):
```python
MuDataCategoricalJointObsField.adata_field
```

Example 34 (unknown):
```unknown
MuDataCategoricalJointObsField.attr_key
```

Example 35 (unknown):
```unknown
MuDataCategoricalJointObsField.attr_name
```

Example 36 (unknown):
```unknown
MuDataCategoricalJointObsField.is_empty
```

Example 37 (unknown):
```unknown
MuDataCategoricalJointObsField.mod_key
```

Example 38 (unknown):
```unknown
MuDataCategoricalJointObsField.registry_key
```

Example 39 (unknown):
```unknown
MuDataCategoricalJointObsField.get_data_registry()
```

Example 40 (unknown):
```unknown
MuDataCategoricalJointObsField.get_field_data()
```

Example 41 (unknown):
```unknown
MuDataCategoricalJointObsField.get_modality()
```

Example 42 (unknown):
```unknown
MuDataCategoricalJointObsField.get_summary_stats()
```

Example 43 (unknown):
```unknown
MuDataCategoricalJointObsField.preregister()
```

Example 44 (unknown):
```unknown
MuDataCategoricalJointObsField.register_field()
```

Example 45 (unknown):
```unknown
MuDataCategoricalJointObsField.transfer_field()
```

Example 46 (unknown):
```unknown
MuDataCategoricalJointObsField.validate_field()
```

Example 47 (unknown):
```unknown
MuDataCategoricalJointObsField.view_state_registry()
```

---

## scvi.data.fields.CategoricalVarField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.CategoricalVarField.html

**Contents:**
- scvi.data.fields.CategoricalVarField
- Contents
- scvi.data.fields.CategoricalVarField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

An AnnDataField for categorical .var attributes in the AnnData data structure.

CATEGORICAL_MAPPING_KEY

The key of the data field within the relevant AnnData attribute.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(state_registry)

register_field(adata)

transfer_field(state_registry, adata_target)

Transfer field from registry to target AnnData.

validate_field(adata)

view_state_registry(state_registry)

The modality key of the data field within the MuData (if applicable).

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Transfer field from registry to target AnnData.

scvi.data.fields.CategoricalObsField

scvi.data.fields.NumericalJointObsField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
CategoricalVarField
```

Example 2 (unknown):
```unknown
CategoricalVarField.CATEGORICAL_MAPPING_KEY
```

Example 3 (unknown):
```unknown
CategoricalVarField.ORIGINAL_ATTR_KEY
```

Example 4 (unknown):
```unknown
CategoricalVarField.attr_key
```

Example 5 (unknown):
```unknown
CategoricalVarField.attr_name
```

Example 6 (unknown):
```unknown
CategoricalVarField.is_empty
```

Example 7 (unknown):
```unknown
CategoricalVarField.mod_key
```

Example 8 (unknown):
```unknown
CategoricalVarField.registry_key
```

Example 9 (unknown):
```unknown
CategoricalVarField.get_data_registry()
```

Example 10 (unknown):
```unknown
CategoricalVarField.get_field_data()
```

Example 11 (unknown):
```unknown
CategoricalVarField.get_summary_stats()
```

Example 12 (unknown):
```unknown
CategoricalVarField.register_field()
```

Example 13 (unknown):
```unknown
CategoricalVarField.transfer_field()
```

Example 14 (unknown):
```unknown
CategoricalVarField.validate_field()
```

Example 15 (unknown):
```unknown
CategoricalVarField.view_state_registry()
```

Example 16 (unknown):
```unknown
CATEGORICAL_MAPPING_KEY
```

Example 17 (unknown):
```unknown
ORIGINAL_ATTR_KEY
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_summary_stats
```

Example 22 (unknown):
```unknown
register_field
```

Example 23 (unknown):
```unknown
transfer_field
```

Example 24 (unknown):
```unknown
validate_field
```

Example 25 (unknown):
```unknown
view_state_registry
```

Example 26 (unknown):
```unknown
CategoricalVarField
```

Example 27 (unknown):
```unknown
CategoricalVarField.CATEGORICAL_MAPPING_KEY
```

Example 28 (unknown):
```unknown
CategoricalVarField.ORIGINAL_ATTR_KEY
```

Example 29 (unknown):
```unknown
CategoricalVarField.attr_key
```

Example 30 (unknown):
```unknown
CategoricalVarField.attr_name
```

Example 31 (unknown):
```unknown
CategoricalVarField.is_empty
```

Example 32 (unknown):
```unknown
CategoricalVarField.mod_key
```

Example 33 (unknown):
```unknown
CategoricalVarField.registry_key
```

Example 34 (unknown):
```unknown
CategoricalVarField.get_data_registry()
```

Example 35 (unknown):
```unknown
CategoricalVarField.get_field_data()
```

Example 36 (unknown):
```unknown
CategoricalVarField.get_summary_stats()
```

Example 37 (unknown):
```unknown
CategoricalVarField.register_field()
```

Example 38 (unknown):
```unknown
CategoricalVarField.transfer_field()
```

Example 39 (unknown):
```unknown
CategoricalVarField.validate_field()
```

Example 40 (unknown):
```unknown
CategoricalVarField.view_state_registry()
```

---

## scvi.data.read_10x_multiome — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.read_10x_multiome.html

**Contents:**
- scvi.data.read_10x_multiome
- Contents
- scvi.data.read_10x_multiome#

Read Multiome (scRNA + scATAC) data outputted by 10x Genomics software.

base_path (str | Path) – Path to directory with matrix, barcodes file, etc.

scvi.data.read_10x_atac

scvi.data.poisson_gene_selection

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
read_10x_multiome()
```

Example 2 (unknown):
```unknown
read_10x_multiome()
```

---

## scvi.data.cellxgene — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.cellxgene.html

**Contents:**
- scvi.data.cellxgene
- Contents
- scvi.data.cellxgene#

Loads a file from cellxgene portal.

url (str) – URL to cellxgene session

filename (str | None (default: None)) – manual override of the filename to write to.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

return_path (bool (default: False)) – Whether to return the path to the downloaded file.

adata initialized with cellxgene data

scvi.data.pbmc_seurat_v4_cite_seq

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
cellxgene()
```

Example 2 (unknown):
```unknown
cellxgene()
```

---

## scvi.data.spleen_lymph_cite_seq — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.spleen_lymph_cite_seq.html

**Contents:**
- scvi.data.spleen_lymph_cite_seq
- Contents
- scvi.data.spleen_lymph_cite_seq#

Immune cells from the murine spleen and lymph nodes [Gayoso et al., 2021].

This dataset was used throughout the totalVI manuscript, and named SLN-all.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

protein_join (str (default: 'inner')) – Whether to take an inner join or outer join of proteins

remove_outliers (bool (default: True)) – Whether to remove clusters annotated as doublet or low quality

AnnData with batch info (.obs['batch']), label info (.obs['cell_types']), protein expression (.obsm["protein_expression"]), and tissue (.obs['tissue']). Missing protein values are zero, when protein_join == "outer and are identified during AnnData setup.

AnnData with batch info (.obs['batch']), label info (.obs['cell_types']), protein expression (.obsm["protein_expression"]), and tissue (.obs['tissue']).

Missing protein values are zero, when protein_join == "outer and are identified during AnnData setup.

scvi.data.pbmc_seurat_v4_cite_seq

scvi.data.heart_cell_atlas_subsampled

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
spleen_lymph_cite_seq()
```

Example 2 (unknown):
```unknown
.obs['batch']
```

Example 3 (unknown):
```unknown
.obs['cell_types']
```

Example 4 (unknown):
```unknown
.obsm["protein_expression"]
```

Example 5 (unknown):
```unknown
.obs['tissue']
```

Example 6 (unknown):
```unknown
protein_join == "outer
```

Example 7 (python):
```python
>>> import scvi
>>> adata = scvi.data.spleen_lymph_cite_seq()
```

Example 8 (python):
```python
>>> import scvi
>>> adata = scvi.data.spleen_lymph_cite_seq()
```

Example 9 (unknown):
```unknown
spleen_lymph_cite_seq()
```

---

## scvi.data.read_csv — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.read_csv.html

**Contents:**
- scvi.data.read_csv
- Contents
- scvi.data.read_csv#

Same as read_text() but with default delimiter ‘,’.

filename (PathLike[str] | str | Iterator[str]) – Data file.

delimiter (str | None (default: ',')) – Delimiter that separates data within text file. If None, will split at arbitrary number of white spaces, which is different from enforcing splitting at single white space ‘ ‘.

first_column_names (bool | None (default: None)) – Assume the first column stores row names.

dtype (str (default: 'float32')) – Numpy data type.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
read_text()
```

---

## scvi.data.retina — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.retina.html

**Contents:**
- scvi.data.retina
- Contents
- scvi.data.retina#

Loads retina dataset.

The dataset of bipolar cells contains after their original pipeline for filtering 27,499 cells and13,166 genes coming from two batches. We use the cluster annotation from 15 cell-types from the author. We also extract their normalized data with Combat and use it for benchmarking.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

AnnData with batch info (.obs['batch']) and label info (.obs['labels'])

scvi.data.mouse_ob_dataset

scvi.data.prefrontalcortex_starmap

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
.obs['batch']
```

Example 2 (unknown):
```unknown
.obs['labels']
```

Example 3 (python):
```python
>>> adata = retina()
```

Example 4 (python):
```python
>>> adata = retina()
```

---

## scvi.data.fields.MuDataObsmField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.MuDataObsmField.html

**Contents:**
- scvi.data.fields.MuDataObsmField
- Contents
- scvi.data.fields.MuDataObsmField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

class"~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

get_summary_stats(state_registry)

Function that is called prior to registering fields.

register_field(mdata)

transfer_field(state_registry, mdata_target, ...)

validate_field(mdata)

view_state_registry(state_registry)

View the state registry.

class”~scvi.data.fields.AnnDataField instance that this class instance wraps.

The key of the data field within the relevant AnnData/MuData attribute.

The name of the AnnData/MuData attribute where the data is stored.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

Fetches the appropriate modality from the MuData object using self.mod_key.

Function that is called prior to registering fields.

Function that is be called at the beginning of register_field() and transfer_field(). Used when data manipulation is necessary across modalities.

View the state registry.

scvi.data.fields.MuDataCategoricalVarField

scvi.data.fields.MuDataVarmField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MuDataObsmField
```

Example 2 (python):
```python
MuDataObsmField.adata_field
```

Example 3 (unknown):
```unknown
MuDataObsmField.attr_key
```

Example 4 (unknown):
```unknown
MuDataObsmField.attr_name
```

Example 5 (unknown):
```unknown
MuDataObsmField.is_empty
```

Example 6 (unknown):
```unknown
MuDataObsmField.mod_key
```

Example 7 (unknown):
```unknown
MuDataObsmField.registry_key
```

Example 8 (unknown):
```unknown
MuDataObsmField.get_data_registry()
```

Example 9 (unknown):
```unknown
MuDataObsmField.get_field_data()
```

Example 10 (unknown):
```unknown
MuDataObsmField.get_modality()
```

Example 11 (unknown):
```unknown
MuDataObsmField.get_summary_stats()
```

Example 12 (unknown):
```unknown
MuDataObsmField.preregister()
```

Example 13 (unknown):
```unknown
MuDataObsmField.register_field()
```

Example 14 (unknown):
```unknown
MuDataObsmField.transfer_field()
```

Example 15 (unknown):
```unknown
MuDataObsmField.validate_field()
```

Example 16 (unknown):
```unknown
MuDataObsmField.view_state_registry()
```

Example 17 (python):
```python
adata_field
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_modality
```

Example 22 (unknown):
```unknown
self.mod_key
```

Example 23 (unknown):
```unknown
get_summary_stats
```

Example 24 (unknown):
```unknown
preregister
```

Example 25 (unknown):
```unknown
register_field
```

Example 26 (unknown):
```unknown
transfer_field
```

Example 27 (unknown):
```unknown
validate_field
```

Example 28 (unknown):
```unknown
view_state_registry
```

Example 29 (unknown):
```unknown
self.mod_key
```

Example 30 (unknown):
```unknown
register_field()
```

Example 31 (unknown):
```unknown
transfer_field()
```

Example 32 (unknown):
```unknown
MuDataObsmField
```

Example 33 (python):
```python
MuDataObsmField.adata_field
```

Example 34 (unknown):
```unknown
MuDataObsmField.attr_key
```

Example 35 (unknown):
```unknown
MuDataObsmField.attr_name
```

Example 36 (unknown):
```unknown
MuDataObsmField.is_empty
```

Example 37 (unknown):
```unknown
MuDataObsmField.mod_key
```

Example 38 (unknown):
```unknown
MuDataObsmField.registry_key
```

Example 39 (unknown):
```unknown
MuDataObsmField.get_data_registry()
```

Example 40 (unknown):
```unknown
MuDataObsmField.get_field_data()
```

Example 41 (unknown):
```unknown
MuDataObsmField.get_modality()
```

Example 42 (unknown):
```unknown
MuDataObsmField.get_summary_stats()
```

Example 43 (unknown):
```unknown
MuDataObsmField.preregister()
```

Example 44 (unknown):
```unknown
MuDataObsmField.register_field()
```

Example 45 (unknown):
```unknown
MuDataObsmField.transfer_field()
```

Example 46 (unknown):
```unknown
MuDataObsmField.validate_field()
```

Example 47 (unknown):
```unknown
MuDataObsmField.view_state_registry()
```

---

## scvi.data.fields.ProteinObsmField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.ProteinObsmField.html

**Contents:**
- scvi.data.fields.ProteinObsmField
- Contents
- scvi.data.fields.ProteinObsmField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

An AnnDataField for an protein data stored in an .obsm field of an AnnData object.

For usage with the TotalVI model. Computes an additional mask which indicates where batches are missing protein data.

registry_key – Key to register field under in data registry.

obsm_key – Key to access the field in the AnnData .obsm mapping.

use_batch_mask (bool (default: True)) – If True, computes a batch mask over the data for missing protein data. Requires batch_key to be not None.

batch_key – Key corresponding to the .obs field where batch indices are stored. Used for computing a batch mask over the data for missing protein data.

colnames_uns_key – Key to access column names corresponding to each column of the .obsm field in the AnnData .uns mapping. Only used when .obsm data is a np.ndarray, not a pd.DataFrame.

is_count_data – If True, checks if the data are counts during validation.

correct_data_format – If True, checks and corrects that the AnnData field is C_CONTIGUOUS and csr if it is dense numpy or sparse respectively.

The key of the data field within the relevant AnnData attribute.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(state_registry)

register_field(adata)

transfer_field(state_registry, adata_target, ...)

validate_field(adata)

view_state_registry(state_registry)

View the state registry.

The modality key of the data field within the MuData (if applicable).

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

View the state registry.

scvi.data.fields.VarmField

scvi.data.fields.StringUnsField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
ProteinObsmField
```

Example 2 (unknown):
```unknown
ProteinObsmField.COLUMN_NAMES_KEY
```

Example 3 (unknown):
```unknown
ProteinObsmField.PROTEIN_BATCH_MASK
```

Example 4 (unknown):
```unknown
ProteinObsmField.attr_key
```

Example 5 (unknown):
```unknown
ProteinObsmField.attr_name
```

Example 6 (unknown):
```unknown
ProteinObsmField.is_empty
```

Example 7 (unknown):
```unknown
ProteinObsmField.mod_key
```

Example 8 (unknown):
```unknown
ProteinObsmField.registry_key
```

Example 9 (unknown):
```unknown
ProteinObsmField.get_data_registry()
```

Example 10 (unknown):
```unknown
ProteinObsmField.get_field_data()
```

Example 11 (unknown):
```unknown
ProteinObsmField.get_summary_stats()
```

Example 12 (unknown):
```unknown
ProteinObsmField.register_field()
```

Example 13 (unknown):
```unknown
ProteinObsmField.transfer_field()
```

Example 14 (unknown):
```unknown
ProteinObsmField.validate_field()
```

Example 15 (unknown):
```unknown
ProteinObsmField.view_state_registry()
```

Example 16 (unknown):
```unknown
COLUMN_NAMES_KEY
```

Example 17 (unknown):
```unknown
PROTEIN_BATCH_MASK
```

Example 18 (unknown):
```unknown
registry_key
```

Example 19 (unknown):
```unknown
get_data_registry
```

Example 20 (unknown):
```unknown
get_field_data
```

Example 21 (unknown):
```unknown
get_summary_stats
```

Example 22 (unknown):
```unknown
register_field
```

Example 23 (unknown):
```unknown
transfer_field
```

Example 24 (unknown):
```unknown
validate_field
```

Example 25 (unknown):
```unknown
view_state_registry
```

Example 26 (unknown):
```unknown
ProteinObsmField
```

Example 27 (unknown):
```unknown
ProteinObsmField.COLUMN_NAMES_KEY
```

Example 28 (unknown):
```unknown
ProteinObsmField.PROTEIN_BATCH_MASK
```

Example 29 (unknown):
```unknown
ProteinObsmField.attr_key
```

Example 30 (unknown):
```unknown
ProteinObsmField.attr_name
```

Example 31 (unknown):
```unknown
ProteinObsmField.is_empty
```

Example 32 (unknown):
```unknown
ProteinObsmField.mod_key
```

Example 33 (unknown):
```unknown
ProteinObsmField.registry_key
```

Example 34 (unknown):
```unknown
ProteinObsmField.get_data_registry()
```

Example 35 (unknown):
```unknown
ProteinObsmField.get_field_data()
```

Example 36 (unknown):
```unknown
ProteinObsmField.get_summary_stats()
```

Example 37 (unknown):
```unknown
ProteinObsmField.register_field()
```

Example 38 (unknown):
```unknown
ProteinObsmField.transfer_field()
```

Example 39 (unknown):
```unknown
ProteinObsmField.validate_field()
```

Example 40 (unknown):
```unknown
ProteinObsmField.view_state_registry()
```

---

## scvi.data.fields.CategoricalJointObsField — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.fields.CategoricalJointObsField.html

**Contents:**
- scvi.data.fields.CategoricalJointObsField
- Contents
- scvi.data.fields.CategoricalJointObsField#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

An AnnDataField for a collection of categorical .obs fields in AnnData.

The key of the data field within the relevant AnnData attribute.

List of .obs or .var keys that make up this joint field.

The name of the AnnData attribute where the data is stored.

Returns True if the field is empty as a function of its kwargs.

The modality key of the data field within the MuData (if applicable).

The key that is referenced by models via a data loader.

Returns a nested dictionary which describes the mapping to the data field.

get_field_data(adata)

Returns the requested data as determined by the field.

get_summary_stats(_state_registry)

register_field(adata)

transfer_field(state_registry, adata_target)

validate_field(adata)

view_state_registry(state_registry)

View the state registry.

List of .obs or .var keys that make up this joint field.

The modality key of the data field within the MuData (if applicable).

Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Returns the requested data as determined by the field.

View the state registry.

scvi.data.fields.NumericalJointVarField

scvi.data.fields.CategoricalJointVarField

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
CategoricalJointObsField
```

Example 2 (unknown):
```unknown
CategoricalJointObsField.FIELD_KEYS_KEY
```

Example 3 (unknown):
```unknown
CategoricalJointObsField.MAPPINGS_KEY
```

Example 4 (unknown):
```unknown
CategoricalJointObsField.N_CATS_PER_KEY
```

Example 5 (unknown):
```unknown
CategoricalJointObsField.attr_key
```

Example 6 (unknown):
```unknown
CategoricalJointObsField.attr_keys
```

Example 7 (unknown):
```unknown
CategoricalJointObsField.attr_name
```

Example 8 (unknown):
```unknown
CategoricalJointObsField.is_empty
```

Example 9 (unknown):
```unknown
CategoricalJointObsField.mod_key
```

Example 10 (unknown):
```unknown
CategoricalJointObsField.registry_key
```

Example 11 (unknown):
```unknown
CategoricalJointObsField.required
```

Example 12 (unknown):
```unknown
CategoricalJointObsField.source_attr_name
```

Example 13 (unknown):
```unknown
CategoricalJointObsField.get_data_registry()
```

Example 14 (unknown):
```unknown
CategoricalJointObsField.get_field_data()
```

Example 15 (unknown):
```unknown
CategoricalJointObsField.get_summary_stats()
```

Example 16 (unknown):
```unknown
CategoricalJointObsField.register_field()
```

Example 17 (unknown):
```unknown
CategoricalJointObsField.transfer_field()
```

Example 18 (unknown):
```unknown
CategoricalJointObsField.validate_field()
```

Example 19 (unknown):
```unknown
CategoricalJointObsField.view_state_registry()
```

Example 20 (unknown):
```unknown
FIELD_KEYS_KEY
```

Example 21 (unknown):
```unknown
MAPPINGS_KEY
```

Example 22 (unknown):
```unknown
N_CATS_PER_KEY
```

Example 23 (unknown):
```unknown
registry_key
```

Example 24 (unknown):
```unknown
source_attr_name
```

Example 25 (unknown):
```unknown
get_data_registry
```

Example 26 (unknown):
```unknown
get_field_data
```

Example 27 (unknown):
```unknown
get_summary_stats
```

Example 28 (unknown):
```unknown
register_field
```

Example 29 (unknown):
```unknown
transfer_field
```

Example 30 (unknown):
```unknown
validate_field
```

Example 31 (unknown):
```unknown
view_state_registry
```

Example 32 (unknown):
```unknown
CategoricalJointObsField
```

Example 33 (unknown):
```unknown
CategoricalJointObsField.FIELD_KEYS_KEY
```

Example 34 (unknown):
```unknown
CategoricalJointObsField.MAPPINGS_KEY
```

Example 35 (unknown):
```unknown
CategoricalJointObsField.N_CATS_PER_KEY
```

Example 36 (unknown):
```unknown
CategoricalJointObsField.attr_key
```

Example 37 (unknown):
```unknown
CategoricalJointObsField.attr_keys
```

Example 38 (unknown):
```unknown
CategoricalJointObsField.attr_name
```

Example 39 (unknown):
```unknown
CategoricalJointObsField.is_empty
```

Example 40 (unknown):
```unknown
CategoricalJointObsField.mod_key
```

Example 41 (unknown):
```unknown
CategoricalJointObsField.registry_key
```

Example 42 (unknown):
```unknown
CategoricalJointObsField.required
```

Example 43 (unknown):
```unknown
CategoricalJointObsField.source_attr_name
```

Example 44 (unknown):
```unknown
CategoricalJointObsField.get_data_registry()
```

Example 45 (unknown):
```unknown
CategoricalJointObsField.get_field_data()
```

Example 46 (unknown):
```unknown
CategoricalJointObsField.get_summary_stats()
```

Example 47 (unknown):
```unknown
CategoricalJointObsField.register_field()
```

Example 48 (unknown):
```unknown
CategoricalJointObsField.transfer_field()
```

Example 49 (unknown):
```unknown
CategoricalJointObsField.validate_field()
```

Example 50 (unknown):
```unknown
CategoricalJointObsField.view_state_registry()
```

---

## scvi.dataloaders.MappedCollectionDataModule — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.dataloaders.MappedCollectionDataModule.html

**Contents:**
- scvi.dataloaders.MappedCollectionDataModule
- Contents
- scvi.dataloaders.MappedCollectionDataModule#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

CHECKPOINT_HYPER_PARAMS_KEY

CHECKPOINT_HYPER_PARAMS_NAME

CHECKPOINT_HYPER_PARAMS_TYPE

extra_categorical_covs

extra_continuous_covs

The collection of hyperparameters saved with save_hyperparameters().

The collection of hyperparameters saved with save_hyperparameters().

String assigned to unlabeled cells.

from_datasets([train_dataset, val_dataset, ...])

Create an instance from torch.utils.data.Dataset.

inference_dataloader([shuffle, batch_size, ...])

Dataloader for inference with on_before_batch_transfer applied.

load_from_checkpoint(checkpoint_path[, ...])

Primary way of loading a datamodule from a checkpoint.

load_state_dict(state_dict)

Called when loading a checkpoint, implement to reload datamodule state given datamodule state_dict.

on_after_batch_transfer(batch, dataloader_idx)

Override to alter or apply batch augmentations to your batch after it is transferred to the device.

on_before_batch_transfer(batch, dataloader_idx)

Override to alter or apply batch augmentations to your batch before it is transferred to the device.

on_exception(exception)

Called when the trainer execution is interrupted by an exception.

An iterable or collection of iterables specifying prediction samples.

Use this to download and prepare data.

save_hyperparameters(*args[, ignore, frame, ...])

Save arguments to hparams attribute.

Called at the beginning of fit (train + validate), validate, test, or predict.

Called when saving a checkpoint, implement to generate and save datamodule state.

Called at the end of fit (train + validate), validate, test, or predict.

An iterable or collection of iterables specifying test samples.

An iterable or collection of iterables specifying training samples.

transfer_batch_to_device(batch, device, ...)

Override this hook if your DataLoader returns tensors wrapped in a custom data structure.

An iterable or collection of iterables specifying validation samples.

The collection of hyperparameters saved with save_hyperparameters(). It is mutable by the user. For the frozen set of initial hyperparameters, use hparams_initial.

Mutable hyperparameters dictionary

The collection of hyperparameters saved with save_hyperparameters(). These contents are read-only. Manual updates to the saved hyperparameters can instead be performed through hparams.

immutable initial hyperparameters

String assigned to unlabeled cells.

Create an instance from torch.utils.data.Dataset.

train_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for train_dataloader()

val_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for val_dataloader()

test_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for test_dataloader()

predict_dataset (Union[Dataset, Iterable[Dataset], None] (default: None)) – Optional dataset or iterable of datasets to be used for predict_dataloader()

batch_size (int (default: 1)) – Batch size to use for each dataloader. Default is 1. This parameter gets forwarded to the __init__ if the datamodule has such a name defined in its signature.

num_workers (int (default: 0)) – Number of subprocesses to use for data loading. 0 means that the data will be loaded in the main process. Number of CPUs available. This parameter gets forwarded to the __init__ if the datamodule has such a name defined in its signature.

**datamodule_kwargs (Any) – Additional parameters that get passed down to the datamodule’s __init__.

Dataloader for inference with on_before_batch_transfer applied.

Primary way of loading a datamodule from a checkpoint. When Lightning saves a checkpoint it stores the arguments passed to __init__ in the checkpoint under "datamodule_hyper_parameters".

Any arguments specified through **kwargs will override args stored in "datamodule_hyper_parameters".

checkpoint_path (Union[str, Path, IO]) – Path to checkpoint. This can also be a URL, or file-like object

map_location (Union[device, str, int, Callable[[UntypedStorage, str], Optional[UntypedStorage]], dict[Union[device, str, int], Union[device, str, int]], None] (default: None)) – If your checkpoint saved a GPU model and you now load on CPUs or a different number of GPUs, use this to map to the new setup. The behaviour is the same as in torch.load().

hparams_file (Union[str, Path, None] (default: None)) – Optional path to a .yaml or .csv file with hierarchical structure as in this example: dataloader: batch_size: 32 You most likely won’t need this since Lightning will always save the hyperparameters to the checkpoint. However, if your checkpoint weights don’t have the hyperparameters saved, use this method to pass in a .yaml file with the hparams you’d like to use. These will be converted into a dict and passed into your LightningDataModule for use. If your datamodule’s hparams argument is Namespace and .yaml file has hierarchical structure, you need to refactor your datamodule to treat hparams as dict.

Optional path to a .yaml or .csv file with hierarchical structure as in this example:

You most likely won’t need this since Lightning will always save the hyperparameters to the checkpoint. However, if your checkpoint weights don’t have the hyperparameters saved, use this method to pass in a .yaml file with the hparams you’d like to use. These will be converted into a dict and passed into your LightningDataModule for use.

If your datamodule’s hparams argument is Namespace and .yaml file has hierarchical structure, you need to refactor your datamodule to treat hparams as dict.

**kwargs (Any) – Any extra keyword args needed to init the datamodule. Can also be used to override saved hyperparameter values.

LightningDataModule instance with loaded weights and hyperparameters (if available).

load_from_checkpoint is a class method. You must use your LightningDataModule class to call it instead of the LightningDataModule instance, or a TypeError will be raised.

Called when loading a checkpoint, implement to reload datamodule state given datamodule state_dict.

state_dict (dict[str, Any]) – the datamodule state returned by state_dict.

Override to alter or apply batch augmentations to your batch after it is transferred to the device.

To check the current state of execution of this hook you can use self.trainer.training/testing/validating/predicting so that you can add different logic as per your requirement.

batch (Any) – A batch of data that needs to be altered or augmented.

dataloader_idx (int) – The index of the dataloader to which the batch belongs.

on_before_batch_transfer()

transfer_batch_to_device()

Override to alter or apply batch augmentations to your batch before it is transferred to the device.

To check the current state of execution of this hook you can use self.trainer.training/testing/validating/predicting so that you can add different logic as per your requirement.

batch – A batch of data that needs to be altered or augmented.

dataloader_idx – The index of the dataloader to which the batch belongs.

on_after_batch_transfer()

transfer_batch_to_device()

Called when the trainer execution is interrupted by an exception.

An iterable or collection of iterables specifying prediction samples.

For more information about multiple dataloaders, see this section.

It’s recommended that all data downloads and preparation happen in prepare_data().

Lightning tries to add the correct sampler for distributed and arbitrary hardware There is no need to set it yourself.

A torch.utils.data.DataLoader or a sequence of them specifying prediction samples.

Use this to download and prepare data. Downloading and saving data with multiple processes (distributed settings) will result in corrupted data. Lightning ensures this method is called only within a single process, so you can safely add your downloading logic within.

DO NOT set state to the model (use setup instead) since this is NOT called on every device

In a distributed environment, prepare_data can be called in two ways (using prepare_data_per_node)

Once per node. This is the default and is only called on LOCAL_RANK=0.

Once in total. Only called on GLOBAL_RANK=0.

This is called before requesting the dataloaders:

Save arguments to hparams attribute.

args (Any) – single object of dict, NameSpace or OmegaConf or string names or arguments from class __init__

ignore (Union[Sequence[str], str, None] (default: None)) – an argument name or a list of argument names from class __init__ to be ignored

frame (Optional[FrameType] (default: None)) – a frame object. Default is None

logger (bool (default: True)) – Whether to send the hyperparameters to the logger. Default: True

Called at the beginning of fit (train + validate), validate, test, or predict. This is a good hook when you need to build models dynamically or adjust something about them. This hook is called on every process when using DDP.

stage (str) – either 'fit', 'validate', 'test', or 'predict'

Called when saving a checkpoint, implement to generate and save datamodule state.

A dictionary containing datamodule state.

Called at the end of fit (train + validate), validate, test, or predict.

stage (str) – either 'fit', 'validate', 'test', or 'predict'

An iterable or collection of iterables specifying test samples.

For more information about multiple dataloaders, see this section.

For data processing use the following pattern:

download in prepare_data()

process and split in setup()

However, the above are only necessary for distributed processing.

do not assign state in prepare_data

Lightning tries to add the correct sampler for distributed and arbitrary hardware. There is no need to set it yourself.

If you don’t need a test dataset and a test_step(), you don’t need to implement this method.

An iterable or collection of iterables specifying training samples.

For more information about multiple dataloaders, see this section.

The dataloader you return will not be reloaded unless you set :paramref:`~lightning.pytorch.trainer.trainer.Trainer.reload_dataloaders_every_n_epochs` to a positive integer.

For data processing use the following pattern:

download in prepare_data()

process and split in setup()

However, the above are only necessary for distributed processing.

do not assign state in prepare_data

Lightning tries to add the correct sampler for distributed and arbitrary hardware. There is no need to set it yourself.

Override this hook if your DataLoader returns tensors wrapped in a custom data structure.

The data types listed below (and any arbitrary nesting of them) are supported out of the box:

torch.Tensor or anything that implements .to(…)

For anything else, you need to define how the data is moved to the target device (CPU, GPU, TPU, …).

This hook should only transfer the data and not modify it, nor should it move the data to any other device than the one passed in as argument (unless you know what you are doing). To check the current state of execution of this hook you can use self.trainer.training/testing/validating/predicting so that you can add different logic as per your requirement.

batch (Any) – A batch of data that needs to be transferred to a new device.

device (device) – The target device as defined in PyTorch.

dataloader_idx (int) – The index of the dataloader to which the batch belongs.

A reference to the data on the new device.

move_data_to_device()

apply_to_collection()

An iterable or collection of iterables specifying validation samples.

For more information about multiple dataloaders, see this section.

The dataloader you return will not be reloaded unless you set :paramref:`~lightning.pytorch.trainer.trainer.Trainer.reload_dataloaders_every_n_epochs` to a positive integer.

It’s recommended that all data downloads and preparation happen in prepare_data().

Lightning tries to add the correct sampler for distributed and arbitrary hardware There is no need to set it yourself.

If you don’t need a validation dataset and a validation_step(), you don’t need to implement this method.

scvi.dataloaders.BatchDistributedSampler

scvi.dataloaders.TileDBDataModule

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MappedCollectionDataModule
```

Example 2 (unknown):
```unknown
MappedCollectionDataModule.CHECKPOINT_HYPER_PARAMS_KEY
```

Example 3 (unknown):
```unknown
MappedCollectionDataModule.CHECKPOINT_HYPER_PARAMS_NAME
```

Example 4 (unknown):
```unknown
MappedCollectionDataModule.CHECKPOINT_HYPER_PARAMS_TYPE
```

Example 5 (unknown):
```unknown
MappedCollectionDataModule.batch_labels
```

Example 6 (unknown):
```unknown
MappedCollectionDataModule.extra_categorical_covs
```

Example 7 (unknown):
```unknown
MappedCollectionDataModule.extra_continuous_covs
```

Example 8 (unknown):
```unknown
MappedCollectionDataModule.hparams
```

Example 9 (unknown):
```unknown
MappedCollectionDataModule.hparams_initial
```

Example 10 (unknown):
```unknown
MappedCollectionDataModule.label_keys
```

Example 11 (unknown):
```unknown
MappedCollectionDataModule.labels
```

Example 12 (unknown):
```unknown
MappedCollectionDataModule.n_batch
```

Example 13 (unknown):
```unknown
MappedCollectionDataModule.n_labels
```

Example 14 (unknown):
```unknown
MappedCollectionDataModule.n_obs
```

Example 15 (unknown):
```unknown
MappedCollectionDataModule.n_samples
```

Example 16 (unknown):
```unknown
MappedCollectionDataModule.n_vars
```

Example 17 (unknown):
```unknown
MappedCollectionDataModule.name
```

Example 18 (unknown):
```unknown
MappedCollectionDataModule.registry
```

Example 19 (unknown):
```unknown
MappedCollectionDataModule.sample_keys
```

Example 20 (unknown):
```unknown
MappedCollectionDataModule.samples
```

Example 21 (unknown):
```unknown
MappedCollectionDataModule.unlabeled_category
```

Example 22 (unknown):
```unknown
MappedCollectionDataModule.var_names
```

Example 23 (unknown):
```unknown
MappedCollectionDataModule.close()
```

Example 24 (unknown):
```unknown
MappedCollectionDataModule.from_datasets()
```

Example 25 (unknown):
```unknown
MappedCollectionDataModule.inference_dataloader()
```

Example 26 (unknown):
```unknown
MappedCollectionDataModule.load_from_checkpoint()
```

Example 27 (unknown):
```unknown
MappedCollectionDataModule.load_state_dict()
```

Example 28 (unknown):
```unknown
MappedCollectionDataModule.on_after_batch_transfer()
```

Example 29 (unknown):
```unknown
MappedCollectionDataModule.on_before_batch_transfer()
```

Example 30 (unknown):
```unknown
MappedCollectionDataModule.on_exception()
```

Example 31 (unknown):
```unknown
MappedCollectionDataModule.predict_dataloader()
```

Example 32 (unknown):
```unknown
MappedCollectionDataModule.prepare_data()
```

Example 33 (unknown):
```unknown
MappedCollectionDataModule.save_hyperparameters()
```

Example 34 (unknown):
```unknown
MappedCollectionDataModule.setup()
```

Example 35 (unknown):
```unknown
MappedCollectionDataModule.state_dict()
```

Example 36 (unknown):
```unknown
MappedCollectionDataModule.teardown()
```

Example 37 (unknown):
```unknown
MappedCollectionDataModule.test_dataloader()
```

Example 38 (unknown):
```unknown
MappedCollectionDataModule.train_dataloader()
```

Example 39 (unknown):
```unknown
MappedCollectionDataModule.transfer_batch_to_device()
```

Example 40 (unknown):
```unknown
MappedCollectionDataModule.val_dataloader()
```

Example 41 (unknown):
```unknown
CHECKPOINT_HYPER_PARAMS_KEY
```

Example 42 (unknown):
```unknown
CHECKPOINT_HYPER_PARAMS_NAME
```

Example 43 (unknown):
```unknown
CHECKPOINT_HYPER_PARAMS_TYPE
```

Example 44 (unknown):
```unknown
batch_labels
```

Example 45 (unknown):
```unknown
extra_categorical_covs
```

Example 46 (unknown):
```unknown
extra_continuous_covs
```

Example 47 (unknown):
```unknown
save_hyperparameters()
```

Example 48 (unknown):
```unknown
hparams_initial
```

Example 49 (unknown):
```unknown
save_hyperparameters()
```

Example 50 (unknown):
```unknown
sample_keys
```

Example 51 (unknown):
```unknown
unlabeled_category
```

Example 52 (unknown):
```unknown
from_datasets
```

Example 53 (unknown):
```unknown
inference_dataloader
```

Example 54 (unknown):
```unknown
load_from_checkpoint
```

Example 55 (unknown):
```unknown
load_state_dict
```

Example 56 (unknown):
```unknown
on_after_batch_transfer
```

Example 57 (unknown):
```unknown
on_before_batch_transfer
```

Example 58 (unknown):
```unknown
on_exception
```

Example 59 (unknown):
```unknown
predict_dataloader
```

Example 60 (unknown):
```unknown
prepare_data
```

Example 61 (unknown):
```unknown
save_hyperparameters
```

Example 62 (unknown):
```unknown
test_dataloader
```

Example 63 (unknown):
```unknown
train_dataloader
```

Example 64 (unknown):
```unknown
transfer_batch_to_device
```

Example 65 (unknown):
```unknown
val_dataloader
```

Example 66 (unknown):
```unknown
save_hyperparameters()
```

Example 67 (unknown):
```unknown
hparams_initial
```

Example 68 (unknown):
```unknown
save_hyperparameters()
```

Example 69 (unknown):
```unknown
LightningDataModule
```

Example 70 (unknown):
```unknown
"datamodule_hyper_parameters"
```

Example 71 (unknown):
```unknown
"datamodule_hyper_parameters"
```

Example 72 (unknown):
```unknown
UntypedStorage
```

Example 73 (unknown):
```unknown
UntypedStorage
```

Example 74 (unknown):
```unknown
torch.load()
```

Example 75 (unknown):
```unknown
dataloader:
    batch_size: 32
```

Example 76 (unknown):
```unknown
dataloader:
    batch_size: 32
```

Example 77 (unknown):
```unknown
LightningDataModule
```

Example 78 (unknown):
```unknown
LightningDataModule
```

Example 79 (unknown):
```unknown
load_from_checkpoint
```

Example 80 (unknown):
```unknown
LightningDataModule
```

Example 81 (unknown):
```unknown
LightningDataModule
```

Example 82 (python):
```python
# load weights without mapping ...
datamodule = MyLightningDataModule.load_from_checkpoint('path/to/checkpoint.ckpt')

# or load weights and hyperparameters from separate files.
datamodule = MyLightningDataModule.load_from_checkpoint(
    'path/to/checkpoint.ckpt',
    hparams_file='/path/to/hparams_file.yaml'
)

# override some of the params with new values
datamodule = MyLightningDataModule.load_from_checkpoint(
    PATH,
    batch_size=32,
    num_workers=10,
)
```

Example 83 (python):
```python
# load weights without mapping ...
datamodule = MyLightningDataModule.load_from_checkpoint('path/to/checkpoint.ckpt')

# or load weights and hyperparameters from separate files.
datamodule = MyLightningDataModule.load_from_checkpoint(
    'path/to/checkpoint.ckpt',
    hparams_file='/path/to/hparams_file.yaml'
)

# override some of the params with new values
datamodule = MyLightningDataModule.load_from_checkpoint(
    PATH,
    batch_size=32,
    num_workers=10,
)
```

Example 84 (unknown):
```unknown
self.trainer.training/testing/validating/predicting
```

Example 85 (python):
```python
def on_after_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = gpu_transforms(batch['x'])
    return batch
```

Example 86 (python):
```python
def on_after_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = gpu_transforms(batch['x'])
    return batch
```

Example 87 (unknown):
```unknown
on_before_batch_transfer()
```

Example 88 (unknown):
```unknown
transfer_batch_to_device()
```

Example 89 (unknown):
```unknown
self.trainer.training/testing/validating/predicting
```

Example 90 (python):
```python
def on_before_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = transforms(batch['x'])
    return batch
```

Example 91 (python):
```python
def on_before_batch_transfer(self, batch, dataloader_idx):
    batch['x'] = transforms(batch['x'])
    return batch
```

Example 92 (unknown):
```unknown
on_after_batch_transfer()
```

Example 93 (unknown):
```unknown
transfer_batch_to_device()
```

Example 94 (unknown):
```unknown
prepare_data()
```

Example 95 (unknown):
```unknown
prepare_data()
```

Example 96 (unknown):
```unknown
torch.utils.data.DataLoader
```

Example 97 (python):
```python
def prepare_data(self):
    # good
    download_data()
    tokenize()
    etc()

    # bad
    self.split = data_split
    self.some_state = some_other_state()
```

Example 98 (python):
```python
def prepare_data(self):
    # good
    download_data()
    tokenize()
    etc()

    # bad
    self.split = data_split
    self.some_state = some_other_state()
```

Example 99 (unknown):
```unknown
prepare_data
```

Example 100 (python):
```python
# DEFAULT
# called once per node on LOCAL_RANK=0 of that node
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = True


# call on GLOBAL_RANK=0 (great for shared file systems)
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = False
```

Example 101 (python):
```python
# DEFAULT
# called once per node on LOCAL_RANK=0 of that node
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = True


# call on GLOBAL_RANK=0 (great for shared file systems)
class LitDataModule(LightningDataModule):
    def __init__(self):
        super().__init__()
        self.prepare_data_per_node = False
```

Example 102 (unknown):
```unknown
model.prepare_data()
initialize_distributed()
model.setup(stage)
model.train_dataloader()
model.val_dataloader()
model.test_dataloader()
model.predict_dataloader()
```

Example 103 (unknown):
```unknown
model.prepare_data()
initialize_distributed()
model.setup(stage)
model.train_dataloader()
model.val_dataloader()
model.test_dataloader()
model.predict_dataloader()
```

Example 104 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # manually assign arguments
...         self.save_hyperparameters('arg1', 'arg3')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 105 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # manually assign arguments
...         self.save_hyperparameters('arg1', 'arg3')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 106 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class AutomaticArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # equivalent automatic
...         self.save_hyperparameters()
...     def forward(self, *args, **kwargs):
...         ...
>>> model = AutomaticArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg2": abc
"arg3": 3.14
```

Example 107 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class AutomaticArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # equivalent automatic
...         self.save_hyperparameters()
...     def forward(self, *args, **kwargs):
...         ...
>>> model = AutomaticArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg2": abc
"arg3": 3.14
```

Example 108 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class SingleArgModel(HyperparametersMixin):
...     def __init__(self, params):
...         super().__init__()
...         # manually assign single argument
...         self.save_hyperparameters(params)
...     def forward(self, *args, **kwargs):
...         ...
>>> model = SingleArgModel(Namespace(p1=1, p2='abc', p3=3.14))
>>> model.hparams
"p1": 1
"p2": abc
"p3": 3.14
```

Example 109 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class SingleArgModel(HyperparametersMixin):
...     def __init__(self, params):
...         super().__init__()
...         # manually assign single argument
...         self.save_hyperparameters(params)
...     def forward(self, *args, **kwargs):
...         ...
>>> model = SingleArgModel(Namespace(p1=1, p2='abc', p3=3.14))
>>> model.hparams
"p1": 1
"p2": abc
"p3": 3.14
```

Example 110 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # pass argument(s) to ignore as a string or in a list
...         self.save_hyperparameters(ignore='arg2')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 111 (python):
```python
>>> from lightning.pytorch.core.mixins import HyperparametersMixin
>>> class ManuallyArgsModel(HyperparametersMixin):
...     def __init__(self, arg1, arg2, arg3):
...         super().__init__()
...         # pass argument(s) to ignore as a string or in a list
...         self.save_hyperparameters(ignore='arg2')
...     def forward(self, *args, **kwargs):
...         ...
>>> model = ManuallyArgsModel(1, 'abc', 3.14)
>>> model.hparams
"arg1": 1
"arg3": 3.14
```

Example 112 (python):
```python
class LitModel(...):
    def __init__(self):
        self.l1 = None

    def prepare_data(self):
        download_data()
        tokenize()

        # don't do this
        self.something = else

    def setup(self, stage):
        data = load_data(...)
        self.l1 = nn.Linear(28, data.num_classes)
```

Example 113 (python):
```python
class LitModel(...):
    def __init__(self):
        self.l1 = None

    def prepare_data(self):
        download_data()
        tokenize()

        # don't do this
        self.something = else

    def setup(self, stage):
        data = load_data(...)
        self.l1 = nn.Linear(28, data.num_classes)
```

Example 114 (unknown):
```unknown
prepare_data()
```

Example 115 (unknown):
```unknown
prepare_data()
```

Example 116 (unknown):
```unknown
test_step()
```

Example 117 (unknown):
```unknown
prepare_data()
```

Example 118 (unknown):
```unknown
prepare_data()
```

Example 119 (unknown):
```unknown
torch.Tensor
```

Example 120 (unknown):
```unknown
self.trainer.training/testing/validating/predicting
```

Example 121 (python):
```python
def transfer_batch_to_device(self, batch, device, dataloader_idx):
    if isinstance(batch, CustomBatch):
        # move all tensors in your custom data structure to the device
        batch.samples = batch.samples.to(device)
        batch.targets = batch.targets.to(device)
    elif dataloader_idx == 0:
        # skip device transfer for the first dataloader or anything you wish
        pass
    else:
        batch = super().transfer_batch_to_device(batch, device, dataloader_idx)
    return batch
```

Example 122 (python):
```python
def transfer_batch_to_device(self, batch, device, dataloader_idx):
    if isinstance(batch, CustomBatch):
        # move all tensors in your custom data structure to the device
        batch.samples = batch.samples.to(device)
        batch.targets = batch.targets.to(device)
    elif dataloader_idx == 0:
        # skip device transfer for the first dataloader or anything you wish
        pass
    else:
        batch = super().transfer_batch_to_device(batch, device, dataloader_idx)
    return batch
```

Example 123 (unknown):
```unknown
move_data_to_device()
```

Example 124 (unknown):
```unknown
apply_to_collection()
```

Example 125 (unknown):
```unknown
prepare_data()
```

Example 126 (unknown):
```unknown
prepare_data()
```

Example 127 (unknown):
```unknown
validation_step()
```

Example 128 (unknown):
```unknown
MappedCollectionDataModule
```

Example 129 (unknown):
```unknown
MappedCollectionDataModule.CHECKPOINT_HYPER_PARAMS_KEY
```

Example 130 (unknown):
```unknown
MappedCollectionDataModule.CHECKPOINT_HYPER_PARAMS_NAME
```

Example 131 (unknown):
```unknown
MappedCollectionDataModule.CHECKPOINT_HYPER_PARAMS_TYPE
```

Example 132 (unknown):
```unknown
MappedCollectionDataModule.batch_labels
```

Example 133 (unknown):
```unknown
MappedCollectionDataModule.extra_categorical_covs
```

Example 134 (unknown):
```unknown
MappedCollectionDataModule.extra_continuous_covs
```

Example 135 (unknown):
```unknown
MappedCollectionDataModule.hparams
```

Example 136 (unknown):
```unknown
MappedCollectionDataModule.hparams_initial
```

Example 137 (unknown):
```unknown
MappedCollectionDataModule.label_keys
```

Example 138 (unknown):
```unknown
MappedCollectionDataModule.labels
```

Example 139 (unknown):
```unknown
MappedCollectionDataModule.n_batch
```

Example 140 (unknown):
```unknown
MappedCollectionDataModule.n_labels
```

Example 141 (unknown):
```unknown
MappedCollectionDataModule.n_obs
```

Example 142 (unknown):
```unknown
MappedCollectionDataModule.n_samples
```

Example 143 (unknown):
```unknown
MappedCollectionDataModule.n_vars
```

Example 144 (unknown):
```unknown
MappedCollectionDataModule.name
```

Example 145 (unknown):
```unknown
MappedCollectionDataModule.registry
```

Example 146 (unknown):
```unknown
MappedCollectionDataModule.sample_keys
```

Example 147 (unknown):
```unknown
MappedCollectionDataModule.samples
```

Example 148 (unknown):
```unknown
MappedCollectionDataModule.unlabeled_category
```

Example 149 (unknown):
```unknown
MappedCollectionDataModule.var_names
```

Example 150 (unknown):
```unknown
MappedCollectionDataModule.close()
```

Example 151 (unknown):
```unknown
MappedCollectionDataModule.from_datasets()
```

Example 152 (unknown):
```unknown
MappedCollectionDataModule.inference_dataloader()
```

Example 153 (unknown):
```unknown
MappedCollectionDataModule.load_from_checkpoint()
```

Example 154 (unknown):
```unknown
MappedCollectionDataModule.load_state_dict()
```

Example 155 (unknown):
```unknown
MappedCollectionDataModule.on_after_batch_transfer()
```

Example 156 (unknown):
```unknown
MappedCollectionDataModule.on_before_batch_transfer()
```

Example 157 (unknown):
```unknown
MappedCollectionDataModule.on_exception()
```

Example 158 (unknown):
```unknown
MappedCollectionDataModule.predict_dataloader()
```

Example 159 (unknown):
```unknown
MappedCollectionDataModule.prepare_data()
```

Example 160 (unknown):
```unknown
MappedCollectionDataModule.save_hyperparameters()
```

Example 161 (unknown):
```unknown
MappedCollectionDataModule.setup()
```

Example 162 (unknown):
```unknown
MappedCollectionDataModule.state_dict()
```

Example 163 (unknown):
```unknown
MappedCollectionDataModule.teardown()
```

Example 164 (unknown):
```unknown
MappedCollectionDataModule.test_dataloader()
```

Example 165 (unknown):
```unknown
MappedCollectionDataModule.train_dataloader()
```

Example 166 (unknown):
```unknown
MappedCollectionDataModule.transfer_batch_to_device()
```

Example 167 (unknown):
```unknown
MappedCollectionDataModule.val_dataloader()
```

---

## scvi.data.cortex — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.cortex.html

**Contents:**
- scvi.data.cortex
- Contents
- scvi.data.cortex#

Loads cortex dataset.

The Mouse Cortex Cells dataset contains 3005 mouse cortex cells and gold-standard labels for seven distinct cell types. Each cell type corresponds to a cluster to recover.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

AnnData with batch info (.obs['batch']) and label info (.obs['labels'])

scvi.data.pbmc_dataset

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
.obs['batch']
```

Example 2 (unknown):
```unknown
.obs['labels']
```

Example 3 (python):
```python
>>> import scvi
>>> adata = scvi.data.cortex()
```

Example 4 (python):
```python
>>> import scvi
>>> adata = scvi.data.cortex()
```

---

## scvi.data.frontalcortex_dropseq — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.data.frontalcortex_dropseq.html

**Contents:**
- scvi.data.frontalcortex_dropseq
- Contents
- scvi.data.frontalcortex_dropseq#

Load the cells from the mouse frontal cortex (Saunders et al., 2018).

Load the 71639 annotated cells located in the frontal cortex of adult mouses among the 690,000 cells studied by (Saunders et al., 2018) using the Drop-seq method. We have a 71639*7611 gene expression matrix Among the 7611 genes, we offer the user to provide a list of genes to subsample from. If not provided, all genes are kept.

save_path (str (default: 'data/')) – Location to use when saving/loading the data.

AnnData with batch info (.obs['batch']) and label info (.obs['labels'])

scvi.data.prefrontalcortex_starmap

Developer documentation

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
frontalcortex_dropseq()
```

Example 2 (unknown):
```unknown
.obs['batch']
```

Example 3 (unknown):
```unknown
.obs['labels']
```

Example 4 (python):
```python
>>> import scvi
>>> adata = scvi.data.frontalcortex_dropseq()
```

Example 5 (python):
```python
>>> import scvi
>>> adata = scvi.data.frontalcortex_dropseq()
```

Example 6 (unknown):
```unknown
frontalcortex_dropseq()
```

---
