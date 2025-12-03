# Scvelo-Complete - Other

**Pages:** 3

---

## scvelo.get_df — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.get_df.html

**Contents:**
- scvelo.get_df

Get dataframe for a specified adata key.

Return values for specified key (in obs, var, obsm, varm, obsp, varp, uns, or layers) as a dataframe.

data (AnnData) – AnnData object or a numpy array to get values from.

keys (Union[str, List[str], None]) – Keys from .var_names, .obs_names, .var, .obs, .obsm, .varm, .obsp, .varp, .uns, or .layers.

layer (Optional[str]) – Layer of adata to use as expression values.

index (Optional[List]) – List to set as index.

columns (Optional[List]) – List to set as columns names.

sort_values (Optional[bool]) – Wether to sort values by first column (sort_values=True) or a specified column.

dropna (Literal['all', 'any']) – Drop columns/rows that contain NaNs in all (‘all’) or in any entry (‘any’).

precision (Optional[int]) – Set precision for pandas dataframe.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (python):
```python
pd.DataFrame
```

---

## Release Notes — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/release_notes.html

**Contents:**
- Release Notes
- Version 0.2.5 Oct 14, 2022
- Version 0.2.4 Aug 26, 2021
- Version 0.2.3 Feb 13, 2021
- Version 0.2.2 July 22, 2020
- Version 0.2.1 May 28, 2020
- Version 0.2.0 May 12, 2020
- Version 0.1.20 Sep 5, 2019
- Version 0.1.14 Dec 7, 2018
- Version 0.1.11 Oct 27, 2018
- Version 0.1.8 Sep 12, 2018
- Version 0.1.5 Sep 4, 2018
- Version 0.1.2 Aug 21, 2018

Catch non-positive parameter values and raise a ValueError if necessary (PR 614).

get_mean_var uses the same size parameter for mean and variance (PR 698).

filter_genes now works with adata.layers[‘unspliced’] being sparse and adata.layers[‘spliced’] dense (PR 537).

show_proportions actually considers the layer “ambiguous” if present (PR 587).

Fix calculation of Pearson’s correlation in csr_vcorrcoef (PR 679).

Fix get_mean_var to work with sparse input and ignore_zeros=True (PR 698).

Fix bug in neighbor calculation (PR 797).

Fix optimization.py::get_weight to work with numeric, non-integer values (PR 839).

Fix inference with fit_scaling=False (PR 848).

Fix saving of velocity embedding stream (PR 900).

Fix Pandas’ display precison when passed to get_df (PR 907).

Landing page and two notebooks accompanying the perspectives manuscript at MSB.

New datasets: Gastrulation, bone marrow, and PBMCs.

Added vignettes accompanying the NBT manuscript.

Kinetic simulations with time-dependent rates.

New arguments for tl.velocity_embedding_stream (PR 492).

Introduced automated code formatting flake8 and isort (PR 360, PR 374).

tl.velocity_graph parallelized (PR 392).

legend_align_text parameter in pl.scatter for smart placing of labels without overlapping.

Save option for pl.proportions.

Pinned sphinx<4.0 and nbsphinx<0.8.7.

Fix IPython import at CLI.

tl.recover_dynamics: Multicore implementation thanks to M Klein, Y Schaelte, P Weiler

CI now runs on GitHub Actions

New utility functions:

utils.gene_info: Retrieve gene information from biothings client.

utils.convert_to_ensembl and utils.convert_to_gene_names: Converting ensembl IDs into gene names and vice versa.

tl.paga: PAGA graph with velocity-directed edges.

Correct identification of root cells in tl.latent_time thanks to M Lange

Correct usage of latent_time prior in tl.paga thanks to G Lubatti

Differential Kinetics

tl.differential_kinetic_test: introduced a statistical test to detect different kinetic regimes.

tl.rank_dynamical_genes: introduced a gene ranking by cluster-wise likelihoods.

tl.paga: introduced directed PAGA graph

pl.scatter enhancements: linear and polynomical fits, gradient coloring

pl.proportions: Pie and bar chart of spliced/unspliced proprtions.

GridSpec: multiplot environment.

tl.recover_dynamics: introduced a dynamical model inferring the full splicing kinetics, thereby identifying all kinetic rates of transcription, splicing and degradation.

tl.recover_latent_time: infers a shared latent time across all genes based on the learned splicing dynamics.

pl.scatter enhancements: multiplots, rugplot, linear and polynomial fits, density plots, etc.

pl.heatmap: heatmap / clustermap of genes along time coordinate sorted by expression along dynamics.

New attributes in pp.filter_genes: min_shared_counts and min_shared_genes.

Added fast neighbor search method: Hierarchical Navigable Small World graphs (HNSW)

New attriutes arrow_length and arrow_size for flexible adjustment of embedded velocities.

pl.velocity_graph: Scatter plot of embedding with cell-to-cell transition connectivities.

pl.velocity_embedding_stream: Streamplot visualization of velocities.

Improve visualization of embedded single cell velocities (autosize, colors etc.)

tl.cell_fate: compute cell-specific terminal state likelihood

New attribute approx=True in tl.velocity_graph to enable approximate graph computation by performing cosine correlations on PCA space.

Automatically detect whether data is already preprocessed.

settings.set_figure_params(): adjust matplotlib defaults for beautified plots

improved default point and arrow sizes; improved quiver autoscale

enable direct plotting of

tl.velocity_confidence: Added two confidence measures ‘velocity_confidence’ and ‘velocity_confidence_transition’.

tl.rank_velocity_genes: Added functionality to rank genes for velocity characterizing groups using a t-test.

New attribute perc in tl.velocity enables extreme quantile fit, e.g. set perc=95.

New attribute groups in tl.velocity enables velocity estimation only on a subset of the data.

Improved tl.transition_matrix by incorporating self-loops via self_transitions=True and state changes that have negative correlation with velocity (opposite direction) via use_negative_cosines=True

utils.merge to merge to AnnData objects such as already existing AnnData and newly generated Loom File.

support saving plots as pdf, png etc.

support multiple colors and layers

quiver autoscaling for velocity plots

attributes added: figsize and dpi

filter_and_normalize() instead of recipe_velocity()

normalization of layers is done automatically when computing moments

terminal_states: computes root and end points via eigenvalue decomposition thanks to M Lange

Support writing loom files

Support both dense and sparse layers

Added pp.recipe_velocity()

First alpha release of scvelo.

© Copyright 2024, Theislab.

---

## scvelo.set_figure_params — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.set_figure_params.html

**Contents:**
- scvelo.set_figure_params

Set resolution/size, styling and format of figures.

style (str (default: None)) – Init default values for matplotlib.rcParams suited for scvelo or scanpy. Use None for the default matplotlib values.

dpi (int (default: None)) – Resolution of rendered figures - affects the size of figures in notebooks.

dpi_save (int (default: None)) – Resolution of saved figures. This should typically be higher to achieve publication quality.

frameon (bool (default: None)) – Add frames and axes labels to scatter plots.

vector_friendly (bool (default: True)) – Plot scatter plots using png backend even when exporting as pdf or svg.

transparent (bool (default: True)) – Save figures with transparent back ground. Sets rcParams[‘savefig.transparent’].

fontsize (int (default: 14)) – Set the fontsize for several rcParams entries.

figsize ([float, float] (default: None)) – Width and height for default figure size.

color_map (str (default: None)) – Convenience method for setting the default color map.

facecolor (str (default: None)) – Sets backgrounds rcParams[‘figure.facecolor’] and rcParams[‘axes.facecolor’] to facecolor.

format (str (default: ‘pdf’)) – This sets the default format for saving figures: file_format_figs.

ipython_format (list of str (default: ‘png2x’)) – Only concerns the notebook/IPython environment; see IPython.core.display.set_matplotlib_formats for more details.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (python):
```python
matplotlib.rcParams
```

---
