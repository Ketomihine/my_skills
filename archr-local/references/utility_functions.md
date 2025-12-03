# Archr-Local - Utility Functions

**Pages:** 31

---

## Add a globally-applied number of threads to use for parallel computing.

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addArchRThreads.html

**Contents:**
- Add a globally-applied number of threads to use for parallel computing.
- Arguments
- Examples

This function will set the number of threads to be used for parallel computing across all ArchR functions.

The default number of threads to be used for parallel execution across all ArchR functions. This value is stored as a global environment variable, not part of the ArchRProject. This can be overwritten on a per-function basis using the given function's threads parameter.

If you request more than the total number of CPUs minus 2, ArchR will set threads to (nCPU - 2). To bypass this, setting force = TRUE will use the number provided to threads.

**Examples:**

Example 1 (unknown):
```unknown
addArchRThreads.Rd
```

Example 2 (unknown):
```unknown
addArchRThreads(threads = floor(parallel::detectCores()/2), force = FALSE)
```

Example 3 (r):
```r
addArchRThreads(threads = floor(parallel::detectCores()/2), force = FALSE)
```

Example 4 (r):
```r
addArchRThreads(threads = floor(parallel::detectCores()/2), force = FALSE)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
force = TRUE
```

Example 7 (unknown):
```unknown
# Add ArchR Threads
addArchRThreads()
```

Example 8 (r):
```r
# Add ArchR Threads
addArchRThreads()
```

Example 9 (r):
```r
# Add ArchR Threads
addArchRThreads()
```

---

## Set ArchR Logging

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addArchRLogging.html

**Contents:**
- Set ArchR Logging
- Arguments
- Examples

This function will set ArchR logging

A boolean describing whether to use logging with ArchR.

**Examples:**

Example 1 (unknown):
```unknown
addArchRLogging.Rd
```

Example 2 (unknown):
```unknown
addArchRLogging(useLogs = TRUE)
```

Example 3 (r):
```r
addArchRLogging(useLogs = TRUE)
```

Example 4 (r):
```r
addArchRLogging(useLogs = TRUE)
```

Example 5 (unknown):
```unknown
# Add ArchR Logging
addArchRLogging()
```

Example 6 (r):
```r
# Add ArchR Logging
addArchRLogging()
```

Example 7 (r):
```r
# Add ArchR Logging
addArchRLogging()
```

---

## Re-map a character vector of labels from an old set of labels to a new set of labels

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_mapLabels.html

**Contents:**
- Re-map a character vector of labels from an old set of labels to a new set of labels
- Arguments
- Examples

This function takes a character vector of labels and uses a set of old and new labels to re-map from the old label set to the new label set.

A character vector containing lables to map.

A character vector (same length as oldLabels) to map labels to from oldLabels.

A character vector (same length as newLabels) to map labels from to newLabels

**Examples:**

Example 1 (unknown):
```unknown
mapLabels.Rd
```

Example 2 (unknown):
```unknown
mapLabels(labels = NULL, newLabels = NULL, oldLabels = names(newLabels))
```

Example 3 (r):
```r
mapLabels(labels = NULL, newLabels = NULL, oldLabels = names(newLabels))
```

Example 4 (r):
```r
mapLabels(labels = NULL, newLabels = NULL, oldLabels = names(newLabels))
```

Example 5 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Peak Annotations
proj$ClusterLabels <- mapLabels(proj$Clusters, c("T", "B", "M"), c("C1", "C2", "C3"))
```

Example 6 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Peak Annotations
proj$ClusterLabels <- mapLabels(proj$Clusters, c("T", "B", "M"), c("C1", "C2", "C3"))
```

Example 7 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Peak Annotations
proj$ClusterLabels <- mapLabels(proj$Clusters, c("T", "B", "M"), c("C1", "C2", "C3"))
```

---

## Negated matching function for S4Vector objects

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_grapes-bcni-grapes.html

**Contents:**
- Negated matching function for S4Vector objects
- Arguments
- Examples

This function provides the reciprocal of %bcin% for S4Vector objects primarily to avoid ambiguity.

An S4Vector object to search for in table.

The set of S4Vector objects to serve as the base for the match function.

**Examples:**

Example 1 (unknown):
```unknown
grapes-bcni-grapes.Rd
```

Example 2 (unknown):
```unknown
x %bcni% table
```

Example 3 (r):
```r
x %bcni% table
```

Example 4 (r):
```r
x %bcni% table
```

Example 5 (unknown):
```unknown
#Test
Rle(c("A", "B", "C")) %bcni% Rle(c("A", "C"))
```

Example 6 (r):
```r
#Test
Rle(c("A", "B", "C")) %bcni% Rle(c("A", "C"))
```

Example 7 (r):
```r
#Test
Rle(c("A", "B", "C")) %bcni% Rle(c("A", "C"))
```

---

## Set ArchR Verbosity for Log Messaging

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addArchRVerbose.html

**Contents:**
- Set ArchR Verbosity for Log Messaging
- Arguments
- Examples

This function will set ArchR logging verbosity.

A boolean describing whether to printMessages in addition to logging with ArchR.

**Examples:**

Example 1 (unknown):
```unknown
addArchRVerbose.Rd
```

Example 2 (unknown):
```unknown
addArchRVerbose(verbose = TRUE)
```

Example 3 (r):
```r
addArchRVerbose(verbose = TRUE)
```

Example 4 (r):
```r
addArchRVerbose(verbose = TRUE)
```

Example 5 (unknown):
```unknown
# Add ArchR Verbose
addArchRVerbose()
```

Example 6 (r):
```r
# Add ArchR Verbose
addArchRVerbose()
```

Example 7 (r):
```r
# Add ArchR Verbose
addArchRVerbose()
```

---

## Add a globally-applied requirement for chromosome prefix

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addArchRChrPrefix.html

**Contents:**
- Add a globally-applied requirement for chromosome prefix
- Arguments
- Examples

This function will set the default requirement of chromosomes to have a "chr" prefix.

A boolean describing the requirement of chromosomes to have a "chr" prefix.

**Examples:**

Example 1 (unknown):
```unknown
addArchRChrPrefix.Rd
```

Example 2 (unknown):
```unknown
addArchRChrPrefix(chrPrefix = TRUE)
```

Example 3 (r):
```r
addArchRChrPrefix(chrPrefix = TRUE)
```

Example 4 (r):
```r
addArchRChrPrefix(chrPrefix = TRUE)
```

Example 5 (unknown):
```unknown
# Add ArchR Chr Prefix
addArchRChrPrefix()
```

Example 6 (r):
```r
# Add ArchR Chr Prefix
addArchRChrPrefix()
```

Example 7 (r):
```r
# Add ArchR Chr Prefix
addArchRChrPrefix()
```

---

## Create a Log File for ArchR

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_createLogFile.html

**Contents:**
- Create a Log File for ArchR
- Arguments
- Examples

This function will create a log file for ArchR functions. If ArchRLogging is not TRUE this function will return NULL.

A character string to add a more descriptive name in log file.

The path to a directory where log files should be written.

**Examples:**

Example 1 (unknown):
```unknown
createLogFile.Rd
```

Example 2 (unknown):
```unknown
createLogFile(name = NULL, logDir = "ArchRLogs", useLogs = getArchRLogging())
```

Example 3 (r):
```r
createLogFile(name = NULL, logDir = "ArchRLogs", useLogs = getArchRLogging())
```

Example 4 (r):
```r
createLogFile(name = NULL, logDir = "ArchRLogs", useLogs = getArchRLogging())
```

Example 5 (unknown):
```unknown
# Create Log File
createLogFile(name = "test")
```

Example 6 (r):
```r
# Create Log File
createLogFile(name = "test")
```

Example 7 (r):
```r
# Create Log File
createLogFile(name = "test")
```

---

## Install extra packages used in ArchR that are not installed by default

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_installExtraPackages.html

**Contents:**
- Install extra packages used in ArchR that are not installed by default
- Arguments
- Examples

This function will install extra packages used in ArchR that are not installed by default.

If you want to force a reinstall of these pacakges.

**Examples:**

Example 1 (unknown):
```unknown
installExtraPackages.Rd
```

Example 2 (unknown):
```unknown
installExtraPackages(force = FALSE)
```

Example 3 (r):
```r
installExtraPackages(force = FALSE)
```

Example 4 (r):
```r
installExtraPackages(force = FALSE)
```

Example 5 (unknown):
```unknown
# Install
installExtraPackages()
```

Example 6 (r):
```r
# Install
installExtraPackages()
```

Example 7 (r):
```r
# Install
installExtraPackages()
```

---

## Get/Validate BSgenome

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_validBSgenome.html

**Contents:**
- Get/Validate BSgenome
- Arguments

This function will attempt to get or validate an input as a BSgenome.

This option must be one of the following: (i) the name of a valid ArchR-supported genome ("hg38", "hg19", or "mm10"), (ii) the name of a BSgenome package (for ex. "BSgenome.Hsapiens.UCSC.hg19"), or (iii) a BSgenome object.

A boolean describing whether or not to access the masked version of the selected genome. See BSgenome::getBSgenome().

**Examples:**

Example 1 (unknown):
```unknown
validBSgenome.Rd
```

Example 2 (unknown):
```unknown
validBSgenome(genome = NULL, masked = FALSE)
```

Example 3 (r):
```r
validBSgenome(genome = NULL, masked = FALSE)
```

Example 4 (r):
```r
validBSgenome(genome = NULL, masked = FALSE)
```

Example 5 (unknown):
```unknown
BSgenome::getBSgenome()
```

---

## Create Arrow Files

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_createArrowFiles.html

**Contents:**
- Create Arrow Files
- Arguments
- Examples

This function will create ArrowFiles from input files. These ArrowFiles are the main constituent for downstream analysis in ArchR.

A character vector containing the paths to the input files to use to generate the ArrowFiles. These files can be in one of the following formats: (i) scATAC tabix files, (ii) fragment files, or (iii) bam files.

A character vector containing the names to assign to the samples that correspond to the inputFiles. Each input file should receive a unique sample name. This list should be in the same order as inputFiles.

The prefix to use for output files. Each input file should receive a unique output file name. This list should be in the same order as "inputFiles". For example, if the predix is "PBMC" the output file will be named "PBMC.arrow"

A list of valid barcode strings to be used for filtering cells read from each input file (see getValidBarcodes() for 10x fragment files).

The geneAnnotation (see createGeneAnnotation()) to associate with the ArrowFiles. This is used downstream to calculate TSS Enrichment Scores etc.

The genomeAnnotation (see createGenomeAnnotation()) to associate with the ArrowFiles. This is used downstream to collect chromosome sizes and nucleotide information etc.

The minimum numeric transcription start site (TSS) enrichment score required for a cell to pass filtering for use in downstream analyses. Cells with a TSS enrichment score greater than or equal to minTSS will be retained. TSS enrichment score is a measurement of signal-to-background in ATAC-seq.

The minimum number of mapped ATAC-seq fragments required per cell to pass filtering for use in downstream analyses. Cells containing greater than or equal to minFrags total fragments will be retained.

The maximum number of mapped ATAC-seq fragments required per cell to pass filtering for use in downstream analyses. Cells containing greater than or equal to maxFrags total fragments will be retained.

The minimum fragment size to be included into Arrow File. Fragments lower than this number are discarded. Must be less than maxFragSize.

The maximum fragment size to be included into Arrow File. Fragments above than this number are discarded. Must be greater than maxFragSize.

The relative path to the output directory for QC-level information and plots for each sample/ArrowFile.

The length in basepairs that wraps around a nucleosome. This number is used for identifying fragments as sub-nucleosome-spanning, mono-nucleosome-spanning, or multi-nucleosome-spanning.

A integer vector describing the number of basepairs upstream and downstream c(upstream, downstream) of the TSS to include as the promoter region for downstream calculation of things like the fraction of reads in promoters (FIP).

A list of parameters for computing TSS Enrichment scores. This includes the window which is the size in basepairs of the window centered at each TSS (default 101), the flank which is the size in basepairs of the flanking window (default 2000), and the norm which describes the size in basepairs of the flank window to be used for normalization of the TSS enrichment score (default 100). For example, given window = 101, flank = 2000, norm = 100, the accessibility within the 101-bp surrounding the TSS will be normalized to the accessibility in the 100-bp bins from -2000 bp to -1901 bp and 1901:2000.

A character vector containing the names of chromosomes to be excluded from downstream analyses. In most human/mouse analyses, this includes the mitochondrial DNA (chrM) and the male sex chromosome (chrY). This does, however, not exclude the corresponding fragments from being stored in the ArrowFile.

The number of chunks to divide each chromosome into to allow for low-memory parallelized reading of the inputFiles. Higher numbers reduce memory usage but increase compute time.

The name of the field in the input bam file containing the barcode tag information. See ScanBam in Rsamtools.

A regular expression used to clean up the barcode tag string read in from a bam file. For example, if the barcode is appended to the readname or qname field like for the mouse atlas data from Cusanovic* and Hill* et al. (2018), the gsubExpression would be ":.*". This would retrieve the string after the colon as the barcode.

A vector of bam flags to be used for reading in fragments from input bam files. Should be in the format of a scanBamFlag passed to ScanBam in Rsamtools.

The numeric offset to apply to the start (left-most Tn5 insertion) of a fragment to account for the precise Tn5 binding site. This parameter only applies to bam file input and it is assumed that fragment files have already been offset which is the standard from 10x output. See Buenrostro et al. Nature Methods 2013.

The numeric offset to apply to the end (right-most Tn5 insertion) of a fragment to account for the precise Tn5 binding site. This parameter only applies to bam file input and it is assumed that fragment files have already been offset which is the standard from 10x output. See Buenrostro et al. Nature Methods 2013.

A boolean value indicating whether to add a "Tile Matrix" to each ArrowFile. A Tile Matrix is a counts matrix that, instead of using peaks, uses a fixed-width sliding window of bins across the whole genome. This matrix can be used in many downstream ArchR operations.

A list of parameters to pass to the addTileMatrix() function. See addTileMatrix() for options.

A boolean value indicating whether to add a Gene-Score Matrix to each ArrowFile. A Gene-Score Matrix uses ATAC-seq signal proximal to the TSS to estimate gene activity.

A list of parameters to pass to the addGeneScoreMatrix() function. See addGeneScoreMatrix() for options.

A boolean value indicating whether to force ArrowFiles to be overwritten if they already exist.

The number of threads to be used for parallel computing.

A list of parameters to be passed for biocparallel/batchtools parallel computing.

A boolean determining whether possible use threads within each multi-threaded subprocess if greater than the number of input samples.

A boolean value that determines whether standard output should be printed.

The path to a file to be used for logging ArchR output.

A boolean value that determines whether to clean temp folder of all intermediate ".arrow" files.

**Examples:**

Example 1 (unknown):
```unknown
createArrowFiles.Rd
```

Example 2 (unknown):
```unknown
createArrowFiles(
  inputFiles = NULL,
  sampleNames = names(inputFiles),
  outputNames = sampleNames,
  validBarcodes = NULL,
  geneAnnotation = getGeneAnnotation(),
  genomeAnnotation = getGenomeAnnotation(),
  minTSS = 4,
  minFrags = 1000,
  maxFrags = 1e+05,
  minFragSize = 10,
  maxFragSize = 2000,
  QCDir = "QualityControl",
  nucLength = 147,
  promoterRegion = c(2000, 100),
  TSSParams = list(),
  excludeChr = c("chrM", "chrY"),
  nChunk = 5,
  bcTag = "qname",
  gsubExpression = NULL,
  bamFlag = NULL,
  offsetPlus = 4,
  offsetMinus = -5,
  addTileMat = TRUE,
  TileMatParams = list(),
  addGeneScoreMat = TRUE,
  GeneScoreMatParams = list(),
  force = FALSE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  subThreading = TRUE,
  verbose = TRUE,
  cleanTmp = TRUE,
  logFile = createLogFile("createArrows"),
  filterFrags = NULL,
  filterTSS = NULL
)
```

Example 3 (r):
```r
createArrowFiles(
  inputFiles = NULL,
  sampleNames = names(inputFiles),
  outputNames = sampleNames,
  validBarcodes = NULL,
  geneAnnotation = getGeneAnnotation(),
  genomeAnnotation = getGenomeAnnotation(),
  minTSS = 4,
  minFrags = 1000,
  maxFrags = 1e+05,
  minFragSize = 10,
  maxFragSize = 2000,
  QCDir = "QualityControl",
  nucLength = 147,
  promoterRegion = c(2000, 100),
  TSSParams = list(),
  excludeChr = c("chrM", "chrY"),
  nChunk = 5,
  bcTag = "qname",
  gsubExpression = NULL,
  bamFlag = NULL,
  offsetPlus = 4,
  offsetMinus = -5,
  addTileMat = TRUE,
  TileMatParams = list(),
  addGeneScoreMat = TRUE,
  GeneScoreMatParams = list(),
  force = FALSE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  subThreading = TRUE,
  verbose = TRUE,
  cleanTmp = TRUE,
  logFile = createLogFile("createArrows"),
  filterFrags = NULL,
  filterTSS = NULL
)
```

Example 4 (r):
```r
createArrowFiles(
  inputFiles = NULL,
  sampleNames = names(inputFiles),
  outputNames = sampleNames,
  validBarcodes = NULL,
  geneAnnotation = getGeneAnnotation(),
  genomeAnnotation = getGenomeAnnotation(),
  minTSS = 4,
  minFrags = 1000,
  maxFrags = 1e+05,
  minFragSize = 10,
  maxFragSize = 2000,
  QCDir = "QualityControl",
  nucLength = 147,
  promoterRegion = c(2000, 100),
  TSSParams = list(),
  excludeChr = c("chrM", "chrY"),
  nChunk = 5,
  bcTag = "qname",
  gsubExpression = NULL,
  bamFlag = NULL,
  offsetPlus = 4,
  offsetMinus = -5,
  addTileMat = TRUE,
  TileMatParams = list(),
  addGeneScoreMat = TRUE,
  GeneScoreMatParams = list(),
  force = FALSE,
  threads = getArchRThreads(),
  parallelParam = NULL,
  subThreading = TRUE,
  verbose = TRUE,
  cleanTmp = TRUE,
  logFile = createLogFile("createArrows"),
  filterFrags = NULL,
  filterTSS = NULL
)
```

Example 5 (unknown):
```unknown
getValidBarcodes()
```

Example 6 (unknown):
```unknown
createGeneAnnotation()
```

Example 7 (unknown):
```unknown
createGenomeAnnotation()
```

Example 8 (unknown):
```unknown
window = 101, flank = 2000, norm = 100
```

Example 9 (unknown):
```unknown
scanBamFlag
```

Example 10 (unknown):
```unknown
addTileMatrix()
```

Example 11 (unknown):
```unknown
addTileMatrix()
```

Example 12 (unknown):
```unknown
addGeneScoreMatrix()
```

Example 13 (unknown):
```unknown
addGeneScoreMatrix()
```

Example 14 (unknown):
```unknown
# Get Test Fragments
fragments <- getTestFragments()

# Create Arrow Files
arrowFiles <- createArrowFiles(
  inputFiles = fragments,
  sampleNames = "PBSmall",
  minFrags = 100,
  nChunk = 1,
  TileMatParams=list(tileSize=10000),
  force = TRUE
)
```

Example 15 (r):
```r
# Get Test Fragments
fragments <- getTestFragments()

# Create Arrow Files
arrowFiles <- createArrowFiles(
  inputFiles = fragments,
  sampleNames = "PBSmall",
  minFrags = 100,
  nChunk = 1,
  TileMatParams=list(tileSize=10000),
  force = TRUE
)
```

Example 16 (r):
```r
# Get Test Fragments
fragments <- getTestFragments()

# Create Arrow Files
arrowFiles <- createArrowFiles(
  inputFiles = fragments,
  sampleNames = "PBSmall",
  minFrags = 100,
  nChunk = 1,
  TileMatParams=list(tileSize=10000),
  force = TRUE
)
```

---

## Get a globally-applied requirement for chromosome prefix

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getArchRChrPrefix.html

**Contents:**
- Get a globally-applied requirement for chromosome prefix
- Examples

This function will get the default requirement of chromosomes to have a "chr" prefix.

**Examples:**

Example 1 (unknown):
```unknown
getArchRChrPrefix.Rd
```

Example 2 (unknown):
```unknown
getArchRChrPrefix()
```

Example 3 (r):
```r
getArchRChrPrefix()
```

Example 4 (r):
```r
getArchRChrPrefix()
```

Example 5 (unknown):
```unknown
# Get ArchR Chr Prefix
getArchRChrPrefix()
```

Example 6 (r):
```r
# Get ArchR Chr Prefix
getArchRChrPrefix()
```

Example 7 (r):
```r
# Get ArchR Chr Prefix
getArchRChrPrefix()
```

---

## Add a globally defined genome to all ArchR functions.

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addArchRGenome.html

**Contents:**
- Add a globally defined genome to all ArchR functions.
- Arguments
- Examples

This function will set the genome across all ArchR functions.

A string indicating the default genome to be used for all ArchR functions. Currently supported values include "hg19","hg38","mm9", and "mm10". This value is stored as a global environment variable, not part of the ArchRProject. This can be overwritten on a per-function basis using the given function's geneAnnotationand genomeAnnotation parameter. For something other than one of the currently supported, see createGeneAnnnotation() and createGenomeAnnnotation().

A boolean value indicating whether the BSgenome object associated with the provided genome should be automatically installed if it is not currently installed. This is useful for helping reduce user download requirements.

**Examples:**

Example 1 (unknown):
```unknown
addArchRGenome.Rd
```

Example 2 (unknown):
```unknown
addArchRGenome(genome = NULL, install = TRUE)
```

Example 3 (r):
```r
addArchRGenome(genome = NULL, install = TRUE)
```

Example 4 (r):
```r
addArchRGenome(genome = NULL, install = TRUE)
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
genomeAnnotation
```

Example 8 (unknown):
```unknown
createGeneAnnnotation()
```

Example 9 (unknown):
```unknown
createGenomeAnnnotation()
```

Example 10 (unknown):
```unknown
# Add ArchR Genome to use globally
addArchRGenome("hg19test2")
```

Example 11 (r):
```r
# Add ArchR Genome to use globally
addArchRGenome("hg19test2")
```

Example 12 (r):
```r
# Add ArchR Genome to use globally
addArchRGenome("hg19test2")
```

---

## Retreive a non-overlapping set of regions from a Genomic Ranges object

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_nonOverlappingGR.html

**Contents:**
- Retreive a non-overlapping set of regions from a Genomic Ranges object
- Arguments
- Examples

This function returns a GRanges object containing a non-overlapping set regions derived from a supplied Genomic Ranges object.

The name of a column in mcols(gr) that should be used to determine how overlapping regions should be resolved. The resolution of overlapping regions also depends on decreasing. For example, if a column named "score" is used for by, decreasing = TRUE means that the highest "score" in the overlap will be retained and decreasing = FALSE means that the lowest "score" in the overlap will be retained.

A boolean value indicating whether the values in the column indicated via by should be ordered in decreasing order. If TRUE, the higher value in by will be retained.

A boolean value indicating whether the output should include extra reporting.

**Examples:**

Example 1 (unknown):
```unknown
nonOverlappingGR.Rd
```

Example 2 (unknown):
```unknown
nonOverlappingGR(gr = NULL, by = "score", decreasing = TRUE, verbose = FALSE)
```

Example 3 (r):
```r
nonOverlappingGR(gr = NULL, by = "score", decreasing = TRUE, verbose = FALSE)
```

Example 4 (r):
```r
nonOverlappingGR(gr = NULL, by = "score", decreasing = TRUE, verbose = FALSE)
```

Example 5 (unknown):
```unknown
decreasing = TRUE
```

Example 6 (unknown):
```unknown
decreasing = FALSE
```

Example 7 (unknown):
```unknown
# Dummy GR
gr <- GRanges(
  seqnames = "chr1",
  ranges = IRanges(
    start = c(1, 4, 11),
    end = c(10, 12, 20)
  ),
  score = c(1, 2, 3)
)

# Non Overlapping
nonOverlappingGR(gr)
```

Example 8 (r):
```r
# Dummy GR
gr <- GRanges(
  seqnames = "chr1",
  ranges = IRanges(
    start = c(1, 4, 11),
    end = c(10, 12, 20)
  ),
  score = c(1, 2, 3)
)

# Non Overlapping
nonOverlappingGR(gr)
```

Example 9 (r):
```r
# Dummy GR
gr <- GRanges(
  seqnames = "chr1",
  ranges = IRanges(
    start = c(1, 4, 11),
    end = c(10, 12, 20)
  ),
  score = c(1, 2, 3)
)

# Non Overlapping
nonOverlappingGR(gr)
```

---

## Get Input Files from paths to create arrows

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getInputFiles.html

**Contents:**
- Get Input Files from paths to create arrows
- Arguments

This function will look for fragment files and bam files in the input paths and return the full path and sample names. Only files that match ".fragments.tsv.gz" and ".bam" will be captured. This function requires there to be a prefix before ".fragments.tsv.gz" or ".bam" because this prefix will be used as the sample name. For example, "Sample1.fragments.tsv.gz" would be imported with the name "Sample1".

A character vector of paths to search for usable input files.

**Examples:**

Example 1 (unknown):
```unknown
getInputFiles.Rd
```

Example 2 (unknown):
```unknown
getInputFiles(paths = NULL)
```

Example 3 (r):
```r
getInputFiles(paths = NULL)
```

Example 4 (r):
```r
getInputFiles(paths = NULL)
```

---

## Extend regions from a Genomic Ranges object

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_extendGR.html

**Contents:**
- Extend regions from a Genomic Ranges object
- Arguments
- Examples

This function extends each region in a Genomic Ranges object by a designated upstream and downstream extension in a strand-aware fashion

The number of basepairs upstream (5') to extend each region in gr in a strand-aware fashion.

The number of basepairs downstream (3') to extend each region in gr in a strand-aware fashion.

**Examples:**

Example 1 (unknown):
```unknown
extendGR.Rd
```

Example 2 (unknown):
```unknown
extendGR(gr = NULL, upstream = NULL, downstream = NULL)
```

Example 3 (r):
```r
extendGR(gr = NULL, upstream = NULL, downstream = NULL)
```

Example 4 (r):
```r
extendGR(gr = NULL, upstream = NULL, downstream = NULL)
```

Example 5 (unknown):
```unknown
# Dummy GR
gr <- GRanges(
  seqnames = "chr1",
  ranges = IRanges(
    start = c(1, 4, 11),
    end = c(10, 12, 20)
  ),
  score = c(1, 2, 3)
)

# Non Overlapping
extendGR(gr, 1, 2)
```

Example 6 (r):
```r
# Dummy GR
gr <- GRanges(
  seqnames = "chr1",
  ranges = IRanges(
    start = c(1, 4, 11),
    end = c(10, 12, 20)
  ),
  score = c(1, 2, 3)
)

# Non Overlapping
extendGR(gr, 1, 2)
```

Example 7 (r):
```r
# Dummy GR
gr <- GRanges(
  seqnames = "chr1",
  ranges = IRanges(
    start = c(1, 4, 11),
    end = c(10, 12, 20)
  ),
  score = c(1, 2, 3)
)

# Non Overlapping
extendGR(gr, 1, 2)
```

---

## Negated Value Matching

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_grapes-ni-grapes.html

**Contents:**
- Negated Value Matching
- Arguments
- Examples

This function is the reciprocal of %in%. See the match funciton in base R.

The value to search for in table.

The set of values to serve as the base for the match function.

**Examples:**

Example 1 (unknown):
```unknown
grapes-ni-grapes.Rd
```

Example 2 (unknown):
```unknown
x %ni% table
```

Example 3 (r):
```r
x %ni% table
```

Example 4 (r):
```r
x %ni% table
```

Example 5 (unknown):
```unknown
#Test
c("A", "B", "C") %ni% c("A", "C")
```

Example 6 (r):
```r
#Test
c("A", "B", "C") %ni% c("A", "C")
```

Example 7 (r):
```r
#Test
c("A", "B", "C") %ni% c("A", "C")
```

---

## Get the fragments from an ArrowFile

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getFragmentsFromArrow.html

**Contents:**
- Get the fragments from an ArrowFile
- Arguments
- Examples

This function retrieves the fragments from a given ArrowFile as a GRanges object.

The path to the ArrowFile from which fragments should be obtained.

A name of a chromosome to be used to subset the fragments GRanges object to a specific chromsome if desired.

A character vector indicating the cell names of a subset of cells from which fragments whould be extracted. This allows for extraction of fragments from only a subset of selected cells. By default, this function will extract all cells from the provided ArrowFile using getCellNames().

A boolean value indicating whether to use verbose output during execution of this function. Can be set to FALSE for a cleaner output.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
getFragmentsFromArrow.Rd
```

Example 2 (unknown):
```unknown
getFragmentsFromArrow(
  ArrowFile = NULL,
  chr = NULL,
  cellNames = NULL,
  verbose = TRUE,
  logFile = createLogFile("getFragmentsFromArrow")
)
```

Example 3 (r):
```r
getFragmentsFromArrow(
  ArrowFile = NULL,
  chr = NULL,
  cellNames = NULL,
  verbose = TRUE,
  logFile = createLogFile("getFragmentsFromArrow")
)
```

Example 4 (r):
```r
getFragmentsFromArrow(
  ArrowFile = NULL,
  chr = NULL,
  cellNames = NULL,
  verbose = TRUE,
  logFile = createLogFile("getFragmentsFromArrow")
)
```

Example 5 (unknown):
```unknown
getCellNames()
```

Example 6 (unknown):
```unknown
#Get Test Arrow
arrow <- getTestArrow()

# Get Fragments
frags <- getFragmentsFromArrow(arrow)
```

Example 7 (r):
```r
#Get Test Arrow
arrow <- getTestArrow()

# Get Fragments
frags <- getFragmentsFromArrow(arrow)
```

Example 8 (r):
```r
#Get Test Arrow
arrow <- getTestArrow()

# Get Fragments
frags <- getFragmentsFromArrow(arrow)
```

---

## Get PBMC Small Test Fragments

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getTestFragments.html

**Contents:**
- Get PBMC Small Test Fragments
- Arguments
- Examples

V1 : This function will download fragments for a small PBMC test dataset. V2 : This function will return test fragments for a small PBMC test dataset in your cwd.

version of test fragments to return

**Examples:**

Example 1 (unknown):
```unknown
getTestFragments.Rd
```

Example 2 (unknown):
```unknown
getTestFragments(version = 2)
```

Example 3 (r):
```r
getTestFragments(version = 2)
```

Example 4 (r):
```r
getTestFragments(version = 2)
```

Example 5 (unknown):
```unknown
# Get Test Fragments
fragments <- getTestFragments()
```

Example 6 (r):
```r
# Get Test Fragments
fragments <- getTestFragments()
```

Example 7 (r):
```r
# Get Test Fragments
fragments <- getTestFragments()
```

---

## Get globally-applied compression level for h5 files

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getArchRH5Level.html

**Contents:**
- Get globally-applied compression level for h5 files
- Examples

This function will get the default compression level to be used for h5 file execution across all ArchR functions.

**Examples:**

Example 1 (unknown):
```unknown
getArchRH5Level.Rd
```

Example 2 (unknown):
```unknown
getArchRH5Level()
```

Example 3 (r):
```r
getArchRH5Level()
```

Example 4 (r):
```r
getArchRH5Level()
```

Example 5 (unknown):
```unknown
# Get ArchR H5 Compression level
getArchRH5Level()
```

Example 6 (r):
```r
# Get ArchR H5 Compression level
getArchRH5Level()
```

Example 7 (r):
```r
# Get ArchR H5 Compression level
getArchRH5Level()
```

---

## Get Relevant Data For ArchR Tutorials

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getTutorialData.html

**Contents:**
- Get Relevant Data For ArchR Tutorials
- Arguments
- Examples

This function will download data for a given tutorial and return the input files required for ArchR.

The name of the available tutorial for which to retreive the tutorial data. The main option is "Hematopoiesis". "Hematopoiesis" is a small scATAC-seq dataset that spans the hematopoieitic hierarchy from stem cells to differentiated cells. This dataset is made up of cells from peripheral blood, bone marrow, and CD34+ sorted bone marrow. The second option is "Test" which is downloading a small test PBMC fragments file mainly used to test the url capabilities of this function.

The number of threads to be used for parallel computing.

**Examples:**

Example 1 (unknown):
```unknown
getTutorialData.Rd
```

Example 2 (unknown):
```unknown
getTutorialData(tutorial = "hematopoiesis", threads = getArchRThreads())
```

Example 3 (r):
```r
getTutorialData(tutorial = "hematopoiesis", threads = getArchRThreads())
```

Example 4 (r):
```r
getTutorialData(tutorial = "hematopoiesis", threads = getArchRThreads())
```

Example 5 (unknown):
```unknown
# Get Tutorial Fragments using `test` since its smaller
fragments <- getTutorialData(tutorial = "test")
```

Example 6 (r):
```r
# Get Tutorial Fragments using `test` since its smaller
fragments <- getTutorialData(tutorial = "test")
```

Example 7 (r):
```r
# Get Tutorial Fragments using `test` since its smaller
fragments <- getTutorialData(tutorial = "test")
```

---

## Get Marker Features from a marker summarized experiment

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getMarkers.html

**Contents:**
- Get Marker Features from a marker summarized experiment
- Arguments
- Examples

This function will identify Markers and return a List of Features or a GRangesList for each group of significant marker features.

A SummarizedExperiment object returned by getMarkerFeatures().

A valid-syntax logical statement that defines which marker features from seMarker. cutoff can contain any of the assayNames from seMarker.

An integer that indicates the maximum number of features to return per group.

A boolean indicating whether to return as a GRanges object. Only valid when seMarker is computed for a PeakMatrix.

**Examples:**

Example 1 (unknown):
```unknown
getMarkers.Rd
```

Example 2 (unknown):
```unknown
getMarkers(
  seMarker = NULL,
  cutOff = "FDR <= 0.1 & Log2FC >= 0.5",
  n = NULL,
  returnGR = FALSE
)
```

Example 3 (r):
```r
getMarkers(
  seMarker = NULL,
  cutOff = "FDR <= 0.1 & Log2FC >= 0.5",
  n = NULL,
  returnGR = FALSE
)
```

Example 4 (r):
```r
getMarkers(
  seMarker = NULL,
  cutOff = "FDR <= 0.1 & Log2FC >= 0.5",
  n = NULL,
  returnGR = FALSE
)
```

Example 5 (unknown):
```unknown
SummarizedExperiment
```

Example 6 (unknown):
```unknown
getMarkerFeatures()
```

Example 7 (unknown):
```unknown
#Get Test Project
proj <- getTestProject()

#Get Markers
seMarker <- getMarkerFeatures(
  ArchRProj = proj, 
  useMatrix = "PeakMatrix", 
  testMethod = "binomial", 
  binarize = TRUE
)

#Get Markers
getMarkers(seMarker)
```

Example 8 (r):
```r
#Get Test Project
proj <- getTestProject()

#Get Markers
seMarker <- getMarkerFeatures(
  ArchRProj = proj, 
  useMatrix = "PeakMatrix", 
  testMethod = "binomial", 
  binarize = TRUE
)

#Get Markers
getMarkers(seMarker)
```

Example 9 (r):
```r
#Get Test Project
proj <- getTestProject()

#Get Markers
seMarker <- getMarkerFeatures(
  ArchRProj = proj, 
  useMatrix = "PeakMatrix", 
  testMethod = "binomial", 
  binarize = TRUE
)

#Get Markers
getMarkers(seMarker)
```

---

## Correlate Trajectories

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_correlateTrajectories.html

**Contents:**
- Correlate Trajectories
- Arguments
- Examples

This function will correlate 2 trajectory matrices from getTrajectory.

A SummarizedExperiment object that results from calling getTrajectory().

A SummarizedExperiment object that results from calling getTrajectory().

A numeric describing the cutoff for determining correlated features.

The "Variance Quantile Cutoff" to be used for identifying the top variable features across seTrajectory1. Only features with a variance above the provided quantile will be retained.

The "Variance Quantile Cutoff" to be used for identifying the top variable features across seTrajectory2. Only features with a variance above the provided quantile will be retained.

A character vector describing how to filter names in matrix 1. Options include "underscore", "dash", "numeric" and "dot". The string portion prior to these will be kept.

A character vector describing how to filter names in matrix 2. Options include "underscore", "dash", "numeric" and "dot". The string portion prior to these will be kept.

A boolean describing whether to use range overlap matching for correlation analysis.

A character describing where to resize the coordinates of seTrajectory1. Options include "start", "center", "end".

A character describing where to resize the coordinates of seTrajectory2. Options include "start", "center", "end".

A integer specifying the maximum distance between the coordinates of seTrajectory1 and seTrajectory2 for computing correlations.

A boolean describing whether to log2 normalize seTrajectory1.

A boolean describing whether to log2 normalize seTrajectory2.

A boolean value that determines whether analysis should continue if resizing coordinates in seTrajectory1 or seTrajectory2 does not align with the strandedness. Only when useRanges = TRUE.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
correlateTrajectories.Rd
```

Example 2 (unknown):
```unknown
correlateTrajectories(
  seTrajectory1 = NULL,
  seTrajectory2 = NULL,
  corCutOff = 0.5,
  varCutOff1 = 0.8,
  varCutOff2 = 0.8,
  removeFromName1 = c("underscore", "dash"),
  removeFromName2 = c("underscore", "dash"),
  useRanges = FALSE,
  fix1 = "center",
  fix2 = "start",
  maxDist = 250000,
  log2Norm1 = TRUE,
  log2Norm2 = TRUE,
  force = FALSE,
  logFile = createLogFile("correlateTrajectories")
)
```

Example 3 (r):
```r
correlateTrajectories(
  seTrajectory1 = NULL,
  seTrajectory2 = NULL,
  corCutOff = 0.5,
  varCutOff1 = 0.8,
  varCutOff2 = 0.8,
  removeFromName1 = c("underscore", "dash"),
  removeFromName2 = c("underscore", "dash"),
  useRanges = FALSE,
  fix1 = "center",
  fix2 = "start",
  maxDist = 250000,
  log2Norm1 = TRUE,
  log2Norm2 = TRUE,
  force = FALSE,
  logFile = createLogFile("correlateTrajectories")
)
```

Example 4 (r):
```r
correlateTrajectories(
  seTrajectory1 = NULL,
  seTrajectory2 = NULL,
  corCutOff = 0.5,
  varCutOff1 = 0.8,
  varCutOff2 = 0.8,
  removeFromName1 = c("underscore", "dash"),
  removeFromName2 = c("underscore", "dash"),
  useRanges = FALSE,
  fix1 = "center",
  fix2 = "start",
  maxDist = 250000,
  log2Norm1 = TRUE,
  log2Norm2 = TRUE,
  force = FALSE,
  logFile = createLogFile("correlateTrajectories")
)
```

Example 5 (unknown):
```unknown
SummarizedExperiment
```

Example 6 (unknown):
```unknown
getTrajectory()
```

Example 7 (unknown):
```unknown
SummarizedExperiment
```

Example 8 (unknown):
```unknown
getTrajectory()
```

Example 9 (unknown):
```unknown
seTrajectory1
```

Example 10 (unknown):
```unknown
seTrajectory2
```

Example 11 (unknown):
```unknown
seTrajectory1
```

Example 12 (unknown):
```unknown
seTrajectory2
```

Example 13 (unknown):
```unknown
seTrajectory1
```

Example 14 (unknown):
```unknown
seTrajectory2
```

Example 15 (unknown):
```unknown
seTrajectory1
```

Example 16 (unknown):
```unknown
seTrajectory2
```

Example 17 (unknown):
```unknown
seTrajectory1
```

Example 18 (unknown):
```unknown
seTrajectory2
```

Example 19 (unknown):
```unknown
useRanges = TRUE
```

Example 20 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)

#Get Trajectories
seTraj1 <- getTrajectory(proj, useMatrix = "GeneScoreMatrix")
seTraj2 <- getTrajectory(proj, useMatrix = "GeneIntegrationMatrix")

#Correlate
corTraj <- correlateTrajectories(seTraj1, seTraj2, corCutOff = 0.35, varCutOff1 = 0.6, varCutOff2 = 0.6)
```

Example 21 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)

#Get Trajectories
seTraj1 <- getTrajectory(proj, useMatrix = "GeneScoreMatrix")
seTraj2 <- getTrajectory(proj, useMatrix = "GeneIntegrationMatrix")

#Correlate
corTraj <- correlateTrajectories(seTraj1, seTraj2, corCutOff = 0.35, varCutOff1 = 0.6, varCutOff2 = 0.6)
```

Example 22 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)

#Get Trajectories
seTraj1 <- getTrajectory(proj, useMatrix = "GeneScoreMatrix")
seTraj2 <- getTrajectory(proj, useMatrix = "GeneIntegrationMatrix")

#Correlate
corTraj <- correlateTrajectories(seTraj1, seTraj2, corCutOff = 0.35, varCutOff1 = 0.6, varCutOff2 = 0.6)
```

---

## Get PBMC Small Test Project

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getTestProject.html

**Contents:**
- Get PBMC Small Test Project
- Arguments
- Examples

V1 : This function will download an ArchRProject for a small PBMC test dataset. V2 : This function will return an ArchRProject for a small PBMC test dataset in your cwd.

version of test fragments to return

**Examples:**

Example 1 (unknown):
```unknown
getTestProject.Rd
```

Example 2 (unknown):
```unknown
getTestProject(version = 2)
```

Example 3 (r):
```r
getTestProject(version = 2)
```

Example 4 (r):
```r
getTestProject(version = 2)
```

Example 5 (unknown):
```unknown
# Get Test Project
proj <- getTestProject()
```

Example 6 (r):
```r
# Get Test Project
proj <- getTestProject()
```

Example 7 (r):
```r
# Get Test Project
proj <- getTestProject()
```

---

## Add a globally-applied compression level for h5 files

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addArchRH5Level.html

**Contents:**
- Add a globally-applied compression level for h5 files
- Arguments
- Examples

This function will set the default compression level to be used for h5 file execution across all ArchR functions.

The default compression level to be used for h5 file execution across all ArchR functions.

**Examples:**

Example 1 (unknown):
```unknown
addArchRH5Level.Rd
```

Example 2 (unknown):
```unknown
addArchRH5Level(level = 0)
```

Example 3 (r):
```r
addArchRH5Level(level = 0)
```

Example 4 (r):
```r
addArchRH5Level(level = 0)
```

Example 5 (unknown):
```unknown
# Add ArchR H5 Compression level
addArchRH5Level()
```

Example 6 (r):
```r
# Add ArchR H5 Compression level
addArchRH5Level()
```

Example 7 (r):
```r
# Add ArchR H5 Compression level
addArchRH5Level()
```

---

## Get ArchR Logging

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getArchRLogging.html

**Contents:**
- Get ArchR Logging
- Examples

This function will get ArchR logging

**Examples:**

Example 1 (unknown):
```unknown
getArchRLogging.Rd
```

Example 2 (unknown):
```unknown
getArchRLogging()
```

Example 3 (r):
```r
getArchRLogging()
```

Example 4 (r):
```r
getArchRLogging()
```

Example 5 (unknown):
```unknown
# Get ArchR Logging
getArchRLogging()
```

Example 6 (r):
```r
# Get ArchR Logging
getArchRLogging()
```

Example 7 (r):
```r
# Get ArchR Logging
getArchRLogging()
```

---

## Filters unwanted seqlevels from a Genomic Ranges object or similar object

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_filterChrGR.html

**Contents:**
- Filters unwanted seqlevels from a Genomic Ranges object or similar object
- Arguments
- Examples

This function allows for removal of manually designated or more broadly undesirable seqlevels from a Genomic Ranges object or similar object

A GRanges object or another object containing seqlevels.

A character vector indicating the seqlevels that should be removed if manual removal is desired for certain seqlevels. If no manual removal is desired, remove should be set to NULL.

A boolean value indicating whether to remove all seqlevels whose names contain an underscore (for example "chr11_KI270721v1_random").

A boolean value indicating whether only standard chromosomes should be kept. Standard chromosomes are defined by GenomeInfoDb::keepStandardChromosomes().

The name of the pruning method to use (fromGenomeInfoDb::seqinfo()) when seqlevels must be removed from a GRanges object. When some of the seqlevels to drop from the given GRanges object are in use (i.e. have ranges on them), the ranges on these sequences need to be removed before the seqlevels can be dropped. Four pruning modes are currently defined: "error", "coarse", "fine", and "tidy".

**Examples:**

Example 1 (unknown):
```unknown
filterChrGR.Rd
```

Example 2 (unknown):
```unknown
filterChrGR(
  gr = NULL,
  remove = NULL,
  underscore = TRUE,
  standard = TRUE,
  pruningMode = "coarse"
)
```

Example 3 (r):
```r
filterChrGR(
  gr = NULL,
  remove = NULL,
  underscore = TRUE,
  standard = TRUE,
  pruningMode = "coarse"
)
```

Example 4 (r):
```r
filterChrGR(
  gr = NULL,
  remove = NULL,
  underscore = TRUE,
  standard = TRUE,
  pruningMode = "coarse"
)
```

Example 5 (unknown):
```unknown
GenomeInfoDb::keepStandardChromosomes()
```

Example 6 (unknown):
```unknown
GenomeInfoDb::seqinfo()
```

Example 7 (unknown):
```unknown
# Add ArchR Genome
addArchRGenome("hg19test2")

# Filter Chr
filterChrGR(getChromSizes(), remove = "chr5")
```

Example 8 (r):
```r
# Add ArchR Genome
addArchRGenome("hg19test2")

# Filter Chr
filterChrGR(getChromSizes(), remove = "chr5")
```

Example 9 (r):
```r
# Add ArchR Genome
addArchRGenome("hg19test2")

# Filter Chr
filterChrGR(getChromSizes(), remove = "chr5")
```

---

## Get globally-applied number of threads to use for parallel computing.

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getArchRThreads.html

**Contents:**
- Get globally-applied number of threads to use for parallel computing.
- Examples

This function will get the number of threads to be used for parallel execution across all ArchR functions.

**Examples:**

Example 1 (unknown):
```unknown
getArchRThreads.Rd
```

Example 2 (unknown):
```unknown
getArchRThreads()
```

Example 3 (r):
```r
getArchRThreads()
```

Example 4 (r):
```r
getArchRThreads()
```

Example 5 (unknown):
```unknown
# Get ArchR Threads
getArchRThreads()
```

Example 6 (r):
```r
# Get ArchR Threads
getArchRThreads()
```

Example 7 (r):
```r
# Get ArchR Threads
getArchRThreads()
```

---

## Create a genome annotation object for ArchR

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_createGenomeAnnotation.html

**Contents:**
- Create a genome annotation object for ArchR
- Arguments
- Examples

This function will create a genome annotation object that can be used for creating ArrowFiles or an ArchRProject, etc.

Either (i) a string that is a valid BSgenome or (ii) a BSgenome object (ie "hg38" or "BSgenome.Hsapiens.UCSC.hg38").

A GRanges object containing chromosome start and end coordinates.

A GRanges object containing regions that should be excluded from analyses due to unwanted biases.

A boolean value indicating whether non-standard chromosome scaffolds should be excluded. These "non-standard" chromosomes are defined by filterChrGR() and by manual annotation using the filterChr parameter.

A character vector indicating the seqlevels that should be removed if manual removal is desired for certain seqlevels. If no manual removal is desired, filterChr should be set to NULL. If filter is set to TRUE but filterChr is set to NULL, non-standard chromosomes will still be removed as defined in filterChrGR().

**Examples:**

Example 1 (unknown):
```unknown
createGenomeAnnotation.Rd
```

Example 2 (unknown):
```unknown
createGenomeAnnotation(
  genome = NULL,
  chromSizes = NULL,
  blacklist = NULL,
  filter = TRUE,
  filterChr = c("chrM")
)
```

Example 3 (r):
```r
createGenomeAnnotation(
  genome = NULL,
  chromSizes = NULL,
  blacklist = NULL,
  filter = TRUE,
  filterChr = c("chrM")
)
```

Example 4 (r):
```r
createGenomeAnnotation(
  genome = NULL,
  chromSizes = NULL,
  blacklist = NULL,
  filter = TRUE,
  filterChr = c("chrM")
)
```

Example 5 (unknown):
```unknown
filterChrGR()
```

Example 6 (unknown):
```unknown
filterChrGR()
```

Example 7 (python):
```python
if (!require("BSgenome.Hsapiens.UCSC.hg19", quietly = TRUE)) BiocManager::install("BSgenome.Hsapiens.UCSC.hg19", update = FALSE)
library(BSgenome.Hsapiens.UCSC.hg19)

# Get Genome
genome <- BSgenome.Hsapiens.UCSC.hg19

# Create Genome Annotation
genomeAnno <- createGenomeAnnotation(genome)

# Also can create from a string if BSgenome exists
genomeAnno <- createGenomeAnnotation("hg19")
```

Example 8 (r):
```r
if (!require("BSgenome.Hsapiens.UCSC.hg19", quietly = TRUE)) BiocManager::install("BSgenome.Hsapiens.UCSC.hg19", update = FALSE)
library(BSgenome.Hsapiens.UCSC.hg19)

# Get Genome
genome <- BSgenome.Hsapiens.UCSC.hg19

# Create Genome Annotation
genomeAnno <- createGenomeAnnotation(genome)

# Also can create from a string if BSgenome exists
genomeAnno <- createGenomeAnnotation("hg19")
```

Example 9 (r):
```r
if (!require("BSgenome.Hsapiens.UCSC.hg19", quietly = TRUE)) BiocManager::install("BSgenome.Hsapiens.UCSC.hg19", update = FALSE)
library(BSgenome.Hsapiens.UCSC.hg19)

# Get Genome
genome <- BSgenome.Hsapiens.UCSC.hg19

# Create Genome Annotation
genomeAnno <- createGenomeAnnotation(genome)

# Also can create from a string if BSgenome exists
genomeAnno <- createGenomeAnnotation("hg19")
```

---

## Get PBMC Small Test Arrow file

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getTestArrow.html

**Contents:**
- Get PBMC Small Test Arrow file
- Arguments
- Examples

V2 : This function will return a test arrow file in your cwd.

version of test arrow to return

**Examples:**

Example 1 (unknown):
```unknown
getTestArrow.Rd
```

Example 2 (unknown):
```unknown
getTestArrow(version = 2)
```

Example 3 (r):
```r
getTestArrow(version = 2)
```

Example 4 (r):
```r
getTestArrow(version = 2)
```

Example 5 (unknown):
```unknown
# Get Test Arrow
arrow <- getTestArrow()
```

Example 6 (r):
```r
# Get Test Arrow
arrow <- getTestArrow()
```

Example 7 (r):
```r
# Get Test Arrow
arrow <- getTestArrow()
```

---

## Get Valid Barcodes from 10x Cell Ranger output to pre-filter barcodes

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getValidBarcodes.html

**Contents:**
- Get Valid Barcodes from 10x Cell Ranger output to pre-filter barcodes
- Arguments

This function will read in processed 10x cell ranger files and identify barcodes that are associated with a cell that passed QC.

A character vector of names from 10x CSV files to be read in for identification of valid cell barcodes.

A character vector containing the sample names to be associated with each individual entry in csvFiles.

**Examples:**

Example 1 (unknown):
```unknown
getValidBarcodes.Rd
```

Example 2 (unknown):
```unknown
getValidBarcodes(csvFiles = NULL, sampleNames = NULL)
```

Example 3 (r):
```r
getValidBarcodes(csvFiles = NULL, sampleNames = NULL)
```

Example 4 (r):
```r
getValidBarcodes(csvFiles = NULL, sampleNames = NULL)
```

---

## Set ArchR Verbosity for Log Messaging

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getArchRVerbose.html

**Contents:**
- Set ArchR Verbosity for Log Messaging
- Examples

This function will get ArchR logging verbosity.

**Examples:**

Example 1 (unknown):
```unknown
getArchRVerbose.Rd
```

Example 2 (unknown):
```unknown
getArchRVerbose()
```

Example 3 (r):
```r
getArchRVerbose()
```

Example 4 (r):
```r
getArchRVerbose()
```

Example 5 (unknown):
```unknown
# Get ArchR Verbose
addArchRVerbose()
```

Example 6 (r):
```r
# Get ArchR Verbose
addArchRVerbose()
```

Example 7 (r):
```r
# Get ArchR Verbose
addArchRVerbose()
```

---
