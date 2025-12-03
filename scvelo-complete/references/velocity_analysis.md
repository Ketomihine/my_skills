# Scvelo-Complete - Velocity Analysis

**Pages:** 19

---

## scvelo.tl.paga — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.paga.html

**Contents:**
- scvelo.tl.paga

PAGA graph with velocity-directed edges.

Mapping out the coarse-grained connectivity structures of complex manifolds [Wolf et al., 2019]. By quantifying the connectivity of partitions (groups, clusters) of the single-cell graph, partition-based graph abstraction (PAGA) generates a much simpler abstracted graph (PAGA graph) of partitions, in which edge weights represent confidence in the presence of connections.

adata (AnnData) – An annotated data matrix.

groups (key for categorical in adata.obs, optional (default: ‘louvain’)) – You can pass your predefined groups by choosing any categorical annotation of observations (adata.obs).

vkey (str or None (default: None)) – Key for annotations of observations/cells or variables/genes.

use_time_prior (str or bool, optional (default: True)) – Obs key for pseudo-time values. If True, ‘velocity_pseudotime’ is used if available.

root_key (str or bool, optional (default: None)) – Obs key for root states.

end_key (str or bool, optional (default: None)) – Obs key for end states.

threshold_root_end_prior (float (default: 0.9)) – Threshold for root and final states priors, to be in the range of [0,1]. Values above the threshold will be considered as terminal and included as prior.

minimum_spanning_tree (bool, optional (default: True)) – Whether to prune the tree such that a path from A-to-B is removed if another more confident path exists.

copy (bool, optional (default: False)) – Copy adata before computation and return a copy. Otherwise, perform computation inplace and return None.

connectivities (.uns) – The full adjacency matrix of the abstracted graph, weights correspond to confidence in the connectivities of partitions. connectivities_tree (.uns) – The adjacency matrix of the tree-like subgraph that best explains the topology. transitions_confidence (.uns) – The adjacency matrix of the abstracted directed graph, weights correspond to confidence in the transitions between partitions.

connectivities (.uns) – The full adjacency matrix of the abstracted graph, weights correspond to confidence in the connectivities of partitions.

connectivities_tree (.uns) – The adjacency matrix of the tree-like subgraph that best explains the topology.

transitions_confidence (.uns) – The adjacency matrix of the abstracted directed graph, weights correspond to confidence in the transitions between partitions.

© Copyright 2024, Theislab.

---

## scvelo.pl.velocity_graph — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pl.velocity_graph.html

**Contents:**
- scvelo.pl.velocity_graph

Plot of the velocity graph.

Velocity graph with connectivities (dashed) and transitions (solid/arrows).

Annotated data matrix.

Whether to show transitions from velocity graph or neighbor connectivities.

Number of neighbors to be included for generating connectivity / velocity graph.

Whether to display arrows instead of edges. Recommended to be used only on a cluster by setting groups parameter.

Size of the arrow heads.

Threshold below which values are set to zero.

Edge color. Can be a single color or a sequence of colors with the same length as edgelist. Color can be string or rgb (or rgba) tuple of floats from 0-1. If numeric values are specified they will be mapped to colors using the edge_cmap and edge_vmin,edge_vmax parameters.

Whether or not to plot edges on top.

basis: str or list of str (default: None) Key for embedding. If not specified, use ‘umap’, ‘tsne’ or ‘pca’ (ordered by preference).

Key for velocity / steady-state ratio to be visualized.

Key for annotations of observations/cells or variables/genes

Use raw attribute of adata if present.

Specify the layer for color.

String denoting matplotlib color map.

Whether to show colorbar.

Colors to use for plotting groups (categorical annotation).

Set blending - 0 transparent to 1 opaque.

Scaling factor for the width of occurring lines.

Color of lines from velocity fits, linear fits and polynomial fits

Specify percentile for continuous coloring.

Restrict to a few categories in categorical observation annotation. Multiple categories can be passed as list with [‘cluster_1’, ‘cluster_3’], or as string with ‘cluster_1, cluster_3’.

For continuous annotations used as color parameter, plot data points with higher values on top of others.

For instance, [‘1,2’, ‘2,3’].

Location of legend, either ‘on data’, ‘right margin’ or valid keywords for matplotlib.legend.

Legend font weight. A numeric value in range 0-1000 or a string. Defaults to ‘bold’ if legend_loc = ‘on data’, otherwise to ‘normal’. Available are [‘light’, ‘normal’, ‘medium’, ‘semibold’, ‘bold’, ‘heavy’, ‘black’].

Line width of the legend font outline in pt. Draws a white outline using the path effect withStroke.

Aligns the positions of the legend texts. Set the axis along which the best alignment should be determined. This can be ‘y’ or True (vertically), ‘x’ (horizontally), or ‘xy’ (best alignment in both directions).

Adjust the width of the space right of each plotting panel.

Adjust the width of the space left of each plotting panel.

Provide title for panels either as, e.g. [“title1”, “title2”, …].

Restrict x-limits of the axis.

Restrict y-limits of the axis.

Whether to show density of values along x and y axes. Color of the density plot can also be passed as str.

Whether to add assignments to the model curve. Color of the assignments can also be passed as str.

Whether to add linear regression fit to the data points. Color of the line can also be passed as str. Fitting with or without an intercept by passing ‘intercept’ or ‘no_intercept’. A colored regression line with intercept is obtained with ‘intercept, blue’.

Whether to add polynomial fit to the data points. Color of the polyfit plot can also be passed as str. The degree of the polynomial fit can be passed as int (default is 2 for quadratic fit). Fitting with or without an intercept by passing ‘intercept’ or ‘no_intercept’. A colored regression line with intercept is obtained with ‘intercept, blue’.

If categorical observation annotation (e.g. ‘clusters’) is given, a rugplot is attached to the x-axis showing the data membership to each of the categories.

Text to be added to the plot, passed as str.

Text position. Default is [0.05, 0.95], positioning the text at top right corner.

A value between [-1, 1] to add (positive) and reduce (negative) figure margins.

Whether to show an outline around scatter plot dots. Alternatively a string of cluster names can be passed, e.g. ‘cluster_1, clusters_3’.

Width of the inner and outer outline

Inner and outer matplotlib color of the outline

If int is given, data is smoothed by convolution along the x-axis with kernel size n_convolve.

Whether to convolve/average the color values over the nearest neighbors. If int, it specifies number of neighbors.

Whether to rescale values for x, y to [0,1].

Boundaries for color rescaling, e.g. [0, 1], setting min/max values of the colorbar.

Key for .obsm or array with color gradients by categories.

Draw a frame around the scatter plot.

Number of panels per row.

Number of panels per column.

Adjust the width of the space between multiple panels.

Adjust the height of the space between multiple panels.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {‘.pdf’, ‘.png’, ‘.svg’}.

A matplotlib axes object. Only works if plotting a single component.

If show==False, the matplotlib.Axis object. This is a test.

© Copyright 2024, Theislab.

---

## scvelo.tl.terminal_states — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.terminal_states.html

**Contents:**
- scvelo.tl.terminal_states

Computes terminal states (root and end points).

The end points and root cells are obtained as stationary states of the velocity-inferred transition matrix and its transposed, respectively, which is given by left eigenvectors corresponding to an eigenvalue of 1, i.e.

Alternatively, we recommend to use cellrank.tl.terminal_states() providing an improved/generalized approach of identifying terminal states.

data (AnnData) – Annotated data matrix.

vkey (str (default: ‘velocity’)) – Name of velocity estimates to be used.

modality (str (default: ‘Ms’)) – Layer used to calculate terminal states.

groupby (str, list or np.ndarray (default: None)) – Key of observations grouping to consider. Only to be set, if each group is assumed to have a distinct lineage with an independent root and end point.

groups (str, list or np.ndarray (default: None)) – Groups selected to find terminal states on. Must be an element of .obs[groupby]. To be specified only for very distinct/disconnected clusters.

self_transitions (bool (default: False)) – Allow transitions from one node to itself.

eps (float (default: 1e-3)) – Tolerance for eigenvalue selection.

random_state (int or None (default: 0)) – Seed used by the random number generator. If None, use the RandomState instance by np.random.

copy (bool (default: False)) – Return a copy instead of writing to data.

**kwargs – Passed to scvelo.tl.transition_matrix(), e.g. basis, weight_diffusion.

root_cells (.obs) – sparse matrix with transition probabilities. end_points (.obs) – sparse matrix with transition probabilities.

root_cells (.obs) – sparse matrix with transition probabilities.

end_points (.obs) – sparse matrix with transition probabilities.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (python):
```python
scv.tl.terminal_states(adata)
scv.pl.scatter(adata, color=["root_cells", "end_points"])
```

Example 2 (unknown):
```unknown
cellrank.tl.terminal_states()
```

---

## scvelo.pl.velocity_embedding — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pl.velocity_embedding.html

**Contents:**
- scvelo.pl.velocity_embedding

Scatter plot of velocities on the embedding.

Annotated data matrix.

Amount of velocities to show - 0 none to 1 all

Length of velocities in the embedding.

basis: str or list of str (default: None) Key for embedding. If not specified, use ‘umap’, ‘tsne’ or ‘pca’ (ordered by preference).

Key for velocity / steady-state ratio to be visualized.

Key for annotations of observations/cells or variables/genes

Use raw attribute of adata if present.

Specify the layer for color.

String denoting matplotlib color map.

Whether to show colorbar.

Colors to use for plotting groups (categorical annotation).

Set blending - 0 transparent to 1 opaque.

Scaling factor for the width of occurring lines.

Color of lines from velocity fits, linear fits and polynomial fits

Specify percentile for continuous coloring.

Restrict to a few categories in categorical observation annotation. Multiple categories can be passed as list with [‘cluster_1’, ‘cluster_3’], or as string with ‘cluster_1, cluster_3’.

For continuous annotations used as color parameter, plot data points with higher values on top of others.

For instance, [‘1,2’, ‘2,3’].

Location of legend, either ‘on data’, ‘right margin’ or valid keywords for matplotlib.legend.

Legend font weight. A numeric value in range 0-1000 or a string. Defaults to ‘bold’ if legend_loc = ‘on data’, otherwise to ‘normal’. Available are [‘light’, ‘normal’, ‘medium’, ‘semibold’, ‘bold’, ‘heavy’, ‘black’].

Line width of the legend font outline in pt. Draws a white outline using the path effect withStroke.

Aligns the positions of the legend texts. Set the axis along which the best alignment should be determined. This can be ‘y’ or True (vertically), ‘x’ (horizontally), or ‘xy’ (best alignment in both directions).

Adjust the width of the space right of each plotting panel.

Adjust the width of the space left of each plotting panel.

Provide title for panels either as, e.g. [“title1”, “title2”, …].

Restrict x-limits of the axis.

Restrict y-limits of the axis.

Whether to show density of values along x and y axes. Color of the density plot can also be passed as str.

Whether to add assignments to the model curve. Color of the assignments can also be passed as str.

Whether to add linear regression fit to the data points. Color of the line can also be passed as str. Fitting with or without an intercept by passing ‘intercept’ or ‘no_intercept’. A colored regression line with intercept is obtained with ‘intercept, blue’.

Whether to add polynomial fit to the data points. Color of the polyfit plot can also be passed as str. The degree of the polynomial fit can be passed as int (default is 2 for quadratic fit). Fitting with or without an intercept by passing ‘intercept’ or ‘no_intercept’. A colored regression line with intercept is obtained with ‘intercept, blue’.

If categorical observation annotation (e.g. ‘clusters’) is given, a rugplot is attached to the x-axis showing the data membership to each of the categories.

Text to be added to the plot, passed as str.

Text position. Default is [0.05, 0.95], positioning the text at top right corner.

A value between [-1, 1] to add (positive) and reduce (negative) figure margins.

Whether to show an outline around scatter plot dots. Alternatively a string of cluster names can be passed, e.g. ‘cluster_1, clusters_3’.

Width of the inner and outer outline

Inner and outer matplotlib color of the outline

If int is given, data is smoothed by convolution along the x-axis with kernel size n_convolve.

Whether to convolve/average the color values over the nearest neighbors. If int, it specifies number of neighbors.

Whether to rescale values for x, y to [0,1].

Boundaries for color rescaling, e.g. [0, 1], setting min/max values of the colorbar.

Key for .obsm or array with color gradients by categories.

Draw a frame around the scatter plot.

Number of panels per row.

Number of panels per column.

Adjust the width of the space between multiple panels.

Adjust the height of the space between multiple panels.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {‘.pdf’, ‘.png’, ‘.svg’}.

A matplotlib axes object. Only works if plotting a single component.

matplotlib.Axis if show==False

© Copyright 2024, Theislab.

---

## scvelo.tl.rank_velocity_genes — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.rank_velocity_genes.html

**Contents:**
- scvelo.tl.rank_velocity_genes

Rank genes for velocity characterizing groups.

This applies a differential expression test (Welch t-test with overestimated variance to be conservative) on velocity expression, to find genes in a cluster that show dynamics that is transcriptionally regulated differently compared to all other clusters (e.g. induction in that cluster and homeostasis in remaining population). If no clusters are given, it priorly computes velocity clusters by applying louvain modularity on velocity expression.

data (AnnData) – Annotated data matrix.

vkey (str (default: ‘velocity’)) – Key of velocities computed in tl.velocity

n_genes (int, optional (default: 100)) – The number of genes that appear in the returned tables.

groupby (str, list or np.ndarray (default: None)) – Key of observations grouping to consider.

match_with (str or None (default: None)) – adata.obs key to separatively rank velocities on.

resolution (str or None (default: None)) – Resolution for louvain modularity.

min_counts (float (default: None)) – Minimum count of genes for consideration.

min_r2 (float (default: None)) – Minimum r2 value of genes for consideration.

min_corr (float (default: None)) – Minimum Spearmans correlation coefficient between spliced and unspliced.

min_dispersion (float (default: None)) – Minimum dispersion norm value of genes for consideration.

min_likelihood (float between 0 and 1 or None (default: None)) – Only rank velocity of genes with a likelihood higher than min_likelihood.

copy (bool (default: False)) – Return a copy instead of writing to data.

rank_velocity_genes (.uns) – Structured array to be indexed by group id storing the gene names. Ordered according to scores. velocity_score (.var) – Storing the score for each gene for each group. Ordered according to scores.

rank_velocity_genes (.uns) – Structured array to be indexed by group id storing the gene names. Ordered according to scores.

velocity_score (.var) – Storing the score for each gene for each group. Ordered according to scores.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (python):
```python
scv.tl.rank_velocity_genes(adata, groupby="clusters")
scv.pl.scatter(adata, basis=adata.uns["rank_velocity_genes"]["names"]["Beta"][:3])
pd.DataFrame(adata.uns["rank_velocity_genes"]["names"]).head()
```

---

## scvelo.tl.velocity_graph — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.velocity_graph.html

**Contents:**
- scvelo.tl.velocity_graph

Computes velocity graph based on cosine similarities.

The cosine similarities are computed between velocities and potential cell state transitions, i.e. it measures how well a corresponding change in gene expression \(\delta_{ij} = x_j - x_i\) matches the predicted change according to the velocity vector \(\nu_i\),

data (AnnData) – Annotated data matrix.

vkey (str (default: ‘velocity’)) – Name of velocity estimates to be used.

xkey (str (default: ‘Ms’)) – Layer key to extract count data from.

tkey (str (default: None)) – Observation key to extract time data from.

basis (str (default: None)) – Basis / Embedding to use.

n_neighbors (int or None (default: None)) – Use fixed number of neighbors or do recursive neighbor search (if None).

n_recurse_neighbors (int (default: None)) – Number of recursions for neighbors search. Defaults to 2 if mode_neighbors is ‘distances’, and 1 if mode_neighbors is ‘connectivities’.

random_neighbors_at_max (int or None (default: None)) – If number of iterative neighbors for an individual cell is higher than this threshold, a random selection of such are chosen as reference neighbors.

sqrt_transform (bool (default: False)) – Whether to variance-transform the cell states changes and velocities before computing cosine similarities.

gene_subset (list of str, subset of adata.var_names or None`(default: `None)) – Subset of genes to compute velocity graph on exclusively.

compute_uncertainties (bool (default: None)) – Whether to compute uncertainties along with cosine correlation.

approx (bool or None (default: None)) – If True, first 30 pc’s are used instead of the full count matrix

mode_neighbors (‘str’ (default: ‘distances’)) – Determines the type of KNN graph used. Options are ‘distances’ or ‘connectivities’. The latter yields a symmetric graph.

copy (bool (default: False)) – Return a copy instead of writing to adata.

n_jobs (int or None (default: None)) – Number of parallel jobs.

backend (str (default: “loky”)) – Backend used for multiprocessing. See joblib.Parallel for valid options.

show_progress_bar (bool) – Whether to show a progress bar.

velocity_graph – sparse matrix with correlations of cell state transitions with velocities

© Copyright 2024, Theislab.

**Examples:**

Example 1 (unknown):
```unknown
joblib.Parallel
```

---

## scvelo.tl.velocity_embedding — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.velocity_embedding.html

**Contents:**
- scvelo.tl.velocity_embedding

Projects the single cell velocities into any embedding.

Given normalized difference of the embedding positions

the projections are obtained as expected displacements with respect to the transition matrix \(\tilde \pi_{ij}\) as

data (AnnData) – Annotated data matrix.

basis (str (default: ‘tsne’)) – Which embedding to use.

vkey (str (default: ‘velocity’)) – Name of velocity estimates to be used.

scale (int (default: 10)) – Scale parameter of gaussian kernel for transition matrix.

self_transitions (bool (default: True)) – Whether to allow self transitions, based on the confidences of transitioning to neighboring cells.

use_negative_cosines (bool (default: True)) – Whether to project cell-to-cell transitions with negative cosines into negative/opposite direction.

direct_pca_projection (bool (default: None)) – Whether to directly project the velocities into PCA space, thus skipping the velocity graph.

retain_scale (bool (default: False)) – Whether to retain scale from high dimensional space in embedding.

autoscale (bool (default: True)) – Whether to scale the embedded velocities by a scalar multiplier, which simply ensures that the arrows in the embedding are properly scaled.

all_comps (bool (default: True)) – Whether to compute the velocities on all embedding components.

T (csr_matrix (default: None)) – Allows the user to directly pass a transition matrix.

copy (bool (default: False)) – Return a copy instead of writing to adata.

velocity_umap – coordinates of velocity projection on embedding (e.g., basis=’umap’)

© Copyright 2024, Theislab.

---

## scvelo.tl.velocity_clusters — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.velocity_clusters.html

**Contents:**
- scvelo.tl.velocity_clusters

Computes velocity clusters via louvain on velocities.

data (AnnData) – Annotated data matrix.

vkey (str (default: ‘velocity’)) – Key of velocities computed in tl.velocity

match_with (str (default: ‘clusters’)) – The number of genes that appear in the returned tables.

match_with – Match the names of the velocity clusters with the names of this key (.obs).

sort_by (str or None (default: ‘dpt_pseudotime’)) – Sort velocity clusters by this key (.obs).

resolution (float (default: 0.7)) – Resolution for louvain modularity.

min_likelihood (float between 0 and 1 or None (default: None)) – Only rank velocity of genes with a likelihood higher than min_likelihood.

copy (bool (default: False)) – Return a copy instead of writing to data.

velocity_clusters – Clusters obtained from applying louvain modularity on velocity expression.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (python):
```python
scv.tl.velocity_clusters(adata)
scv.pl.scatter(adata, color="velocity_clusters")
```

---

## scvelo.tl.velocity — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.velocity.html

**Contents:**
- scvelo.tl.velocity

Estimates velocities in a gene-specific manner.

The steady-state model [Manno et al., 2018] determines velocities by quantifying how observations deviate from a presumed steady-state equilibrium ratio of unspliced to spliced mRNA levels. This steady-state ratio is obtained by performing a linear regression restricting the input data to the extreme quantiles. By including second-order moments, the stochastic model [Bergen et al., 2020] exploits not only the balance of unspliced to spliced mRNA levels but also their covariation. By contrast, the likelihood-based dynamical model [Bergen et al., 2020] solves the full splicing kinetics and generalizes RNA velocity estimation to transient systems. It is also capable of capturing non-observed steady states.

data (AnnData) – Annotated data matrix.

vkey (str (default: ‘velocity’)) – Name under which to refer to the computed velocities for velocity_graph and velocity_embedding.

mode (‘deterministic’, ‘stochastic’ or ‘dynamical’ (default: ‘stochastic’)) – Whether to run the estimation using the steady-state/deterministic, stochastic or dynamical model of transcriptional dynamics. The dynamical model requires to run tl.recover_dynamics first.

fit_offset (bool (default: False)) – Whether to fit with offset for first order moment dynamics.

fit_offset2 (bool, (default: False)) – Whether to fit with offset for second order moment dynamics.

filter_genes (bool (default: True)) – Whether to remove genes that are not used for further velocity analysis.

groups (str, list (default: None)) – Subset of groups, e.g. [‘g1’, ‘g2’, ‘g3’], to which velocity analysis shall be restricted.

groupby (str, list or np.ndarray (default: None)) – Key of observations grouping to consider.

groups_for_fit (str, list or np.ndarray (default: None)) – Subset of groups, e.g. [‘g1’, ‘g2’, ‘g3’], to which steady-state fitting shall be restricted.

constrain_ratio (float or tuple of type float or None: (default: None)) – Bounds for the steady-state ratio.

use_raw (bool (default: False)) – Whether to use raw data for estimation.

use_latent_time (bool`or `None (default: None)) – Whether to use latent time as a regularization for velocity estimation.

perc (float (default: [5, 95])) – Percentile, e.g. 98, for extreme quantile fit.

min_r2 (float (default: 0.01)) – Minimum threshold for coefficient of determination

min_likelihood (float (default: None)) – Minimal likelihood for velocity genes to fit the model on.

r2_adjusted (bool (default: None)) – Whether to compute coefficient of determination on full data fit (adjusted) or extreme quantile fit (None)

use_highly_variable (bool (default: True)) – Whether to use highly variable genes only, stored in .var[‘highly_variable’].

copy (bool (default: False)) – Return a copy instead of writing to adata.

velocity (.layers) – velocity vectors for each individual cell velocity_genes, velocity_beta, velocity_gamma, velocity_r2 (.var) – parameters

velocity (.layers) – velocity vectors for each individual cell

velocity_genes, velocity_beta, velocity_gamma, velocity_r2 (.var) – parameters

© Copyright 2024, Theislab.

---

## scvelo.tl.velocity_confidence — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.velocity_confidence.html

**Contents:**
- scvelo.tl.velocity_confidence

Computes confidences of velocities.

data (AnnData) – Annotated data matrix.

vkey (str (default: ‘velocity’)) – Name of velocity estimates to be used.

copy (bool (default: False)) – Return a copy instead of writing to adata.

velocity_length (.obs) – Length of the velocity vectors for each individual cell

velocity_confidence (.obs) – Confidence for each cell

© Copyright 2024, Theislab.

**Examples:**

Example 1 (python):
```python
scv.tl.velocity_confidence(adata)
scv.pl.scatter(adata, color="velocity_confidence", perc=[2, 98])
```

---

## scvelo.tl.latent_time — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.latent_time.html

**Contents:**
- scvelo.tl.latent_time

Computes a gene-shared latent time.

Gene-specific latent timepoints obtained from the dynamical model are coupled to a universal gene-shared latent time, which represents the cell’s internal clock and is based only on its transcriptional dynamics.

data (AnnData) – Annotated data matrix

vkey (str (default: ‘velocity’)) – Name of velocity estimates to be used.

min_likelihood (float between 0 and 1 or None (default: .1)) – Minimal likelihood fitness for genes to be included to the weighting.

min_confidence (float between 0 and 1 (default: .75)) – Parameter for local coherence selection.

min_corr_diffusion (float between 0 and 1 or None (default: None)) – Only select genes that correlate with velocity pseudotime obtained from diffusion random walk on velocity graph.

weight_diffusion (float or None (default: None)) – Weight applied to couple latent time with diffusion-based velocity pseudotime.

root_key (str or None (default: ‘root_cells’)) – Key (.uns, .obs) of root cell to be used. If not set, it obtains root cells from velocity-inferred transition matrix.

end_key (str or None (default: None)) – Key (.obs) of end points to be used.

t_max (float or None (default: None)) – Overall duration of differentiation process. If not set, a overall transcriptional timescale of 20 hours is used as prior.

copy (bool (default: False)) – Return a copy instead of writing to adata.

latent_time – latent time from learned dynamics for each cell

© Copyright 2024, Theislab.

---

## scvelo.tl.differential_kinetic_test — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.differential_kinetic_test.html

**Contents:**
- scvelo.tl.differential_kinetic_test

Test to detect cell types / lineages with different kinetics.

Likelihood ratio test for differential kinetics to detect clusters/lineages that display kinetic behavior that cannot be sufficiently explained by a single model for the overall dynamics. Each cell type is tested whether an independent fit yields a significantly improved likelihood.

data (AnnData) – Annotated data matrix.

var_names (str, list of str (default: ‘velocity_genes)) – Names of variables/genes to use for the fitting.

groupby (str (default: None)) – Key of observations grouping to consider, e.g. ‘clusters’.

use_raw (bool (default: False)) – Whether to use raw data for estimation.

add_key (str (default: ‘fit’)) – Key to add to parameter names, e.g. ‘fit_t’ for fitted time.

copy (bool (default: None)) – Return a copy instead of writing to adata.

fit_pvals_kinetics (.varm) – P-values of competing kinetic for each group and gene fit_diff_kinetics (.var) – Groups that have differential kinetics for each gene.

fit_pvals_kinetics (.varm) – P-values of competing kinetic for each group and gene

fit_diff_kinetics (.var) – Groups that have differential kinetics for each gene.

© Copyright 2024, Theislab.

---

## scvelo.pl.velocity — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pl.velocity.html

**Contents:**
- scvelo.pl.velocity

Phase and velocity plot for set of genes.

The phase plot shows spliced against unspliced expressions with steady-state fit. Further the embedding is shown colored by velocity and expression.

adata (AnnData) – Annotated data matrix.

var_names (str or list of str (default: None)) – Which variables to show.

basis (str (default: ‘umap’)) – Key for embedding coordinates.

mode (‘stochastic’ or None (default: None)) – Whether to show show covariability phase portrait.

fits (str or list of str (default: [‘velocity’, ‘dynamics’])) – Which steady-state estimates to show.

layers (str or list of str (default: ‘all’)) – Which layers to show.

color (str, list of str or None (default: None)) – Key for annotations of observations/cells or variables/genes

color_map (str or tuple (default: [‘RdYlGn’, ‘gnuplot_r’])) – String denoting matplotlib color map. If tuple is given, first and latter color map correspond to velocity and expression, respectively.

perc (tuple, e.g. [2,98] (default: [2,98])) – Specify percentile for continuous coloring.

groups (str, list (default: None)) – Subset of groups, e.g. [‘g1’, ‘g2’], to which the plot shall be restricted.

groupby (str, list or np.ndarray (default: None)) – Key of observations grouping to consider.

legend_loc (str (default: 'none')) – Location of legend, either ‘on data’, ‘right margin’ or valid keywords for matplotlib.legend.

size (float (default: 5)) – Point size.

alpha (float (default: 1)) – Set blending - 0 transparent to 1 opaque.

fontsize (float (default: None)) – Label font size.

figsize (tuple (default: (7,5))) – Figure size.

dpi (int (default: 80)) – Figure dpi.

show (bool, optional (default: None)) – Show the plot, do not return axis.

save (bool or str, optional (default: None)) – If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {‘.pdf’, ‘.png’, ‘.svg’}.

ax (matplotlib.Axes, optional (default: None)) – A matplotlib axes object. Only works if plotting a single component.

ncols (int or None (default: None)) – Number of columns to arange multiplots into.

© Copyright 2024, Theislab.

---

## scvelo.tl.velocity_pseudotime — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.velocity_pseudotime.html

**Contents:**
- scvelo.tl.velocity_pseudotime

Computes a pseudotime based on the velocity graph.

Velocity pseudotime is a random-walk based distance measures on the velocity graph. After computing a distribution over root cells obtained from the velocity-inferred transition matrix, it measures the average number of steps it takes to reach a cell after start walking from one of the root cells. Contrarily to diffusion pseudotime, it implicitly infers the root cells and is based on the directed velocity graph instead of the similarity-based diffusion kernel.

adata (AnnData) – Annotated data matrix

vkey (str (default: ‘velocity’)) – Name of velocity estimates to be used.

groupby (str, list or np.ndarray (default: None)) – Key of observations grouping to consider.

groups (str, list or np.ndarray (default: None)) – Groups selected to find terminal states on. Must be an element of adata.obs[groupby]. Only to be set, if each group is assumed to have a distinct lineage with an independent root and end point.

root_key (int (default: None)) – Index of root cell to be used. Computed from velocity-inferred transition matrix if not specified.

end_key (int (default: None)) – Index of end point to be used. Computed from velocity-inferred transition matrix if not specified.

n_dcs (int (default: 10)) – The number of diffusion components to use.

use_velocity_graph (bool (default: True)) – Whether to use the velocity graph. If False, it uses the similarity-based diffusion kernel.

save_diffmap (bool (default: None)) – Whether to store diffmap coordinates.

return_model (bool (default: None)) – Whether to return the vpt object for further inspection.

**kwargs – Further arguments to pass to VPT (e.g. min_group_size, allow_kendall_tau_shift).

velocity_pseudotime – Velocity pseudotime obtained from velocity graph.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (python):
```python
scv.tl.velocity_pseudotime(adata)
scv.pl.scatter(adata, color="velocity_pseudotime", color_map="gnuplot")
```

---

## scvelo.tl.recover_dynamics — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.recover_dynamics.html

**Contents:**
- scvelo.tl.recover_dynamics

Recovers the full splicing kinetics of specified genes.

The model infers transcription rates, splicing rates, degradation rates, as well as cell-specific latent time and transcriptional states, estimated iteratively by expectation-maximization.

data (AnnData) – Annotated data matrix.

var_names (str, list of str (default: ‘velocity_genes’)) – Names of variables/genes to use for the fitting. If var_names=’velocity_genes’ but there is no column ‘velocity_genes’ in adata.var, velocity genes are estimated using the steady state model.

n_top_genes (int or None (default: None)) – Number of top velocity genes to use for the dynamical model.

max_iter (int (default: 10)) – Maximal iterations in the EM-Algorithm.

assignment_mode (str (default: projection)) – Determined how times are assigned to observations. If projection, observations are projected onto the model trajectory. Else uses an inverse approximating formula.

t_max (float, False or None (default: None)) – Total range for time assignments.

fit_scaling (bool or float or None (default: True)) – Whether to fit scaling between unspliced and spliced.

fit_time (bool or float or None (default: True)) – Whether to fit time or keep initially given time fixed.

fit_steady_states (bool or None (default: True)) – Whether to explicitly model and fit steady states (next to induction/repression)

fit_connected_states (bool or None (default: None)) – Restricts fitting to neighbors given by connectivities.

fit_basal_transcription (bool or None (default: None)) – Enables model to incorporate basal transcriptions.

use_raw (bool or None (default: None)) – if True, use .layers[‘sliced’], else use moments from .layers[‘Ms’]

load_pars (bool or None (default: None)) – Load parameters from past fits.

return_model (bool or None (default: True)) – Whether to return the model as :DynamicsRecovery: object.

plot_results (bool or None (default: False)) – Plot results after parameter inference.

steady_state_prior (list of bool or None (default: None)) – Mask for indices used for steady state regression.

add_key (str (default: ‘fit’)) – Key to add to parameter names, e.g. ‘fit_t’ for fitted time.

copy (bool (default: False)) – Return a copy instead of writing to adata.

n_jobs (int or None (default: None)) – Number of parallel jobs.

backend (str (default: “loky”)) – Backend used for multiprocessing. See joblib.Parallel for valid options.

show_progress_bar (bool) – Whether to show a progress bar.

adata – Updated AnnData with inferred parameters added to .var if copy=True. The inferred parameters are the transcription rates fit_alpha, splicing rates fit_beta, degradation rates fit_gamma, switching times fit_t_, variance scaling factor for unspliced and spliced counts, model likelihoods fit_likelihood, and the scaling factor to align gene-wise latent times to a universal latent time fit_alignment_scaling.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (unknown):
```unknown
joblib.Parallel
```

---

## scvelo.pl.velocity_embedding_stream — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pl.velocity_embedding_stream.html

**Contents:**
- scvelo.pl.velocity_embedding_stream

Stream plot of velocities on the embedding.

Annotated data matrix.

Controls the closeness of streamlines. When density = 2 (default), the domain is divided into a 60x60 grid, whereas density linearly scales this grid. Each cell in the grid can have, at most, one traversing streamline. For different densities in each direction, use a tuple (density_x, density_y).

Multiplication factor for scale in Gaussian kernel around grid point.

Minimum threshold for mass to be shown. It can range between 0 (all velocities) and 5 (large velocities only).

If set, mask small velocities below a percentile threshold (between 0 and 100).

Line width for streamplot.

The streamline color. If given an array, it must have the same shape as u and v.

Scaling factor for the arrow size.

Arrow style specification, ‘-|>’ or ‘->’.

Maximum length of streamline in axes coordinates.

Integrate the streamline in ‘forward’, ‘backward’ or ‘both’ directions.

Number of neighbors to consider around grid point.

Embedding coordinates. Using adata.obsm[‘X_umap’] per default.

Embedding velocity coordinates. Using adata.obsm[‘velocity_umap’] per default.

basis: str or list of str (default: None) Key for embedding. If not specified, use ‘umap’, ‘tsne’ or ‘pca’ (ordered by preference).

Key for velocity / steady-state ratio to be visualized.

Key for annotations of observations/cells or variables/genes

Use raw attribute of adata if present.

Specify the layer for color.

String denoting matplotlib color map.

Whether to show colorbar.

Colors to use for plotting groups (categorical annotation).

Set blending - 0 transparent to 1 opaque.

Scaling factor for the width of occurring lines.

Color of lines from velocity fits, linear fits and polynomial fits

Specify percentile for continuous coloring.

Restrict to a few categories in categorical observation annotation. Multiple categories can be passed as list with [‘cluster_1’, ‘cluster_3’], or as string with ‘cluster_1, cluster_3’.

For continuous annotations used as color parameter, plot data points with higher values on top of others.

For instance, [‘1,2’, ‘2,3’].

Location of legend, either ‘on data’, ‘right margin’ or valid keywords for matplotlib.legend.

Legend font weight. A numeric value in range 0-1000 or a string. Defaults to ‘bold’ if legend_loc = ‘on data’, otherwise to ‘normal’. Available are [‘light’, ‘normal’, ‘medium’, ‘semibold’, ‘bold’, ‘heavy’, ‘black’].

Line width of the legend font outline in pt. Draws a white outline using the path effect withStroke.

Aligns the positions of the legend texts. Set the axis along which the best alignment should be determined. This can be ‘y’ or True (vertically), ‘x’ (horizontally), or ‘xy’ (best alignment in both directions).

Adjust the width of the space right of each plotting panel.

Adjust the width of the space left of each plotting panel.

Provide title for panels either as, e.g. [“title1”, “title2”, …].

Restrict x-limits of the axis.

Restrict y-limits of the axis.

Whether to show density of values along x and y axes. Color of the density plot can also be passed as str.

Whether to add assignments to the model curve. Color of the assignments can also be passed as str.

Whether to add linear regression fit to the data points. Color of the line can also be passed as str. Fitting with or without an intercept by passing ‘intercept’ or ‘no_intercept’. A colored regression line with intercept is obtained with ‘intercept, blue’.

Whether to add polynomial fit to the data points. Color of the polyfit plot can also be passed as str. The degree of the polynomial fit can be passed as int (default is 2 for quadratic fit). Fitting with or without an intercept by passing ‘intercept’ or ‘no_intercept’. A colored regression line with intercept is obtained with ‘intercept, blue’.

If categorical observation annotation (e.g. ‘clusters’) is given, a rugplot is attached to the x-axis showing the data membership to each of the categories.

Text to be added to the plot, passed as str.

Text position. Default is [0.05, 0.95], positioning the text at top right corner.

A value between [-1, 1] to add (positive) and reduce (negative) figure margins.

Whether to show an outline around scatter plot dots. Alternatively a string of cluster names can be passed, e.g. ‘cluster_1, clusters_3’.

Width of the inner and outer outline

Inner and outer matplotlib color of the outline

If int is given, data is smoothed by convolution along the x-axis with kernel size n_convolve.

Whether to convolve/average the color values over the nearest neighbors. If int, it specifies number of neighbors.

Whether to rescale values for x, y to [0,1].

Boundaries for color rescaling, e.g. [0, 1], setting min/max values of the colorbar.

Key for .obsm or array with color gradients by categories.

Draw a frame around the scatter plot.

Number of panels per row.

Number of panels per column.

Adjust the width of the space between multiple panels.

Adjust the height of the space between multiple panels.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {‘.pdf’, ‘.png’, ‘.svg’}.

A matplotlib axes object. Only works if plotting a single component.

matplotlib.Axis if show==False

© Copyright 2024, Theislab.

---

## scvelo.tl.rank_dynamical_genes — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.rank_dynamical_genes.html

**Contents:**
- scvelo.tl.rank_dynamical_genes

Rank genes by likelihoods per cluster/regime.

This ranks genes by their likelihood obtained from the dynamical model grouped by clusters specified in groupby.

data (AnnData) – Annotated data matrix.

n_genes (int, optional (default: 100)) – The number of genes that appear in the returned tables.

groupby (str, list or np.ndarray (default: None)) – Key of observations grouping to consider.

copy (bool (default: False)) – Return a copy instead of writing to data.

rank_dynamical_genes – Structured array to be indexed by group id storing the gene names. Ordered according to scores.

© Copyright 2024, Theislab.

---

## scvelo.pl.velocity_embedding_grid — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pl.velocity_embedding_grid.html

**Contents:**
- scvelo.pl.velocity_embedding_grid

Scatter plot of velocities on a grid.

Annotated data matrix.

Amount of velocities to show - 0 none to 1 all

Length of velocities in the embedding.

Minimum threshold for mass to be shown. It can range between 0 (all velocities) and 100 (large velocities).

Multiplication factor for scale in Gaussian kernel around grid point.

Number of neighbors to consider around grid point.

embedding grid point coordinates

embedding grid velocity coordinates

basis: str or list of str (default: None) Key for embedding. If not specified, use ‘umap’, ‘tsne’ or ‘pca’ (ordered by preference).

Key for velocity / steady-state ratio to be visualized.

Key for annotations of observations/cells or variables/genes

Use raw attribute of adata if present.

Specify the layer for color.

String denoting matplotlib color map.

Whether to show colorbar.

Colors to use for plotting groups (categorical annotation).

Set blending - 0 transparent to 1 opaque.

Scaling factor for the width of occurring lines.

Color of lines from velocity fits, linear fits and polynomial fits

Specify percentile for continuous coloring.

Restrict to a few categories in categorical observation annotation. Multiple categories can be passed as list with [‘cluster_1’, ‘cluster_3’], or as string with ‘cluster_1, cluster_3’.

For continuous annotations used as color parameter, plot data points with higher values on top of others.

For instance, [‘1,2’, ‘2,3’].

Location of legend, either ‘on data’, ‘right margin’ or valid keywords for matplotlib.legend.

Legend font weight. A numeric value in range 0-1000 or a string. Defaults to ‘bold’ if legend_loc = ‘on data’, otherwise to ‘normal’. Available are [‘light’, ‘normal’, ‘medium’, ‘semibold’, ‘bold’, ‘heavy’, ‘black’].

Line width of the legend font outline in pt. Draws a white outline using the path effect withStroke.

Aligns the positions of the legend texts. Set the axis along which the best alignment should be determined. This can be ‘y’ or True (vertically), ‘x’ (horizontally), or ‘xy’ (best alignment in both directions).

Adjust the width of the space right of each plotting panel.

Adjust the width of the space left of each plotting panel.

Provide title for panels either as, e.g. [“title1”, “title2”, …].

Restrict x-limits of the axis.

Restrict y-limits of the axis.

Whether to show density of values along x and y axes. Color of the density plot can also be passed as str.

Whether to add assignments to the model curve. Color of the assignments can also be passed as str.

Whether to add linear regression fit to the data points. Color of the line can also be passed as str. Fitting with or without an intercept by passing ‘intercept’ or ‘no_intercept’. A colored regression line with intercept is obtained with ‘intercept, blue’.

Whether to add polynomial fit to the data points. Color of the polyfit plot can also be passed as str. The degree of the polynomial fit can be passed as int (default is 2 for quadratic fit). Fitting with or without an intercept by passing ‘intercept’ or ‘no_intercept’. A colored regression line with intercept is obtained with ‘intercept, blue’.

If categorical observation annotation (e.g. ‘clusters’) is given, a rugplot is attached to the x-axis showing the data membership to each of the categories.

Text to be added to the plot, passed as str.

Text position. Default is [0.05, 0.95], positioning the text at top right corner.

A value between [-1, 1] to add (positive) and reduce (negative) figure margins.

Whether to show an outline around scatter plot dots. Alternatively a string of cluster names can be passed, e.g. ‘cluster_1, clusters_3’.

Width of the inner and outer outline

Inner and outer matplotlib color of the outline

If int is given, data is smoothed by convolution along the x-axis with kernel size n_convolve.

Whether to convolve/average the color values over the nearest neighbors. If int, it specifies number of neighbors.

Whether to rescale values for x, y to [0,1].

Boundaries for color rescaling, e.g. [0, 1], setting min/max values of the colorbar.

Key for .obsm or array with color gradients by categories.

Draw a frame around the scatter plot.

Number of panels per row.

Number of panels per column.

Adjust the width of the space between multiple panels.

Adjust the height of the space between multiple panels.

Show the plot, do not return axis.

If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {‘.pdf’, ‘.png’, ‘.svg’}.

A matplotlib axes object. Only works if plotting a single component.

matplotlib.Axis if show==False

© Copyright 2024, Theislab.

---

## scvelo.tl.score_genes_cell_cycle — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.tl.score_genes_cell_cycle.html

**Contents:**
- scvelo.tl.score_genes_cell_cycle

Score cell cycle genes.

Calculates scores and assigns a cell cycle phase (G1, S, G2M) using the list of cell cycle genes defined in [Tirosh et al., 2016].

adata – The annotated data matrix.

s_genes – List of genes associated with S phase.

g2m_genes – List of genes associated with G2M phase.

copy – Copy adata or modify it inplace.

**kwargs – Are passed to score_genes(). ctrl_size is not possible, as it’s set as min(len(s_genes), len(g2m_genes)).

S_score (adata.obs, dtype object) – The score for S phase for each cell. G2M_score (adata.obs, dtype object) – The score for G2M phase for each cell. phase (adata.obs, dtype object) – The cell cycle phase (S, G2M or G1) for each cell.

S_score (adata.obs, dtype object) – The score for S phase for each cell.

G2M_score (adata.obs, dtype object) – The score for G2M phase for each cell.

phase (adata.obs, dtype object) – The cell cycle phase (S, G2M or G1) for each cell.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (unknown):
```unknown
score_genes()
```

---
