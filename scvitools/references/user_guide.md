# Scvitools - User Guide

**Pages:** 32

---

## User guide

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/index.html

**Contents:**
- User guide
- Contents
- User guide#
- scRNA-seq analysis#
- ATAC-seq analysis#
- BS-seq analysis#
- Cytometry analysis#
- Multimodal analysis#
  - CITE-seq#
  - Multiome#

scvi-tools is composed of models that can perform one or many analysis tasks. In the user guide, we provide an overview of each model with emphasis on the math behind the model, how it connects to the code, and how the code connects to analysis.

Dimensionality reduction, removal of unwanted variation, integration across replicates, donors, and technologies, differential expression, imputation, normalization of other cell- and sample-level confounding factors

scVI tasks with cell type transfer from reference, seed labeling

scVI tasks with linear decoder

[Svensson et al., 2020]

for assessing gene-specific levels of zero-inflation in scRNA-seq data

[Clivio et al., 2019]

Marker-based automated annotation

[Bernstein et al., 2020]

scVI tasks with contrastive analysis

[Weinberger et al., 2023]

Characterization of sample-level heterogeneity

[Boyeau et al., 2024]

Integrating single-cell RNA-seq datasets with substantial batch effects

[Hrovatin et al., 2023]

Joint representation and visualization of derailed cell states with Decipher

[Nazaret et al., 2024]

Deep generative modeling of transcriptional dynamics for RNA velocity analysis in single cells

[Gayoso et al., 2023]

Dimensionality reduction, removal of unwanted variation, integration across replicates, donors, and technologies, differential expression, imputation, normalization of other cell- and sample-level confounding factors

[Ashuach et al., 2022]

Representation learning on scATAC-seq data, integration of data across several samples

[Yuan and Kelley, 2022]

Analyzing scATAC-seq data using quantitative fragment counts

[Martens et al., 2023]

Anlaysis of single-cell bisulfite data from several sequencing platforms

[Weinberger and Lee, 2023]

MethylVI tasks along with cell type label transfer from reference, seed labeling

[Weinberger and Lee, 2023]

Correct batch effects, perform integration and downstream analysis in cytometry data

[Ingelfinger et al., 2025]

Dimensionality reduction, removal of unwanted variation, integration across replicates, donors, and technologies, differential expression, protein imputation, imputation, normalization of other cell- and sample-level confounding factors

[Gayoso et al., 2021]

A probabilistic generative model for single-cell RNA and CITE-seq protein data that integrates semi-supervised cell type annotations to jointly infer both protein expression and cell states

Integration of paired/unpaired multiome data, missing modality imputation, normalization of other cell- and sample-level confounding factors

[Ashuach et al., 2023]

Multi-resolution deconvolution, cell-type-specific gene expression imputation, comparative analysis

[Andersson et al., 2020]

Imputation of missing spatial genes

Deconvolution, single cell spatial mapping

[Biancalani et al., 2021]

Generative model of single-cell resolved spatial transcriptomics

[Ergen and Yosef, 2025]

Representation of cells and their environments in spatial transcriptomics

A Model class inherits BaseModelClass and is the user-facing object for interacting with a module. The model has a train method that learns the parameters of the module, and also contains methods for users to retrieve information from the module, like the latent representation of cells in a VAE. Conventionally, the post-inference model methods should not store data into the AnnData object, but instead return “standard” Python objects, like numpy arrays or pandas dataframes.

A module is the lower-level object that defines a generative model and inference scheme. A module will either inherit BaseModuleClass or PyroBaseModuleClass. Consequently, a module can either be implemented with PyTorch alone, or Pyro. In the PyTorch only case, the generative process and inference scheme are implemented respectively in the generative and inference methods, while the loss method computes the loss, e.g, ELBO in the case of variational inference.

The training plan is a PyTorch Lightning Module that is initialized with a scvi-tools module object. It configures the optimizers, defines the training step and validation step, and computes metrics to be recorded during training. The training step and validation step are functions that take data, run it through the model and return the loss, which will then be used to optimize the model parameters in the Trainer. Overall, custom training plans can be used to develop complex inference schemes on top of modules.

The Trainer is a lightweight wrapper of the PyTorch Lightning Trainer. It takes as input the training plan, a training data loader, and a validation dataloader. It performs the actual training loop, in which parameters are optimized, as well as the validation loop to monitor metrics. It automatically handles moving data to the correct device (CPU/GPU).

Constructing a high-level model

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
BaseModelClass
```

Example 2 (unknown):
```unknown
BaseModuleClass
```

Example 3 (unknown):
```unknown
PyroBaseModuleClass
```

---

## TotalANVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/totalanvi.html

**Contents:**
- TotalANVI
- Contents
- TotalANVI#
- Preliminaries#
- Generative process#
- Inference#
- Training details#
- Tasks#
  - Cell type label prediction#

This page is under construction.

TotalANVI [1] (Python class TOTALANVI) is a semi-supervised generative model of CITE-seq RNA and protein data. Similar to how scANVI extends scVI, TotalANVI can be treated as an extension of TotalVI that can leverage cell type annotations for a subset of the cells present in the data sets to infer the states of the rest of the cells as well as impute missing proteins expression

The advantages of TotalANVI are:

Comprehensive in capabilities.

Scalable to very large datasets (>1 million cells).

The limitations of TotalANVI include:

Effectively requires a GPU for fast inference.

May not scale to very large number of cell types.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## MrVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/mrvi.html

**Contents:**
- MrVI
- Contents
- MrVI#
- Preliminaries#
- Generative process#
- Inference#
- Tasks#
  - Exploratory analysis#
  - Comparative analysis#
    - Differential expression#

MrVI [1] (Multi-resolution Variational Inference; Python class MRVI) is a deep generative model designed for the analysis of large-scale single-cell transcriptomics data with multi-sample, multi-batch experimental designs.

MrVI conducts both exploratory analyses (locally dividing samples into groups based on molecular properties) and comparative analyses (comparing pre-defined groups of samples in terms of differential expression and differential abundance) at single-cell resolution. It can capture nonlinear and cell-type specific variation of sample-level covariates on gene expression.

MrVI Quick Start Tutorial

MrVI takes as input a scRNA-seq gene expression matrix \(X\) with \(N\) cells and \(G\) genes. Additionally, it requires specification, for each cell \(n\):

a sample-level target covariate \(s_n\), that typically corresponds to the sample ID, which defines which sample entities will be compared in exploratory and comparative analyses.

nuisance covariates \(b_n\) (e.g. sequencing run, processing day).

Optionally, MrVI can also take as input - Cell-type labels for guided integration across samples, via a mixture of Gaussians prior where each mixture component serves as the mode of a cell type. - Additional sample-level covariates of interest \(c_s\) for each sample \(s\) (e.g. disease status, age, treatment) for comparative analysis.

MrVI posits a two-level hierarchical model (Figure 1):

A cell-level latent variable \(u_n\) capturing cell state in a batch-corrected manner: \(u_n \sim \mathrm{MixtureOfGaussians}(\mu_1, ..., \mu_K, \Sigma_1, ..., \Sigma_K, \pi_1, ..., \pi_K)\)

A cell-level latent variable \(z_n\) capturing both cell state and effects of sample \(s_n\): \(z_n | u_n \sim \mathcal{N}(u_n, I_L)\)

The normalized gene expression levels \(h_n\) are generated from \(z_n\) as: \(h_n = \mathrm{softmax}(A_{zh} \times [z_n + g_\theta(z_n, b_n)] + \gamma_{zh})\)

Finally the gene expression counts are generated as: \(x_{ng} | h_{ng} \sim \mathrm{NegativeBinomial}(l_n h_{ng}, r_{ng})\)

Here \(l_n\) is the library size of cell \(n\), \(r_{ng}\) is the gene-specific inverse dispersion, \(A_{zh}\) is a linear matrix of dimension \(G \times L\), \(\gamma_{zh}\) is a bias vector of dimension \(G\), and \(\theta\) are neural network parameters. \(u_n\) captures broad cell states invariant to sample and batch, while \(z_n\) augments \(u_n\) with sample-specific effects while correcting for nuisance covariate effects. Gene expression is obtained from \(z_n\) using multi-head attention mechanisms to flexibly model batch and sample effects.

MrVI graphical model. Shaded nodes represent observed data, unshaded nodes represent latent variables.#

The latent variables, along with their description are summarized in the following table:

Code variable (if different)

\(u_n \in \mathbb{R}^L\)

“sample-unaware” representation of a cell, invariant to both sample and nuisance covariates.

\(z_n \in \mathbb{R}^L\)

“sample-aware” representation of a cell, invariant to nuisance covariates.

\(h_n \in \mathbb{R}^G\)

Cell-specific normalized gene expression.

\(l_n \in \mathbb{R}^+\)

\(r_{ng} \in \mathbb{R}^+\)

Gene and cell-specific inverse dispersion.

\(\mu_1, ..., \mu_K \in \mathbb{R}^L\)

Mixture of Gaussians means for prior on $u_n$.

\(\Sigma_1, ..., \Sigma_K \in \mathbb{R}^{L \times L}\)

Mixture of Gaussians covariance matrices for prior on $u_n$.

\(\pi_1, ..., \pi_K \in \mathbb{R}^+\)

Mixture of Gaussians weights for prior on $u_n$.

MrVI uses variational inference to approximate the posterior of \(u_n\) and \(z_n\). The variational distributions are:

\(q_{\phi}(u_n | x_n) := \mathcal{N}(\mu_{\phi}(x_n), \sigma^2_{\phi}(x_n)I)\)

\(z_n := u_n + f_{\phi}(u_n, s_n)\)

Here \(\mu_{\phi}, \sigma^2_{\phi}\) are encoder neural networks and \(f_{\phi}\) is a deterministic mapping based on multi-head attention between \(u_n\) and a learned embedding for sample \(s_n\).

MrVI enables unsupervised local sample stratification via the construction of cell-specific sample-sample distance matrices, for every cell \(n\):

For each cell state \(u_n\), compute counterfactual cell states \(z^{(s)}_n\) for all possible samples \(s\).

Compute cell-specific sample-sample distance matrices \(D^{(n)}\) based on the Euclidean distance between all pairs of \(z^{(s)}_n\).

Cluster cells based on their \(D^{(n)}\) to find cell populations with distinct sample stratifications.

Average \(D^{(n)}\) within each cell cluster and hierarchically cluster samples This automatically reveals distinct sample stratifications that are specific to particular cell subsets.

MrVI also enables supervised comparative analysis to detect cell-type specific DE and DA between sample groups.

At a high level, the DE procedure regresses, within each cell \(n\), counterfactual cell states \(z^{(s)}_n\) on sample-level covariates \(c_s\) of interest for analysis as \(z^{(s)}_n = \beta_n c_s + \beta_0 + \epsilon_n\). For instance, if \(c_s\) is a binary covariate, then \(\beta_n\) will capture the shift (in \(z\)-space) induced by samples for which \(c_s = 1\) compared to samples for which \(c_s = 0\). This procedure, repeated for all cells, allows several downstream analyses. First, comparing the norm of \(\beta_n\) (using \(\chi^2\) statistics) across cells can identify cell-states that vary the most for a given covariate, or conversely, identify sample covariates that strongly associate with specific cell states. Second, by decoding the linear approximation of \(z^{(s)}_n\) for different covariate vectors that we would like to compare, we can compute associated log fold-changes to identify DE genes at the cell level.

To compare two sets of samples, MrVI computes the log-ratio between the aggregated posteriors of the two groups, \(A_1 \subset [[1, S]]\) and \(A_2 \subset [[1, S]]\), where \(S\) is the total number of samples. In particular, the aggregated posterior for any sample \(s\) is defined as \(q_s := \frac{1}{|s|} \sum_{n, s_n=s} q^{u}_{n}\), where \(q_n\) is the posterior of cell \(n\) in \(u\)-space. This aggregated posterior \(q_s\) characterizes the distribution of all cells in sample \(s\). To characterize the distribution of cells in a group of samples \(A\), we can consider the mixture of aggregated posteriors \(q_s\) for all \(s \in A\), corresponding to \(q_A := \frac{1}{|A|} \sum_{s \in A} q_s\). In particular, cell states \(u\) that are abundant in a sample group \(A\) will have a high probability mass in \(q_A\), while rare states will have low probability mass. More generally, we can consider the log-ratio of aggregated posteriors between two groups of samples \(A_1\) and \(A_2\) as a measure of differential abundance: \(r = \log \frac{q_{A_1}}{q_{A_2}}\). We can evaluate these log-ratios for all cell states \(u\) to identify DA cell-state regions. In particular, large positive (resp. negative) values of \(r\) indicate that cell states are more abundant in \(A_1\) (resp. \(A_2\)).

Pierre Boyeau, Justin Hong, Adam Gayoso, Martin Kim, Jose L McFaline-Figueroa, Michael Jordan, Elham Azizi, Can Ergen, Nir Yosef (2024), Deep generative modeling of sample-level heterogeneity in single-cell genomics, bioRxiv.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
u_prior_means
```

Example 2 (unknown):
```unknown
u_prior_scales
```

Example 3 (unknown):
```unknown
u_prior_logits
```

---

## Solo

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/solo.html

**Contents:**
- Solo
- Contents
- Solo#
- Overview#
  - Doublet simulation#
  - Classifier training#

Solo [1] (Python class SOLO) posits a flexible generative model of scRNA-seq count data that can subsequently be used for many common downstream tasks.

The advantages of Solo are:

Can perform doublet detection on pre-trained SCVI models

Scalable to very large datasets (>1 million cells).

The limitations of Solo include:

For an analysis seeking to only do doublet detection, Solo will be slower than other methods.

Solo starts with a trained SCVI instance. First Solo, simulates doublets using the original data and second Solo trains a classifer on the model latent space.

A simulated doublet \(d_n\) is generated via the following process:

where \(x_{1}\) and \(x_{2}\) are drawn i.i.d from the empirical data distribution \(p_{\textrm{data}}(x)\) over single-cell transcriptomes (count data).

The number of doublets to generate is controlled by the doublet_ratio parameter of from_scvi_model().

After doublet simulation, the doublets are encoded through the scVI encoder, which outputs latent representations \(z'_{1:D}\) if there are \(D\) doublets.

These vectors are assigned a label of 1, while the latent representations of the original data \(z_{1:N}\) are assigned a label of 0. A simple multilayer perceptron classifier (scvi.module.Classifier) is trained and the doublet score for each originally observed cell is the doublet probability according to this classifier.

Nicholas J. Bernstein, , Nicole L. Fong, Irene Lam, Margaret A. Roy, David G. Hendrickson, and David R. Kelley (2020), Solo: doublet identification in single-cell RNA-Seq via semi-supervised deep learning, Cell Systems.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
doublet_ratio
```

Example 2 (unknown):
```unknown
from_scvi_model()
```

Example 3 (unknown):
```unknown
scvi.module.Classifier
```

---

## VeloVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/velovi.html

**Contents:**
- VeloVI
- VeloVI#

This page is under construction.

VeloVI (Python class VELOVI) is a …

The advantages of VeloVI are:

The limitations of VeloVI include:

Variational inference for RNA velocity with VeloVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## scANVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/scanvi.html

**Contents:**
- scANVI
- Contents
- scANVI#
- Preliminaries#
- Generative process#
- Inference#
  - Training details#
- Tasks#
  - Prediction#

scANVI [1] (single-cell ANnotation using Variational Inference; Python class SCANVI) is a semi-supervised model for single-cell transcriptomics data. In a sense, it can be seen as a scVI extension that can leverage the cell type knowledge for a subset of the cells present in the data sets to infer the states of the rest of the cells. For this reason, scANVI can help annotate a data set of unlabelled cells from manually annotated atlases, e.g., Tabula Sapiens [2].

The advantages of scANVI are:

Comprehensive in capabilities.

Scalable to very large datasets (>1 million cells).

The limitations of scANVI include:

Effectively requires a GPU for fast inference.

Latent space is not interpretable, unlike that of a linear method.

May not scale to very large number of cell types.

Atlas-level integration of lung data

Reference mapping with SCVI-Tools

scANVI takes as input a scRNA-seq gene expression matrix \(X\) with \(N\) cells and \(G\) genes, as well as a vector \(\mathbf{c}\) containing the partially observed cell type annotations. Let \(C\) be the number of observed cell types in the data. Additionally, a design matrix \(S\) containing \(p\) observed covariates, such as day, donor, etc, is an optional input. While \(S\) can include both categorical covariates and continuous covariates, in the following, we assume it contains only one categorical covariate with \(K\) categories, which represents the common case of having multiple batches of data.

scANVI extends the scVI model by making use of observed cell types \(c_n\) following a graphical model inspired by works on semi-supervised VAEs [3].

We assume no knowledge over the distribution of cell types in the data (i.e., uniform probabilities for categorical distribution on \(c_n\)). This modeling choice helps ensure a proper handling of rare cell types in the data. We assume that the within-cell-type characterization of the cell follows a Normal distribution, s.t. \(u_n \sim \mathcal{N}(0, I_d)\). The distribution over the random vector \(z_n\) contains learnable parameters in the form of the neural networks \(f_z^\mu\), \(f_z^\sigma\). Qualitatively, \(z_n\) characterizes each cell cellular state as a continuous, low-dimensional random variable, and has the same interpretation as in the scVI model. However, the prior for this variable takes into account the partial cell-type information to better structure the latent space.

The rest of the model closely follows scVI. In particular, it represents the library size as a random variable, and gene expression likelihoods as negative binomial distributions parameterized by functions of \(z_n, \ell_n\), condition to the batch assignments \(s_n\).

scANVI graphical model for the ZINB likelihood model. Note that this graphical model contains more latent variables than the presentation above. Marginalization of these latent variables leads to the ZINB observation model (math shown in publication supplement).#

In addition to the table in scVI, we have the following in scANVI.

Code variable (if different)

\(c_n \in \Delta^{C-1}\)

\(z_n \in \mathbb{R}^{d}\)

\(u_n \in \mathbb{R}^{d}\)

Latent cell-type specific state

scANVI assumes the following factorization for the inference model

We make several observations here. First, each of those variational distributions will be parameterized by neural networks. Second, while \(q_\eta(z_n, x_n)\) and \(q_\eta(u_n \mid c_n, z_n)\) are assumed Gaussian, \(q_\eta(c_n \mid z_n)\) corresponds to a Categorical distribution over cell types. In particular, the variational distribution \(q_\eta(c_n \mid z_n)\) can predict cell types for any cell.

Behind the scenes, scANVI’s classifier uses the mean of a cell’s variational distribution \(q_\eta(z_n \mid x_n)\) for classification.

scANVI optimizes evidence lower bounds (ELBO) on the log evidence. For the sake of clarity, we ignore the library size and batch assignments below. We note that the evidence and hence the ELBO have a different expression for cells with observed and unobserved cell types.

First, assume that we observe both gene expressions \(x_n\) and type assignments \(c_n\). In that case, we bound the log evidence as

We aim to optimize for \(\theta, \eta\) the right-hand side of this equation using stochastic gradient descent. Gradient updates for the generative model parameters \(\theta\) are easy to get. In that case, the gradient of the expectation corresponds to the expectation of the gradients.

However, this is not the case when we differentiate for \(\eta\). The reparameterization trick solves this issue and applies to the (Gaussian) distributions associated with \(q_\eta(z_n \mid x_n) ,q_\eta(u_n \mid z_n, c_n)\). In particular, we can write \(\mathcal{L}_S\) as an expectation under noise distributions independent of \(\eta\). For convenience, we will write expectations of the form \(\mathbb{E}_{\epsilon_v}\) to denote expectation under the variational distribution using the reparameterization trick. We refer the reader to [4] for additional insight on the reparameterization trick.

Things get trickier in the unobserved cell type case. In this setup, the ELBO corresponds to the right-hand side of

Unfortunately, the reparameterization trick does not apply naturally to \(q_\eta(c_n \mid z_n)\). As an alternative, we observe that

In this form, we can differentiate \(\mathcal{L}_u\) with respect to the inference network parameters, as

In other words, we will need to marginalize \(c_n\) out to circumvent the fact that categorical distributions cannot use the reparameterization trick.

Overall, we optimize \(\mathcal{L} = \mathcal{L}_U + \mathcal{L}_S\) to train the model on both labeled and unlabelled data.

scANVI can perform all the same tasks as scVI (see scVI). In addition, scANVI can do the following:

For prediction, scANVI returns \(q_\eta(c_n \mid z_n)\) in the following function:

Xu Chenling, Romain Lopez, Edouard Mehlman, Jeffrey Regier, Michael I. Jordan, Nir Yosef (2021), Probabilistic harmonization and annotation of single‐cell transcriptomics data with deep generative models, Molecular systems biology 17.1.

Tabula Sapiens Consortium (2021), The Tabula Sapiens: a single cell transcriptomic atlas of multiple organs from individual human donors, BioRxiv.

Diederik P. Kingma, Shakir Mohamed, Danilo Jimenez Rezende, and Max Welling (2014), Semi-supervised learning with deep generative models, Advances in neural information processing systems.

Diederik P. Kingma, Max Welling (2013) (2014), Auto-Encoding Variational Bayes, Arxiv.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
>>> adata.obs["scanvi_prediction"] = model.predict()
```

---

## CellAssign

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/cellassign.html

**Contents:**
- CellAssign
- Contents
- CellAssign#
- Preliminaries#
- Generative process#
- Inference#
  - Initialization#
  - E step#
  - M step#
- Tasks#

CellAssign [1] (Python class CellAssign) is a simple yet, efficient approach for annotating scRNA-seq data in the scenario in which cell-type-specific gene markers are known. The method also allows users to control for nuisance covariates like batch or donor. The scvi-tools implementation of CellAssign uses stochastic inference, such that CellAssign will scale to very large datasets.

The advantages of CellAssign are:

Lightweight model that can be fit quickly.

Ability to control for nuisance factors.

The limitations of CellAssign include:

Requirement for a cell types by gene markers binary matrix.

The simple linear model may not handle non-linear batch effects.

Annotation with CellAssign

CellAssign takes as input a scRNA-seq gene expression matrix \(X\) with \(N\) cells and \(G\) genes along with a cell-type marker matrix \(\rho\) which is a binary matrix of \(G\) genes by \(C\) cell types denoting if a gene is a marker of a particular cell type. A size factor \(s\) for each cell may also be provided as input, otherwise it is computed empirically as the total unique molecular identifier count of a cell. Additionally, a design matrix \(D\) containing \(p\) observed covariates, such as day, donor, etc, is an optional input.

CellAssign uses a negative binomial mixture model to make cell-type predictions. The cell-type proportion is drawn from a Dirichlet distribution,

with \(\alpha = 0.01\).

CellAssign then posits that the observed gene expression counts \(x_{ng}\) for cell \(n\) and gene \(g\) are generated by the following process:

Notably, the logarithm of the mean of the negative binomial for cell \(n\), gene \(g\), given that it belongs to cell type \(c\) (Equation \(\ref{a}\)) is computed as the sum of (1) the base expression of a gene \(g\), \(\beta_{g0}\), (2) a cell-type-specific overexpression term for a gene, \(\delta_{gc}\), (3) an offset for the size factor, \(\log s_n\), and (4) a linear combination of covariates in the design matrix (weighted by coefficients \(\beta_{gi}\)). A cell-specific discrete latent variable, \(z_n\), represents the cell-type assignment for cell \(n\).

Furthermore, the inverse dispersion of the negative binomial, \(\tilde{\phi}_{ngc}\) (Equation \(\ref{b}\)) is computed with a sum of radial basis functions of the mean centered on \(v_i\) with parameters \(a_i\) and \(b\). In total, there are \(B\) centers \(v_1, v_2, ..., v_{10}\) that are set a priori to be equally spaced between 0 and the maximum count value of \(X\). Additionally, as in the original implementation we used \(B=10\). The parameters \(a_i\) and \(b\) are further described below.

CellAssign uses expectation maximization (EM) to optimize its parameters and provides a cell-type prediction for each cell.

CellAssign initializes parameters as follows: \(\delta_{gc}\) is initialized with a \(\textrm{LogNormal}(0, 1)\) draw, \(\bar{\delta}\) is initialized to 0, \(\sigma^2\) is initialized to 1, \(\pi_i\) is initialized to \(1/C\), \(\beta_{gi}\) is initialized with a \(\mathcal{N}(0, 1)\) draw, and the inverse dispersion parameter \(\log a_i\) is initialized to 0. Additionally, \(b\) is fixed a priori to be

where \(v_1\) and \(v_2\) are the first and second center determined as stated previously.

The E step consists of computing the expected joint log likelihood with respect to the conditional posterior, \(p(z_n \mid x_n, \delta, \beta, a, \pi)\), for each cell. This conditional posterior is computed in closed form as

which is normalized over all \(c\). The expected joint log likelihood over all \(N\) cells is then computed as

Herein lies the major difference between the scvi-tools implementation and the original CellAssign implementation. Notably, in scvi-tools we compute this expected joint log likelihood using a mini-batch of 1,024 cells, using the fact that

for a minibatch of \(M<N\) cells, where \(\tau\) is a function describing a permutation of the data indices \({1, 2, ..., N}\).

The parameters of the expected joint log likelihood (\(\pi, \delta, \beta, a, \bar{\delta}, \sigma^2\)) are optimized as in the original implementation [2], using the Adam optimizer [3], except that now an optimization step corresponds to data from one minibatch. Following the original implementation, we also clamped \(\delta > 2\). We also added early stopping with respect to the log likelihood of a held-out validation set.

The primary task of CellAssign is to predict cell types for each cell. This is accomplished by:

where predictions stores \(\gamma_{nc}\) for each cell \(n\) and cell type \(c\).

The logic implementing CellAssign can be found in scvi.external.cellassign.CellAssignModule. The implementation uses the same variable names as the math.

The core logic is implemented in scvi.external.cellassign.CellAssignModule.generative(). In this method, the E step is taken and the log likelihood \(\log p(X \mid \beta, a, \bar{\delta}, \sigma^2, z_n=c)\) is computed for all cell types.

In scvi.external.cellassign.CellAssignModule.loss() the full expected log likelihood is computed, as well as the penalities corresponding to the priors on \(\pi\) and \(\delta\).

CellAssign uses the standard TrainingPlan.

Allen W. Zhang, Ciara O’Flanagan, Elizabeth A. Chavez, Jamie LP Lim, Nicholas Ceglia, Andrew McPherson, Matt Wiens et al. (2019), Probabilistic cell-type assignment of single-cell RNA-seq for tumor microenvironment profiling, Nature Methods.

CellAssign original implementation. GitHub. Irrationone/cellassign

Kingma, Diederik P., and Jimmy Ba. “Adam: A method for stochastic optimization.” arXiv preprint arXiv:1412.6980 (2014).

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
>>> model = CellAssign(adata, marker_gene_matrix, size_factor_key='size_factor')
>>> model.train()
>>> predictions = model.predict(adata)
```

Example 2 (unknown):
```unknown
predictions
```

Example 3 (unknown):
```unknown
scvi.external.cellassign.CellAssignModule
```

Example 4 (unknown):
```unknown
scvi.external.cellassign.CellAssignModule.generative()
```

---

## DestVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/destvi.html

**Contents:**
- DestVI
- Contents
- DestVI#
- Preliminaries#
- Generative process#
  - scLVM#
  - stLVM#
- Inference#
  - scLVM#
  - stLVM#

DestVI [1] (Deconvolution of Spatial Transcriptomics profiles using Variational Inference) posits a conditional generative model of spatial transcriptomics down to the sub-cell-type variation level which can be used to explore the spatial organization of a tissue and understanding gene expression variation between tissues and conditions.

The advantages of DestVI are:

Can stratify cells into discrete cell types and model continuous sub-cell-type variation.

Scalable to very large datasets (>1 million cells).

The limitations of DestVI include:

Effectively requires a GPU for fast inference.

Multi-resolution deconvolution of spatial transcriptomics

DestVI requires training two models, the scLVM (single-cell latent variable model) and the stLVM (spatial transcriptomic latent variable model). The scLVM takes in as input a scRNA-seq gene expression matrix of UMI counts \(X\) with \(N\) cells and \(G\) genes, along with a vector of cell type labels \(\vec{c}\). Subsequently, the stLVM takes in the trained scLVM, along a spatial gene expression matrix \(Y\) with \(S\) spots and \(G\) genes. Optionally, the user can specify the number of components used for the mixture model underlying the empirical prior.

For cell \(n\), the scLVM assumes observed discrete cell type labels \(c_n\) and models continuous covariates \(\gamma_n\) of dimension \(d\) to explain variation in gene expression within a cell type. The scLVM posits that the observed UMI counts for cell \(n\) are generated by the following process:

where \(l_n\) is the library size, \(f\) is a two-layer neural network which outputs a \(G\) dimensional vector, and \(p_g\) is the rate parameter of the negative binomial distribution for a given gene \(g\).

We are using the standard rate-shape parametrization of the negative binomial here, rather than the mean-dispersion parametrization used in scVI. This is to take advantage of the additive property of negative binomial distributions sharing the same shape parameter. In this case, the rate parameter for the negative binomial modeling the expression counts for a given gene and spot is equivalent to the sum of the rate parameters for each contributing cell.

This generative process is also summarized in the following graphical model:

scLVM graphical model.#

The latent variables for the scLVM, along with their description are summarized in the following table:

Code variable (if different)

\(\gamma_n \in \mathbb{R}^d\)

Low-dimensional representation of sub-cell-type covariates.

\(p_g \in (0, \infty)\)

Rate parameter for the negative binomial distribution.

For the stLVM, we also model the expression counts with a \(\mathrm{NegativeBinomial}\). However, for spatial data, we assume that each spot \(s\) has expression \(x_s\) composed of a bulk of cell types, with cell type abundance, \(\beta_{sc}\), for each cell type \(c\). We assume that for a given spot \(s\) and gene \(g\), the observation is generated as a function of the latent variables \((c, \gamma_s^c)\) by the following process:

where \(l_s\) is the library size and \(\alpha_g\) is a correction term for difference in experimental assays. Like the scLVM, \(f\) is a decoder neural network, and \(p_g\) is the rate parameter for the negative binomial distribution.

To avoid the latent variable \(\gamma_s^c\) from incorporating variation attributed to experimental assay differences, we assign an empirical prior informed by the scLVM and the corresponding cells of the same cell type in the scRNA-seq dataset. To compute this function, we subcluster the latent space of the scLVM for each cell type to K cell type specific clusters. For each cluster we compute an empirical mean and variance. Above, \(\{u_{kc}\}_{k=1}^K\) designates the set of cell type specific subclusters from cell type \(c\) in the scRNA-seq dataset, and \(q_\Phi\) designates the empirical normal distribution from the computed cluster mean and variance. The loss is weighted by the probability of a random cell from this cell type to be in the respective cluster in the scRNA-seq dataset (mixture probability, \(m_{kc}\)). In literature, the prior is referred to as a VampPrior (“variational aggregated mixture of posteriors” prior) [2]. More can be read on this prior in the DestVI paper.

Lastly, an additional latent variable, \(\eta_g\), is incorporated into the aggregated cell expression profile as a dummy cell type to represent gene specific noise. The dummy cell type’s expression profile is distributed as \(\epsilon_g := \mathrm{Softplus}(\eta_g)\) where \(\eta_g \sim \mathrm{Normal}(0, 1)\). Like the other cell types, there is an associated cell type abundance parameter \(\beta_{sc}\) associated with \(\eta\). We suspect each spot to only contain a fraction of the different cell types. To increase sparsity of the cell type proportions, the stLVM supports L1 regularization on the cell types proportions \(\beta_{sc}\). By default this loss is not used.

This generative process is also summarized in the following graphical model:

stLVM graphical model.#

The latent variables for the stLVM, along with their description are summarized in the following table:

Code variable (if different)

\(\beta_{sc} \in (0, \infty)\)

Spot-specific cell type abundance.

\(\gamma_s^c \in (-\infty, \infty)\)

Low-dimensional representation of sub-cell-type covariates for a given spot and cell type.

\(\eta_g \in (0, \infty)\)

\(\alpha_g \in (0, \infty)\)

Correction term for technological differences.

\(p_g \in (0,\infty)\)

Rate parameter for the negative binomial distribution.

DestVI uses variational inference and specifically auto-encoding variational bayes (see Variational Inference) to learn both the model parameters (the neural network params, rate params, etc.) and an approximate posterior distribution for the scLVM. Like scvi.model.SCVI, the underlying class used as the encoder for DestVI is Encoder.

For the stLVM, DestVI infers point estimates for latent variables \(\gamma^c, \alpha, \beta\) using a penalized likelihood method. Beyond vanilla MAP inference, to regularize \(\alpha\) a variance penalty is applied across all genes. Additionally, rather than having just \(C\) parameters per spot to denote the estimated cell type abundances per spot, the stLVM has \(dC\) parameters per spot as well to account for the latent space learned by the scLVM.

The loss is defined as:

where \(\mathrm{Var}(\alpha)\) refers to the empirical variance of the parameters alpha across all genes. We used this as a practical form of regularization (a similar regularizer is used in the ZINB-WaVE model [3]).

\(\lambda_{\beta}\) (l1_reg in code), \(\lambda_{\eta}\) (eta_reg in code) and \(\lambda_{\alpha}\) (beta_reg in code) are hyperparameters used to scale the loss term. Increasing \(\lambda_{\beta}\) leads to increased sparsity of cell type proportions. Increasing \(\lambda_{\alpha}\) leads to less model flexibility for technical variation between single cell and spatial sequencing dataset. Increasing \(\lambda_{\eta}\) leads to more genes being explained by the dummy cell type (we recommend to not change the default value). To avoid overfitting, DestVI amortizes inference using a neural network to parametrize the latent variables. Via the amortization parameter of scvi.module.MRDeconv, the user can specify which of \(\beta\) and \(\gamma^c\) will be parametrized by the neural network.

Once the model is trained, one can retrieve the estimated cell type proportions in each spot using the method:

These proportions are computed by normalizing across all learned cell type abundances, \(\beta_{sc}\), for a given spot \(s\). I.e. the estimated proportion of cell type \(c\) for spot \(s\) is \(\frac{\beta_{sc}}{\sum_c \beta_{sc}}\).

Subsequently for a given cell type, users can plot a heatmap of the cell type proportions spatially using scanpy with:

Users can retrieve the values of \(\gamma\), the latent variables corresponding to the modeled cell-type-specific continuous covariates with:

Assuming the user has identified key gene modules that vary within a cell type of interest, they can impute the spatial pattern of the cell-type-specific gene expression with:

To perform differential expression across samples, one can apply a frequentist test by taking samples from the parameters of the generative distribution predicted for each spot in question.

To explore the results of the output of the stLVM, we published a utilities function covering functions for automatic thresholding of cell type proportions, a spatial PCA analysis to find main axis of variation in spatial gene expression and the described frequentist test for differential expression. Further information can be found on destvi_utils

Romain Lopez, Baoguo Li, Hadas Keren-Shaul, Pierre Boyeau, Merav Kedmi, David Pilzer, Adam Jelinski, Ido Yofe, Eyal David, Allon Wagner, Can Ergen, Yoseph Addadi, Ofra Golani, Franca Ronchese, Michael I Jordan, Ido Amit, Nir Yosef (2022). DestVI identifies continuums of cell types in spatial transcriptomics data. Nature Biotechnology (in press)

Jakub Tomczak, Max Welling (2018),VAE with a VampPrior, Proceedings of Machine Learning Research

Davide Risso, Fanny Perraudeau, Svetlana Gribkova, Sandrine Dudoit, Jean-Philippe Vert (2018). A general and flexible method for signal extraction from single-cell RNA-seq data, [Nature Communications] (https://www.nature.com/articles/s41467-017-02554-5)

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
scvi.model.SCVI
```

Example 2 (unknown):
```unknown
amortization
```

Example 3 (unknown):
```unknown
scvi.module.MRDeconv
```

Example 4 (unknown):
```unknown
>>> proportions = st_model.get_proportions()
>>> st_adata.obsm["proportions"] = proportions
```

---

## MethylVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/methylvi.html

**Contents:**
- MethylVI
- Contents
- MethylVI#
- Preliminaries#
- Generative process#
- Inference#
- Tasks#
  - Dimensionality reduction#
  - Transfer learning#
  - Estimation of methylation levels#

methylVI [1] (Python class METHYLVI) is a generative model of scBS-seq data that can subsequently be used for many common downstream tasks.

The advantages of methylVI are:

Comprehensive in capabilities.

Scalable to very large datasets (>1 million cells).

The limitations of methylVI include:

Effectively requires a GPU for fast inference.

Latent space is not interpretable, unlike that of a linear method.

Integrating single-cell methylation data from different scBS-seq experiments with methylVI

MethylVI takes as input scBS-seq count matrices representing methylation measurements aggregated over pre-defined regions of interest (e.g. gene bodies, known regulatory regions, etc.). Depending on the system being investigated, such measurements may be separated based on methylation context (e.g. CpG methylation versus non-CpG methylation).

For each context, methylVI accepts two count matrices as input \(Y^{C}_{mc}\) and \(Y^{C}_{cov}\). Here \(C\) refers to an arbitrary methylation context, and each of these matrices has data from \(N\) cells and \(M\) genomic regions. Each entry in \(Y_{cov}\) represents the total number of cytosines profiled at a given region in a cell, while the entries in \(Y_{mc}\) denote the number of methylated cytosines in a region for a cell. Additionally, a vector of categorical covariates \(S\), representing batch, donor, etc, is an optional input to the model.

MethylVI posits that the observed number of methylated cytosines in context \(C\) for cell \(i\) in region \(j\), \(y^{C}_{ij}\), is generated by the following process:

In brief, we assume that detection of an individual cytosine \(k\) within region \(j\) for cell \(i\) as methylated can be modeled as a Bernoulli random variable. The parameters of these Bernoulli distributions are assumed to be similar for all cytosines \(k\) within region \(j\), which we model as draws from a Beta distribution with parameters that depend on a cell-specific latent variable \(z_i\) that captures underlying methylation state as well as a batch covariate \(s_i\). The outcomes of these Bernoulli draws are then summed to obtain our number of methylated cytosines within the given region.

The above hierarchical process can be expressed more compactly as:

For each methylation context \(C\), the MethylVI generative process uses a single neural network:

which estimates regions’ the methylation levels.

The latent variables, along with their description are summarized in the following table:

Code variable (if different)

\(z_i \in \mathbb{R}^d\)

Low-dimensional representation capturing the state of a cell

\(\mu_i \in \left(0,1\right)^{M}\)

Per-region methylation level estimates

\(\gamma_i \in \left(0,1\right)\)

Region-wise dispersion factor

MethylVI uses variational inference, specifically auto-encoding variational Bayes (see Variational Inference) to learn both the model parameters (the neural network params, dispersion parameters, etc.) and an approximate posterior distribution. In particular, we approximate the true posterior distribution with a mean-field variational distribution \(q_{\phi}(z_i \mid y_i, n_i, s_i)\) chosen to be Gaussian with a diagonal covariance matrix. Here \(y_i\) (\(n_i\)) is used as a shorthand to denote the concatenation of the numbers of methylated (total) cytosines for each region in all contexts, and \(\phi\) denotes a set of learned weights used to infer the parameters of our approximate posterior.

Here we provide an overview of some of the tasks that MethylVI can perform. Please see scvi.external.METHYLVI for the full API reference.

For dimensionality reduction, the mean of the approximate posterior \(q_\phi(z_i \mid y_i, n_i)\) is returned by default. This is achieved using the method:

Users may also return samples from this distribution, as opposed to the mean, by passing the argument give_mean=False. The latent representation can be used to create a nearest neighbor graph with scanpy with:

A MethylVI model can be pre-trained on reference data and updated with query data using load_query_data(), which then facilitates transfer of metadata like cell type annotations. See the Transfer learning guide for more information.

In get_normalized_methylation() MethylVI returns the expected value of \(\mu_i\) under the approximate posterior. For one cell \(i\), this can be written as:

As the expectation can be expensive to compute, by default, MethylVI uses the mean of \(z_i\) as a point estimate, but this behaviour can be changed by setting use_z_mean=False argument.

Differential methylation analysis is achieved with differential_methylation(). MethylVI tests differences in methylation levels \(\mu^{C}_{i} = f_{\theta^{C}}\left(z_{i}, s_i)\right)\).

Ethan Weinberger and Su-In Lee (2021), A deep generative model of single-cell methylomic data, OpenReview.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
scvi.external.METHYLVI
```

Example 2 (unknown):
```unknown
>>> adata.obsm["X_methylvi"] = model.get_latent_representation()
```

Example 3 (unknown):
```unknown
give_mean=False
```

Example 4 (unknown):
```unknown
>>> import scanpy as sc
>>> sc.pp.neighbors(adata, use_rep="X_methylvi")
>>> adata.obsp["distances"]
```

---

## scVIVA

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/scviva.html

**Contents:**
- scVIVA
- Contents
- scVIVA#
- Preliminaries#
- Descriptive model#
- Inference#
- Tasks#
  - Dimensionality reduction#
  - Estimation of normalized expression#
  - Differential Expression (DE)#

scVIVA (Python class SCVIVA) is a generative model of single-cell resolved spatial transcriptomics that can subsequently be used for many common downstream tasks.

The advantages of scVIVA are:

Provides a probabilistic low-dimensional representation of the state of each cell that is corrected for batch effects and captures its gene expression profile and its environment.

Enables differential expression analysis across niches while accounting for wrong assignment of molecules to cells.

Scalable to very large datasets (>1 million cells).

The limitations of scVIVA include:

Effectively requires a GPU for fast inference.

Latent space is not interpretable, unlike that of a linear method.

Assumes single cells are observed and does not work with low resolution ST like Visium or Slide-Seq.

scVIVA for representing cells and their environment in spatial transcriptomics

scVIVA takes as input spatially-resolved scRNA data. In addition to the gene expression matrix \({X}\) with \(N\) cells and \(G\) genes, it requires for each cell \(n\):

the spatial coordinates of the cell \(y_n\)

the cell type assignment (possibly coarse) \(c_n \in \{1, ..., T\}\)

the batch assignment \(s_n\).

As preprocessing, we take the \(K\) nearest neighbors of a cell to define its niche using the Euclidean distance in physical space. We characterize the niche by its cell-type composition and gene expression. We denote by \({\alpha_n}\) the \(T\)-dimensional vector of cell type proportions among the \(K\) nearest neighbors of the cell \(n\). Its values are in the probability simplex. The niche gene expression is defined as the average expression of each cell type present in the niche. In practice, we leverage gene expression embeddings (PCA, scVI or similar) and characterize a cell type expression profile as the local average embedding of cells of the same type. The average embeddings are stored in the matrix \({\eta_n} \in \mathbb{R}^{T \times D}\), where \(D\) is the embedding dimension.

We propose a latent variable model aiming to capture both gene expression heterogeneity and spatial variation resulting from the micro-environment. We assume these two sources of variability are both captured by a \(P\)-dimensional latent variable (\(P \ll G\)):

We assume that the observed counts for cell \(n\) and gene \(g\), \(x_{ng}\), are generated from the following process:

where \(\rho_n\) is the normalized gene expression, \(\ell_n\) is the library size of cell \(n\) and \(\theta_g\) is the dispersion parameter for gene \(g\). See scVI for more details. The cell-type proportions of the cell’s \(K\) nearest neighbors are obtained as

Last, we assume that the neighboring cells’ average expression profiles are obtained as

where \(t=1,...,T\). \(w\), \(\omega\) and \(\nu\) are neural network parameters.

We want to maximize the evidence of the data, which can be decomposed as:

scVIVA uses variational inference, specifically auto-encoding variational Bayes (see Variational Inference) to learn both the model parameters (the neural network parameters, dispersion parameters, etc.) and an approximate posterior distribution.

Here we provide an overview of some of the tasks that scVIVA can perform. Please see scvi.external.SCVIVA for the full API reference.

For dimensionality reduction, the mean of the approximate posterior \(q_\phi(z \mid x)\) is returned by default. This is achieved using the method:

\(\phi\) is a set of parameters corresponding to inference neural networks (encoders). Users may also return samples from this distribution, as opposed to the mean, by passing the argument give_mean=False.

In get_normalized_expression() scVIVA returns the expected true expression value of \(\rho_n\) under the approximate posterior. For one cell \(n\), this can be written as:

Differential expression analysis is achieved with differential_expression(). We leverage the lvm-DE method (see Differential Expression) and adapt it to spatial data by taking into account cell neighborhood expression in a bid to discard false positives due to contamination. Considering two groups of cells \(\textit{C1}\) and \(\textit{C2}\) corresponding to different spatial contexts (for instance, astrocytes in two brain regions), the goal is to determine which genes have different expression levels between the two groups. When setting niche_mode="true", we compute the group spatial neighborhoods \(\textit{N1}\) and \(\textit{N2}\), which are the spatial nearest neighbors of a different type than the cells in \(\textit{C1}\), and \(\textit{C2}\) respectively.

To determine the upregulated genes of \(\textit{C1 vs C2}\), we compute DE between \(\{\textit{C1, C2}\}\), \(\{\textit{N1, C2}\}\) and \(\{\textit{C1, N1}\}\): using lvm-DE, we test differences in expression levels \(\rho_{n}\) to compute Log-Fold Changes (LFC). The significantly upregulated genes for \(\textit{C1, N1}\) define a set of local cell type markers, denoted \(\mathcal{S}_1\). Conversely, if a gene is both higher expressed in \(\textit{N1}\) compared to \(\textit{C1}\) and \(\textit{C1}\) compared to \(\textit{C2}\), it is likely that the increased expression in \(\textit{C1}\) is spurious. We argue that the probability of a gene being a \(\textit{local marker}\) could be a relevant score to filter spurious genes. To compute this score, we considered the upregulation of a gene in one group relative to the upregulation in its neighborhood: a local marker \(g\) should verify

which means that the signal comes from cells in \(\textit{C1}\) rather than their neighbors \(\textit{N1}\). We select genes for which \(\mathit{LFC_{C1~vs~C2}} > 0\) and use the genes \(\mathcal{S}_1\) as truely differentially expressed. We also define \(\mathcal{N}_1 = \{g|\mathit{LFC^{~g}_{C1~vs~C2}} > 0,~g \notin \mathcal{S}_1 \}\). We train a Gaussian process classifier on \(\mathbf{X} = [LFC_{C1~vs~C2}~,~LFC_{N1~vs~C2}]\) to classify between the \(\textit{local markers}\) \(\mathcal{S}_1\) and the \(\textit{neighborhood genes}\) \(\mathcal{N}_1\). Once fitted, the classifier returns a local marker probability \(p_g=\mathit{p}(g \in \mathcal{S}_1 | \mathbf{X})\) for each gene \(g\), that we can compare to a given threshold \(\tau\) to filter the neighborhood genes.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
scvi.external.SCVIVA
```

Example 2 (unknown):
```unknown
>>> adata.obsm["X_scVIVA"] = model.get_latent_representation()
```

Example 3 (unknown):
```unknown
give_mean=False
```

Example 4 (unknown):
```unknown
get_normalized_expression()
```

---

## Amortized LDA

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/amortizedlda.html

**Contents:**
- Amortized LDA
- Contents
- Amortized LDA#
- Preliminaries#
- Generative process#
- Inference#
- Tasks#
  - Topic-based dimensionality reduction#
  - Feautre module discovery#

LDA [1] (Latent Dirichlet Allocation) posits a generative model where a set of latent topics generates collections of elements. In the case of single-cell RNA sequencing, we can think of these topics as gene modules and each cell as a collection of UMI counts. Other features that can be ascribed to these topics include surface proteins and accessible chromatin regions, all of which have discrete count values. This implementation (Python class AmortizedLDA) of LDA amortizes the cost of performing variational inference for each cell by training a common encoder. Note: this is not an exact implementation of the model described in the original LDA paper.

The advantages of amortized LDA are:

Can learn underlying topics without a reference.

Scalable to very large datasets (>1 million cells).

The limitations of amortized LDA include:

Optimal selection of the number of topics is unclear.

Amortization gap in optimizing variational parameters.

Topic Modeling with Amortized LDA

Amortized LDA takes as input a cell-by-feature matrix \(X\) with \(C\) cells and \(F\) features. Because the LDA model assumes the input is ordered, we refer to this format as the bag-of-words (BoW) representation of the feature counts. Additionally, the number of topics to model must be manually set by the user prior to fitting the model.

Amortized LDA posits that the \(N\) observed feature counts for cell \(c\) are treated as ordered. For all \(n \in [N]\) feature counts for cell \(c \in [C]\), the observed feature counts \(x_{cn}\) are produced according to the following generative process:

where \(\eta\) denotes the prior on the Dirichlet distribution for the topic feature distribution \(\beta\), and \(\alpha\) denotes the prior on the Dirichlet distribution for the cell topic distribution \(\theta_c\). In order to compute reparametrization gradients stably, we approximate the Dirichlet distribution with a logistic-Normal distribution, followed by a softmax operation. Specifically, we use the Laplace approximation which has a diagonal covariance matrix [2]:

for Dirichlet parameter \(\alpha \in \mathbb{R}^K\) where \(K\) denotes the number of topics.

The latent variables, along with their description are summarized in the following table:

Code variable (if different)

\(\alpha \in (0, \infty)^K\)

Parameter for the Dirichlet prior on the cell topic distribution, \(\theta_c\). Approximated by a logistic-Normal distribution.

\(\eta \in (0, \infty)^K\)

Parameter for the Dirichlet prior on the topic feature distribution, \(\beta_k\). Approximated by a logistic-Normal distribution.

\(\theta_c \in \Delta^{K-1}\)

Cell topic distribution for a given cell \(c\).

\(\beta_k \in \Delta^{F-1}\)

Topic feature distribution for a given topic \(k\).

Amortized LDA uses variational inference and specifically auto-encoding variational bayes (see Variational Inference) to learn both the model parameters (the neural network params, topic feature distributions, etc.) and an approximate posterior distribution. Like scvi.model.SCVI, the underlying class used as the encoder for Amortized LDA is Encoder.

Users can retrieve the estimated topic proportions in each cell with the following code:

Due to the logistic-Normal distribution not having an analytic solution to the mean, we compute a Monte Carlo estimate of the expectation. The number of samples used for the estimate can be configured with the argument n_samples.

Additionally, once can estimate topic proportions on held-out data by passing in an AnnData object with the same format as the dataset used to train the model:

If the learned topics generalize well to other datasets, this can serve as a dimensionality reduction method to the learned topic latent space.

Once the model has been fitted, one can retrieve the estimated feature-by-topic distribution:

Like the get_latent_representation() method, this returns a Monte Carlo estimate of the logistic-Normal expectation. Similarly, we can configure the number of samples with n_samples.

David M. Blei, Andrew Y. Ng, Michael I. Jordan (2003), Latent Dirichlet Allocation, Journal of Machine Learning Research.

Akash Srivastava, Charles Sutton (2017), Autoencoding Variational Inference for Topic Models, International Conference on Learning Representations.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
AmortizedLDA
```

Example 2 (unknown):
```unknown
cell_topic_prior
```

Example 3 (unknown):
```unknown
topic_feature_prior
```

Example 4 (unknown):
```unknown
cell_topic_dist
```

---

## Stereoscope

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/stereoscope.html

**Contents:**
- Stereoscope
- Contents
- Stereoscope#
- Preliminaries#
- Generative process#
  - Single-cell reference LVM#
  - Spatial transcriptomics LVM#
- Inference#
  - Single-cell reference LVM#
  - Spatial transcriptomics LVM#

Stereoscope [1] posits a probabilistic model of spatial transcriptomics and an associated method for the deconvoluton of cell type profiles using a single-cell RNA sequencing reference dataset.

The advantages of Stereoscope are:

Can stratify cells into discrete cell types.

Scalable to very large datasets (>1 million cells).

The limitations of Stereoscope include:

Effectively requires a GPU for fast inference.

Stereoscope applied to left ventricule data

Stereoscope requires training two latent variable models (LVMs): one for the single-cell reference dataset and one for the spatial transcriptomics dataset, which incorporates the learned parameters of the single-cell reference LVM. The first LVM takes in as input a scRNA-seq gene expression matrix of UMI counts \(Y\) with \(N\) cells and \(G\) genes, along with a vector of cell type labels \(\vec{z}\). Subsequently, the second LVM takes in the learned parameters of the first LVM, along with a spatial gene expression matrix \(X\) with \(S\) spots and \(G\) genes.

For cell \(c\), the LVM assumes an observed discrete cell type label \(z_c\) and models the UMI count observation for a given gene \(g\) as a negative binomial distribution. This LVM posits that the observed UMI counts for cell \(c\) and gene \(g\) are generated by the following process:

where \(s_c = \sum_{g\in G} y_{gc}\) is the observed library size of the cell, \(r_{gz}\) is the latent rate parameter for the cell type \(z_c\) and gene \(g\), and \(p_g\) is the latent variable representing the success probability for gene \(g\).

We are using the standard rate-shape parametrization of the negative binomial here, rather than the mean-dispersion parametrization used in scVI. This is to take advantage of the additive property of negative binomial distributions sharing the same shape parameter. In this case, the rate parameter for the negative binomial modeling the expression counts for a given gene and spot is equivalent to the sum of the rate parameters for each contributing cell.

This generative process is also summarized in the following graphical model:

single-cell reference LVM graphical model.#

The latent variables for the single-cell reference LVM, along with their description are summarized in the following table:

Code variable (if different)

\(r_{gz} \in (0, \infty)\)

Rate parameter for the negative binomial distribution.

Shape parameter for the negative binomial distribution.

px_o \(:= \log \left( \frac{p_g}{1 - p_g} \right)\)

For the second LVM, we also model the expression counts with a \(\mathrm{NegativeBinomial}\). However, for spatial data, we assume that each spot \(s\) has expression \(x_s\) composed of a bulk of cell types, with cell type abundance, \(v_{sz}\), for each cell type \(z\). We assume that for a given spot \(s\) and gene \(g\), the observation is generated by the following process:

where \(\beta_g\) is a gene-specific correction term for technical differences. The parameters \(r_{gz}\) and \(p_g\) are the learned parameters from the first LVM.

An additional latent variable, \(\eta_g\), is incorporated into the aggregated cell expression profile as a dummy cell type to represent gene specific noise. The dummy cell type’s expression profile is distributed as \(\varepsilon_g := \mathrm{Softplus}(\eta_g)\) where \(\eta_g \sim \mathrm{Normal}(0, 1)\) to avoid the model from incorrectly assigning explanatory power to this term. Like the other cell types, there is an associated cell type abundance parameter \(\gamma_s\) associated with \(\varepsilon\).

This generative process is also summarized in the following graphical model:

spatial transcriptomics LVM graphical model.#

The latent variables for the spatial transcriptomics LVM, along with their description are summarized in the following table:

Code variable (if different)

\(v_{sz} \in (0, \infty)\)

Spot-specific cell type abundance. The code variable v_ind also incorporates the the abundance term, \(\gamma_s\) for the dummy noise cell type, \(\varepsilon\).

\(\eta_g \in (-\infty, \infty)\)

Gene-specific noise. Incorporated into the model as \(\varepsilon_g := \mathrm{Softplus}(\eta_g)\).

\(\beta_g \in (0, \infty)\)

Correction term for technological differences.

\(r_{gz} \in (0, \infty)\)

Rate parameter for the negative binomial distribution shared from the single-cell reference LVM.

Shape parameter for the negative binomial distribution shared from the single-cell reference LVM.

px_o \(:= \log \left( \frac{p_g}{1 - p_g} \right)\)

Stereoscope uses maximum likelihood estimation to estimate the parameters of the first LVM w.r.t. the negative binomial model of UMI observations. This is achieved via stochastic gradient ascent on the likelihood function using the Pytorch framework.

For the spatial transcriptomics LVM, Stereoscope uses MAP inference to estimate the parameters specific to the model. To be exact, the only parameter given a non-uniform prior is \(\eta_g\) which is posited as a gene-specific random effect distributed by a standard Normal prior. Note, the \(r_{gz}\) and \(p_g\) parameters not inferred in this step, but held fixed as the parameters shared by the single-cell reference LVM.

Once the model is trained, one can retrieve the estimated cell type proportions in each spot using the method:

These proportions are computed by normalizing across all learned cell type abundances, \(v_{sz}\), for a given spot \(s\). I.e. the estimated proportion of cell type \(z\) for spot \(s\) is \(\frac{v_{sz}}{\sum_{z'} v_{sz'}}\).

Subsequently for a given cell type, users can plot a heatmap of the cell type proportions spatially using scanpy with:

Alma Andersson, Joseph Bergenstråhle, Michaela Asp, Ludvig Bergenstråhle, Aleksandra Jurek, José Fernández Navarro & Joakim Lundeberg (2020), Single-cell and spatial transcriptomics enables probabilistic inference of cell type topography, Communications Biology.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
>>> proportions = spatial_model.get_proportions()
>>> st_adata.obsm["proportions"] = proportions
```

Example 2 (unknown):
```unknown
>>> import scanpy as sc
>>> sc.p1.embedding(st_adata, basis="location", color="B cells")
```

---

## Decipher

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/decipher.html

**Contents:**
- Decipher
- Decipher#

This page is under construction.

decipher (Python class Decipher) is a …

The advantages of Decipher are:

The limitations of Decipher include:

Decipher Quick Start Tutorial

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## contrastiveVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/contrastivevi.html

**Contents:**
- contrastiveVI
- Contents
- contrastiveVI#
- Overview#

contrastiveVI [1] (contrastive variational inference; Python class ContrastiveVI) is a generative model for the contrastive analysis of scRNA-seq count data that can subsequently be used for many common downstream tasks.

Contrastive analysis requires a target (e.g., treated cells) and a background (e.g., control cells) dataset, and contrastiveVI is designed to isolate the variations enriched in target cells from variations shared with background cells.

Isolating perturbation-induced variations with contrastiveVI

This page is under construction.

Ethan Weinberger, Chris Lin, Su-In Lee (2023), Isolating salient variations of interest in single-cell data with contrastiveVI, Nature Methods.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
ContrastiveVI
```

---

## PoissonVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/poissonvi.html

**Contents:**
- PoissonVI
- PoissonVI#

PoissonVI (Python class POISSONVI) is a …

The advantages of PoissonVI are:

The limitations of PoissonVI include:

PoissonVI: Analyzing quantitative scATAC-seq fragment counts

This page is under construction.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Documentation

**URL:** https://docs.scvi-tools.org/en/stable/

**Contents:**
- Documentation
- Documentation#

scvi-tools (single-cell variational inference tools) is a package for end-to-end analysis of single-cell omics data primarily developed and maintained by the Yosef Lab at the Weizmann Institute of Science. scvi-tools has two components:

Interface for easy use of a range of probabilistic models for single-cell omics (e.g., scVI, scANVI, totalVI).

Tools to build new probabilistic models, which are powered by PyTorch, PyTorch Lightning, and Pyro.

If you find a model useful for your research, please consider citing the scvi-tools manuscript as well as the publication describing the model, which can be found in the corresponding documentation.

scvi-tools is part of the scverse® project (website, governance) and is fiscally sponsored by NumFOCUS. If you like scverse® and want to support our mission, please consider making a tax-deductible donation to help the project pay for developer time, professional services, travel, workshops, and a variety of other needs.

New to scvi-tools? Check out the installation guide.

The user guide provides distilled mathematical descriptions of the models implemented in scvi-tools and connects the math with the code.

The API reference contains a detailed description of the scvi-tools API.

The tutorials walk you through real-world applications of scvi-tools models. Developer tutorials help you build new probabilistic models.

Need help? Reach out on our forum to get your questions answered!

Find a bug? Interested in improving scvi-tools? Checkout our GitHub for the latest developments.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## gimVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/gimvi.html

**Contents:**
- gimVI
- gimVI#

This page is under construction.

gimVI (Python class GIMVI) is a …

The advantages of gimVI are:

The limitations of gimVI include:

Introduction to gimVI

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## PeakVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/peakvi.html

**Contents:**
- PeakVI
- Contents
- PeakVI#
- Preliminaries#
- Generative process#
- Inference#
- Tasks#
  - Dimensionality reduction#
  - Transfer learning#
  - Estimation of accessibility#

peakVI [1] (Python class PEAKVI) is a generative model of scATAC-seq data that can subsequently be used for many common downstream tasks.

The advantages of peakVI are:

Comprehensive in capabilities.

Scalable to very large datasets (>1 million cells).

The limitations of peakVI include:

Effectively requires a GPU for fast inference.

Latent space is not interpretable, unlike that of a linear method.

PeakVI: Analyzing scATACseq data

ATAC-seq analysis in R

PeakVI takes as input a scATAC-seq accessibility matrix \(X\) with \(N\) cells and \(M\) genomic regions (peaks), which can be binary or have count data. Additionally, a design matrix \(S\) containing \(p\) observed covariates, such as batch, donor, etc, is an optional input. While \(S\) can include both categorical covariates and continuous covariates, in the following, we assume it contains only one categorical covariate with \(K\) categories, which represents the common case of having multiple batches of data.

PeakVI posits that the observed value for cell \(i\) and region \(j\), \(x_{ij}\), is generated by the following process:

Briefly, detecting a region as accessible (\(x_{ij} > 0\)) is generated by a Bernoulli random variable which depends on a cell-specific latent variable \(z_i\), which captures biological heterogeneity, and two auxiliary scaling factors \(\ell_i, r_j\), which account for cell-specific and region-specific technical effects, respectively.

The PeakVI generative process uses a single neural network:

which estimates the probability of accessibility.

The latent variables, along with their description are summarized in the following table:

Code variable (if different)

\(z_i \in \mathbb{R}^d\)

Low-dimensional representation capturing the state of a cell

\(y_i \in \left[0,1\right]^{M}\)

Acessibility probability estimate

\(\ell_i \in \left[0,1\right]\)

Cell-wise scaling factor

\(r_j \in \left[0,1\right]\)

Region-wise scaling factor

PeakVI uses variational inference, specifically auto-encoding variational Bayes (see Variational Inference) to learn both the model parameters (the neural network params, scaling factors, etc.) and an approximate posterior distribution with the following factorization:

Here \(\eta\) is a set of parameters corresponding to inference neural networks (encoders), which we do not describe in detail here. The underlying class used as the encoder for PeakVI is Encoder.

It it important to note that by default, PeakVI only receives the accessibility data as input (i.e., not the observed cell-level covariates). Empirically, we have not seen much of a difference by having the encoder take as input the concatenation of these items (i.e., \(q_\eta(z_i, \ell_i \mid x_i, s_i)\), but users can control it manually by passing encode_covariates=True to scvi.model.PEAKVI.

Here we provide an overview of some of the tasks that PeakVI can perform. Please see scvi.model.PEAKVI for the full API reference.

For dimensionality reduction, the mean of the approximate posterior \(q_\eta(z_i \mid x_i)\) is returned by default. This is achieved using the method:

Users may also return samples from this distribution, as opposed to the mean, by passing the argument give_mean=False. The latent representation can be used to create a nearest neighbor graph with scanpy with:

A PeakVI model can be pre-trained on reference data and updated with query data using load_query_data(), which then facilitates transfer of metadata like cell type annotations. See the Transfer learning guide for more information.

In get_normalized_accessibility() PeakVI returns the expected value of \(y_i\) under the approximate posterior. For one cell \(i\), this can be written as:

As the expectation can be expensive to compute, by default, PeakVI uses the mean of \(z_i\) as a point estimate, but this behaviour can be changed by setting use_z_mean=False argument.

Notably, this function also has the transform_batch parameter that allows counterfactual prediction of accessibility in an unobserved batch. See the Counterfactual prediction guide.

Differential accessibility analysis is achieved with differential_accessibility(). PeakVI tests differences in accessibility of \(g_z\left( z_i, s_i \right)\).

Tal Ashuach, Daniel A. Reidenbach, Nir Yosef (2021), PeakVI: A Deep Generative Model For Single Cell Chromatin Accessibility Analysis, BioRxiv.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
encode_covariates=True
```

Example 2 (unknown):
```unknown
scvi.model.PEAKVI
```

Example 3 (unknown):
```unknown
scvi.model.PEAKVI
```

Example 4 (unknown):
```unknown
>>> adata.obsm["X_peakvi"] = model.get_latent_representation()
```

---

## scBasset

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/scbasset.html

**Contents:**
- scBasset
- Contents
- scBasset#
- Overview#

scBasset [1] (Python class SCBASSET) posits a sequence-based method for representation learning of scATAC-seq data.

The advantages of ScBasset are:

Sequence representations allow for TF motif discovery and other sequence-based analyses.

scBasset is fast and scalable.

The limitations of scBasset include:

scBasset cannot currently leverage unobserved data and thus cannot curently be used for tranfer learning tasks.

This page is under construction.

ScBasset: Analyzing scATACseq data

scBasset: Batch correction of scATACseq data

Yuan Han and David R. Kelley (2022), scBasset: sequence-based modeling of single-cell ATAC-seq using convolutional neural networks, Nature Methods.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## totalVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/totalvi.html

**Contents:**
- totalVI
- Contents
- totalVI#
- Preliminaries#
- Generative process#
- Inference#
- Tasks#
  - Dimensionality reduction#
  - Normalization and denoising of RNA and protein expression#
  - Differential expression#

totalVI [1] (total Variational Inference; Python class TOTALVI) posits a flexible generative model of CITE-seq RNA and protein data that can subsequently be used for many common downstream tasks.

The advantages of totalVI are:

Comprehensive in capabilities.

Scalable to very large datasets (>1 million cells).

The limitations of totalVI include:

Effectively requires a GPU for fast inference.

Difficult to understand the balance between RNA and protein data in the low-dimensional representation of cells.

CITE-seq analysis with totalVI

Integration of CITE-seq and scRNA-seq data

Reference mapping with SCVI-Tools

totalVI takes as input a scRNA-seq gene expression matrix of UMI counts \(X\) with \(N\) cells and \(G\) genes along with a paired matrix of protein abundance (UMI counts) \(Y\), also of \(N\) cells, but with \(T\) proteins. Thus, for each cell, we observe both RNA and protein information. Additionally, a design matrix \(S\) containing \(p\) observed covariates for each of the cells, such as day, donor, etc, is an optional input. While \(S\) can include both categorical covariates and continuous covariates, in the following, we assume it contains only one categorical covariate with \(K\) categories, which represents the common case of having multiple batches of data.

We posit each cell’s protein and RNA expression to be generated by the following process:

First, for each cell \(n\),

The prior parameters \(l_\mu\) and \(l_{\sigma^2}\) are computed per batch as the mean and variance of the log library size over cells. The generative process of totalVI uses neural networks:

where \(d\) is the dimension of the latent space (associated with latent variable \(z\)). We also have global parameters \(\theta_g\) and \(\phi_t\), which represent gene- and protein-specific (respectively) overdispersion.

Then for each gene \(g\) in cell \(n\),

where the negative binomial is parameterized by its mean and inverse dispersion. And finally for each protein \(t\) in cell \(n\),

Integrating out \(v_{nt}\) yields a negative binomial mixture conditional distribution for \(y_{nt}\). Furthermore, \(\beta_{nt}\) represents background protein signal due to ambient antibodies or non-specific antibody binding. The prior parameters \(c_t\) and \(d_t\) are unfortunately called background_pro_alpha and background_pro_log_beta in the code. They are learned parameters during infererence, but are initialized through a procedure that fits a two-component Gaussian mixture model for each cell and records the mean and variance of the component with smaller mean, aggregating across all cells. This can be disabled by setting empirical_protein_background_prior=False, which then forces a random Initialization.

totalVI graphical model. Shaded nodes represent observed data, unshaded nodes represent latent variables.#

The latent variables, along with their description are summarized in the following table:

Code variable (if different)

\(z_n \in \mathbb{R}^d\)

Low-dimensional representation capturing joint state of a cell

\(\rho_n \in \Delta^{G-1}\)

Denoised/normalized gene expression. This is a vector that sums to 1 within a cell, unless size_factor_key is not None in setup_anndata, in which case this is only forced to be non-negative via softplus.

\(\alpha_n \in [1, \infty)^T\)

Foreground scaling factor for proteins, identifies the mixture distribution (see below)

\(\pi_n \in (0, 1)^T\)

Probability of background for each protein

py_["mixing"] (logits scale).

\(l_n \in (0, \infty)\)

Library size for RNA. Here it is modeled as a latent variable, but the recent default for totalVI is to treat library size as observed, equal to the total RNA UMI count of a cell. This can be controlled by passing use_observed_lib_size=False to TOTALVI. The library size can also be set manually using size_factor_key in setup_anndata.

\(\beta_{nt} \in (0, \infty)\)

Protein background intensity. Used twice to identify the protein mixture model.

totalVI uses variational inference, and specifically auto-encoding variational bayes (see Variational Inference), to learn both the model parameters (the neural network params, dispersion params, etc.), and an approximate posterior distribution with the following factorization:

Here \(\eta\) is a set of parameters corresponding to inference neural networks, which we do not describe in detail here, but are described in the totalVI paper. totalVI can also handle missing proteins (i.e., a dataset comprised of multiple batches, where each batch potentially has a different antibody panel, or no protein data at all). We refer the reader to the original publication for these details.

For dimensionality reduction, we by default return the mean of the approximate posterior \(q_\eta(z_n \mid x_n, y_n,s_n)\). This is achieved using the method:

Users may also return samples from this distribution, as opposed to the mean by passing the argument give_mean=False. The latent representation can be used to create a nearest neighbor graph with scanpy with:

In get_normalized_expression() totalVI returns, for RNA, the expected value of \(l_n\rho_n\) under the approximate posterior, and for proteins, the expected value of \((1 − \pi_{nt})\beta_{nt}\alpha_n\). For one cell \(n\), in the case of RNA, this can be written as:

where \(l_n'\) is by default set to 1. See the library_size parameter for more details. The expectation is approximated using Monte Carlo, and the number of samples can be passed as an argument in the code:

By default the mean over these samples is returned, but users may pass return_mean=False to retrieve all the samples.

In the case of proteins, there are a few important options that control what constitues denoised protein expression. For example, include_protein_background=True will result in estimating the expectation of \((1 − \pi_{nt})\beta_{nt}\alpha_{nt} + \pi_{nt}\beta_{nt}\). Setting sampling_protein_mixing=True will result in sampling \(v_{nt} \sim \textrm{Bernoulli}(\pi_{nt})\) and replacing \(\pi_{nt}\) with \(v_{nt}\).

Notably, this function also has the transform_batch parameter that allows counterfactual prediction of expression in an unobserved batch. See the Counterfactual prediction guide.

Differential expression analysis is achieved with differential_expression(). totalVI tests differences in magnitude of \(f_\rho\left( z_n, s_n \right)\) for RNA, and \((1 − \pi_{nt})\beta_{nt}\alpha_{nt}\) with similar options to change this quantity as in the normalized expression function. More info on the mathematics behind differential expression is in Differential Expression.

Data can be generated from the model using the posterior predictive distribution in posterior_predictive_sample(). This is equivalent to feeding a cell through the model, sampling from the posterior distributions of the latent variables, retrieving the likelihood parameters, and finally, sampling from this distribution.

Adam Gayoso*, Zoë Steier*, Romain Lopez, Jeffrey Regier, Kristopher L Nazor, Aaron Streets, Nir Yosef (2021), Joint probabilistic modeling of single-cell multi-omic data with totalVI, Nature Methods.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
background_pro_alpha
```

Example 2 (unknown):
```unknown
background_pro_log_beta
```

Example 3 (unknown):
```unknown
empirical_protein_background_prior=False
```

Example 4 (unknown):
```unknown
setup_anndata
```

---

## MultiVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/multivi.html

**Contents:**
- MultiVI
- Contents
- MultiVI#
- Preliminaries#
- Generative process#
- Inference#
- Tasks#
  - Dimensionality reduction#
  - Normalization/denoising/imputation of expression#
  - Denoising/imputation of accessibility#

MultiVI [1] (Python class MULTIVI) multimodal generative model capable of integrating multiome, scRNA-seq and scATAC-seq data. After training, it can be used for many common downstream tasks, and also for imputation of a missing modality.

The advantages of multiVI are:

Comprehensive in capabilities. Able to perform DE gene, DA region analysis.

Scalable to very large datasets (>1 million cells).

Once trained with sufficient multimodal data, able to accurately input missing modalities.

The limitations of MultiVI include:

Effectively requires a GPU for fast inference.

Joint analysis of paired and unpaired multiomic data with MultiVI

MultiVI takes as input a multiome single-cell matrix \(X_{mult}\) with \(N\) cells and \(G\) genes and \(M\) genomic regions (peaks), or just a scRNA-seq gene expression matrix \(X_{rna}\) with \(N\) cells and \(G\) genes or just a scATAC-seq accessibility matrix \(X_{acc}\) with \(N\) cells and \(M\) genomic regions (peaks), which can be binary or have count data. Additionally, a design matrix \(S\) containing \(p\) observed covariates, such as day, donor, etc, is an optional input. While \(S\) can include both categorical covariates and continuous covariates, in the following, we assume it contains only one categorical covariate with \(K\) categories, which represents the common case of having multiple batches of data.

MultiVI posits that the observed UMI counts for cell \(n\), gene \(g\), \(x_{ng}\), and regions \(j\), \(y_{nj}\), are generated by the following process:

For RNA-seq, the prior parameters \(\ell_\mu\) and \(\ell_{\sigma^2}\) are computed per batch as the mean and variance of the log library size over cells. The expression data are generated from a count-based likelihood distribution, which here, we denote as the \(\mathrm{ObservationModel}\). While by default the \(\mathrm{ObservationModel}\) is a \(\mathrm{ZeroInflatedNegativeBinomial}\) (ZINB) distribution parameterized by its mean, inverse dispersion, and non-zero-inflation probability, respectively, users can pass gene_likelihood = "negative_binomial" to MULTIVI, for example, to use a simpler \(\mathrm{NegativeBinomial}\) distribution.

For ATAC-seq, detecting a region as accessible (\(y_{nj} > 0\)) is generated by a Bernoulli random variable which depends on a cell-specific latent variable \(z_n\), which captures biological heterogeneity, and two auxiliary scaling factors \(\ell_n, r_j\), which account for cell-specific and region-specific technical effects, respectively.

The generative process of MultiVI uses neural networks to produce:

which respectively decode the denoised gene expression, non-zero-inflation probability (only if using ZINB) and estimates the probability of accessibility.

The latent variables, along with their description are summarized in the following table:

Code variable (if different)

\(z_n \in \mathbb{R}^d\)

Low-dimensional representation capturing the state of a cell.

\(\rho_n \in \Delta^{G-1}\)

Denoised/normalized gene expression. This is a vector that sums to 1 within a cell, unless size_factor_key is not None in setup_mudata, in which case this is only forced to be non-negative via softplus.

\(\ell_n \in (0, \infty)\)

Library size for RNA.

\(\theta_g \in (0, \infty)\)

Inverse dispersion for negative binomial. This can be set to be gene/batch specific for example (and would thus be \(\theta_{kg}\)), by passing dispersion="gene-batch" during model intialization. Note that px_r also refers to the underlying real-valued torch parameter that is then exponentiated on every forward pass of the model.

Accessibility probability estimate

\(\ell_n \in \left[0,1\right]\)

Cell-wise scaling factor. Learned, but can be set manually with size_factor_key in setup_mudata.

\(r_j \in \left[0,1\right]\)

Region-wise scaling factor

MultiVI uses variational inference and specifically auto-encoding variational bayes (see Variational Inference) to learn both the model parameters (the neural network params, dispersion params, etc.) and an approximate posterior distribution with the following factorization:

Here \(\eta\) is a set of parameters corresponding to inference neural networks (encoders), which we do not describe in detail here, but are described in the MultiVI paper. The underlying class used as the encoder for MultiVI is Encoder. \(z_n\) is calculated determinimistically as the average of two latent variables part of the variational approximation \(z^{acc}_n\) and \(z^{rna}_n\). These two variables are Normal and for that reason, \(z_n\) is Normal. This formalism permits to handle individual modalities by bypassing the average mechanism and considering each modality variation approximation.

Here we provide an overview of some of the tasks that MultiVI can perform. Please see scvi.model.MULTIVI for the full API reference.

For dimensionality reduction, the mean of the approximate posterior \(q_\eta(z_n \mid x_n, s_n)\) is returned by default. This is achieved using the method:

Users may also return samples from this distribution, as opposed to the mean by passing the argument give_mean=False. The latent representation can be used to create a nearest neighbor graph with scanpy with:

In get_normalized_expression() MultiVI returns the expected value of \(\rho_n\) under the approximate posterior. For one cell \(n\), this can be written as:

where \(\ell_n'\) is by default set to 1. See the library_size parameter for more details. The expectation is approximated using Monte Carlo, and the number of samples can be passed as an argument in the code:

By default the mean over these samples is returned, but users may pass return_mean=False to retrieve all the samples.

Notably, this function also has the transform_batch parameter that allows counterfactual prediction of expression in an unobserved batch. See the Counterfactual prediction guide.

It is worth noting that when accessibility data is passed, MultiVI computes imputation of missing gene expression data. When gene expression data is passed, MultiVI computes denoised gene expression data.

In get_normalized_accessibility() MultiVI returns the expected value of \(y_i\) under the approximate posterior. For one cell \(i\), this can be written as:

The expectation is approximated by returning the mean of the variation approximation \(z_n\) and then, using this value to decode the accessibility probability estimate \(p_r\). Alternatively, to approximate the variational mean, a number of samples can be passed as an argument in the code:

This value is used to compute the mean of the latent variable over these samples. Notably, this function also has the transform_batch parameter that allows counterfactual prediction of accessibility in an unobserved batch. See the Counterfactual prediction guide.

It is worth noting that when gene expression data is passed, MultiVI computes imputation of missing accessibility data. When accessibility data is passed, MultiVI computes denoised chromatin accessibility.

Differential expression analysis is achieved with differential_expression(). MultiVI tests differences in magnitude of \(f_w\left( z_n, s_n \right)\). More info is in Differential Expression.

Differential accessibility analysis is achieved with differential_accessibility(). MultiVI tests differences in accessibility of \(g_z\left( z_n, s_n \right)\).

Tal Ashuach*, Mariano I. Gabitto*, Michael I. Jordan, Nir Yosef (2021), MultiVI: deep generative model for the integration of multi-modal data, Biorxiv.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
gene_likelihood = "negative_binomial"
```

Example 2 (unknown):
```unknown
setup_mudata
```

Example 3 (unknown):
```unknown
dispersion="gene-batch"
```

Example 4 (unknown):
```unknown
setup_mudata
```

---

## Documentation

**URL:** https://docs.scvi-tools.org/en/stable/index.html

**Contents:**
- Documentation
- Documentation#

scvi-tools (single-cell variational inference tools) is a package for end-to-end analysis of single-cell omics data primarily developed and maintained by the Yosef Lab at the Weizmann Institute of Science. scvi-tools has two components:

Interface for easy use of a range of probabilistic models for single-cell omics (e.g., scVI, scANVI, totalVI).

Tools to build new probabilistic models, which are powered by PyTorch, PyTorch Lightning, and Pyro.

If you find a model useful for your research, please consider citing the scvi-tools manuscript as well as the publication describing the model, which can be found in the corresponding documentation.

scvi-tools is part of the scverse® project (website, governance) and is fiscally sponsored by NumFOCUS. If you like scverse® and want to support our mission, please consider making a tax-deductible donation to help the project pay for developer time, professional services, travel, workshops, and a variety of other needs.

New to scvi-tools? Check out the installation guide.

The user guide provides distilled mathematical descriptions of the models implemented in scvi-tools and connects the math with the code.

The API reference contains a detailed description of the scvi-tools API.

The tutorials walk you through real-world applications of scvi-tools models. Developer tutorials help you build new probabilistic models.

Need help? Reach out on our forum to get your questions answered!

Find a bug? Interested in improving scvi-tools? Checkout our GitHub for the latest developments.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## CytoVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/cytovi.html

**Contents:**
- CytoVI
- Contents
- CytoVI#
- Preliminaries#
- Descriptive model#
- Generative process#
- Inference#
- Handling of overlapping antibody panels#
- Tasks#
  - Dimensionality reduction#

CytoVI [1] (Python class CYTOVI) is a generative model for cytometry data that leverages deep probabilistic latent variable modeling to enable denoising, imputation, integration, and differential analysis across technologies and batches.

The advantages of CytoVI are:

Provides a denoised and batch-corrected low-dimensional cell state representations across antibody-based single cell technologies.

Facilitates the integration of data from different antibody panels and the imputation of non-overlapping markers.

Enables cross-technology integration (e.g. flow cytometry, mass cytometry and CITE-seq) and modality imputation, facilitating unified analysis across cytometry and transcriptomics.

Allows for the automated identification of disease-associated cell states (label-free differential abundance analysis) and differential protein expression between groups of cells.

Scalable to very large datasets (>20 million cells).

The limitations of CytoVI include:

Requires at least partial feature overlap across datasets for effective integration.

Effectively requires a GPU for fast inference.

Assumes measurements have been corrected for fluorescent spillover and preprocessed according to standard practice.

Quick start tutorial for CytoVI

Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI

CytoVI can process protein expression matrices from the following technologies:

Flow cytometry (traditional PMT-based cytometers or full spectrum analyzers)

CITE-seq (providing RNA and protein expression for the same cells)

Any other antibody-based single cell measurement of protein expression

For each of these technologies CytoVI expects as input:

A transformed (and optionally scaled) protein expression matrix \(X \in \mathbb{R}^{N \times P}\), where each row is a single cell among \(N\) total cells and each column is a protein marker among \(P\) total proteins.

Optionally, experimental covariates that the user wishes to control for such as batch annotations, different technologies or confounding variables such as donor sex. For simplicity we will describe the case of a one-hot encoded batch identifier \(s_n \in \{1,...,S\}\).

Optionally, cell label annotations can be utilized to weakly inform the prior of the latent space. We assume a one-hot encoded label identifier \(y_n \in\{1,...,Y\}\).

Optionally, sample annotations (e.g. indicating which cells were measured from which patient) to inform differential abundance and expression analyses.

Preprocessing expected: CytoVI expects the input matrix \(x_{np}\) to be processed using common preprocessing options for cytometry data in the field. These include for instance arcsinh, log1p, biexponential or logicle transformations and are optionally followed by feature-wise scaling (e.g. z-score, min-max or rank-scaled).

CytoVI is a latent variable model that assumes each cell \(n\) has a \(d\)-dimensional latent representation \(z_n\) capturing its intrinsic state that is decoupled from the variation in \(s\). It models the observed protein expression \(x_{np}\) for protein \(p\) as a function of \(z_n\) and its associated batch \(s_n\).

We assume a prior on the latent space \(z_n\) that can be either:

By default, a mixture of Gaussians is used, which allows more expressive modeling and improves integration of heterogeneous data. Optionally, prior weights can be informed by known labels \(y\):

where \(\lambda\) is a tunable weight (default \(\lambda=10\)).

The decoder network maps latent variables and batch vectors to a vector of protein expression parameters:

We assume the observed expression \(x_{np}\) follows one of the following distributions:

The Gaussian likelihood is suited for arcsinh/log-transformed (and optionally scaled) cytometry data. The Beta likelihood requires a scaling of the data to a \([0, 1]\) range.

Since the posterior \(p(z_n \mid x_n)\) is intractable, we use variational inference and specifically auto-encoding variational bayes (see Variational Inference) to learn both the model parameters (the neural network params, params for the protein observation model, etc.) and an approximate posterior distribution.

To integrate datasets with different protein panels, CytoVI employs a masking strategy inspired by TOTALVI [2].

Let \(x_n^{(s)} \in \mathbb{R}^{P_s}\) be the observed input vector for cell \(n\) in batch \(s\). Denote:

\(\mathcal{T}_s\) = set of proteins measured in batch \(s\)

\(\mathcal{I} = \bigcap_s \mathcal{T}_s\) = shared proteins across batches

\(\mathcal{U} = \bigcup_s \mathcal{T}_s\) = union of all proteins

The binary mask \(M_n^{(s)}\) indicates which features were actually observed: $\( M_{np}^{(s)} = \begin{cases} 1 & \text{if } p \in \mathcal{T}_s \\ 0 & \text{otherwise} \end{cases} \)$

This binary mask is generated automatically when using CytoVI’s ‘merge_batches’ function:

Consecutively, the encoder uses only the shared features \(\mathcal{I}\):

The decoder reconstructs \(\mathcal{U}\), yielding a reconstructed protein expression vector \(x_n^{\mathcal{(U)}}\) for each cell.

Here we provide an overview of some of the tasks that scVI can perform. Please see scvi.external.CYTOVI for the full API reference.

For dimensionality reduction, the mean of the approximate posterior \(q_\eta(z_n \mid x_n, s_n)\) is returned by default. This is achieved using the method:

Users may also return samples from this distribution, as opposed to the mean by passing the argument give_mean=False. The latent representation can be used to create a nearest neighbor graph with scanpy with:

A CytoVI model can be pre-trained on reference data and updated with query data using load_query_data(), which then facilitates transfer of metadata like cell type annotations using impute_categories_from_reference().

See the Transfer learning guide for more information.

CytoVI supports label-free differential abundance estimation via differential_abundance() to detect shifts in cellular composition across sample-level covariates (e.g., disease vs. control), as described in [3].

Aggregates the approximate posterior distributions \(q(z \mid x_n)\) across all cells within each sample to obtain a sample-level latent density.

Compares the average latent densities across sample groups \(A\) and \(B\) (e.g., condition vs. control) to compute a log-ratio score \(r_{A,B}(z)\).

Identifies enriched or depleted regions of latent space without requiring clustering.

This approach enables cluster-free detection of condition-associated cell states by directly comparing their latent representations across groups.

In get_normalized_expression() CytoVI returns the expected value of \(x_{n}^{(s)}\) under the approximate posterior. For one cell \(n\), this can be written as:

By default we decode the reconstructed protein expression across all possible batches \(S\) and return the mean, yielding a batch corrected version of the protein expression.

In case of overlapping antibody panels, CytoVI by default returns protein expression of all markers \(x_{n,\mathcal{U}}\), thereby effectively imputing missing proteins.

Differential expression analysis is achieved with differential_expression(). CytoVI tests differences in magnitude of \(f_x\left( z_n, s_n \right)\). More info is in Differential Expression.

If a sample_key is provided, CytoVI by default samples equal numbers of cells for each patient for differential expression computation.

Data can be generated from the model using the posterior predictive distribution in posterior_predictive_sample(). This is equivalent to feeding a cell through the model, sampling from the posterior distributions of the latent variables, retrieving the likelihood parameters (of \(p(x \mid z, s)\)), and finally, sampling from this distribution.

CytoVI enables cross-modal imputation by leveraging a shared latent space between datasets with overlapping protein features via impute_rna_from_reference(). For example, transcriptomic profiles from a CITE-seq reference can be imputed into a flow cytometry dataset.

A joint CytoVI model is trained on both datasets, aligning them in a shared latent space.

For each query cell (e.g., flow cytometry), its k-nearest neighbors (default: k = 20) are identified in the latent space from the reference (e.g., CITE-seq).

The imputed RNA expression is obtained by averaging the RNA profiles of those neighbors.

This approach allows label-free imputation of unobserved modalities, such as gene expression, in datasets where only protein measurements are available.

Florian Ingelfinger, Nathan Levy, Can Ergen, Artemy Bakulin, Alexander Becker, Pierre Boyeau, Martin Kim, Diana Ditz, Jan Dirks, Jonas Maaskola, Tobias Wertheimer, Robert Zeiser, Corinne C. Widmer, Ido Amit, Nir Yosef, CytoVI: Deep generative modeling of antibody-based single cell technologies, bioRxiv.

Adam Gayoso*, Zoë Steier*, Romain Lopez, Jeffrey Regier, Kristopher L Nazor, Aaron Streets, Nir Yosef (2021), Joint probabilistic modeling of single-cell multi-omic data with totalVI, Nature Methods.

Pierre Boyeau, Justin Hong, Adam Gayoso, Martin Kim, Jose L McFaline-Figueroa, Michael Jordan, Elham Azizi, Can Ergen, Nir Yosef (2024), Deep generative modeling of sample-level heterogeneity in single-cell genomics, bioRxiv.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
>>> adata_list = [adata_batch1, adata_batch2]
>>> adata = scvi.external.CytoVI.merge_batches(adata_list)
```

Example 2 (unknown):
```unknown
scvi.external.CYTOVI
```

Example 3 (unknown):
```unknown
>>> latent = model.get_latent_representation()
>>> adata.obsm["X_CytoVI"] = latent
```

Example 4 (unknown):
```unknown
give_mean=False
```

---

## scAR

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/scar.html

**Contents:**
- scAR
- Contents
- scAR#
- Ambient RNA removal#
- Estimating the ambient profile#
  - Option 1: Calculate the ambient profile using the get_ambient_profile method#
  - Option 2: Calculate the ambient profile using a kneeplot#

scAR [1] (single-cell Ambient Remover) is a deep learning model for removal of the ambient signals in droplet-based single cell omics.

This model was ported from another Github.

get_ambient_profile is inspired by EmptyDrops [2], which assumes that cell-free droplets are sampled from a multinomial distribution.

It first calculates an initial ambient profile by averaging all droplets in raw_adata

It tests whether droplets fit the multinomial distribution (the ambient profile as the prob parameter). The relatively high probabilities suggest cell-free droplets

It re-calculates the ambient profile using the identified cell-free droplets

It repeats step 2 and step 3 for iterations

The final ambient profile is saved in adata.varm

This option is based on total counts of droplets.

It first plots a kneeplot

It identifies subpopulations of droplets with arbitrary thresholds

It calculates the ambient profile from the subpopulation of ‘cell-free droplets’

Caibin Sheng, Rui Lopes, Gang Li, Sven Schuierer, Annick Waldt, Rachel Cuttat, Slavica Dimitrieva, Audrey Kauffmann, Eric Durand, Giorgio G. Galli, Guglielmo Roma, Antoine de Weck (2022), Probabilistic machine learning ensures accurate ambient denoising in droplet-based single-cell omics, bioRxiv.

Aaron T. L. Lun, Samantha Riesenfeld, Tallulah Andrews, The Phuong Dao, Tomas Gomes, participants in the 1st Human Cell Atlas Jamboree & John C. Marioni (2019), EmptyDrops: distinguishing cells from empty droplets in droplet-based single-cell RNA sequencing data, biomedcentral

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
get_ambient_profile
```

Example 2 (unknown):
```unknown
>>> adata = anndata.read_h5ad(path_to_anndata)
>>> raw_adata = anndata.read_h5ad(path_to_raw_anndata)
>>> scvi_external.SCAR.setup_anndata(adata, batch_key="batch")
>>> scvi_external.SCAR.get_ambient_profile(adata=adata, raw_adata=raw_adata, prob=0.995)
>>> vae = scvi_external.SCAR(adata, ambient_profile="ambient_profile")
>>> vae.train()
>>> adata.obsm["X_scAR"] = vae.get_latent_representation()
>>> adata.layers['denoised'] = vae.get_denoised_counts()
```

Example 3 (unknown):
```unknown
get_ambient_profile
```

Example 4 (unknown):
```unknown
get_ambient_profile
```

---

## Background

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/background/index.html

**Contents:**
- Background
- Background#

Overview of the scvi-tools codebase

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## LDVAE

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/linearscvi.html

**Contents:**
- LDVAE
- Contents
- LDVAE#
- Contrasting with scVI#

LDVAE [1] (Linearly-decoded Variational Auto-encoder, also called Linear scVI; Python class LinearSCVI) is a flavor of scVI with a linear decoder.

The advantages of LDVAE are:

Can be used to interpret latent dimensions with factor loading matrix.

Scalable to very large datasets (>1 million cells).

The limitations of LDVAE include:

Less capacity than scVI, which uses a neural network decoder.

Less capable of integrating data with complex batch effects.

Here we discuss the differences between LDVAE and scVI.

In LDVAE, \(f_w(z_n, s_n)\) is a linear function, and thus can be represented by a matrix \(W\) of dimensions \(G\) (genes) by \((d + k)\) (latent space dim plus covariate categories).

This matrix \(W\) can be accessed using get_loadings()

LDVAE does not offer transfer learning capabilities currently.

Valentine Svensson, Adam Gayoso, Nir Yosef, Lior Pachter (2020), Interpretable factor models of single-cell RNA-seq via variational autoencoders, Bioinformatics.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
get_loadings()
```

---

## AUTOZI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/autozi.html

**Contents:**
- AUTOZI
- Contents
- AUTOZI#
- Generative process#
- Inference Procedure#
- Tasks#

AUTOZI [1] (Python class scvi.model.AUTOZI) is a model for assessing gene-specific levels of zero-inflation in scRNA-seq data.

Identification of zero-inflated genes

AUTOZI is very similar to scVI but employs a spike-and-slab prior for the zero-inflation mixture assignment for each gene. Whether the zero-inflation rate (\(\pi_{ng}\) in the original scVI model) is sampled from a set of non-negligible values (the “slab” component) or the set of negligible values (the “spike” component) is defined by \(m_g \sim Bernoulli(\delta_g)\) where \(\delta_g \sim Beta(\alpha, \beta)\). Thus, for each gene \(g\), the zero-inflation rate is defined, \(\pi_{ng} = (1-m_g)\pi_{ng}^{slab} + m_g \pi_{ng}^{spike}\).

The full generative model is as follows:

Where \(w^g\) and \(h^g\) are neural networks taking in \(z_n\) and outputting the dropout rate and library size frequency respectively. The priors \(l_u\) and \(l_{\sigma^2}\) are the empircal mean and variance of the log library size per batch respectively. The priors for \(\delta_g\) are \(\alpha^g\) and \(\beta^g\) which by default are both set to 0.5 to enforce sparsity while maintaining symmetry. Finally, \(\delta_{\{x\}}\) denotes the Dirac distribution on \(x\).

To learn the parameters, we employ variational inference (see Variational Inference) with the following approximate posterior distribution:

To classify whether a gene \(g\) is or is not zero inflated, we call:

Then Bayesian decision theory suggests the posterior probability of of zero-inflation is \(q(\delta_g < 0.5)\).

Oscar Clivio, Romain Lopez, Jeffrey Regier, Adam Gayoso, Michael I. Jordan, Nir Yosef (2019), Detecting zero-inflated genes in single-cell transcriptomics data, Machine Learning in Computational Biology (MLCB).

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
scvi.model.AUTOZI
```

Example 2 (unknown):
```unknown
>>> outputs = model.get_alpha_betas()
>>> alpha_posterior = outputs['alpha_posterior']
>>> beta_posterior = outputs['beta_posterior']
```

Example 3 (python):
```python
>>> from scipy.stats import beta
>>> threshold = 0.5
>>> zi_probs = beta.cdf(0.5, alpha_posterior, beta_posterior)
```

---

## ResolVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/resolvi.html

**Contents:**
- ResolVI
- Contents
- ResolVI#
- Preliminaries#
- Generative process#
- Inference#
- Tasks#
  - Dimensionality reduction#
  - Transfer learning#
  - Estimation of true expression levels#

resolVI (Python class RESOLVI) is a generative model of single-cell resolved spatial transcriptomics that can subsequently be used for many common downstream tasks.

The advantages of resolVI are:

Addresses noise and bias in ST data due to wrong segmentation, unspecific background and limited spatial resolution

Scalable to very large datasets (>1 million cells).

The limitations of resolVI include:

Effectively requires a GPU for fast inference.

Latent space is not interpretable, unlike that of a linear method.

Assumes single cells are observed and does not work with low resolution ST like Visium or Slide-Seq.

ResolVI to address noise and biases in spatial transcriptomics

ResolVI takes as input spatially-resolved RNA_seq count matrices downstream of cellular segmentation and molecule assignments to cells. These counts can be either derived from sequencing spatially-resolved molecules or fluorescent imaging. ResolVI leverages the gene expression of neighboring cells and reassigns observed gene expression to neighboring cells as well as an unspecific background.

ResolVI accepts as input the observed expression of the cell itself, its spatial neighbors and their gene expression as well as the distance between these cells. Additionally, a vector of categorical covariates \(S\), representing batch, donor, etc, is an optional input to the model. ResolVI provides a semi-supervised mode, adjusting the prior in the latent space for different cell types and training a classifier to predict cell types from latent embeddings.

ResolVI posits that the observed expression of cell \(n\) in gene \(g\), \(x_{ng}\) is generated by the following process:

In particular, \(z\) and \(z_{N(n)}\) are the latent embeddings of the cell itself as well as its spatial neighbors both of dimension \(L\). ResolVI uses a mixture of Gaussians prior on \(z\):

In brief, we assume that observed expression of gene \(g\) for cell \(n\) can be modelled as a sum over the components of expression truly expressed by the cell \(\alpha_0\), the expression explained by neighboring cells \(\alpha_1\) and wrongly assigned to \(n\) and a component due to unspecific background \(\alpha_2\). The expression of neighboring cells \(N(n)\) is assigned to each of the neighboring cells \(\beta_{N(n)n}\). Both the expression of cell \(n\) and the expression of neighboring cells \(N(n)\) are generated using the same generative network \(f_\Theta\) from their respective latent code \(z_{N(n)}\) and \(z_n\). This generative process uses a neural network:

which estimates the normalized gene expression of cell \(n\). We use the observed counts per cell to scale these rates.

The latent variables, along with their description are summarized in the following table:

ResolVI uses variational inference, specifically auto-encoding variational Bayes (see Variational Inference) in Pyro to learn both the model parameters (the neural network parameters, dispersion parameters, etc.) and an approximate posterior distribution. We perform amortization using neural network for \(z_n\) and \(\alpha_n\), while \(\beta_{N(n)n}\) is estimated for each cell.

Here we provide an overview of some of the tasks that resolVI can perform. Please see scvi.external.RESOLVI for the full API reference.

For dimensionality reduction, the mean of the approximate posterior \(q_\phi(z_i \mid y_i, n_i)\) is returned by default. This is achieved using the method:

Users may also return samples from this distribution, as opposed to the mean, by passing the argument give_mean=False. The latent representation can be used to create a nearest neighbor graph with scanpy with:

A resolVI model can be pre-trained on reference data and updated with query data using load_query_data(), which then facilitates transfer of metadata like cell type annotations. \(\beta_{N(n)n}\) is extended to the new cells and learned on these cells. The encoder by default does not see the batch covariate and \(z_n\) can be predicted without performing query model training. See the Transfer learning guide for more information.

In get_normalized_expression() ResolVI returns the expected true expression value of \(\rho_n\) under the approximate posterior. For one cell \(n\), this can be written as:

Differential expression analysis is achieved with differential_expression(). ResolVI tests differences in expression levels \(\rho_{n} = f_{\theta}\left(z_n, s_n\right)\). We allow for importance based sampling using pyro’s built-in function.

Prediction of cell-type labels is performed with predict(). A semisupervised model is necessary to perform this analysis as it leverages the cell-type classifier. ResolVI performs for each cell \(n\) \(c_{n} = h_{nu}\left(z_n\right)\) and samples from \(z_n\) to yield the cell-type labels.

Differential niche abundance analysis is achieved with differential_niche_abundance(). A semisupervised model is necessary to perform this analysis as it leverages the cell-type classifier. ResolVI tests differences in abundance of various cell-types in the neighborhood of a cell \(n\) \(c_{n} = h_{nu}\left(z_n\right)\). Cell-type prediction vectors are averaged weighted by the distance of a specific cell and differential computation is performed.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
scvi.external.RESOLVI
```

Example 2 (unknown):
```unknown
>>> adata.obsm["X_resolvi"] = model.get_latent_representation()
```

Example 3 (unknown):
```unknown
give_mean=False
```

Example 4 (unknown):
```unknown
>>> import scanpy as sc
>>> sc.pp.neighbors(adata, use_rep="X_resolvi")
>>> adata.obsp["distances"]
```

---

## MethylANVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/methylanvi.html

**Contents:**
- MethylANVI
- Contents
- MethylANVI#
- Preliminaries#
- Generative process#
- Inference#
- Training details#
- Tasks#
  - Cell type label prediction#

MethylANVI [1] (Python class METHYLANVI) is a semi-supervised generative model of scBS-seq data. Similar to how scANVI extends scVI, MethylANVI can be treated as an extension of MethylVI that can leverage cell type annotations for a subset of the cells present in the data sets to infer the states of the rest of the cells

The advantages of MethylANVI are:

Comprehensive in capabilities.

Scalable to very large datasets (>1 million cells).

The limitations of MethylANVI include:

Effectively requires a GPU for fast inference.

Latent space is not interpretable, unlike that of a linear method.

May not scale to very large number of cell types.

MethylANVI takes as input scBS-seq count matrices representing methylation measurements aggregated over pre-defined regions of interest (e.g. gene bodies, known regulatory regions, etc.). Depending on the system being investigated, such measurements may be separated based on methylation context (e.g. CpG methylation versus non-CpG methylation). For each context, MethylANVI accepts two count matrices as input \(Y^{C}_{mc}\) and \(Y^{C}_{cov}\). Here \(C\) refers to an arbitrary methylation context, and each of these matrices has data from \(N\) cells and \(M\) genomic regions. Each entry in \(Y_{cov}\) represents the total number of cytosines profiled at a given region in a cell, while the entries in \(Y_{mc}\) denote the number of methylated cytosines in a region for a cell.

In addition to methylation measurements, MethylANVI takes as input a vector of partially observed cell-type labels \(\mathbf{l}\), where \(L\) denotes the total number of cell types. Additionally, a vector of categorical covariates \(S\), representing batch, donor, etc, is an optional input to the model.

MethylANVI posits that the observed number of methylated cytosines in context \(C\) for cell \(i\) in region \(j\), \(y^{C}_{ij}\), is generated by the following process:

Equivalently, we can express this process more compactly as

We assume no prior knowledge on the distribution of cell types in the data (i.e., we place a uniform prior on the distribution of cell type labels). Within-cell-type variations \(u_i\) are assumed to follow a fixed standard normal distribution, while the distribution over the cell-type-aware latent variables \(z_i\) depend on the learnable neural networks \(f_z^{\mu}\) and \(f_z^{\sigma}\). The variables \(z_i\) summarize a cell’s state as a low-dimensional vector, and have a similar interpretation as with MethylVI. However, by incorporating cell type labels into the model, MethylANVI may learn a better structured latent space compared to MethylVI.

The remainder of the model closely follows MethylVI. In particular, observed methylated cytosine counts are assumed to follow a beta-binomial distribution conditioned on a cell’s underlying state \(z_i\) as well as batch covariates \(s_i\).

In addition to the variables defined for MethylVI, we have the following variables for MethylANVI:

Code variable (if different)

\(l_i \in \Delta^{L-1}\)

\(z_i \in \mathbb{R}^d\)

\(u_i \in \mathbb{R}^{d}\)

Latent cell-type specific state

MethylANVI posits the following factorized distribution for posterior inference

Each of the individual variational distributions in our factorized expression is parameterized by neural networks. Here \(q_\phi(z_i \mid y_i, n_i, s_i)\) and \(q_\phi(u_i \mid c_i, z_i)\) follow Gaussian distributions, while \(q_\phi(c_i \mid z_i)\) represents a Categorical distribution over cell types. Notably, \(q_\phi(c_i \mid z_i)\) can be leveraged post-training to predict cell types for an unlabeled cell. For this classification procedure, under the hood we use as input the mean of the variational distribution \(q_\phi(z_i \mid y_i, n_i, s_i)\).

MethylANVI optimizes two evidence lower bounds (ELBOs) on the log evidence, with the two bounds corresponding to labeled and unlabeled cells. These bounds largely mirror those of scANVI, with appropriate substitutions made to account for scBS-seq observations. We refer the reader to the scANVI documentation for further details.

MethylANVI can perform the same tasks as MethylVI (see MethylVI). In addition, MethylANVI can do the following:

For cell type label prediction, MethylANVI returns the distribution \(q_{\phi}(l_i \mid z_i)\) in the following function:

Ethan Weinberger and Su-In Lee (2021), A deep generative model of single-cell methylomic data, OpenReview.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
>>> mdata.obs["methylanvi_prediction"] = model.predict()
```

---

## scVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/scvi.html

**Contents:**
- scVI
- Contents
- scVI#
- Preliminaries#
- Generative process#
- Inference#
- Tasks#
  - Dimensionality reduction#
  - Transfer learning#
  - Normalization/denoising/imputation of expression#

scVI [1] (single-cell Variational Inference; Python class SCVI) posits a flexible generative model of scRNA-seq count data that can subsequently be used for many common downstream tasks.

The advantages of scVI are:

Comprehensive in capabilities.

Scalable to very large datasets (>1 million cells).

The limitations of scVI include:

Effectively requires a GPU for fast inference.

Latent space is not interpretable, unlike that of a linear method.

Introduction to scvi-tools

Atlas-level integration of lung data

Reference mapping with SCVI-Tools

Integrating datasets with scVI in R

scVI takes as input a scRNA-seq gene expression matrix \(X\) with \(N\) cells and \(G\) genes. Additionally, a design matrix \(S\) containing \(p\) observed covariates, such as day, donor, etc, is an optional input. While \(S\) can include both categorical covariates and continuous covariates, in the following, we assume it contains only one categorical covariate with \(K\) categories, which represents the common case of having multiple batches of data.

scVI posits that the observed UMI counts for cell \(n\) and gene \(g\), \(x_{ng}\), are generated by the following process:

Succintly, the gene expression for each gene depends on a latent variable \(z_n\) that is cell-specific. The prior parameters \(\ell_\mu\) and \(\ell_{\sigma^2}\) are computed per batch as the mean and variance of the log library size over cells. The expression data are generated from a count-based likelihood distribution, which here, we denote as the \(\mathrm{ObservationModel}\). While by default the \(\mathrm{ObservationModel}\) is a \(\mathrm{ZeroInflatedNegativeBinomial}\) (ZINB) distribution parameterized by its mean, inverse dispersion, and non-zero-inflation probability, respectively, users can pass gene_likelihood = "negative_binomial" to SCVI, for example, to use a simpler \(\mathrm{NegativeBinomial}\) distribution.

The generative process of scVI uses two neural networks:

which respectively decode the denoised gene expression and non-zero-inflation probability (only if using ZINB).

This generative process is also summarized in the following graphical model:

scVI graphical model for the ZINB likelihood model. Note that this graphical model contains more latent variables than the presentation above. Marginalization of these latent variables leads to the ZINB observation model (math shown in publication supplement).#

The latent variables, along with their description are summarized in the following table:

Code variable (if different)

\(z_n \in \mathbb{R}^d\)

Low-dimensional representation capturing the state of a cell.

\(\rho_n \in \Delta^{G-1}\)

Denoised/normalized gene expression. This is a vector that sums to 1 within a cell, unless size_factor_key is not None in setup_anndata, in which case this is only forced to be non-negative via softplus.

\(\ell_n \in (0, \infty)\)

Library size for RNA. Here it is modeled as a latent variable, but the recent default for scVI is to treat library size as observed, equal to the total RNA UMI count of a cell. This can be controlled by passing use_observed_lib_size=False to SCVI. The library size can also be set manually using size_factor_key in setup_anndata.

\(\theta_g \in (0, \infty)\)

Inverse dispersion for negative binomial. This can be set to be gene/batch specific for example (and would thus be \(\theta_{kg}\)), by passing dispersion="gene-batch" during model intialization. Note that px_r also refers to the underlying real-valued torch parameter that is then exponentiated on every forward pass of the model.

scVI uses variational inference and specifically auto-encoding variational bayes (see Variational Inference) to learn both the model parameters (the neural network params, dispersion params, etc.) and an approximate posterior distribution with the following factorization:

Here \(\eta\) is a set of parameters corresponding to inference neural networks (encoders), which we do not describe in detail here, but are described in the scVI paper. The underlying class used as the encoder for scVI is Encoder. In the case of use_observed_lib_size=True, \(q_\eta(\ell_n \mid x_n)\) can be written as a point mass on the observed library size.

It it important to note that by default, scVI only receives the expression data as input (i.e., not the observed cell-level covariates). Empirically, we have not seen much of a difference by having the encoder take as input the concatenation of these items (i.e., \(q_\eta(z_n, \ell_n \mid x_n, s_n)\), but users can control it manually by passing encode_covariates=True to scvi.model.SCVI.

Here we provide an overview of some of the tasks that scVI can perform. Please see scvi.model.SCVI for the full API reference.

For dimensionality reduction, the mean of the approximate posterior \(q_\eta(z_n \mid x_n, s_n)\) is returned by default. This is achieved using the method:

Users may also return samples from this distribution, as opposed to the mean by passing the argument give_mean=False. The latent representation can be used to create a nearest neighbor graph with scanpy with:

A scVI model can be pre-trained on reference data and updated with query data using load_query_data(), which then facilitates transfer of metadata like cell type annotations. See the Transfer learning guide for more information.

In get_normalized_expression() scVI returns the expected value of \(\rho_n\) under the approximate posterior. For one cell \(n\), this can be written as:

where \(\ell_n'\) is by default set to 1. See the library_size parameter for more details. The expectation is approximated using Monte Carlo, and the number of samples can be passed as an argument in the code:

By default the mean over these samples is returned, but users may pass return_mean=False to retrieve all the samples.

Notably, this function also has the transform_batch parameter that allows counterfactual prediction of expression in an unobserved batch. See the Counterfactual prediction guide.

Differential expression analysis is achieved with differential_expression(). scVI tests differences in magnitude of \(f_w\left( z_n, s_n \right)\). More info is in Differential Expression.

Data can be generated from the model using the posterior predictive distribution in posterior_predictive_sample(). This is equivalent to feeding a cell through the model, sampling from the posterior distributions of the latent variables, retrieving the likelihood parameters (of \(p(x \mid z, s)\)), and finally, sampling from this distribution.

Romain Lopez, Jeffrey Regier, Michael Cole, Michael I. Jordan, Nir Yosef (2018), Deep generative modeling for single-cell transcriptomics, Nature Methods.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
gene_likelihood = "negative_binomial"
```

Example 2 (unknown):
```unknown
setup_anndata
```

Example 3 (unknown):
```unknown
use_observed_lib_size=False
```

Example 4 (unknown):
```unknown
setup_anndata
```

---

## SysVI

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/sysvi.html

**Contents:**
- SysVI
- Contents
- SysVI#
- Method background#
  - Stronger batch correction with cycle-consistency loss#
  - Improved biological preservation via the VampPrior#
  - Application flexibility due to using normally distributed inputs#
- Other tips & tricks for data integration#

sysVI (cross-SYStem Variational Inference, Python class SysVI) is a representation learning models that can remove substantial batch effects.

The advantages of SysVI are:

Improved integration: For datasets with substantial batch effects (e.g., cross-species or organoid-tissue), where other models often fail. It provides a good tradeoff between batch correction and preservation of cell-type and sub-cell-type biological variation.

Tunable integration: The integration strength is directly tunable via cycle consistency loss.

Generally applicable: The model operates on approximately normally distributed data (e.g. normalized and log+1 transformed scRNA-seq data), which makes it more generally applicable than just scRNA-seq.

Scalable: Can integrate very large datasets if using a GPU.

The limitations of SysVI include:

Weak batch effects: For datasets with small batch effects (e.g. multiple subjects from a single laboratory) we recommend using scVI instead, as it has slightly higher biological preservation in this setting. For determining whether a dataset has substantial batch effects please refer to our paper.

Model selection: The best performance is achieved if selecting the best model from multiple runs with a few different cycle consistency loss weights and random seed initialisations, as explained in the tutorial. However, we provide defaults that generate decent results in many settings.

Integration of scRNA-seq data with substantial batch effects using sysVI

Paper: Hrovatin and Moinfar, et al. Integrating single-cell RNA-seq datasets with substantial batch effects. bioRxiv (2023): https://doi.org/10.1101/2023.11.03.565463

Talk on caveats of scRNA-seq integration and strategies for removing substantial batch effects: https://www.youtube.com/watch?v=i-a4BjAn90E

The model is based on a variational autoencoder (VAE), with the integrated representation corresponding to the latent space embedding of the cells.

Vanilla VAEs struggle to achieve strong batch correction without loosing substantial biological variation. This issue arises as the VAE loss does not directly penalize the presence of batch covariate information in the latent space. Instead, conditional VAEs assume that batch covariate information will be omitted from the latent space, which has limited-capacity, as it is separately injected into the decoder. Namely, its presence in the latent space is “unnecessary” for the reconstruction (Hrovatin and Moinfar, 2023).

To achieve stronger integration than vanilla VAEs, SysVI employs cycle-consistency loss in the latent space. In particular, the model embeds a cell from one system (i.e. the covariate representing substantial batch effect) into latent space and then decodes it using another category of the system covariate. In this way it generates a biologically identical cell with a different batch effect. The generated cell is then likewise embedded into the latent space and the distance between the embeddings of the original and the switched-batch cell are computed. The model is trained to minimize this distance.

Benefits of this approach:

As only cells with identical biological background are compared, this method retains good biological preservation even when removing substantial batch effects. This distinguishes it from alternative approaches that compare cells with different biological backgrounds (e.g. via adversarial loss; see Hrovatin and Moinfar (2023) for details).

The integration strength can be directly tuned via the cycle-consistency loss weight.

Vanilla VAEs employ standard normal prior for regularizing latent space. However, this prior is very restrictive and can lead to loss of important biological variation in the latent space.

Instead, we use the VampPrior (Tomczak, 2017), which permits a more expressive latent space. VampPrior is a multi-modal prior for which the mode positions are learned during the training.

Benefits of this approach:

More expressive latent space leads to increased preservation of biological variability.

VampPrior was more robust with respect to the number of modes than the better-know Gaussian mixture prior.

Many scRNA-seq integration models are specially designed to work with scRNA-seq data, e.g. raw counts that follows negative binomial distribution. However, due to this, these models can not be directly used for other types of data.

We observed that for representation learning this specialised setup is not strictly required. - SysVI is designed for data following normal distribution, while performing competitively in comparison to the more specialised models on scRNA-seq data. To make scRNA-seq data approximately normally distributed we preprocess it via size-factor normalization and log+1 transformation.

Thus, SysVI could be also applied to other types of normally distributed data. However, we did not specifically test its performance on other data types.

Besides the benefits of the SysVI model, our paper (Hrovatin and Moinfar, 2023) and talk provide additional advice on scRNA-seq integration that apply beyond SysVI. The two most important insights are:

Try to make the integration task as easy for the model as possible. This means that data should be pre-processed in a way that already eliminates some of the batch differences, when possible:

Use intersection of HVGs across batches with substantial batch effects (e.g. the systems).

Mitigate known technical artefacts, such as ambient gene expression (Hrovatin and Sikkema, 2024).

Ensure that the metrics used to evaluate integration are of high-quality:

They should be able to capture the key properties required for downstream tasks. For example, the standard cell-type based biological preservation metrics do not assess whether subtler biological differences, such as within-cell-type disease effects, are preserved.

Be cautious of potential biases within integration metric scores. - The scores may not directly correspond to the desired data property, being influenced by other factors, or certain models may be able to trick the metrics.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Tangram

**URL:** https://docs.scvi-tools.org/en/stable/user_guide/models/tangram.html

**Contents:**
- Tangram
- Contents
- Tangram#
- Overview#

Tangram [Biancalani et al., 2021] (Python class Tangram) maps single-cell RNA-seq data to spatial data, permitting deconvolution of cell types in spatial data like Visium.

This is a reimplementation of Tangram, which can originally be found here.

Tangram learns a matrix \(M\) with shape (\(n_{sc} \times n_{sp}\)), in which each row sums to 1. Thus this matrix can be viewed as a map from single cells to the spatial observations.

Spatial mapping with Tangram

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---
