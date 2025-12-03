# Archr-Local - Getting Started

**Pages:** 16

---

## 

**URL:** http://127.0.0.1:9000/archr_scrape/main/index.html

**Contents:**
- Installation of ArchR
  - Known trouble spots for installation
- The ArchR Workflow
  - Previous versions of ArchR documentation
- How to cite ArchR?
- Issues using ArchR?

ArchR is a full-featured R package for processing and analyzing single-cell ATAC-seq data. ArchR provides the most extensive suite of scATAC-seq analysis tools of any software available. Additionally, ArchR excels in both speed and resource usage, making it possible to analyze 1 million cells in 8 hours on a MacBook Pro laptop.

To get started, we recommend running through the brief ArchR tutorial. For a detailed description of all of the features of ArchR applied to a test dataset of hematopoietic cells, please see the searchable full manual. If you havent already done so, we also recommend reading the publication to get a better idea of what ArchR can do.

ArchR is designed to be run on Unix-based operating systems such as macOS and linux. ArchR is NOT supported on Windows or other operating systems.

ArchR installation currently requires devtools and BiocManager for installation of GitHub and Bioconductor packages. We highly encourage all users to utilize the renv environment and R version that have been confirmed to be functional with each stable release. This ensures that there are no incompatibilities between package dependencies. See this page of the full manual for full instructions.

If you do not wish to use the provided stable environment, then you would follow the below commands to install ArchR and its various dependencies:

First, install devtools (for installing GitHub packages) if it isn’t already installed:

Then, install BiocManager (for installing bioconductor packages) if it isn’t already installed:

Lastly, install all of the ArchR dependencies that arent installed by default:

If any of these steps fails, you should identify the offending package and troubleshoot that individual installation before proceeding. The one exception is Cairo (see below) which is installed by the ArchR::installExtraPackages() function. Cairo is not required but is highly recommended.

It is also highly recommended that you install MACS2, which requires python, and have the macs2 executable in your PATH variable. This will allow ArchR to call peaks using MACS2.

If you are installing on macOS 1. You will need a current version of GNU Fortran (gfortran). You can download and install the .dmg file from the gfortran github page. 2. You will need a current version of XQuartz. You can download and install the .dmg file from the XQuartz project page.

Cairo graphics library ArchR uses Cairo to rasterize plots. Cairo can be tricky to install depending on your system and we have had multiple reports of installation issues related to Cairo. We have removed the dependency on Cairo and ArchR will run fine without it but output plots will be vectorized and difficult to edit due to the presence of thousands of individual dots for the cells.

General problems encountered 1. Some of the dependencies in ArchR require the GNU Scientific Library (GSL), for example the DirichletMultinomial package. Instructions for installing GSL are shown in this issue.

If you have installed R through Conda, we have had reports of compile errors when installing ArchR that can be fixed by running Sys.setenv(CONDA_BUILD_SYSROOT="/") prior to executing the devtools::install_github() command as outlined in this post.

If you are using a version of ArchR other than the one shown at the top of this page, you can access previous versions of the ArchR documentation at the links below. Note that these snapshots only began in earnest as of ArchR version 1.0.3.

ArchR is published in Nature Genetics! You can find the publication here.

Granja JM, Corces MR et al., ArchR is a scalable software package for integrative single-cell chromatin accessibility analysis. Nature Genetics (2021)

Download an RIS-format citation file here.

Looking for scripts related to the publication? Check out the GitHub page for the publication.

If you have questions about ArchR usage, please refer to the the searchable full user’s manual, the FAQ section, and the publication. If you think the documentation on this website or in the function annotations is unclear, please post to the Github Discussions forum with the Q&A form. If there is a feature that you think is missing from ArchR and you have already searched the user’s manual, post to the Github Discussions forum with the Ideas form. If none of these options help, send us an email. We will do our best to respond to questions that are not otherwise answered in the documentation.

**Examples:**

Example 1 (unknown):
```unknown
BiocManager
```

Example 2 (unknown):
```unknown
if (!requireNamespace("devtools", quietly = TRUE)) install.packages("devtools")
```

Example 3 (unknown):
```unknown
if (!requireNamespace("devtools", quietly = TRUE)) install.packages("devtools")
```

Example 4 (unknown):
```unknown
if (!requireNamespace("BiocManager", quietly = TRUE)) install.packages("BiocManager")
```

Example 5 (unknown):
```unknown
if (!requireNamespace("BiocManager", quietly = TRUE)) install.packages("BiocManager")
```

Example 6 (unknown):
```unknown
devtools::install_github("GreenleafLab/ArchR", ref="master", repos = BiocManager::repositories())
```

Example 7 (unknown):
```unknown
devtools::install_github("GreenleafLab/ArchR", ref="master", repos = BiocManager::repositories())
```

Example 8 (unknown):
```unknown
library(ArchR)
ArchR::installExtraPackages()
```

Example 9 (unknown):
```unknown
library(ArchR)
ArchR::installExtraPackages()
```

Example 10 (unknown):
```unknown
ArchR::installExtraPackages()
```

Example 11 (unknown):
```unknown
DirichletMultinomial
```

Example 12 (unknown):
```unknown
Sys.setenv(CONDA_BUILD_SYSROOT="/")
```

Example 13 (unknown):
```unknown
devtools::install_github()
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_getting-set-up.html

**Contents:**
- 3.5 Getting Set Up
  - 3.5.1 Creating a Custom ArchRGenome
  - 3.5.2 Using Non-standard Genomes in ArchR

The first thing we do is change to our desired our working directory, set the number of threads we would like to use, and load our gene and genome annotations. Depending on the configuration of your local environment, you may need to modify the number of threads used below in addArchRThreads(). By default ArchR uses half of the total number of threads available but you can adjust this manually as you see fit. As a reminder, ArchR is not supported on Windows.

For the purposes of this tutorial, we are assuming that you followed the instructions in the chapter on handling ArchR’s dependencies using renv and that you have set up a working directory for running this tutorial.

First, we load the ArchR library. If this fails, you have not properly installed ArchR and should revisit the installation instructions. We will also set our seed for randomized opperations for consistency. You can set your seed to whatever you would like (here we use 1), but we encourage you to be consistent and always set the same seed.

Next, we either enable or disable file locking for HDF5 files. File locking allows for processes to take advantage of subthreading but may not work on certain network-based file systems, such as network-based lustre file systems, that are often present on high-performance computing clusters. This has caused a lot of problems for specific users, in the past (perhaps best summarized here). Thus, it is extremely important to consistently enable or disable file locking based on your particular computational environment. Enabling file locking will prevent subthreading, disabling file locking will permit it. Regardless, whatever you chose for file locking is controlled by environment variables and only persists during the current R session so you should include a call to addArchRFileLocking() in the beginning of each new R session (just like set.seed() or addArchRThreads() etc.). The filesystem used to generate this tutorial works best with locking = TRUE so that is what we set below but you should use whatever you think is best for your system. If you have trouble with Arrow File generation on the tutorial data or with various HDF5 file accessibility errors, try setting locking = TRUE at the beginning of your project (before Arrow File generation).

Next, we set the default number of threads for ArchR functions. This is something you will have to do during each new R session. We recommend setting threads to 1/2 to 3/4 of the total available cores. The memory usage in ArchR will often scale with the number of threads used so allowing ArchR to use more threads will also lead to higher memory usage.

Then, we set the genome to be used for gene and genome annotations. As above, this is something you will have to do during each new R session. Of course, this genome version must match the genome version that was used for alignment. For the data used in this tutorial, we will use the hg19 reference genome but ArchR natively supports additional genome annotations and custome genome annotations as outlined in the next section.

ArchR requires gene and genome annotations to do things such as calculate TSS enrichment scores, nucleotide content, and gene activity scores. Because our tutorial dataset uses scATAC-seq data that has already been aligned to the hg19 reference genome, we have set “hg19” as the default genome in the previous section. However, ArchR supports “hg19”, “hg38”, “mm9”, and “mm10” natively and you can create your own genome and gene annotations using the createGeneAnnotation() and createGenomeAnnotation() functions.

Providing this information to ArchR is streamlined through the addArchRGenome() function. This function tells ArchR that, for all analyses in the current session, it should use the genomeAnnotation and geneAnnotation associated with the defined ArchRGenome. Each of the natively supported genomes are composed of a BSgenome object that defines the genomic coordinates and sequence of each chromosome, a GRanges object containing a set of blacklisted regions, a TxDb object that defines the positions and structures of all genes, and an OrgDb object that provides a central gene identifier and contains mappings between this identifier and other kinds of identifiers.

Below are examples of how to load gene and genome annotations for the natively supported genomes as well as information on their BSgenome and blacklist components.

The precompiled version of the hg19 genome in ArchR uses BSgenome.Hsapiens.UCSC.hg19, TxDb.Hsapiens.UCSC.hg19.knownGene, org.Hs.eg.db, and a blacklist that was merged using ArchR::mergeGR() from the hg19 v2 blacklist regions and from mitochondrial regions that show high mappability to the hg19 nuclear genome from Caleb Lareau and Jason Buenrostro. To set a global genome default to the precompiled hg19 genome:

The precompiled version of the hg38 genome in ArchR uses BSgenome.Hsapiens.UCSC.hg38, TxDb.Hsapiens.UCSC.hg38.knownGene, org.Hs.eg.db, and a blacklist that was merged using ArchR::mergeGR() from the hg38 v2 blacklist regions and from mitochondrial regions that show high mappability to the hg38 nuclear genome from Caleb Lareau and Jason Buenrostro. To set a global genome default to the precompiled hg38 genome:

The precompiled version of the mm9 genome in ArchR uses BSgenome.Mmusculus.UCSC.mm9, TxDb.Mmusculus.UCSC.mm9.knownGene, org.Mm.eg.db, and a blacklist that was merged using ArchR::mergeGR() from the mm9 v1 blacklist regions from Anshul Kundaje and from mitochondrial regions that show high mappability to the mm9 nuclear genome from Caleb Lareau and Jason Buenrostro. To set a global genome default to the precompiled mm9 genome:

The precompiled version of the mm10 genome in ArchR uses BSgenome.Mmusculus.UCSC.mm10, TxDb.Mmusculus.UCSC.mm10.knownGene, org.Mm.eg.db, and a blacklist that was merged using ArchR::mergeGR() from the mm10 v2 blacklist regions and from mitochondrial regions that show high mappability to the mm10 nuclear genome from Caleb Lareau and Jason Buenrostro. To set a global genome default to the precompiled mm10 genome:

As described above, an ArchRGenome consists of a genome annotation and a gene annotation. If you create your own genome and gene annotations, then you would pass these directly to createArrowFiles() using the genomeAnnotation and geneAnnotation parameters, rather than calling addArchRGenome().

To create a custom genome annotation, we use createGenomeAnnotation(). To do this, you will need the following information:

For example, if we wanted to create a custom genome annotation from Drosophila melanogaster, we would first identify and install and load the relevant BSgenome object.

Then we create a genome annotation from this BSgenome object.

Examining this object shows the constituent parts of an ArchR genome annotation.

To create a custom gene annotation, we use createGeneAnnotation(). To do this, you will need the following information:

Continuing with our example from Drosophila melanogaster, we first install and load the relevant TxDb and OrgDb objects.

Then we create the gene annotation object.

Examining this object shows the constituent parts of an ArchR gene annotation.

In some cases, information contained within the OrgDb object and the TxDb object might not match as expected. ArchR will attempt to default to an annotation style / keytype of “ENTREZID” or “ENSEMBL” to map between gene names within the TxDb object and various gene identifiers within the OrgDb object. For some organisms, (for ex. arabidopsis), you may need to specify a particular annotation style to the annoStyle parameter of createGeneAnnotation() to tell ArchR what the keytype is of the gene names contained within your TxDb object.

Alternatively, if you dont have a TxDb and OrgDb object, you can create a geneAnnotation object from the following information :

In general, we cannot provide much support for non-standard genomes. However, some ArchR users have created a repository to hold custom genome annotations for some popular model organisms. We encourage you to check out and contribute to that user-developed custom genomes repository. If you are looking for information on how to forge your own custom gene annotation, you should read through previous issue posts for inspiration. For species with lots of small scaffolds, please make sure to remove genes within 2 kb of scaffold ends from the gene annotation, remove unassembled scaffolds from the genome annotation, and remove any scaffolds that lack genes as these will interfere with downstream analyses. When creating a custom genome for use with ArchR, it is imperative that all of the provided information matches. More explicitly, the chromosomes/seqnames present in your genomeAnnotation must match those present in your geneAnnotation and both must match the genome used for alignment. If you have contigs with no mapped reads, these may cause problems for ArchR and you should remove them entirely from your data and annotations.

ArchR implements some checks to prevent you from doing things that we consider “out of the norm”. One of these checks forces the seqnames of your genome annotation to start with “chr”. This is true in most applications but there are some genomes (for example Maize) which do not use “chr” as a prefix for the different chromosomes. To perform any ArchR analyses on such a genome, you have to tell ArchR to ignore the chromosome prefixes. To do this, you must run addArchRChrPrefix(chrPrefix = FALSE) prior to creating your Arrow files. This will turn off the requirement for “chr” prefixes on seqnames globally in the current R session. Please keep in mind ArchR converts chromosome/seqnames to character by default. Thus, if your seqnames are just integers, you will need to supply them as characters i.e. useSeqnames = c("1", "2", "3") instead of useSeqnames = c(1, 2, 3). You can always check if chromosome prefixes are required in the current R session using getArchRChrPrefix().

**Examples:**

Example 1 (unknown):
```unknown
addArchRThreads()
```

Example 2 (unknown):
```unknown
library(ArchR)
set.seed(1)
```

Example 3 (r):
```r
library(ArchR)
set.seed(1)
```

Example 4 (r):
```r
library(ArchR)
set.seed(1)
```

Example 5 (unknown):
```unknown
addArchRFileLocking()
```

Example 6 (unknown):
```unknown
addArchRThreads()
```

Example 7 (unknown):
```unknown
locking = TRUE
```

Example 8 (unknown):
```unknown
locking = TRUE
```

Example 9 (unknown):
```unknown
addArchRLocking(locking = TRUE)
## Setting ArchRLocking to TRUE.
```

Example 10 (r):
```r
addArchRLocking(locking = TRUE)
## Setting ArchRLocking to TRUE.
```

Example 11 (r):
```r
addArchRLocking(locking = TRUE)
## Setting ArchRLocking to TRUE.
```

Example 12 (unknown):
```unknown
addArchRThreads(threads = 1) 
## Setting default number of Parallel threads to 1.
```

Example 13 (r):
```r
addArchRThreads(threads = 1) 
## Setting default number of Parallel threads to 1.
```

Example 14 (r):
```r
addArchRThreads(threads = 1) 
## Setting default number of Parallel threads to 1.
```

Example 15 (unknown):
```unknown
addArchRGenome("hg19")
## Setting default genome to Hg19.
```

Example 16 (r):
```r
addArchRGenome("hg19")
## Setting default genome to Hg19.
```

Example 17 (r):
```r
addArchRGenome("hg19")
## Setting default genome to Hg19.
```

Example 18 (unknown):
```unknown
createGeneAnnotation()
```

Example 19 (unknown):
```unknown
createGenomeAnnotation()
```

Example 20 (unknown):
```unknown
addArchRGenome()
```

Example 21 (unknown):
```unknown
genomeAnnotation
```

Example 22 (unknown):
```unknown
geneAnnotation
```

Example 23 (unknown):
```unknown
ArchRGenome
```

Example 24 (unknown):
```unknown
BSgenome.Hsapiens.UCSC.hg19
```

Example 25 (unknown):
```unknown
TxDb.Hsapiens.UCSC.hg19.knownGene
```

Example 26 (unknown):
```unknown
org.Hs.eg.db
```

Example 27 (unknown):
```unknown
ArchR::mergeGR()
```

Example 28 (unknown):
```unknown
addArchRGenome("hg19")
```

Example 29 (r):
```r
addArchRGenome("hg19")
```

Example 30 (r):
```r
addArchRGenome("hg19")
```

Example 31 (unknown):
```unknown
BSgenome.Hsapiens.UCSC.hg38
```

Example 32 (unknown):
```unknown
TxDb.Hsapiens.UCSC.hg38.knownGene
```

Example 33 (unknown):
```unknown
org.Hs.eg.db
```

Example 34 (unknown):
```unknown
ArchR::mergeGR()
```

Example 35 (unknown):
```unknown
addArchRGenome("hg38")
```

Example 36 (r):
```r
addArchRGenome("hg38")
```

Example 37 (r):
```r
addArchRGenome("hg38")
```

Example 38 (unknown):
```unknown
BSgenome.Mmusculus.UCSC.mm9
```

Example 39 (unknown):
```unknown
TxDb.Mmusculus.UCSC.mm9.knownGene
```

Example 40 (unknown):
```unknown
org.Mm.eg.db
```

Example 41 (unknown):
```unknown
ArchR::mergeGR()
```

Example 42 (unknown):
```unknown
addArchRGenome("mm9")
```

Example 43 (r):
```r
addArchRGenome("mm9")
```

Example 44 (r):
```r
addArchRGenome("mm9")
```

Example 45 (unknown):
```unknown
BSgenome.Mmusculus.UCSC.mm10
```

Example 46 (unknown):
```unknown
TxDb.Mmusculus.UCSC.mm10.knownGene
```

Example 47 (unknown):
```unknown
org.Mm.eg.db
```

Example 48 (unknown):
```unknown
ArchR::mergeGR()
```

Example 49 (unknown):
```unknown
addArchRGenome("mm10")
```

Example 50 (r):
```r
addArchRGenome("mm10")
```

Example 51 (r):
```r
addArchRGenome("mm10")
```

Example 52 (unknown):
```unknown
ArchRGenome
```

Example 53 (unknown):
```unknown
ArchRGenome
```

Example 54 (unknown):
```unknown
createArrowFiles()
```

Example 55 (unknown):
```unknown
genomeAnnotation
```

Example 56 (unknown):
```unknown
geneAnnotation
```

Example 57 (unknown):
```unknown
addArchRGenome()
```

Example 58 (unknown):
```unknown
createGenomeAnnotation()
```

Example 59 (unknown):
```unknown
BSgenome.Hsapiens.UCSC.hg38
```

Example 60 (python):
```python
if (!requireNamespace("BSgenome.Dmelanogaster.UCSC.dm6", quietly = TRUE)){
  BiocManager::install("BSgenome.Dmelanogaster.UCSC.dm6", update = FALSE)
}
library(BSgenome.Dmelanogaster.UCSC.dm6)
## Loading required package: BSgenome
## Loading required package: Biostrings
## Loading required package: XVector
## 
## Attaching package: 'XVector'
## The following object is masked from 'package:plyr':
## 
##     compact
## 
## Attaching package: 'Biostrings'
## The following object is masked from 'package:grid':
## 
##     pattern
## The following object is masked from 'package:base':
## 
##     strsplit
## Loading required package: BiocIO
## Loading required package: rtracklayer
## 
## Attaching package: 'rtracklayer'
## The following object is masked from 'package:BiocIO':
## 
##     FileForFormat
```

Example 61 (r):
```r
if (!requireNamespace("BSgenome.Dmelanogaster.UCSC.dm6", quietly = TRUE)){
  BiocManager::install("BSgenome.Dmelanogaster.UCSC.dm6", update = FALSE)
}
library(BSgenome.Dmelanogaster.UCSC.dm6)
## Loading required package: BSgenome
## Loading required package: Biostrings
## Loading required package: XVector
## 
## Attaching package: 'XVector'
## The following object is masked from 'package:plyr':
## 
##     compact
## 
## Attaching package: 'Biostrings'
## The following object is masked from 'package:grid':
## 
##     pattern
## The following object is masked from 'package:base':
## 
##     strsplit
## Loading required package: BiocIO
## Loading required package: rtracklayer
## 
## Attaching package: 'rtracklayer'
## The following object is masked from 'package:BiocIO':
## 
##     FileForFormat
```

Example 62 (r):
```r
if (!requireNamespace("BSgenome.Dmelanogaster.UCSC.dm6", quietly = TRUE)){
  BiocManager::install("BSgenome.Dmelanogaster.UCSC.dm6", update = FALSE)
}
library(BSgenome.Dmelanogaster.UCSC.dm6)
## Loading required package: BSgenome
## Loading required package: Biostrings
## Loading required package: XVector
## 
## Attaching package: 'XVector'
## The following object is masked from 'package:plyr':
## 
##     compact
## 
## Attaching package: 'Biostrings'
## The following object is masked from 'package:grid':
## 
##     pattern
## The following object is masked from 'package:base':
## 
##     strsplit
## Loading required package: BiocIO
## Loading required package: rtracklayer
## 
## Attaching package: 'rtracklayer'
## The following object is masked from 'package:BiocIO':
## 
##     FileForFormat
```

Example 63 (unknown):
```unknown
genomeAnnotation <- createGenomeAnnotation(genome = BSgenome.Dmelanogaster.UCSC.dm6)
## Getting genome..
## Attempting to infer chromSizes..
## Attempting to infer blacklist..
## Blacklist not downloaded! Continuing without, be careful for downstream biases..
```

Example 64 (r):
```r
genomeAnnotation <- createGenomeAnnotation(genome = BSgenome.Dmelanogaster.UCSC.dm6)
## Getting genome..
## Attempting to infer chromSizes..
## Attempting to infer blacklist..
## Blacklist not downloaded! Continuing without, be careful for downstream biases..
```

Example 65 (r):
```r
genomeAnnotation <- createGenomeAnnotation(genome = BSgenome.Dmelanogaster.UCSC.dm6)
## Getting genome..
## Attempting to infer chromSizes..
## Attempting to infer blacklist..
## Blacklist not downloaded! Continuing without, be careful for downstream biases..
```

Example 66 (unknown):
```unknown
genomeAnnotation
## List of length 3
## names(3): genome chromSizes blacklist
```

Example 67 (r):
```r
genomeAnnotation
## List of length 3
## names(3): genome chromSizes blacklist
```

Example 68 (r):
```r
genomeAnnotation
## List of length 3
## names(3): genome chromSizes blacklist
```

Example 69 (unknown):
```unknown
createGeneAnnotation()
```

Example 70 (unknown):
```unknown
if (!requireNamespace("TxDb.Dmelanogaster.UCSC.dm6.ensGene", quietly = TRUE)){
  BiocManager::install("TxDb.Dmelanogaster.UCSC.dm6.ensGene", update = FALSE)
}
if (!requireNamespace("org.Dm.eg.db", quietly = TRUE)){
  BiocManager::install("org.Dm.eg.db", update = FALSE)
}
## 
library(TxDb.Dmelanogaster.UCSC.dm6.ensGene)
## Loading required package: GenomicFeatures
## Loading required package: AnnotationDbi
library(org.Dm.eg.db)
```

Example 71 (r):
```r
if (!requireNamespace("TxDb.Dmelanogaster.UCSC.dm6.ensGene", quietly = TRUE)){
  BiocManager::install("TxDb.Dmelanogaster.UCSC.dm6.ensGene", update = FALSE)
}
if (!requireNamespace("org.Dm.eg.db", quietly = TRUE)){
  BiocManager::install("org.Dm.eg.db", update = FALSE)
}
## 
library(TxDb.Dmelanogaster.UCSC.dm6.ensGene)
## Loading required package: GenomicFeatures
## Loading required package: AnnotationDbi
library(org.Dm.eg.db)
```

Example 72 (r):
```r
if (!requireNamespace("TxDb.Dmelanogaster.UCSC.dm6.ensGene", quietly = TRUE)){
  BiocManager::install("TxDb.Dmelanogaster.UCSC.dm6.ensGene", update = FALSE)
}
if (!requireNamespace("org.Dm.eg.db", quietly = TRUE)){
  BiocManager::install("org.Dm.eg.db", update = FALSE)
}
## 
library(TxDb.Dmelanogaster.UCSC.dm6.ensGene)
## Loading required package: GenomicFeatures
## Loading required package: AnnotationDbi
library(org.Dm.eg.db)
```

Example 73 (unknown):
```unknown
geneAnnotation <- createGeneAnnotation(TxDb = TxDb.Dmelanogaster.UCSC.dm6.ensGene, OrgDb = org.Dm.eg.db)
## Getting Genes..
##   1 gene was dropped because it has exons located on both strands of the
##   same reference sequence or on more than one reference sequence, so
##   cannot be represented by a single genomic range.
##   Use 'single.strand.genes.only=FALSE' to get all the genes in a
##   GRangesList object, or use suppressMessages() to suppress this message.
## Determined Annotation Style = ENSEMBL
## Getting Exons..
## Getting TSS..
```

Example 74 (r):
```r
geneAnnotation <- createGeneAnnotation(TxDb = TxDb.Dmelanogaster.UCSC.dm6.ensGene, OrgDb = org.Dm.eg.db)
## Getting Genes..
##   1 gene was dropped because it has exons located on both strands of the
##   same reference sequence or on more than one reference sequence, so
##   cannot be represented by a single genomic range.
##   Use 'single.strand.genes.only=FALSE' to get all the genes in a
##   GRangesList object, or use suppressMessages() to suppress this message.
## Determined Annotation Style = ENSEMBL
## Getting Exons..
## Getting TSS..
```

Example 75 (r):
```r
geneAnnotation <- createGeneAnnotation(TxDb = TxDb.Dmelanogaster.UCSC.dm6.ensGene, OrgDb = org.Dm.eg.db)
## Getting Genes..
##   1 gene was dropped because it has exons located on both strands of the
##   same reference sequence or on more than one reference sequence, so
##   cannot be represented by a single genomic range.
##   Use 'single.strand.genes.only=FALSE' to get all the genes in a
##   GRangesList object, or use suppressMessages() to suppress this message.
## Determined Annotation Style = ENSEMBL
## Getting Exons..
## Getting TSS..
```

Example 76 (unknown):
```unknown
geneAnnotation
## List of length 3
## names(3): genes exons TSS
```

Example 77 (r):
```r
geneAnnotation
## List of length 3
## names(3): genes exons TSS
```

Example 78 (r):
```r
geneAnnotation
## List of length 3
## names(3): genes exons TSS
```

Example 79 (unknown):
```unknown
createGeneAnnotation()
```

Example 80 (unknown):
```unknown
geneAnnotation
```

Example 81 (unknown):
```unknown
geneAnnotation <- createGeneAnnotation(
  TSS = geneAnnotation$TSS, 
  exons = geneAnnotation$exons, 
  genes = geneAnnotation$genes
)
```

Example 82 (r):
```r
geneAnnotation <- createGeneAnnotation(
  TSS = geneAnnotation$TSS, 
  exons = geneAnnotation$exons, 
  genes = geneAnnotation$genes
)
```

Example 83 (r):
```r
geneAnnotation <- createGeneAnnotation(
  TSS = geneAnnotation$TSS, 
  exons = geneAnnotation$exons, 
  genes = geneAnnotation$genes
)
```

Example 84 (unknown):
```unknown
genomeAnnotation
```

Example 85 (unknown):
```unknown
geneAnnotation
```

Example 86 (unknown):
```unknown
addArchRChrPrefix(chrPrefix = FALSE)
```

Example 87 (unknown):
```unknown
useSeqnames = c("1", "2", "3")
```

Example 88 (unknown):
```unknown
useSeqnames = c(1, 2, 3)
```

Example 89 (unknown):
```unknown
getArchRChrPrefix()
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_using-docker-for-pre-compiled-environment-setup.html

**Contents:**
- 2.3 Using Docker for pre-compiled environment setup

Some users may choose to use pre-compiled containers to run ArchR instead. Containers allow for the creation of pre-compiled environments that already have all of the necessary dependencies pre-installed. This is a great option for users who may not have the time or resources to set up their own environment.

We also provide Docker images, built off of rocker/rstudio, that already have ArchR and all dependencies pre-loaded.

The latest version can be found at:

and other versions, including images built with differing R versions, can be found at:

To utilize these images, the user can first install Docker as mentioned in their documentation

Following, create a container using the following command:

This will spin up a container that has Rstudio turned on by default. Rstudio can be accessed through:

If you would like an interactive bash console instead, the following command can instead be called:

**Examples:**

Example 1 (unknown):
```unknown
rocker/rstudio
```

Example 2 (unknown):
```unknown
greenleaflab/archr:latest
```

Example 3 (unknown):
```unknown
greenleaflab/archr:latest
```

Example 4 (unknown):
```unknown
https://hub.docker.com/r/greenleaflab/archr/tags
```

Example 5 (unknown):
```unknown
https://hub.docker.com/r/greenleaflab/archr/tags
```

Example 6 (unknown):
```unknown
docker image pull immanuelazn/archr:latest
docker run -it --rm -v <your_workspace>:/workspace -p <your_port_of_interest>:8787
```

Example 7 (unknown):
```unknown
docker image pull immanuelazn/archr:latest
docker run -it --rm -v <your_workspace>:/workspace -p <your_port_of_interest>:8787
```

Example 8 (unknown):
```unknown
localhost:<your_port_of_interest>
```

Example 9 (unknown):
```unknown
localhost:<your_port_of_interest>
```

Example 10 (unknown):
```unknown
docker run -it --rm -v <your_workspace>:/workspace -p <your_port_of_interest>:8787 bash
```

Example 11 (unknown):
```unknown
docker run -it --rm -v <your_workspace>:/workspace -p <your_port_of_interest>:8787 bash
```

---

## Add a globally-applied H5 file locking setup

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addArchRLocking.html

**Contents:**
- Add a globally-applied H5 file locking setup
- Arguments
- Examples

This function will set the default H5 file locking parameters

The default value for H5 File Locking

**Examples:**

Example 1 (unknown):
```unknown
addArchRLocking.Rd
```

Example 2 (unknown):
```unknown
addArchRLocking(locking = FALSE)
```

Example 3 (r):
```r
addArchRLocking(locking = FALSE)
```

Example 4 (r):
```r
addArchRLocking(locking = FALSE)
```

Example 5 (unknown):
```unknown
# Disable/Add ArchR H5 Locking Globally
addArchRLocking(locking=FALSE)
```

Example 6 (r):
```r
# Disable/Add ArchR H5 Locking Globally
addArchRLocking(locking=FALSE)
```

Example 7 (r):
```r
# Disable/Add ArchR H5 Locking Globally
addArchRLocking(locking=FALSE)
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_getting-started-with-archr.html

**Contents:**
- Chapter 3 Getting Started with ArchR

This chapter will introduce you to how to import data into ArchR and how to create ArrowFiles, the base unit of ArchR analysis.

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_a-brief-primer-on-atac-seq-terminology.html

**Contents:**
- 3.1 A Brief Primer on ATAC-seq Terminology

The most fundamental component of any ATAC-seq experiment is a “fragment”. In ATAC-seq, a fragment refers to a sequenceable DNA molecule created by two transposition events. Each end of that fragment is sequenced using paired-end sequencing. The inferred single-base position of the start and end of the fragment is adjusted based on the insertion offset of Tn5. As reported previously, Tn5 transposase binds to DNA as a homodimer with 9-bp of DNA between the two Tn5 molecules. Because of this, each Tn5 homodimer binding event creates two insertions, separated by 9 bp. Thus, the actual central point of the “accessible” site is in the very center of the Tn5 dimer, not the location of each Tn5 insertion. To account for this, we apply an offset to the individual Tn5 insertions, adjusting plus-stranded insertion events by +4 bp and minus-stranded insertion events by -5 bp. This is consistent with the convention put forth during the original description of ATAC-seq. Thus, in ArchR, “fragments” refers to a table or genomic ranges object containing the chromosome, offset-adjusted single-base chromosome start position, offset-adjusted single-base chromosome end position, and unique cellular barcode ID corresponding to each sequenced fragment. Similarly, “insertions” refer to the offset-adjusted single-base position at the very center of an accessible site.

---

## Set a globally-applied H5 file locking setup

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_setArchRLocking.html

**Contents:**
- Set a globally-applied H5 file locking setup
- Examples

This function will set the default H5 file locking parameters to the system

**Examples:**

Example 1 (unknown):
```unknown
setArchRLocking.Rd
```

Example 2 (unknown):
```unknown
setArchRLocking()
```

Example 3 (r):
```r
setArchRLocking()
```

Example 4 (r):
```r
setArchRLocking()
```

Example 5 (unknown):
```unknown
# Set ArchR H5 Locking Globally
setArchRLocking()
```

Example 6 (r):
```r
# Set ArchR H5 Locking Globally
setArchRLocking()
```

Example 7 (r):
```r
# Set ArchR H5 Locking Globally
setArchRLocking()
```

---

## Reference

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_index.html

**Contents:**
- Reference
- Arrow file creation
- Add-ers
- Get-ers
- Manipulating an ArchRProject
- Plotting / aesthetic functions
- Helper functions
- GRanges manipulation
- Multiome functions
- Other ArchR Functions

Functions that help create / set up an ArrowFile

createGeneAnnotation()

Create a gene annotation object for ArchR

createGenomeAnnotation()

Create a genome annotation object for ArchR

Filter Doublets From an ArchRProject

Get the number of cells from an ArchRProject/ArrowFile

reformatFragmentFiles()

Reformat Fragment Files to be Tabix and Chr Sorted

Set a globally-applied H5 file locking setup

Functions that add information to ArrowFiles or an ArchRProject

addArchRAnnotations()

Add ArchR annotations to an ArchRProject

Add a globally-applied requirement for chromosome prefix

Add a globally defined genome to all ArchR functions.

Add a globally-applied compression level for h5 files

Add a globally-applied H5 file locking setup

Add a globally-applied number of threads to use for parallel computing.

Set ArchR Verbosity for Log Messaging

Add Background Peaks to an ArchRProject

Add information to cellColData in an ArchRProject

Add cluster information to an ArchRProject

Add Peak Co-Accessibility to an ArchRProject

Combine two or more modalities dimensionality reductions.

Add Demuxlet Results to ArchR Project

addDeviationsMatrix()

Add a matrix of deviations for a given peakAnnotation to Arrow Files in ArchRProject

Add Doublet Scores to a collection of ArrowFiles or an ArchRProject

This function will add total counts of scATAC cells in provided features into ArchRProject.

Add a feature matrix to an ArchRProject or a set of ArrowFiles

addGeneExpressionMatrix()

Add Gene Expression Matrix to ArrowFiles or an ArchRProject

addGeneIntegrationMatrix()

Add a GeneIntegrationMatrix to ArrowFiles or an ArchRProject

Add GeneScoreMatrix to ArrowFiles or an ArchRProject

Add Group Coverages to an ArchRProject object

Add Harmony Batch Corrected Reduced Dims to an ArchRProject

Add Imputation Weights to an ArchRProject

Add an Iterative LSI-based dimensionality reduction to an ArchRProject

Add Module Scores to an ArchRProject

addMonocleTrajectory()

Add a Monocle Trajectory to an ArchR Project

addMotifAnnotations()

Add motif annotations to an ArchRProject

Add Peak2GeneLinks to an ArchRProject

Add peak annotations to an ArchRProject

Add a Peak Matrix to the ArrowFiles of an ArchRProject

Add a peak set to an ArchRProject

Add projectSummary to an ArchRProject

addReproduciblePeakSet()

Add a Reproducible Peak Set to an ArchRProject

Add information to sampleColData in an ArchRProject

addSlingShotTrajectories()

Add a Slingshot Trajectories to an ArchR Project

Add a TSNE embedding of a reduced dimensions object to an ArchRProject

Add TileMatrix to ArrowFiles or an ArchRProject

Add a Supervised Trajectory to an ArchR Project

Add a UMAP embedding of a reduced dimensions object to an ArchRProject

Functions that get information from ArrowFiles or an ArchRProject

Get a globally-applied requirement for chromosome prefix

Get the globally defined genome, the geneAnnotation, or genomeAnnotation objects associated with the globally defined genome.

Get globally-applied compression level for h5 files

Get globally-applied number of threads to use for parallel computing.

Set ArchR Verbosity for Log Messaging

Get ArrowFiles from an ArchRProject

getAvailableMatrices()

Get a list available matrices in the ArrowFiles storted in an ArchRProject

Get Background Peaks from an ArchRProject

Get the blacklist from an ArchRProject

Get cellColData from an ArchRProject

Get cellNames from an ArchRProject

Get chromLengths from ArchRProject

Get chromSizes from ArchRProject

Get the peak co-accessibility from an ArchRProject

Get embedding information stored in an ArchRProject

Get the exons from an ArchRProject

Get the features that could be selected from a given data matrix within an ArchRProject

Calculate footprints from an ArchRProject

getFragmentsFromArrow()

Get the fragments from an ArrowFile

getFragmentsFromProject()

Get the fragments from an ArchRProject

Get geneAnnotation from an ArchRProject

Get the genes from an ArchRProject

Get the genome used by an ArchRProject

getGenomeAnnotation()

Get the genomeAnnotation from an ArchRProject

Export Group Fragment Files

Export Group Summarized Experiment

Get summary for Groups in ArchRProject

Get Imputation Weights from ArchRProject

Get Input Files from paths to create arrows

Identify Marker Features for each cell grouping

Get Marker Features from a marker summarized experiment

Get peak annotation matches from an ArchRProject

Get a data matrix stored in an ArrowFile

getMatrixFromProject()

Get a data matrix stored in an ArchRProject

getMonocleTrajectories()

Get a Monocle CDS of Trajectories that can be added to an ArchRProject

Get outputDirectory from an ArchRProject

Export PseudoBulk Group Summarized Experiment

Get the peak-to-gene links from an ArchRProject

Get peakAnnotation from an ArchRProject

Get the peak set from an ArchRProject

Get peak annotation positions from an ArchRProject

Get projectSummary from an ArchRProject

Get dimensionality reduction information stored in an ArchRProject

Get sampleColData from an ArchRProject

Get the sample names from an ArchRProject

Get the seqnames that could be selected from a given data matrix within an ArchRProject

Get the transcription start sites of all genes in an ArchRProject

Get PBMC Small Test Arrow file

Get PBMC Small Test Fragments

Get PBMC Small Test Project

Get Supervised Trajectory from an ArchR Project

Get Relevant Data For ArchR Tutorials

Get Valid Barcodes from 10x Cell Ranger output to pre-filter barcodes

Get Variable Deviations across cells in ArchRProject.

Functions for manipulating an ArchRProject

Create ArchRProject from ArrowFiles

Load Previous ArchRProject into R

recoverArchRProject()

Recover ArchRProject if broken sampleColData/cellColData

Save ArchRProject for Later Usage

Subset an ArchRProject for downstream analysis

Subset cells in an ArchRProject.

Functions for plotting in ArchR

Launch ArchR Genome Browser

Plot Nice Lookng Heatmap Using Complex Heatmap

List of color palettes that can be used in plots

Align ggplot plots vertically or horizontally

A ggplot-based ridge/violin plot wrapper function

A ggplot-based Hexplot wrapper function summary of points in a standardized manner

A ggplot-based one-to-one dot plot wrapper function

A ggplot-based dot plot wrapper function

Continuous Color Palette

Optimized discrete color palette generation

Plot an ArchR Region Track

Visualize an Embedding from ArchR Project

Plot a Heatmap of Peak Annotation Hypergeometric Enrichment in Marker Peaks.

Plot the fragment size distribution for each sample

Visualize Groups from ArchR Project

Plot a Heatmap of Identified Marker Features

Plot Differential Markers

Plot PDF in outputDirectory of an ArchRProject

plotPeak2GeneHeatmap()

Plot Peak2Gene Heatmap from an ArchRProject

Plot a TSS Enrichment Plot for Each Sample

Visualize a Trajectory from ArchR Project

plotTrajectoryHeatmap()

Plot a Heatmap of Features across a Trajectory

ggplot2 default theme for ArchR

Functions that make things easier

Negated Value Matching

Generic matching function for S4Vector objects

Negated matching function for S4Vector objects

Create a Log File for ArchR

Find the installed location of the MACS2 executable

installExtraPackages()

Install extra packages used in ArchR that are not installed by default

Get/Validate BSgenome

Functions to manipulate GRanges objects

Extend regions from a Genomic Ranges object

Filters unwanted seqlevels from a Genomic Ranges object or similar object

Retreive a non-overlapping set of regions from a Genomic Ranges object

Functions specifically related to handling multiomic data

import10xFeatureMatrix()

Import Feature Matrix from 10x Feature HDF5 file.

Functions that didnt fit into one of the above categories

Create a Confusion Matrix based on two value vectors

Correlate Matrices within an ArchRProject

correlateTrajectories()

Correlate Trajectories

Hypergeometric Enrichment in input peak ranges.

exportPeakMatrixForSTREAM()

Get a PeakMatrix stored in an ArchRProject and write out for STREAM

Impute a matrix with impute weights

Re-map a character vector of labels from an old set of labels to a new set of labels

Peak Annotation Hypergeometric Enrichment in Marker Peaks.

Project Bulk ATAC-seq data into single cell subspace

**Examples:**

Example 1 (unknown):
```unknown
createArrowFiles()
```

Example 2 (unknown):
```unknown
createGeneAnnotation()
```

Example 3 (unknown):
```unknown
createGenomeAnnotation()
```

Example 4 (unknown):
```unknown
filterDoublets()
```

Example 5 (unknown):
```unknown
reformatFragmentFiles()
```

Example 6 (unknown):
```unknown
setArchRLocking()
```

Example 7 (unknown):
```unknown
addArchRAnnotations()
```

Example 8 (unknown):
```unknown
addArchRChrPrefix()
```

Example 9 (unknown):
```unknown
addArchRDebugging()
```

Example 10 (unknown):
```unknown
addArchRGenome()
```

Example 11 (unknown):
```unknown
addArchRH5Level()
```

Example 12 (unknown):
```unknown
addArchRLocking()
```

Example 13 (unknown):
```unknown
addArchRLogging()
```

Example 14 (unknown):
```unknown
addArchRThreads()
```

Example 15 (unknown):
```unknown
addArchRVerbose()
```

Example 16 (unknown):
```unknown
addBgdPeaks()
```

Example 17 (unknown):
```unknown
addCellColData()
```

Example 18 (unknown):
```unknown
addClusters()
```

Example 19 (unknown):
```unknown
addCoAccessibility()
```

Example 20 (unknown):
```unknown
addCombinedDims()
```

Example 21 (unknown):
```unknown
addDemuxletResults()
```

Example 22 (unknown):
```unknown
addDeviationsMatrix()
```

Example 23 (unknown):
```unknown
addDoubletScores()
```

Example 24 (unknown):
```unknown
addFeatureCounts()
```

Example 25 (unknown):
```unknown
addFeatureMatrix()
```

Example 26 (unknown):
```unknown
addGeneExpressionMatrix()
```

Example 27 (unknown):
```unknown
addGeneIntegrationMatrix()
```

Example 28 (unknown):
```unknown
addGeneScoreMatrix()
```

Example 29 (unknown):
```unknown
addGroupCoverages()
```

Example 30 (unknown):
```unknown
addHarmony()
```

Example 31 (unknown):
```unknown
addImputeWeights()
```

Example 32 (unknown):
```unknown
addIterativeLSI()
```

Example 33 (unknown):
```unknown
addModuleScore()
```

Example 34 (unknown):
```unknown
addMonocleTrajectory()
```

Example 35 (unknown):
```unknown
addMotifAnnotations()
```

Example 36 (unknown):
```unknown
addPeak2GeneLinks()
```

Example 37 (unknown):
```unknown
addPeakAnnotations()
```

Example 38 (unknown):
```unknown
addPeakMatrix()
```

Example 39 (unknown):
```unknown
addPeakSet()
```

Example 40 (unknown):
```unknown
addProjectSummary()
```

Example 41 (unknown):
```unknown
addReproduciblePeakSet()
```

Example 42 (unknown):
```unknown
addSampleColData()
```

Example 43 (unknown):
```unknown
addSlingShotTrajectories()
```

Example 44 (unknown):
```unknown
addTileMatrix()
```

Example 45 (unknown):
```unknown
addTrajectory()
```

Example 46 (unknown):
```unknown
getArchRChrPrefix()
```

Example 47 (unknown):
```unknown
getArchRDebugging()
```

Example 48 (unknown):
```unknown
getArchRGenome()
```

Example 49 (unknown):
```unknown
getArchRH5Level()
```

Example 50 (unknown):
```unknown
getArchRLogging()
```

Example 51 (unknown):
```unknown
getArchRThreads()
```

Example 52 (unknown):
```unknown
getArchRVerbose()
```

Example 53 (unknown):
```unknown
getArrowFiles()
```

Example 54 (unknown):
```unknown
getAvailableMatrices()
```

Example 55 (unknown):
```unknown
getBgdPeaks()
```

Example 56 (unknown):
```unknown
getBlacklist()
```

Example 57 (unknown):
```unknown
getCellColData()
```

Example 58 (unknown):
```unknown
getCellNames()
```

Example 59 (unknown):
```unknown
getChromLengths()
```

Example 60 (unknown):
```unknown
getChromSizes()
```

Example 61 (unknown):
```unknown
getCoAccessibility()
```

Example 62 (unknown):
```unknown
getEmbedding()
```

Example 63 (unknown):
```unknown
getFeatures()
```

Example 64 (unknown):
```unknown
getFootprints()
```

Example 65 (unknown):
```unknown
getFragmentsFromArrow()
```

Example 66 (unknown):
```unknown
getFragmentsFromProject()
```

Example 67 (unknown):
```unknown
getGeneAnnotation()
```

Example 68 (unknown):
```unknown
getGenome()
```

Example 69 (unknown):
```unknown
getGenomeAnnotation()
```

Example 70 (unknown):
```unknown
getGroupBW()
```

Example 71 (unknown):
```unknown
getGroupFragments()
```

Example 72 (unknown):
```unknown
getGroupSE()
```

Example 73 (unknown):
```unknown
getGroupSummary()
```

Example 74 (unknown):
```unknown
getImputeWeights()
```

Example 75 (unknown):
```unknown
getInputFiles()
```

Example 76 (unknown):
```unknown
getMarkerFeatures()
```

Example 77 (unknown):
```unknown
getMarkers()
```

Example 78 (unknown):
```unknown
getMatches()
```

Example 79 (unknown):
```unknown
getMatrixFromArrow()
```

Example 80 (unknown):
```unknown
getMatrixFromProject()
```

Example 81 (unknown):
```unknown
getMonocleTrajectories()
```

Example 82 (unknown):
```unknown
getOutputDirectory()
```

Example 83 (unknown):
```unknown
getPBGroupSE()
```

Example 84 (unknown):
```unknown
getPeak2GeneLinks()
```

Example 85 (unknown):
```unknown
getPeakAnnotation()
```

Example 86 (unknown):
```unknown
getPeakSet()
```

Example 87 (unknown):
```unknown
getPositions()
```

Example 88 (unknown):
```unknown
getProjectSummary()
```

Example 89 (unknown):
```unknown
getReducedDims()
```

Example 90 (unknown):
```unknown
getSampleColData()
```

Example 91 (unknown):
```unknown
getSampleNames()
```

Example 92 (unknown):
```unknown
getSeqnames()
```

Example 93 (unknown):
```unknown
getTestArrow()
```

Example 94 (unknown):
```unknown
getTestFragments()
```

Example 95 (unknown):
```unknown
getTestProject()
```

Example 96 (unknown):
```unknown
getTrajectory()
```

Example 97 (unknown):
```unknown
getTutorialData()
```

Example 98 (unknown):
```unknown
getValidBarcodes()
```

Example 99 (unknown):
```unknown
getVarDeviations()
```

Example 100 (unknown):
```unknown
ArchRProject()
```

Example 101 (unknown):
```unknown
loadArchRProject()
```

Example 102 (unknown):
```unknown
recoverArchRProject()
```

Example 103 (unknown):
```unknown
saveArchRProject()
```

Example 104 (unknown):
```unknown
subsetArchRProject()
```

Example 105 (unknown):
```unknown
subsetCells()
```

Example 106 (unknown):
```unknown
ArchRBrowser()
```

Example 107 (unknown):
```unknown
ArchRHeatmap()
```

Example 108 (unknown):
```unknown
ArchRPalettes
```

Example 109 (unknown):
```unknown
ggAlignPlots()
```

Example 110 (unknown):
```unknown
ggOneToOne()
```

Example 111 (unknown):
```unknown
paletteContinuous()
```

Example 112 (unknown):
```unknown
paletteDiscrete()
```

Example 113 (unknown):
```unknown
plotBrowserTrack()
```

Example 114 (unknown):
```unknown
plotEmbedding()
```

Example 115 (unknown):
```unknown
plotEnrichHeatmap()
```

Example 116 (unknown):
```unknown
plotFootprints()
```

Example 117 (unknown):
```unknown
plotFragmentSizes()
```

Example 118 (unknown):
```unknown
plotGroups()
```

Example 119 (unknown):
```unknown
plotMarkerHeatmap()
```

Example 120 (unknown):
```unknown
plotMarkers()
```

Example 121 (unknown):
```unknown
plotPeak2GeneHeatmap()
```

Example 122 (unknown):
```unknown
plotTSSEnrichment()
```

Example 123 (unknown):
```unknown
plotTrajectory()
```

Example 124 (unknown):
```unknown
plotTrajectoryHeatmap()
```

Example 125 (unknown):
```unknown
theme_ArchR()
```

Example 126 (unknown):
```unknown
createLogFile()
```

Example 127 (unknown):
```unknown
findMacs2()
```

Example 128 (unknown):
```unknown
installExtraPackages()
```

Example 129 (unknown):
```unknown
validBSgenome()
```

Example 130 (unknown):
```unknown
filterChrGR()
```

Example 131 (unknown):
```unknown
nonOverlappingGR()
```

Example 132 (unknown):
```unknown
import10xFeatureMatrix()
```

Example 133 (unknown):
```unknown
confusionMatrix()
```

Example 134 (unknown):
```unknown
correlateMatrices()
```

Example 135 (unknown):
```unknown
correlateTrajectories()
```

Example 136 (unknown):
```unknown
customEnrichment()
```

Example 137 (unknown):
```unknown
exportPeakMatrixForSTREAM()
```

Example 138 (unknown):
```unknown
imputeMatrix()
```

Example 139 (unknown):
```unknown
mapLabels()
```

Example 140 (unknown):
```unknown
peakAnnoEnrichment()
```

Example 141 (unknown):
```unknown
projectBulkATAC()
```

---

## 

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/index.html

**Contents:**
- Installation of ArchR
  - Known trouble spots for installation
- The ArchR Workflow
  - Previous versions of ArchR documentation
- How to cite ArchR?
- Issues using ArchR?

ArchR is a full-featured R package for processing and analyzing single-cell ATAC-seq data. ArchR provides the most extensive suite of scATAC-seq analysis tools of any software available. Additionally, ArchR excels in both speed and resource usage, making it possible to analyze 1 million cells in 8 hours on a MacBook Pro laptop.

To get started, we recommend running through the brief ArchR tutorial. For a detailed description of all of the features of ArchR applied to a test dataset of hematopoietic cells, please see the searchable full manual. If you havent already done so, we also recommend reading the publication to get a better idea of what ArchR can do.

ArchR is designed to be run on Unix-based operating systems such as macOS and linux. ArchR is NOT supported on Windows or other operating systems.

ArchR installation currently requires devtools and BiocManager for installation of GitHub and Bioconductor packages. We highly encourage all users to utilize the renv environment and R version that have been confirmed to be functional with each stable release. This ensures that there are no incompatibilities between package dependencies. See this page of the full manual for full instructions.

If you do not wish to use the provided stable environment, then you would follow the below commands to install ArchR and its various dependencies:

First, install devtools (for installing GitHub packages) if it isn’t already installed:

Then, install BiocManager (for installing bioconductor packages) if it isn’t already installed:

Lastly, install all of the ArchR dependencies that arent installed by default:

If any of these steps fails, you should identify the offending package and troubleshoot that individual installation before proceeding. The one exception is Cairo (see below) which is installed by the ArchR::installExtraPackages() function. Cairo is not required but is highly recommended.

It is also highly recommended that you install MACS2, which requires python, and have the macs2 executable in your PATH variable. This will allow ArchR to call peaks using MACS2.

If you are installing on macOS 1. You will need a current version of GNU Fortran (gfortran). You can download and install the .dmg file from the gfortran github page. 2. You will need a current version of XQuartz. You can download and install the .dmg file from the XQuartz project page.

Cairo graphics library ArchR uses Cairo to rasterize plots. Cairo can be tricky to install depending on your system and we have had multiple reports of installation issues related to Cairo. We have removed the dependency on Cairo and ArchR will run fine without it but output plots will be vectorized and difficult to edit due to the presence of thousands of individual dots for the cells.

General problems encountered 1. Some of the dependencies in ArchR require the GNU Scientific Library (GSL), for example the DirichletMultinomial package. Instructions for installing GSL are shown in this issue.

If you have installed R through Conda, we have had reports of compile errors when installing ArchR that can be fixed by running Sys.setenv(CONDA_BUILD_SYSROOT="/") prior to executing the devtools::install_github() command as outlined in this post.

If you are using a version of ArchR other than the one shown at the top of this page, you can access previous versions of the ArchR documentation at the links below. Note that these snapshots only began in earnest as of ArchR version 1.0.3.

ArchR is published in Nature Genetics! You can find the publication here.

Granja JM, Corces MR et al., ArchR is a scalable software package for integrative single-cell chromatin accessibility analysis. Nature Genetics (2021)

Download an RIS-format citation file here.

Looking for scripts related to the publication? Check out the GitHub page for the publication.

If you have questions about ArchR usage, please refer to the the searchable full user’s manual, the FAQ section, and the publication. If you think the documentation on this website or in the function annotations is unclear, please post to the Github Discussions forum with the Q&A form. If there is a feature that you think is missing from ArchR and you have already searched the user’s manual, post to the Github Discussions forum with the Ideas form. If none of these options help, send us an email. We will do our best to respond to questions that are not otherwise answered in the documentation.

**Examples:**

Example 1 (unknown):
```unknown
BiocManager
```

Example 2 (unknown):
```unknown
if (!requireNamespace("devtools", quietly = TRUE)) install.packages("devtools")
```

Example 3 (unknown):
```unknown
if (!requireNamespace("devtools", quietly = TRUE)) install.packages("devtools")
```

Example 4 (unknown):
```unknown
if (!requireNamespace("BiocManager", quietly = TRUE)) install.packages("BiocManager")
```

Example 5 (unknown):
```unknown
if (!requireNamespace("BiocManager", quietly = TRUE)) install.packages("BiocManager")
```

Example 6 (unknown):
```unknown
devtools::install_github("GreenleafLab/ArchR", ref="master", repos = BiocManager::repositories())
```

Example 7 (unknown):
```unknown
devtools::install_github("GreenleafLab/ArchR", ref="master", repos = BiocManager::repositories())
```

Example 8 (unknown):
```unknown
library(ArchR)
ArchR::installExtraPackages()
```

Example 9 (unknown):
```unknown
library(ArchR)
ArchR::installExtraPackages()
```

Example 10 (unknown):
```unknown
ArchR::installExtraPackages()
```

Example 11 (unknown):
```unknown
DirichletMultinomial
```

Example 12 (unknown):
```unknown
Sys.setenv(CONDA_BUILD_SYSROOT="/")
```

Example 13 (unknown):
```unknown
devtools::install_github()
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_index.html

**Contents:**
- ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.
  - 0.0.1 Documentation corresponding to previous ArchR releases

Jeffrey Granja and Ryan Corces

ArchR is a full-featured software suite for the analysis of single-cell chromatin accessibility data. It is designed to handle hundreds of thousands of single cells without large memory or computational requirements, keeping pace with the experimental scale that is achievable with commercial platforms such as the 10x Genomics Chromium system.

This website is a complete user’s guide to ArchR. We explain how to use ArchR by walking through examples of every analysis we could think of. We also include some more extensive documention on some of the more salient points of scATAC-seq analysis such as dimensionality reduction and clustering. All of the chapters will utilize the same downsampled dataset of hematopoietic cells Granja* et al. Nature Biotechnology 2019. Each chapter will build on the previous so you should ideally start from the beginning and perform all analyses in sequence. Importantly, these tutorials assume that you are running ArchR locally.

This walkthrough assumes that you have already successfully installed ArchR and all dependencies. If that is not the case, please visit the home page for installation instructions.

Cant find what you are looking for?

There is a search feature that can be enabled using the magnifying glass in the navigation bar above which will help you find whatever it is you are looking for. If you dont find it in this book, or if you think the documentation on this website or in the function annotations is unclear, please post to our GitHub Discussions forum with the Q&A form and we will do our best to clarify. If none of these options help, send us an email and we will do our best to respond in a timely fashion.

Below you will find links to snapshots of this manual for previous ArchR releases. Feel free to use these for reference if you are forced to use an older version of ArchR for whatever reason. Snapshots for this manual began with release 1.0.2.

---

## 🧬 ArchR 项目离线文档库

**URL:** http://127.0.0.1:9000/archr_scrape/index.html

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/main/bookdown_index.html

**Contents:**
- ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.
  - 0.0.1 Documentation corresponding to previous ArchR releases

Jeffrey Granja and Ryan Corces

ArchR is a full-featured software suite for the analysis of single-cell chromatin accessibility data. It is designed to handle hundreds of thousands of single cells without large memory or computational requirements, keeping pace with the experimental scale that is achievable with commercial platforms such as the 10x Genomics Chromium system.

This website is a complete user’s guide to ArchR. We explain how to use ArchR by walking through examples of every analysis we could think of. We also include some more extensive documention on some of the more salient points of scATAC-seq analysis such as dimensionality reduction and clustering. All of the chapters will utilize the same downsampled dataset of hematopoietic cells Granja* et al. Nature Biotechnology 2019. Each chapter will build on the previous so you should ideally start from the beginning and perform all analyses in sequence. Importantly, these tutorials assume that you are running ArchR locally.

This walkthrough assumes that you have already successfully installed ArchR and all dependencies. If that is not the case, please visit the home page for installation instructions.

Cant find what you are looking for?

There is a search feature that can be enabled using the magnifying glass in the navigation bar above which will help you find whatever it is you are looking for. If you dont find it in this book, or if you think the documentation on this website or in the function annotations is unclear, please post to our GitHub Discussions forum with the Q&A form and we will do our best to clarify. If none of these options help, send us an email and we will do our best to respond in a timely fashion.

Below you will find links to snapshots of this manual for previous ArchR releases. Feel free to use these for reference if you are forced to use an older version of ArchR for whatever reason. Snapshots for this manual began with release 1.0.2.

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_iterative-latent-semantic-indexing-lsi.html

**Contents:**
- 6.2 Iterative Latent Semantic Indexing (LSI)

In scRNA-seq identifying variable genes is a common way to compute dimensionality reduction (such as PCA). This is done because these highly variable genes are more likely to be biologically important and this reduces experimental noise. In scATAC-seq, the data is binary and thus you cannot identify variable peaks for dimensionality reduction. Rather than identifying the most variable peaks, we have tried using the most accessible features as input to LSI; however, the results when running multiple samples have shown high degrees of noise and low reproducibility. To remedy this we introduced the “iterative LSI” approach (Satpathy*, Granja* et al. Nature Biotechnology 2019 and Granja*, Klemm* and McGinnis* et al. Nature Biotechnology 2019). This approach computes an inital LSI transformation on the most accessible tiles and identifies lower resolution clusters that are not batch confounded. For example, when performed on peripheral blood mononuclear cells, this will identify clusters corresponding to the major cell types (T cells, B cells, and monocytes). Then ArchR computes the average accessibility for each of these clusters across all features. ArchR then identifies the most variable peaks across these clusters and uses these features for LSI again. In this second iteration, the most variable peaks are more similar to the variable genes used in scRNA-seq LSI implementations. The user can set how many iterations of LSI should be performed. We have found this approach to minimize observed batch effects and allow dimensionality reduction operations on a more reasonably sized feature matrix.

To perform iterative LSI in ArchR, we use the addIterativeLSI() function. The default parameters should cover most cases but we encourage you to explore the available parameters and how they each affect your particular data set. See ?addIterativeLSI for more details on inputs. The most common parameters to tweak are iterations, varFeatures, and resolution.

For the purposes of this tutorial, we will create a reducedDims object called “IterativeLSI”.

ArchR automatically checks each dimension to determine whether it is highly correlated to the sequencing depth. The corCutOff parameter sets the threshold for this correlation before exclusion of a particular dimension. In some cases, the 1st dimension may be correlated to other technical noise not depth related. In general, ArchR defaults are reasonable and dont need to be changed. However, if you think that your results make more sense if you manually exclude the first dimension, that is a reasonable thing to do. Biological intuition is important to adequately evaluate the results of dimensionality reduction and if removing a specific dimensions steers you closer to your expectation than that is fine. In most cases, the exclusion of a specific dimension doesnt have a strong effect because of the way that the iterative LSI method works compared to non-iterative implementations (e.g. in Signac). To manually exclude a specific dimension, you would alter the dimsToUse parameter.

If you see downstream that you have subtle batch effects, another option is to add more LSI iterations and to start from a lower intial clustering resolution as shown below. Additionally the number of variable features can be lowered to increase focus on the more variable features.

We will name this reducedDims object “IterativeLSI2” for illustrative purposes but we won’t use it downstream.

You can list the available reducedDims objects in an ArchRProject using the slot extraction opperator @:

**Examples:**

Example 1 (unknown):
```unknown
addIterativeLSI()
```

Example 2 (unknown):
```unknown
?addIterativeLSI
```

Example 3 (unknown):
```unknown
varFeatures
```

Example 4 (unknown):
```unknown
reducedDims
```

Example 5 (unknown):
```unknown
projHeme2 <- addIterativeLSI(
    ArchRProj = projHeme2,
    useMatrix = "TileMatrix", 
    name = "IterativeLSI", 
    iterations = 2, 
    clusterParams = list( #See Seurat::FindClusters
        resolution = c(0.2), 
        sampleCells = 10000, 
        n.start = 10
    ), 
    varFeatures = 25000, 
    dimsToUse = 1:30
)
## Checking Inputs...
## ArchR logging to : ArchRLogs/ArchR-addIterativeLSI-953dd3ebb-Date-2025-02-06_Time-00-55-14.773066.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 00:55:15.811966 : Computing Total Across All Features, 0.006 mins elapsed.
## 2025-02-06 00:55:19.767864 : Computing Top Features, 0.072 mins elapsed.
## ###########
## 2025-02-06 00:55:21.778108 : Running LSI (1 of 2) on Top Features, 0.106 mins elapsed.
## ###########
## 2025-02-06 00:55:21.820077 : Sampling Cells (N = 10001) for Estimated LSI, 0.106 mins elapsed.
## 2025-02-06 00:55:21.82588 : Creating Sampled Partial Matrix, 0.106 mins elapsed.
## 2025-02-06 00:55:27.261534 : Computing Estimated LSI (projectAll = FALSE), 0.197 mins elapsed.
## 2025-02-06 00:55:56.161278 : Identifying Clusters, 0.679 mins elapsed.
## 2025-02-06 00:56:15.429568 : Identified 5 Clusters, 1 mins elapsed.
## 2025-02-06 00:56:15.456056 : Saving LSI Iteration, 1 mins elapsed.
## 2025-02-06 00:56:27.719641 : Creating Cluster Matrix on the total Group Features, 1.205 mins elapsed.
## 2025-02-06 00:56:41.079614 : Computing Variable Features, 1.427 mins elapsed.
## ###########
## 2025-02-06 00:56:41.163378 : Running LSI (2 of 2) on Variable Features, 1.429 mins elapsed.
## ###########
## 2025-02-06 00:56:41.183343 : Creating Partial Matrix, 1.429 mins elapsed.
## 2025-02-06 00:56:46.30877 : Computing LSI, 1.514 mins elapsed.
## 2025-02-06 00:57:12.663592 : Finished Running IterativeLSI, 1.954 mins elapsed.
```

Example 6 (r):
```r
projHeme2 <- addIterativeLSI(
    ArchRProj = projHeme2,
    useMatrix = "TileMatrix", 
    name = "IterativeLSI", 
    iterations = 2, 
    clusterParams = list( #See Seurat::FindClusters
        resolution = c(0.2), 
        sampleCells = 10000, 
        n.start = 10
    ), 
    varFeatures = 25000, 
    dimsToUse = 1:30
)
## Checking Inputs...
## ArchR logging to : ArchRLogs/ArchR-addIterativeLSI-953dd3ebb-Date-2025-02-06_Time-00-55-14.773066.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 00:55:15.811966 : Computing Total Across All Features, 0.006 mins elapsed.
## 2025-02-06 00:55:19.767864 : Computing Top Features, 0.072 mins elapsed.
## ###########
## 2025-02-06 00:55:21.778108 : Running LSI (1 of 2) on Top Features, 0.106 mins elapsed.
## ###########
## 2025-02-06 00:55:21.820077 : Sampling Cells (N = 10001) for Estimated LSI, 0.106 mins elapsed.
## 2025-02-06 00:55:21.82588 : Creating Sampled Partial Matrix, 0.106 mins elapsed.
## 2025-02-06 00:55:27.261534 : Computing Estimated LSI (projectAll = FALSE), 0.197 mins elapsed.
## 2025-02-06 00:55:56.161278 : Identifying Clusters, 0.679 mins elapsed.
## 2025-02-06 00:56:15.429568 : Identified 5 Clusters, 1 mins elapsed.
## 2025-02-06 00:56:15.456056 : Saving LSI Iteration, 1 mins elapsed.
## 2025-02-06 00:56:27.719641 : Creating Cluster Matrix on the total Group Features, 1.205 mins elapsed.
## 2025-02-06 00:56:41.079614 : Computing Variable Features, 1.427 mins elapsed.
## ###########
## 2025-02-06 00:56:41.163378 : Running LSI (2 of 2) on Variable Features, 1.429 mins elapsed.
## ###########
## 2025-02-06 00:56:41.183343 : Creating Partial Matrix, 1.429 mins elapsed.
## 2025-02-06 00:56:46.30877 : Computing LSI, 1.514 mins elapsed.
## 2025-02-06 00:57:12.663592 : Finished Running IterativeLSI, 1.954 mins elapsed.
```

Example 7 (r):
```r
projHeme2 <- addIterativeLSI(
    ArchRProj = projHeme2,
    useMatrix = "TileMatrix", 
    name = "IterativeLSI", 
    iterations = 2, 
    clusterParams = list( #See Seurat::FindClusters
        resolution = c(0.2), 
        sampleCells = 10000, 
        n.start = 10
    ), 
    varFeatures = 25000, 
    dimsToUse = 1:30
)
## Checking Inputs...
## ArchR logging to : ArchRLogs/ArchR-addIterativeLSI-953dd3ebb-Date-2025-02-06_Time-00-55-14.773066.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 00:55:15.811966 : Computing Total Across All Features, 0.006 mins elapsed.
## 2025-02-06 00:55:19.767864 : Computing Top Features, 0.072 mins elapsed.
## ###########
## 2025-02-06 00:55:21.778108 : Running LSI (1 of 2) on Top Features, 0.106 mins elapsed.
## ###########
## 2025-02-06 00:55:21.820077 : Sampling Cells (N = 10001) for Estimated LSI, 0.106 mins elapsed.
## 2025-02-06 00:55:21.82588 : Creating Sampled Partial Matrix, 0.106 mins elapsed.
## 2025-02-06 00:55:27.261534 : Computing Estimated LSI (projectAll = FALSE), 0.197 mins elapsed.
## 2025-02-06 00:55:56.161278 : Identifying Clusters, 0.679 mins elapsed.
## 2025-02-06 00:56:15.429568 : Identified 5 Clusters, 1 mins elapsed.
## 2025-02-06 00:56:15.456056 : Saving LSI Iteration, 1 mins elapsed.
## 2025-02-06 00:56:27.719641 : Creating Cluster Matrix on the total Group Features, 1.205 mins elapsed.
## 2025-02-06 00:56:41.079614 : Computing Variable Features, 1.427 mins elapsed.
## ###########
## 2025-02-06 00:56:41.163378 : Running LSI (2 of 2) on Variable Features, 1.429 mins elapsed.
## ###########
## 2025-02-06 00:56:41.183343 : Creating Partial Matrix, 1.429 mins elapsed.
## 2025-02-06 00:56:46.30877 : Computing LSI, 1.514 mins elapsed.
## 2025-02-06 00:57:12.663592 : Finished Running IterativeLSI, 1.954 mins elapsed.
```

Example 8 (unknown):
```unknown
reducedDims
```

Example 9 (unknown):
```unknown
projHeme2 <- addIterativeLSI(
    ArchRProj = projHeme2,
    useMatrix = "TileMatrix", 
    name = "IterativeLSI2", 
    iterations = 4, 
    clusterParams = list( #See Seurat::FindClusters
        resolution = c(0.1, 0.2, 0.4), 
        sampleCells = 10000, 
        n.start = 10
    ), 
    varFeatures = 15000, 
    dimsToUse = 1:30
)
## Checking Inputs...
## ArchR logging to : ArchRLogs/ArchR-addIterativeLSI-96daedeeb-Date-2025-02-06_Time-00-57-12.68402.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 00:57:13.770849 : Computing Total Across All Features, 0.007 mins elapsed.
## 2025-02-06 00:57:16.345678 : Computing Top Features, 0.05 mins elapsed.
## ###########
## 2025-02-06 00:57:18.516286 : Running LSI (1 of 4) on Top Features, 0.086 mins elapsed.
## ###########
## 2025-02-06 00:57:18.557341 : Sampling Cells (N = 10001) for Estimated LSI, 0.087 mins elapsed.
## 2025-02-06 00:57:18.563297 : Creating Sampled Partial Matrix, 0.087 mins elapsed.
## 2025-02-06 00:57:23.664754 : Computing Estimated LSI (projectAll = FALSE), 0.172 mins elapsed.
## 2025-02-06 00:57:45.719368 : Identifying Clusters, 0.539 mins elapsed.
## 2025-02-06 00:58:06.130947 : Identified 4 Clusters, 0.879 mins elapsed.
## 2025-02-06 00:58:06.157373 : Saving LSI Iteration, 0.88 mins elapsed.
## 2025-02-06 00:58:16.87973 : Creating Cluster Matrix on the total Group Features, 1.059 mins elapsed.
## 2025-02-06 00:58:31.873538 : Computing Variable Features, 1.308 mins elapsed.
## ###########
## 2025-02-06 00:58:31.948147 : Running LSI (2 of 4) on Variable Features, 1.31 mins elapsed.
## ###########
## 2025-02-06 00:58:31.991523 : Sampling Cells (N = 10001) for Estimated LSI, 1.31 mins elapsed.
## 2025-02-06 00:58:31.997838 : Creating Sampled Partial Matrix, 1.311 mins elapsed.
## 2025-02-06 00:58:37.006133 : Computing Estimated LSI (projectAll = FALSE), 1.394 mins elapsed.
## 2025-02-06 00:58:53.722307 : Identifying Clusters, 1.673 mins elapsed.
## 2025-02-06 00:59:13.595061 : Identified 5 Clusters, 2.004 mins elapsed.
## 2025-02-06 00:59:13.619166 : Saving LSI Iteration, 2.004 mins elapsed.
## 2025-02-06 00:59:27.295542 : Creating Cluster Matrix on the total Group Features, 2.232 mins elapsed.
## 2025-02-06 00:59:40.851247 : Computing Variable Features, 2.458 mins elapsed.
## ###########
## 2025-02-06 00:59:40.937428 : Running LSI (3 of 4) on Variable Features, 2.46 mins elapsed.
## ###########
## 2025-02-06 00:59:40.98348 : Sampling Cells (N = 10001) for Estimated LSI, 2.46 mins elapsed.
## 2025-02-06 00:59:40.988838 : Creating Sampled Partial Matrix, 2.46 mins elapsed.
## 2025-02-06 00:59:46.056044 : Computing Estimated LSI (projectAll = FALSE), 2.545 mins elapsed.
## 2025-02-06 01:00:03.55552 : Identifying Clusters, 2.836 mins elapsed.
## 2025-02-06 01:00:23.679975 : Identified 9 Clusters, 3.172 mins elapsed.
## 2025-02-06 01:00:23.702098 : Saving LSI Iteration, 3.172 mins elapsed.
## 2025-02-06 01:00:35.713982 : Creating Cluster Matrix on the total Group Features, 3.372 mins elapsed.
## 2025-02-06 01:00:50.354712 : Computing Variable Features, 3.616 mins elapsed.
## ###########
## 2025-02-06 01:00:50.475446 : Running LSI (4 of 4) on Variable Features, 3.618 mins elapsed.
## ###########
## 2025-02-06 01:00:50.49314 : Creating Partial Matrix, 3.619 mins elapsed.
## 2025-02-06 01:00:55.741873 : Computing LSI, 3.706 mins elapsed.
## 2025-02-06 01:01:13.678645 : Finished Running IterativeLSI, 4.005 mins elapsed.
```

Example 10 (r):
```r
projHeme2 <- addIterativeLSI(
    ArchRProj = projHeme2,
    useMatrix = "TileMatrix", 
    name = "IterativeLSI2", 
    iterations = 4, 
    clusterParams = list( #See Seurat::FindClusters
        resolution = c(0.1, 0.2, 0.4), 
        sampleCells = 10000, 
        n.start = 10
    ), 
    varFeatures = 15000, 
    dimsToUse = 1:30
)
## Checking Inputs...
## ArchR logging to : ArchRLogs/ArchR-addIterativeLSI-96daedeeb-Date-2025-02-06_Time-00-57-12.68402.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 00:57:13.770849 : Computing Total Across All Features, 0.007 mins elapsed.
## 2025-02-06 00:57:16.345678 : Computing Top Features, 0.05 mins elapsed.
## ###########
## 2025-02-06 00:57:18.516286 : Running LSI (1 of 4) on Top Features, 0.086 mins elapsed.
## ###########
## 2025-02-06 00:57:18.557341 : Sampling Cells (N = 10001) for Estimated LSI, 0.087 mins elapsed.
## 2025-02-06 00:57:18.563297 : Creating Sampled Partial Matrix, 0.087 mins elapsed.
## 2025-02-06 00:57:23.664754 : Computing Estimated LSI (projectAll = FALSE), 0.172 mins elapsed.
## 2025-02-06 00:57:45.719368 : Identifying Clusters, 0.539 mins elapsed.
## 2025-02-06 00:58:06.130947 : Identified 4 Clusters, 0.879 mins elapsed.
## 2025-02-06 00:58:06.157373 : Saving LSI Iteration, 0.88 mins elapsed.
## 2025-02-06 00:58:16.87973 : Creating Cluster Matrix on the total Group Features, 1.059 mins elapsed.
## 2025-02-06 00:58:31.873538 : Computing Variable Features, 1.308 mins elapsed.
## ###########
## 2025-02-06 00:58:31.948147 : Running LSI (2 of 4) on Variable Features, 1.31 mins elapsed.
## ###########
## 2025-02-06 00:58:31.991523 : Sampling Cells (N = 10001) for Estimated LSI, 1.31 mins elapsed.
## 2025-02-06 00:58:31.997838 : Creating Sampled Partial Matrix, 1.311 mins elapsed.
## 2025-02-06 00:58:37.006133 : Computing Estimated LSI (projectAll = FALSE), 1.394 mins elapsed.
## 2025-02-06 00:58:53.722307 : Identifying Clusters, 1.673 mins elapsed.
## 2025-02-06 00:59:13.595061 : Identified 5 Clusters, 2.004 mins elapsed.
## 2025-02-06 00:59:13.619166 : Saving LSI Iteration, 2.004 mins elapsed.
## 2025-02-06 00:59:27.295542 : Creating Cluster Matrix on the total Group Features, 2.232 mins elapsed.
## 2025-02-06 00:59:40.851247 : Computing Variable Features, 2.458 mins elapsed.
## ###########
## 2025-02-06 00:59:40.937428 : Running LSI (3 of 4) on Variable Features, 2.46 mins elapsed.
## ###########
## 2025-02-06 00:59:40.98348 : Sampling Cells (N = 10001) for Estimated LSI, 2.46 mins elapsed.
## 2025-02-06 00:59:40.988838 : Creating Sampled Partial Matrix, 2.46 mins elapsed.
## 2025-02-06 00:59:46.056044 : Computing Estimated LSI (projectAll = FALSE), 2.545 mins elapsed.
## 2025-02-06 01:00:03.55552 : Identifying Clusters, 2.836 mins elapsed.
## 2025-02-06 01:00:23.679975 : Identified 9 Clusters, 3.172 mins elapsed.
## 2025-02-06 01:00:23.702098 : Saving LSI Iteration, 3.172 mins elapsed.
## 2025-02-06 01:00:35.713982 : Creating Cluster Matrix on the total Group Features, 3.372 mins elapsed.
## 2025-02-06 01:00:50.354712 : Computing Variable Features, 3.616 mins elapsed.
## ###########
## 2025-02-06 01:00:50.475446 : Running LSI (4 of 4) on Variable Features, 3.618 mins elapsed.
## ###########
## 2025-02-06 01:00:50.49314 : Creating Partial Matrix, 3.619 mins elapsed.
## 2025-02-06 01:00:55.741873 : Computing LSI, 3.706 mins elapsed.
## 2025-02-06 01:01:13.678645 : Finished Running IterativeLSI, 4.005 mins elapsed.
```

Example 11 (r):
```r
projHeme2 <- addIterativeLSI(
    ArchRProj = projHeme2,
    useMatrix = "TileMatrix", 
    name = "IterativeLSI2", 
    iterations = 4, 
    clusterParams = list( #See Seurat::FindClusters
        resolution = c(0.1, 0.2, 0.4), 
        sampleCells = 10000, 
        n.start = 10
    ), 
    varFeatures = 15000, 
    dimsToUse = 1:30
)
## Checking Inputs...
## ArchR logging to : ArchRLogs/ArchR-addIterativeLSI-96daedeeb-Date-2025-02-06_Time-00-57-12.68402.log
## If there is an issue, please report to github with logFile!
## 2025-02-06 00:57:13.770849 : Computing Total Across All Features, 0.007 mins elapsed.
## 2025-02-06 00:57:16.345678 : Computing Top Features, 0.05 mins elapsed.
## ###########
## 2025-02-06 00:57:18.516286 : Running LSI (1 of 4) on Top Features, 0.086 mins elapsed.
## ###########
## 2025-02-06 00:57:18.557341 : Sampling Cells (N = 10001) for Estimated LSI, 0.087 mins elapsed.
## 2025-02-06 00:57:18.563297 : Creating Sampled Partial Matrix, 0.087 mins elapsed.
## 2025-02-06 00:57:23.664754 : Computing Estimated LSI (projectAll = FALSE), 0.172 mins elapsed.
## 2025-02-06 00:57:45.719368 : Identifying Clusters, 0.539 mins elapsed.
## 2025-02-06 00:58:06.130947 : Identified 4 Clusters, 0.879 mins elapsed.
## 2025-02-06 00:58:06.157373 : Saving LSI Iteration, 0.88 mins elapsed.
## 2025-02-06 00:58:16.87973 : Creating Cluster Matrix on the total Group Features, 1.059 mins elapsed.
## 2025-02-06 00:58:31.873538 : Computing Variable Features, 1.308 mins elapsed.
## ###########
## 2025-02-06 00:58:31.948147 : Running LSI (2 of 4) on Variable Features, 1.31 mins elapsed.
## ###########
## 2025-02-06 00:58:31.991523 : Sampling Cells (N = 10001) for Estimated LSI, 1.31 mins elapsed.
## 2025-02-06 00:58:31.997838 : Creating Sampled Partial Matrix, 1.311 mins elapsed.
## 2025-02-06 00:58:37.006133 : Computing Estimated LSI (projectAll = FALSE), 1.394 mins elapsed.
## 2025-02-06 00:58:53.722307 : Identifying Clusters, 1.673 mins elapsed.
## 2025-02-06 00:59:13.595061 : Identified 5 Clusters, 2.004 mins elapsed.
## 2025-02-06 00:59:13.619166 : Saving LSI Iteration, 2.004 mins elapsed.
## 2025-02-06 00:59:27.295542 : Creating Cluster Matrix on the total Group Features, 2.232 mins elapsed.
## 2025-02-06 00:59:40.851247 : Computing Variable Features, 2.458 mins elapsed.
## ###########
## 2025-02-06 00:59:40.937428 : Running LSI (3 of 4) on Variable Features, 2.46 mins elapsed.
## ###########
## 2025-02-06 00:59:40.98348 : Sampling Cells (N = 10001) for Estimated LSI, 2.46 mins elapsed.
## 2025-02-06 00:59:40.988838 : Creating Sampled Partial Matrix, 2.46 mins elapsed.
## 2025-02-06 00:59:46.056044 : Computing Estimated LSI (projectAll = FALSE), 2.545 mins elapsed.
## 2025-02-06 01:00:03.55552 : Identifying Clusters, 2.836 mins elapsed.
## 2025-02-06 01:00:23.679975 : Identified 9 Clusters, 3.172 mins elapsed.
## 2025-02-06 01:00:23.702098 : Saving LSI Iteration, 3.172 mins elapsed.
## 2025-02-06 01:00:35.713982 : Creating Cluster Matrix on the total Group Features, 3.372 mins elapsed.
## 2025-02-06 01:00:50.354712 : Computing Variable Features, 3.616 mins elapsed.
## ###########
## 2025-02-06 01:00:50.475446 : Running LSI (4 of 4) on Variable Features, 3.618 mins elapsed.
## ###########
## 2025-02-06 01:00:50.49314 : Creating Partial Matrix, 3.619 mins elapsed.
## 2025-02-06 01:00:55.741873 : Computing LSI, 3.706 mins elapsed.
## 2025-02-06 01:01:13.678645 : Finished Running IterativeLSI, 4.005 mins elapsed.
```

Example 12 (unknown):
```unknown
reducedDims
```

Example 13 (unknown):
```unknown
ArchRProject
```

Example 14 (unknown):
```unknown
projHeme2@reducedDims
## List of length 2
## names(2): IterativeLSI IterativeLSI2
```

Example 15 (r):
```r
projHeme2@reducedDims
## List of length 2
## names(2): IterativeLSI IterativeLSI2
```

Example 16 (r):
```r
projHeme2@reducedDims
## List of length 2
## names(2): IterativeLSI IterativeLSI2
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_why-use-archr.html

**Contents:**
- 3.2 Why use ArchR?

There are multiple tools for single-cell ATAC-seq analysis out there so why should you use ArchR? At the time of publication, ArchR provided features and enabled analyses that other tools did not. Since publication, other tools have released similar functionalities. Nevertheless, we believe ArchR to be the most full-featured and user-friendly analysis pacakge for scATAC-seq and multi-omic data and we aim to continue to develop ArchR to maintain that.

In addition to offering a comprehensive set of analytical tools, ArchR is also faster and uses less memory than other available tools due to heavy optimization of the data structures and parallelization methods that form the basis of the ArchR software. When analyzing more than 70,000 cells, some tools require high-performance computing environments, exceeding 128 GB of available memory (OoM = out of memory). The below benchmarking plots are certainly out of date and represent our comparison at the time of publication but the general message remains the same - ArchR scales very well to large numbers of cells.

ArchR is designed to be used on a Unix-based laptop. For experiments of moderate size (fewer than 100,000 cells), ArchR is fast enough to perform ad hoc analysis and visualize results in real time, making it possible to interact with the data in a more in-depth and biologically meaningful way. Of course, for higher cell numbers or for users that prefer server-based analysis, ArchR provides fascile export of plots and projects that can be downloaded and used after generation on a server.

Currently, ArchR is not supported to run on Windows.

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_pairwise-testing-between-groups.html

**Contents:**
- 13.3 Pairwise Testing Between Groups

Marker feature identification is a very specific type of differential test. However, ArchR also enables standard differential testing using the same getMarkerFeatures() function. The trick is to set useGroups to one of the two cell groups and bgdGroups to the other cell group. This performs a differential test between the two provided groups. To be explicitly clear, the cell groups here are user-defined. They can be anything that fits your application. All you need to do is add a new column to cellColData that defines the groups that you would like to compare. In all differential tests, the peaks that are higher in the group passed to useGroups will have positive fold change values while the peaks that are higher in the group passed to bgdGroups will have negative fold change values.

Here we perform a pairwise test between the “Erythroid” cell group and the “Progenitor” cell group.

We can then plot an MA or Volcano plot using the plotMarkers() function. We indicate an MA plot using plotAs = "MA".

Similarly, we plot a volvano plot using plotAs = "Volcano".

To save an editable vectorized version of these plots, we use the plotPDF() function.

We will continue this differential analysis in the next chapter by looking for motif enrichments in our differentially accessible peaks.

**Examples:**

Example 1 (unknown):
```unknown
getMarkerFeatures()
```

Example 2 (unknown):
```unknown
cellColData
```

Example 3 (unknown):
```unknown
markerTest <- getMarkerFeatures(
  ArchRProj = projHeme5, 
  useMatrix = "PeakMatrix",
  groupBy = "Clusters2",
  testMethod = "wilcoxon",
  bias = c("TSSEnrichment", "log10(nFrags)"),
  useGroups = "Erythroid",
  bgdGroups = "Progenitor"
)
## ArchR logging to : ArchRLogs/ArchR-getMarkerFeatures-95d9ff6a-Date-2025-02-06_Time-02-06-40.904042.log
## If there is an issue, please report to github with logFile!
## MatrixClass = Sparse.Integer.Matrix
## 2025-02-06 02:06:41.854939 : Matching Known Biases, 0.005 mins elapsed.
## 2025-02-06 02:06:45.587969 : Computing Pairwise Tests (1 of 1), 0.067 mins elapsed.
## Pairwise Test Erythroid : Seqnames chr1
## Pairwise Test Erythroid : Seqnames chr10
## Pairwise Test Erythroid : Seqnames chr11
## Pairwise Test Erythroid : Seqnames chr12
## Pairwise Test Erythroid : Seqnames chr13
## Pairwise Test Erythroid : Seqnames chr14
## Pairwise Test Erythroid : Seqnames chr15
## Pairwise Test Erythroid : Seqnames chr16
## Pairwise Test Erythroid : Seqnames chr17
## Pairwise Test Erythroid : Seqnames chr18
## Pairwise Test Erythroid : Seqnames chr19
## Pairwise Test Erythroid : Seqnames chr2
## Pairwise Test Erythroid : Seqnames chr20
## Pairwise Test Erythroid : Seqnames chr21
## Pairwise Test Erythroid : Seqnames chr22
## Pairwise Test Erythroid : Seqnames chr3
## Pairwise Test Erythroid : Seqnames chr4
## Pairwise Test Erythroid : Seqnames chr5
## Pairwise Test Erythroid : Seqnames chr6
## Pairwise Test Erythroid : Seqnames chr7
## Pairwise Test Erythroid : Seqnames chr8
## Pairwise Test Erythroid : Seqnames chr9
## Pairwise Test Erythroid : Seqnames chrX
## ###########
## 2025-02-06 02:07:55.862192 : Completed Pairwise Tests, 1.238 mins elapsed.
## ###########
## ArchR logging successful to : ArchRLogs/ArchR-getMarkerFeatures-95d9ff6a-Date-2025-02-06_Time-02-06-40.904042.log
```

Example 4 (r):
```r
markerTest <- getMarkerFeatures(
  ArchRProj = projHeme5, 
  useMatrix = "PeakMatrix",
  groupBy = "Clusters2",
  testMethod = "wilcoxon",
  bias = c("TSSEnrichment", "log10(nFrags)"),
  useGroups = "Erythroid",
  bgdGroups = "Progenitor"
)
## ArchR logging to : ArchRLogs/ArchR-getMarkerFeatures-95d9ff6a-Date-2025-02-06_Time-02-06-40.904042.log
## If there is an issue, please report to github with logFile!
## MatrixClass = Sparse.Integer.Matrix
## 2025-02-06 02:06:41.854939 : Matching Known Biases, 0.005 mins elapsed.
## 2025-02-06 02:06:45.587969 : Computing Pairwise Tests (1 of 1), 0.067 mins elapsed.
## Pairwise Test Erythroid : Seqnames chr1
## Pairwise Test Erythroid : Seqnames chr10
## Pairwise Test Erythroid : Seqnames chr11
## Pairwise Test Erythroid : Seqnames chr12
## Pairwise Test Erythroid : Seqnames chr13
## Pairwise Test Erythroid : Seqnames chr14
## Pairwise Test Erythroid : Seqnames chr15
## Pairwise Test Erythroid : Seqnames chr16
## Pairwise Test Erythroid : Seqnames chr17
## Pairwise Test Erythroid : Seqnames chr18
## Pairwise Test Erythroid : Seqnames chr19
## Pairwise Test Erythroid : Seqnames chr2
## Pairwise Test Erythroid : Seqnames chr20
## Pairwise Test Erythroid : Seqnames chr21
## Pairwise Test Erythroid : Seqnames chr22
## Pairwise Test Erythroid : Seqnames chr3
## Pairwise Test Erythroid : Seqnames chr4
## Pairwise Test Erythroid : Seqnames chr5
## Pairwise Test Erythroid : Seqnames chr6
## Pairwise Test Erythroid : Seqnames chr7
## Pairwise Test Erythroid : Seqnames chr8
## Pairwise Test Erythroid : Seqnames chr9
## Pairwise Test Erythroid : Seqnames chrX
## ###########
## 2025-02-06 02:07:55.862192 : Completed Pairwise Tests, 1.238 mins elapsed.
## ###########
## ArchR logging successful to : ArchRLogs/ArchR-getMarkerFeatures-95d9ff6a-Date-2025-02-06_Time-02-06-40.904042.log
```

Example 5 (r):
```r
markerTest <- getMarkerFeatures(
  ArchRProj = projHeme5, 
  useMatrix = "PeakMatrix",
  groupBy = "Clusters2",
  testMethod = "wilcoxon",
  bias = c("TSSEnrichment", "log10(nFrags)"),
  useGroups = "Erythroid",
  bgdGroups = "Progenitor"
)
## ArchR logging to : ArchRLogs/ArchR-getMarkerFeatures-95d9ff6a-Date-2025-02-06_Time-02-06-40.904042.log
## If there is an issue, please report to github with logFile!
## MatrixClass = Sparse.Integer.Matrix
## 2025-02-06 02:06:41.854939 : Matching Known Biases, 0.005 mins elapsed.
## 2025-02-06 02:06:45.587969 : Computing Pairwise Tests (1 of 1), 0.067 mins elapsed.
## Pairwise Test Erythroid : Seqnames chr1
## Pairwise Test Erythroid : Seqnames chr10
## Pairwise Test Erythroid : Seqnames chr11
## Pairwise Test Erythroid : Seqnames chr12
## Pairwise Test Erythroid : Seqnames chr13
## Pairwise Test Erythroid : Seqnames chr14
## Pairwise Test Erythroid : Seqnames chr15
## Pairwise Test Erythroid : Seqnames chr16
## Pairwise Test Erythroid : Seqnames chr17
## Pairwise Test Erythroid : Seqnames chr18
## Pairwise Test Erythroid : Seqnames chr19
## Pairwise Test Erythroid : Seqnames chr2
## Pairwise Test Erythroid : Seqnames chr20
## Pairwise Test Erythroid : Seqnames chr21
## Pairwise Test Erythroid : Seqnames chr22
## Pairwise Test Erythroid : Seqnames chr3
## Pairwise Test Erythroid : Seqnames chr4
## Pairwise Test Erythroid : Seqnames chr5
## Pairwise Test Erythroid : Seqnames chr6
## Pairwise Test Erythroid : Seqnames chr7
## Pairwise Test Erythroid : Seqnames chr8
## Pairwise Test Erythroid : Seqnames chr9
## Pairwise Test Erythroid : Seqnames chrX
## ###########
## 2025-02-06 02:07:55.862192 : Completed Pairwise Tests, 1.238 mins elapsed.
## ###########
## ArchR logging successful to : ArchRLogs/ArchR-getMarkerFeatures-95d9ff6a-Date-2025-02-06_Time-02-06-40.904042.log
```

Example 6 (unknown):
```unknown
plotMarkers()
```

Example 7 (unknown):
```unknown
plotAs = "MA"
```

Example 8 (unknown):
```unknown
pma <- plotMarkers(seMarker = markerTest, name = "Erythroid", cutOff = "FDR <= 0.1 & abs(Log2FC) >= 1", plotAs = "MA")
pma
## Warning: Removed 64 rows containing missing values or values outside the scale
## range (`geom_point_rast()`).
```

Example 9 (r):
```r
pma <- plotMarkers(seMarker = markerTest, name = "Erythroid", cutOff = "FDR <= 0.1 & abs(Log2FC) >= 1", plotAs = "MA")
pma
## Warning: Removed 64 rows containing missing values or values outside the scale
## range (`geom_point_rast()`).
```

Example 10 (r):
```r
pma <- plotMarkers(seMarker = markerTest, name = "Erythroid", cutOff = "FDR <= 0.1 & abs(Log2FC) >= 1", plotAs = "MA")
pma
## Warning: Removed 64 rows containing missing values or values outside the scale
## range (`geom_point_rast()`).
```

Example 11 (unknown):
```unknown
plotAs = "Volcano"
```

Example 12 (unknown):
```unknown
pv <- plotMarkers(seMarker = markerTest, name = "Erythroid", cutOff = "FDR <= 0.1 & abs(Log2FC) >= 1", plotAs = "Volcano")
pv
## Warning: Removed 64 rows containing missing values or values outside the scale
## range (`geom_point_rast()`).
```

Example 13 (r):
```r
pv <- plotMarkers(seMarker = markerTest, name = "Erythroid", cutOff = "FDR <= 0.1 & abs(Log2FC) >= 1", plotAs = "Volcano")
pv
## Warning: Removed 64 rows containing missing values or values outside the scale
## range (`geom_point_rast()`).
```

Example 14 (r):
```r
pv <- plotMarkers(seMarker = markerTest, name = "Erythroid", cutOff = "FDR <= 0.1 & abs(Log2FC) >= 1", plotAs = "Volcano")
pv
## Warning: Removed 64 rows containing missing values or values outside the scale
## range (`geom_point_rast()`).
```

Example 15 (unknown):
```unknown
plotPDF(pma, pv, name = "Erythroid-vs-Progenitor-Markers-MA-Volcano", width = 5, height = 5, ArchRProj = projHeme5, addDOC = FALSE)
## Plotting Ggplot!
## Plotting Ggplot!
```

Example 16 (r):
```r
plotPDF(pma, pv, name = "Erythroid-vs-Progenitor-Markers-MA-Volcano", width = 5, height = 5, ArchRProj = projHeme5, addDOC = FALSE)
## Plotting Ggplot!
## Plotting Ggplot!
```

Example 17 (r):
```r
plotPDF(pma, pv, name = "Erythroid-vs-Progenitor-Markers-MA-Volcano", width = 5, height = 5, ArchRProj = projHeme5, addDOC = FALSE)
## Plotting Ggplot!
## Plotting Ggplot!
```

---

## ArchR: Robust and scaleable analysis of single-cell chromatin accessibility data.

**URL:** http://127.0.0.1:9000/archr_scrape/bookdown/bookdown_testing-your-archr-installation.html

**Contents:**
- Chapter 23 Testing Your ArchR Installation

To provide a system for testing a wide array of ArchR’s functionalities, we use testthat. This essentially automates testing ArchR functions by running the code present in the examples section of each function. Below is an example workflow for how to do this. These tests are run at the time each new stable release is created, using the version of R and the provided renv lockfile that accompanies each stable release. We would not expect you to encounter errors during this testing process if you are using the suggested version of R and the provided renv environment for the given release.

Note that we run these tests outside of RStudio, in the R terminal, because of issues that appear to be related to long file paths that are created during testing. So in our hands, these tests do not work when run in RStudio. Instead, if you navigate to the directory where your renv project was initiated and you launch R, it will automatically load your renv environment and you can run the tests from the terminal.

First, we will load ArchR and devtools.

Because we will be creating Arrow Files during this process, we need to ensure that HDF5 file locking is handled correctly. On the system where this code is run to create this manual, we use locking = TRUE but this may be different on your system. See the chapter on Getting Started with ArchR for more information. We will also set our seed here for reproducibility.

We will start by creating a directory in which to perform all testing.

Then we will download and unzip the full ArchR package code corresponding to the branch that we want to test. We increase the timeout option to give the system enough time to download the full package.

For reasons that aren’t necessary to explain, we need to remove the configure file from the package directory before starting the tests.

Lastly, we run devtools::test() to perform all tests.

With a working installation of ArchR, one should not encounter any errors during this process. If errors are indeed encountered, please see the chapter on Using renv to manage dependencies for aid in establishing a working environment.

**Examples:**

Example 1 (unknown):
```unknown
library(ArchR)
library(devtools)
```

Example 2 (r):
```r
library(ArchR)
library(devtools)
```

Example 3 (r):
```r
library(ArchR)
library(devtools)
```

Example 4 (unknown):
```unknown
locking = TRUE
```

Example 5 (unknown):
```unknown
addArchRLocking(locking = TRUE)
set.seed(1)
```

Example 6 (r):
```r
addArchRLocking(locking = TRUE)
set.seed(1)
```

Example 7 (r):
```r
addArchRLocking(locking = TRUE)
set.seed(1)
```

Example 8 (unknown):
```unknown
dir_test <- "ArchRTests"
dir.create(dir_test, showWarnings = FALSE)
```

Example 9 (r):
```r
dir_test <- "ArchRTests"
dir.create(dir_test, showWarnings = FALSE)
```

Example 10 (r):
```r
dir_test <- "ArchRTests"
dir.create(dir_test, showWarnings = FALSE)
```

Example 11 (unknown):
```unknown
branch <- "master"
options(timeout = 999)
download.file(url = paste0("https://github.com/GreenleafLab/ArchR/archive/refs/heads/",branch,".zip"), destfile = file.path(dir_test,paste0("ArchR-",branch,".zip")))
unzip(zipfile = file.path(dir_test,paste0("ArchR-",branch,".zip")), exdir = dir_test)
```

Example 12 (r):
```r
branch <- "master"
options(timeout = 999)
download.file(url = paste0("https://github.com/GreenleafLab/ArchR/archive/refs/heads/",branch,".zip"), destfile = file.path(dir_test,paste0("ArchR-",branch,".zip")))
unzip(zipfile = file.path(dir_test,paste0("ArchR-",branch,".zip")), exdir = dir_test)
```

Example 13 (r):
```r
branch <- "master"
options(timeout = 999)
download.file(url = paste0("https://github.com/GreenleafLab/ArchR/archive/refs/heads/",branch,".zip"), destfile = file.path(dir_test,paste0("ArchR-",branch,".zip")))
unzip(zipfile = file.path(dir_test,paste0("ArchR-",branch,".zip")), exdir = dir_test)
```

Example 14 (unknown):
```unknown
file.remove(file.path(dir_test,paste0("ArchR-",branch),"configure"))
```

Example 15 (r):
```r
file.remove(file.path(dir_test,paste0("ArchR-",branch),"configure"))
```

Example 16 (r):
```r
file.remove(file.path(dir_test,paste0("ArchR-",branch),"configure"))
```

Example 17 (unknown):
```unknown
devtools::test()
```

Example 18 (unknown):
```unknown
devtools::test(pkg = file.path(dir_test,paste0("ArchR-",branch,"/")))
```

Example 19 (r):
```r
devtools::test(pkg = file.path(dir_test,paste0("ArchR-",branch,"/")))
```

Example 20 (r):
```r
devtools::test(pkg = file.path(dir_test,paste0("ArchR-",branch,"/")))
```

---
