# Scvitools-Docs-Truly-Complete - Core Api Neural Networks

**Pages:** 8

---

## scvi.nn.DecoderSCVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.nn.DecoderSCVI.html

**Contents:**
- scvi.nn.DecoderSCVI
- Contents
- scvi.nn.DecoderSCVI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Decodes data from latent space of n_input dimensions into n_output dimensions.

Uses a fully-connected neural network of n_hidden layers.

n_input (int) – The dimensionality of the input (latent space)

n_output (int) – The dimensionality of the output (data space)

n_cat_list (Iterable[int] (default: None)) – A list containing the number of categories for each category of interest. Each category will be included using a one-hot encoding

n_layers (int (default: 1)) – The number of fully-connected hidden layers

n_hidden (int (default: 128)) – The number of nodes per hidden layer

dropout_rate – Dropout rate to apply to each of the hidden layers

inject_covariates (bool (default: True)) – Whether to inject covariates in each layer, or just the first (default).

use_batch_norm (bool (default: False)) – Whether to use batch norm in layers

use_layer_norm (bool (default: False)) – Whether to use layer norm in layers

scale_activation (Literal['softmax', 'softplus'] (default: 'softmax')) – Activation layer to use for px_scale_decoder

**kwargs – Keyword args for FCLayers.

forward(dispersion, z, library, *cat_list)

The forward computation for a single sample.

The forward computation for a single sample.

Decodes the data from the latent space using the decoder network

Returns parameters for the ZINB distribution of expression

If dispersion != 'gene-cell' then value for that param will be None

dispersion (str) – One of the following 'gene' - dispersion parameter of NB is constant per gene across cells 'gene-batch' - dispersion can differ between different batches 'gene-label' - dispersion can differ between different labels 'gene-cell' - dispersion can differ for every gene in every cell

'gene' - dispersion parameter of NB is constant per gene across cells

'gene-batch' - dispersion can differ between different batches

'gene-label' - dispersion can differ between different labels

'gene-cell' - dispersion can differ for every gene in every cell

z (Tensor) – tensor with shape (n_input,)

library_size – library size

cat_list (int) – list of category membership(s) for this sample

4-tuple of torch.Tensor parameters for the ZINB distribution of expression

scvi.nn.LinearDecoderSCVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
DecoderSCVI
```

Example 2 (unknown):
```unknown
DecoderSCVI.training
```

Example 3 (unknown):
```unknown
DecoderSCVI.forward()
```

Example 4 (unknown):
```unknown
dispersion != 'gene-cell'
```

Example 5 (unknown):
```unknown
'gene-batch'
```

Example 6 (unknown):
```unknown
'gene-label'
```

Example 7 (unknown):
```unknown
'gene-cell'
```

Example 8 (unknown):
```unknown
torch.Tensor
```

Example 9 (unknown):
```unknown
DecoderSCVI
```

Example 10 (unknown):
```unknown
DecoderSCVI.training
```

Example 11 (unknown):
```unknown
DecoderSCVI.forward()
```

---

## scvi.nn.LinearDecoderSCVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.nn.LinearDecoderSCVI.html

**Contents:**
- scvi.nn.LinearDecoderSCVI
- Contents
- scvi.nn.LinearDecoderSCVI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Linear decoder for scVI.

forward(dispersion, z, library, *cat_list)

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
LinearDecoderSCVI
```

Example 2 (unknown):
```unknown
LinearDecoderSCVI.training
```

Example 3 (unknown):
```unknown
LinearDecoderSCVI.forward()
```

Example 4 (unknown):
```unknown
LinearDecoderSCVI
```

Example 5 (unknown):
```unknown
LinearDecoderSCVI.training
```

Example 6 (unknown):
```unknown
LinearDecoderSCVI.forward()
```

---

## scvi.nn.EncoderTOTALVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.nn.EncoderTOTALVI.html

**Contents:**
- scvi.nn.EncoderTOTALVI
- Contents
- scvi.nn.EncoderTOTALVI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Encodes data of n_input dimensions into a latent space of n_output dimensions.

Uses a fully-connected neural network of n_hidden layers.

n_input (int) – The dimensionality of the input (data space)

n_output (int) – The dimensionality of the output (latent space)

n_cat_list (Iterable[int] (default: None)) – A list containing the number of categories for each category of interest. Each category will be included using a one-hot encoding

n_layers (int (default: 2)) – The number of fully-connected hidden layers

n_hidden (int (default: 256)) – The number of nodes per hidden layer

dropout_rate (float (default: 0.1)) – Dropout rate to apply to each of the hidden layers

distribution (str (default: 'ln')) – Distribution of the latent space, one of 'normal' - Normal distribution 'ln' - Logistic normal

Distribution of the latent space, one of

'normal' - Normal distribution

'ln' - Logistic normal

use_batch_norm (bool (default: True)) – Whether to use batch norm in layers

use_layer_norm (bool (default: False)) – Whether to use layer norm

forward(data, *cat_list)

The forward computation for a single sample.

reparameterize_transformation(mu, var)

Reparameterization trick to sample from a normal distribution.

The forward computation for a single sample.

Encodes the data into latent space using the encoder network

Generates a mean \( q_m \) and variance \( q_v \)

Samples a new value from an i.i.d. latent distribution

The dictionary latent contains the samples of the latent variables, while untran_latent contains the untransformed versions of these latent variables. For example, the library size is log normally distributed, so untran_latent["l"] gives the normal sample that was later exponentiated to become latent["l"]. The logistic normal distribution is equivalent to applying softmax to a normal sample.

data (Tensor) – tensor with shape (n_input,)

cat_list (int) – list of category membership(s) for this sample

6-tuple. First 4 of torch.Tensor, next 2 are dict of torch.Tensor tensors of shape (n_latent,) for mean and var, and sample

Reparameterization trick to sample from a normal distribution.

scvi.nn.DecoderTOTALVI

scvi.train.AdversarialTrainingPlan

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
EncoderTOTALVI
```

Example 2 (unknown):
```unknown
EncoderTOTALVI.training
```

Example 3 (unknown):
```unknown
EncoderTOTALVI.forward()
```

Example 4 (unknown):
```unknown
EncoderTOTALVI.reparameterize_transformation()
```

Example 5 (unknown):
```unknown
reparameterize_transformation
```

Example 6 (unknown):
```unknown
untran_latent
```

Example 7 (unknown):
```unknown
untran_latent["l"]
```

Example 8 (unknown):
```unknown
latent["l"]
```

Example 9 (unknown):
```unknown
torch.Tensor
```

Example 10 (unknown):
```unknown
torch.Tensor
```

Example 11 (unknown):
```unknown
(n_latent,)
```

Example 12 (unknown):
```unknown
EncoderTOTALVI
```

Example 13 (unknown):
```unknown
EncoderTOTALVI.training
```

Example 14 (unknown):
```unknown
EncoderTOTALVI.forward()
```

Example 15 (unknown):
```unknown
EncoderTOTALVI.reparameterize_transformation()
```

---

## scvi.nn.FCLayers — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.nn.FCLayers.html

**Contents:**
- scvi.nn.FCLayers
- Contents
- scvi.nn.FCLayers#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

A helper class to build fully-connected layers for a neural network.

n_in (int) – The dimensionality of the input

n_out (int) – The dimensionality of the output

n_cat_list (Iterable[int] (default: None)) – A list containing, for each category of interest, the number of categories. Each category will be included using a one-hot encoding.

n_cont (int (default: 0)) – The dimensionality of the continuous covariates

n_layers (int (default: 1)) – The number of fully-connected hidden layers

n_hidden (int (default: 128)) – The number of nodes per hidden layer

dropout_rate (float (default: 0.1)) – Dropout rate to apply to each of the hidden layers

use_batch_norm (bool (default: True)) – Whether to have BatchNorm layers or not

use_layer_norm (bool (default: False)) – Whether to have LayerNorm layers or not

use_activation (bool (default: True)) – Whether to have layer activation or not

bias (bool (default: True)) – Whether to learn bias in linear layers or not

inject_covariates (bool (default: True)) – Whether to inject covariates in each layer, or just the first (default).

activation_fn (Module (default: <class 'torch.nn.modules.activation.ReLU'>)) – Which activation function to use

forward(x, *cat_list[, cont])

Forward computation on x.

inject_into_layer(layer_num)

Helper to determine if covariates should be injected.

set_online_update_hooks([hook_first_layer])

Set online update hooks.

Forward computation on x.

x (Tensor) – tensor of values with shape (n_in,)

cat_list (int) – list of category membership(s) for this sample

cont (Tensor | None (default: None)) – tensor of continuous covariates with shape (n_cont,)

torch.Tensor tensor of shape (n_out,)

Helper to determine if covariates should be injected.

Set online update hooks.

scvi.module.base.auto_move_data

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
FCLayers.training
```

Example 2 (unknown):
```unknown
FCLayers.forward()
```

Example 3 (unknown):
```unknown
FCLayers.inject_into_layer()
```

Example 4 (unknown):
```unknown
FCLayers.set_online_update_hooks()
```

Example 5 (python):
```python
<class 'torch.nn.modules.activation.ReLU'>
```

Example 6 (unknown):
```unknown
inject_into_layer
```

Example 7 (unknown):
```unknown
set_online_update_hooks
```

Example 8 (unknown):
```unknown
torch.Tensor
```

Example 9 (unknown):
```unknown
FCLayers.training
```

Example 10 (unknown):
```unknown
FCLayers.forward()
```

Example 11 (unknown):
```unknown
FCLayers.inject_into_layer()
```

Example 12 (unknown):
```unknown
FCLayers.set_online_update_hooks()
```

---

## scvi.nn.Encoder — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.nn.Encoder.html

**Contents:**
- scvi.nn.Encoder
- Contents
- scvi.nn.Encoder#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Encode data of n_input dimensions into a latent space of n_output dimensions.

Uses a fully-connected neural network of n_hidden layers.

n_input (int) – The dimensionality of the input (data space)

n_output (int) – The dimensionality of the output (latent space)

n_cat_list (Iterable[int] (default: None)) – A list containing the number of categories for each category of interest. Each category will be included using a one-hot encoding

n_layers (int (default: 1)) – The number of fully-connected hidden layers

n_hidden (int (default: 128)) – The number of nodes per hidden layer

dropout_rate (float (default: 0.1)) – Dropout rate to apply to each of the hidden layers

distribution (str (default: 'normal')) – Distribution of z

var_eps (float (default: 0.0001)) – Minimum value for the variance; used for numerical stability

var_activation (Callable | None (default: None)) – Callable used to ensure positivity of the variance. Defaults to torch.exp().

return_dist (bool (default: False)) – Return directly the distribution of z instead of its parameters.

**kwargs – Keyword args for FCLayers

forward(x, *cat_list)

The forward computation for a single sample.

The forward computation for a single sample.

Encodes the data into latent space using the encoder network

Generates a mean \( q_m \) and variance \( q_v \)

Samples a new value from an i.i.d. multivariate normal \( \sim Ne(q_m, \mathbf{I}q_v) \)

x (Tensor) – tensor with shape (n_input,)

cat_list (int) – list of category membership(s) for this sample

3-tuple of torch.Tensor tensors of shape (n_latent,) for mean and var, and sample

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
Encoder.training
```

Example 2 (unknown):
```unknown
Encoder.forward()
```

Example 3 (unknown):
```unknown
torch.exp()
```

Example 4 (unknown):
```unknown
torch.Tensor
```

Example 5 (unknown):
```unknown
(n_latent,)
```

Example 6 (unknown):
```unknown
Encoder.training
```

Example 7 (unknown):
```unknown
Encoder.forward()
```

---

## scvi.nn.DecoderTOTALVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.nn.DecoderTOTALVI.html

**Contents:**
- scvi.nn.DecoderTOTALVI
- Contents
- scvi.nn.DecoderTOTALVI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Decodes data from latent space of n_input dimensions n_output dimensions.

Uses a linear decoder.

n_input (int) – The dimensionality of the input (latent space)

n_output_genes (int) – The dimensionality of the output (gene space)

n_output_proteins (int) – The dimensionality of the output (protein space)

n_cat_list (Iterable[int] (default: None)) – A list containing the number of categories for each category of interest. Each category will be included using a one-hot encoding

use_batch_norm (float (default: True)) – Whether to use batch norm in layers

use_layer_norm (float (default: False)) – Whether to use layer norm in layers

scale_activation (Literal['softmax', 'softplus'] (default: 'softmax')) – Activation layer to use for px_scale_decoder

forward(z, library_gene, *cat_list)

The forward computation for a single sample.

The forward computation for a single sample.

Decodes the data from the latent space using the decoder network

Returns local parameters for the ZINB distribution for genes

Returns local parameters for the Mixture NB distribution for proteins

We use the dictionary px_ to contain the parameters of the ZINB/NB for genes. The rate refers to the mean of the NB, dropout refers to Bernoulli mixing parameters. scale refers to the quanity upon which differential expression is performed. For genes, this can be viewed as the mean of the underlying gamma distribution.

We use the dictionary py_ to contain the parameters of the Mixture NB distribution for proteins. rate_fore refers to foreground mean, while rate_back refers to background mean. scale refers to foreground mean adjusted for background probability and scaled to reside in simplex. back_alpha and back_beta are the posterior parameters for rate_back. fore_scale is the scaling factor that enforces rate_fore > rate_back.

z (Tensor) – tensor with shape (n_input,)

library_gene (Tensor) – library size

cat_list (int) – list of category membership(s) for this sample

3-tuple (first 2-tuple dict, last torch.Tensor) parameters for the ZINB distribution of expression

scvi.nn.EncoderTOTALVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
DecoderTOTALVI
```

Example 2 (unknown):
```unknown
DecoderTOTALVI.training
```

Example 3 (unknown):
```unknown
DecoderTOTALVI.forward()
```

Example 4 (unknown):
```unknown
torch.Tensor
```

Example 5 (unknown):
```unknown
DecoderTOTALVI
```

Example 6 (unknown):
```unknown
DecoderTOTALVI.training
```

Example 7 (unknown):
```unknown
DecoderTOTALVI.forward()
```

---

## scvi.nn.Decoder — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.nn.Decoder.html

**Contents:**
- scvi.nn.Decoder
- Contents
- scvi.nn.Decoder#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Decodes data from latent space to data space.

n_input dimensions to n_output dimensions using a fully-connected neural network of n_hidden layers. Output is the mean and variance of a multivariate Gaussian

n_input (int) – The dimensionality of the input (latent space)

n_output (int) – The dimensionality of the output (data space)

n_cat_list (Iterable[int] (default: None)) – A list containing the number of categories for each category of interest. Each category will be included using a one-hot encoding

n_layers (int (default: 1)) – The number of fully-connected hidden layers

n_hidden (int (default: 128)) – The number of nodes per hidden layer

dropout_rate – Dropout rate to apply to each of the hidden layers

kwargs – Keyword args for FCLayers

forward(x, *cat_list)

The forward computation for a single sample.

The forward computation for a single sample.

Decodes the data from the latent space using the decoder network

Returns tensors for the mean and variance of a multivariate distribution

x (Tensor) – tensor with shape (n_input,)

cat_list (int) – list of category membership(s) for this sample

2-tuple of torch.Tensor Mean and variance tensors of shape (n_output,)

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
Decoder.training
```

Example 2 (unknown):
```unknown
Decoder.forward()
```

Example 3 (unknown):
```unknown
torch.Tensor
```

Example 4 (unknown):
```unknown
(n_output,)
```

Example 5 (unknown):
```unknown
Decoder.training
```

Example 6 (unknown):
```unknown
Decoder.forward()
```

---

## scvi.nn.Embedding — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.nn.Embedding.html

**Contents:**
- scvi.nn.Embedding
- Contents
- scvi.nn.Embedding#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

EXPERIMENTAL Embedding layer with utility methods for extending.

extend(embedding, init[, freeze_prev])

Factory class method for extending an existing Embedding.

Factory class method for extending an existing Embedding.

Initializes new embeddings with random values or copies from the original embedding.

embedding (Embedding) – Embedding layer to extend. Not modified in-place as a new instance is returned.

init (int | list[int]) – If an int, specifies the number of new random embeddings to initialize with normal_(). If a list[int], initializes len(init) new embeddings with the values of the given indices in the original embedding.

freeze_prev (bool (default: True)) – If True, gradients for the original embeddings are set to zero.

New Embedding instance with num_embeddings increased by the specified init and with gradients frozen for the first embedding.num_embeddings entries if freeze_prev is True.

scvi.nn.LinearDecoderSCVI

scvi.nn.DecoderTOTALVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
Embedding.num_embeddings
```

Example 2 (unknown):
```unknown
Embedding.embedding_dim
```

Example 3 (unknown):
```unknown
Embedding.padding_idx
```

Example 4 (unknown):
```unknown
Embedding.max_norm
```

Example 5 (unknown):
```unknown
Embedding.norm_type
```

Example 6 (unknown):
```unknown
Embedding.scale_grad_by_freq
```

Example 7 (unknown):
```unknown
Embedding.weight
```

Example 8 (unknown):
```unknown
Embedding.freeze
```

Example 9 (unknown):
```unknown
Embedding.sparse
```

Example 10 (unknown):
```unknown
Embedding.training
```

Example 11 (unknown):
```unknown
Embedding.extend()
```

Example 12 (unknown):
```unknown
EXPERIMENTAL
```

Example 13 (unknown):
```unknown
num_embeddings
```

Example 14 (unknown):
```unknown
embedding_dim
```

Example 15 (unknown):
```unknown
padding_idx
```

Example 16 (unknown):
```unknown
scale_grad_by_freq
```

Example 17 (unknown):
```unknown
num_embeddings
```

Example 18 (unknown):
```unknown
embedding.num_embeddings
```

Example 19 (unknown):
```unknown
freeze_prev
```

Example 20 (unknown):
```unknown
Embedding.num_embeddings
```

Example 21 (unknown):
```unknown
Embedding.embedding_dim
```

Example 22 (unknown):
```unknown
Embedding.padding_idx
```

Example 23 (unknown):
```unknown
Embedding.max_norm
```

Example 24 (unknown):
```unknown
Embedding.norm_type
```

Example 25 (unknown):
```unknown
Embedding.scale_grad_by_freq
```

Example 26 (unknown):
```unknown
Embedding.weight
```

Example 27 (unknown):
```unknown
Embedding.freeze
```

Example 28 (unknown):
```unknown
Embedding.sparse
```

Example 29 (unknown):
```unknown
Embedding.training
```

Example 30 (unknown):
```unknown
Embedding.extend()
```

---
