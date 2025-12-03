# Scvelo-Complete - Getting Started

**Pages:** 6

---

## scVelo - RNA velocity generalized through dynamical modeling — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/index.html

**Contents:**
- scVelo - RNA velocity generalized through dynamical modeling
- scVelo’s key applications
- Citing scVelo
- Support

Philipp Weiler: lead developer since 2021, maintainer

Volker Bergen: lead developer 2018-2021, initial conception

scVelo is a scalable toolkit for RNA velocity analysis in single cells; RNA velocity enables the recovery of directed dynamic information by leveraging splicing kinetics [Manno et al., 2018]. scVelo collects different methods for inferring RNA velocity using an expectation-maximization framework [Bergen et al., 2020] or metabolically labeled transcripts [Weiler et al., 2024].

estimate RNA velocity to study cellular dynamics.

identify putative driver genes and regimes of regulatory changes.

infer a latent time to reconstruct the temporal sequence of transcriptomic events.

estimate reaction rates of transcription, splicing and degradation.

use statistical tests, e.g., to detect different kinetics regimes.

If you include or rely on scVelo when publishing research, please adhere to the following citation guide:

EM and steady-state model

If you use the EM (dynamical) or steady-state model, cite

RNA velocity inference through metabolic labeling information

If you use the implemented method for estimating RNA velocity from metabolic labeling information, cite

Found a bug or would like to see a feature implemented? Feel free to submit an issue. Have a question or would like to start a new discussion? Head over to GitHub discussions. Your help to improve scVelo is highly appreciated.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (unknown):
```unknown
@article{Bergen2020,
    title = {Generalizing RNA velocity to transient cell states through dynamical modeling},
    volume = {38},
    ISSN = {1546-1696},
    url = {http://dx.doi.org/10.1038/s41587-020-0591-3},
    DOI = {10.1038/s41587-020-0591-3},
    number = {12},
    journal = {Nature Biotechnology},
    publisher = {Springer Science and Business Media LLC},
    author = {Bergen, Volker and Lange, Marius and Peidli, Stefan and Wolf, F. Alexander and Theis, Fabian J.},
    year = {2020},
    month = aug,
    pages = {1408-1414}
}
```

Example 2 (unknown):
```unknown
@article{Weiler2024,
    author = {Weiler, Philipp and Lange, Marius and Klein, Michal and Pe'er, Dana and Theis, Fabian},
    publisher = {Springer Science and Business Media LLC},
    url = {http://dx.doi.org/10.1038/s41592-024-02303-9},
    doi = {10.1038/s41592-024-02303-9},
    issn = {1548-7105},
    journal = {Nature Methods},
    month = jun,
    number = {7},
    pages = {1196-1205},
    title = {CellRank 2: unified fate mapping in multiview single-cell data},
    volume = {21},
    year = {2024},
}
```

---

## Installation — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/installation.html

**Contents:**
- Installation
- PyPI
- Development Version
- Dependencies
- Jupyter Notebook

scVelo requires Python 3.6 or later. We recommend to use Miniconda.

Install scVelo from PyPI using:

-U is short for --upgrade. If you get a Permission denied error, use pip install -U scvelo --user instead.

To work with the latest development version, install from GitHub using:

-e is short for --editable and links the package to the original cloned location such that pulled changes are also reflected in the environment.

To contribute to scVelo, cd into the cloned directory and install the latest packages required for development together with the pre-commit hooks:

anndata - annotated data object.

scanpy - toolkit for single-cell analysis.

numpy, scipy, pandas, scikit-learn, matplotlib.

Parts of scVelo (directed PAGA and Louvain modularity) require (optional):

Using fast neighbor search via hnswlib further requires (optional):

To run the tutorials in a notebook locally, please install:

and run jupyter notebook in the terminal. If you get the error Not a directory: 'xdg-settings', use jupyter notebook --no-browser instead and open the url manually (or use this bugfix).

If you run into issues, do not hesitate to approach us or raise a GitHub issue.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (unknown):
```unknown
pip install -U scvelo
```

Example 2 (unknown):
```unknown
Permission denied
```

Example 3 (unknown):
```unknown
pip install -U scvelo --user
```

Example 4 (unknown):
```unknown
pip install git+https://github.com/theislab/scvelo@main
```

Example 5 (unknown):
```unknown
git clone https://github.com/theislab/scvelo && cd scvelo
git checkout --track origin/main
pip install -e .
```

Example 6 (unknown):
```unknown
pip install -e ".[dev]"
pre-commit install
```

Example 7 (unknown):
```unknown
pip install igraph louvain
```

Example 8 (unknown):
```unknown
pip install pybind11 hnswlib
```

Example 9 (unknown):
```unknown
conda install notebook
```

Example 10 (unknown):
```unknown
jupyter notebook
```

Example 11 (unknown):
```unknown
Not a directory: 'xdg-settings'
```

Example 12 (unknown):
```unknown
jupyter notebook --no-browser
```

---

## Getting Started — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/getting_started.html

**Contents:**
- Getting Started
- scVelo workflow at a glance
  - Read your data
  - Basic preprocessing
  - Velocity Tools
  - Visualization

Here, you will be briefly guided through the basics of how to use scVelo. Once you are set, the following tutorials go straight into analysis of RNA velocity, latent time, driver identification and many more.

First of all, the input data for scVelo are two count matrices of pre-mature (unspliced) and mature (spliced) abundances, which can be obtained from standard sequencing protocols, using the velocyto or kallisto counting pipeline.

Import Scanpy and scvelo as:

For beautified visualization you can change the matplotlib settings to our defaults with:

Read your data file (loom, h5ad, csv, …) using:

which stores the data matrix (adata.X), annotation of cells / observations (adata.obs) and genes / variables (adata.var), unstructured annotation such as graphs (adata.uns) and additional data layers where spliced and unspliced counts are stored (adata.layers) .

If you already have an existing preprocessed adata object you can simply merge the spliced/unspliced counts via:

If you do not have a datasets yet, you can still play around using one of the in-built datasets, e.g.:

The typical workflow consists of subsequent calls of preprocessing (scv.pp.*), analysis tools (scv.tl.*) and plotting (scv.pl.*).

After basic preprocessing (gene selection and normalization), we compute the first- and second-order moments (means and uncentered variances) for velocity estimation:

The core of the software is the efficient and robust estimation of velocities, obtained with:

The velocities are vectors in gene expression space obtained by solving a stochastic model of transcriptional dynamics. The solution to the deterministic model is obtained by setting mode='deterministic'.

The solution to the dynamical model is obtained by setting mode='dynamical', which requires to run scv.tl.recover_dynamics(adata, **params) beforehand.

The velocities are stored in adata.layers just like the count matrices.

The velocities are projected into a lower-dimensional embedding by translating them into likely cell transitions. That is, for each velocity vector we find the likely cell transitions that are in accordance with that direction. The probabilities of one cell transitioning into another cell are computed using cosine correlation (between the potential cell transition and the velocity vector) and are stored in a matrix denoted as velocity graph:

Finally, the velocities can be projected and visualized in any embedding (e.g. UMAP) on single cell level, as gridlines, or as streamlines:

For every tool module there is a plotting counterpart, which allows you to examine your results in detail, e.g.:

© Copyright 2024, Theislab.

**Examples:**

Example 1 (python):
```python
import scanpy as sc
import scvelo as scv
```

Example 2 (unknown):
```unknown
scv.set_figure_params()
```

Example 3 (python):
```python
adata = sc.read(filename, cache=True)
```

Example 4 (python):
```python
adata.layers
```

Example 5 (python):
```python
ldata = sc.read(filename.loom, cache=True)
adata = scv.utils.merge(adata, ldata)
```

Example 6 (python):
```python
adata = scv.datasets.pancreas()
```

Example 7 (python):
```python
scv.pp.filter_and_normalize(adata, **params)
scv.pp.moments(adata, **params)
```

Example 8 (python):
```python
scv.tl.velocity(adata, mode='stochastic', **params)
```

Example 9 (unknown):
```unknown
mode='deterministic'
```

Example 10 (unknown):
```unknown
mode='dynamical'
```

Example 11 (python):
```python
scv.tl.recover_dynamics(adata, **params)
```

Example 12 (python):
```python
adata.layers
```

Example 13 (python):
```python
scv.tl.velocity_graph(adata, **params)
```

Example 14 (python):
```python
scv.pl.velocity_embedding(adata, basis='umap', **params)
scv.pl.velocity_embedding_grid(adata, basis='umap', **params)
scv.pl.velocity_embedding_stream(adata, basis='umap', **params)
```

Example 15 (python):
```python
scv.pl.velocity(adata, var_names=['gene_A', 'gene_B'], **params)
scv.pl.velocity_graph(adata, **params)
```

---

## Other Vignettes — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/vignettes/index.html

**Contents:**
- Other Vignettes
- Example Datasets
- Nature Biotech Figures

NBT Cover | cover | notebook

Fig.1 Concept | figure | notebook

Fig.2 Dentate Gyrus | figure | notebook

Fig.3 Pancreas | figure | notebook

Suppl. Figures | figure | notebook | runtime

All notebooks are deposited at GitHub. Found a bug? Feel free to submit an issue.

© Copyright 2024, Theislab.

---

## About scVelo — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/about.html

**Contents:**
- About scVelo
- RNA velocity models

Measuring gene activity in individual cells requires destroying these cells to read out their content, making it challenging to study dynamic processes and to learn about cellular decision making. The introduction of RNA velocity by La Manno et al. (Nature, 2018) has enabled the recovery of directed dynamic information by leveraging the fact that newly transcribed, unspliced pre-mRNAs and mature, spliced mRNAs can be distinguished in common single-cell RNA-seq protocols, the former detectable by the presence of introns. This concept of measuring not only gene activity, but also their changes in individual cells (RNA velocity), has opened up new ways of studying cellular differentiation. The originally proposed framework obtains velocities as the deviation of the observed ratio of spliced and unspliced mRNA from an inferred steady state. Errors in velocity estimates arise if the central assumptions of a common splicing rate and the observation of the full splicing dynamics with steady-state mRNA levels are violated.

With scVelo, developed by Bergen et al. (Nature Biotechnology, 2020), these restrictions are addressed by solving the full transcriptional dynamics of splicing kinetics using a likelihood-based dynamical model. This generalizes RNA velocity to a wide variety of systems comprising transient cell states, which are common in development and in response to perturbations. Further, scVelo infers gene-specific rates of transcription, splicing and degradation, and recovers the latent time of the underlying cellular processes. This latent time represents the cell’s internal clock and approximates the real time experienced by cells as they differentiate, based only on its transcriptional dynamics. Moreover, scVelo identifies regimes of regulatory changes such as stages of cell fate commitment and, therein, systematically detects putative driver genes.

With RNA velocity, inference of directional trajectories is explored by connecting measurements to the underlying mRNA splicing kinetics: Transcriptional induction for a particular gene results in an increase of (newly transcribed) precursor unspliced mRNAs while, conversely, repression or absence of transcription results in a decrease of unspliced mRNAs. Hence, by distinguishing unspliced from spliced mRNA, the change of mRNA abundance (RNA velocity) can be approximated. The combination of velocities across mRNAs can then be used to estimate the future state of an individual cell.

RNA velocity estimation can currently be tackled with three existing approaches:

steady-state / deterministic model (using steady-state residuals)

stochastic model (using second-order moments),

dynamical model (using a likelihood-based framework).

The steady-state / deterministic model, as being used in velocyto, estimates velocities as follows: Under the assumption that transcriptional phases (induction and repression) last sufficiently long to reach a steady-state equilibrium (active and inactive), velocities are quantified as the deviation of the observed ratio from its steady-state ratio. The equilibrium mRNA levels are approximated with a linear regression on the presumed steady states in the lower and upper quantiles. This simplification makes two fundamental assumptions: a common splicing rate across genes and steady-state mRNA levels to be reflected in the data. It can lead to errors in velocity estimates and cellular states as the assumptions are often violated, in particular when a population comprises multiple heterogeneous subpopulation dynamics.

The stochastic model aims to better capture the steady states. By treating transcription, splicing and degradation as probabilistic events, the resulting Markov process is approximated by moment equations. By including second-order moments, it exploits not only the balance of unspliced to spliced mRNA levels but also their covariation. It has been demonstrated on the endocrine pancreas that stochasticity adds valuable information, overall yielding higher consistency than the deterministic model, while remaining as efficient in computation time.

The dynamical model (most powerful while computationally most expensive) solves the full dynamics of splicing kinetics for each gene. It thereby adapts RNA velocity to widely varying specifications such as non-stationary populations, as does not rely on the restrictions of a common splicing rate or steady states to be sampled.

The splicing dynamics

is solved in a likelihood-based expectation-maximization framework, by iteratively estimating the parameters of reaction rates and latent cell-specific variables, i.e. transcriptional state k and cell-internal latent time t.

It thereby aims to learn the unspliced/spliced phase trajectory. Four transcriptional states are modeled to account for all possible configurations of gene activity: two dynamic transient states (induction and repression) and two steady states (active and inactive) potentially reached after each dynamic transition.

In the expectation step, for a given model estimate of the unspliced/spliced phase trajectory, a latent time is assigned to an observed mRNA value by minimizing its distance to the phase trajectory. The transcriptional states are then assigned by associating a likelihood to the respective segments on the phase trajectory (induction, repression, active and inactive steady states). In the maximization step, the overall likelihood is then optimized by updating the parameters of reaction rates.

The model yields more consistent velocity estimates and better identification of transcriptional states. It further enables the systematic identification of dynamics-driving genes in a likelihood-based way, thereby finding the key drivers that govern cell fate transitions. Moreover, the dynamical model infers a universal cell-internal latent time shared across genes that enables relating genes and identifying regimes of transcriptional changes.

For best results and above-described additional insights, we recommend using the dynamical model. If runtime is of importance, the stochastic model is advised to be used as it very efficiently approximates the dynamical model, taking few minutes on 30k cells. The dynamical yet can take up to one hour, however, enhancing efficiency is in progress.

See Bergen et al. (2020) for a detailed exposition of the methods.

© Copyright 2024, Theislab.

---

## Challenges and Perspectives — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/perspectives/index.html

**Contents:**
- Challenges and Perspectives
- Potential pitfalls
- Kinetic parameter analysis

This page complements our manuscript Bergen et al. (MSB, 2021) RNA velocity - Current challenges and future perspectives

We provide several examples to discuss potential pitfalls of current RNA velocity modeling approaches, and provide guidance on how the ensuing challenges may be addressed. Our aspiration is to suggest promising future directions and to stimulate a communities effort on further model extensions.

In the following, you find two vignettes with several use cases, as well as an in-depth analysis of time-dependent kinetic rate parameters.

This notebook reproduces Fig. 2 with several use cases, including multiple kinetics in Dentate Gyrus, transcriptional boost in erythroid lineage, and misleading arrow projections in mature PBMCs.

Notebook: Perspectives

This notebook reproduces Fig. 3, where we demonstrate how time-variable kinetic rates shape the curvature patterns of gene activation.

Notebook: Kinetic parameter analysis

© Copyright 2024, Theislab.

---
