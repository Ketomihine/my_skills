# Scvitools - Api Reference

**Pages:** 8

---

## Developer

**URL:** https://docs.scvi-tools.org/en/stable/api/developer.html

**Contents:**
- Developer
- Contents
- Developer#
- Data Registration#
- Data Loaders#
- Distributions#
- Model (Base)#
- Module#
- External module#
- Module (Base)#

Import scvi-tools as:

AnnDataFields delineate how scvi-tools refers to fields in AnnData objects. The AnnDataManager provides an interface for operating over a collection of AnnDataFields and an AnnData object.

Provides an interface to validate and process an AnnData object for use in scvi-tools.

data.AnnDataManagerValidationCheck

Validation checks for AnnOrMudata scvi-tools compat.

data.fields.BaseAnnDataField

Abstract class for a single AnnData/MuData field.

data.fields.LayerField

An AnnDataField for layer or X attributes in the AnnData data structure.

data.fields.CategoricalObsField

An AnnDataField for categorical .obs attributes in the AnnData data structure.

data.fields.CategoricalVarField

An AnnDataField for categorical .var attributes in the AnnData data structure.

data.fields.NumericalJointObsField

An AnnDataField for a collection of numerical .obs fields in the AnnData data structure.

data.fields.NumericalJointVarField

An AnnDataField for a collection of numerical .var fields in the AnnData data structure.

data.fields.CategoricalJointObsField

An AnnDataField for a collection of categorical .obs fields in AnnData.

data.fields.CategoricalJointVarField

An AnnDataField for a collection of categorical .var fields in AnnData.

data.fields.ObsmField

An AnnDataField for an .obsm field in the AnnData data structure.

data.fields.VarmField

An AnnDataField for a .varm field in the AnnData data structure.

data.fields.ProteinObsmField

An AnnDataField for an protein data stored in an .obsm field of an AnnData object.

data.fields.StringUnsField

An AnnDataField for string .uns attributes in the AnnData data structure.

data.fields.LabelsWithUnlabeledObsField

An AnnDataField for labels which include explicitly unlabeled cells.

data.fields.BaseMuDataWrapperClass

A wrapper class that adds MuData support for an AnnDataField.

data.fields.MuDataWrapper

Wraps an AnnDataField with BaseMuDataWrapperClass.

data.fields.MuDataLayerField

data.fields.MuDataProteinLayerField

data.fields.MuDataNumericalObsField

data.fields.MuDataNumericalVarField

data.fields.MuDataCategoricalObsField

data.fields.MuDataCategoricalVarField

data.fields.MuDataObsmField

data.fields.MuDataVarmField

data.fields.MuDataNumericalJointObsField

data.fields.MuDataNumericalJointVarField

data.fields.MuDataCategoricalJointObsField

data.fields.MuDataCategoricalJointVarField

Extension of Dataset for AnnData objects.

DataLoaders for loading tensors from AnnData objects. DataSplitters for splitting data into train/test/val.

dataloaders.AnnDataLoader

DataLoader for loading tensors from AnnData objects.

dataloaders.AnnTorchDataset

Extension of Dataset for AnnData objects.

dataloaders.CollectionAdapter

Allow an AnnCollection to pretend to be an AnnData in SCVI-Tools

dataloaders.ConcatDataLoader

DataLoader that supports a list of list of indices to load.

dataloaders.DataSplitter

Creates data loaders train_set, validation_set, test_set.

dataloaders.SemiSupervisedDataLoader

DataLoader that supports semisupervised training.

dataloaders.SemiSupervisedDataSplitter

Creates data loaders train_set, validation_set, test_set.

dataloaders.BatchDistributedSampler

EXPERIMENTAL Sampler that restricts to loading from a subset of the dataset.

dataloaders.MappedCollectionDataModule

dataloaders.TileDBDataModule

PyTorch Lightning DataModule for training scVI models from SOMA data

Parameterizable probability distributions.

distributions.Poisson

Poisson distribution.

distributions.NegativeBinomial

Negative binomial distribution.

distributions.NegativeBinomialMixture

Negative binomial mixture distribution.

distributions.ZeroInflatedNegativeBinomial

Zero-inflated negative binomial distribution.

distributions.JaxNegativeBinomialMeanDisp

Negative binomial parameterized by mean and inverse dispersion.

distributions.BetaBinomial

Beta binomial distribution.

These classes should be used to construct user-facing model classes.

model.base.BaseModelClass

Abstract class for scvi-tools models.

model.base.BaseMinifiedModeModelClass

Abstract base class for scvi-tools models that can handle minified data.

Universal variational auto-encoder (VAE) methods.

model.base.RNASeqMixin

General purpose methods for RNA-seq analysis.

model.base.ArchesMixin

Universal scArches implementation.

model.base.UnsupervisedTrainingMixin

General purpose unsupervised train method.

model.base.SemisupervisedTrainingMixin

General purpose semisupervised train, predict and interoperability methods.

model.base.PyroSviTrainMixin

Mixin class for training Pyro models.

model.base.PyroSampleMixin

Mixin class for generating samples from posterior distribution.

model.base.PyroJitGuideWarmup

A callback to warmup a Pyro guide.

model.base.PyroModelGuideWarmup

A callback to warmup a Pyro guide and model.

model.base.DifferentialComputation

Unified class for differential computation.

model.base.EmbeddingMixin

EXPERIMENTAL Mixin class for initializing and using embeddings in a model.

Existing module classes with respective generative and inference procedures.

Implementation of the AutoZI model [Clivio et al., 2019].

Basic fully-connected NN classifier.

Linear-decoded Variational auto-encoder model.

Model for multi-resolution deconvolution of spatial transriptomics.

Variational auto-encoder model for ATAC-seq data.

Variational auto-encoder model for joint paired + unpaired RNA-seq and ATAC-seq data.

Single-cell annotation using variational inference.

Total variational inference for CITE-seq data.

Variational auto-encoder [Lopez et al., 2018].

Conditional Variational auto-encoder model.

module.AmortizedLDAPyroModule

An amortized implementation of Latent Dirichlet Allocation [Blei et al., 2003].

Variational autoencoder model.

Module classes in the external API with respective generative and inference procedures.

Joint variational auto-encoder for imputing missing genes in spatial data.

external.cytovi.CytoVAE

Variational auto-encoder model for Cytometry.

external.cellassign.CellAssignModule

Model for CellAssign.

external.contrastivevi.ContrastiveDataSplitter

Creates ContrastiveDataLoader for training, validation, and test set.

external.stereoscope.RNADeconv

Model of scRNA-seq for deconvolution of spatial transriptomics.

external.stereoscope.SpatialDeconv

Model of single-cell RNA-sequencing data for deconvolution of spatial transriptomics.

external.tangram.TangramMapper

Tangram Mapper Model.

external.scbasset.ScBassetModule

PyTorch implementation of ScBasset [Yuan and Kelley, 2022].

external.contrastivevi.ContrastiveVAE

Variational inference for contrastive analysis of RNA-seq data.

external.velovi.VELOVAE

Variational auto-encoder model.

external.mrvi_jax.JaxMRVAE

Multi-resolution Variational Inference (MrVI) module.

external.mrvi_torch.TorchMRVAE

Multi-resolution Variational Inference (MrVI) module.

external.methylvi.METHYLVAE

PyTorch module for methylVI.

external.methylvi.METHYLANVAE

Methylation annotation using variational inference.

external.decipher.DecipherPyroModule

Pyro Module for the Decipher model.

external.resolvi.RESOLVAE

Implementation of resolVI.

external.scviva.nicheVAE

Variational auto-encoder with niche decoders [Levy et al., 2025].

external.scviva.NicheLossOutput

Modify loss output to record niche losses.

external.sysvi.SysVAE

CVAE with optional VampPrior and latent cycle consistency loss.

These classes should be used to construct module classes that define generative models and inference schemes.

module.base.BaseModuleClass

Abstract class for scvi-tools modules.

module.base.BaseMinifiedModeModuleClass

Abstract base class for scvi-tools modules that can handle minified data.

module.base.SupervisedModuleClass

General purpose supervised classify and loss calculations methods.

module.base.PyroBaseModuleClass

Base module class for Pyro models.

module.base.JaxBaseModuleClass

Abstract class for Jax-based scvi-tools modules.

module.base.EmbeddingModuleMixin

EXPERIMENTAL Mixin class for initializing and using embeddings in a module.

module.base.LossOutput

Loss signature for models.

module.base.auto_move_data

Decorator for Module methods to move data to correct device.

Basic neural network building blocks.

A helper class to build fully-connected layers for a neural network.

Encode data of n_input dimensions into a latent space of n_output dimensions.

Decodes data from latent space to data space.

Decodes data from latent space of n_input dimensions into n_output dimensions.

Linear decoder for scVI.

EXPERIMENTAL Embedding layer with utility methods for extending.

Decodes data from latent space of n_input dimensions n_output dimensions.

Encodes data of n_input dimensions into a latent space of n_output dimensions.

TrainingPlans define train/test/val optimization steps for modules.

train.AdversarialTrainingPlan

Train vaes with adversarial loss option to encourage latent space mixing.

train.ClassifierTrainingPlan

Lightning module task to train a simple MLP classifier.

train.SemiSupervisedTrainingPlan

Lightning module task for SemiSupervised Training.

train.SemiSupervisedAdversarialTrainingPlan

Lightning module task for SemiSupervised Training with Adversarial Loss.

train.LowLevelPyroTrainingPlan

Lightning module task to train Pyro scvi-tools modules.

train.PyroTrainingPlan

Lightning module task to train Pyro scvi-tools modules.

train.JaxTrainingPlan

Lightning module task to train Jax scvi-tools modules.

Lightweight wrapper of Pytorch Lightning Trainer.

Lightning module task to train scvi-tools modules.

TrainRunner calls Trainer.fit() and handles pre and post training procedures.

A callback to initialize the Scib-Metrics autotune module.

Saves model checkpoints based on a monitored metric.

train.LoudEarlyStopping

Loud early stopping callback.

Utility functions used by scvi-tools.

Progress bar with 'rich' and 'tqdm' styles.

utils.setup_anndata_dsp

Class that is intended to process docstrings.

A dictionary that allows for attribute-style access.

external.decipher.utils.Trajectory

A class that defines a trajectory through a latent space.

scvi._settings.ScviConfig

scvi.data.AnnDataManager

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
import scvi
```

Example 2 (unknown):
```unknown
data.AnnDataManager
```

Example 3 (unknown):
```unknown
data.AnnDataManagerValidationCheck
```

Example 4 (unknown):
```unknown
data.fields.BaseAnnDataField
```

---

## API

**URL:** https://docs.scvi-tools.org/en/stable/api/index.html

**Contents:**
- API
- API#

Import scvi-tools as:

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
import scvi
```

---

## scvi.module.base.PyroBaseModuleClass

**URL:** https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html

**Contents:**
- scvi.module.base.PyroBaseModuleClass
- Contents
- scvi.module.base.PyroBaseModuleClass#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Base module class for Pyro models.

In Pyro, model and guide should have the same signature. Out of convenience, the forward function of this class passes through to the forward of the model.

There are two ways this class can be equipped with a model and a guide. First, model and guide can be class attributes that are PyroModule instances. The implemented model and guide class method can then return the (private) attributes. Second, model and guide methods can be written directly (see Pyro scANVI example) https://pyro.ai/examples/scanvi.html.

The model and guide may also be equipped with n_obs attributes, which can be set to None (e.g., self.n_obs = None). This attribute may be helpful in designating the size of observation-specific Pyro plates. The value will be updated automatically by PyroTrainingPlan, provided that it is given the number of training examples upon initialization.

on_load_kwargs (dict | None (default: None)) – Dictionary containing keyword args to use in self.on_load.

Model annotation for minibatch training with pyro plate.

create_predictive([model, ...])

Creates a Predictive object.

forward(*args, **kwargs)

Passthrough to Pyro model.

on_load(model, **kwargs)

Callback function run in :method:`~scvi.model.base.BaseModelClass.load`.

Model annotation for minibatch training with pyro plate.

A dictionary with: 1. “name” - the name of observation/minibatch plate; 2. “in” - indexes of model args to provide to encoder network when using amortised

and merge posterior samples for minibatch variables)

layer of encoder network when using amortised inference)

Creates a Predictive object.

model (Callable | None (default: None)) – Python callable containing Pyro primitives. Defaults to self.model.

posterior_samples (dict | None (default: None)) – Dictionary of samples from the posterior

guide (Callable | None (default: None)) – Optional guide to get posterior samples of sites not present in posterior_samples. Defaults to self.guide

num_samples (int | None (default: None)) – Number of samples to draw from the predictive distribution. This argument has no effect if posterior_samples is non-empty, in which case, the leading dimension size of samples in posterior_samples is used.

return_sites (tuple[str] (default: ())) – Sites to return; by default only sample sites not present in posterior_samples are returned.

parallel (bool (default: False)) – predict in parallel by wrapping the existing model in an outermost plate messenger. Note that this requires that the model has all batch dims correctly annotated via plate.

Passthrough to Pyro model.

Callback function run in :method:`~scvi.model.base.BaseModelClass.load`.

For some Pyro modules with AutoGuides, run one training step prior to loading state dict.

scvi.module.base.SupervisedModuleClass

scvi.module.base.JaxBaseModuleClass

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
PyroBaseModuleClass
```

Example 2 (unknown):
```unknown
PyroBaseModuleClass.guide
```

Example 3 (unknown):
```unknown
PyroBaseModuleClass.list_obs_plate_vars
```

Example 4 (unknown):
```unknown
PyroBaseModuleClass.model
```

---

## scvi.model.SCVI

**URL:** https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html

**Contents:**
- scvi.model.SCVI
- Contents
- scvi.model.SCVI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

single-cell Variational Inference [Lopez et al., 2018].

adata (AnnData | None (default: None)) – AnnData object that has been registered via setup_anndata(). If None, then the underlying module will not be initialized until training, and a LightningDataModule must be passed in during training.

n_hidden (int (default: 128)) – Number of nodes per hidden layer.

n_latent (int (default: 10)) – Dimensionality of the latent space.

n_layers (int (default: 1)) – Number of hidden layers used for encoder and decoder NNs.

dropout_rate (float (default: 0.1)) – Dropout rate for neural networks.

dispersion (Literal['gene', 'gene-batch', 'gene-label', 'gene-cell'] (default: 'gene')) – One of the following: 'gene' - dispersion parameter of NB is constant per gene across cells 'gene-batch' - dispersion can differ between different batches 'gene-label' - dispersion can differ between different labels 'gene-cell' - dispersion can differ for every gene in every cell

One of the following:

'gene' - dispersion parameter of NB is constant per gene across cells

'gene-batch' - dispersion can differ between different batches

'gene-label' - dispersion can differ between different labels

'gene-cell' - dispersion can differ for every gene in every cell

gene_likelihood (Literal['zinb', 'nb', 'poisson', 'normal'] (default: 'zinb')) – One of: 'nb' - Negative binomial distribution 'zinb' - Zero-inflated negative binomial distribution 'poisson' - Poisson distribution 'normal' - EXPERIMENTAL Normal distribution

'nb' - Negative binomial distribution

'zinb' - Zero-inflated negative binomial distribution

'poisson' - Poisson distribution

'normal' - EXPERIMENTAL Normal distribution

use_observed_lib_size (bool (default: True)) – If True, use the observed library size for RNA as the scaling factor in the mean of the conditional distribution.

latent_distribution (Literal['normal', 'ln'] (default: 'normal')) – One of: 'normal' - Normal distribution 'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

'normal' - Normal distribution

'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

**kwargs – Additional keyword arguments for VAE.

See further usage examples in the following tutorials:

Introduction to scvi-tools

Atlas-level integration of lung data

Reference mapping with SCVI-Tools

Integrating datasets with scVI in R

Data attached to model instance.

Manager instance associated with self.adata.

The current device that the module's params are on.

get_normalized_function_name

What the get normalized functions name is

Returns computed metrics during training.

Whether the model has been trained.

The type of minified data associated with this model, if applicable.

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

differential_expression([adata, groupby, ...])

A unified method for differential expression analysis.

get_anndata_manager(adata[, required])

Retrieves the AnnDataManager for a given AnnData object.

get_batch_representation([adata, indices, ...])

Get the batch representation for a given set of indices.

get_elbo([adata, indices, batch_size, ...])

Compute the evidence lower bound (ELBO) on the data.

get_feature_correlation_matrix([adata, ...])

Generate gene-gene correlation matrix using scvi uncertainty and expression.

get_from_registry(adata, registry_key)

Returns the object in AnnData associated with the key in the data registry.

get_importance_weights(adata, indices, qz, ...)

Computes importance weights for the given samples.

get_latent_library_size([adata, indices, ...])

Returns the latent library size for each cell.

get_latent_representation([adata, indices, ...])

Compute the latent representation of the data.

get_likelihood_parameters([adata, indices, ...])

Estimates for the parameters of the likelihood \(p(x \mid z)\).

get_marginal_ll([adata, indices, ...])

Compute the marginal log-likehood of the data.

get_normalized_expression([adata, indices, ...])

Returns the normalized (decoded) gene expression.

get_reconstruction_error([adata, indices, ...])

Compute the reconstruction error on the data.

get_setup_arg(setup_arg)

Returns the string provided to setup of a specific setup_arg.

get_state_registry(registry_key)

Returns the state registry for the AnnDataField registered with this instance.

get_var_names([legacy_mudata_format])

Variable names of input data.

load(dir_path[, adata, accelerator, device, ...])

Instantiate a model from the saved output.

load_query_data([adata, reference_model, ...])

Online update of a reference model with scArches algorithm [Lotfollahi et al., 2021].

load_registry(dir_path[, prefix])

Return the full registry saved with the model.

minify_adata([minified_data_type, ...])

Minify the model's adata.

posterior_predictive_sample([adata, ...])

Generate predictive samples from the posterior predictive distribution.

prepare_query_anndata(adata, reference_model)

Prepare data for query integration.

prepare_query_mudata(mdata, reference_model)

Prepare multimodal dataset for query integration.

register_manager(adata_manager)

Registers an AnnDataManager instance with this model class.

save(dir_path[, prefix, overwrite, ...])

Save the state of the model.

setup_anndata(adata[, layer, batch_key, ...])

Sets up the AnnData object for this model.

Move model to device.

train([max_epochs, accelerator, devices, ...])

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

The type of minified data associated with this model, if applicable.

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

A unified method for differential expression analysis.

Implements 'vanilla' DE [Lopez et al., 2018] and 'change' mode DE [Boyeau et al., 2019].

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

groupby (str | None (default: None)) – The key of the observations grouping to consider.

group1 (list[str] | None (default: None)) – Subset of groups, e.g. [‘g1’, ‘g2’, ‘g3’], to which comparison shall be restricted, or all groups in groupby (default).

group2 (str | None (default: None)) – If None, compare each group in group1 to the union of the rest of the groups in groupby. If a group identifier, compare with respect to this group.

idx1 (list[int] | list[bool] | str | None (default: None)) – idx1 and idx2 can be used as an alternative to the AnnData keys. Custom identifier for group1 that can be of three sorts: (1) a boolean mask, (2) indices, or (3) a string. If it is a string, then it will query indices that verifies conditions on adata.obs, as described in pandas.DataFrame.query() If idx1 is not None, this option overrides group1 and group2.

idx2 (list[int] | list[bool] | str | None (default: None)) – Custom identifier for group2 that has the same properties as idx1. By default, includes all cells not specified in idx1.

mode (Literal['vanilla', 'change'] (default: 'vanilla')) – Method for differential expression. See user guide for full explanation.

delta (float (default: 0.25)) – specific case of region inducing differential expression. In this case, we suppose that \(R \setminus [-\delta, \delta]\) does not induce differential expression (change model default case).

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

all_stats (bool (default: True)) – Concatenate count statistics (e.g., mean expression group 1) to DE results.

batch_correction (bool (default: False)) – Whether to correct for batch effects in DE inference.

batchid1 (list[str] | None (default: None)) – Subset of categories from batch_key registered in setup_anndata, e.g. [‘batch1’, ‘batch2’, ‘batch3’], for group1. Only used if batch_correction is True, and by default all categories are used.

batchid2 (list[str] | None (default: None)) – Same as batchid1 for group2. batchid2 must either have null intersection with batchid1, or be exactly equal to batchid1. When the two sets are exactly equal, cells are compared by decoding on the same batch. When sets have null intersection, cells from group1 and group2 are decoded on each group in group1 and group2, respectively.

fdr_target (float (default: 0.05)) – Tag features as DE based on posterior expected false discovery rate.

silent (bool (default: False)) – If True, disables the progress bar. Default: False.

weights (Optional[Literal['uniform', 'importance']] (default: 'uniform')) – Weights to use for sampling. If None, defaults to “uniform”.

filter_outlier_cells (bool (default: False)) – Whether to filter outlier cells with filter_outlier_cells().

importance_weighting_kwargs (dict | None (default: None)) – Keyword arguments passed into get_importance_weights().

**kwargs – Keyword args for scvi.model.base.DifferentialComputation.get_bayes_factors()

Differential expression DataFrame.

Retrieves the AnnDataManager for a given AnnData object.

Requires self.id has been set. Checks for an AnnDataManager specific to this model instance.

adata (AnnData | MuData) – AnnData object to find manager instance for.

required (bool (default: False)) – If True, errors on missing manager. Otherwise, returns None when manager is missing.

AnnDataManager | None

Get the batch representation for a given set of indices.

Compute the evidence lower bound (ELBO) on the data.

The ELBO is the reconstruction error plus the Kullback-Leibler (KL) divergences between the variational distributions and the priors. It is different from the marginal log-likelihood; specifically, it is a lower bound on the marginal log-likelihood plus a term that is constant with respect to the variational distribution. It still gives good insights on the modeling of the data and is fast to compute.

adata (AnnData | None (default: None)) – AnnData object with var_names in the same order as the ones used to train the model. If None and dataloader is also None, it defaults to the object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of observations in adata to use. If None, defaults to all observations. Ignored if dataloader is not None.

batch_size (int | None (default: None)) – Minibatch size for the forward pass. If None, defaults to scvi.settings.batch_size. Ignored if dataloader is not None.

dataloader (Iterator[dict[str, Tensor | None]] | None (default: None)) – An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of Tensor with keys as expected by the model. If None, a dataloader is created from adata.

return_mean (bool (default: True)) – Whether to return the mean of the ELBO or the ELBO for each observation.

data_loader_kwargs (dict | None (default: None)) – Keyword args for data loader, in dict form.

**kwargs – Additional keyword arguments to pass into the forward method of the module.

Evidence lower bound (ELBO) of the data.

This is not the negative ELBO, so higher is better.

Generate gene-gene correlation matrix using scvi uncertainty and expression.

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (list[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

n_samples (int (default: 10)) – Number of posterior samples to use for estimation.

batch_size (int (default: 64)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

rna_size_factor (int (default: 1000)) – size factor for RNA prior to sampling gamma distribution.

transform_batch (list[int | float | str] | None (default: None)) – Batches to condition on. If transform_batch is: None, then real observed batch is used. int, then batch transform_batch is used. list of int, then values are averaged over provided batches.

Batches to condition on. If transform_batch is:

None, then real observed batch is used.

int, then batch transform_batch is used.

list of int, then values are averaged over provided batches.

correlation_type (Literal['spearman', 'pearson'] (default: 'spearman')) – One of “pearson”, “spearman”.

Gene-gene correlation matrix

Returns the object in AnnData associated with the key in the data registry.

AnnData object should be registered with the model prior to calling this function via the self._validate_anndata method.

registry_key (str) – key of object to get from data registry.

adata (AnnData | MuData) – AnnData to pull data from.

The requested data as a NumPy array.

Computes importance weights for the given samples.

This method computes importance weights for every latent code in zs as a way to encourage latent codes providing high likelihoods across many cells in the considered subpopulation.

adata (AnnData | None) – Data to use for computing importance weights.

indices (list[int] | None) – Indices of cells in adata to use.

distributions – Dictionary of distributions associated with indices.

qz (Distribution) – Variational posterior distributions of the cells, aligned with indices.

px (Distribution) – Count distributions of the cells, aligned with indices.

zs (Tensor) – Samples associated with indices.

max_cells (int (default: 1024)) – Maximum number of cells used to estimated the importance weights

truncation (bool (default: False)) – Whether importance weights should be truncated. If True, the importance weights are truncated as described in [Ionides, 2008]. In particular, the provided value is used to threshold importance weights as a way to reduce the variance of the estimator.

n_mc_samples (int (default: 500)) – Number of Monte Carlo samples to use for estimating the importance weights, by default 500

n_mc_samples_per_pass (int (default: 250)) – Number of Monte Carlo samples to use for each pass, by default 250

**data_loader_kwargs – Keyword args for data loader.

importance_weights Numpy array containing importance weights aligned with the provided indices.

This method assumes a normal prior on the latent space.

Returns the latent library size for each cell.

This is denoted as \(\ell_n\) in the scVI paper.

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (list[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

give_mean (bool (default: True)) – Return the mean or a sample from the posterior distribution.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

dataloader (Iterator[dict[str, Tensor | None]] | None (default: None)) – An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of Tensor with keys as expected by the model. If None, a dataloader is created from adata.

**data_loader_kwargs – Keyword args for data loader.

Compute the latent representation of the data.

This is typically denoted as \(z_n\).

adata (AnnData | None (default: None)) – AnnData object with var_names in the same order as the ones used to train the model. If None and dataloader is also None, it defaults to the object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of observations in adata to use. If None, defaults to all observations. Ignored if dataloader is not None

give_mean (bool (default: True)) – If True, returns the mean of the latent distribution. If False, returns an estimate of the mean using mc_samples Monte Carlo samples.

mc_samples (int (default: 5000)) – Number of Monte Carlo samples to use for the estimator for distributions with no closed-form mean (e.g., the logistic normal distribution). Not used if give_mean is True or if return_dist is True.

batch_size (int | None (default: None)) – Minibatch size for the forward pass. If None, defaults to scvi.settings.batch_size. Ignored if dataloader is not None

return_dist (bool (default: False)) – If True, returns the mean and variance of the latent distribution. Otherwise, returns the mean of the latent distribution.

dataloader (Iterator[dict[str, Tensor | None]] (default: None)) – An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of Tensor with keys as expected by the model. If None, a dataloader is created from adata.

**data_loader_kwargs – Keyword args for data loader.

ndarray[tuple[Any, ...], dtype[TypeVar(_ScalarT, bound= generic)]] | tuple[ndarray[tuple[Any, ...], dtype[TypeVar(_ScalarT, bound= generic)]], ndarray[tuple[Any, ...], dtype[TypeVar(_ScalarT, bound= generic)]]]

An array of shape (n_obs, n_latent) if return_dist is False. Otherwise, returns a tuple of arrays (n_obs, n_latent) with the mean and variance of the latent distribution.

Estimates for the parameters of the likelihood \(p(x \mid z)\).

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (list[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

n_samples (int | None (default: 1)) – Number of posterior samples to use for estimation.

give_mean (bool | None (default: False)) – Return expected value of parameters or a samples

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

dataloader (Iterator[dict[str, Tensor | None]] | None (default: None)) – An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of Tensor with keys as expected by the model. If None, a dataloader is created from adata.

**data_loader_kwargs – Keyword args for data loader.

Compute the marginal log-likehood of the data.

The computation here is a biased estimator of the marginal log-likelihood of the data.

adata (AnnData | None (default: None)) – AnnData object with var_names in the same order as the ones used to train the model. If None and dataloader is also None, it defaults to the object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of observations in adata to use. If None, defaults to all observations. Ignored if dataloader is not None.

n_mc_samples (int (default: 1000)) – Number of Monte Carlo samples to use for the estimator. Passed into the module’s marginal_ll method.

batch_size (int | None (default: None)) – Minibatch size for the forward pass. If None, defaults to scvi.settings.batch_size. Ignored if dataloader is not None.

return_mean (bool (default: True)) – Whether to return the mean of the marginal log-likelihood or the marginal-log likelihood for each observation.

dataloader (Iterator[dict[str, Tensor | None]] (default: None)) – An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of Tensor with keys as expected by the model. If None, a dataloader is created from adata.

data_loader_kwargs (dict | None (default: None)) – Keyword args for data loader, in dict form.

**kwargs – Additional keyword arguments to pass into the module’s marginal_ll method.

If True, returns the mean marginal log-likelihood. Otherwise returns a tensor of shape (n_obs,) with the marginal log-likelihood for each observation.

This is not the negative log-likelihood, so higher is better.

Returns the normalized (decoded) gene expression.

This is denoted as \(\rho_n\) in the scVI paper.

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (list[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

transform_batch (list[int | float | str] | None (default: None)) – Batch to condition on. If transform_batch is: - None, then real observed batch is used. - int, then batch transform_batch is used. - Otherwise based on string

gene_list (list[str] | None (default: None)) – Return frequencies of expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

library_size (Union[float, Literal['latent']] (default: 1)) – Scale the expression frequencies to a common library size. This allows gene expression levels to be interpreted on a common scale of relevant magnitude. If set to “latent”, use the latent library size.

n_samples (int (default: 1)) – Number of posterior samples to use for estimation.

n_samples_overall (int (default: None)) – Number of posterior samples to use for estimation. Overrides n_samples.

weights (Optional[Literal['uniform', 'importance']] (default: None)) – Weights to use for sampling. If None, defaults to “uniform”.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

return_mean (bool (default: True)) – Whether to return the mean of the samples.

return_numpy (bool | None (default: None)) – Return a ndarray instead of a DataFrame. DataFrame includes gene names as columns. If either n_samples=1 or return_mean=True, defaults to False. Otherwise, it defaults to True.

dataloader (Iterator[dict[str, Tensor | None]] | None (default: None)) – An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of Tensor with keys as expected by the model. If None, a dataloader is created from adata.

data_loader_kwargs (dict | None (default: None)) – Keyword args for data loader, in dict form.

importance_weighting_kwargs – Keyword arguments passed into get_importance_weights().

If n_samples is provided and return_mean is False, this method returns a 3d tensor of shape (n_samples, n_cells, n_genes). If n_samples is provided and return_mean is True, it returns a 2d tensor of shape (n_cells, n_genes). In this case, return type is DataFrame unless return_numpy is True. Otherwise, the method expects n_samples_overall to be provided and returns a 2d tensor of shape (n_samples_overall, n_genes).

Compute the reconstruction error on the data.

The reconstruction error is the negative log likelihood of the data given the latent variables. It is different from the marginal log-likelihood, but still gives good insights on the modeling of the data and is fast to compute. This is typically written as \(p(x \mid z)\), the likelihood term given one posterior sample.

adata (AnnData | None (default: None)) – AnnData object with var_names in the same order as the ones used to train the model. If None and dataloader is also None, it defaults to the object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of observations in adata to use. If None, defaults to all observations. Ignored if dataloader is not None

batch_size (int | None (default: None)) – Minibatch size for the forward pass. If None, defaults to scvi.settings.batch_size. Ignored if dataloader is not None

dataloader (Iterator[dict[str, Tensor | None]] | None (default: None)) – An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of Tensor with keys as expected by the model. If None, a dataloader is created from adata.

return_mean (bool (default: True)) – Whether to return the mean reconstruction loss or the reconstruction loss for each observation.

data_loader_kwargs (dict | None (default: None)) – Keyword args for data loader, in dict form.

**kwargs – Additional keyword arguments to pass into the forward method of the module.

Reconstruction error for the data.

This is not the negative reconstruction error, so higher is better.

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

Online update of a reference model with scArches algorithm [Lotfollahi et al., 2021].

adata (AnnData | MuData (default: None)) – AnnData organized in the same way as data used to train model. It is not necessary to run setup_anndata, as AnnData is validated against the registry.

reference_model (str | BaseModelClass (default: None)) – Either an already instantiated model of the same class, or a path to saved outputs for reference model.

inplace_subset_query_vars (bool (default: False)) – Whether to subset and rearrange query vars inplace based on vars used to train reference model.

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

device (int | str (default: 'auto')) – The device to use. Can be set to a non-negative index (int or str) or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then device will be set to the first available device.

unfrozen (bool (default: False)) – Override all other freeze options for a fully unfrozen model

freeze_dropout (bool (default: False)) – Whether to freeze dropout during training

freeze_expression (bool (default: True)) – Freeze neurons corersponding to expression in first layer

freeze_decoder_first_layer (bool (default: True)) – Freeze neurons corersponding to first layer in decoder

freeze_batchnorm_encoder (bool (default: True)) – Whether to freeze batchnorm weight and bias during training for encoder

freeze_batchnorm_decoder (bool (default: False)) – Whether to freeze batchnorm weight and bias during training for decoder

freeze_classifier (bool (default: True)) – Whether to freeze classifier completely. Only applies to SCANVI.

transfer_batch (bool (default: True)) – Allow for surgery on the batch covariate. Only applies to SYSVI.

datamodule (LightningDataModule | None (default: None)) – EXPERIMENTAL A LightningDataModule instance to use for training in place of the default DataSplitter. Can only be passed in if the model was not initialized with AnnData.

Return the full registry saved with the model.

dir_path (str) – Path to saved outputs.

prefix (str | None (default: None)) – Prefix of saved file names.

The full registry saved with the model

Minify the model’s adata.

Minifies the AnnData object associated with the model according to the method specified by minified_data_type and registers the new fields with the model’s AnnDataManager. This also sets the minified_data_type attribute of the underlying BaseModuleClass instance.

minified_data_type (Literal['latent_posterior_parameters'] (default: 'latent_posterior_parameters')) – Method for minifying the data. One of the following: "latent_posterior_parameters": Store the latent posterior mean and variance inobsm using the keys use_latent_qzm_key and use_latent_qzv_key. "latent_posterior_parameters_with_counts": Store the latent posterior mean andvariance in obsm using the keys use_latent_qzm_key and use_latent_qzv_key, and the raw count data in X.

Method for minifying the data. One of the following:

obsm using the keys use_latent_qzm_key and use_latent_qzv_key.

variance in obsm using the keys use_latent_qzm_key and use_latent_qzv_key, and the raw count data in X.

use_latent_qzm_key (str (default: 'X_latent_qzm')) – Key to use for storing the latent posterior mean in obsm when minified_data_type is "latent_posterior".

use_latent_qzv_key (str (default: 'X_latent_qzv')) – Key to use for storing the latent posterior variance in obsm when minified_data_type is "latent_posterior".

The modification is not done inplace – instead the model is assigned a new (minified) version of the AnnData.

Generate predictive samples from the posterior predictive distribution.

The posterior predictive distribution is denoted as \(p(\hat{x} \mid x)\), where \(x\) is the input data and \(\hat{x}\) is the sampled data.

We sample from this distribution by first sampling n_samples times from the posterior distribution \(q(z \mid x)\) for a given observation, and then sampling from the likelihood \(p(\hat{x} \mid z)\) for each of these.

adata (AnnData | None (default: None)) – AnnData object with an equivalent structure to the model’s dataset. If None, defaults to the AnnData object used to initialize the model.

indices (list[int] | None (default: None)) – Indices of the observations in adata to use. If None, defaults to all the observations.

transform_batch (list[int | float | str] | None (default: None)) – Batch to condition on. If transform_batch is: - None, then real observed batch is used. - int, then batch transform_batch is used. - Otherwise based on string

n_samples (int (default: 1)) – Number of Monte Carlo samples to draw from the posterior predictive distribution for each observation.

gene_list (list[str] | None (default: None)) – Names of the genes to which to subset. If None, defaults to all genes.

batch_size (int | None (default: None)) – Minibatch size to use for data loading and model inference. Defaults to scvi.settings.batch_size. Passed into BaseModelClass._make_data_loader.

dataloader (Iterator[dict[str, Tensor | None]] | None (default: None)) – An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of Tensor with keys as expected by the model. If None, a dataloader is created from adata.

**data_loader_kwargs – Keyword args for data loader.

Sparse multidimensional array of shape (n_obs, n_vars) if n_samples == 1, else (n_obs, n_vars, n_samples).

Prepare data for query integration.

This function will return a new AnnData object with padded zeros for missing features, as well as correctly sorted features.

adata (AnnData) – AnnData organized in the same way as data used to train model. It is not necessary to run setup_anndata, as AnnData is validated against the registry.

reference_model (str | BaseModelClass) – Either an already instantiated model of the same class, or a path to saved outputs for reference model.

return_reference_var_names (bool (default: False)) – Only load and return reference var names if True.

inplace (bool (default: True)) – Whether to subset and rearrange query vars inplace or return new AnnData.

AnnData | Index | None

Query adata ready to use in load_query_data unless return_reference_var_names in which case a pd.Index of reference var names is returned.

Prepare multimodal dataset for query integration.

This function will return a new MuData object such that the AnnData objects for individual modalities are given padded zeros for missing features, as well as correctly sorted features.

mdata (MuData) – MuData organized in the same way as data used to train model. It is not necessary to run setup_mudata, as MuData is validated against the registry.

reference_model (str | BaseModelClass) – Either an already instantiated model of the same class, or a path to saved outputs for reference model.

return_reference_var_names (bool (default: False)) – Only load and return reference var names if True.

inplace (bool (default: True)) – Whether to subset and rearrange query vars inplace or return new MuData.

MuData | dict[str, Index] | None

Query mudata ready to use in load_query_data unless return_reference_var_names in which case a dictionary of pd.Index of reference var names is returned.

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

adata (AnnData) – AnnData object. Rows represent cells, columns represent features.

layer (str | None (default: None)) – if not None, uses this as the key in adata.layers for raw count data.

batch_key (str | None (default: None)) – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

labels_key (str | None (default: None)) – key in adata.obs for label information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_labels’]. If None, assigns the same label to all the data.

size_factor_key (str | None (default: None)) – key in adata.obs for size factor information. Instead of using library size as a size factor, the provided size factor column will be used as offset in the mean of the likelihood. Assumed to be on linear scale.

categorical_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to categorical data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

continuous_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to continuous data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

Move model to device.

device (str | int) – Device to move model to. Options: ‘cpu’ for CPU, integer GPU index (eg. 0), or ‘cuda:X’ where X is the GPU index (eg. ‘cuda:0’). See torch.device for more info.

max_epochs (int | None (default: None)) – The maximum number of epochs to train the model. The actual number of epochs may be less if early stopping is enabled. If None, defaults to a heuristic based on get_max_epochs_heuristic(). Must be passed in if datamodule is passed in, and it does not have an n_obs attribute.

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices (int | list[int] | str (default: 'auto')) – The devices to use. Can be set to a non-negative index (int or str), a sequence of device indices (list or comma-separated str), the value -1 to indicate all available devices, or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then devices will be set to the first available device.

train_size (float | None (default: None)) – Float, or None. Size of training set in the range [0.0, 1.0]. default is None, which is practicaly 0.9 and potentially adding small last batch to validation cells. Passed into DataSplitter. Not used if datamodule is passed in.

validation_size (float | None (default: None)) – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set. Passed into DataSplitter. Not used if datamodule is passed in.

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages. Passed into DataSplitter. Not used if datamodule is passed in.

load_sparse_tensor (bool (default: False)) – EXPERIMENTAL If True, loads data with sparse CSR or CSC layout as a Tensor with the same layout. Can lead to speedups in data transfers to GPUs, depending on the sparsity of the data. Passed into DataSplitter. Not used if datamodule is passed in.

batch_size (int (default: 128)) – Minibatch size to use during training. Passed into DataSplitter. Not used if datamodule is passed in.

early_stopping (bool (default: False)) – Perform early stopping. Additional arguments can be passed in through **kwargs. See Trainer for further options.

datasplitter_kwargs (dict | None (default: None)) – Additional keyword arguments passed into DataSplitter. Values in this argument can be overwritten by arguments directly passed into this method, when appropriate. Not used if datamodule is passed in.

plan_kwargs (dict | None (default: None)) – Additional keyword arguments passed into TrainingPlan. Values in this argument can be overwritten by arguments directly passed into this method, when appropriate.

datamodule (LightningDataModule | None (default: None)) – EXPERIMENTAL A LightningDataModule instance to use for training in place of the default DataSplitter. Can only be passed in if the model was not initialized with AnnData.

**kwargs – Additional keyword arguments passed into Trainer.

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

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
SCVI.adata_manager
```

Example 2 (unknown):
```unknown
SCVI.device
```

Example 3 (unknown):
```unknown
SCVI.get_normalized_function_name
```

Example 4 (unknown):
```unknown
SCVI.history
```

---

## References

**URL:** https://docs.scvi-tools.org/en/stable/references.html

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

## scvi.train.Trainer

**URL:** https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html

**Contents:**
- scvi.train.Trainer
- Contents
- scvi.train.Trainer#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Lightweight wrapper of Pytorch Lightning Trainer.

Appropriate defaults are set for scvi-tools models, as well as callbacks like EarlyStopping, with parameters accessible here.

accelerator (str | Accelerator | None (default: None)) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices (list[int] | str | int | None (default: None)) – The devices to use. Can be set to a positive number (int or str), a sequence of device indices (list or str), the value -1 to indicate all available devices should be used, or "auto" for automatic selection based on the chosen accelerator. Default: "auto".

benchmark (bool (default: True)) – If true enables cudnn.benchmark, which improves speed when inputs are fixed size

check_val_every_n_epoch (int | None (default: None)) – Check val every n train epochs. By default, val is not checked, unless early_stopping is True.

max_epochs (int (default: 400)) – Stop training once this number of epochs is reached.

default_root_dir (str | None (default: None)) – Default path for logs and weights when no logger/ckpt_callback passed. Defaults to scvi.settings.logging_dir. Can be remote file paths such as s3://mybucket/path or ‘hdfs://path/’

enable_checkpointing (bool (default: False)) – If True, enables checkpointing with a default SaveCheckpoint callback if there is no user-defined SaveCheckpoint in callbacks.

checkpointing_monitor (str (default: 'validation_loss')) – If enable_checkpointing is True, specifies the metric to monitor for checkpointing.

num_sanity_val_steps (int (default: 0)) – Sanity check runs n validation batches before starting the training routine. Set it to -1 to run all batches in all validation dataloaders.

enable_model_summary (bool (default: False)) – Whether to enable or disable the model summarization.

early_stopping (bool (default: False)) – Whether to perform early stopping with respect to the validation set. This automatically adds a EarlyStopping instance. A custom instance can be passed by using the callbacks argument and setting this to False.

early_stopping_monitor (Literal['elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation'] (default: 'elbo_validation')) – Metric logged during validation set epoch. The available metrics will depend on the training plan class used. We list the most common options here in the typing.

early_stopping_min_delta (float (default: 0.0)) – Minimum change in the monitored quantity to qualify as an improvement, i.e. an absolute change of less than min_delta, will count as no improvement.

early_stopping_patience (int (default: 45)) – Number of validation epochs with no improvement after which training will be stopped.

early_stopping_warmup_epochs (int (default: 0)) – Wait for a certain number of warm-up epochs before the early stopping starts monitoring

early_stopping_mode (Literal['min', 'max'] (default: 'min')) – In ‘min’ mode, training will stop when the quantity monitored has stopped decreasing and in ‘max’ mode it will stop when the quantity monitored has stopped increasing.

enable_progress_bar (bool (default: True)) – Whether to enable or disable the progress bar.

progress_bar_refresh_rate (int (default: 1)) – How often to refresh progress bar (in steps). Value 0 disables progress bar.

simple_progress_bar (bool (default: True)) – Use custom scvi-tools simple progress bar (per epoch rather than per batch). When False, uses default PyTorch Lightning progress bar, unless enable_progress_bar is False.

logger (Logger | None | bool (default: None)) – A valid pytorch lightning logger. Defaults to a simple dictionary logger. If True, defaults to the default pytorch lightning logger.

log_every_n_steps (int (default: 10)) – How often to log within steps. This does not affect epoch-level logging.

log_save_dir (str | None (default: None)) – Path to save the lightning logger as pkl file (Optional)

**kwargs – Other keyword args for Trainer

scvi.train.JaxTrainingPlan

scvi.train.TrainingPlan

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
Trainer.fit()
```

Example 2 (unknown):
```unknown
Accelerator
```

Example 3 (unknown):
```unknown
SaveCheckpoint
```

Example 4 (unknown):
```unknown
SaveCheckpoint
```

---

## Datasets

**URL:** https://docs.scvi-tools.org/en/stable/api/datasets.html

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

Example 1 (unknown):
```unknown
import scvi
```

Example 2 (unknown):
```unknown
data.cellxgene
```

Example 3 (unknown):
```unknown
data.pbmc_seurat_v4_cite_seq
```

Example 4 (unknown):
```unknown
data.spleen_lymph_cite_seq
```

---

## User

**URL:** https://docs.scvi-tools.org/en/stable/api/user.html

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

Example 1 (unknown):
```unknown
import scvi
```

Example 2 (unknown):
```unknown
model.AUTOZI
```

Example 3 (unknown):
```unknown
model.CondSCVI
```

Example 4 (unknown):
```unknown
model.DestVI
```

---
