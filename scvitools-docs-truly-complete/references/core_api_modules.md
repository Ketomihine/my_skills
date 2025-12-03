# Scvitools-Docs-Truly-Complete - Core Api Modules

**Pages:** 20

---

## scvi.module.base.LossOutput — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.base.LossOutput.html

**Contents:**
- scvi.module.base.LossOutput
- Contents
- scvi.module.base.LossOutput#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Loss signature for models.

This class provides an organized way to record the model loss, as well as the components of the ELBO. This may also be used in MLE, MAP, EM methods. The loss is used for backpropagation during inference. The other parameters are used for logging/early stopping during inference.

loss (dict[str, Tensor | Array] | Tensor | Array) – Tensor with loss for minibatch. Should be one dimensional with one value. Note that loss should be in an array/tensor and not a float.

reconstruction_loss (dict[str, Tensor | Array] | Tensor | Array | None (default: None)) – Reconstruction loss for each observation in the minibatch. If a tensor, converted to a dictionary with key “reconstruction_loss” and value as tensor.

kl_local (dict[str, Tensor | Array] | Tensor | Array | None (default: None)) – KL divergence associated with each observation in the minibatch. If a tensor, converted to a dictionary with key “kl_local” and value as tensor.

kl_global (dict[str, Tensor | Array] | Tensor | Array | None (default: None)) – Global KL divergence term. Should be one dimensional with one value. If a tensor, converted to a dictionary with key “kl_global” and value as tensor.

classification_loss (dict[str, Tensor | Array] | Tensor | Array | None (default: None)) – Classification loss.

logits (Tensor | Array | None (default: None)) – Logits for classification.

true_labels (Tensor | Array | None (default: None)) – True labels for classification.

extra_metrics (dict[str, Tensor | Array] | None (default: <factory>)) – Additional metrics can be passed as arrays/tensors or dictionaries of arrays/tensors.

n_obs_minibatch (int | None (default: None)) – Number of observations in the minibatch. If None, will be inferred from the shape of the reconstruction_loss tensor.

Keys for extra metrics.

reconstruction_loss_sum

Sum over elements of a dictionary.

Keys for extra metrics.

Sum over elements of a dictionary.

scvi.module.base.EmbeddingModuleMixin

scvi.module.base.auto_move_data

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
LossOutput.classification_loss
```

Example 2 (unknown):
```unknown
LossOutput.extra_metrics_keys
```

Example 3 (unknown):
```unknown
LossOutput.kl_global
```

Example 4 (unknown):
```unknown
LossOutput.kl_global_sum
```

Example 5 (unknown):
```unknown
LossOutput.kl_local
```

Example 6 (unknown):
```unknown
LossOutput.kl_local_sum
```

Example 7 (unknown):
```unknown
LossOutput.logits
```

Example 8 (unknown):
```unknown
LossOutput.n_obs_minibatch
```

Example 9 (unknown):
```unknown
LossOutput.reconstruction_loss
```

Example 10 (unknown):
```unknown
LossOutput.reconstruction_loss_sum
```

Example 11 (unknown):
```unknown
LossOutput.true_labels
```

Example 12 (unknown):
```unknown
LossOutput.loss
```

Example 13 (unknown):
```unknown
LossOutput.extra_metrics
```

Example 14 (unknown):
```unknown
LossOutput.dict_sum()
```

Example 15 (unknown):
```unknown
>>> loss_output = LossOutput(
...     loss=loss,
...     reconstruction_loss=reconstruction_loss,
...     kl_local=kl_local,
...     extra_metrics={"x": scalar_tensor_x, "y": scalar_tensor_y},
... )
```

Example 16 (unknown):
```unknown
>>> loss_output = LossOutput(
...     loss=loss,
...     reconstruction_loss=reconstruction_loss,
...     kl_local=kl_local,
...     extra_metrics={"x": scalar_tensor_x, "y": scalar_tensor_y},
... )
```

Example 17 (unknown):
```unknown
classification_loss
```

Example 18 (unknown):
```unknown
extra_metrics_keys
```

Example 19 (unknown):
```unknown
kl_global_sum
```

Example 20 (unknown):
```unknown
kl_local_sum
```

Example 21 (unknown):
```unknown
n_obs_minibatch
```

Example 22 (unknown):
```unknown
reconstruction_loss
```

Example 23 (unknown):
```unknown
reconstruction_loss_sum
```

Example 24 (unknown):
```unknown
true_labels
```

Example 25 (unknown):
```unknown
extra_metrics
```

Example 26 (unknown):
```unknown
LossOutput.classification_loss
```

Example 27 (unknown):
```unknown
LossOutput.extra_metrics_keys
```

Example 28 (unknown):
```unknown
LossOutput.kl_global
```

Example 29 (unknown):
```unknown
LossOutput.kl_global_sum
```

Example 30 (unknown):
```unknown
LossOutput.kl_local
```

Example 31 (unknown):
```unknown
LossOutput.kl_local_sum
```

Example 32 (unknown):
```unknown
LossOutput.logits
```

Example 33 (unknown):
```unknown
LossOutput.n_obs_minibatch
```

Example 34 (unknown):
```unknown
LossOutput.reconstruction_loss
```

Example 35 (unknown):
```unknown
LossOutput.reconstruction_loss_sum
```

Example 36 (unknown):
```unknown
LossOutput.true_labels
```

Example 37 (unknown):
```unknown
LossOutput.loss
```

Example 38 (unknown):
```unknown
LossOutput.extra_metrics
```

Example 39 (unknown):
```unknown
LossOutput.dict_sum()
```

---

## scvi.module.base.JaxBaseModuleClass — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.base.JaxBaseModuleClass.html

**Contents:**
- scvi.module.base.JaxBaseModuleClass
- Contents
- scvi.module.base.JaxBaseModuleClass#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Abstract class for Jax-based scvi-tools modules.

The JaxBaseModuleClass provides an interface for Jax-backed modules consistent with the BaseModuleClass.

Any subclass must have a training parameter in its constructor, as well as use the @flax_configure decorator.

Children of JaxBaseModuleClass should use the instance attribute self.training to appropriately modify the behavior of the model whether it is in training or evaluation mode.

Returns a tuple of rng sequence names required for this Flax module.

Dictionary of RNGs mapping required RNG name to RNG values.

Module bound with parameters learned from training.

Converts a jax device array to a numpy array.

Switch to evaluation mode.

generative(*args, **kwargs)

Run the generative model.

get_jit_inference_fn([...])

Create a method to run inference using the bound module.

inference(*args, **kwargs)

Run the recognition model.

load_state_dict(state_dict)

Load a state dictionary into a train state.

loss(*args, **kwargs)

Compute the loss for a minibatch of data.

on_load(model, **kwargs)

Callback function run in load().

Returns a serialized version of the train state as a dictionary.

Move module to device.

Switch to train mode.

Returns a tuple of rng sequence names required for this Flax module.

Dictionary of RNGs mapping required RNG name to RNG values.

Calls self._split_rngs() resulting in newly generated RNGs on every reference to self.rngs.

Module bound with parameters learned from training.

Converts a jax device array to a numpy array.

Switch to evaluation mode. Emulates Pytorch’s interface.

Run the generative model.

This function should return the parameters associated with the likelihood of the data. This is typically written as \(p(x|z)\).

This function should return a dictionary with str keys and ndarray values

dict[str, jnp.ndarray | Distribution]

Create a method to run inference using the bound module.

get_inference_input_kwargs (dict[str, Any] | None (default: None)) – Keyword arguments to pass to subclass _get_inference_input

inference_kwargs (dict[str, Any] | None (default: None)) – Keyword arguments for subclass inference method

Callable[[dict[str, jnp.ndarray], dict[str, jnp.ndarray]], dict[str, jnp.ndarray]]

A callable taking rngs and array_dict as input and returning the output of the inference method. This callable runs _get_inference_input.

Run the recognition model.

In the case of variational inference, this function will perform steps related to computing variational distribution parameters. In a VAE, this will involve running data through encoder networks.

This function should return a dictionary with str keys and ndarray values

dict[str, jnp.ndarray | Distribution]

Load a state dictionary into a train state.

Compute the loss for a minibatch of data.

This function uses the outputs of the inference and generative functions to compute a loss. This many optionally include other penalty terms, which should be computed here

This function should return an object of type LossOutput.

Callback function run in load().

Run one training step prior to loading state dict in order to initialize params.

With scvi-tools we prefer to use the setup parameterization of flax.linen Modules. This lends the interface to be more like PyTorch. More about this can be found here:

https://flax.readthedocs.io/en/latest/design_notes/setup_or_nncompact.html

Returns a serialized version of the train state as a dictionary.

Move module to device.

Switch to train mode. Emulates Pytorch’s interface.

scvi.module.base.PyroBaseModuleClass

scvi.module.base.EmbeddingModuleMixin

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
JaxBaseModuleClass
```

Example 2 (unknown):
```unknown
JaxBaseModuleClass.device
```

Example 3 (unknown):
```unknown
JaxBaseModuleClass.name
```

Example 4 (unknown):
```unknown
JaxBaseModuleClass.params
```

Example 5 (unknown):
```unknown
JaxBaseModuleClass.parent
```

Example 6 (unknown):
```unknown
JaxBaseModuleClass.required_rngs
```

Example 7 (unknown):
```unknown
JaxBaseModuleClass.rngs
```

Example 8 (unknown):
```unknown
JaxBaseModuleClass.scope
```

Example 9 (unknown):
```unknown
JaxBaseModuleClass.state
```

Example 10 (unknown):
```unknown
JaxBaseModuleClass.as_bound()
```

Example 11 (unknown):
```unknown
JaxBaseModuleClass.as_numpy_array()
```

Example 12 (unknown):
```unknown
JaxBaseModuleClass.configure()
```

Example 13 (unknown):
```unknown
JaxBaseModuleClass.eval()
```

Example 14 (unknown):
```unknown
JaxBaseModuleClass.generative()
```

Example 15 (unknown):
```unknown
JaxBaseModuleClass.get_jit_inference_fn()
```

Example 16 (unknown):
```unknown
JaxBaseModuleClass.inference()
```

Example 17 (unknown):
```unknown
JaxBaseModuleClass.load_state_dict()
```

Example 18 (unknown):
```unknown
JaxBaseModuleClass.loss()
```

Example 19 (unknown):
```unknown
JaxBaseModuleClass.on_load()
```

Example 20 (unknown):
```unknown
JaxBaseModuleClass.setup()
```

Example 21 (unknown):
```unknown
JaxBaseModuleClass.state_dict()
```

Example 22 (unknown):
```unknown
JaxBaseModuleClass.to()
```

Example 23 (unknown):
```unknown
JaxBaseModuleClass.train()
```

Example 24 (unknown):
```unknown
JaxBaseModuleClass
```

Example 25 (unknown):
```unknown
BaseModuleClass
```

Example 26 (unknown):
```unknown
JaxBaseModuleClass
```

Example 27 (unknown):
```unknown
self.training
```

Example 28 (unknown):
```unknown
required_rngs
```

Example 29 (unknown):
```unknown
as_numpy_array
```

Example 30 (unknown):
```unknown
get_jit_inference_fn
```

Example 31 (unknown):
```unknown
load_state_dict
```

Example 32 (unknown):
```unknown
self._split_rngs()
```

Example 33 (unknown):
```unknown
JaxBaseModuleClass
```

Example 34 (unknown):
```unknown
JaxBaseModuleClass
```

Example 35 (unknown):
```unknown
JaxBaseModuleClass.device
```

Example 36 (unknown):
```unknown
JaxBaseModuleClass.name
```

Example 37 (unknown):
```unknown
JaxBaseModuleClass.params
```

Example 38 (unknown):
```unknown
JaxBaseModuleClass.parent
```

Example 39 (unknown):
```unknown
JaxBaseModuleClass.required_rngs
```

Example 40 (unknown):
```unknown
JaxBaseModuleClass.rngs
```

Example 41 (unknown):
```unknown
JaxBaseModuleClass.scope
```

Example 42 (unknown):
```unknown
JaxBaseModuleClass.state
```

Example 43 (unknown):
```unknown
JaxBaseModuleClass.as_bound()
```

Example 44 (unknown):
```unknown
JaxBaseModuleClass.as_numpy_array()
```

Example 45 (unknown):
```unknown
JaxBaseModuleClass.configure()
```

Example 46 (unknown):
```unknown
JaxBaseModuleClass.eval()
```

Example 47 (unknown):
```unknown
JaxBaseModuleClass.generative()
```

Example 48 (unknown):
```unknown
JaxBaseModuleClass.get_jit_inference_fn()
```

Example 49 (unknown):
```unknown
JaxBaseModuleClass.inference()
```

Example 50 (unknown):
```unknown
JaxBaseModuleClass.load_state_dict()
```

Example 51 (unknown):
```unknown
JaxBaseModuleClass.loss()
```

Example 52 (unknown):
```unknown
JaxBaseModuleClass.on_load()
```

Example 53 (unknown):
```unknown
JaxBaseModuleClass.setup()
```

Example 54 (unknown):
```unknown
JaxBaseModuleClass.state_dict()
```

Example 55 (unknown):
```unknown
JaxBaseModuleClass.to()
```

Example 56 (unknown):
```unknown
JaxBaseModuleClass.train()
```

---

## scvi.module.TOTALVAE — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.TOTALVAE.html

**Contents:**
- scvi.module.TOTALVAE
- Contents
- scvi.module.TOTALVAE#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: BaseMinifiedModeModuleClass

Total variational inference for CITE-seq data.

Implements the totalVI model of [Gayoso et al., 2021].

n_input_genes (int) – Number of input genes

n_input_proteins (int) – Number of input proteins

n_batch (int (default: 0)) – Number of batches

n_labels (int (default: 0)) – Number of labels

n_hidden (int (default: 256)) – Number of nodes per hidden layer for encoder and decoder

n_latent (int (default: 20)) – Dimensionality of the latent space

n_layers – Number of hidden layers used for encoder and decoder NNs

n_continuous_cov (int (default: 0)) – Number of continuous covarites

n_cats_per_cov (Iterable[int] | None (default: None)) – Number of categories for each extra categorical covariate

dropout_rate – Dropout rate for neural networks

gene_dispersion (Literal['gene', 'gene-batch', 'gene-label'] (default: 'gene')) – One of the following 'gene' - genes_dispersion parameter of NB is constant per gene across cells 'gene-batch' - genes_dispersion can differ between different batches 'gene-label' - genes_dispersion can differ between different labels

'gene' - genes_dispersion parameter of NB is constant per gene across cells

'gene-batch' - genes_dispersion can differ between different batches

'gene-label' - genes_dispersion can differ between different labels

protein_dispersion (Literal['protein', 'protein-batch', 'protein-label'] (default: 'protein')) – One of the following 'protein' - protein_dispersion parameter is constant per protein across cells 'protein-batch' - protein_dispersion can differ between different batches NOT TESTED 'protein-label' - protein_dispersion can differ between different labels NOT TESTED

'protein' - protein_dispersion parameter is constant per protein across cells

'protein-batch' - protein_dispersion can differ between different batches NOT TESTED

'protein-label' - protein_dispersion can differ between different labels NOT TESTED

log_variational (bool (default: True)) – Log(data+1) prior to encoding for numerical stability. Not normalization.

gene_likelihood (Literal['zinb', 'nb'] (default: 'nb')) – One of 'nb' - Negative binomial distribution 'zinb' - Zero-inflated negative binomial distribution

'nb' - Negative binomial distribution

'zinb' - Zero-inflated negative binomial distribution

latent_distribution (Literal['normal', 'ln'] (default: 'normal')) – One of 'normal' - Isotropic normal 'ln' - Logistic normal with normal params N(0, 1)

'normal' - Isotropic normal

'ln' - Logistic normal with normal params N(0, 1)

protein_batch_mask (dict[str | int, ndarray] (default: None)) – Dictionary where each key is a batch code, and value is for each protein, whether it was observed or not.

encode_covariates (bool (default: True)) – Whether to concatenate covariates to expression in encoder

protein_background_prior_mean (ndarray | None (default: None)) – Array of proteins by batches, the prior initialization for the protein background mean (log scale)

protein_background_prior_scale (ndarray | None (default: None)) – Array of proteins by batches, the prior initialization for the protein background scale (log scale)

use_size_factor_key (bool (default: False)) – Use size_factor AnnDataField defined by the user as scaling factor in mean of conditional distribution. Takes priority over use_observed_lib_size.

use_observed_lib_size (bool (default: True)) – Use observed library size for RNA as scaling factor in mean of conditional distribution

extra_payload_autotune (bool (default: False)) – If True, will return extra matrices in the loss output to be used during autotune

library_log_means (ndarray | None (default: None)) – 1 x n_batch array of means of the log library sizes. Parameterizes prior on library size if not using observed library size.

library_log_vars (ndarray | None (default: None)) – 1 x n_batch array of variances of the log library sizes. Parameterizes prior on library size if not using observed library size.

use_batch_norm (Literal['encoder', 'decoder', 'none', 'both'] (default: 'both')) – Whether to use batch norm in layers.

use_layer_norm (Literal['encoder', 'decoder', 'none', 'both'] (default: 'none')) – Whether to use layer norm in layers.

extra_encoder_kwargs (dict | None (default: None)) – Extra keyword arguments passed into EncoderTOTALVI.

extra_decoder_kwargs (dict | None (default: None)) – Extra keyword arguments passed into DecoderTOTALVI.

generative(z, library_gene, batch_index, label)

Run the generative step.

get_reconstruction_loss(x, y, px_dict, py_dict)

Compute reconstruction loss.

get_sample_dispersion(x, y[, batch_index, ...])

Returns the tensors of dispersions for genes and proteins.

loss(tensors, inference_outputs, ...[, ...])

Returns the reconstruction loss and the Kullback divergences.

marginal_ll(tensors, n_mc_samples[, return_mean])

Computes the marginal log likelihood of the data under the model.

on_load(model, **kwargs)

Callback function run in load().

sample(tensors[, n_samples])

Sample from the generative model.

Run the generative step.

dict[str, Tensor | dict[str, Tensor]]

Compute reconstruction loss.

tuple[Tensor, Tensor]

Returns the tensors of dispersions for genes and proteins.

x (Tensor) – tensor of values with shape (batch_size, n_input_genes)

y (Tensor) – tensor of values with shape (batch_size, n_input_proteins)

batch_index (Tensor | None (default: None)) – array that indicates which batch the cells belong to with shape batch_size

label (Tensor | None (default: None)) – tensor of cell-types labels with shape (batch_size, n_labels)

n_samples (int (default: 1)) – number of samples

tuple[Tensor, Tensor]

type tensors of dispersions of the negative binomial distribution

Returns the reconstruction loss and the Kullback divergences.

x – tensor of values with shape (batch_size, n_input_genes)

y – tensor of values with shape (batch_size, n_input_proteins)

batch_index – array that indicates which batch the cells belong to with shape batch_size

label – tensor of cell-types labels with shape (batch_size, n_labels)

tuple[FloatTensor, FloatTensor, FloatTensor, FloatTensor]

type the reconstruction loss and the Kullback divergences

Computes the marginal log likelihood of the data under the model.

Callback function run in load().

Sample from the generative model.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
TOTALVAE.training
```

Example 2 (unknown):
```unknown
TOTALVAE.generative()
```

Example 3 (unknown):
```unknown
TOTALVAE.get_reconstruction_loss()
```

Example 4 (unknown):
```unknown
TOTALVAE.get_sample_dispersion()
```

Example 5 (unknown):
```unknown
TOTALVAE.loss()
```

Example 6 (unknown):
```unknown
TOTALVAE.marginal_ll()
```

Example 7 (unknown):
```unknown
TOTALVAE.on_load()
```

Example 8 (unknown):
```unknown
TOTALVAE.sample()
```

Example 9 (unknown):
```unknown
BaseMinifiedModeModuleClass
```

Example 10 (unknown):
```unknown
'gene-batch'
```

Example 11 (unknown):
```unknown
'gene-label'
```

Example 12 (unknown):
```unknown
'gene-batch'
```

Example 13 (unknown):
```unknown
'gene-label'
```

Example 14 (unknown):
```unknown
'protein-batch'
```

Example 15 (unknown):
```unknown
'protein-label'
```

Example 16 (unknown):
```unknown
'protein-batch'
```

Example 17 (unknown):
```unknown
'protein-label'
```

Example 18 (unknown):
```unknown
EncoderTOTALVI
```

Example 19 (unknown):
```unknown
DecoderTOTALVI
```

Example 20 (unknown):
```unknown
get_reconstruction_loss
```

Example 21 (unknown):
```unknown
get_sample_dispersion
```

Example 22 (unknown):
```unknown
marginal_ll
```

Example 23 (unknown):
```unknown
(batch_size, n_input_genes)
```

Example 24 (unknown):
```unknown
(batch_size, n_input_proteins)
```

Example 25 (unknown):
```unknown
(batch_size, n_labels)
```

Example 26 (unknown):
```unknown
(batch_size, n_input_genes)
```

Example 27 (unknown):
```unknown
(batch_size, n_input_proteins)
```

Example 28 (unknown):
```unknown
FloatTensor
```

Example 29 (unknown):
```unknown
FloatTensor
```

Example 30 (unknown):
```unknown
FloatTensor
```

Example 31 (unknown):
```unknown
FloatTensor
```

Example 32 (unknown):
```unknown
TOTALVAE.training
```

Example 33 (unknown):
```unknown
TOTALVAE.generative()
```

Example 34 (unknown):
```unknown
TOTALVAE.get_reconstruction_loss()
```

Example 35 (unknown):
```unknown
TOTALVAE.get_sample_dispersion()
```

Example 36 (unknown):
```unknown
TOTALVAE.loss()
```

Example 37 (unknown):
```unknown
TOTALVAE.marginal_ll()
```

Example 38 (unknown):
```unknown
TOTALVAE.on_load()
```

Example 39 (unknown):
```unknown
TOTALVAE.sample()
```

---

## scvi.module.JaxVAE — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.JaxVAE.html

**Contents:**
- scvi.module.JaxVAE
- Contents
- scvi.module.JaxVAE#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: JaxBaseModuleClass

Variational autoencoder model.

Returns a tuple of rng sequence names required for this Flax module.

generative(x, z, batch_index)

Run generative model.

inference(x[, n_samples])

loss(tensors, inference_outputs, ...[, ...])

Run generative model.

scvi.module.AmortizedLDAPyroModule

scvi.external.gimvi.JVAE

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
JaxVAE.dropout_rate
```

Example 2 (unknown):
```unknown
JaxVAE.gene_likelihood
```

Example 3 (unknown):
```unknown
JaxVAE.n_hidden
```

Example 4 (unknown):
```unknown
JaxVAE.n_latent
```

Example 5 (unknown):
```unknown
JaxVAE.n_layers
```

Example 6 (unknown):
```unknown
JaxVAE.name
```

Example 7 (unknown):
```unknown
JaxVAE.parent
```

Example 8 (unknown):
```unknown
JaxVAE.required_rngs
```

Example 9 (unknown):
```unknown
JaxVAE.scope
```

Example 10 (unknown):
```unknown
JaxVAE.training
```

Example 11 (unknown):
```unknown
JaxVAE.n_input
```

Example 12 (unknown):
```unknown
JaxVAE.n_batch
```

Example 13 (unknown):
```unknown
JaxVAE.generative()
```

Example 14 (unknown):
```unknown
JaxVAE.inference()
```

Example 15 (unknown):
```unknown
JaxVAE.loss()
```

Example 16 (unknown):
```unknown
JaxVAE.setup()
```

Example 17 (unknown):
```unknown
JaxBaseModuleClass
```

Example 18 (unknown):
```unknown
dropout_rate
```

Example 19 (unknown):
```unknown
gene_likelihood
```

Example 20 (unknown):
```unknown
required_rngs
```

Example 21 (unknown):
```unknown
JaxVAE.dropout_rate
```

Example 22 (unknown):
```unknown
JaxVAE.gene_likelihood
```

Example 23 (unknown):
```unknown
JaxVAE.n_hidden
```

Example 24 (unknown):
```unknown
JaxVAE.n_latent
```

Example 25 (unknown):
```unknown
JaxVAE.n_layers
```

Example 26 (unknown):
```unknown
JaxVAE.name
```

Example 27 (unknown):
```unknown
JaxVAE.parent
```

Example 28 (unknown):
```unknown
JaxVAE.required_rngs
```

Example 29 (unknown):
```unknown
JaxVAE.scope
```

Example 30 (unknown):
```unknown
JaxVAE.training
```

Example 31 (unknown):
```unknown
JaxVAE.n_input
```

Example 32 (unknown):
```unknown
JaxVAE.n_batch
```

Example 33 (unknown):
```unknown
JaxVAE.generative()
```

Example 34 (unknown):
```unknown
JaxVAE.inference()
```

Example 35 (unknown):
```unknown
JaxVAE.loss()
```

Example 36 (unknown):
```unknown
JaxVAE.setup()
```

---

## scvi.module.SCANVAE — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.SCANVAE.html

**Contents:**
- scvi.module.SCANVAE
- Contents
- scvi.module.SCANVAE#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: SupervisedModuleClass, VAE

Single-cell annotation using variational inference.

This is an implementation of the scANVI model described in [Xu et al., 2021], inspired from M1 + M2 model, as described in (https://arxiv.org/pdf/1406.5298.pdf).

n_input (int) – Number of input genes

n_batch (int (default: 0)) – Number of batches

n_labels (int (default: 0)) – Number of labels

n_hidden (int (default: 128)) – Number of nodes per hidden layer

n_latent (int (default: 10)) – Dimensionality of the latent space

n_layers (int (default: 1)) – Number of hidden layers used for encoder and decoder NNs

n_continuous_cov (int (default: 0)) – Number of continuous covarites

n_cats_per_cov (Iterable[int] | None (default: None)) – Number of categories for each extra categorical covariate

dropout_rate (float (default: 0.1)) – Dropout rate for neural networks

dispersion (Literal['gene', 'gene-batch', 'gene-label', 'gene-cell'] (default: 'gene')) – One of the following 'gene' - dispersion parameter of NB is constant per gene across cells 'gene-batch' - dispersion can differ between different batches 'gene-label' - dispersion can differ between different labels 'gene-cell' - dispersion can differ for every gene in every cell

'gene' - dispersion parameter of NB is constant per gene across cells

'gene-batch' - dispersion can differ between different batches

'gene-label' - dispersion can differ between different labels

'gene-cell' - dispersion can differ for every gene in every cell

log_variational (bool (default: True)) – Log(data+1) prior to encoding for numerical stability. Not normalization.

gene_likelihood (Literal['zinb', 'nb'] (default: 'zinb')) – One of: 'nb' - Negative binomial distribution 'zinb' - Zero-inflated negative binomial distribution

'nb' - Negative binomial distribution

'zinb' - Zero-inflated negative binomial distribution

use_observed_lib_size (bool (default: True)) – If True, use the observed library size for RNA as the scaling factor in the mean of the conditional distribution.

y_prior (Tensor | None (default: None)) – If None, initialized to uniform probability over cell types

labels_groups (Sequence[int] (default: None)) – Label group designations

use_labels_groups (bool (default: False)) – Whether to use the label groups

linear_classifier (bool (default: False)) – If True, uses a single linear layer for classification instead of a multi-layer perceptron.

classifier_parameters (dict | None (default: None)) – Keyword arguments passed into Classifier.

use_batch_norm (Literal['encoder', 'decoder', 'none', 'both'] (default: 'both')) – Whether to use batch norm in layers

use_layer_norm (Literal['encoder', 'decoder', 'none', 'both'] (default: 'none')) – Whether to use layer norm in layers

**vae_kwargs – Keyword args for VAE

loss(tensors, inference_outputs, ...[, ...])

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
SCANVAE.training
```

Example 2 (unknown):
```unknown
SCANVAE.loss()
```

Example 3 (unknown):
```unknown
SupervisedModuleClass
```

Example 4 (unknown):
```unknown
'gene-batch'
```

Example 5 (unknown):
```unknown
'gene-label'
```

Example 6 (unknown):
```unknown
'gene-cell'
```

Example 7 (unknown):
```unknown
'gene-batch'
```

Example 8 (unknown):
```unknown
'gene-label'
```

Example 9 (unknown):
```unknown
'gene-cell'
```

Example 10 (unknown):
```unknown
SCANVAE.training
```

Example 11 (unknown):
```unknown
SCANVAE.loss()
```

---

## scvi.module.VAE — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.VAE.html

**Contents:**
- scvi.module.VAE
- Contents
- scvi.module.VAE#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: EmbeddingModuleMixin, BaseMinifiedModeModuleClass

Variational auto-encoder [Lopez et al., 2018].

n_input (int) – Number of input features.

n_batch (int (default: 0)) – Number of batches. If 0, no batch correction is performed.

n_labels (int (default: 0)) – Number of labels.

n_hidden (int (default: 128)) – Number of nodes per hidden layer. Passed into Encoder and DecoderSCVI.

n_latent (int (default: 10)) – Dimensionality of the latent space.

n_layers (int (default: 1)) – Number of hidden layers. Passed into Encoder and DecoderSCVI.

n_continuous_cov (int (default: 0)) – Number of continuous covariates.

n_cats_per_cov (list[int] | None (default: None)) – A list of integers containing the number of categories for each categorical covariate.

dropout_rate (float (default: 0.1)) – Dropout rate. Passed into Encoder but not DecoderSCVI.

dispersion (Literal['gene', 'gene-batch', 'gene-label', 'gene-cell'] (default: 'gene')) – Flexibility of the dispersion parameter when gene_likelihood is either "nb" or "zinb". One of the following: "gene": parameter is constant per gene across cells. "gene-batch": parameter is constant per gene per batch. "gene-label": parameter is constant per gene per label. "gene-cell": parameter is constant per gene per cell.

Flexibility of the dispersion parameter when gene_likelihood is either "nb" or "zinb". One of the following:

"gene": parameter is constant per gene across cells.

"gene-batch": parameter is constant per gene per batch.

"gene-label": parameter is constant per gene per label.

"gene-cell": parameter is constant per gene per cell.

log_variational (bool (default: True)) – If True, use log1p() on input data before encoding for numerical stability (not normalization).

gene_likelihood (Literal['zinb', 'nb', 'poisson', 'normal'] (default: 'zinb')) – Distribution to use for reconstruction in the generative process. One of the following: "nb": NegativeBinomial. "zinb": ZeroInflatedNegativeBinomial. "poisson": Poisson. "normal": Normal.

Distribution to use for reconstruction in the generative process. One of the following:

"nb": NegativeBinomial.

"zinb": ZeroInflatedNegativeBinomial.

latent_distribution (Literal['normal', 'ln'] (default: 'normal')) – Distribution to use for the latent space. One of the following: "normal": isotropic normal. "ln": logistic normal with normal params N(0, 1).

Distribution to use for the latent space. One of the following:

"normal": isotropic normal.

"ln": logistic normal with normal params N(0, 1).

encode_covariates (bool (default: False)) – If True, covariates are concatenated to gene expression prior to passing through the encoder(s). Else, only gene expression is used.

deeply_inject_covariates (bool (default: True)) – If True and n_layers > 1, covariates are concatenated to the outputs of hidden layers in the encoder(s) (if encoder_covariates is True) and the decoder prior to passing through the next layer.

batch_representation (Literal['one-hot', 'embedding'] (default: 'one-hot')) – EXPERIMENTAL Method for encoding batch information. One of the following: "one-hot": represent batches with one-hot encodings. "embedding": represent batches with continuously-valued embeddings using Embedding. Note that batch representations are only passed into the encoder(s) if encode_covariates is True.

EXPERIMENTAL Method for encoding batch information. One of the following:

"one-hot": represent batches with one-hot encodings.

"embedding": represent batches with continuously-valued embeddings using Embedding.

Note that batch representations are only passed into the encoder(s) if encode_covariates is True.

use_batch_norm (Literal['encoder', 'decoder', 'none', 'both'] (default: 'both')) – Specifies where to use BatchNorm1d in the model. One of the following: "none": don’t use batch norm in either encoder(s) or decoder. "encoder": use batch norm only in the encoder(s). "decoder": use batch norm only in the decoder. "both": use batch norm in both encoder(s) and decoder. Note: if use_layer_norm is also specified, both will be applied (first BatchNorm1d, then LayerNorm).

Specifies where to use BatchNorm1d in the model. One of the following:

"none": don’t use batch norm in either encoder(s) or decoder.

"encoder": use batch norm only in the encoder(s).

"decoder": use batch norm only in the decoder.

"both": use batch norm in both encoder(s) and decoder.

Note: if use_layer_norm is also specified, both will be applied (first BatchNorm1d, then LayerNorm).

use_layer_norm (Literal['encoder', 'decoder', 'none', 'both'] (default: 'none')) – Specifies where to use LayerNorm in the model. One of the following: "none": don’t use layer norm in either encoder(s) or decoder. "encoder": use layer norm only in the encoder(s). "decoder": use layer norm only in the decoder. "both": use layer norm in both encoder(s) and decoder. Note: if use_batch_norm is also specified, both will be applied (first BatchNorm1d, then LayerNorm).

Specifies where to use LayerNorm in the model. One of the following:

"none": don’t use layer norm in either encoder(s) or decoder.

"encoder": use layer norm only in the encoder(s).

"decoder": use layer norm only in the decoder.

"both": use layer norm in both encoder(s) and decoder.

Note: if use_batch_norm is also specified, both will be applied (first BatchNorm1d, then LayerNorm).

use_size_factor_key (bool (default: False)) – If True, use the obs column as defined by the size_factor_key parameter in the model’s setup_anndata method as the scaling factor in the mean of the conditional distribution. Takes priority over use_observed_lib_size.

use_observed_lib_size (bool (default: True)) – If True, use the observed library size for RNA as the scaling factor in the mean of the conditional distribution.

extra_payload_autotune (bool (default: False)) – If True, will return extra matrices in the loss output to be used during autotune

library_log_means (ndarray | None (default: None)) – ndarray of shape (1, n_batch) of means of the log library sizes that parameterize the prior on library size if use_size_factor_key is False and use_observed_lib_size is False.

library_log_vars (ndarray | None (default: None)) – ndarray of shape (1, n_batch) of variances of the log library sizes that parameterize the prior on library size if use_size_factor_key is False and use_observed_lib_size is False.

var_activation (Callable[[Tensor], Tensor] (default: None)) – Callable used to ensure positivity of the variance of the variational distribution. Passed into Encoder. Defaults to exp().

extra_encoder_kwargs (dict | None (default: None)) – Additional keyword arguments passed into Encoder.

extra_decoder_kwargs (dict | None (default: None)) – Additional keyword arguments passed into DecoderSCVI.

batch_embedding_kwargs (dict | None (default: None)) – Keyword arguments passed into Embedding if batch_representation is set to "embedding".

generative(z, library, batch_index[, ...])

Run the generative process.

loss(tensors, inference_outputs, ...[, ...])

marginal_ll(tensors, n_mc_samples[, ...])

Compute the marginal log-likelihood of the data under the model.

sample(tensors[, n_samples, ...])

Generate predictive samples from the posterior predictive distribution.

Run the generative process.

dict[str, Distribution | None]

Compute the marginal log-likelihood of the data under the model.

tensors (dict[str, Tensor]) – Dictionary of tensors passed into VAE.forward.

n_mc_samples (int) – Number of Monte Carlo samples to use for the estimation of the marginal log-likelihood.

return_mean (bool (default: False)) – Whether to return the mean of marginal likelihoods over cells.

n_mc_samples_per_pass (int (default: 1)) – Number of Monte Carlo samples to use per pass. This is useful to avoid memory issues.

Generate predictive samples from the posterior predictive distribution.

The posterior predictive distribution is denoted as \(p(\hat{x} \mid x)\), where \(x\) is the input data and \(\hat{x}\) is the sampled data.

We sample from this distribution by first sampling n_samples times from the posterior distribution \(q(z \mid x)\) for a given observation, and then sampling from the likelihood \(p(\hat{x} \mid z)\) for each of these.

tensors (dict[str, Tensor]) – Dictionary of tensors passed into VAE.forward.

n_samples (int (default: 1)) – Number of Monte Carlo samples to draw from the distribution for each observation.

max_poisson_rate (float (default: 100000000.0)) – The maximum value to which to clip the rate parameter of Poisson. Avoids numerical sampling issues when the parameter is very large due to the variance of the distribution.

generative_kwargs (dict | None (default: None)) – Keyword args for generative() in fwd pass

Tensor on CPU with shape (n_obs, n_vars) if n_samples == 1, else (n_obs, n_vars,).

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
VAE.training
```

Example 2 (unknown):
```unknown
VAE.generative()
```

Example 3 (unknown):
```unknown
VAE.marginal_ll()
```

Example 4 (unknown):
```unknown
VAE.sample()
```

Example 5 (unknown):
```unknown
EmbeddingModuleMixin
```

Example 6 (unknown):
```unknown
BaseMinifiedModeModuleClass
```

Example 7 (unknown):
```unknown
DecoderSCVI
```

Example 8 (unknown):
```unknown
DecoderSCVI
```

Example 9 (unknown):
```unknown
DecoderSCVI
```

Example 10 (unknown):
```unknown
'gene-batch'
```

Example 11 (unknown):
```unknown
'gene-label'
```

Example 12 (unknown):
```unknown
'gene-cell'
```

Example 13 (unknown):
```unknown
gene_likelihood
```

Example 14 (unknown):
```unknown
"gene-batch"
```

Example 15 (unknown):
```unknown
"gene-label"
```

Example 16 (unknown):
```unknown
"gene-cell"
```

Example 17 (unknown):
```unknown
NegativeBinomial
```

Example 18 (unknown):
```unknown
ZeroInflatedNegativeBinomial
```

Example 19 (unknown):
```unknown
n_layers > 1
```

Example 20 (unknown):
```unknown
encoder_covariates
```

Example 21 (unknown):
```unknown
'embedding'
```

Example 22 (unknown):
```unknown
EXPERIMENTAL
```

Example 23 (unknown):
```unknown
"embedding"
```

Example 24 (unknown):
```unknown
encode_covariates
```

Example 25 (unknown):
```unknown
BatchNorm1d
```

Example 26 (unknown):
```unknown
use_layer_norm
```

Example 27 (unknown):
```unknown
BatchNorm1d
```

Example 28 (unknown):
```unknown
use_batch_norm
```

Example 29 (unknown):
```unknown
BatchNorm1d
```

Example 30 (unknown):
```unknown
size_factor_key
```

Example 31 (unknown):
```unknown
setup_anndata
```

Example 32 (unknown):
```unknown
use_observed_lib_size
```

Example 33 (unknown):
```unknown
(1, n_batch)
```

Example 34 (unknown):
```unknown
use_size_factor_key
```

Example 35 (unknown):
```unknown
use_observed_lib_size
```

Example 36 (unknown):
```unknown
(1, n_batch)
```

Example 37 (unknown):
```unknown
use_size_factor_key
```

Example 38 (unknown):
```unknown
use_observed_lib_size
```

Example 39 (unknown):
```unknown
DecoderSCVI
```

Example 40 (unknown):
```unknown
batch_representation
```

Example 41 (unknown):
```unknown
"embedding"
```

Example 42 (unknown):
```unknown
marginal_ll
```

Example 43 (unknown):
```unknown
Distribution
```

Example 44 (unknown):
```unknown
VAE.forward
```

Example 45 (unknown):
```unknown
VAE.forward
```

Example 46 (unknown):
```unknown
100000000.0
```

Example 47 (unknown):
```unknown
generative()
```

Example 48 (unknown):
```unknown
(n_obs, n_vars)
```

Example 49 (unknown):
```unknown
n_samples == 1
```

Example 50 (unknown):
```unknown
(n_obs, n_vars,)
```

Example 51 (unknown):
```unknown
VAE.training
```

Example 52 (unknown):
```unknown
VAE.generative()
```

Example 53 (unknown):
```unknown
VAE.marginal_ll()
```

Example 54 (unknown):
```unknown
VAE.sample()
```

---

## scvi.module.AmortizedLDAPyroModule — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.AmortizedLDAPyroModule.html

**Contents:**
- scvi.module.AmortizedLDAPyroModule
- Contents
- scvi.module.AmortizedLDAPyroModule#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: PyroBaseModuleClass

An amortized implementation of Latent Dirichlet Allocation [Blei et al., 2003].

This module uses auto encoding variational Bayes to optimize the latent variables in the model. In particular, a fully-connected neural network is used as an encoder, which takes in feature counts as input and outputs the parameters of cell topic distribution. To employ the reparametrization trick stably, the Dirichlet priors are approximated by a Logistic-Normal distribution. The input feature counts tensor is a cell by features Bag-of-Words(BoW) representation of the counts. I.e. the model treats each cell’s feature vector as ordered, not as unordered as in a Multinomial distribution.

n_input (int) – Number of input features.

n_topics (int) – Number of topics/topics to model.

n_hidden (int) – Number of nodes in the hidden layer of the encoder.

cell_topic_prior (float | Sequence[float] | None (default: None)) – Prior of cell topic distribution. If None, defaults to 1 / n_topics.

topic_feature_prior (float | Sequence[float] | None (default: None)) – Prior of topic feature distribution. If None, defaults to 1 / n_topics.

get_elbo(x, library, n_obs)

get_topic_distribution(x, n_samples)

Converts x to its inferred topic distribution.

topic_by_feature(n_samples)

Gets a Monte-Carlo estimate of the expectation of the topic by feature matrix.

x (Tensor) – Counts tensor.

library (Tensor) – Library sizes for each cell.

n_obs (int) – Size of full batch. If n_obs < x.shape[0], ELBO is scaled by (n_obs / x.shape[0]).

Converts x to its inferred topic distribution.

x (Tensor) – Counts tensor.

n_samples (int) – Number of samples to take for the Monte-Carlo estimate of the mean.

A x.shape[0] x n_topics tensor containing the normalized topic distribution.

Gets a Monte-Carlo estimate of the expectation of the topic by feature matrix.

Assumes the module has already been trained.

n_samples (int) – Number of samples to take for the Monte-Carlo estimate of the mean.

A n_topics x n_input tensor containing the topic by feature matrix.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
AmortizedLDAPyroModule
```

Example 2 (unknown):
```unknown
AmortizedLDAPyroModule.guide
```

Example 3 (unknown):
```unknown
AmortizedLDAPyroModule.model
```

Example 4 (unknown):
```unknown
AmortizedLDAPyroModule.training
```

Example 5 (unknown):
```unknown
AmortizedLDAPyroModule.get_elbo()
```

Example 6 (unknown):
```unknown
AmortizedLDAPyroModule.get_topic_distribution()
```

Example 7 (unknown):
```unknown
AmortizedLDAPyroModule.topic_by_feature()
```

Example 8 (unknown):
```unknown
PyroBaseModuleClass
```

Example 9 (unknown):
```unknown
get_topic_distribution
```

Example 10 (unknown):
```unknown
topic_by_feature
```

Example 11 (unknown):
```unknown
AmortizedLDAPyroModule
```

Example 12 (unknown):
```unknown
AmortizedLDAPyroModule.guide
```

Example 13 (unknown):
```unknown
AmortizedLDAPyroModule.model
```

Example 14 (unknown):
```unknown
AmortizedLDAPyroModule.training
```

Example 15 (unknown):
```unknown
AmortizedLDAPyroModule.get_elbo()
```

Example 16 (unknown):
```unknown
AmortizedLDAPyroModule.get_topic_distribution()
```

Example 17 (unknown):
```unknown
AmortizedLDAPyroModule.topic_by_feature()
```

---

## scvi.module.base.PyroBaseModuleClass — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html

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

Example 5 (unknown):
```unknown
PyroBaseModuleClass.training
```

Example 6 (unknown):
```unknown
PyroBaseModuleClass.create_predictive()
```

Example 7 (unknown):
```unknown
PyroBaseModuleClass.forward()
```

Example 8 (unknown):
```unknown
PyroBaseModuleClass.on_load()
```

Example 9 (unknown):
```unknown
self.n_obs = None
```

Example 10 (unknown):
```unknown
PyroTrainingPlan
```

Example 11 (unknown):
```unknown
self.on_load
```

Example 12 (unknown):
```unknown
list_obs_plate_vars
```

Example 13 (unknown):
```unknown
create_predictive
```

Example 14 (unknown):
```unknown
posterior_samples
```

Example 15 (unknown):
```unknown
posterior_samples
```

Example 16 (unknown):
```unknown
posterior_samples
```

Example 17 (unknown):
```unknown
posterior_samples
```

Example 18 (unknown):
```unknown
PyroBaseModuleClass
```

Example 19 (unknown):
```unknown
PyroBaseModuleClass.guide
```

Example 20 (unknown):
```unknown
PyroBaseModuleClass.list_obs_plate_vars
```

Example 21 (unknown):
```unknown
PyroBaseModuleClass.model
```

Example 22 (unknown):
```unknown
PyroBaseModuleClass.training
```

Example 23 (unknown):
```unknown
PyroBaseModuleClass.create_predictive()
```

Example 24 (unknown):
```unknown
PyroBaseModuleClass.forward()
```

Example 25 (unknown):
```unknown
PyroBaseModuleClass.on_load()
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

## scvi.module.AutoZIVAE — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.AutoZIVAE.html

**Contents:**
- scvi.module.AutoZIVAE
- Contents
- scvi.module.AutoZIVAE#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Implementation of the AutoZI model [Clivio et al., 2019].

n_input (int) – Number of input genes

alpha_prior (float | None (default: 0.5)) – Float denoting the alpha parameter of the prior Beta distribution of the zero-inflation Bernoulli parameter. Should be between 0 and 1, not included. When set to None, will be set to 1 - beta_prior if beta_prior is not None, otherwise the prior Beta distribution will be learned on an Empirical Bayes fashion.

beta_prior (float | None (default: 0.5)) – Float denoting the beta parameter of the prior Beta distribution of the zero-inflation Bernoulli parameter. Should be between 0 and 1, not included. When set to None, will be set to 1 - alpha_prior if alpha_prior is not None, otherwise the prior Beta distribution will be learned on an Empirical Bayes fashion.

minimal_dropout (float (default: 0.01)) – Float denoting the lower bound of the cell-gene ZI rate in the ZINB component. Must be non-negative. Can be set to 0 but not recommended as this may make the mixture problem ill-defined.

zero_inflation (One of the following) – 'gene' - zero-inflation Bernoulli parameter of AutoZI is constant per gene across cells 'gene-batch' - zero-inflation Bernoulli parameter can differ between different batches 'gene-label' - zero-inflation Bernoulli parameter can differ between different labels 'gene-cell' - zero-inflation Bernoulli parameter can differ for every gene in every cell

'gene' - zero-inflation Bernoulli parameter of AutoZI is constant per gene across cells

'gene-batch' - zero-inflation Bernoulli parameter can differ between different batches

'gene-label' - zero-inflation Bernoulli parameter can differ between different labels

'gene-cell' - zero-inflation Bernoulli parameter can differ for every gene in every cell

See VAE docstring (scvi/models/vae.py) for more parameters. reconstruction_loss should not be specified.

compute_global_kl_divergence()

Compute global KL divergence.

generative(z, library[, batch_index, y, ...])

Run the generative model.

get_alphas_betas([as_numpy])

Get the parameters of the Bernoulli beta prior and posterior distributions.

get_reconstruction_loss(x, px_rate, px_r, ...)

Compute the reconstruction loss.

loss(tensors, inference_outputs, ...[, ...])

rescale_dropout(px_dropout[, eps_log])

Rescale dropout rate.

reshape_bernoulli(bernoulli_params[, ...])

Reshape Bernoulli parameters to match the input tensor.

sample_bernoulli_params([batch_index, y, ...])

Sample Bernoulli parameters from the posterior distribution.

sample_from_beta_distribution(alpha, beta[, ...])

Sample from a beta distribution.

Compute global KL divergence.

Run the generative model.

Get the parameters of the Bernoulli beta prior and posterior distributions.

dict[str, Tensor | ndarray]

Compute the reconstruction loss.

tuple[Tensor, Tensor, Tensor]

Rescale dropout rate.

Reshape Bernoulli parameters to match the input tensor.

Sample Bernoulli parameters from the posterior distribution.

Sample from a beta distribution.

scvi.model.base.EmbeddingMixin

scvi.module.Classifier

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
AutoZIVAE.training
```

Example 2 (unknown):
```unknown
AutoZIVAE.compute_global_kl_divergence()
```

Example 3 (unknown):
```unknown
AutoZIVAE.generative()
```

Example 4 (unknown):
```unknown
AutoZIVAE.get_alphas_betas()
```

Example 5 (unknown):
```unknown
AutoZIVAE.get_reconstruction_loss()
```

Example 6 (unknown):
```unknown
AutoZIVAE.loss()
```

Example 7 (unknown):
```unknown
AutoZIVAE.rescale_dropout()
```

Example 8 (unknown):
```unknown
AutoZIVAE.reshape_bernoulli()
```

Example 9 (unknown):
```unknown
AutoZIVAE.sample_bernoulli_params()
```

Example 10 (unknown):
```unknown
AutoZIVAE.sample_from_beta_distribution()
```

Example 11 (unknown):
```unknown
'gene-batch'
```

Example 12 (unknown):
```unknown
'gene-label'
```

Example 13 (unknown):
```unknown
'gene-cell'
```

Example 14 (unknown):
```unknown
reconstruction_loss
```

Example 15 (unknown):
```unknown
>>> gene_dataset = CortexDataset()
>>> autozivae = AutoZIVAE(
        gene_dataset.nb_genes, alpha_prior=0.5, beta_prior=0.5, minimal_dropout=0.01
    )
```

Example 16 (unknown):
```unknown
>>> gene_dataset = CortexDataset()
>>> autozivae = AutoZIVAE(
        gene_dataset.nb_genes, alpha_prior=0.5, beta_prior=0.5, minimal_dropout=0.01
    )
```

Example 17 (unknown):
```unknown
compute_global_kl_divergence
```

Example 18 (unknown):
```unknown
get_alphas_betas
```

Example 19 (unknown):
```unknown
get_reconstruction_loss
```

Example 20 (unknown):
```unknown
rescale_dropout
```

Example 21 (unknown):
```unknown
reshape_bernoulli
```

Example 22 (unknown):
```unknown
sample_bernoulli_params
```

Example 23 (unknown):
```unknown
sample_from_beta_distribution
```

Example 24 (unknown):
```unknown
AutoZIVAE.training
```

Example 25 (unknown):
```unknown
AutoZIVAE.compute_global_kl_divergence()
```

Example 26 (unknown):
```unknown
AutoZIVAE.generative()
```

Example 27 (unknown):
```unknown
AutoZIVAE.get_alphas_betas()
```

Example 28 (unknown):
```unknown
AutoZIVAE.get_reconstruction_loss()
```

Example 29 (unknown):
```unknown
AutoZIVAE.loss()
```

Example 30 (unknown):
```unknown
AutoZIVAE.rescale_dropout()
```

Example 31 (unknown):
```unknown
AutoZIVAE.reshape_bernoulli()
```

Example 32 (unknown):
```unknown
AutoZIVAE.sample_bernoulli_params()
```

Example 33 (unknown):
```unknown
AutoZIVAE.sample_from_beta_distribution()
```

---

## scvi.module.Classifier — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.Classifier.html

**Contents:**
- scvi.module.Classifier
- Contents
- scvi.module.Classifier#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: Module, SupervisedModuleClass

Basic fully-connected NN classifier.

n_input (int) – Number of input dimensions

n_hidden (int (default: 128)) – Number of nodes in hidden layer(s). If 0, the classifier only consists of a single linear layer.

n_labels (int (default: 5)) – Numput of outputs dimensions

n_layers (int (default: 1)) – Number of hidden layers. If 0, the classifier only consists of a single linear layer.

dropout_rate (float (default: 0.1)) – dropout_rate for nodes

logits (bool (default: False)) – Return logits or not

use_batch_norm (bool (default: True)) – Whether to use batch norm in layers

use_layer_norm (bool (default: False)) – Whether to use layer norm in layers

activation_fn (Module (default: <class 'torch.nn.modules.activation.ReLU'>)) – Valid activation function from torch.nn

**kwargs – Keyword arguments passed into FCLayers.

scvi.module.AutoZIVAE

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
Classifier.training
```

Example 2 (unknown):
```unknown
Classifier.forward()
```

Example 3 (unknown):
```unknown
SupervisedModuleClass
```

Example 4 (python):
```python
<class 'torch.nn.modules.activation.ReLU'>
```

Example 5 (unknown):
```unknown
Classifier.training
```

Example 6 (unknown):
```unknown
Classifier.forward()
```

---

## scvi.module.LDVAE — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.LDVAE.html

**Contents:**
- scvi.module.LDVAE
- Contents
- scvi.module.LDVAE#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Linear-decoded Variational auto-encoder model.

Implementation of [Svensson et al., 2020].

This model uses a linear decoder, directly mapping the latent representation to gene expression levels. It still uses a deep neural network to encode the latent representation.

Compared to standard VAE, this model is less powerful, but can be used to inspect which genes contribute to variation in the dataset. It may also be used for all scVI tasks, like differential expression, batch correction, imputation, etc. However, batch correction may be less powerful as it assumes a linear model.

n_input (int) – Number of input genes

n_batch (int (default: 0)) – Number of batches

n_labels (int (default: 0)) – Number of labels

n_hidden (int (default: 128)) – Number of nodes per hidden layer (for encoder)

n_latent (int (default: 10)) – Dimensionality of the latent space

n_layers_encoder (int (default: 1)) – Number of hidden layers used for encoder NNs

dropout_rate (float (default: 0.1)) – Dropout rate for neural networks

dispersion (str (default: 'gene')) – One of the following 'gene' - dispersion parameter of NB is constant per gene across cells 'gene-batch' - dispersion can differ between different batches 'gene-label' - dispersion can differ between different labels 'gene-cell' - dispersion can differ for every gene in every cell

'gene' - dispersion parameter of NB is constant per gene across cells

'gene-batch' - dispersion can differ between different batches

'gene-label' - dispersion can differ between different labels

'gene-cell' - dispersion can differ for every gene in every cell

log_variational (bool (default: True)) – Log(data+1) prior to encoding for numerical stability. Not normalization.

gene_likelihood (str (default: 'nb')) – One of 'nb' - Negative binomial distribution 'zinb' - Zero-inflated negative binomial distribution 'poisson' - Poisson distribution

'nb' - Negative binomial distribution

'zinb' - Zero-inflated negative binomial distribution

'poisson' - Poisson distribution

use_batch_norm (bool (default: True)) – Bool whether to use batch norm in decoder

bias (bool (default: False)) – Bool whether to have bias term in linear decoder

latent_distribution (str (default: 'normal')) – One of 'normal' - Isotropic normal 'ln' - Logistic normal with normal params N(0, 1)

'normal' - Isotropic normal

'ln' - Logistic normal with normal params N(0, 1)

use_observed_lib_size (bool (default: False)) – Use observed library size for RNA as scaling factor in mean of conditional distribution.

Extract per-gene weights in the linear decoder.

Extract per-gene weights in the linear decoder.

scvi.module.Classifier

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
LDVAE.training
```

Example 2 (unknown):
```unknown
LDVAE.get_loadings()
```

Example 3 (unknown):
```unknown
'gene-batch'
```

Example 4 (unknown):
```unknown
'gene-label'
```

Example 5 (unknown):
```unknown
'gene-cell'
```

Example 6 (unknown):
```unknown
get_loadings
```

Example 7 (unknown):
```unknown
LDVAE.training
```

Example 8 (unknown):
```unknown
LDVAE.get_loadings()
```

---

## scvi.module.MULTIVAE — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.MULTIVAE.html

**Contents:**
- scvi.module.MULTIVAE
- Contents
- scvi.module.MULTIVAE#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: BaseMinifiedModeModuleClass

Variational auto-encoder model for joint paired + unpaired RNA-seq and ATAC-seq data.

n_input_regions (int (default: 0)) – Number of input regions.

n_input_genes (int (default: 0)) – Number of input genes.

n_input_proteins (int (default: 0)) – Number of input proteins

modality_weights (Literal['equal', 'cell', 'universal'] (default: 'equal')) – Weighting scheme across modalities. One of the following: * "equal": Equal weight in each modality * "universal": Learn weights across modalities w_m. * "cell": Learn weights across modalities and cells. w_{m,c}

modality_penalty (Literal['Jeffreys', 'MMD', 'None'] (default: 'Jeffreys')) – Training Penalty across modalities. One of the following: * "Jeffreys": Jeffreys penalty to align modalities * "MMD": MMD penalty to align modalities * "None": No penalty

n_batch (int (default: 0)) – Number of batches, if 0, no batch correction is performed.

gene_likelihood (Literal['zinb', 'nb', 'poisson'] (default: 'zinb')) – The distribution to use for gene expression data. One of the following * 'zinb' - Zero-Inflated Negative Binomial * 'nb' - Negative Binomial * 'poisson' - Poisson

gene_dispersion (Literal['gene', 'gene-batch', 'gene-label', 'gene-cell'] (default: 'gene')) – One of the following: * 'gene' - dispersion parameter of NB is constant per gene across cells * 'gene-batch' - dispersion can differ between different batches * 'gene-label' - dispersion can differ between different labels * 'gene-cell' - dispersion can differ for every gene in every cell

protein_dispersion (str (default: 'protein')) – One of the following: 'protein' - protein_dispersion parameter is constant per protein across cells 'protein-batch' - protein_dispersion can differ between different batches NOT TESTED 'protein-label' - protein_dispersion can differ between different labels NOT TESTED

One of the following:

'protein' - protein_dispersion parameter is constant per protein across cells

'protein-batch' - protein_dispersion can differ between different batches NOT TESTED

'protein-label' - protein_dispersion can differ between different labels NOT TESTED

n_hidden (int (default: None)) – Number of nodes per hidden layer. If None, defaults to square root of number of regions.

n_latent (int (default: None)) – Dimensionality of the latent space. If None, defaults to square root of n_hidden.

n_layers_encoder (int (default: 2)) – Number of hidden layers used for encoder NN.

n_layers_decoder (int (default: 2)) – Number of hidden layers used for decoder NN.

dropout_rate (float (default: 0.1)) – Dropout rate for neural networks

region_factors (bool (default: True)) – Include region-specific factors in the model

use_batch_norm (Literal['encoder', 'decoder', 'none', 'both'] (default: 'none')) – One of the following * 'encoder' - use batch normalization in the encoder only * 'decoder' - use batch normalization in the decoder only * 'none' - do not use batch normalization * 'both' - use batch normalization in both the encoder and decoder

use_layer_norm (Literal['encoder', 'decoder', 'none', 'both'] (default: 'both')) – One of the following * 'encoder' - use layer normalization in the encoder only * 'decoder' - use layer normalization in the decoder only * 'none' - do not use layer normalization * 'both' - use layer normalization in both the encoder and decoder

latent_distribution (Literal['normal', 'ln'] (default: 'normal')) – which latent distribution to use, options are * 'normal' - Normal distribution * 'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

deeply_inject_covariates (bool (default: False)) – Whether to deeply inject covariates into all layers of the decoder. If False, covariates will only be included in the input layer.

encode_covariates (bool (default: False)) – If True, include covariates in the input to the encoder.

use_size_factor_key (bool (default: False)) – Use size_factor AnnDataField defined by the user as scaling factor in mean of conditional RNA distribution.

protein_background_prior_mean (ndarray | None (default: None)) – Array of proteins by batches, the prior initialization for the protein background mean (log scale)

protein_background_prior_scale (ndarray | None (default: None)) – Array of proteins by batches, the prior initialization for the protein background scale (log scale)

protein_dispersion – One of the following 'protein' - protein_dispersion parameter is constant per protein across cells 'protein-batch' - protein_dispersion can differ between different batches NOT TESTED 'protein-label' - protein_dispersion can differ between different labels NOT TESTED

'protein' - protein_dispersion parameter is constant per protein across cells

'protein-batch' - protein_dispersion can differ between different batches NOT TESTED

'protein-label' - protein_dispersion can differ between different labels NOT TESTED

extra_payload_autotune (bool (default: False)) – If True, will return extra matrices in the loss output to be used during autotune

generative(z, qz_m, batch_index[, ...])

Runs the generative model.

get_reconstruction_loss_accessibility(x, p, d)

Computes the reconstruction loss for the accessibility data.

get_reconstruction_loss_expression(x, ...)

Computes the reconstruction loss for the expression data.

inference(x, y, batch_index, cont_covs, ...)

Run the inference model.

loss(tensors, inference_outputs, ...[, ...])

Computes the loss function for the model.

Runs the generative model.

Computes the reconstruction loss for the accessibility data.

Computes the reconstruction loss for the expression data.

Run the inference model.

Computes the loss function for the model.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MULTIVAE.training
```

Example 2 (unknown):
```unknown
MULTIVAE.generative()
```

Example 3 (unknown):
```unknown
MULTIVAE.get_reconstruction_loss_accessibility()
```

Example 4 (unknown):
```unknown
MULTIVAE.get_reconstruction_loss_expression()
```

Example 5 (unknown):
```unknown
MULTIVAE.inference()
```

Example 6 (unknown):
```unknown
MULTIVAE.loss()
```

Example 7 (unknown):
```unknown
BaseMinifiedModeModuleClass
```

Example 8 (unknown):
```unknown
'universal'
```

Example 9 (unknown):
```unknown
"universal"
```

Example 10 (unknown):
```unknown
'gene-batch'
```

Example 11 (unknown):
```unknown
'gene-label'
```

Example 12 (unknown):
```unknown
'gene-cell'
```

Example 13 (unknown):
```unknown
'gene-batch'
```

Example 14 (unknown):
```unknown
'gene-label'
```

Example 15 (unknown):
```unknown
'gene-cell'
```

Example 16 (unknown):
```unknown
'protein-batch'
```

Example 17 (unknown):
```unknown
'protein-label'
```

Example 18 (unknown):
```unknown
'protein-batch'
```

Example 19 (unknown):
```unknown
'protein-label'
```

Example 20 (unknown):
```unknown
get_reconstruction_loss_accessibility
```

Example 21 (unknown):
```unknown
get_reconstruction_loss_expression
```

Example 22 (unknown):
```unknown
MULTIVAE.training
```

Example 23 (unknown):
```unknown
MULTIVAE.generative()
```

Example 24 (unknown):
```unknown
MULTIVAE.get_reconstruction_loss_accessibility()
```

Example 25 (unknown):
```unknown
MULTIVAE.get_reconstruction_loss_expression()
```

Example 26 (unknown):
```unknown
MULTIVAE.inference()
```

Example 27 (unknown):
```unknown
MULTIVAE.loss()
```

---

## scvi.module.base.EmbeddingModuleMixin — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.base.EmbeddingModuleMixin.html

**Contents:**
- scvi.module.base.EmbeddingModuleMixin
- Contents
- scvi.module.base.EmbeddingModuleMixin#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

EXPERIMENTAL Mixin class for initializing and using embeddings in a module.

Dictionary of embeddings.

add_embedding(key, embedding[, overwrite])

Add an embedding to the module.

compute_embedding(key, indices)

Forward pass for an embedding.

Get an embedding from the module.

init_embedding(key, num_embeddings[, ...])

Initialize an embedding in the module.

remove_embedding(key)

Remove an embedding from the module.

Dictionary of embeddings.

Add an embedding to the module.

Forward pass for an embedding.

Get an embedding from the module.

Initialize an embedding in the module.

Remove an embedding from the module.

scvi.module.base.JaxBaseModuleClass

scvi.module.base.LossOutput

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
EmbeddingModuleMixin
```

Example 2 (unknown):
```unknown
EmbeddingModuleMixin.embeddings_dict
```

Example 3 (unknown):
```unknown
EmbeddingModuleMixin.add_embedding()
```

Example 4 (unknown):
```unknown
EmbeddingModuleMixin.compute_embedding()
```

Example 5 (unknown):
```unknown
EmbeddingModuleMixin.get_embedding()
```

Example 6 (unknown):
```unknown
EmbeddingModuleMixin.init_embedding()
```

Example 7 (unknown):
```unknown
EmbeddingModuleMixin.remove_embedding()
```

Example 8 (unknown):
```unknown
EXPERIMENTAL
```

Example 9 (unknown):
```unknown
embeddings_dict
```

Example 10 (unknown):
```unknown
add_embedding
```

Example 11 (unknown):
```unknown
compute_embedding
```

Example 12 (unknown):
```unknown
get_embedding
```

Example 13 (unknown):
```unknown
init_embedding
```

Example 14 (unknown):
```unknown
remove_embedding
```

Example 15 (unknown):
```unknown
EmbeddingModuleMixin
```

Example 16 (unknown):
```unknown
EmbeddingModuleMixin.embeddings_dict
```

Example 17 (unknown):
```unknown
EmbeddingModuleMixin.add_embedding()
```

Example 18 (unknown):
```unknown
EmbeddingModuleMixin.compute_embedding()
```

Example 19 (unknown):
```unknown
EmbeddingModuleMixin.get_embedding()
```

Example 20 (unknown):
```unknown
EmbeddingModuleMixin.init_embedding()
```

Example 21 (unknown):
```unknown
EmbeddingModuleMixin.remove_embedding()
```

---

## scvi.module.base.BaseMinifiedModeModuleClass — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.base.BaseMinifiedModeModuleClass.html

**Contents:**
- scvi.module.base.BaseMinifiedModeModuleClass
- Contents
- scvi.module.base.BaseMinifiedModeModuleClass#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: BaseModuleClass

Abstract base class for scvi-tools modules that can handle minified data.

The type of minified data associated with this module, if applicable.

inference(*args, **kwargs)

Main inference call site.

The type of minified data associated with this module, if applicable.

Main inference call site.

Branches off to regular or cached inference depending on whether we have a minified adata that contains the latent posterior parameters.

scvi.module.base.BaseModuleClass

scvi.module.base.SupervisedModuleClass

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
BaseMinifiedModeModuleClass
```

Example 2 (unknown):
```unknown
BaseMinifiedModeModuleClass.minified_data_type
```

Example 3 (unknown):
```unknown
BaseMinifiedModeModuleClass.training
```

Example 4 (unknown):
```unknown
BaseMinifiedModeModuleClass.inference()
```

Example 5 (unknown):
```unknown
BaseModuleClass
```

Example 6 (unknown):
```unknown
minified_data_type
```

Example 7 (unknown):
```unknown
BaseMinifiedModeModuleClass
```

Example 8 (unknown):
```unknown
BaseMinifiedModeModuleClass.minified_data_type
```

Example 9 (unknown):
```unknown
BaseMinifiedModeModuleClass.training
```

Example 10 (unknown):
```unknown
BaseMinifiedModeModuleClass.inference()
```

---

## scvi.module.VAEC — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.VAEC.html

**Contents:**
- scvi.module.VAEC
- Contents
- scvi.module.VAEC#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: BaseModuleClass

Conditional Variational auto-encoder model.

This is an implementation of the CondSCVI model

n_input (int) – Number of input genes

n_batch (int (default: 0)) – Number of batches. If 0, no batch correction is performed.

n_labels (int (default: 0)) – Number of labels

n_hidden (int (default: 128)) – Number of nodes per hidden layer

n_latent (int (default: 5)) – Dimensionality of the latent space

n_layers (int (default: 2)) – Number of hidden layers used for encoder and decoder NNs

log_variational (bool (default: True)) – Log(data+1) prior to encoding for numerical stability. Not normalization.

ct_weight (ndarray | None (default: None)) – Multiplicative weight for cell type specific latent space.

dropout_rate (float (default: 0.05)) – Dropout rate for the encoder and decoder neural network.

encode_covariates (bool (default: False)) – If True, covariates are concatenated to gene expression prior to passing through the encoder(s). Else, only gene expression is used.

extra_encoder_kwargs (dict | None (default: None)) – Keyword arguments passed into Encoder.

extra_decoder_kwargs (dict | None (default: None)) – Keyword arguments passed into FCLayers.

generative(z, library, y[, batch_index, ...])

Runs the generative model.

inference(x, y[, batch_index, n_samples])

High level inference method.

loss(tensors, inference_outputs, ...[, ...])

sample(tensors[, n_samples])

Generate observation samples from the posterior predictive distribution.

Runs the generative model.

dict[str, Distribution]

High level inference method.

Runs the inference (encoder) model.

dict[str, Tensor | Distribution]

Generate observation samples from the posterior predictive distribution.

The posterior predictive distribution is written as \(p(\hat{x} \mid x)\).

tensors (dict[str, Tensor]) – Tensors dict

n_samples (int (default: 1)) – Number of required samples for each cell

x_new : torch.Tensor tensor with shape (n_cells, n_genes, n_samples)

scvi.module.AmortizedLDAPyroModule

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
VAEC.training
```

Example 2 (unknown):
```unknown
VAEC.generative()
```

Example 3 (unknown):
```unknown
VAEC.inference()
```

Example 4 (unknown):
```unknown
VAEC.loss()
```

Example 5 (unknown):
```unknown
VAEC.sample()
```

Example 6 (unknown):
```unknown
BaseModuleClass
```

Example 7 (unknown):
```unknown
Distribution
```

Example 8 (unknown):
```unknown
Distribution
```

Example 9 (unknown):
```unknown
torch.Tensor
```

Example 10 (unknown):
```unknown
VAEC.training
```

Example 11 (unknown):
```unknown
VAEC.generative()
```

Example 12 (unknown):
```unknown
VAEC.inference()
```

Example 13 (unknown):
```unknown
VAEC.loss()
```

Example 14 (unknown):
```unknown
VAEC.sample()
```

---

## scvi.module.PEAKVAE — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.PEAKVAE.html

**Contents:**
- scvi.module.PEAKVAE
- Contents
- scvi.module.PEAKVAE#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: BaseModuleClass

Variational auto-encoder model for ATAC-seq data.

This is an implementation of the peakVI model descibed in.

n_input_regions (int) – Number of input regions.

n_batch (int (default: 0)) – Number of batches, if 0, no batch correction is performed.

n_hidden (int (default: None)) – Number of nodes per hidden layer. If None, defaults to square root of number of regions.

n_latent (int (default: None)) – Dimensionality of the latent space. If None, defaults to square root of n_hidden.

n_layers_encoder (int (default: 2)) – Number of hidden layers used for encoder NN.

n_layers_decoder (int (default: 2)) – Number of hidden layers used for decoder NN.

dropout_rate (float (default: 0.1)) – Dropout rate for neural networks

model_depth (bool (default: True)) – Model library size factors or not.

region_factors (bool (default: True)) – Include region-specific factors in the model

use_batch_norm (Literal['encoder', 'decoder', 'none', 'both'] (default: 'none')) – One of the following 'encoder' - use batch normalization in the encoder only 'decoder' - use batch normalization in the decoder only 'none' - do not use batch normalization (default) 'both' - use batch normalization in both the encoder and decoder

'encoder' - use batch normalization in the encoder only

'decoder' - use batch normalization in the decoder only

'none' - do not use batch normalization (default)

'both' - use batch normalization in both the encoder and decoder

use_layer_norm (Literal['encoder', 'decoder', 'none', 'both'] (default: 'both')) – One of the following 'encoder' - use layer normalization in the encoder only 'decoder' - use layer normalization in the decoder only 'none' - do not use layer normalization 'both' - use layer normalization in both the encoder and decoder (default)

'encoder' - use layer normalization in the encoder only

'decoder' - use layer normalization in the decoder only

'none' - do not use layer normalization

'both' - use layer normalization in both the encoder and decoder (default)

latent_distribution (Literal['normal', 'ln'] (default: 'normal')) – which latent distribution to use, options are 'normal' - Normal distribution (default) 'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

which latent distribution to use, options are

'normal' - Normal distribution (default)

'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

deeply_inject_covariates (bool (default: False)) – Whether to deeply inject covariates into all layers of the decoder. If False (default), covairates will only be included in the input layer.

encode_covariates (bool (default: False)) – Whether to concatenate covariates to expression in encoder.

extra_encoder_kwargs (dict | None (default: None)) – Extra keyword arguments passed into scvi.nn.Encoder.

extra_decoder_kwargs (dict | None (default: None)) – Extra keyword arguments passed into scvi.nn.Decoder.

generative(z, qz_m, batch_index[, ...])

Runs the generative model.

get_reconstruction_loss(p, d, f, x)

Compute the reconstruction loss.

inference(x, batch_index, cont_covs, cat_covs)

Helper function used in forward pass.

loss(tensors, inference_outputs, ...[, ...])

Runs the generative model.

Compute the reconstruction loss.

Helper function used in forward pass.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
PEAKVAE.training
```

Example 2 (unknown):
```unknown
PEAKVAE.generative()
```

Example 3 (unknown):
```unknown
PEAKVAE.get_reconstruction_loss()
```

Example 4 (unknown):
```unknown
PEAKVAE.inference()
```

Example 5 (unknown):
```unknown
PEAKVAE.loss()
```

Example 6 (unknown):
```unknown
BaseModuleClass
```

Example 7 (unknown):
```unknown
scvi.nn.Encoder
```

Example 8 (unknown):
```unknown
scvi.nn.Decoder
```

Example 9 (unknown):
```unknown
get_reconstruction_loss
```

Example 10 (unknown):
```unknown
PEAKVAE.training
```

Example 11 (unknown):
```unknown
PEAKVAE.generative()
```

Example 12 (unknown):
```unknown
PEAKVAE.get_reconstruction_loss()
```

Example 13 (unknown):
```unknown
PEAKVAE.inference()
```

Example 14 (unknown):
```unknown
PEAKVAE.loss()
```

---

## scvi.module.base.SupervisedModuleClass — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.base.SupervisedModuleClass.html

**Contents:**
- scvi.module.base.SupervisedModuleClass
- Contents
- scvi.module.base.SupervisedModuleClass#
- Methods table#
- Methods#

General purpose supervised classify and loss calculations methods.

classification_loss(labelled_dataset)

classify(x[, batch_index, cont_covs, ...])

Forward pass through the encoder and classifier.

on_load(model, **kwargs)

tuple[Tensor, Tensor, Tensor]

Forward pass through the encoder and classifier.

x (Tensor) – Tensor of shape (n_obs, n_vars).

batch_index (Tensor | None (default: None)) – Tensor of shape (n_obs,) denoting batch indices.

cont_covs (Tensor | None (default: None)) – Tensor of shape (n_obs, n_continuous_covariates).

cat_covs (Tensor | None (default: None)) – Tensor of shape (n_obs, n_categorical_covariates).

use_posterior_mean (bool (default: True)) – Whether to use the posterior mean of the latent distribution for classification.

Tensor of shape (n_obs, n_labels) denoting logit scores per label. Before v1.1, this method by default returned probabilities per label, see #2301 for more details.

scvi.module.base.BaseMinifiedModeModuleClass

scvi.module.base.PyroBaseModuleClass

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
SupervisedModuleClass
```

Example 2 (unknown):
```unknown
SupervisedModuleClass.classification_loss()
```

Example 3 (unknown):
```unknown
SupervisedModuleClass.classify()
```

Example 4 (unknown):
```unknown
SupervisedModuleClass.classify_helper()
```

Example 5 (unknown):
```unknown
SupervisedModuleClass.on_load()
```

Example 6 (unknown):
```unknown
classification_loss
```

Example 7 (unknown):
```unknown
classify_helper
```

Example 8 (unknown):
```unknown
(n_obs, n_vars)
```

Example 9 (unknown):
```unknown
(n_obs, n_continuous_covariates)
```

Example 10 (unknown):
```unknown
(n_obs, n_categorical_covariates)
```

Example 11 (unknown):
```unknown
(n_obs, n_labels)
```

Example 12 (unknown):
```unknown
SupervisedModuleClass
```

Example 13 (unknown):
```unknown
SupervisedModuleClass.classification_loss()
```

Example 14 (unknown):
```unknown
SupervisedModuleClass.classify()
```

Example 15 (unknown):
```unknown
SupervisedModuleClass.classify_helper()
```

Example 16 (unknown):
```unknown
SupervisedModuleClass.on_load()
```

---

## scvi.module.base.auto_move_data — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.base.auto_move_data.html

**Contents:**
- scvi.module.base.auto_move_data
- Contents
- scvi.module.base.auto_move_data#

Decorator for Module methods to move data to correct device.

Input arguments are moved automatically to the correct device. It has no effect if applied to a method of an object that is not an instance of Module and is typically applied to __call__ or forward.

fn (Callable) – A nn.Module method for which the arguments should be moved to the device the parameters are on.

scvi.module.base.LossOutput

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
auto_move_data
```

Example 2 (unknown):
```unknown
auto_move_data
```

---

## scvi.module.MRDeconv — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.module.MRDeconv.html

**Contents:**
- scvi.module.MRDeconv
- Contents
- scvi.module.MRDeconv#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: BaseModuleClass

Model for multi-resolution deconvolution of spatial transriptomics.

n_spots (int) – Number of input spots

n_labels (int) – Number of cell types

n_hidden (int) – Number of neurons in the hidden layers

n_layers (int) – Number of layers used in the encoder networks

n_latent (int) – Number of dimensions used in the latent variables

n_genes (int) – Number of genes used in the decoder

dropout_decoder (float) – Dropout rate for the decoder neural network (same dropout as in CondSCVI decoder)

dropout_amortization (float (default: 0.05)) – Dropout rate for the amortization neural network

decoder_state_dict (OrderedDict) – state_dict from the decoder of the CondSCVI model

px_decoder_state_dict (OrderedDict) – state_dict from the px_decoder of the CondSCVI model

px_r (ndarray) – parameters for the px_r tensor in the CondSCVI model

mean_vprior (ndarray (default: None)) – Mean parameter for each component in the empirical prior over the latent space

var_vprior (ndarray (default: None)) – Diagonal variance parameter for each component in the empirical prior over the latent space

mp_vprior (ndarray (default: None)) – Mixture proportion in cell type sub-clustering of each component in the empirical prior

amortization (Literal['none', 'latent', 'proportion', 'both'] (default: 'both')) – which of the latent variables to amortize inference over (gamma, proportions, both or none)

l1_reg (float (default: 0.0)) – Scalar parameter indicating the strength of L1 regularization on cell type proportions. A value of 50 leads to sparser results.

beta_reg (float (default: 5.0)) – Scalar parameter indicating the strength of the variance penalty for the multiplicative offset in gene expression values (beta parameter). Default is 5 (setting to 0.5 might help if single cell reference and spatial assay are different e.g. UMI vs non-UMI.)

eta_reg (float (default: 0.0001)) – Scalar parameter indicating the strength of the prior for the noise term (eta parameter). Default is 1e-4. (changing value is discouraged.)

extra_encoder_kwargs (dict | None (default: None)) – Extra keyword arguments passed into FCLayers.

extra_decoder_kwargs (dict | None (default: None)) – Extra keyword arguments passed into FCLayers.

generative(x, ind_x[, batch_index, ...])

Build the deconvolution model for every cell in the minibatch.

get_ct_specific_expression([x, ind_x, y])

Returns cell type specific gene expression at the queried spots.

Returns the loadings.

get_proportions([x, keep_noise])

Returns the loadings.

Run the inference model.

loss(tensors, inference_outputs, ...[, ...])

sample(tensors[, n_samples, library_size])

Sample from the posterior.

Build the deconvolution model for every cell in the minibatch.

Returns cell type specific gene expression at the queried spots.

x (Tensor (default: None)) – tensor of data

ind_x (Tensor (default: None)) – tensor of indices

y (int (default: None)) – integer for cell types

Returns the loadings.

Returns the loadings.

Run the inference model.

Sample from the posterior.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
MRDeconv.training
```

Example 2 (unknown):
```unknown
MRDeconv.generative()
```

Example 3 (unknown):
```unknown
MRDeconv.get_ct_specific_expression()
```

Example 4 (unknown):
```unknown
MRDeconv.get_gamma()
```

Example 5 (unknown):
```unknown
MRDeconv.get_proportions()
```

Example 6 (unknown):
```unknown
MRDeconv.inference()
```

Example 7 (unknown):
```unknown
MRDeconv.loss()
```

Example 8 (unknown):
```unknown
MRDeconv.sample()
```

Example 9 (unknown):
```unknown
BaseModuleClass
```

Example 10 (unknown):
```unknown
OrderedDict
```

Example 11 (unknown):
```unknown
OrderedDict
```

Example 12 (unknown):
```unknown
'proportion'
```

Example 13 (unknown):
```unknown
get_ct_specific_expression
```

Example 14 (unknown):
```unknown
get_proportions
```

Example 15 (unknown):
```unknown
MRDeconv.training
```

Example 16 (unknown):
```unknown
MRDeconv.generative()
```

Example 17 (unknown):
```unknown
MRDeconv.get_ct_specific_expression()
```

Example 18 (unknown):
```unknown
MRDeconv.get_gamma()
```

Example 19 (unknown):
```unknown
MRDeconv.get_proportions()
```

Example 20 (unknown):
```unknown
MRDeconv.inference()
```

Example 21 (unknown):
```unknown
MRDeconv.loss()
```

Example 22 (unknown):
```unknown
MRDeconv.sample()
```

---
