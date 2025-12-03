# Archr-Local - Enrichment Analysis

**Pages:** 1

---

## Plot a TSS Enrichment Plot for Each Sample

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_plotTSSEnrichment.html

**Contents:**
- Plot a TSS Enrichment Plot for Each Sample
- Arguments
- Examples

This function will plot a TSS enrichment plot for each sample. Cells in ArchRProject are the only ones used when making this plot.

An ArchRProject object.

The name of the column in cellColData to use for grouping cells together for summarizing.

A GRanges object of the chromosome lengths. See getChromSizes for more info.

A GRanges object containing the locations of stranded TSS regions. The default behavior is to try to retrieve this information from the geneAnnotation stored in the ArchRProject.

An integer that specifies how far in bp (+/-) to extend the TSS for plotting.

An integer that specifies the number of base pairs from the ends of the flanks to be used for normalization. For example if flank=2000 and norm=100, the TSS insertions will be normalized by +/- 1900-2000 bp from the TSS.

An integer that indicates the smoothing window (in basepairs) to be applied to the TSS plot.

A color palette representing the groups from groupBy in TSS plot.

A boolean value that indicates whether to return a data.frame containing the plot information instead of plotting the TSS enrichment plot.

An integer specifying the number of threads to use for calculation. By default this uses the number of threads set by addArchRThreads().

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
plotTSSEnrichment.Rd
```

Example 2 (unknown):
```unknown
ArchRProject
```

Example 3 (unknown):
```unknown
plotTSSEnrichment(
  ArchRProj = NULL,
  groupBy = "Sample",
  chromSizes = getChromSizes(ArchRProj),
  TSS = getTSS(ArchRProj),
  flank = 2000,
  norm = 100,
  smooth = 11,
  pal = NULL,
  returnDF = FALSE,
  threads = getArchRThreads(),
  logFile = createLogFile("plotTSSEnrichment")
)
```

Example 4 (r):
```r
plotTSSEnrichment(
  ArchRProj = NULL,
  groupBy = "Sample",
  chromSizes = getChromSizes(ArchRProj),
  TSS = getTSS(ArchRProj),
  flank = 2000,
  norm = 100,
  smooth = 11,
  pal = NULL,
  returnDF = FALSE,
  threads = getArchRThreads(),
  logFile = createLogFile("plotTSSEnrichment")
)
```

Example 5 (r):
```r
plotTSSEnrichment(
  ArchRProj = NULL,
  groupBy = "Sample",
  chromSizes = getChromSizes(ArchRProj),
  TSS = getTSS(ArchRProj),
  flank = 2000,
  norm = 100,
  smooth = 11,
  pal = NULL,
  returnDF = FALSE,
  threads = getArchRThreads(),
  logFile = createLogFile("plotTSSEnrichment")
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
getChromSizes
```

Example 9 (unknown):
```unknown
geneAnnotation
```

Example 10 (unknown):
```unknown
ArchRProject
```

Example 11 (unknown):
```unknown
addArchRThreads()
```

Example 12 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Plot TSS
p <- plotTSSEnrichment(proj, groupBy = "Clusters")

# PDF
plotPDF(p, name = "TSS-Enrich", ArchRProj = proj)
```

Example 13 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Plot TSS
p <- plotTSSEnrichment(proj, groupBy = "Clusters")

# PDF
plotPDF(p, name = "TSS-Enrich", ArchRProj = proj)
```

Example 14 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Plot TSS
p <- plotTSSEnrichment(proj, groupBy = "Clusters")

# PDF
plotPDF(p, name = "TSS-Enrich", ArchRProj = proj)
```

---
