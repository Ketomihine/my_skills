# Cellchat-Pkg-Local-Fixed - Advanced Methods

**Pages:** 5

---

## Calculate the aggregated network by counting the number of links or summarizing the communication probability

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

## Update a CellChat object by lifting up the cell groups to the same cell labels across all datasets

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

## Build SNN matrix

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

## project data on graph by solving the linear equation (I - alpha*A) * E_sm = E * (1-alpha)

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

## Merge CellChat objects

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
