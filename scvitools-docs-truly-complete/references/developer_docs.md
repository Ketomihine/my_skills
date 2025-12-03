# Scvitools-Docs-Truly-Complete - Developer Docs

**Pages:** 3

---

## Contributing code — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/developer/code.html

**Contents:**
- Contributing code
- Contents
- Contributing code#
- Setting up a development environment#
- Scoping changes#
- Adding code changes#
- Standards and conventions#

This guide is intended for developers who wish to contribute to our codebase. Here’s how to set up a local development environment:

Fork our repository on GitHub

Locally clone your forked repository (replace your-username with your GitHub username):

Add the main repository as a remote:

Install the development dependencies and the package in editable mode into a virtual environment with Python 3.11 - 3.13:

Don’t know how to set up a virtual environment? Check out our installation guide!

(Optional) confirm that the installation was successful:

(Optional) Set up pre-commit git hooks:

This will run pre-commit checks before each commit, including code formatting and linting. Alternatively, you can run the checks manually with:

Before you start working on a new feature or bug fix, we recommend opening an issue (if one does not already exist) to discuss the proposed changes. This will help ensure that your changes are aligned with the project’s goals and that you are not duplicating work.

We don’t guarantee that all changes will be accepted, but we will do our best to provide feedback and guidance on how to improve your contributions.

We only accept code changes that are made through pull requests. To contribute, follow these steps:

Create a new branch for your changes:

Make your changes and commit them:

(Optional) If your changes add a new feature or address an existing bug, we require that you add tests to cover the new code, which should be added under the tests directory.

To run the tests, use:

(Optional) If your changes add a new function or class to the public API, please include docstrings that describe the purpose, usage, and parameters of the new code, and update the API reference (docs/api) accordingly.

Include a description of your changes in the release notes (CHANGELOG.md). If you are unsure where to place your changes, please ask in the pull request.

Push your changes to your fork:

Open a pull request on the main repository. Make sure to include a detailed description of your changes in the body and reference any related issues.

We use ruff for formatting and linting Python files, which closely mirrors the Black code style.

We use Prettier for formatting YAML files.

We use Mdformat and markdownlint for formatting and linting Markdown files.

We use the numpydoc style for docstrings. All public functions and classes must have a docstring that describes their purpose, usage, and parameters.

Although not all parts of our codebase are type-annotated yet, we recommend that all new code be annotated with type hints according to the PEP 484 and PEP 526 guidelines.

We generally don’t commit data files, except if they are small and necessary for testing. This will be assessed on a case-by-case basis.

Starting from version 1.2, we format commits into the main branch according to Conventional Commits. Don’t worry if you’re not familiar with this convention as a maintainer will format any commits before merging into the main branch. For more details, see our maintenance guide.

Starting with version 0.20, we follow the Keep a Changelog convention for CHANGELOG.md

We version our releases according to Semantic Versioning.

Developer documentation

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
your-username
```

Example 2 (unknown):
```unknown
git clone https://github.com/{your-username}/scvi-tools.git
# or with SSH
git clone git@github.com:{your-username}/scvi-tools.git

cd scvi-tools
```

Example 3 (unknown):
```unknown
git clone https://github.com/{your-username}/scvi-tools.git
# or with SSH
git clone git@github.com:{your-username}/scvi-tools.git

cd scvi-tools
```

Example 4 (unknown):
```unknown
git remote add upstream https://github.com/scverse/scvi-tools.git
```

Example 5 (unknown):
```unknown
git remote add upstream https://github.com/scverse/scvi-tools.git
```

Example 6 (unknown):
```unknown
pip install -e ".[dev]"
# or with uv
uv pip install -e ".[dev]"
```

Example 7 (unknown):
```unknown
pip install -e ".[dev]"
# or with uv
uv pip install -e ".[dev]"
```

Example 8 (unknown):
```unknown
pip show scvi-tools
```

Example 9 (unknown):
```unknown
pip show scvi-tools
```

Example 10 (unknown):
```unknown
pre-commit install
```

Example 11 (unknown):
```unknown
pre-commit install
```

Example 12 (unknown):
```unknown
pre-commit  # check modified files
# or
pre-commit run --all  # check all files
```

Example 13 (unknown):
```unknown
pre-commit  # check modified files
# or
pre-commit run --all  # check all files
```

Example 14 (unknown):
```unknown
git checkout -b my-change
```

Example 15 (unknown):
```unknown
git checkout -b my-change
```

Example 16 (unknown):
```unknown
git add .
git commit -m "My change"
```

Example 17 (unknown):
```unknown
git add .
git commit -m "My change"
```

Example 18 (unknown):
```unknown
pytest  # run all tests
# or
pytest tests/test_my_change.py  # run tests in a specific file
# or
pytest tests/test_my_change.py::test_my_change  # run a specific test
```

Example 19 (unknown):
```unknown
pytest  # run all tests
# or
pytest tests/test_my_change.py  # run tests in a specific file
# or
pytest tests/test_my_change.py::test_my_change  # run a specific test
```

Example 20 (unknown):
```unknown
CHANGELOG.md
```

Example 21 (unknown):
```unknown
git push origin my-change
```

Example 22 (unknown):
```unknown
git push origin my-change
```

Example 23 (unknown):
```unknown
CHANGELOG.md
```

---

## Developer — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/developer.html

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
- Neural networks#
- Train#
- Utilities#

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
data.AnnDataManager
```

Example 4 (unknown):
```unknown
data.AnnDataManagerValidationCheck
```

Example 5 (unknown):
```unknown
data.fields.BaseAnnDataField
```

Example 6 (unknown):
```unknown
data.fields.LayerField
```

Example 7 (unknown):
```unknown
data.fields.CategoricalObsField
```

Example 8 (unknown):
```unknown
data.fields.CategoricalVarField
```

Example 9 (unknown):
```unknown
data.fields.NumericalJointObsField
```

Example 10 (unknown):
```unknown
data.fields.NumericalJointVarField
```

Example 11 (unknown):
```unknown
data.fields.CategoricalJointObsField
```

Example 12 (unknown):
```unknown
data.fields.CategoricalJointVarField
```

Example 13 (unknown):
```unknown
data.fields.ObsmField
```

Example 14 (unknown):
```unknown
data.fields.VarmField
```

Example 15 (unknown):
```unknown
data.fields.ProteinObsmField
```

Example 16 (unknown):
```unknown
data.fields.StringUnsField
```

Example 17 (unknown):
```unknown
data.fields.LabelsWithUnlabeledObsField
```

Example 18 (unknown):
```unknown
data.fields.BaseMuDataWrapperClass
```

Example 19 (unknown):
```unknown
data.fields.MuDataWrapper
```

Example 20 (unknown):
```unknown
BaseMuDataWrapperClass
```

Example 21 (unknown):
```unknown
data.fields.MuDataLayerField
```

Example 22 (unknown):
```unknown
data.fields.MuDataProteinLayerField
```

Example 23 (unknown):
```unknown
data.fields.MuDataNumericalObsField
```

Example 24 (unknown):
```unknown
data.fields.MuDataNumericalVarField
```

Example 25 (unknown):
```unknown
data.fields.MuDataCategoricalObsField
```

Example 26 (unknown):
```unknown
data.fields.MuDataCategoricalVarField
```

Example 27 (unknown):
```unknown
data.fields.MuDataObsmField
```

Example 28 (unknown):
```unknown
data.fields.MuDataVarmField
```

Example 29 (unknown):
```unknown
data.fields.MuDataNumericalJointObsField
```

Example 30 (unknown):
```unknown
data.fields.MuDataNumericalJointVarField
```

Example 31 (unknown):
```unknown
data.fields.MuDataCategoricalJointObsField
```

Example 32 (unknown):
```unknown
data.fields.MuDataCategoricalJointVarField
```

Example 33 (unknown):
```unknown
data.AnnTorchDataset
```

Example 34 (unknown):
```unknown
dataloaders.AnnDataLoader
```

Example 35 (unknown):
```unknown
dataloaders.AnnTorchDataset
```

Example 36 (unknown):
```unknown
dataloaders.CollectionAdapter
```

Example 37 (unknown):
```unknown
dataloaders.ConcatDataLoader
```

Example 38 (unknown):
```unknown
dataloaders.DataSplitter
```

Example 39 (unknown):
```unknown
validation_set
```

Example 40 (unknown):
```unknown
dataloaders.SemiSupervisedDataLoader
```

Example 41 (unknown):
```unknown
dataloaders.SemiSupervisedDataSplitter
```

Example 42 (unknown):
```unknown
validation_set
```

Example 43 (unknown):
```unknown
dataloaders.BatchDistributedSampler
```

Example 44 (unknown):
```unknown
EXPERIMENTAL
```

Example 45 (unknown):
```unknown
dataloaders.MappedCollectionDataModule
```

Example 46 (unknown):
```unknown
dataloaders.TileDBDataModule
```

Example 47 (unknown):
```unknown
distributions.Poisson
```

Example 48 (unknown):
```unknown
distributions.NegativeBinomial
```

Example 49 (unknown):
```unknown
distributions.NegativeBinomialMixture
```

Example 50 (unknown):
```unknown
distributions.ZeroInflatedNegativeBinomial
```

Example 51 (unknown):
```unknown
distributions.JaxNegativeBinomialMeanDisp
```

Example 52 (unknown):
```unknown
distributions.BetaBinomial
```

Example 53 (unknown):
```unknown
model.base.BaseModelClass
```

Example 54 (unknown):
```unknown
model.base.BaseMinifiedModeModelClass
```

Example 55 (unknown):
```unknown
model.base.VAEMixin
```

Example 56 (unknown):
```unknown
model.base.RNASeqMixin
```

Example 57 (unknown):
```unknown
model.base.ArchesMixin
```

Example 58 (unknown):
```unknown
model.base.UnsupervisedTrainingMixin
```

Example 59 (unknown):
```unknown
model.base.SemisupervisedTrainingMixin
```

Example 60 (unknown):
```unknown
model.base.PyroSviTrainMixin
```

Example 61 (unknown):
```unknown
model.base.PyroSampleMixin
```

Example 62 (unknown):
```unknown
model.base.PyroJitGuideWarmup
```

Example 63 (unknown):
```unknown
model.base.PyroModelGuideWarmup
```

Example 64 (unknown):
```unknown
model.base.DifferentialComputation
```

Example 65 (unknown):
```unknown
model.base.EmbeddingMixin
```

Example 66 (unknown):
```unknown
EXPERIMENTAL
```

Example 67 (unknown):
```unknown
module.AutoZIVAE
```

Example 68 (unknown):
```unknown
module.Classifier
```

Example 69 (unknown):
```unknown
module.LDVAE
```

Example 70 (unknown):
```unknown
module.MRDeconv
```

Example 71 (unknown):
```unknown
module.PEAKVAE
```

Example 72 (unknown):
```unknown
module.MULTIVAE
```

Example 73 (unknown):
```unknown
module.SCANVAE
```

Example 74 (unknown):
```unknown
module.TOTALVAE
```

Example 75 (unknown):
```unknown
module.VAEC
```

Example 76 (unknown):
```unknown
module.AmortizedLDAPyroModule
```

Example 77 (unknown):
```unknown
module.JaxVAE
```

Example 78 (unknown):
```unknown
external.gimvi.JVAE
```

Example 79 (unknown):
```unknown
external.cytovi.CytoVAE
```

Example 80 (unknown):
```unknown
external.cellassign.CellAssignModule
```

Example 81 (unknown):
```unknown
external.contrastivevi.ContrastiveDataSplitter
```

Example 82 (unknown):
```unknown
external.stereoscope.RNADeconv
```

Example 83 (unknown):
```unknown
external.stereoscope.SpatialDeconv
```

Example 84 (unknown):
```unknown
external.tangram.TangramMapper
```

Example 85 (unknown):
```unknown
external.scbasset.ScBassetModule
```

Example 86 (unknown):
```unknown
external.contrastivevi.ContrastiveVAE
```

Example 87 (unknown):
```unknown
external.velovi.VELOVAE
```

Example 88 (unknown):
```unknown
external.mrvi_jax.JaxMRVAE
```

Example 89 (unknown):
```unknown
external.mrvi_torch.TorchMRVAE
```

Example 90 (unknown):
```unknown
external.methylvi.METHYLVAE
```

Example 91 (unknown):
```unknown
external.methylvi.METHYLANVAE
```

Example 92 (unknown):
```unknown
external.decipher.DecipherPyroModule
```

Example 93 (unknown):
```unknown
external.resolvi.RESOLVAE
```

Example 94 (unknown):
```unknown
external.scviva.nicheVAE
```

Example 95 (unknown):
```unknown
external.scviva.NicheLossOutput
```

Example 96 (unknown):
```unknown
external.sysvi.SysVAE
```

Example 97 (unknown):
```unknown
module.base.BaseModuleClass
```

Example 98 (unknown):
```unknown
module.base.BaseMinifiedModeModuleClass
```

Example 99 (unknown):
```unknown
module.base.SupervisedModuleClass
```

Example 100 (unknown):
```unknown
module.base.PyroBaseModuleClass
```

Example 101 (unknown):
```unknown
module.base.JaxBaseModuleClass
```

Example 102 (unknown):
```unknown
module.base.EmbeddingModuleMixin
```

Example 103 (unknown):
```unknown
EXPERIMENTAL
```

Example 104 (unknown):
```unknown
module.base.LossOutput
```

Example 105 (unknown):
```unknown
module.base.auto_move_data
```

Example 106 (unknown):
```unknown
nn.FCLayers
```

Example 107 (unknown):
```unknown
nn.DecoderSCVI
```

Example 108 (unknown):
```unknown
nn.LinearDecoderSCVI
```

Example 109 (unknown):
```unknown
nn.Embedding
```

Example 110 (unknown):
```unknown
EXPERIMENTAL
```

Example 111 (unknown):
```unknown
nn.DecoderTOTALVI
```

Example 112 (unknown):
```unknown
nn.EncoderTOTALVI
```

Example 113 (unknown):
```unknown
train.AdversarialTrainingPlan
```

Example 114 (unknown):
```unknown
train.ClassifierTrainingPlan
```

Example 115 (unknown):
```unknown
train.SemiSupervisedTrainingPlan
```

Example 116 (unknown):
```unknown
train.SemiSupervisedAdversarialTrainingPlan
```

Example 117 (unknown):
```unknown
train.LowLevelPyroTrainingPlan
```

Example 118 (unknown):
```unknown
train.PyroTrainingPlan
```

Example 119 (unknown):
```unknown
train.JaxTrainingPlan
```

Example 120 (unknown):
```unknown
train.Trainer
```

Example 121 (unknown):
```unknown
train.TrainingPlan
```

Example 122 (unknown):
```unknown
train.TrainRunner
```

Example 123 (unknown):
```unknown
train.ScibCallback
```

Example 124 (unknown):
```unknown
train.SaveCheckpoint
```

Example 125 (unknown):
```unknown
train.LoudEarlyStopping
```

Example 126 (unknown):
```unknown
utils.track
```

Example 127 (unknown):
```unknown
utils.setup_anndata_dsp
```

Example 128 (unknown):
```unknown
utils.attrdict
```

Example 129 (unknown):
```unknown
external.decipher.utils.Trajectory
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

Example 5 (python):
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

Example 6 (unknown):
```unknown
on-merge: backport to MAJOR.MINOR.x
```

Example 7 (unknown):
```unknown
MAJOR.MINOR.x
```

Example 8 (unknown):
```unknown
@meeseeksdev backport to MAJOR.MINOR.x
```

Example 9 (unknown):
```unknown
@meeseeksdev backport to MAJOR.MINOR.x
```

Example 10 (unknown):
```unknown
MAJOR.MINOR.x
```

Example 11 (unknown):
```unknown
Still Needs Manual Backport
```

Example 12 (unknown):
```unknown
Still Needs Manual Backport
```

Example 13 (unknown):
```unknown
pyproject.toml
```

Example 14 (unknown):
```unknown
pyproject.toml
```

Example 15 (unknown):
```unknown
pyproject.toml
```

Example 16 (unknown):
```unknown
hatch build
hatch publish
```

Example 17 (unknown):
```unknown
hatch build
hatch publish
```

Example 18 (unknown):
```unknown
.github/workflows/
```

Example 19 (unknown):
```unknown
Settings > Rules > Rulesets
```

Example 20 (unknown):
```unknown
test (cuda)
```

Example 21 (unknown):
```unknown
test (private)
```

Example 22 (unknown):
```unknown
private tests
```

Example 23 (unknown):
```unknown
test (resolution)
```

Example 24 (unknown):
```unknown
resolution tests
```

Example 25 (unknown):
```unknown
test (macos)
```

Example 26 (unknown):
```unknown
test (windows)
```

Example 27 (unknown):
```unknown
.readthedocs.yaml
```

Example 28 (unknown):
```unknown
pip install -e ".[docsbuild]"
```

Example 29 (unknown):
```unknown
pip install -e ".[docsbuild]"
```

Example 30 (unknown):
```unknown
python -m sphinx -b html docs docs/_build
```

Example 31 (unknown):
```unknown
python -m sphinx -b html docs docs/_build
```

Example 32 (unknown):
```unknown
docs/_build/index.html
```

Example 33 (unknown):
```unknown
scvi.autotune
```

Example 34 (unknown):
```unknown
scvi.criticism
```

Example 35 (unknown):
```unknown
dataloaders
```

Example 36 (unknown):
```unknown
scvi.dataloaders
```

Example 37 (unknown):
```unknown
distributions
```

Example 38 (unknown):
```unknown
scvi.distributions
```

Example 39 (unknown):
```unknown
scvi.external
```

Example 40 (unknown):
```unknown
scvi.module
```

Example 41 (unknown):
```unknown
BREAKING CHANGE
```

---
