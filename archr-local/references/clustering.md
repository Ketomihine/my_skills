# Archr-Local - Clustering

**Pages:** 2

---

## Export Group Fragment Files

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getGroupFragments.html

**Contents:**
- Export Group Fragment Files
- Arguments
- Examples

This function will group export fragment files for each group in an ArchRProject.

An ArchRProject object.

A string that indicates how cells should be grouped. This string corresponds to one of the standard or user-supplied cellColData metadata columns (for example, "Clusters"). Cells with the same value annotated in this metadata column will be grouped together and their fragments exported to outputDirectory/GroupFragments.

An integer specifying the number of threads for parallel.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
getGroupFragments.Rd
```

Example 2 (unknown):
```unknown
getGroupFragments(
  ArchRProj = NULL,
  groupBy = "Clusters",
  threads = getArchRThreads(),
  logFile = createLogFile("getGroupFragments")
)
```

Example 3 (r):
```r
getGroupFragments(
  ArchRProj = NULL,
  groupBy = "Clusters",
  threads = getArchRThreads(),
  logFile = createLogFile("getGroupFragments")
)
```

Example 4 (r):
```r
getGroupFragments(
  ArchRProj = NULL,
  groupBy = "Clusters",
  threads = getArchRThreads(),
  logFile = createLogFile("getGroupFragments")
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
outputDirectory
```

Example 8 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Group BW
frags <- getGroupFragments(proj, groupBy = "Clusters")
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Group BW
frags <- getGroupFragments(proj, groupBy = "Clusters")
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Group BW
frags <- getGroupFragments(proj, groupBy = "Clusters")
```

---

## Export Group BigWigs

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getGroupBW.html

**Contents:**
- Export Group BigWigs
- Arguments
- Examples

This function will group, summarize and export a bigwig for each group in an ArchRProject.

An ArchRProject object.

A string that indicates how cells should be grouped. This string corresponds to one of the standard or user-supplied cellColData metadata columns (for example, "Clusters"). Cells with the same value annotated in this metadata column will be grouped together and the average signal will be plotted.

The name of the column in cellColData by which normalization should be performed. The recommended and default value is "ReadsInTSS" which simultaneously normalizes tracks based on sequencing depth and sample data quality. Accepted values are "None", "ReadsInTSS", "nCells", "ReadsInPromoter", or "nFrags".

The numeric width of the tile/bin in basepairs for plotting ATAC-seq signal tracks. All insertions in a single bin will be summed.

Maximum number of cells used for each bigwig.

Maximum contribution of accessibility per cell in each tile.

A boolean specifying to print messages during computation.

An integer specifying the number of threads for parallel.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
getGroupBW.Rd
```

Example 2 (unknown):
```unknown
getGroupBW(
  ArchRProj = NULL,
  groupBy = "Sample",
  normMethod = "ReadsInTSS",
  tileSize = 100,
  maxCells = 1000,
  ceiling = 4,
  verbose = TRUE,
  threads = getArchRThreads(),
  logFile = createLogFile("getGroupBW")
)
```

Example 3 (r):
```r
getGroupBW(
  ArchRProj = NULL,
  groupBy = "Sample",
  normMethod = "ReadsInTSS",
  tileSize = 100,
  maxCells = 1000,
  ceiling = 4,
  verbose = TRUE,
  threads = getArchRThreads(),
  logFile = createLogFile("getGroupBW")
)
```

Example 4 (r):
```r
getGroupBW(
  ArchRProj = NULL,
  groupBy = "Sample",
  normMethod = "ReadsInTSS",
  tileSize = 100,
  maxCells = 1000,
  ceiling = 4,
  verbose = TRUE,
  threads = getArchRThreads(),
  logFile = createLogFile("getGroupBW")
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

# Get Group BW
bw <- getGroupBW(proj, groupBy = "Clusters")
```

Example 9 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Group BW
bw <- getGroupBW(proj, groupBy = "Clusters")
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Group BW
bw <- getGroupBW(proj, groupBy = "Clusters")
```

---
