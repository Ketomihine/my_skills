# Scvitools-Docs-Truly-Complete - Core Api Distributions

**Pages:** 6

---

## scvi.distributions.JaxNegativeBinomialMeanDisp — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.distributions.JaxNegativeBinomialMeanDisp.html

**Contents:**
- scvi.distributions.JaxNegativeBinomialMeanDisp
- Contents
- scvi.distributions.JaxNegativeBinomialMeanDisp#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Negative binomial parameterized by mean and inverse dispersion.

Returns the shape over which the distribution parameters are batched.

Number of dimensions of individual events.

Returns the shape of a single sample from the distribution without batching.

has_enumerate_support

Mean of the distribution.

reparametrized_params

Variance of the distribution.

The cumulative distribution function of this distribution.

Returns the entropy of the distribution.

enumerate_support([expand])

Returns an array with shape len(support) x batch_shape containing all values in the support.

Returns a new ExpandedDistribution instance with batch dimensions expanded to batch_shape.

expand_by(sample_shape)

Expands a distribution by adding sample_shape to the left side of its batch_shape.

gather_pytree_aux_fields()

gather_pytree_data_fields()

Get arguments of the distribution.

The inverse cumulative distribution function of this distribution.

infer_shapes(*args, **kwargs)

Infers batch_shape and event_shape given shapes of args to __init__().

log_prob(*args, **kwargs)

Evaluates the log probability density for a batch of samples given by value.

Masks a distribution by a boolean or boolean-valued array that is broadcastable to the distributions Distribution.batch_shape .

rsample(key[, sample_shape])

sample(key[, sample_shape])

Returns a sample from the distribution having shape given by sample_shape + batch_shape + event_shape.

sample_with_intermediates(key[, sample_shape])

Same as sample except that any intermediate computations are returned (useful for TransformedDistribution).

set_default_validate_args(value)

shape([sample_shape])

The tensor shape of samples from this distribution.

to_event([reinterpreted_batch_ndims])

Interpret the rightmost reinterpreted_batch_ndims batch dimensions as dependent event dimensions.

tree_unflatten(aux_data, params)

validate_args([strict])

Validate the arguments of the distribution.

Returns the shape over which the distribution parameters are batched.

batch shape of the distribution.

Number of dimensions of individual events. :rtype: int

Returns the shape of a single sample from the distribution without batching.

event shape of the distribution.

The cumulative distribution function of this distribution.

value (Union[Array, ndarray, bool, number, bool, int, float, complex, TypedNdArray]) – samples from this distribution.

Union[Array, ndarray, bool, number, bool, int, float, complex, TypedNdArray]

output of the cumulative distribution function evaluated at value.

Returns the entropy of the distribution.

Union[Array, ndarray, bool, number, bool, int, float, complex, TypedNdArray]

Returns an array with shape len(support) x batch_shape containing all values in the support.

Union[Array, ndarray, bool, number, bool, int, float, complex, TypedNdArray]

Returns a new ExpandedDistribution instance with batch dimensions expanded to batch_shape.

batch_shape (tuple) – batch shape to expand to.

an instance of ExpandedDistribution.

Expands a distribution by adding sample_shape to the left side of its batch_shape. To expand internal dims of self.batch_shape from 1 to something larger, use expand() instead.

sample_shape (tuple) – The size of the iid batch to be drawn from the distribution.

An expanded version of this distribution.

Get arguments of the distribution.

The inverse cumulative distribution function of this distribution.

q (Union[Array, ndarray, bool, number, bool, int, float, complex, TypedNdArray]) – quantile values, should belong to [0, 1].

Union[Array, ndarray, bool, number, bool, int, float, complex, TypedNdArray]

the samples whose cdf values equals to q.

Infers batch_shape and event_shape given shapes of args to __init__().

This assumes distribution shape depends only on the shapes of tensor inputs, not in the data contained in those inputs.

*args – Positional args replacing each input arg with a tuple representing the sizes of each tensor input.

**kwargs – Keywords mapping name of input arg to tuple representing the sizes of each tensor input.

A pair (batch_shape, event_shape) of the shapes of a distribution that would be created with input args of the given shapes.

Evaluates the log probability density for a batch of samples given by value.

value – A batch of samples from the distribution.

an array with shape value.shape[:-self.event_shape]

Masks a distribution by a boolean or boolean-valued array that is broadcastable to the distributions Distribution.batch_shape .

mask (bool or jnp.ndarray) – A boolean or boolean valued array (True includes a site, False excludes a site).

A masked copy of this distribution.

Union[Array, ndarray, bool, number, bool, int, float, complex, TypedNdArray]

Returns a sample from the distribution having shape given by sample_shape + batch_shape + event_shape. Note that when sample_shape is non-empty, leading dimensions (of size sample_shape) of the returned sample will be filled with iid draws from the distribution instance.

key (jax.random.PRNGKey) – the rng_key key to be used for the distribution.

sample_shape (tuple) – the sample shape for the distribution.

an array of shape sample_shape + batch_shape + event_shape

Same as sample except that any intermediate computations are returned (useful for TransformedDistribution).

key (jax.random.PRNGKey) – the rng_key key to be used for the distribution.

sample_shape (tuple) – the sample shape for the distribution.

an array of shape sample_shape + batch_shape + event_shape

The tensor shape of samples from this distribution.

Samples are of shape:

sample_shape (tuple) – the size of the iid batch to be drawn from the distribution.

Interpret the rightmost reinterpreted_batch_ndims batch dimensions as dependent event dimensions.

reinterpreted_batch_ndims (Optional[int] (default: None)) – Number of rightmost batch dims to interpret as event dims.

An instance of Independent distribution.

numpyro.distributions.distribution.Independent

Validate the arguments of the distribution.

strict (bool (default: True)) – Require strict validation, raising an error if the function is called inside jitted code.

scvi.distributions.ZeroInflatedNegativeBinomial

scvi.distributions.BetaBinomial

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
JaxNegativeBinomialMeanDisp
```

Example 2 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.arg_constraints
```

Example 3 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.batch_shape
```

Example 4 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.event_dim
```

Example 5 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.event_shape
```

Example 6 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.has_enumerate_support
```

Example 7 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.has_rsample
```

Example 8 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.inverse_dispersion
```

Example 9 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.is_discrete
```

Example 10 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.mean
```

Example 11 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.pytree_aux_fields
```

Example 12 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.pytree_data_fields
```

Example 13 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.reparametrized_params
```

Example 14 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.support
```

Example 15 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.variance
```

Example 16 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.cdf()
```

Example 17 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.entropy()
```

Example 18 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.enumerate_support()
```

Example 19 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.expand()
```

Example 20 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.expand_by()
```

Example 21 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.gather_pytree_aux_fields()
```

Example 22 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.gather_pytree_data_fields()
```

Example 23 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.get_args()
```

Example 24 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.icdf()
```

Example 25 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.infer_shapes()
```

Example 26 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.log_prob()
```

Example 27 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.mask()
```

Example 28 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.rsample()
```

Example 29 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.sample()
```

Example 30 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.sample_with_intermediates()
```

Example 31 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.set_default_validate_args()
```

Example 32 (python):
```python
JaxNegativeBinomialMeanDisp.shape()
```

Example 33 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.to_event()
```

Example 34 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.tree_flatten()
```

Example 35 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.tree_unflatten()
```

Example 36 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.validate_args()
```

Example 37 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.validate_sample()
```

Example 38 (unknown):
```unknown
arg_constraints
```

Example 39 (unknown):
```unknown
batch_shape
```

Example 40 (unknown):
```unknown
event_shape
```

Example 41 (unknown):
```unknown
has_enumerate_support
```

Example 42 (unknown):
```unknown
has_rsample
```

Example 43 (unknown):
```unknown
inverse_dispersion
```

Example 44 (unknown):
```unknown
is_discrete
```

Example 45 (unknown):
```unknown
pytree_aux_fields
```

Example 46 (unknown):
```unknown
pytree_data_fields
```

Example 47 (unknown):
```unknown
reparametrized_params
```

Example 48 (unknown):
```unknown
enumerate_support
```

Example 49 (unknown):
```unknown
ExpandedDistribution
```

Example 50 (unknown):
```unknown
sample_shape
```

Example 51 (unknown):
```unknown
batch_shape
```

Example 52 (unknown):
```unknown
gather_pytree_aux_fields
```

Example 53 (unknown):
```unknown
gather_pytree_data_fields
```

Example 54 (unknown):
```unknown
infer_shapes
```

Example 55 (unknown):
```unknown
batch_shape
```

Example 56 (unknown):
```unknown
event_shape
```

Example 57 (unknown):
```unknown
Distribution.batch_shape
```

Example 58 (unknown):
```unknown
sample_with_intermediates
```

Example 59 (unknown):
```unknown
set_default_validate_args
```

Example 60 (unknown):
```unknown
tree_flatten
```

Example 61 (unknown):
```unknown
tree_unflatten
```

Example 62 (unknown):
```unknown
validate_args
```

Example 63 (unknown):
```unknown
validate_sample
```

Example 64 (unknown):
```unknown
TypedNdArray
```

Example 65 (unknown):
```unknown
TypedNdArray
```

Example 66 (unknown):
```unknown
TypedNdArray
```

Example 67 (unknown):
```unknown
TypedNdArray
```

Example 68 (unknown):
```unknown
ExpandedDistribution
```

Example 69 (unknown):
```unknown
ExpandedDistribution
```

Example 70 (unknown):
```unknown
sample_shape
```

Example 71 (unknown):
```unknown
batch_shape
```

Example 72 (unknown):
```unknown
self.batch_shape
```

Example 73 (unknown):
```unknown
ExpandedDistribution
```

Example 74 (unknown):
```unknown
TypedNdArray
```

Example 75 (unknown):
```unknown
TypedNdArray
```

Example 76 (unknown):
```unknown
batch_shape
```

Example 77 (unknown):
```unknown
event_shape
```

Example 78 (unknown):
```unknown
(batch_shape, event_shape)
```

Example 79 (unknown):
```unknown
Distribution.batch_shape
```

Example 80 (unknown):
```unknown
MaskedDistribution
```

Example 81 (unknown):
```unknown
TypedNdArray
```

Example 82 (python):
```python
d.shape(sample_shape) == sample_shape + d.batch_shape + d.event_shape
```

Example 83 (python):
```python
d.shape(sample_shape) == sample_shape + d.batch_shape + d.event_shape
```

Example 84 (unknown):
```unknown
JaxNegativeBinomialMeanDisp
```

Example 85 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.arg_constraints
```

Example 86 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.batch_shape
```

Example 87 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.event_dim
```

Example 88 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.event_shape
```

Example 89 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.has_enumerate_support
```

Example 90 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.has_rsample
```

Example 91 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.inverse_dispersion
```

Example 92 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.is_discrete
```

Example 93 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.mean
```

Example 94 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.pytree_aux_fields
```

Example 95 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.pytree_data_fields
```

Example 96 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.reparametrized_params
```

Example 97 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.support
```

Example 98 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.variance
```

Example 99 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.cdf()
```

Example 100 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.entropy()
```

Example 101 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.enumerate_support()
```

Example 102 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.expand()
```

Example 103 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.expand_by()
```

Example 104 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.gather_pytree_aux_fields()
```

Example 105 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.gather_pytree_data_fields()
```

Example 106 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.get_args()
```

Example 107 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.icdf()
```

Example 108 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.infer_shapes()
```

Example 109 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.log_prob()
```

Example 110 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.mask()
```

Example 111 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.rsample()
```

Example 112 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.sample()
```

Example 113 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.sample_with_intermediates()
```

Example 114 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.set_default_validate_args()
```

Example 115 (python):
```python
JaxNegativeBinomialMeanDisp.shape()
```

Example 116 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.to_event()
```

Example 117 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.tree_flatten()
```

Example 118 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.tree_unflatten()
```

Example 119 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.validate_args()
```

Example 120 (unknown):
```unknown
JaxNegativeBinomialMeanDisp.validate_sample()
```

---

## scvi.distributions.NegativeBinomialMixture — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.distributions.NegativeBinomialMixture.html

**Contents:**
- scvi.distributions.NegativeBinomialMixture
- Contents
- scvi.distributions.NegativeBinomialMixture#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Negative binomial mixture distribution.

See NegativeBinomial for further description of parameters.

mu1 (Tensor) – Mean of the component 1 distribution.

mu2 (Tensor) – Mean of the component 2 distribution.

theta1 (Tensor) – Inverse dispersion for component 1.

mixture_logits (Tensor) – Logits scale probability of belonging to component 1.

theta2 (Tensor (default: None)) – Inverse dispersion for component 1. If None, assumed to be equal to theta1.

validate_args (bool (default: False)) – Raise ValueError if arguments do not match constraints

Returns the shape over which parameters are batched.

Returns the shape of a single sample (without batching).

has_enumerate_support

Returns the mean of the distribution.

Returns the mode of the distribution.

Returns the standard deviation of the distribution.

Returns the variance of the distribution.

Returns the cumulative density/mass function evaluated at value.

Returns entropy of distribution, batched over batch_shape.

enumerate_support([expand])

Returns tensor containing all values supported by a discrete distribution.

expand(batch_shape[, _instance])

Returns a new distribution instance (or populates an existing instance provided by a derived class) with batch dimensions expanded to batch_shape.

Returns the inverse cumulative density/mass function evaluated at value.

Returns perplexity of distribution, batched over batch_shape.

rsample([sample_shape])

Generates a sample_shape shaped reparameterized sample or sample_shape shaped batch of reparameterized samples if the distribution parameters are batched.

sample([sample_shape])

Sample from the distribution.

Generates n samples or n batches of samples if the distribution parameters are batched.

set_default_validate_args(value)

Sets whether validation is enabled or disabled.

Returns the shape over which parameters are batched.

Returns the shape of a single sample (without batching).

Returns the mode of the distribution.

Returns the standard deviation of the distribution.

Returns the variance of the distribution.

Returns the cumulative density/mass function evaluated at value.

Returns entropy of distribution, batched over batch_shape.

Tensor of shape batch_shape.

Returns tensor containing all values supported by a discrete distribution. The result will enumerate over dimension 0, so the shape of the result will be (cardinality,) + batch_shape + event_shape (where event_shape = () for univariate distributions).

Note that this enumerates over all batched tensors in lock-step [[0, 0], [1, 1], …]. With expand=False, enumeration happens along dim 0, but with the remaining batch dimensions being singleton dimensions, [[0], [1], ...

To iterate over the full Cartesian product use itertools.product(m.enumerate_support()).

expand (bool) – whether to expand the support over the batch dims to match the distribution’s batch_shape.

Tensor iterating over dimension 0.

Returns a new distribution instance (or populates an existing instance provided by a derived class) with batch dimensions expanded to batch_shape. This method calls expand on the distribution’s parameters. As such, this does not allocate new memory for the expanded distribution instance. Additionally, this does not repeat any args checking or parameter broadcasting in __init__.py, when an instance is first created.

batch_shape (torch.Size) – the desired expanded size.

_instance (default: None) – new instance provided by subclasses that need to override .expand.

New distribution instance with batch dimensions expanded to batch_size.

Returns the inverse cumulative density/mass function evaluated at value.

Returns perplexity of distribution, batched over batch_shape.

Tensor of shape batch_shape.

Generates a sample_shape shaped reparameterized sample or sample_shape shaped batch of reparameterized samples if the distribution parameters are batched.

Sample from the distribution.

Generates n samples or n batches of samples if the distribution parameters are batched.

Sets whether validation is enabled or disabled.

The default behavior mimics Python’s assert statement: validation is on by default, but is disabled if Python is run in optimized mode (via python -O). Validation may be expensive, so you may want to disable it once a model is working.

value (bool) – Whether to enable validation.

scvi.distributions.NegativeBinomial

scvi.distributions.ZeroInflatedNegativeBinomial

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
NegativeBinomialMixture
```

Example 2 (unknown):
```unknown
NegativeBinomialMixture.arg_constraints
```

Example 3 (unknown):
```unknown
NegativeBinomialMixture.batch_shape
```

Example 4 (unknown):
```unknown
NegativeBinomialMixture.event_shape
```

Example 5 (unknown):
```unknown
NegativeBinomialMixture.has_enumerate_support
```

Example 6 (unknown):
```unknown
NegativeBinomialMixture.has_rsample
```

Example 7 (unknown):
```unknown
NegativeBinomialMixture.mean
```

Example 8 (unknown):
```unknown
NegativeBinomialMixture.mixture_probs
```

Example 9 (unknown):
```unknown
NegativeBinomialMixture.mode
```

Example 10 (unknown):
```unknown
NegativeBinomialMixture.stddev
```

Example 11 (unknown):
```unknown
NegativeBinomialMixture.support
```

Example 12 (unknown):
```unknown
NegativeBinomialMixture.variance
```

Example 13 (unknown):
```unknown
NegativeBinomialMixture.cdf()
```

Example 14 (unknown):
```unknown
NegativeBinomialMixture.entropy()
```

Example 15 (unknown):
```unknown
NegativeBinomialMixture.enumerate_support()
```

Example 16 (unknown):
```unknown
NegativeBinomialMixture.expand()
```

Example 17 (unknown):
```unknown
NegativeBinomialMixture.get_normalized()
```

Example 18 (unknown):
```unknown
NegativeBinomialMixture.icdf()
```

Example 19 (unknown):
```unknown
NegativeBinomialMixture.log_prob()
```

Example 20 (unknown):
```unknown
NegativeBinomialMixture.perplexity()
```

Example 21 (unknown):
```unknown
NegativeBinomialMixture.rsample()
```

Example 22 (unknown):
```unknown
NegativeBinomialMixture.sample()
```

Example 23 (unknown):
```unknown
NegativeBinomialMixture.sample_n()
```

Example 24 (unknown):
```unknown
NegativeBinomialMixture.set_default_validate_args()
```

Example 25 (unknown):
```unknown
NegativeBinomial
```

Example 26 (unknown):
```unknown
arg_constraints
```

Example 27 (unknown):
```unknown
batch_shape
```

Example 28 (unknown):
```unknown
event_shape
```

Example 29 (unknown):
```unknown
has_enumerate_support
```

Example 30 (unknown):
```unknown
has_rsample
```

Example 31 (unknown):
```unknown
mixture_probs
```

Example 32 (unknown):
```unknown
enumerate_support
```

Example 33 (unknown):
```unknown
get_normalized
```

Example 34 (unknown):
```unknown
set_default_validate_args
```

Example 35 (unknown):
```unknown
NegativeBinomialMixture
```

Example 36 (unknown):
```unknown
NegativeBinomialMixture.arg_constraints
```

Example 37 (unknown):
```unknown
NegativeBinomialMixture.batch_shape
```

Example 38 (unknown):
```unknown
NegativeBinomialMixture.event_shape
```

Example 39 (unknown):
```unknown
NegativeBinomialMixture.has_enumerate_support
```

Example 40 (unknown):
```unknown
NegativeBinomialMixture.has_rsample
```

Example 41 (unknown):
```unknown
NegativeBinomialMixture.mean
```

Example 42 (unknown):
```unknown
NegativeBinomialMixture.mixture_probs
```

Example 43 (unknown):
```unknown
NegativeBinomialMixture.mode
```

Example 44 (unknown):
```unknown
NegativeBinomialMixture.stddev
```

Example 45 (unknown):
```unknown
NegativeBinomialMixture.support
```

Example 46 (unknown):
```unknown
NegativeBinomialMixture.variance
```

Example 47 (unknown):
```unknown
NegativeBinomialMixture.cdf()
```

Example 48 (unknown):
```unknown
NegativeBinomialMixture.entropy()
```

Example 49 (unknown):
```unknown
NegativeBinomialMixture.enumerate_support()
```

Example 50 (unknown):
```unknown
NegativeBinomialMixture.expand()
```

Example 51 (unknown):
```unknown
NegativeBinomialMixture.get_normalized()
```

Example 52 (unknown):
```unknown
NegativeBinomialMixture.icdf()
```

Example 53 (unknown):
```unknown
NegativeBinomialMixture.log_prob()
```

Example 54 (unknown):
```unknown
NegativeBinomialMixture.perplexity()
```

Example 55 (unknown):
```unknown
NegativeBinomialMixture.rsample()
```

Example 56 (unknown):
```unknown
NegativeBinomialMixture.sample()
```

Example 57 (unknown):
```unknown
NegativeBinomialMixture.sample_n()
```

Example 58 (unknown):
```unknown
NegativeBinomialMixture.set_default_validate_args()
```

---

## scvi.distributions.NegativeBinomial — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.distributions.NegativeBinomial.html

**Contents:**
- scvi.distributions.NegativeBinomial
- Contents
- scvi.distributions.NegativeBinomial#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Negative binomial distribution.

One of the following parameterizations must be provided:

(1), (total_count, probs) where total_count is the number of failures until the experiment is stopped and probs the success probability. (2), (mu, theta) parameterization, which is the one used by scvi-tools. These parameters respectively control the mean and inverse dispersion of the distribution.

In the (mu, theta) parameterization, samples from the negative binomial are generated as follows:

\(w \sim \textrm{Gamma}(\underbrace{\theta}_{\text{shape}}, \underbrace{\theta/\mu}_{\text{rate}})\)

\(x \sim \textrm{Poisson}(w)\)

total_count (Tensor | None (default: None)) – Number of failures until the experiment is stopped.

probs (Tensor | None (default: None)) – The success probability.

mu (Tensor | None (default: None)) – Mean of the distribution.

theta (Tensor | None (default: None)) – Inverse dispersion.

scale (Tensor | None (default: None)) – Normalized mean expression of the distribution.

validate_args (bool (default: False)) – Raise ValueError if arguments do not match constraints

Returns the shape over which parameters are batched.

Returns the shape of a single sample (without batching).

has_enumerate_support

Returns the mean of the distribution.

Returns the mode of the distribution.

Returns the standard deviation of the distribution.

Returns the variance of the distribution.

Returns the cumulative density/mass function evaluated at value.

Returns entropy of distribution, batched over batch_shape.

enumerate_support([expand])

Returns tensor containing all values supported by a discrete distribution.

expand(batch_shape[, _instance])

Returns a new distribution instance (or populates an existing instance provided by a derived class) with batch dimensions expanded to batch_shape.

Returns the inverse cumulative density/mass function evaluated at value.

Returns the log of the probability density/mass function evaluated at value.

Returns perplexity of distribution, batched over batch_shape.

rsample([sample_shape])

Generates a sample_shape shaped reparameterized sample or sample_shape shaped batch of reparameterized samples if the distribution parameters are batched.

sample([sample_shape])

Sample from the distribution.

Generates n samples or n batches of samples if the distribution parameters are batched.

set_default_validate_args(value)

Sets whether validation is enabled or disabled.

Returns the shape over which parameters are batched.

Returns the shape of a single sample (without batching).

Returns the mode of the distribution.

Returns the standard deviation of the distribution.

Returns the cumulative density/mass function evaluated at value.

Returns entropy of distribution, batched over batch_shape.

Tensor of shape batch_shape.

Returns tensor containing all values supported by a discrete distribution. The result will enumerate over dimension 0, so the shape of the result will be (cardinality,) + batch_shape + event_shape (where event_shape = () for univariate distributions).

Note that this enumerates over all batched tensors in lock-step [[0, 0], [1, 1], …]. With expand=False, enumeration happens along dim 0, but with the remaining batch dimensions being singleton dimensions, [[0], [1], ...

To iterate over the full Cartesian product use itertools.product(m.enumerate_support()).

expand (bool) – whether to expand the support over the batch dims to match the distribution’s batch_shape.

Tensor iterating over dimension 0.

Returns a new distribution instance (or populates an existing instance provided by a derived class) with batch dimensions expanded to batch_shape. This method calls expand on the distribution’s parameters. As such, this does not allocate new memory for the expanded distribution instance. Additionally, this does not repeat any args checking or parameter broadcasting in __init__.py, when an instance is first created.

batch_shape (torch.Size) – the desired expanded size.

_instance (default: None) – new instance provided by subclasses that need to override .expand.

New distribution instance with batch dimensions expanded to batch_size.

Returns the inverse cumulative density/mass function evaluated at value.

Returns the log of the probability density/mass function evaluated at value.

Returns perplexity of distribution, batched over batch_shape.

Tensor of shape batch_shape.

Generates a sample_shape shaped reparameterized sample or sample_shape shaped batch of reparameterized samples if the distribution parameters are batched.

Sample from the distribution.

Generates n samples or n batches of samples if the distribution parameters are batched.

Sets whether validation is enabled or disabled.

The default behavior mimics Python’s assert statement: validation is on by default, but is disabled if Python is run in optimized mode (via python -O). Validation may be expensive, so you may want to disable it once a model is working.

value (bool) – Whether to enable validation.

scvi.distributions.Poisson

scvi.distributions.NegativeBinomialMixture

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
NegativeBinomial
```

Example 2 (unknown):
```unknown
NegativeBinomial.arg_constraints
```

Example 3 (unknown):
```unknown
NegativeBinomial.batch_shape
```

Example 4 (unknown):
```unknown
NegativeBinomial.event_shape
```

Example 5 (unknown):
```unknown
NegativeBinomial.has_enumerate_support
```

Example 6 (unknown):
```unknown
NegativeBinomial.has_rsample
```

Example 7 (unknown):
```unknown
NegativeBinomial.mean
```

Example 8 (unknown):
```unknown
NegativeBinomial.mode
```

Example 9 (unknown):
```unknown
NegativeBinomial.stddev
```

Example 10 (unknown):
```unknown
NegativeBinomial.support
```

Example 11 (unknown):
```unknown
NegativeBinomial.variance
```

Example 12 (unknown):
```unknown
NegativeBinomial.cdf()
```

Example 13 (unknown):
```unknown
NegativeBinomial.entropy()
```

Example 14 (unknown):
```unknown
NegativeBinomial.enumerate_support()
```

Example 15 (unknown):
```unknown
NegativeBinomial.expand()
```

Example 16 (unknown):
```unknown
NegativeBinomial.get_normalized()
```

Example 17 (unknown):
```unknown
NegativeBinomial.icdf()
```

Example 18 (unknown):
```unknown
NegativeBinomial.log_prob()
```

Example 19 (unknown):
```unknown
NegativeBinomial.perplexity()
```

Example 20 (unknown):
```unknown
NegativeBinomial.rsample()
```

Example 21 (unknown):
```unknown
NegativeBinomial.sample()
```

Example 22 (unknown):
```unknown
NegativeBinomial.sample_n()
```

Example 23 (unknown):
```unknown
NegativeBinomial.set_default_validate_args()
```

Example 24 (unknown):
```unknown
arg_constraints
```

Example 25 (unknown):
```unknown
batch_shape
```

Example 26 (unknown):
```unknown
event_shape
```

Example 27 (unknown):
```unknown
has_enumerate_support
```

Example 28 (unknown):
```unknown
has_rsample
```

Example 29 (unknown):
```unknown
enumerate_support
```

Example 30 (unknown):
```unknown
get_normalized
```

Example 31 (unknown):
```unknown
set_default_validate_args
```

Example 32 (unknown):
```unknown
NegativeBinomial
```

Example 33 (unknown):
```unknown
NegativeBinomial.arg_constraints
```

Example 34 (unknown):
```unknown
NegativeBinomial.batch_shape
```

Example 35 (unknown):
```unknown
NegativeBinomial.event_shape
```

Example 36 (unknown):
```unknown
NegativeBinomial.has_enumerate_support
```

Example 37 (unknown):
```unknown
NegativeBinomial.has_rsample
```

Example 38 (unknown):
```unknown
NegativeBinomial.mean
```

Example 39 (unknown):
```unknown
NegativeBinomial.mode
```

Example 40 (unknown):
```unknown
NegativeBinomial.stddev
```

Example 41 (unknown):
```unknown
NegativeBinomial.support
```

Example 42 (unknown):
```unknown
NegativeBinomial.variance
```

Example 43 (unknown):
```unknown
NegativeBinomial.cdf()
```

Example 44 (unknown):
```unknown
NegativeBinomial.entropy()
```

Example 45 (unknown):
```unknown
NegativeBinomial.enumerate_support()
```

Example 46 (unknown):
```unknown
NegativeBinomial.expand()
```

Example 47 (unknown):
```unknown
NegativeBinomial.get_normalized()
```

Example 48 (unknown):
```unknown
NegativeBinomial.icdf()
```

Example 49 (unknown):
```unknown
NegativeBinomial.log_prob()
```

Example 50 (unknown):
```unknown
NegativeBinomial.perplexity()
```

Example 51 (unknown):
```unknown
NegativeBinomial.rsample()
```

Example 52 (unknown):
```unknown
NegativeBinomial.sample()
```

Example 53 (unknown):
```unknown
NegativeBinomial.sample_n()
```

Example 54 (unknown):
```unknown
NegativeBinomial.set_default_validate_args()
```

---

## scvi.distributions.Poisson — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.distributions.Poisson.html

**Contents:**
- scvi.distributions.Poisson
- Contents
- scvi.distributions.Poisson#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Poisson distribution.

rate (Tensor) – rate of the Poisson distribution.

validate_args (bool | None (default: None)) – whether to validate input.

scale (Tensor (default: None)) – Normalized mean expression of the distribution. This optional parameter is not used in any computations, but allows to store normalization expression levels.

Returns the shape over which parameters are batched.

Returns the shape of a single sample (without batching).

has_enumerate_support

Returns the mean of the distribution.

Returns the mode of the distribution.

Returns the standard deviation of the distribution.

Returns the variance of the distribution.

Returns the cumulative density/mass function evaluated at value.

Method to compute the entropy using Bregman divergence of the log normalizer.

enumerate_support([expand])

Returns tensor containing all values supported by a discrete distribution.

expand(batch_shape[, _instance])

Returns a new distribution instance (or populates an existing instance provided by a derived class) with batch dimensions expanded to batch_shape.

Returns the inverse cumulative density/mass function evaluated at value.

Returns the log of the probability density/mass function evaluated at value.

Returns perplexity of distribution, batched over batch_shape.

rsample([sample_shape])

Generates a sample_shape shaped reparameterized sample or sample_shape shaped batch of reparameterized samples if the distribution parameters are batched.

sample([sample_shape])

Generates a sample_shape shaped sample or sample_shape shaped batch of samples if the distribution parameters are batched.

Generates n samples or n batches of samples if the distribution parameters are batched.

set_default_validate_args(value)

Sets whether validation is enabled or disabled.

Returns the shape over which parameters are batched.

Returns the shape of a single sample (without batching).

Returns the standard deviation of the distribution.

Returns the cumulative density/mass function evaluated at value.

Method to compute the entropy using Bregman divergence of the log normalizer.

Returns tensor containing all values supported by a discrete distribution. The result will enumerate over dimension 0, so the shape of the result will be (cardinality,) + batch_shape + event_shape (where event_shape = () for univariate distributions).

Note that this enumerates over all batched tensors in lock-step [[0, 0], [1, 1], …]. With expand=False, enumeration happens along dim 0, but with the remaining batch dimensions being singleton dimensions, [[0], [1], ...

To iterate over the full Cartesian product use itertools.product(m.enumerate_support()).

expand (bool) – whether to expand the support over the batch dims to match the distribution’s batch_shape.

Tensor iterating over dimension 0.

Returns a new distribution instance (or populates an existing instance provided by a derived class) with batch dimensions expanded to batch_shape. This method calls expand on the distribution’s parameters. As such, this does not allocate new memory for the expanded distribution instance. Additionally, this does not repeat any args checking or parameter broadcasting in __init__.py, when an instance is first created.

batch_shape (torch.Size) – the desired expanded size.

_instance (default: None) – new instance provided by subclasses that need to override .expand.

New distribution instance with batch dimensions expanded to batch_size.

Returns the inverse cumulative density/mass function evaluated at value.

Returns the log of the probability density/mass function evaluated at value.

Returns perplexity of distribution, batched over batch_shape.

Tensor of shape batch_shape.

Generates a sample_shape shaped reparameterized sample or sample_shape shaped batch of reparameterized samples if the distribution parameters are batched.

Generates a sample_shape shaped sample or sample_shape shaped batch of samples if the distribution parameters are batched.

Generates n samples or n batches of samples if the distribution parameters are batched.

Sets whether validation is enabled or disabled.

The default behavior mimics Python’s assert statement: validation is on by default, but is disabled if Python is run in optimized mode (via python -O). Validation may be expensive, so you may want to disable it once a model is working.

value (bool) – Whether to enable validation.

scvi.dataloaders.TileDBDataModule

scvi.distributions.NegativeBinomial

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
Poisson.arg_constraints
```

Example 2 (unknown):
```unknown
Poisson.batch_shape
```

Example 3 (unknown):
```unknown
Poisson.event_shape
```

Example 4 (unknown):
```unknown
Poisson.has_enumerate_support
```

Example 5 (unknown):
```unknown
Poisson.has_rsample
```

Example 6 (unknown):
```unknown
Poisson.mean
```

Example 7 (unknown):
```unknown
Poisson.mode
```

Example 8 (unknown):
```unknown
Poisson.stddev
```

Example 9 (unknown):
```unknown
Poisson.support
```

Example 10 (unknown):
```unknown
Poisson.variance
```

Example 11 (unknown):
```unknown
Poisson.cdf()
```

Example 12 (unknown):
```unknown
Poisson.entropy()
```

Example 13 (unknown):
```unknown
Poisson.enumerate_support()
```

Example 14 (unknown):
```unknown
Poisson.expand()
```

Example 15 (unknown):
```unknown
Poisson.get_normalized()
```

Example 16 (unknown):
```unknown
Poisson.icdf()
```

Example 17 (unknown):
```unknown
Poisson.log_prob()
```

Example 18 (unknown):
```unknown
Poisson.perplexity()
```

Example 19 (unknown):
```unknown
Poisson.rsample()
```

Example 20 (unknown):
```unknown
Poisson.sample()
```

Example 21 (unknown):
```unknown
Poisson.sample_n()
```

Example 22 (unknown):
```unknown
Poisson.set_default_validate_args()
```

Example 23 (unknown):
```unknown
arg_constraints
```

Example 24 (unknown):
```unknown
batch_shape
```

Example 25 (unknown):
```unknown
event_shape
```

Example 26 (unknown):
```unknown
has_enumerate_support
```

Example 27 (unknown):
```unknown
has_rsample
```

Example 28 (unknown):
```unknown
enumerate_support
```

Example 29 (unknown):
```unknown
get_normalized
```

Example 30 (unknown):
```unknown
set_default_validate_args
```

Example 31 (unknown):
```unknown
Poisson.arg_constraints
```

Example 32 (unknown):
```unknown
Poisson.batch_shape
```

Example 33 (unknown):
```unknown
Poisson.event_shape
```

Example 34 (unknown):
```unknown
Poisson.has_enumerate_support
```

Example 35 (unknown):
```unknown
Poisson.has_rsample
```

Example 36 (unknown):
```unknown
Poisson.mean
```

Example 37 (unknown):
```unknown
Poisson.mode
```

Example 38 (unknown):
```unknown
Poisson.stddev
```

Example 39 (unknown):
```unknown
Poisson.support
```

Example 40 (unknown):
```unknown
Poisson.variance
```

Example 41 (unknown):
```unknown
Poisson.cdf()
```

Example 42 (unknown):
```unknown
Poisson.entropy()
```

Example 43 (unknown):
```unknown
Poisson.enumerate_support()
```

Example 44 (unknown):
```unknown
Poisson.expand()
```

Example 45 (unknown):
```unknown
Poisson.get_normalized()
```

Example 46 (unknown):
```unknown
Poisson.icdf()
```

Example 47 (unknown):
```unknown
Poisson.log_prob()
```

Example 48 (unknown):
```unknown
Poisson.perplexity()
```

Example 49 (unknown):
```unknown
Poisson.rsample()
```

Example 50 (unknown):
```unknown
Poisson.sample()
```

Example 51 (unknown):
```unknown
Poisson.sample_n()
```

Example 52 (unknown):
```unknown
Poisson.set_default_validate_args()
```

---

## scvi.distributions.ZeroInflatedNegativeBinomial — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.distributions.ZeroInflatedNegativeBinomial.html

**Contents:**
- scvi.distributions.ZeroInflatedNegativeBinomial
- Contents
- scvi.distributions.ZeroInflatedNegativeBinomial#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Zero-inflated negative binomial distribution.

One of the following parameterizations must be provided:

(1), (total_count, probs) where total_count is the number of failures until the experiment is stopped and probs the success probability. (2), (mu, theta) parameterization, which is the one used by scvi-tools. These parameters respectively control the mean and inverse dispersion of the distribution.

In the (mu, theta) parameterization, samples from the negative binomial are generated as follows:

\(w \sim \textrm{Gamma}(\underbrace{\theta}_{\text{shape}}, \underbrace{\theta/\mu}_{\text{rate}})\)

\(x \sim \textrm{Poisson}(w)\)

total_count (Tensor | None (default: None)) – Number of failures until the experiment is stopped.

probs (Tensor | None (default: None)) – The success probability.

mu (Tensor | None (default: None)) – Mean of the distribution.

theta (Tensor | None (default: None)) – Inverse dispersion.

zi_logits (Tensor | None (default: None)) – Logits scale of zero inflation probability.

scale (Tensor | None (default: None)) – Normalized mean expression of the distribution.

validate_args (bool (default: False)) – Raise ValueError if arguments do not match constraints

Returns the shape over which parameters are batched.

Returns the shape of a single sample (without batching).

has_enumerate_support

Returns the mean of the distribution.

Returns the mode of the distribution.

Returns the standard deviation of the distribution.

Returns the variance of the distribution.

Returns the cumulative density/mass function evaluated at value.

Returns entropy of distribution, batched over batch_shape.

enumerate_support([expand])

Returns tensor containing all values supported by a discrete distribution.

expand(batch_shape[, _instance])

Returns a new distribution instance (or populates an existing instance provided by a derived class) with batch dimensions expanded to batch_shape.

Returns the inverse cumulative density/mass function evaluated at value.

Returns perplexity of distribution, batched over batch_shape.

rsample([sample_shape])

Generates a sample_shape shaped reparameterized sample or sample_shape shaped batch of reparameterized samples if the distribution parameters are batched.

sample([sample_shape])

Sample from the distribution.

Generates n samples or n batches of samples if the distribution parameters are batched.

set_default_validate_args(value)

Sets whether validation is enabled or disabled.

Returns the shape over which parameters are batched.

Returns the shape of a single sample (without batching).

Returns the mode of the distribution.

Returns the standard deviation of the distribution.

Returns the cumulative density/mass function evaluated at value.

Returns entropy of distribution, batched over batch_shape.

Tensor of shape batch_shape.

Returns tensor containing all values supported by a discrete distribution. The result will enumerate over dimension 0, so the shape of the result will be (cardinality,) + batch_shape + event_shape (where event_shape = () for univariate distributions).

Note that this enumerates over all batched tensors in lock-step [[0, 0], [1, 1], …]. With expand=False, enumeration happens along dim 0, but with the remaining batch dimensions being singleton dimensions, [[0], [1], ...

To iterate over the full Cartesian product use itertools.product(m.enumerate_support()).

expand (bool) – whether to expand the support over the batch dims to match the distribution’s batch_shape.

Tensor iterating over dimension 0.

Returns a new distribution instance (or populates an existing instance provided by a derived class) with batch dimensions expanded to batch_shape. This method calls expand on the distribution’s parameters. As such, this does not allocate new memory for the expanded distribution instance. Additionally, this does not repeat any args checking or parameter broadcasting in __init__.py, when an instance is first created.

batch_shape (torch.Size) – the desired expanded size.

_instance (default: None) – new instance provided by subclasses that need to override .expand.

New distribution instance with batch dimensions expanded to batch_size.

Returns the inverse cumulative density/mass function evaluated at value.

Returns perplexity of distribution, batched over batch_shape.

Tensor of shape batch_shape.

Generates a sample_shape shaped reparameterized sample or sample_shape shaped batch of reparameterized samples if the distribution parameters are batched.

Sample from the distribution.

Generates n samples or n batches of samples if the distribution parameters are batched.

Sets whether validation is enabled or disabled.

The default behavior mimics Python’s assert statement: validation is on by default, but is disabled if Python is run in optimized mode (via python -O). Validation may be expensive, so you may want to disable it once a model is working.

value (bool) – Whether to enable validation.

scvi.distributions.NegativeBinomialMixture

scvi.distributions.JaxNegativeBinomialMeanDisp

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
ZeroInflatedNegativeBinomial
```

Example 2 (unknown):
```unknown
ZeroInflatedNegativeBinomial.arg_constraints
```

Example 3 (unknown):
```unknown
ZeroInflatedNegativeBinomial.batch_shape
```

Example 4 (unknown):
```unknown
ZeroInflatedNegativeBinomial.event_shape
```

Example 5 (unknown):
```unknown
ZeroInflatedNegativeBinomial.has_enumerate_support
```

Example 6 (unknown):
```unknown
ZeroInflatedNegativeBinomial.has_rsample
```

Example 7 (unknown):
```unknown
ZeroInflatedNegativeBinomial.mean
```

Example 8 (unknown):
```unknown
ZeroInflatedNegativeBinomial.mode
```

Example 9 (unknown):
```unknown
ZeroInflatedNegativeBinomial.stddev
```

Example 10 (unknown):
```unknown
ZeroInflatedNegativeBinomial.support
```

Example 11 (unknown):
```unknown
ZeroInflatedNegativeBinomial.variance
```

Example 12 (unknown):
```unknown
ZeroInflatedNegativeBinomial.zi_logits
```

Example 13 (unknown):
```unknown
ZeroInflatedNegativeBinomial.zi_probs
```

Example 14 (unknown):
```unknown
ZeroInflatedNegativeBinomial.cdf()
```

Example 15 (unknown):
```unknown
ZeroInflatedNegativeBinomial.entropy()
```

Example 16 (unknown):
```unknown
ZeroInflatedNegativeBinomial.enumerate_support()
```

Example 17 (unknown):
```unknown
ZeroInflatedNegativeBinomial.expand()
```

Example 18 (unknown):
```unknown
ZeroInflatedNegativeBinomial.get_normalized()
```

Example 19 (unknown):
```unknown
ZeroInflatedNegativeBinomial.icdf()
```

Example 20 (unknown):
```unknown
ZeroInflatedNegativeBinomial.log_prob()
```

Example 21 (unknown):
```unknown
ZeroInflatedNegativeBinomial.perplexity()
```

Example 22 (unknown):
```unknown
ZeroInflatedNegativeBinomial.rsample()
```

Example 23 (unknown):
```unknown
ZeroInflatedNegativeBinomial.sample()
```

Example 24 (unknown):
```unknown
ZeroInflatedNegativeBinomial.sample_n()
```

Example 25 (unknown):
```unknown
ZeroInflatedNegativeBinomial.set_default_validate_args()
```

Example 26 (unknown):
```unknown
arg_constraints
```

Example 27 (unknown):
```unknown
batch_shape
```

Example 28 (unknown):
```unknown
event_shape
```

Example 29 (unknown):
```unknown
has_enumerate_support
```

Example 30 (unknown):
```unknown
has_rsample
```

Example 31 (unknown):
```unknown
enumerate_support
```

Example 32 (unknown):
```unknown
get_normalized
```

Example 33 (unknown):
```unknown
set_default_validate_args
```

Example 34 (unknown):
```unknown
ZeroInflatedNegativeBinomial
```

Example 35 (unknown):
```unknown
ZeroInflatedNegativeBinomial.arg_constraints
```

Example 36 (unknown):
```unknown
ZeroInflatedNegativeBinomial.batch_shape
```

Example 37 (unknown):
```unknown
ZeroInflatedNegativeBinomial.event_shape
```

Example 38 (unknown):
```unknown
ZeroInflatedNegativeBinomial.has_enumerate_support
```

Example 39 (unknown):
```unknown
ZeroInflatedNegativeBinomial.has_rsample
```

Example 40 (unknown):
```unknown
ZeroInflatedNegativeBinomial.mean
```

Example 41 (unknown):
```unknown
ZeroInflatedNegativeBinomial.mode
```

Example 42 (unknown):
```unknown
ZeroInflatedNegativeBinomial.stddev
```

Example 43 (unknown):
```unknown
ZeroInflatedNegativeBinomial.support
```

Example 44 (unknown):
```unknown
ZeroInflatedNegativeBinomial.variance
```

Example 45 (unknown):
```unknown
ZeroInflatedNegativeBinomial.zi_logits
```

Example 46 (unknown):
```unknown
ZeroInflatedNegativeBinomial.zi_probs
```

Example 47 (unknown):
```unknown
ZeroInflatedNegativeBinomial.cdf()
```

Example 48 (unknown):
```unknown
ZeroInflatedNegativeBinomial.entropy()
```

Example 49 (unknown):
```unknown
ZeroInflatedNegativeBinomial.enumerate_support()
```

Example 50 (unknown):
```unknown
ZeroInflatedNegativeBinomial.expand()
```

Example 51 (unknown):
```unknown
ZeroInflatedNegativeBinomial.get_normalized()
```

Example 52 (unknown):
```unknown
ZeroInflatedNegativeBinomial.icdf()
```

Example 53 (unknown):
```unknown
ZeroInflatedNegativeBinomial.log_prob()
```

Example 54 (unknown):
```unknown
ZeroInflatedNegativeBinomial.perplexity()
```

Example 55 (unknown):
```unknown
ZeroInflatedNegativeBinomial.rsample()
```

Example 56 (unknown):
```unknown
ZeroInflatedNegativeBinomial.sample()
```

Example 57 (unknown):
```unknown
ZeroInflatedNegativeBinomial.sample_n()
```

Example 58 (unknown):
```unknown
ZeroInflatedNegativeBinomial.set_default_validate_args()
```

---

## scvi.distributions.BetaBinomial — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.distributions.BetaBinomial.html

**Contents:**
- scvi.distributions.BetaBinomial
- Contents
- scvi.distributions.BetaBinomial#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Beta binomial distribution.

One of the following parameterizations must be provided:

1. (alpha, beta, total_counts) where alpha and beta are the shape parameters of the beta distribution and total_counts is the number of trials.

2. (mu, gamma, total_counts), which is the one used by methylVI. These parameters respectively control the mean and dispersion of the distribution.

In the (mu, gamma) parameterization, samples from the beta-binomial are generated as follows:

\(p_i \sim \textrm{Beta}(\mu, \gamma)\)

\(y_i \sim \textrm{Ber}(p_i)\)

total_count (Tensor) – Number of trials. Must be a non-negative integer.

alpha (Tensor | None (default: None)) – As in BetaBinomial, serves as the first shape parameterization of the beta distribution. Must be greater than 0.

beta (Tensor | None (default: None)) – As in BetaBinomial, serves as the second shape parameterization of the beta distribution. Must be greater than 0.

mu (Tensor | None (default: None)) – Mean of the distribution. Must be within the interval (0, 1).

gamma (Tensor | None (default: None)) – Dispersion. Must be within the interval (0, 1).

validate_args (bool (default: False)) – Raise ValueError if arguments do not match the constraints.

eps (float (default: 1e-08)) – Numerical stability constant. (See Notes)

Under the hood we use BetaBinomial to implement the Beta-Binomial distribution. Thus, when the user specifies a (mu, gamma) parameterization, we must convert to the (alpha, beta) parameterization used by the underlying Pyro distribution class. During this process, numerical stability issues sometimes cause alpha or beta to be equal to (exactly) zero. This is not allowed (alpha and beta must be strictly greater than 0), so we clamp these values to be greater than a small constant eps.

Returns the shape over which parameters are batched.

Number of dimensions of individual events.

Returns the shape of a single sample (without batching).

has_enumerate_support

Returns the mean of the distribution.

Returns the mode of the distribution.

EXPERIMENTAL Switch to the Random Variable DSL for applying transformations to random variables.

Returns the standard deviation of the distribution.

Returns the variance of the distribution.

Returns the cumulative density/mass function evaluated at value.

conjugate_update(other)

EXPERIMENTAL Creates an updated distribution fusing information from another compatible distribution.

Returns entropy of distribution, batched over batch_shape.

enumerate_support([expand])

Returns tensor containing all values supported by a discrete distribution.

expand(batch_shape[, _instance])

Returns a new ExpandedDistribution instance with batch dimensions expanded to batch_shape.

expand_by(sample_shape)

Expands a distribution by adding sample_shape to the left side of its batch_shape.

Force reparameterized or detached sampling on a single distribution instance.

Returns the inverse cumulative density/mass function evaluated at value.

independent([reinterpreted_batch_ndims])

infer_shapes(**arg_shapes)

Infers batch_shape and event_shape given shapes of args to __init__().

Returns the log of the probability density/mass function evaluated at value.

Masks a distribution by a boolean or boolean-valued tensor that is broadcastable to the distributions batch_shape .

Returns perplexity of distribution, batched over batch_shape.

reshape([sample_shape, extra_event_dims])

rsample([sample_shape])

Generates a sample_shape shaped reparameterized sample or sample_shape shaped batch of reparameterized samples if the distribution parameters are batched.

sample([sample_shape])

Generates a sample_shape shaped sample or sample_shape shaped batch of samples if the distribution parameters are batched.

Generates n samples or n batches of samples if the distribution parameters are batched.

score_parts(x, *args, **kwargs)

Computes ingredients for stochastic gradient estimators of ELBO.

set_default_validate_args(value)

Sets whether validation is enabled or disabled.

shape([sample_shape])

The tensor shape of samples from this distribution.

to_event([reinterpreted_batch_ndims])

Reinterprets the n rightmost dimensions of this distributions batch_shape as event dims, adding them to the left side of event_shape.

Returns the shape over which parameters are batched.

Number of dimensions of individual events. :rtype: int

Returns the shape of a single sample (without batching).

Returns the mode of the distribution.

EXPERIMENTAL Switch to the Random Variable DSL for applying transformations to random variables. Supports either chaining operations or arithmetic operator overloading.

A :class: ~pyro.contrib.randomvariable.random_variable.RandomVariable object wrapping this distribution.

Returns the standard deviation of the distribution.

Returns the cumulative density/mass function evaluated at value.

EXPERIMENTAL Creates an updated distribution fusing information from another compatible distribution. This is supported by only a few conjugate distributions.

This should satisfy the equation:

Note this is equivalent to funsor.ops.add on Funsor distributions, but we return a lazy sum (updated, log_normalizer) because PyTorch distributions must be normalized. Thus conjugate_update() should commute with dist_to_funsor() and tensor_to_funsor()

other – A distribution representing p(data|latent) but normalized over latent rather than data. Here latent is a candidate sample from self and data is a ground observation of unrelated type.

a pair (updated,log_normalizer) where updated is an updated distribution of type type(self), and log_normalizer is a Tensor representing the normalization factor.

Returns entropy of distribution, batched over batch_shape.

Tensor of shape batch_shape.

Returns tensor containing all values supported by a discrete distribution. The result will enumerate over dimension 0, so the shape of the result will be (cardinality,) + batch_shape + event_shape (where event_shape = () for univariate distributions).

Note that this enumerates over all batched tensors in lock-step [[0, 0], [1, 1], …]. With expand=False, enumeration happens along dim 0, but with the remaining batch dimensions being singleton dimensions, [[0], [1], ...

To iterate over the full Cartesian product use itertools.product(m.enumerate_support()).

expand (bool) – whether to expand the support over the batch dims to match the distribution’s batch_shape.

Tensor iterating over dimension 0.

Returns a new ExpandedDistribution instance with batch dimensions expanded to batch_shape.

batch_shape (tuple) – batch shape to expand to.

_instance (default: None) – unused argument for compatibility with torch.distributions.Distribution.expand()

an instance of ExpandedDistribution.

Expands a distribution by adding sample_shape to the left side of its batch_shape.

To expand internal dims of self.batch_shape from 1 to something larger, use expand() instead.

sample_shape (torch.Size) – The size of the iid batch to be drawn from the distribution.

An expanded version of this distribution.

Force reparameterized or detached sampling on a single distribution instance. This sets the .has_rsample attribute in-place.

This is useful to instruct inference algorithms to avoid reparameterized gradients for variables that discontinuously determine downstream control flow.

value (bool) – Whether samples will be pathwise differentiable.

Returns the inverse cumulative density/mass function evaluated at value.

Infers batch_shape and event_shape given shapes of args to __init__().

This assumes distribution shape depends only on the shapes of tensor inputs, not in the data contained in those inputs.

**arg_shapes – Keywords mapping name of input arg to torch.Size or tuple representing the sizes of each tensor input.

A pair (batch_shape, event_shape) of the shapes of a distribution that would be created with input args of the given shapes.

Returns the log of the probability density/mass function evaluated at value.

Masks a distribution by a boolean or boolean-valued tensor that is broadcastable to the distributions batch_shape .

mask (bool or torch.Tensor) – A boolean or boolean valued tensor.

A masked copy of this distribution.

Returns perplexity of distribution, batched over batch_shape.

Tensor of shape batch_shape.

Generates a sample_shape shaped reparameterized sample or sample_shape shaped batch of reparameterized samples if the distribution parameters are batched.

Generates a sample_shape shaped sample or sample_shape shaped batch of samples if the distribution parameters are batched.

Generates n samples or n batches of samples if the distribution parameters are batched.

Computes ingredients for stochastic gradient estimators of ELBO.

The default implementation is correct both for non-reparameterized and for fully reparameterized distributions. Partially reparameterized distributions should override this method to compute correct .score_function and .entropy_term parts.

Setting .has_rsample on a distribution instance will determine whether inference engines like SVI use reparameterized samplers or the score function estimator.

x (torch.Tensor) – A single value or batch of values.

A ScoreParts object containing parts of the ELBO estimator.

Sets whether validation is enabled or disabled.

The default behavior mimics Python’s assert statement: validation is on by default, but is disabled if Python is run in optimized mode (via python -O). Validation may be expensive, so you may want to disable it once a model is working.

value (bool) – Whether to enable validation.

The tensor shape of samples from this distribution.

Samples are of shape:

sample_shape (torch.Size) – the size of the iid batch to be drawn from the distribution.

Tensor shape of samples.

Reinterprets the n rightmost dimensions of this distributions batch_shape as event dims, adding them to the left side of event_shape.

reinterpreted_batch_ndims (int) – The number of batch dimensions to reinterpret as event dimensions. May be negative to remove dimensions from an pyro.distributions.torch.Independent . If None, convert all dimensions to event dimensions.

A reshaped version of this distribution.

pyro.distributions.torch.Independent

scvi.distributions.JaxNegativeBinomialMeanDisp

scvi.model.base.BaseModelClass

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
BetaBinomial
```

Example 2 (unknown):
```unknown
BetaBinomial.approx_log_prob_tol
```

Example 3 (unknown):
```unknown
BetaBinomial.arg_constraints
```

Example 4 (unknown):
```unknown
BetaBinomial.batch_shape
```

Example 5 (unknown):
```unknown
BetaBinomial.concentration0
```

Example 6 (unknown):
```unknown
BetaBinomial.concentration1
```

Example 7 (unknown):
```unknown
BetaBinomial.event_dim
```

Example 8 (unknown):
```unknown
BetaBinomial.event_shape
```

Example 9 (unknown):
```unknown
BetaBinomial.has_enumerate_support
```

Example 10 (unknown):
```unknown
BetaBinomial.has_rsample
```

Example 11 (unknown):
```unknown
BetaBinomial.mean
```

Example 12 (unknown):
```unknown
BetaBinomial.mode
```

Example 13 (unknown):
```unknown
BetaBinomial.rv
```

Example 14 (unknown):
```unknown
BetaBinomial.stddev
```

Example 15 (unknown):
```unknown
BetaBinomial.support
```

Example 16 (unknown):
```unknown
BetaBinomial.variance
```

Example 17 (unknown):
```unknown
BetaBinomial.cdf()
```

Example 18 (unknown):
```unknown
BetaBinomial.conjugate_update()
```

Example 19 (unknown):
```unknown
BetaBinomial.entropy()
```

Example 20 (unknown):
```unknown
BetaBinomial.enumerate_support()
```

Example 21 (unknown):
```unknown
BetaBinomial.expand()
```

Example 22 (unknown):
```unknown
BetaBinomial.expand_by()
```

Example 23 (unknown):
```unknown
BetaBinomial.has_rsample_()
```

Example 24 (unknown):
```unknown
BetaBinomial.icdf()
```

Example 25 (unknown):
```unknown
BetaBinomial.independent()
```

Example 26 (unknown):
```unknown
BetaBinomial.infer_shapes()
```

Example 27 (unknown):
```unknown
BetaBinomial.log_prob()
```

Example 28 (unknown):
```unknown
BetaBinomial.mask()
```

Example 29 (unknown):
```unknown
BetaBinomial.perplexity()
```

Example 30 (unknown):
```unknown
BetaBinomial.reshape()
```

Example 31 (unknown):
```unknown
BetaBinomial.rsample()
```

Example 32 (unknown):
```unknown
BetaBinomial.sample()
```

Example 33 (unknown):
```unknown
BetaBinomial.sample_n()
```

Example 34 (unknown):
```unknown
BetaBinomial.score_parts()
```

Example 35 (unknown):
```unknown
BetaBinomial.set_default_validate_args()
```

Example 36 (python):
```python
BetaBinomial.shape()
```

Example 37 (unknown):
```unknown
BetaBinomial.to_event()
```

Example 38 (unknown):
```unknown
total_counts
```

Example 39 (unknown):
```unknown
total_counts
```

Example 40 (unknown):
```unknown
BetaBinomial
```

Example 41 (unknown):
```unknown
BetaBinomial
```

Example 42 (unknown):
```unknown
BetaBinomial
```

Example 43 (unknown):
```unknown
approx_log_prob_tol
```

Example 44 (unknown):
```unknown
arg_constraints
```

Example 45 (unknown):
```unknown
batch_shape
```

Example 46 (unknown):
```unknown
concentration0
```

Example 47 (unknown):
```unknown
concentration1
```

Example 48 (unknown):
```unknown
event_shape
```

Example 49 (unknown):
```unknown
has_enumerate_support
```

Example 50 (unknown):
```unknown
has_rsample
```

Example 51 (unknown):
```unknown
conjugate_update
```

Example 52 (unknown):
```unknown
enumerate_support
```

Example 53 (unknown):
```unknown
ExpandedDistribution
```

Example 54 (unknown):
```unknown
sample_shape
```

Example 55 (unknown):
```unknown
batch_shape
```

Example 56 (unknown):
```unknown
has_rsample_
```

Example 57 (unknown):
```unknown
independent
```

Example 58 (unknown):
```unknown
infer_shapes
```

Example 59 (unknown):
```unknown
batch_shape
```

Example 60 (unknown):
```unknown
event_shape
```

Example 61 (unknown):
```unknown
batch_shape
```

Example 62 (unknown):
```unknown
score_parts
```

Example 63 (unknown):
```unknown
set_default_validate_args
```

Example 64 (unknown):
```unknown
batch_shape
```

Example 65 (unknown):
```unknown
event_shape
```

Example 66 (unknown):
```unknown
# This should be equivalent to an Exponential distribution.
Uniform(0, 1).rv.log().neg().dist

# These two distributions Y1, Y2 should be the same
X = Uniform(0, 1).rv
Y1 = X.mul(4).pow(0.5).sub(1).abs().neg().dist
Y2 = (-abs((4*X)**(0.5) - 1)).dist
```

Example 67 (unknown):
```unknown
# This should be equivalent to an Exponential distribution.
Uniform(0, 1).rv.log().neg().dist

# These two distributions Y1, Y2 should be the same
X = Uniform(0, 1).rv
Y1 = X.mul(4).pow(0.5).sub(1).abs().neg().dist
Y2 = (-abs((4*X)**(0.5) - 1)).dist
```

Example 68 (unknown):
```unknown
fg, log_normalizer = f.conjugate_update(g)
assert f.log_prob(x) + g.log_prob(x) == fg.log_prob(x) + log_normalizer
```

Example 69 (unknown):
```unknown
fg, log_normalizer = f.conjugate_update(g)
assert f.log_prob(x) + g.log_prob(x) == fg.log_prob(x) + log_normalizer
```

Example 70 (unknown):
```unknown
funsor.ops.add
```

Example 71 (unknown):
```unknown
(updated, log_normalizer)
```

Example 72 (unknown):
```unknown
conjugate_update()
```

Example 73 (unknown):
```unknown
dist_to_funsor()
```

Example 74 (unknown):
```unknown
tensor_to_funsor()
```

Example 75 (unknown):
```unknown
dist_to_funsor(f) + dist_to_funsor(g)
  == dist_to_funsor(fg) + tensor_to_funsor(log_normalizer)
```

Example 76 (unknown):
```unknown
dist_to_funsor(f) + dist_to_funsor(g)
  == dist_to_funsor(fg) + tensor_to_funsor(log_normalizer)
```

Example 77 (unknown):
```unknown
p(data|latent)
```

Example 78 (unknown):
```unknown
(updated,log_normalizer)
```

Example 79 (unknown):
```unknown
log_normalizer
```

Example 80 (unknown):
```unknown
ExpandedDistribution
```

Example 81 (unknown):
```unknown
torch.distributions.Distribution.expand()
```

Example 82 (unknown):
```unknown
ExpandedDistribution
```

Example 83 (unknown):
```unknown
sample_shape
```

Example 84 (unknown):
```unknown
batch_shape
```

Example 85 (unknown):
```unknown
self.batch_shape
```

Example 86 (unknown):
```unknown
ExpandedDistribution
```

Example 87 (unknown):
```unknown
.has_rsample
```

Example 88 (unknown):
```unknown
batch_shape
```

Example 89 (unknown):
```unknown
event_shape
```

Example 90 (unknown):
```unknown
(batch_shape, event_shape)
```

Example 91 (unknown):
```unknown
batch_shape
```

Example 92 (unknown):
```unknown
MaskedDistribution
```

Example 93 (unknown):
```unknown
.has_rsample
```

Example 94 (python):
```python
d.shape(sample_shape) == sample_shape + d.batch_shape + d.event_shape
```

Example 95 (python):
```python
d.shape(sample_shape) == sample_shape + d.batch_shape + d.event_shape
```

Example 96 (unknown):
```unknown
batch_shape
```

Example 97 (unknown):
```unknown
event_shape
```

Example 98 (unknown):
```unknown
>>> [d1.batch_shape, d1.event_shape]
[torch.Size([2, 3]), torch.Size([4, 5])]
>>> d2 = d1.to_event(1)
>>> [d2.batch_shape, d2.event_shape]
[torch.Size([2]), torch.Size([3, 4, 5])]
>>> d3 = d1.to_event(2)
>>> [d3.batch_shape, d3.event_shape]
[torch.Size([]), torch.Size([2, 3, 4, 5])]
```

Example 99 (unknown):
```unknown
>>> [d1.batch_shape, d1.event_shape]
[torch.Size([2, 3]), torch.Size([4, 5])]
>>> d2 = d1.to_event(1)
>>> [d2.batch_shape, d2.event_shape]
[torch.Size([2]), torch.Size([3, 4, 5])]
>>> d3 = d1.to_event(2)
>>> [d3.batch_shape, d3.event_shape]
[torch.Size([]), torch.Size([2, 3, 4, 5])]
```

Example 100 (unknown):
```unknown
pyro.distributions.torch.Independent
```

Example 101 (unknown):
```unknown
pyro.distributions.torch.Independent
```

Example 102 (unknown):
```unknown
BetaBinomial
```

Example 103 (unknown):
```unknown
BetaBinomial.approx_log_prob_tol
```

Example 104 (unknown):
```unknown
BetaBinomial.arg_constraints
```

Example 105 (unknown):
```unknown
BetaBinomial.batch_shape
```

Example 106 (unknown):
```unknown
BetaBinomial.concentration0
```

Example 107 (unknown):
```unknown
BetaBinomial.concentration1
```

Example 108 (unknown):
```unknown
BetaBinomial.event_dim
```

Example 109 (unknown):
```unknown
BetaBinomial.event_shape
```

Example 110 (unknown):
```unknown
BetaBinomial.has_enumerate_support
```

Example 111 (unknown):
```unknown
BetaBinomial.has_rsample
```

Example 112 (unknown):
```unknown
BetaBinomial.mean
```

Example 113 (unknown):
```unknown
BetaBinomial.mode
```

Example 114 (unknown):
```unknown
BetaBinomial.rv
```

Example 115 (unknown):
```unknown
BetaBinomial.stddev
```

Example 116 (unknown):
```unknown
BetaBinomial.support
```

Example 117 (unknown):
```unknown
BetaBinomial.variance
```

Example 118 (unknown):
```unknown
BetaBinomial.cdf()
```

Example 119 (unknown):
```unknown
BetaBinomial.conjugate_update()
```

Example 120 (unknown):
```unknown
BetaBinomial.entropy()
```

Example 121 (unknown):
```unknown
BetaBinomial.enumerate_support()
```

Example 122 (unknown):
```unknown
BetaBinomial.expand()
```

Example 123 (unknown):
```unknown
BetaBinomial.expand_by()
```

Example 124 (unknown):
```unknown
BetaBinomial.has_rsample_()
```

Example 125 (unknown):
```unknown
BetaBinomial.icdf()
```

Example 126 (unknown):
```unknown
BetaBinomial.independent()
```

Example 127 (unknown):
```unknown
BetaBinomial.infer_shapes()
```

Example 128 (unknown):
```unknown
BetaBinomial.log_prob()
```

Example 129 (unknown):
```unknown
BetaBinomial.mask()
```

Example 130 (unknown):
```unknown
BetaBinomial.perplexity()
```

Example 131 (unknown):
```unknown
BetaBinomial.reshape()
```

Example 132 (unknown):
```unknown
BetaBinomial.rsample()
```

Example 133 (unknown):
```unknown
BetaBinomial.sample()
```

Example 134 (unknown):
```unknown
BetaBinomial.sample_n()
```

Example 135 (unknown):
```unknown
BetaBinomial.score_parts()
```

Example 136 (unknown):
```unknown
BetaBinomial.set_default_validate_args()
```

Example 137 (python):
```python
BetaBinomial.shape()
```

Example 138 (unknown):
```unknown
BetaBinomial.to_event()
```

---
