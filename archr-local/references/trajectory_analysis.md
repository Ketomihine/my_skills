# Archr-Local - Trajectory Analysis

**Pages:** 6

---

## Add a Supervised Trajectory to an ArchR Project

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addTrajectory.html

**Contents:**
- Add a Supervised Trajectory to an ArchR Project
- Arguments
- Examples

This function will fit a supervised trajectory in a lower dimensional space that can then be used for downstream analyses.

An ArchRProject object.

A string indicating the name of the fitted trajectory to be added in cellColData.

The order of cell groups to be used for constraining the initial supervised fitting procedure. For example, to get a trajectory from Cluster1 to Cluster2 to Cluster3, input should be c("Cluster1", "Cluster2", "Cluster3"). Cells will then be used from these 3 groups to constrain an initial fit in the group order.

A string indicating the column name from cellColData that contains the cell group definitions used in trajectory to constrain the initial supervised fitting procedure.

A string indicating the name of the reducedDims object from the ArchRProject that should be used for distance computation.

A string indicating the name of the embedding object from the ArchRProject that should be used for distance computation.

Prior to the initial supervised trajectory fitting, cells whose euclidean distance from the cell-grouping center is above the provided quantile will be excluded.

After initial supervised trajectory fitting, cells whose euclidean distance from the cell-grouping center is above the provided quantile will be excluded.

A boolean describing whether to use cells outside of trajectory groups for post-fitting procedure.

The number of degrees of freedom to be used in the spline fit. See stats::smooth.spline() for more information.

The sparsity to be used in the spline fit. See stats::smooth.spline() for more information.

A full or relative path to use for creating a .RDS R object file containing a DataFrame with additional information about the trajectory. This includes the distance of each cell to the splines of the trajectory and the corresponding indicies returned by nabor::knn.

A boolean value indicating whether to force the trajactory indicated by name to be overwritten if it already exists in the given ArchRProject.

A number to be used as the seed for random number generation for trajectory creation.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
addTrajectory.Rd
```

Example 2 (unknown):
```unknown
addTrajectory(
  ArchRProj = NULL,
  name = "Trajectory",
  trajectory = NULL,
  groupBy = "Clusters",
  reducedDims = "IterativeLSI",
  embedding = NULL,
  preFilterQuantile = 0.9,
  postFilterQuantile = 0.9,
  useAll = FALSE,
  dof = 250,
  spar = 1,
  saveDF = NULL,
  force = FALSE,
  seed = 1,
  logFile = createLogFile("addTrajectory")
)
```

Example 3 (r):
```r
addTrajectory(
  ArchRProj = NULL,
  name = "Trajectory",
  trajectory = NULL,
  groupBy = "Clusters",
  reducedDims = "IterativeLSI",
  embedding = NULL,
  preFilterQuantile = 0.9,
  postFilterQuantile = 0.9,
  useAll = FALSE,
  dof = 250,
  spar = 1,
  saveDF = NULL,
  force = FALSE,
  seed = 1,
  logFile = createLogFile("addTrajectory")
)
```

Example 4 (r):
```r
addTrajectory(
  ArchRProj = NULL,
  name = "Trajectory",
  trajectory = NULL,
  groupBy = "Clusters",
  reducedDims = "IterativeLSI",
  embedding = NULL,
  preFilterQuantile = 0.9,
  postFilterQuantile = 0.9,
  useAll = FALSE,
  dof = 250,
  spar = 1,
  saveDF = NULL,
  force = FALSE,
  seed = 1,
  logFile = createLogFile("addTrajectory")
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
reducedDims
```

Example 9 (unknown):
```unknown
ArchRProject
```

Example 10 (unknown):
```unknown
ArchRProject
```

Example 11 (unknown):
```unknown
stats::smooth.spline()
```

Example 12 (unknown):
```unknown
stats::smooth.spline()
```

Example 13 (unknown):
```unknown
ArchRProject
```

Example 14 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)
```

Example 15 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)
```

Example 16 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)
```

---

## Export PseudoBulk Group Summarized Experiment

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getPBGroupSE.html

**Contents:**
- Export PseudoBulk Group Summarized Experiment
- Arguments
- Examples

This function will determine cell groups for pseudobulk, summarize and export a summarized experiment for a assay in a ArchRProject.

An ArchRProject object.

The name of the matrix in the ArrowFiles. See getAvailableMatrices to see options

The name of the column in cellColData to use for grouping cells together for summarizing.

A boolean describing whether to divide by the number of cells.

Depth normalize to this value if not NULL.

A boolean value indicating whether to use sample labels to create sample-aware subgroupings during as pseudo-bulk replicate generation.

The name of a column in cellColData to use to identify samples. In most cases, this parameter should be left as NULL and you should only use this parameter if you do not want to use the default sample labels stored in cellColData$Sample. However, if your individual Arrow files do not map to individual samples, then you should set this parameter to accurately identify your samples. This is the case in (for example) multiplexing applications where cells from different biological samples are mixed into the same reaction and demultiplexed based on a lipid barcode or genotype.

The minimum number of cells required in a given cell group to permit insertion coverage file generation.

The maximum number of cells to use during insertion coverage file generation.

The minimum number of pseudo-bulk replicates to be generated.

The maximum number of pseudo-bulk replicates to be generated.

The fraction of the total cells that can be sampled to generate any given pseudo-bulk replicate.

A boolean specifying to print messages during computation.

An integer specifying the number of threads for parallel.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
getPBGroupSE.Rd
```

Example 2 (unknown):
```unknown
getPBGroupSE(
  ArchRProj = NULL,
  useMatrix = "GeneScoreMatrix",
  groupBy = "Clusters",
  divideN = TRUE,
  scaleTo = 10000,
  useLabels = TRUE,
  sampleLabels = "Sample",
  minCells = 40,
  maxCells = 500,
  minReplicates = 2,
  maxReplicates = 5,
  sampleRatio = 0.8,
  verbose = TRUE,
  threads = getArchRThreads(),
  logFile = createLogFile("getPBGroupSE")
)
```

Example 3 (r):
```r
getPBGroupSE(
  ArchRProj = NULL,
  useMatrix = "GeneScoreMatrix",
  groupBy = "Clusters",
  divideN = TRUE,
  scaleTo = 10000,
  useLabels = TRUE,
  sampleLabels = "Sample",
  minCells = 40,
  maxCells = 500,
  minReplicates = 2,
  maxReplicates = 5,
  sampleRatio = 0.8,
  verbose = TRUE,
  threads = getArchRThreads(),
  logFile = createLogFile("getPBGroupSE")
)
```

Example 4 (r):
```r
getPBGroupSE(
  ArchRProj = NULL,
  useMatrix = "GeneScoreMatrix",
  groupBy = "Clusters",
  divideN = TRUE,
  scaleTo = 10000,
  useLabels = TRUE,
  sampleLabels = "Sample",
  minCells = 40,
  maxCells = 500,
  minReplicates = 2,
  maxReplicates = 5,
  sampleRatio = 0.8,
  verbose = TRUE,
  threads = getArchRThreads(),
  logFile = createLogFile("getPBGroupSE")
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
# Get Test ArchR Project
proj <- getTestProject()

# Get Group SE
se <- getPBGroupSE(proj, useMatrix = "PeakMatrix", groupBy = "Clusters")
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Group SE
se <- getPBGroupSE(proj, useMatrix = "PeakMatrix", groupBy = "Clusters")
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Group SE
se <- getPBGroupSE(proj, useMatrix = "PeakMatrix", groupBy = "Clusters")
```

---

## Plot a Heatmap of Features across a Trajectory

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_plotTrajectoryHeatmap.html

**Contents:**
- Plot a Heatmap of Features across a Trajectory
- Arguments
- Examples

This function will plot a heatmap of the results from getTrajectory

A SummarizedExperiment object that results from calling getTrajectory().

The "Variance Quantile Cutoff" to be used for identifying the top variable features across the given trajectory. Only features with a variance above the provided quantile will be retained.

The maximum number of features, ordered by variance, to consider from useMatrix when generating a trajectory. This prevents smoothing a large number number of features which can be very time consuming.

A boolean value that indicates whether row-wise z-scores should be computed on the matrix provided by seTrajectory.

A numeric vector of two numbers that represent the lower and upper limits of the heatmap color scheme.

A character vector or string that indicates the rownames or a specific pattern that identifies rownames from seTrajectory to be excluded from the heatmap.

A custom continuous palette (see paletteContinuous()) used to override the default continuous palette for the heatmap.

A boolean value that indicates whether a color bar should be added to label the columns. The color for each column will represent the most common label observed in the corresponding trajectory quantile as the heatmap is divided into quantile bins and thus does not display information for each cell. colorColumns can only be set to TRUE if the trajectoryLabel parameter was used in getTrajectory().

A discrete palette (see paletteDiscrete()) that maps the different labels of the trajectory to a unique color. This parameter is ignored unless colorColumns = TRUE. All labels shown in unique(colData(seTrajectory)$label) must be represented.

A character vector listing the rownames of seTrajectory that should be labeled on the side of the heatmap.

A number indicating how many of the top N features, based on variance, in seTrajectory should be labeled on the side of the heatmap.

A boolean value that indicates whether all rows should be labeled on the side of the heatmap.

If wanting to set the order of rows to be plotted, the indices (integer or character correpsonding to rownmaes) can be provided here.

A character vector that indicates which seqnames should be plotted in the heatmap. Features from seqnames that are not listed will be ignored. In the context of a Sparse.Assays.Matrix, such as a matrix containing chromVAR deviations, the seqnames do not correspond to chromosomes, rather they correspond to the sub-portions of the matrix, for example raw deviations ("deviations") or deviation z-scores ("z") for a chromVAR deviations matrix.

A boolean value that indicates whether the final heatmap matrix should be returned in lieu of plotting the actual heatmap.

If useSeqnames is longer than 1 if matrixClass is "Sparse.Assays.Matrix" to continue. This is not recommended because these matrices can be in different units.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
plotTrajectoryHeatmap.Rd
```

Example 2 (unknown):
```unknown
plotTrajectoryHeatmap(
  seTrajectory = NULL,
  varCutOff = 0.9,
  maxFeatures = 25000,
  scaleRows = TRUE,
  limits = c(-1.5, 1.5),
  grepExclude = NULL,
  pal = NULL,
  colorColumns = FALSE,
  columnPal = NULL,
  labelMarkers = NULL,
  labelTop = 50,
  labelRows = FALSE,
  rowOrder = NULL,
  useSeqnames = NULL,
  returnMatrix = FALSE,
  force = FALSE,
  logFile = createLogFile("plotTrajectoryHeatmap")
)
```

Example 3 (r):
```r
plotTrajectoryHeatmap(
  seTrajectory = NULL,
  varCutOff = 0.9,
  maxFeatures = 25000,
  scaleRows = TRUE,
  limits = c(-1.5, 1.5),
  grepExclude = NULL,
  pal = NULL,
  colorColumns = FALSE,
  columnPal = NULL,
  labelMarkers = NULL,
  labelTop = 50,
  labelRows = FALSE,
  rowOrder = NULL,
  useSeqnames = NULL,
  returnMatrix = FALSE,
  force = FALSE,
  logFile = createLogFile("plotTrajectoryHeatmap")
)
```

Example 4 (r):
```r
plotTrajectoryHeatmap(
  seTrajectory = NULL,
  varCutOff = 0.9,
  maxFeatures = 25000,
  scaleRows = TRUE,
  limits = c(-1.5, 1.5),
  grepExclude = NULL,
  pal = NULL,
  colorColumns = FALSE,
  columnPal = NULL,
  labelMarkers = NULL,
  labelTop = 50,
  labelRows = FALSE,
  rowOrder = NULL,
  useSeqnames = NULL,
  returnMatrix = FALSE,
  force = FALSE,
  logFile = createLogFile("plotTrajectoryHeatmap")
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
seTrajectory
```

Example 8 (unknown):
```unknown
seTrajectory
```

Example 9 (unknown):
```unknown
paletteContinuous()
```

Example 10 (unknown):
```unknown
colorColumns
```

Example 11 (unknown):
```unknown
trajectoryLabel
```

Example 12 (unknown):
```unknown
getTrajectory()
```

Example 13 (unknown):
```unknown
paletteDiscrete()
```

Example 14 (unknown):
```unknown
colorColumns = TRUE
```

Example 15 (unknown):
```unknown
unique(colData(seTrajectory)$label)
```

Example 16 (unknown):
```unknown
seTrajectory
```

Example 17 (unknown):
```unknown
seTrajectory
```

Example 18 (unknown):
```unknown
Sparse.Assays.Matrix
```

Example 19 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)

#Get Trajectory
seTraj <- getTrajectory(proj)

#Plot Trajectory Heatmap
p <- plotTrajectoryHeatmap(seTraj)

#Plot PDF
plotPDF(p, name = "Trajectory-Heatmap", ArchRProj = proj)
```

Example 20 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)

#Get Trajectory
seTraj <- getTrajectory(proj)

#Plot Trajectory Heatmap
p <- plotTrajectoryHeatmap(seTraj)

#Plot PDF
plotPDF(p, name = "Trajectory-Heatmap", ArchRProj = proj)
```

Example 21 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)

#Get Trajectory
seTraj <- getTrajectory(proj)

#Plot Trajectory Heatmap
p <- plotTrajectoryHeatmap(seTraj)

#Plot PDF
plotPDF(p, name = "Trajectory-Heatmap", ArchRProj = proj)
```

---

## Get Supervised Trajectory from an ArchR Project

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_getTrajectory.html

**Contents:**
- Get Supervised Trajectory from an ArchR Project
- Arguments
- Examples

This function will get a supervised trajectory from an ArchRProject (see addTrajectory), get data from a desired matrix, and smooth each value across the input trajectory.

An ArchRProject object.

A string indicating the name of the fitted trajectory in cellColData to retrieve from the given ArchRProject.

The name of the data matrix from the ArrowFiles to get numerical values for each cell from. Recommended matrices are "GeneScoreMatrix", "PeakMatrix", or "MotifMatrix".

The number of sequential percentiles to group together when generating a trajectory. This is similar to smoothing via a non-overlapping sliding window across pseudo-time. If groupEvery = 2, the values for percentiles 1 and 2, 3 and 4, 5 and 6, etc. will be grouped together.

A boolean value that indicates whether the summarized trajectory matrix should be log2 transformed. If you are using a "MotifMatrix" set to FALSE.

Once the sequential trajectory matrix is created, each column in that matrix will be normalized to a column sum indicated by scaleTo. Setting this to NULL will prevent any normalization and should be done in certain circumstances (for ex. if you are using a "MotifMatrix").

An integer value indicating the smoothing window in size (relaive to groupEvery) for the sequential trajectory matrix to better reveal temporal dynamics.

The name of a column in cellColData to be used for labeling the quantile bins of the trajectory. This is used in plotTrajectoryHeatmap() when you want to create a color label for the columns across the top of the heatmap. Typically, this should be the same column used in groupBy in the addTrajectory() function.

The number of threads to be used for parallel computing.

**Examples:**

Example 1 (unknown):
```unknown
getTrajectory.Rd
```

Example 2 (unknown):
```unknown
ArchRProject
```

Example 3 (unknown):
```unknown
addTrajectory
```

Example 4 (unknown):
```unknown
getTrajectory(
  ArchRProj = NULL,
  name = "Trajectory",
  useMatrix = "GeneScoreMatrix",
  groupEvery = 1,
  log2Norm = TRUE,
  scaleTo = 10000,
  smoothWindow = 11,
  trajectoryLabel = NULL,
  threads = getArchRThreads()
)
```

Example 5 (r):
```r
getTrajectory(
  ArchRProj = NULL,
  name = "Trajectory",
  useMatrix = "GeneScoreMatrix",
  groupEvery = 1,
  log2Norm = TRUE,
  scaleTo = 10000,
  smoothWindow = 11,
  trajectoryLabel = NULL,
  threads = getArchRThreads()
)
```

Example 6 (r):
```r
getTrajectory(
  ArchRProj = NULL,
  name = "Trajectory",
  useMatrix = "GeneScoreMatrix",
  groupEvery = 1,
  log2Norm = TRUE,
  scaleTo = 10000,
  smoothWindow = 11,
  trajectoryLabel = NULL,
  threads = getArchRThreads()
)
```

Example 7 (unknown):
```unknown
ArchRProject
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
groupEvery = 2
```

Example 11 (unknown):
```unknown
cellColData
```

Example 12 (unknown):
```unknown
plotTrajectoryHeatmap()
```

Example 13 (unknown):
```unknown
addTrajectory()
```

Example 14 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)

#Get Trajectory
seTraj <- getTrajectory(proj)
```

Example 15 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)

#Get Trajectory
seTraj <- getTrajectory(proj)
```

Example 16 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)

#Get Trajectory
seTraj <- getTrajectory(proj)
```

---

## Add a Monocle Trajectory to an ArchR Project

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addMonocleTrajectory.html

**Contents:**
- Add a Monocle Trajectory to an ArchR Project
- Arguments
- Examples

This function will add a trajectory from a monocle CDS created from getMonocleTrajectories to an ArchRProject.

An ArchRProject object.

A string indicating the name of the fitted trajectory to be added in cellColData.

The cell groups to be used for creating trajectory analysis.

A string indicating the column name from cellColData that contains the cell group definitions used in useGroups to constrain trajectory analysis.

A monocle CDS object created from getMonocleTrajectories.

A boolean value indicating whether to force the trajactory indicated by name to be overwritten if it already exists in the given ArchRProject.

**Examples:**

Example 1 (unknown):
```unknown
addMonocleTrajectory.Rd
```

Example 2 (unknown):
```unknown
getMonocleTrajectories
```

Example 3 (unknown):
```unknown
addMonocleTrajectory(
  ArchRProj = NULL,
  name = "Trajectory",
  useGroups = NULL,
  groupBy = "Clusters",
  monocleCDS = NULL,
  force = FALSE
)
```

Example 4 (r):
```r
addMonocleTrajectory(
  ArchRProj = NULL,
  name = "Trajectory",
  useGroups = NULL,
  groupBy = "Clusters",
  monocleCDS = NULL,
  force = FALSE
)
```

Example 5 (r):
```r
addMonocleTrajectory(
  ArchRProj = NULL,
  name = "Trajectory",
  useGroups = NULL,
  groupBy = "Clusters",
  monocleCDS = NULL,
  force = FALSE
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
getMonocleTrajectories
```

Example 10 (unknown):
```unknown
ArchRProject
```

Example 11 (unknown):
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

# Add Monocole Trajectory
proj <- addMonocleTrajectory(
  ArchRProj = proj, 
  name = "Trajectory_Monocole",
  useGroups = c("C1", "C2", "C3"),
  monocleCDS = cds
)
```

Example 12 (r):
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

# Add Monocole Trajectory
proj <- addMonocleTrajectory(
  ArchRProj = proj, 
  name = "Trajectory_Monocole",
  useGroups = c("C1", "C2", "C3"),
  monocleCDS = cds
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

# Add Monocole Trajectory
proj <- addMonocleTrajectory(
  ArchRProj = proj, 
  name = "Trajectory_Monocole",
  useGroups = c("C1", "C2", "C3"),
  monocleCDS = cds
)
```

---

## Visualize a Trajectory from ArchR Project

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_plotTrajectory.html

**Contents:**
- Visualize a Trajectory from ArchR Project
- Arguments
- Examples

This function will plot a trajectory that was created onto an embedding.

An ArchRProject object.

The name of the embedding to use to visualize the given trajectory. See addEmbedding() for more information.

The column name in cellColData that refers the trajectory to be plotted. See addTrajectory() for more information.

A string indicating whether points in the plot should be colored by a column in cellColData ("cellColData") or by a data matrix in the associated ArrowFiles (i.e. "GeneScoreMatrix", "MotifMatrix", "PeakMatrix").

The name of the column in cellColData or the featureName/rowname of the data matrix to be used for plotting. For example if colorBy is "cellColData" then name refers to a column name in the cellcoldata (see getCellcoldata()). If colorBy is "GeneScoreMatrix" then name refers to a gene name which can be listed by getFeatures(ArchRProj, useMatrix = "GeneScoreMatrix").

A boolean value indicating whether a log2 transformation should be performed on the values from colorBy.

The weights to be used for imputing numerical values for each cell as a linear combination of other cells' values. See addImputationWeights() and getImutationWeights() for more information.

The name of a custom palette from ArchRPalettes to use for coloring cells.

A number indicating the size of the points to plot if plotAs is set to "points".

A boolean value that indicates whether the plot should be rasterized. This does not rasterize lines and labels, just the internal portions of the plot.

If this is not NULL, a quantile cut is performed to threshold the top and bottom of the distribution of numerical values. This prevents skewed color scales caused by strong outliers. The format of this should be c(x,y) where x is the lower threshold and y is the upper threshold. For example, quantileCut = c(0.025,0.975) will take the 2.5th percentile and 97.5 percentile of values and set values below/above to the value of the 2.5th and 97.5th percentile values respectively.

The numeric xth quantile of all dots within each individual hexagon will determine the numerical value for coloring to be displayed. This occurs when (i) plotAs is set to "hex" or (ii) plotAs is set to NULL and the values of colorBy are numeric.

The name of a discrete palette from ArchRPalettes for visualizing colorBy in the embedding if a discrete color set is desired.

The name of a continuous palette from ArchRPalettes for visualizing colorBy in the embedding if a continuous color set is desired.

A boolean value that indicates whether to randomize points prior to plotting to prevent cells from one cluster being present at the front of the plot.

A boolean value that indicates whether the x and y axis ticks and labels should be plotted.

The base font size to use in the plot.

A boolean value that indicates whether to add a smoothed arrow in the embedding based on the aligned trajectory.

A string that indicates whether points ("points") should be plotted or a hexplot ("hex") should be plotted. By default if colorBy is numeric, then plotAs is set to "hex".

An integer value indicating the smoothing window for creating inferred Arrow overlay on to embedding.

The path to a file to be used for logging ArchR output.

Additional parameters to pass to ggPoint() or ggHex().

**Examples:**

Example 1 (unknown):
```unknown
plotTrajectory.Rd
```

Example 2 (unknown):
```unknown
plotTrajectory(
  ArchRProj = NULL,
  embedding = "UMAP",
  trajectory = "Trajectory",
  colorBy = "colData",
  name = "Trajectory",
  log2Norm = NULL,
  imputeWeights = if (!grepl("coldata", tolower(colorBy[1]))) getImputeWeights(ArchRProj),
  pal = NULL,
  size = 0.2,
  rastr = TRUE,
  quantCut = c(0.01, 0.99),
  quantHex = 0.5,
  discreteSet = NULL,
  continuousSet = NULL,
  randomize = TRUE,
  keepAxis = FALSE,
  baseSize = 6,
  addArrow = TRUE,
  plotAs = NULL,
  smoothWindow = 5,
  logFile = createLogFile("plotTrajectory"),
  ...
)
```

Example 3 (r):
```r
plotTrajectory(
  ArchRProj = NULL,
  embedding = "UMAP",
  trajectory = "Trajectory",
  colorBy = "colData",
  name = "Trajectory",
  log2Norm = NULL,
  imputeWeights = if (!grepl("coldata", tolower(colorBy[1]))) getImputeWeights(ArchRProj),
  pal = NULL,
  size = 0.2,
  rastr = TRUE,
  quantCut = c(0.01, 0.99),
  quantHex = 0.5,
  discreteSet = NULL,
  continuousSet = NULL,
  randomize = TRUE,
  keepAxis = FALSE,
  baseSize = 6,
  addArrow = TRUE,
  plotAs = NULL,
  smoothWindow = 5,
  logFile = createLogFile("plotTrajectory"),
  ...
)
```

Example 4 (r):
```r
plotTrajectory(
  ArchRProj = NULL,
  embedding = "UMAP",
  trajectory = "Trajectory",
  colorBy = "colData",
  name = "Trajectory",
  log2Norm = NULL,
  imputeWeights = if (!grepl("coldata", tolower(colorBy[1]))) getImputeWeights(ArchRProj),
  pal = NULL,
  size = 0.2,
  rastr = TRUE,
  quantCut = c(0.01, 0.99),
  quantHex = 0.5,
  discreteSet = NULL,
  continuousSet = NULL,
  randomize = TRUE,
  keepAxis = FALSE,
  baseSize = 6,
  addArrow = TRUE,
  plotAs = NULL,
  smoothWindow = 5,
  logFile = createLogFile("plotTrajectory"),
  ...
)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
addEmbedding()
```

Example 7 (unknown):
```unknown
cellColData
```

Example 8 (unknown):
```unknown
addTrajectory()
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
getCellcoldata()
```

Example 12 (unknown):
```unknown
getFeatures(ArchRProj, useMatrix = "GeneScoreMatrix")
```

Example 13 (unknown):
```unknown
addImputationWeights()
```

Example 14 (unknown):
```unknown
getImutationWeights()
```

Example 15 (unknown):
```unknown
ArchRPalettes
```

Example 16 (unknown):
```unknown
ArchRPalettes
```

Example 17 (unknown):
```unknown
ArchRPalettes
```

Example 18 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)

#Plot Trajectory
p <- plotTrajectory(proj, smoothWindow = 20)

#PDF
plotPDF(p, name = "Trajcetory", ArchRProj = proj)
```

Example 19 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)

#Plot Trajectory
p <- plotTrajectory(proj, smoothWindow = 20)

#PDF
plotPDF(p, name = "Trajcetory", ArchRProj = proj)
```

Example 20 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

#Add Trajectory
proj <- addTrajectory(proj, trajectory = c("C1", "C2", "C3"), embedding = "UMAP", force = TRUE)

#Plot Trajectory
p <- plotTrajectory(proj, smoothWindow = 20)

#PDF
plotPDF(p, name = "Trajcetory", ArchRProj = proj)
```

---
