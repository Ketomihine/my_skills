# Archr-Local - Project Management

**Pages:** 86

---

## Add Group Coverages to an ArchRProject object

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addGroupCoverages.html

**Contents:**
- Add Group Coverages to an ArchRProject object
- Arguments
- Examples

This function will merge cells within each designated cell group for the generation of pseudo-bulk replicates and then merge these replicates into a single insertion coverage file.

An ArchRProject object.

The name of the column in cellColData to use for grouping multiple cells together prior to generation of the insertion coverage file.

A boolean value indicating whether to use sample labels to create sample-aware subgroupings during as pseudo-bulk replicate generation.

The name of a column in cellColData to use to identify samples. In most cases, this parameter should be left as Sample and you should only use this parameter if you do not want to use the default sample labels stored in cellColData$Sample. However, if your individual Arrow files do not map to individual samples, then you should set this parameter to accurately identify your samples. This is the case in (for example) multiplexing applications where cells from different biological samples are mixed into the same reaction and demultiplexed based on a lipid barcode or genotype.

The minimum number of cells required in a given cell group to permit insertion coverage file generation.

The maximum number of cells to use during insertion coverage file generation.

The maximum number of fragments per cell group to use in insertion coverage file generation. This prevents the generation of excessively large files which would negatively impact memory requirements.

The minimum number of pseudo-bulk replicates to be generated.

The maximum number of pseudo-bulk replicates to be generated.

The fraction of the total cells that can be sampled to generate any given pseudo-bulk replicate.

A character vector containing the seqnames of the chromosomes that should be excluded from this analysis.

The length of the k-mer used for estimating Tn5 bias.

The number of threads to be used for parallel computing.

A boolean value that indicates whether to return sample-guided cell-groupings without creating coverages. This is used mainly in addReproduciblePeakSet() when MACS2 is not being used to call peaks but rather peaks are called from a TileMatrix (peakMethod = "Tiles").

A list of parameters to be passed for biocparallel/batchtools parallel computing.

A boolean value that indicates whether or not to skip validation and overwrite the relevant data in the ArchRProject object if insertion coverage / pseudo-bulk replicate information already exists.

A boolean value that determines whether standard output includes verbose sections.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addGroupCoverages.Rd
```

Example 2 (unknown):
```unknown
addGroupCoverages(
  ArchRProj = NULL,
  groupBy = "Clusters",
  useLabels = TRUE,
  sampleLabels = "Sample",
  minCells = 40,
  maxCells = 500,
  maxFragments = 25 * 10^6,
  minReplicates = 2,
  maxReplicates = 5,
  sampleRatio = 0.8,
  excludeChr = NULL,
  kmerLength = 6,
  threads = getArchRThreads(),
  returnGroups = FALSE,
  parallelParam = NULL,
  force = FALSE,
  verbose = TRUE,
  logFile = createLogFile("addGroupCoverages")
)
```

Example 3 (r):
```r
addGroupCoverages(
  ArchRProj = NULL,
  groupBy = "Clusters",
  useLabels = TRUE,
  sampleLabels = "Sample",
  minCells = 40,
  maxCells = 500,
  maxFragments = 25 * 10^6,
  minReplicates = 2,
  maxReplicates = 5,
  sampleRatio = 0.8,
  excludeChr = NULL,
  kmerLength = 6,
  threads = getArchRThreads(),
  returnGroups = FALSE,
  parallelParam = NULL,
  force = FALSE,
  verbose = TRUE,
  logFile = createLogFile("addGroupCoverages")
)
```

Example 4 (r):
```r
addGroupCoverages(
  ArchRProj = NULL,
  groupBy = "Clusters",
  useLabels = TRUE,
  sampleLabels = "Sample",
  minCells = 40,
  maxCells = 500,
  maxFragments = 25 * 10^6,
  minReplicates = 2,
  maxReplicates = 5,
  sampleRatio = 0.8,
  excludeChr = NULL,
  kmerLength = 6,
  threads = getArchRThreads(),
  returnGroups = FALSE,
  parallelParam = NULL,
  force = FALSE,
  verbose = TRUE,
  logFile = createLogFile("addGroupCoverages")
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
cellColData
```

Example 8 (unknown):
```unknown
cellColData$Sample
```

Example 9 (unknown):
```unknown
addReproduciblePeakSet()
```

Example 10 (unknown):
```unknown
peakMethod = "Tiles"
```

Example 11 (unknown):
```unknown
ArchRProject
```

Example 12 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Group Coverages
proj <- addGroupCoverages(proj, force = TRUE)
```

Example 13 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Group Coverages
proj <- addGroupCoverages(proj, force = TRUE)
```

Example 14 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Group Coverages
proj <- addGroupCoverages(proj, force = TRUE)
```

---

## Get embedding information stored in an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getEmbedding.html

**Contents:**
- Get embedding information stored in an ArchRProject
- Arguments
- Examples

This function gets an embedding (i.e. UMAP) from a given ArchRProject.

An ArchRProject object.

The name of the embeddings object (i.e. UMAP, TSNE see embeddingOut of the addEmbeddings() function) to retrieve from the designated ArchRProject.

A boolean value indicating whether to return the embedding object as a data.frame. Otherwise, it will return the full embedding object.

**Examples:**

Example 1 (unknown):
```unknown
getEmbedding.Rd
```

Example 2 (unknown):
```unknown
getEmbedding(ArchRProj = NULL, embedding = "UMAP", returnDF = TRUE)
```

Example 3 (r):
```r
getEmbedding(ArchRProj = NULL, embedding = "UMAP", returnDF = TRUE)
```

Example 4 (r):
```r
getEmbedding(ArchRProj = NULL, embedding = "UMAP", returnDF = TRUE)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
embeddingOut
```

Example 7 (unknown):
```unknown
addEmbeddings()
```

Example 8 (unknown):
```unknown
ArchRProject
```

Example 9 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get UMAP
getEmbedding(proj, embedding = "UMAP")
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get UMAP
getEmbedding(proj, embedding = "UMAP")
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get UMAP
getEmbedding(proj, embedding = "UMAP")
```

---

## Add motif annotations to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addMotifAnnotations.html

**Contents:**
- Add motif annotations to an ArchRProject
- Arguments
- Examples

This function adds information about which peaks contain motifs to a given ArchRProject. For each peak, a binary value is stored indicating whether each motif is observed within the peak region.

An ArchRProject object.

The name of a curated motif set to be used for annotation. Options include: (i) "JASPAR2016", "JASPAR2018", "JASPAR2020" which gives the 2016, 2018, or 2020 version of JASPAR motifs, (ii) one of "cisbp", "encode", or "homer" which gives the corresponding motif sets from the chromVAR package, or (iii) "vierstra" which gives the clustered archetype motifs created by Jeff Vierstra (https://github.com/jvierstra/motif-clustering).

The name of the peakAnnotation object to be stored in the provided ArchRProject

The latin name of the species relevant to the supplied ArchRProject. This is used for identifying which motif to be used from CisBP/JASPAR. For JASPAR, species is passed to TFBS::getMatrixSet and some species names are not recognized. In these cases it is possible to use the NCBI taxonomy ID. By default, this function will attempt to guess the species based on the value from getGenome().

If one of the JASPAR motif sets is used via motifSet, this parameter allows you to indicate the JASPAR collection to be used. See getMatrixSet() from TFBSTools for all options to supply for collection. If motifSet is "vierstra", then this must either be "archetype" (for the v2.1 clustered models) or "individual" (for the original v1 individual motif models). NOTE: vierstra archetype motifs are currently in beta and have not been finalized by Jeff Vierstra.

A custom set of motif PWMs as a PWMatrixList to be used instead of motifSet for adding motif annotations. If motifPWMs is used, motifSet will be ignored.

The p-value cutoff to be used for motif search. The p-value is determined vs a background set of sequences (see MOODS for more details on this determination).

The width in basepairs to consider for motif matches. See the motimatchr package for more information.

An integer specifying version 1 or version 2 of chromVARmotifs see github for more info GreenleafLab/chromVARmotifs.

A boolean value indicating whether to force the peakAnnotation object indicated by annoName to be overwritten if it already exists in the given ArchRProject.

The path to a file to be used for logging ArchR output.

Additional parameters to be passed to TFBSTools::getMatrixSet for getting a JASPAR PWM object.

**Examples:**

Example 1 (unknown):
```unknown
addMotifAnnotations.Rd
```

Example 2 (unknown):
```unknown
addMotifAnnotations(
  ArchRProj = NULL,
  motifSet = "cisbp",
  annoName = "Motif",
  species = NULL,
  collection = "CORE",
  motifPWMs = NULL,
  cutOff = 5e-05,
  width = 7,
  version = 2,
  force = FALSE,
  logFile = createLogFile("addMotifAnnotations"),
  ...
)
```

Example 3 (r):
```r
addMotifAnnotations(
  ArchRProj = NULL,
  motifSet = "cisbp",
  annoName = "Motif",
  species = NULL,
  collection = "CORE",
  motifPWMs = NULL,
  cutOff = 5e-05,
  width = 7,
  version = 2,
  force = FALSE,
  logFile = createLogFile("addMotifAnnotations"),
  ...
)
```

Example 4 (r):
```r
addMotifAnnotations(
  ArchRProj = NULL,
  motifSet = "cisbp",
  annoName = "Motif",
  species = NULL,
  collection = "CORE",
  motifPWMs = NULL,
  cutOff = 5e-05,
  width = 7,
  version = 2,
  force = FALSE,
  logFile = createLogFile("addMotifAnnotations"),
  ...
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
peakAnnotation
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
ArchRProject
```

Example 9 (unknown):
```unknown
TFBS::getMatrixSet
```

Example 10 (unknown):
```unknown
getGenome()
```

Example 11 (unknown):
```unknown
getMatrixSet()
```

Example 12 (unknown):
```unknown
peakAnnotation
```

Example 13 (unknown):
```unknown
ArchRProject
```

Example 14 (unknown):
```unknown
TFBSTools::getMatrixSet
```

Example 15 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Motif Annotations
proj <- addMotifAnnotations(proj, motifSet = "cisbptest", annoName = "test")
```

Example 16 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Motif Annotations
proj <- addMotifAnnotations(proj, motifSet = "cisbptest", annoName = "test")
```

Example 17 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Motif Annotations
proj <- addMotifAnnotations(proj, motifSet = "cisbptest", annoName = "test")
```

---

## Get the fragments from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getFragmentsFromProject.html

**Contents:**
- Get the fragments from an ArchRProject
- Arguments
- Examples

This function retrieves the fragments from a given ArchRProject as a GRangesList object.

A Genomic Ranges object to subset fragments by.

A character vector indicating the cell names of a subset of cells from which fragments whould be extracted. This allows for extraction of fragments from only a subset of selected cells. By default, this function will extract all cells from the provided ArrowFile using getCellNames().

A boolean value indicating whether to use verbose output during execution of this function. Can be set to FALSE for a cleaner output.

The path to a file to be used for logging ArchR output.

An ArchRProject object to get fragments from.

**Examples:**

Example 1 (unknown):
```unknown
getFragmentsFromProject.Rd
```

Example 2 (unknown):
```unknown
getFragmentsFromProject(
  ArchRProj = NULL,
  subsetBy = NULL,
  cellNames = NULL,
  verbose = FALSE,
  logFile = createLogFile("getFragmentsFromProject")
)
```

Example 3 (r):
```r
getFragmentsFromProject(
  ArchRProj = NULL,
  subsetBy = NULL,
  cellNames = NULL,
  verbose = FALSE,
  logFile = createLogFile("getFragmentsFromProject")
)
```

Example 4 (r):
```r
getFragmentsFromProject(
  ArchRProj = NULL,
  subsetBy = NULL,
  cellNames = NULL,
  verbose = FALSE,
  logFile = createLogFile("getFragmentsFromProject")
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
#Get Test Project
proj <- getTestProject()

# Get Fragments
frags <- getFragmentsFromProject(proj)
```

Example 8 (r):
```r
#Get Test Project
proj <- getTestProject()

# Get Fragments
frags <- getFragmentsFromProject(proj)
```

Example 9 (r):
```r
#Get Test Project
proj <- getTestProject()

# Get Fragments
frags <- getFragmentsFromProject(proj)
```

---

## Get peak annotation positions from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getPositions.html

**Contents:**
- Get peak annotation positions from an ArchRProject
- Arguments
- Examples

This function gets the peak annotation positions (i.e. Motifs) from a given ArchRProject.

An ArchRProject object.

The name of the peakAnnotation object (i.e. Motifs) to retrieve from the designated ArchRProject.

The name of a specific annotation to subset within the peakAnnotation.

**Examples:**

Example 1 (unknown):
```unknown
getPositions.Rd
```

Example 2 (unknown):
```unknown
getPositions(ArchRProj = NULL, name = NULL, annoName = NULL)
```

Example 3 (r):
```r
getPositions(ArchRProj = NULL, name = NULL, annoName = NULL)
```

Example 4 (r):
```r
getPositions(ArchRProj = NULL, name = NULL, annoName = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
peakAnnotation
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
peakAnnotation
```

Example 9 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Annotation Positions
positions <- getPositions(proj)
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Annotation Positions
positions <- getPositions(proj)
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Annotation Positions
positions <- getPositions(proj)
```

---

## Add Doublet Scores to a collection of ArrowFiles or an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addDoubletScores.html

**Contents:**
- Add Doublet Scores to a collection of ArrowFiles or an ArchRProject
- Arguments
- Examples

For each sample in the ArrowFiles or ArchRProject provided, this function will independently assign inferred doublet information to each cell. This allows for removing strong heterotypic doublet-based clusters downstream. A doublet results from a droplet that contained two cells, causing the ATAC-seq data to be a mixture of the signal from each cell.

An ArchRProject object or a character vector containing the paths to the ArrowFiles to be used.

The name of the matrix to be used for performing doublet identification analyses. Options include "TileMatrix" and "PeakMatrix".

The number of cells neighboring a simulated doublet to be considered as putative doublets.

The number of times to simulate nCell (number of cells in the sample) doublets to use for doublet simulation when calculating doublet scores.

A vector containing the dimensions from the reducedDims object to use in clustering.

A number or string indicating the order of operations in the TF-IDF normalization. Possible values are: 1 or "tf-logidf", 2 or "log(tf-idf)", and 3 or "logtf-logidf".

A boolean that indicates whether to z-score the reduced dimensions for each cell during the LSI method performed for doublet determination. This is useful for minimizing the contribution of strong biases (dominating early PCs) and lowly abundant populations. However, this may lead to stronger sample-specific biases since it is over-weighting latent PCs.

A numeric cutoff for the correlation of each dimension to the sequencing depth. If the dimension has a correlation to sequencing depth that is greater than the corCutOff, it will be excluded from analysis.

The name of the dimensionality reduction method to be used for k-nearest neighbors calculation. Possible values are "UMAP" or "LSI".

The list of parameters to pass to the UMAP function if "UMAP" is designated to knnMethod. See the function umap in the uwot package.

The list of parameters to pass to the IterativeLSI() function. See IterativeLSI().

The relative path to the output directory for relevant plots/results from doublet identification.

The number of threads to be used for parallel computing.

If the UMAP projection is not accurate (when R < 0.8 for the reprojection of the training data - this occurs when you have a very homogenous population of cells), setting force=FALSE will return -1 for all doubletScores and doubletEnrichments. If you would like to override this (not recommended!), you can bypass this warning by setting force=TRUE.

A list of parameters to be passed for biocparallel/batchtools parallel computing.

A boolean value that determines whether standard output is printed.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addDoubletScores.Rd
```

Example 2 (unknown):
```unknown
addDoubletScores(
  input = NULL,
  useMatrix = "TileMatrix",
  k = 10,
  nTrials = 5,
  dimsToUse = 1:30,
  LSIMethod = 1,
  scaleDims = FALSE,
  corCutOff = 0.75,
  knnMethod = "UMAP",
  UMAPParams = list(n_neighbors = 40, min_dist = 0.4, metric = "euclidean", verbose =
    FALSE),
  LSIParams = list(outlierQuantiles = NULL, filterBias = FALSE),
  outDir = getOutputDirectory(input),
  threads = getArchRThreads(),
  force = FALSE,
  parallelParam = NULL,
  verbose = TRUE,
  logFile = createLogFile("addDoubletScores")
)
```

Example 3 (r):
```r
addDoubletScores(
  input = NULL,
  useMatrix = "TileMatrix",
  k = 10,
  nTrials = 5,
  dimsToUse = 1:30,
  LSIMethod = 1,
  scaleDims = FALSE,
  corCutOff = 0.75,
  knnMethod = "UMAP",
  UMAPParams = list(n_neighbors = 40, min_dist = 0.4, metric = "euclidean", verbose =
    FALSE),
  LSIParams = list(outlierQuantiles = NULL, filterBias = FALSE),
  outDir = getOutputDirectory(input),
  threads = getArchRThreads(),
  force = FALSE,
  parallelParam = NULL,
  verbose = TRUE,
  logFile = createLogFile("addDoubletScores")
)
```

Example 4 (r):
```r
addDoubletScores(
  input = NULL,
  useMatrix = "TileMatrix",
  k = 10,
  nTrials = 5,
  dimsToUse = 1:30,
  LSIMethod = 1,
  scaleDims = FALSE,
  corCutOff = 0.75,
  knnMethod = "UMAP",
  UMAPParams = list(n_neighbors = 40, min_dist = 0.4, metric = "euclidean", verbose =
    FALSE),
  LSIParams = list(outlierQuantiles = NULL, filterBias = FALSE),
  outDir = getOutputDirectory(input),
  threads = getArchRThreads(),
  force = FALSE,
  parallelParam = NULL,
  verbose = TRUE,
  logFile = createLogFile("addDoubletScores")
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
IterativeLSI()
```

Example 8 (unknown):
```unknown
IterativeLSI()
```

Example 9 (unknown):
```unknown
force=FALSE
```

Example 10 (javascript):
```javascript
# Get Test ArchR Project
proj <- getTestProject()

# Add Doublet Scores for Small Project
proj <- addDoubletScores(proj, dimsToUse = 1:5, LSIParams = list(dimsToUse = 1:5, varFeatures=1000, iterations = 2))
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Doublet Scores for Small Project
proj <- addDoubletScores(proj, dimsToUse = 1:5, LSIParams = list(dimsToUse = 1:5, varFeatures=1000, iterations = 2))
```

Example 12 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Doublet Scores for Small Project
proj <- addDoubletScores(proj, dimsToUse = 1:5, LSIParams = list(dimsToUse = 1:5, varFeatures=1000, iterations = 2))
```

---

## Load Previous ArchRProject into R

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_loadArchRProject.html

**Contents:**
- Load Previous ArchRProject into R
- Arguments
- Examples

This function will load a previously saved ArchRProject and re-normalize paths for usage.

A character path to an ArchRProject directory that was previously saved using saveArchRProject().

A boolean value indicating whether missing optional ArchRProject components (i.e. peak annotations / background peaks) should be ignored when re-normalizing file paths. If set to FALSE loading of the ArchRProject will fail unless all components can be found.

A boolean value indicating whether to show the ascii ArchR logo after successful creation of an ArchRProject.

**Examples:**

Example 1 (unknown):
```unknown
loadArchRProject.Rd
```

Example 2 (unknown):
```unknown
loadArchRProject(path = "./", force = FALSE, showLogo = TRUE)
```

Example 3 (r):
```r
loadArchRProject(path = "./", force = FALSE, showLogo = TRUE)
```

Example 4 (r):
```r
loadArchRProject(path = "./", force = FALSE, showLogo = TRUE)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
saveArchRProject()
```

Example 7 (unknown):
```unknown
ArchRProject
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
# Get Small PBMC Project Location
zipProj <- file.path(system.file("testdata", package="ArchR"), "PBSmall.zip")

# Copy to current directory
file.copy(zipProj, basename(zipProj), overwrite = TRUE)

# Unzip
unzip(basename(zipProj), overwrite = TRUE)

# Remove
file.remove(basename(zipProj))

# Load
loadArchRProject("PBSmall")
```

Example 11 (r):
```r
# Get Small PBMC Project Location
zipProj <- file.path(system.file("testdata", package="ArchR"), "PBSmall.zip")

# Copy to current directory
file.copy(zipProj, basename(zipProj), overwrite = TRUE)

# Unzip
unzip(basename(zipProj), overwrite = TRUE)

# Remove
file.remove(basename(zipProj))

# Load
loadArchRProject("PBSmall")
```

Example 12 (r):
```r
# Get Small PBMC Project Location
zipProj <- file.path(system.file("testdata", package="ArchR"), "PBSmall.zip")

# Copy to current directory
file.copy(zipProj, basename(zipProj), overwrite = TRUE)

# Unzip
unzip(basename(zipProj), overwrite = TRUE)

# Remove
file.remove(basename(zipProj))

# Load
loadArchRProject("PBSmall")
```

---

## Add Imputation Weights to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addImputeWeights.html

**Contents:**
- Add Imputation Weights to an ArchRProject
- Arguments
- Examples

This function computes imputations weights that describe each cell as a linear combination of many cells based on a MAGIC diffusion matrix.

An ArchRProject object.

The name of the reducedDims object (i.e. "IterativeLSI") to retrieve from the designated ArchRProject.

A vector containing the dimensions from the reducedDims object to use.

A boolean that indicates whether to z-score the reduced dimensions for each cell. This is useful forminimizing the contribution of strong biases (dominating early PCs) and lowly abundant populations. However, this may lead to stronger sample-specific biases since it is over-weighting latent PCs. If set to NULL this will scale the dimensions based on the value of scaleDims when the reducedDims were originally created during dimensionality reduction. This idea was introduced by Timothy Stuart.

A numeric cutoff for the correlation of each dimension to the sequencing depth. If the dimension has a correlation to sequencing depth that is greater than the corCutOff, it will be excluded.

The diffusion time parameter determines the number of smoothing iterations to be performed (see MAGIC from van Dijk et al Cell 2018).

The k-nearest neighbors autotune parameter to equalize the effective number of neighbors for each cell, thereby diminishing the effect of differences in density. (see MAGIC from van Dijk et al Cell 2018).

The number of cells to sub-sample to compute an imputation block. An imputation block is a cell x cell matrix that describes the linear combination for imputation for numerical values within these cells. ArchR creates many blocks to keep this cell x cell matrix sparse for memory concerns.

An integer representing the number of imputation replicates to create when downsampling extremely low.

The number of nearest neighbors for smoothing to use for MAGIC (see MAGIC from van Dijk et al Cell 2018).

The value for the standard deviation of the kernel for MAGIC (see MAGIC from van Dijk et al Cell 2018).

A boolean value that indicates whether HDF5 format should be used to store the impute weights.

A boolean value that indicates whether a random suffix should be appended to the saved imputation weights hdf5 files.

The number of threads to be used for parallel computing.

A number to be used as the seed for random number generation. It is recommended to keep track of the seed used so that you can reproduce results downstream.

A boolean value indicating whether to use verbose output during execution of this function. Can be set to FALSE for a cleaner output.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addImputeWeights.Rd
```

Example 2 (unknown):
```unknown
addImputeWeights(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  td = 3,
  ka = 4,
  sampleCells = 5000,
  nRep = 2,
  k = 15,
  epsilon = 1,
  useHdf5 = TRUE,
  randomSuffix = FALSE,
  threads = getArchRThreads(),
  seed = 1,
  verbose = TRUE,
  logFile = createLogFile("addImputeWeights")
)
```

Example 3 (r):
```r
addImputeWeights(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  td = 3,
  ka = 4,
  sampleCells = 5000,
  nRep = 2,
  k = 15,
  epsilon = 1,
  useHdf5 = TRUE,
  randomSuffix = FALSE,
  threads = getArchRThreads(),
  seed = 1,
  verbose = TRUE,
  logFile = createLogFile("addImputeWeights")
)
```

Example 4 (r):
```r
addImputeWeights(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  td = 3,
  ka = 4,
  sampleCells = 5000,
  nRep = 2,
  k = 15,
  epsilon = 1,
  useHdf5 = TRUE,
  randomSuffix = FALSE,
  threads = getArchRThreads(),
  seed = 1,
  verbose = TRUE,
  logFile = createLogFile("addImputeWeights")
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
ArchRProject
```

Example 8 (unknown):
```unknown
reducedDims
```

Example 9 (unknown):
```unknown
reducedDims
```

Example 10 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Impute Weights
proj <- addImputeWeights(proj)
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Impute Weights
proj <- addImputeWeights(proj)
```

Example 12 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Impute Weights
proj <- addImputeWeights(proj)
```

---

## Get chromSizes from ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getChromSizes.html

**Contents:**
- Get chromSizes from ArchRProject
- Arguments
- Examples

This function gets the chromosome lengths as a GRanges object from the genomeAnnotation of a given ArchRProject.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getChromSizes.Rd
```

Example 2 (unknown):
```unknown
getChromSizes(ArchRProj = NULL)
```

Example 3 (r):
```r
getChromSizes(ArchRProj = NULL)
```

Example 4 (r):
```r
getChromSizes(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get chromSizes in ArchRProj
getChromSizes(proj)

# Get chromSizes loaded globally
getChromSizes()
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get chromSizes in ArchRProj
getChromSizes(proj)

# Get chromSizes loaded globally
getChromSizes()
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get chromSizes in ArchRProj
getChromSizes(proj)

# Get chromSizes loaded globally
getChromSizes()
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_plotting-sample-statistics-from-an-archrproject.html

**Contents:**
- 5.3 Plotting Sample Statistics from an ArchRProject

When working with multiple distinct samples in a single integrated data set, it can be important to compare various metrics across all samples. ArchR provides two main plotting mechanisms for grouped data: ridge plots and violin plots. These are both accessed through the plotGroups() function. Of course, this plot type is not limited to sample-level data and can be used for plotting of downstream group-level information for groups such as clusters.

Example 1. Make a ridge plot for each sample for the TSS enrichment scores.

To make a ridge plot, we set plotAs = "ridges".

Example 2. Make a violin plot for each sample for the TSS enrichment scores.

To make a violin plot, we set plotAs = "violin". Violin plots in ArchR come with a box-and-whiskers plot in the style of Tukey as implemented by ggplot2. This means that the lower and upper hinges correspond to the 25th and 75th percentiles, respectively, and the middle corresponds to the median. The lower and upper whiskers extend from the hinge to the lowest or highest value or 1.5 times the interquartile range (the distance between the 25th and 75th percentiles).

Example 3. Make a ridge plot for each sample for the log10(unique nuclear fragments).

Example 4. Make a violin plot for each sample for the log10(unique nuclear fragments).

To save editable vectorized versions of these plots, we use plotPDF().

**Examples:**

Example 1 (unknown):
```unknown
plotGroups()
```

Example 2 (unknown):
```unknown
plotAs = "ridges"
```

Example 3 (unknown):
```unknown
p1 <- plotGroups(
    ArchRProj = projHeme1, 
    groupBy = "Sample", 
    colorBy = "cellColData", 
    name = "TSSEnrichment",
  plotAs = "ridges",
    baseSize = 10
)
## 1

p1
## Picking joint bandwidth of 0.918
```

Example 4 (r):
```r
p1 <- plotGroups(
    ArchRProj = projHeme1, 
    groupBy = "Sample", 
    colorBy = "cellColData", 
    name = "TSSEnrichment",
  plotAs = "ridges",
    baseSize = 10
)
## 1

p1
## Picking joint bandwidth of 0.918
```

Example 5 (r):
```r
p1 <- plotGroups(
    ArchRProj = projHeme1, 
    groupBy = "Sample", 
    colorBy = "cellColData", 
    name = "TSSEnrichment",
  plotAs = "ridges",
    baseSize = 10
)
## 1

p1
## Picking joint bandwidth of 0.918
```

Example 6 (unknown):
```unknown
plotAs = "violin"
```

Example 7 (unknown):
```unknown
p2 <- plotGroups(
    ArchRProj = projHeme1, 
    groupBy = "Sample", 
    colorBy = "cellColData", 
  name = "TSSEnrichment",
  plotAs = "violin",
  alpha = 0.4,
    baseSize = 10,
  addBoxPlot = TRUE,
)
## 1

p2
```

Example 8 (r):
```r
p2 <- plotGroups(
    ArchRProj = projHeme1, 
    groupBy = "Sample", 
    colorBy = "cellColData", 
  name = "TSSEnrichment",
  plotAs = "violin",
  alpha = 0.4,
    baseSize = 10,
  addBoxPlot = TRUE,
)
## 1

p2
```

Example 9 (r):
```r
p2 <- plotGroups(
    ArchRProj = projHeme1, 
    groupBy = "Sample", 
    colorBy = "cellColData", 
  name = "TSSEnrichment",
  plotAs = "violin",
  alpha = 0.4,
    baseSize = 10,
  addBoxPlot = TRUE,
)
## 1

p2
```

Example 10 (unknown):
```unknown
p3 <- plotGroups(
    ArchRProj = projHeme1, 
    groupBy = "Sample", 
    colorBy = "cellColData", 
  name = "log10(nFrags)",
  plotAs = "ridges",
    baseSize = 10
)
## 1

p3
## Picking joint bandwidth of 0.0506
```

Example 11 (r):
```r
p3 <- plotGroups(
    ArchRProj = projHeme1, 
    groupBy = "Sample", 
    colorBy = "cellColData", 
  name = "log10(nFrags)",
  plotAs = "ridges",
    baseSize = 10
)
## 1

p3
## Picking joint bandwidth of 0.0506
```

Example 12 (r):
```r
p3 <- plotGroups(
    ArchRProj = projHeme1, 
    groupBy = "Sample", 
    colorBy = "cellColData", 
  name = "log10(nFrags)",
  plotAs = "ridges",
    baseSize = 10
)
## 1

p3
## Picking joint bandwidth of 0.0506
```

Example 13 (unknown):
```unknown
p4 <- plotGroups(
    ArchRProj = projHeme1, 
    groupBy = "Sample", 
    colorBy = "cellColData", 
  name = "log10(nFrags)",
  plotAs = "violin",
    alpha = 0.4,
    baseSize = 10,
  addBoxPlot = TRUE
)
## 1

p4
```

Example 14 (r):
```r
p4 <- plotGroups(
    ArchRProj = projHeme1, 
    groupBy = "Sample", 
    colorBy = "cellColData", 
  name = "log10(nFrags)",
  plotAs = "violin",
    alpha = 0.4,
    baseSize = 10,
  addBoxPlot = TRUE
)
## 1

p4
```

Example 15 (r):
```r
p4 <- plotGroups(
    ArchRProj = projHeme1, 
    groupBy = "Sample", 
    colorBy = "cellColData", 
  name = "log10(nFrags)",
  plotAs = "violin",
    alpha = 0.4,
    baseSize = 10,
  addBoxPlot = TRUE
)
## 1

p4
```

Example 16 (unknown):
```unknown
plotPDF(p1,p2,p3,p4, name = "QC-Sample-Statistics.pdf", ArchRProj = projHeme1, addDOC = FALSE, width = 4, height = 4)
## Plotting Ggplot!
## Picking joint bandwidth of 0.918
## Picking joint bandwidth of 0.918
## Plotting Ggplot!
## Plotting Ggplot!
## Picking joint bandwidth of 0.0506
## Picking joint bandwidth of 0.0506
## Plotting Ggplot!
```

Example 17 (r):
```r
plotPDF(p1,p2,p3,p4, name = "QC-Sample-Statistics.pdf", ArchRProj = projHeme1, addDOC = FALSE, width = 4, height = 4)
## Plotting Ggplot!
## Picking joint bandwidth of 0.918
## Picking joint bandwidth of 0.918
## Plotting Ggplot!
## Plotting Ggplot!
## Picking joint bandwidth of 0.0506
## Picking joint bandwidth of 0.0506
## Plotting Ggplot!
```

Example 18 (r):
```r
plotPDF(p1,p2,p3,p4, name = "QC-Sample-Statistics.pdf", ArchRProj = projHeme1, addDOC = FALSE, width = 4, height = 4)
## Plotting Ggplot!
## Picking joint bandwidth of 0.918
## Picking joint bandwidth of 0.918
## Plotting Ggplot!
## Plotting Ggplot!
## Picking joint bandwidth of 0.0506
## Picking joint bandwidth of 0.0506
## Plotting Ggplot!
```

---

## Get outputDirectory from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getOutputDirectory.html

**Contents:**
- Get outputDirectory from an ArchRProject
- Arguments
- Examples

This function gets the outputDirectory from a given ArchRProject. If null this returns "QualityControl" directory.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getOutputDirectory.Rd
```

Example 2 (unknown):
```unknown
getOutputDirectory(ArchRProj = NULL)
```

Example 3 (r):
```r
getOutputDirectory(ArchRProj = NULL)
```

Example 4 (r):
```r
getOutputDirectory(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Output Directory
getOutputDirectory(proj)
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Output Directory
getOutputDirectory(proj)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Output Directory
getOutputDirectory(proj)
```

---

## Get the genome used by an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getGenome.html

**Contents:**
- Get the genome used by an ArchRProject
- Arguments
- Examples

This function gets the name of the genome from the genomeAnnotation used by a given ArchRProject.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getGenome.Rd
```

Example 2 (unknown):
```unknown
getGenome(ArchRProj = NULL)
```

Example 3 (r):
```r
getGenome(ArchRProj = NULL)
```

Example 4 (r):
```r
getGenome(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Genome in ArchRProj
getGenome(proj)

# Get Genome loaded globally
getGenome()
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Genome in ArchRProj
getGenome(proj)

# Get Genome loaded globally
getGenome()
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Genome in ArchRProj
getGenome(proj)

# Get Genome loaded globally
getGenome()
```

---

## Get peakAnnotation from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getPeakAnnotation.html

**Contents:**
- Get peakAnnotation from an ArchRProject
- Arguments
- Examples

This function gets a peakAnnotation from a given ArchRProject.

An ArchRProject object.

The name of the peakAnnotation object (i.e. Motifs) to retrieve from the designated ArchRProject.

**Examples:**

Example 1 (unknown):
```unknown
getPeakAnnotation.Rd
```

Example 2 (unknown):
```unknown
getPeakAnnotation(ArchRProj = NULL, name = NULL)
```

Example 3 (r):
```r
getPeakAnnotation(ArchRProj = NULL, name = NULL)
```

Example 4 (r):
```r
getPeakAnnotation(ArchRProj = NULL, name = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
peakAnnotation
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Peak Annotations
peakAnno <- getPeakAnnotation(proj)
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Peak Annotations
peakAnno <- getPeakAnnotation(proj)
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Peak Annotations
peakAnno <- getPeakAnnotation(proj)
```

---

## Get the transcription start sites of all genes in an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getTSS.html

**Contents:**
- Get the transcription start sites of all genes in an ArchRProject
- Arguments
- Examples

This function gets the transcription start sites (TSSs) as a GRanges object of all genes from the geneAnnotation of a given ArchRProject.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getTSS(ArchRProj = NULL)
```

Example 2 (r):
```r
getTSS(ArchRProj = NULL)
```

Example 3 (r):
```r
getTSS(ArchRProj = NULL)
```

Example 4 (unknown):
```unknown
ArchRProject
```

Example 5 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get TSS in ArchRProj
getTSS(proj)

# Get TSS loaded globally
getTSS()
```

Example 6 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get TSS in ArchRProj
getTSS(proj)

# Get TSS loaded globally
getTSS()
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get TSS in ArchRProj
getTSS(proj)

# Get TSS loaded globally
getTSS()
```

---

## Get the seqnames that could be selected from a given data matrix within an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getSeqnames.html

**Contents:**
- Get the seqnames that could be selected from a given data matrix within an ArchRProject
- Arguments
- Examples

This function will identify available seqnames from a given data matrix (i.e. "GeneScoreMatrix", or "TileMatrix") and return them for downstream plotting utilities.

An ArchRProject object.

The name of the data matrix or "Fragments" as stored in the ArrowFiles of the ArchRProject. Options include "TileMatrix", "GeneScoreMatrix", etc.

**Examples:**

Example 1 (unknown):
```unknown
getSeqnames.Rd
```

Example 2 (unknown):
```unknown
getSeqnames(ArchRProj = NULL, useMatrix = "GeneScoreMatrix")
```

Example 3 (r):
```r
getSeqnames(ArchRProj = NULL, useMatrix = "GeneScoreMatrix")
```

Example 4 (r):
```r
getSeqnames(ArchRProj = NULL, useMatrix = "GeneScoreMatrix")
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Seqnames in Matrix
getSeqnames(proj, useMatrix = "GeneScoreMatrix")
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Seqnames in Matrix
getSeqnames(proj, useMatrix = "GeneScoreMatrix")
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Seqnames in Matrix
getSeqnames(proj, useMatrix = "GeneScoreMatrix")
```

---

## Filter Doublets From an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_filterDoublets.html

**Contents:**
- Filter Doublets From an ArchRProject
- Arguments
- Examples

This function will filter doublets from an ArchRProject after addDoubletScores() has been run.

An ArchRProject object.

The minimum numeric cutoff for DoubletEnrichment. This number is equivalent to the number of simulated doublets identified as a nearest neighbor to the cell divided by the expected number given a random uniform distribution.

The minimum numeric cutoff for DoubletScore which represents the -log10(binomial adjusted p-value) for the DoubletEnrichment.

The maximum ratio of predicted doublets to filter based on the number of pass-filter cells. For example, if there are 5000 cells, the maximum would be filterRatio * 5000^2 / (100000) (which simplifies to filterRatio * 5000 * 0.05). This filterRatio allows you to apply a consistent filter across multiple different samples that may have different percentages of doublets because they were run with different cell loading concentrations. The higher the filterRatio, the greater the number of cells potentially removed as doublets.

**Examples:**

Example 1 (unknown):
```unknown
filterDoublets.Rd
```

Example 2 (unknown):
```unknown
filterDoublets(
  ArchRProj = NULL,
  cutEnrich = 1,
  cutScore = -Inf,
  filterRatio = 1
)
```

Example 3 (r):
```r
filterDoublets(
  ArchRProj = NULL,
  cutEnrich = 1,
  cutScore = -Inf,
  filterRatio = 1
)
```

Example 4 (r):
```r
filterDoublets(
  ArchRProj = NULL,
  cutEnrich = 1,
  cutScore = -Inf,
  filterRatio = 1
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
DoubletEnrichment
```

Example 7 (unknown):
```unknown
DoubletScore
```

Example 8 (unknown):
```unknown
-log10(binomial adjusted p-value)
```

Example 9 (unknown):
```unknown
DoubletEnrichment
```

Example 10 (unknown):
```unknown
filterRatio * 5000^2 / (100000)
```

Example 11 (unknown):
```unknown
filterRatio * 5000 * 0.05
```

Example 12 (unknown):
```unknown
filterRatio
```

Example 13 (unknown):
```unknown
filterRatio
```

Example 14 (javascript):
```javascript
# Get Test ArchR Project
proj <- getTestProject()

# Add Doublet Scores for Small Project
proj <- addDoubletScores(proj, dimsToUse = 1:5, LSIParams = list(dimsToUse = 1:5, varFeatures=1000, iterations = 2))

# Filter Doublets (Since Low Cells filterRatio has to be high before removing 1 cell!)
proj <- filterDoublets(proj, filterRatio=10)
```

Example 15 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Doublet Scores for Small Project
proj <- addDoubletScores(proj, dimsToUse = 1:5, LSIParams = list(dimsToUse = 1:5, varFeatures=1000, iterations = 2))

# Filter Doublets (Since Low Cells filterRatio has to be high before removing 1 cell!)
proj <- filterDoublets(proj, filterRatio=10)
```

Example 16 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Doublet Scores for Small Project
proj <- addDoubletScores(proj, dimsToUse = 1:5, LSIParams = list(dimsToUse = 1:5, varFeatures=1000, iterations = 2))

# Filter Doublets (Since Low Cells filterRatio has to be high before removing 1 cell!)
proj <- filterDoublets(proj, filterRatio=10)
```

---

## Get Imputation Weights from ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getImputeWeights.html

**Contents:**
- Get Imputation Weights from ArchRProject
- Arguments
- Examples

This function gets imputation weights from an ArchRProject to impute numeric values.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getImputeWeights.Rd
```

Example 2 (unknown):
```unknown
getImputeWeights(ArchRProj = NULL)
```

Example 3 (r):
```r
getImputeWeights(ArchRProj = NULL)
```

Example 4 (r):
```r
getImputeWeights(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Impute Weights
proj <- addImputeWeights(proj)

# Get Impute Weights
getImputeWeights(proj)
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Impute Weights
proj <- addImputeWeights(proj)

# Get Impute Weights
getImputeWeights(proj)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Impute Weights
proj <- addImputeWeights(proj)

# Get Impute Weights
getImputeWeights(proj)
```

---

## Identify Marker Features for each cell grouping

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getMarkerFeatures.html

**Contents:**
- Identify Marker Features for each cell grouping
- Arguments
- Examples

This function will identify features that are definitional of each provided cell grouping where possible

An ArchRProject object.

The name of the column in cellColData to use for grouping cells together for marker feature identification.

A character vector that is used to select a subset of groups by name from the designated groupBy column in cellColData. This limits the groups used to perform marker feature identification.

A character vector that is used to select a subset of groups by name from the designated groupBy column in cellColData to be used for background calculations in marker feature identification.

The name of the matrix to be used for performing differential analyses. Options include "GeneScoreMatrix", "PeakMatrix", etc.

A character vector indicating the potential bias variables (i.e. c("TSSEnrichment", "log10(nFrags)")) to account for in selecting a matched null group for marker feature identification. These should be column names from cellColData.

The name of a numeric column in cellColData that should be normalized across cells (i.e. "ReadsInTSS") prior to performing marker feature identification.

The name of the pairwise test method to use in comparing cell groupings to the null cell grouping during marker feature identification. Valid options include "wilcoxon", "ttest", and "binomial".

The maximum number of cells to consider from a single-cell group when performing marker feature identification.

Each column in the matrix designated by useMatrix will be normalized to a column sum designated by scaleTo.

The number of threads to be used for parallel computing.

The number of nearby cells to use for selecting a biased-matched background while accounting for bgdGroups proportions.

When generating optimal biased-matched background groups of cells to determine significance, it can be difficult to find sufficient numbers of well-matched cells to create a background group made up of an equal number of cells. The bufferRatio indicates the fraction of the total cells that must be obtained when creating the biased-matched group. For example to create a biased-matched background for a group of 100 cells, when bufferRatio is set to 0.8 the biased-matched background group will be composed of the 80 best-matched cells. This option provides flexibility in the generation of biased-matched background groups given the stringency of also maintaining the group proportions from bgdGroups.

A boolean value indicating whether to binarize the matrix prior to differential testing. This is useful when useMatrix is an insertion counts-based matrix.

A character vector that indicates which seqnames should be plotted in the heatmap. Features from seqnames that are not listed will be ignored. In the context of a Sparse.Assays.Matrix, such as a matrix containing chromVAR deviations, the seqnames do not correspond to chromosomes, rather they correspond to the sub-portions of the matrix, for example raw deviations ("deviations") or deviation z-scores ("z") for a chromVAR deviations matrix.

A boolean value that indicated whether to use closest cells from foreground and background instead of random sampling of the foreground cells.

A boolean value that determines whether standard output is printed.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
getMarkerFeatures.Rd
```

Example 2 (unknown):
```unknown
getMarkerFeatures(
  ArchRProj = NULL,
  groupBy = "Clusters",
  useGroups = NULL,
  bgdGroups = NULL,
  useMatrix = "GeneScoreMatrix",
  bias = c("TSSEnrichment", "log10(nFrags)"),
  normBy = NULL,
  testMethod = "wilcoxon",
  maxCells = 500,
  scaleTo = 10^4,
  threads = getArchRThreads(),
  k = 100,
  bufferRatio = 0.8,
  binarize = FALSE,
  useSeqnames = NULL,
  closest = FALSE,
  verbose = TRUE,
  logFile = createLogFile("getMarkerFeatures")
)
```

Example 3 (r):
```r
getMarkerFeatures(
  ArchRProj = NULL,
  groupBy = "Clusters",
  useGroups = NULL,
  bgdGroups = NULL,
  useMatrix = "GeneScoreMatrix",
  bias = c("TSSEnrichment", "log10(nFrags)"),
  normBy = NULL,
  testMethod = "wilcoxon",
  maxCells = 500,
  scaleTo = 10^4,
  threads = getArchRThreads(),
  k = 100,
  bufferRatio = 0.8,
  binarize = FALSE,
  useSeqnames = NULL,
  closest = FALSE,
  verbose = TRUE,
  logFile = createLogFile("getMarkerFeatures")
)
```

Example 4 (r):
```r
getMarkerFeatures(
  ArchRProj = NULL,
  groupBy = "Clusters",
  useGroups = NULL,
  bgdGroups = NULL,
  useMatrix = "GeneScoreMatrix",
  bias = c("TSSEnrichment", "log10(nFrags)"),
  normBy = NULL,
  testMethod = "wilcoxon",
  maxCells = 500,
  scaleTo = 10^4,
  threads = getArchRThreads(),
  k = 100,
  bufferRatio = 0.8,
  binarize = FALSE,
  useSeqnames = NULL,
  closest = FALSE,
  verbose = TRUE,
  logFile = createLogFile("getMarkerFeatures")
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
cellColData
```

Example 8 (unknown):
```unknown
cellColData
```

Example 9 (unknown):
```unknown
cellColData
```

Example 10 (unknown):
```unknown
cellColData
```

Example 11 (unknown):
```unknown
bufferRatio
```

Example 12 (unknown):
```unknown
bufferRatio
```

Example 13 (unknown):
```unknown
Sparse.Assays.Matrix
```

Example 14 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Markers
seMarker <- getMarkerFeatures(
  ArchRProj = proj, 
  useMatrix = "PeakMatrix", 
  testMethod = "binomial", 
  binarize = TRUE
)
```

Example 15 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Markers
seMarker <- getMarkerFeatures(
  ArchRProj = proj, 
  useMatrix = "PeakMatrix", 
  testMethod = "binomial", 
  binarize = TRUE
)
```

Example 16 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Markers
seMarker <- getMarkerFeatures(
  ArchRProj = proj, 
  useMatrix = "PeakMatrix", 
  testMethod = "binomial", 
  binarize = TRUE
)
```

---

## Subset an ArchRProject for downstream analysis

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_subsetArchRProject.html

**Contents:**
- Subset an ArchRProject for downstream analysis
- Arguments
- Examples

This function will subset and ArchRProject by cells and save the output to a new directory and re-load the subsetted ArchRProject.

An ArchRProject object.

A vector of cells to subset ArchRProject by. Alternatively can provide a subset ArchRProject.

A directory path to save all ArchR output and the subsetted ArchRProject to.

A boolean indicating whether to drop cells that are not in ArchRProject from corresponding Arrow Files.

The path to a file to be used for logging ArchR output.

The number of threads to use for parallel execution.

If output directory exists overwrite.

**Examples:**

Example 1 (unknown):
```unknown
subsetArchRProject.Rd
```

Example 2 (unknown):
```unknown
subsetArchRProject(
  ArchRProj = NULL,
  cells = getCellNames(ArchRProj),
  outputDirectory = "ArchRSubset",
  dropCells = TRUE,
  logFile = NULL,
  threads = getArchRThreads(),
  force = FALSE
)
```

Example 3 (r):
```r
subsetArchRProject(
  ArchRProj = NULL,
  cells = getCellNames(ArchRProj),
  outputDirectory = "ArchRSubset",
  dropCells = TRUE,
  logFile = NULL,
  threads = getArchRThreads(),
  force = FALSE
)
```

Example 4 (r):
```r
subsetArchRProject(
  ArchRProj = NULL,
  cells = getCellNames(ArchRProj),
  outputDirectory = "ArchRSubset",
  dropCells = TRUE,
  logFile = NULL,
  threads = getArchRThreads(),
  force = FALSE
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
ArchRProject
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
# Get Small Test Project
proj <- getTestProject()

#Subset
proj <- subsetArchRProject(proj, cells = getCellNames(proj)[1:50])
```

Example 11 (r):
```r
# Get Small Test Project
proj <- getTestProject()

#Subset
proj <- subsetArchRProject(proj, cells = getCellNames(proj)[1:50])
```

Example 12 (r):
```r
# Get Small Test Project
proj <- getTestProject()

#Subset
proj <- subsetArchRProject(proj, cells = getCellNames(proj)[1:50])
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_saving-and-loading-an-archrproject.html

**Contents:**
- 5.5 Saving and Loading an ArchRProject

ArchR provides a facile way to save an ArchRProject object to either re-load at a later time or share with other users. Fundamentally, an ArchRProject points to a set of Arrow files. Because of this, the process of saving an ArchRProject using the saveArchRProject() function will:

For example, we can save our projHeme1 using saveArchRProject() which will allow us to use this project in future chapters.

This will copy the Arrow files and save a .RDS file of the projHeme1 ArchRProject object in the specified outputDirectory. The saveArchRProject() function also has the dropCells parameter. If dropCells = TRUE then cells that exist within the ArrowFiles but have been otherwise removed from the ArchRProject will be trimmed from the ArrowFiles before they are copied to the outputDirectory.

Very important! The load parameter determines whether or not the saveArchRProject() function will return the saved ArchRProject object which you would assign to overwrite the original ArchRProject object or provide a new ArchRProject name using <-. This effectively saves and loads the ArchRProject from its new location. If load = FALSE, then this process does NOT update the ArchRProject object that is active in your current R session. Specifically, the object named projHeme1 in the current R session will still point to the original location of the Arrow files, not the copied Arrow files that reside in the specified outputDirectory. You might use this behavior if you were saving your ArchRProject and shutting down your R session so that the project can be reloaded at a later time.

Also important! The term ArchRProject can be confusing to some users because we use this both to refer to the object that is actively loaded within the R environment and to the file that has been saved on disk as part of the saveArchRProject() process. However, it is extremely important to understand that these are not equivalent. Manipulations that you perform on an ArchRProject that is actively loaded within the R environment do not automatically propagate to the on-disk file. You must run the saveArchRProject() function to store those changes.

To load an ArchRProject that has been previously saved using saveArchRProject() we would use the loadArchRProject() function. To do this, we must provide the path to the directory containing the ArchRProject object which is stored in a file named Save-ArchR-Project.rds.

For example, the above call to saveArchRProject() would have created a directory named Save-ProjHeme1 with the following contents:

To load this project we would therefore run:

**Examples:**

Example 1 (unknown):
```unknown
ArchRProject
```

Example 2 (unknown):
```unknown
ArchRProject
```

Example 3 (unknown):
```unknown
ArchRProject
```

Example 4 (unknown):
```unknown
ArchRProject
```

Example 5 (unknown):
```unknown
saveArchRProject()
```

Example 6 (unknown):
```unknown
outputDirectory
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
ArchRProject
```

Example 9 (unknown):
```unknown
outputDirectory
```

Example 10 (unknown):
```unknown
saveArchRProject()
```

Example 11 (javascript):
```javascript
projHeme1 <- saveArchRProject(ArchRProj = projHeme1, outputDirectory = "Save-ProjHeme1", load = TRUE)
## Copying ArchRProject to new outputDirectory : /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjHeme1
## Copying Arrow Files...
## Copying Arrow Files (1 of 3)
## Copying Arrow Files (2 of 3)
## Copying Arrow Files (3 of 3)
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## Copying Other Files...
## Copying Other Files (1 of 1): Plots
## Saving ArchRProject...
## Loading ArchRProject...
## Successfully loaded ArchRProject!
## 
##                                                    / |
##                                                  /    \
##             .                                  /      |.
##             \\\                              /        |.
##               \\\                          /           `|.
##                 \\\                      /              |.
##                   \                    /                |\
##                   \\#####\           /                  ||
##                 ==###########>      /                   ||
##                  \\##==......\    /                     ||
##             ______ =       =|__ /__                     ||      \\\
##         ,--' ,----`-,__ ___/'  --,-`-===================##========>
##        \               '        ##_______ _____ ,--,__,=##,__   ///
##         ,    __==    ___,-,__,--'#'  ==='      `-'    | ##,-/
##         -,____,---'       \\####\\________________,--\\_##,/
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
##
```

Example 12 (r):
```r
projHeme1 <- saveArchRProject(ArchRProj = projHeme1, outputDirectory = "Save-ProjHeme1", load = TRUE)
## Copying ArchRProject to new outputDirectory : /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjHeme1
## Copying Arrow Files...
## Copying Arrow Files (1 of 3)
## Copying Arrow Files (2 of 3)
## Copying Arrow Files (3 of 3)
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## Copying Other Files...
## Copying Other Files (1 of 1): Plots
## Saving ArchRProject...
## Loading ArchRProject...
## Successfully loaded ArchRProject!
## 
##                                                    / |
##                                                  /    \
##             .                                  /      |.
##             \\\                              /        |.
##               \\\                          /           `|.
##                 \\\                      /              |.
##                   \                    /                |\
##                   \\#####\           /                  ||
##                 ==###########>      /                   ||
##                  \\##==......\    /                     ||
##             ______ =       =|__ /__                     ||      \\\
##         ,--' ,----`-,__ ___/'  --,-`-===================##========>
##        \               '        ##_______ _____ ,--,__,=##,__   ///
##         ,    __==    ___,-,__,--'#'  ==='      `-'    | ##,-/
##         -,____,---'       \\####\\________________,--\\_##,/
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
##
```

Example 13 (r):
```r
projHeme1 <- saveArchRProject(ArchRProj = projHeme1, outputDirectory = "Save-ProjHeme1", load = TRUE)
## Copying ArchRProject to new outputDirectory : /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjHeme1
## Copying Arrow Files...
## Copying Arrow Files (1 of 3)
## Copying Arrow Files (2 of 3)
## Copying Arrow Files (3 of 3)
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## Copying Other Files...
## Copying Other Files (1 of 1): Plots
## Saving ArchRProject...
## Loading ArchRProject...
## Successfully loaded ArchRProject!
## 
##                                                    / |
##                                                  /    \
##             .                                  /      |.
##             \\\                              /        |.
##               \\\                          /           `|.
##                 \\\                      /              |.
##                   \                    /                |\
##                   \\#####\           /                  ||
##                 ==###########>      /                   ||
##                  \\##==......\    /                     ||
##             ______ =       =|__ /__                     ||      \\\
##         ,--' ,----`-,__ ___/'  --,-`-===================##========>
##        \               '        ##_______ _____ ,--,__,=##,__   ///
##         ,    __==    ___,-,__,--'#'  ==='      `-'    | ##,-/
##         -,____,---'       \\####\\________________,--\\_##,/
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
##
```

Example 14 (unknown):
```unknown
ArchRProject
```

Example 15 (unknown):
```unknown
outputDirectory
```

Example 16 (unknown):
```unknown
saveArchRProject()
```

Example 17 (unknown):
```unknown
dropCells = TRUE
```

Example 18 (unknown):
```unknown
ArchRProject
```

Example 19 (unknown):
```unknown
outputDirectory
```

Example 20 (unknown):
```unknown
saveArchRProject()
```

Example 21 (unknown):
```unknown
ArchRProject
```

Example 22 (unknown):
```unknown
ArchRProject
```

Example 23 (unknown):
```unknown
ArchRProject
```

Example 24 (unknown):
```unknown
ArchRProject
```

Example 25 (unknown):
```unknown
load = FALSE
```

Example 26 (unknown):
```unknown
ArchRProject
```

Example 27 (unknown):
```unknown
outputDirectory
```

Example 28 (unknown):
```unknown
ArchRProject
```

Example 29 (unknown):
```unknown
ArchRProject
```

Example 30 (unknown):
```unknown
saveArchRProject()
```

Example 31 (unknown):
```unknown
ArchRProject
```

Example 32 (unknown):
```unknown
saveArchRProject()
```

Example 33 (unknown):
```unknown
ArchRProject
```

Example 34 (unknown):
```unknown
saveArchRProject()
```

Example 35 (unknown):
```unknown
loadArchRProject()
```

Example 36 (unknown):
```unknown
ArchRProject
```

Example 37 (unknown):
```unknown
Save-ArchR-Project.rds
```

Example 38 (unknown):
```unknown
saveArchRProject()
```

Example 39 (unknown):
```unknown
Save-ProjHeme1
```

Example 40 (unknown):
```unknown
list.files(path = "./Save-ProjHeme1")
## [1] "ArrowFiles"             "Embeddings"             "ImputeWeights"         
## [4] "IterativeLSI"           "IterativeLSI2"          "IterativeLSI3"         
## [7] "Plots"                  "RNAIntegration"         "Save-ArchR-Project.rds"
```

Example 41 (r):
```r
list.files(path = "./Save-ProjHeme1")
## [1] "ArrowFiles"             "Embeddings"             "ImputeWeights"         
## [4] "IterativeLSI"           "IterativeLSI2"          "IterativeLSI3"         
## [7] "Plots"                  "RNAIntegration"         "Save-ArchR-Project.rds"
```

Example 42 (r):
```r
list.files(path = "./Save-ProjHeme1")
## [1] "ArrowFiles"             "Embeddings"             "ImputeWeights"         
## [4] "IterativeLSI"           "IterativeLSI2"          "IterativeLSI3"         
## [7] "Plots"                  "RNAIntegration"         "Save-ArchR-Project.rds"
```

Example 43 (javascript):
```javascript
projHeme1 <- loadArchRProject(path = "./Save-ProjHeme1")
## Successfully loaded ArchRProject!
## 
##                                                    / |
##                                                  /    \
##             .                                  /      |.
##             \\\                              /        |.
##               \\\                          /           `|.
##                 \\\                      /              |.
##                   \                    /                |\
##                   \\#####\           /                  ||
##                 ==###########>      /                   ||
##                  \\##==......\    /                     ||
##             ______ =       =|__ /__                     ||      \\\
##         ,--' ,----`-,__ ___/'  --,-`-===================##========>
##        \               '        ##_______ _____ ,--,__,=##,__   ///
##         ,    __==    ___,-,__,--'#'  ==='      `-'    | ##,-/
##         -,____,---'       \\####\\________________,--\\_##,/
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
##
```

Example 44 (r):
```r
projHeme1 <- loadArchRProject(path = "./Save-ProjHeme1")
## Successfully loaded ArchRProject!
## 
##                                                    / |
##                                                  /    \
##             .                                  /      |.
##             \\\                              /        |.
##               \\\                          /           `|.
##                 \\\                      /              |.
##                   \                    /                |\
##                   \\#####\           /                  ||
##                 ==###########>      /                   ||
##                  \\##==......\    /                     ||
##             ______ =       =|__ /__                     ||      \\\
##         ,--' ,----`-,__ ___/'  --,-`-===================##========>
##        \               '        ##_______ _____ ,--,__,=##,__   ///
##         ,    __==    ___,-,__,--'#'  ==='      `-'    | ##,-/
##         -,____,---'       \\####\\________________,--\\_##,/
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
##
```

Example 45 (r):
```r
projHeme1 <- loadArchRProject(path = "./Save-ProjHeme1")
## Successfully loaded ArchRProject!
## 
##                                                    / |
##                                                  /    \
##             .                                  /      |.
##             \\\                              /        |.
##               \\\                          /           `|.
##                 \\\                      /              |.
##                   \                    /                |\
##                   \\#####\           /                  ||
##                 ==###########>      /                   ||
##                  \\##==......\    /                     ||
##             ______ =       =|__ /__                     ||      \\\
##         ,--' ,----`-,__ ___/'  --,-`-===================##========>
##        \               '        ##_______ _____ ,--,__,=##,__   ///
##         ,    __==    ___,-,__,--'#'  ==='      `-'    | ##,-/
##         -,____,---'       \\####\\________________,--\\_##,/
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
##
```

---

## Get cellColData from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getCellColData.html

**Contents:**
- Get cellColData from an ArchRProject
- Arguments
- Examples

This function gets the cellColData from a given ArchRProject.

An ArchRProject object.

A character vector of column names to select from cellColData if you would like to subset the returned data.

A boolean value that indicates whether to drop the dataframe structure and convert to a vector if selecting only one column.

**Examples:**

Example 1 (unknown):
```unknown
getCellColData.Rd
```

Example 2 (unknown):
```unknown
getCellColData(ArchRProj = NULL, select = NULL, drop = FALSE)
```

Example 3 (r):
```r
getCellColData(ArchRProj = NULL, select = NULL, drop = FALSE)
```

Example 4 (r):
```r
getCellColData(ArchRProj = NULL, select = NULL, drop = FALSE)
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

# Get Cell Column Data
getCellColData(proj)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Cell Column Data
getCellColData(proj)
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Cell Column Data
getCellColData(proj)
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_creating-an-archrproject.html

**Contents:**
- Chapter 5 Creating an ArchRProject

An ArchRProject allows us to group multiple Arrow files together into a single project. This ArchRProject is small and is stored in memory. By interacting with the ArchRProject we can rapidly push and pull data from the Arrow files. As such, it forms the basis of nearly all ArchR functions and analytical workflows. Moreover, ArchRProject objects can be saved and re-loaded at a later date, providing continuity of analyses and facilitating sharing of analytical projects across collaborators. This chapter describes how to create and interact with an ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
ArchRProject
```

Example 2 (unknown):
```unknown
ArchRProject
```

Example 3 (unknown):
```unknown
ArchRProject
```

Example 4 (unknown):
```unknown
ArchRProject
```

Example 5 (unknown):
```unknown
ArchRProject
```

---

## Add an Iterative LSI-based dimensionality reduction to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addIterativeLSI.html

**Contents:**
- Add an Iterative LSI-based dimensionality reduction to an ArchRProject
- Arguments
- Examples

This function will compute an iterative LSI dimensionality reduction on an ArchRProject.

An ArchRProject object.

The name of the data matrix to retrieve from the ArrowFiles associated with the ArchRProject. Valid options are "TileMatrix" or "PeakMatrix".

The name to use for storage of the IterativeLSI dimensionality reduction in the ArchRProject as a reducedDims object.

The number of LSI iterations to perform.

A list of additional parameters to be passed to addClusters() for clustering within each iteration. These params can be constant across each iteration, or specified for each iteration individually. Thus each param must be of length == 1 or the total number of iterations - 1. If you want to use scran for clustering, you would pass this as method="scran".

First iteration selection method for features to use for LSI. Either "Top" for the top accessible/average or "Var" for the top variable features. "Top" should be used for all scATAC-seq data (binary) while "Var" should be used for all scRNA/other-seq data types (non-binary).

A column in the ArchRProject that represents the coverage (scATAC = unique fragments, scRNA = unique molecular identifiers) per cell. These values are used to minimize the related biases in the reduction related. For scATAC we recommend "nFrags" and for scRNA we recommend "Gex_nUMI".

The number of N variable features to use for LSI. The top N features will be used based on the selectionMethod.

A vector containing the dimensions to use in LSI. The total dimensions used in LSI will be max(dimsToUse). If you set this too high, it could impact downstream functionalities including increasing the time required to run addClusters().

A number or string indicating the order of operations in the TF-IDF normalization. Possible values are: 1 or "tf-logidf", 2 or "log(tf-idf)", and 3 or "logtf-logidf".

A boolean that indicates whether to z-score the reduced dimensions for each cell. This is useful forminimizing the contribution of strong biases (dominating early PCs) and lowly abundant populations. However, this may lead to stronger sample-specific biases since it is over-weighting latent PCs.

A numeric cutoff for the correlation of each dimension to the sequencing depth. If the dimension has a correlation to sequencing depth that is greater than the corCutOff, it will be excluded from analysis.

A boolean value indicating whether the matrix should be binarized before running LSI. This is often desired when working with insertion counts.

Two numerical values (between 0 and 1) that describe the lower and upper quantiles of bias (number of acessible regions per cell, determined by nFrags or colSums) to filter cells prior to LSI. For example a value of c(0.02, 0.98) results in the cells in the bottom 2 percent and upper 98 percent to be filtered prior to LSI. These cells are then projected back in the LSI subspace. This prevents spurious 'islands' that are identified based on being extremely biased. These quantiles are also used for sub-sampled LSI when determining which cells are used.

A boolean indicating whether to drop bias clusters when computing clusters during iterativeLSI.

An integer specifying the number of cells to sample in iterations prior to the last in order to perform a sub-sampled LSI and sub-sampled clustering. This greatly reduced memory usage and increases speed for early iterations.

A boolean indicating whether to reproject all cells into the sub-sampled LSI (see sampleCellsPre). Setting this to FALSE allows for using the sub-sampled LSI for clustering and variance identification. If TRUE the cells are all projected into the sub-sampled LSI and used for cluster and variance identification.

An integer specifying the number of cells to sample in order to perform a sub-sampled LSI in final iteration.

The selection method to be used for identifying the top variable features. Valid options are "var" for log-variability or "vmr" for variance-to-mean ratio.

Each column in the matrix designated by useMatrix will be normalized to a column sum designated by scaleTo prior to variance calculation and TF-IDF normalization.

The number of features to consider for use in LSI after ranking the features by the total number of insertions. These features are the only ones used throught the variance identification and LSI. These are an equivalent when using a TileMatrix to a defined peakSet.

A number 0,1 that indicates the quantile above which features should be removed based on insertion counts prior to the first iteration of the iterative LSI paradigm. For example, if filterQuantile = 0.99, any features above the 99th percentile in insertion counts will be ignored for the first LSI iteration.

A string of chromosomes to exclude for iterativeLSI procedure.

A boolean whether to keep cells with no reads in features used for LSI.

A boolean value indicating whether the results of each LSI iterations should be saved as compressed .rds files in the designated outDir.

The list of parameters to pass to the UMAP function if "UMAP" if saveIterations=TRUE. See the function uwot::umap().

If saveIterations=TRUE, how many cells to sample make a UMAP and plot for each iteration.

The output directory for saving LSI iterations if desired. Default is in the outputDirectory of the ArchRProject.

The number of threads to be used for parallel computing.

A number to be used as the seed for random number generation. It is recommended to keep track of the seed used so that you can reproduce results downstream.

A boolean value that determines whether standard output includes verbose sections.

A boolean value that indicates whether or not to overwrite relevant data in the ArchRProject object.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addIterativeLSI.Rd
```

Example 2 (unknown):
```unknown
addIterativeLSI(
  ArchRProj = NULL,
  useMatrix = "TileMatrix",
  name = "IterativeLSI",
  iterations = 2,
  clusterParams = list(resolution = c(2), sampleCells = 10000, maxClusters = 6, n.start =
    10),
  firstSelection = "top",
  depthCol = "nFrags",
  varFeatures = 25000,
  dimsToUse = 1:30,
  LSIMethod = 2,
  scaleDims = TRUE,
  corCutOff = 0.75,
  binarize = TRUE,
  outlierQuantiles = c(0.02, 0.98),
  filterBias = TRUE,
  sampleCellsPre = 10000,
  projectCellsPre = FALSE,
  sampleCellsFinal = NULL,
  selectionMethod = "var",
  scaleTo = 10000,
  totalFeatures = 5e+05,
  filterQuantile = 0.995,
  excludeChr = c(),
  keep0lsi = FALSE,
  saveIterations = TRUE,
  UMAPParams = list(n_neighbors = 40, min_dist = 0.4, metric = "cosine", verbose = FALSE,
    fast_sgd = TRUE),
  nPlot = 10000,
  outDir = getOutputDirectory(ArchRProj),
  threads = getArchRThreads(),
  seed = 1,
  verbose = TRUE,
  force = FALSE,
  logFile = createLogFile("addIterativeLSI")
)
```

Example 3 (r):
```r
addIterativeLSI(
  ArchRProj = NULL,
  useMatrix = "TileMatrix",
  name = "IterativeLSI",
  iterations = 2,
  clusterParams = list(resolution = c(2), sampleCells = 10000, maxClusters = 6, n.start =
    10),
  firstSelection = "top",
  depthCol = "nFrags",
  varFeatures = 25000,
  dimsToUse = 1:30,
  LSIMethod = 2,
  scaleDims = TRUE,
  corCutOff = 0.75,
  binarize = TRUE,
  outlierQuantiles = c(0.02, 0.98),
  filterBias = TRUE,
  sampleCellsPre = 10000,
  projectCellsPre = FALSE,
  sampleCellsFinal = NULL,
  selectionMethod = "var",
  scaleTo = 10000,
  totalFeatures = 5e+05,
  filterQuantile = 0.995,
  excludeChr = c(),
  keep0lsi = FALSE,
  saveIterations = TRUE,
  UMAPParams = list(n_neighbors = 40, min_dist = 0.4, metric = "cosine", verbose = FALSE,
    fast_sgd = TRUE),
  nPlot = 10000,
  outDir = getOutputDirectory(ArchRProj),
  threads = getArchRThreads(),
  seed = 1,
  verbose = TRUE,
  force = FALSE,
  logFile = createLogFile("addIterativeLSI")
)
```

Example 4 (r):
```r
addIterativeLSI(
  ArchRProj = NULL,
  useMatrix = "TileMatrix",
  name = "IterativeLSI",
  iterations = 2,
  clusterParams = list(resolution = c(2), sampleCells = 10000, maxClusters = 6, n.start =
    10),
  firstSelection = "top",
  depthCol = "nFrags",
  varFeatures = 25000,
  dimsToUse = 1:30,
  LSIMethod = 2,
  scaleDims = TRUE,
  corCutOff = 0.75,
  binarize = TRUE,
  outlierQuantiles = c(0.02, 0.98),
  filterBias = TRUE,
  sampleCellsPre = 10000,
  projectCellsPre = FALSE,
  sampleCellsFinal = NULL,
  selectionMethod = "var",
  scaleTo = 10000,
  totalFeatures = 5e+05,
  filterQuantile = 0.995,
  excludeChr = c(),
  keep0lsi = FALSE,
  saveIterations = TRUE,
  UMAPParams = list(n_neighbors = 40, min_dist = 0.4, metric = "cosine", verbose = FALSE,
    fast_sgd = TRUE),
  nPlot = 10000,
  outDir = getOutputDirectory(ArchRProj),
  threads = getArchRThreads(),
  seed = 1,
  verbose = TRUE,
  force = FALSE,
  logFile = createLogFile("addIterativeLSI")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
reducedDims
```

Example 9 (unknown):
```unknown
addClusters()
```

Example 10 (unknown):
```unknown
method="scran"
```

Example 11 (unknown):
```unknown
ArchRProject
```

Example 12 (unknown):
```unknown
selectionMethod
```

Example 13 (unknown):
```unknown
max(dimsToUse)
```

Example 14 (unknown):
```unknown
addClusters()
```

Example 15 (unknown):
```unknown
sampleCellsPre
```

Example 16 (unknown):
```unknown
filterQuantile = 0.99
```

Example 17 (unknown):
```unknown
saveIterations=TRUE
```

Example 18 (unknown):
```unknown
uwot::umap()
```

Example 19 (unknown):
```unknown
saveIterations=TRUE
```

Example 20 (unknown):
```unknown
outputDirectory
```

Example 21 (unknown):
```unknown
ArchRProject
```

Example 22 (unknown):
```unknown
ArchRProject
```

Example 23 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Iterative LSI
proj <- addIterativeLSI(proj, dimsToUse = 1:5, varFeatures=1000, iterations = 2, force=TRUE)
```

Example 24 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Iterative LSI
proj <- addIterativeLSI(proj, dimsToUse = 1:5, varFeatures=1000, iterations = 2, force=TRUE)
```

Example 25 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Iterative LSI
proj <- addIterativeLSI(proj, dimsToUse = 1:5, varFeatures=1000, iterations = 2, force=TRUE)
```

---

## Add a UMAP embedding of a reduced dimensions object to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addUMAP.html

**Contents:**
- Add a UMAP embedding of a reduced dimensions object to an ArchRProject
- Arguments
- Examples

This function will compute a UMAP embedding and add it to an ArchRProject.

An ArchRProject object.

The name of the reducedDims object (i.e. "IterativeLSI") to use from the designated ArchRProject.

The name for the UMAP embedding to store in the given ArchRProject object.

An integer describing the number of nearest neighbors to compute a UMAP. This argument is passed to n_neighbors in uwot::umap().

A number that determines how tightly the UMAP is allowed to pack points together. This argument is passed to min_dist in uwot::umap(). For more info on this see https://jlmelville.github.io/uwot/abparams.html.

A number that determines how distance is computed in the reducedDims to compute a UMAP. This argument is passed to metric in uwot::umap().

A vector containing the dimensions from the reducedDims object to use in computing the embedding.

A boolean value that indicates whether to z-score the reduced dimensions for each cell. This is useful for minimizing the contribution of strong biases (dominating early PCs) and lowly abundant populations. However, this may lead to stronger sample-specific biases since it is over-weighting latent PCs. If set to NULL this will scale the dimensions based on the value of scaleDims when the reducedDims were originally created during dimensionality reduction. This idea was introduced by Timothy Stuart.

A numeric cutoff for the correlation of each dimension to the sequencing depth. If the dimension has a correlation to sequencing depth that is greater than the corCutOff, it will be excluded from analysis.

An integer specifying the number of cells to subsample and perform UMAP Embedding on. The remaining cells that were not subsampled will be re-projected using uwot::umap_transform to the UMAP Embedding. This enables a decrease in run time and memory but can lower the overal quality of the UMAP Embedding. Only recommended for extremely large number of cells.

A numeric (0 to 1) describing the distance quantile in the subsampled cels (see sampleCells) to use to filter poor quality re-projections. This is necessary because there are lots of outliers if undersampled significantly.

A boolean value indicating whether or not to save the UMAP model in an RDS file for downstream usage such as projection of data into the UMAP embedding.

A boolean value that indicates whether printing UMAP output.

A number to be used as the seed for random number generation. It is recommended to keep track of the seed used so that you can reproduce results downstream.

A boolean value that indicates whether to overwrite the relevant data in the ArchRProject object if the embedding indicated by name already exists.

The number of threads to be used for parallel computing. Default set to 1 because if set to high can cause C stack usage errors.

Additional parameters to pass to uwot::umap()

**Examples:**

Example 1 (unknown):
```unknown
addUMAP(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  name = "UMAP",
  nNeighbors = 40,
  minDist = 0.4,
  metric = "cosine",
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  sampleCells = NULL,
  outlierQuantile = 0.9,
  saveModel = TRUE,
  verbose = TRUE,
  seed = 1,
  force = FALSE,
  threads = 1,
  ...
)
```

Example 2 (r):
```r
addUMAP(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  name = "UMAP",
  nNeighbors = 40,
  minDist = 0.4,
  metric = "cosine",
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  sampleCells = NULL,
  outlierQuantile = 0.9,
  saveModel = TRUE,
  verbose = TRUE,
  seed = 1,
  force = FALSE,
  threads = 1,
  ...
)
```

Example 3 (r):
```r
addUMAP(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  name = "UMAP",
  nNeighbors = 40,
  minDist = 0.4,
  metric = "cosine",
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  sampleCells = NULL,
  outlierQuantile = 0.9,
  saveModel = TRUE,
  verbose = TRUE,
  seed = 1,
  force = FALSE,
  threads = 1,
  ...
)
```

Example 4 (unknown):
```unknown
ArchRProject
```

Example 5 (unknown):
```unknown
reducedDims
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
n_neighbors
```

Example 9 (unknown):
```unknown
uwot::umap()
```

Example 10 (unknown):
```unknown
uwot::umap()
```

Example 11 (unknown):
```unknown
reducedDims
```

Example 12 (unknown):
```unknown
uwot::umap()
```

Example 13 (unknown):
```unknown
reducedDims
```

Example 14 (unknown):
```unknown
reducedDims
```

Example 15 (unknown):
```unknown
sampleCells
```

Example 16 (unknown):
```unknown
ArchRProject
```

Example 17 (unknown):
```unknown
uwot::umap()
```

Example 18 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add UMAP for Small Project
proj <- addUMAP(proj, force = TRUE)
```

Example 19 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add UMAP for Small Project
proj <- addUMAP(proj, force = TRUE)
```

Example 20 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add UMAP for Small Project
proj <- addUMAP(proj, force = TRUE)
```

---

## Plot Peak2Gene Heatmap from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_plotPeak2GeneHeatmap.html

**Contents:**
- Plot Peak2Gene Heatmap from an ArchRProject
- Arguments
- Examples

This function plots side by side heatmaps of linked ATAC and Gene regions from addPeak2GeneLinks.

An ArchRProject object.

A numeric describing the minimum numeric peak-to-gene correlation to return.

A numeric describing the maximum numeric peak-to-gene false discovery rate to return.

A numeric describing the minimum variance quantile of the ATAC peak accessibility when selecting links.

A numeric describing the minimum variance quantile of the RNA gene expression when selecting links.

An integer describing the number of k-means clusters to group peak-to-gene links prior to plotting heatmaps.

An integer describing the maximum number of peak-to-gene links to plot in heatmap.

An integer describing the maximum number of peak-to-gene links to plot in heatmap.

An integer describing the maximum number of peak-to-gene links to plot in heatmap.

The name of the column in cellColData to use for labeling KNN groupings. The maximum group appeared in the KNN groupings is used.

A color palette describing the colors in groupBy. For example, if groupBy = "Clusters" try paletteDiscrete(ArchRProj$Clusters) for a color palette.

A color palette describing the colors to be used for the ATAC heatmap. For example, paletteContinuous("solarExtra").

A color palette describing the colors to be used for the RNA heatmap. For example, paletteContinuous("blueYellow").

A boolean value that determines whether standard output should be printed.

A boolean value that determines whether the matrices should be returned with kmeans id versus plotting.

A number to be used as the seed for random number generation. It is recommended to keep track of the seed used so that you can reproduce results downstream.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
plotPeak2GeneHeatmap.Rd
```

Example 2 (unknown):
```unknown
addPeak2GeneLinks
```

Example 3 (unknown):
```unknown
plotPeak2GeneHeatmap(
  ArchRProj = NULL,
  corCutOff = 0.45,
  FDRCutOff = 1e-04,
  varCutOffATAC = 0.25,
  varCutOffRNA = 0.25,
  k = 25,
  nPlot = 25000,
  limitsATAC = c(-2, 2),
  limitsRNA = c(-2, 2),
  groupBy = "Clusters",
  palGroup = NULL,
  palATAC = paletteContinuous("solarExtra"),
  palRNA = paletteContinuous("blueYellow"),
  verbose = TRUE,
  returnMatrices = FALSE,
  seed = 1,
  logFile = createLogFile("plotPeak2GeneHeatmap")
)
```

Example 4 (r):
```r
plotPeak2GeneHeatmap(
  ArchRProj = NULL,
  corCutOff = 0.45,
  FDRCutOff = 1e-04,
  varCutOffATAC = 0.25,
  varCutOffRNA = 0.25,
  k = 25,
  nPlot = 25000,
  limitsATAC = c(-2, 2),
  limitsRNA = c(-2, 2),
  groupBy = "Clusters",
  palGroup = NULL,
  palATAC = paletteContinuous("solarExtra"),
  palRNA = paletteContinuous("blueYellow"),
  verbose = TRUE,
  returnMatrices = FALSE,
  seed = 1,
  logFile = createLogFile("plotPeak2GeneHeatmap")
)
```

Example 5 (r):
```r
plotPeak2GeneHeatmap(
  ArchRProj = NULL,
  corCutOff = 0.45,
  FDRCutOff = 1e-04,
  varCutOffATAC = 0.25,
  varCutOffRNA = 0.25,
  k = 25,
  nPlot = 25000,
  limitsATAC = c(-2, 2),
  limitsRNA = c(-2, 2),
  groupBy = "Clusters",
  palGroup = NULL,
  palATAC = paletteContinuous("solarExtra"),
  palRNA = paletteContinuous("blueYellow"),
  verbose = TRUE,
  returnMatrices = FALSE,
  seed = 1,
  logFile = createLogFile("plotPeak2GeneHeatmap")
)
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
# Get Test ArchR Project
proj <- getTestProject()

# Add P2G Links
proj <- addPeak2GeneLinks(proj, k = 20)

# Get P2G Links
p2g <- getPeak2GeneLinks(proj)

# Plot P2G
p <- plotPeak2GeneHeatmap(proj)
plotPDF(p, name = "P2G-Heatmap", ArchRProj = proj)
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add P2G Links
proj <- addPeak2GeneLinks(proj, k = 20)

# Get P2G Links
p2g <- getPeak2GeneLinks(proj)

# Plot P2G
p <- plotPeak2GeneHeatmap(proj)
plotPDF(p, name = "P2G-Heatmap", ArchRProj = proj)
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add P2G Links
proj <- addPeak2GeneLinks(proj, k = 20)

# Get P2G Links
p2g <- getPeak2GeneLinks(proj)

# Plot P2G
p <- plotPeak2GeneHeatmap(proj)
plotPDF(p, name = "P2G-Heatmap", ArchRProj = proj)
```

---

## Get sampleColData from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getSampleColData.html

**Contents:**
- Get sampleColData from an ArchRProject
- Arguments
- Examples

This function gets the sampleColData from a given ArchRProject.

An ArchRProject object.

A character vector containing the column names to select from sampleColData.

A boolean value that indicates whether to drop the dataframe structure and convert to a vector if selecting only one column.

**Examples:**

Example 1 (unknown):
```unknown
getSampleColData.Rd
```

Example 2 (unknown):
```unknown
getSampleColData(ArchRProj = NULL, select = NULL, drop = FALSE)
```

Example 3 (r):
```r
getSampleColData(ArchRProj = NULL, select = NULL, drop = FALSE)
```

Example 4 (r):
```r
getSampleColData(ArchRProj = NULL, select = NULL, drop = FALSE)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
sampleColData
```

Example 7 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Sample Column Data
getSampleColData(proj)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Sample Column Data
getSampleColData(proj)
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Sample Column Data
getSampleColData(proj)
```

---

## Get projectSummary from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getProjectSummary.html

**Contents:**
- Get projectSummary from an ArchRProject
- Arguments
- Examples

This function prints the projectSummary from an ArchRProject

An ArchRProject object.

A boolean value indicating whether to return a summary of the ArchRProject or to just print the summary.

**Examples:**

Example 1 (unknown):
```unknown
getProjectSummary.Rd
```

Example 2 (unknown):
```unknown
getProjectSummary(ArchRProj = NULL, returnSummary = FALSE)
```

Example 3 (r):
```r
getProjectSummary(ArchRProj = NULL, returnSummary = FALSE)
```

Example 4 (r):
```r
getProjectSummary(ArchRProj = NULL, returnSummary = FALSE)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Project Summary
getProjectSummary(proj)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Project Summary
getProjectSummary(proj)
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Project Summary
getProjectSummary(proj)
```

---

## Add a TSNE embedding of a reduced dimensions object to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addTSNE.html

**Contents:**
- Add a TSNE embedding of a reduced dimensions object to an ArchRProject
- Arguments
- Examples

This function will compute a TSNE embedding and add it to an ArchRProject.

An ArchRProject object.

The name of the reducedDims object (i.e. "IterativeLSI") to use from the designated ArchRProject.

The method for computing a TSNE embedding to add to the ArchRProject object. Possible options are "RTSNE", which uses Rtsne::Rtsne(), and "FFRTSNE", which uses Seurat::RunTSNE().

The name for the TSNE embedding to store in the given ArchRProject object.

An integer describing the number of nearest neighbors to compute an Rtsne. This argument is passed to perplexity in Rtsne::Rtsne().

An integer describing the maximum number of iterations when computing a TSNE. This argument is passed to max_iter in Rtsne::Rtsne().

An integer controlling how much the weights are adjusted at each iteration. This argument is passed to eta in Rtsne::Rtsne().

A vector containing the dimensions from the reducedDims object to use in computing the embedding.

A boolean value that indicates whether to z-score the reduced dimensions for each cell. This is useful for minimizing the contribution of strong biases (dominating early PCs) and lowly abundant populations. However, this may lead to stronger sample-specific biases since it is over-weighting latent PCs. If set to NULL this will scale the dimensions based on the value of scaleDims when the reducedDims were originally created during dimensionality reduction. This idea was introduced by Timothy Stuart.

A numeric cutoff for the correlation of each dimension to the sequencing depth. If the dimension has a correlation to sequencing depth that is greater than the corCutOff, it will be excluded from analysis.

A boolean value that indicates whether printing TSNE output.

A number to be used as the seed for random number generation. It is recommended to keep track of the seed used so that you can reproduce results downstream.

A boolean value that indicates whether to overwrite the relevant data in the ArchRProject object if the embedding indicated by name already exists.

The number of threads to be used for parallel computing.

Additional parameters for computing the TSNE embedding to pass to Rtsne::Rtsne() (when method = "RTSNE") or to Seurat::RunTSNE() (when method = "FFRTSNE").

**Examples:**

Example 1 (unknown):
```unknown
addTSNE(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  method = "RTSNE",
  name = "TSNE",
  perplexity = 50,
  maxIterations = 1000,
  learningRate = 200,
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  saveModel = FALSE,
  verbose = TRUE,
  seed = 1,
  force = FALSE,
  threads = max(floor(getArchRThreads()/2), 1),
  ...
)
```

Example 2 (r):
```r
addTSNE(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  method = "RTSNE",
  name = "TSNE",
  perplexity = 50,
  maxIterations = 1000,
  learningRate = 200,
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  saveModel = FALSE,
  verbose = TRUE,
  seed = 1,
  force = FALSE,
  threads = max(floor(getArchRThreads()/2), 1),
  ...
)
```

Example 3 (r):
```r
addTSNE(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  method = "RTSNE",
  name = "TSNE",
  perplexity = 50,
  maxIterations = 1000,
  learningRate = 200,
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  saveModel = FALSE,
  verbose = TRUE,
  seed = 1,
  force = FALSE,
  threads = max(floor(getArchRThreads()/2), 1),
  ...
)
```

Example 4 (unknown):
```unknown
ArchRProject
```

Example 5 (unknown):
```unknown
reducedDims
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
Rtsne::Rtsne()
```

Example 9 (unknown):
```unknown
Seurat::RunTSNE()
```

Example 10 (unknown):
```unknown
ArchRProject
```

Example 11 (unknown):
```unknown
Rtsne::Rtsne()
```

Example 12 (unknown):
```unknown
Rtsne::Rtsne()
```

Example 13 (unknown):
```unknown
Rtsne::Rtsne()
```

Example 14 (unknown):
```unknown
reducedDims
```

Example 15 (unknown):
```unknown
reducedDims
```

Example 16 (unknown):
```unknown
ArchRProject
```

Example 17 (unknown):
```unknown
Rtsne::Rtsne()
```

Example 18 (unknown):
```unknown
method = "RTSNE"
```

Example 19 (unknown):
```unknown
Seurat::RunTSNE()
```

Example 20 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add UMAP for Small Project
proj <- addTSNE(proj, force = TRUE)
```

Example 21 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add UMAP for Small Project
proj <- addTSNE(proj, force = TRUE)
```

Example 22 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add UMAP for Small Project
proj <- addTSNE(proj, force = TRUE)
```

---

## Get the peak set from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getPeakSet.html

**Contents:**
- Get the peak set from an ArchRProject
- Arguments
- Examples

This function gets the peak set as a GRanges object from an ArchRProject.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getPeakSet.Rd
```

Example 2 (unknown):
```unknown
getPeakSet(ArchRProj = NULL)
```

Example 3 (r):
```r
getPeakSet(ArchRProj = NULL)
```

Example 4 (r):
```r
getPeakSet(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get PeakSet
getPeakSet(proj)
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get PeakSet
getPeakSet(proj)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get PeakSet
getPeakSet(proj)
```

---

## Add a Peak Matrix to the ArrowFiles of an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addPeakMatrix.html

**Contents:**
- Add a Peak Matrix to the ArrowFiles of an ArchRProject
- Arguments
- Examples

This function, for each sample, will independently compute counts for each peak per cell in the provided ArchRProject using the "PeakMatrix".

An ArchRProject object.

The maximum counts per feature allowed. This is used to prevent large biases in peak counts.

A boolean value indicating whether the peak matrix should be binarized prior to storage. This can be useful for downstream analyses when working with insertion counts.

A boolean value that determines whether standard output includes verbose sections.

The number of threads to be used for parallel computing.

A list of parameters to be passed for biocparallel/batchtools parallel computing.

A boolean value indicating whether to force the "PeakMatrix" to be overwritten if it already exist in the given ArchRProject.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addPeakMatrix.Rd
```

Example 2 (unknown):
```unknown
addPeakMatrix(
  ArchRProj = NULL,
  ceiling = 4,
  binarize = FALSE,
  verbose = TRUE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  force = TRUE,
  logFile = createLogFile("addPeakMatrix")
)
```

Example 3 (r):
```r
addPeakMatrix(
  ArchRProj = NULL,
  ceiling = 4,
  binarize = FALSE,
  verbose = TRUE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  force = TRUE,
  logFile = createLogFile("addPeakMatrix")
)
```

Example 4 (r):
```r
addPeakMatrix(
  ArchRProj = NULL,
  ceiling = 4,
  binarize = FALSE,
  verbose = TRUE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  force = TRUE,
  logFile = createLogFile("addPeakMatrix")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Peak Matrix
proj <- addPeakMatrix(proj)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Peak Matrix
proj <- addPeakMatrix(proj)
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Peak Matrix
proj <- addPeakMatrix(proj)
```

---

## Get summary for Groups in ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getGroupSummary.html

**Contents:**
- Get summary for Groups in ArchRProject
- Arguments
- Examples

This function summarizes a numeric cellColData entry across groupings in a ArchRProject.

An ArchRProject object.

The name of the column in cellColData to use for grouping multiple cells together for summarizing information.

A character vector containing the column names to select from cellColData.

A character vector describing which method for summarizing across group. Options include "median", "mean", or "sum".

Remove NA's from summary method.

**Examples:**

Example 1 (unknown):
```unknown
getGroupSummary.Rd
```

Example 2 (unknown):
```unknown
getGroupSummary(
  ArchRProj = NULL,
  groupBy = "Sample",
  select = "TSSEnrichment",
  summary = "median",
  removeNA = TRUE
)
```

Example 3 (r):
```r
getGroupSummary(
  ArchRProj = NULL,
  groupBy = "Sample",
  select = "TSSEnrichment",
  summary = "median",
  removeNA = TRUE
)
```

Example 4 (r):
```r
getGroupSummary(
  ArchRProj = NULL,
  groupBy = "Sample",
  select = "TSSEnrichment",
  summary = "median",
  removeNA = TRUE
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
cellColData
```

Example 8 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Group Summary
getGroupSummary(proj, groupBy = "Clusters", select = "TSSEnrichment", summary = "mean")
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Group Summary
getGroupSummary(proj, groupBy = "Clusters", select = "TSSEnrichment", summary = "mean")
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Group Summary
getGroupSummary(proj, groupBy = "Clusters", select = "TSSEnrichment", summary = "mean")
```

---

## Add Background Peaks to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addBgdPeaks.html

**Contents:**
- Add Background Peaks to an ArchRProject
- Arguments
- Examples

This function will compute background peaks controlling for total accessibility and GC-content and add this information to an ArchRProject.

An ArchRProject object.

The number of background peaks to sample. See chromVAR::getBackgroundPeaks().

The parameter controlling similarity of background peaks. See chromVAR::getBackgroundPeaks().

The precision with which the similarity is computed. See chromVAR::getBackgroundPeaks().

A number to be used as the seed for random number generation. It is recommended to keep track of the seed used so that you can reproduce results downstream.

A string indicating whether to use chromVAR or ArchR for background peak identification.

The path to save the backgroundPeaks object as a .RDS file for the given ArchRProject. The default action is to save this file in the outputDirectory of the ArchRProject.

A boolean value indicating whether to force the file indicated by outFile to be overwritten if it already exists.

**Examples:**

Example 1 (unknown):
```unknown
addBgdPeaks.Rd
```

Example 2 (unknown):
```unknown
addBgdPeaks(
  ArchRProj = NULL,
  nIterations = 50,
  w = 0.1,
  binSize = 50,
  seed = 1,
  method = "chromVAR",
  outFile = file.path(getOutputDirectory(ArchRProj), "Background-Peaks.rds"),
  force = FALSE
)
```

Example 3 (r):
```r
addBgdPeaks(
  ArchRProj = NULL,
  nIterations = 50,
  w = 0.1,
  binSize = 50,
  seed = 1,
  method = "chromVAR",
  outFile = file.path(getOutputDirectory(ArchRProj), "Background-Peaks.rds"),
  force = FALSE
)
```

Example 4 (r):
```r
addBgdPeaks(
  ArchRProj = NULL,
  nIterations = 50,
  w = 0.1,
  binSize = 50,
  seed = 1,
  method = "chromVAR",
  outFile = file.path(getOutputDirectory(ArchRProj), "Background-Peaks.rds"),
  force = FALSE
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
chromVAR::getBackgroundPeaks()
```

Example 7 (unknown):
```unknown
chromVAR::getBackgroundPeaks()
```

Example 8 (unknown):
```unknown
chromVAR::getBackgroundPeaks()
```

Example 9 (unknown):
```unknown
backgroundPeaks
```

Example 10 (unknown):
```unknown
ArchRProject
```

Example 11 (unknown):
```unknown
outputDirectory
```

Example 12 (unknown):
```unknown
ArchRProject
```

Example 13 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Background Peaks
proj <- addBgdPeaks(proj, force = TRUE)
```

Example 14 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Background Peaks
proj <- addBgdPeaks(proj, force = TRUE)
```

Example 15 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Background Peaks
proj <- addBgdPeaks(proj, force = TRUE)
```

---

## Get the genes from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getGenes.html

**Contents:**
- Get the genes from an ArchRProject
- Arguments
- Examples

This function gets the genes start and end coordinates as a GRanges object from the geneAnnotation of a given ArchRProject.

An ArchRProject object.

A character vector containing the gene symbols to subset from the geneAnnotation.

**Examples:**

Example 1 (unknown):
```unknown
getGenes.Rd
```

Example 2 (unknown):
```unknown
getGenes(ArchRProj = NULL, symbols = NULL)
```

Example 3 (r):
```r
getGenes(ArchRProj = NULL, symbols = NULL)
```

Example 4 (r):
```r
getGenes(ArchRProj = NULL, symbols = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
geneAnnotation
```

Example 7 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Genes in ArchRProj
getGenes(proj)

# Get Genes globally
getGenes()
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Genes in ArchRProj
getGenes(proj)

# Get Genes globally
getGenes()
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Genes in ArchRProj
getGenes(proj)

# Get Genes globally
getGenes()
```

---

## Add Module Scores to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addModuleScore.html

**Contents:**
- Add Module Scores to an ArchRProject
- Arguments
- Examples

This function calculates a module score from a set of features across all cells. This allows for grouping of multiple features together into a single quantitative measurement. Currently, this function only works for modules derived from the GeneScoreMatrix. Each module is added as a new column in cellColData

An ArchRProject object.

The name of the matrix to be used for calculation of the module score. See getAvailableMatrices() to view available options.

The name to be given to the designated module. If features is a list, this name will be prepended to the feature set names given in the list as shown below.

A list of feature names to be grouped into modules. For example, list(BScore = c("MS4A1", "CD79A", "CD74"), TScore = c("CD3D", "CD8A", "GZMB", "CCR7", "LEF1")). Each named element in this list will be stored as a separate module. The examples given in these parameters would yield two modules called Module.Bscore and Module.Tscore. If the elements of this list are not named, they will be numbered in order, i.e. Module1, Module2.

The number of bins to use to divide all features for identification of signal-matched features for background calculation

The number of background features to use for signal normalization.

A number to be used as the seed for random number generation required when sampling cells for the background set. It is recommended to keep track of the seed used so that you can reproduce results downstream.

The number of threads to be used for parallel computing.

A boolean value that determines whether standard output includes verbose sections.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addModuleScore.Rd
```

Example 2 (unknown):
```unknown
GeneScoreMatrix
```

Example 3 (unknown):
```unknown
cellColData
```

Example 4 (unknown):
```unknown
addModuleScore(
  ArchRProj = NULL,
  useMatrix = NULL,
  name = "Module",
  features = NULL,
  nBin = 25,
  nBgd = 100,
  seed = 1,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("addModuleScore")
)
```

Example 5 (r):
```r
addModuleScore(
  ArchRProj = NULL,
  useMatrix = NULL,
  name = "Module",
  features = NULL,
  nBin = 25,
  nBgd = 100,
  seed = 1,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("addModuleScore")
)
```

Example 6 (r):
```r
addModuleScore(
  ArchRProj = NULL,
  useMatrix = NULL,
  name = "Module",
  features = NULL,
  nBin = 25,
  nBgd = 100,
  seed = 1,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("addModuleScore")
)
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
getAvailableMatrices()
```

Example 9 (unknown):
```unknown
list(BScore = c("MS4A1", "CD79A", "CD74"),    TScore = c("CD3D", "CD8A", "GZMB", "CCR7", "LEF1"))
```

Example 10 (unknown):
```unknown
Module.Bscore
```

Example 11 (unknown):
```unknown
Module.Tscore
```

Example 12 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Module Score
proj <- addModuleScore(proj, useMatrix = "GeneScoreMatrix", nBin = 25, nBgd = 25, features = list(TScore = c('CD3D', 'CD3E')))

#Check
split(proj@cellColData$Module.TScore, proj@cellColData$CellType) %>% lapply(mean) %>% unlist
#        B         M         T 
# -4.352769 -8.438259  9.942678 

#Get T cell Features
features <- getGenes()
T <- features[features$symbol %in% c("CD3D", "CD3E")]
B <- features[features$symbol %in% c("MS4A1")]

# Add Module Score
proj <- addModuleScore(proj, useMatrix = "TileMatrix", nBin = 25, nBgd = 25, features = list(TScore = T, BScore = B))

#Check
split(proj@cellColData$Module.TScore, proj@cellColData$CellType) %>% lapply(mean) %>% unlist
#          B           M           T 
# -0.03866667 -0.05303030  0.10306122

split(proj@cellColData$Module.BScore, proj@cellColData$CellType) %>% lapply(mean) %>% unlist
#          B           M           T 
# 0.10000000 -0.03939394 -0.05387755
```

Example 13 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Module Score
proj <- addModuleScore(proj, useMatrix = "GeneScoreMatrix", nBin = 25, nBgd = 25, features = list(TScore = c('CD3D', 'CD3E')))

#Check
split(proj@cellColData$Module.TScore, proj@cellColData$CellType) %>% lapply(mean) %>% unlist
#        B         M         T 
# -4.352769 -8.438259  9.942678 

#Get T cell Features
features <- getGenes()
T <- features[features$symbol %in% c("CD3D", "CD3E")]
B <- features[features$symbol %in% c("MS4A1")]

# Add Module Score
proj <- addModuleScore(proj, useMatrix = "TileMatrix", nBin = 25, nBgd = 25, features = list(TScore = T, BScore = B))

#Check
split(proj@cellColData$Module.TScore, proj@cellColData$CellType) %>% lapply(mean) %>% unlist
#          B           M           T 
# -0.03866667 -0.05303030  0.10306122

split(proj@cellColData$Module.BScore, proj@cellColData$CellType) %>% lapply(mean) %>% unlist
#          B           M           T 
# 0.10000000 -0.03939394 -0.05387755
```

Example 14 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Module Score
proj <- addModuleScore(proj, useMatrix = "GeneScoreMatrix", nBin = 25, nBgd = 25, features = list(TScore = c('CD3D', 'CD3E')))

#Check
split(proj@cellColData$Module.TScore, proj@cellColData$CellType) %>% lapply(mean) %>% unlist
#        B         M         T 
# -4.352769 -8.438259  9.942678 

#Get T cell Features
features <- getGenes()
T <- features[features$symbol %in% c("CD3D", "CD3E")]
B <- features[features$symbol %in% c("MS4A1")]

# Add Module Score
proj <- addModuleScore(proj, useMatrix = "TileMatrix", nBin = 25, nBgd = 25, features = list(TScore = T, BScore = B))

#Check
split(proj@cellColData$Module.TScore, proj@cellColData$CellType) %>% lapply(mean) %>% unlist
#          B           M           T 
# -0.03866667 -0.05303030  0.10306122

split(proj@cellColData$Module.BScore, proj@cellColData$CellType) %>% lapply(mean) %>% unlist
#          B           M           T 
# 0.10000000 -0.03939394 -0.05387755
```

---

## Get the sample names from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getSampleNames.html

**Contents:**
- Get the sample names from an ArchRProject
- Arguments
- Examples

This function gets the names of all samples from a given ArchRProject.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getSampleNames.Rd
```

Example 2 (unknown):
```unknown
getSampleNames(ArchRProj = NULL)
```

Example 3 (r):
```r
getSampleNames(ArchRProj = NULL)
```

Example 4 (r):
```r
getSampleNames(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Sample Names
getSampleNames(proj)
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Sample Names
getSampleNames(proj)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Sample Names
getSampleNames(proj)
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_using-and-manipulating-palettes-in-archr.html

**Contents:**
- 22.1 Using and manipulating palettes in ArchR
  - 22.1.1 Using pre-defined ArchR palettes
  - 22.1.2 Using custom palettes in ArchR
    - 22.1.2.1 For discrete data
    - 22.1.2.2 For continuous data

ArchR provides a list of color palettes that we have used in the past and find aesthetically pleasing. These are stored in an object called ArchRPalettes. If we inspect the first few entries of this object, you can see the general structure of a palette in ArchR.

From this, you can see that a palette is a named vector where the names are numbers, starting at 1. The rationale for this is that we have tried to optimize these color palettes to optimally distinguish discrete variables. For example, if you have 5 clusters that you want to color, you would want to use the 5 most easily distinguished colors from the color palette rather than using the 5 random colors which may not be optimally distinguished. In this way, the first N entries in each ArchR palette represent the 5 colors that we find to be best for representing N groups. Note that (i) we have not necessarily optimized the color palettes in ArchR to be color blind-friendly though we do provide some options which are in this class of palettes and (ii) if you have more groups than the number of colors in the designated palette, R will be forced to interpolate colors (the largest palette that we provide is 20 colors).

In the below examples, we use plotEmbedding() as the example function but the same principles apply to other plotting functions as well.

Probably the most confusing aspect of using palettes in ArchR is that some functions that ask for a color palette (for ex. plotEmbedding() or plotTrajectory()) have three parameters that can be manipulated: discreteSet, continuousSet, and pal. Here, discreteSet and continuousSet are used to select pre-defined palettes from ArchRPalettes which are discussed in this section. pal, on the other hand, accepts custom palettes that override the default ArchR palette for a given plot.

Certain types of matrices in ArchR have been assigned a default color scheme. For example, if we do not specify a color palette for continuousSet, the default for GeneScoreMatrix will be “horizonExtra” and the default for other types of matrices will be “solarExtra”:

However, we can change the color palette to another pre-defined palette in ArchRPalettes by passing the name of that palette to continuousSet (e.g. “whitePurple”). Note that because this data is continuous data, we must use continuousSet and manipulating discreteSet would have no effect.

If instead we are plotting discrete data, for example “Clusters”, the default color scheme will be “stallion”.

As above, we can change the color scheme used for this discrete data by passing the name of one of the pre-defined color palettes in ArchRPalettes to discreteSet:

The pal argument allows for the use of custom palettes in most plotting functions. The format of a custom palette is very specific and if you fail to follow this format, it will not work. Effectively, the input to pal must look exactly like the output of paletteDiscrete() for discrete data or paletteContinuous() for continuous data.

Thus for discrete data, you can see that pal needs to be a named vector of colors where each color is named for the corresponding group (e.g. "C1" = "#F97070"). We can create our own custom palette and pass it to plotEmbedding() to customize the coloration of our clusters:

Thus for continuous data, you can see that pal is just a vector of colors. You can create this vector however you wish but here is an example:

**Examples:**

Example 1 (unknown):
```unknown
ArchRPalettes
```

Example 2 (unknown):
```unknown
ArchRPalettes[1:3]
## $stallion
##         1         2         3         4         5         6         7         8 
## "#D51F26" "#272E6A" "#208A42" "#89288F" "#F47D2B" "#FEE500" "#8A9FD1" "#C06CAB" 
##        19        10        11        12        13        14        15        16 
## "#E6C2DC" "#90D5E4" "#89C75F" "#F37B7D" "#9983BD" "#D24B27" "#3BBCA8" "#6E4B9E" 
##        17        18         9        20 
## "#0C727C" "#7E1416" "#D8A767" "#3D3D3D" 
## 
## $stallion2
##         1         2         3         4         5         6         7         8 
## "#D51F26" "#272E6A" "#208A42" "#89288F" "#F47D2B" "#FEE500" "#8A9FD1" "#C06CAB" 
##        19        10        11        12        13        14        15        16 
## "#E6C2DC" "#90D5E4" "#89C75F" "#F37B7D" "#9983BD" "#D24B27" "#3BBCA8" "#6E4B9E" 
##        17        18         9 
## "#0C727C" "#7E1416" "#D8A767" 
## 
## $calm
##         1         2         3         4         5         6         7         8 
## "#7DD06F" "#844081" "#688EC1" "#C17E73" "#484125" "#6CD3A7" "#597873" "#7B6FD0" 
##         9        10        11        12        13        14        15        16 
## "#CF4A31" "#D0CD47" "#722A2D" "#CBC594" "#D19EC4" "#5A7E36" "#D4477D" "#403552" 
##        17        18        19        20 
## "#76D73C" "#96CED5" "#CE54D1" "#C48736"
```

Example 3 (r):
```r
ArchRPalettes[1:3]
## $stallion
##         1         2         3         4         5         6         7         8 
## "#D51F26" "#272E6A" "#208A42" "#89288F" "#F47D2B" "#FEE500" "#8A9FD1" "#C06CAB" 
##        19        10        11        12        13        14        15        16 
## "#E6C2DC" "#90D5E4" "#89C75F" "#F37B7D" "#9983BD" "#D24B27" "#3BBCA8" "#6E4B9E" 
##        17        18         9        20 
## "#0C727C" "#7E1416" "#D8A767" "#3D3D3D" 
## 
## $stallion2
##         1         2         3         4         5         6         7         8 
## "#D51F26" "#272E6A" "#208A42" "#89288F" "#F47D2B" "#FEE500" "#8A9FD1" "#C06CAB" 
##        19        10        11        12        13        14        15        16 
## "#E6C2DC" "#90D5E4" "#89C75F" "#F37B7D" "#9983BD" "#D24B27" "#3BBCA8" "#6E4B9E" 
##        17        18         9 
## "#0C727C" "#7E1416" "#D8A767" 
## 
## $calm
##         1         2         3         4         5         6         7         8 
## "#7DD06F" "#844081" "#688EC1" "#C17E73" "#484125" "#6CD3A7" "#597873" "#7B6FD0" 
##         9        10        11        12        13        14        15        16 
## "#CF4A31" "#D0CD47" "#722A2D" "#CBC594" "#D19EC4" "#5A7E36" "#D4477D" "#403552" 
##        17        18        19        20 
## "#76D73C" "#96CED5" "#CE54D1" "#C48736"
```

Example 4 (r):
```r
ArchRPalettes[1:3]
## $stallion
##         1         2         3         4         5         6         7         8 
## "#D51F26" "#272E6A" "#208A42" "#89288F" "#F47D2B" "#FEE500" "#8A9FD1" "#C06CAB" 
##        19        10        11        12        13        14        15        16 
## "#E6C2DC" "#90D5E4" "#89C75F" "#F37B7D" "#9983BD" "#D24B27" "#3BBCA8" "#6E4B9E" 
##        17        18         9        20 
## "#0C727C" "#7E1416" "#D8A767" "#3D3D3D" 
## 
## $stallion2
##         1         2         3         4         5         6         7         8 
## "#D51F26" "#272E6A" "#208A42" "#89288F" "#F47D2B" "#FEE500" "#8A9FD1" "#C06CAB" 
##        19        10        11        12        13        14        15        16 
## "#E6C2DC" "#90D5E4" "#89C75F" "#F37B7D" "#9983BD" "#D24B27" "#3BBCA8" "#6E4B9E" 
##        17        18         9 
## "#0C727C" "#7E1416" "#D8A767" 
## 
## $calm
##         1         2         3         4         5         6         7         8 
## "#7DD06F" "#844081" "#688EC1" "#C17E73" "#484125" "#6CD3A7" "#597873" "#7B6FD0" 
##         9        10        11        12        13        14        15        16 
## "#CF4A31" "#D0CD47" "#722A2D" "#CBC594" "#D19EC4" "#5A7E36" "#D4477D" "#403552" 
##        17        18        19        20 
## "#76D73C" "#96CED5" "#CE54D1" "#C48736"
```

Example 5 (unknown):
```unknown
plotEmbedding()
```

Example 6 (unknown):
```unknown
plotEmbedding()
```

Example 7 (unknown):
```unknown
plotTrajectory()
```

Example 8 (unknown):
```unknown
discreteSet
```

Example 9 (unknown):
```unknown
continuousSet
```

Example 10 (unknown):
```unknown
discreteSet
```

Example 11 (unknown):
```unknown
continuousSet
```

Example 12 (unknown):
```unknown
ArchRPalettes
```

Example 13 (unknown):
```unknown
continuousSet
```

Example 14 (unknown):
```unknown
GeneScoreMatrix
```

Example 15 (unknown):
```unknown
plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "GeneScoreMatrix",
    name = "CD14",
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9fe860a5-Date-2025-02-06_Time-04-55-47.562718.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = GeneScoreMatrix
## Getting Matrix Values...
## 2025-02-06 04:55:49.685178 :
## 
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9fe860a5-Date-2025-02-06_Time-04-55-47.562718.log
```

Example 16 (r):
```r
plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "GeneScoreMatrix",
    name = "CD14",
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9fe860a5-Date-2025-02-06_Time-04-55-47.562718.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = GeneScoreMatrix
## Getting Matrix Values...
## 2025-02-06 04:55:49.685178 :
## 
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9fe860a5-Date-2025-02-06_Time-04-55-47.562718.log
```

Example 17 (r):
```r
plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "GeneScoreMatrix",
    name = "CD14",
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9fe860a5-Date-2025-02-06_Time-04-55-47.562718.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = GeneScoreMatrix
## Getting Matrix Values...
## 2025-02-06 04:55:49.685178 :
## 
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9fe860a5-Date-2025-02-06_Time-04-55-47.562718.log
```

Example 18 (unknown):
```unknown
ArchRPalettes
```

Example 19 (unknown):
```unknown
continuousSet
```

Example 20 (unknown):
```unknown
continuousSet
```

Example 21 (unknown):
```unknown
discreteSet
```

Example 22 (unknown):
```unknown
plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "GeneScoreMatrix",
    name = "CD14",
    continuousSet = "whitePurple",
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-915690d0b-Date-2025-02-06_Time-04-55-59.484704.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = GeneScoreMatrix
## Getting Matrix Values...
## 2025-02-06 04:55:58.982311 :
## 
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-915690d0b-Date-2025-02-06_Time-04-55-59.484704.log
```

Example 23 (r):
```r
plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "GeneScoreMatrix",
    name = "CD14",
    continuousSet = "whitePurple",
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-915690d0b-Date-2025-02-06_Time-04-55-59.484704.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = GeneScoreMatrix
## Getting Matrix Values...
## 2025-02-06 04:55:58.982311 :
## 
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-915690d0b-Date-2025-02-06_Time-04-55-59.484704.log
```

Example 24 (r):
```r
plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "GeneScoreMatrix",
    name = "CD14",
    continuousSet = "whitePurple",
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-915690d0b-Date-2025-02-06_Time-04-55-59.484704.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = GeneScoreMatrix
## Getting Matrix Values...
## 2025-02-06 04:55:58.982311 :
## 
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-915690d0b-Date-2025-02-06_Time-04-55-59.484704.log
```

Example 25 (unknown):
```unknown
plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "cellColData",
    name = "Clusters",
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-97e8f20cf-Date-2025-02-06_Time-04-56-06.135397.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-97e8f20cf-Date-2025-02-06_Time-04-56-06.135397.log
```

Example 26 (r):
```r
plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "cellColData",
    name = "Clusters",
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-97e8f20cf-Date-2025-02-06_Time-04-56-06.135397.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-97e8f20cf-Date-2025-02-06_Time-04-56-06.135397.log
```

Example 27 (r):
```r
plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "cellColData",
    name = "Clusters",
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-97e8f20cf-Date-2025-02-06_Time-04-56-06.135397.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-97e8f20cf-Date-2025-02-06_Time-04-56-06.135397.log
```

Example 28 (unknown):
```unknown
ArchRPalettes
```

Example 29 (unknown):
```unknown
discreteSet
```

Example 30 (unknown):
```unknown
plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "cellColData",
    name = "Clusters",
    discreteSet = "kelly",
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-94ddeb18b-Date-2025-02-06_Time-04-56-09.338492.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-94ddeb18b-Date-2025-02-06_Time-04-56-09.338492.log
```

Example 31 (r):
```r
plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "cellColData",
    name = "Clusters",
    discreteSet = "kelly",
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-94ddeb18b-Date-2025-02-06_Time-04-56-09.338492.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-94ddeb18b-Date-2025-02-06_Time-04-56-09.338492.log
```

Example 32 (r):
```r
plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "cellColData",
    name = "Clusters",
    discreteSet = "kelly",
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-94ddeb18b-Date-2025-02-06_Time-04-56-09.338492.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-94ddeb18b-Date-2025-02-06_Time-04-56-09.338492.log
```

Example 33 (unknown):
```unknown
paletteDiscrete()
```

Example 34 (unknown):
```unknown
paletteContinuous()
```

Example 35 (unknown):
```unknown
paletteDiscrete(values = projHeme5$Clusters, set = "kelly")
##        C1        C2        C3        C4        C5        C6        C7        C8 
## "#FFB300" "#803E75" "#FF6800" "#A6BDD7" "#C10020" "#CEA262" "#817066" "#007D34" 
##        C9       C10       C11       C12 
## "#F6768E" "#00538A" "#FF7A5C" "#53377A"
```

Example 36 (r):
```r
paletteDiscrete(values = projHeme5$Clusters, set = "kelly")
##        C1        C2        C3        C4        C5        C6        C7        C8 
## "#FFB300" "#803E75" "#FF6800" "#A6BDD7" "#C10020" "#CEA262" "#817066" "#007D34" 
##        C9       C10       C11       C12 
## "#F6768E" "#00538A" "#FF7A5C" "#53377A"
```

Example 37 (r):
```r
paletteDiscrete(values = projHeme5$Clusters, set = "kelly")
##        C1        C2        C3        C4        C5        C6        C7        C8 
## "#FFB300" "#803E75" "#FF6800" "#A6BDD7" "#C10020" "#CEA262" "#817066" "#007D34" 
##        C9       C10       C11       C12 
## "#F6768E" "#00538A" "#FF7A5C" "#53377A"
```

Example 38 (unknown):
```unknown
"C1" = "#F97070"
```

Example 39 (unknown):
```unknown
plotEmbedding()
```

Example 40 (unknown):
```unknown
disc_pal <- c(
  "C1" = "#F97070",
  "C2" = "#D60000",
  "C3" = "#7F0303",
  "C4" = "#F97E2B",
  "C5" = "#FFE600",
  "C6" = "#7BE561",
  "C7" = "#19891E",
  "C8" = "#20C4AC",
  "C9" = "#83A4FF",
  "C10" = "#262C6B",
  "C11" = "#7C0EDD",
  "C12" = "#DB65D2")

plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "cellColData",
    name = "Clusters",
    pal = disc_pal,
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9760e128b-Date-2025-02-06_Time-04-56-12.65299.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9760e128b-Date-2025-02-06_Time-04-56-12.65299.log
```

Example 41 (r):
```r
disc_pal <- c(
  "C1" = "#F97070",
  "C2" = "#D60000",
  "C3" = "#7F0303",
  "C4" = "#F97E2B",
  "C5" = "#FFE600",
  "C6" = "#7BE561",
  "C7" = "#19891E",
  "C8" = "#20C4AC",
  "C9" = "#83A4FF",
  "C10" = "#262C6B",
  "C11" = "#7C0EDD",
  "C12" = "#DB65D2")

plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "cellColData",
    name = "Clusters",
    pal = disc_pal,
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9760e128b-Date-2025-02-06_Time-04-56-12.65299.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9760e128b-Date-2025-02-06_Time-04-56-12.65299.log
```

Example 42 (r):
```r
disc_pal <- c(
  "C1" = "#F97070",
  "C2" = "#D60000",
  "C3" = "#7F0303",
  "C4" = "#F97E2B",
  "C5" = "#FFE600",
  "C6" = "#7BE561",
  "C7" = "#19891E",
  "C8" = "#20C4AC",
  "C9" = "#83A4FF",
  "C10" = "#262C6B",
  "C11" = "#7C0EDD",
  "C12" = "#DB65D2")

plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "cellColData",
    name = "Clusters",
    pal = disc_pal,
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9760e128b-Date-2025-02-06_Time-04-56-12.65299.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9760e128b-Date-2025-02-06_Time-04-56-12.65299.log
```

Example 43 (unknown):
```unknown
paletteContinuous(set = "comet", n = 10)
##  [1] "#E6E7E8" "#ACCCEF" "#73B1F7" "#3A97FF" "#546CE1" "#6E40C4" "#8816A7"
##  [8] "#5A0E6F" "#2D0737" "#000000"
```

Example 44 (r):
```r
paletteContinuous(set = "comet", n = 10)
##  [1] "#E6E7E8" "#ACCCEF" "#73B1F7" "#3A97FF" "#546CE1" "#6E40C4" "#8816A7"
##  [8] "#5A0E6F" "#2D0737" "#000000"
```

Example 45 (r):
```r
paletteContinuous(set = "comet", n = 10)
##  [1] "#E6E7E8" "#ACCCEF" "#73B1F7" "#3A97FF" "#546CE1" "#6E40C4" "#8816A7"
##  [8] "#5A0E6F" "#2D0737" "#000000"
```

Example 46 (unknown):
```unknown
cont_pal <- colorRampPalette(c("blue","white","red"))

plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "GeneScoreMatrix",
    name = "CD14",
    pal = cont_pal(256),
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9dff6b20-Date-2025-02-06_Time-04-56-16.053137.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = GeneScoreMatrix
## Getting Matrix Values...
## 2025-02-06 04:56:17.87527 :
## 
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9dff6b20-Date-2025-02-06_Time-04-56-16.053137.log
```

Example 47 (r):
```r
cont_pal <- colorRampPalette(c("blue","white","red"))

plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "GeneScoreMatrix",
    name = "CD14",
    pal = cont_pal(256),
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9dff6b20-Date-2025-02-06_Time-04-56-16.053137.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = GeneScoreMatrix
## Getting Matrix Values...
## 2025-02-06 04:56:17.87527 :
## 
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9dff6b20-Date-2025-02-06_Time-04-56-16.053137.log
```

Example 48 (r):
```r
cont_pal <- colorRampPalette(c("blue","white","red"))

plotEmbedding(
    ArchRProj = projHeme5,
    embedding = "UMAP",
    colorBy = "GeneScoreMatrix",
    name = "CD14",
    pal = cont_pal(256),
    size = 1,
    sampleCells = NULL,
    baseSize = 10,
    plotAs = "points")
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9dff6b20-Date-2025-02-06_Time-04-56-16.053137.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = GeneScoreMatrix
## Getting Matrix Values...
## 2025-02-06 04:56:17.87527 :
## 
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9dff6b20-Date-2025-02-06_Time-04-56-16.053137.log
```

---

## Get Background Peaks from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getBgdPeaks.html

**Contents:**
- Get Background Peaks from an ArchRProject
- Arguments
- Examples

This function will get/compute background peaks controlling for total accessibility and GC-content from an ArchRProject.

An ArchRProject object.

The number of background peaks to sample. See chromVAR::getBackgroundPeaks().

The parameter controlling similarity measure of background peaks. See chromVAR::getBackgroundPeaks().

The precision with which the similarity is computed. See chromVAR::getBackgroundPeaks().

A number to be used as the seed for random number generation. It is recommended to keep track of the seed used so that you can reproduce results downstream.

A string indicating whether to use chromVAR or ArchR for background peak identification.

A boolean value indicating whether to force the file indicated by outFile to be overwritten if it already exists.

**Examples:**

Example 1 (unknown):
```unknown
getBgdPeaks.Rd
```

Example 2 (unknown):
```unknown
getBgdPeaks(
  ArchRProj = NULL,
  nIterations = 50,
  w = 0.1,
  binSize = 50,
  seed = 1,
  method = "chromVAR",
  force = FALSE
)
```

Example 3 (r):
```r
getBgdPeaks(
  ArchRProj = NULL,
  nIterations = 50,
  w = 0.1,
  binSize = 50,
  seed = 1,
  method = "chromVAR",
  force = FALSE
)
```

Example 4 (r):
```r
getBgdPeaks(
  ArchRProj = NULL,
  nIterations = 50,
  w = 0.1,
  binSize = 50,
  seed = 1,
  method = "chromVAR",
  force = FALSE
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
chromVAR::getBackgroundPeaks()
```

Example 7 (unknown):
```unknown
chromVAR::getBackgroundPeaks()
```

Example 8 (unknown):
```unknown
chromVAR::getBackgroundPeaks()
```

Example 9 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Background Peaks
bgdPeaks <- getBgdPeaks(proj, force = TRUE)
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Background Peaks
bgdPeaks <- getBgdPeaks(proj, force = TRUE)
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Background Peaks
bgdPeaks <- getBgdPeaks(proj, force = TRUE)
```

---

## Get ArrowFiles from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getArrowFiles.html

**Contents:**
- Get ArrowFiles from an ArchRProject
- Arguments
- Examples

This function gets the names of all ArrowFiles associated with a given ArchRProject.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getArrowFiles.Rd
```

Example 2 (unknown):
```unknown
getArrowFiles(ArchRProj = NULL)
```

Example 3 (r):
```r
getArrowFiles(ArchRProj = NULL)
```

Example 4 (r):
```r
getArrowFiles(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Arrow Files
getArrowFiles(proj)
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Arrow Files
getArrowFiles(proj)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Arrow Files
getArrowFiles(proj)
```

---

## Add Peak Co-Accessibility to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addCoAccessibility.html

**Contents:**
- Add Peak Co-Accessibility to an ArchRProject
- Arguments
- Examples

This function will add co-accessibility scores to peaks in a given ArchRProject

An ArchRProject object.

The name of the reducedDims object (i.e. "IterativeLSI") to retrieve from the designated ArchRProject.

A vector containing the dimensions from the reducedDims object to use in clustering.

A boolean value that indicates whether to z-score the reduced dimensions for each cell. This is useful for minimizing the contribution of strong biases (dominating early PCs) and lowly abundant populations. However, this may lead to stronger sample-specific biases since it is over-weighting latent PCs. If set to NULL this will scale the dimensions based on the value of scaleDims when the reducedDims were originally created during dimensionality reduction. This idea was introduced by Timothy Stuart.

A numeric cutoff for the correlation of each dimension to the sequencing depth. If the dimension has a correlation to sequencing depth that is greater than the corCutOff, it will be excluded from analysis.

A character vector of cellNames to compute coAccessibility on if desired to run on a subset of the total cells.

A character vector containing the seqnames of the chromosomes that should be excluded from this analysis.

The number of k-nearest neighbors to use for creating single-cell groups for correlation analyses.

The number of k-nearest neighbor groupings to test for passing the supplied overlapCutoff.

The maximum allowable overlap between the current group and all previous groups to permit the current group be added to the group list during k-nearest neighbor calculations.

The maximum allowable distance in basepairs between two peaks to consider for co-accessibility.

The total insertion counts from the designated group of single cells is summed across all relevant peak regions from the peakSet of the ArchRProject and normalized to the total depth provided by scaleTo.

A boolean value indicating whether to log2 transform the single-cell groups prior to computing co-accessibility correlations.

A number to be used as the seed for random number generation required in knn determination. It is recommended to keep track of the seed used so that you can reproduce results downstream.

The number of threads to be used for parallel computing.

A boolean value that determines whether standard output should be printed.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addCoAccessibility.Rd
```

Example 2 (unknown):
```unknown
addCoAccessibility(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  dimsToUse = 1:30,
  scaleDims = NULL,
  corCutOff = 0.75,
  cellsToUse = NULL,
  excludeChr = NULL,
  k = 100,
  knnIteration = 500,
  overlapCutoff = 0.8,
  maxDist = 1e+05,
  scaleTo = 10^4,
  log2Norm = TRUE,
  seed = 1,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("addCoAccessibility")
)
```

Example 3 (r):
```r
addCoAccessibility(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  dimsToUse = 1:30,
  scaleDims = NULL,
  corCutOff = 0.75,
  cellsToUse = NULL,
  excludeChr = NULL,
  k = 100,
  knnIteration = 500,
  overlapCutoff = 0.8,
  maxDist = 1e+05,
  scaleTo = 10^4,
  log2Norm = TRUE,
  seed = 1,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("addCoAccessibility")
)
```

Example 4 (r):
```r
addCoAccessibility(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  dimsToUse = 1:30,
  scaleDims = NULL,
  corCutOff = 0.75,
  cellsToUse = NULL,
  excludeChr = NULL,
  k = 100,
  knnIteration = 500,
  overlapCutoff = 0.8,
  maxDist = 1e+05,
  scaleTo = 10^4,
  log2Norm = TRUE,
  seed = 1,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("addCoAccessibility")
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
ArchRProject
```

Example 8 (unknown):
```unknown
reducedDims
```

Example 9 (unknown):
```unknown
reducedDims
```

Example 10 (unknown):
```unknown
overlapCutoff
```

Example 11 (unknown):
```unknown
ArchRProject
```

Example 12 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Co-Accessibility
proj <- addCoAccessibility(proj, k = 20)
```

Example 13 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Co-Accessibility
proj <- addCoAccessibility(proj, k = 20)
```

Example 14 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Co-Accessibility
proj <- addCoAccessibility(proj, k = 20)
```

---

## Add a feature matrix to an ArchRProject or a set of ArrowFiles

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addFeatureMatrix.html

**Contents:**
- Add a feature matrix to an ArchRProject or a set of ArrowFiles
- Arguments
- Examples

This function for each sample will independently compute counts for each feature per cell in the provided ArchRProject or set of ArrowFiles.

An ArchRProject object or character vector of paths to ArrowFiles.

A GRanges object containing the regions (aka features) to use for counting insertions for each cell.

The name to be used for storage of the feature matrix in the provided ArchRProject or ArrowFiles.

The maximum counts per feature allowed. This is used to prevent large biases in feature counts.

A boolean value indicating whether the feature matrix should be binarized prior to storage. This can be useful for downstream analyses when working with insertion counts.

A boolean value that determines whether standard output includes verbose sections.

The number of threads to be used for parallel computing.

A list of parameters to be passed for biocparallel/batchtools parallel computing.

A boolean value indicating whether to force the matrix indicated by matrixName to be overwritten if it already exists in the input.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addFeatureMatrix.Rd
```

Example 2 (unknown):
```unknown
addFeatureMatrix(
  input = NULL,
  features = NULL,
  matrixName = "FeatureMatrix",
  ceiling = 10^9,
  binarize = FALSE,
  verbose = TRUE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  force = TRUE,
  logFile = createLogFile("addFeatureMatrix")
)
```

Example 3 (r):
```r
addFeatureMatrix(
  input = NULL,
  features = NULL,
  matrixName = "FeatureMatrix",
  ceiling = 10^9,
  binarize = FALSE,
  verbose = TRUE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  force = TRUE,
  logFile = createLogFile("addFeatureMatrix")
)
```

Example 4 (r):
```r
addFeatureMatrix(
  input = NULL,
  features = NULL,
  matrixName = "FeatureMatrix",
  ceiling = 10^9,
  binarize = FALSE,
  verbose = TRUE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  force = TRUE,
  logFile = createLogFile("addFeatureMatrix")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Custom Matrix Which Is Just Peak Set
proj <- addFeatureMatrix(proj, features = getPeakSet(proj))
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Custom Matrix Which Is Just Peak Set
proj <- addFeatureMatrix(proj, features = getPeakSet(proj))
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Custom Matrix Which Is Just Peak Set
proj <- addFeatureMatrix(proj, features = getPeakSet(proj))
```

---

## Add ArchR annotations to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addArchRAnnotations.html

**Contents:**
- Add ArchR annotations to an ArchRProject
- Arguments
- Examples

This function adds information about which peaks in the ArchR database contain input regions to a given ArchRProject. For each peak, a binary value is stored indicating whether each region is observed within the peak region.

An ArchRProject object.

A string indicating the database or a path to a database to use for peak annotation. Options include ArchR, LOLA, and a valid path to a file of class ArchRAnno.

A string indicating which collection within the database to collect for annotation. For ArchR, options are "ATAC", "EncodeTFBS", "CistromeTFBS", or "Codex". For LOLA, options include "EncodeTFBS" "CistromeTFBS", "CistromeEpigenome", "Codex", or "SheffieldDnase". If supplying a custom ArchRAnno file please select a valid collection from within that database.

The name of the peakAnnotation object to be stored in the ArchRProject.

A boolean value indicating whether to force the peakAnnotation object indicated by name to be overwritten if it already exists in the given ArchRProject.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addArchRAnnotations.Rd
```

Example 2 (unknown):
```unknown
addArchRAnnotations(
  ArchRProj = NULL,
  db = "ArchR",
  collection = "EncodeTFBS",
  name = collection,
  force = FALSE,
  logFile = createLogFile("addArchRAnnotations")
)
```

Example 3 (r):
```r
addArchRAnnotations(
  ArchRProj = NULL,
  db = "ArchR",
  collection = "EncodeTFBS",
  name = collection,
  force = FALSE,
  logFile = createLogFile("addArchRAnnotations")
)
```

Example 4 (r):
```r
addArchRAnnotations(
  ArchRProj = NULL,
  db = "ArchR",
  collection = "EncodeTFBS",
  name = collection,
  force = FALSE,
  logFile = createLogFile("addArchRAnnotations")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
peakAnnotation
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
peakAnnotation
```

Example 9 (unknown):
```unknown
ArchRProject
```

Example 10 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Motif Annotations
proj <- addArchRAnnotations(proj, name = "test")
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Motif Annotations
proj <- addArchRAnnotations(proj, name = "test")
```

Example 12 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Motif Annotations
proj <- addArchRAnnotations(proj, name = "test")
```

---

## Add a peak set to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addPeakSet.html

**Contents:**
- Add a peak set to an ArchRProject
- Arguments
- Examples

This function adds a peak set as a GRanges object to a given ArchRProject.

An ArchRProject object.

A GRanges object containing the set of regions that define all peaks in the desired peak set.

The genomeAnnotation (see createGenomeAnnotation()) to be used for generating peak metadata such as nucleotide information (GC content) or chromosome sizes.

If a peakSet object has already been added to the given ArchRProject, the value of force determines whether or not to overwrite this peakSet.

**Examples:**

Example 1 (unknown):
```unknown
addPeakSet.Rd
```

Example 2 (unknown):
```unknown
addPeakSet(
  ArchRProj = NULL,
  peakSet = NULL,
  genomeAnnotation = getGenomeAnnotation(ArchRProj),
  force = FALSE
)
```

Example 3 (r):
```r
addPeakSet(
  ArchRProj = NULL,
  peakSet = NULL,
  genomeAnnotation = getGenomeAnnotation(ArchRProj),
  force = FALSE
)
```

Example 4 (r):
```r
addPeakSet(
  ArchRProj = NULL,
  peakSet = NULL,
  genomeAnnotation = getGenomeAnnotation(ArchRProj),
  force = FALSE
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
createGenomeAnnotation()
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add PeakSet
addPeakSet(proj, peakSet = getPeakSet(proj), force = TRUE)
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add PeakSet
addPeakSet(proj, peakSet = getPeakSet(proj), force = TRUE)
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add PeakSet
addPeakSet(proj, peakSet = getPeakSet(proj), force = TRUE)
```

---

## Add peak annotations to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addPeakAnnotations.html

**Contents:**
- Add peak annotations to an ArchRProject
- Arguments
- Examples

This function adds information about which peaks contain input regions to a given ArchRProject. For each peak, a binary value is stored indicating whether each region is observed within the peak region.

An ArchRProject object.

A named list of GRanges that are to be overlapped with the peakSet in the ArchRProject.

The name of peakAnnotation object to be stored as in ArchRProject.

A boolean value indicating whether to force the peakAnnotation object indicated by name to be overwritten if it already exists in the given ArchRProject.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addPeakAnnotations.Rd
```

Example 2 (unknown):
```unknown
addPeakAnnotations(
  ArchRProj = NULL,
  regions = NULL,
  name = "Region",
  force = FALSE,
  logFile = createLogFile("addPeakAnnotations")
)
```

Example 3 (r):
```r
addPeakAnnotations(
  ArchRProj = NULL,
  regions = NULL,
  name = "Region",
  force = FALSE,
  logFile = createLogFile("addPeakAnnotations")
)
```

Example 4 (r):
```r
addPeakAnnotations(
  ArchRProj = NULL,
  regions = NULL,
  name = "Region",
  force = FALSE,
  logFile = createLogFile("addPeakAnnotations")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
peakAnnotation
```

Example 8 (unknown):
```unknown
ArchRProject
```

Example 9 (unknown):
```unknown
peakAnnotation
```

Example 10 (unknown):
```unknown
ArchRProject
```

Example 11 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Motif Positions Can Be Any Interval GRanges List
positions <- getPositions(proj)

# Add Peak Annotations
proj <- addPeakAnnotations(proj, regions = positions)
```

Example 12 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Motif Positions Can Be Any Interval GRanges List
positions <- getPositions(proj)

# Add Peak Annotations
proj <- addPeakAnnotations(proj, regions = positions)
```

Example 13 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Motif Positions Can Be Any Interval GRanges List
positions <- getPositions(proj)

# Add Peak Annotations
proj <- addPeakAnnotations(proj, regions = positions)
```

---

## Add GeneScoreMatrix to ArrowFiles or an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addGeneScoreMatrix.html

**Contents:**
- Add GeneScoreMatrix to ArrowFiles or an ArchRProject
- Arguments
- Examples

This function, for each sample, will independently compute counts for each tile per cell and then infer gene activity scores.

An ArchRProject object or character vector of ArrowFiles.

A stranded GRanges object containing the ranges associated with all gene start and end coordinates.

A string giving a "gene model function" used for weighting peaks for gene score calculation. This string should be a function of x, where x is the stranded distance from the transcription start site of the gene.

The name to be used for storage of the gene activity score matrix in the provided ArchRProject or ArrowFiles.

The minimum and maximum number of basepairs upstream of the transcription start site to consider for gene activity score calculation.

The minimum and maximum number of basepairs downstream of the transcription start site or transcription termination site (based on 'useTSS' and 'extendTSS') to consider for gene activity score calculation.

An integer describing the number of bp upstream the gene to extend the gene body. This effectively makes the gene body larger as there are proximal peaks that should be weighted equally to the gene body. This parameter is used if 'useTSS=FALSE'.

An integer describing the number of bp downstream the gene to extend the gene body.This effectively makes the gene body larger as there are proximal peaks that should be weighted equally to the gene body. This parameter is used if 'useTSS=FALSE'.

A boolean value indicating whether gene boundaries should be employed during gene activity score calculation. Gene boundaries refers to the process of preventing tiles from contributing to the gene score of a given gene if there is a second gene's transcription start site between the tile and the gene of interest.

A boolean describing whether to build gene model based on gene TSS or the gene body.

A boolean describing whether to extend the gene TSS. By default useTSS uses the 1bp TSS while this parameter enables the extension of this region with 'geneUpstream' and 'geneDownstream' respectively.

The size of the tiles used for binning counts prior to gene activity score calculation.

The maximum counts per tile allowed. This is used to prevent large biases in tile counts.

A numeric scaling factor to weight genes based on the inverse of there length i.e. (Scale Factor)/(Gene Length). This is scaled from 1 to the scale factor. Small genes will be the scale factor while extremely large genes will be closer to 1. This scaling helps with the relative gene score value.

Each column in the calculated gene score matrix will be normalized to a column sum designated by scaleTo.

A character vector containing the seqnames of the chromosomes that should be excluded from this analysis.

A GRanges object containing genomic regions to blacklist that may be extremeley over-represented and thus biasing the geneScores for genes nearby that locus. saveGeneRegions The full path to a .rds file to save the GRanges object containing the regions used for calculating gene scores for each gene.

The number of threads to be used for parallel computing.

A list of parameters to be passed for biocparallel/batchtools parallel computing.

A boolean determining whether possible use threads within each multi-threaded subprocess if greater than the number of input samples.

A boolean value indicating whether to force the matrix indicated by matrixName to be overwritten if it already exist in the given input.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addGeneScoreMatrix.Rd
```

Example 2 (unknown):
```unknown
addGeneScoreMatrix(
  input = NULL,
  genes = getGenes(input),
  geneModel = "exp(-abs(x)/5000) + exp(-1)",
  matrixName = "GeneScoreMatrix",
  extendUpstream = c(1000, 1e+05),
  extendDownstream = c(1000, 1e+05),
  geneUpstream = 5000,
  geneDownstream = 0,
  useGeneBoundaries = TRUE,
  useTSS = FALSE,
  extendTSS = TRUE,
  tileSize = 500,
  ceiling = 4,
  geneScaleFactor = 5,
  scaleTo = 10000,
  excludeChr = c("chrY", "chrM"),
  blacklist = getBlacklist(input),
  saveGeneRegions = NULL,
  threads = getArchRThreads(),
  parallelParam = NULL,
  subThreading = TRUE,
  force = FALSE,
  logFile = createLogFile("addGeneScoreMatrix")
)
```

Example 3 (r):
```r
addGeneScoreMatrix(
  input = NULL,
  genes = getGenes(input),
  geneModel = "exp(-abs(x)/5000) + exp(-1)",
  matrixName = "GeneScoreMatrix",
  extendUpstream = c(1000, 1e+05),
  extendDownstream = c(1000, 1e+05),
  geneUpstream = 5000,
  geneDownstream = 0,
  useGeneBoundaries = TRUE,
  useTSS = FALSE,
  extendTSS = TRUE,
  tileSize = 500,
  ceiling = 4,
  geneScaleFactor = 5,
  scaleTo = 10000,
  excludeChr = c("chrY", "chrM"),
  blacklist = getBlacklist(input),
  saveGeneRegions = NULL,
  threads = getArchRThreads(),
  parallelParam = NULL,
  subThreading = TRUE,
  force = FALSE,
  logFile = createLogFile("addGeneScoreMatrix")
)
```

Example 4 (r):
```r
addGeneScoreMatrix(
  input = NULL,
  genes = getGenes(input),
  geneModel = "exp(-abs(x)/5000) + exp(-1)",
  matrixName = "GeneScoreMatrix",
  extendUpstream = c(1000, 1e+05),
  extendDownstream = c(1000, 1e+05),
  geneUpstream = 5000,
  geneDownstream = 0,
  useGeneBoundaries = TRUE,
  useTSS = FALSE,
  extendTSS = TRUE,
  tileSize = 500,
  ceiling = 4,
  geneScaleFactor = 5,
  scaleTo = 10000,
  excludeChr = c("chrY", "chrM"),
  blacklist = getBlacklist(input),
  saveGeneRegions = NULL,
  threads = getArchRThreads(),
  parallelParam = NULL,
  subThreading = TRUE,
  force = FALSE,
  logFile = createLogFile("addGeneScoreMatrix")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Gene Score Matrix With New Model
proj <- addGeneScoreMatrix(proj, matrixName = "GeneScoreMatrix2", geneModel = "exp(-abs(x)/10000) + exp(-1)")
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Gene Score Matrix With New Model
proj <- addGeneScoreMatrix(proj, matrixName = "GeneScoreMatrix2", geneModel = "exp(-abs(x)/10000) + exp(-1)")
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Gene Score Matrix With New Model
proj <- addGeneScoreMatrix(proj, matrixName = "GeneScoreMatrix2", geneModel = "exp(-abs(x)/10000) + exp(-1)")
```

---

## Get dimensionality reduction information stored in an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getReducedDims.html

**Contents:**
- Get dimensionality reduction information stored in an ArchRProject
- Arguments
- Examples

This function gets a dimensionality reduction object (i.e. UMAP, tSNE, etc) from a given ArchRProject.

An ArchRProject object.

The name of the reducedDims object (i.e. "IterativeLSI") to retrieve from the designated ArchRProject.

If set to "mat" or "matrix", the function will return the reducedDims object as a matrix with entries for each individual cell. Otherwise, it will return the full reducedDims object.

A vector containing the dimensions (i.e. 1:30) to return from the reducedDims object.

A boolean describing whether to z-score the reduced dimensions for each cell. This is useful for minimizing the contribution of strong biases (dominating early PCs) and lowly abundant populations. However, this may lead to stronger sample-specific biases since it is over-weighting latent PCs. If NULL this will scale the dimensions depending on if this were set true when the reducedDims were created by the dimensionality reduction method. This idea was introduced by Timothy Stuart.

A numeric cutoff for the correlation of each dimension to the sequencing depth. If the dimension has a correlation to sequencing depth that is greater than the corCutOff, it will be excluded.

**Examples:**

Example 1 (unknown):
```unknown
getReducedDims.Rd
```

Example 2 (unknown):
```unknown
getReducedDims(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  returnMatrix = TRUE,
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75
)
```

Example 3 (r):
```r
getReducedDims(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  returnMatrix = TRUE,
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75
)
```

Example 4 (r):
```r
getReducedDims(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  returnMatrix = TRUE,
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75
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
ArchRProject
```

Example 8 (unknown):
```unknown
reducedDims
```

Example 9 (unknown):
```unknown
reducedDims
```

Example 10 (unknown):
```unknown
reducedDims
```

Example 11 (unknown):
```unknown
reducedDims
```

Example 12 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Iterative LSI
getReducedDims(proj, reducedDims = "IterativeLSI")
```

Example 13 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Iterative LSI
getReducedDims(proj, reducedDims = "IterativeLSI")
```

Example 14 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Iterative LSI
getReducedDims(proj, reducedDims = "IterativeLSI")
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_filtering-doublets-from-an-archrproject.html

**Contents:**
- 5.6 Filtering Doublets from an ArchRProject

After we have added information on the predicted doublets using addDoubletScores(), we can remove these predicted doublets using filterDoublets(). One of the key elements of this filtering step is the filterRatio which is the maximum ratio of predicted doublets to filter based on the number of pass-filter cells. For example, if there are 5000 cells, the maximum number of filtered predicted doublets would be filterRatio * 5000^2 / (100000) (which simplifies to filterRatio * 5000 * 0.05). This filterRatio allows you to apply a consistent filter across multiple different samples that may have different percentages of doublets because they were run with different cell loading concentrations. The higher the filterRatio, the greater the number of cells potentially removed as doublets.

The other parameters that can be tweaked for doublet filtration are cutEnrich and cutScore. The cutEnrich is equivalent to the number of simulated doublets identified as a nearest neighbor to the cell divided by the expected number given a random uniform distribution. The cutScore refers to the -log10(pval) of the enrichment and we have found this to be a worse predictor of doublets than cutEnrich. Params for doublet filtering should be sensible and thats why the filter ratio is set to ensure that you do not over filter. If you were to plot the distribution of DoubletEnrichment or DoubletScore (which are stored in cellColData), you should see a small population with high score or enrichment and these represent putative doublets. The goal here is to filter as many doublets as possible while not removing true singlets.

To filter doublets, we use the filterDoublets() function. We save the output of this function call as a new ArchRProject for the purposes of this stepwise tutorial but you can always overwrite your original ArchRProject object.

We can compare the number of cells in projHeme1 (pre-doublet-removal) and in projHeme2 (post-doublet-removal) and see that some cells have been removed during the doublet filtration process.

If you wanted to filter more cells from the ArchR Project, you would use a higher filterRatio or alternatively tweak cutEnrich or cutScore as described above.

Since projHemeTmp was only created for illustrative purposes, we remove it from our R session.

**Examples:**

Example 1 (unknown):
```unknown
addDoubletScores()
```

Example 2 (unknown):
```unknown
filterDoublets()
```

Example 3 (unknown):
```unknown
filterRatio
```

Example 4 (unknown):
```unknown
filterRatio * 5000^2 / (100000)
```

Example 5 (unknown):
```unknown
filterRatio * 5000 * 0.05
```

Example 6 (unknown):
```unknown
filterRatio
```

Example 7 (unknown):
```unknown
filterRatio
```

Example 8 (unknown):
```unknown
-log10(pval)
```

Example 9 (unknown):
```unknown
DoubletEnrichment
```

Example 10 (unknown):
```unknown
DoubletScore
```

Example 11 (unknown):
```unknown
cellColData
```

Example 12 (unknown):
```unknown
filterDoublets()
```

Example 13 (unknown):
```unknown
ArchRProject
```

Example 14 (unknown):
```unknown
ArchRProject
```

Example 15 (python):
```python
projHeme2 <- filterDoublets(projHeme1)
## Filtering 410 cells from ArchRProject!
##  scATAC_BMMC_R1 : 243 of 4932 (4.9%)
##  scATAC_CD34_BMMC_R1 : 107 of 3275 (3.3%)
##  scATAC_PBMC_R1 : 60 of 2453 (2.4%)
```

Example 16 (r):
```r
projHeme2 <- filterDoublets(projHeme1)
## Filtering 410 cells from ArchRProject!
##  scATAC_BMMC_R1 : 243 of 4932 (4.9%)
##  scATAC_CD34_BMMC_R1 : 107 of 3275 (3.3%)
##  scATAC_PBMC_R1 : 60 of 2453 (2.4%)
```

Example 17 (r):
```r
projHeme2 <- filterDoublets(projHeme1)
## Filtering 410 cells from ArchRProject!
##  scATAC_BMMC_R1 : 243 of 4932 (4.9%)
##  scATAC_CD34_BMMC_R1 : 107 of 3275 (3.3%)
##  scATAC_PBMC_R1 : 60 of 2453 (2.4%)
```

Example 18 (unknown):
```unknown
length(getCellNames(ArchRProj = projHeme1))
## [1] 10660
length(getCellNames(ArchRProj = projHeme2))
## [1] 10250
```

Example 19 (r):
```r
length(getCellNames(ArchRProj = projHeme1))
## [1] 10660
length(getCellNames(ArchRProj = projHeme2))
## [1] 10250
```

Example 20 (r):
```r
length(getCellNames(ArchRProj = projHeme1))
## [1] 10660
length(getCellNames(ArchRProj = projHeme2))
## [1] 10250
```

Example 21 (unknown):
```unknown
filterRatio
```

Example 22 (python):
```python
projHemeTmp <- filterDoublets(projHeme1, filterRatio = 1.5)
## Filtering 614 cells from ArchRProject!
##  scATAC_BMMC_R1 : 364 of 4932 (7.4%)
##  scATAC_CD34_BMMC_R1 : 160 of 3275 (4.9%)
##  scATAC_PBMC_R1 : 90 of 2453 (3.7%)
```

Example 23 (r):
```r
projHemeTmp <- filterDoublets(projHeme1, filterRatio = 1.5)
## Filtering 614 cells from ArchRProject!
##  scATAC_BMMC_R1 : 364 of 4932 (7.4%)
##  scATAC_CD34_BMMC_R1 : 160 of 3275 (4.9%)
##  scATAC_PBMC_R1 : 90 of 2453 (3.7%)
```

Example 24 (r):
```r
projHemeTmp <- filterDoublets(projHeme1, filterRatio = 1.5)
## Filtering 614 cells from ArchRProject!
##  scATAC_BMMC_R1 : 364 of 4932 (7.4%)
##  scATAC_CD34_BMMC_R1 : 160 of 3275 (4.9%)
##  scATAC_PBMC_R1 : 90 of 2453 (3.7%)
```

Example 25 (unknown):
```unknown
projHemeTmp
```

Example 26 (unknown):
```unknown
rm(projHemeTmp)
```

Example 27 (r):
```r
rm(projHemeTmp)
```

Example 28 (r):
```r
rm(projHemeTmp)
```

---

## Get the peak co-accessibility from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getCoAccessibility.html

**Contents:**
- Get the peak co-accessibility from an ArchRProject
- Arguments
- Examples

This function obtains co-accessibility data from an ArchRProject.

An ArchRProject object.

A numeric describing the minimum numeric peak-to-peak correlation to return.

A numeric describing the bp resolution to use when returning loops. This helps with overplotting of correlated regions. This only takes affect if returnLoops = TRUE.

A boolean indicating to return the co-accessibility signal as a GRanges "loops" object designed for use with the ArchRBrowser() or as an ArchRBrowserTrack().

**Examples:**

Example 1 (unknown):
```unknown
getCoAccessibility.Rd
```

Example 2 (unknown):
```unknown
getCoAccessibility(
  ArchRProj = NULL,
  corCutOff = 0.5,
  resolution = 1,
  returnLoops = TRUE
)
```

Example 3 (r):
```r
getCoAccessibility(
  ArchRProj = NULL,
  corCutOff = 0.5,
  resolution = 1,
  returnLoops = TRUE
)
```

Example 4 (r):
```r
getCoAccessibility(
  ArchRProj = NULL,
  corCutOff = 0.5,
  resolution = 1,
  returnLoops = TRUE
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
returnLoops = TRUE
```

Example 7 (unknown):
```unknown
ArchRBrowser()
```

Example 8 (unknown):
```unknown
ArchRBrowserTrack()
```

Example 9 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Co Accessibility
proj <- addCoAccessibility(proj, k = 20)

# Get Co Accessibility
CoA <- getCoAccessibility(proj)
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Co Accessibility
proj <- addCoAccessibility(proj, k = 20)

# Get Co Accessibility
CoA <- getCoAccessibility(proj)
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Co Accessibility
proj <- addCoAccessibility(proj, k = 20)

# Get Co Accessibility
CoA <- getCoAccessibility(proj)
```

---

## Add projectSummary to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addProjectSummary.html

**Contents:**
- Add projectSummary to an ArchRProject
- Arguments
- Examples

This function adds info to the projectSummary of an ArchRProject

An ArchRProject object.

The name of the summary information to add to the ArchRProject object.

A vector to add as summary information to the ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
addProjectSummary.Rd
```

Example 2 (unknown):
```unknown
addProjectSummary(ArchRProj = NULL, name = NULL, summary = NULL)
```

Example 3 (r):
```r
addProjectSummary(ArchRProj = NULL, name = NULL, summary = NULL)
```

Example 4 (r):
```r
addProjectSummary(ArchRProj = NULL, name = NULL, summary = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Project Summary
addProjectSummary(proj, name = "test", summary = "test successful")
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Project Summary
addProjectSummary(proj, name = "test", summary = "test successful")
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Project Summary
addProjectSummary(proj, name = "test", summary = "test successful")
```

---

## Add TileMatrix to ArrowFiles or an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addTileMatrix.html

**Contents:**
- Add TileMatrix to ArrowFiles or an ArchRProject
- Arguments
- Examples

This function, for each sample, will independently compute counts for each tile

An ArchRProject object or character vector of ArrowFiles.

A named numeric vector containing the chromsome names and lengths. The default behavior is to retrieve this from the ArchRProject using getChromSizes().

A GRanges object containing genomic regions to blacklist counting in these tiles. The default behavior is to retrieve this from the ArchRProject using getBlacklist().

The size of the tiles used for binning counts in the "TileMatrix".

A boolean value indicating whether the "TileMatrix" should be binarized prior to storage.

A character vector containing the seqnames of the chromosomes that should be excluded from the "TileMatrix".

The number of threads to be used for parallel computing.

A list of parameters to be passed for biocparallel/batchtools parallel computing.

A boolean value indicating whether to force the "TileMatrix' to be overwritten if it already exist in the given input.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addTileMatrix.Rd
```

Example 2 (unknown):
```unknown
addTileMatrix(
  input = NULL,
  chromSizes = if (inherits(input, "ArchRProject")) getChromSizes(input) else NULL,
  blacklist = if (inherits(input, "ArchRProject")) getBlacklist(input) else NULL,
  tileSize = 500,
  binarize = TRUE,
  excludeChr = c("chrM", "chrY"),
  threads = getArchRThreads(),
  parallelParam = NULL,
  force = FALSE,
  logFile = createLogFile("addTileMatrix")
)
```

Example 3 (r):
```r
addTileMatrix(
  input = NULL,
  chromSizes = if (inherits(input, "ArchRProject")) getChromSizes(input) else NULL,
  blacklist = if (inherits(input, "ArchRProject")) getBlacklist(input) else NULL,
  tileSize = 500,
  binarize = TRUE,
  excludeChr = c("chrM", "chrY"),
  threads = getArchRThreads(),
  parallelParam = NULL,
  force = FALSE,
  logFile = createLogFile("addTileMatrix")
)
```

Example 4 (r):
```r
addTileMatrix(
  input = NULL,
  chromSizes = if (inherits(input, "ArchRProject")) getChromSizes(input) else NULL,
  blacklist = if (inherits(input, "ArchRProject")) getBlacklist(input) else NULL,
  tileSize = 500,
  binarize = TRUE,
  excludeChr = c("chrM", "chrY"),
  threads = getArchRThreads(),
  parallelParam = NULL,
  force = FALSE,
  logFile = createLogFile("addTileMatrix")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
getChromSizes()
```

Example 8 (unknown):
```unknown
ArchRProject
```

Example 9 (unknown):
```unknown
getBlacklist()
```

Example 10 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Tile Matrix
proj <- addTileMatrix(proj, force = TRUE, tileSize = 25000)
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Tile Matrix
proj <- addTileMatrix(proj, force = TRUE, tileSize = 25000)
```

Example 12 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Tile Matrix
proj <- addTileMatrix(proj, force = TRUE, tileSize = 25000)
```

---

## Add information to cellColData in an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addCellColData.html

**Contents:**
- Add information to cellColData in an ArchRProject
- Arguments
- Examples

This function adds new data to cellColData in a given ArchRProject.

An ArchRProject object.

The data to add to cellColData.

The column header name to be used for this new data in cellColData. If a column with this name already exists, you may set force equal to TRUE to overwrite the data in this column.

The names of the cells corresponding to data. Typically new data is added to all cells but you may use this argument to only add data to a subset of cells. Cells where data is not added are set to NA.

A boolean value indicating whether or not to overwrite data in a given column when the value passed to name already exists as a column name in cellColData.

**Examples:**

Example 1 (unknown):
```unknown
addCellColData.Rd
```

Example 2 (unknown):
```unknown
addCellColData(
  ArchRProj = NULL,
  data = NULL,
  name = NULL,
  cells = NULL,
  force = FALSE
)
```

Example 3 (r):
```r
addCellColData(
  ArchRProj = NULL,
  data = NULL,
  name = NULL,
  cells = NULL,
  force = FALSE
)
```

Example 4 (r):
```r
addCellColData(
  ArchRProj = NULL,
  data = NULL,
  name = NULL,
  cells = NULL,
  force = FALSE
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
cellColData
```

Example 8 (unknown):
```unknown
cellColData
```

Example 9 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Cell Column Data
addCellColData(proj, data = proj$TSSEnrichment, name = "TSS2", cells = getCellNames(proj))
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Cell Column Data
addCellColData(proj, data = proj$TSSEnrichment, name = "TSS2", cells = getCellNames(proj))
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Cell Column Data
addCellColData(proj, data = proj$TSSEnrichment, name = "TSS2", cells = getCellNames(proj))
```

---

## Add a matrix of deviations for a given peakAnnotation to Arrow Files in ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addDeviationsMatrix.html

**Contents:**
- Add a matrix of deviations for a given peakAnnotation to Arrow Files in ArchRProject
- Arguments
- Examples

This function will compute peakAnnotation deviations for each ArrowFiles independently while controlling for global biases (low-memory requirement).

An ArchRProject object.

The name of the peakAnnotation stored in the ArchRProject.

A custom peakAnnotation matches object used as input for the hypergeometric test. See motifmatchr::matchmotifs() for additional information.

A SummarizedExperiment that contains for each peak a set of background peaks matched by biases such as total accessibility and GC nucleotide content. This can be computed using addBgdPeaks and accessed by getBgdPeaks.

The name to be used for storage of the deviations matrix in the provided ArchRProject.

A string or character vector that indicates whether to save the ouptut matrices as deviations ("deviations") z-scores ("z"), or both (c("deviations","z")).

A boolean value indicating whether the input matrix should be binarized before calculating deviations. This is often desired when working with insertion counts.

An integer for which deviations algorithm to use (1 = R native or 2 = C++ native).

The number of threads to be used for parallel computing.

A boolean value that determines whether standard output includes verbose sections.

A list of parameters to be passed for biocparallel/batchtools parallel computing.

A boolean value indicating whether to force the matrix indicated by matrixName to be overwritten if it already exists in the ArrowFiles associated with the given ArchRProject.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addDeviationsMatrix.Rd
```

Example 2 (unknown):
```unknown
addDeviationsMatrix(
  ArchRProj = NULL,
  peakAnnotation = NULL,
  matches = NULL,
  bgdPeaks = getBgdPeaks(ArchRProj, method = "chromVAR"),
  matrixName = NULL,
  out = c("z", "deviations"),
  binarize = FALSE,
  version = 2,
  threads = getArchRThreads(),
  verbose = TRUE,
  parallelParam = NULL,
  force = FALSE,
  logFile = createLogFile("addDeviationsMatrix")
)
```

Example 3 (r):
```r
addDeviationsMatrix(
  ArchRProj = NULL,
  peakAnnotation = NULL,
  matches = NULL,
  bgdPeaks = getBgdPeaks(ArchRProj, method = "chromVAR"),
  matrixName = NULL,
  out = c("z", "deviations"),
  binarize = FALSE,
  version = 2,
  threads = getArchRThreads(),
  verbose = TRUE,
  parallelParam = NULL,
  force = FALSE,
  logFile = createLogFile("addDeviationsMatrix")
)
```

Example 4 (r):
```r
addDeviationsMatrix(
  ArchRProj = NULL,
  peakAnnotation = NULL,
  matches = NULL,
  bgdPeaks = getBgdPeaks(ArchRProj, method = "chromVAR"),
  matrixName = NULL,
  out = c("z", "deviations"),
  binarize = FALSE,
  version = 2,
  threads = getArchRThreads(),
  verbose = TRUE,
  parallelParam = NULL,
  force = FALSE,
  logFile = createLogFile("addDeviationsMatrix")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
peakAnnotation
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
peakAnnotation
```

Example 9 (unknown):
```unknown
motifmatchr::matchmotifs()
```

Example 10 (unknown):
```unknown
SummarizedExperiment
```

Example 11 (unknown):
```unknown
addBgdPeaks
```

Example 12 (unknown):
```unknown
getBgdPeaks
```

Example 13 (unknown):
```unknown
ArchRProject
```

Example 14 (unknown):
```unknown
ArchRProject
```

Example 15 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Background Peaks
proj <- addBgdPeaks(proj, force = TRUE)

# Add Motif Deviations
proj <- addDeviationsMatrix(
  ArchRProj = proj, 
  peakAnnotation = "Motif",
  force = TRUE
)
```

Example 16 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Background Peaks
proj <- addBgdPeaks(proj, force = TRUE)

# Add Motif Deviations
proj <- addDeviationsMatrix(
  ArchRProj = proj, 
  peakAnnotation = "Motif",
  force = TRUE
)
```

Example 17 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Background Peaks
proj <- addBgdPeaks(proj, force = TRUE)

# Add Motif Deviations
proj <- addDeviationsMatrix(
  ArchRProj = proj, 
  peakAnnotation = "Motif",
  force = TRUE
)
```

---

## Add Peak2GeneLinks to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addPeak2GeneLinks.html

**Contents:**
- Add Peak2GeneLinks to an ArchRProject
- Arguments
- Examples

This function will add peak-to-gene links to a given ArchRProject

An ArchRProject object.

The name of the reducedDims object (i.e. "IterativeLSI") to retrieve from the designated ArchRProject.

The name of the matrix containing gene expression information to be used for determining peak-to-gene links. See getAvailableMatrices(ArchRProj)

A vector containing the dimensions from the reducedDims object to use in clustering.

A boolean value that indicates whether to z-score the reduced dimensions for each cell. This is useful for minimizing the contribution of strong biases (dominating early PCs) and lowly abundant populations. However, this may lead to stronger sample-specific biases since it is over-weighting latent PCs. If set to NULL this will scale the dimensions based on the value of scaleDims when the reducedDims were originally created during dimensionality reduction. This idea was introduced by Timothy Stuart.

A numeric cutoff for the correlation of each dimension to the sequencing depth. If the dimension has a correlation to sequencing depth that is greater than the corCutOff, it will be excluded from analysis.

A character vector of cellNames to compute peak-to-gene links on if desired to run on a subset of the total cells.

A character vector containing the seqnames of the chromosomes that should be excluded from this analysis.

The number of k-nearest neighbors to use for creating single-cell groups for correlation analyses.

The number of k-nearest neighbor groupings to test for passing the supplied overlapCutoff.

The maximum allowable overlap between the current group and all previous groups to permit the current group be added to the group list during k-nearest neighbor calculations.

The maximum allowable distance in basepairs between two peaks to consider for co-accessibility.

The total insertion counts from the designated group of single cells is summed across all relevant peak regions from the peakSet of the ArchRProject and normalized to the total depth provided by scaleTo.

A boolean value indicating whether to log2 transform the single-cell groups prior to computing co-accessibility correlations.

A numeric describing the cutoff for RNA integration to use when picking cells for groupings.

Add empirical p-values based on randomly correlating peaks and genes not on the same seqname.

Add permuted p-values based on shuffle sample correlating peaks and genes. This approach was adapted from Regner et al 2021 "A multi-omic single-cell landscape of human gynecologic malignancies".

An integer representing the number of permutations to run for Regner et al 2021 approach.

A number to be used as the seed for random number generation required in knn determination. It is recommended to keep track of the seed used so that you can reproduce results downstream.

The number of threads to be used for parallel computing.

A boolean value that determines whether standard output should be printed.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addPeak2GeneLinks.Rd
```

Example 2 (unknown):
```unknown
addPeak2GeneLinks(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  useMatrix = "GeneIntegrationMatrix",
  dimsToUse = 1:30,
  scaleDims = NULL,
  corCutOff = 0.75,
  cellsToUse = NULL,
  excludeChr = NULL,
  k = 100,
  knnIteration = 500,
  overlapCutoff = 0.8,
  maxDist = 250000,
  scaleTo = 10^4,
  log2Norm = TRUE,
  predictionCutoff = 0.4,
  addEmpiricalPval = FALSE,
  addPermutedPval = FALSE,
  nperm = 100,
  seed = 1,
  threads = max(floor(getArchRThreads()/2), 1),
  verbose = TRUE,
  logFile = createLogFile("addPeak2GeneLinks")
)
```

Example 3 (r):
```r
addPeak2GeneLinks(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  useMatrix = "GeneIntegrationMatrix",
  dimsToUse = 1:30,
  scaleDims = NULL,
  corCutOff = 0.75,
  cellsToUse = NULL,
  excludeChr = NULL,
  k = 100,
  knnIteration = 500,
  overlapCutoff = 0.8,
  maxDist = 250000,
  scaleTo = 10^4,
  log2Norm = TRUE,
  predictionCutoff = 0.4,
  addEmpiricalPval = FALSE,
  addPermutedPval = FALSE,
  nperm = 100,
  seed = 1,
  threads = max(floor(getArchRThreads()/2), 1),
  verbose = TRUE,
  logFile = createLogFile("addPeak2GeneLinks")
)
```

Example 4 (r):
```r
addPeak2GeneLinks(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  useMatrix = "GeneIntegrationMatrix",
  dimsToUse = 1:30,
  scaleDims = NULL,
  corCutOff = 0.75,
  cellsToUse = NULL,
  excludeChr = NULL,
  k = 100,
  knnIteration = 500,
  overlapCutoff = 0.8,
  maxDist = 250000,
  scaleTo = 10^4,
  log2Norm = TRUE,
  predictionCutoff = 0.4,
  addEmpiricalPval = FALSE,
  addPermutedPval = FALSE,
  nperm = 100,
  seed = 1,
  threads = max(floor(getArchRThreads()/2), 1),
  verbose = TRUE,
  logFile = createLogFile("addPeak2GeneLinks")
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
ArchRProject
```

Example 8 (unknown):
```unknown
getAvailableMatrices(ArchRProj)
```

Example 9 (unknown):
```unknown
reducedDims
```

Example 10 (unknown):
```unknown
reducedDims
```

Example 11 (unknown):
```unknown
overlapCutoff
```

Example 12 (unknown):
```unknown
ArchRProject
```

Example 13 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add P2G Links
proj <- addPeak2GeneLinks(proj, k = 20)

# Get P2G Links
p2g <- getPeak2GeneLinks(proj)
```

Example 14 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add P2G Links
proj <- addPeak2GeneLinks(proj, k = 20)

# Get P2G Links
p2g <- getPeak2GeneLinks(proj)
```

Example 15 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add P2G Links
proj <- addPeak2GeneLinks(proj, k = 20)

# Get P2G Links
p2g <- getPeak2GeneLinks(proj)
```

---

## Create ArchRProject from ArrowFiles

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_ArchRProject.html

**Contents:**
- Create ArchRProject from ArrowFiles
- Arguments
- Examples

This function will create an ArchRProject from the provided ArrowFiles.

A character vector containing the relative paths to the ArrowFiles to be used.

A name for the relative path of the outputDirectory for ArchR results. Relative to the current working directory.

A boolean value indicating whether ArrowFiles should be copied into outputDirectory.

The geneAnnotation object (see createGeneAnnotation()) to be used for downstream analyses such as calculating TSS Enrichment Scores, Gene Scores, etc.

The genomeAnnotation object (see createGenomeAnnotation()) to be used for downstream analyses requiring genome information such as nucleotide information or chromosome sizes.

A boolean value indicating whether to show the ascii ArchR logo after successful creation of an ArchRProject.

The number of threads to use for parallel execution.

**Examples:**

Example 1 (unknown):
```unknown
ArchRProject.Rd
```

Example 2 (unknown):
```unknown
ArchRProject(
  ArrowFiles = NULL,
  outputDirectory = "ArchROutput",
  copyArrows = TRUE,
  geneAnnotation = getGeneAnnotation(),
  genomeAnnotation = getGenomeAnnotation(),
  showLogo = TRUE,
  threads = getArchRThreads()
)
```

Example 3 (r):
```r
ArchRProject(
  ArrowFiles = NULL,
  outputDirectory = "ArchROutput",
  copyArrows = TRUE,
  geneAnnotation = getGeneAnnotation(),
  genomeAnnotation = getGenomeAnnotation(),
  showLogo = TRUE,
  threads = getArchRThreads()
)
```

Example 4 (r):
```r
ArchRProject(
  ArrowFiles = NULL,
  outputDirectory = "ArchROutput",
  copyArrows = TRUE,
  geneAnnotation = getGeneAnnotation(),
  genomeAnnotation = getGenomeAnnotation(),
  showLogo = TRUE,
  threads = getArchRThreads()
)
```

Example 5 (unknown):
```unknown
outputDirectory
```

Example 6 (unknown):
```unknown
geneAnnotation
```

Example 7 (unknown):
```unknown
createGeneAnnotation()
```

Example 8 (unknown):
```unknown
genomeAnnotation
```

Example 9 (unknown):
```unknown
createGenomeAnnotation()
```

Example 10 (unknown):
```unknown
ArchRProject
```

Example 11 (unknown):
```unknown
# Get Test Arrow
arrow <- getTestArrow()

# Create ArchR Project for Analysis
proj <- ArchRProject(arrow)
```

Example 12 (r):
```r
# Get Test Arrow
arrow <- getTestArrow()

# Create ArchR Project for Analysis
proj <- ArchRProject(arrow)
```

Example 13 (r):
```r
# Get Test Arrow
arrow <- getTestArrow()

# Create ArchR Project for Analysis
proj <- ArchRProject(arrow)
```

---

## Add information to sampleColData in an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addSampleColData.html

**Contents:**
- Add information to sampleColData in an ArchRProject
- Arguments
- Examples

This function adds new data to sampleColData in an ArchRProject.

An ArchRProject object.

A vector containing the data to be added to sampleColData.

The column header name to be used for this new data in sampleColData. If a column with this name already exists, you may set force equal to TRUE to overwrite the data in this column.

The names of the samples corresponding to data. Typically new data is added to all samples but you may use this argument to only add data to a subset of samples. Samples where data is not added are set to NA.

A boolean value that indicates whether or not to overwrite data in a given column when the value passed to name already exists as a column name in sampleColData.

**Examples:**

Example 1 (unknown):
```unknown
addSampleColData.Rd
```

Example 2 (unknown):
```unknown
addSampleColData(
  ArchRProj = NULL,
  data = NULL,
  name = NULL,
  samples = NULL,
  force = FALSE
)
```

Example 3 (r):
```r
addSampleColData(
  ArchRProj = NULL,
  data = NULL,
  name = NULL,
  samples = NULL,
  force = FALSE
)
```

Example 4 (r):
```r
addSampleColData(
  ArchRProj = NULL,
  data = NULL,
  name = NULL,
  samples = NULL,
  force = FALSE
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
sampleColData
```

Example 7 (unknown):
```unknown
sampleColData
```

Example 8 (unknown):
```unknown
sampleColData
```

Example 9 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Sample Column Data
addSampleColData(proj, data = 1, name = "Test", samples = "PBSmall")
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Sample Column Data
addSampleColData(proj, data = 1, name = "Test", samples = "PBSmall")
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Sample Column Data
addSampleColData(proj, data = 1, name = "Test", samples = "PBSmall")
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_projecting-bulk-atac-seq-data.html

**Contents:**
- 20.1 Projecting bulk ATAC-seq data

Projection of bulk ATAC-seq data into a single-cell dimensionality reduction is handled by the projectBulkATAC() function. This function accepts a SummarizedExperiment object containing the relevant bulk ATAC-seq data, subsets this object based on overlap of the peak regions in the bulk ATAC-seq SummarizedExperiment and single-cell ArchRProject, simulates sub-sampled “pseudocells”, and projects these pseudocells into the specified dimensionality reduction and embedding. A “pseudocell” is a downsampled representation of a bulk ATAC-seq library

To get the projectBulkATAC() function to work, the SummarizedExperiment object must be properly formatted. In particular, there needs to be an assay named “counts” containing the raw counts for each peak (row) for each sample (column). The rowRanges can be any peak set and the projectBulkATAC() function will match those rows to the peakSet of your ArchRProject based on overlaps. This means that it is not required to have a counts matrix based on the exact same set of peaks as used in your ArchRProject, enabling projection of bulk ATAC-seq data analyzed previously, for example from publicly available sources.

Below, we demonstrate the core functionality of projectBulkATAC() using a data set of bulk ATAC-seq data from FACS-enriched hematopoietic cell types (Corces et al. Nature Genetics 2015). First, lets download the counts matrix from GEO and fix the column names to be more human readable.

Inspecting the first few rows and columns of this data.frame shows that the first three columns are actually the peak coordinates and the remaining columns represent the individual samples. Because of this, we need to strip out the peak information and create a separate GenomicRanges object to represent the peak regions.

We don’t need all of the data in this counts matrix so for simplicity we will subset the counts matrix to only include a few cell types (columns) with data that is well-represented in our tutorial dataset.

Now we are ready to create our SummarizedExperiment object using the raw counts and peak regions.

To project these bulk samples using projectBulkATAC(), we specify the reducedDims and embedding we want to use as well as the number of “pseudocells” we want to project.

The output of projectBulkATAC() is a list object containing 3 entries discussed below.

simulatedBulkUMAP is a DataFrame containing the embedding coordinates for the simulated “pseduocells”.

singleCellUMAP is a DataFrame containing the embedding coordinates for all of the original single-cells in your ArchRProject.

simulatedReducedDims is a DataFrame containing the coordinates in the given reduced dimensions (i.e. “IterativeLSI”) for each of the simulated “pseudocells”.

Once we have the output of projectBulkATAC(), we often just want to plot this data to see where in our embedding the simulated “pseudocells” fall. There are many ways to do this but the easiest is to just concatenate the data from projectBulkATAC(), create a color palette, and use ggPoint() to plot.

In the resulting projection UMAP plot, you can see that the bulk ATAC-seq pseudocells pile up in the regions occupied by the corresponding single-cells.

At this point in the tutorial, we are done modifying our ArchRProject so lets save it one last time to make sure all of our changes are saved on disk. We will just save it on top of our previous projHeme5 directory.

projHeme5 <- saveArchRProject(ArchRProj = projHeme5, outputDirectory = “Save-ProjHeme5”, load = TRUE)

**Examples:**

Example 1 (unknown):
```unknown
projectBulkATAC()
```

Example 2 (unknown):
```unknown
SummarizedExperiment
```

Example 3 (unknown):
```unknown
SummarizedExperiment
```

Example 4 (unknown):
```unknown
ArchRProject
```

Example 5 (unknown):
```unknown
projectBulkATAC()
```

Example 6 (unknown):
```unknown
SummarizedExperiment
```

Example 7 (unknown):
```unknown
projectBulkATAC()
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
projectBulkATAC()
```

Example 11 (unknown):
```unknown
#Download bulk ATAC-seq data and organize raw counts matrix
download.file(url = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE74nnn/GSE74912/suppl/GSE74912_ATACseq_All_Counts.txt.gz", destfile = "Corces_HemeAML_BulkATAC.txt.gz")
download.file(url = "https://jeffgranja.s3.amazonaws.com/ArchR/TestData/Corces_HemeAML_ReHeader.txt", destfile = "Corces_HemeAML_ReHeader.txt")

df <- read.table(file = "Corces_HemeAML_BulkATAC.txt.gz", header = TRUE, sep = '\t', stringsAsFactors = FALSE)
header <- read.table(file = "Corces_HemeAML_ReHeader.txt", header = TRUE, sep = '\t', stringsAsFactors = FALSE)
colnames(df) <- header$NewHeader
df[1:6,1:6]
##    chr  start    end Donor4983_1A_HSC Donor4983_2A_MPP Donor4983_3A_LMPP
## 1 chr1  10025  10525                1                0                 4
## 2 chr1  13252  13752                0                5                 6
## 3 chr1  16019  16519                4                2                 6
## 4 chr1  96376  96876                0                0                 0
## 5 chr1 115440 115940                0                3                 0
## 6 chr1 235393 235893                0                2                 2
```

Example 12 (r):
```r
#Download bulk ATAC-seq data and organize raw counts matrix
download.file(url = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE74nnn/GSE74912/suppl/GSE74912_ATACseq_All_Counts.txt.gz", destfile = "Corces_HemeAML_BulkATAC.txt.gz")
download.file(url = "https://jeffgranja.s3.amazonaws.com/ArchR/TestData/Corces_HemeAML_ReHeader.txt", destfile = "Corces_HemeAML_ReHeader.txt")

df <- read.table(file = "Corces_HemeAML_BulkATAC.txt.gz", header = TRUE, sep = '\t', stringsAsFactors = FALSE)
header <- read.table(file = "Corces_HemeAML_ReHeader.txt", header = TRUE, sep = '\t', stringsAsFactors = FALSE)
colnames(df) <- header$NewHeader
df[1:6,1:6]
##    chr  start    end Donor4983_1A_HSC Donor4983_2A_MPP Donor4983_3A_LMPP
## 1 chr1  10025  10525                1                0                 4
## 2 chr1  13252  13752                0                5                 6
## 3 chr1  16019  16519                4                2                 6
## 4 chr1  96376  96876                0                0                 0
## 5 chr1 115440 115940                0                3                 0
## 6 chr1 235393 235893                0                2                 2
```

Example 13 (r):
```r
#Download bulk ATAC-seq data and organize raw counts matrix
download.file(url = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE74nnn/GSE74912/suppl/GSE74912_ATACseq_All_Counts.txt.gz", destfile = "Corces_HemeAML_BulkATAC.txt.gz")
download.file(url = "https://jeffgranja.s3.amazonaws.com/ArchR/TestData/Corces_HemeAML_ReHeader.txt", destfile = "Corces_HemeAML_ReHeader.txt")

df <- read.table(file = "Corces_HemeAML_BulkATAC.txt.gz", header = TRUE, sep = '\t', stringsAsFactors = FALSE)
header <- read.table(file = "Corces_HemeAML_ReHeader.txt", header = TRUE, sep = '\t', stringsAsFactors = FALSE)
colnames(df) <- header$NewHeader
df[1:6,1:6]
##    chr  start    end Donor4983_1A_HSC Donor4983_2A_MPP Donor4983_3A_LMPP
## 1 chr1  10025  10525                1                0                 4
## 2 chr1  13252  13752                0                5                 6
## 3 chr1  16019  16519                4                2                 6
## 4 chr1  96376  96876                0                0                 0
## 5 chr1 115440 115940                0                3                 0
## 6 chr1 235393 235893                0                2                 2
```

Example 14 (unknown):
```unknown
GenomicRanges
```

Example 15 (unknown):
```unknown
bulk_gr <- GRanges(seqnames = df$chr, ranges = IRanges(start = df$start+1, end = df$end))
df <- df[,which(colnames(df) %ni% c("chr","start","end"))]
rownames(df) <- paste(bulk_gr)
```

Example 16 (r):
```r
bulk_gr <- GRanges(seqnames = df$chr, ranges = IRanges(start = df$start+1, end = df$end))
df <- df[,which(colnames(df) %ni% c("chr","start","end"))]
rownames(df) <- paste(bulk_gr)
```

Example 17 (r):
```r
bulk_gr <- GRanges(seqnames = df$chr, ranges = IRanges(start = df$start+1, end = df$end))
df <- df[,which(colnames(df) %ni% c("chr","start","end"))]
rownames(df) <- paste(bulk_gr)
```

Example 18 (unknown):
```unknown
colsToKeep <- c("Donor4983_10A_CD8Tcell",
                "Donor4983_9A_CD4Tcell",
                "Donor5483_13A_Bcell",
                "Donor5483_11B_NKcell",
                "Donor7256_7B_Mono")
df <- df[,colsToKeep]
```

Example 19 (r):
```r
colsToKeep <- c("Donor4983_10A_CD8Tcell",
                "Donor4983_9A_CD4Tcell",
                "Donor5483_13A_Bcell",
                "Donor5483_11B_NKcell",
                "Donor7256_7B_Mono")
df <- df[,colsToKeep]
```

Example 20 (r):
```r
colsToKeep <- c("Donor4983_10A_CD8Tcell",
                "Donor4983_9A_CD4Tcell",
                "Donor5483_13A_Bcell",
                "Donor5483_11B_NKcell",
                "Donor7256_7B_Mono")
df <- df[,colsToKeep]
```

Example 21 (unknown):
```unknown
SummarizedExperiment
```

Example 22 (python):
```python
seBulk <- SummarizedExperiment(assays = SimpleList(counts = as.matrix(df)), rowRanges = bulk_gr)
seBulk
## class: RangedSummarizedExperiment 
## dim: 590650 5 
## metadata(0):
## assays(1): counts
## rownames(590650): chr1:10026-10525 chr1:13253-13752 ...
##   chrX:154912442-154912941 chrX:155259861-155260360
## rowData names(0):
## colnames(5): Donor4983_10A_CD8Tcell Donor4983_9A_CD4Tcell
##   Donor5483_13A_Bcell Donor5483_11B_NKcell Donor7256_7B_Mono
## colData names(0):
```

Example 23 (r):
```r
seBulk <- SummarizedExperiment(assays = SimpleList(counts = as.matrix(df)), rowRanges = bulk_gr)
seBulk
## class: RangedSummarizedExperiment 
## dim: 590650 5 
## metadata(0):
## assays(1): counts
## rownames(590650): chr1:10026-10525 chr1:13253-13752 ...
##   chrX:154912442-154912941 chrX:155259861-155260360
## rowData names(0):
## colnames(5): Donor4983_10A_CD8Tcell Donor4983_9A_CD4Tcell
##   Donor5483_13A_Bcell Donor5483_11B_NKcell Donor7256_7B_Mono
## colData names(0):
```

Example 24 (r):
```r
seBulk <- SummarizedExperiment(assays = SimpleList(counts = as.matrix(df)), rowRanges = bulk_gr)
seBulk
## class: RangedSummarizedExperiment 
## dim: 590650 5 
## metadata(0):
## assays(1): counts
## rownames(590650): chr1:10026-10525 chr1:13253-13752 ...
##   chrX:154912442-154912941 chrX:155259861-155260360
## rowData names(0):
## colnames(5): Donor4983_10A_CD8Tcell Donor4983_9A_CD4Tcell
##   Donor5483_13A_Bcell Donor5483_11B_NKcell Donor7256_7B_Mono
## colData names(0):
```

Example 25 (unknown):
```unknown
projectBulkATAC()
```

Example 26 (unknown):
```unknown
reducedDims
```

Example 27 (unknown):
```unknown
bulkPro <- projectBulkATAC(ArchRProj = projHeme5,
                           seATAC = seBulk,
                           reducedDims = "IterativeLSI",
                           embedding = "UMAP",
                           n = 250)
## ArchR logging to : ArchRLogs/ArchR-projectBulkATAC-927f8515a-Date-2025-02-06_Time-03-26-58.532702.log
## If there is an issue, please report to github with logFile!
## Overlap Ratio of Reduced Dims Features = 0.99084
## 2025-02-06 03:26:59.057741 :
## 03:27:07 Creating temp directory /tmp/RtmpCdKDaq/dir9e918331
## untar: using cmd = '/usr/bin/tar -xf '/workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjHeme1/Embeddings/Save-Uwot-UMAP-Params-IterativeLSI-92066cb76-Date-2025-02-06_Time-01-06-45.092175.tar' -C '/tmp/RtmpCdKDaq/dir9e918331''
## 03:27:11 Read 6250 rows and found 30 numeric columns
## 03:27:11 Processing block 1 of 1
## 03:27:11 Writing NN index file to temp file /tmp/RtmpCdKDaq/file9249c80e4
## 03:27:11 Searching Annoy index using 8 threads, search_k = 3000
## 03:27:12 Commencing smooth kNN distance calibration using 8 threads with target n_neighbors = 30
## 03:27:12 Initializing by weighted average of neighbor coordinates using 8 threads
## 03:27:12 Commencing optimization for 67 epochs, with 187500 positive edges
## 03:27:12 Finished
## ArchR logging successful to : ArchRLogs/ArchR-projectBulkATAC-927f8515a-Date-2025-02-06_Time-03-26-58.532702.log
bulkPro
## List of length 3
## names(3): simulatedBulkUMAP singleCellUMAP simulatedReducedDims
```

Example 28 (r):
```r
bulkPro <- projectBulkATAC(ArchRProj = projHeme5,
                           seATAC = seBulk,
                           reducedDims = "IterativeLSI",
                           embedding = "UMAP",
                           n = 250)
## ArchR logging to : ArchRLogs/ArchR-projectBulkATAC-927f8515a-Date-2025-02-06_Time-03-26-58.532702.log
## If there is an issue, please report to github with logFile!
## Overlap Ratio of Reduced Dims Features = 0.99084
## 2025-02-06 03:26:59.057741 :
## 03:27:07 Creating temp directory /tmp/RtmpCdKDaq/dir9e918331
## untar: using cmd = '/usr/bin/tar -xf '/workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjHeme1/Embeddings/Save-Uwot-UMAP-Params-IterativeLSI-92066cb76-Date-2025-02-06_Time-01-06-45.092175.tar' -C '/tmp/RtmpCdKDaq/dir9e918331''
## 03:27:11 Read 6250 rows and found 30 numeric columns
## 03:27:11 Processing block 1 of 1
## 03:27:11 Writing NN index file to temp file /tmp/RtmpCdKDaq/file9249c80e4
## 03:27:11 Searching Annoy index using 8 threads, search_k = 3000
## 03:27:12 Commencing smooth kNN distance calibration using 8 threads with target n_neighbors = 30
## 03:27:12 Initializing by weighted average of neighbor coordinates using 8 threads
## 03:27:12 Commencing optimization for 67 epochs, with 187500 positive edges
## 03:27:12 Finished
## ArchR logging successful to : ArchRLogs/ArchR-projectBulkATAC-927f8515a-Date-2025-02-06_Time-03-26-58.532702.log
bulkPro
## List of length 3
## names(3): simulatedBulkUMAP singleCellUMAP simulatedReducedDims
```

Example 29 (r):
```r
bulkPro <- projectBulkATAC(ArchRProj = projHeme5,
                           seATAC = seBulk,
                           reducedDims = "IterativeLSI",
                           embedding = "UMAP",
                           n = 250)
## ArchR logging to : ArchRLogs/ArchR-projectBulkATAC-927f8515a-Date-2025-02-06_Time-03-26-58.532702.log
## If there is an issue, please report to github with logFile!
## Overlap Ratio of Reduced Dims Features = 0.99084
## 2025-02-06 03:26:59.057741 :
## 03:27:07 Creating temp directory /tmp/RtmpCdKDaq/dir9e918331
## untar: using cmd = '/usr/bin/tar -xf '/workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjHeme1/Embeddings/Save-Uwot-UMAP-Params-IterativeLSI-92066cb76-Date-2025-02-06_Time-01-06-45.092175.tar' -C '/tmp/RtmpCdKDaq/dir9e918331''
## 03:27:11 Read 6250 rows and found 30 numeric columns
## 03:27:11 Processing block 1 of 1
## 03:27:11 Writing NN index file to temp file /tmp/RtmpCdKDaq/file9249c80e4
## 03:27:11 Searching Annoy index using 8 threads, search_k = 3000
## 03:27:12 Commencing smooth kNN distance calibration using 8 threads with target n_neighbors = 30
## 03:27:12 Initializing by weighted average of neighbor coordinates using 8 threads
## 03:27:12 Commencing optimization for 67 epochs, with 187500 positive edges
## 03:27:12 Finished
## ArchR logging successful to : ArchRLogs/ArchR-projectBulkATAC-927f8515a-Date-2025-02-06_Time-03-26-58.532702.log
bulkPro
## List of length 3
## names(3): simulatedBulkUMAP singleCellUMAP simulatedReducedDims
```

Example 30 (unknown):
```unknown
projectBulkATAC()
```

Example 31 (unknown):
```unknown
simulatedBulkUMAP
```

Example 32 (unknown):
```unknown
head(bulkPro$simulatedBulkUMAP)
## DataFrame with 6 rows and 3 columns
##                              UMAP1      UMAP2                   Type
##                          <numeric>  <numeric>                  <Rle>
## Donor4983_10A_CD8Tcell#1   9.37652 -0.2009891 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#2   9.69217  0.4535988 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#3   9.65991 -0.0697212 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#4   9.65814 -0.0221541 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#5   9.64607  0.1114746 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#6   9.46927 -0.2376311 Donor4983_10A_CD8Tcell
```

Example 33 (r):
```r
head(bulkPro$simulatedBulkUMAP)
## DataFrame with 6 rows and 3 columns
##                              UMAP1      UMAP2                   Type
##                          <numeric>  <numeric>                  <Rle>
## Donor4983_10A_CD8Tcell#1   9.37652 -0.2009891 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#2   9.69217  0.4535988 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#3   9.65991 -0.0697212 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#4   9.65814 -0.0221541 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#5   9.64607  0.1114746 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#6   9.46927 -0.2376311 Donor4983_10A_CD8Tcell
```

Example 34 (r):
```r
head(bulkPro$simulatedBulkUMAP)
## DataFrame with 6 rows and 3 columns
##                              UMAP1      UMAP2                   Type
##                          <numeric>  <numeric>                  <Rle>
## Donor4983_10A_CD8Tcell#1   9.37652 -0.2009891 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#2   9.69217  0.4535988 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#3   9.65991 -0.0697212 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#4   9.65814 -0.0221541 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#5   9.64607  0.1114746 Donor4983_10A_CD8Tcell
## Donor4983_10A_CD8Tcell#6   9.46927 -0.2376311 Donor4983_10A_CD8Tcell
```

Example 35 (unknown):
```unknown
singleCellUMAP
```

Example 36 (unknown):
```unknown
ArchRProject
```

Example 37 (unknown):
```unknown
head(bulkPro$singleCellUMAP)
## DataFrame with 6 rows and 3 columns
##                                        UMAP1     UMAP2   Type
##                                    <numeric> <numeric>  <Rle>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1 -2.0100708 -0.463790 scATAC
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1  8.3619858  1.214364 scATAC
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1 -0.1737829 -9.489737 scATAC
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1 -0.1669594 -7.583627 scATAC
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 -0.0378193 -8.868483 scATAC
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1 -2.8937029  0.609718 scATAC
```

Example 38 (r):
```r
head(bulkPro$singleCellUMAP)
## DataFrame with 6 rows and 3 columns
##                                        UMAP1     UMAP2   Type
##                                    <numeric> <numeric>  <Rle>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1 -2.0100708 -0.463790 scATAC
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1  8.3619858  1.214364 scATAC
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1 -0.1737829 -9.489737 scATAC
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1 -0.1669594 -7.583627 scATAC
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 -0.0378193 -8.868483 scATAC
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1 -2.8937029  0.609718 scATAC
```

Example 39 (r):
```r
head(bulkPro$singleCellUMAP)
## DataFrame with 6 rows and 3 columns
##                                        UMAP1     UMAP2   Type
##                                    <numeric> <numeric>  <Rle>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1 -2.0100708 -0.463790 scATAC
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1  8.3619858  1.214364 scATAC
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1 -0.1737829 -9.489737 scATAC
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1 -0.1669594 -7.583627 scATAC
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 -0.0378193 -8.868483 scATAC
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1 -2.8937029  0.609718 scATAC
```

Example 40 (unknown):
```unknown
simulatedReducedDims
```

Example 41 (unknown):
```unknown
head(bulkPro$simulatedReducedDims[,1:5])
##                               LSI1     LSI2       LSI3        LSI4      LSI5
## Donor4983_10A_CD8Tcell#1 -4.625283 1.686137 -0.5859489 -0.16511159 0.5173089
## Donor4983_10A_CD8Tcell#2 -4.655096 1.604512 -0.3136310 -0.22394294 0.4209449
## Donor4983_10A_CD8Tcell#3 -4.677772 1.683076 -0.5080028 -0.01157532 0.5635535
## Donor4983_10A_CD8Tcell#4 -4.631163 1.706387 -0.4764640 -0.02528689 0.4869747
## Donor4983_10A_CD8Tcell#5 -4.643288 1.659233 -0.5008208 -0.17292483 0.3627571
## Donor4983_10A_CD8Tcell#6 -4.614042 1.690643 -0.3981789 -0.01228556 0.6056827
```

Example 42 (r):
```r
head(bulkPro$simulatedReducedDims[,1:5])
##                               LSI1     LSI2       LSI3        LSI4      LSI5
## Donor4983_10A_CD8Tcell#1 -4.625283 1.686137 -0.5859489 -0.16511159 0.5173089
## Donor4983_10A_CD8Tcell#2 -4.655096 1.604512 -0.3136310 -0.22394294 0.4209449
## Donor4983_10A_CD8Tcell#3 -4.677772 1.683076 -0.5080028 -0.01157532 0.5635535
## Donor4983_10A_CD8Tcell#4 -4.631163 1.706387 -0.4764640 -0.02528689 0.4869747
## Donor4983_10A_CD8Tcell#5 -4.643288 1.659233 -0.5008208 -0.17292483 0.3627571
## Donor4983_10A_CD8Tcell#6 -4.614042 1.690643 -0.3981789 -0.01228556 0.6056827
```

Example 43 (r):
```r
head(bulkPro$simulatedReducedDims[,1:5])
##                               LSI1     LSI2       LSI3        LSI4      LSI5
## Donor4983_10A_CD8Tcell#1 -4.625283 1.686137 -0.5859489 -0.16511159 0.5173089
## Donor4983_10A_CD8Tcell#2 -4.655096 1.604512 -0.3136310 -0.22394294 0.4209449
## Donor4983_10A_CD8Tcell#3 -4.677772 1.683076 -0.5080028 -0.01157532 0.5635535
## Donor4983_10A_CD8Tcell#4 -4.631163 1.706387 -0.4764640 -0.02528689 0.4869747
## Donor4983_10A_CD8Tcell#5 -4.643288 1.659233 -0.5008208 -0.17292483 0.3627571
## Donor4983_10A_CD8Tcell#6 -4.614042 1.690643 -0.3981789 -0.01228556 0.6056827
```

Example 44 (unknown):
```unknown
projectBulkATAC()
```

Example 45 (unknown):
```unknown
projectBulkATAC()
```

Example 46 (unknown):
```unknown
#concatenate single-cell and pseudocell embedding positions
pro_df <- rbind(bulkPro$singleCellUMAP, bulkPro$simulatedBulkUMAP)

#create a color palette and force the scATAC cells to be grey to enable visualization of the project bulk ATAC data
pal <- paletteDiscrete(values = unique(as.character(pro_df$Type)), set = "stallion")
pal["scATAC"] <- "#BABABA"

#plot using ggPoint
ggPoint(x = pro_df$UMAP1,
        y = pro_df$UMAP2,
        discrete = TRUE,
        color = as.character(pro_df$Type),
        pal = pal,
        xlabel = "UMAP Dimension 1",
        ylabel = "UMAP Dimension 2",
        title = "Heme Bulk ATAC-seq Projection")
```

Example 47 (r):
```r
#concatenate single-cell and pseudocell embedding positions
pro_df <- rbind(bulkPro$singleCellUMAP, bulkPro$simulatedBulkUMAP)

#create a color palette and force the scATAC cells to be grey to enable visualization of the project bulk ATAC data
pal <- paletteDiscrete(values = unique(as.character(pro_df$Type)), set = "stallion")
pal["scATAC"] <- "#BABABA"

#plot using ggPoint
ggPoint(x = pro_df$UMAP1,
        y = pro_df$UMAP2,
        discrete = TRUE,
        color = as.character(pro_df$Type),
        pal = pal,
        xlabel = "UMAP Dimension 1",
        ylabel = "UMAP Dimension 2",
        title = "Heme Bulk ATAC-seq Projection")
```

Example 48 (r):
```r
#concatenate single-cell and pseudocell embedding positions
pro_df <- rbind(bulkPro$singleCellUMAP, bulkPro$simulatedBulkUMAP)

#create a color palette and force the scATAC cells to be grey to enable visualization of the project bulk ATAC data
pal <- paletteDiscrete(values = unique(as.character(pro_df$Type)), set = "stallion")
pal["scATAC"] <- "#BABABA"

#plot using ggPoint
ggPoint(x = pro_df$UMAP1,
        y = pro_df$UMAP2,
        discrete = TRUE,
        color = as.character(pro_df$Type),
        pal = pal,
        xlabel = "UMAP Dimension 1",
        ylabel = "UMAP Dimension 2",
        title = "Heme Bulk ATAC-seq Projection")
```

Example 49 (unknown):
```unknown
ArchRProject
```

---

## Add Gene Expression Matrix to ArrowFiles or an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addGeneExpressionMatrix.html

**Contents:**
- Add Gene Expression Matrix to ArrowFiles or an ArchRProject
- Arguments

This function, for each sample, will add gene expression values from a paired scATAC-seq + scRNA-seq multi modal assay to the ArrowFiles or ArchRProject.

An ArchRProject object or character vector of ArrowFiles.

A a scRNA-seq SummarizedExperiment (cell x gene) to be integrated with the scATAC-seq data. Cell names from this object much match those of the cell names in the ArrowFiles/ArchRProject. We will add support shortly for Seurat Objects (see Seurat::as.SingleCellExperiment). The provided values MUST be in counts (integer), not log transformed.

A GRanges object of the chromosome lengths. See getChromSizes for more info.

A character vector containing the seqnames of the chromosomes that should be excluded from this analysis.

Each column in the calculated gene score matrix will be normalized to a column sum designated by scaleTo.

A boolean describing whether to print to console messages of progress.

The number of threads to be used for parallel computing.

A list of parameters to be passed for biocparallel/batchtools parallel computing.

A boolean value indicating whether every cell in input must be represented in seRNA. If set to FALSE, and this GeneExpressionMatrix is used for certain downstream analyses such as addIterativeLSI(), then errors may occur because not all cells will have relevant information.

A boolean value indicating whether to force the matrix indicated by matrixName to be overwritten if it already exist in the given input.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addGeneExpressionMatrix.Rd
```

Example 2 (unknown):
```unknown
addGeneExpressionMatrix(
  input = NULL,
  seRNA = NULL,
  chromSizes = getChromSizes(input),
  excludeChr = c("chrM", "chrY"),
  scaleTo = 10000,
  verbose = TRUE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  strictMatch = FALSE,
  force = TRUE,
  logFile = createLogFile("addGeneExpressionMatrix")
)
```

Example 3 (r):
```r
addGeneExpressionMatrix(
  input = NULL,
  seRNA = NULL,
  chromSizes = getChromSizes(input),
  excludeChr = c("chrM", "chrY"),
  scaleTo = 10000,
  verbose = TRUE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  strictMatch = FALSE,
  force = TRUE,
  logFile = createLogFile("addGeneExpressionMatrix")
)
```

Example 4 (r):
```r
addGeneExpressionMatrix(
  input = NULL,
  seRNA = NULL,
  chromSizes = getChromSizes(input),
  excludeChr = c("chrM", "chrY"),
  scaleTo = 10000,
  verbose = TRUE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  strictMatch = FALSE,
  force = TRUE,
  logFile = createLogFile("addGeneExpressionMatrix")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
SummarizedExperiment
```

Example 7 (unknown):
```unknown
Seurat::as.SingleCellExperiment
```

Example 8 (unknown):
```unknown
getChromSizes
```

Example 9 (unknown):
```unknown
GeneExpressionMatrix
```

Example 10 (unknown):
```unknown
addIterativeLSI()
```

---

## Add a Slingshot Trajectories to an ArchR Project

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addSlingShotTrajectories.html

**Contents:**
- Add a Slingshot Trajectories to an ArchR Project
- Arguments
- Examples

This function will fit a supervised trajectory in a lower dimensional space that can then be used for downstream analyses.

An ArchRProject object.

A string indicating the name of the fitted trajectory to be added in cellColData.

A character vector that is used to select a subset of groups by name from the designated groupBy column in cellColData. This limits the groups used to identify trajectories.

The principal group which represents the group that will be the starting point for all trajectories.

A string indicating the column name from cellColData that contains the cell group definitions used in useGroups to constrain trajectory analysis.

A string indicating the name of the embedding object from the ArchRProject that should be used for trajectory analysis.

A string indicating the name of the reducedDims object from the ArchRProject that should be used for trajectory analysis. embedding must equal NULL to use.

A boolean value indicating whether to force the trajactory indicated by name to be overwritten if it already exists in the given ArchRProject.

A number to be used as the seed for random number generation for trajectory creation.

**Examples:**

Example 1 (unknown):
```unknown
addSlingShotTrajectories.Rd
```

Example 2 (unknown):
```unknown
addSlingShotTrajectories(
  ArchRProj = NULL,
  name = "SlingShot",
  useGroups = NULL,
  principalGroup = NULL,
  groupBy = NULL,
  embedding = NULL,
  reducedDims = NULL,
  force = FALSE,
  seed = 1
)
```

Example 3 (r):
```r
addSlingShotTrajectories(
  ArchRProj = NULL,
  name = "SlingShot",
  useGroups = NULL,
  principalGroup = NULL,
  groupBy = NULL,
  embedding = NULL,
  reducedDims = NULL,
  force = FALSE,
  seed = 1
)
```

Example 4 (r):
```r
addSlingShotTrajectories(
  ArchRProj = NULL,
  name = "SlingShot",
  useGroups = NULL,
  principalGroup = NULL,
  groupBy = NULL,
  embedding = NULL,
  reducedDims = NULL,
  force = FALSE,
  seed = 1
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
cellColData
```

Example 8 (unknown):
```unknown
cellColData
```

Example 9 (unknown):
```unknown
ArchRProject
```

Example 10 (unknown):
```unknown
reducedDims
```

Example 11 (unknown):
```unknown
ArchRProject
```

Example 12 (unknown):
```unknown
ArchRProject
```

Example 13 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

#Add SlingShot Trajectory
proj <- addSlingShotTrajectories(
  ArchRProj = proj,
  name = "Trajectory_SlingShot", 
  useGroups = c("C1", "C2", "C3"), 
  principalGroup = "C1", 
  groupBy = "Clusters", 
  embedding = "UMAP"
)
```

Example 14 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Add SlingShot Trajectory
proj <- addSlingShotTrajectories(
  ArchRProj = proj,
  name = "Trajectory_SlingShot", 
  useGroups = c("C1", "C2", "C3"), 
  principalGroup = "C1", 
  groupBy = "Clusters", 
  embedding = "UMAP"
)
```

Example 15 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Add SlingShot Trajectory
proj <- addSlingShotTrajectories(
  ArchRProj = proj,
  name = "Trajectory_SlingShot", 
  useGroups = c("C1", "C2", "C3"), 
  principalGroup = "C1", 
  groupBy = "Clusters", 
  embedding = "UMAP"
)
```

---

## Subset cells in an ArchRProject.

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_subsetCells.html

**Contents:**
- Subset cells in an ArchRProject.
- Arguments
- Examples

This function returns an ArchRProject object that contains a specified subset of cells.

An ArchRProject object.

A character vector of cellNames that will be subsetted of the current ArchRProject.

**Examples:**

Example 1 (unknown):
```unknown
subsetCells.Rd
```

Example 2 (unknown):
```unknown
subsetCells(ArchRProj = NULL, cellNames = NULL)
```

Example 3 (r):
```r
subsetCells(ArchRProj = NULL, cellNames = NULL)
```

Example 4 (r):
```r
subsetCells(ArchRProj = NULL, cellNames = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Peak Annotations
proj <- subsetCells(proj, getCellNames(proj)[1:50])
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Peak Annotations
proj <- subsetCells(proj, getCellNames(proj)[1:50])
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Peak Annotations
proj <- subsetCells(proj, getCellNames(proj)[1:50])
```

---

## Recover ArchRProject if broken sampleColData/cellColData

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_recoverArchRProject.html

**Contents:**
- Recover ArchRProject if broken sampleColData/cellColData
- Arguments
- Examples

This function will recover an ArchRProject if it has broken sampleColData or cellColData due to different versions of bioconductor s4vectors.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
recoverArchRProject.Rd
```

Example 2 (unknown):
```unknown
recoverArchRProject(ArchRProj)
```

Example 3 (r):
```r
recoverArchRProject(ArchRProj)
```

Example 4 (r):
```r
recoverArchRProject(ArchRProj)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test Project
proj <- getTestProject()

# Try to Recover ArchR Project
proj <- recoverArchRProject(proj)
```

Example 7 (r):
```r
# Get Test Project
proj <- getTestProject()

# Try to Recover ArchR Project
proj <- recoverArchRProject(proj)
```

Example 8 (r):
```r
# Get Test Project
proj <- getTestProject()

# Try to Recover ArchR Project
proj <- recoverArchRProject(proj)
```

---

## Get cellNames from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getCellNames.html

**Contents:**
- Get cellNames from an ArchRProject
- Arguments
- Examples

This function gets the cellNames from a given ArchRProject object.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getCellNames.Rd
```

Example 2 (unknown):
```unknown
getCellNames(ArchRProj = NULL)
```

Example 3 (r):
```r
getCellNames(ArchRProj = NULL)
```

Example 4 (r):
```r
getCellNames(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Cell Names
getCellNames(proj)
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Cell Names
getCellNames(proj)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Cell Names
getCellNames(proj)
```

---

## Save ArchRProject for Later Usage

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_saveArchRProject.html

**Contents:**
- Save ArchRProject for Later Usage
- Arguments
- Examples

This function will organize arrows and project output into a directory and save the ArchRProject for later usage.

An ArchRProject object.

A directory path to save all ArchR output and ArchRProject to. Default is outputDirectory of the ArchRProject.

When writing to outputDirectory, overwrite existing files with new files.

A boolean indicating whether to drop cells that are not in ArchRProject from corresponding Arrow Files.

The path to a file to be used for logging ArchR output.

The number of threads to use for parallel execution.

**Examples:**

Example 1 (unknown):
```unknown
saveArchRProject.Rd
```

Example 2 (unknown):
```unknown
saveArchRProject(
  ArchRProj = NULL,
  outputDirectory = getOutputDirectory(ArchRProj),
  overwrite = TRUE,
  load = TRUE,
  dropCells = FALSE,
  logFile = createLogFile("saveArchRProject"),
  threads = getArchRThreads()
)
```

Example 3 (r):
```r
saveArchRProject(
  ArchRProj = NULL,
  outputDirectory = getOutputDirectory(ArchRProj),
  overwrite = TRUE,
  load = TRUE,
  dropCells = FALSE,
  logFile = createLogFile("saveArchRProject"),
  threads = getArchRThreads()
)
```

Example 4 (r):
```r
saveArchRProject(
  ArchRProj = NULL,
  outputDirectory = getOutputDirectory(ArchRProj),
  overwrite = TRUE,
  load = TRUE,
  dropCells = FALSE,
  logFile = createLogFile("saveArchRProject"),
  threads = getArchRThreads()
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
ArchRProject
```

Example 9 (unknown):
```unknown
# Get Small Test Project
proj <- getTestProject()

# Save
saveArchRProject(proj)
```

Example 10 (r):
```r
# Get Small Test Project
proj <- getTestProject()

# Save
saveArchRProject(proj)
```

Example 11 (r):
```r
# Get Small Test Project
proj <- getTestProject()

# Save
saveArchRProject(proj)
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_creating-an-archrproject-1.html

**Contents:**
- 5.1 Creating An ArchRProject

First, we must create our ArchRProject by providing a list of Arrow files and a few other parameters. The outputDirectory here describes where all downstream analyses and plots will be saved. ArchR will automatically associate the previously provided geneAnnotation and genomeAnnotation with the new ArchRProject. These were stored when we ran addArchRGenome("hg19") in a previous chapter. Importantly, multiple ArchRProject objects cannot be combined later so any samples that you want to analyze must be included as Arrow files at this project creation step. You’ll note that we set the parameter copyArrows = TRUE which is recommended because we will modify the Arrow files in downstream operations and this preserves an original copy of the Arrow files for future usage as necessary.

We call this ArchRProject “projHeme1” because it is the first iteration of our hematopoiesis project. Throughout this walkthrough we will modify and update this ArchRProject and keep track of which version of the project we are using by iterating the project number (i.e. “projHeme2”).

We can examine the contents of our ArchRProject:

We can see from the above that our ArchRProject has been initialized with a few important attributes:

We can check how much memory is used to store the ArchRProject in memory within R:

We can also ask which data matrices are available within the ArchRProject which will be useful downstream once we start adding to this project:

Taking a closer look at cellColData, we can see all of the metadata that is stored here. As the name suggests, this is metadata that applies to each individual cell.

You’ll notice that many of these columns correspond to per-cell quality control information that was calculated during Arrow file creation. These columns are:

Throughout the tutorial, other data will get added to cellColData, for example the number of ReadsInPeaks or FRiP when we add a peak set to the project.

**Examples:**

Example 1 (unknown):
```unknown
ArchRProject
```

Example 2 (unknown):
```unknown
outputDirectory
```

Example 3 (unknown):
```unknown
geneAnnotation
```

Example 4 (unknown):
```unknown
genomeAnnotation
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
addArchRGenome("hg19")
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
copyArrows = TRUE
```

Example 9 (python):
```python
projHeme1 <- ArchRProject(
  ArrowFiles = ArrowFiles, 
  outputDirectory = "HemeTutorial",
  copyArrows = TRUE
)
## Using GeneAnnotation set by addArchRGenome(Hg19)!
## Using GeneAnnotation set by addArchRGenome(Hg19)!
## Validating Arrows...
## Getting SampleNames...
## 
## Copying ArrowFiles to Ouptut Directory! If you want to save disk space set copyArrows = FALSE
## 1 2 3 
## Getting Cell Metadata...
## 
## Merging Cell Metadata...
## Initializing ArchRProject...
## 
##                                                    / |
##                                                  /    \
##             .                                  /      |.
##             \\\                              /        |.
##               \\\                          /           `|.
##                 \\\                      /              |.
##                   \                    /                |\
##                   \\#####\           /                  ||
##                 ==###########>      /                   ||
##                  \\##==......\    /                     ||
##             ______ =       =|__ /__                     ||      \\\
##         ,--' ,----`-,__ ___/'  --,-`-===================##========>
##        \               '        ##_______ _____ ,--,__,=##,__   ///
##         ,    __==    ___,-,__,--'#'  ==='      `-'    | ##,-/
##         -,____,---'       \\####\\________________,--\\_##,/
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
##
```

Example 10 (r):
```r
projHeme1 <- ArchRProject(
  ArrowFiles = ArrowFiles, 
  outputDirectory = "HemeTutorial",
  copyArrows = TRUE
)
## Using GeneAnnotation set by addArchRGenome(Hg19)!
## Using GeneAnnotation set by addArchRGenome(Hg19)!
## Validating Arrows...
## Getting SampleNames...
## 
## Copying ArrowFiles to Ouptut Directory! If you want to save disk space set copyArrows = FALSE
## 1 2 3 
## Getting Cell Metadata...
## 
## Merging Cell Metadata...
## Initializing ArchRProject...
## 
##                                                    / |
##                                                  /    \
##             .                                  /      |.
##             \\\                              /        |.
##               \\\                          /           `|.
##                 \\\                      /              |.
##                   \                    /                |\
##                   \\#####\           /                  ||
##                 ==###########>      /                   ||
##                  \\##==......\    /                     ||
##             ______ =       =|__ /__                     ||      \\\
##         ,--' ,----`-,__ ___/'  --,-`-===================##========>
##        \               '        ##_______ _____ ,--,__,=##,__   ///
##         ,    __==    ___,-,__,--'#'  ==='      `-'    | ##,-/
##         -,____,---'       \\####\\________________,--\\_##,/
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
##
```

Example 11 (r):
```r
projHeme1 <- ArchRProject(
  ArrowFiles = ArrowFiles, 
  outputDirectory = "HemeTutorial",
  copyArrows = TRUE
)
## Using GeneAnnotation set by addArchRGenome(Hg19)!
## Using GeneAnnotation set by addArchRGenome(Hg19)!
## Validating Arrows...
## Getting SampleNames...
## 
## Copying ArrowFiles to Ouptut Directory! If you want to save disk space set copyArrows = FALSE
## 1 2 3 
## Getting Cell Metadata...
## 
## Merging Cell Metadata...
## Initializing ArchRProject...
## 
##                                                    / |
##                                                  /    \
##             .                                  /      |.
##             \\\                              /        |.
##               \\\                          /           `|.
##                 \\\                      /              |.
##                   \                    /                |\
##                   \\#####\           /                  ||
##                 ==###########>      /                   ||
##                  \\##==......\    /                     ||
##             ______ =       =|__ /__                     ||      \\\
##         ,--' ,----`-,__ ___/'  --,-`-===================##========>
##        \               '        ##_______ _____ ,--,__,=##,__   ///
##         ,    __==    ___,-,__,--'#'  ==='      `-'    | ##,-/
##         -,____,---'       \\####\\________________,--\\_##,/
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
##
```

Example 12 (unknown):
```unknown
ArchRProject
```

Example 13 (unknown):
```unknown
ArchRProject
```

Example 14 (unknown):
```unknown
ArchRProject
```

Example 15 (unknown):
```unknown
projHeme1
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 10660
## medianTSS(1): 16.815
## medianFrags(1): 3049.5
```

Example 16 (r):
```r
projHeme1
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 10660
## medianTSS(1): 16.815
## medianFrags(1): 3049.5
```

Example 17 (r):
```r
projHeme1
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 10660
## medianTSS(1): 16.815
## medianFrags(1): 3049.5
```

Example 18 (unknown):
```unknown
ArchRProject
```

Example 19 (unknown):
```unknown
outputDirectory
```

Example 20 (unknown):
```unknown
sampleNames
```

Example 21 (unknown):
```unknown
sampleColData
```

Example 22 (unknown):
```unknown
cellColData
```

Example 23 (unknown):
```unknown
addDoubletScores()
```

Example 24 (unknown):
```unknown
cellColData
```

Example 25 (unknown):
```unknown
ArchRProject
```

Example 26 (unknown):
```unknown
paste0("Memory Size = ", round(object.size(projHeme1) / 10^6, 3), " MB")
## [1] "Memory Size = 37.477 MB"
```

Example 27 (r):
```r
paste0("Memory Size = ", round(object.size(projHeme1) / 10^6, 3), " MB")
## [1] "Memory Size = 37.477 MB"
```

Example 28 (r):
```r
paste0("Memory Size = ", round(object.size(projHeme1) / 10^6, 3), " MB")
## [1] "Memory Size = 37.477 MB"
```

Example 29 (unknown):
```unknown
ArchRProject
```

Example 30 (unknown):
```unknown
getAvailableMatrices(projHeme1)
## [1] "GeneScoreMatrix" "TileMatrix"
```

Example 31 (r):
```r
getAvailableMatrices(projHeme1)
## [1] "GeneScoreMatrix" "TileMatrix"
```

Example 32 (r):
```r
getAvailableMatrices(projHeme1)
## [1] "GeneScoreMatrix" "TileMatrix"
```

Example 33 (unknown):
```unknown
cellColData
```

Example 34 (unknown):
```unknown
head(projHeme1@cellColData)
## DataFrame with 6 rows and 15 columns
##                                           Sample TSSEnrichment ReadsInTSS
##                                            <Rle>       <array>    <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1 scATAC_BMMC_R1         7.204       1146
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1 scATAC_BMMC_R1         7.949        831
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1 scATAC_BMMC_R1         4.447        384
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1 scATAC_BMMC_R1         6.941        659
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 scATAC_BMMC_R1         4.771        412
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1 scATAC_BMMC_R1         9.185       1104
##                                   ReadsInPromoter ReadsInBlacklist
##                                           <array>          <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1            4306              611
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1            3542              502
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1            1686              311
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1            2811              475
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1            2108              331
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1            4457              341
##                                        PromoterRatio  PassQC  NucleosomeRatio
##                                              <array> <array>          <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1 0.0822100882049716       1 3.22675919948354
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1 0.0857710189848896       1 1.23149248892251
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1  0.044391785150079       1 3.69933184855234
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1 0.0768200699606471       1 4.27870744373918
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 0.0603734677511742       1 4.03838383838384
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1  0.130253083172599       1 2.58453802639849
##                                   nMultiFrags nMonoFrags  nFrags nDiFrags
##                                       <array>    <array> <array>  <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1        3801       6196   26189    16192
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1        3448       9253   20648     7947
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1        3119       4041   18990    11830
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1        3853       3466   18296    10977
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1        3564       3465   17458    10429
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1        3605       4773   17109     8731
##                                       DoubletScore DoubletEnrichment
##                                            <array>           <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1                0              1.55
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1 91.1760813271055              5.75
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1                0               1.3
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1  70.630505425003              5.05
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 163.664669675752               7.9
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1 120.537764456854              6.65
##                                        BlacklistRatio
##                                               <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1  0.0116652029478025
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1  0.0121561410306083
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1 0.00818852027382833
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1  0.0129809794490599
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 0.00947989460419292
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1 0.00996551522590449
```

Example 35 (r):
```r
head(projHeme1@cellColData)
## DataFrame with 6 rows and 15 columns
##                                           Sample TSSEnrichment ReadsInTSS
##                                            <Rle>       <array>    <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1 scATAC_BMMC_R1         7.204       1146
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1 scATAC_BMMC_R1         7.949        831
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1 scATAC_BMMC_R1         4.447        384
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1 scATAC_BMMC_R1         6.941        659
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 scATAC_BMMC_R1         4.771        412
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1 scATAC_BMMC_R1         9.185       1104
##                                   ReadsInPromoter ReadsInBlacklist
##                                           <array>          <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1            4306              611
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1            3542              502
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1            1686              311
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1            2811              475
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1            2108              331
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1            4457              341
##                                        PromoterRatio  PassQC  NucleosomeRatio
##                                              <array> <array>          <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1 0.0822100882049716       1 3.22675919948354
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1 0.0857710189848896       1 1.23149248892251
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1  0.044391785150079       1 3.69933184855234
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1 0.0768200699606471       1 4.27870744373918
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 0.0603734677511742       1 4.03838383838384
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1  0.130253083172599       1 2.58453802639849
##                                   nMultiFrags nMonoFrags  nFrags nDiFrags
##                                       <array>    <array> <array>  <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1        3801       6196   26189    16192
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1        3448       9253   20648     7947
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1        3119       4041   18990    11830
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1        3853       3466   18296    10977
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1        3564       3465   17458    10429
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1        3605       4773   17109     8731
##                                       DoubletScore DoubletEnrichment
##                                            <array>           <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1                0              1.55
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1 91.1760813271055              5.75
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1                0               1.3
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1  70.630505425003              5.05
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 163.664669675752               7.9
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1 120.537764456854              6.65
##                                        BlacklistRatio
##                                               <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1  0.0116652029478025
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1  0.0121561410306083
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1 0.00818852027382833
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1  0.0129809794490599
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 0.00947989460419292
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1 0.00996551522590449
```

Example 36 (r):
```r
head(projHeme1@cellColData)
## DataFrame with 6 rows and 15 columns
##                                           Sample TSSEnrichment ReadsInTSS
##                                            <Rle>       <array>    <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1 scATAC_BMMC_R1         7.204       1146
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1 scATAC_BMMC_R1         7.949        831
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1 scATAC_BMMC_R1         4.447        384
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1 scATAC_BMMC_R1         6.941        659
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 scATAC_BMMC_R1         4.771        412
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1 scATAC_BMMC_R1         9.185       1104
##                                   ReadsInPromoter ReadsInBlacklist
##                                           <array>          <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1            4306              611
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1            3542              502
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1            1686              311
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1            2811              475
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1            2108              331
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1            4457              341
##                                        PromoterRatio  PassQC  NucleosomeRatio
##                                              <array> <array>          <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1 0.0822100882049716       1 3.22675919948354
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1 0.0857710189848896       1 1.23149248892251
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1  0.044391785150079       1 3.69933184855234
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1 0.0768200699606471       1 4.27870744373918
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 0.0603734677511742       1 4.03838383838384
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1  0.130253083172599       1 2.58453802639849
##                                   nMultiFrags nMonoFrags  nFrags nDiFrags
##                                       <array>    <array> <array>  <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1        3801       6196   26189    16192
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1        3448       9253   20648     7947
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1        3119       4041   18990    11830
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1        3853       3466   18296    10977
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1        3564       3465   17458    10429
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1        3605       4773   17109     8731
##                                       DoubletScore DoubletEnrichment
##                                            <array>           <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1                0              1.55
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1 91.1760813271055              5.75
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1                0               1.3
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1  70.630505425003              5.05
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 163.664669675752               7.9
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1 120.537764456854              6.65
##                                        BlacklistRatio
##                                               <array>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1  0.0116652029478025
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1  0.0121561410306083
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1 0.00818852027382833
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1  0.0129809794490599
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1 0.00947989460419292
## scATAC_BMMC_R1#AGTTACGAGAACGTCG-1 0.00996551522590449
```

Example 37 (unknown):
```unknown
(nDiFrags + nMultiFrags) / nMonoFrags)
```

Example 38 (unknown):
```unknown
2 * nucLength
```

Example 39 (unknown):
```unknown
3 * nucLength
```

Example 40 (unknown):
```unknown
2 * nucLength
```

Example 41 (unknown):
```unknown
3*nucLength
```

Example 42 (unknown):
```unknown
cellColData
```

---

## Get Variable Deviations across cells in ArchRProject.

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getVarDeviations.html

**Contents:**
- Get Variable Deviations across cells in ArchRProject.
- Arguments
- Examples

This function will rank the variability of the deviations computed by ArchR and label the top variable annotations.

An ArchRProject object.

The name of the DeviationsMatrix object stored in the ArchRProject. See addDeviationsMatrix().

A boolean value indicating whether the ranked variability should be plotted for each peakAnnotation in DeviationsMatrix.

The number of annotations to label with ggrepel.

**Examples:**

Example 1 (unknown):
```unknown
getVarDeviations.Rd
```

Example 2 (unknown):
```unknown
getVarDeviations(ArchRProj = NULL, name = "MotifMatrix", plot = TRUE, n = 25)
```

Example 3 (r):
```r
getVarDeviations(ArchRProj = NULL, name = "MotifMatrix", plot = TRUE, n = 25)
```

Example 4 (r):
```r
getVarDeviations(ArchRProj = NULL, name = "MotifMatrix", plot = TRUE, n = 25)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
DeviationsMatrix
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
addDeviationsMatrix()
```

Example 9 (unknown):
```unknown
DeviationsMatrix
```

Example 10 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Variable Motif Deviations
varDev <- getVarDeviations(proj)
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Variable Motif Deviations
varDev <- getVarDeviations(proj)
```

Example 12 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Variable Motif Deviations
varDev <- getVarDeviations(proj)
```

---

## Get geneAnnotation from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getGeneAnnotation.html

**Contents:**
- Get geneAnnotation from an ArchRProject
- Arguments
- Examples

This function gets the geneAnnotation from a given ArchRProject

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getGeneAnnotation.Rd
```

Example 2 (unknown):
```unknown
getGeneAnnotation(ArchRProj = NULL)
```

Example 3 (r):
```r
getGeneAnnotation(ArchRProj = NULL)
```

Example 4 (r):
```r
getGeneAnnotation(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Gene Annotation in ArchRProj
getGeneAnnotation(proj)

# Get Gene Annotation loaded globally
getGeneAnnotation()
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Gene Annotation in ArchRProj
getGeneAnnotation(proj)

# Get Gene Annotation loaded globally
getGeneAnnotation()
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Gene Annotation in ArchRProj
getGeneAnnotation(proj)

# Get Gene Annotation loaded globally
getGeneAnnotation()
```

---

## Add cluster information to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addClusters.html

**Contents:**
- Add cluster information to an ArchRProject
- Arguments
- Examples

This function will identify clusters from a reduced dimensions object in an ArchRProject or from a supplied reduced dimensions matrix.

Either (i) an ArchRProject object containing the dimensionality reduction matrix passed by reducedDims or (ii) a dimensionality reduction matrix. This object will be used for cluster identification.

The name of the reducedDims object (i.e. "IterativeLSI") to retrieve from the designated ArchRProject. Not required if input is a matrix.

The column name of the cluster label column to be added to cellColData if input is an ArchRProject object.

An integer specifying the number of cells to subsample and perform clustering on. The remaining cells that were not subsampled will be assigned to the cluster of the nearest subsampled cell. This enables a decrease in run time but can sacrifice granularity of clusters.

A number to be used as the seed for random number generation required in cluster determination. It is recommended to keep track of the seed used so that you can reproduce results downstream.

A string indicating the clustering method to be used. Supported methods are "Seurat" and "Scran".

A vector containing the dimensions from the reducedDims object to use in clustering.

A boolean value that indicates whether to z-score the reduced dimensions for each cell. This is useful for minimizing the contribution of strong biases (dominating early PCs) and lowly abundant populations. However, this may lead to stronger sample-specific biases since it is over-weighting latent PCs. If set to NULL this will scale the dimensions based on the value of scaleDims when the reducedDims were originally created during dimensionality reduction. This idea was introduced by Timothy Stuart.

A numeric cutoff for the correlation of each dimension to the sequencing depth. If the dimension has a correlation to sequencing depth that is greater than the corCutOff, it will be excluded from analysis.

The number of nearest neighbors to be used during clustering for assignment of outliers (clusters with less than nOutlier cells).

The minimum number of cells required for a group of cells to be called as a cluster. If a group of cells does not reach this threshold, then the cells will be considered outliers and assigned to nearby clusters.

The maximum number of clusters to be called. If the number exceeds this the clusters are merged unbiasedly using hclust and cutree. This is useful for contraining the cluster calls to be reasonable if they are converging on large numbers. Useful in iterativeLSI as well for initial iteration. Default is set to 25.

A boolean value that indicates whether or not to test clusters for bias.

A boolean value indicates whether or not to filter clusters that are identified as biased.

A numeric value between 0 and 1 indicating that clusters that are smaller than the specified proportion of total cells are to be checked for bias. This should be set close to 0. We recommend a default of 0.01 which specifies clusters below 1 percent of the total cells.

The name of a column in cellColData that contains the numeric values used for testing bias enrichment.

A set of numeric values used for testing bias enrichment if input is not an ArchRProject.

A vector of two numeric values, each between 0 and 1, that describes the lower and upper quantiles of the bias values to use for computing bias enrichment statistics.

A numeric value that specifies the minimum enrichment of biased cells over the median of the permuted background sets.

A numeric value between 0 and 1 that specifies the minimum proportion of biased cells in a cluster required to determine that the cluster is biased during testing for bias-enriched clusters.

A numeric value between 0 and 1 that specifies the p-value to use when testing for bias-enriched clusters.

An integer specifying the number of permutations to perform for testing bias-enriched clusters.

A character string to be added before each cluster identity. For example, if "Cluster" then cluster results will be "Cluster1", "Cluster2" etc.

A character string that will be passed as the method parameter of Seurat::FindClusters().

An ArchRProject object containing the dimensionality reduction matrix passed by reducedDims. This argument can also be supplied as input.

A boolean value indicating whether to use verbose output during execution of this function. Can be set to FALSE for a cleaner output.

A timestamp that is typically passed internally from another function (for ex. "IterativeLSI") to measure how long the clustering analysis has been running relative to the start time when this process was initiated in another function. This argument is rarely manually specified.

A boolean value that indicates whether or not to overwrite data in a given column when the value passed to name already exists as a column name in cellColData.

The path to a file to be used for logging ArchR output.

Additional arguments to be provided to Seurat::FindClusters() or scran::buildSNNGraph() (for example, knn = 50, jaccard = TRUE). Note that to pass values to the method parameter of Seurat::FindClusters() you should use the FCmethod parameter in addClusters() because addClusters() already has a method parameter.

**Examples:**

Example 1 (unknown):
```unknown
addClusters.Rd
```

Example 2 (unknown):
```unknown
addClusters(
  input = NULL,
  reducedDims = "IterativeLSI",
  name = "Clusters",
  sampleCells = NULL,
  seed = 1,
  method = "Seurat",
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  knnAssign = 10,
  nOutlier = 5,
  maxClusters = 25,
  testBias = TRUE,
  filterBias = FALSE,
  biasClusters = 0.01,
  biasCol = "nFrags",
  biasVals = NULL,
  biasQuantiles = c(0.05, 0.95),
  biasEnrich = 10,
  biasProportion = 0.5,
  biasPval = 0.05,
  nPerm = 500,
  prefix = "C",
  FCmethod = NULL,
  ArchRProj = NULL,
  verbose = TRUE,
  tstart = NULL,
  force = FALSE,
  logFile = createLogFile("addClusters"),
  ...
)
```

Example 3 (r):
```r
addClusters(
  input = NULL,
  reducedDims = "IterativeLSI",
  name = "Clusters",
  sampleCells = NULL,
  seed = 1,
  method = "Seurat",
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  knnAssign = 10,
  nOutlier = 5,
  maxClusters = 25,
  testBias = TRUE,
  filterBias = FALSE,
  biasClusters = 0.01,
  biasCol = "nFrags",
  biasVals = NULL,
  biasQuantiles = c(0.05, 0.95),
  biasEnrich = 10,
  biasProportion = 0.5,
  biasPval = 0.05,
  nPerm = 500,
  prefix = "C",
  FCmethod = NULL,
  ArchRProj = NULL,
  verbose = TRUE,
  tstart = NULL,
  force = FALSE,
  logFile = createLogFile("addClusters"),
  ...
)
```

Example 4 (r):
```r
addClusters(
  input = NULL,
  reducedDims = "IterativeLSI",
  name = "Clusters",
  sampleCells = NULL,
  seed = 1,
  method = "Seurat",
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  knnAssign = 10,
  nOutlier = 5,
  maxClusters = 25,
  testBias = TRUE,
  filterBias = FALSE,
  biasClusters = 0.01,
  biasCol = "nFrags",
  biasVals = NULL,
  biasQuantiles = c(0.05, 0.95),
  biasEnrich = 10,
  biasProportion = 0.5,
  biasPval = 0.05,
  nPerm = 500,
  prefix = "C",
  FCmethod = NULL,
  ArchRProj = NULL,
  verbose = TRUE,
  tstart = NULL,
  force = FALSE,
  logFile = createLogFile("addClusters"),
  ...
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
reducedDims
```

Example 8 (unknown):
```unknown
ArchRProject
```

Example 9 (unknown):
```unknown
cellColData
```

Example 10 (unknown):
```unknown
ArchRProject
```

Example 11 (unknown):
```unknown
reducedDims
```

Example 12 (unknown):
```unknown
reducedDims
```

Example 13 (unknown):
```unknown
cellColData
```

Example 14 (unknown):
```unknown
ArchRProject
```

Example 15 (unknown):
```unknown
Seurat::FindClusters()
```

Example 16 (unknown):
```unknown
ArchRProject
```

Example 17 (unknown):
```unknown
reducedDims
```

Example 18 (unknown):
```unknown
cellColData
```

Example 19 (unknown):
```unknown
Seurat::FindClusters()
```

Example 20 (unknown):
```unknown
scran::buildSNNGraph()
```

Example 21 (unknown):
```unknown
Seurat::FindClusters()
```

Example 22 (unknown):
```unknown
addClusters()
```

Example 23 (unknown):
```unknown
addClusters()
```

Example 24 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Peak Annotations
proj <- addClusters(proj, force = TRUE)
```

Example 25 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Peak Annotations
proj <- addClusters(proj, force = TRUE)
```

Example 26 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Peak Annotations
proj <- addClusters(proj, force = TRUE)
```

---

## Add a GeneIntegrationMatrix to ArrowFiles or an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addGeneIntegrationMatrix.html

**Contents:**
- Add a GeneIntegrationMatrix to ArrowFiles or an ArchRProject
- Arguments
- Examples

This function, will integrate multiple subsets of scATAC cells with a scRNA experiment, compute matched scRNA profiles and then store this in each samples ArrowFile.

An ArchRProject object.

The name of a matrix in the ArchRProject containing gene scores to be used for RNA integration.

The name to use for the output matrix containing scRNA-seq integration to be stored in the ArchRProject.

The name of the reducedDims object (i.e. "IterativeLSI") to retrieve from the designated ArchRProject. This reducedDims will be used in weighting the transfer of data to scRNA to scATAC. See Seurat::TransferData for more info.

A SeuratObject or a scRNA-seq SummarizedExperiment (cell x gene) to be integrated with the scATAC-seq data.

A column name in cellColData of the ArchRProj that will be used to determine the subgroupings specified in groupList. This is used to constrain the integration to occur across biologically relevant groups.

A column name in either colData (if SummarizedExperiment) or metadata (if SeuratObject) of seRNA that will be used to determine the subgroupings specified in groupList. This is used to constrain the integration to occur across biologically relevant groups. Additionally this groupRNA is used for the nameGroup output of this function.

A list of cell groupings for both ATAC-seq and RNA-seq cells to be used for RNA-ATAC integration. This is used to constrain the integration to occur across biologically relevant groups. The format of this should be a list of groups with subgroups of ATAC and RNA specifying cells to integrate from both platforms. For example groupList <- list(groupA = list(ATAC = cellsATAC_A, RNA = cellsRNA_A), groupB = list(ATAC = cellsATAC_B, RNA = cellsRNA_B))

An integer describing the number of scATAC-seq cells to be used for integration. This number will be evenly sampled across the total number of cells in the ArchRProject.

An integer describing the number of scRNA-seq cells to be used for integration.

A data.frame of cell embeddings such as a UMAP for scATAC-seq cells to be used for density sampling. The data.frame object should have a row for each single cell described in row.names and 2 columns, one for each dimension of the embedding.

A data.frame of cell embeddings such as a UMAP for scRNA-seq cells to be used for density sampling. The data.frame object should have a row for each single cell described in row.names and 2 columns, one for each dimension of the embedding.

A vector containing the dimensions from the reducedDims object to use in clustering.

A boolean value that indicates whether to z-score the reduced dimensions for each cell. This is useful for minimizing the contribution of strong biases (dominating early PCs) and lowly abundant populations. However, this may lead to stronger sample-specific biases since it is over-weighting latent PCs. If set to NULL this will scale the dimensions based on the value of scaleDims when the reducedDims were originally created during dimensionality reduction. This idea was introduced by Timothy Stuart.

A numeric cutoff for the correlation of each dimension to the sequencing depth. If the dimension has a correlation to sequencing depth that is greater than the corCutOff, it will be excluded from analysis.

A boolean determining whether to plot a UMAP for each integration block.

The list of parameters to pass to the UMAP function if "plotUMAP = TRUE". See the function umap in the uwot package.

The number of variable genes determined by Seurat::FindVariableGenes() to use for integration.

A boolean value indicating whether to use imputation for creating the Gene Score Matrix prior to integration.

The Seurat reduction method to use for integrating modalities. See Seurat::FindTransferAnchors() for possible reduction methods.

A boolean value indicating whether to add the log2-normalized transcript counts from the integrated matched RNA to the Arrow files.

Each column in the integrated RNA matrix will be normalized to a column sum designated by scaleTo prior to adding to Arrow files.

If desired a character vector of gene names to use for integration instead of determined ones from Seurat::variableGenes.

A column name to add to cellColData for the predicted scRNA-seq cell in the specified ArchRProject. This is useful for identifying which cell was closest to the scATAC-seq cell.

A column name to add to cellColData for the predicted scRNA-seq group in the specified ArchRProject. See groupRNA for more details.

A column name to add to cellColData for the predicted scRNA-seq score in the specified ArchRProject. These scores represent the assignment accuracy of the group in the RNA cells. Lower scores represent ambiguous predictions and higher scores represent precise predictions.

Additional params to be passed to Seurat::TransferData.

The number of threads to be used for parallel computing.

A boolean value that determines whether standard output includes verbose sections.

A boolean value indicating whether to force the matrix indicated by matrixName to be overwritten if it already exists in the given input.

The path to a file to be used for logging ArchR output.

Additional params to be added to Seurat::FindTransferAnchors

**Examples:**

Example 1 (unknown):
```unknown
addGeneIntegrationMatrix.Rd
```

Example 2 (unknown):
```unknown
addGeneIntegrationMatrix(
  ArchRProj = NULL,
  useMatrix = "GeneScoreMatrix",
  matrixName = "GeneIntegrationMatrix",
  reducedDims = "IterativeLSI",
  seRNA = NULL,
  groupATAC = NULL,
  groupRNA = NULL,
  groupList = NULL,
  sampleCellsATAC = 10000,
  sampleCellsRNA = 10000,
  embeddingATAC = NULL,
  embeddingRNA = NULL,
  dimsToUse = 1:30,
  scaleDims = NULL,
  corCutOff = 0.75,
  plotUMAP = TRUE,
  UMAPParams = list(n_neighbors = 40, min_dist = 0.4, metric = "cosine", verbose = FALSE),
  nGenes = 2000,
  useImputation = TRUE,
  reduction = "cca",
  addToArrow = TRUE,
  scaleTo = 10000,
  genesUse = NULL,
  nameCell = "predictedCell",
  nameGroup = "predictedGroup",
  nameScore = "predictedScore",
  transferParams = list(),
  threads = getArchRThreads(),
  verbose = TRUE,
  force = FALSE,
  logFile = createLogFile("addGeneIntegrationMatrix"),
  ...
)
```

Example 3 (r):
```r
addGeneIntegrationMatrix(
  ArchRProj = NULL,
  useMatrix = "GeneScoreMatrix",
  matrixName = "GeneIntegrationMatrix",
  reducedDims = "IterativeLSI",
  seRNA = NULL,
  groupATAC = NULL,
  groupRNA = NULL,
  groupList = NULL,
  sampleCellsATAC = 10000,
  sampleCellsRNA = 10000,
  embeddingATAC = NULL,
  embeddingRNA = NULL,
  dimsToUse = 1:30,
  scaleDims = NULL,
  corCutOff = 0.75,
  plotUMAP = TRUE,
  UMAPParams = list(n_neighbors = 40, min_dist = 0.4, metric = "cosine", verbose = FALSE),
  nGenes = 2000,
  useImputation = TRUE,
  reduction = "cca",
  addToArrow = TRUE,
  scaleTo = 10000,
  genesUse = NULL,
  nameCell = "predictedCell",
  nameGroup = "predictedGroup",
  nameScore = "predictedScore",
  transferParams = list(),
  threads = getArchRThreads(),
  verbose = TRUE,
  force = FALSE,
  logFile = createLogFile("addGeneIntegrationMatrix"),
  ...
)
```

Example 4 (r):
```r
addGeneIntegrationMatrix(
  ArchRProj = NULL,
  useMatrix = "GeneScoreMatrix",
  matrixName = "GeneIntegrationMatrix",
  reducedDims = "IterativeLSI",
  seRNA = NULL,
  groupATAC = NULL,
  groupRNA = NULL,
  groupList = NULL,
  sampleCellsATAC = 10000,
  sampleCellsRNA = 10000,
  embeddingATAC = NULL,
  embeddingRNA = NULL,
  dimsToUse = 1:30,
  scaleDims = NULL,
  corCutOff = 0.75,
  plotUMAP = TRUE,
  UMAPParams = list(n_neighbors = 40, min_dist = 0.4, metric = "cosine", verbose = FALSE),
  nGenes = 2000,
  useImputation = TRUE,
  reduction = "cca",
  addToArrow = TRUE,
  scaleTo = 10000,
  genesUse = NULL,
  nameCell = "predictedCell",
  nameGroup = "predictedGroup",
  nameScore = "predictedScore",
  transferParams = list(),
  threads = getArchRThreads(),
  verbose = TRUE,
  force = FALSE,
  logFile = createLogFile("addGeneIntegrationMatrix"),
  ...
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
reducedDims
```

Example 9 (unknown):
```unknown
ArchRProject
```

Example 10 (unknown):
```unknown
reducedDims
```

Example 11 (unknown):
```unknown
Seurat::TransferData
```

Example 12 (unknown):
```unknown
SeuratObject
```

Example 13 (unknown):
```unknown
SummarizedExperiment
```

Example 14 (unknown):
```unknown
cellColData
```

Example 15 (unknown):
```unknown
SummarizedExperiment
```

Example 16 (unknown):
```unknown
SeuratObject
```

Example 17 (unknown):
```unknown
reducedDims
```

Example 18 (unknown):
```unknown
reducedDims
```

Example 19 (unknown):
```unknown
Seurat::FindVariableGenes()
```

Example 20 (unknown):
```unknown
Seurat::FindTransferAnchors()
```

Example 21 (unknown):
```unknown
cellColData
```

Example 22 (unknown):
```unknown
ArchRProject
```

Example 23 (unknown):
```unknown
cellColData
```

Example 24 (unknown):
```unknown
ArchRProject
```

Example 25 (unknown):
```unknown
cellColData
```

Example 26 (unknown):
```unknown
ArchRProject
```

Example 27 (unknown):
```unknown
Seurat::TransferData
```

Example 28 (unknown):
```unknown
Seurat::FindTransferAnchors
```

Example 29 (unknown):
```unknown
#Get Test Project
proj <- getTestProject()

#Get RNA Matrix
sePBMC <- readRDS(
  file.path(system.file("testdata", package = "ArchR"), "seRNA_PBMC.rds")
)

#Gene Integration Matrix
proj <- addGeneIntegrationMatrix(
    ArchRProj = proj, 
    useMatrix = "GeneScoreMatrix",
    matrixName = "GeneIntegrationMatrix",
    reducedDims = "IterativeLSI",
    seRNA = sePBMC,
    addToArrow = FALSE,
    groupRNA = "CellType",
    nameCell = "predictedCell_Un2",
    nameGroup = "predictedGroup_Un2",
    nameScore = "predictedScore_Un2",
    dimsToUse = 1:10,
    nGenes = 250,
    force = TRUE
)
```

Example 30 (r):
```r
#Get Test Project
proj <- getTestProject()

#Get RNA Matrix
sePBMC <- readRDS(
  file.path(system.file("testdata", package = "ArchR"), "seRNA_PBMC.rds")
)

#Gene Integration Matrix
proj <- addGeneIntegrationMatrix(
    ArchRProj = proj, 
    useMatrix = "GeneScoreMatrix",
    matrixName = "GeneIntegrationMatrix",
    reducedDims = "IterativeLSI",
    seRNA = sePBMC,
    addToArrow = FALSE,
    groupRNA = "CellType",
    nameCell = "predictedCell_Un2",
    nameGroup = "predictedGroup_Un2",
    nameScore = "predictedScore_Un2",
    dimsToUse = 1:10,
    nGenes = 250,
    force = TRUE
)
```

Example 31 (r):
```r
#Get Test Project
proj <- getTestProject()

#Get RNA Matrix
sePBMC <- readRDS(
  file.path(system.file("testdata", package = "ArchR"), "seRNA_PBMC.rds")
)

#Gene Integration Matrix
proj <- addGeneIntegrationMatrix(
    ArchRProj = proj, 
    useMatrix = "GeneScoreMatrix",
    matrixName = "GeneIntegrationMatrix",
    reducedDims = "IterativeLSI",
    seRNA = sePBMC,
    addToArrow = FALSE,
    groupRNA = "CellType",
    nameCell = "predictedCell_Un2",
    nameGroup = "predictedGroup_Un2",
    nameScore = "predictedScore_Un2",
    dimsToUse = 1:10,
    nGenes = 250,
    force = TRUE
)
```

---

## Get the features that could be selected from a given data matrix within an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getFeatures.html

**Contents:**
- Get the features that could be selected from a given data matrix within an ArchRProject
- Arguments
- Examples

This function will identify available features from a given data matrix (i.e. "GeneScoreMatrix", or "TileMatrix") and return them for downstream plotting utilities.

An ArchRProject object.

The name of the data matrix as stored in the ArrowFiles of the ArchRProject. Options include "TileMatrix", "GeneScoreMatrix", etc.

A string specifying a specific feature name (or rowname) to be found with grep or granges to overlap.

A boolean value indicating whether to ignore the case (upper-case / lower-case) when searching via grep for the string passed to select.

**Examples:**

Example 1 (unknown):
```unknown
getFeatures.Rd
```

Example 2 (unknown):
```unknown
getFeatures(
  ArchRProj = NULL,
  useMatrix = "GeneScoreMatrix",
  select = NULL,
  ignoreCase = TRUE
)
```

Example 3 (r):
```r
getFeatures(
  ArchRProj = NULL,
  useMatrix = "GeneScoreMatrix",
  select = NULL,
  ignoreCase = TRUE
)
```

Example 4 (r):
```r
getFeatures(
  ArchRProj = NULL,
  useMatrix = "GeneScoreMatrix",
  select = NULL,
  ignoreCase = TRUE
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Features
getFeatures(proj, useMatrix = "GeneScoreMatrix", select = 'CD3')
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Features
getFeatures(proj, useMatrix = "GeneScoreMatrix", select = 'CD3')
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Features
getFeatures(proj, useMatrix = "GeneScoreMatrix", select = 'CD3')
```

---

## Get a list available matrices in the ArrowFiles storted in an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getAvailableMatrices.html

**Contents:**
- Get a list available matrices in the ArrowFiles storted in an ArchRProject
- Arguments
- Examples

This function gets the available matrices from the ArrowFiles in a given ArchRProject object.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getAvailableMatrices.Rd
```

Example 2 (unknown):
```unknown
getAvailableMatrices(ArchRProj = NULL)
```

Example 3 (r):
```r
getAvailableMatrices(ArchRProj = NULL)
```

Example 4 (r):
```r
getAvailableMatrices(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Available Matrices in ArchR Project
getAvailableMatrices(proj)
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Available Matrices in ArchR Project
getAvailableMatrices(proj)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Available Matrices in ArchR Project
getAvailableMatrices(proj)
```

---

## Get peak annotation matches from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getMatches.html

**Contents:**
- Get peak annotation matches from an ArchRProject
- Arguments
- Examples

This function gets peak annotation matches from a given ArchRProject. The peaks in the returned object are in the same order as the peaks returned by getPeakSet().

An ArchRProject object.

The name of the peakAnnotation object (i.e. Motifs) to retrieve from the designated ArchRProject.

The name of a specific annotation to subset within the peakAnnotation.

**Examples:**

Example 1 (unknown):
```unknown
getMatches.Rd
```

Example 2 (unknown):
```unknown
getPeakSet()
```

Example 3 (unknown):
```unknown
getMatches(ArchRProj = NULL, name = NULL, annoName = NULL)
```

Example 4 (r):
```r
getMatches(ArchRProj = NULL, name = NULL, annoName = NULL)
```

Example 5 (r):
```r
getMatches(ArchRProj = NULL, name = NULL, annoName = NULL)
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
peakAnnotation
```

Example 8 (unknown):
```unknown
ArchRProject
```

Example 9 (unknown):
```unknown
peakAnnotation
```

Example 10 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Annotation Matches
matches <- getMatches(proj)
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Annotation Matches
matches <- getMatches(proj)
```

Example 12 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Annotation Matches
matches <- getMatches(proj)
```

---

## Get a data matrix stored in an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getMatrixFromProject.html

**Contents:**
- Get a data matrix stored in an ArchRProject
- Arguments
- Examples

This function gets a given data matrix from an ArchRProject and returns it as a SummarizedExperiment. This function will return the matrix you ask it for, without altering that matrix unless you tell it to. For example, if you added your PeakMatrix using addPeakMatrix() with binarize = TRUE, then getMatrixFromProject() will return a binarized PeakMatrix. Alternatively, you could set binarize = TRUE in the parameters passed to getMatrixFromProject() and the PeakMatrix will be binarized as you pull it out. No other normalization is applied to the matrix by this function.

An ArchRProject object to get data matrix from.

The name of the data matrix to retrieve from the given ArrowFile. Options include "TileMatrix", "GeneScoreMatrix", etc.

A character vector of chromosome names to be used to subset the data matrix being obtained.

A character vector containing the seqnames of the chromosomes that should be excluded from this analysis.

A boolean value indicating whether to use verbose output during execution of this function. Can be set to FALSE for a cleaner output.

A boolean value indicating whether the matrix should be binarized before return. This is often desired when working with insertion counts. Note that if the matrix has already been binarized previously, this should be set to TRUE.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
getMatrixFromProject.Rd
```

Example 2 (unknown):
```unknown
ArchRProject
```

Example 3 (unknown):
```unknown
SummarizedExperiment
```

Example 4 (unknown):
```unknown
addPeakMatrix()
```

Example 5 (unknown):
```unknown
binarize = TRUE
```

Example 6 (unknown):
```unknown
getMatrixFromProject()
```

Example 7 (unknown):
```unknown
binarize = TRUE
```

Example 8 (unknown):
```unknown
getMatrixFromProject()
```

Example 9 (unknown):
```unknown
getMatrixFromProject(
  ArchRProj = NULL,
  useMatrix = "GeneScoreMatrix",
  useSeqnames = NULL,
  excludeChr = NULL,
  verbose = TRUE,
  binarize = FALSE,
  threads = getArchRThreads(),
  logFile = createLogFile("getMatrixFromProject")
)
```

Example 10 (r):
```r
getMatrixFromProject(
  ArchRProj = NULL,
  useMatrix = "GeneScoreMatrix",
  useSeqnames = NULL,
  excludeChr = NULL,
  verbose = TRUE,
  binarize = FALSE,
  threads = getArchRThreads(),
  logFile = createLogFile("getMatrixFromProject")
)
```

Example 11 (r):
```r
getMatrixFromProject(
  ArchRProj = NULL,
  useMatrix = "GeneScoreMatrix",
  useSeqnames = NULL,
  excludeChr = NULL,
  verbose = TRUE,
  binarize = FALSE,
  threads = getArchRThreads(),
  logFile = createLogFile("getMatrixFromProject")
)
```

Example 12 (unknown):
```unknown
ArchRProject
```

Example 13 (unknown):
```unknown
#Get Test Project
proj <- getTestProject()

# Get Fragments
se <- getMatrixFromProject(proj)
```

Example 14 (r):
```r
#Get Test Project
proj <- getTestProject()

# Get Fragments
se <- getMatrixFromProject(proj)
```

Example 15 (r):
```r
#Get Test Project
proj <- getTestProject()

# Get Fragments
se <- getMatrixFromProject(proj)
```

---

## Get the genomeAnnotation from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getGenomeAnnotation.html

**Contents:**
- Get the genomeAnnotation from an ArchRProject
- Arguments
- Examples

This function gets the genomeAnnotation from a given ArchRProject.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getGenomeAnnotation.Rd
```

Example 2 (unknown):
```unknown
getGenomeAnnotation(ArchRProj = NULL)
```

Example 3 (r):
```r
getGenomeAnnotation(ArchRProj = NULL)
```

Example 4 (r):
```r
getGenomeAnnotation(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Genome Annotation in ArchRProj
getGenomeAnnotation(proj)

# Get Genome Annotation loaded globally
getGenomeAnnotation()
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Genome Annotation in ArchRProj
getGenomeAnnotation(proj)

# Get Genome Annotation loaded globally
getGenomeAnnotation()
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Genome Annotation in ArchRProj
getGenomeAnnotation(proj)

# Get Genome Annotation loaded globally
getGenomeAnnotation()
```

---

## Get the blacklist from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getBlacklist.html

**Contents:**
- Get the blacklist from an ArchRProject
- Arguments
- Examples

This function gets the blacklist (the regions to be excluded from analysis) as a GRanges object from the genomeAnnotation of a given ArchRProject.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getBlacklist.Rd
```

Example 2 (unknown):
```unknown
getBlacklist(ArchRProj = NULL)
```

Example 3 (r):
```r
getBlacklist(ArchRProj = NULL)
```

Example 4 (r):
```r
getBlacklist(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Blacklist in ArchRProj
getBlacklist(proj)

# Get Blacklist loaded globally
getBlacklist()
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Blacklist in ArchRProj
getBlacklist(proj)

# Get Blacklist loaded globally
getBlacklist()
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Blacklist in ArchRProj
getBlacklist(proj)

# Get Blacklist loaded globally
getBlacklist()
```

---

## Plot PDF in outputDirectory of an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_plotPDF.html

**Contents:**
- Plot PDF in outputDirectory of an ArchRProject
- Arguments
- Examples

This function will save a plot or set of plots as a PDF file in the outputDirectory of a given ArchRProject.

vector of plots to be plotted (if input is a list use plotList instead)

The file name to be used for the output PDF file.

The width in inches to be used for the output PDF file.

The height in inches to be used for the output PDF.

An ArchRProject object to be used for retrieving the desired outputDirectory which will be used to store the output plots in a subfolder called "plots".

A boolean variable that determines whether to add the date of creation to the end of the PDF file name. This is useful for preventing overwritting of old plots.

A boolean variable that determines wheter to use dingbats characters for plotting points.

A list of plots to be printed to the output PDF file. Each element of plotList should be a printable plot formatted object (ggplot2, plot, heatmap, etc).

**Examples:**

Example 1 (unknown):
```unknown
plotPDF(
  ...,
  name = "Plot",
  width = 6,
  height = 6,
  ArchRProj = NULL,
  addDOC = TRUE,
  useDingbats = FALSE,
  plotList = NULL
)
```

Example 2 (r):
```r
plotPDF(
  ...,
  name = "Plot",
  width = 6,
  height = 6,
  ArchRProj = NULL,
  addDOC = TRUE,
  useDingbats = FALSE,
  plotList = NULL
)
```

Example 3 (r):
```r
plotPDF(
  ...,
  name = "Plot",
  width = 6,
  height = 6,
  ArchRProj = NULL,
  addDOC = TRUE,
  useDingbats = FALSE,
  plotList = NULL
)
```

Example 4 (unknown):
```unknown
ArchRProject
```

Example 5 (unknown):
```unknown
outputDirectory
```

Example 6 (unknown):
```unknown
#Get Test Project
proj <- getTestProject()

#Plot UMAP
p <- plotEmbedding(proj, name = "Clusters")

#PDF
plotPDF(p, name = "UMAP-Clusters", ArchRProj = proj)
```

Example 7 (r):
```r
#Get Test Project
proj <- getTestProject()

#Plot UMAP
p <- plotEmbedding(proj, name = "Clusters")

#PDF
plotPDF(p, name = "UMAP-Clusters", ArchRProj = proj)
```

Example 8 (r):
```r
#Get Test Project
proj <- getTestProject()

#Plot UMAP
p <- plotEmbedding(proj, name = "Clusters")

#PDF
plotPDF(p, name = "UMAP-Clusters", ArchRProj = proj)
```

---

## Get the number of cells from an ArchRProject/ArrowFile

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_nCells.html

**Contents:**
- Get the number of cells from an ArchRProject/ArrowFile
- Arguments
- Examples

This function gets number of cells from an ArchRProject or ArrowFile

An ArchRProject object or the path to an ArrowFile.

**Examples:**

Example 1 (unknown):
```unknown
nCells(input = NULL)
```

Example 2 (r):
```r
nCells(input = NULL)
```

Example 3 (r):
```r
nCells(input = NULL)
```

Example 4 (unknown):
```unknown
ArchRProject
```

Example 5 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Number of Cells
nCells(proj)
```

Example 6 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Number of Cells
nCells(proj)
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Number of Cells
nCells(proj)
```

---

## Calculate footprints from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getFootprints.html

**Contents:**
- Calculate footprints from an ArchRProject
- Arguments
- Examples

This function will get footprints for all samples in a given ArchRProject and return a summarized experiment object that can be used for downstream analyses

An ArchRProject object.

A list or GRangesList of GRanges containing the positions to incorporate into the footprint. Each position should be stranded.

The prefix to add to the file name for the output PDF file containing the footprint plots.

The name of the column in cellColData used in the addGroupCoverages() function for grouping multiple cells together.

A character vector that is used to select a subset of groups by name from the designated groupBy column in cellColData. This limits the groups used to perform footprinting.

The number of basepairs from the position center (+/-) to consider as the flank.

The minimum number of cells required in a given cell group to permit footprint generation.

The number of genomic regions to consider. Only the top nTop genomic regions based on the "score" column in the GRanges object will be considered for the footprint.

The number of threads to be used for parallel computing.

A boolean value that determines whether standard output includes verbose sections.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
getFootprints.Rd
```

Example 2 (unknown):
```unknown
getFootprints(
  ArchRProj = NULL,
  positions = NULL,
  plotName = "Plot-Footprints",
  groupBy = "Clusters",
  useGroups = NULL,
  flank = 250,
  minCells = 25,
  nTop = NULL,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("getFootprints")
)
```

Example 3 (r):
```r
getFootprints(
  ArchRProj = NULL,
  positions = NULL,
  plotName = "Plot-Footprints",
  groupBy = "Clusters",
  useGroups = NULL,
  flank = 250,
  minCells = 25,
  nTop = NULL,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("getFootprints")
)
```

Example 4 (r):
```r
getFootprints(
  ArchRProj = NULL,
  positions = NULL,
  plotName = "Plot-Footprints",
  groupBy = "Clusters",
  useGroups = NULL,
  flank = 250,
  minCells = 25,
  nTop = NULL,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("getFootprints")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
GRangesList
```

Example 7 (unknown):
```unknown
cellColData
```

Example 8 (unknown):
```unknown
addGroupCoverages()
```

Example 9 (unknown):
```unknown
cellColData
```

Example 10 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Motif Positions
positions <- getPositions(proj)

# Get Footprints
seFoot <- getFootprints(ArchRProj = proj, positions = positions, groupBy = "Clusters", minCells = 10)
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Motif Positions
positions <- getPositions(proj)

# Get Footprints
seFoot <- getFootprints(ArchRProj = proj, positions = positions, groupBy = "Clusters", minCells = 10)
```

Example 12 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Motif Positions
positions <- getPositions(proj)

# Get Footprints
seFoot <- getFootprints(ArchRProj = proj, positions = positions, groupBy = "Clusters", minCells = 10)
```

---

## Get the peak-to-gene links from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getPeak2GeneLinks.html

**Contents:**
- Get the peak-to-gene links from an ArchRProject
- Arguments
- Examples

This function obtains peak-to-gene links from an ArchRProject.

An ArchRProject object.

A numeric describing the minimum numeric peak-to-gene correlation to return. If this value is positive, then only positive correlations greater than or equal to corCutOff will be returned. If this value is negative, then only negative correlations less than or equal to corCutOff will be returned. If corCutOff = 0, only positive correlations will be returned.

A numeric describing the maximum numeric peak-to-gene false discovery rate to return.

A numeric describing the minimum variance quantile of the ATAC peak accessibility when selecting links.

A numeric describing the minimum variance quantile of the RNA gene expression when selecting links.

A numeric describing the bp resolution to return loops as. This helps with overplotting of correlated regions.

A boolean indicating to return the peak-to-gene links as a GRanges "loops" object designed for use with the ArchRBrowser() or as an ArchRBrowserTrack().

**Examples:**

Example 1 (unknown):
```unknown
getPeak2GeneLinks.Rd
```

Example 2 (unknown):
```unknown
getPeak2GeneLinks(
  ArchRProj = NULL,
  corCutOff = 0.45,
  FDRCutOff = 1e-04,
  varCutOffATAC = 0.25,
  varCutOffRNA = 0.25,
  resolution = 1,
  returnLoops = TRUE
)
```

Example 3 (r):
```r
getPeak2GeneLinks(
  ArchRProj = NULL,
  corCutOff = 0.45,
  FDRCutOff = 1e-04,
  varCutOffATAC = 0.25,
  varCutOffRNA = 0.25,
  resolution = 1,
  returnLoops = TRUE
)
```

Example 4 (r):
```r
getPeak2GeneLinks(
  ArchRProj = NULL,
  corCutOff = 0.45,
  FDRCutOff = 1e-04,
  varCutOffATAC = 0.25,
  varCutOffRNA = 0.25,
  resolution = 1,
  returnLoops = TRUE
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
corCutOff = 0
```

Example 7 (unknown):
```unknown
ArchRBrowser()
```

Example 8 (unknown):
```unknown
ArchRBrowserTrack()
```

Example 9 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add P2G Links
proj <- addPeak2GeneLinks(proj, k = 20)

# Get P2G Links
p2g <- getPeak2GeneLinks(proj)
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add P2G Links
proj <- addPeak2GeneLinks(proj, k = 20)

# Get P2G Links
p2g <- getPeak2GeneLinks(proj)
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add P2G Links
proj <- addPeak2GeneLinks(proj, k = 20)

# Get P2G Links
p2g <- getPeak2GeneLinks(proj)
```

---

## Get a Monocle CDS of Trajectories that can be added to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getMonocleTrajectories.html

**Contents:**
- Get a Monocle CDS of Trajectories that can be added to an ArchRProject
- Arguments
- Examples

This function will use monocle3 to find trajectories and then returns a monocle CDS object that can be used as input for addMonocleTrajectory.

An ArchRProject object.

A string indicating the name of the fitted trajectory.

A character vector that is used to select a subset of groups by name from the designated groupBy column in cellColData. This limits the groups used to identify trajectories.

The principal group which represents the group that will be the starting point for all trajectories.

A string indicating the column name from cellColData that contains the cell group definitions used in useGroups to constrain trajectory analysis.

A string indicating the name of the embedding object from the ArchRProject that should be used for trajectory analysis.

A list of parameters to be added when clustering cells for monocle3 with monocle3::cluster_cells.

A list of parameters to be added when learning graphs for monocle3 with monocle3::learn_graph.

A number to be used as the seed for random number generation for trajectory creation.

**Examples:**

Example 1 (unknown):
```unknown
getMonocleTrajectories.Rd
```

Example 2 (unknown):
```unknown
addMonocleTrajectory
```

Example 3 (unknown):
```unknown
getMonocleTrajectories(
  ArchRProj = NULL,
  name = "Trajectory",
  useGroups = NULL,
  principalGroup = NULL,
  groupBy = NULL,
  embedding = NULL,
  clusterParams = list(),
  graphParams = list(),
  seed = 1
)
```

Example 4 (r):
```r
getMonocleTrajectories(
  ArchRProj = NULL,
  name = "Trajectory",
  useGroups = NULL,
  principalGroup = NULL,
  groupBy = NULL,
  embedding = NULL,
  clusterParams = list(),
  graphParams = list(),
  seed = 1
)
```

Example 5 (r):
```r
getMonocleTrajectories(
  ArchRProj = NULL,
  name = "Trajectory",
  useGroups = NULL,
  principalGroup = NULL,
  groupBy = NULL,
  embedding = NULL,
  clusterParams = list(),
  graphParams = list(),
  seed = 1
)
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
cellColData
```

Example 9 (unknown):
```unknown
ArchRProject
```

Example 10 (unknown):
```unknown
monocle3::cluster_cells
```

Example 11 (unknown):
```unknown
monocle3::learn_graph
```

Example 12 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

#Create Monocole Trajectory
cds <- getMonocleTrajectories(
  ArchRProj = proj, 
  useGroups = c("C1", "C2", "C3"), 
  principalGroup = "C1", 
  groupBy = "Clusters", 
  embedding = "UMAP"
)
```

Example 13 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Create Monocole Trajectory
cds <- getMonocleTrajectories(
  ArchRProj = proj, 
  useGroups = c("C1", "C2", "C3"), 
  principalGroup = "C1", 
  groupBy = "Clusters", 
  embedding = "UMAP"
)
```

Example 14 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Create Monocole Trajectory
cds <- getMonocleTrajectories(
  ArchRProj = proj, 
  useGroups = c("C1", "C2", "C3"), 
  principalGroup = "C1", 
  groupBy = "Clusters", 
  embedding = "UMAP"
)
```

---

## This function will add total counts of scATAC cells in provided features into ArchRProject.

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addFeatureCounts.html

**Contents:**
- This function will add total counts of scATAC cells in provided features into ArchRProject.
- Arguments
- Examples

This function will add total counts of scATAC cells in provided features into ArchRProject.

An ArchRProject object.

A GRanges object of features to count scATAC-seq data in.

A character defining the name of the features. "nameCounts" and "nameRatio" will be added to the ArchRProject.

A boolean indicating whether to add the "nameRatio" to the ArchRProject.

The number of threads to use for parallel execution.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addFeatureCounts.Rd
```

Example 2 (unknown):
```unknown
addFeatureCounts(
  ArchRProj = NULL,
  features = NULL,
  name = NULL,
  addRatio = TRUE,
  threads = getArchRThreads(),
  logFile = createLogFile("addFeatureCounts")
)
```

Example 3 (r):
```r
addFeatureCounts(
  ArchRProj = NULL,
  features = NULL,
  name = NULL,
  addRatio = TRUE,
  threads = getArchRThreads(),
  logFile = createLogFile("addFeatureCounts")
)
```

Example 4 (r):
```r
addFeatureCounts(
  ArchRProj = NULL,
  features = NULL,
  name = NULL,
  addRatio = TRUE,
  threads = getArchRThreads(),
  logFile = createLogFile("addFeatureCounts")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Feature Counts
proj <- addFeatureCounts(proj, features = getPeakSet(proj), name = 'ReadsInPeaks')
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Feature Counts
proj <- addFeatureCounts(proj, features = getPeakSet(proj), name = 'ReadsInPeaks')
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Feature Counts
proj <- addFeatureCounts(proj, features = getPeakSet(proj), name = 'ReadsInPeaks')
```

---

## Get a PeakMatrix stored in an ArchRProject and write out for STREAM

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_exportPeakMatrixForSTREAM.html

**Contents:**
- Get a PeakMatrix stored in an ArchRProject and write out for STREAM
- Arguments
- Examples

This function gets a PeakMatrix from an ArchRProject and writes it to a set of files for STREAM (https://github.com/pinellolab/STREAM)

An ArchRProject object to get data matrix from.

A character vector of chromosome names to be used to subset the data matrix being obtained.

A boolean value indicating whether to use verbose output during execution of this function. Can be set to FALSE for a cleaner output.

A boolean value indicating whether the matrix should be binarized before return. This is often desired when working with insertion counts.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
exportPeakMatrixForSTREAM.Rd
```

Example 2 (unknown):
```unknown
ArchRProject
```

Example 3 (unknown):
```unknown
exportPeakMatrixForSTREAM(
  ArchRProj = NULL,
  useSeqnames = NULL,
  verbose = TRUE,
  binarize = FALSE,
  threads = getArchRThreads(),
  logFile = createLogFile("exportMatrixForSTREAM")
)
```

Example 4 (r):
```r
exportPeakMatrixForSTREAM(
  ArchRProj = NULL,
  useSeqnames = NULL,
  verbose = TRUE,
  binarize = FALSE,
  threads = getArchRThreads(),
  logFile = createLogFile("exportMatrixForSTREAM")
)
```

Example 5 (r):
```r
exportPeakMatrixForSTREAM(
  ArchRProj = NULL,
  useSeqnames = NULL,
  verbose = TRUE,
  binarize = FALSE,
  threads = getArchRThreads(),
  logFile = createLogFile("exportMatrixForSTREAM")
)
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Export Matrix For Stream
exportPeakMatrixForSTREAM(proj)
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Export Matrix For Stream
exportPeakMatrixForSTREAM(proj)
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Export Matrix For Stream
exportPeakMatrixForSTREAM(proj)
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_session-information.html

**Contents:**
- Chapter 24 Session Information

This tutorial was run on the date specified below.

The sessionInfo() at run time was:

**Examples:**

Example 1 (unknown):
```unknown
## [1] "2025-02-06"
```

Example 2 (unknown):
```unknown
## [1] "2025-02-06"
```

Example 3 (unknown):
```unknown
sessionInfo()
```

Example 4 (unknown):
```unknown
sessionInfo()
## R version 4.4.1 (2024-06-14)
## Platform: x86_64-pc-linux-gnu
## Running under: Ubuntu 22.04.5 LTS
## 
## Matrix products: default
## BLAS:   /usr/lib/x86_64-linux-gnu/openblas-pthread/libblas.so.3 
## LAPACK: /usr/lib/x86_64-linux-gnu/openblas-pthread/libopenblasp-r0.3.20.so;  LAPACK version 3.10.0
## 
## Random number generation:
##  RNG:     L'Ecuyer-CMRG 
##  Normal:  Inversion 
##  Sample:  Rejection 
##  
## locale:
##  [1] LC_CTYPE=en_US.UTF-8       LC_NUMERIC=C              
##  [3] LC_TIME=en_US.UTF-8        LC_COLLATE=en_US.UTF-8    
##  [5] LC_MONETARY=en_US.UTF-8    LC_MESSAGES=en_US.UTF-8   
##  [7] LC_PAPER=en_US.UTF-8       LC_NAME=C                 
##  [9] LC_ADDRESS=C               LC_TELEPHONE=C            
## [11] LC_MEASUREMENT=en_US.UTF-8 LC_IDENTIFICATION=C       
## 
## time zone: Etc/UTC
## tzcode source: system (glibc)
## 
## attached base packages:
##  [1] parallel  stats4    grid      stats     graphics  grDevices utils    
##  [8] datasets  methods   base     
## 
## other attached packages:
##   [1] zlibbioc_1.50.0                           
##   [2] zip_2.3.1                                 
##   [3] yaml_2.3.10                               
##   [4] xtable_1.8-4                              
##   [5] xopen_1.0.1                               
##   [6] xml2_1.3.6                                
##   [7] xfun_0.48                                 
##   [8] wk_0.9.4                                  
##   [9] withr_3.0.2                               
##  [10] whisker_0.4.1                             
##  [11] warp_0.2.1                                
##  [12] waldo_0.5.3                               
##  [13] vroom_1.6.5                               
##  [14] viridis_0.6.5                             
##  [15] viridisLite_0.4.2                         
##  [16] vipor_0.4.7                               
##  [17] vctrs_0.6.5                               
##  [18] utf8_1.2.4                                
##  [19] urlchecker_1.0.1                          
##  [20] units_0.8-5                               
##  [21] tzdb_0.4.0                                
##  [22] tinytex_0.53                              
##  [23] tidyselect_1.2.1                          
##  [24] tidyr_1.3.1                               
##  [25] tibble_3.2.1                              
##  [26] textshaping_0.4.0                         
##  [27] testthat_3.2.1.1                          
##  [28] systemfonts_1.1.0                         
##  [29] sys_3.4.3                                 
##  [30] stringi_1.8.4                             
##  [31] statmod_1.5.0                             
##  [32] speedglm_0.3-5                            
##  [33] spdep_1.3-6                               
##  [34] spatstat.utils_3.1-0                      
##  [35] spatstat.sparse_3.1-0                     
##  [36] tensor_1.5                                
##  [37] spatstat.explore_3.3-3                    
##  [38] spatstat.random_3.3-2                     
##  [39] spatstat.geom_3.3-3                       
##  [40] spatstat.univar_3.0-1                     
##  [41] spatstat.data_3.1-2                       
##  [42] spatial_7.3-17                            
##  [43] spam_2.11-0                               
##  [44] spData_2.3.3                              
##  [45] sourcetools_0.1.7-1                       
##  [46] snow_0.4-4                                
##  [47] slider_0.3.2                              
##  [48] slam_0.1-54                               
##  [49] sitmo_2.0.2                               
##  [50] shiny_1.9.1                               
##  [51] shape_1.4.6.1                             
##  [52] sf_1.0-18                                 
##  [53] sessioninfo_1.2.2                         
##  [54] seqLogo_1.70.0                            
##  [55] sctransform_0.4.1                         
##  [56] scattermore_1.2                           
##  [57] scales_1.3.0                              
##  [58] sass_0.4.9                                
##  [59] s2_1.1.7                                  
##  [60] rversions_2.1.2                           
##  [61] rsvd_1.0.5                                
##  [62] rstudioapi_0.17.1                         
##  [63] rsample_1.2.1                             
##  [64] rprojroot_2.0.4                           
##  [65] rpart_4.1.23                              
##  [66] roxygen2_7.3.2                            
##  [67] rmarkdown_2.28                            
##  [68] rlang_1.1.4                               
##  [69] rjson_0.2.23                              
##  [70] rhdf5filters_1.16.0                       
##  [71] reticulate_1.39.0                         
##  [72] restfulr_0.0.15                           
##  [73] reshape2_1.4.4                            
##  [74] renv_1.0.11.9000                          
##  [75] remotes_2.5.0                             
##  [76] rematch2_2.1.2                            
##  [77] readr_2.1.5                               
##  [78] rcmdcheck_1.4.0                           
##  [79] rappdirs_0.3.3                            
##  [80] ragg_1.3.3                                
##  [81] pwalign_1.0.0                             
##  [82] purrr_1.0.2                               
##  [83] pscl_1.5.9                                
##  [84] ps_1.8.1                                  
##  [85] proxy_0.4-27                              
##  [86] promises_1.3.0                            
##  [87] progressr_0.15.0                          
##  [88] progress_1.2.3                            
##  [89] profvis_0.4.0                             
##  [90] processx_3.8.4                            
##  [91] prettyunits_1.2.0                         
##  [92] praise_1.0.0                              
##  [93] pracma_2.4.4                              
##  [94] poweRlaw_0.80.0                           
##  [95] polyclip_1.10-7                           
##  [96] png_0.1-8                                 
##  [97] plotly_4.10.4                             
##  [98] plogr_0.2.0                               
##  [99] pkgload_1.4.0                             
## [100] pkgdown_2.1.1                             
## [101] pkgconfig_2.0.3                           
## [102] pkgbuild_1.4.5                            
## [103] pillar_1.9.0                              
## [104] pbmcapply_1.5.1                           
## [105] pbapply_1.7-2                             
## [106] patchwork_1.3.0                           
## [107] parallelly_1.38.0                         
## [108] openssl_2.2.2                             
## [109] nnet_7.3-19                               
## [110] nloptr_2.1.1                              
## [111] munsell_0.5.1                             
## [112] minqa_1.2.8                               
## [113] miniUI_0.1.1.1                            
## [114] mime_0.12                                 
## [115] mgcv_1.9-1                                
## [116] nlme_3.1-166                              
## [117] metapod_1.12.0                            
## [118] memoise_2.0.1                             
## [119] locfit_1.5-9.10                           
## [120] lmtest_0.9-40                             
## [121] zoo_1.8-12                                
## [122] lme4_1.1-35.5                             
## [123] listenv_0.9.1                             
## [124] lifecycle_1.0.4                           
## [125] leidenbase_0.1.31                         
## [126] leiden_0.4.3.1                            
## [127] lazyeval_0.2.2                            
## [128] lattice_0.22-6                            
## [129] later_1.3.2                               
## [130] lambda.r_1.2.4                            
## [131] labeling_0.4.3                            
## [132] knitr_1.48                                
## [133] jsonlite_1.8.9                            
## [134] jquerylib_0.1.4                           
## [135] isoband_0.2.7                             
## [136] irlba_2.3.5.1                             
## [137] ini_0.3.1                                 
## [138] ica_1.0-3                                 
## [139] httr2_1.0.5                               
## [140] httr_1.4.7                                
## [141] httpuv_1.6.15                             
## [142] htmlwidgets_1.6.4                         
## [143] htmltools_0.5.8.1                         
## [144] hms_1.1.3                                 
## [145] highr_0.11                                
## [146] here_1.0.1                                
## [147] grr_0.9.5                                 
## [148] gplots_3.2.0                              
## [149] goftest_1.2-3                             
## [150] glue_1.8.0                                
## [151] globals_0.16.3                            
## [152] gitcreds_0.1.2                            
## [153] gh_1.4.1                                  
## [154] ggrastr_1.0.2                             
## [155] ggbeeswarm_0.7.2                          
## [156] gert_2.1.4                                
## [157] generics_0.1.3                            
## [158] future.apply_1.11.3                       
## [159] futile.options_1.0.1                      
## [160] futile.logger_1.4.3                       
## [161] furrr_0.3.1                               
## [162] future_1.34.0                             
## [163] fs_1.6.4                                  
## [164] formatR_1.14                              
## [165] foreign_0.8-86                            
## [166] fontawesome_0.5.2                         
## [167] fitdistrplus_1.2-1                        
## [168] survival_3.7-0                            
## [169] fastmap_1.2.0                             
## [170] fastDummies_1.7.4                         
## [171] farver_2.1.2                              
## [172] fansi_1.0.6                               
## [173] evaluate_1.0.1                            
## [174] ellipsis_0.3.2                            
## [175] edgeR_4.2.2                               
## [176] limma_3.60.6                              
## [177] e1071_1.7-16                              
## [178] dqrng_0.4.1                               
## [179] dplyr_1.1.4                               
## [180] downlit_0.4.4                             
## [181] dotCall64_1.2                             
## [182] doParallel_1.0.17                         
## [183] iterators_1.0.14                          
## [184] foreach_1.5.2                             
## [185] digest_0.6.37                             
## [186] diffobj_0.3.5                             
## [187] desc_1.4.3                                
## [188] deldir_2.0-4                              
## [189] curl_5.2.3                                
## [190] crosstalk_1.2.1                           
## [191] credentials_2.0.2                         
## [192] crayon_1.5.3                              
## [193] cpp11_0.5.0                               
## [194] cowplot_1.1.3                             
## [195] commonmark_1.9.2                          
## [196] colorspace_2.1-1                          
## [197] codetools_0.2-20                          
## [198] cluster_2.1.6                             
## [199] clue_0.3-65                               
## [200] clipr_0.8.0                               
## [201] cli_3.6.3                                 
## [202] classInt_0.4-10                           
## [203] class_7.3-22                              
## [204] callr_3.7.6                               
## [205] cachem_1.1.0                              
## [206] caTools_1.18.3                            
## [207] bslib_0.8.0                               
## [208] brio_1.1.5                                
## [209] brew_1.0-10                               
## [210] boot_1.3-30                               
## [211] bluster_1.14.0                            
## [212] blob_1.2.4                                
## [213] bitops_1.0-9                              
## [214] bit64_4.5.2                               
## [215] bit_4.5.0                                 
## [216] biglm_0.9-3                               
## [217] beeswarm_0.4.0                            
## [218] beachmat_2.20.0                           
## [219] batchelor_1.20.0                          
## [220] base64enc_0.1-3                           
## [221] assertthat_0.2.1                          
## [222] askpass_1.2.1                             
## [223] annotate_1.82.0                           
## [224] XML_3.99-0.17                             
## [225] UCSC.utils_1.0.0                          
## [226] TFMPvalue_0.0.9                           
## [227] TFBSTools_1.42.0                          
## [228] ScaledMatrix_1.12.0                       
## [229] Rhtslib_3.0.0                             
## [230] RhpcBLASctl_0.23-42                       
## [231] Rhdf5lib_1.26.0                           
## [232] ResidualMatrix_1.14.1                     
## [233] RcppTOML_0.2.2                            
## [234] RcppProgress_0.4.2                        
## [235] RcppHNSW_0.6.0                            
## [236] RcppEigen_0.3.4.0.2                       
## [237] RcppAnnoy_0.0.22                          
## [238] RSpectra_0.16-2                           
## [239] RSQLite_2.3.7                             
## [240] ROCR_1.0-11                               
## [241] RCurl_1.98-1.16                           
## [242] RColorBrewer_1.1-3                        
## [243] RANN_2.6.2                                
## [244] R6_2.5.1                                  
## [245] R.utils_2.12.3                            
## [246] R.oo_1.26.0                               
## [247] R.methodsS3_1.8.2                         
## [248] MASS_7.3-61                               
## [249] KernSmooth_2.23-24                        
## [250] KEGGREST_1.44.1                           
## [251] HDF5Array_1.32.1                          
## [252] GlobalOptions_0.1.2                       
## [253] GetoptLong_1.0.5                          
## [254] GenomicAlignments_1.40.0                  
## [255] Rsamtools_2.20.0                          
## [256] GenomeInfoDbData_1.2.12                   
## [257] GO.db_3.19.1                              
## [258] FNN_1.1.4.1                               
## [259] DirichletMultinomial_1.46.0               
## [260] DelayedMatrixStats_1.26.0                 
## [261] DelayedArray_0.30.1                       
## [262] SparseArray_1.4.8                         
## [263] S4Arrays_1.4.1                            
## [264] abind_1.4-8                               
## [265] DT_0.33                                   
## [266] DBI_1.2.3                                 
## [267] Cairo_1.6-2                               
## [268] CNEr_1.40.0                               
## [269] BiocVersion_3.19.1                        
## [270] BiocSingular_1.20.0                       
## [271] BiocParallel_1.38.0                       
## [272] BiocNeighbors_1.22.0                      
## [273] BiocManager_1.30.25                       
## [274] BH_1.84.0-0                               
## [275] EnsDb.Hsapiens.v86_2.99.0                 
## [276] ensembldb_2.28.1                          
## [277] AnnotationFilter_1.28.0                   
## [278] BSgenome.Hsapiens.UCSC.hg38_1.4.5         
## [279] slingshot_2.12.0                          
## [280] TrajectoryUtils_1.12.0                    
## [281] princurve_2.1.6                           
## [282] monocle3_1.3.7                            
## [283] chromVAR_1.26.0                           
## [284] ggseqlogo_0.2                             
## [285] chromVARmotifs_0.2.0                      
## [286] motifmatchr_1.26.0                        
## [287] presto_1.0.0                              
## [288] ggrepel_0.9.6                             
## [289] hexbin_1.28.4                             
## [290] circlize_0.4.16                           
## [291] ComplexHeatmap_2.20.0                     
## [292] Rtsne_0.17                                
## [293] igraph_2.1.1                              
## [294] scran_1.32.0                              
## [295] scuttle_1.14.0                            
## [296] SingleCellExperiment_1.26.0               
## [297] pheatmap_1.0.12                           
## [298] harmony_1.2.1                             
## [299] uwot_0.2.2                                
## [300] ggridges_0.5.6                            
## [301] BSgenome.Hsapiens.UCSC.hg19_1.4.3         
## [302] nabor_0.5.0                               
## [303] Seurat_5.1.0                              
## [304] SeuratObject_5.0.2                        
## [305] sp_2.1-4                                  
## [306] pdftools_3.4.1                            
## [307] org.Dm.eg.db_3.19.1                       
## [308] TxDb.Dmelanogaster.UCSC.dm6.ensGene_3.12.0
## [309] GenomicFeatures_1.56.0                    
## [310] AnnotationDbi_1.66.0                      
## [311] BSgenome.Dmelanogaster.UCSC.dm6_1.4.1     
## [312] BSgenome_1.72.0                           
## [313] rtracklayer_1.64.0                        
## [314] BiocIO_1.14.0                             
## [315] Biostrings_2.72.1                         
## [316] XVector_0.44.0                            
## [317] rhdf5_2.48.0                              
## [318] SummarizedExperiment_1.34.0               
## [319] Biobase_2.64.0                            
## [320] RcppArmadillo_14.0.2-1                    
## [321] Rcpp_1.0.13                               
## [322] Matrix_1.7-1                              
## [323] GenomicRanges_1.56.2                      
## [324] GenomeInfoDb_1.40.1                       
## [325] IRanges_2.38.1                            
## [326] S4Vectors_0.42.1                          
## [327] BiocGenerics_0.50.0                       
## [328] sparseMatrixStats_1.16.0                  
## [329] MatrixGenerics_1.16.0                     
## [330] matrixStats_1.4.1                         
## [331] data.table_1.16.2                         
## [332] stringr_1.5.1                             
## [333] plyr_1.8.9                                
## [334] magrittr_2.0.3                            
## [335] ggplot2_3.5.1                             
## [336] gtable_0.3.6                              
## [337] gtools_3.9.5                              
## [338] gridExtra_2.3                             
## [339] devtools_2.4.5                            
## [340] usethis_3.0.0                             
## [341] ArchR_1.0.3                               
## 
## loaded via a namespace (and not attached):
## [1] ProtGenerics_1.36.0 tools_4.4.1         bookdown_0.41      
## [4] qpdf_1.3.4          splines_4.4.1       compiler_4.4.1     
## [7] svglite_2.1.3
```

Example 5 (r):
```r
sessionInfo()
## R version 4.4.1 (2024-06-14)
## Platform: x86_64-pc-linux-gnu
## Running under: Ubuntu 22.04.5 LTS
## 
## Matrix products: default
## BLAS:   /usr/lib/x86_64-linux-gnu/openblas-pthread/libblas.so.3 
## LAPACK: /usr/lib/x86_64-linux-gnu/openblas-pthread/libopenblasp-r0.3.20.so;  LAPACK version 3.10.0
## 
## Random number generation:
##  RNG:     L'Ecuyer-CMRG 
##  Normal:  Inversion 
##  Sample:  Rejection 
##  
## locale:
##  [1] LC_CTYPE=en_US.UTF-8       LC_NUMERIC=C              
##  [3] LC_TIME=en_US.UTF-8        LC_COLLATE=en_US.UTF-8    
##  [5] LC_MONETARY=en_US.UTF-8    LC_MESSAGES=en_US.UTF-8   
##  [7] LC_PAPER=en_US.UTF-8       LC_NAME=C                 
##  [9] LC_ADDRESS=C               LC_TELEPHONE=C            
## [11] LC_MEASUREMENT=en_US.UTF-8 LC_IDENTIFICATION=C       
## 
## time zone: Etc/UTC
## tzcode source: system (glibc)
## 
## attached base packages:
##  [1] parallel  stats4    grid      stats     graphics  grDevices utils    
##  [8] datasets  methods   base     
## 
## other attached packages:
##   [1] zlibbioc_1.50.0                           
##   [2] zip_2.3.1                                 
##   [3] yaml_2.3.10                               
##   [4] xtable_1.8-4                              
##   [5] xopen_1.0.1                               
##   [6] xml2_1.3.6                                
##   [7] xfun_0.48                                 
##   [8] wk_0.9.4                                  
##   [9] withr_3.0.2                               
##  [10] whisker_0.4.1                             
##  [11] warp_0.2.1                                
##  [12] waldo_0.5.3                               
##  [13] vroom_1.6.5                               
##  [14] viridis_0.6.5                             
##  [15] viridisLite_0.4.2                         
##  [16] vipor_0.4.7                               
##  [17] vctrs_0.6.5                               
##  [18] utf8_1.2.4                                
##  [19] urlchecker_1.0.1                          
##  [20] units_0.8-5                               
##  [21] tzdb_0.4.0                                
##  [22] tinytex_0.53                              
##  [23] tidyselect_1.2.1                          
##  [24] tidyr_1.3.1                               
##  [25] tibble_3.2.1                              
##  [26] textshaping_0.4.0                         
##  [27] testthat_3.2.1.1                          
##  [28] systemfonts_1.1.0                         
##  [29] sys_3.4.3                                 
##  [30] stringi_1.8.4                             
##  [31] statmod_1.5.0                             
##  [32] speedglm_0.3-5                            
##  [33] spdep_1.3-6                               
##  [34] spatstat.utils_3.1-0                      
##  [35] spatstat.sparse_3.1-0                     
##  [36] tensor_1.5                                
##  [37] spatstat.explore_3.3-3                    
##  [38] spatstat.random_3.3-2                     
##  [39] spatstat.geom_3.3-3                       
##  [40] spatstat.univar_3.0-1                     
##  [41] spatstat.data_3.1-2                       
##  [42] spatial_7.3-17                            
##  [43] spam_2.11-0                               
##  [44] spData_2.3.3                              
##  [45] sourcetools_0.1.7-1                       
##  [46] snow_0.4-4                                
##  [47] slider_0.3.2                              
##  [48] slam_0.1-54                               
##  [49] sitmo_2.0.2                               
##  [50] shiny_1.9.1                               
##  [51] shape_1.4.6.1                             
##  [52] sf_1.0-18                                 
##  [53] sessioninfo_1.2.2                         
##  [54] seqLogo_1.70.0                            
##  [55] sctransform_0.4.1                         
##  [56] scattermore_1.2                           
##  [57] scales_1.3.0                              
##  [58] sass_0.4.9                                
##  [59] s2_1.1.7                                  
##  [60] rversions_2.1.2                           
##  [61] rsvd_1.0.5                                
##  [62] rstudioapi_0.17.1                         
##  [63] rsample_1.2.1                             
##  [64] rprojroot_2.0.4                           
##  [65] rpart_4.1.23                              
##  [66] roxygen2_7.3.2                            
##  [67] rmarkdown_2.28                            
##  [68] rlang_1.1.4                               
##  [69] rjson_0.2.23                              
##  [70] rhdf5filters_1.16.0                       
##  [71] reticulate_1.39.0                         
##  [72] restfulr_0.0.15                           
##  [73] reshape2_1.4.4                            
##  [74] renv_1.0.11.9000                          
##  [75] remotes_2.5.0                             
##  [76] rematch2_2.1.2                            
##  [77] readr_2.1.5                               
##  [78] rcmdcheck_1.4.0                           
##  [79] rappdirs_0.3.3                            
##  [80] ragg_1.3.3                                
##  [81] pwalign_1.0.0                             
##  [82] purrr_1.0.2                               
##  [83] pscl_1.5.9                                
##  [84] ps_1.8.1                                  
##  [85] proxy_0.4-27                              
##  [86] promises_1.3.0                            
##  [87] progressr_0.15.0                          
##  [88] progress_1.2.3                            
##  [89] profvis_0.4.0                             
##  [90] processx_3.8.4                            
##  [91] prettyunits_1.2.0                         
##  [92] praise_1.0.0                              
##  [93] pracma_2.4.4                              
##  [94] poweRlaw_0.80.0                           
##  [95] polyclip_1.10-7                           
##  [96] png_0.1-8                                 
##  [97] plotly_4.10.4                             
##  [98] plogr_0.2.0                               
##  [99] pkgload_1.4.0                             
## [100] pkgdown_2.1.1                             
## [101] pkgconfig_2.0.3                           
## [102] pkgbuild_1.4.5                            
## [103] pillar_1.9.0                              
## [104] pbmcapply_1.5.1                           
## [105] pbapply_1.7-2                             
## [106] patchwork_1.3.0                           
## [107] parallelly_1.38.0                         
## [108] openssl_2.2.2                             
## [109] nnet_7.3-19                               
## [110] nloptr_2.1.1                              
## [111] munsell_0.5.1                             
## [112] minqa_1.2.8                               
## [113] miniUI_0.1.1.1                            
## [114] mime_0.12                                 
## [115] mgcv_1.9-1                                
## [116] nlme_3.1-166                              
## [117] metapod_1.12.0                            
## [118] memoise_2.0.1                             
## [119] locfit_1.5-9.10                           
## [120] lmtest_0.9-40                             
## [121] zoo_1.8-12                                
## [122] lme4_1.1-35.5                             
## [123] listenv_0.9.1                             
## [124] lifecycle_1.0.4                           
## [125] leidenbase_0.1.31                         
## [126] leiden_0.4.3.1                            
## [127] lazyeval_0.2.2                            
## [128] lattice_0.22-6                            
## [129] later_1.3.2                               
## [130] lambda.r_1.2.4                            
## [131] labeling_0.4.3                            
## [132] knitr_1.48                                
## [133] jsonlite_1.8.9                            
## [134] jquerylib_0.1.4                           
## [135] isoband_0.2.7                             
## [136] irlba_2.3.5.1                             
## [137] ini_0.3.1                                 
## [138] ica_1.0-3                                 
## [139] httr2_1.0.5                               
## [140] httr_1.4.7                                
## [141] httpuv_1.6.15                             
## [142] htmlwidgets_1.6.4                         
## [143] htmltools_0.5.8.1                         
## [144] hms_1.1.3                                 
## [145] highr_0.11                                
## [146] here_1.0.1                                
## [147] grr_0.9.5                                 
## [148] gplots_3.2.0                              
## [149] goftest_1.2-3                             
## [150] glue_1.8.0                                
## [151] globals_0.16.3                            
## [152] gitcreds_0.1.2                            
## [153] gh_1.4.1                                  
## [154] ggrastr_1.0.2                             
## [155] ggbeeswarm_0.7.2                          
## [156] gert_2.1.4                                
## [157] generics_0.1.3                            
## [158] future.apply_1.11.3                       
## [159] futile.options_1.0.1                      
## [160] futile.logger_1.4.3                       
## [161] furrr_0.3.1                               
## [162] future_1.34.0                             
## [163] fs_1.6.4                                  
## [164] formatR_1.14                              
## [165] foreign_0.8-86                            
## [166] fontawesome_0.5.2                         
## [167] fitdistrplus_1.2-1                        
## [168] survival_3.7-0                            
## [169] fastmap_1.2.0                             
## [170] fastDummies_1.7.4                         
## [171] farver_2.1.2                              
## [172] fansi_1.0.6                               
## [173] evaluate_1.0.1                            
## [174] ellipsis_0.3.2                            
## [175] edgeR_4.2.2                               
## [176] limma_3.60.6                              
## [177] e1071_1.7-16                              
## [178] dqrng_0.4.1                               
## [179] dplyr_1.1.4                               
## [180] downlit_0.4.4                             
## [181] dotCall64_1.2                             
## [182] doParallel_1.0.17                         
## [183] iterators_1.0.14                          
## [184] foreach_1.5.2                             
## [185] digest_0.6.37                             
## [186] diffobj_0.3.5                             
## [187] desc_1.4.3                                
## [188] deldir_2.0-4                              
## [189] curl_5.2.3                                
## [190] crosstalk_1.2.1                           
## [191] credentials_2.0.2                         
## [192] crayon_1.5.3                              
## [193] cpp11_0.5.0                               
## [194] cowplot_1.1.3                             
## [195] commonmark_1.9.2                          
## [196] colorspace_2.1-1                          
## [197] codetools_0.2-20                          
## [198] cluster_2.1.6                             
## [199] clue_0.3-65                               
## [200] clipr_0.8.0                               
## [201] cli_3.6.3                                 
## [202] classInt_0.4-10                           
## [203] class_7.3-22                              
## [204] callr_3.7.6                               
## [205] cachem_1.1.0                              
## [206] caTools_1.18.3                            
## [207] bslib_0.8.0                               
## [208] brio_1.1.5                                
## [209] brew_1.0-10                               
## [210] boot_1.3-30                               
## [211] bluster_1.14.0                            
## [212] blob_1.2.4                                
## [213] bitops_1.0-9                              
## [214] bit64_4.5.2                               
## [215] bit_4.5.0                                 
## [216] biglm_0.9-3                               
## [217] beeswarm_0.4.0                            
## [218] beachmat_2.20.0                           
## [219] batchelor_1.20.0                          
## [220] base64enc_0.1-3                           
## [221] assertthat_0.2.1                          
## [222] askpass_1.2.1                             
## [223] annotate_1.82.0                           
## [224] XML_3.99-0.17                             
## [225] UCSC.utils_1.0.0                          
## [226] TFMPvalue_0.0.9                           
## [227] TFBSTools_1.42.0                          
## [228] ScaledMatrix_1.12.0                       
## [229] Rhtslib_3.0.0                             
## [230] RhpcBLASctl_0.23-42                       
## [231] Rhdf5lib_1.26.0                           
## [232] ResidualMatrix_1.14.1                     
## [233] RcppTOML_0.2.2                            
## [234] RcppProgress_0.4.2                        
## [235] RcppHNSW_0.6.0                            
## [236] RcppEigen_0.3.4.0.2                       
## [237] RcppAnnoy_0.0.22                          
## [238] RSpectra_0.16-2                           
## [239] RSQLite_2.3.7                             
## [240] ROCR_1.0-11                               
## [241] RCurl_1.98-1.16                           
## [242] RColorBrewer_1.1-3                        
## [243] RANN_2.6.2                                
## [244] R6_2.5.1                                  
## [245] R.utils_2.12.3                            
## [246] R.oo_1.26.0                               
## [247] R.methodsS3_1.8.2                         
## [248] MASS_7.3-61                               
## [249] KernSmooth_2.23-24                        
## [250] KEGGREST_1.44.1                           
## [251] HDF5Array_1.32.1                          
## [252] GlobalOptions_0.1.2                       
## [253] GetoptLong_1.0.5                          
## [254] GenomicAlignments_1.40.0                  
## [255] Rsamtools_2.20.0                          
## [256] GenomeInfoDbData_1.2.12                   
## [257] GO.db_3.19.1                              
## [258] FNN_1.1.4.1                               
## [259] DirichletMultinomial_1.46.0               
## [260] DelayedMatrixStats_1.26.0                 
## [261] DelayedArray_0.30.1                       
## [262] SparseArray_1.4.8                         
## [263] S4Arrays_1.4.1                            
## [264] abind_1.4-8                               
## [265] DT_0.33                                   
## [266] DBI_1.2.3                                 
## [267] Cairo_1.6-2                               
## [268] CNEr_1.40.0                               
## [269] BiocVersion_3.19.1                        
## [270] BiocSingular_1.20.0                       
## [271] BiocParallel_1.38.0                       
## [272] BiocNeighbors_1.22.0                      
## [273] BiocManager_1.30.25                       
## [274] BH_1.84.0-0                               
## [275] EnsDb.Hsapiens.v86_2.99.0                 
## [276] ensembldb_2.28.1                          
## [277] AnnotationFilter_1.28.0                   
## [278] BSgenome.Hsapiens.UCSC.hg38_1.4.5         
## [279] slingshot_2.12.0                          
## [280] TrajectoryUtils_1.12.0                    
## [281] princurve_2.1.6                           
## [282] monocle3_1.3.7                            
## [283] chromVAR_1.26.0                           
## [284] ggseqlogo_0.2                             
## [285] chromVARmotifs_0.2.0                      
## [286] motifmatchr_1.26.0                        
## [287] presto_1.0.0                              
## [288] ggrepel_0.9.6                             
## [289] hexbin_1.28.4                             
## [290] circlize_0.4.16                           
## [291] ComplexHeatmap_2.20.0                     
## [292] Rtsne_0.17                                
## [293] igraph_2.1.1                              
## [294] scran_1.32.0                              
## [295] scuttle_1.14.0                            
## [296] SingleCellExperiment_1.26.0               
## [297] pheatmap_1.0.12                           
## [298] harmony_1.2.1                             
## [299] uwot_0.2.2                                
## [300] ggridges_0.5.6                            
## [301] BSgenome.Hsapiens.UCSC.hg19_1.4.3         
## [302] nabor_0.5.0                               
## [303] Seurat_5.1.0                              
## [304] SeuratObject_5.0.2                        
## [305] sp_2.1-4                                  
## [306] pdftools_3.4.1                            
## [307] org.Dm.eg.db_3.19.1                       
## [308] TxDb.Dmelanogaster.UCSC.dm6.ensGene_3.12.0
## [309] GenomicFeatures_1.56.0                    
## [310] AnnotationDbi_1.66.0                      
## [311] BSgenome.Dmelanogaster.UCSC.dm6_1.4.1     
## [312] BSgenome_1.72.0                           
## [313] rtracklayer_1.64.0                        
## [314] BiocIO_1.14.0                             
## [315] Biostrings_2.72.1                         
## [316] XVector_0.44.0                            
## [317] rhdf5_2.48.0                              
## [318] SummarizedExperiment_1.34.0               
## [319] Biobase_2.64.0                            
## [320] RcppArmadillo_14.0.2-1                    
## [321] Rcpp_1.0.13                               
## [322] Matrix_1.7-1                              
## [323] GenomicRanges_1.56.2                      
## [324] GenomeInfoDb_1.40.1                       
## [325] IRanges_2.38.1                            
## [326] S4Vectors_0.42.1                          
## [327] BiocGenerics_0.50.0                       
## [328] sparseMatrixStats_1.16.0                  
## [329] MatrixGenerics_1.16.0                     
## [330] matrixStats_1.4.1                         
## [331] data.table_1.16.2                         
## [332] stringr_1.5.1                             
## [333] plyr_1.8.9                                
## [334] magrittr_2.0.3                            
## [335] ggplot2_3.5.1                             
## [336] gtable_0.3.6                              
## [337] gtools_3.9.5                              
## [338] gridExtra_2.3                             
## [339] devtools_2.4.5                            
## [340] usethis_3.0.0                             
## [341] ArchR_1.0.3                               
## 
## loaded via a namespace (and not attached):
## [1] ProtGenerics_1.36.0 tools_4.4.1         bookdown_0.41      
## [4] qpdf_1.3.4          splines_4.4.1       compiler_4.4.1     
## [7] svglite_2.1.3
```

Example 6 (r):
```r
sessionInfo()
## R version 4.4.1 (2024-06-14)
## Platform: x86_64-pc-linux-gnu
## Running under: Ubuntu 22.04.5 LTS
## 
## Matrix products: default
## BLAS:   /usr/lib/x86_64-linux-gnu/openblas-pthread/libblas.so.3 
## LAPACK: /usr/lib/x86_64-linux-gnu/openblas-pthread/libopenblasp-r0.3.20.so;  LAPACK version 3.10.0
## 
## Random number generation:
##  RNG:     L'Ecuyer-CMRG 
##  Normal:  Inversion 
##  Sample:  Rejection 
##  
## locale:
##  [1] LC_CTYPE=en_US.UTF-8       LC_NUMERIC=C              
##  [3] LC_TIME=en_US.UTF-8        LC_COLLATE=en_US.UTF-8    
##  [5] LC_MONETARY=en_US.UTF-8    LC_MESSAGES=en_US.UTF-8   
##  [7] LC_PAPER=en_US.UTF-8       LC_NAME=C                 
##  [9] LC_ADDRESS=C               LC_TELEPHONE=C            
## [11] LC_MEASUREMENT=en_US.UTF-8 LC_IDENTIFICATION=C       
## 
## time zone: Etc/UTC
## tzcode source: system (glibc)
## 
## attached base packages:
##  [1] parallel  stats4    grid      stats     graphics  grDevices utils    
##  [8] datasets  methods   base     
## 
## other attached packages:
##   [1] zlibbioc_1.50.0                           
##   [2] zip_2.3.1                                 
##   [3] yaml_2.3.10                               
##   [4] xtable_1.8-4                              
##   [5] xopen_1.0.1                               
##   [6] xml2_1.3.6                                
##   [7] xfun_0.48                                 
##   [8] wk_0.9.4                                  
##   [9] withr_3.0.2                               
##  [10] whisker_0.4.1                             
##  [11] warp_0.2.1                                
##  [12] waldo_0.5.3                               
##  [13] vroom_1.6.5                               
##  [14] viridis_0.6.5                             
##  [15] viridisLite_0.4.2                         
##  [16] vipor_0.4.7                               
##  [17] vctrs_0.6.5                               
##  [18] utf8_1.2.4                                
##  [19] urlchecker_1.0.1                          
##  [20] units_0.8-5                               
##  [21] tzdb_0.4.0                                
##  [22] tinytex_0.53                              
##  [23] tidyselect_1.2.1                          
##  [24] tidyr_1.3.1                               
##  [25] tibble_3.2.1                              
##  [26] textshaping_0.4.0                         
##  [27] testthat_3.2.1.1                          
##  [28] systemfonts_1.1.0                         
##  [29] sys_3.4.3                                 
##  [30] stringi_1.8.4                             
##  [31] statmod_1.5.0                             
##  [32] speedglm_0.3-5                            
##  [33] spdep_1.3-6                               
##  [34] spatstat.utils_3.1-0                      
##  [35] spatstat.sparse_3.1-0                     
##  [36] tensor_1.5                                
##  [37] spatstat.explore_3.3-3                    
##  [38] spatstat.random_3.3-2                     
##  [39] spatstat.geom_3.3-3                       
##  [40] spatstat.univar_3.0-1                     
##  [41] spatstat.data_3.1-2                       
##  [42] spatial_7.3-17                            
##  [43] spam_2.11-0                               
##  [44] spData_2.3.3                              
##  [45] sourcetools_0.1.7-1                       
##  [46] snow_0.4-4                                
##  [47] slider_0.3.2                              
##  [48] slam_0.1-54                               
##  [49] sitmo_2.0.2                               
##  [50] shiny_1.9.1                               
##  [51] shape_1.4.6.1                             
##  [52] sf_1.0-18                                 
##  [53] sessioninfo_1.2.2                         
##  [54] seqLogo_1.70.0                            
##  [55] sctransform_0.4.1                         
##  [56] scattermore_1.2                           
##  [57] scales_1.3.0                              
##  [58] sass_0.4.9                                
##  [59] s2_1.1.7                                  
##  [60] rversions_2.1.2                           
##  [61] rsvd_1.0.5                                
##  [62] rstudioapi_0.17.1                         
##  [63] rsample_1.2.1                             
##  [64] rprojroot_2.0.4                           
##  [65] rpart_4.1.23                              
##  [66] roxygen2_7.3.2                            
##  [67] rmarkdown_2.28                            
##  [68] rlang_1.1.4                               
##  [69] rjson_0.2.23                              
##  [70] rhdf5filters_1.16.0                       
##  [71] reticulate_1.39.0                         
##  [72] restfulr_0.0.15                           
##  [73] reshape2_1.4.4                            
##  [74] renv_1.0.11.9000                          
##  [75] remotes_2.5.0                             
##  [76] rematch2_2.1.2                            
##  [77] readr_2.1.5                               
##  [78] rcmdcheck_1.4.0                           
##  [79] rappdirs_0.3.3                            
##  [80] ragg_1.3.3                                
##  [81] pwalign_1.0.0                             
##  [82] purrr_1.0.2                               
##  [83] pscl_1.5.9                                
##  [84] ps_1.8.1                                  
##  [85] proxy_0.4-27                              
##  [86] promises_1.3.0                            
##  [87] progressr_0.15.0                          
##  [88] progress_1.2.3                            
##  [89] profvis_0.4.0                             
##  [90] processx_3.8.4                            
##  [91] prettyunits_1.2.0                         
##  [92] praise_1.0.0                              
##  [93] pracma_2.4.4                              
##  [94] poweRlaw_0.80.0                           
##  [95] polyclip_1.10-7                           
##  [96] png_0.1-8                                 
##  [97] plotly_4.10.4                             
##  [98] plogr_0.2.0                               
##  [99] pkgload_1.4.0                             
## [100] pkgdown_2.1.1                             
## [101] pkgconfig_2.0.3                           
## [102] pkgbuild_1.4.5                            
## [103] pillar_1.9.0                              
## [104] pbmcapply_1.5.1                           
## [105] pbapply_1.7-2                             
## [106] patchwork_1.3.0                           
## [107] parallelly_1.38.0                         
## [108] openssl_2.2.2                             
## [109] nnet_7.3-19                               
## [110] nloptr_2.1.1                              
## [111] munsell_0.5.1                             
## [112] minqa_1.2.8                               
## [113] miniUI_0.1.1.1                            
## [114] mime_0.12                                 
## [115] mgcv_1.9-1                                
## [116] nlme_3.1-166                              
## [117] metapod_1.12.0                            
## [118] memoise_2.0.1                             
## [119] locfit_1.5-9.10                           
## [120] lmtest_0.9-40                             
## [121] zoo_1.8-12                                
## [122] lme4_1.1-35.5                             
## [123] listenv_0.9.1                             
## [124] lifecycle_1.0.4                           
## [125] leidenbase_0.1.31                         
## [126] leiden_0.4.3.1                            
## [127] lazyeval_0.2.2                            
## [128] lattice_0.22-6                            
## [129] later_1.3.2                               
## [130] lambda.r_1.2.4                            
## [131] labeling_0.4.3                            
## [132] knitr_1.48                                
## [133] jsonlite_1.8.9                            
## [134] jquerylib_0.1.4                           
## [135] isoband_0.2.7                             
## [136] irlba_2.3.5.1                             
## [137] ini_0.3.1                                 
## [138] ica_1.0-3                                 
## [139] httr2_1.0.5                               
## [140] httr_1.4.7                                
## [141] httpuv_1.6.15                             
## [142] htmlwidgets_1.6.4                         
## [143] htmltools_0.5.8.1                         
## [144] hms_1.1.3                                 
## [145] highr_0.11                                
## [146] here_1.0.1                                
## [147] grr_0.9.5                                 
## [148] gplots_3.2.0                              
## [149] goftest_1.2-3                             
## [150] glue_1.8.0                                
## [151] globals_0.16.3                            
## [152] gitcreds_0.1.2                            
## [153] gh_1.4.1                                  
## [154] ggrastr_1.0.2                             
## [155] ggbeeswarm_0.7.2                          
## [156] gert_2.1.4                                
## [157] generics_0.1.3                            
## [158] future.apply_1.11.3                       
## [159] futile.options_1.0.1                      
## [160] futile.logger_1.4.3                       
## [161] furrr_0.3.1                               
## [162] future_1.34.0                             
## [163] fs_1.6.4                                  
## [164] formatR_1.14                              
## [165] foreign_0.8-86                            
## [166] fontawesome_0.5.2                         
## [167] fitdistrplus_1.2-1                        
## [168] survival_3.7-0                            
## [169] fastmap_1.2.0                             
## [170] fastDummies_1.7.4                         
## [171] farver_2.1.2                              
## [172] fansi_1.0.6                               
## [173] evaluate_1.0.1                            
## [174] ellipsis_0.3.2                            
## [175] edgeR_4.2.2                               
## [176] limma_3.60.6                              
## [177] e1071_1.7-16                              
## [178] dqrng_0.4.1                               
## [179] dplyr_1.1.4                               
## [180] downlit_0.4.4                             
## [181] dotCall64_1.2                             
## [182] doParallel_1.0.17                         
## [183] iterators_1.0.14                          
## [184] foreach_1.5.2                             
## [185] digest_0.6.37                             
## [186] diffobj_0.3.5                             
## [187] desc_1.4.3                                
## [188] deldir_2.0-4                              
## [189] curl_5.2.3                                
## [190] crosstalk_1.2.1                           
## [191] credentials_2.0.2                         
## [192] crayon_1.5.3                              
## [193] cpp11_0.5.0                               
## [194] cowplot_1.1.3                             
## [195] commonmark_1.9.2                          
## [196] colorspace_2.1-1                          
## [197] codetools_0.2-20                          
## [198] cluster_2.1.6                             
## [199] clue_0.3-65                               
## [200] clipr_0.8.0                               
## [201] cli_3.6.3                                 
## [202] classInt_0.4-10                           
## [203] class_7.3-22                              
## [204] callr_3.7.6                               
## [205] cachem_1.1.0                              
## [206] caTools_1.18.3                            
## [207] bslib_0.8.0                               
## [208] brio_1.1.5                                
## [209] brew_1.0-10                               
## [210] boot_1.3-30                               
## [211] bluster_1.14.0                            
## [212] blob_1.2.4                                
## [213] bitops_1.0-9                              
## [214] bit64_4.5.2                               
## [215] bit_4.5.0                                 
## [216] biglm_0.9-3                               
## [217] beeswarm_0.4.0                            
## [218] beachmat_2.20.0                           
## [219] batchelor_1.20.0                          
## [220] base64enc_0.1-3                           
## [221] assertthat_0.2.1                          
## [222] askpass_1.2.1                             
## [223] annotate_1.82.0                           
## [224] XML_3.99-0.17                             
## [225] UCSC.utils_1.0.0                          
## [226] TFMPvalue_0.0.9                           
## [227] TFBSTools_1.42.0                          
## [228] ScaledMatrix_1.12.0                       
## [229] Rhtslib_3.0.0                             
## [230] RhpcBLASctl_0.23-42                       
## [231] Rhdf5lib_1.26.0                           
## [232] ResidualMatrix_1.14.1                     
## [233] RcppTOML_0.2.2                            
## [234] RcppProgress_0.4.2                        
## [235] RcppHNSW_0.6.0                            
## [236] RcppEigen_0.3.4.0.2                       
## [237] RcppAnnoy_0.0.22                          
## [238] RSpectra_0.16-2                           
## [239] RSQLite_2.3.7                             
## [240] ROCR_1.0-11                               
## [241] RCurl_1.98-1.16                           
## [242] RColorBrewer_1.1-3                        
## [243] RANN_2.6.2                                
## [244] R6_2.5.1                                  
## [245] R.utils_2.12.3                            
## [246] R.oo_1.26.0                               
## [247] R.methodsS3_1.8.2                         
## [248] MASS_7.3-61                               
## [249] KernSmooth_2.23-24                        
## [250] KEGGREST_1.44.1                           
## [251] HDF5Array_1.32.1                          
## [252] GlobalOptions_0.1.2                       
## [253] GetoptLong_1.0.5                          
## [254] GenomicAlignments_1.40.0                  
## [255] Rsamtools_2.20.0                          
## [256] GenomeInfoDbData_1.2.12                   
## [257] GO.db_3.19.1                              
## [258] FNN_1.1.4.1                               
## [259] DirichletMultinomial_1.46.0               
## [260] DelayedMatrixStats_1.26.0                 
## [261] DelayedArray_0.30.1                       
## [262] SparseArray_1.4.8                         
## [263] S4Arrays_1.4.1                            
## [264] abind_1.4-8                               
## [265] DT_0.33                                   
## [266] DBI_1.2.3                                 
## [267] Cairo_1.6-2                               
## [268] CNEr_1.40.0                               
## [269] BiocVersion_3.19.1                        
## [270] BiocSingular_1.20.0                       
## [271] BiocParallel_1.38.0                       
## [272] BiocNeighbors_1.22.0                      
## [273] BiocManager_1.30.25                       
## [274] BH_1.84.0-0                               
## [275] EnsDb.Hsapiens.v86_2.99.0                 
## [276] ensembldb_2.28.1                          
## [277] AnnotationFilter_1.28.0                   
## [278] BSgenome.Hsapiens.UCSC.hg38_1.4.5         
## [279] slingshot_2.12.0                          
## [280] TrajectoryUtils_1.12.0                    
## [281] princurve_2.1.6                           
## [282] monocle3_1.3.7                            
## [283] chromVAR_1.26.0                           
## [284] ggseqlogo_0.2                             
## [285] chromVARmotifs_0.2.0                      
## [286] motifmatchr_1.26.0                        
## [287] presto_1.0.0                              
## [288] ggrepel_0.9.6                             
## [289] hexbin_1.28.4                             
## [290] circlize_0.4.16                           
## [291] ComplexHeatmap_2.20.0                     
## [292] Rtsne_0.17                                
## [293] igraph_2.1.1                              
## [294] scran_1.32.0                              
## [295] scuttle_1.14.0                            
## [296] SingleCellExperiment_1.26.0               
## [297] pheatmap_1.0.12                           
## [298] harmony_1.2.1                             
## [299] uwot_0.2.2                                
## [300] ggridges_0.5.6                            
## [301] BSgenome.Hsapiens.UCSC.hg19_1.4.3         
## [302] nabor_0.5.0                               
## [303] Seurat_5.1.0                              
## [304] SeuratObject_5.0.2                        
## [305] sp_2.1-4                                  
## [306] pdftools_3.4.1                            
## [307] org.Dm.eg.db_3.19.1                       
## [308] TxDb.Dmelanogaster.UCSC.dm6.ensGene_3.12.0
## [309] GenomicFeatures_1.56.0                    
## [310] AnnotationDbi_1.66.0                      
## [311] BSgenome.Dmelanogaster.UCSC.dm6_1.4.1     
## [312] BSgenome_1.72.0                           
## [313] rtracklayer_1.64.0                        
## [314] BiocIO_1.14.0                             
## [315] Biostrings_2.72.1                         
## [316] XVector_0.44.0                            
## [317] rhdf5_2.48.0                              
## [318] SummarizedExperiment_1.34.0               
## [319] Biobase_2.64.0                            
## [320] RcppArmadillo_14.0.2-1                    
## [321] Rcpp_1.0.13                               
## [322] Matrix_1.7-1                              
## [323] GenomicRanges_1.56.2                      
## [324] GenomeInfoDb_1.40.1                       
## [325] IRanges_2.38.1                            
## [326] S4Vectors_0.42.1                          
## [327] BiocGenerics_0.50.0                       
## [328] sparseMatrixStats_1.16.0                  
## [329] MatrixGenerics_1.16.0                     
## [330] matrixStats_1.4.1                         
## [331] data.table_1.16.2                         
## [332] stringr_1.5.1                             
## [333] plyr_1.8.9                                
## [334] magrittr_2.0.3                            
## [335] ggplot2_3.5.1                             
## [336] gtable_0.3.6                              
## [337] gtools_3.9.5                              
## [338] gridExtra_2.3                             
## [339] devtools_2.4.5                            
## [340] usethis_3.0.0                             
## [341] ArchR_1.0.3                               
## 
## loaded via a namespace (and not attached):
## [1] ProtGenerics_1.36.0 tools_4.4.1         bookdown_0.41      
## [4] qpdf_1.3.4          splines_4.4.1       compiler_4.4.1     
## [7] svglite_2.1.3
```

---

## Correlate Matrices within an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_correlateMatrices.html

**Contents:**
- Correlate Matrices within an ArchRProject
- Arguments
- Examples

This function will correlate 2 matrices within an ArchRProject by name matching.

An ArchRProject object.

A character describing the first matrix to use. See getAvailableMatrices for valid options.

A character describing the second matrix to use. See getAvailableMatrices for valid options.

A character vector describing which seqnames to use in matrix 1.

A character vector describing which seqnames to use in matrix 2.

A character vector describing how to filter names in matrix 1. Options include "underscore", "dash", "numeric" and "dot". The string portion prior to these will be kept.

A character vector describing how to filter names in matrix 2. Options include "underscore", "dash", "numeric" and "dot". The string portion prior to these will be kept.

A boolean describing whether to log2 normalize matrix 1.

A boolean describing whether to log2 normalize matrix 2.

The name of the reducedDims object (i.e. "IterativeLSI") to use from the designated ArchRProject.

A vector containing the dimensions from the reducedDims object to use in computing the embedding.

A boolean value that indicates whether to z-score the reduced dimensions for each cell. This is useful for minimizing the contribution of strong biases (dominating early PCs) and lowly abundant populations. However, this may lead to stronger sample-specific biases since it is over-weighting latent PCs. If set to NULL this will scale the dimensions based on the value of scaleDims when the reducedDims were originally created during dimensionality reduction. This idea was introduced by Timothy Stuart.

A numeric cutoff for the correlation of each dimension to the sequencing depth. If the dimension has a correlation to sequencing depth that is greater than the corCutOff, it will be excluded from analysis.

The number of k-nearest neighbors to use for creating single-cell groups for correlation analyses.

The number of k-nearest neighbor groupings to test for passing the supplied overlapCutoff.

The maximum allowable overlap between the current group and all previous groups to permit the current group be added to the group list during k-nearest neighbor calculations.

A number to be used as the seed for random number generation required in knn determination. It is recommended to keep track of the seed used so that you can reproduce results downstream.

The number of threads to be used for parallel computing.

A boolean value that determines whether standard output should be printed.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
correlateMatrices.Rd
```

Example 2 (unknown):
```unknown
correlateMatrices(
  ArchRProj = NULL,
  useMatrix1 = NULL,
  useMatrix2 = NULL,
  useSeqnames1 = NULL,
  useSeqnames2 = NULL,
  removeFromName1 = c("underscore", "dash"),
  removeFromName2 = c("underscore", "dash"),
  log2Norm1 = TRUE,
  log2Norm2 = TRUE,
  reducedDims = "IterativeLSI",
  dimsToUse = 1:30,
  scaleDims = NULL,
  corCutOff = 0.75,
  k = 100,
  knnIteration = 500,
  overlapCutoff = 0.8,
  seed = 1,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("correlateMatrices")
)
```

Example 3 (r):
```r
correlateMatrices(
  ArchRProj = NULL,
  useMatrix1 = NULL,
  useMatrix2 = NULL,
  useSeqnames1 = NULL,
  useSeqnames2 = NULL,
  removeFromName1 = c("underscore", "dash"),
  removeFromName2 = c("underscore", "dash"),
  log2Norm1 = TRUE,
  log2Norm2 = TRUE,
  reducedDims = "IterativeLSI",
  dimsToUse = 1:30,
  scaleDims = NULL,
  corCutOff = 0.75,
  k = 100,
  knnIteration = 500,
  overlapCutoff = 0.8,
  seed = 1,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("correlateMatrices")
)
```

Example 4 (r):
```r
correlateMatrices(
  ArchRProj = NULL,
  useMatrix1 = NULL,
  useMatrix2 = NULL,
  useSeqnames1 = NULL,
  useSeqnames2 = NULL,
  removeFromName1 = c("underscore", "dash"),
  removeFromName2 = c("underscore", "dash"),
  log2Norm1 = TRUE,
  log2Norm2 = TRUE,
  reducedDims = "IterativeLSI",
  dimsToUse = 1:30,
  scaleDims = NULL,
  corCutOff = 0.75,
  k = 100,
  knnIteration = 500,
  overlapCutoff = 0.8,
  seed = 1,
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("correlateMatrices")
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
getAvailableMatrices
```

Example 7 (unknown):
```unknown
getAvailableMatrices
```

Example 8 (unknown):
```unknown
reducedDims
```

Example 9 (unknown):
```unknown
ArchRProject
```

Example 10 (unknown):
```unknown
reducedDims
```

Example 11 (unknown):
```unknown
reducedDims
```

Example 12 (unknown):
```unknown
overlapCutoff
```

Example 13 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Correlate Matrices
dfCor <- correlateMatrices(
  ArchRProj = proj, 
  useMatrix1 = "GeneScoreMatrix", 
  useMatrix2 = "GeneIntegrationMatrix",
  dimsToUse = 1:5,
  k = 20
)
```

Example 14 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Correlate Matrices
dfCor <- correlateMatrices(
  ArchRProj = proj, 
  useMatrix1 = "GeneScoreMatrix", 
  useMatrix2 = "GeneIntegrationMatrix",
  dimsToUse = 1:5,
  k = 20
)
```

Example 15 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Correlate Matrices
dfCor <- correlateMatrices(
  ArchRProj = proj, 
  useMatrix1 = "GeneScoreMatrix", 
  useMatrix2 = "GeneIntegrationMatrix",
  dimsToUse = 1:5,
  k = 20
)
```

---

## Add Harmony Batch Corrected Reduced Dims to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addHarmony.html

**Contents:**
- Add Harmony Batch Corrected Reduced Dims to an ArchRProject
- Arguments
- Examples

This function will add the Harmony batch-corrected reduced dimensions to an ArchRProject.

An ArchRProject object containing the dimensionality reduction matrix passed by reducedDims.

The name of the reducedDims object (i.e. "IterativeLSI") to retrieve from the designated ArchRProject.

A vector containing the dimensions from the reducedDims object to use in clustering.

A boolean that indicates whether to z-score the reduced dimensions for each cell. This is useful forminimizing the contribution of strong biases (dominating early PCs) and lowly abundant populations. However, this may lead to stronger sample-specific biases since it is over-weighting latent PCs. If set to NULL this will scale the dimensions based on the value of scaleDims when the reducedDims were originally created during dimensionality reduction. This idea was introduced by Timothy Stuart.

A numeric cutoff for the correlation of each dimension to the sequencing depth. If the dimension has a correlation to sequencing depth that is greater than the corCutOff, it will be excluded from analysis.

The name to store harmony output as a reducedDims in the ArchRProject object.

The name of the column in cellColData to use for grouping cells together for vars in harmony batch correction. The value of groupBy is passed to the vars_use parameter in harmony::HarmonyMatrix(). When run through ArchR, this parameter defines which variables to correct for during batch correction. See harmony::HarmonyMatrix() for more information.

A boolean value indicating whether to use verbose output during execution of this function. Can be set to FALSE for a cleaner output.

A boolean value that indicates whether or not to overwrite data in a given column when the value passed to name already exists as a column name in cellColData.

Additional arguments to be provided to harmony::HarmonyMatrix

**Examples:**

Example 1 (unknown):
```unknown
addHarmony.Rd
```

Example 2 (unknown):
```unknown
addHarmony(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  name = "Harmony",
  groupBy = "Sample",
  verbose = TRUE,
  force = FALSE,
  ...
)
```

Example 3 (r):
```r
addHarmony(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  name = "Harmony",
  groupBy = "Sample",
  verbose = TRUE,
  force = FALSE,
  ...
)
```

Example 4 (r):
```r
addHarmony(
  ArchRProj = NULL,
  reducedDims = "IterativeLSI",
  dimsToUse = NULL,
  scaleDims = NULL,
  corCutOff = 0.75,
  name = "Harmony",
  groupBy = "Sample",
  verbose = TRUE,
  force = FALSE,
  ...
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
reducedDims
```

Example 8 (unknown):
```unknown
ArchRProject
```

Example 9 (unknown):
```unknown
reducedDims
```

Example 10 (unknown):
```unknown
reducedDims
```

Example 11 (unknown):
```unknown
reducedDims
```

Example 12 (unknown):
```unknown
ArchRProject
```

Example 13 (unknown):
```unknown
cellColData
```

Example 14 (unknown):
```unknown
harmony::HarmonyMatrix()
```

Example 15 (unknown):
```unknown
harmony::HarmonyMatrix()
```

Example 16 (unknown):
```unknown
cellColData
```

Example 17 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Confounder
proj <- addCellColData(proj, data = proj$TSSEnrichment > 10, name = "TSSQC", cells = getCellNames(proj))

# Run Harmony
proj <- addHarmony(proj, groupBy = "TSSQC")
```

Example 18 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Confounder
proj <- addCellColData(proj, data = proj$TSSEnrichment > 10, name = "TSSQC", cells = getCellNames(proj))

# Run Harmony
proj <- addHarmony(proj, groupBy = "TSSQC")
```

Example 19 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Confounder
proj <- addCellColData(proj, data = proj$TSSEnrichment > 10, name = "TSSQC", cells = getCellNames(proj))

# Run Harmony
proj <- addHarmony(proj, groupBy = "TSSQC")
```

---

## Get the exons from an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getExons.html

**Contents:**
- Get the exons from an ArchRProject
- Arguments
- Examples

This function gets the exons coordinates as a GRanges object from the geneAnnotation of a given ArchRProject.

An ArchRProject object.

A character vector containing the gene symbols for the genes where exons should be extracted.

**Examples:**

Example 1 (unknown):
```unknown
getExons.Rd
```

Example 2 (unknown):
```unknown
getExons(ArchRProj = NULL, symbols = NULL)
```

Example 3 (r):
```r
getExons(ArchRProj = NULL, symbols = NULL)
```

Example 4 (r):
```r
getExons(ArchRProj = NULL, symbols = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Exons in ArchRProj
getExons(proj)

# Get Exons globally
getExons()
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Exons in ArchRProj
getExons(proj)

# Get Exons globally
getExons()
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Exons in ArchRProj
getExons(proj)

# Get Exons globally
getExons()
```

---

## Get chromLengths from ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getChromLengths.html

**Contents:**
- Get chromLengths from ArchRProject
- Arguments
- Examples

This function gets the chromosome lengths as a vector from the genomeAnnotation of a given ArchRProject.

An ArchRProject object.

**Examples:**

Example 1 (unknown):
```unknown
getChromLengths.Rd
```

Example 2 (unknown):
```unknown
getChromLengths(ArchRProj = NULL)
```

Example 3 (r):
```r
getChromLengths(ArchRProj = NULL)
```

Example 4 (r):
```r
getChromLengths(ArchRProj = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get chromLengths in ArchRProj
getChromLengths(proj)

# Get chromLengths loaded globally
getChromLengths()
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get chromLengths in ArchRProj
getChromLengths(proj)

# Get chromLengths loaded globally
getChromLengths()
```

Example 8 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get chromLengths in ArchRProj
getChromLengths(proj)

# Get chromLengths loaded globally
getChromLengths()
```

---

## Add a Reproducible Peak Set to an ArchRProject

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addReproduciblePeakSet.html

**Contents:**
- Add a Reproducible Peak Set to an ArchRProject
- Arguments
- Examples

This function will get insertions from coverage files, call peaks, and merge peaks to get a "Union Reproducible Peak Set".

An ArchRProject object.

The name of the column in cellColData to use for grouping cells together for peak calling.

The name of peak calling method to be used. Options include "Macs2" for using macs2 callpeak or "Tiles" for using a TileMatrix.

A string that indicates how peak reproducibility should be handled. This string is dynamic and can be a function of n where n is the number of samples being assessed. For example, reproducibility = "2" means at least 2 samples must have a peak call at this locus and reproducibility = "(n+1)/2" means that the majority of samples must have a peak call at this locus.

The upper limit of the number of peaks that can be identified per cell-grouping in groupBy. This is useful for controlling how many peaks can be called from cell groups with low cell numbers.

A numeric threshold for the maximum peaks to retain per group from groupBy in the union reproducible peak set.

The minimum allowable number of unique cells that was used to create the coverage files on which peaks are called. This is important to allow for exclusion of pseudo-bulk replicates derived from very low cell numbers.

A character vector containing the seqnames of the chromosomes that should be excluded from peak calling.

The full path to the MACS2 executable.

The genome size to be used for MACS2 peak calling (see MACS2 documentation). This is required if genome is not hg19, hg38, mm9, or mm10.

The number of basepairs to shift each Tn5 insertion. When combined with extsize this allows you to create proper fragments, centered at the Tn5 insertion site, for use with MACS2 (see MACS2 documentation).

The number of basepairs to extend the MACS2 fragment after shift has been applied. When combined with extsize this allows you to create proper fragments, centered at the Tn5 insertion site, for use with MACS2 (see MACS2 documentation).

The method to use for significance testing in MACS2. Options are "p" for p-value and "q" for q-value. When combined with cutOff this gives the method and significance threshold for peak calling (see MACS2 documentation).

The numeric significance cutOff for the testing method indicated by method (see MACS2 documentation).

A string of additional parameters to pass to MACS2 (see MACS2 documentation).

The number of basepairs to extend peak summits (in both directions) to obtain final fixed-width peaks. For example, extendSummits = 250 will create 501-bp fixed-width peaks from the 1-bp summits.

A vector of two integers specifying the distance in basepairs upstream and downstream of a TSS to be included as a promoter region. Peaks called within one of these regions will be annotated as a "promoter" peak. For example, promoterRegion = c(2000, 100) will annotate any peak within the region 2000 bp upstream and 100 bp downstream of a TSS as a "promoter" peak.

The genomeAnnotation (see createGenomeAnnotation()) to be used for generating peak metadata such as nucleotide information (GC content) or chromosome sizes.

The geneAnnotation (see createGeneAnnotation()) to be used for labeling peaks as "promoter", "exonic", etc.

A boolean describing whether to plot peak annotation results.

The number of threads to be used for parallel computing.

A list of parameters to be passed for biocparallel/batchtools parallel computing.

A boolean value indicating whether to force the reproducible peak set to be overwritten if it already exist in the given ArchRProject peakSet.

A boolean value that determines whether standard output includes verbose sections.

The path to a file to be used for logging ArchR output.

Additional parameters to be pass to addGroupCoverages() to get sample-guided pseudobulk cell-groupings. Only used for TileMatrix-based peak calling (not for MACS2). See addGroupCoverages() for more info.

**Examples:**

Example 1 (unknown):
```unknown
addReproduciblePeakSet.Rd
```

Example 2 (unknown):
```unknown
addReproduciblePeakSet(
  ArchRProj = NULL,
  groupBy = "Clusters",
  peakMethod = "Macs2",
  reproducibility = "2",
  peaksPerCell = 500,
  maxPeaks = 150000,
  minCells = 25,
  excludeChr = c("chrM", "chrY"),
  pathToMacs2 = if (tolower(peakMethod) == "macs2") findMacs2() else NULL,
  genomeSize = NULL,
  shift = -75,
  extsize = 150,
  method = if (tolower(peakMethod) == "macs2") "q" else "p",
  cutOff = 0.1,
  additionalParams = "--nomodel --nolambda",
  extendSummits = 250,
  promoterRegion = c(2000, 100),
  genomeAnnotation = getGenomeAnnotation(ArchRProj),
  geneAnnotation = getGeneAnnotation(ArchRProj),
  plot = TRUE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  force = FALSE,
  verbose = TRUE,
  logFile = createLogFile("addReproduciblePeakSet"),
  ...
)
```

Example 3 (r):
```r
addReproduciblePeakSet(
  ArchRProj = NULL,
  groupBy = "Clusters",
  peakMethod = "Macs2",
  reproducibility = "2",
  peaksPerCell = 500,
  maxPeaks = 150000,
  minCells = 25,
  excludeChr = c("chrM", "chrY"),
  pathToMacs2 = if (tolower(peakMethod) == "macs2") findMacs2() else NULL,
  genomeSize = NULL,
  shift = -75,
  extsize = 150,
  method = if (tolower(peakMethod) == "macs2") "q" else "p",
  cutOff = 0.1,
  additionalParams = "--nomodel --nolambda",
  extendSummits = 250,
  promoterRegion = c(2000, 100),
  genomeAnnotation = getGenomeAnnotation(ArchRProj),
  geneAnnotation = getGeneAnnotation(ArchRProj),
  plot = TRUE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  force = FALSE,
  verbose = TRUE,
  logFile = createLogFile("addReproduciblePeakSet"),
  ...
)
```

Example 4 (r):
```r
addReproduciblePeakSet(
  ArchRProj = NULL,
  groupBy = "Clusters",
  peakMethod = "Macs2",
  reproducibility = "2",
  peaksPerCell = 500,
  maxPeaks = 150000,
  minCells = 25,
  excludeChr = c("chrM", "chrY"),
  pathToMacs2 = if (tolower(peakMethod) == "macs2") findMacs2() else NULL,
  genomeSize = NULL,
  shift = -75,
  extsize = 150,
  method = if (tolower(peakMethod) == "macs2") "q" else "p",
  cutOff = 0.1,
  additionalParams = "--nomodel --nolambda",
  extendSummits = 250,
  promoterRegion = c(2000, 100),
  genomeAnnotation = getGenomeAnnotation(ArchRProj),
  geneAnnotation = getGeneAnnotation(ArchRProj),
  plot = TRUE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  force = FALSE,
  verbose = TRUE,
  logFile = createLogFile("addReproduciblePeakSet"),
  ...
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
reproducibility = "2"
```

Example 8 (unknown):
```unknown
reproducibility = "(n+1)/2"
```

Example 9 (unknown):
```unknown
extendSummits = 250
```

Example 10 (unknown):
```unknown
promoterRegion = c(2000, 100)
```

Example 11 (unknown):
```unknown
createGenomeAnnotation()
```

Example 12 (unknown):
```unknown
createGeneAnnotation()
```

Example 13 (unknown):
```unknown
ArchRProject
```

Example 14 (unknown):
```unknown
addGroupCoverages()
```

Example 15 (unknown):
```unknown
addGroupCoverages()
```

Example 16 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Add Peak Matrix Tiles
proj <- addReproduciblePeakSet(proj, peakMethod = "tiles")

# Add Peak Matrix Macs2 (Preferred)
proj <- addReproduciblePeakSet(proj, peakMethod = "macs2")
```

Example 17 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Peak Matrix Tiles
proj <- addReproduciblePeakSet(proj, peakMethod = "tiles")

# Add Peak Matrix Macs2 (Preferred)
proj <- addReproduciblePeakSet(proj, peakMethod = "macs2")
```

Example 18 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Add Peak Matrix Tiles
proj <- addReproduciblePeakSet(proj, peakMethod = "tiles")

# Add Peak Matrix Macs2 (Preferred)
proj <- addReproduciblePeakSet(proj, peakMethod = "macs2")
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_manipulating-an-archrproject.html

**Contents:**
- 5.2 Manipulating An ArchRProject

Now that we have created an ArchRProject, there are many things that we can do to easily access or manipulate the associated data.

Example 1. The $ accessor allows direct access to cellColData

We can access the cell names associated with each cell:

We can access the sample names associated with each cell:

We can access the TSS Enrichment Scores for each cell:

Example 2. Subsetting an ArchRProject by cells

There are many ways that we can subset an ArchRProject to obtain only a select set of cells. However, the different ways to subset an ArchRProject have very different effects and should not be considered equivalent.

The only robust way to subset an ArchRProject is to use the subsetArchRProject() function. This function takes a list of cells and an outputDirectory and creates a new full copy of the ArchRProject and corresponding Arrow files in the designated directory. This is the ideal way to subset an ArchRProject because it ensures that only one ArchRProject object is referring to the specified Arrow files (more details on this below). Additionally, by using the dropCells argument, you can remove unnecessary cells from downstream analyses. Setting dropCells = TRUE is almost always the correct choice and setting dropCells = FALSE can lead to some unexpected downstream issues depending on your workflow.

For example, we could use subsetArchRProject() to keep only the cells from a specific sample (shown below) or cluster to perform a subsetted downstream analysis. All you need to do is pass the cellNames of the cells that you would like to retain to the cells parameter.

It is important to note that some operations will need to be re-run after project subsetting. Much of this is dictated by common sense. For example, if you want to look at only the subsetted cells on a new UMAP embedding, you need to create that new embedding first. Similarly, if you want to perform sub-clustering, you should almost certainly re-run dimensionality reduction (LSI) first.

The primary disadvantage of subsetArchRProject() is that it makes copies of the Arrow files which can be quite large for bigger data sets. Nevertheless, this is the absolute most stable way to subset a project and is the only way that we recommend.

If your data set size is so massive that copying the Arrow files is not reasonable, you can try subsetting the project manually as illustrated below. However, it is important to note if you do this, you can run into the situation where you have multiple ArchRProject objects pointing to the same Arrow files. You may alter those Arrow files in one project, causing something to unexpectedly break in the other project. We do not consider this type of project subsetting to be stable and strongly recommend against using this strategy.

For example, we can subset the project numerically, for example taking the first 100 cells in the project:

And we can subset the project based on certain cell names:

We can subset the project to keep all cells corresponding to a specific sample:

We can subset the project to only keep cells that meet a specific cutoff for the TSS enrichment score:

Example 3. Adding data to an ArchRProject

We can add columns to cellColData to store any type of cell-specific metadata relevant to our project.

For example, we can add a column to cellColData that contains more legible sample names by removing excess info from the original sample names:

One way to add a column called to cellColData is by directly using the $ accessor.

Alternatively, we can add a column to cellColData using the addCellColData() function. ArchR allows for the addition of columns that only contain information for a subset of cells.

By default, ArchR will fill in missing entries with NA. Because of this, when we can compare these two columns, we see NA filled in where data wasnt available for bioNames2:

Example 4. Obtaining columns from cellColData

ArchR provides the getCellColData() function to enable easy retreival of metadata columns from an ArchRProject.

For example, we can retrieve a column by name, such as the number of unique nuclear (i.e. non-mitochondrial) fragments per cell:

Instead of selecting a column by name, we can actually perform operations on a given column using its column name:

Example 5. Plotting QC metrics - log10(Unique Fragments) vs TSS enrichment score

Repeating the example shown above, we can easily obtain standard scATAC-seq metrics for quality control of individual cells. We have found that the most robust metrics for quality control are the TSS enrichment score (a measure of signal-to-background in ATAC-seq data) and the number of unique nuclear fragments (because cells with very few fragments do not have enough data to confidently analyze).

Now lets plot the number of unique nuclear fragments (log10) by the TSS enrichment score. This type of plot is key for identifying high quality cells. You’ll notice that the cutoffs that we previously specified when creating the Arrow files (via filterTSS and filterFrags) have already removed low quality cells. However, if we noticed that the previously applied QC filters were not adequate for this sample, we could further adjust our cutoffs based on this plot or re-generate the Arrow files if needed.

To save an editable vectorized version of this plot, we use plotPDF(). This saves the plot within the “Plots” sub-directory of our ArchRProject directory (defined by getOutputDirectory(projHeme1)).

**Examples:**

Example 1 (unknown):
```unknown
ArchRProject
```

Example 2 (unknown):
```unknown
cellColData
```

Example 3 (unknown):
```unknown
head(projHeme1$cellNames)
## [1] "scATAC_BMMC_R1#TTATGTCAGTGATTAG-1" "scATAC_BMMC_R1#AAGATAGTCACCGCGA-1"
## [3] "scATAC_BMMC_R1#GCATTGAAGATTCCGT-1" "scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1"
## [5] "scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1" "scATAC_BMMC_R1#AGTTACGAGAACGTCG-1"
```

Example 4 (r):
```r
head(projHeme1$cellNames)
## [1] "scATAC_BMMC_R1#TTATGTCAGTGATTAG-1" "scATAC_BMMC_R1#AAGATAGTCACCGCGA-1"
## [3] "scATAC_BMMC_R1#GCATTGAAGATTCCGT-1" "scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1"
## [5] "scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1" "scATAC_BMMC_R1#AGTTACGAGAACGTCG-1"
```

Example 5 (r):
```r
head(projHeme1$cellNames)
## [1] "scATAC_BMMC_R1#TTATGTCAGTGATTAG-1" "scATAC_BMMC_R1#AAGATAGTCACCGCGA-1"
## [3] "scATAC_BMMC_R1#GCATTGAAGATTCCGT-1" "scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1"
## [5] "scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1" "scATAC_BMMC_R1#AGTTACGAGAACGTCG-1"
```

Example 6 (unknown):
```unknown
head(projHeme1$Sample)
## [1] "scATAC_BMMC_R1" "scATAC_BMMC_R1" "scATAC_BMMC_R1" "scATAC_BMMC_R1"
## [5] "scATAC_BMMC_R1" "scATAC_BMMC_R1"
```

Example 7 (r):
```r
head(projHeme1$Sample)
## [1] "scATAC_BMMC_R1" "scATAC_BMMC_R1" "scATAC_BMMC_R1" "scATAC_BMMC_R1"
## [5] "scATAC_BMMC_R1" "scATAC_BMMC_R1"
```

Example 8 (r):
```r
head(projHeme1$Sample)
## [1] "scATAC_BMMC_R1" "scATAC_BMMC_R1" "scATAC_BMMC_R1" "scATAC_BMMC_R1"
## [5] "scATAC_BMMC_R1" "scATAC_BMMC_R1"
```

Example 9 (unknown):
```unknown
quantile(projHeme1$TSSEnrichment)
##       0%      25%      50%      75%     100% 
##  4.10900 13.92550 16.81500 19.93025 41.98000
```

Example 10 (r):
```r
quantile(projHeme1$TSSEnrichment)
##       0%      25%      50%      75%     100% 
##  4.10900 13.92550 16.81500 19.93025 41.98000
```

Example 11 (r):
```r
quantile(projHeme1$TSSEnrichment)
##       0%      25%      50%      75%     100% 
##  4.10900 13.92550 16.81500 19.93025 41.98000
```

Example 12 (unknown):
```unknown
ArchRProject
```

Example 13 (unknown):
```unknown
ArchRProject
```

Example 14 (unknown):
```unknown
ArchRProject
```

Example 15 (unknown):
```unknown
ArchRProject
```

Example 16 (unknown):
```unknown
subsetArchRProject()
```

Example 17 (unknown):
```unknown
outputDirectory
```

Example 18 (unknown):
```unknown
ArchRProject
```

Example 19 (unknown):
```unknown
ArchRProject
```

Example 20 (unknown):
```unknown
ArchRProject
```

Example 21 (unknown):
```unknown
dropCells = TRUE
```

Example 22 (unknown):
```unknown
dropCells = FALSE
```

Example 23 (unknown):
```unknown
subsetArchRProject()
```

Example 24 (python):
```python
idxSample <- BiocGenerics::which(projHeme1$Sample %in% "scATAC_BMMC_R1")
projSubset <- subsetArchRProject(
  ArchRProj = projHeme1,
  cells = projHeme1$cellNames[idxSample],
  outputDirectory = "ArchRSubset",
  dropCells = TRUE,
  force = TRUE
  )
## Copying ArchRProject to new outputDirectory : /workspace/ArchR/ArchR_Website_Testing/bookdown/ArchRSubset
## Copying Arrow Files...
## .copyArrow : Initializing Out ArrowFile
## .copyArrow : Adding Metadata to Out ArrowFile
## .copyArrow : Adding SubMatrices to Out ArrowFile
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## Copying Other Files...
## Copying Other Files (1 of 1): Plots
## Saving ArchRProject...
## Loading ArchRProject...
## Successfully loaded ArchRProject!
## 
##                                                    / |
##                                                  /    \
##             .                                  /      |.
##             \\\                              /        |.
##               \\\                          /           `|.
##                 \\\                      /              |.
##                   \                    /                |\
##                   \\#####\           /                  ||
##                 ==###########>      /                   ||
##                  \\##==......\    /                     ||
##             ______ =       =|__ /__                     ||      \\\
##         ,--' ,----`-,__ ___/'  --,-`-===================##========>
##        \               '        ##_______ _____ ,--,__,=##,__   ///
##         ,    __==    ___,-,__,--'#'  ==='      `-'    | ##,-/
##         -,____,---'       \\####\\________________,--\\_##,/
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
##
```

Example 25 (r):
```r
idxSample <- BiocGenerics::which(projHeme1$Sample %in% "scATAC_BMMC_R1")
projSubset <- subsetArchRProject(
  ArchRProj = projHeme1,
  cells = projHeme1$cellNames[idxSample],
  outputDirectory = "ArchRSubset",
  dropCells = TRUE,
  force = TRUE
  )
## Copying ArchRProject to new outputDirectory : /workspace/ArchR/ArchR_Website_Testing/bookdown/ArchRSubset
## Copying Arrow Files...
## .copyArrow : Initializing Out ArrowFile
## .copyArrow : Adding Metadata to Out ArrowFile
## .copyArrow : Adding SubMatrices to Out ArrowFile
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## Copying Other Files...
## Copying Other Files (1 of 1): Plots
## Saving ArchRProject...
## Loading ArchRProject...
## Successfully loaded ArchRProject!
## 
##                                                    / |
##                                                  /    \
##             .                                  /      |.
##             \\\                              /        |.
##               \\\                          /           `|.
##                 \\\                      /              |.
##                   \                    /                |\
##                   \\#####\           /                  ||
##                 ==###########>      /                   ||
##                  \\##==......\    /                     ||
##             ______ =       =|__ /__                     ||      \\\
##         ,--' ,----`-,__ ___/'  --,-`-===================##========>
##        \               '        ##_______ _____ ,--,__,=##,__   ///
##         ,    __==    ___,-,__,--'#'  ==='      `-'    | ##,-/
##         -,____,---'       \\####\\________________,--\\_##,/
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
##
```

Example 26 (r):
```r
idxSample <- BiocGenerics::which(projHeme1$Sample %in% "scATAC_BMMC_R1")
projSubset <- subsetArchRProject(
  ArchRProj = projHeme1,
  cells = projHeme1$cellNames[idxSample],
  outputDirectory = "ArchRSubset",
  dropCells = TRUE,
  force = TRUE
  )
## Copying ArchRProject to new outputDirectory : /workspace/ArchR/ArchR_Website_Testing/bookdown/ArchRSubset
## Copying Arrow Files...
## .copyArrow : Initializing Out ArrowFile
## .copyArrow : Adding Metadata to Out ArrowFile
## .copyArrow : Adding SubMatrices to Out ArrowFile
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## Copying Other Files...
## Copying Other Files (1 of 1): Plots
## Saving ArchRProject...
## Loading ArchRProject...
## Successfully loaded ArchRProject!
## 
##                                                    / |
##                                                  /    \
##             .                                  /      |.
##             \\\                              /        |.
##               \\\                          /           `|.
##                 \\\                      /              |.
##                   \                    /                |\
##                   \\#####\           /                  ||
##                 ==###########>      /                   ||
##                  \\##==......\    /                     ||
##             ______ =       =|__ /__                     ||      \\\
##         ,--' ,----`-,__ ___/'  --,-`-===================##========>
##        \               '        ##_______ _____ ,--,__,=##,__   ///
##         ,    __==    ___,-,__,--'#'  ==='      `-'    | ##,-/
##         -,____,---'       \\####\\________________,--\\_##,/
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
##
```

Example 27 (unknown):
```unknown
subsetArchRProject()
```

Example 28 (unknown):
```unknown
projHeme1[1:100, ]
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 100
## medianTSS(1): 10.794
## medianFrags(1): 10200.5
```

Example 29 (r):
```r
projHeme1[1:100, ]
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 100
## medianTSS(1): 10.794
## medianFrags(1): 10200.5
```

Example 30 (r):
```r
projHeme1[1:100, ]
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 100
## medianTSS(1): 10.794
## medianFrags(1): 10200.5
```

Example 31 (unknown):
```unknown
projHeme1[projHeme1$cellNames[1:100], ]
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 100
## medianTSS(1): 10.794
## medianFrags(1): 10200.5
```

Example 32 (r):
```r
projHeme1[projHeme1$cellNames[1:100], ]
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 100
## medianTSS(1): 10.794
## medianFrags(1): 10200.5
```

Example 33 (r):
```r
projHeme1[projHeme1$cellNames[1:100], ]
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 100
## medianTSS(1): 10.794
## medianFrags(1): 10200.5
```

Example 34 (unknown):
```unknown
idxSample <- BiocGenerics::which(projHeme1$Sample %in% "scATAC_BMMC_R1")
cellsSample <- projHeme1$cellNames[idxSample]
projHeme1[cellsSample, ]
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 4932
## medianTSS(1): 15.2575
## medianFrags(1): 2771
```

Example 35 (r):
```r
idxSample <- BiocGenerics::which(projHeme1$Sample %in% "scATAC_BMMC_R1")
cellsSample <- projHeme1$cellNames[idxSample]
projHeme1[cellsSample, ]
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 4932
## medianTSS(1): 15.2575
## medianFrags(1): 2771
```

Example 36 (r):
```r
idxSample <- BiocGenerics::which(projHeme1$Sample %in% "scATAC_BMMC_R1")
cellsSample <- projHeme1$cellNames[idxSample]
projHeme1[cellsSample, ]
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 4932
## medianTSS(1): 15.2575
## medianFrags(1): 2771
```

Example 37 (unknown):
```unknown
idxPass <- which(projHeme1$TSSEnrichment >= 8)
cellsPass <- projHeme1$cellNames[idxPass]
projHeme1[cellsPass, ]
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 10499
## medianTSS(1): 16.899
## medianFrags(1): 3042
```

Example 38 (r):
```r
idxPass <- which(projHeme1$TSSEnrichment >= 8)
cellsPass <- projHeme1$cellNames[idxPass]
projHeme1[cellsPass, ]
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 10499
## medianTSS(1): 16.899
## medianFrags(1): 3042
```

Example 39 (r):
```r
idxPass <- which(projHeme1$TSSEnrichment >= 8)
cellsPass <- projHeme1$cellNames[idxPass]
projHeme1[cellsPass, ]
## 
##            ___      .______        ______  __    __  .______      
##           /   \     |   _  \      /      ||  |  |  | |   _  \     
##          /  ^  \    |  |_)  |    |  ,----'|  |__|  | |  |_)  |    
##         /  /_\  \   |      /     |  |     |   __   | |      /     
##        /  _____  \  |  |\  \\___ |  `----.|  |  |  | |  |\  \\___.
##       /__/     \__\ | _| `._____| \______||__|  |__| | _| `._____|
## 
## class: ArchRProject 
## outputDirectory: /workspace/ArchR/ArchR_Website_Testing/bookdown/HemeTutorial 
## samples(3): scATAC_BMMC_R1 scATAC_CD34_BMMC_R1 scATAC_PBMC_R1
## sampleColData names(1): ArrowFiles
## cellColData names(15): Sample TSSEnrichment ... DoubletEnrichment
##   BlacklistRatio
## numberOfCells(1): 10499
## medianTSS(1): 16.899
## medianFrags(1): 3042
```

Example 40 (unknown):
```unknown
ArchRProject
```

Example 41 (unknown):
```unknown
cellColData
```

Example 42 (unknown):
```unknown
cellColData
```

Example 43 (unknown):
```unknown
bioNames <- gsub("_R2|_R1|scATAC_","",projHeme1$Sample)
head(bioNames)
## [1] "BMMC" "BMMC" "BMMC" "BMMC" "BMMC" "BMMC"
```

Example 44 (r):
```r
bioNames <- gsub("_R2|_R1|scATAC_","",projHeme1$Sample)
head(bioNames)
## [1] "BMMC" "BMMC" "BMMC" "BMMC" "BMMC" "BMMC"
```

Example 45 (r):
```r
bioNames <- gsub("_R2|_R1|scATAC_","",projHeme1$Sample)
head(bioNames)
## [1] "BMMC" "BMMC" "BMMC" "BMMC" "BMMC" "BMMC"
```

Example 46 (unknown):
```unknown
cellColData
```

Example 47 (unknown):
```unknown
projHeme1$bioNames <- bioNames
```

Example 48 (r):
```r
projHeme1$bioNames <- bioNames
```

Example 49 (r):
```r
projHeme1$bioNames <- bioNames
```

Example 50 (unknown):
```unknown
cellColData
```

Example 51 (unknown):
```unknown
addCellColData()
```

Example 52 (unknown):
```unknown
bioNames <- bioNames[1:10]
cellNames <- projHeme1$cellNames[1:10]
projHeme1 <- addCellColData(ArchRProj = projHeme1, data = paste0(bioNames),
    cells = cellNames, name = "bioNames2")
```

Example 53 (r):
```r
bioNames <- bioNames[1:10]
cellNames <- projHeme1$cellNames[1:10]
projHeme1 <- addCellColData(ArchRProj = projHeme1, data = paste0(bioNames),
    cells = cellNames, name = "bioNames2")
```

Example 54 (r):
```r
bioNames <- bioNames[1:10]
cellNames <- projHeme1$cellNames[1:10]
projHeme1 <- addCellColData(ArchRProj = projHeme1, data = paste0(bioNames),
    cells = cellNames, name = "bioNames2")
```

Example 55 (unknown):
```unknown
getCellColData(projHeme1, select = c("bioNames", "bioNames2"))
## DataFrame with 10660 rows and 2 columns
##                                      bioNames   bioNames2
##                                   <character> <character>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1        BMMC        BMMC
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1        BMMC        BMMC
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1        BMMC        BMMC
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1        BMMC        BMMC
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1        BMMC        BMMC
## ...                                       ...         ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1        PBMC          NA
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1        PBMC          NA
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1        PBMC          NA
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1        PBMC          NA
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1        PBMC          NA
```

Example 56 (r):
```r
getCellColData(projHeme1, select = c("bioNames", "bioNames2"))
## DataFrame with 10660 rows and 2 columns
##                                      bioNames   bioNames2
##                                   <character> <character>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1        BMMC        BMMC
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1        BMMC        BMMC
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1        BMMC        BMMC
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1        BMMC        BMMC
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1        BMMC        BMMC
## ...                                       ...         ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1        PBMC          NA
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1        PBMC          NA
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1        PBMC          NA
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1        PBMC          NA
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1        PBMC          NA
```

Example 57 (r):
```r
getCellColData(projHeme1, select = c("bioNames", "bioNames2"))
## DataFrame with 10660 rows and 2 columns
##                                      bioNames   bioNames2
##                                   <character> <character>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1        BMMC        BMMC
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1        BMMC        BMMC
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1        BMMC        BMMC
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1        BMMC        BMMC
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1        BMMC        BMMC
## ...                                       ...         ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1        PBMC          NA
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1        PBMC          NA
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1        PBMC          NA
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1        PBMC          NA
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1        PBMC          NA
```

Example 58 (unknown):
```unknown
cellColData
```

Example 59 (unknown):
```unknown
getCellColData()
```

Example 60 (unknown):
```unknown
ArchRProject
```

Example 61 (unknown):
```unknown
df <- getCellColData(projHeme1, select = "nFrags")
df
## DataFrame with 10660 rows and 1 column
##                                      nFrags
##                                   <numeric>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1     26189
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1     20648
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1     18990
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1     18296
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1     17458
## ...                                     ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1      1038
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1      1037
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1      1033
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1      1033
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1      1002
```

Example 62 (r):
```r
df <- getCellColData(projHeme1, select = "nFrags")
df
## DataFrame with 10660 rows and 1 column
##                                      nFrags
##                                   <numeric>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1     26189
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1     20648
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1     18990
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1     18296
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1     17458
## ...                                     ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1      1038
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1      1037
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1      1033
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1      1033
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1      1002
```

Example 63 (r):
```r
df <- getCellColData(projHeme1, select = "nFrags")
df
## DataFrame with 10660 rows and 1 column
##                                      nFrags
##                                   <numeric>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1     26189
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1     20648
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1     18990
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1     18296
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1     17458
## ...                                     ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1      1038
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1      1037
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1      1033
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1      1033
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1      1002
```

Example 64 (unknown):
```unknown
df <- getCellColData(projHeme1, select = c("log10(nFrags)", "nFrags - 1"))
df
## DataFrame with 10660 rows and 2 columns
##                                   log10(nFrags) nFrags - 1
##                                       <numeric>  <numeric>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1       4.41812      26188
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1       4.31488      20647
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1       4.27852      18989
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1       4.26236      18295
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1       4.24199      17457
## ...                                         ...        ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1       3.01620       1037
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1       3.01578       1036
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1       3.01410       1032
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1       3.01410       1032
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1       3.00087       1001
```

Example 65 (r):
```r
df <- getCellColData(projHeme1, select = c("log10(nFrags)", "nFrags - 1"))
df
## DataFrame with 10660 rows and 2 columns
##                                   log10(nFrags) nFrags - 1
##                                       <numeric>  <numeric>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1       4.41812      26188
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1       4.31488      20647
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1       4.27852      18989
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1       4.26236      18295
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1       4.24199      17457
## ...                                         ...        ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1       3.01620       1037
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1       3.01578       1036
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1       3.01410       1032
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1       3.01410       1032
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1       3.00087       1001
```

Example 66 (r):
```r
df <- getCellColData(projHeme1, select = c("log10(nFrags)", "nFrags - 1"))
df
## DataFrame with 10660 rows and 2 columns
##                                   log10(nFrags) nFrags - 1
##                                       <numeric>  <numeric>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1       4.41812      26188
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1       4.31488      20647
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1       4.27852      18989
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1       4.26236      18295
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1       4.24199      17457
## ...                                         ...        ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1       3.01620       1037
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1       3.01578       1036
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1       3.01410       1032
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1       3.01410       1032
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1       3.00087       1001
```

Example 67 (unknown):
```unknown
df <- getCellColData(projHeme1, select = c("log10(nFrags)", "TSSEnrichment"))
df
## DataFrame with 10660 rows and 2 columns
##                                   log10(nFrags) TSSEnrichment
##                                       <numeric>     <numeric>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1       4.41812         7.204
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1       4.31488         7.949
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1       4.27852         4.447
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1       4.26236         6.941
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1       4.24199         4.771
## ...                                         ...           ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1       3.01620        24.257
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1       3.01578        22.537
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1       3.01410        19.888
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1       3.01410        30.000
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1       3.00087        21.287
```

Example 68 (r):
```r
df <- getCellColData(projHeme1, select = c("log10(nFrags)", "TSSEnrichment"))
df
## DataFrame with 10660 rows and 2 columns
##                                   log10(nFrags) TSSEnrichment
##                                       <numeric>     <numeric>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1       4.41812         7.204
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1       4.31488         7.949
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1       4.27852         4.447
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1       4.26236         6.941
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1       4.24199         4.771
## ...                                         ...           ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1       3.01620        24.257
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1       3.01578        22.537
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1       3.01410        19.888
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1       3.01410        30.000
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1       3.00087        21.287
```

Example 69 (r):
```r
df <- getCellColData(projHeme1, select = c("log10(nFrags)", "TSSEnrichment"))
df
## DataFrame with 10660 rows and 2 columns
##                                   log10(nFrags) TSSEnrichment
##                                       <numeric>     <numeric>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1       4.41812         7.204
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1       4.31488         7.949
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1       4.27852         4.447
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1       4.26236         6.941
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1       4.24199         4.771
## ...                                         ...           ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1       3.01620        24.257
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1       3.01578        22.537
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1       3.01410        19.888
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1       3.01410        30.000
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1       3.00087        21.287
```

Example 70 (unknown):
```unknown
filterFrags
```

Example 71 (unknown):
```unknown
p <- ggPoint(
    x = df[,1], 
    y = df[,2], 
    colorDensity = TRUE,
    continuousSet = "sambaNight",
    xlabel = "Log10 Unique Fragments",
    ylabel = "TSS Enrichment",
    xlim = c(log10(500), quantile(df[,1], probs = 0.99)),
    ylim = c(0, quantile(df[,2], probs = 0.99))
) + geom_hline(yintercept = 4, lty = "dashed") + geom_vline(xintercept = 3, lty = "dashed")

p
```

Example 72 (r):
```r
p <- ggPoint(
    x = df[,1], 
    y = df[,2], 
    colorDensity = TRUE,
    continuousSet = "sambaNight",
    xlabel = "Log10 Unique Fragments",
    ylabel = "TSS Enrichment",
    xlim = c(log10(500), quantile(df[,1], probs = 0.99)),
    ylim = c(0, quantile(df[,2], probs = 0.99))
) + geom_hline(yintercept = 4, lty = "dashed") + geom_vline(xintercept = 3, lty = "dashed")

p
```

Example 73 (r):
```r
p <- ggPoint(
    x = df[,1], 
    y = df[,2], 
    colorDensity = TRUE,
    continuousSet = "sambaNight",
    xlabel = "Log10 Unique Fragments",
    ylabel = "TSS Enrichment",
    xlim = c(log10(500), quantile(df[,1], probs = 0.99)),
    ylim = c(0, quantile(df[,2], probs = 0.99))
) + geom_hline(yintercept = 4, lty = "dashed") + geom_vline(xintercept = 3, lty = "dashed")

p
```

Example 74 (unknown):
```unknown
ArchRProject
```

Example 75 (unknown):
```unknown
getOutputDirectory(projHeme1)
```

Example 76 (unknown):
```unknown
plotPDF(p, name = "TSS-vs-Frags.pdf", ArchRProj = projHeme1, addDOC = FALSE)
## Plotting Ggplot!
```

Example 77 (r):
```r
plotPDF(p, name = "TSS-vs-Frags.pdf", ArchRProj = projHeme1, addDOC = FALSE)
## Plotting Ggplot!
```

Example 78 (r):
```r
plotPDF(p, name = "TSS-vs-Frags.pdf", ArchRProj = projHeme1, addDOC = FALSE)
## Plotting Ggplot!
```

---
