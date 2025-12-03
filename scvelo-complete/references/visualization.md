# Scvelo-Complete - Visualization

**Pages:** 6

---

## scvelo.pl.proportions — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pl.proportions.html

**Contents:**
- scvelo.pl.proportions

Plot pie chart of spliced/unspliced proprtions.

adata (AnnData) – Annotated data matrix.

groupby (str (default: ‘clusters’)) – Key of observations grouping to consider.

layers (list of str`(default: `[‘spliced#, ‘unspliced’, ‘ambiguous’])) – Specify the layers of count matrices for computing proportions.

highlight (str (default: ‘unspliced’)) – Which proportions to highlight in pie chart.

add_labels_pie (bool (default: True)) – Whether to add percentage labels in pie chart.

add_labels_bar (bool (default: True)) – Whether to add percentage labels in bar chart.

fontsize (float (default: 8)) – Label font size.

figsize (tuple (default: (10,2))) – Figure size.

dpi (int (default: 80)) – Figure dpi.

use_raw (bool (default: True)) – Use initial cell sizes before normalization and filtering.

show (bool (default: True)) – Show the plot, do not return axis.

save (bool or str, optional (default: None)) – If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {‘.pdf’, ‘.png’, ‘.svg’}.

Plots the proportions of abundances as pie chart.

© Copyright 2024, Theislab.

---

## scvelo.pl.paga — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pl.paga.html

**Contents:**
- scvelo.pl.paga

Plot PAGA graph with velocity-directed edges.

PAGA graph with connectivities (dashed) and transitions (solid/arrows).

Annotated data matrix.

Do not draw edges for weights below this threshold. Set to 0 if you want all edges. Discarding low-connectivity edges helps in getting a much clearer picture of the graph.

Gene name or obs annotation defining the node colors. Also plots the degree of the abstracted graph when passing ‘degree_dashed’ or ‘degree_solid’.

The node labels. If None, this defaults to the group labels stored in the categorical for which paga() has been computed.

Two-column array-like storing the x and y coordinates for drawing. Otherwise, path to a .gdf file that has been exported from Gephi or a similar graph visualization software.

Plotting layout that computes positions. ‘fa’ stands for ForceAtlas2, ‘fr’ stands for Fruchterman-Reingold, ‘rt’ stands for Reingold-Tilford, ‘eq_tree’ stands for eqally spaced tree. All but ‘fa’ and ‘eq_tree’ are igraph layouts. All other igraph layouts are also permitted.

Keywords for the layout.

Two-column array storing the x and y coordinates for initializing the layout.

For layouts with random initialization like ‘fr’, change this to use different intial states for the optimization. If None, the initial state is not reproducible.

If choosing a tree layout, this is the index of the root node or a list of root node indices. If this is a non-empty vector then the supplied node IDs are used as the roots of the trees (or a single tree if the graph is connected). If this is None or an empty list, the root vertices are automatically calculated based on topological sorting.

Key for .uns[‘paga’] that specifies the matrix that – for instance ‘transistions_confidence’ – that specifies the matrix that stores the arrows.

Key for .uns[‘paga’] that specifies the matrix that stores the edges to be drawn solid black.

Key for .uns[‘paga’] that specifies the matrix that stores the edges to be drawn dashed grey. If None, no dashed edges are drawn.

Restrict to largest connected component.

Font size for node labels.

Width of the white outline around fonts.

Increase or decrease the size of the nodes.

The power with which groups sizes influence the radius of the nodes.

Edge with scale in units of rcParams[‘lines.linewidth’].

Min width of solid edges.

Max width of solid and dashed edges.

For directed graphs, choose the size of the arrow head head’s length and width. See :py:class: matplotlib.patches.FancyArrowPatch for attribute mutation_scale for more info.

Export to gexf format to be read by graph visualization programs such as Gephi.

Whether to normalize categorical plots to color or the underlying grouping.

A matplotlib axes object for a potential colorbar.

Keyword arguments for ColorbarBase, e.g., ticks.

Add the positions to adata.uns[‘paga’].

Draw a frame around the PAGA graph.

If False, do not create the figure, simply compute the layout.

Save figure under default (if set True) or specified filename (if set str). Infer the filetype if ending on ‘.pdf’, ‘.png’, or ‘.svg’.

A matplotlib axes object.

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

If show==False, one or more Axes objects. Adds ‘pos’ to adata.uns[‘paga’] if add_pos is True.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (unknown):
```unknown
ColorbarBase
```

---

## scvelo.utils.get_transition_matrix — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.get_transition_matrix.html

**Contents:**
- scvelo.utils.get_transition_matrix

Computes cell-to-cell transition probabilities.

from the velocity graph \(\pi_{ij}\), with row-normalization \(z_i\) and kernel width \(\sigma\) (scale parameter \(\lambda = \sigma^{-1}\)).

Alternatively, use cellrank.tl.transition_matrix() to account for uncertainty in the velocity estimates.

adata (AnnData) – Annotated data matrix.

vkey (str (default: ‘velocity’)) – Name of velocity estimates to be used.

basis (str or None (default: None)) – Restrict transition to embedding if specified

backward (bool (default: False)) – Whether to use the transition matrix to push forward (False) or to pull backward (True)

self_transitions (bool (default: True)) – Allow transitions from one node to itself.

scale (float (default: 10)) – Scale parameter of gaussian kernel.

perc (float between 0 and 100 or None (default: None)) – Determines threshold of transitions to include.

use_negative_cosines (bool (default: False)) – If True, negatively similar transitions are taken into account.

weight_diffusion (float (default: 0)) – Relative weight to be given to diffusion kernel (Brownian motion)

scale_diffusion (float (default: 1)) – Scale of diffusion kernel.

weight_indirect_neighbors (float between 0 and 1 or None (default: None)) – Weight to be assigned to indirect neighbors (i.e. neighbors of higher degrees).

n_neighbors (int (default: None)) – Number of nearest neighbors to consider around each cell.

vgraph (csr matrix or None (default: None)) – Velocity graph representation to use instead of adata.uns[f’{vkey}_graph’].

Returns sparse matrix with transition probabilities.

© Copyright 2024, Theislab.

**Examples:**

Example 1 (unknown):
```unknown
cellrank.tl.transition_matrix()
```

---

## scvelo.pl.hist — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pl.hist.html

**Contents:**
- scvelo.pl.hist

arrays (: list or array (default [‘royalblue’, ‘white’, ‘forestgreen’])) – List of colors, either as names or rgb values.

alpha (list, np.ndarray or None (default: None)) – Alpha of the colors. Must be same length as colors.

bins (int or sequence (default: 50)) – If an integer is given, bins + 1 bin edges are calculated and returned, consistent with numpy.histogram. If bins is a sequence, gives bin edges, including left edge of first bin and right edge of last bin. In this case, bins is returned unmodified.

colors (: list or array (default [‘royalblue’, ‘white’, ‘forestgreen’])) – List of colors, either as names or rgb values.

labels (str or None (default: None)) – String, or sequence of strings to label clusters.

hist (bool or None (default: None)) – Whether to show histogram.

kde (bool or None (default: None)) – Whether to use kernel density estimation on data.

bw_method (str, scalar or callable, (default: None)) – The method used to calculate the estimator bandwidth. This can be ‘scott’, ‘silverman’, a scalar constant or a callable. If a scalar, this will be used directly as kde.factor. If a callable, it should take a gaussian_kde instance as only parameter and return a scalar. If None (default), nothing happens; the current kde.covariance_factor method is kept.

xlabel (str (default: None)) – Label of x-axis.

ylabel (str (default: None)) – Label of y-axis.

xlim (tuple, e.g. [0,1] or None (default: None)) – Restrict x-limits of the axis.

ylim (tuple, e.g. [0,1] or None (default: None)) – Restrict y-limits of the axis.

cutoff (tuple, e.g. [0,1] or float or None (default: None)) – Bins will be cut off below and above the cutoff values.

xscale (log or None (default: None)) – Scale of the x-axis.

yscale (log or None (default: None)) – Scale of the y-axis.

fontsize (float (default: None)) – Label font size.

legend_fontsize (int (default: None)) – Legend font size.

figsize (tuple (default: (7,5))) – Figure size.

normed (bool or None (default: None)) – Whether to normalize data.

perc (tuple, e.g. [2,98] (default: None)) – Specify percentile for continuous coloring.

exclude_zeros (bool or None (default: None)) – Whether to exclude zeros in data for the kde and hist plot.

axvline (float or None (default: None)) – Plot a vertical line at the specified x-value.

(default (axhline float or None) – Plot a horizontal line at the specified y-value.

pdf (str or None (default: None)) – probability density function to be fitted, e.g., ‘norm’, ‘t’, ‘chi’, ‘beta’, ‘gamma’, ‘laplace’ etc.

ax (matplotlib.Axes, optional (default: None)) – A matplotlib axes object. Only works if plotting a single component.

dpi (int (default: 80)) – Figure dpi.

show (bool, optional (default: None)) – Show the plot, do not return axis.

save (bool or str, optional (default: None)) – If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {‘.pdf’, ‘.png’, ‘.svg’}.

If show==False a matplotlib.Axis

© Copyright 2024, Theislab.

---

## scvelo.pl.heatmap — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pl.heatmap.html

**Contents:**
- scvelo.pl.heatmap

Plot time series for genes as heatmap.

adata (AnnData) – Annotated data matrix.

var_names (str, list of str) – Names of variables to use for the plot.

sortby (str (default: ‘latent_time’)) – Observation key to extract time data from.

layer (str (default: ‘Ms’)) – Layer key to extract count data from.

color_map (str (default: ‘viridis’)) – String denoting matplotlib color map.

col_color (str or list of str (default: None)) – String denoting matplotlib color map to use along the columns.

palette (list of str (default: ‘viridis’)) – Colors to use for plotting groups (categorical annotation).

n_convolve (int or None (default: 30)) – If int is given, data is smoothed by convolution along the x-axis with kernel size n_convolve.

standard_scale (int or None (default: 0)) – Either 0 (rows) or 1 (columns). Whether or not to standardize that dimension (each row or column), subtract minimum and divide each by its maximum.

sort (bool (default: True)) – Wether to sort the expression values given by xkey.

colorbar (bool or None (default: None)) – Whether to show colorbar.

{row (bool or None) – If True, cluster the {rows, columns}.

col}_cluster (bool or None) – If True, cluster the {rows, columns}.

context (None, or one of {paper, notebook, talk, poster}) – A dictionary of parameters or the name of a preconfigured set.

font_scale (float, optional) – Scaling factor to scale the size of the font elements.

figsize (tuple (default: (8,4))) – Figure size.

show (bool, optional (default: None)) – Show the plot, do not return axis.

save (bool or str, optional (default: None)) – If True or a str, save the figure. A string is appended to the default filename. Infer the filetype if ending on {‘.pdf’, ‘.png’, ‘.svg’}.

kwargs – Arguments: passed to seaborns clustermap, e.g., set yticklabels=True to display all gene names in all rows.

If show==False a matplotlib.Axis

© Copyright 2024, Theislab.

---

## scvelo.pl.scatter — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.pl.scatter.html

**Contents:**
- scvelo.pl.scatter

Scatter plot along observations or variables axes.

Annotated data matrix.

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

If show==False a matplotlib.Axis

© Copyright 2024, Theislab.

---
