# Archr-Local - Export

**Pages:** 6

---

## Create a Confusion Matrix based on two value vectors

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_confusionMatrix.html

**Contents:**
- Create a Confusion Matrix based on two value vectors
- Arguments
- Examples

This function creates a confusion matrix based on two value vectors.

A character/numeric value vector to see concordance with j.

A character/numeric value vector to see concordance with i.

**Examples:**

Example 1 (unknown):
```unknown
confusionMatrix.Rd
```

Example 2 (unknown):
```unknown
confusionMatrix(i = NULL, j = NULL)
```

Example 3 (r):
```r
confusionMatrix(i = NULL, j = NULL)
```

Example 4 (r):
```r
confusionMatrix(i = NULL, j = NULL)
```

Example 5 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Overlap of Clusters and CellType
confusionMatrix(proj$Clusters, proj$CellType)

# Overlap of Cell Type and RNA Predict
confusionMatrix(proj$CellType, proj$predictedGroup_Un)
```

Example 6 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Overlap of Clusters and CellType
confusionMatrix(proj$Clusters, proj$CellType)

# Overlap of Cell Type and RNA Predict
confusionMatrix(proj$CellType, proj$predictedGroup_Un)
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Overlap of Clusters and CellType
confusionMatrix(proj$Clusters, proj$CellType)

# Overlap of Cell Type and RNA Predict
confusionMatrix(proj$CellType, proj$predictedGroup_Un)
```

---

## Project Bulk ATAC-seq data into single cell subspace

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_projectBulkATAC.html

**Contents:**
- Project Bulk ATAC-seq data into single cell subspace
- Arguments

This function will Project Bulk ATAC-seq data into single cell subspace.

An ArchRProject object containing the dimensionality reduction matrix passed by reducedDims.

A SummarizedExperiment object containing bulk ATAC-seq data.

A string specifying the name of the reducedDims object to be used.

A string specifying the name of the embedding object to be used.

An integer specifying the number of subsampled "pseudo single cells" per bulk sample.

A boolean value indicating whether to use verbose output during execution of this function. Can be set to FALSE for a cleaner output.

The number of threads used for parallel execution

A boolean value indicating whether to force the projection of bulk ATAC data even if fewer than 25% of the features are present in the bulk ATAC data set.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
projectBulkATAC.Rd
```

Example 2 (unknown):
```unknown
projectBulkATAC(
  ArchRProj = NULL,
  seATAC = NULL,
  reducedDims = "IterativeLSI",
  embedding = "UMAP",
  n = 250,
  verbose = TRUE,
  threads = getArchRThreads(),
  force = FALSE,
  logFile = createLogFile("projectBulkATAC")
)
```

Example 3 (r):
```r
projectBulkATAC(
  ArchRProj = NULL,
  seATAC = NULL,
  reducedDims = "IterativeLSI",
  embedding = "UMAP",
  n = 250,
  verbose = TRUE,
  threads = getArchRThreads(),
  force = FALSE,
  logFile = createLogFile("projectBulkATAC")
)
```

Example 4 (r):
```r
projectBulkATAC(
  ArchRProj = NULL,
  seATAC = NULL,
  reducedDims = "IterativeLSI",
  embedding = "UMAP",
  n = 250,
  verbose = TRUE,
  threads = getArchRThreads(),
  force = FALSE,
  logFile = createLogFile("projectBulkATAC")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
reducedDims
```

Example 7 (unknown):
```unknown
SummarizedExperiment
```

Example 8 (unknown):
```unknown
reducedDims
```

---

## Export Group Summarized Experiment

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getGroupSE.html

**Contents:**
- Export Group Summarized Experiment
- Arguments
- Examples

This function will group, summarize and export a summarized experiment for a assay in a ArchRProject.

An ArchRProject object.

The name of the matrix in the ArrowFiles. See getAvailableMatrices to see options

The name of the column in cellColData to use for grouping cells together for summarizing.

A boolean describing whether to divide by the number of cells.

Depth normalize to this value if not NULL.

An integer specifying the number of threads for parallel.

A boolean specifying to print messages during computation.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
getGroupSE.Rd
```

Example 2 (unknown):
```unknown
getGroupSE(
  ArchRProj = NULL,
  useMatrix = NULL,
  groupBy = "Sample",
  divideN = TRUE,
  scaleTo = NULL,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("getGroupSE")
)
```

Example 3 (r):
```r
getGroupSE(
  ArchRProj = NULL,
  useMatrix = NULL,
  groupBy = "Sample",
  divideN = TRUE,
  scaleTo = NULL,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("getGroupSE")
)
```

Example 4 (r):
```r
getGroupSE(
  ArchRProj = NULL,
  useMatrix = NULL,
  groupBy = "Sample",
  divideN = TRUE,
  scaleTo = NULL,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("getGroupSE")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
cellColData
```

Example 7 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Group SE
se <- getGroupSE(proj, useMatrix = "PeakMatrix", groupBy = "Clusters")
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Group SE
se <- getGroupSE(proj, useMatrix = "PeakMatrix", groupBy = "Clusters")
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Group SE
se <- getGroupSE(proj, useMatrix = "PeakMatrix", groupBy = "Clusters")
```

---

## Impute a matrix with impute weights

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_imputeMatrix.html

**Contents:**
- Impute a matrix with impute weights
- Arguments
- Examples

This function gets imputation weights from an ArchRProject to impute a numerical matrix

A matrix or sparseMatrix of class dgCMatrix to be imputed.

An R object containing impute weights as returned by getImputeWeights(ArchRProj). See addImputeWeights() for more details.

The number of threads to be used for parallel computing.

A boolean value indicating whether to use verbose output during execution of this function. Can be set to FALSE for a cleaner output.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
imputeMatrix.Rd
```

Example 2 (unknown):
```unknown
imputeMatrix(
  mat = NULL,
  imputeWeights = NULL,
  threads = getArchRThreads(),
  verbose = FALSE,
  logFile = createLogFile("imputeMatrix")
)
```

Example 3 (r):
```r
imputeMatrix(
  mat = NULL,
  imputeWeights = NULL,
  threads = getArchRThreads(),
  verbose = FALSE,
  logFile = createLogFile("imputeMatrix")
)
```

Example 4 (r):
```r
imputeMatrix(
  mat = NULL,
  imputeWeights = NULL,
  threads = getArchRThreads(),
  verbose = FALSE,
  logFile = createLogFile("imputeMatrix")
)
```

Example 5 (unknown):
```unknown
getImputeWeights(ArchRProj)
```

Example 6 (unknown):
```unknown
addImputeWeights()
```

Example 7 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Impute Weights
proj <- addImputeWeights(proj)

# Get Impute Weights
iW <- getImputeWeights(proj)

# Get Matrix
se <- getMatrixFromProject(proj, useMatrix = "GeneScoreMatrix")

# Impute
mat <- imputeMatrix(assay(se), iW)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Impute Weights
proj <- addImputeWeights(proj)

# Get Impute Weights
iW <- getImputeWeights(proj)

# Get Matrix
se <- getMatrixFromProject(proj, useMatrix = "GeneScoreMatrix")

# Impute
mat <- imputeMatrix(assay(se), iW)
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Impute Weights
proj <- addImputeWeights(proj)

# Get Impute Weights
iW <- getImputeWeights(proj)

# Get Matrix
se <- getMatrixFromProject(proj, useMatrix = "GeneScoreMatrix")

# Impute
mat <- imputeMatrix(assay(se), iW)
```

---

## Get a data matrix stored in an ArrowFile

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getMatrixFromArrow.html

**Contents:**
- Get a data matrix stored in an ArrowFile
- Arguments
- Examples

This function gets a given data matrix from an individual ArrowFile.

The path to an ArrowFile from which the selected data matrix should be obtained.

The name of the data matrix to retrieve from the given ArrowFile. Options include "TileMatrix", "GeneScoreMatrix", etc.

A character vector of chromosome names to be used to subset the data matrix being obtained.

A character vector containing the seqnames of the chromosomes that should be excluded from this analysis.

A character vector indicating the cell names of a subset of cells from which fragments whould be extracted. This allows for extraction of fragments from only a subset of selected cells. By default, this function will extract all cells from the provided ArrowFile using getCellNames().

An ArchRProject object to be used for getting additional information for cells in cellColData. In some cases, data exists within the ArchRProject object that does not exist within the ArrowFiles. To access this data, you can provide the ArchRProject object here.

A boolean value indicating whether to use verbose output during execution of this function. Can be set to FALSE for a cleaner output.

A boolean value indicating whether the matrix should be binarized before return. This is often desired when working with insertion counts.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
getMatrixFromArrow.Rd
```

Example 2 (unknown):
```unknown
getMatrixFromArrow(
  ArrowFile = NULL,
  useMatrix = "GeneScoreMatrix",
  useSeqnames = NULL,
  excludeChr = NULL,
  cellNames = NULL,
  ArchRProj = NULL,
  verbose = TRUE,
  binarize = FALSE,
  logFile = createLogFile("getMatrixFromArrow")
)
```

Example 3 (r):
```r
getMatrixFromArrow(
  ArrowFile = NULL,
  useMatrix = "GeneScoreMatrix",
  useSeqnames = NULL,
  excludeChr = NULL,
  cellNames = NULL,
  ArchRProj = NULL,
  verbose = TRUE,
  binarize = FALSE,
  logFile = createLogFile("getMatrixFromArrow")
)
```

Example 4 (r):
```r
getMatrixFromArrow(
  ArrowFile = NULL,
  useMatrix = "GeneScoreMatrix",
  useSeqnames = NULL,
  excludeChr = NULL,
  cellNames = NULL,
  ArchRProj = NULL,
  verbose = TRUE,
  binarize = FALSE,
  logFile = createLogFile("getMatrixFromArrow")
)
```

Example 5 (unknown):
```unknown
getCellNames()
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
cellColData
```

Example 8 (unknown):
```unknown
ArchRProject
```

Example 9 (unknown):
```unknown
ArchRProject
```

Example 10 (unknown):
```unknown
#Get Test Arrow
arrow <- getTestArrow()

# Get Fragments
se <- getMatrixFromArrow(arrow)
```

Example 11 (r):
```r
#Get Test Arrow
arrow <- getTestArrow()

# Get Fragments
se <- getMatrixFromArrow(arrow)
```

Example 12 (r):
```r
#Get Test Arrow
arrow <- getTestArrow()

# Get Fragments
se <- getMatrixFromArrow(arrow)
```

---

## Import Feature Matrix from 10x Feature HDF5 file.

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_import10xFeatureMatrix.html

**Contents:**
- Import Feature Matrix from 10x Feature HDF5 file.
- Arguments

This function will import the feature matrix from a 10x feature hdf5 file.

A character of paths to 10x feature hdf5 file(s). These will traditionally have a suffix similar to "filtered_feature_bc_matrix.h5".

A character of sample names associated with each input file.

Only relevant when multiple input files are used. A boolean that indictes whether rows (genes) that do not match perfectly in the matrices should be removed (strictMatch = TRUE) or coerced (strictMatch = FALSE). Cell Ranger seems to occassionally use different ensembl ids for the same gene across different samples. If you are comfortable tolerating such mismatches, you can coerce all matrices to fit together, in which case the gene metadata present in the first listed sample will be applied to all matrices for that particular gene entry. Sometimes, the h5 files from Cell Ranger have mismatches in the actual gene names. See the force paramter for handling mismatched gene names.

Only relevant when multiple input files are used. A boolean that indicates whether messaging about mismatches should be verbose (TRUE) or minimal (FALSE)

The name of the feature to extract from the 10x feature file. See https://support.10xgenomics.com/single-cell-gene-expression/software/pipelines/latest/advanced/h5_matrices for more information.

A genomic ranges object containing a "name" column to help fill missing 10x intervals for RSE. With the default CellRanger output, mitochondrial genes are not given genomic ranges. If you wish to recover these transcripts, for example for QC-based filtering, you must provide ranges for these genes. The same applies for any genes in the provided h5 files that are missing ranges. As an example, in hg38 you could use Bioconductors features = genes(EnsDb.Hsapiens.v86::EnsDb.Hsapiens.v86). Note that you must load the corresponding Bioconductor package to have access to the genes function.

A character vector of gene names to be excluded from the returned SummarizedExperiment object. This can be useful when dealing with very large datasets because R has an upper limit for how large a given object can be. If you have >1.5 million cells, you cannot create a matrix in R with all ~30,000 genes so you can use this parameter to remove genes upfront.

**Examples:**

Example 1 (unknown):
```unknown
import10xFeatureMatrix.Rd
```

Example 2 (unknown):
```unknown
import10xFeatureMatrix(
  input = NULL,
  names = NULL,
  strictMatch = TRUE,
  verbose = TRUE,
  featureType = "Gene Expression",
  features = NULL,
  genesToExclude = NULL,
  force = FALSE
)
```

Example 3 (r):
```r
import10xFeatureMatrix(
  input = NULL,
  names = NULL,
  strictMatch = TRUE,
  verbose = TRUE,
  featureType = "Gene Expression",
  features = NULL,
  genesToExclude = NULL,
  force = FALSE
)
```

Example 4 (r):
```r
import10xFeatureMatrix(
  input = NULL,
  names = NULL,
  strictMatch = TRUE,
  verbose = TRUE,
  featureType = "Gene Expression",
  features = NULL,
  genesToExclude = NULL,
  force = FALSE
)
```

Example 5 (unknown):
```unknown
strictMatch = TRUE
```

Example 6 (unknown):
```unknown
strictMatch = FALSE
```

Example 7 (unknown):
```unknown
features = genes(EnsDb.Hsapiens.v86::EnsDb.Hsapiens.v86)
```

Example 8 (unknown):
```unknown
SummarizedExperiment
```

---
