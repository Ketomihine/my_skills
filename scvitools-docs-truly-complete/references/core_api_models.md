# Scvitools-Docs-Truly-Complete - Core Api Models

**Pages:** 25

---

## scvi.model.AUTOZI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.AUTOZI.html

**Contents:**
- scvi.model.AUTOZI
- Contents
- scvi.model.AUTOZI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Automatic identification of zero-inflated genes [Clivio et al., 2019].

adata (AnnData) – AnnData object that has been registered via setup_anndata().

n_hidden (int (default: 128)) – Number of nodes per hidden layer

n_latent (int (default: 10)) – Dimensionality of the latent space

n_layers (int (default: 1)) – Number of hidden layers used for encoder NN

dropout_rate (float (default: 0.1)) – Dropout rate for neural networks

dispersion (Literal['gene', 'gene-batch', 'gene-label', 'gene-cell'] (default: 'gene')) – One of the following: 'gene' - dispersion parameter of NB is constant per gene across cells 'gene-batch' - dispersion can differ between different batches 'gene-label' - dispersion can differ between different labels 'gene-cell' - dispersion can differ for every gene in every cell

One of the following:

'gene' - dispersion parameter of NB is constant per gene across cells

'gene-batch' - dispersion can differ between different batches

'gene-label' - dispersion can differ between different labels

'gene-cell' - dispersion can differ for every gene in every cell

latent_distribution (Literal['normal', 'ln'] (default: 'normal')) – One of the following: 'normal' - Normal distribution 'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

One of the following:

'normal' - Normal distribution

'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

alpha_prior (float | None (default: 0.5)) – Float denoting the alpha parameter of the prior Beta distribution of the zero-inflation Bernoulli parameter. Should be between 0 and 1, not included. When set to None, will be set to 1 - beta_prior if beta_prior is not None, otherwise the prior Beta distribution will be learned on an Empirical Bayes fashion.

beta_prior (float | None (default: 0.5)) – Float denoting the beta parameter of the prior Beta distribution of the zero-inflation Bernoulli parameter. Should be between 0 and 1, not included. When set to None, will be set to 1 - alpha_prior if alpha_prior is not None, otherwise the prior Beta distribution will be learned on an Empirical Bayes fashion.

minimal_dropout (float (default: 0.01)) – Float denoting the lower bound of the cell-gene ZI rate in the ZINB component. Must be non-negative. Can be set to 0 but not recommended as this may make the mixture problem ill-defined.

zero_inflation (str (default: 'gene')) – One of the following: 'gene' - zero-inflation Bernoulli parameter of AutoZI is constant per gene across cells 'gene-batch' - zero-inflation Bernoulli parameter can differ between different batches 'gene-label' - zero-inflation Bernoulli parameter can differ between different labels 'gene-cell' - zero-inflation Bernoulli parameter can differ for every gene in every cell

One of the following:

'gene' - zero-inflation Bernoulli parameter of AutoZI is constant per gene across cells

'gene-batch' - zero-inflation Bernoulli parameter can differ between different batches

'gene-label' - zero-inflation Bernoulli parameter can differ between different labels

'gene-cell' - zero-inflation Bernoulli parameter can differ for every gene in every cell

use_observed_lib_size (bool (default: True)) – Use observed library size for RNA as scaling factor in mean of conditional distribution

**model_kwargs – Keyword args for AutoZIVAE

See further usage examples in the following tutorials:

Identification of zero-inflated genes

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

differential_expression([adata, groupby, ...])

A unified method for differential expression analysis.

get_alphas_betas([as_numpy])

Return parameters of Bernoulli Beta distributions in a dictionary.

get_anndata_manager(adata[, required])

Retrieves the AnnDataManager for a given AnnData object.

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

Return the marginal LL for the data.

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

load_registry(dir_path[, prefix])

Return the full registry saved with the model.

posterior_predictive_sample([adata, ...])

Generate predictive samples from the posterior predictive distribution.

register_manager(adata_manager)

Registers an AnnDataManager instance with this model class.

save(dir_path[, prefix, overwrite, ...])

Save the state of the model.

setup_anndata(adata[, batch_key, ...])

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

Return parameters of Bernoulli Beta distributions in a dictionary.

dict[str, Tensor | ndarray]

Retrieves the AnnDataManager for a given AnnData object.

Requires self.id has been set. Checks for an AnnDataManager specific to this model instance.

adata (AnnData | MuData) – AnnData object to find manager instance for.

required (bool (default: False)) – If True, errors on missing manager. Otherwise, returns None when manager is missing.

AnnDataManager | None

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

Return the marginal LL for the data.

The computation here is a biased estimator of the marginal log likelihood of the data. Note, this is not the negative log likelihood, higher is better.

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

n_mc_samples (int (default: 1000)) – Number of Monte Carlo samples to use for marginal LL estimation.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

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

Return the full registry saved with the model.

dir_path (str) – Path to saved outputs.

prefix (str | None (default: None)) – Prefix of saved file names.

The full registry saved with the model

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

batch_key (str | None (default: None)) – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

labels_key (str | None (default: None)) – key in adata.obs for label information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_labels’]. If None, assigns the same label to all the data.

layer (str | None (default: None)) – if not None, uses this as the key in adata.layers for raw count data.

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

Example 1 (python):
```python
AUTOZI.adata
```

Example 2 (python):
```python
AUTOZI.adata_manager
```

Example 3 (unknown):
```unknown
AUTOZI.device
```

Example 4 (unknown):
```unknown
AUTOZI.get_normalized_function_name
```

Example 5 (unknown):
```unknown
AUTOZI.history
```

Example 6 (unknown):
```unknown
AUTOZI.is_trained
```

Example 7 (unknown):
```unknown
AUTOZI.registry
```

Example 8 (unknown):
```unknown
AUTOZI.summary_string
```

Example 9 (unknown):
```unknown
AUTOZI.test_indices
```

Example 10 (unknown):
```unknown
AUTOZI.train_indices
```

Example 11 (unknown):
```unknown
AUTOZI.validation_indices
```

Example 12 (unknown):
```unknown
AUTOZI.convert_legacy_save()
```

Example 13 (unknown):
```unknown
AUTOZI.data_registry()
```

Example 14 (unknown):
```unknown
AUTOZI.deregister_manager()
```

Example 15 (unknown):
```unknown
AUTOZI.differential_expression()
```

Example 16 (unknown):
```unknown
AUTOZI.get_alphas_betas()
```

Example 17 (unknown):
```unknown
AUTOZI.get_anndata_manager()
```

Example 18 (unknown):
```unknown
AUTOZI.get_elbo()
```

Example 19 (unknown):
```unknown
AUTOZI.get_feature_correlation_matrix()
```

Example 20 (unknown):
```unknown
AUTOZI.get_from_registry()
```

Example 21 (unknown):
```unknown
AUTOZI.get_importance_weights()
```

Example 22 (unknown):
```unknown
AUTOZI.get_latent_library_size()
```

Example 23 (unknown):
```unknown
AUTOZI.get_latent_representation()
```

Example 24 (unknown):
```unknown
AUTOZI.get_likelihood_parameters()
```

Example 25 (unknown):
```unknown
AUTOZI.get_marginal_ll()
```

Example 26 (unknown):
```unknown
AUTOZI.get_normalized_expression()
```

Example 27 (unknown):
```unknown
AUTOZI.get_reconstruction_error()
```

Example 28 (unknown):
```unknown
AUTOZI.get_setup_arg()
```

Example 29 (unknown):
```unknown
AUTOZI.get_state_registry()
```

Example 30 (unknown):
```unknown
AUTOZI.get_var_names()
```

Example 31 (unknown):
```unknown
AUTOZI.load()
```

Example 32 (unknown):
```unknown
AUTOZI.load_registry()
```

Example 33 (unknown):
```unknown
AUTOZI.posterior_predictive_sample()
```

Example 34 (unknown):
```unknown
AUTOZI.register_manager()
```

Example 35 (unknown):
```unknown
AUTOZI.save()
```

Example 36 (unknown):
```unknown
AUTOZI.setup_anndata()
```

Example 37 (unknown):
```unknown
AUTOZI.to_device()
```

Example 38 (unknown):
```unknown
AUTOZI.train()
```

Example 39 (unknown):
```unknown
AUTOZI.transfer_fields()
```

Example 40 (unknown):
```unknown
AUTOZI.update_setup_method_args()
```

Example 41 (unknown):
```unknown
AUTOZI.view_anndata_setup()
```

Example 42 (unknown):
```unknown
AUTOZI.view_registry()
```

Example 43 (unknown):
```unknown
AUTOZI.view_setup_args()
```

Example 44 (unknown):
```unknown
AUTOZI.view_setup_method_args()
```

Example 45 (unknown):
```unknown
setup_anndata()
```

Example 46 (unknown):
```unknown
'gene-batch'
```

Example 47 (unknown):
```unknown
'gene-label'
```

Example 48 (unknown):
```unknown
'gene-cell'
```

Example 49 (unknown):
```unknown
'gene-batch'
```

Example 50 (unknown):
```unknown
'gene-label'
```

Example 51 (unknown):
```unknown
'gene-cell'
```

Example 52 (unknown):
```unknown
'gene-batch'
```

Example 53 (unknown):
```unknown
'gene-label'
```

Example 54 (unknown):
```unknown
'gene-cell'
```

Example 55 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.AUTOZI.setup_anndata(adata, batch_key="batch")
>>> vae = scvi.model.AUTOZI(adata)
>>> vae.train(n_epochs=400)
```

Example 56 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.AUTOZI.setup_anndata(adata, batch_key="batch")
>>> vae = scvi.model.AUTOZI(adata)
>>> vae.train(n_epochs=400)
```

Example 57 (python):
```python
adata_manager
```

Example 58 (unknown):
```unknown
get_normalized_function_name
```

Example 59 (unknown):
```unknown
summary_string
```

Example 60 (unknown):
```unknown
test_indices
```

Example 61 (unknown):
```unknown
train_indices
```

Example 62 (unknown):
```unknown
validation_indices
```

Example 63 (unknown):
```unknown
convert_legacy_save
```

Example 64 (unknown):
```unknown
data_registry
```

Example 65 (unknown):
```unknown
deregister_manager
```

Example 66 (unknown):
```unknown
AnnDataManager
```

Example 67 (unknown):
```unknown
differential_expression
```

Example 68 (unknown):
```unknown
get_alphas_betas
```

Example 69 (unknown):
```unknown
get_anndata_manager
```

Example 70 (unknown):
```unknown
AnnDataManager
```

Example 71 (unknown):
```unknown
get_feature_correlation_matrix
```

Example 72 (unknown):
```unknown
get_from_registry
```

Example 73 (unknown):
```unknown
get_importance_weights
```

Example 74 (unknown):
```unknown
get_latent_library_size
```

Example 75 (unknown):
```unknown
get_latent_representation
```

Example 76 (unknown):
```unknown
get_likelihood_parameters
```

Example 77 (unknown):
```unknown
get_marginal_ll
```

Example 78 (unknown):
```unknown
get_normalized_expression
```

Example 79 (unknown):
```unknown
get_reconstruction_error
```

Example 80 (unknown):
```unknown
get_setup_arg
```

Example 81 (unknown):
```unknown
get_state_registry
```

Example 82 (unknown):
```unknown
get_var_names
```

Example 83 (unknown):
```unknown
load_registry
```

Example 84 (unknown):
```unknown
posterior_predictive_sample
```

Example 85 (unknown):
```unknown
register_manager
```

Example 86 (unknown):
```unknown
AnnDataManager
```

Example 87 (unknown):
```unknown
setup_anndata
```

Example 88 (unknown):
```unknown
transfer_fields
```

Example 89 (unknown):
```unknown
update_setup_method_args
```

Example 90 (unknown):
```unknown
view_anndata_setup
```

Example 91 (unknown):
```unknown
view_registry
```

Example 92 (unknown):
```unknown
view_setup_args
```

Example 93 (unknown):
```unknown
view_setup_method_args
```

Example 94 (unknown):
```unknown
output_dir_path
```

Example 95 (unknown):
```unknown
self.data_registry
```

Example 96 (unknown):
```unknown
AnnDataManager
```

Example 97 (unknown):
```unknown
AnnDataManager
```

Example 98 (unknown):
```unknown
pandas.DataFrame.query()
```

Example 99 (unknown):
```unknown
setup_anndata
```

Example 100 (unknown):
```unknown
'importance'
```

Example 101 (unknown):
```unknown
filter_outlier_cells()
```

Example 102 (unknown):
```unknown
get_importance_weights()
```

Example 103 (unknown):
```unknown
scvi.model.base.DifferentialComputation.get_bayes_factors()
```

Example 104 (unknown):
```unknown
AnnDataManager
```

Example 105 (unknown):
```unknown
AnnDataManager
```

Example 106 (unknown):
```unknown
AnnDataManager
```

Example 107 (unknown):
```unknown
scvi.settings.batch_size
```

Example 108 (unknown):
```unknown
self._validate_anndata
```

Example 109 (unknown):
```unknown
Distribution
```

Example 110 (unknown):
```unknown
Distribution
```

Example 111 (unknown):
```unknown
return_dist
```

Example 112 (unknown):
```unknown
scvi.settings.batch_size
```

Example 113 (unknown):
```unknown
(n_obs, n_latent)
```

Example 114 (unknown):
```unknown
return_dist
```

Example 115 (unknown):
```unknown
(n_obs, n_latent)
```

Example 116 (unknown):
```unknown
'importance'
```

Example 117 (unknown):
```unknown
get_importance_weights()
```

Example 118 (unknown):
```unknown
scvi.settings.batch_size
```

Example 119 (unknown):
```unknown
LightningDataModule
```

Example 120 (unknown):
```unknown
EXPERIMENTAL
```

Example 121 (unknown):
```unknown
LightningDataModule
```

Example 122 (unknown):
```unknown
DataSplitter
```

Example 123 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 124 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 125 (unknown):
```unknown
scvi.settings.batch_size
```

Example 126 (unknown):
```unknown
BaseModelClass._make_data_loader
```

Example 127 (unknown):
```unknown
(n_obs, n_vars)
```

Example 128 (unknown):
```unknown
n_samples == 1
```

Example 129 (unknown):
```unknown
(n_obs, n_vars, n_samples)
```

Example 130 (unknown):
```unknown
AnnDataManager
```

Example 131 (unknown):
```unknown
AnnDataManager
```

Example 132 (unknown):
```unknown
setup_anndata()
```

Example 133 (unknown):
```unknown
AnnDataManager
```

Example 134 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 135 (unknown):
```unknown
AnnDataManager
```

Example 136 (unknown):
```unknown
AnnDataManager
```

Example 137 (unknown):
```unknown
LightningDataModule
```

Example 138 (unknown):
```unknown
EXPERIMENTAL
```

Example 139 (unknown):
```unknown
LightningDataModule
```

Example 140 (unknown):
```unknown
DataSplitter
```

Example 141 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 142 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 143 (unknown):
```unknown
get_max_epochs_heuristic()
```

Example 144 (unknown):
```unknown
DataSplitter
```

Example 145 (unknown):
```unknown
1 - train_size
```

Example 146 (unknown):
```unknown
train_size + validation_size < 1
```

Example 147 (unknown):
```unknown
DataSplitter
```

Example 148 (unknown):
```unknown
validation_size
```

Example 149 (unknown):
```unknown
DataSplitter
```

Example 150 (unknown):
```unknown
EXPERIMENTAL
```

Example 151 (unknown):
```unknown
DataSplitter
```

Example 152 (unknown):
```unknown
DataSplitter
```

Example 153 (unknown):
```unknown
DataSplitter
```

Example 154 (unknown):
```unknown
TrainingPlan
```

Example 155 (unknown):
```unknown
LightningDataModule
```

Example 156 (unknown):
```unknown
EXPERIMENTAL
```

Example 157 (unknown):
```unknown
LightningDataModule
```

Example 158 (unknown):
```unknown
DataSplitter
```

Example 159 (unknown):
```unknown
setup_anndata
```

Example 160 (unknown):
```unknown
transfer_fields()
```

Example 161 (python):
```python
AUTOZI.adata
```

Example 162 (python):
```python
AUTOZI.adata_manager
```

Example 163 (unknown):
```unknown
AUTOZI.device
```

Example 164 (unknown):
```unknown
AUTOZI.get_normalized_function_name
```

Example 165 (unknown):
```unknown
AUTOZI.history
```

Example 166 (unknown):
```unknown
AUTOZI.is_trained
```

Example 167 (unknown):
```unknown
AUTOZI.registry
```

Example 168 (unknown):
```unknown
AUTOZI.summary_string
```

Example 169 (unknown):
```unknown
AUTOZI.test_indices
```

Example 170 (unknown):
```unknown
AUTOZI.train_indices
```

Example 171 (unknown):
```unknown
AUTOZI.validation_indices
```

Example 172 (unknown):
```unknown
AUTOZI.convert_legacy_save()
```

Example 173 (unknown):
```unknown
AUTOZI.data_registry()
```

Example 174 (unknown):
```unknown
AUTOZI.deregister_manager()
```

Example 175 (unknown):
```unknown
AUTOZI.differential_expression()
```

Example 176 (unknown):
```unknown
AUTOZI.get_alphas_betas()
```

Example 177 (unknown):
```unknown
AUTOZI.get_anndata_manager()
```

Example 178 (unknown):
```unknown
AUTOZI.get_elbo()
```

Example 179 (unknown):
```unknown
AUTOZI.get_feature_correlation_matrix()
```

Example 180 (unknown):
```unknown
AUTOZI.get_from_registry()
```

Example 181 (unknown):
```unknown
AUTOZI.get_importance_weights()
```

Example 182 (unknown):
```unknown
AUTOZI.get_latent_library_size()
```

Example 183 (unknown):
```unknown
AUTOZI.get_latent_representation()
```

Example 184 (unknown):
```unknown
AUTOZI.get_likelihood_parameters()
```

Example 185 (unknown):
```unknown
AUTOZI.get_marginal_ll()
```

Example 186 (unknown):
```unknown
AUTOZI.get_normalized_expression()
```

Example 187 (unknown):
```unknown
AUTOZI.get_reconstruction_error()
```

Example 188 (unknown):
```unknown
AUTOZI.get_setup_arg()
```

Example 189 (unknown):
```unknown
AUTOZI.get_state_registry()
```

Example 190 (unknown):
```unknown
AUTOZI.get_var_names()
```

Example 191 (unknown):
```unknown
AUTOZI.load()
```

Example 192 (unknown):
```unknown
AUTOZI.load_registry()
```

Example 193 (unknown):
```unknown
AUTOZI.posterior_predictive_sample()
```

Example 194 (unknown):
```unknown
AUTOZI.register_manager()
```

Example 195 (unknown):
```unknown
AUTOZI.save()
```

Example 196 (unknown):
```unknown
AUTOZI.setup_anndata()
```

Example 197 (unknown):
```unknown
AUTOZI.to_device()
```

Example 198 (unknown):
```unknown
AUTOZI.train()
```

Example 199 (unknown):
```unknown
AUTOZI.transfer_fields()
```

Example 200 (unknown):
```unknown
AUTOZI.update_setup_method_args()
```

Example 201 (unknown):
```unknown
AUTOZI.view_anndata_setup()
```

Example 202 (unknown):
```unknown
AUTOZI.view_registry()
```

Example 203 (unknown):
```unknown
AUTOZI.view_setup_args()
```

Example 204 (unknown):
```unknown
AUTOZI.view_setup_method_args()
```

---

## scvi.model.SCANVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.SCANVI.html

**Contents:**
- scvi.model.SCANVI
- Contents
- scvi.model.SCANVI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Single-cell annotation using variational inference [Xu et al., 2021].

Inspired from M1 + M2 model, as described in (https://arxiv.org/pdf/1406.5298.pdf).

adata (AnnData | None (default: None)) – AnnData object that has been registered via setup_anndata().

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

gene_likelihood (Literal['zinb', 'nb', 'poisson'] (default: 'zinb')) – One of: 'nb' - Negative binomial distribution 'zinb' - Zero-inflated negative binomial distribution 'poisson' - Poisson distribution

'nb' - Negative binomial distribution

'zinb' - Zero-inflated negative binomial distribution

'poisson' - Poisson distribution

use_observed_lib_size (bool (default: True)) – If True, use the observed library size for RNA as the scaling factor in the mean of the conditional distribution.

linear_classifier (bool (default: False)) – If True, uses a single linear layer for classification instead of a multi-layer perceptron.

**model_kwargs – Keyword args for SCANVAE

See further usage examples in the following tutorials:

Atlas-level integration of lung data

Reference mapping with SCVI-Tools

Seed labeling with scANVI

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

from_scvi_model(scvi_model, unlabeled_category)

Initialize scanVI model with weights from pretrained SCVI model.

get_anndata_manager(adata[, required])

Retrieves the AnnDataManager for a given AnnData object.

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

get_ranked_features([adata, attrs])

Get the ranked gene list based on highest attributions.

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

predict([adata, indices, soft, batch_size, ...])

Return cell label predictions.

prepare_query_anndata(adata, reference_model)

Prepare data for query integration.

prepare_query_mudata(mdata, reference_model)

Prepare multimodal dataset for query integration.

register_manager(adata_manager)

Registers an AnnDataManager instance with this model class.

save(dir_path[, prefix, overwrite, ...])

Save the state of the model.

setup_anndata(adata, labels_key, ...[, ...])

Sets up the AnnData object for this model.

shap_adata_predict(X)

SHAP Operator (gives soft predictions gives data X)

shap_predict([adata, indices, shap_args])

Run SHAP interpreter for a trained model and gives back shap values

Move model to device.

train([max_epochs, n_samples_per_label, ...])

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

Initialize scanVI model with weights from pretrained SCVI model.

scvi_model (SCVI) – Pretrained scvi model

labels_key (str | None (default: None)) – key in adata.obs for label information. Label categories can not be different if labels_key was used to setup the SCVI model. If None, uses the labels_key used to setup the SCVI model. If that was None, and error is raised.

unlabeled_category (str) – Value used for unlabeled cells in labels_key used to setup AnnData with scvi.

adata (AnnData | None (default: None)) – AnnData object that has been registered via setup_anndata().

registry (dict | None (default: None)) – Registry of the datamodule used to train scANVI model.

scanvi_kwargs – kwargs for scANVI model

Retrieves the AnnDataManager for a given AnnData object.

Requires self.id has been set. Checks for an AnnDataManager specific to this model instance.

adata (AnnData | MuData) – AnnData object to find manager instance for.

required (bool (default: False)) – If True, errors on missing manager. Otherwise, returns None when manager is missing.

AnnDataManager | None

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

Get the ranked gene list based on highest attributions.

adata (AnnData | MuData | None (default: None)) – AnnData or MuData object that has been registered via corresponding setup method in model class.

attrs (numpy.ndarray) – Attributions matrix.

pandas.DataFrame A pandas dataframe containing the ranked attributions for each gene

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

Return cell label predictions.

adata (default: None) – AnnData or MuData object that has been registered via corresponding setup method in model class.

indices (default: None) – Return probabilities for each class label.

soft (default: False) – If True, returns per class probabilities

batch_size (default: None) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

use_posterior_mean (default: True) – If True, uses the mean of the posterior distribution to predict celltype labels. Otherwise, uses a sample from the posterior distribution - this means that the predictions will be stochastic.

ig_interpretability (default: False) – If True, run the integrated circuits interpretability per sample and returns a score matrix, in which for each sample we score each gene for its contribution to the sample prediction

ig_args (default: None) – Keyword args for IntegratedGradients

dataloader (default: None) – An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of Tensor with keys as expected by the model. If None, a dataloader is created from adata.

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

labels_key (str) – key in adata.obs for label information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_labels’]. If None, assigns the same label to all the data.

unlabeled_category (str) – value in adata.obs[labels_key] that indicates unlabeled observations.

layer (str | None (default: None)) – if not None, uses this as the key in adata.layers for raw count data.

batch_key (str | None (default: None)) – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

size_factor_key (str | None (default: None)) – key in adata.obs for size factor information. Instead of using library size as a size factor, the provided size factor column will be used as offset in the mean of the likelihood. Assumed to be on linear scale.

categorical_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to categorical data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

continuous_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to continuous data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

use_minified (bool (default: True)) – If True, will register the minified version of the adata if possible.

SHAP Operator (gives soft predictions gives data X)

Run SHAP interpreter for a trained model and gives back shap values

Move model to device.

device (str | int) – Device to move model to. Options: ‘cpu’ for CPU, integer GPU index (eg. 0), or ‘cuda:X’ where X is the GPU index (eg. ‘cuda:0’). See torch.device for more info.

max_epochs (int | None (default: None)) – Number of passes through the dataset for semisupervised training.

n_samples_per_label (float | None (default: None)) – Number of subsamples for each label class to sample per epoch. By default, there is no label subsampling.

check_val_every_n_epoch (int | None (default: None)) – Frequency with which metrics are computed on the data for validation set for both the unsupervised and semisupervised trainers. If you’d like a different frequency for the semisupervised trainer, set check_val_every_n_epoch in semisupervised_train_kwargs.

train_size (float (default: 0.9)) – Size of training set in the range [0.0, 1.0].

validation_size (float | None (default: None)) – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set.

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

batch_size (int (default: 128)) – Minibatch size to use during training.

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices (int | list[int] | str (default: 'auto')) – The devices to use. Can be set to a non-negative index (int or str), a sequence of device indices (list or comma-separated str), the value -1 to indicate all available devices, or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then devices will be set to the first available device.

adversarial_classifier (bool | None (default: None)) – Whether to use adversarial classifier in the latent space. This helps mixing when there are missing proteins in any of the batches. Defaults to True is missing proteins are detected.

datasplitter_kwargs (dict | None (default: None)) – Additional keyword arguments passed into SemiSupervisedDataSplitter.

plan_kwargs (dict | None (default: None)) – Keyword args for SemiSupervisedTrainingPlan. Keyword arguments passed to train() will overwrite values present in plan_kwargs, when appropriate.

datamodule (LightningDataModule | None (default: None)) – EXPERIMENTAL A LightningDataModule instance to use for training in place of the default DataSplitter. Can only be passed in if the model was not initialized with AnnData.

**trainer_kwargs – Other keyword args for Trainer.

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

Example 1 (python):
```python
SCANVI.adata
```

Example 2 (python):
```python
SCANVI.adata_manager
```

Example 3 (unknown):
```unknown
SCANVI.device
```

Example 4 (unknown):
```unknown
SCANVI.get_normalized_function_name
```

Example 5 (unknown):
```unknown
SCANVI.history
```

Example 6 (unknown):
```unknown
SCANVI.is_trained
```

Example 7 (unknown):
```unknown
SCANVI.minified_data_type
```

Example 8 (unknown):
```unknown
SCANVI.registry
```

Example 9 (unknown):
```unknown
SCANVI.summary_string
```

Example 10 (unknown):
```unknown
SCANVI.test_indices
```

Example 11 (unknown):
```unknown
SCANVI.train_indices
```

Example 12 (unknown):
```unknown
SCANVI.validation_indices
```

Example 13 (unknown):
```unknown
SCANVI.convert_legacy_save()
```

Example 14 (unknown):
```unknown
SCANVI.data_registry()
```

Example 15 (unknown):
```unknown
SCANVI.deregister_manager()
```

Example 16 (unknown):
```unknown
SCANVI.differential_expression()
```

Example 17 (unknown):
```unknown
SCANVI.from_scvi_model()
```

Example 18 (unknown):
```unknown
SCANVI.get_anndata_manager()
```

Example 19 (unknown):
```unknown
SCANVI.get_elbo()
```

Example 20 (unknown):
```unknown
SCANVI.get_feature_correlation_matrix()
```

Example 21 (unknown):
```unknown
SCANVI.get_from_registry()
```

Example 22 (unknown):
```unknown
SCANVI.get_importance_weights()
```

Example 23 (unknown):
```unknown
SCANVI.get_latent_library_size()
```

Example 24 (unknown):
```unknown
SCANVI.get_latent_representation()
```

Example 25 (unknown):
```unknown
SCANVI.get_likelihood_parameters()
```

Example 26 (unknown):
```unknown
SCANVI.get_marginal_ll()
```

Example 27 (unknown):
```unknown
SCANVI.get_normalized_expression()
```

Example 28 (unknown):
```unknown
SCANVI.get_ranked_features()
```

Example 29 (unknown):
```unknown
SCANVI.get_reconstruction_error()
```

Example 30 (unknown):
```unknown
SCANVI.get_setup_arg()
```

Example 31 (unknown):
```unknown
SCANVI.get_state_registry()
```

Example 32 (unknown):
```unknown
SCANVI.get_var_names()
```

Example 33 (unknown):
```unknown
SCANVI.load()
```

Example 34 (unknown):
```unknown
SCANVI.load_query_data()
```

Example 35 (unknown):
```unknown
SCANVI.load_registry()
```

Example 36 (python):
```python
SCANVI.minify_adata()
```

Example 37 (unknown):
```unknown
SCANVI.posterior_predictive_sample()
```

Example 38 (unknown):
```unknown
SCANVI.predict()
```

Example 39 (unknown):
```unknown
SCANVI.prepare_query_anndata()
```

Example 40 (unknown):
```unknown
SCANVI.prepare_query_mudata()
```

Example 41 (unknown):
```unknown
SCANVI.register_manager()
```

Example 42 (unknown):
```unknown
SCANVI.save()
```

Example 43 (unknown):
```unknown
SCANVI.setup_anndata()
```

Example 44 (python):
```python
SCANVI.shap_adata_predict()
```

Example 45 (unknown):
```unknown
SCANVI.shap_predict()
```

Example 46 (unknown):
```unknown
SCANVI.to_device()
```

Example 47 (unknown):
```unknown
SCANVI.train()
```

Example 48 (unknown):
```unknown
SCANVI.transfer_fields()
```

Example 49 (unknown):
```unknown
SCANVI.update_setup_method_args()
```

Example 50 (unknown):
```unknown
SCANVI.view_anndata_setup()
```

Example 51 (unknown):
```unknown
SCANVI.view_registry()
```

Example 52 (unknown):
```unknown
SCANVI.view_setup_args()
```

Example 53 (unknown):
```unknown
SCANVI.view_setup_method_args()
```

Example 54 (unknown):
```unknown
setup_anndata()
```

Example 55 (unknown):
```unknown
'gene-batch'
```

Example 56 (unknown):
```unknown
'gene-label'
```

Example 57 (unknown):
```unknown
'gene-cell'
```

Example 58 (unknown):
```unknown
'gene-batch'
```

Example 59 (unknown):
```unknown
'gene-label'
```

Example 60 (unknown):
```unknown
'gene-cell'
```

Example 61 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.SCANVI.setup_anndata(adata, batch_key="batch", labels_key="labels")
>>> vae = scvi.model.SCANVI(adata, "Unknown")
>>> vae.train()
>>> adata.obsm["X_scVI"] = vae.get_latent_representation()
>>> adata.obs["pred_label"] = vae.predict()
```

Example 62 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.SCANVI.setup_anndata(adata, batch_key="batch", labels_key="labels")
>>> vae = scvi.model.SCANVI(adata, "Unknown")
>>> vae.train()
>>> adata.obsm["X_scVI"] = vae.get_latent_representation()
>>> adata.obs["pred_label"] = vae.predict()
```

Example 63 (python):
```python
adata_manager
```

Example 64 (unknown):
```unknown
get_normalized_function_name
```

Example 65 (unknown):
```unknown
minified_data_type
```

Example 66 (unknown):
```unknown
summary_string
```

Example 67 (unknown):
```unknown
test_indices
```

Example 68 (unknown):
```unknown
train_indices
```

Example 69 (unknown):
```unknown
validation_indices
```

Example 70 (unknown):
```unknown
convert_legacy_save
```

Example 71 (unknown):
```unknown
data_registry
```

Example 72 (unknown):
```unknown
deregister_manager
```

Example 73 (unknown):
```unknown
AnnDataManager
```

Example 74 (unknown):
```unknown
differential_expression
```

Example 75 (unknown):
```unknown
from_scvi_model
```

Example 76 (unknown):
```unknown
get_anndata_manager
```

Example 77 (unknown):
```unknown
AnnDataManager
```

Example 78 (unknown):
```unknown
get_feature_correlation_matrix
```

Example 79 (unknown):
```unknown
get_from_registry
```

Example 80 (unknown):
```unknown
get_importance_weights
```

Example 81 (unknown):
```unknown
get_latent_library_size
```

Example 82 (unknown):
```unknown
get_latent_representation
```

Example 83 (unknown):
```unknown
get_likelihood_parameters
```

Example 84 (unknown):
```unknown
get_marginal_ll
```

Example 85 (unknown):
```unknown
get_normalized_expression
```

Example 86 (unknown):
```unknown
get_ranked_features
```

Example 87 (unknown):
```unknown
get_reconstruction_error
```

Example 88 (unknown):
```unknown
get_setup_arg
```

Example 89 (unknown):
```unknown
get_state_registry
```

Example 90 (unknown):
```unknown
get_var_names
```

Example 91 (unknown):
```unknown
load_query_data
```

Example 92 (unknown):
```unknown
load_registry
```

Example 93 (python):
```python
minify_adata
```

Example 94 (unknown):
```unknown
posterior_predictive_sample
```

Example 95 (unknown):
```unknown
prepare_query_anndata
```

Example 96 (unknown):
```unknown
prepare_query_mudata
```

Example 97 (unknown):
```unknown
register_manager
```

Example 98 (unknown):
```unknown
AnnDataManager
```

Example 99 (unknown):
```unknown
setup_anndata
```

Example 100 (python):
```python
shap_adata_predict
```

Example 101 (unknown):
```unknown
shap_predict
```

Example 102 (unknown):
```unknown
transfer_fields
```

Example 103 (unknown):
```unknown
update_setup_method_args
```

Example 104 (unknown):
```unknown
view_anndata_setup
```

Example 105 (unknown):
```unknown
view_registry
```

Example 106 (unknown):
```unknown
view_setup_args
```

Example 107 (unknown):
```unknown
view_setup_method_args
```

Example 108 (unknown):
```unknown
output_dir_path
```

Example 109 (unknown):
```unknown
self.data_registry
```

Example 110 (unknown):
```unknown
AnnDataManager
```

Example 111 (unknown):
```unknown
AnnDataManager
```

Example 112 (unknown):
```unknown
pandas.DataFrame.query()
```

Example 113 (unknown):
```unknown
setup_anndata
```

Example 114 (unknown):
```unknown
'importance'
```

Example 115 (unknown):
```unknown
filter_outlier_cells()
```

Example 116 (unknown):
```unknown
get_importance_weights()
```

Example 117 (unknown):
```unknown
scvi.model.base.DifferentialComputation.get_bayes_factors()
```

Example 118 (unknown):
```unknown
setup_anndata()
```

Example 119 (unknown):
```unknown
AnnDataManager
```

Example 120 (unknown):
```unknown
AnnDataManager
```

Example 121 (unknown):
```unknown
AnnDataManager
```

Example 122 (unknown):
```unknown
scvi.settings.batch_size
```

Example 123 (unknown):
```unknown
self._validate_anndata
```

Example 124 (unknown):
```unknown
Distribution
```

Example 125 (unknown):
```unknown
Distribution
```

Example 126 (unknown):
```unknown
return_dist
```

Example 127 (unknown):
```unknown
scvi.settings.batch_size
```

Example 128 (unknown):
```unknown
(n_obs, n_latent)
```

Example 129 (unknown):
```unknown
return_dist
```

Example 130 (unknown):
```unknown
(n_obs, n_latent)
```

Example 131 (unknown):
```unknown
marginal_ll
```

Example 132 (unknown):
```unknown
scvi.settings.batch_size
```

Example 133 (unknown):
```unknown
marginal_ll
```

Example 134 (unknown):
```unknown
'importance'
```

Example 135 (unknown):
```unknown
get_importance_weights()
```

Example 136 (unknown):
```unknown
>>> attrs_df = model.get_ranked_features(attrs)
```

Example 137 (unknown):
```unknown
>>> attrs_df = model.get_ranked_features(attrs)
```

Example 138 (unknown):
```unknown
scvi.settings.batch_size
```

Example 139 (unknown):
```unknown
LightningDataModule
```

Example 140 (unknown):
```unknown
EXPERIMENTAL
```

Example 141 (unknown):
```unknown
LightningDataModule
```

Example 142 (unknown):
```unknown
DataSplitter
```

Example 143 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 144 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 145 (unknown):
```unknown
BaseModelClass
```

Example 146 (unknown):
```unknown
LightningDataModule
```

Example 147 (unknown):
```unknown
EXPERIMENTAL
```

Example 148 (unknown):
```unknown
LightningDataModule
```

Example 149 (unknown):
```unknown
DataSplitter
```

Example 150 (unknown):
```unknown
minified_data_type
```

Example 151 (unknown):
```unknown
AnnDataManager
```

Example 152 (unknown):
```unknown
minified_data_type
```

Example 153 (unknown):
```unknown
BaseModuleClass
```

Example 154 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 155 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 156 (unknown):
```unknown
"latent_posterior_parameters"
```

Example 157 (unknown):
```unknown
use_latent_qzm_key
```

Example 158 (unknown):
```unknown
use_latent_qzv_key
```

Example 159 (unknown):
```unknown
"latent_posterior_parameters_with_counts"
```

Example 160 (unknown):
```unknown
use_latent_qzm_key
```

Example 161 (unknown):
```unknown
use_latent_qzv_key
```

Example 162 (unknown):
```unknown
'X_latent_qzm'
```

Example 163 (unknown):
```unknown
minified_data_type
```

Example 164 (unknown):
```unknown
"latent_posterior"
```

Example 165 (unknown):
```unknown
'X_latent_qzv'
```

Example 166 (unknown):
```unknown
minified_data_type
```

Example 167 (unknown):
```unknown
"latent_posterior"
```

Example 168 (unknown):
```unknown
scvi.settings.batch_size
```

Example 169 (unknown):
```unknown
BaseModelClass._make_data_loader
```

Example 170 (unknown):
```unknown
(n_obs, n_vars)
```

Example 171 (unknown):
```unknown
n_samples == 1
```

Example 172 (unknown):
```unknown
(n_obs, n_vars, n_samples)
```

Example 173 (unknown):
```unknown
BaseModelClass
```

Example 174 (unknown):
```unknown
BaseModelClass
```

Example 175 (unknown):
```unknown
AnnDataManager
```

Example 176 (unknown):
```unknown
AnnDataManager
```

Example 177 (unknown):
```unknown
setup_anndata()
```

Example 178 (unknown):
```unknown
AnnDataManager
```

Example 179 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 180 (unknown):
```unknown
AnnDataManager
```

Example 181 (unknown):
```unknown
AnnDataManager
```

Example 182 (unknown):
```unknown
LightningDataModule
```

Example 183 (unknown):
```unknown
EXPERIMENTAL
```

Example 184 (unknown):
```unknown
LightningDataModule
```

Example 185 (unknown):
```unknown
DataSplitter
```

Example 186 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 187 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 188 (unknown):
```unknown
SemiSupervisedDataSplitter
```

Example 189 (unknown):
```unknown
SemiSupervisedTrainingPlan
```

Example 190 (unknown):
```unknown
LightningDataModule
```

Example 191 (unknown):
```unknown
EXPERIMENTAL
```

Example 192 (unknown):
```unknown
LightningDataModule
```

Example 193 (unknown):
```unknown
DataSplitter
```

Example 194 (unknown):
```unknown
setup_anndata
```

Example 195 (unknown):
```unknown
transfer_fields()
```

Example 196 (python):
```python
SCANVI.adata
```

Example 197 (python):
```python
SCANVI.adata_manager
```

Example 198 (unknown):
```unknown
SCANVI.device
```

Example 199 (unknown):
```unknown
SCANVI.get_normalized_function_name
```

Example 200 (unknown):
```unknown
SCANVI.history
```

Example 201 (unknown):
```unknown
SCANVI.is_trained
```

Example 202 (unknown):
```unknown
SCANVI.minified_data_type
```

Example 203 (unknown):
```unknown
SCANVI.registry
```

Example 204 (unknown):
```unknown
SCANVI.summary_string
```

Example 205 (unknown):
```unknown
SCANVI.test_indices
```

Example 206 (unknown):
```unknown
SCANVI.train_indices
```

Example 207 (unknown):
```unknown
SCANVI.validation_indices
```

Example 208 (unknown):
```unknown
SCANVI.convert_legacy_save()
```

Example 209 (unknown):
```unknown
SCANVI.data_registry()
```

Example 210 (unknown):
```unknown
SCANVI.deregister_manager()
```

Example 211 (unknown):
```unknown
SCANVI.differential_expression()
```

Example 212 (unknown):
```unknown
SCANVI.from_scvi_model()
```

Example 213 (unknown):
```unknown
SCANVI.get_anndata_manager()
```

Example 214 (unknown):
```unknown
SCANVI.get_elbo()
```

Example 215 (unknown):
```unknown
SCANVI.get_feature_correlation_matrix()
```

Example 216 (unknown):
```unknown
SCANVI.get_from_registry()
```

Example 217 (unknown):
```unknown
SCANVI.get_importance_weights()
```

Example 218 (unknown):
```unknown
SCANVI.get_latent_library_size()
```

Example 219 (unknown):
```unknown
SCANVI.get_latent_representation()
```

Example 220 (unknown):
```unknown
SCANVI.get_likelihood_parameters()
```

Example 221 (unknown):
```unknown
SCANVI.get_marginal_ll()
```

Example 222 (unknown):
```unknown
SCANVI.get_normalized_expression()
```

Example 223 (unknown):
```unknown
SCANVI.get_ranked_features()
```

Example 224 (unknown):
```unknown
SCANVI.get_reconstruction_error()
```

Example 225 (unknown):
```unknown
SCANVI.get_setup_arg()
```

Example 226 (unknown):
```unknown
SCANVI.get_state_registry()
```

Example 227 (unknown):
```unknown
SCANVI.get_var_names()
```

Example 228 (unknown):
```unknown
SCANVI.load()
```

Example 229 (unknown):
```unknown
SCANVI.load_query_data()
```

Example 230 (unknown):
```unknown
SCANVI.load_registry()
```

Example 231 (python):
```python
SCANVI.minify_adata()
```

Example 232 (unknown):
```unknown
SCANVI.posterior_predictive_sample()
```

Example 233 (unknown):
```unknown
SCANVI.predict()
```

Example 234 (unknown):
```unknown
SCANVI.prepare_query_anndata()
```

Example 235 (unknown):
```unknown
SCANVI.prepare_query_mudata()
```

Example 236 (unknown):
```unknown
SCANVI.register_manager()
```

Example 237 (unknown):
```unknown
SCANVI.save()
```

Example 238 (unknown):
```unknown
SCANVI.setup_anndata()
```

Example 239 (python):
```python
SCANVI.shap_adata_predict()
```

Example 240 (unknown):
```unknown
SCANVI.shap_predict()
```

Example 241 (unknown):
```unknown
SCANVI.to_device()
```

Example 242 (unknown):
```unknown
SCANVI.train()
```

Example 243 (unknown):
```unknown
SCANVI.transfer_fields()
```

Example 244 (unknown):
```unknown
SCANVI.update_setup_method_args()
```

Example 245 (unknown):
```unknown
SCANVI.view_anndata_setup()
```

Example 246 (unknown):
```unknown
SCANVI.view_registry()
```

Example 247 (unknown):
```unknown
SCANVI.view_setup_args()
```

Example 248 (unknown):
```unknown
SCANVI.view_setup_method_args()
```

---

## scvi.model.base.PyroSviTrainMixin — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.PyroSviTrainMixin.html

**Contents:**
- scvi.model.base.PyroSviTrainMixin
- Contents
- scvi.model.base.PyroSviTrainMixin#
- Methods table#
- Methods#

Mixin class for training Pyro models.

Training using minibatches and using full data (copies data to GPU only once).

train([max_epochs, accelerator, device, ...])

max_epochs (int | None (default: None)) – Number of passes through the dataset. If None, defaults to np.min([round((20000 / n_cells) * 400), 400])

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

device (int | str (default: 'auto')) – The device to use. Can be set to a non-negative index (int or str) or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then device will be set to the first available device.

train_size (float | None (default: None)) – Size of training set in the range [0.0, 1.0].

validation_size (float | None (default: None)) – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set.

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

batch_size (int (default: 128)) – Minibatch size to use during training. If None, no minibatching occurs and all data is copied to device (e.g., GPU).

early_stopping (bool (default: False)) – Perform early stopping. Additional arguments can be passed in **kwargs. See Trainer for further options.

lr (float | None (default: None)) – Optimiser learning rate (default optimiser is ClippedAdam). Specifying optimiser via plan_kwargs overrides this choice of lr.

training_plan (PyroTrainingPlan | None (default: None)) – Training plan PyroTrainingPlan.

datasplitter_kwargs (dict | None (default: None)) – Additional keyword arguments passed into DataSplitter.

plan_kwargs (dict | None (default: None)) – Keyword args for PyroTrainingPlan. Keyword arguments passed to train() will overwrite values present in plan_kwargs, when appropriate.

**trainer_kwargs – Other keyword args for Trainer.

scvi.model.base.SemisupervisedTrainingMixin

scvi.model.base.PyroSampleMixin

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
PyroSviTrainMixin
```

Example 2 (unknown):
```unknown
PyroSviTrainMixin.train()
```

Example 3 (unknown):
```unknown
ClippedAdam
```

Example 4 (unknown):
```unknown
PyroTrainingPlan
```

Example 5 (unknown):
```unknown
PyroTrainingPlan
```

Example 6 (unknown):
```unknown
DataSplitter
```

Example 7 (unknown):
```unknown
PyroTrainingPlan
```

Example 8 (unknown):
```unknown
PyroSviTrainMixin
```

Example 9 (unknown):
```unknown
PyroSviTrainMixin.train()
```

---

## scvi.model.MULTIVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.MULTIVI.html

**Contents:**
- scvi.model.MULTIVI
- Contents
- scvi.model.MULTIVI#
- Notes (for using setup_anndata)#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Integration of multi-modal and single-modality data [Ashuach et al., 2023].

MultiVI is used to integrate multiomic datasets with single-modality (expression or accessibility) datasets.

adata (AnnData | MuData) – MuData object that has been registered via setup_mudata().

n_genes (int | None (default: None)) – The number of gene expression features (genes).

n_regions (int | None (default: None)) – The number of accessibility features (genomic regions).

modality_weights (Literal['equal', 'cell', 'universal'] (default: 'equal')) – Weighting scheme across modalities. One of the following: * "equal": Equal weight in each modality * "universal": Learn weights across modalities w_m. * "cell": Learn weights across modalities and cells. w_{m,c}

modality_penalty (Literal['Jeffreys', 'MMD', 'None'] (default: 'Jeffreys')) – Training Penalty across modalities. One of the following: * "Jeffreys": Jeffreys penalty to align modalities * "MMD": MMD penalty to align modalities * "None": No penalty

n_hidden (int | None (default: None)) – Number of nodes per hidden layer. If None, defaults to square root of number of regions.

n_latent (int | None (default: None)) – Dimensionality of the latent space. If None, defaults to square root of n_hidden.

n_layers_encoder (int (default: 2)) – Number of hidden layers used for encoder NNs.

n_layers_decoder (int (default: 2)) – Number of hidden layers used for decoder NNs.

dropout_rate (float (default: 0.1)) – Dropout rate for neural networks.

model_depth – Model sequencing depth / library size.

region_factors (bool (default: True)) – Include region-specific factors in the model.

gene_dispersion – One of the following * 'gene' - genes_dispersion parameter of NB is constant per gene across cells * 'gene-batch' - genes_dispersion can differ between different batches * 'gene-label' - genes_dispersion can differ between different labels

protein_dispersion (Literal['protein', 'protein-batch', 'protein-label'] (default: 'protein')) – One of the following * 'protein' - protein_dispersion parameter is constant per protein across cells * 'protein-batch' - protein_dispersion can differ between different batches NOT TESTED * 'protein-label' - protein_dispersion can differ between different labels NOT TESTED

latent_distribution (Literal['normal', 'ln'] (default: 'normal')) – One of * 'normal' - Normal distribution * 'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

deeply_inject_covariates (bool (default: False)) – Whether to deeply inject covariates into all layers of the decoder. If False, covariates will only be included in the input layer.

fully_paired (bool (default: False)) – allows the simplification of the model if the data is fully paired. Currently ignored.

**model_kwargs – Keyword args for MULTIVAE

As of SCVI-Tools v1.4 there is no longer support for setup_anndata for multivi. Please use setup_mudata instead.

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

differential_accessibility([adata, groupby, ...])

A unified method for differential accessibility analysis.

differential_expression([adata, groupby, ...])

A unified method for differential expression analysis.

get_anndata_manager(adata[, required])

Retrieves the AnnDataManager for a given AnnData object.

get_elbo([adata, indices, batch_size, ...])

Compute the evidence lower bound (ELBO) on the data.

get_from_registry(adata, registry_key)

Returns the object in AnnData associated with the key in the data registry.

get_latent_representation([adata, modality, ...])

Return the latent representation for each cell.

get_library_size_factors([adata, indices, ...])

Return library size factors.

get_marginal_ll([adata, indices, ...])

Compute the marginal log-likehood of the data.

get_normalized_accessibility([adata, ...])

Impute the full accessibility matrix.

get_normalized_expression([adata, indices, ...])

Returns the normalized (decoded) gene expression.

get_protein_foreground_probability([adata, ...])

Returns the foreground probability for proteins.

get_reconstruction_error([adata, indices, ...])

Compute the reconstruction error on the data.

Return region-specific factors.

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

minify_mudata([minified_data_type, ...])

Minify the model's adata.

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

setup_mudata(mdata[, rna_layer, atac_layer, ...])

Sets up the MuData object for this model.

Move model to device.

train([max_epochs, lr, accelerator, ...])

Trains the model using amortized variational inference.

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

A unified method for differential accessibility analysis.

Implements 'vanilla' DE [Lopez et al., 2018] and 'change' mode DE [Boyeau et al., 2019].

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

groupby (str | None (default: None)) – The key of the observations grouping to consider.

group1 (Iterable[str] | None (default: None)) – Subset of groups, e.g. [‘g1’, ‘g2’, ‘g3’], to which comparison shall be restricted, or all groups in groupby (default).

group2 (str | None (default: None)) – If None, compare each group in group1 to the union of the rest of the groups in groupby. If a group identifier, compare with respect to this group.

idx1 (Sequence[int] | Sequence[bool] | None (default: None)) – idx1 and idx2 can be used as an alternative to the AnnData keys. Custom identifier for group1 that can be of three sorts: (1) a boolean mask, (2) indices, or (3) a string. If it is a string, then it will query indices that verifies conditions on adata.obs, as described in pandas.DataFrame.query() If idx1 is not None, this option overrides group1 and group2.

idx2 (Sequence[int] | Sequence[bool] | None (default: None)) – Custom identifier for group2 that has the same properties as idx1. By default, includes all cells not specified in idx1.

mode (Literal['vanilla', 'change'] (default: 'change')) – Method for differential expression. See user guide for full explanation.

delta (float (default: 0.05)) – specific case of region inducing differential expression. In this case, we suppose that \(R \setminus [-\delta, \delta]\) does not induce differential expression (change model default case).

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

all_stats (bool (default: True)) – Concatenate count statistics (e.g., mean expression group 1) to DE results.

batch_correction (bool (default: False)) – Whether to correct for batch effects in DE inference.

batchid1 (Iterable[str] | None (default: None)) – Subset of categories from batch_key registered in setup_anndata, e.g. [‘batch1’, ‘batch2’, ‘batch3’], for group1. Only used if batch_correction is True, and by default all categories are used.

batchid2 (Iterable[str] | None (default: None)) – Same as batchid1 for group2. batchid2 must either have null intersection with batchid1, or be exactly equal to batchid1. When the two sets are exactly equal, cells are compared by decoding on the same batch. When sets have null intersection, cells from group1 and group2 are decoded on each group in group1 and group2, respectively.

fdr_target (float (default: 0.05)) – Tag features as DE based on posterior expected false discovery rate.

silent (bool (default: False)) – If True, disables the progress bar. Default: False.

**kwargs – Keyword args for scvi.model.base.DifferentialComputation.get_bayes_factors()

Differential accessibility DataFrame with the following columns: prob_da the probability of the region being differentially accessible is_da_fdrwhether the region passes a multiple hypothesis correction procedure with the target_fdr threshold bayes_factorBayes Factor indicating the level of significance of the analysis effect_sizethe effect size, computed as (accessibility in population 2) - (accessibility in population 1) emp_effectthe empirical effect, based on observed detection rates instead of the estimated accessibility scores from the PeakVI model est_prob1the estimated probability of accessibility in population 1 est_prob2the estimated probability of accessibility in population 2 emp_prob1the empirical (observed) probability of accessibility in population 1 emp_prob2the empirical (observed) probability of accessibility in population 2

Differential accessibility DataFrame with the following columns: prob_da

the probability of the region being differentially accessible

whether the region passes a multiple hypothesis correction procedure with the target_fdr threshold

Bayes Factor indicating the level of significance of the analysis

the effect size, computed as (accessibility in population 2) - (accessibility in population 1)

the empirical effect, based on observed detection rates instead of the estimated accessibility scores from the PeakVI model

the estimated probability of accessibility in population 1

the estimated probability of accessibility in population 2

the empirical (observed) probability of accessibility in population 1

the empirical (observed) probability of accessibility in population 2

A unified method for differential expression analysis.

Implements “vanilla” DE [Lopez et al., 2018] and “change” mode DE [Boyeau et al., 2019].

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

groupby (str | None (default: None)) – The key of the observations grouping to consider.

group1 (Iterable[str] | None (default: None)) – Subset of groups, e.g. [‘g1’, ‘g2’, ‘g3’], to which comparison shall be restricted, or all groups in groupby (default).

group2 (str | None (default: None)) – If None, compare each group in group1 to the union of the rest of the groups in groupby. If a group identifier, compare with respect to this group.

idx1 (Sequence[int] | Sequence[bool] | None (default: None)) – idx1 and idx2 can be used as an alternative to the AnnData keys. Custom identifier for group1 that can be of three sorts: (1) a boolean mask, (2) indices, or (3) a string. If it is a string, then it will query indices that verifies conditions on adata.obs, as described in pandas.DataFrame.query() If idx1 is not None, this option overrides group1 and group2.

idx2 (Sequence[int] | Sequence[bool] | None (default: None)) – Custom identifier for group2 that has the same properties as idx1. By default, includes all cells not specified in idx1.

mode (Literal['vanilla', 'change'] (default: 'change')) – Method for differential expression. See user guide for full explanation.

delta (float (default: 0.25)) – specific case of region inducing differential expression. In this case, we suppose that \(R \setminus [-\delta, \delta]\) does not induce differential expression (change model default case).

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

all_stats (bool (default: True)) – Concatenate count statistics (e.g., mean expression group 1) to DE results.

batch_correction (bool (default: False)) – Whether to correct for batch effects in DE inference.

batchid1 (Iterable[str] | None (default: None)) – Subset of categories from batch_key registered in setup_anndata, e.g. [‘batch1’, ‘batch2’, ‘batch3’], for group1. Only used if batch_correction is True, and by default all categories are used.

batchid2 (Iterable[str] | None (default: None)) – Same as batchid1 for group2. batchid2 must either have null intersection with batchid1, or be exactly equal to batchid1. When the two sets are exactly equal, cells are compared by decoding on the same batch. When sets have null intersection, cells from group1 and group2 are decoded on each group in group1 and group2, respectively.

fdr_target (float (default: 0.05)) – Tag features as DE based on posterior expected false discovery rate.

silent (bool (default: False)) – If True, disables the progress bar. Default: False.

**kwargs – Keyword args for scvi.model.base.DifferentialComputation.get_bayes_factors()

Differential expression DataFrame.

Retrieves the AnnDataManager for a given AnnData object.

Requires self.id has been set. Checks for an AnnDataManager specific to this model instance.

adata (AnnData | MuData) – AnnData object to find manager instance for.

required (bool (default: False)) – If True, errors on missing manager. Otherwise, returns None when manager is missing.

AnnDataManager | None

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

Returns the object in AnnData associated with the key in the data registry.

AnnData object should be registered with the model prior to calling this function via the self._validate_anndata method.

registry_key (str) – key of object to get from data registry.

adata (AnnData | MuData) – AnnData to pull data from.

The requested data as a NumPy array.

Return the latent representation for each cell.

adata (AnnData | MuData | None (default: None)) – AnnOrMuData object with equivalent structure to initial AnnData. If None, defaults to the AnnOrMuData object used to initialize the model.

modality (Literal['joint', 'expression', 'accessibility'] (default: 'joint')) – Return modality specific or joint latent representation.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

give_mean (bool (default: True)) – Give mean of distribution or sample from it.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

return_dist (bool (default: False)) – If True, returns the mean and variance of the latent distribution. Otherwise, returns the mean of the latent distribution.

-latent_representation (ndarray) Low-dimensional representation for each cell

Return library size factors.

adata (AnnData | MuData | None (default: None)) – AnnOrMuData object with equivalent structure to initial AnnData. If None, defaults to the AnnOrMuData object used to initialize the model.

indices (Sequence[int] (default: None)) – Indices of cells in adata to use. If None, all cells are used.

batch_size (int (default: 128)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

Library size factor for expression and accessibility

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

Impute the full accessibility matrix.

Returns a matrix of accessibility probabilities for each cell and genomic region in the input (for return matrix A, A[i,j] is the probability that region j is accessible in cell i).

adata (AnnData | MuData | None (default: None)) – AnnOrMuData object that has been registered with scvi. If None, defaults to the AnnOrMuData object used to initialize the model.

indices (Sequence[int] (default: None)) – Indices of cells in adata to use. If None, all cells are used.

n_samples_overall (int | None (default: None)) – Number of samples to return in total

region_list (Sequence[str] | None (default: None)) – Regions to use. if None, all regions are used.

transform_batch (str | int | None (default: None)) – Batch to condition on. If transform_batch is: None, then real observed batch is used int, then batch transform_batch is used

Batch to condition on. If transform_batch is:

None, then real observed batch is used

int, then batch transform_batch is used

use_z_mean (bool (default: True)) – If True (default), use the distribution mean. Otherwise, sample from the distribution.

threshold (float | None (default: None)) – If provided, values below the threshold are replaced with 0 and a sparse matrix is returned instead. This is recommended for very large matrices. Must be between 0 and 1.

normalize_cells (bool (default: False)) – Whether to reintroduce library size factors to scale the normalized probabilities. This makes the estimates closer to the input, but removes the library size correction. False by default.

normalize_regions (bool (default: False)) – Whether to reintroduce region factors to scale the normalized probabilities. This makes the estimates closer to the input, but removes the region-level bias correction. False by default.

batch_size (int (default: 128)) – Minibatch size for data loading into model

ndarray | csr_matrix | DataFrame

Returns the normalized (decoded) gene expression.

This is denoted as \(\rho_n\) in the scVI paper.

adata (AnnData | MuData | None (default: None)) – AnnOrMuData object with equivalent structure to initial AnnData. If None, defaults to the AnnOrMuData object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

n_samples_overall (int | None (default: None)) – Number of observations to sample from indices if indices is provided.

transform_batch (Sequence[int | float | str] | None (default: None)) – Batch to condition on. If transform_batch is: None, then real observed batch is used. int, then batch transform_batch is used.

Batch to condition on. If transform_batch is:

None, then real observed batch is used.

int, then batch transform_batch is used.

gene_list (Sequence[str] | None (default: None)) – Return frequencies of expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

use_z_mean (bool (default: True)) – If True, use the mean of the latent distribution, otherwise sample from it

n_samples (int (default: 1)) – Number of posterior samples to use for estimation.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

return_mean (bool (default: False)) – Whether to return the mean of the samples.

return_numpy (bool (default: False)) – Return a numpy array instead of a pandas DataFrame.

If n_samples > 1 and return_mean is False, then the shape is (samples, cells, genes). Otherwise, shape is (cells, genes). In this case, return type is DataFrame unless return_numpy is True.

Returns the foreground probability for proteins.

This is denoted as \((1 - \pi_{nt})\) in the totalVI paper.

adata (AnnData | MuData | None (default: None)) – AnnOrMuData object with equivalent structure to initial AnnData. If None, defaults to the AnnOrMuData object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

transform_batch (Sequence[int | float | str] | None (default: None)) – Batch to condition on. If transform_batch is: None - real observed batch is used int - batch transform_batch is used List[int] - average over batches in list

Batch to condition on. If transform_batch is:

None - real observed batch is used

int - batch transform_batch is used

List[int] - average over batches in list

protein_list (Sequence[str] | None (default: None)) – Return protein expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

n_samples (int (default: 1)) – Number of posterior samples to use for estimation.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

return_mean (bool (default: True)) – Whether to return the mean of the samples.

return_numpy (bool | None (default: None)) – Return a ndarray instead of a DataFrame. DataFrame includes gene names as columns. If either n_samples=1 or return_mean=True, defaults to False. Otherwise, it defaults to True.

foreground_probability - probability foreground for each protein If n_samples > 1 and return_mean is False, then the shape is (samples, cells, genes). Otherwise, shape is (cells, genes). In this case, return type is DataFrame unless return_numpy is True.

foreground_probability - probability foreground for each protein

If n_samples > 1 and return_mean is False, then the shape is (samples, cells, genes). Otherwise, shape is (cells, genes). In this case, return type is DataFrame unless return_numpy is True.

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

Return region-specific factors.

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

Minify the model’s adata.

Minifies the MuData object associated with the model according to the method specified by minified_data_type and registers the new fields with the model’s AnnDataManager. This also sets the minified_data_type attribute of the underlying BaseModuleClass instance.

minified_data_type (Literal['latent_posterior_parameters'] (default: 'latent_posterior_parameters')) – Method for minifying the data. One of the following: "latent_posterior_parameters": Store the latent posterior mean and variance inobsm using the keys use_latent_qzm_key and use_latent_qzv_key. "latent_posterior_parameters_with_counts": Store the latent posterior mean andvariance in obsm using the keys use_latent_qzm_key and use_latent_qzv_key, and the raw count data in X.

Method for minifying the data. One of the following:

obsm using the keys use_latent_qzm_key and use_latent_qzv_key.

variance in obsm using the keys use_latent_qzm_key and use_latent_qzv_key, and the raw count data in X.

use_latent_qzm_key (str (default: 'X_latent_qzm')) – Key to use for storing the latent posterior mean in obsm when minified_data_type is "latent_posterior".

use_latent_qzv_key (str (default: 'X_latent_qzv')) – Key to use for storing the latent posterior variance in obsm when minified_data_type is "latent_posterior".

The modification is not done inplace – instead the model is assigned a new (minified) version of the MuData.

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

size_factor_key (str | None (default: None)) – key in adata.obs for size factor information. Instead of using library size as a size factor, the provided size factor column will be used as offset in the mean of the likelihood. Assumed to be on linear scale.

categorical_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to categorical data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

continuous_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to continuous data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

protein_expression_obsm_key (str | None (default: None)) – key in adata.obsm for protein expression data.

protein_names_uns_key (str | None (default: None)) – key in adata.uns for protein names. If None, will use the column names of adata.obsm[protein_expression_obsm_key] if it is a DataFrame, else will assign sequential names to proteins.

Sets up the MuData object for this model.

A mapping will be created between data fields used by this model to their respective locations in adata. None of the data in adata are modified. Only adds fields to adata.

mdata (MuData) – MuData object. Rows represent cells, columns represent features.

rna_layer (str | None (default: None)) – RNA layer key. If None, will use .X of specified modality key.

atac_layer (str | None (default: None)) – ATAC layer key. If None, will use .X of specified modality key.

protein_layer (str | None (default: None)) – Protein layer key. If None, will use .X of specified modality key.

batch_key (str | None (default: None)) – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

size_factor_key (str | None (default: None)) – Key in mdata.obsm for size factors. The first column corresponds to RNA size factors, the second to ATAC size factors. The second column need to be normalized and between 0 and 1.

categorical_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to categorical data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

continuous_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to continuous data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

idx_layer (str | None (default: None)) – if not None, A vector string represents the different modalities

modalities (dict[str, str] | None (default: None)) – Dictionary mapping parameters to modalities.

Move model to device.

device (str | int) – Device to move model to. Options: ‘cpu’ for CPU, integer GPU index (eg. 0), or ‘cuda:X’ where X is the GPU index (eg. ‘cuda:0’). See torch.device for more info.

Trains the model using amortized variational inference.

max_epochs (int (default: 500)) – Number of passes through the dataset.

lr (float (default: 0.0001)) – Learning rate for optimization.

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices (int | list[int] | str (default: 'auto')) – The devices to use. Can be set to a non-negative index (int or str), a sequence of device indices (list or comma-separated str), the value -1 to indicate all available devices, or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then devices will be set to the first available device.

train_size (float | None (default: None)) – Size of training set in the range [0.0, 1.0].

validation_size (float | None (default: None)) – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set.

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

batch_size (int (default: 128)) – Minibatch size to use during training.

weight_decay (float (default: 0.001)) – weight decay regularization term for optimization

eps (float (default: 1e-08)) – Optimizer eps

early_stopping (bool (default: True)) – Whether to perform early stopping with respect to the validation set.

check_val_every_n_epoch (int | None (default: None)) – Check val every n train epochs. By default, val is not checked, unless early_stopping is True. If so, val is checked every epoch.

n_steps_kl_warmup (int | None (default: None)) – Number of training steps (minibatches) to scale weight on KL divergences from 0 to 1. Only activated when n_epochs_kl_warmup is set to None. If None, defaults to floor(0.75 * adata.n_obs).

n_epochs_kl_warmup (int | None (default: 50)) – Number of epochs to scale weight on KL divergences from 0 to 1. Overrides n_steps_kl_warmup when both are not None.

adversarial_mixing (bool (default: True)) – Whether to use adversarial training to penalize the model for umbalanced mixing of modalities.

datasplitter_kwargs (dict | None (default: None)) – Additional keyword arguments passed into DataSplitter.

plan_kwargs (dict | None (default: None)) – Keyword args for TrainingPlan. Keyword arguments passed to train() will overwrite values present in plan_kwargs, when appropriate.

**kwargs – Other keyword args for Trainer.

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

scvi.model.AmortizedLDA

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
MULTIVI.adata
```

Example 2 (python):
```python
MULTIVI.adata_manager
```

Example 3 (unknown):
```unknown
MULTIVI.device
```

Example 4 (unknown):
```unknown
MULTIVI.get_normalized_function_name
```

Example 5 (unknown):
```unknown
MULTIVI.history
```

Example 6 (unknown):
```unknown
MULTIVI.is_trained
```

Example 7 (unknown):
```unknown
MULTIVI.minified_data_type
```

Example 8 (unknown):
```unknown
MULTIVI.registry
```

Example 9 (unknown):
```unknown
MULTIVI.summary_string
```

Example 10 (unknown):
```unknown
MULTIVI.test_indices
```

Example 11 (unknown):
```unknown
MULTIVI.train_indices
```

Example 12 (unknown):
```unknown
MULTIVI.validation_indices
```

Example 13 (unknown):
```unknown
MULTIVI.convert_legacy_save()
```

Example 14 (unknown):
```unknown
MULTIVI.data_registry()
```

Example 15 (unknown):
```unknown
MULTIVI.deregister_manager()
```

Example 16 (unknown):
```unknown
MULTIVI.differential_accessibility()
```

Example 17 (unknown):
```unknown
MULTIVI.differential_expression()
```

Example 18 (unknown):
```unknown
MULTIVI.get_anndata_manager()
```

Example 19 (unknown):
```unknown
MULTIVI.get_elbo()
```

Example 20 (unknown):
```unknown
MULTIVI.get_from_registry()
```

Example 21 (unknown):
```unknown
MULTIVI.get_latent_representation()
```

Example 22 (unknown):
```unknown
MULTIVI.get_library_size_factors()
```

Example 23 (unknown):
```unknown
MULTIVI.get_marginal_ll()
```

Example 24 (unknown):
```unknown
MULTIVI.get_normalized_accessibility()
```

Example 25 (unknown):
```unknown
MULTIVI.get_normalized_expression()
```

Example 26 (unknown):
```unknown
MULTIVI.get_protein_foreground_probability()
```

Example 27 (unknown):
```unknown
MULTIVI.get_reconstruction_error()
```

Example 28 (unknown):
```unknown
MULTIVI.get_region_factors()
```

Example 29 (unknown):
```unknown
MULTIVI.get_setup_arg()
```

Example 30 (unknown):
```unknown
MULTIVI.get_state_registry()
```

Example 31 (unknown):
```unknown
MULTIVI.get_var_names()
```

Example 32 (unknown):
```unknown
MULTIVI.load()
```

Example 33 (unknown):
```unknown
MULTIVI.load_query_data()
```

Example 34 (unknown):
```unknown
MULTIVI.load_registry()
```

Example 35 (python):
```python
MULTIVI.minify_adata()
```

Example 36 (unknown):
```unknown
MULTIVI.minify_mudata()
```

Example 37 (unknown):
```unknown
MULTIVI.prepare_query_anndata()
```

Example 38 (unknown):
```unknown
MULTIVI.prepare_query_mudata()
```

Example 39 (unknown):
```unknown
MULTIVI.register_manager()
```

Example 40 (unknown):
```unknown
MULTIVI.save()
```

Example 41 (unknown):
```unknown
MULTIVI.setup_anndata()
```

Example 42 (unknown):
```unknown
MULTIVI.setup_mudata()
```

Example 43 (unknown):
```unknown
MULTIVI.to_device()
```

Example 44 (unknown):
```unknown
MULTIVI.train()
```

Example 45 (unknown):
```unknown
MULTIVI.transfer_fields()
```

Example 46 (unknown):
```unknown
MULTIVI.update_setup_method_args()
```

Example 47 (unknown):
```unknown
MULTIVI.view_anndata_setup()
```

Example 48 (unknown):
```unknown
MULTIVI.view_registry()
```

Example 49 (unknown):
```unknown
MULTIVI.view_setup_args()
```

Example 50 (unknown):
```unknown
MULTIVI.view_setup_method_args()
```

Example 51 (unknown):
```unknown
setup_mudata()
```

Example 52 (unknown):
```unknown
'universal'
```

Example 53 (unknown):
```unknown
"universal"
```

Example 54 (unknown):
```unknown
'gene-batch'
```

Example 55 (unknown):
```unknown
'gene-label'
```

Example 56 (unknown):
```unknown
'protein-batch'
```

Example 57 (unknown):
```unknown
'protein-label'
```

Example 58 (unknown):
```unknown
'protein-batch'
```

Example 59 (unknown):
```unknown
'protein-label'
```

Example 60 (python):
```python
>>> adata_rna = anndata.read_h5ad(path_to_rna_anndata)
>>> adata_atac = scvi.data.read_10x_atac(path_to_atac_anndata)
>>> adata_protein = anndata.read_h5ad(path_to_protein_anndata)
>>> mdata = MuData({"rna": adata_rna, "protein": adata_protein, "atac": adata_atac})
>>> scvi.model.MULTIVI.setup_mudata(mdata, batch_key="batch",
>>> modalities={"rna_layer": "rna", "protein_layer": "protein", "batch_key": "rna",
>>>             "atac_layer": "atac"})
>>> vae = scvi.model.MULTIVI(mdata)
>>> vae.train()
```

Example 61 (python):
```python
>>> adata_rna = anndata.read_h5ad(path_to_rna_anndata)
>>> adata_atac = scvi.data.read_10x_atac(path_to_atac_anndata)
>>> adata_protein = anndata.read_h5ad(path_to_protein_anndata)
>>> mdata = MuData({"rna": adata_rna, "protein": adata_protein, "atac": adata_atac})
>>> scvi.model.MULTIVI.setup_mudata(mdata, batch_key="batch",
>>> modalities={"rna_layer": "rna", "protein_layer": "protein", "batch_key": "rna",
>>>             "atac_layer": "atac"})
>>> vae = scvi.model.MULTIVI(mdata)
>>> vae.train()
```

Example 62 (python):
```python
adata_manager
```

Example 63 (unknown):
```unknown
get_normalized_function_name
```

Example 64 (unknown):
```unknown
minified_data_type
```

Example 65 (unknown):
```unknown
summary_string
```

Example 66 (unknown):
```unknown
test_indices
```

Example 67 (unknown):
```unknown
train_indices
```

Example 68 (unknown):
```unknown
validation_indices
```

Example 69 (unknown):
```unknown
convert_legacy_save
```

Example 70 (unknown):
```unknown
data_registry
```

Example 71 (unknown):
```unknown
deregister_manager
```

Example 72 (unknown):
```unknown
AnnDataManager
```

Example 73 (unknown):
```unknown
differential_accessibility
```

Example 74 (unknown):
```unknown
differential_expression
```

Example 75 (unknown):
```unknown
get_anndata_manager
```

Example 76 (unknown):
```unknown
AnnDataManager
```

Example 77 (unknown):
```unknown
get_from_registry
```

Example 78 (unknown):
```unknown
get_latent_representation
```

Example 79 (unknown):
```unknown
get_library_size_factors
```

Example 80 (unknown):
```unknown
get_marginal_ll
```

Example 81 (unknown):
```unknown
get_normalized_accessibility
```

Example 82 (unknown):
```unknown
get_normalized_expression
```

Example 83 (unknown):
```unknown
get_protein_foreground_probability
```

Example 84 (unknown):
```unknown
get_reconstruction_error
```

Example 85 (unknown):
```unknown
get_region_factors
```

Example 86 (unknown):
```unknown
get_setup_arg
```

Example 87 (unknown):
```unknown
get_state_registry
```

Example 88 (unknown):
```unknown
get_var_names
```

Example 89 (unknown):
```unknown
load_query_data
```

Example 90 (unknown):
```unknown
load_registry
```

Example 91 (python):
```python
minify_adata
```

Example 92 (unknown):
```unknown
minify_mudata
```

Example 93 (unknown):
```unknown
prepare_query_anndata
```

Example 94 (unknown):
```unknown
prepare_query_mudata
```

Example 95 (unknown):
```unknown
register_manager
```

Example 96 (unknown):
```unknown
AnnDataManager
```

Example 97 (unknown):
```unknown
setup_anndata
```

Example 98 (unknown):
```unknown
setup_mudata
```

Example 99 (unknown):
```unknown
transfer_fields
```

Example 100 (unknown):
```unknown
update_setup_method_args
```

Example 101 (unknown):
```unknown
view_anndata_setup
```

Example 102 (unknown):
```unknown
view_registry
```

Example 103 (unknown):
```unknown
view_setup_args
```

Example 104 (unknown):
```unknown
view_setup_method_args
```

Example 105 (unknown):
```unknown
output_dir_path
```

Example 106 (unknown):
```unknown
self.data_registry
```

Example 107 (unknown):
```unknown
AnnDataManager
```

Example 108 (unknown):
```unknown
AnnDataManager
```

Example 109 (unknown):
```unknown
pandas.DataFrame.query()
```

Example 110 (unknown):
```unknown
setup_anndata
```

Example 111 (unknown):
```unknown
scvi.model.base.DifferentialComputation.get_bayes_factors()
```

Example 112 (unknown):
```unknown
pandas.DataFrame.query()
```

Example 113 (unknown):
```unknown
setup_anndata
```

Example 114 (unknown):
```unknown
scvi.model.base.DifferentialComputation.get_bayes_factors()
```

Example 115 (unknown):
```unknown
AnnDataManager
```

Example 116 (unknown):
```unknown
AnnDataManager
```

Example 117 (unknown):
```unknown
AnnDataManager
```

Example 118 (unknown):
```unknown
scvi.settings.batch_size
```

Example 119 (unknown):
```unknown
self._validate_anndata
```

Example 120 (unknown):
```unknown
'expression'
```

Example 121 (unknown):
```unknown
'accessibility'
```

Example 122 (unknown):
```unknown
marginal_ll
```

Example 123 (unknown):
```unknown
scvi.settings.batch_size
```

Example 124 (unknown):
```unknown
marginal_ll
```

Example 125 (unknown):
```unknown
n_samples=1
```

Example 126 (unknown):
```unknown
return_mean=True
```

Example 127 (unknown):
```unknown
scvi.settings.batch_size
```

Example 128 (unknown):
```unknown
LightningDataModule
```

Example 129 (unknown):
```unknown
EXPERIMENTAL
```

Example 130 (unknown):
```unknown
LightningDataModule
```

Example 131 (unknown):
```unknown
DataSplitter
```

Example 132 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 133 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 134 (unknown):
```unknown
BaseModelClass
```

Example 135 (unknown):
```unknown
LightningDataModule
```

Example 136 (unknown):
```unknown
EXPERIMENTAL
```

Example 137 (unknown):
```unknown
LightningDataModule
```

Example 138 (unknown):
```unknown
DataSplitter
```

Example 139 (unknown):
```unknown
minified_data_type
```

Example 140 (unknown):
```unknown
AnnDataManager
```

Example 141 (unknown):
```unknown
minified_data_type
```

Example 142 (unknown):
```unknown
BaseModuleClass
```

Example 143 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 144 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 145 (unknown):
```unknown
"latent_posterior_parameters"
```

Example 146 (unknown):
```unknown
use_latent_qzm_key
```

Example 147 (unknown):
```unknown
use_latent_qzv_key
```

Example 148 (unknown):
```unknown
"latent_posterior_parameters_with_counts"
```

Example 149 (unknown):
```unknown
use_latent_qzm_key
```

Example 150 (unknown):
```unknown
use_latent_qzv_key
```

Example 151 (unknown):
```unknown
'X_latent_qzm'
```

Example 152 (unknown):
```unknown
minified_data_type
```

Example 153 (unknown):
```unknown
"latent_posterior"
```

Example 154 (unknown):
```unknown
'X_latent_qzv'
```

Example 155 (unknown):
```unknown
minified_data_type
```

Example 156 (unknown):
```unknown
"latent_posterior"
```

Example 157 (unknown):
```unknown
minified_data_type
```

Example 158 (unknown):
```unknown
AnnDataManager
```

Example 159 (unknown):
```unknown
minified_data_type
```

Example 160 (unknown):
```unknown
BaseModuleClass
```

Example 161 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 162 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 163 (unknown):
```unknown
"latent_posterior_parameters"
```

Example 164 (unknown):
```unknown
use_latent_qzm_key
```

Example 165 (unknown):
```unknown
use_latent_qzv_key
```

Example 166 (unknown):
```unknown
"latent_posterior_parameters_with_counts"
```

Example 167 (unknown):
```unknown
use_latent_qzm_key
```

Example 168 (unknown):
```unknown
use_latent_qzv_key
```

Example 169 (unknown):
```unknown
'X_latent_qzm'
```

Example 170 (unknown):
```unknown
minified_data_type
```

Example 171 (unknown):
```unknown
"latent_posterior"
```

Example 172 (unknown):
```unknown
'X_latent_qzv'
```

Example 173 (unknown):
```unknown
minified_data_type
```

Example 174 (unknown):
```unknown
"latent_posterior"
```

Example 175 (unknown):
```unknown
BaseModelClass
```

Example 176 (unknown):
```unknown
BaseModelClass
```

Example 177 (unknown):
```unknown
AnnDataManager
```

Example 178 (unknown):
```unknown
AnnDataManager
```

Example 179 (unknown):
```unknown
setup_anndata()
```

Example 180 (unknown):
```unknown
AnnDataManager
```

Example 181 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 182 (unknown):
```unknown
AnnDataManager
```

Example 183 (unknown):
```unknown
AnnDataManager
```

Example 184 (unknown):
```unknown
LightningDataModule
```

Example 185 (unknown):
```unknown
EXPERIMENTAL
```

Example 186 (unknown):
```unknown
LightningDataModule
```

Example 187 (unknown):
```unknown
DataSplitter
```

Example 188 (unknown):
```unknown
>>> mdata = muon.read_10x_h5("filtered_feature_bc_matrix.h5")
>>> scvi.model.MULTIVI.setup_mudata(
        mdata, modalities={"rna_layer": "rna", "protein_layer": "atac"}
    )
>>> vae = scvi.model.MULTIVI(mdata)
```

Example 189 (unknown):
```unknown
>>> mdata = muon.read_10x_h5("filtered_feature_bc_matrix.h5")
>>> scvi.model.MULTIVI.setup_mudata(
        mdata, modalities={"rna_layer": "rna", "protein_layer": "atac"}
    )
>>> vae = scvi.model.MULTIVI(mdata)
```

Example 190 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 191 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 192 (unknown):
```unknown
DataSplitter
```

Example 193 (unknown):
```unknown
TrainingPlan
```

Example 194 (unknown):
```unknown
setup_anndata
```

Example 195 (unknown):
```unknown
transfer_fields()
```

Example 196 (python):
```python
MULTIVI.adata
```

Example 197 (python):
```python
MULTIVI.adata_manager
```

Example 198 (unknown):
```unknown
MULTIVI.device
```

Example 199 (unknown):
```unknown
MULTIVI.get_normalized_function_name
```

Example 200 (unknown):
```unknown
MULTIVI.history
```

Example 201 (unknown):
```unknown
MULTIVI.is_trained
```

Example 202 (unknown):
```unknown
MULTIVI.minified_data_type
```

Example 203 (unknown):
```unknown
MULTIVI.registry
```

Example 204 (unknown):
```unknown
MULTIVI.summary_string
```

Example 205 (unknown):
```unknown
MULTIVI.test_indices
```

Example 206 (unknown):
```unknown
MULTIVI.train_indices
```

Example 207 (unknown):
```unknown
MULTIVI.validation_indices
```

Example 208 (unknown):
```unknown
MULTIVI.convert_legacy_save()
```

Example 209 (unknown):
```unknown
MULTIVI.data_registry()
```

Example 210 (unknown):
```unknown
MULTIVI.deregister_manager()
```

Example 211 (unknown):
```unknown
MULTIVI.differential_accessibility()
```

Example 212 (unknown):
```unknown
MULTIVI.differential_expression()
```

Example 213 (unknown):
```unknown
MULTIVI.get_anndata_manager()
```

Example 214 (unknown):
```unknown
MULTIVI.get_elbo()
```

Example 215 (unknown):
```unknown
MULTIVI.get_from_registry()
```

Example 216 (unknown):
```unknown
MULTIVI.get_latent_representation()
```

Example 217 (unknown):
```unknown
MULTIVI.get_library_size_factors()
```

Example 218 (unknown):
```unknown
MULTIVI.get_marginal_ll()
```

Example 219 (unknown):
```unknown
MULTIVI.get_normalized_accessibility()
```

Example 220 (unknown):
```unknown
MULTIVI.get_normalized_expression()
```

Example 221 (unknown):
```unknown
MULTIVI.get_protein_foreground_probability()
```

Example 222 (unknown):
```unknown
MULTIVI.get_reconstruction_error()
```

Example 223 (unknown):
```unknown
MULTIVI.get_region_factors()
```

Example 224 (unknown):
```unknown
MULTIVI.get_setup_arg()
```

Example 225 (unknown):
```unknown
MULTIVI.get_state_registry()
```

Example 226 (unknown):
```unknown
MULTIVI.get_var_names()
```

Example 227 (unknown):
```unknown
MULTIVI.load()
```

Example 228 (unknown):
```unknown
MULTIVI.load_query_data()
```

Example 229 (unknown):
```unknown
MULTIVI.load_registry()
```

Example 230 (python):
```python
MULTIVI.minify_adata()
```

Example 231 (unknown):
```unknown
MULTIVI.minify_mudata()
```

Example 232 (unknown):
```unknown
MULTIVI.prepare_query_anndata()
```

Example 233 (unknown):
```unknown
MULTIVI.prepare_query_mudata()
```

Example 234 (unknown):
```unknown
MULTIVI.register_manager()
```

Example 235 (unknown):
```unknown
MULTIVI.save()
```

Example 236 (unknown):
```unknown
MULTIVI.setup_anndata()
```

Example 237 (unknown):
```unknown
MULTIVI.setup_mudata()
```

Example 238 (unknown):
```unknown
MULTIVI.to_device()
```

Example 239 (unknown):
```unknown
MULTIVI.train()
```

Example 240 (unknown):
```unknown
MULTIVI.transfer_fields()
```

Example 241 (unknown):
```unknown
MULTIVI.update_setup_method_args()
```

Example 242 (unknown):
```unknown
MULTIVI.view_anndata_setup()
```

Example 243 (unknown):
```unknown
MULTIVI.view_registry()
```

Example 244 (unknown):
```unknown
MULTIVI.view_setup_args()
```

Example 245 (unknown):
```unknown
MULTIVI.view_setup_method_args()
```

---

## scvi.model.base.SemisupervisedTrainingMixin — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.SemisupervisedTrainingMixin.html

**Contents:**
- scvi.model.base.SemisupervisedTrainingMixin
- Contents
- scvi.model.base.SemisupervisedTrainingMixin#
- Methods table#
- Methods#

General purpose semisupervised train, predict and interoperability methods.

get_ranked_features([adata, attrs])

Get the ranked gene list based on highest attributions.

predict([adata, indices, soft, batch_size, ...])

Return cell label predictions.

shap_adata_predict(X)

SHAP Operator (gives soft predictions gives data X)

shap_predict([adata, indices, shap_args])

Run SHAP interpreter for a trained model and gives back shap values

train([max_epochs, n_samples_per_label, ...])

Get the ranked gene list based on highest attributions.

adata (AnnData | MuData | None (default: None)) – AnnData or MuData object that has been registered via corresponding setup method in model class.

attrs (numpy.ndarray) – Attributions matrix.

pandas.DataFrame A pandas dataframe containing the ranked attributions for each gene

Return cell label predictions.

adata (default: None) – AnnData or MuData object that has been registered via corresponding setup method in model class.

indices (default: None) – Return probabilities for each class label.

soft (default: False) – If True, returns per class probabilities

batch_size (default: None) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

use_posterior_mean (default: True) – If True, uses the mean of the posterior distribution to predict celltype labels. Otherwise, uses a sample from the posterior distribution - this means that the predictions will be stochastic.

ig_interpretability (default: False) – If True, run the integrated circuits interpretability per sample and returns a score matrix, in which for each sample we score each gene for its contribution to the sample prediction

ig_args (default: None) – Keyword args for IntegratedGradients

dataloader (default: None) – An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of Tensor with keys as expected by the model. If None, a dataloader is created from adata.

SHAP Operator (gives soft predictions gives data X)

Run SHAP interpreter for a trained model and gives back shap values

max_epochs (int | None (default: None)) – Number of passes through the dataset for semisupervised training.

n_samples_per_label (float | None (default: None)) – Number of subsamples for each label class to sample per epoch. By default, there is no label subsampling.

check_val_every_n_epoch (int | None (default: None)) – Frequency with which metrics are computed on the data for validation set for both the unsupervised and semisupervised trainers. If you’d like a different frequency for the semisupervised trainer, set check_val_every_n_epoch in semisupervised_train_kwargs.

train_size (float (default: 0.9)) – Size of training set in the range [0.0, 1.0].

validation_size (float | None (default: None)) – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set.

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

batch_size (int (default: 128)) – Minibatch size to use during training.

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices (int | list[int] | str (default: 'auto')) – The devices to use. Can be set to a non-negative index (int or str), a sequence of device indices (list or comma-separated str), the value -1 to indicate all available devices, or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then devices will be set to the first available device.

adversarial_classifier (bool | None (default: None)) – Whether to use adversarial classifier in the latent space. This helps mixing when there are missing proteins in any of the batches. Defaults to True is missing proteins are detected.

datasplitter_kwargs (dict | None (default: None)) – Additional keyword arguments passed into SemiSupervisedDataSplitter.

plan_kwargs (dict | None (default: None)) – Keyword args for SemiSupervisedTrainingPlan. Keyword arguments passed to train() will overwrite values present in plan_kwargs, when appropriate.

datamodule (LightningDataModule | None (default: None)) – EXPERIMENTAL A LightningDataModule instance to use for training in place of the default DataSplitter. Can only be passed in if the model was not initialized with AnnData.

**trainer_kwargs – Other keyword args for Trainer.

scvi.model.base.UnsupervisedTrainingMixin

scvi.model.base.PyroSviTrainMixin

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
SemisupervisedTrainingMixin
```

Example 2 (unknown):
```unknown
SemisupervisedTrainingMixin.get_ranked_features()
```

Example 3 (unknown):
```unknown
SemisupervisedTrainingMixin.predict()
```

Example 4 (python):
```python
SemisupervisedTrainingMixin.shap_adata_predict()
```

Example 5 (unknown):
```unknown
SemisupervisedTrainingMixin.shap_predict()
```

Example 6 (unknown):
```unknown
SemisupervisedTrainingMixin.train()
```

Example 7 (unknown):
```unknown
get_ranked_features
```

Example 8 (python):
```python
shap_adata_predict
```

Example 9 (unknown):
```unknown
shap_predict
```

Example 10 (unknown):
```unknown
>>> attrs_df = model.get_ranked_features(attrs)
```

Example 11 (unknown):
```unknown
>>> attrs_df = model.get_ranked_features(attrs)
```

Example 12 (unknown):
```unknown
SemiSupervisedDataSplitter
```

Example 13 (unknown):
```unknown
SemiSupervisedTrainingPlan
```

Example 14 (unknown):
```unknown
LightningDataModule
```

Example 15 (unknown):
```unknown
EXPERIMENTAL
```

Example 16 (unknown):
```unknown
LightningDataModule
```

Example 17 (unknown):
```unknown
DataSplitter
```

Example 18 (unknown):
```unknown
SemisupervisedTrainingMixin
```

Example 19 (unknown):
```unknown
SemisupervisedTrainingMixin.get_ranked_features()
```

Example 20 (unknown):
```unknown
SemisupervisedTrainingMixin.predict()
```

Example 21 (python):
```python
SemisupervisedTrainingMixin.shap_adata_predict()
```

Example 22 (unknown):
```unknown
SemisupervisedTrainingMixin.shap_predict()
```

Example 23 (unknown):
```unknown
SemisupervisedTrainingMixin.train()
```

---

## scvi.model.base.RNASeqMixin — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.RNASeqMixin.html

**Contents:**
- scvi.model.base.RNASeqMixin
- Contents
- scvi.model.base.RNASeqMixin#
- Methods table#
- Methods#

General purpose methods for RNA-seq analysis.

differential_expression([adata, groupby, ...])

A unified method for differential expression analysis.

get_feature_correlation_matrix([adata, ...])

Generate gene-gene correlation matrix using scvi uncertainty and expression.

get_importance_weights(adata, indices, qz, ...)

Computes importance weights for the given samples.

get_latent_library_size([adata, indices, ...])

Returns the latent library size for each cell.

get_likelihood_parameters([adata, indices, ...])

Estimates for the parameters of the likelihood \(p(x \mid z)\).

get_normalized_expression([adata, indices, ...])

Returns the normalized (decoded) gene expression.

posterior_predictive_sample([adata, ...])

Generate predictive samples from the posterior predictive distribution.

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

Estimates for the parameters of the likelihood \(p(x \mid z)\).

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (list[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

n_samples (int | None (default: 1)) – Number of posterior samples to use for estimation.

give_mean (bool | None (default: False)) – Return expected value of parameters or a samples

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

dataloader (Iterator[dict[str, Tensor | None]] | None (default: None)) – An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of Tensor with keys as expected by the model. If None, a dataloader is created from adata.

**data_loader_kwargs – Keyword args for data loader.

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

scvi.model.base.VAEMixin

scvi.model.base.ArchesMixin

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
RNASeqMixin
```

Example 2 (unknown):
```unknown
RNASeqMixin.differential_expression()
```

Example 3 (unknown):
```unknown
RNASeqMixin.get_feature_correlation_matrix()
```

Example 4 (unknown):
```unknown
RNASeqMixin.get_importance_weights()
```

Example 5 (unknown):
```unknown
RNASeqMixin.get_latent_library_size()
```

Example 6 (unknown):
```unknown
RNASeqMixin.get_likelihood_parameters()
```

Example 7 (unknown):
```unknown
RNASeqMixin.get_normalized_expression()
```

Example 8 (unknown):
```unknown
RNASeqMixin.posterior_predictive_sample()
```

Example 9 (unknown):
```unknown
differential_expression
```

Example 10 (unknown):
```unknown
get_feature_correlation_matrix
```

Example 11 (unknown):
```unknown
get_importance_weights
```

Example 12 (unknown):
```unknown
get_latent_library_size
```

Example 13 (unknown):
```unknown
get_likelihood_parameters
```

Example 14 (unknown):
```unknown
get_normalized_expression
```

Example 15 (unknown):
```unknown
posterior_predictive_sample
```

Example 16 (unknown):
```unknown
pandas.DataFrame.query()
```

Example 17 (unknown):
```unknown
setup_anndata
```

Example 18 (unknown):
```unknown
'importance'
```

Example 19 (unknown):
```unknown
filter_outlier_cells()
```

Example 20 (unknown):
```unknown
get_importance_weights()
```

Example 21 (unknown):
```unknown
scvi.model.base.DifferentialComputation.get_bayes_factors()
```

Example 22 (unknown):
```unknown
Distribution
```

Example 23 (unknown):
```unknown
Distribution
```

Example 24 (unknown):
```unknown
'importance'
```

Example 25 (unknown):
```unknown
get_importance_weights()
```

Example 26 (unknown):
```unknown
scvi.settings.batch_size
```

Example 27 (unknown):
```unknown
BaseModelClass._make_data_loader
```

Example 28 (unknown):
```unknown
(n_obs, n_vars)
```

Example 29 (unknown):
```unknown
n_samples == 1
```

Example 30 (unknown):
```unknown
(n_obs, n_vars, n_samples)
```

Example 31 (unknown):
```unknown
RNASeqMixin
```

Example 32 (unknown):
```unknown
RNASeqMixin.differential_expression()
```

Example 33 (unknown):
```unknown
RNASeqMixin.get_feature_correlation_matrix()
```

Example 34 (unknown):
```unknown
RNASeqMixin.get_importance_weights()
```

Example 35 (unknown):
```unknown
RNASeqMixin.get_latent_library_size()
```

Example 36 (unknown):
```unknown
RNASeqMixin.get_likelihood_parameters()
```

Example 37 (unknown):
```unknown
RNASeqMixin.get_normalized_expression()
```

Example 38 (unknown):
```unknown
RNASeqMixin.posterior_predictive_sample()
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

Example 75 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 76 (unknown):
```unknown
AnnDataManager
```

Example 77 (unknown):
```unknown
AnnDataManager
```

Example 78 (unknown):
```unknown
setup_anndata()
```

Example 79 (unknown):
```unknown
AnnDataManager
```

Example 80 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 81 (unknown):
```unknown
AnnDataManager
```

Example 82 (unknown):
```unknown
AnnDataManager
```

Example 83 (unknown):
```unknown
LightningDataModule
```

Example 84 (unknown):
```unknown
EXPERIMENTAL
```

Example 85 (unknown):
```unknown
LightningDataModule
```

Example 86 (unknown):
```unknown
DataSplitter
```

Example 87 (unknown):
```unknown
register_manager()
```

Example 88 (unknown):
```unknown
AnnDataManager
```

Example 89 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 90 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 91 (unknown):
```unknown
setup_anndata
```

Example 92 (unknown):
```unknown
transfer_fields()
```

Example 93 (unknown):
```unknown
BaseModelClass
```

Example 94 (python):
```python
BaseModelClass.adata
```

Example 95 (python):
```python
BaseModelClass.adata_manager
```

Example 96 (unknown):
```unknown
BaseModelClass.device
```

Example 97 (unknown):
```unknown
BaseModelClass.get_normalized_function_name
```

Example 98 (unknown):
```unknown
BaseModelClass.history
```

Example 99 (unknown):
```unknown
BaseModelClass.is_trained
```

Example 100 (unknown):
```unknown
BaseModelClass.registry
```

Example 101 (unknown):
```unknown
BaseModelClass.summary_string
```

Example 102 (unknown):
```unknown
BaseModelClass.test_indices
```

Example 103 (unknown):
```unknown
BaseModelClass.train_indices
```

Example 104 (unknown):
```unknown
BaseModelClass.validation_indices
```

Example 105 (unknown):
```unknown
BaseModelClass.convert_legacy_save()
```

Example 106 (unknown):
```unknown
BaseModelClass.data_registry()
```

Example 107 (unknown):
```unknown
BaseModelClass.deregister_manager()
```

Example 108 (unknown):
```unknown
BaseModelClass.get_anndata_manager()
```

Example 109 (unknown):
```unknown
BaseModelClass.get_from_registry()
```

Example 110 (unknown):
```unknown
BaseModelClass.get_normalized_expression()
```

Example 111 (unknown):
```unknown
BaseModelClass.get_setup_arg()
```

Example 112 (unknown):
```unknown
BaseModelClass.get_state_registry()
```

Example 113 (unknown):
```unknown
BaseModelClass.get_var_names()
```

Example 114 (unknown):
```unknown
BaseModelClass.load()
```

Example 115 (unknown):
```unknown
BaseModelClass.load_registry()
```

Example 116 (unknown):
```unknown
BaseModelClass.register_manager()
```

Example 117 (unknown):
```unknown
BaseModelClass.save()
```

Example 118 (unknown):
```unknown
BaseModelClass.setup_anndata()
```

Example 119 (unknown):
```unknown
BaseModelClass.to_device()
```

Example 120 (unknown):
```unknown
BaseModelClass.train()
```

Example 121 (unknown):
```unknown
BaseModelClass.transfer_fields()
```

Example 122 (unknown):
```unknown
BaseModelClass.update_setup_method_args()
```

Example 123 (unknown):
```unknown
BaseModelClass.view_anndata_setup()
```

Example 124 (unknown):
```unknown
BaseModelClass.view_registry()
```

Example 125 (unknown):
```unknown
BaseModelClass.view_setup_args()
```

Example 126 (unknown):
```unknown
BaseModelClass.view_setup_method_args()
```

---

## scvi.model.base.PyroJitGuideWarmup — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.PyroJitGuideWarmup.html

**Contents:**
- scvi.model.base.PyroJitGuideWarmup
- Contents
- scvi.model.base.PyroJitGuideWarmup#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

A callback to warmup a Pyro guide.

This helps initialize all the relevant parameters by running one minibatch through the Pyro model.

Identifier for the state of the callback.

load_state_dict(state_dict)

Called when loading a checkpoint, implement to reload callback state given callback's state_dict.

on_after_backward(trainer, pl_module)

Called after loss.backward() and before optimizers are stepped.

on_before_backward(trainer, pl_module, loss)

Called before loss.backward().

on_before_optimizer_step(trainer, pl_module, ...)

Called before optimizer.step().

on_before_zero_grad(trainer, pl_module, ...)

Called before optimizer.zero_grad().

on_exception(trainer, pl_module, exception)

Called when any trainer execution is interrupted by an exception.

on_fit_end(trainer, pl_module)

Called when fit ends.

on_fit_start(trainer, pl_module)

Called when fit begins.

on_load_checkpoint(trainer, pl_module, ...)

Called when loading a model checkpoint, use to reload state.

on_predict_batch_end(trainer, pl_module, ...)

Called when the predict batch ends.

on_predict_batch_start(trainer, pl_module, ...)

Called when the predict batch begins.

on_predict_end(trainer, pl_module)

Called when predict ends.

on_predict_epoch_end(trainer, pl_module)

Called when the predict epoch ends.

on_predict_epoch_start(trainer, pl_module)

Called when the predict epoch begins.

on_predict_start(trainer, pl_module)

Called when the predict begins.

on_sanity_check_end(trainer, pl_module)

Called when the validation sanity check ends.

on_sanity_check_start(trainer, pl_module)

Called when the validation sanity check starts.

on_save_checkpoint(trainer, pl_module, ...)

Called when saving a checkpoint to give you a chance to store anything else you might want to save.

on_test_batch_end(trainer, pl_module, ...[, ...])

Called when the test batch ends.

on_test_batch_start(trainer, pl_module, ...)

Called when the test batch begins.

on_test_end(trainer, pl_module)

Called when the test ends.

on_test_epoch_end(trainer, pl_module)

Called when the test epoch ends.

on_test_epoch_start(trainer, pl_module)

Called when the test epoch begins.

on_test_start(trainer, pl_module)

Called when the test begins.

on_train_batch_end(trainer, pl_module, ...)

Called when the train batch ends.

on_train_batch_start(trainer, pl_module, ...)

Called when the train batch begins.

on_train_end(trainer, pl_module)

Called when the train ends.

on_train_epoch_end(trainer, pl_module)

Called when the train epoch ends.

on_train_epoch_start(trainer, pl_module)

Called when the train epoch begins.

on_train_start(trainer, pl_module)

Way to warmup Pyro Guide in an automated way.

on_validation_batch_end(trainer, pl_module, ...)

Called when the validation batch ends.

on_validation_batch_start(trainer, ...[, ...])

Called when the validation batch begins.

on_validation_end(trainer, pl_module)

Called when the validation loop ends.

on_validation_epoch_end(trainer, pl_module)

Called when the val epoch ends.

on_validation_epoch_start(trainer, pl_module)

Called when the val epoch begins.

on_validation_start(trainer, pl_module)

Called when the validation loop begins.

setup(trainer, pl_module, stage)

Called when fit, validate, test, predict, or tune begins.

Called when saving a checkpoint, implement to generate callback's state_dict.

teardown(trainer, pl_module, stage)

Called when fit, validate, test, predict, or tune ends.

Identifier for the state of the callback.

Used to store and retrieve a callback’s state from the checkpoint dictionary by checkpoint["callbacks"][state_key]. Implementations of a callback need to provide a unique state key if 1) the callback has state and 2) it is desired to maintain the state of multiple instances of that callback.

Called when loading a checkpoint, implement to reload callback state given callback’s state_dict.

state_dict (dict[str, Any]) – the callback state returned by state_dict.

Called after loss.backward() and before optimizers are stepped.

Called before loss.backward().

Called before optimizer.step().

Called before optimizer.zero_grad().

Called when any trainer execution is interrupted by an exception.

Called when fit ends.

Called when fit begins.

Called when loading a model checkpoint, use to reload state.

trainer (Trainer) – the current Trainer instance.

pl_module (LightningModule) – the current LightningModule instance.

checkpoint (dict[str, Any]) – the full checkpoint dictionary that got loaded by the Trainer.

Called when the predict batch ends.

Called when the predict batch begins.

Called when predict ends.

Called when the predict epoch ends.

Called when the predict epoch begins.

Called when the predict begins.

Called when the validation sanity check ends.

Called when the validation sanity check starts.

Called when saving a checkpoint to give you a chance to store anything else you might want to save.

trainer (Trainer) – the current Trainer instance.

pl_module (LightningModule) – the current LightningModule instance.

checkpoint (dict[str, Any]) – the checkpoint dictionary that will be saved.

Called when the test batch ends.

Called when the test batch begins.

Called when the test ends.

Called when the test epoch ends.

Called when the test epoch begins.

Called when the test begins.

Called when the train batch ends.

The value outputs["loss"] here will be the normalized value w.r.t accumulate_grad_batches of the loss returned from training_step.

Called when the train batch begins.

Called when the train ends.

Called when the train epoch ends.

To access all batch outputs at the end of the epoch, you can cache step outputs as an attribute of the lightning.pytorch.core.LightningModule and access them in this hook:

Called when the train epoch begins.

Way to warmup Pyro Guide in an automated way.

Also device agnostic.

Called when the validation batch ends.

Called when the validation batch begins.

Called when the validation loop ends.

Called when the val epoch ends.

Called when the val epoch begins.

Called when the validation loop begins.

Called when fit, validate, test, predict, or tune begins.

Called when saving a checkpoint, implement to generate callback’s state_dict.

A dictionary containing callback state.

Called when fit, validate, test, predict, or tune ends.

scvi.model.base.PyroSampleMixin

scvi.model.base.PyroModelGuideWarmup

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
PyroJitGuideWarmup
```

Example 2 (unknown):
```unknown
PyroJitGuideWarmup.state_key
```

Example 3 (unknown):
```unknown
PyroJitGuideWarmup.load_state_dict()
```

Example 4 (unknown):
```unknown
PyroJitGuideWarmup.on_after_backward()
```

Example 5 (unknown):
```unknown
PyroJitGuideWarmup.on_before_backward()
```

Example 6 (unknown):
```unknown
PyroJitGuideWarmup.on_before_optimizer_step()
```

Example 7 (unknown):
```unknown
PyroJitGuideWarmup.on_before_zero_grad()
```

Example 8 (unknown):
```unknown
PyroJitGuideWarmup.on_exception()
```

Example 9 (unknown):
```unknown
PyroJitGuideWarmup.on_fit_end()
```

Example 10 (unknown):
```unknown
PyroJitGuideWarmup.on_fit_start()
```

Example 11 (unknown):
```unknown
PyroJitGuideWarmup.on_load_checkpoint()
```

Example 12 (unknown):
```unknown
PyroJitGuideWarmup.on_predict_batch_end()
```

Example 13 (unknown):
```unknown
PyroJitGuideWarmup.on_predict_batch_start()
```

Example 14 (unknown):
```unknown
PyroJitGuideWarmup.on_predict_end()
```

Example 15 (unknown):
```unknown
PyroJitGuideWarmup.on_predict_epoch_end()
```

Example 16 (unknown):
```unknown
PyroJitGuideWarmup.on_predict_epoch_start()
```

Example 17 (unknown):
```unknown
PyroJitGuideWarmup.on_predict_start()
```

Example 18 (unknown):
```unknown
PyroJitGuideWarmup.on_sanity_check_end()
```

Example 19 (unknown):
```unknown
PyroJitGuideWarmup.on_sanity_check_start()
```

Example 20 (unknown):
```unknown
PyroJitGuideWarmup.on_save_checkpoint()
```

Example 21 (unknown):
```unknown
PyroJitGuideWarmup.on_test_batch_end()
```

Example 22 (unknown):
```unknown
PyroJitGuideWarmup.on_test_batch_start()
```

Example 23 (unknown):
```unknown
PyroJitGuideWarmup.on_test_end()
```

Example 24 (unknown):
```unknown
PyroJitGuideWarmup.on_test_epoch_end()
```

Example 25 (unknown):
```unknown
PyroJitGuideWarmup.on_test_epoch_start()
```

Example 26 (unknown):
```unknown
PyroJitGuideWarmup.on_test_start()
```

Example 27 (unknown):
```unknown
PyroJitGuideWarmup.on_train_batch_end()
```

Example 28 (unknown):
```unknown
PyroJitGuideWarmup.on_train_batch_start()
```

Example 29 (unknown):
```unknown
PyroJitGuideWarmup.on_train_end()
```

Example 30 (unknown):
```unknown
PyroJitGuideWarmup.on_train_epoch_end()
```

Example 31 (unknown):
```unknown
PyroJitGuideWarmup.on_train_epoch_start()
```

Example 32 (unknown):
```unknown
PyroJitGuideWarmup.on_train_start()
```

Example 33 (unknown):
```unknown
PyroJitGuideWarmup.on_validation_batch_end()
```

Example 34 (unknown):
```unknown
PyroJitGuideWarmup.on_validation_batch_start()
```

Example 35 (unknown):
```unknown
PyroJitGuideWarmup.on_validation_end()
```

Example 36 (unknown):
```unknown
PyroJitGuideWarmup.on_validation_epoch_end()
```

Example 37 (unknown):
```unknown
PyroJitGuideWarmup.on_validation_epoch_start()
```

Example 38 (unknown):
```unknown
PyroJitGuideWarmup.on_validation_start()
```

Example 39 (unknown):
```unknown
PyroJitGuideWarmup.setup()
```

Example 40 (unknown):
```unknown
PyroJitGuideWarmup.state_dict()
```

Example 41 (unknown):
```unknown
PyroJitGuideWarmup.teardown()
```

Example 42 (unknown):
```unknown
load_state_dict
```

Example 43 (unknown):
```unknown
on_after_backward
```

Example 44 (unknown):
```unknown
loss.backward()
```

Example 45 (unknown):
```unknown
on_before_backward
```

Example 46 (unknown):
```unknown
loss.backward()
```

Example 47 (unknown):
```unknown
on_before_optimizer_step
```

Example 48 (unknown):
```unknown
optimizer.step()
```

Example 49 (unknown):
```unknown
on_before_zero_grad
```

Example 50 (unknown):
```unknown
optimizer.zero_grad()
```

Example 51 (unknown):
```unknown
on_exception
```

Example 52 (unknown):
```unknown
on_fit_start
```

Example 53 (unknown):
```unknown
on_load_checkpoint
```

Example 54 (unknown):
```unknown
on_predict_batch_end
```

Example 55 (unknown):
```unknown
on_predict_batch_start
```

Example 56 (unknown):
```unknown
on_predict_end
```

Example 57 (unknown):
```unknown
on_predict_epoch_end
```

Example 58 (unknown):
```unknown
on_predict_epoch_start
```

Example 59 (unknown):
```unknown
on_predict_start
```

Example 60 (unknown):
```unknown
on_sanity_check_end
```

Example 61 (unknown):
```unknown
on_sanity_check_start
```

Example 62 (unknown):
```unknown
on_save_checkpoint
```

Example 63 (unknown):
```unknown
on_test_batch_end
```

Example 64 (unknown):
```unknown
on_test_batch_start
```

Example 65 (unknown):
```unknown
on_test_end
```

Example 66 (unknown):
```unknown
on_test_epoch_end
```

Example 67 (unknown):
```unknown
on_test_epoch_start
```

Example 68 (unknown):
```unknown
on_test_start
```

Example 69 (unknown):
```unknown
on_train_batch_end
```

Example 70 (unknown):
```unknown
on_train_batch_start
```

Example 71 (unknown):
```unknown
on_train_end
```

Example 72 (unknown):
```unknown
on_train_epoch_end
```

Example 73 (unknown):
```unknown
on_train_epoch_start
```

Example 74 (unknown):
```unknown
on_train_start
```

Example 75 (unknown):
```unknown
on_validation_batch_end
```

Example 76 (unknown):
```unknown
on_validation_batch_start
```

Example 77 (unknown):
```unknown
on_validation_end
```

Example 78 (unknown):
```unknown
on_validation_epoch_end
```

Example 79 (unknown):
```unknown
on_validation_epoch_start
```

Example 80 (unknown):
```unknown
on_validation_start
```

Example 81 (unknown):
```unknown
checkpoint["callbacks"][state_key]
```

Example 82 (unknown):
```unknown
loss.backward()
```

Example 83 (unknown):
```unknown
loss.backward()
```

Example 84 (unknown):
```unknown
optimizer.step()
```

Example 85 (unknown):
```unknown
optimizer.zero_grad()
```

Example 86 (unknown):
```unknown
LightningModule
```

Example 87 (unknown):
```unknown
LightningModule
```

Example 88 (unknown):
```unknown
LightningModule
```

Example 89 (unknown):
```unknown
LightningModule
```

Example 90 (unknown):
```unknown
outputs["loss"]
```

Example 91 (unknown):
```unknown
accumulate_grad_batches
```

Example 92 (unknown):
```unknown
training_step
```

Example 93 (unknown):
```unknown
lightning.pytorch.core.LightningModule
```

Example 94 (python):
```python
class MyLightningModule(L.LightningModule):
    def __init__(self):
        super().__init__()
        self.training_step_outputs = []

    def training_step(self):
        loss = ...
        self.training_step_outputs.append(loss)
        return loss


class MyCallback(L.Callback):
    def on_train_epoch_end(self, trainer, pl_module):
        # do something with all training_step outputs, for example:
        epoch_mean = torch.stack(pl_module.training_step_outputs).mean()
        pl_module.log("training_epoch_mean", epoch_mean)
        # free up the memory
        pl_module.training_step_outputs.clear()
```

Example 95 (python):
```python
class MyLightningModule(L.LightningModule):
    def __init__(self):
        super().__init__()
        self.training_step_outputs = []

    def training_step(self):
        loss = ...
        self.training_step_outputs.append(loss)
        return loss


class MyCallback(L.Callback):
    def on_train_epoch_end(self, trainer, pl_module):
        # do something with all training_step outputs, for example:
        epoch_mean = torch.stack(pl_module.training_step_outputs).mean()
        pl_module.log("training_epoch_mean", epoch_mean)
        # free up the memory
        pl_module.training_step_outputs.clear()
```

Example 96 (unknown):
```unknown
PyroJitGuideWarmup
```

Example 97 (unknown):
```unknown
PyroJitGuideWarmup.state_key
```

Example 98 (unknown):
```unknown
PyroJitGuideWarmup.load_state_dict()
```

Example 99 (unknown):
```unknown
PyroJitGuideWarmup.on_after_backward()
```

Example 100 (unknown):
```unknown
PyroJitGuideWarmup.on_before_backward()
```

Example 101 (unknown):
```unknown
PyroJitGuideWarmup.on_before_optimizer_step()
```

Example 102 (unknown):
```unknown
PyroJitGuideWarmup.on_before_zero_grad()
```

Example 103 (unknown):
```unknown
PyroJitGuideWarmup.on_exception()
```

Example 104 (unknown):
```unknown
PyroJitGuideWarmup.on_fit_end()
```

Example 105 (unknown):
```unknown
PyroJitGuideWarmup.on_fit_start()
```

Example 106 (unknown):
```unknown
PyroJitGuideWarmup.on_load_checkpoint()
```

Example 107 (unknown):
```unknown
PyroJitGuideWarmup.on_predict_batch_end()
```

Example 108 (unknown):
```unknown
PyroJitGuideWarmup.on_predict_batch_start()
```

Example 109 (unknown):
```unknown
PyroJitGuideWarmup.on_predict_end()
```

Example 110 (unknown):
```unknown
PyroJitGuideWarmup.on_predict_epoch_end()
```

Example 111 (unknown):
```unknown
PyroJitGuideWarmup.on_predict_epoch_start()
```

Example 112 (unknown):
```unknown
PyroJitGuideWarmup.on_predict_start()
```

Example 113 (unknown):
```unknown
PyroJitGuideWarmup.on_sanity_check_end()
```

Example 114 (unknown):
```unknown
PyroJitGuideWarmup.on_sanity_check_start()
```

Example 115 (unknown):
```unknown
PyroJitGuideWarmup.on_save_checkpoint()
```

Example 116 (unknown):
```unknown
PyroJitGuideWarmup.on_test_batch_end()
```

Example 117 (unknown):
```unknown
PyroJitGuideWarmup.on_test_batch_start()
```

Example 118 (unknown):
```unknown
PyroJitGuideWarmup.on_test_end()
```

Example 119 (unknown):
```unknown
PyroJitGuideWarmup.on_test_epoch_end()
```

Example 120 (unknown):
```unknown
PyroJitGuideWarmup.on_test_epoch_start()
```

Example 121 (unknown):
```unknown
PyroJitGuideWarmup.on_test_start()
```

Example 122 (unknown):
```unknown
PyroJitGuideWarmup.on_train_batch_end()
```

Example 123 (unknown):
```unknown
PyroJitGuideWarmup.on_train_batch_start()
```

Example 124 (unknown):
```unknown
PyroJitGuideWarmup.on_train_end()
```

Example 125 (unknown):
```unknown
PyroJitGuideWarmup.on_train_epoch_end()
```

Example 126 (unknown):
```unknown
PyroJitGuideWarmup.on_train_epoch_start()
```

Example 127 (unknown):
```unknown
PyroJitGuideWarmup.on_train_start()
```

Example 128 (unknown):
```unknown
PyroJitGuideWarmup.on_validation_batch_end()
```

Example 129 (unknown):
```unknown
PyroJitGuideWarmup.on_validation_batch_start()
```

Example 130 (unknown):
```unknown
PyroJitGuideWarmup.on_validation_end()
```

Example 131 (unknown):
```unknown
PyroJitGuideWarmup.on_validation_epoch_end()
```

Example 132 (unknown):
```unknown
PyroJitGuideWarmup.on_validation_epoch_start()
```

Example 133 (unknown):
```unknown
PyroJitGuideWarmup.on_validation_start()
```

Example 134 (unknown):
```unknown
PyroJitGuideWarmup.setup()
```

Example 135 (unknown):
```unknown
PyroJitGuideWarmup.state_dict()
```

Example 136 (unknown):
```unknown
PyroJitGuideWarmup.teardown()
```

---

## scvi.model.base.BaseMinifiedModeModelClass — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.BaseMinifiedModeModelClass.html

**Contents:**
- scvi.model.base.BaseMinifiedModeModelClass
- Contents
- scvi.model.base.BaseMinifiedModeModelClass#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Abstract base class for scvi-tools models that can handle minified data.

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

minify_adata([minified_data_type, ...])

Minify the model's adata.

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

Minify the model’s adata.

Minifies the AnnData object associated with the model according to the method specified by minified_data_type and registers the new fields with the model’s AnnDataManager. This also sets the minified_data_type attribute of the underlying BaseModuleClass instance.

minified_data_type (Literal['latent_posterior_parameters'] (default: 'latent_posterior_parameters')) – Method for minifying the data. One of the following: "latent_posterior_parameters": Store the latent posterior mean and variance inobsm using the keys use_latent_qzm_key and use_latent_qzv_key. "latent_posterior_parameters_with_counts": Store the latent posterior mean andvariance in obsm using the keys use_latent_qzm_key and use_latent_qzv_key, and the raw count data in X.

Method for minifying the data. One of the following:

obsm using the keys use_latent_qzm_key and use_latent_qzv_key.

variance in obsm using the keys use_latent_qzm_key and use_latent_qzv_key, and the raw count data in X.

use_latent_qzm_key (str (default: 'X_latent_qzm')) – Key to use for storing the latent posterior mean in obsm when minified_data_type is "latent_posterior".

use_latent_qzv_key (str (default: 'X_latent_qzv')) – Key to use for storing the latent posterior variance in obsm when minified_data_type is "latent_posterior".

The modification is not done inplace – instead the model is assigned a new (minified) version of the AnnData.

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

scvi.model.base.BaseModelClass

scvi.model.base.VAEMixin

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
BaseMinifiedModeModelClass
```

Example 2 (python):
```python
BaseMinifiedModeModelClass.adata
```

Example 3 (python):
```python
BaseMinifiedModeModelClass.adata_manager
```

Example 4 (unknown):
```unknown
BaseMinifiedModeModelClass.device
```

Example 5 (unknown):
```unknown
BaseMinifiedModeModelClass.get_normalized_function_name
```

Example 6 (unknown):
```unknown
BaseMinifiedModeModelClass.history
```

Example 7 (unknown):
```unknown
BaseMinifiedModeModelClass.is_trained
```

Example 8 (unknown):
```unknown
BaseMinifiedModeModelClass.minified_data_type
```

Example 9 (unknown):
```unknown
BaseMinifiedModeModelClass.registry
```

Example 10 (unknown):
```unknown
BaseMinifiedModeModelClass.summary_string
```

Example 11 (unknown):
```unknown
BaseMinifiedModeModelClass.test_indices
```

Example 12 (unknown):
```unknown
BaseMinifiedModeModelClass.train_indices
```

Example 13 (unknown):
```unknown
BaseMinifiedModeModelClass.validation_indices
```

Example 14 (unknown):
```unknown
BaseMinifiedModeModelClass.convert_legacy_save()
```

Example 15 (unknown):
```unknown
BaseMinifiedModeModelClass.data_registry()
```

Example 16 (unknown):
```unknown
BaseMinifiedModeModelClass.deregister_manager()
```

Example 17 (unknown):
```unknown
BaseMinifiedModeModelClass.get_anndata_manager()
```

Example 18 (unknown):
```unknown
BaseMinifiedModeModelClass.get_from_registry()
```

Example 19 (unknown):
```unknown
BaseMinifiedModeModelClass.get_normalized_expression()
```

Example 20 (unknown):
```unknown
BaseMinifiedModeModelClass.get_setup_arg()
```

Example 21 (unknown):
```unknown
BaseMinifiedModeModelClass.get_state_registry()
```

Example 22 (unknown):
```unknown
BaseMinifiedModeModelClass.get_var_names()
```

Example 23 (unknown):
```unknown
BaseMinifiedModeModelClass.load()
```

Example 24 (unknown):
```unknown
BaseMinifiedModeModelClass.load_registry()
```

Example 25 (python):
```python
BaseMinifiedModeModelClass.minify_adata()
```

Example 26 (unknown):
```unknown
BaseMinifiedModeModelClass.register_manager()
```

Example 27 (unknown):
```unknown
BaseMinifiedModeModelClass.save()
```

Example 28 (unknown):
```unknown
BaseMinifiedModeModelClass.setup_anndata()
```

Example 29 (unknown):
```unknown
BaseMinifiedModeModelClass.to_device()
```

Example 30 (unknown):
```unknown
BaseMinifiedModeModelClass.train()
```

Example 31 (unknown):
```unknown
BaseMinifiedModeModelClass.transfer_fields()
```

Example 32 (unknown):
```unknown
BaseMinifiedModeModelClass.update_setup_method_args()
```

Example 33 (unknown):
```unknown
BaseMinifiedModeModelClass.view_anndata_setup()
```

Example 34 (unknown):
```unknown
BaseMinifiedModeModelClass.view_registry()
```

Example 35 (unknown):
```unknown
BaseMinifiedModeModelClass.view_setup_args()
```

Example 36 (unknown):
```unknown
BaseMinifiedModeModelClass.view_setup_method_args()
```

Example 37 (python):
```python
adata_manager
```

Example 38 (unknown):
```unknown
get_normalized_function_name
```

Example 39 (unknown):
```unknown
minified_data_type
```

Example 40 (unknown):
```unknown
summary_string
```

Example 41 (unknown):
```unknown
test_indices
```

Example 42 (unknown):
```unknown
train_indices
```

Example 43 (unknown):
```unknown
validation_indices
```

Example 44 (unknown):
```unknown
convert_legacy_save
```

Example 45 (unknown):
```unknown
data_registry
```

Example 46 (unknown):
```unknown
deregister_manager
```

Example 47 (unknown):
```unknown
AnnDataManager
```

Example 48 (unknown):
```unknown
get_anndata_manager
```

Example 49 (unknown):
```unknown
AnnDataManager
```

Example 50 (unknown):
```unknown
get_from_registry
```

Example 51 (unknown):
```unknown
get_normalized_expression
```

Example 52 (unknown):
```unknown
get_setup_arg
```

Example 53 (unknown):
```unknown
get_state_registry
```

Example 54 (unknown):
```unknown
get_var_names
```

Example 55 (unknown):
```unknown
load_registry
```

Example 56 (python):
```python
minify_adata
```

Example 57 (unknown):
```unknown
register_manager
```

Example 58 (unknown):
```unknown
AnnDataManager
```

Example 59 (unknown):
```unknown
setup_anndata
```

Example 60 (unknown):
```unknown
transfer_fields
```

Example 61 (unknown):
```unknown
update_setup_method_args
```

Example 62 (unknown):
```unknown
view_anndata_setup
```

Example 63 (unknown):
```unknown
view_registry
```

Example 64 (unknown):
```unknown
view_setup_args
```

Example 65 (unknown):
```unknown
view_setup_method_args
```

Example 66 (unknown):
```unknown
output_dir_path
```

Example 67 (unknown):
```unknown
self.data_registry
```

Example 68 (unknown):
```unknown
AnnDataManager
```

Example 69 (unknown):
```unknown
AnnDataManager
```

Example 70 (unknown):
```unknown
AnnDataManager
```

Example 71 (unknown):
```unknown
AnnDataManager
```

Example 72 (unknown):
```unknown
AnnDataManager
```

Example 73 (unknown):
```unknown
self._validate_anndata
```

Example 74 (unknown):
```unknown
LightningDataModule
```

Example 75 (unknown):
```unknown
EXPERIMENTAL
```

Example 76 (unknown):
```unknown
LightningDataModule
```

Example 77 (unknown):
```unknown
DataSplitter
```

Example 78 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 79 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 80 (unknown):
```unknown
minified_data_type
```

Example 81 (unknown):
```unknown
AnnDataManager
```

Example 82 (unknown):
```unknown
minified_data_type
```

Example 83 (unknown):
```unknown
BaseModuleClass
```

Example 84 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 85 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 86 (unknown):
```unknown
"latent_posterior_parameters"
```

Example 87 (unknown):
```unknown
use_latent_qzm_key
```

Example 88 (unknown):
```unknown
use_latent_qzv_key
```

Example 89 (unknown):
```unknown
"latent_posterior_parameters_with_counts"
```

Example 90 (unknown):
```unknown
use_latent_qzm_key
```

Example 91 (unknown):
```unknown
use_latent_qzv_key
```

Example 92 (unknown):
```unknown
'X_latent_qzm'
```

Example 93 (unknown):
```unknown
minified_data_type
```

Example 94 (unknown):
```unknown
"latent_posterior"
```

Example 95 (unknown):
```unknown
'X_latent_qzv'
```

Example 96 (unknown):
```unknown
minified_data_type
```

Example 97 (unknown):
```unknown
"latent_posterior"
```

Example 98 (unknown):
```unknown
AnnDataManager
```

Example 99 (unknown):
```unknown
AnnDataManager
```

Example 100 (unknown):
```unknown
setup_anndata()
```

Example 101 (unknown):
```unknown
AnnDataManager
```

Example 102 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 103 (unknown):
```unknown
AnnDataManager
```

Example 104 (unknown):
```unknown
AnnDataManager
```

Example 105 (unknown):
```unknown
LightningDataModule
```

Example 106 (unknown):
```unknown
EXPERIMENTAL
```

Example 107 (unknown):
```unknown
LightningDataModule
```

Example 108 (unknown):
```unknown
DataSplitter
```

Example 109 (unknown):
```unknown
register_manager()
```

Example 110 (unknown):
```unknown
AnnDataManager
```

Example 111 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 112 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 113 (unknown):
```unknown
setup_anndata
```

Example 114 (unknown):
```unknown
transfer_fields()
```

Example 115 (unknown):
```unknown
BaseMinifiedModeModelClass
```

Example 116 (python):
```python
BaseMinifiedModeModelClass.adata
```

Example 117 (python):
```python
BaseMinifiedModeModelClass.adata_manager
```

Example 118 (unknown):
```unknown
BaseMinifiedModeModelClass.device
```

Example 119 (unknown):
```unknown
BaseMinifiedModeModelClass.get_normalized_function_name
```

Example 120 (unknown):
```unknown
BaseMinifiedModeModelClass.history
```

Example 121 (unknown):
```unknown
BaseMinifiedModeModelClass.is_trained
```

Example 122 (unknown):
```unknown
BaseMinifiedModeModelClass.minified_data_type
```

Example 123 (unknown):
```unknown
BaseMinifiedModeModelClass.registry
```

Example 124 (unknown):
```unknown
BaseMinifiedModeModelClass.summary_string
```

Example 125 (unknown):
```unknown
BaseMinifiedModeModelClass.test_indices
```

Example 126 (unknown):
```unknown
BaseMinifiedModeModelClass.train_indices
```

Example 127 (unknown):
```unknown
BaseMinifiedModeModelClass.validation_indices
```

Example 128 (unknown):
```unknown
BaseMinifiedModeModelClass.convert_legacy_save()
```

Example 129 (unknown):
```unknown
BaseMinifiedModeModelClass.data_registry()
```

Example 130 (unknown):
```unknown
BaseMinifiedModeModelClass.deregister_manager()
```

Example 131 (unknown):
```unknown
BaseMinifiedModeModelClass.get_anndata_manager()
```

Example 132 (unknown):
```unknown
BaseMinifiedModeModelClass.get_from_registry()
```

Example 133 (unknown):
```unknown
BaseMinifiedModeModelClass.get_normalized_expression()
```

Example 134 (unknown):
```unknown
BaseMinifiedModeModelClass.get_setup_arg()
```

Example 135 (unknown):
```unknown
BaseMinifiedModeModelClass.get_state_registry()
```

Example 136 (unknown):
```unknown
BaseMinifiedModeModelClass.get_var_names()
```

Example 137 (unknown):
```unknown
BaseMinifiedModeModelClass.load()
```

Example 138 (unknown):
```unknown
BaseMinifiedModeModelClass.load_registry()
```

Example 139 (python):
```python
BaseMinifiedModeModelClass.minify_adata()
```

Example 140 (unknown):
```unknown
BaseMinifiedModeModelClass.register_manager()
```

Example 141 (unknown):
```unknown
BaseMinifiedModeModelClass.save()
```

Example 142 (unknown):
```unknown
BaseMinifiedModeModelClass.setup_anndata()
```

Example 143 (unknown):
```unknown
BaseMinifiedModeModelClass.to_device()
```

Example 144 (unknown):
```unknown
BaseMinifiedModeModelClass.train()
```

Example 145 (unknown):
```unknown
BaseMinifiedModeModelClass.transfer_fields()
```

Example 146 (unknown):
```unknown
BaseMinifiedModeModelClass.update_setup_method_args()
```

Example 147 (unknown):
```unknown
BaseMinifiedModeModelClass.view_anndata_setup()
```

Example 148 (unknown):
```unknown
BaseMinifiedModeModelClass.view_registry()
```

Example 149 (unknown):
```unknown
BaseMinifiedModeModelClass.view_setup_args()
```

Example 150 (unknown):
```unknown
BaseMinifiedModeModelClass.view_setup_method_args()
```

---

## scvi.model.base.PyroModelGuideWarmup — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.PyroModelGuideWarmup.html

**Contents:**
- scvi.model.base.PyroModelGuideWarmup
- Contents
- scvi.model.base.PyroModelGuideWarmup#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

A callback to warmup a Pyro guide and model.

This helps initialize all the relevant parameters by running one minibatch through the Pyro model. This warmup occurs on the CPU.

Identifier for the state of the callback.

load_state_dict(state_dict)

Called when loading a checkpoint, implement to reload callback state given callback's state_dict.

on_after_backward(trainer, pl_module)

Called after loss.backward() and before optimizers are stepped.

on_before_backward(trainer, pl_module, loss)

Called before loss.backward().

on_before_optimizer_step(trainer, pl_module, ...)

Called before optimizer.step().

on_before_zero_grad(trainer, pl_module, ...)

Called before optimizer.zero_grad().

on_exception(trainer, pl_module, exception)

Called when any trainer execution is interrupted by an exception.

on_fit_end(trainer, pl_module)

Called when fit ends.

on_fit_start(trainer, pl_module)

Called when fit begins.

on_load_checkpoint(trainer, pl_module, ...)

Called when loading a model checkpoint, use to reload state.

on_predict_batch_end(trainer, pl_module, ...)

Called when the predict batch ends.

on_predict_batch_start(trainer, pl_module, ...)

Called when the predict batch begins.

on_predict_end(trainer, pl_module)

Called when predict ends.

on_predict_epoch_end(trainer, pl_module)

Called when the predict epoch ends.

on_predict_epoch_start(trainer, pl_module)

Called when the predict epoch begins.

on_predict_start(trainer, pl_module)

Called when the predict begins.

on_sanity_check_end(trainer, pl_module)

Called when the validation sanity check ends.

on_sanity_check_start(trainer, pl_module)

Called when the validation sanity check starts.

on_save_checkpoint(trainer, pl_module, ...)

Called when saving a checkpoint to give you a chance to store anything else you might want to save.

on_test_batch_end(trainer, pl_module, ...[, ...])

Called when the test batch ends.

on_test_batch_start(trainer, pl_module, ...)

Called when the test batch begins.

on_test_end(trainer, pl_module)

Called when the test ends.

on_test_epoch_end(trainer, pl_module)

Called when the test epoch ends.

on_test_epoch_start(trainer, pl_module)

Called when the test epoch begins.

on_test_start(trainer, pl_module)

Called when the test begins.

on_train_batch_end(trainer, pl_module, ...)

Called when the train batch ends.

on_train_batch_start(trainer, pl_module, ...)

Called when the train batch begins.

on_train_end(trainer, pl_module)

Called when the train ends.

on_train_epoch_end(trainer, pl_module)

Called when the train epoch ends.

on_train_epoch_start(trainer, pl_module)

Called when the train epoch begins.

on_train_start(trainer, pl_module)

Called when the train begins.

on_validation_batch_end(trainer, pl_module, ...)

Called when the validation batch ends.

on_validation_batch_start(trainer, ...[, ...])

Called when the validation batch begins.

on_validation_end(trainer, pl_module)

Called when the validation loop ends.

on_validation_epoch_end(trainer, pl_module)

Called when the val epoch ends.

on_validation_epoch_start(trainer, pl_module)

Called when the val epoch begins.

on_validation_start(trainer, pl_module)

Called when the validation loop begins.

setup(trainer, pl_module[, stage])

Way to warmup Pyro Model and Guide in an automated way.

Called when saving a checkpoint, implement to generate callback's state_dict.

teardown(trainer, pl_module, stage)

Called when fit, validate, test, predict, or tune ends.

Identifier for the state of the callback.

Used to store and retrieve a callback’s state from the checkpoint dictionary by checkpoint["callbacks"][state_key]. Implementations of a callback need to provide a unique state key if 1) the callback has state and 2) it is desired to maintain the state of multiple instances of that callback.

Called when loading a checkpoint, implement to reload callback state given callback’s state_dict.

state_dict (dict[str, Any]) – the callback state returned by state_dict.

Called after loss.backward() and before optimizers are stepped.

Called before loss.backward().

Called before optimizer.step().

Called before optimizer.zero_grad().

Called when any trainer execution is interrupted by an exception.

Called when fit ends.

Called when fit begins.

Called when loading a model checkpoint, use to reload state.

trainer (Trainer) – the current Trainer instance.

pl_module (LightningModule) – the current LightningModule instance.

checkpoint (dict[str, Any]) – the full checkpoint dictionary that got loaded by the Trainer.

Called when the predict batch ends.

Called when the predict batch begins.

Called when predict ends.

Called when the predict epoch ends.

Called when the predict epoch begins.

Called when the predict begins.

Called when the validation sanity check ends.

Called when the validation sanity check starts.

Called when saving a checkpoint to give you a chance to store anything else you might want to save.

trainer (Trainer) – the current Trainer instance.

pl_module (LightningModule) – the current LightningModule instance.

checkpoint (dict[str, Any]) – the checkpoint dictionary that will be saved.

Called when the test batch ends.

Called when the test batch begins.

Called when the test ends.

Called when the test epoch ends.

Called when the test epoch begins.

Called when the test begins.

Called when the train batch ends.

The value outputs["loss"] here will be the normalized value w.r.t accumulate_grad_batches of the loss returned from training_step.

Called when the train batch begins.

Called when the train ends.

Called when the train epoch ends.

To access all batch outputs at the end of the epoch, you can cache step outputs as an attribute of the lightning.pytorch.core.LightningModule and access them in this hook:

Called when the train epoch begins.

Called when the train begins.

Called when the validation batch ends.

Called when the validation batch begins.

Called when the validation loop ends.

Called when the val epoch ends.

Called when the val epoch begins.

Called when the validation loop begins.

Way to warmup Pyro Model and Guide in an automated way.

Setup occurs before any device movement, so params are initialized on CPU.

Called when saving a checkpoint, implement to generate callback’s state_dict.

A dictionary containing callback state.

Called when fit, validate, test, predict, or tune ends.

scvi.model.base.PyroJitGuideWarmup

scvi.model.base.DifferentialComputation

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
PyroModelGuideWarmup
```

Example 2 (unknown):
```unknown
PyroModelGuideWarmup.state_key
```

Example 3 (unknown):
```unknown
PyroModelGuideWarmup.load_state_dict()
```

Example 4 (unknown):
```unknown
PyroModelGuideWarmup.on_after_backward()
```

Example 5 (unknown):
```unknown
PyroModelGuideWarmup.on_before_backward()
```

Example 6 (unknown):
```unknown
PyroModelGuideWarmup.on_before_optimizer_step()
```

Example 7 (unknown):
```unknown
PyroModelGuideWarmup.on_before_zero_grad()
```

Example 8 (unknown):
```unknown
PyroModelGuideWarmup.on_exception()
```

Example 9 (unknown):
```unknown
PyroModelGuideWarmup.on_fit_end()
```

Example 10 (unknown):
```unknown
PyroModelGuideWarmup.on_fit_start()
```

Example 11 (unknown):
```unknown
PyroModelGuideWarmup.on_load_checkpoint()
```

Example 12 (unknown):
```unknown
PyroModelGuideWarmup.on_predict_batch_end()
```

Example 13 (unknown):
```unknown
PyroModelGuideWarmup.on_predict_batch_start()
```

Example 14 (unknown):
```unknown
PyroModelGuideWarmup.on_predict_end()
```

Example 15 (unknown):
```unknown
PyroModelGuideWarmup.on_predict_epoch_end()
```

Example 16 (unknown):
```unknown
PyroModelGuideWarmup.on_predict_epoch_start()
```

Example 17 (unknown):
```unknown
PyroModelGuideWarmup.on_predict_start()
```

Example 18 (unknown):
```unknown
PyroModelGuideWarmup.on_sanity_check_end()
```

Example 19 (unknown):
```unknown
PyroModelGuideWarmup.on_sanity_check_start()
```

Example 20 (unknown):
```unknown
PyroModelGuideWarmup.on_save_checkpoint()
```

Example 21 (unknown):
```unknown
PyroModelGuideWarmup.on_test_batch_end()
```

Example 22 (unknown):
```unknown
PyroModelGuideWarmup.on_test_batch_start()
```

Example 23 (unknown):
```unknown
PyroModelGuideWarmup.on_test_end()
```

Example 24 (unknown):
```unknown
PyroModelGuideWarmup.on_test_epoch_end()
```

Example 25 (unknown):
```unknown
PyroModelGuideWarmup.on_test_epoch_start()
```

Example 26 (unknown):
```unknown
PyroModelGuideWarmup.on_test_start()
```

Example 27 (unknown):
```unknown
PyroModelGuideWarmup.on_train_batch_end()
```

Example 28 (unknown):
```unknown
PyroModelGuideWarmup.on_train_batch_start()
```

Example 29 (unknown):
```unknown
PyroModelGuideWarmup.on_train_end()
```

Example 30 (unknown):
```unknown
PyroModelGuideWarmup.on_train_epoch_end()
```

Example 31 (unknown):
```unknown
PyroModelGuideWarmup.on_train_epoch_start()
```

Example 32 (unknown):
```unknown
PyroModelGuideWarmup.on_train_start()
```

Example 33 (unknown):
```unknown
PyroModelGuideWarmup.on_validation_batch_end()
```

Example 34 (unknown):
```unknown
PyroModelGuideWarmup.on_validation_batch_start()
```

Example 35 (unknown):
```unknown
PyroModelGuideWarmup.on_validation_end()
```

Example 36 (unknown):
```unknown
PyroModelGuideWarmup.on_validation_epoch_end()
```

Example 37 (unknown):
```unknown
PyroModelGuideWarmup.on_validation_epoch_start()
```

Example 38 (unknown):
```unknown
PyroModelGuideWarmup.on_validation_start()
```

Example 39 (unknown):
```unknown
PyroModelGuideWarmup.setup()
```

Example 40 (unknown):
```unknown
PyroModelGuideWarmup.state_dict()
```

Example 41 (unknown):
```unknown
PyroModelGuideWarmup.teardown()
```

Example 42 (unknown):
```unknown
load_state_dict
```

Example 43 (unknown):
```unknown
on_after_backward
```

Example 44 (unknown):
```unknown
loss.backward()
```

Example 45 (unknown):
```unknown
on_before_backward
```

Example 46 (unknown):
```unknown
loss.backward()
```

Example 47 (unknown):
```unknown
on_before_optimizer_step
```

Example 48 (unknown):
```unknown
optimizer.step()
```

Example 49 (unknown):
```unknown
on_before_zero_grad
```

Example 50 (unknown):
```unknown
optimizer.zero_grad()
```

Example 51 (unknown):
```unknown
on_exception
```

Example 52 (unknown):
```unknown
on_fit_start
```

Example 53 (unknown):
```unknown
on_load_checkpoint
```

Example 54 (unknown):
```unknown
on_predict_batch_end
```

Example 55 (unknown):
```unknown
on_predict_batch_start
```

Example 56 (unknown):
```unknown
on_predict_end
```

Example 57 (unknown):
```unknown
on_predict_epoch_end
```

Example 58 (unknown):
```unknown
on_predict_epoch_start
```

Example 59 (unknown):
```unknown
on_predict_start
```

Example 60 (unknown):
```unknown
on_sanity_check_end
```

Example 61 (unknown):
```unknown
on_sanity_check_start
```

Example 62 (unknown):
```unknown
on_save_checkpoint
```

Example 63 (unknown):
```unknown
on_test_batch_end
```

Example 64 (unknown):
```unknown
on_test_batch_start
```

Example 65 (unknown):
```unknown
on_test_end
```

Example 66 (unknown):
```unknown
on_test_epoch_end
```

Example 67 (unknown):
```unknown
on_test_epoch_start
```

Example 68 (unknown):
```unknown
on_test_start
```

Example 69 (unknown):
```unknown
on_train_batch_end
```

Example 70 (unknown):
```unknown
on_train_batch_start
```

Example 71 (unknown):
```unknown
on_train_end
```

Example 72 (unknown):
```unknown
on_train_epoch_end
```

Example 73 (unknown):
```unknown
on_train_epoch_start
```

Example 74 (unknown):
```unknown
on_train_start
```

Example 75 (unknown):
```unknown
on_validation_batch_end
```

Example 76 (unknown):
```unknown
on_validation_batch_start
```

Example 77 (unknown):
```unknown
on_validation_end
```

Example 78 (unknown):
```unknown
on_validation_epoch_end
```

Example 79 (unknown):
```unknown
on_validation_epoch_start
```

Example 80 (unknown):
```unknown
on_validation_start
```

Example 81 (unknown):
```unknown
checkpoint["callbacks"][state_key]
```

Example 82 (unknown):
```unknown
loss.backward()
```

Example 83 (unknown):
```unknown
loss.backward()
```

Example 84 (unknown):
```unknown
optimizer.step()
```

Example 85 (unknown):
```unknown
optimizer.zero_grad()
```

Example 86 (unknown):
```unknown
LightningModule
```

Example 87 (unknown):
```unknown
LightningModule
```

Example 88 (unknown):
```unknown
LightningModule
```

Example 89 (unknown):
```unknown
LightningModule
```

Example 90 (unknown):
```unknown
outputs["loss"]
```

Example 91 (unknown):
```unknown
accumulate_grad_batches
```

Example 92 (unknown):
```unknown
training_step
```

Example 93 (unknown):
```unknown
lightning.pytorch.core.LightningModule
```

Example 94 (python):
```python
class MyLightningModule(L.LightningModule):
    def __init__(self):
        super().__init__()
        self.training_step_outputs = []

    def training_step(self):
        loss = ...
        self.training_step_outputs.append(loss)
        return loss


class MyCallback(L.Callback):
    def on_train_epoch_end(self, trainer, pl_module):
        # do something with all training_step outputs, for example:
        epoch_mean = torch.stack(pl_module.training_step_outputs).mean()
        pl_module.log("training_epoch_mean", epoch_mean)
        # free up the memory
        pl_module.training_step_outputs.clear()
```

Example 95 (python):
```python
class MyLightningModule(L.LightningModule):
    def __init__(self):
        super().__init__()
        self.training_step_outputs = []

    def training_step(self):
        loss = ...
        self.training_step_outputs.append(loss)
        return loss


class MyCallback(L.Callback):
    def on_train_epoch_end(self, trainer, pl_module):
        # do something with all training_step outputs, for example:
        epoch_mean = torch.stack(pl_module.training_step_outputs).mean()
        pl_module.log("training_epoch_mean", epoch_mean)
        # free up the memory
        pl_module.training_step_outputs.clear()
```

Example 96 (unknown):
```unknown
PyroModelGuideWarmup
```

Example 97 (unknown):
```unknown
PyroModelGuideWarmup.state_key
```

Example 98 (unknown):
```unknown
PyroModelGuideWarmup.load_state_dict()
```

Example 99 (unknown):
```unknown
PyroModelGuideWarmup.on_after_backward()
```

Example 100 (unknown):
```unknown
PyroModelGuideWarmup.on_before_backward()
```

Example 101 (unknown):
```unknown
PyroModelGuideWarmup.on_before_optimizer_step()
```

Example 102 (unknown):
```unknown
PyroModelGuideWarmup.on_before_zero_grad()
```

Example 103 (unknown):
```unknown
PyroModelGuideWarmup.on_exception()
```

Example 104 (unknown):
```unknown
PyroModelGuideWarmup.on_fit_end()
```

Example 105 (unknown):
```unknown
PyroModelGuideWarmup.on_fit_start()
```

Example 106 (unknown):
```unknown
PyroModelGuideWarmup.on_load_checkpoint()
```

Example 107 (unknown):
```unknown
PyroModelGuideWarmup.on_predict_batch_end()
```

Example 108 (unknown):
```unknown
PyroModelGuideWarmup.on_predict_batch_start()
```

Example 109 (unknown):
```unknown
PyroModelGuideWarmup.on_predict_end()
```

Example 110 (unknown):
```unknown
PyroModelGuideWarmup.on_predict_epoch_end()
```

Example 111 (unknown):
```unknown
PyroModelGuideWarmup.on_predict_epoch_start()
```

Example 112 (unknown):
```unknown
PyroModelGuideWarmup.on_predict_start()
```

Example 113 (unknown):
```unknown
PyroModelGuideWarmup.on_sanity_check_end()
```

Example 114 (unknown):
```unknown
PyroModelGuideWarmup.on_sanity_check_start()
```

Example 115 (unknown):
```unknown
PyroModelGuideWarmup.on_save_checkpoint()
```

Example 116 (unknown):
```unknown
PyroModelGuideWarmup.on_test_batch_end()
```

Example 117 (unknown):
```unknown
PyroModelGuideWarmup.on_test_batch_start()
```

Example 118 (unknown):
```unknown
PyroModelGuideWarmup.on_test_end()
```

Example 119 (unknown):
```unknown
PyroModelGuideWarmup.on_test_epoch_end()
```

Example 120 (unknown):
```unknown
PyroModelGuideWarmup.on_test_epoch_start()
```

Example 121 (unknown):
```unknown
PyroModelGuideWarmup.on_test_start()
```

Example 122 (unknown):
```unknown
PyroModelGuideWarmup.on_train_batch_end()
```

Example 123 (unknown):
```unknown
PyroModelGuideWarmup.on_train_batch_start()
```

Example 124 (unknown):
```unknown
PyroModelGuideWarmup.on_train_end()
```

Example 125 (unknown):
```unknown
PyroModelGuideWarmup.on_train_epoch_end()
```

Example 126 (unknown):
```unknown
PyroModelGuideWarmup.on_train_epoch_start()
```

Example 127 (unknown):
```unknown
PyroModelGuideWarmup.on_train_start()
```

Example 128 (unknown):
```unknown
PyroModelGuideWarmup.on_validation_batch_end()
```

Example 129 (unknown):
```unknown
PyroModelGuideWarmup.on_validation_batch_start()
```

Example 130 (unknown):
```unknown
PyroModelGuideWarmup.on_validation_end()
```

Example 131 (unknown):
```unknown
PyroModelGuideWarmup.on_validation_epoch_end()
```

Example 132 (unknown):
```unknown
PyroModelGuideWarmup.on_validation_epoch_start()
```

Example 133 (unknown):
```unknown
PyroModelGuideWarmup.on_validation_start()
```

Example 134 (unknown):
```unknown
PyroModelGuideWarmup.setup()
```

Example 135 (unknown):
```unknown
PyroModelGuideWarmup.state_dict()
```

Example 136 (unknown):
```unknown
PyroModelGuideWarmup.teardown()
```

---

## scvi.model.base.UnsupervisedTrainingMixin — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.UnsupervisedTrainingMixin.html

**Contents:**
- scvi.model.base.UnsupervisedTrainingMixin
- Contents
- scvi.model.base.UnsupervisedTrainingMixin#
- Methods table#
- Methods#

General purpose unsupervised train method.

train([max_epochs, accelerator, devices, ...])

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

scvi.model.base.ArchesMixin

scvi.model.base.SemisupervisedTrainingMixin

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
UnsupervisedTrainingMixin
```

Example 2 (unknown):
```unknown
UnsupervisedTrainingMixin.train()
```

Example 3 (unknown):
```unknown
get_max_epochs_heuristic()
```

Example 4 (unknown):
```unknown
DataSplitter
```

Example 5 (unknown):
```unknown
1 - train_size
```

Example 6 (unknown):
```unknown
train_size + validation_size < 1
```

Example 7 (unknown):
```unknown
DataSplitter
```

Example 8 (unknown):
```unknown
validation_size
```

Example 9 (unknown):
```unknown
DataSplitter
```

Example 10 (unknown):
```unknown
EXPERIMENTAL
```

Example 11 (unknown):
```unknown
DataSplitter
```

Example 12 (unknown):
```unknown
DataSplitter
```

Example 13 (unknown):
```unknown
DataSplitter
```

Example 14 (unknown):
```unknown
TrainingPlan
```

Example 15 (unknown):
```unknown
LightningDataModule
```

Example 16 (unknown):
```unknown
EXPERIMENTAL
```

Example 17 (unknown):
```unknown
LightningDataModule
```

Example 18 (unknown):
```unknown
DataSplitter
```

Example 19 (unknown):
```unknown
UnsupervisedTrainingMixin
```

Example 20 (unknown):
```unknown
UnsupervisedTrainingMixin.train()
```

---

## scvi.model.base.VAEMixin — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.VAEMixin.html

**Contents:**
- scvi.model.base.VAEMixin
- Contents
- scvi.model.base.VAEMixin#
- Methods table#
- Methods#

Universal variational auto-encoder (VAE) methods.

get_elbo([adata, indices, batch_size, ...])

Compute the evidence lower bound (ELBO) on the data.

get_latent_representation([adata, indices, ...])

Compute the latent representation of the data.

get_marginal_ll([adata, indices, ...])

Compute the marginal log-likehood of the data.

get_reconstruction_error([adata, indices, ...])

Compute the reconstruction error on the data.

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

scvi.model.base.BaseMinifiedModeModelClass

scvi.model.base.RNASeqMixin

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
VAEMixin.get_elbo()
```

Example 2 (unknown):
```unknown
VAEMixin.get_latent_representation()
```

Example 3 (unknown):
```unknown
VAEMixin.get_marginal_ll()
```

Example 4 (unknown):
```unknown
VAEMixin.get_reconstruction_error()
```

Example 5 (unknown):
```unknown
get_latent_representation
```

Example 6 (unknown):
```unknown
get_marginal_ll
```

Example 7 (unknown):
```unknown
get_reconstruction_error
```

Example 8 (unknown):
```unknown
scvi.settings.batch_size
```

Example 9 (unknown):
```unknown
return_dist
```

Example 10 (unknown):
```unknown
scvi.settings.batch_size
```

Example 11 (unknown):
```unknown
(n_obs, n_latent)
```

Example 12 (unknown):
```unknown
return_dist
```

Example 13 (unknown):
```unknown
(n_obs, n_latent)
```

Example 14 (unknown):
```unknown
marginal_ll
```

Example 15 (unknown):
```unknown
scvi.settings.batch_size
```

Example 16 (unknown):
```unknown
marginal_ll
```

Example 17 (unknown):
```unknown
scvi.settings.batch_size
```

Example 18 (unknown):
```unknown
VAEMixin.get_elbo()
```

Example 19 (unknown):
```unknown
VAEMixin.get_latent_representation()
```

Example 20 (unknown):
```unknown
VAEMixin.get_marginal_ll()
```

Example 21 (unknown):
```unknown
VAEMixin.get_reconstruction_error()
```

---

## scvi.model.base.DifferentialComputation — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.DifferentialComputation.html

**Contents:**
- scvi.model.base.DifferentialComputation
- Contents
- scvi.model.base.DifferentialComputation#
- Methods table#
- Methods#

Unified class for differential computation.

This class takes a function from a model like SCVI or TOTALVI and takes outputs from this function with respect to the adata input and computed Bayes factors as described in [Lopez et al., 2018], [Xu et al., 2021], or [Boyeau et al., 2019].

model_fn (Callable) – Callable in model API to get values from.

representation_fn (Callable) – Callable providing latent representations, e.g., get_latent_representation(), for scVI.

adata_manager (AnnDataManager) – AnnDataManager created by setup_anndata().

filter_outlier_cells(selection)

Filters out cells that are outliers in the representation space.

get_bayes_factors(idx1, idx2[, mode, ...])

A unified method for differential expression inference.

process_selection(selection)

If selection is a mask, convert it to indices.

scale_sampler(selection[, ...])

Samples the posterior scale using the variational posterior distribution.

Filters out cells that are outliers in the representation space.

A unified method for differential expression inference.

The 'vanilla' mode follows protocol described in [Lopez et al., 2018] and [Xu et al., 2021].

In this case, we perform hypothesis testing based on the hypotheses.

DE can then be based on the study of the Bayes factors

The 'change' mode (described in [Boyeau et al., 2019]).

This mode consists of estimating an effect size random variable (e.g., log fold-change) and performing Bayesian hypothesis testing on this variable. The change_fn function computes the effect size variable \(r\) based on two inputs corresponding to the posterior quantities (e.g., normalized expression) in both populations.

To characterize the region \(R_1\), which induces DE, the user has two choices.

A common case is when the region \([-\delta, \delta]\) does not induce differential expression. If the user specifies a threshold delta, we suppose that \(R_1 = \mathbb{R} \setminus [-\delta, \delta]\)

Specify an specific indicator function:

Decision-making can then be based on the estimates of

Both modes require to sample the posterior distributions. To that purpose, we sample the posterior in the following way:

The posterior is sampled n_samples_overall times for each subpopulation.

For computational efficiency (posterior sampling is quite expensive), instead of comparing the obtained samples element-wise, we can permute posterior samples. Remember that computing the Bayes Factor requires sampling \(q(z_A \mid x_A)\) and \(q(z_B \mid x_B)\).

Currently, the code covers several batch handling configurations:

If use_observed_batches=True, then batch are considered as observations and cells’ normalized means are conditioned on real batch observations.

If case (cell group 1) and control (cell group 2) are conditioned on the same batch ids. This requires set(batchid1) == set(batchid2) or batchid1 == batchid2 === None.

If case and control are conditioned on different batch ids that do not intersect i.e., set(batchid1) != set(batchid2) and len(set(batchid1).intersection(set(batchid2))) == 0.

This function does not cover other cases yet and will warn users in such cases.

mode (Literal['vanilla', 'change'] (default: 'change')) – one of [“vanilla”, “change”]

idx1 (list[bool] | ndarray) – bool array masking subpopulation cells 1. Should be True where cell is from associated population

idx2 (list[bool] | ndarray) – bool array masking subpopulation cells 2. Should be True where cell is from associated population

batchid1 (Sequence[int | float | str] | None (default: None)) – List of batch ids for which you want to perform DE Analysis for subpopulation 1. By default, all ids are taken into account

batchid2 (Sequence[int | float | str] | None (default: None)) – List of batch ids for which you want to perform DE Analysis for subpopulation 2. By default, all ids are taken into account

use_observed_batches (bool | None (default: False)) – Whether posterior values are conditioned on observed batches

n_samples_overall (int (default: 5000)) – Number of overall posterior samples

use_permutation (bool (default: False)) – Activates step 2 described above. Simply formulated, pairs obtained from posterior sampling will be randomly permuted so that the number of pairs used to compute Bayes Factors becomes m_permutation.

m_permutation (int (default: 10000)) – Number of times we will “mix” posterior samples in step 2. Only makes sense when use_permutation=True

change_fn (str | Callable | None (default: None)) – function computing effect size based on both posterior values

m1_domain_fn (Callable | None (default: None)) – custom indicator function of effect size regions inducing differential expression

delta (float | None (default: 0.5)) – specific case of region inducing differential expression. In this case, we suppose that \(R \setminus [-\delta, \delta]\) does not induce differential expression (LFC case). If the provided value is None, then a proper threshold is determined from the distribution of LFCs accross genes.

pseudocounts (float | None (default: None)) – pseudocount offset used for the mode change. When None, observations from non-expressed genes are used to estimate its value.

threshold_counts (float (default: 0.01)) – mean expression threshold in a group to consider a gene as non-expressed

test_mode (Literal['two', 'three'] (default: 'three')) – consider down- and up-regulated genes seperately (three) or all genes together (two)

cred_interval_lvls (list[float] | ndarray | None (default: None)) – List of credible interval levels to compute for the posterior LFC distribution

Differential expression properties

If selection is a mask, convert it to indices.

Samples the posterior scale using the variational posterior distribution.

selection (list[bool] | ndarray) – Mask or list of cell ids to select

n_samples_overall (int | None (default: 5000)) – Number of samples in total per batch (fill either n_samples_total or n_samples_per_cell)

n_samples_per_cell (int | None (default: None)) – Number of time we sample from each observation per batch (fill either n_samples_total or n_samples_per_cell)

batchid (Sequence[int | float | str] | None (default: None)) – Biological batch for which to sample from. Default (None) sample from all batches

use_observed_batches (bool | None (default: False)) – Whether normalized means are conditioned on observed batches or if observed batches are to be used

give_mean (bool | None (default: False)) – Return mean of values

type Dictionary containing: scale Posterior aggregated scale samples of shape (n_samples, n_vars) where n_samples correspond to either: - n_bio_batches * n_cells * n_samples_per_cell or - n_samples_total batch associated batch ids

scvi.model.base.PyroModelGuideWarmup

scvi.model.base.EmbeddingMixin

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
DifferentialComputation
```

Example 2 (unknown):
```unknown
DifferentialComputation.filter_outlier_cells()
```

Example 3 (unknown):
```unknown
DifferentialComputation.get_bayes_factors()
```

Example 4 (unknown):
```unknown
DifferentialComputation.process_selection()
```

Example 5 (unknown):
```unknown
DifferentialComputation.scale_sampler()
```

Example 6 (unknown):
```unknown
get_latent_representation()
```

Example 7 (unknown):
```unknown
AnnDataManager
```

Example 8 (unknown):
```unknown
setup_anndata()
```

Example 9 (unknown):
```unknown
filter_outlier_cells
```

Example 10 (unknown):
```unknown
get_bayes_factors
```

Example 11 (unknown):
```unknown
process_selection
```

Example 12 (unknown):
```unknown
scale_sampler
```

Example 13 (unknown):
```unknown
use_observed_batches=True
```

Example 14 (unknown):
```unknown
set(batchid1) == set(batchid2)
```

Example 15 (unknown):
```unknown
batchid1 == batchid2 === None
```

Example 16 (unknown):
```unknown
set(batchid1) != set(batchid2)
```

Example 17 (unknown):
```unknown
len(set(batchid1).intersection(set(batchid2))) == 0
```

Example 18 (unknown):
```unknown
DifferentialComputation
```

Example 19 (unknown):
```unknown
DifferentialComputation.filter_outlier_cells()
```

Example 20 (unknown):
```unknown
DifferentialComputation.get_bayes_factors()
```

Example 21 (unknown):
```unknown
DifferentialComputation.process_selection()
```

Example 22 (unknown):
```unknown
DifferentialComputation.scale_sampler()
```

---

## scvi.model.utils.get_minified_adata_scrna — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.utils.get_minified_adata_scrna.html

**Contents:**
- scvi.model.utils.get_minified_adata_scrna
- Contents
- scvi.model.utils.get_minified_adata_scrna#

Returns a minified AnnData.

adata_manager (AnnDataManager) – Manager with original AnnData, of which we want to create a minified version.

keep_count_data (bool (default: False)) – If True, the count data is kept in the minified data. If False, the count data is removed.

scvi.criticism.PosteriorPredictiveCheck

scvi._settings.ScviConfig

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
get_minified_adata_scrna()
```

Example 2 (unknown):
```unknown
AnnDataManager
```

Example 3 (python):
```python
get_minified_adata_scrna()
```

---

## scvi.model.CondSCVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.CondSCVI.html

**Contents:**
- scvi.model.CondSCVI
- Contents
- scvi.model.CondSCVI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Conditional version of single-cell Variational Inference.

Used for multi-resolution deconvolution of spatial transcriptomics data [Lopez et al., 2022].

adata (AnnData) – AnnData object that has been registered via setup_anndata().

n_hidden (int (default: 128)) – Number of nodes per hidden layer.

n_latent (int (default: 5)) – Dimensionality of the latent space.

n_layers (int (default: 2)) – Number of hidden layers used for encoder and decoder NNs.

weight_obs (bool (default: False)) – Whether to reweight observations by their inverse proportion (useful for lowly abundant cell types)

dropout_rate (float (default: 0.05)) – Dropout rate for neural networks.

**module_kwargs – Keyword args for VAEC

See further usage examples in the following tutorial:

Multi-resolution deconvolution of spatial transcriptomics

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

differential_expression([adata, groupby, ...])

A unified method for differential expression analysis.

get_anndata_manager(adata[, required])

Retrieves the AnnDataManager for a given AnnData object.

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

get_vamp_prior([adata, p])

Return an empirical prior over the cell-type specific latent space (vamp prior).

get_var_names([legacy_mudata_format])

Variable names of input data.

load(dir_path[, adata, accelerator, device, ...])

Instantiate a model from the saved output.

load_registry(dir_path[, prefix])

Return the full registry saved with the model.

posterior_predictive_sample([adata, ...])

Generate predictive samples from the posterior predictive distribution.

register_manager(adata_manager)

Registers an AnnDataManager instance with this model class.

save(dir_path[, prefix, overwrite, ...])

Save the state of the model.

setup_anndata(adata[, labels_key, layer, ...])

Sets up the AnnData object for this model.

Move model to device.

train([max_epochs, lr, accelerator, ...])

Trains the model using MAP inference.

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

Return an empirical prior over the cell-type specific latent space (vamp prior).

May be used for deconvolution.

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

p (int (default: 10)) – number of clusters in kmeans clustering for cell-type sub-clustering for empirical prior

mean_vprior: np.ndarray(n_labels, p, D) array var_vprior(n_labels, p, D) array

(n_labels, p, D) array

(n_labels, p, D) array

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

labels_key (str | None (default: None)) – key in adata.obs for label information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_labels’]. If None, assigns the same label to all the data.

layer (str | None (default: None)) – if not None, uses this as the key in adata.layers for raw count data.

batch_key (str | None (default: None)) – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

Move model to device.

device (str | int) – Device to move model to. Options: ‘cpu’ for CPU, integer GPU index (eg. 0), or ‘cuda:X’ where X is the GPU index (eg. ‘cuda:0’). See torch.device for more info.

Trains the model using MAP inference.

max_epochs (int (default: 300)) – Number of epochs to train for

lr (float (default: 0.001)) – Learning rate for optimization.

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices (int | list[int] | str (default: 'auto')) – The devices to use. Can be set to a non-negative index (int or str), a sequence of device indices (list or comma-separated str), the value -1 to indicate all available devices, or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then devices will be set to the first available device.

train_size (float (default: 1)) – Size of training set in the range [0.0, 1.0].

validation_size (float | None (default: None)) – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set.

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

batch_size (int (default: 128)) – Minibatch size to use during training.

datasplitter_kwargs (dict | None (default: None)) – Additional keyword arguments passed into DataSplitter.

plan_kwargs (dict | None (default: None)) – Keyword args for TrainingPlan. Keyword arguments passed to train() will overwrite values present in plan_kwargs, when appropriate.

**kwargs – Other keyword args for Trainer.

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

Example 1 (python):
```python
CondSCVI.adata
```

Example 2 (python):
```python
CondSCVI.adata_manager
```

Example 3 (unknown):
```unknown
CondSCVI.device
```

Example 4 (unknown):
```unknown
CondSCVI.get_normalized_function_name
```

Example 5 (unknown):
```unknown
CondSCVI.history
```

Example 6 (unknown):
```unknown
CondSCVI.is_trained
```

Example 7 (unknown):
```unknown
CondSCVI.registry
```

Example 8 (unknown):
```unknown
CondSCVI.summary_string
```

Example 9 (unknown):
```unknown
CondSCVI.test_indices
```

Example 10 (unknown):
```unknown
CondSCVI.train_indices
```

Example 11 (unknown):
```unknown
CondSCVI.validation_indices
```

Example 12 (unknown):
```unknown
CondSCVI.convert_legacy_save()
```

Example 13 (unknown):
```unknown
CondSCVI.data_registry()
```

Example 14 (unknown):
```unknown
CondSCVI.deregister_manager()
```

Example 15 (unknown):
```unknown
CondSCVI.differential_expression()
```

Example 16 (unknown):
```unknown
CondSCVI.get_anndata_manager()
```

Example 17 (unknown):
```unknown
CondSCVI.get_elbo()
```

Example 18 (unknown):
```unknown
CondSCVI.get_feature_correlation_matrix()
```

Example 19 (unknown):
```unknown
CondSCVI.get_from_registry()
```

Example 20 (unknown):
```unknown
CondSCVI.get_importance_weights()
```

Example 21 (unknown):
```unknown
CondSCVI.get_latent_library_size()
```

Example 22 (unknown):
```unknown
CondSCVI.get_latent_representation()
```

Example 23 (unknown):
```unknown
CondSCVI.get_likelihood_parameters()
```

Example 24 (unknown):
```unknown
CondSCVI.get_marginal_ll()
```

Example 25 (unknown):
```unknown
CondSCVI.get_normalized_expression()
```

Example 26 (unknown):
```unknown
CondSCVI.get_reconstruction_error()
```

Example 27 (unknown):
```unknown
CondSCVI.get_setup_arg()
```

Example 28 (unknown):
```unknown
CondSCVI.get_state_registry()
```

Example 29 (unknown):
```unknown
CondSCVI.get_vamp_prior()
```

Example 30 (unknown):
```unknown
CondSCVI.get_var_names()
```

Example 31 (unknown):
```unknown
CondSCVI.load()
```

Example 32 (unknown):
```unknown
CondSCVI.load_registry()
```

Example 33 (unknown):
```unknown
CondSCVI.posterior_predictive_sample()
```

Example 34 (unknown):
```unknown
CondSCVI.register_manager()
```

Example 35 (unknown):
```unknown
CondSCVI.save()
```

Example 36 (unknown):
```unknown
CondSCVI.setup_anndata()
```

Example 37 (unknown):
```unknown
CondSCVI.to_device()
```

Example 38 (unknown):
```unknown
CondSCVI.train()
```

Example 39 (unknown):
```unknown
CondSCVI.transfer_fields()
```

Example 40 (unknown):
```unknown
CondSCVI.update_setup_method_args()
```

Example 41 (unknown):
```unknown
CondSCVI.view_anndata_setup()
```

Example 42 (unknown):
```unknown
CondSCVI.view_registry()
```

Example 43 (unknown):
```unknown
CondSCVI.view_setup_args()
```

Example 44 (unknown):
```unknown
CondSCVI.view_setup_method_args()
```

Example 45 (unknown):
```unknown
setup_anndata()
```

Example 46 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.CondSCVI.setup_anndata(adata, "labels")
>>> vae = scvi.model.CondSCVI(adata)
>>> vae.train()
>>> adata.obsm["X_CondSCVI"] = vae.get_latent_representation()
```

Example 47 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.CondSCVI.setup_anndata(adata, "labels")
>>> vae = scvi.model.CondSCVI(adata)
>>> vae.train()
>>> adata.obsm["X_CondSCVI"] = vae.get_latent_representation()
```

Example 48 (python):
```python
adata_manager
```

Example 49 (unknown):
```unknown
get_normalized_function_name
```

Example 50 (unknown):
```unknown
summary_string
```

Example 51 (unknown):
```unknown
test_indices
```

Example 52 (unknown):
```unknown
train_indices
```

Example 53 (unknown):
```unknown
validation_indices
```

Example 54 (unknown):
```unknown
convert_legacy_save
```

Example 55 (unknown):
```unknown
data_registry
```

Example 56 (unknown):
```unknown
deregister_manager
```

Example 57 (unknown):
```unknown
AnnDataManager
```

Example 58 (unknown):
```unknown
differential_expression
```

Example 59 (unknown):
```unknown
get_anndata_manager
```

Example 60 (unknown):
```unknown
AnnDataManager
```

Example 61 (unknown):
```unknown
get_feature_correlation_matrix
```

Example 62 (unknown):
```unknown
get_from_registry
```

Example 63 (unknown):
```unknown
get_importance_weights
```

Example 64 (unknown):
```unknown
get_latent_library_size
```

Example 65 (unknown):
```unknown
get_latent_representation
```

Example 66 (unknown):
```unknown
get_likelihood_parameters
```

Example 67 (unknown):
```unknown
get_marginal_ll
```

Example 68 (unknown):
```unknown
get_normalized_expression
```

Example 69 (unknown):
```unknown
get_reconstruction_error
```

Example 70 (unknown):
```unknown
get_setup_arg
```

Example 71 (unknown):
```unknown
get_state_registry
```

Example 72 (unknown):
```unknown
get_vamp_prior
```

Example 73 (unknown):
```unknown
get_var_names
```

Example 74 (unknown):
```unknown
load_registry
```

Example 75 (unknown):
```unknown
posterior_predictive_sample
```

Example 76 (unknown):
```unknown
register_manager
```

Example 77 (unknown):
```unknown
AnnDataManager
```

Example 78 (unknown):
```unknown
setup_anndata
```

Example 79 (unknown):
```unknown
transfer_fields
```

Example 80 (unknown):
```unknown
update_setup_method_args
```

Example 81 (unknown):
```unknown
view_anndata_setup
```

Example 82 (unknown):
```unknown
view_registry
```

Example 83 (unknown):
```unknown
view_setup_args
```

Example 84 (unknown):
```unknown
view_setup_method_args
```

Example 85 (unknown):
```unknown
output_dir_path
```

Example 86 (unknown):
```unknown
self.data_registry
```

Example 87 (unknown):
```unknown
AnnDataManager
```

Example 88 (unknown):
```unknown
AnnDataManager
```

Example 89 (unknown):
```unknown
pandas.DataFrame.query()
```

Example 90 (unknown):
```unknown
setup_anndata
```

Example 91 (unknown):
```unknown
'importance'
```

Example 92 (unknown):
```unknown
filter_outlier_cells()
```

Example 93 (unknown):
```unknown
get_importance_weights()
```

Example 94 (unknown):
```unknown
scvi.model.base.DifferentialComputation.get_bayes_factors()
```

Example 95 (unknown):
```unknown
AnnDataManager
```

Example 96 (unknown):
```unknown
AnnDataManager
```

Example 97 (unknown):
```unknown
AnnDataManager
```

Example 98 (unknown):
```unknown
scvi.settings.batch_size
```

Example 99 (unknown):
```unknown
self._validate_anndata
```

Example 100 (unknown):
```unknown
Distribution
```

Example 101 (unknown):
```unknown
Distribution
```

Example 102 (unknown):
```unknown
return_dist
```

Example 103 (unknown):
```unknown
scvi.settings.batch_size
```

Example 104 (unknown):
```unknown
(n_obs, n_latent)
```

Example 105 (unknown):
```unknown
return_dist
```

Example 106 (unknown):
```unknown
(n_obs, n_latent)
```

Example 107 (unknown):
```unknown
marginal_ll
```

Example 108 (unknown):
```unknown
scvi.settings.batch_size
```

Example 109 (unknown):
```unknown
marginal_ll
```

Example 110 (unknown):
```unknown
'importance'
```

Example 111 (unknown):
```unknown
get_importance_weights()
```

Example 112 (unknown):
```unknown
scvi.settings.batch_size
```

Example 113 (unknown):
```unknown
LightningDataModule
```

Example 114 (unknown):
```unknown
EXPERIMENTAL
```

Example 115 (unknown):
```unknown
LightningDataModule
```

Example 116 (unknown):
```unknown
DataSplitter
```

Example 117 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 118 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 119 (unknown):
```unknown
scvi.settings.batch_size
```

Example 120 (unknown):
```unknown
BaseModelClass._make_data_loader
```

Example 121 (unknown):
```unknown
(n_obs, n_vars)
```

Example 122 (unknown):
```unknown
n_samples == 1
```

Example 123 (unknown):
```unknown
(n_obs, n_vars, n_samples)
```

Example 124 (unknown):
```unknown
AnnDataManager
```

Example 125 (unknown):
```unknown
AnnDataManager
```

Example 126 (unknown):
```unknown
setup_anndata()
```

Example 127 (unknown):
```unknown
AnnDataManager
```

Example 128 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 129 (unknown):
```unknown
AnnDataManager
```

Example 130 (unknown):
```unknown
AnnDataManager
```

Example 131 (unknown):
```unknown
LightningDataModule
```

Example 132 (unknown):
```unknown
EXPERIMENTAL
```

Example 133 (unknown):
```unknown
LightningDataModule
```

Example 134 (unknown):
```unknown
DataSplitter
```

Example 135 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 136 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 137 (unknown):
```unknown
DataSplitter
```

Example 138 (unknown):
```unknown
TrainingPlan
```

Example 139 (unknown):
```unknown
setup_anndata
```

Example 140 (unknown):
```unknown
transfer_fields()
```

Example 141 (python):
```python
CondSCVI.adata
```

Example 142 (python):
```python
CondSCVI.adata_manager
```

Example 143 (unknown):
```unknown
CondSCVI.device
```

Example 144 (unknown):
```unknown
CondSCVI.get_normalized_function_name
```

Example 145 (unknown):
```unknown
CondSCVI.history
```

Example 146 (unknown):
```unknown
CondSCVI.is_trained
```

Example 147 (unknown):
```unknown
CondSCVI.registry
```

Example 148 (unknown):
```unknown
CondSCVI.summary_string
```

Example 149 (unknown):
```unknown
CondSCVI.test_indices
```

Example 150 (unknown):
```unknown
CondSCVI.train_indices
```

Example 151 (unknown):
```unknown
CondSCVI.validation_indices
```

Example 152 (unknown):
```unknown
CondSCVI.convert_legacy_save()
```

Example 153 (unknown):
```unknown
CondSCVI.data_registry()
```

Example 154 (unknown):
```unknown
CondSCVI.deregister_manager()
```

Example 155 (unknown):
```unknown
CondSCVI.differential_expression()
```

Example 156 (unknown):
```unknown
CondSCVI.get_anndata_manager()
```

Example 157 (unknown):
```unknown
CondSCVI.get_elbo()
```

Example 158 (unknown):
```unknown
CondSCVI.get_feature_correlation_matrix()
```

Example 159 (unknown):
```unknown
CondSCVI.get_from_registry()
```

Example 160 (unknown):
```unknown
CondSCVI.get_importance_weights()
```

Example 161 (unknown):
```unknown
CondSCVI.get_latent_library_size()
```

Example 162 (unknown):
```unknown
CondSCVI.get_latent_representation()
```

Example 163 (unknown):
```unknown
CondSCVI.get_likelihood_parameters()
```

Example 164 (unknown):
```unknown
CondSCVI.get_marginal_ll()
```

Example 165 (unknown):
```unknown
CondSCVI.get_normalized_expression()
```

Example 166 (unknown):
```unknown
CondSCVI.get_reconstruction_error()
```

Example 167 (unknown):
```unknown
CondSCVI.get_setup_arg()
```

Example 168 (unknown):
```unknown
CondSCVI.get_state_registry()
```

Example 169 (unknown):
```unknown
CondSCVI.get_vamp_prior()
```

Example 170 (unknown):
```unknown
CondSCVI.get_var_names()
```

Example 171 (unknown):
```unknown
CondSCVI.load()
```

Example 172 (unknown):
```unknown
CondSCVI.load_registry()
```

Example 173 (unknown):
```unknown
CondSCVI.posterior_predictive_sample()
```

Example 174 (unknown):
```unknown
CondSCVI.register_manager()
```

Example 175 (unknown):
```unknown
CondSCVI.save()
```

Example 176 (unknown):
```unknown
CondSCVI.setup_anndata()
```

Example 177 (unknown):
```unknown
CondSCVI.to_device()
```

Example 178 (unknown):
```unknown
CondSCVI.train()
```

Example 179 (unknown):
```unknown
CondSCVI.transfer_fields()
```

Example 180 (unknown):
```unknown
CondSCVI.update_setup_method_args()
```

Example 181 (unknown):
```unknown
CondSCVI.view_anndata_setup()
```

Example 182 (unknown):
```unknown
CondSCVI.view_registry()
```

Example 183 (unknown):
```unknown
CondSCVI.view_setup_args()
```

Example 184 (unknown):
```unknown
CondSCVI.view_setup_method_args()
```

---

## scvi.model.DestVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.DestVI.html

**Contents:**
- scvi.model.DestVI
- Contents
- scvi.model.DestVI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Multi-resolution deconvolution of Spatial Transcriptomics data (DestVI) [Lopez et al., 2022].

Most users will use the alternate constructor (see example).

st_adata (AnnData) – spatial transcriptomics AnnData object that has been registered via setup_anndata().

cell_type_mapping (ndarray) – mapping between numerals and cell type labels

decoder_state_dict (OrderedDict) – state_dict from the decoder of the CondSCVI model

px_decoder_state_dict (OrderedDict) – state_dict from the px_decoder of the CondSCVI model

px_r (ndarray) – parameters for the px_r tensor in the CondSCVI model

n_hidden (int) – Number of nodes per hidden layer.

n_latent (int) – Dimensionality of the latent space.

n_layers (int) – Number of hidden layers used for encoder and decoder NNs.

**module_kwargs – Keyword args for MRDeconv

See further usage examples in the following tutorials:

Multi-resolution deconvolution of spatial transcriptomics

Multi-resolution deconvolution of spatial transcriptomics in R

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

from_rna_model(st_adata, sc_model[, ...])

Alternate constructor for exploiting a pre-trained model on a RNA-seq dataset.

get_anndata_manager(adata[, required])

Retrieves the AnnDataManager for a given AnnData object.

get_from_registry(adata, registry_key)

Returns the object in AnnData associated with the key in the data registry.

get_gamma([indices, batch_size, return_numpy])

Returns the estimated cell-type specific latent space for the spatial data.

get_normalized_expression(*args, **kwargs)

get_proportions([keep_noise, indices, ...])

Returns the estimated cell type proportion for the spatial data.

get_scale_for_ct(label[, indices, batch_size])

Return the scaled parameter of the NB for every spot in queried cell types.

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

setup_anndata(adata[, layer])

Sets up the AnnData object for this model.

Move model to device.

train([max_epochs, lr, accelerator, ...])

Trains the model using MAP inference.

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

Alternate constructor for exploiting a pre-trained model on a RNA-seq dataset.

st_adata (AnnData) – registered anndata object

sc_model (CondSCVI) – trained CondSCVI model

vamp_prior_p (int (default: 15)) – number of mixture parameter for VampPrior calculations

l1_reg (float (default: 0.0)) – Scalar parameter indicating the strength of L1 regularization on cell type proportions. A value of 50 leads to sparser results.

**model_kwargs – Keyword args for DestVI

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

Returns the estimated cell-type specific latent space for the spatial data.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. Only used if amortization. If None, all cells are used.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Only used if amortization. Defaults to scvi.settings.batch_size.

return_numpy (bool (default: False)) – if activated, will return a numpy array of shape is n_spots x n_latent x n_labels.

ndarray | dict[str, DataFrame]

Returns the estimated cell type proportion for the spatial data.

Shape is n_cells x n_labels OR n_cells x (n_labels + 1) if keep_noise.

keep_noise (bool (default: False)) – whether to account for the noise term as a standalone cell type in the proportion estimate.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. Only used if amortization. If None, all cells are used.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Only used if amortization. Defaults to scvi.settings.batch_size.

Return the scaled parameter of the NB for every spot in queried cell types.

label (str) – cell type of interest

indices (Sequence[int] | None (default: None)) – Indices of cells in self.adata to use. If None, all cells are used.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

Pandas dataframe of gene_expression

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

adata (AnnData) – AnnData object. Rows represent cells, columns represent features.

layer (str | None (default: None)) – if not None, uses this as the key in adata.layers for raw count data.

Move model to device.

device (str | int) – Device to move model to. Options: ‘cpu’ for CPU, integer GPU index (eg. 0), or ‘cuda:X’ where X is the GPU index (eg. ‘cuda:0’). See torch.device for more info.

Trains the model using MAP inference.

max_epochs (int (default: 2000)) – Number of epochs to train for

lr (float (default: 0.003)) – Learning rate for optimization.

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices (int | list[int] | str (default: 'auto')) – The devices to use. Can be set to a non-negative index (int or str), a sequence of device indices (list or comma-separated str), the value -1 to indicate all available devices, or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then devices will be set to the first available device.

train_size (float (default: 1.0)) – Size of training set in the range [0.0, 1.0].

validation_size (float | None (default: None)) – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set.

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

batch_size (int (default: 128)) – Minibatch size to use during training.

n_epochs_kl_warmup (int (default: 200)) – number of epochs needed to reach unit kl weight in the elbo

datasplitter_kwargs (dict | None (default: None)) – Additional keyword arguments passed into DataSplitter.

plan_kwargs (dict | None (default: None)) – Keyword args for TrainingPlan. Keyword arguments passed to train() will overwrite values present in plan_kwargs, when appropriate.

**kwargs – Other keyword args for Trainer.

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

scvi.model.LinearSCVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
DestVI.adata
```

Example 2 (python):
```python
DestVI.adata_manager
```

Example 3 (unknown):
```unknown
DestVI.device
```

Example 4 (unknown):
```unknown
DestVI.get_normalized_function_name
```

Example 5 (unknown):
```unknown
DestVI.history
```

Example 6 (unknown):
```unknown
DestVI.is_trained
```

Example 7 (unknown):
```unknown
DestVI.registry
```

Example 8 (unknown):
```unknown
DestVI.summary_string
```

Example 9 (unknown):
```unknown
DestVI.test_indices
```

Example 10 (unknown):
```unknown
DestVI.train_indices
```

Example 11 (unknown):
```unknown
DestVI.validation_indices
```

Example 12 (unknown):
```unknown
DestVI.convert_legacy_save()
```

Example 13 (unknown):
```unknown
DestVI.data_registry()
```

Example 14 (unknown):
```unknown
DestVI.deregister_manager()
```

Example 15 (unknown):
```unknown
DestVI.from_rna_model()
```

Example 16 (unknown):
```unknown
DestVI.get_anndata_manager()
```

Example 17 (unknown):
```unknown
DestVI.get_from_registry()
```

Example 18 (unknown):
```unknown
DestVI.get_gamma()
```

Example 19 (unknown):
```unknown
DestVI.get_normalized_expression()
```

Example 20 (unknown):
```unknown
DestVI.get_proportions()
```

Example 21 (unknown):
```unknown
DestVI.get_scale_for_ct()
```

Example 22 (unknown):
```unknown
DestVI.get_setup_arg()
```

Example 23 (unknown):
```unknown
DestVI.get_state_registry()
```

Example 24 (unknown):
```unknown
DestVI.get_var_names()
```

Example 25 (unknown):
```unknown
DestVI.load()
```

Example 26 (unknown):
```unknown
DestVI.load_registry()
```

Example 27 (unknown):
```unknown
DestVI.register_manager()
```

Example 28 (unknown):
```unknown
DestVI.save()
```

Example 29 (unknown):
```unknown
DestVI.setup_anndata()
```

Example 30 (unknown):
```unknown
DestVI.to_device()
```

Example 31 (unknown):
```unknown
DestVI.train()
```

Example 32 (unknown):
```unknown
DestVI.transfer_fields()
```

Example 33 (unknown):
```unknown
DestVI.update_setup_method_args()
```

Example 34 (unknown):
```unknown
DestVI.view_anndata_setup()
```

Example 35 (unknown):
```unknown
DestVI.view_registry()
```

Example 36 (unknown):
```unknown
DestVI.view_setup_args()
```

Example 37 (unknown):
```unknown
DestVI.view_setup_method_args()
```

Example 38 (unknown):
```unknown
setup_anndata()
```

Example 39 (unknown):
```unknown
OrderedDict
```

Example 40 (unknown):
```unknown
OrderedDict
```

Example 41 (python):
```python
>>> sc_adata = anndata.read_h5ad(path_to_scRNA_anndata)
>>> scvi.model.CondSCVI.setup_anndata(sc_adata)
>>> sc_model = scvi.model.CondSCVI(sc_adata)
>>> st_adata = anndata.read_h5ad(path_to_ST_anndata)
>>> DestVI.setup_anndata(st_adata)
>>> spatial_model = DestVI.from_rna_model(st_adata, sc_model)
>>> spatial_model.train(max_epochs=2000)
>>> st_adata.obsm["proportions"] = spatial_model.get_proportions(st_adata)
>>> gamma = spatial_model.get_gamma(st_adata)
```

Example 42 (python):
```python
>>> sc_adata = anndata.read_h5ad(path_to_scRNA_anndata)
>>> scvi.model.CondSCVI.setup_anndata(sc_adata)
>>> sc_model = scvi.model.CondSCVI(sc_adata)
>>> st_adata = anndata.read_h5ad(path_to_ST_anndata)
>>> DestVI.setup_anndata(st_adata)
>>> spatial_model = DestVI.from_rna_model(st_adata, sc_model)
>>> spatial_model.train(max_epochs=2000)
>>> st_adata.obsm["proportions"] = spatial_model.get_proportions(st_adata)
>>> gamma = spatial_model.get_gamma(st_adata)
```

Example 43 (python):
```python
adata_manager
```

Example 44 (unknown):
```unknown
get_normalized_function_name
```

Example 45 (unknown):
```unknown
summary_string
```

Example 46 (unknown):
```unknown
test_indices
```

Example 47 (unknown):
```unknown
train_indices
```

Example 48 (unknown):
```unknown
validation_indices
```

Example 49 (unknown):
```unknown
convert_legacy_save
```

Example 50 (unknown):
```unknown
data_registry
```

Example 51 (unknown):
```unknown
deregister_manager
```

Example 52 (unknown):
```unknown
AnnDataManager
```

Example 53 (unknown):
```unknown
from_rna_model
```

Example 54 (unknown):
```unknown
get_anndata_manager
```

Example 55 (unknown):
```unknown
AnnDataManager
```

Example 56 (unknown):
```unknown
get_from_registry
```

Example 57 (unknown):
```unknown
get_normalized_expression
```

Example 58 (unknown):
```unknown
get_proportions
```

Example 59 (unknown):
```unknown
get_scale_for_ct
```

Example 60 (unknown):
```unknown
get_setup_arg
```

Example 61 (unknown):
```unknown
get_state_registry
```

Example 62 (unknown):
```unknown
get_var_names
```

Example 63 (unknown):
```unknown
load_registry
```

Example 64 (unknown):
```unknown
register_manager
```

Example 65 (unknown):
```unknown
AnnDataManager
```

Example 66 (unknown):
```unknown
setup_anndata
```

Example 67 (unknown):
```unknown
transfer_fields
```

Example 68 (unknown):
```unknown
update_setup_method_args
```

Example 69 (unknown):
```unknown
view_anndata_setup
```

Example 70 (unknown):
```unknown
view_registry
```

Example 71 (unknown):
```unknown
view_setup_args
```

Example 72 (unknown):
```unknown
view_setup_method_args
```

Example 73 (unknown):
```unknown
output_dir_path
```

Example 74 (unknown):
```unknown
self.data_registry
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
AnnDataManager
```

Example 78 (unknown):
```unknown
AnnDataManager
```

Example 79 (unknown):
```unknown
AnnDataManager
```

Example 80 (unknown):
```unknown
self._validate_anndata
```

Example 81 (unknown):
```unknown
LightningDataModule
```

Example 82 (unknown):
```unknown
EXPERIMENTAL
```

Example 83 (unknown):
```unknown
LightningDataModule
```

Example 84 (unknown):
```unknown
DataSplitter
```

Example 85 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 86 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 87 (unknown):
```unknown
AnnDataManager
```

Example 88 (unknown):
```unknown
AnnDataManager
```

Example 89 (unknown):
```unknown
setup_anndata()
```

Example 90 (unknown):
```unknown
AnnDataManager
```

Example 91 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 92 (unknown):
```unknown
AnnDataManager
```

Example 93 (unknown):
```unknown
AnnDataManager
```

Example 94 (unknown):
```unknown
LightningDataModule
```

Example 95 (unknown):
```unknown
EXPERIMENTAL
```

Example 96 (unknown):
```unknown
LightningDataModule
```

Example 97 (unknown):
```unknown
DataSplitter
```

Example 98 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 99 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 100 (unknown):
```unknown
DataSplitter
```

Example 101 (unknown):
```unknown
TrainingPlan
```

Example 102 (unknown):
```unknown
setup_anndata
```

Example 103 (unknown):
```unknown
transfer_fields()
```

Example 104 (python):
```python
DestVI.adata
```

Example 105 (python):
```python
DestVI.adata_manager
```

Example 106 (unknown):
```unknown
DestVI.device
```

Example 107 (unknown):
```unknown
DestVI.get_normalized_function_name
```

Example 108 (unknown):
```unknown
DestVI.history
```

Example 109 (unknown):
```unknown
DestVI.is_trained
```

Example 110 (unknown):
```unknown
DestVI.registry
```

Example 111 (unknown):
```unknown
DestVI.summary_string
```

Example 112 (unknown):
```unknown
DestVI.test_indices
```

Example 113 (unknown):
```unknown
DestVI.train_indices
```

Example 114 (unknown):
```unknown
DestVI.validation_indices
```

Example 115 (unknown):
```unknown
DestVI.convert_legacy_save()
```

Example 116 (unknown):
```unknown
DestVI.data_registry()
```

Example 117 (unknown):
```unknown
DestVI.deregister_manager()
```

Example 118 (unknown):
```unknown
DestVI.from_rna_model()
```

Example 119 (unknown):
```unknown
DestVI.get_anndata_manager()
```

Example 120 (unknown):
```unknown
DestVI.get_from_registry()
```

Example 121 (unknown):
```unknown
DestVI.get_gamma()
```

Example 122 (unknown):
```unknown
DestVI.get_normalized_expression()
```

Example 123 (unknown):
```unknown
DestVI.get_proportions()
```

Example 124 (unknown):
```unknown
DestVI.get_scale_for_ct()
```

Example 125 (unknown):
```unknown
DestVI.get_setup_arg()
```

Example 126 (unknown):
```unknown
DestVI.get_state_registry()
```

Example 127 (unknown):
```unknown
DestVI.get_var_names()
```

Example 128 (unknown):
```unknown
DestVI.load()
```

Example 129 (unknown):
```unknown
DestVI.load_registry()
```

Example 130 (unknown):
```unknown
DestVI.register_manager()
```

Example 131 (unknown):
```unknown
DestVI.save()
```

Example 132 (unknown):
```unknown
DestVI.setup_anndata()
```

Example 133 (unknown):
```unknown
DestVI.to_device()
```

Example 134 (unknown):
```unknown
DestVI.train()
```

Example 135 (unknown):
```unknown
DestVI.transfer_fields()
```

Example 136 (unknown):
```unknown
DestVI.update_setup_method_args()
```

Example 137 (unknown):
```unknown
DestVI.view_anndata_setup()
```

Example 138 (unknown):
```unknown
DestVI.view_registry()
```

Example 139 (unknown):
```unknown
DestVI.view_setup_args()
```

Example 140 (unknown):
```unknown
DestVI.view_setup_method_args()
```

---

## scvi.model.SCVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.SCVI.html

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

Example 1 (python):
```python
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

Example 5 (unknown):
```unknown
SCVI.is_trained
```

Example 6 (unknown):
```unknown
SCVI.minified_data_type
```

Example 7 (unknown):
```unknown
SCVI.registry
```

Example 8 (unknown):
```unknown
SCVI.summary_string
```

Example 9 (unknown):
```unknown
SCVI.test_indices
```

Example 10 (unknown):
```unknown
SCVI.train_indices
```

Example 11 (unknown):
```unknown
SCVI.validation_indices
```

Example 12 (unknown):
```unknown
SCVI.convert_legacy_save()
```

Example 13 (unknown):
```unknown
SCVI.data_registry()
```

Example 14 (unknown):
```unknown
SCVI.deregister_manager()
```

Example 15 (unknown):
```unknown
SCVI.differential_expression()
```

Example 16 (unknown):
```unknown
SCVI.get_anndata_manager()
```

Example 17 (unknown):
```unknown
SCVI.get_batch_representation()
```

Example 18 (unknown):
```unknown
SCVI.get_elbo()
```

Example 19 (unknown):
```unknown
SCVI.get_feature_correlation_matrix()
```

Example 20 (unknown):
```unknown
SCVI.get_from_registry()
```

Example 21 (unknown):
```unknown
SCVI.get_importance_weights()
```

Example 22 (unknown):
```unknown
SCVI.get_latent_library_size()
```

Example 23 (unknown):
```unknown
SCVI.get_latent_representation()
```

Example 24 (unknown):
```unknown
SCVI.get_likelihood_parameters()
```

Example 25 (unknown):
```unknown
SCVI.get_marginal_ll()
```

Example 26 (unknown):
```unknown
SCVI.get_normalized_expression()
```

Example 27 (unknown):
```unknown
SCVI.get_reconstruction_error()
```

Example 28 (unknown):
```unknown
SCVI.get_setup_arg()
```

Example 29 (unknown):
```unknown
SCVI.get_state_registry()
```

Example 30 (unknown):
```unknown
SCVI.get_var_names()
```

Example 31 (unknown):
```unknown
SCVI.load()
```

Example 32 (unknown):
```unknown
SCVI.load_query_data()
```

Example 33 (unknown):
```unknown
SCVI.load_registry()
```

Example 34 (python):
```python
SCVI.minify_adata()
```

Example 35 (unknown):
```unknown
SCVI.posterior_predictive_sample()
```

Example 36 (unknown):
```unknown
SCVI.prepare_query_anndata()
```

Example 37 (unknown):
```unknown
SCVI.prepare_query_mudata()
```

Example 38 (unknown):
```unknown
SCVI.register_manager()
```

Example 39 (unknown):
```unknown
SCVI.save()
```

Example 40 (unknown):
```unknown
SCVI.setup_anndata()
```

Example 41 (unknown):
```unknown
SCVI.to_device()
```

Example 42 (unknown):
```unknown
SCVI.train()
```

Example 43 (unknown):
```unknown
SCVI.transfer_fields()
```

Example 44 (unknown):
```unknown
SCVI.update_setup_method_args()
```

Example 45 (unknown):
```unknown
SCVI.view_anndata_setup()
```

Example 46 (unknown):
```unknown
SCVI.view_registry()
```

Example 47 (unknown):
```unknown
SCVI.view_setup_args()
```

Example 48 (unknown):
```unknown
SCVI.view_setup_method_args()
```

Example 49 (unknown):
```unknown
setup_anndata()
```

Example 50 (unknown):
```unknown
LightningDataModule
```

Example 51 (unknown):
```unknown
'gene-batch'
```

Example 52 (unknown):
```unknown
'gene-label'
```

Example 53 (unknown):
```unknown
'gene-cell'
```

Example 54 (unknown):
```unknown
'gene-batch'
```

Example 55 (unknown):
```unknown
'gene-label'
```

Example 56 (unknown):
```unknown
'gene-cell'
```

Example 57 (unknown):
```unknown
EXPERIMENTAL
```

Example 58 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.SCVI.setup_anndata(adata, batch_key="batch")
>>> vae = scvi.model.SCVI(adata)
>>> vae.train()
>>> adata.obsm["X_scVI"] = vae.get_latent_representation()
>>> adata.obsm["X_normalized_scVI"] = vae.get_normalized_expression()
```

Example 59 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.SCVI.setup_anndata(adata, batch_key="batch")
>>> vae = scvi.model.SCVI(adata)
>>> vae.train()
>>> adata.obsm["X_scVI"] = vae.get_latent_representation()
>>> adata.obsm["X_normalized_scVI"] = vae.get_normalized_expression()
```

Example 60 (python):
```python
adata_manager
```

Example 61 (unknown):
```unknown
get_normalized_function_name
```

Example 62 (unknown):
```unknown
minified_data_type
```

Example 63 (unknown):
```unknown
summary_string
```

Example 64 (unknown):
```unknown
test_indices
```

Example 65 (unknown):
```unknown
train_indices
```

Example 66 (unknown):
```unknown
validation_indices
```

Example 67 (unknown):
```unknown
convert_legacy_save
```

Example 68 (unknown):
```unknown
data_registry
```

Example 69 (unknown):
```unknown
deregister_manager
```

Example 70 (unknown):
```unknown
AnnDataManager
```

Example 71 (unknown):
```unknown
differential_expression
```

Example 72 (unknown):
```unknown
get_anndata_manager
```

Example 73 (unknown):
```unknown
AnnDataManager
```

Example 74 (unknown):
```unknown
get_batch_representation
```

Example 75 (unknown):
```unknown
get_feature_correlation_matrix
```

Example 76 (unknown):
```unknown
get_from_registry
```

Example 77 (unknown):
```unknown
get_importance_weights
```

Example 78 (unknown):
```unknown
get_latent_library_size
```

Example 79 (unknown):
```unknown
get_latent_representation
```

Example 80 (unknown):
```unknown
get_likelihood_parameters
```

Example 81 (unknown):
```unknown
get_marginal_ll
```

Example 82 (unknown):
```unknown
get_normalized_expression
```

Example 83 (unknown):
```unknown
get_reconstruction_error
```

Example 84 (unknown):
```unknown
get_setup_arg
```

Example 85 (unknown):
```unknown
get_state_registry
```

Example 86 (unknown):
```unknown
get_var_names
```

Example 87 (unknown):
```unknown
load_query_data
```

Example 88 (unknown):
```unknown
load_registry
```

Example 89 (python):
```python
minify_adata
```

Example 90 (unknown):
```unknown
posterior_predictive_sample
```

Example 91 (unknown):
```unknown
prepare_query_anndata
```

Example 92 (unknown):
```unknown
prepare_query_mudata
```

Example 93 (unknown):
```unknown
register_manager
```

Example 94 (unknown):
```unknown
AnnDataManager
```

Example 95 (unknown):
```unknown
setup_anndata
```

Example 96 (unknown):
```unknown
transfer_fields
```

Example 97 (unknown):
```unknown
update_setup_method_args
```

Example 98 (unknown):
```unknown
view_anndata_setup
```

Example 99 (unknown):
```unknown
view_registry
```

Example 100 (unknown):
```unknown
view_setup_args
```

Example 101 (unknown):
```unknown
view_setup_method_args
```

Example 102 (unknown):
```unknown
output_dir_path
```

Example 103 (unknown):
```unknown
self.data_registry
```

Example 104 (unknown):
```unknown
AnnDataManager
```

Example 105 (unknown):
```unknown
AnnDataManager
```

Example 106 (unknown):
```unknown
pandas.DataFrame.query()
```

Example 107 (unknown):
```unknown
setup_anndata
```

Example 108 (unknown):
```unknown
'importance'
```

Example 109 (unknown):
```unknown
filter_outlier_cells()
```

Example 110 (unknown):
```unknown
get_importance_weights()
```

Example 111 (unknown):
```unknown
scvi.model.base.DifferentialComputation.get_bayes_factors()
```

Example 112 (unknown):
```unknown
AnnDataManager
```

Example 113 (unknown):
```unknown
AnnDataManager
```

Example 114 (unknown):
```unknown
AnnDataManager
```

Example 115 (unknown):
```unknown
scvi.settings.batch_size
```

Example 116 (unknown):
```unknown
self._validate_anndata
```

Example 117 (unknown):
```unknown
Distribution
```

Example 118 (unknown):
```unknown
Distribution
```

Example 119 (unknown):
```unknown
return_dist
```

Example 120 (unknown):
```unknown
scvi.settings.batch_size
```

Example 121 (unknown):
```unknown
(n_obs, n_latent)
```

Example 122 (unknown):
```unknown
return_dist
```

Example 123 (unknown):
```unknown
(n_obs, n_latent)
```

Example 124 (unknown):
```unknown
marginal_ll
```

Example 125 (unknown):
```unknown
scvi.settings.batch_size
```

Example 126 (unknown):
```unknown
marginal_ll
```

Example 127 (unknown):
```unknown
'importance'
```

Example 128 (unknown):
```unknown
get_importance_weights()
```

Example 129 (unknown):
```unknown
scvi.settings.batch_size
```

Example 130 (unknown):
```unknown
LightningDataModule
```

Example 131 (unknown):
```unknown
EXPERIMENTAL
```

Example 132 (unknown):
```unknown
LightningDataModule
```

Example 133 (unknown):
```unknown
DataSplitter
```

Example 134 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 135 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 136 (unknown):
```unknown
BaseModelClass
```

Example 137 (unknown):
```unknown
LightningDataModule
```

Example 138 (unknown):
```unknown
EXPERIMENTAL
```

Example 139 (unknown):
```unknown
LightningDataModule
```

Example 140 (unknown):
```unknown
DataSplitter
```

Example 141 (unknown):
```unknown
minified_data_type
```

Example 142 (unknown):
```unknown
AnnDataManager
```

Example 143 (unknown):
```unknown
minified_data_type
```

Example 144 (unknown):
```unknown
BaseModuleClass
```

Example 145 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 146 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 147 (unknown):
```unknown
"latent_posterior_parameters"
```

Example 148 (unknown):
```unknown
use_latent_qzm_key
```

Example 149 (unknown):
```unknown
use_latent_qzv_key
```

Example 150 (unknown):
```unknown
"latent_posterior_parameters_with_counts"
```

Example 151 (unknown):
```unknown
use_latent_qzm_key
```

Example 152 (unknown):
```unknown
use_latent_qzv_key
```

Example 153 (unknown):
```unknown
'X_latent_qzm'
```

Example 154 (unknown):
```unknown
minified_data_type
```

Example 155 (unknown):
```unknown
"latent_posterior"
```

Example 156 (unknown):
```unknown
'X_latent_qzv'
```

Example 157 (unknown):
```unknown
minified_data_type
```

Example 158 (unknown):
```unknown
"latent_posterior"
```

Example 159 (unknown):
```unknown
scvi.settings.batch_size
```

Example 160 (unknown):
```unknown
BaseModelClass._make_data_loader
```

Example 161 (unknown):
```unknown
(n_obs, n_vars)
```

Example 162 (unknown):
```unknown
n_samples == 1
```

Example 163 (unknown):
```unknown
(n_obs, n_vars, n_samples)
```

Example 164 (unknown):
```unknown
BaseModelClass
```

Example 165 (unknown):
```unknown
BaseModelClass
```

Example 166 (unknown):
```unknown
AnnDataManager
```

Example 167 (unknown):
```unknown
AnnDataManager
```

Example 168 (unknown):
```unknown
setup_anndata()
```

Example 169 (unknown):
```unknown
AnnDataManager
```

Example 170 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 171 (unknown):
```unknown
AnnDataManager
```

Example 172 (unknown):
```unknown
AnnDataManager
```

Example 173 (unknown):
```unknown
LightningDataModule
```

Example 174 (unknown):
```unknown
EXPERIMENTAL
```

Example 175 (unknown):
```unknown
LightningDataModule
```

Example 176 (unknown):
```unknown
DataSplitter
```

Example 177 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 178 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 179 (unknown):
```unknown
get_max_epochs_heuristic()
```

Example 180 (unknown):
```unknown
DataSplitter
```

Example 181 (unknown):
```unknown
1 - train_size
```

Example 182 (unknown):
```unknown
train_size + validation_size < 1
```

Example 183 (unknown):
```unknown
DataSplitter
```

Example 184 (unknown):
```unknown
validation_size
```

Example 185 (unknown):
```unknown
DataSplitter
```

Example 186 (unknown):
```unknown
EXPERIMENTAL
```

Example 187 (unknown):
```unknown
DataSplitter
```

Example 188 (unknown):
```unknown
DataSplitter
```

Example 189 (unknown):
```unknown
DataSplitter
```

Example 190 (unknown):
```unknown
TrainingPlan
```

Example 191 (unknown):
```unknown
LightningDataModule
```

Example 192 (unknown):
```unknown
EXPERIMENTAL
```

Example 193 (unknown):
```unknown
LightningDataModule
```

Example 194 (unknown):
```unknown
DataSplitter
```

Example 195 (unknown):
```unknown
setup_anndata
```

Example 196 (unknown):
```unknown
transfer_fields()
```

Example 197 (python):
```python
SCVI.adata_manager
```

Example 198 (unknown):
```unknown
SCVI.device
```

Example 199 (unknown):
```unknown
SCVI.get_normalized_function_name
```

Example 200 (unknown):
```unknown
SCVI.history
```

Example 201 (unknown):
```unknown
SCVI.is_trained
```

Example 202 (unknown):
```unknown
SCVI.minified_data_type
```

Example 203 (unknown):
```unknown
SCVI.registry
```

Example 204 (unknown):
```unknown
SCVI.summary_string
```

Example 205 (unknown):
```unknown
SCVI.test_indices
```

Example 206 (unknown):
```unknown
SCVI.train_indices
```

Example 207 (unknown):
```unknown
SCVI.validation_indices
```

Example 208 (unknown):
```unknown
SCVI.convert_legacy_save()
```

Example 209 (unknown):
```unknown
SCVI.data_registry()
```

Example 210 (unknown):
```unknown
SCVI.deregister_manager()
```

Example 211 (unknown):
```unknown
SCVI.differential_expression()
```

Example 212 (unknown):
```unknown
SCVI.get_anndata_manager()
```

Example 213 (unknown):
```unknown
SCVI.get_batch_representation()
```

Example 214 (unknown):
```unknown
SCVI.get_elbo()
```

Example 215 (unknown):
```unknown
SCVI.get_feature_correlation_matrix()
```

Example 216 (unknown):
```unknown
SCVI.get_from_registry()
```

Example 217 (unknown):
```unknown
SCVI.get_importance_weights()
```

Example 218 (unknown):
```unknown
SCVI.get_latent_library_size()
```

Example 219 (unknown):
```unknown
SCVI.get_latent_representation()
```

Example 220 (unknown):
```unknown
SCVI.get_likelihood_parameters()
```

Example 221 (unknown):
```unknown
SCVI.get_marginal_ll()
```

Example 222 (unknown):
```unknown
SCVI.get_normalized_expression()
```

Example 223 (unknown):
```unknown
SCVI.get_reconstruction_error()
```

Example 224 (unknown):
```unknown
SCVI.get_setup_arg()
```

Example 225 (unknown):
```unknown
SCVI.get_state_registry()
```

Example 226 (unknown):
```unknown
SCVI.get_var_names()
```

Example 227 (unknown):
```unknown
SCVI.load()
```

Example 228 (unknown):
```unknown
SCVI.load_query_data()
```

Example 229 (unknown):
```unknown
SCVI.load_registry()
```

Example 230 (python):
```python
SCVI.minify_adata()
```

Example 231 (unknown):
```unknown
SCVI.posterior_predictive_sample()
```

Example 232 (unknown):
```unknown
SCVI.prepare_query_anndata()
```

Example 233 (unknown):
```unknown
SCVI.prepare_query_mudata()
```

Example 234 (unknown):
```unknown
SCVI.register_manager()
```

Example 235 (unknown):
```unknown
SCVI.save()
```

Example 236 (unknown):
```unknown
SCVI.setup_anndata()
```

Example 237 (unknown):
```unknown
SCVI.to_device()
```

Example 238 (unknown):
```unknown
SCVI.train()
```

Example 239 (unknown):
```unknown
SCVI.transfer_fields()
```

Example 240 (unknown):
```unknown
SCVI.update_setup_method_args()
```

Example 241 (unknown):
```unknown
SCVI.view_anndata_setup()
```

Example 242 (unknown):
```unknown
SCVI.view_registry()
```

Example 243 (unknown):
```unknown
SCVI.view_setup_args()
```

Example 244 (unknown):
```unknown
SCVI.view_setup_method_args()
```

---

## scvi.model.LinearSCVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.LinearSCVI.html

**Contents:**
- scvi.model.LinearSCVI
- Contents
- scvi.model.LinearSCVI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Linearly-decoded VAE [Svensson et al., 2020].

adata (AnnData) – AnnData object that has been registered via setup_anndata().

n_hidden (int (default: 128)) – Number of nodes per hidden layer.

n_latent (int (default: 10)) – Dimensionality of the latent space.

n_layers (int (default: 1)) – Number of hidden layers used for encoder NN.

dropout_rate (float (default: 0.1)) – Dropout rate for neural networks.

dispersion (Literal['gene', 'gene-batch', 'gene-label', 'gene-cell'] (default: 'gene')) – One of the following: 'gene' - dispersion parameter of NB is constant per gene across cells 'gene-batch' - dispersion can differ between different batches 'gene-label' - dispersion can differ between different labels 'gene-cell' - dispersion can differ for every gene in every cell

One of the following:

'gene' - dispersion parameter of NB is constant per gene across cells

'gene-batch' - dispersion can differ between different batches

'gene-label' - dispersion can differ between different labels

'gene-cell' - dispersion can differ for every gene in every cell

gene_likelihood (Literal['zinb', 'nb', 'poisson'] (default: 'nb')) – One of: 'nb' - Negative binomial distribution 'zinb' - Zero-inflated negative binomial distribution 'poisson' - Poisson distribution

'nb' - Negative binomial distribution

'zinb' - Zero-inflated negative binomial distribution

'poisson' - Poisson distribution

use_observed_lib_size (bool (default: False)) – If True, use the observed library size for RNA as the scaling factor in the mean of the conditional distribution.

latent_distribution (Literal['normal', 'ln'] (default: 'normal')) – One of: 'normal' - Normal distribution 'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

'normal' - Normal distribution

'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

**model_kwargs – Keyword args for LDVAE

See further usage examples in the following tutorials:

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

Extract per-gene weights in the linear decoder.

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

load_registry(dir_path[, prefix])

Return the full registry saved with the model.

minify_adata([minified_data_type, ...])

Minify the model's adata.

posterior_predictive_sample([adata, ...])

Generate predictive samples from the posterior predictive distribution.

register_manager(adata_manager)

Registers an AnnDataManager instance with this model class.

save(dir_path[, prefix, overwrite, ...])

Save the state of the model.

setup_anndata(adata[, batch_key, ...])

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

Extract per-gene weights in the linear decoder.

Shape is genes by n_latent.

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

batch_key (str | None (default: None)) – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

labels_key (str | None (default: None)) – key in adata.obs for label information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_labels’]. If None, assigns the same label to all the data.

layer (str | None (default: None)) – if not None, uses this as the key in adata.layers for raw count data.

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

Example 1 (python):
```python
LinearSCVI.adata
```

Example 2 (python):
```python
LinearSCVI.adata_manager
```

Example 3 (unknown):
```unknown
LinearSCVI.device
```

Example 4 (unknown):
```unknown
LinearSCVI.get_normalized_function_name
```

Example 5 (unknown):
```unknown
LinearSCVI.history
```

Example 6 (unknown):
```unknown
LinearSCVI.is_trained
```

Example 7 (unknown):
```unknown
LinearSCVI.minified_data_type
```

Example 8 (unknown):
```unknown
LinearSCVI.registry
```

Example 9 (unknown):
```unknown
LinearSCVI.summary_string
```

Example 10 (unknown):
```unknown
LinearSCVI.test_indices
```

Example 11 (unknown):
```unknown
LinearSCVI.train_indices
```

Example 12 (unknown):
```unknown
LinearSCVI.validation_indices
```

Example 13 (unknown):
```unknown
LinearSCVI.convert_legacy_save()
```

Example 14 (unknown):
```unknown
LinearSCVI.data_registry()
```

Example 15 (unknown):
```unknown
LinearSCVI.deregister_manager()
```

Example 16 (unknown):
```unknown
LinearSCVI.differential_expression()
```

Example 17 (unknown):
```unknown
LinearSCVI.get_anndata_manager()
```

Example 18 (unknown):
```unknown
LinearSCVI.get_elbo()
```

Example 19 (unknown):
```unknown
LinearSCVI.get_feature_correlation_matrix()
```

Example 20 (unknown):
```unknown
LinearSCVI.get_from_registry()
```

Example 21 (unknown):
```unknown
LinearSCVI.get_importance_weights()
```

Example 22 (unknown):
```unknown
LinearSCVI.get_latent_library_size()
```

Example 23 (unknown):
```unknown
LinearSCVI.get_latent_representation()
```

Example 24 (unknown):
```unknown
LinearSCVI.get_likelihood_parameters()
```

Example 25 (unknown):
```unknown
LinearSCVI.get_loadings()
```

Example 26 (unknown):
```unknown
LinearSCVI.get_marginal_ll()
```

Example 27 (unknown):
```unknown
LinearSCVI.get_normalized_expression()
```

Example 28 (unknown):
```unknown
LinearSCVI.get_reconstruction_error()
```

Example 29 (unknown):
```unknown
LinearSCVI.get_setup_arg()
```

Example 30 (unknown):
```unknown
LinearSCVI.get_state_registry()
```

Example 31 (unknown):
```unknown
LinearSCVI.get_var_names()
```

Example 32 (unknown):
```unknown
LinearSCVI.load()
```

Example 33 (unknown):
```unknown
LinearSCVI.load_registry()
```

Example 34 (python):
```python
LinearSCVI.minify_adata()
```

Example 35 (unknown):
```unknown
LinearSCVI.posterior_predictive_sample()
```

Example 36 (unknown):
```unknown
LinearSCVI.register_manager()
```

Example 37 (unknown):
```unknown
LinearSCVI.save()
```

Example 38 (unknown):
```unknown
LinearSCVI.setup_anndata()
```

Example 39 (unknown):
```unknown
LinearSCVI.to_device()
```

Example 40 (unknown):
```unknown
LinearSCVI.train()
```

Example 41 (unknown):
```unknown
LinearSCVI.transfer_fields()
```

Example 42 (unknown):
```unknown
LinearSCVI.update_setup_method_args()
```

Example 43 (unknown):
```unknown
LinearSCVI.view_anndata_setup()
```

Example 44 (unknown):
```unknown
LinearSCVI.view_registry()
```

Example 45 (unknown):
```unknown
LinearSCVI.view_setup_args()
```

Example 46 (unknown):
```unknown
LinearSCVI.view_setup_method_args()
```

Example 47 (unknown):
```unknown
setup_anndata()
```

Example 48 (unknown):
```unknown
'gene-batch'
```

Example 49 (unknown):
```unknown
'gene-label'
```

Example 50 (unknown):
```unknown
'gene-cell'
```

Example 51 (unknown):
```unknown
'gene-batch'
```

Example 52 (unknown):
```unknown
'gene-label'
```

Example 53 (unknown):
```unknown
'gene-cell'
```

Example 54 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.LinearSCVI.setup_anndata(adata, batch_key="batch")
>>> vae = scvi.model.LinearSCVI(adata)
>>> vae.train()
>>> adata.var["loadings"] = vae.get_loadings()
```

Example 55 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.LinearSCVI.setup_anndata(adata, batch_key="batch")
>>> vae = scvi.model.LinearSCVI(adata)
>>> vae.train()
>>> adata.var["loadings"] = vae.get_loadings()
```

Example 56 (python):
```python
adata_manager
```

Example 57 (unknown):
```unknown
get_normalized_function_name
```

Example 58 (unknown):
```unknown
minified_data_type
```

Example 59 (unknown):
```unknown
summary_string
```

Example 60 (unknown):
```unknown
test_indices
```

Example 61 (unknown):
```unknown
train_indices
```

Example 62 (unknown):
```unknown
validation_indices
```

Example 63 (unknown):
```unknown
convert_legacy_save
```

Example 64 (unknown):
```unknown
data_registry
```

Example 65 (unknown):
```unknown
deregister_manager
```

Example 66 (unknown):
```unknown
AnnDataManager
```

Example 67 (unknown):
```unknown
differential_expression
```

Example 68 (unknown):
```unknown
get_anndata_manager
```

Example 69 (unknown):
```unknown
AnnDataManager
```

Example 70 (unknown):
```unknown
get_feature_correlation_matrix
```

Example 71 (unknown):
```unknown
get_from_registry
```

Example 72 (unknown):
```unknown
get_importance_weights
```

Example 73 (unknown):
```unknown
get_latent_library_size
```

Example 74 (unknown):
```unknown
get_latent_representation
```

Example 75 (unknown):
```unknown
get_likelihood_parameters
```

Example 76 (unknown):
```unknown
get_loadings
```

Example 77 (unknown):
```unknown
get_marginal_ll
```

Example 78 (unknown):
```unknown
get_normalized_expression
```

Example 79 (unknown):
```unknown
get_reconstruction_error
```

Example 80 (unknown):
```unknown
get_setup_arg
```

Example 81 (unknown):
```unknown
get_state_registry
```

Example 82 (unknown):
```unknown
get_var_names
```

Example 83 (unknown):
```unknown
load_registry
```

Example 84 (python):
```python
minify_adata
```

Example 85 (unknown):
```unknown
posterior_predictive_sample
```

Example 86 (unknown):
```unknown
register_manager
```

Example 87 (unknown):
```unknown
AnnDataManager
```

Example 88 (unknown):
```unknown
setup_anndata
```

Example 89 (unknown):
```unknown
transfer_fields
```

Example 90 (unknown):
```unknown
update_setup_method_args
```

Example 91 (unknown):
```unknown
view_anndata_setup
```

Example 92 (unknown):
```unknown
view_registry
```

Example 93 (unknown):
```unknown
view_setup_args
```

Example 94 (unknown):
```unknown
view_setup_method_args
```

Example 95 (unknown):
```unknown
output_dir_path
```

Example 96 (unknown):
```unknown
self.data_registry
```

Example 97 (unknown):
```unknown
AnnDataManager
```

Example 98 (unknown):
```unknown
AnnDataManager
```

Example 99 (unknown):
```unknown
pandas.DataFrame.query()
```

Example 100 (unknown):
```unknown
setup_anndata
```

Example 101 (unknown):
```unknown
'importance'
```

Example 102 (unknown):
```unknown
filter_outlier_cells()
```

Example 103 (unknown):
```unknown
get_importance_weights()
```

Example 104 (unknown):
```unknown
scvi.model.base.DifferentialComputation.get_bayes_factors()
```

Example 105 (unknown):
```unknown
AnnDataManager
```

Example 106 (unknown):
```unknown
AnnDataManager
```

Example 107 (unknown):
```unknown
AnnDataManager
```

Example 108 (unknown):
```unknown
scvi.settings.batch_size
```

Example 109 (unknown):
```unknown
self._validate_anndata
```

Example 110 (unknown):
```unknown
Distribution
```

Example 111 (unknown):
```unknown
Distribution
```

Example 112 (unknown):
```unknown
return_dist
```

Example 113 (unknown):
```unknown
scvi.settings.batch_size
```

Example 114 (unknown):
```unknown
(n_obs, n_latent)
```

Example 115 (unknown):
```unknown
return_dist
```

Example 116 (unknown):
```unknown
(n_obs, n_latent)
```

Example 117 (unknown):
```unknown
marginal_ll
```

Example 118 (unknown):
```unknown
scvi.settings.batch_size
```

Example 119 (unknown):
```unknown
marginal_ll
```

Example 120 (unknown):
```unknown
'importance'
```

Example 121 (unknown):
```unknown
get_importance_weights()
```

Example 122 (unknown):
```unknown
scvi.settings.batch_size
```

Example 123 (unknown):
```unknown
LightningDataModule
```

Example 124 (unknown):
```unknown
EXPERIMENTAL
```

Example 125 (unknown):
```unknown
LightningDataModule
```

Example 126 (unknown):
```unknown
DataSplitter
```

Example 127 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 128 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 129 (unknown):
```unknown
minified_data_type
```

Example 130 (unknown):
```unknown
AnnDataManager
```

Example 131 (unknown):
```unknown
minified_data_type
```

Example 132 (unknown):
```unknown
BaseModuleClass
```

Example 133 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 134 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 135 (unknown):
```unknown
"latent_posterior_parameters"
```

Example 136 (unknown):
```unknown
use_latent_qzm_key
```

Example 137 (unknown):
```unknown
use_latent_qzv_key
```

Example 138 (unknown):
```unknown
"latent_posterior_parameters_with_counts"
```

Example 139 (unknown):
```unknown
use_latent_qzm_key
```

Example 140 (unknown):
```unknown
use_latent_qzv_key
```

Example 141 (unknown):
```unknown
'X_latent_qzm'
```

Example 142 (unknown):
```unknown
minified_data_type
```

Example 143 (unknown):
```unknown
"latent_posterior"
```

Example 144 (unknown):
```unknown
'X_latent_qzv'
```

Example 145 (unknown):
```unknown
minified_data_type
```

Example 146 (unknown):
```unknown
"latent_posterior"
```

Example 147 (unknown):
```unknown
scvi.settings.batch_size
```

Example 148 (unknown):
```unknown
BaseModelClass._make_data_loader
```

Example 149 (unknown):
```unknown
(n_obs, n_vars)
```

Example 150 (unknown):
```unknown
n_samples == 1
```

Example 151 (unknown):
```unknown
(n_obs, n_vars, n_samples)
```

Example 152 (unknown):
```unknown
AnnDataManager
```

Example 153 (unknown):
```unknown
AnnDataManager
```

Example 154 (unknown):
```unknown
setup_anndata()
```

Example 155 (unknown):
```unknown
AnnDataManager
```

Example 156 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 157 (unknown):
```unknown
AnnDataManager
```

Example 158 (unknown):
```unknown
AnnDataManager
```

Example 159 (unknown):
```unknown
LightningDataModule
```

Example 160 (unknown):
```unknown
EXPERIMENTAL
```

Example 161 (unknown):
```unknown
LightningDataModule
```

Example 162 (unknown):
```unknown
DataSplitter
```

Example 163 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 164 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 165 (unknown):
```unknown
get_max_epochs_heuristic()
```

Example 166 (unknown):
```unknown
DataSplitter
```

Example 167 (unknown):
```unknown
1 - train_size
```

Example 168 (unknown):
```unknown
train_size + validation_size < 1
```

Example 169 (unknown):
```unknown
DataSplitter
```

Example 170 (unknown):
```unknown
validation_size
```

Example 171 (unknown):
```unknown
DataSplitter
```

Example 172 (unknown):
```unknown
EXPERIMENTAL
```

Example 173 (unknown):
```unknown
DataSplitter
```

Example 174 (unknown):
```unknown
DataSplitter
```

Example 175 (unknown):
```unknown
DataSplitter
```

Example 176 (unknown):
```unknown
TrainingPlan
```

Example 177 (unknown):
```unknown
LightningDataModule
```

Example 178 (unknown):
```unknown
EXPERIMENTAL
```

Example 179 (unknown):
```unknown
LightningDataModule
```

Example 180 (unknown):
```unknown
DataSplitter
```

Example 181 (unknown):
```unknown
setup_anndata
```

Example 182 (unknown):
```unknown
transfer_fields()
```

Example 183 (python):
```python
LinearSCVI.adata
```

Example 184 (python):
```python
LinearSCVI.adata_manager
```

Example 185 (unknown):
```unknown
LinearSCVI.device
```

Example 186 (unknown):
```unknown
LinearSCVI.get_normalized_function_name
```

Example 187 (unknown):
```unknown
LinearSCVI.history
```

Example 188 (unknown):
```unknown
LinearSCVI.is_trained
```

Example 189 (unknown):
```unknown
LinearSCVI.minified_data_type
```

Example 190 (unknown):
```unknown
LinearSCVI.registry
```

Example 191 (unknown):
```unknown
LinearSCVI.summary_string
```

Example 192 (unknown):
```unknown
LinearSCVI.test_indices
```

Example 193 (unknown):
```unknown
LinearSCVI.train_indices
```

Example 194 (unknown):
```unknown
LinearSCVI.validation_indices
```

Example 195 (unknown):
```unknown
LinearSCVI.convert_legacy_save()
```

Example 196 (unknown):
```unknown
LinearSCVI.data_registry()
```

Example 197 (unknown):
```unknown
LinearSCVI.deregister_manager()
```

Example 198 (unknown):
```unknown
LinearSCVI.differential_expression()
```

Example 199 (unknown):
```unknown
LinearSCVI.get_anndata_manager()
```

Example 200 (unknown):
```unknown
LinearSCVI.get_elbo()
```

Example 201 (unknown):
```unknown
LinearSCVI.get_feature_correlation_matrix()
```

Example 202 (unknown):
```unknown
LinearSCVI.get_from_registry()
```

Example 203 (unknown):
```unknown
LinearSCVI.get_importance_weights()
```

Example 204 (unknown):
```unknown
LinearSCVI.get_latent_library_size()
```

Example 205 (unknown):
```unknown
LinearSCVI.get_latent_representation()
```

Example 206 (unknown):
```unknown
LinearSCVI.get_likelihood_parameters()
```

Example 207 (unknown):
```unknown
LinearSCVI.get_loadings()
```

Example 208 (unknown):
```unknown
LinearSCVI.get_marginal_ll()
```

Example 209 (unknown):
```unknown
LinearSCVI.get_normalized_expression()
```

Example 210 (unknown):
```unknown
LinearSCVI.get_reconstruction_error()
```

Example 211 (unknown):
```unknown
LinearSCVI.get_setup_arg()
```

Example 212 (unknown):
```unknown
LinearSCVI.get_state_registry()
```

Example 213 (unknown):
```unknown
LinearSCVI.get_var_names()
```

Example 214 (unknown):
```unknown
LinearSCVI.load()
```

Example 215 (unknown):
```unknown
LinearSCVI.load_registry()
```

Example 216 (python):
```python
LinearSCVI.minify_adata()
```

Example 217 (unknown):
```unknown
LinearSCVI.posterior_predictive_sample()
```

Example 218 (unknown):
```unknown
LinearSCVI.register_manager()
```

Example 219 (unknown):
```unknown
LinearSCVI.save()
```

Example 220 (unknown):
```unknown
LinearSCVI.setup_anndata()
```

Example 221 (unknown):
```unknown
LinearSCVI.to_device()
```

Example 222 (unknown):
```unknown
LinearSCVI.train()
```

Example 223 (unknown):
```unknown
LinearSCVI.transfer_fields()
```

Example 224 (unknown):
```unknown
LinearSCVI.update_setup_method_args()
```

Example 225 (unknown):
```unknown
LinearSCVI.view_anndata_setup()
```

Example 226 (unknown):
```unknown
LinearSCVI.view_registry()
```

Example 227 (unknown):
```unknown
LinearSCVI.view_setup_args()
```

Example 228 (unknown):
```unknown
LinearSCVI.view_setup_method_args()
```

---

## scvi.model.JaxSCVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.JaxSCVI.html

**Contents:**
- scvi.model.JaxSCVI
- Contents
- scvi.model.JaxSCVI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

single-cell Variational Inference [Lopez et al., 2018], but with JAX.

This implementation is in a very experimental state. API is completely subject to change.

adata (AnnData) – AnnData object that has been registered via setup_anndata().

n_hidden (int (default: 128)) – Number of nodes per hidden layer.

n_latent (int (default: 10)) – Dimensionality of the latent space.

dropout_rate (float (default: 0.1)) – Dropout rate for neural networks.

gene_likelihood (Literal['nb', 'poisson'] (default: 'nb')) – One of: 'nb' - Negative binomial distribution 'poisson' - Poisson distribution

'nb' - Negative binomial distribution

'poisson' - Poisson distribution

**model_kwargs – Keyword args for JaxVAE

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

get_latent_representation([adata, indices, ...])

Return the latent representation for each cell.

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

setup_anndata(adata[, layer, batch_key])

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

Return the latent representation for each cell.

This is denoted as \(z_n\) in our manuscripts.

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

give_mean (bool (default: True)) – Whether to return the mean of the posterior distribution or a sample.

n_samples (int (default: 1)) – Number of samples to use for computing the latent representation.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

-latent_representation (ndarray) Low-dimensional representation for each cell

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

adata (AnnData) – AnnData object. Rows represent cells, columns represent features.

layer (str | None (default: None)) – if not None, uses this as the key in adata.layers for raw count data.

batch_key (str | None (default: None)) – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

Move model to device.

device – Device to move model to. Options: ‘cpu’ for CPU, integer GPU index (eg. 0), or ‘cuda:X’ where X is the GPU index (eg. ‘cuda:0’). See torch.device for more info.

max_epochs (int | None (default: None)) – Number of passes through the dataset. If None, defaults to np.min([round((20000 / n_cells) * 400), 400])

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices (int | list[int] | str (default: 'auto')) – The devices to use. Can be set to a non-negative index (int or str), a sequence of device indices (list or comma-separated str), the value -1 to indicate all available devices, or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then devices will be set to the first available device.

train_size (float | None (default: None)) – Size of training set in the range [0.0, 1.0].

validation_size (float | None (default: None)) – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set.

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

batch_size (int (default: 128)) – Minibatch size to use during training.

lr – Learning rate to use during training.

datasplitter_kwargs (dict | None (default: None)) – Additional keyword arguments passed into DataSplitter.

plan_kwargs (dict | None (default: None)) – Keyword args for JaxTrainingPlan. Keyword arguments passed to train() will overwrite values present in plan_kwargs, when appropriate.

**trainer_kwargs – Other keyword args for Trainer.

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

scvi.model.AmortizedLDA

scvi.external.CellAssign

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
JaxSCVI.adata
```

Example 2 (python):
```python
JaxSCVI.adata_manager
```

Example 3 (unknown):
```unknown
JaxSCVI.device
```

Example 4 (unknown):
```unknown
JaxSCVI.get_normalized_function_name
```

Example 5 (unknown):
```unknown
JaxSCVI.history
```

Example 6 (unknown):
```unknown
JaxSCVI.is_trained
```

Example 7 (unknown):
```unknown
JaxSCVI.registry
```

Example 8 (unknown):
```unknown
JaxSCVI.summary_string
```

Example 9 (unknown):
```unknown
JaxSCVI.test_indices
```

Example 10 (unknown):
```unknown
JaxSCVI.train_indices
```

Example 11 (unknown):
```unknown
JaxSCVI.validation_indices
```

Example 12 (unknown):
```unknown
JaxSCVI.convert_legacy_save()
```

Example 13 (unknown):
```unknown
JaxSCVI.data_registry()
```

Example 14 (unknown):
```unknown
JaxSCVI.deregister_manager()
```

Example 15 (unknown):
```unknown
JaxSCVI.get_anndata_manager()
```

Example 16 (unknown):
```unknown
JaxSCVI.get_from_registry()
```

Example 17 (unknown):
```unknown
JaxSCVI.get_latent_representation()
```

Example 18 (unknown):
```unknown
JaxSCVI.get_normalized_expression()
```

Example 19 (unknown):
```unknown
JaxSCVI.get_setup_arg()
```

Example 20 (unknown):
```unknown
JaxSCVI.get_state_registry()
```

Example 21 (unknown):
```unknown
JaxSCVI.get_var_names()
```

Example 22 (unknown):
```unknown
JaxSCVI.load()
```

Example 23 (unknown):
```unknown
JaxSCVI.load_registry()
```

Example 24 (unknown):
```unknown
JaxSCVI.register_manager()
```

Example 25 (unknown):
```unknown
JaxSCVI.save()
```

Example 26 (unknown):
```unknown
JaxSCVI.setup_anndata()
```

Example 27 (unknown):
```unknown
JaxSCVI.to_device()
```

Example 28 (unknown):
```unknown
JaxSCVI.train()
```

Example 29 (unknown):
```unknown
JaxSCVI.transfer_fields()
```

Example 30 (unknown):
```unknown
JaxSCVI.update_setup_method_args()
```

Example 31 (unknown):
```unknown
JaxSCVI.view_anndata_setup()
```

Example 32 (unknown):
```unknown
JaxSCVI.view_registry()
```

Example 33 (unknown):
```unknown
JaxSCVI.view_setup_args()
```

Example 34 (unknown):
```unknown
JaxSCVI.view_setup_method_args()
```

Example 35 (unknown):
```unknown
setup_anndata()
```

Example 36 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.JaxSCVI.setup_anndata(adata, batch_key="batch")
>>> vae = scvi.model.JaxSCVI(adata)
>>> vae.train()
>>> adata.obsm["X_scVI"] = vae.get_latent_representation()
```

Example 37 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.JaxSCVI.setup_anndata(adata, batch_key="batch")
>>> vae = scvi.model.JaxSCVI(adata)
>>> vae.train()
>>> adata.obsm["X_scVI"] = vae.get_latent_representation()
```

Example 38 (python):
```python
adata_manager
```

Example 39 (unknown):
```unknown
get_normalized_function_name
```

Example 40 (unknown):
```unknown
summary_string
```

Example 41 (unknown):
```unknown
test_indices
```

Example 42 (unknown):
```unknown
train_indices
```

Example 43 (unknown):
```unknown
validation_indices
```

Example 44 (unknown):
```unknown
convert_legacy_save
```

Example 45 (unknown):
```unknown
data_registry
```

Example 46 (unknown):
```unknown
deregister_manager
```

Example 47 (unknown):
```unknown
AnnDataManager
```

Example 48 (unknown):
```unknown
get_anndata_manager
```

Example 49 (unknown):
```unknown
AnnDataManager
```

Example 50 (unknown):
```unknown
get_from_registry
```

Example 51 (unknown):
```unknown
get_latent_representation
```

Example 52 (unknown):
```unknown
get_normalized_expression
```

Example 53 (unknown):
```unknown
get_setup_arg
```

Example 54 (unknown):
```unknown
get_state_registry
```

Example 55 (unknown):
```unknown
get_var_names
```

Example 56 (unknown):
```unknown
load_registry
```

Example 57 (unknown):
```unknown
register_manager
```

Example 58 (unknown):
```unknown
AnnDataManager
```

Example 59 (unknown):
```unknown
setup_anndata
```

Example 60 (unknown):
```unknown
transfer_fields
```

Example 61 (unknown):
```unknown
update_setup_method_args
```

Example 62 (unknown):
```unknown
view_anndata_setup
```

Example 63 (unknown):
```unknown
view_registry
```

Example 64 (unknown):
```unknown
view_setup_args
```

Example 65 (unknown):
```unknown
view_setup_method_args
```

Example 66 (unknown):
```unknown
output_dir_path
```

Example 67 (unknown):
```unknown
self.data_registry
```

Example 68 (unknown):
```unknown
AnnDataManager
```

Example 69 (unknown):
```unknown
AnnDataManager
```

Example 70 (unknown):
```unknown
AnnDataManager
```

Example 71 (unknown):
```unknown
AnnDataManager
```

Example 72 (unknown):
```unknown
AnnDataManager
```

Example 73 (unknown):
```unknown
self._validate_anndata
```

Example 74 (unknown):
```unknown
LightningDataModule
```

Example 75 (unknown):
```unknown
EXPERIMENTAL
```

Example 76 (unknown):
```unknown
LightningDataModule
```

Example 77 (unknown):
```unknown
DataSplitter
```

Example 78 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 79 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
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
setup_anndata()
```

Example 83 (unknown):
```unknown
AnnDataManager
```

Example 84 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 85 (unknown):
```unknown
AnnDataManager
```

Example 86 (unknown):
```unknown
AnnDataManager
```

Example 87 (unknown):
```unknown
LightningDataModule
```

Example 88 (unknown):
```unknown
EXPERIMENTAL
```

Example 89 (unknown):
```unknown
LightningDataModule
```

Example 90 (unknown):
```unknown
DataSplitter
```

Example 91 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 92 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 93 (unknown):
```unknown
DataSplitter
```

Example 94 (unknown):
```unknown
JaxTrainingPlan
```

Example 95 (unknown):
```unknown
setup_anndata
```

Example 96 (unknown):
```unknown
transfer_fields()
```

Example 97 (python):
```python
JaxSCVI.adata
```

Example 98 (python):
```python
JaxSCVI.adata_manager
```

Example 99 (unknown):
```unknown
JaxSCVI.device
```

Example 100 (unknown):
```unknown
JaxSCVI.get_normalized_function_name
```

Example 101 (unknown):
```unknown
JaxSCVI.history
```

Example 102 (unknown):
```unknown
JaxSCVI.is_trained
```

Example 103 (unknown):
```unknown
JaxSCVI.registry
```

Example 104 (unknown):
```unknown
JaxSCVI.summary_string
```

Example 105 (unknown):
```unknown
JaxSCVI.test_indices
```

Example 106 (unknown):
```unknown
JaxSCVI.train_indices
```

Example 107 (unknown):
```unknown
JaxSCVI.validation_indices
```

Example 108 (unknown):
```unknown
JaxSCVI.convert_legacy_save()
```

Example 109 (unknown):
```unknown
JaxSCVI.data_registry()
```

Example 110 (unknown):
```unknown
JaxSCVI.deregister_manager()
```

Example 111 (unknown):
```unknown
JaxSCVI.get_anndata_manager()
```

Example 112 (unknown):
```unknown
JaxSCVI.get_from_registry()
```

Example 113 (unknown):
```unknown
JaxSCVI.get_latent_representation()
```

Example 114 (unknown):
```unknown
JaxSCVI.get_normalized_expression()
```

Example 115 (unknown):
```unknown
JaxSCVI.get_setup_arg()
```

Example 116 (unknown):
```unknown
JaxSCVI.get_state_registry()
```

Example 117 (unknown):
```unknown
JaxSCVI.get_var_names()
```

Example 118 (unknown):
```unknown
JaxSCVI.load()
```

Example 119 (unknown):
```unknown
JaxSCVI.load_registry()
```

Example 120 (unknown):
```unknown
JaxSCVI.register_manager()
```

Example 121 (unknown):
```unknown
JaxSCVI.save()
```

Example 122 (unknown):
```unknown
JaxSCVI.setup_anndata()
```

Example 123 (unknown):
```unknown
JaxSCVI.to_device()
```

Example 124 (unknown):
```unknown
JaxSCVI.train()
```

Example 125 (unknown):
```unknown
JaxSCVI.transfer_fields()
```

Example 126 (unknown):
```unknown
JaxSCVI.update_setup_method_args()
```

Example 127 (unknown):
```unknown
JaxSCVI.view_anndata_setup()
```

Example 128 (unknown):
```unknown
JaxSCVI.view_registry()
```

Example 129 (unknown):
```unknown
JaxSCVI.view_setup_args()
```

Example 130 (unknown):
```unknown
JaxSCVI.view_setup_method_args()
```

---

## scvi.model.base.EmbeddingMixin — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.EmbeddingMixin.html

**Contents:**
- scvi.model.base.EmbeddingMixin
- Contents
- scvi.model.base.EmbeddingMixin#
- Methods table#
- Methods#

EXPERIMENTAL Mixin class for initializing and using embeddings in a model.

Must be used with a module that inherits from EmbeddingModuleMixin.

get_batch_representation([adata, indices, ...])

Get the batch representation for a given set of indices.

Get the batch representation for a given set of indices.

scvi.model.base.DifferentialComputation

scvi.module.AutoZIVAE

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
EmbeddingMixin
```

Example 2 (unknown):
```unknown
EmbeddingMixin.get_batch_representation()
```

Example 3 (unknown):
```unknown
EXPERIMENTAL
```

Example 4 (unknown):
```unknown
EmbeddingModuleMixin
```

Example 5 (unknown):
```unknown
get_batch_representation
```

Example 6 (unknown):
```unknown
EmbeddingMixin
```

Example 7 (unknown):
```unknown
EmbeddingMixin.get_batch_representation()
```

---

## scvi.model.PEAKVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.PEAKVI.html

**Contents:**
- scvi.model.PEAKVI
- Contents
- scvi.model.PEAKVI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Peak Variational Inference for chromatin accessilibity analysis [Ashuach et al., 2022].

adata (AnnData) – AnnData object that has been registered via setup_anndata().

n_hidden (int | None (default: None)) – Number of nodes per hidden layer. If None, defaults to square root of number of regions.

n_latent (int | None (default: None)) – Dimensionality of the latent space. If None, defaults to square root of n_hidden.

n_layers_encoder (int (default: 2)) – Number of hidden layers used for encoder NN.

n_layers_decoder (int (default: 2)) – Number of hidden layers used for decoder NN.

dropout_rate (float (default: 0.1)) – Dropout rate for neural networks

model_depth (bool (default: True)) – Model sequencing depth / library size (default: True)

region_factors (bool (default: True)) – Include region-specific factors in the model (default: True)

latent_distribution (Literal['normal', 'ln'] (default: 'normal')) – One of 'normal' - Normal distribution (Default) 'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

'normal' - Normal distribution (Default)

'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

deeply_inject_covariates (bool (default: False)) – Whether to deeply inject covariates into all layers of the decoder. If False (default), covariates will only be included in the input layer.

**model_kwargs – Keyword args for PEAKVAE

See further usage examples in the following tutorials:

PeakVI: Analyzing scATACseq data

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

differential_accessibility([adata, groupby, ...])

differential_expression([adata, groupby, ...])

A unified method for differential expression analysis.

get_anndata_manager(adata[, required])

Retrieves the AnnDataManager for a given AnnData object.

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

get_library_size_factors([adata, indices, ...])

Return library size factors.

get_likelihood_parameters([adata, indices, ...])

Estimates for the parameters of the likelihood \(p(x \mid z)\).

get_marginal_ll([adata, indices, ...])

Compute the marginal log-likehood of the data.

get_normalized_accessibility([adata, ...])

Impute the full accessibility matrix.

get_normalized_expression([adata, indices, ...])

Returns the normalized (decoded) gene expression.

get_reconstruction_error([adata, indices, ...])

Compute the reconstruction error on the data.

Return region-specific factors.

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

setup_anndata(adata[, batch_key, ...])

Sets up the AnnData object for this model.

Move model to device.

train([max_epochs, lr, accelerator, ...])

Trains the model using amortized variational inference.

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

A unified method for differential accessibility analysis.

Implements “vanilla” DE [Lopez et al., 2018]. and “change” mode DE [Boyeau et al., 2019].

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

groupby (str | None (default: None)) – The key of the observations grouping to consider.

group1 (Iterable[str] | None (default: None)) – Subset of groups, e.g. [‘g1’, ‘g2’, ‘g3’], to which comparison shall be restricted, or all groups in groupby (default).

group2 (str | None (default: None)) – If None, compare each group in group1 to the union of the rest of the groups in groupby. If a group identifier, compare with respect to this group.

idx1 (Sequence[int] | Sequence[bool] | str | None (default: None)) – idx1 and idx2 can be used as an alternative to the AnnData keys. Custom identifier for group1 that can be of three sorts: (1) a boolean mask, (2) indices, or (3) a string. If it is a string, then it will query indices that verifies conditions on adata.obs, as described in pandas.DataFrame.query() If idx1 is not None, this option overrides group1 and group2.

idx2 (Sequence[int] | Sequence[bool] | str | None (default: None)) – Custom identifier for group2 that has the same properties as idx1. By default, includes all cells not specified in idx1.

mode (Literal['vanilla', 'change'] (default: 'change')) – Method for differential expression. See user guide for full explanation.

delta (float (default: 0.05)) – specific case of region inducing differential expression. In this case, we suppose that \(R \setminus [-\delta, \delta]\) does not induce differential expression (change model default case).

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

all_stats (bool (default: True)) – Concatenate count statistics (e.g., mean expression group 1) to DE results.

batch_correction (bool (default: False)) – Whether to correct for batch effects in DE inference.

batchid1 (Iterable[str] | None (default: None)) – Subset of categories from batch_key registered in setup_anndata, e.g. [‘batch1’, ‘batch2’, ‘batch3’], for group1. Only used if batch_correction is True, and by default all categories are used.

batchid2 (Iterable[str] | None (default: None)) – Same as batchid1 for group2. batchid2 must either have null intersection with batchid1, or be exactly equal to batchid1. When the two sets are exactly equal, cells are compared by decoding on the same batch. When sets have null intersection, cells from group1 and group2 are decoded on each group in group1 and group2, respectively.

fdr_target (float (default: 0.05)) – Tag features as DE based on posterior expected false discovery rate.

silent (bool (default: False)) – If True, disables the progress bar. Default: False.

**kwargs – Keyword args for scvi.model.base.DifferentialComputation.get_bayes_factors()

Differential accessibility DataFrame with the following columns: prob_da the probability of the region being differentially accessible is_da_fdrwhether the region passes a multiple hypothesis correction procedure with the target_fdr threshold bayes_factorBayes Factor indicating the level of significance of the analysis effect_sizethe effect size, computed as (accessibility in population 2) - (accessibility in population 1) emp_effectthe empirical effect, based on observed detection rates instead of the estimated accessibility scores from the PeakVI model est_prob1the estimated probability of accessibility in population 1 est_prob2the estimated probability of accessibility in population 2 emp_prob1the empirical (observed) probability of accessibility in population 1 emp_prob2the empirical (observed) probability of accessibility in population 2

Differential accessibility DataFrame with the following columns: prob_da

the probability of the region being differentially accessible

whether the region passes a multiple hypothesis correction procedure with the target_fdr threshold

Bayes Factor indicating the level of significance of the analysis

the effect size, computed as (accessibility in population 2) - (accessibility in population 1)

the empirical effect, based on observed detection rates instead of the estimated accessibility scores from the PeakVI model

the estimated probability of accessibility in population 1

the estimated probability of accessibility in population 2

the empirical (observed) probability of accessibility in population 1

the empirical (observed) probability of accessibility in population 2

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

Return library size factors.

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (Sequence[int] (default: None)) – Indices of cells in adata to use. If None, all cells are used.

batch_size (int (default: 128)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

Library size factor for expression and accessibility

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

Impute the full accessibility matrix.

Returns a matrix of accessibility probabilities for each cell and genomic region in the input (for return matrix A, A[i,j] is the probability that region j is accessible in cell i).

adata (AnnData | None (default: None)) – AnnData object that has been registered with scvi. If None, defaults to the AnnData object used to initialize the model.

indices (Sequence[int] (default: None)) – Indices of cells in adata to use. If None, all cells are used.

n_samples_overall (int | None (default: None)) – Number of samples to return in total

region_list (Sequence[str] | None (default: None)) – Return accessibility estimates for this subset of regions. if None, all regions are used. This can save memory when dealing with large datasets.

transform_batch (str | int | None (default: None)) – Batch to condition on. If transform_batch is: None, then real observed batch is used int, then batch transform_batch is used

Batch to condition on. If transform_batch is:

None, then real observed batch is used

int, then batch transform_batch is used

use_z_mean (bool (default: True)) – If True (default), use the distribution mean. Otherwise, sample from the distribution.

threshold (float | None (default: None)) – If provided, values below the threshold are replaced with 0 and a sparse matrix is returned instead. This is recommended for very large matrices. Must be between 0 and 1.

normalize_cells (bool (default: False)) – Whether to reintroduce library size factors to scale the normalized probabilities. This makes the estimates closer to the input, but removes the library size correction. False by default.

normalize_regions (bool (default: False)) – Whether to reintroduce region factors to scale the normalized probabilities. This makes the estimates closer to the input, but removes the region-level bias correction. False by default.

batch_size (int (default: 128)) – Minibatch size for data loading into model

return_numpy (bool (default: False)) – If True and threshold=None, return ndarray. If True and threshold is given, return csr_matrix. If False, return DataFrame. DataFrame includes regions names as columns.

DataFrame | ndarray | csr_matrix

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

Return region-specific factors.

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

batch_key (str | None (default: None)) – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

labels_key (str | None (default: None)) – key in adata.obs for label information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_labels’]. If None, assigns the same label to all the data.

categorical_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to categorical data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

continuous_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to continuous data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

layer (str | None (default: None)) – if not None, uses this as the key in adata.layers for raw count data.

Move model to device.

device (str | int) – Device to move model to. Options: ‘cpu’ for CPU, integer GPU index (eg. 0), or ‘cuda:X’ where X is the GPU index (eg. ‘cuda:0’). See torch.device for more info.

Trains the model using amortized variational inference.

max_epochs (int (default: 500)) – Number of passes through the dataset.

lr (float (default: 0.0001)) – Learning rate for optimization.

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices (int | list[int] | str (default: 'auto')) – The devices to use. Can be set to a non-negative index (int or str), a sequence of device indices (list or comma-separated str), the value -1 to indicate all available devices, or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then devices will be set to the first available device.

train_size (float | None (default: None)) – Size of training set in the range [0.0, 1.0].

validation_size (float | None (default: None)) – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set.

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

batch_size (int (default: 128)) – Minibatch size to use during training.

weight_decay (float (default: 0.001)) – weight decay regularization term for optimization

eps (float (default: 1e-08)) – Optimizer eps

early_stopping (bool (default: True)) – Whether to perform early stopping with respect to the validation set.

early_stopping_patience (int (default: 50)) – How many epochs to wait for improvement before early stopping

check_val_every_n_epoch (int | None (default: None)) – Check val every n train epochs. By default, val is not checked, unless early_stopping is True. If so, val is checked every epoch.

n_steps_kl_warmup (int | None (default: None)) – Number of training steps (minibatches) to scale weight on KL divergences from 0 to 1. Only activated when n_epochs_kl_warmup is set to None. If None, defaults to floor(0.75 * adata.n_obs).

n_epochs_kl_warmup (int | None (default: 50)) – Number of epochs to scale weight on KL divergences from 0 to 1. Overrides n_steps_kl_warmup when both are not None.

datasplitter_kwargs (dict | None (default: None)) – Additional keyword arguments passed into DataSplitter.

plan_kwargs (dict | None (default: None)) – Keyword args for TrainingPlan. Keyword arguments passed to train() will overwrite values present in plan_kwargs, when appropriate.

**kwargs – Other keyword args for Trainer.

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

scvi.model.LinearSCVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
PEAKVI.adata
```

Example 2 (python):
```python
PEAKVI.adata_manager
```

Example 3 (unknown):
```unknown
PEAKVI.device
```

Example 4 (unknown):
```unknown
PEAKVI.get_normalized_function_name
```

Example 5 (unknown):
```unknown
PEAKVI.history
```

Example 6 (unknown):
```unknown
PEAKVI.is_trained
```

Example 7 (unknown):
```unknown
PEAKVI.registry
```

Example 8 (unknown):
```unknown
PEAKVI.summary_string
```

Example 9 (unknown):
```unknown
PEAKVI.test_indices
```

Example 10 (unknown):
```unknown
PEAKVI.train_indices
```

Example 11 (unknown):
```unknown
PEAKVI.validation_indices
```

Example 12 (unknown):
```unknown
PEAKVI.convert_legacy_save()
```

Example 13 (unknown):
```unknown
PEAKVI.data_registry()
```

Example 14 (unknown):
```unknown
PEAKVI.deregister_manager()
```

Example 15 (unknown):
```unknown
PEAKVI.differential_accessibility()
```

Example 16 (unknown):
```unknown
PEAKVI.differential_expression()
```

Example 17 (unknown):
```unknown
PEAKVI.get_anndata_manager()
```

Example 18 (unknown):
```unknown
PEAKVI.get_elbo()
```

Example 19 (unknown):
```unknown
PEAKVI.get_feature_correlation_matrix()
```

Example 20 (unknown):
```unknown
PEAKVI.get_from_registry()
```

Example 21 (unknown):
```unknown
PEAKVI.get_importance_weights()
```

Example 22 (unknown):
```unknown
PEAKVI.get_latent_library_size()
```

Example 23 (unknown):
```unknown
PEAKVI.get_latent_representation()
```

Example 24 (unknown):
```unknown
PEAKVI.get_library_size_factors()
```

Example 25 (unknown):
```unknown
PEAKVI.get_likelihood_parameters()
```

Example 26 (unknown):
```unknown
PEAKVI.get_marginal_ll()
```

Example 27 (unknown):
```unknown
PEAKVI.get_normalized_accessibility()
```

Example 28 (unknown):
```unknown
PEAKVI.get_normalized_expression()
```

Example 29 (unknown):
```unknown
PEAKVI.get_reconstruction_error()
```

Example 30 (unknown):
```unknown
PEAKVI.get_region_factors()
```

Example 31 (unknown):
```unknown
PEAKVI.get_setup_arg()
```

Example 32 (unknown):
```unknown
PEAKVI.get_state_registry()
```

Example 33 (unknown):
```unknown
PEAKVI.get_var_names()
```

Example 34 (unknown):
```unknown
PEAKVI.load()
```

Example 35 (unknown):
```unknown
PEAKVI.load_query_data()
```

Example 36 (unknown):
```unknown
PEAKVI.load_registry()
```

Example 37 (unknown):
```unknown
PEAKVI.posterior_predictive_sample()
```

Example 38 (unknown):
```unknown
PEAKVI.prepare_query_anndata()
```

Example 39 (unknown):
```unknown
PEAKVI.prepare_query_mudata()
```

Example 40 (unknown):
```unknown
PEAKVI.register_manager()
```

Example 41 (unknown):
```unknown
PEAKVI.save()
```

Example 42 (unknown):
```unknown
PEAKVI.setup_anndata()
```

Example 43 (unknown):
```unknown
PEAKVI.to_device()
```

Example 44 (unknown):
```unknown
PEAKVI.train()
```

Example 45 (unknown):
```unknown
PEAKVI.transfer_fields()
```

Example 46 (unknown):
```unknown
PEAKVI.update_setup_method_args()
```

Example 47 (unknown):
```unknown
PEAKVI.view_anndata_setup()
```

Example 48 (unknown):
```unknown
PEAKVI.view_registry()
```

Example 49 (unknown):
```unknown
PEAKVI.view_setup_args()
```

Example 50 (unknown):
```unknown
PEAKVI.view_setup_method_args()
```

Example 51 (unknown):
```unknown
setup_anndata()
```

Example 52 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.PEAKVI.setup_anndata(adata, batch_key="batch")
>>> vae = scvi.model.PEAKVI(adata)
>>> vae.train()
```

Example 53 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.PEAKVI.setup_anndata(adata, batch_key="batch")
>>> vae = scvi.model.PEAKVI(adata)
>>> vae.train()
```

Example 54 (python):
```python
adata_manager
```

Example 55 (unknown):
```unknown
get_normalized_function_name
```

Example 56 (unknown):
```unknown
summary_string
```

Example 57 (unknown):
```unknown
test_indices
```

Example 58 (unknown):
```unknown
train_indices
```

Example 59 (unknown):
```unknown
validation_indices
```

Example 60 (unknown):
```unknown
convert_legacy_save
```

Example 61 (unknown):
```unknown
data_registry
```

Example 62 (unknown):
```unknown
deregister_manager
```

Example 63 (unknown):
```unknown
AnnDataManager
```

Example 64 (unknown):
```unknown
differential_accessibility
```

Example 65 (unknown):
```unknown
differential_expression
```

Example 66 (unknown):
```unknown
get_anndata_manager
```

Example 67 (unknown):
```unknown
AnnDataManager
```

Example 68 (unknown):
```unknown
get_feature_correlation_matrix
```

Example 69 (unknown):
```unknown
get_from_registry
```

Example 70 (unknown):
```unknown
get_importance_weights
```

Example 71 (unknown):
```unknown
get_latent_library_size
```

Example 72 (unknown):
```unknown
get_latent_representation
```

Example 73 (unknown):
```unknown
get_library_size_factors
```

Example 74 (unknown):
```unknown
get_likelihood_parameters
```

Example 75 (unknown):
```unknown
get_marginal_ll
```

Example 76 (unknown):
```unknown
get_normalized_accessibility
```

Example 77 (unknown):
```unknown
get_normalized_expression
```

Example 78 (unknown):
```unknown
get_reconstruction_error
```

Example 79 (unknown):
```unknown
get_region_factors
```

Example 80 (unknown):
```unknown
get_setup_arg
```

Example 81 (unknown):
```unknown
get_state_registry
```

Example 82 (unknown):
```unknown
get_var_names
```

Example 83 (unknown):
```unknown
load_query_data
```

Example 84 (unknown):
```unknown
load_registry
```

Example 85 (unknown):
```unknown
posterior_predictive_sample
```

Example 86 (unknown):
```unknown
prepare_query_anndata
```

Example 87 (unknown):
```unknown
prepare_query_mudata
```

Example 88 (unknown):
```unknown
register_manager
```

Example 89 (unknown):
```unknown
AnnDataManager
```

Example 90 (unknown):
```unknown
setup_anndata
```

Example 91 (unknown):
```unknown
transfer_fields
```

Example 92 (unknown):
```unknown
update_setup_method_args
```

Example 93 (unknown):
```unknown
view_anndata_setup
```

Example 94 (unknown):
```unknown
view_registry
```

Example 95 (unknown):
```unknown
view_setup_args
```

Example 96 (unknown):
```unknown
view_setup_method_args
```

Example 97 (unknown):
```unknown
output_dir_path
```

Example 98 (unknown):
```unknown
self.data_registry
```

Example 99 (unknown):
```unknown
AnnDataManager
```

Example 100 (unknown):
```unknown
AnnDataManager
```

Example 101 (unknown):
```unknown
pandas.DataFrame.query()
```

Example 102 (unknown):
```unknown
setup_anndata
```

Example 103 (unknown):
```unknown
scvi.model.base.DifferentialComputation.get_bayes_factors()
```

Example 104 (unknown):
```unknown
pandas.DataFrame.query()
```

Example 105 (unknown):
```unknown
setup_anndata
```

Example 106 (unknown):
```unknown
'importance'
```

Example 107 (unknown):
```unknown
filter_outlier_cells()
```

Example 108 (unknown):
```unknown
get_importance_weights()
```

Example 109 (unknown):
```unknown
scvi.model.base.DifferentialComputation.get_bayes_factors()
```

Example 110 (unknown):
```unknown
AnnDataManager
```

Example 111 (unknown):
```unknown
AnnDataManager
```

Example 112 (unknown):
```unknown
AnnDataManager
```

Example 113 (unknown):
```unknown
scvi.settings.batch_size
```

Example 114 (unknown):
```unknown
self._validate_anndata
```

Example 115 (unknown):
```unknown
Distribution
```

Example 116 (unknown):
```unknown
Distribution
```

Example 117 (unknown):
```unknown
return_dist
```

Example 118 (unknown):
```unknown
scvi.settings.batch_size
```

Example 119 (unknown):
```unknown
(n_obs, n_latent)
```

Example 120 (unknown):
```unknown
return_dist
```

Example 121 (unknown):
```unknown
(n_obs, n_latent)
```

Example 122 (unknown):
```unknown
marginal_ll
```

Example 123 (unknown):
```unknown
scvi.settings.batch_size
```

Example 124 (unknown):
```unknown
marginal_ll
```

Example 125 (unknown):
```unknown
'importance'
```

Example 126 (unknown):
```unknown
get_importance_weights()
```

Example 127 (unknown):
```unknown
scvi.settings.batch_size
```

Example 128 (unknown):
```unknown
LightningDataModule
```

Example 129 (unknown):
```unknown
EXPERIMENTAL
```

Example 130 (unknown):
```unknown
LightningDataModule
```

Example 131 (unknown):
```unknown
DataSplitter
```

Example 132 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 133 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 134 (unknown):
```unknown
BaseModelClass
```

Example 135 (unknown):
```unknown
LightningDataModule
```

Example 136 (unknown):
```unknown
EXPERIMENTAL
```

Example 137 (unknown):
```unknown
LightningDataModule
```

Example 138 (unknown):
```unknown
DataSplitter
```

Example 139 (unknown):
```unknown
scvi.settings.batch_size
```

Example 140 (unknown):
```unknown
BaseModelClass._make_data_loader
```

Example 141 (unknown):
```unknown
(n_obs, n_vars)
```

Example 142 (unknown):
```unknown
n_samples == 1
```

Example 143 (unknown):
```unknown
(n_obs, n_vars, n_samples)
```

Example 144 (unknown):
```unknown
BaseModelClass
```

Example 145 (unknown):
```unknown
BaseModelClass
```

Example 146 (unknown):
```unknown
AnnDataManager
```

Example 147 (unknown):
```unknown
AnnDataManager
```

Example 148 (unknown):
```unknown
setup_anndata()
```

Example 149 (unknown):
```unknown
AnnDataManager
```

Example 150 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 151 (unknown):
```unknown
AnnDataManager
```

Example 152 (unknown):
```unknown
AnnDataManager
```

Example 153 (unknown):
```unknown
LightningDataModule
```

Example 154 (unknown):
```unknown
EXPERIMENTAL
```

Example 155 (unknown):
```unknown
LightningDataModule
```

Example 156 (unknown):
```unknown
DataSplitter
```

Example 157 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 158 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 159 (unknown):
```unknown
DataSplitter
```

Example 160 (unknown):
```unknown
TrainingPlan
```

Example 161 (unknown):
```unknown
setup_anndata
```

Example 162 (unknown):
```unknown
transfer_fields()
```

Example 163 (python):
```python
PEAKVI.adata
```

Example 164 (python):
```python
PEAKVI.adata_manager
```

Example 165 (unknown):
```unknown
PEAKVI.device
```

Example 166 (unknown):
```unknown
PEAKVI.get_normalized_function_name
```

Example 167 (unknown):
```unknown
PEAKVI.history
```

Example 168 (unknown):
```unknown
PEAKVI.is_trained
```

Example 169 (unknown):
```unknown
PEAKVI.registry
```

Example 170 (unknown):
```unknown
PEAKVI.summary_string
```

Example 171 (unknown):
```unknown
PEAKVI.test_indices
```

Example 172 (unknown):
```unknown
PEAKVI.train_indices
```

Example 173 (unknown):
```unknown
PEAKVI.validation_indices
```

Example 174 (unknown):
```unknown
PEAKVI.convert_legacy_save()
```

Example 175 (unknown):
```unknown
PEAKVI.data_registry()
```

Example 176 (unknown):
```unknown
PEAKVI.deregister_manager()
```

Example 177 (unknown):
```unknown
PEAKVI.differential_accessibility()
```

Example 178 (unknown):
```unknown
PEAKVI.differential_expression()
```

Example 179 (unknown):
```unknown
PEAKVI.get_anndata_manager()
```

Example 180 (unknown):
```unknown
PEAKVI.get_elbo()
```

Example 181 (unknown):
```unknown
PEAKVI.get_feature_correlation_matrix()
```

Example 182 (unknown):
```unknown
PEAKVI.get_from_registry()
```

Example 183 (unknown):
```unknown
PEAKVI.get_importance_weights()
```

Example 184 (unknown):
```unknown
PEAKVI.get_latent_library_size()
```

Example 185 (unknown):
```unknown
PEAKVI.get_latent_representation()
```

Example 186 (unknown):
```unknown
PEAKVI.get_library_size_factors()
```

Example 187 (unknown):
```unknown
PEAKVI.get_likelihood_parameters()
```

Example 188 (unknown):
```unknown
PEAKVI.get_marginal_ll()
```

Example 189 (unknown):
```unknown
PEAKVI.get_normalized_accessibility()
```

Example 190 (unknown):
```unknown
PEAKVI.get_normalized_expression()
```

Example 191 (unknown):
```unknown
PEAKVI.get_reconstruction_error()
```

Example 192 (unknown):
```unknown
PEAKVI.get_region_factors()
```

Example 193 (unknown):
```unknown
PEAKVI.get_setup_arg()
```

Example 194 (unknown):
```unknown
PEAKVI.get_state_registry()
```

Example 195 (unknown):
```unknown
PEAKVI.get_var_names()
```

Example 196 (unknown):
```unknown
PEAKVI.load()
```

Example 197 (unknown):
```unknown
PEAKVI.load_query_data()
```

Example 198 (unknown):
```unknown
PEAKVI.load_registry()
```

Example 199 (unknown):
```unknown
PEAKVI.posterior_predictive_sample()
```

Example 200 (unknown):
```unknown
PEAKVI.prepare_query_anndata()
```

Example 201 (unknown):
```unknown
PEAKVI.prepare_query_mudata()
```

Example 202 (unknown):
```unknown
PEAKVI.register_manager()
```

Example 203 (unknown):
```unknown
PEAKVI.save()
```

Example 204 (unknown):
```unknown
PEAKVI.setup_anndata()
```

Example 205 (unknown):
```unknown
PEAKVI.to_device()
```

Example 206 (unknown):
```unknown
PEAKVI.train()
```

Example 207 (unknown):
```unknown
PEAKVI.transfer_fields()
```

Example 208 (unknown):
```unknown
PEAKVI.update_setup_method_args()
```

Example 209 (unknown):
```unknown
PEAKVI.view_anndata_setup()
```

Example 210 (unknown):
```unknown
PEAKVI.view_registry()
```

Example 211 (unknown):
```unknown
PEAKVI.view_setup_args()
```

Example 212 (unknown):
```unknown
PEAKVI.view_setup_method_args()
```

---

## scvi.model.base.PyroSampleMixin — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.PyroSampleMixin.html

**Contents:**
- scvi.model.base.PyroSampleMixin
- Contents
- scvi.model.base.PyroSampleMixin#
- Methods table#
- Methods#

Mixin class for generating samples from posterior distribution.

Works using both minibatches and full data.

sample_posterior([adata, input_dl, indices, ...])

Summarise posterior distribution.

Summarise posterior distribution.

Generate samples from posterior distribution for each parameter and compute mean, 5th/95th quantiles, standard deviation.

adata (AnnData | None (default: None)) – AnnData object to use for sampling. If None, uses the registered AnnData object.

input_dl (AnnDataLoader | None (default: None)) – DataLoader object to use for sampling. If None, creates one based on adata.

indices (np.ndarray | None (default: None)) – Indices of cells to use for sampling. If None, uses all cells.

num_samples (int (default: 1000)) – Number of posterior samples to generate.

return_sites (list | None (default: None)) – List of variables for which to generate posterior samples, defaults to all variables.

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

device (int | str (default: 'auto')) – The device to use. Can be set to a non-negative index (int or str) or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then device will be set to the first available device.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

return_observed (bool (default: False)) – Return observed sites/variables? Observed count matrix can be very large so not returned by default.

return_samples (bool (default: False)) – Return all generated posterior samples in addition to sample mean, 5th/95th quantile and SD?

summary_frequency (int | None (default: None)) – Compute summary_fn after summary_frequency batches. Reduces memory footprint.

summary_fun (dict[str, Callable] | None (default: None)) – a dict in the form {“means”: np.mean, “std”: np.std} which specifies posterior distribution summaries to compute and which names to use. See below for default returns.

sample_kwargs – Keyword arguments for _get_posterior_samples().

post_sample_means: Dict[str, np.ndarray]Mean of the posterior distribution for each variable, a dictionary of numpy arrays for each variable; post_sample_q05: Dict[str, np.ndarray]5th quantile of the posterior distribution for each variable; post_sample_q05: Dict[str, np.ndarray]95th quantile of the posterior distribution for each variable; post_sample_q05: Dict[str, np.ndarray]Standard deviation of the posterior distribution for each variable; posterior_samples: Optional[Dict[str, np.ndarray]]Posterior distribution samples for each variable as numpy arrays of shape (n_samples, …) (Optional).

Mean of the posterior distribution for each variable, a dictionary of numpy arrays for each variable;

5th quantile of the posterior distribution for each variable;

95th quantile of the posterior distribution for each variable;

Standard deviation of the posterior distribution for each variable;

Posterior distribution samples for each variable as numpy arrays of shape (n_samples, …) (Optional).

Note for developers: requires overwritten list_obs_plate_vars property, which lists observation/minibatch plate name and variables. See list_obs_plate_vars for details of the variables it should contain. This dictionary can be returned by model class property self.module.model.list_obs_plate_vars to keep all model-specific variables in one place.

scvi.model.base.PyroSviTrainMixin

scvi.model.base.PyroJitGuideWarmup

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
PyroSampleMixin
```

Example 2 (unknown):
```unknown
PyroSampleMixin.sample_posterior()
```

Example 3 (unknown):
```unknown
sample_posterior
```

Example 4 (unknown):
```unknown
_get_posterior_samples()
```

Example 5 (unknown):
```unknown
list_obs_plate_vars
```

Example 6 (unknown):
```unknown
list_obs_plate_vars
```

Example 7 (unknown):
```unknown
PyroSampleMixin
```

Example 8 (unknown):
```unknown
PyroSampleMixin.sample_posterior()
```

---

## scvi.model.TOTALVI — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.TOTALVI.html

**Contents:**
- scvi.model.TOTALVI
- Contents
- scvi.model.TOTALVI#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

total Variational Inference [Gayoso et al., 2021].

adata (AnnData | MuData) – AnnOrMuData object that has been registered via setup_anndata() or setup_mudata().

n_latent (int (default: 20)) – Dimensionality of the latent space.

gene_dispersion (Literal['gene', 'gene-batch', 'gene-label', 'gene-cell'] (default: 'gene')) – One of the following: 'gene' - genes_dispersion parameter of NB is constant per gene across cells 'gene-batch' - genes_dispersion can differ between different batches 'gene-label' - genes_dispersion can differ between different labels

One of the following:

'gene' - genes_dispersion parameter of NB is constant per gene across cells

'gene-batch' - genes_dispersion can differ between different batches

'gene-label' - genes_dispersion can differ between different labels

protein_dispersion (Literal['protein', 'protein-batch', 'protein-label'] (default: 'protein')) – One of the following: 'protein' - protein_dispersion parameter is constant per protein across cells 'protein-batch' - protein_dispersion can differ between different batches NOT TESTED 'protein-label' - protein_dispersion can differ between different labels NOT TESTED

One of the following:

'protein' - protein_dispersion parameter is constant per protein across cells

'protein-batch' - protein_dispersion can differ between different batches NOT TESTED

'protein-label' - protein_dispersion can differ between different labels NOT TESTED

gene_likelihood (Literal['zinb', 'nb'] (default: 'nb')) – One of: 'nb' - Negative binomial distribution 'zinb' - Zero-inflated negative binomial distribution

'nb' - Negative binomial distribution

'zinb' - Zero-inflated negative binomial distribution

latent_distribution (Literal['normal', 'ln'] (default: 'normal')) – One of: 'normal' - Normal distribution 'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

'normal' - Normal distribution

'ln' - Logistic normal distribution (Normal(0, I) transformed by softmax)

empirical_protein_background_prior (str | bool | None (default: None)) – Set the initialization of protein background prior empirically. This option fits a GMM for each of 100 cells per batch and averages the distributions. Note that even with this option set to True, this only initializes a parameter that is learned during inference. If False, randomly initializes. The default (None), sets this to True if greater than 10 proteins are used.

override_missing_proteins (bool (default: False)) – If True, will not treat proteins with all 0 expression in a particular batch as missing.

**model_kwargs – Keyword args for TOTALVAE

See further usage examples in the following tutorials:

CITE-seq analysis with totalVI

Integration of CITE-seq and scRNA-seq data

Reference mapping with SCVI-Tools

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

Estimates for the parameters of the likelihood \(p(x, y \mid z)\).

get_marginal_ll([adata, indices, ...])

Compute the marginal log-likehood of the data.

get_normalized_expression([adata, indices, ...])

Returns the normalized gene expression and protein expression.

get_protein_background_mean(adata, indices, ...)

Get protein background mean.

get_protein_foreground_probability([adata, ...])

Returns the foreground probability for proteins.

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

minify_mudata([minified_data_type, ...])

Minify the model's adata.

posterior_predictive_sample([adata, ...])

Generate observation samples from the posterior predictive distribution.

prepare_query_anndata(adata, reference_model)

Prepare data for query integration.

prepare_query_mudata(mdata, reference_model)

Prepare multimodal dataset for query integration.

register_manager(adata_manager)

Registers an AnnDataManager instance with this model class.

save(dir_path[, prefix, overwrite, ...])

Save the state of the model.

setup_anndata(adata, protein_expression_obsm_key)

Sets up the AnnData object for this model.

setup_mudata(mdata[, rna_layer, ...])

Sets up the MuData object for this model.

Move model to device.

train([max_epochs, lr, accelerator, ...])

Trains the model using amortized variational inference.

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

Implements “vanilla” DE [Lopez et al., 2018]. and “change” mode DE [Boyeau et al., 2019].

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

groupby (str | None (default: None)) – The key of the observations grouping to consider.

group1 (Iterable[str] | None (default: None)) – Subset of groups, e.g. [‘g1’, ‘g2’, ‘g3’], to which comparison shall be restricted, or all groups in groupby (default).

group2 (str | None (default: None)) – If None, compare each group in group1 to the union of the rest of the groups in groupby. If a group identifier, compare with respect to this group.

idx1 (Sequence[int] | Sequence[bool] | str | None (default: None)) – idx1 and idx2 can be used as an alternative to the AnnData keys. Custom identifier for group1 that can be of three sorts: (1) a boolean mask, (2) indices, or (3) a string. If it is a string, then it will query indices that verifies conditions on adata.obs, as described in pandas.DataFrame.query() If idx1 is not None, this option overrides group1 and group2.

idx2 (Sequence[int] | Sequence[bool] | str | None (default: None)) – Custom identifier for group2 that has the same properties as idx1. By default, includes all cells not specified in idx1.

mode (Literal['vanilla', 'change'] (default: 'change')) – Method for differential expression. See user guide for full explanation.

delta (float (default: 0.25)) – specific case of region inducing differential expression. In this case, we suppose that \(R \setminus [-\delta, \delta]\) does not induce differential expression (change model default case).

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

all_stats (bool (default: True)) – Concatenate count statistics (e.g., mean expression group 1) to DE results.

batch_correction (bool (default: False)) – Whether to correct for batch effects in DE inference.

batchid1 (Iterable[str] | None (default: None)) – Subset of categories from batch_key registered in setup_anndata, e.g. [‘batch1’, ‘batch2’, ‘batch3’], for group1. Only used if batch_correction is True, and by default all categories are used.

batchid2 (Iterable[str] | None (default: None)) – Same as batchid1 for group2. batchid2 must either have null intersection with batchid1, or be exactly equal to batchid1. When the two sets are exactly equal, cells are compared by decoding on the same batch. When sets have null intersection, cells from group1 and group2 are decoded on each group in group1 and group2, respectively.

fdr_target (float (default: 0.05)) – Tag features as DE based on posterior expected false discovery rate.

silent (bool (default: False)) – If True, disables the progress bar. Default: False.

protein_prior_count (float (default: 0.1)) – Prior count added to protein expression before LFC computation

scale_protein (bool (default: False)) – Force protein values to sum to one in every single cell (post-hoc normalization)

sample_protein_mixing (bool (default: False)) – Sample the protein mixture component, i.e., use the parameter to sample a Bernoulli that determines if expression is from foreground/background.

include_protein_background (bool (default: False)) – Include the protein background component as part of the protein expression

use_field (list (default: None)) – By default uses protein and RNA field disable here to perform only RNA or protein DE.

pseudocounts (float | None (default: 1e-05)) – pseudocount offset used for the mode change. When None, observations from non-expressed genes are used to estimate its value.

**kwargs – Keyword args for scvi.model.base.DifferentialComputation.get_bayes_factors()

Differential expression DataFrame.

Retrieves the AnnDataManager for a given AnnData object.

Requires self.id has been set. Checks for an AnnDataManager specific to this model instance.

adata (AnnData | MuData) – AnnData object to find manager instance for.

required (bool (default: False)) – If True, errors on missing manager. Otherwise, returns None when manager is missing.

AnnDataManager | None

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

adata (default: None) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (default: None) – Indices of cells in adata to use. If None, all cells are used.

n_samples (int (default: 10)) – Number of posterior samples to use for estimation.

batch_size (int (default: 64)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

rna_size_factor (int (default: 1000)) – size factor for RNA prior to sampling gamma distribution

transform_batch (Sequence[int | float | str] | None (default: None)) – Batches to condition on. If transform_batch is: None, then real observed batch is used int, then batch transform_batch is used list of int, then values are averaged over provided batches.

Batches to condition on. If transform_batch is:

None, then real observed batch is used

int, then batch transform_batch is used

list of int, then values are averaged over provided batches.

correlation_type (Literal['spearman', 'pearson'] (default: 'spearman')) – One of “pearson”, “spearman”.

log_transform (bool (default: False)) – Whether to log transform denoised values prior to correlation calculation.

Gene-protein-gene-protein correlation matrix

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

This is denoted as \(\ell_n\) in the totalVI paper.

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

give_mean (bool (default: True)) – Return the mean or a sample from the posterior distribution.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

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

Estimates for the parameters of the likelihood \(p(x, y \mid z)\).

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

n_samples (int | None (default: 1)) – Number of posterior samples to use for estimation.

give_mean (bool | None (default: False)) – Return expected value of parameters or a samples

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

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

Returns the normalized gene expression and protein expression.

This is denoted as \(\rho_n\) in the totalVI paper for genes, and TODO for proteins, \((1-\pi_{nt})\alpha_{nt}\beta_{nt}\).

adata (default: None) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (default: None) – Indices of cells in adata to use. If None, all cells are used.

n_samples_overall (int | None (default: None)) – Number of samples to use in total

transform_batch (Sequence[int | float | str] | None (default: None)) – Batch to condition on. If transform_batch is: None, then real observed batch is used int, then batch transform_batch is used List[int], then average over batches in list

Batch to condition on. If transform_batch is:

None, then real observed batch is used

int, then batch transform_batch is used

List[int], then average over batches in list

gene_list (Sequence[str] | None (default: None)) – Return frequencies of expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

protein_list (Sequence[str] | None (default: None)) – Return protein expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

library_size (Union[float, Literal['latent'], None] (default: 1)) – Scale the expression frequencies to a common library size. This allows gene expression levels to be interpreted on a common scale of relevant magnitude.

n_samples (int (default: 1)) – Get sample scale from multiple samples.

sample_protein_mixing (bool (default: False)) – Sample mixing bernoulli, setting background to zero

scale_protein (bool (default: False)) – Make protein expression sum to 1

include_protein_background (bool (default: False)) – Include background component for protein expression

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

return_mean (bool (default: True)) – Whether to return the mean of the samples.

return_numpy (bool | None (default: None)) – Return a np.ndarray instead of a pd.DataFrame. Includes gene names as columns. If either n_samples=1 or return_mean=True, defaults to False. Otherwise, it defaults to True.

tuple[ndarray | DataFrame, ndarray | DataFrame]

gene_normalized_expression - normalized expression for RNA protein_normalized_expression - normalized expression for proteins If n_samples > 1 and return_mean is False, then the shape is (samples, cells, genes). Otherwise, shape is (cells, genes). Return type is pd.DataFrame unless return_numpy is True.

gene_normalized_expression - normalized expression for RNA

protein_normalized_expression - normalized expression for proteins

If n_samples > 1 and return_mean is False, then the shape is (samples, cells, genes). Otherwise, shape is (cells, genes). Return type is pd.DataFrame unless return_numpy is True.

Get protein background mean.

Returns the foreground probability for proteins.

This is denoted as \((1 - \pi_{nt})\) in the totalVI paper.

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

transform_batch (Sequence[int | float | str] | None (default: None)) – Batch to condition on. If transform_batch is: None, then real observed batch is used int, then batch transform_batch is used List[int], then average over batches in list

Batch to condition on. If transform_batch is:

None, then real observed batch is used

int, then batch transform_batch is used

List[int], then average over batches in list

protein_list (Sequence[str] | None (default: None)) – Return protein expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

n_samples (int (default: 1)) – Number of posterior samples to use for estimation.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

return_mean (bool (default: True)) – Whether to return the mean of the samples.

return_numpy (bool | None (default: None)) – Return a ndarray instead of a DataFrame. DataFrame includes gene names as columns. If either n_samples=1 or return_mean=True, defaults to False. Otherwise, it defaults to True.

foreground_probability - probability foreground for each protein If n_samples > 1 and return_mean is False, then the shape is (samples, cells, genes). Otherwise, shape is (cells, genes). In this case, return type is DataFrame unless return_numpy is True.

foreground_probability - probability foreground for each protein

If n_samples > 1 and return_mean is False, then the shape is (samples, cells, genes). Otherwise, shape is (cells, genes). In this case, return type is DataFrame unless return_numpy is True.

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

Minify the model’s adata.

Minifies the MuData object associated with the model according to the method specified by minified_data_type and registers the new fields with the model’s AnnDataManager. This also sets the minified_data_type attribute of the underlying BaseModuleClass instance.

minified_data_type (Literal['latent_posterior_parameters'] (default: 'latent_posterior_parameters')) – Method for minifying the data. One of the following: "latent_posterior_parameters": Store the latent posterior mean and variance inobsm using the keys use_latent_qzm_key and use_latent_qzv_key. "latent_posterior_parameters_with_counts": Store the latent posterior mean andvariance in obsm using the keys use_latent_qzm_key and use_latent_qzv_key, and the raw count data in X.

Method for minifying the data. One of the following:

obsm using the keys use_latent_qzm_key and use_latent_qzv_key.

variance in obsm using the keys use_latent_qzm_key and use_latent_qzv_key, and the raw count data in X.

use_latent_qzm_key (str (default: 'X_latent_qzm')) – Key to use for storing the latent posterior mean in obsm when minified_data_type is "latent_posterior".

use_latent_qzv_key (str (default: 'X_latent_qzv')) – Key to use for storing the latent posterior variance in obsm when minified_data_type is "latent_posterior".

The modification is not done inplace – instead the model is assigned a new (minified) version of the MuData.

Generate observation samples from the posterior predictive distribution.

The posterior predictive distribution is written as \(p(\hat{x}, \hat{y} \mid x, y)\).

adata (AnnData | MuData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

n_samples (int (default: 1)) – Number of required samples for each cell

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

gene_list (Sequence[str] | None (default: None)) – Names of genes of interest

protein_list (Sequence[str] | None (default: None)) – Names of proteins of interest

x_new : ndarray tensor with shape (n_cells, n_genes, n_samples)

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

protein_expression_obsm_key (str) – key in adata.obsm for protein expression data.

protein_names_uns_key (str | None (default: None)) – key in adata.uns for protein names. If None, will use the column names of adata.obsm[protein_expression_obsm_key] if it is a DataFrame, else will assign sequential names to proteins.

batch_key (str | None (default: None)) – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

panel_key (str | None (default: None)) – key in ‘adata.obs’ for the various panels used to measure proteins.

layer (str | None (default: None)) – if not None, uses this as the key in adata.layers for raw count data.

size_factor_key (str | None (default: None)) – key in adata.obs for size factor information. Instead of using library size as a size factor, the provided size factor column will be used as offset in the mean of the likelihood. Assumed to be on linear scale.

categorical_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to categorical data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

continuous_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to continuous data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

None. Adds the following fields: .uns[‘_scvi’]scvi setup dictionary .obs[‘_scvi_labels’]labels encoded as integers .obs[‘_scvi_batch’]batch encoded as integers

None. Adds the following fields:

scvi setup dictionary

labels encoded as integers

batch encoded as integers

Sets up the MuData object for this model.

A mapping will be created between data fields used by this model to their respective locations in adata. None of the data in adata are modified. Only adds fields to adata.

mdata (MuData) – MuData object. Rows represent cells, columns represent features.

rna_layer (str | None (default: None)) – RNA layer key. If None, will use .X of specified modality key.

protein_layer (str | None (default: None)) – Protein layer key. If None, will use .X of specified modality key.

batch_key (str | None (default: None)) – key in adata.obs for batch information. Categories will automatically be converted into integer categories and saved to adata.obs[‘_scvi_batch’]. If None, assigns the same batch to all the data.

panel_key (str | None (default: None)) – key in ‘adata.obs’ for the various panels used to measure proteins.

size_factor_key (str | None (default: None)) – key in adata.obs for size factor information. Instead of using library size as a size factor, the provided size factor column will be used as offset in the mean of the likelihood. Assumed to be on linear scale.

categorical_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to categorical data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

continuous_covariate_keys (list[str] | None (default: None)) – keys in adata.obs that correspond to continuous data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do _not_ want to correct for.

modalities (dict[str, str] | None (default: None)) – Dictionary mapping parameters to modalities.

Move model to device.

device (str | int) – Device to move model to. Options: ‘cpu’ for CPU, integer GPU index (eg. 0), or ‘cuda:X’ where X is the GPU index (eg. ‘cuda:0’). See torch.device for more info.

Trains the model using amortized variational inference.

max_epochs (int | None (default: None)) – Number of passes through the dataset.

lr (float (default: 0.004)) – Learning rate for optimization.

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices (int | list[int] | str (default: 'auto')) – The devices to use. Can be set to a non-negative index (int or str), a sequence of device indices (list or comma-separated str), the value -1 to indicate all available devices, or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then devices will be set to the first available device.

train_size (float | None (default: None)) – Size of training set in the range [0.0, 1.0].

validation_size (float | None (default: None)) – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set.

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

batch_size (int (default: 256)) – Minibatch size to use during training.

early_stopping (bool (default: True)) – Whether to perform early stopping with respect to the validation set.

check_val_every_n_epoch (int | None (default: None)) – Check val every n train epochs. By default, val is not checked, unless early_stopping is True or reduce_lr_on_plateau is True. If either of the latter conditions are met, val is checked every epoch.

reduce_lr_on_plateau (bool (default: True)) – Reduce learning rate on plateau of validation metric (default is ELBO).

n_steps_kl_warmup (int | None (default: None)) – Number of training steps (minibatches) to scale weight on KL divergences from 0 to 1. Only activated when n_epochs_kl_warmup is set to None. If None, defaults to floor(0.75 * adata.n_obs).

n_epochs_kl_warmup (int | None (default: None)) – Number of epochs to scale weight on KL divergences from 0 to 1. Overrides n_steps_kl_warmup when both are not None.

adversarial_classifier (bool | None (default: None)) – Whether to use adversarial classifier in the latent space. This helps mixing when there are missing proteins in any of the batches. Defaults to True is missing proteins are detected.

datasplitter_kwargs (dict | None (default: None)) – Additional keyword arguments passed into DataSplitter.

plan_kwargs (dict | None (default: None)) – Keyword args for AdversarialTrainingPlan. Keyword arguments passed to train() will overwrite values present in plan_kwargs, when appropriate.

external_indexing (list[array] (default: None)) – A list of data split indices in the order of training, validation, and test sets. Validation and test set are not required and can be left empty.

**kwargs – Other keyword args for Trainer.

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

Example 1 (python):
```python
TOTALVI.adata
```

Example 2 (python):
```python
TOTALVI.adata_manager
```

Example 3 (unknown):
```unknown
TOTALVI.device
```

Example 4 (unknown):
```unknown
TOTALVI.get_normalized_function_name
```

Example 5 (unknown):
```unknown
TOTALVI.history
```

Example 6 (unknown):
```unknown
TOTALVI.is_trained
```

Example 7 (unknown):
```unknown
TOTALVI.minified_data_type
```

Example 8 (unknown):
```unknown
TOTALVI.registry
```

Example 9 (unknown):
```unknown
TOTALVI.summary_string
```

Example 10 (unknown):
```unknown
TOTALVI.test_indices
```

Example 11 (unknown):
```unknown
TOTALVI.train_indices
```

Example 12 (unknown):
```unknown
TOTALVI.validation_indices
```

Example 13 (unknown):
```unknown
TOTALVI.convert_legacy_save()
```

Example 14 (unknown):
```unknown
TOTALVI.data_registry()
```

Example 15 (unknown):
```unknown
TOTALVI.deregister_manager()
```

Example 16 (unknown):
```unknown
TOTALVI.differential_expression()
```

Example 17 (unknown):
```unknown
TOTALVI.get_anndata_manager()
```

Example 18 (unknown):
```unknown
TOTALVI.get_elbo()
```

Example 19 (unknown):
```unknown
TOTALVI.get_feature_correlation_matrix()
```

Example 20 (unknown):
```unknown
TOTALVI.get_from_registry()
```

Example 21 (unknown):
```unknown
TOTALVI.get_importance_weights()
```

Example 22 (unknown):
```unknown
TOTALVI.get_latent_library_size()
```

Example 23 (unknown):
```unknown
TOTALVI.get_latent_representation()
```

Example 24 (unknown):
```unknown
TOTALVI.get_likelihood_parameters()
```

Example 25 (unknown):
```unknown
TOTALVI.get_marginal_ll()
```

Example 26 (unknown):
```unknown
TOTALVI.get_normalized_expression()
```

Example 27 (unknown):
```unknown
TOTALVI.get_protein_background_mean()
```

Example 28 (unknown):
```unknown
TOTALVI.get_protein_foreground_probability()
```

Example 29 (unknown):
```unknown
TOTALVI.get_reconstruction_error()
```

Example 30 (unknown):
```unknown
TOTALVI.get_setup_arg()
```

Example 31 (unknown):
```unknown
TOTALVI.get_state_registry()
```

Example 32 (unknown):
```unknown
TOTALVI.get_var_names()
```

Example 33 (unknown):
```unknown
TOTALVI.load()
```

Example 34 (unknown):
```unknown
TOTALVI.load_query_data()
```

Example 35 (unknown):
```unknown
TOTALVI.load_registry()
```

Example 36 (python):
```python
TOTALVI.minify_adata()
```

Example 37 (unknown):
```unknown
TOTALVI.minify_mudata()
```

Example 38 (unknown):
```unknown
TOTALVI.posterior_predictive_sample()
```

Example 39 (unknown):
```unknown
TOTALVI.prepare_query_anndata()
```

Example 40 (unknown):
```unknown
TOTALVI.prepare_query_mudata()
```

Example 41 (unknown):
```unknown
TOTALVI.register_manager()
```

Example 42 (unknown):
```unknown
TOTALVI.save()
```

Example 43 (unknown):
```unknown
TOTALVI.setup_anndata()
```

Example 44 (unknown):
```unknown
TOTALVI.setup_mudata()
```

Example 45 (unknown):
```unknown
TOTALVI.to_device()
```

Example 46 (unknown):
```unknown
TOTALVI.train()
```

Example 47 (unknown):
```unknown
TOTALVI.transfer_fields()
```

Example 48 (unknown):
```unknown
TOTALVI.update_setup_method_args()
```

Example 49 (unknown):
```unknown
TOTALVI.view_anndata_setup()
```

Example 50 (unknown):
```unknown
TOTALVI.view_registry()
```

Example 51 (unknown):
```unknown
TOTALVI.view_setup_args()
```

Example 52 (unknown):
```unknown
TOTALVI.view_setup_method_args()
```

Example 53 (unknown):
```unknown
setup_anndata()
```

Example 54 (unknown):
```unknown
setup_mudata()
```

Example 55 (unknown):
```unknown
'gene-batch'
```

Example 56 (unknown):
```unknown
'gene-label'
```

Example 57 (unknown):
```unknown
'gene-cell'
```

Example 58 (unknown):
```unknown
'gene-batch'
```

Example 59 (unknown):
```unknown
'gene-label'
```

Example 60 (unknown):
```unknown
'protein-batch'
```

Example 61 (unknown):
```unknown
'protein-label'
```

Example 62 (unknown):
```unknown
'protein-batch'
```

Example 63 (unknown):
```unknown
'protein-label'
```

Example 64 (unknown):
```unknown
>>> mdata = mudata.read_h5mu(path_to_mudata)
>>> scvi.model.TOTALVI.setup_mudata(
        mdata, modalities={"rna_layer": "rna", "protein_layer": "prot"}
>>> vae = scvi.model.TOTALVI(mdata)
>>> vae.train()
>>> mdata.obsm["X_totalVI"] = vae.get_latent_representation()
```

Example 65 (unknown):
```unknown
>>> mdata = mudata.read_h5mu(path_to_mudata)
>>> scvi.model.TOTALVI.setup_mudata(
        mdata, modalities={"rna_layer": "rna", "protein_layer": "prot"}
>>> vae = scvi.model.TOTALVI(mdata)
>>> vae.train()
>>> mdata.obsm["X_totalVI"] = vae.get_latent_representation()
```

Example 66 (python):
```python
adata_manager
```

Example 67 (unknown):
```unknown
get_normalized_function_name
```

Example 68 (unknown):
```unknown
minified_data_type
```

Example 69 (unknown):
```unknown
summary_string
```

Example 70 (unknown):
```unknown
test_indices
```

Example 71 (unknown):
```unknown
train_indices
```

Example 72 (unknown):
```unknown
validation_indices
```

Example 73 (unknown):
```unknown
convert_legacy_save
```

Example 74 (unknown):
```unknown
data_registry
```

Example 75 (unknown):
```unknown
deregister_manager
```

Example 76 (unknown):
```unknown
AnnDataManager
```

Example 77 (unknown):
```unknown
differential_expression
```

Example 78 (unknown):
```unknown
get_anndata_manager
```

Example 79 (unknown):
```unknown
AnnDataManager
```

Example 80 (unknown):
```unknown
get_feature_correlation_matrix
```

Example 81 (unknown):
```unknown
get_from_registry
```

Example 82 (unknown):
```unknown
get_importance_weights
```

Example 83 (unknown):
```unknown
get_latent_library_size
```

Example 84 (unknown):
```unknown
get_latent_representation
```

Example 85 (unknown):
```unknown
get_likelihood_parameters
```

Example 86 (unknown):
```unknown
get_marginal_ll
```

Example 87 (unknown):
```unknown
get_normalized_expression
```

Example 88 (unknown):
```unknown
get_protein_background_mean
```

Example 89 (unknown):
```unknown
get_protein_foreground_probability
```

Example 90 (unknown):
```unknown
get_reconstruction_error
```

Example 91 (unknown):
```unknown
get_setup_arg
```

Example 92 (unknown):
```unknown
get_state_registry
```

Example 93 (unknown):
```unknown
get_var_names
```

Example 94 (unknown):
```unknown
load_query_data
```

Example 95 (unknown):
```unknown
load_registry
```

Example 96 (python):
```python
minify_adata
```

Example 97 (unknown):
```unknown
minify_mudata
```

Example 98 (unknown):
```unknown
posterior_predictive_sample
```

Example 99 (unknown):
```unknown
prepare_query_anndata
```

Example 100 (unknown):
```unknown
prepare_query_mudata
```

Example 101 (unknown):
```unknown
register_manager
```

Example 102 (unknown):
```unknown
AnnDataManager
```

Example 103 (unknown):
```unknown
setup_anndata
```

Example 104 (unknown):
```unknown
setup_mudata
```

Example 105 (unknown):
```unknown
transfer_fields
```

Example 106 (unknown):
```unknown
update_setup_method_args
```

Example 107 (unknown):
```unknown
view_anndata_setup
```

Example 108 (unknown):
```unknown
view_registry
```

Example 109 (unknown):
```unknown
view_setup_args
```

Example 110 (unknown):
```unknown
view_setup_method_args
```

Example 111 (unknown):
```unknown
output_dir_path
```

Example 112 (unknown):
```unknown
self.data_registry
```

Example 113 (unknown):
```unknown
AnnDataManager
```

Example 114 (unknown):
```unknown
AnnDataManager
```

Example 115 (unknown):
```unknown
pandas.DataFrame.query()
```

Example 116 (unknown):
```unknown
setup_anndata
```

Example 117 (unknown):
```unknown
scvi.model.base.DifferentialComputation.get_bayes_factors()
```

Example 118 (unknown):
```unknown
AnnDataManager
```

Example 119 (unknown):
```unknown
AnnDataManager
```

Example 120 (unknown):
```unknown
AnnDataManager
```

Example 121 (unknown):
```unknown
scvi.settings.batch_size
```

Example 122 (unknown):
```unknown
self._validate_anndata
```

Example 123 (unknown):
```unknown
Distribution
```

Example 124 (unknown):
```unknown
Distribution
```

Example 125 (unknown):
```unknown
return_dist
```

Example 126 (unknown):
```unknown
scvi.settings.batch_size
```

Example 127 (unknown):
```unknown
(n_obs, n_latent)
```

Example 128 (unknown):
```unknown
return_dist
```

Example 129 (unknown):
```unknown
(n_obs, n_latent)
```

Example 130 (unknown):
```unknown
marginal_ll
```

Example 131 (unknown):
```unknown
scvi.settings.batch_size
```

Example 132 (unknown):
```unknown
marginal_ll
```

Example 133 (unknown):
```unknown
return_mean
```

Example 134 (unknown):
```unknown
(samples, cells, genes)
```

Example 135 (unknown):
```unknown
(cells, genes)
```

Example 136 (python):
```python
pd.DataFrame
```

Example 137 (unknown):
```unknown
return_numpy
```

Example 138 (unknown):
```unknown
scvi.settings.batch_size
```

Example 139 (unknown):
```unknown
LightningDataModule
```

Example 140 (unknown):
```unknown
EXPERIMENTAL
```

Example 141 (unknown):
```unknown
LightningDataModule
```

Example 142 (unknown):
```unknown
DataSplitter
```

Example 143 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 144 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 145 (unknown):
```unknown
BaseModelClass
```

Example 146 (unknown):
```unknown
LightningDataModule
```

Example 147 (unknown):
```unknown
EXPERIMENTAL
```

Example 148 (unknown):
```unknown
LightningDataModule
```

Example 149 (unknown):
```unknown
DataSplitter
```

Example 150 (unknown):
```unknown
minified_data_type
```

Example 151 (unknown):
```unknown
AnnDataManager
```

Example 152 (unknown):
```unknown
minified_data_type
```

Example 153 (unknown):
```unknown
BaseModuleClass
```

Example 154 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 155 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 156 (unknown):
```unknown
"latent_posterior_parameters"
```

Example 157 (unknown):
```unknown
use_latent_qzm_key
```

Example 158 (unknown):
```unknown
use_latent_qzv_key
```

Example 159 (unknown):
```unknown
"latent_posterior_parameters_with_counts"
```

Example 160 (unknown):
```unknown
use_latent_qzm_key
```

Example 161 (unknown):
```unknown
use_latent_qzv_key
```

Example 162 (unknown):
```unknown
'X_latent_qzm'
```

Example 163 (unknown):
```unknown
minified_data_type
```

Example 164 (unknown):
```unknown
"latent_posterior"
```

Example 165 (unknown):
```unknown
'X_latent_qzv'
```

Example 166 (unknown):
```unknown
minified_data_type
```

Example 167 (unknown):
```unknown
"latent_posterior"
```

Example 168 (unknown):
```unknown
minified_data_type
```

Example 169 (unknown):
```unknown
AnnDataManager
```

Example 170 (unknown):
```unknown
minified_data_type
```

Example 171 (unknown):
```unknown
BaseModuleClass
```

Example 172 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 173 (unknown):
```unknown
'latent_posterior_parameters'
```

Example 174 (unknown):
```unknown
"latent_posterior_parameters"
```

Example 175 (unknown):
```unknown
use_latent_qzm_key
```

Example 176 (unknown):
```unknown
use_latent_qzv_key
```

Example 177 (unknown):
```unknown
"latent_posterior_parameters_with_counts"
```

Example 178 (unknown):
```unknown
use_latent_qzm_key
```

Example 179 (unknown):
```unknown
use_latent_qzv_key
```

Example 180 (unknown):
```unknown
'X_latent_qzm'
```

Example 181 (unknown):
```unknown
minified_data_type
```

Example 182 (unknown):
```unknown
"latent_posterior"
```

Example 183 (unknown):
```unknown
'X_latent_qzv'
```

Example 184 (unknown):
```unknown
minified_data_type
```

Example 185 (unknown):
```unknown
"latent_posterior"
```

Example 186 (unknown):
```unknown
BaseModelClass
```

Example 187 (unknown):
```unknown
BaseModelClass
```

Example 188 (unknown):
```unknown
AnnDataManager
```

Example 189 (unknown):
```unknown
AnnDataManager
```

Example 190 (unknown):
```unknown
setup_anndata()
```

Example 191 (unknown):
```unknown
AnnDataManager
```

Example 192 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 193 (unknown):
```unknown
AnnDataManager
```

Example 194 (unknown):
```unknown
AnnDataManager
```

Example 195 (unknown):
```unknown
LightningDataModule
```

Example 196 (unknown):
```unknown
EXPERIMENTAL
```

Example 197 (unknown):
```unknown
LightningDataModule
```

Example 198 (unknown):
```unknown
DataSplitter
```

Example 199 (unknown):
```unknown
>>> mdata = muon.read_10x_h5("pbmc_10k_protein_v3_filtered_feature_bc_matrix.h5")
>>> scvi.model.TOTALVI.setup_mudata(
        mdata, modalities={"rna_layer": "rna", "protein_layer": "prot"}
    )
>>> vae = scvi.model.TOTALVI(mdata)
```

Example 200 (unknown):
```unknown
>>> mdata = muon.read_10x_h5("pbmc_10k_protein_v3_filtered_feature_bc_matrix.h5")
>>> scvi.model.TOTALVI.setup_mudata(
        mdata, modalities={"rna_layer": "rna", "protein_layer": "prot"}
    )
>>> vae = scvi.model.TOTALVI(mdata)
```

Example 201 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 202 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 203 (unknown):
```unknown
DataSplitter
```

Example 204 (unknown):
```unknown
AdversarialTrainingPlan
```

Example 205 (unknown):
```unknown
setup_anndata
```

Example 206 (unknown):
```unknown
transfer_fields()
```

Example 207 (python):
```python
TOTALVI.adata
```

Example 208 (python):
```python
TOTALVI.adata_manager
```

Example 209 (unknown):
```unknown
TOTALVI.device
```

Example 210 (unknown):
```unknown
TOTALVI.get_normalized_function_name
```

Example 211 (unknown):
```unknown
TOTALVI.history
```

Example 212 (unknown):
```unknown
TOTALVI.is_trained
```

Example 213 (unknown):
```unknown
TOTALVI.minified_data_type
```

Example 214 (unknown):
```unknown
TOTALVI.registry
```

Example 215 (unknown):
```unknown
TOTALVI.summary_string
```

Example 216 (unknown):
```unknown
TOTALVI.test_indices
```

Example 217 (unknown):
```unknown
TOTALVI.train_indices
```

Example 218 (unknown):
```unknown
TOTALVI.validation_indices
```

Example 219 (unknown):
```unknown
TOTALVI.convert_legacy_save()
```

Example 220 (unknown):
```unknown
TOTALVI.data_registry()
```

Example 221 (unknown):
```unknown
TOTALVI.deregister_manager()
```

Example 222 (unknown):
```unknown
TOTALVI.differential_expression()
```

Example 223 (unknown):
```unknown
TOTALVI.get_anndata_manager()
```

Example 224 (unknown):
```unknown
TOTALVI.get_elbo()
```

Example 225 (unknown):
```unknown
TOTALVI.get_feature_correlation_matrix()
```

Example 226 (unknown):
```unknown
TOTALVI.get_from_registry()
```

Example 227 (unknown):
```unknown
TOTALVI.get_importance_weights()
```

Example 228 (unknown):
```unknown
TOTALVI.get_latent_library_size()
```

Example 229 (unknown):
```unknown
TOTALVI.get_latent_representation()
```

Example 230 (unknown):
```unknown
TOTALVI.get_likelihood_parameters()
```

Example 231 (unknown):
```unknown
TOTALVI.get_marginal_ll()
```

Example 232 (unknown):
```unknown
TOTALVI.get_normalized_expression()
```

Example 233 (unknown):
```unknown
TOTALVI.get_protein_background_mean()
```

Example 234 (unknown):
```unknown
TOTALVI.get_protein_foreground_probability()
```

Example 235 (unknown):
```unknown
TOTALVI.get_reconstruction_error()
```

Example 236 (unknown):
```unknown
TOTALVI.get_setup_arg()
```

Example 237 (unknown):
```unknown
TOTALVI.get_state_registry()
```

Example 238 (unknown):
```unknown
TOTALVI.get_var_names()
```

Example 239 (unknown):
```unknown
TOTALVI.load()
```

Example 240 (unknown):
```unknown
TOTALVI.load_query_data()
```

Example 241 (unknown):
```unknown
TOTALVI.load_registry()
```

Example 242 (python):
```python
TOTALVI.minify_adata()
```

Example 243 (unknown):
```unknown
TOTALVI.minify_mudata()
```

Example 244 (unknown):
```unknown
TOTALVI.posterior_predictive_sample()
```

Example 245 (unknown):
```unknown
TOTALVI.prepare_query_anndata()
```

Example 246 (unknown):
```unknown
TOTALVI.prepare_query_mudata()
```

Example 247 (unknown):
```unknown
TOTALVI.register_manager()
```

Example 248 (unknown):
```unknown
TOTALVI.save()
```

Example 249 (unknown):
```unknown
TOTALVI.setup_anndata()
```

Example 250 (unknown):
```unknown
TOTALVI.setup_mudata()
```

Example 251 (unknown):
```unknown
TOTALVI.to_device()
```

Example 252 (unknown):
```unknown
TOTALVI.train()
```

Example 253 (unknown):
```unknown
TOTALVI.transfer_fields()
```

Example 254 (unknown):
```unknown
TOTALVI.update_setup_method_args()
```

Example 255 (unknown):
```unknown
TOTALVI.view_anndata_setup()
```

Example 256 (unknown):
```unknown
TOTALVI.view_registry()
```

Example 257 (unknown):
```unknown
TOTALVI.view_setup_args()
```

Example 258 (unknown):
```unknown
TOTALVI.view_setup_method_args()
```

---

## scvi.model.AmortizedLDA — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.AmortizedLDA.html

**Contents:**
- scvi.model.AmortizedLDA
- Contents
- scvi.model.AmortizedLDA#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Amortized Latent Dirichlet Allocation [Blei et al., 2003].

adata (AnnData) – AnnData object that has been registered via setup_anndata().

n_topics (int (default: 20)) – Number of topics to model.

n_hidden (int (default: 128)) – Number of nodes in the hidden layer of the encoder.

cell_topic_prior (float | Sequence[float] | None (default: None)) – Prior of cell topic distribution. If None, defaults to 1 / n_topics.

topic_feature_prior (float | Sequence[float] | None (default: None)) – Prior of topic feature distribution. If None, defaults to 1 / n_topics.

See further usage examples in the following tutorial:

Topic Modeling with Amortized LDA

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

get_elbo([adata, indices, batch_size])

Return the ELBO for the data.

get_feature_by_topic([n_samples])

Gets a Monte-Carlo estimate of the expectation of the feature by topic matrix.

get_from_registry(adata, registry_key)

Returns the object in AnnData associated with the key in the data registry.

get_latent_representation([adata, indices, ...])

Converts a count matrix to an inferred topic distribution.

get_normalized_expression(*args, **kwargs)

get_perplexity([adata, indices, batch_size])

Computes approximate perplexity for adata.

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

setup_anndata(adata[, layer])

Sets up the AnnData object for this model.

Move model to device.

train([max_epochs, accelerator, device, ...])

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

Return the ELBO for the data.

The ELBO is a lower bound on the log likelihood of the data used for optimization of VAEs. Note, this is not the negative ELBO, higher is better.

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

Gets a Monte-Carlo estimate of the expectation of the feature by topic matrix.

adata – AnnData to transform. If None, returns the feature by topic matrix for the source AnnData.

n_samples (default: 5000) – Number of samples to take for the Monte-Carlo estimate of the mean.

A n_var x n_topics Pandas DataFrame containing the feature by topic matrix.

Returns the object in AnnData associated with the key in the data registry.

AnnData object should be registered with the model prior to calling this function via the self._validate_anndata method.

registry_key (str) – key of object to get from data registry.

adata (AnnData | MuData) – AnnData to pull data from.

The requested data as a NumPy array.

Converts a count matrix to an inferred topic distribution.

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

n_samples (int (default: 5000)) – Number of samples to take for the Monte-Carlo estimate of the mean.

A n_obs x n_topics Pandas DataFrame containing the normalized estimate of the topic distribution for each observation.

Computes approximate perplexity for adata.

Perplexity is defined as exp(-1 * log-likelihood per count).

adata (AnnData | None (default: None)) – AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

indices (Sequence[int] | None (default: None)) – Indices of cells in adata to use. If None, all cells are used.

batch_size (int | None (default: None)) – Minibatch size for data loading into model. Defaults to scvi.settings.batch_size.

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

adata (AnnData) – AnnData object. Rows represent cells, columns represent features.

layer (str | None (default: None)) – if not None, uses this as the key in adata.layers for raw count data.

Move model to device.

device (str | int) – Device to move model to. Options: ‘cpu’ for CPU, integer GPU index (eg. 0), or ‘cuda:X’ where X is the GPU index (eg. ‘cuda:0’). See torch.device for more info.

max_epochs (int | None (default: None)) – Number of passes through the dataset. If None, defaults to np.min([round((20000 / n_cells) * 400), 400])

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

device (int | str (default: 'auto')) – The device to use. Can be set to a non-negative index (int or str) or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then device will be set to the first available device.

train_size (float | None (default: None)) – Size of training set in the range [0.0, 1.0].

validation_size (float | None (default: None)) – Size of the test set. If None, defaults to 1 - train_size. If train_size + validation_size < 1, the remaining cells belong to a test set.

shuffle_set_split (bool (default: True)) – Whether to shuffle indices before splitting. If False, the val, train, and test set are split in the sequential order of the data according to validation_size and train_size percentages.

batch_size (int (default: 128)) – Minibatch size to use during training. If None, no minibatching occurs and all data is copied to device (e.g., GPU).

early_stopping (bool (default: False)) – Perform early stopping. Additional arguments can be passed in **kwargs. See Trainer for further options.

lr (float | None (default: None)) – Optimiser learning rate (default optimiser is ClippedAdam). Specifying optimiser via plan_kwargs overrides this choice of lr.

training_plan (PyroTrainingPlan | None (default: None)) – Training plan PyroTrainingPlan.

datasplitter_kwargs (dict | None (default: None)) – Additional keyword arguments passed into DataSplitter.

plan_kwargs (dict | None (default: None)) – Keyword args for PyroTrainingPlan. Keyword arguments passed to train() will overwrite values present in plan_kwargs, when appropriate.

**trainer_kwargs – Other keyword args for Trainer.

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
AmortizedLDA
```

Example 2 (python):
```python
AmortizedLDA.adata
```

Example 3 (python):
```python
AmortizedLDA.adata_manager
```

Example 4 (unknown):
```unknown
AmortizedLDA.device
```

Example 5 (unknown):
```unknown
AmortizedLDA.get_normalized_function_name
```

Example 6 (unknown):
```unknown
AmortizedLDA.history
```

Example 7 (unknown):
```unknown
AmortizedLDA.is_trained
```

Example 8 (unknown):
```unknown
AmortizedLDA.registry
```

Example 9 (unknown):
```unknown
AmortizedLDA.summary_string
```

Example 10 (unknown):
```unknown
AmortizedLDA.test_indices
```

Example 11 (unknown):
```unknown
AmortizedLDA.train_indices
```

Example 12 (unknown):
```unknown
AmortizedLDA.validation_indices
```

Example 13 (unknown):
```unknown
AmortizedLDA.convert_legacy_save()
```

Example 14 (unknown):
```unknown
AmortizedLDA.data_registry()
```

Example 15 (unknown):
```unknown
AmortizedLDA.deregister_manager()
```

Example 16 (unknown):
```unknown
AmortizedLDA.get_anndata_manager()
```

Example 17 (unknown):
```unknown
AmortizedLDA.get_elbo()
```

Example 18 (unknown):
```unknown
AmortizedLDA.get_feature_by_topic()
```

Example 19 (unknown):
```unknown
AmortizedLDA.get_from_registry()
```

Example 20 (unknown):
```unknown
AmortizedLDA.get_latent_representation()
```

Example 21 (unknown):
```unknown
AmortizedLDA.get_normalized_expression()
```

Example 22 (unknown):
```unknown
AmortizedLDA.get_perplexity()
```

Example 23 (unknown):
```unknown
AmortizedLDA.get_setup_arg()
```

Example 24 (unknown):
```unknown
AmortizedLDA.get_state_registry()
```

Example 25 (unknown):
```unknown
AmortizedLDA.get_var_names()
```

Example 26 (unknown):
```unknown
AmortizedLDA.load()
```

Example 27 (unknown):
```unknown
AmortizedLDA.load_registry()
```

Example 28 (unknown):
```unknown
AmortizedLDA.register_manager()
```

Example 29 (unknown):
```unknown
AmortizedLDA.save()
```

Example 30 (unknown):
```unknown
AmortizedLDA.setup_anndata()
```

Example 31 (unknown):
```unknown
AmortizedLDA.to_device()
```

Example 32 (unknown):
```unknown
AmortizedLDA.train()
```

Example 33 (unknown):
```unknown
AmortizedLDA.transfer_fields()
```

Example 34 (unknown):
```unknown
AmortizedLDA.update_setup_method_args()
```

Example 35 (unknown):
```unknown
AmortizedLDA.view_anndata_setup()
```

Example 36 (unknown):
```unknown
AmortizedLDA.view_registry()
```

Example 37 (unknown):
```unknown
AmortizedLDA.view_setup_args()
```

Example 38 (unknown):
```unknown
AmortizedLDA.view_setup_method_args()
```

Example 39 (unknown):
```unknown
setup_anndata()
```

Example 40 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.AmortizedLDA.setup_anndata(adata)
>>> model = scvi.model.AmortizedLDA(adata)
>>> model.train()
>>> feature_by_topic = model.get_feature_by_topic()
>>> adata.obsm["X_LDA"] = model.get_latent_representation()
```

Example 41 (python):
```python
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> scvi.model.AmortizedLDA.setup_anndata(adata)
>>> model = scvi.model.AmortizedLDA(adata)
>>> model.train()
>>> feature_by_topic = model.get_feature_by_topic()
>>> adata.obsm["X_LDA"] = model.get_latent_representation()
```

Example 42 (python):
```python
adata_manager
```

Example 43 (unknown):
```unknown
get_normalized_function_name
```

Example 44 (unknown):
```unknown
summary_string
```

Example 45 (unknown):
```unknown
test_indices
```

Example 46 (unknown):
```unknown
train_indices
```

Example 47 (unknown):
```unknown
validation_indices
```

Example 48 (unknown):
```unknown
convert_legacy_save
```

Example 49 (unknown):
```unknown
data_registry
```

Example 50 (unknown):
```unknown
deregister_manager
```

Example 51 (unknown):
```unknown
AnnDataManager
```

Example 52 (unknown):
```unknown
get_anndata_manager
```

Example 53 (unknown):
```unknown
AnnDataManager
```

Example 54 (unknown):
```unknown
get_feature_by_topic
```

Example 55 (unknown):
```unknown
get_from_registry
```

Example 56 (unknown):
```unknown
get_latent_representation
```

Example 57 (unknown):
```unknown
get_normalized_expression
```

Example 58 (unknown):
```unknown
get_perplexity
```

Example 59 (unknown):
```unknown
get_setup_arg
```

Example 60 (unknown):
```unknown
get_state_registry
```

Example 61 (unknown):
```unknown
get_var_names
```

Example 62 (unknown):
```unknown
load_registry
```

Example 63 (unknown):
```unknown
register_manager
```

Example 64 (unknown):
```unknown
AnnDataManager
```

Example 65 (unknown):
```unknown
setup_anndata
```

Example 66 (unknown):
```unknown
transfer_fields
```

Example 67 (unknown):
```unknown
update_setup_method_args
```

Example 68 (unknown):
```unknown
view_anndata_setup
```

Example 69 (unknown):
```unknown
view_registry
```

Example 70 (unknown):
```unknown
view_setup_args
```

Example 71 (unknown):
```unknown
view_setup_method_args
```

Example 72 (unknown):
```unknown
output_dir_path
```

Example 73 (unknown):
```unknown
self.data_registry
```

Example 74 (unknown):
```unknown
AnnDataManager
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
AnnDataManager
```

Example 78 (unknown):
```unknown
AnnDataManager
```

Example 79 (unknown):
```unknown
self._validate_anndata
```

Example 80 (unknown):
```unknown
LightningDataModule
```

Example 81 (unknown):
```unknown
EXPERIMENTAL
```

Example 82 (unknown):
```unknown
LightningDataModule
```

Example 83 (unknown):
```unknown
DataSplitter
```

Example 84 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 85 (python):
```python
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

Example 86 (unknown):
```unknown
AnnDataManager
```

Example 87 (unknown):
```unknown
AnnDataManager
```

Example 88 (unknown):
```unknown
setup_anndata()
```

Example 89 (unknown):
```unknown
AnnDataManager
```

Example 90 (unknown):
```unknown
_get_most_recent_anndata_manager()
```

Example 91 (unknown):
```unknown
AnnDataManager
```

Example 92 (unknown):
```unknown
AnnDataManager
```

Example 93 (unknown):
```unknown
LightningDataModule
```

Example 94 (unknown):
```unknown
EXPERIMENTAL
```

Example 95 (unknown):
```unknown
LightningDataModule
```

Example 96 (unknown):
```unknown
DataSplitter
```

Example 97 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 98 (python):
```python
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

Example 99 (unknown):
```unknown
ClippedAdam
```

Example 100 (unknown):
```unknown
PyroTrainingPlan
```

Example 101 (unknown):
```unknown
PyroTrainingPlan
```

Example 102 (unknown):
```unknown
DataSplitter
```

Example 103 (unknown):
```unknown
PyroTrainingPlan
```

Example 104 (unknown):
```unknown
setup_anndata
```

Example 105 (unknown):
```unknown
transfer_fields()
```

Example 106 (unknown):
```unknown
AmortizedLDA
```

Example 107 (python):
```python
AmortizedLDA.adata
```

Example 108 (python):
```python
AmortizedLDA.adata_manager
```

Example 109 (unknown):
```unknown
AmortizedLDA.device
```

Example 110 (unknown):
```unknown
AmortizedLDA.get_normalized_function_name
```

Example 111 (unknown):
```unknown
AmortizedLDA.history
```

Example 112 (unknown):
```unknown
AmortizedLDA.is_trained
```

Example 113 (unknown):
```unknown
AmortizedLDA.registry
```

Example 114 (unknown):
```unknown
AmortizedLDA.summary_string
```

Example 115 (unknown):
```unknown
AmortizedLDA.test_indices
```

Example 116 (unknown):
```unknown
AmortizedLDA.train_indices
```

Example 117 (unknown):
```unknown
AmortizedLDA.validation_indices
```

Example 118 (unknown):
```unknown
AmortizedLDA.convert_legacy_save()
```

Example 119 (unknown):
```unknown
AmortizedLDA.data_registry()
```

Example 120 (unknown):
```unknown
AmortizedLDA.deregister_manager()
```

Example 121 (unknown):
```unknown
AmortizedLDA.get_anndata_manager()
```

Example 122 (unknown):
```unknown
AmortizedLDA.get_elbo()
```

Example 123 (unknown):
```unknown
AmortizedLDA.get_feature_by_topic()
```

Example 124 (unknown):
```unknown
AmortizedLDA.get_from_registry()
```

Example 125 (unknown):
```unknown
AmortizedLDA.get_latent_representation()
```

Example 126 (unknown):
```unknown
AmortizedLDA.get_normalized_expression()
```

Example 127 (unknown):
```unknown
AmortizedLDA.get_perplexity()
```

Example 128 (unknown):
```unknown
AmortizedLDA.get_setup_arg()
```

Example 129 (unknown):
```unknown
AmortizedLDA.get_state_registry()
```

Example 130 (unknown):
```unknown
AmortizedLDA.get_var_names()
```

Example 131 (unknown):
```unknown
AmortizedLDA.load()
```

Example 132 (unknown):
```unknown
AmortizedLDA.load_registry()
```

Example 133 (unknown):
```unknown
AmortizedLDA.register_manager()
```

Example 134 (unknown):
```unknown
AmortizedLDA.save()
```

Example 135 (unknown):
```unknown
AmortizedLDA.setup_anndata()
```

Example 136 (unknown):
```unknown
AmortizedLDA.to_device()
```

Example 137 (unknown):
```unknown
AmortizedLDA.train()
```

Example 138 (unknown):
```unknown
AmortizedLDA.transfer_fields()
```

Example 139 (unknown):
```unknown
AmortizedLDA.update_setup_method_args()
```

Example 140 (unknown):
```unknown
AmortizedLDA.view_anndata_setup()
```

Example 141 (unknown):
```unknown
AmortizedLDA.view_registry()
```

Example 142 (unknown):
```unknown
AmortizedLDA.view_setup_args()
```

Example 143 (unknown):
```unknown
AmortizedLDA.view_setup_method_args()
```

---

## scvi.model.base.ArchesMixin — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.model.base.ArchesMixin.html

**Contents:**
- scvi.model.base.ArchesMixin
- Contents
- scvi.model.base.ArchesMixin#
- Methods table#
- Methods#

Universal scArches implementation.

load_query_data([adata, reference_model, ...])

Online update of a reference model with scArches algorithm [Lotfollahi et al., 2021].

prepare_query_anndata(adata, reference_model)

Prepare data for query integration.

prepare_query_mudata(mdata, reference_model)

Prepare multimodal dataset for query integration.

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

scvi.model.base.RNASeqMixin

scvi.model.base.UnsupervisedTrainingMixin

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
ArchesMixin
```

Example 2 (unknown):
```unknown
ArchesMixin.load_query_data()
```

Example 3 (unknown):
```unknown
ArchesMixin.prepare_query_anndata()
```

Example 4 (unknown):
```unknown
ArchesMixin.prepare_query_mudata()
```

Example 5 (unknown):
```unknown
load_query_data
```

Example 6 (unknown):
```unknown
prepare_query_anndata
```

Example 7 (unknown):
```unknown
prepare_query_mudata
```

Example 8 (unknown):
```unknown
BaseModelClass
```

Example 9 (unknown):
```unknown
LightningDataModule
```

Example 10 (unknown):
```unknown
EXPERIMENTAL
```

Example 11 (unknown):
```unknown
LightningDataModule
```

Example 12 (unknown):
```unknown
DataSplitter
```

Example 13 (unknown):
```unknown
BaseModelClass
```

Example 14 (unknown):
```unknown
BaseModelClass
```

Example 15 (unknown):
```unknown
ArchesMixin
```

Example 16 (unknown):
```unknown
ArchesMixin.load_query_data()
```

Example 17 (unknown):
```unknown
ArchesMixin.prepare_query_anndata()
```

Example 18 (unknown):
```unknown
ArchesMixin.prepare_query_mudata()
```

---
