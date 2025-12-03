# Cellchat-Pkg-Local-Fixed - Data Preprocessing

**Pages:** 5

---

## Scale the data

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

## Preprocessing multi-omics data and preparing the L-R database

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

## Normalize data using a scaling factor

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

## Smooth the gene expression data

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

## Scale a data matrix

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
