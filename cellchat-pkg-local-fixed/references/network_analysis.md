# Cellchat-Pkg-Local-Fixed - Network Analysis

**Pages:** 14

---

## Compute signaling network similarity for any pair of datasets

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

## 2D visualization of differential signaling roles (dominant senders (sources) or receivers (targets) ) of each cell group when comparing mutiple datasets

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

## Classification learning of the signaling networks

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

## Compute and visualize the contribution of each ligand-receptor pair in the overall signaling pathways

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

## Heatmap showing the centrality scores/importance of cell groups as senders, receivers, mediators and influencers in a single intercellular communication network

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

## Manifold learning of the signaling networks based on their similarity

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

## Heatmap showing the contribution of signals (signaling pathways or ligand-receptor pairs) to cell groups in terms of outgoing or incoming signaling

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

## Compute signaling network similarity for any pair of signaling networks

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

## Mapping the differential expressed genes (DEG) information onto the inferred cell-cell communications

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

## River plot showing the associations of latent patterns with cell groups and ligand-receptor pairs or signaling pathways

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

## 2D visualization of differential outgoing and incoming signaling associated with one cell group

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

## 2D visualization of dominant senders (sources) and receivers (targets)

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

## Compute the network centrality scores allowing identification of dominant senders, receivers, mediators and influencers in all inferred communication networks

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

## Dot plots showing the associations of latent patterns with cell groups and ligand-receptor pairs or signaling pathways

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
