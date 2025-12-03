# Archr-Local - Gene Analysis

**Pages:** 4

---

## Optimized discrete color palette generation

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_paletteDiscrete.html

**Contents:**
- Optimized discrete color palette generation
- Arguments
- Examples

This function assesses the number of inputs and returns a discrete color palette that is tailored to provide the most possible color contrast from the designated color set.

A character vector containing the sample names that will be used. Each entry in this character vector will be given a unique color from the designated palette set.

The name of a color palette provided in the ArchRPalettes list object.

A boolean variable that indicates whether to return the palette colors in reverse order.

**Examples:**

Example 1 (unknown):
```unknown
paletteDiscrete.Rd
```

Example 2 (unknown):
```unknown
paletteDiscrete(values = NULL, set = "stallion", reverse = FALSE)
```

Example 3 (r):
```r
paletteDiscrete(values = NULL, set = "stallion", reverse = FALSE)
```

Example 4 (r):
```r
paletteDiscrete(values = NULL, set = "stallion", reverse = FALSE)
```

Example 5 (unknown):
```unknown
ArchRPalettes
```

Example 6 (unknown):
```unknown
# Vector
v <- c("A", "B")

# Color Palette
pal <- paletteDiscrete(values = v)
```

Example 7 (r):
```r
# Vector
v <- c("A", "B")

# Color Palette
pal <- paletteDiscrete(values = v)
```

Example 8 (r):
```r
# Vector
v <- c("A", "B")

# Color Palette
pal <- paletteDiscrete(values = v)
```

---

## Create a gene annotation object for ArchR

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_createGeneAnnotation.html

**Contents:**
- Create a gene annotation object for ArchR
- Arguments
- Examples

This function will create a gene annotation object that can be used for creating ArrowFiles or an ArchRProject, etc.

A string that specifies the genome (ie "hg38", "hg19", "mm10", "mm9"). If genome is not supplied, TxDb and OrgDb are required. If genome is supplied, TxDb and OrgDb will be ignored.

A TxDb object (transcript database) from Bioconductor which contains information for gene/transcript coordinates. For example, from txdb <- TxDb.Hsapiens.UCSC.hg38.knownGene.

An OrgDb object (organism database) from Bioconductor which contains information for gene/transcript symbols from ids. For example, from orgdb <- org.Hs.eg.db.

A GRanges object containing gene coordinates (start to end). Must have a symbols column matching the symbols column of exons.

A GRanges object containing gene exon coordinates. Must have a symbols column matching the symbols column of genes.

A GRanges object containing standed transcription start site coordinates for computing TSS enrichment scores downstream.

annotation style to map between gene names and various gene identifiers e.g. "ENTREZID", "ENSEMBL".

A boolean for GenomicFeatures::genes(single.strand.genes.only) parameter

**Examples:**

Example 1 (unknown):
```unknown
createGeneAnnotation.Rd
```

Example 2 (unknown):
```unknown
createGeneAnnotation(
  genome = NULL,
  TxDb = NULL,
  OrgDb = NULL,
  genes = NULL,
  exons = NULL,
  TSS = NULL,
  annoStyle = NULL,
  singleStrand = TRUE
)
```

Example 3 (r):
```r
createGeneAnnotation(
  genome = NULL,
  TxDb = NULL,
  OrgDb = NULL,
  genes = NULL,
  exons = NULL,
  TSS = NULL,
  annoStyle = NULL,
  singleStrand = TRUE
)
```

Example 4 (r):
```r
createGeneAnnotation(
  genome = NULL,
  TxDb = NULL,
  OrgDb = NULL,
  genes = NULL,
  exons = NULL,
  TSS = NULL,
  annoStyle = NULL,
  singleStrand = TRUE
)
```

Example 5 (unknown):
```unknown
txdb <- TxDb.Hsapiens.UCSC.hg38.knownGene
```

Example 6 (unknown):
```unknown
orgdb <- org.Hs.eg.db
```

Example 7 (unknown):
```unknown
single.strand.genes.only
```

Example 8 (python):
```python
if (!require("TxDb.Hsapiens.UCSC.hg19.knownGene", quietly = TRUE)) BiocManager::install("TxDb.Hsapiens.UCSC.hg19.knownGene", update = FALSE)
if (!require("org.Hs.eg.db", quietly = TRUE)) BiocManager::install("org.Hs.eg.db", update = FALSE)
library(TxDb.Hsapiens.UCSC.hg19.knownGene)
library(org.Hs.eg.db)

# Get Txdb
TxDb <- TxDb.Hsapiens.UCSC.hg19.knownGene

# Get OrgDb
OrgDb <- org.Hs.eg.db

# Create Genome Annotation
geneAnno <- createGeneAnnotation(TxDb=TxDb, OrgDb=OrgDb)

# Also can create from a string if BSgenome exists
geneAnno <- createGeneAnnotation("hg19")
```

Example 9 (r):
```r
if (!require("TxDb.Hsapiens.UCSC.hg19.knownGene", quietly = TRUE)) BiocManager::install("TxDb.Hsapiens.UCSC.hg19.knownGene", update = FALSE)
if (!require("org.Hs.eg.db", quietly = TRUE)) BiocManager::install("org.Hs.eg.db", update = FALSE)
library(TxDb.Hsapiens.UCSC.hg19.knownGene)
library(org.Hs.eg.db)

# Get Txdb
TxDb <- TxDb.Hsapiens.UCSC.hg19.knownGene

# Get OrgDb
OrgDb <- org.Hs.eg.db

# Create Genome Annotation
geneAnno <- createGeneAnnotation(TxDb=TxDb, OrgDb=OrgDb)

# Also can create from a string if BSgenome exists
geneAnno <- createGeneAnnotation("hg19")
```

Example 10 (r):
```r
if (!require("TxDb.Hsapiens.UCSC.hg19.knownGene", quietly = TRUE)) BiocManager::install("TxDb.Hsapiens.UCSC.hg19.knownGene", update = FALSE)
if (!require("org.Hs.eg.db", quietly = TRUE)) BiocManager::install("org.Hs.eg.db", update = FALSE)
library(TxDb.Hsapiens.UCSC.hg19.knownGene)
library(org.Hs.eg.db)

# Get Txdb
TxDb <- TxDb.Hsapiens.UCSC.hg19.knownGene

# Get OrgDb
OrgDb <- org.Hs.eg.db

# Create Genome Annotation
geneAnno <- createGeneAnnotation(TxDb=TxDb, OrgDb=OrgDb)

# Also can create from a string if BSgenome exists
geneAnno <- createGeneAnnotation("hg19")
```

---

## Generic matching function for S4Vector objects

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_grapes-bcin-grapes.html

**Contents:**
- Generic matching function for S4Vector objects
- Arguments
- Examples

This function provides a generic matching function for S4Vector objects primarily to avoid ambiguity.

An S4Vector object to search for in table.

The set of S4Vector objects to serve as the base for the match function.

**Examples:**

Example 1 (unknown):
```unknown
grapes-bcin-grapes.Rd
```

Example 2 (unknown):
```unknown
x %bcin% table
```

Example 3 (r):
```r
x %bcin% table
```

Example 4 (r):
```r
x %bcin% table
```

Example 5 (unknown):
```unknown
#Test
Rle(c("A", "B", "C")) %bcin% Rle(c("A", "C"))
```

Example 6 (r):
```r
#Test
Rle(c("A", "B", "C")) %bcin% Rle(c("A", "C"))
```

Example 7 (r):
```r
#Test
Rle(c("A", "B", "C")) %bcin% Rle(c("A", "C"))
```

---

## Get the globally defined genome, the geneAnnotation, or genomeAnnotation objects associated with the globally defined genome.

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getArchRGenome.html

**Contents:**
- Get the globally defined genome, the geneAnnotation, or genomeAnnotation objects associated with the globally defined genome.
- Arguments
- Examples

This function will retrieve the genome that is currently in use by ArchR. Alternatively, this function can return either the geneAnnotation or the genomeAnnotation associated with the globally defined genome if desired.

A boolean value indicating whether the geneAnnotation associated with the ArchRGenome should be returned instead of the globally defined genome. The geneAnnotation is used downstream to calculate things like TSS Enrichment Scores. This function is not meant to be run with both geneAnnotation and genomeAnnotation set to TRUE (it is an either/or return value).

A boolean value indicating whether the genomeAnnotation associated with the ArchRGenome should be returned instead of the globally defined genome. The genomeAnnotation is used downstream to determine things like chromosome sizes and nucleotide content. This function is not meant to be run with both geneAnnotation and genomeAnnotation set to TRUE (it is an either/or return value).

**Examples:**

Example 1 (unknown):
```unknown
getArchRGenome.Rd
```

Example 2 (unknown):
```unknown
geneAnnotation
```

Example 3 (unknown):
```unknown
genomeAnnotation
```

Example 4 (unknown):
```unknown
getArchRGenome(geneAnnotation = FALSE, genomeAnnotation = FALSE)
```

Example 5 (r):
```r
getArchRGenome(geneAnnotation = FALSE, genomeAnnotation = FALSE)
```

Example 6 (r):
```r
getArchRGenome(geneAnnotation = FALSE, genomeAnnotation = FALSE)
```

Example 7 (unknown):
```unknown
geneAnnotation
```

Example 8 (unknown):
```unknown
geneAnnotation
```

Example 9 (unknown):
```unknown
geneAnnotation
```

Example 10 (unknown):
```unknown
genomeAnnotation
```

Example 11 (unknown):
```unknown
genomeAnnotation
```

Example 12 (unknown):
```unknown
genomeAnnotation
```

Example 13 (unknown):
```unknown
geneAnnotation
```

Example 14 (unknown):
```unknown
genomeAnnotation
```

Example 15 (unknown):
```unknown
# Get ArchR Genome to use globally
getArchRGenome()
```

Example 16 (r):
```r
# Get ArchR Genome to use globally
getArchRGenome()
```

Example 17 (r):
```r
# Get ArchR Genome to use globally
getArchRGenome()
```

---
