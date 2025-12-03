# Archr-Local - Data Preparation

**Pages:** 9

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_input-file-types-in-archr.html

**Contents:**
- 3.4 Input File Types in ArchR

ArchR can utilize multiple input formats of scATAC-seq data which is most frequently in the format of fragment files and BAM files. Fragment files are tabix-sorted text files containing each scATAC-seq fragment and the corresponding cell ID, one fragment per line. BAM files are binarized tabix-sorted files that contain each scATAC-seq fragment, raw sequence, cellular barcode id and other information. The input format used will depend on the pre-processing pipeline used. For example, the 10x Genomics Cell Ranger software returns fragment files while sci-ATAC-seq applications would use BAM files. ArchR uses scanTabix to read fragment files and scanBam to read BAM files. During this input process, inputs are chunked and each input chunk is converted into a compressed table-based representation of fragments containing each fragment chromosome, offset-adjusted chromosome start position, offset-adjusted chromosome end position, and cellular barcode ID. These chunk-wise fragments are then stored in a temporary HDF5-formatted file to preserve memory usage while maintaining rapid access to each chunk. Finally, all chunks associated with each chromosome are read, organized, and re-written to an Arrow file within a single HDF5 group called “fragments”. This pre-chunking procedure enables ArchR to process extremely large input files efficiently and with low memory usage, enabling full utilization of parallel processing.

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_importing-data-and-setting-up-a-multiome-project.html

**Contents:**
- 21.1 Importing data and setting up a Multiome project

First, it is worth noting that the datasets used in this chapter are different from the datasets used in the other chapters and we will be creating a new ArchRProject here. For this reason, and to make this chapter a standalone, we will repeat operations from other parts of the manual.

Lets start by loading ArchR and setting up our genome (hg38 in this case), our threads (which are system dependent so you should change that based on your computational resources), and our random seed.

We can download the files associated with the multiome tutorial just like we did for the main tutorial but using tutorial = "Multiome".

If we inspect inputFiles you can see that we have a .fragments.tsv.gz file and a filtered_feature_bc_matrix.h5 file for each sample. These two files are both standard outputs of the 10x Genomics cellranger-arc pipeline.

The first thing we need to do is separate out the scATAC-seq input files from the scRNA-seq input files. Here, we are doing that using grep() but you can also do it manually however you want. The important thing is to end up with a named vector of files corresponding to the scATAC-seq data and a named vector of files corresponding to the scRNA-seq data and that the names of the corresponding samples match!

For clarity, the above code is the same as doing this manually:

You can see that the names in these vectors match which is what will be used to link the files together upon import.

As in the main tutorial, the first step is to create ArrowFiles from the scATAC-seq fragment files.

Then we create an ArchRProject object from those ArrowFiles

Now that we’ve handled the scATAC-seq data, we turn out attention to the scRNA-seq data. ArchR provides the import10xFeatureMatrix() function which will perform this automatically for all of the filtered_feature_bc_matrix.h5 files in your data set. While this process may seem straightforward, there are a few things going on under-the-hood which are important to understand. First, the filtered_feature_bc_matrix.h5 created by cellranger-arc are not always perfectly matched across samples. For example, ArchR will throw an error if your various scRNA-seq input files do not match based on the gene names or the metadata columns because we view this as an unforseen incompatibility between data, potentially caused by alignment to different reference genomes or something similar. There are also more permissible mismatches that occur across these input files. Relatively frequently, the transcript-level data that is associated with each gene can vary slightly across samples for reasons that aren’t completely clear. For more information, see this post. Because of this, you have to decide what to do when these minor conflicts arise. We provide two options which are controlled by the strictMatch parameter. If you want to try to keep the genes with mis-matched metadata information, set strictMatch = FALSE which will coerce all samples to match the metadata information of the first sample from your input. Alternatively, if you would prefer to remove genes whose metadata is mis-matched across samples, you can set strictMatch = TRUE which will remove the offending genes from all samples. This is often a very small number of genes so it is unlikely to affect your analysis either way.

In this tutorial data, there actually aren’t any examples of this transcript-level metadata mismatch. But if there were, ArchR would output warnings to tell you about the genes that were being excluded or coerced. However, what you do see is a warning that some of the features (genes) did not have an “interval” (or genomic location) present in the 10x input file. This is most frequently the case for genes encoded on the mitochondrial DNA but could in theory happen for other genes in other species as well. This causes problems for ArchR because we assume that every gene has a position in the genome. To get around this problem, ArchR will default to assigning these genes a fake genomic position on “chrNA”. All of these genes will then get excluded from downstream analyses. If you want to rescue these genes, then you must provide this information via the features parameter. This is most easily done using an Ensembl database object from BioConductor. The below code assumes that you have installed the EnsDb.Hsapiens.v86 package from BioConductor.

After supplying the genes to the features param, you can see that all of the genes encoded on the mitochondrial genome are rescued.

The next thing that we want to do is add this scRNA-seq data to our ArchRProject via the addGeneExpressionMatrix() function. However, there is some tidying up that we need to do before we are ready to do that. Inherent in how the multiomic data is generated, you will likely have cells that pass scRNA-seq quality control but not scATAC-seq quality control and vice versa. This can cause problems downstream with other ArchR functions that expect every cell to have every data type. For example, if you were to add gene expression data for only a subset of cells and then try to perform addIterativeLSI() on the corresponding GeneExpressionMatrix, ArchR would not know what to do with the cells that were missing data in the GeneExpressionMatrix. Because our ArchRProject is anchored in the scATAC-seq data, we first check to see how many cells in our project (the ones that have passed scATAC-seq quality control) are not also in our scRNA-seq data

Though not many cells in this case, we need to remove these cells from our project before proceeding. We do this using the subsetArchRProject() function and saving this as a new ArchRProject called projMulti2. Again, this removal isn’t explicitly necessary but there are downstream ArchR functions that could break if all cells dont have both data types so the safest thing to do is remove them.

Finally, we are ready to add the gene expression data to our project. You’ll notice here another parameter called strictMatch. When strictMatch = TRUE, this will ensure that all cells in the ArchRProject are also represented in the seRNA object. This is a nice fail-safe to make sure that the above project subsetting went smoothly. If strictMatch = FALSE (the default), then this function will merely throw a warning telling you that not all of your cells have scRNA-seq information and that this could cause problems downstream.

The last thing that we will do during this project setup phase is filter out any doublets.

**Examples:**

Example 1 (unknown):
```unknown
ArchRProject
```

Example 2 (unknown):
```unknown
library(ArchR)
addArchRGenome("hg38")
## Setting default genome to Hg38.
addArchRThreads(8)
## Setting default number of Parallel threads to 8.
addArchRLocking(locking = TRUE)
## Setting ArchRLocking to TRUE.
set.seed(1)
```

Example 3 (r):
```r
library(ArchR)
addArchRGenome("hg38")
## Setting default genome to Hg38.
addArchRThreads(8)
## Setting default number of Parallel threads to 8.
addArchRLocking(locking = TRUE)
## Setting ArchRLocking to TRUE.
set.seed(1)
```

Example 4 (r):
```r
library(ArchR)
addArchRGenome("hg38")
## Setting default genome to Hg38.
addArchRThreads(8)
## Setting default number of Parallel threads to 8.
addArchRLocking(locking = TRUE)
## Setting ArchRLocking to TRUE.
set.seed(1)
```

Example 5 (unknown):
```unknown
tutorial = "Multiome"
```

Example 6 (unknown):
```unknown
inputFiles <- getTutorialData(tutorial = "Multiome")
## Downloading files to Multiome...
```

Example 7 (r):
```r
inputFiles <- getTutorialData(tutorial = "Multiome")
## Downloading files to Multiome...
```

Example 8 (r):
```r
inputFiles <- getTutorialData(tutorial = "Multiome")
## Downloading files to Multiome...
```

Example 9 (unknown):
```unknown
.fragments.tsv.gz
```

Example 10 (unknown):
```unknown
filtered_feature_bc_matrix.h5
```

Example 11 (unknown):
```unknown
cellranger-arc
```

Example 12 (unknown):
```unknown
inputFiles
##                                            pbmc_sorted_3k 
##                "Multiome/pbmc_sorted_3k.fragments.tsv.gz" 
##                                          pbmc_unsorted_3k 
##              "Multiome/pbmc_unsorted_3k.fragments.tsv.gz" 
##                                            pbmc_sorted_3k 
##   "Multiome/pbmc_sorted_3k.filtered_feature_bc_matrix.h5" 
##                                          pbmc_unsorted_3k 
## "Multiome/pbmc_unsorted_3k.filtered_feature_bc_matrix.h5"
```

Example 13 (r):
```r
inputFiles
##                                            pbmc_sorted_3k 
##                "Multiome/pbmc_sorted_3k.fragments.tsv.gz" 
##                                          pbmc_unsorted_3k 
##              "Multiome/pbmc_unsorted_3k.fragments.tsv.gz" 
##                                            pbmc_sorted_3k 
##   "Multiome/pbmc_sorted_3k.filtered_feature_bc_matrix.h5" 
##                                          pbmc_unsorted_3k 
## "Multiome/pbmc_unsorted_3k.filtered_feature_bc_matrix.h5"
```

Example 14 (r):
```r
inputFiles
##                                            pbmc_sorted_3k 
##                "Multiome/pbmc_sorted_3k.fragments.tsv.gz" 
##                                          pbmc_unsorted_3k 
##              "Multiome/pbmc_unsorted_3k.fragments.tsv.gz" 
##                                            pbmc_sorted_3k 
##   "Multiome/pbmc_sorted_3k.filtered_feature_bc_matrix.h5" 
##                                          pbmc_unsorted_3k 
## "Multiome/pbmc_unsorted_3k.filtered_feature_bc_matrix.h5"
```

Example 15 (unknown):
```unknown
atacFiles <- inputFiles[grep(pattern = "\\.fragments.tsv.gz$", x = inputFiles)]
rnaFiles <- inputFiles[grep(pattern = "\\.filtered_feature_bc_matrix.h5$", x = inputFiles)]
```

Example 16 (r):
```r
atacFiles <- inputFiles[grep(pattern = "\\.fragments.tsv.gz$", x = inputFiles)]
rnaFiles <- inputFiles[grep(pattern = "\\.filtered_feature_bc_matrix.h5$", x = inputFiles)]
```

Example 17 (r):
```r
atacFiles <- inputFiles[grep(pattern = "\\.fragments.tsv.gz$", x = inputFiles)]
rnaFiles <- inputFiles[grep(pattern = "\\.filtered_feature_bc_matrix.h5$", x = inputFiles)]
```

Example 18 (unknown):
```unknown
atacFiles <- c("pbmc_sorted_3k" = "Multiome/pbmc_sorted_3k.fragments.tsv.gz", "pbmc_unsorted_3k" = "Multiome/pbmc_unsorted_3k.fragments.tsv.gz")
rnaFiles <- c("pbmc_sorted_3k" = "Multiome/pbmc_sorted_3k.filtered_feature_bc_matrix.h5", "pbmc_unsorted_3k" = "Multiome/pbmc_unsorted_3k.filtered_feature_bc_matrix.h5")
```

Example 19 (r):
```r
atacFiles <- c("pbmc_sorted_3k" = "Multiome/pbmc_sorted_3k.fragments.tsv.gz", "pbmc_unsorted_3k" = "Multiome/pbmc_unsorted_3k.fragments.tsv.gz")
rnaFiles <- c("pbmc_sorted_3k" = "Multiome/pbmc_sorted_3k.filtered_feature_bc_matrix.h5", "pbmc_unsorted_3k" = "Multiome/pbmc_unsorted_3k.filtered_feature_bc_matrix.h5")
```

Example 20 (r):
```r
atacFiles <- c("pbmc_sorted_3k" = "Multiome/pbmc_sorted_3k.fragments.tsv.gz", "pbmc_unsorted_3k" = "Multiome/pbmc_unsorted_3k.fragments.tsv.gz")
rnaFiles <- c("pbmc_sorted_3k" = "Multiome/pbmc_sorted_3k.filtered_feature_bc_matrix.h5", "pbmc_unsorted_3k" = "Multiome/pbmc_unsorted_3k.filtered_feature_bc_matrix.h5")
```

Example 21 (unknown):
```unknown
names(atacFiles)
## [1] "pbmc_sorted_3k"   "pbmc_unsorted_3k"
names(rnaFiles)
## [1] "pbmc_sorted_3k"   "pbmc_unsorted_3k"
all.equal(names(atacFiles), names(rnaFiles))
## [1] TRUE
```

Example 22 (r):
```r
names(atacFiles)
## [1] "pbmc_sorted_3k"   "pbmc_unsorted_3k"
names(rnaFiles)
## [1] "pbmc_sorted_3k"   "pbmc_unsorted_3k"
all.equal(names(atacFiles), names(rnaFiles))
## [1] TRUE
```

Example 23 (r):
```r
names(atacFiles)
## [1] "pbmc_sorted_3k"   "pbmc_unsorted_3k"
names(rnaFiles)
## [1] "pbmc_sorted_3k"   "pbmc_unsorted_3k"
all.equal(names(atacFiles), names(rnaFiles))
## [1] TRUE
```

Example 24 (unknown):
```unknown
ArrowFiles <- createArrowFiles(
  inputFiles = atacFiles,
  sampleNames = names(atacFiles),
  minTSS = 4,
  minFrags = 1000,
  addTileMat = TRUE,
  addGeneScoreMat = TRUE
)
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## ArchR logging to : ArchRLogs/ArchR-createArrows-96aeb8df5-Date-2025-02-06_Time-03-35-55.533788.log
## If there is an issue, please report to github with logFile!
## Cleaning Temporary Files
## subThreading Disabled since ArchRLocking is TRUE see `addArchRLocking`
## 2025-02-06 03:35:56.187222 : Batch Execution w/ safelapply!, 0 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-createArrows-96aeb8df5-Date-2025-02-06_Time-03-35-55.533788.log
```

Example 25 (r):
```r
ArrowFiles <- createArrowFiles(
  inputFiles = atacFiles,
  sampleNames = names(atacFiles),
  minTSS = 4,
  minFrags = 1000,
  addTileMat = TRUE,
  addGeneScoreMat = TRUE
)
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## ArchR logging to : ArchRLogs/ArchR-createArrows-96aeb8df5-Date-2025-02-06_Time-03-35-55.533788.log
## If there is an issue, please report to github with logFile!
## Cleaning Temporary Files
## subThreading Disabled since ArchRLocking is TRUE see `addArchRLocking`
## 2025-02-06 03:35:56.187222 : Batch Execution w/ safelapply!, 0 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-createArrows-96aeb8df5-Date-2025-02-06_Time-03-35-55.533788.log
```

Example 26 (r):
```r
ArrowFiles <- createArrowFiles(
  inputFiles = atacFiles,
  sampleNames = names(atacFiles),
  minTSS = 4,
  minFrags = 1000,
  addTileMat = TRUE,
  addGeneScoreMat = TRUE
)
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## ArchR logging to : ArchRLogs/ArchR-createArrows-96aeb8df5-Date-2025-02-06_Time-03-35-55.533788.log
## If there is an issue, please report to github with logFile!
## Cleaning Temporary Files
## subThreading Disabled since ArchRLocking is TRUE see `addArchRLocking`
## 2025-02-06 03:35:56.187222 : Batch Execution w/ safelapply!, 0 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-createArrows-96aeb8df5-Date-2025-02-06_Time-03-35-55.533788.log
```

Example 27 (unknown):
```unknown
ArchRProject
```

Example 28 (python):
```python
projMulti1 <- ArchRProject(ArrowFiles = ArrowFiles)
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## Validating Arrows...
## Getting SampleNames...
## 
## Copying ArrowFiles to Ouptut Directory! If you want to save disk space set copyArrows = FALSE
## 1 2 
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

Example 29 (r):
```r
projMulti1 <- ArchRProject(ArrowFiles = ArrowFiles)
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## Validating Arrows...
## Getting SampleNames...
## 
## Copying ArrowFiles to Ouptut Directory! If you want to save disk space set copyArrows = FALSE
## 1 2 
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

Example 30 (r):
```r
projMulti1 <- ArchRProject(ArrowFiles = ArrowFiles)
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## Validating Arrows...
## Getting SampleNames...
## 
## Copying ArrowFiles to Ouptut Directory! If you want to save disk space set copyArrows = FALSE
## 1 2 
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

Example 31 (unknown):
```unknown
import10xFeatureMatrix()
```

Example 32 (unknown):
```unknown
filtered_feature_bc_matrix.h5
```

Example 33 (unknown):
```unknown
filtered_feature_bc_matrix.h5
```

Example 34 (unknown):
```unknown
cellranger-arc
```

Example 35 (unknown):
```unknown
strictMatch
```

Example 36 (unknown):
```unknown
strictMatch = FALSE
```

Example 37 (unknown):
```unknown
strictMatch = TRUE
```

Example 38 (unknown):
```unknown
seRNA <- import10xFeatureMatrix(
  input = rnaFiles,
  names = names(rnaFiles),
  strictMatch = TRUE
)
## Importing Feature Matrix 1 of 2
## Merging individual RNA objects...
## 
## Merging pbmc_unsorted_3k
## Importing Feature Matrix 2 of 2
## Warning in import10xFeatureMatrix(input = rnaFiles, names = names(rnaFiles), : These features had no interval present and were given a fake GRanges location on `chrNA`:
## 
## MT-ND1,MT-ND2,MT-CO1,MT-CO2,MT-ATP8,MT-ATP6,MT-CO3,MT-ND3,MT-ND4L,MT-ND4,MT-ND5,MT-ND6,MT-CYB
## 
## Either modify the output SE or see `features` input to use a reference GRanges to add to these features!
```

Example 39 (r):
```r
seRNA <- import10xFeatureMatrix(
  input = rnaFiles,
  names = names(rnaFiles),
  strictMatch = TRUE
)
## Importing Feature Matrix 1 of 2
## Merging individual RNA objects...
## 
## Merging pbmc_unsorted_3k
## Importing Feature Matrix 2 of 2
## Warning in import10xFeatureMatrix(input = rnaFiles, names = names(rnaFiles), : These features had no interval present and were given a fake GRanges location on `chrNA`:
## 
## MT-ND1,MT-ND2,MT-CO1,MT-CO2,MT-ATP8,MT-ATP6,MT-CO3,MT-ND3,MT-ND4L,MT-ND4,MT-ND5,MT-ND6,MT-CYB
## 
## Either modify the output SE or see `features` input to use a reference GRanges to add to these features!
```

Example 40 (r):
```r
seRNA <- import10xFeatureMatrix(
  input = rnaFiles,
  names = names(rnaFiles),
  strictMatch = TRUE
)
## Importing Feature Matrix 1 of 2
## Merging individual RNA objects...
## 
## Merging pbmc_unsorted_3k
## Importing Feature Matrix 2 of 2
## Warning in import10xFeatureMatrix(input = rnaFiles, names = names(rnaFiles), : These features had no interval present and were given a fake GRanges location on `chrNA`:
## 
## MT-ND1,MT-ND2,MT-CO1,MT-CO2,MT-ATP8,MT-ATP6,MT-CO3,MT-ND3,MT-ND4L,MT-ND4,MT-ND5,MT-ND6,MT-CYB
## 
## Either modify the output SE or see `features` input to use a reference GRanges to add to these features!
```

Example 41 (unknown):
```unknown
EnsDb.Hsapiens.v86
```

Example 42 (python):
```python
if (!requireNamespace("EnsDb.Hsapiens.v86", quietly = TRUE)) {
  BiocManager::install("EnsDb.Hsapiens.v86", update = FALSE)
}
library(EnsDb.Hsapiens.v86)
## Loading required package: ensembldb
## Loading required package: AnnotationFilter
## 
## Attaching package: 'AnnotationFilter'
## The following object is masked from 'package:magrittr':
## 
##     not
## 
## Attaching package: 'ensembldb'
## The following object is masked from 'package:stats':
## 
##     filter
seRNA <- import10xFeatureMatrix(
  input = rnaFiles,
  names = names(rnaFiles),
  strictMatch = TRUE,
  features = genes(EnsDb.Hsapiens.v86)
)
## Importing Feature Matrix 1 of 2
## Correcting missing intervals...
## Merging individual RNA objects...
## 
## Merging pbmc_unsorted_3k
## Importing Feature Matrix 2 of 2
## Correcting missing intervals...
```

Example 43 (r):
```r
if (!requireNamespace("EnsDb.Hsapiens.v86", quietly = TRUE)) {
  BiocManager::install("EnsDb.Hsapiens.v86", update = FALSE)
}
library(EnsDb.Hsapiens.v86)
## Loading required package: ensembldb
## Loading required package: AnnotationFilter
## 
## Attaching package: 'AnnotationFilter'
## The following object is masked from 'package:magrittr':
## 
##     not
## 
## Attaching package: 'ensembldb'
## The following object is masked from 'package:stats':
## 
##     filter
seRNA <- import10xFeatureMatrix(
  input = rnaFiles,
  names = names(rnaFiles),
  strictMatch = TRUE,
  features = genes(EnsDb.Hsapiens.v86)
)
## Importing Feature Matrix 1 of 2
## Correcting missing intervals...
## Merging individual RNA objects...
## 
## Merging pbmc_unsorted_3k
## Importing Feature Matrix 2 of 2
## Correcting missing intervals...
```

Example 44 (r):
```r
if (!requireNamespace("EnsDb.Hsapiens.v86", quietly = TRUE)) {
  BiocManager::install("EnsDb.Hsapiens.v86", update = FALSE)
}
library(EnsDb.Hsapiens.v86)
## Loading required package: ensembldb
## Loading required package: AnnotationFilter
## 
## Attaching package: 'AnnotationFilter'
## The following object is masked from 'package:magrittr':
## 
##     not
## 
## Attaching package: 'ensembldb'
## The following object is masked from 'package:stats':
## 
##     filter
seRNA <- import10xFeatureMatrix(
  input = rnaFiles,
  names = names(rnaFiles),
  strictMatch = TRUE,
  features = genes(EnsDb.Hsapiens.v86)
)
## Importing Feature Matrix 1 of 2
## Correcting missing intervals...
## Merging individual RNA objects...
## 
## Merging pbmc_unsorted_3k
## Importing Feature Matrix 2 of 2
## Correcting missing intervals...
```

Example 45 (unknown):
```unknown
ArchRProject
```

Example 46 (unknown):
```unknown
addGeneExpressionMatrix()
```

Example 47 (unknown):
```unknown
addIterativeLSI()
```

Example 48 (unknown):
```unknown
GeneExpressionMatrix
```

Example 49 (unknown):
```unknown
GeneExpressionMatrix
```

Example 50 (unknown):
```unknown
ArchRProject
```

Example 51 (unknown):
```unknown
length(which(getCellNames(projMulti1) %ni% colnames(seRNA)))
## [1] 119
```

Example 52 (r):
```r
length(which(getCellNames(projMulti1) %ni% colnames(seRNA)))
## [1] 119
```

Example 53 (r):
```r
length(which(getCellNames(projMulti1) %ni% colnames(seRNA)))
## [1] 119
```

Example 54 (unknown):
```unknown
subsetArchRProject()
```

Example 55 (unknown):
```unknown
ArchRProject
```

Example 56 (javascript):
```javascript
cellsToKeep <- which(getCellNames(projMulti1) %in% colnames(seRNA))
projMulti2 <- subsetArchRProject(ArchRProj = projMulti1, cells = getCellNames(projMulti1)[cellsToKeep], outputDirectory = "Save-ProjMulti2", force = TRUE)
## Copying ArchRProject to new outputDirectory : /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjMulti2
## Copying Arrow Files...
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## Copying Other Files...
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

Example 57 (r):
```r
cellsToKeep <- which(getCellNames(projMulti1) %in% colnames(seRNA))
projMulti2 <- subsetArchRProject(ArchRProj = projMulti1, cells = getCellNames(projMulti1)[cellsToKeep], outputDirectory = "Save-ProjMulti2", force = TRUE)
## Copying ArchRProject to new outputDirectory : /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjMulti2
## Copying Arrow Files...
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## Copying Other Files...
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

Example 58 (r):
```r
cellsToKeep <- which(getCellNames(projMulti1) %in% colnames(seRNA))
projMulti2 <- subsetArchRProject(ArchRProj = projMulti1, cells = getCellNames(projMulti1)[cellsToKeep], outputDirectory = "Save-ProjMulti2", force = TRUE)
## Copying ArchRProject to new outputDirectory : /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjMulti2
## Copying Arrow Files...
## Getting ImputeWeights
## No imputeWeights found, returning NULL
## Copying Other Files...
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

Example 59 (unknown):
```unknown
strictMatch
```

Example 60 (unknown):
```unknown
strictMatch = TRUE
```

Example 61 (unknown):
```unknown
ArchRProject
```

Example 62 (unknown):
```unknown
strictMatch = FALSE
```

Example 63 (unknown):
```unknown
projMulti2 <- addGeneExpressionMatrix(input = projMulti2, seRNA = seRNA, strictMatch = TRUE, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addGeneExpressionMatrix-936437d2-Date-2025-02-06_Time-03-40-14.18066.log
## If there is an issue, please report to github with logFile!
## Overlap w/ scATAC = 1
## 2025-02-06 03:40:14.741087 :
## Overlap Per Sample w/ scATAC : pbmc_sorted_3k=2626,pbmc_unsorted_3k=2845
## 2025-02-06 03:40:14.755301 :
## 2025-02-06 03:40:16.021819 : Batch Execution w/ safelapply!, 0 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-addGeneExpressionMatrix-936437d2-Date-2025-02-06_Time-03-40-14.18066.log
```

Example 64 (r):
```r
projMulti2 <- addGeneExpressionMatrix(input = projMulti2, seRNA = seRNA, strictMatch = TRUE, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addGeneExpressionMatrix-936437d2-Date-2025-02-06_Time-03-40-14.18066.log
## If there is an issue, please report to github with logFile!
## Overlap w/ scATAC = 1
## 2025-02-06 03:40:14.741087 :
## Overlap Per Sample w/ scATAC : pbmc_sorted_3k=2626,pbmc_unsorted_3k=2845
## 2025-02-06 03:40:14.755301 :
## 2025-02-06 03:40:16.021819 : Batch Execution w/ safelapply!, 0 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-addGeneExpressionMatrix-936437d2-Date-2025-02-06_Time-03-40-14.18066.log
```

Example 65 (r):
```r
projMulti2 <- addGeneExpressionMatrix(input = projMulti2, seRNA = seRNA, strictMatch = TRUE, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addGeneExpressionMatrix-936437d2-Date-2025-02-06_Time-03-40-14.18066.log
## If there is an issue, please report to github with logFile!
## Overlap w/ scATAC = 1
## 2025-02-06 03:40:14.741087 :
## Overlap Per Sample w/ scATAC : pbmc_sorted_3k=2626,pbmc_unsorted_3k=2845
## 2025-02-06 03:40:14.755301 :
## 2025-02-06 03:40:16.021819 : Batch Execution w/ safelapply!, 0 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-addGeneExpressionMatrix-936437d2-Date-2025-02-06_Time-03-40-14.18066.log
```

Example 66 (python):
```python
projMulti2 <- addDoubletScores(projMulti2, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addDoubletScores-95eccb65e-Date-2025-02-06_Time-03-42-52.270117.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:42:52.703694 : Batch Execution w/ safelapply!, 0 mins elapsed.
## 2025-02-06 03:42:52.726859 : pbmc_sorted_3k (1 of 2) :  Computing Doublet Statistics, 0 mins elapsed.
## pbmc_sorted_3k (1 of 2) : UMAP Projection R^2 = 0.99786
## pbmc_sorted_3k (1 of 2) : UMAP Projection R^2 = 0.99786
## 2025-02-06 03:45:40.92925 : pbmc_unsorted_3k (2 of 2) :  Computing Doublet Statistics, 2.804 mins elapsed.
## pbmc_unsorted_3k (2 of 2) : UMAP Projection R^2 = 0.99594
## pbmc_unsorted_3k (2 of 2) : UMAP Projection R^2 = 0.99594
## ArchR logging successful to : ArchRLogs/ArchR-addDoubletScores-95eccb65e-Date-2025-02-06_Time-03-42-52.270117.log
projMulti2 <- filterDoublets(projMulti2)
## Filtering 148 cells from ArchRProject!
##  pbmc_unsorted_3k : 80 of 2845 (2.8%)
##  pbmc_sorted_3k : 68 of 2626 (2.6%)
```

Example 67 (r):
```r
projMulti2 <- addDoubletScores(projMulti2, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addDoubletScores-95eccb65e-Date-2025-02-06_Time-03-42-52.270117.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:42:52.703694 : Batch Execution w/ safelapply!, 0 mins elapsed.
## 2025-02-06 03:42:52.726859 : pbmc_sorted_3k (1 of 2) :  Computing Doublet Statistics, 0 mins elapsed.
## pbmc_sorted_3k (1 of 2) : UMAP Projection R^2 = 0.99786
## pbmc_sorted_3k (1 of 2) : UMAP Projection R^2 = 0.99786
## 2025-02-06 03:45:40.92925 : pbmc_unsorted_3k (2 of 2) :  Computing Doublet Statistics, 2.804 mins elapsed.
## pbmc_unsorted_3k (2 of 2) : UMAP Projection R^2 = 0.99594
## pbmc_unsorted_3k (2 of 2) : UMAP Projection R^2 = 0.99594
## ArchR logging successful to : ArchRLogs/ArchR-addDoubletScores-95eccb65e-Date-2025-02-06_Time-03-42-52.270117.log
projMulti2 <- filterDoublets(projMulti2)
## Filtering 148 cells from ArchRProject!
##  pbmc_unsorted_3k : 80 of 2845 (2.8%)
##  pbmc_sorted_3k : 68 of 2626 (2.6%)
```

Example 68 (r):
```r
projMulti2 <- addDoubletScores(projMulti2, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addDoubletScores-95eccb65e-Date-2025-02-06_Time-03-42-52.270117.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:42:52.703694 : Batch Execution w/ safelapply!, 0 mins elapsed.
## 2025-02-06 03:42:52.726859 : pbmc_sorted_3k (1 of 2) :  Computing Doublet Statistics, 0 mins elapsed.
## pbmc_sorted_3k (1 of 2) : UMAP Projection R^2 = 0.99786
## pbmc_sorted_3k (1 of 2) : UMAP Projection R^2 = 0.99786
## 2025-02-06 03:45:40.92925 : pbmc_unsorted_3k (2 of 2) :  Computing Doublet Statistics, 2.804 mins elapsed.
## pbmc_unsorted_3k (2 of 2) : UMAP Projection R^2 = 0.99594
## pbmc_unsorted_3k (2 of 2) : UMAP Projection R^2 = 0.99594
## ArchR logging successful to : ArchRLogs/ArchR-addDoubletScores-95eccb65e-Date-2025-02-06_Time-03-42-52.270117.log
projMulti2 <- filterDoublets(projMulti2)
## Filtering 148 cells from ArchRProject!
##  pbmc_unsorted_3k : 80 of 2845 (2.8%)
##  pbmc_sorted_3k : 68 of 2626 (2.6%)
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_what-is-an-arrow-file-archrproject.html

**Contents:**
- 3.3 What is an Arrow file / ArchRProject?

The base unit of an analytical project in ArchR is called an Arrow file. Each Arrow file stores all of the data associated with an individual sample (i.e. metadata, accessible fragments, and data matrices). Here, an “individual sample” would be the most detailed unit of analysis desired (for ex. a single replicate of a particular condition). During creation and as additional analyses are performed, ArchR updates and edits each Arrow file to contain additional layers of information. It is worth noting that, to ArchR, an Arrow file is actually just a path to an external file stored on disk. More explicitly, an Arrow file is not an R-language object that is stored in memory but rather an HDF5-format file stored on disk. Because of this, we use an ArchRProject object to associate these Arrow files together into a single analytical framework that can be rapidly accessed in R. This ArchRProject object is small in size and is stored in memory.

Certain actions can be taken directly on Arrow files while other actions are taken on an ArchRProject which in turn updates each associated Arrow file. Because Arrow files are stored as large HDF5-format files, “get-er” functions in ArchR retrieve data by interacting with the ArchRProject while “add-er” functions either (i) add data directly to Arrow files, (ii) add data directly to an ArchRProject, or (iii) add data to Arrow files by interacting with an ArchRProject.

Many of ArchR’s analytical steps can be performed using parallel processing to minimize run-time. This is made possible by the unique data storage employed in Arrow files. Specifically, ATAC-seq fragments are stored per-chromosome and accessed in a chunk-wise fashion.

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

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
ArchRProject
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_analysis-of-multiome-data-in-archr.html

**Contents:**
- 21.2 Analysis of multiome data in ArchR

With our multiome project created, we’re now ready to start analysis. It is worth mentioning that the analyses below aren’t altogether different from the analyses presented in the rest of this manual. Because of the inclusion of gene scores, ArchR was already performing analyses that leveraged gene-level information and scATAC-seq information. The primary difference between ATAC-only analysis and multiomic analysis is that we are using the GeneExpressionMatrix instead of the GeneScoreMatrix.

The first thing we will do is perform dimensionality reduction using addIterativeLSI(). We can do this on the scATAC-seq data via the TileMatrix and on the scRNA-seq data via the GeneExpressionMatrix.

We can also create a dimensionality reduction that uses information from both the scATAC-seq and scRNA-seq data. We will name this reducedDims object “LSI_Combined”.

We can create UMAP embeddings for each of these dimensionality reductions.

And then call clusters for each.

We can plot how each of these dimensionality reductions look with respect to the clusters called in “LSI_Combined”.

We can also save this to a PDF file.

You’ll notice that there are some differences between the cluster residence of cells in the scATAC-seq space and cells in the scRNA-seq space. We can visualize these differences using a confusion matrix.

Nearly all of the operations that you will want to do downstream are equivalent to what is shown throughout the manual for the scATAC-seq-only analyses so we wont go into them here. As an example, to get peak-to-gene links from multiome data, we could use the following code.

There are, of course, some aspects of the analysis which you should tweak when using multiome data. One such example is the bias argument to getMarkerFeatures() which can be tweaked to account for both scATAC-seq data quality ("TSSEnrichment) and read depth for both assays ("log10(nFrags)" for scATAC-seq and "log10(Gex_nUMI)" for scRNA-seq).

Lastly, we will save this project for future reference.

**Examples:**

Example 1 (unknown):
```unknown
GeneExpressionMatrix
```

Example 2 (unknown):
```unknown
GeneScoreMatrix
```

Example 3 (unknown):
```unknown
addIterativeLSI()
```

Example 4 (unknown):
```unknown
GeneExpressionMatrix
```

Example 5 (unknown):
```unknown
projMulti2 <- addIterativeLSI(
  ArchRProj = projMulti2, 
  clusterParams = list(
    resolution = 0.2, 
    sampleCells = 10000,
    n.start = 10
  ),
  saveIterations = FALSE,
  useMatrix = "TileMatrix", 
  depthCol = "nFrags",
  name = "LSI_ATAC"
)
## Checking Inputs...
## ArchR logging to : ArchRLogs/ArchR-addIterativeLSI-963a5675f-Date-2025-02-06_Time-03-48-11.040714.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:48:12.941967 : Computing Total Across All Features, 0.019 mins elapsed.
## 2025-02-06 03:48:14.967981 : Computing Top Features, 0.053 mins elapsed.
## ###########
## 2025-02-06 03:48:16.617515 : Running LSI (1 of 2) on Top Features, 0.08 mins elapsed.
## ###########
## 2025-02-06 03:48:16.635495 : Creating Partial Matrix, 0.08 mins elapsed.
## 2025-02-06 03:48:29.907606 : Computing LSI, 0.302 mins elapsed.
## 2025-02-06 03:49:12.988642 : Identifying Clusters, 1.02 mins elapsed.
## 2025-02-06 03:49:39.474452 : Identified 5 Clusters, 1.461 mins elapsed.
## 2025-02-06 03:49:39.504991 : Creating Cluster Matrix on the total Group Features, 1.462 mins elapsed.
## 2025-02-06 03:50:14.790914 : Computing Variable Features, 2.05 mins elapsed.
## ###########
## 2025-02-06 03:50:14.896647 : Running LSI (2 of 2) on Variable Features, 2.051 mins elapsed.
## ###########
## 2025-02-06 03:50:14.916993 : Creating Partial Matrix, 2.052 mins elapsed.
## 2025-02-06 03:50:29.223764 : Computing LSI, 2.29 mins elapsed.
## 2025-02-06 03:50:59.709546 : Finished Running IterativeLSI, 2.798 mins elapsed.
```

Example 6 (r):
```r
projMulti2 <- addIterativeLSI(
  ArchRProj = projMulti2, 
  clusterParams = list(
    resolution = 0.2, 
    sampleCells = 10000,
    n.start = 10
  ),
  saveIterations = FALSE,
  useMatrix = "TileMatrix", 
  depthCol = "nFrags",
  name = "LSI_ATAC"
)
## Checking Inputs...
## ArchR logging to : ArchRLogs/ArchR-addIterativeLSI-963a5675f-Date-2025-02-06_Time-03-48-11.040714.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:48:12.941967 : Computing Total Across All Features, 0.019 mins elapsed.
## 2025-02-06 03:48:14.967981 : Computing Top Features, 0.053 mins elapsed.
## ###########
## 2025-02-06 03:48:16.617515 : Running LSI (1 of 2) on Top Features, 0.08 mins elapsed.
## ###########
## 2025-02-06 03:48:16.635495 : Creating Partial Matrix, 0.08 mins elapsed.
## 2025-02-06 03:48:29.907606 : Computing LSI, 0.302 mins elapsed.
## 2025-02-06 03:49:12.988642 : Identifying Clusters, 1.02 mins elapsed.
## 2025-02-06 03:49:39.474452 : Identified 5 Clusters, 1.461 mins elapsed.
## 2025-02-06 03:49:39.504991 : Creating Cluster Matrix on the total Group Features, 1.462 mins elapsed.
## 2025-02-06 03:50:14.790914 : Computing Variable Features, 2.05 mins elapsed.
## ###########
## 2025-02-06 03:50:14.896647 : Running LSI (2 of 2) on Variable Features, 2.051 mins elapsed.
## ###########
## 2025-02-06 03:50:14.916993 : Creating Partial Matrix, 2.052 mins elapsed.
## 2025-02-06 03:50:29.223764 : Computing LSI, 2.29 mins elapsed.
## 2025-02-06 03:50:59.709546 : Finished Running IterativeLSI, 2.798 mins elapsed.
```

Example 7 (r):
```r
projMulti2 <- addIterativeLSI(
  ArchRProj = projMulti2, 
  clusterParams = list(
    resolution = 0.2, 
    sampleCells = 10000,
    n.start = 10
  ),
  saveIterations = FALSE,
  useMatrix = "TileMatrix", 
  depthCol = "nFrags",
  name = "LSI_ATAC"
)
## Checking Inputs...
## ArchR logging to : ArchRLogs/ArchR-addIterativeLSI-963a5675f-Date-2025-02-06_Time-03-48-11.040714.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:48:12.941967 : Computing Total Across All Features, 0.019 mins elapsed.
## 2025-02-06 03:48:14.967981 : Computing Top Features, 0.053 mins elapsed.
## ###########
## 2025-02-06 03:48:16.617515 : Running LSI (1 of 2) on Top Features, 0.08 mins elapsed.
## ###########
## 2025-02-06 03:48:16.635495 : Creating Partial Matrix, 0.08 mins elapsed.
## 2025-02-06 03:48:29.907606 : Computing LSI, 0.302 mins elapsed.
## 2025-02-06 03:49:12.988642 : Identifying Clusters, 1.02 mins elapsed.
## 2025-02-06 03:49:39.474452 : Identified 5 Clusters, 1.461 mins elapsed.
## 2025-02-06 03:49:39.504991 : Creating Cluster Matrix on the total Group Features, 1.462 mins elapsed.
## 2025-02-06 03:50:14.790914 : Computing Variable Features, 2.05 mins elapsed.
## ###########
## 2025-02-06 03:50:14.896647 : Running LSI (2 of 2) on Variable Features, 2.051 mins elapsed.
## ###########
## 2025-02-06 03:50:14.916993 : Creating Partial Matrix, 2.052 mins elapsed.
## 2025-02-06 03:50:29.223764 : Computing LSI, 2.29 mins elapsed.
## 2025-02-06 03:50:59.709546 : Finished Running IterativeLSI, 2.798 mins elapsed.
```

Example 8 (unknown):
```unknown
projMulti2 <- addIterativeLSI(
  ArchRProj = projMulti2, 
  clusterParams = list(
    resolution = 0.2, 
    sampleCells = 10000,
    n.start = 10
  ),
  saveIterations = FALSE,
  useMatrix = "GeneExpressionMatrix", 
  depthCol = "Gex_nUMI",
  varFeatures = 2500,
  firstSelection = "variable",
  binarize = FALSE,
  name = "LSI_RNA"
)
## Checking Inputs...
## ArchR logging to : ArchRLogs/ArchR-addIterativeLSI-966297cf7-Date-2025-02-06_Time-03-50-59.736587.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:51:01.644262 : Computing Variability Across All Features, 0.02 mins elapsed.
## 2025-02-06 03:51:03.96835 : Computing Variable Features, 0.058 mins elapsed.
## ###########
## 2025-02-06 03:51:07.056315 : Running LSI (1 of 2) on Top Features, 0.11 mins elapsed.
## ###########
## 2025-02-06 03:51:07.074664 : Creating Partial Matrix, 0.11 mins elapsed.
## 2025-02-06 03:51:12.43333 : Computing LSI, 0.199 mins elapsed.
## 2025-02-06 03:51:31.534792 : Identifying Clusters, 0.518 mins elapsed.
## 2025-02-06 03:51:57.528274 : Identified 8 Clusters, 0.951 mins elapsed.
## 2025-02-06 03:51:57.557746 : Creating Cluster Matrix on the total Group Features, 0.952 mins elapsed.
## 2025-02-06 03:52:33.006265 : Computing Variable Features, 1.542 mins elapsed.
## ###########
## 2025-02-06 03:52:33.052432 : Running LSI (2 of 2) on Variable Features, 1.543 mins elapsed.
## ###########
## 2025-02-06 03:52:33.077571 : Creating Partial Matrix, 1.544 mins elapsed.
## 2025-02-06 03:52:38.518207 : Computing LSI, 1.634 mins elapsed.
## 2025-02-06 03:52:57.807005 : Finished Running IterativeLSI, 1.956 mins elapsed.
```

Example 9 (r):
```r
projMulti2 <- addIterativeLSI(
  ArchRProj = projMulti2, 
  clusterParams = list(
    resolution = 0.2, 
    sampleCells = 10000,
    n.start = 10
  ),
  saveIterations = FALSE,
  useMatrix = "GeneExpressionMatrix", 
  depthCol = "Gex_nUMI",
  varFeatures = 2500,
  firstSelection = "variable",
  binarize = FALSE,
  name = "LSI_RNA"
)
## Checking Inputs...
## ArchR logging to : ArchRLogs/ArchR-addIterativeLSI-966297cf7-Date-2025-02-06_Time-03-50-59.736587.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:51:01.644262 : Computing Variability Across All Features, 0.02 mins elapsed.
## 2025-02-06 03:51:03.96835 : Computing Variable Features, 0.058 mins elapsed.
## ###########
## 2025-02-06 03:51:07.056315 : Running LSI (1 of 2) on Top Features, 0.11 mins elapsed.
## ###########
## 2025-02-06 03:51:07.074664 : Creating Partial Matrix, 0.11 mins elapsed.
## 2025-02-06 03:51:12.43333 : Computing LSI, 0.199 mins elapsed.
## 2025-02-06 03:51:31.534792 : Identifying Clusters, 0.518 mins elapsed.
## 2025-02-06 03:51:57.528274 : Identified 8 Clusters, 0.951 mins elapsed.
## 2025-02-06 03:51:57.557746 : Creating Cluster Matrix on the total Group Features, 0.952 mins elapsed.
## 2025-02-06 03:52:33.006265 : Computing Variable Features, 1.542 mins elapsed.
## ###########
## 2025-02-06 03:52:33.052432 : Running LSI (2 of 2) on Variable Features, 1.543 mins elapsed.
## ###########
## 2025-02-06 03:52:33.077571 : Creating Partial Matrix, 1.544 mins elapsed.
## 2025-02-06 03:52:38.518207 : Computing LSI, 1.634 mins elapsed.
## 2025-02-06 03:52:57.807005 : Finished Running IterativeLSI, 1.956 mins elapsed.
```

Example 10 (r):
```r
projMulti2 <- addIterativeLSI(
  ArchRProj = projMulti2, 
  clusterParams = list(
    resolution = 0.2, 
    sampleCells = 10000,
    n.start = 10
  ),
  saveIterations = FALSE,
  useMatrix = "GeneExpressionMatrix", 
  depthCol = "Gex_nUMI",
  varFeatures = 2500,
  firstSelection = "variable",
  binarize = FALSE,
  name = "LSI_RNA"
)
## Checking Inputs...
## ArchR logging to : ArchRLogs/ArchR-addIterativeLSI-966297cf7-Date-2025-02-06_Time-03-50-59.736587.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:51:01.644262 : Computing Variability Across All Features, 0.02 mins elapsed.
## 2025-02-06 03:51:03.96835 : Computing Variable Features, 0.058 mins elapsed.
## ###########
## 2025-02-06 03:51:07.056315 : Running LSI (1 of 2) on Top Features, 0.11 mins elapsed.
## ###########
## 2025-02-06 03:51:07.074664 : Creating Partial Matrix, 0.11 mins elapsed.
## 2025-02-06 03:51:12.43333 : Computing LSI, 0.199 mins elapsed.
## 2025-02-06 03:51:31.534792 : Identifying Clusters, 0.518 mins elapsed.
## 2025-02-06 03:51:57.528274 : Identified 8 Clusters, 0.951 mins elapsed.
## 2025-02-06 03:51:57.557746 : Creating Cluster Matrix on the total Group Features, 0.952 mins elapsed.
## 2025-02-06 03:52:33.006265 : Computing Variable Features, 1.542 mins elapsed.
## ###########
## 2025-02-06 03:52:33.052432 : Running LSI (2 of 2) on Variable Features, 1.543 mins elapsed.
## ###########
## 2025-02-06 03:52:33.077571 : Creating Partial Matrix, 1.544 mins elapsed.
## 2025-02-06 03:52:38.518207 : Computing LSI, 1.634 mins elapsed.
## 2025-02-06 03:52:57.807005 : Finished Running IterativeLSI, 1.956 mins elapsed.
```

Example 11 (unknown):
```unknown
reducedDims
```

Example 12 (unknown):
```unknown
projMulti2 <- addCombinedDims(projMulti2, reducedDims = c("LSI_ATAC", "LSI_RNA"), name =  "LSI_Combined")
```

Example 13 (r):
```r
projMulti2 <- addCombinedDims(projMulti2, reducedDims = c("LSI_ATAC", "LSI_RNA"), name =  "LSI_Combined")
```

Example 14 (r):
```r
projMulti2 <- addCombinedDims(projMulti2, reducedDims = c("LSI_ATAC", "LSI_RNA"), name =  "LSI_Combined")
```

Example 15 (python):
```python
projMulti2 <- addUMAP(projMulti2, reducedDims = "LSI_ATAC", name = "UMAP_ATAC", minDist = 0.8, force = TRUE)
## 03:52:57 UMAP embedding parameters a = 0.2321 b = 1.681
## 03:52:57 Read 5323 rows and found 30 numeric columns
## 03:52:57 Using Annoy for neighbor search, n_neighbors = 40
## 03:52:57 Building Annoy index with metric = cosine, n_trees = 50
## 0%   10   20   30   40   50   60   70   80   90   100%
## [----|----|----|----|----|----|----|----|----|----|
## **************************************************|
## 03:52:58 Writing NN index file to temp file /tmp/RtmpCdKDaq/file9602e5435
## 03:52:58 Searching Annoy index using 12 threads, search_k = 4000
## 03:52:58 Annoy recall = 100%
## 03:53:01 Commencing smooth kNN distance calibration using 12 threads with target n_neighbors = 40
## 03:53:02 Initializing from normalized Laplacian + noise (using RSpectra)
## 03:53:02 Commencing optimization for 500 epochs, with 303684 positive edges
## 03:53:08 Optimization finished
## 03:53:08 Creating temp model dir /tmp/RtmpCdKDaq/dir975298d03
## 03:53:08 Creating dir /tmp/RtmpCdKDaq/dir975298d03
## 03:53:28 Changing to /tmp/RtmpCdKDaq/dir975298d03
## 03:53:28 Creating /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjMulti2/Embeddings/Save-Uwot-UMAP-Params-LSI_ATAC-979ae2cf1-Date-2025-02-06_Time-03-53-08.893336.tar
projMulti2 <- addUMAP(projMulti2, reducedDims = "LSI_RNA", name = "UMAP_RNA", minDist = 0.8, force = TRUE)
## 03:53:30 UMAP embedding parameters a = 0.2321 b = 1.681
## 03:53:30 Read 5323 rows and found 30 numeric columns
## 03:53:30 Using Annoy for neighbor search, n_neighbors = 40
## 03:53:30 Building Annoy index with metric = cosine, n_trees = 50
## 0%   10   20   30   40   50   60   70   80   90   100%
## [----|----|----|----|----|----|----|----|----|----|
## **************************************************|
## 03:53:30 Writing NN index file to temp file /tmp/RtmpCdKDaq/file963928c07
## 03:53:30 Searching Annoy index using 12 threads, search_k = 4000
## 03:53:30 Annoy recall = 100%
## 03:53:31 Commencing smooth kNN distance calibration using 12 threads with target n_neighbors = 40
## 03:53:34 Initializing from normalized Laplacian + noise (using RSpectra)
## 03:53:34 Commencing optimization for 500 epochs, with 296148 positive edges
## 03:53:41 Optimization finished
## 03:53:41 Creating temp model dir /tmp/RtmpCdKDaq/dir9d2360c0
## 03:53:41 Creating dir /tmp/RtmpCdKDaq/dir9d2360c0
## 03:53:59 Changing to /tmp/RtmpCdKDaq/dir9d2360c0
## 03:53:59 Creating /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjMulti2/Embeddings/Save-Uwot-UMAP-Params-LSI_RNA-94663e4c9-Date-2025-02-06_Time-03-53-41.353109.tar
projMulti2 <- addUMAP(projMulti2, reducedDims = "LSI_Combined", name = "UMAP_Combined", minDist = 0.8, force = TRUE)
## 03:53:59 UMAP embedding parameters a = 0.2321 b = 1.681
## 03:53:59 Read 5323 rows and found 60 numeric columns
## 03:53:59 Using Annoy for neighbor search, n_neighbors = 40
## 03:53:59 Building Annoy index with metric = cosine, n_trees = 50
## 0%   10   20   30   40   50   60   70   80   90   100%
## [----|----|----|----|----|----|----|----|----|----|
## **************************************************|
## 03:54:00 Writing NN index file to temp file /tmp/RtmpCdKDaq/file9425f4266
## 03:54:00 Searching Annoy index using 12 threads, search_k = 4000
## 03:54:00 Annoy recall = 100%
## 03:54:03 Commencing smooth kNN distance calibration using 12 threads with target n_neighbors = 40
## 03:54:05 Initializing from normalized Laplacian + noise (using RSpectra)
## 03:54:06 Commencing optimization for 500 epochs, with 301884 positive edges
## 03:54:12 Optimization finished
## 03:54:12 Creating temp model dir /tmp/RtmpCdKDaq/dir93527d07d
## 03:54:12 Creating dir /tmp/RtmpCdKDaq/dir93527d07d
## 03:54:29 Changing to /tmp/RtmpCdKDaq/dir93527d07d
## 03:54:29 Creating /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjMulti2/Embeddings/Save-Uwot-UMAP-Params-LSI_Combined-9450dfff8-Date-2025-02-06_Time-03-54-12.902206.tar
```

Example 16 (r):
```r
projMulti2 <- addUMAP(projMulti2, reducedDims = "LSI_ATAC", name = "UMAP_ATAC", minDist = 0.8, force = TRUE)
## 03:52:57 UMAP embedding parameters a = 0.2321 b = 1.681
## 03:52:57 Read 5323 rows and found 30 numeric columns
## 03:52:57 Using Annoy for neighbor search, n_neighbors = 40
## 03:52:57 Building Annoy index with metric = cosine, n_trees = 50
## 0%   10   20   30   40   50   60   70   80   90   100%
## [----|----|----|----|----|----|----|----|----|----|
## **************************************************|
## 03:52:58 Writing NN index file to temp file /tmp/RtmpCdKDaq/file9602e5435
## 03:52:58 Searching Annoy index using 12 threads, search_k = 4000
## 03:52:58 Annoy recall = 100%
## 03:53:01 Commencing smooth kNN distance calibration using 12 threads with target n_neighbors = 40
## 03:53:02 Initializing from normalized Laplacian + noise (using RSpectra)
## 03:53:02 Commencing optimization for 500 epochs, with 303684 positive edges
## 03:53:08 Optimization finished
## 03:53:08 Creating temp model dir /tmp/RtmpCdKDaq/dir975298d03
## 03:53:08 Creating dir /tmp/RtmpCdKDaq/dir975298d03
## 03:53:28 Changing to /tmp/RtmpCdKDaq/dir975298d03
## 03:53:28 Creating /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjMulti2/Embeddings/Save-Uwot-UMAP-Params-LSI_ATAC-979ae2cf1-Date-2025-02-06_Time-03-53-08.893336.tar
projMulti2 <- addUMAP(projMulti2, reducedDims = "LSI_RNA", name = "UMAP_RNA", minDist = 0.8, force = TRUE)
## 03:53:30 UMAP embedding parameters a = 0.2321 b = 1.681
## 03:53:30 Read 5323 rows and found 30 numeric columns
## 03:53:30 Using Annoy for neighbor search, n_neighbors = 40
## 03:53:30 Building Annoy index with metric = cosine, n_trees = 50
## 0%   10   20   30   40   50   60   70   80   90   100%
## [----|----|----|----|----|----|----|----|----|----|
## **************************************************|
## 03:53:30 Writing NN index file to temp file /tmp/RtmpCdKDaq/file963928c07
## 03:53:30 Searching Annoy index using 12 threads, search_k = 4000
## 03:53:30 Annoy recall = 100%
## 03:53:31 Commencing smooth kNN distance calibration using 12 threads with target n_neighbors = 40
## 03:53:34 Initializing from normalized Laplacian + noise (using RSpectra)
## 03:53:34 Commencing optimization for 500 epochs, with 296148 positive edges
## 03:53:41 Optimization finished
## 03:53:41 Creating temp model dir /tmp/RtmpCdKDaq/dir9d2360c0
## 03:53:41 Creating dir /tmp/RtmpCdKDaq/dir9d2360c0
## 03:53:59 Changing to /tmp/RtmpCdKDaq/dir9d2360c0
## 03:53:59 Creating /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjMulti2/Embeddings/Save-Uwot-UMAP-Params-LSI_RNA-94663e4c9-Date-2025-02-06_Time-03-53-41.353109.tar
projMulti2 <- addUMAP(projMulti2, reducedDims = "LSI_Combined", name = "UMAP_Combined", minDist = 0.8, force = TRUE)
## 03:53:59 UMAP embedding parameters a = 0.2321 b = 1.681
## 03:53:59 Read 5323 rows and found 60 numeric columns
## 03:53:59 Using Annoy for neighbor search, n_neighbors = 40
## 03:53:59 Building Annoy index with metric = cosine, n_trees = 50
## 0%   10   20   30   40   50   60   70   80   90   100%
## [----|----|----|----|----|----|----|----|----|----|
## **************************************************|
## 03:54:00 Writing NN index file to temp file /tmp/RtmpCdKDaq/file9425f4266
## 03:54:00 Searching Annoy index using 12 threads, search_k = 4000
## 03:54:00 Annoy recall = 100%
## 03:54:03 Commencing smooth kNN distance calibration using 12 threads with target n_neighbors = 40
## 03:54:05 Initializing from normalized Laplacian + noise (using RSpectra)
## 03:54:06 Commencing optimization for 500 epochs, with 301884 positive edges
## 03:54:12 Optimization finished
## 03:54:12 Creating temp model dir /tmp/RtmpCdKDaq/dir93527d07d
## 03:54:12 Creating dir /tmp/RtmpCdKDaq/dir93527d07d
## 03:54:29 Changing to /tmp/RtmpCdKDaq/dir93527d07d
## 03:54:29 Creating /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjMulti2/Embeddings/Save-Uwot-UMAP-Params-LSI_Combined-9450dfff8-Date-2025-02-06_Time-03-54-12.902206.tar
```

Example 17 (r):
```r
projMulti2 <- addUMAP(projMulti2, reducedDims = "LSI_ATAC", name = "UMAP_ATAC", minDist = 0.8, force = TRUE)
## 03:52:57 UMAP embedding parameters a = 0.2321 b = 1.681
## 03:52:57 Read 5323 rows and found 30 numeric columns
## 03:52:57 Using Annoy for neighbor search, n_neighbors = 40
## 03:52:57 Building Annoy index with metric = cosine, n_trees = 50
## 0%   10   20   30   40   50   60   70   80   90   100%
## [----|----|----|----|----|----|----|----|----|----|
## **************************************************|
## 03:52:58 Writing NN index file to temp file /tmp/RtmpCdKDaq/file9602e5435
## 03:52:58 Searching Annoy index using 12 threads, search_k = 4000
## 03:52:58 Annoy recall = 100%
## 03:53:01 Commencing smooth kNN distance calibration using 12 threads with target n_neighbors = 40
## 03:53:02 Initializing from normalized Laplacian + noise (using RSpectra)
## 03:53:02 Commencing optimization for 500 epochs, with 303684 positive edges
## 03:53:08 Optimization finished
## 03:53:08 Creating temp model dir /tmp/RtmpCdKDaq/dir975298d03
## 03:53:08 Creating dir /tmp/RtmpCdKDaq/dir975298d03
## 03:53:28 Changing to /tmp/RtmpCdKDaq/dir975298d03
## 03:53:28 Creating /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjMulti2/Embeddings/Save-Uwot-UMAP-Params-LSI_ATAC-979ae2cf1-Date-2025-02-06_Time-03-53-08.893336.tar
projMulti2 <- addUMAP(projMulti2, reducedDims = "LSI_RNA", name = "UMAP_RNA", minDist = 0.8, force = TRUE)
## 03:53:30 UMAP embedding parameters a = 0.2321 b = 1.681
## 03:53:30 Read 5323 rows and found 30 numeric columns
## 03:53:30 Using Annoy for neighbor search, n_neighbors = 40
## 03:53:30 Building Annoy index with metric = cosine, n_trees = 50
## 0%   10   20   30   40   50   60   70   80   90   100%
## [----|----|----|----|----|----|----|----|----|----|
## **************************************************|
## 03:53:30 Writing NN index file to temp file /tmp/RtmpCdKDaq/file963928c07
## 03:53:30 Searching Annoy index using 12 threads, search_k = 4000
## 03:53:30 Annoy recall = 100%
## 03:53:31 Commencing smooth kNN distance calibration using 12 threads with target n_neighbors = 40
## 03:53:34 Initializing from normalized Laplacian + noise (using RSpectra)
## 03:53:34 Commencing optimization for 500 epochs, with 296148 positive edges
## 03:53:41 Optimization finished
## 03:53:41 Creating temp model dir /tmp/RtmpCdKDaq/dir9d2360c0
## 03:53:41 Creating dir /tmp/RtmpCdKDaq/dir9d2360c0
## 03:53:59 Changing to /tmp/RtmpCdKDaq/dir9d2360c0
## 03:53:59 Creating /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjMulti2/Embeddings/Save-Uwot-UMAP-Params-LSI_RNA-94663e4c9-Date-2025-02-06_Time-03-53-41.353109.tar
projMulti2 <- addUMAP(projMulti2, reducedDims = "LSI_Combined", name = "UMAP_Combined", minDist = 0.8, force = TRUE)
## 03:53:59 UMAP embedding parameters a = 0.2321 b = 1.681
## 03:53:59 Read 5323 rows and found 60 numeric columns
## 03:53:59 Using Annoy for neighbor search, n_neighbors = 40
## 03:53:59 Building Annoy index with metric = cosine, n_trees = 50
## 0%   10   20   30   40   50   60   70   80   90   100%
## [----|----|----|----|----|----|----|----|----|----|
## **************************************************|
## 03:54:00 Writing NN index file to temp file /tmp/RtmpCdKDaq/file9425f4266
## 03:54:00 Searching Annoy index using 12 threads, search_k = 4000
## 03:54:00 Annoy recall = 100%
## 03:54:03 Commencing smooth kNN distance calibration using 12 threads with target n_neighbors = 40
## 03:54:05 Initializing from normalized Laplacian + noise (using RSpectra)
## 03:54:06 Commencing optimization for 500 epochs, with 301884 positive edges
## 03:54:12 Optimization finished
## 03:54:12 Creating temp model dir /tmp/RtmpCdKDaq/dir93527d07d
## 03:54:12 Creating dir /tmp/RtmpCdKDaq/dir93527d07d
## 03:54:29 Changing to /tmp/RtmpCdKDaq/dir93527d07d
## 03:54:29 Creating /workspace/ArchR/ArchR_Website_Testing/bookdown/Save-ProjMulti2/Embeddings/Save-Uwot-UMAP-Params-LSI_Combined-9450dfff8-Date-2025-02-06_Time-03-54-12.902206.tar
```

Example 18 (unknown):
```unknown
projMulti2 <- addClusters(projMulti2, reducedDims = "LSI_ATAC", name = "Clusters_ATAC", resolution = 0.4, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addClusters-9406ddccd-Date-2025-02-06_Time-03-54-31.229961.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:54:31.906183 : Running Seurats FindClusters (Stuart et al. Cell 2019), 0.001 mins elapsed.
## Computing nearest neighbor graph
## Computing SNN
## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
## 
## Number of nodes: 5323
## Number of edges: 232328
## 
## Running Louvain algorithm...
## Maximum modularity in 10 random starts: 0.9148
## Number of communities: 11
## Elapsed time: 0 seconds
## 2025-02-06 03:54:57.687669 : Testing Biased Clusters, 0.431 mins elapsed.
## 2025-02-06 03:54:57.734341 : Testing Outlier Clusters, 0.432 mins elapsed.
## 2025-02-06 03:54:57.740222 : Assigning Cluster Names to 11 Clusters, 0.432 mins elapsed.
## 2025-02-06 03:54:57.771847 : Finished addClusters, 0.432 mins elapsed.
projMulti2 <- addClusters(projMulti2, reducedDims = "LSI_RNA", name = "Clusters_RNA", resolution = 0.4, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addClusters-92e0f613a-Date-2025-02-06_Time-03-54-57.780312.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:54:58.432856 : Running Seurats FindClusters (Stuart et al. Cell 2019), 0.001 mins elapsed.
## Computing nearest neighbor graph
## Computing SNN
## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
## 
## Number of nodes: 5323
## Number of edges: 214403
## 
## Running Louvain algorithm...
## Maximum modularity in 10 random starts: 0.9122
## Number of communities: 11
## Elapsed time: 0 seconds
## 2025-02-06 03:55:23.552224 : Testing Biased Clusters, 0.419 mins elapsed.
## 2025-02-06 03:55:23.568193 : Testing Outlier Clusters, 0.42 mins elapsed.
## 2025-02-06 03:55:23.574057 : Assigning Cluster Names to 11 Clusters, 0.42 mins elapsed.
## 2025-02-06 03:55:23.60245 : Finished addClusters, 0.42 mins elapsed.
projMulti2 <- addClusters(projMulti2, reducedDims = "LSI_Combined", name = "Clusters_Combined", resolution = 0.4, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addClusters-95d77b92e-Date-2025-02-06_Time-03-55-23.610747.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:55:24.24496 : Running Seurats FindClusters (Stuart et al. Cell 2019), 0.001 mins elapsed.
## Computing nearest neighbor graph
## Computing SNN
## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
## 
## Number of nodes: 5323
## Number of edges: 233729
## 
## Running Louvain algorithm...
## Maximum modularity in 10 random starts: 0.9241
## Number of communities: 13
## Elapsed time: 0 seconds
## 2025-02-06 03:55:49.45903 : Testing Biased Clusters, 0.421 mins elapsed.
## 2025-02-06 03:55:49.475444 : Testing Outlier Clusters, 0.421 mins elapsed.
## 2025-02-06 03:55:49.482584 : Assigning Cluster Names to 13 Clusters, 0.421 mins elapsed.
## 2025-02-06 03:55:49.518816 : Finished addClusters, 0.422 mins elapsed.
```

Example 19 (r):
```r
projMulti2 <- addClusters(projMulti2, reducedDims = "LSI_ATAC", name = "Clusters_ATAC", resolution = 0.4, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addClusters-9406ddccd-Date-2025-02-06_Time-03-54-31.229961.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:54:31.906183 : Running Seurats FindClusters (Stuart et al. Cell 2019), 0.001 mins elapsed.
## Computing nearest neighbor graph
## Computing SNN
## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
## 
## Number of nodes: 5323
## Number of edges: 232328
## 
## Running Louvain algorithm...
## Maximum modularity in 10 random starts: 0.9148
## Number of communities: 11
## Elapsed time: 0 seconds
## 2025-02-06 03:54:57.687669 : Testing Biased Clusters, 0.431 mins elapsed.
## 2025-02-06 03:54:57.734341 : Testing Outlier Clusters, 0.432 mins elapsed.
## 2025-02-06 03:54:57.740222 : Assigning Cluster Names to 11 Clusters, 0.432 mins elapsed.
## 2025-02-06 03:54:57.771847 : Finished addClusters, 0.432 mins elapsed.
projMulti2 <- addClusters(projMulti2, reducedDims = "LSI_RNA", name = "Clusters_RNA", resolution = 0.4, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addClusters-92e0f613a-Date-2025-02-06_Time-03-54-57.780312.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:54:58.432856 : Running Seurats FindClusters (Stuart et al. Cell 2019), 0.001 mins elapsed.
## Computing nearest neighbor graph
## Computing SNN
## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
## 
## Number of nodes: 5323
## Number of edges: 214403
## 
## Running Louvain algorithm...
## Maximum modularity in 10 random starts: 0.9122
## Number of communities: 11
## Elapsed time: 0 seconds
## 2025-02-06 03:55:23.552224 : Testing Biased Clusters, 0.419 mins elapsed.
## 2025-02-06 03:55:23.568193 : Testing Outlier Clusters, 0.42 mins elapsed.
## 2025-02-06 03:55:23.574057 : Assigning Cluster Names to 11 Clusters, 0.42 mins elapsed.
## 2025-02-06 03:55:23.60245 : Finished addClusters, 0.42 mins elapsed.
projMulti2 <- addClusters(projMulti2, reducedDims = "LSI_Combined", name = "Clusters_Combined", resolution = 0.4, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addClusters-95d77b92e-Date-2025-02-06_Time-03-55-23.610747.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:55:24.24496 : Running Seurats FindClusters (Stuart et al. Cell 2019), 0.001 mins elapsed.
## Computing nearest neighbor graph
## Computing SNN
## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
## 
## Number of nodes: 5323
## Number of edges: 233729
## 
## Running Louvain algorithm...
## Maximum modularity in 10 random starts: 0.9241
## Number of communities: 13
## Elapsed time: 0 seconds
## 2025-02-06 03:55:49.45903 : Testing Biased Clusters, 0.421 mins elapsed.
## 2025-02-06 03:55:49.475444 : Testing Outlier Clusters, 0.421 mins elapsed.
## 2025-02-06 03:55:49.482584 : Assigning Cluster Names to 13 Clusters, 0.421 mins elapsed.
## 2025-02-06 03:55:49.518816 : Finished addClusters, 0.422 mins elapsed.
```

Example 20 (r):
```r
projMulti2 <- addClusters(projMulti2, reducedDims = "LSI_ATAC", name = "Clusters_ATAC", resolution = 0.4, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addClusters-9406ddccd-Date-2025-02-06_Time-03-54-31.229961.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:54:31.906183 : Running Seurats FindClusters (Stuart et al. Cell 2019), 0.001 mins elapsed.
## Computing nearest neighbor graph
## Computing SNN
## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
## 
## Number of nodes: 5323
## Number of edges: 232328
## 
## Running Louvain algorithm...
## Maximum modularity in 10 random starts: 0.9148
## Number of communities: 11
## Elapsed time: 0 seconds
## 2025-02-06 03:54:57.687669 : Testing Biased Clusters, 0.431 mins elapsed.
## 2025-02-06 03:54:57.734341 : Testing Outlier Clusters, 0.432 mins elapsed.
## 2025-02-06 03:54:57.740222 : Assigning Cluster Names to 11 Clusters, 0.432 mins elapsed.
## 2025-02-06 03:54:57.771847 : Finished addClusters, 0.432 mins elapsed.
projMulti2 <- addClusters(projMulti2, reducedDims = "LSI_RNA", name = "Clusters_RNA", resolution = 0.4, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addClusters-92e0f613a-Date-2025-02-06_Time-03-54-57.780312.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:54:58.432856 : Running Seurats FindClusters (Stuart et al. Cell 2019), 0.001 mins elapsed.
## Computing nearest neighbor graph
## Computing SNN
## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
## 
## Number of nodes: 5323
## Number of edges: 214403
## 
## Running Louvain algorithm...
## Maximum modularity in 10 random starts: 0.9122
## Number of communities: 11
## Elapsed time: 0 seconds
## 2025-02-06 03:55:23.552224 : Testing Biased Clusters, 0.419 mins elapsed.
## 2025-02-06 03:55:23.568193 : Testing Outlier Clusters, 0.42 mins elapsed.
## 2025-02-06 03:55:23.574057 : Assigning Cluster Names to 11 Clusters, 0.42 mins elapsed.
## 2025-02-06 03:55:23.60245 : Finished addClusters, 0.42 mins elapsed.
projMulti2 <- addClusters(projMulti2, reducedDims = "LSI_Combined", name = "Clusters_Combined", resolution = 0.4, force = TRUE)
## ArchR logging to : ArchRLogs/ArchR-addClusters-95d77b92e-Date-2025-02-06_Time-03-55-23.610747.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 03:55:24.24496 : Running Seurats FindClusters (Stuart et al. Cell 2019), 0.001 mins elapsed.
## Computing nearest neighbor graph
## Computing SNN
## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
## 
## Number of nodes: 5323
## Number of edges: 233729
## 
## Running Louvain algorithm...
## Maximum modularity in 10 random starts: 0.9241
## Number of communities: 13
## Elapsed time: 0 seconds
## 2025-02-06 03:55:49.45903 : Testing Biased Clusters, 0.421 mins elapsed.
## 2025-02-06 03:55:49.475444 : Testing Outlier Clusters, 0.421 mins elapsed.
## 2025-02-06 03:55:49.482584 : Assigning Cluster Names to 13 Clusters, 0.421 mins elapsed.
## 2025-02-06 03:55:49.518816 : Finished addClusters, 0.422 mins elapsed.
```

Example 21 (javascript):
```javascript
p1 <- plotEmbedding(projMulti2, name = "Clusters_Combined", embedding = "UMAP_ATAC", size = 1, labelAsFactors=F, labelMeans=F)
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9125fa73e-Date-2025-02-06_Time-03-55-49.542472.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9125fa73e-Date-2025-02-06_Time-03-55-49.542472.log
p2 <- plotEmbedding(projMulti2, name = "Clusters_Combined", embedding = "UMAP_RNA", size = 1, labelAsFactors=F, labelMeans=F)
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-95bf8e7f1-Date-2025-02-06_Time-03-55-51.61776.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-95bf8e7f1-Date-2025-02-06_Time-03-55-51.61776.log
p3 <- plotEmbedding(projMulti2, name = "Clusters_Combined", embedding = "UMAP_Combined", size = 1, labelAsFactors=F, labelMeans=F)
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9484f6313-Date-2025-02-06_Time-03-55-53.634987.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9484f6313-Date-2025-02-06_Time-03-55-53.634987.log

p <- lapply(list(p1,p2,p3), function(x){
  x + guides(color = "none", fill = "none") + 
    theme_ArchR(baseSize = 6.5) +
    theme(plot.margin = unit(c(0.1, 0.1, 0.1, 0.1), "cm")) +
    theme(
      axis.text.x=element_blank(), 
      axis.ticks.x=element_blank(), 
      axis.text.y=element_blank(), 
      axis.ticks.y=element_blank()
    )
})

do.call(cowplot::plot_grid, c(list(ncol = 3),p))
```

Example 22 (r):
```r
p1 <- plotEmbedding(projMulti2, name = "Clusters_Combined", embedding = "UMAP_ATAC", size = 1, labelAsFactors=F, labelMeans=F)
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9125fa73e-Date-2025-02-06_Time-03-55-49.542472.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9125fa73e-Date-2025-02-06_Time-03-55-49.542472.log
p2 <- plotEmbedding(projMulti2, name = "Clusters_Combined", embedding = "UMAP_RNA", size = 1, labelAsFactors=F, labelMeans=F)
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-95bf8e7f1-Date-2025-02-06_Time-03-55-51.61776.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-95bf8e7f1-Date-2025-02-06_Time-03-55-51.61776.log
p3 <- plotEmbedding(projMulti2, name = "Clusters_Combined", embedding = "UMAP_Combined", size = 1, labelAsFactors=F, labelMeans=F)
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9484f6313-Date-2025-02-06_Time-03-55-53.634987.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9484f6313-Date-2025-02-06_Time-03-55-53.634987.log

p <- lapply(list(p1,p2,p3), function(x){
  x + guides(color = "none", fill = "none") + 
    theme_ArchR(baseSize = 6.5) +
    theme(plot.margin = unit(c(0.1, 0.1, 0.1, 0.1), "cm")) +
    theme(
      axis.text.x=element_blank(), 
      axis.ticks.x=element_blank(), 
      axis.text.y=element_blank(), 
      axis.ticks.y=element_blank()
    )
})

do.call(cowplot::plot_grid, c(list(ncol = 3),p))
```

Example 23 (r):
```r
p1 <- plotEmbedding(projMulti2, name = "Clusters_Combined", embedding = "UMAP_ATAC", size = 1, labelAsFactors=F, labelMeans=F)
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9125fa73e-Date-2025-02-06_Time-03-55-49.542472.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9125fa73e-Date-2025-02-06_Time-03-55-49.542472.log
p2 <- plotEmbedding(projMulti2, name = "Clusters_Combined", embedding = "UMAP_RNA", size = 1, labelAsFactors=F, labelMeans=F)
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-95bf8e7f1-Date-2025-02-06_Time-03-55-51.61776.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-95bf8e7f1-Date-2025-02-06_Time-03-55-51.61776.log
p3 <- plotEmbedding(projMulti2, name = "Clusters_Combined", embedding = "UMAP_Combined", size = 1, labelAsFactors=F, labelMeans=F)
## ArchR logging to : ArchRLogs/ArchR-plotEmbedding-9484f6313-Date-2025-02-06_Time-03-55-53.634987.log
## If there is an issue, please report to github with logFile!
## Getting UMAP Embedding
## ColorBy = cellColData
## Plotting Embedding
## 1 
## ArchR logging successful to : ArchRLogs/ArchR-plotEmbedding-9484f6313-Date-2025-02-06_Time-03-55-53.634987.log

p <- lapply(list(p1,p2,p3), function(x){
  x + guides(color = "none", fill = "none") + 
    theme_ArchR(baseSize = 6.5) +
    theme(plot.margin = unit(c(0.1, 0.1, 0.1, 0.1), "cm")) +
    theme(
      axis.text.x=element_blank(), 
      axis.ticks.x=element_blank(), 
      axis.text.y=element_blank(), 
      axis.ticks.y=element_blank()
    )
})

do.call(cowplot::plot_grid, c(list(ncol = 3),p))
```

Example 24 (unknown):
```unknown
plotPDF(p1, p2, p3, name = "UMAP-scATAC-scRNA-Combined", addDOC = FALSE)
## Plotting Ggplot!
## Plotting Ggplot!
## Plotting Ggplot!
```

Example 25 (r):
```r
plotPDF(p1, p2, p3, name = "UMAP-scATAC-scRNA-Combined", addDOC = FALSE)
## Plotting Ggplot!
## Plotting Ggplot!
## Plotting Ggplot!
```

Example 26 (r):
```r
plotPDF(p1, p2, p3, name = "UMAP-scATAC-scRNA-Combined", addDOC = FALSE)
## Plotting Ggplot!
## Plotting Ggplot!
## Plotting Ggplot!
```

Example 27 (unknown):
```unknown
cM_atac_rna <- confusionMatrix(paste0(projMulti2$Clusters_ATAC), paste0(projMulti2$Clusters_RNA))
cM_atac_rna <- cM_atac_rna / Matrix::rowSums(cM_atac_rna)

library(pheatmap)
p_atac_rna <- pheatmap::pheatmap(
  mat = as.matrix(cM_atac_rna), 
  color = paletteContinuous("whiteBlue"), 
  border_color = "black"
)
p_atac_rna
```

Example 28 (r):
```r
cM_atac_rna <- confusionMatrix(paste0(projMulti2$Clusters_ATAC), paste0(projMulti2$Clusters_RNA))
cM_atac_rna <- cM_atac_rna / Matrix::rowSums(cM_atac_rna)

library(pheatmap)
p_atac_rna <- pheatmap::pheatmap(
  mat = as.matrix(cM_atac_rna), 
  color = paletteContinuous("whiteBlue"), 
  border_color = "black"
)
p_atac_rna
```

Example 29 (r):
```r
cM_atac_rna <- confusionMatrix(paste0(projMulti2$Clusters_ATAC), paste0(projMulti2$Clusters_RNA))
cM_atac_rna <- cM_atac_rna / Matrix::rowSums(cM_atac_rna)

library(pheatmap)
p_atac_rna <- pheatmap::pheatmap(
  mat = as.matrix(cM_atac_rna), 
  color = paletteContinuous("whiteBlue"), 
  border_color = "black"
)
p_atac_rna
```

Example 30 (python):
```python
pathToMacs2 <- findMacs2()
## Searching For MACS2..
## Found with $PATH at /usr/local/bin/macs2
projMulti2 <- addGroupCoverages(ArchRProj = projMulti2, groupBy = "Clusters_Combined", verbose = FALSE)
## ArchR logging to : ArchRLogs/ArchR-addGroupCoverages-915f0d6b1-Date-2025-02-06_Time-03-56-03.619249.log
## If there is an issue, please report to github with logFile!
## C1 (1 of 13) : CellGroups N = 2
## C2 (2 of 13) : CellGroups N = 2
## C3 (3 of 13) : CellGroups N = 2
## C4 (4 of 13) : CellGroups N = 2
## C5 (5 of 13) : CellGroups N = 2
## C6 (6 of 13) : CellGroups N = 2
## C7 (7 of 13) : CellGroups N = 2
## C8 (8 of 13) : CellGroups N = 2
## C9 (9 of 13) : CellGroups N = 2
## C10 (10 of 13) : CellGroups N = 2
## C11 (11 of 13) : CellGroups N = 2
## C12 (12 of 13) : CellGroups N = 2
## C13 (13 of 13) : CellGroups N = 2
## 2025-02-06 03:56:16.514205 : Creating Coverage Files!, 0.215 mins elapsed.
## 2025-02-06 03:56:16.515878 : Batch Execution w/ safelapply!, 0.215 mins elapsed.
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 47
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 125
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 120
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 500
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 304
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 500
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 286
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 185
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 226
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 192
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 100
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 95
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 41
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 500
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 45
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 286
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 340
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 500
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 67
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## 2025-02-06 04:30:17.554117 : Adding Kmer Bias to Coverage Files!, 34.232 mins elapsed.
## Completed Kmer Bias Calculation
## Adding Kmer Bias (1 of 26)
## Adding Kmer Bias (2 of 26)
## Adding Kmer Bias (3 of 26)
## Adding Kmer Bias (4 of 26)
## Adding Kmer Bias (5 of 26)
## Adding Kmer Bias (6 of 26)
## Adding Kmer Bias (7 of 26)
## Adding Kmer Bias (8 of 26)
## Adding Kmer Bias (9 of 26)
## Adding Kmer Bias (10 of 26)
## Adding Kmer Bias (11 of 26)
## Adding Kmer Bias (12 of 26)
## Adding Kmer Bias (13 of 26)
## Adding Kmer Bias (14 of 26)
## Adding Kmer Bias (15 of 26)
## Adding Kmer Bias (16 of 26)
## Adding Kmer Bias (17 of 26)
## Adding Kmer Bias (18 of 26)
## Adding Kmer Bias (19 of 26)
## Adding Kmer Bias (20 of 26)
## Adding Kmer Bias (21 of 26)
## Adding Kmer Bias (22 of 26)
## Adding Kmer Bias (23 of 26)
## Adding Kmer Bias (24 of 26)
## Adding Kmer Bias (25 of 26)
## Adding Kmer Bias (26 of 26)
## 2025-02-06 04:35:25.79768 : Finished Creation of Coverage Files!, 39.37 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-addGroupCoverages-915f0d6b1-Date-2025-02-06_Time-03-56-03.619249.log
# projMulti2 <- addReproduciblePeakSet(ArchRProj = projMulti2, groupBy = "Clusters_Combined", pathToMacs2 = "/corces/home/rcorces/tools/python/p3.8.5/bin/macs2")
projMulti2 <- addReproduciblePeakSet(ArchRProj = projMulti2, groupBy = "Clusters_Combined", pathToMacs2 = pathToMacs2)
## ArchR logging to : ArchRLogs/ArchR-addReproduciblePeakSet-959b528b2-Date-2025-02-06_Time-04-35-26.047577.log
## If there is an issue, please report to github with logFile!
## Calling Peaks with Macs2
## 2025-02-06 04:35:26.635384 : Peak Calling Parameters!, 0.01 mins elapsed.
##     Group nCells nCellsUsed nReplicates nMin nMax maxPeaks
## C1     C1     50         50           2   40   40    25000
## C2     C2     87         87           2   40   47    43500
## C3     C3    245        245           2  120  125   122500
## C4     C4    959        804           2  304  500   150000
## C5     C5    567        540           2   40  500   150000
## C6     C6    471        471           2  185  286   150000
## C7     C7    418        418           2  192  226   150000
## C8     C8    195        195           2   95  100    97500
## C9     C9     81         81           2   40   41    40500
## C10   C10    798        545           2   45  500   150000
## C11   C11    326        326           2   40  286   150000
## C12   C12    380        380           2   40  340   150000
## C13   C13    746        567           2   67  500   150000
## 2025-02-06 04:35:26.676293 : Batching Peak Calls!, 0.01 mins elapsed.
## 2025-02-06 04:35:26.835947 : Batch Execution w/ safelapply!, 0 mins elapsed.
## 2025-02-06 04:37:32.291989 : Identifying Reproducible Peaks!, 2.104 mins elapsed.
## 2025-02-06 04:37:43.557129 : Creating Union Peak Set!, 2.292 mins elapsed.
## Converged after 9 iterations!
## Plotting Ggplot!
## 2025-02-06 04:37:51.701386 : Finished Creating Union Peak Set (165313)!, 2.428 mins elapsed.
projMulti2 <- addPeakMatrix(ArchRProj = projMulti2)
## ArchR logging to : ArchRLogs/ArchR-addPeakMatrix-9761f2ae6-Date-2025-02-06_Time-04-37-51.709274.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 04:37:51.917238 : Batch Execution w/ safelapply!, 0 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-addPeakMatrix-9761f2ae6-Date-2025-02-06_Time-04-37-51.709274.log
projMulti2 <- addPeak2GeneLinks(ArchRProj = projMulti2, reducedDims = "LSI_Combined", useMatrix = "GeneExpressionMatrix")
## ArchR logging to : ArchRLogs/ArchR-addPeak2GeneLinks-9536355a3-Date-2025-02-06_Time-04-40-28.409441.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 04:40:28.911077 : Getting Available Matrices, 0.008 mins elapsed.
## 2025-02-06 04:40:30.928312 : Filtered Low Prediction Score Cells (0 of 5471, 0), 0.011 mins elapsed.
## 2025-02-06 04:40:31.291405 : Computing KNN, 0.017 mins elapsed.
## 2025-02-06 04:40:31.337867 : Identifying Non-Overlapping KNN pairs, 0.018 mins elapsed.
## 2025-02-06 04:40:32.736373 : Identified 478 Groupings!, 0.042 mins elapsed.
## 2025-02-06 04:40:32.7689 : Getting Group RNA Matrix, 0.042 mins elapsed.
## 2025-02-06 04:41:18.78523 : Getting Group ATAC Matrix, 0.809 mins elapsed.
## 2025-02-06 04:42:14.555358 : Normalizing Group Matrices, 1.739 mins elapsed.
## 2025-02-06 04:42:19.923677 : Finding Peak Gene Pairings, 1.828 mins elapsed.
## 2025-02-06 04:42:20.382133 : Computing Correlations, 1.836 mins elapsed.
## 2025-02-06 04:42:37.464255 : Completed Peak2Gene Correlations!, 2.12 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-addPeak2GeneLinks-9536355a3-Date-2025-02-06_Time-04-40-28.409441.log

p2g <- getPeak2GeneLinks(ArchRProj = projMulti2)

p2g[[1]]
## Ranges object with 104942 ranges and 2 metadata columns:
##            seqnames              ranges strand |     value         FDR
##               <Rle>           <IRanges>  <Rle> | <numeric>   <numeric>
##        [1]     chr1       817339-998050      * |  0.512265 3.39968e-32
##        [2]     chr1       817339-999980      * |  0.510469 6.10720e-32
##        [3]     chr1      817339-1001137      * |  0.635300 6.58780e-54
##        [4]     chr1       827597-844123      * |  0.555816 7.50792e-39
##        [5]     chr1       827597-844646      * |  0.501037 1.24559e-30
##        ...      ...                 ...    ... .       ...         ...
##   [104938]     chrX 154801020-154805396      * |  0.774004 1.65154e-94
##   [104939]     chrX 154805396-155027877      * |  0.470255 1.24530e-26
##   [104940]     chrX 154886348-155026818      * |  0.481967 4.18165e-28
##   [104941]     chrX 155611508-155612876      * |  0.556690 5.39159e-39
##   [104942]     chrX 155612876-155841532      * |  0.533240 2.80429e-35
##   -------
##   seqinfo: 23 sequences from an unspecified genome; no seqlengths
```

Example 31 (r):
```r
pathToMacs2 <- findMacs2()
## Searching For MACS2..
## Found with $PATH at /usr/local/bin/macs2
projMulti2 <- addGroupCoverages(ArchRProj = projMulti2, groupBy = "Clusters_Combined", verbose = FALSE)
## ArchR logging to : ArchRLogs/ArchR-addGroupCoverages-915f0d6b1-Date-2025-02-06_Time-03-56-03.619249.log
## If there is an issue, please report to github with logFile!
## C1 (1 of 13) : CellGroups N = 2
## C2 (2 of 13) : CellGroups N = 2
## C3 (3 of 13) : CellGroups N = 2
## C4 (4 of 13) : CellGroups N = 2
## C5 (5 of 13) : CellGroups N = 2
## C6 (6 of 13) : CellGroups N = 2
## C7 (7 of 13) : CellGroups N = 2
## C8 (8 of 13) : CellGroups N = 2
## C9 (9 of 13) : CellGroups N = 2
## C10 (10 of 13) : CellGroups N = 2
## C11 (11 of 13) : CellGroups N = 2
## C12 (12 of 13) : CellGroups N = 2
## C13 (13 of 13) : CellGroups N = 2
## 2025-02-06 03:56:16.514205 : Creating Coverage Files!, 0.215 mins elapsed.
## 2025-02-06 03:56:16.515878 : Batch Execution w/ safelapply!, 0.215 mins elapsed.
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 47
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 125
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 120
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 500
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 304
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 500
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 286
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 185
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 226
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 192
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 100
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 95
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 41
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 500
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 45
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 286
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 340
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 500
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 67
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## 2025-02-06 04:30:17.554117 : Adding Kmer Bias to Coverage Files!, 34.232 mins elapsed.
## Completed Kmer Bias Calculation
## Adding Kmer Bias (1 of 26)
## Adding Kmer Bias (2 of 26)
## Adding Kmer Bias (3 of 26)
## Adding Kmer Bias (4 of 26)
## Adding Kmer Bias (5 of 26)
## Adding Kmer Bias (6 of 26)
## Adding Kmer Bias (7 of 26)
## Adding Kmer Bias (8 of 26)
## Adding Kmer Bias (9 of 26)
## Adding Kmer Bias (10 of 26)
## Adding Kmer Bias (11 of 26)
## Adding Kmer Bias (12 of 26)
## Adding Kmer Bias (13 of 26)
## Adding Kmer Bias (14 of 26)
## Adding Kmer Bias (15 of 26)
## Adding Kmer Bias (16 of 26)
## Adding Kmer Bias (17 of 26)
## Adding Kmer Bias (18 of 26)
## Adding Kmer Bias (19 of 26)
## Adding Kmer Bias (20 of 26)
## Adding Kmer Bias (21 of 26)
## Adding Kmer Bias (22 of 26)
## Adding Kmer Bias (23 of 26)
## Adding Kmer Bias (24 of 26)
## Adding Kmer Bias (25 of 26)
## Adding Kmer Bias (26 of 26)
## 2025-02-06 04:35:25.79768 : Finished Creation of Coverage Files!, 39.37 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-addGroupCoverages-915f0d6b1-Date-2025-02-06_Time-03-56-03.619249.log
# projMulti2 <- addReproduciblePeakSet(ArchRProj = projMulti2, groupBy = "Clusters_Combined", pathToMacs2 = "/corces/home/rcorces/tools/python/p3.8.5/bin/macs2")
projMulti2 <- addReproduciblePeakSet(ArchRProj = projMulti2, groupBy = "Clusters_Combined", pathToMacs2 = pathToMacs2)
## ArchR logging to : ArchRLogs/ArchR-addReproduciblePeakSet-959b528b2-Date-2025-02-06_Time-04-35-26.047577.log
## If there is an issue, please report to github with logFile!
## Calling Peaks with Macs2
## 2025-02-06 04:35:26.635384 : Peak Calling Parameters!, 0.01 mins elapsed.
##     Group nCells nCellsUsed nReplicates nMin nMax maxPeaks
## C1     C1     50         50           2   40   40    25000
## C2     C2     87         87           2   40   47    43500
## C3     C3    245        245           2  120  125   122500
## C4     C4    959        804           2  304  500   150000
## C5     C5    567        540           2   40  500   150000
## C6     C6    471        471           2  185  286   150000
## C7     C7    418        418           2  192  226   150000
## C8     C8    195        195           2   95  100    97500
## C9     C9     81         81           2   40   41    40500
## C10   C10    798        545           2   45  500   150000
## C11   C11    326        326           2   40  286   150000
## C12   C12    380        380           2   40  340   150000
## C13   C13    746        567           2   67  500   150000
## 2025-02-06 04:35:26.676293 : Batching Peak Calls!, 0.01 mins elapsed.
## 2025-02-06 04:35:26.835947 : Batch Execution w/ safelapply!, 0 mins elapsed.
## 2025-02-06 04:37:32.291989 : Identifying Reproducible Peaks!, 2.104 mins elapsed.
## 2025-02-06 04:37:43.557129 : Creating Union Peak Set!, 2.292 mins elapsed.
## Converged after 9 iterations!
## Plotting Ggplot!
## 2025-02-06 04:37:51.701386 : Finished Creating Union Peak Set (165313)!, 2.428 mins elapsed.
projMulti2 <- addPeakMatrix(ArchRProj = projMulti2)
## ArchR logging to : ArchRLogs/ArchR-addPeakMatrix-9761f2ae6-Date-2025-02-06_Time-04-37-51.709274.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 04:37:51.917238 : Batch Execution w/ safelapply!, 0 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-addPeakMatrix-9761f2ae6-Date-2025-02-06_Time-04-37-51.709274.log
projMulti2 <- addPeak2GeneLinks(ArchRProj = projMulti2, reducedDims = "LSI_Combined", useMatrix = "GeneExpressionMatrix")
## ArchR logging to : ArchRLogs/ArchR-addPeak2GeneLinks-9536355a3-Date-2025-02-06_Time-04-40-28.409441.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 04:40:28.911077 : Getting Available Matrices, 0.008 mins elapsed.
## 2025-02-06 04:40:30.928312 : Filtered Low Prediction Score Cells (0 of 5471, 0), 0.011 mins elapsed.
## 2025-02-06 04:40:31.291405 : Computing KNN, 0.017 mins elapsed.
## 2025-02-06 04:40:31.337867 : Identifying Non-Overlapping KNN pairs, 0.018 mins elapsed.
## 2025-02-06 04:40:32.736373 : Identified 478 Groupings!, 0.042 mins elapsed.
## 2025-02-06 04:40:32.7689 : Getting Group RNA Matrix, 0.042 mins elapsed.
## 2025-02-06 04:41:18.78523 : Getting Group ATAC Matrix, 0.809 mins elapsed.
## 2025-02-06 04:42:14.555358 : Normalizing Group Matrices, 1.739 mins elapsed.
## 2025-02-06 04:42:19.923677 : Finding Peak Gene Pairings, 1.828 mins elapsed.
## 2025-02-06 04:42:20.382133 : Computing Correlations, 1.836 mins elapsed.
## 2025-02-06 04:42:37.464255 : Completed Peak2Gene Correlations!, 2.12 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-addPeak2GeneLinks-9536355a3-Date-2025-02-06_Time-04-40-28.409441.log

p2g <- getPeak2GeneLinks(ArchRProj = projMulti2)

p2g[[1]]
## Ranges object with 104942 ranges and 2 metadata columns:
##            seqnames              ranges strand |     value         FDR
##               <Rle>           <IRanges>  <Rle> | <numeric>   <numeric>
##        [1]     chr1       817339-998050      * |  0.512265 3.39968e-32
##        [2]     chr1       817339-999980      * |  0.510469 6.10720e-32
##        [3]     chr1      817339-1001137      * |  0.635300 6.58780e-54
##        [4]     chr1       827597-844123      * |  0.555816 7.50792e-39
##        [5]     chr1       827597-844646      * |  0.501037 1.24559e-30
##        ...      ...                 ...    ... .       ...         ...
##   [104938]     chrX 154801020-154805396      * |  0.774004 1.65154e-94
##   [104939]     chrX 154805396-155027877      * |  0.470255 1.24530e-26
##   [104940]     chrX 154886348-155026818      * |  0.481967 4.18165e-28
##   [104941]     chrX 155611508-155612876      * |  0.556690 5.39159e-39
##   [104942]     chrX 155612876-155841532      * |  0.533240 2.80429e-35
##   -------
##   seqinfo: 23 sequences from an unspecified genome; no seqlengths
```

Example 32 (r):
```r
pathToMacs2 <- findMacs2()
## Searching For MACS2..
## Found with $PATH at /usr/local/bin/macs2
projMulti2 <- addGroupCoverages(ArchRProj = projMulti2, groupBy = "Clusters_Combined", verbose = FALSE)
## ArchR logging to : ArchRLogs/ArchR-addGroupCoverages-915f0d6b1-Date-2025-02-06_Time-03-56-03.619249.log
## If there is an issue, please report to github with logFile!
## C1 (1 of 13) : CellGroups N = 2
## C2 (2 of 13) : CellGroups N = 2
## C3 (3 of 13) : CellGroups N = 2
## C4 (4 of 13) : CellGroups N = 2
## C5 (5 of 13) : CellGroups N = 2
## C6 (6 of 13) : CellGroups N = 2
## C7 (7 of 13) : CellGroups N = 2
## C8 (8 of 13) : CellGroups N = 2
## C9 (9 of 13) : CellGroups N = 2
## C10 (10 of 13) : CellGroups N = 2
## C11 (11 of 13) : CellGroups N = 2
## C12 (12 of 13) : CellGroups N = 2
## C13 (13 of 13) : CellGroups N = 2
## 2025-02-06 03:56:16.514205 : Creating Coverage Files!, 0.215 mins elapsed.
## 2025-02-06 03:56:16.515878 : Batch Execution w/ safelapply!, 0.215 mins elapsed.
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 47
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 125
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 120
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 500
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 304
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 500
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 286
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 185
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 226
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 192
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 100
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 95
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 41
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 500
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 45
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 286
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 340
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 40
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 500
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## Number of Cells = 67
## Coverage File Exists!
## Added Coverage Group
## Added Metadata Group
## Added ArrowCoverage Class
## Added Coverage/Info
## Added Coverage/Info/CellNames
## 2025-02-06 04:30:17.554117 : Adding Kmer Bias to Coverage Files!, 34.232 mins elapsed.
## Completed Kmer Bias Calculation
## Adding Kmer Bias (1 of 26)
## Adding Kmer Bias (2 of 26)
## Adding Kmer Bias (3 of 26)
## Adding Kmer Bias (4 of 26)
## Adding Kmer Bias (5 of 26)
## Adding Kmer Bias (6 of 26)
## Adding Kmer Bias (7 of 26)
## Adding Kmer Bias (8 of 26)
## Adding Kmer Bias (9 of 26)
## Adding Kmer Bias (10 of 26)
## Adding Kmer Bias (11 of 26)
## Adding Kmer Bias (12 of 26)
## Adding Kmer Bias (13 of 26)
## Adding Kmer Bias (14 of 26)
## Adding Kmer Bias (15 of 26)
## Adding Kmer Bias (16 of 26)
## Adding Kmer Bias (17 of 26)
## Adding Kmer Bias (18 of 26)
## Adding Kmer Bias (19 of 26)
## Adding Kmer Bias (20 of 26)
## Adding Kmer Bias (21 of 26)
## Adding Kmer Bias (22 of 26)
## Adding Kmer Bias (23 of 26)
## Adding Kmer Bias (24 of 26)
## Adding Kmer Bias (25 of 26)
## Adding Kmer Bias (26 of 26)
## 2025-02-06 04:35:25.79768 : Finished Creation of Coverage Files!, 39.37 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-addGroupCoverages-915f0d6b1-Date-2025-02-06_Time-03-56-03.619249.log
# projMulti2 <- addReproduciblePeakSet(ArchRProj = projMulti2, groupBy = "Clusters_Combined", pathToMacs2 = "/corces/home/rcorces/tools/python/p3.8.5/bin/macs2")
projMulti2 <- addReproduciblePeakSet(ArchRProj = projMulti2, groupBy = "Clusters_Combined", pathToMacs2 = pathToMacs2)
## ArchR logging to : ArchRLogs/ArchR-addReproduciblePeakSet-959b528b2-Date-2025-02-06_Time-04-35-26.047577.log
## If there is an issue, please report to github with logFile!
## Calling Peaks with Macs2
## 2025-02-06 04:35:26.635384 : Peak Calling Parameters!, 0.01 mins elapsed.
##     Group nCells nCellsUsed nReplicates nMin nMax maxPeaks
## C1     C1     50         50           2   40   40    25000
## C2     C2     87         87           2   40   47    43500
## C3     C3    245        245           2  120  125   122500
## C4     C4    959        804           2  304  500   150000
## C5     C5    567        540           2   40  500   150000
## C6     C6    471        471           2  185  286   150000
## C7     C7    418        418           2  192  226   150000
## C8     C8    195        195           2   95  100    97500
## C9     C9     81         81           2   40   41    40500
## C10   C10    798        545           2   45  500   150000
## C11   C11    326        326           2   40  286   150000
## C12   C12    380        380           2   40  340   150000
## C13   C13    746        567           2   67  500   150000
## 2025-02-06 04:35:26.676293 : Batching Peak Calls!, 0.01 mins elapsed.
## 2025-02-06 04:35:26.835947 : Batch Execution w/ safelapply!, 0 mins elapsed.
## 2025-02-06 04:37:32.291989 : Identifying Reproducible Peaks!, 2.104 mins elapsed.
## 2025-02-06 04:37:43.557129 : Creating Union Peak Set!, 2.292 mins elapsed.
## Converged after 9 iterations!
## Plotting Ggplot!
## 2025-02-06 04:37:51.701386 : Finished Creating Union Peak Set (165313)!, 2.428 mins elapsed.
projMulti2 <- addPeakMatrix(ArchRProj = projMulti2)
## ArchR logging to : ArchRLogs/ArchR-addPeakMatrix-9761f2ae6-Date-2025-02-06_Time-04-37-51.709274.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 04:37:51.917238 : Batch Execution w/ safelapply!, 0 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-addPeakMatrix-9761f2ae6-Date-2025-02-06_Time-04-37-51.709274.log
projMulti2 <- addPeak2GeneLinks(ArchRProj = projMulti2, reducedDims = "LSI_Combined", useMatrix = "GeneExpressionMatrix")
## ArchR logging to : ArchRLogs/ArchR-addPeak2GeneLinks-9536355a3-Date-2025-02-06_Time-04-40-28.409441.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 04:40:28.911077 : Getting Available Matrices, 0.008 mins elapsed.
## 2025-02-06 04:40:30.928312 : Filtered Low Prediction Score Cells (0 of 5471, 0), 0.011 mins elapsed.
## 2025-02-06 04:40:31.291405 : Computing KNN, 0.017 mins elapsed.
## 2025-02-06 04:40:31.337867 : Identifying Non-Overlapping KNN pairs, 0.018 mins elapsed.
## 2025-02-06 04:40:32.736373 : Identified 478 Groupings!, 0.042 mins elapsed.
## 2025-02-06 04:40:32.7689 : Getting Group RNA Matrix, 0.042 mins elapsed.
## 2025-02-06 04:41:18.78523 : Getting Group ATAC Matrix, 0.809 mins elapsed.
## 2025-02-06 04:42:14.555358 : Normalizing Group Matrices, 1.739 mins elapsed.
## 2025-02-06 04:42:19.923677 : Finding Peak Gene Pairings, 1.828 mins elapsed.
## 2025-02-06 04:42:20.382133 : Computing Correlations, 1.836 mins elapsed.
## 2025-02-06 04:42:37.464255 : Completed Peak2Gene Correlations!, 2.12 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-addPeak2GeneLinks-9536355a3-Date-2025-02-06_Time-04-40-28.409441.log

p2g <- getPeak2GeneLinks(ArchRProj = projMulti2)

p2g[[1]]
## Ranges object with 104942 ranges and 2 metadata columns:
##            seqnames              ranges strand |     value         FDR
##               <Rle>           <IRanges>  <Rle> | <numeric>   <numeric>
##        [1]     chr1       817339-998050      * |  0.512265 3.39968e-32
##        [2]     chr1       817339-999980      * |  0.510469 6.10720e-32
##        [3]     chr1      817339-1001137      * |  0.635300 6.58780e-54
##        [4]     chr1       827597-844123      * |  0.555816 7.50792e-39
##        [5]     chr1       827597-844646      * |  0.501037 1.24559e-30
##        ...      ...                 ...    ... .       ...         ...
##   [104938]     chrX 154801020-154805396      * |  0.774004 1.65154e-94
##   [104939]     chrX 154805396-155027877      * |  0.470255 1.24530e-26
##   [104940]     chrX 154886348-155026818      * |  0.481967 4.18165e-28
##   [104941]     chrX 155611508-155612876      * |  0.556690 5.39159e-39
##   [104942]     chrX 155612876-155841532      * |  0.533240 2.80429e-35
##   -------
##   seqinfo: 23 sequences from an unspecified genome; no seqlengths
```

Example 33 (unknown):
```unknown
getMarkerFeatures()
```

Example 34 (unknown):
```unknown
"TSSEnrichment
```

Example 35 (unknown):
```unknown
"log10(nFrags)"
```

Example 36 (unknown):
```unknown
"log10(Gex_nUMI)"
```

Example 37 (unknown):
```unknown
se <- getMarkerFeatures(ArchRProj = projMulti2,
                        groupBy = "Clusters_Combined",
                        bias = c("TSSEnrichment", "log10(nFrags)", "log10(Gex_nUMI)"))
## ArchR logging to : ArchRLogs/ArchR-getMarkerFeatures-919c73a6d-Date-2025-02-06_Time-04-42-37.719909.log
## If there is an issue, please report to github with logFile!
## MatrixClass = Sparse.Double.Matrix
## 2025-02-06 04:42:36.322358 : Matching Known Biases, 0.004 mins elapsed.
## ###########
## 2025-02-06 04:46:33.377304 : Completed Pairwise Tests, 3.955 mins elapsed.
## ###########
## ArchR logging successful to : ArchRLogs/ArchR-getMarkerFeatures-919c73a6d-Date-2025-02-06_Time-04-42-37.719909.log

heatmap_gex <- plotMarkerHeatmap(
  seMarker = se, 
  cutOff = "FDR <= 0.01 & Log2FC >= 2",
  nLabel = 4,
  transpose = TRUE
)
## ArchR logging to : ArchRLogs/ArchR-plotMarkerHeatmap-9605c8832-Date-2025-02-06_Time-04-46-33.531656.log
## If there is an issue, please report to github with logFile!
## Printing Top Marker Genes:
## C1:
##  MIR6729, LRRC38, TSPAN1, FAAH, TTC39A, TTC39A-AS1, LINC01725, LINC01356, HAO2, LCE3A, SLC9C2, LAD1, VASH2, CDC42BPA, TRIM67
## C2:
##  FAM87B, CLDN19, FCER1A, PACERR, SHISA4, TGFB2-AS1, OR2G3, OR13G1, LINC00842, GPRIN2, VSTM4, DRGX, SLC18A2, NTF3, ADCY6
## C3:
##  MIR6728, NPPA-AS1, TMEM51, C1orf195, IGSF21, LINC01355, ELAVL4, PALMD, LINC01397, RPTN, TNFSF18, BECN2, TMEM26-AS1, LIPK, RBP4
## C4:
##  PADI2, PADI3, MIR3972, PADI6, CDA, LINC01226, MIR1262, MIR378G, CASQ2, LINC00622, ZNF697, PRR9, S100A9, S100A8, OR10K1
## C5:
##  MIR4684, PTGFR, LINC01649, PGLYRP4, CRP, SEC16B, MYBPH, LINC00836, MBL2, LOC101929234, CYP2C19, RPEL1, PNLIPRP3, CLRN3, OR52B2
## C6:
##  LINC01346, PLA2G2D, LINC01141, ALPL, HPCA, GRIK3, MIR4255, LINC01343, BEND5, ROR1, SLC44A5, CYR61, LRRC39, NTNG1, KCND3
## C7:
##  GLIS1, BRDT, EPHX4, VCAM1, GAS5-AS1, FGFR2, KRTAP5-2, FZD4, CADM1, PZP, IFNG, LINC00944, MIR548AR, MIR4502, LOC101928417
## C8:
##  TAS1R2, C8A, C8B, IL23R, IL12RB2, VANGL1, PDZK1, CD160, SH2D1B, LOC100505795, MIR557, XCL1, C1orf21, LGR6, SOX13
## C9:
##  FAM87B, LINC01346, MIR6728, NPPA-AS1, MIR6729, LRRC38, TMEM51-AS1, TMEM51, C1orf195, PADI2, PADI3, MIR3972, PADI4, PADI6, IGSF21
## C10:
##  LOC105755953, TCERG1L-AS1, CABS1, NAP1L3, FAM87B, LINC01346, MIR6728, NPPA-AS1, MIR6729, LRRC38, TMEM51-AS1, TMEM51, C1orf195, PADI2, PADI3
## C11:
##  OR2T4, KLRC1, KRT72, LINC00517, STRA6, CPEB1, SNTG2, LOC100144595, BIRC7, MIR3196, KRTAP12-1, ROBO1, ZBED9, CPA5, CD8A
## C12:
##  MIR4794, MIR675, KRT3, MKRN3, MIR4508, KRT34, MYCNOS, LOC100507600, MIR375, DNAJB8, BPESC1, SLC6A18, MAGI2-AS3, LOC389602, C9orf135-DT
## C13:
##  THRSP, MIR203A, NTRK3-AS1, LINC00852, SNORD123, SNHG18, FAM87B, LINC01346, MIR6728, NPPA-AS1, MIR6729, LRRC38, TMEM51-AS1, TMEM51, C1orf195
## Identified 1260 markers!
##  [1] "MIR6729"      "LRRC38"       "TSPAN1"       "FAAH"         "FAM87B"      
##  [6] "CLDN19"       "FCER1A"       "PACERR"       "MIR6728"      "NPPA-AS1"    
## [11] "TMEM51"       "C1orf195"     "PADI2"        "PADI3"        "MIR3972"     
## [16] "PADI6"        "MIR4684"      "PTGFR"        "LINC01649"    "PGLYRP4"     
## [21] "LINC01346"    "PLA2G2D"      "LINC01141"    "ALPL"         "GLIS1"       
## [26] "BRDT"         "EPHX4"        "VCAM1"        "TAS1R2"       "C8A"         
## [31] "C8B"          "IL23R"        "LOC105755953" "TCERG1L-AS1"  "CABS1"       
## [36] "NAP1L3"       "OR2T4"        "KLRC1"        "KRT72"        "LINC00517"   
## [41] "MIR4794"      "MIR675"       "KRT3"         "MKRN3"        "THRSP"       
## [46] "MIR203A"      "NTRK3-AS1"    "LINC00852"
## Adding Annotations..
## Preparing Main Heatmap..
## 'magick' package is suggested to install to give better rasterization.
## 
## Set `ht_opt$message = FALSE` to turn off this message.
## ArchR logging successful to : ArchRLogs/ArchR-plotMarkerHeatmap-9605c8832-Date-2025-02-06_Time-04-46-33.531656.log

draw(heatmap_gex, heatmap_legend_side = "bot", annotation_legend_side = "bot")
```

Example 38 (r):
```r
se <- getMarkerFeatures(ArchRProj = projMulti2,
                        groupBy = "Clusters_Combined",
                        bias = c("TSSEnrichment", "log10(nFrags)", "log10(Gex_nUMI)"))
## ArchR logging to : ArchRLogs/ArchR-getMarkerFeatures-919c73a6d-Date-2025-02-06_Time-04-42-37.719909.log
## If there is an issue, please report to github with logFile!
## MatrixClass = Sparse.Double.Matrix
## 2025-02-06 04:42:36.322358 : Matching Known Biases, 0.004 mins elapsed.
## ###########
## 2025-02-06 04:46:33.377304 : Completed Pairwise Tests, 3.955 mins elapsed.
## ###########
## ArchR logging successful to : ArchRLogs/ArchR-getMarkerFeatures-919c73a6d-Date-2025-02-06_Time-04-42-37.719909.log

heatmap_gex <- plotMarkerHeatmap(
  seMarker = se, 
  cutOff = "FDR <= 0.01 & Log2FC >= 2",
  nLabel = 4,
  transpose = TRUE
)
## ArchR logging to : ArchRLogs/ArchR-plotMarkerHeatmap-9605c8832-Date-2025-02-06_Time-04-46-33.531656.log
## If there is an issue, please report to github with logFile!
## Printing Top Marker Genes:
## C1:
##  MIR6729, LRRC38, TSPAN1, FAAH, TTC39A, TTC39A-AS1, LINC01725, LINC01356, HAO2, LCE3A, SLC9C2, LAD1, VASH2, CDC42BPA, TRIM67
## C2:
##  FAM87B, CLDN19, FCER1A, PACERR, SHISA4, TGFB2-AS1, OR2G3, OR13G1, LINC00842, GPRIN2, VSTM4, DRGX, SLC18A2, NTF3, ADCY6
## C3:
##  MIR6728, NPPA-AS1, TMEM51, C1orf195, IGSF21, LINC01355, ELAVL4, PALMD, LINC01397, RPTN, TNFSF18, BECN2, TMEM26-AS1, LIPK, RBP4
## C4:
##  PADI2, PADI3, MIR3972, PADI6, CDA, LINC01226, MIR1262, MIR378G, CASQ2, LINC00622, ZNF697, PRR9, S100A9, S100A8, OR10K1
## C5:
##  MIR4684, PTGFR, LINC01649, PGLYRP4, CRP, SEC16B, MYBPH, LINC00836, MBL2, LOC101929234, CYP2C19, RPEL1, PNLIPRP3, CLRN3, OR52B2
## C6:
##  LINC01346, PLA2G2D, LINC01141, ALPL, HPCA, GRIK3, MIR4255, LINC01343, BEND5, ROR1, SLC44A5, CYR61, LRRC39, NTNG1, KCND3
## C7:
##  GLIS1, BRDT, EPHX4, VCAM1, GAS5-AS1, FGFR2, KRTAP5-2, FZD4, CADM1, PZP, IFNG, LINC00944, MIR548AR, MIR4502, LOC101928417
## C8:
##  TAS1R2, C8A, C8B, IL23R, IL12RB2, VANGL1, PDZK1, CD160, SH2D1B, LOC100505795, MIR557, XCL1, C1orf21, LGR6, SOX13
## C9:
##  FAM87B, LINC01346, MIR6728, NPPA-AS1, MIR6729, LRRC38, TMEM51-AS1, TMEM51, C1orf195, PADI2, PADI3, MIR3972, PADI4, PADI6, IGSF21
## C10:
##  LOC105755953, TCERG1L-AS1, CABS1, NAP1L3, FAM87B, LINC01346, MIR6728, NPPA-AS1, MIR6729, LRRC38, TMEM51-AS1, TMEM51, C1orf195, PADI2, PADI3
## C11:
##  OR2T4, KLRC1, KRT72, LINC00517, STRA6, CPEB1, SNTG2, LOC100144595, BIRC7, MIR3196, KRTAP12-1, ROBO1, ZBED9, CPA5, CD8A
## C12:
##  MIR4794, MIR675, KRT3, MKRN3, MIR4508, KRT34, MYCNOS, LOC100507600, MIR375, DNAJB8, BPESC1, SLC6A18, MAGI2-AS3, LOC389602, C9orf135-DT
## C13:
##  THRSP, MIR203A, NTRK3-AS1, LINC00852, SNORD123, SNHG18, FAM87B, LINC01346, MIR6728, NPPA-AS1, MIR6729, LRRC38, TMEM51-AS1, TMEM51, C1orf195
## Identified 1260 markers!
##  [1] "MIR6729"      "LRRC38"       "TSPAN1"       "FAAH"         "FAM87B"      
##  [6] "CLDN19"       "FCER1A"       "PACERR"       "MIR6728"      "NPPA-AS1"    
## [11] "TMEM51"       "C1orf195"     "PADI2"        "PADI3"        "MIR3972"     
## [16] "PADI6"        "MIR4684"      "PTGFR"        "LINC01649"    "PGLYRP4"     
## [21] "LINC01346"    "PLA2G2D"      "LINC01141"    "ALPL"         "GLIS1"       
## [26] "BRDT"         "EPHX4"        "VCAM1"        "TAS1R2"       "C8A"         
## [31] "C8B"          "IL23R"        "LOC105755953" "TCERG1L-AS1"  "CABS1"       
## [36] "NAP1L3"       "OR2T4"        "KLRC1"        "KRT72"        "LINC00517"   
## [41] "MIR4794"      "MIR675"       "KRT3"         "MKRN3"        "THRSP"       
## [46] "MIR203A"      "NTRK3-AS1"    "LINC00852"
## Adding Annotations..
## Preparing Main Heatmap..
## 'magick' package is suggested to install to give better rasterization.
## 
## Set `ht_opt$message = FALSE` to turn off this message.
## ArchR logging successful to : ArchRLogs/ArchR-plotMarkerHeatmap-9605c8832-Date-2025-02-06_Time-04-46-33.531656.log

draw(heatmap_gex, heatmap_legend_side = "bot", annotation_legend_side = "bot")
```

Example 39 (r):
```r
se <- getMarkerFeatures(ArchRProj = projMulti2,
                        groupBy = "Clusters_Combined",
                        bias = c("TSSEnrichment", "log10(nFrags)", "log10(Gex_nUMI)"))
## ArchR logging to : ArchRLogs/ArchR-getMarkerFeatures-919c73a6d-Date-2025-02-06_Time-04-42-37.719909.log
## If there is an issue, please report to github with logFile!
## MatrixClass = Sparse.Double.Matrix
## 2025-02-06 04:42:36.322358 : Matching Known Biases, 0.004 mins elapsed.
## ###########
## 2025-02-06 04:46:33.377304 : Completed Pairwise Tests, 3.955 mins elapsed.
## ###########
## ArchR logging successful to : ArchRLogs/ArchR-getMarkerFeatures-919c73a6d-Date-2025-02-06_Time-04-42-37.719909.log

heatmap_gex <- plotMarkerHeatmap(
  seMarker = se, 
  cutOff = "FDR <= 0.01 & Log2FC >= 2",
  nLabel = 4,
  transpose = TRUE
)
## ArchR logging to : ArchRLogs/ArchR-plotMarkerHeatmap-9605c8832-Date-2025-02-06_Time-04-46-33.531656.log
## If there is an issue, please report to github with logFile!
## Printing Top Marker Genes:
## C1:
##  MIR6729, LRRC38, TSPAN1, FAAH, TTC39A, TTC39A-AS1, LINC01725, LINC01356, HAO2, LCE3A, SLC9C2, LAD1, VASH2, CDC42BPA, TRIM67
## C2:
##  FAM87B, CLDN19, FCER1A, PACERR, SHISA4, TGFB2-AS1, OR2G3, OR13G1, LINC00842, GPRIN2, VSTM4, DRGX, SLC18A2, NTF3, ADCY6
## C3:
##  MIR6728, NPPA-AS1, TMEM51, C1orf195, IGSF21, LINC01355, ELAVL4, PALMD, LINC01397, RPTN, TNFSF18, BECN2, TMEM26-AS1, LIPK, RBP4
## C4:
##  PADI2, PADI3, MIR3972, PADI6, CDA, LINC01226, MIR1262, MIR378G, CASQ2, LINC00622, ZNF697, PRR9, S100A9, S100A8, OR10K1
## C5:
##  MIR4684, PTGFR, LINC01649, PGLYRP4, CRP, SEC16B, MYBPH, LINC00836, MBL2, LOC101929234, CYP2C19, RPEL1, PNLIPRP3, CLRN3, OR52B2
## C6:
##  LINC01346, PLA2G2D, LINC01141, ALPL, HPCA, GRIK3, MIR4255, LINC01343, BEND5, ROR1, SLC44A5, CYR61, LRRC39, NTNG1, KCND3
## C7:
##  GLIS1, BRDT, EPHX4, VCAM1, GAS5-AS1, FGFR2, KRTAP5-2, FZD4, CADM1, PZP, IFNG, LINC00944, MIR548AR, MIR4502, LOC101928417
## C8:
##  TAS1R2, C8A, C8B, IL23R, IL12RB2, VANGL1, PDZK1, CD160, SH2D1B, LOC100505795, MIR557, XCL1, C1orf21, LGR6, SOX13
## C9:
##  FAM87B, LINC01346, MIR6728, NPPA-AS1, MIR6729, LRRC38, TMEM51-AS1, TMEM51, C1orf195, PADI2, PADI3, MIR3972, PADI4, PADI6, IGSF21
## C10:
##  LOC105755953, TCERG1L-AS1, CABS1, NAP1L3, FAM87B, LINC01346, MIR6728, NPPA-AS1, MIR6729, LRRC38, TMEM51-AS1, TMEM51, C1orf195, PADI2, PADI3
## C11:
##  OR2T4, KLRC1, KRT72, LINC00517, STRA6, CPEB1, SNTG2, LOC100144595, BIRC7, MIR3196, KRTAP12-1, ROBO1, ZBED9, CPA5, CD8A
## C12:
##  MIR4794, MIR675, KRT3, MKRN3, MIR4508, KRT34, MYCNOS, LOC100507600, MIR375, DNAJB8, BPESC1, SLC6A18, MAGI2-AS3, LOC389602, C9orf135-DT
## C13:
##  THRSP, MIR203A, NTRK3-AS1, LINC00852, SNORD123, SNHG18, FAM87B, LINC01346, MIR6728, NPPA-AS1, MIR6729, LRRC38, TMEM51-AS1, TMEM51, C1orf195
## Identified 1260 markers!
##  [1] "MIR6729"      "LRRC38"       "TSPAN1"       "FAAH"         "FAM87B"      
##  [6] "CLDN19"       "FCER1A"       "PACERR"       "MIR6728"      "NPPA-AS1"    
## [11] "TMEM51"       "C1orf195"     "PADI2"        "PADI3"        "MIR3972"     
## [16] "PADI6"        "MIR4684"      "PTGFR"        "LINC01649"    "PGLYRP4"     
## [21] "LINC01346"    "PLA2G2D"      "LINC01141"    "ALPL"         "GLIS1"       
## [26] "BRDT"         "EPHX4"        "VCAM1"        "TAS1R2"       "C8A"         
## [31] "C8B"          "IL23R"        "LOC105755953" "TCERG1L-AS1"  "CABS1"       
## [36] "NAP1L3"       "OR2T4"        "KLRC1"        "KRT72"        "LINC00517"   
## [41] "MIR4794"      "MIR675"       "KRT3"         "MKRN3"        "THRSP"       
## [46] "MIR203A"      "NTRK3-AS1"    "LINC00852"
## Adding Annotations..
## Preparing Main Heatmap..
## 'magick' package is suggested to install to give better rasterization.
## 
## Set `ht_opt$message = FALSE` to turn off this message.
## ArchR logging successful to : ArchRLogs/ArchR-plotMarkerHeatmap-9605c8832-Date-2025-02-06_Time-04-46-33.531656.log

draw(heatmap_gex, heatmap_legend_side = "bot", annotation_legend_side = "bot")
```

Example 40 (javascript):
```javascript
projMulti2 <- saveArchRProject(ArchRProj = projMulti2, outputDirectory = "Save-ProjMulti2", overwrite = TRUE, load = TRUE)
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

Example 41 (r):
```r
projMulti2 <- saveArchRProject(ArchRProj = projMulti2, outputDirectory = "Save-ProjMulti2", overwrite = TRUE, load = TRUE)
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

Example 42 (r):
```r
projMulti2 <- saveArchRProject(ArchRProj = projMulti2, outputDirectory = "Save-ProjMulti2", overwrite = TRUE, load = TRUE)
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

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_importing-an-embedding-from-external-software.html

**Contents:**
- 8.5 Importing an embedding from external software

If you have analyzed data using another package, you can always import your embedding coordinates into ArchR. To do this, you need to create the various attributes that ArchR expects of an embedding and then add this to the embeddings slot of your ArchRProject.

The key component of an embedding in ArchR is a DataFrame that contains the cell names and the embedding coordinates of each cell. In the below example, we will randomly generate arbitrary UMAP coordinates for all of the cells in projHeme5 but in your own application you would need to provide UMAP coordinates ordered in the same order as returned by getCellNames().

With this, we would be able to use this embedding by name as with any other embedding in our ArchRProject. It is important to note that the embedding coordinate column names (i.e "custom#UMAP1" and "custom#UMAP2" in the example above) must contain the # in the name as this is used in string splitting operations in plotEmbedding() and other functions.

**Examples:**

Example 1 (unknown):
```unknown
ArchRProject
```

Example 2 (unknown):
```unknown
getCellNames()
```

Example 3 (unknown):
```unknown
#simulate mock UMAP data by random sampling
umap1 <- (sample(x = -100000:100000, size = length(getCellNames(projHeme2)), replace = FALSE))/10000
umap2 <- (sample(x = -100000:100000, size = length(getCellNames(projHeme2)), replace = FALSE))/10000

#add embedding to projHeme2
umap_df <- DataFrame(row.names = getCellNames(projHeme2), "custom#UMAP1" = umap1, "custom#UMAP2" =  umap2, check.names = FALSE)
projHeme2@embeddings$customUMAP <- SimpleList(df = umap_df, params = list())
```

Example 4 (r):
```r
#simulate mock UMAP data by random sampling
umap1 <- (sample(x = -100000:100000, size = length(getCellNames(projHeme2)), replace = FALSE))/10000
umap2 <- (sample(x = -100000:100000, size = length(getCellNames(projHeme2)), replace = FALSE))/10000

#add embedding to projHeme2
umap_df <- DataFrame(row.names = getCellNames(projHeme2), "custom#UMAP1" = umap1, "custom#UMAP2" =  umap2, check.names = FALSE)
projHeme2@embeddings$customUMAP <- SimpleList(df = umap_df, params = list())
```

Example 5 (r):
```r
#simulate mock UMAP data by random sampling
umap1 <- (sample(x = -100000:100000, size = length(getCellNames(projHeme2)), replace = FALSE))/10000
umap2 <- (sample(x = -100000:100000, size = length(getCellNames(projHeme2)), replace = FALSE))/10000

#add embedding to projHeme2
umap_df <- DataFrame(row.names = getCellNames(projHeme2), "custom#UMAP1" = umap1, "custom#UMAP2" =  umap2, check.names = FALSE)
projHeme2@embeddings$customUMAP <- SimpleList(df = umap_df, params = list())
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
"custom#UMAP1"
```

Example 8 (unknown):
```unknown
"custom#UMAP2"
```

Example 9 (unknown):
```unknown
plotEmbedding()
```

Example 10 (unknown):
```unknown
getEmbedding(ArchRProj = projHeme2, embedding = "customUMAP")
## DataFrame with 10250 rows and 2 columns
##                                   custom#UMAP1 custom#UMAP2
##                                      <numeric>    <numeric>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1       8.0523       4.0882
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1       9.5409      -1.0883
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1      -2.0659      -0.2871
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1       7.0213       2.7621
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1      -9.3855       7.6017
## ...                                        ...          ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1       1.5187       0.0296
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1       0.0526      -9.3273
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1      -2.9732       4.4179
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1      -5.9111       3.7804
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1       0.5146      -2.9185
```

Example 11 (r):
```r
getEmbedding(ArchRProj = projHeme2, embedding = "customUMAP")
## DataFrame with 10250 rows and 2 columns
##                                   custom#UMAP1 custom#UMAP2
##                                      <numeric>    <numeric>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1       8.0523       4.0882
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1       9.5409      -1.0883
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1      -2.0659      -0.2871
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1       7.0213       2.7621
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1      -9.3855       7.6017
## ...                                        ...          ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1       1.5187       0.0296
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1       0.0526      -9.3273
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1      -2.9732       4.4179
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1      -5.9111       3.7804
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1       0.5146      -2.9185
```

Example 12 (r):
```r
getEmbedding(ArchRProj = projHeme2, embedding = "customUMAP")
## DataFrame with 10250 rows and 2 columns
##                                   custom#UMAP1 custom#UMAP2
##                                      <numeric>    <numeric>
## scATAC_BMMC_R1#TTATGTCAGTGATTAG-1       8.0523       4.0882
## scATAC_BMMC_R1#AAGATAGTCACCGCGA-1       9.5409      -1.0883
## scATAC_BMMC_R1#GCATTGAAGATTCCGT-1      -2.0659      -0.2871
## scATAC_BMMC_R1#TATGTTCAGGGTTCCC-1       7.0213       2.7621
## scATAC_BMMC_R1#TCCATCGGTCCCGTGA-1      -9.3855       7.6017
## ...                                        ...          ...
## scATAC_PBMC_R1#GCTGCGAAGATCCGAG-1       1.5187       0.0296
## scATAC_PBMC_R1#GCAGCTGGTGGCCTTG-1       0.0526      -9.3273
## scATAC_PBMC_R1#GCAGATTGTACGCAAG-1      -2.9732       4.4179
## scATAC_PBMC_R1#TTCGTTACATTGAACC-1      -5.9111       3.7804
## scATAC_PBMC_R1#CGCTATCGTGAGGTCA-1       0.5146      -2.9185
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_using-bam-files-for-arrow-file-creation.html

**Contents:**
- 3.8 Using BAM files for Arrow File creation

Though fragment files are strongly preferred because of their very standardized format, BAM files can also be used as input for Arrow File creation in ArchR. The key to getting this to work is understanding your BAM file structure, in particular which field of the BAM file contains the cell-specific barcode information. In this example, we will download some data from 10x Genomics to illustrate how to use BAM files as input to createArrowFiles(). Using samtools view

If we were to use samtools view from the command line to look at this BAM file, the first line would look like this:

Here, the CB tag is used to store the cell-specific barcode, in this case CB:Z:GCGGGTTAGAACGTCG-1. This means that we will pass bcTag = "CB" to createArrowFiles() to tell it to look for the CB tag. If, for example, your BAM files come from a scATAC-seq technology other than 10x Genomics, the relevant tag will likely be different. On top of that, the format of the cell-specific barcode may also be different. In these cases, it may be necessary to use the gsubExpression parameter to clean up the cell-specific barcode string. The other important input parameter is bamFlag which will determine which reads or fragments are viewed as valid. The value passed to bamFlag should be in the format of a scanBamFlag used by ScanBam in Rsamtools.

In addition to understanding the structure of you BAM file, you may need to pre-process your BAM file by:

In the case of our example data that we just downloaded, we can proceed to Arrow file creation.

**Examples:**

Example 1 (unknown):
```unknown
createArrowFiles()
```

Example 2 (unknown):
```unknown
samtools view
```

Example 3 (unknown):
```unknown
#set timeout to prevent interrupting large file download
options(timeout=1000)
dir.create(path = "./PBMC_BAM")
down_df <- data.frame(
    fileUrl = c("https://cf.10xgenomics.com/samples/cell-atac/2.0.0/atac_pbmc_500_nextgem/atac_pbmc_500_nextgem_possorted_bam.bam",
    "https://cf.10xgenomics.com/samples/cell-atac/2.0.0/atac_pbmc_500_nextgem/atac_pbmc_500_nextgem_possorted_bam.bam.bai"),
    md5sum = c("8140a2218ecdfd276aca5c4bb999c989","d3c5f5a00fec76378f2a947749ff2cf5")
)

#we will use a hidden ArchR function to do the download. This automatically checks the md5sum.
ArchR:::.downloadFiles(filesUrl = down_df, pathDownload = "./PBMC_BAM", threads = 1)
## Downloading files to ./PBMC_BAM...
## Downloading file atac_pbmc_500_nextgem_possorted_bam.bam...
## Downloading file atac_pbmc_500_nextgem_possorted_bam.bam.bai...
## [[1]]
## [1] 0
## 
## [[2]]
## [1] 0
```

Example 4 (r):
```r
#set timeout to prevent interrupting large file download
options(timeout=1000)
dir.create(path = "./PBMC_BAM")
down_df <- data.frame(
    fileUrl = c("https://cf.10xgenomics.com/samples/cell-atac/2.0.0/atac_pbmc_500_nextgem/atac_pbmc_500_nextgem_possorted_bam.bam",
    "https://cf.10xgenomics.com/samples/cell-atac/2.0.0/atac_pbmc_500_nextgem/atac_pbmc_500_nextgem_possorted_bam.bam.bai"),
    md5sum = c("8140a2218ecdfd276aca5c4bb999c989","d3c5f5a00fec76378f2a947749ff2cf5")
)

#we will use a hidden ArchR function to do the download. This automatically checks the md5sum.
ArchR:::.downloadFiles(filesUrl = down_df, pathDownload = "./PBMC_BAM", threads = 1)
## Downloading files to ./PBMC_BAM...
## Downloading file atac_pbmc_500_nextgem_possorted_bam.bam...
## Downloading file atac_pbmc_500_nextgem_possorted_bam.bam.bai...
## [[1]]
## [1] 0
## 
## [[2]]
## [1] 0
```

Example 5 (r):
```r
#set timeout to prevent interrupting large file download
options(timeout=1000)
dir.create(path = "./PBMC_BAM")
down_df <- data.frame(
    fileUrl = c("https://cf.10xgenomics.com/samples/cell-atac/2.0.0/atac_pbmc_500_nextgem/atac_pbmc_500_nextgem_possorted_bam.bam",
    "https://cf.10xgenomics.com/samples/cell-atac/2.0.0/atac_pbmc_500_nextgem/atac_pbmc_500_nextgem_possorted_bam.bam.bai"),
    md5sum = c("8140a2218ecdfd276aca5c4bb999c989","d3c5f5a00fec76378f2a947749ff2cf5")
)

#we will use a hidden ArchR function to do the download. This automatically checks the md5sum.
ArchR:::.downloadFiles(filesUrl = down_df, pathDownload = "./PBMC_BAM", threads = 1)
## Downloading files to ./PBMC_BAM...
## Downloading file atac_pbmc_500_nextgem_possorted_bam.bam...
## Downloading file atac_pbmc_500_nextgem_possorted_bam.bam.bai...
## [[1]]
## [1] 0
## 
## [[2]]
## [1] 0
```

Example 6 (unknown):
```unknown
samtools view
```

Example 7 (unknown):
```unknown
A00519:269:H7FM2DRXX:2:1201:1985:18834  83      chr1    9997    0       50M     =       10022   -25     CAGATAACCCTAACCCTAACCCTAACCCTAACCCTAACCCTAACCCTAAC  ,,,:FF,,F,FF,FFFFFFF:FFFFFFFFFFFFFFF:FF:FFF,:FFFFF      NM:i:1  MD:Z:1C48       AS:i:48 XS:i:47 CR:Z:GCGGGTTAGAACGTCG       CY:Z:FFFFFFFF:FFFFFFF   CB:Z:GCGGGTTAGAACGTCG-1 BC:Z:ATCGTACT   QT:Z:FFFFFFFF   RG:Z:atac_pbmc_500_nextgem:MissingLibrary:1:H7FM2DRXX:2
```

Example 8 (unknown):
```unknown
A00519:269:H7FM2DRXX:2:1201:1985:18834  83      chr1    9997    0       50M     =       10022   -25     CAGATAACCCTAACCCTAACCCTAACCCTAACCCTAACCCTAACCCTAAC  ,,,:FF,,F,FF,FFFFFFF:FFFFFFFFFFFFFFF:FF:FFF,:FFFFF      NM:i:1  MD:Z:1C48       AS:i:48 XS:i:47 CR:Z:GCGGGTTAGAACGTCG       CY:Z:FFFFFFFF:FFFFFFF   CB:Z:GCGGGTTAGAACGTCG-1 BC:Z:ATCGTACT   QT:Z:FFFFFFFF   RG:Z:atac_pbmc_500_nextgem:MissingLibrary:1:H7FM2DRXX:2
```

Example 9 (unknown):
```unknown
CB:Z:GCGGGTTAGAACGTCG-1
```

Example 10 (unknown):
```unknown
bcTag = "CB"
```

Example 11 (unknown):
```unknown
createArrowFiles()
```

Example 12 (unknown):
```unknown
gsubExpression
```

Example 13 (unknown):
```unknown
scanBamFlag
```

Example 14 (python):
```python
addArchRGenome("hg38")
## Setting default genome to Hg38.

ArrowBam <- createArrowFiles(
  inputFiles = "./PBMC_BAM/atac_pbmc_500_nextgem_possorted_bam.bam",
  sampleNames = "bam10x",
  minTSS = 4, #Dont set this too high because you can always increase later
  minFrags = 1000, 
  addTileMat = FALSE,
  addGeneScoreMat = FALSE,
  bcTag = "CB",
  bamFlag = list(isMinusStrand = FALSE, isProperPair = TRUE, isDuplicate = FALSE)
)
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## ArchR logging to : ArchRLogs/ArchR-createArrows-3c35f9e82ed-Date-2024-12-03_Time-22-53-56.790142.log
## If there is an issue, please report to github with logFile!
## Cleaning Temporary Files
## subThreading Disabled since ArchRLocking is TRUE see `addArchRLocking`
## 2024-12-03 22:53:57.365419 : Batch Execution w/ safelapply!, 0 mins elapsed.
## (bam10x : 1 of 1) Determining Arrow Method to use!
## 2024-12-03 22:53:57.425019 : (bam10x : 1 of 1) Reading In Fragments from inputFiles (readMethod = bam), 0.001 mins elapsed.
## 2024-12-03 22:53:57.43465 : (bam10x : 1 of 1) Tabix Bam To Temporary File, 0.001 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:54:24.046554 : (bam10x : 1 of 1) Reading BamFile 8 Percent, 0.445 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:54:45.353068 : (bam10x : 1 of 1) Reading BamFile 17 Percent, 0.8 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:55:04.430925 : (bam10x : 1 of 1) Reading BamFile 25 Percent, 1.118 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:55:22.53187 : (bam10x : 1 of 1) Reading BamFile 33 Percent, 1.419 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:55:40.110187 : (bam10x : 1 of 1) Reading BamFile 42 Percent, 1.712 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:55:58.812456 : (bam10x : 1 of 1) Reading BamFile 50 Percent, 2.024 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:56:14.042159 : (bam10x : 1 of 1) Reading BamFile 58 Percent, 2.278 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:56:30.364622 : (bam10x : 1 of 1) Reading BamFile 67 Percent, 2.55 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:56:48.562311 : (bam10x : 1 of 1) Reading BamFile 75 Percent, 2.853 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:57:08.5803 : (bam10x : 1 of 1) Reading BamFile 83 Percent, 3.187 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:57:20.790855 : (bam10x : 1 of 1) Reading BamFile 92 Percent, 3.39 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:57:32.016427 : (bam10x : 1 of 1) Reading BamFile 100 Percent, 3.578 mins elapsed.
## 2024-12-03 22:57:32.942728 : (bam10x : 1 of 1) Successful creation of Temporary File, 3.593 mins elapsed.
## 2024-12-03 22:57:32.949099 : (bam10x : 1 of 1) Creating ArrowFile From Temporary File, 3.593 mins elapsed.
## 2024-12-03 22:58:36.770678 : (bam10x : 1 of 1) Successful creation of Arrow File, 4.657 mins elapsed.
## 2024-12-03 22:59:41.547574 : (bam10x : 1 of 1) CellStats : Number of Cells Pass Filter = 568 , 5.736 mins elapsed.
## 2024-12-03 22:59:41.552092 : (bam10x : 1 of 1) CellStats : Median Frags = 16887 , 5.736 mins elapsed.
## 2024-12-03 22:59:41.557904 : (bam10x : 1 of 1) CellStats : Median TSS Enrichment = 19.811 , 5.737 mins elapsed.
## 2024-12-03 22:59:42.741133 : (bam10x : 1 of 1) Adding Additional Feature Counts!, 5.756 mins elapsed.
## 2024-12-03 23:00:41.631099 : (bam10x : 1 of 1) Removing Fragments from Filtered Cells, 6.738 mins elapsed.
## 2024-12-03 23:00:41.638938 : (bam10x : 1 of 1) Creating Filtered Arrow File, 6.738 mins elapsed.
## 2024-12-03 23:01:05.535157 : (bam10x : 1 of 1) Finished Constructing Filtered Arrow File!, 7.136 mins elapsed.
## 2024-12-03 23:01:05.66431 : (bam10x : 1 of 1) Finished Creating Arrow File, 7.138 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-createArrows-3c35f9e82ed-Date-2024-12-03_Time-22-53-56.790142.log
```

Example 15 (r):
```r
addArchRGenome("hg38")
## Setting default genome to Hg38.

ArrowBam <- createArrowFiles(
  inputFiles = "./PBMC_BAM/atac_pbmc_500_nextgem_possorted_bam.bam",
  sampleNames = "bam10x",
  minTSS = 4, #Dont set this too high because you can always increase later
  minFrags = 1000, 
  addTileMat = FALSE,
  addGeneScoreMat = FALSE,
  bcTag = "CB",
  bamFlag = list(isMinusStrand = FALSE, isProperPair = TRUE, isDuplicate = FALSE)
)
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## ArchR logging to : ArchRLogs/ArchR-createArrows-3c35f9e82ed-Date-2024-12-03_Time-22-53-56.790142.log
## If there is an issue, please report to github with logFile!
## Cleaning Temporary Files
## subThreading Disabled since ArchRLocking is TRUE see `addArchRLocking`
## 2024-12-03 22:53:57.365419 : Batch Execution w/ safelapply!, 0 mins elapsed.
## (bam10x : 1 of 1) Determining Arrow Method to use!
## 2024-12-03 22:53:57.425019 : (bam10x : 1 of 1) Reading In Fragments from inputFiles (readMethod = bam), 0.001 mins elapsed.
## 2024-12-03 22:53:57.43465 : (bam10x : 1 of 1) Tabix Bam To Temporary File, 0.001 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:54:24.046554 : (bam10x : 1 of 1) Reading BamFile 8 Percent, 0.445 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:54:45.353068 : (bam10x : 1 of 1) Reading BamFile 17 Percent, 0.8 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:55:04.430925 : (bam10x : 1 of 1) Reading BamFile 25 Percent, 1.118 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:55:22.53187 : (bam10x : 1 of 1) Reading BamFile 33 Percent, 1.419 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:55:40.110187 : (bam10x : 1 of 1) Reading BamFile 42 Percent, 1.712 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:55:58.812456 : (bam10x : 1 of 1) Reading BamFile 50 Percent, 2.024 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:56:14.042159 : (bam10x : 1 of 1) Reading BamFile 58 Percent, 2.278 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:56:30.364622 : (bam10x : 1 of 1) Reading BamFile 67 Percent, 2.55 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:56:48.562311 : (bam10x : 1 of 1) Reading BamFile 75 Percent, 2.853 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:57:08.5803 : (bam10x : 1 of 1) Reading BamFile 83 Percent, 3.187 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:57:20.790855 : (bam10x : 1 of 1) Reading BamFile 92 Percent, 3.39 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:57:32.016427 : (bam10x : 1 of 1) Reading BamFile 100 Percent, 3.578 mins elapsed.
## 2024-12-03 22:57:32.942728 : (bam10x : 1 of 1) Successful creation of Temporary File, 3.593 mins elapsed.
## 2024-12-03 22:57:32.949099 : (bam10x : 1 of 1) Creating ArrowFile From Temporary File, 3.593 mins elapsed.
## 2024-12-03 22:58:36.770678 : (bam10x : 1 of 1) Successful creation of Arrow File, 4.657 mins elapsed.
## 2024-12-03 22:59:41.547574 : (bam10x : 1 of 1) CellStats : Number of Cells Pass Filter = 568 , 5.736 mins elapsed.
## 2024-12-03 22:59:41.552092 : (bam10x : 1 of 1) CellStats : Median Frags = 16887 , 5.736 mins elapsed.
## 2024-12-03 22:59:41.557904 : (bam10x : 1 of 1) CellStats : Median TSS Enrichment = 19.811 , 5.737 mins elapsed.
## 2024-12-03 22:59:42.741133 : (bam10x : 1 of 1) Adding Additional Feature Counts!, 5.756 mins elapsed.
## 2024-12-03 23:00:41.631099 : (bam10x : 1 of 1) Removing Fragments from Filtered Cells, 6.738 mins elapsed.
## 2024-12-03 23:00:41.638938 : (bam10x : 1 of 1) Creating Filtered Arrow File, 6.738 mins elapsed.
## 2024-12-03 23:01:05.535157 : (bam10x : 1 of 1) Finished Constructing Filtered Arrow File!, 7.136 mins elapsed.
## 2024-12-03 23:01:05.66431 : (bam10x : 1 of 1) Finished Creating Arrow File, 7.138 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-createArrows-3c35f9e82ed-Date-2024-12-03_Time-22-53-56.790142.log
```

Example 16 (r):
```r
addArchRGenome("hg38")
## Setting default genome to Hg38.

ArrowBam <- createArrowFiles(
  inputFiles = "./PBMC_BAM/atac_pbmc_500_nextgem_possorted_bam.bam",
  sampleNames = "bam10x",
  minTSS = 4, #Dont set this too high because you can always increase later
  minFrags = 1000, 
  addTileMat = FALSE,
  addGeneScoreMat = FALSE,
  bcTag = "CB",
  bamFlag = list(isMinusStrand = FALSE, isProperPair = TRUE, isDuplicate = FALSE)
)
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## Using GeneAnnotation set by addArchRGenome(Hg38)!
## ArchR logging to : ArchRLogs/ArchR-createArrows-3c35f9e82ed-Date-2024-12-03_Time-22-53-56.790142.log
## If there is an issue, please report to github with logFile!
## Cleaning Temporary Files
## subThreading Disabled since ArchRLocking is TRUE see `addArchRLocking`
## 2024-12-03 22:53:57.365419 : Batch Execution w/ safelapply!, 0 mins elapsed.
## (bam10x : 1 of 1) Determining Arrow Method to use!
## 2024-12-03 22:53:57.425019 : (bam10x : 1 of 1) Reading In Fragments from inputFiles (readMethod = bam), 0.001 mins elapsed.
## 2024-12-03 22:53:57.43465 : (bam10x : 1 of 1) Tabix Bam To Temporary File, 0.001 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:54:24.046554 : (bam10x : 1 of 1) Reading BamFile 8 Percent, 0.445 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:54:45.353068 : (bam10x : 1 of 1) Reading BamFile 17 Percent, 0.8 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:55:04.430925 : (bam10x : 1 of 1) Reading BamFile 25 Percent, 1.118 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:55:22.53187 : (bam10x : 1 of 1) Reading BamFile 33 Percent, 1.419 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:55:40.110187 : (bam10x : 1 of 1) Reading BamFile 42 Percent, 1.712 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:55:58.812456 : (bam10x : 1 of 1) Reading BamFile 50 Percent, 2.024 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:56:14.042159 : (bam10x : 1 of 1) Reading BamFile 58 Percent, 2.278 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:56:30.364622 : (bam10x : 1 of 1) Reading BamFile 67 Percent, 2.55 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:56:48.562311 : (bam10x : 1 of 1) Reading BamFile 75 Percent, 2.853 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:57:08.5803 : (bam10x : 1 of 1) Reading BamFile 83 Percent, 3.187 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:57:20.790855 : (bam10x : 1 of 1) Reading BamFile 92 Percent, 3.39 mins elapsed.
## Warning in sprintf("%s Reading BamFile %s Percent", prefix, round(100 * : one
## argument not used by format '%s Reading BamFile %s Percent'
## 2024-12-03 22:57:32.016427 : (bam10x : 1 of 1) Reading BamFile 100 Percent, 3.578 mins elapsed.
## 2024-12-03 22:57:32.942728 : (bam10x : 1 of 1) Successful creation of Temporary File, 3.593 mins elapsed.
## 2024-12-03 22:57:32.949099 : (bam10x : 1 of 1) Creating ArrowFile From Temporary File, 3.593 mins elapsed.
## 2024-12-03 22:58:36.770678 : (bam10x : 1 of 1) Successful creation of Arrow File, 4.657 mins elapsed.
## 2024-12-03 22:59:41.547574 : (bam10x : 1 of 1) CellStats : Number of Cells Pass Filter = 568 , 5.736 mins elapsed.
## 2024-12-03 22:59:41.552092 : (bam10x : 1 of 1) CellStats : Median Frags = 16887 , 5.736 mins elapsed.
## 2024-12-03 22:59:41.557904 : (bam10x : 1 of 1) CellStats : Median TSS Enrichment = 19.811 , 5.737 mins elapsed.
## 2024-12-03 22:59:42.741133 : (bam10x : 1 of 1) Adding Additional Feature Counts!, 5.756 mins elapsed.
## 2024-12-03 23:00:41.631099 : (bam10x : 1 of 1) Removing Fragments from Filtered Cells, 6.738 mins elapsed.
## 2024-12-03 23:00:41.638938 : (bam10x : 1 of 1) Creating Filtered Arrow File, 6.738 mins elapsed.
## 2024-12-03 23:01:05.535157 : (bam10x : 1 of 1) Finished Constructing Filtered Arrow File!, 7.136 mins elapsed.
## 2024-12-03 23:01:05.66431 : (bam10x : 1 of 1) Finished Creating Arrow File, 7.138 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-createArrows-3c35f9e82ed-Date-2024-12-03_Time-22-53-56.790142.log
```

Example 17 (unknown):
```unknown
ArrowBam
## [1] "bam10x.arrow"
```

Example 18 (r):
```r
ArrowBam
## [1] "bam10x.arrow"
```

Example 19 (r):
```r
ArrowBam
## [1] "bam10x.arrow"
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_per-cell-quality-control.html

**Contents:**
- 3.7 Per-cell Quality Control

Strict quality control (QC) of scATAC-seq data is essential to remove the contribution of low-quality cells. In ArchR, we consider three characteristics of data:

The first metric, unique nuclear fragments, is straightforward - cells with very few usable fragments will not provide enough data to make useful interpretations and should therefore be excluded.

The second metric, signal-to-background ratio, is calculated as the TSS enrichment score. Traditional bulk ATAC-seq analysis has used this TSS enrichment score as part of a standard workflow for determination of signal-to-background (for example, the ENCODE project). We and others have found the TSS enrichment to be representative across the majority of cell types tested in both bulk ATAC-seq and scATAC-seq. The idea behind the TSS enrichment score metric is that ATAC-seq data is universally enriched at gene TSS regions compared to other genomic regions, due to large protein complexes that bind to promoters. By looking at per-basepair accessibility centered at these TSS regions, we see a local enrichment relative to flanking regions (1900-2000 bp distal in both directions). The ratio between the peak of this enrichment (centered at the TSS) relative to these flanking regions represents the TSS enrichment score.

Traditionally, the per-base-pair accessibility is computed for each bulk ATAC-seq sample and then this profile is used to determine the TSS enrichment score. Performing this operation on a per-cell basis in scATAC-seq is relatively slow and computationally expensive. To accurately approximate the TSS enrichment score per single cell, we count the average accessibility within a 50-bp region centered at each single-base TSS position and divide this by the average accessibility of the TSS flanking positions (+/- 1900 - 2000 bp). This approximation was highly correlated (R > 0.99) with the original method and values were extremely close in magnitude.

The third metric, fragment size distribution, is generally less important but always good to manually inspect. Because of the patterned way that DNA wraps around nucleosomes, we expect to see a nucleosomal periodicity in the distribution of fragment sizes in our data. These hills and valleys appear because fragments must span 0, 1, 2, etc. nucleosomes (Tn5 cannot cut DNA that is tightly wrapped around a nucleosome.

By default in ArchR, pass-filter cells are identified as those cells having a TSS enrichment score greater than 4 and more than 1000 unique nuclear fragments. It is important to note that the actual numeric value of the TSS enrichment score depends on the set of TSSs used. The default values in ArchR were designed for human data and it may be important to change the default thresholds when running createArrowFiles().

Other quality metrics have been used for ATAC-seq data previously. In particular, the Fraction of Reads in Peaks (aka FRiP) was adopted from ChIP-seq analysis to serve as a signal-to-background measurement. The problem with using FRiP is that you must first define a peak set to use for calculating the fraction of reads within that peak set. This becomes problematic in quality control of single-cell ATAC-seq data because this means that you must define your peak set before clustering because you should filter out low quality cells before clustering. For this reason, FRiP is typically calculated per-cell based on a peak set identified from the merged set of all cells. This obscures cell type-specific peaks from lowly abundant cell types (less than 20%) and thus biases more abundant cell types to having better quality scores. This is certainly not desirable and also underlies the problems associated with using the cells x peaks matrix provided (for ex.) by cellranger which uses peaks called on the merged set of all cells.

To get around this without having to calculate TSS enrichment scores, other tools (SnapATAC v1) have used the Fraction of reads in Promoters (aka FIP) which does not require a pre-defined peak set. However, this metric does not provide as clear a stratification of high-quality cells from low-quality cells.

Creation of Arrow files will create a folder in the current working directory called “QualityControl” which will contain 2 plots associated with each of your samples. The first plot shows the log10(unique nuclear fragments) vs TSS enrichment score and indicates the thresholds used with dotted lines. The second shows the fragment size distribution.

For our tutorial data, we have three samples as shown below:

We are now ready to tidy up these Arrow files and then create an ArchRProject.

**Examples:**

Example 1 (unknown):
```unknown
createArrowFiles()
```

Example 2 (unknown):
```unknown
log10(unique nuclear fragments)
```

Example 3 (unknown):
```unknown
ArchRProject
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_creating-arrow-files.html

**Contents:**
- 3.6 Creating Arrow Files

For the remainder of this tutorial, we will use data from a downsampled dataset of hematopoietic cells from Granja* et al. Nature Biotechnology 2019. This includes data from bone marrow mononuclear cells (BMMC), peripheral blood mononuclear cells (PBMC), and CD34+ hematopoietic stem and progenitor cells from bone marrow (CD34 BMMC).

This data is downloaded as fragment files which contain the start and end genomic coordinates of all aligned sequenced fragments. Fragment files are one of the base file types of the 10x Genomics analytical platform (and other platforms) and can be easily created from any BAM file. See the 10x Genomics website for information on making your own fragment files for input to ArchR. Importantly, if you are creating your own fragment files, these files must be sorted on position and zipped/compressed using the bgzip utility. Despite having a .gz suffix, bgzipped files are different than gzipped files.

While ArchR can handle BAM files as input, fragment files are the most optimal. If using cellranger, you should not use the output of aggr in ArchR because this groups samples together, thus eliminating the ability of ArchR to parallelize across samples. If you are using non-10x Genomics data, you should be extra careful to make sure that your input files match what ArchR expects. For example, bio-rad data is often aligned using multi-species references and fragment files for ArchR can only have one species. Similarly, if your data is from single-end sequencing, you would need to create pseudo-fragments the span a single base-pair, though this is not something that we have tested or support.

Once we have our fragment files, we provide their paths as a character vector to createArrowFiles(). During creation, some basic metadata and matrices are added to each Arrow file including a “TileMatrix” containing insertion counts across genome-wide 500-bp bins (see addTileMatrix()) and a “GeneScoreMatrix” that stores predicted gene expression based on weighting insertion counts in tiles nearby a gene promoter (see addGeneScoreMatrix()).

The tutorial data can be downloaded using the getTutorialData() function. The tutorial data is approximately 0.5 GB in size. If you have already downloaded the tutorial in the current working directory, ArchR will bypass downloading.

If we inspect inputFiles, you’ll notice that it is simply a named vector of fragment files. This vector is automatically created for convenience by the getTutorialData() function but you will need to create it yourself for your own data like so:

As always, before starting a project we must set the ArchRGenome and default threads for parallelization. The tutorial data was aligned to the hg19 reference genome so we will use that. The number of threads used will depend on your system so you should adjust that accordingly.

Now we will create our Arrow Files which will take 10-15 minutes for the tutorial data. For each sample, this step will:

One important parameter in createArrowFiles() is the subThreading parameter. However, the subThreading parameter does not trump the ArchRLocking established with addArchRLocking() mentioned above. Instead, if ArchRLocking is set to FALSE, then you may enable subthreading by setting subThreading = TRUE.

We can inspect the ArrowFiles object to see that it is actually just a character vector of Arrow file paths.

**Examples:**

Example 1 (unknown):
```unknown
createArrowFiles()
```

Example 2 (unknown):
```unknown
addTileMatrix()
```

Example 3 (unknown):
```unknown
addGeneScoreMatrix()
```

Example 4 (unknown):
```unknown
getTutorialData()
```

Example 5 (unknown):
```unknown
library(ArchR)
library(parallel)
inputFiles <- getTutorialData("Hematopoiesis")
## Downloading files to HemeFragments...
## Downloading file scATAC_BMMC_R1.fragments.tsv.gz...
## Downloading file scATAC_CD34_BMMC_R1.fragments.tsv.gz...
## Downloading file scATAC_PBMC_R1.fragments.tsv.gz...
inputFiles
##                                       scATAC_BMMC_R1 
##      "HemeFragments/scATAC_BMMC_R1.fragments.tsv.gz" 
##                                  scATAC_CD34_BMMC_R1 
## "HemeFragments/scATAC_CD34_BMMC_R1.fragments.tsv.gz" 
##                                       scATAC_PBMC_R1 
##      "HemeFragments/scATAC_PBMC_R1.fragments.tsv.gz"
```

Example 6 (r):
```r
library(ArchR)
library(parallel)
inputFiles <- getTutorialData("Hematopoiesis")
## Downloading files to HemeFragments...
## Downloading file scATAC_BMMC_R1.fragments.tsv.gz...
## Downloading file scATAC_CD34_BMMC_R1.fragments.tsv.gz...
## Downloading file scATAC_PBMC_R1.fragments.tsv.gz...
inputFiles
##                                       scATAC_BMMC_R1 
##      "HemeFragments/scATAC_BMMC_R1.fragments.tsv.gz" 
##                                  scATAC_CD34_BMMC_R1 
## "HemeFragments/scATAC_CD34_BMMC_R1.fragments.tsv.gz" 
##                                       scATAC_PBMC_R1 
##      "HemeFragments/scATAC_PBMC_R1.fragments.tsv.gz"
```

Example 7 (r):
```r
library(ArchR)
library(parallel)
inputFiles <- getTutorialData("Hematopoiesis")
## Downloading files to HemeFragments...
## Downloading file scATAC_BMMC_R1.fragments.tsv.gz...
## Downloading file scATAC_CD34_BMMC_R1.fragments.tsv.gz...
## Downloading file scATAC_PBMC_R1.fragments.tsv.gz...
inputFiles
##                                       scATAC_BMMC_R1 
##      "HemeFragments/scATAC_BMMC_R1.fragments.tsv.gz" 
##                                  scATAC_CD34_BMMC_R1 
## "HemeFragments/scATAC_CD34_BMMC_R1.fragments.tsv.gz" 
##                                       scATAC_PBMC_R1 
##      "HemeFragments/scATAC_PBMC_R1.fragments.tsv.gz"
```

Example 8 (unknown):
```unknown
getTutorialData()
```

Example 9 (unknown):
```unknown
inputFiles_example <- c("/path/to/fragFile1.tsv.gz", "/path/to/fragFile2.tsv.gz")
names(inputFiles_example) <- c("Sample1","Sample2")
```

Example 10 (r):
```r
inputFiles_example <- c("/path/to/fragFile1.tsv.gz", "/path/to/fragFile2.tsv.gz")
names(inputFiles_example) <- c("Sample1","Sample2")
```

Example 11 (r):
```r
inputFiles_example <- c("/path/to/fragFile1.tsv.gz", "/path/to/fragFile2.tsv.gz")
names(inputFiles_example) <- c("Sample1","Sample2")
```

Example 12 (unknown):
```unknown
ArchRGenome
```

Example 13 (unknown):
```unknown
addArchRGenome("hg19")
## Setting default genome to Hg19.
addArchRThreads(threads = 16) 
## Setting default number of Parallel threads to 16.
```

Example 14 (r):
```r
addArchRGenome("hg19")
## Setting default genome to Hg19.
addArchRThreads(threads = 16) 
## Setting default number of Parallel threads to 16.
```

Example 15 (r):
```r
addArchRGenome("hg19")
## Setting default genome to Hg19.
addArchRThreads(threads = 16) 
## Setting default number of Parallel threads to 16.
```

Example 16 (unknown):
```unknown
geneAnnotation
```

Example 17 (unknown):
```unknown
addArchRGenome()
```

Example 18 (unknown):
```unknown
ArrowFiles <- createArrowFiles(
  inputFiles = inputFiles,
  sampleNames = names(inputFiles),
  minTSS = 4, #Dont set this too high because you can always increase later
  minFrags = 1000, 
  addTileMat = TRUE,
  addGeneScoreMat = TRUE
)
## Using GeneAnnotation set by addArchRGenome(Hg19)!
## Using GeneAnnotation set by addArchRGenome(Hg19)!
## ArchR logging to : ArchRLogs/ArchR-createArrows-3c354112e256-Date-2024-12-03_Time-22-34-27.114667.log
## If there is an issue, please report to github with logFile!
## Cleaning Temporary Files
## subThreading Disabled since ArchRLocking is TRUE see `addArchRLocking`
## 2024-12-03 22:34:27.795516 : Batch Execution w/ safelapply!, 0 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-createArrows-3c354112e256-Date-2024-12-03_Time-22-34-27.114667.log
```

Example 19 (r):
```r
ArrowFiles <- createArrowFiles(
  inputFiles = inputFiles,
  sampleNames = names(inputFiles),
  minTSS = 4, #Dont set this too high because you can always increase later
  minFrags = 1000, 
  addTileMat = TRUE,
  addGeneScoreMat = TRUE
)
## Using GeneAnnotation set by addArchRGenome(Hg19)!
## Using GeneAnnotation set by addArchRGenome(Hg19)!
## ArchR logging to : ArchRLogs/ArchR-createArrows-3c354112e256-Date-2024-12-03_Time-22-34-27.114667.log
## If there is an issue, please report to github with logFile!
## Cleaning Temporary Files
## subThreading Disabled since ArchRLocking is TRUE see `addArchRLocking`
## 2024-12-03 22:34:27.795516 : Batch Execution w/ safelapply!, 0 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-createArrows-3c354112e256-Date-2024-12-03_Time-22-34-27.114667.log
```

Example 20 (r):
```r
ArrowFiles <- createArrowFiles(
  inputFiles = inputFiles,
  sampleNames = names(inputFiles),
  minTSS = 4, #Dont set this too high because you can always increase later
  minFrags = 1000, 
  addTileMat = TRUE,
  addGeneScoreMat = TRUE
)
## Using GeneAnnotation set by addArchRGenome(Hg19)!
## Using GeneAnnotation set by addArchRGenome(Hg19)!
## ArchR logging to : ArchRLogs/ArchR-createArrows-3c354112e256-Date-2024-12-03_Time-22-34-27.114667.log
## If there is an issue, please report to github with logFile!
## Cleaning Temporary Files
## subThreading Disabled since ArchRLocking is TRUE see `addArchRLocking`
## 2024-12-03 22:34:27.795516 : Batch Execution w/ safelapply!, 0 mins elapsed.
## ArchR logging successful to : ArchRLogs/ArchR-createArrows-3c354112e256-Date-2024-12-03_Time-22-34-27.114667.log
```

Example 21 (unknown):
```unknown
createArrowFiles()
```

Example 22 (unknown):
```unknown
subThreading
```

Example 23 (unknown):
```unknown
subThreading
```

Example 24 (unknown):
```unknown
ArchRLocking
```

Example 25 (unknown):
```unknown
addArchRLocking()
```

Example 26 (unknown):
```unknown
ArchRLocking
```

Example 27 (unknown):
```unknown
subThreading = TRUE
```

Example 28 (unknown):
```unknown
ArrowFiles
## [1] "scATAC_BMMC_R1.arrow"      "scATAC_CD34_BMMC_R1.arrow"
## [3] "scATAC_PBMC_R1.arrow"
```

Example 29 (r):
```r
ArrowFiles
## [1] "scATAC_BMMC_R1.arrow"      "scATAC_CD34_BMMC_R1.arrow"
## [3] "scATAC_PBMC_R1.arrow"
```

Example 30 (r):
```r
ArrowFiles
## [1] "scATAC_BMMC_R1.arrow"      "scATAC_CD34_BMMC_R1.arrow"
## [3] "scATAC_PBMC_R1.arrow"
```

---

## Reformat Fragment Files to be Tabix and Chr Sorted

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_reformatFragmentFiles.html

**Contents:**
- Reformat Fragment Files to be Tabix and Chr Sorted
- Arguments
- Examples

This function provides help in reformatting Fragment Files for reading in createArrowFiles. It will handle weird anomalies found that cause errors in reading tabix bgzip'd fragment files.

A character vector the paths to fragment files to be reformatted

A boolean value that determines whether seqnames should be checked to contain "chr". IF set to TRUE, any seqnames that do not contain "chr" will be removed from the fragment files.

**Examples:**

Example 1 (unknown):
```unknown
reformatFragmentFiles.Rd
```

Example 2 (unknown):
```unknown
reformatFragmentFiles(
  fragmentFiles = NULL,
  checkChrPrefix = getArchRChrPrefix()
)
```

Example 3 (r):
```r
reformatFragmentFiles(
  fragmentFiles = NULL,
  checkChrPrefix = getArchRChrPrefix()
)
```

Example 4 (r):
```r
reformatFragmentFiles(
  fragmentFiles = NULL,
  checkChrPrefix = getArchRChrPrefix()
)
```

Example 5 (unknown):
```unknown
# Get Test Fragments
fragments <- getTestFragments()

# Get Peak Annotations
fragments2 <- reformatFragmentFiles(fragments)
```

Example 6 (r):
```r
# Get Test Fragments
fragments <- getTestFragments()

# Get Peak Annotations
fragments2 <- reformatFragmentFiles(fragments)
```

Example 7 (r):
```r
# Get Test Fragments
fragments <- getTestFragments()

# Get Peak Annotations
fragments2 <- reformatFragmentFiles(fragments)
```

---
