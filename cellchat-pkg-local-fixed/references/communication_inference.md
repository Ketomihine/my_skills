# Cellchat-Pkg-Local-Fixed - Communication Inference

**Pages:** 8

---

## Select the number of the patterns for running 'identifyCommunicationPatterns'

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

## Subset the inferred cell-cell communications of interest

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

## Compute the communication probability on signaling pathway level by summarizing all related ligands/receptors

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

## Identification of major signals for specific cell groups and general communication patterns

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

## Update and re-order the cell group names after running 'computeCommunProb'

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

## Compute the communication probability/strength between any interacting cell groups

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

## Filter cell-cell communication if there are only few number of cells in certain cell groups or inconsistent cell-cell communication across samples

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

## Subset the inferred cell-cell communications of interest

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
