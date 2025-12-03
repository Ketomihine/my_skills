# Scglue-Complete - Api Models

**Pages:** 48

---

## scglue.models.plugins.LRScheduler — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.plugins.LRScheduler.html

**Contents:**
- scglue.models.plugins.LRScheduler

Bases: TrainingPlugin

Reduce learning rate on loss plateau

*optims (torch.optim.optimizer.Optimizer) – Optimizers

monitor (typing.Optional[str]) – Loss to monitor

patience (typing.Optional[int]) – Patience to reduce learning rate

burnin (int) – Burn-in epochs to skip before initializing learning rate scheduling

Attach custom handlers to training or validation engine

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
TrainingPlugin
```

Example 2 (unknown):
```unknown
torch.optim.optimizer.Optimizer
```

Example 3 (unknown):
```unknown
typing.Optional
```

Example 4 (unknown):
```unknown
typing.Optional
```

---

## scglue.models.nn — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.nn.html

**Contents:**
- scglue.models.nn

Neural network modules, datasets & data loaders, and other utilities

Get torch computation device automatically based on GPU availability and memory usage

Selectively stops normalization layers from updating running stats

get_default_numpy_dtype

Get numpy dtype matching that of the pytorch default dtype

Graph convolution (propagation only)

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
freeze_running_stats
```

Example 2 (unknown):
```unknown
get_default_numpy_dtype
```

Example 3 (unknown):
```unknown
zero_nan_grad
```

Example 4 (unknown):
```unknown
GraphAttent
```

---

## scglue.models — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.html

**Contents:**
- scglue.models

Configure dataset for model training

Fit GLUE model to integrate single-cell multi-omics data

Base classes for model definition and training

Data handling utilities

Generic framework of graph-linked unified embedding (GLUE)

Neural network modules, datasets & data loaders, and other utilities

scglue.models.plugins

Probability distributions

GLUE component modules for single-cell omics data

Concat/cross-linked unified embedding (CLUE) for single-cell multi-omics data integration

Graph-linked unified embedding (GLUE) for single-cell multi-omics data integration

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
configure_dataset
```

Example 2 (unknown):
```unknown
scglue.models.base
```

Example 3 (unknown):
```unknown
scglue.models.data
```

Example 4 (unknown):
```unknown
scglue.models.dx
```

Example 5 (unknown):
```unknown
scglue.models.glue
```

Example 6 (unknown):
```unknown
scglue.models.nn
```

Example 7 (unknown):
```unknown
scglue.models.plugins
```

Example 8 (unknown):
```unknown
scglue.models.prob
```

Example 9 (unknown):
```unknown
scglue.models.sc
```

Example 10 (unknown):
```unknown
scglue.models.scclue
```

Example 11 (unknown):
```unknown
scglue.models.scglue
```

---

## scglue.graph.reachable_vertices — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.graph.reachable_vertices.html

**Contents:**
- scglue.graph.reachable_vertices

Identify vertices reachable from source vertices (including source vertices themselves)

graph (Graph) – Input graph

source (typing.Iterable[typing.Any]) – Source vertices

typing.Set[typing.Any]

reachable_vertices – Reachable vertices

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
typing.Iterable
```

---

## scglue.models.load_model — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.load_model.html

**Contents:**
- scglue.models.load_model

fname (os.PathLike) – Specifies path to the file

scglue.models.base.Model

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
os.PathLike
```

Example 2 (unknown):
```unknown
scglue.models.base.Model
```

---

## scglue.models.base.Trainer — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.base.Trainer.html

**Contents:**
- scglue.models.base.Trainer

Abstract trainer class

net (Module) – Network module to be trained

Subclasses should populate required_losses, and additionally define optimizers here.

Get loss values for given data

Load state from a state dict

Report loss values during training

A single training step

A single validation step

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
required_losses
```

Example 2 (unknown):
```unknown
load_state_dict
```

Example 3 (unknown):
```unknown
report_metrics
```

---

## scglue.utils — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.utils.html

**Contents:**
- scglue.utils

Miscellaneous utilities

Get attribute from an object, with support for chained attribute names.

Get random state object

Add logger as an attribute

Run an external command and get realtime output

Global configurations

Data frame with certain format constraints

DelayedKeyboardInterrupt

Shield a code block from keyboard interruptions, delaying handling till the block is finished (adapted from https://stackoverflow.com/a/21919644).

Manage loggers used in the package

Ensure singletons via a meta class

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
get_chained_attr
```

Example 2 (unknown):
```unknown
run_command
```

Example 3 (unknown):
```unknown
ConfigManager
```

Example 4 (unknown):
```unknown
ConstrainedDataFrame
```

Example 5 (unknown):
```unknown
DelayedKeyboardInterrupt
```

Example 6 (unknown):
```unknown
SingletonMeta
```

---

## scglue.metrics.foscttm — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.metrics.foscttm.html

**Contents:**
- scglue.metrics.foscttm

Fraction of samples closer than true match (smaller is better)

x (numpy.ndarray) – Coordinates for samples in modality X

y (numpy.ndarray) – Coordinates for samples in modality y

**kwargs – Additional keyword arguments are passed to scipy.spatial.distance_matrix()

typing.Tuple[numpy.ndarray, numpy.ndarray]

foscttm_x, foscttm_y – FOSCTTM for samples in modality X and Y, respectively

Samples in modality X and Y should be paired and given in the same order

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
numpy.ndarray
```

Example 2 (unknown):
```unknown
numpy.ndarray
```

Example 3 (unknown):
```unknown
scipy.spatial.distance_matrix()
```

Example 4 (unknown):
```unknown
typing.Tuple
```

Example 5 (unknown):
```unknown
numpy.ndarray
```

Example 6 (unknown):
```unknown
numpy.ndarray
```

---

## scglue.models.sc.GraphDecoder — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.sc.GraphDecoder.html

**Contents:**
- scglue.models.sc.GraphDecoder

Decode graph from vertex latent

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
GraphDecoder
```

---

## scglue.models.scglue.register_prob_model — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.scglue.register_prob_model.html

**Contents:**
- scglue.models.scglue.register_prob_model

Register probabilistic model

prob_model (str) – Data probabilistic model

encoder (type) – Encoder type of the probabilistic model

decoder (type) – Decoder type of the probabilistic model

© Copyright Gao Lab, 2025.

---

## scglue.models.base.Model.fit — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.base.Model.fit.html

**Contents:**
- scglue.models.base.Model.fit

Alias of .trainer.fit.

*args – Positional arguments are passed to the .trainer.fit method

**kwargs – Keyword arguments are passed to the .trainer.fit method

Subclasses may override arguments for API definition.

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
.trainer.fit
```

Example 2 (unknown):
```unknown
.trainer.fit
```

Example 3 (unknown):
```unknown
.trainer.fit
```

---

## API documentation — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api.html

**Contents:**
- API documentation

This section provides detailed API documentation for all public functions and classes in scglue.

GLUE (Graph-Linked Unified Embedding)

© Copyright Gao Lab, 2025.

---

## scglue.models.scclue.SCCLUEModel — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.scclue.SCCLUEModel.html

**Contents:**
- scglue.models.scclue.SCCLUEModel

adopt_pretrained_model

Prepare model for training

Compute data sample (cell) embedding

Alias of .trainer.fit.

REDUCE_LR_PATIENCE_PRG

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
adopt_pretrained_model
```

Example 2 (unknown):
```unknown
cross_predict
```

Example 3 (unknown):
```unknown
encode_data
```

Example 4 (unknown):
```unknown
.trainer.fit
```

Example 5 (unknown):
```unknown
ALIGN_BURNIN_PRG
```

Example 6 (unknown):
```unknown
MAX_EPOCH_PRG
```

Example 7 (unknown):
```unknown
PATIENCE_PRG
```

Example 8 (unknown):
```unknown
REDUCE_LR_PATIENCE_PRG
```

---

## scglue.utils.SingletonMeta — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.utils.SingletonMeta.html

**Contents:**
- scglue.utils.SingletonMeta

Ensure singletons via a meta class

© Copyright Gao Lab, 2025.

---

## scglue.models.scglue — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.scglue.html

**Contents:**
- scglue.models.scglue

Graph-linked unified embedding (GLUE) for single-cell multi-omics data integration

Register probabilistic model

GLUE network where cell and feature in different modalities are independent

GLUE model for partially-paired single-cell multi-omics data integration

Paired trainer for SCGLUE

GLUE network for single-cell multi-omics data integration

GLUE model for single-cell multi-omics data integration

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
register_prob_model
```

Example 2 (unknown):
```unknown
PairedSCGLUEModel
```

Example 3 (unknown):
```unknown
PairedSCGLUETrainer
```

Example 4 (unknown):
```unknown
SCGLUEModel
```

Example 5 (unknown):
```unknown
SCGLUETrainer
```

---

## scglue.models.scclue — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.scclue.html

**Contents:**
- scglue.models.scclue

Concat/cross-linked unified embedding (CLUE) for single-cell multi-omics data integration

Register probabilistic model

Mixin class for transferrable weights containing expandable batch-specific weights at the end of second dimension

Linear label classifier

NBCompositeDataEncoder

Mixin class for transferrable weights

VanillaCompositeDataEncoder

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
register_prob_model
```

Example 2 (unknown):
```unknown
BatchedTransferrable
```

Example 3 (unknown):
```unknown
BernoulliDataDecoder
```

Example 4 (unknown):
```unknown
CompositeDataEncoder
```

Example 5 (unknown):
```unknown
DataDecoder
```

Example 6 (unknown):
```unknown
Discriminator
```

Example 7 (unknown):
```unknown
ElementDataEncoder
```

Example 8 (unknown):
```unknown
MSEDataDecoder
```

Example 9 (unknown):
```unknown
NBCompositeDataEncoder
```

Example 10 (unknown):
```unknown
NBDataDecoder
```

Example 11 (unknown):
```unknown
NormalDataDecoder
```

Example 12 (unknown):
```unknown
RMSEDataDecoder
```

Example 13 (unknown):
```unknown
SCCLUEModel
```

Example 14 (unknown):
```unknown
SCCLUETrainer
```

Example 15 (unknown):
```unknown
Transferrable
```

Example 16 (unknown):
```unknown
VanillaCompositeDataEncoder
```

Example 17 (unknown):
```unknown
ZILNDataDecoder
```

Example 18 (unknown):
```unknown
ZINDataDecoder
```

---

## scglue.models.base — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.base.html

**Contents:**
- scglue.models.base

Base classes for model definition and training

Abstract trainer class

Plugin used to extend the training process with certain functions

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
TrainingPlugin
```

---

## scglue.metrics — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.metrics.html

**Contents:**
- scglue.metrics

Performance evaluation metrics

Cell type average silhouette width

avg_silhouette_width_batch

Batch average silhouette width

Fraction of samples closer than true match (smaller is better)

mean_average_precision

Mean average precision

neighbor_conservation

Neighbor conservation score

normalized_mutual_info

Normalized mutual information with true clustering

seurat_alignment_score

Seurat alignment score

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
avg_silhouette_width
```

Example 2 (unknown):
```unknown
avg_silhouette_width_batch
```

Example 3 (unknown):
```unknown
graph_connectivity
```

Example 4 (unknown):
```unknown
mean_average_precision
```

Example 5 (unknown):
```unknown
native_return
```

Example 6 (unknown):
```unknown
neighbor_conservation
```

Example 7 (unknown):
```unknown
normalized_mutual_info
```

Example 8 (unknown):
```unknown
seurat_alignment_score
```

---

## scglue.models.fit_SCGLUE — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.fit_SCGLUE.html

**Contents:**
- scglue.models.fit_SCGLUE

Fit GLUE model to integrate single-cell multi-omics data

adatas (typing.Mapping[str, AnnData]) – Single-cell datasets (indexed by modality name)

graph (Graph) – Guidance graph

model (type) – Model class, must be one of {scglue.models.scglue.SCGLUEModel, scglue.models.scglue.PairedSCGLUEModel}

skip_balance (bool) – Skip the balancing step and use equal weight for all cells

init_kws (typing.Optional[typing.Mapping[str, typing.Any]]) – Model initialization keyword arguments (see the constructor of the model class, either scglue.models.scglue.SCGLUEModel or scglue.models.scglue.PairedSCGLUEModel)

compile_kws (typing.Optional[typing.Mapping[str, typing.Any]]) – Model compile keyword arguments (see the compile method of the model class, either scglue.models.scglue.SCGLUEModel.compile() or scglue.models.scglue.PairedSCGLUEModel.compile())

fit_kws (typing.Optional[typing.Mapping[str, typing.Any]]) – Model fitting keyword arguments (see scglue.models.scglue.SCGLUEModel.fit())

balance_kws (typing.Optional[typing.Mapping[str, typing.Any]]) – Balancing weight estimation keyword arguments (see scglue.data.estimate_balancing_weight())

scglue.models.scglue.SCGLUEModel

model – Fitted model object

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
typing.Mapping
```

Example 2 (unknown):
```unknown
scglue.models.scglue.SCGLUEModel
```

Example 3 (unknown):
```unknown
scglue.models.scglue.PairedSCGLUEModel
```

Example 4 (unknown):
```unknown
typing.Optional
```

Example 5 (unknown):
```unknown
typing.Mapping
```

Example 6 (unknown):
```unknown
scglue.models.scglue.SCGLUEModel
```

Example 7 (unknown):
```unknown
scglue.models.scglue.PairedSCGLUEModel
```

Example 8 (unknown):
```unknown
typing.Optional
```

Example 9 (unknown):
```unknown
typing.Mapping
```

Example 10 (unknown):
```unknown
scglue.models.scglue.SCGLUEModel.compile()
```

Example 11 (unknown):
```unknown
scglue.models.scglue.PairedSCGLUEModel.compile()
```

Example 12 (unknown):
```unknown
typing.Optional
```

Example 13 (unknown):
```unknown
typing.Mapping
```

Example 14 (unknown):
```unknown
scglue.models.scglue.SCGLUEModel.fit()
```

Example 15 (unknown):
```unknown
typing.Optional
```

Example 16 (unknown):
```unknown
typing.Mapping
```

Example 17 (unknown):
```unknown
scglue.data.estimate_balancing_weight()
```

Example 18 (unknown):
```unknown
scglue.models.scglue.SCGLUEModel
```

---

## Developer guide — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/dev.html

**Contents:**
- Developer guide
- Main components
- Support new data modalities
  - Define encoder
  - Define decoder
  - Register custom encoder and decoder
- Other types of extensions?
- Contributions are welcome!

To better understand the following guide, you may check out our publication first to learn about the general idea.

The GLUE framework is designed to be modular, and can be extended in the many ways.

Below we describe main components of the framework, and how to extend the existing implementations.

A GLUE model is primarily composed of four main components (all PyTorch Modules):

Data encoders (one for each domain) - A data encoder receives data input \(x\), and returns a distribution corresponding to the data posterior (cell embeddings) \(q(u|x)\)

Data decoders (one for each domain) - A data decoder receives cell embedding input \(u\) and feature embedding input \(v\), and returns a distribution corresponding to the data likelihood \(p(x|u, v)\)

A graph encoder - A graph encoder receives graph input \(\mathcal{G}\) in the form of edge index, edge weight, and edge sign, and returns a distribution corresponding to the graph posterior (feature embeddings) \(q(v|\mathcal{G})\)

A graph decoder - A graph decoder receives feature embedding input \(v\), as well as a subset of query edges in the form of edge index and edge sign, and returns a distribution corresponding to the likelihood of these query edges, which is used as an estimate of the graph likelihood \(p(\mathcal{G}|v)\)

Current implementations for these components are all located in scglue.models.sc. New extensions can be added to this module as well.

Actual module inferfaces differ slightly from those summarized above, e.g., with additional considerations for library size normalization and batch effect. See below for details.

A straighforward extension is to add new data encoders and decoders to support additional data modalities.

Data encoders should inherit from the DataEncoder class. The main part of the encoder is an MLP (Multi-Layer Perceptron) already implemented in DataEncoder. It leaves two customizable abstract methods:

The compute_l method is supposed to compute a library size from the input data

The normalize method is supposed to normalize the input data (potentially with the computed library size), before feeding to the MLP.

Below is an example of a negative binomial data encoder, which accepts raw counts as input. The library size is computed simply by summing counts in each cell, while data normlization is performed by row normalizing to a constant size of 10000 and then log-transformed.

You may define your own encoder class by implementing these two methods as appropriate for the data modality.

Data decoders should inherit from the DataDecoder class. It defines the interface of the constructor as well as the abstract forward method.

The constructor can accept an output dimensionality out_features and the number of batches n_batches (batch as in batch effect). The forward method accepts four inputs:

u is the cell embeddings

v is the feature embedddings

l is the library size computed by the encoder

and returns the data likelihood distribution.

Below is an example of a negative binomial data decoder. It includes three trainable parameters scale_lin, bias, and log_theta (you may define your own parameters as necessary):

scale_lin gives the scale parameter \(\alpha\) after soft-plus transformation to ensure positivity

bias is the bias parameter \(\beta\)

log_theta is log of the inverse dispersion parameter \(\theta\) of negative binomial

All the three parameters are defined as batch-specific (each batch parameterized by a different row).

The mean of negative binomial (mu) is computed via scaling and shifting the inner product of cell and feature embeddings, followed by softmax and library size multiplication. The return value is a negative binomial distribution.

Note how the batch index b is used as a row indexer into scale_lin, bias and log_theta.

You may define your own decoder class by implementing the forward method to produce likelihood distributions appropriate for the data modality.

Non-standard distributions can also be defined in scglue.models.prob.

Finally, use the scglue.models.scglue.register_prob_model function to register the the custom encoder and decoder under a new “prob_model”, so they can be activated with a matching prob_model setting in configure_dataset.

If you are interested in extending the model in other ways, please open an issue on Github.

Be sure to submit a pull request on Github if you want your extension to be included in the framework!

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (python):
```python
class NBDataEncoder(DataEncoder):

  TOTAL_COUNT = 1e4

  def compute_l(self, x: torch.Tensor) -> torch.Tensor:
      return x.sum(dim=1, keepdim=True)

  def normalize(
          self, x: torch.Tensor, l: torch.Tensor
  ) -> torch.Tensor:
      return (x * (self.TOTAL_COUNT / l)).log1p()
```

Example 2 (unknown):
```unknown
out_features
```

Example 3 (python):
```python
class NBDataDecoder(DataDecoder):

    def __init__(self, out_features: int, n_batches: int = 1) -> None:
        super().__init__(out_features, n_batches=n_batches)
        self.scale_lin = torch.nn.Parameter(torch.zeros(n_batches, out_features))
        self.bias = torch.nn.Parameter(torch.zeros(n_batches, out_features))
        self.log_theta = torch.nn.Parameter(torch.zeros(n_batches, out_features))

    def forward(
            self, u: torch.Tensor, v: torch.Tensor,
            b: torch.Tensor, l: torch.Tensor
    ) -> D.NegativeBinomial:
        scale = F.softplus(self.scale_lin[b])
        logit_mu = scale * (u @ v.t()) + self.bias[b]
        mu = F.softmax(logit_mu, dim=1) * l
        log_theta = self.log_theta[b]
        return D.NegativeBinomial(
            log_theta.exp(),
            logits=(mu + EPS).log() - log_theta
        )
```

---

## scglue.models.sc.GraphEncoder — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.sc.GraphEncoder.html

**Contents:**
- scglue.models.sc.GraphEncoder

vnum (int) – Number of vertices

out_features (int) – Output dimensionality

Encode graph to vertex latent distribution

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
GraphEncoder
```

---

## scglue.graph — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.graph.html

**Contents:**
- scglue.graph

Graph-related functions

Check if a graph is a valid guidance graph

Collapse multi-edges into simple-edges

Compose multi-graph from multiple graphs with no edge collision

Identify vertices reachable from source vertices (including source vertices themselves)

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
check_graph
```

Example 2 (unknown):
```unknown
collapse_multigraph
```

Example 3 (unknown):
```unknown
compose_multigraph
```

Example 4 (unknown):
```unknown
reachable_vertices
```

---

## scglue.check — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.check.html

**Contents:**
- scglue.check

Check whether certain dependencies are installed

Checks availability and version of a dependency

Checks availability and version of a command line dependency

Checks availability and version of a Python module dependency

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
ModuleChecker
```

---

## scglue.num — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.num.html

**Contents:**
- scglue.num

Check whether an array contains all counts

Column-wise Pearson's correlation coefficient (sparse friendly)

Column-wise Spearman's rank correlation

Column-wise variance (sparse friendly)

Covariance matrix (sparse friendly)

Convert a matrix to dense regardless of original type.

Normalize graph edge weights

Pearson's correlation coefficient (sparse friendly)

Combined multiple probabilities in a logical OR manner.

The sigmoid function in numpy

Spearman's rank correlation

TF-IDF normalization (following the AllCools approach)

TF-IDF normalization (following the Seurat v3 approach)

Compute vertex degrees

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
normalize_edges
```

Example 2 (unknown):
```unknown
tfidf_allcools
```

Example 3 (unknown):
```unknown
tfidf_seurat
```

Example 4 (unknown):
```unknown
vertex_degrees
```

---

## scglue.models.scglue.PairedSCGLUETrainer — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.scglue.PairedSCGLUETrainer.html

**Contents:**
- scglue.models.scglue.PairedSCGLUETrainer

Paired trainer for SCGLUE

net (scglue.models.scglue.SCGLUE) – SCGLUE network to be trained

lam_data (typing.Optional[float]) – Data weight

lam_kl (typing.Optional[float]) – KL weight

lam_graph (typing.Optional[float]) – Graph weight

lam_align (typing.Optional[float]) – Adversarial alignment weight

lam_sup (typing.Optional[float]) – Cell type supervision weight

lam_joint_cross (typing.Optional[float]) – Joint cross-prediction weight

lam_real_cross (typing.Optional[float]) – Real cross-prediction weight

lam_cos (typing.Optional[float]) – Cosine similarity weight

dsc_steps (typing.Optional[int]) – Number of discriminator steps per encoder-decoder step

normalize_u (typing.Optional[bool]) – Whether to L2 normalize cell embeddings before decoder

modality_weight (typing.Optional[typing.Mapping[str, float]]) – Relative modality weight (indexed by modality name)

optim (typing.Optional[str]) – Optimizer

lr (typing.Optional[float]) – Learning rate

**kwargs – Additional keyword arguments are passed to the optimizer constructor

Compute loss functions

Format data tensors :rtype: typing.Tuple[typing.Mapping[str, torch.Tensor], typing.Mapping[str, torch.Tensor], typing.Mapping[str, torch.Tensor], typing.Mapping[str, torch.Tensor], typing.Mapping[str, torch.Tensor], typing.Mapping[str, torch.Tensor], torch.Tensor, torch.Tensor, torch.Tensor]

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
SCGLUETrainer
```

Example 2 (unknown):
```unknown
scglue.models.scglue.SCGLUE
```

Example 3 (unknown):
```unknown
typing.Optional
```

Example 4 (unknown):
```unknown
typing.Optional
```

Example 5 (unknown):
```unknown
typing.Optional
```

Example 6 (unknown):
```unknown
typing.Optional
```

Example 7 (unknown):
```unknown
typing.Optional
```

Example 8 (unknown):
```unknown
typing.Optional
```

Example 9 (unknown):
```unknown
typing.Optional
```

Example 10 (unknown):
```unknown
typing.Optional
```

Example 11 (unknown):
```unknown
typing.Optional
```

Example 12 (unknown):
```unknown
typing.Optional
```

Example 13 (unknown):
```unknown
typing.Optional
```

Example 14 (unknown):
```unknown
typing.Mapping
```

Example 15 (unknown):
```unknown
typing.Optional
```

Example 16 (unknown):
```unknown
typing.Optional
```

Example 17 (unknown):
```unknown
compute_losses
```

Example 18 (unknown):
```unknown
format_data
```

Example 19 (unknown):
```unknown
typing.Tuple
```

Example 20 (unknown):
```unknown
typing.Mapping
```

Example 21 (unknown):
```unknown
torch.Tensor
```

Example 22 (unknown):
```unknown
typing.Mapping
```

Example 23 (unknown):
```unknown
torch.Tensor
```

Example 24 (unknown):
```unknown
typing.Mapping
```

Example 25 (unknown):
```unknown
torch.Tensor
```

Example 26 (unknown):
```unknown
typing.Mapping
```

Example 27 (unknown):
```unknown
torch.Tensor
```

Example 28 (unknown):
```unknown
typing.Mapping
```

Example 29 (unknown):
```unknown
torch.Tensor
```

Example 30 (unknown):
```unknown
typing.Mapping
```

Example 31 (unknown):
```unknown
torch.Tensor
```

Example 32 (unknown):
```unknown
torch.Tensor
```

Example 33 (unknown):
```unknown
torch.Tensor
```

Example 34 (unknown):
```unknown
torch.Tensor
```

---

## scglue.models.scglue.PairedSCGLUEModel — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.scglue.PairedSCGLUEModel.html

**Contents:**
- scglue.models.scglue.PairedSCGLUEModel

GLUE model for partially-paired single-cell multi-omics data integration

adatas (typing.Mapping[str, AnnData]) – Datasets (indexed by modality name)

vertices (typing.List[str]) – Guidance graph vertices (must cover feature names in all modalities)

latent_dim (int) – Latent dimensionality

h_depth (int) – Hidden layer depth for encoder and discriminator

h_dim (int) – Hidden layer dimensionality for encoder and discriminator

dropout (float) – Dropout rate

shared_batches (bool) – Whether the same batches are shared across modalities

random_seed (int) – Random seed

Prepare model for training

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
SCGLUEModel
```

Example 2 (unknown):
```unknown
typing.Mapping
```

Example 3 (unknown):
```unknown
typing.List
```

---

## scglue.models.sc — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.sc.html

**Contents:**
- scglue.models.sc

GLUE component modules for single-cell omics data

Bernoulli data decoder

BetaBinomialDataDecoder

Beta binomial data decoder

Linear label classifier

Abstract data decoder

Abstract data encoder

Modality discriminator

Data decoder mixin that makes decoding independent of feature latent

Negative binomial data decoder independent of feature latent

Normal data decoder independent of feature latent

Zero-inflated log-normal data decoder independent of feature latent

Zero-inflated negative binomial data decoder independent of feature latent

Zero-inflated normal data decoder independent of feature latent

Negative binomial data decoder

Data encoder for negative binomial data

The Mixture of negative binomial data decoder

Zero-inflated log-normal data decoder

Zero-inflated negative binomial data decoder

Zero-inflated normal data decoder

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
BernoulliDataDecoder
```

Example 2 (unknown):
```unknown
BetaBinomialDataDecoder
```

Example 3 (unknown):
```unknown
BetaDataDecoder
```

Example 4 (unknown):
```unknown
DataDecoder
```

Example 5 (unknown):
```unknown
DataEncoder
```

Example 6 (unknown):
```unknown
Discriminator
```

Example 7 (unknown):
```unknown
GraphDecoder
```

Example 8 (unknown):
```unknown
GraphEncoder
```

Example 9 (unknown):
```unknown
IndDataDecoder
```

Example 10 (unknown):
```unknown
IndNBDataDecoder
```

Example 11 (unknown):
```unknown
IndNormalDataDecoder
```

Example 12 (unknown):
```unknown
IndZILNDataDecoder
```

Example 13 (unknown):
```unknown
IndZINBDataDecoder
```

Example 14 (unknown):
```unknown
IndZINDataDecoder
```

Example 15 (unknown):
```unknown
NBDataDecoder
```

Example 16 (unknown):
```unknown
NBDataEncoder
```

Example 17 (unknown):
```unknown
NBMixtureDataDecoder
```

Example 18 (unknown):
```unknown
NormalDataDecoder
```

Example 19 (unknown):
```unknown
VanillaDataEncoder
```

Example 20 (unknown):
```unknown
ZILNDataDecoder
```

Example 21 (unknown):
```unknown
ZINBDataDecoder
```

Example 22 (unknown):
```unknown
ZINDataDecoder
```

---

## scglue.genomics.rna_anchored_prior_graph — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.genomics.rna_anchored_prior_graph.html

**Contents:**
- scglue.genomics.rna_anchored_prior_graph

Deprecated, please use rna_anchored_guidance_graph() instead

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
rna_anchored_guidance_graph()
```

Example 2 (unknown):
```unknown
MultiDiGraph
```

---

## scglue.models.plugins.EarlyStopping — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.plugins.EarlyStopping.html

**Contents:**
- scglue.models.plugins.EarlyStopping

Bases: TrainingPlugin

Early stop model training when loss no longer decreases

monitor (str) – Loss to monitor

patience (int) – Patience to stop early

burnin (int) – Burn-in epochs to skip before initializing early stopping

wait_n_lrs (int) – Wait n learning rate scheduling events before starting early stopping

Attach custom handlers to training or validation engine

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
TrainingPlugin
```

---

## scglue.graph.check_graph — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.graph.check_graph.html

**Contents:**
- scglue.graph.check_graph

Check if a graph is a valid guidance graph

graph (Graph) – Graph to be checked

adatas (typing.Iterable[AnnData]) – AnnData objects where graph nodes are variables

cov (str) – Action to take if graph nodes does not cover all variables, must be one of {“ignore”, “warn”, “error”}

attr (str) – Action to take if graph edges does not contain required attributes, must be one of {“ignore”, “warn”, “error”}

loop (str) – Action to take if graph does not contain self-loops, must be one of {“ignore”, “warn”, “error”}

sym (str) – Action to take if graph is not symmetric, must be one of {“ignore”, “warn”, “error”}

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
typing.Iterable
```

---

## scglue.models.plugins — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.plugins.html

**Contents:**
- scglue.models.plugins

Early stop model training when loss no longer decreases

Reduce learning rate on loss plateau

Training logging via tensorboard

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
EarlyStopping
```

Example 2 (unknown):
```unknown
LRScheduler
```

Example 3 (unknown):
```unknown
Tensorboard
```

---

## Stage 2: Model training — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/training.html

**Contents:**
- Stage 2: Model training
- Read preprocessed data
- Configure data
- Train GLUE model
- Check integration diagnostics
- Apply model for cell and feature embedding

In this tutorial, we will show how to train a GLUE model to integrate unpaired single-cell multi-omics data. We continue with the previous example of scRNA-seq and scATAC-seq data integration.

First, read the preprocessed data as produced by stage 1.

(Estimated time: negligible)

Before model training, we need to configure the datasets using scglue.models.configure_dataset. For each dataset to be integrated, we need to specify a probabilistic generative model. Here we model the raw counts of both scRNA-seq and scATAC-seq using the negative binomial distribution ("NB").

Optionally, we can specify whether only the highly variable features should be used (use_highly_variable), what data layer to use (use_layer), as well as what preprocessing embedding (use_rep) to use as first encoder transformation.

For the scRNA-seq data, we use the previously backed up raw counts in the “counts” layer, and use the PCA embedding as the first encoder transformation.

For the scATAC-seq data, the raw counts are just atac.X, so it’s unnecessary to specify use_layer. We use the LSI embedding as the first encoder transformation.

Other useful options of scglue.models.configure_dataset include:

use_batch: Setting this to an obs column tells the model to treat it as a batch effect to be corrected for;

use_cell_type: Setting this to an obs column tells the model to use it as cell type supervision.

Next, as we are only using highly-variable features, we also extract a subgraph containing only these highly variable features from the full guidance graph:

(Estimated time: 15-60 min, depending on computation device)

Next we train a GLUE model for integrating the two omics layers.

The datasets to be integrated are specified as a dict, where the keys are domain names. The domain names can be set at your discretion, as long as they are kept consistent (see below).

Here we specified a directory to the fit function where model snapshots and training logs will be stored.

For more advanced usages, please refer to the function documentation.

If you have tensorboard installed, you can monitor the training progress by running tensorboard --logdir=glue at the command line.

After convergence, the trained model can be saved and loaded as “.dill” files.

(Estimated time: ~2 min)

To check whether the integration is reliable, we provide an “integration consistency score”, which quantifies the consistency between the integration result and the guidance graph. The score can be computed using the scglue.models.integration_consistency function.

We need to provide the function with the trained model, data, as well as the guidance graph.

We also need to explicitly specify layers containing raw counts if it is not .X.

Notice that the consistency score is computed across different numbers of “metacells”, which can be visualized as a curve:

The higher is curve gets, the more confident the integration is. Empirically, it is safe to assume that the integration is reliable if the curve is above the 0.05 line.

(Estimated time: ~2 min)

With the trained model, we can use the encode_data method to project the single-cell omics data to cell embeddings. The first argument to encode_data specifies the domain to encode (one of the previous domain names), and the second specifies the dataset to be encoded. By convention, we store the cell embeddings in the obsm slot, with name "X_glue".

To jointly visualize the cell embeddings from two omics layers, we construct a combined dataset.

Then we use UMAP to visualize the aligned embeddings. We can see that the two omics layers are now correctly aligned.

To obtain feature embeddings, we can use the encode_graph method.

We store the feature embeddings into the varm slots of AnnData objects, also with name "X_glue".

We now save the AnnData objects with cell and feature embeddings, as well as the guidance graph containing only highly-variable features.

For regulatory inference using the GLUE embeddings, please refer to stage 3.

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (python):
```python
from itertools import chain

import anndata as ad
import itertools
import networkx as nx
import pandas as pd
import scanpy as sc
import scglue
import seaborn as sns
from matplotlib import rcParams
```

Example 2 (unknown):
```unknown
scglue.plot.set_publication_params()
rcParams["figure.figsize"] = (4, 4)
```

Example 3 (unknown):
```unknown
rna = ad.read_h5ad("rna-pp.h5ad")
atac = ad.read_h5ad("atac-pp.h5ad")
guidance = nx.read_graphml("guidance.graphml.gz")
```

Example 4 (unknown):
```unknown
use_highly_variable
```

Example 5 (unknown):
```unknown
scglue.models.configure_dataset(
    rna, "NB", use_highly_variable=True,
    use_layer="counts", use_rep="X_pca"
)
```

Example 6 (unknown):
```unknown
scglue.models.configure_dataset(
    atac, "NB", use_highly_variable=True,
    use_rep="X_lsi"
)
```

Example 7 (unknown):
```unknown
use_cell_type
```

Example 8 (unknown):
```unknown
guidance_hvf = guidance.subgraph(chain(
    rna.var.query("highly_variable").index,
    atac.var.query("highly_variable").index
)).copy()
```

Example 9 (unknown):
```unknown
glue = scglue.models.fit_SCGLUE(
    {"rna": rna, "atac": atac}, guidance_hvf,
    fit_kws={"directory": "glue"}
)
```

Example 10 (unknown):
```unknown
[INFO] fit_SCGLUE: Pretraining SCGLUE model...
[INFO] autodevice: Using GPU 0 as computation device.
[INFO] check_graph: Checking variable coverage...
[INFO] check_graph: Checking edge attributes...
[INFO] check_graph: Checking self-loops...
[INFO] check_graph: Checking graph symmetry...
[INFO] SCGLUEModel: Setting `graph_batch_size` = 27025
[INFO] SCGLUEModel: Setting `max_epochs` = 186
[INFO] SCGLUEModel: Setting `patience` = 16
[INFO] SCGLUEModel: Setting `reduce_lr_patience` = 8
[INFO] SCGLUETrainer: Using training directory: "glue/pretrain"
[INFO] SCGLUETrainer: [Epoch 10] train={'g_nll': 0.451, 'g_kl': 0.004, 'g_elbo': 0.456, 'x_rna_nll': 0.165, 'x_rna_kl': 0.006, 'x_rna_elbo': 0.171, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.041, 'dsc_loss': 0.692, 'vae_loss': 0.23, 'gen_loss': 0.196}, val={'g_nll': 0.45, 'g_kl': 0.004, 'g_elbo': 0.454, 'x_rna_nll': 0.166, 'x_rna_kl': 0.006, 'x_rna_elbo': 0.172, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.694, 'vae_loss': 0.23, 'gen_loss': 0.195}, 6.1s elapsed
[INFO] SCGLUETrainer: [Epoch 20] train={'g_nll': 0.432, 'g_kl': 0.004, 'g_elbo': 0.436, 'x_rna_nll': 0.163, 'x_rna_kl': 0.006, 'x_rna_elbo': 0.17, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.693, 'vae_loss': 0.227, 'gen_loss': 0.192}, val={'g_nll': 0.432, 'g_kl': 0.004, 'g_elbo': 0.436, 'x_rna_nll': 0.163, 'x_rna_kl': 0.006, 'x_rna_elbo': 0.169, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.695, 'vae_loss': 0.227, 'gen_loss': 0.192}, 6.1s elapsed
[INFO] SCGLUETrainer: [Epoch 30] train={'g_nll': 0.424, 'g_kl': 0.004, 'g_elbo': 0.428, 'x_rna_nll': 0.162, 'x_rna_kl': 0.006, 'x_rna_elbo': 0.168, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.693, 'vae_loss': 0.225, 'gen_loss': 0.19}, val={'g_nll': 0.424, 'g_kl': 0.004, 'g_elbo': 0.427, 'x_rna_nll': 0.165, 'x_rna_kl': 0.006, 'x_rna_elbo': 0.171, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.694, 'vae_loss': 0.228, 'gen_loss': 0.193}, 6.4s elapsed
Epoch 00034: reducing learning rate of group 0 to 2.0000e-04.
Epoch 00034: reducing learning rate of group 0 to 2.0000e-04.
[INFO] LRScheduler: Learning rate reduction: step 1
[INFO] SCGLUETrainer: [Epoch 40] train={'g_nll': 0.42, 'g_kl': 0.004, 'g_elbo': 0.424, 'x_rna_nll': 0.161, 'x_rna_kl': 0.006, 'x_rna_elbo': 0.167, 'x_atac_nll': 0.039, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.693, 'vae_loss': 0.224, 'gen_loss': 0.189}, val={'g_nll': 0.42, 'g_kl': 0.004, 'g_elbo': 0.423, 'x_rna_nll': 0.163, 'x_rna_kl': 0.006, 'x_rna_elbo': 0.169, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.693, 'vae_loss': 0.226, 'gen_loss': 0.191}, 5.7s elapsed
Epoch 00045: reducing learning rate of group 0 to 2.0000e-05.
Epoch 00045: reducing learning rate of group 0 to 2.0000e-05.
[INFO] LRScheduler: Learning rate reduction: step 2
[INFO] SCGLUETrainer: [Epoch 50] train={'g_nll': 0.42, 'g_kl': 0.004, 'g_elbo': 0.424, 'x_rna_nll': 0.161, 'x_rna_kl': 0.006, 'x_rna_elbo': 0.167, 'x_atac_nll': 0.039, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.693, 'vae_loss': 0.223, 'gen_loss': 0.189}, val={'g_nll': 0.421, 'g_kl': 0.004, 'g_elbo': 0.424, 'x_rna_nll': 0.161, 'x_rna_kl': 0.006, 'x_rna_elbo': 0.167, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.693, 'vae_loss': 0.224, 'gen_loss': 0.189}, 5.9s elapsed
```

Example 11 (unknown):
```unknown
2022-08-10 11:15:59,205 ignite.handlers.early_stopping.EarlyStopping INFO: EarlyStopping: Stop training
```

Example 12 (unknown):
```unknown
[INFO] EarlyStopping: Restoring checkpoint "52"...
[INFO] fit_SCGLUE: Estimating balancing weight...
[INFO] estimate_balancing_weight: Clustering cells...
[INFO] estimate_balancing_weight: Matching clusters...
[INFO] estimate_balancing_weight: Matching array shape = (16, 18)...
[INFO] estimate_balancing_weight: Estimating balancing weight...
[INFO] fit_SCGLUE: Fine-tuning SCGLUE model...
[INFO] check_graph: Checking variable coverage...
[INFO] check_graph: Checking edge attributes...
[INFO] check_graph: Checking self-loops...
[INFO] check_graph: Checking graph symmetry...
[INFO] SCGLUEModel: Setting `graph_batch_size` = 27025
[INFO] SCGLUEModel: Setting `align_burnin` = 31
[INFO] SCGLUEModel: Setting `max_epochs` = 186
[INFO] SCGLUEModel: Setting `patience` = 16
[INFO] SCGLUEModel: Setting `reduce_lr_patience` = 8
[INFO] SCGLUETrainer: Using training directory: "glue/fine-tune"
[INFO] SCGLUETrainer: [Epoch 10] train={'g_nll': 0.418, 'g_kl': 0.004, 'g_elbo': 0.421, 'x_rna_nll': 0.161, 'x_rna_kl': 0.006, 'x_rna_elbo': 0.167, 'x_atac_nll': 0.039, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.691, 'vae_loss': 0.223, 'gen_loss': 0.189}, val={'g_nll': 0.416, 'g_kl': 0.004, 'g_elbo': 0.42, 'x_rna_nll': 0.167, 'x_rna_kl': 0.006, 'x_rna_elbo': 0.173, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.68, 'vae_loss': 0.229, 'gen_loss': 0.195}, 7.0s elapsed
[INFO] SCGLUETrainer: [Epoch 20] train={'g_nll': 0.415, 'g_kl': 0.004, 'g_elbo': 0.418, 'x_rna_nll': 0.161, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.166, 'x_atac_nll': 0.039, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.694, 'vae_loss': 0.223, 'gen_loss': 0.188}, val={'g_nll': 0.415, 'g_kl': 0.003, 'g_elbo': 0.418, 'x_rna_nll': 0.168, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.174, 'x_atac_nll': 0.039, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.684, 'vae_loss': 0.23, 'gen_loss': 0.196}, 8.3s elapsed
[INFO] SCGLUETrainer: [Epoch 30] train={'g_nll': 0.413, 'g_kl': 0.003, 'g_elbo': 0.416, 'x_rna_nll': 0.16, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.166, 'x_atac_nll': 0.039, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.694, 'vae_loss': 0.222, 'gen_loss': 0.187}, val={'g_nll': 0.412, 'g_kl': 0.003, 'g_elbo': 0.416, 'x_rna_nll': 0.168, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.173, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.675, 'vae_loss': 0.23, 'gen_loss': 0.196}, 8.4s elapsed
[INFO] SCGLUETrainer: [Epoch 40] train={'g_nll': 0.411, 'g_kl': 0.003, 'g_elbo': 0.415, 'x_rna_nll': 0.161, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.166, 'x_atac_nll': 0.039, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.039, 'dsc_loss': 0.692, 'vae_loss': 0.222, 'gen_loss': 0.188}, val={'g_nll': 0.411, 'g_kl': 0.003, 'g_elbo': 0.414, 'x_rna_nll': 0.167, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.172, 'x_atac_nll': 0.039, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.675, 'vae_loss': 0.229, 'gen_loss': 0.195}, 6.6s elapsed
[INFO] SCGLUETrainer: [Epoch 50] train={'g_nll': 0.411, 'g_kl': 0.003, 'g_elbo': 0.414, 'x_rna_nll': 0.16, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.165, 'x_atac_nll': 0.039, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.039, 'dsc_loss': 0.692, 'vae_loss': 0.221, 'gen_loss': 0.187}, val={'g_nll': 0.411, 'g_kl': 0.003, 'g_elbo': 0.414, 'x_rna_nll': 0.166, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.171, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.695, 'vae_loss': 0.227, 'gen_loss': 0.193}, 5.7s elapsed
[INFO] SCGLUETrainer: [Epoch 60] train={'g_nll': 0.41, 'g_kl': 0.003, 'g_elbo': 0.414, 'x_rna_nll': 0.16, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.166, 'x_atac_nll': 0.039, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.694, 'vae_loss': 0.222, 'gen_loss': 0.187}, val={'g_nll': 0.411, 'g_kl': 0.003, 'g_elbo': 0.414, 'x_rna_nll': 0.166, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.171, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.687, 'vae_loss': 0.227, 'gen_loss': 0.193}, 8.1s elapsed
Epoch 00065: reducing learning rate of group 0 to 2.0000e-04.
Epoch 00065: reducing learning rate of group 0 to 2.0000e-04.
[INFO] LRScheduler: Learning rate reduction: step 1
[INFO] SCGLUETrainer: [Epoch 70] train={'g_nll': 0.409, 'g_kl': 0.003, 'g_elbo': 0.413, 'x_rna_nll': 0.159, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.165, 'x_atac_nll': 0.039, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.039, 'dsc_loss': 0.693, 'vae_loss': 0.22, 'gen_loss': 0.186}, val={'g_nll': 0.41, 'g_kl': 0.003, 'g_elbo': 0.413, 'x_rna_nll': 0.165, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.17, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.679, 'vae_loss': 0.227, 'gen_loss': 0.193}, 7.5s elapsed
Epoch 00074: reducing learning rate of group 0 to 2.0000e-05.
Epoch 00074: reducing learning rate of group 0 to 2.0000e-05.
[INFO] LRScheduler: Learning rate reduction: step 2
[INFO] SCGLUETrainer: [Epoch 80] train={'g_nll': 0.409, 'g_kl': 0.003, 'g_elbo': 0.413, 'x_rna_nll': 0.16, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.165, 'x_atac_nll': 0.039, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.695, 'vae_loss': 0.221, 'gen_loss': 0.187}, val={'g_nll': 0.41, 'g_kl': 0.003, 'g_elbo': 0.413, 'x_rna_nll': 0.166, 'x_rna_kl': 0.005, 'x_rna_elbo': 0.171, 'x_atac_nll': 0.04, 'x_atac_kl': 0.0, 'x_atac_elbo': 0.04, 'dsc_loss': 0.682, 'vae_loss': 0.228, 'gen_loss': 0.193}, 8.0s elapsed
Epoch 00083: reducing learning rate of group 0 to 2.0000e-06.
Epoch 00083: reducing learning rate of group 0 to 2.0000e-06.
[INFO] LRScheduler: Learning rate reduction: step 3
```

Example 13 (unknown):
```unknown
2022-08-10 11:28:49,337 ignite.handlers.early_stopping.EarlyStopping INFO: EarlyStopping: Stop training
```

Example 14 (unknown):
```unknown
[INFO] EarlyStopping: Restoring checkpoint "84"...
```

Example 15 (unknown):
```unknown
tensorboard --logdir=glue
```

Example 16 (unknown):
```unknown
glue.save("glue.dill")
# glue = scglue.models.load_model("glue.dill")
```

Example 17 (unknown):
```unknown
dx = scglue.models.integration_consistency(
    glue, {"rna": rna, "atac": atac}, guidance_hvf
)
dx
```

Example 18 (unknown):
```unknown
[INFO] integration_consistency: Using layer "counts" for modality "rna"
[INFO] integration_consistency: Selecting aggregation "sum" for modality "rna"
[INFO] integration_consistency: Selecting aggregation "sum" for modality "atac"
[INFO] integration_consistency: Selecting log-norm preprocessing for modality "rna"
[INFO] integration_consistency: Selecting log-norm preprocessing for modality "atac"
[INFO] get_metacells: Clustering metacells...
[INFO] get_metacells: Aggregating metacells...
[INFO] metacell_corr: Computing correlation on 10 common metacells...
[INFO] get_metacells: Clustering metacells...
[INFO] get_metacells: Aggregating metacells...
[INFO] metacell_corr: Computing correlation on 20 common metacells...
[INFO] get_metacells: Clustering metacells...
[INFO] get_metacells: Aggregating metacells...
[INFO] metacell_corr: Computing correlation on 50 common metacells...
[INFO] get_metacells: Clustering metacells...
[INFO] get_metacells: Aggregating metacells...
[INFO] metacell_corr: Computing correlation on 100 common metacells...
[INFO] get_metacells: Clustering metacells...
[INFO] get_metacells: Aggregating metacells...
[INFO] metacell_corr: Computing correlation on 200 common metacells...
```

Example 19 (python):
```python
_ = sns.lineplot(x="n_meta", y="consistency", data=dx).axhline(y=0.05, c="darkred", ls="--")
```

Example 20 (unknown):
```unknown
rna.obsm["X_glue"] = glue.encode_data("rna", rna)
atac.obsm["X_glue"] = glue.encode_data("atac", atac)
```

Example 21 (unknown):
```unknown
combined = ad.concat([rna, atac])
```

Example 22 (python):
```python
sc.pp.neighbors(combined, use_rep="X_glue", metric="cosine")
sc.tl.umap(combined)
sc.pl.umap(combined, color=["cell_type", "domain"], wspace=0.65)
```

Example 23 (python):
```python
feature_embeddings = glue.encode_graph(guidance_hvf)
feature_embeddings = pd.DataFrame(feature_embeddings, index=glue.vertices)
feature_embeddings.iloc[:5, :5]
```

Example 24 (unknown):
```unknown
rna.varm["X_glue"] = feature_embeddings.reindex(rna.var_names).to_numpy()
atac.varm["X_glue"] = feature_embeddings.reindex(atac.var_names).to_numpy()
```

Example 25 (unknown):
```unknown
rna.write("rna-emb.h5ad", compression="gzip")
atac.write("atac-emb.h5ad", compression="gzip")
nx.write_graphml(guidance_hvf, "guidance-hvf.graphml.gz")
```

---

## scglue.utils.ConfigManager — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.utils.ConfigManager.html

**Contents:**
- scglue.utils.ConfigManager

Global configurations

ALLOW_TRAINING_INTERRUPTION

Allow interruption before model training converges.

Key in adata.uns for storing dataset configurations.

ARRAY_SHUFFLE_NUM_WORKERS

Number of background workers for array data shuffling.

Path to bedtools executable.

CHECKPOINT_SAVE_INTERVAL

Automatically save checkpoints every n epochs.

CHECKPOINT_SAVE_NUMBERS

Maximal number of checkpoints to preserve at any point.

Whether computation should use only CPUs.

CuDNN computation mode, should be one of {"repeatability", "performance"}.

DATALOADER_FETCHES_PER_BATCH

Number of fetches per batch in data loader (read-only).

DATALOADER_FETCHES_PER_WORKER

Number of fetches per worker per batch to use in data loader.

DATALOADER_NUM_WORKERS

Number of worker processes to use in data loader.

DATALOADER_PIN_MEMORY

Whether to use pin memory in data loader.

FORCE_TERMINATE_WORKER_PATIENCE

Seconds to wait before force terminating unresponsive workers.

GRAPH_SHUFFLE_NUM_WORKERS

Number of background workers for graph data shuffling.

A list of GPUs that should not be used when selecting computation device.

Print loss values every n epochs.

TENSORBOARD_FLUSH_SECS

Flush tensorboard logs to file every n seconds.

Prefix of temporary files and directories created.

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
ALLOW_TRAINING_INTERRUPTION
```

Example 2 (unknown):
```unknown
ANNDATA_KEY
```

Example 3 (unknown):
```unknown
ARRAY_SHUFFLE_NUM_WORKERS
```

Example 4 (unknown):
```unknown
BEDTOOLS_PATH
```

Example 5 (unknown):
```unknown
CHECKPOINT_SAVE_INTERVAL
```

Example 6 (unknown):
```unknown
CHECKPOINT_SAVE_NUMBERS
```

Example 7 (unknown):
```unknown
DATALOADER_FETCHES_PER_BATCH
```

Example 8 (unknown):
```unknown
DATALOADER_FETCHES_PER_WORKER
```

Example 9 (unknown):
```unknown
DATALOADER_NUM_WORKERS
```

Example 10 (unknown):
```unknown
DATALOADER_PIN_MEMORY
```

Example 11 (unknown):
```unknown
FORCE_TERMINATE_WORKER_PATIENCE
```

Example 12 (unknown):
```unknown
GRAPH_SHUFFLE_NUM_WORKERS
```

Example 13 (unknown):
```unknown
MASKED_GPUS
```

Example 14 (unknown):
```unknown
PRINT_LOSS_INTERVAL
```

Example 15 (unknown):
```unknown
TENSORBOARD_FLUSH_SECS
```

---

## Credits — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/credits.html

**Contents:**
- Credits

The GLUE icon was modified from glue vector created by brgfx - www.freepik.com.

© Copyright Gao Lab, 2025.

---

## scglue.plot — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.plot.html

**Contents:**
- scglue.plot

Plot a precision-recall curve

Make a sankey diagram

set_publication_params

Set publication-level figure parameters

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
set_publication_params
```

---

## scglue.genomics — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.genomics.html

**Contents:**
- scglue.genomics

anchored_guidance_graph

Build guidance graph anchored on one particular dataset

build_tf_target_network

Build TF-target regulatory network using SCENIC approach

cis_regulatory_ranking

Generate cis-regulatory ranking between genes and transcription factors

Distance-based power decay weight, computed as \(w = {\left( \frac {d + 1000} {1000} \right)} ^ {-0.75}\)

Trim version suffix from Ensembl ID

generate_prot_guidance_graph

Generate the guidance graph based on CITE-seq datasets.

Get chromosome length information from fasta index file

Compute distance and relative position between two bed intervals

Read pruned TF-target GRN as generated by pyscenic ctx

Regulatory inference based on feature embeddings

rna_anchored_guidance_graph

Build guidance graph anchored on RNA genes

rna_anchored_prior_graph

Deprecated, please use rna_anchored_guidance_graph() instead

Construct a window graph between two sets of genomic features, where features pairs within a window size are connected.

Export regulatory graph into a links file

Write cis-regulatory ranking to a SCENIC-compatible feather file

BED format data frame

GTF format data frame

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
anchored_guidance_graph
```

Example 2 (unknown):
```unknown
build_tf_target_network
```

Example 3 (unknown):
```unknown
cis_regulatory_ranking
```

Example 4 (unknown):
```unknown
dist_power_decay
```

Example 5 (unknown):
```unknown
ens_trim_version
```

Example 6 (unknown):
```unknown
generate_prot_guidance_graph
```

Example 7 (unknown):
```unknown
get_chr_len_from_fai
```

Example 8 (unknown):
```unknown
interval_dist
```

Example 9 (unknown):
```unknown
read_ctx_grn
```

Example 10 (unknown):
```unknown
pyscenic ctx
```

Example 11 (unknown):
```unknown
regulatory_inference
```

Example 12 (unknown):
```unknown
rna_anchored_guidance_graph
```

Example 13 (unknown):
```unknown
rna_anchored_prior_graph
```

Example 14 (unknown):
```unknown
rna_anchored_guidance_graph()
```

Example 15 (unknown):
```unknown
window_graph
```

Example 16 (unknown):
```unknown
write_links
```

Example 17 (unknown):
```unknown
write_scenic_feather
```

---

## scglue.models.dx — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.dx.html

**Contents:**
- scglue.models.dx

integration_consistency

Integration consistency score, defined as the consistency between aligned-space meta-cell correlation and the guidance graph

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
integration_consistency
```

---

## scglue.models.prob — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.prob.html

**Contents:**
- scglue.models.prob

Probability distributions

Stable beta distribution parameterized by mean and concentration

Stable beta-binomial distribution parameterized by mean and concentration

A "sham" distribution that outputs negative MSE on log_prob

A "sham" distribution that outputs negative RMSE on log_prob

Zero-inflated log-normal distribution with subsetting support

Zero-inflated normal distribution with subsetting support

Zero-inflated negative binomial distribution

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
BetaBinomial
```

---

## scglue — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.html

**Contents:**
- scglue

GLUE (Graph-Linked Unified Embedding)

Auxiliary functions for anndata.AnnData objects that are not covered in scanpy.

Graph-related functions

Performance evaluation metrics

Type hint definitions

Miscellaneous utilities

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
scglue.check
```

Example 2 (unknown):
```unknown
scglue.data
```

Example 3 (unknown):
```unknown
anndata.AnnData
```

Example 4 (unknown):
```unknown
scglue.genomics
```

Example 5 (unknown):
```unknown
scglue.graph
```

Example 6 (unknown):
```unknown
scglue.metrics
```

Example 7 (unknown):
```unknown
scglue.models
```

Example 8 (unknown):
```unknown
scglue.plot
```

Example 9 (unknown):
```unknown
scglue.typehint
```

Example 10 (unknown):
```unknown
scglue.utils
```

---

## scglue.genomics.rna_anchored_guidance_graph — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.genomics.rna_anchored_guidance_graph.html

**Contents:**
- scglue.genomics.rna_anchored_guidance_graph

Build guidance graph anchored on RNA genes

rna (AnnData) – Anchor RNA dataset

*others (AnnData) – Other datasets

gene_region (str) – Defines the genomic region of genes, must be one of {"gene_body", "promoter", "combined"}.

promoter_len (int) – Defines the length of gene promoters (bp upstream of TSS)

extend_range (int) – Maximal extend distance beyond gene regions

extend_fn (typing.Callable[[int], float]) – Distance-decreasing weight function for the extended regions (by default dist_power_decay())

signs (typing.Optional[typing.List[int]]) – Sign of edges between RNA genes and features in each *others dataset, must have the same length as *others. Signs must be one of {-1, 1}. By default, all edges have positive signs of 1.

propagate_highly_variable (bool) – Whether to propagate highly variable genes to other datasets, datasets in *others would be modified in place.

corrupt_rate (float) – CAUTION: DO NOT USE, only for evaluation purpose

random_state (typing.Union[RandomState, int, None]) – CAUTION: DO NOT USE, only for evaluation purpose

graph – Prior regulatory graph

In this function, features in the same dataset can only connect to anchor genes via the same edge sign. For more flexibility, please construct the guidance graph manually.

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
{"gene_body", "promoter", "combined"}
```

Example 2 (unknown):
```unknown
typing.Callable
```

Example 3 (unknown):
```unknown
dist_power_decay()
```

Example 4 (unknown):
```unknown
typing.Optional
```

Example 5 (unknown):
```unknown
typing.List
```

Example 6 (unknown):
```unknown
typing.Union
```

Example 7 (unknown):
```unknown
RandomState
```

Example 8 (unknown):
```unknown
MultiDiGraph
```

---

## scglue.genomics.window_graph — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.genomics.window_graph.html

**Contents:**
- scglue.genomics.window_graph

Construct a window graph between two sets of genomic features, where features pairs within a window size are connected.

left (typing.Union[scglue.genomics.Bed, str]) – First feature set, either a Bed object or path to a bed file

right (typing.Union[scglue.genomics.Bed, str]) – Second feature set, either a Bed object or path to a bed file

window_size (int) – Window size (in bp)

left_sorted (bool) – Whether left is already sorted

right_sorted (bool) – Whether right is already sorted

attr_fn (typing.Optional[typing.Callable[[pybedtools.cbedtools.Interval, pybedtools.cbedtools.Interval, float], typing.Mapping[str, typing.Any]]]) – Function to compute edge attributes for connected features, should accept the following three positional arguments: l: left interval r: right interval d: signed distance between the intervals By default no edge attribute is created.

Function to compute edge attributes for connected features, should accept the following three positional arguments:

d: signed distance between the intervals

By default no edge attribute is created.

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
typing.Union
```

Example 2 (unknown):
```unknown
scglue.genomics.Bed
```

Example 3 (unknown):
```unknown
typing.Union
```

Example 4 (unknown):
```unknown
scglue.genomics.Bed
```

Example 5 (unknown):
```unknown
typing.Optional
```

Example 6 (unknown):
```unknown
typing.Callable
```

Example 7 (unknown):
```unknown
pybedtools.cbedtools.Interval
```

Example 8 (unknown):
```unknown
pybedtools.cbedtools.Interval
```

Example 9 (unknown):
```unknown
typing.Mapping
```

Example 10 (unknown):
```unknown
MultiDiGraph
```

---

## Tutorials — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/tutorials.html

**Contents:**
- Tutorials

An scglue workflow can be divided into the following two stages. We provide separate tutorials for each stage, using the integration of scRNA-seq and scATAC-seq data as an example.

© Copyright Gao Lab, 2025.

---

## scglue.typehint — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.typehint.html

**Contents:**
- scglue.typehint

Type hint definitions

© Copyright Gao Lab, 2025.

---

## Stage 3: Regulatory inference — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/reginf.html

**Contents:**
- Stage 3: Regulatory inference
- Read intermediate results
- Cis-regulatory inference with GLUE feature embeddings
- Visualize the inferred cis-regulatory regions
- Construct TF-gene regulatory network from inferred cis-regulatory regions
  - Draft a coexpression-based network
  - Generate TF cis-regulatory ranking bridged by ATAC peaks
  - Generate TF cis-regulatory ranking with proximal promoters (optional)
  - Prune coexpression network using cis-regulatory ranking
- Visualize the inferred TF-target gene network

In this tutorial, we will show how to conduct regulatory inference using GLUE feature embeddings. We continue with the previous example of scRNA-seq and scATAC-seq data integration.

In this example, the GLUE-based regulatory inference is used to identify significant cis-regulatory regions (ATAC peaks) for each gene. We will also demonstrate how to build TF-target gene regulatory graph based on the GLUE-inferred cis-regulatory regions, using additional information about TF binding sites.

First, read the intermediate results containing cell and feature embeddings from stage 2.

We will be using genomic coordinates a lot in BED format. It is convenient to store the variable names as a “name” column.

Given that the GLUE model was trained on highly-variable features, regulatory inference will also be limited to these features. So, we extract the list of highly-variable features for future convenience.

(Estimated time: negligible)

We first concatenate the feature indices and embeddings of the two modalities.

We would also need to extract a “skeleton” graph on which to conduct regulatory inference. The “skeleton” serves to limit the search space of potential regulatory pairs, which helps reduce false positives caused by spurious correlations.

The regulatory scores are defined as the cosine similarity between feature embeddings. As cosine similarities are symmetric, we only choose one direction between RNA genes and ATAC peaks to avoid repeated computation.

Self-loops are also ignored as self-regulation is not meaningfully modeled with the current model.

Regulatory inference can be conducted by using the scglue.genomics.regulatory_inference function. The function takes feature indices and embeddings as input, together with the skeleton graph generated above.

The resulting object is also a graph, with additional edge attributes:

"score": Regulatory score between genomic features, defined as cosine similair between feature embeddings;

"pval": P-value of the regulatory scores, obtained by comparing with a NULL distribution from shuffled feature embeddings;

"qval": Q-value of the regulatory scores, obtained by FDR correction of the P-values.

Significant regulatory connections can be extracted based on edge attribute (Q-value < 0.05).

(Estimated time: negligible)

The inferred cis-regulatory connections can be visualized using pyGenomeTracks. You can install it via:

Before making the plot, we need to prepare input files for the pygenometracks CLI.

Specifically, we save the ATAC peaks in BED format, and the inferred gene-peak connections in “links” format:

Then prepare a track configuration file like below (see their documentation for more details):

Finally, we can call pygenometracks CLI to visualizing the inferred cis-regulatory connections within a proper genomic range (e.g., an area surrounding the Gad2 gene):

Note that in the tutorials, the guidance graph was constructed using only genomic overlap (see Stage 1), so the inferred regulatory connections are limited to the proximal promoter and gene body regions.

In real-world analyses, it would be beneficial to extend the genomic range (e.g., 150kb around TSS with distance-decaying weight) or incorporate additional information like Hi-C and eQTL (see our case study for an example).

Next, we demonstrate how to further construct TF-gene regulatory graph by combining the GLUE-inferred regulatory regions and TF motif/ChIP-seq information. Specifically, the SCENIC pipeline pipeline is adopted with the following 3 steps:

Generate a coexpression-based draft network using GRNBoost2;

Generate gene-wise TF cis-regulatory ranking by combining cis-regulatory regions and TF motif/ChIP-seq data;

Prune the coexpression-based draft network using the above cis-regulatory ranking with cisTarget.

To install pyscenic, use the following commands:

For human and mouse, the TF motif/ChIP-seq data used in the second step can be downloaded from here:

http://download.gao-lab.org/GLUE/cisreg/JASPAR2022-hg19.bed.gz

http://download.gao-lab.org/GLUE/cisreg/JASPAR2022-hg38.bed.gz

http://download.gao-lab.org/GLUE/cisreg/JASPAR2022-mm9.bed.gz

http://download.gao-lab.org/GLUE/cisreg/JASPAR2022-mm10.bed.gz

http://download.gao-lab.org/GLUE/cisreg/ENCODE-TF-ChIP-hg38.bed.gz

http://download.gao-lab.org/GLUE/cisreg/ENCODE-TF-ChIP-hg19.bed.gz

http://download.gao-lab.org/GLUE/cisreg/ENCODE-TF-ChIP-mm10.bed.gz

http://download.gao-lab.org/GLUE/cisreg/ENCODE-TF-ChIP-mm9.bed.gz

Also see pySCENIC for the original pipeline.

(Estimated time: ~5 min)

First, generate a list of eligible TFs. We use TFs covered in both the scRNA-seq dataset and TF motif/ChIP-seq data.

As ENCODE ChIP-seq covers a very limited number of mouse TFs, we will be using JASPAR motif hits in this tutorial:

Since pySCENIC CLI uses loom files as input, we need to save the scRNA-seq data as a loom file (with only highly-variable genes and TFs). We also need to save the list of TFs as a separate txt file.

Now use the command pyscenic grn to build a coexpression-based draft network.

(Estimated time: ~1 h)

We scan the genome with the scglue.genomics.window_graph function to connect ATAC peaks with TF motif hits based on genomic overlap. This will take some time (~1 hour).

Given the GLUE-inferred gene-peak connections and motif-supported peak-TF connections, the ATAC peaks can serve as a bridge to help deduce gene-TF connections.

Specifically, we can use the function scglue.genomics.cis_regulatory_ranking to combine gene-peak and peak-TF connections into a gene-TF cis-regulatory ranking. Given that each gene can connect to a varying number of ATAC peaks with different lengths, the combined gene-TF connections are not directly comparable. As such, the function compares the observed connections with randomly sampled ones (stratified by peak length) to evaluate their levels of enrichment, which are then used to rank genes for each TF.

(Estimated time: ~1 h)

One potential limitation of the above approach is that genes with no regulatory ATAC peaks identified would be left out. As a supplement, we can also use proximal promoter regions flanking the TSS to generate cis-regulatory ranking, as in the original pySCENIC pipeline.

To do that we scan the genome again with the scglue.genomics.window_graph function to connect TSS flanking regions (-500 to +500bp) with TF motif hits based on genomic overlap. Here the flanking regions will be named after the corresponding genes in the resulting graph.

Similar to the previous section, we use the scglue.genomics.cis_regulatory_ranking function to generate a supplementary cis-regulatory ranking, with the following differences:

The gene-peak connection is replaced with a gene-flank connection, which is just a self-loop graph since each TSS flanking region have the same name as its corresponding gene;

Since each gene has exactly one flanking region with the same length, it is unnecessary to evaluate TF enrichment with stratified random sampling, so we set n_samples=0 to disable the sampling process.

(Estimated time: ~5 min)

For the final step, we will prune the coexpression-based draft network with these cis-regulatory rankings to preserve TF-gene connections with cis-regulatory evidence. To do that, we need to prepare the following files:

One or more feather files containing the cis-regulatory ranking;

A tsv annotation file mapping column names in the ranking files to TF names.

Here we have two separate rankings (ATAC-based and promoter-based) with identical column names. We need to differentiate them by appending their information source.

We can use the scglue.genomics.write_scenic_feather function to save the cis-regulatory rankings as feather files compatible with pySCENIC.

Then use the following format for the annotation file:

We are now ready to prune the coexpression network. This can be achieved using the pySCENIC command pyscenic ctx (here rank_threshold was scaled down according to the number of highly-variable genes):

The resulting network can be read as a networkx graph using the scglue.genomics.read_ctx_grn function:

The above pipeline is also wrapped into a single function scglue.genomics.build_tf_target_network for convenience.

(Estimated time: negligible)

The TF-target gene network can be visualized directly in networkx:

You may also export the graph (e.g., in graphml format) to other softwares like Cytoscape and Gephi for more customization.

Note that the network inferred here is rather limited in size and connectivity. In real-world data analyses, we recommend:

Extending the genomic range (e.g., 150kb around TSS with distance-decaying weight) and incorporate additional information like Hi-C and eQTL (see our case study) when building the guidance graph;

Increase the number of highly-variable genes (e.g., to 4000 or 6000) to incorporate more genes into the analysis.

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (python):
```python
import anndata as ad
import networkx as nx
import numpy as np
import pandas as pd
import scglue
import seaborn as sns
from IPython import display
from matplotlib import rcParams
from networkx.algorithms.bipartite import biadjacency_matrix
from networkx.drawing.nx_agraph import graphviz_layout
```

Example 2 (unknown):
```unknown
scglue.plot.set_publication_params()
rcParams['figure.figsize'] = (4, 4)
```

Example 3 (unknown):
```unknown
rna = ad.read_h5ad("rna-emb.h5ad")
atac = ad.read_h5ad("atac-emb.h5ad")
guidance_hvf = nx.read_graphml("guidance-hvf.graphml.gz")
```

Example 4 (unknown):
```unknown
rna.var["name"] = rna.var_names
atac.var["name"] = atac.var_names
```

Example 5 (unknown):
```unknown
genes = rna.var.query("highly_variable").index
peaks = atac.var.query("highly_variable").index
```

Example 6 (python):
```python
features = pd.Index(np.concatenate([rna.var_names, atac.var_names]))
feature_embeddings = np.concatenate([rna.varm["X_glue"], atac.varm["X_glue"]])
```

Example 7 (unknown):
```unknown
skeleton = guidance_hvf.edge_subgraph(
    e for e, attr in dict(guidance_hvf.edges).items()
    if attr["type"] == "fwd"
).copy()
```

Example 8 (unknown):
```unknown
reginf = scglue.genomics.regulatory_inference(
    features, feature_embeddings,
    skeleton=skeleton, random_state=0
)
```

Example 9 (unknown):
```unknown
gene2peak = reginf.edge_subgraph(
    e for e, attr in dict(reginf.edges).items()
    if attr["qval"] < 0.05
)
```

Example 10 (unknown):
```unknown
conda install -c bioconda pygenometracks
```

Example 11 (unknown):
```unknown
pygenometracks
```

Example 12 (unknown):
```unknown
scglue.genomics.Bed(atac.var).write_bed("peaks.bed", ncols=3)
scglue.genomics.write_links(
    gene2peak,
    scglue.genomics.Bed(rna.var).strand_specific_start_site(),
    scglue.genomics.Bed(atac.var),
    "gene2peak.links", keep_attrs=["score"]
)
```

Example 13 (unknown):
```unknown
%%writefile tracks.ini

[Score]
file = gene2peak.links
title = Score
height = 2
color = YlGnBu
compact_arcs_level = 2
use_middle = True
file_type = links

[ATAC]
file = peaks.bed
title = ATAC
display = collapsed
border_color = none
labels = False
file_type = bed

[Genes]
file = gencode.vM25.chr_patch_hapl_scaff.annotation.gtf.gz
title = Genes
prefered_name = gene_name
height = 4
merge_transcripts = True
labels = True
max_labels = 100
all_labels_inside = True
style = UCSC
file_type = gtf

[x-axis]
fontsize = 12
```

Example 14 (unknown):
```unknown
Writing tracks.ini
```

Example 15 (unknown):
```unknown
pygenometracks
```

Example 16 (unknown):
```unknown
loc = rna.var.loc["Gad2"]
chrom = loc["chrom"]
chromLen = loc["chromEnd"] - loc["chromStart"]
chromStart = loc["chromStart"] - chromLen
chromEnd = loc["chromEnd"] + chromLen
!pyGenomeTracks --tracks tracks.ini \
    --region {chrom}:{chromStart}-{chromEnd} \
    --outFileName tracks.png 2> /dev/null
display.Image("tracks.png")
```

Example 17 (unknown):
```unknown
conda install -c conda-forge pyarrow cytoolz
pip install pyscenic
```

Example 18 (unknown):
```unknown
motif_bed = scglue.genomics.read_bed("JASPAR2022-mm10.bed.gz")
motif_bed.head()
```

Example 19 (python):
```python
tfs = pd.Index(motif_bed["name"]).intersection(rna.var_names)
tfs.size
```

Example 20 (python):
```python
rna[:, np.union1d(genes, tfs)].write_loom("rna.loom")
np.savetxt("tfs.txt", tfs, fmt="%s")
```

Example 21 (unknown):
```unknown
The loom file will lack these fields:
{'X_umap', 'X_pca', 'X_glue', 'PCs'}
Use write_obsm_varm=True to export multi-dimensional annotations
```

Example 22 (unknown):
```unknown
pyscenic grn
```

Example 23 (unknown):
```unknown
!pyscenic grn rna.loom tfs.txt \
    -o draft_grn.csv --seed 0 --num_workers 20 \
    --cell_id_attribute cells --gene_attribute genes
```

Example 24 (python):
```python
2022-08-12 12:30:12,903 - pyscenic.cli.pyscenic - INFO - Loading expression matrix.

2022-08-12 12:30:13,236 - pyscenic.cli.pyscenic - INFO - Inferring regulatory networks.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
Numba: Attempted to fork from a non-main thread, the TBB library may be in an invalid state in the child process.
preparing dask client
parsing input
creating dask graph
20 partitions
computing dask graph
not shutting down client, client was created externally
finished

2022-08-12 12:34:03,906 - pyscenic.cli.pyscenic - INFO - Writing results to file.
```

Example 25 (unknown):
```unknown
peak_bed = scglue.genomics.Bed(atac.var.loc[peaks])
peak2tf = scglue.genomics.window_graph(peak_bed, motif_bed, 0, right_sorted=True)
peak2tf = peak2tf.edge_subgraph(e for e in peak2tf.edges if e[1] in tfs)
```

Example 26 (unknown):
```unknown
gene2tf_rank_glue = scglue.genomics.cis_regulatory_ranking(
    gene2peak, peak2tf, genes, peaks, tfs,
    region_lens=atac.var.loc[peaks, "chromEnd"] - atac.var.loc[peaks, "chromStart"],
    random_state=0
)
gene2tf_rank_glue.iloc[:5, :5]
```

Example 27 (python):
```python
/rd2/user/caozj/GLUE/conda/lib/python3.8/site-packages/scglue/genomics.py:724: FutureWarning: biadjacency_matrix will return a scipy.sparse array instead of a matrix in NetworkX 3.0
  gene2region = biadjacency_matrix(gene2region, genes, regions, dtype=np.int16, weight=None)
/rd2/user/caozj/GLUE/conda/lib/python3.8/site-packages/scglue/genomics.py:725: FutureWarning: biadjacency_matrix will return a scipy.sparse array instead of a matrix in NetworkX 3.0
  region2tf = biadjacency_matrix(region2tf, regions, tfs, dtype=np.int16, weight=None)
```

Example 28 (unknown):
```unknown
flank_bed = scglue.genomics.Bed(rna.var.loc[genes]).strand_specific_start_site().expand(500, 500)
flank2tf = scglue.genomics.window_graph(flank_bed, motif_bed, 0, right_sorted=True)
```

Example 29 (unknown):
```unknown
n_samples=0
```

Example 30 (unknown):
```unknown
gene2flank = nx.Graph([(g, g) for g in genes])
gene2tf_rank_supp = scglue.genomics.cis_regulatory_ranking(
    gene2flank, flank2tf, genes, genes, tfs,
    n_samples=0
)
gene2tf_rank_supp.iloc[:5, :5]
```

Example 31 (python):
```python
/rd2/user/caozj/GLUE/conda/lib/python3.8/site-packages/scglue/genomics.py:724: FutureWarning: biadjacency_matrix will return a scipy.sparse array instead of a matrix in NetworkX 3.0
  gene2region = biadjacency_matrix(gene2region, genes, regions, dtype=np.int16, weight=None)
/rd2/user/caozj/GLUE/conda/lib/python3.8/site-packages/scglue/genomics.py:725: FutureWarning: biadjacency_matrix will return a scipy.sparse array instead of a matrix in NetworkX 3.0
  region2tf = biadjacency_matrix(region2tf, regions, tfs, dtype=np.int16, weight=None)
```

Example 32 (unknown):
```unknown
gene2tf_rank_glue.columns = gene2tf_rank_glue.columns + "_glue"
gene2tf_rank_supp.columns = gene2tf_rank_supp.columns + "_supp"
```

Example 33 (unknown):
```unknown
scglue.genomics.write_scenic_feather(gene2tf_rank_glue, "glue.genes_vs_tracks.rankings.feather")
scglue.genomics.write_scenic_feather(gene2tf_rank_supp, "supp.genes_vs_tracks.rankings.feather")
```

Example 34 (python):
```python
pd.concat([
    pd.DataFrame({
        "#motif_id": tfs + "_glue",
        "gene_name": tfs
    }),
    pd.DataFrame({
        "#motif_id": tfs + "_supp",
        "gene_name": tfs
    })
]).assign(
    motif_similarity_qvalue=0.0,
    orthologous_identity=1.0,
    description="placeholder"
).to_csv("ctx_annotation.tsv", sep="\t", index=False)
```

Example 35 (unknown):
```unknown
pyscenic ctx
```

Example 36 (unknown):
```unknown
rank_threshold
```

Example 37 (unknown):
```unknown
!pyscenic ctx draft_grn.csv \
    glue.genes_vs_tracks.rankings.feather \
    supp.genes_vs_tracks.rankings.feather \
    --annotations_fname ctx_annotation.tsv \
    --expression_mtx_fname rna.loom \
    --output pruned_grn.csv \
    --rank_threshold 500 --min_genes 1 \
    --num_workers 20 \
    --cell_id_attribute cells --gene_attribute genes 2> /dev/null
```

Example 38 (unknown):
```unknown
[########################################] | 100% Completed | 35.40 s
```

Example 39 (unknown):
```unknown
grn = scglue.genomics.read_ctx_grn("pruned_grn.csv")
```

Example 40 (unknown):
```unknown
grn = scglue.genomics.build_tf_target_network(
    rna, atac, gene2peak, genes, peaks, tfs, motif_bed
)
```

Example 41 (unknown):
```unknown
rcParams['figure.figsize'] = (10, 10)
nx.draw(grn, graphviz_layout(grn), with_labels=True)
```

Example 42 (unknown):
```unknown
nx.write_graphml(grn, "pruned_grn.graphml.gz")
```

---

## scglue.models.glue — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.models.glue.html

**Contents:**
- scglue.models.glue

Generic framework of graph-linked unified embedding (GLUE)

Abstract data decoder

Abstract data encoder

Abstract modality discriminator

Base class for GLUE (Graph-Linked Unified Embedding) network

Abstract graph decoder

Abstract graph encoder

Abstract prior distribution

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
DataDecoder
```

Example 2 (unknown):
```unknown
DataEncoder
```

Example 3 (unknown):
```unknown
Discriminator
```

Example 4 (unknown):
```unknown
GLUETrainer
```

Example 5 (unknown):
```unknown
GraphDecoder
```

Example 6 (unknown):
```unknown
GraphEncoder
```

---

## Release notes — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/release.html

**Contents:**
- Release notes
- v0.4.0
- v0.3.2
- v0.3.1
- v0.3.0
- v0.2.3
- v0.2.2
- v0.2.1
- v0.2.0
- v0.1.1

Fixed compatibility with latest version of anndata.

Fixed trainers when “use_cell_type” is used, see this PR.

Allowed CUDA_VISIBLE_DEVICES to override autodevice.

A general anchored guidance graph construction function anchored_guidance_graph.

Add function classify_data to retrieve the cell type classification from compatible models.

Add support for CITE-seq data via NBMixture, see this PR.

Add preliminary support for region-based ATAC-Methyl integration.

Added skip_balance option for fit_SCGLUE`.

Fixed “real_cross” loss in PairedSCGLUETrainer and SCCLUETrainer.

Fixed NaN loss in PairedSCGLUETrainer.

Restored rna_anchored_prior_graph as a deprecated function (to be replaced by rna_anchored_guidance_graph).

New tutorial and functions for regulatory inference (Resolves #15, #41).

New tutorial for training on partially paired data (Resolves #24).

Modularized scglue.models.integration_consistency to allow for non-raw-count input (Resolves #30).

Added documentation translation in Chinese.

Minor improvements and bug fixes

Data frame in obsm no longer triggers an error during model training (Resolves #32).

scglue.data.transfer_labels uses a new strategy with SNN-based estimation of transfer confidence (Resolves #23).

Allow setting custom bedtools path via scglue.config.BEDTOOLS_PATH (Resolves #22).

Minor improvements and bug fixes

Device detection is now more reliable (Resolves #17).

Custom encoders and decoders can now be registered without changing package code (Resolves #14).

Minor improvements and dependency fixes

Added fit_SCGLUE function to simplify model training - Incorporates weighted adversarial alignment by default, with increased robustness on datasets with highly-skewed cell type compositions

Added support for batch effect correction, which can be activated by setting use_batch in configure_dataset

Added a model diagnostics metric “integration consistency score”

Support for training directly on disk-backed AnnData objects, scaling to almost infinite number of cells

Fixed a bug where the graph dataset was not shuffled across epochs

Experimental features:

A partially paired GLUE model for utilizing paired cells whenever available

The CLUE model that won the NeurIPS 2021 competition in multimodal integration is here!

© Copyright Gao Lab, 2025.

---

## scglue.genomics.anchored_guidance_graph — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.genomics.anchored_guidance_graph.html

**Contents:**
- scglue.genomics.anchored_guidance_graph

Build guidance graph anchored on one particular dataset

adata – Anchor dataset

*others (AnnData) – Other datasets

extend_range (int) – Maximal extend distance beyond anchor genomic features

extend_fn (typing.Callable[[int], float]) – Distance-decreasing weight function for the extended regions (by default dist_power_decay())

signs (typing.Optional[typing.List[int]]) – Sign of edges between anchor features and features in each *others dataset, must have the same length as *others. Signs must be one of {-1, 1}. By default, all edges have positive signs of 1.

propagate_highly_variable (bool) – Whether to propagate highly variable genes to other datasets, datasets in *others would be modified in place.

graph – Prior regulatory graph

In this function, features in the same dataset can only connect to anchor genes via the same edge sign. For more flexibility, please construct the guidance graph manually.

© Copyright Gao Lab, 2025.

**Examples:**

Example 1 (unknown):
```unknown
typing.Callable
```

Example 2 (unknown):
```unknown
dist_power_decay()
```

Example 3 (unknown):
```unknown
typing.Optional
```

Example 4 (unknown):
```unknown
typing.List
```

Example 5 (unknown):
```unknown
MultiDiGraph
```

---

## scglue.graph.compose_multigraph — scglue 0.4.1 documentation

**URL:** http://127.0.0.1:9174/en/latest/api/scglue.graph.compose_multigraph.html

**Contents:**
- scglue.graph.compose_multigraph

Compose multi-graph from multiple graphs with no edge collision

graphs (Graph) – An arbitrary number of graphs to be composed from

composed – Composed multi-graph

The resulting multi-graph would be directed if any of the input graphs is directed.

© Copyright Gao Lab, 2025.

---
