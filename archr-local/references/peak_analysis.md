# Archr-Local - Peak Analysis

**Pages:** 4

---

## Peak Annotation Hypergeometric Enrichment in Marker Peaks.

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_peakAnnoEnrichment.html

**Contents:**
- Peak Annotation Hypergeometric Enrichment in Marker Peaks.
- Arguments
- Examples

This function will perform hypergeometric enrichment of a given peak annotation within the defined marker peaks.

A SummarizedExperiment object returned by markerFeatures().

An ArchRProject object.

A peakAnnotation object in the provided ArchRProject to be used for hypergeometric testing.

A custom peakAnnotation matches object used as input for the hypergeometric test. See motifmatchr::matchmotifs() for additional information.

A valid-syntax logical statement that defines which marker features from seMarker to use. cutoff can contain any of the assayNames from seMarker.

A string that indicates whether to use a background set of matched peaks to compare against ("bgdPeaks") or all peaks ("all").

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
peakAnnoEnrichment.Rd
```

Example 2 (unknown):
```unknown
peakAnnoEnrichment(
  seMarker = NULL,
  ArchRProj = NULL,
  peakAnnotation = NULL,
  matches = NULL,
  cutOff = "FDR <= 0.1 & Log2FC >= 0.5",
  background = "all",
  logFile = createLogFile("peakAnnoEnrichment")
)
```

Example 3 (r):
```r
peakAnnoEnrichment(
  seMarker = NULL,
  ArchRProj = NULL,
  peakAnnotation = NULL,
  matches = NULL,
  cutOff = "FDR <= 0.1 & Log2FC >= 0.5",
  background = "all",
  logFile = createLogFile("peakAnnoEnrichment")
)
```

Example 4 (r):
```r
peakAnnoEnrichment(
  seMarker = NULL,
  ArchRProj = NULL,
  peakAnnotation = NULL,
  matches = NULL,
  cutOff = "FDR <= 0.1 & Log2FC >= 0.5",
  background = "all",
  logFile = createLogFile("peakAnnoEnrichment")
)
```

Example 5 (unknown):
```unknown
SummarizedExperiment
```

Example 6 (unknown):
```unknown
markerFeatures()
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
peakAnnotation
```

Example 11 (unknown):
```unknown
motifmatchr::matchmotifs()
```

Example 12 (unknown):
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

# Get Peak Annotation Enrichment
annoEnrich <- peakAnnoEnrichment(
  seMarker = seMarker, 
  ArchRProj = proj,
  cutOff = "FDR <= 0.1 & Log2FC >= 0"
)
```

Example 13 (r):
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

# Get Peak Annotation Enrichment
annoEnrich <- peakAnnoEnrichment(
  seMarker = seMarker, 
  ArchRProj = proj,
  cutOff = "FDR <= 0.1 & Log2FC >= 0"
)
```

Example 14 (r):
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

# Get Peak Annotation Enrichment
annoEnrich <- peakAnnoEnrichment(
  seMarker = seMarker, 
  ArchRProj = proj,
  cutOff = "FDR <= 0.1 & Log2FC >= 0"
)
```

---

## Plot a Heatmap of Peak Annotation Hypergeometric Enrichment in Marker Peaks.

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_plotEnrichHeatmap.html

**Contents:**
- Plot a Heatmap of Peak Annotation Hypergeometric Enrichment in Marker Peaks.
- Arguments
- Examples

This function will plot a heatmap of hypergeometric enrichment of a given peakAnnotation within the defined marker peaks.

A SummarizedExperiment object containing peak enrichment information returned by peakAnnoEnrichment().

A custom continuous palette (see paletteContinuous()) used to override the default continuous palette for the heatmap.

The number of top enriched peakAnnotations per column from the seMarker to display in the heatmap. This number can be lowered to improve visibility of the heatmap.

A numeric cutOff that indicates the minimum P-adj enrichment to be included in the heatmap.

A numeric representing the maximum P-adj for plotting in the heatmap.

A boolean indicating whether or not to cluster columns in the heatmap.

A boolean indicating whether or not to cluster rows using binary classification in the heatmap.

A boolean indicating whether or not to label all rows in the heatmap.

A boolean value that indicates whether the plot should be rasterized using ComplexHeatmap. This does not rasterize lines and labels, just the internal portions of the plot.

A boolean determining whether to transpose the heatmap in the plot.

A boolean determining whether to return the matrix corresponding to the heatmap rather than generate a plot.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
plotEnrichHeatmap.Rd
```

Example 2 (unknown):
```unknown
plotEnrichHeatmap(
  seEnrich = NULL,
  pal = paletteContinuous(set = "comet", n = 100),
  n = 10,
  cutOff = 20,
  pMax = Inf,
  clusterCols = TRUE,
  binaryClusterRows = TRUE,
  labelRows = TRUE,
  rastr = TRUE,
  transpose = FALSE,
  returnMatrix = FALSE,
  logFile = createLogFile("plotEnrichHeatmap")
)
```

Example 3 (r):
```r
plotEnrichHeatmap(
  seEnrich = NULL,
  pal = paletteContinuous(set = "comet", n = 100),
  n = 10,
  cutOff = 20,
  pMax = Inf,
  clusterCols = TRUE,
  binaryClusterRows = TRUE,
  labelRows = TRUE,
  rastr = TRUE,
  transpose = FALSE,
  returnMatrix = FALSE,
  logFile = createLogFile("plotEnrichHeatmap")
)
```

Example 4 (r):
```r
plotEnrichHeatmap(
  seEnrich = NULL,
  pal = paletteContinuous(set = "comet", n = 100),
  n = 10,
  cutOff = 20,
  pMax = Inf,
  clusterCols = TRUE,
  binaryClusterRows = TRUE,
  labelRows = TRUE,
  rastr = TRUE,
  transpose = FALSE,
  returnMatrix = FALSE,
  logFile = createLogFile("plotEnrichHeatmap")
)
```

Example 5 (unknown):
```unknown
SummarizedExperiment
```

Example 6 (unknown):
```unknown
peakAnnoEnrichment()
```

Example 7 (unknown):
```unknown
paletteContinuous()
```

Example 8 (unknown):
```unknown
ComplexHeatmap
```

Example 9 (unknown):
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

# Get Peak Annotation Enrichment
annoEnrich <- peakAnnoEnrichment(
  seMarker = seMarker, 
  ArchRProj = proj,
  cutOff = "FDR <= 0.1 & Log2FC >= 0"
)

# Multiply by 50 since this is a super small test sample
assay(annoEnrich) <- assay(annoEnrich) * 50

#Plot
p <- plotEnrichHeatmap(annoEnrich)

#PDF
plotPDF(p, name = "PeakAnnoEnrich", ArchRProj = proj)
```

Example 10 (r):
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

# Get Peak Annotation Enrichment
annoEnrich <- peakAnnoEnrichment(
  seMarker = seMarker, 
  ArchRProj = proj,
  cutOff = "FDR <= 0.1 & Log2FC >= 0"
)

# Multiply by 50 since this is a super small test sample
assay(annoEnrich) <- assay(annoEnrich) * 50

#Plot
p <- plotEnrichHeatmap(annoEnrich)

#PDF
plotPDF(p, name = "PeakAnnoEnrich", ArchRProj = proj)
```

Example 11 (r):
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

# Get Peak Annotation Enrichment
annoEnrich <- peakAnnoEnrichment(
  seMarker = seMarker, 
  ArchRProj = proj,
  cutOff = "FDR <= 0.1 & Log2FC >= 0"
)

# Multiply by 50 since this is a super small test sample
assay(annoEnrich) <- assay(annoEnrich) * 50

#Plot
p <- plotEnrichHeatmap(annoEnrich)

#PDF
plotPDF(p, name = "PeakAnnoEnrich", ArchRProj = proj)
```

---

## Find the installed location of the MACS2 executable

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_findMacs2.html

**Contents:**
- Find the installed location of the MACS2 executable
- Examples

This function attempts to find the path to the MACS2 executable by serting the path and python's pip.

**Examples:**

Example 1 (unknown):
```unknown
findMacs2.Rd
```

Example 2 (unknown):
```unknown
findMacs2()
```

Example 3 (r):
```r
findMacs2()
```

Example 4 (r):
```r
findMacs2()
```

Example 5 (unknown):
```unknown
# Get Macs2
findMacs2()
```

Example 6 (r):
```r
# Get Macs2
findMacs2()
```

Example 7 (r):
```r
# Get Macs2
findMacs2()
```

---

## Hypergeometric Enrichment in input peak ranges.

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_customEnrichment.html

**Contents:**
- Hypergeometric Enrichment in input peak ranges.
- Arguments
- Examples

This function will perform hypergeometric enrichment of a given peak matches object and ranges.

A GenomicRanges object of peaks/regions to overlap with peaks.

A custom peakAnnotation matches object used as input for the hypergeometric test. See motifmatchr::matchmotifs() for additional information.

A SummarizedExperiment of background peaks from getBgdPeaks can be NULL for using all peaks.

**Examples:**

Example 1 (unknown):
```unknown
customEnrichment.Rd
```

Example 2 (unknown):
```unknown
customEnrichment(ranges = NULL, matches = NULL, bgdPeaks = NULL)
```

Example 3 (r):
```r
customEnrichment(ranges = NULL, matches = NULL, bgdPeaks = NULL)
```

Example 4 (r):
```r
customEnrichment(ranges = NULL, matches = NULL, bgdPeaks = NULL)
```

Example 5 (unknown):
```unknown
GenomicRanges
```

Example 6 (unknown):
```unknown
peakAnnotation
```

Example 7 (unknown):
```unknown
motifmatchr::matchmotifs()
```

Example 8 (unknown):
```unknown
SummarizedExperiment
```

Example 9 (unknown):
```unknown
getBgdPeaks
```

Example 10 (unknown):
```unknown
#Project
proj <- getTestProject()

#Get Peaks
peaks <- getPeakSet(proj)

#Custom C1 Mono
peaks1 <- peaks[names(peaks)=="C1"]

#All Peaks
customEnrichment(
  ranges = peaks1, 
  matches = getMatches(proj)
)
#         feature CompareFrequency nCompare CompareProportion BackgroundFrequency
# CEBPB_1 CEBPB_1               70      635        0.11023622                 122
# CEBPA_2 CEBPA_2               81      635        0.12755906                 156
# IRF4_4   IRF4_4              103      635        0.16220472                 276
# EOMES_6 EOMES_6               36      635        0.05669291                 120
# ETS1_3   ETS1_3               38      635        0.05984252                 149
# PAX5_5   PAX5_5               23      635        0.03622047                 124
#         nBackground BackgroundProporition Enrichment mlog10p mlog10Padj
# CEBPB_1        2142            0.05695612  1.9354589 10.3279   9.373657
# CEBPA_2        2142            0.07282913  1.7514839  8.9394   7.985157
# IRF4_4         2142            0.12885154  1.2588497  2.6938   1.739557
# EOMES_6        2142            0.05602241  1.0119685  0.3001   0.000000
# ETS1_3         2142            0.06956116  0.8602864  0.0487   0.000000
# PAX5_5         2142            0.05788982  0.6256795  0.0006   0.000000

#Background Peaks
customEnrichment(
 ranges = peaks1, 
  matches = getMatches(proj), 
 bgdPeaks = getBgdPeaks(proj, force=TRUE)
)
#         feature CompareFrequency nCompare CompareProportion BackgroundFrequency
# CEBPB_1 CEBPB_1               70      635        0.11023622                2459
# CEBPA_2 CEBPA_2               81      635        0.12755906                3154
# IRF4_4   IRF4_4              103      635        0.16220472                4836
# ETS1_3   ETS1_3               38      635        0.05984252                1781
# EOMES_6 EOMES_6               36      635        0.05669291                1975
# PAX5_5   PAX5_5               23      635        0.03622047                1495
#         nBackground BackgroundProporition Enrichment mlog10p mlog10Padj
# CEBPB_1       32385            0.07593021  1.4518097  2.9544   2.000157
# CEBPA_2       32385            0.09739077  1.3097654  2.1341   1.179857
# IRF4_4        32385            0.14932839  1.0862283  0.7142   0.000000
# ETS1_3        32385            0.05499460  1.0881527  0.4975   0.000000
# EOMES_6       32385            0.06098502  0.9296203  0.1551   0.000000
# PAX5_5        32385            0.04616335  0.7846154  0.0422   0.000000
#
```

Example 11 (r):
```r
#Project
proj <- getTestProject()

#Get Peaks
peaks <- getPeakSet(proj)

#Custom C1 Mono
peaks1 <- peaks[names(peaks)=="C1"]

#All Peaks
customEnrichment(
  ranges = peaks1, 
  matches = getMatches(proj)
)
#         feature CompareFrequency nCompare CompareProportion BackgroundFrequency
# CEBPB_1 CEBPB_1               70      635        0.11023622                 122
# CEBPA_2 CEBPA_2               81      635        0.12755906                 156
# IRF4_4   IRF4_4              103      635        0.16220472                 276
# EOMES_6 EOMES_6               36      635        0.05669291                 120
# ETS1_3   ETS1_3               38      635        0.05984252                 149
# PAX5_5   PAX5_5               23      635        0.03622047                 124
#         nBackground BackgroundProporition Enrichment mlog10p mlog10Padj
# CEBPB_1        2142            0.05695612  1.9354589 10.3279   9.373657
# CEBPA_2        2142            0.07282913  1.7514839  8.9394   7.985157
# IRF4_4         2142            0.12885154  1.2588497  2.6938   1.739557
# EOMES_6        2142            0.05602241  1.0119685  0.3001   0.000000
# ETS1_3         2142            0.06956116  0.8602864  0.0487   0.000000
# PAX5_5         2142            0.05788982  0.6256795  0.0006   0.000000

#Background Peaks
customEnrichment(
 ranges = peaks1, 
  matches = getMatches(proj), 
 bgdPeaks = getBgdPeaks(proj, force=TRUE)
)
#         feature CompareFrequency nCompare CompareProportion BackgroundFrequency
# CEBPB_1 CEBPB_1               70      635        0.11023622                2459
# CEBPA_2 CEBPA_2               81      635        0.12755906                3154
# IRF4_4   IRF4_4              103      635        0.16220472                4836
# ETS1_3   ETS1_3               38      635        0.05984252                1781
# EOMES_6 EOMES_6               36      635        0.05669291                1975
# PAX5_5   PAX5_5               23      635        0.03622047                1495
#         nBackground BackgroundProporition Enrichment mlog10p mlog10Padj
# CEBPB_1       32385            0.07593021  1.4518097  2.9544   2.000157
# CEBPA_2       32385            0.09739077  1.3097654  2.1341   1.179857
# IRF4_4        32385            0.14932839  1.0862283  0.7142   0.000000
# ETS1_3        32385            0.05499460  1.0881527  0.4975   0.000000
# EOMES_6       32385            0.06098502  0.9296203  0.1551   0.000000
# PAX5_5        32385            0.04616335  0.7846154  0.0422   0.000000
#
```

Example 12 (r):
```r
#Project
proj <- getTestProject()

#Get Peaks
peaks <- getPeakSet(proj)

#Custom C1 Mono
peaks1 <- peaks[names(peaks)=="C1"]

#All Peaks
customEnrichment(
  ranges = peaks1, 
  matches = getMatches(proj)
)
#         feature CompareFrequency nCompare CompareProportion BackgroundFrequency
# CEBPB_1 CEBPB_1               70      635        0.11023622                 122
# CEBPA_2 CEBPA_2               81      635        0.12755906                 156
# IRF4_4   IRF4_4              103      635        0.16220472                 276
# EOMES_6 EOMES_6               36      635        0.05669291                 120
# ETS1_3   ETS1_3               38      635        0.05984252                 149
# PAX5_5   PAX5_5               23      635        0.03622047                 124
#         nBackground BackgroundProporition Enrichment mlog10p mlog10Padj
# CEBPB_1        2142            0.05695612  1.9354589 10.3279   9.373657
# CEBPA_2        2142            0.07282913  1.7514839  8.9394   7.985157
# IRF4_4         2142            0.12885154  1.2588497  2.6938   1.739557
# EOMES_6        2142            0.05602241  1.0119685  0.3001   0.000000
# ETS1_3         2142            0.06956116  0.8602864  0.0487   0.000000
# PAX5_5         2142            0.05788982  0.6256795  0.0006   0.000000

#Background Peaks
customEnrichment(
 ranges = peaks1, 
  matches = getMatches(proj), 
 bgdPeaks = getBgdPeaks(proj, force=TRUE)
)
#         feature CompareFrequency nCompare CompareProportion BackgroundFrequency
# CEBPB_1 CEBPB_1               70      635        0.11023622                2459
# CEBPA_2 CEBPA_2               81      635        0.12755906                3154
# IRF4_4   IRF4_4              103      635        0.16220472                4836
# ETS1_3   ETS1_3               38      635        0.05984252                1781
# EOMES_6 EOMES_6               36      635        0.05669291                1975
# PAX5_5   PAX5_5               23      635        0.03622047                1495
#         nBackground BackgroundProporition Enrichment mlog10p mlog10Padj
# CEBPB_1       32385            0.07593021  1.4518097  2.9544   2.000157
# CEBPA_2       32385            0.09739077  1.3097654  2.1341   1.179857
# IRF4_4        32385            0.14932839  1.0862283  0.7142   0.000000
# ETS1_3        32385            0.05499460  1.0881527  0.4975   0.000000
# EOMES_6       32385            0.06098502  0.9296203  0.1551   0.000000
# PAX5_5        32385            0.04616335  0.7846154  0.0422   0.000000
#
```

---
