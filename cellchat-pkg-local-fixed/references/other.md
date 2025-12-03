# Cellchat-Pkg-Local-Fixed - Other

**Pages:** 29

---

## Compute the structural distance between two signaling networks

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

## Compute the maximum value of certain measures in the inferred cell-cell communication networks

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

## extract the max value of the y axis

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

## Column-normalize a sparse, symmetric matrix (using the l1 norm) so that each column sums to 1.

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

## Update a single CellChat object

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

## Rank the similarity of the shared signaling pathways based on their joint manifold learning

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

## Combine gene expression from projected space (that of the network) with the expression of genes that were not projected (not present in network)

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

## Generate a Shiny App for interactive exploration of CellChat's outputs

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

## Human Protein-Protein interactions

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

## Compute averaged expression values for each cell group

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

## ggplot theme in CellChat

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

## Mouse Protein-Protein interactions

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

## Set the default identity of cells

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

## show method for CellChat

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

## Perform network projecting on network when the network genes and the experiment genes aren't exactly the same.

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

## Rank signaling networks based on the information flow or the number of interactions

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

## compute the node distance matrix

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

## Create a new CellChat object from a data matrix, Seurat or SingleCellExperiment object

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

## Downsampling single cell data using geometric sketching algorithm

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

## check the official Gene Symbol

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

## generate circle symbol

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

## Row-normalize a sparse, symmetric matrix (using the l1 norm) so that each row sums to 1.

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

## Add a reduced space of the data into CellChat object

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

## Subset the expression data of signaling genes for saving computation cost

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

## Compute eigenvalues of associated Laplacian matrix of a given matrix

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

## Project the gene expression matrix onto a lower space of the genes defined in the projecting network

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

## compute nnd

**URL:** http://127.0.0.1:9160/man_html/nnd.html

**Contents:**
- compute nnd
  - Description
  - Usage
  - Arguments

---

## Subset CellChat object using a portion of cells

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

## Add the cell information into meta slot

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
