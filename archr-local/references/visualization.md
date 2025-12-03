# Archr-Local - Visualization

**Pages:** 15

---

## A ggplot-based Hexplot wrapper function summary of points in a standardized manner

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_ggHex.html

**Contents:**
- A ggplot-based Hexplot wrapper function summary of points in a standardized manner
- Arguments
- Examples

This function will plot x,y coordinate values summarized in hexagons in a standardized manner

A numeric vector containing the x-axis values for each point.

A numeric vector containing the y-axis values for each point.

A numeric/categorical vector containing coloring information for each point.

A custom continuous palette from ArchRPalettes for coloration of hexes.

The number of bins to be used for plotting the hexplot. bins indicates the total number of hexagons that will fit within the surface area of the plot.

A numeric vector of two values indicating the lower and upper bounds of the x-axis on the plot.

A numeric vector of two values indicating the lower and upper bounds of the y-axis on the plot.

A numeric value indicating the fraction to extend the x-axis and y-axis beyond the maximum and minimum values if xlim and ylim are not provided. For example, 0.05 will extend the x-axis and y-axis by 5 percent on each end.

The label to plot for the x-axis.

The label to plot for the y-axis.

The title of the plot.

The label to use for the legend corresponding to color.

The base font size (in points) to use in the plot.

The aspect ratio of the x and y axes on the plot.

The function to use for summarizing data into hexagons. Typically "mean" or something similar.

If this is not null, a quantile cut is performed to threshold the top and bottom of the distribution of values. This prevents skewed color scales caused by strong outliers. The format of this should be c(a,b) where a is the upper threshold and b is the lower threshold. For example, hexCut = c(0.025,0.975) will take the top and bottom 2.5 percent of values and set them to the value of the 97.5th and 2.5th percentile values respectively.

A boolean value indicating whether individual points should be shown on the hexplot.

Additional params for plotting

**Examples:**

Example 1 (unknown):
```unknown
ggHex(
  x = NULL,
  y = NULL,
  color = NULL,
  pal = paletteContinuous(set = "solarExtra"),
  bins = 200,
  xlim = NULL,
  ylim = NULL,
  extend = 0.05,
  xlabel = "x",
  ylabel = "y",
  title = "",
  colorTitle = "values",
  baseSize = 6,
  ratioYX = 1,
  FUN = "median",
  hexCut = c(0.02, 0.98),
  addPoints = FALSE,
  ...
)
```

Example 2 (r):
```r
ggHex(
  x = NULL,
  y = NULL,
  color = NULL,
  pal = paletteContinuous(set = "solarExtra"),
  bins = 200,
  xlim = NULL,
  ylim = NULL,
  extend = 0.05,
  xlabel = "x",
  ylabel = "y",
  title = "",
  colorTitle = "values",
  baseSize = 6,
  ratioYX = 1,
  FUN = "median",
  hexCut = c(0.02, 0.98),
  addPoints = FALSE,
  ...
)
```

Example 3 (r):
```r
ggHex(
  x = NULL,
  y = NULL,
  color = NULL,
  pal = paletteContinuous(set = "solarExtra"),
  bins = 200,
  xlim = NULL,
  ylim = NULL,
  extend = 0.05,
  xlabel = "x",
  ylabel = "y",
  title = "",
  colorTitle = "values",
  baseSize = 6,
  ratioYX = 1,
  FUN = "median",
  hexCut = c(0.02, 0.98),
  addPoints = FALSE,
  ...
)
```

Example 4 (unknown):
```unknown
ArchRPalettes
```

Example 5 (unknown):
```unknown
# Create Random Data
m <- data.frame(matrix(rnorm(300, 2),ncol=3))

# Plot
p <- ggHex(x = m[,1], y = m[,2], color = m[,3])

# To PDF
pdf("test.pdf", width = 4, height = 4)
p
dev.off()
```

Example 6 (r):
```r
# Create Random Data
m <- data.frame(matrix(rnorm(300, 2),ncol=3))

# Plot
p <- ggHex(x = m[,1], y = m[,2], color = m[,3])

# To PDF
pdf("test.pdf", width = 4, height = 4)
p
dev.off()
```

Example 7 (r):
```r
# Create Random Data
m <- data.frame(matrix(rnorm(300, 2),ncol=3))

# Plot
p <- ggHex(x = m[,1], y = m[,2], color = m[,3])

# To PDF
pdf("test.pdf", width = 4, height = 4)
p
dev.off()
```

---

## List of color palettes that can be used in plots

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_ArchRPalettes.html

**Contents:**
- List of color palettes that can be used in plots
- Format

A collection of some original and some borrowed color palettes to provide appealing color aesthetics for plots in ArchR

An object of class list of length 30.

**Examples:**

Example 1 (unknown):
```unknown
ArchRPalettes.Rd
```

Example 2 (unknown):
```unknown
ArchRPalettes
```

Example 3 (r):
```r
ArchRPalettes
```

Example 4 (r):
```r
ArchRPalettes
```

---

## ggplot2 default theme for ArchR

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_theme_ArchR.html

**Contents:**
- ggplot2 default theme for ArchR
- Arguments
- Examples

This function returns a ggplot2 theme that is black borded with black font.

The color to be used for text, lines, ticks, etc for the plot.

The font default family to be used for the plot.

The base font size (in points) to use in the plot.

The base line width (in points) to be used throughout the plot.

The base line width (in points) to use for rectangular boxes throughout the plot.

The width in centimeters of the whitespace margin around the plot.

The location to put the legend. Valid options are "bottom", "top", "left", and "right.

The base text size (in points) for the legend text.

The length in centimeters to be used for the axis ticks.

A boolean value indicating whether the x-axis text should be rotated 90 degrees counterclockwise.

A boolean value indicating whether the y-axis text should be rotated 90 degrees counterclockwise.

**Examples:**

Example 1 (unknown):
```unknown
theme_ArchR.Rd
```

Example 2 (unknown):
```unknown
theme_ArchR(
  color = "black",
  textFamily = "sans",
  baseSize = 10,
  baseLineSize = 0.5,
  baseRectSize = 0.5,
  plotMarginCm = 1,
  legendPosition = "bottom",
  legendTextSize = 5,
  axisTickCm = 0.1,
  xText90 = FALSE,
  yText90 = FALSE
)
```

Example 3 (r):
```r
theme_ArchR(
  color = "black",
  textFamily = "sans",
  baseSize = 10,
  baseLineSize = 0.5,
  baseRectSize = 0.5,
  plotMarginCm = 1,
  legendPosition = "bottom",
  legendTextSize = 5,
  axisTickCm = 0.1,
  xText90 = FALSE,
  yText90 = FALSE
)
```

Example 4 (r):
```r
theme_ArchR(
  color = "black",
  textFamily = "sans",
  baseSize = 10,
  baseLineSize = 0.5,
  baseRectSize = 0.5,
  plotMarginCm = 1,
  legendPosition = "bottom",
  legendTextSize = 5,
  axisTickCm = 0.1,
  xText90 = FALSE,
  yText90 = FALSE
)
```

Example 5 (unknown):
```unknown
# Create Random Data
m <- data.frame(x=matrix(rnorm(10, 2),ncol=1))
m$color <- sample(c("A", "B"), 10, replace = TRUE)

# Plot
p <- ggGroup(x = m$color, y = m$x) + theme_ArchR()

# To PDF
pdf("test.pdf", width = 4, height = 7)
p
dev.off()
```

Example 6 (r):
```r
# Create Random Data
m <- data.frame(x=matrix(rnorm(10, 2),ncol=1))
m$color <- sample(c("A", "B"), 10, replace = TRUE)

# Plot
p <- ggGroup(x = m$color, y = m$x) + theme_ArchR()

# To PDF
pdf("test.pdf", width = 4, height = 7)
p
dev.off()
```

Example 7 (r):
```r
# Create Random Data
m <- data.frame(x=matrix(rnorm(10, 2),ncol=1))
m$color <- sample(c("A", "B"), 10, replace = TRUE)

# Plot
p <- ggGroup(x = m$color, y = m$x) + theme_ArchR()

# To PDF
pdf("test.pdf", width = 4, height = 7)
p
dev.off()
```

---

## Plot Footprints

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_plotFootprints.html

**Contents:**
- Plot Footprints
- Arguments
- Examples

This function will get footprints for all samples in a given ArchRProject or a properly-formatted Summarized Experiment

A summarized experiment object containing information on footprints returned by the getFootprints() function.

A character vector containing the names of the transcription factors to be plotted. These should match colnames of seFoot.

The name of a custom palette from ArchRPalettes to use for plotting the lines corresponding to the footprints.

The number of basepairs from the position center (+/-) to consider as the flank.

The number of basepairs to consider at the edge of the flank region (+/-) to be used for footprint normalization.

The name of the normalization method to use to normalize the footprint relative to the Tn5 insertion bias. Options include "none", "subtract", "divide". "Subtract" means subtracting the normalized Tn5 Bias. "Divide" means dividing the normalized Tn5 Bias.

The size in basepairs of the sliding window to be used for smoothing of the footprint signal.

A numeric specifying the baseSize of font in the plots.

A boolean value indicating whether or not the footprints should be plotted (TRUE) or returned as grob objects (FALSE).

An ArchRProject object to be used for plotting directory in getOutputDirectory. If no ArchRProj is supplied, then plots will be stored in a directory called "Plots" in the current working directory.

A string indicating the name/prefix of the file to be used for output plots.

The height in inches to be used for the output PDF file.

The width in inches to be used for the output PDF file.

A boolean variable that determines whether to add the date of creation to end of the PDF file name. This is useful for preventing overwritting of old plots.

If many footprints are requested when plot = FALSE, please set force = TRUE. This prevents large amount of footprint plots stored as an object.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
plotFootprints.Rd
```

Example 2 (unknown):
```unknown
plotFootprints(
  seFoot = NULL,
  names = NULL,
  pal = NULL,
  flank = 250,
  flankNorm = 50,
  normMethod = "Subtract",
  smoothWindow = NULL,
  baseSize = 6,
  plot = TRUE,
  ArchRProj = NULL,
  plotName = paste0("Plot-Footprints-", normMethod),
  height = 6,
  width = 4,
  addDOC = TRUE,
  force = FALSE,
  logFile = createLogFile("plotFootprints")
)
```

Example 3 (r):
```r
plotFootprints(
  seFoot = NULL,
  names = NULL,
  pal = NULL,
  flank = 250,
  flankNorm = 50,
  normMethod = "Subtract",
  smoothWindow = NULL,
  baseSize = 6,
  plot = TRUE,
  ArchRProj = NULL,
  plotName = paste0("Plot-Footprints-", normMethod),
  height = 6,
  width = 4,
  addDOC = TRUE,
  force = FALSE,
  logFile = createLogFile("plotFootprints")
)
```

Example 4 (r):
```r
plotFootprints(
  seFoot = NULL,
  names = NULL,
  pal = NULL,
  flank = 250,
  flankNorm = 50,
  normMethod = "Subtract",
  smoothWindow = NULL,
  baseSize = 6,
  plot = TRUE,
  ArchRProj = NULL,
  plotName = paste0("Plot-Footprints-", normMethod),
  height = 6,
  width = 4,
  addDOC = TRUE,
  force = FALSE,
  logFile = createLogFile("plotFootprints")
)
```

Example 5 (unknown):
```unknown
getFootprints()
```

Example 6 (unknown):
```unknown
ArchRPalettes
```

Example 7 (unknown):
```unknown
ArchRProject
```

Example 8 (unknown):
```unknown
getOutputDirectory
```

Example 9 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Get Motif Positions
positions <- getPositions(proj)

# Get Footprints
seFoot <- getFootprints(ArchRProj = proj, positions = positions, groupBy = "Clusters", minCells = 10)

# Plot Footprints
plotFootprints(seFoot, smoothWindow = 11)
```

Example 10 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Motif Positions
positions <- getPositions(proj)

# Get Footprints
seFoot <- getFootprints(ArchRProj = proj, positions = positions, groupBy = "Clusters", minCells = 10)

# Plot Footprints
plotFootprints(seFoot, smoothWindow = 11)
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Get Motif Positions
positions <- getPositions(proj)

# Get Footprints
seFoot <- getFootprints(ArchRProj = proj, positions = positions, groupBy = "Clusters", minCells = 10)

# Plot Footprints
plotFootprints(seFoot, smoothWindow = 11)
```

---

## A ggplot-based ridge/violin plot wrapper function

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_ggGroup.html

**Contents:**
- A ggplot-based ridge/violin plot wrapper function
- Arguments
- Examples

This function is a wrapper around ggplot geom_density_ridges or geom_violin to allow for plotting group distribution plots in ArchR.

A character vector containing the categorical x-axis values for each y-axis value.

A numeric vector containing the y-axis values for each point.

The label to plot for the x-axis.

The label to plot for the y-axis.

A character vector indicating a custom order for plotting x-axis categorical values. Should contain all possible values of x in the desired order.

A boolean indicating whether to sort groups based on the average value of the group.

The line width for boxplot/summary lines.

The base font size (in points) to use in the plot.

A numeric indicating the relative size for each ridge in the ridgeplot.

The aspect ratio of the x and y axes on the plot.

A number indicating the transparency to use for each point. See ggplot2 for more details.

The title of the plot.

A named custom palette (see paletteDiscrete() and ArchRPalettes) for discrete coloring.

A boolean indicating whether to add a boxplot to the plot if plotAs="violin".

A string indicating how the groups should be plotted. Acceptable values are "ridges" (for a ggrides-style plot) or "violin" (for a violin plot).

Additional parameters to pass to ggplot2 for plotting.

**Examples:**

Example 1 (unknown):
```unknown
ggGroup(
  x = NULL,
  y = NULL,
  xlabel = NULL,
  ylabel = NULL,
  groupOrder = NULL,
  groupSort = FALSE,
  size = 1,
  baseSize = 10,
  ridgeScale = 1,
  ratioYX = NULL,
  alpha = 1,
  title = "",
  pal = paletteDiscrete(values = x, set = "stallion"),
  addBoxPlot = TRUE,
  plotAs = "ridges",
  ...
)
```

Example 2 (r):
```r
ggGroup(
  x = NULL,
  y = NULL,
  xlabel = NULL,
  ylabel = NULL,
  groupOrder = NULL,
  groupSort = FALSE,
  size = 1,
  baseSize = 10,
  ridgeScale = 1,
  ratioYX = NULL,
  alpha = 1,
  title = "",
  pal = paletteDiscrete(values = x, set = "stallion"),
  addBoxPlot = TRUE,
  plotAs = "ridges",
  ...
)
```

Example 3 (r):
```r
ggGroup(
  x = NULL,
  y = NULL,
  xlabel = NULL,
  ylabel = NULL,
  groupOrder = NULL,
  groupSort = FALSE,
  size = 1,
  baseSize = 10,
  ridgeScale = 1,
  ratioYX = NULL,
  alpha = 1,
  title = "",
  pal = paletteDiscrete(values = x, set = "stallion"),
  addBoxPlot = TRUE,
  plotAs = "ridges",
  ...
)
```

Example 4 (unknown):
```unknown
paletteDiscrete()
```

Example 5 (unknown):
```unknown
ArchRPalettes
```

Example 6 (unknown):
```unknown
plotAs="violin"
```

Example 7 (unknown):
```unknown
# Create Random Data
m <- data.frame(x=matrix(rnorm(10, 2),ncol=1))
m$color <- sample(c("A", "B"), 10, replace = TRUE)

# Plot
p <- ggGroup(x = m$color, y = m$x)

# To PDF
pdf("test.pdf", width = 4, height = 4)
p
dev.off()
```

Example 8 (r):
```r
# Create Random Data
m <- data.frame(x=matrix(rnorm(10, 2),ncol=1))
m$color <- sample(c("A", "B"), 10, replace = TRUE)

# Plot
p <- ggGroup(x = m$color, y = m$x)

# To PDF
pdf("test.pdf", width = 4, height = 4)
p
dev.off()
```

Example 9 (r):
```r
# Create Random Data
m <- data.frame(x=matrix(rnorm(10, 2),ncol=1))
m$color <- sample(c("A", "B"), 10, replace = TRUE)

# Plot
p <- ggGroup(x = m$color, y = m$x)

# To PDF
pdf("test.pdf", width = 4, height = 4)
p
dev.off()
```

---

## Plot the fragment size distribution for each sample

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_plotFragmentSizes.html

**Contents:**
- Plot the fragment size distribution for each sample
- Arguments
- Examples

This function will plot a fragment size distribution for each sample. Only cells in the ArchRProject are used when making this plot.

An ArchRProject object.

The name of the column in cellColData to use for grouping cells together for summarizing.

A GRanges object of the chromosome lengths. See getChromSizes for more info.

The maximum fragment size (in basepairs) to be included when plotting the fragment size distribution.

A color palette representing the groups from groupBy in fragment size plot.

A boolean value that indicates whether to return a data.frame containing the plot information instead of plotting the fragment size distribution.

An integer specifying the number of threads to use for calculation. By default this uses the number of threads set by addArchRThreads().

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
plotFragmentSizes.Rd
```

Example 2 (unknown):
```unknown
ArchRProject
```

Example 3 (unknown):
```unknown
plotFragmentSizes(
  ArchRProj = NULL,
  groupBy = "Sample",
  chromSizes = getChromSizes(ArchRProj),
  maxSize = 750,
  pal = NULL,
  returnDF = FALSE,
  threads = getArchRThreads(),
  logFile = createLogFile("plotFragmentSizes")
)
```

Example 4 (r):
```r
plotFragmentSizes(
  ArchRProj = NULL,
  groupBy = "Sample",
  chromSizes = getChromSizes(ArchRProj),
  maxSize = 750,
  pal = NULL,
  returnDF = FALSE,
  threads = getArchRThreads(),
  logFile = createLogFile("plotFragmentSizes")
)
```

Example 5 (r):
```r
plotFragmentSizes(
  ArchRProj = NULL,
  groupBy = "Sample",
  chromSizes = getChromSizes(ArchRProj),
  maxSize = 750,
  pal = NULL,
  returnDF = FALSE,
  threads = getArchRThreads(),
  logFile = createLogFile("plotFragmentSizes")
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
addArchRThreads()
```

Example 10 (unknown):
```unknown
# Get Test ArchR Project
proj <- getTestProject()

# Plot Frag Sizes
p <- plotFragmentSizes(proj, groupBy = "Clusters")

# PDF
plotPDF(p, name = "Frag-Sizes", ArchRProj = proj)
```

Example 11 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Plot Frag Sizes
p <- plotFragmentSizes(proj, groupBy = "Clusters")

# PDF
plotPDF(p, name = "Frag-Sizes", ArchRProj = proj)
```

Example 12 (r):
```r
# Get Test ArchR Project
proj <- getTestProject()

# Plot Frag Sizes
p <- plotFragmentSizes(proj, groupBy = "Clusters")

# PDF
plotPDF(p, name = "Frag-Sizes", ArchRProj = proj)
```

---

## Plot a Heatmap of Identified Marker Features

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_plotMarkerHeatmap.html

**Contents:**
- Plot a Heatmap of Identified Marker Features
- Arguments
- Examples

This function will plot a heatmap of the results from markerFeatures

A SummarizedExperiment object returned by getMarkerFeatures().

A valid-syntax logical statement that defines which marker features from seMarker will be plotted in the heatmap. cutoff can contain any of the assayNames from seMarker.

A boolean value indicating whether a log2 transformation should be performed on the values in seMarker prior to plotting. Should be set to TRUE for counts-based assays (but not assays like "DeviationsMatrix"). This only applies if plotLog2FC = FALSE.

Each column in the assay Mean from seMarker will be normalized to a column sum designated by scaleTo prior to log2 normalization. If log2Norm = FALSE this option has no effect.

A boolean value that indicates whether the heatmap should display row-wise z-scores instead of raw values.

A boolean value that indicates whether the log2(fold change) values should be plotted on the heatmap or not. If TRUE, the log2(fold change) value (stored in the assay of seMarker labeled "Log2FC") is plotted. If FALSE, the mean value (stored in the assay of seMarker labeled "Mean") is plotted instead, with optional log normalization based on the log2Norm parameter.

A numeric vector of two numbers that represent the lower and upper limits of the heatmap color scheme.

A character vector or string that indicates the rownames or a specific pattern that identifies rownames from seMarker to be excluded from the heatmap.

A custom continuous palette from ArchRPalettes (see paletteContinuous()) used to override the default continuous palette for the heatmap.

A boolean value that indicates whether a binary sorting algorithm should be used for fast clustering of heatmap rows.

A boolean value that indicates whether the columns of the marker heatmap should be clustered.

A vector of rownames from seMarker to use for subsetting of seMarker to only plot specific features on the heatmap. Note that these rownames are expected to be integers that come from rownames(rowData(seMarker)). If this parameter is used for subsetting, then the values provided to cutOff are effectively ignored.

A character vector listing the rownames of seMarker that should be labeled on the side of the heatmap.

An integer value that indicates how many of the top n features for each column in seMarker should be labeled on the side of the heatmap. To remove all feature labels, set nLabel = 0.

If provided seMarker is from "GeneScoreMatrix" print the top n genes for each group based on how uniquely up-regulated the gene is.

A boolean value that indicates whether all rows should be labeled on the side of the heatmap.

A boolean value that indicates whether the final heatmap matrix should be returned in lieu of plotting the actual heatmap.

A boolean value that indicates whether the heatmap should be transposed prior to plotting or returning.

A boolean value that indicates whether the heatmap will display the features with the lowest log2(fold change). In this case, the heatmap will display features that are specifically lower in the given cell group compared to all other cell groups. Additionally, the color palette is inverted for visualization. This is useful when looking for down-regulated markers (log2(fold change) < 0) instead of up-regulated markers (log2(fold change) > 0).

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
plotMarkerHeatmap.Rd
```

Example 2 (unknown):
```unknown
plotMarkerHeatmap(
  seMarker = NULL,
  cutOff = "FDR <= 0.01 & Log2FC >= 0.5",
  log2Norm = TRUE,
  scaleTo = 10^4,
  scaleRows = TRUE,
  plotLog2FC = FALSE,
  limits = c(-2, 2),
  grepExclude = NULL,
  pal = NULL,
  binaryClusterRows = TRUE,
  clusterCols = TRUE,
  subsetMarkers = NULL,
  labelMarkers = NULL,
  nLabel = 15,
  nPrint = 15,
  labelRows = FALSE,
  returnMatrix = FALSE,
  transpose = FALSE,
  invert = FALSE,
  logFile = createLogFile("plotMarkerHeatmap")
)
```

Example 3 (r):
```r
plotMarkerHeatmap(
  seMarker = NULL,
  cutOff = "FDR <= 0.01 & Log2FC >= 0.5",
  log2Norm = TRUE,
  scaleTo = 10^4,
  scaleRows = TRUE,
  plotLog2FC = FALSE,
  limits = c(-2, 2),
  grepExclude = NULL,
  pal = NULL,
  binaryClusterRows = TRUE,
  clusterCols = TRUE,
  subsetMarkers = NULL,
  labelMarkers = NULL,
  nLabel = 15,
  nPrint = 15,
  labelRows = FALSE,
  returnMatrix = FALSE,
  transpose = FALSE,
  invert = FALSE,
  logFile = createLogFile("plotMarkerHeatmap")
)
```

Example 4 (r):
```r
plotMarkerHeatmap(
  seMarker = NULL,
  cutOff = "FDR <= 0.01 & Log2FC >= 0.5",
  log2Norm = TRUE,
  scaleTo = 10^4,
  scaleRows = TRUE,
  plotLog2FC = FALSE,
  limits = c(-2, 2),
  grepExclude = NULL,
  pal = NULL,
  binaryClusterRows = TRUE,
  clusterCols = TRUE,
  subsetMarkers = NULL,
  labelMarkers = NULL,
  nLabel = 15,
  nPrint = 15,
  labelRows = FALSE,
  returnMatrix = FALSE,
  transpose = FALSE,
  invert = FALSE,
  logFile = createLogFile("plotMarkerHeatmap")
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
plotLog2FC = FALSE
```

Example 8 (unknown):
```unknown
log2Norm = FALSE
```

Example 9 (unknown):
```unknown
log2(fold change)
```

Example 10 (unknown):
```unknown
log2(fold change)
```

Example 11 (unknown):
```unknown
ArchRPalettes
```

Example 12 (unknown):
```unknown
paletteContinuous()
```

Example 13 (unknown):
```unknown
rownames(rowData(seMarker))
```

Example 14 (unknown):
```unknown
log2(fold change)
```

Example 15 (unknown):
```unknown
log2(fold change) < 0
```

Example 16 (unknown):
```unknown
log2(fold change) > 0
```

Example 17 (unknown):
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

#Plot Markers
p <- plotMarkerHeatmap(seMarker)

#PDF
plotPDF(p, name = "Marker-Heatmap", ArchRProj = proj)
```

Example 18 (r):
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

#Plot Markers
p <- plotMarkerHeatmap(seMarker)

#PDF
plotPDF(p, name = "Marker-Heatmap", ArchRProj = proj)
```

Example 19 (r):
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

#Plot Markers
p <- plotMarkerHeatmap(seMarker)

#PDF
plotPDF(p, name = "Marker-Heatmap", ArchRProj = proj)
```

---

## Align ggplot plots vertically or horizontally

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_ggAlignPlots.html

**Contents:**
- Align ggplot plots vertically or horizontally
- Arguments
- Examples

This function aligns ggplots vertically or horizontally

All additional arguments will be interpreted as ggplot2 plot objects and used if and only if plotList is NULL

A list of ggplot2 plot objects to be aligned.

A numeric vector or list of values indicating the relative size for each of the objects in plotList or supplied in .... If the plot is supplied in ... the order is the same as the input in this function. If set to NULL all plots will be evenly distributed.

A string indicating wheter vertical ("v") or horizontal ("h") alignment should be used for the multi-plot layout.

A boolean value indicating whether to draw the plot(s) (TRUE) or return a graphical object (FALSE).

**Examples:**

Example 1 (unknown):
```unknown
ggAlignPlots.Rd
```

Example 2 (unknown):
```unknown
ggAlignPlots(..., plotList = NULL, sizes = NULL, type = "v", draw = TRUE)
```

Example 3 (r):
```r
ggAlignPlots(..., plotList = NULL, sizes = NULL, type = "v", draw = TRUE)
```

Example 4 (r):
```r
ggAlignPlots(..., plotList = NULL, sizes = NULL, type = "v", draw = TRUE)
```

Example 5 (unknown):
```unknown
# Create Random Data
m <- data.frame(x=matrix(rnorm(10, 2),ncol=1))
m$color <- sample(c("A", "B"), 10, replace = TRUE)

# Plot
p <- ggGroup(x = m$color, y = m$x)

# To PDF
pdf("test.pdf", width = 4, height = 7)
ggAlignPlots(p, p)
dev.off()
```

Example 6 (r):
```r
# Create Random Data
m <- data.frame(x=matrix(rnorm(10, 2),ncol=1))
m$color <- sample(c("A", "B"), 10, replace = TRUE)

# Plot
p <- ggGroup(x = m$color, y = m$x)

# To PDF
pdf("test.pdf", width = 4, height = 7)
ggAlignPlots(p, p)
dev.off()
```

Example 7 (r):
```r
# Create Random Data
m <- data.frame(x=matrix(rnorm(10, 2),ncol=1))
m$color <- sample(c("A", "B"), 10, replace = TRUE)

# Plot
p <- ggGroup(x = m$color, y = m$x)

# To PDF
pdf("test.pdf", width = 4, height = 7)
ggAlignPlots(p, p)
dev.off()
```

---

## Visualize Groups from ArchR Project

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_plotGroups.html

**Contents:**
- Visualize Groups from ArchR Project
- Arguments
- Examples

This function will group, summarize and then plot data from an ArchRProject for visual comparison.

An ArchRProject object.

The name of the column in cellColData to use for grouping cells together for summarizing and plotting.

A string indicating whether the numeric values to be used in the violin plot should be from a column in cellColData ("cellColData") or from a data matrix in the ArrowFiles (i.e. "GeneScoreMatrix", "MotifMatrix", "PeakMatrix").

The name of the column in cellColData or the featureName/rowname of the data matrix to be used for plotting. For example if colorBy is "cellColData" then name refers to a column name in the cellcoldata (see getCellcoldata()). If colorBy is "GeneScoreMatrix" then name refers to a gene name which can be listed by getFeatures(ArchRProj, useMatrix = "GeneScoreMatrix").

The weights to be used for imputing numerical values for each cell as a linear combination of other cells values. See addImputationWeights() and getImutationWeights() for more information.

The maximum cells to consider when making the plot.

If this is not null, a quantile cut is performed to threshold the top and bottom of the distribution of values. This prevents skewed color scales caused by strong outliers. The format of this should be c(a,b) where a is the upper threshold and b is the lower threshold. For example, quantCut = c(0.025,0.975) will take the top and bottom 2.5 percent of values and set them to the value of the 97.5th and 2.5th percentile values respectively.

A boolean value indicating whether a log2 transformation should be performed on the values (if continuous) in plotting.

A custom palette (see paletteDiscrete or ArchRPalettes) used to override discreteSet/continuousSet for coloring vector.

The name of a discrete palette from ArchRPalettes for visualizing colorBy if a discrete color set is desired.

A vector of two numeric values indicating the lower and upper bounds of the y-axis on the plot.

The numeric size of the points to be plotted.

The base font size to use in the plot.

The aspect ratio of the x and y axes on the plot.

The scale factor for the relative heights of each ridge when making a ridgeplot with ggridges.

A string that indicates whether a rigdge plot ("ridges") should be plotted or a violin plot ("violin") should be plotted.

The number of threads to be used for parallel computing.

Additional parameters to pass to ggGroup().

**Examples:**

Example 1 (unknown):
```unknown
plotGroups.Rd
```

Example 2 (unknown):
```unknown
plotGroups(
  ArchRProj = NULL,
  groupBy = "Sample",
  colorBy = "colData",
  name = "TSSEnrichment",
  imputeWeights = if (!grepl("coldata", tolower(colorBy[1]))) getImputeWeights(ArchRProj),
  maxCells = 1000,
  quantCut = c(0.002, 0.998),
  log2Norm = NULL,
  pal = NULL,
  discreteSet = "stallion",
  ylim = NULL,
  size = 0.5,
  baseSize = 6,
  ratioYX = NULL,
  ridgeScale = 2,
  plotAs = "ridges",
  threads = getArchRThreads(),
  ...
)
```

Example 3 (r):
```r
plotGroups(
  ArchRProj = NULL,
  groupBy = "Sample",
  colorBy = "colData",
  name = "TSSEnrichment",
  imputeWeights = if (!grepl("coldata", tolower(colorBy[1]))) getImputeWeights(ArchRProj),
  maxCells = 1000,
  quantCut = c(0.002, 0.998),
  log2Norm = NULL,
  pal = NULL,
  discreteSet = "stallion",
  ylim = NULL,
  size = 0.5,
  baseSize = 6,
  ratioYX = NULL,
  ridgeScale = 2,
  plotAs = "ridges",
  threads = getArchRThreads(),
  ...
)
```

Example 4 (r):
```r
plotGroups(
  ArchRProj = NULL,
  groupBy = "Sample",
  colorBy = "colData",
  name = "TSSEnrichment",
  imputeWeights = if (!grepl("coldata", tolower(colorBy[1]))) getImputeWeights(ArchRProj),
  maxCells = 1000,
  quantCut = c(0.002, 0.998),
  log2Norm = NULL,
  pal = NULL,
  discreteSet = "stallion",
  ylim = NULL,
  size = 0.5,
  baseSize = 6,
  ratioYX = NULL,
  ridgeScale = 2,
  plotAs = "ridges",
  threads = getArchRThreads(),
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
cellColData
```

Example 8 (unknown):
```unknown
cellColData
```

Example 9 (unknown):
```unknown
getCellcoldata()
```

Example 10 (unknown):
```unknown
getFeatures(ArchRProj, useMatrix = "GeneScoreMatrix")
```

Example 11 (unknown):
```unknown
addImputationWeights()
```

Example 12 (unknown):
```unknown
getImutationWeights()
```

Example 13 (unknown):
```unknown
paletteDiscrete
```

Example 14 (unknown):
```unknown
ArchRPalettes
```

Example 15 (unknown):
```unknown
ArchRPalettes
```

Example 16 (unknown):
```unknown
#Get Test Project
proj <- getTestProject()

#Plot Groups
p <- plotGroups(proj, groupBy = "Clusters", colorBy = "colData", name = "TSSEnrichment", plotAs = "violin", alpha = 0.5)

#PDF
plotPDF(p, name = "Clusters-TSS", ArchRProj = proj)
```

Example 17 (r):
```r
#Get Test Project
proj <- getTestProject()

#Plot Groups
p <- plotGroups(proj, groupBy = "Clusters", colorBy = "colData", name = "TSSEnrichment", plotAs = "violin", alpha = 0.5)

#PDF
plotPDF(p, name = "Clusters-TSS", ArchRProj = proj)
```

Example 18 (r):
```r
#Get Test Project
proj <- getTestProject()

#Plot Groups
p <- plotGroups(proj, groupBy = "Clusters", colorBy = "colData", name = "TSSEnrichment", plotAs = "violin", alpha = 0.5)

#PDF
plotPDF(p, name = "Clusters-TSS", ArchRProj = proj)
```

---

## Launch ArchR Genome Browser

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_ArchRBrowser.html

**Contents:**
- Launch ArchR Genome Browser
- Arguments
- Examples

This function will open an interactive shiny session in style of a browser track. It allows for normalization of the signal which enables direct comparison across samples. Note that the genes displayed in this browser are derived from your geneAnnotation (i.e. the BSgenome object you used) so they may not match other online genome browsers that use different gene annotations.

An ArchRProject object.

A GRanges object containing the "features" to be plotted via the "featureTrack". This should be thought of as a bed track. i.e. the set of peaks obtained using getPeakSet(ArchRProj)).

A GRanges object containing the "loops" to be plotted via the "loopTrack". This GRanges object start represents the center position of one loop anchor and the end represents the center position of another loop anchor. A "loopTrack" draws an arc between two genomic regions that show some type of interaction. This type of track can be used to display chromosome conformation capture data or co-accessibility links obtained using getCoAccessibility().

The name of a column in cellColData to use to identify samples. In most cases, this parameter should be left as NULL and you should only use this parameter if you do not want to use the default sample labels stored in cellColData$Sample. However, if your individual Arrow files do not map to individual samples, then you should set this parameter to accurately identify your samples. This is the case in (for example) multiplexing applications where cells from different biological samples are mixed into the same reaction and demultiplexed based on a lipid barcode or genotype.

The minimum number of cells contained within a cell group to allow for this cell group to be plotted. This argument can be used to exclude pseudo-bulk replicates generated from low numbers of cells.

The numeric font size to be used in the plot. This applies to all plot labels.

The numeric line width to be used for plot borders.

The numeric line width to be used for axis tick marks.

The numeric font size to be used in the facets (gray boxes used to provide track labels) of the plot.

The geneAnnotation object to be used for plotting the "geneTrack" object. See createGeneAnnotation() for more info.

A shinytheme from shinythemes for viewing the ArchR Browser. If not installed this will be NULL. To install try devtools::install_github("rstudio/shinythemes").

The number of threads to use for parallel execution.

A boolean value that determines whether standard output should be printed.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
ArchRBrowser.Rd
```

Example 2 (unknown):
```unknown
geneAnnotation
```

Example 3 (unknown):
```unknown
ArchRBrowser(
  ArchRProj = NULL,
  features = getPeakSet(ArchRProj),
  loops = getCoAccessibility(ArchRProj),
  sampleLabels = "Sample",
  minCells = 25,
  baseSize = 10,
  borderWidth = 0.5,
  tickWidth = 0.5,
  facetbaseSize = 12,
  geneAnnotation = getGeneAnnotation(ArchRProj),
  browserTheme = "cosmo",
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("ArchRBrowser")
)
```

Example 4 (r):
```r
ArchRBrowser(
  ArchRProj = NULL,
  features = getPeakSet(ArchRProj),
  loops = getCoAccessibility(ArchRProj),
  sampleLabels = "Sample",
  minCells = 25,
  baseSize = 10,
  borderWidth = 0.5,
  tickWidth = 0.5,
  facetbaseSize = 12,
  geneAnnotation = getGeneAnnotation(ArchRProj),
  browserTheme = "cosmo",
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("ArchRBrowser")
)
```

Example 5 (r):
```r
ArchRBrowser(
  ArchRProj = NULL,
  features = getPeakSet(ArchRProj),
  loops = getCoAccessibility(ArchRProj),
  sampleLabels = "Sample",
  minCells = 25,
  baseSize = 10,
  borderWidth = 0.5,
  tickWidth = 0.5,
  facetbaseSize = 12,
  geneAnnotation = getGeneAnnotation(ArchRProj),
  browserTheme = "cosmo",
  threads = getArchRThreads(),
  verbose = TRUE,
  logFile = createLogFile("ArchRBrowser")
)
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
getPeakSet(ArchRProj))
```

Example 8 (unknown):
```unknown
getCoAccessibility()
```

Example 9 (unknown):
```unknown
cellColData
```

Example 10 (unknown):
```unknown
cellColData$Sample
```

Example 11 (unknown):
```unknown
geneAnnotation
```

Example 12 (unknown):
```unknown
createGeneAnnotation()
```

Example 13 (unknown):
```unknown
proj <- getTestProject()

#Launch Browser with `ArchRBrowser(proj)`
```

Example 14 (r):
```r
proj <- getTestProject()

#Launch Browser with `ArchRBrowser(proj)`
```

Example 15 (r):
```r
proj <- getTestProject()

#Launch Browser with `ArchRBrowser(proj)`
```

---

## A ggplot-based one-to-one dot plot wrapper function

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_ggOneToOne.html

**Contents:**
- A ggplot-based one-to-one dot plot wrapper function
- Arguments
- Examples

This function is a wrapper around ggplot geom_point to allow for plotting one-to-one sample comparisons in ArchR.

A numeric vector containing the x-axis values for each point.

A numeric vector containing the y-axis values for each point.

The numeric size of the points to plot.

A number indicating the transparency to use for each point. See ggplot2 for more details.

The label to plot for the x-axis.

The label to plot for the y-axis.

The title of the plot.

The lower limit of the x and y axes as a numeric quantile between 0 and 1.

The upper limit of the x and y axes as a numeric quantile between 0 and 1.

The number of points to plot. When this value is less than the total points, the sample function is used to extract random data points to be plotted.

The number of grid points in each direction to use when computing the kernel with MASS::kde2d().

The quantile that should be represented by the maximum color on the continuous scale designated by pal. Values above densityMax will be thresholded to the maximum color on the color scale.

A numeric value indicating the fraction to extend the x-axis and y-axis beyond the maximum value on either axis. For example, 0.05 will extend the x-axis and y-axis by 5 percent on each end beyond quantile(c(x,y), max) and quantile(c(x,y), min).

The base font size (in points) to use in the plot.

A boolean value that indicates whether the plot should be rasterized. This does not rasterize lines and labels, just the internal portions of the plot.

A custom palette from ArchRPalettes used to display the density of points on the plot.

Additional params to be supplied to ggPoint

**Examples:**

Example 1 (unknown):
```unknown
ggOneToOne.Rd
```

Example 2 (unknown):
```unknown
ggOneToOne(
  x = NULL,
  y = NULL,
  size = 2,
  alpha = 1,
  xlabel = "x",
  ylabel = "y",
  title = "Correlation",
  min = 0.05,
  max = 0.9999,
  nPlot = 100 * 10^3,
  nKernel = 100,
  densityMax = 0.95,
  extend = 0.05,
  baseSize = 6,
  rastr = TRUE,
  pal = paletteContinuous(set = "blueYellow"),
  ...
)
```

Example 3 (r):
```r
ggOneToOne(
  x = NULL,
  y = NULL,
  size = 2,
  alpha = 1,
  xlabel = "x",
  ylabel = "y",
  title = "Correlation",
  min = 0.05,
  max = 0.9999,
  nPlot = 100 * 10^3,
  nKernel = 100,
  densityMax = 0.95,
  extend = 0.05,
  baseSize = 6,
  rastr = TRUE,
  pal = paletteContinuous(set = "blueYellow"),
  ...
)
```

Example 4 (r):
```r
ggOneToOne(
  x = NULL,
  y = NULL,
  size = 2,
  alpha = 1,
  xlabel = "x",
  ylabel = "y",
  title = "Correlation",
  min = 0.05,
  max = 0.9999,
  nPlot = 100 * 10^3,
  nKernel = 100,
  densityMax = 0.95,
  extend = 0.05,
  baseSize = 6,
  rastr = TRUE,
  pal = paletteContinuous(set = "blueYellow"),
  ...
)
```

Example 5 (unknown):
```unknown
MASS::kde2d()
```

Example 6 (unknown):
```unknown
quantile(c(x,y), max)
```

Example 7 (unknown):
```unknown
quantile(c(x,y), min)
```

Example 8 (unknown):
```unknown
ArchRPalettes
```

Example 9 (unknown):
```unknown
# Create Random Data
m <- data.frame(matrix(rnorm(20, 2),ncol=2))

# Plot
p <- ggOneToOne(x = m[,1], y = m[,2])

# To PDF
pdf("test.pdf", width = 4, height = 4)
p
dev.off()
```

Example 10 (r):
```r
# Create Random Data
m <- data.frame(matrix(rnorm(20, 2),ncol=2))

# Plot
p <- ggOneToOne(x = m[,1], y = m[,2])

# To PDF
pdf("test.pdf", width = 4, height = 4)
p
dev.off()
```

Example 11 (r):
```r
# Create Random Data
m <- data.frame(matrix(rnorm(20, 2),ncol=2))

# Plot
p <- ggOneToOne(x = m[,1], y = m[,2])

# To PDF
pdf("test.pdf", width = 4, height = 4)
p
dev.off()
```

---

## Plot Differential Markers

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_plotMarkers.html

**Contents:**
- Plot Differential Markers
- Arguments
- Examples

This function will plot one group/column of a differential markers as an MA or Volcano plot.

A SummarizedExperiment object returned by getMarkerFeatures().

The name of a column in seMarker (i.e. cell grouping in groupBy or useGroups for getMarkerFeatures()) to be plotted. To see available options try colnames(seMarker).

A valid-syntax logical statement that defines which marker features from seMarker will be plotted. cutoff can contain any of the assayNames from seMarker.

A string indicating whether to plot a volcano plot ("Volcano") or an MA plot ("MA").

A boolean value that indicates whether the plot should be rasterized using ggrastr. This does not rasterize lines and labels, just the internal portions of the plot.

**Examples:**

Example 1 (unknown):
```unknown
plotMarkers.Rd
```

Example 2 (unknown):
```unknown
plotMarkers(
  seMarker = NULL,
  name = NULL,
  cutOff = "FDR <= 0.01 & abs(Log2FC) >= 0.5",
  plotAs = "Volcano",
  scaleTo = 10^4,
  rastr = TRUE
)
```

Example 3 (r):
```r
plotMarkers(
  seMarker = NULL,
  name = NULL,
  cutOff = "FDR <= 0.01 & abs(Log2FC) >= 0.5",
  plotAs = "Volcano",
  scaleTo = 10^4,
  rastr = TRUE
)
```

Example 4 (r):
```r
plotMarkers(
  seMarker = NULL,
  name = NULL,
  cutOff = "FDR <= 0.01 & abs(Log2FC) >= 0.5",
  plotAs = "Volcano",
  scaleTo = 10^4,
  rastr = TRUE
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
getMarkerFeatures()
```

Example 8 (unknown):
```unknown
colnames(seMarker)
```

Example 9 (unknown):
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

#Plot Markers
p <- plotMarkers(seMarker, name = "C1")

#PDF
plotPDF(p, name = "Marker-Plot", ArchRProj = proj)
```

Example 10 (r):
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

#Plot Markers
p <- plotMarkers(seMarker, name = "C1")

#PDF
plotPDF(p, name = "Marker-Plot", ArchRProj = proj)
```

Example 11 (r):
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

#Plot Markers
p <- plotMarkers(seMarker, name = "C1")

#PDF
plotPDF(p, name = "Marker-Plot", ArchRProj = proj)
```

---

## A ggplot-based dot plot wrapper function

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_ggPoint.html

**Contents:**
- A ggplot-based dot plot wrapper function
- Arguments
- Examples

This function is a wrapper around ggplot geom_point to allow for a more intuitive plotting of ArchR data.

A numeric vector containing the x-axis values for each point.

A numeric vector containing the y-axis values for each point.

A numeric/categorical vector used to determine the coloration for each point.

A boolean value indicating whether the supplied data is discrete (TRUE) or continuous (FALSE).

The name of a custom palette from ArchRPalettes to use for categorical/discrete color. This argument is only used if discrete is set to TRUE.

The name of a custom palette from ArchRPalettes to use for numeric color. This argument is only used if discrete is set to FALSE.

A boolean value indicating whether the mean of each categorical/discrete color should be labeled.

A custom palette used to override discreteSet/continuousSet for coloring vector.

The default color for points that do not have another color applied (i.e. NA values).

A integer vector describing which points to hightlight. The remainder of points will be colored light gray.

A boolean value indicating whether the density of points on the plot should be indicated by color. If TRUE, continuousSet is used as the color palette.

The numeric size of the points to be plotted.

A numeric vector of two values indicating the lower and upper bounds of the x-axis on the plot.

A numeric vector of two values indicating the lower and upper bounds of the y-axis on the plot.

A numeric value indicating the fraction to extend the x-axis and y-axis beyond the maximum and minimum values if xlim and ylim are not provided. For example, 0.05 will extend the x-axis and y-axis by 5 percent on each end.

The label to plot for the x-axis.

The label to plot for the y-axis.

The title of the plot.

A boolean value indicating whether to randomize the order of the points when plotting.

A numeric seed number for use in randomization.

A title to be added to the legend if color is supplied.

A vector that allows you to control the order of palette colors associated with the values in color. For example if you have color as c("a","b","c") and want to have the first color selected from the palette be used for "c", the second color for "b", and the third color for "a", you would supply the colorOrder as c("c", "b", "a").

A numeric vector of two values indicating the lower and upper bounds of colors if numeric. Values beyond these limits are thresholded.

A number indicating the transparency to use for each point. See ggplot2 for more details.

The base font size (in points) to use in the plot.

The size in inches to use for plotting the color legend.

The aspect ratio of the x and y axes on the plot.

A boolean indicating whether to label the color input as a numeric factor (TRUE) or with a character string (FALSE).

The foreground color of the plot.

The background color of the plot.

The background relative width size of the halos in the labeling.

The numeric font size of labels.

A string indicating the method to use for adding a fit/regression line to the plot (see ggplot2::geom_smooth() methods). If set to NULL, no fit/regression line is added.

A boolean value that indicates whether the plot should be rasterized using ggrastr. This does not rasterize lines and labels, just the internal portions of the plot.

The resolution in dots per inch to use for the plot.

**Examples:**

Example 1 (unknown):
```unknown
ggPoint(
  x = NULL,
  y = NULL,
  color = NULL,
  discrete = TRUE,
  discreteSet = "stallion",
  continuousSet = "solarExtra",
  labelMeans = TRUE,
  pal = NULL,
  defaultColor = "lightGrey",
  highlightPoints = NULL,
  colorDensity = FALSE,
  size = 1,
  xlim = NULL,
  ylim = NULL,
  extend = 0.05,
  xlabel = "x",
  ylabel = "y",
  title = "",
  randomize = FALSE,
  seed = 1,
  colorTitle = NULL,
  colorOrder = NULL,
  colorLimits = NULL,
  alpha = 1,
  baseSize = 10,
  legendSize = 3,
  ratioYX = 1,
  labelAsFactors = TRUE,
  fgColor = "black",
  bgColor = "white",
  bgWidth = 1,
  labelSize = 3,
  addFit = NULL,
  rastr = FALSE,
  dpi = 300,
  ...
)
```

Example 2 (r):
```r
ggPoint(
  x = NULL,
  y = NULL,
  color = NULL,
  discrete = TRUE,
  discreteSet = "stallion",
  continuousSet = "solarExtra",
  labelMeans = TRUE,
  pal = NULL,
  defaultColor = "lightGrey",
  highlightPoints = NULL,
  colorDensity = FALSE,
  size = 1,
  xlim = NULL,
  ylim = NULL,
  extend = 0.05,
  xlabel = "x",
  ylabel = "y",
  title = "",
  randomize = FALSE,
  seed = 1,
  colorTitle = NULL,
  colorOrder = NULL,
  colorLimits = NULL,
  alpha = 1,
  baseSize = 10,
  legendSize = 3,
  ratioYX = 1,
  labelAsFactors = TRUE,
  fgColor = "black",
  bgColor = "white",
  bgWidth = 1,
  labelSize = 3,
  addFit = NULL,
  rastr = FALSE,
  dpi = 300,
  ...
)
```

Example 3 (r):
```r
ggPoint(
  x = NULL,
  y = NULL,
  color = NULL,
  discrete = TRUE,
  discreteSet = "stallion",
  continuousSet = "solarExtra",
  labelMeans = TRUE,
  pal = NULL,
  defaultColor = "lightGrey",
  highlightPoints = NULL,
  colorDensity = FALSE,
  size = 1,
  xlim = NULL,
  ylim = NULL,
  extend = 0.05,
  xlabel = "x",
  ylabel = "y",
  title = "",
  randomize = FALSE,
  seed = 1,
  colorTitle = NULL,
  colorOrder = NULL,
  colorLimits = NULL,
  alpha = 1,
  baseSize = 10,
  legendSize = 3,
  ratioYX = 1,
  labelAsFactors = TRUE,
  fgColor = "black",
  bgColor = "white",
  bgWidth = 1,
  labelSize = 3,
  addFit = NULL,
  rastr = FALSE,
  dpi = 300,
  ...
)
```

Example 4 (unknown):
```unknown
ArchRPalettes
```

Example 5 (unknown):
```unknown
ArchRPalettes
```

Example 6 (unknown):
```unknown
c("a","b","c")
```

Example 7 (unknown):
```unknown
c("c", "b", "a")
```

Example 8 (unknown):
```unknown
ggplot2::geom_smooth()
```

Example 9 (unknown):
```unknown
# Create Random Data
m <- data.frame(matrix(rnorm(20, 2),ncol=2))
m$color <- sample(c("A", "B"), 10, replace = TRUE)

# Plot
p <- ggPoint(x = m[,1], y = m[,2], color = m[,3])

# To PDF
pdf("test.pdf", width = 4, height = 4)
p
dev.off()
```

Example 10 (r):
```r
# Create Random Data
m <- data.frame(matrix(rnorm(20, 2),ncol=2))
m$color <- sample(c("A", "B"), 10, replace = TRUE)

# Plot
p <- ggPoint(x = m[,1], y = m[,2], color = m[,3])

# To PDF
pdf("test.pdf", width = 4, height = 4)
p
dev.off()
```

Example 11 (r):
```r
# Create Random Data
m <- data.frame(matrix(rnorm(20, 2),ncol=2))
m$color <- sample(c("A", "B"), 10, replace = TRUE)

# Plot
p <- ggPoint(x = m[,1], y = m[,2], color = m[,3])

# To PDF
pdf("test.pdf", width = 4, height = 4)
p
dev.off()
```

---

## Plot Nice Lookng Heatmap Using Complex Heatmap

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_ArchRHeatmap.html

**Contents:**
- Plot Nice Lookng Heatmap Using Complex Heatmap
- Arguments

Plot Nice Lookng Heatmap Using Complex Heatmap

A matrix to plot heatmap from.

A boolean whether to convert to row Z-scores

A vector of two values describing min and mix limits to plot

A DataFrame matching the columns of the input matrix to overlay on the columns of the heatmap

A palette to use for heatmap continuous color scheme. See paletteContinuous.

A boolean describing whether to cluster columns for heatmap.

A boolean describing whether to cluster rows for heatmap.

A list of color mappings matching the column names in colData.

A boolean whether to use rastering when plotting heatmap.

Raster resolution of raster. Default is set to 5 higher numbers increase resolution.

A vector of groupings that will split the rows of heatmap (must be equal to nrow(mat)).

A numeric value representing the font size for rownames.

A numeric value representing the font size for colnames.

A numeric value representing the font size for labels.

An integer value describing the number of column annotations per row in the legend.

A boolean whether to show row dendrogram in heatmap.

A boolean whether to show column dendrogram in heatmap.

A vector of indices to custom label from rows.

A vector of custom labels to overlay. Should match length of customRowLabel.

A vector of indices to custom label from columns.

A vector of custom labels to overlay. Should match length of customColLabel.

A numeric describing the width of the column labels.

Which device to use for rastering see ComplexHeatmap.

A numeric (in cm) to pad the heatmap ie adding white space so that the final plot doesnt cutoff.

A character representing the border color for each cell in the heatmap.

A boolean whether to draw the heatmap immediately. If FALSE this will return a ComplexHeatmap object.

A character that will appear above color bar legend in heatmap.

**Examples:**

Example 1 (unknown):
```unknown
ArchRHeatmap.Rd
```

Example 2 (unknown):
```unknown
ArchRHeatmap(
  mat = NULL,
  scale = FALSE,
  limits = c(min(mat), max(mat)),
  colData = NULL,
  color = paletteContinuous(set = "solarExtra", n = 100),
  clusterCols = TRUE,
  clusterRows = FALSE,
  labelCols = FALSE,
  labelRows = FALSE,
  colorMap = NULL,
  useRaster = TRUE,
  rasterQuality = 5,
  split = NULL,
  fontSizeRows = 10,
  fontSizeCols = 10,
  fontSizeLabels = 8,
  colAnnoPerRow = 4,
  showRowDendrogram = FALSE,
  showColDendrogram = FALSE,
  customRowLabel = NULL,
  customRowLabelIDs = NULL,
  customColLabel = NULL,
  customColLabelIDs = NULL,
  customLabelWidth = 0.75,
  rasterDevice = "png",
  padding = 45,
  borderColor = NA,
  draw = TRUE,
  name = "Heatmap"
)
```

Example 3 (r):
```r
ArchRHeatmap(
  mat = NULL,
  scale = FALSE,
  limits = c(min(mat), max(mat)),
  colData = NULL,
  color = paletteContinuous(set = "solarExtra", n = 100),
  clusterCols = TRUE,
  clusterRows = FALSE,
  labelCols = FALSE,
  labelRows = FALSE,
  colorMap = NULL,
  useRaster = TRUE,
  rasterQuality = 5,
  split = NULL,
  fontSizeRows = 10,
  fontSizeCols = 10,
  fontSizeLabels = 8,
  colAnnoPerRow = 4,
  showRowDendrogram = FALSE,
  showColDendrogram = FALSE,
  customRowLabel = NULL,
  customRowLabelIDs = NULL,
  customColLabel = NULL,
  customColLabelIDs = NULL,
  customLabelWidth = 0.75,
  rasterDevice = "png",
  padding = 45,
  borderColor = NA,
  draw = TRUE,
  name = "Heatmap"
)
```

Example 4 (r):
```r
ArchRHeatmap(
  mat = NULL,
  scale = FALSE,
  limits = c(min(mat), max(mat)),
  colData = NULL,
  color = paletteContinuous(set = "solarExtra", n = 100),
  clusterCols = TRUE,
  clusterRows = FALSE,
  labelCols = FALSE,
  labelRows = FALSE,
  colorMap = NULL,
  useRaster = TRUE,
  rasterQuality = 5,
  split = NULL,
  fontSizeRows = 10,
  fontSizeCols = 10,
  fontSizeLabels = 8,
  colAnnoPerRow = 4,
  showRowDendrogram = FALSE,
  showColDendrogram = FALSE,
  customRowLabel = NULL,
  customRowLabelIDs = NULL,
  customColLabel = NULL,
  customColLabelIDs = NULL,
  customLabelWidth = 0.75,
  rasterDevice = "png",
  padding = 45,
  borderColor = NA,
  draw = TRUE,
  name = "Heatmap"
)
```

Example 5 (unknown):
```unknown
paletteContinuous
```

Example 6 (unknown):
```unknown
customRowLabel
```

Example 7 (unknown):
```unknown
customColLabel
```

Example 8 (unknown):
```unknown
ComplexHeatmap
```

---

## Plot an ArchR Region Track

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_plotBrowserTrack.html

**Contents:**
- Plot an ArchR Region Track
- Arguments
- Examples

This function will plot the coverage at an input region in the style of a browser track. It allows for normalization of the signal which enables direct comparison across samples. Note that the genes displayed in these plots are derived from your geneAnnotation (i.e. the BSgenome object you used) so they may not match other online genome browsers that use different gene annotations.

An ArchRProject object.

A GRanges region that indicates the region to be plotted. If more than one region exists in the GRanges object, all will be plotted. If no region is supplied, then the geneSymbol argument can be used to center the plot window at the transcription start site of the supplied gene.

A string that indicates how cells should be grouped. This string corresponds to one of the standard or user-supplied cellColData metadata columns (for example, "Clusters"). Cells with the same value annotated in this metadata column will be grouped together and the average signal will be plotted.

A character vector that is used to select a subset of groups by name from the designated groupBy column in cellColData. This limits the groups to be plotted.

The name of a column in cellColData to use to identify samples. In most cases, this parameter should be left as NULL and you should only use this parameter if you do not want to use the default sample labels stored in cellColData$Sample. However, if your individual Arrow files do not map to individual samples, then you should set this parameter to accurately identify your samples. This is the case in (for example) multiplexing applications where cells from different biological samples are mixed into the same reaction and demultiplexed based on a lipid barcode or genotype.

A character vector containing the features to be potted. Possible values include "bulkTrack" (the ATAC-seq signal), "scTrack" (scATAC-seq signal), "featureTrack" (i.e. the peak regions), "geneTrack" (line diagrams of genes with introns and exons shown. Blue-colored genes are on the minus strand and red-colored genes are on the plus strand), and "loopTrack" (links between a peak and a gene).

A numeric vector containing up to 3 values that indicate the sizes of the individual components passed to plotSummary. The order must be the same as plotSummary.

A GRanges (for a single feature track) or GRangesList (for multiple feature tracks) object containing the "features" to be plotted via the "featureTrack". This should be thought of as a bed track. i.e. the set of peaks obtained using getPeakSet(ArchRProj)). If you provide a GRangesList, then each element of that object must be named and this name will be used on the plot. For example - GRangesList("peaks" = peak_gr, "other" = other_gr).

A GRanges object containing the "loops" to be plotted via the "loopTrack". This GRanges object start represents the center position of one loop anchor and the end represents the center position of another loop anchor. A "loopTrack" draws an arc between two genomic regions that show some type of interaction. This type of track can be used to display chromosome conformation capture data or co-accessibility links obtained using getCoAccessibility().

If region is not supplied, plotting can be centered at the transcription start site corresponding to the gene symbol(s) passed here.

If supplied geneSymbol, one can plot the corresponding GeneScores/GeneExpression within this matrix. I.E. "GeneScoreMatrix"

If supplied geneSymbol, Log2 normalize the corresponding GeneScores/GeneExpression matrix before plotting.

The number of basepairs upstream of the transcription start site of geneSymbol to extend the plotting window. If region is supplied, this argument is ignored.

The number of basepairs downstream of the transcription start site of geneSymbol to extend the plotting window. If region is supplied, this argument is ignored.

The numeric width of the tile/bin in basepairs for plotting ATAC-seq signal tracks. All insertions in a single bin will be summed.

The maximum number of cells to use for obtaining data to plot as a bulk track. Using more cells can increase the resolution of your plots at the expense of increased processing time.

The minimum number of cells contained within a cell group to allow for this cell group to be plotted. This argument can be used to exclude pseudo-bulk replicates generated from low numbers of cells.

The name of the column in cellColData by which normalization should be performed. The recommended and default value is "ReadsInTSS" which simultaneously normalizes tracks based on sequencing depth and sample data quality.

A GRanges object containing a region or regions on the plot to highlight. Multiple highlighted regions within the GRanges object are allowed Any highlight region that does not overlap the displayed region will be ignored.

The color to be used for the highlighted region designated by highlight. This can be a valid R color (i.e. "lightblue1") or a hex color (i.e. "#bfefff")

The number of threads to use for parallel execution.

The numeric quantile y-axis limit to be used for for "bulkTrack" plotting. This should be expressed as c(lower limit, upper limit) such as c(0,0.99). If not provided, the y-axis limit will be c(0, 0.999).

A custom palette (see paletteDiscrete or ArchRPalettes) used to override coloring for groups.

The numeric font size to be used in the plot. This applies to all plot labels.

The width of the tiles in scTracks. Larger numbers may make cells overlap more. Default is 0.5 for about 100 cells.

The maximum number of cells for scTracks.

The numeric line width to be used for plot borders.

The numeric line width to be used for axis tick marks.

The numeric font size to be used in the facets (gray boxes used to provide track labels) of the plot.

The geneAnnotation object to be used for plotting the "geneTrack" object. See createGeneAnnotation() for more info.

The title to add at the top of the plot next to the plot's genomic coordinates.

A boolean value that determines whether standard output should be printed.

The path to a file to be used for logging ArchR output.

**Examples:**

Example 1 (unknown):
```unknown
plotBrowserTrack.Rd
```

Example 2 (unknown):
```unknown
geneAnnotation
```

Example 3 (unknown):
```unknown
plotBrowserTrack(
  ArchRProj = NULL,
  region = NULL,
  groupBy = "Clusters",
  useGroups = NULL,
  sampleLabels = "Sample",
  plotSummary = c("bulkTrack", "featureTrack", "loopTrack", "geneTrack"),
  sizes = c(10, 1.5, 3, 4),
  features = getPeakSet(ArchRProj),
  loops = getCoAccessibility(ArchRProj),
  geneSymbol = NULL,
  useMatrix = NULL,
  log2Norm = TRUE,
  upstream = 50000,
  downstream = 50000,
  tileSize = 250,
  maxCells = 500,
  minCells = 25,
  normMethod = "ReadsInTSS",
  highlight = NULL,
  highlightFill = "firebrick3",
  threads = getArchRThreads(),
  ylim = NULL,
  pal = NULL,
  baseSize = 7,
  scTileSize = 0.5,
  scCellsMax = 100,
  borderWidth = 0.4,
  tickWidth = 0.4,
  facetbaseSize = 7,
  geneAnnotation = getGeneAnnotation(ArchRProj),
  title = "",
  verbose = TRUE,
  logFile = createLogFile("plotBrowserTrack")
)
```

Example 4 (r):
```r
plotBrowserTrack(
  ArchRProj = NULL,
  region = NULL,
  groupBy = "Clusters",
  useGroups = NULL,
  sampleLabels = "Sample",
  plotSummary = c("bulkTrack", "featureTrack", "loopTrack", "geneTrack"),
  sizes = c(10, 1.5, 3, 4),
  features = getPeakSet(ArchRProj),
  loops = getCoAccessibility(ArchRProj),
  geneSymbol = NULL,
  useMatrix = NULL,
  log2Norm = TRUE,
  upstream = 50000,
  downstream = 50000,
  tileSize = 250,
  maxCells = 500,
  minCells = 25,
  normMethod = "ReadsInTSS",
  highlight = NULL,
  highlightFill = "firebrick3",
  threads = getArchRThreads(),
  ylim = NULL,
  pal = NULL,
  baseSize = 7,
  scTileSize = 0.5,
  scCellsMax = 100,
  borderWidth = 0.4,
  tickWidth = 0.4,
  facetbaseSize = 7,
  geneAnnotation = getGeneAnnotation(ArchRProj),
  title = "",
  verbose = TRUE,
  logFile = createLogFile("plotBrowserTrack")
)
```

Example 5 (r):
```r
plotBrowserTrack(
  ArchRProj = NULL,
  region = NULL,
  groupBy = "Clusters",
  useGroups = NULL,
  sampleLabels = "Sample",
  plotSummary = c("bulkTrack", "featureTrack", "loopTrack", "geneTrack"),
  sizes = c(10, 1.5, 3, 4),
  features = getPeakSet(ArchRProj),
  loops = getCoAccessibility(ArchRProj),
  geneSymbol = NULL,
  useMatrix = NULL,
  log2Norm = TRUE,
  upstream = 50000,
  downstream = 50000,
  tileSize = 250,
  maxCells = 500,
  minCells = 25,
  normMethod = "ReadsInTSS",
  highlight = NULL,
  highlightFill = "firebrick3",
  threads = getArchRThreads(),
  ylim = NULL,
  pal = NULL,
  baseSize = 7,
  scTileSize = 0.5,
  scCellsMax = 100,
  borderWidth = 0.4,
  tickWidth = 0.4,
  facetbaseSize = 7,
  geneAnnotation = getGeneAnnotation(ArchRProj),
  title = "",
  verbose = TRUE,
  logFile = createLogFile("plotBrowserTrack")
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
cellColData
```

Example 10 (unknown):
```unknown
cellColData$Sample
```

Example 11 (unknown):
```unknown
plotSummary
```

Example 12 (unknown):
```unknown
plotSummary
```

Example 13 (unknown):
```unknown
GRangesList
```

Example 14 (unknown):
```unknown
getPeakSet(ArchRProj))
```

Example 15 (unknown):
```unknown
GRangesList
```

Example 16 (unknown):
```unknown
GRangesList("peaks" = peak_gr, "other" = other_gr)
```

Example 17 (unknown):
```unknown
getCoAccessibility()
```

Example 18 (unknown):
```unknown
cellColData
```

Example 19 (unknown):
```unknown
c(lower limit, upper limit)
```

Example 20 (unknown):
```unknown
paletteDiscrete
```

Example 21 (unknown):
```unknown
ArchRPalettes
```

Example 22 (unknown):
```unknown
geneAnnotation
```

Example 23 (unknown):
```unknown
createGeneAnnotation()
```

Example 24 (unknown):
```unknown
#Get Test ArchR Project
proj <- getTestProject()

#Highlight
genes <- getGenes()
genes <- genes[which(genes$symbol %in% c("CD3D", "MS4A1"))]

#Plot Track
p <- plotBrowserTrack(proj, geneSymbol = c("CD3D", "MS4A1"), groupBy = "CellType", highlight = genes, highlightFill = "dodgerblue3")

#Plot PDF
plotPDF(p, name = "Track-CD3D-MS4A1", ArchRProj = proj)
```

Example 25 (r):
```r
#Get Test ArchR Project
proj <- getTestProject()

#Highlight
genes <- getGenes()
genes <- genes[which(genes$symbol %in% c("CD3D", "MS4A1"))]

#Plot Track
p <- plotBrowserTrack(proj, geneSymbol = c("CD3D", "MS4A1"), groupBy = "CellType", highlight = genes, highlightFill = "dodgerblue3")

#Plot PDF
plotPDF(p, name = "Track-CD3D-MS4A1", ArchRProj = proj)
```

Example 26 (r):
```r
#Get Test ArchR Project
proj <- getTestProject()

#Highlight
genes <- getGenes()
genes <- genes[which(genes$symbol %in% c("CD3D", "MS4A1"))]

#Plot Track
p <- plotBrowserTrack(proj, geneSymbol = c("CD3D", "MS4A1"), groupBy = "CellType", highlight = genes, highlightFill = "dodgerblue3")

#Plot PDF
plotPDF(p, name = "Track-CD3D-MS4A1", ArchRProj = proj)
```

---
