# Cellchat-Pkg-Local-Fixed - Ligand Receptor

**Pages:** 6

---

## Chord diagram for visualizing cell-cell communication for a signaling pathway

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

## Rank ligand-receptor interactions for any pair of two cell groups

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

## Chord diagram for visualizing cell-cell communication for a set of ligands/receptors or signaling pathways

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

## The key slots used in the CellChat object are described below.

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

## Update the cell-cell communication array from a customized cell-cell-communication scores between different cell groups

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

## Extract L-R pairs associated with a given gene set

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
