# Cellchat-Pkg-Local-Fixed - Visualization Tools

**Pages:** 23

---

## Circle plot showing differential cell-cell communication network between two datasets

**URL:** http://127.0.0.1:9160/man_html/netVisual_diffInteraction.html

**Contents:**
- Circle plot showing differential cell-cell communication network between two datasets
  - Description
  - Usage
  - Arguments
  - Value

The width of edges represent the relative number of interactions or interaction strength. Red (or blue) colored edges represent increased (or decreased) signaling in the second dataset compared to the first one.

A merged CellChat objects

a numerical vector giving the datasets for comparison in object.list; e.g., comparison = c(1,2)

"count" or "weight". "count": comparing the number of interactions; "weight": comparing the total interaction weights (strength)

Colors represent different cell groups

Colors for indicating whether the signaling is increased ('color.edge[1]') or decreased ('color.edge[2]')

the name of the title

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

whether remove the isolate nodes in the communication network

the fraction of interactions to show

whether scale the weight

The weight of vertex: either a scale value or a vector

the maximum weight of vertex; defualt = max(vertex.weight)

the maximum vertex size for visualization

The label size of vertex

The color of label for vertex

the maximum weight of edge; defualt = max(net)

The maximum edge width for visualization

the transprency of edge

Whether or not shows the label of edges

The color for single arrow

The size of label for arrows

Specifies whether to draw curved edges, or not. This can be a logical or a numeric vector or scalar. First the vector is replicated to have the same length as the number of edges in the graph. Then it is interpreted for each edge separately. A numeric value specifies the curvature of the edge; zero curvature means straight edges, negative values means the edge bends clockwise, positive values the opposite. TRUE means curvature 0.5, FALSE means curvature zero

The shape of the vertex, currently “circle”, “square”, “csquare”, “rectangle”, “crectangle”, “vrectangle”, “pie” (see vertex.shape.pie), ‘sphere’, and “none” are supported, and only by the plot.igraph command. “none” does not draw the vertices at all, although vertex label are plotted (if given). See shapes for details about vertex shapes and vertex.shape.pie for using pie charts as vertices.

The layout specification. It must be a call to a layout specification function.

The amount of empty space below, over, at the left and right of the plot, it is a numeric vector of length four. Usually values between 0 and 0.5 are meaningful, but negative values are also possible, that will make the plot zoom in to a part of the graph. If it is shorter than four then it is recycled.

an object of class "recordedplot"

**Examples:**

Example 1 (unknown):
```unknown
netVisual_diffInteraction(
  object,
  comparison = c(1, 2),
  measure = c("count", "weight", "count.merged", "weight.merged"),
  color.use = NULL,
  color.edge = c("#b2182b", "#2166ac"),
  title.name = NULL,
  sources.use = NULL,
  targets.use = NULL,
  remove.isolate = FALSE,
  top = 1,
  weight.scale = FALSE,
  vertex.weight = 20,
  vertex.weight.max = NULL,
  vertex.size.max = 15,
  vertex.label.cex = 1,
  vertex.label.color = "black",
  edge.weight.max = NULL,
  edge.width.max = 8,
  alpha.edge = 0.6,
  label.edge = FALSE,
  edge.label.color = "black",
  edge.label.cex = 0.8,
  edge.curved = 0.2,
  shape = "circle",
  layout = in_circle(),
  margin = 0.2,
  arrow.width = 1,
  arrow.size = 0.2
)
```

Example 2 (R):
```R
netVisual_diffInteraction(
  object,
  comparison = c(1, 2),
  measure = c("count", "weight", "count.merged", "weight.merged"),
  color.use = NULL,
  color.edge = c("#b2182b", "#2166ac"),
  title.name = NULL,
  sources.use = NULL,
  targets.use = NULL,
  remove.isolate = FALSE,
  top = 1,
  weight.scale = FALSE,
  vertex.weight = 20,
  vertex.weight.max = NULL,
  vertex.size.max = 15,
  vertex.label.cex = 1,
  vertex.label.color = "black",
  edge.weight.max = NULL,
  edge.width.max = 8,
  alpha.edge = 0.6,
  label.edge = FALSE,
  edge.label.color = "black",
  edge.label.cex = 0.8,
  edge.curved = 0.2,
  shape = "circle",
  layout = in_circle(),
  margin = 0.2,
  arrow.width = 1,
  arrow.size = 0.2
)
```

Example 3 (unknown):
```unknown
sources.use
```

Example 4 (unknown):
```unknown
targets.use
```

Example 5 (unknown):
```unknown
remove.isolate
```

Example 6 (unknown):
```unknown
weight.scale
```

Example 7 (unknown):
```unknown
vertex.weight
```

Example 8 (unknown):
```unknown
vertex.weight.max
```

Example 9 (unknown):
```unknown
vertex.size.max
```

Example 10 (unknown):
```unknown
vertex.label.cex
```

Example 11 (unknown):
```unknown
vertex.label.color
```

Example 12 (unknown):
```unknown
edge.weight.max
```

Example 13 (unknown):
```unknown
edge.width.max
```

Example 14 (unknown):
```unknown
edge.label.color
```

Example 15 (unknown):
```unknown
edge.label.cex
```

Example 16 (unknown):
```unknown
edge.curved
```

Example 17 (unknown):
```unknown
arrow.width
```

---

## Visualize spatial cell groups

**URL:** http://127.0.0.1:9160/man_html/spatialDimPlot.html

**Contents:**
- Visualize spatial cell groups
  - Description
  - Usage
  - Arguments

This function takes a CellChat object as input, and then plot cell groups of interest.

defining the color for each cell group

Name of one metadata columns to group (color) cells. Default is the defined cell groups in CellChat object

the sample name used for visualization, which should be the element in 'object@meta$samples'.

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups

a vector giving the index or the name of cell groups of interest

the transparency of individual spot

the shape of individual spot

the text size on the legend

number of columns of the legend text

arrange the legend text byrow or not

**Examples:**

Example 1 (unknown):
```unknown
spatialDimPlot(
  object,
  color.use = NULL,
  group.by = NULL,
  sample.use = NULL,
  sources.use = NULL,
  targets.use = NULL,
  idents.use = NULL,
  alpha = 1,
  shape.by = 16,
  title.name = NULL,
  point.size = 2.4,
  legend.size = 5,
  legend.text.size = 8,
  legend.position = "right",
  ncol = 1,
  byrow = FALSE
)
```

Example 2 (R):
```R
spatialDimPlot(
  object,
  color.use = NULL,
  group.by = NULL,
  sample.use = NULL,
  sources.use = NULL,
  targets.use = NULL,
  idents.use = NULL,
  alpha = 1,
  shape.by = 16,
  title.name = NULL,
  point.size = 2.4,
  legend.size = 5,
  legend.text.size = 8,
  legend.position = "right",
  ncol = 1,
  byrow = FALSE
)
```

Example 3 (unknown):
```unknown
sources.use
```

Example 4 (unknown):
```unknown
targets.use
```

Example 5 (unknown):
```unknown
legend.size
```

Example 6 (unknown):
```unknown
legend.text.size
```

Example 7 (unknown):
```unknown
legend.position
```

---

## Visualization of (differential) number of interactions

**URL:** http://127.0.0.1:9160/man_html/netVisual_barplot.html

**Contents:**
- Visualization of (differential) number of interactions
  - Description
  - Usage
  - Arguments
  - Value

Visualization of (differential) number of interactions

A merged CellChat object or a single CellChat object

a numerical vector giving the datasets for comparison in object.list; e.g., comparison = c(1,2)

"count" or "weight". "count": comparing the number of interactions; "weight": comparing the total interaction weights (strength)

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

retain the complementary set

a character vector giving the name of signaling networks in a single CellChat object

the slot name of object. Set is to be "netP" if input signaling is a pathway name; Set is to be "net" if input signaling is a ligand-receptor pair

the character vector defining the color of each cell group

the name of the title

do rotation for the x-ticklabels

Parameters passing to 'barplot_internal'

**Examples:**

Example 1 (unknown):
```unknown
netVisual_barplot(
  object,
  comparison = c(1, 2),
  measure = c("count", "weight"),
  sources.use = NULL,
  targets.use = NULL,
  invert.source = FALSE,
  invert.target = FALSE,
  signaling = NULL,
  slot.name = c("netP", "net"),
  color.use = NULL,
  title.name = NULL,
  x.lab.rot = FALSE,
  ...
)
```

Example 2 (R):
```R
netVisual_barplot(
  object,
  comparison = c(1, 2),
  measure = c("count", "weight"),
  sources.use = NULL,
  targets.use = NULL,
  invert.source = FALSE,
  invert.target = FALSE,
  signaling = NULL,
  slot.name = c("netP", "net"),
  color.use = NULL,
  title.name = NULL,
  x.lab.rot = FALSE,
  ...
)
```

Example 3 (unknown):
```unknown
sources.use
```

Example 4 (unknown):
```unknown
targets.use
```

Example 5 (unknown):
```unknown
invert.source
```

Example 6 (unknown):
```unknown
invert.target
```

---

## Circle plot of cell-cell communication network

**URL:** http://127.0.0.1:9160/man_html/netVisual_circle.html

**Contents:**
- Circle plot of cell-cell communication network
  - Description
  - Usage
  - Arguments
  - Value

The width of edges represent the strength of the communication.

A weighted matrix representing the connections

Colors represent different cell groups

the name of the title

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

a vector giving the index or the name of cell groups of interest.

whether remove the isolate nodes in the communication network

the fraction of interactions to show

whether scale the weight

The weight of vertex: either a scale value or a vector

the maximum weight of vertex; defualt = max(vertex.weight)

the maximum vertex size for visualization

The label size of vertex

The color of label for vertex

the maximum weight of edge; defualt = max(net)

The maximum edge width for visualization

the transprency of edge

Whether or not shows the label of edges

The color for single arrow

The size of label for arrows

Specifies whether to draw curved edges, or not. This can be a logical or a numeric vector or scalar. First the vector is replicated to have the same length as the number of edges in the graph. Then it is interpreted for each edge separately. A numeric value specifies the curvature of the edge; zero curvature means straight edges, negative values means the edge bends clockwise, positive values the opposite. TRUE means curvature 0.5, FALSE means curvature zero

The shape of the vertex, currently “circle”, “square”, “csquare”, “rectangle”, “crectangle”, “vrectangle”, “pie” (see vertex.shape.pie), ‘sphere’, and “none” are supported, and only by the plot.igraph command. “none” does not draw the vertices at all, although vertex label are plotted (if given). See shapes for details about vertex shapes and vertex.shape.pie for using pie charts as vertices.

The layout specification. It must be a call to a layout specification function.

The amount of empty space below, over, at the left and right of the plot, it is a numeric vector of length four. Usually values between 0 and 0.5 are meaningful, but negative values are also possible, that will make the plot zoom in to a part of the graph. If it is shorter than four then it is recycled.

Deprecated. Use 'vertex.weight'

the x- and y-coordinates to add the text

an object of class "recordedplot"

**Examples:**

Example 1 (unknown):
```unknown
netVisual_circle(
  net,
  color.use = NULL,
  title.name = NULL,
  sources.use = NULL,
  targets.use = NULL,
  idents.use = NULL,
  remove.isolate = FALSE,
  top = 1,
  weight.scale = FALSE,
  vertex.weight = 20,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  vertex.label.cex = 1,
  vertex.label.color = "black",
  edge.weight.max = NULL,
  edge.width.max = 8,
  alpha.edge = 0.6,
  label.edge = FALSE,
  edge.label.color = "black",
  edge.label.cex = 0.8,
  edge.curved = 0.2,
  shape = "circle",
  layout = in_circle(),
  margin = 0.2,
  vertex.size = NULL,
  arrow.width = 1,
  arrow.size = 0.2,
  text.x = 0,
  text.y = 1.5
)
```

Example 2 (R):
```R
netVisual_circle(
  net,
  color.use = NULL,
  title.name = NULL,
  sources.use = NULL,
  targets.use = NULL,
  idents.use = NULL,
  remove.isolate = FALSE,
  top = 1,
  weight.scale = FALSE,
  vertex.weight = 20,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  vertex.label.cex = 1,
  vertex.label.color = "black",
  edge.weight.max = NULL,
  edge.width.max = 8,
  alpha.edge = 0.6,
  label.edge = FALSE,
  edge.label.color = "black",
  edge.label.cex = 0.8,
  edge.curved = 0.2,
  shape = "circle",
  layout = in_circle(),
  margin = 0.2,
  vertex.size = NULL,
  arrow.width = 1,
  arrow.size = 0.2,
  text.x = 0,
  text.y = 1.5
)
```

Example 3 (unknown):
```unknown
sources.use
```

Example 4 (unknown):
```unknown
targets.use
```

Example 5 (unknown):
```unknown
remove.isolate
```

Example 6 (unknown):
```unknown
weight.scale
```

Example 7 (unknown):
```unknown
vertex.weight
```

Example 8 (unknown):
```unknown
vertex.weight.max
```

Example 9 (unknown):
```unknown
vertex.size.max
```

Example 10 (unknown):
```unknown
vertex.label.cex
```

Example 11 (unknown):
```unknown
vertex.label.color
```

Example 12 (unknown):
```unknown
edge.weight.max
```

Example 13 (unknown):
```unknown
edge.width.max
```

Example 14 (unknown):
```unknown
edge.label.color
```

Example 15 (unknown):
```unknown
edge.label.cex
```

Example 16 (unknown):
```unknown
edge.curved
```

Example 17 (unknown):
```unknown
vertex.size
```

Example 18 (unknown):
```unknown
arrow.width
```

---

## Hierarchy plot of cell-cell communications sending to cell groups in vertex.receiver

**URL:** http://127.0.0.1:9160/man_html/netVisual_hierarchy1.html

**Contents:**
- Hierarchy plot of cell-cell communications sending to cell groups in vertex.receiver
  - Description
  - Usage
  - Arguments
  - Value

The width of edges represent the strength of the communication.

a weighted matrix defining the signaling network

a numeric vector giving the index of the cell groups as targets in the first hierarchy plot

the character vector defining the color of each cell group

alternative signaling pathway name to show on the plot

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

whether remove the isolate nodes in the communication network

the fraction of interactions to show

whether rescale the edge weights

The weight of vertex: either a scale value or a vector

the maximum weight of vertex; defualt = max(vertex.weight)

the maximum vertex size for visualization

the maximum weight of edge; defualt = max(net)

The maximum edge width for visualization

the transprency of edge

the distance between labels and dot position

the space between different columns in the plot

the space between different rows in the plot

The shape of the vertex, currently “circle”, “square”, “csquare”, “rectangle”, “crectangle”, “vrectangle”, “pie” (see vertex.shape.pie), ‘sphere’, and “none” are supported, and only by the plot.igraph command. “none” does not draw the vertices at all, although vertex label are plotted (if given). See shapes for details about vertex shapes and vertex.shape.pie for using pie charts as vertices.

Specifies whether to draw curved edges, or not. This can be a logical or a numeric vector or scalar. First the vector is replicated to have the same length as the number of edges in the graph. Then it is interpreted for each edge separately. A numeric value specifies the curvature of the edge; zero curvature means straight edges, negative values means the edge bends clockwise, positive values the opposite. TRUE means curvature 0.5, FALSE means curvature zero

The amount of empty space below, over, at the left and right of the plot, it is a numeric vector of length four. Usually values between 0 and 0.5 are meaningful, but negative values are also possible, that will make the plot zoom in to a part of the graph. If it is shorter than four then it is recycled.

The label size of vertex

The color of label for vertex

The color for single arrow

The size of label for arrows

Deprecated. Use 'vertex.weight'

an object of class "recordedplot"

**Examples:**

Example 1 (unknown):
```unknown
netVisual_hierarchy1(
  net,
  vertex.receiver,
  color.use = NULL,
  title.name = NULL,
  sources.use = NULL,
  targets.use = NULL,
  remove.isolate = FALSE,
  top = 1,
  weight.scale = FALSE,
  vertex.weight = 20,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  edge.weight.max = NULL,
  edge.width.max = 8,
  alpha.edge = 0.6,
  label.dist = 2.8,
  space.v = 1.5,
  space.h = 1.6,
  shape = NULL,
  label.edge = FALSE,
  edge.curved = 0,
  margin = 0.2,
  vertex.label.cex = 0.6,
  vertex.label.color = "black",
  arrow.width = 1,
  arrow.size = 0.2,
  edge.label.color = "black",
  edge.label.cex = 0.5,
  vertex.size = NULL
)
```

Example 2 (R):
```R
netVisual_hierarchy1(
  net,
  vertex.receiver,
  color.use = NULL,
  title.name = NULL,
  sources.use = NULL,
  targets.use = NULL,
  remove.isolate = FALSE,
  top = 1,
  weight.scale = FALSE,
  vertex.weight = 20,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  edge.weight.max = NULL,
  edge.width.max = 8,
  alpha.edge = 0.6,
  label.dist = 2.8,
  space.v = 1.5,
  space.h = 1.6,
  shape = NULL,
  label.edge = FALSE,
  edge.curved = 0,
  margin = 0.2,
  vertex.label.cex = 0.6,
  vertex.label.color = "black",
  arrow.width = 1,
  arrow.size = 0.2,
  edge.label.color = "black",
  edge.label.cex = 0.5,
  vertex.size = NULL
)
```

Example 3 (unknown):
```unknown
vertex.receiver
```

Example 4 (unknown):
```unknown
sources.use
```

Example 5 (unknown):
```unknown
targets.use
```

Example 6 (unknown):
```unknown
remove.isolate
```

Example 7 (unknown):
```unknown
weight.scale
```

Example 8 (unknown):
```unknown
vertex.weight
```

Example 9 (unknown):
```unknown
vertex.weight.max
```

Example 10 (unknown):
```unknown
vertex.size.max
```

Example 11 (unknown):
```unknown
edge.weight.max
```

Example 12 (unknown):
```unknown
edge.width.max
```

Example 13 (unknown):
```unknown
edge.curved
```

Example 14 (unknown):
```unknown
vertex.label.cex
```

Example 15 (unknown):
```unknown
vertex.label.color
```

Example 16 (unknown):
```unknown
arrow.width
```

Example 17 (unknown):
```unknown
edge.label.color
```

Example 18 (unknown):
```unknown
edge.label.cex
```

Example 19 (unknown):
```unknown
vertex.size
```

---

## Spatial plot of cell-cell communication network

**URL:** http://127.0.0.1:9160/man_html/netVisual_spatial.html

**Contents:**
- Spatial plot of cell-cell communication network
  - Description
  - Usage
  - Arguments
  - Value

Autocrine interactions are omitted on this plot. Group centroids may be not accurate for some data due to complex geometry. The width of edges represent the strength of the communication.

A weighted matrix representing the connections

a data matrix in which each row gives the spatial locations/coordinates of each cell/spot

a data frame with at least two columns named 'labels' and 'samples'. 'meta$labels' is a vector giving the group label of each cell/spot. 'meta$samples' is a factor vector defining the sample labels of each dataset. The length should be the same as the number of rows in 'coordinates'.

the sample used for visualization, which should be the element in 'meta$samples'.

Colors represent different cell groups

the name of the title

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

a vector giving the index or the name of cell groups of interest.

whether remove the isolate nodes in the communication network

whether remove the self-loop in the communication network. Default: TRUE

the fraction of interactions to show

whether scale the weight

The weight of vertex: either a scale value or a vector

the maximum weight of vertex; defualt = max(vertex.weight)

the maximum vertex size for visualization

The label size of vertex

The color of label for vertex

the maximum weight of edge; defualt = max(net)

The maximum edge width for visualization

Specifies whether to draw curved edges, or not. This can be a logical or a numeric vector or scalar. First the vector is replicated to have the same length as the number of edges in the graph. Then it is interpreted for each edge separately. A numeric value specifies the curvature of the edge; zero curvature means straight edges, negative values means the edge bends clockwise, positive values the opposite. TRUE means curvature 0.5, FALSE means curvature zero

the transprency of edge

the transparency of individual spots

**Examples:**

Example 1 (unknown):
```unknown
netVisual_spatial(
  net,
  coordinates,
  meta,
  sample.use = NULL,
  color.use = NULL,
  title.name = NULL,
  sources.use = NULL,
  targets.use = NULL,
  idents.use = NULL,
  remove.isolate = FALSE,
  remove.loop = TRUE,
  top = 1,
  weight.scale = FALSE,
  vertex.weight = 20,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  vertex.label.cex = 5,
  vertex.label.color = "black",
  edge.weight.max = NULL,
  edge.width.max = 8,
  edge.curved = 0.2,
  alpha.edge = 0.6,
  arrow.angle = 5,
  arrow.size = 0.2,
  alpha.image = 0.15,
  point.size = 1.5,
  legend.size = 5
)
```

Example 2 (R):
```R
netVisual_spatial(
  net,
  coordinates,
  meta,
  sample.use = NULL,
  color.use = NULL,
  title.name = NULL,
  sources.use = NULL,
  targets.use = NULL,
  idents.use = NULL,
  remove.isolate = FALSE,
  remove.loop = TRUE,
  top = 1,
  weight.scale = FALSE,
  vertex.weight = 20,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  vertex.label.cex = 5,
  vertex.label.color = "black",
  edge.weight.max = NULL,
  edge.width.max = 8,
  edge.curved = 0.2,
  alpha.edge = 0.6,
  arrow.angle = 5,
  arrow.size = 0.2,
  alpha.image = 0.15,
  point.size = 1.5,
  legend.size = 5
)
```

Example 3 (unknown):
```unknown
coordinates
```

Example 4 (unknown):
```unknown
sources.use
```

Example 5 (unknown):
```unknown
targets.use
```

Example 6 (unknown):
```unknown
remove.isolate
```

Example 7 (unknown):
```unknown
remove.loop
```

Example 8 (unknown):
```unknown
weight.scale
```

Example 9 (unknown):
```unknown
vertex.weight
```

Example 10 (unknown):
```unknown
vertex.weight.max
```

Example 11 (unknown):
```unknown
vertex.size.max
```

Example 12 (unknown):
```unknown
vertex.label.cex
```

Example 13 (unknown):
```unknown
vertex.label.color
```

Example 14 (unknown):
```unknown
edge.weight.max
```

Example 15 (unknown):
```unknown
edge.width.max
```

Example 16 (unknown):
```unknown
edge.curved
```

Example 17 (unknown):
```unknown
arrow.angle
```

Example 18 (unknown):
```unknown
alpha.image
```

Example 19 (unknown):
```unknown
legend.size
```

---

## Bar plot for average gene expression

**URL:** http://127.0.0.1:9160/man_html/barPlot.html

**Contents:**
- Bar plot for average gene expression
  - Description
  - Usage
  - Arguments
  - Value

Please check barplot_internalfor detailed description of the arguments.

Features to plot (gene expression, metrics)

Name of one or more metadata columns to group (color) cells by (for example, orig.ident); pass 'ident' to group by identity class

Name of a metadata column to split plot by;

defining the color for each condition/dataset

methods for computing the average gene expression per cell group. By default = "truncatedMean", where a value should be assigned to 'trim;

the fraction (0 to 0.5) of observations to be trimmed from each end of x before the mean is computed.

Name of assay to use, defaults to the active assay

whether do rotation for the x.tick.label

number of columns to show in the plot

Extra parameters passed to barplot_internal

**Examples:**

Example 1 (unknown):
```unknown
barplot_internal
```

Example 2 (unknown):
```unknown
barPlot(
  object,
  features,
  group.by = NULL,
  split.by = NULL,
  color.use = NULL,
  method = c("truncatedMean", "triMean", "median"),
  trim = 0.1,
  assay = "RNA",
  x.lab.rot = FALSE,
  ncol = 1,
  ...
)
```

Example 3 (R):
```R
barPlot(
  object,
  features,
  group.by = NULL,
  split.by = NULL,
  color.use = NULL,
  method = c("truncatedMean", "triMean", "median"),
  trim = 0.1,
  assay = "RNA",
  x.lab.rot = FALSE,
  ncol = 1,
  ...
)
```

---

## Hierarchy plot of cell-cell communication sending to cell groups not in vertex.receiver

**URL:** http://127.0.0.1:9160/man_html/netVisual_hierarchy2.html

**Contents:**
- Hierarchy plot of cell-cell communication sending to cell groups not in vertex.receiver
  - Description
  - Usage
  - Arguments
  - Value

This function loads the significant interactions as a weighted matrix, and colors represent different types of cells as a structure. The width of edges represent the strength of the communication.

a weighted matrix defining the signaling network

a numeric vector giving the index of the cell groups as targets in the first hierarchy plot

the character vector defining the color of each cell group

alternative signaling pathway name to show on the plot

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

whether remove the isolate nodes in the communication network

the fraction of interactions to show

whether rescale the edge weights

The weight of vertex: either a scale value or a vector

the maximum weight of vertex; defualt = max(vertex.weight)

the maximum vertex size for visualization

the maximum weight of edge; defualt = max(net)

The maximum edge width for visualization

the transprency of edge

the distance between labels and dot position

the space between different columns in the plot

the space between different rows in the plot

The shape of the vertex, currently “circle”, “square”, “csquare”, “rectangle”, “crectangle”, “vrectangle”, “pie” (see vertex.shape.pie), ‘sphere’, and “none” are supported, and only by the plot.igraph command. “none” does not draw the vertices at all, although vertex label are plotted (if given). See shapes for details about vertex shapes and vertex.shape.pie for using pie charts as vertices.

Whether or not shows the label of edges (number of connections between different cell types)

Specifies whether to draw curved edges, or not. This can be a logical or a numeric vector or scalar. First the vector is replicated to have the same length as the number of edges in the graph. Then it is interpreted for each edge separately. A numeric value specifies the curvature of the edge; zero curvature means straight edges, negative values means the edge bends clockwise, positive values the opposite. TRUE means curvature 0.5, FALSE means curvature zero

The amount of empty space below, over, at the left and right of the plot, it is a numeric vector of length four. Usually values between 0 and 0.5 are meaningful, but negative values are also possible, that will make the plot zoom in to a part of the graph. If it is shorter than four then it is recycled.

The label size of vertex

The color of label for vertex

The color for single arrow

The size of label for arrows

Deprecated. Use 'vertex.weight'

an object of class "recordedplot"

**Examples:**

Example 1 (unknown):
```unknown
netVisual_hierarchy2(
  net,
  vertex.receiver,
  color.use = NULL,
  title.name = NULL,
  sources.use = NULL,
  targets.use = NULL,
  remove.isolate = FALSE,
  top = 1,
  weight.scale = FALSE,
  vertex.weight = 20,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  edge.weight.max = NULL,
  edge.width.max = 8,
  alpha.edge = 0.6,
  label.dist = 2.8,
  space.v = 1.5,
  space.h = 1.6,
  shape = NULL,
  label.edge = FALSE,
  edge.curved = 0,
  margin = 0.2,
  vertex.label.cex = 0.6,
  vertex.label.color = "black",
  arrow.width = 1,
  arrow.size = 0.2,
  edge.label.color = "black",
  edge.label.cex = 0.5,
  vertex.size = NULL
)
```

Example 2 (R):
```R
netVisual_hierarchy2(
  net,
  vertex.receiver,
  color.use = NULL,
  title.name = NULL,
  sources.use = NULL,
  targets.use = NULL,
  remove.isolate = FALSE,
  top = 1,
  weight.scale = FALSE,
  vertex.weight = 20,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  edge.weight.max = NULL,
  edge.width.max = 8,
  alpha.edge = 0.6,
  label.dist = 2.8,
  space.v = 1.5,
  space.h = 1.6,
  shape = NULL,
  label.edge = FALSE,
  edge.curved = 0,
  margin = 0.2,
  vertex.label.cex = 0.6,
  vertex.label.color = "black",
  arrow.width = 1,
  arrow.size = 0.2,
  edge.label.color = "black",
  edge.label.cex = 0.5,
  vertex.size = NULL
)
```

Example 3 (unknown):
```unknown
vertex.receiver
```

Example 4 (unknown):
```unknown
sources.use
```

Example 5 (unknown):
```unknown
targets.use
```

Example 6 (unknown):
```unknown
remove.isolate
```

Example 7 (unknown):
```unknown
weight.scale
```

Example 8 (unknown):
```unknown
vertex.weight
```

Example 9 (unknown):
```unknown
vertex.weight.max
```

Example 10 (unknown):
```unknown
vertex.size.max
```

Example 11 (unknown):
```unknown
edge.weight.max
```

Example 12 (unknown):
```unknown
edge.width.max
```

Example 13 (unknown):
```unknown
edge.curved
```

Example 14 (unknown):
```unknown
vertex.label.cex
```

Example 15 (unknown):
```unknown
vertex.label.color
```

Example 16 (unknown):
```unknown
arrow.width
```

Example 17 (unknown):
```unknown
edge.label.color
```

Example 18 (unknown):
```unknown
edge.label.cex
```

Example 19 (unknown):
```unknown
vertex.size
```

---

## Visualize the inferred signaling network of individual L-R pairs

**URL:** http://127.0.0.1:9160/man_html/netVisual_individual.html

**Contents:**
- Visualize the inferred signaling network of individual L-R pairs
  - Description
  - Usage
  - Arguments
  - Value

Visualize the inferred signaling network of individual L-R pairs

a signaling pathway name

alternative signaling pathway name to show on the plot

a char vector or a data frame consisting of one column named "interaction_name", defining the L-R pairs of interest

the character vector defining the color of each cell group

a numeric vector giving the index of the cell groups as targets in the first hierarchy plot

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

the fraction of interactions to show

whether remove the isolate nodes in the communication network

The weight of vertex: either a scale value or a vector.

Default is a scale value being 1, indicating all vertex is plotted in the same size;

Set 'vertex.weight' as a vector to plot vertex in different size; setting 'vertex.weight = NULL' will have vertex with different size that are portional to the number of cells in each cell group.

the maximum weight of vertex; defualt = max(vertex.weight)

the maximum vertex size for visualization

The label size of vertex in the network

whether scale the edge weight

the maximum weight of edge; defualt = max(net)

The maximum edge width for visualization

whether do graphics initiation using par(...). If graphics.init=FALSE, USERS can use par() in a more fexible way

"hierarchy", "circle" or "chord"

threshold of the p-value for determining significant interaction Parameters below are set for "spatial" diagram. Please also check the function 'netVisual_spatial' for more parameters.

the transparency of individual spots

Parameters below are set for "chord" diagram. Please also check the function 'netVisual_chord_cell' for more parameters.

A named group labels for making multiple-group Chord diagrams. The sector names should be used as the names in the vector. The order of group controls the sector orders and if group is set as a factor, the order of levels controls the order of groups.

a char vector defining the cell type orders (sector orders)

Small gap between sectors.

Gap between the different sets of sectors, which are defined in the 'group' parameter

scale each sector to same width; default = FALSE; however, it is set to be TRUE when remove.isolate = TRUE

if the ratio of the width of certain grid compared to the whole circle is less than this value, the grid is removed on the plot. Set it to value less than zero if you want to keep all tiny grid.

whether show the figure legend

adjust the legend position

number of columns when displaying the figures using "circle" or "chord"

other parameters (e.g.,vertex.label.cex, vertex.label.color, alpha.edge, label.edge, edge.label.color, edge.label.cex, edge.curved, text.x, text.y) passing to 'netVisual_hierarchy1','netVisual_hierarchy2','netVisual_circle'. NB: some parameters might be not supported

an object of class "recordedplot"

**Examples:**

Example 1 (unknown):
```unknown
netVisual_individual(
  object,
  signaling,
  signaling.name = NULL,
  pairLR.use = NULL,
  color.use = NULL,
  vertex.receiver = NULL,
  sources.use = NULL,
  targets.use = NULL,
  top = 1,
  remove.isolate = FALSE,
  vertex.weight = 1,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  vertex.label.cex = 0.8,
  weight.scale = TRUE,
  edge.weight.max = NULL,
  edge.width.max = 8,
  graphics.init = TRUE,
  layout = c("circle", "hierarchy", "chord", "spatial"),
  height = 5,
  thresh = 0.05,
  alpha.image = 0.15,
  point.size = 1.5,
  group = NULL,
  cell.order = NULL,
  small.gap = 1,
  big.gap = 10,
  scale = FALSE,
  reduce = -1,
  show.legend = FALSE,
  legend.pos.x = 20,
  legend.pos.y = 20,
  nCol = NULL,
  ...
)
```

Example 2 (R):
```R
netVisual_individual(
  object,
  signaling,
  signaling.name = NULL,
  pairLR.use = NULL,
  color.use = NULL,
  vertex.receiver = NULL,
  sources.use = NULL,
  targets.use = NULL,
  top = 1,
  remove.isolate = FALSE,
  vertex.weight = 1,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  vertex.label.cex = 0.8,
  weight.scale = TRUE,
  edge.weight.max = NULL,
  edge.width.max = 8,
  graphics.init = TRUE,
  layout = c("circle", "hierarchy", "chord", "spatial"),
  height = 5,
  thresh = 0.05,
  alpha.image = 0.15,
  point.size = 1.5,
  group = NULL,
  cell.order = NULL,
  small.gap = 1,
  big.gap = 10,
  scale = FALSE,
  reduce = -1,
  show.legend = FALSE,
  legend.pos.x = 20,
  legend.pos.y = 20,
  nCol = NULL,
  ...
)
```

Example 3 (unknown):
```unknown
signaling.name
```

Example 4 (unknown):
```unknown
vertex.receiver
```

Example 5 (unknown):
```unknown
sources.use
```

Example 6 (unknown):
```unknown
targets.use
```

Example 7 (unknown):
```unknown
remove.isolate
```

Example 8 (unknown):
```unknown
vertex.weight
```

Example 9 (unknown):
```unknown
vertex.weight.max
```

Example 10 (unknown):
```unknown
vertex.size.max
```

Example 11 (unknown):
```unknown
vertex.label.cex
```

Example 12 (unknown):
```unknown
weight.scale
```

Example 13 (unknown):
```unknown
edge.weight.max
```

Example 14 (unknown):
```unknown
edge.width.max
```

Example 15 (unknown):
```unknown
graphics.init
```

Example 16 (unknown):
```unknown
alpha.image
```

Example 17 (unknown):
```unknown
show.legend
```

Example 18 (unknown):
```unknown
legend.pos.x
```

Example 19 (unknown):
```unknown
legend.pos.y
```

---

## Visualization of network using heatmap

**URL:** http://127.0.0.1:9160/man_html/netVisual_heatmap.html

**Contents:**
- Visualization of network using heatmap
  - Description
  - Usage
  - Arguments
  - Details
  - Value

This heatmap can be used to 1) show differential number of interactions or interaction strength in the cell-cell communication network between two datasets; 2) the number of interactions or interaction strength in a single dataset; 3) the inferred cell-cell communication network in a single dataset, defined by 'signaling'. Please see @Details below for detailed explanations of this heatmap plot.

A merged CellChat object or a single CellChat object

a numerical vector giving the datasets for comparison in object.list; e.g., comparison = c(1,2)

"count" or "weight". "count": comparing the number of interactions; "weight": comparing the total interaction weights (strength)

a character vector giving the name of signaling networks in a single CellChat object

the slot name of object. Set is to be "netP" if input signaling is a pathway name; Set is to be "net" if input signaling is a ligand-receptor pair

the character vector defining the color of each cell group

A vector of two colors corresponding to max/min values, or a color name in brewer.pal only when the data in the heatmap do not contain negative values. By default, color.heatmap = c('#2166ac','#b2182b') when taking a merged CellChat object as input; color.heatmap = "Reds" when taking a single CellChat object as input.

the name of the title

set the range of the top barplot (e.g., ylim.top = c(0, 4))

set the range of the right barplot (e.g., ylim.right = c(0, 5))

font size of the title

whether cluster columns

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

whether remove the isolate nodes in the communication network

a vector giving the index or the name of row or columns to show in the heatmap

When show differential number of interactions or interaction strength in the cell-cell communication network between two datasets, the width of edges represent the relative number of interactions or interaction strength. Red (or blue) colored edges represent increased (or decreased) signaling in the second dataset compared to the first one.

The top colored bar plot represents the sum of absolute values displayed in each column of the heatmap. The right colored bar plot represents the sum of absolute values in each row.

an object of ComplexHeatmap

**Examples:**

Example 1 (unknown):
```unknown
netVisual_heatmap(
  object,
  comparison = c(1, 2),
  measure = c("count", "weight"),
  signaling = NULL,
  slot.name = c("netP", "net"),
  color.use = NULL,
  color.heatmap = NULL,
  title.name = NULL,
  width = NULL,
  height = NULL,
  ylim.top = NULL,
  ylim.right = NULL,
  font.size = 8,
  font.size.title = 10,
  cluster.rows = FALSE,
  cluster.cols = FALSE,
  sources.use = NULL,
  targets.use = NULL,
  remove.isolate = FALSE,
  row.show = NULL,
  col.show = NULL
)
```

Example 2 (R):
```R
netVisual_heatmap(
  object,
  comparison = c(1, 2),
  measure = c("count", "weight"),
  signaling = NULL,
  slot.name = c("netP", "net"),
  color.use = NULL,
  color.heatmap = NULL,
  title.name = NULL,
  width = NULL,
  height = NULL,
  ylim.top = NULL,
  ylim.right = NULL,
  font.size = 8,
  font.size.title = 10,
  cluster.rows = FALSE,
  cluster.cols = FALSE,
  sources.use = NULL,
  targets.use = NULL,
  remove.isolate = FALSE,
  row.show = NULL,
  col.show = NULL
)
```

Example 3 (unknown):
```unknown
color.heatmap
```

Example 4 (unknown):
```unknown
font.size.title
```

Example 5 (unknown):
```unknown
cluster.rows
```

Example 6 (unknown):
```unknown
cluster.cols
```

Example 7 (unknown):
```unknown
sources.use
```

Example 8 (unknown):
```unknown
targets.use
```

Example 9 (unknown):
```unknown
remove.isolate
```

---

## Plot pie chart

**URL:** http://127.0.0.1:9160/man_html/pieChart.html

**Contents:**
- Plot pie chart
  - Description
  - Usage
  - Arguments

the name of the variable in CellChatDB interaction_input

**Examples:**

Example 1 (unknown):
```unknown
pieChart(df, label.size = 2.5, color.use = NULL, title = "")
```

Example 2 (R):
```R
pieChart(df, label.size = 2.5, color.use = NULL, title = "")
```

---

## Visualize the inferred cell-cell communication network

**URL:** http://127.0.0.1:9160/man_html/netVisual.html

**Contents:**
- Visualize the inferred cell-cell communication network
  - Description
  - Usage
  - Arguments

Automatically save plots in the current working directory.

a signaling pathway name

alternative signaling pathway name to show on the plot

the character vector defining the color of each cell group

a numeric vector giving the index of the cell groups as targets in the first hierarchy plot

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

the fraction of interactions to show (0 < top <= 1)

whether remove the isolate nodes in the communication network

The weight of vertex: either a scale value or a vector

Default is a scale value being 1, indicating all vertex is plotted in the same size;

Set 'vertex.weight' as a vector to plot vertex in different size; setting 'vertex.weight = NULL' will have vertex with different size that are portional to the number of cells in each cell group.

the maximum weight of vertex; defualt = max(vertex.weight)

the maximum vertex size for visualization

whether scale the edge weight

the maximum weight of edge when plotting the individual L-R netwrok; defualt = max(net)

the maximum weight of edge when plotting the aggregated signaling pathway network

The maximum edge width for visualization

"hierarchy", "circle" or "chord"

threshold of the p-value for determining significant interaction

font size of the text

the space between the title and plot

The label size of vertex in the network

Deprecated. Use 'sources.use','targets.use'

Deprecated. Use 'vertex.weight'

Parameters below are set for "chord" diagram. Please also check the function 'netVisual_chord_cell' for more parameters.

the format of output figures: svg, png and pdf

Parameters below are set for "spatial" diagram. Please also check the function 'netVisual_spatial' for more parameters.

the sample used for visualization, which should be the element in 'object@meta$samples'.

the transparency of individual spots

A named group labels for making multiple-group Chord diagrams. The sector names should be used as the names in the vector. The order of group controls the sector orders and if group is set as a factor, the order of levels controls the order of groups.

a char vector defining the cell type orders (sector orders)

Small gap between sectors.

Gap between the different sets of sectors, which are defined in the 'group' parameter

scale each sector to same width; default = FALSE; however, it is set to be TRUE when remove.isolate = TRUE

if the ratio of the width of certain grid compared to the whole circle is less than this value, the grid is removed on the plot. Set it to value less than zero if you want to keep all tiny grid.

whether show the figure legend

adjust the legend position

number of columns when displaying the network mediated by ligand-receptor using "circle" or "chord"

other parameters (e.g.,vertex.label.cex, vertex.label.color, alpha.edge, label.edge, edge.label.color, edge.label.cex, edge.curved, text.x, text.y) passing to 'netVisual_hierarchy1','netVisual_hierarchy2','netVisual_circle'. NB: some parameters might be not supported

**Examples:**

Example 1 (python):
```python
netVisual(
  object,
  signaling,
  signaling.name = NULL,
  color.use = NULL,
  vertex.receiver = NULL,
  sources.use = NULL,
  targets.use = NULL,
  top = 1,
  remove.isolate = FALSE,
  vertex.weight = 1,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  weight.scale = TRUE,
  edge.weight.max.individual = NULL,
  edge.weight.max.aggregate = NULL,
  edge.width.max = 8,
  layout = c("circle", "hierarchy", "chord", "spatial"),
  height = 5,
  thresh = 0.05,
  pt.title = 12,
  title.space = 6,
  vertex.label.cex = 0.8,
  from = NULL,
  to = NULL,
  bidirection = NULL,
  vertex.size = NULL,
  out.format = c("svg", "png"),
  sample.use = NULL,
  alpha.image = 0.15,
  point.size = 1.5,
  group = NULL,
  cell.order = NULL,
  small.gap = 1,
  big.gap = 10,
  scale = FALSE,
  reduce = -1,
  show.legend = FALSE,
  legend.pos.x = 20,
  legend.pos.y = 20,
  nCol = NULL,
  ...
)
```

Example 2 (R):
```R
netVisual(
  object,
  signaling,
  signaling.name = NULL,
  color.use = NULL,
  vertex.receiver = NULL,
  sources.use = NULL,
  targets.use = NULL,
  top = 1,
  remove.isolate = FALSE,
  vertex.weight = 1,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  weight.scale = TRUE,
  edge.weight.max.individual = NULL,
  edge.weight.max.aggregate = NULL,
  edge.width.max = 8,
  layout = c("circle", "hierarchy", "chord", "spatial"),
  height = 5,
  thresh = 0.05,
  pt.title = 12,
  title.space = 6,
  vertex.label.cex = 0.8,
  from = NULL,
  to = NULL,
  bidirection = NULL,
  vertex.size = NULL,
  out.format = c("svg", "png"),
  sample.use = NULL,
  alpha.image = 0.15,
  point.size = 1.5,
  group = NULL,
  cell.order = NULL,
  small.gap = 1,
  big.gap = 10,
  scale = FALSE,
  reduce = -1,
  show.legend = FALSE,
  legend.pos.x = 20,
  legend.pos.y = 20,
  nCol = NULL,
  ...
)
```

Example 3 (unknown):
```unknown
signaling.name
```

Example 4 (unknown):
```unknown
vertex.receiver
```

Example 5 (unknown):
```unknown
sources.use
```

Example 6 (unknown):
```unknown
targets.use
```

Example 7 (unknown):
```unknown
remove.isolate
```

Example 8 (unknown):
```unknown
vertex.weight
```

Example 9 (unknown):
```unknown
vertex.weight.max
```

Example 10 (unknown):
```unknown
vertex.size.max
```

Example 11 (unknown):
```unknown
weight.scale
```

Example 12 (unknown):
```unknown
edge.weight.max.individual
```

Example 13 (unknown):
```unknown
edge.weight.max.aggregate
```

Example 14 (unknown):
```unknown
edge.width.max
```

Example 15 (unknown):
```unknown
title.space
```

Example 16 (unknown):
```unknown
vertex.label.cex
```

Example 17 (unknown):
```unknown
bidirection
```

Example 18 (unknown):
```unknown
vertex.size
```

Example 19 (unknown):
```unknown
alpha.image
```

Example 20 (unknown):
```unknown
show.legend
```

Example 21 (unknown):
```unknown
legend.pos.x
```

Example 22 (unknown):
```unknown
legend.pos.y
```

---

## 2D visualization of the joint manifold learning of signaling networks from two datasets

**URL:** http://127.0.0.1:9160/man_html/netVisual_embeddingPairwise.html

**Contents:**
- 2D visualization of the joint manifold learning of signaling networks from two datasets
  - Description
  - Usage
  - Arguments

2D visualization of the joint manifold learning of signaling networks from two datasets

the slot name of object that is used to compute centrality measures of signaling networks

"functional","structural"

a numerical vector giving the datasets for comparison. Default are all datasets when object is a merged object

defining the color for each cell group

a numeric vector giving the point shapes. By default point.shape <- c(21, 0, 24, 23, 25, 10, 12), see available shapes at http://www.sthda.com/english/wiki/r-plot-pch-symbols-the-different-point-shapes-available-in-r

a char vector giving the signaling names to show when labeling each point

the fraction of signaling pathways to label

a character vector defining the signaling to remove

whether show the removed signaling names

a range defining the size of the symbol

font size of the text

main title of the plot

whether show the legend

whether show the axes

**Examples:**

Example 1 (python):
```python
netVisual_embeddingPairwise(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  comparison = NULL,
  color.use = NULL,
  point.shape = NULL,
  pathway.labeled = NULL,
  top.label = 1,
  pathway.remove = NULL,
  pathway.remove.show = TRUE,
  dot.size = c(2, 6),
  label.size = 2.5,
  dot.alpha = 0.5,
  xlabel = "Dim 1",
  ylabel = "Dim 2",
  title = NULL,
  do.label = T,
  show.legend = T,
  show.axes = T
)
```

Example 2 (R):
```R
netVisual_embeddingPairwise(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  comparison = NULL,
  color.use = NULL,
  point.shape = NULL,
  pathway.labeled = NULL,
  top.label = 1,
  pathway.remove = NULL,
  pathway.remove.show = TRUE,
  dot.size = c(2, 6),
  label.size = 2.5,
  dot.alpha = 0.5,
  xlabel = "Dim 1",
  ylabel = "Dim 2",
  title = NULL,
  do.label = T,
  show.legend = T,
  show.axes = T
)
```

Example 3 (python):
```python
point.shape
```

Example 4 (unknown):
```unknown
pathway.labeled
```

Example 5 (unknown):
```unknown
pathway.remove
```

Example 6 (unknown):
```unknown
pathway.remove.show
```

Example 7 (unknown):
```unknown
show.legend
```

---

## Zoom into the 2D visualization of the learned manifold learning of the signaling networks

**URL:** http://127.0.0.1:9160/man_html/netVisual_embeddingZoomIn.html

**Contents:**
- Zoom into the 2D visualization of the learned manifold learning of the signaling networks
  - Description
  - Usage
  - Arguments

Zoom into the 2D visualization of the learned manifold learning of the signaling networks

the slot name of object that is used to compute centrality measures of signaling networks

"functional","structural"

defining the color for each cell group

a character vector defining the signaling to remove

the number of columns of the plot

a range defining the size of the symbol

font size of the text

whether show the legend

whether show the axes

**Examples:**

Example 1 (unknown):
```unknown
netVisual_embeddingZoomIn(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  color.use = NULL,
  pathway.remove = NULL,
  nCol = 1,
  dot.size = c(2, 6),
  label.size = 2.8,
  dot.alpha = 0.5,
  xlabel = NULL,
  ylabel = NULL,
  do.label = T,
  show.legend = F,
  show.axes = T
)
```

Example 2 (R):
```R
netVisual_embeddingZoomIn(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  color.use = NULL,
  pathway.remove = NULL,
  nCol = 1,
  dot.size = c(2, 6),
  label.size = 2.8,
  dot.alpha = 0.5,
  xlabel = NULL,
  ylabel = NULL,
  do.label = T,
  show.legend = F,
  show.axes = T
)
```

Example 3 (unknown):
```unknown
pathway.remove
```

Example 4 (unknown):
```unknown
show.legend
```

---

## Dot plot

**URL:** http://127.0.0.1:9160/man_html/dotPlot.html

**Contents:**
- Dot plot
  - Description
  - Usage
  - Arguments
  - Value

The size of the dot encodes the percentage of cells within a class, while the color encodes the AverageExpression level across all cells within a class

Features to plot (gene expression, metrics)

whether rotate the plot

RColorbrewer palette to use (check available palette using RColorBrewer::display.brewer.all()). default will use customed color palette

Sets the order of colours in the scale. If 1, the default, colours are as output by RColorBrewer::brewer.pal(). If -1, the order of colours is reversed.

defining the color for each condition/dataset

whther show x-axis text

Minimum scaled average expression threshold (everything smaller will be set to this)

Maximum scaled average expression threshold (everything larger will be set to this)

Scale the size of the points, similar to cex

Name of assay to use, defaults to the active assay

Which classes to include in the plot (default is all)

Name of one or more metadata columns to group (color) cells by (for example, orig.ident); pass 'ident' to group by identity class

Name of a metadata column to split plot by;

angle for x-axis text rotation

angle for y-axis text rotation

whether show the legend

Extra parameters passed to DotPlot from Seurat package

**Examples:**

Example 1 (unknown):
```unknown
dotPlot(
  object,
  features,
  rotation = TRUE,
  colormap = "OrRd",
  color.direction = 1,
  color.use = c("#F8766D", "#00BFC4"),
  scale = TRUE,
  col.min = -2.5,
  col.max = 2.5,
  dot.scale = 6,
  assay = "RNA",
  idents = NULL,
  group.by = NULL,
  split.by = NULL,
  legend.width = 0.5,
  angle.x = 45,
  hjust.x = 1,
  angle.y = 0,
  hjust.y = 0.5,
  show.legend = TRUE,
  ...
)
```

Example 2 (R):
```R
dotPlot(
  object,
  features,
  rotation = TRUE,
  colormap = "OrRd",
  color.direction = 1,
  color.use = c("#F8766D", "#00BFC4"),
  scale = TRUE,
  col.min = -2.5,
  col.max = 2.5,
  dot.scale = 6,
  assay = "RNA",
  idents = NULL,
  group.by = NULL,
  split.by = NULL,
  legend.width = 0.5,
  angle.x = 45,
  hjust.x = 1,
  angle.y = 0,
  hjust.y = 0.5,
  show.legend = TRUE,
  ...
)
```

Example 3 (unknown):
```unknown
color.direction
```

Example 4 (unknown):
```unknown
legend.width
```

Example 5 (unknown):
```unknown
show.legend
```

---

## Show all the significant interactions (L-R pairs) from some cell groups to other cell groups

**URL:** http://127.0.0.1:9160/man_html/netVisual_bubble.html

**Contents:**
- Show all the significant interactions (L-R pairs) from some cell groups to other cell groups
  - Description
  - Usage
  - Arguments
  - Examples

The dot color and size represent the calculated communication probability and p-values.

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

a character vector giving the name of signaling pathways of interest

a data frame consisting of one column named either "interaction_name" or "pathway_name", defining the interactions of interest and the order of L-R on y-axis

set the order of interacting cell pairs on x-axis; please check examples for details

A character string or vector indicating the colormap option to use. It can be the avaibale color palette in viridis_pal() or brewer.pal()

number of basic colors to generate from color palette

Sets the order of colors in the scale. If 1, the default colors are used. If -1, the order of colors is reversed.

threshold of the p-value for determining significant interaction

a numerical vector giving the datasets for comparison in the merged object; e.g., comparison = c(1,2)

a numerical vector giving the group information of different datasets; e.g., group = c(1,2,2)

whether to remove the entire empty columns, i.e., communication between certain cell groups

a scale, keeping the communications with highest probability in max.dataset (i.e., certrain condition)

a scale, keeping the communications with lowest probability in min.dataset (i.e., certrain condition)

minimum and maximum quantile cutoff values for the colorbar, may specify quantile in [0,1]

whether to add vertical line when doing comparison analysis for the merged object

size of vertical line if added

whether to color the xtick labels according to the dataset origin when doing comparison analysis

the colors for xtick labels according to the dataset origin when doing comparison analysis

Size of smallest and largest points

main title of the plot

font size of all the text and the title name

whether to show legend

parameters for adjusting the rotation of xtick labels

whether to return the data.frame for replotting

**Examples:**

Example 1 (unknown):
```unknown
netVisual_bubble(
  object,
  sources.use = NULL,
  targets.use = NULL,
  signaling = NULL,
  pairLR.use = NULL,
  sort.by.source = FALSE,
  sort.by.target = FALSE,
  sort.by.source.priority = TRUE,
  color.heatmap = c("Spectral", "viridis"),
  n.colors = 10,
  direction = -1,
  thresh = 0.05,
  comparison = NULL,
  group = NULL,
  remove.isolate = FALSE,
  max.dataset = NULL,
  min.dataset = NULL,
  min.quantile = 0,
  max.quantile = 1,
  line.on = TRUE,
  line.size = 0.2,
  color.text.use = TRUE,
  color.text = NULL,
  dot.size.min = NULL,
  dot.size.max = NULL,
  title.name = NULL,
  font.size = 10,
  font.size.title = 10,
  show.legend = TRUE,
  grid.on = TRUE,
  color.grid = "grey90",
  angle.x = 90,
  vjust.x = NULL,
  hjust.x = NULL,
  return.data = FALSE
)
```

Example 2 (R):
```R
netVisual_bubble(
  object,
  sources.use = NULL,
  targets.use = NULL,
  signaling = NULL,
  pairLR.use = NULL,
  sort.by.source = FALSE,
  sort.by.target = FALSE,
  sort.by.source.priority = TRUE,
  color.heatmap = c("Spectral", "viridis"),
  n.colors = 10,
  direction = -1,
  thresh = 0.05,
  comparison = NULL,
  group = NULL,
  remove.isolate = FALSE,
  max.dataset = NULL,
  min.dataset = NULL,
  min.quantile = 0,
  max.quantile = 1,
  line.on = TRUE,
  line.size = 0.2,
  color.text.use = TRUE,
  color.text = NULL,
  dot.size.min = NULL,
  dot.size.max = NULL,
  title.name = NULL,
  font.size = 10,
  font.size.title = 10,
  show.legend = TRUE,
  grid.on = TRUE,
  color.grid = "grey90",
  angle.x = 90,
  vjust.x = NULL,
  hjust.x = NULL,
  return.data = FALSE
)
```

Example 3 (unknown):
```unknown
sources.use
```

Example 4 (unknown):
```unknown
targets.use
```

Example 5 (unknown):
```unknown
sort.by.source
```

Example 6 (unknown):
```unknown
sort.by.target
```

Example 7 (unknown):
```unknown
sort.by.source.priority
```

Example 8 (unknown):
```unknown
color.heatmap
```

Example 9 (unknown):
```unknown
remove.isolate
```

Example 10 (unknown):
```unknown
max.dataset
```

Example 11 (unknown):
```unknown
min.dataset
```

Example 12 (unknown):
```unknown
min.quantile
```

Example 13 (unknown):
```unknown
max.quantile
```

Example 14 (unknown):
```unknown
color.text.use
```

Example 15 (unknown):
```unknown
dot.size.min
```

Example 16 (unknown):
```unknown
dot.size.max
```

Example 17 (unknown):
```unknown
font.size.title
```

Example 18 (unknown):
```unknown
show.legend
```

Example 19 (unknown):
```unknown
return.data
```

Example 20 (python):
```python
## Not run: 
# show all the significant interactions (L-R pairs) from some cell groups (defined by 'sources.use') to other cell groups (defined by 'targets.use')
netVisual_bubble(cellchat, sources.use = 4, targets.use = c(5:11), remove.isolate = FALSE)

# show all the significant interactions (L-R pairs) associated with certain signaling pathways
netVisual_bubble(cellchat, sources.use = 4, targets.use = c(5:11), signaling = c("CCL","CXCL"))

# show all the significant interactions (L-R pairs) based on user's input (defined by `pairLR.use`; the order of L-R is also based on user's input)
pairLR.use <- extractEnrichedLR(cellchat, signaling = c("CCL","CXCL","FGF"))
netVisual_bubble(cellchat, sources.use = c(3,4), targets.use = c(5:8), pairLR.use = pairLR.use, remove.isolate = TRUE)

# set the order of interacting cell pairs on x-axis
# (1) Default: first sort cell pairs based on the appearance of sources in levels(object@idents), and then based on the appearance of targets in levels(object@idents)
# (2) sort cell pairs based on the targets.use defined by users
netVisual_bubble(cellchat, targets.use = c("LC","Inflam. DC","cDC2","CD40LG+ TC"), pairLR.use = pairLR.use, remove.isolate = TRUE, sort.by.target = T)
# (3) sort cell pairs based on the sources.use defined by users
netVisual_bubble(cellchat, sources.use = c("FBN1+ FIB","APOE+ FIB","Inflam. FIB"), pairLR.use = pairLR.use, remove.isolate = TRUE, sort.by.source = T)
# (4) sort cell pairs based on the sources.use and then targets.use defined by users
netVisual_bubble(cellchat, sources.use = c("FBN1+ FIB","APOE+ FIB","Inflam. FIB"), targets.use = c("LC","Inflam. DC","cDC2","CD40LG+ TC"), pairLR.use = pairLR.use, remove.isolate = TRUE, sort.by.source = T, sort.by.target = T)
# (5) sort cell pairs based on the targets.use and then sources.use defined by users
netVisual_bubble(cellchat, sources.use = c("FBN1+ FIB","APOE+ FIB","Inflam. FIB"), targets.use = c("LC","Inflam. DC","cDC2","CD40LG+ TC"), pairLR.use = pairLR.use, remove.isolate = TRUE, sort.by.source = T, sort.by.target = T, sort.by.source.priority = FALSE)

# show all the increased interactions in the second dataset compared to the first dataset
netVisual_bubble(cellchat, sources.use = 4, targets.use = c(5:8), remove.isolate = TRUE, max.dataset = 2)

# show all the decreased interactions in the second dataset compared to the first dataset
netVisual_bubble(cellchat, sources.use = 4, targets.use = c(5:8), remove.isolate = TRUE, max.dataset = 1)

## End(Not run)
```

Example 21 (R):
```R
## Not run: 
# show all the significant interactions (L-R pairs) from some cell groups (defined by 'sources.use') to other cell groups (defined by 'targets.use')
netVisual_bubble(cellchat, sources.use = 4, targets.use = c(5:11), remove.isolate = FALSE)

# show all the significant interactions (L-R pairs) associated with certain signaling pathways
netVisual_bubble(cellchat, sources.use = 4, targets.use = c(5:11), signaling = c("CCL","CXCL"))

# show all the significant interactions (L-R pairs) based on user's input (defined by `pairLR.use`; the order of L-R is also based on user's input)
pairLR.use <- extractEnrichedLR(cellchat, signaling = c("CCL","CXCL","FGF"))
netVisual_bubble(cellchat, sources.use = c(3,4), targets.use = c(5:8), pairLR.use = pairLR.use, remove.isolate = TRUE)

# set the order of interacting cell pairs on x-axis
# (1) Default: first sort cell pairs based on the appearance of sources in levels(object@idents), and then based on the appearance of targets in levels(object@idents)
# (2) sort cell pairs based on the targets.use defined by users
netVisual_bubble(cellchat, targets.use = c("LC","Inflam. DC","cDC2","CD40LG+ TC"), pairLR.use = pairLR.use, remove.isolate = TRUE, sort.by.target = T)
# (3) sort cell pairs based on the sources.use defined by users
netVisual_bubble(cellchat, sources.use = c("FBN1+ FIB","APOE+ FIB","Inflam. FIB"), pairLR.use = pairLR.use, remove.isolate = TRUE, sort.by.source = T)
# (4) sort cell pairs based on the sources.use and then targets.use defined by users
netVisual_bubble(cellchat, sources.use = c("FBN1+ FIB","APOE+ FIB","Inflam. FIB"), targets.use = c("LC","Inflam. DC","cDC2","CD40LG+ TC"), pairLR.use = pairLR.use, remove.isolate = TRUE, sort.by.source = T, sort.by.target = T)
# (5) sort cell pairs based on the targets.use and then sources.use defined by users
netVisual_bubble(cellchat, sources.use = c("FBN1+ FIB","APOE+ FIB","Inflam. FIB"), targets.use = c("LC","Inflam. DC","cDC2","CD40LG+ TC"), pairLR.use = pairLR.use, remove.isolate = TRUE, sort.by.source = T, sort.by.target = T, sort.by.source.priority = FALSE)

# show all the increased interactions in the second dataset compared to the first dataset
netVisual_bubble(cellchat, sources.use = 4, targets.use = c(5:8), remove.isolate = TRUE, max.dataset = 2)

# show all the decreased interactions in the second dataset compared to the first dataset
netVisual_bubble(cellchat, sources.use = 4, targets.use = c(5:8), remove.isolate = TRUE, max.dataset = 1)

## End(Not run)
```

---

## 2D visualization of the learned manifold of signaling networks

**URL:** http://127.0.0.1:9160/man_html/netVisual_embedding.html

**Contents:**
- 2D visualization of the learned manifold of signaling networks
  - Description
  - Usage
  - Arguments

2D visualization of the learned manifold of signaling networks

the slot name of object that is used to compute centrality measures of signaling networks

"functional","structural"

defining the color for each cell group

a char vector giving the signaling names to show when labeling each point

the fraction of signaling pathways to label

a character vector defining the signaling to remove

whether show the removed signaling names

a range defining the size of the symbol

font size of the text

main title of the plot

font size of the text

font size of the title

whether show the legend

whether show the axes

**Examples:**

Example 1 (unknown):
```unknown
netVisual_embedding(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  color.use = NULL,
  pathway.labeled = NULL,
  top.label = 1,
  pathway.remove = NULL,
  pathway.remove.show = TRUE,
  dot.size = c(2, 6),
  label.size = 2,
  dot.alpha = 0.5,
  xlabel = "Dim 1",
  ylabel = "Dim 2",
  title = NULL,
  font.size = 10,
  font.size.title = 12,
  do.label = T,
  show.legend = T,
  show.axes = T
)
```

Example 2 (R):
```R
netVisual_embedding(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  color.use = NULL,
  pathway.labeled = NULL,
  top.label = 1,
  pathway.remove = NULL,
  pathway.remove.show = TRUE,
  dot.size = c(2, 6),
  label.size = 2,
  dot.alpha = 0.5,
  xlabel = "Dim 1",
  ylabel = "Dim 2",
  title = NULL,
  font.size = 10,
  font.size.title = 12,
  do.label = T,
  show.legend = T,
  show.axes = T
)
```

Example 3 (unknown):
```unknown
pathway.labeled
```

Example 4 (unknown):
```unknown
pathway.remove
```

Example 5 (unknown):
```unknown
pathway.remove.show
```

Example 6 (unknown):
```unknown
font.size.title
```

Example 7 (unknown):
```unknown
show.legend
```

---

## Stacked Violin plot

**URL:** http://127.0.0.1:9160/man_html/StackedVlnPlot.html

**Contents:**
- Stacked Violin plot
  - Description
  - Usage
  - Arguments
  - Value

Features to plot (gene expression, metrics)

Which classes to include in the plot (default is all)

Name of a metadata column to split plot by;

defining the color for each cell group

whether use ggplot color scheme; default: colors.ggplot = FALSE

angle for x-axis text rotation

whther show y-axis text

line width in the violin plot

adjust the white space between each plot

Extra parameters passed to VlnPlot from Seurat package

**Examples:**

Example 1 (unknown):
```unknown
StackedVlnPlot(
  object,
  features,
  idents = NULL,
  split.by = NULL,
  color.use = NULL,
  colors.ggplot = FALSE,
  angle.x = 90,
  vjust.x = NULL,
  hjust.x = NULL,
  show.text.y = TRUE,
  line.size = NULL,
  pt.size = 0,
  plot.margin = margin(0, 0, 0, 0, "cm"),
  ...
)
```

Example 2 (R):
```R
StackedVlnPlot(
  object,
  features,
  idents = NULL,
  split.by = NULL,
  color.use = NULL,
  colors.ggplot = FALSE,
  angle.x = 90,
  vjust.x = NULL,
  hjust.x = NULL,
  show.text.y = TRUE,
  line.size = NULL,
  pt.size = 0,
  plot.margin = margin(0, 0, 0, 0, "cm"),
  ...
)
```

Example 3 (unknown):
```unknown
colors.ggplot
```

Example 4 (unknown):
```unknown
show.text.y
```

Example 5 (unknown):
```unknown
plot.margin
```

---

## Chord diagram for visualizing cell-cell communication from a weighted adjacency matrix or a data frame

**URL:** http://127.0.0.1:9160/man_html/netVisual_chord_cell_internal.html

**Contents:**
- Chord diagram for visualizing cell-cell communication from a weighted adjacency matrix or a data frame
  - Description
  - Usage
  - Arguments
  - Value

Names of cell states/groups will be displayed in this chord diagram

a weighted matrix or a data frame with three columns defining the cell-cell communication network

colors for the cell groups

A named group labels for making multiple-group Chord diagrams. The sector names should be used as the names in the vector. The order of group controls the sector orders and if group is set as a factor, the order of levels controls the order of groups.

a char vector defining the cell type orders (sector orders)

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

font size for the text

Small gap between sectors.

Gap between the different sets of sectors, which are defined in the 'group' parameter

annotationTrack Height

whether remove sectors without any links

whether plot the link. The value is logical, if it is set to FALSE, the corresponding link will not plotted, but the space is still ocuppied. The format is a matrix with names or a data frame with three columns

scale each sector to same width; default = FALSE; however, it is set to be TRUE when remove.isolate = TRUE

Whether links have directions. 1 means the direction is from the first column in df to the second column, -1 is the reverse, 0 is no direction, and 2 for two directional.

If the Chord diagram is directional, for each source sector, whether to draw bars that shows the proportion of target sectors.

if the ratio of the width of certain grid compared to the whole circle is less than this value, the grid is removed on the plot. Set it to value less than zero if you want to keep all tiny grid.

Transparency of link colors

border for links, single scalar or a matrix with names or a data frame with three columns

title name of the plot

whether show the figure legend

adjust the legend position

other parameters passing to chordDiagram

an object of class "recordedplot"

**Examples:**

Example 1 (unknown):
```unknown
netVisual_chord_cell_internal(
  net,
  color.use = NULL,
  group = NULL,
  cell.order = NULL,
  sources.use = NULL,
  targets.use = NULL,
  lab.cex = 0.8,
  small.gap = 1,
  big.gap = 10,
  annotationTrackHeight = c(0.03),
  remove.isolate = FALSE,
  link.visible = TRUE,
  scale = FALSE,
  directional = 1,
  link.target.prop = TRUE,
  reduce = -1,
  transparency = 0.4,
  link.border = NA,
  title.name = NULL,
  show.legend = FALSE,
  legend.pos.x = 20,
  legend.pos.y = 20,
  ...
)
```

Example 2 (R):
```R
netVisual_chord_cell_internal(
  net,
  color.use = NULL,
  group = NULL,
  cell.order = NULL,
  sources.use = NULL,
  targets.use = NULL,
  lab.cex = 0.8,
  small.gap = 1,
  big.gap = 10,
  annotationTrackHeight = c(0.03),
  remove.isolate = FALSE,
  link.visible = TRUE,
  scale = FALSE,
  directional = 1,
  link.target.prop = TRUE,
  reduce = -1,
  transparency = 0.4,
  link.border = NA,
  title.name = NULL,
  show.legend = FALSE,
  legend.pos.x = 20,
  legend.pos.y = 20,
  ...
)
```

Example 3 (unknown):
```unknown
sources.use
```

Example 4 (unknown):
```unknown
targets.use
```

Example 5 (unknown):
```unknown
annotationTrackHeight
```

Example 6 (unknown):
```unknown
remove.isolate
```

Example 7 (unknown):
```unknown
link.visible
```

Example 8 (unknown):
```unknown
directional
```

Example 9 (unknown):
```unknown
link.target.prop
```

Example 10 (unknown):
```unknown
transparency
```

Example 11 (unknown):
```unknown
link.border
```

Example 12 (unknown):
```unknown
show.legend
```

Example 13 (unknown):
```unknown
legend.pos.x
```

Example 14 (unknown):
```unknown
legend.pos.y
```

---

## Bar plot for dataframe

**URL:** http://127.0.0.1:9160/man_html/barplot_internal.html

**Contents:**
- Bar plot for dataframe
  - Description
  - Usage
  - Arguments
  - Value

Bar plot for dataframe

Name of one column to show on the x-axis

Name of one column to show on the y-axis

Name of one column to compare the values

Name of the main title

defining the color of bar plot;

whether remove x tick

whether adding statistical test

parameters for ggpubr::stat_compare_means

whether showing y-values as percentage

Whether show the legend

Whether rorate the xtick labels

**Examples:**

Example 1 (unknown):
```unknown
barplot_internal(
  df,
  x = "cellType",
  y = "value",
  fill = "condition",
  legend.title = NULL,
  width = 0.6,
  title.name = NULL,
  xlabel = NULL,
  ylabel = NULL,
  color.use = NULL,
  remove.xtick = FALSE,
  stat.add = FALSE,
  stat.method = "wilcox.test",
  percent.y = FALSE,
  label.x = 1.5,
  show.legend = TRUE,
  x.lab.rot = FALSE,
  size.text = 10
)
```

Example 2 (R):
```R
barplot_internal(
  df,
  x = "cellType",
  y = "value",
  fill = "condition",
  legend.title = NULL,
  width = 0.6,
  title.name = NULL,
  xlabel = NULL,
  ylabel = NULL,
  color.use = NULL,
  remove.xtick = FALSE,
  stat.add = FALSE,
  stat.method = "wilcox.test",
  percent.y = FALSE,
  label.x = 1.5,
  show.legend = TRUE,
  x.lab.rot = FALSE,
  size.text = 10
)
```

Example 3 (unknown):
```unknown
legend.title
```

Example 4 (unknown):
```unknown
remove.xtick
```

Example 5 (unknown):
```unknown
stat.method
```

Example 6 (unknown):
```unknown
show.legend
```

---

## A spatial feature plots

**URL:** http://127.0.0.1:9160/man_html/spatialFeaturePlot.html

**Contents:**
- A spatial feature plots
  - Description
  - Usage
  - Arguments

This function takes a CellChat object as input, and then plot gene expression distribution over spots/cells on the image.

a char vector containing features to visualize. 'features' can be genes or column names of 'object@meta'.

signalling names to visualize

a data frame consisting of one column named "interaction_name", defining the L-R pairs of interest

the sample used for visualization, which should be the element in 'object@meta$samples'.

whether only return the identified enriched signaling genes in the database. Default = TRUE, returning the significantly enriched signaling interactions

threshold of the p-value for determining significant interaction when visualizing links at the level of ligands/receptors;

set 'do.group = TRUE' when only showing enriched signaling based on cell group-level communication; set 'do.group = FALSE' when only showing enriched signaling based on individual cell-level communication

A character string or vector indicating the colormap option to use. It can be the avaibale color palette in brewer.pal() or viridis_pal() (e.g., "Spectral","viridis")

n.colors: number of basic colors to generate from color palette; direction: Sets the order of colors in the scale. If 1, the default colors are used. If -1, the order of colors is reversed.

whether binarizing the expression using a given cutoff

defining the color for cells/spots expressing ligand only, expressing receptor only, expressing both ligand & receptor and cells/spots without expression of given ligands and receptors

the transparency of individual spot

the size of cell slot

the text size on the legend

the shape of individual spot

number of columns if plotting multiple plots

whether show each figure legend

whether show the figure legend for the last plot

**Examples:**

Example 1 (unknown):
```unknown
spatialFeaturePlot(
  object,
  features = NULL,
  signaling = NULL,
  pairLR.use = NULL,
  sample.use = NULL,
  enriched.only = TRUE,
  thresh = 0.05,
  do.group = TRUE,
  color.heatmap = "Spectral",
  n.colors = 8,
  direction = -1,
  do.binary = FALSE,
  cutoff = NULL,
  color.use = NULL,
  alpha = 1,
  point.size = 0.8,
  legend.size = 3,
  legend.text.size = 8,
  shape.by = 16,
  ncol = NULL,
  show.legend = TRUE,
  show.legend.combined = FALSE
)
```

Example 2 (R):
```R
spatialFeaturePlot(
  object,
  features = NULL,
  signaling = NULL,
  pairLR.use = NULL,
  sample.use = NULL,
  enriched.only = TRUE,
  thresh = 0.05,
  do.group = TRUE,
  color.heatmap = "Spectral",
  n.colors = 8,
  direction = -1,
  do.binary = FALSE,
  cutoff = NULL,
  color.use = NULL,
  alpha = 1,
  point.size = 0.8,
  legend.size = 3,
  legend.text.size = 8,
  shape.by = 16,
  ncol = NULL,
  show.legend = TRUE,
  show.legend.combined = FALSE
)
```

Example 3 (unknown):
```unknown
enriched.only
```

Example 4 (unknown):
```unknown
color.heatmap
```

Example 5 (unknown):
```unknown
legend.size
```

Example 6 (unknown):
```unknown
legend.text.size
```

Example 7 (unknown):
```unknown
show.legend
```

Example 8 (unknown):
```unknown
show.legend.combined
```

---

## Visualize the inferred signaling network of signaling pathways by aggregating all L-R pairs

**URL:** http://127.0.0.1:9160/man_html/netVisual_aggregate.html

**Contents:**
- Visualize the inferred signaling network of signaling pathways by aggregating all L-R pairs
  - Description
  - Usage
  - Arguments
  - Value

Visualize the inferred signaling network of signaling pathways by aggregating all L-R pairs

a signaling pathway name

alternative signaling pathway name to show on the plot

the character vector defining the color of each cell group

threshold of the p-value for determining significant interaction

a numeric vector giving the index of the cell groups as targets in the first hierarchy plot

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

a vector giving the index or the name of cell groups of interest.

the fraction of interactions to show

whether remove the isolate nodes in the communication network

The weight of vertex: either a scale value or a vector

Default is a scale value being 1, indicating all vertex is plotted in the same size;

Set 'vertex.weight' as a vector to plot vertex in different size; setting 'vertex.weight = NULL' will have vertex with different size that are portional to the number of cells in each cell group.

the maximum weight of vertex; defualt = max(vertex.weight)

the maximum vertex size for visualization

whether scale the edge weight

the maximum weight of edge; defualt = max(net)

The maximum edge width for visualization

"hierarchy", "circle", "chord" or "spatial"

font size of the text

the space between the title and plot

The label size of vertex in the network

Parameters below are set for "spatial" diagram. Please also check the function 'netVisual_spatial' for more parameters.

the sample used for visualization, which should be the element in 'object@meta$samples'.

the transparency of individual spots

Parameters below are set for "chord" diagram. Please also check the function 'netVisual_chord_cell' for more parameters.

A named group labels for making multiple-group Chord diagrams. The sector names should be used as the names in the vector. The order of group controls the sector orders and if group is set as a factor, the order of levels controls the order of groups.

a char vector defining the cell type orders (sector orders)

Small gap between sectors.

Gap between the different sets of sectors, which are defined in the 'group' parameter

scale each sector to same width; default = FALSE; however, it is set to be TRUE when remove.isolate = TRUE

if the ratio of the width of certain grid compared to the whole circle is less than this value, the grid is removed on the plot. Set it to value less than zero if you want to keep all tiny grid.

whether show the figure legend

adjust the legend position

other parameters (e.g.,vertex.label.cex, vertex.label.color, alpha.edge, label.edge, edge.label.color, edge.label.cex, edge.curved, text.x,text.y) passing to 'netVisual_hierarchy1','netVisual_hierarchy2','netVisual_circle','netVisual_spatial'. NB: some parameters might be not supported

an object of class "recordedplot" or ggplot

**Examples:**

Example 1 (unknown):
```unknown
netVisual_aggregate(
  object,
  signaling,
  signaling.name = NULL,
  color.use = NULL,
  thresh = 0.05,
  vertex.receiver = NULL,
  sources.use = NULL,
  targets.use = NULL,
  idents.use = NULL,
  top = 1,
  remove.isolate = FALSE,
  vertex.weight = 1,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  weight.scale = TRUE,
  edge.weight.max = NULL,
  edge.width.max = 8,
  layout = c("circle", "hierarchy", "chord", "spatial"),
  pt.title = 12,
  title.space = 6,
  vertex.label.cex = 0.8,
  sample.use = NULL,
  alpha.image = 0.15,
  point.size = 1.5,
  group = NULL,
  cell.order = NULL,
  small.gap = 1,
  big.gap = 10,
  scale = FALSE,
  reduce = -1,
  show.legend = FALSE,
  legend.pos.x = 20,
  legend.pos.y = 20,
  ...
)
```

Example 2 (R):
```R
netVisual_aggregate(
  object,
  signaling,
  signaling.name = NULL,
  color.use = NULL,
  thresh = 0.05,
  vertex.receiver = NULL,
  sources.use = NULL,
  targets.use = NULL,
  idents.use = NULL,
  top = 1,
  remove.isolate = FALSE,
  vertex.weight = 1,
  vertex.weight.max = NULL,
  vertex.size.max = NULL,
  weight.scale = TRUE,
  edge.weight.max = NULL,
  edge.width.max = 8,
  layout = c("circle", "hierarchy", "chord", "spatial"),
  pt.title = 12,
  title.space = 6,
  vertex.label.cex = 0.8,
  sample.use = NULL,
  alpha.image = 0.15,
  point.size = 1.5,
  group = NULL,
  cell.order = NULL,
  small.gap = 1,
  big.gap = 10,
  scale = FALSE,
  reduce = -1,
  show.legend = FALSE,
  legend.pos.x = 20,
  legend.pos.y = 20,
  ...
)
```

Example 3 (unknown):
```unknown
signaling.name
```

Example 4 (unknown):
```unknown
vertex.receiver
```

Example 5 (unknown):
```unknown
sources.use
```

Example 6 (unknown):
```unknown
targets.use
```

Example 7 (unknown):
```unknown
remove.isolate
```

Example 8 (unknown):
```unknown
vertex.weight
```

Example 9 (unknown):
```unknown
vertex.weight.max
```

Example 10 (unknown):
```unknown
vertex.size.max
```

Example 11 (unknown):
```unknown
weight.scale
```

Example 12 (unknown):
```unknown
edge.weight.max
```

Example 13 (unknown):
```unknown
edge.width.max
```

Example 14 (unknown):
```unknown
title.space
```

Example 15 (unknown):
```unknown
vertex.label.cex
```

Example 16 (unknown):
```unknown
alpha.image
```

Example 17 (unknown):
```unknown
show.legend
```

Example 18 (unknown):
```unknown
legend.pos.x
```

Example 19 (unknown):
```unknown
legend.pos.y
```

---

## Zoom into the 2D visualization of the joint manifold learning of signaling networks from two datasets

**URL:** http://127.0.0.1:9160/man_html/netVisual_embeddingPairwiseZoomIn.html

**Contents:**
- Zoom into the 2D visualization of the joint manifold learning of signaling networks from two datasets
  - Description
  - Usage
  - Arguments

Zoom into the 2D visualization of the joint manifold learning of signaling networks from two datasets

the slot name of object that is used to compute centrality measures of signaling networks

"functional","structural"

a numerical vector giving the datasets for comparison. Default are all datasets when object is a merged object

defining the color for each cell group

number of columns in the plot

a numeric vector giving the point shapes. By default point.shape <- c(21, 0, 24, 23, 25, 10, 12), see available shapes at http://www.sthda.com/english/wiki/r-plot-pch-symbols-the-different-point-shapes-available-in-r

a character vector defining the signaling to remove

a range defining the size of the symbol

font size of the text

whether show the legend

whether show the axes

**Examples:**

Example 1 (python):
```python
netVisual_embeddingPairwiseZoomIn(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  comparison = NULL,
  color.use = NULL,
  nCol = 1,
  point.shape = NULL,
  pathway.remove = NULL,
  dot.size = c(2, 6),
  label.size = 2.8,
  dot.alpha = 0.5,
  xlabel = NULL,
  ylabel = NULL,
  do.label = T,
  show.legend = F,
  show.axes = T
)
```

Example 2 (R):
```R
netVisual_embeddingPairwiseZoomIn(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  comparison = NULL,
  color.use = NULL,
  nCol = 1,
  point.shape = NULL,
  pathway.remove = NULL,
  dot.size = c(2, 6),
  label.size = 2.8,
  dot.alpha = 0.5,
  xlabel = NULL,
  ylabel = NULL,
  do.label = T,
  show.legend = F,
  show.axes = T
)
```

Example 3 (python):
```python
point.shape
```

Example 4 (unknown):
```unknown
pathway.remove
```

Example 5 (unknown):
```unknown
show.legend
```

---
