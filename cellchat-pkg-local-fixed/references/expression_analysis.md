# Cellchat-Pkg-Local-Fixed - Expression Analysis

**Pages:** 12

---

## Extract the gene name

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

## Compute the expression of ligands or receptors using geometric mean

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

## Modeling the effect of agonist on the ligand-receptor interaction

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

## Compute the expression of complex in individual cells using geometric mean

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

## Modeling the effect of agonist on the ligand-receptor interaction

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

## Identify over-expressed ligands and (complex) receptors associated with each cell group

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

## Extract the signaling gene names from ligand-receptor pairs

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

## Identify over-expressed signaling genes associated with each cell group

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

## Modeling the effect of antagonist on the ligand-receptor interaction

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

## Modeling the effect of coreceptor on the ligand-receptor interaction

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

## A Seurat wrapper function for plotting gene expression using violin plot, dot plot or bar plot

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

## Modeling the effect of antagonist on the ligand-receptor interaction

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
