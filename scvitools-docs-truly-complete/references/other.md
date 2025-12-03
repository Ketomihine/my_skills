# Scvitools-Docs-Truly-Complete - Other

**Pages:** 4

---

## scvi.autotune.AutotuneExperiment — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.autotune.AutotuneExperiment.html

**Contents:**
- scvi.autotune.AutotuneExperiment
- Contents
- scvi.autotune.AutotuneExperiment#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Track hyperparameter tuning experiments.

model_cls (BaseModelClass) – Model class on which to tune hyperparameters. Must implement a constructor and a train method.

data (AnnData | MuData | LightningDataModule) – AnnData or MuData that has been set up with model_cls or a LightningDataModule.

metrics (str | list[str]) – Either a single metric or a list of metrics to track during the experiment. If a list is provided, the primary metric will be the first element in the list.

mode (Literal['min', 'max']) – Optimization mode for the primary metric. One of "min" or "max".

search_space (dict[str, dict[Literal['model_params', 'train_params'], dict[str, Any]]]) – Dictionary of hyperparameter names and their respective search spaces. See the API for available search specifications. Must only contain the following top-level keys: "model_params": parameters to pass to the model constructor. "train_params": parameters to pass to the model’s train method. Passed into Tuner as param_space.

Dictionary of hyperparameter names and their respective search spaces. See the API for available search specifications. Must only contain the following top-level keys:

"model_params": parameters to pass to the model constructor.

"train_params": parameters to pass to the model’s train method.

Passed into Tuner as param_space.

num_samples (int) – Total number of hyperparameter configurations to sample from the search space. Passed into TuneConfig.

scheduler (Literal['asha', 'hyperband', 'median', 'fifo'] (default: 'asha')) – Ray Tune scheduler to use. One of the following: "asha": AsyncHyperBandScheduler "hyperband": HyperBandScheduler "median": MedianStoppingRule "fifo": FIFOScheduler Configured with reasonable defaults, which can be overridden with scheduler_kwargs.

Ray Tune scheduler to use. One of the following:

"asha": AsyncHyperBandScheduler

"hyperband": HyperBandScheduler

"median": MedianStoppingRule

"fifo": FIFOScheduler

Configured with reasonable defaults, which can be overridden with scheduler_kwargs.

searcher (Literal['hyperopt', 'random'] (default: 'hyperopt')) – Ray Tune search algorithm to use. One of the following: "hyperopt": HyperOptSearch "random": BasicVariantGenerator Configured with reasonable defaults, which can be overridden with searcher_kwargs.

Ray Tune search algorithm to use. One of the following:

"hyperopt": HyperOptSearch

"random": BasicVariantGenerator

Configured with reasonable defaults, which can be overridden with searcher_kwargs.

seed (int | None (default: None)) – Random seed to use for the experiment. Propagated to scvi.settings.seed and search algorithms. If not provided, defaults to scvi.settings.seed.

resources (dict[Literal['cpu', 'gpu', 'memory'], float] | None (default: None)) – Dictionary of resources to allocate per trial in the experiment. Available keys include: "cpu": number of CPU cores "gpu": number of GPUs "memory": amount of memory Passed into with_resources().

Dictionary of resources to allocate per trial in the experiment. Available keys include:

"cpu": number of CPU cores

"gpu": number of GPUs

"memory": amount of memory

Passed into with_resources().

name (str | None (default: None)) – Name of the experiment, used for logging purposes. Defaults to a unique ID.

logging_dir (str | None (default: None)) – Base directory to store experiment logs. Defaults to logging_dir.

save_checkpoints (bool (default: False)) – If True, checkpoints will be saved and reported to Ray. Default False.

scheduler_kwargs (dict | None (default: None)) – Additional keyword arguments to pass to the scheduler.

searcher_kwargs (dict | None (default: None)) – Additional keyword arguments to pass to the search algorithm.

scib_stage (str | None (default: 'train_end')) – Used when performing scib-metrics tune, select whether to perform on validation (default) or training end.

scib_subsample_rows (int | None (default: 5000)) – Used when performing scib-metrics tune, select number of rows to subsample (100 default). This is important to save computation time

scib_indices_list (list | None (default: None)) – If not empty will be used to select the indices to calc the scib metric on, otherwise will use the random indices selection in size of scib_subsample_rows

n_jobs (int (default: 1)) – Number of jobs to use for parallelization of neighbor search.

solver (str (default: 'arpack')) – SVD solver to use during PCA. can help stability issues. Choose from: “arpack”, “randomized” or “auto”

Data on which to tune hyperparameters.

Unique identifier for the experiment.

Base directory to store experiment logs.

Metrics to track during the experiment.

Optimization mode for the primary metric.

Model class on which to tune hyperparameters.

Name of the experiment.

Total number of hyperparameter configurations to sample.

Resources to allocate per trial in the experiment.

Result grid for the experiment.

Ray Tune scheduler to use.

Additional keyword arguments to pass to the scheduler.

scib_metrics_callback

Search space for hyperparameters.

Ray Tune search algorithm to use.

Additional keyword arguments to pass to the search algorithm.

Random seed to use for the experiment.

Keyword arguments for the setup method.

Either "setup_anndata" or "setup_mudata".

get_logger(trial_name)

Configure TensorBoard logger for a trial in this experiment.

Configure a Tuner from this experiment.

Data on which to tune hyperparameters.

Unique identifier for the experiment.

Base directory to store experiment logs.

Metrics to track during the experiment.

Optimization mode for the primary metric.

Model class on which to tune hyperparameters.

Name of the experiment.

Total number of hyperparameter configurations to sample.

Resources to allocate per trial in the experiment.

Result grid for the experiment.

Ray Tune scheduler to use.

Additional keyword arguments to pass to the scheduler.

Search space for hyperparameters.

Ray Tune search algorithm to use.

Additional keyword arguments to pass to the search algorithm.

Random seed to use for the experiment.

Keyword arguments for the setup method.

Either "setup_anndata" or "setup_mudata".

Configure TensorBoard logger for a trial in this experiment.

Configure a Tuner from this experiment.

scvi.autotune.run_autotune

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
AutotuneExperiment
```

Example 2 (unknown):
```unknown
AutotuneExperiment.data
```

Example 3 (unknown):
```unknown
AutotuneExperiment.id
```

Example 4 (unknown):
```unknown
AutotuneExperiment.logging_dir
```

Example 5 (unknown):
```unknown
AutotuneExperiment.metrics
```

Example 6 (unknown):
```unknown
AutotuneExperiment.metrics_callback
```

Example 7 (unknown):
```unknown
AutotuneExperiment.mode
```

Example 8 (unknown):
```unknown
AutotuneExperiment.model_cls
```

Example 9 (unknown):
```unknown
AutotuneExperiment.name
```

Example 10 (unknown):
```unknown
AutotuneExperiment.num_samples
```

Example 11 (unknown):
```unknown
AutotuneExperiment.resources
```

Example 12 (unknown):
```unknown
AutotuneExperiment.result_grid
```

Example 13 (unknown):
```unknown
AutotuneExperiment.scheduler
```

Example 14 (unknown):
```unknown
AutotuneExperiment.scheduler_kwargs
```

Example 15 (unknown):
```unknown
AutotuneExperiment.scib_metrics_callback
```

Example 16 (unknown):
```unknown
AutotuneExperiment.search_space
```

Example 17 (unknown):
```unknown
AutotuneExperiment.searcher
```

Example 18 (unknown):
```unknown
AutotuneExperiment.searcher_kwargs
```

Example 19 (unknown):
```unknown
AutotuneExperiment.seed
```

Example 20 (unknown):
```unknown
AutotuneExperiment.setup_method_args
```

Example 21 (unknown):
```unknown
AutotuneExperiment.setup_method_name
```

Example 22 (unknown):
```unknown
AutotuneExperiment.get_logger()
```

Example 23 (unknown):
```unknown
AutotuneExperiment.get_tuner()
```

Example 24 (unknown):
```unknown
BaseModelClass
```

Example 25 (unknown):
```unknown
LightningDataModule
```

Example 26 (unknown):
```unknown
LightningDataModule
```

Example 27 (unknown):
```unknown
'model_params'
```

Example 28 (unknown):
```unknown
'train_params'
```

Example 29 (unknown):
```unknown
"model_params"
```

Example 30 (unknown):
```unknown
"train_params"
```

Example 31 (unknown):
```unknown
param_space
```

Example 32 (unknown):
```unknown
'hyperband'
```

Example 33 (unknown):
```unknown
AsyncHyperBandScheduler
```

Example 34 (unknown):
```unknown
"hyperband"
```

Example 35 (unknown):
```unknown
HyperBandScheduler
```

Example 36 (unknown):
```unknown
MedianStoppingRule
```

Example 37 (unknown):
```unknown
FIFOScheduler
```

Example 38 (unknown):
```unknown
scheduler_kwargs
```

Example 39 (unknown):
```unknown
HyperOptSearch
```

Example 40 (unknown):
```unknown
BasicVariantGenerator
```

Example 41 (unknown):
```unknown
searcher_kwargs
```

Example 42 (unknown):
```unknown
with_resources()
```

Example 43 (unknown):
```unknown
logging_dir
```

Example 44 (unknown):
```unknown
'train_end'
```

Example 45 (unknown):
```unknown
run_autotune()
```

Example 46 (unknown):
```unknown
logging_dir
```

Example 47 (unknown):
```unknown
metrics_callback
```

Example 48 (unknown):
```unknown
num_samples
```

Example 49 (unknown):
```unknown
result_grid
```

Example 50 (unknown):
```unknown
scheduler_kwargs
```

Example 51 (unknown):
```unknown
scib_metrics_callback
```

Example 52 (unknown):
```unknown
search_space
```

Example 53 (unknown):
```unknown
searcher_kwargs
```

Example 54 (unknown):
```unknown
setup_method_args
```

Example 55 (unknown):
```unknown
setup_method_name
```

Example 56 (unknown):
```unknown
"setup_anndata"
```

Example 57 (unknown):
```unknown
"setup_mudata"
```

Example 58 (unknown):
```unknown
"setup_anndata"
```

Example 59 (unknown):
```unknown
"setup_mudata"
```

Example 60 (unknown):
```unknown
TensorBoardLogger
```

Example 61 (unknown):
```unknown
AutotuneExperiment
```

Example 62 (unknown):
```unknown
AutotuneExperiment.data
```

Example 63 (unknown):
```unknown
AutotuneExperiment.id
```

Example 64 (unknown):
```unknown
AutotuneExperiment.logging_dir
```

Example 65 (unknown):
```unknown
AutotuneExperiment.metrics
```

Example 66 (unknown):
```unknown
AutotuneExperiment.metrics_callback
```

Example 67 (unknown):
```unknown
AutotuneExperiment.mode
```

Example 68 (unknown):
```unknown
AutotuneExperiment.model_cls
```

Example 69 (unknown):
```unknown
AutotuneExperiment.name
```

Example 70 (unknown):
```unknown
AutotuneExperiment.num_samples
```

Example 71 (unknown):
```unknown
AutotuneExperiment.resources
```

Example 72 (unknown):
```unknown
AutotuneExperiment.result_grid
```

Example 73 (unknown):
```unknown
AutotuneExperiment.scheduler
```

Example 74 (unknown):
```unknown
AutotuneExperiment.scheduler_kwargs
```

Example 75 (unknown):
```unknown
AutotuneExperiment.scib_metrics_callback
```

Example 76 (unknown):
```unknown
AutotuneExperiment.search_space
```

Example 77 (unknown):
```unknown
AutotuneExperiment.searcher
```

Example 78 (unknown):
```unknown
AutotuneExperiment.searcher_kwargs
```

Example 79 (unknown):
```unknown
AutotuneExperiment.seed
```

Example 80 (unknown):
```unknown
AutotuneExperiment.setup_method_args
```

Example 81 (unknown):
```unknown
AutotuneExperiment.setup_method_name
```

Example 82 (unknown):
```unknown
AutotuneExperiment.get_logger()
```

Example 83 (unknown):
```unknown
AutotuneExperiment.get_tuner()
```

---

## scvi._settings.ScviConfig — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi._settings.ScviConfig.html

**Contents:**
- scvi._settings.ScviConfig
- Contents
- scvi._settings.ScviConfig#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Config manager for scvi-tools.

To set the batch size for functions like SCVI.get_latent_representation

To set the progress bar style, choose one of “rich”, “tqdm”

To set the number of threads PyTorch will use

To prevent Jax from preallocating GPU memory on start (default)

Minibatch size for loading data into the model.

Number of workers for PyTorch data loaders (Default is 0).

dl_persistent_workers

Whether to use persistent_workers in PyTorch data loaders (Default is False).

jax_preallocate_gpu_memory

Jax GPU memory allocation settings.

Directory for training logs (default './scvi_log/').

Number of threads PyTorch will use.

Library to use for progress bar.

Random seed for torch and numpy.

Verbosity level (default logging.INFO).

Stacklevel for warnings.

reset_logging_handler()

Resets "scvi" log handler to a basic RichHandler().

Minibatch size for loading data into the model.

This is only used after a model is trained. Trainers have specific batch_size parameters.

Number of workers for PyTorch data loaders (Default is 0).

Whether to use persistent_workers in PyTorch data loaders (Default is False).

Jax GPU memory allocation settings.

If False, Jax will ony preallocate GPU memory it needs. If float in (0, 1), Jax will preallocate GPU memory to that fraction of the GPU memory.

Directory for training logs (default ‘./scvi_log/’).

Number of threads PyTorch will use.

Library to use for progress bar.

Random seed for torch and numpy.

Verbosity level (default logging.INFO).

Stacklevel for warnings.

Resets “scvi” log handler to a basic RichHandler().

This is useful if piping outputs to a file.

scvi.model.utils.get_minified_adata_scrna

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
ScviConfig.batch_size
```

Example 2 (unknown):
```unknown
ScviConfig.dl_num_workers
```

Example 3 (unknown):
```unknown
ScviConfig.dl_persistent_workers
```

Example 4 (unknown):
```unknown
ScviConfig.jax_preallocate_gpu_memory
```

Example 5 (unknown):
```unknown
ScviConfig.logging_dir
```

Example 6 (unknown):
```unknown
ScviConfig.num_threads
```

Example 7 (unknown):
```unknown
ScviConfig.progress_bar_style
```

Example 8 (unknown):
```unknown
ScviConfig.seed
```

Example 9 (unknown):
```unknown
ScviConfig.verbosity
```

Example 10 (unknown):
```unknown
ScviConfig.warnings_stacklevel
```

Example 11 (unknown):
```unknown
ScviConfig.reset_logging_handler()
```

Example 12 (unknown):
```unknown
>>> scvi.settings.seed = 1
```

Example 13 (unknown):
```unknown
>>> scvi.settings.seed = 1
```

Example 14 (unknown):
```unknown
>>> scvi.settings.batch_size = 1024
```

Example 15 (unknown):
```unknown
>>> scvi.settings.batch_size = 1024
```

Example 16 (unknown):
```unknown
>>> scvi.settings.progress_bar_style = "rich"
```

Example 17 (unknown):
```unknown
>>> scvi.settings.progress_bar_style = "rich"
```

Example 18 (python):
```python
>>> import logging
>>> scvi.settings.verbosity = logging.INFO
```

Example 19 (python):
```python
>>> import logging
>>> scvi.settings.verbosity = logging.INFO
```

Example 20 (unknown):
```unknown
>>> scvi.settings.num_threads = 2
```

Example 21 (unknown):
```unknown
>>> scvi.settings.num_threads = 2
```

Example 22 (unknown):
```unknown
>>> scvi.settings.jax_preallocate_gpu_memory = False
```

Example 23 (unknown):
```unknown
>>> scvi.settings.jax_preallocate_gpu_memory = False
```

Example 24 (unknown):
```unknown
dl_num_workers
```

Example 25 (unknown):
```unknown
dl_persistent_workers
```

Example 26 (unknown):
```unknown
jax_preallocate_gpu_memory
```

Example 27 (unknown):
```unknown
logging_dir
```

Example 28 (unknown):
```unknown
num_threads
```

Example 29 (unknown):
```unknown
progress_bar_style
```

Example 30 (unknown):
```unknown
warnings_stacklevel
```

Example 31 (unknown):
```unknown
reset_logging_handler
```

Example 32 (unknown):
```unknown
ScviConfig.batch_size
```

Example 33 (unknown):
```unknown
ScviConfig.dl_num_workers
```

Example 34 (unknown):
```unknown
ScviConfig.dl_persistent_workers
```

Example 35 (unknown):
```unknown
ScviConfig.jax_preallocate_gpu_memory
```

Example 36 (unknown):
```unknown
ScviConfig.logging_dir
```

Example 37 (unknown):
```unknown
ScviConfig.num_threads
```

Example 38 (unknown):
```unknown
ScviConfig.progress_bar_style
```

Example 39 (unknown):
```unknown
ScviConfig.seed
```

Example 40 (unknown):
```unknown
ScviConfig.verbosity
```

Example 41 (unknown):
```unknown
ScviConfig.warnings_stacklevel
```

Example 42 (unknown):
```unknown
ScviConfig.reset_logging_handler()
```

---

## scvi.autotune.run_autotune — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.autotune.run_autotune.html

**Contents:**
- scvi.autotune.run_autotune
- Contents
- scvi.autotune.run_autotune#

Run a hyperparameter sweep.

model_cls (BaseModelClass) – Model class on which to tune hyperparameters.

data (AnnData | MuData | LightningDataModule) – AnnData or MuData that has been setup with model_cls or a LightningDataModule.

metrics (str | list[str]) – Either a single metric or a list of metrics to track during the experiment. If a list is provided, the primary metric will be the first element in the list.

mode (Literal['min', 'max']) – Optimization mode for the primary metric. One of "min" or "max".

search_space (dict[str, dict[Literal['model_params', 'train_params'], dict[str, Any]]]) – Dictionary of hyperparameter names and their respective search spaces. See the API for available search specifications. Must only contain the following top-level keys: "model_params": parameters to pass to the model constructor. "train_params": parameters to pass to the model’s train method. Passed into Tuner as param_space.

Dictionary of hyperparameter names and their respective search spaces. See the API for available search specifications. Must only contain the following top-level keys:

"model_params": parameters to pass to the model constructor.

"train_params": parameters to pass to the model’s train method.

Passed into Tuner as param_space.

num_samples (int) – Total number of hyperparameter configurations to sample from the search space. Passed into TuneConfig.

scheduler (Literal['asha', 'hyperband', 'median', 'fifo'] (default: 'asha')) – Ray Tune scheduler to use. One of the following: "asha": AsyncHyperBandScheduler "hyperband": HyperBandScheduler "median": MedianStoppingRule "fifo": FIFOScheduler Configured with reasonable defaults, which can be overridden with scheduler_kwargs.

Ray Tune scheduler to use. One of the following:

"asha": AsyncHyperBandScheduler

"hyperband": HyperBandScheduler

"median": MedianStoppingRule

"fifo": FIFOScheduler

Configured with reasonable defaults, which can be overridden with scheduler_kwargs.

searcher (Literal['hyperopt', 'random'] (default: 'hyperopt')) – Ray Tune search algorithm to use. One of the following: "hyperopt": HyperOptSearch "random": BasicVariantGenerator Configured with reasonable defaults, which can be overridden with searcher_kwargs.

Ray Tune search algorithm to use. One of the following:

"hyperopt": HyperOptSearch

"random": BasicVariantGenerator

Configured with reasonable defaults, which can be overridden with searcher_kwargs.

seed (int | None (default: None)) – Random seed to use for the experiment. Propagated to scvi.settings.seed and search algorithms. If not provided, defaults to scvi.settings.seed.

resources (dict[Literal['cpu', 'gpu', 'memory'], float] | None (default: None)) – Dictionary of resources to allocate per trial in the experiment. Available keys include: "cpu": number of CPU cores "gpu": number of GPUs "memory": amount of memory Passed into with_resources().

Dictionary of resources to allocate per trial in the experiment. Available keys include:

"cpu": number of CPU cores

"gpu": number of GPUs

"memory": amount of memory

Passed into with_resources().

experiment_name (str | None (default: None)) – Name of the experiment, used for logging purposes. Defaults to a unique ID concatenated to the model class name.

logging_dir (str | None (default: None)) – Base directory to store experiment logs. Defaults to logging_dir.

save_checkpoints (bool (default: False)) – If True, checkpoints will be saved and reported to Ray. Default False.

scheduler_kwargs (dict | None (default: None)) – Additional keyword arguments to pass to the scheduler.

searcher_kwargs (dict | None (default: None)) – Additional keyword arguments to pass to the search algorithm.

scib_stage (str | None (default: 'train_end')) – Used when performing scib-metrics tune, select whether to perform on “validation_end” or “train_end” (default).

scib_subsample_rows (int | None (default: 5000)) – Used when performing scib-metrics tune, select number of rows to subsample (5000 default). This is important to save computation time

scib_indices_list (list | None (default: None)) – If not empty will be used to select the indices to calc the scib metric on, otherwise will use the random indices selection in size of scib_subsample_rows

log_to_driver (bool (default: False)) – If true, the output from all of the worker processes on all nodes will be directed to the driver.

ignore_reinit_error (bool (default: False)) – If true, Ray suppresses errors from calling ray.init() a second time. Ray won’t be restarted.

local_mode (bool (default: False)) – Deprecated: consider using the Ray Debugger instead.

n_jobs (int (default: 1)) – Number of jobs to use for parallelization of neighbor search.

solver (str (default: 'arpack')) – SVD solver to use during PCA. can help stability issues. Choose from: “arpack”, “randomized” or “auto”

AutotuneExperiment object containing the results of the hyperparameter sweep in result_grid.

scvi.data.reads_to_fragments

scvi.autotune.AutotuneExperiment

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
run_autotune()
```

Example 2 (unknown):
```unknown
BaseModelClass
```

Example 3 (unknown):
```unknown
LightningDataModule
```

Example 4 (unknown):
```unknown
LightningDataModule
```

Example 5 (unknown):
```unknown
'model_params'
```

Example 6 (unknown):
```unknown
'train_params'
```

Example 7 (unknown):
```unknown
"model_params"
```

Example 8 (unknown):
```unknown
"train_params"
```

Example 9 (unknown):
```unknown
param_space
```

Example 10 (unknown):
```unknown
'hyperband'
```

Example 11 (unknown):
```unknown
AsyncHyperBandScheduler
```

Example 12 (unknown):
```unknown
"hyperband"
```

Example 13 (unknown):
```unknown
HyperBandScheduler
```

Example 14 (unknown):
```unknown
MedianStoppingRule
```

Example 15 (unknown):
```unknown
FIFOScheduler
```

Example 16 (unknown):
```unknown
scheduler_kwargs
```

Example 17 (unknown):
```unknown
HyperOptSearch
```

Example 18 (unknown):
```unknown
BasicVariantGenerator
```

Example 19 (unknown):
```unknown
searcher_kwargs
```

Example 20 (unknown):
```unknown
with_resources()
```

Example 21 (unknown):
```unknown
logging_dir
```

Example 22 (unknown):
```unknown
'train_end'
```

Example 23 (unknown):
```unknown
AutotuneExperiment
```

Example 24 (unknown):
```unknown
AutotuneExperiment
```

Example 25 (unknown):
```unknown
result_grid
```

Example 26 (unknown):
```unknown
AutotuneExperiment
```

Example 27 (unknown):
```unknown
run_autotune()
```

---

## scvi.criticism.PosteriorPredictiveCheck — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.criticism.PosteriorPredictiveCheck.html

**Contents:**
- scvi.criticism.PosteriorPredictiveCheck
- Contents
- scvi.criticism.PosteriorPredictiveCheck#
- Methods table#
- Methods#

Posterior predictive checks for comparing scRNA-seq generative models.

adata (AnnData | MuData) – AnnOrMudata object with raw counts in either adata.X or adata.layers.

models_dict (dict[str, BaseModelClass]) – Dictionary of models to compare.

count_layer_key (str | None (default: None)) – Key in adata.layers to use as raw counts. If None, defaults to adata.X.

n_samples (int (default: 10)) – Number of posterior predictive samples to generate.

indices (list | None (default: None)) – Indices of observations in adata to subset to before generating posterior predictive samples and computing metrics. If None, defaults to all observations in adata.

modality (str | None (default: None)) – Modality to use for posterior predictive samples. Needs to be defined if using MuData

calibration_error([confidence_intervals])

Calibration error for each observed count.

coefficient_of_variation([dim])

Calculate the coefficient of variation (CV) for each model and the raw counts.

differential_expression([de_groupby, ...])

Compute differential expression (DE) metrics.

Fraction of zeros in raw counts for a specific gene

Calibration error for each observed count.

For a series of credible intervals of the samples, the fraction of observed counts that fall within the credible interval is computed. The calibration error is then the squared difference between the observed fraction and the true interval width.

For this metric, lower is better.

confidence_intervals (list[float] | float (default: None)) – List of confidence intervals to compute calibration error for. E.g., [0.01, 0.02, 0.98, 0.99]

This does not work on sparse data and can cause large memory usage.

Calculate the coefficient of variation (CV) for each model and the raw counts.

The CV is computed over the cells or features dimension per sample. The mean CV is then computed over all samples.

dim (Literal['cells', 'features'] (default: 'cells')) – Dimension to compute CV over.

Compute differential expression (DE) metrics.

If n_samples > 1, all metrics are averaged over a posterior predictive dataset.

de_groupby (str | None (default: None)) – The column name in adata_obs_raw that contains the groupby information.

de_method (str (default: 't-test')) – The DE method to use. See rank_genes_groups() for more details.

n_samples (int (default: 1)) – The number of posterior predictive samples to use for the DE analysis.

cell_scale_factor (float (default: 10000.0)) – The cell scale factor to use for normalization before DE.

p_val_thresh (float (default: 0.001)) – The p-value threshold to use for the DE analysis.

n_top_genes_fallback (int (default: 100)) – The number of top genes to use for the DE analysis if the number of genes with a p-value < p_val_thresh is zero.

Fraction of zeros in raw counts for a specific gene

scvi.model.utils.get_minified_adata_scrna

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
PosteriorPredictiveCheck
```

Example 2 (unknown):
```unknown
PosteriorPredictiveCheck.calibration_error()
```

Example 3 (unknown):
```unknown
PosteriorPredictiveCheck.coefficient_of_variation()
```

Example 4 (unknown):
```unknown
PosteriorPredictiveCheck.differential_expression()
```

Example 5 (unknown):
```unknown
PosteriorPredictiveCheck.zero_fraction()
```

Example 6 (unknown):
```unknown
AnnOrMudata
```

Example 7 (python):
```python
adata.layers
```

Example 8 (unknown):
```unknown
BaseModelClass
```

Example 9 (python):
```python
adata.layers
```

Example 10 (unknown):
```unknown
calibration_error
```

Example 11 (unknown):
```unknown
coefficient_of_variation
```

Example 12 (unknown):
```unknown
differential_expression
```

Example 13 (unknown):
```unknown
zero_fraction
```

Example 14 (unknown):
```unknown
rank_genes_groups()
```

Example 15 (unknown):
```unknown
PosteriorPredictiveCheck
```

Example 16 (unknown):
```unknown
PosteriorPredictiveCheck.calibration_error()
```

Example 17 (unknown):
```unknown
PosteriorPredictiveCheck.coefficient_of_variation()
```

Example 18 (unknown):
```unknown
PosteriorPredictiveCheck.differential_expression()
```

Example 19 (unknown):
```unknown
PosteriorPredictiveCheck.zero_fraction()
```

---
