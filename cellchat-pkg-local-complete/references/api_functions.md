# Cellchat-Pkg-Local-Complete - Api Functions

**Pages:** 134

---

## R: Subset the inferred cell-cell communications of interest

**URL:** http://127.0.0.1:9160/man_html/subsetCommunication.html

**Contents:**
- Subset the inferred cell-cell communications of interest
  - Description
  - Usage
  - Arguments
  - Value
  - Examples

NB: If all arguments are NULL, it returns a data frame consisting of all the inferred cell-cell communications

Alternative input is a data frame with at least with three columns defining the cell-cell communication network ("source","target","interaction_name")

the slot name of object: slot.name = "net" when extracting the inferred communications at the level of ligands/receptors; slot.name = "netP" when extracting the inferred communications at the level of signaling pathways

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

a character vector giving the name of signaling pathways of interest

a data frame consisting of one column named either "interaction_name" or "pathway_name", defining the interactions of interest

threshold of the p-value for determining significant interaction

select the inferred cell-cell communications from a particular 'datasets' when inputing a data frame 'net'

set threshold for ligand genes

ligand.pvalues: threshold for pvalues in the differential expression gene analysis (DEG)

ligand.logFC: threshold for logFoldChange in the DEG analysis; When ligand.logFC > 0, keep upgulated genes; otherwise, kepp downregulated genes

ligand.pct.1: threshold for the percent of expressed genes in the defined 'positive' cell group. keep genes with percent greater than ligand.pct.1

ligand.pct.2: threshold for the percent of expressed genes in the cells except for the defined 'positive' cell group

set threshold for receptor genes

If input object is created from a single dataset, a data frame of the inferred cell-cell communications of interest, consisting of source, target, interaction_name, pathway_name, prob and other information

If input object is a merged object from multiple datasets, it will return a list and each element is a data frame for one dataset

**Examples:**

Example 1 (unknown):
```unknown
subsetCommunication(
  object = NULL,
  net = NULL,
  slot.name = "net",
  sources.use = NULL,
  targets.use = NULL,
  signaling = NULL,
  pairLR.use = NULL,
  thresh = 0.05,
  datasets = NULL,
  ligand.pvalues = NULL,
  ligand.logFC = NULL,
  ligand.pct.1 = NULL,
  ligand.pct.2 = NULL,
  receptor.pvalues = NULL,
  receptor.logFC = NULL,
  receptor.pct.1 = NULL,
  receptor.pct.2 = NULL
)
```

Example 2 (R):
```R
subsetCommunication(
  object = NULL,
  net = NULL,
  slot.name = "net",
  sources.use = NULL,
  targets.use = NULL,
  signaling = NULL,
  pairLR.use = NULL,
  thresh = 0.05,
  datasets = NULL,
  ligand.pvalues = NULL,
  ligand.logFC = NULL,
  ligand.pct.1 = NULL,
  ligand.pct.2 = NULL,
  receptor.pvalues = NULL,
  receptor.logFC = NULL,
  receptor.pct.1 = NULL,
  receptor.pct.2 = NULL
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
ligand.pvalues
```

Example 6 (unknown):
```unknown
ligand.logFC
```

Example 7 (unknown):
```unknown
ligand.pct.1
```

Example 8 (unknown):
```unknown
ligand.pct.2
```

Example 9 (unknown):
```unknown
receptor.pvalues
```

Example 10 (unknown):
```unknown
receptor.logFC
```

Example 11 (unknown):
```unknown
receptor.pct.1
```

Example 12 (unknown):
```unknown
receptor.pct.2
```

Example 13 (unknown):
```unknown
## Not run: 
# access all the inferred cell-cell communications
df.net <- subsetCommunication(cellchat)

# access all the inferred cell-cell communications at the level of signaling pathways
df.net <- subsetCommunication(cellchat, slot.name = "netP")

# Subset to certain cells with sources.use and targets.use
df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5))

# Subset to certain signaling, e.g., WNT and TGFb
df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb"))

## End(Not run)
```

Example 14 (R):
```R
## Not run: 
# access all the inferred cell-cell communications
df.net <- subsetCommunication(cellchat)

# access all the inferred cell-cell communications at the level of signaling pathways
df.net <- subsetCommunication(cellchat, slot.name = "netP")

# Subset to certain cells with sources.use and targets.use
df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5))

# Subset to certain signaling, e.g., WNT and TGFb
df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb"))

## End(Not run)
```

---

## R: Compute averaged expression values for each cell group

**URL:** http://127.0.0.1:9160/man_html/computeAveExpr.html

**Contents:**
- Compute averaged expression values for each cell group
  - Description
  - Usage
  - Arguments
  - Value

Compute averaged expression values for each cell group

a char vector giving the used features. default use all features

cell group information; default is 'object@idents' when input is a single object and 'object@idents$joint' when input is a merged object; otherwise it should be one of the column names of the meta slot

methods for computing the average gene expression per cell group.

By default = "triMean", defined as a weighted average of the distribution's median and its two quartiles (https://en.wikipedia.org/wiki/Trimean);

When setting ‘type = "truncatedMean"', a value should be assigned to ’trim'. See the function 'base::mean'.

the fraction (0 to 0.25) of observations to be trimmed from each end of x before the mean is computed.

the data in the slot.name to use

a customed data matrix. Default: data.use = NULL and the expression matrix in the 'slot.name' is used

Returns a matrix with genes as rows, cell groups as columns.

**Examples:**

Example 1 (unknown):
```unknown
computeAveExpr(
  object,
  features = NULL,
  group.by = NULL,
  type = c("triMean", "truncatedMean", "median"),
  trim = NULL,
  slot.name = c("data.signaling", "data"),
  data.use = NULL
)
```

Example 2 (R):
```R
computeAveExpr(
  object,
  features = NULL,
  group.by = NULL,
  type = c("triMean", "truncatedMean", "median"),
  trim = NULL,
  slot.name = c("data.signaling", "data"),
  data.use = NULL
)
```

---

## R: 2D visualization of the learned manifold of signaling...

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

## R: Rank signaling networks based on the information flow or the...

**URL:** http://127.0.0.1:9160/man_html/rankNet.html

**Contents:**
- Rank signaling networks based on the information flow or the number of interactions
  - Description
  - Usage
  - Arguments

This function can also be used to rank signaling from certain cell groups to other cell groups

the slot name of object that is used to compute centrality measures of signaling networks

"weight" or "count". "weight": comparing the total interaction weights (strength); "count": comparing the number of interactions;

"single","comparison"

a numerical vector giving the datasets for comparison; a single value means ranking for only one dataset and two values means ranking comparison for two datasets

defining the color for each cell group

whether plot the stacked bar plot

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

a vector giving the signaling pathway to show

a vector giving the names of L-R pairs to show (e.g, pairLR = c("IL1A_IL1R1_IL1RAP","IL1B_IL1R1_IL1RAP"))

a char giving the types of signaling from the three categories c("Secreted Signaling", "ECM-Receptor", "Cell-Cell Contact")

whether do a Wilcoxon test to determine whether there is significant difference between two datasets. Default = FALSE

a logical indicating whether you want a paired test. Paired test is applicable to compare two datasets with the same cellular compositions.

the cutoff of pvalue when doing Wilcoxon test; Default = 0.05

a tolerance when considering the relative contribution being equal between two datasets. contribution.relative between 1-tol and 1+tol will be considered as equal contribution

threshold of the p-value for determining significant interaction

whether show the raw information flow. Default = FALSE, showing the scaled information flow to provide compariable data scale; When stacked = TRUE, use raw information flow by default.

whether return the data.frame consisting of the calculated information flow of each signaling pathway or L-R pair

main title of the plot

the width of bar plot

whether flip the x-y axis

parameters for rotating and spacing axis labels

whetehr making gaps in y-axes

parameters in the function gg.gap when making gaps in y-axes e.g., ylim = c(0, 35), segments = list(c(11, 14),c(16, 28)), tick_width = c(5,2,5), rel_heights = c(0.8,0,0.1,0,0.1) https://tobiasbusch.xyz/an-r-package-for-everything-ep2-gaps

**Examples:**

Example 1 (unknown):
```unknown
rankNet(
  object,
  slot.name = "netP",
  measure = c("weight", "count"),
  mode = c("comparison", "single"),
  comparison = c(1, 2),
  color.use = NULL,
  stacked = FALSE,
  sources.use = NULL,
  targets.use = NULL,
  signaling = NULL,
  pairLR = NULL,
  signaling.type = NULL,
  do.stat = FALSE,
  paired.test = TRUE,
  cutoff.pvalue = 0.05,
  tol = 0.05,
  thresh = 0.05,
  show.raw = FALSE,
  return.data = FALSE,
  x.rotation = 90,
  title = NULL,
  bar.w = 0.75,
  font.size = 8,
  do.flip = TRUE,
  x.angle = NULL,
  y.angle = 0,
  x.hjust = 1,
  y.hjust = 1,
  axis.gap = FALSE,
  ylim = NULL,
  segments = NULL,
  tick_width = NULL,
  rel_heights = c(0.9, 0, 0.1)
)
```

Example 2 (R):
```R
rankNet(
  object,
  slot.name = "netP",
  measure = c("weight", "count"),
  mode = c("comparison", "single"),
  comparison = c(1, 2),
  color.use = NULL,
  stacked = FALSE,
  sources.use = NULL,
  targets.use = NULL,
  signaling = NULL,
  pairLR = NULL,
  signaling.type = NULL,
  do.stat = FALSE,
  paired.test = TRUE,
  cutoff.pvalue = 0.05,
  tol = 0.05,
  thresh = 0.05,
  show.raw = FALSE,
  return.data = FALSE,
  x.rotation = 90,
  title = NULL,
  bar.w = 0.75,
  font.size = 8,
  do.flip = TRUE,
  x.angle = NULL,
  y.angle = 0,
  x.hjust = 1,
  y.hjust = 1,
  axis.gap = FALSE,
  ylim = NULL,
  segments = NULL,
  tick_width = NULL,
  rel_heights = c(0.9, 0, 0.1)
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
signaling.type
```

Example 6 (unknown):
```unknown
paired.test
```

Example 7 (unknown):
```unknown
cutoff.pvalue
```

Example 8 (unknown):
```unknown
return.data
```

Example 9 (unknown):
```unknown
rel_heights
```

---

## R: Compute the network centrality scores allowing identification...

**URL:** http://127.0.0.1:9160/man_html/netAnalysis_computeCentrality.html

**Contents:**
- Compute the network centrality scores allowing identification of dominant senders, receivers, mediators and influencers in all inferred communication networks
  - Description
  - Usage
  - Arguments

NB: This function was previously named as 'netAnalysis_signalingRole'. The previous function 'netVisual_signalingRole' is now named as 'netAnalysis_signalingRole_network'.

CellChat object; If object = NULL, USER must provide 'net'

the slot name of object that is used to compute centrality measures of signaling networks. Setting slot.name = "netP" to compute the network centrality scores at the level of signaling pathways, and setting slot.name = "net" to compute the network centrality scores at the level of ligand-receptor pairs

compute the centrality measures on a specific signaling network given by a 2 or 3 dimemsional array net

a character vector giving the name of signaling networks

threshold of the p-value for determining significant interaction

**Examples:**

Example 1 (unknown):
```unknown
netAnalysis_computeCentrality(
  object = NULL,
  slot.name = "netP",
  net = NULL,
  net.name = NULL,
  thresh = 0.05
)
```

Example 2 (R):
```R
netAnalysis_computeCentrality(
  object = NULL,
  slot.name = "netP",
  net = NULL,
  net.name = NULL,
  thresh = 0.05
)
```

---

## R: Modeling the effect of antagonist on the ligand-receptor...

**URL:** http://127.0.0.1:9160/man_html/computeExpr_antagonist.html

**Contents:**
- Modeling the effect of antagonist on the ligand-receptor interaction
  - Description
  - Usage
  - Arguments

Modeling the effect of antagonist on the ligand-receptor interaction

the cofactor_input from CellChatDB

the index of antagonist in the database

a parameter in Hill function

**Examples:**

Example 1 (unknown):
```unknown
computeExpr_antagonist(
  data.use,
  pairLRsig,
  cofactor_input,
  index.antagonist,
  Kh,
  n
)
```

Example 2 (R):
```R
computeExpr_antagonist(
  data.use,
  pairLRsig,
  cofactor_input,
  index.antagonist,
  Kh,
  n
)
```

Example 3 (unknown):
```unknown
cofactor_input
```

Example 4 (unknown):
```unknown
index.antagonist
```

---

## R: Rank ligand-receptor interactions for any pair of two cell...

**URL:** http://127.0.0.1:9160/man_html/rankNetPairwise.html

**Contents:**
- Rank ligand-receptor interactions for any pair of two cell groups
  - Description
  - Usage
  - Arguments

Rank ligand-receptor interactions for any pair of two cell groups

ligand-receptor interactions used in inferring communication network

**Examples:**

Example 1 (unknown):
```unknown
rankNetPairwise(object, LR.use = NULL)
```

Example 2 (R):
```R
rankNetPairwise(object, LR.use = NULL)
```

---

## R: Run UMAP

**URL:** http://127.0.0.1:9160/man_html/runUMAP.html

**Contents:**
- Run UMAP
  - Description
  - Usage
  - Arguments

This determines the number of neighboring points used in local approximations of manifold structure. Larger values will result in more global structure being preserved at the loss of detailed local structure. In general this parameter should often be in the range 5 to 50.

The dimension of the space to embed into.

This determines the choice of metric used to measure distance in the input space.

the number of training epochs to be used in optimizing the low dimensional embedding. Larger values result in more accurate embeddings. If NULL is specified, a value will be selected based on the size of the input dataset (200 for large datasets, 500 for small).

The initial learning rate for the embedding optimization.

This controls how tightly the embedding is allowed compress points together. Larger values ensure embedded points are moreevenly distributed, while smaller values allow the algorithm to optimise more accurately with regard to local structure. Sensible values are in the range 0.001 to 0.5.

he effective scale of embedded points. In combination with min.dist this determines how clustered/clumped the embedded points are.

Interpolate between (fuzzy) union and intersection as the set operation used to combine local fuzzy simplicial sets to obtain a global fuzzy simplicial sets.

The local connectivity required - i.e. the number of nearest neighbors that should be assumed to be connected at a local level. The higher this value the more connected the manifold becomes locally. In practice this should be not more than the local intrinsic dimension of the manifold.

Weighting applied to negative samples in low dimensional embedding optimization. Values higher than one will result in greater weight being given to negative samples.

The number of negative samples to select per positive sample in the optimization process. Increasing this value will result in greater repulsive force being applied, greater optimization cost, but slightly more accuracy.

More specific parameters controlling the embedding. If NULL, these values are set automatically as determined by min. dist and spread.

More specific parameters controlling the embedding. If NULL, these values are set automatically as determined by min. dist and spread.

Set a random seed. By default, sets the seed to 42.

other parameters used in UMAP

**Examples:**

Example 1 (unknown):
```unknown
runUMAP(
  data.use,
  n_neighbors = 30L,
  n_components = 2L,
  metric = "correlation",
  n_epochs = NULL,
  learning_rate = 1,
  min_dist = 0.3,
  spread = 1,
  set_op_mix_ratio = 1,
  local_connectivity = 1L,
  repulsion_strength = 1,
  negative_sample_rate = 5,
  a = NULL,
  b = NULL,
  seed.use = 42L,
  metric_kwds = NULL,
  angular_rp_forest = FALSE,
  verbose = FALSE
)
```

Example 2 (R):
```R
runUMAP(
  data.use,
  n_neighbors = 30L,
  n_components = 2L,
  metric = "correlation",
  n_epochs = NULL,
  learning_rate = 1,
  min_dist = 0.3,
  spread = 1,
  set_op_mix_ratio = 1,
  local_connectivity = 1L,
  repulsion_strength = 1,
  negative_sample_rate = 5,
  a = NULL,
  b = NULL,
  seed.use = 42L,
  metric_kwds = NULL,
  angular_rp_forest = FALSE,
  verbose = FALSE
)
```

Example 3 (unknown):
```unknown
n_neighbors
```

Example 4 (unknown):
```unknown
n_components
```

Example 5 (unknown):
```unknown
learning_rate
```

Example 6 (unknown):
```unknown
set_op_mix_ratio
```

Example 7 (unknown):
```unknown
local_connectivity
```

Example 8 (unknown):
```unknown
repulsion_strength
```

Example 9 (unknown):
```unknown
negative_sample_rate
```

Example 10 (unknown):
```unknown
metric_kwds
```

Example 11 (unknown):
```unknown
angular_rp_forest
```

---

## R: Hierarchy plot of cell-cell communications sending to cell...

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

## R: Stacked Violin plot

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

## R: Project the gene expression matrix onto a lower space of the...

**URL:** http://127.0.0.1:9160/man_html/projectOnNetwork.html

**Contents:**
- Project the gene expression matrix onto a lower space of the genes defined in the projecting network
  - Description
  - Usage
  - Arguments
  - Value

Project the gene expression matrix onto a lower space of the genes defined in the projecting network

gene expression matrix

the genes in the network, on which to project the gene expression matrix

value to assign to genes that are in network, but missing from gene expression matrix

the gene expression matrix projected onto the gene space defined by new_features

**Examples:**

Example 1 (unknown):
```unknown
projectOnNetwork(gene_expression, new_features, missing.value = 0)
```

Example 2 (R):
```R
projectOnNetwork(gene_expression, new_features, missing.value = 0)
```

Example 3 (unknown):
```unknown
gene_expression
```

Example 4 (unknown):
```unknown
new_features
```

Example 5 (unknown):
```unknown
missing.value
```

---

## R: check the official Gene Symbol

**URL:** http://127.0.0.1:9160/man_html/checkGeneSymbol.html

**Contents:**
- check the official Gene Symbol
  - Description
  - Usage
  - Arguments

check the official Gene Symbol

**Examples:**

Example 1 (unknown):
```unknown
checkGeneSymbol(geneSet, geneIfo)
```

Example 2 (R):
```R
checkGeneSymbol(geneSet, geneIfo)
```

---

## R: compute the node distance matrix

**URL:** http://127.0.0.1:9160/man_html/node_distance.html

**Contents:**
- compute the node distance matrix
  - Description
  - Usage
  - Arguments

compute the node distance matrix

**Examples:**

Example 1 (unknown):
```unknown
node_distance(g)
```

Example 2 (R):
```R
node_distance(g)
```

---

## R: Compute the region distance based on the spatial locations of...

**URL:** http://127.0.0.1:9160/man_html/computeRegionDistance.html

**Contents:**
- Compute the region distance based on the spatial locations of each splot/cell of the spatial transcriptomics
  - Description
  - Usage
  - Arguments
  - Value

Compute the region distance based on the spatial locations of each splot/cell of the spatial transcriptomics

a data matrix in which each row gives the spatial locations/coordinates of each cell/spot

a data frame including at least two columns named 'group' and 'samples'. 'meta$group' is a factor vector defining the regions/labels of each cell/spot. 'meta$samples' is a factor vector defining the sample labels of each dataset.

The maximum interaction/diffusion range of ligands. This hard threshold is used to filter out the connections between spatially distant regions

a numerical vector giving the conversion factor when converting spatial coordinates from Pixels or other units to Micrometers (i.e.,Microns).

For example, setting 'ratio = 0.18' indicates that 1 pixel equals 0.18um in the coordinates. For 10X visium, it is the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot.size.fullres' in the 'scalefactors_json.json' file).

a numerical vector giving the tolerance factor to increase the robustness when comparing the center-to-center distance against the 'interaction.range'. This can be the half value of cell/spot size in the unit of um.

For example, for 10X visium, 'tol' can be set as '65/2'; for slide-seq, 'tol' can be set as '10/2'. If the cell/spot size is not known, we provide a function 'computeCellDistance' to compute the center-to-center distance. 'tol' can be the the half value of the minimum center-to-center distance.

the minimum number of interacting cell pairs required for defining adjacent cell groups

Whether determining spatially proximal cell groups based on either the contact.range or the k-nearest neighbors (knn). By default 'contact.dependent = TRUE' when inferring contact-dependent and juxtacrine signaling (including ECM-Receptor and Cell-Cell Contact signaling classified in CellChatDB$interaction$annotation). If only focusing on 'Secreted Signaling', the 'contact.dependent' will be automatically set as FALSE except for 'contact.dependent.forced = TRUE'.

The interaction range (Unit: microns) to restrict the contact-dependent signaling. For spatial transcriptomics in a single-cell resolution, 'contact.range' is approximately equal to the estimated cell diameter (i.e., the cell center-to-center distance), which means that contact-dependent and juxtacrine signaling can only happens when the two cells are contact to each other.

Typically, 'contact.range = 10', which is a typical human cell size. However, for low-resolution spatial data such as 10X visium, it should be the cell center-to-center distance (i.e., 'contact.range = 100' for visium data). The function 'computeCellDistance' can compute the center-to-center distance.

Number of neighbors to restrict the contact-dependent signaling within the neatest neighbors. By default, CellChat uses 'contact.range' to restrict the contact-dependent signaling; however, users can also provide a value of 'contact.knn.k', in order to determine spatially proximal cell groups based on the k-nearest neighbors (knn). For 10X visium, contact.knn.k = 6. For other spatial technologies, this value may be hard to determine because the sequenced cells/spots are usually not regularly arranged.

Whether converting the adjacent matrix into symmetric one when determining spatially proximal cell groups. Default is TRUE, indicating that if adj(i,j) or adj(j,i) is zero, then both are zeros.

A list including a square matrix giving the pairwise region distances and an adjacent matrix indicating physically contacting cell groups based on either the contact.range or the k-nearest neighbors

**Examples:**

Example 1 (unknown):
```unknown
computeRegionDistance(
  coordinates,
  meta,
  interaction.range = NULL,
  ratio = NULL,
  tol = NULL,
  k.min = 10,
  contact.dependent = TRUE,
  contact.range = NULL,
  contact.knn.k = NULL,
  do.symmetric = TRUE
)
```

Example 2 (R):
```R
computeRegionDistance(
  coordinates,
  meta,
  interaction.range = NULL,
  ratio = NULL,
  tol = NULL,
  k.min = 10,
  contact.dependent = TRUE,
  contact.range = NULL,
  contact.knn.k = NULL,
  do.symmetric = TRUE
)
```

Example 3 (unknown):
```unknown
coordinates
```

Example 4 (unknown):
```unknown
interaction.range
```

Example 5 (unknown):
```unknown
contact.dependent
```

Example 6 (unknown):
```unknown
contact.range
```

Example 7 (unknown):
```unknown
contact.knn.k
```

Example 8 (unknown):
```unknown
do.symmetric
```

---

## R: Identify over-expressed ligands and (complex) receptors...

**URL:** http://127.0.0.1:9160/man_html/identifyOverExpressedLigandReceptor.html

**Contents:**
- Identify over-expressed ligands and (complex) receptors associated with each cell group
  - Description
  - Usage
  - Arguments
  - Value

This function identifies the over-expressed ligands and (complex) receptors based on the identified signaling genes from 'identifyOverExpressedGenes'.

a char name used for storing the over-expressed ligands and receptors in 'object@var.features[[paste0(features.name, ".LR")]]'

a vector of features to use. default use all over-expressed genes in 'object@var.features[[features.name]]'

whether returning a CellChat object. If FALSE, it will return a data frame containing over-expressed ligands and (complex) receptors associated with each cell group

A CellChat object or a data frame. If returning a CellChat object, a new element named paste0(features.name, ".LR") will be added into the list 'object@var.features'

**Examples:**

Example 1 (unknown):
```unknown
identifyOverExpressedLigandReceptor(
  object,
  features.name = "features",
  features = NULL,
  return.object = TRUE
)
```

Example 2 (R):
```R
identifyOverExpressedLigandReceptor(
  object,
  features.name = "features",
  features = NULL,
  return.object = TRUE
)
```

Example 3 (unknown):
```unknown
features.name
```

Example 4 (unknown):
```unknown
return.object
```

---

## R: Show all the significant interactions (L-R pairs) from some...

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

## R: Compute and visualize the enrichment score of ligand-receptor...

**URL:** http://127.0.0.1:9160/man_html/computeEnrichmentScore.html

**Contents:**
- Compute and visualize the enrichment score of ligand-receptor pairs in one condition compared to another condition
  - Description
  - Usage
  - Arguments
  - Value

Compute and visualize the enrichment score of ligand-receptor pairs in one condition compared to another condition

compute the enrichment score in terms of "ligand", "signaling",or "LR-pair"

variable.both = TRUE will require that both ligand and receptor from one pair are over-expressed; variable.both = FALSE will only require that either ligand or receptor from one pair is over-expressed.

define the species as one of the c('mouse','human') to extract the CellChatDB; For other species, users need to provide a ligand-receptor database 'db'

a customized ligand-receptor database 'db'

defining the color for each group of datasets

the color names in RColorBrewer::brewer.pal

A vector of length 2 indicating the range of the size of the words.

words with frequency below min.freq will not be plotted

Maximum number of words to be plotted. least frequent terms dropped

plot words in random order. If false, they will be plotted in decreasing frequency

proportion words with 90 degree rotation

whether return the data frame for plotting wordcloud

Other parameters passing to wordcloud::wordcloud

**Examples:**

Example 1 (unknown):
```unknown
computeEnrichmentScore(
  df,
  measure = c("ligand", "signaling", "LR-pair"),
  variable.both = TRUE,
  species = c("mouse", "human"),
  db = NULL,
  color.use = NULL,
  color.name = "Dark2",
  n.color = 8,
  scale = c(4, 0.8),
  min.freq = 0,
  max.words = 200,
  random.order = FALSE,
  rot.per = 0,
  return.data = FALSE,
  seed = 1,
  ...
)
```

Example 2 (R):
```R
computeEnrichmentScore(
  df,
  measure = c("ligand", "signaling", "LR-pair"),
  variable.both = TRUE,
  species = c("mouse", "human"),
  db = NULL,
  color.use = NULL,
  color.name = "Dark2",
  n.color = 8,
  scale = c(4, 0.8),
  min.freq = 0,
  max.words = 200,
  random.order = FALSE,
  rot.per = 0,
  return.data = FALSE,
  seed = 1,
  ...
)
```

Example 3 (unknown):
```unknown
variable.both
```

Example 4 (unknown):
```unknown
random.order
```

Example 5 (unknown):
```unknown
return.data
```

---

## R: compute the Shannon entropy

**URL:** http://127.0.0.1:9160/man_html/entropia.html

**Contents:**
- compute the Shannon entropy
  - Description
  - Usage
  - Arguments

compute the Shannon entropy

**Examples:**

Example 1 (unknown):
```unknown
entropia(a)
```

Example 2 (R):
```R
entropia(a)
```

---

## R: Extract the gene name

**URL:** http://127.0.0.1:9160/man_html/extractGeneSubset.html

**Contents:**
- Extract the gene name
  - Description
  - Usage
  - Arguments

Extract the gene name

complex in CellChatDB databse

**Examples:**

Example 1 (unknown):
```unknown
extractGeneSubset(geneSet, complex_input, geneIfo)
```

Example 2 (R):
```R
extractGeneSubset(geneSet, complex_input, geneIfo)
```

Example 3 (unknown):
```unknown
complex_input
```

---

## R: Dot plot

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

## R: Preprocessing multi-omics data and preparing the L-R database

**URL:** http://127.0.0.1:9160/man_html/preProcMultiomics.html

**Contents:**
- Preprocessing multi-omics data and preparing the L-R database
  - Description
  - Usage
  - Arguments

Preprocessing multi-omics data and preparing the L-R database

a list consisting of multi-omics data (e.g., RNA & ADT)

one of the CellChatDB databases: CellChatDB.human, CellChatDB.mouse, CellChatDB.zebrafish

the cutoff value of low protein expression

whether to use sparse format

**Examples:**

Example 1 (unknown):
```unknown
preProcMultiomics(data.list, db, cutoff = 0.5, do.sparse = TRUE)
```

Example 2 (R):
```R
preProcMultiomics(data.list, db, cutoff = 0.5, do.sparse = TRUE)
```

---

## R: Compute the expression of ligands or receptors using...

**URL:** http://127.0.0.1:9160/man_html/computeExpr_LR.html

**Contents:**
- Compute the expression of ligands or receptors using geometric mean
  - Description
  - Usage
  - Arguments

Compute the expression of ligands or receptors using geometric mean

a char vector giving a set of ligands or receptors

data matrix (row are genes and columns are cells or cell groups)

the complex_input from CellChatDB

**Examples:**

Example 1 (unknown):
```unknown
computeExpr_LR(geneLR, data.use, complex_input)
```

Example 2 (R):
```R
computeExpr_LR(geneLR, data.use, complex_input)
```

Example 3 (unknown):
```unknown
complex_input
```

---

## R: Modeling the effect of agonist on the ligand-receptor...

**URL:** http://127.0.0.1:9160/man_html/computeExpr_agonist.html

**Contents:**
- Modeling the effect of agonist on the ligand-receptor interaction
  - Description
  - Usage
  - Arguments

Modeling the effect of agonist on the ligand-receptor interaction

the cofactor_input from CellChatDB

the index of agonist in the database

a parameter in Hill function

**Examples:**

Example 1 (unknown):
```unknown
computeExpr_agonist(data.use, pairLRsig, cofactor_input, index.agonist, Kh, n)
```

Example 2 (R):
```R
computeExpr_agonist(data.use, pairLRsig, cofactor_input, index.agonist, Kh, n)
```

Example 3 (unknown):
```unknown
cofactor_input
```

Example 4 (unknown):
```unknown
index.agonist
```

---

## R: Chord diagram for visualizing cell-cell communication from a...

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

## R: The CellChat Class

**URL:** http://127.0.0.1:9160/man_html/AnyMatrix-class.html

**Contents:**
- The CellChat Class
  - Description
  - Details

The CellChat object is created from a single-cell transcriptomic data matrix, Seurat V3 or SingleCellExperiment object. When inputting an data matrix, it takes a digital data matrices as input. Genes should be in rows and cells in columns. rownames and colnames should be included. The class provides functions for data preprocessing, intercellular communication network inference, communication network analysis, and visualization.

---

## R: Compute the geometric mean

**URL:** http://127.0.0.1:9160/man_html/geometricMean.html

**Contents:**
- Compute the geometric mean
  - Description
  - Usage
  - Arguments

Compute the geometric mean

**Examples:**

Example 1 (unknown):
```unknown
geometricMean(x, na.rm = TRUE)
```

Example 2 (R):
```R
geometricMean(x, na.rm = TRUE)
```

---

## R: Combine gene expression from projected space (that of the...

**URL:** http://127.0.0.1:9160/man_html/projectFromNetworkRecombine.html

**Contents:**
- Combine gene expression from projected space (that of the network) with the expression of genes that were not projected (not present in network)
  - Description
  - Usage
  - Arguments
  - Value

Combine gene expression from projected space (that of the network) with the expression of genes that were not projected (not present in network)

the non-projected expression

the projected gene expression, in the space of the genes defined by the network

a matrix in the dimensions of original_expression, where values that are present in projected_expression are copied from there.

**Examples:**

Example 1 (unknown):
```unknown
projectFromNetworkRecombine(original_expression, projected_expression)
```

Example 2 (R):
```R
projectFromNetworkRecombine(original_expression, projected_expression)
```

Example 3 (unknown):
```unknown
original_expression
```

Example 4 (unknown):
```unknown
projected_expression
```

---

## R: Ligand-receptor interactions in CellChat database for...

**URL:** http://127.0.0.1:9160/man_html/CellChatDB.zebrafish.html

**Contents:**
- Ligand-receptor interactions in CellChat database for Zebrafish
  - Description
  - Usage
  - Format
  - Source

The ligand-receptor interaction database curated in CellChat tool

A list includes the ligand-receptor interactions

https://github.com/sqjin/CellChat/

**Examples:**

Example 1 (unknown):
```unknown
CellChatDB.zebrafish
```

Example 2 (R):
```R
CellChatDB.zebrafish
```

---

## R: Compute and visualize the contribution of each...

**URL:** http://127.0.0.1:9160/man_html/netAnalysis_contribution.html

**Contents:**
- Compute and visualize the contribution of each ligand-receptor pair in the overall signaling pathways
  - Description
  - Usage
  - Arguments

Compute and visualize the contribution of each ligand-receptor pair in the overall signaling pathways

a signaling pathway name

alternative signaling pathway name to show on the plot

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

the width of individual bar

a numeric vector giving the index of the cell groups as targets in the first hierarchy plot

threshold of the p-value for determining significant interaction

whether return the data.frame consisting of the predicted L-R pairs and their contribution

the title of the plot

font size of the text

font size of the title

**Examples:**

Example 1 (unknown):
```unknown
netAnalysis_contribution(
  object,
  signaling,
  signaling.name = NULL,
  sources.use = NULL,
  targets.use = NULL,
  width = 0.1,
  vertex.receiver = NULL,
  thresh = 0.05,
  return.data = FALSE,
  x.rotation = 0,
  title = "Contribution of each L-R pair",
  font.size = 10,
  font.size.title = 10
)
```

Example 2 (R):
```R
netAnalysis_contribution(
  object,
  signaling,
  signaling.name = NULL,
  sources.use = NULL,
  targets.use = NULL,
  width = 0.1,
  vertex.receiver = NULL,
  thresh = 0.05,
  return.data = FALSE,
  x.rotation = 0,
  title = "Contribution of each L-R pair",
  font.size = 10,
  font.size.title = 10
)
```

Example 3 (unknown):
```unknown
signaling.name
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
vertex.receiver
```

Example 7 (unknown):
```unknown
return.data
```

Example 8 (unknown):
```unknown
font.size.title
```

---

## R: 2D visualization of differential signaling roles (dominant...

**URL:** http://127.0.0.1:9160/man_html/netAnalysis_diff_signalingRole_scatter.html

**Contents:**
- 2D visualization of differential signaling roles (dominant senders (sources) or receivers (targets) ) of each cell group when comparing mutiple datasets
  - Description
  - Usage
  - Arguments
  - Value

This scatter plot shows the differential signaling roles (dominant senders (sources) or receivers (targets) in a 2D space.

x-axis and y-axis are respectively the differential outgoing or incoming communication probability associated with each cell group. Dot colors indicate different cell groups. Dot shapes indicate different categories of cell groups if 'group“ is defined.

Positive values indicate the increase in the second dataset while negative values indicate the increase in the first dataset

A merged CellChat object of a list of CellChat objects

defining the color for each cell group

an index vector giving the two datasets for comparison

a char vector containing signaling pathway names. signaling = NULL: Signaling role analysis on the aggregated cell-cell communication network from all signaling pathways

signaling pathways to exclude

cell groups to exclude. This is useful when zooming into the small changes

the slot name of object that is used to compute centrality measures of signaling networks

a vector to categorize the cell groups, e.g., categorize the cell groups into two major categories: immune cells and fibroblasts

the size of the symbol

point shape when group is not NULL

font size of the text

The measure used as x-axis. This measure should be one of 'names(slot(object, slot.name)$centr[[1]])' computed from 'netAnalysis_computeCentrality'

Default = "outdeg" is the weighted outgoing links (i.e., Outgoing interaction strength). If setting as "outdeg_unweighted", it represents the total number of outgoing signaling.

The measure used as y-axis. This measure should be one of 'names(slot(object, slot.name)$centr[[1]])' computed from 'netAnalysis_computeCentrality'

Default = "indeg" is the weighted incoming links (i.e., Incoming interaction strength). If setting as "indeg_unweighted", it represents the total number of incoming signaling.

main title of the plot

font size of the text

font size of the title

whether show the legend

whether show the axes

**Examples:**

Example 1 (python):
```python
netAnalysis_diff_signalingRole_scatter(
  object,
  color.use = NULL,
  comparison = c(1, 2),
  signaling = NULL,
  signaling.exclude = NULL,
  idents.exclude = NULL,
  slot.name = "netP",
  group = NULL,
  dot.size = 2.5,
  point.shape = c(21, 22, 24, 23, 25, 8, 3),
  label.size = 3,
  dot.alpha = 0.6,
  x.measure = "outdeg",
  y.measure = "indeg",
  xlabel = "Outgoing interaction strength",
  ylabel = "Incoming interaction strength",
  title = NULL,
  font.size = 10,
  font.size.title = 10,
  do.label = T,
  show.legend = T,
  show.axes = T
)
```

Example 2 (R):
```R
netAnalysis_diff_signalingRole_scatter(
  object,
  color.use = NULL,
  comparison = c(1, 2),
  signaling = NULL,
  signaling.exclude = NULL,
  idents.exclude = NULL,
  slot.name = "netP",
  group = NULL,
  dot.size = 2.5,
  point.shape = c(21, 22, 24, 23, 25, 8, 3),
  label.size = 3,
  dot.alpha = 0.6,
  x.measure = "outdeg",
  y.measure = "indeg",
  xlabel = "Outgoing interaction strength",
  ylabel = "Incoming interaction strength",
  title = NULL,
  font.size = 10,
  font.size.title = 10,
  do.label = T,
  show.legend = T,
  show.axes = T
)
```

Example 3 (unknown):
```unknown
signaling.exclude
```

Example 4 (unknown):
```unknown
idents.exclude
```

Example 5 (python):
```python
point.shape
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

## R: Update the cell-cell communication array from a customized...

**URL:** http://127.0.0.1:9160/man_html/updateCCC_score.html

**Contents:**
- Update the cell-cell communication array from a customized cell-cell-communication scores between different cell groups
  - Description
  - Usage
  - Arguments
  - Value

Users may also check the 'updateCellChatDB' function for integrating other resources or utilizing a custom database

a data frame with at least five columns named as 'source','target','ligand','receptor' and 'score', which defines the customized cell-cell-communication scores between different cell groups. a p-value column named 'pval', and additional columns named 'interaction_name' and 'interaction_name_2' can be also provided.

a CellChat object with updated slot 'net' and slot 'DB' if db is not NULL.

**Examples:**

Example 1 (unknown):
```unknown
updateCCC_score(object, net)
```

Example 2 (R):
```R
updateCCC_score(object, net)
```

---

## R: A spatial feature plots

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

## R: Set the default identity of cells

**URL:** http://127.0.0.1:9160/man_html/setIdent.html

**Contents:**
- Set the default identity of cells
  - Description
  - Usage
  - Arguments

Set the default identity of cells

the name of the variable in object.meta;

set the levels of factor

whether display the warning message

**Examples:**

Example 1 (unknown):
```unknown
setIdent(object, ident.use = NULL, levels = NULL, display.warning = TRUE)
```

Example 2 (R):
```R
setIdent(object, ident.use = NULL, levels = NULL, display.warning = TRUE)
```

Example 3 (unknown):
```unknown
display.warning
```

---

## R: generate circle symbol

**URL:** http://127.0.0.1:9160/man_html/mycircle.html

**Contents:**
- generate circle symbol
  - Description
  - Usage
  - Arguments

generate circle symbol

coordinates of points

**Examples:**

Example 1 (unknown):
```unknown
mycircle(coords, v = NULL, params)
```

Example 2 (R):
```R
mycircle(coords, v = NULL, params)
```

---

## R: 2D visualization of the joint manifold learning of signaling...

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

## R: Update a single CellChat object

**URL:** http://127.0.0.1:9160/man_html/updateCellChat.html

**Contents:**
- Update a single CellChat object
  - Description
  - Usage
  - Arguments
  - Details
  - Value

Update a single previously calculated CellChat object for spatial transcriptomics data analysis (version < 2.1.0)

Update a single previously calculated CellChat object (version < 1.6.0)

version < 0.5.0: 'object@var.features' is now 'object@var.features$features'; 'object@net$sum' is now 'object@net$weight' if 'aggregateNet' has been run.

version 1.6.0: a 'object@images' slot is added and 'datatype' is added in 'object@options$datatype'

version 2.1.0: a column named 'slices' is added in 'meta' data for spatial transcriptomics data analysis.

version 2.1.1: 'images$scale.factors' is changed to 'images$spatial.factors' for spatial transcriptomics data analysis.

version 2.1.2: the column 'slices' in 'object@meta' is renamed as 'samples' in order to identify consistent signaling across samples for cell-cell communication analysis.

version 2.1.3: the slot 'object@data.project' is renamed as 'object@data.smooth'.

a updated CellChat object

**Examples:**

Example 1 (unknown):
```unknown
updateCellChat(object)
```

Example 2 (R):
```R
updateCellChat(object)
```

---

## R: Identify over-expressed ligand-receptor interactions (pairs)...

**URL:** http://127.0.0.1:9160/man_html/identifyOverExpressedInteractions.html

**Contents:**
- Identify over-expressed ligand-receptor interactions (pairs) within the used CellChatDB
  - Description
  - Usage
  - Arguments
  - Value

Identify over-expressed ligand-receptor interactions (pairs) within the used CellChatDB

a char name used for assess the results in 'object@var.features[[features.name]]'

variable.both = TRUE will require that both ligand and receptor from one pair are over-expressed;

variable.both = FALSE will only require that either ligand or receptor from one pair is over-expressed, leading to more over-expressed ligand-receptor interactions (pairs) for further analysis.

a vector of features to use. default use all over-expressed genes in 'object@var.features[[features.name]]'

whether returning a CellChat object. If FALSE, it will return a data frame containing the over-expressed ligand-receptor pairs

A CellChat object or a data frame. If returning a CellChat object, a new element named 'LRsig' will be added into the list 'object@LR'

**Examples:**

Example 1 (unknown):
```unknown
identifyOverExpressedInteractions(
  object,
  features.name = "features",
  variable.both = TRUE,
  features = NULL,
  return.object = TRUE
)
```

Example 2 (R):
```R
identifyOverExpressedInteractions(
  object,
  features.name = "features",
  variable.both = TRUE,
  features = NULL,
  return.object = TRUE
)
```

Example 3 (unknown):
```unknown
features.name
```

Example 4 (unknown):
```unknown
variable.both
```

Example 5 (unknown):
```unknown
return.object
```

---

## R: Subset CellChat object using a portion of cells

**URL:** http://127.0.0.1:9160/man_html/subsetCellChat.html

**Contents:**
- Subset CellChat object using a portion of cells
  - Description
  - Usage
  - Arguments

Subset CellChat object using a portion of cells

A CellChat object (either an object from a single dataset or a merged objects from multiple datasets)

a char vector giving the cell barcodes to subset. If cells.use = NULL, USER must define 'idents.use'

a subset of cell groups used for analysis

cell group information; default is 'object@idents'; otherwise it should be one of the column names of the meta slot

whether invert the idents.use

threshold of the p-value for determining significant interaction. A parameter as an input of the function 'computeCommunProbPathway'

**Examples:**

Example 1 (unknown):
```unknown
subsetCellChat(
  object,
  cells.use = NULL,
  idents.use = NULL,
  group.by = NULL,
  invert = FALSE,
  thresh = 0.05
)
```

Example 2 (R):
```R
subsetCellChat(
  object,
  cells.use = NULL,
  idents.use = NULL,
  group.by = NULL,
  invert = FALSE,
  thresh = 0.05
)
```

---

## R: Circle plot showing differential cell-cell communication...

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

## R: Compute the communication probability/strength between any...

**URL:** http://127.0.0.1:9160/man_html/computeCommunProb.html

**Contents:**
- Compute the communication probability/strength between any interacting cell groups
  - Description
  - Usage
  - Arguments
  - Value

To further speed up on large-scale datasets, USER can downsample the data using the function 'subset' from Seurat package (e.g., pbmc.small <- subset(pbmc, downsample = 500)), or using the function 'sketchData' from CellChat, in particular for the large cell clusters;

Methods for computing the average gene expression per cell group. By default = "triMean", producing fewer but stronger interactions; When setting ‘type = "truncatedMean"', a value should be assigned to ’trim', producing more interactions.

the fraction (0 to 0.25) of observations to be trimmed from each end of x before the mean is computed

A subset of ligand-receptor interactions used in inferring communication network

Whether use the raw data (i.e., 'object@data.signaling') or the smoothed data (i.e., 'object@data.smooth'). Set raw.use = FALSE to use the projected data when analyzing single-cell data with shallow sequencing depth because the projected data could help to reduce the dropout effects of signaling genes, in particular for possible zero expression of subunits of ligands/receptors.

Whether consider the proportion of cells in each group across all sequenced cells. Set population.size = FALSE if analyzing sorting-enriched single cells, to remove the potential artifact of population size. Set population.size = TRUE if analyzing unsorted single-cell transcriptomes, with the reason that abundant cell populations tend to send collectively stronger signals than the rare cell populations.

Parameters for spatial data analysis:

Whether to use distance constraints to compute communication probability. Setting 'distance.use = TRUE' indicates that the cell-cell communication probability is inversely proportional to the computed distance. Setting 'distance.use = FALSE' will only filter out interactions between spatially distant regions, but not add distance constraints.

The maximum interaction/diffusion length of ligands (Unit: microns). This hard threshold is used to filter out the connections between spatially distant regions

A scale or normalization factor for the spatial distances when setting 'distance.use = TRUE'. For example, scale.distance equals 1, 0.1, 0.01, 0.001, 0.11, or 0.011. We choose this values such that the minimum value of the scaled distances is in [1,2]. This value is not necessary when setting 'distance.use = FALSE'.

When comparing communication across different CellChat objects, the same scale factor should be used. For a single CellChat analysis, different scale factors will not affect the ranking of the signaling based on their interaction strength.

The minimum number of interacting cell pairs required for defining spatially proximal cell groups.

Whether using the 'contact-dependent' manner for inference signaling, that is determining interacting cell pairs by requiring cells to be in direct membrane-membrane contact. By default 'contact.dependent = TRUE' when inferring contact-dependent and juxtacrine signaling (that is "Cell-Cell Contact" signaling classified in CellChatDB$interaction$annotation). If only focusing on 'Secreted Signaling', the 'contact-dependent' manner will be not used except for setting 'contact.dependent.forced = TRUE'.

The interaction range (Unit: microns) to restrict the contact-dependent signaling when 'contact.dependent = TRUE'. For spatial transcriptomics in a single-cell resolution, 'contact.range' is approximately equal to the estimated cell diameter (i.e., the cell center-to-center distance), which means that contact-dependent and juxtacrine signaling can only happens when the two cells are contact to each other.

Typically, 'contact.range = 10', which is a typical human cell size. However, for low-resolution spatial data such as 10X visium, it should be the cell center-to-center distance (i.e., 'contact.range = 100' for visium data). The function 'computeCellDistance' can compute the center-to-center distance.

Number of neighbors to restrict the contact-dependent signaling within the neatest neighbors when 'contact.dependent = TRUE'. By default, CellChat uses 'contact.range' to restrict the contact-dependent signaling; however, users can also provide a value of 'contact.knn.k', in order to determine interacting cell pairs based on the k-nearest neighbors (knn). For 10X visium, contact.knn.k = 6. For other spatial technologies, this value may be hard to determine because the sequenced cells/spots are usually not regularly arranged.

Whether forcing to use the 'contact-dependent' manner for inference signaling for all L-R pairs including secreted signaling. Users can set 'contact.dependent.forced = TRUE' if also preferring interactions within a contact manner for 'Secreted Signaling'.

Whether converting the adjacent matrix into symmetric one when determining spatially proximal cell groups. Default is TRUE, indicating that if adj(i,j) or adj(j,i) is zero, then both are zeros.

Threshold of p-values

Set a random seed. By default, set the seed to 1.

Parameter in Hill function

Parameter in Hill function

A CellChat object with updated slot 'net':

object@net$prob is the inferred communication probability (strength) array, where the first, second and third dimensions represent a source, target and ligand-receptor pair, respectively.

USER can access all the inferred cell-cell communications using the function 'subsetCommunication(object)', which returns a data frame.

object@net$pval is the corresponding p-values of each interaction

**Examples:**

Example 1 (unknown):
```unknown
computeCommunProb(
  object,
  type = c("triMean", "truncatedMean", "thresholdedMean", "median"),
  trim = 0.1,
  LR.use = NULL,
  raw.use = TRUE,
  population.size = FALSE,
  distance.use = TRUE,
  interaction.range = 250,
  scale.distance = 0.01,
  k.min = 10,
  contact.dependent = TRUE,
  contact.range = NULL,
  contact.knn.k = NULL,
  contact.dependent.forced = FALSE,
  do.symmetric = TRUE,
  nboot = 100,
  seed.use = 1L,
  Kh = 0.5,
  n = 1
)
```

Example 2 (R):
```R
computeCommunProb(
  object,
  type = c("triMean", "truncatedMean", "thresholdedMean", "median"),
  trim = 0.1,
  LR.use = NULL,
  raw.use = TRUE,
  population.size = FALSE,
  distance.use = TRUE,
  interaction.range = 250,
  scale.distance = 0.01,
  k.min = 10,
  contact.dependent = TRUE,
  contact.range = NULL,
  contact.knn.k = NULL,
  contact.dependent.forced = FALSE,
  do.symmetric = TRUE,
  nboot = 100,
  seed.use = 1L,
  Kh = 0.5,
  n = 1
)
```

Example 3 (unknown):
```unknown
population.size
```

Example 4 (unknown):
```unknown
distance.use
```

Example 5 (unknown):
```unknown
interaction.range
```

Example 6 (unknown):
```unknown
scale.distance
```

Example 7 (unknown):
```unknown
contact.dependent
```

Example 8 (unknown):
```unknown
contact.range
```

Example 9 (unknown):
```unknown
contact.knn.k
```

Example 10 (unknown):
```unknown
contact.dependent.forced
```

Example 11 (unknown):
```unknown
do.symmetric
```

---

## R: Circle plot of cell-cell communication network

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

## R: compute alpha centrality

**URL:** http://127.0.0.1:9160/man_html/alpha_centrality.html

**Contents:**
- compute alpha centrality
  - Description
  - Usage
  - Arguments

compute alpha centrality

**Examples:**

Example 1 (unknown):
```unknown
alpha_centrality(g)
```

Example 2 (R):
```R
alpha_centrality(g)
```

---

## R: Comparing the number of inferred communication links between...

**URL:** http://127.0.0.1:9160/man_html/compareInteractions.html

**Contents:**
- Comparing the number of inferred communication links between different datasets
  - Description
  - Usage
  - Arguments
  - Value

Comparing the number of inferred communication links between different datasets

A merged CellChat object

"count" or "weight". "count": comparing the number of interactions; "weight": comparing the total interaction weights (strength)

defining the color for each group of datasets

a vector giving the groups of different datasets to define colors of the bar plot. Default: only one group and a single color

the factor level in the defined group

Name of one metadata column defining faceting groups

the factor level in the defined group.facet

Number of rows in facet_grid()

main title of the plot

integer indicating the number of decimal places (round) to be used when 'measure' is 'weight'.

whether show the legend

adjusting parameters if rotating xtick.labels when x.lab.rot = TRUE

font size of the text

**Examples:**

Example 1 (unknown):
```unknown
compareInteractions(
  object,
  measure = c("count", "weight"),
  color.use = NULL,
  group = NULL,
  group.levels = NULL,
  group.facet = NULL,
  group.facet.levels = NULL,
  n.row = 1,
  color.alpha = 1,
  legend.title = NULL,
  width = 0.6,
  title.name = NULL,
  digits = 3,
  xlabel = NULL,
  ylabel = NULL,
  remove.xtick = FALSE,
  show.legend = TRUE,
  x.lab.rot = FALSE,
  angle.x = 45,
  vjust.x = NULL,
  hjust.x = 1,
  size.text = 10
)
```

Example 2 (R):
```R
compareInteractions(
  object,
  measure = c("count", "weight"),
  color.use = NULL,
  group = NULL,
  group.levels = NULL,
  group.facet = NULL,
  group.facet.levels = NULL,
  n.row = 1,
  color.alpha = 1,
  legend.title = NULL,
  width = 0.6,
  title.name = NULL,
  digits = 3,
  xlabel = NULL,
  ylabel = NULL,
  remove.xtick = FALSE,
  show.legend = TRUE,
  x.lab.rot = FALSE,
  angle.x = 45,
  vjust.x = NULL,
  hjust.x = 1,
  size.text = 10
)
```

Example 3 (unknown):
```unknown
group.levels
```

Example 4 (unknown):
```unknown
group.facet
```

Example 5 (unknown):
```unknown
group.facet.levels
```

Example 6 (unknown):
```unknown
color.alpha
```

Example 7 (unknown):
```unknown
legend.title
```

Example 8 (unknown):
```unknown
remove.xtick
```

Example 9 (unknown):
```unknown
show.legend
```

---

## R: Identification of major signals for specific cell groups and...

**URL:** http://127.0.0.1:9160/man_html/identifyCommunicationPatterns.html

**Contents:**
- Identification of major signals for specific cell groups and general communication patterns
  - Description
  - Usage
  - Arguments

Identification of major signals for specific cell groups and general communication patterns

the slot name of object that is used to compute centrality measures of signaling networks

"outgoing" or "incoming"

the number of patterns

a range of the number of patterns

whether showing heatmap

the character vector defining the color of each cell group

a color name in brewer.pal

the title of legend in heatmap

**Examples:**

Example 1 (unknown):
```unknown
identifyCommunicationPatterns(
  object,
  slot.name = "netP",
  pattern = c("outgoing", "incoming"),
  k = NULL,
  k.range = seq(2, 10),
  heatmap.show = TRUE,
  color.use = NULL,
  color.heatmap = "Spectral",
  title.legend = "Contributions",
  width = 4,
  height = 6,
  font.size = 8
)
```

Example 2 (R):
```R
identifyCommunicationPatterns(
  object,
  slot.name = "netP",
  pattern = c("outgoing", "incoming"),
  k = NULL,
  k.range = seq(2, 10),
  heatmap.show = TRUE,
  color.use = NULL,
  color.heatmap = "Spectral",
  title.legend = "Contributions",
  width = 4,
  height = 6,
  font.size = 8
)
```

Example 3 (unknown):
```unknown
heatmap.show
```

Example 4 (unknown):
```unknown
color.heatmap
```

Example 5 (unknown):
```unknown
title.legend
```

---

## R: Modeling the effect of antagonist on the ligand-receptor...

**URL:** http://127.0.0.1:9160/man_html/computeExprGroup_antagonist.html

**Contents:**
- Modeling the effect of antagonist on the ligand-receptor interaction
  - Description
  - Usage
  - Arguments

Modeling the effect of antagonist on the ligand-receptor interaction

the cofactor_input from CellChatDB

a factor defining the cell groups

the index of antagonist in the database

a parameter in Hill function

the function for computing mean expression per group

**Examples:**

Example 1 (unknown):
```unknown
computeExprGroup_antagonist(
  data.use,
  pairLRsig,
  cofactor_input,
  group,
  index.antagonist,
  Kh,
  FunMean,
  n
)
```

Example 2 (R):
```R
computeExprGroup_antagonist(
  data.use,
  pairLRsig,
  cofactor_input,
  group,
  index.antagonist,
  Kh,
  FunMean,
  n
)
```

Example 3 (unknown):
```unknown
cofactor_input
```

Example 4 (unknown):
```unknown
index.antagonist
```

---

## R: Update and re-order the cell group names after running...

**URL:** http://127.0.0.1:9160/man_html/updateClusterLabels.html

**Contents:**
- Update and re-order the cell group names after running 'computeCommunProb'
  - Description
  - Usage
  - Arguments
  - Value

Update and re-order the cell group names after running 'computeCommunProb'

A vector defining old cell group labels in 'object@idents'; Default = NULL, which will use 'levels(object@idents)'

A vector defining new cell group labels to rename

reset order of cell group labels

assign a name of the new labels, which will be the column name of new labels in 'object@meta'

An updated CellChat object

**Examples:**

Example 1 (unknown):
```unknown
updateClusterLabels(
  object,
  old.cluster.name = NULL,
  new.cluster.name = NULL,
  new.order = NULL,
  new.cluster.metaname = "new.labels"
)
```

Example 2 (R):
```R
updateClusterLabels(
  object,
  old.cluster.name = NULL,
  new.cluster.name = NULL,
  new.order = NULL,
  new.cluster.metaname = "new.labels"
)
```

Example 3 (unknown):
```unknown
old.cluster.name
```

Example 4 (unknown):
```unknown
new.cluster.name
```

Example 5 (unknown):
```unknown
new.cluster.metaname
```

---

## R: Row-normalize a sparse, symmetric matrix (using the l1 norm)...

**URL:** http://127.0.0.1:9160/man_html/l1NormalizeRows.html

**Contents:**
- Row-normalize a sparse, symmetric matrix (using the l1 norm) so that each row sums to 1.
  - Description
  - Usage
  - Arguments
  - Value

Row-normalize a sparse, symmetric matrix (using the l1 norm) so that each row sums to 1.

row-normalized sparse matrix object

**Examples:**

Example 1 (unknown):
```unknown
l1NormalizeRows(A)
```

Example 2 (R):
```R
l1NormalizeRows(A)
```

---

## R: Visualize the inferred signaling network of signaling...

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

## R: Bar plot for dataframe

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

## R: Add the cell information into meta slot

**URL:** http://127.0.0.1:9160/man_html/addMeta.html

**Contents:**
- Add the cell information into meta slot
  - Description
  - Usage
  - Arguments

Add the cell information into meta slot

cell information to be added

the name of column to be assigned

**Examples:**

Example 1 (unknown):
```unknown
addMeta(object, meta, meta.name = NULL)
```

Example 2 (R):
```R
addMeta(object, meta, meta.name = NULL)
```

---

## R: Hierarchy plot of cell-cell communication sending to cell...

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

## R: Classification learning of the signaling networks

**URL:** http://127.0.0.1:9160/man_html/netClustering.html

**Contents:**
- Classification learning of the signaling networks
  - Description
  - Usage
  - Arguments

Classification learning of the signaling networks

the slot name of object that is used to compute centrality measures of signaling networks

"functional","structural"

a numerical vector giving the datasets for comparison. No need to define for a single dataset. Default are all datasets when object is a merged object

the number of signaling groups when running kmeans

the methods for clustering: "kmeans" or "spectral"

whether showing the eigenspectrum for inferring number of clusters; Default will save the plot

add a unique figure id when saving the plot

whether doing parallel when inferring the number of signaling groups when running kmeans

number of workers when doing parallel

the number of eigenvalues used when doing spectral clustering

**Examples:**

Example 1 (unknown):
```unknown
netClustering(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  comparison = NULL,
  k = NULL,
  methods = "kmeans",
  do.plot = TRUE,
  fig.id = NULL,
  do.parallel = TRUE,
  nCores = 4,
  k.eigen = NULL
)
```

Example 2 (R):
```R
netClustering(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  comparison = NULL,
  k = NULL,
  methods = "kmeans",
  do.plot = TRUE,
  fig.id = NULL,
  do.parallel = TRUE,
  nCores = 4,
  k.eigen = NULL
)
```

Example 3 (unknown):
```unknown
do.parallel
```

---

## R: Compute the Tukey's trimean

**URL:** http://127.0.0.1:9160/man_html/triMean.html

**Contents:**
- Compute the Tukey's trimean
  - Description
  - Usage
  - Arguments

Compute the Tukey's trimean

**Examples:**

Example 1 (unknown):
```unknown
triMean(x, na.rm = TRUE)
```

Example 2 (R):
```R
triMean(x, na.rm = TRUE)
```

---

## R: show method for CellChat

**URL:** http://127.0.0.1:9160/man_html/show-CellChat-method.html

**Contents:**
- show method for CellChat
  - Description
  - Usage
  - Arguments

show method for CellChat

**Examples:**

Example 1 (unknown):
```unknown
## S4 method for signature 'CellChat'
show(object)
```

Example 2 (R):
```R
## S4 method for signature 'CellChat'
show(object)
```

---

## R: Heatmap showing the centrality scores/importance of cell...

**URL:** http://127.0.0.1:9160/man_html/netAnalysis_signalingRole_network.html

**Contents:**
- Heatmap showing the centrality scores/importance of cell groups as senders, receivers, mediators and influencers in a single intercellular communication network
  - Description
  - Usage
  - Arguments

Heatmap showing the centrality scores/importance of cell groups as senders, receivers, mediators and influencers in a single intercellular communication network

a character vector giving the name of signaling networks

the slot name of object that is used to compute centrality measures of signaling networks

centrality measures to show

the names of centrality measures to show

the character vector defining the color of each cell group

a color name in brewer.pal

font size of the title

whether cluster columns

**Examples:**

Example 1 (unknown):
```unknown
netAnalysis_signalingRole_network(
  object,
  signaling,
  slot.name = "netP",
  measure = c("outdeg", "indeg", "flowbet", "info"),
  measure.name = c("Sender", "Receiver", "Mediator", "Influencer"),
  color.use = NULL,
  color.heatmap = "BuGn",
  width = 6.5,
  height = 1.4,
  font.size = 8,
  font.size.title = 10,
  cluster.rows = FALSE,
  cluster.cols = FALSE
)
```

Example 2 (R):
```R
netAnalysis_signalingRole_network(
  object,
  signaling,
  slot.name = "netP",
  measure = c("outdeg", "indeg", "flowbet", "info"),
  measure.name = c("Sender", "Receiver", "Mediator", "Influencer"),
  color.use = NULL,
  color.heatmap = "BuGn",
  width = 6.5,
  height = 1.4,
  font.size = 8,
  font.size.title = 10,
  cluster.rows = FALSE,
  cluster.cols = FALSE
)
```

Example 3 (unknown):
```unknown
measure.name
```

Example 4 (unknown):
```unknown
color.heatmap
```

Example 5 (unknown):
```unknown
font.size.title
```

Example 6 (unknown):
```unknown
cluster.rows
```

Example 7 (unknown):
```unknown
cluster.cols
```

---

## R: 2D visualization of differential outgoing and incoming...

**URL:** http://127.0.0.1:9160/man_html/netAnalysis_signalingChanges_scatter.html

**Contents:**
- 2D visualization of differential outgoing and incoming signaling associated with one cell group
  - Description
  - Usage
  - Arguments
  - Value

Positive values indicate the increase in the second dataset while negative values indicate the increase in the first dataset

A merged CellChat object of a list of CellChat objects

the cell group names of interest. Should be one of 'levels(object@idents$joint)'

a vector with three elements: the first is for coloring shared pathways, the second is for specific pathways in the first dataset, and the third is for specific pathways in the second dataset

an index vector giving the two datasets for comparison

a char vector containing signaling pathway names. signaling = NULL: Signaling role analysis on the aggregated cell-cell communication network from all signaling pathways

a char vector giving the signaling names to show when labeling each point

the fraction of signaling pathways to label

signaling pathways to exclude when plotting

set x-Axis and y-Axis Limits for zoom into the plot. e.g., xlims = c(-0.05, 0.1), ylims = c(-0.01, 0.035)

the slot name of object

the size of the symbol

font size of the text

The measure used as x-axis. This measure should be one of 'names(slot(object, slot.name)$centr[[1]])' computed from 'netAnalysis_computeCentrality'

Default = "outdeg" is the weighted outgoing links (i.e., Outgoing interaction strength). If setting as "outdeg_unweighted", it represents the total number of outgoing signaling.

The measure used as y-axis. This measure should be one of 'names(slot(object, slot.name)$centr[[1]])' computed from 'netAnalysis_computeCentrality'

Default = "indeg" is the weighted incoming links (i.e., Incoming interaction strength). If setting as "indeg_unweighted", it represents the total number of incoming signaling.

main title of the plot

font size of the text

font size of the title

whether show the legend

whether show the axes

**Examples:**

Example 1 (python):
```python
netAnalysis_signalingChanges_scatter(
  object,
  idents.use,
  color.use = c("grey10", "#F8766D", "#00BFC4"),
  comparison = c(1, 2),
  signaling = NULL,
  signaling.label = NULL,
  top.label = 1,
  signaling.exclude = NULL,
  xlims = NULL,
  ylims = NULL,
  slot.name = "netP",
  dot.size = 2.5,
  point.shape = c(21, 22, 24, 23),
  label.size = 3,
  dot.alpha = 0.6,
  x.measure = "outdeg",
  y.measure = "indeg",
  xlabel = "Differential outgoing interaction strength",
  ylabel = "Differential incoming interaction strength",
  title = NULL,
  font.size = 10,
  font.size.title = 10,
  do.label = T,
  show.legend = T,
  show.axes = T
)
```

Example 2 (R):
```R
netAnalysis_signalingChanges_scatter(
  object,
  idents.use,
  color.use = c("grey10", "#F8766D", "#00BFC4"),
  comparison = c(1, 2),
  signaling = NULL,
  signaling.label = NULL,
  top.label = 1,
  signaling.exclude = NULL,
  xlims = NULL,
  ylims = NULL,
  slot.name = "netP",
  dot.size = 2.5,
  point.shape = c(21, 22, 24, 23),
  label.size = 3,
  dot.alpha = 0.6,
  x.measure = "outdeg",
  y.measure = "indeg",
  xlabel = "Differential outgoing interaction strength",
  ylabel = "Differential incoming interaction strength",
  title = NULL,
  font.size = 10,
  font.size.title = 10,
  do.label = T,
  show.legend = T,
  show.axes = T
)
```

Example 3 (unknown):
```unknown
signaling.label
```

Example 4 (unknown):
```unknown
signaling.exclude
```

Example 5 (python):
```python
point.shape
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

## R: Add a reduced space of the data into CellChat object

**URL:** http://127.0.0.1:9160/man_html/addReduction.html

**Contents:**
- Add a reduced space of the data into CellChat object
  - Description
  - Usage
  - Arguments
  - Examples

Add a reduced space of the data into CellChat object

CellChat object from a single dataset

A data frame (rows are cells with rownames) consisting of a low-dimensional space for visualization

A char name of the reduction method for the input 'dr'

A Seurat object with the reduced space of the data

A char name of the reduction method to use when taking 'seu.obj' as input. By default, all reduced space in 'seu.obj' will be added in 'object@dr'

Whether to force to add a new reduced space when a reduced space exists in 'object@dr'

**Examples:**

Example 1 (unknown):
```unknown
addReduction(
  object,
  dr = NULL,
  dr.name = NULL,
  seu.obj = NULL,
  dr.use = NULL,
  force.add = FALSE
)
```

Example 2 (R):
```R
addReduction(
  object,
  dr = NULL,
  dr.name = NULL,
  seu.obj = NULL,
  dr.use = NULL,
  force.add = FALSE
)
```

Example 3 (unknown):
```unknown
## Not run: 
cellChat <- addReduction(object = cellchat, dr = cell.embeddings, dr.name = "umap")

cellChat <- addReduction(object = cellchat, seu.obj = seu.obj)

## End(Not run)
```

Example 4 (R):
```R
## Not run: 
cellChat <- addReduction(object = cellchat, dr = cell.embeddings, dr.name = "umap")

cellChat <- addReduction(object = cellchat, seu.obj = seu.obj)

## End(Not run)
```

---

## R: Compute signaling network similarity for any pair of datasets

**URL:** http://127.0.0.1:9160/man_html/computeNetSimilarityPairwise.html

**Contents:**
- Compute signaling network similarity for any pair of datasets
  - Description
  - Usage
  - Arguments

Compute signaling network similarity for any pair of datasets

A merged CellChat object

the slot name of object that is used to compute centrality measures of signaling networks

"functional","structural"

a numerical vector giving the datasets for comparison

the number of nearest neighbors

the fraction (0 to 0.25) of interactions to be trimmed before computing network similarity

**Examples:**

Example 1 (unknown):
```unknown
computeNetSimilarityPairwise(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  comparison = NULL,
  k = NULL,
  thresh = NULL
)
```

Example 2 (R):
```R
computeNetSimilarityPairwise(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  comparison = NULL,
  k = NULL,
  thresh = NULL
)
```

---

## R: Mapping the differential expressed genes (DEG) information...

**URL:** http://127.0.0.1:9160/man_html/netMappingDEG.html

**Contents:**
- Mapping the differential expressed genes (DEG) information onto the inferred cell-cell communications
  - Description
  - Usage
  - Arguments
  - Value

This function returns a data frame consisting of all the inferred cell-cell communications with mapped DEG information

a char name used for extracting the DEG in 'object@var.features[[features.name]]'

variable.all = TRUE will compute the c("pvalues", "logFC", "pct.1", "pct.2") for a ligand/receptor complex using the mean value of its all subunits, that is requiring all subunits of the complex are differential expressed; variable.all = FALSE will compute the minimum value of "pvalues" and maximum value of c("logFC", "pct.1", "pct.2") among the subunits, that is only requiring that any one of the subunits of the complex is differential expressed.

threshold of the p-value for determining significant interaction

a data frame of the inferred cell-cell communications, consisting of source, target, interaction_name, pathway_name, prob and other CellChatDB information as well as DEG information

**Examples:**

Example 1 (unknown):
```unknown
netMappingDEG(object, features.name, variable.all = TRUE, thresh = 0.05)
```

Example 2 (R):
```R
netMappingDEG(object, features.name, variable.all = TRUE, thresh = 0.05)
```

Example 3 (unknown):
```unknown
features.name
```

Example 4 (unknown):
```unknown
variable.all
```

---

## R: Merge CellChat objects

**URL:** http://127.0.0.1:9160/man_html/mergeCellChat.html

**Contents:**
- Merge CellChat objects
  - Description
  - Usage
  - Arguments

Merge CellChat objects

A list of multiple CellChat objects

A vector containing the name of each dataset

whether merging the data for ALL genes. Default only merges the data of signaling genes

whether prefix cell names

**Examples:**

Example 1 (unknown):
```unknown
mergeCellChat(
  object.list,
  add.names = NULL,
  merge.data = FALSE,
  cell.prefix = FALSE
)
```

Example 2 (R):
```R
mergeCellChat(
  object.list,
  add.names = NULL,
  merge.data = FALSE,
  cell.prefix = FALSE
)
```

Example 3 (unknown):
```unknown
object.list
```

Example 4 (unknown):
```unknown
cell.prefix
```

---

## R: Visualization of (differential) number of interactions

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

## R: Subset CellChatDB databse by only including interactions of...

**URL:** http://127.0.0.1:9160/man_html/subsetDB.html

**Contents:**
- Subset CellChatDB databse by only including interactions of interest
  - Description
  - Usage
  - Arguments

Subset CellChatDB databse by only including interactions of interest

a character vector, which is a subset of c("Secreted Signaling","ECM-Receptor","Cell-Cell Contact","Non-protein Signaling"); Setting search = NULL & non_protein = FALSE will return all signaling except for "Non-protein Signaling".

When 'key' is a vector, the 'search' should be a list with the size being 'length(key)', where each element is a character vector.

a character vector and each element should be one of the column names of the interaction_input from CellChatDB.

whether to use the non-protein signaling for CellChat analysis. By default, non_protein = FALSE because most of non-protein signaling are the special synaptic signaling interactions that can only be used when inferring neuron-neuron communication.

**Examples:**

Example 1 (unknown):
```unknown
subsetDB(CellChatDB, search = c(), key = "annotation", non_protein = FALSE)
```

Example 2 (R):
```R
subsetDB(CellChatDB, search = c(), key = "annotation", non_protein = FALSE)
```

Example 3 (unknown):
```unknown
non_protein
```

---

## R: The key slots used in the CellChat object are described...

**URL:** http://127.0.0.1:9160/man_html/CellChat-class.html

**Contents:**
- The key slots used in the CellChat object are described below.
  - Description
  - Slots

The key slots used in the CellChat object are described below.

raw count data matrix

normalized data matrix for CellChat analysis (Genes should be in rows and cells in columns)

a subset of normalized matrix only containing signaling genes

a list of information of spatial transcriptomics data

a three-dimensional array P (K×K×N), where K is the number of cell groups and N is the number of ligand-receptor pairs. Each row of P indicates the communication probability originating from the sender cell group to other cell groups.

a three-dimensional array representing cel-cell communication networks on a signaling pathway level

ligand-receptor interaction database used in the analysis (a subset of CellChatDB)

a list of information related with ligand-receptor pairs

data frame storing the information associated with each cell

a factor defining the cell identity used for all analysis. It becomes a list for a merged CellChat object

A list: one element is a vector consisting of the identified over-expressed signaling genes; one element is a data frame returned from the differential expression analysis

List of the reduced 2D coordinates, one per method, e.g., umap/tsne/dm

List of miscellaneous data, such as parameters used throughout analysis, and a indicator whether the CellChat object is a single or merged

**Examples:**

Example 1 (unknown):
```unknown
data.signaling
```

Example 2 (unknown):
```unknown
data.smooth
```

Example 3 (unknown):
```unknown
var.features
```

---

## R: Subset the expression data of signaling genes for saving...

**URL:** http://127.0.0.1:9160/man_html/subsetData.html

**Contents:**
- Subset the expression data of signaling genes for saving computation cost
  - Description
  - Usage
  - Arguments
  - Value

Subset the expression data of signaling genes for saving computation cost

default = NULL: subset the expression data of signaling genes in CellChatDB.use

An updated CellChat object by assigning a subset of the data into the slot 'data.signaling'

**Examples:**

Example 1 (unknown):
```unknown
subsetData(object, features = NULL)
```

Example 2 (R):
```R
subsetData(object, features = NULL)
```

---

## R: Dot plots showing the associations of latent patterns with...

**URL:** http://127.0.0.1:9160/man_html/netAnalysis_dot.html

**Contents:**
- Dot plots showing the associations of latent patterns with cell groups and ligand-receptor pairs or signaling pathways
  - Description
  - Usage
  - Arguments

Using a contribution score of each cell group to each signaling pathway computed by multiplying W by H obtained from 'identifyCommunicationPatterns', we constructed a dot plot in which the dot size is proportion to the contribution score to show association between cell group and their enriched signaling pathways.

the slot name of object that is used to compute centrality measures of signaling networks

"outgoing" or "incoming"

the threshold for filtering out weak links. Default is 1/R where R is the number of latent patterns. We set the elements in W and H to be zero if they are less than 'cutoff'.

the character vector defining the color of each cell group

the character vector defining the signaling to show

the character vector defining the cell group to show

the shape of the symbol: 21 for circle and 22 for square

a range defining the size of the symbol

font size of the text

font size of the title

**Examples:**

Example 1 (unknown):
```unknown
netAnalysis_dot(
  object,
  slot.name = "netP",
  pattern = c("outgoing", "incoming"),
  cutoff = NULL,
  color.use = NULL,
  pathway.show = NULL,
  group.show = NULL,
  shape = 21,
  dot.size = c(1, 3),
  dot.alpha = 1,
  main.title = NULL,
  font.size = 10,
  font.size.title = 12
)
```

Example 2 (R):
```R
netAnalysis_dot(
  object,
  slot.name = "netP",
  pattern = c("outgoing", "incoming"),
  cutoff = NULL,
  color.use = NULL,
  pathway.show = NULL,
  group.show = NULL,
  shape = 21,
  dot.size = c(1, 3),
  dot.alpha = 1,
  main.title = NULL,
  font.size = 10,
  font.size.title = 12
)
```

Example 3 (unknown):
```unknown
pathway.show
```

Example 4 (unknown):
```unknown
font.size.title
```

---

## R: Generate colors from a customed color palette

**URL:** http://127.0.0.1:9160/man_html/scPalette.html

**Contents:**
- Generate colors from a customed color palette
  - Description
  - Usage
  - Arguments
  - Value

Generate colors from a customed color palette

A color palette for plotting

**Examples:**

Example 1 (unknown):
```unknown
scPalette(n)
```

Example 2 (R):
```R
scPalette(n)
```

---

## R: Downsampling single cell data using geometric sketching...

**URL:** http://127.0.0.1:9160/man_html/sketchData.html

**Contents:**
- Downsampling single cell data using geometric sketching algorithm
  - Description
  - Usage
  - Arguments
  - Value

USERs need to install the python package 'pip install geosketch' (https://github.com/brianhie/geosketch)

A data matrix (should have row names; samples in rows, features in columns) or a Seurat object.

When object is a PCA or UMAP space, please set 'do.PCA = FALSE'

When object is a data matrix (cells in rows and genes in columns), it is better to use the highly variable genes. PCA will be done on this input data matrix.

the percent of data to sketch

A vector of identity classes to keep for sketching

whether doing PCA on the input data

the number of components to use

A vector of cell names to use for downsampling

**Examples:**

Example 1 (unknown):
```unknown
sketchData(object, percent, idents = NULL, do.PCA = TRUE, dimPC = 30)
```

Example 2 (R):
```R
sketchData(object, percent, idents = NULL, do.PCA = TRUE, dimPC = 30)
```

---

## R: ggplot theme in CellChat

**URL:** http://127.0.0.1:9160/man_html/CellChat_theme_opts.html

**Contents:**
- ggplot theme in CellChat
  - Description
  - Usage

ggplot theme in CellChat

**Examples:**

Example 1 (unknown):
```unknown
CellChat_theme_opts()
```

Example 2 (R):
```R
CellChat_theme_opts()
```

---

## R: Scale a data matrix

**URL:** http://127.0.0.1:9160/man_html/scaleMat.html

**Contents:**
- Scale a data matrix
  - Description
  - Usage
  - Arguments

the method to scale the data

**Examples:**

Example 1 (unknown):
```unknown
scaleMat(x, scale, na.rm = TRUE)
```

Example 2 (R):
```R
scaleMat(x, scale, na.rm = TRUE)
```

---

## R: Modeling the effect of agonist on the ligand-receptor...

**URL:** http://127.0.0.1:9160/man_html/computeExprGroup_agonist.html

**Contents:**
- Modeling the effect of agonist on the ligand-receptor interaction
  - Description
  - Usage
  - Arguments

Modeling the effect of agonist on the ligand-receptor interaction

the cofactor_input from CellChatDB

a factor defining the cell groups

the index of agonist in the database

a parameter in Hill function

the function for computing mean expression per group

**Examples:**

Example 1 (unknown):
```unknown
computeExprGroup_agonist(
  data.use,
  pairLRsig,
  cofactor_input,
  group,
  index.agonist,
  Kh,
  FunMean,
  n
)
```

Example 2 (R):
```R
computeExprGroup_agonist(
  data.use,
  pairLRsig,
  cofactor_input,
  group,
  index.agonist,
  Kh,
  FunMean,
  n
)
```

Example 3 (unknown):
```unknown
cofactor_input
```

Example 4 (unknown):
```unknown
index.agonist
```

---

## R: River plot showing the associations of latent patterns with...

**URL:** http://127.0.0.1:9160/man_html/netAnalysis_river.html

**Contents:**
- River plot showing the associations of latent patterns with cell groups and ligand-receptor pairs or signaling pathways
  - Description
  - Usage
  - Arguments
  - Details

River (alluvial) plot shows the correspondence between the inferred latent patterns and cell groups as well as ligand-receptor pairs or signaling pathways.

the slot name of object: “netP” or “net”. Use “netP” to analyze cell-cell communication at the level of signaling pathways, and “net” to analyze cell-cell communication at the level of ligand-receptor pairs.

"outgoing" or "incoming"

the threshold for filtering out weak links

a vector giving the index or the name of source cell groups of interest

a vector giving the index or the name of target cell groups of interest

a character vector giving the name of signaling pathways of interest

the character vector defining the color of each cell group

the character vector defining the color of each pattern

the character vector defining the color of each signaling

whether reorder the cell groups or signaling according to their similarity

font size of the text

font size of the title

The thickness of the flow indicates the contribution of the cell group or signaling pathway to each latent pattern. The height of each pattern is proportional to the number of its associated cell groups or signaling pathways.

Outgoing patterns reveal how the sender cells coordinate with each other as well as how they coordinate with certain signaling pathways to drive communication.

Incoming patterns show how the target cells coordinate with each other as well as how they coordinate with certain signaling pathways to respond to incoming signaling.

**Examples:**

Example 1 (unknown):
```unknown
netAnalysis_river(
  object,
  slot.name = "netP",
  pattern = c("outgoing", "incoming"),
  cutoff = 0.5,
  sources.use = NULL,
  targets.use = NULL,
  signaling = NULL,
  color.use = NULL,
  color.use.pattern = NULL,
  color.use.signaling = "grey50",
  do.order = FALSE,
  main.title = NULL,
  font.size = 2.5,
  font.size.title = 12
)
```

Example 2 (R):
```R
netAnalysis_river(
  object,
  slot.name = "netP",
  pattern = c("outgoing", "incoming"),
  cutoff = 0.5,
  sources.use = NULL,
  targets.use = NULL,
  signaling = NULL,
  color.use = NULL,
  color.use.pattern = NULL,
  color.use.signaling = "grey50",
  do.order = FALSE,
  main.title = NULL,
  font.size = 2.5,
  font.size.title = 12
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
color.use.pattern
```

Example 6 (unknown):
```unknown
color.use.signaling
```

Example 7 (unknown):
```unknown
font.size.title
```

---

## R: Visualize the inferred signaling network of individual L-R...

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

## R: Plot pie chart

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

## R: Find the enriched signaling according to the genes (e.g.DEGs)...

**URL:** http://127.0.0.1:9160/man_html/findEnrichedSignaling.html

**Contents:**
- Find the enriched signaling according to the genes (e.g.DEGs) and cell groups of interest
  - Description
  - Usage
  - Arguments
  - Value
  - Examples

Find the enriched signaling according to the genes (e.g.DEGs) and cell groups of interest

a vector giving the genes of interest

a vector giving the names of cell groups of interest. If idents = NULL, it returns signaling according to the input features.

"both", "outgoing" or "incoming"

threshold of the p-value for determining significant interaction

a dataframe of the cell-cell communication associated with the input features.

**Examples:**

Example 1 (unknown):
```unknown
findEnrichedSignaling(
  object,
  features,
  idents = NULL,
  pattern = c("both", "outgoing", "incoming"),
  thresh = 0.05
)
```

Example 2 (R):
```R
findEnrichedSignaling(
  object,
  features,
  idents = NULL,
  pattern = c("both", "outgoing", "incoming"),
  thresh = 0.05
)
```

Example 3 (unknown):
```unknown
## Not run: 
# find all the significant outgoing signaling according to the features and cell groups of interest
df <- findEnrichedSignaling(object, features = c("CCL19", "CXCL12"), idents = c("Inflam. FIB", "COL11A1+ FIB"), pattern ="outgoing")

## End(Not run)
```

Example 4 (R):
```R
## Not run: 
# find all the significant outgoing signaling according to the features and cell groups of interest
df <- findEnrichedSignaling(object, features = c("CCL19", "CXCL12"), idents = c("Inflam. FIB", "COL11A1+ FIB"), pattern ="outgoing")

## End(Not run)
```

---

## R: Identify all the significant interactions (L-R pairs) and...

**URL:** http://127.0.0.1:9160/man_html/extractEnrichedLR.html

**Contents:**
- Identify all the significant interactions (L-R pairs) and related signaling genes for a given signaling pathway
  - Description
  - Usage
  - Arguments
  - Value

Identify all the significant interactions (L-R pairs) and related signaling genes for a given signaling pathway

a char vector containing signaling pathway names for searching

whether return the related signaling genes of enriched L-R pairs

whether only return the identified enriched signaling genes in the database. Default = TRUE, returning the significantly enriched signaling interactions

threshold of the p-value for determining significant interaction

a dataframe with gene official symbol (there should be one column named 'Symbol')

signaling complex information from CellChatDB

The returned value depends on the input argument:

When 'geneLR.return = FALSE', it returns a data frame containing the significant interactions (L-R pairs)

When 'geneLR.return = TRUE', it returns a list, the first element is a data frame containing the significant interactions (L-R pairs), and the second is a vector containing the related signaling genes of enriched L-R pairs, which can be used for examining the gene expression pattern using the function plotGeneExpression

**Examples:**

Example 1 (unknown):
```unknown
extractEnrichedLR(
  object,
  signaling,
  geneLR.return = FALSE,
  enriched.only = TRUE,
  thresh = 0.05,
  geneInfo = NULL,
  complex_input = NULL
)
```

Example 2 (R):
```R
extractEnrichedLR(
  object,
  signaling,
  geneLR.return = FALSE,
  enriched.only = TRUE,
  thresh = 0.05,
  geneInfo = NULL,
  complex_input = NULL
)
```

Example 3 (unknown):
```unknown
geneLR.return
```

Example 4 (unknown):
```unknown
enriched.only
```

Example 5 (unknown):
```unknown
complex_input
```

Example 6 (unknown):
```unknown
plotGeneExpression
```

---

## R: 2D visualization of dominant senders (sources) and receivers...

**URL:** http://127.0.0.1:9160/man_html/netAnalysis_signalingRole_scatter.html

**Contents:**
- 2D visualization of dominant senders (sources) and receivers (targets)
  - Description
  - Usage
  - Arguments
  - Value

This scatter plot shows the dominant senders (sources) and receivers (targets) in a 2D space. x-axis and y-axis are respectively the total outgoing or incoming communication probability associated with each cell group. Dot size is proportional to the number of inferred links (both outgoing and incoming) associated with each cell group. Dot colors indicate different cell groups. Dot shapes indicate different categories of cell groups if 'group“ is defined.

a char vector containing signaling pathway names. signaling = NULL: signaling role analysis on the aggregated cell-cell communication network from all signaling pathways

defining the color for each cell group

the slot name of object that is used to compute centrality measures of signaling networks

a vector to categorize the cell groups, e.g., categorize the cell groups into two major categories: immune cells and fibroblasts

the Minmum/maximum weight, which is useful to control the dot size when comparing multiple datasets

a range defining the size of the symbol

point shape when group is not NULL

font size of the text

The measure used as x-axis. This measure should be one of 'names(slot(object, slot.name)$centr[[1]])' computed from 'netAnalysis_computeCentrality'

Default = "outdeg" is the weighted outgoing links (i.e., outgoing interaction strength). If setting as "outdeg_unweighted", it represents the total number of outgoing signaling.

The measure used as y-axis. This measure should be one of 'names(slot(object, slot.name)$centr[[1]])' computed from 'netAnalysis_computeCentrality'

Default = "indeg" is the weighted incoming links (i.e., incoming interaction strength). If setting as "indeg_unweighted", it represents the total number of incoming signaling.

main title of the plot

font size of the text

font size of the title

whether show the legend

whether show the axes

**Examples:**

Example 1 (python):
```python
netAnalysis_signalingRole_scatter(
  object,
  signaling = NULL,
  color.use = NULL,
  slot.name = "netP",
  group = NULL,
  weight.MinMax = NULL,
  dot.size = c(2, 6),
  point.shape = c(21, 22, 24, 23, 25, 8, 3),
  label.size = 3,
  dot.alpha = 0.6,
  x.measure = "outdeg",
  y.measure = "indeg",
  xlabel = "Outgoing interaction strength",
  ylabel = "Incoming interaction strength",
  title = NULL,
  font.size = 10,
  font.size.title = 10,
  do.label = T,
  show.legend = T,
  show.axes = T
)
```

Example 2 (R):
```R
netAnalysis_signalingRole_scatter(
  object,
  signaling = NULL,
  color.use = NULL,
  slot.name = "netP",
  group = NULL,
  weight.MinMax = NULL,
  dot.size = c(2, 6),
  point.shape = c(21, 22, 24, 23, 25, 8, 3),
  label.size = 3,
  dot.alpha = 0.6,
  x.measure = "outdeg",
  y.measure = "indeg",
  xlabel = "Outgoing interaction strength",
  ylabel = "Incoming interaction strength",
  title = NULL,
  font.size = 10,
  font.size.title = 10,
  do.label = T,
  show.legend = T,
  show.axes = T
)
```

Example 3 (unknown):
```unknown
weight.MinMax
```

Example 4 (python):
```python
point.shape
```

Example 5 (unknown):
```unknown
font.size.title
```

Example 6 (unknown):
```unknown
show.legend
```

---

## R: Visualization of network using heatmap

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

## R: Smooth the gene expression data

**URL:** http://127.0.0.1:9160/man_html/smoothData.html

**Contents:**
- Smooth the gene expression data
  - Description
  - Usage
  - Arguments
  - Details
  - Value

A diffusion process is used to smooth genes’ expression values based on their neighbors’ defined in a high-confidence experimentally validated protein-protein network.

When method = "netSmooth", smoothing a gene’s expression values based on its neighbors defined in a high-confidence experimentally validated protein-protein network.

adjacency matrix of protein-protein interaction network to use

numeric in [0,1] alpha = 0: no smoothing; a larger value alpha results in increasing levels of smoothing.

how to normalize the adjacency matrix possible values are 'rows' (in-degree) and 'columns' (out-degree)

This function is useful when analyzing single-cell data with shallow sequencing depth because the projection reduces the dropout effects of signaling genes, in particular for possible zero expression of subunits of ligands/receptors

a smoothed gene expression matrix

**Examples:**

Example 1 (unknown):
```unknown
smoothData(
  object,
  method = c("netSmooth"),
  adj = NULL,
  alpha = 0.5,
  normalizeAdjMatrix = c("rows", "columns")
)
```

Example 2 (R):
```R
smoothData(
  object,
  method = c("netSmooth"),
  adj = NULL,
  alpha = 0.5,
  normalizeAdjMatrix = c("rows", "columns")
)
```

Example 3 (unknown):
```unknown
normalizeAdjMatrix
```

---

## R: Generate a Shiny App for interactive exploration of...

**URL:** http://127.0.0.1:9160/man_html/runCellChatApp.html

**Contents:**
- Generate a Shiny App for interactive exploration of CellChat's outputs
  - Description
  - Usage
  - Arguments
  - Value

Generate a Shiny App for interactive exploration of CellChat's outputs

Other parameters of 'shinyApp' function from shiny R package

A Shiny app object on the basis of one CellChat object

**Examples:**

Example 1 (unknown):
```unknown
runCellChatApp(object, ...)
```

Example 2 (R):
```R
runCellChatApp(object, ...)
```

---

## R: Extract L-R pairs associated with a given gene set

**URL:** http://127.0.0.1:9160/man_html/extractLRfromGenes.html

**Contents:**
- Extract L-R pairs associated with a given gene set
  - Description
  - Usage
  - Arguments

Extract L-R pairs associated with a given gene set

one of the CellChatDB databases (e.g., CellChatDB.human, CellChatDB.mouse...)

**Examples:**

Example 1 (unknown):
```unknown
extractLRfromGenes(geneSet, db)
```

Example 2 (R):
```R
extractLRfromGenes(geneSet, db)
```

---

## R: Bar plot for average gene expression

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

## R: Compute Centrality measures for a signaling network

**URL:** http://127.0.0.1:9160/man_html/computeCentralityLocal.html

**Contents:**
- Compute Centrality measures for a signaling network
  - Description
  - Usage
  - Arguments

Compute Centrality measures for a signaling network

compute the centrality measures on a specific signaling network given by a 2 or 3 dimemsional array net

**Examples:**

Example 1 (unknown):
```unknown
computeCentralityLocal(net)
```

Example 2 (R):
```R
computeCentralityLocal(net)
```

---

## R: Rank the similarity of the shared signaling pathways based on...

**URL:** http://127.0.0.1:9160/man_html/rankSimilarity.html

**Contents:**
- Rank the similarity of the shared signaling pathways based on their joint manifold learning
  - Description
  - Usage
  - Arguments

Rank the similarity of the shared signaling pathways based on their joint manifold learning

the slot name of object that is used to compute centrality measures of signaling networks

"functional","structural"

a numerical vector giving the datasets for comparison. This should be the same as 'comparison' in 'computeNetSimilarityPairwise'

a numerical vector with two elements giving the datasets for comparison.

If there are more than 2 datasets defined in 'comparison1', 'comparison2' can be defined to indicate which two datasets used for computing the distance. e.g., comparison2 = c(1,3) indicates the first and third datasets defined in 'comparison1' will be used for comparison.

main title of the plot

the width of bar plot

**Examples:**

Example 1 (unknown):
```unknown
rankSimilarity(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  comparison1 = NULL,
  comparison2 = c(1, 2),
  x.rotation = 90,
  title = NULL,
  color.use = NULL,
  bar.w = NULL,
  font.size = 8
)
```

Example 2 (R):
```R
rankSimilarity(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  comparison1 = NULL,
  comparison2 = c(1, 2),
  x.rotation = 90,
  title = NULL,
  color.use = NULL,
  bar.w = NULL,
  font.size = 8
)
```

Example 3 (unknown):
```unknown
comparison1
```

Example 4 (unknown):
```unknown
comparison2
```

---

## R: Ligand-receptor interactions in CellChat database for human

**URL:** http://127.0.0.1:9160/man_html/CellChatDB.human.html

**Contents:**
- Ligand-receptor interactions in CellChat database for human
  - Description
  - Usage
  - Format
  - Source

The ligand-receptor interaction database curated in CellChat tool

A list includes the ligand-receptor interactions

https://github.com/sqjin/CellChat/

**Examples:**

Example 1 (unknown):
```unknown
CellChatDB.human
```

Example 2 (R):
```R
CellChatDB.human
```

---

## R: Zoom into the 2D visualization of the joint manifold learning...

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

## R: Spatial plot of cell-cell communication network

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

## R: Compute the expression of complex in individual cells using...

**URL:** http://127.0.0.1:9160/man_html/computeExpr_complex.html

**Contents:**
- Compute the expression of complex in individual cells using geometric mean
  - Description
  - Usage
  - Arguments

Compute the expression of complex in individual cells using geometric mean

the complex_input from CellChatDB

data matrix (row are genes and columns are cells or cell groups)

**Examples:**

Example 1 (unknown):
```unknown
computeExpr_complex(complex_input, data.use, complex)
```

Example 2 (R):
```R
computeExpr_complex(complex_input, data.use, complex)
```

Example 3 (unknown):
```unknown
complex_input
```

---

## R: Chord diagram for visualizing cell-cell communication for a...

**URL:** http://127.0.0.1:9160/man_html/netVisual_chord_cell.html

**Contents:**
- Chord diagram for visualizing cell-cell communication for a signaling pathway
  - Description
  - Usage
  - Arguments
  - Value

Names of cell states will be displayed in this chord diagram

a character vector giving the name of signaling networks

a weighted matrix or a data frame with three columns defining the cell-cell communication network

the slot name of object: slot.name = "net" when visualizing cell-cell communication network per each ligand-receptor pair associated with a given signaling pathway; slot.name = "netP" when visualizing cell-cell communication network at the level of signaling pathways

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

whether show the figure legend

adjust the legend position

number of columns when displaying the figures

threshold of the p-value for determining significant interaction when visualizing links at the level of ligands/receptors;

other parameters passing to chordDiagram

an object of class "recordedplot"

**Examples:**

Example 1 (unknown):
```unknown
netVisual_chord_cell(
  object,
  signaling = NULL,
  net = NULL,
  slot.name = "netP",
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
  nCol = NULL,
  thresh = 0.05,
  ...
)
```

Example 2 (R):
```R
netVisual_chord_cell(
  object,
  signaling = NULL,
  net = NULL,
  slot.name = "netP",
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
  nCol = NULL,
  thresh = 0.05,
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

## R: Mouse Protein-Protein interactions

**URL:** http://127.0.0.1:9160/man_html/PPI.mouse.html

**Contents:**
- Mouse Protein-Protein interactions
  - Description
  - Usage
  - Format
  - Source

An adjacency matrix of the high confidence known experimental interactions between mouse proteins on STRINGdb.

A square matrix where A_ij=1 if protein i interacts with protein j

http://www.string-db.org/

---

## R: Visualize the inferred cell-cell communication network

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

## R: Compute the eigengap of a given matrix for inferring the...

**URL:** http://127.0.0.1:9160/man_html/computeEigengap.html

**Contents:**
- Compute the eigengap of a given matrix for inferring the number of clusters
  - Description
  - Usage
  - Arguments

Compute the eigengap of a given matrix for inferring the number of clusters

truncated consensus matrix

**Examples:**

Example 1 (unknown):
```unknown
computeEigengap(CM, tau = NULL, tol = 0.01)
```

Example 2 (R):
```R
computeEigengap(CM, tau = NULL, tol = 0.01)
```

---

## R: Compute the structural distance between two signaling...

**URL:** http://127.0.0.1:9160/man_html/computeNetD_structure.html

**Contents:**
- Compute the structural distance between two signaling networks
  - Description
  - Usage
  - Arguments

Compute the structural distance between two signaling networks

a graph object of one signaling network

a graph object of another signaling network

**Examples:**

Example 1 (unknown):
```unknown
computeNetD_structure(g, h, w1 = 0.45, w2 = 0.45, w3 = 0.1)
```

Example 2 (R):
```R
computeNetD_structure(g, h, w1 = 0.45, w2 = 0.45, w3 = 0.1)
```

---

## R: Chord diagram for visualizing cell-cell communication for a...

**URL:** http://127.0.0.1:9160/man_html/netVisual_chord_gene.html

**Contents:**
- Chord diagram for visualizing cell-cell communication for a set of ligands/receptors or signaling pathways
  - Description
  - Usage
  - Arguments
  - Value

Names of ligands/receptors or signaling pathways will be displayed in this chord diagram

the slot name of object: slot.name = "net" when visualizing links at the level of ligands/receptors; slot.name = "netP" when visualizing links at the level of signaling pathways

colors for the cell groups

a character vector giving the name of signaling networks

a data frame consisting of one column named either "interaction_name" or "pathway_name", defining the interactions of interest

A data frame consisting of the interactions of interest. net should have at least three columns: "source","target" and "interaction_name" when visualizing links at the level of ligands/receptors; "source","target" and "pathway_name" when visualizing links at the level of signaling pathway; "interaction_name" and "pathway_name" must be the matched names in CellChatDB$interaction.

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

font size for the text

Small gap between sectors.

Gap between the different sets of sectors, which are defined in the 'group' parameter

annotationTrack Height

whether plot the link. The value is logical, if it is set to FALSE, the corresponding link will not plotted, but the space is still ocuppied. The format is a matrix with names or a data frame with three columns

scale each sector to same width; default = FALSE; however, it is set to be TRUE when remove.isolate = TRUE

Whether links have directions. 1 means the direction is from the first column in df to the second column, -1 is the reverse, 0 is no direction, and 2 for two directional.

If the Chord diagram is directional, for each source sector, whether to draw bars that shows the proportion of target sectors.

if the ratio of the width of certain grid compared to the whole circle is less than this value, the grid is removed on the plot. Set it to value less than zero if you want to keep all tiny grid.

Transparency of link colors

border for links, single scalar or a matrix with names or a data frame with three columns

title name of the plot

adjust the legend position

whether show the figure legend

threshold of the p-value for determining significant interaction when visualizing links at the level of ligands/receptors;

other parameters to chordDiagram

an object of class "recordedplot"

**Examples:**

Example 1 (unknown):
```unknown
netVisual_chord_gene(
  object,
  slot.name = "net",
  color.use = NULL,
  signaling = NULL,
  pairLR.use = NULL,
  net = NULL,
  sources.use = NULL,
  targets.use = NULL,
  lab.cex = 0.8,
  small.gap = 1,
  big.gap = 10,
  annotationTrackHeight = c(0.03),
  link.visible = TRUE,
  scale = FALSE,
  directional = 1,
  link.target.prop = TRUE,
  reduce = -1,
  transparency = 0.4,
  link.border = NA,
  title.name = NULL,
  legend.pos.x = 20,
  legend.pos.y = 20,
  show.legend = TRUE,
  thresh = 0.05,
  ...
)
```

Example 2 (R):
```R
netVisual_chord_gene(
  object,
  slot.name = "net",
  color.use = NULL,
  signaling = NULL,
  pairLR.use = NULL,
  net = NULL,
  sources.use = NULL,
  targets.use = NULL,
  lab.cex = 0.8,
  small.gap = 1,
  big.gap = 10,
  annotationTrackHeight = c(0.03),
  link.visible = TRUE,
  scale = FALSE,
  directional = 1,
  link.target.prop = TRUE,
  reduce = -1,
  transparency = 0.4,
  link.border = NA,
  title.name = NULL,
  legend.pos.x = 20,
  legend.pos.y = 20,
  show.legend = TRUE,
  thresh = 0.05,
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
link.visible
```

Example 7 (unknown):
```unknown
directional
```

Example 8 (unknown):
```unknown
link.target.prop
```

Example 9 (unknown):
```unknown
transparency
```

Example 10 (unknown):
```unknown
link.border
```

Example 11 (unknown):
```unknown
legend.pos.x
```

Example 12 (unknown):
```unknown
legend.pos.y
```

Example 13 (unknown):
```unknown
show.legend
```

---

## R: Zoom into the 2D visualization of the learned manifold...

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

## R: Calculate the aggregated network by counting the number of...

**URL:** http://127.0.0.1:9160/man_html/aggregateNet.html

**Contents:**
- Calculate the aggregated network by counting the number of links or summarizing the communication probability
  - Description
  - Usage
  - Arguments
  - Value

Calculate the aggregated network by counting the number of links or summarizing the communication probability

Please check the description in function subsetCommunication

whether removing the isolate cell groups without any interactions when applying subsetCommunication

threshold of the p-value for determining significant interaction

whether return an updated CellChat object

Return an updated CellChat object:

'object@net$count' is a matrix: rows and columns are sources and targets respectively, and elements are the number of interactions between any two cell groups. USER can convert a matrix to a data frame using the function 'reshape2::melt()'

'object@net$weight' is also a matrix containing the interaction weights between any two cell groups

'object@net$sum' is deprecated. Use 'object@net$weight'

**Examples:**

Example 1 (unknown):
```unknown
aggregateNet(
  object,
  sources.use = NULL,
  targets.use = NULL,
  signaling = NULL,
  pairLR.use = NULL,
  remove.isolate = TRUE,
  thresh = 0.05,
  return.object = TRUE
)
```

Example 2 (R):
```R
aggregateNet(
  object,
  sources.use = NULL,
  targets.use = NULL,
  signaling = NULL,
  pairLR.use = NULL,
  remove.isolate = TRUE,
  thresh = 0.05,
  return.object = TRUE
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
subsetCommunication
```

Example 6 (unknown):
```unknown
remove.isolate
```

Example 7 (unknown):
```unknown
subsetCommunication
```

Example 8 (unknown):
```unknown
return.object
```

---

## R: Select the number of the patterns for running...

**URL:** http://127.0.0.1:9160/man_html/selectK.html

**Contents:**
- Select the number of the patterns for running 'identifyCommunicationPatterns'
  - Description
  - Usage
  - Arguments
  - Value

We infer the number of patterns based on two metrics that have been implemented in the NMF R package, including Cophenetic and Silhouette. Both metrics measure the stability for a particular number of patterns based on a hierarchical clustering of the consensus matrix. For a range of the number of patterns, a suitable number of patterns is the one at which Cophenetic and Silhouette values begin to drop suddenly.

the slot name of object that is used to compute centrality measures of signaling networks

"outgoing" or "incoming"

whether use facet plot showing the two measures

a range of the number of patterns

number of runs when performing NMF

seed when performing NMF

**Examples:**

Example 1 (unknown):
```unknown
selectK(
  object,
  slot.name = "netP",
  pattern = c("outgoing", "incoming"),
  title.name = NULL,
  do.facet = TRUE,
  k.range = seq(2, 10),
  nrun = 30,
  seed.use = 10
)
```

Example 2 (R):
```R
selectK(
  object,
  slot.name = "netP",
  pattern = c("outgoing", "incoming"),
  title.name = NULL,
  do.facet = TRUE,
  k.range = seq(2, 10),
  nrun = 30,
  seed.use = 10
)
```

---

## R: Human Protein-Protein interactions

**URL:** http://127.0.0.1:9160/man_html/PPI.human.html

**Contents:**
- Human Protein-Protein interactions
  - Description
  - Usage
  - Format
  - Source

An adjacency matrix of the high confidence known experimental interactions between human proteins on STRINGdb.

A square matrix where A_ij=1 if protein i interacts with protein j

http://www.string-db.org/

---

## R: Compute the maximum value of certain measures in the inferred...

**URL:** http://127.0.0.1:9160/man_html/getMaxWeight.html

**Contents:**
- Compute the maximum value of certain measures in the inferred cell-cell communication networks
  - Description
  - Usage
  - Arguments
  - Value

To better control the node size and edge weights of the inferred networks across different datasets, we compute the maximum number of cells per cell group and the maximum number of interactions (or interaction weights) across all datasets

List of CellChat objects

the slot name of object that is used to compute the maximum value.

When slot.name = "idents", 'attribute' should be "idents", which will compute the maximum number of cells per cell group across all datasets

When slot.name = "net", 'attribute' can be either "count" or "weight", which will compute he maximum number of interactions (or interaction weights) across all datasets

When slot.name = "net" or "netP", 'attribute' can be a single pathway name or a ligand-receptor pair name

the attribute to compute the maximum values. 'attribute' should have the same length as 'slot.name'.

'attribute' can only be "count", "weight","count.merged","weight.merged" or a single pathway name or a ligand-receptor pair name

**Examples:**

Example 1 (unknown):
```unknown
getMaxWeight(
  object.list,
  slot.name = c("idents", "net"),
  attribute = c("idents", "count")
)
```

Example 2 (R):
```R
getMaxWeight(
  object.list,
  slot.name = c("idents", "net"),
  attribute = c("idents", "count")
)
```

Example 3 (unknown):
```unknown
object.list
```

---

## R: Compute cell-cell distance based on the spatial coordinates

**URL:** http://127.0.0.1:9160/man_html/computeCellDistance.html

**Contents:**
- Compute cell-cell distance based on the spatial coordinates
  - Description
  - Usage
  - Arguments
  - Value

Compute cell-cell distance based on the spatial coordinates

a data matrix in which each row gives the spatial locations/coordinates of each cell/spot

The maximum interaction/diffusion range of ligands. This hard threshold is used to filter out the connections between spatially distant cells

The conversion factor when converting spatial coordinates from Pixels or other units to Micrometers (i.e.,Microns).

For example, setting 'ratio = 0.18' indicates that 1 pixel equals 0.18um in the coordinates. For 10X visium, it is the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot.size.fullres' in the 'scalefactors_json.json' file).

The tolerance factor to increase the robustness when comparing the center-to-center distance against the 'interaction.range'. This can be the half value of cell/spot size in the unit of um.

For example, for 10X visium, 'tol' can be set as '65/2'; for slide-seq, 'tol' can be set as '10/2'. If the cell/spot size is not known, we provide a function 'computeCellDistance' to compute the center-to-center distance. 'tol' can be the the half value of the minimum center-to-center distance.

an object of class "dist" giving the pairwise cell-cell distance

**Examples:**

Example 1 (unknown):
```unknown
computeCellDistance(
  coordinates,
  interaction.range = NULL,
  ratio = NULL,
  tol = NULL
)
```

Example 2 (R):
```R
computeCellDistance(
  coordinates,
  interaction.range = NULL,
  ratio = NULL,
  tol = NULL
)
```

Example 3 (unknown):
```unknown
coordinates
```

Example 4 (unknown):
```unknown
interaction.range
```

---

## R: Compute the average expression per cell group when the...

**URL:** http://127.0.0.1:9160/man_html/thresholdedMean.html

**Contents:**
- Compute the average expression per cell group when the percent of expressing cells per cell group larger than a threshold
  - Description
  - Usage
  - Arguments

Compute the average expression per cell group when the percent of expressing cells per cell group larger than a threshold

the percent of expressing cells per cell group to be considered as zero

**Examples:**

Example 1 (unknown):
```unknown
thresholdedMean(x, trim = 0.1, na.rm = TRUE)
```

Example 2 (R):
```R
thresholdedMean(x, trim = 0.1, na.rm = TRUE)
```

---

## R: Identify all the significant interactions (L-R pairs) from...

**URL:** http://127.0.0.1:9160/man_html/identifyEnrichedInteractions.html

**Contents:**
- Identify all the significant interactions (L-R pairs) from some cell groups to other cell groups
  - Description
  - Usage
  - Arguments

Identify all the significant interactions (L-R pairs) from some cell groups to other cell groups

a vector giving the index or the name of source cell groups

a corresponding vector giving the index or the name of target cell groups. Note: The length of 'from' and 'to' must be the same, giving the corresponding pair of cell groups for communication.

whether show the bidirectional communication, i.e., both 'from'->'to' and 'to'->'from'.

whether only return ligand-receptor pairs without pathway names and communication strength

ligand-receptor pairs to use; default is all the significant interactions

threshold of the p-value for determining significant interaction

**Examples:**

Example 1 (unknown):
```unknown
identifyEnrichedInteractions(
  object,
  from,
  to,
  bidirection = FALSE,
  pair.only = TRUE,
  pairLR.use0 = NULL,
  thresh = 0.05
)
```

Example 2 (R):
```R
identifyEnrichedInteractions(
  object,
  from,
  to,
  bidirection = FALSE,
  pair.only = TRUE,
  pairLR.use0 = NULL,
  thresh = 0.05
)
```

Example 3 (unknown):
```unknown
bidirection
```

Example 4 (unknown):
```unknown
pairLR.use0
```

---

## R: Modeling the effect of coreceptor on the ligand-receptor...

**URL:** http://127.0.0.1:9160/man_html/computeExpr_coreceptor.html

**Contents:**
- Modeling the effect of coreceptor on the ligand-receptor interaction
  - Description
  - Usage
  - Arguments

Modeling the effect of coreceptor on the ligand-receptor interaction

the cofactor_input from CellChatDB

a data frame giving ligand-receptor interactions

when type == "A", computing expression of co-activation receptor; when type == "I", computing expression of co-inhibition receptor.

**Examples:**

Example 1 (unknown):
```unknown
computeExpr_coreceptor(cofactor_input, data.use, pairLRsig, type = c("A", "I"))
```

Example 2 (R):
```R
computeExpr_coreceptor(cofactor_input, data.use, pairLRsig, type = c("A", "I"))
```

Example 3 (unknown):
```unknown
cofactor_input
```

---

## R: Normalize data using a scaling factor

**URL:** http://127.0.0.1:9160/man_html/normalizeData.html

**Contents:**
- Normalize data using a scaling factor
  - Description
  - Usage
  - Arguments

Normalize data using a scaling factor

the scaling factor used for each cell

whether to do log transformation with pseudocount 1

whether to use sparse format

**Examples:**

Example 1 (unknown):
```unknown
normalizeData(data.raw, scale.factor = 10000, do.log = TRUE, do.sparse = TRUE)
```

Example 2 (R):
```R
normalizeData(data.raw, scale.factor = 10000, do.log = TRUE, do.sparse = TRUE)
```

Example 3 (unknown):
```unknown
scale.factor
```

---

## R: compute nnd

**URL:** http://127.0.0.1:9160/man_html/nnd.html

**Contents:**
- compute nnd
  - Description
  - Usage
  - Arguments

---

## R: Ligand-receptor interactions in CellChat database for mouse

**URL:** http://127.0.0.1:9160/man_html/CellChatDB.mouse.html

**Contents:**
- Ligand-receptor interactions in CellChat database for mouse
  - Description
  - Usage
  - Format
  - Source

The ligand-receptor interaction database curated in CellChat tool

A list includes the ligand-receptor interactions

https://github.com/sqjin/CellChat/

**Examples:**

Example 1 (unknown):
```unknown
CellChatDB.mouse
```

Example 2 (R):
```R
CellChatDB.mouse
```

---

## R: Compute the communication probability on signaling pathway...

**URL:** http://127.0.0.1:9160/man_html/computeCommunProbPathway.html

**Contents:**
- Compute the communication probability on signaling pathway level by summarizing all related ligands/receptors
  - Description
  - Usage
  - Arguments
  - Value

Compute the communication probability on signaling pathway level by summarizing all related ligands/receptors

A list from object@net; If net = NULL, net = object@net

A dataframe giving the ligand-receptor interactions; If pairLR.use = NULL, pairLR.use = object@LR$LRsig

threshold of the p-value for determining significant interaction

A CellChat object with updated slot 'netP':

object@netP$prob is the communication probability array on signaling pathway level; USER can convert this array to a data frame using the function 'reshape2::melt()',

e.g., 'df.netP <- reshape2::melt(object@netP$prob, value.name = "prob"); colnames(df.netP)[1:3] <- c("source","target","pathway_name")' or access all significant interactions using the function subsetCommunication

object@netP$pathways list all the signaling pathways with significant communications.

From version >= 1.1.0, pathways are ordered based on the total communication probabilities. NB: pathways with small total communication probabilities might be also very important since they might be specifically activated between only few cell types.

**Examples:**

Example 1 (unknown):
```unknown
computeCommunProbPathway(
  object = NULL,
  net = NULL,
  pairLR.use = NULL,
  thresh = 0.05
)
```

Example 2 (R):
```R
computeCommunProbPathway(
  object = NULL,
  net = NULL,
  pairLR.use = NULL,
  thresh = 0.05
)
```

Example 3 (unknown):
```unknown
subsetCommunication
```

---

## R: Scale the data

**URL:** http://127.0.0.1:9160/man_html/scaleData.html

**Contents:**
- Scale the data
  - Description
  - Usage
  - Arguments

whether center the values

**Examples:**

Example 1 (unknown):
```unknown
scaleData(data.use, do.center = T)
```

Example 2 (R):
```R
scaleData(data.use, do.center = T)
```

---

## R: Dimension reduction using PCA

**URL:** http://127.0.0.1:9160/man_html/runPCA.html

**Contents:**
- Dimension reduction using PCA
  - Description
  - Usage
  - Arguments

Dimension reduction using PCA

input data (samples in rows, features in columns)

the number of components to keep

whether use weighted pc.scores

**Examples:**

Example 1 (unknown):
```unknown
runPCA(data.use, do.fast = T, dimPC = 50, seed.use = 42, weight.by.var = T)
```

Example 2 (R):
```R
runPCA(data.use, do.fast = T, dimPC = 50, seed.use = 42, weight.by.var = T)
```

Example 3 (unknown):
```unknown
weight.by.var
```

---

## R: Compute the number of interactions/interaction strength...

**URL:** http://127.0.0.1:9160/man_html/mergeInteractions.html

**Contents:**
- Compute the number of interactions/interaction strength between cell types based on their associated cell subpopulations
  - Description
  - Usage
  - Arguments
  - Value

Compute the number of interactions/interaction strength between cell types based on their associated cell subpopulations

a factor defining the group for merging different clusters/subpopulations

An updated slot 'net' by adding three elements:

'count.merged': the number of interactions between cell types (i.e., merged cell groups)

'weight.merged': interaction strength between cell types (i.e., merged cell groups)

'group.merged' the defined group for merging different clusters/subpopulations

**Examples:**

Example 1 (unknown):
```unknown
mergeInteractions(object, group.merged)
```

Example 2 (R):
```R
mergeInteractions(object, group.merged)
```

Example 3 (unknown):
```unknown
group.merged
```

---

## R: Compute signaling network similarity for any pair of...

**URL:** http://127.0.0.1:9160/man_html/computeNetSimilarity.html

**Contents:**
- Compute signaling network similarity for any pair of signaling networks
  - Description
  - Usage
  - Arguments

Compute signaling network similarity for any pair of signaling networks

the slot name of object that is used to compute centrality measures of signaling networks

"functional","structural"

the number of nearest neighbors

the fraction (0 to 0.25) of interactions to be trimmed before computing network similarity

**Examples:**

Example 1 (unknown):
```unknown
computeNetSimilarity(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  k = NULL,
  thresh = NULL
)
```

Example 2 (R):
```R
computeNetSimilarity(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  k = NULL,
  thresh = NULL
)
```

---

## R: Identify over-expressed signaling genes associated with each...

**URL:** http://127.0.0.1:9160/man_html/identifyOverExpressedGenes.html

**Contents:**
- Identify over-expressed signaling genes associated with each cell group
  - Description
  - Usage
  - Arguments
  - Value

USERS can use customized gene set as over-expressed signaling genes by setting 'object@var.features[[features.name]] <- features.sig' The Bonferroni corrected/adjusted p value can be obtained via 'object@var.features[[paste0(features.name, ".info")]]'. Note that by default 'features.name = "features"'

a customed data matrix. Default: data.use = NULL and the expression matrix in the slot 'data.signaling' is used

cell group information; default is 'object@idents'; otherwise it should be one of the column names of the meta slot

a subset of cell groups used for analysis

whether to invert the idents.use

dataset origin information in a merged CellChat object; set it as one of the column names of meta slot when identifying the highly enriched genes in one dataset for each cell group

the dataset name used for identifying highly enriched genes in this dataset for each cell group

Whether to perform differential expression between conditions by ignoring cell group information. By default, group.DE.combined = FALSE, which will perform differential expression analysis between two biological conditions for each cell group; When group.DE.combined = TRUE, it will perform DE analysis by combining all cell groups together.

a char name used for storing the over-expressed signaling genes in 'object@var.features[[features.name]]'

Only return positive markers

features used for identifying Over Expressed genes. default use all features

whether to return the object; otherwise return a data frame consisting of over-expressed signaling genes associated with each cell group

Threshold of the fraction of cells expressed in one cluster, i.e., thresh.pc = 0.1

Threshold of Log Fold Change, i.e., thresh.pc = 0.1

Threshold of p-values, i.e., thresh.pc = 0.05

Whether to perform differential expression analysis. By default do.DE = TRUE; When do.DE = FALSE, selecting over-expressed genes that are expressed in more than 'min.cells' cells.

If do.fast = TRUE, then perform a ultra-fast Wilcoxon test using presto package; otherwise using stats package. These two methods produce different logFC values, and the presto::wilcoxauc method gives smaller values.

the minmum number of expressed cells required for the genes that are considered for cell-cell communication analysis

A CellChat object or a data frame. If returning a CellChat object, two new elements named 'features.name' and paste0(features.name, ".info") will be added into the list 'object@var.features' 'object@var.features[[features.name]]' is a vector consisting of the identified over-expressed signaling genes; 'object@var.features[[paste0(features.name, ".info")]]' is a data frame returned from the differential expression analysis

**Examples:**

Example 1 (unknown):
```unknown
identifyOverExpressedGenes(
  object,
  data.use = NULL,
  group.by = NULL,
  idents.use = NULL,
  invert = FALSE,
  group.dataset = NULL,
  pos.dataset = NULL,
  group.DE.combined = FALSE,
  features.name = "features",
  only.pos = TRUE,
  features = NULL,
  return.object = TRUE,
  thresh.pc = 0,
  thresh.fc = 0,
  thresh.p = 0.05,
  do.DE = TRUE,
  do.fast = TRUE,
  min.cells = 10
)
```

Example 2 (R):
```R
identifyOverExpressedGenes(
  object,
  data.use = NULL,
  group.by = NULL,
  idents.use = NULL,
  invert = FALSE,
  group.dataset = NULL,
  pos.dataset = NULL,
  group.DE.combined = FALSE,
  features.name = "features",
  only.pos = TRUE,
  features = NULL,
  return.object = TRUE,
  thresh.pc = 0,
  thresh.fc = 0,
  thresh.p = 0.05,
  do.DE = TRUE,
  do.fast = TRUE,
  min.cells = 10
)
```

Example 3 (unknown):
```unknown
group.dataset
```

Example 4 (unknown):
```unknown
pos.dataset
```

Example 5 (unknown):
```unknown
group.DE.combined
```

Example 6 (unknown):
```unknown
features.name
```

Example 7 (unknown):
```unknown
return.object
```

---

## R: Filter cell-cell communication if there are only few number...

**URL:** http://127.0.0.1:9160/man_html/filterCommunication.html

**Contents:**
- Filter cell-cell communication if there are only few number of cells in certain cell groups or inconsistent cell-cell communication across samples
  - Description
  - Usage
  - Arguments
  - Value

Filter cell-cell communication if there are only few number of cells in certain cell groups or inconsistent cell-cell communication across samples

The minmum number of cells required in each cell group for cell-cell communication

The minmum number of samples required for consistent cell-cell communication across samples (that is an interaction present in at least 'min.samples' samples) when mutiple samples/replicates/batches are merged as an input for CellChat analysis.

Whether to keep the interactions associated with the rare populations when min.samples >= 2. When a rare population is identified in the merged samples (say 15 cells in this rare population from two samples), it is likely to filter out the interactions associated with this rare population when setting min.samples >= 2. Setting 'rare.keep = TRUE' to retain the identified interactions associated with this rare population.

Whether to keep the non-filtered cell-cell communication in the CellChat object. This is useful for avoiding re-running 'computeCommunProb' if you want to adjust the parameters when running 'filterCommunication'.

CellChat object with an updated slot net

**Examples:**

Example 1 (unknown):
```unknown
filterCommunication(
  object,
  min.cells = 10,
  min.samples = NULL,
  rare.keep = FALSE,
  nonFilter.keep = FALSE
)
```

Example 2 (R):
```R
filterCommunication(
  object,
  min.cells = 10,
  min.samples = NULL,
  rare.keep = FALSE,
  nonFilter.keep = FALSE
)
```

Example 3 (unknown):
```unknown
min.samples
```

Example 4 (unknown):
```unknown
nonFilter.keep
```

---

## R: modified vlnplot

**URL:** http://127.0.0.1:9160/man_html/modify_vlnplot.html

**Contents:**
- modified vlnplot
  - Description
  - Usage
  - Arguments

Features to plot (gene expression, metrics)

Which classes to include in the plot (default is all)

Name of a metadata column to split plot by;

defining the color for each cell group

whther show y-axis text

line width in the violin plot

adjust the white space between each plot

pass any arguments to VlnPlot in Seurat

**Examples:**

Example 1 (unknown):
```unknown
modify_vlnplot(
  object,
  features,
  idents = NULL,
  split.by = NULL,
  cols = NULL,
  show.text.y = TRUE,
  line.size = NULL,
  pt.size = 0,
  plot.margin = margin(0, 0, 0, 0, "cm"),
  ...
)
```

Example 2 (R):
```R
modify_vlnplot(
  object,
  features,
  idents = NULL,
  split.by = NULL,
  cols = NULL,
  show.text.y = TRUE,
  line.size = NULL,
  pt.size = 0,
  plot.margin = margin(0, 0, 0, 0, "cm"),
  ...
)
```

Example 3 (unknown):
```unknown
show.text.y
```

Example 4 (unknown):
```unknown
plot.margin
```

---

## R: Color interpolation

**URL:** http://127.0.0.1:9160/man_html/colorRamp3.html

**Contents:**
- Color interpolation
  - Description
  - Usage
  - Arguments
  - Value
  - Examples

This function is modified from https://rdrr.io/cran/circlize/src/R/utils.R Colors are linearly interpolated according to break values and corresponding colors through CIE Lab color space ('colorspace::LAB') by default. Values exceeding breaks will be assigned with corresponding maximum or minimum colors.

A vector indicating numeric breaks

A vector of colors which correspond to values in “breaks“

A single value in “[0, 1]“. 0 refers to no transparency and 1 refers to full transparency

color space in which colors are interpolated. Value should be one of "RGB", "HSV", "HLS", "LAB", "XYZ", "sRGB", "LUV", see 'colorspace::color-class' for detail.

It returns a function which accepts a vector of numeric values and returns interpolated colors.

**Examples:**

Example 1 (unknown):
```unknown
colorRamp3(breaks, colors, transparency = 0, space = "LAB")
```

Example 2 (R):
```R
colorRamp3(breaks, colors, transparency = 0, space = "LAB")
```

Example 3 (unknown):
```unknown
transparency
```

Example 4 (unknown):
```unknown
## Not run: 
col_fun = colorRamp3(c(-1, 0, 1), c("green", "white", "red"))
col_fun(c(-2, -1, -0.5, 0, 0.5, 1, 2))

## End(Not run)
```

Example 5 (R):
```R
## Not run: 
col_fun = colorRamp3(c(-1, 0, 1), c("green", "white", "red"))
col_fun(c(-2, -1, -0.5, 0, 0.5, 1, 2))

## End(Not run)
```

---

## R: Extract the signaling gene names from ligand-receptor pairs

**URL:** http://127.0.0.1:9160/man_html/extractGeneSubsetFromPair.html

**Contents:**
- Extract the signaling gene names from ligand-receptor pairs
  - Description
  - Usage
  - Arguments

Extract the signaling gene names from ligand-receptor pairs

data frame must contain columns named 'ligand' and 'receptor'

complex in CellChatDB databse

whether combining the ligand genes and receptor genes

**Examples:**

Example 1 (unknown):
```unknown
extractGeneSubsetFromPair(
  pairLR,
  object = NULL,
  complex_input = NULL,
  geneInfo = NULL,
  combined = TRUE
)
```

Example 2 (R):
```R
extractGeneSubsetFromPair(
  pairLR,
  object = NULL,
  complex_input = NULL,
  geneInfo = NULL,
  combined = TRUE
)
```

Example 3 (unknown):
```unknown
complex_input
```

---

## R: Perform network projecting on network when the network genes...

**URL:** http://127.0.0.1:9160/man_html/projectAndRecombine.html

**Contents:**
- Perform network projecting on network when the network genes and the experiment genes aren't exactly the same.
  - Description
  - Usage
  - Arguments
  - Value

The gene network might be defined only on a subset of genes that are measured in any experiment. Further, an experiment might not measure all genes that are present in the network. This function projects the experiment data onto the gene space defined by the network prior to projecting. Then, it projects the projected data back into the original dimansions.

gene expession data to be projected [N_genes x M_samples]

adjacenty matrix of network to perform projecting over. Will be column-normalized. Rownames and colnames should be genes.

network projecting parameter (1 - restart probability in random walk model.

must be a function that takes in data, adjacency matrix, and alpha. Will be used to perform the actual projecting.

which dimension (rows or columns) should the adjacency matrix be normalized by. rows corresponds to in-degree, columns to out-degree.

matrix with network-projected gene expression data. Genes that are not present in projecting network will retain original values.

**Examples:**

Example 1 (unknown):
```unknown
projectAndRecombine(
  gene_expression,
  adj_matrix,
  alpha,
  projecting.function = randomWalkBySolve,
  normalizeAdjMatrix = c("rows", "columns")
)
```

Example 2 (R):
```R
projectAndRecombine(
  gene_expression,
  adj_matrix,
  alpha,
  projecting.function = randomWalkBySolve,
  normalizeAdjMatrix = c("rows", "columns")
)
```

Example 3 (unknown):
```unknown
gene_expression
```

Example 4 (unknown):
```unknown
projecting.function
```

Example 5 (unknown):
```unknown
normalizeAdjMatrix
```

---

## R: Show the description of CellChatDB databse

**URL:** http://127.0.0.1:9160/man_html/showDatabaseCategory.html

**Contents:**
- Show the description of CellChatDB databse
  - Description
  - Usage
  - Arguments

Show the description of CellChatDB databse

the number of rows in the plot

**Examples:**

Example 1 (unknown):
```unknown
showDatabaseCategory(CellChatDB, nrow = 1)
```

Example 2 (R):
```R
showDatabaseCategory(CellChatDB, nrow = 1)
```

---

## R: Compute eigenvalues of associated Laplacian matrix of a given...

**URL:** http://127.0.0.1:9160/man_html/computeLaplacian.html

**Contents:**
- Compute eigenvalues of associated Laplacian matrix of a given matrix
  - Description
  - Usage
  - Arguments

Compute eigenvalues of associated Laplacian matrix of a given matrix

**Examples:**

Example 1 (unknown):
```unknown
computeLaplacian(CM, tol = 0.01)
```

Example 2 (R):
```R
computeLaplacian(CM, tol = 0.01)
```

---

## R: Subset the ligand-receptor interactions for given specific...

**URL:** http://127.0.0.1:9160/man_html/searchPair.html

**Contents:**
- Subset the ligand-receptor interactions for given specific signals in CellChatDB
  - Description
  - Usage
  - Arguments

Subset the ligand-receptor interactions for given specific signals in CellChatDB

a dataframe containing ligand-receptor interactions

whether perform exact matching

whether only return ligand-receptor pairs without cofactors

**Examples:**

Example 1 (unknown):
```unknown
searchPair(
  signaling = c(),
  pairLR.use,
  key = c("pathway_name", "ligand"),
  matching.exact = FALSE,
  pair.only = TRUE
)
```

Example 2 (R):
```R
searchPair(
  signaling = c(),
  pairLR.use,
  key = c("pathway_name", "ligand"),
  matching.exact = FALSE,
  pair.only = TRUE
)
```

Example 3 (unknown):
```unknown
matching.exact
```

---

## R: Manifold learning of the signaling networks based on their...

**URL:** http://127.0.0.1:9160/man_html/netEmbedding.html

**Contents:**
- Manifold learning of the signaling networks based on their similarity
  - Description
  - Usage
  - Arguments

Manifold learning of the signaling networks based on their similarity

the slot name of object that is used to compute centrality measures of signaling networks

"functional","structural"

a numerical vector giving the datasets for comparison. No need to define for a single dataset. Default are all datasets when object is a merged object

a range of the number of patterns

UMAP implementation to run.

Can be umap-learn: Run the python umap-learn package; uwot: Runs umap via the uwot R package; If umap.method = "uwot", please make sure you have installed the 'uwot' (https://github.com/jlmelville/uwot)

the number of nearest neighbors in running umap

This controls how tightly the embedding is allowed compress points together. Larger values ensure embedded points are moreevenly distributed, while smaller values allow the algorithm to optimise more accurately with regard to local structure. Sensible values are in the range 0.001 to 0.5.

Parameters passing to umap

**Examples:**

Example 1 (unknown):
```unknown
netEmbedding(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  comparison = NULL,
  pathway.remove = NULL,
  umap.method = c("umap-learn", "uwot"),
  n_neighbors = NULL,
  min_dist = 0.3,
  ...
)
```

Example 2 (R):
```R
netEmbedding(
  object,
  slot.name = "netP",
  type = c("functional", "structural"),
  comparison = NULL,
  pathway.remove = NULL,
  umap.method = c("umap-learn", "uwot"),
  n_neighbors = NULL,
  min_dist = 0.3,
  ...
)
```

Example 3 (unknown):
```unknown
pathway.remove
```

Example 4 (unknown):
```unknown
umap.method
```

Example 5 (unknown):
```unknown
n_neighbors
```

---

## R: extract the max value of the y axis

**URL:** http://127.0.0.1:9160/man_html/extract_max.html

**Contents:**
- extract the max value of the y axis
  - Description
  - Usage
  - Arguments

extract the max value of the y axis

**Examples:**

Example 1 (unknown):
```unknown
extract_max(p)
```

Example 2 (R):
```R
extract_max(p)
```

---

## R: Heatmap showing the contribution of signals (signaling...

**URL:** http://127.0.0.1:9160/man_html/netAnalysis_signalingRole_heatmap.html

**Contents:**
- Heatmap showing the contribution of signals (signaling pathways or ligand-receptor pairs) to cell groups in terms of outgoing or incoming signaling
  - Description
  - Usage
  - Arguments

In this heatmap, colobar represents the relative signaling strength of a signaling pathway across cell groups (NB: values are row-scaled). The top colored bar plot shows the total signaling strength of a cell group by summarizing all signaling pathways displayed in the heatmap. The right grey bar plot shows the total signaling strength of a signaling pathway by summarizing all cell groups displayed in the heatmap.

a character vector giving the names of signaling networks of interest

this parameter can be set as "outgoing", "incoming" or "all". When pattern = "all", CellChat aggregates the outgoing and incoming signaling strength together;

the slot name of object that is used to examine the signaling patterns at the level of signaling pathways (slot.name = "netP") or ligand-receptor pairs (slot.name = "net");

the character vector defining the color of each cell group

a color name in brewer.pal

set the range of the top barplot (e.g., ylim.top = c(0, 4))

set the range of the right barplot (e.g., ylim.right = c(0, 5))

font size of the title

whether cluster columns

**Examples:**

Example 1 (unknown):
```unknown
netAnalysis_signalingRole_heatmap(
  object,
  signaling = NULL,
  pattern = c("outgoing", "incoming", "all"),
  slot.name = "netP",
  color.use = NULL,
  color.heatmap = "BuGn",
  title = NULL,
  width = 10,
  height = 8,
  ylim.top = NULL,
  ylim.right = NULL,
  font.size = 8,
  font.size.title = 10,
  cluster.rows = FALSE,
  cluster.cols = FALSE
)
```

Example 2 (R):
```R
netAnalysis_signalingRole_heatmap(
  object,
  signaling = NULL,
  pattern = c("outgoing", "incoming", "all"),
  slot.name = "netP",
  color.use = NULL,
  color.heatmap = "BuGn",
  title = NULL,
  width = 10,
  height = 8,
  ylim.top = NULL,
  ylim.right = NULL,
  font.size = 8,
  font.size.title = 10,
  cluster.rows = FALSE,
  cluster.cols = FALSE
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

---

## R: Visualize spatial cell groups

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

## R: Column-normalize a sparse, symmetric matrix (using the l1...

**URL:** http://127.0.0.1:9160/man_html/l1NormalizeColumns.html

**Contents:**
- Column-normalize a sparse, symmetric matrix (using the l1 norm) so that each column sums to 1.
  - Description
  - Usage
  - Arguments
  - Value

Column-normalize a sparse, symmetric matrix (using the l1 norm) so that each column sums to 1.

column-normalized sparse matrix object

**Examples:**

Example 1 (unknown):
```unknown
l1NormalizeColumns(A)
```

Example 2 (R):
```R
l1NormalizeColumns(A)
```

---

## R: Extract the genes involved in CellChatDB

**URL:** http://127.0.0.1:9160/man_html/extractGene.html

**Contents:**
- Extract the genes involved in CellChatDB
  - Description
  - Usage
  - Arguments

Extract the genes involved in CellChatDB

CellChatDB databse used in the analysis

**Examples:**

Example 1 (unknown):
```unknown
extractGene(CellChatDB)
```

Example 2 (R):
```R
extractGene(CellChatDB)
```

---

## R: Create a new CellChat object from a data matrix, Seurat or...

**URL:** http://127.0.0.1:9160/man_html/createCellChat.html

**Contents:**
- Create a new CellChat object from a data matrix, Seurat or SingleCellExperiment object
  - Description
  - Usage
  - Arguments
  - Examples

Create a new CellChat object from a data matrix, Seurat or SingleCellExperiment object

a normalized (NOT count) data matrix (genes by cells), Seurat or SingleCellExperiment object

a data frame (rows are cells with rownames) consisting of cell information, which will be used for defining cell groups. If input is a Seurat or SingleCellExperiment object, the meta data in the object will be used

a char name of the variable in meta data, defining cell groups. If input is a data matrix and group.by is NULL, the input ‘meta' should contain a column named ’labels', If input is a Seurat or SingleCellExperiment object, USER must provide 'group.by' to define the cell groups. e.g, group.by = "ident" for Seurat object

By default datatype = "RNA"; when running CellChat on spatial imaging data, set datatype = "spatial" and input 'spatial.factors'

a data matrix in which each row gives the spatial locations/coordinates of each cell/spot

a data frame containing two distance factors 'ratio' and 'tol', which is dependent on spatial transcriptomics technologies (and specific datasets).

USER must input this data frame when datatype = "spatial". spatial.factors must contain an element named 'ratio', which is the conversion factor when converting spatial coordinates from Pixels or other units to Micrometers (i.e.,Microns). For example, setting 'ratio = 0.18' indicates that 1 pixel equals 0.18um in the coordinates,

and another element named 'tol', which is the tolerance factor to increase the robustness when comparing the center-to-center distance against the 'interaction.range'. This can be the half value of cell/spot size in the unit of um. If the cell/spot size is not known, we provide a function 'computeCellDistance' to compute the cell center-to-center distance. 'tol' can be the the half value of the minimum center-to-center distance. Of note, CellChat does not need an accurate tolerance factor, which is used for determining whether considering the cell-pair as spatially proximal if their distance is greater than 'interaction.range' but smaller than "'interaction.range' + 'tol'".

Assay to use when the input is a Seurat or SingleCellExperiment object. NB: The data in the 'integrated' assay in Seurat is not suitable for CellChat analysis because it contains negative values.

whether use sparse format

**Examples:**

Example 1 (unknown):
```unknown
createCellChat(
  object,
  meta = NULL,
  group.by = NULL,
  datatype = c("RNA", "spatial"),
  coordinates = NULL,
  spatial.factors = NULL,
  assay = NULL,
  do.sparse = T
)
```

Example 2 (R):
```R
createCellChat(
  object,
  meta = NULL,
  group.by = NULL,
  datatype = c("RNA", "spatial"),
  coordinates = NULL,
  spatial.factors = NULL,
  assay = NULL,
  do.sparse = T
)
```

Example 3 (unknown):
```unknown
coordinates
```

Example 4 (unknown):
```unknown
spatial.factors
```

Example 5 (python):
```python
## Not run: 
Create a CellChat object from single-cell transcriptomics data
# Input is a data matrix
## create a dataframe consisting of the cell labels
meta = data.frame(labels = cell.labels, row.names = names(cell.labels))
cellChat <- createCellChat(object = data.input, meta = meta, group.by = "labels")

# input is a Seurat object
## use the default cell identities of Seurat object
cellChat <- createCellChat(object = seurat.obj, group.by = "ident", assay = "RNA")
## use other meta information as cell groups
cellChat <- createCellChat(object = seurat.obj, group.by = "seurat.clusters")

# input is a SingleCellExperiment object
cellChat <- createCellChat(object = sce.obj, group.by = "sce.clusters")

# input is a AnnData object
sce <- zellkonverter::readH5AD(file = "adata.h5ad")
assayNames(sce) # retrieve all the available assays within sce object
counts <- assay(sce, "X") # add a new assay entry "logcounts" if not available and make sure this is the original count data matrix
library.size <- Matrix::colSums(counts)
logcounts(sce) <- log1p(Matrix::t(Matrix::t(counts)/library.size) * 10000)
meta <- as.data.frame(SingleCellExperiment::colData(sce))
cellChat <- createCellChat(object = sce, group.by = "sce.clusters")


Create a CellChat object from spatial transcriptomics data
# Input is a data matrix
cellChat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = coordinates, spatial.factors = spatial.factors)

# input is a Seurat object
cellChat <- createCellChat(object = seurat.obj, group.by = "ident", assay = "SCT",
                           datatype = "spatial", spatial.factors = spatial.factors)


## End(Not run)
```

Example 6 (R):
```R
## Not run: 
Create a CellChat object from single-cell transcriptomics data
# Input is a data matrix
## create a dataframe consisting of the cell labels
meta = data.frame(labels = cell.labels, row.names = names(cell.labels))
cellChat <- createCellChat(object = data.input, meta = meta, group.by = "labels")

# input is a Seurat object
## use the default cell identities of Seurat object
cellChat <- createCellChat(object = seurat.obj, group.by = "ident", assay = "RNA")
## use other meta information as cell groups
cellChat <- createCellChat(object = seurat.obj, group.by = "seurat.clusters")

# input is a SingleCellExperiment object
cellChat <- createCellChat(object = sce.obj, group.by = "sce.clusters")

# input is a AnnData object
sce <- zellkonverter::readH5AD(file = "adata.h5ad")
assayNames(sce) # retrieve all the available assays within sce object
counts <- assay(sce, "X") # add a new assay entry "logcounts" if not available and make sure this is the original count data matrix
library.size <- Matrix::colSums(counts)
logcounts(sce) <- log1p(Matrix::t(Matrix::t(counts)/library.size) * 10000)
meta <- as.data.frame(SingleCellExperiment::colData(sce))
cellChat <- createCellChat(object = sce, group.by = "sce.clusters")


Create a CellChat object from spatial transcriptomics data
# Input is a data matrix
cellChat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = coordinates, spatial.factors = spatial.factors)

# input is a Seurat object
cellChat <- createCellChat(object = seurat.obj, group.by = "ident", assay = "SCT",
                           datatype = "spatial", spatial.factors = spatial.factors)


## End(Not run)
```

---

## R: Build SNN matrix

**URL:** http://127.0.0.1:9160/man_html/buildSNN.html

**Contents:**
- Build SNN matrix
  - Description
  - Usage
  - Arguments
  - Value

Features x samples matrix to use to build the SNN

Defines k for the k-nearest neighbor algorithm

Granularity option for k.param

Sets the cutoff for acceptable Jaccard distances when computing the neighborhood overlap for the SNN construction.

Returns similarity matrix in sparse matrix format

**Examples:**

Example 1 (unknown):
```unknown
buildSNN(data.use, k = 10, k.scale = 10, prune.SNN = 1/15)
```

Example 2 (R):
```R
buildSNN(data.use, k = 10, k.scale = 10, prune.SNN = 1/15)
```

---

## R: Subset the inferred cell-cell communications of interest

**URL:** http://127.0.0.1:9160/man_html/subsetCommunication_internal.html

**Contents:**
- Subset the inferred cell-cell communications of interest
  - Description
  - Usage
  - Arguments
  - Value

NB: If all arguments are NULL, it returns a data frame consisting of all the inferred cell-cell communications

net is object@net or a data frame; LR: object@LR$LRsig; cells.level: levels(object@idents)

the slot name of object: slot.name = "net" when extracting the inferred communications at the level of ligands/receptors; slot.name = "netP" when extracting the inferred communications at the level of signaling pathways

a vector giving the index or the name of source cell groups

a vector giving the index or the name of target cell groups.

a character vector giving the name of signaling pathways of interest

a data frame consisting of one column named either "interaction_name" or "pathway_name", defining the interactions of interest

threshold of the p-value for determining significant interaction

select the inferred cell-cell communications from a particular 'datasets' when inputing a data frame 'net'

set threshold for ligand genes

ligand.pvalues: threshold for pvalues in the differential expression gene analysis (DEG)

ligand.logFC: threshold for logFoldChange in the DEG analysis; When ligand.logFC > 0, keep upgulated genes; otherwise, kepp downregulated genes

ligand.pct.1: threshold for the percent of expressed genes in the defined 'positive' cell group. keep genes with percent greater than ligand.pct.1

ligand.pct.2: threshold for the percent of expressed genes in the cells except for the defined 'positive' cell group

set threshold for receptor genes

A data frame of the inferred cell-cell communications of interest, consisting of source, target, interaction_name, pathway_name, prob and other information

**Examples:**

Example 1 (unknown):
```unknown
subsetCommunication_internal(
  net,
  LR,
  cells.level,
  slot.name = "net",
  sources.use = NULL,
  targets.use = NULL,
  signaling = NULL,
  pairLR.use = NULL,
  thresh = 0.05,
  datasets = NULL,
  ligand.pvalues = NULL,
  ligand.logFC = NULL,
  ligand.pct.1 = NULL,
  ligand.pct.2 = NULL,
  receptor.pvalues = NULL,
  receptor.logFC = NULL,
  receptor.pct.1 = NULL,
  receptor.pct.2 = NULL
)
```

Example 2 (R):
```R
subsetCommunication_internal(
  net,
  LR,
  cells.level,
  slot.name = "net",
  sources.use = NULL,
  targets.use = NULL,
  signaling = NULL,
  pairLR.use = NULL,
  thresh = 0.05,
  datasets = NULL,
  ligand.pvalues = NULL,
  ligand.logFC = NULL,
  ligand.pct.1 = NULL,
  ligand.pct.2 = NULL,
  receptor.pvalues = NULL,
  receptor.logFC = NULL,
  receptor.pct.1 = NULL,
  receptor.pct.2 = NULL
)
```

Example 3 (unknown):
```unknown
cells.level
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
ligand.pvalues
```

Example 7 (unknown):
```unknown
ligand.logFC
```

Example 8 (unknown):
```unknown
ligand.pct.1
```

Example 9 (unknown):
```unknown
ligand.pct.2
```

Example 10 (unknown):
```unknown
receptor.pvalues
```

Example 11 (unknown):
```unknown
receptor.logFC
```

Example 12 (unknown):
```unknown
receptor.pct.1
```

Example 13 (unknown):
```unknown
receptor.pct.2
```

---

## R: A Seurat wrapper function for plotting gene expression using...

**URL:** http://127.0.0.1:9160/man_html/plotGeneExpression.html

**Contents:**
- A Seurat wrapper function for plotting gene expression using violin plot, dot plot or bar plot
  - Description
  - Usage
  - Arguments
  - Details

This function create a Seurat object from an input CellChat object, and then plot gene expression distribution using a modified violin plot or dot plot based on Seurat's function or a bar plot. Please check StackedVlnPlot,dotPlot and barPlotfor detailed description of the arguments.

Features to plot gene expression

a char vector containing signaling pathway names for searching

whether only return the identified enriched signaling genes in the database. Default = TRUE, returning the significantly enriched signaling interactions

violin plot or dot plot

defining the color for each cell group

Name of one metadata columns to group (color) cells. Default is the defined cell groups in CellChat object

other arguments passing to either VlnPlot or DotPlot from Seurat package

USER can extract the signaling genes related to the inferred L-R pairs or signaling pathway using extractEnrichedLR, and then plot gene expression using Seurat package.

**Examples:**

Example 1 (unknown):
```unknown
StackedVlnPlot
```

Example 2 (unknown):
```unknown
plotGeneExpression(
  object,
  features = NULL,
  signaling = NULL,
  enriched.only = TRUE,
  type = c("violin", "dot", "bar"),
  color.use = NULL,
  group.by = NULL,
  ...
)
```

Example 3 (R):
```R
plotGeneExpression(
  object,
  features = NULL,
  signaling = NULL,
  enriched.only = TRUE,
  type = c("violin", "dot", "bar"),
  color.use = NULL,
  group.by = NULL,
  ...
)
```

Example 4 (unknown):
```unknown
enriched.only
```

Example 5 (unknown):
```unknown
extractEnrichedLR
```

---

## R: Identify all the significant interactions (L-R pairs) and...

**URL:** http://127.0.0.1:9160/man_html/extractEnrichedLR_internal.html

**Contents:**
- Identify all the significant interactions (L-R pairs) and related signaling genes for a given signaling pathway
  - Description
  - Usage
  - Arguments
  - Value

Identify all the significant interactions (L-R pairs) and related signaling genes for a given signaling pathway

object@net object@LR object@DB

a char vector containing signaling pathway names for searching

whether only return the identified enriched signaling genes in the database. Default = TRUE, returning the significantly enriched signaling interactions

threshold of the p-value for determining significant interaction

a list: list(geneLR, pairLR.name.use)

**Examples:**

Example 1 (unknown):
```unknown
extractEnrichedLR_internal(
  net,
  LR,
  DB,
  signaling,
  enriched.only = TRUE,
  thresh = 0.05
)
```

Example 2 (R):
```R
extractEnrichedLR_internal(
  net,
  LR,
  DB,
  signaling,
  enriched.only = TRUE,
  thresh = 0.05
)
```

Example 3 (unknown):
```unknown
enriched.only
```

---

## R: Update a CellChat object by lifting up the cell groups to the...

**URL:** http://127.0.0.1:9160/man_html/liftCellChat.html

**Contents:**
- Update a CellChat object by lifting up the cell groups to the same cell labels across all datasets
  - Description
  - Usage
  - Arguments
  - Value

This function is useful when comparing inferred communications across different datasets with different cellular compositions

A single or merged CellChat object

A char vector giving the cell labels to lift up. The order of cell labels in the vector will be used for setting the new cell identity.

If the input is a merged CellChat object and group.new = NULL, it will use the cell labels from one dataset with the maximum number of cell groups

If the input is a single CellChat object, 'group.new' must be defined.

a updated CellChat object

**Examples:**

Example 1 (unknown):
```unknown
liftCellChat(object, group.new = NULL)
```

Example 2 (R):
```R
liftCellChat(object, group.new = NULL)
```

---

## R: Generate ggplot2 colors

**URL:** http://127.0.0.1:9160/man_html/ggPalette.html

**Contents:**
- Generate ggplot2 colors
  - Description
  - Usage
  - Arguments

Generate ggplot2 colors

number of colors to generate

**Examples:**

Example 1 (unknown):
```unknown
ggPalette(n)
```

Example 2 (R):
```R
ggPalette(n)
```

---

## R: project data on graph by solving the linear equation (I -...

**URL:** http://127.0.0.1:9160/man_html/randomWalkBySolve.html

**Contents:**
- project data on graph by solving the linear equation (I - alpha*A) * E_sm = E * (1-alpha)
  - Description
  - Usage
  - Arguments
  - Value

project data on graph by solving the linear equation (I - alpha*A) * E_sm = E * (1-alpha)

initial data matrix [NxM]

adjacency matrix of graph to network project on will be column-normalized.

projecting coefficient (1 - restart probability of random walk)

network-projected gene expression

**Examples:**

Example 1 (unknown):
```unknown
randomWalkBySolve(E, A, alpha, normalizeAjdMatrix = c("rows", "columns"))
```

Example 2 (R):
```R
randomWalkBySolve(E, A, alpha, normalizeAjdMatrix = c("rows", "columns"))
```

---

## R: Update CellChatDB by integrating new L-R pairs from other...

**URL:** http://127.0.0.1:9160/man_html/updateCellChatDB.html

**Contents:**
- Update CellChatDB by integrating new L-R pairs from other resources or adding more information
  - Description
  - Usage
  - Arguments
  - Value
  - Examples

Update CellChatDB by integrating new L-R pairs from other resources or adding more information

a data frame of the customized ligand-receptor database with at least two columns named as 'ligand' and 'receptor'. We highly suggest users to provide a column of pathway information named 'pathway_name' associated with each L-R pair. Other optional columns include 'interaction_name' and 'interaction_name_2'. The default columns of CellChatDB can be checked via 'colnames(CellChatDB.human$interaction)'.

a data frame with at least one column named as 'Symbol'. "When setting gene_info = NULL, the input 'species_target' should be provided: either 'human' or 'mouse'.

a list consisting of other information including a dataframe named as 'complex' and a dataframe named as 'cofactor'. This additional information is not necessary. If other_info is provided, the 'complex' and 'cofactor' are dataframes with defined rownames.

a data frame with at least two columns named as 'Symbol' and 'AntibodyName', which will add a new column named 'AntibodyName' into 'db$geneInfo'.

whether to delete the interactions with missing pathway names when the column 'pathway_name' is provided in 'db'.

whether merging the input database with the existing CellChatDB. setting merged = TRUE, the input 'species_target' should be provided: either 'human' or 'mouse'.

the target species for output: either 'human' or 'mouse'.

a list consisting of the customized L-R database for further CellChat analysis

**Examples:**

Example 1 (unknown):
```unknown
updateCellChatDB(
  db,
  gene_info = NULL,
  other_info = NULL,
  gene_info_columnNew = NULL,
  trim.pathway = FALSE,
  merged = FALSE,
  species_target = NULL
)
```

Example 2 (R):
```R
updateCellChatDB(
  db,
  gene_info = NULL,
  other_info = NULL,
  gene_info_columnNew = NULL,
  trim.pathway = FALSE,
  merged = FALSE,
  species_target = NULL
)
```

Example 3 (unknown):
```unknown
gene_info_columnNew
```

Example 4 (unknown):
```unknown
trim.pathway
```

Example 5 (unknown):
```unknown
species_target
```

Example 6 (python):
```python
## Not run: 
# integrating new L-R pairs from other resources or utilizing a custom database `db.user`
db.new <- updateCellChatDB(db = db.user, gene_info = gene_info)
db.new <- updateCellChatDB(db = db.user, gene_info = NULL, species_target = "human")
# Alternatively, users can integrate the customized L-R pairs into the built-in CellChatDB
db.new <- updateCellChatDB(db = db.user, merged = TRUE, species_target = "human")
# Add new columns (e.g., AntibodyName) into gene_info
db.new.human <- updateCellChatDB(db = CellChatDB.human$interaction, gene_info = CellChatDB.human$geneInfo, other_info=list(complex = CellChatDB.human$complex, cofactor = CellChatDB.human$cofactor),gene_info_columnNew = gene_info_columnNew)

# Users can now use this new database in CellChat analysis
cellchat@DB <- db.new

## End(Not run)
```

Example 7 (R):
```R
## Not run: 
# integrating new L-R pairs from other resources or utilizing a custom database `db.user`
db.new <- updateCellChatDB(db = db.user, gene_info = gene_info)
db.new <- updateCellChatDB(db = db.user, gene_info = NULL, species_target = "human")
# Alternatively, users can integrate the customized L-R pairs into the built-in CellChatDB
db.new <- updateCellChatDB(db = db.user, merged = TRUE, species_target = "human")
# Add new columns (e.g., AntibodyName) into gene_info
db.new.human <- updateCellChatDB(db = CellChatDB.human$interaction, gene_info = CellChatDB.human$geneInfo, other_info=list(complex = CellChatDB.human$complex, cofactor = CellChatDB.human$cofactor),gene_info_columnNew = gene_info_columnNew)

# Users can now use this new database in CellChat analysis
cellchat@DB <- db.new

## End(Not run)
```

---
