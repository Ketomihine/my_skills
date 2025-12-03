# Cellchat-Pkg-Local-Fixed - Enrichment Analysis

**Pages:** 5

---

## Compute and visualize the enrichment score of ligand-receptor pairs in one condition compared to another condition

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

## Identify all the significant interactions (L-R pairs) and related signaling genes for a given signaling pathway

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

## Find the enriched signaling according to the genes (e.g.DEGs) and cell groups of interest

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

## Identify all the significant interactions (L-R pairs) from some cell groups to other cell groups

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

## Identify all the significant interactions (L-R pairs) and related signaling genes for a given signaling pathway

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
