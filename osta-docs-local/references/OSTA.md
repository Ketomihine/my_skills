# Osta-Docs-Local - Osta

**Pages:** 40

---

## 23 Workflow: Xenium – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/img-workflow-xenium.html

**Contents:**
- Table of contents
- 23 Workflow: Xenium
- 23.1 Preamble
  - 23.1.1 Introduction
  - 23.1.2 Dependencies
- 23.2 Quality control
- 23.3 Processing
- 23.4 Annotation
  - 23.4.1 Unsupervised
  - 23.4.2 Supervised
  - 23.4.3 Comparison
- 23.5 Downstream
  - 23.5.1 Marker genes
- 23.6 Appendix
  - References

In this demo, we will analyze a 313-plex Xenium dataset on human breast cancer tissue (Janesick et al. 2023). Following very basic quality control and preprocessing, we will perform both (non-spatial) unsupervised clustering as well as fully supervised label-transfer based on scRNA-seq reference data, and then compare the obtained cluster assignments to those provided by the authors.

Before proceeding to exclude any cells from downstream analyses, let’s first visualize the cells deemed to be of low quality in space alongside the underlying quality control metrics (total counts and detected features):

For the sake of runtime, we will perform downstream analyses only on a square crop of the tissue, defined by the following px coordinates:

Cropping to this region, we retain fewer than 90,000 cells:

Next, we’ll log-normalize counts by area, and perform principal component analysis (PCA) on all 422 RNA targets:

Let’s visualize the expression of some genes in space; e.g., PIGR, IGHG3 and CEACAM6, which should mark epithelial, plasma and tumor cells, respectively:

For comparison, we annotate the Xenium data using a label transfer approach, SingleR, which relies on labeled scRNA-seq data to compute references profiles and transfers labels based on the rank correlation between observed (here, Xenium) and reference (scRNA-seq) expression profiles.

First, we retrieve a matching (Chromium) scRNA-seq dataset, which includes low- (Level1) and high-resolution (Level2) annotations of cells into 9 and 31 subpopulations, respectively:

Here, we run SingleR using Level2 (high-resolution) annotations and with argument aggr.ref=TRUE, such that reference profiles will be aggregated (per cluster) prior to annotation. In this way, every Xenium cell will be assigned a label based on which pseudo-bulk scRNA-seq profile represents the best match.

Based on these predictions, we can also propagate Level1 (low-resolution) annotations:

Simplifying further, we can group cells into different compartments, namely, (malignant) tumor, immune, epithelial and stromal cells; we’ll see below that visualizing cells in this way nicely captures the general tissue structure.

Tabulating the cluster assignments between Leiden (unsupervised) and SingleR (supervised), we can observe overall high concordance; i.e., most clusters have a one-to-one mapping between both approaches. However, some subpopulations are split between clusters; e.g., cells labeled as cluster fibroblasts, endothelia and smooth muscle cells by SingleR tend to intermix in the Leiden clusters. This is not unexpected, given that these are all stromal subpopulations with comparatively similar transcriptional profiles. (Note that we are observing a mere fraction of the whole transcriptome with the Xenium panel employed here.)

Below, we test for differential expression between Level1 clusters, and visualize selected markers as a heatmap of (z-scaled) average expression. It’s comforting to see that we pick up on many classics, e.g., endothelia are marked by VWF and PECAM1, T cells by CD2 and TRAC, etc.

**Examples:**

Example 1 (unknown):
```unknown
library(dplyr)
library(tidyr)
library(scran)
library(igraph)
library(scater)
library(scuttle)
library(SingleR)
library(ggplot2)
library(patchwork)
library(OSTA.data)
library(BayesSpace)
library(BiocParallel)
library(DropletUtils)
library(SpatialExperiment)
library(SpatialExperimentIO)
# set parallelization
bp <- MulticoreParam(4)
# set seed for random number generation
# in order to make results reproducible
set.seed(112358)
```

Example 2 (r):
```r
library(dplyr)
library(tidyr)
library(scran)
library(igraph)
library(scater)
library(scuttle)
library(SingleR)
library(ggplot2)
library(patchwork)
library(OSTA.data)
library(BayesSpace)
library(BiocParallel)
library(DropletUtils)
library(SpatialExperiment)
library(SpatialExperimentIO)
# set parallelization
bp <- MulticoreParam(4)
# set seed for random number generation
# in order to make results reproducible
set.seed(112358)
```

Example 3 (r):
```r
library(dplyr)
library(tidyr)
library(scran)
library(igraph)
library(scater)
library(scuttle)
library(SingleR)
library(ggplot2)
library(patchwork)
library(OSTA.data)
library(BayesSpace)
library(BiocParallel)
library(DropletUtils)
library(SpatialExperiment)
library(SpatialExperimentIO)
# set parallelization
bp <- MulticoreParam(4)
# set seed for random number generation
# in order to make results reproducible
set.seed(112358)
```

Example 4 (python):
```python
# retrieve dataset from OSF repository
id <- "Xenium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
(spe <- readXeniumSXE(td))
```

Example 5 (r):
```r
# retrieve dataset from OSF repository
id <- "Xenium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
(spe <- readXeniumSXE(td))
```

Example 6 (r):
```r
# retrieve dataset from OSF repository
id <- "Xenium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
(spe <- readXeniumSXE(td))
```

Example 7 (python):
```python
##  class: SpatialExperiment 
##  dim: 422 340837 
##  metadata(4): experiment.xenium transcripts cell_boundaries
##    nucleus_boundaries
##  assays(1): counts
##  rownames(422): ABCC8 ACP5 ... WFDC2 XCL2
##  rowData names(3): ID Symbol Type
##  colnames(340837): aaaadaba-1 aaaadgga-1 ... oikdmkkf-1 oikeebja-1
##  colData names(10): cell_id transcript_counts ... nucleus_area
##    sample_id
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(3): NegControlProbe UnassignedCodeword
##    NegControlCodeword
##  spatialCoords names(2) : x_centroid y_centroid
##  imgData names(0):
```

Example 8 (python):
```python
##  class: SpatialExperiment 
##  dim: 422 340837 
##  metadata(4): experiment.xenium transcripts cell_boundaries
##    nucleus_boundaries
##  assays(1): counts
##  rownames(422): ABCC8 ACP5 ... WFDC2 XCL2
##  rowData names(3): ID Symbol Type
##  colnames(340837): aaaadaba-1 aaaadgga-1 ... oikdmkkf-1 oikeebja-1
##  colData names(10): cell_id transcript_counts ... nucleus_area
##    sample_id
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(3): NegControlProbe UnassignedCodeword
##    NegControlCodeword
##  spatialCoords names(2) : x_centroid y_centroid
##  imgData names(0):
```

Example 9 (unknown):
```unknown
.plt_xy <- \(spe, col) {
    df <- data.frame(colData(spe), spatialCoords(spe))
    aes <- if (is.numeric(df[[col]])) {
        theme(
            legend.key.height=unit(1, "lines"), 
            legend.key.width=unit(0.5, "lines"))
    } else {
        list(
            theme(legend.key.size=unit(0, "lines")),
            guides(col=guide_legend(override.aes=list(alpha=1, size=2))))
    }
    ggplot(df, aes(x_centroid, y_centroid, col=.data[[col]])) +
        coord_equal() + theme_void() + aes +
        geom_point(stroke=0, size=1/3)
}
```

Example 10 (r):
```r
.plt_xy <- \(spe, col) {
    df <- data.frame(colData(spe), spatialCoords(spe))
    aes <- if (is.numeric(df[[col]])) {
        theme(
            legend.key.height=unit(1, "lines"), 
            legend.key.width=unit(0.5, "lines"))
    } else {
        list(
            theme(legend.key.size=unit(0, "lines")),
            guides(col=guide_legend(override.aes=list(alpha=1, size=2))))
    }
    ggplot(df, aes(x_centroid, y_centroid, col=.data[[col]])) +
        coord_equal() + theme_void() + aes +
        geom_point(stroke=0, size=1/3)
}
```

Example 11 (r):
```r
.plt_xy <- \(spe, col) {
    df <- data.frame(colData(spe), spatialCoords(spe))
    aes <- if (is.numeric(df[[col]])) {
        theme(
            legend.key.height=unit(1, "lines"), 
            legend.key.width=unit(0.5, "lines"))
    } else {
        list(
            theme(legend.key.size=unit(0, "lines")),
            guides(col=guide_legend(override.aes=list(alpha=1, size=2))))
    }
    ggplot(df, aes(x_centroid, y_centroid, col=.data[[col]])) +
        coord_equal() + theme_void() + aes +
        geom_point(stroke=0, size=1/3)
}
```

Example 12 (python):
```python
# compute cell-level QC metrics
spe <- addPerCellQCMetrics(spe)
# identify low-quality cells by thresholding on
# median absolute deviation (MAD) from the median
ol <- perCellQCFilters(spe)
# tabulate # and % of cells discarded 
# due to few counts/detected features
data.frame(
    check.names=FALSE,
    `#`=apply(ol, 2, sum), 
    `%`=round(100*apply(ol, 2, mean), 2))
```

Example 13 (r):
```r
# compute cell-level QC metrics
spe <- addPerCellQCMetrics(spe)
# identify low-quality cells by thresholding on
# median absolute deviation (MAD) from the median
ol <- perCellQCFilters(spe)
# tabulate # and % of cells discarded 
# due to few counts/detected features
data.frame(
    check.names=FALSE,
    `#`=apply(ol, 2, sum), 
    `%`=round(100*apply(ol, 2, mean), 2))
```

Example 14 (r):
```r
# compute cell-level QC metrics
spe <- addPerCellQCMetrics(spe)
# identify low-quality cells by thresholding on
# median absolute deviation (MAD) from the median
ol <- perCellQCFilters(spe)
# tabulate # and % of cells discarded 
# due to few counts/detected features
data.frame(
    check.names=FALSE,
    `#`=apply(ol, 2, sum), 
    `%`=round(100*apply(ol, 2, mean), 2))
```

Example 15 (unknown):
```unknown
##                     #    %
##  low_lib_size    8374 2.46
##  low_n_features 15313 4.49
##  discard        15313 4.49
```

Example 16 (unknown):
```unknown
##                     #    %
##  low_lib_size    8374 2.46
##  low_n_features 15313 4.49
##  discard        15313 4.49
```

Example 17 (unknown):
```unknown
spe$ol <- ol$discard
.plt_xy(spe, "sum") +  
    scale_color_viridis_c(
        "# counts", 
        trans="log1p",
        breaks=range(spe$sum), 
        labels=c("low", "high")) +
.plt_xy(spe, "detected") +
    scale_color_viridis_c(
        "# features", 
        breaks=range(spe$detected), 
        labels=c("low", "high")) +
.plt_xy(spe[, order(spe$ol)], "ol") + 
    scale_color_manual(
        "low-quality",
        labels=c("no", "yes"),
        values=c("lavender", "purple"))
```

Example 18 (r):
```r
spe$ol <- ol$discard
.plt_xy(spe, "sum") +  
    scale_color_viridis_c(
        "# counts", 
        trans="log1p",
        breaks=range(spe$sum), 
        labels=c("low", "high")) +
.plt_xy(spe, "detected") +
    scale_color_viridis_c(
        "# features", 
        breaks=range(spe$detected), 
        labels=c("low", "high")) +
.plt_xy(spe[, order(spe$ol)], "ol") + 
    scale_color_manual(
        "low-quality",
        labels=c("no", "yes"),
        values=c("lavender", "purple"))
```

Example 19 (r):
```r
spe$ol <- ol$discard
.plt_xy(spe, "sum") +  
    scale_color_viridis_c(
        "# counts", 
        trans="log1p",
        breaks=range(spe$sum), 
        labels=c("low", "high")) +
.plt_xy(spe, "detected") +
    scale_color_viridis_c(
        "# features", 
        breaks=range(spe$detected), 
        labels=c("low", "high")) +
.plt_xy(spe[, order(spe$ol)], "ol") + 
    scale_color_manual(
        "low-quality",
        labels=c("no", "yes"),
        values=c("lavender", "purple"))
```

Example 20 (unknown):
```unknown
# discard low-quality cells
ncol(spe <- spe[, !ol$discard])
```

Example 21 (r):
```r
# discard low-quality cells
ncol(spe <- spe[, !ol$discard])
```

Example 22 (r):
```r
# discard low-quality cells
ncol(spe <- spe[, !ol$discard])
```

Example 23 (unknown):
```unknown
##  [1] 325524
```

Example 24 (unknown):
```unknown
##  [1] 325524
```

Example 25 (unknown):
```unknown
box <- list(xmin=2e3, xmax=5e3, ymin=1e3, ymax=4e3)
```

Example 26 (r):
```r
box <- list(xmin=2e3, xmax=5e3, ymin=1e3, ymax=4e3)
```

Example 27 (r):
```r
box <- list(xmin=2e3, xmax=5e3, ymin=1e3, ymax=4e3)
```

Example 28 (unknown):
```unknown
xy <- spatialCoords(spe)
i <- 
    xy[, 1] > box$xmin &
    xy[, 1] < box$xmax &
    xy[, 2] > box$ymin &
    xy[, 2] < box$ymax 
ncol(sub <- spe[, i])
```

Example 29 (r):
```r
xy <- spatialCoords(spe)
i <- 
    xy[, 1] > box$xmin &
    xy[, 1] < box$xmax &
    xy[, 2] > box$ymin &
    xy[, 2] < box$ymax 
ncol(sub <- spe[, i])
```

Example 30 (r):
```r
xy <- spatialCoords(spe)
i <- 
    xy[, 1] > box$xmin &
    xy[, 1] < box$xmax &
    xy[, 2] > box$ymin &
    xy[, 2] < box$ymax 
ncol(sub <- spe[, i])
```

Example 31 (unknown):
```unknown
##  [1] 88863
```

Example 32 (unknown):
```unknown
##  [1] 88863
```

Example 33 (unknown):
```unknown
df <- data.frame(xy, i)
p <- ggplot(df, 
    aes(x_centroid, y_centroid)) +
    coord_equal() + theme_void() + 
    theme(legend.position="none")
p + geom_point(aes(col=i), stroke=0, size=0.1) |
p + geom_point(data=df[i, ], stroke=0, size=0.2)
```

Example 34 (r):
```r
df <- data.frame(xy, i)
p <- ggplot(df, 
    aes(x_centroid, y_centroid)) +
    coord_equal() + theme_void() + 
    theme(legend.position="none")
p + geom_point(aes(col=i), stroke=0, size=0.1) |
p + geom_point(data=df[i, ], stroke=0, size=0.2)
```

Example 35 (r):
```r
df <- data.frame(xy, i)
p <- ggplot(df, 
    aes(x_centroid, y_centroid)) +
    coord_equal() + theme_void() + 
    theme(legend.position="none")
p + geom_point(aes(col=i), stroke=0, size=0.1) |
p + geom_point(data=df[i, ], stroke=0, size=0.2)
```

Example 36 (unknown):
```unknown
# cell area-based normalization
logcounts(sub) <- sweep(assay(sub), 2, sub$cell_area, `/`)
# principal component analysis
sub <- runPCA(sub) #, BPPARAM=bp)
```

Example 37 (r):
```r
# cell area-based normalization
logcounts(sub) <- sweep(assay(sub), 2, sub$cell_area, `/`)
# principal component analysis
sub <- runPCA(sub) #, BPPARAM=bp)
```

Example 38 (r):
```r
# cell area-based normalization
logcounts(sub) <- sweep(assay(sub), 2, sub$cell_area, `/`)
# principal component analysis
sub <- runPCA(sub) #, BPPARAM=bp)
```

Example 39 (unknown):
```unknown
gs <- c("PIGR", "IGHG3", "CEACAM6")
es <- scale(logcounts(sub))
es <- t(as.matrix(es[gs, ]))
colData(sub) <- cbind(colData(sub), es)
ps <- lapply(gs, \(.) .plt_xy(sub, .) + ggtitle(.))
wrap_plots(ps, nrow=1) &
    scale_color_gradientn(NULL, 
        labels=c("low", "high"), 
        colors=rev(hcl.colors(9, "PuRd")),
        limits=rng, breaks=rng <- range(es)) & 
    theme(plot.title=element_text(hjust=0.5))
```

Example 40 (r):
```r
gs <- c("PIGR", "IGHG3", "CEACAM6")
es <- scale(logcounts(sub))
es <- t(as.matrix(es[gs, ]))
colData(sub) <- cbind(colData(sub), es)
ps <- lapply(gs, \(.) .plt_xy(sub, .) + ggtitle(.))
wrap_plots(ps, nrow=1) &
    scale_color_gradientn(NULL, 
        labels=c("low", "high"), 
        colors=rev(hcl.colors(9, "PuRd")),
        limits=rng, breaks=rng <- range(es)) & 
    theme(plot.title=element_text(hjust=0.5))
```

Example 41 (r):
```r
gs <- c("PIGR", "IGHG3", "CEACAM6")
es <- scale(logcounts(sub))
es <- t(as.matrix(es[gs, ]))
colData(sub) <- cbind(colData(sub), es)
ps <- lapply(gs, \(.) .plt_xy(sub, .) + ggtitle(.))
wrap_plots(ps, nrow=1) &
    scale_color_gradientn(NULL, 
        labels=c("low", "high"), 
        colors=rev(hcl.colors(9, "PuRd")),
        limits=rng, breaks=rng <- range(es)) & 
    theme(plot.title=element_text(hjust=0.5))
```

Example 42 (unknown):
```unknown
# shared nearest-neighbor (SNN) graph based on 
# cell-to-cell Jaccard similarity in PC space
g <- buildSNNGraph(sub, use.dimred="PCA", type="jaccard", BPPARAM=bp)
# community detection using Leiden algorithm
k <- cluster_leiden(g, objective_function="modularity", resolution=0.7)
table(sub$Leiden <- factor(. <- k$membership, labels=letters[seq_along(unique(.))]))
```

Example 43 (r):
```r
# shared nearest-neighbor (SNN) graph based on 
# cell-to-cell Jaccard similarity in PC space
g <- buildSNNGraph(sub, use.dimred="PCA", type="jaccard", BPPARAM=bp)
# community detection using Leiden algorithm
k <- cluster_leiden(g, objective_function="modularity", resolution=0.7)
table(sub$Leiden <- factor(. <- k$membership, labels=letters[seq_along(unique(.))]))
```

Example 44 (r):
```r
# shared nearest-neighbor (SNN) graph based on 
# cell-to-cell Jaccard similarity in PC space
g <- buildSNNGraph(sub, use.dimred="PCA", type="jaccard", BPPARAM=bp)
# community detection using Leiden algorithm
k <- cluster_leiden(g, objective_function="modularity", resolution=0.7)
table(sub$Leiden <- factor(. <- k$membership, labels=letters[seq_along(unique(.))]))
```

Example 45 (unknown):
```unknown
##  
##      a     b     c     d     e     f     g     h     i     j 
##   5853 30425  4105  7709  7409  3877 11252  6026  9937  2270
```

Example 46 (unknown):
```unknown
##  
##      a     b     c     d     e     f     g     h     i     j 
##   5853 30425  4105  7709  7409  3877 11252  6026  9937  2270
```

Example 47 (python):
```python
# retrieve dataset from OSF repository
id <- "Chromium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
# read into 'SingleCellExperiment'
sce <- read10xCounts(list.files(td, "h5$", full.names=TRUE))
cd <- read.csv(list.files(td, "cell_meta", full.names=TRUE))
colData(sce) <- cbind(colData(sce), cd[, -1])
table(sce$Level1) # tabulate low-res. labels
ncol(sce) # overall number of cells
```

Example 48 (r):
```r
# retrieve dataset from OSF repository
id <- "Chromium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
# read into 'SingleCellExperiment'
sce <- read10xCounts(list.files(td, "h5$", full.names=TRUE))
cd <- read.csv(list.files(td, "cell_meta", full.names=TRUE))
colData(sce) <- cbind(colData(sce), cd[, -1])
table(sce$Level1) # tabulate low-res. labels
ncol(sce) # overall number of cells
```

Example 49 (r):
```r
# retrieve dataset from OSF repository
id <- "Chromium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
# read into 'SingleCellExperiment'
sce <- read10xCounts(list.files(td, "h5$", full.names=TRUE))
cd <- read.csv(list.files(td, "cell_meta", full.names=TRUE))
colData(sce) <- cbind(colData(sce), cd[, -1])
table(sce$Level1) # tabulate low-res. labels
ncol(sce) # overall number of cells
```

Example 50 (unknown):
```unknown
##  
##                B cells           Endothelial            Fibroblast 
##                  33611                  7969                 28653 
##  Intestinal Epithelial               Myeloid              Neuronal 
##                  22763                 25105                  4199 
##            QC_Filtered         Smooth Muscle               T cells 
##                  19103                 43308                 29272 
##                  Tumor 
##                  65626 
##  [1] 279609
```

Example 51 (unknown):
```unknown
##  
##                B cells           Endothelial            Fibroblast 
##                  33611                  7969                 28653 
##  Intestinal Epithelial               Myeloid              Neuronal 
##                  22763                 25105                  4199 
##            QC_Filtered         Smooth Muscle               T cells 
##                  19103                 43308                 29272 
##                  Tumor 
##                  65626 
##  [1] 279609
```

Example 52 (unknown):
```unknown
aggr.ref=TRUE
```

Example 53 (python):
```python
# exclude cells deemed to be of low-quality
sce <- sce[, sce$QCFilter == "Keep"]
# subset cells from same patient
sce <- sce[, grepl("P2", sce$Patient)]
# realize count matrix
assay(sce) <- as(assay(sce), "dgCMatrix")
# log-library size normalization
sce <- logNormCounts(sce)
# restrict to Xenium targets
sce <- sce[rowData(sce)$ID %in% rowData(sub)$ID, ]
# set gene symbols as feature names
rownames(sce) <- rowData(sce)$Symbol
# perform label transfer at the single cell-level,
# using pseudo-bulk Chromium profiles as reference
res <- SingleR(
    test=sub, ref=sce, 
    labels=sce$Level2, 
    aggr.ref=TRUE, BPPARAM=bp)
sub$Level2 <- factor(res$pruned.labels)
```

Example 54 (r):
```r
# exclude cells deemed to be of low-quality
sce <- sce[, sce$QCFilter == "Keep"]
# subset cells from same patient
sce <- sce[, grepl("P2", sce$Patient)]
# realize count matrix
assay(sce) <- as(assay(sce), "dgCMatrix")
# log-library size normalization
sce <- logNormCounts(sce)
# restrict to Xenium targets
sce <- sce[rowData(sce)$ID %in% rowData(sub)$ID, ]
# set gene symbols as feature names
rownames(sce) <- rowData(sce)$Symbol
# perform label transfer at the single cell-level,
# using pseudo-bulk Chromium profiles as reference
res <- SingleR(
    test=sub, ref=sce, 
    labels=sce$Level2, 
    aggr.ref=TRUE, BPPARAM=bp)
sub$Level2 <- factor(res$pruned.labels)
```

Example 55 (r):
```r
# exclude cells deemed to be of low-quality
sce <- sce[, sce$QCFilter == "Keep"]
# subset cells from same patient
sce <- sce[, grepl("P2", sce$Patient)]
# realize count matrix
assay(sce) <- as(assay(sce), "dgCMatrix")
# log-library size normalization
sce <- logNormCounts(sce)
# restrict to Xenium targets
sce <- sce[rowData(sce)$ID %in% rowData(sub)$ID, ]
# set gene symbols as feature names
rownames(sce) <- rowData(sce)$Symbol
# perform label transfer at the single cell-level,
# using pseudo-bulk Chromium profiles as reference
res <- SingleR(
    test=sub, ref=sce, 
    labels=sce$Level2, 
    aggr.ref=TRUE, BPPARAM=bp)
sub$Level2 <- factor(res$pruned.labels)
```

Example 56 (unknown):
```unknown
idx <- match(sub$Level2, sce$Level2)
table(sub$Level1 <- factor(sce$Level1[idx]))
```

Example 57 (r):
```r
idx <- match(sub$Level2, sce$Level2)
table(sub$Level1 <- factor(sce$Level1[idx]))
```

Example 58 (r):
```r
idx <- match(sub$Level2, sce$Level2)
table(sub$Level1 <- factor(sce$Level1[idx]))
```

Example 59 (unknown):
```unknown
##  
##                B cells           Endothelial            Fibroblast 
##                   6375                  4799                 10136 
##  Intestinal Epithelial               Myeloid              Neuronal 
##                  11946                  7229                   418 
##          Smooth Muscle               T cells                 Tumor 
##                   4405                  5040                 38113
```

Example 60 (unknown):
```unknown
##  
##                B cells           Endothelial            Fibroblast 
##                   6375                  4799                 10136 
##  Intestinal Epithelial               Myeloid              Neuronal 
##                  11946                  7229                   418 
##          Smooth Muscle               T cells                 Tumor 
##                   4405                  5040                 38113
```

Example 61 (unknown):
```unknown
lab <- list(
    tum=c("Tumor"),
    epi=c("Intestinal Epithelial"),
    imm=c("B cells", "T cells", "Myeloid"),
    str=c("Endothelial", "Fibroblast", "Smooth Muscle"))
idx <- match(sub$Level1, unlist(lab))
lab <- rep.int(names(lab), sapply(lab, length))
table(sub$Level0 <- factor(lab[idx]))
```

Example 62 (r):
```r
lab <- list(
    tum=c("Tumor"),
    epi=c("Intestinal Epithelial"),
    imm=c("B cells", "T cells", "Myeloid"),
    str=c("Endothelial", "Fibroblast", "Smooth Muscle"))
idx <- match(sub$Level1, unlist(lab))
lab <- rep.int(names(lab), sapply(lab, length))
table(sub$Level0 <- factor(lab[idx]))
```

Example 63 (r):
```r
lab <- list(
    tum=c("Tumor"),
    epi=c("Intestinal Epithelial"),
    imm=c("B cells", "T cells", "Myeloid"),
    str=c("Endothelial", "Fibroblast", "Smooth Muscle"))
idx <- match(sub$Level1, unlist(lab))
lab <- rep.int(names(lab), sapply(lab, length))
table(sub$Level0 <- factor(lab[idx]))
```

Example 64 (unknown):
```unknown
##  
##    epi   imm   str   tum 
##  11946 18644 19340 38113
```

Example 65 (unknown):
```unknown
##  
##    epi   imm   str   tum 
##  11946 18644 19340 38113
```

Example 66 (unknown):
```unknown
# contingency table & number of clusters
round(100*prop.table(table(sub$Level1, sub$Leiden), 2), 1)
```

Example 67 (r):
```r
# contingency table & number of clusters
round(100*prop.table(table(sub$Level1, sub$Leiden), 2), 1)
```

Example 68 (r):
```r
# contingency table & number of clusters
round(100*prop.table(table(sub$Level1, sub$Leiden), 2), 1)
```

Example 69 (unknown):
```unknown
##                         
##                             a    b    c    d    e    f    g    h    i    j
##    B cells                2.0  0.0  0.0 75.0  3.2  1.2  0.5  2.3  0.1  0.0
##    Endothelial            1.1  0.0  0.1  2.3  3.7  1.5 35.1  4.7  0.1  0.0
##    Fibroblast             6.1  0.0  0.1  6.5 15.0 47.9 50.5 10.1  0.4  0.0
##    Intestinal Epithelial  0.2  0.1  0.1  0.2  0.9  0.0  0.1  7.4 92.2 99.3
##    Myeloid                4.6  0.1  0.3  5.5 65.6  1.1  1.3 22.7  1.4  0.1
##    Neuronal               0.1  0.0  0.0  0.4  0.7  0.1  0.3  1.7  1.9  0.1
##    Smooth Muscle          2.6  0.0  0.1  2.8  5.8 45.1 10.1 10.8  0.9  0.0
##    T cells               69.2  0.0  0.1  3.4  2.8  2.6  0.8  4.1  0.8  0.1
##    Tumor                 14.1 99.7 99.2  4.0  2.4  0.4  1.1 36.2  2.3  0.4
```

Example 70 (unknown):
```unknown
##                         
##                             a    b    c    d    e    f    g    h    i    j
##    B cells                2.0  0.0  0.0 75.0  3.2  1.2  0.5  2.3  0.1  0.0
##    Endothelial            1.1  0.0  0.1  2.3  3.7  1.5 35.1  4.7  0.1  0.0
##    Fibroblast             6.1  0.0  0.1  6.5 15.0 47.9 50.5 10.1  0.4  0.0
##    Intestinal Epithelial  0.2  0.1  0.1  0.2  0.9  0.0  0.1  7.4 92.2 99.3
##    Myeloid                4.6  0.1  0.3  5.5 65.6  1.1  1.3 22.7  1.4  0.1
##    Neuronal               0.1  0.0  0.0  0.4  0.7  0.1  0.3  1.7  1.9  0.1
##    Smooth Muscle          2.6  0.0  0.1  2.8  5.8 45.1 10.1 10.8  0.9  0.0
##    T cells               69.2  0.0  0.1  3.4  2.8  2.6  0.8  4.1  0.8  0.1
##    Tumor                 14.1 99.7 99.2  4.0  2.4  0.4  1.1 36.2  2.3  0.4
```

Example 71 (unknown):
```unknown
c(SingleR=nlevels(sub$Level1), Leiden=nlevels(sub$Leiden))
```

Example 72 (r):
```r
c(SingleR=nlevels(sub$Level1), Leiden=nlevels(sub$Leiden))
```

Example 73 (r):
```r
c(SingleR=nlevels(sub$Level1), Leiden=nlevels(sub$Leiden))
```

Example 74 (unknown):
```unknown
##  SingleR  Leiden 
##        9      10
```

Example 75 (unknown):
```unknown
##  SingleR  Leiden 
##        9      10
```

Example 76 (unknown):
```unknown
lapply(c("Leiden", "Level0", "Level1"), \(.) {
    pal <- if (. == "Level0") {
        c("gold", "cyan", "magenta", "black")
    } else {
        hcl.colors(nlevels(sub[[.]]), "Spectral")
    }
    .plt_xy(sub, .) + scale_color_manual(values=pal) 
}) |> wrap_plots()
```

Example 77 (r):
```r
lapply(c("Leiden", "Level0", "Level1"), \(.) {
    pal <- if (. == "Level0") {
        c("gold", "cyan", "magenta", "black")
    } else {
        hcl.colors(nlevels(sub[[.]]), "Spectral")
    }
    .plt_xy(sub, .) + scale_color_manual(values=pal) 
}) |> wrap_plots()
```

Example 78 (r):
```r
lapply(c("Leiden", "Level0", "Level1"), \(.) {
    pal <- if (. == "Level0") {
        c("gold", "cyan", "magenta", "black")
    } else {
        hcl.colors(nlevels(sub[[.]]), "Spectral")
    }
    .plt_xy(sub, .) + scale_color_manual(values=pal) 
}) |> wrap_plots()
```

Example 79 (unknown):
```unknown
# test for differential expression between clusters
mgs <- findMarkers(sub, groups=sub$Level1, direction="up")
# select top-ranked genes for every cluster
top <- unique(unlist(lapply(mgs, \(df) rownames(df)[df$Top <= 3])))
plotGroupedHeatmap(sub, 
    features=top, group="Level1", 
    scale=TRUE, center=TRUE, fontsize=6)
```

Example 80 (r):
```r
# test for differential expression between clusters
mgs <- findMarkers(sub, groups=sub$Level1, direction="up")
# select top-ranked genes for every cluster
top <- unique(unlist(lapply(mgs, \(df) rownames(df)[df$Top <= 3])))
plotGroupedHeatmap(sub, 
    features=top, group="Level1", 
    scale=TRUE, center=TRUE, fontsize=6)
```

Example 81 (r):
```r
# test for differential expression between clusters
mgs <- findMarkers(sub, groups=sub$Level1, direction="up")
# select top-ranked genes for every cluster
top <- unique(unlist(lapply(mgs, \(df) rownames(df)[df$Top <= 3])))
plotGroupedHeatmap(sub, 
    features=top, group="Level1", 
    scale=TRUE, center=TRUE, fontsize=6)
```

---

## 34 Spatial registration – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/crs-spatial-registration.html

**Contents:**
- Table of contents
- 34 Spatial registration
- 34.1 Preamble
  - 34.1.1 Introduction
  - 34.1.2 Dependencies
- 34.2 Alignment
  - 34.2.1 Image-based
  - 34.2.2 Omics-based
- 34.3 Reconstruction
- 34.4 Appendix
  - References

Spatial registation is defined as the task of mapping features or spatial locations of observations from a query to a reference assay (Friston et al. 1995; Lewis et al. 2021; Nitzan et al. 2019). Here, the reference is a spatially-resolved dataset whereas the query could be an assay with or without spatial resolution.

In this chapter, we demonstrate methods that are available in R/Bioconductor for aligning (or registering) spatially-resolved datasets, where the utility and function of the alignment method is defined by the modality of the query dataset.

We will touch upon two cases: (1) alignment, where both reference and query data are spatially resolved; and, (2) reconstruction, where spatial information is inferred from non-spatial data.

In this demo, we will use the Xenium data generated from a human breast cancer biopsy (Janesick et al. 2023), which is available from OSTA.data (see Chapter 6):

Spatial omic technologies often generate data modalities that capture morphological features of tissue sections as well as omic profiles of cells, spots or other types of observations. Localization of these profiles can also be defined in different units and even in different perspectives (i.e., coordinate systems). Image alignment and registration methods provide transformations to map spatial locations of observations from one coordinate system to another, thus allowing to transfer data across observations from identical tissue sections, adjacent sections, as well as sections with similar morphology and structure.

Strategies and approaches for aligning spatial omic assays differ depending on the modalility and/or instrument used to generate these data. These methods could be categorized into two classes, where some incorporate (i) the morphology of microscopy images (image registration) of reference and query data (Friston et al. 1995) and others that rely on the (ii) spatial locations of observations (cells or spots) and the distribution of omic profiles (omics coverage) (Kiessling and Kuppe 2024).

To facilitate alignment using images, we will showcase how to incorporate VoltRon to align a SpatialExperiment object of Xenium data with a post-Xenium hematoxylin and eosin (H&E) stain of the same tissue section.

The SpatialExperiment of the Xenium data does not include any images. To perform the spatial alignment via image registration, we first add an image of the corresponding DAPI staining to the object’s imgData.

The RBioFormats package can be used to read a specific resolution from multi-resolution ome.tiff image pyramids. Here, we choose the lowest resolution of the morphology_mip.ome.tif from the standard Xenium output. We also define the parameter (pixel-to-micron ratio) to scale the spatial coordinates of cells accordingly:

Before adding the selected DAPI image to the SpatialExperiment object, we first normalize the contrast to 1, and then save the image to a temporary .png file:

We can now add the DAPI channel to the SpatialExperiment object:

Let’s visualize the new DAPI image and overlay with cell centroids using ggspavis:

At this stage, one may use VoltRon (or another tool) in order to register the query spatial data onto the reference (in this example, query = cell centroids, reference = H&E staining).

The return value of VoltRon’s registerSpatialData() function includes an affine transformation matrix that may be used to register spatial coordinates:

An affine map is generally composed of a linear map (scaling and rotation) and a translation, and can be apply using basic matrix multiplication and vector addition, specifically:

\[\mathbf{y}=A\mathbf{x}+\mathbf{b}\]

where \(A\) denotes the linear map, \(b\) the translation, and \(\mathbf{x}\) and \(\mathbf{y}\) correspond to original and transformed coordinates, respectively.

In R, this translates to the following operations:

Now that the registered Xenium data and the post-Xenium H&E image have identical coordinate systems, we can add the H&E image directly to the registered SpatialExperiment object:

Again, we can visualize the registered Xenium cells on the H&E image:

A number of R/Python frameworks can be used to automatically or manually align microscopy images associated with spatial omic datasets. The Python modules could be used through R packages such as reticulate and basilisk.

STalign (Clifton et al. 2023) is a Python module that performs optimal transport across two sets of spatial coordinates with or without associated microscopy images. Rasterization of spatial coordinates could be performed when the one of either query and reference assay missing any background microscopy images with, e.g. H&E and/or DAPI staining.

spatialdata (Marconato et al. 2025) is a Python framework, maintained by the scverse consortium. Combined with the napari platform, spatialdata allows users to manually select landmark points before performing rigid alignment between two objects. Here we show the registration of Visium onto Xenium in napari:

Spatial alignment approaches that depend only on the spatial distribution of omic profiles are mostly available in Python frameworks which could be used in R through packages such as reticulate and basilisk.

We now move to the second case where the query dataset includes no spatial information, and where we instead would like to leverage spatially-resolved reference data in order to ‘reconstruct’ the spatial coordinates of query single cells.

Below we give a list of Python frameworks that reconstruct the spatial locations of single-cell profiles. Some of these methods could be used through R using packages such as reticulate and basilisk.

CeLEry (Zhang et al. 2023) incorporates a supervised deep neural network model to learn the relationship between spot/cell profiles of spatial omics data and associated localization information, and then uses this model to predict the localization of single cell profiles by using the scRNAseq data as input.

novosparc (Nitzan et al. 2019) utilizes optimal transport (OT) to find a probabilistic embedding between expression space and physical space of single cells that minimizes the discrepancy between the pairwise graph-based distances in both of these spaces.

SpaOTsc (Cang and Nie 2020) also reconstructs the spatial localization of single-cell profiles by solving an OT problem. Three distance matrices are calculated which are associated with the dissimilarities between spot/cell profiles within and across two datasets, where one is a scRNAseq and the other is a spatial omics dataset. The solution to the unbalanced and structured OT problems returns an OT plan for mapping single-cell profiles to spatial locations.

**Examples:**

Example 1 (unknown):
```unknown
library(ggspavis)
library(OSTA.data)
library(SpatialExperiment)
library(SpatialExperimentIO)
```

Example 2 (r):
```r
library(ggspavis)
library(OSTA.data)
library(SpatialExperiment)
library(SpatialExperimentIO)
```

Example 3 (r):
```r
library(ggspavis)
library(OSTA.data)
library(SpatialExperiment)
library(SpatialExperimentIO)
```

Example 4 (python):
```python
# retrieve dataset from OSF repo
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
# read into 'SpatialExperiment'
xen <- readXeniumSXE(td)
xen$sample_id <- "Xenium"
xen
```

Example 5 (r):
```r
# retrieve dataset from OSF repo
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
# read into 'SpatialExperiment'
xen <- readXeniumSXE(td)
xen$sample_id <- "Xenium"
xen
```

Example 6 (r):
```r
# retrieve dataset from OSF repo
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
# read into 'SpatialExperiment'
xen <- readXeniumSXE(td)
xen$sample_id <- "Xenium"
xen
```

Example 7 (python):
```python
##  class: SpatialExperiment 
##  dim: 313 167780 
##  metadata(4): experiment.xenium transcripts cell_boundaries
##    nucleus_boundaries
##  assays(1): counts
##  rownames(313): ABCC11 ACTA2 ... ZEB2 ZNF562
##  rowData names(3): ID Symbol Type
##  colnames(167780): 1 2 ... 167779 167780
##  colData names(8): cell_id transcript_counts ... nucleus_area
##    sample_id
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(4): NegControlProbe NegControlCodeword antisense BLANK
##  spatialCoords names(2) : x_centroid y_centroid
##  imgData names(1): sample_id
```

Example 8 (python):
```python
##  class: SpatialExperiment 
##  dim: 313 167780 
##  metadata(4): experiment.xenium transcripts cell_boundaries
##    nucleus_boundaries
##  assays(1): counts
##  rownames(313): ABCC11 ACTA2 ... ZEB2 ZNF562
##  rowData names(3): ID Symbol Type
##  colnames(167780): 1 2 ... 167779 167780
##  colData names(8): cell_id transcript_counts ... nucleus_area
##    sample_id
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(4): NegControlProbe NegControlCodeword antisense BLANK
##  spatialCoords names(2) : x_centroid y_centroid
##  imgData names(1): sample_id
```

Example 9 (unknown):
```unknown
SpatialExperiment
```

Example 10 (unknown):
```unknown
morphology_mip.ome.tif
```

Example 11 (unknown):
```unknown
res <- 7 # target resolution
px <- 0.2125 # px size (um)
sf <- px*(2^(res-1)) # scale factor
img <- RBioFormats::read.image(
    "morphology_mip.ome.tif", 
    resolution=res)
```

Example 12 (r):
```r
res <- 7 # target resolution
px <- 0.2125 # px size (um)
sf <- px*(2^(res-1)) # scale factor
img <- RBioFormats::read.image(
    "morphology_mip.ome.tif", 
    resolution=res)
```

Example 13 (r):
```r
res <- 7 # target resolution
px <- 0.2125 # px size (um)
sf <- px*(2^(res-1)) # scale factor
img <- RBioFormats::read.image(
    "morphology_mip.ome.tif", 
    resolution=res)
```

Example 14 (unknown):
```unknown
SpatialExperiment
```

Example 15 (unknown):
```unknown
img <- img/max(img)
png <- "Xenium_DAPI_res7.png"
EBImage::writeImage(img, files=png, type="png")
```

Example 16 (r):
```r
img <- img/max(img)
png <- "Xenium_DAPI_res7.png"
EBImage::writeImage(img, files=png, type="png")
```

Example 17 (r):
```r
img <- img/max(img)
png <- "Xenium_DAPI_res7.png"
EBImage::writeImage(img, files=png, type="png")
```

Example 18 (unknown):
```unknown
SpatialExperiment
```

Example 19 (unknown):
```unknown
xen <- addImg(xen, 
    sample_id="Xenium", 
    image_id="DAPI",
    imageSource=png, 
    scaleFactor=1/sf,
    load=TRUE)
imgData(xen)
```

Example 20 (r):
```r
xen <- addImg(xen, 
    sample_id="Xenium", 
    image_id="DAPI",
    imageSource=png, 
    scaleFactor=1/sf,
    load=TRUE)
imgData(xen)
```

Example 21 (r):
```r
xen <- addImg(xen, 
    sample_id="Xenium", 
    image_id="DAPI",
    imageSource=png, 
    scaleFactor=1/sf,
    load=TRUE)
imgData(xen)
```

Example 22 (unknown):
```unknown
##  DataFrame with 1 row and 4 columns
##      sample_id    image_id   data scaleFactor
##    <character> <character> <list>   <numeric>
##  1      Xenium        DAPI   ####   0.0735294
```

Example 23 (unknown):
```unknown
##  DataFrame with 1 row and 4 columns
##      sample_id    image_id   data scaleFactor
##    <character> <character> <list>   <numeric>
##  1      Xenium        DAPI   ####   0.0735294
```

Example 24 (unknown):
```unknown
# plot DAPI image
p <- plotVisium(xen, spots=FALSE, image_id="DAPI")
# overlay cells with image
img <- imgRaster(xen)
sf <- scaleFactors(xen)
xy <- spatialCoords(xen)*sf
xy[, 2] <- nrow(img)-xy[, 2]
p + geom_point(
    aes(x_centroid, y_centroid), data.frame(xy),
    shape=16, stroke=0, size=0.2, alpha=0.4, 
    col="red", inherit.aes=FALSE)
```

Example 25 (r):
```r
# plot DAPI image
p <- plotVisium(xen, spots=FALSE, image_id="DAPI")
# overlay cells with image
img <- imgRaster(xen)
sf <- scaleFactors(xen)
xy <- spatialCoords(xen)*sf
xy[, 2] <- nrow(img)-xy[, 2]
p + geom_point(
    aes(x_centroid, y_centroid), data.frame(xy),
    shape=16, stroke=0, size=0.2, alpha=0.4, 
    col="red", inherit.aes=FALSE)
```

Example 26 (r):
```r
# plot DAPI image
p <- plotVisium(xen, spots=FALSE, image_id="DAPI")
# overlay cells with image
img <- imgRaster(xen)
sf <- scaleFactors(xen)
xy <- spatialCoords(xen)*sf
xy[, 2] <- nrow(img)-xy[, 2]
p + geom_point(
    aes(x_centroid, y_centroid), data.frame(xy),
    shape=16, stroke=0, size=0.2, alpha=0.4, 
    col="red", inherit.aes=FALSE)
```

Example 27 (unknown):
```unknown
registerSpatialData()
```

Example 28 (unknown):
```unknown
# affine transformation matrix generated
# by 'VoltRon::registerSpatialData()'
mtx <- matrix(ncol=3, byrow=TRUE, c(
    5.839057e-01, -2.542718e-03, 94.00896, 
    2.372556e-03, 5.848592e-01, 105.44208, 
    -1.500111e-06, 3.715999e-06, 1.00000))
```

Example 29 (r):
```r
# affine transformation matrix generated
# by 'VoltRon::registerSpatialData()'
mtx <- matrix(ncol=3, byrow=TRUE, c(
    5.839057e-01, -2.542718e-03, 94.00896, 
    2.372556e-03, 5.848592e-01, 105.44208, 
    -1.500111e-06, 3.715999e-06, 1.00000))
```

Example 30 (r):
```r
# affine transformation matrix generated
# by 'VoltRon::registerSpatialData()'
mtx <- matrix(ncol=3, byrow=TRUE, c(
    5.839057e-01, -2.542718e-03, 94.00896, 
    2.372556e-03, 5.848592e-01, 105.44208, 
    -1.500111e-06, 3.715999e-06, 1.00000))
```

Example 31 (unknown):
```unknown
img <- imgRaster(xen)
xy <- spatialCoords(xen)
xy <- xy*scaleFactors(xen)
xy[, 2] <- nrow(img) - xy[, 2]
xy_reg <- t(mtx %*% rbind(t(xy), 1))
xy_reg <- xy_reg[, -3]
colnames(xy_reg) <- colnames(spatialCoords(xen))
# create a dataset copy with new coordinates
reg <- xen
imgData(reg) <- NULL
spatialCoords(reg) <- xy_reg
```

Example 32 (r):
```r
img <- imgRaster(xen)
xy <- spatialCoords(xen)
xy <- xy*scaleFactors(xen)
xy[, 2] <- nrow(img) - xy[, 2]
xy_reg <- t(mtx %*% rbind(t(xy), 1))
xy_reg <- xy_reg[, -3]
colnames(xy_reg) <- colnames(spatialCoords(xen))
# create a dataset copy with new coordinates
reg <- xen
imgData(reg) <- NULL
spatialCoords(reg) <- xy_reg
```

Example 33 (r):
```r
img <- imgRaster(xen)
xy <- spatialCoords(xen)
xy <- xy*scaleFactors(xen)
xy[, 2] <- nrow(img) - xy[, 2]
xy_reg <- t(mtx %*% rbind(t(xy), 1))
xy_reg <- xy_reg[, -3]
colnames(xy_reg) <- colnames(spatialCoords(xen))
# create a dataset copy with new coordinates
reg <- xen
imgData(reg) <- NULL
spatialCoords(reg) <- xy_reg
```

Example 34 (unknown):
```unknown
SpatialExperiment
```

Example 35 (unknown):
```unknown
tif <- "GSM7780153_Post-Xenium_HE_Rep1.ome.tif"
img <- RBioFormats::read.image(tif, resolution=7)
png <- "Xenium_H&E_res7.png"
EBImage::writeImage(tif, files=png, type="png")
```

Example 36 (r):
```r
tif <- "GSM7780153_Post-Xenium_HE_Rep1.ome.tif"
img <- RBioFormats::read.image(tif, resolution=7)
png <- "Xenium_H&E_res7.png"
EBImage::writeImage(tif, files=png, type="png")
```

Example 37 (r):
```r
tif <- "GSM7780153_Post-Xenium_HE_Rep1.ome.tif"
img <- RBioFormats::read.image(tif, resolution=7)
png <- "Xenium_H&E_res7.png"
EBImage::writeImage(tif, files=png, type="png")
```

Example 38 (unknown):
```unknown
reg <- addImg(reg, 
    sample_id="Xenium", 
    image_id="H&E", 
    imageSource=png, 
    scaleFactor=1, 
    load=TRUE)
imgData(reg)
```

Example 39 (r):
```r
reg <- addImg(reg, 
    sample_id="Xenium", 
    image_id="H&E", 
    imageSource=png, 
    scaleFactor=1, 
    load=TRUE)
imgData(reg)
```

Example 40 (r):
```r
reg <- addImg(reg, 
    sample_id="Xenium", 
    image_id="H&E", 
    imageSource=png, 
    scaleFactor=1, 
    load=TRUE)
imgData(reg)
```

Example 41 (unknown):
```unknown
##  DataFrame with 1 row and 4 columns
##      sample_id    image_id   data scaleFactor
##    <character> <character> <list>   <numeric>
##  1      Xenium         H&E   ####           1
```

Example 42 (unknown):
```unknown
##  DataFrame with 1 row and 4 columns
##      sample_id    image_id   data scaleFactor
##    <character> <character> <list>   <numeric>
##  1      Xenium         H&E   ####           1
```

Example 43 (unknown):
```unknown
# plot H&E image
p <- plotVisium(reg, spots=FALSE, image_ids="H&E")
# overlay cells with image
img <- imgRaster(reg)
sf <- scaleFactors(reg)
xy <- spatialCoords(reg)*sf
xy[, 2] <- nrow(img)-xy[, 2]
p + geom_point(
    aes(x_centroid, y_centroid), data.frame(xy),
    shape=16, stroke=0, size=0.2, alpha=0.4, 
    col="red", inherit.aes=FALSE)
```

Example 44 (r):
```r
# plot H&E image
p <- plotVisium(reg, spots=FALSE, image_ids="H&E")
# overlay cells with image
img <- imgRaster(reg)
sf <- scaleFactors(reg)
xy <- spatialCoords(reg)*sf
xy[, 2] <- nrow(img)-xy[, 2]
p + geom_point(
    aes(x_centroid, y_centroid), data.frame(xy),
    shape=16, stroke=0, size=0.2, alpha=0.4, 
    col="red", inherit.aes=FALSE)
```

Example 45 (r):
```r
# plot H&E image
p <- plotVisium(reg, spots=FALSE, image_ids="H&E")
# overlay cells with image
img <- imgRaster(reg)
sf <- scaleFactors(reg)
xy <- spatialCoords(reg)*sf
xy[, 2] <- nrow(img)-xy[, 2]
p + geom_point(
    aes(x_centroid, y_centroid), data.frame(xy),
    shape=16, stroke=0, size=0.2, alpha=0.4, 
    col="red", inherit.aes=FALSE)
```

Example 46 (unknown):
```unknown
SpatialExperiment
```

Example 47 (unknown):
```unknown
spatialdata
```

---

## 24 Normalization – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/ind-normalization.html

**Contents:**
- Table of contents
- 24 Normalization
- 24.1 Preamble
  - 24.1.1 Introduction
  - 24.1.2 Dependencies
- 24.2 Scaling normalization
- 24.3 Spatially-aware normalization
- 24.4 Appendix
  - References

Normalization is a critical step in the analysis of transcriptomics and other high-throughput biological data, aiming to remove technical variability while preserving true biological signals.

In single-cell RNA sequencing, normalization aims at removing differences in sequencing coverage between libraries (cells). Such differences in library size are typically accounted for by scaling the counts in each cell by a size factor, which is often computed as the total number of counts for that cell (or a robust variant thereof); see OSCA.

Single-cell normalization methods have been widely used for the analysis of spatial transcriptomics (ST) data, given the similarity between the two technologies, which both yield count data. While this is justifiable for sequencing-based ST technologies, it is less clear that this is appropriate for imaging-based ones.

In fact, in imaging-based ST, the total number of counts is driven by the number of probes that successfully hybridize to their target transcripts within each cell and not by the sequencing coverage. It is hence less clear that this leads to the same compositional biases as in sequencing platforms. Moreover, these technologies often employ targeted gene panels rather than whole-transcriptome profiling, which may lead to confounding between total counts and biology, as shown by Atta et al. (2024) and Bhuva et al. (2024).

Here, we will review both scaling normalization methods and spatially-aware normalization methods that have been specifically developed for ST data.

As a baseline, we will apply log-library size normalization, as implemented in the scater package (McCarthy et al. 2017). Note that the logNormCounts function adds a new assay named logcounts to the spe object, which contains the normalized expression values on the log scale.

An alternative that has been suggested is normalization by cell area (or volume). In principle, this is equivalent to assuming a constant transcription rate across cells and focusing on transcript density, rather than transcript counts, as a measure of gene expression.

Nevertheless, it is important to highlight that cell area itself is not known a priori, but rather estimated through segmentation algorithms that may introduce errors, which can impact the final results.

To compute area-derived size factors, we can use the cell_area column in the colData of the spe object, which contains the area of each cell as estimated by the segmentation.

We can check the distribution of library and area-derived size factors across cell types, to highlight any potential confounding:

We can clearly see that library size factors of tumor cells are systematically higher than those of other cell types, which is a sign of confounding between library size and biology.

We can also compare the area-derived scaling factors with the library size factors:

While there is a general correlation between total counts and cell area, the relationship is cell-type specific, with tumor cells showing systematically higher counts for a given area, and stromal cells showing generally larger areas.

This suggests that the choice of normalization may have a significant impact on downstream analyses, and should be carefully considered in the context of the specific dataset and biological questions at hand.

We next look at the difference in normalized expression values between the two normalization methods, and select the top 10 genes that show the largest differences.

By looking at the top genes, we can see several epithelial cell markers, such as EPCAM, KRT8, and KRT7.

Interestingly, looking at the expression of EPCAM across the tissue, we can see that area normalization enhances the contrast between tumor and non-tumor regions, while library size normalization yields a more diffuse expression pattern.

This is even clearer when looking at the expression of EPCAM stratified by cell type.

SpaNorm (Salim et al. 2025) is a spatially-aware normalization method that uses spatial information alongside gene expression to decompose spatially-smoothed variation into a technical and biological component. Using generalized linear models and percentile-invariant adjusted counts, SpaNorm provides normalized expression values for downstream analyses.

**Examples:**

Example 1 (python):
```python
library(scater)
library(ggplot2)
library(patchwork)
library(OSTA.data)
library(SpatialExperiment)
# load data from preceding 
# chapter (post quality control)
(spe <- readRDS("img-spe_qc.rds"))
```

Example 2 (r):
```r
library(scater)
library(ggplot2)
library(patchwork)
library(OSTA.data)
library(SpatialExperiment)
# load data from preceding 
# chapter (post quality control)
(spe <- readRDS("img-spe_qc.rds"))
```

Example 3 (r):
```r
library(scater)
library(ggplot2)
library(patchwork)
library(OSTA.data)
library(SpatialExperiment)
# load data from preceding 
# chapter (post quality control)
(spe <- readRDS("img-spe_qc.rds"))
```

Example 4 (python):
```python
##  class: SpatialExperiment 
##  dim: 313 140268 
##  metadata(0):
##  assays(1): counts
##  rownames(313): ABCC11 ACTA2 ... ZEB2 ZNF562
##  rowData names(3): ID Symbol Type
##  colnames(140268): 2 3 ... 167779 167780
##  colData names(12): cell_id transcript_counts ... detected total
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : x_centroid y_centroid
##  imgData names(1): sample_id
```

Example 5 (python):
```python
##  class: SpatialExperiment 
##  dim: 313 140268 
##  metadata(0):
##  assays(1): counts
##  rownames(313): ABCC11 ACTA2 ... ZEB2 ZNF562
##  rowData names(3): ID Symbol Type
##  colnames(140268): 2 3 ... 167779 167780
##  colData names(12): cell_id transcript_counts ... detected total
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : x_centroid y_centroid
##  imgData names(1): sample_id
```

Example 6 (python):
```python
# get annotations from 'BiocFileCache'
# (data has been retrieved already)
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, "annotation.csv", exdir=td)
df <- read.csv(list.files(td, full.names=TRUE))
# add annotations as cell metadata
cs <- match(spe$cell_id, df$Barcode)
spe$Label <- df$Annotation[cs]
```

Example 7 (r):
```r
# get annotations from 'BiocFileCache'
# (data has been retrieved already)
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, "annotation.csv", exdir=td)
df <- read.csv(list.files(td, full.names=TRUE))
# add annotations as cell metadata
cs <- match(spe$cell_id, df$Barcode)
spe$Label <- df$Annotation[cs]
```

Example 8 (r):
```r
# get annotations from 'BiocFileCache'
# (data has been retrieved already)
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, "annotation.csv", exdir=td)
df <- read.csv(list.files(td, full.names=TRUE))
# add annotations as cell metadata
cs <- match(spe$cell_id, df$Barcode)
spe$Label <- df$Annotation[cs]
```

Example 9 (unknown):
```unknown
logNormCounts
```

Example 10 (unknown):
```unknown
spe$library_size <- librarySizeFactors(spe)
spe <- logNormCounts(spe, size.factors=spe$library_size)
assayNames(spe)
```

Example 11 (r):
```r
spe$library_size <- librarySizeFactors(spe)
spe <- logNormCounts(spe, size.factors=spe$library_size)
assayNames(spe)
```

Example 12 (r):
```r
spe$library_size <- librarySizeFactors(spe)
spe <- logNormCounts(spe, size.factors=spe$library_size)
assayNames(spe)
```

Example 13 (unknown):
```unknown
##  [1] "counts"    "logcounts"
```

Example 14 (unknown):
```unknown
##  [1] "counts"    "logcounts"
```

Example 15 (unknown):
```unknown
sizeFactors(spe) <- spe$cell_area / median(spe$cell_area)
spe <- logNormCounts(spe, name="normalized_by_area")
```

Example 16 (r):
```r
sizeFactors(spe) <- spe$cell_area / median(spe$cell_area)
spe <- logNormCounts(spe, name="normalized_by_area")
```

Example 17 (r):
```r
sizeFactors(spe) <- spe$cell_area / median(spe$cell_area)
spe <- logNormCounts(spe, name="normalized_by_area")
```

Example 18 (unknown):
```unknown
df <- data.frame(colData(spe), spatialCoords(spe))
p1 <- ggplot(df, aes(y=library_size)) + ggtitle("Library size factors") 
p2 <- ggplot(df, aes(y=sizeFactor)) + ggtitle("Area-derived factors") 
(p1 + p2) &
    geom_boxplot(aes(Label, fill=Label)) &
    labs(x="Cell type", y="Size factor") &
    scale_fill_manual(values=unname(pals::tableau20())) &
    theme_bw() & theme(
        aspect.ratio=1,
        legend.position="none",
        panel.grid.minor=element_blank(),
        plot.title=element_text(hjust=0.5),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 19 (r):
```r
df <- data.frame(colData(spe), spatialCoords(spe))
p1 <- ggplot(df, aes(y=library_size)) + ggtitle("Library size factors") 
p2 <- ggplot(df, aes(y=sizeFactor)) + ggtitle("Area-derived factors") 
(p1 + p2) &
    geom_boxplot(aes(Label, fill=Label)) &
    labs(x="Cell type", y="Size factor") &
    scale_fill_manual(values=unname(pals::tableau20())) &
    theme_bw() & theme(
        aspect.ratio=1,
        legend.position="none",
        panel.grid.minor=element_blank(),
        plot.title=element_text(hjust=0.5),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 20 (r):
```r
df <- data.frame(colData(spe), spatialCoords(spe))
p1 <- ggplot(df, aes(y=library_size)) + ggtitle("Library size factors") 
p2 <- ggplot(df, aes(y=sizeFactor)) + ggtitle("Area-derived factors") 
(p1 + p2) &
    geom_boxplot(aes(Label, fill=Label)) &
    labs(x="Cell type", y="Size factor") &
    scale_fill_manual(values=unname(pals::tableau20())) &
    theme_bw() & theme(
        aspect.ratio=1,
        legend.position="none",
        panel.grid.minor=element_blank(),
        plot.title=element_text(hjust=0.5),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 21 (unknown):
```unknown
ggplot(df, aes(sizeFactor, library_size)) + 
    geom_point(shape=16, stroke=0, size=0.4) +
    geom_abline(linewidth=0.4, col="blue") + 
    facet_wrap(~Label) +
    labs(x="Area-derived factor", y="Library size factor") + 
    ggtitle("Relation between area-derived and library size factors") +
    coord_equal() + theme_bw() + theme(
        panel.grid.minor=element_blank(),
        plot.title=element_text(hjust=0.5))
```

Example 22 (r):
```r
ggplot(df, aes(sizeFactor, library_size)) + 
    geom_point(shape=16, stroke=0, size=0.4) +
    geom_abline(linewidth=0.4, col="blue") + 
    facet_wrap(~Label) +
    labs(x="Area-derived factor", y="Library size factor") + 
    ggtitle("Relation between area-derived and library size factors") +
    coord_equal() + theme_bw() + theme(
        panel.grid.minor=element_blank(),
        plot.title=element_text(hjust=0.5))
```

Example 23 (r):
```r
ggplot(df, aes(sizeFactor, library_size)) + 
    geom_point(shape=16, stroke=0, size=0.4) +
    geom_abline(linewidth=0.4, col="blue") + 
    facet_wrap(~Label) +
    labs(x="Area-derived factor", y="Library size factor") + 
    ggtitle("Relation between area-derived and library size factors") +
    coord_equal() + theme_bw() + theme(
        panel.grid.minor=element_blank(),
        plot.title=element_text(hjust=0.5))
```

Example 24 (unknown):
```unknown
mean_libs <- rowMeans(assays(spe)$logcounts)
mean_area <- rowMeans(assays(spe)$normalized_by_area)
diff <- abs(mean_libs - mean_area)
ord <- order(diff, decreasing=TRUE)
top_diff <- diff[ord[1:10]]
names(top_diff)
```

Example 25 (r):
```r
mean_libs <- rowMeans(assays(spe)$logcounts)
mean_area <- rowMeans(assays(spe)$normalized_by_area)
diff <- abs(mean_libs - mean_area)
ord <- order(diff, decreasing=TRUE)
top_diff <- diff[ord[1:10]]
names(top_diff)
```

Example 26 (r):
```r
mean_libs <- rowMeans(assays(spe)$logcounts)
mean_area <- rowMeans(assays(spe)$normalized_by_area)
diff <- abs(mean_libs - mean_area)
ord <- order(diff, decreasing=TRUE)
top_diff <- diff[ord[1:10]]
names(top_diff)
```

Example 27 (unknown):
```unknown
##   [1] "EPCAM"   "KRT8"    "TACSTD2" "KRT7"    "GATA3"   "CD9"     "MLPH"   
##   [8] "FASN"    "CDH1"    "FOXA1"
```

Example 28 (unknown):
```unknown
##   [1] "EPCAM"   "KRT8"    "TACSTD2" "KRT7"    "GATA3"   "CD9"     "MLPH"   
##   [8] "FASN"    "CDH1"    "FOXA1"
```

Example 29 (unknown):
```unknown
cd <- data.frame(colData(spe), spatialCoords(spe))

mx <- logcounts(spe)[ord[1:10], ]
df_ls <- cbind(cd, as.matrix(t(mx)))

mx <- assay(spe, "normalized_by_area")[ord[1:10], ]
df_area <- cbind(cd, as.matrix(t(mx)))

p1 <- ggplot(df_ls) + labs(title="Library size normalization")
p2 <- ggplot(df_area) + labs(title="Area normalization") 

(p1 + p2) & 
    geom_point(
        aes(x_centroid, y_centroid, col=EPCAM), 
        shape=16, stroke=0, size=0.4) &
    scale_color_viridis_c() & coord_equal() & 
    theme_void() & theme(legend.position="bottom")
```

Example 30 (r):
```r
cd <- data.frame(colData(spe), spatialCoords(spe))

mx <- logcounts(spe)[ord[1:10], ]
df_ls <- cbind(cd, as.matrix(t(mx)))

mx <- assay(spe, "normalized_by_area")[ord[1:10], ]
df_area <- cbind(cd, as.matrix(t(mx)))

p1 <- ggplot(df_ls) + labs(title="Library size normalization")
p2 <- ggplot(df_area) + labs(title="Area normalization") 

(p1 + p2) & 
    geom_point(
        aes(x_centroid, y_centroid, col=EPCAM), 
        shape=16, stroke=0, size=0.4) &
    scale_color_viridis_c() & coord_equal() & 
    theme_void() & theme(legend.position="bottom")
```

Example 31 (r):
```r
cd <- data.frame(colData(spe), spatialCoords(spe))

mx <- logcounts(spe)[ord[1:10], ]
df_ls <- cbind(cd, as.matrix(t(mx)))

mx <- assay(spe, "normalized_by_area")[ord[1:10], ]
df_area <- cbind(cd, as.matrix(t(mx)))

p1 <- ggplot(df_ls) + labs(title="Library size normalization")
p2 <- ggplot(df_area) + labs(title="Area normalization") 

(p1 + p2) & 
    geom_point(
        aes(x_centroid, y_centroid, col=EPCAM), 
        shape=16, stroke=0, size=0.4) &
    scale_color_viridis_c() & coord_equal() & 
    theme_void() & theme(legend.position="bottom")
```

Example 32 (python):
```python
(p1 + p2) &
    geom_boxplot(
        aes(Label, EPCAM, fill=Label), 
        outlier.shape=16, outlier.stroke=0) &
    scale_fill_manual(values=unname(pals::tableau20())) &
    labs(x="Cell type", y="EPCAM expression") &
    theme_bw() & theme(
        aspect.ratio=1,
        legend.position="none",
        panel.grid.minor=element_blank(),
        plot.title=element_text(hjust=0.5),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 33 (r):
```r
(p1 + p2) &
    geom_boxplot(
        aes(Label, EPCAM, fill=Label), 
        outlier.shape=16, outlier.stroke=0) &
    scale_fill_manual(values=unname(pals::tableau20())) &
    labs(x="Cell type", y="EPCAM expression") &
    theme_bw() & theme(
        aspect.ratio=1,
        legend.position="none",
        panel.grid.minor=element_blank(),
        plot.title=element_text(hjust=0.5),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 34 (r):
```r
(p1 + p2) &
    geom_boxplot(
        aes(Label, EPCAM, fill=Label), 
        outlier.shape=16, outlier.stroke=0) &
    scale_fill_manual(values=unname(pals::tableau20())) &
    labs(x="Cell type", y="EPCAM expression") &
    theme_bw() & theme(
        aspect.ratio=1,
        legend.position="none",
        panel.grid.minor=element_blank(),
        plot.title=element_text(hjust=0.5),
        axis.text.x=element_text(angle=45, hjust=1))
```

---

## 13 Workflow: Visium DLPFC – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/seq-workflow-dlpfc.html

**Contents:**
- Table of contents
- 13 Workflow: Visium DLPFC
- 13.1 Preamble
  - 13.1.1 Introduction
  - 13.1.2 Dependencies
- 13.2 Workflow
  - 13.2.1 Load data
  - 13.2.2 Plot data
  - 13.2.3 Quality control (QC)
  - 13.2.4 Normalization
  - 13.2.5 Feature selection (HVGs)
  - 13.2.6 Dimensionality reduction
  - 13.2.7 Clustering
  - 13.2.8 Differential expression
- 13.3 spatialLIBD
  - 13.3.1 Why use spatialLIBD?
  - 13.3.2 Want to learn more about spatialLIBD?
  - 13.3.3 Code prerequisites
  - 13.3.4 Prepare for spatialLIBD
    - 13.3.4.1 Basic information
    - 13.3.4.2 Gene annotation
    - 13.3.4.3 Extra information and filtering
  - 13.3.5 Explore the data
  - 13.3.6 Sharing your website
  - 13.3.7 Wrapping up
- 13.4 Appendix
  - References

This workflow analyzes a 10x Genomics Visium dataset consisting of one sample (Visium capture area) of postmortem human brain tissue from the dorsolateral prefrontal cortex (DLPFC) region, originally described by Maynard et al. (2021).

The original full dataset contains 12 samples in total, from 3 donors, with 2 pairs of spatially adjacent replicates (serial sections) per donor (4 samples per donor). Each sample spans several cortical layers plus white matter in a tissue section. The examples in this workflow use a single representative sample, labeled 151673, which is often illustrated in various method papers in spatial omics data analysis.

For more details on the dataset, see Maynard et al. (2021). The full dataset is publicly available through the spatialLIBD Bioconductor package (Pardo et al. 2022). The dataset can also be explored interactively through the spatialLIBD Shiny web app.

Load sample 151673 from the DLPFC dataset. This sample is available as a SpatialExperiment object from the STexampleData package.

As an initial check, plot the spatial coordinates (spots) in x-y dimensions, to check that the object has loaded correctly. We use plotting functions from the ggspavis package.

We calculate quality control (QC) metrics using the scater package (McCarthy et al. 2017), and apply simple global thresholding-based QC methods to identify any low-quality spots, as described in Section 10.3. More details, including more advanced QC approaches, are described in Chapter 10.

Calculate QC metrics using scater (McCarthy et al. 2017).

Select global filtering thresholds for the QC metrics by examining distributions using histograms.

Plot the spatial distributions of the potentially identified low-quality spots, to ensure that they are not concentrated within biologically meaningful regions (which could suggest that the selected thresholds were too stringent).

Select spots to discard by combining the sets of identified low-quality spots according to each metric.

Plot the spatial distribution of the combined set of identified low-quality spots to discard, to again confirm that they do not correspond to any clearly biologically meaningful regions, which could indicate that we are removing biologically informative spots. Specifically, in this dataset, we want to ensure that the discarded spots do not correspond to a single cortical layer.

Filter out the low-quality spots.

Calculate log-transformed normalized counts (logcounts) using library size normalization, as described in Section 11.2. We use methods from the scater (McCarthy et al. 2017) and scran (Lun, McCarthy, and Marioni 2016) packages, making the simplified assumption that spots can be treated as equivalent to single cells. For more details and other options, see Chapter 11.

Apply feature selection methods to identify a set of top highly variable genes (HVGs). We use methods from the scran (Lun, McCarthy, and Marioni 2016) package, again making the simplified assumption that spots can be treated as equivalent to single cells. We also first remove mitochondrial genes, since these tend to be very highly expressed and are not of main biological interest. For more details, see Chapter 11.

For details on alternative feature selection methods to identify spatially variable genes (SVGs) instead of HVGs, for example using the nnSVG (Weber et al. 2023) or other packages, see Section 27.3.1.

Next, we perform dimensionality reduction using principal component analysis (PCA), applied to the set of top HVGs. We retain the top 50 principal components (PCs) for further downstream analyses. This is done both to reduce noise and to improve computational efficiency. We also run UMAP on the set of top 50 PCs and retain the top 2 UMAP components for visualization purposes.

We use the computationally efficient implementation of PCA from the scater package (McCarthy et al. 2017), which uses randomization and therefore requires setting a random seed for reproducibility.

See Chapter 11 and Chapter 25 for more details.

Next, we apply a clustering algorithm to identify cell types or spatial domains. Note that we are using only molecular features (gene expression) as the input for clustering in this example. Alternatively, we could use a spatially-aware clustering algorithm, as demonstrated in the example in Section 11.5.

Here, we use graph-based clustering using the Walktrap method implemented in scran, applied to the top 50 PCs calculated on the set of top HVGs from above.

For more details on clustering, see Chapter 26.

Visualize the cluster labels by plotting in x-y space, alongside the manually annotated reference labels (ground_truth) available for this dataset.

We can also plot the cluster labels in the top 2 UMAP dimensions.

Identify marker genes for each cluster or spatial domain by testing for differentially expressed genes using pairwise t-tests, specifically testing for upregulation for each cluster or spatial domain.

We use the scran package (Lun, McCarthy, and Marioni 2016) to calculate the differential tests. We use a binomial test, which is a more stringent test than the default pairwise t-tests, and tends to select genes that are easier to interpret and validate experimentally.

See Chapter 11 or Chapter 26 for more details.

Visualize the marker genes using a heatmap.

The examples above demonstrated a streamlined analysis workflow for the Visium DLPFC dataset (Maynard et al. 2021). In this section, we will use the spatialLIBD package (Pardo et al. 2022) to continue analyzing this dataset by creating an interactive Shiny website to visualize the data.

The spatialLIBD package has a function, spatialLIBD::run_app(spe), which will create an interactive website using a SpatialExperiment object (spe). The interactive website it creates has several features that were initially designed for the DLPFC dataset (Maynard et al. 2021) and later made flexible for any dataset (Pardo et al. 2022). These features include panels to visualize Visium spots:

Both options work with continuous and discrete variables such as the gene expression and clusters, respectively. The interactive version for discrete variables such as clusters is useful if you want to manually annotate Visium spots, as in Maynard et al. (2021). spatialLIBD allows users to download the annotated spots and resume your spot annotation work later.

Visualizing genes or clusters across multiple tissue sections can be useful. For example, here we show the expression levels of PCP4 across two sets of spatially adjacent replicates. PCP4 is a marker gene for layer 5 in the gray matter of the DLPFC in the human brain. Spatially adjacent replicates are about 10 μm apart from each other and visualizations like the one below help assess the technical variability in the Visium technology.

You can try out a spatialLIBD-powered website yourself by opening it on your browser.

For more details about spatialLIBD, please check the spatialLIBD Bioconductor landing page or the pkgdown documentation website. In particular, we have two vignettes:

You can also read more about spatialLIBD in the associated publication Pardo et al. (2022).

If you prefer to watch videos, recorded presentations related to the dataset (Maynard et al. 2021) and spatialLIBD (Pardo et al. 2022) are also available here.

For this demo, we will re-use the spe object (in SpatialExperiment format) created in the example DLPFC workflow above. If you are starting from here, you can re-build the object by running the code in section Section 13.2 above.

We also load some additional dependency packages, in addition to the dependencies already loaded in Section 13.2 above.

In addition, we will modify the final step of the workflow above, where we identified marker genes per cluster by differential expression testing. We will modify this step to summarize the results of the differential expression testing in a different way, and store this information in the spe object.

We also need to modify the spe object, similar to steps we need to carry out when using spatialLIBD with 10x Genomics public datasets.

Since the gene information is missing, we will add gene annotation data from Gencode. Alternatively, ideally you would add this information from the same gene annotation used for originally running Space Ranger.

Now that we have the gene annotation information, we can use it to add a few more pieces to our spe object that spatialLIBD will use. For example, we want to enable users to search genes by either their gene symbol or their Ensembl ID. We would also like to visualize the amount and percent of the mitochondrial gene expression.

Now that we have the full gene annotation information we need, we can proceed to add some last touches as well as filter the object to reduce the memory required for visualizing the data.

We should now be ready to proceed to making our interactive website. To confirm, we can use the spatialLIBD::check_spe() to verify that everything is set up correctly. If not, this function will tell us what we missed.

In order to visualize the data, we can then use spatialLIBD::vis_gene(). This is also a useful final check before we try launching our interactive website.

Now, let’s proceed to visualize the data interactively with a spatialLIBD-powered website. We have a number of variables to choose from. We will specify which are the continuous and discrete variables in our spatialLIBD::run_app() call.

Now that you have created a spatialLIBD-powered website, you might be interested in sharing it. To do so, it will be useful to save a small spe object using saveRDS(), containing the data to share. The smaller the object, the better in terms of performance. For example, you may want to remove lowly expressed genes to save space. You can check the object size in R with object.size().

If your data is small enough, you might want to share your website by hosting on shinyapps.io by Posit (the company that develops RStudio), which you can try for free. Once you have created your account, you need to create an app.R file like the one we have on the spatialLIBD_demo directory.

You can then open R in a new session in the same directory where you saved the app.R file, run the code and click on the “publish” blue button at the top right of your RStudio window. You will then need to upload the app.R file, your .rds file containing the spe object, and the files under the www directory which enable you to customize your spatialLIBD website.

The RStudio prompts will guide you along the process for authenticating to your shinyapps.io account, which will involve copy-pasting some code that starts with rsconnect::setAccountInfo(). Alternatively, you can create a deploy.R script and write the code for uploading your files to shinyapps.io as shown below.

Note that we have copied the default www directory files from the spatialLIBD repository and adapted them. We then use these files with spatialLIBD::run_app(docs_path) in our app.R script. These files help us control portions of our spatialLIBD-powered website and customize it.

If you follow this workflow, you will end up with a website just like this one. In our case, we further configured our website through the shinyapps.io dashboard. We selected the following options:

The Max Worker Processes determines how many R sessions are open per instance. Then Max Connections specifies the number of connections to each R session. The Instance Size determines the memory available. In this case, 8000 / 300 is approximately 27, but we decided to be conservative and set the total number of users per instance to 15. This is why it can be important to reduce the size of your spe object before sharing the website. Alternatively, you can rent an AWS Instance and deploy your app there, which is how http://spatial.libd.org/spatialLIBD is hosted along with these error configuration files.

Thank you for reading this far! In this section we showed you:

**Examples:**

Example 1 (unknown):
```unknown
library(SpatialExperiment)
library(STexampleData)
library(ggspavis)
library(patchwork)
library(scater)
library(scran)
library(pheatmap)
```

Example 2 (r):
```r
library(SpatialExperiment)
library(STexampleData)
library(ggspavis)
library(patchwork)
library(scater)
library(scran)
library(pheatmap)
```

Example 3 (r):
```r
library(SpatialExperiment)
library(STexampleData)
library(ggspavis)
library(patchwork)
library(scater)
library(scran)
library(pheatmap)
```

Example 4 (unknown):
```unknown
SpatialExperiment
```

Example 5 (unknown):
```unknown
# load data
spe <- Visium_humanDLPFC()

class(spe)
```

Example 6 (r):
```r
# load data
spe <- Visium_humanDLPFC()

class(spe)
```

Example 7 (r):
```r
# load data
spe <- Visium_humanDLPFC()

class(spe)
```

Example 8 (unknown):
```unknown
##  [1] "SpatialExperiment"
##  attr(,"package")
##  [1] "SpatialExperiment"
```

Example 9 (unknown):
```unknown
##  [1] "SpatialExperiment"
##  attr(,"package")
##  [1] "SpatialExperiment"
```

Example 10 (unknown):
```unknown
##  [1] 33538  4992
```

Example 11 (unknown):
```unknown
##  [1] 33538  4992
```

Example 12 (unknown):
```unknown
# plot spatial coordinates (spots)
plotCoords(spe)
```

Example 13 (r):
```r
# plot spatial coordinates (spots)
plotCoords(spe)
```

Example 14 (r):
```r
# plot spatial coordinates (spots)
plotCoords(spe)
```

Example 15 (unknown):
```unknown
# subset to keep only spots over tissue
spe <- spe[, spe$in_tissue == 1]
dim(spe)
```

Example 16 (r):
```r
# subset to keep only spots over tissue
spe <- spe[, spe$in_tissue == 1]
dim(spe)
```

Example 17 (r):
```r
# subset to keep only spots over tissue
spe <- spe[, spe$in_tissue == 1]
dim(spe)
```

Example 18 (unknown):
```unknown
##  [1] 33538  3639
```

Example 19 (unknown):
```unknown
##  [1] 33538  3639
```

Example 20 (unknown):
```unknown
# identify mitochondrial genes
is_mito <- grepl("(^MT-)|(^mt-)", rowData(spe)$gene_name)
table(is_mito)
```

Example 21 (r):
```r
# identify mitochondrial genes
is_mito <- grepl("(^MT-)|(^mt-)", rowData(spe)$gene_name)
table(is_mito)
```

Example 22 (r):
```r
# identify mitochondrial genes
is_mito <- grepl("(^MT-)|(^mt-)", rowData(spe)$gene_name)
table(is_mito)
```

Example 23 (unknown):
```unknown
##  is_mito
##  FALSE  TRUE 
##  33525    13
```

Example 24 (unknown):
```unknown
##  is_mito
##  FALSE  TRUE 
##  33525    13
```

Example 25 (unknown):
```unknown
rowData(spe)$gene_name[is_mito]
```

Example 26 (r):
```r
rowData(spe)$gene_name[is_mito]
```

Example 27 (r):
```r
rowData(spe)$gene_name[is_mito]
```

Example 28 (unknown):
```unknown
##   [1] "MT-ND1"  "MT-ND2"  "MT-CO1"  "MT-CO2"  "MT-ATP8" "MT-ATP6" "MT-CO3" 
##   [8] "MT-ND3"  "MT-ND4L" "MT-ND4"  "MT-ND5"  "MT-ND6"  "MT-CYB"
```

Example 29 (unknown):
```unknown
##   [1] "MT-ND1"  "MT-ND2"  "MT-CO1"  "MT-CO2"  "MT-ATP8" "MT-ATP6" "MT-CO3" 
##   [8] "MT-ND3"  "MT-ND4L" "MT-ND4"  "MT-ND5"  "MT-ND6"  "MT-CYB"
```

Example 30 (unknown):
```unknown
# calculate per-spot QC metrics and store in colData
spe <- addPerCellQC(spe, subsets = list(mito = is_mito))
head(colData(spe), 3)
```

Example 31 (r):
```r
# calculate per-spot QC metrics and store in colData
spe <- addPerCellQC(spe, subsets = list(mito = is_mito))
head(colData(spe), 3)
```

Example 32 (r):
```r
# calculate per-spot QC metrics and store in colData
spe <- addPerCellQC(spe, subsets = list(mito = is_mito))
head(colData(spe), 3)
```

Example 33 (unknown):
```unknown
##  DataFrame with 3 rows and 14 columns
##                             barcode_id     sample_id in_tissue array_row
##                            <character>   <character> <integer> <integer>
##  AAACAAGTATCTCCCA-1 AAACAAGTATCTCCCA-1 sample_151673         1        50
##  AAACAATCTACTAGCA-1 AAACAATCTACTAGCA-1 sample_151673         1         3
##  AAACACCAATAACTGC-1 AAACACCAATAACTGC-1 sample_151673         1        59
##                     array_col ground_truth   reference cell_count       sum
##                     <integer>  <character> <character>  <integer> <numeric>
##  AAACAAGTATCTCCCA-1       102       Layer3      Layer3          6      8458
##  AAACAATCTACTAGCA-1        43       Layer1      Layer1         16      1667
##  AAACACCAATAACTGC-1        19           WM          WM          5      3769
##                      detected subsets_mito_sum subsets_mito_detected
##                     <integer>        <numeric>             <integer>
##  AAACAAGTATCTCCCA-1      3586             1407                    13
##  AAACAATCTACTAGCA-1      1150              204                    11
##  AAACACCAATAACTGC-1      1960              430                    13
##                     subsets_mito_percent     total
##                                <numeric> <numeric>
##  AAACAAGTATCTCCCA-1              16.6351      8458
##  AAACAATCTACTAGCA-1              12.2376      1667
##  AAACACCAATAACTGC-1              11.4089      3769
```

Example 34 (unknown):
```unknown
##  DataFrame with 3 rows and 14 columns
##                             barcode_id     sample_id in_tissue array_row
##                            <character>   <character> <integer> <integer>
##  AAACAAGTATCTCCCA-1 AAACAAGTATCTCCCA-1 sample_151673         1        50
##  AAACAATCTACTAGCA-1 AAACAATCTACTAGCA-1 sample_151673         1         3
##  AAACACCAATAACTGC-1 AAACACCAATAACTGC-1 sample_151673         1        59
##                     array_col ground_truth   reference cell_count       sum
##                     <integer>  <character> <character>  <integer> <numeric>
##  AAACAAGTATCTCCCA-1       102       Layer3      Layer3          6      8458
##  AAACAATCTACTAGCA-1        43       Layer1      Layer1         16      1667
##  AAACACCAATAACTGC-1        19           WM          WM          5      3769
##                      detected subsets_mito_sum subsets_mito_detected
##                     <integer>        <numeric>             <integer>
##  AAACAAGTATCTCCCA-1      3586             1407                    13
##  AAACAATCTACTAGCA-1      1150              204                    11
##  AAACACCAATAACTGC-1      1960              430                    13
##                     subsets_mito_percent     total
##                                <numeric> <numeric>
##  AAACAAGTATCTCCCA-1              16.6351      8458
##  AAACAATCTACTAGCA-1              12.2376      1667
##  AAACACCAATAACTGC-1              11.4089      3769
```

Example 35 (unknown):
```unknown
par(mfrow = c(1, 4))
hist(spe$sum, xlab = "sum", main = "UMIs per spot")
hist(spe$detected, xlab = "detected", main = "Genes per spot")
hist(spe$subsets_mito_percent, xlab = "pct mito", main = "Percent mito UMIs")
hist(spe$cell_count, xlab = "no. cells", main = "No. cells per spot")
```

Example 36 (r):
```r
par(mfrow = c(1, 4))
hist(spe$sum, xlab = "sum", main = "UMIs per spot")
hist(spe$detected, xlab = "detected", main = "Genes per spot")
hist(spe$subsets_mito_percent, xlab = "pct mito", main = "Percent mito UMIs")
hist(spe$cell_count, xlab = "no. cells", main = "No. cells per spot")
```

Example 37 (r):
```r
par(mfrow = c(1, 4))
hist(spe$sum, xlab = "sum", main = "UMIs per spot")
hist(spe$detected, xlab = "detected", main = "Genes per spot")
hist(spe$subsets_mito_percent, xlab = "pct mito", main = "Percent mito UMIs")
hist(spe$cell_count, xlab = "no. cells", main = "No. cells per spot")
```

Example 38 (unknown):
```unknown
# select global QC thresholds
spe$qc_lib_size <- spe$sum < 600
spe$qc_detected <- spe$detected < 400
spe$qc_mito <- spe$subsets_mito_percent > 28

table(spe$qc_lib_size)
```

Example 39 (r):
```r
# select global QC thresholds
spe$qc_lib_size <- spe$sum < 600
spe$qc_detected <- spe$detected < 400
spe$qc_mito <- spe$subsets_mito_percent > 28

table(spe$qc_lib_size)
```

Example 40 (r):
```r
# select global QC thresholds
spe$qc_lib_size <- spe$sum < 600
spe$qc_detected <- spe$detected < 400
spe$qc_mito <- spe$subsets_mito_percent > 28

table(spe$qc_lib_size)
```

Example 41 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3631     8
```

Example 42 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3631     8
```

Example 43 (unknown):
```unknown
table(spe$qc_detected)
```

Example 44 (r):
```r
table(spe$qc_detected)
```

Example 45 (r):
```r
table(spe$qc_detected)
```

Example 46 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3632     7
```

Example 47 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3632     7
```

Example 48 (unknown):
```unknown
table(spe$qc_mito)
```

Example 49 (r):
```r
table(spe$qc_mito)
```

Example 50 (r):
```r
table(spe$qc_mito)
```

Example 51 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3622    17
```

Example 52 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3622    17
```

Example 53 (unknown):
```unknown
# plot spatial distributions of discarded spots
p1 <- plotObsQC(spe, 
    plot_type = "spot", 
    annotate = "qc_lib_size") + 
    ggtitle("Library size (< threshold)")
p2 <- plotObsQC(spe, 
    plot_type = "spot", 
    annotate = "qc_detected") +
    ggtitle("Detected genes (< threshold)")
p3 <- plotObsQC(spe, 
    plot_type = "spot", 
    annotate = "qc_mito") + 
    ggtitle("Mito proportion (> threshold)")

# arrange plots using patchwork package
p1 | p2 | p3
```

Example 54 (r):
```r
# plot spatial distributions of discarded spots
p1 <- plotObsQC(spe, 
    plot_type = "spot", 
    annotate = "qc_lib_size") + 
    ggtitle("Library size (< threshold)")
p2 <- plotObsQC(spe, 
    plot_type = "spot", 
    annotate = "qc_detected") +
    ggtitle("Detected genes (< threshold)")
p3 <- plotObsQC(spe, 
    plot_type = "spot", 
    annotate = "qc_mito") + 
    ggtitle("Mito proportion (> threshold)")

# arrange plots using patchwork package
p1 | p2 | p3
```

Example 55 (r):
```r
# plot spatial distributions of discarded spots
p1 <- plotObsQC(spe, 
    plot_type = "spot", 
    annotate = "qc_lib_size") + 
    ggtitle("Library size (< threshold)")
p2 <- plotObsQC(spe, 
    plot_type = "spot", 
    annotate = "qc_detected") +
    ggtitle("Detected genes (< threshold)")
p3 <- plotObsQC(spe, 
    plot_type = "spot", 
    annotate = "qc_mito") + 
    ggtitle("Mito proportion (> threshold)")

# arrange plots using patchwork package
p1 | p2 | p3
```

Example 56 (unknown):
```unknown
# number of identifed spots for each metric
apply(cbind(spe$qc_lib_size, spe$qc_detected, spe$qc_mito), 2, sum)
```

Example 57 (r):
```r
# number of identifed spots for each metric
apply(cbind(spe$qc_lib_size, spe$qc_detected, spe$qc_mito), 2, sum)
```

Example 58 (r):
```r
# number of identifed spots for each metric
apply(cbind(spe$qc_lib_size, spe$qc_detected, spe$qc_mito), 2, sum)
```

Example 59 (unknown):
```unknown
##  [1]  8  7 17
```

Example 60 (unknown):
```unknown
##  [1]  8  7 17
```

Example 61 (unknown):
```unknown
# combined set of identified spots
spe$discard <- spe$qc_lib_size | spe$qc_detected | spe$qc_mito
table(spe$discard)
```

Example 62 (r):
```r
# combined set of identified spots
spe$discard <- spe$qc_lib_size | spe$qc_detected | spe$qc_mito
table(spe$discard)
```

Example 63 (r):
```r
# combined set of identified spots
spe$discard <- spe$qc_lib_size | spe$qc_detected | spe$qc_mito
table(spe$discard)
```

Example 64 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3614    25
```

Example 65 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3614    25
```

Example 66 (unknown):
```unknown
# check spatial pattern of discarded spots
plotObsQC(spe, plot_type = "spot", annotate = "discard")
```

Example 67 (r):
```r
# check spatial pattern of discarded spots
plotObsQC(spe, plot_type = "spot", annotate = "discard")
```

Example 68 (r):
```r
# check spatial pattern of discarded spots
plotObsQC(spe, plot_type = "spot", annotate = "discard")
```

Example 69 (unknown):
```unknown
# filter out low-quality spots
spe <- spe[, !spe$discard]
dim(spe)
```

Example 70 (r):
```r
# filter out low-quality spots
spe <- spe[, !spe$discard]
dim(spe)
```

Example 71 (r):
```r
# filter out low-quality spots
spe <- spe[, !spe$discard]
dim(spe)
```

Example 72 (unknown):
```unknown
##  [1] 33538  3614
```

Example 73 (unknown):
```unknown
##  [1] 33538  3614
```

Example 74 (unknown):
```unknown
# calculate library size factors
spe <- computeLibraryFactors(spe)

summary(sizeFactors(spe))
```

Example 75 (r):
```r
# calculate library size factors
spe <- computeLibraryFactors(spe)

summary(sizeFactors(spe))
```

Example 76 (r):
```r
# calculate library size factors
spe <- computeLibraryFactors(spe)

summary(sizeFactors(spe))
```

Example 77 (unknown):
```unknown
##     Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
##   0.1330  0.6329  0.8978  1.0000  1.2872  3.7820
```

Example 78 (unknown):
```unknown
##     Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
##   0.1330  0.6329  0.8978  1.0000  1.2872  3.7820
```

Example 79 (unknown):
```unknown
hist(sizeFactors(spe), breaks = 20, main = "Histogram of size factors")
```

Example 80 (r):
```r
hist(sizeFactors(spe), breaks = 20, main = "Histogram of size factors")
```

Example 81 (r):
```r
hist(sizeFactors(spe), breaks = 20, main = "Histogram of size factors")
```

Example 82 (unknown):
```unknown
# calculate logcounts
spe <- logNormCounts(spe)

assayNames(spe)
```

Example 83 (r):
```r
# calculate logcounts
spe <- logNormCounts(spe)

assayNames(spe)
```

Example 84 (r):
```r
# calculate logcounts
spe <- logNormCounts(spe)

assayNames(spe)
```

Example 85 (unknown):
```unknown
##  [1] "counts"    "logcounts"
```

Example 86 (unknown):
```unknown
##  [1] "counts"    "logcounts"
```

Example 87 (unknown):
```unknown
# remove mitochondrial genes
spe <- spe[!is_mito, ]
dim(spe)
```

Example 88 (r):
```r
# remove mitochondrial genes
spe <- spe[!is_mito, ]
dim(spe)
```

Example 89 (r):
```r
# remove mitochondrial genes
spe <- spe[!is_mito, ]
dim(spe)
```

Example 90 (unknown):
```unknown
##  [1] 33525  3614
```

Example 91 (unknown):
```unknown
##  [1] 33525  3614
```

Example 92 (unknown):
```unknown
# fit mean-variance relationship, decomposing variance into 
# technical and biological components
dec <- modelGeneVar(spe)

# select top HVGs
top_hvgs <- getTopHVGs(dec, prop = 0.1)

# number of HVGs selected
length(top_hvgs)
```

Example 93 (r):
```r
# fit mean-variance relationship, decomposing variance into 
# technical and biological components
dec <- modelGeneVar(spe)

# select top HVGs
top_hvgs <- getTopHVGs(dec, prop = 0.1)

# number of HVGs selected
length(top_hvgs)
```

Example 94 (r):
```r
# fit mean-variance relationship, decomposing variance into 
# technical and biological components
dec <- modelGeneVar(spe)

# select top HVGs
top_hvgs <- getTopHVGs(dec, prop = 0.1)

# number of HVGs selected
length(top_hvgs)
```

Example 95 (unknown):
```unknown
##  [1] 1424
```

Example 96 (unknown):
```unknown
##  [1] 1424
```

Example 97 (unknown):
```unknown
# using scater package
set.seed(123)
spe <- runPCA(spe, subset_row = top_hvgs)
spe <- runUMAP(spe, dimred = "PCA")

reducedDimNames(spe)
```

Example 98 (r):
```r
# using scater package
set.seed(123)
spe <- runPCA(spe, subset_row = top_hvgs)
spe <- runUMAP(spe, dimred = "PCA")

reducedDimNames(spe)
```

Example 99 (r):
```r
# using scater package
set.seed(123)
spe <- runPCA(spe, subset_row = top_hvgs)
spe <- runUMAP(spe, dimred = "PCA")

reducedDimNames(spe)
```

Example 100 (unknown):
```unknown
##  [1] "PCA"  "UMAP"
```

Example 101 (unknown):
```unknown
##  [1] "PCA"  "UMAP"
```

Example 102 (unknown):
```unknown
dim(reducedDim(spe, "PCA"))
```

Example 103 (r):
```r
dim(reducedDim(spe, "PCA"))
```

Example 104 (r):
```r
dim(reducedDim(spe, "PCA"))
```

Example 105 (unknown):
```unknown
##  [1] 3614   50
```

Example 106 (unknown):
```unknown
##  [1] 3614   50
```

Example 107 (unknown):
```unknown
dim(reducedDim(spe, "UMAP"))
```

Example 108 (r):
```r
dim(reducedDim(spe, "UMAP"))
```

Example 109 (r):
```r
dim(reducedDim(spe, "UMAP"))
```

Example 110 (unknown):
```unknown
##  [1] 3614    2
```

Example 111 (unknown):
```unknown
##  [1] 3614    2
```

Example 112 (unknown):
```unknown
# update column names for plotting
colnames(reducedDim(spe, "UMAP")) <- paste0("UMAP", 1:2)
```

Example 113 (r):
```r
# update column names for plotting
colnames(reducedDim(spe, "UMAP")) <- paste0("UMAP", 1:2)
```

Example 114 (r):
```r
# update column names for plotting
colnames(reducedDim(spe, "UMAP")) <- paste0("UMAP", 1:2)
```

Example 115 (unknown):
```unknown
# graph-based clustering
set.seed(123)
k <- 10
g <- buildSNNGraph(spe, k = k, use.dimred = "PCA")
g_walk <- igraph::cluster_walktrap(g)
clus <- g_walk$membership
table(clus)
```

Example 116 (r):
```r
# graph-based clustering
set.seed(123)
k <- 10
g <- buildSNNGraph(spe, k = k, use.dimred = "PCA")
g_walk <- igraph::cluster_walktrap(g)
clus <- g_walk$membership
table(clus)
```

Example 117 (r):
```r
# graph-based clustering
set.seed(123)
k <- 10
g <- buildSNNGraph(spe, k = k, use.dimred = "PCA")
g_walk <- igraph::cluster_walktrap(g)
clus <- g_walk$membership
table(clus)
```

Example 118 (unknown):
```unknown
##  clus
##    1   2   3   4   5   6   7 
##  365 765 875 803 198 370 238
```

Example 119 (unknown):
```unknown
##  clus
##    1   2   3   4   5   6   7 
##  365 765 875 803 198 370 238
```

Example 120 (unknown):
```unknown
# store cluster labels in column 'label' in colData
colLabels(spe) <- factor(clus)
```

Example 121 (r):
```r
# store cluster labels in column 'label' in colData
colLabels(spe) <- factor(clus)
```

Example 122 (r):
```r
# store cluster labels in column 'label' in colData
colLabels(spe) <- factor(clus)
```

Example 123 (unknown):
```unknown
ground_truth
```

Example 124 (unknown):
```unknown
# plot cluster labels in x-y space
plotCoords(spe, annotate = "label", pal = "libd_layer_colors")
```

Example 125 (r):
```r
# plot cluster labels in x-y space
plotCoords(spe, annotate = "label", pal = "libd_layer_colors")
```

Example 126 (r):
```r
# plot cluster labels in x-y space
plotCoords(spe, annotate = "label", pal = "libd_layer_colors")
```

Example 127 (unknown):
```unknown
# plot manually annotated reference labels
plotCoords(spe, annotate = "ground_truth", pal = "libd_layer_colors")
```

Example 128 (r):
```r
# plot manually annotated reference labels
plotCoords(spe, annotate = "ground_truth", pal = "libd_layer_colors")
```

Example 129 (r):
```r
# plot manually annotated reference labels
plotCoords(spe, annotate = "ground_truth", pal = "libd_layer_colors")
```

Example 130 (unknown):
```unknown
# plot clusters labels in UMAP dimensions
plotDimRed(spe, plot_type = "UMAP", annotate = "label", 
           pal = "libd_layer_colors")
```

Example 131 (r):
```r
# plot clusters labels in UMAP dimensions
plotDimRed(spe, plot_type = "UMAP", annotate = "label", 
           pal = "libd_layer_colors")
```

Example 132 (r):
```r
# plot clusters labels in UMAP dimensions
plotDimRed(spe, plot_type = "UMAP", annotate = "label", 
           pal = "libd_layer_colors")
```

Example 133 (unknown):
```unknown
# using scran package
mgs <- findMarkers(spe, groups = spe$label, 
                   test = "binom", direction = "up")
top <- lapply(mgs, \(df) rownames(df)[df$Top <= 2])
length(top <- unique(unlist(top)))
```

Example 134 (r):
```r
# using scran package
mgs <- findMarkers(spe, groups = spe$label, 
                   test = "binom", direction = "up")
top <- lapply(mgs, \(df) rownames(df)[df$Top <= 2])
length(top <- unique(unlist(top)))
```

Example 135 (r):
```r
# using scran package
mgs <- findMarkers(spe, groups = spe$label, 
                   test = "binom", direction = "up")
top <- lapply(mgs, \(df) rownames(df)[df$Top <= 2])
length(top <- unique(unlist(top)))
```

Example 136 (unknown):
```unknown
pbs <- aggregateAcrossCells(spe, 
  ids = spe$label, subset.row = top, 
  use.assay.type = "logcounts", statistics = "mean")

# use gene symbols as feature names
mtx <- t(assay(pbs))
colnames(mtx) <- rowData(pbs)$gene_name

# plot using pheatmap package
pheatmap(mat = mtx, scale = "column")
```

Example 137 (r):
```r
pbs <- aggregateAcrossCells(spe, 
  ids = spe$label, subset.row = top, 
  use.assay.type = "logcounts", statistics = "mean")

# use gene symbols as feature names
mtx <- t(assay(pbs))
colnames(mtx) <- rowData(pbs)$gene_name

# plot using pheatmap package
pheatmap(mat = mtx, scale = "column")
```

Example 138 (r):
```r
pbs <- aggregateAcrossCells(spe, 
  ids = spe$label, subset.row = top, 
  use.assay.type = "logcounts", statistics = "mean")

# use gene symbols as feature names
mtx <- t(assay(pbs))
colnames(mtx) <- rowData(pbs)$gene_name

# plot using pheatmap package
pheatmap(mat = mtx, scale = "column")
```

Example 139 (unknown):
```unknown
spatialLIBD
```

Example 140 (unknown):
```unknown
spatialLIBD::run_app(spe)
```

Example 141 (unknown):
```unknown
SpatialExperiment
```

Example 142 (unknown):
```unknown
spatialLIBD
```

Example 143 (unknown):
```unknown
spatialLIBD::run_app(spatialLIBD::fetch_data('spe'))
```

Example 144 (unknown):
```unknown
spatialLIBD::run_app(spatialLIBD::fetch_data('spe'))
```

Example 145 (unknown):
```unknown
spatialLIBD
```

Example 146 (unknown):
```unknown
spatialLIBD
```

Example 147 (unknown):
```unknown
spatialLIBD
```

Example 148 (unknown):
```unknown
spatialLIBD
```

Example 149 (unknown):
```unknown
library(BiocFileCache)  # for downloading and storing data
library(rtracklayer)  # for importing gene annotation files
```

Example 150 (r):
```r
library(BiocFileCache)  # for downloading and storing data
library(rtracklayer)  # for importing gene annotation files
```

Example 151 (r):
```r
library(BiocFileCache)  # for downloading and storing data
library(rtracklayer)  # for importing gene annotation files
```

Example 152 (javascript):
```javascript
# identify interesting markers for each cluster
interesting <- sapply(mgs, function(x) x$Top <= 5)
colnames(interesting) <- paste0("gene_interest_", seq_len(length(mgs)))
rowData(spe) <- cbind(rowData(spe), interesting)
```

Example 153 (r):
```r
# identify interesting markers for each cluster
interesting <- sapply(mgs, function(x) x$Top <= 5)
colnames(interesting) <- paste0("gene_interest_", seq_len(length(mgs)))
rowData(spe) <- cbind(rowData(spe), interesting)
```

Example 154 (r):
```r
# identify interesting markers for each cluster
interesting <- sapply(mgs, function(x) x$Top <= 5)
colnames(interesting) <- paste0("gene_interest_", seq_len(length(mgs)))
rowData(spe) <- cbind(rowData(spe), interesting)
```

Example 155 (unknown):
```unknown
# add some information used by spatialLIBD
spe$key <- paste0(spe$sample_id, "_", colnames(spe))
spe$sum_umi <- colSums(counts(spe))
spe$sum_gene <- colSums(counts(spe) > 0)
```

Example 156 (r):
```r
# add some information used by spatialLIBD
spe$key <- paste0(spe$sample_id, "_", colnames(spe))
spe$sum_umi <- colSums(counts(spe))
spe$sum_gene <- colSums(counts(spe) > 0)
```

Example 157 (r):
```r
# add some information used by spatialLIBD
spe$key <- paste0(spe$sample_id, "_", colnames(spe))
spe$sum_umi <- colSums(counts(spe))
spe$sum_gene <- colSums(counts(spe) > 0)
```

Example 158 (unknown):
```unknown
# download Gencode v32 GTF file and cache it
bfc <- BiocFileCache::BiocFileCache()
gtf_cache <- BiocFileCache::bfcrpath(
    bfc,
    paste0(
        "ftp://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/",
        "release_32/gencode.v32.annotation.gtf.gz"
    )
)
```

Example 159 (r):
```r
# download Gencode v32 GTF file and cache it
bfc <- BiocFileCache::BiocFileCache()
gtf_cache <- BiocFileCache::bfcrpath(
    bfc,
    paste0(
        "ftp://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/",
        "release_32/gencode.v32.annotation.gtf.gz"
    )
)
```

Example 160 (r):
```r
# download Gencode v32 GTF file and cache it
bfc <- BiocFileCache::BiocFileCache()
gtf_cache <- BiocFileCache::bfcrpath(
    bfc,
    paste0(
        "ftp://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/",
        "release_32/gencode.v32.annotation.gtf.gz"
    )
)
```

Example 161 (unknown):
```unknown
##  adding rname 'ftp://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_32/gencode.v32.annotation.gtf.gz'
```

Example 162 (unknown):
```unknown
##  adding rname 'ftp://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_32/gencode.v32.annotation.gtf.gz'
```

Example 163 (unknown):
```unknown
# show GTF cache location
gtf_cache
```

Example 164 (r):
```r
# show GTF cache location
gtf_cache
```

Example 165 (r):
```r
# show GTF cache location
gtf_cache
```

Example 166 (unknown):
```unknown
##                                                                      BFC9 
##  "/root/.cache/R/BiocFileCache/73a6f27e232_gencode.v32.annotation.gtf.gz"
```

Example 167 (unknown):
```unknown
##                                                                      BFC9 
##  "/root/.cache/R/BiocFileCache/73a6f27e232_gencode.v32.annotation.gtf.gz"
```

Example 168 (python):
```python
# import into R (takes ~1 min)
gtf <- rtracklayer::import(gtf_cache)

# subset to genes only
gtf <- gtf[gtf$type == "gene"]

# remove the .x part of the gene IDs
gtf$gene_id <- gsub("\\..*", "", gtf$gene_id)

# set the names to be the gene IDs
names(gtf) <- gtf$gene_id

# match the genes
match_genes <- match(rowData(spe)$gene_id, gtf$gene_id)
table(is.na(match_genes))
```

Example 169 (r):
```r
# import into R (takes ~1 min)
gtf <- rtracklayer::import(gtf_cache)

# subset to genes only
gtf <- gtf[gtf$type == "gene"]

# remove the .x part of the gene IDs
gtf$gene_id <- gsub("\\..*", "", gtf$gene_id)

# set the names to be the gene IDs
names(gtf) <- gtf$gene_id

# match the genes
match_genes <- match(rowData(spe)$gene_id, gtf$gene_id)
table(is.na(match_genes))
```

Example 170 (r):
```r
# import into R (takes ~1 min)
gtf <- rtracklayer::import(gtf_cache)

# subset to genes only
gtf <- gtf[gtf$type == "gene"]

# remove the .x part of the gene IDs
gtf$gene_id <- gsub("\\..*", "", gtf$gene_id)

# set the names to be the gene IDs
names(gtf) <- gtf$gene_id

# match the genes
match_genes <- match(rowData(spe)$gene_id, gtf$gene_id)
table(is.na(match_genes))
```

Example 171 (unknown):
```unknown
##  
##  FALSE  TRUE 
##  33267   258
```

Example 172 (unknown):
```unknown
##  
##  FALSE  TRUE 
##  33267   258
```

Example 173 (python):
```python
# drop the few genes for which we don't have information
spe <- spe[!is.na(match_genes), ]
match_genes <- match_genes[!is.na(match_genes)]

# keep only some columns from the gtf
mcols(gtf) <- mcols(gtf)[, c("source", "type", "gene_id", "gene_name", "gene_type")]

# save the "interesting" columns from our original spe object
interesting <- rowData(spe)[, grepl("interest", colnames(rowData(spe)))]

# add gene info to spe object
rowRanges(spe) <- gtf[match_genes]

# add back the "interesting" columns
rowData(spe) <- cbind(rowData(spe), interesting)

# inspect the gene annotation data we added
rowRanges(spe)
```

Example 174 (r):
```r
# drop the few genes for which we don't have information
spe <- spe[!is.na(match_genes), ]
match_genes <- match_genes[!is.na(match_genes)]

# keep only some columns from the gtf
mcols(gtf) <- mcols(gtf)[, c("source", "type", "gene_id", "gene_name", "gene_type")]

# save the "interesting" columns from our original spe object
interesting <- rowData(spe)[, grepl("interest", colnames(rowData(spe)))]

# add gene info to spe object
rowRanges(spe) <- gtf[match_genes]

# add back the "interesting" columns
rowData(spe) <- cbind(rowData(spe), interesting)

# inspect the gene annotation data we added
rowRanges(spe)
```

Example 175 (r):
```r
# drop the few genes for which we don't have information
spe <- spe[!is.na(match_genes), ]
match_genes <- match_genes[!is.na(match_genes)]

# keep only some columns from the gtf
mcols(gtf) <- mcols(gtf)[, c("source", "type", "gene_id", "gene_name", "gene_type")]

# save the "interesting" columns from our original spe object
interesting <- rowData(spe)[, grepl("interest", colnames(rowData(spe)))]

# add gene info to spe object
rowRanges(spe) <- gtf[match_genes]

# add back the "interesting" columns
rowData(spe) <- cbind(rowData(spe), interesting)

# inspect the gene annotation data we added
rowRanges(spe)
```

Example 176 (python):
```python
##  GRanges object with 33267 ranges and 12 metadata columns:
##                    seqnames            ranges strand |   source     type
##                       <Rle>         <IRanges>  <Rle> | <factor> <factor>
##    ENSG00000243485     chr1       29554-31109      + |   HAVANA     gene
##    ENSG00000237613     chr1       34554-36081      - |   HAVANA     gene
##    ENSG00000186092     chr1       65419-71585      + |   HAVANA     gene
##    ENSG00000238009     chr1      89295-133723      - |   HAVANA     gene
##    ENSG00000239945     chr1       89551-91105      - |   HAVANA     gene
##                ...      ...               ...    ... .      ...      ...
##    ENSG00000160298    chr21 46300181-46323875      - |   HAVANA     gene
##    ENSG00000160299    chr21 46324141-46445769      + |   HAVANA     gene
##    ENSG00000160305    chr21 46458891-46570015      + |   HAVANA     gene
##    ENSG00000160307    chr21 46598604-46605208      - |   HAVANA     gene
##    ENSG00000160310    chr21 46635595-46665124      + |   HAVANA     gene
##                            gene_id   gene_name      gene_type gene_interest_1
##                        <character> <character>    <character>       <logical>
##    ENSG00000243485 ENSG00000243485 MIR1302-2HG         lncRNA            TRUE
##    ENSG00000237613 ENSG00000237613     FAM138A         lncRNA            TRUE
##    ENSG00000186092 ENSG00000186092       OR4F5 protein_coding            TRUE
##    ENSG00000238009 ENSG00000238009  AL627309.1         lncRNA            TRUE
##    ENSG00000239945 ENSG00000239945  AL627309.3         lncRNA            TRUE
##                ...             ...         ...            ...             ...
##    ENSG00000160298 ENSG00000160298    C21orf58 protein_coding           FALSE
##    ENSG00000160299 ENSG00000160299        PCNT protein_coding           FALSE
##    ENSG00000160305 ENSG00000160305       DIP2A protein_coding           FALSE
##    ENSG00000160307 ENSG00000160307       S100B protein_coding           FALSE
##    ENSG00000160310 ENSG00000160310       PRMT2 protein_coding           FALSE
##                    gene_interest_2 gene_interest_3 gene_interest_4
##                          <logical>       <logical>       <logical>
##    ENSG00000243485            TRUE            TRUE            TRUE
##    ENSG00000237613            TRUE            TRUE            TRUE
##    ENSG00000186092            TRUE            TRUE            TRUE
##    ENSG00000238009            TRUE            TRUE            TRUE
##    ENSG00000239945            TRUE            TRUE            TRUE
##                ...             ...             ...             ...
##    ENSG00000160298           FALSE           FALSE           FALSE
##    ENSG00000160299           FALSE           FALSE           FALSE
##    ENSG00000160305           FALSE           FALSE           FALSE
##    ENSG00000160307           FALSE           FALSE           FALSE
##    ENSG00000160310           FALSE           FALSE           FALSE
##                    gene_interest_5 gene_interest_6 gene_interest_7
##                          <logical>       <logical>       <logical>
##    ENSG00000243485            TRUE            TRUE            TRUE
##    ENSG00000237613            TRUE            TRUE            TRUE
##    ENSG00000186092            TRUE            TRUE            TRUE
##    ENSG00000238009            TRUE            TRUE            TRUE
##    ENSG00000239945            TRUE            TRUE            TRUE
##                ...             ...             ...             ...
##    ENSG00000160298           FALSE           FALSE           FALSE
##    ENSG00000160299           FALSE           FALSE           FALSE
##    ENSG00000160305           FALSE           FALSE           FALSE
##    ENSG00000160307           FALSE           FALSE           FALSE
##    ENSG00000160310           FALSE           FALSE           FALSE
##    -------
##    seqinfo: 25 sequences from an unspecified genome; no seqlengths
```

Example 177 (python):
```python
##  GRanges object with 33267 ranges and 12 metadata columns:
##                    seqnames            ranges strand |   source     type
##                       <Rle>         <IRanges>  <Rle> | <factor> <factor>
##    ENSG00000243485     chr1       29554-31109      + |   HAVANA     gene
##    ENSG00000237613     chr1       34554-36081      - |   HAVANA     gene
##    ENSG00000186092     chr1       65419-71585      + |   HAVANA     gene
##    ENSG00000238009     chr1      89295-133723      - |   HAVANA     gene
##    ENSG00000239945     chr1       89551-91105      - |   HAVANA     gene
##                ...      ...               ...    ... .      ...      ...
##    ENSG00000160298    chr21 46300181-46323875      - |   HAVANA     gene
##    ENSG00000160299    chr21 46324141-46445769      + |   HAVANA     gene
##    ENSG00000160305    chr21 46458891-46570015      + |   HAVANA     gene
##    ENSG00000160307    chr21 46598604-46605208      - |   HAVANA     gene
##    ENSG00000160310    chr21 46635595-46665124      + |   HAVANA     gene
##                            gene_id   gene_name      gene_type gene_interest_1
##                        <character> <character>    <character>       <logical>
##    ENSG00000243485 ENSG00000243485 MIR1302-2HG         lncRNA            TRUE
##    ENSG00000237613 ENSG00000237613     FAM138A         lncRNA            TRUE
##    ENSG00000186092 ENSG00000186092       OR4F5 protein_coding            TRUE
##    ENSG00000238009 ENSG00000238009  AL627309.1         lncRNA            TRUE
##    ENSG00000239945 ENSG00000239945  AL627309.3         lncRNA            TRUE
##                ...             ...         ...            ...             ...
##    ENSG00000160298 ENSG00000160298    C21orf58 protein_coding           FALSE
##    ENSG00000160299 ENSG00000160299        PCNT protein_coding           FALSE
##    ENSG00000160305 ENSG00000160305       DIP2A protein_coding           FALSE
##    ENSG00000160307 ENSG00000160307       S100B protein_coding           FALSE
##    ENSG00000160310 ENSG00000160310       PRMT2 protein_coding           FALSE
##                    gene_interest_2 gene_interest_3 gene_interest_4
##                          <logical>       <logical>       <logical>
##    ENSG00000243485            TRUE            TRUE            TRUE
##    ENSG00000237613            TRUE            TRUE            TRUE
##    ENSG00000186092            TRUE            TRUE            TRUE
##    ENSG00000238009            TRUE            TRUE            TRUE
##    ENSG00000239945            TRUE            TRUE            TRUE
##                ...             ...             ...             ...
##    ENSG00000160298           FALSE           FALSE           FALSE
##    ENSG00000160299           FALSE           FALSE           FALSE
##    ENSG00000160305           FALSE           FALSE           FALSE
##    ENSG00000160307           FALSE           FALSE           FALSE
##    ENSG00000160310           FALSE           FALSE           FALSE
##                    gene_interest_5 gene_interest_6 gene_interest_7
##                          <logical>       <logical>       <logical>
##    ENSG00000243485            TRUE            TRUE            TRUE
##    ENSG00000237613            TRUE            TRUE            TRUE
##    ENSG00000186092            TRUE            TRUE            TRUE
##    ENSG00000238009            TRUE            TRUE            TRUE
##    ENSG00000239945            TRUE            TRUE            TRUE
##                ...             ...             ...             ...
##    ENSG00000160298           FALSE           FALSE           FALSE
##    ENSG00000160299           FALSE           FALSE           FALSE
##    ENSG00000160305           FALSE           FALSE           FALSE
##    ENSG00000160307           FALSE           FALSE           FALSE
##    ENSG00000160310           FALSE           FALSE           FALSE
##    -------
##    seqinfo: 25 sequences from an unspecified genome; no seqlengths
```

Example 178 (unknown):
```unknown
spatialLIBD
```

Example 179 (unknown):
```unknown
# add information used by spatialLIBD
rowData(spe)$gene_search <- paste0(
    rowData(spe)$gene_name, "; ", rowData(spe)$gene_id
)

# compute chrM expression and chrM expression ratio
is_mito <- which(seqnames(spe) == "chrM")
spe$expr_chrM <- colSums(counts(spe)[is_mito, , drop = FALSE])
spe$expr_chrM_ratio <- spe$expr_chrM / spe$sum_umi
```

Example 180 (r):
```r
# add information used by spatialLIBD
rowData(spe)$gene_search <- paste0(
    rowData(spe)$gene_name, "; ", rowData(spe)$gene_id
)

# compute chrM expression and chrM expression ratio
is_mito <- which(seqnames(spe) == "chrM")
spe$expr_chrM <- colSums(counts(spe)[is_mito, , drop = FALSE])
spe$expr_chrM_ratio <- spe$expr_chrM / spe$sum_umi
```

Example 181 (r):
```r
# add information used by spatialLIBD
rowData(spe)$gene_search <- paste0(
    rowData(spe)$gene_name, "; ", rowData(spe)$gene_id
)

# compute chrM expression and chrM expression ratio
is_mito <- which(seqnames(spe) == "chrM")
spe$expr_chrM <- colSums(counts(spe)[is_mito, , drop = FALSE])
spe$expr_chrM_ratio <- spe$expr_chrM / spe$sum_umi
```

Example 182 (unknown):
```unknown
# add a variable for saving the manual annotations
spe$ManualAnnotation <- "NA"

# remove genes with no data
no_expr <- which(rowSums(counts(spe)) == 0)

# number of genes with no counts
length(no_expr)
```

Example 183 (r):
```r
# add a variable for saving the manual annotations
spe$ManualAnnotation <- "NA"

# remove genes with no data
no_expr <- which(rowSums(counts(spe)) == 0)

# number of genes with no counts
length(no_expr)
```

Example 184 (r):
```r
# add a variable for saving the manual annotations
spe$ManualAnnotation <- "NA"

# remove genes with no data
no_expr <- which(rowSums(counts(spe)) == 0)

# number of genes with no counts
length(no_expr)
```

Example 185 (unknown):
```unknown
##  [1] 11547
```

Example 186 (unknown):
```unknown
##  [1] 11547
```

Example 187 (unknown):
```unknown
# compute percent of genes with no counts
length(no_expr) / nrow(spe) * 100
```

Example 188 (r):
```r
# compute percent of genes with no counts
length(no_expr) / nrow(spe) * 100
```

Example 189 (r):
```r
# compute percent of genes with no counts
length(no_expr) / nrow(spe) * 100
```

Example 190 (unknown):
```unknown
##  [1] 34.71007
```

Example 191 (unknown):
```unknown
##  [1] 34.71007
```

Example 192 (unknown):
```unknown
spe <- spe[-no_expr, , drop = FALSE]

# remove spots without counts
summary(spe$sum_umi)
```

Example 193 (r):
```r
spe <- spe[-no_expr, , drop = FALSE]

# remove spots without counts
summary(spe$sum_umi)
```

Example 194 (r):
```r
spe <- spe[-no_expr, , drop = FALSE]

# remove spots without counts
summary(spe$sum_umi)
```

Example 195 (unknown):
```unknown
##     Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
##      537    2400    3442    3849    4921   15862
```

Example 196 (unknown):
```unknown
##     Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
##      537    2400    3442    3849    4921   15862
```

Example 197 (python):
```python
# if we had spots with no counts, we would remove them
if (any(spe$sum_umi == 0)) {
    spots_no_counts <- which(spe$sum_umi == 0)
    # number of spots with no counts
    print(length(spots_no_counts))
    # percent of spots with no counts
    print(length(spots_no_counts) / ncol(spe) * 100)
    spe <- spe[, -spots_no_counts, drop = FALSE]
}
```

Example 198 (r):
```r
# if we had spots with no counts, we would remove them
if (any(spe$sum_umi == 0)) {
    spots_no_counts <- which(spe$sum_umi == 0)
    # number of spots with no counts
    print(length(spots_no_counts))
    # percent of spots with no counts
    print(length(spots_no_counts) / ncol(spe) * 100)
    spe <- spe[, -spots_no_counts, drop = FALSE]
}
```

Example 199 (r):
```r
# if we had spots with no counts, we would remove them
if (any(spe$sum_umi == 0)) {
    spots_no_counts <- which(spe$sum_umi == 0)
    # number of spots with no counts
    print(length(spots_no_counts))
    # percent of spots with no counts
    print(length(spots_no_counts) / ncol(spe) * 100)
    spe <- spe[, -spots_no_counts, drop = FALSE]
}
```

Example 200 (unknown):
```unknown
spatialLIBD::check_spe()
```

Example 201 (unknown):
```unknown
# run check_spe() function
spatialLIBD::check_spe(spe)
```

Example 202 (r):
```r
# run check_spe() function
spatialLIBD::check_spe(spe)
```

Example 203 (r):
```r
# run check_spe() function
spatialLIBD::check_spe(spe)
```

Example 204 (python):
```python
##  class: SpatialExperiment 
##  dim: 21720 3614 
##  metadata(0):
##  assays(2): counts logcounts
##  rownames(21720): ENSG00000243485 ENSG00000238009 ... ENSG00000160307
##    ENSG00000160310
##  rowData names(13): source type ... gene_interest_7 gene_search
##  colnames(3614): AAACAAGTATCTCCCA-1 AAACAATCTACTAGCA-1 ...
##    TTGTTTGTATTACACG-1 TTGTTTGTGTAAATTC-1
##  colData names(26): barcode_id sample_id ... expr_chrM_ratio
##    ManualAnnotation
##  reducedDimNames(2): PCA UMAP
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 205 (python):
```python
##  class: SpatialExperiment 
##  dim: 21720 3614 
##  metadata(0):
##  assays(2): counts logcounts
##  rownames(21720): ENSG00000243485 ENSG00000238009 ... ENSG00000160307
##    ENSG00000160310
##  rowData names(13): source type ... gene_interest_7 gene_search
##  colnames(3614): AAACAAGTATCTCCCA-1 AAACAATCTACTAGCA-1 ...
##    TTGTTTGTATTACACG-1 TTGTTTGTGTAAATTC-1
##  colData names(26): barcode_id sample_id ... expr_chrM_ratio
##    ManualAnnotation
##  reducedDimNames(2): PCA UMAP
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 206 (unknown):
```unknown
spatialLIBD::vis_gene()
```

Example 207 (unknown):
```unknown
# sum of UMI
spatialLIBD::vis_gene(
    spe = spe,
    sampleid = "sample_151673",
    geneid = "sum_umi"
)
```

Example 208 (r):
```r
# sum of UMI
spatialLIBD::vis_gene(
    spe = spe,
    sampleid = "sample_151673",
    geneid = "sum_umi"
)
```

Example 209 (r):
```r
# sum of UMI
spatialLIBD::vis_gene(
    spe = spe,
    sampleid = "sample_151673",
    geneid = "sum_umi"
)
```

Example 210 (unknown):
```unknown
# PCP4 (layer 5 marker gene)
spatialLIBD::vis_gene(
    spe = spe,
    sampleid = "sample_151673",
    geneid = rowData(spe)$gene_search[which(rowData(spe)$gene_name == "PCP4")]
)
```

Example 211 (r):
```r
# PCP4 (layer 5 marker gene)
spatialLIBD::vis_gene(
    spe = spe,
    sampleid = "sample_151673",
    geneid = rowData(spe)$gene_search[which(rowData(spe)$gene_name == "PCP4")]
)
```

Example 212 (r):
```r
# PCP4 (layer 5 marker gene)
spatialLIBD::vis_gene(
    spe = spe,
    sampleid = "sample_151673",
    geneid = rowData(spe)$gene_search[which(rowData(spe)$gene_name == "PCP4")]
)
```

Example 213 (unknown):
```unknown
spatialLIBD
```

Example 214 (unknown):
```unknown
spatialLIBD::run_app()
```

Example 215 (unknown):
```unknown
# explore all the variables we can use
colData(spe)
```

Example 216 (r):
```r
# explore all the variables we can use
colData(spe)
```

Example 217 (r):
```r
# explore all the variables we can use
colData(spe)
```

Example 218 (unknown):
```unknown
##  DataFrame with 3614 rows and 26 columns
##                             barcode_id     sample_id in_tissue array_row
##                            <character>   <character> <integer> <integer>
##  AAACAAGTATCTCCCA-1 AAACAAGTATCTCCCA-1 sample_151673         1        50
##  AAACAATCTACTAGCA-1 AAACAATCTACTAGCA-1 sample_151673         1         3
##  AAACACCAATAACTGC-1 AAACACCAATAACTGC-1 sample_151673         1        59
##  AAACAGAGCGACTCCT-1 AAACAGAGCGACTCCT-1 sample_151673         1        14
##  AAACAGCTTTCAGAAG-1 AAACAGCTTTCAGAAG-1 sample_151673         1        43
##  ...                               ...           ...       ...       ...
##  TTGTTTCACATCCAGG-1 TTGTTTCACATCCAGG-1 sample_151673         1        58
##  TTGTTTCATTAGTCTA-1 TTGTTTCATTAGTCTA-1 sample_151673         1        60
##  TTGTTTCCATACAACT-1 TTGTTTCCATACAACT-1 sample_151673         1        45
##  TTGTTTGTATTACACG-1 TTGTTTGTATTACACG-1 sample_151673         1        73
##  TTGTTTGTGTAAATTC-1 TTGTTTGTGTAAATTC-1 sample_151673         1         7
##                     array_col ground_truth   reference cell_count       sum
##                     <integer>  <character> <character>  <integer> <numeric>
##  AAACAAGTATCTCCCA-1       102       Layer3      Layer3          6      8458
##  AAACAATCTACTAGCA-1        43       Layer1      Layer1         16      1667
##  AAACACCAATAACTGC-1        19           WM          WM          5      3769
##  AAACAGAGCGACTCCT-1        94       Layer3      Layer3          2      5433
##  AAACAGCTTTCAGAAG-1         9       Layer5      Layer5          4      4278
##  ...                      ...          ...         ...        ...       ...
##  TTGTTTCACATCCAGG-1        42           WM          WM          3      4324
##  TTGTTTCATTAGTCTA-1        30           WM          WM          4      2761
##  TTGTTTCCATACAACT-1        27       Layer6      Layer6          3      2322
##  TTGTTTGTATTACACG-1        41           WM          WM         16      2331
##  TTGTTTGTGTAAATTC-1        51       Layer2      Layer2          5      6281
##                      detected subsets_mito_sum subsets_mito_detected
##                     <integer>        <numeric>             <integer>
##  AAACAAGTATCTCCCA-1      3586             1407                    13
##  AAACAATCTACTAGCA-1      1150              204                    11
##  AAACACCAATAACTGC-1      1960              430                    13
##  AAACAGAGCGACTCCT-1      2424             1316                    13
##  AAACAGCTTTCAGAAG-1      2264              651                    12
##  ...                      ...              ...                   ...
##  TTGTTTCACATCCAGG-1      2170              370                    12
##  TTGTTTCATTAGTCTA-1      1560              314                    12
##  TTGTTTCCATACAACT-1      1343              476                    13
##  TTGTTTGTATTACACG-1      1420              308                    12
##  TTGTTTGTGTAAATTC-1      2927              991                    13
##                     subsets_mito_percent     total qc_lib_size qc_detected
##                                <numeric> <numeric>   <logical>   <logical>
##  AAACAAGTATCTCCCA-1              16.6351      8458       FALSE       FALSE
##  AAACAATCTACTAGCA-1              12.2376      1667       FALSE       FALSE
##  AAACACCAATAACTGC-1              11.4089      3769       FALSE       FALSE
##  AAACAGAGCGACTCCT-1              24.2223      5433       FALSE       FALSE
##  AAACAGCTTTCAGAAG-1              15.2174      4278       FALSE       FALSE
##  ...                                 ...       ...         ...         ...
##  TTGTTTCACATCCAGG-1              8.55689      4324       FALSE       FALSE
##  TTGTTTCATTAGTCTA-1             11.37269      2761       FALSE       FALSE
##  TTGTTTCCATACAACT-1             20.49957      2322       FALSE       FALSE
##  TTGTTTGTATTACACG-1             13.21321      2331       FALSE       FALSE
##  TTGTTTGTGTAAATTC-1             15.77774      6281       FALSE       FALSE
##                       qc_mito   discard sizeFactor    label
##                     <logical> <logical>  <numeric> <factor>
##  AAACAAGTATCTCCCA-1     FALSE     FALSE   1.834415        4
##  AAACAATCTACTAGCA-1     FALSE     FALSE   0.361548        6
##  AAACACCAATAACTGC-1     FALSE     FALSE   0.817440        1
##  AAACAGAGCGACTCCT-1     FALSE     FALSE   1.178338        2
##  AAACAGCTTTCAGAAG-1     FALSE     FALSE   0.927835        4
##  ...                      ...       ...        ...      ...
##  TTGTTTCACATCCAGG-1     FALSE     FALSE   0.937812        1
##  TTGTTTCATTAGTCTA-1     FALSE     FALSE   0.598820        1
##  TTGTTTCCATACAACT-1     FALSE     FALSE   0.503608        5
##  TTGTTTGTATTACACG-1     FALSE     FALSE   0.505559        7
##  TTGTTTGTGTAAATTC-1     FALSE     FALSE   1.362256        2
##                                        key   sum_umi  sum_gene expr_chrM
##                                <character> <numeric> <integer> <numeric>
##  AAACAAGTATCTCCCA-1 sample_151673_AAACAA..      7051      3573         0
##  AAACAATCTACTAGCA-1 sample_151673_AAACAA..      1463      1139         0
##  AAACACCAATAACTGC-1 sample_151673_AAACAC..      3339      1947         0
##  AAACAGAGCGACTCCT-1 sample_151673_AAACAG..      4117      2411         0
##  AAACAGCTTTCAGAAG-1 sample_151673_AAACAG..      3627      2252         0
##  ...                                   ...       ...       ...       ...
##  TTGTTTCACATCCAGG-1 sample_151673_TTGTTT..      3954      2158         0
##  TTGTTTCATTAGTCTA-1 sample_151673_TTGTTT..      2447      1548         0
##  TTGTTTCCATACAACT-1 sample_151673_TTGTTT..      1846      1330         0
##  TTGTTTGTATTACACG-1 sample_151673_TTGTTT..      2023      1408         0
##  TTGTTTGTGTAAATTC-1 sample_151673_TTGTTT..      5290      2914         0
##                     expr_chrM_ratio ManualAnnotation
##                           <numeric>      <character>
##  AAACAAGTATCTCCCA-1               0               NA
##  AAACAATCTACTAGCA-1               0               NA
##  AAACACCAATAACTGC-1               0               NA
##  AAACAGAGCGACTCCT-1               0               NA
##  AAACAGCTTTCAGAAG-1               0               NA
##  ...                            ...              ...
##  TTGTTTCACATCCAGG-1               0               NA
##  TTGTTTCATTAGTCTA-1               0               NA
##  TTGTTTCCATACAACT-1               0               NA
##  TTGTTTGTATTACACG-1               0               NA
##  TTGTTTGTGTAAATTC-1               0               NA
```

Example 219 (unknown):
```unknown
##  DataFrame with 3614 rows and 26 columns
##                             barcode_id     sample_id in_tissue array_row
##                            <character>   <character> <integer> <integer>
##  AAACAAGTATCTCCCA-1 AAACAAGTATCTCCCA-1 sample_151673         1        50
##  AAACAATCTACTAGCA-1 AAACAATCTACTAGCA-1 sample_151673         1         3
##  AAACACCAATAACTGC-1 AAACACCAATAACTGC-1 sample_151673         1        59
##  AAACAGAGCGACTCCT-1 AAACAGAGCGACTCCT-1 sample_151673         1        14
##  AAACAGCTTTCAGAAG-1 AAACAGCTTTCAGAAG-1 sample_151673         1        43
##  ...                               ...           ...       ...       ...
##  TTGTTTCACATCCAGG-1 TTGTTTCACATCCAGG-1 sample_151673         1        58
##  TTGTTTCATTAGTCTA-1 TTGTTTCATTAGTCTA-1 sample_151673         1        60
##  TTGTTTCCATACAACT-1 TTGTTTCCATACAACT-1 sample_151673         1        45
##  TTGTTTGTATTACACG-1 TTGTTTGTATTACACG-1 sample_151673         1        73
##  TTGTTTGTGTAAATTC-1 TTGTTTGTGTAAATTC-1 sample_151673         1         7
##                     array_col ground_truth   reference cell_count       sum
##                     <integer>  <character> <character>  <integer> <numeric>
##  AAACAAGTATCTCCCA-1       102       Layer3      Layer3          6      8458
##  AAACAATCTACTAGCA-1        43       Layer1      Layer1         16      1667
##  AAACACCAATAACTGC-1        19           WM          WM          5      3769
##  AAACAGAGCGACTCCT-1        94       Layer3      Layer3          2      5433
##  AAACAGCTTTCAGAAG-1         9       Layer5      Layer5          4      4278
##  ...                      ...          ...         ...        ...       ...
##  TTGTTTCACATCCAGG-1        42           WM          WM          3      4324
##  TTGTTTCATTAGTCTA-1        30           WM          WM          4      2761
##  TTGTTTCCATACAACT-1        27       Layer6      Layer6          3      2322
##  TTGTTTGTATTACACG-1        41           WM          WM         16      2331
##  TTGTTTGTGTAAATTC-1        51       Layer2      Layer2          5      6281
##                      detected subsets_mito_sum subsets_mito_detected
##                     <integer>        <numeric>             <integer>
##  AAACAAGTATCTCCCA-1      3586             1407                    13
##  AAACAATCTACTAGCA-1      1150              204                    11
##  AAACACCAATAACTGC-1      1960              430                    13
##  AAACAGAGCGACTCCT-1      2424             1316                    13
##  AAACAGCTTTCAGAAG-1      2264              651                    12
##  ...                      ...              ...                   ...
##  TTGTTTCACATCCAGG-1      2170              370                    12
##  TTGTTTCATTAGTCTA-1      1560              314                    12
##  TTGTTTCCATACAACT-1      1343              476                    13
##  TTGTTTGTATTACACG-1      1420              308                    12
##  TTGTTTGTGTAAATTC-1      2927              991                    13
##                     subsets_mito_percent     total qc_lib_size qc_detected
##                                <numeric> <numeric>   <logical>   <logical>
##  AAACAAGTATCTCCCA-1              16.6351      8458       FALSE       FALSE
##  AAACAATCTACTAGCA-1              12.2376      1667       FALSE       FALSE
##  AAACACCAATAACTGC-1              11.4089      3769       FALSE       FALSE
##  AAACAGAGCGACTCCT-1              24.2223      5433       FALSE       FALSE
##  AAACAGCTTTCAGAAG-1              15.2174      4278       FALSE       FALSE
##  ...                                 ...       ...         ...         ...
##  TTGTTTCACATCCAGG-1              8.55689      4324       FALSE       FALSE
##  TTGTTTCATTAGTCTA-1             11.37269      2761       FALSE       FALSE
##  TTGTTTCCATACAACT-1             20.49957      2322       FALSE       FALSE
##  TTGTTTGTATTACACG-1             13.21321      2331       FALSE       FALSE
##  TTGTTTGTGTAAATTC-1             15.77774      6281       FALSE       FALSE
##                       qc_mito   discard sizeFactor    label
##                     <logical> <logical>  <numeric> <factor>
##  AAACAAGTATCTCCCA-1     FALSE     FALSE   1.834415        4
##  AAACAATCTACTAGCA-1     FALSE     FALSE   0.361548        6
##  AAACACCAATAACTGC-1     FALSE     FALSE   0.817440        1
##  AAACAGAGCGACTCCT-1     FALSE     FALSE   1.178338        2
##  AAACAGCTTTCAGAAG-1     FALSE     FALSE   0.927835        4
##  ...                      ...       ...        ...      ...
##  TTGTTTCACATCCAGG-1     FALSE     FALSE   0.937812        1
##  TTGTTTCATTAGTCTA-1     FALSE     FALSE   0.598820        1
##  TTGTTTCCATACAACT-1     FALSE     FALSE   0.503608        5
##  TTGTTTGTATTACACG-1     FALSE     FALSE   0.505559        7
##  TTGTTTGTGTAAATTC-1     FALSE     FALSE   1.362256        2
##                                        key   sum_umi  sum_gene expr_chrM
##                                <character> <numeric> <integer> <numeric>
##  AAACAAGTATCTCCCA-1 sample_151673_AAACAA..      7051      3573         0
##  AAACAATCTACTAGCA-1 sample_151673_AAACAA..      1463      1139         0
##  AAACACCAATAACTGC-1 sample_151673_AAACAC..      3339      1947         0
##  AAACAGAGCGACTCCT-1 sample_151673_AAACAG..      4117      2411         0
##  AAACAGCTTTCAGAAG-1 sample_151673_AAACAG..      3627      2252         0
##  ...                                   ...       ...       ...       ...
##  TTGTTTCACATCCAGG-1 sample_151673_TTGTTT..      3954      2158         0
##  TTGTTTCATTAGTCTA-1 sample_151673_TTGTTT..      2447      1548         0
##  TTGTTTCCATACAACT-1 sample_151673_TTGTTT..      1846      1330         0
##  TTGTTTGTATTACACG-1 sample_151673_TTGTTT..      2023      1408         0
##  TTGTTTGTGTAAATTC-1 sample_151673_TTGTTT..      5290      2914         0
##                     expr_chrM_ratio ManualAnnotation
##                           <numeric>      <character>
##  AAACAAGTATCTCCCA-1               0               NA
##  AAACAATCTACTAGCA-1               0               NA
##  AAACACCAATAACTGC-1               0               NA
##  AAACAGAGCGACTCCT-1               0               NA
##  AAACAGCTTTCAGAAG-1               0               NA
##  ...                            ...              ...
##  TTGTTTCACATCCAGG-1               0               NA
##  TTGTTTCATTAGTCTA-1               0               NA
##  TTGTTTCCATACAACT-1               0               NA
##  TTGTTTGTATTACACG-1               0               NA
##  TTGTTTGTGTAAATTC-1               0               NA
```

Example 220 (unknown):
```unknown
# run our shiny app
if (interactive()) {
    spatialLIBD::run_app(
        spe,
        sce_layer = NULL,
        modeling_results = NULL,
        sig_genes = NULL,
        title = "OSTA spatialLIBD workflow example",
        spe_discrete_vars = c("ground_truth", "label", "ManualAnnotation"),
        spe_continuous_vars = c(
            "cell_count",
            "sum_umi",
            "sum_gene",
            "expr_chrM",
            "expr_chrM_ratio",
            "sum",
            "detected",
            "subsets_mito_sum",
            "subsets_mito_detected",
            "subsets_mito_percent",
            "total",
            "sizeFactor"
        ),
        default_cluster = "label"
    )
}
```

Example 221 (r):
```r
# run our shiny app
if (interactive()) {
    spatialLIBD::run_app(
        spe,
        sce_layer = NULL,
        modeling_results = NULL,
        sig_genes = NULL,
        title = "OSTA spatialLIBD workflow example",
        spe_discrete_vars = c("ground_truth", "label", "ManualAnnotation"),
        spe_continuous_vars = c(
            "cell_count",
            "sum_umi",
            "sum_gene",
            "expr_chrM",
            "expr_chrM_ratio",
            "sum",
            "detected",
            "subsets_mito_sum",
            "subsets_mito_detected",
            "subsets_mito_percent",
            "total",
            "sizeFactor"
        ),
        default_cluster = "label"
    )
}
```

Example 222 (r):
```r
# run our shiny app
if (interactive()) {
    spatialLIBD::run_app(
        spe,
        sce_layer = NULL,
        modeling_results = NULL,
        sig_genes = NULL,
        title = "OSTA spatialLIBD workflow example",
        spe_discrete_vars = c("ground_truth", "label", "ManualAnnotation"),
        spe_continuous_vars = c(
            "cell_count",
            "sum_umi",
            "sum_gene",
            "expr_chrM",
            "expr_chrM_ratio",
            "sum",
            "detected",
            "subsets_mito_sum",
            "subsets_mito_detected",
            "subsets_mito_percent",
            "total",
            "sizeFactor"
        ),
        default_cluster = "label"
    )
}
```

Example 223 (unknown):
```unknown
spatialLIBD
```

Example 224 (unknown):
```unknown
object.size()
```

Example 225 (unknown):
```unknown
# object size
format(object.size(spe), units = "MB")
```

Example 226 (r):
```r
# object size
format(object.size(spe), units = "MB")
```

Example 227 (r):
```r
# object size
format(object.size(spe), units = "MB")
```

Example 228 (unknown):
```unknown
##  [1] "308.1 Mb"
```

Example 229 (unknown):
```unknown
##  [1] "308.1 Mb"
```

Example 230 (unknown):
```unknown
spatialLIBD_demo
```

Example 231 (unknown):
```unknown
##  library("spatialLIBD")
##   library("markdown") # for shinyapps.io
##   
##   ## spatialLIBD uses golem
##   options("golem.app.prod" = TRUE)
##   
##   ## You need this to enable shinyapps to install Bioconductor packages
##   options(repos = BiocManager::repositories())
##   
##   ## Load the data
##   spe <- readRDS("spe_workflow_Visium_spatialLIBD.rds")
##   
##   ## Deploy the website
##   spatialLIBD::run_app(
##       spe,
##       sce_layer = NULL,
##       modeling_results = NULL,
##       sig_genes = NULL,
##       title = "OSTA spatialLIBD workflow example",
##       spe_discrete_vars = c("ground_truth", "label", "ManualAnnotation"),
##       spe_continuous_vars = c(
##           "cell_count",
##           "sum_umi",
##           "sum_gene",
##           "expr_chrM",
##           "expr_chrM_ratio",
##           "sum",
##           "detected",
##           "subsets_mito_sum",
##           "subsets_mito_detected",
##           "subsets_mito_percent",
##           "total",
##           "sizeFactor"
##       ),
##       default_cluster = "label",
##       docs_path = "www"
##   )
```

Example 232 (unknown):
```unknown
##  library("spatialLIBD")
##   library("markdown") # for shinyapps.io
##   
##   ## spatialLIBD uses golem
##   options("golem.app.prod" = TRUE)
##   
##   ## You need this to enable shinyapps to install Bioconductor packages
##   options(repos = BiocManager::repositories())
##   
##   ## Load the data
##   spe <- readRDS("spe_workflow_Visium_spatialLIBD.rds")
##   
##   ## Deploy the website
##   spatialLIBD::run_app(
##       spe,
##       sce_layer = NULL,
##       modeling_results = NULL,
##       sig_genes = NULL,
##       title = "OSTA spatialLIBD workflow example",
##       spe_discrete_vars = c("ground_truth", "label", "ManualAnnotation"),
##       spe_continuous_vars = c(
##           "cell_count",
##           "sum_umi",
##           "sum_gene",
##           "expr_chrM",
##           "expr_chrM_ratio",
##           "sum",
##           "detected",
##           "subsets_mito_sum",
##           "subsets_mito_detected",
##           "subsets_mito_percent",
##           "total",
##           "sizeFactor"
##       ),
##       default_cluster = "label",
##       docs_path = "www"
##   )
```

Example 233 (unknown):
```unknown
spatialLIBD
```

Example 234 (unknown):
```unknown
shinyapps.io
```

Example 235 (unknown):
```unknown
rsconnect::setAccountInfo()
```

Example 236 (unknown):
```unknown
shinyapps.io
```

Example 237 (unknown):
```unknown
##  library('rsconnect')
##   
##   ## Or you can go to your shinyapps.io account and copy this
##   ## Here we do this to keep our information hidden.
##   # load(".deploy_info.Rdata")
##   # rsconnect::setAccountInfo(
##   #     name = deploy_info$name,
##   #     token = deploy_info$token,
##   #     secret = deploy_info$secret
##   # )
##   
##   ## You need this to enable shinyapps to install Bioconductor packages
##   options(repos = BiocManager::repositories())
##   
##   ## Deploy the app, that is, upload it to shinyapps.io
##   rsconnect::deployApp(
##       appFiles = c(
##           "app.R",
##           "spe_workflow_Visium_spatialLIBD.rds",
##           dir("www", full.names = TRUE)
##       ),
##       appName = 'OSTA_spatialLIBD_demo',
##       account = 'libd',
##       server = 'shinyapps.io'
##   )
```

Example 238 (unknown):
```unknown
##  library('rsconnect')
##   
##   ## Or you can go to your shinyapps.io account and copy this
##   ## Here we do this to keep our information hidden.
##   # load(".deploy_info.Rdata")
##   # rsconnect::setAccountInfo(
##   #     name = deploy_info$name,
##   #     token = deploy_info$token,
##   #     secret = deploy_info$secret
##   # )
##   
##   ## You need this to enable shinyapps to install Bioconductor packages
##   options(repos = BiocManager::repositories())
##   
##   ## Deploy the app, that is, upload it to shinyapps.io
##   rsconnect::deployApp(
##       appFiles = c(
##           "app.R",
##           "spe_workflow_Visium_spatialLIBD.rds",
##           dir("www", full.names = TRUE)
##       ),
##       appName = 'OSTA_spatialLIBD_demo',
##       account = 'libd',
##       server = 'shinyapps.io'
##   )
```

Example 239 (unknown):
```unknown
spatialLIBD
```

Example 240 (unknown):
```unknown
spatialLIBD::run_app(docs_path)
```

Example 241 (unknown):
```unknown
spatialLIBD
```

Example 242 (unknown):
```unknown
shinyapps.io
```

Example 243 (unknown):
```unknown
Instance Size
```

Example 244 (unknown):
```unknown
Max Worker Processes
```

Example 245 (unknown):
```unknown
Max Connections
```

Example 246 (unknown):
```unknown
Max Worker Processes
```

Example 247 (unknown):
```unknown
Max Connections
```

Example 248 (unknown):
```unknown
Instance Size
```

Example 249 (unknown):
```unknown
spatialLIBD
```

Example 250 (unknown):
```unknown
spatialLIBD
```

Example 251 (unknown):
```unknown
shinyapps.io
```

---

## 2 Spatial omics – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/bkg-spatial-omics.html

**Contents:**
- Table of contents
- 2 Spatial omics
- 2.1 Introduction
  - 2.1.1 Data modalities and technological platforms
  - 2.1.2 Commercially available platforms
- 2.2 Sequencing-based spatial transcriptomics
- 2.3 Imaging-based spatial transcriptomics
- 2.4 Other types of spatial omics data
  - 2.4.1 Spatial proteomics
  - 2.4.2 Other modalities
- 2.5 Appendix
  - References

Spatial omics (or spatially-resolved omics) refers to a set of recently-developed technologies that enable molecular measurements (e.g. gene expression) with spatial resolution. Spatially-resolved transcriptomics and spatial proteomics were named the Method of the Year 2020 (“Method of the Year 2020: Spatially Resolved Transcriptomics” 2021) and Method of the Year 2024 (“Method of the Year 2024: Spatial Proteomics” 2024) by the journal Nature Methods, and have each become widely applied in a range of biological contexts.

In general, there are now a wide variety of data modalities that can be measured (e.g. gene expression, chromatin accessibility, histone modifications, and antibody-based protein abundance), with diverse measurement streams (e.g. high-throughput sequencing, imaging, and mass spectrometry), all of which give molecular measurements in a spatial context for a given tissue area.

Technological platforms differ drastically in terms of the experimental procedures used (sequence or ion counts versus fluorescence intensities), the feature space (dozens of proteins in imaging mass cytometry, to full transcriptome in Visium or Visium HD, to genome-wide assessments of chromatin accessibility), and spatial resolution (e.g. single-cell resolution, or multiple cells per measurement location). In general, this also means there are tradeoffs between the spatial resolution, number of features, and sensitivity of the assays.

Platforms may be broadly grouped into “sequencing-based” and “imaging-based” technologies; some of the latter can be further classified into “molecule-based” or not. The main platforms are described in more detail below. Sequencing-based platforms tend to provide higher gene coverage (e.g. full transcriptome), while imaging-based platforms tend to provide higher spatial resolution (e.g. single-cell or subcellular resolution).

In this book, we focus on commercially available platforms, since these are the most widely used and accessible. However, the data representations are often similar for other related platforms. The initial chapters of this book are split into separate parts for sequencing-based and imaging-based platforms, since several analysis techniques are specific to each of these, followed by chapters for platform-independent and other analyses.

In the sections below, we give a brief overview of several commercially available platforms. For more in-depth background, several recent reviews are available, covering available platforms, analysis methods, outstanding challenges, and additional topics (Bressan, Battistoni, and Hannon 2023; Moses and Pachter 2022; Tian, Chen, and Macosko 2023; Lundberg and Borner 2019; Gulati et al. 2025; Paul et al. 2021; Mund, Brunner, and Mann 2022; Palla et al. 2022; Moffitt, Lundberg, and Heyn 2022; Rao et al. 2021; Cheng et al. 2023).

Sequencing-based platforms capture molecular information (which could represent gene expression, DNA binding, antibody-conjugated tags, etc.) at a set of spatial measurement locations for a tissue section placed on a slide. The spatial location is tagged via a unique barcode for each measurement location, and reads are summarized (e.g. as counts) according to features such as genes or bins.

The advantage of sequencing is that typically the features represent an untargeted set of molecular entities, thus not requiring panel selection and optimization. In practice, many spatial assays still require panels (e.g. spatial variants of CITE-seq (Liu et al. 2023)), and assays such as Visium (v2 WT) and Visium HD (WT) use transcriptome-wide gene capture panels, and thus cannot always be applied to non-model organisms.

Spatial resolution varies between platforms, and depends on the size and spacing between the spatial measurement locations. Depending on the spatial resolution and tissue cell density in a given biological sample, each spatial measurement location may contain zero, one, or multiple cells. For these platforms, the spatial measurement locations are often referred to as “spots”, “beads”, or “bins”.

Imaging-based platforms (or molecule-based platforms) identify the spatial locations of individual RNA molecules by sequential in situ hybridization (ISH) or in situ sequencing (ISS), for targeted panels of up to hundreds or thousands of genes. Since transcripts are individually identified, the raw data is collected at subcellular spatial resolution.

Image segmentation is used to identify the boundaries of individual cells or nuclei, and assign RNA molecules to cells or nuclei during preprocessing. Segmentation into cells is challenging, especially due to overlapping cells (i.e. cells have 3-dimensional organization and the plane that a tissue section represents may have material from multiple cells at a given x/y location). After segmentation, gene counts may be aggregated to the cell level, or analyses may be performed directly at the molecule level. Cell-level analyses may re-use methods developed for spot-level spatial transcriptomics data or single-cell data.

The selection of targeted sets of biologically informative genes for an experiment, referred to as panel design, is a key consideration during experimental design (Baran and Doğan 2023; Kuemmerle et al. 2024; Y. Zhang et al. 2024). Several commercially available options for targeted gene sets suitable for certain biological contexts are available.

Imaging-based proteomics, also called multiplexed imaging, represents a broad array of spatial detection technologies, the vast majority of which are antibody-based. Semba and Ishimoto (2024) categorize these antibody-based technologies into either “single-shot” (e.g. imaging mass cytometry; IMC) or “multicycle” (e.g. Lunaphore) imaging approaches. Single-shot refers to the set of, for example, heavy metal ions (representing protein presence), resulting from a laser ablation of a pre-stained sample. Multicycle approaches refer to sets of antibodies that are sequentially stained and stripped, with an imaging step at each cycle. The two most common single-shot spatial proteomics platforms are IMC and MIBIscope, with maximum pixel resolution of 0.4 µm and 1 µm, respectively, and each platform measuring upwards of 40 channels (proteins) (Semba and Ishimoto 2024).

While the focus of the data analyses in this book is primarily on spatially-resolved gene and protein expression, here we also mention other modalities or data structures that are adjacent or emerging. These will not be directly covered in the data examples in the book, but some of the analysis steps discussed in the chapters may have applications to these other contexts.

Tissues are three-dimensional (3D) entities that are represented as 2D slices for many of the analyses discussed here. However, there will be various emerging datasets that have measurements made along a third dimension (Schott et al. 2024; Vickovic et al. 2022), whether this is directly measured (e.g. 3D imaging) or indirectly reconstructed from multiple per-slice measurements (Schott et al. 2025). In some cases, the analyses discussed in this book will either still apply, or can be applied successively on multiple slices.

Multi-omics datasets (e.g. RNA expression and protein abundance, or RNA expression and chomatin accessibility) that are collected in a spatial context are now emerging (e.g. (Liu et al. 2023; D. Zhang et al. 2023)). Epigenomic modalities, in particular, may require alternative preprocessing steps, but some of the analyses mentioned in the chapters here could be re-used (e.g. clustering given a low-dimensional embedding) or adapted.

Another emerging modality within a spatial context is the measurement of metabolites, lipids, or proteins via mass spectrometry imaging (MSI), such as MALDI-MSI (H. Zhang et al. 2024); these assays are sometimes known as imaging mass spectrometry. MSI typically involves coating tissues with a matrix layer that promotes the ionization of analytes of interest (e.g. glycans; (Palomino and Muddiman 2025)). Integration of MSI with other spatial modalities (e.g. to reveal cell types) may also be promising.

---

## 22 Sub-cellular analysis – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/img-sub-cellular-analysis.html

**Contents:**
- Table of contents
- 22 Sub-cellular analysis
- 22.1 Preamble
  - 22.1.1 Introduction
  - 22.1.2 Data structure
- 22.2 Quantifying cell compartments
  - 22.2.1 Nucleus versus cell
  - 22.2.2 Bento
  - 22.2.3 SpatialFeatures
- 22.3 Factor modelling
  - 22.3.1 FISHFactor
- 22.4 Subcellular clustering
  - 22.4.1 ClusterMap
- 22.5 Testing for subcellular localisation and co-localisation
  - 22.5.1 CellSP
  - 22.5.2 SpaGNN
- 22.6 Considerations
  - 22.6.1 2D versus 3D
- References

Sub-cellular analysis aims to identify intra-cellular compartmentalization of transcripts, e.g., in the nucleus vs cytoplasm of the cell. Sub-cellular data can capture real biology, and analysis of sub-cellular could help identify biological mechanisms involved in transcript localisation (Cassella and Ephrussi 2022). Variation in intra-cellular localisation of transcripts generates gene expression gradients within the cell that can affect biological processes, such as cell communication and post-transcriptional regulation.

In spatially-resolved transcriptomics (SRT), sub-cellular analysis can be performed with molecule-resolved data generated by imaging-based SRT technologies, such as MERFISH and Xenium, where targeted probes are used to capture specific transcripts and their locations. High-resolution sequencing-based SRT data, such as VisiumHD, have also been employed for sub-cellular analysis (Novoselsky et al. 2025).

Cell segmentation is required, prior to sub-cellular analysis, to generate cell boundaries within which the transcripts can be compartmentalized and assessed. MoleculeExperiment (Peters Couto et al. 2023) was built for storing transcript locations and cell boundaries, and is compatible with raw data generated by most existing molecule-resolved SRT technologies. It contains additional functions, such as countMolecules(), for conversion of molecule-resolved information to cell-level expression by counting transcripts within a cell boundary.

Many molecule-resolved SRT technologies, such as MERFISH, SeqFISH, Stereo-seq, etc., provide nucleus and cell level data, generally using DAPI images to generate nuclear masks. These masks can be used to identify transcripts present in the nucleus vs cytoplasm of a cell, and the sub-cellular data can be used to ask a number of research questions. For example, the transport dynamics (from nucleus to cytoplasm) and localisation of transcripts within cells, the impact of sub-cellular localisation of transcripts on cell function, and comparison of sub-cellular location of transcripts between cells from different conditions.

Bento (Mah et al. 2024) is a Python-based toolkit for sub-cellular analysis of molecule-resolved SRT data that takes transcript locations and boundaries (cell, nucleus, region of interest) as input and stores them in AnnData format for downstream analyses. Bento includes 3 main approaches for processing molecule-resolved data:

It generates spatial summary statistics for each gene-cell pair and feeds these into RNAforest model to predict transcript localisation pattern (cytoplasmic, nuclear, nuclear edge, cell edge, or none) in each cell.

It identifies transcript compartment (nucleus or cytoplasm) from nucleus and cell boundaries, generating a cell x gene x compartment tensor. RNAcoloc approach is then applied to use the tensor for assessing co-localisation of gene pairs in each compartment.

It generates RNAflux embeddings of local neighborhoods in each cell, which are used for unsupervised segmentation of sub-cellular domains.

These approaches supplement other downstream analyses, such as differential expression analysis between compartments or sub-cellular domains or enrichment analysis of these compartments/domains.

SpatialFeatures is a R package that uses MoleculeExperiment to store transcript location and boundaries (cells, nuclei, and/or regions of interest), and perform sub-cellular and extra-cellular analyses. SpatialFeatures run involves 3 main steps:

Calculate entropy-based metrics (EntropyMatrix()) for each cell across the boundary feature type.

Combine these information into a SingleCellExperiment object (EntropySingleCellExperiment()) containing a cell x feature matrix assay for each boundary feature type (sub-concentric, sub-sector, super-concentric, super-sector).

These features can be used to cluster and identify cells with similar sub-cellular and/or extra-cellular expression patterns.

FISHFactor (Walter, Stegle, and Velten 2023) is another Python-based method for sub-cellular data analysis. It uses spatial Poisson point processes to model location of each transcript within each cell and spatially-aware Gaussian processes to identify sub-cellular localisation patterns.

This approach focuses on transcript sub-cellular patterns or domains, which can be investigated further to gain biological insights (Walter, Stegle, and Velten 2023).

ClusterMap (He et al. 2021) is a Python-based method capable of segmentation-free spatial clustering of transcripts to multiple scales, thereby identifying sub-cellular domains that might represent sub-cellular structures or cell bodies or cell-level clusters representing cell types and domains. It can also perform cell segmentation and sub-cellular compartmentalization using just transcript locations. Depending on the radius used to measure neighborhood size around a transcript, it can identify clusters at sub-cellular (sub-cellular domains/compartments), cell (cell types), or tissue (domain) level, and perform sub-cellular or cell segmentation.

CellSP (Aggarwal and Sinha 2025) is a Python-based workflow for identifying sub-cellular patterns of transcripts that can be further used to identify and characterize gene-cell modules. It provides tools for visualizing the gene-cell modules and examining their functional significance.

CellSP uses AnnData format for single cell and spatial transcriptomics analysis. Internally, CellSP uses other tools, such as MAGIC (Dijk et al. 2018) for denoising, Tangram (Biancalani et al. 2021) for imputation, InSTAnT (Kumar et al. 2024) for identifying gene-pair sub-cellular co-localisation patterns, and SPRAWL (Bierman et al. 2024) for identifying gene sub-cellular localisation patterns.

CellSP outputs a set of gene-cell modules for each sub-cellular pattern type (peripheral, radial, punctate, central, co-localisation). A gene-cell module represents a set of genes or gene pairs that have the same sub-cellular pattern across the same set of cells. The statistical significance of grouping is estimated using a Bonferroni-based score. In each module, genes and cells are characterized using gene ontology (GO) enrichment tests and cell type composition (if available), respectively.

Some statistical tests for gene(s) localisation/co-localisation that can be performed using CellSP include:

Testing per cell - does a cell have significant sub-cellular localisation of a set of genes or gene-pairs?

Testing across multiple cells - do cells belonging to a cell type/cluster have significant sub-cellular localisation of a gene or gene pair?

Testing across multiple groups/samples - are specific genes differentially localized/co-localized in two cell types/clusters from one sample or a cell type/cluster from two different conditions?

SpaGNN (Fang et al. 2023) is another Python-based pipeline for sub-cellular analyses, including:

Sub-cellular clustering of transcript locations into sub-cellular patches with high transcript density using Leiden graph clustering.

Sub-cellular patch analysis, where transcripts of each gene in each patch are summed to generate a patch x gene counts data. This is used to calculate Pearson’s correlation between genes across all patches, to identify gene pairs that often co-localize. The statistical significance of these correlation values can be assessed using a t-test.

Sub-cellular local neighborhoods are detected within a patch by identifying 9 nearest neighbors of each transcript in the patch. Further analysis involves summing transcript counts in the local neighborhoods and calculating Pearson’s correlation between genes. Through permutation analysis, a proximity score is calculated for each gene pair in the patch.

Depending on availability of cell type data, additional questions can be asked. For example, how similar are the patch correlations between same/different cell types, or how consistent is the sub-cellular co-localisation of a gene pair in same/different cell types?

A majority of the molecule-resolved SRT data are 2D projections of 3D structures, such as cells, organelles, or even processes like RNA transport. A few imaging-based SRT technologies are capable of measuring tissue depth as z-axis, generating 3D coordinates with a sparse z-axis. However, working with 2D vs 3D data is not so different, since spatial relations are often captured as neighborhoods defined by Euclidean or other distance measures between locations, irrespective of coordinate dimension. Therefore, many tools are able to use n-dimension coordinates for measuring spatial relationships. For example, ClusterMap can use 3D coordinates by using z_radius for z-axis data, if its available, whereas for 2D coordinates it sets z_radius = 0 (He et al. 2021).

**Examples:**

Example 1 (unknown):
```unknown
countMolecules()
```

Example 2 (unknown):
```unknown
loadBoundaries()
```

Example 3 (unknown):
```unknown
EntropyMatrix()
```

Example 4 (unknown):
```unknown
EntropySingleCellExperiment()
```

Example 5 (unknown):
```unknown
z_radius = 0
```

---

## 9 Reads to counts – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/seq-reads-to-counts.html

**Contents:**
- Table of contents
- 9 Reads to counts
- 9.1 Background
- 9.2 Introduction to Reads and Sequencing
  - 9.2.1 Read Structure
- 9.3 From Reads to Counts
  - 9.3.1 Barcode Deconvolution
  - 9.3.2 Read Alignment
  - 9.3.3 Filtering and QC
  - 9.3.4 Counting and Binning
- 9.4 Preprocessing Tools
  - 9.4.1 Vendor Tools
  - 9.4.2 stPipe: A Platform Agnostic R-based Solution
- 9.5 Appendix
  - References

Sequencing-based Spatial Transcriptomics (sST) platforms employ next-generation sequencing (NGS) to quantify gene expression across spatial locations on a tissue based on spatial barcodes. The spatial location information is encoded during platform manufacture and sample preparation, and associated with transcripts measured during sequencing. This association is present within the structure of the reads sequenced by an NGS platform.

To perform spatial data analysis, several preprocessing steps are needed to convert raw sequencing data into a useful format, often a count matrix, from which we can analyse gene expression across a tissue of interest. These steps differ from platform to platform but all start from a series of ‘reads’ and end with one of the several spatial data formats used with downstream analysis tools like Squidpy, Seurat, or Bioconductor workflows using SpatialExperiment objects.

When we talk about ‘reads’ in transcriptomics, we’re referring to a sequence of nucleotides (bases) that represent a cDNA fragment, which is reverse transcribed from an RNA molecule. The abundance of these transcripts is a corollary to gene expression, which is what we’re trying to measure in transcriptomics analysis. The benefit to spatial transcriptomics data is the ability to associate reads with locations on the tissue where the RNA molecule, and thus the expression of the corresponding gene, originated. The process of generating reads generally involves the following steps:

Because of the PCR Amplification step, and the imperfect nature of RNA Extraction, we can only consider read abundance as a relative measure of gene expression, and it should never be treated as an absolute measure. Additionally, this means that steps need to be taken to normalize the data before analyses such as Differential Expression (DE) analysis can be performed. However, well before the point in analysis where we might perform normalization, reads first need to be pre-processed through a number of methods to construct a count matrix or equivalent data structure, which we would normally use in downstream analysis. The rest of this chapter aims to address these pre-processing steps and provide some examples to help when pre-processing in your own analysis.

For the majority of sequencing based spatial technologies, reads are recorded as ‘paired end’ where both ends of the DNA fragment are sequenced into different files, often .fastq files. One of these files (often read 1) contains barcode sequences, and depending on whether reads have been trimmed first, may also include linking or other structural sequences. The other file will contain the sequence containing the transcript (or probe) that we intend to align to a reference genome or transcriptome (or probe-set) to determine the gene expressed.

An example read structure from the BGI STOmics Stereo-seq user manual is given below:

Here, we see that Read 1 constitutes the first 50bp from the left end of the sequence and Read 2 the last 100bp starting from the right end of the sequence.

Read 1 contains 25bp of the Coordinate ID (CID), a fixed linking sequence 15bp long, and a 10bp Molecule ID (MID).

Read 2 only contains a fragment of the transcript captured (100bp long).

Another example, this time from the 10X Visium CytAssist kit is provided to demonstrate the structure of a probe based library:

Each read in a .fastq file also has an associated read header and quality score. An example (also from the BGI STOmics Stereo-seq user manuals) is provided for demonstration:

The first line of both reads is the read ‘header’ or ‘name’ and is used to uniquely identify each read and potentially details such as the sequencer lane the read is from. The header is also where tools can insert their own additional metadata for the read as ‘comments’. The second line contains the bases of the sequenced transcript as described earlier. Line three is a spacer line and often just contains a single ‘+’ character although occasionally the read identifier and comments from the header are duplicated here. Line four contains the read quality scores for each base of the sequence. The quality scale differs depending on the sequencer version and whether Q4 or Q40 files are used. Q-scores are a logarithmic measure of confidence in base calling given by a p-value. The exact calculation of this p-value and the threshold at which reads are rejected differs platform to platform, so it’s always worth checking the tools you’re using if these statistics are important to your analysis.

The process of converting a series of reads into a count matrix generally follows a consistent overall structure. This can be broken down into a series of steps which all workflows in some form perform:

After these steps, further QC and processing is performed at the count matrix level including:

See the chapters on Quality Control (#seq-quality-control), and Processing (#seq-processing).

Although reads contain most of the information, we need to construct a count matrix, a ‘mapping’ file to interpret the Coordinate IDs (CIDs) in Read 1 is often needed to resolve the spatial localisation of the recorded gene expression. For some sST platforms,the mapping from barcodes to locations is fixed, such as for 10X Visium, and the mapping file will be fixed for the protocol version while for others the mapping is random and the vendor will have provided a file for this mapping specific to your chips. When the mapping file is fixed, most tools (e.g. Space Ranger) will be able to fetch the mapping file automatically given the chip ID, however when the mapping file is chip specific, this will need to be handled by the user.

The process of mapping reads based on their CIDs to spatial locations is known as barcode deconvolution and is often the first step in sST data preprocessing. As this is also the step that differs most platform to platform and across protocol/data versions, it is also the most important step to understand at a lower level than the rest of the steps.

The sequences that correspond to transcripts are not particularly useful as is; for useful data analysis to be performed, the transcripts need to be mapped back to the genes that “expressed” them This is done by aligning the sequences to a reference genome annotated with the locations of genes.

Alignment is performed by a software aligner such as STAR (Dobin et al. 2013), or r BiocStyle::Biocpkg("Rsubread") (Liao, Smyth, and Shi 2019). SpaceRanger and SAW are vendor pipelines for Visium and Stereo-seq, respectively, and both make use of STAR for alignment.

At the read level, filtering and QC is performed based on information from all of the previous preprocessing steps: reads with low Quality Scores are filtered out, reads with barcodes that didn’t map to known CIDs or MID/UMIs are filtered out, and finally reads that didn’t align to the reference genome, aligned to multiple regions ambiguously, or aligned to intronic regions are all likely to be filtered out depending slightly on the tool/pipeline and parameters thereof.

Once filtering has been performed, Quality Control metrics can be used to fine-tune additional filtering performed on the data either at the read level, or later at the spot level. Some commonly used metrics and plots are as follow:

(An example of the last two plots from stPipe’s HTML report is given in Fig 3)

Once all read level steps have been performed and reads have been associated with spatial locations using the deconvolved CIDs, a matrix of genes by spots (location) can be constructed and each read counted based on CID and the gene annotated at the aligned region.

Most platforms at this stage will ‘bin’ the spots to a lower resolution by combining the counts of an n by n square of spots (often 20, 50, 100, or 200 depending on the base spot size) to reduce sparsity and make the data easier to analyse.

Binning can also be done to cellular resolution if the platform in question has spots smaller than the cell types composing the tissue. For cell binning, the high resolution microscopy images and the DAPI stain (if available) can be used to find cell boundaries and spots within those boundaries are combined into a single object like with square binning.

r BiocStyle::Githubpkg("mritchielab/stPipe") (Xu et al. 2025) is a sST data preprocessing tool designed to be platform agnostic, and to unify the preprocessing of sST data from a wide variety of spatial technology solutions such as 10x Visium, BGI Stereo-seq, and Curio Slide-seq.

The stPipe workflow (Fig 4) begins with the function Run_ST, which streamlines multiple steps into one cohesive process, including FASTQ or BAM file reformatting, read alignment, barcode demultiplexing, and gene counting.

After these preprocessing steps, stPipe allows the user to export the data as one of several types of downstream object, which are compatible with all major spatial data analysis tools. Additionally, the user can choose to perform interactive data analysis and sampling using the stPipe package through the RunInteractive function.

A vignette demonstrating the workflow of stPipe for some example Visium data is provided below: https://github.com/mritchielab/stPipe/blob/main/vignettes/stPipe-vignette.Rmd

**Examples:**

Example 1 (unknown):
```unknown
SpatialExperiment
```

Example 2 (unknown):
```unknown
r BiocStyle::Biocpkg("Rsubread")
```

Example 3 (unknown):
```unknown
r BiocStyle::Githubpkg("mritchielab/stPipe")
```

Example 4 (unknown):
```unknown
RunInteractive
```

---

## 8 Introduction – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/seq-introduction.html

**Contents:**
- Table of contents
- 8 Introduction
- 8.1 Introduction to sequencing-based ST
- 8.2 Platforms
  - 8.2.1 10x Genomics Visium
  - 8.2.2 10x Genomics Visium HD
  - 8.2.3 Curio Seeker
  - 8.2.4 STOmics Stereo-seq
- 8.3 Appendix
  - Resources
  - References

Sequencing-based spatial transcriptomics (ST) platforms combine high-throughput gene expression profiling from high-throughput sequencing assays with spatial information derived from unique barcodes that are location-specific. Thus, gene expression patterns can be profiled while retaining spatial arrangement.

Several steps are involved, including tissue preparation, RNA capture, reverse transcription, and high-throughput sequencing. Bioinformatically, reads are mapped to reference transcriptomes (or annotated genomes) and reads are further parsed to determine their original spatial origin.

The 10x Genomics Visium platform measures transcriptome-scale gene expression at a hexagonal grid of spatial locations (referred to as spots) on a tissue capture area on a slide. Either fresh-frozen or formalin-fixed paraffin-embedded (FFPE) tissue may be used. Each spot contains millions of spatially-barcoded capture oligonucleotides, which bind to mRNAs from the tissue. A cDNA library is then generated for sequencing, which includes the spatial barcodes, allowing reads to be mapped back to their spatial locations.

The array dimensions are 6.5 x 6.5 mm, with around 5000 barcoded spots. Spots are 55 µm in diameter and spaced 100 µm center-to-center in a hexagonal (honeycomb) grid arrangement. The number of cells overlapping with each spot depends on the tissue cell density, e.g. around 0-10 for human brain tissue or ~50 for mouse brain tissue. Each Visium slide contains four tissue capture areas. The following figure provides an illustration.

Histology images generated from hematoxylin and eosin (H&E) staining can be used to identify anatomical and cell morphological features for each sample, including the number of cells per spot.

An earlier version of the platform was originally developed by Ståhl et al. (2016), which was subsequently improved and commercialized as the 10x Genomics Visium platform.

The Visium CytAssist instrument provides streamlined experimental procedures, making the platform more accessible to new research labs.

The 10x Genomics Visium HD platform provides higher spatial resolution. Capture area dimensions are 6.5 x 6.5 mm, with a continuous “lawn” of capture oligonucleotides arranged into a grid of 2 x 2 µm barcoded squares, which can be aggregated into 8 x 8 µm and 16 x 16 µm bins, or cells based on cell boundary polygon coordinates (e.g. using methods such as Bin2cell (Polański et al. 2024)) for downstream analyses. There are no gaps between the grid squares, and there are two capture areas per slide.

The high spatial resolution of the barcoded squares provides near-single-cell resolution, while the use of sequencing provides transcriptome-scale gene coverage. With its higher resolution and data coverage, increased sparsity is expected. Therefore, new computational challenges, such as quality control, imputation and denoising techniques, and longer computational time, should be considered when performing the analysis.

A paper describing the platform and its application to human colorectal cancer samples is available from 10x Genomics (de Oliveira et al. 2025).

The Curio Seeker platform is a commercially available implementation and extension of the Slide-seqV2 platform originally developed by Stickels et al. (2021).

The Curio Seeker platform captures mRNA molecules at a set of randomly placed spatial measurement locations (referred to as “beads”) on a tissue slide (referred to as a “tile”) at high spatial resolution. The tile dimensions are 3 mm x 3 mm, and the spatial resolution consists of tightly packed 10 µm diameter beads.

The STOmics Stereo-seq platform provides a large field of view and high spatial resolution. Chip sizes are currently available in either 5 mm x 5 mm or 10mm x 10mm sizes, with customized larger sizes also possible, making it possible to measure transcriptome-scale expression across large continuous tissue areas. The high spatial resolution of 500 nm enables both cellular and subcellular-level analyses.

Datasets available from commercial providers of the platforms:

---

## 27 Feature selection & testing – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/ind-feature-selection-testing.html

**Contents:**
- Table of contents
- 27 Feature selection & testing
- 27.1 Preamble
  - 27.1.1 Introduction
  - 27.1.2 Dependencies
- 27.2 Non-spatial
  - 27.2.1 Highly variable genes (HVGs)
  - 27.2.2 Differentially expressed genes (DEGs)
- 27.3 Spatially-aware
  - 27.3.1 Spatially-variable genes (SVGs)
  - 27.3.2 nnSVG
  - 27.3.3 DESpace
- 27.4 Downstream analyses
  - 27.4.1 Visualization
  - 27.4.2 Comparison
- 27.5 Appendix
  - Reviews
  - Benchmarks
  - References

Unsupervised clustering and label-transfer approaches yield (discrete, non-overlapping) grouping of cells by transcriptional – and presumably functional – similarity. Identifying differentially expressed genes (DEGs), i.e., genes that are up-/down-regulated in one or few subpopulation(s), helps characterize clusters (and, in an unsupervised setting, find biologically meaningful cluster labels).

By contrast, methods to identify spatially variable genes (SVGs) aim to find genes with spatially correlated patterns of expression. Feature selection in terms of SVGs can be used as a spatially-aware alternative to mean-variance relationship-based HVGs (see Chapter 11), or to identify biologically informative genes as candidates for experimental follow-up.

Here, we demonstrate selected methods to identify SVGs de novo (using nnSVG), and based on pre-computed spatial clusters (using DESpace). We further compare these to DEGs as well as HVGs, and discuss the conceptual similarities and differences between genes identified through these different approaches.

We can also use methods originally developed for bulk and single-cell transcriptomics, such as those for detecting highly variable genes (HVGs) and differentially expressed genes (DEGs), on spatial omics data. Note that HVGs are defined only based on molecular features (i.e., gene expression), and do not incorporate spatial information. In the context of single-cell and ST, differentially expressed (DE) may refer to differences between groups of samples, or to differences between clusters (e.g., cell types, or spatial domains); below, we consider changes across spatial structures.

Feature selection is used as a preprocessing step to identify a subset of biologically informative features (e.g. genes), in order to reduce noise (due to both technical and biological factors) and improve computational performance.

Identifying a set of top “highly variable genes” (HVGs) is a standard step for feature selection in many scRNA-seq workflows, which can also be used as a simple and fast baseline approach in spot-based ST data, or high-plex imaging based ST data; for the former, this makes the simplified assumption that spots can be treated as equivalent to cells.

The set of top HVGs can then be used as the input for subsequent steps, such as dimensionality reduction and clustering. For a comprehensive discussion on HVG selection, we refer readers to OSCA.

In this example, we use the scran package (Lun, McCarthy, and Marioni 2016) to identify HVGs in a two-step procedure. We first model the mean-variance relationship, which decomposes variance into a technical component (smooth fit) and biological component (deviation thereof). Secondly, HVGs may be selected based on their rank, using a fixed number n or proportion p of genes:

Having clustered our spots (or cells), we can test for differentially expressed genes (DEGs) between clusters. These can be interpreted as marker genes and used to interpret clusters in terms of their function, and to help annotate them (i.e. assign biologically meaningful labels).

For details on identifying DE genes between groups of cells from scRNA-seq data, we refer readers to OSCA.

Here, we will use pairwise t-tests and specifically test for upregulation (as opposed to downregulation), i.e. expression should be higher in the cluster for which a gene is reported to be a marker; see Chapter 26 for details.

We can visualize selected marker genes as a heatmap where bins represent the average expression (here, log-transformed library size-normalized counts) of a given gene (= columns) in a given cluster (= rows).

In addition, we can plot in x-y space, i.e. coloring spots by their expression of a given marker gene:

Here, we demonstrate brief examples of how to identify a set of top SVGs using (nnSVG (Weber et al. 2023) and DESpace (Cai, Robinson, and Tiberi 2024)). These methods are available through Bioconductor and can be easily integrated into Bioconductor-based workflows.

SVGs are usually identified integrating gene expression measurements with spatial coordinates, either with or without predefined spatial domains. SVGs approaches can be broadly categorized into three types: overall SVGs, spatial domain-specific SVGs, and cell type-specific SVGs (Yan, Hua, and Li 2024).

The detection of overall SVGs is sometimes used as a feature selection step for further downstream analyses such as spatially-aware clustering (see Chapter 26). Several methods have been proposed for detecting overall SVGs; below, we report some few notable examples:

Spatial domain-specific SVGs target changes in gene expression between spatial domains, which are used to summarize the whole spatial information. Genes displaying expression changes across spatial clusters indicate SVGs. Spatial domains can be predefined based on morphology knowledge, or identified through spatially-aware clustering approaches such as BayesSpace (Zhao et al. 2021) and Banksy (Singhal et al. 2024). Methods that belong to this category include DESpace (Cai, Robinson, and Tiberi 2024) in R, and SpaGCN (Hu et al. 2021) in Python.

Cell type-specific SVG methods leverage external cell type annotations to identify SVGs within cell types. They analyze interaction effects between cell types and spatial coordinates (Yan, Hua, and Li 2024). Examplary methods in R include CTSV (J. Yu and Luo 2022), C-SIDE (implemented in spacexr; (Cable et al. 2022)), and spVC (S. Yu and Li 2024).

In this example, we use a small subset of the dataset for faster runtime. We select a subset of the data, by subsampling the set of spots and including stringent filtering for lowly expressed genes.

DESapce relies on pre-computed spatial domains to summarize the primary spatial structures of the data; see Chapter 26 on clustering.

The set of top SVGs may be further investigated, e.g. by plotting the spatial expression of several top genes and via gene pathway analyses (i.e., comparing significant SVGs with known gene sets associated with specific biological functions).

To visualize the expression levels of selected genes in spatial coordinates on the tissue slide, we can use plotting functions from the ggspavis package.

We can compare the ranks of the genes detected by each method and compute pairwise correlations, highlighting two known cortical layer-associated SVGs: MOBP and SNAP25. While all four methods - HVGs, DEGs, SVGs identified through nnSVG and DESpace - yield similar gene ranks, each method captures distinct aspects of gene expression, with varying pairwise correlations between them.

**Examples:**

Example 1 (unknown):
```unknown
library(DESpace)
library(dplyr)
library(ggspavis)
library(ggrepel)
library(nnSVG)
library(patchwork)
library(pheatmap)
library(scater)
library(scran)
library(SpatialExperiment)
library(tidyr)
```

Example 2 (r):
```r
library(DESpace)
library(dplyr)
library(ggspavis)
library(ggrepel)
library(nnSVG)
library(patchwork)
library(pheatmap)
library(scater)
library(scran)
library(SpatialExperiment)
library(tidyr)
```

Example 3 (r):
```r
library(DESpace)
library(dplyr)
library(ggspavis)
library(ggrepel)
library(nnSVG)
library(patchwork)
library(pheatmap)
library(scater)
library(scran)
library(SpatialExperiment)
library(tidyr)
```

Example 4 (python):
```python
# set seed for random number generation
# in order to make results reproducible
set.seed(123)
# load data from previous chapters
# (post quality control & clustering)
spe <- readRDS("seq-spe_cl.rds")
```

Example 5 (r):
```r
# set seed for random number generation
# in order to make results reproducible
set.seed(123)
# load data from previous chapters
# (post quality control & clustering)
spe <- readRDS("seq-spe_cl.rds")
```

Example 6 (r):
```r
# set seed for random number generation
# in order to make results reproducible
set.seed(123)
# load data from previous chapters
# (post quality control & clustering)
spe <- readRDS("seq-spe_cl.rds")
```

Example 7 (unknown):
```unknown
FDR.threshold
```

Example 8 (unknown):
```unknown
# fit mean-variance relationship, decomposing 
# variance into technical & biological components
dec <- modelGeneVar(spe)

# select top 2,000 ranked genes (in terms
# of their biological variance component)
hvg <- getTopHVGs(dec, n=2e3)
```

Example 9 (r):
```r
# fit mean-variance relationship, decomposing 
# variance into technical & biological components
dec <- modelGeneVar(spe)

# select top 2,000 ranked genes (in terms
# of their biological variance component)
hvg <- getTopHVGs(dec, n=2e3)
```

Example 10 (r):
```r
# fit mean-variance relationship, decomposing 
# variance into technical & biological components
dec <- modelGeneVar(spe)

# select top 2,000 ranked genes (in terms
# of their biological variance component)
hvg <- getTopHVGs(dec, n=2e3)
```

Example 11 (python):
```python
# visualize mean-variance relationship
par(mar = c(4, 4, 0, 0))
fit <- metadata(dec)
plot(fit$mean, fit$var, cex = 0.5, xlab = "mean expression", ylab = "variance")
points(dec[hvg, "mean"], dec[hvg, "total"], cex = 0.5, col = "dodgerblue")
curve(fit$trend(x), add = TRUE, lwd = 2, col = "tomato")
```

Example 12 (r):
```r
# visualize mean-variance relationship
par(mar = c(4, 4, 0, 0))
fit <- metadata(dec)
plot(fit$mean, fit$var, cex = 0.5, xlab = "mean expression", ylab = "variance")
points(dec[hvg, "mean"], dec[hvg, "total"], cex = 0.5, col = "dodgerblue")
curve(fit$trend(x), add = TRUE, lwd = 2, col = "tomato")
```

Example 13 (r):
```r
# visualize mean-variance relationship
par(mar = c(4, 4, 0, 0))
fit <- metadata(dec)
plot(fit$mean, fit$var, cex = 0.5, xlab = "mean expression", ylab = "variance")
points(dec[hvg, "mean"], dec[hvg, "total"], cex = 0.5, col = "dodgerblue")
curve(fit$trend(x), add = TRUE, lwd = 2, col = "tomato")
```

Example 14 (unknown):
```unknown
# differential gene expression analysis
mgs <- findMarkers(spe, groups=spe$BayesSpace, direction="up")
# select for a few markers per cluster
deg <- lapply(mgs, \(df) rownames(df)[df$Top <= 3])
length(deg <- unique(unlist(deg)))
```

Example 15 (r):
```r
# differential gene expression analysis
mgs <- findMarkers(spe, groups=spe$BayesSpace, direction="up")
# select for a few markers per cluster
deg <- lapply(mgs, \(df) rownames(df)[df$Top <= 3])
length(deg <- unique(unlist(deg)))
```

Example 16 (r):
```r
# differential gene expression analysis
mgs <- findMarkers(spe, groups=spe$BayesSpace, direction="up")
# select for a few markers per cluster
deg <- lapply(mgs, \(df) rownames(df)[df$Top <= 3])
length(deg <- unique(unlist(deg)))
```

Example 17 (unknown):
```unknown
scale = "column"
```

Example 18 (unknown):
```unknown
# compute cluster-wise averages
pbs <- aggregateAcrossCells(spe, 
    ids = spe$BayesSpace, subset.row = deg, 
    use.assay.type = "logcounts", statistics = "mean")
# use gene symbols as feature names
mtx <- t(assay(pbs))
colnames(mtx) <- rowData(pbs)$gene_name
# using pheatmap package
pheatmap(mat = mtx, scale = "column")
```

Example 19 (r):
```r
# compute cluster-wise averages
pbs <- aggregateAcrossCells(spe, 
    ids = spe$BayesSpace, subset.row = deg, 
    use.assay.type = "logcounts", statistics = "mean")
# use gene symbols as feature names
mtx <- t(assay(pbs))
colnames(mtx) <- rowData(pbs)$gene_name
# using pheatmap package
pheatmap(mat = mtx, scale = "column")
```

Example 20 (r):
```r
# compute cluster-wise averages
pbs <- aggregateAcrossCells(spe, 
    ids = spe$BayesSpace, subset.row = deg, 
    use.assay.type = "logcounts", statistics = "mean")
# use gene symbols as feature names
mtx <- t(assay(pbs))
colnames(mtx) <- rowData(pbs)$gene_name
# using pheatmap package
pheatmap(mat = mtx, scale = "column")
```

Example 21 (unknown):
```unknown
# select top-3 markers for each cluster & get gene symbols
gs <- unique(unlist(lapply(mgs, \(df) head(rownames(df), 3))))
gs <- rowData(spe)$gene_name[match(gs, rownames(spe))]
# gene-wise spatial plots
ps <- lapply(gs, \(.) {
    plotCoords(spe, 
        annotate = ., 
        feature_names = "gene_name", 
        assay_name = "logcounts") })
# figure arrangement
wrap_plots(ps, nrow = 4) & 
  theme(legend.key.width = unit(0.4, "lines"), 
        legend.key.height = unit(0.8, "lines")) & 
  scale_color_gradientn(colors = rev(hcl.colors(9, "Rocket")))
```

Example 22 (r):
```r
# select top-3 markers for each cluster & get gene symbols
gs <- unique(unlist(lapply(mgs, \(df) head(rownames(df), 3))))
gs <- rowData(spe)$gene_name[match(gs, rownames(spe))]
# gene-wise spatial plots
ps <- lapply(gs, \(.) {
    plotCoords(spe, 
        annotate = ., 
        feature_names = "gene_name", 
        assay_name = "logcounts") })
# figure arrangement
wrap_plots(ps, nrow = 4) & 
  theme(legend.key.width = unit(0.4, "lines"), 
        legend.key.height = unit(0.8, "lines")) & 
  scale_color_gradientn(colors = rev(hcl.colors(9, "Rocket")))
```

Example 23 (r):
```r
# select top-3 markers for each cluster & get gene symbols
gs <- unique(unlist(lapply(mgs, \(df) head(rownames(df), 3))))
gs <- rowData(spe)$gene_name[match(gs, rownames(spe))]
# gene-wise spatial plots
ps <- lapply(gs, \(.) {
    plotCoords(spe, 
        annotate = ., 
        feature_names = "gene_name", 
        assay_name = "logcounts") })
# figure arrangement
wrap_plots(ps, nrow = 4) & 
  theme(legend.key.width = unit(0.4, "lines"), 
        legend.key.height = unit(0.8, "lines")) & 
  scale_color_gradientn(colors = rev(hcl.colors(9, "Rocket")))
```

Example 24 (unknown):
```unknown
# set random seed for number generation
# in order to make results reproducible
set.seed(123)
# sample 100 spots to decrease runtime in this demo
# (note: skip this step in full analysis)
n <- 100
sub <- spe[, sample(ncol(spe), 100)]
# filter lowly expressed genes using stringent
# criteria to decrease runtime in this demo
# (note: use default criteria in full analysis)
sub <- filter_genes(sub,     # filter for genes with...
    filter_genes_ncounts=10, # at least 10 counts in
    filter_genes_pcspots=3)  # at least 3% of spots
# re-normalize counts post-filtering
sub <- logNormCounts(sub)

# run nnSVG
set.seed(123)
sub <- nnSVG(sub)

# extract gene-level results
res_nnSVG <- rowData(sub)
# show results
head(res_nnSVG, 3)
```

Example 25 (r):
```r
# set random seed for number generation
# in order to make results reproducible
set.seed(123)
# sample 100 spots to decrease runtime in this demo
# (note: skip this step in full analysis)
n <- 100
sub <- spe[, sample(ncol(spe), 100)]
# filter lowly expressed genes using stringent
# criteria to decrease runtime in this demo
# (note: use default criteria in full analysis)
sub <- filter_genes(sub,     # filter for genes with...
    filter_genes_ncounts=10, # at least 10 counts in
    filter_genes_pcspots=3)  # at least 3% of spots
# re-normalize counts post-filtering
sub <- logNormCounts(sub)

# run nnSVG
set.seed(123)
sub <- nnSVG(sub)

# extract gene-level results
res_nnSVG <- rowData(sub)
# show results
head(res_nnSVG, 3)
```

Example 26 (r):
```r
# set random seed for number generation
# in order to make results reproducible
set.seed(123)
# sample 100 spots to decrease runtime in this demo
# (note: skip this step in full analysis)
n <- 100
sub <- spe[, sample(ncol(spe), 100)]
# filter lowly expressed genes using stringent
# criteria to decrease runtime in this demo
# (note: use default criteria in full analysis)
sub <- filter_genes(sub,     # filter for genes with...
    filter_genes_ncounts=10, # at least 10 counts in
    filter_genes_pcspots=3)  # at least 3% of spots
# re-normalize counts post-filtering
sub <- logNormCounts(sub)

# run nnSVG
set.seed(123)
sub <- nnSVG(sub)

# extract gene-level results
res_nnSVG <- rowData(sub)
# show results
head(res_nnSVG, 3)
```

Example 27 (unknown):
```unknown
##  DataFrame with 3 rows and 18 columns
##                          gene_id   gene_name    feature_type subsets_mito
##                      <character> <character>     <character>    <logical>
##  ENSG00000171603 ENSG00000171603      CLSTN1 Gene Expression        FALSE
##  ENSG00000162545 ENSG00000162545     CAMK2N1 Gene Expression        FALSE
##  ENSG00000117632 ENSG00000117632       STMN1 Gene Expression        FALSE
##                   sigma.sq    tau.sq       phi    loglik   runtime      mean
##                  <numeric> <numeric> <numeric> <numeric> <numeric> <numeric>
##  ENSG00000171603  0.174761  0.539773   5.41081  -121.843     0.024   2.03224
##  ENSG00000162545  0.269047  0.372045   3.08577  -108.057     0.019   2.71693
##  ENSG00000117632  0.239898  0.514311   6.13963  -123.305     0.019   2.64106
##                        var     spcov   prop_sv loglik_lm   LR_stat      rank
##                  <numeric> <numeric> <numeric> <numeric> <numeric> <numeric>
##  ENSG00000171603  0.709124  0.205706  0.244580  -124.205   4.72492        68
##  ENSG00000162545  0.573078  0.190913  0.419670  -113.555  10.99542        40
##  ENSG00000117632  0.742838  0.185453  0.318079  -126.527   6.44437        56
##                        pval      padj
##                   <numeric> <numeric>
##  ENSG00000171603 0.09418802 0.2186956
##  ENSG00000162545 0.00409613 0.0163845
##  ENSG00000117632 0.03986790 0.1139083
```

Example 28 (unknown):
```unknown
##  DataFrame with 3 rows and 18 columns
##                          gene_id   gene_name    feature_type subsets_mito
##                      <character> <character>     <character>    <logical>
##  ENSG00000171603 ENSG00000171603      CLSTN1 Gene Expression        FALSE
##  ENSG00000162545 ENSG00000162545     CAMK2N1 Gene Expression        FALSE
##  ENSG00000117632 ENSG00000117632       STMN1 Gene Expression        FALSE
##                   sigma.sq    tau.sq       phi    loglik   runtime      mean
##                  <numeric> <numeric> <numeric> <numeric> <numeric> <numeric>
##  ENSG00000171603  0.174761  0.539773   5.41081  -121.843     0.024   2.03224
##  ENSG00000162545  0.269047  0.372045   3.08577  -108.057     0.019   2.71693
##  ENSG00000117632  0.239898  0.514311   6.13963  -123.305     0.019   2.64106
##                        var     spcov   prop_sv loglik_lm   LR_stat      rank
##                  <numeric> <numeric> <numeric> <numeric> <numeric> <numeric>
##  ENSG00000171603  0.709124  0.205706  0.244580  -124.205   4.72492        68
##  ENSG00000162545  0.573078  0.190913  0.419670  -113.555  10.99542        40
##  ENSG00000117632  0.742838  0.185453  0.318079  -126.527   6.44437        56
##                        pval      padj
##                   <numeric> <numeric>
##  ENSG00000171603 0.09418802 0.2186956
##  ENSG00000162545 0.00409613 0.0163845
##  ENSG00000117632 0.03986790 0.1139083
```

Example 29 (unknown):
```unknown
# count significant SVGs (at 5% FDR significance level)
table(res_nnSVG$padj <= 0.05)
```

Example 30 (r):
```r
# count significant SVGs (at 5% FDR significance level)
table(res_nnSVG$padj <= 0.05)
```

Example 31 (r):
```r
# count significant SVGs (at 5% FDR significance level)
table(res_nnSVG$padj <= 0.05)
```

Example 32 (unknown):
```unknown
##  
##  FALSE  TRUE 
##    111    49
```

Example 33 (unknown):
```unknown
##  
##  FALSE  TRUE 
##    111    49
```

Example 34 (unknown):
```unknown
# identify the top-ranked SVGs
res_nnSVG$gene_name[res_nnSVG$rank == 1]
```

Example 35 (r):
```r
# identify the top-ranked SVGs
res_nnSVG$gene_name[res_nnSVG$rank == 1]
```

Example 36 (r):
```r
# identify the top-ranked SVGs
res_nnSVG$gene_name[res_nnSVG$rank == 1]
```

Example 37 (unknown):
```unknown
##  [1] "MBP"
```

Example 38 (unknown):
```unknown
##  [1] "MBP"
```

Example 39 (unknown):
```unknown
# store the top 7 SVGs
top_nnSVG <- res_nnSVG$gene_name[res_nnSVG$rank < 7.5]
```

Example 40 (r):
```r
# store the top 7 SVGs
top_nnSVG <- res_nnSVG$gene_name[res_nnSVG$rank < 7.5]
```

Example 41 (r):
```r
# store the top 7 SVGs
top_nnSVG <- res_nnSVG$gene_name[res_nnSVG$rank < 7.5]
```

Example 42 (unknown):
```unknown
plotCoords(spe, 
    annotate="BayesSpace") +
    theme(legend.key.size=unit(0, "lines")) +
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 43 (r):
```r
plotCoords(spe, 
    annotate="BayesSpace") +
    theme(legend.key.size=unit(0, "lines")) +
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 44 (r):
```r
plotCoords(spe, 
    annotate="BayesSpace") +
    theme(legend.key.size=unit(0, "lines")) +
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 45 (unknown):
```unknown
# run DESpace
res <- svg_test(spe, cluster_col="BayesSpace")
head(res_DESpace <- res$gene_results)
```

Example 46 (r):
```r
# run DESpace
res <- svg_test(spe, cluster_col="BayesSpace")
head(res_DESpace <- res$gene_results)
```

Example 47 (r):
```r
# run DESpace
res <- svg_test(spe, cluster_col="BayesSpace")
head(res_DESpace <- res$gene_results)
```

Example 48 (unknown):
```unknown
##                          gene_id        LR    logCPM PValue FDR
##  ENSG00000131095 ENSG00000131095  8487.645 10.781320      0   0
##  ENSG00000168314 ENSG00000168314  6054.680  9.901228      0   0
##  ENSG00000123560 ENSG00000123560 13927.122 11.756863      0   0
##  ENSG00000197971 ENSG00000197971 27180.620 12.465158      0   0
##  ENSG00000105695 ENSG00000105695  4073.013  9.746087      0   0
##  ENSG00000091513 ENSG00000091513  5864.229 10.116113      0   0
```

Example 49 (unknown):
```unknown
##                          gene_id        LR    logCPM PValue FDR
##  ENSG00000131095 ENSG00000131095  8487.645 10.781320      0   0
##  ENSG00000168314 ENSG00000168314  6054.680  9.901228      0   0
##  ENSG00000123560 ENSG00000123560 13927.122 11.756863      0   0
##  ENSG00000197971 ENSG00000197971 27180.620 12.465158      0   0
##  ENSG00000105695 ENSG00000105695  4073.013  9.746087      0   0
##  ENSG00000091513 ENSG00000091513  5864.229 10.116113      0   0
```

Example 50 (unknown):
```unknown
# count significant SVGs (at 5% FDR significance level)
table(res_DESpace$FDR <= 0.05)
```

Example 51 (r):
```r
# count significant SVGs (at 5% FDR significance level)
table(res_DESpace$FDR <= 0.05)
```

Example 52 (r):
```r
# count significant SVGs (at 5% FDR significance level)
table(res_DESpace$FDR <= 0.05)
```

Example 53 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   5281  9858
```

Example 54 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   5281  9858
```

Example 55 (unknown):
```unknown
top_HVGs <- getTopHVGs(dec, n=(n <- 6))
top_DEGs <- lapply(mgs, \(df) rownames(df)[df$Top == 1])
top_DEGs <- unique(unlist(top_DEGs))[seq_len(6)]
top_DESpace <- res_DESpace$gene_id[seq_len(6)]
```

Example 56 (r):
```r
top_HVGs <- getTopHVGs(dec, n=(n <- 6))
top_DEGs <- lapply(mgs, \(df) rownames(df)[df$Top == 1])
top_DEGs <- unique(unlist(top_DEGs))[seq_len(6)]
top_DESpace <- res_DESpace$gene_id[seq_len(6)]
```

Example 57 (r):
```r
top_HVGs <- getTopHVGs(dec, n=(n <- 6))
top_DEGs <- lapply(mgs, \(df) rownames(df)[df$Top == 1])
top_DEGs <- unique(unlist(top_DEGs))[seq_len(6)]
top_DESpace <- res_DESpace$gene_id[seq_len(6)]
```

Example 58 (python):
```python
# get top SVGs from each method
gs <- list(
    HVGs=top_HVGs, 
    DEGs=top_DEGs, 
    DESpace=top_DESpace)
# get gene symbols from ensembl identifiers
idx <- match(unlist(gs), rowData(spe)$gene_id)
.gs <- rowData(spe)$gene_name[idx]
# expression plots for each top gene
ps <- lapply(seq_along(.gs), \(.) {
    plotCoords(spe, 
        point_size=0,
        annotate=.gs[.], 
        assay_name="logcounts", 
        feature_names="gene_name") + 
        if (. %% 6 == 1) list(
            ylab(names(gs)[ceiling(./6)]), 
            theme(axis.title.y=element_text()))
}) 
wrap_plots(ps, nrow=3) & theme(
    legend.key.width=unit(0.4, "lines"),
    legend.key.height=unit(0.8, "lines")) &
    scale_color_gradientn(colors = pals::parula())
```

Example 59 (r):
```r
# get top SVGs from each method
gs <- list(
    HVGs=top_HVGs, 
    DEGs=top_DEGs, 
    DESpace=top_DESpace)
# get gene symbols from ensembl identifiers
idx <- match(unlist(gs), rowData(spe)$gene_id)
.gs <- rowData(spe)$gene_name[idx]
# expression plots for each top gene
ps <- lapply(seq_along(.gs), \(.) {
    plotCoords(spe, 
        point_size=0,
        annotate=.gs[.], 
        assay_name="logcounts", 
        feature_names="gene_name") + 
        if (. %% 6 == 1) list(
            ylab(names(gs)[ceiling(./6)]), 
            theme(axis.title.y=element_text()))
}) 
wrap_plots(ps, nrow=3) & theme(
    legend.key.width=unit(0.4, "lines"),
    legend.key.height=unit(0.8, "lines")) &
    scale_color_gradientn(colors = pals::parula())
```

Example 60 (r):
```r
# get top SVGs from each method
gs <- list(
    HVGs=top_HVGs, 
    DEGs=top_DEGs, 
    DESpace=top_DESpace)
# get gene symbols from ensembl identifiers
idx <- match(unlist(gs), rowData(spe)$gene_id)
.gs <- rowData(spe)$gene_name[idx]
# expression plots for each top gene
ps <- lapply(seq_along(.gs), \(.) {
    plotCoords(spe, 
        point_size=0,
        annotate=.gs[.], 
        assay_name="logcounts", 
        feature_names="gene_name") + 
        if (. %% 6 == 1) list(
            ylab(names(gs)[ceiling(./6)]), 
            theme(axis.title.y=element_text()))
}) 
wrap_plots(ps, nrow=3) & theme(
    legend.key.width=unit(0.4, "lines"),
    legend.key.height=unit(0.8, "lines")) &
    scale_color_gradientn(colors = pals::parula())
```

Example 61 (unknown):
```unknown
# subset data for the 113 genes nnSVG is based on
sub_gene <- rowData(sub)$gene_id
sub_DESpace <- res_DESpace[sub_gene, ] 
sub_HVG <- as.data.frame(dec[sub_gene, ])

# aggregate DEGs for each spatial domain
subset_mgs <- lapply(mgs, \(x) x[sub_gene, 1:3] |> as.data.frame())
sub_DEG <- do.call(cbind, subset_mgs) 
top_cols <- sub_DEG |> select(ends_with(".Top"))
sub_DEG$Top <- do.call(pmin, c(top_cols, na.rm = TRUE))

# compute ranks 
sub_DESpace$rank <- rank(sub_DESpace$FDR, ties.method = "first")
sub_HVG$rank <- rank(-1 * sub_HVG$bio, ties.method = "first")
sub_DEG$rank <- rank(sub_DEG$Top, ties.method = "first")

# combine 'rank' column for each method
res_all <- list(
    nnSVG = as.data.frame(res_nnSVG),
    DESpace = sub_DESpace, HVGs = sub_HVG, DEGs = sub_DEG
)
rank_all <- do.call(cbind, lapply(res_all, `[[`, "rank"))
rank_all <- data.frame(gene_id = sub_gene, rank_all)
```

Example 62 (r):
```r
# subset data for the 113 genes nnSVG is based on
sub_gene <- rowData(sub)$gene_id
sub_DESpace <- res_DESpace[sub_gene, ] 
sub_HVG <- as.data.frame(dec[sub_gene, ])

# aggregate DEGs for each spatial domain
subset_mgs <- lapply(mgs, \(x) x[sub_gene, 1:3] |> as.data.frame())
sub_DEG <- do.call(cbind, subset_mgs) 
top_cols <- sub_DEG |> select(ends_with(".Top"))
sub_DEG$Top <- do.call(pmin, c(top_cols, na.rm = TRUE))

# compute ranks 
sub_DESpace$rank <- rank(sub_DESpace$FDR, ties.method = "first")
sub_HVG$rank <- rank(-1 * sub_HVG$bio, ties.method = "first")
sub_DEG$rank <- rank(sub_DEG$Top, ties.method = "first")

# combine 'rank' column for each method
res_all <- list(
    nnSVG = as.data.frame(res_nnSVG),
    DESpace = sub_DESpace, HVGs = sub_HVG, DEGs = sub_DEG
)
rank_all <- do.call(cbind, lapply(res_all, `[[`, "rank"))
rank_all <- data.frame(gene_id = sub_gene, rank_all)
```

Example 63 (r):
```r
# subset data for the 113 genes nnSVG is based on
sub_gene <- rowData(sub)$gene_id
sub_DESpace <- res_DESpace[sub_gene, ] 
sub_HVG <- as.data.frame(dec[sub_gene, ])

# aggregate DEGs for each spatial domain
subset_mgs <- lapply(mgs, \(x) x[sub_gene, 1:3] |> as.data.frame())
sub_DEG <- do.call(cbind, subset_mgs) 
top_cols <- sub_DEG |> select(ends_with(".Top"))
sub_DEG$Top <- do.call(pmin, c(top_cols, na.rm = TRUE))

# compute ranks 
sub_DESpace$rank <- rank(sub_DESpace$FDR, ties.method = "first")
sub_HVG$rank <- rank(-1 * sub_HVG$bio, ties.method = "first")
sub_DEG$rank <- rank(sub_DEG$Top, ties.method = "first")

# combine 'rank' column for each method
res_all <- list(
    nnSVG = as.data.frame(res_nnSVG),
    DESpace = sub_DESpace, HVGs = sub_HVG, DEGs = sub_DEG
)
rank_all <- do.call(cbind, lapply(res_all, `[[`, "rank"))
rank_all <- data.frame(gene_id = sub_gene, rank_all)
```

Example 64 (python):
```python
# known SVGs for this data
known_genes <- c("MOBP", "SNAP25")
# method names
method_names <- c("nnSVG", "DESpace", "HVGs", "DEGs")
# convert data structure
rank_long <- rank_all |>
    left_join(data.frame(rowData(sub)[, c("gene_id", "gene_name")]), by = "gene_id") |>
    select(all_of(c("gene_name", method_names))) |>
    pivot_longer(cols = c(nnSVG, DESpace, HVGs, DEGs), 
                 names_to = "method", 
                 values_to = "rank")
# all pairwise comparisons
df_pairs <- t(combn(method_names, 2)) |> as.data.frame()
# function to plot each pairwise comparison
plot_pairwise_comparison <- function(m1, m2, df) {
  # filter the data for the two methods being compared
  df <- df |>
      filter(method %in% c(m1, m2)) |>
      pivot_wider(names_from = method, values_from = rank)
  # compute pearson correlation between methods
  cor_val <- cor(df[[m1]], df[[m2]], method = "spearman")
  # plot
  ggplot(df, aes(x = .data[[m1]], y = .data[[m2]])) +
      geom_point() + 
      geom_text_repel(data = df %>% filter(gene_name %in% known_genes), 
                      aes(label = gene_name), color = "red", size = 3.25, 
                      nudge_x = 50, nudge_y = 10, box.padding = 0.5) +
      labs(x = paste(m1, "rank"), y = paste(m2, "rank"),
           title = paste(m2, "vs.", m1, ": Cor = ", round(cor_val, 2))) +
      #scale_color_manual(values = c("darkorange", "firebrick3", "deepskyblue2")) +
      theme_bw() + coord_fixed() + 
      xlim(c(0, 120)) + ylim(c(0, 120))
}

# generate and display all pairwise comparison plots
plots <- lapply(seq_len(nrow(df_pairs)), \(i) {
    plot_pairwise_comparison(df_pairs[i, 2], df_pairs[i, 1],rank_long)
})

wrap_plots(plots, ncol = 3)
```

Example 65 (r):
```r
# known SVGs for this data
known_genes <- c("MOBP", "SNAP25")
# method names
method_names <- c("nnSVG", "DESpace", "HVGs", "DEGs")
# convert data structure
rank_long <- rank_all |>
    left_join(data.frame(rowData(sub)[, c("gene_id", "gene_name")]), by = "gene_id") |>
    select(all_of(c("gene_name", method_names))) |>
    pivot_longer(cols = c(nnSVG, DESpace, HVGs, DEGs), 
                 names_to = "method", 
                 values_to = "rank")
# all pairwise comparisons
df_pairs <- t(combn(method_names, 2)) |> as.data.frame()
# function to plot each pairwise comparison
plot_pairwise_comparison <- function(m1, m2, df) {
  # filter the data for the two methods being compared
  df <- df |>
      filter(method %in% c(m1, m2)) |>
      pivot_wider(names_from = method, values_from = rank)
  # compute pearson correlation between methods
  cor_val <- cor(df[[m1]], df[[m2]], method = "spearman")
  # plot
  ggplot(df, aes(x = .data[[m1]], y = .data[[m2]])) +
      geom_point() + 
      geom_text_repel(data = df %>% filter(gene_name %in% known_genes), 
                      aes(label = gene_name), color = "red", size = 3.25, 
                      nudge_x = 50, nudge_y = 10, box.padding = 0.5) +
      labs(x = paste(m1, "rank"), y = paste(m2, "rank"),
           title = paste(m2, "vs.", m1, ": Cor = ", round(cor_val, 2))) +
      #scale_color_manual(values = c("darkorange", "firebrick3", "deepskyblue2")) +
      theme_bw() + coord_fixed() + 
      xlim(c(0, 120)) + ylim(c(0, 120))
}

# generate and display all pairwise comparison plots
plots <- lapply(seq_len(nrow(df_pairs)), \(i) {
    plot_pairwise_comparison(df_pairs[i, 2], df_pairs[i, 1],rank_long)
})

wrap_plots(plots, ncol = 3)
```

Example 66 (r):
```r
# known SVGs for this data
known_genes <- c("MOBP", "SNAP25")
# method names
method_names <- c("nnSVG", "DESpace", "HVGs", "DEGs")
# convert data structure
rank_long <- rank_all |>
    left_join(data.frame(rowData(sub)[, c("gene_id", "gene_name")]), by = "gene_id") |>
    select(all_of(c("gene_name", method_names))) |>
    pivot_longer(cols = c(nnSVG, DESpace, HVGs, DEGs), 
                 names_to = "method", 
                 values_to = "rank")
# all pairwise comparisons
df_pairs <- t(combn(method_names, 2)) |> as.data.frame()
# function to plot each pairwise comparison
plot_pairwise_comparison <- function(m1, m2, df) {
  # filter the data for the two methods being compared
  df <- df |>
      filter(method %in% c(m1, m2)) |>
      pivot_wider(names_from = method, values_from = rank)
  # compute pearson correlation between methods
  cor_val <- cor(df[[m1]], df[[m2]], method = "spearman")
  # plot
  ggplot(df, aes(x = .data[[m1]], y = .data[[m2]])) +
      geom_point() + 
      geom_text_repel(data = df %>% filter(gene_name %in% known_genes), 
                      aes(label = gene_name), color = "red", size = 3.25, 
                      nudge_x = 50, nudge_y = 10, box.padding = 0.5) +
      labs(x = paste(m1, "rank"), y = paste(m2, "rank"),
           title = paste(m2, "vs.", m1, ": Cor = ", round(cor_val, 2))) +
      #scale_color_manual(values = c("darkorange", "firebrick3", "deepskyblue2")) +
      theme_bw() + coord_fixed() + 
      xlim(c(0, 120)) + ylim(c(0, 120))
}

# generate and display all pairwise comparison plots
plots <- lapply(seq_len(nrow(df_pairs)), \(i) {
    plot_pairwise_comparison(df_pairs[i, 2], df_pairs[i, 1],rank_long)
})

wrap_plots(plots, ncol = 3)
```

---

## 6 Example datasets – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/bkg-example-datasets.html

**Contents:**
- Table of contents
- 6 Example datasets
- 6.1 Introduction
- 6.2 Distribution
  - 6.2.1 OSF repository and OSTA.data
  - 6.2.2 STexampleData
- 6.3 Datasets
  - 6.3.1 HumanBreast_Janesick
  - 6.3.2 HumanColon_Oliveira
  - 6.3.3 CosMx1k_MouseBrain1/2
  - 6.3.4 CosMx6k_HumanBrain
- 6.4 Appendix
  - References

For the examples in this book, we will rely on a set of publicly available datasets that cover different sequencing-based and imaging-based platforms, namely: Visium, Visium HD, Xenium (10x Genomics), and CosMx (Bruker).

This chapter provides an overview of the example datasets used in the code examples in the later chapters.

These datasets have been deposited in an Open Storage Framework (OSF) repository here, and can be easily queried and downloaded using functions from the osfr CRAN package. For convenience, we have implemented the OSTA.data Bioconductor package to:

The following datasets are currently available:

In addition, several datasets are available from the STexampleData Bioconductor package as pre-formatted SpatialExperiment and SingleCellExperiment formats. These data objects are stored on Bioconductor’s ExperimentHub resource, and can be loaded in R by querying ExperimentHub or using loader functions provided in the STexampleData package.

Below, we briefly summarize the characteristics of several key datasets, and note across which parts of the book these are being used.

In the underlying paper (Janesick et al. 2023), the Xenium data (2 replicates) were accompanied by consecutive slices of Chromium and Visium data. Therefore, these replicates are expected to have nearly identical biological findings. By transferring Chromium cell type labels to spatial technologies, such as Visium (with full transcriptome) and Xenium (at single-cell resolution), we can combine analytical insights from different platforms.

In the underlying paper, there are both normal adjacent tissue (NAT) and colorectal carcinoma (CRC) samples from 5 patients. The Visium HD data (P2 CRC) were accompanied by consecutive slices of Chromium, Visium, and Xenium data. Therefore, we can jointly analyze these modalities.

There are two sections from the CosMx mouse brain sample, namely “coronal hemisphere” (sample 1) and “coronal hippocampus and cortex” (sample 2).

The CosMx human prefrontal cortex sample has a larger gene panel of ~6,000 RNA targets.

**Examples:**

Example 1 (unknown):
```unknown
library(OSTA.data)
OSTA.data_list()
```

Example 2 (r):
```r
library(OSTA.data)
OSTA.data_list()
```

Example 3 (r):
```r
library(OSTA.data)
OSTA.data_list()
```

Example 4 (unknown):
```unknown
##   [1] "Chromium_HumanBreast_Janesick" "Chromium_HumanColon_Oliveira" 
##   [3] "CosMx1k_MouseBrain1"           "CosMx1k_MouseBrain2"          
##   [5] "CosMx6k_HumanBrain"            "VisiumHD_HumanColon_Oliveira" 
##   [7] "Visium_HumanBreast_Janesick"   "Visium_HumanColon_Oliveira"   
##   [9] "Xenium_HumanBreast1_Janesick"  "Xenium_HumanColon_Oliveira"
```

Example 5 (unknown):
```unknown
##   [1] "Chromium_HumanBreast_Janesick" "Chromium_HumanColon_Oliveira" 
##   [3] "CosMx1k_MouseBrain1"           "CosMx1k_MouseBrain2"          
##   [5] "CosMx6k_HumanBrain"            "VisiumHD_HumanColon_Oliveira" 
##   [7] "Visium_HumanBreast_Janesick"   "Visium_HumanColon_Oliveira"   
##   [9] "Xenium_HumanBreast1_Janesick"  "Xenium_HumanColon_Oliveira"
```

Example 6 (unknown):
```unknown
SpatialExperiment
```

Example 7 (unknown):
```unknown
SingleCellExperiment
```

Example 8 (unknown):
```unknown
ExperimentHub
```

Example 9 (unknown):
```unknown
STexampleData
```

Example 10 (unknown):
```unknown
library(STexampleData)

# show help file listing datasets
# ?STexampleData
```

Example 11 (r):
```r
library(STexampleData)

# show help file listing datasets
# ?STexampleData
```

Example 12 (r):
```r
library(STexampleData)

# show help file listing datasets
# ?STexampleData
```

---

## 11 Intermediate processing – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/seq-intermediate-processing.html

**Contents:**
- Table of contents
- 11 Intermediate processing
- 11.1 Preamble
  - 11.1.1 Introduction
  - 11.1.2 Dependencies
  - 11.1.3 Load data
- 11.2 Normalization
  - 11.2.1 Library size normalization
  - 11.2.2 Spatially-aware normalization
- 11.3 Feature selection
  - 11.3.1 Highly variable genes (HVGs)
  - 11.3.2 Spatially variable genes (SVGs)
- 11.4 Dimensionality reduction
- 11.5 Clustering
- 11.6 Visualizations
- 11.7 Differential expression
- 11.8 Appendix
  - Save data
  - References

This chapter demonstrates methods for several intermediate processing steps – normalization, feature selection, and dimensionality reduction – that are required before downstream analysis methods can be applied.

We use methods from the scater (McCarthy et al. 2017) and scran (Lun, McCarthy, and Marioni 2016) Bioconductor packages, which were originally developed for scRNA-seq data, with the (simplified) assumption that these methods can be applied to spot-based ST data by treating spots as equivalent to cells. In addition, we discuss alternative spatially-aware methods, and provide links to later parts of the book where these methods are described in more detail.

Following the processing steps, this chapter also includes short demonstrations for subsequent steps, including clustering and identification of marker genes. For more details on these steps, see the later analysis chapters or workflow chapters.

Here, we load 10x Genomics Visium data from one postmortem human brain tissue section from the dorsolateral prefrontal cortex (DLPFC) brain region (Maynard et al. 2021), which has previously undergone quality control and filtering (see also Chapter 10).

A simple and fast approach for normalization is “library size normalization”, which consists of calculating log-transformed normalized counts (“logcounts”) using library size factors, treating each spot as equivalent to a single cell. This method is simple, fast, and generally provides a good baseline. It can be calculated using the scater (McCarthy et al. 2017) and scran (Lun, McCarthy, and Marioni 2016) packages.

However, library size normalization does not make use of any spatial information. In some datasets, the simplified assumption that each spot can be treated as equivalent to a single cell is not appropriate, and can create problems during analysis. (“Library size confounds biology in spatial transcriptomics data” (Bhuva et al. 2024).)

Some alternative non-spatial methods from scRNA-seq workflows (e.g. normalization by deconvolution) are also less appropriate for spot-based ST data, since spots can contain multiple cells from one or more cell types, and datasets can contain multiple samples (e.g. multiple tissue sections), which may result in sample-specific clustering.

SpaNorm (Salim et al. 2025) was developed for ST data, using a gene-wise model (e.g. negative binomial) in which variation is decomposed into a library size-dependent (technical) and -independent (biological) component.

Identifying a set of top “highly variable genes” (HVGs) is a standard step for feature selection in many scRNA-seq workflows, which can also be used as a simple and fast baseline approach in spot-based ST data. This makes the simplified assumption that spots can be treated as equivalent to cells.

Here, we take a standard approach for selecting HVGs; see Section 27.2.1 for more details. We first remove mitochondrial genes, since these tend to be very highly expressed and are not of main biological interest.

Next, apply methods from scran. This gives a list of top HVGs, which can be used as the input for subsequent steps. The parameter prop defines the proportion of HVGs to select – for example, prop = 0.1 returns the top 10%. (Alternatively, argument n can be used to selected a fixed number of top HVGs, say 1000 or 2000.)

Alternatively, spatially-aware methods can be used to identify a set of “spatially variable genes” (SVGs). These methods take the spatial coordinates of the measurements into account, which can generate a more biologically informative ranking of genes associated with biological structure within the tissue area. The set of SVGs may then be used either instead of or complementary to HVGs in subsequent steps.

A number of methods have been developed to identify SVGs. For more details and examples, see Section 27.3.1.

A standard next step is to perform dimensionality reduction using principal component analysis (PCA), applied to the set of top HVGs (or SVGs). The set of top principal components (PCs) can then be used as the input for subsequent steps. See Chapter 25 for more details.

Note that we have set a random seed at the start of the chapter for reproducibility, since the fast implementation in scater::runPCA() uses a random initialization.

In addition, we can perform nonlinear dimensionality reduction using the UMAP algorithm, applied to the set of top PCs (default 50). The first two UMAP dimensions can be used for visualization purposes by plotting them on the x and y axes.

After completing the intermediate processing steps above, we next demonstrate some short examples of downstream analysis steps.

Here, we run a spatially-aware clustering algorithm, BayesSpace (Zhao et al. 2021), to identify spatial domains. BayesSpace was developed for sequencing-based ST data, and takes the spatial coordinates of the measurements into account.

For more details on clustering, see Chapter 26.

We can visualize the cluster labels in x-y space as spatial domains, alongside the manually annotated reference labels (ground_truth) available for this dataset.

Inspecting the spatial distribution of the top PCs, we can observe that the main driver of expression variability is the distinction between white matter (WM) and non-WM cortical layers.

Having clustered our spots to identify spatial domains, we can test for genes that are differentially expressed (DE) between spatial domains, which can be interpreted as marker genes for the spatial domains; see also Section 27.2.2.

Here, we will use pairwise t-tests and specifically test for upregulation (as opposed to downregulation), i.e. expression should be higher in the cluster for which a gene is reported to be a marker. See Chapter 26 for additional details.

We can visualize selected markers as a heatmap (of cluster-wise expression means):

Or spatial plots (of spot-level expression values):

Save data object for re-use within later chapters.

**Examples:**

Example 1 (unknown):
```unknown
library(scran)
library(scater)
library(ggspavis)
library(pheatmap)
library(patchwork)
library(BayesSpace)
library(SpatialExperiment)
```

Example 2 (r):
```r
library(scran)
library(scater)
library(ggspavis)
library(pheatmap)
library(patchwork)
library(BayesSpace)
library(SpatialExperiment)
```

Example 3 (r):
```r
library(scran)
library(scater)
library(ggspavis)
library(pheatmap)
library(patchwork)
library(BayesSpace)
library(SpatialExperiment)
```

Example 4 (unknown):
```unknown
# set seed for reproducibility
set.seed(100)
```

Example 5 (r):
```r
# set seed for reproducibility
set.seed(100)
```

Example 6 (r):
```r
# set seed for reproducibility
set.seed(100)
```

Example 7 (unknown):
```unknown
# load data
(spe <- readRDS("seq-spe_qc.rds"))
```

Example 8 (r):
```r
# load data
(spe <- readRDS("seq-spe_qc.rds"))
```

Example 9 (r):
```r
# load data
(spe <- readRDS("seq-spe_qc.rds"))
```

Example 10 (python):
```python
##  class: SpatialExperiment 
##  dim: 21842 3639 
##  metadata(0):
##  assays(1): counts
##  rownames(21842): ENSG00000243485 ENSG00000238009 ... ENSG00000271254
##    ENSG00000268674
##  rowData names(4): gene_id gene_name feature_type subsets_mito
##  colnames(3639): AAACAAGTATCTCCCA-1 AAACAATCTACTAGCA-1 ...
##    TTGTTTGTATTACACG-1 TTGTTTGTGTAAATTC-1
##  colData names(14): barcode_id sample_id ... subsets_mito_percent
##    total
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 11 (python):
```python
##  class: SpatialExperiment 
##  dim: 21842 3639 
##  metadata(0):
##  assays(1): counts
##  rownames(21842): ENSG00000243485 ENSG00000238009 ... ENSG00000271254
##    ENSG00000268674
##  rowData names(4): gene_id gene_name feature_type subsets_mito
##  colnames(3639): AAACAAGTATCTCCCA-1 AAACAATCTACTAGCA-1 ...
##    TTGTTTGTATTACACG-1 TTGTTTGTGTAAATTC-1
##  colData names(14): barcode_id sample_id ... subsets_mito_percent
##    total
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 12 (unknown):
```unknown
# calculate library size factors
spe <- computeLibraryFactors(spe)

summary(sizeFactors(spe))
```

Example 13 (r):
```r
# calculate library size factors
spe <- computeLibraryFactors(spe)

summary(sizeFactors(spe))
```

Example 14 (r):
```r
# calculate library size factors
spe <- computeLibraryFactors(spe)

summary(sizeFactors(spe))
```

Example 15 (unknown):
```unknown
##     Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
##  0.04576 0.63035 0.89770 1.00000 1.29000 3.79953
```

Example 16 (unknown):
```unknown
##     Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
##  0.04576 0.63035 0.89770 1.00000 1.29000 3.79953
```

Example 17 (unknown):
```unknown
hist(sizeFactors(spe), breaks = 50, main = "Histogram of size factors")
```

Example 18 (r):
```r
hist(sizeFactors(spe), breaks = 50, main = "Histogram of size factors")
```

Example 19 (r):
```r
hist(sizeFactors(spe), breaks = 50, main = "Histogram of size factors")
```

Example 20 (unknown):
```unknown
# calculate logcounts and store in new assay
spe <- logNormCounts(spe)

assayNames(spe)
```

Example 21 (r):
```r
# calculate logcounts and store in new assay
spe <- logNormCounts(spe)

assayNames(spe)
```

Example 22 (r):
```r
# calculate logcounts and store in new assay
spe <- logNormCounts(spe)

assayNames(spe)
```

Example 23 (unknown):
```unknown
##  [1] "counts"    "logcounts"
```

Example 24 (unknown):
```unknown
##  [1] "counts"    "logcounts"
```

Example 25 (unknown):
```unknown
# identify mitochondrial genes
nm <- rowData(spe)$gene_name
mt <- grepl("^MT-", nm, ignore.case = TRUE)
table(mt)
# remove them
spe <- spe[!mt, ]
```

Example 26 (r):
```r
# identify mitochondrial genes
nm <- rowData(spe)$gene_name
mt <- grepl("^MT-", nm, ignore.case = TRUE)
table(mt)
# remove them
spe <- spe[!mt, ]
```

Example 27 (r):
```r
# identify mitochondrial genes
nm <- rowData(spe)$gene_name
mt <- grepl("^MT-", nm, ignore.case = TRUE)
table(mt)
# remove them
spe <- spe[!mt, ]
```

Example 28 (unknown):
```unknown
##  mt
##  FALSE  TRUE 
##  21829    13
```

Example 29 (unknown):
```unknown
##  mt
##  FALSE  TRUE 
##  21829    13
```

Example 30 (python):
```python
# fit mean-variance relationship
dec <- modelGeneVar(spe)
# plot
plot(dec$mean, dec$total, xlab = "mean (logexpr)", ylab = "variance (logexpr)")
curve(metadata(dec)$trend(x), add = TRUE, col = "dodgerblue")
```

Example 31 (r):
```r
# fit mean-variance relationship
dec <- modelGeneVar(spe)
# plot
plot(dec$mean, dec$total, xlab = "mean (logexpr)", ylab = "variance (logexpr)")
curve(metadata(dec)$trend(x), add = TRUE, col = "dodgerblue")
```

Example 32 (r):
```r
# fit mean-variance relationship
dec <- modelGeneVar(spe)
# plot
plot(dec$mean, dec$total, xlab = "mean (logexpr)", ylab = "variance (logexpr)")
curve(metadata(dec)$trend(x), add = TRUE, col = "dodgerblue")
```

Example 33 (unknown):
```unknown
# select top HVGs
sel <- getTopHVGs(dec, prop = 0.1)
# number of HVGs selected
length(sel)
```

Example 34 (r):
```r
# select top HVGs
sel <- getTopHVGs(dec, prop = 0.1)
# number of HVGs selected
length(sel)
```

Example 35 (r):
```r
# select top HVGs
sel <- getTopHVGs(dec, prop = 0.1)
# number of HVGs selected
length(sel)
```

Example 36 (unknown):
```unknown
##  [1] 1420
```

Example 37 (unknown):
```unknown
##  [1] 1420
```

Example 38 (unknown):
```unknown
scater::runPCA()
```

Example 39 (unknown):
```unknown
spe <- runPCA(spe, subset_row = sel)
```

Example 40 (r):
```r
spe <- runPCA(spe, subset_row = sel)
```

Example 41 (r):
```r
spe <- runPCA(spe, subset_row = sel)
```

Example 42 (unknown):
```unknown
spe <- runUMAP(spe, dimred = "PCA")
```

Example 43 (r):
```r
spe <- runUMAP(spe, dimred = "PCA")
```

Example 44 (r):
```r
spe <- runUMAP(spe, dimred = "PCA")
```

Example 45 (unknown):
```unknown
# run BayesSpace clustering
.spe <- spatialPreprocess(spe, skip.PCA = TRUE)
.spe <- spatialCluster(.spe, nrep = 1000, burn.in = 100, q = 10, d = 20)

# cluster labels
table(spe$BayesSpace <- factor(.spe$spatial.cluster))
```

Example 46 (r):
```r
# run BayesSpace clustering
.spe <- spatialPreprocess(spe, skip.PCA = TRUE)
.spe <- spatialCluster(.spe, nrep = 1000, burn.in = 100, q = 10, d = 20)

# cluster labels
table(spe$BayesSpace <- factor(.spe$spatial.cluster))
```

Example 47 (r):
```r
# run BayesSpace clustering
.spe <- spatialPreprocess(spe, skip.PCA = TRUE)
.spe <- spatialCluster(.spe, nrep = 1000, burn.in = 100, q = 10, d = 20)

# cluster labels
table(spe$BayesSpace <- factor(.spe$spatial.cluster))
```

Example 48 (unknown):
```unknown
##  
##    1   2   3   4   5   6   7   8   9  10 
##  776 248  36 276 607 664 148 173 510 201
```

Example 49 (unknown):
```unknown
##  
##    1   2   3   4   5   6   7   8   9  10 
##  776 248  36 276 607 664 148 173 510 201
```

Example 50 (unknown):
```unknown
ground_truth
```

Example 51 (python):
```python
# using plotting functions from ggspavis package
# and formatting using patchwork package
plotCoords(spe, annotate = "ground_truth") + 
plotCoords(spe, annotate = "BayesSpace") + 
  plot_layout() & 
  theme(legend.key.size = unit(0, "lines")) & 
  scale_color_manual(values = unname(pals::trubetskoy()))
```

Example 52 (r):
```r
# using plotting functions from ggspavis package
# and formatting using patchwork package
plotCoords(spe, annotate = "ground_truth") + 
plotCoords(spe, annotate = "BayesSpace") + 
  plot_layout() & 
  theme(legend.key.size = unit(0, "lines")) & 
  scale_color_manual(values = unname(pals::trubetskoy()))
```

Example 53 (r):
```r
# using plotting functions from ggspavis package
# and formatting using patchwork package
plotCoords(spe, annotate = "ground_truth") + 
plotCoords(spe, annotate = "BayesSpace") + 
  plot_layout() & 
  theme(legend.key.size = unit(0, "lines")) & 
  scale_color_manual(values = unname(pals::trubetskoy()))
```

Example 54 (unknown):
```unknown
table(spe$BayesSpace, spe$ground_truth, useNA = "ifany")
```

Example 55 (r):
```r
table(spe$BayesSpace, spe$ground_truth, useNA = "ifany")
```

Example 56 (r):
```r
table(spe$BayesSpace, spe$ground_truth, useNA = "ifany")
```

Example 57 (unknown):
```unknown
##      
##       Layer1 Layer2 Layer3 Layer4 Layer5 Layer6  WM <NA>
##    1       0      0    596    149     20      2   0    9
##    2       0      0      0      0      0     38 210    0
##    3       6      0      1      1      1     26   0    1
##    4       0      0      0      0      0      2 274    0
##    5       3    217    386      0      0      0   0    1
##    6       0      0      2     68    555     39   0    0
##    7     121      6      2      0      1      1   0   17
##    8     141     30      1      0      1      0   0    0
##    9       0      0      1      0     95    414   0    0
##    10      2      0      0      0      0    170  29    0
```

Example 58 (unknown):
```unknown
##      
##       Layer1 Layer2 Layer3 Layer4 Layer5 Layer6  WM <NA>
##    1       0      0    596    149     20      2   0    9
##    2       0      0      0      0      0     38 210    0
##    3       6      0      1      1      1     26   0    1
##    4       0      0      0      0      0      2 274    0
##    5       3    217    386      0      0      0   0    1
##    6       0      0      2     68    555     39   0    0
##    7     121      6      2      0      1      1   0   17
##    8     141     30      1      0      1      0   0    0
##    9       0      0      1      0     95    414   0    0
##    10      2      0      0      0      0    170  29    0
```

Example 59 (unknown):
```unknown
pcs <- reducedDim(spe, "PCA")
pcs <- pcs[, seq_len(4)]
lapply(colnames(pcs), \(.) {
    spe[[.]] <- pcs[, .]
    plotCoords(spe, annotate = .)
}) |> 
    wrap_plots(nrow = 1) & coord_equal() & 
    geom_point(shape = 16, stroke = 0, size = 0.2) & 
    scale_color_gradientn(colors = pals::jet(), n.breaks = 3) & 
    theme_void() & theme(
        plot.title = element_text(hjust = 0.5), 
        legend.key.width = unit(0.2, "lines"), 
        legend.key.height = unit(0.8, "lines"))
##  Coordinate system already present.
##  ℹ Adding new coordinate system, which will replace the existing one.
##  Coordinate system already present.
##  ℹ Adding new coordinate system, which will replace the existing one.
##  Coordinate system already present.
##  ℹ Adding new coordinate system, which will replace the existing one.
##  Coordinate system already present.
##  ℹ Adding new coordinate system, which will replace the existing one.
##  Scale for colour is already present.
##  Adding another scale for colour, which will replace the existing scale.
##  Scale for colour is already present.
##  Adding another scale for colour, which will replace the existing scale.
##  Scale for colour is already present.
##  Adding another scale for colour, which will replace the existing scale.
##  Scale for colour is already present.
##  Adding another scale for colour, which will replace the existing scale.
```

Example 60 (r):
```r
pcs <- reducedDim(spe, "PCA")
pcs <- pcs[, seq_len(4)]
lapply(colnames(pcs), \(.) {
    spe[[.]] <- pcs[, .]
    plotCoords(spe, annotate = .)
}) |> 
    wrap_plots(nrow = 1) & coord_equal() & 
    geom_point(shape = 16, stroke = 0, size = 0.2) & 
    scale_color_gradientn(colors = pals::jet(), n.breaks = 3) & 
    theme_void() & theme(
        plot.title = element_text(hjust = 0.5), 
        legend.key.width = unit(0.2, "lines"), 
        legend.key.height = unit(0.8, "lines"))
##  Coordinate system already present.
##  ℹ Adding new coordinate system, which will replace the existing one.
##  Coordinate system already present.
##  ℹ Adding new coordinate system, which will replace the existing one.
##  Coordinate system already present.
##  ℹ Adding new coordinate system, which will replace the existing one.
##  Coordinate system already present.
##  ℹ Adding new coordinate system, which will replace the existing one.
##  Scale for colour is already present.
##  Adding another scale for colour, which will replace the existing scale.
##  Scale for colour is already present.
##  Adding another scale for colour, which will replace the existing scale.
##  Scale for colour is already present.
##  Adding another scale for colour, which will replace the existing scale.
##  Scale for colour is already present.
##  Adding another scale for colour, which will replace the existing scale.
```

Example 61 (r):
```r
pcs <- reducedDim(spe, "PCA")
pcs <- pcs[, seq_len(4)]
lapply(colnames(pcs), \(.) {
    spe[[.]] <- pcs[, .]
    plotCoords(spe, annotate = .)
}) |> 
    wrap_plots(nrow = 1) & coord_equal() & 
    geom_point(shape = 16, stroke = 0, size = 0.2) & 
    scale_color_gradientn(colors = pals::jet(), n.breaks = 3) & 
    theme_void() & theme(
        plot.title = element_text(hjust = 0.5), 
        legend.key.width = unit(0.2, "lines"), 
        legend.key.height = unit(0.8, "lines"))
##  Coordinate system already present.
##  ℹ Adding new coordinate system, which will replace the existing one.
##  Coordinate system already present.
##  ℹ Adding new coordinate system, which will replace the existing one.
##  Coordinate system already present.
##  ℹ Adding new coordinate system, which will replace the existing one.
##  Coordinate system already present.
##  ℹ Adding new coordinate system, which will replace the existing one.
##  Scale for colour is already present.
##  Adding another scale for colour, which will replace the existing scale.
##  Scale for colour is already present.
##  Adding another scale for colour, which will replace the existing scale.
##  Scale for colour is already present.
##  Adding another scale for colour, which will replace the existing scale.
##  Scale for colour is already present.
##  Adding another scale for colour, which will replace the existing scale.
```

Example 62 (unknown):
```unknown
# using scran package
mgs <- findMarkers(spe, groups = spe$BayesSpace, direction = "up")
top <- lapply(mgs, \(df) rownames(df)[df$Top <= 2])
length(top <- unique(unlist(top)))
```

Example 63 (r):
```r
# using scran package
mgs <- findMarkers(spe, groups = spe$BayesSpace, direction = "up")
top <- lapply(mgs, \(df) rownames(df)[df$Top <= 2])
length(top <- unique(unlist(top)))
```

Example 64 (r):
```r
# using scran package
mgs <- findMarkers(spe, groups = spe$BayesSpace, direction = "up")
top <- lapply(mgs, \(df) rownames(df)[df$Top <= 2])
length(top <- unique(unlist(top)))
```

Example 65 (unknown):
```unknown
# compute cluster-wise averages
pbs <- aggregateAcrossCells(spe, 
    ids = spe$BayesSpace, subset.row = top, 
    use.assay.type = "logcounts", statistics = "mean")
# use gene symbols as feature names
mtx <- t(assay(pbs))
colnames(mtx) <- rowData(pbs)$gene_name
# using pheatmap package
pheatmap(mat = mtx, scale = "column")
```

Example 66 (r):
```r
# compute cluster-wise averages
pbs <- aggregateAcrossCells(spe, 
    ids = spe$BayesSpace, subset.row = top, 
    use.assay.type = "logcounts", statistics = "mean")
# use gene symbols as feature names
mtx <- t(assay(pbs))
colnames(mtx) <- rowData(pbs)$gene_name
# using pheatmap package
pheatmap(mat = mtx, scale = "column")
```

Example 67 (r):
```r
# compute cluster-wise averages
pbs <- aggregateAcrossCells(spe, 
    ids = spe$BayesSpace, subset.row = top, 
    use.assay.type = "logcounts", statistics = "mean")
# use gene symbols as feature names
mtx <- t(assay(pbs))
colnames(mtx) <- rowData(pbs)$gene_name
# using pheatmap package
pheatmap(mat = mtx, scale = "column")
```

Example 68 (unknown):
```unknown
# gene-wise spatial plots
gs <- c("MBP", "PLP1", "NRGN", "SNAP25", "NEFL", "HPCAL1")
ps <- lapply(gs, \(.) {
    plotCoords(spe, 
        annotate = ., 
        feature_names = "gene_name", 
        assay_name = "logcounts") })
# figure arrangement
wrap_plots(ps, nrow = 2) & 
  theme(legend.key.width = unit(0.4, "lines"), 
        legend.key.height = unit(0.8, "lines")) & 
  scale_color_gradientn(colors = rev(hcl.colors(9, "Rocket")))
```

Example 69 (r):
```r
# gene-wise spatial plots
gs <- c("MBP", "PLP1", "NRGN", "SNAP25", "NEFL", "HPCAL1")
ps <- lapply(gs, \(.) {
    plotCoords(spe, 
        annotate = ., 
        feature_names = "gene_name", 
        assay_name = "logcounts") })
# figure arrangement
wrap_plots(ps, nrow = 2) & 
  theme(legend.key.width = unit(0.4, "lines"), 
        legend.key.height = unit(0.8, "lines")) & 
  scale_color_gradientn(colors = rev(hcl.colors(9, "Rocket")))
```

Example 70 (r):
```r
# gene-wise spatial plots
gs <- c("MBP", "PLP1", "NRGN", "SNAP25", "NEFL", "HPCAL1")
ps <- lapply(gs, \(.) {
    plotCoords(spe, 
        annotate = ., 
        feature_names = "gene_name", 
        assay_name = "logcounts") })
# figure arrangement
wrap_plots(ps, nrow = 2) & 
  theme(legend.key.width = unit(0.4, "lines"), 
        legend.key.height = unit(0.8, "lines")) & 
  scale_color_gradientn(colors = rev(hcl.colors(9, "Rocket")))
```

Example 71 (unknown):
```unknown
colLabels(spe) <- spe$BayesSpace
saveRDS(spe, "seq-spe_cl.rds")
```

Example 72 (r):
```r
colLabels(spe) <- spe$BayesSpace
saveRDS(spe, "seq-spe_cl.rds")
```

Example 73 (r):
```r
colLabels(spe) <- spe$BayesSpace
saveRDS(spe, "seq-spe_cl.rds")
```

---

## 3 Infrastructure – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/bkg-infrastructure.html

**Contents:**
- Table of contents
- 3 Infrastructure
- 3.1 Introduction
- 3.2 File formats
  - 3.2.1 Count data
  - 3.2.2 .parquet
  - 3.2.3 .zarr
  - 3.2.4 alabaster
- 3.3 Data classes
  - 3.3.1 Bioconductor-based
    - 3.3.1.1 SingleCellExperiment
    - 3.3.1.2 SpatialExperiment
    - 3.3.1.3 SpatialFeatureExperiment
    - 3.3.1.4 MoleculeExperiment
  - 3.3.2 Non-Bioconductor-based
    - 3.3.2.1 Giotto
    - 3.3.2.2 VoltRon
    - 3.3.2.3 SpatialData
- 3.4 Commercial solutions
- 3.5 Interactive visualization
- 3.6 Appendix
  - References

Bioconductor provides several data classes for storing and manipulating spatial (transcript)omics datasets. By relying on these consistent data structures, we can easily connect methods and packages developed by different research groups to build comprehensive analysis workflows.

Below, we describe the Bioconductor data classes used in this book.

Spatial (transcript)omics assays and the data acquired through them are diverse. In addition, different vendors provide different file formats upon data distribution. Here, we give an overview of frequently encountered file formats and their handling in R.

Data from sequencing-based assays typically include cell or spot barcodes and metadata, and a matrix where rows/columns correspond to features/observations. These are typically provided as a set of .csv and .mtx files, or compressed versions of these (e.g. .gz). For data from 10x Genomics, count data can be read into R using the DropletUtils read10xCounts() function. Data from other providers can also be imported using provided R readers.

For large-scale datasets (say, 100,000s of cells or spots), .h5 files allow for out-of-memory representation of count matrices, represented as DelayedArray objects in R (see HDF5Array).

Tabular data (e.g. segmentation boundaries, molecule locations) may arrive in the form of .parquet files. These may be interfaced with using arrow. Notably, arrow’s read_parquet() functions allows for delayed dplyr style operations, such as filter() and select(), allowing to query the data in a delayed fashion in order to, e.g., import only relevant parts into memory.

.zarr stores can be used to store N-dimensional arrays as a grid of “chunks”, enabling parallelizable accession. For (bio)imaging data, different image scales (or resolutions) can be stored as different layers of a “pyramid”, where the base/tip represents the full/lowest resolution. R interfaces to .zarr are provided through Rarr (Bioconductor) and pizzarr (CRAN).

alabaster.base (Lun 2025) aims to save Bioconductor data structures into programming language agnostic file artifacts, and load them back into memory. This is a more robust and portable alternative to serialization of such objects into .rds files. Each artifact is associated with metadata for further interpretation, which may be enriched with context-specific properties by downstream applications. Notable derivatives of the package include the following. (See next section for more details on these classes.)

In sequencing-based spatial transcriptomics data, measurements come in the form of a transcripts-by-spots count matrix, where each spot is additionally associated with spatial coordinates.

By contrast, imaging-based technologies yield molecule-level data that are typically provided as long-format tables where each row corresponds to an observation, and columns contain information about transcript identity, spatial location, and experimental metadata (e.g. sample of origin). Upon segmentation of cell boundaries and subsequent transcript-to-cell mapping, these data can be reshaped into a transcripts-by-cells count matrix that is analogous to data from single-cell technologies.

For both types of data, observations are associated with additional metadata such as area size of spots or of segmented cells and, for the latter, centroid locations and polygonal boundaries from segmentation.

Single-cell RNA-seq and analogous technologies quantify transcripts at single-cell resolution, yielding a transcripts-by-cells count matrix. In Bioconductor, the primary class for data from single-cell experiments is SingleCellExperiment (Amezquita et al. 2020) (SCE).

SCE extends the SummarizedExperiment (SE) class by a series of characteristics specific to single-cell data. For instance, reducedDims for low-dimensional embeddings of observations such as PCA, t-SNE, and UMAP; row- and colPairs for relationships between genes (e.g. gene-to-gene correlations) and cells (e.g. cell-to-cell distances), respectively; and, data on alternative features from the same cells, such as those obtained via multi-modal assays, are stored as altExps (for “alternative experiments”).

SpatialExperiment (SPE) (Righelli et al. 2022) is the core data class used in this book. This class allows us to store datasets at the spot or cell level, i.e. data from sequencing-based platforms at the spot level, or data from imaging-based platforms aggregated to the cell level.

SPE extends SCE with additional customizations to store spatial information, such as spatial coordinates and image files. A schematic of the SpatialExperiment object structure is shown in Figure 3.1. Briefly, a SPE object consists of (i) assays containing expression counts, (ii) rowData containing information on features, i.e. genes, (iii) colData containing information on spots or cells, including non-spatial and spatial metadata, (iv) spatialCoords containing spatial coordinates, and (v) imgData containing image data. For spot-based data, a single assay named counts is used.

SPE has been extended through SpatialFeatureExperiment (SFE) (Moses et al. 2023), which can additionally accommodate observation- and feature-level graphs (e.g. of cell/spot neighborhoods) and geometries (e.g. segmentation and tissue boundaries, or histological regions annotated by a pathologist). Because these are represented as sf (geometries) and spdep (graphs) objects, SFE directly gives access to a range of geometry operations (e.g. intersecting and buffering) and spatial dependency calculations (e.g. Moran’s I and Geary’s C).

MoleculeExperiment (ME) (Peters Couto et al. 2023) is an extension to SPE designed for imaging-based spatial transcriptomics data. For each sample, ME stores a list of molecules (e.g. transcript identities and coordinates), and boundaries (e.g. cell identities and polygon coordinates). The latter can, in principle, contain alternative segmentations that may stem from, e.g., cell membrane, body, or nucleus stainings. In this way, different count matrices may be obtained by allocating molecules to a given set of boundaries. Analyses at the aggregated cell level may, in turn, be carried out using an ME-derived SPE (the ME package provides a wrapper for this).

There are several other frameworks outside Bioconductor that support spatially-aware analysis for both sequencing- and imaging-based platforms.

In particular, Seurat (Hao et al. 2023) and Scanpy (Wolf, Angerer, and Theis 2018) provide comprehensive single-cell analysis pipelines in R and Python, respectively, and incorporate features to visualize and analyze spatial omics datasets. Packages including Giotto (Chen et al. 2025; Dries et al. 2021) and VoltRon (Manukyan et al. 2023) (R), as well as Squidpy (Palla et al. 2022) (Python) support all-in-one frameworks for analyzing spatial omics data and contain extensive sets of spatially-aware algorithms.

Giotto (or Giotto Suite) (Chen et al. 2025; Dries et al. 2021) provides tools to process, analyze and visualize spatial multi-omics data at multiple scales and resolutions. The package supports the analysis of an extensive set of sequencing- and imaging-based platforms with either transcriptomics and proteomics modalities such as Xenium, Visium HD, and CODEX (Akoya). Giotto provides utilities to manipulate spatial objects and images, detect spatial patterns and spatially-aware clusters, and support database-based backend data using dbverse for scalability.

The VoltRon (Manukyan et al. 2023) package incorporates a framework that allows spatially-aware alignment between datasets with observations that span across regions of interest (ROIs) and image tiles in addition to cells, spots, and molecules. Shiny applications are provided to conduct both automated and manual spatial alignment across adjacent tissue sections where users can interactively manage images and choose landmark points for co-registration. VoltRon is also an end-to-end spatial omics analysis package, and support on-disk representations of spatially-resolved datasets using .zarr and .h5 backed DelayedArray objects.

The SpatialData (Marconato et al. 2025) framework (Figure 3.2) offers a suite of modules for loading, handling, as well as (static and interactive) visualization of diverse spatial omics data (spanning imaging- and sequencing-based data and different modalities).

The container relies on 5 types of elements (images, labels, shapes, points, and tables), which are represented on-disk using standardized, OME-NGFF compliant file formats (.zarr for images, labels, and tables; .parquet for shapes and polygons), enabling unified and memory-efficient data representation and handling.

Bruker’s AtoMx is a cloud-based platform for both interactive visualization and GUI-based analysis. AtoMx can execute pipelines built from both custom and pre-configured modules, and incorporates Bruker’s multi-modal segmentation algorithm. The platform is integrated with CosMx SMI instruments, so data is available through AtoMx upon acquisition.

10x Genomics’s Loupe Browser is a visualization software application for Visium, Visium HD, and other single-cell and multiome data by 10x Genomics. The complementary loupeR package allows for coercion of Seurat objects (and, in turn, Bioconductor’s SummarizedExperiment derived classes) into Loupe Browser-compliant files. Histopathological annotation of CytAssist images is also supported.

10x Genomics’s Xenium Explorer is a desktop application (for Mac and Windows) that enables interactive visualization; can incorporate third-party results (e.g. cell metadata, other segmentations); annotating and exporting regions of interest; and, registering post-Xenium images. The application is limited to data generated by the Xenium Analyzer instrument.

Vizgen’s Visualizer software is included with the MERSCOPE instrument purchase. It allows for interactive visualization of segmentation boundaries, transcripts, and proteins; can incorporate external analysis results (e.g. clustering, dimensionality reduction); and, supports annotating and exporting regions of interest for downstream analysis.

napari (Sofroniew et al. 2025) is a fast, interactive, multi-dimensional image viewer for Python, which is designed for browsing, annotating, and analyzing large multi-dimensional images. It is built on top of Qt (for the GUI), vispy (for performant GPU-based rendering), and the scientific Python stack (numpy, scipy).

iSEE (Rue-Albrecht et al. 2018), for “Interactive SummarizedExperiment (SE) Explorer”, is not (yet) designed for spatial data, but provides a Shiny-based interface to visualize SE and SE-derived objects, which includes SingleCellExperiment and Spatial(Feature)Experiments. iSEE pays special attention to single-cell data with visualization of dimensionality reduction results, so that spatial coordinates could be stored as a reducedDim entry to render spatial plots. There is support for:

**Examples:**

Example 1 (unknown):
```unknown
read10xCounts()
```

Example 2 (unknown):
```unknown
read_parquet()
```

Example 3 (unknown):
```unknown
SummarizedExperiment
```

Example 4 (unknown):
```unknown
SingleCellExperiment
```

Example 5 (unknown):
```unknown
SpatialExperiments
```

Example 6 (unknown):
```unknown
reducedDims
```

Example 7 (unknown):
```unknown
SpatialExperiment
```

Example 8 (unknown):
```unknown
spatialCoords
```

Example 9 (unknown):
```unknown
SpatialExperiment
```

Example 10 (unknown):
```unknown
SpatialData
```

Example 11 (unknown):
```unknown
SummarizedExperiment
```

Example 12 (unknown):
```unknown
SingleCellExperiment
```

Example 13 (unknown):
```unknown
Spatial(Feature)Experiment
```

Example 14 (unknown):
```unknown
napari-cosmx
```

---

## 17 Segmentation – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/img-segmentation.html

**Contents:**
- Table of contents
- 17 Segmentation
- 17.1 Introduction
- 17.2 Common algorithms
- 17.3 Commercial solutions
- 17.4 Spatial bleeding
- 17.5 Segmentation-free
- 17.6 Appendix
  - References

Standard imaging-based ST data analysis pipelines rely on microscopy stains to estimate boundaries (e.g., nucleus or cellular membrane), and assign molecular readouts to their cell of origin. Such readouts can be discrete points (e.g., molecule locations) or continuous distributions (e.g., fluorescent intensities); for the latter, a decision with regard to summarization needs to be made (e.g., mean or median). The resulting measurement matrix of features (e.g., genes or proteins) \(\times\) observations (e.g., cells or spots) forms the basis for numerous analysis tasks.

Image-based. cellpose (Stringer et al. 2021) is a deep learning-based method that utilizes a flow-based representation of cell morphology to identify and delineate cells across diverse microscopy images. It has been pre-trained on a large dataset of various cell types, allowing it to generalize well without requiring extensive parameter tuning or retraining. With a user-friendly interface, the ability to handle irregular and overlapping cells, and support for both automatic and user-assisted segmentation, Cellpose is a versatile tool widely used in biomedical imaging and quantitative cell analysis.

Hybrid. Baysor (Petukhov et al. 2022) has a CLI, and is also available as a Julia package. It takes a probabilistic approach that is based on Markov random fields (MRFs) and uses expectation-maximization (EM) for optimization. A variety of information – e.g., fluorescent stains (e.g., nuclei staining via DAPI), expression profiles from scRNA-seq reference data etc. – can be incorporated as priors. Yet, Baysor can perform segmentation using transcript information (i.e., location and identity) alone; auxiliary data has been shown to improve performance, but is optional.

Transcript-based. proseg (Jones et al. 2025) is available as a CLI and Julia package. It presents fully unsupervised probabilistic approach, based on a cellular Potts model (CPM) simulation framework, where cell morphologies are initialized using a nuclear stain, then expanded and altered at random until they best explain the observed spatial distribution of transcripts.

10x Genomics Xenium provides a multi-modal segmentation algorithm that is based on custom deep learning models pre-trained on Xenium data across a range of tissue types and preparations (fresh frozen, FFPE). Nuclei are first segmented based on DAPI staining. For each cell, segmentation results are then obtained in one of three ways (in order of priority): (i) cell-surface marker antibodies to target epithelia (E-Cadherin) and immune cells (CD45); (ii) nuclear expansion to the interior’s edge stain (18S rRNA); and, (iii) nuclear expansion by a fixed distance (5um since v2.0, previously 15um), or until another boundary is encountered.

The phenomenon of spatial bleeding has been nicely characterized by Mitchel et al. (2025):

By now, a few methods have been proposed to rectify segmentation boundaries and/or per-cell counts post hoc, e.g.:

FastReseg (Wu, Beechem, and Danaher 2024) is an R package to detect and correct segmentation errors based on transcript locations by (i) scoring cells in terms of segmentation inaccuracies, (ii) scoring transcripts within erroneous cells in terms of misassignments, and (iii) reassigning mislocated transcripts.

segger_dev relies on graph neural networks (GNNs), where nodes represent nuclei and transcripts, and edges connect proximal instances, thereby letting the model learn from the co-occurrence of nucleic and cytoplasmic molecules.

ssam (Park et al. 2021) first estimates mRNA intensity distributions via Kernel Density Estimation (KDE) using Gaussian kernels. These are resolved to pixels, and stacked to create a gene expression vector field. The resulting representation may be used to cluster and annotate pixels, identify tissue domains (i.e., regions of homogeneous ‘cell’ type composition).

---

## 26 Clustering – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/ind-clustering.html

**Contents:**
- Table of contents
- 26 Clustering
- 26.1 Preamble
  - 26.1.1 Introduction
  - 26.1.2 Dependencies
- 26.2 Clustering
  - 26.2.1 Non-spatial
  - 26.2.2 Spatially-aware
    - 26.2.2.1 Probabilistic
    - 26.2.2.2 Neighborhood-based
    - 26.2.2.3 Encoder-based
- 26.3 Downstream
  - 26.3.1 Visualization
  - 26.3.2 PC regression
  - 26.3.3 DGE analysis
- 26.4 Appendix
  - Reviews
  - Benchmarks
  - References

In spatial transcriptomics data, we can apply clustering algorithms to identify spatial domains, which represent spatially defined regions consisting of relatively consistent gene expression profiles. For example, spatial domains may consist of regions containing cells from a single cell type or a consistent mixture of cell types.

Several alternative approaches exist for identifying spatial domains. One strategy involves applying standard clustering algorithms from single-cell workflows without incorporating spatial information. Alternatively, spatial information can be integrated at various stages of the workflow. For example, spatial data can inform preprocessing steps, such as selecting spatially variable genes (SVGs), followed by the application of either non-spatial or spatial clustering algorithms. Another widely used strategy involves generating a latent space that incorporates spatial coordinates, often leveraging Bayesian framework or neural networks.

As advancements in spatial transcriptomics techniques enhance tissue resolution, computational tradeoffs between various approaches and parameters become increasingly relevant.

It is also important to keep in mind that when we use clustering to define cell types and/or states, these can be defined at various resolutions (or even on a continuum). The optimal number of clusters depends on the biological context – in particular, there is no “true” number of clusters, since this depends on the biological context (e.g. if we are comparing major cell populations vs. comparing rare subtypes), so the choice of the optimal number of clusters or resolutions requires some judgment and biological interpretation.

Once we have identified spatial domains, these can then be further investigated in additional downstream analyses.

As a baseline, we will perform a standard graph-based clustering approach developed for scRNA-seq data, using molecular features (gene expression) only. Specifically, we construct a shared nearest neighbor (SNN) graph based on non-spatial PCs (reducedDim slot "PCA_tx"), and use the Leiden algorithm for community detection (Traag, Waltman, and Eck 2019). [The resolution parameter used here was selected in order to obtain a similar number of clusters annotated by the authors.]

Several methods to identify spatial domains in ST data have recently been developed, which each have various methodological and computational tradeoffs. A few example include BayesSpace (Zhao et al. 2021), Banksy (Singhal et al. 2024) and PRECAST (W. Liu et al. 2023) in R, as well as CellCharter (Varrone et al. 2024) and SpaceFlow (Ren et al. 2022) in Python.

Here, we demonstrate tools representative of different methodologies, namely, (probabilistic) BayesSpace for seq-based Visium, as well as (neighborhood-based) Banksy and (encoder-based) CellCharter for img-based Xenium data.

Underlying BayesSpace (Zhao et al. 2021) is a Bayesian model that encourages neighboring spots to belong to the same cluster, and utilizes Markov Chain Monte Carlo (MCMC) for estimating model parameters.

BANKSY (Singhal et al. 2024) embeds cells in a product space of their own and their local neighborhood’s (average) transcriptome, representing cell state and microenvironment. We have already computed Banksy PCs in Chapter 25 (reducedDim slot PCA_sp) so that here, we perform SNN graph-based Leiden clustering on said PCs in order to obtain spatially-aware cluster assignments:

Another category of spatially-aware clustering method uses encoder architectures to generate a latent embedding incorporating both spatial and transcriptomics information, which is then clustered using standard algorithms. One typical example is cellcharter (Varrone et al. 2024), which uses a variational auto-encoder to generate a latental feature space and aggregate the features of each spot across its neighbors to preserve their spatial context.

Several other published methods have also adopted encoder architectures in different ways to perform spatially-aware clustering. STAGATE (Dong and Zhang 2022) uses a graph attention autoencoder to integrate spatial and transcriptional data by modeling spatial neighborhoods as graphs, whereas PROST (Liang et al. 2024) employs a self-attention transformer-based encoder to learn spatial patterns by jointly modeling gene expression and spatial coordinates. Graph-based encoder methods, such as STAGATE, may be particularly well-suited for imaging-based ST data, as their ability to model spatial neighborhoods as graphs aligns naturally with the continuous and fine-grained spatial organization of tissues captured through imaging.

Let’s visualize the assignment obtains from non-spatial and spatially-aware clustering:

Especially in large tissues, and when there are many subpopulations, the above type of plot makes it difficult to spot rare subpopulations, and might cause cells to overlap in regions with high cellular density. This can be misleading, as we will tend to see only highly abundant subpopulations, or the cells plotted last and on top (i.e., later columns in the object).

To better distinguish between different subpopulations, we can instead generate separate spatial plots with one subpopulation highlighted at a time:

For any single-cell analysis where downstream tasks rely on PCs, it is useful to perform linear regression of (continuous or categorical) covariates of interest onto PCs. This quantifies the variance explained by the covariate and can help assess the extend of unwanted variation (due to, e.g., cell area) as opposed to subpopulations driving transcriptional differences. Here, we regress total counts, cell area, and cluster assignments from different methods against PCs:

Here, Leiden (transcription-only) and Banksy (spatially-aware) clusterings perform similar in terms of capturing (spatially unaware) PCs; as to be expected, Leiden clusters do slightly better. Had we set a higher value for \(\lambda\) when running Banksy, results would diverge more; vice versa, using spatial PCs for regression would have Leiden clusters perform worse. Also, note that we would expect results to converge for \(\lambda=0\).

To help characterize (unsupervised) clusters, we want to identify ‘markers’ for each subpopulation, i.e., features whose expression is positively or negatively restricted to (a) specific subpopulation(s). For details on identifying genes that are differentially expressed (DE) between groups of cells, we refer readers to OSCA; a standard approach is given below, visualizing the average expression of exemplary markers across clusters:

**Examples:**

Example 1 (unknown):
```unknown
library(scran)
library(scater)
library(igraph)
library(Banksy)
library(ggspavis)
library(pheatmap)
library(basilisk)
library(patchwork)
library(OSTA.data)
library(BayesSpace)
library(reticulate)
library(SpatialExperiment)
# set seed for random number generation
# in order to make results reproducible
set.seed(2025)
# load processed Xenium datasets
spe <- readRDS("img-spe_cl.rds")
```

Example 2 (r):
```r
library(scran)
library(scater)
library(igraph)
library(Banksy)
library(ggspavis)
library(pheatmap)
library(basilisk)
library(patchwork)
library(OSTA.data)
library(BayesSpace)
library(reticulate)
library(SpatialExperiment)
# set seed for random number generation
# in order to make results reproducible
set.seed(2025)
# load processed Xenium datasets
spe <- readRDS("img-spe_cl.rds")
```

Example 3 (r):
```r
library(scran)
library(scater)
library(igraph)
library(Banksy)
library(ggspavis)
library(pheatmap)
library(basilisk)
library(patchwork)
library(OSTA.data)
library(BayesSpace)
library(reticulate)
library(SpatialExperiment)
# set seed for random number generation
# in order to make results reproducible
set.seed(2025)
# load processed Xenium datasets
spe <- readRDS("img-spe_cl.rds")
```

Example 4 (unknown):
```unknown
# build cellular shared nearest-neighbor (SNN) graph
g <- buildSNNGraph(spe, use.dimred="PCA_tx", type="jaccard", k=20)
# cluster using Leiden community detection algorithm
k <- cluster_leiden(g, objective_function="modularity", resolution=1.2)
table(spe$Leiden <- factor(k$membership))
```

Example 5 (r):
```r
# build cellular shared nearest-neighbor (SNN) graph
g <- buildSNNGraph(spe, use.dimred="PCA_tx", type="jaccard", k=20)
# cluster using Leiden community detection algorithm
k <- cluster_leiden(g, objective_function="modularity", resolution=1.2)
table(spe$Leiden <- factor(k$membership))
```

Example 6 (r):
```r
# build cellular shared nearest-neighbor (SNN) graph
g <- buildSNNGraph(spe, use.dimred="PCA_tx", type="jaccard", k=20)
# cluster using Leiden community detection algorithm
k <- cluster_leiden(g, objective_function="modularity", resolution=1.2)
table(spe$Leiden <- factor(k$membership))
```

Example 7 (unknown):
```unknown
##  
##      1     2     3     4     5     6     7     8     9    10    11    12 
##  11568  3492 13007  5460 11417 25518 13042  5402 14789 14433 11607  4028 
##     13    14 
##   3891  2614
```

Example 8 (unknown):
```unknown
##  
##      1     2     3     4     5     6     7     8     9    10    11    12 
##  11568  3492 13007  5460 11417 25518 13042  5402 14789 14433 11607  4028 
##     13    14 
##   3891  2614
```

Example 9 (unknown):
```unknown
CellCharter
```

Example 10 (unknown):
```unknown
nrep=50,000
```

Example 11 (unknown):
```unknown
burn.in=1,000
```

Example 12 (unknown):
```unknown
# load processed Visium dataset
vis <- readRDS("seq-spe_cl.rds")
# prepare data for 'BayesSpace'
# skipping PCA (already computed)
.vis <- spatialPreprocess(vis, skip.PCA=TRUE)
# perform spatial clustering with 'BayesSpace'
# using 'd=20' PCs and targeting 'q=10' clusters
.vis <- spatialCluster(.vis, q=10, d=20, nrep=1e3, burn.in=100) 
table(vis$BayesSpace <- factor(.vis$spatial.cluster))
```

Example 13 (r):
```r
# load processed Visium dataset
vis <- readRDS("seq-spe_cl.rds")
# prepare data for 'BayesSpace'
# skipping PCA (already computed)
.vis <- spatialPreprocess(vis, skip.PCA=TRUE)
# perform spatial clustering with 'BayesSpace'
# using 'd=20' PCs and targeting 'q=10' clusters
.vis <- spatialCluster(.vis, q=10, d=20, nrep=1e3, burn.in=100) 
table(vis$BayesSpace <- factor(.vis$spatial.cluster))
```

Example 14 (r):
```r
# load processed Visium dataset
vis <- readRDS("seq-spe_cl.rds")
# prepare data for 'BayesSpace'
# skipping PCA (already computed)
.vis <- spatialPreprocess(vis, skip.PCA=TRUE)
# perform spatial clustering with 'BayesSpace'
# using 'd=20' PCs and targeting 'q=10' clusters
.vis <- spatialCluster(.vis, q=10, d=20, nrep=1e3, burn.in=100) 
table(vis$BayesSpace <- factor(.vis$spatial.cluster))
```

Example 15 (unknown):
```unknown
##  
##    1   2   3   4   5   6   7   8   9  10 
##  667 277 377 653 287 446 316  75 170 371
```

Example 16 (unknown):
```unknown
##  
##    1   2   3   4   5   6   7   8   9  10 
##  667 277 377 653 287 446 316  75 170 371
```

Example 17 (unknown):
```unknown
# perform SNN graph-based clustering on 'Banksy' PCs using
# same parameters as for 'non-spatial' clustering above
g <- buildSNNGraph(spe, use.dimred="PCA_sp", type="jaccard", k=20)
k <- cluster_leiden(g, objective_function="modularity", resolution=0.8)
table(spe$Banksy <- factor(k$membership))
```

Example 18 (r):
```r
# perform SNN graph-based clustering on 'Banksy' PCs using
# same parameters as for 'non-spatial' clustering above
g <- buildSNNGraph(spe, use.dimred="PCA_sp", type="jaccard", k=20)
k <- cluster_leiden(g, objective_function="modularity", resolution=0.8)
table(spe$Banksy <- factor(k$membership))
```

Example 19 (r):
```r
# perform SNN graph-based clustering on 'Banksy' PCs using
# same parameters as for 'non-spatial' clustering above
g <- buildSNNGraph(spe, use.dimred="PCA_sp", type="jaccard", k=20)
k <- cluster_leiden(g, objective_function="modularity", resolution=0.8)
table(spe$Banksy <- factor(k$membership))
```

Example 20 (unknown):
```unknown
##  
##      1     2     3     4     5     6     7     8     9    10    11    12 
##  11177  3804  5402 11168 14096 21268  9535  9164 12564 16500  4154   570 
##     13    14    15    16    17 
##   3474 12925   632  3166   669
```

Example 21 (unknown):
```unknown
##  
##      1     2     3     4     5     6     7     8     9    10    11    12 
##  11177  3804  5402 11168 14096 21268  9535  9164 12564 16500  4154   570 
##     13    14    15    16    17 
##   3474 12925   632  3166   669
```

Example 22 (unknown):
```unknown
# initialize 'basilisk' environment
env <- BasiliskEnvironment(
  envname="CellCharter", pkgname="OSTA",
  channels=c("conda-forge", "pytorch"),
  packages=c(
    "python=3.10.15",
    "pytorch=1.12.1",
    "torchvision=0.13.1",
    "torchaudio=0.12.1"),
  pip=c(
    "scvi-tools==0.20.3",
    "cellcharter==0.2.0",
    "anndata==0.10.9",
    "scanpy==1.10.4"))
# activate underlying conda environment
use_condaenv(obtainEnvironmentPath(env))
counts <- r_to_py(t(counts(spe)))
coords <- r_to_py(spatialCoords(spe))
```

Example 23 (r):
```r
# initialize 'basilisk' environment
env <- BasiliskEnvironment(
  envname="CellCharter", pkgname="OSTA",
  channels=c("conda-forge", "pytorch"),
  packages=c(
    "python=3.10.15",
    "pytorch=1.12.1",
    "torchvision=0.13.1",
    "torchaudio=0.12.1"),
  pip=c(
    "scvi-tools==0.20.3",
    "cellcharter==0.2.0",
    "anndata==0.10.9",
    "scanpy==1.10.4"))
# activate underlying conda environment
use_condaenv(obtainEnvironmentPath(env))
counts <- r_to_py(t(counts(spe)))
coords <- r_to_py(spatialCoords(spe))
```

Example 24 (r):
```r
# initialize 'basilisk' environment
env <- BasiliskEnvironment(
  envname="CellCharter", pkgname="OSTA",
  channels=c("conda-forge", "pytorch"),
  packages=c(
    "python=3.10.15",
    "pytorch=1.12.1",
    "torchvision=0.13.1",
    "torchaudio=0.12.1"),
  pip=c(
    "scvi-tools==0.20.3",
    "cellcharter==0.2.0",
    "anndata==0.10.9",
    "scanpy==1.10.4"))
# activate underlying conda environment
use_condaenv(obtainEnvironmentPath(env))
counts <- r_to_py(t(counts(spe)))
coords <- r_to_py(spatialCoords(spe))
```

Example 25 (python):
```python
import cellcharter as cc
import anndata as ad
import squidpy as sq
import pandas as pd
import numpy as np
import random
import scvi

adata = ad.AnnData(X = r.counts,
                   obsm = {"spatial":r.coords},
                   layers = {"counts": r.counts})

seed = 2025
random.seed(seed)
scvi.settings.seed = seed

# variational autoencoder for feature extraction
scvi.model.SCVI.setup_anndata(adata, layer="counts")
model = scvi.model.SCVI(adata, n_hidden=64)
model.train(early_stopping=True,
    # the parameters below aim to reduce runtime; 
    # in reality, it'd be better to use defaults
    max_epochs=70, batch_size=512, train_size=0.5, validation_size=0.2)

adata.obsm["X_scVI"] = model.get_latent_representation(adata).astype(np.float32)

# Getting neighborhood aggregation
sq.gr.spatial_neighbors(adata, coord_type="generic", delaunay=True, spatial_key="spatial", percentile=99)
cc.gr.aggregate_neighbors(adata, n_layers=3, use_rep="X_scVI", out_key="X_cellcharter")

# clustering by scanning a range of data number
mod = cc.tl.Cluster(n_clusters=14, random_state=seed)
mod.fit(adata, use_rep="X_cellcharter")

label_df = pd.DataFrame({"label": mod.predict(adata, use_rep="X_cellcharter")}) 
label_df[["label"]].value_counts()
```

Example 26 (python):
```python
import cellcharter as cc
import anndata as ad
import squidpy as sq
import pandas as pd
import numpy as np
import random
import scvi

adata = ad.AnnData(X = r.counts,
                   obsm = {"spatial":r.coords},
                   layers = {"counts": r.counts})

seed = 2025
random.seed(seed)
scvi.settings.seed = seed

# variational autoencoder for feature extraction
scvi.model.SCVI.setup_anndata(adata, layer="counts")
model = scvi.model.SCVI(adata, n_hidden=64)
model.train(early_stopping=True,
    # the parameters below aim to reduce runtime; 
    # in reality, it'd be better to use defaults
    max_epochs=70, batch_size=512, train_size=0.5, validation_size=0.2)

adata.obsm["X_scVI"] = model.get_latent_representation(adata).astype(np.float32)

# Getting neighborhood aggregation
sq.gr.spatial_neighbors(adata, coord_type="generic", delaunay=True, spatial_key="spatial", percentile=99)
cc.gr.aggregate_neighbors(adata, n_layers=3, use_rep="X_scVI", out_key="X_cellcharter")

# clustering by scanning a range of data number
mod = cc.tl.Cluster(n_clusters=14, random_state=seed)
mod.fit(adata, use_rep="X_cellcharter")

label_df = pd.DataFrame({"label": mod.predict(adata, use_rep="X_cellcharter")}) 
label_df[["label"]].value_counts()
```

Example 27 (python):
```python
import cellcharter as cc
import anndata as ad
import squidpy as sq
import pandas as pd
import numpy as np
import random
import scvi

adata = ad.AnnData(X = r.counts,
                   obsm = {"spatial":r.coords},
                   layers = {"counts": r.counts})

seed = 2025
random.seed(seed)
scvi.settings.seed = seed

# variational autoencoder for feature extraction
scvi.model.SCVI.setup_anndata(adata, layer="counts")
model = scvi.model.SCVI(adata, n_hidden=64)
model.train(early_stopping=True,
    # the parameters below aim to reduce runtime; 
    # in reality, it'd be better to use defaults
    max_epochs=70, batch_size=512, train_size=0.5, validation_size=0.2)

adata.obsm["X_scVI"] = model.get_latent_representation(adata).astype(np.float32)

# Getting neighborhood aggregation
sq.gr.spatial_neighbors(adata, coord_type="generic", delaunay=True, spatial_key="spatial", percentile=99)
cc.gr.aggregate_neighbors(adata, n_layers=3, use_rep="X_scVI", out_key="X_cellcharter")

# clustering by scanning a range of data number
mod = cc.tl.Cluster(n_clusters=14, random_state=seed)
mod.fit(adata, use_rep="X_cellcharter")

label_df = pd.DataFrame({"label": mod.predict(adata, use_rep="X_cellcharter")}) 
label_df[["label"]].value_counts()
```

Example 28 (python):
```python
# pull 'CellCharter' assignments from Python into R
spe$CellCharter <- unlist(py$label_df)
```

Example 29 (r):
```r
# pull 'CellCharter' assignments from Python into R
spe$CellCharter <- unlist(py$label_df)
```

Example 30 (r):
```r
# pull 'CellCharter' assignments from Python into R
spe$CellCharter <- unlist(py$label_df)
```

Example 31 (unknown):
```unknown
ks <- c("Label", "Leiden", "Banksy")#, "CellCharter")
lapply(ks, \(.) {
    plt <- plotCoords(spe, annotate=.)
    plt$layers[[1]]$aes_params$stroke <- 0
    plt$layers[[1]]$aes_params$size <- 0.2
    plt
}) |>
    wrap_plots(nrow=2) &
    scale_color_manual(values=unname(pals::trubetskoy())) &
    theme(legend.key.size=unit(0, "lines"), legend.justification="left")
```

Example 32 (r):
```r
ks <- c("Label", "Leiden", "Banksy")#, "CellCharter")
lapply(ks, \(.) {
    plt <- plotCoords(spe, annotate=.)
    plt$layers[[1]]$aes_params$stroke <- 0
    plt$layers[[1]]$aes_params$size <- 0.2
    plt
}) |>
    wrap_plots(nrow=2) &
    scale_color_manual(values=unname(pals::trubetskoy())) &
    theme(legend.key.size=unit(0, "lines"), legend.justification="left")
```

Example 33 (r):
```r
ks <- c("Label", "Leiden", "Banksy")#, "CellCharter")
lapply(ks, \(.) {
    plt <- plotCoords(spe, annotate=.)
    plt$layers[[1]]$aes_params$stroke <- 0
    plt$layers[[1]]$aes_params$size <- 0.2
    plt
}) |>
    wrap_plots(nrow=2) &
    scale_color_manual(values=unname(pals::trubetskoy())) &
    theme(legend.key.size=unit(0, "lines"), legend.justification="left")
```

Example 34 (unknown):
```unknown
# plot selected clusters in order of frequency,
# highlighting cells assigned to cluster 'k'
lapply(tail(names(sort(table(spe$Banksy))), 12), \(k) {
    spe$foo <- spe$Banksy == k
    spe <- spe[, order(spe$foo)]
    plt <- plotCoords(spe, annotate="foo")
    plt$layers[[1]]$aes_params$stroke <- 0
    plt$layers[[1]]$aes_params$size <- 0.2
    plt + ggtitle(k)
}) |>
    wrap_plots(nrow=3) &
    scale_color_manual(values=c("lavender", "purple")) &
    theme(plot.title=element_text(hjust=0.5), legend.position="none")
```

Example 35 (r):
```r
# plot selected clusters in order of frequency,
# highlighting cells assigned to cluster 'k'
lapply(tail(names(sort(table(spe$Banksy))), 12), \(k) {
    spe$foo <- spe$Banksy == k
    spe <- spe[, order(spe$foo)]
    plt <- plotCoords(spe, annotate="foo")
    plt$layers[[1]]$aes_params$stroke <- 0
    plt$layers[[1]]$aes_params$size <- 0.2
    plt + ggtitle(k)
}) |>
    wrap_plots(nrow=3) &
    scale_color_manual(values=c("lavender", "purple")) &
    theme(plot.title=element_text(hjust=0.5), legend.position="none")
```

Example 36 (r):
```r
# plot selected clusters in order of frequency,
# highlighting cells assigned to cluster 'k'
lapply(tail(names(sort(table(spe$Banksy))), 12), \(k) {
    spe$foo <- spe$Banksy == k
    spe <- spe[, order(spe$foo)]
    plt <- plotCoords(spe, annotate="foo")
    plt$layers[[1]]$aes_params$stroke <- 0
    plt$layers[[1]]$aes_params$size <- 0.2
    plt + ggtitle(k)
}) |>
    wrap_plots(nrow=3) &
    scale_color_manual(values=c("lavender", "purple")) &
    theme(plot.title=element_text(hjust=0.5), legend.position="none")
```

Example 37 (unknown):
```unknown
pcs <- reducedDim(spe, "PCA_tx")
ids <- c("total_counts", "cell_area", ks)
pcr <- lapply(ids, \(id) {
    fit <- summary(lm(pcs ~ spe[[id]]))
    r2 <- sapply(fit, \(.) .$adj.r.squared)
    data.frame(id, pc=seq_along(r2), r2)
}) |> do.call(what=rbind)
```

Example 38 (r):
```r
pcs <- reducedDim(spe, "PCA_tx")
ids <- c("total_counts", "cell_area", ks)
pcr <- lapply(ids, \(id) {
    fit <- summary(lm(pcs ~ spe[[id]]))
    r2 <- sapply(fit, \(.) .$adj.r.squared)
    data.frame(id, pc=seq_along(r2), r2)
}) |> do.call(what=rbind)
```

Example 39 (r):
```r
pcs <- reducedDim(spe, "PCA_tx")
ids <- c("total_counts", "cell_area", ks)
pcr <- lapply(ids, \(id) {
    fit <- summary(lm(pcs ~ spe[[id]]))
    r2 <- sapply(fit, \(.) .$adj.r.squared)
    data.frame(id, pc=seq_along(r2), r2)
}) |> do.call(what=rbind)
```

Example 40 (unknown):
```unknown
pcr$id <- factor(pcr$id, ids)
pal <- c("red", "magenta", "gold", "cyan", "blue", "black")
ggplot(pcr, aes(pc, r2, col=id)) +
    geom_line(show.legend=FALSE) + geom_point() +
    scale_color_manual("predictor", values=pal) +
    scale_x_continuous(breaks=c(1, seq(5, 20, 5))) +
    scale_y_continuous(limits=c(0, 1), breaks=seq(0, 1, 0.2)) +
    labs(x="principal component", y="coeff. of determination") +
    guides(col=guide_legend(override.aes=list(size=2))) +
    coord_cartesian(xlim=c(1, 20)) +
    theme_minimal() + theme(
        panel.grid.minor=element_blank(),
        legend.key.size=unit(0, "lines"))
```

Example 41 (r):
```r
pcr$id <- factor(pcr$id, ids)
pal <- c("red", "magenta", "gold", "cyan", "blue", "black")
ggplot(pcr, aes(pc, r2, col=id)) +
    geom_line(show.legend=FALSE) + geom_point() +
    scale_color_manual("predictor", values=pal) +
    scale_x_continuous(breaks=c(1, seq(5, 20, 5))) +
    scale_y_continuous(limits=c(0, 1), breaks=seq(0, 1, 0.2)) +
    labs(x="principal component", y="coeff. of determination") +
    guides(col=guide_legend(override.aes=list(size=2))) +
    coord_cartesian(xlim=c(1, 20)) +
    theme_minimal() + theme(
        panel.grid.minor=element_blank(),
        legend.key.size=unit(0, "lines"))
```

Example 42 (r):
```r
pcr$id <- factor(pcr$id, ids)
pal <- c("red", "magenta", "gold", "cyan", "blue", "black")
ggplot(pcr, aes(pc, r2, col=id)) +
    geom_line(show.legend=FALSE) + geom_point() +
    scale_color_manual("predictor", values=pal) +
    scale_x_continuous(breaks=c(1, seq(5, 20, 5))) +
    scale_y_continuous(limits=c(0, 1), breaks=seq(0, 1, 0.2)) +
    labs(x="principal component", y="coeff. of determination") +
    guides(col=guide_legend(override.aes=list(size=2))) +
    coord_cartesian(xlim=c(1, 20)) +
    theme_minimal() + theme(
        panel.grid.minor=element_blank(),
        legend.key.size=unit(0, "lines"))
```

Example 43 (unknown):
```unknown
##  Warning: Removed 1 row containing missing values or values outside the scale range
##  (`geom_point()`).
```

Example 44 (unknown):
```unknown
##  Warning: Removed 1 row containing missing values or values outside the scale range
##  (`geom_point()`).
```

Example 45 (unknown):
```unknown
# differential gene expression analysis
mgs <- findMarkers(spe, groups=spe$Leiden, direction="up")
# select for a few markers per cluster
top <- lapply(mgs, \(df) rownames(df)[df$Top <= 3])
length(top <- unique(unlist(top)))
```

Example 46 (r):
```r
# differential gene expression analysis
mgs <- findMarkers(spe, groups=spe$Leiden, direction="up")
# select for a few markers per cluster
top <- lapply(mgs, \(df) rownames(df)[df$Top <= 3])
length(top <- unique(unlist(top)))
```

Example 47 (r):
```r
# differential gene expression analysis
mgs <- findMarkers(spe, groups=spe$Leiden, direction="up")
# select for a few markers per cluster
top <- lapply(mgs, \(df) rownames(df)[df$Top <= 3])
length(top <- unique(unlist(top)))
```

Example 48 (unknown):
```unknown
# average expression by clusters
pbs <- aggregateAcrossCells(spe, 
    ids=spe$Leiden, subset.row=top, 
    use.assay.type="logcounts", statistics="mean")
# visualize averages z-scaled across clusters
pheatmap(mat=t(assay(pbs)), scale="column", breaks=seq(-2, 2, length=101))
```

Example 49 (r):
```r
# average expression by clusters
pbs <- aggregateAcrossCells(spe, 
    ids=spe$Leiden, subset.row=top, 
    use.assay.type="logcounts", statistics="mean")
# visualize averages z-scaled across clusters
pheatmap(mat=t(assay(pbs)), scale="column", breaks=seq(-2, 2, length=101))
```

Example 50 (r):
```r
# average expression by clusters
pbs <- aggregateAcrossCells(spe, 
    ids=spe$Leiden, subset.row=top, 
    use.assay.type="logcounts", statistics="mean")
# visualize averages z-scaled across clusters
pheatmap(mat=t(assay(pbs)), scale="column", breaks=seq(-2, 2, length=101))
```

---

## 14 Workflow: Visium CRC – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/seq-workflow-visium-crc.html

**Contents:**
- Table of contents
- 14 Workflow: Visium CRC
- 14.1 Preamble
  - 14.1.1 Introduction
  - 14.1.2 Dependencies
- 14.2 Data import
- 14.3 Quality control
- 14.4 Processing
- 14.5 Clustering
- 14.6 Deconvolution
- 14.7 Exploratory
- 14.8 Signatures
- 14.9 Appendix
  - References

In this demo, we will be analyzing Visium data on a human colorectal cancer biopsy from de Oliveira et al. (2025). Rather than recapitulating all possible analyses, our goal is to highlight those that might be of particular interest in the context of these data.

Let’s see which spots would be excluded according to the above criteria:

It seems like low-quality spots are highly spatially organized, so that might might encourage us to not remove them, for now. We will see further below how the quality control metrics used here, and spots deemed to be discarded, are distributed across (transcription-based) clusters.

As an unsupervised approach, we perform shared nearest-neighbor (SNN) graph-based clustering using the Leiden community detection algorithm.

In a complementary approach, we deconvolute spot measurements using (annotated) reference single-cell data provided by the authors. Let’s first retrieve these data, alongside corresponding cell metadata, which includes low- (Level1) and high-resolution (Level2) annotations into 10 and 32 subpopulations, respectively.

Next, we perform deconvolution with spacexr (RCTD) (Cable et al. 2022). By default, runRctd()’s rctd_mode="doublet", i.e., at most two subpopulations are fit per pixel; here, we set rctd_mode="full" in order to allow for an arbitrary number of subpopulations to be fit instead.

Weights inferred by RCTD should be normalized such that proportions of cell types sum to 1 in each spot:

For comparison with unsupervised clustering (SNN-based Leiden), we also include assignments we would obtain if we were to assign spots the most frequent label (in terms of deconvolution estimates):

We can also compartmentalize the tissue into broad biological compartments; here, by grouping RCTD-based subpopulation assignments into four classes:

Let’s visualize deconvolution weights in space, i.e., coloring by the proportion of a given cell type estimated to fall within a given spot:

To help characterize subpopulations from unsupervised clustering, we can view their distribution across deconvolution-based clusters and broad domains; e.g., tumor spots are quite diverse, while smooth muscle spots and (normal) epithelia map almost completely to a single cluster:

Let’s inspect the key drivers of (expression) variability in terms of PCs. Considering clustering and deconvolution results from above, we can see that

Quality control metrics tend to be low for specific clusters. Their patch-like pattern, in turn, explains the clustering of low-quality spots seen earlier.

Rather than investigating single genes, we can also evaluate the expression of sets of genes (e.g., pathway signatures); e.g., malignant tissue may differ in metabolic activity such as glycolysis and fatty acid metabolism, or exhibit increased apoptosis (cell death) etc. Here, we retrieve hallmark gene sets for some biological phenomena from MSigDB, using the msigdbr package:

Next, we will score these using AUCell (Aibar et al. 2017), which works in two steps: (i) rank genes for every observation (here, spots), and (ii) compute AUC values for each gene set. In essence, these represent the fraction of genes (within top-ranked genes; default 5%) that are in a given set; i.e., high values correspond to high activity (in terms of coordinated gene expression).

For simplicity, we’ll continue investigating only those signatures with the highest score variability across spots:

To summarize, MYC signalling is absent in stromal regions; the fibroblast ring surrounding a cancerous patch exhibits EMT, angiogenesis, etc.; INFa response and TNFa signalling is patch-like in both stroma and malignant epithelia.

To ease interpretability, we can stratify AUCell scores by spot labels; these may stem from an unsupervised or deconvolution-based approach:

For the latter, we may instead correlate set scores with proportion estimates (rather than discretizing labels according to the dominant subpopulation):

**Examples:**

Example 1 (unknown):
```unknown
library(osfr)
library(scran)
library(scater)
library(igraph)
library(AUCell)
library(scuttle)
library(spacexr)
library(msigdbr)
library(VisiumIO)
library(jsonlite)
library(ggspavis)
library(pheatmap)
library(patchwork)
library(OSTA.data)
library(BiocParallel)
library(DropletUtils)
library(SpatialExperiment)
# specify whether/how to 
# perform parallelization
bp <- MulticoreParam(th <- 4)
# set seed for random number generation
# in order to make results reproducible
set.seed(194849)
```

Example 2 (r):
```r
library(osfr)
library(scran)
library(scater)
library(igraph)
library(AUCell)
library(scuttle)
library(spacexr)
library(msigdbr)
library(VisiumIO)
library(jsonlite)
library(ggspavis)
library(pheatmap)
library(patchwork)
library(OSTA.data)
library(BiocParallel)
library(DropletUtils)
library(SpatialExperiment)
# specify whether/how to 
# perform parallelization
bp <- MulticoreParam(th <- 4)
# set seed for random number generation
# in order to make results reproducible
set.seed(194849)
```

Example 3 (r):
```r
library(osfr)
library(scran)
library(scater)
library(igraph)
library(AUCell)
library(scuttle)
library(spacexr)
library(msigdbr)
library(VisiumIO)
library(jsonlite)
library(ggspavis)
library(pheatmap)
library(patchwork)
library(OSTA.data)
library(BiocParallel)
library(DropletUtils)
library(SpatialExperiment)
# specify whether/how to 
# perform parallelization
bp <- MulticoreParam(th <- 4)
# set seed for random number generation
# in order to make results reproducible
set.seed(194849)
```

Example 4 (python):
```python
# retrieve dataset from OSF repo
id <- "Visium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
```

Example 5 (r):
```r
# retrieve dataset from OSF repo
id <- "Visium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
```

Example 6 (r):
```r
# retrieve dataset from OSF repo
id <- "Visium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
```

Example 7 (unknown):
```unknown
# read into 'SpatialExperiment'
obj <- TENxVisium(
    spacerangerOut=file.path(td, "outs"), 
    format="h5", 
    images="lowres")
(spe <- import(obj))
```

Example 8 (r):
```r
# read into 'SpatialExperiment'
obj <- TENxVisium(
    spacerangerOut=file.path(td, "outs"), 
    format="h5", 
    images="lowres")
(spe <- import(obj))
```

Example 9 (r):
```r
# read into 'SpatialExperiment'
obj <- TENxVisium(
    spacerangerOut=file.path(td, "outs"), 
    format="h5", 
    images="lowres")
(spe <- import(obj))
```

Example 10 (python):
```python
##  class: SpatialExperiment 
##  dim: 18085 4269 
##  metadata(2): resources spatialList
##  assays(1): counts
##  rownames(18085): ENSG00000187634 ENSG00000188976 ... ENSG00000198695
##    ENSG00000198727
##  rowData names(3): ID Symbol Type
##  colnames(4269): AACAATGTGCTCCGAG-1 AACACCATTCGCATAC-1 ...
##    TGTTGGTGCGGAATCA-1 TGTTGGTGGACTCAGG-1
##  colData names(4): in_tissue array_row array_col sample_id
##  reducedDimNames(0):
##  mainExpName: Gene Expression
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 11 (python):
```python
##  class: SpatialExperiment 
##  dim: 18085 4269 
##  metadata(2): resources spatialList
##  assays(1): counts
##  rownames(18085): ENSG00000187634 ENSG00000188976 ... ENSG00000198695
##    ENSG00000198727
##  rowData names(3): ID Symbol Type
##  colnames(4269): AACAATGTGCTCCGAG-1 AACACCATTCGCATAC-1 ...
##    TGTTGGTGCGGAATCA-1 TGTTGGTGGACTCAGG-1
##  colData names(4): in_tissue array_row array_col sample_id
##  reducedDimNames(0):
##  mainExpName: Gene Expression
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 12 (unknown):
```unknown
# use gene symbols as feature names
rownames(spe) <- make.unique(rowData(spe)$Symbol)
# add per-cell quality control metrics
sub <- list(mt=grep("^MT-", rownames(spe)))
spe <- addPerCellQCMetrics(spe, subsets=sub)
```

Example 13 (r):
```r
# use gene symbols as feature names
rownames(spe) <- make.unique(rowData(spe)$Symbol)
# add per-cell quality control metrics
sub <- list(mt=grep("^MT-", rownames(spe)))
spe <- addPerCellQCMetrics(spe, subsets=sub)
```

Example 14 (r):
```r
# use gene symbols as feature names
rownames(spe) <- make.unique(rowData(spe)$Symbol)
# add per-cell quality control metrics
sub <- list(mt=grep("^MT-", rownames(spe)))
spe <- addPerCellQCMetrics(spe, subsets=sub)
```

Example 15 (python):
```python
# determine outliers via thresholding on MAD from the median
ol <- perCellQCFilters(spe, sub.fields="subsets_mt_percent")
# add results as cell metadata
colData(spe)[names(ol)] <- ol 
# tabulate # and % of cells that'd 
# be discarded for different reasons
data.frame(
    check.names=FALSE,
    `#`=apply(ol, 2, sum), 
    `%`=round(100*apply(ol, 2, mean), 2))
```

Example 16 (r):
```r
# determine outliers via thresholding on MAD from the median
ol <- perCellQCFilters(spe, sub.fields="subsets_mt_percent")
# add results as cell metadata
colData(spe)[names(ol)] <- ol 
# tabulate # and % of cells that'd 
# be discarded for different reasons
data.frame(
    check.names=FALSE,
    `#`=apply(ol, 2, sum), 
    `%`=round(100*apply(ol, 2, mean), 2))
```

Example 17 (r):
```r
# determine outliers via thresholding on MAD from the median
ol <- perCellQCFilters(spe, sub.fields="subsets_mt_percent")
# add results as cell metadata
colData(spe)[names(ol)] <- ol 
# tabulate # and % of cells that'd 
# be discarded for different reasons
data.frame(
    check.names=FALSE,
    `#`=apply(ol, 2, sum), 
    `%`=round(100*apply(ol, 2, mean), 2))
```

Example 18 (unknown):
```unknown
##                            #     %
##  low_lib_size              3  0.07
##  low_n_features          636 14.90
##  high_subsets_mt_percent 161  3.77
##  discard                 779 18.25
```

Example 19 (unknown):
```unknown
##                            #     %
##  low_lib_size              3  0.07
##  low_n_features          636 14.90
##  high_subsets_mt_percent 161  3.77
##  discard                 779 18.25
```

Example 20 (unknown):
```unknown
lapply(names(ol), \(.) 
    plotCoords(spe, annotate=.) + ggtitle(.)) |>
    wrap_plots(nrow=1, guides="collect") &
    guides(col=guide_legend(override.aes=list(size=3))) &
    scale_color_manual("discard", values=c("lavender", "purple")) &
    theme(plot.title=element_text(hjust=0.5), legend.key.size=unit(0, "lines"))
```

Example 21 (r):
```r
lapply(names(ol), \(.) 
    plotCoords(spe, annotate=.) + ggtitle(.)) |>
    wrap_plots(nrow=1, guides="collect") &
    guides(col=guide_legend(override.aes=list(size=3))) &
    scale_color_manual("discard", values=c("lavender", "purple")) &
    theme(plot.title=element_text(hjust=0.5), legend.key.size=unit(0, "lines"))
```

Example 22 (r):
```r
lapply(names(ol), \(.) 
    plotCoords(spe, annotate=.) + ggtitle(.)) |>
    wrap_plots(nrow=1, guides="collect") &
    guides(col=guide_legend(override.aes=list(size=3))) &
    scale_color_manual("discard", values=c("lavender", "purple")) &
    theme(plot.title=element_text(hjust=0.5), legend.key.size=unit(0, "lines"))
```

Example 23 (unknown):
```unknown
# log-library size normalization
spe <- logNormCounts(spe)
# highly variable feature selection
tbl <- modelGeneVar(spe)
sel <- getTopHVGs(tbl, n=2e3)
# principal component analysis
spe <- runPCA(spe, subset_row=sel)
```

Example 24 (r):
```r
# log-library size normalization
spe <- logNormCounts(spe)
# highly variable feature selection
tbl <- modelGeneVar(spe)
sel <- getTopHVGs(tbl, n=2e3)
# principal component analysis
spe <- runPCA(spe, subset_row=sel)
```

Example 25 (r):
```r
# log-library size normalization
spe <- logNormCounts(spe)
# highly variable feature selection
tbl <- modelGeneVar(spe)
sel <- getTopHVGs(tbl, n=2e3)
# principal component analysis
spe <- runPCA(spe, subset_row=sel)
```

Example 26 (unknown):
```unknown
# build shared nearest-neighbor (SNN) graph
g <- buildSNNGraph(spe, use.dimred="PCA", type="jaccard")
# cluster via Leiden community detection algorithm
k <- cluster_leiden(g, objective_function="modularity", resolution=0.5)
table(spe$Leiden <- factor(k$membership))
```

Example 27 (r):
```r
# build shared nearest-neighbor (SNN) graph
g <- buildSNNGraph(spe, use.dimred="PCA", type="jaccard")
# cluster via Leiden community detection algorithm
k <- cluster_leiden(g, objective_function="modularity", resolution=0.5)
table(spe$Leiden <- factor(k$membership))
```

Example 28 (r):
```r
# build shared nearest-neighbor (SNN) graph
g <- buildSNNGraph(spe, use.dimred="PCA", type="jaccard")
# cluster via Leiden community detection algorithm
k <- cluster_leiden(g, objective_function="modularity", resolution=0.5)
table(spe$Leiden <- factor(k$membership))
```

Example 29 (unknown):
```unknown
##  
##    1   2   3   4   5   6   7   8   9  10 
##  326 504 710 432 732 458 315 171 469 152
```

Example 30 (unknown):
```unknown
##  
##    1   2   3   4   5   6   7   8   9  10 
##  326 504 710 432 732 458 315 171 469 152
```

Example 31 (python):
```python
# retrieve dataset from OSF repo
id <- "Chromium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
```

Example 32 (r):
```r
# retrieve dataset from OSF repo
id <- "Chromium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
```

Example 33 (r):
```r
# retrieve dataset from OSF repo
id <- "Chromium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
```

Example 34 (python):
```python
# read into 'SingleCellExperiment'
fs <- list.files(td, full.names=TRUE)
h5 <- grep("h5$", fs, value=TRUE)
sce <- read10xCounts(h5, col.names=TRUE)
# add cell metadata
csv <- grep("csv$", fs, value=TRUE)
cd <- read.csv(csv, row.names=1)
colData(sce)[names(cd)] <- cd[colnames(sce), ]
# use gene symbols as feature names
rownames(sce) <- make.unique(rowData(sce)$Symbol)
# exclude cells deemed to be of low-quality
sce <- sce[, sce$QCFilter == "Keep"]
# tabulate subpopulations
table(sce$Level1)
```

Example 35 (r):
```r
# read into 'SingleCellExperiment'
fs <- list.files(td, full.names=TRUE)
h5 <- grep("h5$", fs, value=TRUE)
sce <- read10xCounts(h5, col.names=TRUE)
# add cell metadata
csv <- grep("csv$", fs, value=TRUE)
cd <- read.csv(csv, row.names=1)
colData(sce)[names(cd)] <- cd[colnames(sce), ]
# use gene symbols as feature names
rownames(sce) <- make.unique(rowData(sce)$Symbol)
# exclude cells deemed to be of low-quality
sce <- sce[, sce$QCFilter == "Keep"]
# tabulate subpopulations
table(sce$Level1)
```

Example 36 (r):
```r
# read into 'SingleCellExperiment'
fs <- list.files(td, full.names=TRUE)
h5 <- grep("h5$", fs, value=TRUE)
sce <- read10xCounts(h5, col.names=TRUE)
# add cell metadata
csv <- grep("csv$", fs, value=TRUE)
cd <- read.csv(csv, row.names=1)
colData(sce)[names(cd)] <- cd[colnames(sce), ]
# use gene symbols as feature names
rownames(sce) <- make.unique(rowData(sce)$Symbol)
# exclude cells deemed to be of low-quality
sce <- sce[, sce$QCFilter == "Keep"]
# tabulate subpopulations
table(sce$Level1)
```

Example 37 (unknown):
```unknown
##  
##                B cells           Endothelial            Fibroblast 
##                  33611                  7969                 28653 
##  Intestinal Epithelial               Myeloid              Neuronal 
##                  22763                 25105                  4199 
##          Smooth Muscle               T cells                 Tumor 
##                  43308                 29272                 65626
```

Example 38 (unknown):
```unknown
##  
##                B cells           Endothelial            Fibroblast 
##                  33611                  7969                 28653 
##  Intestinal Epithelial               Myeloid              Neuronal 
##                  22763                 25105                  4199 
##          Smooth Muscle               T cells                 Tumor 
##                  43308                 29272                 65626
```

Example 39 (unknown):
```unknown
rctd_mode="doublet"
```

Example 40 (unknown):
```unknown
rctd_mode="full"
```

Example 41 (python):
```python
# prep reference data (Chromium);
# subset cells from same patient
.sce <- sce[, grepl("P2", sce$Patient)]
# downsample to at most 4,000 cells per cluster
cs <- split(seq_len(ncol(.sce)), .sce$Level1)
cs <- lapply(cs, \(.) sample(., min(length(.), 4e3)))
.sce <- .sce[, unlist(cs)]
# run 'RCTD' deconvolution
rctd_data <- createRctd(spe, .sce, cell_type_col="Level1")
(res <- runRctd(rctd_data, max_cores=th, rctd_mode="full"))
```

Example 42 (r):
```r
# prep reference data (Chromium);
# subset cells from same patient
.sce <- sce[, grepl("P2", sce$Patient)]
# downsample to at most 4,000 cells per cluster
cs <- split(seq_len(ncol(.sce)), .sce$Level1)
cs <- lapply(cs, \(.) sample(., min(length(.), 4e3)))
.sce <- .sce[, unlist(cs)]
# run 'RCTD' deconvolution
rctd_data <- createRctd(spe, .sce, cell_type_col="Level1")
(res <- runRctd(rctd_data, max_cores=th, rctd_mode="full"))
```

Example 43 (r):
```r
# prep reference data (Chromium);
# subset cells from same patient
.sce <- sce[, grepl("P2", sce$Patient)]
# downsample to at most 4,000 cells per cluster
cs <- split(seq_len(ncol(.sce)), .sce$Level1)
cs <- lapply(cs, \(.) sample(., min(length(.), 4e3)))
.sce <- .sce[, unlist(cs)]
# run 'RCTD' deconvolution
rctd_data <- createRctd(spe, .sce, cell_type_col="Level1")
(res <- runRctd(rctd_data, max_cores=th, rctd_mode="full"))
```

Example 44 (python):
```python
##  class: SpatialExperiment 
##  dim: 9 4269 
##  metadata(4): spatial_rna config cell_type_info internal_vars
##  assays(1): weights
##  rownames(9): B cells Endothelial ... T cells Tumor
##  rowData names(0):
##  colnames(4269): AACAATGTGCTCCGAG-1 AACACCATTCGCATAC-1 ...
##    TGTTGGTGCGGAATCA-1 TGTTGGTGGACTCAGG-1
##  colData names(1): sample_id
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : x y
##  imgData names(0):
```

Example 45 (python):
```python
##  class: SpatialExperiment 
##  dim: 9 4269 
##  metadata(4): spatial_rna config cell_type_info internal_vars
##  assays(1): weights
##  rownames(9): B cells Endothelial ... T cells Tumor
##  rowData names(0):
##  colnames(4269): AACAATGTGCTCCGAG-1 AACACCATTCGCATAC-1 ...
##    TGTTGGTGCGGAATCA-1 TGTTGGTGGACTCAGG-1
##  colData names(1): sample_id
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : x y
##  imgData names(0):
```

Example 46 (python):
```python
# scale weights such that they sum to 1
ws <- assay(res)
ws <- sweep(ws, 2, colSums(ws), `/`)
# add proportion estimates as metadata
ws <- data.frame(t(as.matrix(ws)))
colData(spe)[names(ws)] <- ws[colnames(spe), ]
```

Example 47 (r):
```r
# scale weights such that they sum to 1
ws <- assay(res)
ws <- sweep(ws, 2, colSums(ws), `/`)
# add proportion estimates as metadata
ws <- data.frame(t(as.matrix(ws)))
colData(spe)[names(ws)] <- ws[colnames(spe), ]
```

Example 48 (r):
```r
# scale weights such that they sum to 1
ws <- assay(res)
ws <- sweep(ws, 2, colSums(ws), `/`)
# add proportion estimates as metadata
ws <- data.frame(t(as.matrix(ws)))
colData(spe)[names(ws)] <- ws[colnames(spe), ]
```

Example 49 (unknown):
```unknown
ids <- names(ws)[apply(ws, 1, which.max)]
table(spe$RCTD <- factor(ids), spe$Leiden)
```

Example 50 (r):
```r
ids <- names(ws)[apply(ws, 1, which.max)]
table(spe$RCTD <- factor(ids), spe$Leiden)
```

Example 51 (r):
```r
ids <- names(ws)[apply(ws, 1, which.max)]
table(spe$RCTD <- factor(ids), spe$Leiden)
```

Example 52 (unknown):
```unknown
##                         
##                            1   2   3   4   5   6   7   8   9  10
##    B.cells                 0  42   0   6   0   4   0   0   0   0
##    Endothelial             0 113   0   0   0  23   0   0   0   0
##    Fibroblast              0 271   0   0  11  57 313   0   0   0
##    Intestinal.Epithelial   0   4   0   4   0   0   0   0 466  10
##    Myeloid                 0  16   0   0   2   3   0   0   0   0
##    Smooth.Muscle           0   8   0   0   0 362   0   0   0   0
##    T.cells                 0  11   0   0   0   3   0   0   0   0
##    Tumor                 326  39 710 422 719   6   2 171   3 142
```

Example 53 (unknown):
```unknown
##                         
##                            1   2   3   4   5   6   7   8   9  10
##    B.cells                 0  42   0   6   0   4   0   0   0   0
##    Endothelial             0 113   0   0   0  23   0   0   0   0
##    Fibroblast              0 271   0   0  11  57 313   0   0   0
##    Intestinal.Epithelial   0   4   0   4   0   0   0   0 466  10
##    Myeloid                 0  16   0   0   2   3   0   0   0   0
##    Smooth.Muscle           0   8   0   0   0 362   0   0   0   0
##    T.cells                 0  11   0   0   0   3   0   0   0   0
##    Tumor                 326  39 710 422 719   6   2 171   3 142
```

Example 54 (unknown):
```unknown
lab <- list(
    tum="Tumor",
    epi="Intestinal.Epithelial",
    imm=c("B.cells", "T.cells", "Myeloid"),
    str=c("Endothelial", "Fibroblast", "Smooth.Muscle"))
idx <- match(spe$RCTD, unlist(lab))
lab <- rep.int(names(lab), sapply(lab, length))
table(spe$Domain <- factor(lab[idx]))
```

Example 55 (r):
```r
lab <- list(
    tum="Tumor",
    epi="Intestinal.Epithelial",
    imm=c("B.cells", "T.cells", "Myeloid"),
    str=c("Endothelial", "Fibroblast", "Smooth.Muscle"))
idx <- match(spe$RCTD, unlist(lab))
lab <- rep.int(names(lab), sapply(lab, length))
table(spe$Domain <- factor(lab[idx]))
```

Example 56 (r):
```r
lab <- list(
    tum="Tumor",
    epi="Intestinal.Epithelial",
    imm=c("B.cells", "T.cells", "Myeloid"),
    str=c("Endothelial", "Fibroblast", "Smooth.Muscle"))
idx <- match(spe$RCTD, unlist(lab))
lab <- rep.int(names(lab), sapply(lab, length))
table(spe$Domain <- factor(lab[idx]))
```

Example 57 (unknown):
```unknown
##  
##   epi  imm  str  tum 
##   484   87 1158 2540
```

Example 58 (unknown):
```unknown
##  
##   epi  imm  str  tum 
##   484   87 1158 2540
```

Example 59 (unknown):
```unknown
lapply(names(ws), \(.) 
    plotCoords(spe, annotate=.)) |>
    wrap_plots(nrow=3) & theme(
    legend.key.width=unit(0.5, "lines"),
    legend.key.height=unit(1, "lines")) &
    scale_color_gradientn(colors=pals::jet())
```

Example 60 (r):
```r
lapply(names(ws), \(.) 
    plotCoords(spe, annotate=.)) |>
    wrap_plots(nrow=3) & theme(
    legend.key.width=unit(0.5, "lines"),
    legend.key.height=unit(1, "lines")) &
    scale_color_gradientn(colors=pals::jet())
```

Example 61 (r):
```r
lapply(names(ws), \(.) 
    plotCoords(spe, annotate=.)) |>
    wrap_plots(nrow=3) & theme(
    legend.key.width=unit(0.5, "lines"),
    legend.key.height=unit(1, "lines")) &
    scale_color_gradientn(colors=pals::jet())
```

Example 62 (unknown):
```unknown
lapply(c("Leiden", "Domain", "RCTD"), 
    \(.) plotCoords(spe, annotate=.)) |>
    wrap_plots(nrow=1) &
    theme(legend.key.size=unit(0, "lines")) &
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 63 (r):
```r
lapply(c("Leiden", "Domain", "RCTD"), 
    \(.) plotCoords(spe, annotate=.)) |>
    wrap_plots(nrow=1) &
    theme(legend.key.size=unit(0, "lines")) &
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 64 (r):
```r
lapply(c("Leiden", "Domain", "RCTD"), 
    \(.) plotCoords(spe, annotate=.)) |>
    wrap_plots(nrow=1) &
    theme(legend.key.size=unit(0, "lines")) &
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 65 (unknown):
```unknown
cd <- data.frame(colData(spe))
df <- as.data.frame(with(cd, table(RCTD, Leiden)))
fd <- as.data.frame(with(cd, table(Domain, Leiden)))
ggplot(df, aes(Freq, RCTD, fill=Leiden)) + ggtitle("RCTD") +
ggplot(fd, aes(Freq, Domain, fill=Leiden)) + ggtitle("Domain") +
plot_layout(nrow=1, guides="collect") &
    labs(x="Proportion", y=NULL) &
    coord_cartesian(expand=FALSE) &
    geom_col(width=1, col="white", position="fill") &
    scale_fill_manual(values=unname(pals::trubetskoy())) &
    theme_minimal() & theme(aspect.ratio=1,
        legend.key.size=unit(2/3, "lines"),
        plot.title=element_text(hjust=0.5))
```

Example 66 (r):
```r
cd <- data.frame(colData(spe))
df <- as.data.frame(with(cd, table(RCTD, Leiden)))
fd <- as.data.frame(with(cd, table(Domain, Leiden)))
ggplot(df, aes(Freq, RCTD, fill=Leiden)) + ggtitle("RCTD") +
ggplot(fd, aes(Freq, Domain, fill=Leiden)) + ggtitle("Domain") +
plot_layout(nrow=1, guides="collect") &
    labs(x="Proportion", y=NULL) &
    coord_cartesian(expand=FALSE) &
    geom_col(width=1, col="white", position="fill") &
    scale_fill_manual(values=unname(pals::trubetskoy())) &
    theme_minimal() & theme(aspect.ratio=1,
        legend.key.size=unit(2/3, "lines"),
        plot.title=element_text(hjust=0.5))
```

Example 67 (r):
```r
cd <- data.frame(colData(spe))
df <- as.data.frame(with(cd, table(RCTD, Leiden)))
fd <- as.data.frame(with(cd, table(Domain, Leiden)))
ggplot(df, aes(Freq, RCTD, fill=Leiden)) + ggtitle("RCTD") +
ggplot(fd, aes(Freq, Domain, fill=Leiden)) + ggtitle("Domain") +
plot_layout(nrow=1, guides="collect") &
    labs(x="Proportion", y=NULL) &
    coord_cartesian(expand=FALSE) &
    geom_col(width=1, col="white", position="fill") &
    scale_fill_manual(values=unname(pals::trubetskoy())) &
    theme_minimal() & theme(aspect.ratio=1,
        legend.key.size=unit(2/3, "lines"),
        plot.title=element_text(hjust=0.5))
```

Example 68 (unknown):
```unknown
pcs <- reducedDim(spe, "PCA")
colData(spe)[colnames(pcs)] <- pcs
lapply(colnames(pcs)[seq_len(6)], 
    \(.) plotCoords(spe, annotate=.) +
    scale_color_gradientn(., colors=pals::jet())) |>
    wrap_plots(nrow=2) & theme(
        plot.title=element_blank(),
        legend.key.width=unit(0.5, "lines"),
        legend.key.height=unit(1, "lines"))
```

Example 69 (r):
```r
pcs <- reducedDim(spe, "PCA")
colData(spe)[colnames(pcs)] <- pcs
lapply(colnames(pcs)[seq_len(6)], 
    \(.) plotCoords(spe, annotate=.) +
    scale_color_gradientn(., colors=pals::jet())) |>
    wrap_plots(nrow=2) & theme(
        plot.title=element_blank(),
        legend.key.width=unit(0.5, "lines"),
        legend.key.height=unit(1, "lines"))
```

Example 70 (r):
```r
pcs <- reducedDim(spe, "PCA")
colData(spe)[colnames(pcs)] <- pcs
lapply(colnames(pcs)[seq_len(6)], 
    \(.) plotCoords(spe, annotate=.) +
    scale_color_gradientn(., colors=pals::jet())) |>
    wrap_plots(nrow=2) & theme(
        plot.title=element_blank(),
        legend.key.width=unit(0.5, "lines"),
        legend.key.height=unit(1, "lines"))
```

Example 71 (unknown):
```unknown
lapply(c("detected", "log_sum", "subsets_mt_percent"), \(.)
    plotColData(spe, x=., y="Leiden", color_by="discard", point_size=0.1) +
    scale_x_discrete(limits=names(sort(by(spe[[.]], spe$Leiden, median))))) |>
    wrap_plots(nrow=1, guides="collect") &
    scale_color_manual("discard", values=c("lavender", "purple")) &
    guides(col=guide_legend(override.aes=list(alpha=1, size=3))) &
    theme_minimal() & theme(
        panel.grid.minor=element_blank(), 
        legend.key.size=unit(0, "lines"))
```

Example 72 (r):
```r
lapply(c("detected", "log_sum", "subsets_mt_percent"), \(.)
    plotColData(spe, x=., y="Leiden", color_by="discard", point_size=0.1) +
    scale_x_discrete(limits=names(sort(by(spe[[.]], spe$Leiden, median))))) |>
    wrap_plots(nrow=1, guides="collect") &
    scale_color_manual("discard", values=c("lavender", "purple")) &
    guides(col=guide_legend(override.aes=list(alpha=1, size=3))) &
    theme_minimal() & theme(
        panel.grid.minor=element_blank(), 
        legend.key.size=unit(0, "lines"))
```

Example 73 (r):
```r
lapply(c("detected", "log_sum", "subsets_mt_percent"), \(.)
    plotColData(spe, x=., y="Leiden", color_by="discard", point_size=0.1) +
    scale_x_discrete(limits=names(sort(by(spe[[.]], spe$Leiden, median))))) |>
    wrap_plots(nrow=1, guides="collect") &
    scale_color_manual("discard", values=c("lavender", "purple")) &
    guides(col=guide_legend(override.aes=list(alpha=1, size=3))) &
    theme_minimal() & theme(
        panel.grid.minor=element_blank(), 
        legend.key.size=unit(0, "lines"))
```

Example 74 (python):
```python
# retrieve hallmark gene sets from 'MSigDB'
db <- msigdbr(species="Homo sapiens", category="H")
```

Example 75 (r):
```r
# retrieve hallmark gene sets from 'MSigDB'
db <- msigdbr(species="Homo sapiens", category="H")
```

Example 76 (r):
```r
# retrieve hallmark gene sets from 'MSigDB'
db <- msigdbr(species="Homo sapiens", category="H")
```

Example 77 (unknown):
```unknown
##  Warning: The `category` argument of `msigdbr()` is deprecated as of msigdbr 10.0.0.
##  ℹ Please use the `collection` argument instead.
```

Example 78 (unknown):
```unknown
##  Warning: The `category` argument of `msigdbr()` is deprecated as of msigdbr 10.0.0.
##  ℹ Please use the `collection` argument instead.
```

Example 79 (unknown):
```unknown
# get list of gene symbols, one element per set
gs <- split(db$ensembl_gene, db$gs_name)
# simplify set identifiers (drop prefix, use lower case)
names(gs) <- tolower(gsub("HALLMARK_", "", names(gs)))
# how many sets?
length(gs)
```

Example 80 (r):
```r
# get list of gene symbols, one element per set
gs <- split(db$ensembl_gene, db$gs_name)
# simplify set identifiers (drop prefix, use lower case)
names(gs) <- tolower(gsub("HALLMARK_", "", names(gs)))
# how many sets?
length(gs)
```

Example 81 (r):
```r
# get list of gene symbols, one element per set
gs <- split(db$ensembl_gene, db$gs_name)
# simplify set identifiers (drop prefix, use lower case)
names(gs) <- tolower(gsub("HALLMARK_", "", names(gs)))
# how many sets?
length(gs)
```

Example 82 (unknown):
```unknown
# how many genes in each?
range(sapply(gs, length))
```

Example 83 (r):
```r
# how many genes in each?
range(sapply(gs, length))
```

Example 84 (r):
```r
# how many genes in each?
range(sapply(gs, length))
```

Example 85 (unknown):
```unknown
##  [1]  32 201
```

Example 86 (unknown):
```unknown
##  [1]  32 201
```

Example 87 (python):
```python
# realize (sparse) gene expression matrix
mtx <- as(logcounts(spe), "dgCMatrix") 
# use ensembl identifiers as feature names
rownames(mtx) <- rowData(spe)$ID
# build per-spot gene rankings
rnk <- AUCell_buildRankings(mtx, BPPARAM=bp, plotStats=FALSE, verbose=FALSE)
# calculate AUC for each gene set in each spot
auc <- AUCell_calcAUC(geneSets=gs, rankings=rnk, nCores=th, verbose=FALSE)
# add results as spot metadata
colData(spe)[rownames(auc)] <- res <- t(assay(auc))
```

Example 88 (r):
```r
# realize (sparse) gene expression matrix
mtx <- as(logcounts(spe), "dgCMatrix") 
# use ensembl identifiers as feature names
rownames(mtx) <- rowData(spe)$ID
# build per-spot gene rankings
rnk <- AUCell_buildRankings(mtx, BPPARAM=bp, plotStats=FALSE, verbose=FALSE)
# calculate AUC for each gene set in each spot
auc <- AUCell_calcAUC(geneSets=gs, rankings=rnk, nCores=th, verbose=FALSE)
# add results as spot metadata
colData(spe)[rownames(auc)] <- res <- t(assay(auc))
```

Example 89 (r):
```r
# realize (sparse) gene expression matrix
mtx <- as(logcounts(spe), "dgCMatrix") 
# use ensembl identifiers as feature names
rownames(mtx) <- rowData(spe)$ID
# build per-spot gene rankings
rnk <- AUCell_buildRankings(mtx, BPPARAM=bp, plotStats=FALSE, verbose=FALSE)
# calculate AUC for each gene set in each spot
auc <- AUCell_calcAUC(geneSets=gs, rankings=rnk, nCores=th, verbose=FALSE)
# add results as spot metadata
colData(spe)[rownames(auc)] <- res <- t(assay(auc))
```

Example 90 (unknown):
```unknown
var <- colVars(res) # variance across spots
top <- names(tail(sort(var), 8)) # top sets)
```

Example 91 (r):
```r
var <- colVars(res) # variance across spots
top <- names(tail(sort(var), 8)) # top sets)
```

Example 92 (r):
```r
var <- colVars(res) # variance across spots
top <- names(tail(sort(var), 8)) # top sets)
```

Example 93 (unknown):
```unknown
lapply(top, \(.) {
    spe[[.]] <- scale(spe[[.]]) # scaling
    plotCoords(spe, annotate=.) # plotting
}) |> 
    # arrange & prettify
    wrap_plots(nrow=2, guides="collect") & 
    scale_color_gradientn(
        colors=pals::jet(),
        oob=scales::squish, 
        limits=c(-2.5, 2.5)) & 
    theme(
        legend.key.width=unit(0.5, "lines"), 
        legend.key.height=unit(1, "lines"))
```

Example 94 (r):
```r
lapply(top, \(.) {
    spe[[.]] <- scale(spe[[.]]) # scaling
    plotCoords(spe, annotate=.) # plotting
}) |> 
    # arrange & prettify
    wrap_plots(nrow=2, guides="collect") & 
    scale_color_gradientn(
        colors=pals::jet(),
        oob=scales::squish, 
        limits=c(-2.5, 2.5)) & 
    theme(
        legend.key.width=unit(0.5, "lines"), 
        legend.key.height=unit(1, "lines"))
```

Example 95 (r):
```r
lapply(top, \(.) {
    spe[[.]] <- scale(spe[[.]]) # scaling
    plotCoords(spe, annotate=.) # plotting
}) |> 
    # arrange & prettify
    wrap_plots(nrow=2, guides="collect") & 
    scale_color_gradientn(
        colors=pals::jet(),
        oob=scales::squish, 
        limits=c(-2.5, 2.5)) & 
    theme(
        legend.key.width=unit(0.5, "lines"), 
        legend.key.height=unit(1, "lines"))
```

Example 96 (unknown):
```unknown
for (. in c("Leiden", "RCTD")) {
    # aggregate AUC values by cluster
    mu <- aggregateAcrossCells(auc[top, ], spe[[.]], 
        use.assay.type="AUC", statistics="mean")
    # visualize as (cluster x set) heatmap
    pheatmap(
        mat=t(assay(mu)), scale="column", col=pals::coolwarm(), main=.,
        cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
}
```

Example 97 (r):
```r
for (. in c("Leiden", "RCTD")) {
    # aggregate AUC values by cluster
    mu <- aggregateAcrossCells(auc[top, ], spe[[.]], 
        use.assay.type="AUC", statistics="mean")
    # visualize as (cluster x set) heatmap
    pheatmap(
        mat=t(assay(mu)), scale="column", col=pals::coolwarm(), main=.,
        cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
}
```

Example 98 (r):
```r
for (. in c("Leiden", "RCTD")) {
    # aggregate AUC values by cluster
    mu <- aggregateAcrossCells(auc[top, ], spe[[.]], 
        use.assay.type="AUC", statistics="mean")
    # visualize as (cluster x set) heatmap
    pheatmap(
        mat=t(assay(mu)), scale="column", col=pals::coolwarm(), main=.,
        cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
}
```

Example 99 (python):
```python
# correlate 'AUCell' signature scores with subpopulation
# proportion estimates from deconvolution with 'RCTD'
cm <- cor(as.matrix(ws), t(assay(auc[top, ])))
```

Example 100 (r):
```r
# correlate 'AUCell' signature scores with subpopulation
# proportion estimates from deconvolution with 'RCTD'
cm <- cor(as.matrix(ws), t(assay(auc[top, ])))
```

Example 101 (r):
```r
# correlate 'AUCell' signature scores with subpopulation
# proportion estimates from deconvolution with 'RCTD'
cm <- cor(as.matrix(ws), t(assay(auc[top, ])))
```

Example 102 (unknown):
```unknown
pheatmap(cm, 
    col=pals::coolwarm(),
    breaks=seq(-1, 1, length=25),
    cellwidth=10, cellheight=10, 
    treeheight_row=5, treeheight_col=5)
```

Example 103 (r):
```r
pheatmap(cm, 
    col=pals::coolwarm(),
    breaks=seq(-1, 1, length=25),
    cellwidth=10, cellheight=10, 
    treeheight_row=5, treeheight_col=5)
```

Example 104 (r):
```r
pheatmap(cm, 
    col=pals::coolwarm(),
    breaks=seq(-1, 1, length=25),
    cellwidth=10, cellheight=10, 
    treeheight_row=5, treeheight_col=5)
```

---

## 20 Neighborhood analysis – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/img-neighborhood-analysis.html

**Contents:**
- Table of contents
- 20 Neighborhood analysis
- 20.1 Preamble
  - 20.1.1 Introduction
  - 20.1.2 Dependencies
- 20.2 Nearest neighbors
- 20.3 Spatial contexts
- 20.4 Co-localization
- 20.5 Spatial density-based analysis
  - 20.5.1 Cell type co-localization on the ROI level
  - 20.5.2 Cell type composition analysis based on density contours
- 20.6 Appendix
  - References

Neighborhood analysis aims to investigate the composition of and interaction between cells and cell types within small regions of tissue, which are referred to as neighborhoods or niches.

Custom spatial analyses may rely on identifying nearest neighbors (NNs) of cells. We recommend RANN for this purpose, which finds NNs in \(O(N\log N)\) time for \(N\) cells (c.f., conventional approaches would take \(O(N^2)\) time) by relying on a Approximate Near Neighbor (ANN) C++ library. Furthermore, there is support for exact, approximate, and fixed-radius searchers. The latter is of particular interest in biology; e.g., one might require \(k\)NNs to lie within a biologically sensible distance as to avoid consideration of cells that are far-off, especially in sparse regions or at tissue borders.

As a toy example, we here compute the \(k\)NNs between a pair of subpopulations, with and without thresholding on NN distances (searchtype="radius").

For the first approach, each cell will receive \(k\) neighbors exactly, but these may lie within an arbitrary distance.

For the second approach, cells will receive \(\leq k\) neighbors, depending on how many cells lie within a radius \(r\).

The neighbors obtained via fixed-radius search (right) are less scattered than those obtained for unlimited distances (left); the former are arguably more meaningful in a biological context:

Note that, we could also set a very large k in order to identify all neighbors within a radius r. In order to prevent unnecessarily costly searches, it is sensible to estimate how many neighbors we would expect, and to set k accordingly. nn2() will otherwise find each cells’ \(k\)NNs, and set the indices of those with a distance \(>r\) to 0.

As an exemplary approach, we here sample 1,000 cells to estimate the highest number of NNs obtained, considering half of all target cells as potential NNs:

For our actual search, we then set k to be twice our estimate. As a final spot-check, we make sure that all cells have fewer than k NNs, since we might otherwise be missing some.

Spatial niche analysis aims at identifying regions of homogeneous composition by grouping cells based on their microenvironment. To this end, methods such as imcRtools (Windhager et al. 2023) rely on a \(k\)-nearest-neighbor (\(k\)NN) graph (based on Euclidean cell-to-cell distances), and clustering cells using common clustering algorithms (according to their neighborhood’s subpopulation frequencies).

Here, we demonstrate how to identify spatial contexts based on \(k\)-means clustering on cluster frequencies among (Euclidean) \(k\)NNs. We recommend readers consult the imcRtools documentation for a much wider range of visualizations and downstream analyses in this context.

Let’s quickly view the subpopulation composition of each spatial context:

Secondly, let’s visualize the obtained spatial contexts in space:

hoodscanR (Liu et al. 2025) also relies on a (Euclidean) \(k\)NN graph to estimate the probability of each cell associating with its NNs. The resulting probability matrix (rows=cells, columns=NNs) can, in turn, be used to assess co-occurrence of subpopulations.

To perform neighborhood co-localization analysis, plotColocal() computes the Pearson correlation of probability distribution between cells. Here, high/low values indicate attraction/repulsion between clusters:

Downstream, calcMetrics() can be used to calculate cell-level entropy and perplexity, which both measure the mixing of cellular neighborhoods. Here, low/high values indicate heterogeneity/homogeneity of a cell’s local neighborhood:

Stratifying these values by subpopulation, we can observe that clusters forming distinct aggregates in space are lowest in entropy/perplexity (i.e., the most homogeneous locally):

scider (Li et al. 2025) defines spatial domains as regions of interest (ROIs) while preserving the tissue structure through spatial density analysis. Kernel density estimation (KDE) is used to describe the spatial distributions of cells, and ROIs are identified based on the spatial density of some cell types of interest (COIs). One can also calculate the spatial density of transcript expression of a gene or a gene set, so that gene (set)-specific ROIs can be identified. ROIs can then be used for downstream analysis such as cell type co-localization, cell type composition and differential expression (DE) analysis. All functions operate on SpatialExperiment objects, allowing seemless integration. Using the Xenium breast carcinoma dataset, we demonstrate a standard scider workflow.

In this example, we define ROIs based on the celluar density of tumor cells, that is, DCIS_1, DCIS_2 and invasive tumor cells are considered as the COI. Firstly, we need to add cell type annotations to colData, where cell type annotations were obtained from the original publication (Janesick et al. 2023).

We first estimate the spatial density of each cell type using the gridDensity() function.

The density value represents the expected number of COI cells on each grid, and can be visualized by the plotDensity() function. For example, here we visualize the density of COI cells:

ROI detection is performed using a graph-based approach as described in Li et al. (2025). Only grids with \(\geq 1\) expected COI cell (estimated COI density \(\geq 1\)) are retained in ROI detection.

These ROIs can then be used for downstream analysis, such as cell type colocalization, spatial domain clustering, and differential expression (DE). Here as an example, we demonstrate an ROI-level cell type co-localization analysis.

scider performs cell type co-localization analysis by calculating the correlation between the spatial densities of every two cell types.

We see that immune and stromal cells are positively colocalized within their respective groups, whereas myoepithelial, DCIS, and invasive tumor populations form distinct, negatively correlated clusters.

Additionally, contour levels can be calculated from the estimated COI density, which is useful for cell type composition analysis.

We can then assign each cell to its corresponding contour level according to their spatial coordinates, and visualize the cell type composition at each COI contour level using the plotCellCompo() function.

For example, we see a decreasing proportion of stromal cells, and an increasing proportion of unlabeled cells as tumor cell density increases. Normally, we would have filtered out unlabeled cells in preprocessing. It is also useful to investigate how cell type composition changes to COI densities within each ROI:

ROIs can also be used to perform other types of downstream analysis, such as gene expression clustering, DE analysis and pathway analysis by pseudo-bulking cells located within each ROI, using the spe2PB() function. Given the pseudo-bulk samples, scider is fully compatible with all limma and edgeR functionalities, allowing arbitrarily complex experimental design to answer various biological questions. We recommend to perform such DE analyses using the voomLmFit() pipeline (Baldoni et al. 2025) or the quasi-likelihood pipeline in edgeR (Chen et al. 2025). Examples of DE and pathway analyses can be found in Li et al. (2025). More case studies will also be available at https://github.com/ChenLaboratory/scider.

**Examples:**

Example 1 (unknown):
```unknown
library(dplyr)
library(tidyr)
library(ggplot2)
library(patchwork)
library(RColorBrewer)
library(BiocParallel)
library(SpatialExperiment)
```

Example 2 (r):
```r
library(dplyr)
library(tidyr)
library(ggplot2)
library(patchwork)
library(RColorBrewer)
library(BiocParallel)
library(SpatialExperiment)
```

Example 3 (r):
```r
library(dplyr)
library(tidyr)
library(ggplot2)
library(patchwork)
library(RColorBrewer)
library(BiocParallel)
library(SpatialExperiment)
```

Example 4 (python):
```python
# load data from previous section
spe <- readRDS("img-spe_cl.rds")
spe$k <- colLabels(spe)
```

Example 5 (r):
```r
# load data from previous section
spe <- readRDS("img-spe_cl.rds")
spe$k <- colLabels(spe)
```

Example 6 (r):
```r
# load data from previous section
spe <- readRDS("img-spe_cl.rds")
spe$k <- colLabels(spe)
```

Example 7 (unknown):
```unknown
# basic theme for spatial plots
theme_xy <- list(
    coord_equal(expand=FALSE), 
    theme_void(), theme(
        plot.margin=margin(l=5),
        legend.key=element_blank(),
        panel.background=element_rect(fill="black")))
```

Example 8 (r):
```r
# basic theme for spatial plots
theme_xy <- list(
    coord_equal(expand=FALSE), 
    theme_void(), theme(
        plot.margin=margin(l=5),
        legend.key=element_blank(),
        panel.background=element_rect(fill="black")))
```

Example 9 (r):
```r
# basic theme for spatial plots
theme_xy <- list(
    coord_equal(expand=FALSE), 
    theme_void(), theme(
        plot.margin=margin(l=5),
        legend.key=element_blank(),
        panel.background=element_rect(fill="black")))
```

Example 10 (unknown):
```unknown
searchtype="radius"
```

Example 11 (unknown):
```unknown
library(RANN)
k <- 10 # num. neighbors
r <- 50 # dist. threshold
i <- spe$k == 1 # source
j <- spe$k == 4 # target
xy <- spatialCoords(spe)
# k-NN search: all cells have k neighbors
ns_k <- nn2(xy[j, ], xy[i, ], k=k)
is_k <- ns_k$nn.idx
all(rowSums(is_k > 0) == k) 
# w/ fixed-radius: cells have 0-k neighbors
ns_r <- nn2(xy[j, ], xy[i, ], k=k, searchtype="radius", r=r)
is_r <- ns_r$nn.idx
range(rowSums(is_r > 0))
```

Example 12 (r):
```r
library(RANN)
k <- 10 # num. neighbors
r <- 50 # dist. threshold
i <- spe$k == 1 # source
j <- spe$k == 4 # target
xy <- spatialCoords(spe)
# k-NN search: all cells have k neighbors
ns_k <- nn2(xy[j, ], xy[i, ], k=k)
is_k <- ns_k$nn.idx
all(rowSums(is_k > 0) == k) 
# w/ fixed-radius: cells have 0-k neighbors
ns_r <- nn2(xy[j, ], xy[i, ], k=k, searchtype="radius", r=r)
is_r <- ns_r$nn.idx
range(rowSums(is_r > 0))
```

Example 13 (r):
```r
library(RANN)
k <- 10 # num. neighbors
r <- 50 # dist. threshold
i <- spe$k == 1 # source
j <- spe$k == 4 # target
xy <- spatialCoords(spe)
# k-NN search: all cells have k neighbors
ns_k <- nn2(xy[j, ], xy[i, ], k=k)
is_k <- ns_k$nn.idx
all(rowSums(is_k > 0) == k) 
# w/ fixed-radius: cells have 0-k neighbors
ns_r <- nn2(xy[j, ], xy[i, ], k=k, searchtype="radius", r=r)
is_r <- ns_r$nn.idx
range(rowSums(is_r > 0))
```

Example 14 (unknown):
```unknown
##  [1] TRUE
##  [1]  0 10
```

Example 15 (unknown):
```unknown
##  [1] TRUE
##  [1]  0 10
```

Example 16 (unknown):
```unknown
df <- data.frame(xy, colData(spe))
p0 <- ggplot(df, aes(x_centroid, y_centroid)) + 
    geom_point(data=df, col="navy", shape=16, size=0) +
    geom_point(data=df[i, ], col="magenta", shape=16, size=0) 
p1 <- p0 + geom_point(
    data=df[which(j)[is_k], ], 
    col="gold", shape=16, size=0) +
    ggtitle("k-nearest neighbors")
p2 <- p0 + geom_point(
    data=df[which(j)[is_r], ], 
    col="gold", shape=16, size=0) +
    ggtitle("fixed-radius search")
(p1 | p2) + plot_layout(nrow=1) & theme_xy
```

Example 17 (r):
```r
df <- data.frame(xy, colData(spe))
p0 <- ggplot(df, aes(x_centroid, y_centroid)) + 
    geom_point(data=df, col="navy", shape=16, size=0) +
    geom_point(data=df[i, ], col="magenta", shape=16, size=0) 
p1 <- p0 + geom_point(
    data=df[which(j)[is_k], ], 
    col="gold", shape=16, size=0) +
    ggtitle("k-nearest neighbors")
p2 <- p0 + geom_point(
    data=df[which(j)[is_r], ], 
    col="gold", shape=16, size=0) +
    ggtitle("fixed-radius search")
(p1 | p2) + plot_layout(nrow=1) & theme_xy
```

Example 18 (r):
```r
df <- data.frame(xy, colData(spe))
p0 <- ggplot(df, aes(x_centroid, y_centroid)) + 
    geom_point(data=df, col="navy", shape=16, size=0) +
    geom_point(data=df[i, ], col="magenta", shape=16, size=0) 
p1 <- p0 + geom_point(
    data=df[which(j)[is_k], ], 
    col="gold", shape=16, size=0) +
    ggtitle("k-nearest neighbors")
p2 <- p0 + geom_point(
    data=df[which(j)[is_r], ], 
    col="gold", shape=16, size=0) +
    ggtitle("fixed-radius search")
(p1 | p2) + plot_layout(nrow=1) & theme_xy
```

Example 19 (unknown):
```unknown
# test search
.i <- sample(which(i), 1e3)
ns <- nn2(
    xy[j, ], xy[.i, ], 
    k=round(sum(j)/2), 
    searchtype="radius", r=r)
(.k <- max(rowSums(ns$nn.idx > 0)))
```

Example 20 (r):
```r
# test search
.i <- sample(which(i), 1e3)
ns <- nn2(
    xy[j, ], xy[.i, ], 
    k=round(sum(j)/2), 
    searchtype="radius", r=r)
(.k <- max(rowSums(ns$nn.idx > 0)))
```

Example 21 (r):
```r
# test search
.i <- sample(which(i), 1e3)
ns <- nn2(
    xy[j, ], xy[.i, ], 
    k=round(sum(j)/2), 
    searchtype="radius", r=r)
(.k <- max(rowSums(ns$nn.idx > 0)))
```

Example 22 (unknown):
```unknown
# real search
ns <- nn2(
    xy[j, ], xy[i, ], 
    k=k <- ceiling(2*.k), 
    searchtype="radius", r=r)
max(rowSums(ns$nn.idx > 0)) < k
```

Example 23 (r):
```r
# real search
ns <- nn2(
    xy[j, ], xy[i, ], 
    k=k <- ceiling(2*.k), 
    searchtype="radius", r=r)
max(rowSums(ns$nn.idx > 0)) < k
```

Example 24 (r):
```r
# real search
ns <- nn2(
    xy[j, ], xy[i, ], 
    k=k <- ceiling(2*.k), 
    searchtype="radius", r=r)
max(rowSums(ns$nn.idx > 0)) < k
```

Example 25 (unknown):
```unknown
##  [1] TRUE
```

Example 26 (unknown):
```unknown
##  [1] TRUE
```

Example 27 (python):
```python
library(imcRtools)
# construct kNN-graph based on Euclidean distances
sqe <- buildSpatialGraph(spe, 
    coords=spatialCoordsNames(spe),
    img_id="sample_id", type="knn", k=10)
# compute cluster frequencies among each cell's kNNs
sqe <- aggregateNeighbors(sqe, 
    colPairName="knn_interaction_graph", 
    aggregate_by="metadata", count_by="k")
# view composition of 1st cell's kNNs
unlist(sqe$aggregatedNeighbors[1, ])
```

Example 28 (r):
```r
library(imcRtools)
# construct kNN-graph based on Euclidean distances
sqe <- buildSpatialGraph(spe, 
    coords=spatialCoordsNames(spe),
    img_id="sample_id", type="knn", k=10)
# compute cluster frequencies among each cell's kNNs
sqe <- aggregateNeighbors(sqe, 
    colPairName="knn_interaction_graph", 
    aggregate_by="metadata", count_by="k")
# view composition of 1st cell's kNNs
unlist(sqe$aggregatedNeighbors[1, ])
```

Example 29 (r):
```r
library(imcRtools)
# construct kNN-graph based on Euclidean distances
sqe <- buildSpatialGraph(spe, 
    coords=spatialCoordsNames(spe),
    img_id="sample_id", type="knn", k=10)
# compute cluster frequencies among each cell's kNNs
sqe <- aggregateNeighbors(sqe, 
    colPairName="knn_interaction_graph", 
    aggregate_by="metadata", count_by="k")
# view composition of 1st cell's kNNs
unlist(sqe$aggregatedNeighbors[1, ])
```

Example 30 (unknown):
```unknown
##    1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16 
##  0.3 0.7 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0
```

Example 31 (unknown):
```unknown
##    1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16 
##  0.3 0.7 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0
```

Example 32 (unknown):
```unknown
# cluster cells by neighborhood compositions
ctx <- kmeans(sqe$aggregatedNeighbors, centers=5)
table(sqe$ctx <- factor(ctx$cluster))
```

Example 33 (r):
```r
# cluster cells by neighborhood compositions
ctx <- kmeans(sqe$aggregatedNeighbors, centers=5)
table(sqe$ctx <- factor(ctx$cluster))
```

Example 34 (r):
```r
# cluster cells by neighborhood compositions
ctx <- kmeans(sqe$aggregatedNeighbors, centers=5)
table(sqe$ctx <- factor(ctx$cluster))
```

Example 35 (unknown):
```unknown
##  
##      1     2     3     4     5 
##  20595 15506 15178 13111 75878
```

Example 36 (unknown):
```unknown
##  
##      1     2     3     4     5 
##  20595 15506 15178 13111 75878
```

Example 37 (unknown):
```unknown
df <- data.frame(spatialCoords(sqe), colData(sqe))
round(100*with(df, prop.table(table(k, ctx), 2)), 2)
```

Example 38 (r):
```r
df <- data.frame(spatialCoords(sqe), colData(sqe))
round(100*with(df, prop.table(table(k, ctx), 2)), 2)
```

Example 39 (r):
```r
df <- data.frame(spatialCoords(sqe), colData(sqe))
round(100*with(df, prop.table(table(k, ctx), 2)), 2)
```

Example 40 (unknown):
```unknown
##      ctx
##  k        1     2     3     4     5
##    1   0.24  0.47  0.08 79.70  0.79
##    2   1.29  2.21  0.74  3.33  3.65
##    3   0.00  6.42  0.00  1.80  2.46
##    4   0.00  6.94  0.00 10.10  3.94
##    5   4.85  0.77  2.95  0.95 12.54
##    6   5.30  0.35  2.81  0.76 14.44
##    7  63.23  0.01 45.75  0.21  1.12
##    8   2.83  1.75  1.57  1.04  9.14
##    9  16.30  0.00 42.75  0.11  0.13
##    10  3.63  0.84  2.04  1.57 17.46
##    11  1.87  0.10  0.99  0.12 22.27
##    12  0.33  0.02  0.20  0.05  5.32
##    13  0.09  0.02  0.07  0.01  0.71
##    14  0.03  0.00  0.01  0.02  4.56
##    15  0.00 80.10  0.00  0.23  0.63
##    16  0.02  0.01  0.05  0.01  0.82
```

Example 41 (unknown):
```unknown
##      ctx
##  k        1     2     3     4     5
##    1   0.24  0.47  0.08 79.70  0.79
##    2   1.29  2.21  0.74  3.33  3.65
##    3   0.00  6.42  0.00  1.80  2.46
##    4   0.00  6.94  0.00 10.10  3.94
##    5   4.85  0.77  2.95  0.95 12.54
##    6   5.30  0.35  2.81  0.76 14.44
##    7  63.23  0.01 45.75  0.21  1.12
##    8   2.83  1.75  1.57  1.04  9.14
##    9  16.30  0.00 42.75  0.11  0.13
##    10  3.63  0.84  2.04  1.57 17.46
##    11  1.87  0.10  0.99  0.12 22.27
##    12  0.33  0.02  0.20  0.05  5.32
##    13  0.09  0.02  0.07  0.01  0.71
##    14  0.03  0.00  0.01  0.02  4.56
##    15  0.00 80.10  0.00  0.23  0.63
##    16  0.02  0.01  0.05  0.01  0.82
```

Example 42 (unknown):
```unknown
pal_k <- unname(pals::trubetskoy(nlevels(df$k)))
pal_c <- c("blue", "cyan", "gold", "magenta", "maroon")
ggplot(df, aes(x_centroid, y_centroid, col=k)) + 
    scale_color_manual(values=pal_k) +
ggplot(df, aes(x_centroid, y_centroid, col=ctx)) + 
    scale_color_manual(values=pal_c) +
plot_layout(nrow=1) &
    geom_point(shape=16, size=0) &
    guides(col=guide_legend(override.aes=list(size=2))) &
    theme_xy & theme(legend.key.size=unit(0.5, "lines"))
```

Example 43 (r):
```r
pal_k <- unname(pals::trubetskoy(nlevels(df$k)))
pal_c <- c("blue", "cyan", "gold", "magenta", "maroon")
ggplot(df, aes(x_centroid, y_centroid, col=k)) + 
    scale_color_manual(values=pal_k) +
ggplot(df, aes(x_centroid, y_centroid, col=ctx)) + 
    scale_color_manual(values=pal_c) +
plot_layout(nrow=1) &
    geom_point(shape=16, size=0) &
    guides(col=guide_legend(override.aes=list(size=2))) &
    theme_xy & theme(legend.key.size=unit(0.5, "lines"))
```

Example 44 (r):
```r
pal_k <- unname(pals::trubetskoy(nlevels(df$k)))
pal_c <- c("blue", "cyan", "gold", "magenta", "maroon")
ggplot(df, aes(x_centroid, y_centroid, col=k)) + 
    scale_color_manual(values=pal_k) +
ggplot(df, aes(x_centroid, y_centroid, col=ctx)) + 
    scale_color_manual(values=pal_c) +
plot_layout(nrow=1) &
    geom_point(shape=16, size=0) &
    guides(col=guide_legend(override.aes=list(size=2))) &
    theme_xy & theme(legend.key.size=unit(0.5, "lines"))
```

Example 45 (unknown):
```unknown
library(hoodscanR)
sqe <- readHoodData(spe, anno_col="k")
nbs <- findNearCells(sqe, k=100)
mtx <- scanHoods(nbs$distance)      
grp <- mergeByGroup(mtx, nbs$cells) 
sqe <- mergeHoodSpe(sqe, grp)
```

Example 46 (r):
```r
library(hoodscanR)
sqe <- readHoodData(spe, anno_col="k")
nbs <- findNearCells(sqe, k=100)
mtx <- scanHoods(nbs$distance)      
grp <- mergeByGroup(mtx, nbs$cells) 
sqe <- mergeHoodSpe(sqe, grp)
```

Example 47 (r):
```r
library(hoodscanR)
sqe <- readHoodData(spe, anno_col="k")
nbs <- findNearCells(sqe, k=100)
mtx <- scanHoods(nbs$distance)      
grp <- mergeByGroup(mtx, nbs$cells) 
sqe <- mergeHoodSpe(sqe, grp)
```

Example 48 (unknown):
```unknown
plotColocal()
```

Example 49 (unknown):
```unknown
library(pheatmap)
cor <- plotColocal(sqe, pm_cols=colnames(grp), return_matrix=TRUE)
pal <- colorRampPalette(rev(hcl.colors(9, "Roma")))(100)
pheatmap(cor, 
    cellwidth=15, cellheight=15, 
    treeheight_row=5, treeheight_col=5,
    col=pal, breaks=seq(-1, 1, length=100))
```

Example 50 (r):
```r
library(pheatmap)
cor <- plotColocal(sqe, pm_cols=colnames(grp), return_matrix=TRUE)
pal <- colorRampPalette(rev(hcl.colors(9, "Roma")))(100)
pheatmap(cor, 
    cellwidth=15, cellheight=15, 
    treeheight_row=5, treeheight_col=5,
    col=pal, breaks=seq(-1, 1, length=100))
```

Example 51 (r):
```r
library(pheatmap)
cor <- plotColocal(sqe, pm_cols=colnames(grp), return_matrix=TRUE)
pal <- colorRampPalette(rev(hcl.colors(9, "Roma")))(100)
pheatmap(cor, 
    cellwidth=15, cellheight=15, 
    treeheight_row=5, treeheight_col=5,
    col=pal, breaks=seq(-1, 1, length=100))
```

Example 52 (unknown):
```unknown
calcMetrics()
```

Example 53 (unknown):
```unknown
sqe <- calcMetrics(sqe, pm_cols=colnames(grp))
```

Example 54 (r):
```r
sqe <- calcMetrics(sqe, pm_cols=colnames(grp))
```

Example 55 (r):
```r
sqe <- calcMetrics(sqe, pm_cols=colnames(grp))
```

Example 56 (unknown):
```unknown
df <- data.frame(colData(sqe), k=spe$k, spatialCoords(spe))
vs <- c("perplexity", "entropy")
fd <- df |>
    mutate(across(all_of(vs), scale)) |>
    pivot_longer(all_of(vs)) |>
    # threshold at 2 SDs for clearer visualization
    mutate(value=case_when(abs(value) > 2 ~ sign(value)*2, TRUE ~ value))
ggplot(fd, aes(x_centroid, y_centroid, col=value)) +
    facet_grid(~name) + geom_point(shape=16, size=0) + 
    theme_xy + theme(legend.key.size=unit(0.5, "lines")) +
    scale_color_gradient2("z-scaled\nvalue", low="cyan", mid="navy", high="magenta")
```

Example 57 (r):
```r
df <- data.frame(colData(sqe), k=spe$k, spatialCoords(spe))
vs <- c("perplexity", "entropy")
fd <- df |>
    mutate(across(all_of(vs), scale)) |>
    pivot_longer(all_of(vs)) |>
    # threshold at 2 SDs for clearer visualization
    mutate(value=case_when(abs(value) > 2 ~ sign(value)*2, TRUE ~ value))
ggplot(fd, aes(x_centroid, y_centroid, col=value)) +
    facet_grid(~name) + geom_point(shape=16, size=0) + 
    theme_xy + theme(legend.key.size=unit(0.5, "lines")) +
    scale_color_gradient2("z-scaled\nvalue", low="cyan", mid="navy", high="magenta")
```

Example 58 (r):
```r
df <- data.frame(colData(sqe), k=spe$k, spatialCoords(spe))
vs <- c("perplexity", "entropy")
fd <- df |>
    mutate(across(all_of(vs), scale)) |>
    pivot_longer(all_of(vs)) |>
    # threshold at 2 SDs for clearer visualization
    mutate(value=case_when(abs(value) > 2 ~ sign(value)*2, TRUE ~ value))
ggplot(fd, aes(x_centroid, y_centroid, col=value)) +
    facet_grid(~name) + geom_point(shape=16, size=0) + 
    theme_xy + theme(legend.key.size=unit(0.5, "lines")) +
    scale_color_gradient2("z-scaled\nvalue", low="cyan", mid="navy", high="magenta")
```

Example 59 (unknown):
```unknown
ggplot(fd, aes(k, value, fill=k)) +
    facet_wrap(~name) + 
    scale_fill_manual(values=pal_k) + 
    geom_boxplot(outlier.stroke=0, key_glyph="point") +
    scale_y_continuous("z-scaled value", limits=c(-2, 2)) +
    guides(fill=guide_legend(override.aes=list(shape=21, size=2))) +
    theme_bw() + theme(
        axis.title.x=element_blank(),
        panel.grid.minor=element_blank(),
        legend.key.size=unit(0.5, "lines"))
```

Example 60 (r):
```r
ggplot(fd, aes(k, value, fill=k)) +
    facet_wrap(~name) + 
    scale_fill_manual(values=pal_k) + 
    geom_boxplot(outlier.stroke=0, key_glyph="point") +
    scale_y_continuous("z-scaled value", limits=c(-2, 2)) +
    guides(fill=guide_legend(override.aes=list(shape=21, size=2))) +
    theme_bw() + theme(
        axis.title.x=element_blank(),
        panel.grid.minor=element_blank(),
        legend.key.size=unit(0.5, "lines"))
```

Example 61 (r):
```r
ggplot(fd, aes(k, value, fill=k)) +
    facet_wrap(~name) + 
    scale_fill_manual(values=pal_k) + 
    geom_boxplot(outlier.stroke=0, key_glyph="point") +
    scale_y_continuous("z-scaled value", limits=c(-2, 2)) +
    guides(fill=guide_legend(override.aes=list(shape=21, size=2))) +
    theme_bw() + theme(
        axis.title.x=element_blank(),
        panel.grid.minor=element_blank(),
        legend.key.size=unit(0.5, "lines"))
```

Example 62 (unknown):
```unknown
SpatialExperiment
```

Example 63 (unknown):
```unknown
library(scider)
library(OSTA.data)
library(SpatialExperimentIO)

pa <- OSTA.data_load("Xenium_HumanBreast1_Janesick")
td <- tempfile()
dir.create(td)
unzip(pa, exdir = td)
spe <- readXeniumSXE(td)
```

Example 64 (r):
```r
library(scider)
library(OSTA.data)
library(SpatialExperimentIO)

pa <- OSTA.data_load("Xenium_HumanBreast1_Janesick")
td <- tempfile()
dir.create(td)
unzip(pa, exdir = td)
spe <- readXeniumSXE(td)
```

Example 65 (r):
```r
library(scider)
library(OSTA.data)
library(SpatialExperimentIO)

pa <- OSTA.data_load("Xenium_HumanBreast1_Janesick")
td <- tempfile()
dir.create(td)
unzip(pa, exdir = td)
spe <- readXeniumSXE(td)
```

Example 66 (unknown):
```unknown
anno <- read.csv(file.path(td, "annotation.csv"))
colData(spe)[['cell_type']] <- anno$Annotation[match(spe$cell_id, anno$Barcode)]

scider::plotSpatial(spe, group = "cell_type", pt.alpha = 1)
```

Example 67 (r):
```r
anno <- read.csv(file.path(td, "annotation.csv"))
colData(spe)[['cell_type']] <- anno$Annotation[match(spe$cell_id, anno$Barcode)]

scider::plotSpatial(spe, group = "cell_type", pt.alpha = 1)
```

Example 68 (r):
```r
anno <- read.csv(file.path(td, "annotation.csv"))
colData(spe)[['cell_type']] <- anno$Annotation[match(spe$cell_id, anno$Barcode)]

scider::plotSpatial(spe, group = "cell_type", pt.alpha = 1)
```

Example 69 (unknown):
```unknown
gridDensity()
```

Example 70 (python):
```python
spe <- gridDensity(spe, grid.length.x = 50, bandwidth = 25)
metadata(spe)$grid_density[1:4, 1:8]
```

Example 71 (r):
```r
spe <- gridDensity(spe, grid.length.x = 50, bandwidth = 25)
metadata(spe)$grid_density[1:4, 1:8]
```

Example 72 (r):
```r
spe <- gridDensity(spe, grid.length.x = 50, bandwidth = 25)
metadata(spe)$grid_density[1:4, 1:8]
```

Example 73 (unknown):
```unknown
##  DataFrame with 4 rows and 8 columns
##       x_grid    y_grid    node_x    node_y        node density_b_cells
##    <numeric> <numeric> <numeric> <numeric> <character>       <numeric>
##  1   2.13252   1.36716         1         1         1-1    -7.00970e-17
##  2  52.13252   1.36716         2         1         2-1    -4.07403e-17
##  3 102.13252   1.36716         3         1         3-1    -6.61382e-17
##  4 152.13252   1.36716         4         1         4-1     2.35977e-16
##    density_cd4_t_cells density_cd8_t_cells
##              <numeric>           <numeric>
##  1        -2.04811e-16        -1.43713e-16
##  2        -3.60811e-16         4.88041e-11
##  3        -3.24988e-16         1.07286e-06
##  4         7.18931e-17         4.32820e-04
```

Example 74 (unknown):
```unknown
##  DataFrame with 4 rows and 8 columns
##       x_grid    y_grid    node_x    node_y        node density_b_cells
##    <numeric> <numeric> <numeric> <numeric> <character>       <numeric>
##  1   2.13252   1.36716         1         1         1-1    -7.00970e-17
##  2  52.13252   1.36716         2         1         2-1    -4.07403e-17
##  3 102.13252   1.36716         3         1         3-1    -6.61382e-17
##  4 152.13252   1.36716         4         1         4-1     2.35977e-16
##    density_cd4_t_cells density_cd8_t_cells
##              <numeric>           <numeric>
##  1        -2.04811e-16        -1.43713e-16
##  2        -3.60811e-16         4.88041e-11
##  3        -3.24988e-16         1.07286e-06
##  4         7.18931e-17         4.32820e-04
```

Example 75 (unknown):
```unknown
plotDensity()
```

Example 76 (unknown):
```unknown
coi <- c("DCIS_1", "DCIS_2", "Invasive_Tumor")
scider::plotDensity(spe, coi = coi, probs = 0.5) +
  ggtitle("Spatial density of tumour cells")
```

Example 77 (r):
```r
coi <- c("DCIS_1", "DCIS_2", "Invasive_Tumor")
scider::plotDensity(spe, coi = coi, probs = 0.5) +
  ggtitle("Spatial density of tumour cells")
```

Example 78 (r):
```r
coi <- c("DCIS_1", "DCIS_2", "Invasive_Tumor")
scider::plotDensity(spe, coi = coi, probs = 0.5) +
  ggtitle("Spatial density of tumour cells")
```

Example 79 (unknown):
```unknown
spe <- findROI(spe, coi = coi, min.density = 1)
scider::plotROI(spe, roi = coi) + 
  ggtitle("Tumour cell-based ROIs")
```

Example 80 (r):
```r
spe <- findROI(spe, coi = coi, min.density = 1)
scider::plotROI(spe, roi = coi) + 
  ggtitle("Tumour cell-based ROIs")
```

Example 81 (r):
```r
spe <- findROI(spe, coi = coi, min.density = 1)
scider::plotROI(spe, roi = coi) + 
  ggtitle("Tumour cell-based ROIs")
```

Example 82 (unknown):
```unknown
spe_cor <- corDensity(spe)
scider::plotCorHeatmap(spe_cor)
```

Example 83 (r):
```r
spe_cor <- corDensity(spe)
scider::plotCorHeatmap(spe_cor)
```

Example 84 (r):
```r
spe_cor <- corDensity(spe)
scider::plotCorHeatmap(spe_cor)
```

Example 85 (unknown):
```unknown
spe <- getContour(spe, coi = coi, bins = 10)
scider::plotContour(spe, coi = coi, line.width = 0.5)
```

Example 86 (r):
```r
spe <- getContour(spe, coi = coi, bins = 10)
scider::plotContour(spe, coi = coi, line.width = 0.5)
```

Example 87 (r):
```r
spe <- getContour(spe, coi = coi, bins = 10)
scider::plotContour(spe, coi = coi, line.width = 0.5)
```

Example 88 (unknown):
```unknown
plotCellCompo()
```

Example 89 (unknown):
```unknown
spe <- allocateCells(spe, contour = coi, to.roi = TRUE)
scider::plotCellCompo(spe, contour = coi, self.included = FALSE)
```

Example 90 (r):
```r
spe <- allocateCells(spe, contour = coi, to.roi = TRUE)
scider::plotCellCompo(spe, contour = coi, self.included = FALSE)
```

Example 91 (r):
```r
spe <- allocateCells(spe, contour = coi, to.roi = TRUE)
scider::plotCellCompo(spe, contour = coi, self.included = FALSE)
```

Example 92 (unknown):
```unknown
scider::plotCellCompo(spe, contour = coi, self.included = FALSE, roi = coi)
```

Example 93 (r):
```r
scider::plotCellCompo(spe, contour = coi, self.included = FALSE, roi = coi)
```

Example 94 (r):
```r
scider::plotCellCompo(spe, contour = coi, self.included = FALSE, roi = coi)
```

Example 95 (unknown):
```unknown
voomLmFit()
```

---

## 15 Workflow: Visium HD – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/seq-workflow-visium-hd.html

**Contents:**
- Table of contents
- 15 Workflow: Visium HD
- 15.1 Introduction
- 15.2 Dependencies
- 15.3 Quality control
- 15.4 Clustering
- 15.5 Deconvolution
  - 15.5.1 Load single-cell reference
  - 15.5.2 Simplify 8 µm annotations
  - 15.5.3 Run RCTD on 16 µm bins
  - 15.5.4 Deconvolution results at different resolutions
- 15.6 Concordance of results
- 15.7 Neighborhood analysis
- 15.8 Conclusion
- 15.9 Cell-level Visium HD analysis
- 15.10 Appendix
  - References

Visium HD is a next-generation spatial transcriptomics technology developed by 10x Genomics, designed to provide single-cell resolution spatial gene expression data across entire tissue sections. Commercially available since 2024, Visium HD advanced the platform’s resolution from 55 µm spots to bins of subcellular resolution (2 µm). In this workflow, we will demonstrate common analysis steps with a Visium HD dataset on colorectal cancer (de Oliveira et al. 2025).

In this demo, we perform deconvolution on 16 µm bins and compare the concordance with results on 8 µm bins, provided by 10x Genomics.

These data come with bin-level annotations from deconvolution estimates by RCTD (Cable et al. 2022), implemented in spacexr. Specifically, two sets of labels are available that correspond to the most and second most frequent of 38 cell types per bin, respectively:

Another resolution of VisiumHD with 16 µm bin can be read in as follow:

Some global filtering based on library size is necessary to remove bins that overlay empty tissue.

We can visualize such bins by zooming into an empty tissue region. On the left-hand side, one region shows a clear gap with low counts. Informed by H&E staining, bins located above tissue gaps should not be interpreted biologically, as the low counts in these bins are likely due to ambient RNA or transcript spillover. Therefore, they should be excluded from downstream analysis.

Based on a discussion with the original author at 10x Genomics, in this dataset, 8 µm bins with a library size below 100 are removed. Since we expect a 4-fold increase in library size across all bins at 16 µm, we can set the filtering threshold to 400.

Clustering results generated by Space Ranger are provided for both resolutions.

We can visualize the given clustering results at 8 µm and 16 µm resolutions. Later, we will compare the clustering result at 16 µm with that from Banksy.

To keep runtimes low, our downstream analysis will be performed on a subset area of 16 µm bins (1/64 of the data coverage area), which we read in here; there are no annotations available for this resolution in the public domain.

Subset the 16 µm object to bins in the black box:

From now on, we are operating on 2416 16 µm bins.

As detailed in Chapter 10, we use SpotSweeper to perform quality control on the subsetted 16 µm data.

We can visualize the local outliers identified by SpotSweeper in space:

Lastly, we subset the Visium HD 16 µm object to bins that passed QC:

First, we identify highly variable genes (HVGs) in the target area:

As detailed in Chapter 26, Banksy (Singhal et al. 2024) utilizes a pair of spatial kernels to capture gene expression variation, followed by dimension reduction and graph-based clustering to identify spatial domains.

Next, we can perform differential gene expresison (DGE) analysis to identify markers for each cluster; c.f. Chapter 28. We also compute the cluster-wise mean expression of selected markers:

The marker genes in each cluster can be visualized with a heatmap:

Or, we can visualize the bin-wise expression of selected markers in space:

We will now perform deconvolution on the 16 µm binned Visium HD data. First, we retrieve matching (Chromium) scRNA-seq data, which includes low- (Level1) and high-resolution (Level2) annotations of cells into 9 respectively 31 clusters. In order to ensure similar transcriptional profile across technologies, we filter the reference population to patient 2 only.

We can visualize the mapping between low- and high-resolution annotations in the single-cell reference data with a contingency table:

Note that "Proliferating Immune II" spans evenly between "B cells" and "Tumor", so we will make it a separate class, "Prolif. Immune" in the low-resolution annotations:

There are some differences in the provided deconvolution labels at 8 µm resolution and the high-resolution single-cell reference labels:

Below, these extra classes in the Visium HD 8 μm bin annotations will be ignored.

We can merge the provided deconvolution annotation "DeconLabel1" (most likely cell type for singlets, most dominant type for doublets) into a lower resolution using the single-cell reference annotations:

According to RCTD, approximately 75% of the 8 µm bins are singlets:

Let us check the top-5 common doublet pairs according to the "doublet_certain" class:

We can see that myeloid are commonly co-localized with tumor and fibroblasts cells; most doublets are homotypic, i.e., they are (mostly) composed of one low-resolution type.

We can perform the same subsetting procedure to 8 µm bins and compare the difference in the number of bins in the zoomed (black box) area.

As expected, the number of 8 µm bins is about 4 times the number of 16 µm bins. We will visualize the same subset for both bin sizes in any downstream analyses.

We also assume there are at most two cell types in a 16 µm bin as in 8 µm, and thus we would expect a smaller proportion of singlets.

Weights inferred by RCTD correspond to proportions of cell types, such that they sum to 1 for a given observation (expect for rejected ones, which sum to 0):

Next, we can spatially visualize the deconvolution proportions estimates:

We may also obtain the majority vote class for 16 µm bins:

We can also check the proportional frequency difference between 8 and 16 µm bins in our region of interest:

Most cell types appear around 3-4 times more in 8 compared to 16 µm bins, which is expected given the difference in bin size.

Let’s visualize deconvolution result for 8 and 16 µm bins in the zoomed area:

We observe clear agreement in deconvolution at both 8 µm and 16 µm resolutions; however, the 8 µm resolution better captures fine structures, such as the string-like shape of endothelial and fibroblast bins extending into the upper left tumor region.

We can visualize the results spatially:

We observe that Banksy delineates tissue borders very well, while deconvolution provides direct biological insight into the underlying clusters. Their concordance can be visualized using a heatmap:

From the above heatmap, cluster 5 and 7 are mostly immune cells; cluster 9 maps to endothelial; cluster 1 and 13 correspond to intestinal epithelial and smooth muscle cells, respectively; fibroblasts map to cluster 10; tumor spans clusters 3, 11 and 12.

Here, we want to quantify the abundance between T cells, B cells, or Myeloid bins to Fibroblast or Tumor bins in 8 µm zoomed region. We use getAbundances() from Statial (Ameen et al. 2024) to calculate, for each bin, the abundance of other cell types within a radius of 200 px; the resulting (bins \(\times\) types) matrix is stored as reducedDim slot "abundances".

Let’s have a look at the abundance and distance results, also including deconvolution results:

Now, we filter to only T cells, B cells and Myeloid bins, and investigate – within their neighborhood – the spatial proximity differences to Fibroblast or Tumor bins in terms of abundance.

In this region, we observe more fibroblast than tumor bins around each of the immune bins. However, note that in this zoomed region, we have nearly 1.4 times more fibroblast bins compared to tumor bins. Thus, we need to scale abundance values by the number of target cell type bins observed in the region.

After correction, we see amplified differences in the relative abundance of fibroblast bins compared to tumor bins around each immune cell type in the zoomed region.

We can also investigate the “cell-cell-marker” relationship based on the minimum distance between two cell types within a given radius. The matrix of minimum distance between all pairwise cell types is stored in the reduced dimension, similar to how the abundance matrix was previously stored.

Here, we aim to determine whether the expression level of the tumor marker changes in proximity to fibroblast. Using FTH1 as an example, we observe a decrease in FTH1 expression in tumor bins as the distance to fibroblast increase. This trend could be visualized using a scatter plot.

The same analysis steps could be applied to the (unfiltered) 16 μm resolution data with the corresponding deconvolution results.

In this workflow, we demonstrated how to perform a standard analysis pipeline on a subset of Visium HD data binned at 16 µm. Most methods and visualization techniques developed for Visium can be applied to Visium HD. However, more sparsity is expected, as each data point (e.g. 2, 8, or 16 µm) has smaller area compared to Visium (55 µm). Each bin cannot be interpreted as a cell, but rather, a segmentation-free approach is applied here. Below are some resources for Visium HD to consider and incorporate into your pipeline:

GitHub repository of bin2cell for H&E segmentation and obtaining cell boundaries.

Analysis pipeline by 10x Genomics (April 2024). The analysis consists of three steps: run StarDist nuclei segmentation in Python, sum gene expression into nuclei based on segmentation mask, and downstream analysis with scanpy and anndata.

Pipeline on cell typing for Visium HD in Python by Sanofi.

As of June, 2025, Visium HD enables direct output of H&E-segmented cell-level data, in addition to the previous binned_outputs at 2, 8, and 16 µm, from SpaceRanger v4. This update simplifies the additional cell segmentation required when using bin2cell or StarDist. However, a comparative study of segmentation methods on Visium HD data has yet to be conducted.

The morphology-driven, nucleus-based segmentation produces polygons representing nuclei and cells across the entire tissue, as illustrated in the schematics provided by 10x Genomics.

Compared to binned analysis, Visium HD with cell-level segmentation is more similar to Xenium data, but with full-transcriptome coverage. Most analytical methods are transferable; however, at single-cell resolution, deconvolving each data point into multiple cell types should be adapted using label transfer or unsupervised clustering to assign single-cell type labels. For example, after clustering, we identified three differentially expressed genes:

For detailed cell-level Visium HD workflow, please refer to the EuroBioC2025 OSTA workshop.

**Examples:**

Example 1 (unknown):
```unknown
library(Banksy)
library(BiocParallel)
library(dplyr)
library(DropletUtils)
library(ggplot2)
library(ggspavis)
library(igraph)
library(magick)
library(OSTA.data)
library(patchwork)
library(pheatmap)
library(scater)
library(scran)
library(scuttle)
library(sf)
library(spacexr)
library(SpatialExperiment)
library(SpotSweeper)
library(Statial)
library(tidyr)
library(VisiumIO)
```

Example 2 (r):
```r
library(Banksy)
library(BiocParallel)
library(dplyr)
library(DropletUtils)
library(ggplot2)
library(ggspavis)
library(igraph)
library(magick)
library(OSTA.data)
library(patchwork)
library(pheatmap)
library(scater)
library(scran)
library(scuttle)
library(sf)
library(spacexr)
library(SpatialExperiment)
library(SpotSweeper)
library(Statial)
library(tidyr)
library(VisiumIO)
```

Example 3 (r):
```r
library(Banksy)
library(BiocParallel)
library(dplyr)
library(DropletUtils)
library(ggplot2)
library(ggspavis)
library(igraph)
library(magick)
library(OSTA.data)
library(patchwork)
library(pheatmap)
library(scater)
library(scran)
library(scuttle)
library(sf)
library(spacexr)
library(SpatialExperiment)
library(SpotSweeper)
library(Statial)
library(tidyr)
library(VisiumIO)
```

Example 4 (python):
```python
# retrieve dataset from OSF repo
id <- "VisiumHD_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
# read 8um bins into 'SpatialExperiment'
vhd8 <- TENxVisiumHD(
    spacerangerOut=td, 
    processing="filtered",
    format="h5", 
    images="lowres", 
    bin_size="008") |>
    import()
# use gene symbols as feature names
gs <- rowData(vhd8)$Symbol
rownames(vhd8) <- make.unique(gs)
vhd8
```

Example 5 (r):
```r
# retrieve dataset from OSF repo
id <- "VisiumHD_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
# read 8um bins into 'SpatialExperiment'
vhd8 <- TENxVisiumHD(
    spacerangerOut=td, 
    processing="filtered",
    format="h5", 
    images="lowres", 
    bin_size="008") |>
    import()
# use gene symbols as feature names
gs <- rowData(vhd8)$Symbol
rownames(vhd8) <- make.unique(gs)
vhd8
```

Example 6 (r):
```r
# retrieve dataset from OSF repo
id <- "VisiumHD_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
# read 8um bins into 'SpatialExperiment'
vhd8 <- TENxVisiumHD(
    spacerangerOut=td, 
    processing="filtered",
    format="h5", 
    images="lowres", 
    bin_size="008") |>
    import()
# use gene symbols as feature names
gs <- rowData(vhd8)$Symbol
rownames(vhd8) <- make.unique(gs)
vhd8
```

Example 7 (python):
```python
##  class: SpatialExperiment 
##  dim: 18085 545913 
##  metadata(2): resources spatialList
##  assays(1): counts
##  rownames(18085): SAMD11 NOC2L ... MT-ND6 MT-CYB
##  rowData names(3): ID Symbol Type
##  colnames(545913): s_008um_00301_00321-1 s_008um_00526_00291-1 ...
##    s_008um_00353_00477-1 s_008um_00595_00611-1
##  colData names(6): barcode in_tissue ... bin_size sample_id
##  reducedDimNames(0):
##  mainExpName: Gene Expression
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 8 (python):
```python
##  class: SpatialExperiment 
##  dim: 18085 545913 
##  metadata(2): resources spatialList
##  assays(1): counts
##  rownames(18085): SAMD11 NOC2L ... MT-ND6 MT-CYB
##  rowData names(3): ID Symbol Type
##  colnames(545913): s_008um_00301_00321-1 s_008um_00526_00291-1 ...
##    s_008um_00353_00477-1 s_008um_00595_00611-1
##  colData names(6): barcode in_tissue ... bin_size sample_id
##  reducedDimNames(0):
##  mainExpName: Gene Expression
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 9 (unknown):
```unknown
# retrieve annotations
gz <- "binned_outputs/square_008um/deconvolution.csv.gz"
df <- read.csv(file.path(td, gz), row.names=2)
head(df <- df[complete.cases(df), -1])
```

Example 10 (r):
```r
# retrieve annotations
gz <- "binned_outputs/square_008um/deconvolution.csv.gz"
df <- read.csv(file.path(td, gz), row.names=2)
head(df <- df[complete.cases(df), -1])
```

Example 11 (r):
```r
# retrieve annotations
gz <- "binned_outputs/square_008um/deconvolution.csv.gz"
df <- read.csv(file.path(td, gz), row.names=2)
head(df <- df[complete.cases(df), -1])
```

Example 12 (javascript):
```javascript
##                               DeconClass   DeconLabel1          DeconLabel2
##  s_008um_00000_00001-1           singlet     Pericytes          Endothelial
##  s_008um_00000_00017-1           singlet Enteric Glial           Enterocyte
##  s_008um_00000_00018-1 doublet_uncertain Enteric Glial             Tumor II
##  s_008um_00000_00019-1           singlet           vSM                 Tuft
##  s_008um_00000_00020-1           singlet           vSM CD8 Cytotoxic T cell
##  s_008um_00000_00023-1            reject Smooth Muscle                  vSM
```

Example 13 (javascript):
```javascript
##                               DeconClass   DeconLabel1          DeconLabel2
##  s_008um_00000_00001-1           singlet     Pericytes          Endothelial
##  s_008um_00000_00017-1           singlet Enteric Glial           Enterocyte
##  s_008um_00000_00018-1 doublet_uncertain Enteric Glial             Tumor II
##  s_008um_00000_00019-1           singlet           vSM                 Tuft
##  s_008um_00000_00020-1           singlet           vSM CD8 Cytotoxic T cell
##  s_008um_00000_00023-1            reject Smooth Muscle                  vSM
```

Example 14 (unknown):
```unknown
# keep only annotated bins
vhd8 <- vhd8[, rownames(df)]
names(df) <- c("DeconClass", "DeconLabel1", "DeconLabel2")
colData(vhd8)[names(df)] <- df
```

Example 15 (r):
```r
# keep only annotated bins
vhd8 <- vhd8[, rownames(df)]
names(df) <- c("DeconClass", "DeconLabel1", "DeconLabel2")
colData(vhd8)[names(df)] <- df
```

Example 16 (r):
```r
# keep only annotated bins
vhd8 <- vhd8[, rownames(df)]
names(df) <- c("DeconClass", "DeconLabel1", "DeconLabel2")
colData(vhd8)[names(df)] <- df
```

Example 17 (unknown):
```unknown
lab <- grep("Label", names(cd <- colData(vhd8)), value=TRUE)
pal <- hcl.colors(length(unique(unlist(cd[lab]))), "Spectral")
lapply(lab, \(.) {
  plotCoords(vhd8, annotate=., point_size=0.2, point_shape = 15) + ggtitle(.)
}) |>
  wrap_plots(nrow=1, guides="collect") &
  scale_color_manual(NULL, values=pal) &
  theme(legend.key.size=unit(0, "lines"))
```

Example 18 (r):
```r
lab <- grep("Label", names(cd <- colData(vhd8)), value=TRUE)
pal <- hcl.colors(length(unique(unlist(cd[lab]))), "Spectral")
lapply(lab, \(.) {
  plotCoords(vhd8, annotate=., point_size=0.2, point_shape = 15) + ggtitle(.)
}) |>
  wrap_plots(nrow=1, guides="collect") &
  scale_color_manual(NULL, values=pal) &
  theme(legend.key.size=unit(0, "lines"))
```

Example 19 (r):
```r
lab <- grep("Label", names(cd <- colData(vhd8)), value=TRUE)
pal <- hcl.colors(length(unique(unlist(cd[lab]))), "Spectral")
lapply(lab, \(.) {
  plotCoords(vhd8, annotate=., point_size=0.2, point_shape = 15) + ggtitle(.)
}) |>
  wrap_plots(nrow=1, guides="collect") &
  scale_color_manual(NULL, values=pal) &
  theme(legend.key.size=unit(0, "lines"))
```

Example 20 (unknown):
```unknown
# read 16um bins into 'SpatialExperiment'
vhd16 <- TENxVisiumHD(
    spacerangerOut=td,
    processing="filtered",
    format="h5",
    images="lowres",
    bin_size="016") |>
    import()
# use symbols as feature names
gs <- rowData(vhd16)$Symbol
rownames(vhd16) <- make.unique(gs)
vhd16
```

Example 21 (r):
```r
# read 16um bins into 'SpatialExperiment'
vhd16 <- TENxVisiumHD(
    spacerangerOut=td,
    processing="filtered",
    format="h5",
    images="lowres",
    bin_size="016") |>
    import()
# use symbols as feature names
gs <- rowData(vhd16)$Symbol
rownames(vhd16) <- make.unique(gs)
vhd16
```

Example 22 (r):
```r
# read 16um bins into 'SpatialExperiment'
vhd16 <- TENxVisiumHD(
    spacerangerOut=td,
    processing="filtered",
    format="h5",
    images="lowres",
    bin_size="016") |>
    import()
# use symbols as feature names
gs <- rowData(vhd16)$Symbol
rownames(vhd16) <- make.unique(gs)
vhd16
```

Example 23 (python):
```python
##  class: SpatialExperiment 
##  dim: 18085 137051 
##  metadata(2): resources spatialList
##  assays(1): counts
##  rownames(18085): SAMD11 NOC2L ... MT-ND6 MT-CYB
##  rowData names(3): ID Symbol Type
##  colnames(137051): s_016um_00052_00082-1 s_016um_00010_00367-1 ...
##    s_016um_00037_00193-1 s_016um_00144_00329-1
##  colData names(6): barcode in_tissue ... bin_size sample_id
##  reducedDimNames(0):
##  mainExpName: Gene Expression
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 24 (python):
```python
##  class: SpatialExperiment 
##  dim: 18085 137051 
##  metadata(2): resources spatialList
##  assays(1): counts
##  rownames(18085): SAMD11 NOC2L ... MT-ND6 MT-CYB
##  rowData names(3): ID Symbol Type
##  colnames(137051): s_016um_00052_00082-1 s_016um_00010_00367-1 ...
##    s_016um_00037_00193-1 s_016um_00144_00329-1
##  colData names(6): barcode in_tissue ... bin_size sample_id
##  reducedDimNames(0):
##  mainExpName: Gene Expression
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 25 (unknown):
```unknown
vhd16$libsize <- colSums(counts(vhd16))
```

Example 26 (r):
```r
vhd16$libsize <- colSums(counts(vhd16))
```

Example 27 (r):
```r
vhd16$libsize <- colSums(counts(vhd16))
```

Example 28 (unknown):
```unknown
p1 <- plotVisium(vhd16, annotate="libsize", point_shape = 22,
           zoom = TRUE, show_axes = TRUE, point_size = 1.3) + 
    xlim(c(422, 442)) + ylim(c(318, 330)) + ggtitle("16 µm - original")

vhd16 <- vhd16[, vhd16$libsize > 400]

p2 <- plotVisium(vhd16, annotate="libsize", point_shape = 22,
           zoom = TRUE, show_axes = TRUE, point_size = 1.3) + 
    xlim(c(422, 442)) + ylim(c(318, 330)) + ggtitle("16 µm - post > 400 UMI QC")

p1 | p2
```

Example 29 (r):
```r
p1 <- plotVisium(vhd16, annotate="libsize", point_shape = 22,
           zoom = TRUE, show_axes = TRUE, point_size = 1.3) + 
    xlim(c(422, 442)) + ylim(c(318, 330)) + ggtitle("16 µm - original")

vhd16 <- vhd16[, vhd16$libsize > 400]

p2 <- plotVisium(vhd16, annotate="libsize", point_shape = 22,
           zoom = TRUE, show_axes = TRUE, point_size = 1.3) + 
    xlim(c(422, 442)) + ylim(c(318, 330)) + ggtitle("16 µm - post > 400 UMI QC")

p1 | p2
```

Example 30 (r):
```r
p1 <- plotVisium(vhd16, annotate="libsize", point_shape = 22,
           zoom = TRUE, show_axes = TRUE, point_size = 1.3) + 
    xlim(c(422, 442)) + ylim(c(318, 330)) + ggtitle("16 µm - original")

vhd16 <- vhd16[, vhd16$libsize > 400]

p2 <- plotVisium(vhd16, annotate="libsize", point_shape = 22,
           zoom = TRUE, show_axes = TRUE, point_size = 1.3) + 
    xlim(c(422, 442)) + ylim(c(318, 330)) + ggtitle("16 µm - post > 400 UMI QC")

p1 | p2
```

Example 31 (unknown):
```unknown
csv <- list.files(td, "clustering.csv.gz", recursive=TRUE, full.names=TRUE)
dfs <- lapply(csv, read.csv, row.names="barcode") 

colData(vhd8)$cluster <- factor(dfs[[1]][colnames(vhd8), "cluster"])
colData(vhd16)$cluster <- factor(dfs[[2]][colnames(vhd16), "cluster"])
```

Example 32 (r):
```r
csv <- list.files(td, "clustering.csv.gz", recursive=TRUE, full.names=TRUE)
dfs <- lapply(csv, read.csv, row.names="barcode") 

colData(vhd8)$cluster <- factor(dfs[[1]][colnames(vhd8), "cluster"])
colData(vhd16)$cluster <- factor(dfs[[2]][colnames(vhd16), "cluster"])
```

Example 33 (r):
```r
csv <- list.files(td, "clustering.csv.gz", recursive=TRUE, full.names=TRUE)
dfs <- lapply(csv, read.csv, row.names="barcode") 

colData(vhd8)$cluster <- factor(dfs[[1]][colnames(vhd8), "cluster"])
colData(vhd16)$cluster <- factor(dfs[[2]][colnames(vhd16), "cluster"])
```

Example 34 (unknown):
```unknown
(plotCoords(vhd8, 
    annotate="cluster", point_size=0.05, point_shape=15,
    pal=unname(pals::kelly())) + ggtitle("8 µm")) |
(plotCoords(vhd16[, !is.na(vhd16$cluster)], 
    annotate="cluster", point_size=0.1, point_shape=15, 
    pal=unname(pals::kelly())) + ggtitle("16 µm"))
```

Example 35 (r):
```r
(plotCoords(vhd8, 
    annotate="cluster", point_size=0.05, point_shape=15,
    pal=unname(pals::kelly())) + ggtitle("8 µm")) |
(plotCoords(vhd16[, !is.na(vhd16$cluster)], 
    annotate="cluster", point_size=0.1, point_shape=15, 
    pal=unname(pals::kelly())) + ggtitle("16 µm"))
```

Example 36 (r):
```r
(plotCoords(vhd8, 
    annotate="cluster", point_size=0.05, point_shape=15,
    pal=unname(pals::kelly())) + ggtitle("8 µm")) |
(plotCoords(vhd16[, !is.na(vhd16$cluster)], 
    annotate="cluster", point_size=0.1, point_shape=15, 
    pal=unname(pals::kelly())) + ggtitle("16 µm"))
```

Example 37 (unknown):
```unknown
.rng <- \(spe) {
    xy <- spatialCoords(spe)*scaleFactors(spe)
    xs <- range(xy[, 1]); ys <- nrow(imgRaster(spe))-range(xy[, 2])
    x1 <- xs[1] + 4*(xs[2]-xs[1])/8; x2 <- xs[2] - 3*(xs[2]-xs[1])/8
    y1 <- ys[1] + 3*(ys[2]-ys[1])/8; y2 <- ys[2] - 4*(ys[2]-ys[1])/8
    list(box=c(x1, x2, y1, y2), cov=c(xs, ys))
}
vhd8r <- .rng(vhd8)
# vhd16r <- .rng(vhd16) 
# use 8um bounding boxes to subset spes at both resolutions; 
# it is similar to 16um's box range 
.box <- \(roi, lty, lwd, col) {
    geom_rect(
        xmin=vhd8r[[roi]][1], xmax=vhd8r[[roi]][2], 
        ymin=vhd8r[[roi]][3], ymax=vhd8r[[roi]][4],
        col=col, fill=NA, linetype=lty, linewidth=lwd)
}
cov <- .box(roi="cov", lty=2, lwd=1/2, col="grey")
box <- .box(roi="box", lty=4, lwd=2/3, col="black")
# plotting
.lim <- \(spe) list(
    xlim(spe[["box"]][c(1, 2)]),
    ylim(spe[["box"]][c(4, 3)]))

plotVisium(vhd8, spots=FALSE, point_shape=22) + cov + box +
    ggtitle("grey: data coverage\n black: zoomed region") + 
plotVisium(vhd8, point_size=0.8, zoom=TRUE, point_shape=22) + .lim(vhd8r) +
    ggtitle("8 µm bins in black box") + 
plotVisium(vhd16, point_size=1.6, zoom=TRUE, point_shape=22) + .lim(vhd8r) +
    ggtitle("16 µm bins in black box") + 
plot_layout(nrow=1, widths=c(1.5, 1, 1)) & facet_null() &
    theme(plot.title=element_text(hjust=0.5, vjust=0.5))
```

Example 38 (r):
```r
.rng <- \(spe) {
    xy <- spatialCoords(spe)*scaleFactors(spe)
    xs <- range(xy[, 1]); ys <- nrow(imgRaster(spe))-range(xy[, 2])
    x1 <- xs[1] + 4*(xs[2]-xs[1])/8; x2 <- xs[2] - 3*(xs[2]-xs[1])/8
    y1 <- ys[1] + 3*(ys[2]-ys[1])/8; y2 <- ys[2] - 4*(ys[2]-ys[1])/8
    list(box=c(x1, x2, y1, y2), cov=c(xs, ys))
}
vhd8r <- .rng(vhd8)
# vhd16r <- .rng(vhd16) 
# use 8um bounding boxes to subset spes at both resolutions; 
# it is similar to 16um's box range 
.box <- \(roi, lty, lwd, col) {
    geom_rect(
        xmin=vhd8r[[roi]][1], xmax=vhd8r[[roi]][2], 
        ymin=vhd8r[[roi]][3], ymax=vhd8r[[roi]][4],
        col=col, fill=NA, linetype=lty, linewidth=lwd)
}
cov <- .box(roi="cov", lty=2, lwd=1/2, col="grey")
box <- .box(roi="box", lty=4, lwd=2/3, col="black")
# plotting
.lim <- \(spe) list(
    xlim(spe[["box"]][c(1, 2)]),
    ylim(spe[["box"]][c(4, 3)]))

plotVisium(vhd8, spots=FALSE, point_shape=22) + cov + box +
    ggtitle("grey: data coverage\n black: zoomed region") + 
plotVisium(vhd8, point_size=0.8, zoom=TRUE, point_shape=22) + .lim(vhd8r) +
    ggtitle("8 µm bins in black box") + 
plotVisium(vhd16, point_size=1.6, zoom=TRUE, point_shape=22) + .lim(vhd8r) +
    ggtitle("16 µm bins in black box") + 
plot_layout(nrow=1, widths=c(1.5, 1, 1)) & facet_null() &
    theme(plot.title=element_text(hjust=0.5, vjust=0.5))
```

Example 39 (r):
```r
.rng <- \(spe) {
    xy <- spatialCoords(spe)*scaleFactors(spe)
    xs <- range(xy[, 1]); ys <- nrow(imgRaster(spe))-range(xy[, 2])
    x1 <- xs[1] + 4*(xs[2]-xs[1])/8; x2 <- xs[2] - 3*(xs[2]-xs[1])/8
    y1 <- ys[1] + 3*(ys[2]-ys[1])/8; y2 <- ys[2] - 4*(ys[2]-ys[1])/8
    list(box=c(x1, x2, y1, y2), cov=c(xs, ys))
}
vhd8r <- .rng(vhd8)
# vhd16r <- .rng(vhd16) 
# use 8um bounding boxes to subset spes at both resolutions; 
# it is similar to 16um's box range 
.box <- \(roi, lty, lwd, col) {
    geom_rect(
        xmin=vhd8r[[roi]][1], xmax=vhd8r[[roi]][2], 
        ymin=vhd8r[[roi]][3], ymax=vhd8r[[roi]][4],
        col=col, fill=NA, linetype=lty, linewidth=lwd)
}
cov <- .box(roi="cov", lty=2, lwd=1/2, col="grey")
box <- .box(roi="box", lty=4, lwd=2/3, col="black")
# plotting
.lim <- \(spe) list(
    xlim(spe[["box"]][c(1, 2)]),
    ylim(spe[["box"]][c(4, 3)]))

plotVisium(vhd8, spots=FALSE, point_shape=22) + cov + box +
    ggtitle("grey: data coverage\n black: zoomed region") + 
plotVisium(vhd8, point_size=0.8, zoom=TRUE, point_shape=22) + .lim(vhd8r) +
    ggtitle("8 µm bins in black box") + 
plotVisium(vhd16, point_size=1.6, zoom=TRUE, point_shape=22) + .lim(vhd8r) +
    ggtitle("16 µm bins in black box") + 
plot_layout(nrow=1, widths=c(1.5, 1, 1)) & facet_null() &
    theme(plot.title=element_text(hjust=0.5, vjust=0.5))
```

Example 40 (javascript):
```javascript
.sub <- function(spe, rng, roi="box") {
    xs <- rng[[roi]][c(1, 2)]
    ys <- nrow(imgRaster(spe)) - rng[[roi]][c(3,4)]
    xy <- spatialCoords(spe)*scaleFactors(spe)
    spe[, xy[, 1] > xs[1] & xy[, 1] < xs[2] & 
          xy[, 2] > ys[1] & xy[, 2] < ys[2] ]
}
.vhd16 <- .sub(spe=vhd16, rng=vhd8r)
dim(.vhd16)
```

Example 41 (r):
```r
.sub <- function(spe, rng, roi="box") {
    xs <- rng[[roi]][c(1, 2)]
    ys <- nrow(imgRaster(spe)) - rng[[roi]][c(3,4)]
    xy <- spatialCoords(spe)*scaleFactors(spe)
    spe[, xy[, 1] > xs[1] & xy[, 1] < xs[2] & 
          xy[, 2] > ys[1] & xy[, 2] < ys[2] ]
}
.vhd16 <- .sub(spe=vhd16, rng=vhd8r)
dim(.vhd16)
```

Example 42 (r):
```r
.sub <- function(spe, rng, roi="box") {
    xs <- rng[[roi]][c(1, 2)]
    ys <- nrow(imgRaster(spe)) - rng[[roi]][c(3,4)]
    xy <- spatialCoords(spe)*scaleFactors(spe)
    spe[, xy[, 1] > xs[1] & xy[, 1] < xs[2] & 
          xy[, 2] > ys[1] & xy[, 2] < ys[2] ]
}
.vhd16 <- .sub(spe=vhd16, rng=vhd8r)
dim(.vhd16)
```

Example 43 (unknown):
```unknown
##  [1] 18085  2416
```

Example 44 (unknown):
```unknown
##  [1] 18085  2416
```

Example 45 (unknown):
```unknown
# calculate per-cell QC metrics
mt <- grepl("^MT-", rownames(.vhd16))
.vhd16 <- addPerCellQCMetrics(.vhd16, subsets=list(mt=mt))
# determine outliers based on 
# - low log-library size
# - few uniquely detected features
# - high mitochondrial count fraction
.vhd16 <- localOutliers(.vhd16, metric="sum", direction="lower", log=TRUE)
.vhd16 <- localOutliers(.vhd16, metric="detected", direction="lower", log=TRUE)
.vhd16 <- localOutliers(.vhd16, metric="subsets_mt_percent", direction="higher", log=TRUE)
.vhd16$discard <- 
    .vhd16$sum_outliers | 
    .vhd16$detected_outliers | 
    .vhd16$subsets_mt_percent_outliers
# tabulate number of bins retained 
# vs. removed by any criterion 
table(.vhd16$discard)
```

Example 46 (r):
```r
# calculate per-cell QC metrics
mt <- grepl("^MT-", rownames(.vhd16))
.vhd16 <- addPerCellQCMetrics(.vhd16, subsets=list(mt=mt))
# determine outliers based on 
# - low log-library size
# - few uniquely detected features
# - high mitochondrial count fraction
.vhd16 <- localOutliers(.vhd16, metric="sum", direction="lower", log=TRUE)
.vhd16 <- localOutliers(.vhd16, metric="detected", direction="lower", log=TRUE)
.vhd16 <- localOutliers(.vhd16, metric="subsets_mt_percent", direction="higher", log=TRUE)
.vhd16$discard <- 
    .vhd16$sum_outliers | 
    .vhd16$detected_outliers | 
    .vhd16$subsets_mt_percent_outliers
# tabulate number of bins retained 
# vs. removed by any criterion 
table(.vhd16$discard)
```

Example 47 (r):
```r
# calculate per-cell QC metrics
mt <- grepl("^MT-", rownames(.vhd16))
.vhd16 <- addPerCellQCMetrics(.vhd16, subsets=list(mt=mt))
# determine outliers based on 
# - low log-library size
# - few uniquely detected features
# - high mitochondrial count fraction
.vhd16 <- localOutliers(.vhd16, metric="sum", direction="lower", log=TRUE)
.vhd16 <- localOutliers(.vhd16, metric="detected", direction="lower", log=TRUE)
.vhd16 <- localOutliers(.vhd16, metric="subsets_mt_percent", direction="higher", log=TRUE)
.vhd16$discard <- 
    .vhd16$sum_outliers | 
    .vhd16$detected_outliers | 
    .vhd16$subsets_mt_percent_outliers
# tabulate number of bins retained 
# vs. removed by any criterion 
table(.vhd16$discard)
```

Example 48 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   2399    17
```

Example 49 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   2399    17
```

Example 50 (unknown):
```unknown
SpotSweeper
```

Example 51 (unknown):
```unknown
plotCoords(.vhd16, point_shape=15, annotate="discard") + ggtitle("discard") +
plotCoords(.vhd16, point_shape=15, annotate="sum_outliers") + ggtitle("low_lib_size") +
plotCoords(.vhd16, point_shape=15, annotate="detected_outliers") + ggtitle("low_n_features") +
plot_layout(nrow=1, guides="collect") & 
    theme(
        plot.title=element_text(hjust=0.5),
        legend.key.size=unit(0, "lines")) &
    guides(col=guide_legend(override.aes=list(size=3))) & 
    scale_color_manual("discard", values=c("lavender", "purple"))
```

Example 52 (r):
```r
plotCoords(.vhd16, point_shape=15, annotate="discard") + ggtitle("discard") +
plotCoords(.vhd16, point_shape=15, annotate="sum_outliers") + ggtitle("low_lib_size") +
plotCoords(.vhd16, point_shape=15, annotate="detected_outliers") + ggtitle("low_n_features") +
plot_layout(nrow=1, guides="collect") & 
    theme(
        plot.title=element_text(hjust=0.5),
        legend.key.size=unit(0, "lines")) &
    guides(col=guide_legend(override.aes=list(size=3))) & 
    scale_color_manual("discard", values=c("lavender", "purple"))
```

Example 53 (r):
```r
plotCoords(.vhd16, point_shape=15, annotate="discard") + ggtitle("discard") +
plotCoords(.vhd16, point_shape=15, annotate="sum_outliers") + ggtitle("low_lib_size") +
plotCoords(.vhd16, point_shape=15, annotate="detected_outliers") + ggtitle("low_n_features") +
plot_layout(nrow=1, guides="collect") & 
    theme(
        plot.title=element_text(hjust=0.5),
        legend.key.size=unit(0, "lines")) &
    guides(col=guide_legend(override.aes=list(size=3))) & 
    scale_color_manual("discard", values=c("lavender", "purple"))
```

Example 54 (unknown):
```unknown
.vhd16 <- .vhd16[, !.vhd16$discard]
dim(.vhd16)
```

Example 55 (r):
```r
.vhd16 <- .vhd16[, !.vhd16$discard]
dim(.vhd16)
```

Example 56 (r):
```r
.vhd16 <- .vhd16[, !.vhd16$discard]
dim(.vhd16)
```

Example 57 (unknown):
```unknown
##  [1] 18085  2399
```

Example 58 (unknown):
```unknown
##  [1] 18085  2399
```

Example 59 (unknown):
```unknown
.vhd16 <- logNormCounts(.vhd16)
dec <- modelGeneVar(.vhd16)
hvg <- getTopHVGs(dec, n=3e3)
```

Example 60 (r):
```r
.vhd16 <- logNormCounts(.vhd16)
dec <- modelGeneVar(.vhd16)
hvg <- getTopHVGs(dec, n=3e3)
```

Example 61 (r):
```r
.vhd16 <- logNormCounts(.vhd16)
dec <- modelGeneVar(.vhd16)
hvg <- getTopHVGs(dec, n=3e3)
```

Example 62 (unknown):
```unknown
# set seed for random number generation
# in order to make results reproducible
set.seed(112358)
# 'Banksy' parameter settings
k <- 8   # consider first order neighbors
l <- 0.2 # use little spatial information
a <- "logcounts"
xy <- c("array_row", "array_col")
# restrict to selected features
tmp <- .vhd16[hvg, ]
# compute spatially aware 'Banksy' PCs
tmp <- computeBanksy(tmp, assay_name=a, coord_names=xy, k_geom=k)
tmp <- runBanksyPCA(tmp, lambda=l, npcs=20)
reducedDim(.vhd16, "PCA") <- reducedDim(tmp)
## run UMAP (for visualization purposes only)
# .vhd16 <- runUMAP(.vhd16, dimred="PCA")
# build cellular shared nearest-neighbor (SNN) graph
g <- buildSNNGraph(.vhd16, use.dimred="PCA", type="jaccard", k=20)
# cluster using Leiden community detection algorithm
k <- cluster_leiden(g, objective_function="modularity", resolution=1.2)
table(.vhd16$Banksy <- factor(k$membership))
```

Example 63 (r):
```r
# set seed for random number generation
# in order to make results reproducible
set.seed(112358)
# 'Banksy' parameter settings
k <- 8   # consider first order neighbors
l <- 0.2 # use little spatial information
a <- "logcounts"
xy <- c("array_row", "array_col")
# restrict to selected features
tmp <- .vhd16[hvg, ]
# compute spatially aware 'Banksy' PCs
tmp <- computeBanksy(tmp, assay_name=a, coord_names=xy, k_geom=k)
tmp <- runBanksyPCA(tmp, lambda=l, npcs=20)
reducedDim(.vhd16, "PCA") <- reducedDim(tmp)
## run UMAP (for visualization purposes only)
# .vhd16 <- runUMAP(.vhd16, dimred="PCA")
# build cellular shared nearest-neighbor (SNN) graph
g <- buildSNNGraph(.vhd16, use.dimred="PCA", type="jaccard", k=20)
# cluster using Leiden community detection algorithm
k <- cluster_leiden(g, objective_function="modularity", resolution=1.2)
table(.vhd16$Banksy <- factor(k$membership))
```

Example 64 (r):
```r
# set seed for random number generation
# in order to make results reproducible
set.seed(112358)
# 'Banksy' parameter settings
k <- 8   # consider first order neighbors
l <- 0.2 # use little spatial information
a <- "logcounts"
xy <- c("array_row", "array_col")
# restrict to selected features
tmp <- .vhd16[hvg, ]
# compute spatially aware 'Banksy' PCs
tmp <- computeBanksy(tmp, assay_name=a, coord_names=xy, k_geom=k)
tmp <- runBanksyPCA(tmp, lambda=l, npcs=20)
reducedDim(.vhd16, "PCA") <- reducedDim(tmp)
## run UMAP (for visualization purposes only)
# .vhd16 <- runUMAP(.vhd16, dimred="PCA")
# build cellular shared nearest-neighbor (SNN) graph
g <- buildSNNGraph(.vhd16, use.dimred="PCA", type="jaccard", k=20)
# cluster using Leiden community detection algorithm
k <- cluster_leiden(g, objective_function="modularity", resolution=1.2)
table(.vhd16$Banksy <- factor(k$membership))
```

Example 65 (unknown):
```unknown
##  
##    1   2   3   4   5   6   7   8   9  10  11  12  13 
##  153 184 317 186 228 181 215 152 178 113 147 163 182
```

Example 66 (unknown):
```unknown
##  
##    1   2   3   4   5   6   7   8   9  10  11  12  13 
##  153 184 317 186 228 181 215 152 178 113 147 163 182
```

Example 67 (unknown):
```unknown
# differential gene expression analysis
mgs <- findMarkers(.vhd16, groups=.vhd16$Banksy, direction="up")
# select for a few markers per cluster
top <- lapply(mgs, \(df) rownames(df)[df$Top <= 2])
top <- unique(unlist(top))
# average expression by clusters
pbs <- aggregateAcrossCells(.vhd16, 
    ids=.vhd16$Banksy, subset.row=top, 
    use.assay.type="logcounts", statistics="mean")
```

Example 68 (r):
```r
# differential gene expression analysis
mgs <- findMarkers(.vhd16, groups=.vhd16$Banksy, direction="up")
# select for a few markers per cluster
top <- lapply(mgs, \(df) rownames(df)[df$Top <= 2])
top <- unique(unlist(top))
# average expression by clusters
pbs <- aggregateAcrossCells(.vhd16, 
    ids=.vhd16$Banksy, subset.row=top, 
    use.assay.type="logcounts", statistics="mean")
```

Example 69 (r):
```r
# differential gene expression analysis
mgs <- findMarkers(.vhd16, groups=.vhd16$Banksy, direction="up")
# select for a few markers per cluster
top <- lapply(mgs, \(df) rownames(df)[df$Top <= 2])
top <- unique(unlist(top))
# average expression by clusters
pbs <- aggregateAcrossCells(.vhd16, 
    ids=.vhd16$Banksy, subset.row=top, 
    use.assay.type="logcounts", statistics="mean")
```

Example 70 (unknown):
```unknown
# visualize averages z-scaled across clusters
pheatmap(
    mat=t(assay(pbs)), scale="column", breaks=seq(-2, 2, length=101), 
    cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
```

Example 71 (r):
```r
# visualize averages z-scaled across clusters
pheatmap(
    mat=t(assay(pbs)), scale="column", breaks=seq(-2, 2, length=101), 
    cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
```

Example 72 (r):
```r
# visualize averages z-scaled across clusters
pheatmap(
    mat=t(assay(pbs)), scale="column", breaks=seq(-2, 2, length=101), 
    cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
```

Example 73 (unknown):
```unknown
gs <- c("MMP2", "PIGR", "IGHG1")
ps <- lapply(gs, \(.) plotCoords(.vhd16, annotate=., point_shape=15, 
                                 point_size=0.8, assay_name="logcounts"))
wrap_plots(ps, nrow=1) & theme(
  legend.key.width=unit(0.5, "lines"),
  legend.key.height=unit(1, "lines")) &
  scale_color_gradientn(colors=rev(hcl.colors(9, "Rocket")))
```

Example 74 (r):
```r
gs <- c("MMP2", "PIGR", "IGHG1")
ps <- lapply(gs, \(.) plotCoords(.vhd16, annotate=., point_shape=15, 
                                 point_size=0.8, assay_name="logcounts"))
wrap_plots(ps, nrow=1) & theme(
  legend.key.width=unit(0.5, "lines"),
  legend.key.height=unit(1, "lines")) &
  scale_color_gradientn(colors=rev(hcl.colors(9, "Rocket")))
```

Example 75 (r):
```r
gs <- c("MMP2", "PIGR", "IGHG1")
ps <- lapply(gs, \(.) plotCoords(.vhd16, annotate=., point_shape=15, 
                                 point_size=0.8, assay_name="logcounts"))
wrap_plots(ps, nrow=1) & theme(
  legend.key.width=unit(0.5, "lines"),
  legend.key.height=unit(1, "lines")) &
  scale_color_gradientn(colors=rev(hcl.colors(9, "Rocket")))
```

Example 76 (python):
```python
# retrieve dataset from OSF repository
id <- "Chromium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
# read into `SingleCellExperiment`
fs <- list.files(td, full.names=TRUE)
h5 <- grep("h5$", fs, value=TRUE)
sce <- read10xCounts(h5, col.names=TRUE)
# add cell metadata
csv <- grep("csv$", fs, value=TRUE)
cd <- read.csv(csv, row.names=1)
colData(sce)[names(cd)] <- cd[colnames(sce), ]
# use gene symbols as feature names
gs <- rowData(sce)$Symbol
rownames(sce) <- make.unique(gs)
# exclude cells deemed to be of low-quality
sce <- sce[, sce$QCFilter == "Keep"]
# subset cells from same patient
sce <- sce[, grepl("P2", sce$Patient)]
sce
```

Example 77 (r):
```r
# retrieve dataset from OSF repository
id <- "Chromium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
# read into `SingleCellExperiment`
fs <- list.files(td, full.names=TRUE)
h5 <- grep("h5$", fs, value=TRUE)
sce <- read10xCounts(h5, col.names=TRUE)
# add cell metadata
csv <- grep("csv$", fs, value=TRUE)
cd <- read.csv(csv, row.names=1)
colData(sce)[names(cd)] <- cd[colnames(sce), ]
# use gene symbols as feature names
gs <- rowData(sce)$Symbol
rownames(sce) <- make.unique(gs)
# exclude cells deemed to be of low-quality
sce <- sce[, sce$QCFilter == "Keep"]
# subset cells from same patient
sce <- sce[, grepl("P2", sce$Patient)]
sce
```

Example 78 (r):
```r
# retrieve dataset from OSF repository
id <- "Chromium_HumanColon_Oliveira"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
# read into `SingleCellExperiment`
fs <- list.files(td, full.names=TRUE)
h5 <- grep("h5$", fs, value=TRUE)
sce <- read10xCounts(h5, col.names=TRUE)
# add cell metadata
csv <- grep("csv$", fs, value=TRUE)
cd <- read.csv(csv, row.names=1)
colData(sce)[names(cd)] <- cd[colnames(sce), ]
# use gene symbols as feature names
gs <- rowData(sce)$Symbol
rownames(sce) <- make.unique(gs)
# exclude cells deemed to be of low-quality
sce <- sce[, sce$QCFilter == "Keep"]
# subset cells from same patient
sce <- sce[, grepl("P2", sce$Patient)]
sce
```

Example 79 (python):
```python
##  class: SingleCellExperiment 
##  dim: 18082 67568 
##  metadata(1): Samples
##  assays(1): counts
##  rownames(18082): SAMD11 NOC2L ... MT-ND6 MT-CYB
##  rowData names(3): ID Symbol Type
##  colnames(67568): AAACAAGCAACAGCTAACTTTAGG-1
##    AAACAAGCAACTGTTCACTTTAGG-1 ... TTTGTGAGTGCGTACCATGTTGAC-24
##    TTTGTGAGTGGAAGCTATGTTGAC-24
##  colData names(7): Sample Barcode ... Level1 Level2
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
```

Example 80 (python):
```python
##  class: SingleCellExperiment 
##  dim: 18082 67568 
##  metadata(1): Samples
##  assays(1): counts
##  rownames(18082): SAMD11 NOC2L ... MT-ND6 MT-CYB
##  rowData names(3): ID Symbol Type
##  colnames(67568): AAACAAGCAACAGCTAACTTTAGG-1
##    AAACAAGCAACTGTTCACTTTAGG-1 ... TTTGTGAGTGCGTACCATGTTGAC-24
##    TTTGTGAGTGGAAGCTATGTTGAC-24
##  colData names(7): Sample Barcode ... Level1 Level2
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
```

Example 81 (unknown):
```unknown
fq <- prop.table(table(sce$Level1, sce$Level2), 2)
pheatmap(fq, cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
```

Example 82 (r):
```r
fq <- prop.table(table(sce$Level1, sce$Level2), 2)
pheatmap(fq, cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
```

Example 83 (r):
```r
fq <- prop.table(table(sce$Level1, sce$Level2), 2)
pheatmap(fq, cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
```

Example 84 (unknown):
```unknown
"Proliferating Immune II"
```

Example 85 (unknown):
```unknown
"Prolif. Immune"
```

Example 86 (unknown):
```unknown
sce$Level1 <- ifelse(grepl("Prolif", sce$Level2), "Prolif. Immune", sce$Level1)
table(sce$Level1) # tabulate low-res. labels
```

Example 87 (r):
```r
sce$Level1 <- ifelse(grepl("Prolif", sce$Level2), "Prolif. Immune", sce$Level1)
table(sce$Level1) # tabulate low-res. labels
```

Example 88 (r):
```r
sce$Level1 <- ifelse(grepl("Prolif", sce$Level2), "Prolif. Immune", sce$Level1)
table(sce$Level1) # tabulate low-res. labels
```

Example 89 (unknown):
```unknown
##  
##                B cells           Endothelial            Fibroblast 
##                   6233                  1969                  7355 
##  Intestinal Epithelial               Myeloid              Neuronal 
##                   5949                  6353                  1216 
##         Prolif. Immune         Smooth Muscle               T cells 
##                    810                 16428                  6658 
##                  Tumor 
##                  14597
```

Example 90 (unknown):
```unknown
##  
##                B cells           Endothelial            Fibroblast 
##                   6233                  1969                  7355 
##  Intestinal Epithelial               Myeloid              Neuronal 
##                   5949                  6353                  1216 
##         Prolif. Immune         Smooth Muscle               T cells 
##                    810                 16428                  6658 
##                  Tumor 
##                  14597
```

Example 91 (unknown):
```unknown
# all single-cell reference labels 
# are present in the Visium HD data
setdiff(sce$Level2, vhd8$DeconLabel1)
```

Example 92 (r):
```r
# all single-cell reference labels 
# are present in the Visium HD data
setdiff(sce$Level2, vhd8$DeconLabel1)
```

Example 93 (r):
```r
# all single-cell reference labels 
# are present in the Visium HD data
setdiff(sce$Level2, vhd8$DeconLabel1)
```

Example 94 (unknown):
```unknown
##  character(0)
```

Example 95 (unknown):
```unknown
##  character(0)
```

Example 96 (unknown):
```unknown
setdiff(sce$Level2, vhd8$DeconLabel2)
```

Example 97 (r):
```r
setdiff(sce$Level2, vhd8$DeconLabel2)
```

Example 98 (r):
```r
setdiff(sce$Level2, vhd8$DeconLabel2)
```

Example 99 (unknown):
```unknown
##  character(0)
```

Example 100 (unknown):
```unknown
##  character(0)
```

Example 101 (unknown):
```unknown
# but not vice versa
setdiff(vhd8$DeconLabel1, sce$Level2)
```

Example 102 (r):
```r
# but not vice versa
setdiff(vhd8$DeconLabel1, sce$Level2)
```

Example 103 (r):
```r
# but not vice versa
setdiff(vhd8$DeconLabel1, sce$Level2)
```

Example 104 (unknown):
```unknown
##  [1] "Proliferating Macrophages" "Proliferating Fibroblast" 
##  [3] "Memory B"                  "Vascular Fibroblast"      
##  [5] "cDC I"                     "NK"                       
##  [7] "Tumor IV"
```

Example 105 (unknown):
```unknown
##  [1] "Proliferating Macrophages" "Proliferating Fibroblast" 
##  [3] "Memory B"                  "Vascular Fibroblast"      
##  [5] "cDC I"                     "NK"                       
##  [7] "Tumor IV"
```

Example 106 (unknown):
```unknown
setdiff(vhd8$DeconLabel2, sce$Level2)
```

Example 107 (r):
```r
setdiff(vhd8$DeconLabel2, sce$Level2)
```

Example 108 (r):
```r
setdiff(vhd8$DeconLabel2, sce$Level2)
```

Example 109 (unknown):
```unknown
##  [1] "Proliferating Fibroblast"  "Memory B"                 
##  [3] "cDC I"                     "Proliferating Macrophages"
##  [5] "Vascular Fibroblast"       "Tumor IV"                 
##  [7] "NK"
```

Example 110 (unknown):
```unknown
##  [1] "Proliferating Fibroblast"  "Memory B"                 
##  [3] "cDC I"                     "Proliferating Macrophages"
##  [5] "Vascular Fibroblast"       "Tumor IV"                 
##  [7] "NK"
```

Example 111 (unknown):
```unknown
"DeconLabel1"
```

Example 112 (unknown):
```unknown
i <- match(vhd8$DeconLabel1, sce$Level2)
j <- match(vhd8$DeconLabel2, sce$Level2)
vhd8$.DeconLabel1 <- sce$Level1[i]
vhd8$.DeconLabel2 <- sce$Level1[j]
vhd8 <- vhd8[, !is.na(vhd8$.DeconLabel1)]
table(vhd8$.DeconLabel1)
```

Example 113 (r):
```r
i <- match(vhd8$DeconLabel1, sce$Level2)
j <- match(vhd8$DeconLabel2, sce$Level2)
vhd8$.DeconLabel1 <- sce$Level1[i]
vhd8$.DeconLabel2 <- sce$Level1[j]
vhd8 <- vhd8[, !is.na(vhd8$.DeconLabel1)]
table(vhd8$.DeconLabel1)
```

Example 114 (r):
```r
i <- match(vhd8$DeconLabel1, sce$Level2)
j <- match(vhd8$DeconLabel2, sce$Level2)
vhd8$.DeconLabel1 <- sce$Level1[i]
vhd8$.DeconLabel2 <- sce$Level1[j]
vhd8 <- vhd8[, !is.na(vhd8$.DeconLabel1)]
table(vhd8$.DeconLabel1)
```

Example 115 (unknown):
```unknown
##  
##                B cells           Endothelial            Fibroblast 
##                  12279                 19978                 75080 
##  Intestinal Epithelial               Myeloid              Neuronal 
##                  40683                 20811                  1200 
##         Prolif. Immune         Smooth Muscle               T cells 
##                   3660                 15913                  6158 
##                  Tumor 
##                 215865
```

Example 116 (unknown):
```unknown
##  
##                B cells           Endothelial            Fibroblast 
##                  12279                 19978                 75080 
##  Intestinal Epithelial               Myeloid              Neuronal 
##                  40683                 20811                  1200 
##         Prolif. Immune         Smooth Muscle               T cells 
##                   3660                 15913                  6158 
##                  Tumor 
##                 215865
```

Example 117 (unknown):
```unknown
round(100*mean(vhd8$DeconClass == "singlet"), 2)
```

Example 118 (r):
```r
round(100*mean(vhd8$DeconClass == "singlet"), 2)
```

Example 119 (r):
```r
round(100*mean(vhd8$DeconClass == "singlet"), 2)
```

Example 120 (unknown):
```unknown
##  [1] 77.39
```

Example 121 (unknown):
```unknown
##  [1] 77.39
```

Example 122 (unknown):
```unknown
"doublet_certain"
```

Example 123 (unknown):
```unknown
dbl <- vhd8$DeconClass == "doublet_certain"
lab <- c(".DeconLabel1", ".DeconLabel2")
df <- data.frame(colData(vhd8)[dbl, lab])
# sort as to ignore order
df <- apply(df, 1, sort)
df <- do.call(rbind, df)
names(df) <- lab
# count unique pairs
ij <- paste(df[, 1], df[, 2], sep=";")
head(sort(table(ij), decreasing=TRUE), 5)
```

Example 124 (r):
```r
dbl <- vhd8$DeconClass == "doublet_certain"
lab <- c(".DeconLabel1", ".DeconLabel2")
df <- data.frame(colData(vhd8)[dbl, lab])
# sort as to ignore order
df <- apply(df, 1, sort)
df <- do.call(rbind, df)
names(df) <- lab
# count unique pairs
ij <- paste(df[, 1], df[, 2], sep=";")
head(sort(table(ij), decreasing=TRUE), 5)
```

Example 125 (r):
```r
dbl <- vhd8$DeconClass == "doublet_certain"
lab <- c(".DeconLabel1", ".DeconLabel2")
df <- data.frame(colData(vhd8)[dbl, lab])
# sort as to ignore order
df <- apply(df, 1, sort)
df <- do.call(rbind, df)
names(df) <- lab
# count unique pairs
ij <- paste(df[, 1], df[, 2], sep=";")
head(sort(table(ij), decreasing=TRUE), 5)
```

Example 126 (unknown):
```unknown
##  ij
##       Myeloid;Tumor B cells;Fibroblast Fibroblast;Myeloid        Tumor;Tumor 
##                3799               3670               3453               2742 
##    Fibroblast;Tumor 
##                2532
```

Example 127 (unknown):
```unknown
##  ij
##       Myeloid;Tumor B cells;Fibroblast Fibroblast;Myeloid        Tumor;Tumor 
##                3799               3670               3453               2742 
##    Fibroblast;Tumor 
##                2532
```

Example 128 (unknown):
```unknown
# subset zoomed (black box) area
.vhd8 <- .sub(spe=vhd8, rng=vhd8r)
# compare number of bins between resolutions
(n <- ncol(.vhd8))
```

Example 129 (r):
```r
# subset zoomed (black box) area
.vhd8 <- .sub(spe=vhd8, rng=vhd8r)
# compare number of bins between resolutions
(n <- ncol(.vhd8))
```

Example 130 (r):
```r
# subset zoomed (black box) area
.vhd8 <- .sub(spe=vhd8, rng=vhd8r)
# compare number of bins between resolutions
(n <- ncol(.vhd8))
```

Example 131 (unknown):
```unknown
##  [1] 8933
```

Example 132 (unknown):
```unknown
##  [1] 8933
```

Example 133 (unknown):
```unknown
(m <- ncol(.vhd16))
```

Example 134 (r):
```r
(m <- ncol(.vhd16))
```

Example 135 (r):
```r
(m <- ncol(.vhd16))
```

Example 136 (unknown):
```unknown
##  [1] 2399
```

Example 137 (unknown):
```unknown
##  [1] 2399
```

Example 138 (unknown):
```unknown
round(n/m, 2)
```

Example 139 (r):
```r
round(n/m, 2)
```

Example 140 (r):
```r
round(n/m, 2)
```

Example 141 (unknown):
```unknown
##  [1] 3.72
```

Example 142 (unknown):
```unknown
##  [1] 3.72
```

Example 143 (unknown):
```unknown
# downsample to at most 4,000 cells per cluster for 'sce'
# (this is done only to keep runtime/memory low)
cs <- split(seq_len(ncol(sce)), sce$Level1)
cs <- lapply(cs, \(.) sample(., min(length(.), 4e3)))
ncol(.sce <- sce[, unlist(cs)])
rctd_data <- createRctd(.vhd16, .sce, cell_type_col="Level1")
(res <- runRctd(rctd_data, max_cores=4, rctd_mode="doublet"))
```

Example 144 (r):
```r
# downsample to at most 4,000 cells per cluster for 'sce'
# (this is done only to keep runtime/memory low)
cs <- split(seq_len(ncol(sce)), sce$Level1)
cs <- lapply(cs, \(.) sample(., min(length(.), 4e3)))
ncol(.sce <- sce[, unlist(cs)])
rctd_data <- createRctd(.vhd16, .sce, cell_type_col="Level1")
(res <- runRctd(rctd_data, max_cores=4, rctd_mode="doublet"))
```

Example 145 (r):
```r
# downsample to at most 4,000 cells per cluster for 'sce'
# (this is done only to keep runtime/memory low)
cs <- split(seq_len(ncol(sce)), sce$Level1)
cs <- lapply(cs, \(.) sample(., min(length(.), 4e3)))
ncol(.sce <- sce[, unlist(cs)])
rctd_data <- createRctd(.vhd16, .sce, cell_type_col="Level1")
(res <- runRctd(rctd_data, max_cores=4, rctd_mode="doublet"))
```

Example 146 (unknown):
```unknown
# counts rejected observations
ws <- assay(res, "weights")
table(colSums(ws) == 0)
```

Example 147 (r):
```r
# counts rejected observations
ws <- assay(res, "weights")
table(colSums(ws) == 0)
```

Example 148 (r):
```r
# counts rejected observations
ws <- assay(res, "weights")
table(colSums(ws) == 0)
```

Example 149 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   2388    11
```

Example 150 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   2388    11
```

Example 151 (python):
```python
# add proportion estimates as metadata
ws <- data.frame(t(as.matrix(ws)))
colData(.vhd16)[names(ws)] <- ws[colnames(.vhd16), ]
```

Example 152 (r):
```r
# add proportion estimates as metadata
ws <- data.frame(t(as.matrix(ws)))
colData(.vhd16)[names(ws)] <- ws[colnames(.vhd16), ]
```

Example 153 (r):
```r
# add proportion estimates as metadata
ws <- data.frame(t(as.matrix(ws)))
colData(.vhd16)[names(ws)] <- ws[colnames(.vhd16), ]
```

Example 154 (unknown):
```unknown
lapply(names(ws), \(.) 
    plotCoords(.vhd16, annotate=., point_size=0.3, point_shape=15)) |>
    wrap_plots(nrow=2, guides="collect") & theme(
    legend.key.width=unit(0.5, "lines"),
    legend.key.height=unit(1, "lines")) &
    scale_color_gradientn(colors=rev(hcl.colors(9, "Rocket")))
```

Example 155 (r):
```r
lapply(names(ws), \(.) 
    plotCoords(.vhd16, annotate=., point_size=0.3, point_shape=15)) |>
    wrap_plots(nrow=2, guides="collect") & theme(
    legend.key.width=unit(0.5, "lines"),
    legend.key.height=unit(1, "lines")) &
    scale_color_gradientn(colors=rev(hcl.colors(9, "Rocket")))
```

Example 156 (r):
```r
lapply(names(ws), \(.) 
    plotCoords(.vhd16, annotate=., point_size=0.3, point_shape=15)) |>
    wrap_plots(nrow=2, guides="collect") & theme(
    legend.key.width=unit(0.5, "lines"),
    legend.key.height=unit(1, "lines")) &
    scale_color_gradientn(colors=rev(hcl.colors(9, "Rocket")))
```

Example 157 (unknown):
```unknown
# derive majority vote labels
ids <- names(ws)[apply(ws, 1, which.max)]
ids <- gsub("\\.([A-z])", " \\1", ids)
idx <- match(colnames(.vhd16), rownames(ws))
table(.vhd16$.DeconLabel1 <- factor(ids[idx]))
```

Example 158 (r):
```r
# derive majority vote labels
ids <- names(ws)[apply(ws, 1, which.max)]
ids <- gsub("\\.([A-z])", " \\1", ids)
idx <- match(colnames(.vhd16), rownames(ws))
table(.vhd16$.DeconLabel1 <- factor(ids[idx]))
```

Example 159 (r):
```r
# derive majority vote labels
ids <- names(ws)[apply(ws, 1, which.max)]
ids <- gsub("\\.([A-z])", " \\1", ids)
idx <- match(colnames(.vhd16), rownames(ws))
table(.vhd16$.DeconLabel1 <- factor(ids[idx]))
```

Example 160 (unknown):
```unknown
##  
##                B cells           Endothelial            Fibroblast 
##                    121                   223                   506 
##  Intestinal Epithelial               Myeloid              Neuronal 
##                    368                   180                     2 
##         Prolif. Immune         Smooth Muscle               T cells 
##                     77                    60                    49 
##                  Tumor 
##                    813
```

Example 161 (unknown):
```unknown
##  
##                B cells           Endothelial            Fibroblast 
##                    121                   223                   506 
##  Intestinal Epithelial               Myeloid              Neuronal 
##                    368                   180                     2 
##         Prolif. Immune         Smooth Muscle               T cells 
##                     77                    60                    49 
##                  Tumor 
##                    813
```

Example 162 (unknown):
```unknown
n8 <- table(.vhd8$.DeconLabel1)
n16 <- table(.vhd16$.DeconLabel1)
df <- data.frame(x=as.numeric(n8/n16))
ggplot(df, aes(x)) + geom_density() + 
    xlab("Cell type frequency ratio") + 
    ggtitle("distribution of cell type frequency\nratio between 8 vs. 16 µm bins") + 
    scale_x_continuous(breaks=seq(0, max(df$x), by=2)) + 
    theme_classic() + theme(plot.title=element_text(hjust=0.5))
```

Example 163 (r):
```r
n8 <- table(.vhd8$.DeconLabel1)
n16 <- table(.vhd16$.DeconLabel1)
df <- data.frame(x=as.numeric(n8/n16))
ggplot(df, aes(x)) + geom_density() + 
    xlab("Cell type frequency ratio") + 
    ggtitle("distribution of cell type frequency\nratio between 8 vs. 16 µm bins") + 
    scale_x_continuous(breaks=seq(0, max(df$x), by=2)) + 
    theme_classic() + theme(plot.title=element_text(hjust=0.5))
```

Example 164 (r):
```r
n8 <- table(.vhd8$.DeconLabel1)
n16 <- table(.vhd16$.DeconLabel1)
df <- data.frame(x=as.numeric(n8/n16))
ggplot(df, aes(x)) + geom_density() + 
    xlab("Cell type frequency ratio") + 
    ggtitle("distribution of cell type frequency\nratio between 8 vs. 16 µm bins") + 
    scale_x_continuous(breaks=seq(0, max(df$x), by=2)) + 
    theme_classic() + theme(plot.title=element_text(hjust=0.5))
```

Example 165 (unknown):
```unknown
plotVisium(.vhd8, 
    annotate=".DeconLabel1", zoom=TRUE, 
    point_size=0.8, point_shape=22) + 
    ggtitle("8 µm") + 
plot_spacer() +
plotVisium(.vhd16, 
    annotate=".DeconLabel1", zoom=TRUE, 
    point_size=1.6, point_shape=22) + 
    ggtitle("16 µm") +
plot_layout(nrow=1, guides="collect", widths=c(1, 0.05, 1)) &
    guides(col=guide_legend(override.aes=list(size=2))) &
    scale_fill_manual(values=unname(pals::trubetskoy())) & 
    facet_null() & theme(
        plot.title=element_text(hjust=0.5),
        legend.key.size=unit(0, "lines"))
```

Example 166 (r):
```r
plotVisium(.vhd8, 
    annotate=".DeconLabel1", zoom=TRUE, 
    point_size=0.8, point_shape=22) + 
    ggtitle("8 µm") + 
plot_spacer() +
plotVisium(.vhd16, 
    annotate=".DeconLabel1", zoom=TRUE, 
    point_size=1.6, point_shape=22) + 
    ggtitle("16 µm") +
plot_layout(nrow=1, guides="collect", widths=c(1, 0.05, 1)) &
    guides(col=guide_legend(override.aes=list(size=2))) &
    scale_fill_manual(values=unname(pals::trubetskoy())) & 
    facet_null() & theme(
        plot.title=element_text(hjust=0.5),
        legend.key.size=unit(0, "lines"))
```

Example 167 (r):
```r
plotVisium(.vhd8, 
    annotate=".DeconLabel1", zoom=TRUE, 
    point_size=0.8, point_shape=22) + 
    ggtitle("8 µm") + 
plot_spacer() +
plotVisium(.vhd16, 
    annotate=".DeconLabel1", zoom=TRUE, 
    point_size=1.6, point_shape=22) + 
    ggtitle("16 µm") +
plot_layout(nrow=1, guides="collect", widths=c(1, 0.05, 1)) &
    guides(col=guide_legend(override.aes=list(size=2))) &
    scale_fill_manual(values=unname(pals::trubetskoy())) & 
    facet_null() & theme(
        plot.title=element_text(hjust=0.5),
        legend.key.size=unit(0, "lines"))
```

Example 168 (unknown):
```unknown
plotVisium(.vhd16, 
    annotate="cluster", zoom=TRUE, 
    point_shape=22, point_size=1.6, 
    pal=unname(pals::kelly())) + 
plot_spacer() +
plotVisium(.vhd16, 
    annotate="Banksy", zoom=TRUE, 
    point_shape=22, point_size=1.6, 
    pal=unname(pals::kelly())) + 
plot_spacer() +
plotVisium(.vhd16, 
    annotate=".DeconLabel1", zoom=TRUE, 
    point_shape=22, point_size=1.6, 
    pal=unname(pals::trubetskoy())) +
plot_layout(nrow=1, widths=c(1, 0.05, 1, 0.05, 1)) & 
    facet_null() & theme(legend.key.size=unit(0, "lines"))
```

Example 169 (r):
```r
plotVisium(.vhd16, 
    annotate="cluster", zoom=TRUE, 
    point_shape=22, point_size=1.6, 
    pal=unname(pals::kelly())) + 
plot_spacer() +
plotVisium(.vhd16, 
    annotate="Banksy", zoom=TRUE, 
    point_shape=22, point_size=1.6, 
    pal=unname(pals::kelly())) + 
plot_spacer() +
plotVisium(.vhd16, 
    annotate=".DeconLabel1", zoom=TRUE, 
    point_shape=22, point_size=1.6, 
    pal=unname(pals::trubetskoy())) +
plot_layout(nrow=1, widths=c(1, 0.05, 1, 0.05, 1)) & 
    facet_null() & theme(legend.key.size=unit(0, "lines"))
```

Example 170 (r):
```r
plotVisium(.vhd16, 
    annotate="cluster", zoom=TRUE, 
    point_shape=22, point_size=1.6, 
    pal=unname(pals::kelly())) + 
plot_spacer() +
plotVisium(.vhd16, 
    annotate="Banksy", zoom=TRUE, 
    point_shape=22, point_size=1.6, 
    pal=unname(pals::kelly())) + 
plot_spacer() +
plotVisium(.vhd16, 
    annotate=".DeconLabel1", zoom=TRUE, 
    point_shape=22, point_size=1.6, 
    pal=unname(pals::trubetskoy())) +
plot_layout(nrow=1, widths=c(1, 0.05, 1, 0.05, 1)) & 
    facet_null() & theme(legend.key.size=unit(0, "lines"))
```

Example 171 (unknown):
```unknown
fq <- prop.table(table(.vhd16$Banksy, .vhd16$.DeconLabel1), 1)
pheatmap(fq, cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
```

Example 172 (r):
```r
fq <- prop.table(table(.vhd16$Banksy, .vhd16$.DeconLabel1), 1)
pheatmap(fq, cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
```

Example 173 (r):
```r
fq <- prop.table(table(.vhd16$Banksy, .vhd16$.DeconLabel1), 1)
pheatmap(fq, cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
```

Example 174 (unknown):
```unknown
getAbundances()
```

Example 175 (unknown):
```unknown
"abundances"
```

Example 176 (unknown):
```unknown
.vhd8 <- .vhd8[, !is.na(.vhd8$.DeconLabel1)]
xy <- data.frame(spatialCoords(.vhd8))
colData(.vhd8)[names(xy)] <- xy
.vhd8 <- getAbundances(.vhd8, 
    spatialCoords=names(xy),
    cellType=".DeconLabel1", 
    imageID="sample_id", 
    r=200, nCores=4)
```

Example 177 (r):
```r
.vhd8 <- .vhd8[, !is.na(.vhd8$.DeconLabel1)]
xy <- data.frame(spatialCoords(.vhd8))
colData(.vhd8)[names(xy)] <- xy
.vhd8 <- getAbundances(.vhd8, 
    spatialCoords=names(xy),
    cellType=".DeconLabel1", 
    imageID="sample_id", 
    r=200, nCores=4)
```

Example 178 (r):
```r
.vhd8 <- .vhd8[, !is.na(.vhd8$.DeconLabel1)]
xy <- data.frame(spatialCoords(.vhd8))
colData(.vhd8)[names(xy)] <- xy
.vhd8 <- getAbundances(.vhd8, 
    spatialCoords=names(xy),
    cellType=".DeconLabel1", 
    imageID="sample_id", 
    r=200, nCores=4)
```

Example 179 (unknown):
```unknown
df <- reducedDim(.vhd8, "abundances")
df$CT <- .vhd8$.DeconLabel1
df[1:5, 1:5]
```

Example 180 (r):
```r
df <- reducedDim(.vhd8, "abundances")
df$CT <- .vhd8$.DeconLabel1
df[1:5, 1:5]
```

Example 181 (r):
```r
df <- reducedDim(.vhd8, "abundances")
df$CT <- .vhd8$.DeconLabel1
df[1:5, 1:5]
```

Example 182 (unknown):
```unknown
##                        Fibroblast T cells B cells Prolif. Immune Myeloid
##  s_008um_00388_00417-1         38       0       3              0       1
##  s_008um_00388_00418-1         43       0       3              1       0
##  s_008um_00388_00419-1         44       0       4              1       1
##  s_008um_00388_00420-1         47       0       8              1       1
##  s_008um_00388_00421-1         50       0      11              1       1
```

Example 183 (unknown):
```unknown
##                        Fibroblast T cells B cells Prolif. Immune Myeloid
##  s_008um_00388_00417-1         38       0       3              0       1
##  s_008um_00388_00418-1         43       0       3              1       0
##  s_008um_00388_00419-1         44       0       4              1       1
##  s_008um_00388_00420-1         47       0       8              1       1
##  s_008um_00388_00421-1         50       0      11              1       1
```

Example 184 (unknown):
```unknown
source <- df$CT %in% c("T cells", "B cells", "Myeloid")
target <- c("Tumor", "Fibroblast", "CT")
fd <- pivot_longer(
    df[source, target], cols=-CT,
    names_to="target", values_to="n")
head(fd)
```

Example 185 (r):
```r
source <- df$CT %in% c("T cells", "B cells", "Myeloid")
target <- c("Tumor", "Fibroblast", "CT")
fd <- pivot_longer(
    df[source, target], cols=-CT,
    names_to="target", values_to="n")
head(fd)
```

Example 186 (r):
```r
source <- df$CT %in% c("T cells", "B cells", "Myeloid")
target <- c("Tumor", "Fibroblast", "CT")
fd <- pivot_longer(
    df[source, target], cols=-CT,
    names_to="target", values_to="n")
head(fd)
```

Example 187 (unknown):
```unknown
##  # A tibble: 6 × 3
##    CT      target         n
##    <chr>   <chr>      <int>
##  1 Myeloid Tumor          0
##  2 Myeloid Fibroblast    43
##  3 B cells Tumor          0
##  4 B cells Fibroblast    50
##  5 B cells Tumor          0
##  6 B cells Fibroblast    50
```

Example 188 (unknown):
```unknown
##  # A tibble: 6 × 3
##    CT      target         n
##    <chr>   <chr>      <int>
##  1 Myeloid Tumor          0
##  2 Myeloid Fibroblast    43
##  3 B cells Tumor          0
##  4 B cells Fibroblast    50
##  5 B cells Tumor          0
##  6 B cells Fibroblast    50
```

Example 189 (unknown):
```unknown
n_tum <- table(.vhd8$.DeconLabel1)["Tumor"]
n_fib <- table(.vhd8$.DeconLabel1)["Fibroblast"]
fd$p <- ifelse(fd$target == "Tumor", fd$n/n_tum, fd$n/n_fib)
ggplot(fd, aes(x=CT, y=n, fill=target)) + 
    labs(y="# cells within 200px") +
ggplot(fd, aes(x=CT, y=p, fill=target)) + 
    labs(y="relative abundance") +
plot_layout(nrow=1, guides="collect") & 
    geom_boxplot(key_glyph="point") & 
    scale_fill_manual(values=c("yellow", "pink")) & 
    guides(fill=guide_legend(override.aes=list(shape=21, size=2))) &
    theme_classic() & theme(
        axis.title.x=element_blank(),
        legend.key.size=unit(0, "lines"))
```

Example 190 (r):
```r
n_tum <- table(.vhd8$.DeconLabel1)["Tumor"]
n_fib <- table(.vhd8$.DeconLabel1)["Fibroblast"]
fd$p <- ifelse(fd$target == "Tumor", fd$n/n_tum, fd$n/n_fib)
ggplot(fd, aes(x=CT, y=n, fill=target)) + 
    labs(y="# cells within 200px") +
ggplot(fd, aes(x=CT, y=p, fill=target)) + 
    labs(y="relative abundance") +
plot_layout(nrow=1, guides="collect") & 
    geom_boxplot(key_glyph="point") & 
    scale_fill_manual(values=c("yellow", "pink")) & 
    guides(fill=guide_legend(override.aes=list(shape=21, size=2))) &
    theme_classic() & theme(
        axis.title.x=element_blank(),
        legend.key.size=unit(0, "lines"))
```

Example 191 (r):
```r
n_tum <- table(.vhd8$.DeconLabel1)["Tumor"]
n_fib <- table(.vhd8$.DeconLabel1)["Fibroblast"]
fd$p <- ifelse(fd$target == "Tumor", fd$n/n_tum, fd$n/n_fib)
ggplot(fd, aes(x=CT, y=n, fill=target)) + 
    labs(y="# cells within 200px") +
ggplot(fd, aes(x=CT, y=p, fill=target)) + 
    labs(y="relative abundance") +
plot_layout(nrow=1, guides="collect") & 
    geom_boxplot(key_glyph="point") & 
    scale_fill_manual(values=c("yellow", "pink")) & 
    guides(fill=guide_legend(override.aes=list(shape=21, size=2))) &
    theme_classic() & theme(
        axis.title.x=element_blank(),
        legend.key.size=unit(0, "lines"))
```

Example 192 (unknown):
```unknown
# NOTE: conversion to SCE is a temporary fix for a 'Statial' bug 
# reported here: https://github.com/SydneyBioX/Statial/issues/16
tmp <- as(.vhd8, "SingleCellExperiment")
tmp <- getDistances(tmp, 
    cellType=".DeconLabel1", imageID="sample_id",
    spatialCoords=names(xy), maxDist=200, nCores=4)
reducedDim(.vhd8, "distances") <- reducedDim(tmp, "distances")
```

Example 193 (r):
```r
# NOTE: conversion to SCE is a temporary fix for a 'Statial' bug 
# reported here: https://github.com/SydneyBioX/Statial/issues/16
tmp <- as(.vhd8, "SingleCellExperiment")
tmp <- getDistances(tmp, 
    cellType=".DeconLabel1", imageID="sample_id",
    spatialCoords=names(xy), maxDist=200, nCores=4)
reducedDim(.vhd8, "distances") <- reducedDim(tmp, "distances")
```

Example 194 (r):
```r
# NOTE: conversion to SCE is a temporary fix for a 'Statial' bug 
# reported here: https://github.com/SydneyBioX/Statial/issues/16
tmp <- as(.vhd8, "SingleCellExperiment")
tmp <- getDistances(tmp, 
    cellType=".DeconLabel1", imageID="sample_id",
    spatialCoords=names(xy), maxDist=200, nCores=4)
reducedDim(.vhd8, "distances") <- reducedDim(tmp, "distances")
```

Example 195 (unknown):
```unknown
p <- plotStateChanges(
    cells=.vhd8, 
    image="sample01", 
    from="Tumor", 
    to="Fibroblast",
    marker="FTH1", 
    cellType=".DeconLabel1", 
    imageID="sample_id",
    spatialCoords=c("array_col", "array_row"))
p$image + facet_null() | p$scatter
```

Example 196 (r):
```r
p <- plotStateChanges(
    cells=.vhd8, 
    image="sample01", 
    from="Tumor", 
    to="Fibroblast",
    marker="FTH1", 
    cellType=".DeconLabel1", 
    imageID="sample_id",
    spatialCoords=c("array_col", "array_row"))
p$image + facet_null() | p$scatter
```

Example 197 (r):
```r
p <- plotStateChanges(
    cells=.vhd8, 
    image="sample01", 
    from="Tumor", 
    to="Fibroblast",
    marker="FTH1", 
    cellType=".DeconLabel1", 
    imageID="sample_id",
    spatialCoords=c("array_col", "array_row"))
p$image + facet_null() | p$scatter
```

Example 198 (unknown):
```unknown
binned_outputs
```

---

## 18 Quality control – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/img-quality-control.html

**Contents:**
- Table of contents
- 18 Quality control
- 18.1 Preamble
  - 18.1.1 Introduction
  - 18.1.2 Dependencies
- 18.2 Importing data
  - 18.2.1 From Xenium
  - 18.2.2 From CosMx
- 18.3 Visualization
- 18.4 General QC metrics
  - 18.4.1 scRNA-seq
  - 18.4.2 IF staining
  - 18.4.3 Morphology
  - 18.4.4 Counts & area
- 18.5 CosMx-specific QC
  - 18.5.1 Fields of view (FOVs)
  - 18.5.2 Border effects
- 18.6 Identifying low-quality cells
  - 18.6.1 Individual metrics
  - 18.6.2 Combined score
- 18.7 Filtering
- 18.8 Conclusion
- 18.9 Appendix
  - 18.9.1 Save data
  - 18.9.2 Resources
  - References

The analyses demonstrated here will use 313-plex Xenium data (10x Genomics) of a human breast cancer biopsy section (Janesick et al. 2023), and 1k-plex CosMx data (Bruker) of a mouse brain section. These datasets can be accessed through Bioconductor’s ExperimentHub packages: STexampleData and OSTA.data.

The CosMx dataset includes additional information, such as fluorescent stains, cell boundaries, field of view placement, etc. that allow us to demonstrate more intricate quality control metrics using the SpaceTroper package.

Throughout this chapter, we will switch between both Xenium (xen object) and CosMx (cos objext) datasets to showcase quality control (QC) metrics that are standard for scRNA-seq data (using scuttle), and ones that are more specific to some imaging-based ST data types (using SpaceTrooper). Lastly, we will save the post-QC Xenium dataset for use in later chapters.

SpatialExperimentIO provides functions to import CosMx (Bruker), Xenium (10x Genomics), and MERSCOPE (Vizgen) datasets into SingleCell/SpatialExperiment objects, starting from the outputs provided by the three providers. 10x Genomics-specific readers are provided by TENxIO, VisiumIO, and XeniumIO; data from most commercial platforms can also be read using SpatialFeatureExperiment function.

See Chapter 5 for details on data importing and representation.

We load the Xenium dataset from STexampleData:

To load the CosMx data into a SpatialExperiment object, we use SpatialExperimentIO’s readCosmxSXE function. To not confuse RNA target counts with counts stemming from either negative probes and system controls, the latter are moved into altExps by default. We also add additional colData and metadata slots that are expected by ggspavis (for visualization) and SpaceTrooper (for analysis); see comments in the following code chunks.

See Chapter 16 for details on the three main types of barcodes: RNA targets, negative probes, and system controls.

Imaging-based ST data relies on imaging a 2D tissue section. Hence, an advantage compared to scRNA-seq is that we can readily visualize a 2D map of the cells and directly plot cell features onto the map. The easiest way to visualize the data is by representing the cells as centroids. This is useful to have a global bird’s-eye-view of the tissue.

Similarly to scRNA-seq, quality control (QC) is an important step to remove low-quality cells and highlights specific biases in the data at the sample, field of view (FOV), or slide area level. Unlike scRNA-seq and sequencing-based ST, however, most imaging-based ST platforms do not measure the transcriptome, nor an “unbiased” sample of it, but rely on the design of gene panels.

Depending on the platform and the application, such gene panels may be pan-tissue or targeting specific tissues or cell types. Moreover, they vary from a few hundreds (e.g., 313 in the first Xenium panel) to several thousands (e.g., the 5k Xenium panel or the 6k and 18k CosMx panels). Hence, unlike in sequencing-based platforms, we may not have enough ribosomal or mitochondrial transcripts to use for computing QC metrics. However, imaging-based platforms provide a set of negative probes that can be used to check for aspecific RNA captures.

Finally, imaging-based platforms include, in addition to transcripts data, morphology information (such as area and eccentricity of segmented cells) and information from antibody stains (such as those targeting cell nuclei or surface; see above).

We start out by computing QC metrics that are standard for scRNA-seq data, using the scuttle package. Here, use.altexps=TRUE allows quantification across alternative features, such as negative probes, in addition to RNA targets, which are contain in the primary object’s assay.

CosMx outputs, for instance, typically include the min/max/mean intensities of a set of immunofluorescence (IF) markers for, e.g., nuclei and cell surface (used for segmentation), as well as additional markers (experiment-dependent). Here, we show the distribution of mean IF intensities across the CosMx sample.

SpaceTrooper’s spatialPerCellQC function can be used to compute a set of metrics that are particular to imaging-based ST data; examples listed below. In addition, the function incorporates an internal call to perCellQCMetrics from the scuttle package, to compute some standard scRNA-seq QC metrics on an altExp; here, we specify using negatives probes.

Note that metrics also include each cell’s distance from horizontal/vertical and nearest FOV borders: dist_border_x/y and dist_border, respectively; we will get back to this in Section 18.5.

Imaging-based ST data relies on imaging a 2D tissue section. Cells thus represent a slice through a 3D system, and we expect a tight relationship between a cell’s counts and its area. When we inspect total counts and cell areas as separate (univariate) distributions, both appear approximately log-normal distributed.

Note that there are many more counts for the CosMx data, mostly because there are 950 features but only 313 for Xenium.

Similarly, we can visualize the distribution of these metrics in the tissue by plotting cell centroids colored by total counts and cell area, respectively.

In a bivariate setting, we observe a positive relationship between counts and area (as expected). However, this dependency is not always linear and may exhibit a bimodal distribution.

In some cases, a peculiar count-area distribution might be indicative of segmentation problems. Undersegmentation (i.e., when groups of cells are merged together) we might observe fewer counts than expected for a given area (e.g., when they are far apart and empty space is being segmented).

Imaging-based ST data from CosMx are acquired through iterative imaging of predefined rectangular regions, so-called fields of view (FOV).

Unlike Xenium and MERSCOPE, standard CosMx pipelines do not stitch FOVs, but rather treat each FOV independently. The colData of the SpatialExperiment object resulting from a CosMx data import will include the FOV of each cell, but it is sometimes tricky to understand (or remember) the relative position of each FOV within the slide.

SpaceTrooper’s plotZoomFovsMap function provides an easy way to map FOVs within the slide, allowing to zoom in on a subset of FOVs, while visualizing the global structure of the tissue.

Assuming FOV placement aims to capture biologically interesting regions – regions of interest (ROIs) – we would expect every FOV to capture a decent number of cells. Issues in image registration or IF staining, however, may affect spot calling and cell segmentation, and can yield FOVs with virtually no cells. We thus advice inspecting the number of cells across FOVs:

It is generally also worth checking that basic QC metrics do not vary across FOVs. Of course, such effects will also be driven by differences in subpopulation composition across FOVs. However, gross differences in detection efficacy, IF staining, spot calling, segmentation, etc. often still manifest in FOV-level shifts in IF stains and/or RNA target, negative probe, system control counts. A simple spot-check is the following type of visualization, but more thorough investigation is advisable ‘in the wild’, especially so in challenging types of tissue:

In our example, DAPI stains, RNA target counts (total), and the number of uniquely detected RNA targets (detected) are fairly constant across FOVs; systematic differences seem to reflect morphological differences across FOVs. Taken together, we cannot deem any FOVs as being obviously problematic here.

Particularly in CosMx, lack of FOV stitching during cell segmentation can result in fractured and possibly duplicated cells. To investigate potential artefacts related to this, we can use the distance to FOV borders calculated previously.

We can roughly estimate cell radii as \(A=\pi r^2\) \(\leftrightarrow r=\sqrt{A/\pi}\), and use this as a threshold on FOV border distances; i.e., we flag a cell when its centroid is closer to any border than the radius of an average circular cell.

Now, let us visualize total RNA counts against distance to FOV borders, setting the above estimate for radius r as a threshold on the latter; we also include rolling means to better highlight global trends:

As expected, we observe a decline in counts near FOV borders, with about 6.6% of cells falling below \(r\) (red line) and 5.1% of cells falling below 50 pixels (dashed line).

These cells exhibit lower total counts and smaller segmented areas, as well as a distorsion in their aspect ratio (thin cells close to the y border and broad cells close to the x boder).

To mitigate potential artefacts in downstream analyses, we may choose to filter out these cells, or otherwise flag them as potentially problematic events to be kept a cautionary eye on.

We can now use the QC metrics calculated above to flag (and potentially remove) low-quality cells.

First, we can consider metrics separately looking for outliers in their distribution. Depending on the metric, we are interested in low-end or high-end outliers (or both). For instance, we may want to exclude too small/large cells as potential artifacts.

SpaceTrooper provides a function to compute outliers of the distribution of any QC metric present in the colData of the object. We can then visualize the distribution and outlier threshold with a histogram.

Note that thresholds could also be obtained using scuttle’s isOutlier function on the corresponding metric(s); see Section 18.7.

In the CosMx data, we identify 332 outliers for total counts and 339 outliers for area.

Finally, we can compute an aggregated quality score, which combines a cell’s transcript density, aspect ratio and (for CosMx) distance from FOV borders. Here, computeQScore() will add a (numeric) quality_score, and computeQScoreFlags will add a (logical) low_qscore slot to the input SPE’s colData; the latter flags low-quality cells.

We can see how the quality score flags several cells close to the tissue borders in the CosMx data and cells in the bottom-center damaged area in the Xenium data.

For the Xenium dataset, we will employ rather stringent filtering criteria to:

For the CosMx dataset, we might filter based on SpaceTroopers quality score, which would exclude about NA% of cells.

In a stringent analysis, we may want to remove low-quality cells, but this has to be done with caution: before excluding any cells, it is recommendable to inspect where these fall in the tissue. We would expect low-quality cells to be distributed randomly, and otherwise to accumulate at the tissue borders or in regions were tissue was, for example, smudged, detached, necrotic etc.

In general, spatially organized clusters of excluded cells might indicate a bias towards exclude specific types of cells (e.g., some immune cells tend to be smaller or might otherwise contain fewer contains due to the panel design). Whenever possible, we advice readers to cross-check visualizations like the following with a corresponding H&E stain of the tissue, considering possible experimental faults as well as their prior knowledge on tissue pathology.

Bruker’s CosMx Analysis Scratch Space provides an exploratory (open-source) resource for CosMx data analysis, which includes an FOV-level QC approach that relies on comparing proximal FOVs in order to identify outliers in terms of RNA detection (see here); and, a theoretical piece on background signal – i.e., non-RNA target binding events (see here).

**Examples:**

Example 1 (unknown):
```unknown
ExperimentHub
```

Example 2 (unknown):
```unknown
SpaceTroper
```

Example 3 (unknown):
```unknown
library(arrow)
library(dplyr)
library(tidyr)
library(scater)
library(ggplot2)
library(ggspavis)
library(patchwork)
library(OSTA.data)
library(SpaceTrooper)
library(STexampleData)
library(SpatialExperiment)
library(SpatialExperimentIO)
```

Example 4 (r):
```r
library(arrow)
library(dplyr)
library(tidyr)
library(scater)
library(ggplot2)
library(ggspavis)
library(patchwork)
library(OSTA.data)
library(SpaceTrooper)
library(STexampleData)
library(SpatialExperiment)
library(SpatialExperimentIO)
```

Example 5 (r):
```r
library(arrow)
library(dplyr)
library(tidyr)
library(scater)
library(ggplot2)
library(ggspavis)
library(patchwork)
library(OSTA.data)
library(SpaceTrooper)
library(STexampleData)
library(SpatialExperiment)
library(SpatialExperimentIO)
```

Example 6 (unknown):
```unknown
SingleCell/SpatialExperiment
```

Example 7 (unknown):
```unknown
(xen <- Janesick_breastCancer_Xenium_rep1())
# required for visuals
xen$in_tissue <- TRUE 
xen$sample_id <- "Xenium"
```

Example 8 (r):
```r
(xen <- Janesick_breastCancer_Xenium_rep1())
# required for visuals
xen$in_tissue <- TRUE 
xen$sample_id <- "Xenium"
```

Example 9 (r):
```r
(xen <- Janesick_breastCancer_Xenium_rep1())
# required for visuals
xen$in_tissue <- TRUE 
xen$sample_id <- "Xenium"
```

Example 10 (python):
```python
##  
##  class: SpatialExperiment 
##  dim: 313 167780 
##  metadata(0):
##  assays(1): counts
##  rownames(313): ABCC11 ACTA2 ... ZEB2 ZNF562
##  rowData names(3): ID Symbol Type
##  colnames(167780): 1 2 ... 167779 167780
##  colData names(8): cell_id transcript_counts ... nucleus_area
##    sample_id
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : x_centroid y_centroid
##  imgData names(0):
```

Example 11 (python):
```python
##  
##  class: SpatialExperiment 
##  dim: 313 167780 
##  metadata(0):
##  assays(1): counts
##  rownames(313): ABCC11 ACTA2 ... ZEB2 ZNF562
##  rowData names(3): ID Symbol Type
##  colnames(167780): 1 2 ... 167779 167780
##  colData names(8): cell_id transcript_counts ... nucleus_area
##    sample_id
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : x_centroid y_centroid
##  imgData names(0):
```

Example 12 (unknown):
```unknown
SpatialExperiment
```

Example 13 (unknown):
```unknown
SpatialExperimentIO
```

Example 14 (unknown):
```unknown
readCosmxSXE
```

Example 15 (python):
```python
# retrieve CosMx dataset from OSF repo
id <- "CosMx1k_MouseBrain2"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
cos <- readCosmxSXE(td)

cos <- updateCosmxSPE(cos, td, sampleName="CosMx")
cos <- readAndAddPolygonsToSPE(cos)
# add metadata for 'ggspavis'
cos$in_tissue <- TRUE

# altExp = negative probes, metadata include:
# transcripts = molecule coordinates (.pq file)
# polygons = segmentation boundaries (.pq file)
# fov_pos = FOV corner coordinates (data.frame)
cos
```

Example 16 (r):
```r
# retrieve CosMx dataset from OSF repo
id <- "CosMx1k_MouseBrain2"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
cos <- readCosmxSXE(td)

cos <- updateCosmxSPE(cos, td, sampleName="CosMx")
cos <- readAndAddPolygonsToSPE(cos)
# add metadata for 'ggspavis'
cos$in_tissue <- TRUE

# altExp = negative probes, metadata include:
# transcripts = molecule coordinates (.pq file)
# polygons = segmentation boundaries (.pq file)
# fov_pos = FOV corner coordinates (data.frame)
cos
```

Example 17 (r):
```r
# retrieve CosMx dataset from OSF repo
id <- "CosMx1k_MouseBrain2"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
cos <- readCosmxSXE(td)

cos <- updateCosmxSPE(cos, td, sampleName="CosMx")
cos <- readAndAddPolygonsToSPE(cos)
# add metadata for 'ggspavis'
cos$in_tissue <- TRUE

# altExp = negative probes, metadata include:
# transcripts = molecule coordinates (.pq file)
# polygons = segmentation boundaries (.pq file)
# fov_pos = FOV corner coordinates (data.frame)
cos
```

Example 18 (python):
```python
##  class: SpatialExperiment 
##  dim: 950 48556 
##  metadata(4): fov_positions fov_dim polygons technology
##  assays(1): counts
##  rownames(950): Chrna4 Slc6a1 ... Cck Aqp4
##  rowData names(0):
##  colnames(48556): f1_c1 f1_c10 ... f99_c98 f99_c99
##  colData names(22): fov cellID ... polygons in_tissue
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(1): NegPrb
##  spatialCoords names(2) : CenterX_global_px CenterY_global_px
##  imgData names(1): sample_id
```

Example 19 (python):
```python
##  class: SpatialExperiment 
##  dim: 950 48556 
##  metadata(4): fov_positions fov_dim polygons technology
##  assays(1): counts
##  rownames(950): Chrna4 Slc6a1 ... Cck Aqp4
##  rowData names(0):
##  colnames(48556): f1_c1 f1_c10 ... f99_c98 f99_c99
##  colData names(22): fov cellID ... polygons in_tissue
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(1): NegPrb
##  spatialCoords names(2) : CenterX_global_px CenterY_global_px
##  imgData names(1): sample_id
```

Example 20 (unknown):
```unknown
# spatial plots for datasets acquired through
# Xenium & CosMx (points = cell centroids)
plotCoords(xen, point_size=0) + ggtitle(xen$sample_id) +
plotCoords(cos, point_size=0) + ggtitle(cos$sample_id)
```

Example 21 (r):
```r
# spatial plots for datasets acquired through
# Xenium & CosMx (points = cell centroids)
plotCoords(xen, point_size=0) + ggtitle(xen$sample_id) +
plotCoords(cos, point_size=0) + ggtitle(cos$sample_id)
```

Example 22 (r):
```r
# spatial plots for datasets acquired through
# Xenium & CosMx (points = cell centroids)
plotCoords(xen, point_size=0) + ggtitle(xen$sample_id) +
plotCoords(cos, point_size=0) + ggtitle(cos$sample_id)
```

Example 23 (unknown):
```unknown
use.altexps=TRUE
```

Example 24 (unknown):
```unknown
# compute standard scRNA-seq QC metrics for the Xenium dataset (e.g.,
# total counts & unique features, for RNA targets & negative probes)
xen <- addPerCellQCMetrics(xen, use.altexps=TRUE)
```

Example 25 (r):
```r
# compute standard scRNA-seq QC metrics for the Xenium dataset (e.g.,
# total counts & unique features, for RNA targets & negative probes)
xen <- addPerCellQCMetrics(xen, use.altexps=TRUE)
```

Example 26 (r):
```r
# compute standard scRNA-seq QC metrics for the Xenium dataset (e.g.,
# total counts & unique features, for RNA targets & negative probes)
xen <- addPerCellQCMetrics(xen, use.altexps=TRUE)
```

Example 27 (unknown):
```unknown
flu <- grepv("^Mean", names(colData(cos)))
lapply(flu, \(.) {
    cos[[.]] <- asinh(cos[[.]]/10)
    plotCoords(cos, annotate=., point_size=0)
}) |>
    wrap_plots(nrow=1) &
    theme(
        legend.position="bottom", 
        legend.key.height=unit(0.4, "lines")) &
    scale_color_gradientn(colors=pals::jet())
```

Example 28 (r):
```r
flu <- grepv("^Mean", names(colData(cos)))
lapply(flu, \(.) {
    cos[[.]] <- asinh(cos[[.]]/10)
    plotCoords(cos, annotate=., point_size=0)
}) |>
    wrap_plots(nrow=1) &
    theme(
        legend.position="bottom", 
        legend.key.height=unit(0.4, "lines")) &
    scale_color_gradientn(colors=pals::jet())
```

Example 29 (r):
```r
flu <- grepv("^Mean", names(colData(cos)))
lapply(flu, \(.) {
    cos[[.]] <- asinh(cos[[.]]/10)
    plotCoords(cos, annotate=., point_size=0)
}) |>
    wrap_plots(nrow=1) &
    theme(
        legend.position="bottom", 
        legend.key.height=unit(0.4, "lines")) &
    scale_color_gradientn(colors=pals::jet())
```

Example 30 (unknown):
```unknown
SpaceTrooper
```

Example 31 (unknown):
```unknown
spatialPerCellQC
```

Example 32 (unknown):
```unknown
perCellQCMetrics
```

Example 33 (unknown):
```unknown
log2AspectRatio
```

Example 34 (unknown):
```unknown
ctrl_total_ratio
```

Example 35 (unknown):
```unknown
dist_border_x/y
```

Example 36 (unknown):
```unknown
dist_border
```

Example 37 (python):
```python
# compute 'SpaceTrooper' QC metrics
cos <- spatialPerCellQC(cos, use_altexps="NegPrb")
# the following cell metadata are newly available:
```

Example 38 (r):
```r
# compute 'SpaceTrooper' QC metrics
cos <- spatialPerCellQC(cos, use_altexps="NegPrb")
# the following cell metadata are newly available:
```

Example 39 (r):
```r
# compute 'SpaceTrooper' QC metrics
cos <- spatialPerCellQC(cos, use_altexps="NegPrb")
# the following cell metadata are newly available:
```

Example 40 (unknown):
```unknown
##   [1] "sum"                     "detected"               
##   [3] "altexps_NegPrb_sum"      "altexps_NegPrb_detected"
##   [5] "altexps_NegPrb_percent"  "total"                  
##   [7] "control_sum"             "control_detected"       
##   [9] "target_sum"              "target_detected"        
##  [11] "CenterX_global_px"       "CenterY_global_px"      
##  [13] "ctrl_total_ratio"        "log2Ctrl_total_ratio"   
##  [15] "CenterX_global_um"       "CenterY_global_um"      
##  [17] "Area_um"                 "dist_border_x"          
##  [19] "dist_border_y"           "dist_border"            
##  [21] "log2AspectRatio"         "CountArea"              
##  [23] "log2CountArea"
```

Example 41 (unknown):
```unknown
##   [1] "sum"                     "detected"               
##   [3] "altexps_NegPrb_sum"      "altexps_NegPrb_detected"
##   [5] "altexps_NegPrb_percent"  "total"                  
##   [7] "control_sum"             "control_detected"       
##   [9] "target_sum"              "target_detected"        
##  [11] "CenterX_global_px"       "CenterY_global_px"      
##  [13] "ctrl_total_ratio"        "log2Ctrl_total_ratio"   
##  [15] "CenterX_global_um"       "CenterY_global_um"      
##  [17] "Area_um"                 "dist_border_x"          
##  [19] "dist_border_y"           "dist_border"            
##  [21] "log2AspectRatio"         "CountArea"              
##  [23] "log2CountArea"
```

Example 42 (unknown):
```unknown
.p <- \(df, xs) {
    fd <- pivot_longer(df, all_of(xs))
    mu <- summarise_at(group_by(fd, name), "value", median)
    ggplot(fd, aes(value)) + facet_grid(~ name) + 
        geom_histogram(bins=50, linewidth=0.1, fill="gray") + 
        geom_vline(data=mu, aes(xintercept=value), col="blue") + 
        geom_text(
            hjust=-0.1, size=3, col="blue", 
            data=mu, aes(value, 0, label=round(value))) + 
        scale_x_continuous(NULL, trans="log10") + ylab("# cells") + 
        theme_minimal() + theme(panel.grid.minor=element_blank())
}
df_cos <- data.frame(colData(cos), spatialCoords(cos))
df_xen <- data.frame(colData(xen), spatialCoords(xen))
p2 <- .p(df_cos, c("Area_um", "total"))
p1 <- .p(df_xen, c("cell_area", "total_counts"))
p1 + ggtitle("CosMx") | p2 + ggtitle("Xenium")
```

Example 43 (r):
```r
.p <- \(df, xs) {
    fd <- pivot_longer(df, all_of(xs))
    mu <- summarise_at(group_by(fd, name), "value", median)
    ggplot(fd, aes(value)) + facet_grid(~ name) + 
        geom_histogram(bins=50, linewidth=0.1, fill="gray") + 
        geom_vline(data=mu, aes(xintercept=value), col="blue") + 
        geom_text(
            hjust=-0.1, size=3, col="blue", 
            data=mu, aes(value, 0, label=round(value))) + 
        scale_x_continuous(NULL, trans="log10") + ylab("# cells") + 
        theme_minimal() + theme(panel.grid.minor=element_blank())
}
df_cos <- data.frame(colData(cos), spatialCoords(cos))
df_xen <- data.frame(colData(xen), spatialCoords(xen))
p2 <- .p(df_cos, c("Area_um", "total"))
p1 <- .p(df_xen, c("cell_area", "total_counts"))
p1 + ggtitle("CosMx") | p2 + ggtitle("Xenium")
```

Example 44 (r):
```r
.p <- \(df, xs) {
    fd <- pivot_longer(df, all_of(xs))
    mu <- summarise_at(group_by(fd, name), "value", median)
    ggplot(fd, aes(value)) + facet_grid(~ name) + 
        geom_histogram(bins=50, linewidth=0.1, fill="gray") + 
        geom_vline(data=mu, aes(xintercept=value), col="blue") + 
        geom_text(
            hjust=-0.1, size=3, col="blue", 
            data=mu, aes(value, 0, label=round(value))) + 
        scale_x_continuous(NULL, trans="log10") + ylab("# cells") + 
        theme_minimal() + theme(panel.grid.minor=element_blank())
}
df_cos <- data.frame(colData(cos), spatialCoords(cos))
df_xen <- data.frame(colData(xen), spatialCoords(xen))
p2 <- .p(df_cos, c("Area_um", "total"))
p1 <- .p(df_xen, c("cell_area", "total_counts"))
p1 + ggtitle("CosMx") | p2 + ggtitle("Xenium")
```

Example 45 (unknown):
```unknown
lapply(c("cell_area", "total_counts"), \(.) {
    # crop very low/high values for clearer visualization
    val <- xen[[.]]
    qs <- quantile(val, c(0.01, 0.99))
    val <- ifelse(val < qs[1], qs[1], ifelse(val > qs[2], qs[2], val))
    xen[[.]] <- val
    plotCoords(xen, annotate=., point_size=0) +
        theme(legend.key.width=unit(0.5, "lines")) +
        scale_color_gradientn(colors=unname(pals::jet()), trans="log10")
}) |> wrap_plots(nrow=1)
```

Example 46 (r):
```r
lapply(c("cell_area", "total_counts"), \(.) {
    # crop very low/high values for clearer visualization
    val <- xen[[.]]
    qs <- quantile(val, c(0.01, 0.99))
    val <- ifelse(val < qs[1], qs[1], ifelse(val > qs[2], qs[2], val))
    xen[[.]] <- val
    plotCoords(xen, annotate=., point_size=0) +
        theme(legend.key.width=unit(0.5, "lines")) +
        scale_color_gradientn(colors=unname(pals::jet()), trans="log10")
}) |> wrap_plots(nrow=1)
```

Example 47 (r):
```r
lapply(c("cell_area", "total_counts"), \(.) {
    # crop very low/high values for clearer visualization
    val <- xen[[.]]
    qs <- quantile(val, c(0.01, 0.99))
    val <- ifelse(val < qs[1], qs[1], ifelse(val > qs[2], qs[2], val))
    xen[[.]] <- val
    plotCoords(xen, annotate=., point_size=0) +
        theme(legend.key.width=unit(0.5, "lines")) +
        scale_color_gradientn(colors=unname(pals::jet()), trans="log10")
}) |> wrap_plots(nrow=1)
```

Example 48 (unknown):
```unknown
.p <- \(df, x, y) {
    ggplot(df, aes(.data[[x]], .data[[y]])) + 
        geom_point(shape=16, size=0, alpha=0.1) + 
        geom_smooth(method="lm", col="blue") +
        scale_x_log10() + scale_y_log10() +
        theme_minimal() + theme(
            aspect.ratio=1, 
            panel.grid.minor=element_blank())
}
.p(df_cos, "Area_um", "total") + ggtitle("CosMx") +
.p(df_xen, "cell_area", "total_counts") + ggtitle("Xenium")
```

Example 49 (r):
```r
.p <- \(df, x, y) {
    ggplot(df, aes(.data[[x]], .data[[y]])) + 
        geom_point(shape=16, size=0, alpha=0.1) + 
        geom_smooth(method="lm", col="blue") +
        scale_x_log10() + scale_y_log10() +
        theme_minimal() + theme(
            aspect.ratio=1, 
            panel.grid.minor=element_blank())
}
.p(df_cos, "Area_um", "total") + ggtitle("CosMx") +
.p(df_xen, "cell_area", "total_counts") + ggtitle("Xenium")
```

Example 50 (r):
```r
.p <- \(df, x, y) {
    ggplot(df, aes(.data[[x]], .data[[y]])) + 
        geom_point(shape=16, size=0, alpha=0.1) + 
        geom_smooth(method="lm", col="blue") +
        scale_x_log10() + scale_y_log10() +
        theme_minimal() + theme(
            aspect.ratio=1, 
            panel.grid.minor=element_blank())
}
.p(df_cos, "Area_um", "total") + ggtitle("CosMx") +
.p(df_xen, "cell_area", "total_counts") + ggtitle("Xenium")
```

Example 51 (unknown):
```unknown
log2CountArea
```

Example 52 (unknown):
```unknown
SpatialExperiment
```

Example 53 (unknown):
```unknown
SpaceTrooper
```

Example 54 (unknown):
```unknown
plotZoomFovsMap
```

Example 55 (unknown):
```unknown
plotZoomFovsMap(cos, 
    mapPointCol="green",
    colourBy="Mean.DAPI",
    fovs=c(98:100, 113:115, 122:124))
```

Example 56 (r):
```r
plotZoomFovsMap(cos, 
    mapPointCol="green",
    colourBy="Mean.DAPI",
    fovs=c(98:100, 113:115, 122:124))
```

Example 57 (r):
```r
plotZoomFovsMap(cos, 
    mapPointCol="green",
    colourBy="Mean.DAPI",
    fovs=c(98:100, 113:115, 122:124))
```

Example 58 (unknown):
```unknown
ns <- as.data.frame(
    table(fov=cos$fov), 
    responseName="n_cells")
ggplot(ns, aes(fov, n_cells)) + 
    scale_x_discrete(breaks=c(1, seq(5, max(cos$fov), 5))) +
    scale_y_continuous(limits=c(0, 1e3), n.breaks=4) +
    labs(x="field of view (FOV)", y="# cells") +
    geom_col(fill="grey", alpha=2/3) +
    coord_cartesian(expand=FALSE) +
    theme_bw()
```

Example 59 (r):
```r
ns <- as.data.frame(
    table(fov=cos$fov), 
    responseName="n_cells")
ggplot(ns, aes(fov, n_cells)) + 
    scale_x_discrete(breaks=c(1, seq(5, max(cos$fov), 5))) +
    scale_y_continuous(limits=c(0, 1e3), n.breaks=4) +
    labs(x="field of view (FOV)", y="# cells") +
    geom_col(fill="grey", alpha=2/3) +
    coord_cartesian(expand=FALSE) +
    theme_bw()
```

Example 60 (r):
```r
ns <- as.data.frame(
    table(fov=cos$fov), 
    responseName="n_cells")
ggplot(ns, aes(fov, n_cells)) + 
    scale_x_discrete(breaks=c(1, seq(5, max(cos$fov), 5))) +
    scale_y_continuous(limits=c(0, 1e3), n.breaks=4) +
    labs(x="field of view (FOV)", y="# cells") +
    geom_col(fill="grey", alpha=2/3) +
    coord_cartesian(expand=FALSE) +
    theme_bw()
```

Example 61 (unknown):
```unknown
df <- data.frame(colData(cos))
ys <- c("detected", "total", "Area_um", "log2CountArea")
ys <- c(grepv("Mean", names(df)), ys)
fd <- pivot_longer(df, ys) |>
    mutate(value=case_when(
        grepl("Mean", name) ~ asinh(value),
        grepl("total", name) ~ log10(value),
        grepl("^Area", name) ~ log10(value),
        TRUE ~ value), fov=factor(fov))
ggplot(fd, aes(fov, value, fill=fov)) + 
    facet_wrap(~name, nrow=3, scales="free_y") +
    geom_boxplot(linewidth=0.2, outlier.size=0.2) +
    scale_x_discrete(breaks=c(1, seq(10, max(cos$fov), 10))) +
    theme_minimal() + theme(legend.position="none") +
    labs(x="field of view (FOV)", y=NULL)
```

Example 62 (r):
```r
df <- data.frame(colData(cos))
ys <- c("detected", "total", "Area_um", "log2CountArea")
ys <- c(grepv("Mean", names(df)), ys)
fd <- pivot_longer(df, ys) |>
    mutate(value=case_when(
        grepl("Mean", name) ~ asinh(value),
        grepl("total", name) ~ log10(value),
        grepl("^Area", name) ~ log10(value),
        TRUE ~ value), fov=factor(fov))
ggplot(fd, aes(fov, value, fill=fov)) + 
    facet_wrap(~name, nrow=3, scales="free_y") +
    geom_boxplot(linewidth=0.2, outlier.size=0.2) +
    scale_x_discrete(breaks=c(1, seq(10, max(cos$fov), 10))) +
    theme_minimal() + theme(legend.position="none") +
    labs(x="field of view (FOV)", y=NULL)
```

Example 63 (r):
```r
df <- data.frame(colData(cos))
ys <- c("detected", "total", "Area_um", "log2CountArea")
ys <- c(grepv("Mean", names(df)), ys)
fd <- pivot_longer(df, ys) |>
    mutate(value=case_when(
        grepl("Mean", name) ~ asinh(value),
        grepl("total", name) ~ log10(value),
        grepl("^Area", name) ~ log10(value),
        TRUE ~ value), fov=factor(fov))
ggplot(fd, aes(fov, value, fill=fov)) + 
    facet_wrap(~name, nrow=3, scales="free_y") +
    geom_boxplot(linewidth=0.2, outlier.size=0.2) +
    scale_x_discrete(breaks=c(1, seq(10, max(cos$fov), 10))) +
    theme_minimal() + theme(legend.position="none") +
    labs(x="field of view (FOV)", y=NULL)
```

Example 64 (unknown):
```unknown
(r <- sqrt(mean(cos$Area)/pi))
```

Example 65 (r):
```r
(r <- sqrt(mean(cos$Area)/pi))
```

Example 66 (r):
```r
(r <- sqrt(mean(cos$Area)/pi))
```

Example 67 (unknown):
```unknown
##  [1] 60.55499
```

Example 68 (unknown):
```unknown
##  [1] 60.55499
```

Example 69 (unknown):
```unknown
df <- data.frame(colData(cos))
.p <- \(df, x, y) {
    ggplot(df, aes(.data[[x]], .data[[y]])) +
        geom_point(color="grey", size=0) +
        geom_smooth() + theme_minimal() +
        geom_vline(xintercept=r, col="red") +
        geom_vline(xintercept=50, linetype=2)
}
p1 <- .p(df, "dist_border", "total") + xlim(0, 500) + ylim(0, 2000)
p2 <- .p(df, "dist_border", "Area_um") + xlim(0, 500) + ylim(0, 200)
p3 <- .p(df, "dist_border_x", "log2AspectRatio") + xlim(0, 500)
p4 <- .p(df, "dist_border_y", "log2AspectRatio") + xlim(0, 500)
(p1 + p2) / (p3 + p4)
```

Example 70 (r):
```r
df <- data.frame(colData(cos))
.p <- \(df, x, y) {
    ggplot(df, aes(.data[[x]], .data[[y]])) +
        geom_point(color="grey", size=0) +
        geom_smooth() + theme_minimal() +
        geom_vline(xintercept=r, col="red") +
        geom_vline(xintercept=50, linetype=2)
}
p1 <- .p(df, "dist_border", "total") + xlim(0, 500) + ylim(0, 2000)
p2 <- .p(df, "dist_border", "Area_um") + xlim(0, 500) + ylim(0, 200)
p3 <- .p(df, "dist_border_x", "log2AspectRatio") + xlim(0, 500)
p4 <- .p(df, "dist_border_y", "log2AspectRatio") + xlim(0, 500)
(p1 + p2) / (p3 + p4)
```

Example 71 (r):
```r
df <- data.frame(colData(cos))
.p <- \(df, x, y) {
    ggplot(df, aes(.data[[x]], .data[[y]])) +
        geom_point(color="grey", size=0) +
        geom_smooth() + theme_minimal() +
        geom_vline(xintercept=r, col="red") +
        geom_vline(xintercept=50, linetype=2)
}
p1 <- .p(df, "dist_border", "total") + xlim(0, 500) + ylim(0, 2000)
p2 <- .p(df, "dist_border", "Area_um") + xlim(0, 500) + ylim(0, 200)
p3 <- .p(df, "dist_border_x", "log2AspectRatio") + xlim(0, 500)
p4 <- .p(df, "dist_border_y", "log2AspectRatio") + xlim(0, 500)
(p1 + p2) / (p3 + p4)
```

Example 72 (unknown):
```unknown
# highlight border cells across 
# the tissue (using cell centroids)
cos$ex <- df$dist_border < r
plotCentroids(cos, colourBy="ex", sampleId=NULL) +
    scale_color_manual(values=c("lavender", "blue")) +
    guides(col=guide_legend(override.aes=list(size=2))) +
    theme_void() + theme(legend.key.size=unit(0, "pt")) +
    scale_y_reverse() # needed to align with 'ggspavis'
# zoom in on subset of FOVs
# visualizing cell boundaries
fs <- c(98:100, 113:115, 122:124)
plotPolygons(
    cos[, cos$fov %in% fs], 
    colourBy="ex", sampleId=NULL,
    borderCol="black", palette=c("lavender", "blue")) +
    theme(legend.position="none") + scale_y_reverse()
```

Example 73 (r):
```r
# highlight border cells across 
# the tissue (using cell centroids)
cos$ex <- df$dist_border < r
plotCentroids(cos, colourBy="ex", sampleId=NULL) +
    scale_color_manual(values=c("lavender", "blue")) +
    guides(col=guide_legend(override.aes=list(size=2))) +
    theme_void() + theme(legend.key.size=unit(0, "pt")) +
    scale_y_reverse() # needed to align with 'ggspavis'
# zoom in on subset of FOVs
# visualizing cell boundaries
fs <- c(98:100, 113:115, 122:124)
plotPolygons(
    cos[, cos$fov %in% fs], 
    colourBy="ex", sampleId=NULL,
    borderCol="black", palette=c("lavender", "blue")) +
    theme(legend.position="none") + scale_y_reverse()
```

Example 74 (r):
```r
# highlight border cells across 
# the tissue (using cell centroids)
cos$ex <- df$dist_border < r
plotCentroids(cos, colourBy="ex", sampleId=NULL) +
    scale_color_manual(values=c("lavender", "blue")) +
    guides(col=guide_legend(override.aes=list(size=2))) +
    theme_void() + theme(legend.key.size=unit(0, "pt")) +
    scale_y_reverse() # needed to align with 'ggspavis'
# zoom in on subset of FOVs
# visualizing cell boundaries
fs <- c(98:100, 113:115, 122:124)
plotPolygons(
    cos[, cos$fov %in% fs], 
    colourBy="ex", sampleId=NULL,
    borderCol="black", palette=c("lavender", "blue")) +
    theme(legend.position="none") + scale_y_reverse()
```

Example 75 (unknown):
```unknown
cos <- computeSpatialOutlier(cos, computeBy="total", method="mc")
cos <- computeSpatialOutlier(cos, computeBy="Area_um", method="mc")
plotMetricHist(cos, metric="total", useFences="total_outlier_mc") +
plotMetricHist(cos, metric="Area_um", useFences="Area_um_outlier_mc")
```

Example 76 (r):
```r
cos <- computeSpatialOutlier(cos, computeBy="total", method="mc")
cos <- computeSpatialOutlier(cos, computeBy="Area_um", method="mc")
plotMetricHist(cos, metric="total", useFences="total_outlier_mc") +
plotMetricHist(cos, metric="Area_um", useFences="Area_um_outlier_mc")
```

Example 77 (r):
```r
cos <- computeSpatialOutlier(cos, computeBy="total", method="mc")
cos <- computeSpatialOutlier(cos, computeBy="Area_um", method="mc")
plotMetricHist(cos, metric="total", useFences="total_outlier_mc") +
plotMetricHist(cos, metric="Area_um", useFences="Area_um_outlier_mc")
```

Example 78 (unknown):
```unknown
computeQScore()
```

Example 79 (unknown):
```unknown
quality_score
```

Example 80 (unknown):
```unknown
computeQScoreFlags
```

Example 81 (python):
```python
# compute quality scores & flag cell's that
# fall below specified percentile threshold
cos <- computeQCScore(cos)
cos <- computeQCScoreFlags(cos, 
    qsThreshold=0.5)

# the following slots have now been 
# added to the object's cell metadata
nms <- names(colData(cos))
sco <- grepv("score$", nms)
head(colData(cos)[sco])
```

Example 82 (r):
```r
# compute quality scores & flag cell's that
# fall below specified percentile threshold
cos <- computeQCScore(cos)
cos <- computeQCScoreFlags(cos, 
    qsThreshold=0.5)

# the following slots have now been 
# added to the object's cell metadata
nms <- names(colData(cos))
sco <- grepv("score$", nms)
head(colData(cos)[sco])
```

Example 83 (r):
```r
# compute quality scores & flag cell's that
# fall below specified percentile threshold
cos <- computeQCScore(cos)
cos <- computeQCScoreFlags(cos, 
    qsThreshold=0.5)

# the following slots have now been 
# added to the object's cell metadata
nms <- names(colData(cos))
sco <- grepv("score$", nms)
head(colData(cos)[sco])
```

Example 84 (unknown):
```unknown
##  DataFrame with 6 rows and 2 columns
##          QC_score low_qcscore
##         <numeric>   <logical>
##  f1_c1  0.0999414        TRUE
##  f1_c10 0.9318432       FALSE
##  f1_c11 0.7157997       FALSE
##  f1_c12 0.7869650       FALSE
##  f1_c13 0.8641011       FALSE
##  f1_c14 0.4615097        TRUE
```

Example 85 (unknown):
```unknown
##  DataFrame with 6 rows and 2 columns
##          QC_score low_qcscore
##         <numeric>   <logical>
##  f1_c1  0.0999414        TRUE
##  f1_c10 0.9318432       FALSE
##  f1_c11 0.7157997       FALSE
##  f1_c12 0.7869650       FALSE
##  f1_c13 0.8641011       FALSE
##  f1_c14 0.4615097        TRUE
```

Example 86 (unknown):
```unknown
# visualize quality scores & highlight flagged cells
thm <- list(
    theme_void(), ggtitle(""), 
    coord_equal(), scale_y_reverse())
plotCentroids(cos, colourBy="QC_score") + thm +
plotCentroids(cos, colourBy="low_qcscore") + thm +
    guides(col=guide_legend(override.aes=list(size=2))) +
    scale_color_manual(values=c("lavender", "blue")) +
    theme(legend.key.size=unit(0, "pt"))
```

Example 87 (r):
```r
# visualize quality scores & highlight flagged cells
thm <- list(
    theme_void(), ggtitle(""), 
    coord_equal(), scale_y_reverse())
plotCentroids(cos, colourBy="QC_score") + thm +
plotCentroids(cos, colourBy="low_qcscore") + thm +
    guides(col=guide_legend(override.aes=list(size=2))) +
    scale_color_manual(values=c("lavender", "blue")) +
    theme(legend.key.size=unit(0, "pt"))
```

Example 88 (r):
```r
# visualize quality scores & highlight flagged cells
thm <- list(
    theme_void(), ggtitle(""), 
    coord_equal(), scale_y_reverse())
plotCentroids(cos, colourBy="QC_score") + thm +
plotCentroids(cos, colourBy="low_qcscore") + thm +
    guides(col=guide_legend(override.aes=list(size=2))) +
    scale_color_manual(values=c("lavender", "blue")) +
    theme(legend.key.size=unit(0, "pt"))
```

Example 89 (python):
```python
# estimate threshold on counts per area
# (3 MADs from the median, using log2 scale)
nc <- xen$total_counts / xen$cell_area
ol <- isOutlier(nc, log=TRUE, type="lower", nmads=3)
(th <- attr(ol, "threshold")[1])
```

Example 90 (r):
```r
# estimate threshold on counts per area
# (3 MADs from the median, using log2 scale)
nc <- xen$total_counts / xen$cell_area
ol <- isOutlier(nc, log=TRUE, type="lower", nmads=3)
(th <- attr(ol, "threshold")[1])
```

Example 91 (r):
```r
# estimate threshold on counts per area
# (3 MADs from the median, using log2 scale)
nc <- xen$total_counts / xen$cell_area
ol <- isOutlier(nc, log=TRUE, type="lower", nmads=3)
(th <- attr(ol, "threshold")[1])
```

Example 92 (unknown):
```unknown
##      lower 
##  0.1714161
```

Example 93 (unknown):
```unknown
##      lower 
##  0.1714161
```

Example 94 (unknown):
```unknown
# visualize histrogram of counts 
# per area, including threshold
par(mar=c(4, 4, 0, 0))
hist(log(nc), 
    n=50, col="lavender",
    main=NULL, ylab="# cells", 
    xlab="log(total_counts / cell_area)")
abline(v=log(th), col="blue")
```

Example 95 (r):
```r
# visualize histrogram of counts 
# per area, including threshold
par(mar=c(4, 4, 0, 0))
hist(log(nc), 
    n=50, col="lavender",
    main=NULL, ylab="# cells", 
    xlab="log(total_counts / cell_area)")
abline(v=log(th), col="blue")
```

Example 96 (r):
```r
# visualize histrogram of counts 
# per area, including threshold
par(mar=c(4, 4, 0, 0))
hist(log(nc), 
    n=50, col="lavender",
    main=NULL, ylab="# cells", 
    xlab="log(total_counts / cell_area)")
abline(v=log(th), col="blue")
```

Example 97 (unknown):
```unknown
# fraction of low-quality Xenium cells
mean(ex <- ol | 
    xen$control_probe_counts > 0 | 
    xen$control_codeword_counts > 0)
```

Example 98 (r):
```r
# fraction of low-quality Xenium cells
mean(ex <- ol | 
    xen$control_probe_counts > 0 | 
    xen$control_codeword_counts > 0)
```

Example 99 (r):
```r
# fraction of low-quality Xenium cells
mean(ex <- ol | 
    xen$control_probe_counts > 0 | 
    xen$control_codeword_counts > 0)
```

Example 100 (unknown):
```unknown
##  [1] 0.1639766
```

Example 101 (unknown):
```unknown
##  [1] 0.1639766
```

Example 102 (unknown):
```unknown
SpaceTrooper
```

Example 103 (unknown):
```unknown
# fraction of low-quality CosMx cells
mean(cos$low_qcscore)
```

Example 104 (r):
```r
# fraction of low-quality CosMx cells
mean(cos$low_qcscore)
```

Example 105 (r):
```r
# fraction of low-quality CosMx cells
mean(cos$low_qcscore)
```

Example 106 (unknown):
```unknown
##  [1] 0.07390471
```

Example 107 (unknown):
```unknown
##  [1] 0.07390471
```

Example 108 (unknown):
```unknown
# save post-QC Xenium data
# for consecutive chapters
saveRDS(xen[, !ex], "img-spe_qc.rds")
```

Example 109 (r):
```r
# save post-QC Xenium data
# for consecutive chapters
saveRDS(xen[, !ex], "img-spe_qc.rds")
```

Example 110 (r):
```r
# save post-QC Xenium data
# for consecutive chapters
saveRDS(xen[, !ex], "img-spe_qc.rds")
```

---

## 12 Deconvolution – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/seq-deconvolution.html

**Contents:**
- Table of contents
- 12 Deconvolution
- 12.1 Introduction
- 12.2 Dependencies
- 12.3 RCTD
- 12.4 CARD
- 12.5 Visualization
- 12.6 Appendix
  - Benchmarks
  - References

Sequencing-based ST data can contain zero to multiple cells per spot, which might be fully or only partially covered by cells, depending on the spatial resolution of the platform and the tissue cell density (see also Chapter 8 and the schematic Figure below). This aspect of the data implies that there may be a mixture of cell types in a spot and thus a mixture of transcriptional programs.

To help understand these mixtures, at least 20 deconvolution techniques have been proposed for spot-level ST data. Some methods require borrowing insights from a scRNA-seq reference dataset, while others can be reference-free. Based on their underlying algorithms, Li et al. (2023) have grouped methods into five categories:

Among these, std-poisson, STdeconvolve, and SpiceMix are reference-free methods. Methods that incorporate spatial location information are CARD, DSTG, SD2, Tangram, cell2location, DestVI, std-poisson, and SpiceMix.

In this section, we will demonstrate deconvolution of cell types per spot, using RCTD on Visium and VisiumHD datasets.

In this example of Visium breast cancer data (Janesick et al. 2023), we perform cell type deconvolution without a single-cell (Chromium) reference and compare the concordance with the provided Visium annotation provided by 10x Genomics.

Deconvolution is performed after quality control, as detailed in Chapter 10, and is usually performed on unnormalized and untransformed (i.e. raw) counts. Here, we quickly check some typically spot-level metrics.

A few spots have low library sizes, and can be removed.

We first visualize the spot-level cell type annotation provided by 10x Genomics.

Now, we load the single-cell (Chromium) reference data for the Visium dataset. To streamline the demonstration, we consolidate some of the cell type annotations provided by 10x Genomics (i.e. Annotation) into more generalized categories (i.e. Annogrp).

We only keep the Chromium data with an annotation and are not labeled as “Hybrid”, as these correspond to mixed subpopulations.

Next, we perform deconvolution with spacexr (also known as RCTD)(Cable et al. 2022). By default, runRctd()’s rctd_mode = "doublet" specifies at most two subpopulations coexist in a data unit (i.e. within a spot); here, we set rctd_mode = "full" in order to allow for an arbitrary number of subpopulations to be fit instead.

Weights inferred by RCTD should be normalized such that proportions of cell types sum to 1 for each spot:

Another method that can be used is CARD. First, we rename the columns of spatial coordinates for CARD.

Next, we perform the CARD deconvolution. Here, we demonstrate CARD’s interoperability with SingleCellExperiment and SpatialExperiment. The deconvolution result matrix is already normalized such that the sum of cell type proportions for each spot is equal to 1.

First, we define a couple accessory functions.

We can visualize deconvolution weights in x-y space, i.e., coloring by the proportion of a given cell type estimated to fall within a given spot:

The deconvolution results can also be viewed as a heatmap, where rows = cells and columns = clusters:

In both methods, we see that more than half of the spots are estimated to have a stromal proportion of more than 50%. Few spots have an intense and distinct signal for cancerous subpopulations, DCIS1 and DCIS2. For the following analysis, we focus on RCTD as an example.

For comparison with spot annotations provided by 10x Genomics, we include majority voted cell type from deconvolution by RCTD. Note that, because stromal cells show broad signals across the entire tissue, to better investigate immune cell signals, we remove stromal from the majority vote calculation for an alternative label: RCTD_no_stroma.

We can visualize these three annotations spatially:

Note the strong stromal signals and macrophages being the second most common cell type for stromal cells. To help characterize subpopulations from deconvolution, we can view their distribution against the provided annotation:

Next, we can investigate the agreement between the provided annotation against the two deconvolution majority vote labels.

Overall, we observe agreement between the provided spot labels and the RCTD deconvolution derived annotations. Before cleaning up stromal, some immune cell types, such as dendritic and mast, never had a chance to have the highest cell type proportion. On the left panel, among among all the spots annotated by RCTD as T cells, nearly all of them are from the “immune” type in the provided annotation. Strong agreements are also observed for spots with cell type of “DCIS1”, “DCIS2”, and “Invasive tumor”.

Next, we prepare the principal components (PCs) needed to perform PC regression:

We fit the deconvolution result of each cell type against the first 10 PCs to obtain 10 regressions.

Here we plot the coefficient of determination of the first 10 PCs for each cell type.

Let’s inspect the key drivers of (expression) variability in terms of PCs. Considering deconvolution results from above, we can see that, e.g.:

Note that the direction of each PC is irrelevant from how much variation it explains.

In conclusion, deconvolution-based cell type proportion estimates are able to recapitulate PCs and, in turn, expression variability.

Benchmarking studies of deconvolution methods often require generating synthetic spots to establish a ground truth for cell type proportions. This process involves either simulating artificial tissue patterns or aggregating counts from scRNA-seq or imaging-based spatial transcriptomics data into spots. However, it is equally important to evaluate how these methods perform in tissues with highly spatially-heterogeneous cell type compositions, such as real cancer samples. Below are three comprehensive benchmarking studies, two of which that incorporate both artificial and real datasets.

Sang-aram et al. (2023) developed a pipeline to benchmark 11 deconvolution methods, including RCTD, across 63 synthetic, 3 binned, and 2 real datasets. RCTD and cell2location were the most recommended methods. Figure 2 gives an overview of the benchmarking results.

Li et al. (2023) benchmarked 18 deconvolution methods, including RCTD, across 50 simulated and real datasets. Among these methods, CARD, cell2location, and Tangram are highly recommended. Figure 1 summarizes the method performance, and Figure 4 gives a flowchart of how to decide on which method to use.

Gaspard-Boulinc et al. (2025) review and compare available cell-type deconvolution methods, and provide a continuously updated web-based summary table.

**Examples:**

Example 1 (unknown):
```unknown
SpatialDWLS
```

Example 2 (unknown):
```unknown
std-poisson
```

Example 3 (unknown):
```unknown
STdeconvolve
```

Example 4 (unknown):
```unknown
cell2location
```

Example 5 (unknown):
```unknown
std-poisson
```

Example 6 (unknown):
```unknown
library(BiocParallel)
library(CARDspa)
library(DropletUtils)
library(ggplot2)
library(ggspavis)
library(OSTA.data)
library(patchwork)
library(pheatmap)
library(scran)
library(scater)
library(spacexr)
library(SpatialExperiment)
library(VisiumIO)
```

Example 7 (r):
```r
library(BiocParallel)
library(CARDspa)
library(DropletUtils)
library(ggplot2)
library(ggspavis)
library(OSTA.data)
library(patchwork)
library(pheatmap)
library(scran)
library(scater)
library(spacexr)
library(SpatialExperiment)
library(VisiumIO)
```

Example 8 (r):
```r
library(BiocParallel)
library(CARDspa)
library(DropletUtils)
library(ggplot2)
library(ggspavis)
library(OSTA.data)
library(patchwork)
library(pheatmap)
library(scran)
library(scater)
library(spacexr)
library(SpatialExperiment)
library(VisiumIO)
```

Example 9 (python):
```python
# retrieve dataset from OSF repository
id <- "Visium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)

# read into 'SpatialExperiment'
vis <- TENxVisium(
    spacerangerOut=file.path(td, "outs"), 
    processing="filtered", 
    format="h5", 
    images="lowres") |> 
    import()

# retrieve spot annotations & add as metadata
df <- read.csv(file.path(td, "annotation.csv"))
cs <- match(colnames(vis), df$Barcode)
vis$anno <- factor(df$Annotation[cs])

# set gene symbols as feature names
rownames(vis) <- make.unique(rowData(vis)$Symbol)
vis
```

Example 10 (r):
```r
# retrieve dataset from OSF repository
id <- "Visium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)

# read into 'SpatialExperiment'
vis <- TENxVisium(
    spacerangerOut=file.path(td, "outs"), 
    processing="filtered", 
    format="h5", 
    images="lowres") |> 
    import()

# retrieve spot annotations & add as metadata
df <- read.csv(file.path(td, "annotation.csv"))
cs <- match(colnames(vis), df$Barcode)
vis$anno <- factor(df$Annotation[cs])

# set gene symbols as feature names
rownames(vis) <- make.unique(rowData(vis)$Symbol)
vis
```

Example 11 (r):
```r
# retrieve dataset from OSF repository
id <- "Visium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)

# read into 'SpatialExperiment'
vis <- TENxVisium(
    spacerangerOut=file.path(td, "outs"), 
    processing="filtered", 
    format="h5", 
    images="lowres") |> 
    import()

# retrieve spot annotations & add as metadata
df <- read.csv(file.path(td, "annotation.csv"))
cs <- match(colnames(vis), df$Barcode)
vis$anno <- factor(df$Annotation[cs])

# set gene symbols as feature names
rownames(vis) <- make.unique(rowData(vis)$Symbol)
vis
```

Example 12 (python):
```python
##  class: SpatialExperiment 
##  dim: 18085 4992 
##  metadata(2): resources spatialList
##  assays(1): counts
##  rownames(18085): SAMD11 NOC2L ... MT-ND6 MT-CYB
##  rowData names(3): ID Symbol Type
##  colnames(4992): AACACCTACTATCGAA-1 AACACGTGCATCGCAC-1 ...
##    TGTTGGCCAGACCTAC-1 TGTTGGCCTACACGTG-1
##  colData names(5): in_tissue array_row array_col sample_id anno
##  reducedDimNames(0):
##  mainExpName: Gene Expression
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 13 (python):
```python
##  class: SpatialExperiment 
##  dim: 18085 4992 
##  metadata(2): resources spatialList
##  assays(1): counts
##  rownames(18085): SAMD11 NOC2L ... MT-ND6 MT-CYB
##  rowData names(3): ID Symbol Type
##  colnames(4992): AACACCTACTATCGAA-1 AACACGTGCATCGCAC-1 ...
##    TGTTGGCCAGACCTAC-1 TGTTGGCCTACACGTG-1
##  colData names(5): in_tissue array_row array_col sample_id anno
##  reducedDimNames(0):
##  mainExpName: Gene Expression
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 14 (unknown):
```unknown
xy <- spatialCoords(vis) * scaleFactors(vis)
ys <- nrow(imgRaster(vis)) - range(xy[, 2])
xs <- range(xy[, 1])
box <- geom_rect(
    xmin=xs[1], xmax=xs[2], ymin=ys[1], ymax=ys[2], 
    col="black", fill=NA, linetype=2, linewidth=2/3)
plotVisium(vis, spots=FALSE, point_size=1) + box + 
    plotVisium(vis, point_size=1, zoom=TRUE) + 
    plot_layout(nrow=1) & facet_null()
```

Example 15 (r):
```r
xy <- spatialCoords(vis) * scaleFactors(vis)
ys <- nrow(imgRaster(vis)) - range(xy[, 2])
xs <- range(xy[, 1])
box <- geom_rect(
    xmin=xs[1], xmax=xs[2], ymin=ys[1], ymax=ys[2], 
    col="black", fill=NA, linetype=2, linewidth=2/3)
plotVisium(vis, spots=FALSE, point_size=1) + box + 
    plotVisium(vis, point_size=1, zoom=TRUE) + 
    plot_layout(nrow=1) & facet_null()
```

Example 16 (r):
```r
xy <- spatialCoords(vis) * scaleFactors(vis)
ys <- nrow(imgRaster(vis)) - range(xy[, 2])
xs <- range(xy[, 1])
box <- geom_rect(
    xmin=xs[1], xmax=xs[2], ymin=ys[1], ymax=ys[2], 
    col="black", fill=NA, linetype=2, linewidth=2/3)
plotVisium(vis, spots=FALSE, point_size=1) + box + 
    plotVisium(vis, point_size=1, zoom=TRUE) + 
    plot_layout(nrow=1) & facet_null()
```

Example 17 (unknown):
```unknown
sub <- list(mt=grep("^MT-", rownames(vis)))
vis <- addPerCellQCMetrics(vis, subsets=sub)
```

Example 18 (r):
```r
sub <- list(mt=grep("^MT-", rownames(vis)))
vis <- addPerCellQCMetrics(vis, subsets=sub)
```

Example 19 (r):
```r
sub <- list(mt=grep("^MT-", rownames(vis)))
vis <- addPerCellQCMetrics(vis, subsets=sub)
```

Example 20 (unknown):
```unknown
vis$log_sum <- log1p(vis$sum)
plotCoords(vis, 
    annotate="log_sum") + 
    ggtitle("log library size") + 
plotCoords(vis, 
    annotate="subsets_mt_percent") + 
    ggtitle("% mitochondrial") + 
ggplot(
    data.frame(colData(vis)), 
    aes(x=sum, y=subsets_mt_percent)) + 
    geom_point() + geom_density_2d() +
    scale_x_log10() + scale_y_sqrt() +
    theme(aspect.ratio=2/3) +
plot_layout(nrow=1) & theme(
    legend.key.width=unit(0.5, "lines"), 
    legend.key.height=unit(1, "lines")) & 
    scale_color_gradientn(colors=pals::jet())
```

Example 21 (r):
```r
vis$log_sum <- log1p(vis$sum)
plotCoords(vis, 
    annotate="log_sum") + 
    ggtitle("log library size") + 
plotCoords(vis, 
    annotate="subsets_mt_percent") + 
    ggtitle("% mitochondrial") + 
ggplot(
    data.frame(colData(vis)), 
    aes(x=sum, y=subsets_mt_percent)) + 
    geom_point() + geom_density_2d() +
    scale_x_log10() + scale_y_sqrt() +
    theme(aspect.ratio=2/3) +
plot_layout(nrow=1) & theme(
    legend.key.width=unit(0.5, "lines"), 
    legend.key.height=unit(1, "lines")) & 
    scale_color_gradientn(colors=pals::jet())
```

Example 22 (r):
```r
vis$log_sum <- log1p(vis$sum)
plotCoords(vis, 
    annotate="log_sum") + 
    ggtitle("log library size") + 
plotCoords(vis, 
    annotate="subsets_mt_percent") + 
    ggtitle("% mitochondrial") + 
ggplot(
    data.frame(colData(vis)), 
    aes(x=sum, y=subsets_mt_percent)) + 
    geom_point() + geom_density_2d() +
    scale_x_log10() + scale_y_sqrt() +
    theme(aspect.ratio=2/3) +
plot_layout(nrow=1) & theme(
    legend.key.width=unit(0.5, "lines"), 
    legend.key.height=unit(1, "lines")) & 
    scale_color_gradientn(colors=pals::jet())
```

Example 23 (unknown):
```unknown
vis <- vis[, vis$sum > 1000]
```

Example 24 (r):
```r
vis <- vis[, vis$sum > 1000]
```

Example 25 (r):
```r
vis <- vis[, vis$sum > 1000]
```

Example 26 (unknown):
```unknown
plotCoords(vis, 
    annotate="anno", point_size=1, 
    pal=unname(pals::trubetskoy())) + 
    theme(legend.key.size=unit(0, "lines"))
```

Example 27 (r):
```r
plotCoords(vis, 
    annotate="anno", point_size=1, 
    pal=unname(pals::trubetskoy())) + 
    theme(legend.key.size=unit(0, "lines"))
```

Example 28 (r):
```r
plotCoords(vis, 
    annotate="anno", point_size=1, 
    pal=unname(pals::trubetskoy())) + 
    theme(legend.key.size=unit(0, "lines"))
```

Example 29 (python):
```python
# retrieve dataset from OSF repo
id <- "Chromium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)

# read into 'SingleCellExperiment'
fs <- list.files(td, full.names=TRUE)
h5 <- grep("h5$", fs, value=TRUE)
sce <- read10xCounts(h5, col.names=TRUE)

# use gene symbols as feature names
rownames(sce) <- make.unique(rowData(sce)$Symbol)

# retrieve cell type labels
csv <- grep("csv$", fs, value=TRUE)
cd <- read.csv(csv, row.names=1)

# ignore mixtures
lab <- cd$Annotation
lab[grepl("Hyb", lab)] <- NA 

# simplify annotations
pat <- c(
    "B Cell"="B", "T Cell"="T", "Mac"="macro", "Mast"="mast", 
    "DCs"="dendritic", "Peri"="perivas", "End"="endo", 
    "Str"="stromal", "Inv"="tumor", "Myo"="myoepi")
for (. in names(pat)) 
    lab[grep(., lab)] <- pat[.]
lab <- gsub("\\s", "", lab)

# add as cell metadata
table(cd$Annogrp <- lab)
```

Example 30 (r):
```r
# retrieve dataset from OSF repo
id <- "Chromium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)

# read into 'SingleCellExperiment'
fs <- list.files(td, full.names=TRUE)
h5 <- grep("h5$", fs, value=TRUE)
sce <- read10xCounts(h5, col.names=TRUE)

# use gene symbols as feature names
rownames(sce) <- make.unique(rowData(sce)$Symbol)

# retrieve cell type labels
csv <- grep("csv$", fs, value=TRUE)
cd <- read.csv(csv, row.names=1)

# ignore mixtures
lab <- cd$Annotation
lab[grepl("Hyb", lab)] <- NA 

# simplify annotations
pat <- c(
    "B Cell"="B", "T Cell"="T", "Mac"="macro", "Mast"="mast", 
    "DCs"="dendritic", "Peri"="perivas", "End"="endo", 
    "Str"="stromal", "Inv"="tumor", "Myo"="myoepi")
for (. in names(pat)) 
    lab[grep(., lab)] <- pat[.]
lab <- gsub("\\s", "", lab)

# add as cell metadata
table(cd$Annogrp <- lab)
```

Example 31 (r):
```r
# retrieve dataset from OSF repo
id <- "Chromium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)

# read into 'SingleCellExperiment'
fs <- list.files(td, full.names=TRUE)
h5 <- grep("h5$", fs, value=TRUE)
sce <- read10xCounts(h5, col.names=TRUE)

# use gene symbols as feature names
rownames(sce) <- make.unique(rowData(sce)$Symbol)

# retrieve cell type labels
csv <- grep("csv$", fs, value=TRUE)
cd <- read.csv(csv, row.names=1)

# ignore mixtures
lab <- cd$Annotation
lab[grepl("Hyb", lab)] <- NA 

# simplify annotations
pat <- c(
    "B Cell"="B", "T Cell"="T", "Mac"="macro", "Mast"="mast", 
    "DCs"="dendritic", "Peri"="perivas", "End"="endo", 
    "Str"="stromal", "Inv"="tumor", "Myo"="myoepi")
for (. in names(pat)) 
    lab[grep(., lab)] <- pat[.]
lab <- gsub("\\s", "", lab)

# add as cell metadata
table(cd$Annogrp <- lab)
```

Example 32 (unknown):
```unknown
##  
##          B     DCIS1     DCIS2         T dendritic      endo     macro 
##       1463      1863      2159      4742       313      1055      3724 
##       mast    myoepi   perivas   stromal     tumor 
##         92      1839       285      2611      5897
```

Example 33 (unknown):
```unknown
##  
##          B     DCIS1     DCIS2         T dendritic      endo     macro 
##       1463      1863      2159      4742       313      1055      3724 
##       mast    myoepi   perivas   stromal     tumor 
##         92      1839       285      2611      5897
```

Example 34 (unknown):
```unknown
colData(sce)[names(cd)] <- cd[colnames(sce), ]
```

Example 35 (r):
```r
colData(sce)[names(cd)] <- cd[colnames(sce), ]
```

Example 36 (r):
```r
colData(sce)[names(cd)] <- cd[colnames(sce), ]
```

Example 37 (unknown):
```unknown
sce <- sce[, !is.na(sce$Annogrp)]
dim(sce)
```

Example 38 (r):
```r
sce <- sce[, !is.na(sce$Annogrp)]
dim(sce)
```

Example 39 (r):
```r
sce <- sce[, !is.na(sce$Annogrp)]
dim(sce)
```

Example 40 (unknown):
```unknown
##  [1] 18082 26031
```

Example 41 (unknown):
```unknown
##  [1] 18082 26031
```

Example 42 (unknown):
```unknown
rctd_mode = "doublet"
```

Example 43 (unknown):
```unknown
rctd_mode = "full"
```

Example 44 (unknown):
```unknown
rctd_mode = "doublet"
```

Example 45 (unknown):
```unknown
rctd_data <- createRctd(vis, sce, cell_type_col="Annogrp")
(res <- runRctd(rctd_data, max_cores=4, rctd_mode="full"))
```

Example 46 (r):
```r
rctd_data <- createRctd(vis, sce, cell_type_col="Annogrp")
(res <- runRctd(rctd_data, max_cores=4, rctd_mode="full"))
```

Example 47 (r):
```r
rctd_data <- createRctd(vis, sce, cell_type_col="Annogrp")
(res <- runRctd(rctd_data, max_cores=4, rctd_mode="full"))
```

Example 48 (python):
```python
##  class: SpatialExperiment 
##  dim: 12 4962 
##  metadata(4): spatial_rna config cell_type_info internal_vars
##  assays(1): weights
##  rownames(12): B DCIS1 ... stromal tumor
##  rowData names(0):
##  colnames(4962): AACACCTACTATCGAA-1 AACACGTGCATCGCAC-1 ...
##    TGTTGGCCAGACCTAC-1 TGTTGGCCTACACGTG-1
##  colData names(1): sample_id
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : x y
##  imgData names(0):
```

Example 49 (python):
```python
##  class: SpatialExperiment 
##  dim: 12 4962 
##  metadata(4): spatial_rna config cell_type_info internal_vars
##  assays(1): weights
##  rownames(12): B DCIS1 ... stromal tumor
##  rowData names(0):
##  colnames(4962): AACACCTACTATCGAA-1 AACACGTGCATCGCAC-1 ...
##    TGTTGGCCAGACCTAC-1 TGTTGGCCTACACGTG-1
##  colData names(1): sample_id
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : x y
##  imgData names(0):
```

Example 50 (unknown):
```unknown
# scale weights such that they sum to 1
ws <- assay(res)
ws <- sweep(ws, 2, colSums(ws), `/`)

ws_rctd <- data.frame(t(as.matrix(ws)))
round(ws_rctd[1:5, 1:5], 2)
```

Example 51 (r):
```r
# scale weights such that they sum to 1
ws <- assay(res)
ws <- sweep(ws, 2, colSums(ws), `/`)

ws_rctd <- data.frame(t(as.matrix(ws)))
round(ws_rctd[1:5, 1:5], 2)
```

Example 52 (r):
```r
# scale weights such that they sum to 1
ws <- assay(res)
ws <- sweep(ws, 2, colSums(ws), `/`)

ws_rctd <- data.frame(t(as.matrix(ws)))
round(ws_rctd[1:5, 1:5], 2)
```

Example 53 (unknown):
```unknown
##                        B DCIS1 DCIS2    T dendritic
##  AACACCTACTATCGAA-1 0.00  0.00  0.00 0.00      0.01
##  AACACGTGCATCGCAC-1 0.04  0.01  0.00 0.04      0.00
##  AACACTTGGCAAGGAA-1 0.00  0.00  0.03 0.01      0.01
##  AACAGGAAGAGCATAG-1 0.03  0.00  0.00 0.08      0.03
##  AACAGGATTCATAGTT-1 0.00  0.00  0.01 0.00      0.00
```

Example 54 (unknown):
```unknown
##                        B DCIS1 DCIS2    T dendritic
##  AACACCTACTATCGAA-1 0.00  0.00  0.00 0.00      0.01
##  AACACGTGCATCGCAC-1 0.04  0.01  0.00 0.04      0.00
##  AACACTTGGCAAGGAA-1 0.00  0.00  0.03 0.01      0.01
##  AACAGGAAGAGCATAG-1 0.03  0.00  0.00 0.08      0.03
##  AACAGGATTCATAGTT-1 0.00  0.00  0.01 0.00      0.00
```

Example 55 (unknown):
```unknown
# add proportion estimates to colData
colData(vis)[names(ws_rctd)] <- ws_rctd[colnames(vis), ]
```

Example 56 (r):
```r
# add proportion estimates to colData
colData(vis)[names(ws_rctd)] <- ws_rctd[colnames(vis), ]
```

Example 57 (r):
```r
# add proportion estimates to colData
colData(vis)[names(ws_rctd)] <- ws_rctd[colnames(vis), ]
```

Example 58 (unknown):
```unknown
# realize delayed matrices, as CARD does 
# not yet support delayed matrix handling
counts(sce) <- as(counts(sce), "sparseMatrix")
counts(vis) <- as(counts(vis), "sparseMatrix")
colnames(spatialCoords(vis)) <- c("x", "y")
```

Example 59 (r):
```r
# realize delayed matrices, as CARD does 
# not yet support delayed matrix handling
counts(sce) <- as(counts(sce), "sparseMatrix")
counts(vis) <- as(counts(vis), "sparseMatrix")
colnames(spatialCoords(vis)) <- c("x", "y")
```

Example 60 (r):
```r
# realize delayed matrices, as CARD does 
# not yet support delayed matrix handling
counts(sce) <- as(counts(sce), "sparseMatrix")
counts(vis) <- as(counts(vis), "sparseMatrix")
colnames(spatialCoords(vis)) <- c("x", "y")
```

Example 61 (unknown):
```unknown
SingleCellExperiment
```

Example 62 (unknown):
```unknown
SpatialExperiment
```

Example 63 (unknown):
```unknown
spatial_count
```

Example 64 (unknown):
```unknown
spatial_location
```

Example 65 (unknown):
```unknown
set.seed(2025)
CARD_obj <- CARD_deconvolution(
    spe=vis,
    sce=sce,
    sc_count=NULL,
    sc_meta=NULL,
    spatial_count=NULL,
    spatial_location=NULL,
    ct_varname="Annogrp",
    ct_select=NULL,      # use all 'sce$Annogrp' cell types
    sample_varname=NULL, # use all 'sce' as one 'ref' sample 
    mincountgene=100,
    mincountspot=5)
ws_card <- CARD_obj$Proportion_CARD

# order cell type names alphabetically, as for RCTD
ws_card <- data.frame(ws_card[, colnames(ws_rctd)])
round(ws_card[1:5, 1:5], 2)
```

Example 66 (r):
```r
set.seed(2025)
CARD_obj <- CARD_deconvolution(
    spe=vis,
    sce=sce,
    sc_count=NULL,
    sc_meta=NULL,
    spatial_count=NULL,
    spatial_location=NULL,
    ct_varname="Annogrp",
    ct_select=NULL,      # use all 'sce$Annogrp' cell types
    sample_varname=NULL, # use all 'sce' as one 'ref' sample 
    mincountgene=100,
    mincountspot=5)
ws_card <- CARD_obj$Proportion_CARD

# order cell type names alphabetically, as for RCTD
ws_card <- data.frame(ws_card[, colnames(ws_rctd)])
round(ws_card[1:5, 1:5], 2)
```

Example 67 (r):
```r
set.seed(2025)
CARD_obj <- CARD_deconvolution(
    spe=vis,
    sce=sce,
    sc_count=NULL,
    sc_meta=NULL,
    spatial_count=NULL,
    spatial_location=NULL,
    ct_varname="Annogrp",
    ct_select=NULL,      # use all 'sce$Annogrp' cell types
    sample_varname=NULL, # use all 'sce' as one 'ref' sample 
    mincountgene=100,
    mincountspot=5)
ws_card <- CARD_obj$Proportion_CARD

# order cell type names alphabetically, as for RCTD
ws_card <- data.frame(ws_card[, colnames(ws_rctd)])
round(ws_card[1:5, 1:5], 2)
```

Example 68 (unknown):
```unknown
##                     B DCIS1 DCIS2    T dendritic
##  AACACCTACTATCGAA-1 0     0     0 0.00         0
##  AACACGTGCATCGCAC-1 0     0     0 0.00         0
##  AACACTTGGCAAGGAA-1 0     0     0 0.01         0
##  AACAGGAAGAGCATAG-1 0     0     0 0.02         0
##  AACAGGATTCATAGTT-1 0     0     0 0.00         0
```

Example 69 (unknown):
```unknown
##                     B DCIS1 DCIS2    T dendritic
##  AACACCTACTATCGAA-1 0     0     0 0.00         0
##  AACACGTGCATCGCAC-1 0     0     0 0.00         0
##  AACACTTGGCAAGGAA-1 0     0     0 0.01         0
##  AACAGGAAGAGCATAG-1 0     0     0 0.02         0
##  AACAGGATTCATAGTT-1 0     0     0 0.00         0
```

Example 70 (unknown):
```unknown
.plt_xy <- \(ws, vis, col, point_size) {
    xy <- spatialCoords(vis)[rownames(ws), ]
    colnames(xy) <- c("x", "y")
    df <- cbind(ws, xy)
    ggplot(df, aes(x, y, col=.data[[col]])) + 
        coord_equal() + theme_void() + 
        geom_point(size=point_size)
}

.plt_decon <- \(ws, vis) {
    ps <- lapply(names(ws), \(.) .plt_xy(ws, vis, col=., point_size=0.3))
    ps |> wrap_plots(nrow=3) & theme(
        legend.key.width=unit(0.5, "lines"),
        legend.key.height=unit(1, "lines")) &
        scale_color_gradientn(colors=pals::jet())
}
```

Example 71 (r):
```r
.plt_xy <- \(ws, vis, col, point_size) {
    xy <- spatialCoords(vis)[rownames(ws), ]
    colnames(xy) <- c("x", "y")
    df <- cbind(ws, xy)
    ggplot(df, aes(x, y, col=.data[[col]])) + 
        coord_equal() + theme_void() + 
        geom_point(size=point_size)
}

.plt_decon <- \(ws, vis) {
    ps <- lapply(names(ws), \(.) .plt_xy(ws, vis, col=., point_size=0.3))
    ps |> wrap_plots(nrow=3) & theme(
        legend.key.width=unit(0.5, "lines"),
        legend.key.height=unit(1, "lines")) &
        scale_color_gradientn(colors=pals::jet())
}
```

Example 72 (r):
```r
.plt_xy <- \(ws, vis, col, point_size) {
    xy <- spatialCoords(vis)[rownames(ws), ]
    colnames(xy) <- c("x", "y")
    df <- cbind(ws, xy)
    ggplot(df, aes(x, y, col=.data[[col]])) + 
        coord_equal() + theme_void() + 
        geom_point(size=point_size)
}

.plt_decon <- \(ws, vis) {
    ps <- lapply(names(ws), \(.) .plt_xy(ws, vis, col=., point_size=0.3))
    ps |> wrap_plots(nrow=3) & theme(
        legend.key.width=unit(0.5, "lines"),
        legend.key.height=unit(1, "lines")) &
        scale_color_gradientn(colors=pals::jet())
}
```

Example 73 (unknown):
```unknown
.plt_decon(ws=ws_rctd, vis)
```

Example 74 (r):
```r
.plt_decon(ws=ws_rctd, vis)
```

Example 75 (r):
```r
.plt_decon(ws=ws_rctd, vis)
```

Example 76 (unknown):
```unknown
.plt_decon(ws=ws_card, vis)
```

Example 77 (r):
```r
.plt_decon(ws=ws_card, vis)
```

Example 78 (r):
```r
.plt_decon(ws=ws_card, vis)
```

Example 79 (unknown):
```unknown
plot_heat_ws <- \(ws, string){
    p <- pheatmap(ws, 
        show_rownames=FALSE, show_colnames=TRUE, main=string,
        cellwidth=12, treeheight_row=5, treeheight_col=5)
    return(p)
}
plot_heat_ws(ws_rctd, string="RCTD") 
plot_heat_ws(ws_card, string="CARD")
```

Example 80 (r):
```r
plot_heat_ws <- \(ws, string){
    p <- pheatmap(ws, 
        show_rownames=FALSE, show_colnames=TRUE, main=string,
        cellwidth=12, treeheight_row=5, treeheight_col=5)
    return(p)
}
plot_heat_ws(ws_rctd, string="RCTD") 
plot_heat_ws(ws_card, string="CARD")
```

Example 81 (r):
```r
plot_heat_ws <- \(ws, string){
    p <- pheatmap(ws, 
        show_rownames=FALSE, show_colnames=TRUE, main=string,
        cellwidth=12, treeheight_row=5, treeheight_col=5)
    return(p)
}
plot_heat_ws(ws_rctd, string="RCTD") 
plot_heat_ws(ws_card, string="CARD")
```

Example 82 (unknown):
```unknown
RCTD_no_stroma
```

Example 83 (unknown):
```unknown
ws <- ws_rctd
# derive majority vote label
ids <- names(ws)[apply(ws, 1, which.max)]
names(ids) <- rownames(ws)
vis$RCTD <- factor(ids[colnames(vis)])

# derive majority vote excluding stromal cells
ws_no_stroma <- ws[, colnames(ws) != "stromal"]
ids_no_stroma <- names(ws_no_stroma)[apply(ws_no_stroma, 1, which.max)]
names(ids_no_stroma) <- rownames(ws)
vis$RCTD_no_stroma <- factor(ids_no_stroma[colnames(vis)])
```

Example 84 (r):
```r
ws <- ws_rctd
# derive majority vote label
ids <- names(ws)[apply(ws, 1, which.max)]
names(ids) <- rownames(ws)
vis$RCTD <- factor(ids[colnames(vis)])

# derive majority vote excluding stromal cells
ws_no_stroma <- ws[, colnames(ws) != "stromal"]
ids_no_stroma <- names(ws_no_stroma)[apply(ws_no_stroma, 1, which.max)]
names(ids_no_stroma) <- rownames(ws)
vis$RCTD_no_stroma <- factor(ids_no_stroma[colnames(vis)])
```

Example 85 (r):
```r
ws <- ws_rctd
# derive majority vote label
ids <- names(ws)[apply(ws, 1, which.max)]
names(ids) <- rownames(ws)
vis$RCTD <- factor(ids[colnames(vis)])

# derive majority vote excluding stromal cells
ws_no_stroma <- ws[, colnames(ws) != "stromal"]
ids_no_stroma <- names(ws_no_stroma)[apply(ws_no_stroma, 1, which.max)]
names(ids_no_stroma) <- rownames(ws)
vis$RCTD_no_stroma <- factor(ids_no_stroma[colnames(vis)])
```

Example 86 (unknown):
```unknown
lapply(
    c("anno", "RCTD", "RCTD_no_stroma"), 
    \(.) plotCoords(vis, annotate=.)) |>
    wrap_plots(nrow=1) &
    theme(legend.key.size=unit(0, "lines")) &
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 87 (r):
```r
lapply(
    c("anno", "RCTD", "RCTD_no_stroma"), 
    \(.) plotCoords(vis, annotate=.)) |>
    wrap_plots(nrow=1) &
    theme(legend.key.size=unit(0, "lines")) &
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 88 (r):
```r
lapply(
    c("anno", "RCTD", "RCTD_no_stroma"), 
    \(.) plotCoords(vis, annotate=.)) |>
    wrap_plots(nrow=1) &
    theme(legend.key.size=unit(0, "lines")) &
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 89 (unknown):
```unknown
cd <- data.frame(colData(vis))
df <- as.data.frame(with(cd, table(RCTD, anno)))
fd <- as.data.frame(with(cd, table(RCTD_no_stroma, anno)))
ggplot(df, 
    aes(Freq, RCTD, fill=anno)) + 
    ggtitle("RCTD") +
ggplot(fd, 
    aes(Freq, RCTD_no_stroma, fill=anno)) + 
    ggtitle("RCTD_no_stroma") +
plot_layout(nrow=1, guides="collect") &
    labs(x="Proportion", y=NULL) &
    coord_cartesian(expand=FALSE) &
    geom_col(width=1, col="white", position="fill") &
    scale_fill_manual(values=unname(pals::trubetskoy())) &
    theme_minimal() & theme(
        aspect.ratio=1,
        legend.key.size=unit(2/3, "lines"),
        plot.title=element_text(hjust=0.5))
```

Example 90 (r):
```r
cd <- data.frame(colData(vis))
df <- as.data.frame(with(cd, table(RCTD, anno)))
fd <- as.data.frame(with(cd, table(RCTD_no_stroma, anno)))
ggplot(df, 
    aes(Freq, RCTD, fill=anno)) + 
    ggtitle("RCTD") +
ggplot(fd, 
    aes(Freq, RCTD_no_stroma, fill=anno)) + 
    ggtitle("RCTD_no_stroma") +
plot_layout(nrow=1, guides="collect") &
    labs(x="Proportion", y=NULL) &
    coord_cartesian(expand=FALSE) &
    geom_col(width=1, col="white", position="fill") &
    scale_fill_manual(values=unname(pals::trubetskoy())) &
    theme_minimal() & theme(
        aspect.ratio=1,
        legend.key.size=unit(2/3, "lines"),
        plot.title=element_text(hjust=0.5))
```

Example 91 (r):
```r
cd <- data.frame(colData(vis))
df <- as.data.frame(with(cd, table(RCTD, anno)))
fd <- as.data.frame(with(cd, table(RCTD_no_stroma, anno)))
ggplot(df, 
    aes(Freq, RCTD, fill=anno)) + 
    ggtitle("RCTD") +
ggplot(fd, 
    aes(Freq, RCTD_no_stroma, fill=anno)) + 
    ggtitle("RCTD_no_stroma") +
plot_layout(nrow=1, guides="collect") &
    labs(x="Proportion", y=NULL) &
    coord_cartesian(expand=FALSE) &
    geom_col(width=1, col="white", position="fill") &
    scale_fill_manual(values=unname(pals::trubetskoy())) &
    theme_minimal() & theme(
        aspect.ratio=1,
        legend.key.size=unit(2/3, "lines"),
        plot.title=element_text(hjust=0.5))
```

Example 92 (unknown):
```unknown
hm <- \(mat, string) pheatmap(
    mat, show_rownames=TRUE, show_colnames=TRUE, main=string,
    cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
hm(prop.table(table(vis$anno, vis$RCTD), 2), string="RCTD")
hm(prop.table(table(vis$anno, vis$RCTD_no_stroma), 2), string="RCTD_no_stroma")
```

Example 93 (r):
```r
hm <- \(mat, string) pheatmap(
    mat, show_rownames=TRUE, show_colnames=TRUE, main=string,
    cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
hm(prop.table(table(vis$anno, vis$RCTD), 2), string="RCTD")
hm(prop.table(table(vis$anno, vis$RCTD_no_stroma), 2), string="RCTD_no_stroma")
```

Example 94 (r):
```r
hm <- \(mat, string) pheatmap(
    mat, show_rownames=TRUE, show_colnames=TRUE, main=string,
    cellwidth=10, cellheight=10, treeheight_row=5, treeheight_col=5)
hm(prop.table(table(vis$anno, vis$RCTD), 2), string="RCTD")
hm(prop.table(table(vis$anno, vis$RCTD_no_stroma), 2), string="RCTD_no_stroma")
```

Example 95 (unknown):
```unknown
# log-library size normalization
vis <- logNormCounts(vis)
# feature selection 
dec <- modelGeneVar(vis)
hvg <- getTopHVGs(dec, prop=0.1)
# dimension reduction 
set.seed(1234)
vis <- runPCA(vis, ncomponents=20, subset_row=hvg)
```

Example 96 (r):
```r
# log-library size normalization
vis <- logNormCounts(vis)
# feature selection 
dec <- modelGeneVar(vis)
hvg <- getTopHVGs(dec, prop=0.1)
# dimension reduction 
set.seed(1234)
vis <- runPCA(vis, ncomponents=20, subset_row=hvg)
```

Example 97 (r):
```r
# log-library size normalization
vis <- logNormCounts(vis)
# feature selection 
dec <- modelGeneVar(vis)
hvg <- getTopHVGs(dec, prop=0.1)
# dimension reduction 
set.seed(1234)
vis <- runPCA(vis, ncomponents=20, subset_row=hvg)
```

Example 98 (unknown):
```unknown
idx <- rownames(ws)
ids <- colnames(ws)
pcs <- reducedDim(vis, "PCA")
pcs <- pcs[idx, seq_len(10)]
pcr <- lapply(ids, \(id) {
    fit <- summary(lm(pcs ~ ws[[id]]))
    r2 <- sapply(fit, \(.) .$adj.r.squared)
    data.frame(id, pc=seq_along(r2), r2)
}) |> do.call(what=rbind)
```

Example 99 (r):
```r
idx <- rownames(ws)
ids <- colnames(ws)
pcs <- reducedDim(vis, "PCA")
pcs <- pcs[idx, seq_len(10)]
pcr <- lapply(ids, \(id) {
    fit <- summary(lm(pcs ~ ws[[id]]))
    r2 <- sapply(fit, \(.) .$adj.r.squared)
    data.frame(id, pc=seq_along(r2), r2)
}) |> do.call(what=rbind)
```

Example 100 (r):
```r
idx <- rownames(ws)
ids <- colnames(ws)
pcs <- reducedDim(vis, "PCA")
pcs <- pcs[idx, seq_len(10)]
pcr <- lapply(ids, \(id) {
    fit <- summary(lm(pcs ~ ws[[id]]))
    r2 <- sapply(fit, \(.) .$adj.r.squared)
    data.frame(id, pc=seq_along(r2), r2)
}) |> do.call(what=rbind)
```

Example 101 (unknown):
```unknown
pcr$id <- factor(pcr$id, ids)
pal <- pals::trubetskoy()
ggplot(pcr, aes(pc, r2, col=id)) +
    geom_line(show.legend=FALSE) + geom_point() +
    scale_color_manual("predictor", values=unname(pal)) +
    scale_x_continuous(breaks=c(1, seq(5, 20, 5))) +
    scale_y_continuous(limits=c(0, 1), breaks=seq(0, 1, 0.2)) +
    labs(x="principal component", y="coeff. of determination") +
    guides(col=guide_legend(override.aes=list(size=2))) +
    coord_cartesian(xlim=c(1, 10)) +
    theme_minimal() + theme(
      panel.grid.minor=element_blank(),
      legend.key.size=unit(0, "lines"))
```

Example 102 (r):
```r
pcr$id <- factor(pcr$id, ids)
pal <- pals::trubetskoy()
ggplot(pcr, aes(pc, r2, col=id)) +
    geom_line(show.legend=FALSE) + geom_point() +
    scale_color_manual("predictor", values=unname(pal)) +
    scale_x_continuous(breaks=c(1, seq(5, 20, 5))) +
    scale_y_continuous(limits=c(0, 1), breaks=seq(0, 1, 0.2)) +
    labs(x="principal component", y="coeff. of determination") +
    guides(col=guide_legend(override.aes=list(size=2))) +
    coord_cartesian(xlim=c(1, 10)) +
    theme_minimal() + theme(
      panel.grid.minor=element_blank(),
      legend.key.size=unit(0, "lines"))
```

Example 103 (r):
```r
pcr$id <- factor(pcr$id, ids)
pal <- pals::trubetskoy()
ggplot(pcr, aes(pc, r2, col=id)) +
    geom_line(show.legend=FALSE) + geom_point() +
    scale_color_manual("predictor", values=unname(pal)) +
    scale_x_continuous(breaks=c(1, seq(5, 20, 5))) +
    scale_y_continuous(limits=c(0, 1), breaks=seq(0, 1, 0.2)) +
    labs(x="principal component", y="coeff. of determination") +
    guides(col=guide_legend(override.aes=list(size=2))) +
    coord_cartesian(xlim=c(1, 10)) +
    theme_minimal() + theme(
      panel.grid.minor=element_blank(),
      legend.key.size=unit(0, "lines"))
```

Example 104 (unknown):
```unknown
# retrieve top-10 PCs
pcs <- reducedDim(vis, "PCA")
pcs <- pcs[rownames(ws), seq_len(10)]
# specify subpopulations & PCs to visualize
var <- c("DCIS1", "T", "endo")
var <- c(var, colnames(pcs)[3:5])
# visualize deconvolution weights alongside PCs
lapply(var, \(.) {
    .plt_xy(
        cbind(ws, pcs), vis, col=., point_size=0.3) +
        scale_color_gradientn(., colors=pals::jet())
}) |>
    wrap_plots(nrow=2) & theme(
        plot.title=element_blank(),
        legend.key.width=unit(0.5, "lines"),
        legend.key.height=unit(1, "lines"))
```

Example 105 (r):
```r
# retrieve top-10 PCs
pcs <- reducedDim(vis, "PCA")
pcs <- pcs[rownames(ws), seq_len(10)]
# specify subpopulations & PCs to visualize
var <- c("DCIS1", "T", "endo")
var <- c(var, colnames(pcs)[3:5])
# visualize deconvolution weights alongside PCs
lapply(var, \(.) {
    .plt_xy(
        cbind(ws, pcs), vis, col=., point_size=0.3) +
        scale_color_gradientn(., colors=pals::jet())
}) |>
    wrap_plots(nrow=2) & theme(
        plot.title=element_blank(),
        legend.key.width=unit(0.5, "lines"),
        legend.key.height=unit(1, "lines"))
```

Example 106 (r):
```r
# retrieve top-10 PCs
pcs <- reducedDim(vis, "PCA")
pcs <- pcs[rownames(ws), seq_len(10)]
# specify subpopulations & PCs to visualize
var <- c("DCIS1", "T", "endo")
var <- c(var, colnames(pcs)[3:5])
# visualize deconvolution weights alongside PCs
lapply(var, \(.) {
    .plt_xy(
        cbind(ws, pcs), vis, col=., point_size=0.3) +
        scale_color_gradientn(., colors=pals::jet())
}) |>
    wrap_plots(nrow=2) & theme(
        plot.title=element_blank(),
        legend.key.width=unit(0.5, "lines"),
        legend.key.height=unit(1, "lines"))
```

Example 107 (unknown):
```unknown
doublet_mode = "doublet"
```

Example 108 (unknown):
```unknown
cell2location
```

Example 109 (unknown):
```unknown
cell2location
```

---

## 16 Introduction – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/img-introduction.html

**Contents:**
- Table of contents
- 16 Introduction
- 16.1 Introduction to imaging-based ST
- 16.2 Platforms
  - 16.2.1 Xenium (10x Genomics)
  - 16.2.2 CosMx (NanoString)
  - 16.2.3 MERSCOPE (Vizgen)
- 16.3 Appendix
  - Resources
  - References

Imaging-based ST assays have gone from resolving 100s to 1000s of features. Their commercialization by Vizgen, NanoString, and 10x Genomics has made these data increasingly popular. In general, imaging-based ST platforms rely on multiplexed error-robust fluorescence in situ hybridization (FISH), as originally proposed by Chen et al. (2015). Briefly, targets are preassigned a barcode of (multi-color) ‘on’ and (no-color) ‘off’ bits, whereas barcodes are optimized to differ from each other by some bits as to minimize readout errors. After iterative imaging-bleaching, individual reporter binding events are identified computationally (spot calling). Aligning spots along the image z-stack then allows to identify individual targets based on a predefined barcoding scheme.

1,000-plex CosMx, for example, employs 64-bit barcodes (4 immunofluorescent reports over 16 cycles of imaging-bleaching) with a Hamming weight and distance of 4 (i.e., every target is ‘on’ in 4 rounds and ‘off’ in 12 rounds; each barcode differs from all others by 4 bits as to minimize RNA decoding errors). Combinatorially, a 64-bit barcoding scheme is sufficient to encode a much larger number of targets, namely, ~20,000 protein-coding genes.

Commercially available panels can typically include three types of barcodes:

Modeled after synthetic sequences from the External RNA Controls Consortium (ERCC), negative probes contain hybridization regions that are not complementary to the genome or transcriptome of the organism under study; their detection thus corresponds to non-specific ISH probe hybridization events (e.g., in ‘sticky’ regions of the tissue).

Depending on the barcoding scheme (number of bits, Hamming weight/distance), a number of barcodes will be left unoccupied; these system controls (also referred to as blank or false codes) serve to quantify misidentification of reporter readout.

The 10x Genomics Xenium platform employs rolling circle amplification (RCA) to boost fluorescent signals from reporter-binding events, thereby improving overall spot calling sensitivity.

Xenium gives an imageable area of 12mm x 24 mm, although slightly less to avoid fiducial markers. Several pre-designed panels are available, including a “Pan Tissue and Pathways” for both mouse and human, which both include over 5000 genes and there is a possibility to custom design an additional 100 genes. More focused panels are available for human brain, lung, colon and breast tissue as well as cancer immunological subpopulations; for mouse, focused brain and multi-tissue panels are available.

Unlike Xenium, CosMx (He et al. 2022) does not rely on RCA. As a result, CosMx tends to be less sensitive than Xenium (albeit higher-plex at present). Furthermore, segmentation is performed separately for each FOV (without stitching). This results in a variety of technical artefacts, such as fractured and possibly duplicated cells near FOV borders.

The NanoString CosMx platform gives an imageable area of 15x20 mm and allows up to 6000 RNAs (and now up to 68 proteins) to be assayed in a spatial context. Their human “discovery” 6000 gene panel is currently being expanded to full-transcriptome (>18,000 targets), which should become available in 2025. Other more targeted panels are available, including a 1000-gene “Universal Cell Characterization”, a focused 100-gene immuno-oncology panel or a 1000-gene mouse neuroscience panel. In addition, custom panels are available in either an add-on (up to 50 genes) or standalone (up to 300 genes) format. (Antibody-based) Protein panels are currently available for human immuno-oncology and mouse neuroscience contexts.

The Vizgen MERSCOPE platform, among the fluorescence-based targeted spatial transcriptomics platforms, allows the highest resolution (≤20 nm), while also providing a high capacity for multiplexing, with (customizable) panels containing up to 1000 genes, and an imageable area of 1 cm2. MERSCOPE was recently shown to be amongst the most sensitive in a recent head-to-head comparison (Hartman and Satija 2024) using mouse brain tissue.

---

## 21 Cell-cell communication – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/img-cell-cell-communication.html

**Contents:**
- Table of contents
- 21 Cell-cell communication
- 21.1 Preamble
  - 21.1.1 Introduction
  - 21.1.2 Dependencies
- 21.2 COMMOT
  - 21.2.1 Python setup
  - 21.2.2 LR retrieval
  - 21.2.3 CCC inference
- 21.3 Visualization
  - 21.3.1 In space
  - 21.3.2 In general
- 21.4 Appendix
  - References

Having identified spatial patterns in cellular organization and gene expression, it is further of interest to characterize how cells coordinate activity through i) their (physical) community context, or cell-cell interactions (CCI); and, ii) protein-mediated signaling, or cell-cell communication (CCC).

Mechanisms underlying inter-cellular interaction and communication have been classified as autocrine, juxtacrine, paracrine, and endocrine to refer to intra-cellular, contact-dependent, close- and long-range signaling events, respectively (Armingol et al. 2020). Paracrine events, for instance, depend on diffusion of signaling molecules between proximal cells; endocrine events are mediated by molecules (typically hormones) that travel between distal cells through extracellular fluids.

In scRNA-seq data, CCI/C is commonly studied through ligand-receptor (LR) pairs, but corresponding tools are restricted to gene expression only; e.g., CellphoneDB (Efremova et al. 2020). However, incorporating spatial information should enrich this type of analysis because distances between cells play a key role in inter-cellular signaling.

Methods developed for CCI/C analysis of spatial (transcript)omics data consider cellular distances to adjust interactions predicted from expression, and typically aim at quantifying spatial co-expression of LRs (that is, between proximal cells). Such analyses need not be limited to LRs, however.

In principle, any CCC tool may be turned into a spatial one by:

pre-filtering: select a spatial neighborhood, and apply CCC inference to selected observations.

post-filtering: apply CCC inference, and filter results based on spatial proximity.

The reason we might choose to take one of these approaches is because CCC modeling frameworks designed for single cell data are typically less complex. Consequently, they tend to be more interpretable, easier and faster to run.

Here we run COMMOT (Cang et al. 2023), an optimal transport-based approach that models competition between sender and receiver signals, can account for multimeric interactions, considers cell-cell distances, and is linked to databases of signalling interactions and pathways.

Since COMMOT is available as a Python package, we can access it from R using reticulate with a Conda environment (see Chapter 7).

We first set up a Python environment. Here, we do this by re-using the Conda environment created in Chapter 7, in order to speed up the book build time. Alternatively, a new environment could also be set up instead (see Chapter 7).

We also install the commot package and additional dependencies from PyPI.

Alternatively, one could set up a conda environment (or similar) outside of R, following the authors’ installation instructions for COMMOT, and activate it with reticulate::use_condaenv().

First, we retrieve ligand-receptor interactions (and a lot more!) from CellChatDB (Jin et al. 2021) using COMMOT’s ligand_receptor_database() function.

While we obtain 1939 interactions from above, the vast majority of genes involved are missing from our panel. Filtering for those that are fully covered, we are left with very few:

To reduce runtime, we will restrict analysis to a 2mm\(2\) tissue section:

We now perform run CCC inference, using zellkonverter’s SCE2AnnData function to convert our spe in R to an AnnData object in Python. Note that in real settings (e.g., lots of interactions across lots of cells), this can be parallelized, e.g., across fields of view (FOVs) or tissue sections.

An important consideration is the distance threshold to impose on CCC inference (argument dis_thr in the code chunk below). Ideally, this decision is based on a biological expectation on cell size and signalling range. Estimates on the distance over which immune cell signaling can occur, for example, measured interactions on length scales of 80-120\(\mu\)m (Oyler-Yaniv et al. 2017).

Alternatively, we can arrive at a data-driven estimate by inspecting the distribution of \(k\)th-NN distances for a sensible \(k\) that, in this context, determines the number of cells to consider as potential communication partners:

Visualizing the above data across the tissue, we will typically observe that expression and signalling values give similar spatial patterns, but the latter will be restricted to where ligand and receptor-expressing cells co-localize.

For simplicity, we pick a single interaction (CXCL12-CXCR4 signalling); here, s and r correspond to sender and receiver signal, respectively:

Let’s compare gene expression values with cell-cell signalling estimates:

We can observe that x- and y-values are similar for only a subset of cells. A portion of cells expresses CXCL12/CXCR4, but takes on 0 signalling values. In between, signalling estimates fall below the corresponding expression values.

This makes sense, knowing that COMMOT considers physical cell-cell distances. I.e., some cells express CXCL12/CXCR4, but are too distant from cells expressing CXCR4/CXCL12, and are thus deemed to not be involved in signalling. Meanwhile, there is a penalty on signalling in proportion to the distance between sender and receiver cells, as well as competition between proximal cells, yielding non-zero but lower-than-expression values.

From a biological perspective, we might be less interested signaling at the single cell-level. Instead, we could explore (for example but not limited to):

In essence, CCC results correspond to another assay, and we can compare them the same way we would compare gene expression across subpopulations, niches, regions of interest, sections, etc.

In order to more easily investigate this, we can reformat estimates for sender and receiver signals from CCC inference into a SingleCellExperiment object where rows = interactions and columns = cells.

Next, we summarize CCC results for each subpopulation (separately for sender and receiver estimates) and visualize subpopulation-level results in a heatmap, using SCE-friendly functions for aggregation and visualization available through packages like scuttle and scater.

The CCPlotR (Ennis, Ó Broin, and Szegezdi 2023) package provides a visualization suit for CCC analysis results, including graphs and circos plots. These rely on a generic format, where each row contains the source and target cluster, sender and receiver feature, as well as an interaction score. It is not straightforward how to best arrive at the latter; naively, we can simply average across sender and receiver estimates, either at the single cell- or cluster-level, to obtain such a score:

We are now set to generate a range of visualizations using CCPlotR, e.g., a circos plot where the width of the links represents the total number of interactions between clusters. However, because this is only a toy example (few genes and cells), we will refrain from any biological interpretation.

On a final note, inference is arguably much more complex (and results less straightforward to interpret) when a higher-plex panel is being considered; i.e., when overlapping and multimeric interactions are involved, which did not apply in the example provided here. Nevertheless, we hope that readers can appreciate the conceptual difference between expression data and CCC results, and will be able to implement similar reticulate approaches to incorporate methods living in Python into their analysis pipelines.

Liu, Sun, and Wang (2022) compare methods developed for CCC analysis of spatially resolved data with non-spatial approaches.

mistyR (Tanevski et al. 2022) distinguishes between an ‘intrinsic’ view to capture how markers within a location influence one another; a ‘juxtaview’ to model local cellular niche (by relating expression between neighboring cells); and, a ‘paraview’ to capture tissue structure effects (by relating expression within a given radius).

Giotto (Chen2023-Giotto-Suite?) detects increased co-expression of LR pairs in neighboring cells of different types via comparison to randomly shuffled cell locations (permutation test).

CellChat (Jin, Plikus, and Nie 2025) quantifies CCC signalling probability between two groups of cells using a simplified mass action-based model, which incorporates core LR interaction with potential multimeric structure and modulation by cofactors.

SpatialDM (Li et al. 2023) uses a bivariate extension of Moran’s \(I\) – a measure of spatial autocorrelation (cf., Chapter 29) – to test LR pairs in close-range distance against independence.

SpaOTsc (Cang and Nie 2020) relies on optimal transport to segregate signal in a spatial region into LRs and their downstream genes, yielding information on regulatory flows between cells.

**Examples:**

Example 1 (python):
```python
library(dplyr)
library(tidyr)
library(scater)
library(scuttle)
library(CCPlotR)
library(ggplot2)
library(ggspavis)
library(patchwork)
library(reticulate)
library(BiocParallel)
library(zellkonverter)
library(SpatialExperiment)
# load data from previous chapter
# (past quality control & clustered)
spe <- readRDS("img-spe_cl.rds")
# specify whether/how to 
# perform parallelization
bp <- MulticoreParam(4)
```

Example 2 (r):
```r
library(dplyr)
library(tidyr)
library(scater)
library(scuttle)
library(CCPlotR)
library(ggplot2)
library(ggspavis)
library(patchwork)
library(reticulate)
library(BiocParallel)
library(zellkonverter)
library(SpatialExperiment)
# load data from previous chapter
# (past quality control & clustered)
spe <- readRDS("img-spe_cl.rds")
# specify whether/how to 
# perform parallelization
bp <- MulticoreParam(4)
```

Example 3 (r):
```r
library(dplyr)
library(tidyr)
library(scater)
library(scuttle)
library(CCPlotR)
library(ggplot2)
library(ggspavis)
library(patchwork)
library(reticulate)
library(BiocParallel)
library(zellkonverter)
library(SpatialExperiment)
# load data from previous chapter
# (past quality control & clustered)
spe <- readRDS("img-spe_cl.rds")
# specify whether/how to 
# perform parallelization
bp <- MulticoreParam(4)
```

Example 4 (unknown):
```unknown
reticulate::use_condaenv()
```

Example 5 (python):
```python
# re-use environment from Python interoperability chapter
# using reticulate functions
env <- "env-ccc"
conda_clone(env, clone = "py-interop")
```

Example 6 (r):
```r
# re-use environment from Python interoperability chapter
# using reticulate functions
env <- "env-ccc"
conda_clone(env, clone = "py-interop")
```

Example 7 (r):
```r
# re-use environment from Python interoperability chapter
# using reticulate functions
env <- "env-ccc"
conda_clone(env, clone = "py-interop")
```

Example 8 (unknown):
```unknown
##  [1] "/root/.local/share/r-miniconda/envs/env-ccc/bin/python"
```

Example 9 (unknown):
```unknown
##  [1] "/root/.local/share/r-miniconda/envs/env-ccc/bin/python"
```

Example 10 (python):
```python
use_condaenv(env, required = TRUE)

# install additional Python packages from PyPI
conda_install(
  envname = env, 
  packages = c("commot==0.0.3", "anndata==0.12.2", "pandas==2.3.2", "numpy==1.26.4"), 
  pip = TRUE
)
```

Example 11 (r):
```r
use_condaenv(env, required = TRUE)

# install additional Python packages from PyPI
conda_install(
  envname = env, 
  packages = c("commot==0.0.3", "anndata==0.12.2", "pandas==2.3.2", "numpy==1.26.4"), 
  pip = TRUE
)
```

Example 12 (r):
```r
use_condaenv(env, required = TRUE)

# install additional Python packages from PyPI
conda_install(
  envname = env, 
  packages = c("commot==0.0.3", "anndata==0.12.2", "pandas==2.3.2", "numpy==1.26.4"), 
  pip = TRUE
)
```

Example 13 (unknown):
```unknown
##  [1] "'commot==0.0.3'"   "'anndata==0.12.2'" "'pandas==2.3.2'"  
##  [4] "'numpy==1.26.4'"
```

Example 14 (unknown):
```unknown
##  [1] "'commot==0.0.3'"   "'anndata==0.12.2'" "'pandas==2.3.2'"  
##  [4] "'numpy==1.26.4'"
```

Example 15 (unknown):
```unknown
ligand_receptor_database()
```

Example 16 (python):
```python
# retrieve LR interaction from CellChatDB
ct <- import("commot")
db <- ct$pp$ligand_receptor_database(
    species="human", 
    database="CellChat", 
    signaling_type=NULL)
names(db) <- c("ligand", "receptor", "pathway", "type")
head(db)
```

Example 17 (r):
```r
# retrieve LR interaction from CellChatDB
ct <- import("commot")
db <- ct$pp$ligand_receptor_database(
    species="human", 
    database="CellChat", 
    signaling_type=NULL)
names(db) <- c("ligand", "receptor", "pathway", "type")
head(db)
```

Example 18 (r):
```r
# retrieve LR interaction from CellChatDB
ct <- import("commot")
db <- ct$pp$ligand_receptor_database(
    species="human", 
    database="CellChat", 
    signaling_type=NULL)
names(db) <- c("ligand", "receptor", "pathway", "type")
head(db)
```

Example 19 (unknown):
```unknown
##    ligand      receptor pathway               type
##  0  TGFB1 TGFBR1_TGFBR2    TGFb Secreted Signaling
##  1  TGFB2 TGFBR1_TGFBR2    TGFb Secreted Signaling
##  2  TGFB3 TGFBR1_TGFBR2    TGFb Secreted Signaling
##  3  TGFB1 ACVR1B_TGFBR2    TGFb Secreted Signaling
##  4  TGFB1 ACVR1C_TGFBR2    TGFb Secreted Signaling
##  5  TGFB2 ACVR1B_TGFBR2    TGFb Secreted Signaling
```

Example 20 (unknown):
```unknown
##    ligand      receptor pathway               type
##  0  TGFB1 TGFBR1_TGFBR2    TGFb Secreted Signaling
##  1  TGFB2 TGFBR1_TGFBR2    TGFb Secreted Signaling
##  2  TGFB3 TGFBR1_TGFBR2    TGFb Secreted Signaling
##  3  TGFB1 ACVR1B_TGFBR2    TGFb Secreted Signaling
##  4  TGFB1 ACVR1C_TGFBR2    TGFb Secreted Signaling
##  5  TGFB2 ACVR1B_TGFBR2    TGFb Secreted Signaling
```

Example 21 (unknown):
```unknown
# interaction types &
# number of interactions
table(db$type)
```

Example 22 (r):
```r
# interaction types &
# number of interactions
table(db$type)
```

Example 23 (r):
```r
# interaction types &
# number of interactions
table(db$type)
```

Example 24 (unknown):
```unknown
##  
##   Cell-Cell Contact       ECM-Receptor Secreted Signaling 
##                 319                421               1199
```

Example 25 (unknown):
```unknown
##  
##   Cell-Cell Contact       ECM-Receptor Secreted Signaling 
##                 319                421               1199
```

Example 26 (unknown):
```unknown
# number of unique features
lr <- c(db$ligand, db$receptor)
ss <- strsplit(lr, "-")
gs <- sapply(ss, .subset, 1)
length(unique(unlist(gs)))
```

Example 27 (r):
```r
# number of unique features
lr <- c(db$ligand, db$receptor)
ss <- strsplit(lr, "-")
gs <- sapply(ss, .subset, 1)
length(unique(unlist(gs)))
```

Example 28 (r):
```r
# number of unique features
lr <- c(db$ligand, db$receptor)
ss <- strsplit(lr, "-")
gs <- sapply(ss, .subset, 1)
length(unique(unlist(gs)))
```

Example 29 (unknown):
```unknown
##  [1] 983
```

Example 30 (unknown):
```unknown
##  [1] 983
```

Example 31 (unknown):
```unknown
# filer for those fully covered by the panel
keep <- apply(db, 1, \(.) {
    rs <- strsplit(.["receptor"], "_")
    lr <- c(.["ligand"], unlist(rs))
    all(lr %in% rownames(spe))
})
(db <- db[keep, ])
```

Example 32 (r):
```r
# filer for those fully covered by the panel
keep <- apply(db, 1, \(.) {
    rs <- strsplit(.["receptor"], "_")
    lr <- c(.["ligand"], unlist(rs))
    all(lr %in% rownames(spe))
})
(db <- db[keep, ])
```

Example 33 (r):
```r
# filer for those fully covered by the panel
keep <- apply(db, 1, \(.) {
    rs <- strsplit(.["receptor"], "_")
    lr <- c(.["ligand"], unlist(rs))
    all(lr %in% rownames(spe))
})
(db <- db[keep, ])
```

Example 34 (unknown):
```unknown
##         ligand receptor pathway               type
##  711    CXCL12    CXCR4    CXCL Secreted Signaling
##  882       PTN     SDC4     PTN Secreted Signaling
##  905      EDN1    EDNRB     EDN Secreted Signaling
##  1640    PTPRC     MRC1    CD45  Cell-Cell Contact
##  1644     CD80    CD274    CD80  Cell-Cell Contact
##  1646     CD80    CTLA4    CD80  Cell-Cell Contact
##  1648     CD86    CTLA4    CD86  Cell-Cell Contact
##  1657     CDH1     CDH1     CDH  Cell-Cell Contact
##  1671     CD69    KLRB1    CLEC  Cell-Cell Contact
##  1834    NCAM1    NCAM1    NCAM  Cell-Cell Contact
##  1887    CD274    PDCD1   PD-L1  Cell-Cell Contact
##  1888 PDCD1LG2    PDCD1    PDL2  Cell-Cell Contact
##  1889   PECAM1   PECAM1  PECAM1  Cell-Cell Contact
```

Example 35 (unknown):
```unknown
##         ligand receptor pathway               type
##  711    CXCL12    CXCR4    CXCL Secreted Signaling
##  882       PTN     SDC4     PTN Secreted Signaling
##  905      EDN1    EDNRB     EDN Secreted Signaling
##  1640    PTPRC     MRC1    CD45  Cell-Cell Contact
##  1644     CD80    CD274    CD80  Cell-Cell Contact
##  1646     CD80    CTLA4    CD80  Cell-Cell Contact
##  1648     CD86    CTLA4    CD86  Cell-Cell Contact
##  1657     CDH1     CDH1     CDH  Cell-Cell Contact
##  1671     CD69    KLRB1    CLEC  Cell-Cell Contact
##  1834    NCAM1    NCAM1    NCAM  Cell-Cell Contact
##  1887    CD274    PDCD1   PD-L1  Cell-Cell Contact
##  1888 PDCD1LG2    PDCD1    PDL2  Cell-Cell Contact
##  1889   PECAM1   PECAM1  PECAM1  Cell-Cell Contact
```

Example 36 (unknown):
```unknown
# subset data to features being considered
ss <- strsplit(db$receptor, "_")
rs <- sapply(ss, .subset, 1)
sub <- spe[unique(c(db$ligand, rs)), ]

# assign spatial coordinates to 'spatial' 
# reduced dimension slot (required by 'COMMOT')
xy <- spatialCoords(sub)
reducedDim(sub, "spatial") <- xy

# get indices of cells that fall
# into a (2mm) x (2mm) window
cs <-
    xy[, 1] >= 1500 & xy[, 1] <= 3500 &
    xy[, 2] >= 2000 & xy[, 2] <= 4000

# print number of genes x cells left
dim(sub <- sub[, cs])
```

Example 37 (r):
```r
# subset data to features being considered
ss <- strsplit(db$receptor, "_")
rs <- sapply(ss, .subset, 1)
sub <- spe[unique(c(db$ligand, rs)), ]

# assign spatial coordinates to 'spatial' 
# reduced dimension slot (required by 'COMMOT')
xy <- spatialCoords(sub)
reducedDim(sub, "spatial") <- xy

# get indices of cells that fall
# into a (2mm) x (2mm) window
cs <-
    xy[, 1] >= 1500 & xy[, 1] <= 3500 &
    xy[, 2] >= 2000 & xy[, 2] <= 4000

# print number of genes x cells left
dim(sub <- sub[, cs])
```

Example 38 (r):
```r
# subset data to features being considered
ss <- strsplit(db$receptor, "_")
rs <- sapply(ss, .subset, 1)
sub <- spe[unique(c(db$ligand, rs)), ]

# assign spatial coordinates to 'spatial' 
# reduced dimension slot (required by 'COMMOT')
xy <- spatialCoords(sub)
reducedDim(sub, "spatial") <- xy

# get indices of cells that fall
# into a (2mm) x (2mm) window
cs <-
    xy[, 1] >= 1500 & xy[, 1] <= 3500 &
    xy[, 2] >= 2000 & xy[, 2] <= 4000

# print number of genes x cells left
dim(sub <- sub[, cs])
```

Example 39 (unknown):
```unknown
##  [1]    19 15003
```

Example 40 (unknown):
```unknown
##  [1]    19 15003
```

Example 41 (unknown):
```unknown
SCE2AnnData
```

Example 42 (unknown):
```unknown
# convert 'SpatialExperiment' (R) to 
# 'AnnData' (Python) using 'zellkonverter'
ad <- SCE2AnnData(sub, X_name="logcounts")
```

Example 43 (r):
```r
# convert 'SpatialExperiment' (R) to 
# 'AnnData' (Python) using 'zellkonverter'
ad <- SCE2AnnData(sub, X_name="logcounts")
```

Example 44 (r):
```r
# convert 'SpatialExperiment' (R) to 
# 'AnnData' (Python) using 'zellkonverter'
ad <- SCE2AnnData(sub, X_name="logcounts")
```

Example 45 (python):
```python
##  For native R and reading and writing of H5AD files, an R <AnnData> object,
##  and conversion to <SingleCellExperiment> or <Seurat> objects, check out the
##  anndataR package:
##  ℹ Install it from Bioconductor with `BiocManager::install("anndataR")`
##  ℹ See more at <https://bioconductor.org/packages/anndataR/>
##  This message is displayed once per session.
```

Example 46 (python):
```python
##  For native R and reading and writing of H5AD files, an R <AnnData> object,
##  and conversion to <SingleCellExperiment> or <Seurat> objects, check out the
##  anndataR package:
##  ℹ Install it from Bioconductor with `BiocManager::install("anndataR")`
##  ℹ See more at <https://bioconductor.org/packages/anndataR/>
##  This message is displayed once per session.
```

Example 47 (python):
```python
# run CCC inference using 'COMMOT'
ct <- import("commot")
ct$tl$spatial_communication(ad,
    database_name="CellChatDB",
    dis_thr=10,  
    df_ligrec=db,
    heteromeric=TRUE,
    pathway_sum=TRUE,
    heteromeric_rule="min",
    heteromeric_delimiter="_")
# extract 'data.frame's containing
# sender & receiver CCC estimates
ccc <- list(
    s=ad$obsm["commot-CellChatDB-sum-sender"],
    r=ad$obsm["commot-CellChatDB-sum-receiver"])
# add CCC inference results as cell metadata
for (df in ccc) colData(sub)[names(df)] <- df
```

Example 48 (r):
```r
# run CCC inference using 'COMMOT'
ct <- import("commot")
ct$tl$spatial_communication(ad,
    database_name="CellChatDB",
    dis_thr=10,  
    df_ligrec=db,
    heteromeric=TRUE,
    pathway_sum=TRUE,
    heteromeric_rule="min",
    heteromeric_delimiter="_")
# extract 'data.frame's containing
# sender & receiver CCC estimates
ccc <- list(
    s=ad$obsm["commot-CellChatDB-sum-sender"],
    r=ad$obsm["commot-CellChatDB-sum-receiver"])
# add CCC inference results as cell metadata
for (df in ccc) colData(sub)[names(df)] <- df
```

Example 49 (r):
```r
# run CCC inference using 'COMMOT'
ct <- import("commot")
ct$tl$spatial_communication(ad,
    database_name="CellChatDB",
    dis_thr=10,  
    df_ligrec=db,
    heteromeric=TRUE,
    pathway_sum=TRUE,
    heteromeric_rule="min",
    heteromeric_delimiter="_")
# extract 'data.frame's containing
# sender & receiver CCC estimates
ccc <- list(
    s=ad$obsm["commot-CellChatDB-sum-sender"],
    r=ad$obsm["commot-CellChatDB-sum-receiver"])
# add CCC inference results as cell metadata
for (df in ccc) colData(sub)[names(df)] <- df
```

Example 50 (unknown):
```unknown
xy <- spatialCoords(spe)
ns <- RANN::nn2(xy, xy, 11)
ds <- ns$nn.dists[, 11]
par(mar=c(4,4,2,0))
hist(ds, n=200,
    xlim=c(0, 60), ylim=c(0, 12e3),
    xlab="10th-NN distance", 
    ylab="# cells", main="")
abline(v=d <- median(ds), lw=2, col="red")
text(d+1, 12e3, adj=c(0,1), round(d, 2), col="red")
```

Example 51 (r):
```r
xy <- spatialCoords(spe)
ns <- RANN::nn2(xy, xy, 11)
ds <- ns$nn.dists[, 11]
par(mar=c(4,4,2,0))
hist(ds, n=200,
    xlim=c(0, 60), ylim=c(0, 12e3),
    xlab="10th-NN distance", 
    ylab="# cells", main="")
abline(v=d <- median(ds), lw=2, col="red")
text(d+1, 12e3, adj=c(0,1), round(d, 2), col="red")
```

Example 52 (r):
```r
xy <- spatialCoords(spe)
ns <- RANN::nn2(xy, xy, 11)
ds <- ns$nn.dists[, 11]
par(mar=c(4,4,2,0))
hist(ds, n=200,
    xlim=c(0, 60), ylim=c(0, 12e3),
    xlab="10th-NN distance", 
    ylab="# cells", main="")
abline(v=d <- median(ds), lw=2, col="red")
text(d+1, 12e3, adj=c(0,1), round(d, 2), col="red")
```

Example 53 (unknown):
```unknown
# specify colors for sender/receiver signals
pal <- list(
    s=c("grey90", "gold", "black"), 
    r=c("grey90", "turquoise", "black"))

# get variables names of the form: x, s-x-y, r-x-y, y
.f <- \(i, j) c(i, paste(c("s","r"), i,j, sep="-"), j)
xs <- .f("CXCL12", "CXCR4")

# visualize expression & signaling side-by-side
lapply(seq_along(xs), \(.) {
    typ <- ifelse(. < 3, "s", "r")
    plotCoords(sub, point_size=0.5,
        annotate=xs[.], assay_name="logcounts") + 
        scale_color_gradientn(typ, colors=pal[[typ]])
}) |>
    wrap_plots(nrow=1, guides="collect")  &
    theme(legend.key.width=unit(0.5, "lines"))
```

Example 54 (r):
```r
# specify colors for sender/receiver signals
pal <- list(
    s=c("grey90", "gold", "black"), 
    r=c("grey90", "turquoise", "black"))

# get variables names of the form: x, s-x-y, r-x-y, y
.f <- \(i, j) c(i, paste(c("s","r"), i,j, sep="-"), j)
xs <- .f("CXCL12", "CXCR4")

# visualize expression & signaling side-by-side
lapply(seq_along(xs), \(.) {
    typ <- ifelse(. < 3, "s", "r")
    plotCoords(sub, point_size=0.5,
        annotate=xs[.], assay_name="logcounts") + 
        scale_color_gradientn(typ, colors=pal[[typ]])
}) |>
    wrap_plots(nrow=1, guides="collect")  &
    theme(legend.key.width=unit(0.5, "lines"))
```

Example 55 (r):
```r
# specify colors for sender/receiver signals
pal <- list(
    s=c("grey90", "gold", "black"), 
    r=c("grey90", "turquoise", "black"))

# get variables names of the form: x, s-x-y, r-x-y, y
.f <- \(i, j) c(i, paste(c("s","r"), i,j, sep="-"), j)
xs <- .f("CXCL12", "CXCR4")

# visualize expression & signaling side-by-side
lapply(seq_along(xs), \(.) {
    typ <- ifelse(. < 3, "s", "r")
    plotCoords(sub, point_size=0.5,
        annotate=xs[.], assay_name="logcounts") + 
        scale_color_gradientn(typ, colors=pal[[typ]])
}) |>
    wrap_plots(nrow=1, guides="collect")  &
    theme(legend.key.width=unit(0.5, "lines"))
```

Example 56 (unknown):
```unknown
es <- t(as.matrix(logcounts(sub)))
df <- data.frame(colData(sub), es)
ggplot(df, aes(CXCL12, s.CXCL12.CXCR4)) + 
ggplot(df, aes(CXCR4, r.CXCL12.CXCR4)) + 
    plot_layout(nrow=1) &
    geom_point(shape=16, stroke=0, size=1, alpha=0.2) &
    geom_abline(intercept=0, slope=1, linewidth=0.4, col="red") &
    coord_equal() & theme_bw() & theme(panel.grid.minor=element_blank())
```

Example 57 (r):
```r
es <- t(as.matrix(logcounts(sub)))
df <- data.frame(colData(sub), es)
ggplot(df, aes(CXCL12, s.CXCL12.CXCR4)) + 
ggplot(df, aes(CXCR4, r.CXCL12.CXCR4)) + 
    plot_layout(nrow=1) &
    geom_point(shape=16, stroke=0, size=1, alpha=0.2) &
    geom_abline(intercept=0, slope=1, linewidth=0.4, col="red") &
    coord_equal() & theme_bw() & theme(panel.grid.minor=element_blank())
```

Example 58 (r):
```r
es <- t(as.matrix(logcounts(sub)))
df <- data.frame(colData(sub), es)
ggplot(df, aes(CXCL12, s.CXCL12.CXCR4)) + 
ggplot(df, aes(CXCR4, r.CXCL12.CXCR4)) + 
    plot_layout(nrow=1) &
    geom_point(shape=16, stroke=0, size=1, alpha=0.2) &
    geom_abline(intercept=0, slope=1, linewidth=0.4, col="red") &
    coord_equal() & theme_bw() & theme(panel.grid.minor=element_blank())
```

Example 59 (unknown):
```unknown
SingleCellExperiment
```

Example 60 (python):
```python
# construct SCE from CCC results;
# assays = s(ender) & r(eceiver)
as <- lapply(ccc, \(.) {
    names(.) <- gsub("^(s|r)-", "", names(.))
    as(t(as.matrix(.)), "dgCMatrix")
})
(sce <- SingleCellExperiment(as, colData=colData(sub)))
```

Example 61 (r):
```r
# construct SCE from CCC results;
# assays = s(ender) & r(eceiver)
as <- lapply(ccc, \(.) {
    names(.) <- gsub("^(s|r)-", "", names(.))
    as(t(as.matrix(.)), "dgCMatrix")
})
(sce <- SingleCellExperiment(as, colData=colData(sub)))
```

Example 62 (r):
```r
# construct SCE from CCC results;
# assays = s(ender) & r(eceiver)
as <- lapply(ccc, \(.) {
    names(.) <- gsub("^(s|r)-", "", names(.))
    as(t(as.matrix(.)), "dgCMatrix")
})
(sce <- SingleCellExperiment(as, colData=colData(sub)))
```

Example 63 (python):
```python
##  class: SingleCellExperiment 
##  dim: 26 15003 
##  metadata(0):
##  assays(2): s r
##  rownames(26): PTPRC-MRC1 NCAM1-NCAM1 ... PECAM1 PTN
##  rowData names(0):
##  colnames(15003): 4303 4305 ... 107719 107722
##  colData names(69): cell_id transcript_counts ... r-PECAM1 r-PTN
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
```

Example 64 (python):
```python
##  class: SingleCellExperiment 
##  dim: 26 15003 
##  metadata(0):
##  assays(2): s r
##  rownames(26): PTPRC-MRC1 NCAM1-NCAM1 ... PECAM1 PTN
##  rowData names(0):
##  colnames(15003): 4303 4305 ... 107719 107722
##  colData names(69): cell_id transcript_counts ... r-PECAM1 r-PTN
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
```

Example 65 (unknown):
```unknown
# aggregate estimates by cluster
# (separately for sender/receiver)
mu <- aggregateAcrossCells(sce, 
    ids=sce$Leiden, 
    statistics="mean",
    use.assay.type=assayNames(sce))

# visualize scales values across clusters
for (. in assayNames(mu)) {
    plotHeatmap(mu, exprs_values=.,
        features=grep("-", rownames(sce)),
        main=switch(., s="sender", r="receiver"),
        show_colnames=TRUE, center=TRUE, scale=TRUE)
}
```

Example 66 (r):
```r
# aggregate estimates by cluster
# (separately for sender/receiver)
mu <- aggregateAcrossCells(sce, 
    ids=sce$Leiden, 
    statistics="mean",
    use.assay.type=assayNames(sce))

# visualize scales values across clusters
for (. in assayNames(mu)) {
    plotHeatmap(mu, exprs_values=.,
        features=grep("-", rownames(sce)),
        main=switch(., s="sender", r="receiver"),
        show_colnames=TRUE, center=TRUE, scale=TRUE)
}
```

Example 67 (r):
```r
# aggregate estimates by cluster
# (separately for sender/receiver)
mu <- aggregateAcrossCells(sce, 
    ids=sce$Leiden, 
    statistics="mean",
    use.assay.type=assayNames(sce))

# visualize scales values across clusters
for (. in assayNames(mu)) {
    plotHeatmap(mu, exprs_values=.,
        features=grep("-", rownames(sce)),
        main=switch(., s="sender", r="receiver"),
        show_colnames=TRUE, center=TRUE, scale=TRUE)
}
```

Example 68 (unknown):
```unknown
# average across cluster-level sender/receiver 
# averages to obtain i(nteraction) scores
ks <- expand.grid(ks <- colnames(mu), ks)
cs <- split(colnames(sce), sce$Leiden)
lr <- grepl("-", rownames(sce))
lr <- lr & !grepl("total", rownames(sce))
ss <- strsplit(rownames(sce), "-")
l <- sapply(ss, .subset, 1)
r <- sapply(ss, .subset, 2)
df <- mapply(
    i=ks[, 1], j=ks[, 2],
    SIMPLIFY=FALSE, \(i, j) {
        source <- sce[lr, cs[[i]]]
        target <- sce[lr, cs[[j]]]
        sr <- cbind(
            rowMeans(assay(source, "s")),
            rowMeans(assay(target, "r")))
        data.frame(
            source=paste(i), target=paste(j),
            ligand=l[lr], receptor=r[lr],
            score=rowMeans(sr))
    }) |> do.call(what=rbind)
rownames(df) <- NULL
head(df)
```

Example 69 (r):
```r
# average across cluster-level sender/receiver 
# averages to obtain i(nteraction) scores
ks <- expand.grid(ks <- colnames(mu), ks)
cs <- split(colnames(sce), sce$Leiden)
lr <- grepl("-", rownames(sce))
lr <- lr & !grepl("total", rownames(sce))
ss <- strsplit(rownames(sce), "-")
l <- sapply(ss, .subset, 1)
r <- sapply(ss, .subset, 2)
df <- mapply(
    i=ks[, 1], j=ks[, 2],
    SIMPLIFY=FALSE, \(i, j) {
        source <- sce[lr, cs[[i]]]
        target <- sce[lr, cs[[j]]]
        sr <- cbind(
            rowMeans(assay(source, "s")),
            rowMeans(assay(target, "r")))
        data.frame(
            source=paste(i), target=paste(j),
            ligand=l[lr], receptor=r[lr],
            score=rowMeans(sr))
    }) |> do.call(what=rbind)
rownames(df) <- NULL
head(df)
```

Example 70 (r):
```r
# average across cluster-level sender/receiver 
# averages to obtain i(nteraction) scores
ks <- expand.grid(ks <- colnames(mu), ks)
cs <- split(colnames(sce), sce$Leiden)
lr <- grepl("-", rownames(sce))
lr <- lr & !grepl("total", rownames(sce))
ss <- strsplit(rownames(sce), "-")
l <- sapply(ss, .subset, 1)
r <- sapply(ss, .subset, 2)
df <- mapply(
    i=ks[, 1], j=ks[, 2],
    SIMPLIFY=FALSE, \(i, j) {
        source <- sce[lr, cs[[i]]]
        target <- sce[lr, cs[[j]]]
        sr <- cbind(
            rowMeans(assay(source, "s")),
            rowMeans(assay(target, "r")))
        data.frame(
            source=paste(i), target=paste(j),
            ligand=l[lr], receptor=r[lr],
            score=rowMeans(sr))
    }) |> do.call(what=rbind)
rownames(df) <- NULL
head(df)
```

Example 71 (unknown):
```unknown
##    source target ligand receptor       score
##  1      1      1  PTPRC     MRC1 0.000000000
##  2      1      1  NCAM1    NCAM1 0.001261824
##  3      1      1   CD86    CTLA4 0.000000000
##  4      1      1    PTN     SDC4 0.058030227
##  5      1      1 CXCL12    CXCR4 0.013462056
##  6      1      1   CDH1     CDH1 2.101213651
```

Example 72 (unknown):
```unknown
##    source target ligand receptor       score
##  1      1      1  PTPRC     MRC1 0.000000000
##  2      1      1  NCAM1    NCAM1 0.001261824
##  3      1      1   CD86    CTLA4 0.000000000
##  4      1      1    PTN     SDC4 0.058030227
##  5      1      1 CXCL12    CXCR4 0.013462056
##  6      1      1   CDH1     CDH1 2.101213651
```

Example 73 (unknown):
```unknown
cc_circos(df, n_top_ints=100)
```

Example 74 (r):
```r
cc_circos(df, n_top_ints=100)
```

Example 75 (r):
```r
cc_circos(df, n_top_ints=100)
```

---

## 4 Ecosystem – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/bkg-ecosystem.html

**Contents:**
- Table of contents
- 4 Ecosystem
- 4.1 Introduction
  - 4.1.1 Exploratory
  - 4.1.2 Metrics
    - 4.1.2.1 Number of packages
    - 4.1.2.2 Package lifetimes
    - 4.1.2.3 Subterms
- 4.2 Appendix
  - References

This chapter provides additional background about the Bioconductor ecosystem by exploring the space of packages that revolve around spatial and single cell omics data. We deliberately include the latter, since many tools developed for single cell data are either directly applicable to, or lay the foundation for tools developed for spatial data.

Here, we will rely on biocViews (Carey et al. 2025) that are provided in the DESCRIPTION of each package. These may be browsed online – in a non-programmatic manner – on the Bioconductor BiocViews website.

Note that the data reported herein may be inaccurate, since packages might provide inaccurate/incomplete biocViews. Especially the “Spatial” term relied upon here was added fairly recently and might be missing from older packages.

The BiocPkgTools package (Su et al. 2025) provides tools to access and explore Bioconductor package metadata in R, including their details (e.g., authors) and (monthly) download statistics.

biocExplore() provides an interactive way to explore the package space:

biocPkgList() retrieves the full Bioconductor software package listing (at the time of calling the function), including associated metadata. These include biocViews, which we can use to identify packages of interest:

We can also browse for packages that also include more specific terms, for example:

We will now have a look at the package ecosystem in a more quantitative manner. Specifically, we will investigate how the number of available packages evolves over time, and how long individual packages remain available (their “lifetime”). Lastly, we will quantify the number of times more specific subterms (co-)occur.

Let’s first summarize the number of packages available over time, focusing specifically on “SingleCell” and “Spatial” packages.

Note that we here rely on the first and last date at which a package was available through Bioconductor; some packages might have been deprecated at one point or another.

To get an idea of the project’s “growth” in this space, we can regress the number of packages against time using a linear model (LM). We here skip dates at which very few packages were availabile/being developed:

The resulting coefficients tell us that about 1.14 single cell and 0.48 spatial packages are being added each year (on average), and there is a delay of about 4.49 years between them.

We can further inspect the “lifetime” of packages, i.e., how long they remain (installable) on Bioconductor:

A package will be deprecated if it fails to build and/or pass checks on the Bioconductor Build System (BBS), provided its maintainer is unresponsive and does not take action to fix the package before the next (six-monthly) release.

Finally, let’s investigate more specific biocViews, e.g., the type of work tasks different packages cover. We will first count the number of packages that list specific terms that might be of interest in the context of single cell and spatial omics data analysis. Secondly, we will visualize their co-occurence.

Note that packages can list an arbitary number of terms so that packages can be counted in more than one category; e.g., “Visualization” appears in most.

Because there are yet very few “Spatial” packages, we will pool “Spatial” and “SingleCell” tools when counting the number of times different terms appear together; i.e., biocViews contain “Spatial” OR “SingleCell”, together with “Clustering” AND “Visualization”, etc. (For concise labeling, we abbreviate biocViews to capital letters only; e.g., “BatchEffects” becomes “BE”.)

**Examples:**

Example 1 (unknown):
```unknown
DESCRIPTION
```

Example 2 (unknown):
```unknown
biocExplore()
```

Example 3 (unknown):
```unknown
library(BiocPkgTools)
biocExplore()
```

Example 4 (r):
```r
library(BiocPkgTools)
biocExplore()
```

Example 5 (r):
```r
library(BiocPkgTools)
biocExplore()
```

Example 6 (unknown):
```unknown
##  Warning: Download stats for these resources are currently down:
##   software, data-experiment, data-annotation
```

Example 7 (unknown):
```unknown
##  Warning: Download stats for these resources are currently down:
##   software, data-experiment, data-annotation
```

Example 8 (unknown):
```unknown
biocPkgList()
```

Example 9 (unknown):
```unknown
# retrieve current package record
df <- biocPkgList()
# helper function to get indices of packages
# that contain 'biocViews' specified by 'x'
.f <- \(x, y=df) vapply(y$biocViews, \(.) all(x %in% .), logical(1))
# view "Spatial" packages
df$Package[.f("Spatial")]
```

Example 10 (r):
```r
# retrieve current package record
df <- biocPkgList()
# helper function to get indices of packages
# that contain 'biocViews' specified by 'x'
.f <- \(x, y=df) vapply(y$biocViews, \(.) all(x %in% .), logical(1))
# view "Spatial" packages
df$Package[.f("Spatial")]
```

Example 11 (r):
```r
# retrieve current package record
df <- biocPkgList()
# helper function to get indices of packages
# that contain 'biocViews' specified by 'x'
.f <- \(x, y=df) vapply(y$biocViews, \(.) all(x %in% .), logical(1))
# view "Spatial" packages
df$Package[.f("Spatial")]
```

Example 12 (unknown):
```unknown
##   [1] "alabaster.sfe"            "Banksy"                   "BatchSVG"                
##   [4] "betaHMM"                  "BulkSignalR"              "CARDspa"                 
##   [7] "CatsCradle"               "clustSIGNAL"              "concordexR"              
##  [10] "CTSV"                     "cytoviewer"               "DESpace"                 
##  [13] "escheR"                   "FuseSOM"                  "GeomxTools"              
##  [16] "ggsc"                     "ggspavis"                 "HiCPotts"                
##  [19] "hoodscanR"                "HuBMAPR"                  "imcRtools"               
##  [22] "jazzPanda"                "knowYourCG"               "lisaClust"               
##  [25] "miRspongeR"               "mistyR"                   "mitology"                
##  [28] "MoleculeExperiment"       "nnSVG"                    "OSTA.data"               
##  [31] "pengls"                   "poem"                     "RegionalST"              
##  [34] "retrofit"                 "scatterHatch"             "sccomp"                  
##  [37] "scDesign3"                "scider"                   "SEraster"                
##  [40] "shinyDSP"                 "signifinder"              "simpleSeg"               
##  [43] "smoothclust"              "smoppix"                  "sosta"                   
##  [46] "SpaceTrooper"             "spacexr"                  "SpaNorm"                 
##  [49] "spARI"                    "spaSim"                   "SpatialDecon"            
##  [52] "SpatialExperiment"        "SpatialExperimentIO"      "spatialFDA"              
##  [55] "SpatialFeatureExperiment" "SpatialOmicsOverlay"      "spatialSimGP"            
##  [58] "SPIAT"                    "spicyR"                   "spoon"                   
##  [61] "SpotClean"                "SPOTlight"                "SpotSweeper"             
##  [64] "standR"                   "Statial"                  "stJoincount"             
##  [67] "stPipe"                   "SVP"                      "tidySpatialExperiment"   
##  [70] "tomoda"                   "tomoseqr"                 "tpSVG"                   
##  [73] "VisiumIO"                 "visiumStitched"           "Voyager"                 
##  [76] "XeniumIO"                 "scFeatures"               "SpaceMarkers"            
##  [79] "spatialHeatmap"
```

Example 13 (unknown):
```unknown
##   [1] "alabaster.sfe"            "Banksy"                   "BatchSVG"                
##   [4] "betaHMM"                  "BulkSignalR"              "CARDspa"                 
##   [7] "CatsCradle"               "clustSIGNAL"              "concordexR"              
##  [10] "CTSV"                     "cytoviewer"               "DESpace"                 
##  [13] "escheR"                   "FuseSOM"                  "GeomxTools"              
##  [16] "ggsc"                     "ggspavis"                 "HiCPotts"                
##  [19] "hoodscanR"                "HuBMAPR"                  "imcRtools"               
##  [22] "jazzPanda"                "knowYourCG"               "lisaClust"               
##  [25] "miRspongeR"               "mistyR"                   "mitology"                
##  [28] "MoleculeExperiment"       "nnSVG"                    "OSTA.data"               
##  [31] "pengls"                   "poem"                     "RegionalST"              
##  [34] "retrofit"                 "scatterHatch"             "sccomp"                  
##  [37] "scDesign3"                "scider"                   "SEraster"                
##  [40] "shinyDSP"                 "signifinder"              "simpleSeg"               
##  [43] "smoothclust"              "smoppix"                  "sosta"                   
##  [46] "SpaceTrooper"             "spacexr"                  "SpaNorm"                 
##  [49] "spARI"                    "spaSim"                   "SpatialDecon"            
##  [52] "SpatialExperiment"        "SpatialExperimentIO"      "spatialFDA"              
##  [55] "SpatialFeatureExperiment" "SpatialOmicsOverlay"      "spatialSimGP"            
##  [58] "SPIAT"                    "spicyR"                   "spoon"                   
##  [61] "SpotClean"                "SPOTlight"                "SpotSweeper"             
##  [64] "standR"                   "Statial"                  "stJoincount"             
##  [67] "stPipe"                   "SVP"                      "tidySpatialExperiment"   
##  [70] "tomoda"                   "tomoseqr"                 "tpSVG"                   
##  [73] "VisiumIO"                 "visiumStitched"           "Voyager"                 
##  [76] "XeniumIO"                 "scFeatures"               "SpaceMarkers"            
##  [79] "spatialHeatmap"
```

Example 14 (unknown):
```unknown
# view "Spatial Clustering" packages
df$Package[.f(c("Spatial", "Clustering"))]
```

Example 15 (r):
```r
# view "Spatial Clustering" packages
df$Package[.f(c("Spatial", "Clustering"))]
```

Example 16 (r):
```r
# view "Spatial Clustering" packages
df$Package[.f(c("Spatial", "Clustering"))]
```

Example 17 (unknown):
```unknown
##   [1] "Banksy"         "clustSIGNAL"    "concordexR"     "FuseSOM"       
##   [5] "hoodscanR"      "imcRtools"      "poem"           "smoothclust"   
##   [9] "spARI"          "SPIAT"          "stJoincount"    "stPipe"        
##  [13] "tomoda"         "spatialHeatmap"
```

Example 18 (unknown):
```unknown
##   [1] "Banksy"         "clustSIGNAL"    "concordexR"     "FuseSOM"       
##   [5] "hoodscanR"      "imcRtools"      "poem"           "smoothclust"   
##   [9] "spARI"          "SPIAT"          "stJoincount"    "stPipe"        
##  [13] "tomoda"         "spatialHeatmap"
```

Example 19 (python):
```python
# dependencies
library(dplyr)
library(ggplot2)
# specify 'biocViews' of interest
names(ids) <- ids <- c("SingleCell", "Spatial")
now <- as.Date(format(Sys.Date(), "%Y-%m-%d"))
gg <- lapply(ids, \(id) {
    # get metadata & simplify naming
    nm <- df$Package[.f(id)]
    ys <- BiocPkgTools:::getPkgYearsInBioc(nm) |>
        mutate(first=first_version_release_date) |>
        mutate(last=last_version_release_date) |>
        mutate(last=case_when(is.na(last)~now, TRUE~last)) |>
        filter(!is.na(first))
    # complete months between first/last dates
    ys <- lapply(split(ys, ys$package), \(.) {
        data.frame(
            package=.$package, 
            date=seq(.$first, .$last))
    }) |> do.call(what=rbind) 
    # get cumulative number of packages available each month
    ys |> group_by(date) |> count()
}) |> bind_rows(.id="biocViews")
# NOTE: 'getYearsInBioc()' function 
# will be added in the next release
```

Example 20 (r):
```r
# dependencies
library(dplyr)
library(ggplot2)
# specify 'biocViews' of interest
names(ids) <- ids <- c("SingleCell", "Spatial")
now <- as.Date(format(Sys.Date(), "%Y-%m-%d"))
gg <- lapply(ids, \(id) {
    # get metadata & simplify naming
    nm <- df$Package[.f(id)]
    ys <- BiocPkgTools:::getPkgYearsInBioc(nm) |>
        mutate(first=first_version_release_date) |>
        mutate(last=last_version_release_date) |>
        mutate(last=case_when(is.na(last)~now, TRUE~last)) |>
        filter(!is.na(first))
    # complete months between first/last dates
    ys <- lapply(split(ys, ys$package), \(.) {
        data.frame(
            package=.$package, 
            date=seq(.$first, .$last))
    }) |> do.call(what=rbind) 
    # get cumulative number of packages available each month
    ys |> group_by(date) |> count()
}) |> bind_rows(.id="biocViews")
# NOTE: 'getYearsInBioc()' function 
# will be added in the next release
```

Example 21 (r):
```r
# dependencies
library(dplyr)
library(ggplot2)
# specify 'biocViews' of interest
names(ids) <- ids <- c("SingleCell", "Spatial")
now <- as.Date(format(Sys.Date(), "%Y-%m-%d"))
gg <- lapply(ids, \(id) {
    # get metadata & simplify naming
    nm <- df$Package[.f(id)]
    ys <- BiocPkgTools:::getPkgYearsInBioc(nm) |>
        mutate(first=first_version_release_date) |>
        mutate(last=last_version_release_date) |>
        mutate(last=case_when(is.na(last)~now, TRUE~last)) |>
        filter(!is.na(first))
    # complete months between first/last dates
    ys <- lapply(split(ys, ys$package), \(.) {
        data.frame(
            package=.$package, 
            date=seq(.$first, .$last))
    }) |> do.call(what=rbind) 
    # get cumulative number of packages available each month
    ys |> group_by(date) |> count()
}) |> bind_rows(.id="biocViews")
# NOTE: 'getYearsInBioc()' function 
# will be added in the next release
```

Example 22 (unknown):
```unknown
ggplot(gg, aes(date, n, col=biocViews)) + 
    geom_line(linewidth=0.8) +
    geom_smooth(data=filter(gg, n >= 5), 
        method="lm", se=FALSE, linewidth=1) +
    scale_x_date(date_breaks = "1 year", date_labels = "%Y") +
    labs(x=NULL, y="# packages") +
    theme_bw() + theme(
        aspect.ratio=1, 
        panel.grid.minor=element_blank(),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 23 (r):
```r
ggplot(gg, aes(date, n, col=biocViews)) + 
    geom_line(linewidth=0.8) +
    geom_smooth(data=filter(gg, n >= 5), 
        method="lm", se=FALSE, linewidth=1) +
    scale_x_date(date_breaks = "1 year", date_labels = "%Y") +
    labs(x=NULL, y="# packages") +
    theme_bw() + theme(
        aspect.ratio=1, 
        panel.grid.minor=element_blank(),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 24 (r):
```r
ggplot(gg, aes(date, n, col=biocViews)) + 
    geom_line(linewidth=0.8) +
    geom_smooth(data=filter(gg, n >= 5), 
        method="lm", se=FALSE, linewidth=1) +
    scale_x_date(date_breaks = "1 year", date_labels = "%Y") +
    labs(x=NULL, y="# packages") +
    theme_bw() + theme(
        aspect.ratio=1, 
        panel.grid.minor=element_blank(),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 25 (unknown):
```unknown
# fit linear model where x = 'date', y = # packages
# (starting at 'date' where at least 5 packages exist)
dy <- round(as.integer(diff(slice_min(group_by(.gg, biocViews), date)$date))/365, 2)
(bs <- .gg |>
    group_by(biocViews) |>
    group_split() |>
    # return coefficients = # packages 
    # added each month (on average)
    sapply(\(.) coef(lm(n~date, .))[[2]]) |>
    setNames(sort(unique(gg$biocViews))))
```

Example 26 (r):
```r
# fit linear model where x = 'date', y = # packages
# (starting at 'date' where at least 5 packages exist)
dy <- round(as.integer(diff(slice_min(group_by(.gg, biocViews), date)$date))/365, 2)
(bs <- .gg |>
    group_by(biocViews) |>
    group_split() |>
    # return coefficients = # packages 
    # added each month (on average)
    sapply(\(.) coef(lm(n~date, .))[[2]]) |>
    setNames(sort(unique(gg$biocViews))))
```

Example 27 (r):
```r
# fit linear model where x = 'date', y = # packages
# (starting at 'date' where at least 5 packages exist)
dy <- round(as.integer(diff(slice_min(group_by(.gg, biocViews), date)$date))/365, 2)
(bs <- .gg |>
    group_by(biocViews) |>
    group_split() |>
    # return coefficients = # packages 
    # added each month (on average)
    sapply(\(.) coef(lm(n~date, .))[[2]]) |>
    setNames(sort(unique(gg$biocViews))))
```

Example 28 (unknown):
```unknown
##  SingleCell    Spatial 
##  0.09516959 0.03971779
```

Example 29 (unknown):
```unknown
##  SingleCell    Spatial 
##  0.09516959 0.03971779
```

Example 30 (unknown):
```unknown
gg <- lapply(ids, \(id) {
    nm <- df$Package[.f(id)]
    ys <- BiocPkgTools:::getPkgYearsInBioc(nm)
}) |> bind_rows(.id="biocViews") |>
    mutate(years=approx_years_in) |>
    filter(!is.na(years))
mu <- gg |>
    group_by(biocViews) |>
    summarise_at("years", mean)
# print
cat("years in Bioconductor:\n")
summary(gg$approx_years_in)
# plot
ggplot(gg, aes(years, fill=biocViews)) + 
    geom_histogram(alpha=1/3, binwidth=0.5) +
    geom_vline(
        linewidth=1, data=mu,
        aes(xintercept=years, col=biocViews)) +
    scale_x_continuous(breaks=seq(0, 100, 2)) +
    labs(x="lifetime (years)", y="# packages") +
    theme_bw() + theme(
        aspect.ratio=1, 
        panel.grid.minor=element_blank(),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 31 (r):
```r
gg <- lapply(ids, \(id) {
    nm <- df$Package[.f(id)]
    ys <- BiocPkgTools:::getPkgYearsInBioc(nm)
}) |> bind_rows(.id="biocViews") |>
    mutate(years=approx_years_in) |>
    filter(!is.na(years))
mu <- gg |>
    group_by(biocViews) |>
    summarise_at("years", mean)
# print
cat("years in Bioconductor:\n")
summary(gg$approx_years_in)
# plot
ggplot(gg, aes(years, fill=biocViews)) + 
    geom_histogram(alpha=1/3, binwidth=0.5) +
    geom_vline(
        linewidth=1, data=mu,
        aes(xintercept=years, col=biocViews)) +
    scale_x_continuous(breaks=seq(0, 100, 2)) +
    labs(x="lifetime (years)", y="# packages") +
    theme_bw() + theme(
        aspect.ratio=1, 
        panel.grid.minor=element_blank(),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 32 (r):
```r
gg <- lapply(ids, \(id) {
    nm <- df$Package[.f(id)]
    ys <- BiocPkgTools:::getPkgYearsInBioc(nm)
}) |> bind_rows(.id="biocViews") |>
    mutate(years=approx_years_in) |>
    filter(!is.na(years))
mu <- gg |>
    group_by(biocViews) |>
    summarise_at("years", mean)
# print
cat("years in Bioconductor:\n")
summary(gg$approx_years_in)
# plot
ggplot(gg, aes(years, fill=biocViews)) + 
    geom_histogram(alpha=1/3, binwidth=0.5) +
    geom_vline(
        linewidth=1, data=mu,
        aes(xintercept=years, col=biocViews)) +
    scale_x_continuous(breaks=seq(0, 100, 2)) +
    labs(x="lifetime (years)", y="# packages") +
    theme_bw() + theme(
        aspect.ratio=1, 
        panel.grid.minor=element_blank(),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 33 (unknown):
```unknown
##  years in Bioconductor:
##     Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
##    0.500   2.000   4.000   4.043   5.500  17.000
```

Example 34 (unknown):
```unknown
##  years in Bioconductor:
##     Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
##    0.500   2.000   4.000   4.043   5.500  17.000
```

Example 35 (unknown):
```unknown
i <- c("SingleCell", "Spatial")
j <- c(
    "BatchEffect", "Normalization", "QualityControl", "Visualization", # WorkflowStep
    "Clustering", "DimensionReduction", "FeatureExtraction", # StatisticalMethod
    "DifferentialExpression", "GeneSetEnrichment") # BiologicalQuestion
names(i) <- i; names(j) <- j
# count packages for each pair of terms
gg <- mapply(
    i=i, j=rep(j, each=2), 
    SIMPLIFY=FALSE, \(i, j) {
        n <- sum(.f(c(i, j)))
        data.frame(i, j, n)
    }) |> do.call(what=rbind)
# order x-axis by total
xo <- gg |>
    group_by(j) |>
    summarise_at("n", sum) |>
    arrange(n) |>
    pull(j)
ggplot(gg, aes(j, n, fill=i)) + 
    scale_x_discrete(limits=xo) +
    geom_col(position="dodge", alpha=2/3) +
    labs(x=NULL, y="# packages", fill="biocViews") +
    theme_bw() + theme(
        aspect.ratio=1, 
        panel.grid.minor=element_blank(),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 36 (r):
```r
i <- c("SingleCell", "Spatial")
j <- c(
    "BatchEffect", "Normalization", "QualityControl", "Visualization", # WorkflowStep
    "Clustering", "DimensionReduction", "FeatureExtraction", # StatisticalMethod
    "DifferentialExpression", "GeneSetEnrichment") # BiologicalQuestion
names(i) <- i; names(j) <- j
# count packages for each pair of terms
gg <- mapply(
    i=i, j=rep(j, each=2), 
    SIMPLIFY=FALSE, \(i, j) {
        n <- sum(.f(c(i, j)))
        data.frame(i, j, n)
    }) |> do.call(what=rbind)
# order x-axis by total
xo <- gg |>
    group_by(j) |>
    summarise_at("n", sum) |>
    arrange(n) |>
    pull(j)
ggplot(gg, aes(j, n, fill=i)) + 
    scale_x_discrete(limits=xo) +
    geom_col(position="dodge", alpha=2/3) +
    labs(x=NULL, y="# packages", fill="biocViews") +
    theme_bw() + theme(
        aspect.ratio=1, 
        panel.grid.minor=element_blank(),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 37 (r):
```r
i <- c("SingleCell", "Spatial")
j <- c(
    "BatchEffect", "Normalization", "QualityControl", "Visualization", # WorkflowStep
    "Clustering", "DimensionReduction", "FeatureExtraction", # StatisticalMethod
    "DifferentialExpression", "GeneSetEnrichment") # BiologicalQuestion
names(i) <- i; names(j) <- j
# count packages for each pair of terms
gg <- mapply(
    i=i, j=rep(j, each=2), 
    SIMPLIFY=FALSE, \(i, j) {
        n <- sum(.f(c(i, j)))
        data.frame(i, j, n)
    }) |> do.call(what=rbind)
# order x-axis by total
xo <- gg |>
    group_by(j) |>
    summarise_at("n", sum) |>
    arrange(n) |>
    pull(j)
ggplot(gg, aes(j, n, fill=i)) + 
    scale_x_discrete(limits=xo) +
    geom_col(position="dodge", alpha=2/3) +
    labs(x=NULL, y="# packages", fill="biocViews") +
    theme_bw() + theme(
        aspect.ratio=1, 
        panel.grid.minor=element_blank(),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 38 (unknown):
```unknown
gg <- lapply(i, \(i) {
    lapply(seq_along(j), \(n) {
        js <- combn(j, n, simplify=FALSE)
        lapply(js, \(j) {
            n <- sum(.f(c(i, j)))
            j <- gsub("[a-z]", "", j)
            j <- paste(j, collapse="+")
            data.frame(i, j, n)
        }) |> do.call(what=rbind)
    }) |> do.call(what=rbind)
}) |> do.call(what=rbind) |>
    group_by(j) |>
    summarize_at("n", sum) |>
    slice_max(n, n=30)
yo <- gg$j[order(gg$n)]
ggplot(gg, aes(n, j)) + 
    geom_col(alpha=1/3, fill="blue") +
    labs(y=NULL, x="# packages") +
    scale_y_discrete(limits=yo) +
    theme_bw() + theme(
        aspect.ratio=1, 
        panel.grid.minor=element_blank(),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 39 (r):
```r
gg <- lapply(i, \(i) {
    lapply(seq_along(j), \(n) {
        js <- combn(j, n, simplify=FALSE)
        lapply(js, \(j) {
            n <- sum(.f(c(i, j)))
            j <- gsub("[a-z]", "", j)
            j <- paste(j, collapse="+")
            data.frame(i, j, n)
        }) |> do.call(what=rbind)
    }) |> do.call(what=rbind)
}) |> do.call(what=rbind) |>
    group_by(j) |>
    summarize_at("n", sum) |>
    slice_max(n, n=30)
yo <- gg$j[order(gg$n)]
ggplot(gg, aes(n, j)) + 
    geom_col(alpha=1/3, fill="blue") +
    labs(y=NULL, x="# packages") +
    scale_y_discrete(limits=yo) +
    theme_bw() + theme(
        aspect.ratio=1, 
        panel.grid.minor=element_blank(),
        axis.text.x=element_text(angle=45, hjust=1))
```

Example 40 (r):
```r
gg <- lapply(i, \(i) {
    lapply(seq_along(j), \(n) {
        js <- combn(j, n, simplify=FALSE)
        lapply(js, \(j) {
            n <- sum(.f(c(i, j)))
            j <- gsub("[a-z]", "", j)
            j <- paste(j, collapse="+")
            data.frame(i, j, n)
        }) |> do.call(what=rbind)
    }) |> do.call(what=rbind)
}) |> do.call(what=rbind) |>
    group_by(j) |>
    summarize_at("n", sum) |>
    slice_max(n, n=30)
yo <- gg$j[order(gg$n)]
ggplot(gg, aes(n, j)) + 
    geom_col(alpha=1/3, fill="blue") +
    labs(y=NULL, x="# packages") +
    scale_y_discrete(limits=yo) +
    theme_bw() + theme(
        aspect.ratio=1, 
        panel.grid.minor=element_blank(),
        axis.text.x=element_text(angle=45, hjust=1))
```

---

## 25 Dimensionality reduction – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/ind-dimensionality-reduction.html

**Contents:**
- Table of contents
- 25 Dimensionality reduction
- 25.1 Preamble
  - 25.1.1 Introduction
  - 25.1.2 Dependencies
- 25.2 Principal component analysis (PCA)
  - 25.2.1 Non-spatial
  - 25.2.2 Spatially aware
- 25.3 Uniform manifold approximation and projection (UMAP)
- 25.4 Exploratory
- 25.5 Appendix
  - References

In single-cell omics data analysis, dimensionality reduction (DR) techniques are often categorized as linear (e.g., multi-dimensional scaling (MDS), linear discriminant analysis (LDA), principal component analysis (PCA)), or non-linear (e.g., t-distributed stochastic neighbor embedding (t-SNE), uniform manifold approximation and projection (UMAP)); see OSCA.

In the context of ST data, we would instead like to distinguish between spatially aware and non-spatial methods, i.e., whether or not DR incorporates physical locations or is based on molecular profiles only. Spatially aware DR may be used as input for standard single-cell clustering approaches (say, SNN-graph based Leiden), while non-spatial DR may be used for spatially aware clustering. While these approach may differ in methodological detail, they are arguably similar conceptually. We will try and demonstrate as much here.

As a baseline, we will perform principal component analysis (PCA), which underlies many standard scRNA-seq analysis pipelines, such as (spatially unaware) graph-based clustering based on a shared nearest neighbor (SNN) graph and the Leiden or Louvain algorithm for community detection.

A standard approach is to apply PCA to the set of top HVGs, and retain a subset of PCs for subsequent steps. This is done for two main reasons: (i) to reduce noise due to random variation in expression of biologically uninformative genes, which are assumed to have expression patterns independent of each other, and (ii) to improve computational efficiency. Because our data are relatively low-plex in this example, we use all features instead.

Here, we use the implementation of PCA provided in the scater package (McCarthy et al. 2017):

BANKSY (Singhal et al. 2024) computes PCs on a spatial-neighborhood augmented matrix, thereby embedding cells in a product space of their own and their local neighborhood’s (average) transcriptome, representing cell state and microenvironment. A key parameter for this method is \(\lambda\in[0,1]\) (argument lambda in runBanksyPCA()), which controls the spatial component’s weight; notably, when \(\lambda=0\), BANKSY reduces to non-spatial clustering. Secondly, k_geom determines the number of neighbors to use for computing local transcriptomic neighborhoods.

To not confuse different types of PCs, we rename the corresponding reducedDims to end in _sp and _tx for spatially aware and unaware results, respectively.

We can also perform non-linear dimensionality reduction using the UMAP algorithm, applied to the set of top PCs (default 50). The first two UMAP dimensions are often used for visualization purposes (although interpretation of the UMAP dimensions is difficult and can be misleading). In addition, the UMAP algorithm is stochastic, so the visual layout of the UMAP plot will change from one run to the next; setting a seed for random number generation ensures that the visualization is reproducible.

Note that UMAP plots should be interpreted with caution (Chari and Pachter 2023). Specifically, the UMAP algorithm can introduce misleading structure in a 2D plot, and the relative distances between points in the 2D plot are not meaningful. For this reason, we recommend using UMAP only for generating visualizations, not clustering – any cluster labels shown on a UMAP plot should be generated using a separate clustering algorithm. Similar arguments also apply to the t-SNE algorithm, which may be used as an alternative to UMAP.

Here, we run UMAP on both non-spatial and spatially aware PCs, retaining the first two UMAP components to be used for visualization:

A useful visualization is to color cells by their PCs in physical space. This will help highlight key drivers of transcriptional variability, e.g., between major biological compartments such as epithelia, immune and stromal cells. Exemplary plots of PCs 1-3 are rendered below:

A neat trick in this context is to rescale PC 1-3 values between 0 and 1, and interpret them as RGB values for visualization:

E.g., we see that colors corresponding to opposing PC values are clearly separated in space, indicating distinct drivers of transcriptional variability. In some regions, we see color mixtures, indicating cells of ambiguous transcriptional profiles (with respect to what is being captured by the 3 PCs considered here).

**Examples:**

Example 1 (unknown):
```unknown
library(dplyr)
library(Banksy)
library(scater)
library(ggplot2)
library(OSTA.data)
library(patchwork)
library(SpatialExperiment)
# set seed for random number generation
# in order to make results reproducible
set.seed(20000229)
# load Xenium data post quality control
spe <- readRDS("img-spe_qc.rds")
```

Example 2 (r):
```r
library(dplyr)
library(Banksy)
library(scater)
library(ggplot2)
library(OSTA.data)
library(patchwork)
library(SpatialExperiment)
# set seed for random number generation
# in order to make results reproducible
set.seed(20000229)
# load Xenium data post quality control
spe <- readRDS("img-spe_qc.rds")
```

Example 3 (r):
```r
library(dplyr)
library(Banksy)
library(scater)
library(ggplot2)
library(OSTA.data)
library(patchwork)
library(SpatialExperiment)
# set seed for random number generation
# in order to make results reproducible
set.seed(20000229)
# load Xenium data post quality control
spe <- readRDS("img-spe_qc.rds")
```

Example 4 (python):
```python
# get annotations from 'BiocFileCache'
# (data has been retrieved already)
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, "annotation.csv", exdir=td)
df <- read.csv(list.files(td, full.names=TRUE))
# add annotations as cell metadata
cs <- match(spe$cell_id, df$Barcode)
spe$Label <- df$Annotation[cs]
```

Example 5 (r):
```r
# get annotations from 'BiocFileCache'
# (data has been retrieved already)
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, "annotation.csv", exdir=td)
df <- read.csv(list.files(td, full.names=TRUE))
# add annotations as cell metadata
cs <- match(spe$cell_id, df$Barcode)
spe$Label <- df$Annotation[cs]
```

Example 6 (r):
```r
# get annotations from 'BiocFileCache'
# (data has been retrieved already)
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, "annotation.csv", exdir=td)
df <- read.csv(list.files(td, full.names=TRUE))
# add annotations as cell metadata
cs <- match(spe$cell_id, df$Barcode)
spe$Label <- df$Annotation[cs]
```

Example 7 (unknown):
```unknown
BSPARAM=RandomParam()
```

Example 8 (unknown):
```unknown
spe <- logNormCounts(spe)
spe <- runPCA(spe, ncomponents=20)
```

Example 9 (r):
```r
spe <- logNormCounts(spe)
spe <- runPCA(spe, ncomponents=20)
```

Example 10 (r):
```r
spe <- logNormCounts(spe)
spe <- runPCA(spe, ncomponents=20)
```

Example 11 (unknown):
```unknown
runBanksyPCA()
```

Example 12 (unknown):
```unknown
spe <- computeBanksy(spe, assay_name="logcounts", k_geom=20)
spe <- runBanksyPCA(spe, npcs=20, lambda=0.4)
```

Example 13 (r):
```r
spe <- computeBanksy(spe, assay_name="logcounts", k_geom=20)
spe <- runBanksyPCA(spe, npcs=20, lambda=0.4)
```

Example 14 (r):
```r
spe <- computeBanksy(spe, assay_name="logcounts", k_geom=20)
spe <- runBanksyPCA(spe, npcs=20, lambda=0.4)
```

Example 15 (unknown):
```unknown
reducedDims
```

Example 16 (unknown):
```unknown
reducedDimNames(spe) <- c("PCA_tx", "PCA_sp")
```

Example 17 (r):
```r
reducedDimNames(spe) <- c("PCA_tx", "PCA_sp")
```

Example 18 (r):
```r
reducedDimNames(spe) <- c("PCA_tx", "PCA_sp")
```

Example 19 (unknown):
```unknown
spe <- runUMAP(spe, dimred="PCA_tx", name="UMAP_tx")
spe <- runUMAP(spe, dimred="PCA_sp", name="UMAP_sp")
```

Example 20 (r):
```r
spe <- runUMAP(spe, dimred="PCA_tx", name="UMAP_tx")
spe <- runUMAP(spe, dimred="PCA_sp", name="UMAP_sp")
```

Example 21 (r):
```r
spe <- runUMAP(spe, dimred="PCA_tx", name="UMAP_tx")
spe <- runUMAP(spe, dimred="PCA_sp", name="UMAP_sp")
```

Example 22 (unknown):
```unknown
df <- data.frame(colData(spe), spatialCoords(spe), 
                 reducedDim(spe, "PCA_tx"))
lapply(paste0("PC", seq(3)), \(.) {
    fd <- df[order(abs(df[[.]])), ]
    ggplot(fd, aes(x_centroid, y_centroid, col=.data[[.]]))
}) |>
    wrap_plots(nrow=1) &
    geom_point(shape=16, stroke=0, size=0.2) &
    scale_color_gradientn(colors=pals::jet()) &
    coord_equal() & theme_void() & theme(
        legend.position="bottom",
        legend.key.width=unit(0.8, "lines"),
        legend.key.height=unit(0.4, "lines"))
```

Example 23 (r):
```r
df <- data.frame(colData(spe), spatialCoords(spe), 
                 reducedDim(spe, "PCA_tx"))
lapply(paste0("PC", seq(3)), \(.) {
    fd <- df[order(abs(df[[.]])), ]
    ggplot(fd, aes(x_centroid, y_centroid, col=.data[[.]]))
}) |>
    wrap_plots(nrow=1) &
    geom_point(shape=16, stroke=0, size=0.2) &
    scale_color_gradientn(colors=pals::jet()) &
    coord_equal() & theme_void() & theme(
        legend.position="bottom",
        legend.key.width=unit(0.8, "lines"),
        legend.key.height=unit(0.4, "lines"))
```

Example 24 (r):
```r
df <- data.frame(colData(spe), spatialCoords(spe), 
                 reducedDim(spe, "PCA_tx"))
lapply(paste0("PC", seq(3)), \(.) {
    fd <- df[order(abs(df[[.]])), ]
    ggplot(fd, aes(x_centroid, y_centroid, col=.data[[.]]))
}) |>
    wrap_plots(nrow=1) &
    geom_point(shape=16, stroke=0, size=0.2) &
    scale_color_gradientn(colors=pals::jet()) &
    coord_equal() & theme_void() & theme(
        legend.position="bottom",
        legend.key.width=unit(0.8, "lines"),
        legend.key.height=unit(0.4, "lines"))
```

Example 25 (unknown):
```unknown
pcs <- reducedDim(spe, "PCA_tx")[, seq(3)]
pcs <- sweep(pcs, 2, colMins(pcs), `-`)
pcs <- sweep(pcs, 2, colMaxs(pcs), `/`)
rgb <- apply(pcs, 1, \(.) rgb(.[1], .[2], .[3]))
df <- data.frame(colData(spe), spatialCoords(spe), rgb)
```

Example 26 (r):
```r
pcs <- reducedDim(spe, "PCA_tx")[, seq(3)]
pcs <- sweep(pcs, 2, colMins(pcs), `-`)
pcs <- sweep(pcs, 2, colMaxs(pcs), `/`)
rgb <- apply(pcs, 1, \(.) rgb(.[1], .[2], .[3]))
df <- data.frame(colData(spe), spatialCoords(spe), rgb)
```

Example 27 (r):
```r
pcs <- reducedDim(spe, "PCA_tx")[, seq(3)]
pcs <- sweep(pcs, 2, colMins(pcs), `-`)
pcs <- sweep(pcs, 2, colMaxs(pcs), `/`)
rgb <- apply(pcs, 1, \(.) rgb(.[1], .[2], .[3]))
df <- data.frame(colData(spe), spatialCoords(spe), rgb)
```

Example 28 (unknown):
```unknown
ggplot(df, aes(x_centroid, y_centroid, col=rgb)) +
    geom_point(shape=16, stroke=0, size=0.4) +
    scale_color_identity() + coord_equal() + theme_void()
```

Example 29 (r):
```r
ggplot(df, aes(x_centroid, y_centroid, col=rgb)) +
    geom_point(shape=16, stroke=0, size=0.4) +
    scale_color_identity() + coord_equal() + theme_void()
```

Example 30 (r):
```r
ggplot(df, aes(x_centroid, y_centroid, col=rgb)) +
    geom_point(shape=16, stroke=0, size=0.4) +
    scale_color_identity() + coord_equal() + theme_void()
```

Example 31 (unknown):
```unknown
.plot_umap <- \(dr) plotReducedDim(
    object=spe, dimred=dr, colour_by="Label", 
    point_shape=16, point_size=0) + ggtitle(dr)
.plot_umap("UMAP_tx") +
.plot_umap("UMAP_sp") +
    plot_layout(guides="collect") &
    guides(col=guide_legend(override.aes=list(alpha=1, size=2))) &
    theme_void() & theme(aspect.ratio=1, 
        legend.key.size=unit(0, "lines"),
        plot.title=element_text(hjust=0.5))
```

Example 32 (r):
```r
.plot_umap <- \(dr) plotReducedDim(
    object=spe, dimred=dr, colour_by="Label", 
    point_shape=16, point_size=0) + ggtitle(dr)
.plot_umap("UMAP_tx") +
.plot_umap("UMAP_sp") +
    plot_layout(guides="collect") &
    guides(col=guide_legend(override.aes=list(alpha=1, size=2))) &
    theme_void() & theme(aspect.ratio=1, 
        legend.key.size=unit(0, "lines"),
        plot.title=element_text(hjust=0.5))
```

Example 33 (r):
```r
.plot_umap <- \(dr) plotReducedDim(
    object=spe, dimred=dr, colour_by="Label", 
    point_shape=16, point_size=0) + ggtitle(dr)
.plot_umap("UMAP_tx") +
.plot_umap("UMAP_sp") +
    plot_layout(guides="collect") &
    guides(col=guide_legend(override.aes=list(alpha=1, size=2))) &
    theme_void() & theme(aspect.ratio=1, 
        legend.key.size=unit(0, "lines"),
        plot.title=element_text(hjust=0.5))
```

---

## 30 Image analysis – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/ind-image-analysis.html

**Contents:**
- Table of contents
- 30 Image analysis
- 30.1 Preamble
  - 30.1.1 Introduction
- 30.2 Background
  - 30.2.1 H&E images
  - 30.2.2 TCGA Data
  - 30.2.3 TCIA Data
- 30.3 Feature extraction
  - 30.3.1 Human-interpretable features
  - 30.3.2 Latent embeddings
- 30.4 Interfaces in R
  - 30.4.1 imageTCGA
  - 30.4.2 TCIAAPI
- 30.5 Appendix
  - References

Biomedical image analysis encompasses a wide range of imaging modalities, including computed tomography (CT) scans, magnetic resonance imaging (MRI), immunofluorescence, and histological staining such as hematoxylin and eosin (H&E). In this chapter, we focus specifically on the analysis of H&E-stained histopathological images, which are routinely used in clinical diagnostics due to their low cost and ability to reveal rich morphological details.

The R and Bioconductor ecosystems offer several tools and workflows to work with digital pathology data. However, a central question remains: what constitutes the most valuable information in these images? Is it the image itself, or the biological and clinical insights that can be computationally extracted from it?

In previous chapters, spatial transcriptomics and its power in linking gene expression to tissue architecture is discussed. Here, we continue along this line by exploring how histopathological images can be leveraged to extract meaningful features that serve as input for integrative analyses in cancer research and beyond.

Histology is the study of normal tissue structure, whereas pathology focuses on identifying abnormalities in diseased tissues – both commonly rely on hematoxylin and eosin (H&E) staining to visualize cellular and tissue morphology. This is why the term histopathology is used to describe the microscopic examination of diseased tissue.

Hematoxylin and eosin (H&E) staining is one of the most widely used and cost-effective techniques in histopathology. It provides essential morphological information by staining cell nuclei (hematoxylin) and cytoplasmic or extracellular components (eosin), allowing for clear visualization of tissue architecture. Due to its low cost, high availability, and compatibility with routine clinical workflows, H&E staining is the standard first step in pathological diagnosis.

In recent years, digital pathology has enabled the large-scale acquisition and analysis of H&E-stained whole-slide images (WSIs), fostering the development of computational methods to extract quantitative features and support data-driven research in cancer and other diseases. Recent studies have demonstrated how histopathological images can be used to predict genomic alterations, transcriptional states, or even patient outcomes using machine learning (Madabhushi and Lee 2016; Schmauch et al. 2020; Bergstrom et al. 2024). Examples include HE2RNA, which predicts RNA-Seq profiles from images (Schmauch et al. 2020), and models that infer spatial transcriptomics data from histology (Pizurica et al. 2024).

Digital pathology workflows rely on high-resolution whole-slide images (WSIs) generated by proprietary scanners from different vendors. These WSIs are saved in specific file formats, each corresponding to a particular scanner type. Understanding these formats is essential for designing interoperable and reproducible computational pipelines.

The scanner brands and their respective file formats commonly encountered in digital pathology include:

Each scanner uses a unique tiling scheme and metadata structure to support rapid visualization and efficient storage. For instance, Aperio’s .svs format uses a pyramidal tiling strategy with multiple image resolutions stored within a single file.

Several publicly available repositories, such as The Cancer Genome Atlas (TCGA) and The Cancer Imaging Archive (TCIA), provide free access to large-scale genomic and imaging datasets. In the following sections, we will explore these resources in more detail.

The Cancer Genome Atlas (TCGA) includes a collection of 11,765 diagnostic whole-slide images from 9,640 patients across 33 cancer types (Tomczak, Czerwińska, and Wiznerowicz 2015). These histopathological images represent only one component of TCGA’s broader multi-omics repository. Alongside WSIs, TCGA provides a rich array of molecular and clinical data, including gene expression (RNA-Seq), somatic mutation profiles (whole-exome sequencing), DNA methylation, copy number alterations, protein expression (RPPA), and comprehensive clinical annotations. This multidimensional dataset facilitates integrative analyses that connect tissue morphology with molecular alterations and clinical outcomes.

TCGA includes two main types of histological slides: flash frozen and formalin-fixed paraffin-embedded (FFPE). Flash frozen slides are typically produced intraoperatively in a cryolab to help surgeons assess tumor margin status. While this method ensures close proximity to the tissue used for genomic extraction, it often introduces morphological artifacts such as tissue cracking and holes due to freezing, resulting in a “Swiss cheese” appearance that limits their utility for computational analysis.

Conversely, FFPE slides, considered the gold standard in diagnostic histopathology, are created by chemically fixing tissue in formalin and embedding it in paraffin wax before slicing. These slides preserve fine tissue architecture and provide visually high-quality samples, making them more suitable for algorithmic analysis. However, because of spatial heterogeneity in tumors, FFPE samples may not precisely correspond to the regions used for genomic profiling.

Tissue submitted to TCGA undergoes a structured workflow at the Biospecimen Core Resource (BCR). Two slides – designated top-section (TS) and bottom-section (BS) – are reviewed to evaluate tumor content and necrosis percentage. The central portion of the sample is reserved for RNA and DNA extraction. Additionally, one or more diagnostic FFPE slides are submitted to confirm histopathological diagnosis. These diagnostic slides originate from the same tumor, but the spatial and molecular correspondence to the genomics-extracted tissue is often uncertain. Thus, researchers must consider a tradeoff between image quality and genomic adjacency when designing image-based studies using TCGA data (Cooper et al. 2018).

The Cancer Imaging Archive (TCIA) is a large-scale open-access repository that provides a comprehensive collection of medical images of cancer, including radiological scans (e.g., CT, MRI, PET) and histopathological images. TCIA is a critical resource for cancer imaging research as it includes richly annotated datasets with accompanying clinical, genomic, and pathological metadata. It supports a wide range of applications, including image-based biomarker discovery, radiogenomics, and multi-modal integration studies. Researchers can access TCIA datasets through its user interface or programmatically via APIs, which facilitate the retrieval and processing of large volumes of image data in a reproducible and automated manner.

Histopathological images contain a vast amount of information, but to make them usable in computational analysis, this information needs to be translated into numerical features. Broadly speaking, two types of features can be extracted: human-interpretable features, which capture biologically meaningful descriptors, and latent embeddings, which encode complex patterns through deep learning. Together, these approaches enable both biological interpretation and powerful predictive modeling.

Human-interpretable features are designed to capture descriptors that pathologists can relate to established morphological concepts. They are typically obtained after cell or nucleus segmentation (see Chapter 17) and can be extracted using image analysis libraries such as scikit-image or Squidpy. Examples include:

These features are particularly useful when the goal is to connect image-derived measurements with biological mechanisms, as they provide an interpretable bridge between raw image data and pathology expertise.

A complementary strategy involves the use of embeddings generated by deep learning models. These models are often trained on millions of histological image tiles using self-supervised or contrastive learning, and they produce high-dimensional feature vectors that capture subtle morphological patterns not easily recognized by the human eye.

Such embeddings have been successfully applied to tasks like unsupervised clustering, patient stratification, prediction of genomic alterations, and survival analysis. For example, Prov-GigaPath (Xu et al., n.d.) is a foundation model specifically developed for histopathology that provides robust and generalizable embeddings. These embeddings can be aggregated across image tiles or at the slide level and then integrated into downstream analyses.

By combining interpretable features with latent embeddings, researchers can achieve a comprehensive representation of tissue morphology: interpretable features anchor findings in biological relevance, while embeddings capture rich high-dimensional structure that enhances predictive performance.

imageTCGA is an R/Bioconductor package designed to provide an interactive Shiny application for exploring the TCGA Diagnostic Image Database. This application allows users to filter and visualize metadata, geographic distribution, and other relevant statistics related to TCGA diagnostic images.

Future updates to the package (currently under development) will also provide direct access to the features described in the previous section, allowing users to download them without additional preprocessing steps.

After installing the package from Bioconductor, you can run the Shiny application by executing the following command in R:

This will open the application in your default web browser, where you can explore 11,765 diagnostic images from 9,640 patients, filtering them based on various clinical and pathological parameters.

The Shiny application allows filtering by any of the available columns in the dataset. For instance, you can filter for a specific tumor type, such as ovarian cancer (107 diagnostic images).

You can generate R code to download the selected images to your local machine by clicking the blue “Generate R Code” button. This utilizes the GenomicDataCommons package.

In the example below, Ovarian Cancer images have been selected:

The Shiny application provides an interactive geographic visualization, displaying the origin of diagnostic images at the center, country, and state level.

For example, in the image below, GBM tumors have been selected. Additionally, summary statistics such as the number of cities and states are reported alongside a bar plot of the state distribution.

The TCIAAPI package provides an interface to the Cancer Imaging Archive (TCIA) API. The TCIA API allows users to programmatically access the TCIA data. The package provides functions to obtain an access token, download SVS images, and retrieve metadata from the TCIA API.

The TCIA API requires an access token to access the data. The tcia_access_token function retrieves the access token from the TCIA API. By default, it is configured to obtain a public token. Note that the token expires after a certain period of time and must be refreshed.

Note that we use httr2::obfuscate to hide the token from the output.

The tcia_svs_info function retrieves metadata information on SVS images from the TCIA API. The function requires a camic_id which is obtained from the ‘TCIA Histopathology Custom Dataset Builder.json’ file. The json file can be obtained by navigating to the TCIA website under ‘Access The Data’, ‘Search Histopathology Portal’ and clicking on the ‘TCIA Histopathology Custom Dataset Builder’ link.

The tcia_svs_info function returns a list containing the metadata of the SVS including the download URL. The download URL can be used to download the SVS images.

Note that currently the package does not provide a function to download the ~150 MB json file programmatically.

The tcia_svs_download function downloads SVS images from the TCIA API. Like tcia_svs_info, the function requires a camic_id, which can be obtained from the ‘TCIA Histopathology Custom Dataset Builder.json’ file.

The function downloads the SVS images to the temporary directory by default. The destdir argument can be used to specify a different directory.

**Examples:**

Example 1 (unknown):
```unknown
imageTCGA::imageTCGA()
```

Example 2 (r):
```r
imageTCGA::imageTCGA()
```

Example 3 (r):
```r
imageTCGA::imageTCGA()
```

Example 4 (unknown):
```unknown
tcia_access_token
```

Example 5 (unknown):
```unknown
tcia_access_token() |> httr2::obfuscate()
```

Example 6 (r):
```r
tcia_access_token() |> httr2::obfuscate()
```

Example 7 (r):
```r
tcia_access_token() |> httr2::obfuscate()
```

Example 8 (unknown):
```unknown
httr2::obfuscate
```

Example 9 (unknown):
```unknown
tcia_svs_info
```

Example 10 (unknown):
```unknown
svsinfo <- tcia_svs_info("311781") 
svsinfo |> head(3L)
```

Example 11 (r):
```r
svsinfo <- tcia_svs_info("311781") 
svsinfo |> head(3L)
```

Example 12 (r):
```r
svsinfo <- tcia_svs_info("311781") 
svsinfo |> head(3L)
```

Example 13 (unknown):
```unknown
tcia_svs_info
```

Example 14 (unknown):
```unknown
svsinfo[["field_wsiimage"]][[1L]][["url"]]
```

Example 15 (r):
```r
svsinfo[["field_wsiimage"]][[1L]][["url"]]
```

Example 16 (r):
```r
svsinfo[["field_wsiimage"]][[1L]][["url"]]
```

Example 17 (unknown):
```unknown
tcia_svs_download
```

Example 18 (unknown):
```unknown
tcia_svs_info
```

Example 19 (unknown):
```unknown
tcia_svs_download("311781")
```

Example 20 (r):
```r
tcia_svs_download("311781")
```

Example 21 (r):
```r
tcia_svs_download("311781")
```

---

## Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/index.html

**Contents:**
- Table of contents
- Orchestrating Spatial Transcriptomics Analysis with Bioconductor
- Welcome

OSTA v0.99.33, compiled on 25 Oct 2025, using Bioconductor v3.22 with R v4.5.1.

This is the website for the online book Orchestrating Spatial Transcriptomics Analysis with Bioconductor.

This book provides reproducible examples and discussion on computational analysis workflows for spatial omics data using Bioconductor in R. The book contains chapters describing individual analysis steps as well as extended workflows, each with examples including R code and datasets. In some examples, R code is also integrated with Python tools.

The book is organized into several parts, consisting of introductory materials, and analysis steps and workflows for the two main streams of spatial omics data: sequencing-based and imaging-based.

Additional materials on analysis workflows for single-cell (non-spatial) data, as well as further introductory materials on R and Bioconductor, can be found in the related book Orchestrating Single-Cell Analysis with Bioconductor (OSCA).

---

## 1 Introduction – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/bkg-introduction.html

**Contents:**
- Table of contents
- 1 Introduction
- 1.1 Introduction
- 1.2 Contents
- 1.3 Scope and who this book is for
- 1.4 Bioconductor
- 1.5 Additional introductory resources
- 1.6 Feedback and suggestions
- 1.7 Appendix
  - References

This book provides reproducible examples and discussion on computational analysis workflows for spatial omics data using Bioconductor in R. The book contains chapters describing individual analysis steps as well as extended workflows, each with examples including R code and datasets. In some examples, R code is also integrated with Python tools.

Book chapters are organized into several parts:

Background: introduction and background on spatial omics, data representations, related R/Bioconductor infrastructure, and interoperability with Python

Sequencing-based platforms: analysis steps and workflows for data from sequencing-based platforms

Imaging-based platforms: analysis steps and workflows for data from imaging-based platforms

Platform-independent analyses: downstream analyses and workflows that are applicable to data from both types of platforms

Multiple-sample analyses: analyses and workflows applicable to datasets consisting of multiple samples (e.g. multiple tissue sections)

Cross-platform analyses: downstream analyses and workflows to integrate or combine information across platforms

Appendices: acknowledgments, related resources, and session information

The aim of this book is to demonstrate key principles of computational analysis workflows for spatial omics data through examples and discussion, including reproducible R code and a variety of datasets. We assume some familiarity with R programming and an understanding of the types of biological questions that single-cell and spatial omics can be used to answer. Previous experience with Bioconductor is not required.

The book covers both preprocessing and downstream analyses, so the starting point can be either raw spatial omics data, or processed spot/cell-level expression matrices and sets of spatial coordinates as the main inputs. Since preprocessing procedures vary from platform to platform, we cover some key examples only.

For most analysis steps, multiple methods are available to choose from. In general, we showcase methods that we have found to work well and are computationally scalable, with a preference for methods available through Bioconductor. The book is not intended to provide a comprehensive listing of all available methods.

The code examples will only include methods available as software packages from either Bioconductor or CRAN (in R) or PyPI (in Python). This restriction helps ensure long-term stability and maintainability, enables regular testing via the Bioconductor build system, and makes it easier for readers to adapt the examples to integrate new methods or build extended Bioconductor-based workflows. Methods available from GitHub are also discussed in the text, but are not included in the code examples.

Bioconductor is an “open source and open development” project providing a cohesive and flexible framework for rigorous and reproducible analyses of high-throughput genomic data in R (Carey 2025; Huber et al. 2015; Gentleman et al. 2004). Bioconductor provides access to more than 2,000 contributed R packages, as well as infrastructure maintained by the Bioconductor Core Team, providing a rich analysis environment for users.

A key strength of the Bioconductor framework is the modularity and open development philosophy. Packages are contributed by numerous research groups, with the Bioconductor Core Team coordinating the overall project and maintaining infrastructure, build testing, and development guidelines. Contributed packages use consistent data structures, enabling users to connect packages developed by different research groups to build analysis workflows that include the latest state-of-the-art methods. Bioconductor packages also include comprehensive documentation, including extended tutorials and package vignettes.

For readers who are new to R and/or Bioconductor, additional useful resources include:

The Orchestrating Single-Cell Analysis with Bioconductor (OSCA) online book (Amezquita et al. 2020), which contains comprehensive materials on analysis workflows for single-cell (non-spatial) data, as well as further introductory materials on R and Bioconductor.

R for Data Science (2e) (online book) provides an excellent introduction to R. Additional related books include Advanced R and ggplot2: Elegant Graphics for Data Analysis (3e).

Data Carpentry and Software Carpentry provide online lesson materials on scientific computing skills including R programming, Python programming, the Unix shell, and version control.

The R/Bioconductor Data Science Team at the Lieber Institute for Brain Development has a detailed guide of free resources and videos to learn more about R and Bioconductor, as well as YouTube videos, including some of the basics of Bioconductor and infrastructure for storing gene expression data, and a wide range of topics in genomics.

We welcome feedback, suggestions, and contributions from readers in the research community. These may be provided as GitHub issues for further discussion with the developers. Note that all methods used within code examples must be available as packages from either Bioconductor or CRAN (in R) or PyPI (in Python), as discussed above.

---

## 32 Differential colocalization – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/mult-diff-colocalization.html

**Contents:**
- Table of contents
- 32 Differential colocalization
- 32.1 Preamble
  - 32.1.1 Introduction
  - 32.1.2 Dependencies
  - 32.1.3 Load data
- 32.2 spicyR
- 32.3 spatialFDA
- 32.4 Appendix
  - References

In this section, we will explore tools to assess differential colocalization between conditions with the two packages spicyR and spatialFDA. Both packages are based the comparison of known spatial statistics functions implemented in the package spatstat.

For this example, we use a dataset on type I diabetes (T1D) (Damond et al. 2019). This dataset contains three conditions (non-diabetic, onset, and long-duration diabetes), several patients per condition, and several fields-of-view per patient. This hierarchical setup requires the modeler to account for correlation between fields-of-view, for example if they stem from the same patient. Such a setup can be modeled with mixed models (see below).

An assay-free version of the dataset is available through our OSF repository (used here to reduce runtime as the following analyses do not require assay data):

First, we show the functionality of spicyR. This package condenses the information of a spatial statistics curve to a scalar value and models this continuous value as the response in a linear (mixed) effects model (Canete et al. 2022).

By default, spicyR chooses the first level of the condition factor as the base, and the second as the comparison condition; we first refactor patient stages accordingly:

The results can be represented as a bubble plot using the signifPlot function.

Here, we can observe that the most significant relationship occurs between cytotoxic T cells (Tc) and the beta cells of the pancreas. Tc and beta cells appear to be significantly more co-localized in patients with onset diabetes compared to non-diabetic patients, indicated by the positive coefficient.

We can use spicyBoxPlot to examine a cell type-cell type relationship closely.

We can investigate individual images to ensure our results reflect biologically meaningful relationships. We can extract the individual co-localization metrics from the spicyTest object using the bind function.

We can then visualize the spatial relationship between a pair of cell types in the original image using the plotImage function.

The left image (L29) comes from a non-diabetic patient. We can see that beta and Tc cells appear to be dispersed, which is reflected in the co-localization metric.

The right image (O02) comes from a patient with early onset diabetes. We can see that beta and Tc cells are far more co-localized, with Tc cells even infiltrating the pancreatic islets in some cases.

spicyR can also be used with custom distance metrics and to perform survival analysis, which are outlined in the spicyR vignette.

The spatialFDA package computes spatial summaries as functions (e.g., Ripley’s \(K\) function) and compares them using tools from functional data analysis (FDA). We will consider the colocalization (spacing) of alpha cells in the islet and cytoxic T-cells, which are important in the destruction of islet cells in T1D (Damond et al. 2019).

This subchapter is adapted from the spatialFDA vignette.

The first important question is in what range we want to consider interactions. We provide a generalisation of a guideline for the maximum radius provided by Baddeley, Rubak, and Turner (2015), which suggests to not consider any radii beyond \(1/2\) of the bounding-circle radius of an image, as else effects at the border of a FOV become too extreme.

The histogram of all bounding-circle radii across all images and \(1/2\) of the smallest bin of this histogram as a heuristic are shown below.

We will consider a radius of \(50 \mu m\) to a) be below the heurstic of \(91 \mu m\) defined above, and b) consider shorter range interactions in our data. With a cell diameter of \(\sim 10 \mu m\), the rMax of \(50 \mu m\) results in interactions across 5 cell pairs.

Apart from the radius, we have to define some other parameters as well. Important are:

The parameters sample_id, image_id, condition are important for the statistical inference. All other parameters can be specified to achieve better results but there are defaults specified as well.

The convenience function crossSpatialInference first calculates the spatial statistics functions, and then compares these with a functional additive mixed model across all cell types in the selection (Baddeley, Rubak, and Turner 2015; Baddeley and Turner 2005; Scheipl, Staicu, and Greven 2015; Scheipl, Gertheiss, and Greven 2016; Goldsmith et al. 2024).

The result is a list of lists containing the results across all cell types:

Results for each cell type pair include the transformed functions (metricRes), the untransformed functions (metricResRaw), the design matrix used to fit the model (designmat), the actual functional model (mdl) and some QC metrics of the statistical inference (curveFittingQC):

We can plot the overall picture of the interactions by performing an \(F\)-test on all functional models and plotting both the \(p\)-value of the tests as well as the mean coefficient over the domain \(r\).

This plot highlights an increased co-localisation of T-cell types with pancreatic \(\alpha\) cells in Onset diabetes but not in Long-duration diabetes. This is an interesting overall finding and we will focus on the cell type pair \(\alpha\)-cytotoxic T cells in more detail below.

First, we will plot the functional box plot of the transformed spatial statistics functions (Sun and Genton 2011). Here, the black line indicates the median curve, the purple region is the 50% central region, and the red lines indicate outliers.

From these plots, we note that the functions from ‘Onset’ patients seem to qualitatively have a higher median curve than those from ‘Non-diabetic’ or ‘Long-duration’ patients.

Another exploratory technique is functional PCA (FPCA). FPCA is similar to standard PCA in that it decomposes the functional data into the main modes of variation. Here, we decompose the functional data into eigenfunctions and can plot the first two principal components as a biplot (Goldsmith et al. 2024).

From the FPCA, we note that the variability in curves from ‘Onset’ patients is larger than the other two groups.

Next, we will show how FDA can be used to make inferences from functional spatial summaries. We use a generalized additive mixed model with a functional response (Scheipl, Staicu, and Greven 2015; Scheipl, Gertheiss, and Greven 2016; Goldsmith et al. 2024). In such models, some parameters are functional and some are constants (see below).

With the functional GAM, we see not only the effect (e.g., increased colocalization of \(\alpha\) and cytotoxic T cells in ‘Onset’ patients compared to ‘Non-diabetic’ patients) but also the strength of the effect at each scale.

The Q-Q plot indicates a reasonable model fit, although not perfect.

In summary, we have seen that there is increased co-localisation of T-cell types to the pancreatic islets early in the disease and that this recruitment is absent later in the disease. This increased co-localisation in onset diabetes is happening at shorter scales around \(\alpha\) cells indicating that effects close to the pancreatic islets are more affected than those further away.

**Examples:**

Example 1 (unknown):
```unknown
library(osfr)
library(dplyr)
library(tidyr)
library(refund)
library(spicyR)
library(stringr)
library(ggplot2)
library(patchwork)
library(spatialFDA)
library(SpatialExperiment)
```

Example 2 (r):
```r
library(osfr)
library(dplyr)
library(tidyr)
library(refund)
library(spicyR)
library(stringr)
library(ggplot2)
library(patchwork)
library(spatialFDA)
library(SpatialExperiment)
```

Example 3 (r):
```r
library(osfr)
library(dplyr)
library(tidyr)
library(refund)
library(spicyR)
library(stringr)
library(ggplot2)
library(patchwork)
library(spatialFDA)
library(SpatialExperiment)
```

Example 4 (python):
```python
# load data from OSF repository (for smaller download)
osf_repo <- osf_retrieve_node("https://osf.io/5n4q3/")
osf_files <- osf_ls_files(osf_repo, 
    path="zzz", n_max=Inf,
    pattern="Damond_noAssays.rds")
dir.create(td <- tempfile())
foo <- osf_download(osf_files, path=td)

# read into R & subset patient IDs (to reduce runtime)
spe <- readRDS(file.path(td, list.files(td, ".rds")))
ids <- c(6089, 6180, 6126, 6134, 6228, 6414)
(spe <- spe[, spe$patient_id %in% ids])
```

Example 5 (r):
```r
# load data from OSF repository (for smaller download)
osf_repo <- osf_retrieve_node("https://osf.io/5n4q3/")
osf_files <- osf_ls_files(osf_repo, 
    path="zzz", n_max=Inf,
    pattern="Damond_noAssays.rds")
dir.create(td <- tempfile())
foo <- osf_download(osf_files, path=td)

# read into R & subset patient IDs (to reduce runtime)
spe <- readRDS(file.path(td, list.files(td, ".rds")))
ids <- c(6089, 6180, 6126, 6134, 6228, 6414)
(spe <- spe[, spe$patient_id %in% ids])
```

Example 6 (r):
```r
# load data from OSF repository (for smaller download)
osf_repo <- osf_retrieve_node("https://osf.io/5n4q3/")
osf_files <- osf_ls_files(osf_repo, 
    path="zzz", n_max=Inf,
    pattern="Damond_noAssays.rds")
dir.create(td <- tempfile())
foo <- osf_download(osf_files, path=td)

# read into R & subset patient IDs (to reduce runtime)
spe <- readRDS(file.path(td, list.files(td, ".rds")))
ids <- c(6089, 6180, 6126, 6134, 6228, 6414)
(spe <- spe[, spe$patient_id %in% ids])
```

Example 7 (python):
```python
##  class: SpatialExperiment 
##  dim: 38 881544 
##  metadata(0):
##  assays(0):
##  rownames(38): H3 SMA ... DNA1 DNA2
##  rowData names(6): channel metal ... antibody_clone full_name
##  colnames(881544): 138_1 138_2 ... 566_1171 566_1172
##  colData names(29): cell_id image_name ... patient_BMI sample_id
##  reducedDimNames(0):
##  mainExpName: Damond_2019_Pancreas_FULL_v1
##  altExpNames(0):
##  spatialCoords names(2) : x y
##  imgData names(0):
```

Example 8 (python):
```python
##  class: SpatialExperiment 
##  dim: 38 881544 
##  metadata(0):
##  assays(0):
##  rownames(38): H3 SMA ... DNA1 DNA2
##  rowData names(6): channel metal ... antibody_clone full_name
##  colnames(881544): 138_1 138_2 ... 566_1171 566_1172
##  colData names(29): cell_id image_name ... patient_BMI sample_id
##  reducedDimNames(0):
##  mainExpName: Damond_2019_Pancreas_FULL_v1
##  altExpNames(0):
##  spatialCoords names(2) : x y
##  imgData names(0):
```

Example 9 (unknown):
```unknown
stages <- c("Non-diabetic", "Onset", "Long-duration")
spe$patient_stage <- factor(spe$patient_stage, stages)
spe$cell_type <- factor(spe$cell_type)
```

Example 10 (r):
```r
stages <- c("Non-diabetic", "Onset", "Long-duration")
spe$patient_stage <- factor(spe$patient_stage, stages)
spe$cell_type <- factor(spe$cell_type)
```

Example 11 (r):
```r
stages <- c("Non-diabetic", "Onset", "Long-duration")
spe$patient_stage <- factor(spe$patient_stage, stages)
spe$cell_type <- factor(spe$cell_type)
```

Example 12 (unknown):
```unknown
# note: runtime ~5 min
spicyTestPair <- spicy(
    cells=spe, 
    condition="patient_stage", 
    imageID="image_name", 
    cellType="cell_type",
    window="square", 
    cores=4)
# extract most significant pairs
out <- topPairs(spicyTestPair, n=27)
head(out)
```

Example 13 (r):
```r
# note: runtime ~5 min
spicyTestPair <- spicy(
    cells=spe, 
    condition="patient_stage", 
    imageID="image_name", 
    cellType="cell_type",
    window="square", 
    cores=4)
# extract most significant pairs
out <- topPairs(spicyTestPair, n=27)
head(out)
```

Example 14 (r):
```r
# note: runtime ~5 min
spicyTestPair <- spicy(
    cells=spe, 
    condition="patient_stage", 
    imageID="image_name", 
    cellType="cell_type",
    window="square", 
    cores=4)
# extract most significant pairs
out <- topPairs(spicyTestPair, n=27)
head(out)
```

Example 15 (unknown):
```unknown
signifPlot(spicyTestPair)
```

Example 16 (r):
```r
signifPlot(spicyTestPair)
```

Example 17 (r):
```r
signifPlot(spicyTestPair)
```

Example 18 (unknown):
```unknown
spicyBoxPlot
```

Example 19 (unknown):
```unknown
spicyBoxPlot(spicyTestPair, from="Tc", to="beta")
```

Example 20 (r):
```r
spicyBoxPlot(spicyTestPair, from="Tc", to="beta")
```

Example 21 (r):
```r
spicyBoxPlot(spicyTestPair, from="Tc", to="beta")
```

Example 22 (python):
```python
# extract co-localization metrics
cd <- colData(spe) |>
    as.data.frame() |> 
    distinct(patient_id, patient_stage, image_name) |>
    dplyr::rename(imageID=image_name)
bind(spicyTest) |> 
    # merge with metadata
    merge(cd, by="imageID", all=FALSE) |>
    # select columns of interest
    select(c(imageID, Tc__beta, patient_id, patient_stage)) |>
    filter(imageID %in% c("L29", "O02", "E17", "G17"))
```

Example 23 (r):
```r
# extract co-localization metrics
cd <- colData(spe) |>
    as.data.frame() |> 
    distinct(patient_id, patient_stage, image_name) |>
    dplyr::rename(imageID=image_name)
bind(spicyTest) |> 
    # merge with metadata
    merge(cd, by="imageID", all=FALSE) |>
    # select columns of interest
    select(c(imageID, Tc__beta, patient_id, patient_stage)) |>
    filter(imageID %in% c("L29", "O02", "E17", "G17"))
```

Example 24 (r):
```r
# extract co-localization metrics
cd <- colData(spe) |>
    as.data.frame() |> 
    distinct(patient_id, patient_stage, image_name) |>
    dplyr::rename(imageID=image_name)
bind(spicyTest) |> 
    # merge with metadata
    merge(cd, by="imageID", all=FALSE) |>
    # select columns of interest
    select(c(imageID, Tc__beta, patient_id, patient_stage)) |>
    filter(imageID %in% c("L29", "O02", "E17", "G17"))
```

Example 25 (unknown):
```unknown
spe$cellType <- spe$cell_type # bug? setting 'cellType' doesn't work
lapply(c("L29", "O02"), \(i) {
    plotImage(spe, 
        imageToPlot=i, 
        imageID="image_name",
        from="Tc", to="beta") 
}) |>
    wrap_plots(nrow=1) &
    coord_equal()
```

Example 26 (r):
```r
spe$cellType <- spe$cell_type # bug? setting 'cellType' doesn't work
lapply(c("L29", "O02"), \(i) {
    plotImage(spe, 
        imageToPlot=i, 
        imageID="image_name",
        from="Tc", to="beta") 
}) |>
    wrap_plots(nrow=1) &
    coord_equal()
```

Example 27 (r):
```r
spe$cellType <- spe$cell_type # bug? setting 'cellType' doesn't work
lapply(c("L29", "O02"), \(i) {
    plotImage(spe, 
        imageToPlot=i, 
        imageID="image_name",
        from="Tc", to="beta") 
}) |>
    wrap_plots(nrow=1) &
    coord_equal()
```

Example 28 (unknown):
```unknown
rMaxHeuristic(spe, subsetby="image_number", marks="cell_type")
```

Example 29 (r):
```r
rMaxHeuristic(spe, subsetby="image_number", marks="cell_type")
```

Example 30 (r):
```r
rMaxHeuristic(spe, subsetby="image_number", marks="cell_type")
```

Example 31 (unknown):
```unknown
transformation
```

Example 32 (unknown):
```unknown
sample_id, image_id, condition
```

Example 33 (unknown):
```unknown
# relevel to have non-diabetic as the reference category
spe$patient_stage <- relevel(factor(spe$patient_stage), "Non-diabetic")

# run the spatial statistics inference
resLs <- crossSpatialInference(
    spe, 
    selection=c("alpha", "Tc", "Th"),
    fun="Gcross", 
    marks="cell_type",
    rSeq=seq(0, 50, l=50), 
    correction="rs",
    transformation="Fisher",
    eps=1e-3,
    delta="minNnDist",
    family=mgcv::scat(link="log"),
    sample_id="patient_id",
    image_id="image_name", 
    condition="patient_stage",
    algorithm="bam")
```

Example 34 (r):
```r
# relevel to have non-diabetic as the reference category
spe$patient_stage <- relevel(factor(spe$patient_stage), "Non-diabetic")

# run the spatial statistics inference
resLs <- crossSpatialInference(
    spe, 
    selection=c("alpha", "Tc", "Th"),
    fun="Gcross", 
    marks="cell_type",
    rSeq=seq(0, 50, l=50), 
    correction="rs",
    transformation="Fisher",
    eps=1e-3,
    delta="minNnDist",
    family=mgcv::scat(link="log"),
    sample_id="patient_id",
    image_id="image_name", 
    condition="patient_stage",
    algorithm="bam")
```

Example 35 (r):
```r
# relevel to have non-diabetic as the reference category
spe$patient_stage <- relevel(factor(spe$patient_stage), "Non-diabetic")

# run the spatial statistics inference
resLs <- crossSpatialInference(
    spe, 
    selection=c("alpha", "Tc", "Th"),
    fun="Gcross", 
    marks="cell_type",
    rSeq=seq(0, 50, l=50), 
    correction="rs",
    transformation="Fisher",
    eps=1e-3,
    delta="minNnDist",
    family=mgcv::scat(link="log"),
    sample_id="patient_id",
    image_id="image_name", 
    condition="patient_stage",
    algorithm="bam")
```

Example 36 (python):
```python
##  Calculating Gcross from alpha to alpha
```

Example 37 (python):
```python
##  Calculating Gcross from alpha to alpha
```

Example 38 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 39 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 40 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.910514581964885
```

Example 41 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.910514581964885
```

Example 42 (python):
```python
##  Calculating Gcross from Tc to alpha
```

Example 43 (python):
```python
##  Calculating Gcross from Tc to alpha
```

Example 44 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 45 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 46 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.514980889022714
```

Example 47 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.514980889022714
```

Example 48 (python):
```python
##  Calculating Gcross from Th to alpha
```

Example 49 (python):
```python
##  Calculating Gcross from Th to alpha
```

Example 50 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 51 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 52 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.478464508357489
```

Example 53 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.478464508357489
```

Example 54 (python):
```python
##  Calculating Gcross from alpha to Tc
```

Example 55 (python):
```python
##  Calculating Gcross from alpha to Tc
```

Example 56 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 57 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 58 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.691959508249766
```

Example 59 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.691959508249766
```

Example 60 (python):
```python
##  Calculating Gcross from Tc to Tc
```

Example 61 (python):
```python
##  Calculating Gcross from Tc to Tc
```

Example 62 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 63 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 64 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.599423936617776
```

Example 65 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.599423936617776
```

Example 66 (python):
```python
##  Calculating Gcross from Th to Tc
```

Example 67 (python):
```python
##  Calculating Gcross from Th to Tc
```

Example 68 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 69 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 70 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.556784779705318
```

Example 71 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.556784779705318
```

Example 72 (python):
```python
##  Calculating Gcross from alpha to Th
```

Example 73 (python):
```python
##  Calculating Gcross from alpha to Th
```

Example 74 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 75 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 76 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.584298934080356
```

Example 77 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.584298934080356
```

Example 78 (python):
```python
##  Calculating Gcross from Tc to Th
```

Example 79 (python):
```python
##  Calculating Gcross from Tc to Th
```

Example 80 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 81 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 82 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.577462849212877
```

Example 83 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.577462849212877
```

Example 84 (python):
```python
##  Calculating Gcross from Th to Th
```

Example 85 (python):
```python
##  Calculating Gcross from Th to Th
```

Example 86 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 87 (unknown):
```unknown
##  Creating design matrix with Non-diabetic as reference
```

Example 88 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.354480025141565
```

Example 89 (unknown):
```unknown
##  The adjusted R-squared of the model is 0.354480025141565
```

Example 90 (unknown):
```unknown
crossSpatialInference
```

Example 91 (unknown):
```unknown
# list with one element per cell type
names(resLs)
```

Example 92 (r):
```r
# list with one element per cell type
names(resLs)
```

Example 93 (r):
```r
# list with one element per cell type
names(resLs)
```

Example 94 (unknown):
```unknown
##  [1] "alpha_alpha" "Tc_alpha"    "Th_alpha"    "alpha_Tc"    "Tc_Tc"      
##  [6] "Th_Tc"       "alpha_Th"    "Tc_Th"       "Th_Th"
```

Example 95 (unknown):
```unknown
##  [1] "alpha_alpha" "Tc_alpha"    "Th_alpha"    "alpha_Tc"    "Tc_Tc"      
##  [6] "Th_Tc"       "alpha_Th"    "Tc_Th"       "Th_Th"
```

Example 96 (unknown):
```unknown
metricResRaw
```

Example 97 (unknown):
```unknown
curveFittingQC
```

Example 98 (unknown):
```unknown
# list of results for first cell type
names(resLs[[1]])
```

Example 99 (r):
```r
# list of results for first cell type
names(resLs[[1]])
```

Example 100 (r):
```r
# list of results for first cell type
names(resLs[[1]])
```

Example 101 (unknown):
```unknown
##  [1] "metricRes"      "designmat"      "mdl"            "curveFittingQC"
```

Example 102 (unknown):
```unknown
##  [1] "metricRes"      "designmat"      "mdl"            "curveFittingQC"
```

Example 103 (unknown):
```unknown
coefs <- c(
    "Onset"="conditionOnset(x)", 
    "Long-Duration"="conditionLong_duration(x)")
plotCrossHeatmap(resLs, 
    coefficientsToPlot=coefs, QCThreshold=0, QCMetric="medianMinIntensity") + 
    guides(shape="none") + facet_wrap(~factor(coefficient, coefs, names(coefs)))
```

Example 104 (r):
```r
coefs <- c(
    "Onset"="conditionOnset(x)", 
    "Long-Duration"="conditionLong_duration(x)")
plotCrossHeatmap(resLs, 
    coefficientsToPlot=coefs, QCThreshold=0, QCMetric="medianMinIntensity") + 
    guides(shape="none") + facet_wrap(~factor(coefficient, coefs, names(coefs)))
```

Example 105 (r):
```r
coefs <- c(
    "Onset"="conditionOnset(x)", 
    "Long-Duration"="conditionLong_duration(x)")
plotCrossHeatmap(resLs, 
    coefficientsToPlot=coefs, QCThreshold=0, QCMetric="medianMinIntensity") + 
    guides(shape="none") + facet_wrap(~factor(coefficient, coefs, names(coefs)))
```

Example 106 (unknown):
```unknown
# extract the metric dataframe
res <- resLs$alpha_Tc
metricRes <- res$metricRes

# make unique identifiers
metricRes$ID <- with(metricRes, paste(sep="x", 
    patient_stage, patient_id, image_name))

# functional boxplot of spatial statistics curves
collector <- plotFbPlot(metricRes, "r", "rs", "patient_stage")
```

Example 107 (r):
```r
# extract the metric dataframe
res <- resLs$alpha_Tc
metricRes <- res$metricRes

# make unique identifiers
metricRes$ID <- with(metricRes, paste(sep="x", 
    patient_stage, patient_id, image_name))

# functional boxplot of spatial statistics curves
collector <- plotFbPlot(metricRes, "r", "rs", "patient_stage")
```

Example 108 (r):
```r
# extract the metric dataframe
res <- resLs$alpha_Tc
metricRes <- res$metricRes

# make unique identifiers
metricRes$ID <- with(metricRes, paste(sep="x", 
    patient_stage, patient_id, image_name))

# functional boxplot of spatial statistics curves
collector <- plotFbPlot(metricRes, "r", "rs", "patient_stage")
```

Example 109 (python):
```python
# prepare 'data.frame' from 'calcMetricRes' 
# to be in the correct format for FDA
dat <- prepData(metricRes, "r", "rs")

# create meta info of the IDs
splitData <- dat$ID |> 
    str_replace("-","_") |> 
    str_split_fixed("x", 3) |> 
    data.frame(stringsAsFactors=TRUE) |> 
    setNames(c("condition", "patient_id", "imageId")) |> 
    mutate(condition=relevel(condition,"Non_diabetic"))

dat <- cbind(dat, splitData) # join with results
dat <- drop_na(dat)          # drop rows with NA

# calculate FPCA & visualize biplot
pca <- functionalPCA(dat=dat, r=unique(metricRes$r), pve=0.995)
plotFpca(dat=dat, res=pca, colourby="condition") + labs(color="condition")
```

Example 110 (r):
```r
# prepare 'data.frame' from 'calcMetricRes' 
# to be in the correct format for FDA
dat <- prepData(metricRes, "r", "rs")

# create meta info of the IDs
splitData <- dat$ID |> 
    str_replace("-","_") |> 
    str_split_fixed("x", 3) |> 
    data.frame(stringsAsFactors=TRUE) |> 
    setNames(c("condition", "patient_id", "imageId")) |> 
    mutate(condition=relevel(condition,"Non_diabetic"))

dat <- cbind(dat, splitData) # join with results
dat <- drop_na(dat)          # drop rows with NA

# calculate FPCA & visualize biplot
pca <- functionalPCA(dat=dat, r=unique(metricRes$r), pve=0.995)
plotFpca(dat=dat, res=pca, colourby="condition") + labs(color="condition")
```

Example 111 (r):
```r
# prepare 'data.frame' from 'calcMetricRes' 
# to be in the correct format for FDA
dat <- prepData(metricRes, "r", "rs")

# create meta info of the IDs
splitData <- dat$ID |> 
    str_replace("-","_") |> 
    str_split_fixed("x", 3) |> 
    data.frame(stringsAsFactors=TRUE) |> 
    setNames(c("condition", "patient_id", "imageId")) |> 
    mutate(condition=relevel(condition,"Non_diabetic"))

dat <- cbind(dat, splitData) # join with results
dat <- drop_na(dat)          # drop rows with NA

# calculate FPCA & visualize biplot
pca <- functionalPCA(dat=dat, r=unique(metricRes$r), pve=0.995)
plotFpca(dat=dat, res=pca, colourby="condition") + labs(color="condition")
```

Example 112 (unknown):
```unknown
summary(mdl <- res$mdl)
```

Example 113 (r):
```r
summary(mdl <- res$mdl)
```

Example 114 (r):
```r
summary(mdl <- res$mdl)
```

Example 115 (unknown):
```unknown
##  
##  Family: Scaled t(3,0.101) 
##  Link function: log 
##  
##  Formula:
##  Y ~ conditionOnset + conditionLong_duration + s(patient_id, bs = "re")
##  <environment: 0x561e328d4198>
##  
##  Constant coefficients:
##              Estimate Std. Error t value Pr(>|t|)    
##  (Intercept)  -1.7715     0.1772  -9.995   <2e-16 ***
##  ---
##  Signif. codes:  0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
##  
##  Smooth terms & functional coefficients:
##                               edf Ref.df      F  p-value    
##  Intercept(x)              17.711 19.000 61.951  < 2e-16 ***
##  conditionOnset(x)          3.011  3.195  7.251 0.000129 ***
##  conditionLong_duration(x)  1.000  1.000  0.076 0.783119    
##  s(patient_id)             11.676 27.000 31.368  < 2e-16 ***
##  ---
##  Signif. codes:  0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
##  
##  R-sq.(adj) =  0.692   Deviance explained =   57%
##  fREML score =  22081  Scale est. = 1         n = 13992 (318 x 44)
```

Example 116 (unknown):
```unknown
##  
##  Family: Scaled t(3,0.101) 
##  Link function: log 
##  
##  Formula:
##  Y ~ conditionOnset + conditionLong_duration + s(patient_id, bs = "re")
##  <environment: 0x561e328d4198>
##  
##  Constant coefficients:
##              Estimate Std. Error t value Pr(>|t|)    
##  (Intercept)  -1.7715     0.1772  -9.995   <2e-16 ***
##  ---
##  Signif. codes:  0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
##  
##  Smooth terms & functional coefficients:
##                               edf Ref.df      F  p-value    
##  Intercept(x)              17.711 19.000 61.951  < 2e-16 ***
##  conditionOnset(x)          3.011  3.195  7.251 0.000129 ***
##  conditionLong_duration(x)  1.000  1.000  0.076 0.783119    
##  s(patient_id)             11.676 27.000 31.368  < 2e-16 ***
##  ---
##  Signif. codes:  0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
##  
##  R-sq.(adj) =  0.692   Deviance explained =   57%
##  fREML score =  22081  Scale est. = 1         n = 13992 (318 x 44)
```

Example 117 (unknown):
```unknown
mm <- res$designmat
lapply(colnames(mm), \(x) {
    i <- mdl$coefficients[[1]] 
    plotMdl(mdl, predictor=x, shift=i)
}) |> wrap_plots(nrow=3, axes="collect")
```

Example 118 (r):
```r
mm <- res$designmat
lapply(colnames(mm), \(x) {
    i <- mdl$coefficients[[1]] 
    plotMdl(mdl, predictor=x, shift=i)
}) |> wrap_plots(nrow=3, axes="collect")
```

Example 119 (r):
```r
mm <- res$designmat
lapply(colnames(mm), \(x) {
    i <- mdl$coefficients[[1]] 
    plotMdl(mdl, predictor=x, shift=i)
}) |> wrap_plots(nrow=3, axes="collect")
```

Example 120 (unknown):
```unknown
##  using seWithMean for  s(x.vec) .
##  using seWithMean for  s(x.vec) .
##  using seWithMean for  s(x.vec) .
```

Example 121 (unknown):
```unknown
##  using seWithMean for  s(x.vec) .
##  using seWithMean for  s(x.vec) .
##  using seWithMean for  s(x.vec) .
```

Example 122 (unknown):
```unknown
res <- mdl$residuals
qqnorm(res, pch=16)
qqline(res, col="red")
```

Example 123 (r):
```r
res <- mdl$residuals
qqnorm(res, pch=16)
qqline(res, col="red")
```

Example 124 (r):
```r
res <- mdl$residuals
qqnorm(res, pch=16)
qqline(res, col="red")
```

---

## 19 Intermediate processing – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/img-intermediate-processing.html

**Contents:**
- Table of contents
- 19 Intermediate processing
- 19.1 Preamble
  - 19.1.1 Introduction
  - 19.1.2 Dependencies
- 19.2 Normalization
- 19.3 Feature selection
- 19.4 Dimension Reduction
- 19.5 Clustering
- 19.6 Visualization
- 19.7 Appendix
  - Save data
  - References

In this demo, we will continue processing the Xenium dataset from a human breast cancer biopsy section collected by Janesick et al. (2023), which has already undergone quality control and minimal filtering; see Chapter 18. The processing steps carried out here – namely, normalization, dimension reduction, and clustering – lay the foundating for a variety of downstream analysis tasks that will be covered in the next chapters. Here, we will run standard non-spatial and spatially-aware approaches; for a more comprehensive overview of methodology and tools, see Chapter 25 on dimension reduction and Chapter 26 on clustering.

Before getting started, we will retrieve the authors’ cell type labels, which were obtained by transferring scFFPE-seq annotations (supervised); these comprise 20 subpopulations.

Library size-based normalization, as typically used for scRNA-seq data, has been shown to be problematic for ST data, especially so for targeted panels underlying current commercial imaging-based ST platforms (Atta et al. 2024; Bhuva et al. 2024). For lack of a better approach, we here use standard log-library size normalization. We caution readers, however, to keep an eye out in the literature for attempts to provide a better strategy.

At this stage, we would typically perform selection of (e.g., highly variable) features; see Chapter 11. The dataset at hand, however, is targeted and relatively low-plex, so that features have already been selected by design (e.g., different targets will be included in immuno-oncology and neuroscience panels).

As a baseline, we will perform principal component analysis (PCA), which underlies many standard scRNA-seq analysis pipelines, such as (spatially unaware) graph-based clustering based on a shared nearest neighbor (SNN) graph and the Leiden or Louvain algorithm for community detection.

For comparison, we will also perform spatially-aware dimension reduction with BANKSY (Singhal et al. 2024); see Chapter 25.

To not confuse different types of PCs, we rename reducedDims to end in _sp and _tx for spatially aware and unaware results, respectively.

Here, we perform standard graph-based clustering by (i) constructing a shared nearest neighbor (SNN) graph and (ii) using the Leiden algorithm for community detection. By basing the SNN graph on standard and BANKSY PCs, respectively, we can obtain non-spatial as well as spatially aware assignments:

Let’s visualize the assignment obtains from non-spatial and spatially aware clustering:

**Examples:**

Example 1 (python):
```python
library(scran)
library(scater)
library(igraph)
library(Banksy)
library(ggplot2)
library(ggspavis)
library(patchwork)
library(OSTA.data)
library(SpatialExperiment)
# set seed for random number generation
# in order to make results reproducible
set.seed(20000229)
# load data from preceding 
# chapter (post quality control)
(spe <- readRDS("img-spe_qc.rds"))
```

Example 2 (r):
```r
library(scran)
library(scater)
library(igraph)
library(Banksy)
library(ggplot2)
library(ggspavis)
library(patchwork)
library(OSTA.data)
library(SpatialExperiment)
# set seed for random number generation
# in order to make results reproducible
set.seed(20000229)
# load data from preceding 
# chapter (post quality control)
(spe <- readRDS("img-spe_qc.rds"))
```

Example 3 (r):
```r
library(scran)
library(scater)
library(igraph)
library(Banksy)
library(ggplot2)
library(ggspavis)
library(patchwork)
library(OSTA.data)
library(SpatialExperiment)
# set seed for random number generation
# in order to make results reproducible
set.seed(20000229)
# load data from preceding 
# chapter (post quality control)
(spe <- readRDS("img-spe_qc.rds"))
```

Example 4 (python):
```python
##  class: SpatialExperiment 
##  dim: 313 140268 
##  metadata(0):
##  assays(1): counts
##  rownames(313): ABCC11 ACTA2 ... ZEB2 ZNF562
##  rowData names(3): ID Symbol Type
##  colnames(140268): 2 3 ... 167779 167780
##  colData names(12): cell_id transcript_counts ... detected total
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : x_centroid y_centroid
##  imgData names(1): sample_id
```

Example 5 (python):
```python
##  class: SpatialExperiment 
##  dim: 313 140268 
##  metadata(0):
##  assays(1): counts
##  rownames(313): ABCC11 ACTA2 ... ZEB2 ZNF562
##  rowData names(3): ID Symbol Type
##  colnames(140268): 2 3 ... 167779 167780
##  colData names(12): cell_id transcript_counts ... detected total
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : x_centroid y_centroid
##  imgData names(1): sample_id
```

Example 6 (python):
```python
# get annotations from 'BiocFileCache'
# (data has been retrieved already)
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, "annotation.csv", exdir=td)
df <- read.csv(list.files(td, full.names=TRUE))
# add annotations as cell metadata
cs <- match(spe$cell_id, df$Barcode)
spe$Label <- df$Annotation[cs]
```

Example 7 (r):
```r
# get annotations from 'BiocFileCache'
# (data has been retrieved already)
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, "annotation.csv", exdir=td)
df <- read.csv(list.files(td, full.names=TRUE))
# add annotations as cell metadata
cs <- match(spe$cell_id, df$Barcode)
spe$Label <- df$Annotation[cs]
```

Example 8 (r):
```r
# get annotations from 'BiocFileCache'
# (data has been retrieved already)
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, "annotation.csv", exdir=td)
df <- read.csv(list.files(td, full.names=TRUE))
# add annotations as cell metadata
cs <- match(spe$cell_id, df$Barcode)
spe$Label <- df$Annotation[cs]
```

Example 9 (unknown):
```unknown
spe <- logNormCounts(spe)
```

Example 10 (r):
```r
spe <- logNormCounts(spe)
```

Example 11 (r):
```r
spe <- logNormCounts(spe)
```

Example 12 (unknown):
```unknown
spe <- runPCA(spe, ncomponents=20)
```

Example 13 (r):
```r
spe <- runPCA(spe, ncomponents=20)
```

Example 14 (r):
```r
spe <- runPCA(spe, ncomponents=20)
```

Example 15 (unknown):
```unknown
spe <- computeBanksy(spe, assay_name="logcounts")
spe <- runBanksyPCA(spe, npcs=20, lambda=0.2)
```

Example 16 (r):
```r
spe <- computeBanksy(spe, assay_name="logcounts")
spe <- runBanksyPCA(spe, npcs=20, lambda=0.2)
```

Example 17 (r):
```r
spe <- computeBanksy(spe, assay_name="logcounts")
spe <- runBanksyPCA(spe, npcs=20, lambda=0.2)
```

Example 18 (unknown):
```unknown
reducedDims
```

Example 19 (unknown):
```unknown
reducedDimNames(spe) <- c("PCA_tx", "PCA_sp")
```

Example 20 (r):
```r
reducedDimNames(spe) <- c("PCA_tx", "PCA_sp")
```

Example 21 (r):
```r
reducedDimNames(spe) <- c("PCA_tx", "PCA_sp")
```

Example 22 (unknown):
```unknown
pcs <- c(Leiden="PCA_tx", Banksy="PCA_sp")
for (. in names(pcs)) {
    # build cellular shared nearest-neighbor (SNN) graph
    g <- buildSNNGraph(spe, use.dimred=pcs[.], type="jaccard", k=20)
    # cluster using Leiden community detection algorithm
    k <- cluster_leiden(g, objective_function="modularity", resolution=0.8)
    spe[[.]] <- factor(k$membership)
}
```

Example 23 (r):
```r
pcs <- c(Leiden="PCA_tx", Banksy="PCA_sp")
for (. in names(pcs)) {
    # build cellular shared nearest-neighbor (SNN) graph
    g <- buildSNNGraph(spe, use.dimred=pcs[.], type="jaccard", k=20)
    # cluster using Leiden community detection algorithm
    k <- cluster_leiden(g, objective_function="modularity", resolution=0.8)
    spe[[.]] <- factor(k$membership)
}
```

Example 24 (r):
```r
pcs <- c(Leiden="PCA_tx", Banksy="PCA_sp")
for (. in names(pcs)) {
    # build cellular shared nearest-neighbor (SNN) graph
    g <- buildSNNGraph(spe, use.dimred=pcs[.], type="jaccard", k=20)
    # cluster using Leiden community detection algorithm
    k <- cluster_leiden(g, objective_function="modularity", resolution=0.8)
    spe[[.]] <- factor(k$membership)
}
```

Example 25 (unknown):
```unknown
spe$in_tissue <- 1; spe$x_centroid <- spe$y_centroid <- NULL
lapply(c("Label", "Leiden", "Banksy"), \(.) {
  plotCoords(spe, annotate=., point_size = 0.1)
}) |>
    wrap_plots(nrow=1) &
    theme(legend.key.size=unit(0, "lines")) &
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 26 (r):
```r
spe$in_tissue <- 1; spe$x_centroid <- spe$y_centroid <- NULL
lapply(c("Label", "Leiden", "Banksy"), \(.) {
  plotCoords(spe, annotate=., point_size = 0.1)
}) |>
    wrap_plots(nrow=1) &
    theme(legend.key.size=unit(0, "lines")) &
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 27 (r):
```r
spe$in_tissue <- 1; spe$x_centroid <- spe$y_centroid <- NULL
lapply(c("Label", "Leiden", "Banksy"), \(.) {
  plotCoords(spe, annotate=., point_size = 0.1)
}) |>
    wrap_plots(nrow=1) &
    theme(legend.key.size=unit(0, "lines")) &
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 28 (unknown):
```unknown
colLabels(spe) <- spe$Banksy
saveRDS(spe, "img-spe_cl.rds")
```

Example 29 (r):
```r
colLabels(spe) <- spe$Banksy
saveRDS(spe, "img-spe_cl.rds")
```

Example 30 (r):
```r
colLabels(spe) <- spe$Banksy
saveRDS(spe, "img-spe_cl.rds")
```

---

## Appendix C — Session information – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/apx-session-info.html

**Contents:**
- Table of contents
- Appendix C — Session information
- Session info

Session information from the current build of the book.

**Examples:**

Example 1 (unknown):
```unknown
sessioninfo::session_info(
  installed.packages()[, "Package"], 
  include_base = TRUE
)
```

Example 2 (r):
```r
sessioninfo::session_info(
  installed.packages()[, "Package"], 
  include_base = TRUE
)
```

Example 3 (r):
```r
sessioninfo::session_info(
  installed.packages()[, "Package"], 
  include_base = TRUE
)
```

Example 4 (python):
```python
##  ─ Session info ────────────────────────────────────────────────────────────
##   setting  value
##   version  R version 4.5.1 (2025-06-13)
##   os       Ubuntu 24.04.3 LTS
##   system   x86_64, linux-gnu
##   ui       X11
##   language (EN)
##   collate  C
##   ctype    en_US.UTF-8
##   tz       Etc/UTC
##   date     2025-10-25
##   pandoc   3.8.1 @ /usr/bin/ (via rmarkdown)
##   quarto   1.7.32 @ /usr/local/bin/quarto
##  
##  ─ Packages ────────────────────────────────────────────────────────────────
##   package                  * version    date (UTC) lib source
##   abind                      1.4-8      2024-09-12 [2] RSPM (R 4.5.0)
##   ALL                        1.51.0     2025-04-17 [2] Bioconductor 3.22 (R 4.5.0)
##   annotate                   1.87.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   AnnotationDbi              1.71.2     2025-10-14 [2] Bioconductor 3.22 (R 4.5.1)
##   AnnotationHub              3.99.6     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   ape                        5.8-1      2024-12-16 [2] RSPM (R 4.5.0)
##   aplot                      0.2.9      2025-09-12 [2] RSPM (R 4.5.0)
##   aricode                    1.0.3      2023-10-20 [2] RSPM (R 4.5.0)
##   arrow                      21.0.0.1   2025-08-18 [2] RSPM (R 4.5.0)
##   ash                        1.0-15     2015-09-01 [2] RSPM (R 4.5.0)
##   askpass                    1.2.1      2024-10-04 [2] RSPM (R 4.5.0)
##   assertthat                 0.2.1      2019-03-21 [2] RSPM (R 4.5.0)
##   assorthead                 1.3.13     2025-10-17 [2] Bioconductor 3.22 (R 4.5.1)
##   attempt                    0.3.1      2020-05-03 [2] RSPM (R 4.5.0)
##   AUCell                     1.31.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   babelgene                  22.9       2022-09-29 [2] RSPM (R 4.5.0)
##   backports                  1.5.0      2024-05-23 [2] RSPM (R 4.5.0)
##   Banksy                     1.5.10     2025-10-16 [2] Bioconductor 3.22 (R 4.5.1)
##   base                     * 4.5.1      2025-10-02 [3] local
##   base64enc                  0.1-3      2015-07-28 [2] RSPM (R 4.5.0)
##   basilisk                   1.21.5     2025-05-20 [2] Bioconductor 3.22 (R 4.5.0)
##   BayesSpace                 1.19.5     2025-10-23 [2] Bioconductor 3.22 (R 4.5.1)
##   bdsmatrix                  1.3-7      2024-03-02 [2] RSPM (R 4.5.0)
##   beachmat                   2.25.5     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   beeswarm                   0.4.0      2021-06-01 [2] RSPM (R 4.5.0)
##   benchmarkme                1.0.8      2022-06-12 [2] RSPM (R 4.5.0)
##   benchmarkmeData            1.0.4      2020-04-23 [2] RSPM (R 4.5.0)
##   BH                         1.87.0-1   2024-12-17 [2] RSPM (R 4.5.0)
##   Biobase                    2.69.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocBaseUtils              1.11.2     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocFileCache              2.99.6     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocGenerics               0.55.4     2025-10-17 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocIO                     1.19.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   biocmake                   1.1.4      2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocManager                1.30.26    2025-06-05 [2] CRAN (R 4.5.1)
##   BiocNeighbors              2.3.1      2025-05-25 [2] Bioconductor 3.22 (R 4.5.0)
##   BiocParallel               1.43.4     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocPkgTools               1.27.12    2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocSingular               1.25.1     2025-10-24 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocStyle                  2.37.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocVersion                3.22.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   biocViews                  1.77.4     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   Biostrings                 2.77.2     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   bit                        4.6.0      2025-03-06 [2] RSPM (R 4.5.0)
##   bit64                      4.6.0-1    2025-01-16 [2] RSPM (R 4.5.0)
##   bitops                     1.0-9      2024-10-03 [2] RSPM (R 4.5.0)
##   blob                       1.2.4      2023-03-17 [2] RSPM (R 4.5.0)
##   bluster                    1.19.1     2025-10-23 [2] Bioconductor 3.22 (R 4.5.1)
##   bookdown                   0.45       2025-10-03 [2] RSPM (R 4.5.0)
##   boot                       1.3-32     2025-08-29 [2] RSPM (R 4.5.0)
##   brew                       1.0-10     2023-12-16 [2] RSPM (R 4.5.0)
##   brio                       1.1.5      2024-04-24 [2] RSPM (R 4.5.0)
##   BRISC                      1.0.6      2024-10-02 [2] RSPM (R 4.5.0)
##   broom                      1.0.10     2025-09-13 [2] RSPM (R 4.5.0)
##   bslib                      0.9.0      2025-01-30 [2] RSPM (R 4.5.0)
##   BumpyMatrix                1.17.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   cachem                     1.1.0      2024-05-16 [2] RSPM (R 4.5.0)
##   Cairo                      1.6-5      2025-08-20 [2] RSPM (R 4.5.0)
##   callr                      3.7.6      2024-03-25 [2] RSPM (R 4.5.0)
##   car                        3.1-3      2024-09-27 [2] RSPM (R 4.5.0)
##   carData                    3.0-5      2022-01-06 [2] RSPM (R 4.5.0)
##   CARDspa                    1.1.0      2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   caTools                    1.18.3     2024-09-04 [2] RSPM (R 4.5.0)
##   CCPlotR                    1.7.0      2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   circlize                   0.4.16     2024-02-20 [2] RSPM (R 4.5.0)
##   class                      7.3-23     2025-01-01 [3] CRAN (R 4.5.1)
##   ClassifyR                  3.13.8     2025-10-08 [2] Bioconductor 3.22 (R 4.5.1)
##   classInt                   0.4-11     2025-01-08 [2] RSPM (R 4.5.0)
##   cli                        3.6.5      2025-04-23 [2] RSPM (R 4.5.0)
##   clipr                      0.8.0      2022-02-22 [2] RSPM (R 4.5.0)
##   clue                       0.3-66     2024-11-13 [2] RSPM (R 4.5.0)
##   cluster                    2.1.8.1    2025-03-12 [3] CRAN (R 4.5.1)
##   coda                       0.19-4.1   2024-01-31 [2] RSPM (R 4.5.0)
##   codetools                  0.2-20     2024-03-31 [3] CRAN (R 4.5.1)
##   colorRamps                 2.3.4      2024-03-07 [2] RSPM (R 4.5.0)
##   colorspace                 2.1-2      2025-09-22 [2] RSPM (R 4.5.0)
##   commonmark                 2.0.0      2025-07-07 [2] RSPM (R 4.5.0)
##   compiler                   4.5.1      2025-10-02 [3] local
##   ComplexHeatmap             2.25.2     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   concaveman                 1.2.0      2025-10-06 [2] RSPM (R 4.5.0)
##   config                     0.3.2      2023-08-30 [2] RSPM (R 4.5.0)
##   ConsensusClusterPlus       1.73.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   corrplot                   0.95       2024-10-14 [2] RSPM (R 4.5.0)
##   cowplot                    1.2.0      2025-07-07 [2] RSPM (R 4.5.0)
##   coxme                      2.2-22     2024-08-23 [2] RSPM (R 4.5.0)
##   cpp11                      0.5.2      2025-03-03 [2] RSPM (R 4.5.0)
##   crayon                     1.5.3      2024-06-20 [2] RSPM (R 4.5.0)
##   credentials                2.0.3      2025-09-12 [2] RSPM (R 4.5.0)
##   crosstalk                  1.2.2      2025-08-26 [2] RSPM (R 4.5.0)
##   crul                       1.6.0      2025-07-23 [2] RSPM (R 4.5.0)
##   curl                       7.0.0      2025-08-19 [2] RSPM (R 4.5.0)
##   cytolib                    2.21.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   cytomapper                 1.21.1     2025-10-15 [2] Bioconductor 3.22 (R 4.5.1)
##   data.table                 1.17.8     2025-07-10 [2] RSPM (R 4.5.0)
##   datasets                 * 4.5.1      2025-10-02 [3] local
##   DBI                        1.2.3      2024-06-02 [2] RSPM (R 4.5.0)
##   dbplyr                     2.5.1      2025-09-10 [2] RSPM (R 4.5.0)
##   dbscan                     1.2.3      2025-08-20 [2] RSPM (R 4.5.0)
##   dcanr                      1.25.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   DelayedArray               0.35.3     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   DelayedMatrixStats         1.31.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   deldir                     2.0-4      2024-02-28 [2] RSPM (R 4.5.0)
##   DEoptimR                   1.1-4      2025-07-27 [2] RSPM (R 4.5.0)
##   Deriv                      4.2.0      2025-06-20 [2] RSPM (R 4.5.0)
##   desc                       1.4.3      2023-12-10 [2] RSPM (R 4.5.0)
##   deSolve                    1.40       2023-11-27 [2] RSPM (R 4.5.0)
##   DESpace                    2.1.0      2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   devtools                   2.4.6      2025-10-03 [2] RSPM (R 4.5.0)
##   dichromat                  2.0-0.1    2022-05-02 [2] RSPM (R 4.5.0)
##   diffcyt                    1.29.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   diffobj                    0.3.6      2025-04-21 [2] RSPM (R 4.5.0)
##   digest                     0.6.37     2024-08-19 [2] RSPM (R 4.5.0)
##   dir.expiry                 1.17.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   DirichletReg               0.7-2      2025-05-31 [2] RSPM (R 4.5.0)
##   distances                  0.1.12     2025-04-01 [2] RSPM (R 4.5.0)
##   doBy                       4.7.0      2025-06-29 [2] RSPM (R 4.5.0)
##   docopt                     0.7.2      2025-03-25 [2] RSPM (R 4.5.1)
##   doMC                       1.3.8      2022-02-05 [2] RSPM (R 4.5.0)
##   doParallel                 1.0.17     2022-02-07 [2] RSPM (R 4.5.0)
##   doRNG                      1.8.6.2    2025-04-02 [2] RSPM (R 4.5.0)
##   doSNOW                     1.0.20     2022-02-04 [2] RSPM (R 4.5.0)
##   dotCall64                  1.2        2024-10-04 [2] RSPM (R 4.5.0)
##   downlit                    0.4.4      2024-06-10 [2] RSPM (R 4.5.0)
##   dplyr                      1.1.4      2023-11-17 [2] RSPM (R 4.5.0)
##   dqrng                      0.4.1      2024-05-28 [2] RSPM (R 4.5.0)
##   DropletUtils               1.29.7     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   DT                         0.34.0     2025-09-02 [2] RSPM (R 4.5.0)
##   dynamicTreeCut             1.63-1     2016-03-11 [2] RSPM (R 4.5.0)
##   e1071                      1.7-16     2024-09-16 [2] RSPM (R 4.5.0)
##   EBImage                    4.51.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   edgeR                      4.7.6      2025-10-10 [2] Bioconductor 3.22 (R 4.5.1)
##   ellipsis                   0.3.2      2021-04-29 [2] RSPM (R 4.5.0)
##   escheR                     1.9.0      2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   evaluate                   1.0.5      2025-08-27 [2] RSPM (R 4.5.0)
##   ExperimentHub              2.99.6     2025-10-21 [2] Bioconductor 3.22 (R 4.5.1)
##   fansi                      1.0.6      2023-12-08 [2] RSPM (R 4.5.0)
##   farver                     2.1.2      2024-05-13 [2] RSPM (R 4.5.0)
##   fastDummies                1.7.5      2025-01-20 [2] RSPM (R 4.5.0)
##   fastmap                    1.2.0      2024-05-15 [2] RSPM (R 4.5.0)
##   fastmatrix                 0.6-4      2025-10-23 [2] RSPM (R 4.5.0)
##   fda                        6.3.0      2025-05-21 [2] RSPM (R 4.5.0)
##   fds                        1.8        2018-10-31 [2] RSPM (R 4.5.0)
##   fftwtools                  0.9-11     2021-03-01 [2] RSPM (R 4.5.0)
##   fields                     17.1       2025-09-08 [2] RSPM (R 4.5.0)
##   filelock                   1.0.3      2023-12-11 [2] RSPM (R 4.5.0)
##   fitdistrplus               1.2-4      2025-07-03 [2] RSPM (R 4.5.0)
##   flowCore                   2.21.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   FlowSOM                    2.17.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   FNN                        1.1.4.1    2024-09-22 [2] RSPM (R 4.5.0)
##   fontawesome                0.5.3      2024-11-16 [2] RSPM (R 4.5.0)
##   fontBitstreamVera          0.1.1      2017-02-01 [2] RSPM (R 4.5.0)
##   fontLiberation             0.1.0      2016-10-15 [2] RSPM (R 4.5.0)
##   fontquiver                 0.2.1      2017-02-01 [2] RSPM (R 4.5.0)
##   forcats                    1.0.1      2025-09-25 [2] RSPM (R 4.5.0)
##   foreach                    1.5.2      2022-02-02 [2] RSPM (R 4.5.0)
##   foreign                    0.8-90     2025-03-31 [3] CRAN (R 4.5.1)
##   formatR                    1.14       2023-01-17 [2] RSPM (R 4.5.0)
##   Formula                    1.2-5      2023-02-24 [2] RSPM (R 4.5.0)
##   fs                         1.6.6      2025-04-12 [2] RSPM (R 4.5.0)
##   futile.logger              1.4.3      2016-07-10 [2] RSPM (R 4.5.0)
##   futile.options             1.0.1      2018-04-20 [2] RSPM (R 4.5.0)
##   future                     1.67.0     2025-07-29 [2] RSPM (R 4.5.0)
##   future.apply               1.20.0     2025-06-06 [2] RSPM (R 4.5.0)
##   gamm4                      0.2-7      2025-04-22 [2] RSPM (R 4.5.0)
##   gdtools                    0.4.4      2025-10-06 [2] RSPM (R 4.5.0)
##   genefilter                 1.91.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   generics                   0.1.4      2025-05-09 [2] RSPM (R 4.5.0)
##   GenomeInfoDb               1.45.12    2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   GenomicAlignments          1.45.4     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   GenomicRanges              1.61.6     2025-10-23 [2] Bioconductor 3.22 (R 4.5.1)
##   geometries                 0.2.4      2024-01-15 [2] RSPM (R 4.5.0)
##   GEOquery                   2.77.6     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   gert                       2.1.5      2025-03-25 [2] RSPM (R 4.5.0)
##   GetoptLong                 1.0.5      2020-12-15 [2] RSPM (R 4.5.0)
##   ggbeeswarm                 0.7.2      2023-04-29 [2] RSPM (R 4.5.0)
##   ggbump                     0.1.0      2020-04-24 [2] RSPM (R 4.5.0)
##   ggcorrplot                 0.1.4.1    2023-09-05 [2] RSPM (R 4.5.0)
##   ggforce                    0.5.0      2025-06-18 [2] RSPM (R 4.5.0)
##   ggfortify                  0.4.19     2025-07-27 [2] RSPM (R 4.5.0)
##   ggfun                      0.2.0      2025-07-15 [2] RSPM (R 4.5.0)
##   ggh4x                      0.3.1      2025-05-30 [2] RSPM (R 4.5.0)
##   ggiraph                    0.9.2      2025-10-07 [2] RSPM (R 4.5.0)
##   ggnewscale                 0.5.2      2025-06-20 [2] RSPM (R 4.5.0)
##   ggplot2                    4.0.0      2025-09-11 [2] RSPM (R 4.5.0)
##   ggplotify                  0.1.3      2025-09-20 [2] RSPM (R 4.5.0)
##   ggpubr                     0.6.2      2025-10-17 [2] RSPM (R 4.5.0)
##   ggraph                     2.2.2      2025-08-24 [2] RSPM (R 4.5.0)
##   ggrastr                    1.0.2      2023-06-01 [2] RSPM (R 4.5.0)
##   ggrepel                    0.9.6      2024-09-07 [2] RSPM (R 4.5.0)
##   ggridges                   0.5.7      2025-08-27 [2] RSPM (R 4.5.0)
##   ggsci                      4.0.0      2025-09-23 [2] RSPM (R 4.5.0)
##   ggside                     0.4.0      2025-09-13 [2] RSPM (R 4.5.0)
##   ggsignif                   0.6.4      2022-10-13 [2] RSPM (R 4.5.0)
##   ggspavis                   1.15.9     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   ggtext                     0.1.2      2022-09-16 [2] RSPM (R 4.5.0)
##   ggthemes                   5.1.0      2024-02-10 [2] RSPM (R 4.5.0)
##   ggtree                     3.99.2     2025-10-20 [2] Bioconductor 3.22 (R 4.5.1)
##   ggupset                    0.4.1      2025-02-11 [2] RSPM (R 4.5.0)
##   gh                         1.5.0      2025-05-26 [2] RSPM (R 4.5.0)
##   gitcreds                   0.1.2      2022-09-08 [2] RSPM (R 4.5.0)
##   glmnet                     4.1-10     2025-07-17 [2] RSPM (R 4.5.0)
##   GlobalOptions              0.1.2      2020-06-10 [2] RSPM (R 4.5.0)
##   globals                    0.18.0     2025-05-08 [2] RSPM (R 4.5.0)
##   glue                       1.8.0      2024-09-30 [2] RSPM (R 4.5.0)
##   goftest                    1.2-3      2021-10-07 [2] RSPM (R 4.5.0)
##   golem                      0.5.1      2024-08-27 [2] RSPM (R 4.5.0)
##   gplots                     3.2.0      2024-10-05 [2] RSPM (R 4.5.0)
##   graph                      1.87.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   graphics                 * 4.5.1      2025-10-02 [3] local
##   graphlayouts               1.2.2      2025-01-23 [2] RSPM (R 4.5.0)
##   grDevices                * 4.5.1      2025-10-02 [3] local
##   grid                       4.5.1      2025-10-02 [3] local
##   gridBase                   0.4-7      2014-02-24 [2] RSPM (R 4.5.0)
##   gridExtra                  2.3        2017-09-09 [2] RSPM (R 4.5.0)
##   gridGraphics               0.5-1      2020-12-13 [2] RSPM (R 4.5.0)
##   gridtext                   0.1.5      2022-09-16 [2] RSPM (R 4.5.0)
##   grpreg                     3.5.0      2024-09-03 [2] RSPM (R 4.5.0)
##   GSEABase                   1.71.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   gtable                     0.3.6      2024-10-25 [2] RSPM (R 4.5.0)
##   gtools                     3.9.5      2023-11-20 [2] RSPM (R 4.5.0)
##   h5mread                    1.1.1      2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   harmony                    1.2.4      2025-10-10 [2] RSPM (R 4.5.0)
##   HDF5Array                  1.37.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   hdrcde                     3.4        2021-01-18 [2] RSPM (R 4.5.0)
##   here                       1.0.2      2025-09-15 [2] RSPM (R 4.5.0)
##   hexbin                     1.28.5     2024-11-13 [2] RSPM (R 4.5.0)
##   hexDensity                 1.4.10     2025-09-28 [2] RSPM (R 4.5.0)
##   highr                      0.11       2024-05-26 [2] RSPM (R 4.5.0)
##   hms                        1.1.4      2025-10-17 [2] RSPM (R 4.5.0)
##   hoodscanR                  1.7.0      2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   hopach                     2.69.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   htmltools                  0.5.8.1    2024-04-04 [2] RSPM (R 4.5.0)
##   htmlwidgets                1.6.4      2023-12-06 [2] RSPM (R 4.5.0)
##   httpcode                   0.3.0      2020-04-10 [2] RSPM (R 4.5.0)
##   httpuv                     1.6.16     2025-04-16 [2] RSPM (R 4.5.0)
##   httr                       1.4.7      2023-08-15 [2] RSPM (R 4.5.0)
##   httr2                      1.2.1      2025-07-22 [2] RSPM (R 4.5.0)
##   ica                        1.0-3      2022-07-08 [2] RSPM (R 4.5.0)
##   igraph                     2.2.0      2025-10-13 [2] RSPM (R 4.5.0)
##   imcdatasets                1.17.0     2025-04-17 [2] Bioconductor 3.22 (R 4.5.1)
##   imcRtools                  1.15.5     2025-10-20 [2] Bioconductor 3.22 (R 4.5.1)
##   ini                        0.3.1      2018-05-20 [2] RSPM (R 4.5.0)
##   IRanges                    2.43.6     2025-10-24 [2] Bioconductor 3.22 (R 4.5.1)
##   irlba                      2.3.5.1    2022-10-03 [2] RSPM (R 4.5.0)
##   isoband                    0.2.7      2022-12-20 [2] RSPM (R 4.5.0)
##   iterators                  1.0.14     2022-02-05 [2] RSPM (R 4.5.0)
##   janitor                    2.2.1      2024-12-22 [2] RSPM (R 4.5.0)
##   jpeg                       0.1-11     2025-03-21 [2] RSPM (R 4.5.0)
##   jquerylib                  0.1.4      2021-04-26 [2] RSPM (R 4.5.0)
##   jsonlite                   2.0.0      2025-03-27 [2] RSPM (R 4.5.0)
##   KEGGREST                   1.49.2     2025-10-10 [2] Bioconductor 3.22 (R 4.5.1)
##   kernlab                    0.9-33     2024-08-13 [2] RSPM (R 4.5.0)
##   KernSmooth                 2.23-26    2025-01-01 [3] CRAN (R 4.5.1)
##   knitr                      1.50       2025-03-16 [2] RSPM (R 4.5.0)
##   ks                         1.15.1     2025-05-04 [2] RSPM (R 4.5.0)
##   labeling                   0.4.3      2023-08-29 [2] RSPM (R 4.5.0)
##   lambda.r                   1.2.4      2019-09-18 [2] RSPM (R 4.5.0)
##   later                      1.4.4      2025-08-27 [2] RSPM (R 4.5.0)
##   lattice                    0.22-7     2025-04-02 [3] CRAN (R 4.5.1)
##   lazyeval                   0.2.2      2019-03-15 [2] RSPM (R 4.5.0)
##   LearnBayes                 2.15.1     2018-03-18 [2] RSPM (R 4.5.0)
##   leidenAlg                  1.1.5      2025-04-19 [2] RSPM (R 4.5.0)
##   leidenbase                 0.1.35     2025-04-02 [2] RSPM (R 4.5.0)
##   lifecycle                  1.0.4      2023-11-07 [2] RSPM (R 4.5.0)
##   limma                      3.65.7     2025-10-21 [2] Bioconductor 3.22 (R 4.5.1)
##   listenv                    0.9.1      2024-01-29 [2] RSPM (R 4.5.0)
##   litedown                   0.7        2025-04-08 [2] RSPM (R 4.5.0)
##   littler                    0.3.21     2025-03-25 [2] RSPM (R 4.5.1)
##   lme4                       1.1-37     2025-03-26 [2] RSPM (R 4.5.0)
##   lmerTest                   3.1-3      2020-10-23 [2] RSPM (R 4.5.0)
##   lmtest                     0.9-40     2022-03-21 [2] RSPM (R 4.5.0)
##   locfit                     1.5-9.12   2025-03-05 [2] RSPM (R 4.5.0)
##   lubridate                  1.9.4      2024-12-08 [2] RSPM (R 4.5.0)
##   lwgeom                     0.2-14     2024-02-21 [2] RSPM (R 4.5.0)
##   magic                      1.6-1      2022-11-16 [2] RSPM (R 4.5.0)
##   magick                     2.9.0      2025-09-08 [2] RSPM (R 4.5.0)
##   magrittr                   2.0.4      2025-09-12 [2] RSPM (R 4.5.0)
##   mapproj                    1.2.12     2025-05-19 [2] RSPM (R 4.5.0)
##   maps                       3.4.3      2025-05-26 [2] RSPM (R 4.5.0)
##   markdown                   2.0        2025-03-23 [2] RSPM (R 4.5.0)
##   MASS                       7.3-65     2025-02-28 [3] CRAN (R 4.5.1)
##   Matrix                     1.7-4      2025-08-28 [2] RSPM (R 4.5.0)
##   MatrixGenerics             1.21.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   MatrixModels               0.5-4      2025-03-26 [2] RSPM (R 4.5.0)
##   matrixStats                1.5.0      2025-01-07 [2] RSPM (R 4.5.0)
##   maxLik                     1.5-2.1    2024-03-24 [2] RSPM (R 4.5.0)
##   mclust                     6.1.1      2024-04-29 [2] RSPM (R 4.5.0)
##   mcmc                       0.9-8      2023-11-16 [2] RSPM (R 4.5.0)
##   MCMCpack                   1.7-1      2024-08-27 [2] RSPM (R 4.5.0)
##   memoise                    2.0.1      2021-11-26 [2] RSPM (R 4.5.0)
##   memuse                     4.2-3      2023-01-24 [2] RSPM (R 4.5.0)
##   metapod                    1.17.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   methods                  * 4.5.1      2025-10-02 [3] local
##   mgcv                       1.9-3      2025-04-04 [3] CRAN (R 4.5.1)
##   microbenchmark             1.5.0      2024-09-04 [2] RSPM (R 4.5.0)
##   mime                       0.13       2025-03-17 [2] RSPM (R 4.5.0)
##   miniUI                     0.1.2      2025-04-17 [2] RSPM (R 4.5.0)
##   minqa                      1.2.8      2024-08-17 [2] RSPM (R 4.5.0)
##   miscTools                  0.6-28     2023-05-03 [2] RSPM (R 4.5.0)
##   mixtools                   2.0.0.1    2025-03-08 [2] RSPM (R 4.5.0)
##   modelr                     0.1.11     2023-03-22 [2] RSPM (R 4.5.0)
##   msigdbr                    25.1.1     2025-07-21 [2] RSPM (R 4.5.0)
##   multcomp                   1.4-29     2025-10-20 [2] RSPM (R 4.5.0)
##   MultiAssayExperiment       1.35.9     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   multicool                  1.0.1      2024-02-05 [2] RSPM (R 4.5.0)
##   muSpaData                  1.1.0      2025-04-17 [2] Bioconductor 3.22 (R 4.5.0)
##   mvtnorm                    1.3-3      2025-01-10 [2] RSPM (R 4.5.0)
##   nlme                       3.1-168    2025-03-31 [3] CRAN (R 4.5.1)
##   nloptr                     2.2.1      2025-03-17 [2] RSPM (R 4.5.0)
##   NMF                        0.28       2024-08-22 [2] RSPM (R 4.5.1)
##   nnet                       7.3-20     2025-01-01 [3] CRAN (R 4.5.1)
##   nnls                       1.6        2024-10-23 [2] RSPM (R 4.5.0)
##   nnSVG                      1.13.1     2025-05-19 [2] Bioconductor 3.22 (R 4.5.0)
##   numDeriv                   2016.8-1.1 2019-06-06 [2] RSPM (R 4.5.0)
##   openssl                    2.3.4      2025-09-30 [2] RSPM (R 4.5.0)
##   openxlsx                   4.2.8      2025-01-25 [2] RSPM (R 4.5.0)
##   osfr                       0.2.9      2022-09-25 [2] RSPM (R 4.5.0)
##   OSTA                       0.99.33    2025-10-25 [1] Bioconductor
##   OSTA.data                  1.1.2      2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   otel                       0.2.0      2025-08-29 [2] RSPM (R 4.5.0)
##   paletteer                  1.6.0      2024-01-21 [2] RSPM (R 4.5.0)
##   pals                       1.10       2025-03-07 [2] RSPM (R 4.5.0)
##   parallel                   4.5.1      2025-10-02 [3] local
##   parallelly                 1.45.1     2025-07-24 [2] RSPM (R 4.5.0)
##   patchwork                  1.3.2      2025-08-25 [2] RSPM (R 4.5.0)
##   pbapply                    1.7-4      2025-07-20 [2] RSPM (R 4.5.0)
##   pbkrtest                   0.5.5      2025-07-18 [2] RSPM (R 4.5.0)
##   pbmcapply                  1.5.1      2022-04-28 [2] RSPM (R 4.5.0)
##   pbs                        1.1        2013-06-08 [2] RSPM (R 4.5.0)
##   pcaPP                      2.0-5      2024-08-19 [2] RSPM (R 4.5.0)
##   pheatmap                   1.0.13     2025-06-05 [2] RSPM (R 4.5.0)
##   pillar                     1.11.1     2025-09-17 [2] RSPM (R 4.5.0)
##   pkgbuild                   1.4.8      2025-05-26 [2] RSPM (R 4.5.0)
##   pkgconfig                  2.0.3      2019-09-22 [2] RSPM (R 4.5.0)
##   pkgdown                    2.1.3      2025-05-25 [2] RSPM (R 4.5.0)
##   pkgload                    1.4.1      2025-09-23 [2] RSPM (R 4.5.0)
##   plogr                      0.2.0      2018-03-25 [2] RSPM (R 4.5.0)
##   plotly                     4.11.0     2025-06-19 [2] RSPM (R 4.5.0)
##   plyr                       1.8.9      2023-10-02 [2] RSPM (R 4.5.0)
##   png                        0.1-8      2022-11-29 [2] RSPM (R 4.5.0)
##   polyclip                   1.10-7     2024-07-23 [2] RSPM (R 4.5.0)
##   polynom                    1.4-1      2022-04-11 [2] RSPM (R 4.5.0)
##   pracma                     2.4.6      2025-10-22 [2] RSPM (R 4.5.0)
##   praise                     1.0.0      2015-08-11 [2] RSPM (R 4.5.0)
##   preprocessCore             1.71.2     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   prettyunits                1.2.0      2023-09-24 [2] RSPM (R 4.5.0)
##   prismatic                  1.1.2      2024-04-10 [2] RSPM (R 4.5.0)
##   pROC                       1.19.0.1   2025-07-31 [2] RSPM (R 4.5.0)
##   processx                   3.8.6      2025-02-21 [2] RSPM (R 4.5.0)
##   profvis                    0.4.0      2024-09-20 [2] RSPM (R 4.5.0)
##   progress                   1.2.3      2023-12-06 [2] RSPM (R 4.5.0)
##   progressr                  0.17.0     2025-10-15 [2] RSPM (R 4.5.0)
##   promises                   1.4.0      2025-10-22 [2] RSPM (R 4.5.0)
##   proxy                      0.4-27     2022-06-09 [2] RSPM (R 4.5.0)
##   ps                         1.9.1      2025-04-12 [2] RSPM (R 4.5.0)
##   purrr                      1.1.0      2025-07-10 [2] RSPM (R 4.5.0)
##   quadprog                   1.5-8      2019-11-20 [2] RSPM (R 4.5.0)
##   quantreg                   6.1        2025-03-10 [2] RSPM (R 4.5.0)
##   quarto                     1.5.1      2025-09-04 [2] RSPM (R 4.5.0)
##   R.methodsS3                1.8.2      2022-06-13 [2] RSPM (R 4.5.0)
##   R.oo                       1.27.1     2025-05-02 [2] RSPM (R 4.5.0)
##   R.utils                    2.13.0     2025-02-24 [2] RSPM (R 4.5.0)
##   R2HTML                     2.3.4      2024-06-16 [2] RSPM (R 4.5.0)
##   R6                         2.6.1      2025-02-15 [2] RSPM (R 4.5.0)
##   ragg                       1.5.0      2025-09-02 [2] RSPM (R 4.5.0)
##   rainbow                    3.8        2024-01-23 [2] RSPM (R 4.5.0)
##   ranger                     0.17.0     2024-11-08 [2] RSPM (R 4.5.0)
##   RANN                       2.6.2      2024-08-25 [2] RSPM (R 4.5.0)
##   rappdirs                   0.3.3      2021-01-31 [2] RSPM (R 4.5.0)
##   raster                     3.6-32     2025-03-28 [2] RSPM (R 4.5.0)
##   RBGL                       1.85.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   rbibutils                  2.3        2024-10-04 [2] RSPM (R 4.5.0)
##   rcmdcheck                  1.4.0      2021-09-27 [2] RSPM (R 4.5.0)
##   RColorBrewer               1.1-3      2022-04-03 [2] RSPM (R 4.5.0)
##   Rcpp                       1.1.0      2025-07-02 [2] RSPM (R 4.5.0)
##   RcppAnnoy                  0.0.22     2024-01-23 [2] RSPM (R 4.5.0)
##   RcppArmadillo              15.0.2-2   2025-09-19 [2] RSPM (R 4.5.0)
##   RcppDist                   0.1.1.1    2025-06-12 [2] RSPM (R 4.5.0)
##   RcppEigen                  0.3.4.0.2  2024-08-24 [2] RSPM (R 4.5.0)
##   RcppHNSW                   0.6.0      2024-02-04 [2] RSPM (R 4.5.0)
##   RcppHungarian              0.3        2023-09-05 [2] RSPM (R 4.5.0)
##   RcppML                     0.3.7      2021-09-21 [2] RSPM (R 4.5.0)
##   RcppProgress               0.4.2      2020-02-06 [2] RSPM (R 4.5.0)
##   RcppTOML                   0.2.3      2025-03-08 [2] RSPM (R 4.5.0)
##   RCurl                      1.98-1.17  2025-03-22 [2] RSPM (R 4.5.0)
##   rdist                      0.0.5      2020-05-04 [2] RSPM (R 4.5.0)
##   Rdpack                     2.6.4      2025-04-09 [2] RSPM (R 4.5.0)
##   readr                      2.1.5      2024-01-10 [2] RSPM (R 4.5.0)
##   reformulas                 0.4.1      2025-04-30 [2] RSPM (R 4.5.0)
##   refund                     0.1-37     2024-09-20 [2] RSPM (R 4.5.0)
##   registry                   0.5-1      2019-03-05 [2] RSPM (R 4.5.0)
##   rematch2                   2.1.2      2020-05-01 [2] RSPM (R 4.5.0)
##   remotes                    2.5.0      2024-03-17 [2] RSPM (R 4.5.0)
##   rentrez                    1.2.4      2025-06-11 [2] RSPM (R 4.5.0)
##   reshape2                   1.4.4      2020-04-09 [2] RSPM (R 4.5.0)
##   restfulr                   0.0.16     2025-06-27 [2] RSPM (R 4.5.1)
##   reticulate                 1.43.0     2025-07-21 [2] RSPM (R 4.5.0)
##   rhdf5                      2.53.6     2025-10-09 [2] Bioconductor 3.22 (R 4.5.1)
##   rhdf5filters               1.21.4     2025-10-14 [2] Bioconductor 3.22 (R 4.5.1)
##   Rhdf5lib                   1.31.1     2025-10-14 [2] Bioconductor 3.22 (R 4.5.1)
##   RhpcBLASctl                0.23-42    2023-02-11 [2] RSPM (R 4.5.0)
##   Rhtslib                    3.5.1      2025-10-20 [2] Bioconductor 3.22 (R 4.5.1)
##   Rigraphlib                 1.1.2      2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   rjson                      0.2.23     2024-09-16 [2] RSPM (R 4.5.0)
##   rlang                      1.1.6      2025-04-11 [2] RSPM (R 4.5.0)
##   RLRsim                     3.1-8      2022-03-16 [2] RSPM (R 4.5.0)
##   rmarkdown                  2.30       2025-09-28 [2] RSPM (R 4.5.0)
##   rngtools                   1.5.2      2021-09-20 [2] RSPM (R 4.5.0)
##   robustbase                 0.99-6     2025-09-04 [2] RSPM (R 4.5.0)
##   ROCR                       1.0-11     2020-05-02 [2] RSPM (R 4.5.0)
##   roxygen2                   7.3.3      2025-09-03 [2] RSPM (R 4.5.0)
##   rpart                      4.1.24     2025-01-07 [3] CRAN (R 4.5.1)
##   rprojroot                  2.1.1      2025-08-26 [2] RSPM (R 4.5.0)
##   RProtoBufLib               2.21.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   Rsamtools                  2.25.3     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   RSpectra                   0.16-2     2024-07-18 [2] RSPM (R 4.5.0)
##   RSQLite                    2.4.3      2025-08-20 [2] RSPM (R 4.5.0)
##   rstatix                    0.7.3      2025-10-18 [2] RSPM (R 4.5.0)
##   rstudioapi                 0.17.1     2024-10-22 [2] RSPM (R 4.5.0)
##   rsvd                       1.0.5      2021-04-16 [2] RSPM (R 4.5.0)
##   rtracklayer                1.69.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   RTriangle                  1.6-0.15   2025-04-14 [2] RSPM (R 4.5.0)
##   Rtsne                      0.17       2023-12-07 [2] RSPM (R 4.5.0)
##   RUnit                      0.4.33.1   2025-06-17 [2] RSPM (R 4.5.0)
##   rversions                  3.0.0      2025-10-09 [2] RSPM (R 4.5.0)
##   rvest                      1.0.5      2025-08-29 [2] RSPM (R 4.5.0)
##   s2                         1.1.9      2025-05-23 [2] RSPM (R 4.5.0)
##   S4Arrays                   1.9.1      2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   S4Vectors                  0.47.5     2025-10-24 [2] Bioconductor 3.22 (R 4.5.1)
##   S7                         0.2.0      2024-11-07 [2] RSPM (R 4.5.0)
##   sandwich                   3.1-1      2024-09-15 [2] RSPM (R 4.5.0)
##   sass                       0.4.10     2025-04-11 [2] RSPM (R 4.5.0)
##   ScaledMatrix               1.17.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   scales                     1.4.0      2025-04-24 [2] RSPM (R 4.5.0)
##   scam                       1.2-20     2025-10-14 [2] RSPM (R 4.5.0)
##   scater                     1.37.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   scattermore                1.2        2023-06-12 [2] RSPM (R 4.5.0)
##   scatterpie                 0.2.6      2025-09-12 [2] RSPM (R 4.5.0)
##   sccore                     1.0.6      2025-04-13 [2] RSPM (R 4.5.0)
##   scico                      1.5.0      2023-08-14 [2] RSPM (R 4.5.0)
##   scider                     1.7.3      2025-10-15 [2] Bioconductor 3.22 (R 4.5.1)
##   scran                      1.37.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   scrapper                   1.3.17     2025-10-23 [2] Bioconductor 3.22 (R 4.5.1)
##   sctransform                0.4.2      2025-04-30 [2] RSPM (R 4.5.0)
##   scuttle                    1.19.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   segmented                  2.1-4      2025-02-28 [2] RSPM (R 4.5.0)
##   selectr                    0.4-2      2019-11-20 [2] RSPM (R 4.5.0)
##   Seqinfo                    0.99.3     2025-10-23 [2] Bioconductor 3.22 (R 4.5.1)
##   sessioninfo                1.2.3      2025-02-05 [2] RSPM (R 4.5.0)
##   Seurat                     5.3.0      2025-04-23 [2] RSPM (R 4.5.0)
##   SeuratObject               5.2.0      2025-08-27 [2] RSPM (R 4.5.0)
##   sf                         1.0-21     2025-05-15 [2] RSPM (R 4.5.0)
##   SFEData                    1.11.0     2025-04-17 [2] Bioconductor 3.22 (R 4.5.0)
##   sfheaders                  0.4.4      2024-01-17 [2] RSPM (R 4.5.0)
##   shape                      1.4.6.1    2024-02-23 [2] RSPM (R 4.5.0)
##   shiny                      1.11.1     2025-07-03 [2] RSPM (R 4.5.0)
##   shinydashboard             0.7.3      2025-04-21 [2] RSPM (R 4.5.0)
##   shinyWidgets               0.9.0      2025-02-21 [2] RSPM (R 4.5.0)
##   simpleSeg                  1.11.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   SingleCellExperiment       1.31.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   SingleR                    2.11.4     2025-10-19 [2] Bioconductor 3.22 (R 4.5.1)
##   sitmo                      2.0.2      2021-10-13 [2] RSPM (R 4.5.0)
##   smoothr                    1.2.1      2025-10-21 [2] RSPM (R 4.5.0)
##   snakecase                  0.11.1     2023-08-27 [2] RSPM (R 4.5.0)
##   snow                       0.4-4      2021-10-27 [2] RSPM (R 4.5.0)
##   sosta                      1.1.4      2025-10-24 [2] Bioconductor 3.22 (R 4.5.1)
##   sourcetools                0.1.7-1    2023-02-01 [2] RSPM (R 4.5.0)
##   sp                         2.2-0      2025-02-01 [2] RSPM (R 4.5.0)
##   SpaceTrooper               0.99.49    2025-10-24 [2] Bioconductor 3.22 (R 4.5.1)
##   spacexr                    1.1.1      2025-10-10 [2] Bioconductor 3.22 (R 4.5.1)
##   spam                       2.11-1     2025-01-20 [2] RSPM (R 4.5.0)
##   SparseArray                1.9.1      2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   SparseM                    1.84-2     2024-07-17 [2] RSPM (R 4.5.0)
##   sparseMatrixStats          1.21.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   spatial                    7.3-18     2025-01-01 [3] CRAN (R 4.5.1)
##   spatialEco                 2.0-3      2025-09-30 [2] RSPM (R 4.5.0)
##   SpatialExperiment          1.19.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   SpatialExperimentIO        1.1.0      2025-04-20 [2] Bioconductor 3.22 (R 4.5.0)
##   spatialFDA                 1.1.21     2025-10-10 [2] Bioconductor 3.22 (R 4.5.1)
##   SpatialFeatureExperiment   1.11.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   spatialLIBD                1.21.6     2025-09-18 [2] Bioconductor 3.22 (R 4.5.1)
##   SpatialPack                0.4-1      2024-09-29 [2] RSPM (R 4.5.0)
##   spatialreg                 1.4-2      2025-09-06 [2] RSPM (R 4.5.0)
##   spatstat                   3.4-1      2025-09-28 [2] RSPM (R 4.5.0)
##   spatstat.data              3.1-9      2025-10-18 [2] RSPM (R 4.5.0)
##   spatstat.explore           3.5-3      2025-09-22 [2] RSPM (R 4.5.0)
##   spatstat.geom              3.6-0      2025-09-20 [2] RSPM (R 4.5.0)
##   spatstat.linnet            3.3-2      2025-09-24 [2] RSPM (R 4.5.0)
##   spatstat.model             3.4-2      2025-09-28 [2] RSPM (R 4.5.0)
##   spatstat.random            3.4-2      2025-09-21 [2] RSPM (R 4.5.0)
##   spatstat.sparse            3.1-0      2024-06-21 [2] RSPM (R 4.5.0)
##   spatstat.univar            3.1-4      2025-07-13 [2] RSPM (R 4.5.0)
##   spatstat.utils             3.2-0      2025-09-20 [2] RSPM (R 4.5.0)
##   spData                     2.3.4      2025-01-08 [2] RSPM (R 4.5.0)
##   spdep                      1.4-1      2025-08-31 [2] RSPM (R 4.5.0)
##   spicyR                     1.21.9     2025-10-15 [2] Bioconductor 3.22 (R 4.5.1)
##   splines                    4.5.1      2025-10-02 [3] local
##   SpotSweeper                1.5.1      2025-10-15 [2] Bioconductor 3.22 (R 4.5.1)
##   Statial                    1.11.7     2025-10-15 [2] Bioconductor 3.22 (R 4.5.1)
##   statmod                    1.5.1      2025-10-09 [2] RSPM (R 4.5.0)
##   stats                    * 4.5.1      2025-10-02 [3] local
##   stats4                     4.5.1      2025-10-02 [3] local
##   STexampleData              1.17.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   stringi                    1.8.7      2025-03-27 [2] RSPM (R 4.5.0)
##   stringr                    1.5.2      2025-09-08 [2] RSPM (R 4.5.0)
##   SummarizedExperiment       1.39.2     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   survival                   3.8-3      2024-12-17 [3] CRAN (R 4.5.1)
##   svglite                    2.2.2      2025-10-21 [2] RSPM (R 4.5.0)
##   svgPanZoom                 0.3.4      2020-02-15 [2] RSPM (R 4.5.0)
##   sys                        3.4.3      2024-10-04 [2] RSPM (R 4.5.0)
##   systemfonts                1.3.1      2025-10-01 [2] RSPM (R 4.5.0)
##   tcltk                      4.5.1      2025-10-02 [3] local
##   tensor                     1.5.1      2025-06-17 [2] RSPM (R 4.5.0)
##   TENxIO                     1.11.5     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   terra                      1.8-70     2025-09-27 [2] RSPM (R 4.5.0)
##   testthat                   3.2.3      2025-01-13 [2] RSPM (R 4.5.0)
##   textshaping                1.0.4      2025-10-10 [2] RSPM (R 4.5.0)
##   TH.data                    1.1-4      2025-09-02 [2] RSPM (R 4.5.0)
##   tibble                     3.3.0      2025-06-08 [2] RSPM (R 4.5.0)
##   tidygraph                  1.3.1      2024-01-30 [2] RSPM (R 4.5.0)
##   tidyr                      1.3.1      2024-01-24 [2] RSPM (R 4.5.0)
##   tidyselect                 1.2.1      2024-03-11 [2] RSPM (R 4.5.0)
##   tidytree                   0.4.6      2023-12-12 [2] RSPM (R 4.5.0)
##   tiff                       0.1-12     2023-11-28 [2] RSPM (R 4.5.0)
##   timechange                 0.3.0      2024-01-18 [2] RSPM (R 4.5.0)
##   tinytex                    0.57       2025-04-15 [2] RSPM (R 4.5.0)
##   tools                      4.5.1      2025-10-02 [3] local
##   treeio                     1.33.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   treekoR                    1.17.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   triebeard                  0.4.1      2023-03-04 [2] RSPM (R 4.5.0)
##   tweenr                     2.0.3      2024-02-26 [2] RSPM (R 4.5.0)
##   tzdb                       0.5.0      2025-03-15 [2] RSPM (R 4.5.0)
##   UCSC.utils                 1.5.0      2025-04-17 [2] Bioconductor 3.22 (R 4.5.0)
##   units                      1.0-0      2025-10-09 [2] RSPM (R 4.5.0)
##   urlchecker                 1.0.1      2021-11-30 [2] RSPM (R 4.5.0)
##   urltools                   1.7.3.1    2025-06-12 [2] RSPM (R 4.5.0)
##   usethis                    3.2.1      2025-09-06 [2] RSPM (R 4.5.0)
##   utf8                       1.2.6      2025-06-08 [2] RSPM (R 4.5.0)
##   utils                    * 4.5.1      2025-10-02 [3] local
##   uwot                       0.2.3      2025-02-24 [2] RSPM (R 4.5.0)
##   V8                         8.0.1      2025-10-10 [2] RSPM (R 4.5.0)
##   vctrs                      0.6.5      2023-12-01 [2] RSPM (R 4.5.0)
##   vipor                      0.4.7      2023-12-18 [2] RSPM (R 4.5.0)
##   viridis                    0.6.5      2024-01-29 [2] RSPM (R 4.5.0)
##   viridisLite                0.4.2      2023-05-02 [2] RSPM (R 4.5.0)
##   VisiumIO                   1.5.11     2025-10-14 [2] Bioconductor 3.22 (R 4.5.1)
##   Voyager                    1.11.0     2025-04-20 [2] Bioconductor 3.22 (R 4.5.0)
##   vroom                      1.6.6      2025-09-19 [2] RSPM (R 4.5.0)
##   waldo                      0.6.2      2025-07-11 [2] RSPM (R 4.5.0)
##   whisker                    0.4.1      2022-12-05 [2] RSPM (R 4.5.0)
##   withr                      3.0.2      2024-10-28 [2] RSPM (R 4.5.0)
##   wk                         0.9.4      2024-10-11 [2] RSPM (R 4.5.0)
##   wrMisc                     1.15.4     2025-06-18 [2] RSPM (R 4.5.0)
##   xfun                       0.53       2025-08-19 [2] RSPM (R 4.5.0)
##   xgboost                    1.7.11.1   2025-05-15 [2] RSPM (R 4.5.0)
##   XML                        3.99-0.19  2025-08-22 [2] RSPM (R 4.5.0)
##   xml2                       1.4.0      2025-08-20 [2] RSPM (R 4.5.0)
##   xopen                      1.0.1      2024-04-25 [2] RSPM (R 4.5.0)
##   xtable                     1.8-4      2019-04-21 [2] RSPM (R 4.5.0)
##   XVector                    0.49.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   yaml                       2.3.10     2024-07-26 [2] RSPM (R 4.5.0)
##   yulab.utils                0.2.1      2025-08-19 [2] RSPM (R 4.5.0)
##   zeallot                    0.2.0      2025-05-27 [2] RSPM (R 4.5.0)
##   zellkonverter              1.19.3     2025-10-23 [2] Bioconductor 3.22 (R 4.5.1)
##   zip                        2.3.3      2025-05-13 [2] RSPM (R 4.5.0)
##   zoo                        1.8-14     2025-04-10 [2] RSPM (R 4.5.0)
##  
##   [1] /tmp/RtmpVdWwDN/Rinstbe3532beb8
##   [2] /usr/local/lib/R/site-library
##   [3] /usr/local/lib/R/library
##   * ── Packages attached to the search path.
##  
##  ─ Python configuration ────────────────────────────────────────────────────
##   Python is not available
##  
##  ───────────────────────────────────────────────────────────────────────────
```

Example 5 (python):
```python
##  ─ Session info ────────────────────────────────────────────────────────────
##   setting  value
##   version  R version 4.5.1 (2025-06-13)
##   os       Ubuntu 24.04.3 LTS
##   system   x86_64, linux-gnu
##   ui       X11
##   language (EN)
##   collate  C
##   ctype    en_US.UTF-8
##   tz       Etc/UTC
##   date     2025-10-25
##   pandoc   3.8.1 @ /usr/bin/ (via rmarkdown)
##   quarto   1.7.32 @ /usr/local/bin/quarto
##  
##  ─ Packages ────────────────────────────────────────────────────────────────
##   package                  * version    date (UTC) lib source
##   abind                      1.4-8      2024-09-12 [2] RSPM (R 4.5.0)
##   ALL                        1.51.0     2025-04-17 [2] Bioconductor 3.22 (R 4.5.0)
##   annotate                   1.87.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   AnnotationDbi              1.71.2     2025-10-14 [2] Bioconductor 3.22 (R 4.5.1)
##   AnnotationHub              3.99.6     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   ape                        5.8-1      2024-12-16 [2] RSPM (R 4.5.0)
##   aplot                      0.2.9      2025-09-12 [2] RSPM (R 4.5.0)
##   aricode                    1.0.3      2023-10-20 [2] RSPM (R 4.5.0)
##   arrow                      21.0.0.1   2025-08-18 [2] RSPM (R 4.5.0)
##   ash                        1.0-15     2015-09-01 [2] RSPM (R 4.5.0)
##   askpass                    1.2.1      2024-10-04 [2] RSPM (R 4.5.0)
##   assertthat                 0.2.1      2019-03-21 [2] RSPM (R 4.5.0)
##   assorthead                 1.3.13     2025-10-17 [2] Bioconductor 3.22 (R 4.5.1)
##   attempt                    0.3.1      2020-05-03 [2] RSPM (R 4.5.0)
##   AUCell                     1.31.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   babelgene                  22.9       2022-09-29 [2] RSPM (R 4.5.0)
##   backports                  1.5.0      2024-05-23 [2] RSPM (R 4.5.0)
##   Banksy                     1.5.10     2025-10-16 [2] Bioconductor 3.22 (R 4.5.1)
##   base                     * 4.5.1      2025-10-02 [3] local
##   base64enc                  0.1-3      2015-07-28 [2] RSPM (R 4.5.0)
##   basilisk                   1.21.5     2025-05-20 [2] Bioconductor 3.22 (R 4.5.0)
##   BayesSpace                 1.19.5     2025-10-23 [2] Bioconductor 3.22 (R 4.5.1)
##   bdsmatrix                  1.3-7      2024-03-02 [2] RSPM (R 4.5.0)
##   beachmat                   2.25.5     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   beeswarm                   0.4.0      2021-06-01 [2] RSPM (R 4.5.0)
##   benchmarkme                1.0.8      2022-06-12 [2] RSPM (R 4.5.0)
##   benchmarkmeData            1.0.4      2020-04-23 [2] RSPM (R 4.5.0)
##   BH                         1.87.0-1   2024-12-17 [2] RSPM (R 4.5.0)
##   Biobase                    2.69.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocBaseUtils              1.11.2     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocFileCache              2.99.6     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocGenerics               0.55.4     2025-10-17 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocIO                     1.19.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   biocmake                   1.1.4      2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocManager                1.30.26    2025-06-05 [2] CRAN (R 4.5.1)
##   BiocNeighbors              2.3.1      2025-05-25 [2] Bioconductor 3.22 (R 4.5.0)
##   BiocParallel               1.43.4     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocPkgTools               1.27.12    2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocSingular               1.25.1     2025-10-24 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocStyle                  2.37.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   BiocVersion                3.22.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   biocViews                  1.77.4     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   Biostrings                 2.77.2     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   bit                        4.6.0      2025-03-06 [2] RSPM (R 4.5.0)
##   bit64                      4.6.0-1    2025-01-16 [2] RSPM (R 4.5.0)
##   bitops                     1.0-9      2024-10-03 [2] RSPM (R 4.5.0)
##   blob                       1.2.4      2023-03-17 [2] RSPM (R 4.5.0)
##   bluster                    1.19.1     2025-10-23 [2] Bioconductor 3.22 (R 4.5.1)
##   bookdown                   0.45       2025-10-03 [2] RSPM (R 4.5.0)
##   boot                       1.3-32     2025-08-29 [2] RSPM (R 4.5.0)
##   brew                       1.0-10     2023-12-16 [2] RSPM (R 4.5.0)
##   brio                       1.1.5      2024-04-24 [2] RSPM (R 4.5.0)
##   BRISC                      1.0.6      2024-10-02 [2] RSPM (R 4.5.0)
##   broom                      1.0.10     2025-09-13 [2] RSPM (R 4.5.0)
##   bslib                      0.9.0      2025-01-30 [2] RSPM (R 4.5.0)
##   BumpyMatrix                1.17.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   cachem                     1.1.0      2024-05-16 [2] RSPM (R 4.5.0)
##   Cairo                      1.6-5      2025-08-20 [2] RSPM (R 4.5.0)
##   callr                      3.7.6      2024-03-25 [2] RSPM (R 4.5.0)
##   car                        3.1-3      2024-09-27 [2] RSPM (R 4.5.0)
##   carData                    3.0-5      2022-01-06 [2] RSPM (R 4.5.0)
##   CARDspa                    1.1.0      2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   caTools                    1.18.3     2024-09-04 [2] RSPM (R 4.5.0)
##   CCPlotR                    1.7.0      2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   circlize                   0.4.16     2024-02-20 [2] RSPM (R 4.5.0)
##   class                      7.3-23     2025-01-01 [3] CRAN (R 4.5.1)
##   ClassifyR                  3.13.8     2025-10-08 [2] Bioconductor 3.22 (R 4.5.1)
##   classInt                   0.4-11     2025-01-08 [2] RSPM (R 4.5.0)
##   cli                        3.6.5      2025-04-23 [2] RSPM (R 4.5.0)
##   clipr                      0.8.0      2022-02-22 [2] RSPM (R 4.5.0)
##   clue                       0.3-66     2024-11-13 [2] RSPM (R 4.5.0)
##   cluster                    2.1.8.1    2025-03-12 [3] CRAN (R 4.5.1)
##   coda                       0.19-4.1   2024-01-31 [2] RSPM (R 4.5.0)
##   codetools                  0.2-20     2024-03-31 [3] CRAN (R 4.5.1)
##   colorRamps                 2.3.4      2024-03-07 [2] RSPM (R 4.5.0)
##   colorspace                 2.1-2      2025-09-22 [2] RSPM (R 4.5.0)
##   commonmark                 2.0.0      2025-07-07 [2] RSPM (R 4.5.0)
##   compiler                   4.5.1      2025-10-02 [3] local
##   ComplexHeatmap             2.25.2     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   concaveman                 1.2.0      2025-10-06 [2] RSPM (R 4.5.0)
##   config                     0.3.2      2023-08-30 [2] RSPM (R 4.5.0)
##   ConsensusClusterPlus       1.73.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   corrplot                   0.95       2024-10-14 [2] RSPM (R 4.5.0)
##   cowplot                    1.2.0      2025-07-07 [2] RSPM (R 4.5.0)
##   coxme                      2.2-22     2024-08-23 [2] RSPM (R 4.5.0)
##   cpp11                      0.5.2      2025-03-03 [2] RSPM (R 4.5.0)
##   crayon                     1.5.3      2024-06-20 [2] RSPM (R 4.5.0)
##   credentials                2.0.3      2025-09-12 [2] RSPM (R 4.5.0)
##   crosstalk                  1.2.2      2025-08-26 [2] RSPM (R 4.5.0)
##   crul                       1.6.0      2025-07-23 [2] RSPM (R 4.5.0)
##   curl                       7.0.0      2025-08-19 [2] RSPM (R 4.5.0)
##   cytolib                    2.21.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   cytomapper                 1.21.1     2025-10-15 [2] Bioconductor 3.22 (R 4.5.1)
##   data.table                 1.17.8     2025-07-10 [2] RSPM (R 4.5.0)
##   datasets                 * 4.5.1      2025-10-02 [3] local
##   DBI                        1.2.3      2024-06-02 [2] RSPM (R 4.5.0)
##   dbplyr                     2.5.1      2025-09-10 [2] RSPM (R 4.5.0)
##   dbscan                     1.2.3      2025-08-20 [2] RSPM (R 4.5.0)
##   dcanr                      1.25.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   DelayedArray               0.35.3     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   DelayedMatrixStats         1.31.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   deldir                     2.0-4      2024-02-28 [2] RSPM (R 4.5.0)
##   DEoptimR                   1.1-4      2025-07-27 [2] RSPM (R 4.5.0)
##   Deriv                      4.2.0      2025-06-20 [2] RSPM (R 4.5.0)
##   desc                       1.4.3      2023-12-10 [2] RSPM (R 4.5.0)
##   deSolve                    1.40       2023-11-27 [2] RSPM (R 4.5.0)
##   DESpace                    2.1.0      2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   devtools                   2.4.6      2025-10-03 [2] RSPM (R 4.5.0)
##   dichromat                  2.0-0.1    2022-05-02 [2] RSPM (R 4.5.0)
##   diffcyt                    1.29.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   diffobj                    0.3.6      2025-04-21 [2] RSPM (R 4.5.0)
##   digest                     0.6.37     2024-08-19 [2] RSPM (R 4.5.0)
##   dir.expiry                 1.17.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   DirichletReg               0.7-2      2025-05-31 [2] RSPM (R 4.5.0)
##   distances                  0.1.12     2025-04-01 [2] RSPM (R 4.5.0)
##   doBy                       4.7.0      2025-06-29 [2] RSPM (R 4.5.0)
##   docopt                     0.7.2      2025-03-25 [2] RSPM (R 4.5.1)
##   doMC                       1.3.8      2022-02-05 [2] RSPM (R 4.5.0)
##   doParallel                 1.0.17     2022-02-07 [2] RSPM (R 4.5.0)
##   doRNG                      1.8.6.2    2025-04-02 [2] RSPM (R 4.5.0)
##   doSNOW                     1.0.20     2022-02-04 [2] RSPM (R 4.5.0)
##   dotCall64                  1.2        2024-10-04 [2] RSPM (R 4.5.0)
##   downlit                    0.4.4      2024-06-10 [2] RSPM (R 4.5.0)
##   dplyr                      1.1.4      2023-11-17 [2] RSPM (R 4.5.0)
##   dqrng                      0.4.1      2024-05-28 [2] RSPM (R 4.5.0)
##   DropletUtils               1.29.7     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   DT                         0.34.0     2025-09-02 [2] RSPM (R 4.5.0)
##   dynamicTreeCut             1.63-1     2016-03-11 [2] RSPM (R 4.5.0)
##   e1071                      1.7-16     2024-09-16 [2] RSPM (R 4.5.0)
##   EBImage                    4.51.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   edgeR                      4.7.6      2025-10-10 [2] Bioconductor 3.22 (R 4.5.1)
##   ellipsis                   0.3.2      2021-04-29 [2] RSPM (R 4.5.0)
##   escheR                     1.9.0      2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   evaluate                   1.0.5      2025-08-27 [2] RSPM (R 4.5.0)
##   ExperimentHub              2.99.6     2025-10-21 [2] Bioconductor 3.22 (R 4.5.1)
##   fansi                      1.0.6      2023-12-08 [2] RSPM (R 4.5.0)
##   farver                     2.1.2      2024-05-13 [2] RSPM (R 4.5.0)
##   fastDummies                1.7.5      2025-01-20 [2] RSPM (R 4.5.0)
##   fastmap                    1.2.0      2024-05-15 [2] RSPM (R 4.5.0)
##   fastmatrix                 0.6-4      2025-10-23 [2] RSPM (R 4.5.0)
##   fda                        6.3.0      2025-05-21 [2] RSPM (R 4.5.0)
##   fds                        1.8        2018-10-31 [2] RSPM (R 4.5.0)
##   fftwtools                  0.9-11     2021-03-01 [2] RSPM (R 4.5.0)
##   fields                     17.1       2025-09-08 [2] RSPM (R 4.5.0)
##   filelock                   1.0.3      2023-12-11 [2] RSPM (R 4.5.0)
##   fitdistrplus               1.2-4      2025-07-03 [2] RSPM (R 4.5.0)
##   flowCore                   2.21.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   FlowSOM                    2.17.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   FNN                        1.1.4.1    2024-09-22 [2] RSPM (R 4.5.0)
##   fontawesome                0.5.3      2024-11-16 [2] RSPM (R 4.5.0)
##   fontBitstreamVera          0.1.1      2017-02-01 [2] RSPM (R 4.5.0)
##   fontLiberation             0.1.0      2016-10-15 [2] RSPM (R 4.5.0)
##   fontquiver                 0.2.1      2017-02-01 [2] RSPM (R 4.5.0)
##   forcats                    1.0.1      2025-09-25 [2] RSPM (R 4.5.0)
##   foreach                    1.5.2      2022-02-02 [2] RSPM (R 4.5.0)
##   foreign                    0.8-90     2025-03-31 [3] CRAN (R 4.5.1)
##   formatR                    1.14       2023-01-17 [2] RSPM (R 4.5.0)
##   Formula                    1.2-5      2023-02-24 [2] RSPM (R 4.5.0)
##   fs                         1.6.6      2025-04-12 [2] RSPM (R 4.5.0)
##   futile.logger              1.4.3      2016-07-10 [2] RSPM (R 4.5.0)
##   futile.options             1.0.1      2018-04-20 [2] RSPM (R 4.5.0)
##   future                     1.67.0     2025-07-29 [2] RSPM (R 4.5.0)
##   future.apply               1.20.0     2025-06-06 [2] RSPM (R 4.5.0)
##   gamm4                      0.2-7      2025-04-22 [2] RSPM (R 4.5.0)
##   gdtools                    0.4.4      2025-10-06 [2] RSPM (R 4.5.0)
##   genefilter                 1.91.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   generics                   0.1.4      2025-05-09 [2] RSPM (R 4.5.0)
##   GenomeInfoDb               1.45.12    2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   GenomicAlignments          1.45.4     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   GenomicRanges              1.61.6     2025-10-23 [2] Bioconductor 3.22 (R 4.5.1)
##   geometries                 0.2.4      2024-01-15 [2] RSPM (R 4.5.0)
##   GEOquery                   2.77.6     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   gert                       2.1.5      2025-03-25 [2] RSPM (R 4.5.0)
##   GetoptLong                 1.0.5      2020-12-15 [2] RSPM (R 4.5.0)
##   ggbeeswarm                 0.7.2      2023-04-29 [2] RSPM (R 4.5.0)
##   ggbump                     0.1.0      2020-04-24 [2] RSPM (R 4.5.0)
##   ggcorrplot                 0.1.4.1    2023-09-05 [2] RSPM (R 4.5.0)
##   ggforce                    0.5.0      2025-06-18 [2] RSPM (R 4.5.0)
##   ggfortify                  0.4.19     2025-07-27 [2] RSPM (R 4.5.0)
##   ggfun                      0.2.0      2025-07-15 [2] RSPM (R 4.5.0)
##   ggh4x                      0.3.1      2025-05-30 [2] RSPM (R 4.5.0)
##   ggiraph                    0.9.2      2025-10-07 [2] RSPM (R 4.5.0)
##   ggnewscale                 0.5.2      2025-06-20 [2] RSPM (R 4.5.0)
##   ggplot2                    4.0.0      2025-09-11 [2] RSPM (R 4.5.0)
##   ggplotify                  0.1.3      2025-09-20 [2] RSPM (R 4.5.0)
##   ggpubr                     0.6.2      2025-10-17 [2] RSPM (R 4.5.0)
##   ggraph                     2.2.2      2025-08-24 [2] RSPM (R 4.5.0)
##   ggrastr                    1.0.2      2023-06-01 [2] RSPM (R 4.5.0)
##   ggrepel                    0.9.6      2024-09-07 [2] RSPM (R 4.5.0)
##   ggridges                   0.5.7      2025-08-27 [2] RSPM (R 4.5.0)
##   ggsci                      4.0.0      2025-09-23 [2] RSPM (R 4.5.0)
##   ggside                     0.4.0      2025-09-13 [2] RSPM (R 4.5.0)
##   ggsignif                   0.6.4      2022-10-13 [2] RSPM (R 4.5.0)
##   ggspavis                   1.15.9     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   ggtext                     0.1.2      2022-09-16 [2] RSPM (R 4.5.0)
##   ggthemes                   5.1.0      2024-02-10 [2] RSPM (R 4.5.0)
##   ggtree                     3.99.2     2025-10-20 [2] Bioconductor 3.22 (R 4.5.1)
##   ggupset                    0.4.1      2025-02-11 [2] RSPM (R 4.5.0)
##   gh                         1.5.0      2025-05-26 [2] RSPM (R 4.5.0)
##   gitcreds                   0.1.2      2022-09-08 [2] RSPM (R 4.5.0)
##   glmnet                     4.1-10     2025-07-17 [2] RSPM (R 4.5.0)
##   GlobalOptions              0.1.2      2020-06-10 [2] RSPM (R 4.5.0)
##   globals                    0.18.0     2025-05-08 [2] RSPM (R 4.5.0)
##   glue                       1.8.0      2024-09-30 [2] RSPM (R 4.5.0)
##   goftest                    1.2-3      2021-10-07 [2] RSPM (R 4.5.0)
##   golem                      0.5.1      2024-08-27 [2] RSPM (R 4.5.0)
##   gplots                     3.2.0      2024-10-05 [2] RSPM (R 4.5.0)
##   graph                      1.87.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   graphics                 * 4.5.1      2025-10-02 [3] local
##   graphlayouts               1.2.2      2025-01-23 [2] RSPM (R 4.5.0)
##   grDevices                * 4.5.1      2025-10-02 [3] local
##   grid                       4.5.1      2025-10-02 [3] local
##   gridBase                   0.4-7      2014-02-24 [2] RSPM (R 4.5.0)
##   gridExtra                  2.3        2017-09-09 [2] RSPM (R 4.5.0)
##   gridGraphics               0.5-1      2020-12-13 [2] RSPM (R 4.5.0)
##   gridtext                   0.1.5      2022-09-16 [2] RSPM (R 4.5.0)
##   grpreg                     3.5.0      2024-09-03 [2] RSPM (R 4.5.0)
##   GSEABase                   1.71.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   gtable                     0.3.6      2024-10-25 [2] RSPM (R 4.5.0)
##   gtools                     3.9.5      2023-11-20 [2] RSPM (R 4.5.0)
##   h5mread                    1.1.1      2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   harmony                    1.2.4      2025-10-10 [2] RSPM (R 4.5.0)
##   HDF5Array                  1.37.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   hdrcde                     3.4        2021-01-18 [2] RSPM (R 4.5.0)
##   here                       1.0.2      2025-09-15 [2] RSPM (R 4.5.0)
##   hexbin                     1.28.5     2024-11-13 [2] RSPM (R 4.5.0)
##   hexDensity                 1.4.10     2025-09-28 [2] RSPM (R 4.5.0)
##   highr                      0.11       2024-05-26 [2] RSPM (R 4.5.0)
##   hms                        1.1.4      2025-10-17 [2] RSPM (R 4.5.0)
##   hoodscanR                  1.7.0      2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   hopach                     2.69.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   htmltools                  0.5.8.1    2024-04-04 [2] RSPM (R 4.5.0)
##   htmlwidgets                1.6.4      2023-12-06 [2] RSPM (R 4.5.0)
##   httpcode                   0.3.0      2020-04-10 [2] RSPM (R 4.5.0)
##   httpuv                     1.6.16     2025-04-16 [2] RSPM (R 4.5.0)
##   httr                       1.4.7      2023-08-15 [2] RSPM (R 4.5.0)
##   httr2                      1.2.1      2025-07-22 [2] RSPM (R 4.5.0)
##   ica                        1.0-3      2022-07-08 [2] RSPM (R 4.5.0)
##   igraph                     2.2.0      2025-10-13 [2] RSPM (R 4.5.0)
##   imcdatasets                1.17.0     2025-04-17 [2] Bioconductor 3.22 (R 4.5.1)
##   imcRtools                  1.15.5     2025-10-20 [2] Bioconductor 3.22 (R 4.5.1)
##   ini                        0.3.1      2018-05-20 [2] RSPM (R 4.5.0)
##   IRanges                    2.43.6     2025-10-24 [2] Bioconductor 3.22 (R 4.5.1)
##   irlba                      2.3.5.1    2022-10-03 [2] RSPM (R 4.5.0)
##   isoband                    0.2.7      2022-12-20 [2] RSPM (R 4.5.0)
##   iterators                  1.0.14     2022-02-05 [2] RSPM (R 4.5.0)
##   janitor                    2.2.1      2024-12-22 [2] RSPM (R 4.5.0)
##   jpeg                       0.1-11     2025-03-21 [2] RSPM (R 4.5.0)
##   jquerylib                  0.1.4      2021-04-26 [2] RSPM (R 4.5.0)
##   jsonlite                   2.0.0      2025-03-27 [2] RSPM (R 4.5.0)
##   KEGGREST                   1.49.2     2025-10-10 [2] Bioconductor 3.22 (R 4.5.1)
##   kernlab                    0.9-33     2024-08-13 [2] RSPM (R 4.5.0)
##   KernSmooth                 2.23-26    2025-01-01 [3] CRAN (R 4.5.1)
##   knitr                      1.50       2025-03-16 [2] RSPM (R 4.5.0)
##   ks                         1.15.1     2025-05-04 [2] RSPM (R 4.5.0)
##   labeling                   0.4.3      2023-08-29 [2] RSPM (R 4.5.0)
##   lambda.r                   1.2.4      2019-09-18 [2] RSPM (R 4.5.0)
##   later                      1.4.4      2025-08-27 [2] RSPM (R 4.5.0)
##   lattice                    0.22-7     2025-04-02 [3] CRAN (R 4.5.1)
##   lazyeval                   0.2.2      2019-03-15 [2] RSPM (R 4.5.0)
##   LearnBayes                 2.15.1     2018-03-18 [2] RSPM (R 4.5.0)
##   leidenAlg                  1.1.5      2025-04-19 [2] RSPM (R 4.5.0)
##   leidenbase                 0.1.35     2025-04-02 [2] RSPM (R 4.5.0)
##   lifecycle                  1.0.4      2023-11-07 [2] RSPM (R 4.5.0)
##   limma                      3.65.7     2025-10-21 [2] Bioconductor 3.22 (R 4.5.1)
##   listenv                    0.9.1      2024-01-29 [2] RSPM (R 4.5.0)
##   litedown                   0.7        2025-04-08 [2] RSPM (R 4.5.0)
##   littler                    0.3.21     2025-03-25 [2] RSPM (R 4.5.1)
##   lme4                       1.1-37     2025-03-26 [2] RSPM (R 4.5.0)
##   lmerTest                   3.1-3      2020-10-23 [2] RSPM (R 4.5.0)
##   lmtest                     0.9-40     2022-03-21 [2] RSPM (R 4.5.0)
##   locfit                     1.5-9.12   2025-03-05 [2] RSPM (R 4.5.0)
##   lubridate                  1.9.4      2024-12-08 [2] RSPM (R 4.5.0)
##   lwgeom                     0.2-14     2024-02-21 [2] RSPM (R 4.5.0)
##   magic                      1.6-1      2022-11-16 [2] RSPM (R 4.5.0)
##   magick                     2.9.0      2025-09-08 [2] RSPM (R 4.5.0)
##   magrittr                   2.0.4      2025-09-12 [2] RSPM (R 4.5.0)
##   mapproj                    1.2.12     2025-05-19 [2] RSPM (R 4.5.0)
##   maps                       3.4.3      2025-05-26 [2] RSPM (R 4.5.0)
##   markdown                   2.0        2025-03-23 [2] RSPM (R 4.5.0)
##   MASS                       7.3-65     2025-02-28 [3] CRAN (R 4.5.1)
##   Matrix                     1.7-4      2025-08-28 [2] RSPM (R 4.5.0)
##   MatrixGenerics             1.21.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   MatrixModels               0.5-4      2025-03-26 [2] RSPM (R 4.5.0)
##   matrixStats                1.5.0      2025-01-07 [2] RSPM (R 4.5.0)
##   maxLik                     1.5-2.1    2024-03-24 [2] RSPM (R 4.5.0)
##   mclust                     6.1.1      2024-04-29 [2] RSPM (R 4.5.0)
##   mcmc                       0.9-8      2023-11-16 [2] RSPM (R 4.5.0)
##   MCMCpack                   1.7-1      2024-08-27 [2] RSPM (R 4.5.0)
##   memoise                    2.0.1      2021-11-26 [2] RSPM (R 4.5.0)
##   memuse                     4.2-3      2023-01-24 [2] RSPM (R 4.5.0)
##   metapod                    1.17.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   methods                  * 4.5.1      2025-10-02 [3] local
##   mgcv                       1.9-3      2025-04-04 [3] CRAN (R 4.5.1)
##   microbenchmark             1.5.0      2024-09-04 [2] RSPM (R 4.5.0)
##   mime                       0.13       2025-03-17 [2] RSPM (R 4.5.0)
##   miniUI                     0.1.2      2025-04-17 [2] RSPM (R 4.5.0)
##   minqa                      1.2.8      2024-08-17 [2] RSPM (R 4.5.0)
##   miscTools                  0.6-28     2023-05-03 [2] RSPM (R 4.5.0)
##   mixtools                   2.0.0.1    2025-03-08 [2] RSPM (R 4.5.0)
##   modelr                     0.1.11     2023-03-22 [2] RSPM (R 4.5.0)
##   msigdbr                    25.1.1     2025-07-21 [2] RSPM (R 4.5.0)
##   multcomp                   1.4-29     2025-10-20 [2] RSPM (R 4.5.0)
##   MultiAssayExperiment       1.35.9     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   multicool                  1.0.1      2024-02-05 [2] RSPM (R 4.5.0)
##   muSpaData                  1.1.0      2025-04-17 [2] Bioconductor 3.22 (R 4.5.0)
##   mvtnorm                    1.3-3      2025-01-10 [2] RSPM (R 4.5.0)
##   nlme                       3.1-168    2025-03-31 [3] CRAN (R 4.5.1)
##   nloptr                     2.2.1      2025-03-17 [2] RSPM (R 4.5.0)
##   NMF                        0.28       2024-08-22 [2] RSPM (R 4.5.1)
##   nnet                       7.3-20     2025-01-01 [3] CRAN (R 4.5.1)
##   nnls                       1.6        2024-10-23 [2] RSPM (R 4.5.0)
##   nnSVG                      1.13.1     2025-05-19 [2] Bioconductor 3.22 (R 4.5.0)
##   numDeriv                   2016.8-1.1 2019-06-06 [2] RSPM (R 4.5.0)
##   openssl                    2.3.4      2025-09-30 [2] RSPM (R 4.5.0)
##   openxlsx                   4.2.8      2025-01-25 [2] RSPM (R 4.5.0)
##   osfr                       0.2.9      2022-09-25 [2] RSPM (R 4.5.0)
##   OSTA                       0.99.33    2025-10-25 [1] Bioconductor
##   OSTA.data                  1.1.2      2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   otel                       0.2.0      2025-08-29 [2] RSPM (R 4.5.0)
##   paletteer                  1.6.0      2024-01-21 [2] RSPM (R 4.5.0)
##   pals                       1.10       2025-03-07 [2] RSPM (R 4.5.0)
##   parallel                   4.5.1      2025-10-02 [3] local
##   parallelly                 1.45.1     2025-07-24 [2] RSPM (R 4.5.0)
##   patchwork                  1.3.2      2025-08-25 [2] RSPM (R 4.5.0)
##   pbapply                    1.7-4      2025-07-20 [2] RSPM (R 4.5.0)
##   pbkrtest                   0.5.5      2025-07-18 [2] RSPM (R 4.5.0)
##   pbmcapply                  1.5.1      2022-04-28 [2] RSPM (R 4.5.0)
##   pbs                        1.1        2013-06-08 [2] RSPM (R 4.5.0)
##   pcaPP                      2.0-5      2024-08-19 [2] RSPM (R 4.5.0)
##   pheatmap                   1.0.13     2025-06-05 [2] RSPM (R 4.5.0)
##   pillar                     1.11.1     2025-09-17 [2] RSPM (R 4.5.0)
##   pkgbuild                   1.4.8      2025-05-26 [2] RSPM (R 4.5.0)
##   pkgconfig                  2.0.3      2019-09-22 [2] RSPM (R 4.5.0)
##   pkgdown                    2.1.3      2025-05-25 [2] RSPM (R 4.5.0)
##   pkgload                    1.4.1      2025-09-23 [2] RSPM (R 4.5.0)
##   plogr                      0.2.0      2018-03-25 [2] RSPM (R 4.5.0)
##   plotly                     4.11.0     2025-06-19 [2] RSPM (R 4.5.0)
##   plyr                       1.8.9      2023-10-02 [2] RSPM (R 4.5.0)
##   png                        0.1-8      2022-11-29 [2] RSPM (R 4.5.0)
##   polyclip                   1.10-7     2024-07-23 [2] RSPM (R 4.5.0)
##   polynom                    1.4-1      2022-04-11 [2] RSPM (R 4.5.0)
##   pracma                     2.4.6      2025-10-22 [2] RSPM (R 4.5.0)
##   praise                     1.0.0      2015-08-11 [2] RSPM (R 4.5.0)
##   preprocessCore             1.71.2     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   prettyunits                1.2.0      2023-09-24 [2] RSPM (R 4.5.0)
##   prismatic                  1.1.2      2024-04-10 [2] RSPM (R 4.5.0)
##   pROC                       1.19.0.1   2025-07-31 [2] RSPM (R 4.5.0)
##   processx                   3.8.6      2025-02-21 [2] RSPM (R 4.5.0)
##   profvis                    0.4.0      2024-09-20 [2] RSPM (R 4.5.0)
##   progress                   1.2.3      2023-12-06 [2] RSPM (R 4.5.0)
##   progressr                  0.17.0     2025-10-15 [2] RSPM (R 4.5.0)
##   promises                   1.4.0      2025-10-22 [2] RSPM (R 4.5.0)
##   proxy                      0.4-27     2022-06-09 [2] RSPM (R 4.5.0)
##   ps                         1.9.1      2025-04-12 [2] RSPM (R 4.5.0)
##   purrr                      1.1.0      2025-07-10 [2] RSPM (R 4.5.0)
##   quadprog                   1.5-8      2019-11-20 [2] RSPM (R 4.5.0)
##   quantreg                   6.1        2025-03-10 [2] RSPM (R 4.5.0)
##   quarto                     1.5.1      2025-09-04 [2] RSPM (R 4.5.0)
##   R.methodsS3                1.8.2      2022-06-13 [2] RSPM (R 4.5.0)
##   R.oo                       1.27.1     2025-05-02 [2] RSPM (R 4.5.0)
##   R.utils                    2.13.0     2025-02-24 [2] RSPM (R 4.5.0)
##   R2HTML                     2.3.4      2024-06-16 [2] RSPM (R 4.5.0)
##   R6                         2.6.1      2025-02-15 [2] RSPM (R 4.5.0)
##   ragg                       1.5.0      2025-09-02 [2] RSPM (R 4.5.0)
##   rainbow                    3.8        2024-01-23 [2] RSPM (R 4.5.0)
##   ranger                     0.17.0     2024-11-08 [2] RSPM (R 4.5.0)
##   RANN                       2.6.2      2024-08-25 [2] RSPM (R 4.5.0)
##   rappdirs                   0.3.3      2021-01-31 [2] RSPM (R 4.5.0)
##   raster                     3.6-32     2025-03-28 [2] RSPM (R 4.5.0)
##   RBGL                       1.85.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   rbibutils                  2.3        2024-10-04 [2] RSPM (R 4.5.0)
##   rcmdcheck                  1.4.0      2021-09-27 [2] RSPM (R 4.5.0)
##   RColorBrewer               1.1-3      2022-04-03 [2] RSPM (R 4.5.0)
##   Rcpp                       1.1.0      2025-07-02 [2] RSPM (R 4.5.0)
##   RcppAnnoy                  0.0.22     2024-01-23 [2] RSPM (R 4.5.0)
##   RcppArmadillo              15.0.2-2   2025-09-19 [2] RSPM (R 4.5.0)
##   RcppDist                   0.1.1.1    2025-06-12 [2] RSPM (R 4.5.0)
##   RcppEigen                  0.3.4.0.2  2024-08-24 [2] RSPM (R 4.5.0)
##   RcppHNSW                   0.6.0      2024-02-04 [2] RSPM (R 4.5.0)
##   RcppHungarian              0.3        2023-09-05 [2] RSPM (R 4.5.0)
##   RcppML                     0.3.7      2021-09-21 [2] RSPM (R 4.5.0)
##   RcppProgress               0.4.2      2020-02-06 [2] RSPM (R 4.5.0)
##   RcppTOML                   0.2.3      2025-03-08 [2] RSPM (R 4.5.0)
##   RCurl                      1.98-1.17  2025-03-22 [2] RSPM (R 4.5.0)
##   rdist                      0.0.5      2020-05-04 [2] RSPM (R 4.5.0)
##   Rdpack                     2.6.4      2025-04-09 [2] RSPM (R 4.5.0)
##   readr                      2.1.5      2024-01-10 [2] RSPM (R 4.5.0)
##   reformulas                 0.4.1      2025-04-30 [2] RSPM (R 4.5.0)
##   refund                     0.1-37     2024-09-20 [2] RSPM (R 4.5.0)
##   registry                   0.5-1      2019-03-05 [2] RSPM (R 4.5.0)
##   rematch2                   2.1.2      2020-05-01 [2] RSPM (R 4.5.0)
##   remotes                    2.5.0      2024-03-17 [2] RSPM (R 4.5.0)
##   rentrez                    1.2.4      2025-06-11 [2] RSPM (R 4.5.0)
##   reshape2                   1.4.4      2020-04-09 [2] RSPM (R 4.5.0)
##   restfulr                   0.0.16     2025-06-27 [2] RSPM (R 4.5.1)
##   reticulate                 1.43.0     2025-07-21 [2] RSPM (R 4.5.0)
##   rhdf5                      2.53.6     2025-10-09 [2] Bioconductor 3.22 (R 4.5.1)
##   rhdf5filters               1.21.4     2025-10-14 [2] Bioconductor 3.22 (R 4.5.1)
##   Rhdf5lib                   1.31.1     2025-10-14 [2] Bioconductor 3.22 (R 4.5.1)
##   RhpcBLASctl                0.23-42    2023-02-11 [2] RSPM (R 4.5.0)
##   Rhtslib                    3.5.1      2025-10-20 [2] Bioconductor 3.22 (R 4.5.1)
##   Rigraphlib                 1.1.2      2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   rjson                      0.2.23     2024-09-16 [2] RSPM (R 4.5.0)
##   rlang                      1.1.6      2025-04-11 [2] RSPM (R 4.5.0)
##   RLRsim                     3.1-8      2022-03-16 [2] RSPM (R 4.5.0)
##   rmarkdown                  2.30       2025-09-28 [2] RSPM (R 4.5.0)
##   rngtools                   1.5.2      2021-09-20 [2] RSPM (R 4.5.0)
##   robustbase                 0.99-6     2025-09-04 [2] RSPM (R 4.5.0)
##   ROCR                       1.0-11     2020-05-02 [2] RSPM (R 4.5.0)
##   roxygen2                   7.3.3      2025-09-03 [2] RSPM (R 4.5.0)
##   rpart                      4.1.24     2025-01-07 [3] CRAN (R 4.5.1)
##   rprojroot                  2.1.1      2025-08-26 [2] RSPM (R 4.5.0)
##   RProtoBufLib               2.21.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   Rsamtools                  2.25.3     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   RSpectra                   0.16-2     2024-07-18 [2] RSPM (R 4.5.0)
##   RSQLite                    2.4.3      2025-08-20 [2] RSPM (R 4.5.0)
##   rstatix                    0.7.3      2025-10-18 [2] RSPM (R 4.5.0)
##   rstudioapi                 0.17.1     2024-10-22 [2] RSPM (R 4.5.0)
##   rsvd                       1.0.5      2021-04-16 [2] RSPM (R 4.5.0)
##   rtracklayer                1.69.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   RTriangle                  1.6-0.15   2025-04-14 [2] RSPM (R 4.5.0)
##   Rtsne                      0.17       2023-12-07 [2] RSPM (R 4.5.0)
##   RUnit                      0.4.33.1   2025-06-17 [2] RSPM (R 4.5.0)
##   rversions                  3.0.0      2025-10-09 [2] RSPM (R 4.5.0)
##   rvest                      1.0.5      2025-08-29 [2] RSPM (R 4.5.0)
##   s2                         1.1.9      2025-05-23 [2] RSPM (R 4.5.0)
##   S4Arrays                   1.9.1      2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   S4Vectors                  0.47.5     2025-10-24 [2] Bioconductor 3.22 (R 4.5.1)
##   S7                         0.2.0      2024-11-07 [2] RSPM (R 4.5.0)
##   sandwich                   3.1-1      2024-09-15 [2] RSPM (R 4.5.0)
##   sass                       0.4.10     2025-04-11 [2] RSPM (R 4.5.0)
##   ScaledMatrix               1.17.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   scales                     1.4.0      2025-04-24 [2] RSPM (R 4.5.0)
##   scam                       1.2-20     2025-10-14 [2] RSPM (R 4.5.0)
##   scater                     1.37.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   scattermore                1.2        2023-06-12 [2] RSPM (R 4.5.0)
##   scatterpie                 0.2.6      2025-09-12 [2] RSPM (R 4.5.0)
##   sccore                     1.0.6      2025-04-13 [2] RSPM (R 4.5.0)
##   scico                      1.5.0      2023-08-14 [2] RSPM (R 4.5.0)
##   scider                     1.7.3      2025-10-15 [2] Bioconductor 3.22 (R 4.5.1)
##   scran                      1.37.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   scrapper                   1.3.17     2025-10-23 [2] Bioconductor 3.22 (R 4.5.1)
##   sctransform                0.4.2      2025-04-30 [2] RSPM (R 4.5.0)
##   scuttle                    1.19.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   segmented                  2.1-4      2025-02-28 [2] RSPM (R 4.5.0)
##   selectr                    0.4-2      2019-11-20 [2] RSPM (R 4.5.0)
##   Seqinfo                    0.99.3     2025-10-23 [2] Bioconductor 3.22 (R 4.5.1)
##   sessioninfo                1.2.3      2025-02-05 [2] RSPM (R 4.5.0)
##   Seurat                     5.3.0      2025-04-23 [2] RSPM (R 4.5.0)
##   SeuratObject               5.2.0      2025-08-27 [2] RSPM (R 4.5.0)
##   sf                         1.0-21     2025-05-15 [2] RSPM (R 4.5.0)
##   SFEData                    1.11.0     2025-04-17 [2] Bioconductor 3.22 (R 4.5.0)
##   sfheaders                  0.4.4      2024-01-17 [2] RSPM (R 4.5.0)
##   shape                      1.4.6.1    2024-02-23 [2] RSPM (R 4.5.0)
##   shiny                      1.11.1     2025-07-03 [2] RSPM (R 4.5.0)
##   shinydashboard             0.7.3      2025-04-21 [2] RSPM (R 4.5.0)
##   shinyWidgets               0.9.0      2025-02-21 [2] RSPM (R 4.5.0)
##   simpleSeg                  1.11.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   SingleCellExperiment       1.31.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   SingleR                    2.11.4     2025-10-19 [2] Bioconductor 3.22 (R 4.5.1)
##   sitmo                      2.0.2      2021-10-13 [2] RSPM (R 4.5.0)
##   smoothr                    1.2.1      2025-10-21 [2] RSPM (R 4.5.0)
##   snakecase                  0.11.1     2023-08-27 [2] RSPM (R 4.5.0)
##   snow                       0.4-4      2021-10-27 [2] RSPM (R 4.5.0)
##   sosta                      1.1.4      2025-10-24 [2] Bioconductor 3.22 (R 4.5.1)
##   sourcetools                0.1.7-1    2023-02-01 [2] RSPM (R 4.5.0)
##   sp                         2.2-0      2025-02-01 [2] RSPM (R 4.5.0)
##   SpaceTrooper               0.99.49    2025-10-24 [2] Bioconductor 3.22 (R 4.5.1)
##   spacexr                    1.1.1      2025-10-10 [2] Bioconductor 3.22 (R 4.5.1)
##   spam                       2.11-1     2025-01-20 [2] RSPM (R 4.5.0)
##   SparseArray                1.9.1      2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   SparseM                    1.84-2     2024-07-17 [2] RSPM (R 4.5.0)
##   sparseMatrixStats          1.21.0     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   spatial                    7.3-18     2025-01-01 [3] CRAN (R 4.5.1)
##   spatialEco                 2.0-3      2025-09-30 [2] RSPM (R 4.5.0)
##   SpatialExperiment          1.19.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   SpatialExperimentIO        1.1.0      2025-04-20 [2] Bioconductor 3.22 (R 4.5.0)
##   spatialFDA                 1.1.21     2025-10-10 [2] Bioconductor 3.22 (R 4.5.1)
##   SpatialFeatureExperiment   1.11.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   spatialLIBD                1.21.6     2025-09-18 [2] Bioconductor 3.22 (R 4.5.1)
##   SpatialPack                0.4-1      2024-09-29 [2] RSPM (R 4.5.0)
##   spatialreg                 1.4-2      2025-09-06 [2] RSPM (R 4.5.0)
##   spatstat                   3.4-1      2025-09-28 [2] RSPM (R 4.5.0)
##   spatstat.data              3.1-9      2025-10-18 [2] RSPM (R 4.5.0)
##   spatstat.explore           3.5-3      2025-09-22 [2] RSPM (R 4.5.0)
##   spatstat.geom              3.6-0      2025-09-20 [2] RSPM (R 4.5.0)
##   spatstat.linnet            3.3-2      2025-09-24 [2] RSPM (R 4.5.0)
##   spatstat.model             3.4-2      2025-09-28 [2] RSPM (R 4.5.0)
##   spatstat.random            3.4-2      2025-09-21 [2] RSPM (R 4.5.0)
##   spatstat.sparse            3.1-0      2024-06-21 [2] RSPM (R 4.5.0)
##   spatstat.univar            3.1-4      2025-07-13 [2] RSPM (R 4.5.0)
##   spatstat.utils             3.2-0      2025-09-20 [2] RSPM (R 4.5.0)
##   spData                     2.3.4      2025-01-08 [2] RSPM (R 4.5.0)
##   spdep                      1.4-1      2025-08-31 [2] RSPM (R 4.5.0)
##   spicyR                     1.21.9     2025-10-15 [2] Bioconductor 3.22 (R 4.5.1)
##   splines                    4.5.1      2025-10-02 [3] local
##   SpotSweeper                1.5.1      2025-10-15 [2] Bioconductor 3.22 (R 4.5.1)
##   Statial                    1.11.7     2025-10-15 [2] Bioconductor 3.22 (R 4.5.1)
##   statmod                    1.5.1      2025-10-09 [2] RSPM (R 4.5.0)
##   stats                    * 4.5.1      2025-10-02 [3] local
##   stats4                     4.5.1      2025-10-02 [3] local
##   STexampleData              1.17.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   stringi                    1.8.7      2025-03-27 [2] RSPM (R 4.5.0)
##   stringr                    1.5.2      2025-09-08 [2] RSPM (R 4.5.0)
##   SummarizedExperiment       1.39.2     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   survival                   3.8-3      2024-12-17 [3] CRAN (R 4.5.1)
##   svglite                    2.2.2      2025-10-21 [2] RSPM (R 4.5.0)
##   svgPanZoom                 0.3.4      2020-02-15 [2] RSPM (R 4.5.0)
##   sys                        3.4.3      2024-10-04 [2] RSPM (R 4.5.0)
##   systemfonts                1.3.1      2025-10-01 [2] RSPM (R 4.5.0)
##   tcltk                      4.5.1      2025-10-02 [3] local
##   tensor                     1.5.1      2025-06-17 [2] RSPM (R 4.5.0)
##   TENxIO                     1.11.5     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   terra                      1.8-70     2025-09-27 [2] RSPM (R 4.5.0)
##   testthat                   3.2.3      2025-01-13 [2] RSPM (R 4.5.0)
##   textshaping                1.0.4      2025-10-10 [2] RSPM (R 4.5.0)
##   TH.data                    1.1-4      2025-09-02 [2] RSPM (R 4.5.0)
##   tibble                     3.3.0      2025-06-08 [2] RSPM (R 4.5.0)
##   tidygraph                  1.3.1      2024-01-30 [2] RSPM (R 4.5.0)
##   tidyr                      1.3.1      2024-01-24 [2] RSPM (R 4.5.0)
##   tidyselect                 1.2.1      2024-03-11 [2] RSPM (R 4.5.0)
##   tidytree                   0.4.6      2023-12-12 [2] RSPM (R 4.5.0)
##   tiff                       0.1-12     2023-11-28 [2] RSPM (R 4.5.0)
##   timechange                 0.3.0      2024-01-18 [2] RSPM (R 4.5.0)
##   tinytex                    0.57       2025-04-15 [2] RSPM (R 4.5.0)
##   tools                      4.5.1      2025-10-02 [3] local
##   treeio                     1.33.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   treekoR                    1.17.0     2025-04-15 [2] Bioconductor 3.22 (R 4.5.0)
##   triebeard                  0.4.1      2023-03-04 [2] RSPM (R 4.5.0)
##   tweenr                     2.0.3      2024-02-26 [2] RSPM (R 4.5.0)
##   tzdb                       0.5.0      2025-03-15 [2] RSPM (R 4.5.0)
##   UCSC.utils                 1.5.0      2025-04-17 [2] Bioconductor 3.22 (R 4.5.0)
##   units                      1.0-0      2025-10-09 [2] RSPM (R 4.5.0)
##   urlchecker                 1.0.1      2021-11-30 [2] RSPM (R 4.5.0)
##   urltools                   1.7.3.1    2025-06-12 [2] RSPM (R 4.5.0)
##   usethis                    3.2.1      2025-09-06 [2] RSPM (R 4.5.0)
##   utf8                       1.2.6      2025-06-08 [2] RSPM (R 4.5.0)
##   utils                    * 4.5.1      2025-10-02 [3] local
##   uwot                       0.2.3      2025-02-24 [2] RSPM (R 4.5.0)
##   V8                         8.0.1      2025-10-10 [2] RSPM (R 4.5.0)
##   vctrs                      0.6.5      2023-12-01 [2] RSPM (R 4.5.0)
##   vipor                      0.4.7      2023-12-18 [2] RSPM (R 4.5.0)
##   viridis                    0.6.5      2024-01-29 [2] RSPM (R 4.5.0)
##   viridisLite                0.4.2      2023-05-02 [2] RSPM (R 4.5.0)
##   VisiumIO                   1.5.11     2025-10-14 [2] Bioconductor 3.22 (R 4.5.1)
##   Voyager                    1.11.0     2025-04-20 [2] Bioconductor 3.22 (R 4.5.0)
##   vroom                      1.6.6      2025-09-19 [2] RSPM (R 4.5.0)
##   waldo                      0.6.2      2025-07-11 [2] RSPM (R 4.5.0)
##   whisker                    0.4.1      2022-12-05 [2] RSPM (R 4.5.0)
##   withr                      3.0.2      2024-10-28 [2] RSPM (R 4.5.0)
##   wk                         0.9.4      2024-10-11 [2] RSPM (R 4.5.0)
##   wrMisc                     1.15.4     2025-06-18 [2] RSPM (R 4.5.0)
##   xfun                       0.53       2025-08-19 [2] RSPM (R 4.5.0)
##   xgboost                    1.7.11.1   2025-05-15 [2] RSPM (R 4.5.0)
##   XML                        3.99-0.19  2025-08-22 [2] RSPM (R 4.5.0)
##   xml2                       1.4.0      2025-08-20 [2] RSPM (R 4.5.0)
##   xopen                      1.0.1      2024-04-25 [2] RSPM (R 4.5.0)
##   xtable                     1.8-4      2019-04-21 [2] RSPM (R 4.5.0)
##   XVector                    0.49.1     2025-10-07 [2] Bioconductor 3.22 (R 4.5.1)
##   yaml                       2.3.10     2024-07-26 [2] RSPM (R 4.5.0)
##   yulab.utils                0.2.1      2025-08-19 [2] RSPM (R 4.5.0)
##   zeallot                    0.2.0      2025-05-27 [2] RSPM (R 4.5.0)
##   zellkonverter              1.19.3     2025-10-23 [2] Bioconductor 3.22 (R 4.5.1)
##   zip                        2.3.3      2025-05-13 [2] RSPM (R 4.5.0)
##   zoo                        1.8-14     2025-04-10 [2] RSPM (R 4.5.0)
##  
##   [1] /tmp/RtmpVdWwDN/Rinstbe3532beb8
##   [2] /usr/local/lib/R/site-library
##   [3] /usr/local/lib/R/library
##   * ── Packages attached to the search path.
##  
##  ─ Python configuration ────────────────────────────────────────────────────
##   Python is not available
##  
##  ───────────────────────────────────────────────────────────────────────────
```

---

## Appendix A — Acknowledgments – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/apx-acknowledgments.html

**Contents:**
- Table of contents
- Appendix A — Acknowledgments
- A.1 Authors and contributors
- A.2 Bioconductor
- A.3 BiocBook
- A.4 Additional acknowledgements and resources
- A.5 Feedback and suggestions
- References

The following individuals have contributed to developing the contents of this book (in alphabetical order):

🇮🇹 Ilaria Billato, University of Padova, Italy 🇨🇭 Peiying Cai, University of Zurich, Zurich, Switzerland 🇺🇸 Leonardo Collado-Torres, Lieber Institute for Brain Development, Baltimore, MD, United States 🇪🇸 Helena L. Crowell, National Center for Genomic Analysis, Barcelona, Spain 🇨🇭 Estella Yixing Dong, CHUV and University of Lausanne, Lausanne, Switzerland 🇨🇭 Martin Emons, University of Zurich, Zurich, Switzerland 🇦🇺 Shila Ghazanfar, University of Sydney, Sydney, Australia 🇨🇭 Raphael Gottardo, CHUV and University of Lausanne, Lausanne, Switzerland 🇨🇭 Samuel Gunz, University of Zurich, Zurich, Switzerland 🇺🇸 Boyi Guo, Johns Hopkins University, Baltimore, MD, United States 🇺🇸 Stephanie C. Hicks, Johns Hopkins University, Baltimore, MD, United States 🇩🇪 Artür Manukyan, Max Delbrück Center for Molecular Medicine, Berlin, Germany 🇮🇹 Dario Righelli, University of Naples Federico II, Italy 🇺🇸 Keri Martinowich, Lieber Institute for Brain Development, Baltimore, MD, United States 🇺🇸 Kristen Maynard, Lieber Institute for Brain Development, Baltimore, MD, United States 🇦🇺 Pratibha Panwar, University of Sydney, Sydney, Australia 🇦🇺 Ellis Patrick, University of Sydney, Australia 🇦🇺 Shreya Rao, University of Sydney, Australia 🇮🇹 Davide Risso, University of Padova, Italy 🇨🇭 Mark D. Robinson, University of Zurich, Zurich, Switzerland 🇦🇺 Callum Sargeant, Walter and Eliza Hall Institute, Melbourne, Australia 🇨🇭 Jieran Sun, CHUV and University of Lausanne, Lausanne, Switzerland 🇺🇸 Michael Totty, Johns Hopkins University, Baltimore, MD, United States 🇺🇸 Lukas M. Weber, Boston University, Boston, MA, United States

We are grateful to members of the Bioconductor Core Team for assistance with the creation and maintenance of the book and its infrastructure, specifically (in alphabetical order):

🇺🇸 Vince Carey, Harvard Medical School, Boston, MA, United States 🇺🇸 Lori Ann (Shepherd) Kern, Roswell Park Comprehensive Cancer Center, Buffalo, NY, United States 🇺🇸 Alexandru Mahmoud, Harvard Medical School, Boston, MA, United States

We are also grateful to the Bioconductor community for ongoing feedback, discussion, and additional development assistance.

This book is built using the BiocBook package, developed by Jacques Serizay for building Quarto books with Bioconductor. More details on BiocBook can be found in the BiocBook book.

This book is inspired by the Orchestrating Single-Cell Analysis with Bioconductor (OSCA) book (Amezquita et al. 2020) on analysis workflows for single-cell data using R and Bioconductor.

Details on data preprocessing procedures for 10x Genomics Visium data can be found in our related online book Visium data preprocessing.

Feedback and suggestions may be provided as GitHub issues for discussion with the maintainers.

---

## 35 Imputation – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/crs-imputation.html

**Contents:**
- Table of contents
- 35 Imputation
- 35.1 Preamble
  - 35.1.1 Introduction
  - 35.1.2 Dependencies
- 35.2 Data import
  - 35.2.1 Xenium
  - 35.2.2 Chromium
- 35.3 Analysis
  - 35.3.1 Integration
  - 35.3.2 Selection
  - 35.3.3 Aggregation
- 35.4 Downstream
  - 35.4.1 Visualization
  - 35.4.2 Comparison
- 35.5 Other methods
- 35.6 Appendix
  - References

As was previously discussed, most commonly employed imaging-based ST assays can resolve 100s to 1000s features. Meanwhile, non-spatially resolved single-cell assays are able to capture transcripts across 10,000 gene features. To allow estimating the expression of genes that may not be available in a ST assay, we would like to integrate spatially resolved data with scRNA-seq data using common features, in order to predict missing features using nearest neighbors (i.e., transcriptionally similar) cells.

The analyses demonstrated here will use 313-plex Xenium data (10x Genomics) of a human breast cancer biopsy section and the Chromium Single Cell Gene Expression Flex applied to FFPE tissues (scFFPE-Seq) assay with around 18,000 features (Janesick et al. 2023).

We now load the single cell FFPE RNA-Seq assay. To streamline the demonstration, we consolidate some of the cell type annotations provided by 10x Genomics (i.e., Annotation) into the scRNA-seq assay. The single-cell assay has 18,082 features, some of which are available in the Xenium assay as well.

To accomplish data transfer across cells of either two assays (scRNA-seq and imaging-based ST), we first need to find cells that are similar between the two datasets. To this end, we use the common genes of both assays to integrate both datasets into a joint embedding space. Here, the objective is to find the nearest scRNA-seq cell neighbors of each Xenium cell in the joint embedding space, assuming that these cells will have similar transcriptional profiles.

We can integrate them on a transcriptional level; here, using harmony. To this end, we first consolidate the scRNA-seq and Xenium data into one object:

We now filter out cells with too few counts, and then perform PC-based harmony integration:

Let us now visualize the embedding of both Xenium and scRNA-seq cells to assess the mixing of observations from both datasets. We also check if scRNA-seq cells are well-partitioned given their annotations:

Here, we choose a small subset of features to transfer onto the Xenium assay. For this purpose, we test for differentially expressed genes (DEGs) between cell types (Annotation column), and select the top-20 markers for each:

Now that we have shown there is a correction for batch effects between Xenium and Chromium assays, we can transfer counts from single-cell onto Xenium data by identifying the k-nearest neighbors (kNNs) of each Xenium cell in the Chromium data, and imputing missing genes by aggregating their profile across kNNs (here, using mean expression).

We now create two new SpatialExperiment objects by i) subsetting cells that passed our minimal filtering, and ii) replacing observed by imputed counts in one object:

We can now compare imputed to observed counts. Here, we visualize ACTA2, which is included in both assays, as well as KRT17, which also marks myoepithelial cells:

As a more systematic comparison, we can visualize the correlation of cell-wise expression values (using shared features only) between observed and imputed data:

We observe the highest correlation between observed and imputed data for KRT7; let’s confirm this by visualizing the gene’s expression in space:

Genes that exhibit the lowest correlation tend to be rarely expressed. This arguably makes it difficult to identify similar Chromium cells and, in turn, accurately transfer information between both assays. By contrast, highly correlated genes are detected in a decent proportion of cells:

Alternatively, we can use other R/Python frameworks to integrate imaging-based ST assays with scRNA-seq datasets, and impute missing features. Some of these methods could be used through R using packages such as reticulate and basilisk; see Chapter 7.

Tangram: is available as a Python module through scvi-tools (Biancalani et al. 2021). The tool performs a softmax optimization to generate a probabilistic mapping between cells of scRNA-seq data and voxels (cells or spots) of ST data, which is then used to transfer labels or feature profiles across datasets.

LIGER: is available in R via rliger (Welch et al. 2019), and incorporates a similar workflow performed in this chapter using harmony. The only difference between these approaches is how the joint embedding is obtained; here, LIGER uses non-negative matrix factorization (NMF). LIGER has been originally proposed to perform this task for scRNA-seq and scATAC-seq assays.

**Examples:**

Example 1 (unknown):
```unknown
library(DropletUtils)
library(ggspavis)
library(harmony)
library(igraph)
library(OSTA.data)
library(patchwork)
library(RANN)
library(scran)
library(scater)
library(SpatialExperiment)
library(SpatialExperimentIO)
```

Example 2 (r):
```r
library(DropletUtils)
library(ggspavis)
library(harmony)
library(igraph)
library(OSTA.data)
library(patchwork)
library(RANN)
library(scran)
library(scater)
library(SpatialExperiment)
library(SpatialExperimentIO)
```

Example 3 (r):
```r
library(DropletUtils)
library(ggspavis)
library(harmony)
library(igraph)
library(OSTA.data)
library(patchwork)
library(RANN)
library(scran)
library(scater)
library(SpatialExperiment)
library(SpatialExperimentIO)
```

Example 4 (unknown):
```unknown
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
spe <- readXeniumSXE(td)
spe$sample_id <- "Xenium"
dim(spe)
```

Example 5 (r):
```r
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
spe <- readXeniumSXE(td)
spe$sample_id <- "Xenium"
dim(spe)
```

Example 6 (r):
```r
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
spe <- readXeniumSXE(td)
spe$sample_id <- "Xenium"
dim(spe)
```

Example 7 (unknown):
```unknown
##  [1]    313 167780
```

Example 8 (unknown):
```unknown
##  [1]    313 167780
```

Example 9 (unknown):
```unknown
id <- "Chromium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
h5 <- file.path(td, "filtered_feature_bc_matrix.h5")
sce <- read10xCounts(h5, col.names=TRUE)
sce$sample_id <- "Chromium"
# set gene symbols as feature names
rownames(sce) <- make.unique(rowData(sce)$Symbol)
# retrieve cell type labels
fs <- list.files(td, full.names=TRUE)
csv <- grep("csv$", fs, value=TRUE)
cd <- read.csv(csv, row.names=1)
colData(sce)[names(cd)] <- cd[colnames(sce), ]
dim(sce)
```

Example 10 (r):
```r
id <- "Chromium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
h5 <- file.path(td, "filtered_feature_bc_matrix.h5")
sce <- read10xCounts(h5, col.names=TRUE)
sce$sample_id <- "Chromium"
# set gene symbols as feature names
rownames(sce) <- make.unique(rowData(sce)$Symbol)
# retrieve cell type labels
fs <- list.files(td, full.names=TRUE)
csv <- grep("csv$", fs, value=TRUE)
cd <- read.csv(csv, row.names=1)
colData(sce)[names(cd)] <- cd[colnames(sce), ]
dim(sce)
```

Example 11 (r):
```r
id <- "Chromium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
h5 <- file.path(td, "filtered_feature_bc_matrix.h5")
sce <- read10xCounts(h5, col.names=TRUE)
sce$sample_id <- "Chromium"
# set gene symbols as feature names
rownames(sce) <- make.unique(rowData(sce)$Symbol)
# retrieve cell type labels
fs <- list.files(td, full.names=TRUE)
csv <- grep("csv$", fs, value=TRUE)
cd <- read.csv(csv, row.names=1)
colData(sce)[names(cd)] <- cd[colnames(sce), ]
dim(sce)
```

Example 12 (unknown):
```unknown
##  [1] 18082 30365
```

Example 13 (unknown):
```unknown
##  [1] 18082 30365
```

Example 14 (unknown):
```unknown
# concatenate objects
gs <- intersect(rownames(spe), rownames(sce))
cd <- intersect(names(colData(spe)), names(colData(sce)))
obj <- lapply(list(spe, sce), \(obj) {
    obj <- obj[gs, ]
    y <- as(assay(obj), "dgCMatrix")
    SingleCellExperiment(
        assays=list(counts=y),
        colData=colData(obj)[cd])
}) |> do.call(what=cbind)
# add single-cell annotations
lab <- match(colnames(obj), colnames(sce))
obj$Annotation <- sce$Annotation[lab]
```

Example 15 (r):
```r
# concatenate objects
gs <- intersect(rownames(spe), rownames(sce))
cd <- intersect(names(colData(spe)), names(colData(sce)))
obj <- lapply(list(spe, sce), \(obj) {
    obj <- obj[gs, ]
    y <- as(assay(obj), "dgCMatrix")
    SingleCellExperiment(
        assays=list(counts=y),
        colData=colData(obj)[cd])
}) |> do.call(what=cbind)
# add single-cell annotations
lab <- match(colnames(obj), colnames(sce))
obj$Annotation <- sce$Annotation[lab]
```

Example 16 (r):
```r
# concatenate objects
gs <- intersect(rownames(spe), rownames(sce))
cd <- intersect(names(colData(spe)), names(colData(sce)))
obj <- lapply(list(spe, sce), \(obj) {
    obj <- obj[gs, ]
    y <- as(assay(obj), "dgCMatrix")
    SingleCellExperiment(
        assays=list(counts=y),
        colData=colData(obj)[cd])
}) |> do.call(what=cbind)
# add single-cell annotations
lab <- match(colnames(obj), colnames(sce))
obj$Annotation <- sce$Annotation[lab]
```

Example 17 (unknown):
```unknown
# minimal filtering
obj <- obj[, colSums(counts(obj)) > 20]
# log-library size normalization 
obj <- logNormCounts(obj)
# principal component analysis
# (w/o additional feature selection)
obj <- runPCA(obj, name=".PCA")
# 'harmony' integration
# (keeping uncorrected PCs)
pcs <- RunHarmony(
    data_mat=reducedDim(obj, ".PCA"), 
    meta_data=obj$sample_id, 
    verbose=FALSE)
```

Example 18 (r):
```r
# minimal filtering
obj <- obj[, colSums(counts(obj)) > 20]
# log-library size normalization 
obj <- logNormCounts(obj)
# principal component analysis
# (w/o additional feature selection)
obj <- runPCA(obj, name=".PCA")
# 'harmony' integration
# (keeping uncorrected PCs)
pcs <- RunHarmony(
    data_mat=reducedDim(obj, ".PCA"), 
    meta_data=obj$sample_id, 
    verbose=FALSE)
```

Example 19 (r):
```r
# minimal filtering
obj <- obj[, colSums(counts(obj)) > 20]
# log-library size normalization 
obj <- logNormCounts(obj)
# principal component analysis
# (w/o additional feature selection)
obj <- runPCA(obj, name=".PCA")
# 'harmony' integration
# (keeping uncorrected PCs)
pcs <- RunHarmony(
    data_mat=reducedDim(obj, ".PCA"), 
    meta_data=obj$sample_id, 
    verbose=FALSE)
```

Example 20 (unknown):
```unknown
##  Warning: Quick-TRANSfer stage steps exceeded maximum (= 9455000)
##  Warning: Quick-TRANSfer stage steps exceeded maximum (= 9455000)
##  Warning: Quick-TRANSfer stage steps exceeded maximum (= 9455000)
```

Example 21 (unknown):
```unknown
##  Warning: Quick-TRANSfer stage steps exceeded maximum (= 9455000)
##  Warning: Quick-TRANSfer stage steps exceeded maximum (= 9455000)
##  Warning: Quick-TRANSfer stage steps exceeded maximum (= 9455000)
```

Example 22 (unknown):
```unknown
reducedDim(obj, "PCA") <- pcs
# dimensionality reduction before/after 
# integration (for visualization only)
obj <- runUMAP(obj, dimred=".PCA", name=".UMAP")
obj <- runUMAP(obj, dimred="PCA", name="UMAP")
```

Example 23 (r):
```r
reducedDim(obj, "PCA") <- pcs
# dimensionality reduction before/after 
# integration (for visualization only)
obj <- runUMAP(obj, dimred=".PCA", name=".UMAP")
obj <- runUMAP(obj, dimred="PCA", name="UMAP")
```

Example 24 (r):
```r
reducedDim(obj, "PCA") <- pcs
# dimensionality reduction before/after 
# integration (for visualization only)
obj <- runUMAP(obj, dimred=".PCA", name=".UMAP")
obj <- runUMAP(obj, dimred="PCA", name="UMAP")
```

Example 25 (unknown):
```unknown
.obj <- obj[, obj$sample_id == "Chromium"]
plotUMAP(obj, colour_by="sample_id", point_size=0, dimred=".UMAP") + ggtitle("uncorrected") +
plotUMAP(obj, colour_by="sample_id", point_size=0) + ggtitle("corrected") +
plotUMAP(.obj, colour_by="Annotation", point_size=0) + ggtitle("Chromium") +
plot_layout(nrow=1, guides="collect") &
    guides(col=guide_legend(override.aes=list(alpha=1, size=2))) &
    theme_void() & theme(
        aspect.ratio=1, 
        legend.key.size=unit(0, "pt"),
        plot.title=element_text(hjust=0.5))
```

Example 26 (r):
```r
.obj <- obj[, obj$sample_id == "Chromium"]
plotUMAP(obj, colour_by="sample_id", point_size=0, dimred=".UMAP") + ggtitle("uncorrected") +
plotUMAP(obj, colour_by="sample_id", point_size=0) + ggtitle("corrected") +
plotUMAP(.obj, colour_by="Annotation", point_size=0) + ggtitle("Chromium") +
plot_layout(nrow=1, guides="collect") &
    guides(col=guide_legend(override.aes=list(alpha=1, size=2))) &
    theme_void() & theme(
        aspect.ratio=1, 
        legend.key.size=unit(0, "pt"),
        plot.title=element_text(hjust=0.5))
```

Example 27 (r):
```r
.obj <- obj[, obj$sample_id == "Chromium"]
plotUMAP(obj, colour_by="sample_id", point_size=0, dimred=".UMAP") + ggtitle("uncorrected") +
plotUMAP(obj, colour_by="sample_id", point_size=0) + ggtitle("corrected") +
plotUMAP(.obj, colour_by="Annotation", point_size=0) + ggtitle("Chromium") +
plot_layout(nrow=1, guides="collect") &
    guides(col=guide_legend(override.aes=list(alpha=1, size=2))) &
    theme_void() & theme(
        aspect.ratio=1, 
        legend.key.size=unit(0, "pt"),
        plot.title=element_text(hjust=0.5))
```

Example 28 (unknown):
```unknown
# normalize
sce <- logNormCounts(sce)
# test for differentially expressed genes 
# (DEGs) to identify subpopulation markers
colLabels(sce) <- sce$Annotation
mgs <- findMarkers(sce, test="wilcox", direction="up")
# get top markers per cell type
top <- lapply(names(mgs), \(k) {
    df <- mgs[[k]][, c("FDR", "summary.AUC")]
    g <- head(rownames(df), 20)
    data.frame(k, g, df[g, ])
}) |> do.call(what=rbind)
rownames(top) <- NULL
head(top)
```

Example 29 (r):
```r
# normalize
sce <- logNormCounts(sce)
# test for differentially expressed genes 
# (DEGs) to identify subpopulation markers
colLabels(sce) <- sce$Annotation
mgs <- findMarkers(sce, test="wilcox", direction="up")
# get top markers per cell type
top <- lapply(names(mgs), \(k) {
    df <- mgs[[k]][, c("FDR", "summary.AUC")]
    g <- head(rownames(df), 20)
    data.frame(k, g, df[g, ])
}) |> do.call(what=rbind)
rownames(top) <- NULL
head(top)
```

Example 30 (r):
```r
# normalize
sce <- logNormCounts(sce)
# test for differentially expressed genes 
# (DEGs) to identify subpopulation markers
colLabels(sce) <- sce$Annotation
mgs <- findMarkers(sce, test="wilcox", direction="up")
# get top markers per cell type
top <- lapply(names(mgs), \(k) {
    df <- mgs[[k]][, c("FDR", "summary.AUC")]
    g <- head(rownames(df), 20)
    data.frame(k, g, df[g, ])
}) |> do.call(what=rbind)
rownames(top) <- NULL
head(top)
```

Example 31 (unknown):
```unknown
##          k     g           FDR summary.AUC
##  1 B Cells  CD74  0.000000e+00   0.9477608
##  2 B Cells MS4A1  0.000000e+00   0.8773396
##  3 B Cells CXCR4 9.594950e-304   0.8271647
##  4 B Cells SP140 4.172406e-229   0.7843702
##  5 B Cells BANK1 1.321886e-228   0.7840307
##  6 B Cells CIITA  0.000000e+00   0.8615623
```

Example 32 (unknown):
```unknown
##          k     g           FDR summary.AUC
##  1 B Cells  CD74  0.000000e+00   0.9477608
##  2 B Cells MS4A1  0.000000e+00   0.8773396
##  3 B Cells CXCR4 9.594950e-304   0.8271647
##  4 B Cells SP140 4.172406e-229   0.7843702
##  5 B Cells BANK1 1.321886e-228   0.7840307
##  6 B Cells CIITA  0.000000e+00   0.8615623
```

Example 33 (python):
```python
# find k-nearest neighbors across embeddings
# (from Xenium to Chromium cells)
idx <- split(colnames(obj), obj$sample_id)
pcs <- reducedDim(obj, "PCA")
ref <- pcs[idx$Chromium, ]
que <- pcs[idx$Xenium, ]
knn <- nn2(data=ref, query=que, k=k <- 20)
# create adjacency matrix
el <- cbind(
    rep(idx$Xenium, each=k), 
    idx$Chromium[c(t(knn$nn.idx))])
g <- graph_from_edgelist(el, directed=TRUE)
A <- as_adjacency_matrix(g)
# average Chromium across Xenium neighbors
gs <- unique(top$g)
cs <- intersect(rownames(A), idx$Chromium)
ws <- A[idx$Xenium, cs]*(1/k)
y <- logcounts(sce)[gs, cs] %*% t(ws)
```

Example 34 (r):
```r
# find k-nearest neighbors across embeddings
# (from Xenium to Chromium cells)
idx <- split(colnames(obj), obj$sample_id)
pcs <- reducedDim(obj, "PCA")
ref <- pcs[idx$Chromium, ]
que <- pcs[idx$Xenium, ]
knn <- nn2(data=ref, query=que, k=k <- 20)
# create adjacency matrix
el <- cbind(
    rep(idx$Xenium, each=k), 
    idx$Chromium[c(t(knn$nn.idx))])
g <- graph_from_edgelist(el, directed=TRUE)
A <- as_adjacency_matrix(g)
# average Chromium across Xenium neighbors
gs <- unique(top$g)
cs <- intersect(rownames(A), idx$Chromium)
ws <- A[idx$Xenium, cs]*(1/k)
y <- logcounts(sce)[gs, cs] %*% t(ws)
```

Example 35 (r):
```r
# find k-nearest neighbors across embeddings
# (from Xenium to Chromium cells)
idx <- split(colnames(obj), obj$sample_id)
pcs <- reducedDim(obj, "PCA")
ref <- pcs[idx$Chromium, ]
que <- pcs[idx$Xenium, ]
knn <- nn2(data=ref, query=que, k=k <- 20)
# create adjacency matrix
el <- cbind(
    rep(idx$Xenium, each=k), 
    idx$Chromium[c(t(knn$nn.idx))])
g <- graph_from_edgelist(el, directed=TRUE)
A <- as_adjacency_matrix(g)
# average Chromium across Xenium neighbors
gs <- unique(top$g)
cs <- intersect(rownames(A), idx$Chromium)
ws <- A[idx$Xenium, cs]*(1/k)
y <- logcounts(sce)[gs, cs] %*% t(ws)
```

Example 36 (unknown):
```unknown
SpatialExperiment
```

Example 37 (unknown):
```unknown
spe <- spe[, idx$Xenium]
spe <- logNormCounts(spe)
sqe <- SpatialExperiment(
    assays=list(logcounts=y), 
    spatialCoords=spatialCoords(spe))
# needed for 'ggspavis' visualization
spe$in_tissue <- sqe$in_tissue <- 1
```

Example 38 (r):
```r
spe <- spe[, idx$Xenium]
spe <- logNormCounts(spe)
sqe <- SpatialExperiment(
    assays=list(logcounts=y), 
    spatialCoords=spatialCoords(spe))
# needed for 'ggspavis' visualization
spe$in_tissue <- sqe$in_tissue <- 1
```

Example 39 (r):
```r
spe <- spe[, idx$Xenium]
spe <- logNormCounts(spe)
sqe <- SpatialExperiment(
    assays=list(logcounts=y), 
    spatialCoords=spatialCoords(spe))
# needed for 'ggspavis' visualization
spe$in_tissue <- sqe$in_tissue <- 1
```

Example 40 (unknown):
```unknown
.p <- \(obj, col) {
    plotCoords(obj, 
        point_size=0,
        annotate=col, 
        assay_name="logcounts")
}
pal <- scale_color_gradient2("obs.", high="red")
qal <- scale_color_gradient2("imp.", high="blue")
.p(spe, "ACTA2") + pal +
.p(sqe, "ACTA2") + qal +
.p(sqe, "KRT17") + qal +
    plot_layout(nrow=1)
```

Example 41 (r):
```r
.p <- \(obj, col) {
    plotCoords(obj, 
        point_size=0,
        annotate=col, 
        assay_name="logcounts")
}
pal <- scale_color_gradient2("obs.", high="red")
qal <- scale_color_gradient2("imp.", high="blue")
.p(spe, "ACTA2") + pal +
.p(sqe, "ACTA2") + qal +
.p(sqe, "KRT17") + qal +
    plot_layout(nrow=1)
```

Example 42 (r):
```r
.p <- \(obj, col) {
    plotCoords(obj, 
        point_size=0,
        annotate=col, 
        assay_name="logcounts")
}
pal <- scale_color_gradient2("obs.", high="red")
qal <- scale_color_gradient2("imp.", high="blue")
.p(spe, "ACTA2") + pal +
.p(sqe, "ACTA2") + qal +
.p(sqe, "KRT17") + qal +
    plot_layout(nrow=1)
```

Example 43 (unknown):
```unknown
gs <- intersect(rownames(spe), rownames(sqe))
imp <- as.matrix(t(logcounts(sqe[gs, ])))
obs <- as.matrix(t(logcounts(spe[gs, ])))
cm <- cor(imp, obs, method="pearson")
df <- data.frame(g=gs, p=diag(cm))
df$g <- factor(df$g, df$g[order(-df$p)])
ggplot(df, aes(g, p, fill=p > 0.5)) + geom_col() +
    labs(x="correlation (observed vs. imputed)", y=NULL) +
    geom_hline(yintercept=0.5) +
    theme_minimal() + theme(
        legend.position="none",
        panel.grid=element_blank(),
        axis.text.x=element_text(angle=90, vjust=0.5, hjust=1))
```

Example 44 (r):
```r
gs <- intersect(rownames(spe), rownames(sqe))
imp <- as.matrix(t(logcounts(sqe[gs, ])))
obs <- as.matrix(t(logcounts(spe[gs, ])))
cm <- cor(imp, obs, method="pearson")
df <- data.frame(g=gs, p=diag(cm))
df$g <- factor(df$g, df$g[order(-df$p)])
ggplot(df, aes(g, p, fill=p > 0.5)) + geom_col() +
    labs(x="correlation (observed vs. imputed)", y=NULL) +
    geom_hline(yintercept=0.5) +
    theme_minimal() + theme(
        legend.position="none",
        panel.grid=element_blank(),
        axis.text.x=element_text(angle=90, vjust=0.5, hjust=1))
```

Example 45 (r):
```r
gs <- intersect(rownames(spe), rownames(sqe))
imp <- as.matrix(t(logcounts(sqe[gs, ])))
obs <- as.matrix(t(logcounts(spe[gs, ])))
cm <- cor(imp, obs, method="pearson")
df <- data.frame(g=gs, p=diag(cm))
df$g <- factor(df$g, df$g[order(-df$p)])
ggplot(df, aes(g, p, fill=p > 0.5)) + geom_col() +
    labs(x="correlation (observed vs. imputed)", y=NULL) +
    geom_hline(yintercept=0.5) +
    theme_minimal() + theme(
        legend.position="none",
        panel.grid=element_blank(),
        axis.text.x=element_text(angle=90, vjust=0.5, hjust=1))
```

Example 46 (unknown):
```unknown
.p(spe, "KRT7") + pal +
.p(sqe, "KRT7") + qal +
    plot_layout(nrow=1)
```

Example 47 (r):
```r
.p(spe, "KRT7") + pal +
.p(sqe, "KRT7") + qal +
    plot_layout(nrow=1)
```

Example 48 (r):
```r
.p(spe, "KRT7") + pal +
.p(sqe, "KRT7") + qal +
    plot_layout(nrow=1)
```

Example 49 (unknown):
```unknown
# quantify proportion of cells for which
# lowly/highly correlated genes are detected
fq <- \(gs) {
    y <- counts(spe[gs, ])
    round(rowMeans(y > 0), 2)
}
gs <- names(sort(diag(cm)))
fq(tail(gs)) # high corr.
```

Example 50 (r):
```r
# quantify proportion of cells for which
# lowly/highly correlated genes are detected
fq <- \(gs) {
    y <- counts(spe[gs, ])
    round(rowMeans(y > 0), 2)
}
gs <- names(sort(diag(cm)))
fq(tail(gs)) # high corr.
```

Example 51 (r):
```r
# quantify proportion of cells for which
# lowly/highly correlated genes are detected
fq <- \(gs) {
    y <- counts(spe[gs, ])
    round(rowMeans(y > 0), 2)
}
gs <- names(sort(diag(cm)))
fq(tail(gs)) # high corr.
```

Example 52 (unknown):
```unknown
##     FASN TACSTD2   ERBB2   CXCR4    IL7R    KRT7 
##     0.53    0.57    0.89    0.49    0.26    0.68
```

Example 53 (unknown):
```unknown
##     FASN TACSTD2   ERBB2   CXCR4    IL7R    KRT7 
##     0.53    0.57    0.89    0.49    0.26    0.68
```

Example 54 (unknown):
```unknown
fq(head(gs)) # low corr.
```

Example 55 (r):
```r
fq(head(gs)) # low corr.
```

Example 56 (r):
```r
fq(head(gs)) # low corr.
```

Example 57 (unknown):
```unknown
##   HDC CTSG CPA3 GZMB  KIT CD83 
##  0.30 0.01 0.03 0.07 0.06 0.08
```

Example 58 (unknown):
```unknown
##   HDC CTSG CPA3 GZMB  KIT CD83 
##  0.30 0.01 0.03 0.07 0.06 0.08
```

---

## 28 Feature-set signatures – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/ind-feature-set-signatures.html

**Contents:**
- Table of contents
- 28 Feature-set signatures
- 28.1 Preamble
  - 28.1.1 Introduction
  - 28.1.2 Dependencies
- 28.2 Set scoring
  - 28.2.1 Exploratory
- 28.3 Appendix
  - References

Differential gene expression (DGE) analysis between cell subpopulations lets us identify marker genes, i.e., sets of genes that distinguish one group of cells from another. Clustering, however, will always give clusters, and DGE analysis may or may not yield functionally relevant genes (e.g., phenotypic markers).

We can instead quantify sets of genes known to orchestrate biological functions or pathways (e.g., metabolic activity, cell cycle and death), both at level of single cells and subpopulations (i.e., pseudo-bulk profiles). Approaches to do this rely on databases of transcription factor binding sites, gene regulatory networks, or annotated gene sets.

MSigDB provides a programmatic interface to the molecular signatures database (MSigDB), one of the largest collections of molecular signatures and pathways.

Here, we query of human hallmark genes sets:

Next, we score these with AUCell (Aibar et al. 2017), a rank-based approach that (i) ranks genes for every observation (here, cells), and (ii) compute AUC values for each gene set. These represent the fraction of genes among top-ranked genes (default 5%) that are contained in a given set; i.e., values are in [0,1] and high values = high activity.

Let’s inspect the percentage of cells with non-zero score across signatures:

We might also view how signature scores correlated with one another. Besides the underlying biology, this will be influenced by the number of genes overlapping between sets (here, we are only capturing a little over 300 RNA targets!).

Highly correlated sets will exhibit similar spatial patterns. Let’s visualize some examples; here, hypoxia and myogenesis are spatially exclusive (they are negatively correlated and occupy separated ‘blocks’ in the correlation matrix displayed above), while apoptosis is ubiquitous (detected in >90% of cells).

Lastly, we can aggregate signature scores by cell subpopulations. This can help us functionally characterize subpopulations that stem from, e.g., unsupervised approaches or in cases where the cells under study are poorly characterized.

In a multi-sample setting - say, where sections across different stages of development, treatments, or health and disease - signatures may be compared between experimental conditions. Ideally, this’d be done at the subpopulation level, since compositional differences are deemed to drive differences (e.g., sections richer in CD8+ T cells are, by chance, more likely to score higher for cytotoxicity than sections where CD8+ T cells are absent, or similar).

**Examples:**

Example 1 (unknown):
```unknown
library(AUCell)
library(ggplot2)
library(msigdbr)
library(scuttle)
library(ggspavis)
library(pheatmap)
library(patchwork)
library(BiocParallel)
library(SpatialExperiment)
bp <- MulticoreParam(th <- 4)
```

Example 2 (r):
```r
library(AUCell)
library(ggplot2)
library(msigdbr)
library(scuttle)
library(ggspavis)
library(pheatmap)
library(patchwork)
library(BiocParallel)
library(SpatialExperiment)
bp <- MulticoreParam(th <- 4)
```

Example 3 (r):
```r
library(AUCell)
library(ggplot2)
library(msigdbr)
library(scuttle)
library(ggspavis)
library(pheatmap)
library(patchwork)
library(BiocParallel)
library(SpatialExperiment)
bp <- MulticoreParam(th <- 4)
```

Example 4 (unknown):
```unknown
spe <- readRDS("img-spe_cl.rds")
```

Example 5 (r):
```r
spe <- readRDS("img-spe_cl.rds")
```

Example 6 (r):
```r
spe <- readRDS("img-spe_cl.rds")
```

Example 7 (python):
```python
# retrieve hallmark gene sets from 'MSigDB'
db <- msigdbr(species="Homo sapiens", category="H")
```

Example 8 (r):
```r
# retrieve hallmark gene sets from 'MSigDB'
db <- msigdbr(species="Homo sapiens", category="H")
```

Example 9 (r):
```r
# retrieve hallmark gene sets from 'MSigDB'
db <- msigdbr(species="Homo sapiens", category="H")
```

Example 10 (unknown):
```unknown
##  Warning: The `category` argument of `msigdbr()` is deprecated as of msigdbr 10.0.0.
##  ℹ Please use the `collection` argument instead.
```

Example 11 (unknown):
```unknown
##  Warning: The `category` argument of `msigdbr()` is deprecated as of msigdbr 10.0.0.
##  ℹ Please use the `collection` argument instead.
```

Example 12 (unknown):
```unknown
gs <- split(db$ensembl_gene, db$gs_name)
# simplify gene set identifiers
names(gs) <- tolower(gsub("HALLMARK_", "", names(gs)))
# how many sets?
length(gs)
```

Example 13 (r):
```r
gs <- split(db$ensembl_gene, db$gs_name)
# simplify gene set identifiers
names(gs) <- tolower(gsub("HALLMARK_", "", names(gs)))
# how many sets?
length(gs)
```

Example 14 (r):
```r
gs <- split(db$ensembl_gene, db$gs_name)
# simplify gene set identifiers
names(gs) <- tolower(gsub("HALLMARK_", "", names(gs)))
# how many sets?
length(gs)
```

Example 15 (unknown):
```unknown
# how many genes in each?
range(sapply(gs, length))
```

Example 16 (r):
```r
# how many genes in each?
range(sapply(gs, length))
```

Example 17 (r):
```r
# how many genes in each?
range(sapply(gs, length))
```

Example 18 (unknown):
```unknown
##  [1]  32 201
```

Example 19 (unknown):
```unknown
##  [1]  32 201
```

Example 20 (python):
```python
# realize (sparse) gene expression matrix
mtx <- as(logcounts(spe), "dgCMatrix") 
# use ensembl identifiers as rownames
rownames(mtx) <- rowData(spe)$ID
# filter for genes represented in panel
.gs <- lapply(gs, intersect, rownames(mtx))
# keep only those with at least 5 genes
.gs <- .gs[sapply(.gs, length) >= 5]
# build per-cell gene rankings
rnk <- AUCell_buildRankings(mtx, BPPARAM=bp, plotStats=FALSE, verbose=FALSE)
# calculate AUC for each gene set in each cell
auc <- AUCell_calcAUC(geneSets=.gs, rankings=rnk, nCores=th, verbose=FALSE)
# add results as cell metadata
colData(spe)[rownames(auc)] <- t(assay(auc))
```

Example 21 (r):
```r
# realize (sparse) gene expression matrix
mtx <- as(logcounts(spe), "dgCMatrix") 
# use ensembl identifiers as rownames
rownames(mtx) <- rowData(spe)$ID
# filter for genes represented in panel
.gs <- lapply(gs, intersect, rownames(mtx))
# keep only those with at least 5 genes
.gs <- .gs[sapply(.gs, length) >= 5]
# build per-cell gene rankings
rnk <- AUCell_buildRankings(mtx, BPPARAM=bp, plotStats=FALSE, verbose=FALSE)
# calculate AUC for each gene set in each cell
auc <- AUCell_calcAUC(geneSets=.gs, rankings=rnk, nCores=th, verbose=FALSE)
# add results as cell metadata
colData(spe)[rownames(auc)] <- t(assay(auc))
```

Example 22 (r):
```r
# realize (sparse) gene expression matrix
mtx <- as(logcounts(spe), "dgCMatrix") 
# use ensembl identifiers as rownames
rownames(mtx) <- rowData(spe)$ID
# filter for genes represented in panel
.gs <- lapply(gs, intersect, rownames(mtx))
# keep only those with at least 5 genes
.gs <- .gs[sapply(.gs, length) >= 5]
# build per-cell gene rankings
rnk <- AUCell_buildRankings(mtx, BPPARAM=bp, plotStats=FALSE, verbose=FALSE)
# calculate AUC for each gene set in each cell
auc <- AUCell_calcAUC(geneSets=.gs, rankings=rnk, nCores=th, verbose=FALSE)
# add results as cell metadata
colData(spe)[rownames(auc)] <- t(assay(auc))
```

Example 23 (unknown):
```unknown
fq <- rowMeans(assay(auc) > 0)
fq <- sort(round(100*fq, 2))
head(fq) # rarely detected
```

Example 24 (r):
```r
fq <- rowMeans(assay(auc) > 0)
fq <- sort(round(100*fq, 2))
head(fq) # rarely detected
```

Example 25 (r):
```r
fq <- rowMeans(assay(auc) > 0)
fq <- sort(round(100*fq, 2))
head(fq) # rarely detected
```

Example 26 (unknown):
```unknown
##        heme_metabolism          adipogenesis     kras_signaling_dn 
##                   7.60                 11.56                 14.88 
##    il2_stat5_signaling xenobiotic_metabolism inflammatory_response 
##                  17.41                 23.65                 24.01
```

Example 27 (unknown):
```unknown
##        heme_metabolism          adipogenesis     kras_signaling_dn 
##                   7.60                 11.56                 14.88 
##    il2_stat5_signaling xenobiotic_metabolism inflammatory_response 
##                  17.41                 23.65                 24.01
```

Example 28 (unknown):
```unknown
tail(fq) # mostly detected
```

Example 29 (r):
```r
tail(fq) # mostly detected
```

Example 30 (r):
```r
tail(fq) # mostly detected
```

Example 31 (unknown):
```unknown
##         mtorc1_signaling tnfa_signaling_via_nfkb  estrogen_response_late 
##                    68.48                   69.69                   79.23 
##  estrogen_response_early          uv_response_dn               apoptosis 
##                    79.93                   80.58                   92.87
```

Example 32 (unknown):
```unknown
##         mtorc1_signaling tnfa_signaling_via_nfkb  estrogen_response_late 
##                    68.48                   69.69                   79.23 
##  estrogen_response_early          uv_response_dn               apoptosis 
##                    79.93                   80.58                   92.87
```

Example 33 (unknown):
```unknown
cm <- cor(t(assay(auc)), method="spearman")
pheatmap(cm, 
    breaks=seq(-1, 1, 0.1), 
    color=pals::coolwarm(20), 
    cellwidth=10, cellheight=10)
```

Example 34 (r):
```r
cm <- cor(t(assay(auc)), method="spearman")
pheatmap(cm, 
    breaks=seq(-1, 1, 0.1), 
    color=pals::coolwarm(20), 
    cellwidth=10, cellheight=10)
```

Example 35 (r):
```r
cm <- cor(t(assay(auc)), method="spearman")
pheatmap(cm, 
    breaks=seq(-1, 1, 0.1), 
    color=pals::coolwarm(20), 
    cellwidth=10, cellheight=10)
```

Example 36 (unknown):
```unknown
spe$in_tissue <- 1
lapply(c("hypoxia", "apoptosis", "myogenesis"), \(.) {
    q <- quantile(x <- spe[[.]], c(0.01, 0.99))
    x <- (x-q[1])/diff(q) # 01-quantile scaling
    x[x < 0] <- 0; x[x > 1] <- 1; spe[[.]] <- x
    # TODO: fix, cuz 'ggspaviz' is messing sth up...
    xy <- spatialCoordsNames(spe)
    xy <- match(xy, names(colData(spe)), nomatch=0)
    if (any(xy != 0)) colData(spe) <- colData(spe)[-xy]
    plt <- plotCoords(spe, annotate=.) 
    plt$layers[[1]]$aes_params$stroke <- 0
    plt$layers[[1]]$aes_params$size <- 0.2
    plt
}) |> 
    wrap_plots(nrow=1, guides="collect") & 
    scale_color_gradientn(
        "q-scaled\nAUCell", 
        colors=hcl.colors(9, "Plasma")) &
    theme(
        legend.key.height=unit(1, "lines"),
        legend.key.width=unit(0.5, "lines"),
        panel.background=element_rect(fill="black"))
```

Example 37 (r):
```r
spe$in_tissue <- 1
lapply(c("hypoxia", "apoptosis", "myogenesis"), \(.) {
    q <- quantile(x <- spe[[.]], c(0.01, 0.99))
    x <- (x-q[1])/diff(q) # 01-quantile scaling
    x[x < 0] <- 0; x[x > 1] <- 1; spe[[.]] <- x
    # TODO: fix, cuz 'ggspaviz' is messing sth up...
    xy <- spatialCoordsNames(spe)
    xy <- match(xy, names(colData(spe)), nomatch=0)
    if (any(xy != 0)) colData(spe) <- colData(spe)[-xy]
    plt <- plotCoords(spe, annotate=.) 
    plt$layers[[1]]$aes_params$stroke <- 0
    plt$layers[[1]]$aes_params$size <- 0.2
    plt
}) |> 
    wrap_plots(nrow=1, guides="collect") & 
    scale_color_gradientn(
        "q-scaled\nAUCell", 
        colors=hcl.colors(9, "Plasma")) &
    theme(
        legend.key.height=unit(1, "lines"),
        legend.key.width=unit(0.5, "lines"),
        panel.background=element_rect(fill="black"))
```

Example 38 (r):
```r
spe$in_tissue <- 1
lapply(c("hypoxia", "apoptosis", "myogenesis"), \(.) {
    q <- quantile(x <- spe[[.]], c(0.01, 0.99))
    x <- (x-q[1])/diff(q) # 01-quantile scaling
    x[x < 0] <- 0; x[x > 1] <- 1; spe[[.]] <- x
    # TODO: fix, cuz 'ggspaviz' is messing sth up...
    xy <- spatialCoordsNames(spe)
    xy <- match(xy, names(colData(spe)), nomatch=0)
    if (any(xy != 0)) colData(spe) <- colData(spe)[-xy]
    plt <- plotCoords(spe, annotate=.) 
    plt$layers[[1]]$aes_params$stroke <- 0
    plt$layers[[1]]$aes_params$size <- 0.2
    plt
}) |> 
    wrap_plots(nrow=1, guides="collect") & 
    scale_color_gradientn(
        "q-scaled\nAUCell", 
        colors=hcl.colors(9, "Plasma")) &
    theme(
        legend.key.height=unit(1, "lines"),
        legend.key.width=unit(0.5, "lines"),
        panel.background=element_rect(fill="black"))
```

Example 39 (unknown):
```unknown
# aggregate AUC values by cluster
mu <- aggregateAcrossCells(auc, ids=colLabels(spe), use.assay.type="AUC", statistics="mean")
# visualize as (set x cluster) heatmap
pheatmap(mat=assay(mu), scale="row", col=pals::coolwarm())
```

Example 40 (r):
```r
# aggregate AUC values by cluster
mu <- aggregateAcrossCells(auc, ids=colLabels(spe), use.assay.type="AUC", statistics="mean")
# visualize as (set x cluster) heatmap
pheatmap(mat=assay(mu), scale="row", col=pals::coolwarm())
```

Example 41 (r):
```r
# aggregate AUC values by cluster
mu <- aggregateAcrossCells(auc, ids=colLabels(spe), use.assay.type="AUC", statistics="mean")
# visualize as (set x cluster) heatmap
pheatmap(mat=assay(mu), scale="row", col=pals::coolwarm())
```

---

## 10 Quality control – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/seq-quality-control.html

**Contents:**
- Table of contents
- 10 Quality control
- 10.1 Preamble
  - 10.1.1 Introduction
  - 10.1.2 QC challenges in sequencing-based ST
  - 10.1.3 Structure of this chapter
  - 10.1.4 Dependencies
  - 10.1.5 Data import
- 10.2 Calculate QC metrics
- 10.3 Global outlier detection
- 10.4 Local outlier detection
- 10.5 Remove low-quality spots
- 10.6 Advanced topics
  - 10.6.1 Histological artifact detection
    - 10.6.1.1 Hangnail artifact detection
    - 10.6.1.2 Loading data and adding QC metrics
    - 10.6.1.3 Identifying hangnail artifacts via local variance
    - 10.6.1.4 Classifying artifacts using multiscale local variance
  - 10.6.2 Assessing spot quality via cell segmentation
  - 10.6.3 Zero-cell and single-cell spots
- 10.7 Appendix
  - Save data
  - References

“Quality is everyone’s responsibility.” - W. Edwards Deming

Quality control (QC) procedures aim to remove low-quality spots or technical artifacts before further analysis. Low-quality spots can occur due to problems during library preparation or other experimental procedures. To prevent introducing unnecessary bias into downstream analysis, low-quality spots are usually removed prior to further analysis.

Low-quality spots can be identified according to several characteristics, including:

library size (i.e. total unique molecular identifier (UMI) counts per spot)

number of expressed features (i.e. number of genes with non-zero UMI counts per spot)

proportion of reads mapping to mitochondrial genes (a high proportion indicates cell damage)

number of cells per spot (unusually high values can indicate problems due to unsuccessful cell segmentation as a computational step, or tissue damage)

Low library size or low number of expressed features can indicate poor mRNA capture rates, e.g. due to cell damage and missing mRNAs, or low reaction efficiency. A high proportion of mitochondrial reads can be indicative of cell damage, e.g. partial cell lysis leading to leakage and missing cytoplasmic mRNAs, with the resulting reads therefore concentrated on the remaining mitochondrial mRNAs that are relatively protected inside the mitochondrial membrane. Unusually high numbers of cells per spot can indicate problems during cell segmentation.

The first three characteristics listed above are the standard QC metrics used in scRNA-seq data, and they are often valid for ST data as well. However, caution must be taken in interpreting these metrics as they tend to be confounded by biology in sequencing-based ST data (Bhuva et al. 2024; Totty, Hicks, and Guo 2025).

For example, in the brain, neuronal cell bodies reside in gray matter, whereas white matter is made up almost entirely of neuronal processes. This naturally leads to regions of gray matter containing much higher numbers of genes detected and overall transcripts captured relative to white matter. Moreover, white matter tends to show a higher proportion of mitochondrial reads than gray matter. Without this biological context, one might mistakenly assume that the white matter regions are of low quality and should be removed before downstream analyses.

In this chapter, we will start with introducing some methods to identify low-quality spots using various strategies, including 1) standard methods developed for single-nucleus RNA-seq (snRNA-seq) via global thresholding, and 2) more recent methods that aim to mediate bias in QC attributed to spatial confounding. Diagnostic visualizations and strategies are further introduced in Section 10.3 and Section 10.4.

In the advanced topics section (Section 10.6), we will visit some novel and unique challenges in QC of ST data, including identifying histological artifacts, i.e. regional artifacts and QC based on number of cells identified in each spot. While these methods are very useful, these procedures are not necessary for all datasets.

To note, the current chapter focuses on QC at the spot level. In some datasets, it may also be appropriate to apply QC procedures or filtering at the gene level. For example, certain genes may be biologically irrelevant for downstream analyses. However, here we make a distinction between QC and feature selection. Removing biologically uninteresting genes (such as mitochondrial genes) may also be considered as part of feature selection, since there is no underlying experimental procedure that has failed. Therefore, we will discuss gene-level filtering in Chapter 11..

In this chapter, we will rely on the following packages:

Next, we import a 10x Genomics Visium dataset that will be used in several of the following chapters. This dataset has previously been preprocessed using data preprocessing procedures with tools outside R and saved in SpatialExperiment format, and is available for download from the STexampleData package.

The dataset consists of one sample (Visium capture area) from one donor, consisting of postmortem human brain tissue from the dorsolateral prefrontal cortex (DLPFC) brain region; it is described in Maynard et al. (2021).

We calculate the QC metrics described above with a combination of methods from the scater (McCarthy et al. 2017) package (for metrics that are also used for scRNA-seq data, where we treat spots as equivalent to cells) and our own functions. We can then use these metrics to identify low-quality spots.

The QC metrics from scater can be calculated and added to the SpatialExperiment object’s column data using the addPerCellQC function. The sum column contains the total number of unique molecular identifiers (UMIs) for each spot, the detected column contains the number of unique genes detected per spot, and subsets_mito_percent contains the percentage (or proportion) of transcripts mapping to mitochondrial genes per spot.

First, we subset the object to keep only spots covered by the tissue section. The remaining spots are background spots, which we are not interested in as they will contain almost entirely mitochondrial genes and transcripts from cellular debris.

Many commonly used QC methods currently applied to ST were adapted from snRNA-seq workflows, such as global outlier detection. The simplest option for identifying potential low-quality spots is to apply fixed thresholds to each QC metric across the entire sample, and remove any spots that do not meet the thresholds for one or more metrics.

For example, we might consider spots to be of low-qualty if they have library sizes below 600 UMI or mitochondrial propotion above 30%. These cutoffs are somewhat arbitrary and often require knowledge of the tissue type and dataset at hand. In particular, exploratory visualizations can be used to help select appropriate thresholds, which may differ depending on the dataset.

Here, we use visualizations to select thresholds for several QC metrics in our human DLPFC dataset: (i) library size, (ii) number of expressed genes, (iii) proportion of mitochondrial reads, and (iv) number of cells per spot.

The distributions are relatively smooth, and there are no obvious issues such as a spike at very low library sizes.

We can also plot QC metrics together, such as the library size or mitochondrial proportion against the number of cells per spot. This can help us determine an optimal threshold while also checking that we are not inadvertently removing a biologically meaningful group of spots. The horizontal line (argument threshold) shows our first guesses at possible filtering thresholds for library size and mitochondrial proportion.

The plot shows that these filtering thresholds do not appear to select for any obvious biologically consistent group of spots and will not result in removing an excessive number of observations. We can further verify this by checking the exact number of spots excluded.

Finally, we also check that the discarded spots do not have any obvious spatial pattern that correlates with known biological features. Otherwise, removing these spots could indicate that we have set the threshold too high, and are removing biologically informative spots.

As an aside, here we can also illustrate what happens if we set the threshold too high. For example, if we set the threshold to 2000 UMI counts per spot – which may also seem like a reasonable value based on the histogram and scatterplot – then we see a possible spatial pattern in the discarded spots, matching known cortical layers. This illustrates the importance of interactively checking exploratory visualizations when choosing these thresholds. To illustrate this point, we can plot the manually annotated reference (“ground truth”) DLPFC layers here for reference.

Looking at the flagged spots versus the manually annotated layers, it is clear that setting a library size threshold of 2000 UMIs is flagging more spots in layers 1 and 6 relative to other layers or spatial domains. In other words, library size is confounded with biology, as has been previously demonstrated (Bhuva et al. 2024; Totty, Hicks, and Guo 2025).

We can additionally use violin plots to visualize the distribution of the QC metrics, with outliers annotated. This can help us determine if the thresholds we have chosen are appropriate or are excluding too many spots.

One of the key assumptions of global outlier detection in single cell and spatial transcriptomics is that the QC metrics are independent of natural biology. Otherwise, cell or spots with naturally low library size or higher mitochondrial ratio will be more likely to be removed as outliers. For snRNA-seq, this assumption is rarely or only mildly violated, resulting in negligible impacts on downstream analyses. However, as demonstrated above, this assumption is more commonly violated in sequencing-based ST due to the biological heterogeneity in the tissue being sampled for each spot.

One strategy to address this issue is to look for outliers within their local biological neighborhood. Here, we will implement local outlier detection using the localOutliers() function from the SpotSweeper Bioconductor package (Totty, Hicks, and Guo 2025). This function detects local outliers by comparing the number of unique detected genes, total library size, and mitochondrial percentage of each spot to that of its nearest neighbors. By default, localOutliers() uses k = 36 nearest neighbors, which equates to third-order neighbors (i.e. three concentric rings of neighbors around each spot) in Visium’s hexagonal spot arrangement. However, for sequencing-based methods that uses square grid arrangements (e.g. STOmics), third-order neighbors would be k = 48.

Similar to the adaptive thresholds used above, these methods assume a normal distribution, so we will use the log-transformed sum of the total counts and the log-transformed number of detected genes. We will not log-transform the mitochondrial percentage as it tends to follow a normal distribution.

Similar to scater’s addPerCellQC() function, the localOutliers() function adds several columns to the colData slot of the SpatialExperiment object. The X_outlier column contains a logical vector indicating whether the spot is an outlier for the respective metric and the X_z column returns the local z-transformed QC metric. If log = TRUE, an additional X_log column will return the log-transformed metric.

We can then visually confirm that the local outliers detected indeed appear to be outliers by using spot plots of the QC metrics. To do this, we will visualize the output log2-transformed data (or un-transformed mitochondrial proportion) next to the detected local outliers.

It is particularly evident in the log-transformed library size and detected genes that there are clear outliers in the bottom right corner of the tissue area. We can additionally see that these spots were successfully identified in the bottom row. This “eye test” is a good diagnostic for confirming that local outliers are being accurately detected. We can alternatively visualize the spots that were detected as outliers by visualizing the z-transformed metrics for each spot using violin plots.

Now that we have calculated several QC metrics and selected thresholds for each one, we can combine the sets of low-quality spots, and remove them from our object.

We also check again that the combined set of discarded spots does not correspond to any obvious biologically relevant group of spots.

We also select a slightly updated global threshold for the mitochondrial percentage.

When working with ST datasets, ensuring high-quality data is essential for accurate downstream analyses. One common issue researchers face is the presence of technical artifacts. Here, we will demonstrate how to detect and remove “hangnail” artifacts from Visium datasets.

Hangnails artifacts arise during tissue preparation, and most commonly occur when smaller areas, such as distinct brain regions, are dissected from larger structures like whole human brain sections Totty, Hicks, and Guo (2025). Tissue dissection can cause mechanical damage, leading to areas with artificially low biological heterogeneity. This manifests as regions with low variance in QC metrics such as mitochondrial percentage. Such artifacts can significantly impact downstream analyses, such as spatial domain detection, if not properly identified and addressed Totty, Hicks, and Guo (2025).

We start by loading an example Visium dataset from the SpotSweeper package containing a known hangnail artifact, and then calculate per-spot QC metrics, such as mitochondrial percentage, as shown above.

As a note, SpotSweeper’s findArtifacts() function assumes that an artifact is present in the sample being analyzed. This means that if no artifact is present, the function will arbitrarily label half of the sample as an “artifact”. Therefore, confirming the presence of a hangnail artifact prior to artifact detection is essential.

Hangnail artifacts are best identified by plotting QC metrics for all samples, as they appear as regions with unusually smooth or low variance in mitochondrial percentage. We can observe this in the example below, as the oblong piece of tissue on the right side has an usually smooth or “smudged” appearance in the mitochondrial percentage (subsets_mito_percent) on the right, but not in the library size (sum) on the left.

A complementary strategy to confirm that existence of an artifact prior to removal is to quantify the local variance in mitochondrial percentage. Here, we will do this using the localVariance() function in SpotSweeper, specifying the QC metric (subsets_mito_percent) and the number of neighbors to consider. The default neighbor size of n_neighbors = 36 works well in our experience.

Another way to confirm the presence of a hangnail artifact is via the distribution of the local variance in mitochondrial percentage. Samples affected by hangnails often exhibit a long-tailed or bimodal distribution towards lower variance, reflecting regions with abnormal mitochondrial signal variation. We will demonstrate this here by comparing the distribution of local mitochondrial variance in ths hangnail sample to the distribution in a normal sample.

After confirming that our sample contains a hangnail artifact with low local variance, we can move on to artifact clarification using the findArtifacts() function. This function calculates the local variance (subsets_mito_ratio) at multiple scales (n_order) to accurately detect hangnail artifacts. Visium spots form hexagonal grids, so we specify shape = "hexagonal" to ensure the correct number of neighbors are used for each order. Use shape = "square" for datasets with square grid arrangements, such as STEREO-seq or Visium HD.

The number of cells per spot depends on the tissue type and organism. Here, we check for any outlier values that could indicate problems during cell segmentation.

We see a tail of very high values, which could indicate problems for these spots. These values are also visible on the scatterplots. Here, we again plot the number of expressed genes vs. cell counts, with an added trend.

In particular, we see that the spots with very high cell counts also have low numbers of expressed genes. This indicates that the experiments may have failed for these spots, and they should be removed.

We select a threshold of 10 cells per spot. The number of spots above this threshold is relatively small, and there is a clear downward trend in the number of expressed genes above this threshold.

While there is a spatial pattern to the discarded spots, it does not appear to be correlated with the known biological features (cortical layers). The discarded spots are all on the edges of the tissue. It seems plausible that there may have been experimental issues and/or issues with computational cell segmentation at the edges of the images, so it makes sense to remove these spots.

A particular characteristic of Visium data is that spots can contain zero, one, or multiple cells.

We could also imagine other filtering procedures such as (i) removing spots with zero cells, or (ii) restricting the analysis to spots containing a single cell (which would make the data more similar to scRNA-seq).

However, this would discard a large amount of biological information. Below, we show the distribution of cells per spot again (up to a filtering threshold of 12 cells per spot).

Only 6% of spots contain a single cell. If we restricted the analysis to these spots only, we would be discarding most of the data.

Removing the spots containing zero cells (2% of spots) would also be problematic, since these spots can also contain biologically meaningful information. For example, in this brain dataset, the regions between cell bodies consists of neuropil (dense networks of axons and dendrites). In Maynard et al. (2021), the authors explored the transcriptomic profile of these neuropil spots.

Save data object for re-use within later chapters.

**Examples:**

Example 1 (unknown):
```unknown
library(STexampleData)
library(ggspavis)
library(scater)
library(scuttle)
library(SpotSweeper)
library(GenomeInfoDb)
library(patchwork)
```

Example 2 (r):
```r
library(STexampleData)
library(ggspavis)
library(scater)
library(scuttle)
library(SpotSweeper)
library(GenomeInfoDb)
library(patchwork)
```

Example 3 (r):
```r
library(STexampleData)
library(ggspavis)
library(scater)
library(scuttle)
library(SpotSweeper)
library(GenomeInfoDb)
library(patchwork)
```

Example 4 (unknown):
```unknown
SpatialExperiment
```

Example 5 (unknown):
```unknown
(spe <- Visium_humanDLPFC())
```

Example 6 (r):
```r
(spe <- Visium_humanDLPFC())
```

Example 7 (r):
```r
(spe <- Visium_humanDLPFC())
```

Example 8 (python):
```python
##  class: SpatialExperiment 
##  dim: 33538 4992 
##  metadata(0):
##  assays(1): counts
##  rownames(33538): ENSG00000243485 ENSG00000237613 ... ENSG00000277475
##    ENSG00000268674
##  rowData names(3): gene_id gene_name feature_type
##  colnames(4992): AAACAACGAATAGTTC-1 AAACAAGTATCTCCCA-1 ...
##    TTGTTTGTATTACACG-1 TTGTTTGTGTAAATTC-1
##  colData names(8): barcode_id sample_id ... reference cell_count
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 9 (python):
```python
##  class: SpatialExperiment 
##  dim: 33538 4992 
##  metadata(0):
##  assays(1): counts
##  rownames(33538): ENSG00000243485 ENSG00000237613 ... ENSG00000277475
##    ENSG00000268674
##  rowData names(3): gene_id gene_name feature_type
##  colnames(4992): AAACAACGAATAGTTC-1 AAACAAGTATCTCCCA-1 ...
##    TTGTTTGTATTACACG-1 TTGTTTGTGTAAATTC-1
##  colData names(8): barcode_id sample_id ... reference cell_count
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 10 (unknown):
```unknown
SpatialExperiment
```

Example 11 (unknown):
```unknown
addPerCellQC
```

Example 12 (unknown):
```unknown
subsets_mito_percent
```

Example 13 (unknown):
```unknown
# subset to keep only spots over tissue
spe <- spe[, spe$in_tissue == 1]
dim(spe)
```

Example 14 (r):
```r
# subset to keep only spots over tissue
spe <- spe[, spe$in_tissue == 1]
dim(spe)
```

Example 15 (r):
```r
# subset to keep only spots over tissue
spe <- spe[, spe$in_tissue == 1]
dim(spe)
```

Example 16 (unknown):
```unknown
##  [1] 33538  3639
```

Example 17 (unknown):
```unknown
##  [1] 33538  3639
```

Example 18 (unknown):
```unknown
# identify mitochondrial genes
is_mito <- grepl("(^MT-)|(^mt-)", rowData(spe)$gene_name)
table(is_mito)
```

Example 19 (r):
```r
# identify mitochondrial genes
is_mito <- grepl("(^MT-)|(^mt-)", rowData(spe)$gene_name)
table(is_mito)
```

Example 20 (r):
```r
# identify mitochondrial genes
is_mito <- grepl("(^MT-)|(^mt-)", rowData(spe)$gene_name)
table(is_mito)
```

Example 21 (unknown):
```unknown
##  is_mito
##  FALSE  TRUE 
##  33525    13
```

Example 22 (unknown):
```unknown
##  is_mito
##  FALSE  TRUE 
##  33525    13
```

Example 23 (unknown):
```unknown
rowData(spe)$gene_name[is_mito]
```

Example 24 (r):
```r
rowData(spe)$gene_name[is_mito]
```

Example 25 (r):
```r
rowData(spe)$gene_name[is_mito]
```

Example 26 (unknown):
```unknown
##   [1] "MT-ND1"  "MT-ND2"  "MT-CO1"  "MT-CO2"  "MT-ATP8" "MT-ATP6" "MT-CO3" 
##   [8] "MT-ND3"  "MT-ND4L" "MT-ND4"  "MT-ND5"  "MT-ND6"  "MT-CYB"
```

Example 27 (unknown):
```unknown
##   [1] "MT-ND1"  "MT-ND2"  "MT-CO1"  "MT-CO2"  "MT-ATP8" "MT-ATP6" "MT-CO3" 
##   [8] "MT-ND3"  "MT-ND4L" "MT-ND4"  "MT-ND5"  "MT-ND6"  "MT-CYB"
```

Example 28 (unknown):
```unknown
# calculate per-spot QC metrics and store in colData
spe <- addPerCellQC(spe, subsets = list(mito = is_mito))
head(colData(spe))
```

Example 29 (r):
```r
# calculate per-spot QC metrics and store in colData
spe <- addPerCellQC(spe, subsets = list(mito = is_mito))
head(colData(spe))
```

Example 30 (r):
```r
# calculate per-spot QC metrics and store in colData
spe <- addPerCellQC(spe, subsets = list(mito = is_mito))
head(colData(spe))
```

Example 31 (unknown):
```unknown
##  DataFrame with 6 rows and 14 columns
##                             barcode_id     sample_id in_tissue array_row
##                            <character>   <character> <integer> <integer>
##  AAACAAGTATCTCCCA-1 AAACAAGTATCTCCCA-1 sample_151673         1        50
##  AAACAATCTACTAGCA-1 AAACAATCTACTAGCA-1 sample_151673         1         3
##  AAACACCAATAACTGC-1 AAACACCAATAACTGC-1 sample_151673         1        59
##  AAACAGAGCGACTCCT-1 AAACAGAGCGACTCCT-1 sample_151673         1        14
##  AAACAGCTTTCAGAAG-1 AAACAGCTTTCAGAAG-1 sample_151673         1        43
##  AAACAGGGTCTATATT-1 AAACAGGGTCTATATT-1 sample_151673         1        47
##                     array_col ground_truth   reference cell_count       sum
##                     <integer>  <character> <character>  <integer> <numeric>
##  AAACAAGTATCTCCCA-1       102       Layer3      Layer3          6      8458
##  AAACAATCTACTAGCA-1        43       Layer1      Layer1         16      1667
##  AAACACCAATAACTGC-1        19           WM          WM          5      3769
##  AAACAGAGCGACTCCT-1        94       Layer3      Layer3          2      5433
##  AAACAGCTTTCAGAAG-1         9       Layer5      Layer5          4      4278
##  AAACAGGGTCTATATT-1        13       Layer6      Layer6          6      4004
##                      detected subsets_mito_sum subsets_mito_detected
##                     <integer>        <numeric>             <integer>
##  AAACAAGTATCTCCCA-1      3586             1407                    13
##  AAACAATCTACTAGCA-1      1150              204                    11
##  AAACACCAATAACTGC-1      1960              430                    13
##  AAACAGAGCGACTCCT-1      2424             1316                    13
##  AAACAGCTTTCAGAAG-1      2264              651                    12
##  AAACAGGGTCTATATT-1      2178              621                    13
##                     subsets_mito_percent     total
##                                <numeric> <numeric>
##  AAACAAGTATCTCCCA-1              16.6351      8458
##  AAACAATCTACTAGCA-1              12.2376      1667
##  AAACACCAATAACTGC-1              11.4089      3769
##  AAACAGAGCGACTCCT-1              24.2223      5433
##  AAACAGCTTTCAGAAG-1              15.2174      4278
##  AAACAGGGTCTATATT-1              15.5095      4004
```

Example 32 (unknown):
```unknown
##  DataFrame with 6 rows and 14 columns
##                             barcode_id     sample_id in_tissue array_row
##                            <character>   <character> <integer> <integer>
##  AAACAAGTATCTCCCA-1 AAACAAGTATCTCCCA-1 sample_151673         1        50
##  AAACAATCTACTAGCA-1 AAACAATCTACTAGCA-1 sample_151673         1         3
##  AAACACCAATAACTGC-1 AAACACCAATAACTGC-1 sample_151673         1        59
##  AAACAGAGCGACTCCT-1 AAACAGAGCGACTCCT-1 sample_151673         1        14
##  AAACAGCTTTCAGAAG-1 AAACAGCTTTCAGAAG-1 sample_151673         1        43
##  AAACAGGGTCTATATT-1 AAACAGGGTCTATATT-1 sample_151673         1        47
##                     array_col ground_truth   reference cell_count       sum
##                     <integer>  <character> <character>  <integer> <numeric>
##  AAACAAGTATCTCCCA-1       102       Layer3      Layer3          6      8458
##  AAACAATCTACTAGCA-1        43       Layer1      Layer1         16      1667
##  AAACACCAATAACTGC-1        19           WM          WM          5      3769
##  AAACAGAGCGACTCCT-1        94       Layer3      Layer3          2      5433
##  AAACAGCTTTCAGAAG-1         9       Layer5      Layer5          4      4278
##  AAACAGGGTCTATATT-1        13       Layer6      Layer6          6      4004
##                      detected subsets_mito_sum subsets_mito_detected
##                     <integer>        <numeric>             <integer>
##  AAACAAGTATCTCCCA-1      3586             1407                    13
##  AAACAATCTACTAGCA-1      1150              204                    11
##  AAACACCAATAACTGC-1      1960              430                    13
##  AAACAGAGCGACTCCT-1      2424             1316                    13
##  AAACAGCTTTCAGAAG-1      2264              651                    12
##  AAACAGGGTCTATATT-1      2178              621                    13
##                     subsets_mito_percent     total
##                                <numeric> <numeric>
##  AAACAAGTATCTCCCA-1              16.6351      8458
##  AAACAATCTACTAGCA-1              12.2376      1667
##  AAACACCAATAACTGC-1              11.4089      3769
##  AAACAGAGCGACTCCT-1              24.2223      5433
##  AAACAGCTTTCAGAAG-1              15.2174      4278
##  AAACAGGGTCTATATT-1              15.5095      4004
```

Example 33 (unknown):
```unknown
# keep copy of object to save later
spe_save <- spe
```

Example 34 (r):
```r
# keep copy of object to save later
spe_save <- spe
```

Example 35 (r):
```r
# keep copy of object to save later
spe_save <- spe
```

Example 36 (unknown):
```unknown
par(mfrow = c(1, 4))
hist(colData(spe)$sum, xlab = "sum", main = "UMIs per spot")
hist(spe$detected, xlab = "detected", main = "Genes per spot")
hist(spe$subsets_mito_percent, xlab = "pct mito", main = "Percent mito UMIs")
hist(spe$cell_count, xlab = "no. cells", main = "No. cells per spot")
```

Example 37 (r):
```r
par(mfrow = c(1, 4))
hist(colData(spe)$sum, xlab = "sum", main = "UMIs per spot")
hist(spe$detected, xlab = "detected", main = "Genes per spot")
hist(spe$subsets_mito_percent, xlab = "pct mito", main = "Percent mito UMIs")
hist(spe$cell_count, xlab = "no. cells", main = "No. cells per spot")
```

Example 38 (r):
```r
par(mfrow = c(1, 4))
hist(colData(spe)$sum, xlab = "sum", main = "UMIs per spot")
hist(spe$detected, xlab = "detected", main = "Genes per spot")
hist(spe$subsets_mito_percent, xlab = "pct mito", main = "Percent mito UMIs")
hist(spe$cell_count, xlab = "no. cells", main = "No. cells per spot")
```

Example 39 (unknown):
```unknown
# plot library size vs. number of cells per spot
p1 <- 
  plotObsQC(spe, plot_type = "scatter", 
            x_metric = "cell_count", y_metric = "sum", 
            y_threshold = 600) + 
  ggtitle("Library size vs. cells per spot")

# plot mito proportion vs. number of cells per spot
p2 <- 
  plotObsQC(spe, plot_type = "scatter", 
            x_metric = "cell_count", y_metric = "subsets_mito_percent", 
            y_threshold = 30) + 
  ggtitle("Mito proportion vs. cells per spot")

p1 | p2
```

Example 40 (r):
```r
# plot library size vs. number of cells per spot
p1 <- 
  plotObsQC(spe, plot_type = "scatter", 
            x_metric = "cell_count", y_metric = "sum", 
            y_threshold = 600) + 
  ggtitle("Library size vs. cells per spot")

# plot mito proportion vs. number of cells per spot
p2 <- 
  plotObsQC(spe, plot_type = "scatter", 
            x_metric = "cell_count", y_metric = "subsets_mito_percent", 
            y_threshold = 30) + 
  ggtitle("Mito proportion vs. cells per spot")

p1 | p2
```

Example 41 (r):
```r
# plot library size vs. number of cells per spot
p1 <- 
  plotObsQC(spe, plot_type = "scatter", 
            x_metric = "cell_count", y_metric = "sum", 
            y_threshold = 600) + 
  ggtitle("Library size vs. cells per spot")

# plot mito proportion vs. number of cells per spot
p2 <- 
  plotObsQC(spe, plot_type = "scatter", 
            x_metric = "cell_count", y_metric = "subsets_mito_percent", 
            y_threshold = 30) + 
  ggtitle("Mito proportion vs. cells per spot")

p1 | p2
```

Example 42 (unknown):
```unknown
# select QC threshold for library size, add to colData
spe$qc_lib_size <- spe$sum < 600
table(spe$qc_lib_size)
```

Example 43 (r):
```r
# select QC threshold for library size, add to colData
spe$qc_lib_size <- spe$sum < 600
table(spe$qc_lib_size)
```

Example 44 (r):
```r
# select QC threshold for library size, add to colData
spe$qc_lib_size <- spe$sum < 600
table(spe$qc_lib_size)
```

Example 45 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3631     8
```

Example 46 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3631     8
```

Example 47 (unknown):
```unknown
# select QC threshold for detected features, add to colData
spe$qc_detected <- spe$detected < 400
table(spe$qc_detected)
```

Example 48 (r):
```r
# select QC threshold for detected features, add to colData
spe$qc_detected <- spe$detected < 400
table(spe$qc_detected)
```

Example 49 (r):
```r
# select QC threshold for detected features, add to colData
spe$qc_detected <- spe$detected < 400
table(spe$qc_detected)
```

Example 50 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3632     7
```

Example 51 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3632     7
```

Example 52 (unknown):
```unknown
# select QC threshold for mito proportion, add to colData
spe$qc_mito_prop <- spe$subsets_mito_percent > 30
table(spe$qc_mito_prop)
```

Example 53 (r):
```r
# select QC threshold for mito proportion, add to colData
spe$qc_mito_prop <- spe$subsets_mito_percent > 30
table(spe$qc_mito_prop)
```

Example 54 (r):
```r
# select QC threshold for mito proportion, add to colData
spe$qc_mito_prop <- spe$subsets_mito_percent > 30
table(spe$qc_mito_prop)
```

Example 55 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3636     3
```

Example 56 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3636     3
```

Example 57 (unknown):
```unknown
# check spatial pattern of discarded spots
p1 <- 
  plotObsQC(spe, plot_type = "spot", 
            annotate = "qc_lib_size") + 
  ggtitle("Library size (< 600 UMI)")

p2 <- 
  plotObsQC(spe, plot_type = "spot", 
            annotate = "qc_detected") + 
  ggtitle("Detected genes (< 400 genes)")

p3 <- 
  plotObsQC(spe, plot_type = "spot", 
            annotate = "qc_mito_prop") + 
  ggtitle("Mito proportion (> 30%)")

p1 | p2 | p3
```

Example 58 (r):
```r
# check spatial pattern of discarded spots
p1 <- 
  plotObsQC(spe, plot_type = "spot", 
            annotate = "qc_lib_size") + 
  ggtitle("Library size (< 600 UMI)")

p2 <- 
  plotObsQC(spe, plot_type = "spot", 
            annotate = "qc_detected") + 
  ggtitle("Detected genes (< 400 genes)")

p3 <- 
  plotObsQC(spe, plot_type = "spot", 
            annotate = "qc_mito_prop") + 
  ggtitle("Mito proportion (> 30%)")

p1 | p2 | p3
```

Example 59 (r):
```r
# check spatial pattern of discarded spots
p1 <- 
  plotObsQC(spe, plot_type = "spot", 
            annotate = "qc_lib_size") + 
  ggtitle("Library size (< 600 UMI)")

p2 <- 
  plotObsQC(spe, plot_type = "spot", 
            annotate = "qc_detected") + 
  ggtitle("Detected genes (< 400 genes)")

p3 <- 
  plotObsQC(spe, plot_type = "spot", 
            annotate = "qc_mito_prop") + 
  ggtitle("Mito proportion (> 30%)")

p1 | p2 | p3
```

Example 60 (unknown):
```unknown
# check spatial pattern of discarded spots if threshold is too high
spe$qc_lib_size_2000 <- spe$sum < 2000

# plot the spots flagged with the high threshold
p1 <- 
  plotObsQC(spe, plot_type = "spot", 
            annotate = "qc_lib_size_2000") + 
  ggtitle("Library size (< 2000 UMI)")

# plot manually annotated reference layers
p2 <- 
  plotCoords(spe, annotate = "ground_truth", 
             pal = "libd_layer_colors") + 
  ggtitle("Manually annotated layers")

# plot library size by manual annotation
p3 <- 
  plotColData(spe, x = "ground_truth", 
              y = "sum", 
              colour_by = "ground_truth") + 
  ggtitle("Library size by layer") +
  theme(axis.text.x = element_text(angle = 45, hjust = 1)) +
  xlab("")

p1 | p2 | p3
```

Example 61 (r):
```r
# check spatial pattern of discarded spots if threshold is too high
spe$qc_lib_size_2000 <- spe$sum < 2000

# plot the spots flagged with the high threshold
p1 <- 
  plotObsQC(spe, plot_type = "spot", 
            annotate = "qc_lib_size_2000") + 
  ggtitle("Library size (< 2000 UMI)")

# plot manually annotated reference layers
p2 <- 
  plotCoords(spe, annotate = "ground_truth", 
             pal = "libd_layer_colors") + 
  ggtitle("Manually annotated layers")

# plot library size by manual annotation
p3 <- 
  plotColData(spe, x = "ground_truth", 
              y = "sum", 
              colour_by = "ground_truth") + 
  ggtitle("Library size by layer") +
  theme(axis.text.x = element_text(angle = 45, hjust = 1)) +
  xlab("")

p1 | p2 | p3
```

Example 62 (r):
```r
# check spatial pattern of discarded spots if threshold is too high
spe$qc_lib_size_2000 <- spe$sum < 2000

# plot the spots flagged with the high threshold
p1 <- 
  plotObsQC(spe, plot_type = "spot", 
            annotate = "qc_lib_size_2000") + 
  ggtitle("Library size (< 2000 UMI)")

# plot manually annotated reference layers
p2 <- 
  plotCoords(spe, annotate = "ground_truth", 
             pal = "libd_layer_colors") + 
  ggtitle("Manually annotated layers")

# plot library size by manual annotation
p3 <- 
  plotColData(spe, x = "ground_truth", 
              y = "sum", 
              colour_by = "ground_truth") + 
  ggtitle("Library size by layer") +
  theme(axis.text.x = element_text(angle = 45, hjust = 1)) +
  xlab("")

p1 | p2 | p3
```

Example 63 (unknown):
```unknown
# library size and outliers
p1 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "sum", 
            annotate = "qc_lib_size", point_size = 0.5) + 
  xlab("Library size")

# detected genes and outliers
p2 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "detected", 
            annotate = "qc_detected", point_size = 0.5) + 
  xlab("Detected genes") 

# mito proportion and outliers
p3 <- plotObsQC(spe, plot_type = "violin", x_metric = "subsets_mito_percent", 
                annotate = "qc_mito_prop", point_size = 0.5) + 
  xlab("Mito proportion")

p1 | p2 | p3
```

Example 64 (r):
```r
# library size and outliers
p1 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "sum", 
            annotate = "qc_lib_size", point_size = 0.5) + 
  xlab("Library size")

# detected genes and outliers
p2 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "detected", 
            annotate = "qc_detected", point_size = 0.5) + 
  xlab("Detected genes") 

# mito proportion and outliers
p3 <- plotObsQC(spe, plot_type = "violin", x_metric = "subsets_mito_percent", 
                annotate = "qc_mito_prop", point_size = 0.5) + 
  xlab("Mito proportion")

p1 | p2 | p3
```

Example 65 (r):
```r
# library size and outliers
p1 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "sum", 
            annotate = "qc_lib_size", point_size = 0.5) + 
  xlab("Library size")

# detected genes and outliers
p2 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "detected", 
            annotate = "qc_detected", point_size = 0.5) + 
  xlab("Detected genes") 

# mito proportion and outliers
p3 <- plotObsQC(spe, plot_type = "violin", x_metric = "subsets_mito_percent", 
                annotate = "qc_mito_prop", point_size = 0.5) + 
  xlab("Mito proportion")

p1 | p2 | p3
```

Example 66 (unknown):
```unknown
localOutliers()
```

Example 67 (unknown):
```unknown
localOutliers()
```

Example 68 (unknown):
```unknown
# library size
spe <- localOutliers(spe, metric = "sum", direction = "lower", log = TRUE)

# unique genes
spe <- localOutliers(spe, metric = "detected", direction = "lower", log = TRUE)

# mitochondrial percent
spe <- localOutliers(spe, metric = "subsets_mito_percent", 
                     direction = "higher", log = FALSE)
```

Example 69 (r):
```r
# library size
spe <- localOutliers(spe, metric = "sum", direction = "lower", log = TRUE)

# unique genes
spe <- localOutliers(spe, metric = "detected", direction = "lower", log = TRUE)

# mitochondrial percent
spe <- localOutliers(spe, metric = "subsets_mito_percent", 
                     direction = "higher", log = FALSE)
```

Example 70 (r):
```r
# library size
spe <- localOutliers(spe, metric = "sum", direction = "lower", log = TRUE)

# unique genes
spe <- localOutliers(spe, metric = "detected", direction = "lower", log = TRUE)

# mitochondrial percent
spe <- localOutliers(spe, metric = "subsets_mito_percent", 
                     direction = "higher", log = FALSE)
```

Example 71 (unknown):
```unknown
addPerCellQC()
```

Example 72 (unknown):
```unknown
localOutliers()
```

Example 73 (unknown):
```unknown
SpatialExperiment
```

Example 74 (unknown):
```unknown
# spot plot of log-transformed library size
p1 <- 
  plotCoords(spe, annotate="sum_log") + 
  ggtitle("log2(Library Size)")

p2 <- 
  plotObsQC(spe, plot_type = "spot", in_tissue = "in_tissue", 
            annotate = "sum_outliers", point_size = 0.2) + 
  ggtitle("Local Outliers (Library Size)")

# spot plot of log-transformed detected genes
p3 <- 
  plotCoords(spe, annotate = "detected_log") + 
  ggtitle("log2(Detected)")

p4 <- 
  plotObsQC(spe, plot_type = "spot", in_tissue = "in_tissue", 
            annotate = "detected_outliers", point_size = 0.2) + 
  ggtitle("Local Outliers (Detected)")

# spot plot of mitochondrial proportion
p5 <- 
  plotCoords(spe, annotate = "subsets_mito_percent") + 
  ggtitle("Mito Proportion")

p6 <- 
  plotObsQC(spe, plot_type = "spot", in_tissue = "in_tissue", 
            annotate = "subsets_mito_percent_outliers", point_size = 0.2) + 
  ggtitle("Local Outliers (Mito Prop)")

# plot using patchwork
(p1 / p2) | (p3 / p4) | (p5 / p6)
```

Example 75 (r):
```r
# spot plot of log-transformed library size
p1 <- 
  plotCoords(spe, annotate="sum_log") + 
  ggtitle("log2(Library Size)")

p2 <- 
  plotObsQC(spe, plot_type = "spot", in_tissue = "in_tissue", 
            annotate = "sum_outliers", point_size = 0.2) + 
  ggtitle("Local Outliers (Library Size)")

# spot plot of log-transformed detected genes
p3 <- 
  plotCoords(spe, annotate = "detected_log") + 
  ggtitle("log2(Detected)")

p4 <- 
  plotObsQC(spe, plot_type = "spot", in_tissue = "in_tissue", 
            annotate = "detected_outliers", point_size = 0.2) + 
  ggtitle("Local Outliers (Detected)")

# spot plot of mitochondrial proportion
p5 <- 
  plotCoords(spe, annotate = "subsets_mito_percent") + 
  ggtitle("Mito Proportion")

p6 <- 
  plotObsQC(spe, plot_type = "spot", in_tissue = "in_tissue", 
            annotate = "subsets_mito_percent_outliers", point_size = 0.2) + 
  ggtitle("Local Outliers (Mito Prop)")

# plot using patchwork
(p1 / p2) | (p3 / p4) | (p5 / p6)
```

Example 76 (r):
```r
# spot plot of log-transformed library size
p1 <- 
  plotCoords(spe, annotate="sum_log") + 
  ggtitle("log2(Library Size)")

p2 <- 
  plotObsQC(spe, plot_type = "spot", in_tissue = "in_tissue", 
            annotate = "sum_outliers", point_size = 0.2) + 
  ggtitle("Local Outliers (Library Size)")

# spot plot of log-transformed detected genes
p3 <- 
  plotCoords(spe, annotate = "detected_log") + 
  ggtitle("log2(Detected)")

p4 <- 
  plotObsQC(spe, plot_type = "spot", in_tissue = "in_tissue", 
            annotate = "detected_outliers", point_size = 0.2) + 
  ggtitle("Local Outliers (Detected)")

# spot plot of mitochondrial proportion
p5 <- 
  plotCoords(spe, annotate = "subsets_mito_percent") + 
  ggtitle("Mito Proportion")

p6 <- 
  plotObsQC(spe, plot_type = "spot", in_tissue = "in_tissue", 
            annotate = "subsets_mito_percent_outliers", point_size = 0.2) + 
  ggtitle("Local Outliers (Mito Prop)")

# plot using patchwork
(p1 / p2) | (p3 / p4) | (p5 / p6)
```

Example 77 (unknown):
```unknown
# z-transformed library size and outliers
p1 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "sum_z", 
            annotate = "sum_outliers", point_size = 0.5) + 
  xlab("sum_outliers")

# z-transformed detected genes and outliers
p2 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "detected_z", 
            annotate = "detected_outliers", point_size = 0.5) + 
  xlab("detected_outliers")

# z-transformed mito percent and outliers
p3 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "subsets_mito_percent_z", 
            annotate = "subsets_mito_percent_outliers", point_size = 0.5) + 
  xlab("mito_outliers")

# plot using patchwork
p1 | p2 | p3
```

Example 78 (r):
```r
# z-transformed library size and outliers
p1 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "sum_z", 
            annotate = "sum_outliers", point_size = 0.5) + 
  xlab("sum_outliers")

# z-transformed detected genes and outliers
p2 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "detected_z", 
            annotate = "detected_outliers", point_size = 0.5) + 
  xlab("detected_outliers")

# z-transformed mito percent and outliers
p3 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "subsets_mito_percent_z", 
            annotate = "subsets_mito_percent_outliers", point_size = 0.5) + 
  xlab("mito_outliers")

# plot using patchwork
p1 | p2 | p3
```

Example 79 (r):
```r
# z-transformed library size and outliers
p1 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "sum_z", 
            annotate = "sum_outliers", point_size = 0.5) + 
  xlab("sum_outliers")

# z-transformed detected genes and outliers
p2 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "detected_z", 
            annotate = "detected_outliers", point_size = 0.5) + 
  xlab("detected_outliers")

# z-transformed mito percent and outliers
p3 <- 
  plotObsQC(spe, plot_type = "violin", x_metric = "subsets_mito_percent_z", 
            annotate = "subsets_mito_percent_outliers", point_size = 0.5) + 
  xlab("mito_outliers")

# plot using patchwork
p1 | p2 | p3
```

Example 80 (unknown):
```unknown
# select updated threshold for mito percent
spe$qc_mito <- spe$subsets_mito_percent > 28
table(spe$qc_mito)
```

Example 81 (r):
```r
# select updated threshold for mito percent
spe$qc_mito <- spe$subsets_mito_percent > 28
table(spe$qc_mito)
```

Example 82 (r):
```r
# select updated threshold for mito percent
spe$qc_mito <- spe$subsets_mito_percent > 28
table(spe$qc_mito)
```

Example 83 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3622    17
```

Example 84 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3622    17
```

Example 85 (unknown):
```unknown
# combine global outliers
spe$global_outliers <- 
  spe$qc_lib_size | spe$qc_detected | spe$qc_mito

# check number of global outliers
table(spe$global_outliers)
```

Example 86 (r):
```r
# combine global outliers
spe$global_outliers <- 
  spe$qc_lib_size | spe$qc_detected | spe$qc_mito

# check number of global outliers
table(spe$global_outliers)
```

Example 87 (r):
```r
# combine global outliers
spe$global_outliers <- 
  spe$qc_lib_size | spe$qc_detected | spe$qc_mito

# check number of global outliers
table(spe$global_outliers)
```

Example 88 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3614    25
```

Example 89 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3614    25
```

Example 90 (unknown):
```unknown
# combine local outliers
spe$local_outliers <- 
  spe$sum_outliers | spe$detected_outliers |
  spe$subsets_mito_percent_outliers

# check number of local outliers
table(spe$local_outliers)
```

Example 91 (r):
```r
# combine local outliers
spe$local_outliers <- 
  spe$sum_outliers | spe$detected_outliers |
  spe$subsets_mito_percent_outliers

# check number of local outliers
table(spe$local_outliers)
```

Example 92 (r):
```r
# combine local outliers
spe$local_outliers <- 
  spe$sum_outliers | spe$detected_outliers |
  spe$subsets_mito_percent_outliers

# check number of local outliers
table(spe$local_outliers)
```

Example 93 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3628    11
```

Example 94 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3628    11
```

Example 95 (unknown):
```unknown
# check spatial pattern of combined set of discarded spots
p1 <- plotObsQC(spe, plot_type = "spot", annotate = "global_outliers")

p2 <- plotObsQC(spe, plot_type = "spot", annotate = "local_outliers")

p1 + p2
```

Example 96 (r):
```r
# check spatial pattern of combined set of discarded spots
p1 <- plotObsQC(spe, plot_type = "spot", annotate = "global_outliers")

p2 <- plotObsQC(spe, plot_type = "spot", annotate = "local_outliers")

p1 + p2
```

Example 97 (r):
```r
# check spatial pattern of combined set of discarded spots
p1 <- plotObsQC(spe, plot_type = "spot", annotate = "global_outliers")

p2 <- plotObsQC(spe, plot_type = "spot", annotate = "local_outliers")

p1 + p2
```

Example 98 (unknown):
```unknown
# combine local and global outliers and store in 'discard' column
spe$discard <- spe$global_outliers | spe$local_outliers

# remove combined set of low-quality spots
spe <- spe[, !spe$discard]

# remove features with all 0 counts
spe <- spe[rowSums(counts(spe))>0, ]

dim(spe)
```

Example 99 (r):
```r
# combine local and global outliers and store in 'discard' column
spe$discard <- spe$global_outliers | spe$local_outliers

# remove combined set of low-quality spots
spe <- spe[, !spe$discard]

# remove features with all 0 counts
spe <- spe[rowSums(counts(spe))>0, ]

dim(spe)
```

Example 100 (r):
```r
# combine local and global outliers and store in 'discard' column
spe$discard <- spe$global_outliers | spe$local_outliers

# remove combined set of low-quality spots
spe <- spe[, !spe$discard]

# remove features with all 0 counts
spe <- spe[rowSums(counts(spe))>0, ]

dim(spe)
```

Example 101 (unknown):
```unknown
##  [1] 21833  3607
```

Example 102 (unknown):
```unknown
##  [1] 21833  3607
```

Example 103 (python):
```python
# load DLPFC artifact samples from SpotSweeper package
data(DLPFC_artifact)
spe.hangnail <- DLPFC_artifact

# identify mitochondrial genes
is_mito <- grepl("(^MT-)|(^mt-)", rowData(spe.hangnail)$gene_name)
table(is_mito)
rowData(spe.hangnail)$gene_name[is_mito]

# calculate per-spot QC metrics and store in colData
spe.hangnail <- addPerCellQC(spe.hangnail, subsets = list(mito = is_mito))
head(colData(spe.hangnail))
```

Example 104 (r):
```r
# load DLPFC artifact samples from SpotSweeper package
data(DLPFC_artifact)
spe.hangnail <- DLPFC_artifact

# identify mitochondrial genes
is_mito <- grepl("(^MT-)|(^mt-)", rowData(spe.hangnail)$gene_name)
table(is_mito)
rowData(spe.hangnail)$gene_name[is_mito]

# calculate per-spot QC metrics and store in colData
spe.hangnail <- addPerCellQC(spe.hangnail, subsets = list(mito = is_mito))
head(colData(spe.hangnail))
```

Example 105 (r):
```r
# load DLPFC artifact samples from SpotSweeper package
data(DLPFC_artifact)
spe.hangnail <- DLPFC_artifact

# identify mitochondrial genes
is_mito <- grepl("(^MT-)|(^mt-)", rowData(spe.hangnail)$gene_name)
table(is_mito)
rowData(spe.hangnail)$gene_name[is_mito]

# calculate per-spot QC metrics and store in colData
spe.hangnail <- addPerCellQC(spe.hangnail, subsets = list(mito = is_mito))
head(colData(spe.hangnail))
```

Example 106 (unknown):
```unknown
findArtifacts()
```

Example 107 (unknown):
```unknown
subsets_mito_percent
```

Example 108 (unknown):
```unknown
p1 <- plotCoords(spe.hangnail, annotate = "sum")
p2 <- plotCoords(spe.hangnail, annotate = "subsets_mito_percent")

p1 | p2
```

Example 109 (r):
```r
p1 <- plotCoords(spe.hangnail, annotate = "sum")
p2 <- plotCoords(spe.hangnail, annotate = "subsets_mito_percent")

p1 | p2
```

Example 110 (r):
```r
p1 <- plotCoords(spe.hangnail, annotate = "sum")
p2 <- plotCoords(spe.hangnail, annotate = "subsets_mito_percent")

p1 | p2
```

Example 111 (unknown):
```unknown
localVariance()
```

Example 112 (unknown):
```unknown
SpotSweeper
```

Example 113 (unknown):
```unknown
subsets_mito_percent
```

Example 114 (unknown):
```unknown
n_neighbors = 36
```

Example 115 (unknown):
```unknown
spe.hangnail <- 
  localVariance(spe.hangnail, metric = "subsets_mito_percent", 
                n_neighbors = 36, name = "local_mito_variance_k36")

plotCoords(spe.hangnail, annotate = "local_mito_variance_k36", point_size = 1)
```

Example 116 (r):
```r
spe.hangnail <- 
  localVariance(spe.hangnail, metric = "subsets_mito_percent", 
                n_neighbors = 36, name = "local_mito_variance_k36")

plotCoords(spe.hangnail, annotate = "local_mito_variance_k36", point_size = 1)
```

Example 117 (r):
```r
spe.hangnail <- 
  localVariance(spe.hangnail, metric = "subsets_mito_percent", 
                n_neighbors = 36, name = "local_mito_variance_k36")

plotCoords(spe.hangnail, annotate = "local_mito_variance_k36", point_size = 1)
```

Example 118 (unknown):
```unknown
# get local mito ratio variance of a normal sample
spe <- 
  localVariance(spe, metric = "subsets_mito_percent", 
                n_neighbors = 36, name = "local_mito_variance_k36")

# plot distribution of local variance in mitochondrial percentage
hangnail_sample <- 
  data.frame(local_mito_variance = spe.hangnail$local_mito_variance_k36)

normal_sample <- 
  data.frame(local_mito_variance = spe$local_mito_variance_k36)

p1 <- ggplot(hangnail_sample, aes(x = local_mito_variance)) + 
  geom_density(fill = "gray", alpha = 0.5) + 
  ggtitle("Hangnail Sample")

p2 <- ggplot(normal_sample, aes(x = local_mito_variance)) + 
  geom_density(fill = "gray", alpha = 0.5) + 
  ggtitle("Normal Sample")

p1 | p2
```

Example 119 (r):
```r
# get local mito ratio variance of a normal sample
spe <- 
  localVariance(spe, metric = "subsets_mito_percent", 
                n_neighbors = 36, name = "local_mito_variance_k36")

# plot distribution of local variance in mitochondrial percentage
hangnail_sample <- 
  data.frame(local_mito_variance = spe.hangnail$local_mito_variance_k36)

normal_sample <- 
  data.frame(local_mito_variance = spe$local_mito_variance_k36)

p1 <- ggplot(hangnail_sample, aes(x = local_mito_variance)) + 
  geom_density(fill = "gray", alpha = 0.5) + 
  ggtitle("Hangnail Sample")

p2 <- ggplot(normal_sample, aes(x = local_mito_variance)) + 
  geom_density(fill = "gray", alpha = 0.5) + 
  ggtitle("Normal Sample")

p1 | p2
```

Example 120 (r):
```r
# get local mito ratio variance of a normal sample
spe <- 
  localVariance(spe, metric = "subsets_mito_percent", 
                n_neighbors = 36, name = "local_mito_variance_k36")

# plot distribution of local variance in mitochondrial percentage
hangnail_sample <- 
  data.frame(local_mito_variance = spe.hangnail$local_mito_variance_k36)

normal_sample <- 
  data.frame(local_mito_variance = spe$local_mito_variance_k36)

p1 <- ggplot(hangnail_sample, aes(x = local_mito_variance)) + 
  geom_density(fill = "gray", alpha = 0.5) + 
  ggtitle("Hangnail Sample")

p2 <- ggplot(normal_sample, aes(x = local_mito_variance)) + 
  geom_density(fill = "gray", alpha = 0.5) + 
  ggtitle("Normal Sample")

p1 | p2
```

Example 121 (unknown):
```unknown
findArtifacts()
```

Example 122 (unknown):
```unknown
subsets_mito_ratio
```

Example 123 (unknown):
```unknown
shape = "hexagonal"
```

Example 124 (unknown):
```unknown
shape = "square"
```

Example 125 (unknown):
```unknown
spe.hangnail <- findArtifacts(
  spe.hangnail, mito_percent = "expr_chrM_ratio", 
  mito_sum = "expr_chrM", n_order = 7, 
  shape = "hexagonal", name = "artifact")

plotObsQC(spe.hangnail, plot_type = "spot", annotate = "artifact")
```

Example 126 (r):
```r
spe.hangnail <- findArtifacts(
  spe.hangnail, mito_percent = "expr_chrM_ratio", 
  mito_sum = "expr_chrM", n_order = 7, 
  shape = "hexagonal", name = "artifact")

plotObsQC(spe.hangnail, plot_type = "spot", annotate = "artifact")
```

Example 127 (r):
```r
spe.hangnail <- findArtifacts(
  spe.hangnail, mito_percent = "expr_chrM_ratio", 
  mito_sum = "expr_chrM", n_order = 7, 
  shape = "hexagonal", name = "artifact")

plotObsQC(spe.hangnail, plot_type = "spot", annotate = "artifact")
```

Example 128 (unknown):
```unknown
# removing hangnail artifacts prior to downstream analyses
spe.hangnail <- spe.hangnail[, !spe.hangnail$artifact]
```

Example 129 (r):
```r
# removing hangnail artifacts prior to downstream analyses
spe.hangnail <- spe.hangnail[, !spe.hangnail$artifact]
```

Example 130 (r):
```r
# removing hangnail artifacts prior to downstream analyses
spe.hangnail <- spe.hangnail[, !spe.hangnail$artifact]
```

Example 131 (unknown):
```unknown
# histogram of cell counts
hist(spe$cell_count, breaks = 20)
```

Example 132 (r):
```r
# histogram of cell counts
hist(spe$cell_count, breaks = 20)
```

Example 133 (r):
```r
# histogram of cell counts
hist(spe$cell_count, breaks = 20)
```

Example 134 (unknown):
```unknown
# distribution of cells per spot
tbl_cells_per_spot <- table(spe$cell_count)
tbl_cells_per_spot
```

Example 135 (r):
```r
# distribution of cells per spot
tbl_cells_per_spot <- table(spe$cell_count)
tbl_cells_per_spot
```

Example 136 (r):
```r
# distribution of cells per spot
tbl_cells_per_spot <- table(spe$cell_count)
tbl_cells_per_spot
```

Example 137 (unknown):
```unknown
##  
##    0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18 
##   79 207 476 621 614 537 417 285 139  92  50  25  18  10   9   3   8   2   1 
##   19  20  21  22  23  25  26  27 
##    2   3   2   1   1   2   2   1
```

Example 138 (unknown):
```unknown
##  
##    0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18 
##   79 207 476 621 614 537 417 285 139  92  50  25  18  10   9   3   8   2   1 
##   19  20  21  22  23  25  26  27 
##    2   3   2   1   1   2   2   1
```

Example 139 (unknown):
```unknown
# plot number of expressed genes vs. number of cells per spot
plotObsQC(spe, plot_type = "scatter", 
          x_metric = "cell_count", y_metric = "detected", 
          x_threshold = 10)
```

Example 140 (r):
```r
# plot number of expressed genes vs. number of cells per spot
plotObsQC(spe, plot_type = "scatter", 
          x_metric = "cell_count", y_metric = "detected", 
          x_threshold = 10)
```

Example 141 (r):
```r
# plot number of expressed genes vs. number of cells per spot
plotObsQC(spe, plot_type = "scatter", 
          x_metric = "cell_count", y_metric = "detected", 
          x_threshold = 10)
```

Example 142 (unknown):
```unknown
##  `geom_smooth()` using formula = 'y ~ x'
##  `stat_xsidebin()` using `bins = 30`. Pick better value `binwidth`.
##  `stat_ysidebin()` using `bins = 30`. Pick better value `binwidth`.
```

Example 143 (unknown):
```unknown
##  `geom_smooth()` using formula = 'y ~ x'
##  `stat_xsidebin()` using `bins = 30`. Pick better value `binwidth`.
##  `stat_ysidebin()` using `bins = 30`. Pick better value `binwidth`.
```

Example 144 (unknown):
```unknown
# select QC threshold for number of cells per spot
spe$qc_cell_count <- colData(spe)$cell_count > 10
table(spe$qc_cell_count)
```

Example 145 (r):
```r
# select QC threshold for number of cells per spot
spe$qc_cell_count <- colData(spe)$cell_count > 10
table(spe$qc_cell_count)
```

Example 146 (r):
```r
# select QC threshold for number of cells per spot
spe$qc_cell_count <- colData(spe)$cell_count > 10
table(spe$qc_cell_count)
```

Example 147 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3517    90
```

Example 148 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   3517    90
```

Example 149 (unknown):
```unknown
# check spatial pattern of discarded spots
plotObsQC(spe, plot_type = "spot", annotate = "qc_cell_count")
```

Example 150 (r):
```r
# check spatial pattern of discarded spots
plotObsQC(spe, plot_type = "spot", annotate = "qc_cell_count")
```

Example 151 (r):
```r
# check spatial pattern of discarded spots
plotObsQC(spe, plot_type = "spot", annotate = "qc_cell_count")
```

Example 152 (unknown):
```unknown
# distribution of cells per spot
tbl_cells_per_spot[1:13]
```

Example 153 (r):
```r
# distribution of cells per spot
tbl_cells_per_spot[1:13]
```

Example 154 (r):
```r
# distribution of cells per spot
tbl_cells_per_spot[1:13]
```

Example 155 (unknown):
```unknown
##  
##    0   1   2   3   4   5   6   7   8   9  10  11  12 
##   79 207 476 621 614 537 417 285 139  92  50  25  18
```

Example 156 (unknown):
```unknown
##  
##    0   1   2   3   4   5   6   7   8   9  10  11  12 
##   79 207 476 621 614 537 417 285 139  92  50  25  18
```

Example 157 (unknown):
```unknown
# as proportions
prop_cells_per_spot <- round(tbl_cells_per_spot / sum(tbl_cells_per_spot), 2)
prop_cells_per_spot[1:13]
```

Example 158 (r):
```r
# as proportions
prop_cells_per_spot <- round(tbl_cells_per_spot / sum(tbl_cells_per_spot), 2)
prop_cells_per_spot[1:13]
```

Example 159 (r):
```r
# as proportions
prop_cells_per_spot <- round(tbl_cells_per_spot / sum(tbl_cells_per_spot), 2)
prop_cells_per_spot[1:13]
```

Example 160 (unknown):
```unknown
##  
##     0    1    2    3    4    5    6    7    8    9   10   11   12 
##  0.02 0.06 0.13 0.17 0.17 0.15 0.12 0.08 0.04 0.03 0.01 0.01 0.00
```

Example 161 (unknown):
```unknown
##  
##     0    1    2    3    4    5    6    7    8    9   10   11   12 
##  0.02 0.06 0.13 0.17 0.17 0.15 0.12 0.08 0.04 0.03 0.01 0.01 0.00
```

Example 162 (unknown):
```unknown
# filter genes: remove zeros
spe_save <- spe_save[rowSums(counts(spe_save)) != 0, ]
# save object
saveRDS(spe_save, file = "seq-spe_qc.rds")
```

Example 163 (r):
```r
# filter genes: remove zeros
spe_save <- spe_save[rowSums(counts(spe_save)) != 0, ]
# save object
saveRDS(spe_save, file = "seq-spe_qc.rds")
```

Example 164 (r):
```r
# filter genes: remove zeros
spe_save <- spe_save[rowSums(counts(spe_save)) != 0, ]
# save object
saveRDS(spe_save, file = "seq-spe_qc.rds")
```

---

## 31 Differential spatial patterns – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/mult-diff-spatial-patterns.html

**Contents:**
- Table of contents
- 31 Differential spatial patterns
- 31.1 Preamble
  - 31.1.1 Introduction
  - 31.1.2 Dependencies
  - 31.1.3 Load data
- 31.2 DESpace
- 31.3 Visualization
- 31.4 Appendix
  - References

Recent advances in spatial transcriptomics (ST) techniques have facilitated the generation of multi-sample datasets across various experimental conditions (e.g. healthy vs. diseased, or multiple treatments). When multi-sample, multi-condition ST data are available, differential analysis can be performed to identify genes with distinct spatial expression patterns that change between conditions either across domains or within any domain; we call these differential spatial pattern (DSP) genes.

A DSP gene may be spatially variable in one condition and display spatially uniform expression in another one, or it could be spatially variable in all conditions, but with distinct spatial expression patterns. Conversely, genes that show spatially uniform abundance, or that are spatially variable with the same spatial structure in all conditions, are not considered DSP, because their spatial distribution is unchanged. Another way to think about DSP is that it is the spatial analog of ‘differential state analysis’ for single cell analyses. That is, here we focus on differences in expression within any domain (or different across domains) between conditions.

Identifying DSP genes can provide valuable insights into how gene expression spatial structures change across experimental conditions, helping to understand the underlying biological processes.

In this demo, we will analyze a Stereo-seq dataset from axolotl brain tissues collected at various stages of regeneration (Wei et al. 2022), which includes multiple samples (i.e. serial sections) measured under multiple experimental conditions (regeneration stages).

In the original dataset, which is publicly available through the Spatial Transcript Omics DataBase, there are 5 stages with multiple sections, totaling 16 samples (3 to 4 sections per stage).

For computational reasons, we use 3 stages in this chapter – 2, 10, and 20 days post injury (DPI) – and only two sections per stage. The analysis framework uses pre-computed spatial domains generated with Banksy (Singhal et al. 2024) (see Chapter 26). For preprocessing details of this dataset, see the muSpaData Bioconductor package.

Here, we briefly demonstrate how to identify DSP genes using the DESpace (Cai, Robinson, and Tiberi 2024) Bioconductor package. For more details, see the package vignette. In brief, spot- or cell-level counts are aggregated into pseudobulk counts for each sample and domain, and these are compared across domains and conditions. DSP focuses on testing whether (condition x domain) interaction terms in the model are different from zero. In other words, does the expression of a gene change between conditions, but change differently for some domains compared to others?

In order to identify the key spatial cluster (domain) where expression changes across conditions, we use the individual_dsp() function, which focuses on domain-specific DSP.

DSP genes can be further investigated, for example, by plotting the spatial expression of genes across conditions, or the log2-transformed counts per million of genes across different clusters and conditions.

The boxplots below show the average log-CPM for cluster 2 and for all other clusters (excluding cluster 2) across different time points. The largest difference between cluster 2 and the remaining clusters is observed at 2 DPI, with the difference decreasing over time. At 20 DPI, no significant log-CPM differences are observed between the clusters. This suggests that spatial patterns change across conditions (i.e. time stages).

**Examples:**

Example 1 (unknown):
```unknown
library(edgeR)
library(DESpace)
library(ggplot2)
library(ggspavis)
library(muSpaData)
library(patchwork)
```

Example 2 (r):
```r
library(edgeR)
library(DESpace)
library(ggplot2)
library(ggspavis)
library(muSpaData)
library(patchwork)
```

Example 3 (r):
```r
library(edgeR)
library(DESpace)
library(ggplot2)
library(ggspavis)
library(muSpaData)
library(patchwork)
```

Example 4 (unknown):
```unknown
spe <- Wei22_example()
```

Example 5 (r):
```r
spe <- Wei22_example()
```

Example 6 (r):
```r
spe <- Wei22_example()
```

Example 7 (unknown):
```unknown
spatialCoordsNames(spe) <- c("x", "y")
spe
```

Example 8 (r):
```r
spatialCoordsNames(spe) <- c("x", "y")
spe
```

Example 9 (r):
```r
spatialCoordsNames(spe) <- c("x", "y")
spe
```

Example 10 (python):
```python
##  class: SpatialExperiment 
##  dim: 5000 55660 
##  metadata(0):
##  assays(2): counts logcounts
##  rownames(5000): AMEX60DD009830 AMEX60DD009962 ... AMEX60DD004094
##    AMEX60DD054542
##  rowData names(2): gene_name gene_id
##  colnames(55660): CELL.17879.10DPI_1 CELL.17922.10DPI_1 ...
##    CELL.9123.2DPI_2 CELL.9124.2DPI_2
##  colData names(5): sample_id condition Banksy_smooth sdimx sdimy
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : x y
##  imgData names(1): sample_id
```

Example 11 (python):
```python
##  class: SpatialExperiment 
##  dim: 5000 55660 
##  metadata(0):
##  assays(2): counts logcounts
##  rownames(5000): AMEX60DD009830 AMEX60DD009962 ... AMEX60DD004094
##    AMEX60DD054542
##  rowData names(2): gene_name gene_id
##  colnames(55660): CELL.17879.10DPI_1 CELL.17922.10DPI_1 ...
##    CELL.9123.2DPI_2 CELL.9124.2DPI_2
##  colData names(5): sample_id condition Banksy_smooth sdimx sdimy
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
##  spatialCoords names(2) : x y
##  imgData names(1): sample_id
```

Example 12 (unknown):
```unknown
plotCoords(spe, 
    annotate="Banksy_smooth", 
    in_tissue=NULL,
    x_coord="sdimx", 
    y_coord="sdimy", 
    y_reverse=FALSE,
    sample_id="sample_id") + 
    theme(legend.key.size=unit(0, "lines")) + 
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 13 (r):
```r
plotCoords(spe, 
    annotate="Banksy_smooth", 
    in_tissue=NULL,
    x_coord="sdimx", 
    y_coord="sdimy", 
    y_reverse=FALSE,
    sample_id="sample_id") + 
    theme(legend.key.size=unit(0, "lines")) + 
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 14 (r):
```r
plotCoords(spe, 
    annotate="Banksy_smooth", 
    in_tissue=NULL,
    x_coord="sdimx", 
    y_coord="sdimy", 
    y_reverse=FALSE,
    sample_id="sample_id") + 
    theme(legend.key.size=unit(0, "lines")) + 
    scale_color_manual(values=unname(pals::trubetskoy()))
```

Example 15 (python):
```python
# run 'DESpace'
dsp <- dsp_test(spe, 
    sample_col="sample_id", 
    condition_col="condition", 
    cluster_col="Banksy_smooth",
    # return full statistics 
    # from 'edgeR::glmFit/LRT'
    verbose=TRUE)
```

Example 16 (r):
```r
# run 'DESpace'
dsp <- dsp_test(spe, 
    sample_col="sample_id", 
    condition_col="condition", 
    cluster_col="Banksy_smooth",
    # return full statistics 
    # from 'edgeR::glmFit/LRT'
    verbose=TRUE)
```

Example 17 (r):
```r
# run 'DESpace'
dsp <- dsp_test(spe, 
    sample_col="sample_id", 
    condition_col="condition", 
    cluster_col="Banksy_smooth",
    # return full statistics 
    # from 'edgeR::glmFit/LRT'
    verbose=TRUE)
```

Example 18 (unknown):
```unknown
# extract gene-level results
names(dsp_global <- dsp$gene_results)
```

Example 19 (r):
```r
# extract gene-level results
names(dsp_global <- dsp$gene_results)
```

Example 20 (r):
```r
# extract gene-level results
names(dsp_global <- dsp$gene_results)
```

Example 21 (unknown):
```unknown
##   [1] "gene_id"                          "logFC.condition20DPI.cluster_id1"
##   [3] "logFC.condition2DPI.cluster_id1"  "logFC.condition20DPI.cluster_id2"
##   [5] "logFC.condition2DPI.cluster_id2"  "logFC.condition20DPI.cluster_id3"
##   [7] "logFC.condition2DPI.cluster_id3"  "logFC.condition20DPI.cluster_id4"
##   [9] "logFC.condition2DPI.cluster_id4"  "logCPM"                          
##  [11] "LR"                               "PValue"                          
##  [13] "FDR"
```

Example 22 (unknown):
```unknown
##   [1] "gene_id"                          "logFC.condition20DPI.cluster_id1"
##   [3] "logFC.condition2DPI.cluster_id1"  "logFC.condition20DPI.cluster_id2"
##   [5] "logFC.condition2DPI.cluster_id2"  "logFC.condition20DPI.cluster_id3"
##   [7] "logFC.condition2DPI.cluster_id3"  "logFC.condition20DPI.cluster_id4"
##   [9] "logFC.condition2DPI.cluster_id4"  "logCPM"                          
##  [11] "LR"                               "PValue"                          
##  [13] "FDR"
```

Example 23 (unknown):
```unknown
# count significant DSP genes 
# (at 5% FDR significance level)
table(dsp_global$FDR <= 0.05)
```

Example 24 (r):
```r
# count significant DSP genes 
# (at 5% FDR significance level)
table(dsp_global$FDR <= 0.05)
```

Example 25 (r):
```r
# count significant DSP genes 
# (at 5% FDR significance level)
table(dsp_global$FDR <= 0.05)
```

Example 26 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   4799   201
```

Example 27 (unknown):
```unknown
##  
##  FALSE  TRUE 
##   4799   201
```

Example 28 (unknown):
```unknown
individual_dsp()
```

Example 29 (unknown):
```unknown
dsp_clu <- individual_dsp(spe, 
    sample_col="sample_id", 
    condition_col="condition",
    cluster_col="Banksy_smooth")
```

Example 30 (r):
```r
dsp_clu <- individual_dsp(spe, 
    sample_col="sample_id", 
    condition_col="condition",
    cluster_col="Banksy_smooth")
```

Example 31 (r):
```r
dsp_clu <- individual_dsp(spe, 
    sample_col="sample_id", 
    condition_col="condition",
    cluster_col="Banksy_smooth")
```

Example 32 (unknown):
```unknown
# results for cluster 2
dsp_clu2 <- dsp_clu$`2`
head(dsp_clu2, n=3)
```

Example 33 (r):
```r
# results for cluster 2
dsp_clu2 <- dsp_clu$`2`
head(dsp_clu2, n=3)
```

Example 34 (r):
```r
# results for cluster 2
dsp_clu2 <- dsp_clu$`2`
head(dsp_clu2, n=3)
```

Example 35 (unknown):
```unknown
##                        gene_id logFC.condition20DPI.cluster_id2
##  AMEX60DD014721 AMEX60DD014721                       -0.5801491
##  AMEX60DD014991 AMEX60DD014991                        2.6942759
##  AMEX60DD055246 AMEX60DD055246                       -0.2661447
##                 logFC.condition2DPI.cluster_id2   logCPM       LR
##  AMEX60DD014721                        1.270049 9.582333 76.16657
##  AMEX60DD014991                        3.015124 7.330327 73.02536
##  AMEX60DD055246                       -2.298603 5.661946 60.91208
##                       PValue          FDR
##  AMEX60DD014721 2.888278e-17 1.444139e-13
##  AMEX60DD014991 1.389135e-16 3.472837e-13
##  AMEX60DD055246 5.930751e-14 9.884585e-11
```

Example 36 (unknown):
```unknown
##                        gene_id logFC.condition20DPI.cluster_id2
##  AMEX60DD014721 AMEX60DD014721                       -0.5801491
##  AMEX60DD014991 AMEX60DD014991                        2.6942759
##  AMEX60DD055246 AMEX60DD055246                       -0.2661447
##                 logFC.condition2DPI.cluster_id2   logCPM       LR
##  AMEX60DD014721                        1.270049 9.582333 76.16657
##  AMEX60DD014991                        3.015124 7.330327 73.02536
##  AMEX60DD055246                       -2.298603 5.661946 60.91208
##                       PValue          FDR
##  AMEX60DD014721 2.888278e-17 1.444139e-13
##  AMEX60DD014991 1.389135e-16 3.472837e-13
##  AMEX60DD055246 5.930751e-14 9.884585e-11
```

Example 37 (python):
```python
# top DSP gene for cluster 2
top_dsp <- dsp_clu2$gene_id[1]

# get gene symbols from Ensembl identifiers
idx <- match(top_dsp, rowData(spe)$gene_name)
(.gs <- rowData(spe)$gene_id[idx])
```

Example 38 (r):
```r
# top DSP gene for cluster 2
top_dsp <- dsp_clu2$gene_id[1]

# get gene symbols from Ensembl identifiers
idx <- match(top_dsp, rowData(spe)$gene_name)
(.gs <- rowData(spe)$gene_id[idx])
```

Example 39 (r):
```r
# top DSP gene for cluster 2
top_dsp <- dsp_clu2$gene_id[1]

# get gene symbols from Ensembl identifiers
idx <- match(top_dsp, rowData(spe)$gene_name)
(.gs <- rowData(spe)$gene_id[idx])
```

Example 40 (unknown):
```unknown
##  [1] "ECM1"
```

Example 41 (unknown):
```unknown
##  [1] "ECM1"
```

Example 42 (unknown):
```unknown
.ids <- levels(spe$sample_id)
lapply(seq_along(.ids), \(.) {
    .spe <- spe[, spe$sample_id == .ids[.]]
    p <- FeaturePlot(.spe, 
        feature=top_dsp,
        platform="Stereo-seq",
        coordinates=c("sdimx", "sdimy"),
        cluster_col="Banksy_smooth", cluster="2",
        diverging=TRUE, low="gray95", high="blue")
    # ignore alignment
    free(p[[1]] + ggtitle(.ids[.])) 
}) |> wrap_plots(ncol=3)
```

Example 43 (r):
```r
.ids <- levels(spe$sample_id)
lapply(seq_along(.ids), \(.) {
    .spe <- spe[, spe$sample_id == .ids[.]]
    p <- FeaturePlot(.spe, 
        feature=top_dsp,
        platform="Stereo-seq",
        coordinates=c("sdimx", "sdimy"),
        cluster_col="Banksy_smooth", cluster="2",
        diverging=TRUE, low="gray95", high="blue")
    # ignore alignment
    free(p[[1]] + ggtitle(.ids[.])) 
}) |> wrap_plots(ncol=3)
```

Example 44 (r):
```r
.ids <- levels(spe$sample_id)
lapply(seq_along(.ids), \(.) {
    .spe <- spe[, spe$sample_id == .ids[.]]
    p <- FeaturePlot(.spe, 
        feature=top_dsp,
        platform="Stereo-seq",
        coordinates=c("sdimx", "sdimy"),
        cluster_col="Banksy_smooth", cluster="2",
        diverging=TRUE, low="gray95", high="blue")
    # ignore alignment
    free(p[[1]] + ggtitle(.ids[.])) 
}) |> wrap_plots(ncol=3)
```

Example 45 (unknown):
```unknown
# calculate log-CPM
log_cpm <- edgeR::cpm(dsp$estimated_y, log=TRUE)
nms <- colnames(log_cpm)
# wrangling
dat <- data.frame(
    log_cpm=log_cpm[top_dsp, ],
    Banksy=factor(sub(".*_", "", nms)), 
    sample_id=sub("(_[0-9]+)$", "", nms),
    day=as.numeric(sub("([0-9]+)DPI.*", "\\1", nms)))
# visualization
ggplot(dat, aes(factor(day), log_cpm)) + 
    geom_jitter(aes(col=Banksy), size=2, width=0.1) + 
    geom_boxplot(aes(fill=ifelse(Banksy == "2", "cluster 2", "other"))) + 
    scale_x_discrete("Days post injury", breaks=unique(dat$day)) + 
    scale_fill_manual(NULL, values=c("limegreen", "gray")) + 
    labs(title=.gs, y="log2 counts per million (logCPM)") + 
    theme(legend.position="right")
```

Example 46 (r):
```r
# calculate log-CPM
log_cpm <- edgeR::cpm(dsp$estimated_y, log=TRUE)
nms <- colnames(log_cpm)
# wrangling
dat <- data.frame(
    log_cpm=log_cpm[top_dsp, ],
    Banksy=factor(sub(".*_", "", nms)), 
    sample_id=sub("(_[0-9]+)$", "", nms),
    day=as.numeric(sub("([0-9]+)DPI.*", "\\1", nms)))
# visualization
ggplot(dat, aes(factor(day), log_cpm)) + 
    geom_jitter(aes(col=Banksy), size=2, width=0.1) + 
    geom_boxplot(aes(fill=ifelse(Banksy == "2", "cluster 2", "other"))) + 
    scale_x_discrete("Days post injury", breaks=unique(dat$day)) + 
    scale_fill_manual(NULL, values=c("limegreen", "gray")) + 
    labs(title=.gs, y="log2 counts per million (logCPM)") + 
    theme(legend.position="right")
```

Example 47 (r):
```r
# calculate log-CPM
log_cpm <- edgeR::cpm(dsp$estimated_y, log=TRUE)
nms <- colnames(log_cpm)
# wrangling
dat <- data.frame(
    log_cpm=log_cpm[top_dsp, ],
    Banksy=factor(sub(".*_", "", nms)), 
    sample_id=sub("(_[0-9]+)$", "", nms),
    day=as.numeric(sub("([0-9]+)DPI.*", "\\1", nms)))
# visualization
ggplot(dat, aes(factor(day), log_cpm)) + 
    geom_jitter(aes(col=Banksy), size=2, width=0.1) + 
    geom_boxplot(aes(fill=ifelse(Banksy == "2", "cluster 2", "other"))) + 
    scale_x_discrete("Days post injury", breaks=unique(dat$day)) + 
    scale_fill_manual(NULL, values=c("limegreen", "gray")) + 
    labs(title=.gs, y="log2 counts per million (logCPM)") + 
    theme(legend.position="right")
```

---

## Appendix B — Related resources – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/apx-related-resources.html

**Contents:**
- Table of contents
- Appendix B — Related resources
- B.1 Introduction
- B.2 Data preprocessing procedures
- B.3 Resources for other spatial omics platforms
- B.4 Data structures
- B.5 Statistical concepts
- References

This chapter provides links to several related resources from the Bioconductor and other communities.

Workflows and other resources for data from other spatial omics platforms:

Analysis workflow for IMC data: Online book providing a workflow highlighting the use of R/Bioconductor packages to analyze single-cell data obtained from segmented imaging mass cytometry (IMC) images. Examples focus on IMC data and can also be applied to images obtained by other highly-multiplexed imaging technologies, e.g. CODEX, MIBI, and mIF.

VectraPolarisData: Bioconductor data package providing multiplex single-cell imaging datasets collected on Vectra Polaris and Vectra 3 instruments.

Data structures for storing data from spatial transcriptomics and other spatial omics platforms outside R/Bioconductor:

AnnData: Python class for storing single-cell and spatial data in the scverse framework.

Giotto classes: R classes used to store spatial omics data within the Giotto Suite framework (Chen2023-Giotto-Suite?; Dries et al. 2021).

SpatialData: Python class for storing data from spatial transcriptomics and other spatial omics platforms.

Modern Statistics for Modern Biology: Online textbook on concepts in modern statistics for high-throughput and high-dimensional biology. This book includes a detailed chapter on image data and spatial statistics.

Harnessing the Potential of Spatial Statistics for Spatial Omics Data with pasta: Online resource describing concepts from spatial statistics that apply to spatial -omics datasets. This online resource also has a preprint published at arXiv:2412.01561.

---

## 33 Structure-based analysis – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/mult-structure-based.html

**Contents:**
- Table of contents
- 33 Structure-based analysis
- 33.1 Preamble
  - 33.1.1 Introduction
  - 33.1.2 Dependencies
  - 33.1.3 Load data
- 33.2 Visualize data
- 33.3 Islet reconstrution
- 33.4 Quantification of geometric features
- 33.5 Between-sample comparison
- 33.6 Appendix
  - References

Spatial omics data allow us to quantify various features that are related to tissue architecture. This allows us to perform comparisons of anatomical structure-derived features. We will refer to this type of analysis as structure-based analysis.

We will use the sosta package (Gunz, Crowell, and Robinson 2025) to reconstruct and quantify pancreatic islets from human donors suffering different stages of diabetic type 1 (T1D) and healthy controls (Damond et al. 2019). We will then compare some of the features between conditions.

An assay-free version of the dataset is available through our OSF repository (used here to reduce runtime as the following analyses do not require assay data):

First, we plot a few selected fields of view (FOVs).

Next, we will reconstruct or segment the individual islets using a density-based approach implemented in sosta.

The sosta package uses a reconstruction method based on the point pattern density of the islet cells. This method needs two parameters:

Shown on the left is a density (pixel-level) image, and on the right a histogram of the intensity values. The method selects every pixel above a certain threshold for reconstruction. The smoothing bandwidth that generates the image is estimated using cross-validation (see function bw.diggle() of the spatstat.explore package from CRAN).

The threshold is estimated by taking the mean between the two modes of the (truncated) pixel intensity distribution. The function estimateReconstructionParametersSPE() repeats the estimation of these parameters for a selection of images in the dataset.

To make the reconstruction comparable between images we then use a fixed set of parameters for all images, in our case the mean of the individual parameters for a subset of the dataset.

Now we can inspect the reconstruction in the sample images.

The allIslets object is a simple feature collection which contains polygons (<GEOMETRY> column), a structure identifier (structID), and the image identifier (image_name). We will add some patient metadata to the object.

Now we can proceed with quantification of geometric aspects of the islets, and combine them with patient information.

PCA can give us an overview of the different features; here, each dot represents one structure.

Let’s focus on the area of the islets and facet by stage to look at patient variability. As the distribution is very skewed, we will use a 1/4-power transformation on the area of the islets. The transformation was chosen after inspection of the model diagnostics (see below).

An important aspect to note is that the individual structure metrics are not independent measurements, since there are generally repeated measurments (i.e., multiple islets) per slide and per patient. Therefore, we need to account for this correlation between measurements.

To account for this, we will use mixed linear models with random effects for the patient and the individual slides (image name). The lme4 package will be use for fitting linear mixed effects models (Bates et al. 2015) and lmerTest for p-value calculations (Kuznetsova, Brockhoff, and Christensen 2017).

From the fixed effects section in the model summary above, we note that there is a statistically significant difference in the transformed islet area of long-duration patients compared to non-diabetic patients, while the effect for onset patients is not significant at the 5% level. This result accounts for correlation at the patient and image level as modeled by random intercepts. The transformation (1/4-power) was chosen after inspection of the residual behavior in the model diagnostics for this dataset and feature of interest specifically.

This chapter is based on the sosta vignette “2. Reconstruction and analysis of pancreatic islets from IMC data”.

Additional packages to calculate anatomical structure-derived features include:

The Bioconductor packages SPIAT and imcRtools offer other functions to quantify features on the anatomical structure level. These could also be input for mixed effect modeling as illustrated above.

The packages vegan and poem are useful when calculating diversity metrics within structures and/or border regions. To identify border regions and how to overlap anatomical regions with sample coordinates, please have a look at the sosta vignette.

**Examples:**

Example 1 (unknown):
```unknown
library(sf)
library(osfr)
library(lme4)
library(dplyr)
library(tidyr)
library(sosta)
library(ggplot2)
library(lmerTest)
library(ggfortify)
library(ExperimentHub)
library(SpatialExperiment)
# set seed for random number generation
# in order to make results reproducible
set.seed(8048)
```

Example 2 (r):
```r
library(sf)
library(osfr)
library(lme4)
library(dplyr)
library(tidyr)
library(sosta)
library(ggplot2)
library(lmerTest)
library(ggfortify)
library(ExperimentHub)
library(SpatialExperiment)
# set seed for random number generation
# in order to make results reproducible
set.seed(8048)
```

Example 3 (r):
```r
library(sf)
library(osfr)
library(lme4)
library(dplyr)
library(tidyr)
library(sosta)
library(ggplot2)
library(lmerTest)
library(ggfortify)
library(ExperimentHub)
library(SpatialExperiment)
# set seed for random number generation
# in order to make results reproducible
set.seed(8048)
```

Example 4 (python):
```python
# load data from OSF repository (for smaller download)
osf_repo <- osf_retrieve_node("https://osf.io/5n4q3/")
osf_files <- osf_ls_files(osf_repo, 
    path="zzz", n_max=Inf,
    pattern="Damond_noAssays.rds")
dir.create(td <- tempfile())
foo <- osf_download(osf_files, path=td)
spe <- readRDS(file.path(td, list.files(td, ".rds")))
table(spe$patient_id, spe$patient_stage)
```

Example 5 (r):
```r
# load data from OSF repository (for smaller download)
osf_repo <- osf_retrieve_node("https://osf.io/5n4q3/")
osf_files <- osf_ls_files(osf_repo, 
    path="zzz", n_max=Inf,
    pattern="Damond_noAssays.rds")
dir.create(td <- tempfile())
foo <- osf_download(osf_files, path=td)
spe <- readRDS(file.path(td, list.files(td, ".rds")))
table(spe$patient_id, spe$patient_stage)
```

Example 6 (r):
```r
# load data from OSF repository (for smaller download)
osf_repo <- osf_retrieve_node("https://osf.io/5n4q3/")
osf_files <- osf_ls_files(osf_repo, 
    path="zzz", n_max=Inf,
    pattern="Damond_noAssays.rds")
dir.create(td <- tempfile())
foo <- osf_download(osf_files, path=td)
spe <- readRDS(file.path(td, list.files(td, ".rds")))
table(spe$patient_id, spe$patient_stage)
```

Example 7 (unknown):
```unknown
##        
##         Long-duration Non-diabetic  Onset
##    6089         91634            0      0
##    6126             0       158693      0
##    6134             0       181609      0
##    6180        141450            0      0
##    6228             0            0 142106
##    6264        146123            0      0
##    6278             0       185399      0
##    6362             0            0 202272
##    6380             0            0 129456
##    6386             0       127350      0
##    6414             0            0 166052
##    6418        104830            0      0
```

Example 8 (unknown):
```unknown
##        
##         Long-duration Non-diabetic  Onset
##    6089         91634            0      0
##    6126             0       158693      0
##    6134             0       181609      0
##    6180        141450            0      0
##    6228             0            0 142106
##    6264        146123            0      0
##    6278             0       185399      0
##    6362             0            0 202272
##    6380             0            0 129456
##    6386             0       127350      0
##    6414             0            0 166052
##    6418        104830            0      0
```

Example 9 (unknown):
```unknown
# subset to 4 randomly selected FOVs
fov <- sample(unique(spe$image_name), 4)
sub <- spe[, spe$image_name %in% fov]
df <- data.frame(colData(sub), spatialCoords(sub))
# visualize annotations
ggplot(df, aes(cell_x, cell_y, color=cell_category)) + 
    geom_point(size=0.4) + facet_wrap(~image_name, ncol=2) + 
    scale_color_manual(values=unname(pals::okabe(n=5))) +
    guides(col=guide_legend(override.aes=list(size=2))) +
    coord_equal() + theme_classic()
```

Example 10 (r):
```r
# subset to 4 randomly selected FOVs
fov <- sample(unique(spe$image_name), 4)
sub <- spe[, spe$image_name %in% fov]
df <- data.frame(colData(sub), spatialCoords(sub))
# visualize annotations
ggplot(df, aes(cell_x, cell_y, color=cell_category)) + 
    geom_point(size=0.4) + facet_wrap(~image_name, ncol=2) + 
    scale_color_manual(values=unname(pals::okabe(n=5))) +
    guides(col=guide_legend(override.aes=list(size=2))) +
    coord_equal() + theme_classic()
```

Example 11 (r):
```r
# subset to 4 randomly selected FOVs
fov <- sample(unique(spe$image_name), 4)
sub <- spe[, spe$image_name %in% fov]
df <- data.frame(colData(sub), spatialCoords(sub))
# visualize annotations
ggplot(df, aes(cell_x, cell_y, color=cell_category)) + 
    geom_point(size=0.4) + facet_wrap(~image_name, ncol=2) + 
    scale_color_manual(values=unname(pals::okabe(n=5))) +
    guides(col=guide_legend(override.aes=list(size=2))) +
    coord_equal() + theme_classic()
```

Example 12 (unknown):
```unknown
# use 'nImages' randomly samples 
# images for parameter estimation
est <- estimateReconstructionParametersSPE(
    spe, 
    marks="cell_category", 
    imageCol="image_name", 
    markSelect="islet", 
    nImages=10, 
    nCores=4, 
    plotHist=FALSE)
# get parameter estimates for ...
th <- mean(est$thres) # threshold
bw <- mean(est$bndw)  # bandwidth
```

Example 13 (r):
```r
# use 'nImages' randomly samples 
# images for parameter estimation
est <- estimateReconstructionParametersSPE(
    spe, 
    marks="cell_category", 
    imageCol="image_name", 
    markSelect="islet", 
    nImages=10, 
    nCores=4, 
    plotHist=FALSE)
# get parameter estimates for ...
th <- mean(est$thres) # threshold
bw <- mean(est$bndw)  # bandwidth
```

Example 14 (r):
```r
# use 'nImages' randomly samples 
# images for parameter estimation
est <- estimateReconstructionParametersSPE(
    spe, 
    marks="cell_category", 
    imageCol="image_name", 
    markSelect="islet", 
    nImages=10, 
    nCores=4, 
    plotHist=FALSE)
# get parameter estimates for ...
th <- mean(est$thres) # threshold
bw <- mean(est$bndw)  # bandwidth
```

Example 15 (unknown):
```unknown
shapeIntensityImage(
    spe, 
    marks="cell_category", 
    imageCol="image_name", 
    imageId=fov[4], 
    markSelect="islet")
```

Example 16 (r):
```r
shapeIntensityImage(
    spe, 
    marks="cell_category", 
    imageCol="image_name", 
    imageId=fov[4], 
    markSelect="islet")
```

Example 17 (r):
```r
shapeIntensityImage(
    spe, 
    marks="cell_category", 
    imageCol="image_name", 
    imageId=fov[4], 
    markSelect="islet")
```

Example 18 (unknown):
```unknown
bw.diggle()
```

Example 19 (unknown):
```unknown
estimateReconstructionParametersSPE()
```

Example 20 (unknown):
```unknown
allIslets <- reconstructShapeDensitySPE(
    spe, 
    marks="cell_category", 
    imageCol="image_name", 
    markSelect="islet", 
    bndw=bw, 
    thres=th, 
    nCores=4)
```

Example 21 (r):
```r
allIslets <- reconstructShapeDensitySPE(
    spe, 
    marks="cell_category", 
    imageCol="image_name", 
    markSelect="islet", 
    bndw=bw, 
    thres=th, 
    nCores=4)
```

Example 22 (r):
```r
allIslets <- reconstructShapeDensitySPE(
    spe, 
    marks="cell_category", 
    imageCol="image_name", 
    markSelect="islet", 
    bndw=bw, 
    thres=th, 
    nCores=4)
```

Example 23 (unknown):
```unknown
# subset to selected FOVs
subIslets <- allIslets[allIslets$image_name %in% fov, ]
# visualize annotations 
ggplot(df, aes(cell_x, cell_y, color=cell_category)) + 
    geom_point(size=0.4) + facet_wrap(~image_name, ncol=2) + 
    scale_color_manual(values=unname(pals::okabe(n=5))) +
    guides(col=guide_legend(override.aes=list(size=2))) +
    coord_equal() + theme_classic() +
    geom_sf( # geom for structure outlines
        data=subIslets, inherit.aes=FALSE, 
        color="red", fill=NA, linewidth=1)
```

Example 24 (r):
```r
# subset to selected FOVs
subIslets <- allIslets[allIslets$image_name %in% fov, ]
# visualize annotations 
ggplot(df, aes(cell_x, cell_y, color=cell_category)) + 
    geom_point(size=0.4) + facet_wrap(~image_name, ncol=2) + 
    scale_color_manual(values=unname(pals::okabe(n=5))) +
    guides(col=guide_legend(override.aes=list(size=2))) +
    coord_equal() + theme_classic() +
    geom_sf( # geom for structure outlines
        data=subIslets, inherit.aes=FALSE, 
        color="red", fill=NA, linewidth=1)
```

Example 25 (r):
```r
# subset to selected FOVs
subIslets <- allIslets[allIslets$image_name %in% fov, ]
# visualize annotations 
ggplot(df, aes(cell_x, cell_y, color=cell_category)) + 
    geom_point(size=0.4) + facet_wrap(~image_name, ncol=2) + 
    scale_color_manual(values=unname(pals::okabe(n=5))) +
    guides(col=guide_legend(override.aes=list(size=2))) +
    coord_equal() + theme_classic() +
    geom_sf( # geom for structure outlines
        data=subIslets, inherit.aes=FALSE, 
        color="red", fill=NA, linewidth=1)
```

Example 26 (python):
```python
# factor levels for 'patient_stage'
lv <- c("Non-diabetic", "Onset", "Long-duration")
# cell metadata columns to keep
colsKeep <- c(
    "sample_id", "image_name",
    "patient_disease_duration", 
    "patient_id", "patient_stage", 
    "patient_age", "patient_gender",
    "tissue_slide", "tissue_region") 
patientData <- colData(spe) |> 
    as_tibble() |> 
    # keep selected columns
    select(all_of(colsKeep)) |> 
    # refactor patient IDs & stages
    group_by(image_name) |> 
    mutate_at("patient_id", factor) |>
    mutate_at("patient_stage", factor, lv) |>
    # keep only unique combinations
    unique() 
# join with results from reconstruction
allIslets <- left_join(allIslets, patientData, by="image_name")
```

Example 27 (r):
```r
# factor levels for 'patient_stage'
lv <- c("Non-diabetic", "Onset", "Long-duration")
# cell metadata columns to keep
colsKeep <- c(
    "sample_id", "image_name",
    "patient_disease_duration", 
    "patient_id", "patient_stage", 
    "patient_age", "patient_gender",
    "tissue_slide", "tissue_region") 
patientData <- colData(spe) |> 
    as_tibble() |> 
    # keep selected columns
    select(all_of(colsKeep)) |> 
    # refactor patient IDs & stages
    group_by(image_name) |> 
    mutate_at("patient_id", factor) |>
    mutate_at("patient_stage", factor, lv) |>
    # keep only unique combinations
    unique() 
# join with results from reconstruction
allIslets <- left_join(allIslets, patientData, by="image_name")
```

Example 28 (r):
```r
# factor levels for 'patient_stage'
lv <- c("Non-diabetic", "Onset", "Long-duration")
# cell metadata columns to keep
colsKeep <- c(
    "sample_id", "image_name",
    "patient_disease_duration", 
    "patient_id", "patient_stage", 
    "patient_age", "patient_gender",
    "tissue_slide", "tissue_region") 
patientData <- colData(spe) |> 
    as_tibble() |> 
    # keep selected columns
    select(all_of(colsKeep)) |> 
    # refactor patient IDs & stages
    group_by(image_name) |> 
    mutate_at("patient_id", factor) |>
    mutate_at("patient_stage", factor, lv) |>
    # keep only unique combinations
    unique() 
# join with results from reconstruction
allIslets <- left_join(allIslets, patientData, by="image_name")
```

Example 29 (unknown):
```unknown
isletMetrics <- totalShapeMetrics(allIslets)
allIslets <- cbind(allIslets, t(isletMetrics))
```

Example 30 (r):
```r
isletMetrics <- totalShapeMetrics(allIslets)
allIslets <- cbind(allIslets, t(isletMetrics))
```

Example 31 (r):
```r
isletMetrics <- totalShapeMetrics(allIslets)
allIslets <- cbind(allIslets, t(isletMetrics))
```

Example 32 (unknown):
```unknown
pca <- prcomp(t(isletMetrics), scale.=TRUE)
autoplot(pca, 
    x=1, y=2, 
    data=allIslets,
    color="patient_stage", 
    size=2, 
    loadings=TRUE, 
    loadings.colour="steelblue3", 
    loadings.label=TRUE, 
    loadings.label.size=3, 
    loadings.label.repel=TRUE, 
    loadings.label.colour="black") +
    theme_bw() + coord_fixed() + 
    scale_color_manual(values=unname(pals::tol(n=3)))
```

Example 33 (r):
```r
pca <- prcomp(t(isletMetrics), scale.=TRUE)
autoplot(pca, 
    x=1, y=2, 
    data=allIslets,
    color="patient_stage", 
    size=2, 
    loadings=TRUE, 
    loadings.colour="steelblue3", 
    loadings.label=TRUE, 
    loadings.label.size=3, 
    loadings.label.repel=TRUE, 
    loadings.label.colour="black") +
    theme_bw() + coord_fixed() + 
    scale_color_manual(values=unname(pals::tol(n=3)))
```

Example 34 (r):
```r
pca <- prcomp(t(isletMetrics), scale.=TRUE)
autoplot(pca, 
    x=1, y=2, 
    data=allIslets,
    color="patient_stage", 
    size=2, 
    loadings=TRUE, 
    loadings.colour="steelblue3", 
    loadings.label=TRUE, 
    loadings.label.size=3, 
    loadings.label.repel=TRUE, 
    loadings.label.colour="black") +
    theme_bw() + coord_fixed() + 
    scale_color_manual(values=unname(pals::tol(n=3)))
```

Example 35 (unknown):
```unknown
# wrangling
df <- allIslets |> 
    st_drop_geometry() |> 
    select(patient_stage, rownames(isletMetrics)) |> 
    pivot_longer(-patient_stage) |> 
    filter(name %in% c("Area", "Compactness", "Curl"))
# visualization
ggplot(df, aes(patient_stage, value, fill=patient_stage)) + 
    geom_violin() + geom_boxplot(aes(fill=NULL), width=0.3) + 
    scale_fill_manual(values=unname(pals::tol(n=3))) +
    scale_x_discrete(guide=guide_axis(n.dodge=2)) + 
    facet_wrap(~name, scales="free") + 
    guides(fill="none") + theme_bw()
```

Example 36 (r):
```r
# wrangling
df <- allIslets |> 
    st_drop_geometry() |> 
    select(patient_stage, rownames(isletMetrics)) |> 
    pivot_longer(-patient_stage) |> 
    filter(name %in% c("Area", "Compactness", "Curl"))
# visualization
ggplot(df, aes(patient_stage, value, fill=patient_stage)) + 
    geom_violin() + geom_boxplot(aes(fill=NULL), width=0.3) + 
    scale_fill_manual(values=unname(pals::tol(n=3))) +
    scale_x_discrete(guide=guide_axis(n.dodge=2)) + 
    facet_wrap(~name, scales="free") + 
    guides(fill="none") + theme_bw()
```

Example 37 (r):
```r
# wrangling
df <- allIslets |> 
    st_drop_geometry() |> 
    select(patient_stage, rownames(isletMetrics)) |> 
    pivot_longer(-patient_stage) |> 
    filter(name %in% c("Area", "Compactness", "Curl"))
# visualization
ggplot(df, aes(patient_stage, value, fill=patient_stage)) + 
    geom_violin() + geom_boxplot(aes(fill=NULL), width=0.3) + 
    scale_fill_manual(values=unname(pals::tol(n=3))) +
    scale_x_discrete(guide=guide_axis(n.dodge=2)) + 
    facet_wrap(~name, scales="free") + 
    guides(fill="none") + theme_bw()
```

Example 38 (unknown):
```unknown
# wrangling
df <- allIslets |> 
    st_drop_geometry() |> 
    select(patient_stage, patient_id, rownames(isletMetrics)) |> 
    pivot_longer(-c(patient_stage, patient_id)) |> 
    filter(name %in% c("Area"))
# visualization
ggplot(df, aes(patient_id, value^(1/4), fill=patient_stage)) + 
    geom_violin() + geom_boxplot(fill=NA, width=0.3) + 
    scale_fill_manual(values=unname(pals::tol(n=3))) +
    facet_wrap(~patient_stage, scales="free_x") + 
    geom_jitter(size=0.5) + ylab("Area") +
    guides(fill="none") + theme_bw()
```

Example 39 (r):
```r
# wrangling
df <- allIslets |> 
    st_drop_geometry() |> 
    select(patient_stage, patient_id, rownames(isletMetrics)) |> 
    pivot_longer(-c(patient_stage, patient_id)) |> 
    filter(name %in% c("Area"))
# visualization
ggplot(df, aes(patient_id, value^(1/4), fill=patient_stage)) + 
    geom_violin() + geom_boxplot(fill=NA, width=0.3) + 
    scale_fill_manual(values=unname(pals::tol(n=3))) +
    facet_wrap(~patient_stage, scales="free_x") + 
    geom_jitter(size=0.5) + ylab("Area") +
    guides(fill="none") + theme_bw()
```

Example 40 (r):
```r
# wrangling
df <- allIslets |> 
    st_drop_geometry() |> 
    select(patient_stage, patient_id, rownames(isletMetrics)) |> 
    pivot_longer(-c(patient_stage, patient_id)) |> 
    filter(name %in% c("Area"))
# visualization
ggplot(df, aes(patient_id, value^(1/4), fill=patient_stage)) + 
    geom_violin() + geom_boxplot(fill=NA, width=0.3) + 
    scale_fill_manual(values=unname(pals::tol(n=3))) +
    facet_wrap(~patient_stage, scales="free_x") + 
    geom_jitter(size=0.5) + ylab("Area") +
    guides(fill="none") + theme_bw()
```

Example 41 (unknown):
```unknown
f <- Area^(1/4) ~ patient_stage + (1|patient_id) + (1|image_name)
summary(mod <- lmer(formula=f, data=allIslets))
```

Example 42 (r):
```r
f <- Area^(1/4) ~ patient_stage + (1|patient_id) + (1|image_name)
summary(mod <- lmer(formula=f, data=allIslets))
```

Example 43 (r):
```r
f <- Area^(1/4) ~ patient_stage + (1|patient_id) + (1|image_name)
summary(mod <- lmer(formula=f, data=allIslets))
```

Example 44 (unknown):
```unknown
##  Linear mixed model fit by REML. t-tests use Satterthwaite's method [
##  lmerModLmerTest]
##  Formula: f
##     Data: allIslets
##  
##  REML criterion at convergence: 9028
##  
##  Scaled residuals: 
##      Min      1Q  Median      3Q     Max 
##  -2.6027 -0.6199  0.0265  0.6129  3.0764 
##  
##  Random effects:
##   Groups     Name        Variance Std.Dev.
##   image_name (Intercept) 1.4628   1.2095  
##   patient_id (Intercept) 0.5426   0.7366  
##   Residual               7.3230   2.7061  
##  Number of obs: 1806, groups:  image_name, 844; patient_id, 12
##  
##  Fixed effects:
##                             Estimate Std. Error      df t value Pr(>|t|)    
##  (Intercept)                  9.5935     0.3924  8.8391  24.447 2.01e-09 ***
##  patient_stageOnset          -0.5624     0.5557  8.8858  -1.012    0.338    
##  patient_stageLong-duration  -1.5404     0.5563  8.9196  -2.769    0.022 *  
##  ---
##  Signif. codes:  0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
##  
##  Correlation of Fixed Effects:
##              (Intr) ptnt_O
##  ptnt_stgOns -0.706       
##  ptnt_stgLn- -0.705  0.498
```

Example 45 (unknown):
```unknown
##  Linear mixed model fit by REML. t-tests use Satterthwaite's method [
##  lmerModLmerTest]
##  Formula: f
##     Data: allIslets
##  
##  REML criterion at convergence: 9028
##  
##  Scaled residuals: 
##      Min      1Q  Median      3Q     Max 
##  -2.6027 -0.6199  0.0265  0.6129  3.0764 
##  
##  Random effects:
##   Groups     Name        Variance Std.Dev.
##   image_name (Intercept) 1.4628   1.2095  
##   patient_id (Intercept) 0.5426   0.7366  
##   Residual               7.3230   2.7061  
##  Number of obs: 1806, groups:  image_name, 844; patient_id, 12
##  
##  Fixed effects:
##                             Estimate Std. Error      df t value Pr(>|t|)    
##  (Intercept)                  9.5935     0.3924  8.8391  24.447 2.01e-09 ***
##  patient_stageOnset          -0.5624     0.5557  8.8858  -1.012    0.338    
##  patient_stageLong-duration  -1.5404     0.5563  8.9196  -2.769    0.022 *  
##  ---
##  Signif. codes:  0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
##  
##  Correlation of Fixed Effects:
##              (Intr) ptnt_O
##  ptnt_stgOns -0.706       
##  ptnt_stgLn- -0.705  0.498
```

Example 46 (unknown):
```unknown
res <- resid(., scaled=TRUE) ~ fitted(.)
plot(mod, res, 
    pch=12, abline=0, 
    xlab="Fitted values", 
    ylab="Standardised residuals",
    col=allIslets$patient_id)
```

Example 47 (r):
```r
res <- resid(., scaled=TRUE) ~ fitted(.)
plot(mod, res, 
    pch=12, abline=0, 
    xlab="Fitted values", 
    ylab="Standardised residuals",
    col=allIslets$patient_id)
```

Example 48 (r):
```r
res <- resid(., scaled=TRUE) ~ fitted(.)
plot(mod, res, 
    pch=12, abline=0, 
    xlab="Fitted values", 
    ylab="Standardised residuals",
    col=allIslets$patient_id)
```

Example 49 (unknown):
```unknown
res <- resid(., scaled=TRUE) ~ fitted(.) | patient_id
plot(mod, res, 
    pch=12, abline=0, 
    xlab="Fitted values", 
    ylab="Standardised residuals")
```

Example 50 (r):
```r
res <- resid(., scaled=TRUE) ~ fitted(.) | patient_id
plot(mod, res, 
    pch=12, abline=0, 
    xlab="Fitted values", 
    ylab="Standardised residuals")
```

Example 51 (r):
```r
res <- resid(., scaled=TRUE) ~ fitted(.) | patient_id
plot(mod, res, 
    pch=12, abline=0, 
    xlab="Fitted values", 
    ylab="Standardised residuals")
```

Example 52 (unknown):
```unknown
qqnorm(resid(mod), pch=16)
qqline(resid(mod))
```

Example 53 (r):
```r
qqnorm(resid(mod), pch=16)
qqline(resid(mod))
```

Example 54 (r):
```r
qqnorm(resid(mod), pch=16)
qqline(resid(mod))
```

---

## 7 Python interoperability – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/bkg-python-interoperability.html

**Contents:**
- Table of contents
- 7 Python interoperability
- 7.1 Introduction
- 7.2 Dependencies
- 7.3 Conda environment and reticulate
  - 7.3.1 Install Miniconda
  - 7.3.2 Set up Conda environment
  - 7.3.3 SingleCellExperiment
    - 7.3.3.1 Calling Python
    - 7.3.3.2 Continuing in R
    - 7.3.3.3 Back to Python
  - 7.3.4 SpatialExperiment
    - 7.3.4.1 Starting with R
    - 7.3.4.2 Calling Python
- 7.4 basilisk
  - 7.4.1 Configuring Python
  - 7.4.2 SingleCellExperiment
- 7.5 Appendix
  - References

Methods discussed in this book are usually available as either R or Python packages. Ideally, users should be able to leverage the full range of available tools for their analyses. Methods should be selected based on scientific merit (ideally demonstrated by neutral benchmarks), and independent of having been implemented in a given programming language (R or Python) or framework (e.g. Bioconductor or Seurat).

For single-cell and spatial omics data analysis, being able to leverage different ecosystems is especially powerful. On the one hand, Python offers superb infrastructure for image analysis and machine learning-based approaches. On the other hand, the R programming language has been historically dedicated to statistical computing; as a result, many modern R methods for spatial omics data build on a solid foundation of tools for spatial statistics and statistical modeling in general.

Different data structures, although standardized within a given framework, make switching between languages and tools somewhat cumbersome. In the realm of single-cell and spatial omics, all Bioconductor tools are built around SummarizedExperiment-derived classes, while Seurat (Hao et al. 2023), Giotto (Chen et al. 2025), and VoltRon each rely on their own object definitions. In Python, Scanpy (Wolf, Angerer, and Theis 2018) and Squidpy (Palla et al. 2022) use AnnData. Attempts to alleviate the problem are being made – e.g. zellkonverter, anndataR (Deconinck et al. 2025), and functions from Seurat allow for conversion between Python’s AnnData and R/Bioconductor’s SingleCellExperiment or SpatialExperiment.

On a higher level, tools that enable interoperability between programming languages have become available. For example, reticulate provides an R interface to Python, including support to translate between objects from both languages; basilisk facilitates Python environment management within the Bioconductor ecosystem, and can also be interfaced with reticulate; and Quarto can generate dynamic reports from code in different languages.

In this chapter, we demonstrate examples showing how to set up Python environments and interact with anndata objects in R, using either a Conda environment or virtual environment, together with reticulate, basilisk, and/or zellkonverter.

In the first example, we set up a Conda environment and use reticulate to interact with Python anndata objects in R. This is the simplest option, and is the recommended starting point for most users. Note that we are using functions from the reticulate package in the code below.

To set up the Conda environment, we also need to specify which Python installation to use. In order to run this example programmatically to compile this book chapter, we install a new Python installation with Miniconda. However, if you are following this example on a laptop or another system, it is easier to specify an existing Python installation to use. This will help avoid cluttering your system with additional Python installations. This option is noted in the code comments below.

Note: skip this section if you are using an existing Python installation instead.

In order to build this book chapter programmatically, we install a new Python installation with Miniconda, which is a free, lightweight installation of Python, Conda, and a small number of packages, provided by Anaconda. Note that we also need to set some environment variables in R using Sys.setenv() to accept the terms of service prompt programmatically, which can also be skipped if you are installing Miniconda interactively.

Next, we create a Conda environment and install some key dependencies.

If you are using an existing Python installation on your system (instead of installing Miniconda), this can be specified with the argument conda = ... – i.e. specify the path to the conda binary from the existing Python installation to use.

The following dependencies are needed in some of the following chapters, and need to be installed from conda-forge. This can also be skipped if you are only running the examples in this chapter. We install these dependencies here so that we can re-use this Conda environment again in later chapters.

The following dependencies are necessary for the examples in this chapter. These are installed from PyPI.

The following option sets Python code chunks to run via reticulate, allowing this chapter to be compiled programmatically.

After configuring the Python environment, R commands can now be run using reticulate as follows. For more details on the syntax used, see the reticulate documentation.

We can access any of the variables above in R. For basic outputs, this works out of the box:

reticulate also supports a few direct type conversions (e.g. dictionary \(\leftrightarrow\) named list). In the example demonstrated here, we use zellkonverter to convert from AnnData to SingleCellExperiment:

We can also do the reverse, i.e. go from R’s SingleCellExperiment to Python’s AnnData:

Since the SpatialExperiment class extends SingleCellExperiment (see Chapter 3), conversion operations that we discussed above are also applicable to SpatialExperiment. However, to accomplish a full conversion from the AnnData object, we need to manually insert the spatial information using reticulate directly.

For this use case with SpatialExperiment, we will use the dataset from Janesick et al. (2023), which includes Visium measurements on human breast cancer tissue.

We also need to parse the original scaling information (i.e. scale factor) for spots and images available in the standard Visium output. We will use this later during conversion.

We again use the SCE2AnnData function from zellkonverter from the previous example, and convert the SingleCellExperiment-relevant components of the SpatialExperiment object to an AnnData object.

We can now populate the uns and obsm components of the AnnData object with spatial coordinates and images. We start with the coordinates.

Now let’s create the uns component. The list of uns should be composed of as many samples as the images in the SpatialExperiment object. Also, each sample entry in the list should have two elements, one for the image and the other for the scaling information.

Now let’s insert the components to the AnnData object, and write back to an .h5ad file.

Now that we have converted the SpatialExperiment object to AnnData format, we can run Python code using the AnnData object. Here, for example, we visualize the Visium data using the squidpy module.

Read in spe.h5ad and visualize features or gene expression (e.g. ERBB2):

Alternatively, we can use basilisk to install and manage Python environments. This is an alternative to setting up a Conda environment with an existing Python installation or a new installation of Miniconda, as demonstrated above. Using basilisk provides a self-contained environment, which helps avoid problems due to interactions with other environments on your system, and provides a higher level of reproducibility. This is also especially useful for package development by advanced users. However, setup may be more challenging in some cases.

In this example, we use basilisk to create an environment containing a Python installation and all necessary dependencies for this chapter, and then use the resulting environment with reticulate, as above.

Now that we have set up the Python environment using basilisk, we can run R commands using reticulate in the same way as in the previous example. For example, using the same code as above:

To continue the example, please follow the code from the previous section above, starting from Section 7.3.3.

Following are links to several key packages and tools relating to R-Python interoperability, which were mentioned in the sections above:

anndataR (Deconinck et al. 2025): R package and community project to work with AnnData objects in R, including conversion to and from SingleCell/SpatialExperiment and Seurat objects

zellkonverter (Zappia et al. 2020): R package to convert between AnnData and SingleCellExperiment objects, as well as reading from and writing to H5AD

reticulate (Ushey, Allaire, and Tang 2017): R package and framework to call Python and run Python code in R, translate between R and Python objects, and manage virtual and Conda environments

basilisk (Lun 2022): R package to install and manage Python environments in R packages and sessions

**Examples:**

Example 1 (unknown):
```unknown
library(SpatialExperiment)
library(VisiumIO)
library(OSTA.data)
library(jsonlite)
library(reticulate)
library(basilisk)
library(zellkonverter)
```

Example 2 (r):
```r
library(SpatialExperiment)
library(VisiumIO)
library(OSTA.data)
library(jsonlite)
library(reticulate)
library(basilisk)
library(zellkonverter)
```

Example 3 (r):
```r
library(SpatialExperiment)
library(VisiumIO)
library(OSTA.data)
library(jsonlite)
library(reticulate)
library(basilisk)
library(zellkonverter)
```

Example 4 (unknown):
```unknown
Sys.setenv()
```

Example 5 (unknown):
```unknown
# set environment variables to accept terms of service
Sys.setenv(CONDA_PLUGINS_AUTO_ACCEPT_TOS = "yes")
Sys.setenv(CI = "true")

# install Miniconda (or update if already installed)
if (dir.exists(miniconda_path())) {
  miniconda_update()
} else {
  install_miniconda()
}
```

Example 6 (r):
```r
# set environment variables to accept terms of service
Sys.setenv(CONDA_PLUGINS_AUTO_ACCEPT_TOS = "yes")
Sys.setenv(CI = "true")

# install Miniconda (or update if already installed)
if (dir.exists(miniconda_path())) {
  miniconda_update()
} else {
  install_miniconda()
}
```

Example 7 (r):
```r
# set environment variables to accept terms of service
Sys.setenv(CONDA_PLUGINS_AUTO_ACCEPT_TOS = "yes")
Sys.setenv(CI = "true")

# install Miniconda (or update if already installed)
if (dir.exists(miniconda_path())) {
  miniconda_update()
} else {
  install_miniconda()
}
```

Example 8 (unknown):
```unknown
conda = ...
```

Example 9 (unknown):
```unknown
# create conda environment
env <- "py-interop"
conda_create(env, packages = "python=3.11")  # include 'conda = ...' argument to 
                                             # use an existing Python installation
use_condaenv(env, required = TRUE)
```

Example 10 (r):
```r
# create conda environment
env <- "py-interop"
conda_create(env, packages = "python=3.11")  # include 'conda = ...' argument to 
                                             # use an existing Python installation
use_condaenv(env, required = TRUE)
```

Example 11 (r):
```r
# create conda environment
env <- "py-interop"
conda_create(env, packages = "python=3.11")  # include 'conda = ...' argument to 
                                             # use an existing Python installation
use_condaenv(env, required = TRUE)
```

Example 12 (unknown):
```unknown
# list conda environments
conda_list()$name
```

Example 13 (r):
```r
# list conda environments
conda_list()$name
```

Example 14 (r):
```r
# list conda environments
conda_list()$name
```

Example 15 (unknown):
```unknown
##  [1] "base"         "py-interop"   "r-reticulate"
```

Example 16 (unknown):
```unknown
##  [1] "base"         "py-interop"   "r-reticulate"
```

Example 17 (unknown):
```unknown
conda-forge
```

Example 18 (python):
```python
# install dependencies that need to be installed from conda-forge 
# instead of PyPI
conda_install(
  envname = env, 
  packages = c("libcxx", "llvm-openmp", "llvmlite", "numba"), 
  channel = c("conda-forge", "nodefaults")
)
```

Example 19 (r):
```r
# install dependencies that need to be installed from conda-forge 
# instead of PyPI
conda_install(
  envname = env, 
  packages = c("libcxx", "llvm-openmp", "llvmlite", "numba"), 
  channel = c("conda-forge", "nodefaults")
)
```

Example 20 (r):
```r
# install dependencies that need to be installed from conda-forge 
# instead of PyPI
conda_install(
  envname = env, 
  packages = c("libcxx", "llvm-openmp", "llvmlite", "numba"), 
  channel = c("conda-forge", "nodefaults")
)
```

Example 21 (python):
```python
# install Python packages from PyPI
conda_install(
  envname = env, 
  packages = c("Dask==2024.12.1", "zarr==2.18.7", "squidpy==1.6.2"), 
  pip = TRUE
)
```

Example 22 (r):
```r
# install Python packages from PyPI
conda_install(
  envname = env, 
  packages = c("Dask==2024.12.1", "zarr==2.18.7", "squidpy==1.6.2"), 
  pip = TRUE
)
```

Example 23 (r):
```r
# install Python packages from PyPI
conda_install(
  envname = env, 
  packages = c("Dask==2024.12.1", "zarr==2.18.7", "squidpy==1.6.2"), 
  pip = TRUE
)
```

Example 24 (unknown):
```unknown
# set to run {python} code chunks via reticulate
knitr::opts_chunk$set(python.reticulate = TRUE)
```

Example 25 (r):
```r
# set to run {python} code chunks via reticulate
knitr::opts_chunk$set(python.reticulate = TRUE)
```

Example 26 (r):
```r
# set to run {python} code chunks via reticulate
knitr::opts_chunk$set(python.reticulate = TRUE)
```

Example 27 (unknown):
```unknown
anndata <- import("anndata")

example_h5ad <- system.file("extdata", "krumsiek11.h5ad", 
                            package = "zellkonverter")
(ad <- anndata$read_h5ad(example_h5ad))
```

Example 28 (r):
```r
anndata <- import("anndata")

example_h5ad <- system.file("extdata", "krumsiek11.h5ad", 
                            package = "zellkonverter")
(ad <- anndata$read_h5ad(example_h5ad))
```

Example 29 (r):
```r
anndata <- import("anndata")

example_h5ad <- system.file("extdata", "krumsiek11.h5ad", 
                            package = "zellkonverter")
(ad <- anndata$read_h5ad(example_h5ad))
```

Example 30 (unknown):
```unknown
##  AnnData object with n_obs × n_vars = 640 × 11
##      obs: 'cell_type'
##      uns: 'highlights', 'iroot'
```

Example 31 (unknown):
```unknown
##  AnnData object with n_obs × n_vars = 640 × 11
##      obs: 'cell_type'
##      uns: 'highlights', 'iroot'
```

Example 32 (unknown):
```unknown
unique(ad$obs$cell_type)
```

Example 33 (r):
```r
unique(ad$obs$cell_type)
```

Example 34 (r):
```r
unique(ad$obs$cell_type)
```

Example 35 (unknown):
```unknown
##  [1] progenitor Mo         Ery        Mk         Neu       
##  Levels: Ery Mk Mo Neu progenitor
```

Example 36 (unknown):
```unknown
##  [1] progenitor Mo         Ery        Mk         Neu       
##  Levels: Ery Mk Mo Neu progenitor
```

Example 37 (unknown):
```unknown
zellkonverter
```

Example 38 (unknown):
```unknown
SingleCellExperiment
```

Example 39 (unknown):
```unknown
(sce <- AnnData2SCE(ad))
```

Example 40 (r):
```r
(sce <- AnnData2SCE(ad))
```

Example 41 (r):
```r
(sce <- AnnData2SCE(ad))
```

Example 42 (python):
```python
##  For native R and reading and writing of H5AD files, an R <AnnData> object,
##  and conversion to <SingleCellExperiment> or <Seurat> objects, check out the
##  anndataR package:
##  ℹ Install it from Bioconductor with `BiocManager::install("anndataR")`
##  ℹ See more at <https://bioconductor.org/packages/anndataR/>
##  This message is displayed once per session.
```

Example 43 (python):
```python
##  For native R and reading and writing of H5AD files, an R <AnnData> object,
##  and conversion to <SingleCellExperiment> or <Seurat> objects, check out the
##  anndataR package:
##  ℹ Install it from Bioconductor with `BiocManager::install("anndataR")`
##  ℹ See more at <https://bioconductor.org/packages/anndataR/>
##  This message is displayed once per session.
```

Example 44 (python):
```python
##  class: SingleCellExperiment 
##  dim: 11 640 
##  metadata(2): highlights iroot
##  assays(1): X
##  rownames(11): Gata2 Gata1 ... EgrNab Gfi1
##  rowData names(0):
##  colnames(640): 0 1 ... 158-3 159-3
##  colData names(1): cell_type
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
```

Example 45 (python):
```python
##  class: SingleCellExperiment 
##  dim: 11 640 
##  metadata(2): highlights iroot
##  assays(1): X
##  rownames(11): Gata2 Gata1 ... EgrNab Gfi1
##  rowData names(0):
##  colnames(640): 0 1 ... 158-3 159-3
##  colData names(1): cell_type
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(0):
```

Example 46 (unknown):
```unknown
SingleCellExperiment
```

Example 47 (unknown):
```unknown
(ad <- SCE2AnnData(sce, X_name = "X"))
```

Example 48 (r):
```r
(ad <- SCE2AnnData(sce, X_name = "X"))
```

Example 49 (r):
```r
(ad <- SCE2AnnData(sce, X_name = "X"))
```

Example 50 (unknown):
```unknown
##  AnnData object with n_obs × n_vars = 640 × 11
##      obs: 'cell_type'
##      uns: 'X_name', 'highlights', 'iroot'
```

Example 51 (unknown):
```unknown
##  AnnData object with n_obs × n_vars = 640 × 11
##      obs: 'cell_type'
##      uns: 'X_name', 'highlights', 'iroot'
```

Example 52 (unknown):
```unknown
SpatialExperiment
```

Example 53 (unknown):
```unknown
SingleCellExperiment
```

Example 54 (unknown):
```unknown
SpatialExperiment
```

Example 55 (unknown):
```unknown
SpatialExperiment
```

Example 56 (unknown):
```unknown
id <- "Visium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir = td)
obj <- TENxVisium(
  spacerangerOut = file.path(td, "outs"), 
  format = "h5", 
  images = "lowres")
(spe <- VisiumIO::import(obj))
```

Example 57 (r):
```r
id <- "Visium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir = td)
obj <- TENxVisium(
  spacerangerOut = file.path(td, "outs"), 
  format = "h5", 
  images = "lowres")
(spe <- VisiumIO::import(obj))
```

Example 58 (r):
```r
id <- "Visium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir = td)
obj <- TENxVisium(
  spacerangerOut = file.path(td, "outs"), 
  format = "h5", 
  images = "lowres")
(spe <- VisiumIO::import(obj))
```

Example 59 (unknown):
```unknown
scalefactors <- jsonlite::read_json(file.path(td, "outs/spatial/scalefactors_json.json"))
```

Example 60 (r):
```r
scalefactors <- jsonlite::read_json(file.path(td, "outs/spatial/scalefactors_json.json"))
```

Example 61 (r):
```r
scalefactors <- jsonlite::read_json(file.path(td, "outs/spatial/scalefactors_json.json"))
```

Example 62 (unknown):
```unknown
SCE2AnnData
```

Example 63 (unknown):
```unknown
zellkonverter
```

Example 64 (unknown):
```unknown
SingleCellExperiment
```

Example 65 (unknown):
```unknown
SpatialExperiment
```

Example 66 (unknown):
```unknown
(ad <- SCE2AnnData(spe, X_name = "counts"))
```

Example 67 (r):
```r
(ad <- SCE2AnnData(spe, X_name = "counts"))
```

Example 68 (r):
```r
(ad <- SCE2AnnData(spe, X_name = "counts"))
```

Example 69 (unknown):
```unknown
##  AnnData object with n_obs × n_vars = 4992 × 18085
##      obs: 'in_tissue', 'array_row', 'array_col', 'sample_id'
##      var: 'ID', 'Symbol', 'Type'
##      uns: 'X_name', 'resources', 'spatialList'
##      obsm: 'spatial'
```

Example 70 (unknown):
```unknown
##  AnnData object with n_obs × n_vars = 4992 × 18085
##      obs: 'in_tissue', 'array_row', 'array_col', 'sample_id'
##      var: 'ID', 'Symbol', 'Type'
##      uns: 'X_name', 'resources', 'spatialList'
##      obsm: 'spatial'
```

Example 71 (unknown):
```unknown
coords <- spatialCoords(spe)
colnames(coords) <- c("x", "y")
obsm <- list(spatial = coords)
```

Example 72 (r):
```r
coords <- spatialCoords(spe)
colnames(coords) <- c("x", "y")
obsm <- list(spatial = coords)
```

Example 73 (r):
```r
coords <- spatialCoords(spe)
colnames(coords) <- c("x", "y")
obsm <- list(spatial = coords)
```

Example 74 (unknown):
```unknown
SpatialExperiment
```

Example 75 (python):
```python
# get image metadata
imgdata <- imgData(spe)

# get image
img <- imgRaster(spe)
img <- apply(img, c(1, 2), \(x) col2rgb(x))
img <- aperm(img, perm = c(2, 3, 1))
img <- img / 255

# create uns
uns <- list(
  spatial = setNames(list(NULL), imgdata$sample_id)
)
uns[["spatial"]][[imgdata$sample_id]] <- 
  list(images = list(lowres = img), 
       scalefactors = scalefactors)
```

Example 76 (r):
```r
# get image metadata
imgdata <- imgData(spe)

# get image
img <- imgRaster(spe)
img <- apply(img, c(1, 2), \(x) col2rgb(x))
img <- aperm(img, perm = c(2, 3, 1))
img <- img / 255

# create uns
uns <- list(
  spatial = setNames(list(NULL), imgdata$sample_id)
)
uns[["spatial"]][[imgdata$sample_id]] <- 
  list(images = list(lowres = img), 
       scalefactors = scalefactors)
```

Example 77 (r):
```r
# get image metadata
imgdata <- imgData(spe)

# get image
img <- imgRaster(spe)
img <- apply(img, c(1, 2), \(x) col2rgb(x))
img <- aperm(img, perm = c(2, 3, 1))
img <- img / 255

# create uns
uns <- list(
  spatial = setNames(list(NULL), imgdata$sample_id)
)
uns[["spatial"]][[imgdata$sample_id]] <- 
  list(images = list(lowres = img), 
       scalefactors = scalefactors)
```

Example 78 (unknown):
```unknown
ad$obs$library_id <- imgdata$sample_id
ad$obsm <- obsm
ad$uns <- uns
ad$write_h5ad("spe.h5ad")
```

Example 79 (r):
```r
ad$obs$library_id <- imgdata$sample_id
ad$obsm <- obsm
ad$uns <- uns
ad$write_h5ad("spe.h5ad")
```

Example 80 (r):
```r
ad$obs$library_id <- imgdata$sample_id
ad$obsm <- obsm
ad$uns <- uns
ad$write_h5ad("spe.h5ad")
```

Example 81 (unknown):
```unknown
SpatialExperiment
```

Example 82 (python):
```python
import squidpy as sq
import anndata as ad
import matplotlib.pyplot as plt
```

Example 83 (python):
```python
import squidpy as sq
import anndata as ad
import matplotlib.pyplot as plt
```

Example 84 (python):
```python
import squidpy as sq
import anndata as ad
import matplotlib.pyplot as plt
```

Example 85 (python):
```python
adata = ad.read_h5ad("spe.h5ad")
adata.var_names = adata.var['Symbol'].astype(str)
sq.pl.spatial_scatter(adata, 
                      color = ["ERBB2"], 
                      img_res_key = "lowres")
# plt.show() # needed to display plot if running code interactively
```

Example 86 (python):
```python
adata = ad.read_h5ad("spe.h5ad")
adata.var_names = adata.var['Symbol'].astype(str)
sq.pl.spatial_scatter(adata, 
                      color = ["ERBB2"], 
                      img_res_key = "lowres")
# plt.show() # needed to display plot if running code interactively
```

Example 87 (python):
```python
adata = ad.read_h5ad("spe.h5ad")
adata.var_names = adata.var['Symbol'].astype(str)
sq.pl.spatial_scatter(adata, 
                      color = ["ERBB2"], 
                      img_res_key = "lowres")
# plt.show() # needed to display plot if running code interactively
```

Example 88 (unknown):
```unknown
# set up environment using basilisk
env_basilisk <- BasiliskEnvironment(
  envname = "env-basilisk", 
  pkgname = "base", 
  packages = c("python=3.11", "Dask=2024.12.1"), 
  pip = c("zarr==2.18.7", "squidpy==1.6.2")
)

# use virtual environment
use_virtualenv(obtainEnvironmentPath(env_basilisk))
```

Example 89 (r):
```r
# set up environment using basilisk
env_basilisk <- BasiliskEnvironment(
  envname = "env-basilisk", 
  pkgname = "base", 
  packages = c("python=3.11", "Dask=2024.12.1"), 
  pip = c("zarr==2.18.7", "squidpy==1.6.2")
)

# use virtual environment
use_virtualenv(obtainEnvironmentPath(env_basilisk))
```

Example 90 (r):
```r
# set up environment using basilisk
env_basilisk <- BasiliskEnvironment(
  envname = "env-basilisk", 
  pkgname = "base", 
  packages = c("python=3.11", "Dask=2024.12.1"), 
  pip = c("zarr==2.18.7", "squidpy==1.6.2")
)

# use virtual environment
use_virtualenv(obtainEnvironmentPath(env_basilisk))
```

Example 91 (unknown):
```unknown
anndata <- import("anndata")

example_h5ad <- system.file("extdata", "krumsiek11.h5ad", 
                            package = "zellkonverter")
(ad <- anndata$read_h5ad(example_h5ad))
```

Example 92 (r):
```r
anndata <- import("anndata")

example_h5ad <- system.file("extdata", "krumsiek11.h5ad", 
                            package = "zellkonverter")
(ad <- anndata$read_h5ad(example_h5ad))
```

Example 93 (r):
```r
anndata <- import("anndata")

example_h5ad <- system.file("extdata", "krumsiek11.h5ad", 
                            package = "zellkonverter")
(ad <- anndata$read_h5ad(example_h5ad))
```

Example 94 (unknown):
```unknown
SingleCell/SpatialExperiment
```

Example 95 (unknown):
```unknown
SingleCellExperiment
```

---

## 36 Workflow: Xenium + Visium – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/crs-workflow-xenvis.html

**Contents:**
- Table of contents
- 36 Workflow: Xenium + Visium
- 36.1 Preamble
  - 36.1.1 Dependencies
  - 36.1.2 Introduction
- 36.2 Setup
- 36.3 Alignment
- 36.4 Aggregation
- 36.5 Integration
- 36.6 Clustering
- 36.7 Appendix
  - References

In this demo, we will rely on a dataset from Janesick et al. (2023), which includes same-section Visium and Xenium measurements on human breast cancer tissue.

We start out by retrieving these datasets from the OSF repository, and reading them into R as separate SpatialExperiment objects:

We’ll also do some data wrangling to simplify spatial coordinate names, and use gene symbols (rather than ensembl identifiers) as feature names for both data:

To align Xenium and Visium sections, we use the affine transformation matrix provided by 10x Genomics, which was obtained by registration of Xenium onto Visium in Python with the Fiji Java plug-in; see Chapter 34 for details.

Binning single-cell resolution spatial data into spots can be useful for checking correlations between technical replicates of the same technology, identifying artifacts across technologies, and checking cell density (number of cells per spot). In general, it is possible to bin at the transcript-level (sub-cellular) or cell-level.

To aggregate single cell-level data from Xenium at the spot level, we first carry out a fixed-radius neighborhood search using RANN (see Chapter 20) to identify, for every spot, cells whose centroid lies within a \(\sim130\)um distance (Visium spot diameter of 55um, divided by two 2, divided by 0.2115 = Xenium px size in um):

Let’s count and visualize the number of cells that overlap each spot:

Next, we can aggregate single cell-level Xenium data into pseudo-spots. In addition, we propagate the Visium data’s spatial coordinates, excluding spots without any overlapping cells:

Because we’ve aligned the Xenium to the Visium data, we can also propagate the Visium data’s imgData (low resolution H&E staining) to the object containing pseudo-spot Xenium data:

Next, let’s compute some standard quality control metrics on both, the Visium and pseudo-spot Xenium data. Besides dataset-specific metrics, we also specify the subset of genes that are shared between both datasets in order to obtain comparable metrics:

Let’s visually compare the total counts per (pseudo-)spot between Visium and Xenium:

We can also use a scatter plot - where points = (pseudo-)spots - to directly compare total counts between both technologies:

Besides physically aligning both datasets, we can integrate them on a transcriptional level; here, using harmony.

To this end, we first consolidate the Visium and Xenium data into one object:

In order to perform joint spatial clustering of both modalities, we construct array coordinates for Xenium pseudo-spots that are offset from Visium spots:

Next, we run a standard pipeline to perform log-library size normalization (using scater), principal component analysis (PCA), harmony integration, and dimension reduction (UMAP). Notably, the feature selection step that typically precedes PCA is skipped here, as the Xenium experiment includes only a curated selection of \(\sim300\) targets by design.

The spatialCluster() function clusters the spots, and adds the predicted cluster labels to the object. The authors recommend running with at least 10,000 iterations (nrep=1e4); we use fewer iterations in this demo for the sake of runtime. (Note that a random seed must be set (set.seed()) for the results to be reproducible.)

We see high concordance between the two modalities, although the aggregated Xenium data appears to yield slightly higher granularity:

From here on out, both datasets could be analyzed together and/or independently, e.g., in order to identify cluster markers, annotate cell subpopulations etc.

**Examples:**

Example 1 (unknown):
```unknown
library(RANN)
library(scater)
library(scuttle)
library(harmony)
library(ggspavis)
library(VisiumIO)
library(patchwork)
library(OSTA.data)
library(BayesSpace)
library(SpatialExperiment)
library(SpatialExperimentIO)
# set seed for random number generation
# in order to make results reproducible
set.seed(194849)
```

Example 2 (r):
```r
library(RANN)
library(scater)
library(scuttle)
library(harmony)
library(ggspavis)
library(VisiumIO)
library(patchwork)
library(OSTA.data)
library(BayesSpace)
library(SpatialExperiment)
library(SpatialExperimentIO)
# set seed for random number generation
# in order to make results reproducible
set.seed(194849)
```

Example 3 (r):
```r
library(RANN)
library(scater)
library(scuttle)
library(harmony)
library(ggspavis)
library(VisiumIO)
library(patchwork)
library(OSTA.data)
library(BayesSpace)
library(SpatialExperiment)
library(SpatialExperimentIO)
# set seed for random number generation
# in order to make results reproducible
set.seed(194849)
```

Example 4 (unknown):
```unknown
# Visium
id <- "Visium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
obj <- TENxVisium(
    spacerangerOut=file.path(td, "outs"), 
    images="lowres", 
    format="h5")
(vis <- import(obj))
```

Example 5 (r):
```r
# Visium
id <- "Visium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
obj <- TENxVisium(
    spacerangerOut=file.path(td, "outs"), 
    images="lowres", 
    format="h5")
(vis <- import(obj))
```

Example 6 (r):
```r
# Visium
id <- "Visium_HumanBreast_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
obj <- TENxVisium(
    spacerangerOut=file.path(td, "outs"), 
    images="lowres", 
    format="h5")
(vis <- import(obj))
```

Example 7 (python):
```python
##  class: SpatialExperiment 
##  dim: 18085 4992 
##  metadata(2): resources spatialList
##  assays(1): counts
##  rownames(18085): ENSG00000187634 ENSG00000188976 ... ENSG00000198695
##    ENSG00000198727
##  rowData names(3): ID Symbol Type
##  colnames(4992): AACACCTACTATCGAA-1 AACACGTGCATCGCAC-1 ...
##    TGTTGGCCAGACCTAC-1 TGTTGGCCTACACGTG-1
##  colData names(4): in_tissue array_row array_col sample_id
##  reducedDimNames(0):
##  mainExpName: Gene Expression
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 8 (python):
```python
##  class: SpatialExperiment 
##  dim: 18085 4992 
##  metadata(2): resources spatialList
##  assays(1): counts
##  rownames(18085): ENSG00000187634 ENSG00000188976 ... ENSG00000198695
##    ENSG00000198727
##  rowData names(3): ID Symbol Type
##  colnames(4992): AACACCTACTATCGAA-1 AACACGTGCATCGCAC-1 ...
##    TGTTGGCCAGACCTAC-1 TGTTGGCCTACACGTG-1
##  colData names(4): in_tissue array_row array_col sample_id
##  reducedDimNames(0):
##  mainExpName: Gene Expression
##  altExpNames(0):
##  spatialCoords names(2) : pxl_col_in_fullres pxl_row_in_fullres
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 9 (unknown):
```unknown
# Xenium
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
(xen <- readXeniumSXE(td))
```

Example 10 (r):
```r
# Xenium
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
(xen <- readXeniumSXE(td))
```

Example 11 (r):
```r
# Xenium
id <- "Xenium_HumanBreast1_Janesick"
pa <- OSTA.data_load(id)
dir.create(td <- tempfile())
unzip(pa, exdir=td)
(xen <- readXeniumSXE(td))
```

Example 12 (python):
```python
##  class: SpatialExperiment 
##  dim: 313 167780 
##  metadata(4): experiment.xenium transcripts cell_boundaries
##    nucleus_boundaries
##  assays(1): counts
##  rownames(313): ABCC11 ACTA2 ... ZEB2 ZNF562
##  rowData names(3): ID Symbol Type
##  colnames(167780): 1 2 ... 167779 167780
##  colData names(8): cell_id transcript_counts ... nucleus_area
##    sample_id
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(4): NegControlProbe NegControlCodeword antisense BLANK
##  spatialCoords names(2) : x_centroid y_centroid
##  imgData names(0):
```

Example 13 (python):
```python
##  class: SpatialExperiment 
##  dim: 313 167780 
##  metadata(4): experiment.xenium transcripts cell_boundaries
##    nucleus_boundaries
##  assays(1): counts
##  rownames(313): ABCC11 ACTA2 ... ZEB2 ZNF562
##  rowData names(3): ID Symbol Type
##  colnames(167780): 1 2 ... 167779 167780
##  colData names(8): cell_id transcript_counts ... nucleus_area
##    sample_id
##  reducedDimNames(0):
##  mainExpName: NULL
##  altExpNames(4): NegControlProbe NegControlCodeword antisense BLANK
##  spatialCoords names(2) : x_centroid y_centroid
##  imgData names(0):
```

Example 14 (unknown):
```unknown
# also retrieve cell subpopulation labels
df <- read.csv(file.path(td, "annotation.csv"))
xen$anno <- df$Annotation[match(xen$cell_id, df$Barcode)]
```

Example 15 (r):
```r
# also retrieve cell subpopulation labels
df <- read.csv(file.path(td, "annotation.csv"))
xen$anno <- df$Annotation[match(xen$cell_id, df$Barcode)]
```

Example 16 (r):
```r
# also retrieve cell subpopulation labels
df <- read.csv(file.path(td, "annotation.csv"))
xen$anno <- df$Annotation[match(xen$cell_id, df$Barcode)]
```

Example 17 (unknown):
```unknown
# simplify spatial coordinate names
spatialCoordsNames(vis) <- spatialCoordsNames(xen) <- c("x", "y")
# use gene symbols as feature names
rownames(vis) <- make.unique(rowData(vis)$Symbol)
rownames(xen) <- make.unique(rowData(xen)$Symbol)
```

Example 18 (r):
```r
# simplify spatial coordinate names
spatialCoordsNames(vis) <- spatialCoordsNames(xen) <- c("x", "y")
# use gene symbols as feature names
rownames(vis) <- make.unique(rowData(vis)$Symbol)
rownames(xen) <- make.unique(rowData(xen)$Symbol)
```

Example 19 (r):
```r
# simplify spatial coordinate names
spatialCoordsNames(vis) <- spatialCoordsNames(xen) <- c("x", "y")
# use gene symbols as feature names
rownames(vis) <- make.unique(rowData(vis)$Symbol)
rownames(xen) <- make.unique(rowData(xen)$Symbol)
```

Example 20 (unknown):
```unknown
# affine matrix for aligning Xenium onto Visium
mtx <- matrix(nrow=2, byrow=TRUE, c(
    8.82797498e-02, -1.91831377e+00, 1.63476055e+04,
    1.84141210e+00,  5.96797885e-02, 4.12499099e+03),
    dimnames=list(c("x", "y"), c("x", "y", "z")))
```

Example 21 (r):
```r
# affine matrix for aligning Xenium onto Visium
mtx <- matrix(nrow=2, byrow=TRUE, c(
    8.82797498e-02, -1.91831377e+00, 1.63476055e+04,
    1.84141210e+00,  5.96797885e-02, 4.12499099e+03),
    dimnames=list(c("x", "y"), c("x", "y", "z")))
```

Example 22 (r):
```r
# affine matrix for aligning Xenium onto Visium
mtx <- matrix(nrow=2, byrow=TRUE, c(
    8.82797498e-02, -1.91831377e+00, 1.63476055e+04,
    1.84141210e+00,  5.96797885e-02, 4.12499099e+03),
    dimnames=list(c("x", "y"), c("x", "y", "z")))
```

Example 23 (unknown):
```unknown
# stash original coordinates
old <- spatialCoords(xen)
colData(xen)[c(".x", ".y")] <- old
# apply affine transformation
new <- old %*% t(mtx[, -3]) # scale/rotate &
new <- sweep(new, 2, mtx[, 3], `+`) # offset
spatialCoords(xen) <- new
```

Example 24 (r):
```r
# stash original coordinates
old <- spatialCoords(xen)
colData(xen)[c(".x", ".y")] <- old
# apply affine transformation
new <- old %*% t(mtx[, -3]) # scale/rotate &
new <- sweep(new, 2, mtx[, 3], `+`) # offset
spatialCoords(xen) <- new
```

Example 25 (r):
```r
# stash original coordinates
old <- spatialCoords(xen)
colData(xen)[c(".x", ".y")] <- old
# apply affine transformation
new <- old %*% t(mtx[, -3]) # scale/rotate &
new <- sweep(new, 2, mtx[, 3], `+`) # offset
spatialCoords(xen) <- new
```

Example 26 (unknown):
```unknown
df <- data.frame(spatialCoords(vis))
fd <- data.frame(spatialCoords(xen))
ggplot() + coord_equal() + theme_void() +
    geom_point(aes(x, y), df, col="grey", stroke=0, size=1) +
    geom_point(aes(x, y), fd, col="blue", stroke=0, size=0.1)
```

Example 27 (r):
```r
df <- data.frame(spatialCoords(vis))
fd <- data.frame(spatialCoords(xen))
ggplot() + coord_equal() + theme_void() +
    geom_point(aes(x, y), df, col="grey", stroke=0, size=1) +
    geom_point(aes(x, y), fd, col="blue", stroke=0, size=0.1)
```

Example 28 (r):
```r
df <- data.frame(spatialCoords(vis))
fd <- data.frame(spatialCoords(xen))
ggplot() + coord_equal() + theme_void() +
    geom_point(aes(x, y), df, col="grey", stroke=0, size=1) +
    geom_point(aes(x, y), fd, col="blue", stroke=0, size=0.1)
```

Example 29 (unknown):
```unknown
# do a fixed-radius search to get cell 
# centroids that fall on a given spot
nns <- nn2(
    searchtype="radius", radius=55/2/0.2125, k=200,
    data=spatialCoords(xen), query=spatialCoords(vis))
```

Example 30 (r):
```r
# do a fixed-radius search to get cell 
# centroids that fall on a given spot
nns <- nn2(
    searchtype="radius", radius=55/2/0.2125, k=200,
    data=spatialCoords(xen), query=spatialCoords(vis))
```

Example 31 (r):
```r
# do a fixed-radius search to get cell 
# centroids that fall on a given spot
nns <- nn2(
    searchtype="radius", radius=55/2/0.2125, k=200,
    data=spatialCoords(xen), query=spatialCoords(vis))
```

Example 32 (unknown):
```unknown
# get cell indices and number of cells per spot
vis$n_cells <- rowSums((idx <- nns$nn.idx) > 0)
plotCoords(vis, annotate="n_cells")
```

Example 33 (r):
```r
# get cell indices and number of cells per spot
vis$n_cells <- rowSums((idx <- nns$nn.idx) > 0)
plotCoords(vis, annotate="n_cells")
```

Example 34 (r):
```r
# get cell indices and number of cells per spot
vis$n_cells <- rowSums((idx <- nns$nn.idx) > 0)
plotCoords(vis, annotate="n_cells")
```

Example 35 (unknown):
```unknown
# aggregate Xenium data into pseudo-spots
xem <- aggregateAcrossCells(xen[, c(t(idx))], rep.int(seq(ncol(vis)), vis$n_cells))
# propagate Visium data's spatial coordinates, excluding empty pseudo-spots
spatialCoords(xem) <- spatialCoords(vis)[vis$n_cells > 0, ] 
colnames(xem) <- colnames(vis)[vis$n_cells > 0]
xem$in_tissue <- 1
```

Example 36 (r):
```r
# aggregate Xenium data into pseudo-spots
xem <- aggregateAcrossCells(xen[, c(t(idx))], rep.int(seq(ncol(vis)), vis$n_cells))
# propagate Visium data's spatial coordinates, excluding empty pseudo-spots
spatialCoords(xem) <- spatialCoords(vis)[vis$n_cells > 0, ] 
colnames(xem) <- colnames(vis)[vis$n_cells > 0]
xem$in_tissue <- 1
```

Example 37 (r):
```r
# aggregate Xenium data into pseudo-spots
xem <- aggregateAcrossCells(xen[, c(t(idx))], rep.int(seq(ncol(vis)), vis$n_cells))
# propagate Visium data's spatial coordinates, excluding empty pseudo-spots
spatialCoords(xem) <- spatialCoords(vis)[vis$n_cells > 0, ] 
colnames(xem) <- colnames(vis)[vis$n_cells > 0]
xem$in_tissue <- 1
```

Example 38 (unknown):
```unknown
imgData(xem) <- imgData(vis)
```

Example 39 (r):
```r
imgData(xem) <- imgData(vis)
```

Example 40 (r):
```r
imgData(xem) <- imgData(vis)
```

Example 41 (unknown):
```unknown
sub <- list(gs=intersect(rownames(vis), rownames(xen)))
vis <- addPerCellQCMetrics(vis, subsets=sub)
xem <- addPerCellQCMetrics(xem, subsets=sub)
```

Example 42 (r):
```r
sub <- list(gs=intersect(rownames(vis), rownames(xen)))
vis <- addPerCellQCMetrics(vis, subsets=sub)
xem <- addPerCellQCMetrics(xem, subsets=sub)
```

Example 43 (r):
```r
sub <- list(gs=intersect(rownames(vis), rownames(xen)))
vis <- addPerCellQCMetrics(vis, subsets=sub)
xem <- addPerCellQCMetrics(xem, subsets=sub)
```

Example 44 (unknown):
```unknown
plotVisium(vis, 
    annotate="subsets_gs_sum",
    zoom=TRUE, facets=NULL) +
    ggtitle("Visium") +
plotVisium(xem, 
    annotate="subsets_gs_sum",
    zoom=TRUE, facets=NULL) +
    ggtitle("Xenium") +
plot_layout(nrow=1)
```

Example 45 (r):
```r
plotVisium(vis, 
    annotate="subsets_gs_sum",
    zoom=TRUE, facets=NULL) +
    ggtitle("Visium") +
plotVisium(xem, 
    annotate="subsets_gs_sum",
    zoom=TRUE, facets=NULL) +
    ggtitle("Xenium") +
plot_layout(nrow=1)
```

Example 46 (r):
```r
plotVisium(vis, 
    annotate="subsets_gs_sum",
    zoom=TRUE, facets=NULL) +
    ggtitle("Visium") +
plotVisium(xem, 
    annotate="subsets_gs_sum",
    zoom=TRUE, facets=NULL) +
    ggtitle("Xenium") +
plot_layout(nrow=1)
```

Example 47 (unknown):
```unknown
##  Warning in guide(title = annotate, order = 1, override.aes = list(col = NA, : Arguments in `...` must be used.
##  ✖ Problematic argument:
##  • override.aes = list(col = NA, size = 3)
##  ℹ Did you misspell an argument name?
##  Arguments in `...` must be used.
##  ✖ Problematic argument:
##  • override.aes = list(col = NA, size = 3)
##  ℹ Did you misspell an argument name?
```

Example 48 (unknown):
```unknown
##  Warning in guide(title = annotate, order = 1, override.aes = list(col = NA, : Arguments in `...` must be used.
##  ✖ Problematic argument:
##  • override.aes = list(col = NA, size = 3)
##  ℹ Did you misspell an argument name?
##  Arguments in `...` must be used.
##  ✖ Problematic argument:
##  • override.aes = list(col = NA, size = 3)
##  ℹ Did you misspell an argument name?
```

Example 49 (unknown):
```unknown
df <- data.frame(
    n_cells=xem$ncells,
    Xenium=xem$subsets_gs_sum,
    Visium=vis[, colnames(xem)]$subsets_gs_sum)
ggplot(df, aes(Xenium, Visium, col=n_cells)) + 
    scale_color_gradientn(colors=rev(hcl.colors(9, "Mako"))) +
    geom_point(alpha=0.5) + theme_bw() + theme(aspect.ratio=1)
```

Example 50 (r):
```r
df <- data.frame(
    n_cells=xem$ncells,
    Xenium=xem$subsets_gs_sum,
    Visium=vis[, colnames(xem)]$subsets_gs_sum)
ggplot(df, aes(Xenium, Visium, col=n_cells)) + 
    scale_color_gradientn(colors=rev(hcl.colors(9, "Mako"))) +
    geom_point(alpha=0.5) + theme_bw() + theme(aspect.ratio=1)
```

Example 51 (r):
```r
df <- data.frame(
    n_cells=xem$ncells,
    Xenium=xem$subsets_gs_sum,
    Visium=vis[, colnames(xem)]$subsets_gs_sum)
ggplot(df, aes(Xenium, Visium, col=n_cells)) + 
    scale_color_gradientn(colors=rev(hcl.colors(9, "Mako"))) +
    geom_point(alpha=0.5) + theme_bw() + theme(aspect.ratio=1)
```

Example 52 (unknown):
```unknown
# pool datasets together
gs <- intersect(rownames(vis), rownames(xem))
cs <- intersect(colnames(vis), colnames(xem))
cd <- intersect(names(colData(vis)), names(colData(xem)))
lys <- list(Visium=vis, Xenium=xem)
lys <- mapply(spe=lys, sid=names(lys), \(spe, sid) {
    spe <- spe[gs, cs]
    spe$sample_id <- sid
    rowData(spe) <- NULL
    colData(spe) <- colData(spe)[cd]
    assay(spe) <- as(assay(spe), "dgCMatrix")
    return(spe)
}, SIMPLIFY=FALSE)
(obj <- do.call(cbind, lys))
```

Example 53 (r):
```r
# pool datasets together
gs <- intersect(rownames(vis), rownames(xem))
cs <- intersect(colnames(vis), colnames(xem))
cd <- intersect(names(colData(vis)), names(colData(xem)))
lys <- list(Visium=vis, Xenium=xem)
lys <- mapply(spe=lys, sid=names(lys), \(spe, sid) {
    spe <- spe[gs, cs]
    spe$sample_id <- sid
    rowData(spe) <- NULL
    colData(spe) <- colData(spe)[cd]
    assay(spe) <- as(assay(spe), "dgCMatrix")
    return(spe)
}, SIMPLIFY=FALSE)
(obj <- do.call(cbind, lys))
```

Example 54 (r):
```r
# pool datasets together
gs <- intersect(rownames(vis), rownames(xem))
cs <- intersect(colnames(vis), colnames(xem))
cd <- intersect(names(colData(vis)), names(colData(xem)))
lys <- list(Visium=vis, Xenium=xem)
lys <- mapply(spe=lys, sid=names(lys), \(spe, sid) {
    spe <- spe[gs, cs]
    spe$sample_id <- sid
    rowData(spe) <- NULL
    colData(spe) <- colData(spe)[cd]
    assay(spe) <- as(assay(spe), "dgCMatrix")
    return(spe)
}, SIMPLIFY=FALSE)
(obj <- do.call(cbind, lys))
```

Example 55 (python):
```python
##  class: SpatialExperiment 
##  dim: 307 7954 
##  metadata(6): resources spatialList ... cell_boundaries
##    nucleus_boundaries
##  assays(1): counts
##  rownames(307): FBLIM1 C1QA ... IL2RG TCEAL7
##  rowData names(0):
##  colnames(7954): AACACGTGCATCGCAC-1 AACACTTGGCAAGGAA-1 ...
##    TGTTGGATGGACTTCT-1 TGTTGGCCAGACCTAC-1
##  colData names(8): in_tissue sample_id ... subsets_gs_percent total
##  reducedDimNames(0):
##  mainExpName: Gene Expression
##  altExpNames(0):
##  spatialCoords names(2) : x y
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 56 (python):
```python
##  class: SpatialExperiment 
##  dim: 307 7954 
##  metadata(6): resources spatialList ... cell_boundaries
##    nucleus_boundaries
##  assays(1): counts
##  rownames(307): FBLIM1 C1QA ... IL2RG TCEAL7
##  rowData names(0):
##  colnames(7954): AACACGTGCATCGCAC-1 AACACTTGGCAAGGAA-1 ...
##    TGTTGGATGGACTTCT-1 TGTTGGCCAGACCTAC-1
##  colData names(8): in_tissue sample_id ... subsets_gs_percent total
##  reducedDimNames(0):
##  mainExpName: Gene Expression
##  altExpNames(0):
##  spatialCoords names(2) : x y
##  imgData names(4): sample_id image_id data scaleFactor
```

Example 57 (unknown):
```unknown
# offset the spatial location for joint clustering
# of Visium and adjacent pseudo-spot Xenium data
obj$array_row <- c(ar <- vis[, cs]$array_row, 100+ar)
obj$array_col <- c(ac <- vis[, cs]$array_col, 100+ac)
```

Example 58 (r):
```r
# offset the spatial location for joint clustering
# of Visium and adjacent pseudo-spot Xenium data
obj$array_row <- c(ar <- vis[, cs]$array_row, 100+ar)
obj$array_col <- c(ac <- vis[, cs]$array_col, 100+ac)
```

Example 59 (r):
```r
# offset the spatial location for joint clustering
# of Visium and adjacent pseudo-spot Xenium data
obj$array_row <- c(ar <- vis[, cs]$array_row, 100+ar)
obj$array_col <- c(ac <- vis[, cs]$array_col, 100+ac)
```

Example 60 (unknown):
```unknown
# minimal filtering
obj <- obj[, obj$subsets_gs_sum > 0]
# library size normalization 
obj <- logNormCounts(obj)
# principal component analysis
# (w/o additional feature selection)
obj <- runPCA(obj)
# 'harmony' integration
pcs <- RunHarmony(
    data_mat=reducedDim(obj, "PCA"), 
    meta_data=obj$sample_id, 
    verbose=FALSE)
reducedDim(obj, "PCA") <- pcs
# dimensionality reduction
map <- calculateUMAP(t(pcs))
reducedDim(obj, "UMAP") <- map
```

Example 61 (r):
```r
# minimal filtering
obj <- obj[, obj$subsets_gs_sum > 0]
# library size normalization 
obj <- logNormCounts(obj)
# principal component analysis
# (w/o additional feature selection)
obj <- runPCA(obj)
# 'harmony' integration
pcs <- RunHarmony(
    data_mat=reducedDim(obj, "PCA"), 
    meta_data=obj$sample_id, 
    verbose=FALSE)
reducedDim(obj, "PCA") <- pcs
# dimensionality reduction
map <- calculateUMAP(t(pcs))
reducedDim(obj, "UMAP") <- map
```

Example 62 (r):
```r
# minimal filtering
obj <- obj[, obj$subsets_gs_sum > 0]
# library size normalization 
obj <- logNormCounts(obj)
# principal component analysis
# (w/o additional feature selection)
obj <- runPCA(obj)
# 'harmony' integration
pcs <- RunHarmony(
    data_mat=reducedDim(obj, "PCA"), 
    meta_data=obj$sample_id, 
    verbose=FALSE)
reducedDim(obj, "PCA") <- pcs
# dimensionality reduction
map <- calculateUMAP(t(pcs))
reducedDim(obj, "UMAP") <- map
```

Example 63 (unknown):
```unknown
plotUMAP(obj, colour_by="sample_id", point_size=0.1) +
    guides(col=guide_legend(override.aes=list(alpha=1, size=2))) +
    theme_void() + theme(aspect.ratio=1, legend.key.size=unit(0, "pt"))
```

Example 64 (r):
```r
plotUMAP(obj, colour_by="sample_id", point_size=0.1) +
    guides(col=guide_legend(override.aes=list(alpha=1, size=2))) +
    theme_void() + theme(aspect.ratio=1, legend.key.size=unit(0, "pt"))
```

Example 65 (r):
```r
plotUMAP(obj, colour_by="sample_id", point_size=0.1) +
    guides(col=guide_legend(override.aes=list(alpha=1, size=2))) +
    theme_void() + theme(aspect.ratio=1, legend.key.size=unit(0, "pt"))
```

Example 66 (unknown):
```unknown
spatialCluster()
```

Example 67 (unknown):
```unknown
# 'BayesSpace' clustering
res <- spatialCluster(obj, q=10, burn.in=100, nrep=1e3)
table(res$k <- factor(res$spatial.cluster))
```

Example 68 (r):
```r
# 'BayesSpace' clustering
res <- spatialCluster(obj, q=10, burn.in=100, nrep=1e3)
table(res$k <- factor(res$spatial.cluster))
```

Example 69 (r):
```r
# 'BayesSpace' clustering
res <- spatialCluster(obj, q=10, burn.in=100, nrep=1e3)
table(res$k <- factor(res$spatial.cluster))
```

Example 70 (unknown):
```unknown
##  
##     1    2    3    4    5    6    7    8    9   10 
##   889 1921  677 1057  796  389 1017  434  497  276
```

Example 71 (unknown):
```unknown
##  
##     1    2    3    4    5    6    7    8    9   10 
##   889 1921  677 1057  796  389 1017  434  497  276
```

Example 72 (unknown):
```unknown
plotVisium(res, 
    image=FALSE, annotate="k") +
    theme(legend.key.size=unit(0, "pt"))
```

Example 73 (r):
```r
plotVisium(res, 
    image=FALSE, annotate="k") +
    theme(legend.key.size=unit(0, "pt"))
```

Example 74 (r):
```r
plotVisium(res, 
    image=FALSE, annotate="k") +
    theme(legend.key.size=unit(0, "pt"))
```

---

## 29 Spatial statistics – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/ind-spatial-statistics.html

**Contents:**
- Table of contents
- 29 Spatial statistics
- 29.1 Preamble
  - 29.1.1 Introduction
  - 29.1.2 Dependencies
- 29.2 Lattice data analysis
  - 29.2.1 Introduction
  - 29.2.2 The spatial weight matrix
  - 29.2.3 Spatial autocorrelation
    - 29.2.3.1 Univariate measures - Moran’s \(I\)
    - 29.2.3.2 Multivariate measures – Lee’s L
  - 29.2.4 Join count statistics
- 29.3 Point Pattern Analysis
  - 29.3.1 Intensity
  - 29.3.2 Global Analysis
    - 29.3.2.1 Correlation
      - 29.3.2.1.1 Ripley’s \(K\)
    - 29.3.2.2 Spacing
      - 29.3.2.2.1 Nearest-neighbor distance function \(G\)
  - 29.3.3 Local Analysis
    - 29.3.3.1 Local indicators of spatial association
- 29.4 Appendix
  - References

Spatial statistics builds around the first law of geography of Tobler (1970) that states “everything is related to everything else, but near things are more related than distant things”. This dependence of spatial observations has been studied in the field of (geo)spatial statistics. In general, spatial dependence is estimated by comparing the values at one location with the values at another location that is a given distance (‘spatial lag’) away (Dale and Fortin 2014; Baddeley, Rubak, and Turner 2015).

The two technological streams, imaging- and sequencing-based assays, are very different in terms of data modalities:

In the following vignette, the two main exploratory spatial statistics streams, point pattern analysis and lattice data analysis will be introduced.

In this chapter, we will use the human breast cancer Xenium dataset (Janesick et al. 2023), which we loaded above (using the STexampleData package (Righelli et al. 2022)) and converted into a SpatialFeatureExperiment object. The SpatialFeatureExperiment package integrates the SpatialExperiment class with geometric annotations that are represented as Simple Features in the sf packages. We will use the Voyager package (Moses et al. 2023), which provides convenient wrappers around classic geospatial R packages such as spdep (Pebesma and Bivand 2023). For more details, please consult the authors’ comprehensive vignettes.

This part is based on the pasta resource vignette on lattice data analysis (Emons et al. 2025).

Lattice based spatial methods rely on the concept of neighborhood. The neighborhood defines the spatial dependency between locations. Therefore, the first step of lattice based spatial analysis is the construction of a spatial weight matrix. Here we will use a nearest neighbor-based approach.

Different methods for the construction of the weight matrix exist, such as

A detailed overview can be found in the documentation of the spdep package.

As different weight matrices influence downstream results, analysts should justify their choice of the weight matrix. A more detailed overview can be found in Pebesma and Bivand (2023).

Spatial autocorrelation measures similarity between spatial units (e.g., cells) while recognize that the units are not independent due to their spatial context. Spatial autocorrelation metrics can be global (summarizing the entire study area) of view or local (provide statistic for each unit). In addition, there exist methods for univariate and multivariate comparisons of continuous and categorical data (Pebesma and Bivand 2023).

Moran’s \(I\) can be interpreted as the Pearson correlation between the value at a certain location and the average values of its neighbors. The global value is a weighted average of the respective local values (Moran 1950).

We can visualize the three genes with highest Moran’s \(I\).

We can further visualize this using when calculating and plotting local Moran’s \(I\) values (Anselin 1995). The interpretation is analogue to the global counterpart. The higher the value, the more similar the expression among a cell’s neighbors. Negative values indicate local dissimilarity in expression.

During the interpretation of local autocorrelation measures, both the effect size (the value of the statistic) and the significance level should be considered. Because we calculate significance on each spot individually, values should be corrected for multiple testing.

Lee’s \(L\) combines the Pearson correlation coefficient and Moran’s \(I\) (Lee 2001). This unified metric allows to evaluate how two continuous variables are related while accounting for their spatial dependencies. We will calculate the global metric on the 20 most highly (non-spatial) variable features.

We will identify the gene pairs with highest Lee’s \(L\) value and then calculate and visualize the respective local measure.

Join count statistics can be used to quantify the arrangement of categorical marks on lattices. The join count statistic calculates how often a categorical mark appears next to itself or to another category within the pre-defined neighborhood. This values can then be compared against a theoretical or a permutation-based value test of the null hypothesis of random spatial allocation of the marks (Getis 2009).

Here, we will use the this to quantify the tendency of clusters (non-spatial) to co-localize in their relative neighborhood. Note that the output contains z-scores and no p-values such that a user-defined threshold can be applied.

We note that the non-spatial cluster labels are of course most likely found next to each other. Apart from this obvious result, the first top non-self interaction is \(5:3\). Looking at the plot of the spatial distributions of the clusters these are two clusters in the ductal carcinoma regions of the tissue, the inner (blue) and the outer (green) lining.

Point pattern analysis is a subfield of spatial statistics that focuses on the representation of spatial locations of events or objects as points (Baddeley, Rubak, and Turner 2015) (p. 3). There are two main ways how to summarize cells as points (Emons et al. 2025):

The central R package to perform point pattern analysis is called spatstat (Baddeley and Turner 2005). The package spatialFDA creates an interface between SpatialExperiment objects and the spatstat library for easy integration into analysis workflows.

Part of this vignette is based on the pasta overview vignette and another vignette (Emons et al. 2025)

The central object in spatstat is called ppp. This object contains three attributes:

(Baddeley and Turner 2005)

In the following we will work with a Xenium dataset of breast cancer (Janesick et al. 2023). The representation of cells as points is done via cell centroids.

In the plot below, the centroids of the cells are attributed with a discrete cell type mark.

The first property to assess in a point pattern is the intensity. For a window \(W\) and points \(x\), the average intensity \(\bar{\lambda}\) is defined as the number of points \(n(x)\) divided by the area of the window \(|W|\):

\[ \bar{\lambda}=\frac{n(x)}{|W|} \]

The intensity of the points can be uniform in space which is called homogeneous. If the intensity is not uniform in space, it is called inhomogeneous. This distinction has important implications for the choice of the spatial metrics. Most metrics have a correction for inhomogeneous intensity of points (Baddeley, Rubak, and Turner 2015) (p. 157 onwards).

In the plot above we see that the intensity of all points is not uniform. This inhomogeneity of points has to be taken into accounts when interpreting spatial statistics metrics. For example, an indication of clustering in a point pattern can be due solely to an inhomogeneity of points. This is called the confounding between intensity and interaction (Baddeley, Rubak, and Turner 2015) (p. 151 onwards).

Global analyses summarize a statistic across the entire field of view. This means it reflects an average statistic and might not be reflective of local heterogeneities (Emons et al. 2025).

One option in point pattern analysis is to analyse the correlation of marks. Like this, e.g., a clustering or spacing of cells can be determined relative to a completely spatially random (CSR) process.

Complete spatial randomness (CSR) is the null scenario for a point pattern. It is characterized by two key properties:

(Baddeley, Rubak, and Turner 2015) (p. 199 onwards)

Ripley’s \(K\) is a well established function to assess correlation in a point pattern. It can be calculated within a mark or across marks. In essence, Ripley’s \(K\) quantifies the average number of points that fall in a \(r\)-neighborhood of a chosen mark (Ripley 1976; Baddeley, Rubak, and Turner 2015) (p. 132 onwards).

We can plot Ripley’s \(K\) function not corrected for inhomogeneities of the chosen marks. Here, the diagonal is Ripley’s \(K\) function among the three cell types themselves and the off diagonal plots show the cross type combinations.

We note that all cell types, ductal carcinoma in situ 1 (DCIS 1), ductal carcinoma in situ 2 (DCIS 2), and invasive tumor cells show a clear interaction among themselves. DCIS 1 and invasive tumor cells show spacing, meaning there are fewer invasive tumor cells found in DCIS 1 than expect under complete spatial randomness (CSR). However, DCIS 2 and invasive tumor cells show a distribution that is completely spatially random in a \(500 µm\) \(r\)-neighborhood.

A complementary approach to correlation analysis is spacing. There are three main distance types (Baddeley, Rubak, and Turner 2015) (p. 255):

The nearest neighbor function \(G\) quantifies the average nearest-neighbor distance over a radius range \(r\) (Baddeley, Rubak, and Turner 2015) (p. 262).

In terms of spacing, the interpretation is a bit different. Still, the diagonal shows that all cell types are more clustered than expected if the patterns were completely spatially random. Comparing now DCIS 1 and DCIS 2 with invasive tumor cells, we see that both are more spaced than expect at random. However, the spacing is stronger for DCIS 1 and invasive tumor cells. At small radii, DCIS 2 and invasive tumor are distributed close to random.

The analysis with Ripley’s \(K\) and the \(G\) function are not contradictory. \(G\) functions summarize shorter scale interactions than \(K\) functions (Baddeley, Rubak, and Turner 2015) (p. 295).

The metrics shown before are an average over the entire window \(W\). Anselin (1995) proposed an alternative approach which is termed local indicators of spatial association (LISA). Instead of a global average LISA shows the local contributions of each point to the overall metric (Baddeley, Rubak, and Turner 2015) (p. 247). This is a general concept not only for point pattern analysis but for lattice data analysis as well (Anselin 1995, 2019).

The LISA Ripley’s \(K\) are colored by their value at \(r = 700\). We note that the LISA Ripley’s \(K\) gives two populations of curves. Those curves that increase at radii \(r<500 µm\) above the CSR line indicated in gray and the other curves that remain either below the gray CSR line or increase after \(r>500µm\).

If the values at \(r=700\) of the curves are projected back into the physical space, we note that the curves above the gray CSR line are the highly clustered cells in the bottom left. The other curves are the more spaced cells.

**Examples:**

Example 1 (unknown):
```unknown
library(dplyr)
library(scran)
library(spdep)
library(tidyr)
library(ggplot2)
library(Voyager)
library(SFEData)
library(spatstat)
library(openxlsx)
library(spatialFDA)
library(BiocParallel)
library(STexampleData)
library(SpatialExperiment)
library(SpatialFeatureExperiment)
# specify whether/how to 
# perform parallelization
bp <- MulticoreParam(4)
# set seed for random number generation
# in order to make results reproducible
set.seed(77)
```

Example 2 (r):
```r
library(dplyr)
library(scran)
library(spdep)
library(tidyr)
library(ggplot2)
library(Voyager)
library(SFEData)
library(spatstat)
library(openxlsx)
library(spatialFDA)
library(BiocParallel)
library(STexampleData)
library(SpatialExperiment)
library(SpatialFeatureExperiment)
# specify whether/how to 
# perform parallelization
bp <- MulticoreParam(4)
# set seed for random number generation
# in order to make results reproducible
set.seed(77)
```

Example 3 (r):
```r
library(dplyr)
library(scran)
library(spdep)
library(tidyr)
library(ggplot2)
library(Voyager)
library(SFEData)
library(spatstat)
library(openxlsx)
library(spatialFDA)
library(BiocParallel)
library(STexampleData)
library(SpatialExperiment)
library(SpatialFeatureExperiment)
# specify whether/how to 
# perform parallelization
bp <- MulticoreParam(4)
# set seed for random number generation
# in order to make results reproducible
set.seed(77)
```

Example 4 (unknown):
```unknown
# load dataset as SPE & convert to SFE
spe <- Janesick_breastCancer_Xenium_rep1()
sfe <- toSpatialFeatureExperiment(spe)

# load the official 10X annotations 
fnm <- "https://cdn.10xgenomics.com/raw/upload/v1695234604/Xenium%20Preview%20Data/Cell_Barcode_Type_Matrices.xlsx"
labels <- read.xlsx(fnm, sheet=4)
labels$cell_id <- (labels$Barcode)

# add the cell type labels to the spe
cd <- as.data.frame(colData(sfe))
cd <- left_join(cd, 
    as.data.frame(labels), 
    by=join_by("cell_id"))
colData(sfe) <- DataFrame(cd)

# exclude 0-count cells &
# cells without annotation
sfe <- sfe[, colSums(counts(sfe)) > 0]
sfe <- sfe[, !is.na(sfe$Cluster)]

# log-library size normalization
sfe <- logNormCounts(sfe)

# basic theme for spatial plots
xy <- spatialCoords(sfe)
theme_xy <- list(
    coord_equal(expand=FALSE), 
    theme_void(), theme(
        plot.margin=margin(l=5),
        legend.key=element_blank(),
        panel.background=element_rect(fill="black")))
```

Example 5 (r):
```r
# load dataset as SPE & convert to SFE
spe <- Janesick_breastCancer_Xenium_rep1()
sfe <- toSpatialFeatureExperiment(spe)

# load the official 10X annotations 
fnm <- "https://cdn.10xgenomics.com/raw/upload/v1695234604/Xenium%20Preview%20Data/Cell_Barcode_Type_Matrices.xlsx"
labels <- read.xlsx(fnm, sheet=4)
labels$cell_id <- (labels$Barcode)

# add the cell type labels to the spe
cd <- as.data.frame(colData(sfe))
cd <- left_join(cd, 
    as.data.frame(labels), 
    by=join_by("cell_id"))
colData(sfe) <- DataFrame(cd)

# exclude 0-count cells &
# cells without annotation
sfe <- sfe[, colSums(counts(sfe)) > 0]
sfe <- sfe[, !is.na(sfe$Cluster)]

# log-library size normalization
sfe <- logNormCounts(sfe)

# basic theme for spatial plots
xy <- spatialCoords(sfe)
theme_xy <- list(
    coord_equal(expand=FALSE), 
    theme_void(), theme(
        plot.margin=margin(l=5),
        legend.key=element_blank(),
        panel.background=element_rect(fill="black")))
```

Example 6 (r):
```r
# load dataset as SPE & convert to SFE
spe <- Janesick_breastCancer_Xenium_rep1()
sfe <- toSpatialFeatureExperiment(spe)

# load the official 10X annotations 
fnm <- "https://cdn.10xgenomics.com/raw/upload/v1695234604/Xenium%20Preview%20Data/Cell_Barcode_Type_Matrices.xlsx"
labels <- read.xlsx(fnm, sheet=4)
labels$cell_id <- (labels$Barcode)

# add the cell type labels to the spe
cd <- as.data.frame(colData(sfe))
cd <- left_join(cd, 
    as.data.frame(labels), 
    by=join_by("cell_id"))
colData(sfe) <- DataFrame(cd)

# exclude 0-count cells &
# cells without annotation
sfe <- sfe[, colSums(counts(sfe)) > 0]
sfe <- sfe[, !is.na(sfe$Cluster)]

# log-library size normalization
sfe <- logNormCounts(sfe)

# basic theme for spatial plots
xy <- spatialCoords(sfe)
theme_xy <- list(
    coord_equal(expand=FALSE), 
    theme_void(), theme(
        plot.margin=margin(l=5),
        legend.key=element_blank(),
        panel.background=element_rect(fill="black")))
```

Example 7 (unknown):
```unknown
SpatialFeatureExperiment
```

Example 8 (unknown):
```unknown
# construct (K=6)NN-graph using cell centroids
knn6 <- findSpatialNeighbors(sfe, type="centroids", method="knearneigh", k=6)
colGraph(sfe, "knn6") <- knn6
# visualize across tissue section
plotColGraph(sfe, 
    colGraphName="knn6", 
    colGeometryName="centroids", 
    segment_size=0.1,
    geometry_size=0.1) + 
    theme_void()
```

Example 9 (r):
```r
# construct (K=6)NN-graph using cell centroids
knn6 <- findSpatialNeighbors(sfe, type="centroids", method="knearneigh", k=6)
colGraph(sfe, "knn6") <- knn6
# visualize across tissue section
plotColGraph(sfe, 
    colGraphName="knn6", 
    colGeometryName="centroids", 
    segment_size=0.1,
    geometry_size=0.1) + 
    theme_void()
```

Example 10 (r):
```r
# construct (K=6)NN-graph using cell centroids
knn6 <- findSpatialNeighbors(sfe, type="centroids", method="knearneigh", k=6)
colGraph(sfe, "knn6") <- knn6
# visualize across tissue section
plotColGraph(sfe, 
    colGraphName="knn6", 
    colGeometryName="centroids", 
    segment_size=0.1,
    geometry_size=0.1) + 
    theme_void()
```

Example 11 (unknown):
```unknown
# get gene probes & compute Moran's I for them
idx <- rowData(sfe)$Type == "Gene Expression"
length(geneProbes <- rowData(sfe)[idx, "Symbol"])
```

Example 12 (r):
```r
# get gene probes & compute Moran's I for them
idx <- rowData(sfe)$Type == "Gene Expression"
length(geneProbes <- rowData(sfe)[idx, "Symbol"])
```

Example 13 (r):
```r
# get gene probes & compute Moran's I for them
idx <- rowData(sfe)$Type == "Gene Expression"
length(geneProbes <- rowData(sfe)[idx, "Symbol"])
```

Example 14 (unknown):
```unknown
##  [1] 313
```

Example 15 (unknown):
```unknown
##  [1] 313
```

Example 16 (unknown):
```unknown
sfe <- runUnivariate(sfe, 
    type="moran", 
    features=geneProbes, 
    colGraphName="knn6", 
    BPPARAM=bp)
```

Example 17 (r):
```r
sfe <- runUnivariate(sfe, 
    type="moran", 
    features=geneProbes, 
    colGraphName="knn6", 
    BPPARAM=bp)
```

Example 18 (r):
```r
sfe <- runUnivariate(sfe, 
    type="moran", 
    features=geneProbes, 
    colGraphName="knn6", 
    BPPARAM=bp)
```

Example 19 (unknown):
```unknown
I <- rowData(sfe)$moran_sample01
o <- order(I, decreasing=TRUE)
topGenes <- rownames(sfe)[head(o, 3)]
plotSpatialFeature(sfe, topGenes, ncol=3)
```

Example 20 (r):
```r
I <- rowData(sfe)$moran_sample01
o <- order(I, decreasing=TRUE)
topGenes <- rownames(sfe)[head(o, 3)]
plotSpatialFeature(sfe, topGenes, ncol=3)
```

Example 21 (r):
```r
I <- rowData(sfe)$moran_sample01
o <- order(I, decreasing=TRUE)
topGenes <- rownames(sfe)[head(o, 3)]
plotSpatialFeature(sfe, topGenes, ncol=3)
```

Example 22 (unknown):
```unknown
sfe <- runUnivariate(sfe, 
    type="localmoran", 
    features=topGenes, 
    colGraphName="knn6", 
    BPPARAM=bp)
plotLocalResult(sfe,
    name="localmoran",
    features=topGenes,
    colGeometryName="centroids",
    divergent=TRUE,
    diverge_center=0,
    ncol=3)
```

Example 23 (r):
```r
sfe <- runUnivariate(sfe, 
    type="localmoran", 
    features=topGenes, 
    colGraphName="knn6", 
    BPPARAM=bp)
plotLocalResult(sfe,
    name="localmoran",
    features=topGenes,
    colGeometryName="centroids",
    divergent=TRUE,
    diverge_center=0,
    ncol=3)
```

Example 24 (r):
```r
sfe <- runUnivariate(sfe, 
    type="localmoran", 
    features=topGenes, 
    colGraphName="knn6", 
    BPPARAM=bp)
plotLocalResult(sfe,
    name="localmoran",
    features=topGenes,
    colGeometryName="centroids",
    divergent=TRUE,
    diverge_center=0,
    ncol=3)
```

Example 25 (unknown):
```unknown
plotLocalResult(sfe,
    name="localmoran",
    features=topGenes,
    attribute="-log10p_adj",
    colGeometryName="centroids",
    divergent=TRUE,
    diverge_center=0,
    ncol=3)
```

Example 26 (r):
```r
plotLocalResult(sfe,
    name="localmoran",
    features=topGenes,
    attribute="-log10p_adj",
    colGeometryName="centroids",
    divergent=TRUE,
    diverge_center=0,
    ncol=3)
```

Example 27 (r):
```r
plotLocalResult(sfe,
    name="localmoran",
    features=topGenes,
    attribute="-log10p_adj",
    colGeometryName="centroids",
    divergent=TRUE,
    diverge_center=0,
    ncol=3)
```

Example 28 (unknown):
```unknown
res <- calculateBivariate(sfe, type="lee", feature1=geneProbes, colGraphName="knn6")
```

Example 29 (r):
```r
res <- calculateBivariate(sfe, type="lee", feature1=geneProbes, colGraphName="knn6")
```

Example 30 (r):
```r
res <- calculateBivariate(sfe, type="lee", feature1=geneProbes, colGraphName="knn6")
```

Example 31 (unknown):
```unknown
# select the 20 highest values in the res matrix
val <- tail(sort(res), 20)[1]
genePairs <- which(res >= val, arr.ind=TRUE)
# keep only pairs containing different genes
genePairs <- genePairs[genePairs[,1] != genePairs[,2], ]
data.frame(
    val=res[genePairs],
    i=rownames(res)[genePairs[,1]], 
    j=colnames(res)[genePairs[,2]])
```

Example 32 (r):
```r
# select the 20 highest values in the res matrix
val <- tail(sort(res), 20)[1]
genePairs <- which(res >= val, arr.ind=TRUE)
# keep only pairs containing different genes
genePairs <- genePairs[genePairs[,1] != genePairs[,2], ]
data.frame(
    val=res[genePairs],
    i=rownames(res)[genePairs[,1]], 
    j=colnames(res)[genePairs[,2]])
```

Example 33 (r):
```r
# select the 20 highest values in the res matrix
val <- tail(sort(res), 20)[1]
genePairs <- which(res >= val, arr.ind=TRUE)
# keep only pairs containing different genes
genePairs <- genePairs[genePairs[,1] != genePairs[,2], ]
data.frame(
    val=res[genePairs],
    i=rownames(res)[genePairs[,1]], 
    j=colnames(res)[genePairs[,2]])
```

Example 34 (unknown):
```unknown
##          val     i     j
##  1 0.6436054 FOXA1 EPCAM
##  2 0.6669321  KRT7 EPCAM
##  3 0.6436054 EPCAM FOXA1
##  4 0.6308081  KRT7 FOXA1
##  5 0.6669321 EPCAM  KRT7
##  6 0.6308081 FOXA1  KRT7
##  7 0.6416129  KRT8  KRT7
##  8 0.6416129  KRT7  KRT8
```

Example 35 (unknown):
```unknown
##          val     i     j
##  1 0.6436054 FOXA1 EPCAM
##  2 0.6669321  KRT7 EPCAM
##  3 0.6436054 EPCAM FOXA1
##  4 0.6308081  KRT7 FOXA1
##  5 0.6669321 EPCAM  KRT7
##  6 0.6308081 FOXA1  KRT7
##  7 0.6416129  KRT8  KRT7
##  8 0.6416129  KRT7  KRT8
```

Example 36 (unknown):
```unknown
sfe <- runBivariate(
    sfe,
    type="locallee",
    colGraphName= "knn6",
    feature1=c("EPCAM", "KRT7"))
plotLocalResult(
    sfe,
    name="locallee",
    features="KRT7__EPCAM",
    colGeometryName="centroids",
    divergent=TRUE, diverge_center=0)
```

Example 37 (r):
```r
sfe <- runBivariate(
    sfe,
    type="locallee",
    colGraphName= "knn6",
    feature1=c("EPCAM", "KRT7"))
plotLocalResult(
    sfe,
    name="locallee",
    features="KRT7__EPCAM",
    colGeometryName="centroids",
    divergent=TRUE, diverge_center=0)
```

Example 38 (r):
```r
sfe <- runBivariate(
    sfe,
    type="locallee",
    colGraphName= "knn6",
    feature1=c("EPCAM", "KRT7"))
plotLocalResult(
    sfe,
    name="locallee",
    features="KRT7__EPCAM",
    colGeometryName="centroids",
    divergent=TRUE, diverge_center=0)
```

Example 39 (python):
```python
# code adapted from 
# https://robinsonlabuzh.github.io/
# pasta/04-imaging-multivar-latSOD.html

# dependencies
library(BiocNeighbors)
library(BiocSingular)
library(bluster)
library(scater)

# log-library size normalization
sfe <- logNormCounts(sfe)

# set seed for random number generation
# in order to make results reproducible
set.seed(123)

# run PCA on the sample
sfe <- runPCA(sfe, exprs_values="logcounts", ncomponents=50)

# cluster based on first 10 PC's 
# using Leiden community detection
pcs <- reducedDim(sfe, "PCA")[, 1:10]
params <- KNNGraphParam(
    k=20,
    cluster.fun="leiden",
    cluster.args=list(
        resolution=0.3,
        objective_function="modularity"))
colData(sfe)$cluster <- clusterRows(pcs, BLUSPARAM=params)

# visualize cluster assignments
plotSpatialFeature(sfe, 
    features="cluster", colGeometryName="centroids") +
    guides(col=guide_legend(override.aes=list(size=2)))
```

Example 40 (r):
```r
# code adapted from 
# https://robinsonlabuzh.github.io/
# pasta/04-imaging-multivar-latSOD.html

# dependencies
library(BiocNeighbors)
library(BiocSingular)
library(bluster)
library(scater)

# log-library size normalization
sfe <- logNormCounts(sfe)

# set seed for random number generation
# in order to make results reproducible
set.seed(123)

# run PCA on the sample
sfe <- runPCA(sfe, exprs_values="logcounts", ncomponents=50)

# cluster based on first 10 PC's 
# using Leiden community detection
pcs <- reducedDim(sfe, "PCA")[, 1:10]
params <- KNNGraphParam(
    k=20,
    cluster.fun="leiden",
    cluster.args=list(
        resolution=0.3,
        objective_function="modularity"))
colData(sfe)$cluster <- clusterRows(pcs, BLUSPARAM=params)

# visualize cluster assignments
plotSpatialFeature(sfe, 
    features="cluster", colGeometryName="centroids") +
    guides(col=guide_legend(override.aes=list(size=2)))
```

Example 41 (r):
```r
# code adapted from 
# https://robinsonlabuzh.github.io/
# pasta/04-imaging-multivar-latSOD.html

# dependencies
library(BiocNeighbors)
library(BiocSingular)
library(bluster)
library(scater)

# log-library size normalization
sfe <- logNormCounts(sfe)

# set seed for random number generation
# in order to make results reproducible
set.seed(123)

# run PCA on the sample
sfe <- runPCA(sfe, exprs_values="logcounts", ncomponents=50)

# cluster based on first 10 PC's 
# using Leiden community detection
pcs <- reducedDim(sfe, "PCA")[, 1:10]
params <- KNNGraphParam(
    k=20,
    cluster.fun="leiden",
    cluster.args=list(
        resolution=0.3,
        objective_function="modularity"))
colData(sfe)$cluster <- clusterRows(pcs, BLUSPARAM=params)

# visualize cluster assignments
plotSpatialFeature(sfe, 
    features="cluster", colGeometryName="centroids") +
    guides(col=guide_legend(override.aes=list(size=2)))
```

Example 42 (unknown):
```unknown
resJc <- joincount.multi(as.factor(sfe$cluster), colGraph(sfe, "knn6"))
resJc <- resJc[order(resJc[, "z-value"], decreasing=TRUE), ]
head(resJc, 20)
```

Example 43 (r):
```r
resJc <- joincount.multi(as.factor(sfe$cluster), colGraph(sfe, "knn6"))
resJc <- resJc[order(resJc[, "z-value"], decreasing=TRUE), ]
head(resJc, 20)
```

Example 44 (r):
```r
resJc <- joincount.multi(as.factor(sfe$cluster), colGraph(sfe, "knn6"))
resJc <- resJc[order(resJc[, "z-value"], decreasing=TRUE), ]
head(resJc, 20)
```

Example 45 (unknown):
```unknown
##       Joincount   Expected  Variance    z-value
##  4:4 14910.0833 3836.16091 383.08992 565.784589
##  3:3 10405.4167 2077.05255 235.08187 543.187966
##  1:1  1985.0000  112.32999  16.22122 464.964203
##  5:5  2250.0833  260.53248  36.26822 330.363413
##  8:8  9711.9167 3652.23050 369.06495 315.426904
##  6:6  2567.8333  468.89491  62.89311 264.666011
##  7:7  4466.4167 1480.49383 176.49437 224.756962
##  9:9   391.8333   61.85256   9.09270 109.431461
##  5:3  2839.5833 1471.35090 186.35733 100.227440
##  2:2  1480.5833  661.75293  86.31994  88.132969
##  8:2  4698.1667 3109.40924 364.44710  83.222420
##  7:2  2962.8333 1979.72857 249.88363  62.191481
##  9:8  1546.4167  950.69679 116.58886  55.171345
##  9:7  1058.5000  605.29878  80.41584  50.538260
##  9:2   689.5833  404.68703  56.16565  38.014689
##  7:6  1888.9167 1666.47278 212.86306  15.246506
##  6:2  1236.5833 1114.16038 148.32507  10.052071
##  8:7  4509.8333 4650.80788 527.08776  -6.140436
##  9:6   283.0833  340.65272  47.92377  -8.316030
##  8:6  2441.5000 2617.40217 310.01770  -9.990287
```

Example 46 (unknown):
```unknown
##       Joincount   Expected  Variance    z-value
##  4:4 14910.0833 3836.16091 383.08992 565.784589
##  3:3 10405.4167 2077.05255 235.08187 543.187966
##  1:1  1985.0000  112.32999  16.22122 464.964203
##  5:5  2250.0833  260.53248  36.26822 330.363413
##  8:8  9711.9167 3652.23050 369.06495 315.426904
##  6:6  2567.8333  468.89491  62.89311 264.666011
##  7:7  4466.4167 1480.49383 176.49437 224.756962
##  9:9   391.8333   61.85256   9.09270 109.431461
##  5:3  2839.5833 1471.35090 186.35733 100.227440
##  2:2  1480.5833  661.75293  86.31994  88.132969
##  8:2  4698.1667 3109.40924 364.44710  83.222420
##  7:2  2962.8333 1979.72857 249.88363  62.191481
##  9:8  1546.4167  950.69679 116.58886  55.171345
##  9:7  1058.5000  605.29878  80.41584  50.538260
##  9:2   689.5833  404.68703  56.16565  38.014689
##  7:6  1888.9167 1666.47278 212.86306  15.246506
##  6:2  1236.5833 1114.16038 148.32507  10.052071
##  8:7  4509.8333 4650.80788 527.08776  -6.140436
##  9:6   283.0833  340.65272  47.92377  -8.316030
##  8:6  2441.5000 2617.40217 310.01770  -9.990287
```

Example 47 (unknown):
```unknown
SpatialExperiment
```

Example 48 (unknown):
```unknown
df <- data.frame(xy, colData(sfe))
ggplot(df, aes(x_centroid, y_centroid, col=Cluster)) +
    guides(col=guide_legend(override.aes=list(size=2))) +
    theme_xy + theme(legend.key.size=ggplot2::unit(0, "pt")) +
    geom_point(shape=16, size=0.1)
```

Example 49 (r):
```r
df <- data.frame(xy, colData(sfe))
ggplot(df, aes(x_centroid, y_centroid, col=Cluster)) +
    guides(col=guide_legend(override.aes=list(size=2))) +
    theme_xy + theme(legend.key.size=ggplot2::unit(0, "pt")) +
    geom_point(shape=16, size=0.1)
```

Example 50 (r):
```r
df <- data.frame(xy, colData(sfe))
ggplot(df, aes(x_centroid, y_centroid, col=Cluster)) +
    guides(col=guide_legend(override.aes=list(size=2))) +
    theme_xy + theme(legend.key.size=ggplot2::unit(0, "pt")) +
    geom_point(shape=16, size=0.1)
```

Example 51 (unknown):
```unknown
df <- .speToDf(sfe)
pp <- .dfToppp(df, marks="Cluster")
plot(density(x=pp, sigma=bw.diggle))
```

Example 52 (r):
```r
df <- .speToDf(sfe)
pp <- .dfToppp(df, marks="Cluster")
plot(density(x=pp, sigma=bw.diggle))
```

Example 53 (r):
```r
df <- .speToDf(sfe)
pp <- .dfToppp(df, marks="Cluster")
plot(density(x=pp, sigma=bw.diggle))
```

Example 54 (unknown):
```unknown
resCross <- calcCrossMetricPerFov(
    sfe,
    selection=c("DCIS_1", "DCIS_2", "Invasive_Tumor"),
    subsetby="sample_id",
    fun="Kcross",
    marks="Cluster",
    rSeq=seq(0, 500, l=100),
    by="sample_id")
```

Example 55 (r):
```r
resCross <- calcCrossMetricPerFov(
    sfe,
    selection=c("DCIS_1", "DCIS_2", "Invasive_Tumor"),
    subsetby="sample_id",
    fun="Kcross",
    marks="Cluster",
    rSeq=seq(0, 500, l=100),
    by="sample_id")
```

Example 56 (r):
```r
resCross <- calcCrossMetricPerFov(
    sfe,
    selection=c("DCIS_1", "DCIS_2", "Invasive_Tumor"),
    subsetby="sample_id",
    fun="Kcross",
    marks="Cluster",
    rSeq=seq(0, 500, l=100),
    by="sample_id")
```

Example 57 (unknown):
```unknown
plotCrossMetricPerFov(
    metricDf=resCross, 
    theo=TRUE,
    correction="border", 
    x="r", 
    imageId="sample_id")
```

Example 58 (r):
```r
plotCrossMetricPerFov(
    metricDf=resCross, 
    theo=TRUE,
    correction="border", 
    x="r", 
    imageId="sample_id")
```

Example 59 (r):
```r
plotCrossMetricPerFov(
    metricDf=resCross, 
    theo=TRUE,
    correction="border", 
    x="r", 
    imageId="sample_id")
```

Example 60 (unknown):
```unknown
resCross <- calcCrossMetricPerFov(
    sfe,
    selection=c("DCIS_1", "DCIS_2", "Invasive_Tumor"),
    subsetby="sample_id",
    fun="Gcross",
    marks="Cluster",
    rSeq=seq(0, 100, l=100),
    by="sample_id")
plotCrossMetricPerFov(
    resCross,
    theo=TRUE,
    correction="km",
    x="r",
    imageId="sample_id")[[1]]
```

Example 61 (r):
```r
resCross <- calcCrossMetricPerFov(
    sfe,
    selection=c("DCIS_1", "DCIS_2", "Invasive_Tumor"),
    subsetby="sample_id",
    fun="Gcross",
    marks="Cluster",
    rSeq=seq(0, 100, l=100),
    by="sample_id")
plotCrossMetricPerFov(
    resCross,
    theo=TRUE,
    correction="km",
    x="r",
    imageId="sample_id")[[1]]
```

Example 62 (r):
```r
resCross <- calcCrossMetricPerFov(
    sfe,
    selection=c("DCIS_1", "DCIS_2", "Invasive_Tumor"),
    subsetby="sample_id",
    fun="Gcross",
    marks="Cluster",
    rSeq=seq(0, 100, l=100),
    by="sample_id")
plotCrossMetricPerFov(
    resCross,
    theo=TRUE,
    correction="km",
    x="r",
    imageId="sample_id")[[1]]
```

Example 63 (unknown):
```unknown
# subset to only Invasive tumor cells 
ppSub <- subset(pp, marks %in% "Invasive_Tumor")
# restrict to a smaller window for computational reasons
Window(ppSub) <- owin(c(3500, 7524.087), c(1200, 5475.691))
# plot the point pattern
plot(ppSub)
```

Example 64 (r):
```r
# subset to only Invasive tumor cells 
ppSub <- subset(pp, marks %in% "Invasive_Tumor")
# restrict to a smaller window for computational reasons
Window(ppSub) <- owin(c(3500, 7524.087), c(1200, 5475.691))
# plot the point pattern
plot(ppSub)
```

Example 65 (r):
```r
# subset to only Invasive tumor cells 
ppSub <- subset(pp, marks %in% "Invasive_Tumor")
# restrict to a smaller window for computational reasons
Window(ppSub) <- owin(c(3500, 7524.087), c(1200, 5475.691))
# plot the point pattern
plot(ppSub)
```

Example 66 (python):
```python
# calculate LISA K curves
resLocal <- localK(ppSub, verbose=FALSE) 

# code adapted from 
# https://robinsonlabuzh.github.io/
# pasta/01-imaging-univar-ppSOD.html
df <- resLocal |>
    as.data.frame() |>
    pivot_longer(
        iso0001:iso1327, 
        names_to="curve") 

sel <- df |>
    filter(r > 700.5630 & r < 702.4388) |>
    mutate(sel=value) |> 
    select(curve, sel)

df <- left_join(df, sel)

thm <- list(
    theme_light(),
    theme(legend.position="none"),
    scale_color_viridis_c())

p <- ggplot(df, aes(r, value, group=curve, col=sel)) +
    geom_line() +
    geom_line(aes(y=theo), linetype=2, col="darkgray") +
    geom_vline(xintercept=700) +
    thm

df <- data.frame(
    x=ppSub$x, y=ppSub$y, 
    sel=unique(sel)$sel)

q <- ggplot(df, aes(x, y, col=sel)) +
    coord_equal(expand=FALSE) +
    geom_point(size=1) + 
    thm
 
p | q
```

Example 67 (r):
```r
# calculate LISA K curves
resLocal <- localK(ppSub, verbose=FALSE) 

# code adapted from 
# https://robinsonlabuzh.github.io/
# pasta/01-imaging-univar-ppSOD.html
df <- resLocal |>
    as.data.frame() |>
    pivot_longer(
        iso0001:iso1327, 
        names_to="curve") 

sel <- df |>
    filter(r > 700.5630 & r < 702.4388) |>
    mutate(sel=value) |> 
    select(curve, sel)

df <- left_join(df, sel)

thm <- list(
    theme_light(),
    theme(legend.position="none"),
    scale_color_viridis_c())

p <- ggplot(df, aes(r, value, group=curve, col=sel)) +
    geom_line() +
    geom_line(aes(y=theo), linetype=2, col="darkgray") +
    geom_vline(xintercept=700) +
    thm

df <- data.frame(
    x=ppSub$x, y=ppSub$y, 
    sel=unique(sel)$sel)

q <- ggplot(df, aes(x, y, col=sel)) +
    coord_equal(expand=FALSE) +
    geom_point(size=1) + 
    thm
 
p | q
```

Example 68 (r):
```r
# calculate LISA K curves
resLocal <- localK(ppSub, verbose=FALSE) 

# code adapted from 
# https://robinsonlabuzh.github.io/
# pasta/01-imaging-univar-ppSOD.html
df <- resLocal |>
    as.data.frame() |>
    pivot_longer(
        iso0001:iso1327, 
        names_to="curve") 

sel <- df |>
    filter(r > 700.5630 & r < 702.4388) |>
    mutate(sel=value) |> 
    select(curve, sel)

df <- left_join(df, sel)

thm <- list(
    theme_light(),
    theme(legend.position="none"),
    scale_color_viridis_c())

p <- ggplot(df, aes(r, value, group=curve, col=sel)) +
    geom_line() +
    geom_line(aes(y=theo), linetype=2, col="darkgray") +
    geom_vline(xintercept=700) +
    thm

df <- data.frame(
    x=ppSub$x, y=ppSub$y, 
    sel=unique(sel)$sel)

q <- ggplot(df, aes(x, y, col=sel)) +
    coord_equal(expand=FALSE) +
    geom_point(size=1) + 
    thm
 
p | q
```

---

## 5 Importing data – Orchestrating Spatial Transcriptomics Analysis with Bioconductor

**URL:** http://127.0.0.1:9169/OSTA/pages/bkg-importing-data.html

**Contents:**
- Table of contents
- 5 Importing data
- 5.1 Introduction
- 5.2 Flat file structure
  - 5.2.1 Visium (10x Genomics)
  - 5.2.2 Visium HD (10x Genomics)
  - 5.2.3 Xenium (10x Genomics)
  - 5.2.4 CosMx (Bruker)
- 5.3 Reading into R
  - 5.3.1 Bioconductor packages
  - 5.3.2 Examples

This chapter provides details on how to import data into R as Bioconductor-based data classes (Chapter 3). First, we provide an overview of the raw data structure, followed by an explanation of how to read the raw data into R.

At present, the file structure and formats of data from spatial transcriptomics platforms varies between commercial providers. Nevertheless, all data are similar in their essence, e.g.: sequencing-based data include spatial locations of array spots (or other spatial locations) and a count matrix; imaging-based data include transcript locations (from spot-calling), polygon boundaries (from segmentation), and a count matrix (from allocating transcripts to cells), etc.

Here, we provide a summary for several commercially available data types.

Running Space Ranger (the data processing software provided by 10x Genomics) on Visium data creates a set of standardized output files. These comprise raw measurement data (similar to scRNA-seq but including, e.g., spot-level coordinates, potential images), as well as results from a standard analysis pipeline that includes standard quality control, dimension reduction (PCA, t-SNE, and UMAP), graph-based clustering, etc.

The resulting outputs are described by 10x Genomics here; briefly:

Running Space Ranger on Visium HD data generates outputs similar to the above, but by default includes outputs binned at a resolution of 2, 8, and 16 µm. Thus, outputs have a hierarchical structure where each binned_outputs/ subdirectory contains files analogous to the outs/ directory for Visium; e.g.:

Running Xenium Ranger reduces raw data generated from Xenium runs to an output bundle with standardized file structure and contents. Notably, 10x Genomics provides a variety of output file formats (for example, both .csv and .parquet for gene / cell metadata), facilitating interoperability with a variety of frameworks.

All outputs are described by 10x Genomics in detail here; briefly:

Through custom module scripts, the AtoMx Spatial Informatics Portal (SIP) allows exporting different types of objects and, importantly, “flat” (human-readable) file formats. Unlike raw data (e.g. images prior to spot-calling), these represent processed outputs (e.g. spatial locations of segmentation boundary vertices and molecules, segmentation-derived count matrix, etc.).

A detailed description of these files is given here; briefly:

Reader functions from several Bioconductor packages can be used to import data from raw files into a SpatialExperiment object (or derivatives thereof; see Chapter 3) in R, including:

VisiumIO provides readers for spatial data from the 10x Genomics Space Ranger pipeline, i.e. Visium and Visium HD. This includes support for .mtx, .tar.gz, and .h5 file formats, and for reading in multiple samples at once. Data are read into a SpatialExperiment object.

XeniumIO provides functions to import 10x Genomics Xenium data into R. Notably, there is support for multiple file formats (e.g. .h5 and .mtx for count data, .parquet and .csv for polygons and molecules, etc.), as well as automated distinction between RNA targets and other barcodes (e.g. negative probes, blank codes, etc.).

SpatialExperimentIO provides readers for a variety of imaging-based spatial transcriptomics platforms, including CosMx (Bruker), Xenium (10x Genomics), MERSCOPE (Vizgen), and seqFISH (Spatial Genomics). Data may be read into a SingleCellExperiment or SpatialExperiment object.

SpatialFeatureExperiment provides functions to read CosMx, Xenium, MERSCOPE, and Visium(HD) as SpatialFeatureExperiment objects.

Examples showing how to read in raw data into R using functions from the Bioconductor packages listed above are included in the workflow chapters in this book (e.g. Chapter 14, Chapter 15, Chapter 23, and Chapter 36). The datasets are described in more detail in Chapter 6.

In addition, the STexampleData package provides access to pre-formatted datasets from several platforms in SpatialExperiment and SingleCellExperiment formats, which are used in several examples in this book.

**Examples:**

Example 1 (python):
```python
Visium
  └── outs
    ├── spatial
      ├── tissue_positions[_list].csv      # spot locations
      ├── scalefactors_json.json           # scaling factor 
      └── tissue_[hi/low]res_image.png     # same-section H&E
    └── filtered_feature_bc_matrix         # in-tissue matrix files
    └── raw_feature_bc_matrix              # unfiltered matrix files
         ├── barcodes.tsv # spot barcodes (i.e., sequences)
         ├── features.tsv # gene metadata (e.g., Ensembl IDs)
         └── matrix.mtx   # (gene x spot) count matrix
```

Example 2 (r):
```r
Visium
  └── outs
    ├── spatial
      ├── tissue_positions[_list].csv      # spot locations
      ├── scalefactors_json.json           # scaling factor 
      └── tissue_[hi/low]res_image.png     # same-section H&E
    └── filtered_feature_bc_matrix         # in-tissue matrix files
    └── raw_feature_bc_matrix              # unfiltered matrix files
         ├── barcodes.tsv # spot barcodes (i.e., sequences)
         ├── features.tsv # gene metadata (e.g., Ensembl IDs)
         └── matrix.mtx   # (gene x spot) count matrix
```

Example 3 (r):
```r
Visium
  └── outs
    ├── spatial
      ├── tissue_positions[_list].csv      # spot locations
      ├── scalefactors_json.json           # scaling factor 
      └── tissue_[hi/low]res_image.png     # same-section H&E
    └── filtered_feature_bc_matrix         # in-tissue matrix files
    └── raw_feature_bc_matrix              # unfiltered matrix files
         ├── barcodes.tsv # spot barcodes (i.e., sequences)
         ├── features.tsv # gene metadata (e.g., Ensembl IDs)
         └── matrix.mtx   # (gene x spot) count matrix
```

Example 4 (unknown):
```unknown
binned_outputs/
```

Example 5 (unknown):
```unknown
VisiumHD
  └── binned_outputs
    └─── square_002um
      ├── filtered_feature_bc_matrix.h5
      └── filtered_feature_bc_matrix
        ├── barcodes.tsv.gz
        ├── features.tsv.gz
        └── matrix.mtx.gz
      ├── raw_feature_bc_matrix.h5
      └── raw_feature_bc_matrix
        └── ...
      └── spatial
        ├── tissue_positions.parquet
        ├── scalefactors_json.json           
        └── tissue_[hi/low]res_image.png
    └── square_*
  └── segmented_outputs
    ├── cell_segmentations.geojson
    ├── nucleus_segmentations.geojson
    ├── filtered_feature_cell_matrix.h5
    ├── raw_feature_cell_matrix.h5
    └── spatial
      ├── scalefactors_json.json           
      └── tissue_[hi/low]res_image.png
```

Example 6 (r):
```r
VisiumHD
  └── binned_outputs
    └─── square_002um
      ├── filtered_feature_bc_matrix.h5
      └── filtered_feature_bc_matrix
        ├── barcodes.tsv.gz
        ├── features.tsv.gz
        └── matrix.mtx.gz
      ├── raw_feature_bc_matrix.h5
      └── raw_feature_bc_matrix
        └── ...
      └── spatial
        ├── tissue_positions.parquet
        ├── scalefactors_json.json           
        └── tissue_[hi/low]res_image.png
    └── square_*
  └── segmented_outputs
    ├── cell_segmentations.geojson
    ├── nucleus_segmentations.geojson
    ├── filtered_feature_cell_matrix.h5
    ├── raw_feature_cell_matrix.h5
    └── spatial
      ├── scalefactors_json.json           
      └── tissue_[hi/low]res_image.png
```

Example 7 (r):
```r
VisiumHD
  └── binned_outputs
    └─── square_002um
      ├── filtered_feature_bc_matrix.h5
      └── filtered_feature_bc_matrix
        ├── barcodes.tsv.gz
        ├── features.tsv.gz
        └── matrix.mtx.gz
      ├── raw_feature_bc_matrix.h5
      └── raw_feature_bc_matrix
        └── ...
      └── spatial
        ├── tissue_positions.parquet
        ├── scalefactors_json.json           
        └── tissue_[hi/low]res_image.png
    └── square_*
  └── segmented_outputs
    ├── cell_segmentations.geojson
    ├── nucleus_segmentations.geojson
    ├── filtered_feature_cell_matrix.h5
    ├── raw_feature_cell_matrix.h5
    └── spatial
      ├── scalefactors_json.json           
      └── tissue_[hi/low]res_image.png
```

Example 8 (python):
```python
Xenium
  └── outs 
    ├── cells.parquet          # cell metadata (e.g., area)
    ├── cell_feature_matrix.h5 # compressed format of the below 
    └── cell_feature_matrix    # segmentation-derived matrix files
      ├── barcodes.tsv # cell barcodes (i.e., sequences)
      ├── features.tsv # gene metadata (e.g., target type)
      └── matrix.mtx   # (gene x cell) count matrix
    ├── transcripts.parquet        # molecule locations
    ├── cell_boundaries.parquet    # membrane segmentation
    ├── nucleus_boundaries.parquet # nuclear segmentation 
    └── experiment.xenium # experiment-wide metadata (in .json format)
```

Example 9 (r):
```r
Xenium
  └── outs 
    ├── cells.parquet          # cell metadata (e.g., area)
    ├── cell_feature_matrix.h5 # compressed format of the below 
    └── cell_feature_matrix    # segmentation-derived matrix files
      ├── barcodes.tsv # cell barcodes (i.e., sequences)
      ├── features.tsv # gene metadata (e.g., target type)
      └── matrix.mtx   # (gene x cell) count matrix
    ├── transcripts.parquet        # molecule locations
    ├── cell_boundaries.parquet    # membrane segmentation
    ├── nucleus_boundaries.parquet # nuclear segmentation 
    └── experiment.xenium # experiment-wide metadata (in .json format)
```

Example 10 (r):
```r
Xenium
  └── outs 
    ├── cells.parquet          # cell metadata (e.g., area)
    ├── cell_feature_matrix.h5 # compressed format of the below 
    └── cell_feature_matrix    # segmentation-derived matrix files
      ├── barcodes.tsv # cell barcodes (i.e., sequences)
      ├── features.tsv # gene metadata (e.g., target type)
      └── matrix.mtx   # (gene x cell) count matrix
    ├── transcripts.parquet        # molecule locations
    ├── cell_boundaries.parquet    # membrane segmentation
    ├── nucleus_boundaries.parquet # nuclear segmentation 
    └── experiment.xenium # experiment-wide metadata (in .json format)
```

Example 11 (python):
```python
CosMx
  ├── exprMat_file.csv       # (gene x cell) counts
  ├── fov_positions_file.csv # FOV corner positions
  ├── metadata_file.csv      # cell-level metadata
  ├── polygons.csv           # segmentation boundaries
  └── tx_file.csv            # molecule locations
```

Example 12 (r):
```r
CosMx
  ├── exprMat_file.csv       # (gene x cell) counts
  ├── fov_positions_file.csv # FOV corner positions
  ├── metadata_file.csv      # cell-level metadata
  ├── polygons.csv           # segmentation boundaries
  └── tx_file.csv            # molecule locations
```

Example 13 (r):
```r
CosMx
  ├── exprMat_file.csv       # (gene x cell) counts
  ├── fov_positions_file.csv # FOV corner positions
  ├── metadata_file.csv      # cell-level metadata
  ├── polygons.csv           # segmentation boundaries
  └── tx_file.csv            # molecule locations
```

Example 14 (unknown):
```unknown
SpatialExperiment
```

Example 15 (unknown):
```unknown
SpatialExperiment
```

Example 16 (unknown):
```unknown
SingleCellExperiment
```

Example 17 (unknown):
```unknown
SpatialExperiment
```

Example 18 (unknown):
```unknown
SpatialFeatureExperiment
```

Example 19 (unknown):
```unknown
SpatialExperiment
```

Example 20 (unknown):
```unknown
SingleCellExperiment
```

---
