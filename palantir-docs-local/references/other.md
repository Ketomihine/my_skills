# Palantir-Docs-Local - Other

**Pages:** 7

---

## Index - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/genindex.html

**Contents:**
- Index
- B
- C
- D
- E
- F
- G
- H
- I
- L
- M
- N
- P
- R
- S
- W

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

---

## Postprocessing - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/presults.html

**Contents:**
- Postprocessing¶

Container of palantir results

Cluster gene trends using the Leiden algorithm.

This function applies the Leiden clustering algorithm to gene expression trends along the pseudotemporal trajectory. If the input is an AnnData object, it uses the gene trends stored in the varm attribute accessed using the gene_trend_key. If the input is a DataFrame, it directly uses the input data for clustering.

data (Union[AnnData, pd.DataFrame]) – AnnData object or a DataFrame of gene expression trends.

branch_name (str) – Name of the branch for which the gene trends are to be clustered.

genes (list of str, optional) – List of genes to be considered for clustering. If None, all genes are considered. Default is None.

gene_trend_key (str, optional) – Key to access gene trends in the AnnData object’s varm. Default is ‘palantir_gene_trends’.

n_neighbors (int, optional) – The number of nearest neighbors to use for the k-NN graph construction. Default is 150.

**kwargs – Additional keyword arguments passed to scanpy.tl.leiden.

A pandas series with the cluser lables for all passed genes.

KeyError – If gene_trend_key is None when data is an AnnData object.

Compute gene expression trends along pseudotime in the given AnnData object.

This function computes the gene expression trends for each branch of the pseudotime trajectory using mellon.FunctionEstimator. The computed gene trends are stored in the varm attribute of the AnnData object, with keys in the format ‘{gene_trend_key}_{branch}’. Each key maps to a 2D numpy array where rows correspond to genes and columns correspond to the pseudotime grid. The pseudotime grid for each branch is stored in the uns attribute of the AnnData object, with keys in the format ‘{gene_trend_key}_{branch}_pseudotime’.

ad (AnnData) – AnnData object containing the gene expression data and pseudotime.

lineages (List[str], optional) – Subset of lineages for which to compute the trends. If None uses all columns of the fate probability matrix. Default is None.

masks_key (str, optional) – Key to access the branch cell selection masks from obsm of the AnnData object. Default is ‘branch_masks’.

expression_key (str, optional) – Key to access the gene expression data in the layers of the AnnData object. If None, uses raw expression data in .X. Default is None.

pseudo_time_key (str, optional) – Key to access the pseudotime values in the AnnData object. Default is ‘palantir_pseudotime’.

gene_trend_key (str, optional) – Key base to store the gene expression trends in varm of the AnnData object. Default is ‘palantir_gene_trends’.

save_as_df (bool, optional) – If True, the trends will be saved in the varm of the AnnData object as pandas DataFrame with pseudotime as column names. If False, the trends will be saved as numpy array and the pseudotime in uns[gene_trend_key + “_” + lineage_name + “_pseudotime”]. The option to save as DataFrame is there due to some versions of AnnData not being able to write h5ad files with DataFrames in ad.varm. Default is palantir.SAVE_AS_DF=True.

**kwargs – Additional arguments to be passed to mellon.FunctionEstimator.

A dictionary containing gene expression trends for each branch. The keys of the dictionary are the branch names. The value for each branch is a sub-dictionary with a key ‘trends’ that maps to a DataFrame. The DataFrame contains the gene expression trends, indexed by gene names and columns representing pseudotime points.

Computes gene expression trends along pseudotemporal trajectories.

This function calculates gene expression trends and their standard deviations along pseudotemporal trajectories computed by Palantir.

data (Union[AnnData, palantir.presults.PResults]) – Either a Scanpy AnnData object or a Palantir results object.

gene_exprs (pd.DataFrame, optional) – DataFrame of gene expressions with cells as rows and genes as columns. If not provided, gene expressions will be fetched from data using expression_key.

lineages (List[str], optional) – List of lineages for which to compute the trends. If None, all columns of the fate probability matrix are used. Default is None.

n_splines (int, optional) – Number of splines to use. Must be non-negative. Default is 4.

spline_order (int, optional) – Order of the splines to use. Must be non-negative. Default is 2.

n_jobs (int, optional) – Number of cores to use. If -1, all available cores will be used. Default is -1.

expression_key (str, optional) – Key to access gene expression matrix from a layer of the AnnData object. Default is ‘MAGIC_imputed_data’. Ignored if gene_exprs is provided.

pseudo_time_key (str, optional) – Key to access pseudotime from the obs attribute of the AnnData object. Default is ‘palantir_pseudotime’.

fate_prob_key (str, optional) – Key to access fate probabilities from the obsm attribute of the AnnData object. Default is ‘palantir_fate_probabilities’.

gene_trend_key (str, optional) – Key to store the computed gene trends in the varm attribute of the AnnData object. Default is ‘palantir_gene_trends’. The trends for each lineage are stored under ‘varm[gene_trend_key + “_” + lineage_name]’. The pseudotime points at which the trends are computed are stored in the uns attribute under ‘uns[gene_trend_key + “_” + lineage_name + “_pseudotime”]’.

save_as_df (bool, optional) – If True, the trends will be saved in the varm of the AnnData object as pandas DataFrame with pseudotime as column names. If False, the trends will be saved as numpy array and the pseudotime in uns[gene_trend_key + “_” + lineage_name + “_pseudotime”]. The option to save as DataFrame is there due to some versions of AnnData not being able to write h5ad files with DataFrames in ad.varm. Default is palantir.SAVE_AS_DF=True.

Dictionary of gene expression trends and standard deviations for each branch.

Dict[str, Dict[str, pd.DataFrame]]

Function to compute individual gene trends using pyGAM

This function requires the optional pygam package. If not installed, it will raise an ImportError with instructions on how to install it.

x (array-like) – Pseudotime axis

y (array-like) – Magic imputed expression for one gene

weights (array-like, optional) – Lineage branch weights

pred_x (array-like, optional) – Pseudotime axis for predicted values

n_splines (int, optional) – Number of splines to use. Must be non-negative.

spline_order (int, optional) – Order of spline to use. Must be non-negative.

Predicted values and their standard deviations.

ImportError – If pygam is not installed. Install with pip install pygam or pip install palantir[gam].

Selects cells along specific branches of pseudotime ordering.

This function identifies cells that are most likely to follow a certain lineage or “fate” by looking at their pseudotime order and fate probabilities. These cells are expected to be along the path of differentiation towards that specific fate.

ad (AnnData) – Annotated data matrix. The pseudotime and fate probabilities should be stored under the keys provided.

pseudo_time_key (str, optional) – Key to access the pseudotime from obs of the AnnData object. Default is ‘palantir_pseudotime’.

fate_prob_key (str, optional) – Key to access the fate probabilities from obsm of the AnnData object. Default is ‘palantir_fate_probabilities’.

q (float, optional) – Quantile used to determine the threshold for the fate probability. This parameter should be between 0 and 1. Default is 1e-2.

eps (float, optional) – A small constant substracted from the fate probability threshold. Default is 1e-2.

masks_key (str, optional) – Key under which the resulting branch cell selection masks are stored in the obsm of the AnnData object. Default is ‘branch_masks’.

save_as_df (bool, optional) – If True, the masks will be saved in obsm of the AnnData object as pandas DataFrame. If False, the masks will be saved as numpy array. The option to save as numpy array is there due to some versions of AnnData not being able to write h5ad files with DataFrames in ad.obsm. Default is palantir.SAVE_AS_DF.

masks – An array of boolean masks that indicates whether each cell is on the path to each fate.

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (unknown):
```unknown
PResults.branch_probs
```

Example 3 (unknown):
```unknown
PResults.entropy
```

Example 4 (unknown):
```unknown
PResults.load()
```

Example 5 (unknown):
```unknown
PResults.pseudotime
```

Example 6 (unknown):
```unknown
PResults.save()
```

Example 7 (unknown):
```unknown
PResults.waypoints
```

Example 8 (unknown):
```unknown
cluster_gene_trends()
```

Example 9 (unknown):
```unknown
compute_gene_trends()
```

Example 10 (unknown):
```unknown
compute_gene_trends_legacy()
```

Example 11 (unknown):
```unknown
gam_fit_predict()
```

Example 12 (unknown):
```unknown
select_branch_cells()
```

---

## Preprocessing - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/preprocess.html

**Contents:**
- Preprocessing¶

Functions for preprocessing of single cell RNA-seq counts

Remove low molecule count cells and low detection genes

data – Counts matrix: Cells x Genes

cell_min_molecules – Minimum number of molecules per cell

genes_min_cells – Minimum number of cells in which a gene is detected

Filtered counts matrix

Log transform the matrix

data – Counts matrix: Cells x Genes or Anndata object

Log transformed matrix

Correct the counts for molecule count variability

data – Counts matrix: Cells x Genes

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (unknown):
```unknown
scanpy anndata
```

Example 3 (unknown):
```unknown
filter_counts_data()
```

Example 4 (unknown):
```unknown
log_transform()
```

Example 5 (unknown):
```unknown
normalize_counts()
```

---

## Plotting - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/plot.html

**Contents:**
- Plotting¶

Generates a grid of axes for plotting axes can be iterated over or selected by number. e.g.: >>> # iterate over axes and plot some nonsense >>> fig = FigureGrid(4, max_cols=2) >>> for i, ax in enumerate(fig): >>> plt.plot(np.arange(10) * i) >>> # select axis using indexing >>> ax3 = fig[3] >>> ax3.set_title(“I’m axis 3”)

Plot cell clusters on the tSNE map :param tsne: tSNE map :param clusters: Results of the determine_cell_clusters function

Checks and returns a matplotlib Normalize object for color mapping.

return x and y and their density z, sorted by their density (smallest to largest) :param x: :param y: :return:

Draw a histogram of gene scores with percentile line and annotations for specific genes.

ad (AnnData) – Annotated data matrix.

score_key (str) – The key in ad.var data frame for the gene score.

genes (Optional[List[str]], default=None) – List of genes to be annotated. If None, no genes are annotated.

bins (int, default=100) – The number of bins for the histogram.

quantile (Optional[float], default=0.95) – Quantile line to draw on the histogram. If None, no line is drawn.

extra_offset_fraction (float, default=0.1) – Fraction of max height to use as extra offset for annotation.

anno_min_diff_fraction (float, default=0.05) – Fraction of the range of the scores to be used as minimum difference for annotation.

fig – Figure object with the histogram.

ValueError – If input parameters are not as expected.

fills in any missing axis or figure with the currently active one :param ax: matplotlib Axis object :param fig: matplotlib Figure object

Highlights and annotates specific cells on a UMAP plot.

Either a Scanpy AnnData object or a DataFrame of UMAP coordinates.

a list, dict, or pd.Series: used as cell names (values in dict/Series used as annotations).

a pd.Index: cell identifiers matching those in the data’s index will be highlighted.

a boolean array-like: used as a mask to select cells from the data’s index.

a string: used to retrieve a boolean mask from the AnnData’s .obs attribute.

Offset for the annotations in proportion to the data range. Default is 0.03.

Size of the points in the scatter plot. Default is 1.

Size of the points in the highlighted cells. Default is 10.

Matplotlib Figure object. If None, a new figure is created. Default is None.

Matplotlib Axes object. If None, a new Axes object is created. Default is None.

The key to retrieve UMAP results from the AnnData object. Default is ‘X_umap’.

Size of the figure (width, height) in inches. Default is (6, 6).

A matplotlib Figure object containing the UMAP plot.

The corresponding Axes object.

If ‘embedding_basis’ is not found in ‘data.obsm’.

If ‘cells’ is neither list, dict nor pd.Series.

This function visualizes a scatter plot of cells over pseudotime. The y-position indicates either a gene expression or any column from .obs or use a different position_layer, like “MAGIC_imputed_data”. The color follows similar rules and behaves like the color parameter in scanpy.pl.embedding, but only accepts a single value instead of a list.

ad (AnnData) – Annotated data matrix of shape n_obs x n_vars. Rows correspond to cells and columns to genes.

branch_name (str) – Specifies the branch to plot the trend for.

position (str) – Similar to color but used for y-position.

color (str, optional) – Defines the color to be used for the plot, similar to the color in scanpy.pl.embedding. If not provided, the default is None.

masks_key (str, optional) – Key for accessing the branch cell selection masks from obsm of the AnnData object. Default is ‘branch_masks’.

ax (Axes, optional) – A matplotlib axes object.

pseudo_time_key (str, optional) – Specifies the pseudotime key to be used for the plot. The default is “palantir_pseudotime”.

na_color (str, optional) – The color to be used for ‘NA’ values. Default is “lightgray”.

color_layer (str, optional) – Specifies the data layer to use for color in the plot. If not provided, the .X layer is used.

position_layer (str, optional) – Specifies the data layer to use for y-position in the plot. If not provided, the .X layer is used.

legend_fontsize (Union[int, float, _FontSize, None], optional) – Specifies the font size for the legend. Default is None.

legend_fontweight (Union[int, _FontWeight], optional) – Specifies the font weight for the legend. Default is ‘bold’.

legend_fontoutline (int, optional) – Specifies the font outline for the legend. Default is None.

legend_anchor (Tuple[float, float] = (1.1, 0.5),) – Defines the position of the legend. The argument will be passed to the bbox_to_anchor parameter of ax.legend() method. The default is (1.1, 0.5).

color_bar_bounds (list, optional) – Specifies the bounds for the color bar. Defaults to [1, 0.4, 0.01, 0.2].

cmap (Union[Colormap, str, None]) – A colormap instance or registered colormap name to color the scatter plot.

palette (Union[str, Sequence[str], Cycler, None], optional) – Colors to use for plotting categorical annotation groups. The palette can be a valid matplotlib.colors.ListedColormap name (‘viridis’, ‘Set2’, etc), a cycler.Cycler object, or a sequence of matplotlib colors like [‘red’, ‘blue’, ‘green’].

vmax (float or array-like or None) – Defines the lower limit of the color scale with values smaller than vmin sharing the same color. It can be a number, percentile string (‘pN’), function returning a desired value from the plot values, or None for automatic selection. For multiple plots, a list of vmin can be specified.

vmin (float or array-like or None) – Sets the upper limit of the color scale, with the same format and behavior as vmin.

vcenter (float or array-like or None) – Sets the center of the color scale, useful for diverging colormaps. It follows the same format and rules as vmin and vmax. Example: sc.pl.umap(adata, color=’TREM2’, vcenter=’p50’, cmap=’RdBu_r’).

norm (matplotlib.colors.Normalize or None) – The normalizing object which scales data, typically into the interval [0, 1]. If provided, vmax, vmin, and vcenter are ignored.

nticks (int, optional) – The number of ticks to be displayed on both the x and y axes. The matplotlib’s Axes.locator_params method is used for setting this property. Default is 3.

figsize (Tuple[float, float], optional) – Width and height of each subplot in inches. Default is (12, 4).

figure and axis elements of the plot.

TypeError – If input parameters are not of the expected type.

ValueError – If input parameters do not have the expected values.

Plot cells along specific fates of pseudotime ordering and the UMAP embedding.

ad (AnnData) – Annotated data matrix. The pseudotime and fate probabilities should be stored under the keys provided.

pseudo_time_key (str, optional) – Key to access the pseudotime from obs of the AnnData object. Default is ‘palantir_pseudotime’.

fate_prob_key (str, optional) – Key to access the fate probabilities from obsm of the AnnData object. Default is ‘palantir_fate_probabilities’.

masks_key (str, optional) – Key to access the branch cell selection masks from obsm of the AnnData object. Default is ‘branch_masks’.

fates (Union[List[str], str]) – The fates to be plotted. If not specified, all fates will be plotted.

embedding_basis (str, optional) – Key to access the UMAP embedding from obsm of the AnnData object. Default is ‘X_umap’.

figsize (Tuple[float, float], optional) – Width and height of each subplot in inches. The total height of the figure is determined by multiplying the height by the number of fates. Default is (15, 5).

**kwargs – Additional arguments passed to matplotlib.pyplot.scatter.

A matplotlib Figure object representing the plot of the branch selections.

matplotlib.pyplot.Figure

Visualize diffusion components on tSNE or UMAP plots.

data (Union[AnnData, pd.DataFrame]) – An AnnData object from Scanpy or a DataFrame that contains tSNE or UMAP results.

dm_res (Optional[Union[pd.DataFrame, str]], optional) – A DataFrame that contains the diffusion map results or a string key to access diffusion map results from the obsm of the AnnData object. Default is ‘DM_Eigenvectors’.

embedding_basis (str, optional) – Key to access UMAP results from the obsm of the AnnData object. Defaults to ‘X_umap’.

kwargs (dict, optional) – Additional keyword arguments to pass to the scatter plot function.

A tuple containing the matplotlib Figure and Axes objects representing the diffusion component plot.

Tuple[matplotlib.pyplot.Figure, matplotlib.pyplot.Axes]

KeyError – If embedding_basis or dm_res is not found in .obsm when data is an AnnData object.

Plot gene expression overlaid on tSNE maps.

data (pd.DataFrame) – A DataFrame where each column represents a gene and each row a cell.

tsne (pd.DataFrame) – A DataFrame containing tSNE coordinates for each cell.

genes (List[str]) – List of gene symbols to plot on tSNE.

plot_scale (bool, optional) – If True, include a color scale bar in the plot. Defaults to False.

n_cols (int, optional) – Number of columns in the subplot grid. Defaults to 5.

percentile (int, optional) – Percentile to cut off extreme values in gene expression for plotting. Defaults to 0, meaning no cutoff.

kwargs (dict, optional) – Additional keyword arguments to pass to the scatter plot function.

A matplotlib Figure object representing the plot of the gene expression.

matplotlib.pyplot.Figure

ValueError – If none of the genes in the list are found in the data.

Visualize gene trend clusters.

This function accepts either a Scanpy AnnData object or a DataFrame of gene expression trends, along with a Series of clusters or a key to clusters in AnnData object’s var. It creates a plot representing gene trend clusters.

data (Union[AnnData, pd.DataFrame]) – AnnData object or DataFrame of gene expression trends.

branch_name (str, optional) – Name of the branch for which to plot gene trends. It is added to the gene_trend_key when accessing gene trends from varm. Defaults to “”.

clusters (Union[pd.Series, str], optional) – Series of clusters indexed by gene names or string key to access clusters from the AnnData object’s var. If data is a DataFrame, clusters should be a Series. Default key is ‘gene_trend_key + “_” + branch_name + “_clusters”’.

gene_trend_key (str, optional) – Key to access gene trends in the AnnData object’s varm. Default is ‘gene_trends’.

Matplotlib Figure object representing the plot of the gene trend clusters.

matplotlib.pyplot.Figure

KeyError – If gene_trend_key is None when data is an AnnData object.

Plot the gene trends on heatmaps: a heatmap is generated for each branch.

data (Union[AnnData, Dict]) – AnnData object or dictionary of gene trends.

genes (Optional[List[str]], optional) – List of genes to include in the plot. If None, all genes are included. Default is None.

gene_trend_key (str, optional) – Key to access gene trends in the AnnData object’s varm. Default is ‘gene_trends’.

branch_names (Union[str, List[str]], optional) – Key to access branch names from AnnData object or list of branch names. If a string is provided, it is assumed to be a key in AnnData.uns. Default is ‘branch_masks_columns’.

scaling (Optional[Literal["none", "z-score", "quantile", "percent"]], optional) – Scaling method to apply on the gene trends. Options are: - “none” : no scaling is applied. - “z-score” : standardizes the data to have 0 mean and 1 variance. - “quantile” : scales the data to have values between 0 and 1. - “percent” : scales the data to represent percentages of the max value in the row. Default is ‘z-score’.

basefigsize (Tuple[int, int], optional) – Base width and height in inches of the figure. The actual height of the figure is calculated based on the number of genes and branches. Default base size is (7, 0.7).

cbkwargs (dict) – Additional keyword arguments for matplotlib.pyplot.colorbar.

**kwargs (dict) – Additional keyword arguments for matplotlib.pyplot.matshow.

fig – Matplotlib figure object of the plot.

matplotlib.figure.Figure

Plot the gene trends for each gene across different panels.

data (Union[Dict, AnnData]) – An AnnData object or a dictionary that contains the gene trends.

genes (Optional[List[str]], optional) – A list of genes to plot. If not provided, all genes will be plotted. Default is None.

gene_trend_key (str, optional) – The key to access gene trends in the varm of the AnnData object. Default is ‘gene_trends’.

branch_names (Union[str, List[str]], optional) – Key to retrieve branch names from the AnnData object, or a list of branch names. If a string is provided, it will be treated as a key in either AnnData.uns or AnnData.obsm. For AnnData.obsm, the column names will be treated as branch names. If it cannot be found in AnnData.obsm and AnnData.uns then branch_names + “_columns” will be looked up in AnnData.uns. Default is ‘branch_masks’.

fig – The matplotlib figure object containing the plot.

matplotlib.figure.Figure

KeyError – If ‘branch_names’ as a string is not found in either .uns or .obsm, or if ‘gene_trend_key + “_” + branch_name’ is not found in .varm.

ValueError – If ‘data’ is not an AnnData object and not a dictionary.

Plot the gene trends: each gene is plotted in a different panel :param: gene_trends: Results of the compute_marker_trends function

Plot Palantir results on t-SNE or UMAP plots.

data (Union[AnnData, pd.DataFrame]) – Either a Scanpy AnnData object or a DataFrame of tSNE or UMAP results.

pr_res (Optional[PResults]) – Optional PResults object containing Palantir results. If None, results are expected to be found in the provided AnnData object.

embedding_basis (str, optional) – The key to retrieve UMAP results from the AnnData object. Defaults to ‘X_umap’.

pseudo_time_key (str, optional) – Key to access the pseudotime from obs of the AnnData object. Default is ‘palantir_pseudotime’.

entropy_key (str, optional) – Key to access the entropy from obs of the AnnData object. Default is ‘palantir_entropy’.

fate_prob_key (str, optional) – Key to access the fate probabilities from obsm of the AnnData object. Default is ‘palantir_fate_probabilities’.

**kwargs – Additional keyword arguments passed to ax.scatter.

A matplotlib Figure object representing the plot of the Palantir results.

matplotlib.pyplot.Figure

This function visualizes a scatter plot of cells over pseudotime. The y-position indicates either a gene expression or any column from .obs or use a different position_layer, like “MAGIC_imputed_data”. The color follows similar rules and behaves like the color parameter in scanpy.pl.embedding, but only accepts a single value instead of a list.

ad (AnnData) – Annotated data matrix of shape n_obs x n_vars. Rows correspond to cells and columns to genes.

x (str) – Similar to color but used for x-position.

y (str) – Similar to color but used for y-position.

color (str, optional) – Defines the color to be used for the plot, similar to the color in scanpy.pl.embedding. If not provided, the default is None.

ax (Axes, optional) – A matplotlib axes object.

na_color (str, optional) – The color to be used for ‘NA’ values. Default is “lightgray”.

color_layer (str, optional) – Specifies the data layer to use for color in the plot. If not provided, the .X layer is used.

x_layer (str, optional) – Specifies the data layer to use for x-position in the plot. If not provided, the .X layer is used.

y_layer (str, optional) – Specifies the data layer to use for y-position in the plot. If not provided, the .X layer is used.

branch_name (str, optional) – Specifies the branch to subset the plot to. The default is None.

masks_key (str, optional) – Key for accessing the branch cell selection masks from obsm of the AnnData object. Default is ‘branch_masks’.

legend_fontsize (Union[int, float, _FontSize, None], optional) – Specifies the font size for the legend. Default is None.

legend_fontweight (Union[int, _FontWeight], optional) – Specifies the font weight for the legend. Default is ‘bold’.

legend_fontoutline (int, optional) – Specifies the font outline for the legend. Default is None.

legend_anchor (Tuple[float, float] = (1.1, 0.5),) – Defines the position of the legend. The argument will be passed to the bbox_to_anchor parameter of ax.legend() method. The default is (1.1, 0.5).

color_bar_bounds (list, optional) – Specifies the bounds for the color bar. Defaults to [1, 0.4, 0.01, 0.2].

cmap (Union[Colormap, str, None]) – A colormap instance or registered colormap name to color the scatter plot.

palette (Union[str, Sequence[str], Cycler, None], optional) – Colors to use for plotting categorical annotation groups. The palette can be a valid matplotlib.colors.ListedColormap name (‘viridis’, ‘Set2’, etc), a cycler.Cycler object, or a sequence of matplotlib colors like [‘red’, ‘blue’, ‘green’].

vmax (float or array-like or None) – Defines the lower limit of the color scale with values smaller than vmin sharing the same color. It can be a number, percentile string (‘pN’), function returning a desired value from the plot values, or None for automatic selection. For multiple plots, a list of vmin can be specified.

vmin (float or array-like or None) – Sets the upper limit of the color scale, with the same format and behavior as vmin.

vcenter (float or array-like or None) – Sets the center of the color scale, useful for diverging colormaps. It follows the same format and rules as vmin and vmax. Example: sc.pl.umap(adata, color=’TREM2’, vcenter=’p50’, cmap=’RdBu_r’).

norm (matplotlib.colors.Normalize or None) – The normalizing object which scales data, typically into the interval [0, 1]. If provided, vmax, vmin, and vcenter are ignored.

nticks (int, optional) – The number of ticks to be displayed on both the x and y axes. The matplotlib’s Axes.locator_params method is used for setting this property. Default is 3.

figsize (Tuple[float, float], optional) – Width and height of each subplot in inches. Default is (12, 4).

figure and axis elements of the plot.

TypeError – If input parameters are not of the expected type.

ValueError – If input parameters do not have the expected values.

Function to plot barplot for probabilities for each cell in the list

data (Union[AnnData, pd.DataFrame]) – Either a Scanpy AnnData object or a DataFrame of fate probabilities.

cells (List[str]) – List of cell for which the barplots need to be plotted.

pr_res (Optional[PResults]) – Optional PResults object containing Palantir results. If None, results are expected to be found in the provided AnnData object.

fate_prob_key (str, optional) – Key to access the fate probabilities from obsm of the AnnData object. Default is ‘palantir_fate_probabilities’.

kwargs (dict, optional) – Additional keyword arguments to pass to the matplotlib.pyplot.bar function.

A matplotlib Figure object representing the plot of the cell fate probabilities.

matplotlib.pyplot.Figure

Plot trajectories for multiple branches on the UMAP embedding.

This function plots trajectories for either a selection or all branches. It colors the trajectories using a combination of predefined colors stored in ad.uns and/or user-specified palette. Any missing branch colors are generated such that duplicates are avoided.

ad (AnnData) – Annotated data matrix. Pseudotime and branch masks should be stored under given keys.

groups (list of str, optional) – List of branch names to plot. If None, all branches are used.

pseudo_time_key (str, optional) – Key in ad.obs for pseudotime values.

masks_key (str, optional) – Key in ad.obsm where branch masks are stored.

embedding_basis (str, optional) – Key in ad.obsm for the low-dimensional embedding (e.g. UMAP).

cell_color (str or None, optional) – How to color the cells. If “branch_selection”, non-selected cells are drawn with a deselected color. Otherwise, an external plotting function may be used.

palantir_fates_colors (dict or list, optional) – Mapping or ordered list of colors (for each branch). Missing colors are generated uniquely.

smoothness (float, optional) – Controls the smoothness of the trajectory. Higher values yield smoother curves.

pseudotime_interval (tuple, list, np.ndarray, optional) – Interval for pseudotime evaluation. If None, it is determined per branch.

n_arrows (int, optional) – Number of arrows to annotate the trajectory.

arrowprops (dict, optional) – Properties for the arrow style of the branch-specific (foreground) arrows.

outline_arrowprops (dict, optional) – Properties for the outline (background) arrows. Defaults to a thicker black arrow.

scanpy_kwargs (dict, optional) – Extra keyword arguments for an external embedding plotting function.

figsize (tuple of float, optional) – Size of the figure (width, height).

show_legend (bool, optional) – Whether to display a legend for the branches. Default is True.

legend_kwargs (dict, optional) – Additional keyword arguments for customizing the legend appearance. Defaults to {“frameon”: False} if not provided.

**kwargs – Extra keyword arguments passed to the trajectory plotting (e.g., line style).

The axis object containing the plot.

Plot a trajectory on the UMAP embedding of single-cell data.

ad (AnnData) – Annotated data matrix. Pseudotime and fate probabilities should be stored under provided keys.

branch (str) – Branch/fate to plot the trajectory for.

ax (matplotlib.axes.Axes, optional) – Matplotlib axes object to plot on. If None, a new figure is created.

pseudo_time_key (str, optional) – Key for pseudotime data in ad.obs. Defaults to ‘palantir_pseudotime’.

masks_key (str, optional) – Key for branch cell selection masks in ad.obsm. Defaults to ‘branch_masks’.

embedding_basis (str, optional) – Key for UMAP embedding in ad.obsm. Defaults to ‘X_umap’.

cell_color (str or None, optional) – Coloring strategy for UMAP plot. ‘branch_selection’ highlights cells in the branch. If None, no coloring is applied. Defaults to ‘branch_selection’.

smoothness (float, optional) – Smoothness of fitted trajectory. Higher value means smoother. Defaults to 1.

pseudotime_interval (tuple, list, np.ndarray, optional) – Interval for pseudotime values. If None, it is automatically determined.

n_arrows (int, optional) – Number of arrows to plot. Defaults to 5.

arrowprops (dict, optional) – Properties for the arrowstyle. If None, defaults to black arrow with lw=1.

scanpy_kwargs (dict, optional) – Keyword arguments for the scanpy.pl.emebdding function to plot the cells.

figsize (Tuple[float, float], optional) – Size of the plot in inches, as (width, height). Defaults to (5, 5).

**kwargs – Extra keyword arguments are passed to the plot function for trajectory lines.

The axes object with the trajectory plot.

This function visualizes a trend graph for a specific gene’s expression over pseudotime. It plots the trend of a single gene for a chosen branch and additionally overlays a scatter plot of cells from the same branch. The y-position indicates the gene expression and can be configured to take any column from .obs or use a different layer, like “MAGIC_imputed_data”. The color follows similar rules and behaves like the color parameter in scanpy.pl.embedding, but only accepts a single value instead of a list.

ad (AnnData) – Annotated data matrix of shape n_obs x n_vars. Rows correspond to cells and columns to genes.

gene (str) – Specifies the gene to be plotted.

branch_name (str) – Specifies the branch to plot the trend for.

color (str, optional) – Defines the color to be used for the plot, similar to the color in scanpy.pl.embedding. If not provided, the default is None.

masks_key (str, optional) – Key for accessing the branch cell selection masks from obsm of the AnnData object. Set to None to disable the scatter plot. Default is ‘branch_masks’.

gene_trend_key (str, optional) – Key for accessing gene trends in the AnnData object’s varm. Default is ‘gene_trends’.

ax (Axes, optional) – A matplotlib axes object.

pseudo_time_key (str, optional) – Specifies the pseudotime key to be used for the plot. The default is “palantir_pseudotime”.

na_color (str, optional) – The color to be used for ‘NA’ values. Default is “lightgray”.

position (str, optional) – Similar to color but used for y-position. If None, the default is gene.

color_layer (str, optional) – Specifies the data layer to use for color in the plot. If not provided, the .X layer is used.

position_layer (str, optional) – Specifies the data layer to use for y-position in the plot. If not provided, the .X layer is used.

legend_fontsize (Union[int, float, _FontSize, None], optional) – Specifies the font size for the legend. Default is None.

legend_fontweight (Union[int, _FontWeight], optional) – Specifies the font weight for the legend. Default is ‘bold’.

legend_fontoutline (int, optional) – Specifies the font outline for the legend. Default is None.

legend_anchor (Tuple[float, float] = (1.1, 0.5),) – Defines the position of the legend. The argument will be passed to the bbox_to_anchor parameter of ax.legend() method. The default is (1.1, 0.5).

color_bar_bounds (list, optional) – Specifies the bounds for the color bar. Defaults to [1, 0.4, 0.01, 0.2].

cmap (Union[Colormap, str, None]) – A colormap instance or registered colormap name to color the scatter plot.

palette (Union[str, Sequence[str], Cycler, None], optional) – Colors to use for plotting categorical annotation groups. The palette can be a valid matplotlib.colors.ListedColormap name (‘viridis’, ‘Set2’, etc), a cycler.Cycler object, or a sequence of matplotlib colors like [‘red’, ‘blue’, ‘green’].

vmax (float or array-like or None) – Defines the lower limit of the color scale with values smaller than vmin sharing the same color. It can be a number, percentile string (‘pN’), function returning a desired value from the plot values, or None for automatic selection. For multiple plots, a list of vmin can be specified.

vmin (float or array-like or None) – Sets the upper limit of the color scale, with the same format and behavior as vmin.

vcenter (float or array-like or None) – Sets the center of the color scale, useful for diverging colormaps. It follows the same format and rules as vmin and vmax. Example: sc.pl.umap(adata, color=’TREM2’, vcenter=’p50’, cmap=’RdBu_r’).

norm (matplotlib.colors.Normalize or None) – The normalizing object which scales data, typically into the interval [0, 1]. If provided, vmax, vmin, and vcenter are ignored.

nticks (int, optional) – The number of ticks to be displayed on both the x and y axes. The matplotlib’s Axes.locator_params method is used for setting this property. Default is 3.

figsize (Tuple[float, float], optional) – Width and height of each subplot in inches. Default is (12, 4).

figure and axis elements of the plot.

TypeError – If input parameters are not of the expected type.

ValueError – If input parameters do not have the expected values.

Plot tSNE projections of the data with cells colored by molecule counts.

data (pd.DataFrame) – Expression data, where each row is a cell and each column is a gene/feature.

tsne (pd.DataFrame) – tSNE coordinates with columns ‘x’ and ‘y’.

fig (Optional[plt.Figure], optional) – Matplotlib Figure object. If None, a new figure is created. Default is None.

ax (Optional[plt.Axes], optional) – Matplotlib Axes object. If None, a new Axes object is created. Default is None.

vmin (Optional[float], optional) – Minimum molecule count for plotting. Default is None.

vmax (Optional[float], optional) – Maximum molecule count for plotting. Default is None.

figsize (Tuple[float, float], optional) – Size of the figure (width, height) in inches. Default is (6, 6).

s (float, optional) – Size of the points in the scatter plot. Default is 3.

cmap (str, optional) – Colormap to use for the scatter plot. Default is ‘viridis’.

colorbar_label (str, optional) – Label for the colorbar. Default is ‘Molecule Count’.

The figure and axes objects.

Tuple[plt.Figure, plt.Axes]

Prepare the color vector for plotting.

ad (AnnData) – The annotated data matrix

color (str) – The color parameter

mask (np.ndarray, optional) – Boolean mask array

layer (str, optional) – The data layer to use

palette (str or Sequence[str], optional) – The color palette to use

na_color (str, optional) – The color for NA values

Color vector and a flag indicating whether it’s categorical

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (unknown):
```unknown
cell_types()
```

Example 3 (unknown):
```unknown
check_colornorm()
```

Example 4 (unknown):
```unknown
density_2d()
```

Example 5 (unknown):
```unknown
gene_score_histogram()
```

Example 6 (unknown):
```unknown
highlight_cells_on_umap()
```

Example 7 (unknown):
```unknown
plot_branch()
```

Example 8 (unknown):
```unknown
plot_branch_selection()
```

Example 9 (unknown):
```unknown
plot_diffusion_components()
```

Example 10 (unknown):
```unknown
plot_gene_expression()
```

Example 11 (unknown):
```unknown
plot_gene_trend_clusters()
```

Example 12 (unknown):
```unknown
plot_gene_trend_heatmaps()
```

Example 13 (unknown):
```unknown
plot_gene_trends()
```

Example 14 (unknown):
```unknown
plot_gene_trends_legacy()
```

Example 15 (unknown):
```unknown
plot_molecules_per_cell_and_gene()
```

Example 16 (unknown):
```unknown
plot_palantir_results()
```

Example 17 (unknown):
```unknown
plot_stats()
```

Example 18 (unknown):
```unknown
plot_terminal_state_probs()
```

Example 19 (unknown):
```unknown
plot_trajectories()
```

Example 20 (unknown):
```unknown
plot_trajectory()
```

Example 21 (unknown):
```unknown
plot_trend()
```

Example 22 (unknown):
```unknown
plot_tsne_by_cell_sizes()
```

Example 23 (unknown):
```unknown
prepare_color_vector()
```

---

## Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/index.html

**Contents:**
- Palantir¶
- Installation¶
- Using pip¶
- Using conda, mamba, or micromamba from the bioconda channel¶
  - Using conda¶
  - Using mamba¶
  - Using micromamba¶
- Usage¶
- Processed data and metadata¶
- Comparison to trajectory detection algorithms¶
- Citations¶
- Release Notes¶
- Version 1.4.1¶
- Version 1.4.0¶
  - Testing and Quality Improvements¶
- Version 1.3.6¶
- Version 1.3.4¶
- Version 1.3.3¶
- Version 1.3.2¶
- Version 1.3.1¶
- Version 1.3.0¶
  - New Features¶
  - Enhancements¶
  - Changes¶
  - Fixes¶
- Version 1.1.0¶
- Version 1.0.0¶
- Version 0.2.6¶
- Version 0.2.5¶

Palantir is an algorithm to align cells along differentiation trajectories. Palantir models differentiation as a stochastic process where stem cells differentiate to terminally differentiated cells by a series of steps through a low dimensional phenotypic manifold. Palantir effectively captures the continuity in cell states and the stochasticity in cell fate determination. Palantir has been designed to work with multidimensional single cell data from diverse technologies such as Mass cytometry and single cell RNA-seq.

Palantir has been implemented in Python3 and can be installed using:

You can also install Palantir via conda, mamba, or micromamba from the bioconda channel:

These methods ensure that all dependencies are resolved and installed efficiently.

A tutorial on Palantir usage and results visualization for single cell RNA-seq data can be found in this notebook: https://github.com/dpeerlab/Palantir/blob/master/notebooks/Palantir_sample_notebook.ipynb

More tutorials and a documentation of all the Palantir components can be found here: https://palantir.readthedocs.io

scanpy anndata objects are available for download for the three replicates generated in the manuscript:

This notebook details how to use the data in Python and R: http://nbviewer.jupyter.org/github/dpeerlab/Palantir/blob/master/notebooks/manuscript_data.ipynb

Notebooks detailing the generation of results comparing Palantir to trajectory detection algorithms are available here

Palantir manuscript is available from Nature Biotechnology. If you use Palantir for your work, please cite our paper.

update LICENSE file to be consistent with MIT - license

implement plot_trajectories to show multiple poaths on the UMAP

Made pygam an optional dependency that can be installed with pip install palantir[gam] or pip install palantir[full]

Added proper conditional imports and improved error handling for pygam

Enhanced run_magic_imputation to return appropriate data types for different inputs

Updated code to use direct AnnData imports for newer compatibility

Improved version detection using importlib.metadata with graceful fallbacks

Fixed Series indexing deprecation warnings in early cell detection functions

Expanded and standardized documentation with NumPy-style docstrings throughout the codebase

Added comprehensive type hints to improve code quality and IDE support

Remove dependency from _ methods in scanpy for plotting.

add pseudotime_interval argument to control path length in palantir.plot.plot_trajectory

Added comprehensive tests for optional pygam dependency

Improved test coverage for run_magic_imputation with various input/output types

Added integration tests against expected results

Enhanced test infrastructure to work with newer library versions

Expanded test coverage to catch edge cases in data processing

run_magic_imputation now has a boolean parameter sparse to control output sparsity

bugfix: run_local_variability for dense expression arrays now runs much faster and more accurate

avoid devision by zero in select_branch_cells for very small datasets

make branch selection robust against NaNs

do not plot unclustered trends (NaN cluster) in plot_gene_trend_clusters

optional progress bar with progress=True in palantir.utils.run_local_variability

avoid NaN in local variablility output

compatibility with scanpy>=1.10.0

implement CI for testing

fixes for edge cases discovered through extended testing

implement plot_trajectory function to show trajectory on the umap

scale pseudotime to unit interval in anndata

implemented palantir.plot.plot_stats to plot arbitrary cell-wise statistics as x-/y-positions.

reduce memory usage of palantir.presults.compute_gene_trends

removed seaborn dependency

refactor run_diffusion_maps to split out compute_kernel and diffusion_maps_from_kernel

remove unused dependencies tables, Cython, cmake, and tzlocal.

fixes in run_pca (return correct projections and do not use too many components)

Enable an AnnData-centric workflow for improved usability and interoperability with other single-cell analysis tools.

Introduced new utility functions

palantir.utils.early_cell To automate finding an early cell based on cell type and diffusion components.

palantir.utils.find_terminal_states To automate finding terminal cell states based on cell type and diffusion components.

palantir.presults.select_branch_cells To find cells associated to each branch based on fate probability.

palantir.plot.plot_branch_selection To inspect the cell to branch association.

palantir.utils.run_local_variability To compute local gene expression variability.

palantir.utils.run_density A wrapper for mellon.DensityEstimator.

palantir.utils.run_density_evaluation Evaluate computed density on a different dataset.

palantir.utils.run_low_density_variability. To aggregate local gene expression variability in low density.

palantir.plot.plot_branch. To plot branch-selected cells over pseudotime in arbitrary y-position and coloring.

palantir.plot.plot_trend. To plot the gene trend on top of palantir.plot.plot_branch.

Added input validation for better error handling and improved user experience.

Expanded documentation within docstrings, providing additional clarity for users and developers.

Updated tutorial notebook to reflect the new workflow, guiding users through the updated processes.

Implemented gene trend computation using Mellon, providing more robust and efficient gene trend analysis.

Enable annotation in palantir.plot.highlight_cells_on_umap.

Replaced PhenoGraph dependency with scanpy.tl.leiden for gene trend clustering.

Deprecated the run_tsne, determine_cell_clusters, and plot_cell_clusters functions. Use corresponding implementations from Scanpy, widely used single-cell analysis library and direct dependency of Palantir.

Rename palantir.plot.highlight_cells_on_tsne to palantir.plot.highlight_cells_on_umap

Depend on anndata>=0.8.0 to avoid issues writing dataframes in ad.obsm.

Addressed the issue of variability when reproducing results (issue#64), enhancing the reproducibility and reliability of Palantir.

Replaced rpy2 with pyGAM for computing gene expression trends.

Updated tutorial and plotting functions

Revamped tutorial with support for Anndata and force directed layouts

A fix to issue#33 and issue#31

A fix related to issue#28. When identifying terminal states, duplicate values were generated instead of unique ones.

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (unknown):
```unknown
pip install palantir
```

Example 3 (unknown):
```unknown
conda install -c conda-forge -c bioconda palantir
```

Example 4 (unknown):
```unknown
mamba install -c conda-forge -c bioconda palantir
```

Example 5 (unknown):
```unknown
micromamba install -c conda-forge -c bioconda palantir
```

Example 6 (unknown):
```unknown
scanpy anndata
```

Example 7 (unknown):
```unknown
@article{Palantir_2019,
        title = {Characterization of cell fate probabilities in single-cell data with Palantir},
        author = {Manu Setty and Vaidotas Kiseliovas and Jacob Levine and Adam Gayoso and Linas Mazutis and Dana Pe'er},
        journal = {Nature Biotechnology},
        year = {2019},
        month = {march},
        url = {https://doi.org/10.1038/s41587-019-0068-4},
        doi = {10.1038/s41587-019-0068-4}
}
```

Example 8 (unknown):
```unknown
plot_trajectories
```

Example 9 (unknown):
```unknown
pip install palantir[gam]
```

Example 10 (unknown):
```unknown
pip install palantir[full]
```

Example 11 (unknown):
```unknown
run_magic_imputation
```

Example 12 (python):
```python
importlib.metadata
```

Example 13 (unknown):
```unknown
pseudotime_interval
```

Example 14 (unknown):
```unknown
palantir.plot.plot_trajectory
```

Example 15 (unknown):
```unknown
run_magic_imputation
```

Example 16 (unknown):
```unknown
run_local_variability
```

Example 17 (unknown):
```unknown
select_branch_cells
```

Example 18 (unknown):
```unknown
plot_gene_trend_clusters
```

Example 19 (unknown):
```unknown
progress=True
```

Example 20 (unknown):
```unknown
palantir.utils.run_local_variability
```

Example 21 (unknown):
```unknown
scanpy>=1.10.0
```

Example 22 (unknown):
```unknown
python>=3.9
```

Example 23 (unknown):
```unknown
plot_trajectory
```

Example 24 (unknown):
```unknown
palantir.plot.plot_stats
```

Example 25 (unknown):
```unknown
palantir.presults.compute_gene_trends
```

Example 26 (unknown):
```unknown
run_diffusion_maps
```

Example 27 (unknown):
```unknown
compute_kernel
```

Example 28 (unknown):
```unknown
diffusion_maps_from_kernel
```

Example 29 (unknown):
```unknown
palantir.utils.early_cell
```

Example 30 (unknown):
```unknown
palantir.utils.find_terminal_states
```

Example 31 (unknown):
```unknown
palantir.presults.select_branch_cells
```

Example 32 (unknown):
```unknown
palantir.plot.plot_branch_selection
```

Example 33 (unknown):
```unknown
palantir.utils.run_local_variability
```

Example 34 (unknown):
```unknown
palantir.utils.run_density
```

Example 35 (unknown):
```unknown
palantir.utils.run_density_evaluation
```

Example 36 (unknown):
```unknown
palantir.utils.run_low_density_variability
```

Example 37 (unknown):
```unknown
palantir.plot.plot_branch
```

Example 38 (unknown):
```unknown
palantir.plot.plot_trend
```

Example 39 (unknown):
```unknown
palantir.plot.plot_branch
```

Example 40 (unknown):
```unknown
palantir.plot.highlight_cells_on_umap
```

Example 41 (unknown):
```unknown
scanpy.tl.leiden
```

Example 42 (unknown):
```unknown
determine_cell_clusters
```

Example 43 (unknown):
```unknown
plot_cell_clusters
```

Example 44 (unknown):
```unknown
palantir.plot.highlight_cells_on_tsne
```

Example 45 (unknown):
```unknown
palantir.plot.highlight_cells_on_umap
```

Example 46 (unknown):
```unknown
anndata>=0.8.0
```

---

## Core - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/core.html

**Contents:**
- Core¶

Core functions for running Palantir

Identify terminal states from multi-scale data.

This function identifies terminal states by sampling waypoints, constructing a pseudotime ordering, building a Markov chain, and analyzing its properties.

ms_data (pd.DataFrame) – Multi-scale space diffusion components.

early_cell (str) – Start cell for pseudotime construction.

knn (int, optional) – Number of nearest neighbors for graph construction. Default is 30.

num_waypoints (int, optional) – Number of waypoints to sample. Default is 1200.

n_jobs (int, optional) – Number of jobs for parallel processing. Default is -1.

max_iterations (int, optional) – Maximum number of iterations for pseudotime convergence. Default is 25.

seed (int, optional) – Random seed for waypoint sampling. Default is 20.

terminal_statesnp.ndarrayArray of identified terminal state cells. excluded_boundariespd.IndexBoundary cells that are not terminal states.

Array of identified terminal state cells.

Boundary cells that are not terminal states.

Tuple[np.ndarray, pd.Index]

Executes the Palantir algorithm to derive pseudotemporal ordering of cells, their fate probabilities, and state entropy based on the multiscale diffusion map results.

data (Union[pd.DataFrame, AnnData]) – Either a DataFrame of multiscale space diffusion components or a Scanpy AnnData object.

early_cell (str) – Start cell for pseudotime construction.

terminal_states (List/Series/Dict, optional) – User-defined terminal states structure in the format {terminal_name:cell_name}. Default is None.

knn (int, optional) – Number of nearest neighbors for graph construction. Default is 30.

num_waypoints (int, optional) – Number of waypoints to sample. Default is 1200.

n_jobs (int, optional) – Number of jobs for parallel processing. Default is -1.

scale_components (bool, optional) – If True, components are scaled. Default is True.

use_early_cell_as_start (bool, optional) – If True, the early cell is used as start. Default is False.

max_iterations (int, optional) – Maximum number of iterations for pseudotime convergence. Default is 25.

eigvec_key (str, optional) – Key to access multiscale space diffusion components from obsm of the AnnData object. Default is ‘DM_EigenVectors_multiscaled’.

pseudo_time_key (str, optional) – Key to store the pseudotime in obs of the AnnData object. Default is ‘palantir_pseudotime’.

entropy_key (str, optional) – Key to store the entropy in obs of the AnnData object. Default is ‘palantir_entropy’.

fate_prob_key (str, optional) – Key to store the fate probabilities in obsm of the AnnData object. Default is ‘palantir_fate_probabilities’. If save_as_df is True, the fate probabilities are stored as pandas DataFrame with terminal state names as columns. If False, the fate probabilities are stored as numpy array and the terminal state names are stored in uns[fate_prob_key + “_columns”].

save_as_df (bool, optional) – If True, the fate probabilities are saved as pandas DataFrame. If False, the data is saved as numpy array. The option to save as DataFrame is there due to some versions of AnnData not being able to write h5ad files with DataFrames in ad.obsm. Default is palantir.SAVE_AS_DF = True.

waypoints_key (str, optional) – Key to store the waypoints in uns of the AnnData object. Default is ‘palantir_waypoints’.

seed (int, optional) – The seed for the random number generator used in waypoint sampling. Default is 20.

PResults object with pseudotime, entropy, branch probabilities, and waypoints. If an AnnData object is passed as data, the result is written to its obs, obsm, and uns attributes using the provided keys and None is returned.

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (unknown):
```unknown
identify_terminal_states()
```

Example 3 (unknown):
```unknown
run_palantir()
```

---

## Utilities - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/utils.html

**Contents:**
- Utilities¶

Exception raised when no cell could be determined by the used method.

Compute the adaptive anisotropic diffusion kernel.

data (Union[pd.DataFrame, AnnData]) – Data points (rows) in a feature space (columns) for pd.DataFrame. For AnnData, it uses the .X attribute.

knn (int) – Number of nearest neighbors for adaptive kernel calculation. Default is 30.

alpha (float) – Normalization parameter for the diffusion operator. Default is 0.

pca_key (str, optional) – Key to retrieve PCA projections from data if it is a AnnData object. Default is ‘X_pca’.

kernel_key (str, optional) – Key to store the kernel in obsp of data if it is a AnnData object. Default is ‘DM_Kernel’.

Computed kernel matrix.

Determine the multi-scale space of the data.

dm_res (Union[dict, AnnData]) – Diffusion map results from run_diffusion_maps. If AnnData is passed, its uns[eigval_key] and obsm[eigvec_key] are used.

n_eigs (Union[int, None], optional) – Number of eigen vectors to use. If None is specified, the number of eigen vectors will be determined using the eigen gap. Default is None.

eigval_key (str, optional) – Key to retrieve EigenValues from dm_res if it is a AnnData object. Default is ‘DM_EigenValues’.

eigvec_key (str, optional) – Key to retrieve EigenVectors from dm_res if it is a AnnData object. Default is ‘DM_EigenVectors’.

out_key (str, optional) – Key to store the result in obsm of dm_res if it is a AnnData object. Default is ‘DM_EigenVectors_multiscaled’.

Multi-scale data matrix. If AnnData is passed as dm_res, the result is written to its obsm[out_key] and None is returned.

Union[pd.DataFrame, None]

Compute the diffusion map given a kernel matrix.

kernel (csr_matrix) – Precomputed kernel matrix.

n_components (int) – Number of diffusion components to compute. Default is 10.

seed (Union[int, None]) – Seed for random initialization. Default is 0.

Dictionary containing: - T: Transition matrix (csr_matrix) - EigenVectors: Diffusion components (pd.DataFrame) - EigenValues: Corresponding eigenvalues (pd.Series)

Dict[str, Union[csr_matrix, pd.DataFrame, pd.Series]]

Helper function to determine ‘early_cell’ for ‘run_palantir’. It identifies the cell of ‘celltype’ at the extremes of the state space represented by diffusion maps.

ad (AnnData) – Annotated data matrix.

celltype (str) – The specific cell type of interest for determining the early cell.

celltype_column (str, optional) – Name of the column in the obs of the Anndata object where the cell type information is stored. Default is ‘celltype’.

eigvec_key (str, optional) – Key to access multiscale space diffusion components from obsm of ad. Default is ‘DM_EigenVectors_multiscaled’.

fallback_seed (int, optional) – Seed for random number generator in fallback method. If not specified, the fallback method is not applied and CellNotFoundException error is raised instead. Default is None.

Name of the early cell for the given cell type.

CellNotFoundException – If no valid cell of the specified type can be found at the extremes of the diffusion map.

Fallback method to identify terminal cells when no valid diffusion component is found for the specified cell type.

ad (AnnData) – Annotated data matrix.

celltype (str) – The specific cell type of interest for determining the terminal cell.

celltype_column (str, optional) – Name of the column in the obs of the Anndata object where the cell type information is stored. Default is ‘anno’.

eigvec_key (str, optional) – Key to access multiscale space diffusion components from obsm of ad. Default is ‘DM_EigenVectors_multiscaled’.

seed (int, optional) – Seed for random number generator in fallback method. If not specified, no seed is used. Default is 2353.

Name of the terminal cell for the given cell type.

Identifies terminal states for a list of cell types in the AnnData object.

This function iterates over the provided cell types, trying to find a terminal cell for each one using the ‘early_cell’ function. If no valid component is found for a cell type, it emits a warning and proceeds to the next cell type.

ad (AnnData) – Annotated data matrix from Scanpy. It should contain computed diffusion maps.

celltypes (Iterable) – An iterable such as a list or tuple of cell type names for which terminal states should be identified.

celltype_column (str, optional) – The name of the column in the obs dataframe of the Anndata object where the cell type information is stored. By default, it is ‘celltype’.

eigvec_key (str, optional) – Key to access multiscale space diffusion components from obsm of ad. Default is ‘DM_EigenVectors_multiscaled’.

fallback_seed (int, optional) – Seed for random number generator in fallback method. If not specified, the fallback method is not applied and CellNotFoundException error is raised instead. Defaults to None.

A pandas Series where the indices are the cell types and the values are the names of the terminal cells. If no terminal cell is found for a cell type, it will not be included in the series.

Compute cell-state density with Mellon.

This function uses the Mellon algorithm to compute the density of cell states, which is stored in the obs attribute of the AnnData object. The function returns the computed density. If ‘DM_EigenVectors’ is not found in the AnnData object, an error is raised suggesting the user to run the function palantir.utils.run_diffusion_maps(ad).

Additionally, the density prediction model is serialized and stored in the .uns attribute of the AnnData object under the key ‘{density_key}_predictor’. This can be deserialized and used for prediction by using the mellon.Predictor.from_dict() method.

ad (AnnData) – AnnData object containing the gene expression data and pseudotime.

repr_key (str, optional) – Key to retrieve cell-state representation from the AnnData object. Default is ‘DM_EigenVectors’.

density_key (str, optional) – Key under which the computed density values are stored in the obs of the AnnData object. Default is ‘mellon_log_density’.

**kwargs (dict) – Additional keyword arguments to be passed to mellon.DensityEstimator.

log_density – A numpy array of log density values computed for each cell.

ValueError – If repr_key is not found in ad.obsm.

Evaluates the density function of in_ad.uns[predictor_key] on the representations of out_ad.obsm[repr_key].

in_ad (AnnData) – AnnData object containing the gene expression data and the serialized predictor.

out_ad (AnnData) – AnnData object containing the gene expression data and representations to be evaluated.

predictor_key (str, optional) – Key to access the predictor in the uns of the in_ad AnnData object. Default is ‘mellon_log_density_predictor’.

repr_key (str, optional) – Key to access representations in the obsm of the out_ad AnnData object. Default is ‘DM_EigenVectors’.

density_key (str, optional) – Key under which the computed density values are stored in the obs of the out_ad AnnData object. Default is ‘cross_log_density’.

**kwargs (dict) – Additional keyword arguments, unused in this function.

log_density – A numpy array of log density values computed for each cell in out_ad.

ValueError – If repr_key is not found in out_ad.obsm or predictor_key is not found in in_ad.uns.

Run Diffusion maps using the adaptive anisotropic kernel.

data (Union[pd.DataFrame, AnnData]) – PCA projections of the data or adjacency matrix. If AnnData is passed, its obsm[pca_key] is used and the result is written to its obsp[kernel_key], obsm[eigvec_key], and uns[eigval_key].

n_components (int, optional) – Number of diffusion components. Default is 10.

knn (int, optional) – Number of nearest neighbors for graph construction. Default is 30.

alpha (float, optional) – Normalization parameter for the diffusion operator. Default is 0.

seed (Union[int, None], optional) – Numpy random seed, randomized if None, set to an arbitrary integer for reproducibility. Default is 0.

pca_key (str, optional) – Key to retrieve PCA projections from data if it is a AnnData object. Default is ‘X_pca’.

kernel_key (str, optional) – Key to store the kernel in obsp of data if it is a AnnData object. Default is ‘DM_Kernel’.

sim_key (str, optional) – Key to store the similarity in obsp of data if it is a AnnData object. Default is ‘DM_Similarity’.

eigval_key (str, optional) – Key to store the EigenValues in uns of data if it is a AnnData object. Default is ‘DM_EigenValues’.

eigvec_key (str, optional) – Key to store the EigenVectors in obsm of data if it is a AnnData object. Default is ‘DM_EigenVectors’.

Dictionary containing: - kernel: Computed kernel matrix - T: Transition matrix - EigenVectors: Diffusion components - EigenValues: Corresponding eigenvalues If AnnData is passed as data, these results are also written to the input object.

Dict[str, Union[csr_matrix, pd.DataFrame, pd.Series]]

Compute local gene variability scores for each cell.

This function calculates the variability in gene expression in a local neighbourhood for each cell. It adds the result to the layers of the given AnnData object under the specified key.

ad (AnnData) – AnnData object containing the gene expression data and pseudotime.

expression_key (str, optional) – Key to access the gene expression data in the layers of the AnnData object. If None, uses raw expression data in .X. Default is ‘MAGIC_imputed_data’.

distances_key (str, optional) – Key to access the distances matrix in the obsm of the AnnData object. Default is ‘distances’.

localvar_key (str, optional) – Key under which the computed local variability matrix is stored in the layers of the AnnData object. Default is ‘local_variability’.

progress (bool, optional) – Show progress bar. Requires tqdm to be installed. Default is False.

eps (float, optional) – A small value preventing division by 0. Defaults to 1e-16.

local_variability – A 2D numpy array of local variability scores for each gene in each cell.

Compute the scores aggregated local gene variability in low-density cell-state transitions.

ad (AnnData) – AnnData object containing the gene expression data and pseudotime.

cell_mask (str, np.ndarray, list of str, pd.Series, pd.Index, optional) – Key to access the mask matrix in the obsm or obs attributes of the AnnData object. If cell_mask is a numpy array with shape (ad.n_obs, ), it is used directly. If cell_mask is a list of cell names, a pd.Series, or a pd.Index, it is used to create a boolean mask of the same length as ad.n_obs. Default is ‘branch_masks’.

density_key (str, optional) – Key to access the density values in the obs attribute of the AnnData object. Default is ‘mellon_log_density’.

localvar_key (str, optional) – Key to access local variability matrix in the layers of the AnnData object. Default is ‘local_variability’.

score_key (str, optional) – Prefix of the key under which the computed scores are stored in the var attribute of the AnnData object. Actual keys are ‘{score_key}_{branch_name}’ if cell_mask points to an ad.obsm. Default is ‘low_density_gene_variability’.

low_density_scores – A numpy array of scores for each gene.

ValueError – If any of the provided keys are not found in the appropriate fields of the AnnData object.

Run MAGIC imputation on the data.

data (Union[np.ndarray, pd.DataFrame, AnnData, csr_matrix]) – Array or DataFrame of cells X genes, AnnData object, or a sparse csr_matrix.

dm_res (Union[dict, None], optional) – Diffusion map results from run_diffusion_maps. If None and data is a AnnData object, its obsp[kernel_key] is used. Default is None.

n_steps (int, optional) – Number of steps in the diffusion operator. Default is 3.

expression_key (str, optional) – Key to access the gene expression data in the layers of the AnnData object. If None, uses raw expression data in .X. Default is None.

sim_key (str, optional) – Key to access the similarity in obsp of data if it is a AnnData object. Default is ‘DM_Similarity’.

imputation_key (str, optional) – Key to store the imputed data in layers of data if it is a AnnData object. Default is ‘MAGIC_imputed_data’.

n_jobs (int, optional) – Number of cores to use for parallel processing. If -1, all available cores are used. Default is -1.

Imputed data matrix. Return type matches input type: - For numpy arrays or csr_matrix, returns numpy array or csr_matrix. - For pandas DataFrame, returns pandas DataFrame. - For AnnData, stores result in the object and returns numpy array or csr_matrix.

Union[pd.DataFrame, None, csr_matrix, np.ndarray]

data (Union[pd.DataFrame, AnnData]) – Dataframe of cells X genes or AnnData object. Typically multi-scale space diffusion components.

n_components (int, optional) – Number of principal components. Default is 300.

use_hvg (bool, optional) – Whether to use highly variable genes only for PCA. Default is True.

pca_key (str, optional) – Key to store the PCA projections in obsm of data if it is a AnnData object. Default is ‘X_pca’.

Tuple of PCA projections of the data and the explained variance. If AnnData is passed as data, the results are also written to the input object and None is returned.

Union[Tuple[pd.DataFrame, np.array], None]

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (unknown):
```unknown
CellNotFoundException
```

Example 3 (unknown):
```unknown
compute_kernel()
```

Example 4 (unknown):
```unknown
determine_multiscale_space()
```

Example 5 (unknown):
```unknown
diffusion_maps_from_kernel()
```

Example 6 (unknown):
```unknown
early_cell()
```

Example 7 (unknown):
```unknown
fallback_terminal_cell()
```

Example 8 (unknown):
```unknown
find_terminal_states()
```

Example 9 (unknown):
```unknown
run_density()
```

Example 10 (unknown):
```unknown
run_density_evaluation()
```

Example 11 (unknown):
```unknown
run_diffusion_maps()
```

Example 12 (unknown):
```unknown
run_local_variability()
```

Example 13 (unknown):
```unknown
run_low_density_variability()
```

Example 14 (unknown):
```unknown
run_magic_imputation()
```

---
