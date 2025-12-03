# Spata2-Docs-Local - Tutorials

**Pages:** 27

---

## Spatial Annotation Screening • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/spatial-annotation-screening.html

**Contents:**
- Spatial Annotation Screening
- 1. Introduction
- 2. Running the algorithm
- 3. Extracting results
- 4. Pitfalls
  - 4.1 Incomplete annotation
  - 4.2 The tissue edge

This vignette exemplifies how to use Spatial Annotation Screening in SPATA2. It builds on the spatial annotations created in the vignette on creating spatial annotations.

Spatial Annotation Screening (SAS) pursues the hypothesis that specific genes - or other numeric features for that matter - display non-random expression patterns in relation to spatial reference features, such as spatial annotations. SAS utilizes these reference features to incorporate the integration of potential biological forces in the identification of spatially variable genes, such as the presence of necrosis within a tumor. This allows for a supervised, hypothesis-driven screening for spatial patterns, which, unlike differential expression analysis (DEA), acknowledges the continuous nature of gene expression and avoids the limitations of group-based testing.

The algorithm is wrapped up in the function spatialAnnotationScreening(). Note that parameters core and distance are essential for the outcome. Make sure to align either input to your questioning. See the vignette on using spatial annotations for more information.

The output of spatialAnnotationScreening() is an S4 object of class SpatialAnnotationScreening which contains the set up as well as the results from the algorithm.

Results are stored in slot @results.

Slot @results$significance contains a data.frame with one row for each screened variable which provides information regarding the degree of randomness the inferred pattern contains as quantified by the total variation (tot_var). The p-value gives the probability to obtain such a total variation under complete randomness and indicates the degree of significance. Column fdr contains the adjusted p-value according to the False Discovery Rate.

Slot @results$model_fits contains the model fitting results. It is a data.frame where each row corresponds to a variable ~ model pair. The columns mae (mean absolute error) and rmse (root mean squared error) indicate the quality of the fit. The lower the value the better.

You can easily subset the results with dplyr verbs.

Alternatively, you can use getSgsResultsDf() and getSgsResultsVec() which are convenient wrappers around conditions with which to subset the results.

You can filter the results for significant variables below a certain threshold for specific models to obtain genes of potential interest. For instance, to obtain genes that feature a non random, descending gradient with increasing distance to necrosis - associated with necrosis - use the following:

Alternatively, you can extract those with an opposite gradient - ascending ones - which correspond to genes rather repelled by necrosis.

There are some pitfalls regarding spatial annotation screening when it comes to setting up the screening parameters.

Comprehensive annotation is important in order not to include areas in the screening that are actually of the same nature than the annotation (based on which the screening is conducted) itself. This would distort the pattern of the inferred gradient. For instance, compare the inferred gradient when disregarding the annotated necrotic area at the right bottom - labeled necrotic_edge. The distance parameter defines the maximum distance up to which observations are included in the screening. It defaults to the edge of the tissue (the maximal distance of all observations that were assigned to the tissue section it is located on).

Suddenly, the gradient of VEGFA does not look as interesting as with all necrotic areas included. Note the peak at 2.7mm where the omitted necrotic edge is located. Therefore, make sure to include all areas in the screening set up that are big enough to have an impact on the screening results.

Make sure that appropriate results of identifyTissueOutline() exist in the SPATA2 object. Consider the following sample of two mouse brain tissue sections with two stab wound injuries located in the cortex. While the clustering indicates a significant impact of these stab wounds on their local surrounding, this impact can logically only affect the tissue section they are located on. Inferring gene expression gradients up to a distance that transgresses the gab between both tissue sections can happen if the distance parameter is set carelessely and/or the tissue outline has not been identified properly!

It goes without saying that the right plot displayes a screening set up that does not make sense. Gene expression would be estimated in regions that feature no tissue at all or in regions of a completely distinct tissue section with no biological connection to the spatial annotation of interest. Spatial annotation screening always makes sure that the screening does not transgresses the border of the tissue (in that sense, incl_edge is always TRUE). But to do that appropriately it requires proper results in the variable tissue_section as computed by identifyTissueOutline()!

The right plot above shows that even if incl_edge is TRUE, the screening set up is nonsense because the information provided regarding the tissue outline and thus the tissue edge are messed up. Make sure that SPATA2 localizes the spatial annotations on the correct tissue sections and - in general - that tissue sections are correctly identified.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
spatial-annotation-screening.Rmd
```

Example 2 (unknown):
```unknown
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt data and process
object_t313 <- loadExampleObject("UKF313T", process = TRUE, meta = TRUE)

necrotic_ids <- c("necrotic_area", "necrotic_edge", "necrotic_edge2")

plotSpatialAnnotations(object_t313, ids = necrotic_ids, nrow = 1)
```

Example 3 (r):
```r
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt data and process
object_t313 <- loadExampleObject("UKF313T", process = TRUE, meta = TRUE)

necrotic_ids <- c("necrotic_area", "necrotic_edge", "necrotic_edge2")

plotSpatialAnnotations(object_t313, ids = necrotic_ids, nrow = 1)
```

Example 4 (r):
```r
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt data and process
object_t313 <- loadExampleObject("UKF313T", process = TRUE, meta = TRUE)

necrotic_ids <- c("necrotic_area", "necrotic_edge", "necrotic_edge2")

plotSpatialAnnotations(object_t313, ids = necrotic_ids, nrow = 1)
```

Example 5 (unknown):
```unknown
spatialAnnotationScreening()
```

Example 6 (unknown):
```unknown
# prefiltering genes for spatial variability with SPARKX is recommended
object_t313 <- runSPARKX(object_t313)

sparkx_genes <- getSparkxGenes(object_t313, threshold_pval = 0.05)

sas_out <- 
  spatialAnnotationScreening(
    object = object_t313, 
    ids = necrotic_ids, 
    variables = sparkx_genes, 
    core = FALSE, # do not include the core of the annotations
    distance = "dte" # distance to edge 
  )
```

Example 7 (r):
```r
# prefiltering genes for spatial variability with SPARKX is recommended
object_t313 <- runSPARKX(object_t313)

sparkx_genes <- getSparkxGenes(object_t313, threshold_pval = 0.05)

sas_out <- 
  spatialAnnotationScreening(
    object = object_t313, 
    ids = necrotic_ids, 
    variables = sparkx_genes, 
    core = FALSE, # do not include the core of the annotations
    distance = "dte" # distance to edge 
  )
```

Example 8 (r):
```r
# prefiltering genes for spatial variability with SPARKX is recommended
object_t313 <- runSPARKX(object_t313)

sparkx_genes <- getSparkxGenes(object_t313, threshold_pval = 0.05)

sas_out <- 
  spatialAnnotationScreening(
    object = object_t313, 
    ids = necrotic_ids, 
    variables = sparkx_genes, 
    core = FALSE, # do not include the core of the annotations
    distance = "dte" # distance to edge 
  )
```

Example 9 (unknown):
```unknown
spatialAnnotationScreening()
```

Example 10 (unknown):
```unknown
SpatialAnnotationScreening
```

Example 11 (unknown):
```unknown
# an S4 object that contains the results 
class(sas_out)
```

Example 12 (r):
```r
# an S4 object that contains the results 
class(sas_out)
```

Example 13 (r):
```r
# an S4 object that contains the results 
class(sas_out)
```

Example 14 (unknown):
```unknown
## [1] "SpatialAnnotationScreening"
## attr(,"package")
## [1] "SPATA2"
```

Example 15 (unknown):
```unknown
## [1] "SpatialAnnotationScreening"
## attr(,"package")
## [1] "SPATA2"
```

Example 16 (unknown):
```unknown
slotNames(sas_out)
```

Example 17 (r):
```r
slotNames(sas_out)
```

Example 18 (r):
```r
slotNames(sas_out)
```

Example 19 (unknown):
```unknown
## [1] "annotations" "coordinates" "models"      "qc"          "results"    
## [6] "sample"      "set_up"
```

Example 20 (unknown):
```unknown
## [1] "annotations" "coordinates" "models"      "qc"          "results"    
## [6] "sample"      "set_up"
```

Example 21 (unknown):
```unknown
# prepare plotting 
screening_dir_layer <- ggpLayerScreeningDirectionSAS(object_t313, ids = necrotic_ids, line_size = 0.5)
sas_areas <- color_vector(clrp = "npg", names = c("core", "environment", "periphery"))

# left plot
# use information within the SAS output to recreate the set up 
plotSurface(sas_out, color_by = "rel_loc", clrp_adjust = sas_areas) +
  screening_dir_layer

# right plot
plotSurface(sas_out, color_by = "dist", fill = alpha("lightgrey", 0.25)) +
  labs(color = "Dist [mm]") + 
  screening_dir_layer
```

Example 22 (r):
```r
# prepare plotting 
screening_dir_layer <- ggpLayerScreeningDirectionSAS(object_t313, ids = necrotic_ids, line_size = 0.5)
sas_areas <- color_vector(clrp = "npg", names = c("core", "environment", "periphery"))

# left plot
# use information within the SAS output to recreate the set up 
plotSurface(sas_out, color_by = "rel_loc", clrp_adjust = sas_areas) +
  screening_dir_layer

# right plot
plotSurface(sas_out, color_by = "dist", fill = alpha("lightgrey", 0.25)) +
  labs(color = "Dist [mm]") + 
  screening_dir_layer
```

Example 23 (r):
```r
# prepare plotting 
screening_dir_layer <- ggpLayerScreeningDirectionSAS(object_t313, ids = necrotic_ids, line_size = 0.5)
sas_areas <- color_vector(clrp = "npg", names = c("core", "environment", "periphery"))

# left plot
# use information within the SAS output to recreate the set up 
plotSurface(sas_out, color_by = "rel_loc", clrp_adjust = sas_areas) +
  screening_dir_layer

# right plot
plotSurface(sas_out, color_by = "dist", fill = alpha("lightgrey", 0.25)) +
  labs(color = "Dist [mm]") + 
  screening_dir_layer
```

Example 24 (unknown):
```unknown
# e.g. filter output for gradients with a p-value less than 0.05
filter(sas_out@results$significance, p_value < 0.05)
```

Example 25 (r):
```r
# e.g. filter output for gradients with a p-value less than 0.05
filter(sas_out@results$significance, p_value < 0.05)
```

Example 26 (r):
```r
# e.g. filter output for gradients with a p-value less than 0.05
filter(sas_out@results$significance, p_value < 0.05)
```

Example 27 (unknown):
```unknown
## # A tibble: 560 × 6
##    variables  rel_var tot_var p_value norm_var    fdr
##    <chr>        <dbl>   <dbl>   <dbl>    <dbl>  <dbl>
##  1 A2M          0.112    2.34  0.0091   0.117  0.0559
##  2 AC245595.1   1        2.33  0.0083   0.117  0.0513
##  3 ACTA2        0.516    2.13  0.0026   0.107  0.0235
##  4 ACTB         0.886    1.69  0        0.0846 0     
##  5 ACTG1       -0.569    1.82  0        0.0911 0     
##  6 ADAM12       0.361    2.50  0.0185   0.125  0.0852
##  7 ADD1        -0.426    2.32  0.0074   0.116  0.0474
##  8 ADM         -0.959    1.80  0        0.0898 0     
##  9 ADRM1        0.915    2.69  0.0361   0.135  0.125 
## 10 AKR1B1       1        2.26  0.0059   0.113  0.0418
## # ℹ 550 more rows
```

Example 28 (unknown):
```unknown
## # A tibble: 560 × 6
##    variables  rel_var tot_var p_value norm_var    fdr
##    <chr>        <dbl>   <dbl>   <dbl>    <dbl>  <dbl>
##  1 A2M          0.112    2.34  0.0091   0.117  0.0559
##  2 AC245595.1   1        2.33  0.0083   0.117  0.0513
##  3 ACTA2        0.516    2.13  0.0026   0.107  0.0235
##  4 ACTB         0.886    1.69  0        0.0846 0     
##  5 ACTG1       -0.569    1.82  0        0.0911 0     
##  6 ADAM12       0.361    2.50  0.0185   0.125  0.0852
##  7 ADD1        -0.426    2.32  0.0074   0.116  0.0474
##  8 ADM         -0.959    1.80  0        0.0898 0     
##  9 ADRM1        0.915    2.69  0.0361   0.135  0.125 
## 10 AKR1B1       1        2.26  0.0059   0.113  0.0418
## # ℹ 550 more rows
```

Example 29 (unknown):
```unknown
# e.g. filter model fits for best fit by variable
group_by(sas_out@results$model_fits, variables) %>% 
  slice_min(rmse, n = 1)
```

Example 30 (r):
```r
# e.g. filter model fits for best fit by variable
group_by(sas_out@results$model_fits, variables) %>% 
  slice_min(rmse, n = 1)
```

Example 31 (r):
```r
# e.g. filter model fits for best fit by variable
group_by(sas_out@results$model_fits, variables) %>% 
  slice_min(rmse, n = 1)
```

Example 32 (unknown):
```unknown
## # A tibble: 265 × 4
## # Groups:   variables [265]
##    variables models                mae   rmse
##    <chr>     <chr>               <dbl>  <dbl>
##  1 ACTA2     ascending_linear   0.236  0.266 
##  2 ACTB      ascending_linear   0.230  0.263 
##  3 ACTG1     peak_gradual       0.301  0.388 
##  4 ADD1      peak_gradual       0.290  0.353 
##  5 ADM       descending_gradual 0.0725 0.0970
##  6 AKR1B1    ascending_linear   0.153  0.206 
##  7 ANAPC11   ascending_linear   0.0976 0.123 
##  8 ANGPTL4   descending_linear  0.130  0.162 
##  9 APOC1     ascending_linear   0.102  0.131 
## 10 APOE      ascending_gradual  0.114  0.141 
## # ℹ 255 more rows
```

Example 33 (unknown):
```unknown
## # A tibble: 265 × 4
## # Groups:   variables [265]
##    variables models                mae   rmse
##    <chr>     <chr>               <dbl>  <dbl>
##  1 ACTA2     ascending_linear   0.236  0.266 
##  2 ACTB      ascending_linear   0.230  0.263 
##  3 ACTG1     peak_gradual       0.301  0.388 
##  4 ADD1      peak_gradual       0.290  0.353 
##  5 ADM       descending_gradual 0.0725 0.0970
##  6 AKR1B1    ascending_linear   0.153  0.206 
##  7 ANAPC11   ascending_linear   0.0976 0.123 
##  8 ANGPTL4   descending_linear  0.130  0.162 
##  9 APOC1     ascending_linear   0.102  0.131 
## 10 APOE      ascending_gradual  0.114  0.141 
## # ℹ 255 more rows
```

Example 34 (unknown):
```unknown
getSgsResultsDf()
```

Example 35 (unknown):
```unknown
getSgsResultsVec()
```

Example 36 (unknown):
```unknown
# the default: 
getSgsResultsDf(sas_out, pval = "fdr", threshold_pval = 0.05, eval = "mae", threshold_eval = 0.2)
```

Example 37 (r):
```r
# the default: 
getSgsResultsDf(sas_out, pval = "fdr", threshold_pval = 0.05, eval = "mae", threshold_eval = 0.2)
```

Example 38 (r):
```r
# the default: 
getSgsResultsDf(sas_out, pval = "fdr", threshold_pval = 0.05, eval = "mae", threshold_eval = 0.2)
```

Example 39 (unknown):
```unknown
## # A tibble: 207 × 9
## # Groups:   models [6]
##    variables models          mae   rmse rel_var tot_var p_value norm_var     fdr
##    <chr>     <chr>         <dbl>  <dbl>   <dbl>   <dbl>   <dbl>    <dbl>   <dbl>
##  1 CD74      ascending_l… 0.0550 0.0671   0.856    1.31  0        0.0655 0      
##  2 C1QB      ascending_l… 0.0570 0.0758   0.976    1.49  0        0.0743 0      
##  3 P4HA2     descending_… 0.0611 0.0782  -0.822    1.57  0        0.0783 0      
##  4 PSME2     ascending_l… 0.0627 0.0826   0.783    2.22  0.0041   0.111  0.0313 
##  5 FN1       descending_… 0.0653 0.0822  -0.910    1.77  0        0.0884 0      
##  6 NDUFA13   ascending_l… 0.0691 0.0883   1        1.77  0        0.0883 0      
##  7 THBS2     descending_… 0.0702 0.0919  -0.780    1.53  0        0.0763 0      
##  8 MFAP2     ascending_l… 0.0713 0.0853   0.994    1.30  0        0.0648 0      
##  9 ADM       descending_… 0.0725 0.0970  -0.959    1.80  0        0.0898 0      
## 10 IFITM3    ascending_l… 0.0727 0.105    0.720    1.92  0.0004   0.0962 0.00555
## # ℹ 197 more rows
```

Example 40 (unknown):
```unknown
## # A tibble: 207 × 9
## # Groups:   models [6]
##    variables models          mae   rmse rel_var tot_var p_value norm_var     fdr
##    <chr>     <chr>         <dbl>  <dbl>   <dbl>   <dbl>   <dbl>    <dbl>   <dbl>
##  1 CD74      ascending_l… 0.0550 0.0671   0.856    1.31  0        0.0655 0      
##  2 C1QB      ascending_l… 0.0570 0.0758   0.976    1.49  0        0.0743 0      
##  3 P4HA2     descending_… 0.0611 0.0782  -0.822    1.57  0        0.0783 0      
##  4 PSME2     ascending_l… 0.0627 0.0826   0.783    2.22  0.0041   0.111  0.0313 
##  5 FN1       descending_… 0.0653 0.0822  -0.910    1.77  0        0.0884 0      
##  6 NDUFA13   ascending_l… 0.0691 0.0883   1        1.77  0        0.0883 0      
##  7 THBS2     descending_… 0.0702 0.0919  -0.780    1.53  0        0.0763 0      
##  8 MFAP2     ascending_l… 0.0713 0.0853   0.994    1.30  0        0.0648 0      
##  9 ADM       descending_… 0.0725 0.0970  -0.959    1.80  0        0.0898 0      
## 10 IFITM3    ascending_l… 0.0727 0.105    0.720    1.92  0.0004   0.0962 0.00555
## # ℹ 197 more rows
```

Example 41 (unknown):
```unknown
# (pval = "fdr", threshold_pval = 0.05)
desc_genes <- getSgsResultsVec(sas_out, model_subset = "descending")

length(desc_genes)
```

Example 42 (r):
```r
# (pval = "fdr", threshold_pval = 0.05)
desc_genes <- getSgsResultsVec(sas_out, model_subset = "descending")

length(desc_genes)
```

Example 43 (r):
```r
# (pval = "fdr", threshold_pval = 0.05)
desc_genes <- getSgsResultsVec(sas_out, model_subset = "descending")

length(desc_genes)
```

Example 44 (unknown):
```unknown
head(desc_genes, 9)
```

Example 45 (r):
```r
head(desc_genes, 9)
```

Example 46 (r):
```r
head(desc_genes, 9)
```

Example 47 (unknown):
```unknown
## [1] "P4HA2"  "FN1"    "THBS2"  "ADM"    "BRI3"   "EEF1A1" "CA12"   "ENO2"  
## [9] "SLC2A1"
```

Example 48 (unknown):
```unknown
## [1] "P4HA2"  "FN1"    "THBS2"  "ADM"    "BRI3"   "EEF1A1" "CA12"   "ENO2"  
## [9] "SLC2A1"
```

Example 49 (unknown):
```unknown
desc_genes_sub <- desc_genes[1:9]

# left plot
plotSurfaceComparison(
  object = object_t313, 
  color_by = desc_genes_sub,
  normalize = T, 
  outline = T, 
  pt_clrsp = "BuPu"
  ) + 
  ggpLayerSpatAnnOutline(object_t313, ids = necrotic_ids, fill = "grey", incl_edge = T)

# right plot
plotSasLineplot(
  object = object_t313, 
  variables = desc_genes_sub,
  ids = necrotic_ids, 
  line_color = "blue"
  ) + 
  labs(x = "Distance to Necrosis (mm)")
```

Example 50 (r):
```r
desc_genes_sub <- desc_genes[1:9]

# left plot
plotSurfaceComparison(
  object = object_t313, 
  color_by = desc_genes_sub,
  normalize = T, 
  outline = T, 
  pt_clrsp = "BuPu"
  ) + 
  ggpLayerSpatAnnOutline(object_t313, ids = necrotic_ids, fill = "grey", incl_edge = T)

# right plot
plotSasLineplot(
  object = object_t313, 
  variables = desc_genes_sub,
  ids = necrotic_ids, 
  line_color = "blue"
  ) + 
  labs(x = "Distance to Necrosis (mm)")
```

Example 51 (r):
```r
desc_genes_sub <- desc_genes[1:9]

# left plot
plotSurfaceComparison(
  object = object_t313, 
  color_by = desc_genes_sub,
  normalize = T, 
  outline = T, 
  pt_clrsp = "BuPu"
  ) + 
  ggpLayerSpatAnnOutline(object_t313, ids = necrotic_ids, fill = "grey", incl_edge = T)

# right plot
plotSasLineplot(
  object = object_t313, 
  variables = desc_genes_sub,
  ids = necrotic_ids, 
  line_color = "blue"
  ) + 
  labs(x = "Distance to Necrosis (mm)")
```

Example 52 (unknown):
```unknown
# (pval = "fdr", threshold_pval = 0.05)
asc_genes <- getSgsResultsVec(sas_out, model_subset = "ascending")

length(asc_genes)
```

Example 53 (r):
```r
# (pval = "fdr", threshold_pval = 0.05)
asc_genes <- getSgsResultsVec(sas_out, model_subset = "ascending")

length(asc_genes)
```

Example 54 (r):
```r
# (pval = "fdr", threshold_pval = 0.05)
asc_genes <- getSgsResultsVec(sas_out, model_subset = "ascending")

length(asc_genes)
```

Example 55 (unknown):
```unknown
head(asc_genes, 9)
```

Example 56 (r):
```r
head(asc_genes, 9)
```

Example 57 (r):
```r
head(asc_genes, 9)
```

Example 58 (unknown):
```unknown
## [1] "CD74"    "C1QB"    "PSME2"   "NDUFA13" "MFAP2"   "IFITM3"  "S100A11"
## [8] "COL5A3"  "TDO2"
```

Example 59 (unknown):
```unknown
## [1] "CD74"    "C1QB"    "PSME2"   "NDUFA13" "MFAP2"   "IFITM3"  "S100A11"
## [8] "COL5A3"  "TDO2"
```

Example 60 (unknown):
```unknown
asc_genes_sub <- asc_genes[1:9]

# show genes
asc_genes_sub
```

Example 61 (r):
```r
asc_genes_sub <- asc_genes[1:9]

# show genes
asc_genes_sub
```

Example 62 (r):
```r
asc_genes_sub <- asc_genes[1:9]

# show genes
asc_genes_sub
```

Example 63 (unknown):
```unknown
## [1] "CD74"    "C1QB"    "PSME2"   "NDUFA13" "MFAP2"   "IFITM3"  "S100A11"
## [8] "COL5A3"  "TDO2"
```

Example 64 (unknown):
```unknown
## [1] "CD74"    "C1QB"    "PSME2"   "NDUFA13" "MFAP2"   "IFITM3"  "S100A11"
## [8] "COL5A3"  "TDO2"
```

Example 65 (unknown):
```unknown
# left plot
plotSurfaceComparison(
  object = object_t313,
  color_by = asc_genes_sub, 
  normalize = T, 
  outline = T, 
  pt_clrsp = "Reds 3"
  ) + 
  ggpLayerSpatAnnOutline(object_t313, ids = necrotic_ids, fill = "grey", incl_edge = T)

# right plot
plotSasLineplot(
  object = object_t313, 
  variables = asc_genes_sub, 
  ids = necrotic_ids, 
  line_color = "red"
  ) + 
  labs(x = "Distance to Necrosis (mm)")
```

Example 66 (r):
```r
# left plot
plotSurfaceComparison(
  object = object_t313,
  color_by = asc_genes_sub, 
  normalize = T, 
  outline = T, 
  pt_clrsp = "Reds 3"
  ) + 
  ggpLayerSpatAnnOutline(object_t313, ids = necrotic_ids, fill = "grey", incl_edge = T)

# right plot
plotSasLineplot(
  object = object_t313, 
  variables = asc_genes_sub, 
  ids = necrotic_ids, 
  line_color = "red"
  ) + 
  labs(x = "Distance to Necrosis (mm)")
```

Example 67 (r):
```r
# left plot
plotSurfaceComparison(
  object = object_t313,
  color_by = asc_genes_sub, 
  normalize = T, 
  outline = T, 
  pt_clrsp = "Reds 3"
  ) + 
  ggpLayerSpatAnnOutline(object_t313, ids = necrotic_ids, fill = "grey", incl_edge = T)

# right plot
plotSasLineplot(
  object = object_t313, 
  variables = asc_genes_sub, 
  ids = necrotic_ids, 
  line_color = "red"
  ) + 
  labs(x = "Distance to Necrosis (mm)")
```

Example 68 (unknown):
```unknown
all_necr_ids <- c("necrotic_area", "necrotic_edge", "necrotic_edge2")

# plot left, red outlines highlight the omitted annotations
plotSurface(object_t313, color_by = "VEGFA", display_image = F, pt_clrsp = "PuBu") + 
  ggpLayerSpatAnnOutline(object_t313, ids = "necrotic_area", fill = alpha("lightgrey", 0.25)) +
  # decrease resolution to 250um for visualization purpose 
  ggpLayerExprEstimatesSAS(object_t313, ids  = "necrotic_area", resolution = "250um") + 
  ggpLayerSpatAnnOutline(object_t313, ids = c("necrotic_edge", "necrotic_edge2"), line_size = 1.5, line_color = "red")

# plot right, distance = "dte": default
getCoordsDfSA(object_t313, ids = "necrotic_area", distance = "dte")  %>% 
  plotSurface(object = ., color_by = "dist", pt_clrsp = "inferno") + 
  ggpLayerSpatAnnOutline(object_t313, ids = "necrotic_area", fill = alpha("lightgrey", 0.25))
```

Example 69 (r):
```r
all_necr_ids <- c("necrotic_area", "necrotic_edge", "necrotic_edge2")

# plot left, red outlines highlight the omitted annotations
plotSurface(object_t313, color_by = "VEGFA", display_image = F, pt_clrsp = "PuBu") + 
  ggpLayerSpatAnnOutline(object_t313, ids = "necrotic_area", fill = alpha("lightgrey", 0.25)) +
  # decrease resolution to 250um for visualization purpose 
  ggpLayerExprEstimatesSAS(object_t313, ids  = "necrotic_area", resolution = "250um") + 
  ggpLayerSpatAnnOutline(object_t313, ids = c("necrotic_edge", "necrotic_edge2"), line_size = 1.5, line_color = "red")

# plot right, distance = "dte": default
getCoordsDfSA(object_t313, ids = "necrotic_area", distance = "dte")  %>% 
  plotSurface(object = ., color_by = "dist", pt_clrsp = "inferno") + 
  ggpLayerSpatAnnOutline(object_t313, ids = "necrotic_area", fill = alpha("lightgrey", 0.25))
```

Example 70 (r):
```r
all_necr_ids <- c("necrotic_area", "necrotic_edge", "necrotic_edge2")

# plot left, red outlines highlight the omitted annotations
plotSurface(object_t313, color_by = "VEGFA", display_image = F, pt_clrsp = "PuBu") + 
  ggpLayerSpatAnnOutline(object_t313, ids = "necrotic_area", fill = alpha("lightgrey", 0.25)) +
  # decrease resolution to 250um for visualization purpose 
  ggpLayerExprEstimatesSAS(object_t313, ids  = "necrotic_area", resolution = "250um") + 
  ggpLayerSpatAnnOutline(object_t313, ids = c("necrotic_edge", "necrotic_edge2"), line_size = 1.5, line_color = "red")

# plot right, distance = "dte": default
getCoordsDfSA(object_t313, ids = "necrotic_area", distance = "dte")  %>% 
  plotSurface(object = ., color_by = "dist", pt_clrsp = "inferno") + 
  ggpLayerSpatAnnOutline(object_t313, ids = "necrotic_area", fill = alpha("lightgrey", 0.25))
```

Example 71 (unknown):
```unknown
# plot left, only necrotic area, distance = "dte" screens the whole sample and includes other necrotic areas
plotSasLineplot(object_t313, variables = "VEGFA", ids = "necrotic_area", line_color = "blue") 

# plot right, comprehensive annotation as used in the example run above
plotSasLineplot(object_t313, variables = "VEGFA", ids = all_necr_ids, line_color = "blue")
```

Example 72 (r):
```r
# plot left, only necrotic area, distance = "dte" screens the whole sample and includes other necrotic areas
plotSasLineplot(object_t313, variables = "VEGFA", ids = "necrotic_area", line_color = "blue") 

# plot right, comprehensive annotation as used in the example run above
plotSasLineplot(object_t313, variables = "VEGFA", ids = all_necr_ids, line_color = "blue")
```

Example 73 (r):
```r
# plot left, only necrotic area, distance = "dte" screens the whole sample and includes other necrotic areas
plotSasLineplot(object_t313, variables = "VEGFA", ids = "necrotic_area", line_color = "blue") 

# plot right, comprehensive annotation as used in the example run above
plotSasLineplot(object_t313, variables = "VEGFA", ids = all_necr_ids, line_color = "blue")
```

Example 74 (unknown):
```unknown
identifyTissueOutline()
```

Example 75 (unknown):
```unknown
# load injured mouse brain data 
object_mouse <- loadExampleObject("LMU_MCI", process = TRUE, meta = TRUE)

# "carelessly" set distance to "3mm"
dst <- "3mm"

# with tissue edge in mind (incl_edge = TRUE), only for inj1
expr_est_with_edge_in_mind <- 
  ggpLayerExprEstimatesSAS(object_mouse, ids = "inj1", incl_edge = T, distance = dst)

# without tissue edge in mind (incl_edge = FALSE), only for inj1
expr_est_without_edge_in_mind<- 
  ggpLayerExprEstimatesSAS(object_mouse, ids = "inj1", incl_edge = F, distance = dst)

# left plot
plotSurface(object_mouse, color_by = "clusters") + 
  ggpLayerSpatAnnOutline(object_mouse, ids = c("inj1", "inj2")) + 
  expr_est_with_edge_in_mind
  
# right plot
plotSurface(object_mouse, color_by = "clusters") + 
  ggpLayerSpatAnnOutline(object_mouse, ids = c("inj1", "inj2")) + 
  expr_est_without_edge_in_mind
```

Example 76 (r):
```r
# load injured mouse brain data 
object_mouse <- loadExampleObject("LMU_MCI", process = TRUE, meta = TRUE)

# "carelessly" set distance to "3mm"
dst <- "3mm"

# with tissue edge in mind (incl_edge = TRUE), only for inj1
expr_est_with_edge_in_mind <- 
  ggpLayerExprEstimatesSAS(object_mouse, ids = "inj1", incl_edge = T, distance = dst)

# without tissue edge in mind (incl_edge = FALSE), only for inj1
expr_est_without_edge_in_mind<- 
  ggpLayerExprEstimatesSAS(object_mouse, ids = "inj1", incl_edge = F, distance = dst)

# left plot
plotSurface(object_mouse, color_by = "clusters") + 
  ggpLayerSpatAnnOutline(object_mouse, ids = c("inj1", "inj2")) + 
  expr_est_with_edge_in_mind
  
# right plot
plotSurface(object_mouse, color_by = "clusters") + 
  ggpLayerSpatAnnOutline(object_mouse, ids = c("inj1", "inj2")) + 
  expr_est_without_edge_in_mind
```

Example 77 (r):
```r
# load injured mouse brain data 
object_mouse <- loadExampleObject("LMU_MCI", process = TRUE, meta = TRUE)

# "carelessly" set distance to "3mm"
dst <- "3mm"

# with tissue edge in mind (incl_edge = TRUE), only for inj1
expr_est_with_edge_in_mind <- 
  ggpLayerExprEstimatesSAS(object_mouse, ids = "inj1", incl_edge = T, distance = dst)

# without tissue edge in mind (incl_edge = FALSE), only for inj1
expr_est_without_edge_in_mind<- 
  ggpLayerExprEstimatesSAS(object_mouse, ids = "inj1", incl_edge = F, distance = dst)

# left plot
plotSurface(object_mouse, color_by = "clusters") + 
  ggpLayerSpatAnnOutline(object_mouse, ids = c("inj1", "inj2")) + 
  expr_est_with_edge_in_mind
  
# right plot
plotSurface(object_mouse, color_by = "clusters") + 
  ggpLayerSpatAnnOutline(object_mouse, ids = c("inj1", "inj2")) + 
  expr_est_without_edge_in_mind
```

Example 78 (unknown):
```unknown
identifyTissueOutline()
```

Example 79 (unknown):
```unknown
# left plot
# color by the meta feature that just contains the sample name
plotSurface(object_mouse, color_by = "sample")

# mess up the tissue_section variable manually 
object_mouse <- useVarForTissueOutline(object_mouse, var_name = "sample")

# right plot, distance = "3mm" transgresses the edge of the upper section
# because the two sections are not identified as separate sections
plotSurface(object_mouse, color_by = "tissue_section") + 
  ggpLayerExprEstimatesSAS(object_mouse, ids = "inj1", incl_edge = T, distance = dst)
```

Example 80 (r):
```r
# left plot
# color by the meta feature that just contains the sample name
plotSurface(object_mouse, color_by = "sample")

# mess up the tissue_section variable manually 
object_mouse <- useVarForTissueOutline(object_mouse, var_name = "sample")

# right plot, distance = "3mm" transgresses the edge of the upper section
# because the two sections are not identified as separate sections
plotSurface(object_mouse, color_by = "tissue_section") + 
  ggpLayerExprEstimatesSAS(object_mouse, ids = "inj1", incl_edge = T, distance = dst)
```

Example 81 (r):
```r
# left plot
# color by the meta feature that just contains the sample name
plotSurface(object_mouse, color_by = "sample")

# mess up the tissue_section variable manually 
object_mouse <- useVarForTissueOutline(object_mouse, var_name = "sample")

# right plot, distance = "3mm" transgresses the edge of the upper section
# because the two sections are not identified as separate sections
plotSurface(object_mouse, color_by = "tissue_section") + 
  ggpLayerExprEstimatesSAS(object_mouse, ids = "inj1", incl_edge = T, distance = dst)
```

Example 82 (unknown):
```unknown
# overwrite tissue_section again
object_mouse <- identifyTissueOutline(object_mouse)
```

Example 83 (r):
```r
# overwrite tissue_section again
object_mouse <- identifyTissueOutline(object_mouse)
```

Example 84 (r):
```r
# overwrite tissue_section again
object_mouse <- identifyTissueOutline(object_mouse)
```

Example 85 (unknown):
```unknown
## 02:07:12 Identifying tissue outline with `method = obs`.
```

Example 86 (unknown):
```unknown
## 02:07:12 Identifying tissue outline with `method = obs`.
```

Example 87 (unknown):
```unknown
# check on which tissue sections the annotations are located on
whichTissueSection(object_mouse, id = "inj1")
```

Example 88 (r):
```r
# check on which tissue sections the annotations are located on
whichTissueSection(object_mouse, id = "inj1")
```

Example 89 (r):
```r
# check on which tissue sections the annotations are located on
whichTissueSection(object_mouse, id = "inj1")
```

Example 90 (unknown):
```unknown
## [1] "tissue_section_2"
```

Example 91 (unknown):
```unknown
## [1] "tissue_section_2"
```

Example 92 (unknown):
```unknown
whichTissueSection(object_mouse, id = "inj2")
```

Example 93 (r):
```r
whichTissueSection(object_mouse, id = "inj2")
```

Example 94 (r):
```r
whichTissueSection(object_mouse, id = "inj2")
```

Example 95 (unknown):
```unknown
## [1] "tissue_section_1"
```

Example 96 (unknown):
```unknown
## [1] "tissue_section_1"
```

Example 97 (unknown):
```unknown
# left plot
plotSurface(object_mouse, color_by = "tissue_section") + 
  ggpLayerTissueOutline(object_mouse)

# set the distance way too high
# -> no problem, since it is cut of at the tissue edge (which is now properly defined)
dst_high <- "10mm"

ids <- c("inj1", "inj2")

# right plot
# plot both annotations on the surface
# a warning informs you that the distance was adjusted based on the tissue edge
plotSurface(object_mouse, color_by = "tissue_section") + 
  ggpLayerTissueOutline(object_mouse, line_size = ) + 
  ggpLayerSpatAnnOutline(object_mouse, ids = ids) + 
  ggpLayerExprEstimatesSAS(object_mouse, ids = ids, incl_edge = T, distance = dst_high) +
  ggpLayerSpatAnnPointer(
    object = object_mouse, 
    ids = c("inj1", "inj2"),
    ptr_lengths = c("0.75mm", "1.25mm"),
    ptr_angles = c(70, 270),
    ptr_arrow = ggplot2::arrow(length = unit(0.1, "inches")), 
    text_dist = 25, 
    text_size = 6
    )
```

Example 98 (r):
```r
# left plot
plotSurface(object_mouse, color_by = "tissue_section") + 
  ggpLayerTissueOutline(object_mouse)

# set the distance way too high
# -> no problem, since it is cut of at the tissue edge (which is now properly defined)
dst_high <- "10mm"

ids <- c("inj1", "inj2")

# right plot
# plot both annotations on the surface
# a warning informs you that the distance was adjusted based on the tissue edge
plotSurface(object_mouse, color_by = "tissue_section") + 
  ggpLayerTissueOutline(object_mouse, line_size = ) + 
  ggpLayerSpatAnnOutline(object_mouse, ids = ids) + 
  ggpLayerExprEstimatesSAS(object_mouse, ids = ids, incl_edge = T, distance = dst_high) +
  ggpLayerSpatAnnPointer(
    object = object_mouse, 
    ids = c("inj1", "inj2"),
    ptr_lengths = c("0.75mm", "1.25mm"),
    ptr_angles = c(70, 270),
    ptr_arrow = ggplot2::arrow(length = unit(0.1, "inches")), 
    text_dist = 25, 
    text_size = 6
    )
```

Example 99 (r):
```r
# left plot
plotSurface(object_mouse, color_by = "tissue_section") + 
  ggpLayerTissueOutline(object_mouse)

# set the distance way too high
# -> no problem, since it is cut of at the tissue edge (which is now properly defined)
dst_high <- "10mm"

ids <- c("inj1", "inj2")

# right plot
# plot both annotations on the surface
# a warning informs you that the distance was adjusted based on the tissue edge
plotSurface(object_mouse, color_by = "tissue_section") + 
  ggpLayerTissueOutline(object_mouse, line_size = ) + 
  ggpLayerSpatAnnOutline(object_mouse, ids = ids) + 
  ggpLayerExprEstimatesSAS(object_mouse, ids = ids, incl_edge = T, distance = dst_high) +
  ggpLayerSpatAnnPointer(
    object = object_mouse, 
    ids = c("inj1", "inj2"),
    ptr_lengths = c("0.75mm", "1.25mm"),
    ptr_angles = c(70, 270),
    ptr_arrow = ggplot2::arrow(length = unit(0.1, "inches")), 
    text_dist = 25, 
    text_size = 6
    )
```

Example 100 (python):
```python
## Warning in get_coords_df_sa(object = object, id = id, distance = dist,
## resolution = resolution, : Parameter `distance` equals ~758.74px and exceeds
## the distance from spatial annotation 'inj1' to the edge of tissue section
## 'tissue_section_2' where it is located on: 298.74px. The parameter was adjusted
## accordingly.
```

Example 101 (python):
```python
## Warning in get_coords_df_sa(object = object, id = id, distance = dist,
## resolution = resolution, : Parameter `distance` equals ~758.74px and exceeds
## the distance from spatial annotation 'inj1' to the edge of tissue section
## 'tissue_section_2' where it is located on: 298.74px. The parameter was adjusted
## accordingly.
```

Example 102 (python):
```python
## Warning in get_coords_df_sa(object = object, id = id, distance = dist,
## resolution = resolution, : Parameter `distance` equals ~758.74px and exceeds
## the distance from spatial annotation 'inj2' to the edge of tissue section
## 'tissue_section_1' where it is located on: 268.89px. The parameter was adjusted
## accordingly.
```

Example 103 (python):
```python
## Warning in get_coords_df_sa(object = object, id = id, distance = dist,
## resolution = resolution, : Parameter `distance` equals ~758.74px and exceeds
## the distance from spatial annotation 'inj2' to the edge of tissue section
## 'tissue_section_1' where it is located on: 268.89px. The parameter was adjusted
## accordingly.
```

---

## Spatial Measures • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/spatial-measures.html

**Contents:**
- Spatial Measures
- 1. Introduction
- 2. The pixel scale factor
  - 2.1 Visium
  - 2.2 MERFISH and Co
- 3. Working with distances
  - 3.1 Handling distance input and output
  - 3.2 Examples
- 4. Working with areas
  - 4.1 Handling area input and output
  - 4.2 Examples

Many questions researchers try to answer in spatial transcriptomics and image analysis are space related. Coordinates of the observations are often scaled to the resolution of the image that is currently in use. In case of the Visium platform, if one exchanges the tissue_lowres_image.png with the tissue_hires_image.png from the 10X Visium output, the coordinates of the barcoded spots are scaled accordingly to ensure that both, coordinates and image, stay aligned. Thus, coordinates can be used to answer spatial questions in relative but not in absolute measures. For instance, the statement: “The necrotic region spans an area of approximately 400pixels.” is useless. If pixels are used as a unit the area will always depend on the image resolution. This tutorial explains how SPATA2 computes the transition from pixel to SI units for the Visium platform with the pixel scale factor. Furthermore, it gives examples about how you can leverage working with SI distances.

To answer questions in absolute measures, distances must be converted to units of the *Système international d’unités (SI). That is, micrometers, millimeters, centimeters, etc. This is possible as most spatial -omic studies come with a ground truth.

In case of 10X Visium this ground truth is the center to center distance between two adjacent barcoded spots which is always 100um. Using this information, the actual distances and areas can be computed with a pixel scale factor. This factor is computed automatically by initiateSpataObjectVisium().

(If you have multiple images registered in your SPATA2 object, note that, by default, the pixel scale factor from the active image is used.)

The term pixel scale factor derives from a time where SPATA2 was solely thought to work with Visium datasets. It has been expanded to include other platforms such as MERFISH which provides coordinates of cells in micrometer units. If the platform provides the coordinates of its observations in SI units the pixel scale factor theoretically isn’t required but for the code of SPATA2 to work, such a scale factor must exist in the SPATA2object. Therefore, it is set automatically by the respective initiateSpataObject*() function. E.g. in MERFISH data, the x- and y-coordinates are provided in um units. Hence, the pixel scale factor of SPATA2 objects initiated with initiateSpataObjectMERFISH() is always 1mm/px.

Multiple functions take arguments that, in some way, refer to distance measures. SPATA2 makes use of the units package to work with distances. If not explained otherwise in the documentation you can provide the distance in pixel or in SI units. Behind the scenes input is converted to pixel and aligned with the current resolution. 4.1 Converting distances gives some examples of how this is done.

Every SI unit of length is a valid distance unit.

Pixel is not a valid distance unit in units. Pixel, however, are important in image analysis. SPATA2 provides the wrappers needed to reconcile both. They are named according to the unit of interest. To transform between pixel and SI units of length the SPATA2 object must be provided as the scale factor is needed. See the documentation of ?is_dist to obtain more information on how distance values must be specified.

The following are a few examples of where actual distances might come into play.

In addition to distances, areas can be computed, too. This becomes interesting, for instance, if the area of an image annotation is of relevance to the biological question.

Pixel are by definition squares which means that all sides are of the same length. This property is used in SPATA2 to use pixel as a unit of distance. It can, however, be a unit of area, too. E.g. 4px with a side length of 1um cover an area of 4um2 or an area of 4px. However, the number of pixels that cover a specific area again depends on the resolution of the image. Again, SPATA2 implements SI units of area.

Pixel is not among them. SPATA2 allows resolution dependent conversion from pixel to SI units and vice versa. As pixel are squares of equal sizes the scale factor used for distance conversion can be used in its squared form.

Functions that convert areas are named similar to those that convert distances. If pixels are involved, the SPATA2 object must be specified as the scale factor is needed.

Compute the area that is covered by the tissue sample. Note that tissue area is computed by tissue section which requires the tissue outline as computed by identifyTissueOutline(). Note that when the tissue outline computed with the observations is used the returned area is an approximation of what can be seen on the image. Using method = 'image' gives slightly more exact outputs if the tissue is appropriately recognized.

Compute the area that is covered by different image annotations and filter accordingly. Extracting the values can be used for further subsetting.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
spatial-measures.Rmd
```

Example 2 (unknown):
```unknown
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data (and rename an image for this tutorial)
object_t275 <-
  loadExampleObject("UKF275T") %>% 
  renameImage(img_name = "image1", new_img_name = "lowres")

text_size <- theme(text = element_text(size = 17.5))

plotImage(object_t275, img_name = "lowres") + 
  text_size + 
  labs(subtitle = "Normal resolution")

# very_low_res image has been registered using `registerImage()`
plotImage(object_t275, img_name = "very_low_res") + 
  text_size + 
  labs(subtitle = "Very low resolution")
```

Example 3 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data (and rename an image for this tutorial)
object_t275 <-
  loadExampleObject("UKF275T") %>% 
  renameImage(img_name = "image1", new_img_name = "lowres")

text_size <- theme(text = element_text(size = 17.5))

plotImage(object_t275, img_name = "lowres") + 
  text_size + 
  labs(subtitle = "Normal resolution")

# very_low_res image has been registered using `registerImage()`
plotImage(object_t275, img_name = "very_low_res") + 
  text_size + 
  labs(subtitle = "Very low resolution")
```

Example 4 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data (and rename an image for this tutorial)
object_t275 <-
  loadExampleObject("UKF275T") %>% 
  renameImage(img_name = "image1", new_img_name = "lowres")

text_size <- theme(text = element_text(size = 17.5))

plotImage(object_t275, img_name = "lowres") + 
  text_size + 
  labs(subtitle = "Normal resolution")

# very_low_res image has been registered using `registerImage()`
plotImage(object_t275, img_name = "very_low_res") + 
  text_size + 
  labs(subtitle = "Very low resolution")
```

Example 5 (unknown):
```unknown
initiateSpataObjectVisium()
```

Example 6 (unknown):
```unknown
# how many um is one pixel in side lengths
getPixelScaleFactor(object_t275, unit = "um")
```

Example 7 (r):
```r
# how many um is one pixel in side lengths
getPixelScaleFactor(object_t275, unit = "um")
```

Example 8 (r):
```r
# how many um is one pixel in side lengths
getPixelScaleFactor(object_t275, unit = "um")
```

Example 9 (unknown):
```unknown
## [1] 13.68328
## attr(,"unit")
## [1] "um/px"
```

Example 10 (unknown):
```unknown
## [1] 13.68328
## attr(,"unit")
## [1] "um/px"
```

Example 11 (unknown):
```unknown
# how many pixel is one um in side lengths
getPixelScaleFactor(object_t275, unit = "um", switch = TRUE)
```

Example 12 (r):
```r
# how many pixel is one um in side lengths
getPixelScaleFactor(object_t275, unit = "um", switch = TRUE)
```

Example 13 (r):
```r
# how many pixel is one um in side lengths
getPixelScaleFactor(object_t275, unit = "um", switch = TRUE)
```

Example 14 (unknown):
```unknown
## [1] 0.07308187
## attr(,"unit")
## [1] "px/um"
```

Example 15 (unknown):
```unknown
## [1] 0.07308187
## attr(,"unit")
## [1] "px/um"
```

Example 16 (unknown):
```unknown
# by default the pixel scale factor of the active image is used
getImageNames(object_t275)
```

Example 17 (r):
```r
# by default the pixel scale factor of the active image is used
getImageNames(object_t275)
```

Example 18 (r):
```r
# by default the pixel scale factor of the active image is used
getImageNames(object_t275)
```

Example 19 (unknown):
```unknown
## [1] "lowres"       "very_low_res"
```

Example 20 (unknown):
```unknown
## [1] "lowres"       "very_low_res"
```

Example 21 (unknown):
```unknown
# which is image 'lowres' in this example
activeImage(object_t275)
```

Example 22 (r):
```r
# which is image 'lowres' in this example
activeImage(object_t275)
```

Example 23 (r):
```r
# which is image 'lowres' in this example
activeImage(object_t275)
```

Example 24 (unknown):
```unknown
## [1] "lowres"
```

Example 25 (unknown):
```unknown
## [1] "lowres"
```

Example 26 (unknown):
```unknown
# how many um is one pixel in side lengths in case of an even lower resolution?
getPixelScaleFactor(object_t275, unit = "um", img_name = "very_low_res")
```

Example 27 (r):
```r
# how many um is one pixel in side lengths in case of an even lower resolution?
getPixelScaleFactor(object_t275, unit = "um", img_name = "very_low_res")
```

Example 28 (r):
```r
# how many um is one pixel in side lengths in case of an even lower resolution?
getPixelScaleFactor(object_t275, unit = "um", img_name = "very_low_res")
```

Example 29 (unknown):
```unknown
## [1] 78.94202
## attr(,"unit")
## [1] "um/px"
```

Example 30 (unknown):
```unknown
## [1] 78.94202
## attr(,"unit")
## [1] "um/px"
```

Example 31 (unknown):
```unknown
initiateSpataObject*()
```

Example 32 (unknown):
```unknown
initiateSpataObjectMERFISH()
```

Example 33 (unknown):
```unknown
validUnitsOfLength()
##  nanometer micrometer millimeter centimeter  decimeter      meter      pixel 
##       "nm"       "um"       "mm"       "cm"       "dm"        "m"       "px"

validUnitsOfLengthSI()
##  nanometer micrometer millimeter centimeter  decimeter      meter 
##       "nm"       "um"       "mm"       "cm"       "dm"        "m"

# wrappers around units::set_units()
as_micrometer(input = "4mm")
## 4000 [um]

as_millimeter(input = "4cm")
## 40 [mm]
```

Example 34 (r):
```r
validUnitsOfLength()
##  nanometer micrometer millimeter centimeter  decimeter      meter      pixel 
##       "nm"       "um"       "mm"       "cm"       "dm"        "m"       "px"

validUnitsOfLengthSI()
##  nanometer micrometer millimeter centimeter  decimeter      meter 
##       "nm"       "um"       "mm"       "cm"       "dm"        "m"

# wrappers around units::set_units()
as_micrometer(input = "4mm")
## 4000 [um]

as_millimeter(input = "4cm")
## 40 [mm]
```

Example 35 (r):
```r
validUnitsOfLength()
##  nanometer micrometer millimeter centimeter  decimeter      meter      pixel 
##       "nm"       "um"       "mm"       "cm"       "dm"        "m"       "px"

validUnitsOfLengthSI()
##  nanometer micrometer millimeter centimeter  decimeter      meter 
##       "nm"       "um"       "mm"       "cm"       "dm"        "m"

# wrappers around units::set_units()
as_micrometer(input = "4mm")
## 4000 [um]

as_millimeter(input = "4cm")
## 40 [mm]
```

Example 36 (python):
```python
### convert from si -> pixel

# example 1: a simple string works
as_pixel(input = "4mm", object = object_t275)
## [1] 292.3275
## attr(,"unit")
## [1] "px"

# example 2: a unit object works, too
unit_input <- units::set_units(x = 4, value = "mm")

unit_input
## 4 [mm]

class(unit_input)
## [1] "units"

as_pixel(input = unit_input, object = object_t275)
## [1] 292.3275
## attr(,"unit")
## [1] "px"

### convert from pixel -> si

# example 1: simple numeric input is interpreted as pixel
as_millimeter(
  input = c(100, 200, 300), 
  object = object_t275
  )
## Units: [mm]
## [1] 1.368328 2.736657 4.104985
# example 2: strings with px suffix work, too
as_micrometer(
  input = c("50px", "200px", "800px"), 
  object = object_t275
)
## Units: [um]
## [1]   684.1642  2736.6568 10946.6271
```

Example 37 (r):
```r
### convert from si -> pixel

# example 1: a simple string works
as_pixel(input = "4mm", object = object_t275)
## [1] 292.3275
## attr(,"unit")
## [1] "px"

# example 2: a unit object works, too
unit_input <- units::set_units(x = 4, value = "mm")

unit_input
## 4 [mm]

class(unit_input)
## [1] "units"

as_pixel(input = unit_input, object = object_t275)
## [1] 292.3275
## attr(,"unit")
## [1] "px"

### convert from pixel -> si

# example 1: simple numeric input is interpreted as pixel
as_millimeter(
  input = c(100, 200, 300), 
  object = object_t275
  )
## Units: [mm]
## [1] 1.368328 2.736657 4.104985
# example 2: strings with px suffix work, too
as_micrometer(
  input = c("50px", "200px", "800px"), 
  object = object_t275
)
## Units: [um]
## [1]   684.1642  2736.6568 10946.6271
```

Example 38 (r):
```r
### convert from si -> pixel

# example 1: a simple string works
as_pixel(input = "4mm", object = object_t275)
## [1] 292.3275
## attr(,"unit")
## [1] "px"

# example 2: a unit object works, too
unit_input <- units::set_units(x = 4, value = "mm")

unit_input
## 4 [mm]

class(unit_input)
## [1] "units"

as_pixel(input = unit_input, object = object_t275)
## [1] 292.3275
## attr(,"unit")
## [1] "px"

### convert from pixel -> si

# example 1: simple numeric input is interpreted as pixel
as_millimeter(
  input = c(100, 200, 300), 
  object = object_t275
  )
## Units: [mm]
## [1] 1.368328 2.736657 4.104985
# example 2: strings with px suffix work, too
as_micrometer(
  input = c("50px", "200px", "800px"), 
  object = object_t275
)
## Units: [um]
## [1]   684.1642  2736.6568 10946.6271
```

Example 39 (python):
```python
# specifying x- and y-range while handling images
xrange = c("2.5mm", "6.5mm")
yrange = c("0.5mm", "4.5mm")

# where to set the breaks is a measure of distance, too
breaks <- str_c(0:8, "mm")

# vector of valid distance inputs
print(breaks)
```

Example 40 (r):
```r
# specifying x- and y-range while handling images
xrange = c("2.5mm", "6.5mm")
yrange = c("0.5mm", "4.5mm")

# where to set the breaks is a measure of distance, too
breaks <- str_c(0:8, "mm")

# vector of valid distance inputs
print(breaks)
```

Example 41 (r):
```r
# specifying x- and y-range while handling images
xrange = c("2.5mm", "6.5mm")
yrange = c("0.5mm", "4.5mm")

# where to set the breaks is a measure of distance, too
breaks <- str_c(0:8, "mm")

# vector of valid distance inputs
print(breaks)
```

Example 42 (unknown):
```unknown
## [1] "0mm" "1mm" "2mm" "3mm" "4mm" "5mm" "6mm" "7mm" "8mm"
```

Example 43 (unknown):
```unknown
## [1] "0mm" "1mm" "2mm" "3mm" "4mm" "5mm" "6mm" "7mm" "8mm"
```

Example 44 (unknown):
```unknown
axes_add_on <- ggpLayerAxesSI(object_t275, unit = "mm", breaks = breaks)

rect_add_on <- 
  ggpLayerRect(
    object = object_t275, 
    xrange = xrange, 
    yrange = yrange
    )

plotImage(object = object_t275) + 
  rect_add_on +
  axes_add_on + 
  text_size

plotImage(
  object = object_t275,
  xrange = xrange, # crop the image with distance input
  yrange = yrange  # crop the image with distance input
  ) + 
  text_size
```

Example 45 (r):
```r
axes_add_on <- ggpLayerAxesSI(object_t275, unit = "mm", breaks = breaks)

rect_add_on <- 
  ggpLayerRect(
    object = object_t275, 
    xrange = xrange, 
    yrange = yrange
    )

plotImage(object = object_t275) + 
  rect_add_on +
  axes_add_on + 
  text_size

plotImage(
  object = object_t275,
  xrange = xrange, # crop the image with distance input
  yrange = yrange  # crop the image with distance input
  ) + 
  text_size
```

Example 46 (r):
```r
axes_add_on <- ggpLayerAxesSI(object_t275, unit = "mm", breaks = breaks)

rect_add_on <- 
  ggpLayerRect(
    object = object_t275, 
    xrange = xrange, 
    yrange = yrange
    )

plotImage(object = object_t275) + 
  rect_add_on +
  axes_add_on + 
  text_size

plotImage(
  object = object_t275,
  xrange = xrange, # crop the image with distance input
  yrange = yrange  # crop the image with distance input
  ) + 
  text_size
```

Example 47 (unknown):
```unknown
plotImage(object_t275) + 
  ggpLayerAxesSI(object_t275, unit = "mm", breaks = breaks) + 
  ggpLayerSpatAnnOutline(object_t275, ids = "img_ann_1", fill = "orange") + 
  ggpLayerHorizonSAS(object_t275, id = "img_ann_1", distance = "1mm") + 
  ggpLayerScaleBarSI(object_t275, sb_dist = "1mm", sb_pos = c("5.5mm", "7.5mm"), text_size = 15, text_nudge_y = 10) + 
  text_size
```

Example 48 (r):
```r
plotImage(object_t275) + 
  ggpLayerAxesSI(object_t275, unit = "mm", breaks = breaks) + 
  ggpLayerSpatAnnOutline(object_t275, ids = "img_ann_1", fill = "orange") + 
  ggpLayerHorizonSAS(object_t275, id = "img_ann_1", distance = "1mm") + 
  ggpLayerScaleBarSI(object_t275, sb_dist = "1mm", sb_pos = c("5.5mm", "7.5mm"), text_size = 15, text_nudge_y = 10) + 
  text_size
```

Example 49 (r):
```r
plotImage(object_t275) + 
  ggpLayerAxesSI(object_t275, unit = "mm", breaks = breaks) + 
  ggpLayerSpatAnnOutline(object_t275, ids = "img_ann_1", fill = "orange") + 
  ggpLayerHorizonSAS(object_t275, id = "img_ann_1", distance = "1mm") + 
  ggpLayerScaleBarSI(object_t275, sb_dist = "1mm", sb_pos = c("5.5mm", "7.5mm"), text_size = 15, text_nudge_y = 10) + 
  text_size
```

Example 50 (unknown):
```unknown
validUnitsOfArea()
```

Example 51 (r):
```r
validUnitsOfArea()
```

Example 52 (r):
```r
validUnitsOfArea()
```

Example 53 (unknown):
```unknown
## [1] "nm2" "um2" "mm2" "cm2" "dm2" "m2"  "px"
```

Example 54 (unknown):
```unknown
## [1] "nm2" "um2" "mm2" "cm2" "dm2" "m2"  "px"
```

Example 55 (unknown):
```unknown
validUnitsOfAreaSI()
```

Example 56 (r):
```r
validUnitsOfAreaSI()
```

Example 57 (r):
```r
validUnitsOfAreaSI()
```

Example 58 (unknown):
```unknown
## [1] "nm2" "um2" "mm2" "cm2" "dm2" "m2"
```

Example 59 (unknown):
```unknown
## [1] "nm2" "um2" "mm2" "cm2" "dm2" "m2"
```

Example 60 (unknown):
```unknown
getPixelScaleFactor(object_t275, unit = "um2", img_name = "lowres")
```

Example 61 (r):
```r
getPixelScaleFactor(object_t275, unit = "um2", img_name = "lowres")
```

Example 62 (r):
```r
getPixelScaleFactor(object_t275, unit = "um2", img_name = "lowres")
```

Example 63 (unknown):
```unknown
## [1] 187.2323
## attr(,"unit")
## [1] "um2/px"
```

Example 64 (unknown):
```unknown
## [1] 187.2323
## attr(,"unit")
## [1] "um2/px"
```

Example 65 (unknown):
```unknown
# more um2 per pixel in the very low resolution image 
# -> pixels are smaller
getPixelScaleFactor(object_t275, unit = "um2", img_name = "very_low_res")
```

Example 66 (r):
```r
# more um2 per pixel in the very low resolution image 
# -> pixels are smaller
getPixelScaleFactor(object_t275, unit = "um2", img_name = "very_low_res")
```

Example 67 (r):
```r
# more um2 per pixel in the very low resolution image 
# -> pixels are smaller
getPixelScaleFactor(object_t275, unit = "um2", img_name = "very_low_res")
```

Example 68 (unknown):
```unknown
## [1] 6231.843
## attr(,"unit")
## [1] "um2/px"
```

Example 69 (unknown):
```unknown
## [1] 6231.843
## attr(,"unit")
## [1] "um2/px"
```

Example 70 (unknown):
```unknown
# numeric input is interpreted as pixel
as_millimeter2(input = c(200, 400, 4000, 50000), object = object_t275)
```

Example 71 (r):
```r
# numeric input is interpreted as pixel
as_millimeter2(input = c(200, 400, 4000, 50000), object = object_t275)
```

Example 72 (r):
```r
# numeric input is interpreted as pixel
as_millimeter2(input = c(200, 400, 4000, 50000), object = object_t275)
```

Example 73 (unknown):
```unknown
## Units: [mm^2]
## [1] 0.03744645 0.07489290 0.74892903 9.36161289
```

Example 74 (unknown):
```unknown
## Units: [mm^2]
## [1] 0.03744645 0.07489290 0.74892903 9.36161289
```

Example 75 (unknown):
```unknown
# if character, different units can be specified as input
as_centimeter2(input = c("4mm2", "400px"), object = object_t275)
```

Example 76 (r):
```r
# if character, different units can be specified as input
as_centimeter2(input = c("4mm2", "400px"), object = object_t275)
```

Example 77 (r):
```r
# if character, different units can be specified as input
as_centimeter2(input = c("4mm2", "400px"), object = object_t275)
```

Example 78 (unknown):
```unknown
## Units: [cm^2]
## [1] 0.040000000 0.000748929
```

Example 79 (unknown):
```unknown
## Units: [cm^2]
## [1] 0.040000000 0.000748929
```

Example 80 (unknown):
```unknown
# process the diet example object
object_t313 <- identifyTissueOutline(example_data$object_UKF313T_diet)

# set ids of example spatial annotations
ids <- c("necrotic_area", "necrotic_edge", "necrotic_edge2")

plotSpatialAnnotations(object_t313, ids = ids, nrow = 1)
```

Example 81 (r):
```r
# process the diet example object
object_t313 <- identifyTissueOutline(example_data$object_UKF313T_diet)

# set ids of example spatial annotations
ids <- c("necrotic_area", "necrotic_edge", "necrotic_edge2")

plotSpatialAnnotations(object_t313, ids = ids, nrow = 1)
```

Example 82 (r):
```r
# process the diet example object
object_t313 <- identifyTissueOutline(example_data$object_UKF313T_diet)

# set ids of example spatial annotations
ids <- c("necrotic_area", "necrotic_edge", "necrotic_edge2")

plotSpatialAnnotations(object_t313, ids = ids, nrow = 1)
```

Example 83 (unknown):
```unknown
identifyTissueOutline()
```

Example 84 (unknown):
```unknown
method = 'image'
```

Example 85 (unknown):
```unknown
# process the diet example object
object_mouse <- loadExampleObject("LMU_MCI")

object_mouse <- identifyTissueOutline(object_mouse)

# get tissue area by tisse section
getTissueArea(object_mouse, unit = "mm2")
```

Example 86 (r):
```r
# process the diet example object
object_mouse <- loadExampleObject("LMU_MCI")

object_mouse <- identifyTissueOutline(object_mouse)

# get tissue area by tisse section
getTissueArea(object_mouse, unit = "mm2")
```

Example 87 (r):
```r
# process the diet example object
object_mouse <- loadExampleObject("LMU_MCI")

object_mouse <- identifyTissueOutline(object_mouse)

# get tissue area by tisse section
getTissueArea(object_mouse, unit = "mm2")
```

Example 88 (unknown):
```unknown
## Units: [mm^2]
## tissue_section_1 tissue_section_2 
##         6.349445         7.945489
```

Example 89 (unknown):
```unknown
## Units: [mm^2]
## tissue_section_1 tissue_section_2 
##         6.349445         7.945489
```

Example 90 (unknown):
```unknown
getTissueArea(object_t313, unit = "mm2")
```

Example 91 (r):
```r
getTissueArea(object_t313, unit = "mm2")
```

Example 92 (r):
```r
getTissueArea(object_t313, unit = "mm2")
```

Example 93 (unknown):
```unknown
## 29.67623 [mm^2]
```

Example 94 (unknown):
```unknown
## 29.67623 [mm^2]
```

Example 95 (unknown):
```unknown
# left 
plotImage(object_t313, unit = "mm") + ggpLayerTissueOutline(object_t313)

# right
plotImage(object_mouse, unit = "mm") + ggpLayerTissueOutline(object_mouse)
```

Example 96 (r):
```r
# left 
plotImage(object_t313, unit = "mm") + ggpLayerTissueOutline(object_t313)

# right
plotImage(object_mouse, unit = "mm") + ggpLayerTissueOutline(object_mouse)
```

Example 97 (r):
```r
# left 
plotImage(object_t313, unit = "mm") + ggpLayerTissueOutline(object_t313)

# right
plotImage(object_mouse, unit = "mm") + ggpLayerTissueOutline(object_mouse)
```

Example 98 (python):
```python
# use the three necrotic ids from above
spat_ann_areas <- 
  getSpatAnnArea(object = object_t313, ids = ids, unit = "mm2")

print(spat_ann_areas)
```

Example 99 (r):
```r
# use the three necrotic ids from above
spat_ann_areas <- 
  getSpatAnnArea(object = object_t313, ids = ids, unit = "mm2")

print(spat_ann_areas)
```

Example 100 (r):
```r
# use the three necrotic ids from above
spat_ann_areas <- 
  getSpatAnnArea(object = object_t313, ids = ids, unit = "mm2")

print(spat_ann_areas)
```

Example 101 (unknown):
```unknown
## Units: [mm^2]
##  necrotic_area  necrotic_edge necrotic_edge2 
##      6.1849516      0.4618869      0.6252351
```

Example 102 (unknown):
```unknown
## Units: [mm^2]
##  necrotic_area  necrotic_edge necrotic_edge2 
##      6.1849516      0.4618869      0.6252351
```

Example 103 (python):
```python
threshold <- units::set_units(x = 1, value = "mm2")

# keep only those with an area smaller than 1mm2
print(spat_ann_areas[spat_ann_areas < threshold])
```

Example 104 (r):
```r
threshold <- units::set_units(x = 1, value = "mm2")

# keep only those with an area smaller than 1mm2
print(spat_ann_areas[spat_ann_areas < threshold])
```

Example 105 (r):
```r
threshold <- units::set_units(x = 1, value = "mm2")

# keep only those with an area smaller than 1mm2
print(spat_ann_areas[spat_ann_areas < threshold])
```

Example 106 (unknown):
```unknown
## Units: [mm^2]
##  necrotic_edge necrotic_edge2 
##      0.4618869      0.6252351
```

Example 107 (unknown):
```unknown
## Units: [mm^2]
##  necrotic_edge necrotic_edge2 
##      0.4618869      0.6252351
```

---

## Using Spatial Annotations • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/using-spatial-annotations.html

**Contents:**
- Using Spatial Annotations
- 1. Introduction
- 2. Image subsetting
- 3. Inferring expression gradients
- 3. Core, Environment and Periphery
- 4. Using external coordinate data.frames

This vignette exemplifies how to use Spatial Annotations in SPATA2. It builds on the spatial annotations created in the vignette creating spatial annotations.

Spatial annotations annotate space which can be directly translated into the image regardless of the annotation was drawn based on histomorphological features (Image Annotations) or numeric and grouping features (Numeric- and GroupAnnotations). The annotated space can be used to obtain image sections cropped to only include the annotated area. getSpatialAnnotation() extracts an object of class SpatialAnnotation.

By default, the image is cropped in a way that only the annotation is included.

The argument expand can be used with getSpatialAnnotation(), too, in order to manipulate with how much extra space the image is cropped. This works in pixel as well as with SPATA2’s SI unit system.

The borders of spatial annotations can be used as reference points to analyze expression of numeric features (e.g. gene expression) as a function of distance to the annotated areas. The figure below illustrates the concept.

Inferring expression as function of distance is part of the Spatial Gradient Screening algorithm (SAS). Therefore, functions related to this concept feature the acronym Sas such as plotSasLineplot() or plotSasHeatmap().

If the number of features displayed becomes too high for a lineplot switch to plotSasHeatmap().

The concept of Spatial Annotation Screening differentiates three types of areas when working with spatial annotations:

By default distance is the maximum of distances between the objects observations (here, barcoded spots) to their respective closest annotation border. In the case of the three necrotic annotations the maximum distance is approximately 2mm.

This is referred to as distance to edge (dte) as observations up to the tissue’s edge are included. If your hypothesis requires a specific distance parameter up to which the expression gradient is inferred use the distance parameter. Fig.6 visualizes the differences in the set up.

Another aspect to consider is the core parameter. Depending on whether it is set to core = TRUE or core = FALSE the inside of the annotation is included in the gradient. It depends on the circumstances and your hypothesis whether it makes sense to include the core or not. In case of the necrotic areas we decided to set core = FALSE since we were particularly interested in the reaction of the surrounding of the necrotic areas.

You can relate spatial annotations to observations that do not live in the SPATA2 object but in a separate data.frame. Only requirements are that the data.frame contains x- and y- coordinates scaled to the resolution of the active image (if there is one) and a variable called barcodes identifying each observation uniquely.

Use sc_input as input for argument coords_df of getCoordsDfSA(). This way, not the coordinates stored in the SPATA2 objects are used but the ones you provide.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
using-spatial-annotations.Rmd
```

Example 2 (unknown):
```unknown
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt data
object_t313 <- loadExampleObject("UKF313T", process = TRUE, meta = TRUE)
```

Example 3 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt data
object_t313 <- loadExampleObject("UKF313T", process = TRUE, meta = TRUE)
```

Example 4 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt data
object_t313 <- loadExampleObject("UKF313T", process = TRUE, meta = TRUE)
```

Example 5 (unknown):
```unknown
getSpatialAnnotation()
```

Example 6 (unknown):
```unknown
SpatialAnnotation
```

Example 7 (unknown):
```unknown
# obtain the IDs of all spatial annotations
getSpatAnnIds(object_t313)
```

Example 8 (r):
```r
# obtain the IDs of all spatial annotations
getSpatAnnIds(object_t313)
```

Example 9 (r):
```r
# obtain the IDs of all spatial annotations
getSpatAnnIds(object_t313)
```

Example 10 (unknown):
```unknown
## [1] "necrotic_area"          "necrotic_center"        "necrotic_edge"         
## [4] "necrotic_edge2"         "necrotic_edge2_transgr"
```

Example 11 (unknown):
```unknown
## [1] "necrotic_area"          "necrotic_center"        "necrotic_edge"         
## [4] "necrotic_edge2"         "necrotic_edge2_transgr"
```

Example 12 (unknown):
```unknown
necrotic_area <- 
  getSpatialAnnotation(
    object = object_t313,
    id = "necrotic_area", 
    add_image = T
    )

# print summary 
necrotic_area
```

Example 13 (r):
```r
necrotic_area <- 
  getSpatialAnnotation(
    object = object_t313,
    id = "necrotic_area", 
    add_image = T
    )

# print summary 
necrotic_area
```

Example 14 (r):
```r
necrotic_area <- 
  getSpatialAnnotation(
    object = object_t313,
    id = "necrotic_area", 
    add_image = T
    )

# print summary 
necrotic_area
```

Example 15 (python):
```python
## An object of class SpatialAnnotation
## ID:  necrotic_area 
## Sample:  UKF313T 
## Memory: 1.53 Mb
## Tags:  necrotic, compr 
## Area information:
##    outer :  286  vertices
##    inner1 :  235  vertices
## Cropped image dimensions (WxHxC):  238 x 250 x 3
```

Example 16 (python):
```python
## An object of class SpatialAnnotation
## ID:  necrotic_area 
## Sample:  UKF313T 
## Memory: 1.53 Mb
## Tags:  necrotic, compr 
## Area information:
##    outer :  286  vertices
##    inner1 :  235  vertices
## Cropped image dimensions (WxHxC):  238 x 250 x 3
```

Example 17 (unknown):
```unknown
# print slot names
slotNames(necrotic_area)
```

Example 18 (r):
```r
# print slot names
slotNames(necrotic_area)
```

Example 19 (r):
```r
# print slot names
slotNames(necrotic_area)
```

Example 20 (unknown):
```unknown
## [1] "parent_name" "area"        "id"          "image"       "image_info" 
## [6] "misc"        "sample"      "tags"        "version"
```

Example 21 (unknown):
```unknown
## [1] "parent_name" "area"        "id"          "image"       "image_info" 
## [6] "misc"        "sample"      "tags"        "version"
```

Example 22 (python):
```python
# visualize from the SPATA2 object, with expand = 0
plotSpatialAnnotations(object_t313, ids = "necrotic_area", expand = 0, fill = NA)

# expand = 0 is how the image is extracted when extracting the spatial annotation
# (in SPATA2, images are plotted upside down to fit into the cartesian coordinate system)
plot(EBImage::flip(necrotic_area@image))
```

Example 23 (r):
```r
# visualize from the SPATA2 object, with expand = 0
plotSpatialAnnotations(object_t313, ids = "necrotic_area", expand = 0, fill = NA)

# expand = 0 is how the image is extracted when extracting the spatial annotation
# (in SPATA2, images are plotted upside down to fit into the cartesian coordinate system)
plot(EBImage::flip(necrotic_area@image))
```

Example 24 (r):
```r
# visualize from the SPATA2 object, with expand = 0
plotSpatialAnnotations(object_t313, ids = "necrotic_area", expand = 0, fill = NA)

# expand = 0 is how the image is extracted when extracting the spatial annotation
# (in SPATA2, images are plotted upside down to fit into the cartesian coordinate system)
plot(EBImage::flip(necrotic_area@image))
```

Example 25 (unknown):
```unknown
getSpatialAnnotation()
```

Example 26 (python):
```python
# visualize from the SPATA2 object, with expand = 0
plotSpatialAnnotations(
  object = object_t313,
  ids = "necrotic_area", 
  expand = "500um", 
  fill = NA, 
  sb_dist = "500um", 
  sb_pos = c("4.5mm", "3mm")
  )

necrotic_area_expanded <- 
  getSpatialAnnotation(
    object = object_t313,
    id = "necrotic_area", 
    add_image = T, 
    expand = "500um"
    )

expanded_image <- EBImage::flip(necrotic_area_expanded@image)

plot(expanded_image)
```

Example 27 (r):
```r
# visualize from the SPATA2 object, with expand = 0
plotSpatialAnnotations(
  object = object_t313,
  ids = "necrotic_area", 
  expand = "500um", 
  fill = NA, 
  sb_dist = "500um", 
  sb_pos = c("4.5mm", "3mm")
  )

necrotic_area_expanded <- 
  getSpatialAnnotation(
    object = object_t313,
    id = "necrotic_area", 
    add_image = T, 
    expand = "500um"
    )

expanded_image <- EBImage::flip(necrotic_area_expanded@image)

plot(expanded_image)
```

Example 28 (r):
```r
# visualize from the SPATA2 object, with expand = 0
plotSpatialAnnotations(
  object = object_t313,
  ids = "necrotic_area", 
  expand = "500um", 
  fill = NA, 
  sb_dist = "500um", 
  sb_pos = c("4.5mm", "3mm")
  )

necrotic_area_expanded <- 
  getSpatialAnnotation(
    object = object_t313,
    id = "necrotic_area", 
    add_image = T, 
    expand = "500um"
    )

expanded_image <- EBImage::flip(necrotic_area_expanded@image)

plot(expanded_image)
```

Example 29 (unknown):
```unknown
necrotic_ids <- c("necrotic_area", "necrotic_edge", "necrotic_edge2")

# obtain distance data relative to spatial annotations (SA) with getCoordsDfSA()
coords_df <- 
  getCoordsDfSA(object_t313, ids = necrotic_ids, unit = "mm", binwidth = "200um", core0 = T) 

# add distance to necrosis as meta feature to the SPATA2 object
# to make them accessible for other functions
object_t313 <- 
  addFeatures(object_t313, feature_df = coords_df[,c("barcodes", "dist", "bins_dist")], overwrite = T)

# create ggproto layer for further surface plots
necrotic_outline <- 
  ggpLayerSpatAnnOutline(object_t313, ids = necrotic_ids, incl_edge = T, fill = "grey")

sas_screning <- 
  ggpLayerScreeningDirectionSAS(object_t313, ids = necrotic_ids, line_size = 0.75)

# show plots 
plotImage(object_t313) + 
  necrotic_outline + 
  sas_screning

plotSurface(object_t313, color_by = "dist", pt_clrsp = "plasma") + 
  necrotic_outline + 
  sas_screning + 
  labs(color = "Dist [mm]")
```

Example 30 (r):
```r
necrotic_ids <- c("necrotic_area", "necrotic_edge", "necrotic_edge2")

# obtain distance data relative to spatial annotations (SA) with getCoordsDfSA()
coords_df <- 
  getCoordsDfSA(object_t313, ids = necrotic_ids, unit = "mm", binwidth = "200um", core0 = T) 

# add distance to necrosis as meta feature to the SPATA2 object
# to make them accessible for other functions
object_t313 <- 
  addFeatures(object_t313, feature_df = coords_df[,c("barcodes", "dist", "bins_dist")], overwrite = T)

# create ggproto layer for further surface plots
necrotic_outline <- 
  ggpLayerSpatAnnOutline(object_t313, ids = necrotic_ids, incl_edge = T, fill = "grey")

sas_screning <- 
  ggpLayerScreeningDirectionSAS(object_t313, ids = necrotic_ids, line_size = 0.75)

# show plots 
plotImage(object_t313) + 
  necrotic_outline + 
  sas_screning

plotSurface(object_t313, color_by = "dist", pt_clrsp = "plasma") + 
  necrotic_outline + 
  sas_screning + 
  labs(color = "Dist [mm]")
```

Example 31 (r):
```r
necrotic_ids <- c("necrotic_area", "necrotic_edge", "necrotic_edge2")

# obtain distance data relative to spatial annotations (SA) with getCoordsDfSA()
coords_df <- 
  getCoordsDfSA(object_t313, ids = necrotic_ids, unit = "mm", binwidth = "200um", core0 = T) 

# add distance to necrosis as meta feature to the SPATA2 object
# to make them accessible for other functions
object_t313 <- 
  addFeatures(object_t313, feature_df = coords_df[,c("barcodes", "dist", "bins_dist")], overwrite = T)

# create ggproto layer for further surface plots
necrotic_outline <- 
  ggpLayerSpatAnnOutline(object_t313, ids = necrotic_ids, incl_edge = T, fill = "grey")

sas_screning <- 
  ggpLayerScreeningDirectionSAS(object_t313, ids = necrotic_ids, line_size = 0.75)

# show plots 
plotImage(object_t313) + 
  necrotic_outline + 
  sas_screning

plotSurface(object_t313, color_by = "dist", pt_clrsp = "plasma") + 
  necrotic_outline + 
  sas_screning + 
  labs(color = "Dist [mm]")
```

Example 32 (unknown):
```unknown
plotSasLineplot()
```

Example 33 (unknown):
```unknown
plotSasHeatmap()
```

Example 34 (unknown):
```unknown
plotSurface(object_t313, color_by = "HM_HYPOXIA", display_image = F, outline = T, pt_clrsp = "BuPu") + 
  necrotic_outline + 
  sas_screning

plotSasLineplot(object_t313, ids = necrotic_ids, variables = "HM_HYPOXIA", line_color = "blue") + 
  labs(x = "Distance to Necrotic Borders [mm]")
```

Example 35 (r):
```r
plotSurface(object_t313, color_by = "HM_HYPOXIA", display_image = F, outline = T, pt_clrsp = "BuPu") + 
  necrotic_outline + 
  sas_screning

plotSasLineplot(object_t313, ids = necrotic_ids, variables = "HM_HYPOXIA", line_color = "blue") + 
  labs(x = "Distance to Necrotic Borders [mm]")
```

Example 36 (r):
```r
plotSurface(object_t313, color_by = "HM_HYPOXIA", display_image = F, outline = T, pt_clrsp = "BuPu") + 
  necrotic_outline + 
  sas_screning

plotSasLineplot(object_t313, ids = necrotic_ids, variables = "HM_HYPOXIA", line_color = "blue") + 
  labs(x = "Distance to Necrotic Borders [mm]")
```

Example 37 (unknown):
```unknown
plotSasHeatmap()
```

Example 38 (unknown):
```unknown
# use spatialAnnotationScreening() to identify non random genes 
# and genes with specific expression pattern related to your spatial annotations
associated_with_necrosis <-
  c("SLC2A1", "ADM", "ERO1A", "CD44", "STC2", "CA12", "VEGFA", "NDRG1", "TMEM158", "LOX")

repelled_by_necrosis <- 
  c("CD74", "CLU", "IFITM3", "C1QA", "C1QB", "CD68", "SELENOP", "SEC61B", "HLA-DRB1", "EMC6")

plotSasHeatmap(object_t313, variables = associated_with_necrosis, ids = necrotic_ids, clrsp = "BuPu") + 
  labs(x = "Distance to Necrotic Borders [mm]")

plotSasHeatmap(object_t313, variables = repelled_by_necrosis, ids = necrotic_ids, clrsp = "Reds 3") + 
  labs(x = "Distance to Necrotic Borders [mm]")
```

Example 39 (r):
```r
# use spatialAnnotationScreening() to identify non random genes 
# and genes with specific expression pattern related to your spatial annotations
associated_with_necrosis <-
  c("SLC2A1", "ADM", "ERO1A", "CD44", "STC2", "CA12", "VEGFA", "NDRG1", "TMEM158", "LOX")

repelled_by_necrosis <- 
  c("CD74", "CLU", "IFITM3", "C1QA", "C1QB", "CD68", "SELENOP", "SEC61B", "HLA-DRB1", "EMC6")

plotSasHeatmap(object_t313, variables = associated_with_necrosis, ids = necrotic_ids, clrsp = "BuPu") + 
  labs(x = "Distance to Necrotic Borders [mm]")

plotSasHeatmap(object_t313, variables = repelled_by_necrosis, ids = necrotic_ids, clrsp = "Reds 3") + 
  labs(x = "Distance to Necrotic Borders [mm]")
```

Example 40 (r):
```r
# use spatialAnnotationScreening() to identify non random genes 
# and genes with specific expression pattern related to your spatial annotations
associated_with_necrosis <-
  c("SLC2A1", "ADM", "ERO1A", "CD44", "STC2", "CA12", "VEGFA", "NDRG1", "TMEM158", "LOX")

repelled_by_necrosis <- 
  c("CD74", "CLU", "IFITM3", "C1QA", "C1QB", "CD68", "SELENOP", "SEC61B", "HLA-DRB1", "EMC6")

plotSasHeatmap(object_t313, variables = associated_with_necrosis, ids = necrotic_ids, clrsp = "BuPu") + 
  labs(x = "Distance to Necrotic Borders [mm]")

plotSasHeatmap(object_t313, variables = repelled_by_necrosis, ids = necrotic_ids, clrsp = "Reds 3") + 
  labs(x = "Distance to Necrotic Borders [mm]")
```

Example 41 (unknown):
```unknown
## in mm, since unit = "mm"
round(max(coords_df$dist), digits = 2)
```

Example 42 (r):
```r
## in mm, since unit = "mm"
round(max(coords_df$dist), digits = 2)
```

Example 43 (r):
```r
## in mm, since unit = "mm"
round(max(coords_df$dist), digits = 2)
```

Example 44 (unknown):
```unknown
## [1] 1.99
```

Example 45 (unknown):
```unknown
## [1] 1.99
```

Example 46 (unknown):
```unknown
sas_areas <- color_vector(clrp = "npg", names = c("core", "environment", "periphery"))

necrotic_outline_transp <- 
  ggpLayerSpatAnnOutline(object_t313, ids = necrotic_ids, incl_edge = T, fill = NA)

# rel_loc = location of each observation relative to the set up
plotSurface(coords_df, color_by = "rel_loc", clrp_adjust = sas_areas) + 
  necrotic_outline_transp +
  labs(subtitle = "`distance` = 'dte'")

# the scenario changes when distance is specified
coords_df2 <- 
  getCoordsDfSA(object_t313, ids = necrotic_ids, distance = "1.5mm")

plotSurface(coords_df2, color_by = "rel_loc", clrp_adjust = sas_areas) + 
  necrotic_outline_transp +
  labs(subtitle = "`distance` = 1.5mm")
```

Example 47 (r):
```r
sas_areas <- color_vector(clrp = "npg", names = c("core", "environment", "periphery"))

necrotic_outline_transp <- 
  ggpLayerSpatAnnOutline(object_t313, ids = necrotic_ids, incl_edge = T, fill = NA)

# rel_loc = location of each observation relative to the set up
plotSurface(coords_df, color_by = "rel_loc", clrp_adjust = sas_areas) + 
  necrotic_outline_transp +
  labs(subtitle = "`distance` = 'dte'")

# the scenario changes when distance is specified
coords_df2 <- 
  getCoordsDfSA(object_t313, ids = necrotic_ids, distance = "1.5mm")

plotSurface(coords_df2, color_by = "rel_loc", clrp_adjust = sas_areas) + 
  necrotic_outline_transp +
  labs(subtitle = "`distance` = 1.5mm")
```

Example 48 (r):
```r
sas_areas <- color_vector(clrp = "npg", names = c("core", "environment", "periphery"))

necrotic_outline_transp <- 
  ggpLayerSpatAnnOutline(object_t313, ids = necrotic_ids, incl_edge = T, fill = NA)

# rel_loc = location of each observation relative to the set up
plotSurface(coords_df, color_by = "rel_loc", clrp_adjust = sas_areas) + 
  necrotic_outline_transp +
  labs(subtitle = "`distance` = 'dte'")

# the scenario changes when distance is specified
coords_df2 <- 
  getCoordsDfSA(object_t313, ids = necrotic_ids, distance = "1.5mm")

plotSurface(coords_df2, color_by = "rel_loc", clrp_adjust = sas_areas) + 
  necrotic_outline_transp +
  labs(subtitle = "`distance` = 1.5mm")
```

Example 49 (unknown):
```unknown
core = TRUE
```

Example 50 (unknown):
```unknown
core = FALSE
```

Example 51 (unknown):
```unknown
core = FALSE
```

Example 52 (unknown):
```unknown
# get sc deconvolution data
sc_input <- example_data$sc_input_lmu_mci

sc_input
```

Example 53 (r):
```r
# get sc deconvolution data
sc_input <- example_data$sc_input_lmu_mci

sc_input
```

Example 54 (r):
```r
# get sc deconvolution data
sc_input <- example_data$sc_input_lmu_mci

sc_input
```

Example 55 (unknown):
```unknown
## # A tibble: 4,356 × 5
##    barcodes     x     y cell_type             spot_id           
##    <chr>    <dbl> <dbl> <fct>                 <chr>             
##  1 cell1     442.  378. Neurons               AAACAAGTATCTCCCA-1
##  2 cell2     412.  140. Mural cells           AAACAGAGCGACTCCT-1
##  3 cell3     412.  137. Astrocytes            AAACAGAGCGACTCCT-1
##  4 cell4     413.  142. Astrocytes            AAACAGAGCGACTCCT-1
##  5 cell5     412.  138. Microglia             AAACAGAGCGACTCCT-1
##  6 cell6     424.  447. Monocytes/Macrophages AAACATTTCCCGGATT-1
##  7 cell7     425.  452. Microglia             AAACATTTCCCGGATT-1
##  8 cell8     426.  450. Microglia             AAACATTTCCCGGATT-1
##  9 cell9     492.  341. OPCs                  AAACCCGAACGAAATC-1
## 10 cell10    494.  346. OPCs                  AAACCCGAACGAAATC-1
## # ℹ 4,346 more rows
```

Example 56 (unknown):
```unknown
## # A tibble: 4,356 × 5
##    barcodes     x     y cell_type             spot_id           
##    <chr>    <dbl> <dbl> <fct>                 <chr>             
##  1 cell1     442.  378. Neurons               AAACAAGTATCTCCCA-1
##  2 cell2     412.  140. Mural cells           AAACAGAGCGACTCCT-1
##  3 cell3     412.  137. Astrocytes            AAACAGAGCGACTCCT-1
##  4 cell4     413.  142. Astrocytes            AAACAGAGCGACTCCT-1
##  5 cell5     412.  138. Microglia             AAACAGAGCGACTCCT-1
##  6 cell6     424.  447. Monocytes/Macrophages AAACATTTCCCGGATT-1
##  7 cell7     425.  452. Microglia             AAACATTTCCCGGATT-1
##  8 cell8     426.  450. Microglia             AAACATTTCCCGGATT-1
##  9 cell9     492.  341. OPCs                  AAACCCGAACGAAATC-1
## 10 cell10    494.  346. OPCs                  AAACCCGAACGAAATC-1
## # ℹ 4,346 more rows
```

Example 57 (unknown):
```unknown
# load mouse brain sectionas as example data
object_mouse <- loadExampleObject("LMU_MCI", process = TRUE, meta = TRUE)

hemispheres <- ggpLayerTissueOutline(object_mouse)
injuries <- ggpLayerSpatAnnOutline(object_mouse, ids = c("inj1", "inj2"))

# left plot
plotSurface(object_mouse, color_by = "clusters") + 
  injuries

# right plot
plotSurface(sc_input, color_by = "cell_type", pt_clrp = "tab20b", pt_size = 0.5) + 
  injuries + 
  hemispheres
```

Example 58 (r):
```r
# load mouse brain sectionas as example data
object_mouse <- loadExampleObject("LMU_MCI", process = TRUE, meta = TRUE)

hemispheres <- ggpLayerTissueOutline(object_mouse)
injuries <- ggpLayerSpatAnnOutline(object_mouse, ids = c("inj1", "inj2"))

# left plot
plotSurface(object_mouse, color_by = "clusters") + 
  injuries

# right plot
plotSurface(sc_input, color_by = "cell_type", pt_clrp = "tab20b", pt_size = 0.5) + 
  injuries + 
  hemispheres
```

Example 59 (r):
```r
# load mouse brain sectionas as example data
object_mouse <- loadExampleObject("LMU_MCI", process = TRUE, meta = TRUE)

hemispheres <- ggpLayerTissueOutline(object_mouse)
injuries <- ggpLayerSpatAnnOutline(object_mouse, ids = c("inj1", "inj2"))

# left plot
plotSurface(object_mouse, color_by = "clusters") + 
  injuries

# right plot
plotSurface(sc_input, color_by = "cell_type", pt_clrp = "tab20b", pt_size = 0.5) + 
  injuries + 
  hemispheres
```

Example 60 (unknown):
```unknown
getCoordsDfSA()
```

Example 61 (unknown):
```unknown
# relate to spatial annotations ...
sc_input_sa <- 
  getCoordsDfSA(
    object = object_mouse,
    ids = c("inj1", "inj2"),
    resolution = "300um", 
    coords_df = sc_input
    ) %>% 
  filter(rel_loc != "core")

# ... which adds the spatial information to the data.frame
sc_input_sa
```

Example 62 (r):
```r
# relate to spatial annotations ...
sc_input_sa <- 
  getCoordsDfSA(
    object = object_mouse,
    ids = c("inj1", "inj2"),
    resolution = "300um", 
    coords_df = sc_input
    ) %>% 
  filter(rel_loc != "core")

# ... which adds the spatial information to the data.frame
sc_input_sa
```

Example 63 (r):
```r
# relate to spatial annotations ...
sc_input_sa <- 
  getCoordsDfSA(
    object = object_mouse,
    ids = c("inj1", "inj2"),
    resolution = "300um", 
    coords_df = sc_input
    ) %>% 
  filter(rel_loc != "core")

# ... which adds the spatial information to the data.frame
sc_input_sa
```

Example 64 (unknown):
```unknown
## # A tibble: 4,092 × 15
##    barcodes     x     y tissue_section_id cell_type spot_id tissue_section  dist
##    <chr>    <dbl> <dbl> <chr>             <fct>     <chr>   <chr>          <dbl>
##  1 cell1     442.  378. tissue_section_2  Neurons   AAACAA… tissue_sectio… 0.502
##  2 cell10    494.  346. tissue_section_2  OPCs      AAACCC… tissue_sectio… 1.18 
##  3 cell100   408.  375. tissue_section_2  Oligos    AACGGA… tissue_sectio… 0.659
##  4 cell1000  370.  171. tissue_section_1  Monocyte… ATGCCG… tissue_sectio… 0.366
##  5 cell1001  371.  175. tissue_section_1  Oligos    ATGCCG… tissue_sectio… 0.415
##  6 cell1002  344.  442. tissue_section_2  Neurons   ATGCTC… tissue_sectio… 1.14 
##  7 cell1003  345.  441. tissue_section_2  Monocyte… ATGCTC… tissue_sectio… 1.13 
##  8 cell1004  346.  445. tissue_section_2  Astrocyt… ATGCTC… tissue_sectio… 1.11 
##  9 cell1005  347.  441. tissue_section_2  Astrocyt… ATGCTC… tissue_sectio… 1.10 
## 10 cell1006  481.  419. tissue_section_2  OPCs      ATGCTT… tissue_sectio… 0.567
## # ℹ 4,082 more rows
## # ℹ 7 more variables: border <chr>, dist_unit <chr>, bins_dist <fct>,
## #   rel_loc <fct>, angle <dbl>, bins_angle <fct>, id <fct>
```

Example 65 (unknown):
```unknown
## # A tibble: 4,092 × 15
##    barcodes     x     y tissue_section_id cell_type spot_id tissue_section  dist
##    <chr>    <dbl> <dbl> <chr>             <fct>     <chr>   <chr>          <dbl>
##  1 cell1     442.  378. tissue_section_2  Neurons   AAACAA… tissue_sectio… 0.502
##  2 cell10    494.  346. tissue_section_2  OPCs      AAACCC… tissue_sectio… 1.18 
##  3 cell100   408.  375. tissue_section_2  Oligos    AACGGA… tissue_sectio… 0.659
##  4 cell1000  370.  171. tissue_section_1  Monocyte… ATGCCG… tissue_sectio… 0.366
##  5 cell1001  371.  175. tissue_section_1  Oligos    ATGCCG… tissue_sectio… 0.415
##  6 cell1002  344.  442. tissue_section_2  Neurons   ATGCTC… tissue_sectio… 1.14 
##  7 cell1003  345.  441. tissue_section_2  Monocyte… ATGCTC… tissue_sectio… 1.13 
##  8 cell1004  346.  445. tissue_section_2  Astrocyt… ATGCTC… tissue_sectio… 1.11 
##  9 cell1005  347.  441. tissue_section_2  Astrocyt… ATGCTC… tissue_sectio… 1.10 
## 10 cell1006  481.  419. tissue_section_2  OPCs      ATGCTT… tissue_sectio… 0.567
## # ℹ 4,082 more rows
## # ℹ 7 more variables: border <chr>, dist_unit <chr>, bins_dist <fct>,
## #   rel_loc <fct>, angle <dbl>, bins_angle <fct>, id <fct>
```

Example 66 (unknown):
```unknown
ct <- c("Monocytes/Macrophages", "Microglia", "Neurons", "Astrocytes")

ggplot(sc_input_sa) + 
  geom_bar(mapping = aes(x = bins_dist, fill = cell_type), position = "stack") + 
  scale_color_add_on(aes = "fill", variable = sc_input_sa$cell_type, clrp = "tab20b") + 
  theme_classic()
```

Example 67 (r):
```r
ct <- c("Monocytes/Macrophages", "Microglia", "Neurons", "Astrocytes")

ggplot(sc_input_sa) + 
  geom_bar(mapping = aes(x = bins_dist, fill = cell_type), position = "stack") + 
  scale_color_add_on(aes = "fill", variable = sc_input_sa$cell_type, clrp = "tab20b") + 
  theme_classic()
```

Example 68 (r):
```r
ct <- c("Monocytes/Macrophages", "Microglia", "Neurons", "Astrocytes")

ggplot(sc_input_sa) + 
  geom_bar(mapping = aes(x = bins_dist, fill = cell_type), position = "stack") + 
  scale_color_add_on(aes = "fill", variable = sc_input_sa$cell_type, clrp = "tab20b") + 
  theme_classic()
```

---

## Newslog • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/newslog.html

**Contents:**
- Newslog
- SPATA2 v3.1.0
- SPATA2 v2.0.4 -> v3.0.0
  - S4 architecture
  - Platform support
  - Deprecated functions, renaming and new naming conventions
    - Active and inactive
    - Spatial Annotation Screening (previously Image Annotation Screening)
    - Molecular assays
    - Meta data (previously feature data)
  - Management of spatial data
    - Image
      - The Reference Image
      - The Active Image
    - Scaling coordinates

To update your object to be suitable for the newest version, just run:

SPATA2 v3.1.0 comes with the following major changes and fixes.

With the publication of our manuscript Kueckelhaus et al. 2024 we are delighted to release Version 3.0.0 of SPATA2. With it come several changes and improvements regarding the analysis approach to gene expression as gradients as well as S4 object structure, function and arguments naming as well as compatibility with platforms beyond Visium.

Similar to Seurat, SPATA2 is centered around an S4 object that contains data and tracks progress in preprocessing and downstream analysis. In version 3.0.0, the object architecture has been significantly revised, introducing a new S4 class. The previous spata2 class, designed in 2019, has been replaced by the new SPATA2 class. This update includes new and renamed slots, and the spatial multi-omic study components are now more elegantly divided into new S4 classes, inspired partly by Seurat’s structure (e.g., creating an S4 object for each raw count matrix as an MolecularAssay object).

Understanding the exact architecture of the SPATA2 objects is complex and generally unnecessary. However, detailed documentation is available for those interested. Each class and its subclasses are extensively documented. Use the question mark operator like this ?SPATA2, ?MolecularAssay, ?SpatialData to get more details, or visit the S4-classes section on the reference page.

SPATA2 v3.0.0 offers enhanced support for platforms like MERFISH, SlideSeq, Xenium, and more. The new S4 structure and classes SPATA2 uses provide a clearer framework for creating individual SPATA2 objects with specific spatial data sets. For each platform, we have created specialized tutorials for initiation and suggested processing steps. Note that all initiateSpataObject_*() functions from version 2.0.4 have been deprecated in favor of new initiation functions. Please refer to the respective tutorials via the dropdown button: Articles >> Object Initiation & Processing.

“There are only two hard things in Computer Science: cache invalidation and naming things.” - Phil Carlton

With the improvements made to SPATA2 v3.0.0, multiple aspects and concepts have been renamed or the naming has been expanded. This has consequences for the function naming and thus for the code. While we deprecated multiple functions, we did so in a way that it automatically calls the new function in the background and prints out a warning that the function you just used is no longer in use and likely to disappear in the near future.

However, multiple changes have been made and there might be code you wrote in the past that does not work any longer with SPATA2 v3.0.0. We apologize for that. If the automatically generated warning messages do not guide you or the function you want to use simply does not exist any longer, please raise an issue including the code of SPATA2 v2.0.4 and we will help you to write the code to obtain the same results with SPATA2 v3.0.0.

The new SPATA2 object facilitates handling multiple data modalities. Often, the SPATA2 object contains more than one image (e.g., lowres and hires) or more than one data matrix (e.g. raw counts, log normalized counts, scaled). Functions that access data must choose one by default. Whenever there are two or more options, the function will default to what has been declared as active by the activate*() functions. The current active state can be checked with the corresponding active*() functions.

In previous versions, there was no uniform naming convention for functions dealing with activation. Now, there is. Consequently, functions like setActive*() or getActive*() are deprecated.

The concept has been expanded to include screening based on annotations that highlight not only image-related histomorphological features but also areas with very high (or very low) expression of numeric features or specific clusters. Image annotations are now part of the broader term Spatial Annotations, which includes Image Annotations, Numeric Annotations, and Group Annotations. Each type provides high-level functions to create necessary spatial reference outlines for gradient-based analysis. Consequently, Image Annotation Screening (IAS) has been renamed to Spatial Annotation Screening (SAS). This affects every function, changing Ias to Sas, and binwidth to resolution. See our new tutorial here.

Additionally, the mathematical approach for obtaining gradients has changed during the review process. This includes how distance to the spatial outline is integrated, allowing the integration of multiple annotations of the same kind (see Main Figure 4a-b of Kueckelhaus et al. 2024). The parameter binwidth has been replaced by resolution, with the input remaining the same. The term binwidth no longer fits the approach, hence the change. For a detailed description of how gradients are obtained and p-values computed, refer to the methods section and supplementary figures of the manuscript Kueckelhaus et al. 2024.

Apart from the renaming of binwidth to resolution, Spatial Trajectory Screening is largely unaffected by these changes. The methodology for calculating gradients based on spatial trajectories has been adjusted accordingly, but other than the binwidth to resolution change, not much has been altered. Furthermore, the overall concept of inferring expression gradients related to spatial reference features (Spatial Trajectories or Spatial Annotations) is now termed Spatial Gradient Screening.

The core of any spatial transcriptomcis data set is a raw integer matrix of mRNA counts with rows that correspond to gene names and columns corresponding to observation identifiers - in SPATA2 terms barcodes. This count matrix can be processed in multiple different ways and downstream analysis can follow multiple steps. While gene expression is of paramount importance in spatial omic studies, spatial analysis can also focus on or integrate metabolomics and proteomic data. Hence, we expanded the naming and the concept to molecules to allow future integration of these kinds of data, too. The assay name corresponds to the data modality of the assay. SPATA2 knows gene, protein and metabolite.

Molecular data matrices used to be stored in a loose list in slot @data. Within the new SPATA2 object, molecular data is now structured in objects of class MolecularAssay (partly inspired by the Seurat Assay-class). Among other things these objects contain a slot called @mtr_counts which contains the raw count matrix and a slot called @mtr_proc, a named list of matrices that resulted from different processing steps. Hence, SPATA2 differentiates between raw count matrix as obtained via getCountMatrix() and processed matrices as obtained via getProcessedMatrix(). In previous versions of SPATA2, we used the term expression matrix to refer to processed gene expression matrices. This naming convention has been abandoned in favor of raw counts vs. processed.

Analysis results that are directly linked to the molecular data such as SPARKX, DEA, GSEA, CNV etc. are stored in slot @analysis of the assay. The functions to extract or plot the data remain the same like getSparkxGeneDf(), getDeaResultsDf(), etc.

Previously, we stored meta variables like clustering and quality control variables in the slot @fdata, short for feature data, based on the idea of “features that are not directly related to molecular counts.” However, in other packages like Seurat or Squidpy, the term feature often refers to numeric variables, including gene expression, causing understandable confusion. To address this, we renamed the slot. As shown in the documentation of the new SPATA2 class, the slot is now called @meta_obs, short for metadata of the SPATA2 object’s observations (barcoded spots, cells, etc.).

SPATA2 focuses on spatial data and integrating multiple spatial analysis approaches. Consequently, spatial data now has its own slot @spatial, previously used for random miscellaneous spatial data, now a clearly structured S4 object called SpatialData. For more details on the class, call ?SpatialData. This new architecture improves the management of spatial aspects and alignment challenges. Here are the most important aspects:

The SPATA2 object allows the storage of multiple images by registering them individually using registerImage(). Each registered image creates a container object of class HistoImage, storing the image or its file directory, along with additional information and data from image processing steps (e.g., tissue outline, alignment).

Working with multiple images, alongside the coordinates of data points and spatial reference features (SpatialAnnotation, SpatialTrajectory), requires careful alignment. Alignment involves matching image resolution and adjusting images for angle, horizontal or vertical translation, and stretching. This is crucial for images of neighboring tissue sections that are similar but not perfectly overlapping.

To facilitate alignment and integration of multiple images, coordinates, and spatial reference features, a reference image is designated. By default, this is the first image loaded into the SPATA2 object. SPATA2 assumes that coordinates and the reference image align perfectly in terms of vertical and horizontal justification (scaling may still be needed). Aligning additional images to the reference image ensures alignment with the data point coordinates. Additionally, the reference image allows automatic transfer of scale factors to newly registered images.

The active image is the default image used in functions requiring image input, such as createImageAnnotations() or plotSpatialAnnotations(), and for extracting coordinates. During extraction, coordinates are scaled to the resolution of the currently active image. The reference image can also serve as the active image.

SPATA2 objects allow for the simultaneous storage of multiple images, which may differ in resolution, requiring different scale factors to align spatial data coordinates accurately with the images. In version 3.0.0, coordinate variables are differentiated as x_orig, y_orig (original coordinates) and x, y (scaled coordinates).

The rationale: Whenever spatial data (coordinates of barcode spots, coordinates of cells, tissue outlines, spatial annotations, spatial trajectories, etc.) are stored, they are recorded as x_orig and y_orig. Even if you are currently working within the resolution of a different image the coordinates are scaled back to the “original resolution” of your reference image. Upon extraction, a scaling process is applied to any spatial data, such as in getSpatAnnOutlineDf() or getTissueOutlineDf(). This process ensures that coordinates are appropriately scaled to the resolution of the active image. For instance, this scaling occurs in the background when extracting or plotting barcoded spots of a Visium data set in the context of a hypothetical image, lowres.

First, the original data.frame is obtained. `

Second, the image scale factor of image lwores is extracted.

Third, the variables are transformed (scaled) to x and y.

If the object does not contain an image, as with MERFISH or Xenium, the @images slot of the SpatialData object is empty. Without images, there is no need for alignment or image scale factors. In this case, the x and y variables in the data frame will be equal to x_orig and y_orig. This might sound redundant or unnecessary. However, to accommodate potential future options for aligning images of adjacent tissue slides to datasets without original images, the *_orig coordinate structure is maintained, even if no images are present during the initial object creation.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
newslog.Rmd
```

Example 2 (unknown):
```unknown
# the output is an object fit for the version of SPATA2 you have installed
my_object <- updateSpataObject(object = my_object)
```

Example 3 (r):
```r
# the output is an object fit for the version of SPATA2 you have installed
my_object <- updateSpataObject(object = my_object)
```

Example 4 (r):
```r
# the output is an object fit for the version of SPATA2 you have installed
my_object <- updateSpataObject(object = my_object)
```

Example 5 (unknown):
```unknown
spatialTrajectoryScreening()
```

Example 6 (unknown):
```unknown
ggpLayerSpatAnnOutline()
```

Example 7 (unknown):
```unknown
expand_outline = 0
```

Example 8 (unknown):
```unknown
createSpatialSegmentation()
```

Example 9 (unknown):
```unknown
reduceResolutionVisiumHD()
```

Example 10 (unknown):
```unknown
resizeImage()
```

Example 11 (unknown):
```unknown
MolecularAssay
```

Example 12 (unknown):
```unknown
?MolecularAssay
```

Example 13 (unknown):
```unknown
?SpatialData
```

Example 14 (unknown):
```unknown
initiateSpataObject_*()
```

Example 15 (python):
```python
## the term expression matrix has been abandoned in favor of processed matrix
# this function throws a warning...
getExpressionMatrix(object, mtr_name = "LogNormalize")[1:5, 1:5]
## Warning in confuns::give_feedback(msg = msg, fdb.fn = fdb_fn, with.time =
## FALSE): Function `getExpressionMatrix()` is deprecated and will be deleted in
## the near future. Please use `getProcessedMatrix() or getMatrix()` instead.
## 5 x 5 sparse Matrix of class "dgCMatrix"
##            AAACAAGTATCTCCCA-1 AAACAATCTACTAGCA-1 AAACACCAATAACTGC-1
## AL627309.1                  .                  .                  .
## AL627309.3                  .                  .                  .
## AL669831.5                  .                  .                  .
## FAM87B                      .                  .                  .
## LINC00115                   .                  .                  .
##            AAACAGAGCGACTCCT-1 AAACAGCTTTCAGAAG-1
## AL627309.1                  .                  .
## AL627309.3                  .                  .
## AL669831.5                  .                  .
## FAM87B                      .                  .
## LINC00115                   .                  .

# ... and calls this one right after - your code should still work
getProcessedMatrix(object, mtr_name = "LogNormalize")[1:5, 1:5]
## 5 x 5 sparse Matrix of class "dgCMatrix"
##            AAACAAGTATCTCCCA-1 AAACAATCTACTAGCA-1 AAACACCAATAACTGC-1
## AL627309.1                  .                  .                  .
## AL627309.3                  .                  .                  .
## AL669831.5                  .                  .                  .
## FAM87B                      .                  .                  .
## LINC00115                   .                  .                  .
##            AAACAGAGCGACTCCT-1 AAACAGCTTTCAGAAG-1
## AL627309.1                  .                  .
## AL627309.3                  .                  .
## AL669831.5                  .                  .
## FAM87B                      .                  .
## LINC00115                   .                  .
```

Example 16 (r):
```r
## the term expression matrix has been abandoned in favor of processed matrix
# this function throws a warning...
getExpressionMatrix(object, mtr_name = "LogNormalize")[1:5, 1:5]
## Warning in confuns::give_feedback(msg = msg, fdb.fn = fdb_fn, with.time =
## FALSE): Function `getExpressionMatrix()` is deprecated and will be deleted in
## the near future. Please use `getProcessedMatrix() or getMatrix()` instead.
## 5 x 5 sparse Matrix of class "dgCMatrix"
##            AAACAAGTATCTCCCA-1 AAACAATCTACTAGCA-1 AAACACCAATAACTGC-1
## AL627309.1                  .                  .                  .
## AL627309.3                  .                  .                  .
## AL669831.5                  .                  .                  .
## FAM87B                      .                  .                  .
## LINC00115                   .                  .                  .
##            AAACAGAGCGACTCCT-1 AAACAGCTTTCAGAAG-1
## AL627309.1                  .                  .
## AL627309.3                  .                  .
## AL669831.5                  .                  .
## FAM87B                      .                  .
## LINC00115                   .                  .

# ... and calls this one right after - your code should still work
getProcessedMatrix(object, mtr_name = "LogNormalize")[1:5, 1:5]
## 5 x 5 sparse Matrix of class "dgCMatrix"
##            AAACAAGTATCTCCCA-1 AAACAATCTACTAGCA-1 AAACACCAATAACTGC-1
## AL627309.1                  .                  .                  .
## AL627309.3                  .                  .                  .
## AL669831.5                  .                  .                  .
## FAM87B                      .                  .                  .
## LINC00115                   .                  .                  .
##            AAACAGAGCGACTCCT-1 AAACAGCTTTCAGAAG-1
## AL627309.1                  .                  .
## AL627309.3                  .                  .
## AL669831.5                  .                  .
## FAM87B                      .                  .
## LINC00115                   .                  .
```

Example 17 (r):
```r
## the term expression matrix has been abandoned in favor of processed matrix
# this function throws a warning...
getExpressionMatrix(object, mtr_name = "LogNormalize")[1:5, 1:5]
## Warning in confuns::give_feedback(msg = msg, fdb.fn = fdb_fn, with.time =
## FALSE): Function `getExpressionMatrix()` is deprecated and will be deleted in
## the near future. Please use `getProcessedMatrix() or getMatrix()` instead.
## 5 x 5 sparse Matrix of class "dgCMatrix"
##            AAACAAGTATCTCCCA-1 AAACAATCTACTAGCA-1 AAACACCAATAACTGC-1
## AL627309.1                  .                  .                  .
## AL627309.3                  .                  .                  .
## AL669831.5                  .                  .                  .
## FAM87B                      .                  .                  .
## LINC00115                   .                  .                  .
##            AAACAGAGCGACTCCT-1 AAACAGCTTTCAGAAG-1
## AL627309.1                  .                  .
## AL627309.3                  .                  .
## AL669831.5                  .                  .
## FAM87B                      .                  .
## LINC00115                   .                  .

# ... and calls this one right after - your code should still work
getProcessedMatrix(object, mtr_name = "LogNormalize")[1:5, 1:5]
## 5 x 5 sparse Matrix of class "dgCMatrix"
##            AAACAAGTATCTCCCA-1 AAACAATCTACTAGCA-1 AAACACCAATAACTGC-1
## AL627309.1                  .                  .                  .
## AL627309.3                  .                  .                  .
## AL669831.5                  .                  .                  .
## FAM87B                      .                  .                  .
## LINC00115                   .                  .                  .
##            AAACAGAGCGACTCCT-1 AAACAGCTTTCAGAAG-1
## AL627309.1                  .                  .
## AL627309.3                  .                  .
## AL669831.5                  .                  .
## FAM87B                      .                  .
## LINC00115                   .                  .
```

Example 18 (unknown):
```unknown
activate*()
```

Example 19 (unknown):
```unknown
setActive*()
```

Example 20 (unknown):
```unknown
getActive*()
```

Example 21 (unknown):
```unknown
# names of all registered images
getImageNames(object)
## [1] "lowres" "hires"

# currently active image is "lowres"
activeImage(object)
## [1] "lowres"

# activate different image
object <- activateImage(object, img_name = "hires")
## 02:04:51 No image directory found and/or the directory does not exist on this device. Did not unload image lowres.
## 02:04:51 Loading image hires.
## 02:04:51 Active image: 'hires'.

# currently active image has changed to "hires"
activeImage(object)
## [1] "hires"
```

Example 22 (r):
```r
# names of all registered images
getImageNames(object)
## [1] "lowres" "hires"

# currently active image is "lowres"
activeImage(object)
## [1] "lowres"

# activate different image
object <- activateImage(object, img_name = "hires")
## 02:04:51 No image directory found and/or the directory does not exist on this device. Did not unload image lowres.
## 02:04:51 Loading image hires.
## 02:04:51 Active image: 'hires'.

# currently active image has changed to "hires"
activeImage(object)
## [1] "hires"
```

Example 23 (r):
```r
# names of all registered images
getImageNames(object)
## [1] "lowres" "hires"

# currently active image is "lowres"
activeImage(object)
## [1] "lowres"

# activate different image
object <- activateImage(object, img_name = "hires")
## 02:04:51 No image directory found and/or the directory does not exist on this device. Did not unload image lowres.
## 02:04:51 Loading image hires.
## 02:04:51 Active image: 'hires'.

# currently active image has changed to "hires"
activeImage(object)
## [1] "hires"
```

Example 24 (unknown):
```unknown
## the algorithm
# previously (now deprecated)
ias_out <- imageAnnotationScreening(object, ids = c("first_id", "sec_id"), binwidth = "100um", ...)

# now
sas_out <- spatialAnnotationScreening(object, ids = c("first_id", "sec_id"), resolution = "100um", ...)

## plotting functions
# previously (now deprecated)
plotIasLineplot(object, ids  = c("first_id", "second_id"), variables = "EGFR", binwidth = "100um")

# now
plotSasLineplot(object, ids = c("first_id", "second_id"), variables = "EGFR", resolution = "100um")
```

Example 25 (r):
```r
## the algorithm
# previously (now deprecated)
ias_out <- imageAnnotationScreening(object, ids = c("first_id", "sec_id"), binwidth = "100um", ...)

# now
sas_out <- spatialAnnotationScreening(object, ids = c("first_id", "sec_id"), resolution = "100um", ...)

## plotting functions
# previously (now deprecated)
plotIasLineplot(object, ids  = c("first_id", "second_id"), variables = "EGFR", binwidth = "100um")

# now
plotSasLineplot(object, ids = c("first_id", "second_id"), variables = "EGFR", resolution = "100um")
```

Example 26 (r):
```r
## the algorithm
# previously (now deprecated)
ias_out <- imageAnnotationScreening(object, ids = c("first_id", "sec_id"), binwidth = "100um", ...)

# now
sas_out <- spatialAnnotationScreening(object, ids = c("first_id", "sec_id"), resolution = "100um", ...)

## plotting functions
# previously (now deprecated)
plotIasLineplot(object, ids  = c("first_id", "second_id"), variables = "EGFR", binwidth = "100um")

# now
plotSasLineplot(object, ids = c("first_id", "second_id"), variables = "EGFR", resolution = "100um")
```

Example 27 (python):
```python
## assume that you have a SPATA2 object from the Visium platform
# and you vertically integrated protein expression data 

# works as usual
gene_names <- getGenes(object)

# results in the same output 
gene_names <- getMolecules(object, assay_name = "gene")

# hypothetical data set contains also an assay of spatially resolved protein data
protein_names <- getProteins(object)

protein_names <- getMolecules(object, assay_name = "protein")
```

Example 28 (r):
```r
## assume that you have a SPATA2 object from the Visium platform
# and you vertically integrated protein expression data 

# works as usual
gene_names <- getGenes(object)

# results in the same output 
gene_names <- getMolecules(object, assay_name = "gene")

# hypothetical data set contains also an assay of spatially resolved protein data
protein_names <- getProteins(object)

protein_names <- getMolecules(object, assay_name = "protein")
```

Example 29 (r):
```r
## assume that you have a SPATA2 object from the Visium platform
# and you vertically integrated protein expression data 

# works as usual
gene_names <- getGenes(object)

# results in the same output 
gene_names <- getMolecules(object, assay_name = "gene")

# hypothetical data set contains also an assay of spatially resolved protein data
protein_names <- getProteins(object)

protein_names <- getMolecules(object, assay_name = "protein")
```

Example 30 (unknown):
```unknown
MolecularAssay
```

Example 31 (unknown):
```unknown
@mtr_counts
```

Example 32 (unknown):
```unknown
getCountMatrix()
```

Example 33 (unknown):
```unknown
getProcessedMatrix()
```

Example 34 (python):
```python
## extraction of raw coutns remains the same apart from the new assay_name argument which defaults
# to the name of the active assay as obtained by activeAssay(object)
count_mtr <- getCountMatrix(object)

## extract a normalized matrix
# previously (now deprecated)
norm_mtr <- getExpressionMatrix(object, mtr_name = "LogNormalize")
## Warning in confuns::give_feedback(msg = msg, fdb.fn = fdb_fn, with.time =
## FALSE): Function `getExpressionMatrix()` is deprecated and will be deleted in
## the near future. Please use `getProcessedMatrix() or getMatrix()` instead.

# now
norm_mtr <- getProcessedMatrix(object, mtr_name = "LogNormalize")
```

Example 35 (r):
```r
## extraction of raw coutns remains the same apart from the new assay_name argument which defaults
# to the name of the active assay as obtained by activeAssay(object)
count_mtr <- getCountMatrix(object)

## extract a normalized matrix
# previously (now deprecated)
norm_mtr <- getExpressionMatrix(object, mtr_name = "LogNormalize")
## Warning in confuns::give_feedback(msg = msg, fdb.fn = fdb_fn, with.time =
## FALSE): Function `getExpressionMatrix()` is deprecated and will be deleted in
## the near future. Please use `getProcessedMatrix() or getMatrix()` instead.

# now
norm_mtr <- getProcessedMatrix(object, mtr_name = "LogNormalize")
```

Example 36 (r):
```r
## extraction of raw coutns remains the same apart from the new assay_name argument which defaults
# to the name of the active assay as obtained by activeAssay(object)
count_mtr <- getCountMatrix(object)

## extract a normalized matrix
# previously (now deprecated)
norm_mtr <- getExpressionMatrix(object, mtr_name = "LogNormalize")
## Warning in confuns::give_feedback(msg = msg, fdb.fn = fdb_fn, with.time =
## FALSE): Function `getExpressionMatrix()` is deprecated and will be deleted in
## the near future. Please use `getProcessedMatrix() or getMatrix()` instead.

# now
norm_mtr <- getProcessedMatrix(object, mtr_name = "LogNormalize")
```

Example 37 (unknown):
```unknown
getSparkxGeneDf()
```

Example 38 (unknown):
```unknown
getDeaResultsDf()
```

Example 39 (unknown):
```unknown
# previously (now deprecated)
getFeatureDf(object)
## Warning in confuns::give_feedback(msg = msg, fdb.fn = fdb_fn, with.time =
## FALSE): Function `getFeatureDf()` is deprecated and will be deleted in the near
## future. Please use `getMetaDf()` instead.
## # A tibble: 3,517 × 128
##    barcodes         sample nCount_Spatial nFeature_Spatial percent.mt percent.RB
##    <chr>            <chr>           <dbl>            <int>      <dbl>      <dbl>
##  1 AAACAAGTATCTCCC… T313             4319             2164      2.17        6.54
##  2 AAACAATCTACTAGC… T313             6005             2796      2.10        8.46
##  3 AAACACCAATAACTG… T313              349              254      4.18        7.74
##  4 AAACAGAGCGACTCC… T313            11394             4248      2.85        8.63
##  5 AAACAGCTTTCAGAA… T313              902              616      1.72        6.33
##  6 AAACAGGGTCTATAT… T313              175              144      5.49        6.33
##  7 AAACATGGTGAGAGG… T313             8327             2958      0.870       8.11
##  8 AAACCCGAACGAAAT… T313             2940             1595      2.21        7.21
##  9 AAACCGGGTAGGTAC… T313               96               83      1.57       10.2 
## 10 AAACCGTTCGTCCAG… T313              671              394      1.99        8.18
## # ℹ 3,507 more rows
## # ℹ 122 more variables: Spatial_snn_res.0.8 <fct>, seurat_clusters <fct>,
## #   AC_like <dbl>, AC_like_Prolif <dbl>, MES_like_hypoxia_independent <dbl>,
## #   MES_like_hypoxia_MHC <dbl>, NPC_like_neural <dbl>, NPC_like_OPC <dbl>,
## #   NPC_like_Prolif <dbl>, OPC_like <dbl>, OPC_like_Prolif <dbl>, cDC1 <dbl>,
## #   cDC2 <dbl>, DC1 <dbl>, DC2 <dbl>, DC3 <dbl>, Mast <dbl>,
## #   Mono_anti_infl <dbl>, Mono_hypoxia <dbl>, Mono_naive <dbl>, pDC <dbl>, …

# now 
getMetaDf(object)
## # A tibble: 3,517 × 128
##    barcodes         sample nCount_Spatial nFeature_Spatial percent.mt percent.RB
##    <chr>            <chr>           <dbl>            <int>      <dbl>      <dbl>
##  1 AAACAAGTATCTCCC… T313             4319             2164      2.17        6.54
##  2 AAACAATCTACTAGC… T313             6005             2796      2.10        8.46
##  3 AAACACCAATAACTG… T313              349              254      4.18        7.74
##  4 AAACAGAGCGACTCC… T313            11394             4248      2.85        8.63
##  5 AAACAGCTTTCAGAA… T313              902              616      1.72        6.33
##  6 AAACAGGGTCTATAT… T313              175              144      5.49        6.33
##  7 AAACATGGTGAGAGG… T313             8327             2958      0.870       8.11
##  8 AAACCCGAACGAAAT… T313             2940             1595      2.21        7.21
##  9 AAACCGGGTAGGTAC… T313               96               83      1.57       10.2 
## 10 AAACCGTTCGTCCAG… T313              671              394      1.99        8.18
## # ℹ 3,507 more rows
## # ℹ 122 more variables: Spatial_snn_res.0.8 <fct>, seurat_clusters <fct>,
## #   AC_like <dbl>, AC_like_Prolif <dbl>, MES_like_hypoxia_independent <dbl>,
## #   MES_like_hypoxia_MHC <dbl>, NPC_like_neural <dbl>, NPC_like_OPC <dbl>,
## #   NPC_like_Prolif <dbl>, OPC_like <dbl>, OPC_like_Prolif <dbl>, cDC1 <dbl>,
## #   cDC2 <dbl>, DC1 <dbl>, DC2 <dbl>, DC3 <dbl>, Mast <dbl>,
## #   Mono_anti_infl <dbl>, Mono_hypoxia <dbl>, Mono_naive <dbl>, pDC <dbl>, …
```

Example 40 (r):
```r
# previously (now deprecated)
getFeatureDf(object)
## Warning in confuns::give_feedback(msg = msg, fdb.fn = fdb_fn, with.time =
## FALSE): Function `getFeatureDf()` is deprecated and will be deleted in the near
## future. Please use `getMetaDf()` instead.
## # A tibble: 3,517 × 128
##    barcodes         sample nCount_Spatial nFeature_Spatial percent.mt percent.RB
##    <chr>            <chr>           <dbl>            <int>      <dbl>      <dbl>
##  1 AAACAAGTATCTCCC… T313             4319             2164      2.17        6.54
##  2 AAACAATCTACTAGC… T313             6005             2796      2.10        8.46
##  3 AAACACCAATAACTG… T313              349              254      4.18        7.74
##  4 AAACAGAGCGACTCC… T313            11394             4248      2.85        8.63
##  5 AAACAGCTTTCAGAA… T313              902              616      1.72        6.33
##  6 AAACAGGGTCTATAT… T313              175              144      5.49        6.33
##  7 AAACATGGTGAGAGG… T313             8327             2958      0.870       8.11
##  8 AAACCCGAACGAAAT… T313             2940             1595      2.21        7.21
##  9 AAACCGGGTAGGTAC… T313               96               83      1.57       10.2 
## 10 AAACCGTTCGTCCAG… T313              671              394      1.99        8.18
## # ℹ 3,507 more rows
## # ℹ 122 more variables: Spatial_snn_res.0.8 <fct>, seurat_clusters <fct>,
## #   AC_like <dbl>, AC_like_Prolif <dbl>, MES_like_hypoxia_independent <dbl>,
## #   MES_like_hypoxia_MHC <dbl>, NPC_like_neural <dbl>, NPC_like_OPC <dbl>,
## #   NPC_like_Prolif <dbl>, OPC_like <dbl>, OPC_like_Prolif <dbl>, cDC1 <dbl>,
## #   cDC2 <dbl>, DC1 <dbl>, DC2 <dbl>, DC3 <dbl>, Mast <dbl>,
## #   Mono_anti_infl <dbl>, Mono_hypoxia <dbl>, Mono_naive <dbl>, pDC <dbl>, …

# now 
getMetaDf(object)
## # A tibble: 3,517 × 128
##    barcodes         sample nCount_Spatial nFeature_Spatial percent.mt percent.RB
##    <chr>            <chr>           <dbl>            <int>      <dbl>      <dbl>
##  1 AAACAAGTATCTCCC… T313             4319             2164      2.17        6.54
##  2 AAACAATCTACTAGC… T313             6005             2796      2.10        8.46
##  3 AAACACCAATAACTG… T313              349              254      4.18        7.74
##  4 AAACAGAGCGACTCC… T313            11394             4248      2.85        8.63
##  5 AAACAGCTTTCAGAA… T313              902              616      1.72        6.33
##  6 AAACAGGGTCTATAT… T313              175              144      5.49        6.33
##  7 AAACATGGTGAGAGG… T313             8327             2958      0.870       8.11
##  8 AAACCCGAACGAAAT… T313             2940             1595      2.21        7.21
##  9 AAACCGGGTAGGTAC… T313               96               83      1.57       10.2 
## 10 AAACCGTTCGTCCAG… T313              671              394      1.99        8.18
## # ℹ 3,507 more rows
## # ℹ 122 more variables: Spatial_snn_res.0.8 <fct>, seurat_clusters <fct>,
## #   AC_like <dbl>, AC_like_Prolif <dbl>, MES_like_hypoxia_independent <dbl>,
## #   MES_like_hypoxia_MHC <dbl>, NPC_like_neural <dbl>, NPC_like_OPC <dbl>,
## #   NPC_like_Prolif <dbl>, OPC_like <dbl>, OPC_like_Prolif <dbl>, cDC1 <dbl>,
## #   cDC2 <dbl>, DC1 <dbl>, DC2 <dbl>, DC3 <dbl>, Mast <dbl>,
## #   Mono_anti_infl <dbl>, Mono_hypoxia <dbl>, Mono_naive <dbl>, pDC <dbl>, …
```

Example 41 (r):
```r
# previously (now deprecated)
getFeatureDf(object)
## Warning in confuns::give_feedback(msg = msg, fdb.fn = fdb_fn, with.time =
## FALSE): Function `getFeatureDf()` is deprecated and will be deleted in the near
## future. Please use `getMetaDf()` instead.
## # A tibble: 3,517 × 128
##    barcodes         sample nCount_Spatial nFeature_Spatial percent.mt percent.RB
##    <chr>            <chr>           <dbl>            <int>      <dbl>      <dbl>
##  1 AAACAAGTATCTCCC… T313             4319             2164      2.17        6.54
##  2 AAACAATCTACTAGC… T313             6005             2796      2.10        8.46
##  3 AAACACCAATAACTG… T313              349              254      4.18        7.74
##  4 AAACAGAGCGACTCC… T313            11394             4248      2.85        8.63
##  5 AAACAGCTTTCAGAA… T313              902              616      1.72        6.33
##  6 AAACAGGGTCTATAT… T313              175              144      5.49        6.33
##  7 AAACATGGTGAGAGG… T313             8327             2958      0.870       8.11
##  8 AAACCCGAACGAAAT… T313             2940             1595      2.21        7.21
##  9 AAACCGGGTAGGTAC… T313               96               83      1.57       10.2 
## 10 AAACCGTTCGTCCAG… T313              671              394      1.99        8.18
## # ℹ 3,507 more rows
## # ℹ 122 more variables: Spatial_snn_res.0.8 <fct>, seurat_clusters <fct>,
## #   AC_like <dbl>, AC_like_Prolif <dbl>, MES_like_hypoxia_independent <dbl>,
## #   MES_like_hypoxia_MHC <dbl>, NPC_like_neural <dbl>, NPC_like_OPC <dbl>,
## #   NPC_like_Prolif <dbl>, OPC_like <dbl>, OPC_like_Prolif <dbl>, cDC1 <dbl>,
## #   cDC2 <dbl>, DC1 <dbl>, DC2 <dbl>, DC3 <dbl>, Mast <dbl>,
## #   Mono_anti_infl <dbl>, Mono_hypoxia <dbl>, Mono_naive <dbl>, pDC <dbl>, …

# now 
getMetaDf(object)
## # A tibble: 3,517 × 128
##    barcodes         sample nCount_Spatial nFeature_Spatial percent.mt percent.RB
##    <chr>            <chr>           <dbl>            <int>      <dbl>      <dbl>
##  1 AAACAAGTATCTCCC… T313             4319             2164      2.17        6.54
##  2 AAACAATCTACTAGC… T313             6005             2796      2.10        8.46
##  3 AAACACCAATAACTG… T313              349              254      4.18        7.74
##  4 AAACAGAGCGACTCC… T313            11394             4248      2.85        8.63
##  5 AAACAGCTTTCAGAA… T313              902              616      1.72        6.33
##  6 AAACAGGGTCTATAT… T313              175              144      5.49        6.33
##  7 AAACATGGTGAGAGG… T313             8327             2958      0.870       8.11
##  8 AAACCCGAACGAAAT… T313             2940             1595      2.21        7.21
##  9 AAACCGGGTAGGTAC… T313               96               83      1.57       10.2 
## 10 AAACCGTTCGTCCAG… T313              671              394      1.99        8.18
## # ℹ 3,507 more rows
## # ℹ 122 more variables: Spatial_snn_res.0.8 <fct>, seurat_clusters <fct>,
## #   AC_like <dbl>, AC_like_Prolif <dbl>, MES_like_hypoxia_independent <dbl>,
## #   MES_like_hypoxia_MHC <dbl>, NPC_like_neural <dbl>, NPC_like_OPC <dbl>,
## #   NPC_like_Prolif <dbl>, OPC_like <dbl>, OPC_like_Prolif <dbl>, cDC1 <dbl>,
## #   cDC2 <dbl>, DC1 <dbl>, DC2 <dbl>, DC3 <dbl>, Mast <dbl>,
## #   Mono_anti_infl <dbl>, Mono_hypoxia <dbl>, Mono_naive <dbl>, pDC <dbl>, …
```

Example 42 (unknown):
```unknown
SpatialData
```

Example 43 (unknown):
```unknown
?SpatialData
```

Example 44 (unknown):
```unknown
registerImage()
```

Example 45 (unknown):
```unknown
createImageAnnotations()
```

Example 46 (unknown):
```unknown
plotSpatialAnnotations()
```

Example 47 (unknown):
```unknown
getSpatAnnOutlineDf()
```

Example 48 (unknown):
```unknown
getTissueOutlineDf()
```

Example 49 (unknown):
```unknown
# `as_is` = TRUE, skips any processing steps
coords_df <- getCoordsDf(object, as_is = TRUE)[1:10, ]
## Warning in check_object(object): SPATA2 object is of version 3.1.0. Current
## SPATA2 version is 3.1.3. Please use `updateSpataObject()`.

coords_df
## # A tibble: 10 × 7
##    barcodes           x_orig y_orig   row   col section          section_dbscan
##    <chr>               <dbl>  <dbl> <int> <int> <fct>            <chr>         
##  1 TAACCGTCCAGTTCAT-1   4002   2342     1    15 tissue_section_1 1             
##  2 CGCGTGCTATCAACGA-1   5189   2340     1    27 tissue_section_1 1             
##  3 TGGTGTGACAGACGAT-1   2716   2516     2     2 tissue_section_1 1             
##  4 ATCTATCGATGATCAA-1   2815   2688     3     3 tissue_section_1 1             
##  5 CGGTAACAAGATACAT-1   2914   2516     2     4 tissue_section_1 1             
##  6 TCGCCGGAGAGTCTTA-1   3013   2688     3     5 tissue_section_1 1             
##  7 GGAGGAGTGTGTTTAT-1   3112   2515     2     6 tissue_section_1 1             
##  8 TTAGGTGTGACTGGTC-1   3211   2687     3     7 tissue_section_1 1             
##  9 CAGGGCTAACGAAACC-1   3310   2515     2     8 tissue_section_1 1             
## 10 CCCGTGGGTTAATTGA-1   3409   2687     3     9 tissue_section_1 1
```

Example 50 (r):
```r
# `as_is` = TRUE, skips any processing steps
coords_df <- getCoordsDf(object, as_is = TRUE)[1:10, ]
## Warning in check_object(object): SPATA2 object is of version 3.1.0. Current
## SPATA2 version is 3.1.3. Please use `updateSpataObject()`.

coords_df
## # A tibble: 10 × 7
##    barcodes           x_orig y_orig   row   col section          section_dbscan
##    <chr>               <dbl>  <dbl> <int> <int> <fct>            <chr>         
##  1 TAACCGTCCAGTTCAT-1   4002   2342     1    15 tissue_section_1 1             
##  2 CGCGTGCTATCAACGA-1   5189   2340     1    27 tissue_section_1 1             
##  3 TGGTGTGACAGACGAT-1   2716   2516     2     2 tissue_section_1 1             
##  4 ATCTATCGATGATCAA-1   2815   2688     3     3 tissue_section_1 1             
##  5 CGGTAACAAGATACAT-1   2914   2516     2     4 tissue_section_1 1             
##  6 TCGCCGGAGAGTCTTA-1   3013   2688     3     5 tissue_section_1 1             
##  7 GGAGGAGTGTGTTTAT-1   3112   2515     2     6 tissue_section_1 1             
##  8 TTAGGTGTGACTGGTC-1   3211   2687     3     7 tissue_section_1 1             
##  9 CAGGGCTAACGAAACC-1   3310   2515     2     8 tissue_section_1 1             
## 10 CCCGTGGGTTAATTGA-1   3409   2687     3     9 tissue_section_1 1
```

Example 51 (r):
```r
# `as_is` = TRUE, skips any processing steps
coords_df <- getCoordsDf(object, as_is = TRUE)[1:10, ]
## Warning in check_object(object): SPATA2 object is of version 3.1.0. Current
## SPATA2 version is 3.1.3. Please use `updateSpataObject()`.

coords_df
## # A tibble: 10 × 7
##    barcodes           x_orig y_orig   row   col section          section_dbscan
##    <chr>               <dbl>  <dbl> <int> <int> <fct>            <chr>         
##  1 TAACCGTCCAGTTCAT-1   4002   2342     1    15 tissue_section_1 1             
##  2 CGCGTGCTATCAACGA-1   5189   2340     1    27 tissue_section_1 1             
##  3 TGGTGTGACAGACGAT-1   2716   2516     2     2 tissue_section_1 1             
##  4 ATCTATCGATGATCAA-1   2815   2688     3     3 tissue_section_1 1             
##  5 CGGTAACAAGATACAT-1   2914   2516     2     4 tissue_section_1 1             
##  6 TCGCCGGAGAGTCTTA-1   3013   2688     3     5 tissue_section_1 1             
##  7 GGAGGAGTGTGTTTAT-1   3112   2515     2     6 tissue_section_1 1             
##  8 TTAGGTGTGACTGGTC-1   3211   2687     3     7 tissue_section_1 1             
##  9 CAGGGCTAACGAAACC-1   3310   2515     2     8 tissue_section_1 1             
## 10 CCCGTGGGTTAATTGA-1   3409   2687     3     9 tissue_section_1 1
```

Example 52 (unknown):
```unknown
# extract an image scale factor for the image named "lowres"
isf <- getScaleFactor(object, img_name = "lowres", fct_name = "image")

isf
## [1] 0.03460208
```

Example 53 (r):
```r
# extract an image scale factor for the image named "lowres"
isf <- getScaleFactor(object, img_name = "lowres", fct_name = "image")

isf
## [1] 0.03460208
```

Example 54 (r):
```r
# extract an image scale factor for the image named "lowres"
isf <- getScaleFactor(object, img_name = "lowres", fct_name = "image")

isf
## [1] 0.03460208
```

Example 55 (unknown):
```unknown
# create variables x and y by applying the scale factor to the original coordinates
coords_df$x <- coords_df$x_orig * isf
coords_df$y <- coords_df$y_orig * isf

coords_df[,c("barcodes", "x_orig", "y_orig", "x", "y")]
## # A tibble: 10 × 5
##    barcodes           x_orig y_orig     x     y
##    <chr>               <dbl>  <dbl> <dbl> <dbl>
##  1 TAACCGTCCAGTTCAT-1   4002   2342 138.   81.0
##  2 CGCGTGCTATCAACGA-1   5189   2340 180.   81.0
##  3 TGGTGTGACAGACGAT-1   2716   2516  94.0  87.1
##  4 ATCTATCGATGATCAA-1   2815   2688  97.4  93.0
##  5 CGGTAACAAGATACAT-1   2914   2516 101.   87.1
##  6 TCGCCGGAGAGTCTTA-1   3013   2688 104.   93.0
##  7 GGAGGAGTGTGTTTAT-1   3112   2515 108.   87.0
##  8 TTAGGTGTGACTGGTC-1   3211   2687 111.   93.0
##  9 CAGGGCTAACGAAACC-1   3310   2515 115.   87.0
## 10 CCCGTGGGTTAATTGA-1   3409   2687 118.   93.0
```

Example 56 (r):
```r
# create variables x and y by applying the scale factor to the original coordinates
coords_df$x <- coords_df$x_orig * isf
coords_df$y <- coords_df$y_orig * isf

coords_df[,c("barcodes", "x_orig", "y_orig", "x", "y")]
## # A tibble: 10 × 5
##    barcodes           x_orig y_orig     x     y
##    <chr>               <dbl>  <dbl> <dbl> <dbl>
##  1 TAACCGTCCAGTTCAT-1   4002   2342 138.   81.0
##  2 CGCGTGCTATCAACGA-1   5189   2340 180.   81.0
##  3 TGGTGTGACAGACGAT-1   2716   2516  94.0  87.1
##  4 ATCTATCGATGATCAA-1   2815   2688  97.4  93.0
##  5 CGGTAACAAGATACAT-1   2914   2516 101.   87.1
##  6 TCGCCGGAGAGTCTTA-1   3013   2688 104.   93.0
##  7 GGAGGAGTGTGTTTAT-1   3112   2515 108.   87.0
##  8 TTAGGTGTGACTGGTC-1   3211   2687 111.   93.0
##  9 CAGGGCTAACGAAACC-1   3310   2515 115.   87.0
## 10 CCCGTGGGTTAATTGA-1   3409   2687 118.   93.0
```

Example 57 (r):
```r
# create variables x and y by applying the scale factor to the original coordinates
coords_df$x <- coords_df$x_orig * isf
coords_df$y <- coords_df$y_orig * isf

coords_df[,c("barcodes", "x_orig", "y_orig", "x", "y")]
## # A tibble: 10 × 5
##    barcodes           x_orig y_orig     x     y
##    <chr>               <dbl>  <dbl> <dbl> <dbl>
##  1 TAACCGTCCAGTTCAT-1   4002   2342 138.   81.0
##  2 CGCGTGCTATCAACGA-1   5189   2340 180.   81.0
##  3 TGGTGTGACAGACGAT-1   2716   2516  94.0  87.1
##  4 ATCTATCGATGATCAA-1   2815   2688  97.4  93.0
##  5 CGGTAACAAGATACAT-1   2914   2516 101.   87.1
##  6 TCGCCGGAGAGTCTTA-1   3013   2688 104.   93.0
##  7 GGAGGAGTGTGTTTAT-1   3112   2515 108.   87.0
##  8 TTAGGTGTGACTGGTC-1   3211   2687 111.   93.0
##  9 CAGGGCTAACGAAACC-1   3310   2515 115.   87.0
## 10 CCCGTGGGTTAATTGA-1   3409   2687 118.   93.0
```

Example 58 (unknown):
```unknown
SpatialData
```

---

## Initiation of individual SPATA2 objects • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/initiation-and-preprocessing-customized.html

**Contents:**
- Initiation of individual SPATA2 objects
- 1. Introduction
- 2. Initiate the object
  - 2.1 With minimal requirements
  - 2.2 Including images
    - 2.2.1 Aligned images
    - 2.2.2 Not-aligned images
    - Bad Scaling
    - Bad justification
- 3. SI units and the pixel scale factor
- 4. The spatial method
  - 4.1 The concept
  - 4.2 Create it yourself

While SPATA2 provides functions to initiate SPATA2 objects with standardized output from common platforms like Visium or MERFISH, you can initiate a SPATA2 object from scratch with individual data as long as your data meets the following criteria:

Everything else is optional. This tutorial guides you through the required steps and best practices.

The function to use is initiateSpataObject(). Minimal requirements to actually create a SPATA2 object include:

This code chunks creates a SPATA2 object from scratch with minimal requirements.

You can either register images after creating the object or do it during the initiation. Whether you have it in your global environment or whether you read it from a directory, the image should be compatible with the EBImage package - which is the case for almost all images. If you use img_dir the directory of the image is stored, too, so you can conveniently switch between images if you have registered multiple.

What if your image is not aligned with the coordinates of your observations which are stored in the coords_df? There are two kinds of problems that could arise.

One problem could be that the x- and y-coordinates of coords_df are scaled to a different resolution than the image. In the example below, the SPATA2 object is initiated with an image that is smaller in dimensions compared to the scaling of the coordinates of the observations.

In this case a scale factor is needed.

If the image needs additional justification in terms horizontal or vertical translation, rotation or stretching, please refer to the vignette on image handling.

In SPATA2, the pixel scale factor is used to transform the coordinates from pixel (or loose numeric values) to SI units. It is a numeric value that comes with an attribute which indicates the SI unit to which the pixel- or the loose numeric value - is scaled (e.g. mm / px). It is applied after the coordinates have been scaled to the image resolution.

Note, that the name pixel scale factor has evolved historically, since SPATA2 was developed with the Visium platform in mind. The term does not fit perfectly for platforms such as MERFISH or Xenium experiments since they do not provide an image and the coordinates are provided in SI units (despite being dealt with as simple numeric values in R). A more fitting name would be loose-numeric-value-to-SI-factor - that’s quite long, though. Furthermore, the SI unit system of SPATA2 works stable and we don’t want to touch it. Therefore, the name pixel scale factor remains.

The pixel scale factor must not necessarily be provided. The function computePixelScaleFactor() can compute it if a certain criteria is met. Namely that there is a fixed center-to-center distance inherent to the method or platform that underlies the data set, as is the case for the Visium platform. For that, we need the SpatialMethod class.

So far we have created SPATA2 objects without giving any thought to the spatial method underlying the data. However, the spatial method or platform based on which the data was created often contains specifics that are important and useful for some functions. SPATA2 stores information around that in an S4 object of class SpatialMethod. In case of initiateSpataObject() which does not read data from a predefined platform but with individual data the argument spatial_method defaults to ‘Undefined’. The SpatialMethod class provides information about the experiment set up and tells certain functions whether it is valid to use them with your data set or not.

You can read more about this class with SpatialMethod. Every platform known to SPATA2 has such a SpatialMethod object defined. Consider the object for the Visium platform with the 6.5mm x 6.5mm capture area, in SPATA2 referred to as VisiumSmall.

Depending on the content of this object, in particular the slot @method_specifics, certain functions in SPATA2 work with you data and certain functions do not. For instance, if information about the center-to-center distance in slot @method_specifics$ccd is missing the function computePixelScaleFactor() does not work, since it needs the center-to-center distance.

To create a valid SpatialMethod object, you need only three aspects: the observational unit, the name of the method and the default unit. Everything else is optional.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
initiation-and-preprocessing-customized.Rmd
```

Example 2 (unknown):
```unknown
initiateSpataObject()
```

Example 3 (unknown):
```unknown
sample_name
```

Example 4 (unknown):
```unknown
## use SPATA2 intern example data
data("example_data")

count_mtr <- example_data$count_mtr
coords_df <- example_data$coords_df

# show count mtr structure
count_mtr[1:5, 1:5]
```

Example 5 (r):
```r
## use SPATA2 intern example data
data("example_data")

count_mtr <- example_data$count_mtr
coords_df <- example_data$coords_df

# show count mtr structure
count_mtr[1:5, 1:5]
```

Example 6 (r):
```r
## use SPATA2 intern example data
data("example_data")

count_mtr <- example_data$count_mtr
coords_df <- example_data$coords_df

# show count mtr structure
count_mtr[1:5, 1:5]
```

Example 7 (python):
```python
## 5 x 5 sparse Matrix of class "dgCMatrix"
##       AAACAAGTATCTCCCA-1 AAACACCAATAACTGC-1 AAACAGAGCGACTCCT-1
## MT1X                   1                  2                  3
## ADM                    .                  1                  1
## IGKC                   .                  .                  .
## VEGFA                  1                  .                  .
## DDIT3                  1                  1                  1
##       AAACAGCTTTCAGAAG-1 AAACAGGGTCTATATT-1
## MT1X                   2                  3
## ADM                    .                  .
## IGKC                   .                  .
## VEGFA                  .                  1
## DDIT3                  1                  .
```

Example 8 (python):
```python
## 5 x 5 sparse Matrix of class "dgCMatrix"
##       AAACAAGTATCTCCCA-1 AAACACCAATAACTGC-1 AAACAGAGCGACTCCT-1
## MT1X                   1                  2                  3
## ADM                    .                  1                  1
## IGKC                   .                  .                  .
## VEGFA                  1                  .                  .
## DDIT3                  1                  1                  1
##       AAACAGCTTTCAGAAG-1 AAACAGGGTCTATATT-1
## MT1X                   2                  3
## ADM                    .                  .
## IGKC                   .                  .
## VEGFA                  .                  1
## DDIT3                  1                  .
```

Example 9 (unknown):
```unknown
# show coords data.frame structure
coords_df
```

Example 10 (r):
```r
# show coords data.frame structure
coords_df
```

Example 11 (r):
```r
# show coords data.frame structure
coords_df
```

Example 12 (unknown):
```unknown
## # A tibble: 3,733 × 3
##    barcodes           x_orig y_orig
##    <chr>               <dbl>  <dbl>
##  1 AAACAAGTATCTCCCA-1   435.  226. 
##  2 AAACACCAATAACTGC-1   132.  171. 
##  3 AAACAGAGCGACTCCT-1   407.  455. 
##  4 AAACAGCTTTCAGAAG-1    96   273  
##  5 AAACAGGGTCTATATT-1   110.  247. 
##  6 AAACAGTGTTCCTGGG-1   219.   81.8
##  7 AAACATTTCCCGGATT-1   416.  157. 
##  8 AAACCGGGTAGGTACC-1   165.  279. 
##  9 AAACCGTTCGTCCAGG-1   216.  215. 
## 10 AAACCTAAGCAGCCGG-1   365.  132. 
## # ℹ 3,723 more rows
```

Example 13 (unknown):
```unknown
## # A tibble: 3,733 × 3
##    barcodes           x_orig y_orig
##    <chr>               <dbl>  <dbl>
##  1 AAACAAGTATCTCCCA-1   435.  226. 
##  2 AAACACCAATAACTGC-1   132.  171. 
##  3 AAACAGAGCGACTCCT-1   407.  455. 
##  4 AAACAGCTTTCAGAAG-1    96   273  
##  5 AAACAGGGTCTATATT-1   110.  247. 
##  6 AAACAGTGTTCCTGGG-1   219.   81.8
##  7 AAACATTTCCCGGATT-1   416.  157. 
##  8 AAACCGGGTAGGTACC-1   165.  279. 
##  9 AAACCGTTCGTCCAGG-1   216.  215. 
## 10 AAACCTAAGCAGCCGG-1   365.  132. 
## # ℹ 3,723 more rows
```

Example 14 (unknown):
```unknown
object_minimal <- 
  initiateSpataObject(
    sample_name = "my_object", # req. a
    modality = "gene", # req. b
    count_mtr = count_mtr, # req. c
    coords_df = coords_df # req. d
  )

# left plot
plotSurface(object_minimal)

# right plot
plotSurface(object_minimal, color_by = "METRN")
```

Example 15 (r):
```r
object_minimal <- 
  initiateSpataObject(
    sample_name = "my_object", # req. a
    modality = "gene", # req. b
    count_mtr = count_mtr, # req. c
    coords_df = coords_df # req. d
  )

# left plot
plotSurface(object_minimal)

# right plot
plotSurface(object_minimal, color_by = "METRN")
```

Example 16 (r):
```r
object_minimal <- 
  initiateSpataObject(
    sample_name = "my_object", # req. a
    modality = "gene", # req. b
    count_mtr = count_mtr, # req. c
    coords_df = coords_df # req. d
  )

# left plot
plotSurface(object_minimal)

# right plot
plotSurface(object_minimal, color_by = "METRN")
```

Example 17 (python):
```python
# get an image from the example data (or read in your own)
img_normres <- example_data$img_normres

dim(img_normres)
```

Example 18 (r):
```r
# get an image from the example data (or read in your own)
img_normres <- example_data$img_normres

dim(img_normres)
```

Example 19 (r):
```r
# get an image from the example data (or read in your own)
img_normres <- example_data$img_normres

dim(img_normres)
```

Example 20 (unknown):
```unknown
## [1] 576 600   3
```

Example 21 (unknown):
```unknown
## [1] 576 600   3
```

Example 22 (python):
```python
# initiate the object with an image
object_init_with_img <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_normres, # provide the image
    img_name = "norm_res" # name the image
  )

# register the image afterwards
object_minimal <- 
  registerImage(
    object = object_minimal, # object from previous code chunk
    img = img_normres, 
    img_name = "norm_res",
    unload = FALSE
    )

# both result in the same output

# left plot
plotSurface(object_init_with_img, display_image = T) 

# right plot
plotSurface(object_minimal, display_image = T)
```

Example 23 (r):
```r
# initiate the object with an image
object_init_with_img <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_normres, # provide the image
    img_name = "norm_res" # name the image
  )

# register the image afterwards
object_minimal <- 
  registerImage(
    object = object_minimal, # object from previous code chunk
    img = img_normres, 
    img_name = "norm_res",
    unload = FALSE
    )

# both result in the same output

# left plot
plotSurface(object_init_with_img, display_image = T) 

# right plot
plotSurface(object_minimal, display_image = T)
```

Example 24 (r):
```r
# initiate the object with an image
object_init_with_img <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_normres, # provide the image
    img_name = "norm_res" # name the image
  )

# register the image afterwards
object_minimal <- 
  registerImage(
    object = object_minimal, # object from previous code chunk
    img = img_normres, 
    img_name = "norm_res",
    unload = FALSE
    )

# both result in the same output

# left plot
plotSurface(object_init_with_img, display_image = T) 

# right plot
plotSurface(object_minimal, display_image = T)
```

Example 25 (unknown):
```unknown
# an image
img_lowres <- example_data$img_lowres
class(img_lowres)
## [1] "Image"
## attr(,"package")
## [1] "EBImage"

# dimensions lowres image
dim(img_lowres)
## [1] 200 208   3

# dimensions coordinates
coords_df <- getCoordsDf(object_minimal)

# maxima of x- and y-coordinates surpass their respective image axes
map(.x = coords_df[,c("x", "y")], .f = range)
## $x
## [1]  70.32 485.76
## 
## $y
## [1]  74.16 513.24

object_badly_scaled <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_lowres, 
    img_name = "lowres" 
  )

# the plotted observations -> bad alignment
# left plot (axes range is scaled to observation range by default)
plotSurface(object_badly_scaled, pt_clr = "red", display_image = T) + 
  theme_bw()

# right plot with increased axes scale 
plotSurface(object_badly_scaled, pt_clr = "red", display_image = T, xrange = c(0, 600), yrange = c(0, 600)) + 
  theme_bw()
```

Example 26 (r):
```r
# an image
img_lowres <- example_data$img_lowres
class(img_lowres)
## [1] "Image"
## attr(,"package")
## [1] "EBImage"

# dimensions lowres image
dim(img_lowres)
## [1] 200 208   3

# dimensions coordinates
coords_df <- getCoordsDf(object_minimal)

# maxima of x- and y-coordinates surpass their respective image axes
map(.x = coords_df[,c("x", "y")], .f = range)
## $x
## [1]  70.32 485.76
## 
## $y
## [1]  74.16 513.24

object_badly_scaled <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_lowres, 
    img_name = "lowres" 
  )

# the plotted observations -> bad alignment
# left plot (axes range is scaled to observation range by default)
plotSurface(object_badly_scaled, pt_clr = "red", display_image = T) + 
  theme_bw()

# right plot with increased axes scale 
plotSurface(object_badly_scaled, pt_clr = "red", display_image = T, xrange = c(0, 600), yrange = c(0, 600)) + 
  theme_bw()
```

Example 27 (r):
```r
# an image
img_lowres <- example_data$img_lowres
class(img_lowres)
## [1] "Image"
## attr(,"package")
## [1] "EBImage"

# dimensions lowres image
dim(img_lowres)
## [1] 200 208   3

# dimensions coordinates
coords_df <- getCoordsDf(object_minimal)

# maxima of x- and y-coordinates surpass their respective image axes
map(.x = coords_df[,c("x", "y")], .f = range)
## $x
## [1]  70.32 485.76
## 
## $y
## [1]  74.16 513.24

object_badly_scaled <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_lowres, 
    img_name = "lowres" 
  )

# the plotted observations -> bad alignment
# left plot (axes range is scaled to observation range by default)
plotSurface(object_badly_scaled, pt_clr = "red", display_image = T) + 
  theme_bw()

# right plot with increased axes scale 
plotSurface(object_badly_scaled, pt_clr = "red", display_image = T, xrange = c(0, 600), yrange = c(0, 600)) + 
  theme_bw()
```

Example 28 (python):
```python
# compute an image scale factor (or obtain it otherwise)
isf <- max(dim(img_lowres)) / max(dim(img_normres))

print(isf)
## [1] 0.3466667

object_well_scaled <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_lowres, 
    img_name = "lowres", 
    scale_factors = list(image = isf) # provide the scale factor!
  )

# the image scale factor is used to scale the coordinates to the image that
# is currently active, which is the image 'lowres' since object_well_scaled contains
# only that
plotSurface(object_well_scaled, pt_clr = "red", display_image = T) + 
  theme_bw()
```

Example 29 (r):
```r
# compute an image scale factor (or obtain it otherwise)
isf <- max(dim(img_lowres)) / max(dim(img_normres))

print(isf)
## [1] 0.3466667

object_well_scaled <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_lowres, 
    img_name = "lowres", 
    scale_factors = list(image = isf) # provide the scale factor!
  )

# the image scale factor is used to scale the coordinates to the image that
# is currently active, which is the image 'lowres' since object_well_scaled contains
# only that
plotSurface(object_well_scaled, pt_clr = "red", display_image = T) + 
  theme_bw()
```

Example 30 (r):
```r
# compute an image scale factor (or obtain it otherwise)
isf <- max(dim(img_lowres)) / max(dim(img_normres))

print(isf)
## [1] 0.3466667

object_well_scaled <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_lowres, 
    img_name = "lowres", 
    scale_factors = list(image = isf) # provide the scale factor!
  )

# the image scale factor is used to scale the coordinates to the image that
# is currently active, which is the image 'lowres' since object_well_scaled contains
# only that
plotSurface(object_well_scaled, pt_clr = "red", display_image = T) + 
  theme_bw()
```

Example 31 (unknown):
```unknown
# for some image adjustments
library(EBImage)

# mess up the image justification
img_bad_just <- 
  flip(example_data$img_normres) %>% 
  rotate(angle = 47, bg.col = "white") %>% 
  translate(v = c(20, 55), bg.col = "white")
  
# initiate the SPATA2 object with it
object_bad_just <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_bad_just, 
    img_name = "bad_just"
  )

plotSurface(object_bad_just, pt_clr = "red", display_image = T)
```

Example 32 (r):
```r
# for some image adjustments
library(EBImage)

# mess up the image justification
img_bad_just <- 
  flip(example_data$img_normres) %>% 
  rotate(angle = 47, bg.col = "white") %>% 
  translate(v = c(20, 55), bg.col = "white")
  
# initiate the SPATA2 object with it
object_bad_just <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_bad_just, 
    img_name = "bad_just"
  )

plotSurface(object_bad_just, pt_clr = "red", display_image = T)
```

Example 33 (r):
```r
# for some image adjustments
library(EBImage)

# mess up the image justification
img_bad_just <- 
  flip(example_data$img_normres) %>% 
  rotate(angle = 47, bg.col = "white") %>% 
  translate(v = c(20, 55), bg.col = "white")
  
# initiate the SPATA2 object with it
object_bad_just <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_bad_just, 
    img_name = "bad_just"
  )

plotSurface(object_bad_just, pt_clr = "red", display_image = T)
```

Example 34 (python):
```python
# we computed that beforehand...
psf <- 0.01368328
attr(psf, which = "unit") <- "mm/px"

if(FALSE){
  
  # this is the scale factor MERFISH and Xenium objects are inititated with
  # since the coordinates already come in um units
  psf <- 1
  attr(psf, which = "unit") <- "um/px"
  
}

# usage of the pixel scale factor translated: 
# multiply the x- and y-coordinates with this factor to obtain 
# x- and y-coordinates in mm scale
print(psf)
## [1] 0.01368328
## attr(,"unit")
## [1] "mm/px"

object_advanced <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_normres, # provide the image
    img_name = "norm_res", # name the image
    scale_factors = list(pixel = psf) # the pixel scale factor for image norm_res
  )


# object_advanced has been created with a pixel scale factor
containsScaleFactor(object_advanced, fct_name = "pixel")
## [1] TRUE

# object_minimal has not (!) been created with a pixel scale factor
containsScaleFactor(object_minimal, fct_name = "pixel")
## [1] FALSE

# note how the factor works for all kinds of  units
getPixelScaleFactor(object_advanced, unit = "um")
## [1] 13.68328
## attr(,"unit")
## [1] "um/px"
```

Example 35 (r):
```r
# we computed that beforehand...
psf <- 0.01368328
attr(psf, which = "unit") <- "mm/px"

if(FALSE){
  
  # this is the scale factor MERFISH and Xenium objects are inititated with
  # since the coordinates already come in um units
  psf <- 1
  attr(psf, which = "unit") <- "um/px"
  
}

# usage of the pixel scale factor translated: 
# multiply the x- and y-coordinates with this factor to obtain 
# x- and y-coordinates in mm scale
print(psf)
## [1] 0.01368328
## attr(,"unit")
## [1] "mm/px"

object_advanced <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_normres, # provide the image
    img_name = "norm_res", # name the image
    scale_factors = list(pixel = psf) # the pixel scale factor for image norm_res
  )


# object_advanced has been created with a pixel scale factor
containsScaleFactor(object_advanced, fct_name = "pixel")
## [1] TRUE

# object_minimal has not (!) been created with a pixel scale factor
containsScaleFactor(object_minimal, fct_name = "pixel")
## [1] FALSE

# note how the factor works for all kinds of  units
getPixelScaleFactor(object_advanced, unit = "um")
## [1] 13.68328
## attr(,"unit")
## [1] "um/px"
```

Example 36 (r):
```r
# we computed that beforehand...
psf <- 0.01368328
attr(psf, which = "unit") <- "mm/px"

if(FALSE){
  
  # this is the scale factor MERFISH and Xenium objects are inititated with
  # since the coordinates already come in um units
  psf <- 1
  attr(psf, which = "unit") <- "um/px"
  
}

# usage of the pixel scale factor translated: 
# multiply the x- and y-coordinates with this factor to obtain 
# x- and y-coordinates in mm scale
print(psf)
## [1] 0.01368328
## attr(,"unit")
## [1] "mm/px"

object_advanced <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_normres, # provide the image
    img_name = "norm_res", # name the image
    scale_factors = list(pixel = psf) # the pixel scale factor for image norm_res
  )


# object_advanced has been created with a pixel scale factor
containsScaleFactor(object_advanced, fct_name = "pixel")
## [1] TRUE

# object_minimal has not (!) been created with a pixel scale factor
containsScaleFactor(object_minimal, fct_name = "pixel")
## [1] FALSE

# note how the factor works for all kinds of  units
getPixelScaleFactor(object_advanced, unit = "um")
## [1] 13.68328
## attr(,"unit")
## [1] "um/px"
```

Example 37 (unknown):
```unknown
computePixelScaleFactor()
```

Example 38 (unknown):
```unknown
SpatialMethod
```

Example 39 (unknown):
```unknown
SpatialMethod
```

Example 40 (unknown):
```unknown
initiateSpataObject()
```

Example 41 (unknown):
```unknown
spatial_method
```

Example 42 (unknown):
```unknown
SpatialMethod
```

Example 43 (unknown):
```unknown
# show overview
object_minimal
```

Example 44 (r):
```r
# show overview
object_minimal
```

Example 45 (r):
```r
# show overview
object_minimal
```

Example 46 (python):
```python
## An object of class SPATA2
## Sample: my_object 
## Size: 3733 x 2000 (undefined observations x molecules)
## Memory: 84.15 Mb
## Platform: Undefined 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 2000
##  Matrices (1):
##  -counts (active)
## Registered images (1):
## - norm_res (576x600 px, active, loaded)
## Meta variables (1): sample
```

Example 47 (python):
```python
## An object of class SPATA2
## Sample: my_object 
## Size: 3733 x 2000 (undefined observations x molecules)
## Memory: 84.15 Mb
## Platform: Undefined 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 2000
##  Matrices (1):
##  -counts (active)
## Registered images (1):
## - norm_res (576x600 px, active, loaded)
## Meta variables (1): sample
```

Example 48 (unknown):
```unknown
SpatialMethod
```

Example 49 (unknown):
```unknown
SpatialMethod
```

Example 50 (unknown):
```unknown
VisiumSmall
```

Example 51 (unknown):
```unknown
# show the class
class(VisiumSmall)
```

Example 52 (r):
```r
# show the class
class(VisiumSmall)
```

Example 53 (r):
```r
# show the class
class(VisiumSmall)
```

Example 54 (unknown):
```unknown
## [1] "SpatialMethod"
## attr(,"package")
## [1] "SPATA2"
```

Example 55 (unknown):
```unknown
## [1] "SpatialMethod"
## attr(,"package")
## [1] "SPATA2"
```

Example 56 (unknown):
```unknown
# show the slot names 
slotNames(VisiumSmall)
```

Example 57 (r):
```r
# show the slot names 
slotNames(VisiumSmall)
```

Example 58 (r):
```r
# show the slot names 
slotNames(VisiumSmall)
```

Example 59 (unknown):
```unknown
## [1] "info"               "method_specifics"   "name"              
## [4] "unit"               "observational_unit" "version"
```

Example 60 (unknown):
```unknown
## [1] "info"               "method_specifics"   "name"              
## [4] "unit"               "observational_unit" "version"
```

Example 61 (unknown):
```unknown
# show the content of each slot as a list 
show(VisiumSmall)
```

Example 62 (r):
```r
# show the content of each slot as a list 
show(VisiumSmall)
```

Example 63 (r):
```r
# show the content of each slot as a list 
show(VisiumSmall)
```

Example 64 (python):
```python
## An object of class 'SpatialMethod'.
```

Example 65 (python):
```python
## An object of class 'SpatialMethod'.
```

Example 66 (unknown):
```unknown
# contrast this with the spatial method with which 
# undefined SPATA2 objects are created by default
show(spatial_methods$Undefined)
```

Example 67 (r):
```r
# contrast this with the spatial method with which 
# undefined SPATA2 objects are created by default
show(spatial_methods$Undefined)
```

Example 68 (r):
```r
# contrast this with the spatial method with which 
# undefined SPATA2 objects are created by default
show(spatial_methods$Undefined)
```

Example 69 (python):
```python
## An object of class 'SpatialMethod'.
```

Example 70 (python):
```python
## An object of class 'SpatialMethod'.
```

Example 71 (unknown):
```unknown
@method_specifics$ccd
```

Example 72 (unknown):
```unknown
computePixelScaleFactor()
```

Example 73 (unknown):
```unknown
SpatialMethod
```

Example 74 (unknown):
```unknown
sp_method <- 
  createSpatialMethod(
    observational_unit = "spot", 
    name = "MyPlatform",
    unit = "mm", 
    method_specifics = list("ccd" = "100um") # optional  
    )

# create a SPATA2 object with a defined spatial method
object_advanced <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_normres, 
    img_name = "norm_res", 
    spatial_method = sp_method
  )

# the platform appears in the overview
show(object_advanced)
```

Example 75 (r):
```r
sp_method <- 
  createSpatialMethod(
    observational_unit = "spot", 
    name = "MyPlatform",
    unit = "mm", 
    method_specifics = list("ccd" = "100um") # optional  
    )

# create a SPATA2 object with a defined spatial method
object_advanced <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_normres, 
    img_name = "norm_res", 
    spatial_method = sp_method
  )

# the platform appears in the overview
show(object_advanced)
```

Example 76 (r):
```r
sp_method <- 
  createSpatialMethod(
    observational_unit = "spot", 
    name = "MyPlatform",
    unit = "mm", 
    method_specifics = list("ccd" = "100um") # optional  
    )

# create a SPATA2 object with a defined spatial method
object_advanced <- 
  initiateSpataObject(
    sample_name = "my_object", 
    modality = "gene", 
    count_mtr = count_mtr, 
    coords_df = coords_df, 
    img = img_normres, 
    img_name = "norm_res", 
    spatial_method = sp_method
  )

# the platform appears in the overview
show(object_advanced)
```

Example 77 (python):
```python
## An object of class SPATA2
## Sample: my_object 
## Size: 3733 x 2000 (spots x molecules)
## Memory: 84.21 Mb
## Platform: MyPlatform 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 2000
##  Matrices (1):
##  -counts (active)
## Registered images (1):
## - norm_res (576x600 px, active, loaded)
## Meta variables (1): sample
```

Example 78 (python):
```python
## An object of class SPATA2
## Sample: my_object 
## Size: 3733 x 2000 (spots x molecules)
## Memory: 84.21 Mb
## Platform: MyPlatform 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 2000
##  Matrices (1):
##  -counts (active)
## Registered images (1):
## - norm_res (576x600 px, active, loaded)
## Meta variables (1): sample
```

Example 79 (unknown):
```unknown
# the SPATA2 object contains information about the spatial method underlying its data
# which qualifies it for automatic computation of the pixel scale factor
containsCCD(object_advanced)
```

Example 80 (r):
```r
# the SPATA2 object contains information about the spatial method underlying its data
# which qualifies it for automatic computation of the pixel scale factor
containsCCD(object_advanced)
```

Example 81 (r):
```r
# the SPATA2 object contains information about the spatial method underlying its data
# which qualifies it for automatic computation of the pixel scale factor
containsCCD(object_advanced)
```

Example 82 (unknown):
```unknown
## [1] TRUE
```

Example 83 (unknown):
```unknown
## [1] TRUE
```

Example 84 (unknown):
```unknown
object_advanced <- computePixelScaleFactor(object_advanced)

# looks familiar?
getPixelScaleFactor(object_advanced, unit = "mm")
```

Example 85 (r):
```r
object_advanced <- computePixelScaleFactor(object_advanced)

# looks familiar?
getPixelScaleFactor(object_advanced, unit = "mm")
```

Example 86 (r):
```r
object_advanced <- computePixelScaleFactor(object_advanced)

# looks familiar?
getPixelScaleFactor(object_advanced, unit = "mm")
```

Example 87 (unknown):
```unknown
## [1] 0.01368328
## attr(,"unit")
## [1] "mm/px"
```

Example 88 (unknown):
```unknown
## [1] 0.01368328
## attr(,"unit")
## [1] "mm/px"
```

---

## Spatial Trajectories • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/creating-spatial-trajectories.html

**Contents:**
- Spatial Trajectories
- 1. Introduction
- 2. Creating spatial trajectories

With spatial trajectory analysis SPATA2 introduces a new approach to find, analyze and visualize differently expressed genes and gene-sets in a spatial context. While the classic differential gene expression analyzes differences between experimental groups as a whole it neglects changes of expression levels that can only be seen while maintaining the spatial dimensions. Spatial trajectories allow to answer questions that include such a spatial component. E.g.:

The spatial trajectory tools provided in SPATA2 enable new ways of visualization as well as new possibilities to screen for genes. As an example we are using a spatial transcriptomic sample of a central nervous system malignancy that features three different, adjacent histological areas: Tumor, a transition zone as well as infiltrated cortex.

Spatial trajectories can be added to the SPATA2 object via two functions, namely createSpatialTrajectories() and addSpatialTrajectory(). The animation below shows the interface of createSpatialTrajectories(). To draw a trajectory double click on the surface plot to mark the trajectory’s starting point and then double click again to mark the endpoint. The result should look somewhat like the trajectory drawn in the figure below the animation.

If you are satisfied with the course of the trajectory determine the width of the trajectory’s scope on the left and click on highlight. note that the width parameter can always be adjusted afterwards. Then enter a valid ID with which you want to name the trajectory and click on ‘Save Trajectory’. Make sure to click on ‘Close Application’ when you want to return in order to save the results in the returned SPATA2 object.

Instead of drawing the spatial trajectory you can add it directly by explicitly naming its course via start- and endpoint using the function addSpatialTrajectory().

The area of the sample that is eventually included when the trajectory is used to obtain a gradient is defined by the length of the trajectory and the width parameter. Whether created interactively or manually with code, a default for the width parameter is set. We recommend to stick to a width parameter equal to the length of the trajectory which is the default for addSpatialTrajectory().

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
creating-spatial-trajectories.Rmd
```

Example 2 (unknown):
```unknown
# load required packages
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject(sample_name = "UKF269T", process = TRUE, meta = TRUE)

# histology only
plotSurface(object_t269, pt_alpha = 0)

# colored by histological classification
plotSurface(object_t269, color_by = "histology")
```

Example 3 (r):
```r
# load required packages
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject(sample_name = "UKF269T", process = TRUE, meta = TRUE)

# histology only
plotSurface(object_t269, pt_alpha = 0)

# colored by histological classification
plotSurface(object_t269, color_by = "histology")
```

Example 4 (r):
```r
# load required packages
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject(sample_name = "UKF269T", process = TRUE, meta = TRUE)

# histology only
plotSurface(object_t269, pt_alpha = 0)

# colored by histological classification
plotSurface(object_t269, color_by = "histology")
```

Example 5 (unknown):
```unknown
createSpatialTrajectories()
```

Example 6 (unknown):
```unknown
addSpatialTrajectory()
```

Example 7 (unknown):
```unknown
createSpatialTrajectories()
```

Example 8 (unknown):
```unknown
# make sure to store the output in the object with <- 
object_t269 <- createSpatialTrajectories(object = object_t269)
```

Example 9 (r):
```r
# make sure to store the output in the object with <- 
object_t269 <- createSpatialTrajectories(object = object_t269)
```

Example 10 (r):
```r
# make sure to store the output in the object with <- 
object_t269 <- createSpatialTrajectories(object = object_t269)
```

Example 11 (unknown):
```unknown
addSpatialTrajectory()
```

Example 12 (unknown):
```unknown
# define start and end positions of the trajectory directly
# by default, the width equals the trajectory length
object_t269 <- 
  addSpatialTrajectory(
    object = object_t269,
    id = "horizontal_mid",
    start = c("1.5mm", "4mm"),
    end = c("6.5mm", "4mm"),
    overwrite = TRUE
  )
```

Example 13 (r):
```r
# define start and end positions of the trajectory directly
# by default, the width equals the trajectory length
object_t269 <- 
  addSpatialTrajectory(
    object = object_t269,
    id = "horizontal_mid",
    start = c("1.5mm", "4mm"),
    end = c("6.5mm", "4mm"),
    overwrite = TRUE
  )
```

Example 14 (r):
```r
# define start and end positions of the trajectory directly
# by default, the width equals the trajectory length
object_t269 <- 
  addSpatialTrajectory(
    object = object_t269,
    id = "horizontal_mid",
    start = c("1.5mm", "4mm"),
    end = c("6.5mm", "4mm"),
    overwrite = TRUE
  )
```

Example 15 (unknown):
```unknown
addSpatialTrajectory()
```

Example 16 (unknown):
```unknown
getTrajectoryWidth(object_t269, id = "horizontal_mid")
```

Example 17 (r):
```r
getTrajectoryWidth(object_t269, id = "horizontal_mid")
```

Example 18 (r):
```r
getTrajectoryWidth(object_t269, id = "horizontal_mid")
```

Example 19 (unknown):
```unknown
## [1] 372.0484
## attr(,"unit")
## [1] "px"
```

Example 20 (unknown):
```unknown
## [1] 372.0484
## attr(,"unit")
## [1] "px"
```

Example 21 (unknown):
```unknown
getTrajectoryLength(object_t269, id = "horizontal_mid")
```

Example 22 (r):
```r
getTrajectoryLength(object_t269, id = "horizontal_mid")
```

Example 23 (r):
```r
getTrajectoryLength(object_t269, id = "horizontal_mid")
```

Example 24 (unknown):
```unknown
## [1] 372.0484
## attr(,"unit")
## [1] "px"
```

Example 25 (unknown):
```unknown
## [1] 372.0484
## attr(,"unit")
## [1] "px"
```

Example 26 (unknown):
```unknown
# created with code 
plotSpatialTrajectories(
  object = object_t269, 
  ids = "horizontal_mid", 
  color_by = "histology"
)
```

Example 27 (r):
```r
# created with code 
plotSpatialTrajectories(
  object = object_t269, 
  ids = "horizontal_mid", 
  color_by = "histology"
)
```

Example 28 (r):
```r
# created with code 
plotSpatialTrajectories(
  object = object_t269, 
  ids = "horizontal_mid", 
  color_by = "histology"
)
```

---

## Installation • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/installation.html

**Contents:**
- Installation

In order to install SPATA2 with all its dependencies in the right order enter the following commands.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
installation.Rmd
```

Example 2 (python):
```python
# packages from biocmanager
if(!requireNamespace("BiocManager", quietly = TRUE)){
  
  install.packages("BiocManager")
      
}

BiocManager::install(c('BiocGenerics', 'DelayedArray', 'DelayedMatrixStats',
                       'limma', 'S4Vectors', 'SingleCellExperiment',
                       'SummarizedExperiment', 'batchelor', 'Matrix.utils', 'EBImage'))

# packages from github
if(!requireNamespace("devtools", quietly = TRUE)){
  
  install.packages("devtools")
  
}

devtools::install_github(repo = "kueckelj/confuns")
devtools::install_github(repo = "theMILOlab/SPATAData")
devtools::install_github(repo = "theMILOlab/SPATA2")
```

Example 3 (r):
```r
# packages from biocmanager
if(!requireNamespace("BiocManager", quietly = TRUE)){
  
  install.packages("BiocManager")
      
}

BiocManager::install(c('BiocGenerics', 'DelayedArray', 'DelayedMatrixStats',
                       'limma', 'S4Vectors', 'SingleCellExperiment',
                       'SummarizedExperiment', 'batchelor', 'Matrix.utils', 'EBImage'))

# packages from github
if(!requireNamespace("devtools", quietly = TRUE)){
  
  install.packages("devtools")
  
}

devtools::install_github(repo = "kueckelj/confuns")
devtools::install_github(repo = "theMILOlab/SPATAData")
devtools::install_github(repo = "theMILOlab/SPATA2")
```

Example 4 (r):
```r
# packages from biocmanager
if(!requireNamespace("BiocManager", quietly = TRUE)){
  
  install.packages("BiocManager")
      
}

BiocManager::install(c('BiocGenerics', 'DelayedArray', 'DelayedMatrixStats',
                       'limma', 'S4Vectors', 'SingleCellExperiment',
                       'SummarizedExperiment', 'batchelor', 'Matrix.utils', 'EBImage'))

# packages from github
if(!requireNamespace("devtools", quietly = TRUE)){
  
  install.packages("devtools")
  
}

devtools::install_github(repo = "kueckelj/confuns")
devtools::install_github(repo = "theMILOlab/SPATAData")
devtools::install_github(repo = "theMILOlab/SPATA2")
```

---

## Clustering • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/clustering.html

**Contents:**
- Clustering
- 1. Introduction
- 2. Clustering within SPATA2
- 3. Clustering outside of SPATA2

Grouping variables divide the observations of the sample into groups whose properties can be compared against each other. For instance, the grouping of observations can be the result of clustering algorithms or manual spatial segmentation. This tutorial shows how to apply and add clustering in SPATA2.

There are several algorithms out there that can be used to divide your sample into subgroups. SPATA2 provides wrappers around several clustering algorithms. Cluster algorithms that add their results immediately to the SPATA2 object are prefixed with with run-* and suffixed with *-Clustering(). E.g. runBayesSpaceClustering(), runKmeansClustering(), runSeuratClustering().

Argument name or naming specifies the name of the output grouping variable. The resulting grouping variable names are available with getGroupingOptions().

Clustering can result from a multitude of cluster algorithms. If they are not implemented in SPATA2 functions you can add them using the addFeatures() function.

Only requirement is a barcodes variable to map the groups to the observations. Note that a variable must be of class factor in order to be recognized as a grouping variable.

Continue by visualizing your results or by investigating their transcriptional characteristics using differential expresseion analysis (DEA)).

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
clustering.Rmd
```

Example 2 (unknown):
```unknown
# load required packages
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 object
object_t313 <- downloadSpataObject(sample_name = "UKF313T")

# alternatively, use diet version (results might differ slightly)
object_t313 <- loadExampleObject(sample_name = "UKF313T", process = TRUE)

# show sample
plotImage(object_t313)
```

Example 3 (r):
```r
# load required packages
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 object
object_t313 <- downloadSpataObject(sample_name = "UKF313T")

# alternatively, use diet version (results might differ slightly)
object_t313 <- loadExampleObject(sample_name = "UKF313T", process = TRUE)

# show sample
plotImage(object_t313)
```

Example 4 (r):
```r
# load required packages
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 object
object_t313 <- downloadSpataObject(sample_name = "UKF313T")

# alternatively, use diet version (results might differ slightly)
object_t313 <- loadExampleObject(sample_name = "UKF313T", process = TRUE)

# show sample
plotImage(object_t313)
```

Example 5 (unknown):
```unknown
*-Clustering()
```

Example 6 (unknown):
```unknown
runBayesSpaceClustering()
```

Example 7 (unknown):
```unknown
runKmeansClustering()
```

Example 8 (unknown):
```unknown
runSeuratClustering()
```

Example 9 (unknown):
```unknown
# current grouping options 
getGroupingOptions(object_t313)
```

Example 10 (r):
```r
# current grouping options 
getGroupingOptions(object_t313)
```

Example 11 (r):
```r
# current grouping options 
getGroupingOptions(object_t313)
```

Example 12 (unknown):
```unknown
##           factor 
## "tissue_section"
```

Example 13 (unknown):
```unknown
##           factor 
## "tissue_section"
```

Example 14 (unknown):
```unknown
getGroupingOptions()
```

Example 15 (unknown):
```unknown
# run the pipeline
object_t313 <- 
  runBayesSpaceClustering(
    object = object_t313, 
    name = "bayes_space", # the name of the output grouping variable
    qs = 5
  )

# run PCA based on which clustering is conducted
object_t313 <- runPCA(object_t313, n_pcs = 20)

object_t313 <- 
  runKmeansClustering(
    object = object_t313, 
    ks = c(7, 8), 
    methods_kmeans = "Lloyd"
  )

# results are immediately stored in the objects feature data
getGroupingOptions(object_t313)
```

Example 16 (r):
```r
# run the pipeline
object_t313 <- 
  runBayesSpaceClustering(
    object = object_t313, 
    name = "bayes_space", # the name of the output grouping variable
    qs = 5
  )

# run PCA based on which clustering is conducted
object_t313 <- runPCA(object_t313, n_pcs = 20)

object_t313 <- 
  runKmeansClustering(
    object = object_t313, 
    ks = c(7, 8), 
    methods_kmeans = "Lloyd"
  )

# results are immediately stored in the objects feature data
getGroupingOptions(object_t313)
```

Example 17 (r):
```r
# run the pipeline
object_t313 <- 
  runBayesSpaceClustering(
    object = object_t313, 
    name = "bayes_space", # the name of the output grouping variable
    qs = 5
  )

# run PCA based on which clustering is conducted
object_t313 <- runPCA(object_t313, n_pcs = 20)

object_t313 <- 
  runKmeansClustering(
    object = object_t313, 
    ks = c(7, 8), 
    methods_kmeans = "Lloyd"
  )

# results are immediately stored in the objects feature data
getGroupingOptions(object_t313)
```

Example 18 (unknown):
```unknown
##            factor            factor            factor            factor 
##  "tissue_section" "seurat_clusters"     "bayes_space"        "Lloyd_k7" 
##            factor 
##        "Lloyd_k8"
```

Example 19 (unknown):
```unknown
##            factor            factor            factor            factor 
##  "tissue_section" "seurat_clusters"     "bayes_space"        "Lloyd_k7" 
##            factor 
##        "Lloyd_k8"
```

Example 20 (unknown):
```unknown
# left plot
plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "uc"
)

# right plot
plotSurface(
  object = object_t313, 
  color_by = "Lloyd_k7",
  pt_clrp = "jco"
  )
```

Example 21 (r):
```r
# left plot
plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "uc"
)

# right plot
plotSurface(
  object = object_t313, 
  color_by = "Lloyd_k7",
  pt_clrp = "jco"
  )
```

Example 22 (r):
```r
# left plot
plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "uc"
)

# right plot
plotSurface(
  object = object_t313, 
  color_by = "Lloyd_k7",
  pt_clrp = "jco"
  )
```

Example 23 (unknown):
```unknown
addFeatures()
```

Example 24 (unknown):
```unknown
# uses kmeans outside of SPATA2
kmeans_res <- 
  stats::kmeans(
    x = getPcaMtr(object_t313), 
    centers = 7, 
    algorithm = "Hartigan-Wong"
  )

head(kmeans_res[["cluster"]])
```

Example 25 (r):
```r
# uses kmeans outside of SPATA2
kmeans_res <- 
  stats::kmeans(
    x = getPcaMtr(object_t313), 
    centers = 7, 
    algorithm = "Hartigan-Wong"
  )

head(kmeans_res[["cluster"]])
```

Example 26 (r):
```r
# uses kmeans outside of SPATA2
kmeans_res <- 
  stats::kmeans(
    x = getPcaMtr(object_t313), 
    centers = 7, 
    algorithm = "Hartigan-Wong"
  )

head(kmeans_res[["cluster"]])
```

Example 27 (unknown):
```unknown
## AAACAAGTATCTCCCA-1 AAACAATCTACTAGCA-1 AAACACCAATAACTGC-1 AAACAGAGCGACTCCT-1 
##                  3                  5                  6                  3 
## AAACAGCTTTCAGAAG-1 AAACAGGGTCTATATT-1 
##                  1                  6
```

Example 28 (unknown):
```unknown
## AAACAAGTATCTCCCA-1 AAACAATCTACTAGCA-1 AAACACCAATAACTGC-1 AAACAGAGCGACTCCT-1 
##                  3                  5                  6                  3 
## AAACAGCTTTCAGAAG-1 AAACAGGGTCTATATT-1 
##                  1                  6
```

Example 29 (unknown):
```unknown
cluster_df <- 
  as.data.frame(kmeans_res[["cluster"]]) %>% 
  tibble::rownames_to_column(var = "barcodes") %>% 
  magrittr::set_colnames(value = c("barcodes", "kmeans_4_HW")) %>% 
  tibble::as_tibble()

cluster_df[["kmeans_4_HW"]] <- as.factor(cluster_df[["kmeans_4_HW"]])

cluster_df
```

Example 30 (r):
```r
cluster_df <- 
  as.data.frame(kmeans_res[["cluster"]]) %>% 
  tibble::rownames_to_column(var = "barcodes") %>% 
  magrittr::set_colnames(value = c("barcodes", "kmeans_4_HW")) %>% 
  tibble::as_tibble()

cluster_df[["kmeans_4_HW"]] <- as.factor(cluster_df[["kmeans_4_HW"]])

cluster_df
```

Example 31 (r):
```r
cluster_df <- 
  as.data.frame(kmeans_res[["cluster"]]) %>% 
  tibble::rownames_to_column(var = "barcodes") %>% 
  magrittr::set_colnames(value = c("barcodes", "kmeans_4_HW")) %>% 
  tibble::as_tibble()

cluster_df[["kmeans_4_HW"]] <- as.factor(cluster_df[["kmeans_4_HW"]])

cluster_df
```

Example 32 (unknown):
```unknown
## # A tibble: 3,517 × 2
##    barcodes           kmeans_4_HW
##    <chr>              <fct>      
##  1 AAACAAGTATCTCCCA-1 3          
##  2 AAACAATCTACTAGCA-1 5          
##  3 AAACACCAATAACTGC-1 6          
##  4 AAACAGAGCGACTCCT-1 3          
##  5 AAACAGCTTTCAGAAG-1 1          
##  6 AAACAGGGTCTATATT-1 6          
##  7 AAACATGGTGAGAGGA-1 4          
##  8 AAACCCGAACGAAATC-1 2          
##  9 AAACCGGGTAGGTACC-1 6          
## 10 AAACCGTTCGTCCAGG-1 1          
## # ℹ 3,507 more rows
```

Example 33 (unknown):
```unknown
## # A tibble: 3,517 × 2
##    barcodes           kmeans_4_HW
##    <chr>              <fct>      
##  1 AAACAAGTATCTCCCA-1 3          
##  2 AAACAATCTACTAGCA-1 5          
##  3 AAACACCAATAACTGC-1 6          
##  4 AAACAGAGCGACTCCT-1 3          
##  5 AAACAGCTTTCAGAAG-1 1          
##  6 AAACAGGGTCTATATT-1 6          
##  7 AAACATGGTGAGAGGA-1 4          
##  8 AAACCCGAACGAAATC-1 2          
##  9 AAACCGGGTAGGTACC-1 6          
## 10 AAACCGTTCGTCCAGG-1 1          
## # ℹ 3,507 more rows
```

Example 34 (unknown):
```unknown
# grouping options before adding
getGroupingOptions(object_t313)
```

Example 35 (r):
```r
# grouping options before adding
getGroupingOptions(object_t313)
```

Example 36 (r):
```r
# grouping options before adding
getGroupingOptions(object_t313)
```

Example 37 (unknown):
```unknown
##            factor            factor            factor            factor 
##  "tissue_section" "seurat_clusters"     "bayes_space"        "Lloyd_k7" 
##            factor 
##        "Lloyd_k8"
```

Example 38 (unknown):
```unknown
##            factor            factor            factor            factor 
##  "tissue_section" "seurat_clusters"     "bayes_space"        "Lloyd_k7" 
##            factor 
##        "Lloyd_k8"
```

Example 39 (unknown):
```unknown
# add the cluster results to the meta features
object_t313 <- 
  addFeatures(
    object = object_t313,
    feature_df = cluster_df
    )

# grouping options names afterwards
getGroupingOptions(object_t313)
```

Example 40 (r):
```r
# add the cluster results to the meta features
object_t313 <- 
  addFeatures(
    object = object_t313,
    feature_df = cluster_df
    )

# grouping options names afterwards
getGroupingOptions(object_t313)
```

Example 41 (r):
```r
# add the cluster results to the meta features
object_t313 <- 
  addFeatures(
    object = object_t313,
    feature_df = cluster_df
    )

# grouping options names afterwards
getGroupingOptions(object_t313)
```

Example 42 (unknown):
```unknown
##            factor            factor            factor            factor 
##  "tissue_section" "seurat_clusters"     "bayes_space"        "Lloyd_k7" 
##            factor            factor 
##        "Lloyd_k8"     "kmeans_4_HW"
```

Example 43 (unknown):
```unknown
##            factor            factor            factor            factor 
##  "tissue_section" "seurat_clusters"     "bayes_space"        "Lloyd_k7" 
##            factor            factor 
##        "Lloyd_k8"     "kmeans_4_HW"
```

Example 44 (unknown):
```unknown
plotSurface(
  object = object_t313,
  color_by = "kmeans_4_HW",
  pt_clrp = "jama"
  ) +
  labs(color = "Kmeans HW")
```

Example 45 (r):
```r
plotSurface(
  object = object_t313,
  color_by = "kmeans_4_HW",
  pt_clrp = "jama"
  ) +
  labs(color = "Kmeans HW")
```

Example 46 (r):
```r
plotSurface(
  object = object_t313,
  color_by = "kmeans_4_HW",
  pt_clrp = "jama"
  ) +
  labs(color = "Kmeans HW")
```

---

## Differential Expression Analysis (DEA) • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/dea.html

**Contents:**
- Differential Expression Analysis (DEA)
- 1. Introduction
- 2. Running the analysis
- 3. Extracting results
- 4. Visualize results
  - 4.1 Heatmaps
  - 4.2 Dotplots
  - 4.3 Box- and Violinplots
  - 4.4 Surface plots

Differential expression analysis (DEA) aims to discover quantitative changes in gene expression levels between defined experimental groups. Grouping information is stored in form of grouping variables in the meta data of SPATA2 object. This includes all SPATA2 intern generated grouping options such as spatial segmentation and clustering as well as any other grouping variable that has been added via addFeatures().

The function getGroupingOptions() returns the variable names based on which DEA can be conducted. This vignette conducts differential expression analysis based on the histological grouping. You can exchange ‘histology’ with ‘bayes_space’ whenever the grouping is specified to use the clustering results.

SPATA2 uses the function Seurat::FindAllMarkers() for differential expression analysis. It’s output is a data.frame in which each row corresponds to a gene that turned out to be a marker gene for one of the identity groups. Additional variables provide information about it’s p-value, adjusted p-value, logFold change etc. runDEA() does not alter the output but stores it in the SPATA2 object.

There are two main functions with which you can manually extract the DEA results desired. First, getDeaResultsDf() returns the original resulting data.frame of Seurat::FindAllMarkers(). getDeaGenes() returns a vector of gene names.

Using the arguments across_subset, min_lfc, n_highest_lfc, max_adj_pval, n_lowest_pval the output of the function can be adjusted to specific questions.

plotDeaHeatmap() visualizes the results of DEA by using to the results you would extract with getDeaResultsDf().

plotDeaDotPlot() visualizes the results of DEA either by group…

… or with all groups together.

There are additional ways to visualize the results of your DEA. As with almost all plotting functions in SPATA2 a vector of gene names is necessary for the function to know which genes to plot. getDeaGenes() is the second function to extract DEA results and a wrapper around getDeaResultsDf() that returns a vector gene names.

A vector of gene names as returned by getDeaGenes() is a perfectly valid input for other plotting functions.

getDeaGenes() complements plotSurfaceComparison().

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
addFeatures()
```

Example 2 (unknown):
```unknown
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject("UKF269T", process = TRUE, meta = TRUE)

# plot histology 
plotSurface(object_t269, color_by = "histology", pt_clrp = "npg")

# plot bayes space cluster
plotSurface(object_t269, color_by = "bayes_space", pt_clrp = "uc")
```

Example 3 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject("UKF269T", process = TRUE, meta = TRUE)

# plot histology 
plotSurface(object_t269, color_by = "histology", pt_clrp = "npg")

# plot bayes space cluster
plotSurface(object_t269, color_by = "bayes_space", pt_clrp = "uc")
```

Example 4 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject("UKF269T", process = TRUE, meta = TRUE)

# plot histology 
plotSurface(object_t269, color_by = "histology", pt_clrp = "npg")

# plot bayes space cluster
plotSurface(object_t269, color_by = "bayes_space", pt_clrp = "uc")
```

Example 5 (unknown):
```unknown
getGroupingOptions()
```

Example 6 (unknown):
```unknown
getGroupingOptions(object_t269)
```

Example 7 (r):
```r
getGroupingOptions(object_t269)
```

Example 8 (r):
```r
getGroupingOptions(object_t269)
```

Example 9 (unknown):
```unknown
##            factor            factor            factor            factor 
##  "tissue_section" "seurat_clusters"       "histology"     "bayes_space"
```

Example 10 (unknown):
```unknown
##            factor            factor            factor            factor 
##  "tissue_section" "seurat_clusters"       "histology"     "bayes_space"
```

Example 11 (unknown):
```unknown
Seurat::FindAllMarkers()
```

Example 12 (unknown):
```unknown
object_t269 <- runDEA(object = object_t269, across = "histology", method = "wilcox")
```

Example 13 (r):
```r
object_t269 <- runDEA(object = object_t269, across = "histology", method = "wilcox")
```

Example 14 (r):
```r
object_t269 <- runDEA(object = object_t269, across = "histology", method = "wilcox")
```

Example 15 (unknown):
```unknown
getDeaResultsDf()
```

Example 16 (unknown):
```unknown
Seurat::FindAllMarkers()
```

Example 17 (unknown):
```unknown
getDeaGenes()
```

Example 18 (unknown):
```unknown
# extract the complete data.frame
dea_df <- 
  getDeaResultsDf(
    object = object_t269, 
    across = "histology"
  )

nrow(dea_df)
```

Example 19 (r):
```r
# extract the complete data.frame
dea_df <- 
  getDeaResultsDf(
    object = object_t269, 
    across = "histology"
  )

nrow(dea_df)
```

Example 20 (r):
```r
# extract the complete data.frame
dea_df <- 
  getDeaResultsDf(
    object = object_t269, 
    across = "histology"
  )

nrow(dea_df)
```

Example 21 (unknown):
```unknown
## [1] 22298
```

Example 22 (unknown):
```unknown
## [1] 22298
```

Example 23 (unknown):
```unknown
head(dea_df)
```

Example 24 (r):
```r
head(dea_df)
```

Example 25 (r):
```r
head(dea_df)
```

Example 26 (unknown):
```unknown
## # A tibble: 6 × 7
##      p_val avg_log2FC pct.1 pct.2 p_val_adj histology gene     
##      <dbl>      <dbl> <dbl> <dbl>     <dbl> <fct>     <chr>    
## 1 3.26e-17       7.54 0.037     0  4.89e-13 tumor     SAA2     
## 2 7.28e-23       7.07 0.05      0  1.09e-18 tumor     NODAL    
## 3 1.55e-19       6.85 0.042     0  2.33e-15 tumor     MPZL2    
## 4 7.17e-19       6.69 0.041     0  1.08e-14 tumor     LINC02308
## 5 7.09e-18       6.61 0.038     0  1.06e-13 tumor     CD48     
## 6 3.26e-17       6.56 0.037     0  4.89e-13 tumor     HOXA-AS2
```

Example 27 (unknown):
```unknown
## # A tibble: 6 × 7
##      p_val avg_log2FC pct.1 pct.2 p_val_adj histology gene     
##      <dbl>      <dbl> <dbl> <dbl>     <dbl> <fct>     <chr>    
## 1 3.26e-17       7.54 0.037     0  4.89e-13 tumor     SAA2     
## 2 7.28e-23       7.07 0.05      0  1.09e-18 tumor     NODAL    
## 3 1.55e-19       6.85 0.042     0  2.33e-15 tumor     MPZL2    
## 4 7.17e-19       6.69 0.041     0  1.08e-14 tumor     LINC02308
## 5 7.09e-18       6.61 0.038     0  1.06e-13 tumor     CD48     
## 6 3.26e-17       6.56 0.037     0  4.89e-13 tumor     HOXA-AS2
```

Example 28 (unknown):
```unknown
across_subset
```

Example 29 (unknown):
```unknown
n_highest_lfc
```

Example 30 (unknown):
```unknown
max_adj_pval
```

Example 31 (unknown):
```unknown
n_lowest_pval
```

Example 32 (unknown):
```unknown
# e.g. top 10 genes for histology area 'tumor' 
getDeaResultsDf(
  object = object_t269, 
  across = "histology",
  across_subset = "transition", # the group name(s) of interest,
  n_highest_lfc = 10, # top ten genes
  max_adj_pval = 0.01 # pval must be lower or equal than 0.01
)
```

Example 33 (r):
```r
# e.g. top 10 genes for histology area 'tumor' 
getDeaResultsDf(
  object = object_t269, 
  across = "histology",
  across_subset = "transition", # the group name(s) of interest,
  n_highest_lfc = 10, # top ten genes
  max_adj_pval = 0.01 # pval must be lower or equal than 0.01
)
```

Example 34 (r):
```r
# e.g. top 10 genes for histology area 'tumor' 
getDeaResultsDf(
  object = object_t269, 
  across = "histology",
  across_subset = "transition", # the group name(s) of interest,
  n_highest_lfc = 10, # top ten genes
  max_adj_pval = 0.01 # pval must be lower or equal than 0.01
)
```

Example 35 (unknown):
```unknown
## # A tibble: 10 × 7
##        p_val avg_log2FC pct.1 pct.2 p_val_adj histology  gene     
##        <dbl>      <dbl> <dbl> <dbl>     <dbl> <fct>      <chr>    
##  1 8.53e-  8       7.98 0.01  0     1.28e-  3 transition CPEB1-AS1
##  2 1.21e- 11       4.59 0.042 0.006 1.82e-  7 transition SGK2     
##  3 8.16e- 30       4.40 0.111 0.016 1.22e- 25 transition GPIHBP1  
##  4 2.18e- 20       4.34 0.075 0.011 3.28e- 16 transition FAM95C   
##  5 1.00e- 10       4.07 0.04  0.006 1.50e-  6 transition HOXD1    
##  6 6.57e- 72       4.03 0.303 0.057 9.86e- 68 transition GJB1     
##  7 6.05e- 12       3.90 0.054 0.011 9.08e-  8 transition SMIM6    
##  8 1.65e-  8       3.70 0.061 0.018 2.48e-  4 transition PIEZO2   
##  9 4.50e- 15       3.69 0.088 0.022 6.75e- 11 transition LRP2     
## 10 2.39e-168       3.68 0.72  0.2   3.58e-164 transition MAG
```

Example 36 (unknown):
```unknown
## # A tibble: 10 × 7
##        p_val avg_log2FC pct.1 pct.2 p_val_adj histology  gene     
##        <dbl>      <dbl> <dbl> <dbl>     <dbl> <fct>      <chr>    
##  1 8.53e-  8       7.98 0.01  0     1.28e-  3 transition CPEB1-AS1
##  2 1.21e- 11       4.59 0.042 0.006 1.82e-  7 transition SGK2     
##  3 8.16e- 30       4.40 0.111 0.016 1.22e- 25 transition GPIHBP1  
##  4 2.18e- 20       4.34 0.075 0.011 3.28e- 16 transition FAM95C   
##  5 1.00e- 10       4.07 0.04  0.006 1.50e-  6 transition HOXD1    
##  6 6.57e- 72       4.03 0.303 0.057 9.86e- 68 transition GJB1     
##  7 6.05e- 12       3.90 0.054 0.011 9.08e-  8 transition SMIM6    
##  8 1.65e-  8       3.70 0.061 0.018 2.48e-  4 transition PIEZO2   
##  9 4.50e- 15       3.69 0.088 0.022 6.75e- 11 transition LRP2     
## 10 2.39e-168       3.68 0.72  0.2   3.58e-164 transition MAG
```

Example 37 (unknown):
```unknown
plotDeaHeatmap()
```

Example 38 (unknown):
```unknown
getDeaResultsDf()
```

Example 39 (unknown):
```unknown
hm <- 
  plotDeaHeatmap(
    object = object_t269, 
    across = "histology",
    clrp = "npg",
    n_highest_lfc = 10, # subset genes
    n_bcs = 100
  )

hm
```

Example 40 (r):
```r
hm <- 
  plotDeaHeatmap(
    object = object_t269, 
    across = "histology",
    clrp = "npg",
    n_highest_lfc = 10, # subset genes
    n_bcs = 100
  )

hm
```

Example 41 (r):
```r
hm <- 
  plotDeaHeatmap(
    object = object_t269, 
    across = "histology",
    clrp = "npg",
    n_highest_lfc = 10, # subset genes
    n_bcs = 100
  )

hm
```

Example 42 (unknown):
```unknown
plotDeaDotPlot()
```

Example 43 (unknown):
```unknown
plotDeaDotPlot(
  object = object_t269, 
  across = "histology",
  across_subset = c("tumor", "infiltrated"), # specify single groups if desired
  n_highest_lfc = 5,
  by_group = TRUE, 
  scales = "free_y", 
  nrow = 1
)
```

Example 44 (r):
```r
plotDeaDotPlot(
  object = object_t269, 
  across = "histology",
  across_subset = c("tumor", "infiltrated"), # specify single groups if desired
  n_highest_lfc = 5,
  by_group = TRUE, 
  scales = "free_y", 
  nrow = 1
)
```

Example 45 (r):
```r
plotDeaDotPlot(
  object = object_t269, 
  across = "histology",
  across_subset = c("tumor", "infiltrated"), # specify single groups if desired
  n_highest_lfc = 5,
  by_group = TRUE, 
  scales = "free_y", 
  nrow = 1
)
```

Example 46 (unknown):
```unknown
plotDeaDotPlot(
  object = object_t269, 
  across = "histology",
  color_by = "histology",
  pt_clrp = "npg",
  size_by = "avg_log2FC",
  n_highest_lfc = 5, 
  by_group = FALSE
)
```

Example 47 (r):
```r
plotDeaDotPlot(
  object = object_t269, 
  across = "histology",
  color_by = "histology",
  pt_clrp = "npg",
  size_by = "avg_log2FC",
  n_highest_lfc = 5, 
  by_group = FALSE
)
```

Example 48 (r):
```r
plotDeaDotPlot(
  object = object_t269, 
  across = "histology",
  color_by = "histology",
  pt_clrp = "npg",
  size_by = "avg_log2FC",
  n_highest_lfc = 5, 
  by_group = FALSE
)
```

Example 49 (unknown):
```unknown
getDeaGenes()
```

Example 50 (unknown):
```unknown
getDeaResultsDf()
```

Example 51 (unknown):
```unknown
genes_of_interest <-
  getDeaGenes(
    object = object_t269,
    across = "histology", # the grouping variable
    method_de = "wilcox", # the method with which the results were computed
    n_highest_lfc = 10, 
    max_adj_pval = 0.001
  )

head(genes_of_interest) # first six
```

Example 52 (r):
```r
genes_of_interest <-
  getDeaGenes(
    object = object_t269,
    across = "histology", # the grouping variable
    method_de = "wilcox", # the method with which the results were computed
    n_highest_lfc = 10, 
    max_adj_pval = 0.001
  )

head(genes_of_interest) # first six
```

Example 53 (r):
```r
genes_of_interest <-
  getDeaGenes(
    object = object_t269,
    across = "histology", # the grouping variable
    method_de = "wilcox", # the method with which the results were computed
    n_highest_lfc = 10, 
    max_adj_pval = 0.001
  )

head(genes_of_interest) # first six
```

Example 54 (unknown):
```unknown
##       tumor       tumor       tumor       tumor       tumor       tumor 
##      "SAA2"     "NODAL"     "MPZL2" "LINC02308"      "CD48"  "HOXA-AS2"
```

Example 55 (unknown):
```unknown
##       tumor       tumor       tumor       tumor       tumor       tumor 
##      "SAA2"     "NODAL"     "MPZL2" "LINC02308"      "CD48"  "HOXA-AS2"
```

Example 56 (unknown):
```unknown
tail(genes_of_interest) # last six
```

Example 57 (r):
```r
tail(genes_of_interest) # last six
```

Example 58 (r):
```r
tail(genes_of_interest) # last six
```

Example 59 (unknown):
```unknown
## infiltrated infiltrated infiltrated infiltrated infiltrated infiltrated 
##     "HTR5A"     "CRHR2"    "CACNG2"    "TRIM54"     "ACTC1"    "KRT222"
```

Example 60 (unknown):
```unknown
## infiltrated infiltrated infiltrated infiltrated infiltrated infiltrated 
##     "HTR5A"     "CRHR2"    "CACNG2"    "TRIM54"     "ACTC1"    "KRT222"
```

Example 61 (unknown):
```unknown
getDeaGenes()
```

Example 62 (unknown):
```unknown
top_5_markers_269 <- 
  getDeaGenes(
    object = object_t269,
    across = "histology",
    n_lowest_pval = 5, 
    min_lfc = 0.1 # set min_lfc! else downregulated genes are included
    ) 

top_5_markers_269
```

Example 63 (r):
```r
top_5_markers_269 <- 
  getDeaGenes(
    object = object_t269,
    across = "histology",
    n_lowest_pval = 5, 
    min_lfc = 0.1 # set min_lfc! else downregulated genes are included
    ) 

top_5_markers_269
```

Example 64 (r):
```r
top_5_markers_269 <- 
  getDeaGenes(
    object = object_t269,
    across = "histology",
    n_lowest_pval = 5, 
    min_lfc = 0.1 # set min_lfc! else downregulated genes are included
    ) 

top_5_markers_269
```

Example 65 (unknown):
```unknown
##       tumor       tumor       tumor       tumor       tumor  transition 
##    "IGFBP2" "LINC01445"     "SOCS2"       "TNC"     "MATN2"       "MAG" 
##  transition  transition  transition  transition infiltrated infiltrated 
##      "MOBP"        "TF"      "PLP1"       "MBP"       "CCK"     "VSNL1" 
## infiltrated infiltrated infiltrated 
##      "NRGN"     "OLFM1"   "SLC17A7"
```

Example 66 (unknown):
```unknown
##       tumor       tumor       tumor       tumor       tumor  transition 
##    "IGFBP2" "LINC01445"     "SOCS2"       "TNC"     "MATN2"       "MAG" 
##  transition  transition  transition  transition infiltrated infiltrated 
##      "MOBP"        "TF"      "PLP1"       "MBP"       "CCK"     "VSNL1" 
## infiltrated infiltrated infiltrated 
##      "NRGN"     "OLFM1"   "SLC17A7"
```

Example 67 (unknown):
```unknown
# plot results for t269
plotBoxplot(
  object = object_t269,
  variables = top_5_markers_269,
  across = "histology", 
  clrp = "npg",
  nrow = 3 
  ) + 
  theme(axis.text.x = element_blank(), axis.ticks.x = element_blank()) +
  legendTop()
```

Example 68 (r):
```r
# plot results for t269
plotBoxplot(
  object = object_t269,
  variables = top_5_markers_269,
  across = "histology", 
  clrp = "npg",
  nrow = 3 
  ) + 
  theme(axis.text.x = element_blank(), axis.ticks.x = element_blank()) +
  legendTop()
```

Example 69 (r):
```r
# plot results for t269
plotBoxplot(
  object = object_t269,
  variables = top_5_markers_269,
  across = "histology", 
  clrp = "npg",
  nrow = 3 
  ) + 
  theme(axis.text.x = element_blank(), axis.ticks.x = element_blank()) +
  legendTop()
```

Example 70 (unknown):
```unknown
getDeaGenes()
```

Example 71 (unknown):
```unknown
plotSurfaceComparison()
```

Example 72 (unknown):
```unknown
# top 9 markers for transition area
transition_markers <- 
  getDeaGenes(object_t269, across = "histology", across_subset = "transition", n_lowest_pval = 9)

plotSurfaceComparison(
  object = object_t269, 
  color_by = transition_markers,
  pt_clrsp = color_vector("npg")[2], # plot cluster color against white
  outline = TRUE,
  nrow = 3
  ) + 
  legendNone()
```

Example 73 (r):
```r
# top 9 markers for transition area
transition_markers <- 
  getDeaGenes(object_t269, across = "histology", across_subset = "transition", n_lowest_pval = 9)

plotSurfaceComparison(
  object = object_t269, 
  color_by = transition_markers,
  pt_clrsp = color_vector("npg")[2], # plot cluster color against white
  outline = TRUE,
  nrow = 3
  ) + 
  legendNone()
```

Example 74 (r):
```r
# top 9 markers for transition area
transition_markers <- 
  getDeaGenes(object_t269, across = "histology", across_subset = "transition", n_lowest_pval = 9)

plotSurfaceComparison(
  object = object_t269, 
  color_by = transition_markers,
  pt_clrsp = color_vector("npg")[2], # plot cluster color against white
  outline = TRUE,
  nrow = 3
  ) + 
  legendNone()
```

---

## Gene Set Enrichment Analysis • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/gsea.html

**Contents:**
- Gene Set Enrichment Analysis
- 1. Introduction
- 2. Running Gene Set Enrichment Analysis (GSEA)
- 3. Extracting results
- 4. Plotting results

Make sure to be familiar with the tutorials about Differential Expression Analysis and Molecular Variables. For a deeper into the results of the DEA one can look for gene sets that are enriched in the proposed clustering or created based on histology. SPATA2 implements the hypeR package which uses hypergeometric testing for enriched gene sets.

The function runGSEA() conducts the computation. It requires the results from runDEA() which conducts the differential expressiona nalysis. By default, the function uses all gene sets that are saved in the SPATA2 object. If there are gene sets that you don’t want to test against you can provide a subsetted list of gene sets. The default example object object_t269 has been created with initiateSpataObjectVisium() and contains a variety of gene sets of multiple classes (Hallmark, Biocarta, etc.) marked with a corresponding prefix like HM or BC.

For the sake of clarity, this example only uses Biocarta (BC) and Hallmark (HM) gene sets.

Use argument signatures if you want to run GSEA only on a subset of gene sets. Keep it empty if you want to test against all gene sets stored in the SPATA2 object_t269.

The results can be manually extracted via the following functions. getGseaResults() extracts a list of hypeR object_t269s - on for each group. getGseaResultsDf() extracts a data.frame that results from merging the data of all hypeR object_t269s together. The group belonging of each gene set is saved in the variable/column that is named according to the grouping variable - here histology.

Gene set enrichment results can be visualized via dot plots. This can be either done by group with by_group = TRUE or merged for all groups. Figure 2 visualizes the enrichment for cluster 0 and 5 highlighting the hypoxia associated activity in this area.

Using by_group = FALSE, the results are merged to one plot.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject("UKF269T", process = TRUE, meta = TRUE)

# plot histology 
plotSurface(object_t269, color_by = "histology", pt_clrp = "npg")

# plot bayes space cluster
plotSurface(object_t269, color_by = "bayes_space", pt_clrp = "uc")
```

Example 2 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject("UKF269T", process = TRUE, meta = TRUE)

# plot histology 
plotSurface(object_t269, color_by = "histology", pt_clrp = "npg")

# plot bayes space cluster
plotSurface(object_t269, color_by = "bayes_space", pt_clrp = "uc")
```

Example 3 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject("UKF269T", process = TRUE, meta = TRUE)

# plot histology 
plotSurface(object_t269, color_by = "histology", pt_clrp = "npg")

# plot bayes space cluster
plotSurface(object_t269, color_by = "bayes_space", pt_clrp = "uc")
```

Example 4 (unknown):
```unknown
object_t269
```

Example 5 (unknown):
```unknown
initiateSpataObjectVisium()
```

Example 6 (unknown):
```unknown
gs_list <- getGeneSetList(object_t269) 

head(gs_list)
```

Example 7 (r):
```r
gs_list <- getGeneSetList(object_t269) 

head(gs_list)
```

Example 8 (r):
```r
gs_list <- getGeneSetList(object_t269) 

head(gs_list)
```

Example 9 (unknown):
```unknown
## $BC_41BB_PATHWAY
##  [1] "IFNG"    "TNFSF9"  "IL4"     "NFKBIA"  "TNFRSF9" "IL2"     "MAP4K5" 
##  [8] "MAPK8"   "MAP3K5"  "CHUK"    "MAPK14"  "RELA"    "TRAF2"   "ATF2"   
## [15] "IKBKB"   "NFKB1"   "MAP3K1"  "JUN"    
## 
## $BC_ACE2_PATHWAY
##  [1] "REN"    "COL4A1" "AGT"    "CMA1"   "COL4A6" "ACE2"   "ACE"    "COL4A5"
##  [9] "AGTR2"  "AGTR1"  "COL4A2" "COL4A3" "COL4A4"
## 
## $BC_ACETAMINOPHEN_PATHWAY
## [1] "CYP1A2" "CYP2E1" "PTGS2"  "PTGS1"  "NR1I3" 
## 
## $BC_ACH_PATHWAY
##  [1] "FASLG"  "PIK3CG" "RAPSN"  "PIK3R1" "FOXO3"  "YWHAH"  "CHRNG"  "CHRNB1"
##  [9] "BAD"    "PTK2B"  "TERT"   "MUSK"   "AKT1"   "PIK3CA"
## 
## $BC_ACTINY_PATHWAY
##  [1] "ACTA1"  "WASF1"  "PSMA7"  "NTRK1"  "RAC1"   "WASF2"  "ABI2"   "NCK1"  
##  [9] "PIR"    "NCKAP1" "WASF3"  "WASL"  
## 
## $BC_AGPCR_PATHWAY
##  [1] "GRK4"    "GNAS"    "PRKACG"  "PRKAR1A" "PRKAR2B" "PRKCB"   "PRKACB" 
##  [8] "ARRB1"   "PRKAR1B" "PRKCA"   "PRKAR2A"
```

Example 10 (unknown):
```unknown
## $BC_41BB_PATHWAY
##  [1] "IFNG"    "TNFSF9"  "IL4"     "NFKBIA"  "TNFRSF9" "IL2"     "MAP4K5" 
##  [8] "MAPK8"   "MAP3K5"  "CHUK"    "MAPK14"  "RELA"    "TRAF2"   "ATF2"   
## [15] "IKBKB"   "NFKB1"   "MAP3K1"  "JUN"    
## 
## $BC_ACE2_PATHWAY
##  [1] "REN"    "COL4A1" "AGT"    "CMA1"   "COL4A6" "ACE2"   "ACE"    "COL4A5"
##  [9] "AGTR2"  "AGTR1"  "COL4A2" "COL4A3" "COL4A4"
## 
## $BC_ACETAMINOPHEN_PATHWAY
## [1] "CYP1A2" "CYP2E1" "PTGS2"  "PTGS1"  "NR1I3" 
## 
## $BC_ACH_PATHWAY
##  [1] "FASLG"  "PIK3CG" "RAPSN"  "PIK3R1" "FOXO3"  "YWHAH"  "CHRNG"  "CHRNB1"
##  [9] "BAD"    "PTK2B"  "TERT"   "MUSK"   "AKT1"   "PIK3CA"
## 
## $BC_ACTINY_PATHWAY
##  [1] "ACTA1"  "WASF1"  "PSMA7"  "NTRK1"  "RAC1"   "WASF2"  "ABI2"   "NCK1"  
##  [9] "PIR"    "NCKAP1" "WASF3"  "WASL"  
## 
## $BC_AGPCR_PATHWAY
##  [1] "GRK4"    "GNAS"    "PRKACG"  "PRKAR1A" "PRKAR2B" "PRKCB"   "PRKACB" 
##  [8] "ARRB1"   "PRKAR1B" "PRKCA"   "PRKAR2A"
```

Example 11 (unknown):
```unknown
length(gs_list)
```

Example 12 (r):
```r
length(gs_list)
```

Example 13 (r):
```r
length(gs_list)
```

Example 14 (unknown):
```unknown
## [1] 11654
```

Example 15 (unknown):
```unknown
## [1] 11654
```

Example 16 (python):
```python
# subset gene sets that start with HM or BC
gs_list_sub <- getGeneSetList(object_t269, class = c("BC", "HM"))

length(gs_list_sub)
```

Example 17 (r):
```r
# subset gene sets that start with HM or BC
gs_list_sub <- getGeneSetList(object_t269, class = c("BC", "HM"))

length(gs_list_sub)
```

Example 18 (r):
```r
# subset gene sets that start with HM or BC
gs_list_sub <- getGeneSetList(object_t269, class = c("BC", "HM"))

length(gs_list_sub)
```

Example 19 (unknown):
```unknown
set.seed(1)
sample(gs_list_sub, size = 3)
```

Example 20 (r):
```r
set.seed(1)
sample(gs_list_sub, size = 3)
```

Example 21 (r):
```r
set.seed(1)
sample(gs_list_sub, size = 3)
```

Example 22 (unknown):
```unknown
## $HM_NOTCH_SIGNALING
##  [1] "JAG1"    "NOTCH3"  "NOTCH2"  "APH1A"   "HES1"    "CCND1"   "FZD1"   
##  [8] "PSEN2"   "FZD7"    "DTX1"    "DLL1"    "FZD5"    "MAML2"   "NOTCH1" 
## [15] "PSENEN"  "WNT5A"   "CUL1"    "WNT2"    "DTX4"    "SAP30"   "PPARD"  
## [22] "KAT2A"   "HEYL"    "SKP1"    "RBX1"    "TCF7L2"  "ARRB1"   "LFNG"   
## [29] "PRKCA"   "DTX2"    "ST3GAL6" "FBXW11" 
## 
## $BC_MEF2D_PATHWAY
##  [1] "HDAC2"  "HDAC1"  "CALM1"  "MEF2D"  "CAPN2"  "NFATC2" "PPP3CA" "PRKCB" 
##  [9] "CALM2"  "PPP3CB" "CAPNS1" "CALM3"  "CABIN1" "EP300"  "PRKCA"  "NFATC1"
## [17] "CAPNS2" "PPP3CC"
## 
## $BC_HSWI_SNF_PATHWAY
##  [1] "SMARCD1" "NF1"     "NR3C1"   "SMARCC2" "SMARCA4" "ARID1A"  "SMARCC1"
##  [8] "ACTB"    "SMARCB1" "TBP"     "GTF2A1"  "SMARCE1"
```

Example 23 (unknown):
```unknown
## $HM_NOTCH_SIGNALING
##  [1] "JAG1"    "NOTCH3"  "NOTCH2"  "APH1A"   "HES1"    "CCND1"   "FZD1"   
##  [8] "PSEN2"   "FZD7"    "DTX1"    "DLL1"    "FZD5"    "MAML2"   "NOTCH1" 
## [15] "PSENEN"  "WNT5A"   "CUL1"    "WNT2"    "DTX4"    "SAP30"   "PPARD"  
## [22] "KAT2A"   "HEYL"    "SKP1"    "RBX1"    "TCF7L2"  "ARRB1"   "LFNG"   
## [29] "PRKCA"   "DTX2"    "ST3GAL6" "FBXW11" 
## 
## $BC_MEF2D_PATHWAY
##  [1] "HDAC2"  "HDAC1"  "CALM1"  "MEF2D"  "CAPN2"  "NFATC2" "PPP3CA" "PRKCB" 
##  [9] "CALM2"  "PPP3CB" "CAPNS1" "CALM3"  "CABIN1" "EP300"  "PRKCA"  "NFATC1"
## [17] "CAPNS2" "PPP3CC"
## 
## $BC_HSWI_SNF_PATHWAY
##  [1] "SMARCD1" "NF1"     "NR3C1"   "SMARCC2" "SMARCA4" "ARID1A"  "SMARCC1"
##  [8] "ACTB"    "SMARCB1" "TBP"     "GTF2A1"  "SMARCE1"
```

Example 24 (unknown):
```unknown
object_t269 <- 
  runGSEA(
    object = object_t269,
    across = "histology", 
    background = 21563, 
    signatures = gs_list_sub
    )
```

Example 25 (r):
```r
object_t269 <- 
  runGSEA(
    object = object_t269,
    across = "histology", 
    background = 21563, 
    signatures = gs_list_sub
    )
```

Example 26 (r):
```r
object_t269 <- 
  runGSEA(
    object = object_t269,
    across = "histology", 
    background = 21563, 
    signatures = gs_list_sub
    )
```

Example 27 (unknown):
```unknown
getGseaResults()
```

Example 28 (unknown):
```unknown
getGseaResultsDf()
```

Example 29 (unknown):
```unknown
getGseaDf(
  object = object_t269, 
  across = "histology",
  method_de = "wilcox", 
  n_gsets = 3 # extract top 20 most significant gene sets
)
```

Example 30 (r):
```r
getGseaDf(
  object = object_t269, 
  across = "histology",
  method_de = "wilcox", 
  n_gsets = 3 # extract top 20 most significant gene sets
)
```

Example 31 (r):
```r
getGseaDf(
  object = object_t269, 
  across = "histology",
  method_de = "wilcox", 
  n_gsets = 3 # extract top 20 most significant gene sets
)
```

Example 32 (unknown):
```unknown
## # A tibble: 9 × 10
## # Groups:   histology [3]
##   histology   label     pval      fdr signature geneset overlap background hits 
##   <fct>       <fct>    <dbl>    <dbl>     <int>   <int>   <int>      <dbl> <chr>
## 1 tumor       HM_E… 8.60e-43 1   e-38      5082     200     143      20000 AURK…
## 2 tumor       HM_I… 3.60e-35 2.10e-31      5082     196     132      20000 STAT…
## 3 tumor       HM_G… 1.3 e-30 5.20e-27      5082     196     126      20000 AURK…
## 4 transition  MF.G… 2.40e- 9 2.70e- 5      1192     200      36      20000 CHD1…
## 5 transition  BP.G… 6   e- 9 2.8 e- 5      1192     856      94      20000 TANK…
## 6 transition  HM_E… 8.40e- 9 2.8 e- 5      1192     200      35      20000 DNMT…
## 7 infiltrated CC.G… 3.80e-54 4.50e-50      1950    1332     315      20000 CDH8…
## 8 infiltrated BP.G… 1.90e-42 1.10e-38      1950     733     198      20000 CDH8…
## 9 infiltrated CC.G… 1.4 e-32 5.40e-29      1950    1317     266      20000 HDAC…
## # ℹ 1 more variable: overlap_perc <dbl>
```

Example 33 (unknown):
```unknown
## # A tibble: 9 × 10
## # Groups:   histology [3]
##   histology   label     pval      fdr signature geneset overlap background hits 
##   <fct>       <fct>    <dbl>    <dbl>     <int>   <int>   <int>      <dbl> <chr>
## 1 tumor       HM_E… 8.60e-43 1   e-38      5082     200     143      20000 AURK…
## 2 tumor       HM_I… 3.60e-35 2.10e-31      5082     196     132      20000 STAT…
## 3 tumor       HM_G… 1.3 e-30 5.20e-27      5082     196     126      20000 AURK…
## 4 transition  MF.G… 2.40e- 9 2.70e- 5      1192     200      36      20000 CHD1…
## 5 transition  BP.G… 6   e- 9 2.8 e- 5      1192     856      94      20000 TANK…
## 6 transition  HM_E… 8.40e- 9 2.8 e- 5      1192     200      35      20000 DNMT…
## 7 infiltrated CC.G… 3.80e-54 4.50e-50      1950    1332     315      20000 CDH8…
## 8 infiltrated BP.G… 1.90e-42 1.10e-38      1950     733     198      20000 CDH8…
## 9 infiltrated CC.G… 1.4 e-32 5.40e-29      1950    1317     266      20000 HDAC…
## # ℹ 1 more variable: overlap_perc <dbl>
```

Example 34 (unknown):
```unknown
by_group = TRUE
```

Example 35 (unknown):
```unknown
plotGseaDotPlot(
  object = object_t269,
  across = "histology",
  across_subset = c("tumor", "infiltrated"),
  n_gsets = 10,
  by_group = TRUE, 
  transform_with = list(fdr = log10),
  nrow = 2
)
```

Example 36 (r):
```r
plotGseaDotPlot(
  object = object_t269,
  across = "histology",
  across_subset = c("tumor", "infiltrated"),
  n_gsets = 10,
  by_group = TRUE, 
  transform_with = list(fdr = log10),
  nrow = 2
)
```

Example 37 (r):
```r
plotGseaDotPlot(
  object = object_t269,
  across = "histology",
  across_subset = c("tumor", "infiltrated"),
  n_gsets = 10,
  by_group = TRUE, 
  transform_with = list(fdr = log10),
  nrow = 2
)
```

Example 38 (unknown):
```unknown
by_group = FALSE
```

Example 39 (unknown):
```unknown
plotGseaDotPlot(
  object = object_t269,
  across = "histology",
  color_by = "histology",
  n_gsets = 7,
  pt_alpha = 0.8,
  transform_with = list(fdr = log10),
  by_group = FALSE # merge in one plot
)
```

Example 40 (r):
```r
plotGseaDotPlot(
  object = object_t269,
  across = "histology",
  color_by = "histology",
  n_gsets = 7,
  pt_alpha = 0.8,
  transform_with = list(fdr = log10),
  by_group = FALSE # merge in one plot
)
```

Example 41 (r):
```r
plotGseaDotPlot(
  object = object_t269,
  across = "histology",
  color_by = "histology",
  n_gsets = 7,
  pt_alpha = 0.8,
  transform_with = list(fdr = log10),
  by_group = FALSE # merge in one plot
)
```

---

## Package Compatibility • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/package-compatibility.html

**Contents:**
- Package Compatibility
- 1. Introduction
- 2. Seurat
- 2.1 The sample name
- 2.2 The spatial method
- 2.3 Assay name and assay modality
- 2.4 Image name
- 2.5 Convert
- 3. AnnData

This tutorial demonstrates how to convert Seurat or AnnData/h5ad object to SPATA2. SPATA2 provides the convenient function asSPATA2() to load objects from the mentioned packages.

First, an exemplary 10X Visium dataset from the mouse brain is loaded using SeuratData. We are following the Seurat tutorial in the following.

For proper conversion information about certain aspects are required.

The sample_name argument uniquely identifies the object and dataset within a group of multiple SPATA2 objects.

The platform argument specifies the platform used, which is integral to several SPATA2 functions as it stores details about the underlying spatial method of the data. For a comprehensive understanding of what constitutes a platform or spatial method in SPATA2, refer to the documentation with ?spatial_methods. Although the default setting is platform = 'Undefined', it is recommended to specify this argument with a valid input. This specification is necessary because the platform used cannot always be accurately inferred from a Seurat object alone.

The assay_name argument indicates which assay from the Seurat object should be used. In many cases, only one assay is present, making the default setting of assay_name = NULL sufficient. However, note that Seurat and SPATA2 handle assays slightly differently. For example, using the SCTransform() function in Seurat creates a new assay within the Seurat object. Despite these differences, both contain gene expression data.

In SPATA2, assays are strictly sorted by molecular modality and thus, only one assay of molecular modality gene can exist. In this scenario, one has to choose the assay to use for conversion. Related matrices can always be added afterwards via addProcessedMatrix(). Once you picked the assay of interest, define the molecular modality. Optionally, you use either of ‘gene’, ‘metabolite’ or ‘protein’. Read more on how SPATA2 deals with molecular variables here.

Seurat objects contain spatial data in slot @images, which is a list that can contain multiple slots. Similarly to assays, if this list contains more than one SpatialImage objects, the one to use must be specified. Furthermore, for appropriate scaling to image resolutions the scale factor to use might need to be specified. This is usually the case for Visium experiments.

Eventually we can convert the object with asSPATA2(). Note, that we specify assay_name since the Seurat object contains two assays. However, we must not specify img_name since only one image (anterior1 is present).

For demonstrating Scanpy/Squidpy compatibility, we provide a preprocessed 10X Visium dataset from the mouse brain. It was exported as h5ad file from Python using AnnData.write_h5ad().

h5ad files can be loaded into R by using the read_h5ad() function from the anndata R package.

The object is converted to SPATA2 using asSPATA2().

If no AnnData layers are named, adata.X will be imported as normalized matrix. Custom AnnData layers can be added as either count matrix (count_mtr_name), normalized matrix (normalized_mtr_name), or scaled matrix (normalized_mtr_name) in the SPATA2 object, for instance as asSPATA2(adata, count_mtr_name = "count_matrix"). That’s it - the SPATA2 object can be used for any downstream analyses, such as spatial annotation or spatial trajectory screening.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
package-compatibility.Rmd
```

Example 2 (unknown):
```unknown
# load packages for this tutorial 
library(Seurat)
library(SeuratData)
library(tidyverse)
library(SPATA2)
library(SPATAData)

# create an example Seurat object
# install and load data with SeuratData
InstallData("stxBrain")
brain <- LoadData("stxBrain", type = "anterior1")

# process
brain <- NormalizeData(brain, assay = "Spatial")
brain <- SCTransform(brain, assay = "Spatial")
brain <- RunPCA(brain, assay = "SCT", verbose = FALSE)
brain <- RunUMAP(brain, reduction = "pca", dims = 1:30)

brain <- FindNeighbors(brain, reduction = "pca", dims = 1:30)
brain <- FindClusters(brain, verbose = FALSE)

# left plot
SpatialPlot(brain, group.by = "seurat_clusters")

# right plot
DimPlot(brain, group.by = "seurat_clusters")
```

Example 3 (r):
```r
# load packages for this tutorial 
library(Seurat)
library(SeuratData)
library(tidyverse)
library(SPATA2)
library(SPATAData)

# create an example Seurat object
# install and load data with SeuratData
InstallData("stxBrain")
brain <- LoadData("stxBrain", type = "anterior1")

# process
brain <- NormalizeData(brain, assay = "Spatial")
brain <- SCTransform(brain, assay = "Spatial")
brain <- RunPCA(brain, assay = "SCT", verbose = FALSE)
brain <- RunUMAP(brain, reduction = "pca", dims = 1:30)

brain <- FindNeighbors(brain, reduction = "pca", dims = 1:30)
brain <- FindClusters(brain, verbose = FALSE)

# left plot
SpatialPlot(brain, group.by = "seurat_clusters")

# right plot
DimPlot(brain, group.by = "seurat_clusters")
```

Example 4 (r):
```r
# load packages for this tutorial 
library(Seurat)
library(SeuratData)
library(tidyverse)
library(SPATA2)
library(SPATAData)

# create an example Seurat object
# install and load data with SeuratData
InstallData("stxBrain")
brain <- LoadData("stxBrain", type = "anterior1")

# process
brain <- NormalizeData(brain, assay = "Spatial")
brain <- SCTransform(brain, assay = "Spatial")
brain <- RunPCA(brain, assay = "SCT", verbose = FALSE)
brain <- RunUMAP(brain, reduction = "pca", dims = 1:30)

brain <- FindNeighbors(brain, reduction = "pca", dims = 1:30)
brain <- FindClusters(brain, verbose = FALSE)

# left plot
SpatialPlot(brain, group.by = "seurat_clusters")

# right plot
DimPlot(brain, group.by = "seurat_clusters")
```

Example 5 (unknown):
```unknown
sample_name
```

Example 6 (unknown):
```unknown
?spatial_methods
```

Example 7 (unknown):
```unknown
platform = 'Undefined'
```

Example 8 (unknown):
```unknown
validSpatialMethods()
```

Example 9 (r):
```r
validSpatialMethods()
```

Example 10 (r):
```r
validSpatialMethods()
```

Example 11 (unknown):
```unknown
## [1] "MERFISH"     "SlideSeqV1"  "Undefined"   "VisiumSmall" "VisiumLarge"
## [6] "VisiumHD"    "Xenium"
```

Example 12 (unknown):
```unknown
## [1] "MERFISH"     "SlideSeqV1"  "Undefined"   "VisiumSmall" "VisiumLarge"
## [6] "VisiumHD"    "Xenium"
```

Example 13 (unknown):
```unknown
assay_name = NULL
```

Example 14 (unknown):
```unknown
SCTransform()
```

Example 15 (unknown):
```unknown
names(brain@assays)
```

Example 16 (r):
```r
names(brain@assays)
```

Example 17 (r):
```r
names(brain@assays)
```

Example 18 (unknown):
```unknown
## [1] "Spatial" "SCT"
```

Example 19 (unknown):
```unknown
## [1] "Spatial" "SCT"
```

Example 20 (unknown):
```unknown
addProcessedMatrix()
```

Example 21 (unknown):
```unknown
SpatialImage
```

Example 22 (unknown):
```unknown
# two assays 
names(brain@assays)
```

Example 23 (r):
```r
# two assays 
names(brain@assays)
```

Example 24 (r):
```r
# two assays 
names(brain@assays)
```

Example 25 (unknown):
```unknown
## [1] "Spatial" "SCT"
```

Example 26 (unknown):
```unknown
## [1] "Spatial" "SCT"
```

Example 27 (unknown):
```unknown
# one image
names(brain@images)
```

Example 28 (r):
```r
# one image
names(brain@images)
```

Example 29 (r):
```r
# one image
names(brain@images)
```

Example 30 (unknown):
```unknown
## [1] "anterior1"
```

Example 31 (unknown):
```unknown
## [1] "anterior1"
```

Example 32 (unknown):
```unknown
# use assay Spatial
spata_object1 <-
 asSPATA2(
   object = brain,
   sample_name = "mouse_brain",
   platform = "VisiumSmall",
   img_scale_fct = "lowres",
   assay_name = "Spatial", 
   assay_modality = "gene"
   )

show(spata_object1)
```

Example 33 (r):
```r
# use assay Spatial
spata_object1 <-
 asSPATA2(
   object = brain,
   sample_name = "mouse_brain",
   platform = "VisiumSmall",
   img_scale_fct = "lowres",
   assay_name = "Spatial", 
   assay_modality = "gene"
   )

show(spata_object1)
```

Example 34 (r):
```r
# use assay Spatial
spata_object1 <-
 asSPATA2(
   object = brain,
   sample_name = "mouse_brain",
   platform = "VisiumSmall",
   img_scale_fct = "lowres",
   assay_name = "Spatial", 
   assay_modality = "gene"
   )

show(spata_object1)
```

Example 35 (python):
```python
## An object of class SPATA2
## Sample: mouse_brain 
## Size: 2696 x 31053 (spots x molecules)
## Memory: 445.4 Mb
## Platform: VisiumSmall 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 31053
##  Matrices (2):
##  -counts (active)
##  -data
## Registered images (1):
## - anterior1 (599x600 px, active, loaded)
## Meta variables (10): sample, orig.ident, nCount_Spatial, nFeature_Spatial, slice, region, nCount_SCT, nFeature_SCT, SCT_snn_res.0.8, seurat_clusters
```

Example 36 (python):
```python
## An object of class SPATA2
## Sample: mouse_brain 
## Size: 2696 x 31053 (spots x molecules)
## Memory: 445.4 Mb
## Platform: VisiumSmall 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 31053
##  Matrices (2):
##  -counts (active)
##  -data
## Registered images (1):
## - anterior1 (599x600 px, active, loaded)
## Meta variables (10): sample, orig.ident, nCount_Spatial, nFeature_Spatial, slice, region, nCount_SCT, nFeature_SCT, SCT_snn_res.0.8, seurat_clusters
```

Example 37 (unknown):
```unknown
# use assay SCT
spata_object2 <-
 asSPATA2(
   object = brain,
   sample_name = "mouse_brain",
   platform = "VisiumSmall",
   img_name = "anterior1",
   img_scale_fct = "lowres",
   assay_name = "SCT",
   assay_modality = "gene"
   )

show(spata_object2)
```

Example 38 (r):
```r
# use assay SCT
spata_object2 <-
 asSPATA2(
   object = brain,
   sample_name = "mouse_brain",
   platform = "VisiumSmall",
   img_name = "anterior1",
   img_scale_fct = "lowres",
   assay_name = "SCT",
   assay_modality = "gene"
   )

show(spata_object2)
```

Example 39 (r):
```r
# use assay SCT
spata_object2 <-
 asSPATA2(
   object = brain,
   sample_name = "mouse_brain",
   platform = "VisiumSmall",
   img_name = "anterior1",
   img_scale_fct = "lowres",
   assay_name = "SCT",
   assay_modality = "gene"
   )

show(spata_object2)
```

Example 40 (python):
```python
## An object of class SPATA2
## Sample: mouse_brain 
## Size: 2696 x 17668 (spots x molecules)
## Memory: 523.08 Mb
## Platform: VisiumSmall 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 17668
##  Matrices (3):
##  -counts (active)
##  -data
##  -scale.data
## Registered images (1):
## - anterior1 (599x600 px, active, loaded)
## Meta variables (10): sample, orig.ident, nCount_Spatial, nFeature_Spatial, slice, region, nCount_SCT, nFeature_SCT, SCT_snn_res.0.8, seurat_clusters
```

Example 41 (python):
```python
## An object of class SPATA2
## Sample: mouse_brain 
## Size: 2696 x 17668 (spots x molecules)
## Memory: 523.08 Mb
## Platform: VisiumSmall 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 17668
##  Matrices (3):
##  -counts (active)
##  -data
##  -scale.data
## Registered images (1):
## - anterior1 (599x600 px, active, loaded)
## Meta variables (10): sample, orig.ident, nCount_Spatial, nFeature_Spatial, slice, region, nCount_SCT, nFeature_SCT, SCT_snn_res.0.8, seurat_clusters
```

Example 42 (unknown):
```unknown
# left plot
SpatialPlot(brain, features = "nCount_Spatial")

# right plot
plotSurface(spata_object1, color_by = "nCount_Spatial", pt_size = 1)
```

Example 43 (r):
```r
# left plot
SpatialPlot(brain, features = "nCount_Spatial")

# right plot
plotSurface(spata_object1, color_by = "nCount_Spatial", pt_size = 1)
```

Example 44 (r):
```r
# left plot
SpatialPlot(brain, features = "nCount_Spatial")

# right plot
plotSurface(spata_object1, color_by = "nCount_Spatial", pt_size = 1)
```

Example 45 (unknown):
```unknown
AnnData.write_h5ad()
```

Example 46 (unknown):
```unknown
library(anndata)
library(SPATA2)
library(tidyverse)

# required for anndata R package; path to python (with anndata installed)
reticulate::use_python("/my/path/to/python3")
```

Example 47 (r):
```r
library(anndata)
library(SPATA2)
library(tidyverse)

# required for anndata R package; path to python (with anndata installed)
reticulate::use_python("/my/path/to/python3")
```

Example 48 (r):
```r
library(anndata)
library(SPATA2)
library(tidyverse)

# required for anndata R package; path to python (with anndata installed)
reticulate::use_python("/my/path/to/python3")
```

Example 49 (python):
```python
# adjust to your directry
dir = "/Users/simonf/PhD/TEMP/"

curl::curl_download(
  url = "https://www.dropbox.com/s/pfpqyg1ds1d52f3/stab_wound_injury_anndata.h5ad?raw=1",
  destfile = paste0(dir,"mouse_brain_adata.h5ad")
)
```

Example 50 (r):
```r
# adjust to your directry
dir = "/Users/simonf/PhD/TEMP/"

curl::curl_download(
  url = "https://www.dropbox.com/s/pfpqyg1ds1d52f3/stab_wound_injury_anndata.h5ad?raw=1",
  destfile = paste0(dir,"mouse_brain_adata.h5ad")
)
```

Example 51 (r):
```r
# adjust to your directry
dir = "/Users/simonf/PhD/TEMP/"

curl::curl_download(
  url = "https://www.dropbox.com/s/pfpqyg1ds1d52f3/stab_wound_injury_anndata.h5ad?raw=1",
  destfile = paste0(dir,"mouse_brain_adata.h5ad")
)
```

Example 52 (unknown):
```unknown
read_h5ad()
```

Example 53 (python):
```python
adata_object <- anndata::read_h5ad(filename = paste0(dir,"mouse_brain_adata.h5ad"))
```

Example 54 (r):
```r
adata_object <- anndata::read_h5ad(filename = paste0(dir,"mouse_brain_adata.h5ad"))
```

Example 55 (r):
```r
adata_object <- anndata::read_h5ad(filename = paste0(dir,"mouse_brain_adata.h5ad"))
```

Example 56 (python):
```python
spata_object <- asSPATA2(adata_object, sample_name = "mousebrain", platform = "VisiumSmall", modality = "gene")
```

Example 57 (r):
```r
spata_object <- asSPATA2(adata_object, sample_name = "mousebrain", platform = "VisiumSmall", modality = "gene")
```

Example 58 (r):
```r
spata_object <- asSPATA2(adata_object, sample_name = "mousebrain", platform = "VisiumSmall", modality = "gene")
```

Example 59 (unknown):
```unknown
count_mtr_name
```

Example 60 (unknown):
```unknown
normalized_mtr_name
```

Example 61 (unknown):
```unknown
normalized_mtr_name
```

Example 62 (python):
```python
asSPATA2(adata, count_mtr_name = "count_matrix")
```

---

## Adding Data to SPATA2 objects • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/adding-data.html

**Contents:**
- Adding Data to SPATA2 objects
- 1. Introduction
- 2. Data matrices
- 3. Meta features
- 4. Images

While SPATA2 provides wrappers for multiple algorithms, you can always add data from external sources and packages. Depending on the kind of data you want to add, different functions are required.

Assuming you have a data matrix processed with functions from a different package (e.g. Seurat), you can add them to the SPATA2 object via the function addProcessedMatrix().

Features that are not raw or processed molecular counts, like clustering or certain scores, are stored in the meta data.frame of the SPATA2 object, as obtained by getMetaDf(). SPATA2 intern functions like runBayesSpaceClustering() or runCNV() add the results automatically to this data.frame. The following code chunk creates a data.frame of meta SPATA2 extern created meta features that can be added to the SPATA2 object.

The meta data.frame from the Seurat object contains cluster results as well as summarizing numeric variables like nCount_RNA and nFeature_RNA. These variables can be added to the SPATA2 object and are afterwards accessible with all SPATA2 functions.

Grouping variables such as the seurat_clusters variable can be used for comparative analysis.

To learn how to register additional images in the SPATA2 object please refer to the vignette about image handling in SPATA2.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
adding-data.Rmd
```

Example 2 (unknown):
```unknown
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject("UKF269T")
```

Example 3 (r):
```r
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject("UKF269T")
```

Example 4 (r):
```r
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject("UKF269T")
```

Example 5 (unknown):
```unknown
addProcessedMatrix()
```

Example 6 (python):
```python
library(Seurat)

# create Seurat object from count matrix
count_mtr <- getCountMatrix(object_t269)

seurat_obj <- CreateSeuratObject(count_mtr)
seurat_obj <- NormalizeData(seurat_obj)
seurat_obj <- ScaleData(seurat_obj)

scaled_mtr <- GetAssayData(seurat_obj, layer = "scale.data")

# show a small subset of the scaled mtr 
scaled_mtr[1:5, 1:5]
```

Example 7 (r):
```r
library(Seurat)

# create Seurat object from count matrix
count_mtr <- getCountMatrix(object_t269)

seurat_obj <- CreateSeuratObject(count_mtr)
seurat_obj <- NormalizeData(seurat_obj)
seurat_obj <- ScaleData(seurat_obj)

scaled_mtr <- GetAssayData(seurat_obj, layer = "scale.data")

# show a small subset of the scaled mtr 
scaled_mtr[1:5, 1:5]
```

Example 8 (r):
```r
library(Seurat)

# create Seurat object from count matrix
count_mtr <- getCountMatrix(object_t269)

seurat_obj <- CreateSeuratObject(count_mtr)
seurat_obj <- NormalizeData(seurat_obj)
seurat_obj <- ScaleData(seurat_obj)

scaled_mtr <- GetAssayData(seurat_obj, layer = "scale.data")

# show a small subset of the scaled mtr 
scaled_mtr[1:5, 1:5]
```

Example 9 (unknown):
```unknown
##            AAACAAGTATCTCCCA-1 AAACACCAATAACTGC-1 AAACAGAGCGACTCCT-1
## AL669831.5        -0.13779796        -0.13779796        -0.13779796
## FAM87B            -0.03675644        -0.03675644        -0.03675644
## FAM41C            -0.11923196        -0.11923196        -0.11923196
## AL645608.1        -0.02790417        -0.02790417        -0.02790417
## KLHL17            -0.20169999         4.33113446        -0.20169999
##            AAACATTTCCCGGATT-1 AAACCCGAACGAAATC-1
## AL669831.5        -0.13779796        -0.13779796
## FAM87B            -0.03675644        -0.03675644
## FAM41C            -0.11923196        -0.11923196
## AL645608.1        -0.02790417        -0.02790417
## KLHL17            -0.20169999        -0.20169999
```

Example 10 (unknown):
```unknown
##            AAACAAGTATCTCCCA-1 AAACACCAATAACTGC-1 AAACAGAGCGACTCCT-1
## AL669831.5        -0.13779796        -0.13779796        -0.13779796
## FAM87B            -0.03675644        -0.03675644        -0.03675644
## FAM41C            -0.11923196        -0.11923196        -0.11923196
## AL645608.1        -0.02790417        -0.02790417        -0.02790417
## KLHL17            -0.20169999         4.33113446        -0.20169999
##            AAACATTTCCCGGATT-1 AAACCCGAACGAAATC-1
## AL669831.5        -0.13779796        -0.13779796
## FAM87B            -0.03675644        -0.03675644
## FAM41C            -0.11923196        -0.11923196
## AL645608.1        -0.02790417        -0.02790417
## KLHL17            -0.20169999        -0.20169999
```

Example 11 (unknown):
```unknown
# add the processed matrix to SPATA2 object under the name 'scaled'
object_t269 <- 
  addProcessedMatrix(
    object = object_t269,
    proc_mtr = scaled_mtr,
    mtr_name = "scaled"  
    )

# the matrix is now accessible next to all other matrices
# ('counts' refers to the raw count matrix with which the SPATA2 object has been initated)
getMatrixNames(object_t269)
```

Example 12 (r):
```r
# add the processed matrix to SPATA2 object under the name 'scaled'
object_t269 <- 
  addProcessedMatrix(
    object = object_t269,
    proc_mtr = scaled_mtr,
    mtr_name = "scaled"  
    )

# the matrix is now accessible next to all other matrices
# ('counts' refers to the raw count matrix with which the SPATA2 object has been initated)
getMatrixNames(object_t269)
```

Example 13 (r):
```r
# add the processed matrix to SPATA2 object under the name 'scaled'
object_t269 <- 
  addProcessedMatrix(
    object = object_t269,
    proc_mtr = scaled_mtr,
    mtr_name = "scaled"  
    )

# the matrix is now accessible next to all other matrices
# ('counts' refers to the raw count matrix with which the SPATA2 object has been initated)
getMatrixNames(object_t269)
```

Example 14 (unknown):
```unknown
## [1] "counts" "scaled"
```

Example 15 (unknown):
```unknown
## [1] "counts" "scaled"
```

Example 16 (unknown):
```unknown
# check which matrix is currently active
activeMatrix(object_t269)
```

Example 17 (r):
```r
# check which matrix is currently active
activeMatrix(object_t269)
```

Example 18 (r):
```r
# check which matrix is currently active
activeMatrix(object_t269)
```

Example 19 (unknown):
```unknown
## [1] "counts"
```

Example 20 (unknown):
```unknown
## [1] "counts"
```

Example 21 (unknown):
```unknown
# create a surface plot with EGFR expression using raw counts 
egfr_counts <- 
  plotSurface(object_t269, color_by = "EGFR") + 
  labs(subtitle = "Matrix: raw counts")

# activate the processes matrix to make functions pick it by default
object_t269 <- activateMatrix(object_t269, mtr_name = "scaled")
activeMatrix(object_t269)
```

Example 22 (r):
```r
# create a surface plot with EGFR expression using raw counts 
egfr_counts <- 
  plotSurface(object_t269, color_by = "EGFR") + 
  labs(subtitle = "Matrix: raw counts")

# activate the processes matrix to make functions pick it by default
object_t269 <- activateMatrix(object_t269, mtr_name = "scaled")
activeMatrix(object_t269)
```

Example 23 (r):
```r
# create a surface plot with EGFR expression using raw counts 
egfr_counts <- 
  plotSurface(object_t269, color_by = "EGFR") + 
  labs(subtitle = "Matrix: raw counts")

# activate the processes matrix to make functions pick it by default
object_t269 <- activateMatrix(object_t269, mtr_name = "scaled")
activeMatrix(object_t269)
```

Example 24 (unknown):
```unknown
## [1] "scaled"
```

Example 25 (unknown):
```unknown
## [1] "scaled"
```

Example 26 (unknown):
```unknown
# create a surface plot with EGFR expression using scaled expression
egfr_scaled <- 
  plotSurface(object_t269, color_by = "EGFR") + 
  labs(subtitle = "Matrix: scaled by seurat")

# show plots
egfr_counts
egfr_scaled
```

Example 27 (r):
```r
# create a surface plot with EGFR expression using scaled expression
egfr_scaled <- 
  plotSurface(object_t269, color_by = "EGFR") + 
  labs(subtitle = "Matrix: scaled by seurat")

# show plots
egfr_counts
egfr_scaled
```

Example 28 (r):
```r
# create a surface plot with EGFR expression using scaled expression
egfr_scaled <- 
  plotSurface(object_t269, color_by = "EGFR") + 
  labs(subtitle = "Matrix: scaled by seurat")

# show plots
egfr_counts
egfr_scaled
```

Example 29 (unknown):
```unknown
getMetaDf()
```

Example 30 (unknown):
```unknown
runBayesSpaceClustering()
```

Example 31 (unknown):
```unknown
seurat_obj <- FindVariableFeatures(seurat_obj)
seurat_obj <- RunPCA(seurat_obj)
seurat_obj <- FindNeighbors(seurat_obj)
seurat_obj <- FindClusters(seurat_obj)
```

Example 32 (r):
```r
seurat_obj <- FindVariableFeatures(seurat_obj)
seurat_obj <- RunPCA(seurat_obj)
seurat_obj <- FindNeighbors(seurat_obj)
seurat_obj <- FindClusters(seurat_obj)
```

Example 33 (r):
```r
seurat_obj <- FindVariableFeatures(seurat_obj)
seurat_obj <- RunPCA(seurat_obj)
seurat_obj <- FindNeighbors(seurat_obj)
seurat_obj <- FindClusters(seurat_obj)
```

Example 34 (unknown):
```unknown
## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
## 
## Number of nodes: 3217
## Number of edges: 108933
## 
## Running Louvain algorithm...
## Maximum modularity in 10 random starts: 0.8293
## Number of communities: 11
## Elapsed time: 0 seconds
```

Example 35 (unknown):
```unknown
## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
## 
## Number of nodes: 3217
## Number of edges: 108933
## 
## Running Louvain algorithm...
## Maximum modularity in 10 random starts: 0.8293
## Number of communities: 11
## Elapsed time: 0 seconds
```

Example 36 (unknown):
```unknown
# add rownames as 'barcodes' variable 
seurat_meta_df <- 
  tibble::rownames_to_column(seurat_obj@meta.data, var = "barcodes") %>% 
  tibble::as_tibble()

# show meta df
seurat_meta_df
```

Example 37 (r):
```r
# add rownames as 'barcodes' variable 
seurat_meta_df <- 
  tibble::rownames_to_column(seurat_obj@meta.data, var = "barcodes") %>% 
  tibble::as_tibble()

# show meta df
seurat_meta_df
```

Example 38 (r):
```r
# add rownames as 'barcodes' variable 
seurat_meta_df <- 
  tibble::rownames_to_column(seurat_obj@meta.data, var = "barcodes") %>% 
  tibble::as_tibble()

# show meta df
seurat_meta_df
```

Example 39 (unknown):
```unknown
## # A tibble: 3,217 × 6
##    barcodes   orig.ident nCount_RNA nFeature_RNA RNA_snn_res.0.8 seurat_clusters
##    <chr>      <fct>           <dbl>        <int> <fct>           <fct>          
##  1 AAACAAGTA… SeuratPro…       1614          842 0               0              
##  2 AAACACCAA… SeuratPro…      10498         3211 10              10             
##  3 AAACAGAGC… SeuratPro…       1258          739 1               1              
##  4 AAACATTTC… SeuratPro…       2387         1226 0               0              
##  5 AAACCCGAA… SeuratPro…       3070         1373 0               0              
##  6 AAACCGGGT… SeuratPro…      14562         3579 5               5              
##  7 AAACCGTTC… SeuratPro…       8014         2610 3               3              
##  8 AAACCTAAG… SeuratPro…       4476         1945 9               9              
##  9 AAACCTCAT… SeuratPro…       9823         2818 5               5              
## 10 AAACGAGAC… SeuratPro…        584          415 1               1              
## # ℹ 3,207 more rows
```

Example 40 (unknown):
```unknown
## # A tibble: 3,217 × 6
##    barcodes   orig.ident nCount_RNA nFeature_RNA RNA_snn_res.0.8 seurat_clusters
##    <chr>      <fct>           <dbl>        <int> <fct>           <fct>          
##  1 AAACAAGTA… SeuratPro…       1614          842 0               0              
##  2 AAACACCAA… SeuratPro…      10498         3211 10              10             
##  3 AAACAGAGC… SeuratPro…       1258          739 1               1              
##  4 AAACATTTC… SeuratPro…       2387         1226 0               0              
##  5 AAACCCGAA… SeuratPro…       3070         1373 0               0              
##  6 AAACCGGGT… SeuratPro…      14562         3579 5               5              
##  7 AAACCGTTC… SeuratPro…       8014         2610 3               3              
##  8 AAACCTAAG… SeuratPro…       4476         1945 9               9              
##  9 AAACCTCAT… SeuratPro…       9823         2818 5               5              
## 10 AAACGAGAC… SeuratPro…        584          415 1               1              
## # ℹ 3,207 more rows
```

Example 41 (python):
```python
# add features from the data.frame 
object_t269 <- 
  addFeatures(
    object = object_t269,
    feature_df = seurat_meta_df, 
    feature_names = c("nCount_RNA", "seurat_clusters"), 
    overwrite = TRUE
    )

# once added, they are accessible for all SPATA2 functions 
plotSurface(object_t269, color_by = "nCount_RNA")  
plotSurface(object_t269, color_by = "seurat_clusters", pt_clrp = "sifre")
```

Example 42 (r):
```r
# add features from the data.frame 
object_t269 <- 
  addFeatures(
    object = object_t269,
    feature_df = seurat_meta_df, 
    feature_names = c("nCount_RNA", "seurat_clusters"), 
    overwrite = TRUE
    )

# once added, they are accessible for all SPATA2 functions 
plotSurface(object_t269, color_by = "nCount_RNA")  
plotSurface(object_t269, color_by = "seurat_clusters", pt_clrp = "sifre")
```

Example 43 (r):
```r
# add features from the data.frame 
object_t269 <- 
  addFeatures(
    object = object_t269,
    feature_df = seurat_meta_df, 
    feature_names = c("nCount_RNA", "seurat_clusters"), 
    overwrite = TRUE
    )

# once added, they are accessible for all SPATA2 functions 
plotSurface(object_t269, color_by = "nCount_RNA")  
plotSurface(object_t269, color_by = "seurat_clusters", pt_clrp = "sifre")
```

Example 44 (unknown):
```unknown
plotBoxplot(object_t269, variables = "nCount_RNA", across = "seurat_clusters", clrp = "sifre") + 
 legendNone() + 
 labs(x = "seurat clusters")
```

Example 45 (r):
```r
plotBoxplot(object_t269, variables = "nCount_RNA", across = "seurat_clusters", clrp = "sifre") + 
 legendNone() + 
 labs(x = "seurat clusters")
```

Example 46 (r):
```r
plotBoxplot(object_t269, variables = "nCount_RNA", across = "seurat_clusters", clrp = "sifre") + 
 legendNone() + 
 labs(x = "seurat clusters")
```

---

## Initiation & Preprocessing: Visium • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/initiation-and-preprocessing-visium.html

**Contents:**
- Initiation & Preprocessing: Visium
- 1. Initiation
- 2. Image processing
- 3. Spatial processing
  - 3.1 Tissue outline parameters
  - 3.2 Spatial outliers
- 4. Data processing
  - 4.1. Data cleaning
  - 4.2 Matrix processing
- 5. Spatially variable genes
- 6. Conclusion and more data sets

To initiate a SPATA2 object directly from the Visium output use the function initiateSpataObjectVisium(). It works for both slide types, those with a capture area of 6.5mm x 6.5mm (referred to as VisiumSmall in SPATA2) and of 11mm x 11mm (referred to as VisiumLarge in SPATA2). This example vignette uses data from a 6.5mm x 6.5mm. You can download the folder here. Save the folder under a directory that you later provide as input for directory_visium.

(Beta; still in progress since it does not work as well on images with fluent tissue background transition.)

Image processing is not required. However, it facilitates the integration of histological features as displayed by the histology image, the Visium platform allows to integrate. The goal of image processing is to identify the precise spatial outline of the tissue on the histology slide. The function processImage() is a wrapper around identifyPixelContent() and identifyTissueOutline(..., method = "image"). Please refer to the documentation of either function to obtain more information.

The results of identifyPixelContent() can be plotted with plotImageMask() and plotPixelContent().

The results of identifyTissueOutline(..., method = "image") are best visualized by setting outline = TRUE with the plotImage() function.

This step should not be skipped! Many functions in SPATA2 need to know where the edge of the tissue section is and they need to know if there are multiple tissue sections. This kind of data is not provided with the standard output of most platforms and needs to be computed. With spatial processing we particularly refer to the identification of spatial outliers - observations that are part of the data set but lie too far away from the contiguous tissue section to be considered part of the data set that is of actual interest. In case of the Visium platform they are usually artefacts. The function identifyTissueOutline(..., method = "obs") uses the DBSCAN algorithm to identify potential spatial outliers. The results are stored in a variable called tissue_section which also contains information to which tissue section each observation was assigned in case of multiple tissue sections.

DBSCAN requires two important parameters, namely eps and minPts. Depending on the platform SPATA2 defaults to different parameter inputs - those that have worked well for us in the past. You can, however, change the parameter input. Consider this example mouse brain data set with two tissue sections obviously separated.

There are no spatial outliers in contrast to the glioma sample UKF269T. But what happens if we change the parameter input?

In the first example, we increase the eps parameter - the radius starting from an observation in which is screened for adjacent neighbors. 1.5 mm though is way too much. The lower spots of the upper tissue section find neighbors in the upper spots of the lower section. In the second example we increase minPts to a value of 6. Given the arrangement of Visium spots each should have 6 neighbors, right? No! Spots on the edge belong to the tissue but they do not have 6 neighbors within they reach of eps (defaults to 125um) but usually only 3 to 4 spots. Are the black spots outliers or do they belong to the tissue section? You can choose to keep or remove them.

What has been defined as tissue_section_0 could not be assigned to a tissue section and is considered a spatial outlier. Use identifySpatialOutliers() to make it official. In case of the glioma sample UKF269T it is quite obvious that the spots marked as outliers do not belong to the tissue.

Note, identifySpatialOutliers() can also identify outliers based on the tissue outline identified with identifyTissueOutline(..., method = "image"). Also both methods, image and obs can be combined. Refer to the documentation of the function for more information.

These steps are about additional noise removal as well as about processing raw counts.

First you might want to remove certain genes from the raw count matrix. There are wrappers for certain steps like removeGenesStress() and removeGenesZeroCounts(). Individual genes can always be removed with removeGenes().

In some cases there are observations - in case of Visium barcoded spots - left with no counts at all. If this is the case removeObsZeroCounts() removes them. If there are none nothing happens.

Afterwards, you can compute meta data for the observations.

The SPATA2 object is initiated with a raw count matrix. For almost all downstream analysis steps it is recommended to use processed matrices. The first step is usually log-normalization. To create a normalized matrix use normalizeCounts(). It uses Seurat::NormalizeData() in the background. The input options for method correspond to the options in this function from the Seurat package. By default, the normalized matrix is named after input for method, activated and thus used by default in downstream analysis and visualization. The function normalizeCounts() can be called multiple times with different inputs for method which populates the list of processed matrices in the respective assay. Furthermore, processed matrices can be added with addProcessedMatrix() if you want to create them with SPATA2-extern functions. The default matrix that is used can be set with activateMatrix(). By default, normalizeCounts() activates the processed matrix it has created.

Since spatial transcriptomics is all about spatial pattern of gene expression you might want to identify genes with a spatial pattern that is non-random. We recommend the prefiltering for these kind of genes, for instance, in our SPATA2 intern Spatial Annotation Screening algorithm. Spatially variable genes can, for instance, be identified using the wrapper around SPARKX (Zhu et al., 2021).

That’s it. The object can be used for any downstream analyses such as dimensional reduction, clustering, spatial annotation screening or spatial trajectory screening. Refer to tab Tutorials for more links. Furthermore, you can skim our curated data base of spatial data sets for those of platform VisiumSmall or VisiumLarge using SPATAData.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
initiation-and-preprocessing-visium.Rmd
```

Example 2 (unknown):
```unknown
initiateSpataObjectVisium()
```

Example 3 (unknown):
```unknown
VisiumSmall
```

Example 4 (unknown):
```unknown
VisiumLarge
```

Example 5 (unknown):
```unknown
directory_visium
```

Example 6 (unknown):
```unknown
library(SPATA2)

object <- 
  initiateSpataObjectVisium(
    sample_name = "UKF269T", 
    directory_visium = "initiate_VisiumSmall" # adjust to your liking 
  )

# show overview
object
```

Example 7 (r):
```r
library(SPATA2)

object <- 
  initiateSpataObjectVisium(
    sample_name = "UKF269T", 
    directory_visium = "initiate_VisiumSmall" # adjust to your liking 
  )

# show overview
object
```

Example 8 (r):
```r
library(SPATA2)

object <- 
  initiateSpataObjectVisium(
    sample_name = "UKF269T", 
    directory_visium = "initiate_VisiumSmall" # adjust to your liking 
  )

# show overview
object
```

Example 9 (python):
```python
## An object of class SPATA2
## Sample: UKF269T 
## Size: 3217 x 33538 (spots x molecules)
## Memory: 220.31 Mb
## Platform: VisiumSmall 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 33538
##  Matrices (1):
##  -counts (active)
## Registered images (1):
## - lowres (582x600 px, active, loaded)
## Meta variables (1): sample
```

Example 10 (python):
```python
## An object of class SPATA2
## Sample: UKF269T 
## Size: 3217 x 33538 (spots x molecules)
## Memory: 220.31 Mb
## Platform: VisiumSmall 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 33538
##  Matrices (1):
##  -counts (active)
## Registered images (1):
## - lowres (582x600 px, active, loaded)
## Meta variables (1): sample
```

Example 11 (unknown):
```unknown
processImage()
```

Example 12 (unknown):
```unknown
identifyPixelContent()
```

Example 13 (unknown):
```unknown
identifyTissueOutline(..., method = "image")
```

Example 14 (unknown):
```unknown
object <- identifyPixelContent(object)
```

Example 15 (r):
```r
object <- identifyPixelContent(object)
```

Example 16 (r):
```r
object <- identifyPixelContent(object)
```

Example 17 (unknown):
```unknown
identifyPixelContent()
```

Example 18 (unknown):
```unknown
plotImageMask()
```

Example 19 (unknown):
```unknown
plotPixelContent()
```

Example 20 (unknown):
```unknown
plotImageMask(object)

plotPixelContent(object)
```

Example 21 (r):
```r
plotImageMask(object)

plotPixelContent(object)
```

Example 22 (r):
```r
plotImageMask(object)

plotPixelContent(object)
```

Example 23 (unknown):
```unknown
identifyTissueOutline(..., method = "image")
```

Example 24 (unknown):
```unknown
outline = TRUE
```

Example 25 (unknown):
```unknown
plotImage()
```

Example 26 (unknown):
```unknown
plotImage(object)

plotImage(object, outline = TRUE, line_size = 1)
```

Example 27 (r):
```r
plotImage(object)

plotImage(object, outline = TRUE, line_size = 1)
```

Example 28 (r):
```r
plotImage(object)

plotImage(object, outline = TRUE, line_size = 1)
```

Example 29 (unknown):
```unknown
identifyTissueOutline(..., method = "obs")
```

Example 30 (unknown):
```unknown
# this is the default input for the visium platform and has already been 
# called in initiateSpataObjectVisium(). 
# if the results do not satisfy you, you can run it over and over again with 
# different parameter inputs 
object <- identifyTissueOutline(object, method = "obs", eps = "125um", minPts = 3)

plotSurface(object, color_by = "tissue_section", pt_clrp = "tab20")
```

Example 31 (r):
```r
# this is the default input for the visium platform and has already been 
# called in initiateSpataObjectVisium(). 
# if the results do not satisfy you, you can run it over and over again with 
# different parameter inputs 
object <- identifyTissueOutline(object, method = "obs", eps = "125um", minPts = 3)

plotSurface(object, color_by = "tissue_section", pt_clrp = "tab20")
```

Example 32 (r):
```r
# this is the default input for the visium platform and has already been 
# called in initiateSpataObjectVisium(). 
# if the results do not satisfy you, you can run it over and over again with 
# different parameter inputs 
object <- identifyTissueOutline(object, method = "obs", eps = "125um", minPts = 3)

plotSurface(object, color_by = "tissue_section", pt_clrp = "tab20")
```

Example 33 (unknown):
```unknown
object_example <- loadExampleObject("LMU_MCI")

object_example <- identifyTissueOutline(object_example, eps = "125um", minPts = 3)

plotSurface(object_example)
plotSurface(object_example, color_by = "tissue_section")
```

Example 34 (r):
```r
object_example <- loadExampleObject("LMU_MCI")

object_example <- identifyTissueOutline(object_example, eps = "125um", minPts = 3)

plotSurface(object_example)
plotSurface(object_example, color_by = "tissue_section")
```

Example 35 (r):
```r
object_example <- loadExampleObject("LMU_MCI")

object_example <- identifyTissueOutline(object_example, eps = "125um", minPts = 3)

plotSurface(object_example)
plotSurface(object_example, color_by = "tissue_section")
```

Example 36 (unknown):
```unknown
# example 1: increase eps
object_example <- identifyTissueOutline(object_example, eps =  "1.5mm", minPts = 3)

out_example_1 <- 
  plotSurface(object_example, color_by = "tissue_section") + 
  ggpLayerScaleBarSI(object_example, sb_dist = "1.5mm", sb_pos = c(200, 100)) + 
  labs(subtitle = "eps = 1.5mm")


# example 2: increase minPts
object_example <- identifyTissueOutline(object_example, eps = "125um", minPts = 6)

out_example_2 <- 
  plotSurface(
    object = object_example,
    color_by = "tissue_section",
    clrp_adjust = c("tissue_section_0" = "black")
    ) + 
  ggpLayerScaleBarSI(object_example, sb_dist = "125um", sb_pos = c(200, 100)) + 
  labs(subtitle = "minPts = 6")
  
# left 
out_example_1 

# right 
out_example_2
```

Example 37 (r):
```r
# example 1: increase eps
object_example <- identifyTissueOutline(object_example, eps =  "1.5mm", minPts = 3)

out_example_1 <- 
  plotSurface(object_example, color_by = "tissue_section") + 
  ggpLayerScaleBarSI(object_example, sb_dist = "1.5mm", sb_pos = c(200, 100)) + 
  labs(subtitle = "eps = 1.5mm")


# example 2: increase minPts
object_example <- identifyTissueOutline(object_example, eps = "125um", minPts = 6)

out_example_2 <- 
  plotSurface(
    object = object_example,
    color_by = "tissue_section",
    clrp_adjust = c("tissue_section_0" = "black")
    ) + 
  ggpLayerScaleBarSI(object_example, sb_dist = "125um", sb_pos = c(200, 100)) + 
  labs(subtitle = "minPts = 6")
  
# left 
out_example_1 

# right 
out_example_2
```

Example 38 (r):
```r
# example 1: increase eps
object_example <- identifyTissueOutline(object_example, eps =  "1.5mm", minPts = 3)

out_example_1 <- 
  plotSurface(object_example, color_by = "tissue_section") + 
  ggpLayerScaleBarSI(object_example, sb_dist = "1.5mm", sb_pos = c(200, 100)) + 
  labs(subtitle = "eps = 1.5mm")


# example 2: increase minPts
object_example <- identifyTissueOutline(object_example, eps = "125um", minPts = 6)

out_example_2 <- 
  plotSurface(
    object = object_example,
    color_by = "tissue_section",
    clrp_adjust = c("tissue_section_0" = "black")
    ) + 
  ggpLayerScaleBarSI(object_example, sb_dist = "125um", sb_pos = c(200, 100)) + 
  labs(subtitle = "minPts = 6")
  
# left 
out_example_1 

# right 
out_example_2
```

Example 39 (unknown):
```unknown
identifySpatialOutliers()
```

Example 40 (unknown):
```unknown
# uses the results of identifyTissueOutline() to create a logical variable called sp_outlier
object <- identifySpatialOutliers(object, method = "obs")

plot_with_outliers <- plotSurface(object, color_by = "sp_outlier", clrp_adjust = c("TRUE" = "blue"))

# remove where sp_outlier == TRUE
object <- removeSpatialOutliers(object)

plot_without_outliers <- plotSurface(object, color_by = "sp_outlier")

# left plot
plot_with_outliers

# right plot
plot_without_outliers
```

Example 41 (r):
```r
# uses the results of identifyTissueOutline() to create a logical variable called sp_outlier
object <- identifySpatialOutliers(object, method = "obs")

plot_with_outliers <- plotSurface(object, color_by = "sp_outlier", clrp_adjust = c("TRUE" = "blue"))

# remove where sp_outlier == TRUE
object <- removeSpatialOutliers(object)

plot_without_outliers <- plotSurface(object, color_by = "sp_outlier")

# left plot
plot_with_outliers

# right plot
plot_without_outliers
```

Example 42 (r):
```r
# uses the results of identifyTissueOutline() to create a logical variable called sp_outlier
object <- identifySpatialOutliers(object, method = "obs")

plot_with_outliers <- plotSurface(object, color_by = "sp_outlier", clrp_adjust = c("TRUE" = "blue"))

# remove where sp_outlier == TRUE
object <- removeSpatialOutliers(object)

plot_without_outliers <- plotSurface(object, color_by = "sp_outlier")

# left plot
plot_with_outliers

# right plot
plot_without_outliers
```

Example 43 (unknown):
```unknown
identifySpatialOutliers()
```

Example 44 (unknown):
```unknown
identifyTissueOutline(..., method = "image")
```

Example 45 (unknown):
```unknown
removeGenesStress()
```

Example 46 (unknown):
```unknown
removeGenesZeroCounts()
```

Example 47 (unknown):
```unknown
removeGenes()
```

Example 48 (unknown):
```unknown
# before
nGenes(object)
## [1] 33538

# removes stress genes
object <- removeGenesStress(object)

# removes genes that were not detected in any of the observations
object <- removeGenesZeroCounts(object)

# afterwards
nGenes(object)
## [1] 21556
```

Example 49 (r):
```r
# before
nGenes(object)
## [1] 33538

# removes stress genes
object <- removeGenesStress(object)

# removes genes that were not detected in any of the observations
object <- removeGenesZeroCounts(object)

# afterwards
nGenes(object)
## [1] 21556
```

Example 50 (r):
```r
# before
nGenes(object)
## [1] 33538

# removes stress genes
object <- removeGenesStress(object)

# removes genes that were not detected in any of the observations
object <- removeGenesZeroCounts(object)

# afterwards
nGenes(object)
## [1] 21556
```

Example 51 (unknown):
```unknown
removeObsZeroCounts()
```

Example 52 (unknown):
```unknown
# before
nObs(object)
## [1] 3213

# check for and remove observations with zero counts
object <- removeObsZeroCounts(object)

# afterwards 
nObs(object)
## [1] 3213
```

Example 53 (r):
```r
# before
nObs(object)
## [1] 3213

# check for and remove observations with zero counts
object <- removeObsZeroCounts(object)

# afterwards 
nObs(object)
## [1] 3213
```

Example 54 (r):
```r
# before
nObs(object)
## [1] 3213

# check for and remove observations with zero counts
object <- removeObsZeroCounts(object)

# afterwards 
nObs(object)
## [1] 3213
```

Example 55 (unknown):
```unknown
object <- computeMetaFeatures(object)

# plot left
plotSurface(object, color_by = "n_counts_gene")

# plot right
plotSurface(object, color_by = "n_distinct_gene")
```

Example 56 (r):
```r
object <- computeMetaFeatures(object)

# plot left
plotSurface(object, color_by = "n_counts_gene")

# plot right
plotSurface(object, color_by = "n_distinct_gene")
```

Example 57 (r):
```r
object <- computeMetaFeatures(object)

# plot left
plotSurface(object, color_by = "n_counts_gene")

# plot right
plotSurface(object, color_by = "n_distinct_gene")
```

Example 58 (unknown):
```unknown
normalizeCounts()
```

Example 59 (unknown):
```unknown
Seurat::NormalizeData()
```

Example 60 (unknown):
```unknown
normalizeCounts()
```

Example 61 (unknown):
```unknown
addProcessedMatrix()
```

Example 62 (unknown):
```unknown
activateMatrix()
```

Example 63 (unknown):
```unknown
normalizeCounts()
```

Example 64 (unknown):
```unknown
# obtain matrix names prior to normalization
getMatrixNames(object)
## [1] "counts"

plot_before <- 
  plotSurface(object, color_by = "MAG") + labs(color = "MAG\n(Counts)")

# create log normalized matrix
object <- normalizeCounts(object, method = "LogNormalize")
## Normalizing layer: counts
## 02:03:11 Active matrix in assay 'gene': 'LogNormalize'

# obtain matrix names after normalization
getMatrixNames(object)
## [1] "counts"       "LogNormalize"

# check active matrix 
activeMatrix(object)
## [1] "LogNormalize"

plot_afterwards <- 
  plotSurface(object, color_by = "MAG") + labs(color = "MAG\n(logNorm)")

# left plot
plot_before

# right plot
plot_afterwards
```

Example 65 (r):
```r
# obtain matrix names prior to normalization
getMatrixNames(object)
## [1] "counts"

plot_before <- 
  plotSurface(object, color_by = "MAG") + labs(color = "MAG\n(Counts)")

# create log normalized matrix
object <- normalizeCounts(object, method = "LogNormalize")
## Normalizing layer: counts
## 02:03:11 Active matrix in assay 'gene': 'LogNormalize'

# obtain matrix names after normalization
getMatrixNames(object)
## [1] "counts"       "LogNormalize"

# check active matrix 
activeMatrix(object)
## [1] "LogNormalize"

plot_afterwards <- 
  plotSurface(object, color_by = "MAG") + labs(color = "MAG\n(logNorm)")

# left plot
plot_before

# right plot
plot_afterwards
```

Example 66 (r):
```r
# obtain matrix names prior to normalization
getMatrixNames(object)
## [1] "counts"

plot_before <- 
  plotSurface(object, color_by = "MAG") + labs(color = "MAG\n(Counts)")

# create log normalized matrix
object <- normalizeCounts(object, method = "LogNormalize")
## Normalizing layer: counts
## 02:03:11 Active matrix in assay 'gene': 'LogNormalize'

# obtain matrix names after normalization
getMatrixNames(object)
## [1] "counts"       "LogNormalize"

# check active matrix 
activeMatrix(object)
## [1] "LogNormalize"

plot_afterwards <- 
  plotSurface(object, color_by = "MAG") + labs(color = "MAG\n(logNorm)")

# left plot
plot_before

# right plot
plot_afterwards
```

Example 67 (unknown):
```unknown
# results are stored inside the SPATA2 object
object <- runSPARKX(object, verbose = FALSE)
```

Example 68 (r):
```r
# results are stored inside the SPATA2 object
object <- runSPARKX(object, verbose = FALSE)
```

Example 69 (r):
```r
# results are stored inside the SPATA2 object
object <- runSPARKX(object, verbose = FALSE)
```

Example 70 (unknown):
```unknown
## ## ===== SPARK-X INPUT INFORMATION ==== 
## ## number of total samples: 3213 
## ## number of total genes: 21556 
## ## Running with single core, may take some time 
## ## Testing With Projection Kernel
## ## Testing With Gaussian Kernel 1
## ## Testing With Gaussian Kernel 2
## ## Testing With Gaussian Kernel 3
## ## Testing With Gaussian Kernel 4
## ## Testing With Gaussian Kernel 5
## ## Testing With Cosine Kernel 1
## ## Testing With Cosine Kernel 2
## ## Testing With Cosine Kernel 3
## ## Testing With Cosine Kernel 4
## ## Testing With Cosine Kernel 5
```

Example 71 (unknown):
```unknown
## ## ===== SPARK-X INPUT INFORMATION ==== 
## ## number of total samples: 3213 
## ## number of total genes: 21556 
## ## Running with single core, may take some time 
## ## Testing With Projection Kernel
## ## Testing With Gaussian Kernel 1
## ## Testing With Gaussian Kernel 2
## ## Testing With Gaussian Kernel 3
## ## Testing With Gaussian Kernel 4
## ## Testing With Gaussian Kernel 5
## ## Testing With Cosine Kernel 1
## ## Testing With Cosine Kernel 2
## ## Testing With Cosine Kernel 3
## ## Testing With Cosine Kernel 4
## ## Testing With Cosine Kernel 5
```

Example 72 (unknown):
```unknown
# get genes with a p-value < 0.01
sparkx_genes <- getSparkxGenes(object, threshold_pval = 0.01)

str(sparkx_genes)
```

Example 73 (r):
```r
# get genes with a p-value < 0.01
sparkx_genes <- getSparkxGenes(object, threshold_pval = 0.01)

str(sparkx_genes)
```

Example 74 (r):
```r
# get genes with a p-value < 0.01
sparkx_genes <- getSparkxGenes(object, threshold_pval = 0.01)

str(sparkx_genes)
```

Example 75 (unknown):
```unknown
##  chr [1:13950] "RPL22" "ID3" "MARCKSL1" "PHC2" "RPS8" "WLS" "GNG5" "RPL5" ...
```

Example 76 (unknown):
```unknown
##  chr [1:13950] "RPL22" "ID3" "MARCKSL1" "PHC2" "RPS8" "WLS" "GNG5" "RPL5" ...
```

Example 77 (unknown):
```unknown
# visualize in space
plotSurfaceComparison(object, color_by = head(sparkx_genes, 6), nrow = 2)
```

Example 78 (r):
```r
# visualize in space
plotSurfaceComparison(object, color_by = head(sparkx_genes, 6), nrow = 2)
```

Example 79 (r):
```r
# visualize in space
plotSurfaceComparison(object, color_by = head(sparkx_genes, 6), nrow = 2)
```

Example 80 (python):
```python
# load package
library(SPATAData)

# filter for samples from platform VisiumHD
sourceDataFrame(platform %in% c("VisiumSmall", "VisiumLarge"))
```

Example 81 (r):
```r
# load package
library(SPATAData)

# filter for samples from platform VisiumHD
sourceDataFrame(platform %in% c("VisiumSmall", "VisiumLarge"))
```

Example 82 (r):
```r
# load package
library(SPATAData)

# filter for samples from platform VisiumHD
sourceDataFrame(platform %in% c("VisiumSmall", "VisiumLarge"))
```

Example 83 (python):
```python
## # A tibble: 161 × 33
##    sample_name  comment donor_id donor_species grade histo_class histo_class_sub
##    <chr>        <chr>   <chr>    <chr>         <chr> <chr>       <chr>          
##  1 HumanBreast… NA      NA       Homo sapiens  NA    NA          NA             
##  2 HumanGliobl… NA      NA       Homo sapiens  IV    Glioblasto… NA             
##  3 HumanTonsil… NA      NA       Homo sapiens  NA    NA          NA             
##  4 HumanColore… NA      NA       Homo sapiens  NA    NA          NA             
##  5 HumanGliobl… NA      NA       Homo sapiens  NA    Glioblasto… NA             
##  6 HumanKidney… NA      NA       Homo sapiens  NA    NA          NA             
##  7 HumanLungCa… NA      NA       Homo sapiens  NA    NA          NA             
##  8 HumanOvaria… NA      NA       Homo sapiens  NA    NA          NA             
##  9 Breast_Canc… NA      NA       Homo sapiens  NA    NA          NA             
## 10 Breast_Canc… NA      NA       Homo sapiens  NA    NA          NA             
## # ℹ 151 more rows
## # ℹ 26 more variables: institution <chr>, lm_source <dttm>, organ <chr>,
## #   organ_part <chr>, organ_side <chr>, pathology <chr>, platform <chr>,
## #   pub_citation <chr>, pub_doi <chr>, pub_journal <chr>, pub_year <dbl>,
## #   sex <chr>, source <chr>, tags <chr>, tissue_age <dbl>, web_link <chr>,
## #   workgroup <chr>, mean_counts <dbl>, median_counts <dbl>,
## #   modality_gene <lgl>, modality_metabolite <lgl>, modality_protein <lgl>, …
```

Example 84 (python):
```python
## # A tibble: 161 × 33
##    sample_name  comment donor_id donor_species grade histo_class histo_class_sub
##    <chr>        <chr>   <chr>    <chr>         <chr> <chr>       <chr>          
##  1 HumanBreast… NA      NA       Homo sapiens  NA    NA          NA             
##  2 HumanGliobl… NA      NA       Homo sapiens  IV    Glioblasto… NA             
##  3 HumanTonsil… NA      NA       Homo sapiens  NA    NA          NA             
##  4 HumanColore… NA      NA       Homo sapiens  NA    NA          NA             
##  5 HumanGliobl… NA      NA       Homo sapiens  NA    Glioblasto… NA             
##  6 HumanKidney… NA      NA       Homo sapiens  NA    NA          NA             
##  7 HumanLungCa… NA      NA       Homo sapiens  NA    NA          NA             
##  8 HumanOvaria… NA      NA       Homo sapiens  NA    NA          NA             
##  9 Breast_Canc… NA      NA       Homo sapiens  NA    NA          NA             
## 10 Breast_Canc… NA      NA       Homo sapiens  NA    NA          NA             
## # ℹ 151 more rows
## # ℹ 26 more variables: institution <chr>, lm_source <dttm>, organ <chr>,
## #   organ_part <chr>, organ_side <chr>, pathology <chr>, platform <chr>,
## #   pub_citation <chr>, pub_doi <chr>, pub_journal <chr>, pub_year <dbl>,
## #   sex <chr>, source <chr>, tags <chr>, tissue_age <dbl>, web_link <chr>,
## #   workgroup <chr>, mean_counts <dbl>, median_counts <dbl>,
## #   modality_gene <lgl>, modality_metabolite <lgl>, modality_protein <lgl>, …
```

---

## Initiation & Preprocessing: VisiumHD • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/initiation-and-preprocessing-visium-hd.html

**Contents:**
- Initiation & Preprocessing: VisiumHD
- 1. Initiation
- 2. Image processing
- 3. Spatial processing
- 4. Data processing
  - 4.1. Data cleaning
  - 4.2 Matrix processing
- 5. Variable genes
- 6. Conclusion and more data sets

To initiate a SPATA2 object directly from the Visium output use the function initiateSpataObjectVisiumHD(). This example vignette uses data from an example data set provided by 10X Genomics. You can download the folder here.

Note: It is crucial to install the package arrow in a way that arrow::read_parquet() works. There are several ways. Installing the package with install.packages('arrow', repos = 'https://apache.r-universe.dev') worked reliably for us.

While VisiumHD offers standard resolutions with 16um, 8um and 2um, the squared nature of the grid of spots allows to analyze data in individual resolutions. Hence, if you want to analyze your data in resolution 10um, 24um, 30um or 40um (etc.) you can specify that and the function reduceResolutionVisiumHD() works in the background of initiateSpataObjectVisiumHD() to create the resolution of your liking. Read more on that in this vignette.

Furthermore, you can adjust the resolutions with which images are used. Particularly, the hires image of the VisiumHD platform is often too large for R to handle smoothly since R is not particularly efficient when it comes to handling images of a certain size. This resizing functionality allows you to adjust the size in which the image is handled when used in order to optimize the ratio between image resolution and computational performance. The function required is resizeImage() which can be called after initiation or used during initiation with the resize_images argument.

Notice the different image resolutions between object and object_resized in the printed object summary. Images can be plotted with plotImage().

For this vignette, we’ll use the 16um object, simply stored in object.

Image processing is not required. However, it facilitates the integration of histological features as displayed by the histology image, the Visium platform allows to integrate. The goal of image processing is to identify the precise spatial outline of the tissue on the histology slide. The function processImage() is a wrapper around identifyPixelContent() and identifyTissueOutline(..., method = "image"). Please refer to the documentation of either function to obtain more information.

The results of identifyPixelContent() can be plotted with plotImageMask() and plotPixelContent().

The results of identifyTissueOutline(..., method = "image") are best visualized by setting outline = TRUE with the plotImage() function.

Note, that the tissue fragment identified on the left of the image is located within the capture area of the Visium slide. Hence, it won’t be of importance when it comes to analyzing gene expression.

This step should not be skipped! Many functions in SPATA2 need to know where the edge of the tissue section is and they need to know if there are multiple tissue sections. This kind of data is not provided with the standard output of most platforms and needs to be computed. With spatial processing we particularly refer to the identification of the tissue edge and spatial outliers - observations that are part of the data set but lie too far away from the contiguous tissue section to be considered part of the data set that is of actual interest. In case of the VisiumHD platform they are usually artefacts. The function identifyTissueOutline(..., method = "obs") uses the DBSCAN algorithm to identify potential spatial outliers. The tutorial for non-HD Visium exemplifies that.

What has been defined as tissue_section_0 could not be assigned to a tissue section and is always considered a spatial outlier. Furthermore, observations of tissue sections that are too small are labeled as spatial outliers, too. What defines too small can be set with min_section which takes a numeric value defining the minimal number of observations in order for a tissue section to be considered large enough. Note that you can also use the results of identifyTissueOutline(..., method = 'image') for spatial outlier detection and removal or combine the results of both methods by setting method = 'image' or method = c('image', 'obs'). You can play around with these parameters using identifySpatialOutliers() over and over again since the resulting sp_outlier meta variable is simply overwritten. Manual adjustment of this variable is always possible using getMetaDf() and addFeatures(..., overwrite = TRUE).

These steps are about additional noise removal as well as about processing raw counts.

First you might want to remove certain genes from the raw count matrix. There are wrappers for certain steps like removeGenesStress() and removeGenesZeroCounts(). Individual genes can always be removed with removeGenes().

In some cases there are observations - in case of Visium barcoded spots - left with no counts at all. If this is the case removeObsZeroCounts() removes them. If there are none nothing happens.

Afterwards, you can compute meta data for the observations.

The SPATA2 object is initiated with a raw count matrix. For almost all downstream analysis steps it is recommended to use processed matrices. The first step is usually log-normalization. To create a normalized matrix use normalizeCounts(). It uses Seurat::NormalizeData() in the background. The input options for method correspond to the options in this function from the Seurat package. By default, the normalized matrix is named after input for method, activated and thus used by default in downstream analysis and visualization. The function normalizeCounts() can be called multiple times with different inputs for method which populates the list of processed matrices in the respective assay. Furthermore, processed matrices can be added with addProcessedMatrix() if you want to create them with SPATA2-extern functions. The default matrix that is used can be set with activateMatrix(). By default, normalizeCounts() activates the processed matrix it has created.

Genes of high variability can be identified with wrappers around the some Seurat functions.

That’s it. The object can be used for any downstream analyses such as dimensional reduction, clustering, spatial annotation screening or spatial trajectory screening. Refer to tab Tutorials for more links. Furthermore, you can skim our curated data base of spatial data sets for those of platform VisiumHD using SPATAData.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
initiation-and-preprocessing-visium-hd.Rmd
```

Example 2 (unknown):
```unknown
initiateSpataObjectVisiumHD()
```

Example 3 (unknown):
```unknown
arrow::read_parquet()
```

Example 4 (unknown):
```unknown
install.packages('arrow', repos = 'https://apache.r-universe.dev')
```

Example 5 (unknown):
```unknown
library(SPATA2)
library(tidyverse)

object <- 
  initiateSpataObjectVisiumHD(
    sample_name = "HumanPancreasHD", 
    directory_visium = "my/path/to/VisiumHD_folder" # adjust to your liking 
  )

# show overview
object
```

Example 6 (r):
```r
library(SPATA2)
library(tidyverse)

object <- 
  initiateSpataObjectVisiumHD(
    sample_name = "HumanPancreasHD", 
    directory_visium = "my/path/to/VisiumHD_folder" # adjust to your liking 
  )

# show overview
object
```

Example 7 (r):
```r
library(SPATA2)
library(tidyverse)

object <- 
  initiateSpataObjectVisiumHD(
    sample_name = "HumanPancreasHD", 
    directory_visium = "my/path/to/VisiumHD_folder" # adjust to your liking 
  )

# show overview
object
```

Example 8 (python):
```python
## An object of class SPATA2
## Sample: HumanPancreasHD 
## Size: 106574 x 18085 (spots x molecules)
## Memory: 663.77 Mb
## Platform: VisiumHD (Resolution: 16um) 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 18085
##  Matrices (1):
##  -counts (active)
## Registered images (2):
## - hires (6000x5968 px, not loaded)
## - lowres (600x597 px, active, loaded)
## Meta variables (2): sample, tissue_section
```

Example 9 (python):
```python
## An object of class SPATA2
## Sample: HumanPancreasHD 
## Size: 106574 x 18085 (spots x molecules)
## Memory: 663.77 Mb
## Platform: VisiumHD (Resolution: 16um) 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 18085
##  Matrices (1):
##  -counts (active)
## Registered images (2):
## - hires (6000x5968 px, not loaded)
## - lowres (600x597 px, active, loaded)
## Meta variables (2): sample, tissue_section
```

Example 10 (unknown):
```unknown
reduceResolutionVisiumHD()
```

Example 11 (unknown):
```unknown
initiateSpataObjectVisiumHD()
```

Example 12 (unknown):
```unknown
resizeImage()
```

Example 13 (unknown):
```unknown
resize_images
```

Example 14 (unknown):
```unknown
# example genes 
example_genes <- 
  c(
    'INS', 'REG3A', 'TTR', 'GCG', 'GHRL', 'SST', 'VIP', 'PPY', 'CARTPT', 'REG1B', 
    'NPY', 'REG3G', 'ALDOB', 'PCSK1N', 'IAPP', 'IGKC', 'DKK4', 'CHGA', 'IGHA1', 
    'CPA3', 'PLA2G2A', 'GAL', 'RBP4', 'SLC30A8', 'HBA2'
    )

# example object using the resize options
object_resized <- 
  initiateSpataObjectVisiumHD(
    sample_name = "HumanPancreasHD", 
    directory_visium = "my/path/to/VisiumHD_folder", 
    square_res = "20um",
    genes = example_genes, 
    unload = FALSE, 
    resize_images = list(hires = 0.5, lowres = 0.5)
  )

# show object
object_resized
```

Example 15 (r):
```r
# example genes 
example_genes <- 
  c(
    'INS', 'REG3A', 'TTR', 'GCG', 'GHRL', 'SST', 'VIP', 'PPY', 'CARTPT', 'REG1B', 
    'NPY', 'REG3G', 'ALDOB', 'PCSK1N', 'IAPP', 'IGKC', 'DKK4', 'CHGA', 'IGHA1', 
    'CPA3', 'PLA2G2A', 'GAL', 'RBP4', 'SLC30A8', 'HBA2'
    )

# example object using the resize options
object_resized <- 
  initiateSpataObjectVisiumHD(
    sample_name = "HumanPancreasHD", 
    directory_visium = "my/path/to/VisiumHD_folder", 
    square_res = "20um",
    genes = example_genes, 
    unload = FALSE, 
    resize_images = list(hires = 0.5, lowres = 0.5)
  )

# show object
object_resized
```

Example 16 (r):
```r
# example genes 
example_genes <- 
  c(
    'INS', 'REG3A', 'TTR', 'GCG', 'GHRL', 'SST', 'VIP', 'PPY', 'CARTPT', 'REG1B', 
    'NPY', 'REG3G', 'ALDOB', 'PCSK1N', 'IAPP', 'IGKC', 'DKK4', 'CHGA', 'IGHA1', 
    'CPA3', 'PLA2G2A', 'GAL', 'RBP4', 'SLC30A8', 'HBA2'
    )

# example object using the resize options
object_resized <- 
  initiateSpataObjectVisiumHD(
    sample_name = "HumanPancreasHD", 
    directory_visium = "my/path/to/VisiumHD_folder", 
    square_res = "20um",
    genes = example_genes, 
    unload = FALSE, 
    resize_images = list(hires = 0.5, lowres = 0.5)
  )

# show object
object_resized
```

Example 17 (python):
```python
## An object of class SPATA2
## Sample: HumanPancreasHD 
## Size: 68558 x 25 (spots x molecules)
## Memory: 1.31 Gb
## Platform: VisiumHD (Resolution: 20um) 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 25
##  Matrices (1):
##  -counts (active)
## Registered images (2):
## - hires (3000x2984 px, loaded)
## - lowres (300x298.5 px, active, loaded)
## Meta variables (5): sample, square_exp, square_count, square_perc, tissue_section
```

Example 18 (python):
```python
## An object of class SPATA2
## Sample: HumanPancreasHD 
## Size: 68558 x 25 (spots x molecules)
## Memory: 1.31 Gb
## Platform: VisiumHD (Resolution: 20um) 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 25
##  Matrices (1):
##  -counts (active)
## Registered images (2):
## - hires (3000x2984 px, loaded)
## - lowres (300x298.5 px, active, loaded)
## Meta variables (5): sample, square_exp, square_count, square_perc, tissue_section
```

Example 19 (unknown):
```unknown
object_resized
```

Example 20 (unknown):
```unknown
plotImage()
```

Example 21 (unknown):
```unknown
# left plot
plotImage(object_resized, img_name = "lowres")

# right plot
plotImage(object_resized, img_name = "hires")
```

Example 22 (r):
```r
# left plot
plotImage(object_resized, img_name = "lowres")

# right plot
plotImage(object_resized, img_name = "hires")
```

Example 23 (r):
```r
# left plot
plotImage(object_resized, img_name = "lowres")

# right plot
plotImage(object_resized, img_name = "hires")
```

Example 24 (unknown):
```unknown
processImage()
```

Example 25 (unknown):
```unknown
identifyPixelContent()
```

Example 26 (unknown):
```unknown
identifyTissueOutline(..., method = "image")
```

Example 27 (unknown):
```unknown
# by default, the active image is always used
# you might need to adjust sigma, frgmt_threshold and other parameters to optimize results 
object <- identifyPixelContent(object, frgmt_threshold = c(0.01,0.05))

object <- identifyTissueOutline(object, method = "image")
```

Example 28 (r):
```r
# by default, the active image is always used
# you might need to adjust sigma, frgmt_threshold and other parameters to optimize results 
object <- identifyPixelContent(object, frgmt_threshold = c(0.01,0.05))

object <- identifyTissueOutline(object, method = "image")
```

Example 29 (r):
```r
# by default, the active image is always used
# you might need to adjust sigma, frgmt_threshold and other parameters to optimize results 
object <- identifyPixelContent(object, frgmt_threshold = c(0.01,0.05))

object <- identifyTissueOutline(object, method = "image")
```

Example 30 (unknown):
```unknown
identifyPixelContent()
```

Example 31 (unknown):
```unknown
plotImageMask()
```

Example 32 (unknown):
```unknown
plotPixelContent()
```

Example 33 (unknown):
```unknown
plotImageMask(object)

plotPixelContent(object, clrp = "jco")
```

Example 34 (r):
```r
plotImageMask(object)

plotPixelContent(object, clrp = "jco")
```

Example 35 (r):
```r
plotImageMask(object)

plotPixelContent(object, clrp = "jco")
```

Example 36 (unknown):
```unknown
identifyTissueOutline(..., method = "image")
```

Example 37 (unknown):
```unknown
outline = TRUE
```

Example 38 (unknown):
```unknown
plotImage()
```

Example 39 (unknown):
```unknown
# get colors of one of the known color palettes
cvec <- color_vector("jco")

# left plot
plotImage(object)

# right plot
plotImage(object, outline = TRUE, line_size = 1, line_color = cvec[1], fragments = cvec[2])
```

Example 40 (r):
```r
# get colors of one of the known color palettes
cvec <- color_vector("jco")

# left plot
plotImage(object)

# right plot
plotImage(object, outline = TRUE, line_size = 1, line_color = cvec[1], fragments = cvec[2])
```

Example 41 (r):
```r
# get colors of one of the known color palettes
cvec <- color_vector("jco")

# left plot
plotImage(object)

# right plot
plotImage(object, outline = TRUE, line_size = 1, line_color = cvec[1], fragments = cvec[2])
```

Example 42 (unknown):
```unknown
# left plot
plotImage(object, outline = TRUE, line_size = 1, line_color = cvec[1], fragments = cvec[2]) + 
  ggpLayerPoints(object, pt_clr = cvec[1], pt_alpha = 0.5, use_scattermore = T) + 
  ggpLayerFrameByImage(object) + 
  ggpLayerCaptureArea(object) 

# right plot
plotSurface(object, pt_clr = cvec[1], pt_alpha = 0.5) + 
  ggpLayerCaptureArea(object)
```

Example 43 (r):
```r
# left plot
plotImage(object, outline = TRUE, line_size = 1, line_color = cvec[1], fragments = cvec[2]) + 
  ggpLayerPoints(object, pt_clr = cvec[1], pt_alpha = 0.5, use_scattermore = T) + 
  ggpLayerFrameByImage(object) + 
  ggpLayerCaptureArea(object) 

# right plot
plotSurface(object, pt_clr = cvec[1], pt_alpha = 0.5) + 
  ggpLayerCaptureArea(object)
```

Example 44 (r):
```r
# left plot
plotImage(object, outline = TRUE, line_size = 1, line_color = cvec[1], fragments = cvec[2]) + 
  ggpLayerPoints(object, pt_clr = cvec[1], pt_alpha = 0.5, use_scattermore = T) + 
  ggpLayerFrameByImage(object) + 
  ggpLayerCaptureArea(object) 

# right plot
plotSurface(object, pt_clr = cvec[1], pt_alpha = 0.5) + 
  ggpLayerCaptureArea(object)
```

Example 45 (unknown):
```unknown
identifyTissueOutline(..., method = "obs")
```

Example 46 (unknown):
```unknown
# this is the default input for the visium platform and has already been 
# called in initiateSpataObjectVisiumHD(). 
# if the results do not satisfy you, you can run it over and over again with 
# different parameter inputs 
object <- identifyTissueOutline(object, method = "obs", eps = "20um", minPts = 3)

xrange <- c("9mm", "11mm")
yrange <- c("7mm", "9mm")

axes_layer <- ggpLayerAxesSI(object, breaks = str_c(c(3, 5, 7, 9, 11), "mm"))
rect_layer <- ggpLayerRect(object, xrange = xrange, yrange = yrange)

# left plot
plotSurface(object, color_by = "tissue_section") + 
  axes_layer +
  rect_layer

# right plot (zoomed in on rectangular)
plotSurface(object, color_by = "tissue_section", xrange = xrange, yrange = yrange) + 
  axes_layer + 
  legendNone()
```

Example 47 (r):
```r
# this is the default input for the visium platform and has already been 
# called in initiateSpataObjectVisiumHD(). 
# if the results do not satisfy you, you can run it over and over again with 
# different parameter inputs 
object <- identifyTissueOutline(object, method = "obs", eps = "20um", minPts = 3)

xrange <- c("9mm", "11mm")
yrange <- c("7mm", "9mm")

axes_layer <- ggpLayerAxesSI(object, breaks = str_c(c(3, 5, 7, 9, 11), "mm"))
rect_layer <- ggpLayerRect(object, xrange = xrange, yrange = yrange)

# left plot
plotSurface(object, color_by = "tissue_section") + 
  axes_layer +
  rect_layer

# right plot (zoomed in on rectangular)
plotSurface(object, color_by = "tissue_section", xrange = xrange, yrange = yrange) + 
  axes_layer + 
  legendNone()
```

Example 48 (r):
```r
# this is the default input for the visium platform and has already been 
# called in initiateSpataObjectVisiumHD(). 
# if the results do not satisfy you, you can run it over and over again with 
# different parameter inputs 
object <- identifyTissueOutline(object, method = "obs", eps = "20um", minPts = 3)

xrange <- c("9mm", "11mm")
yrange <- c("7mm", "9mm")

axes_layer <- ggpLayerAxesSI(object, breaks = str_c(c(3, 5, 7, 9, 11), "mm"))
rect_layer <- ggpLayerRect(object, xrange = xrange, yrange = yrange)

# left plot
plotSurface(object, color_by = "tissue_section") + 
  axes_layer +
  rect_layer

# right plot (zoomed in on rectangular)
plotSurface(object, color_by = "tissue_section", xrange = xrange, yrange = yrange) + 
  axes_layer + 
  legendNone()
```

Example 49 (unknown):
```unknown
min_section
```

Example 50 (unknown):
```unknown
identifyTissueOutline(..., method = 'image')
```

Example 51 (unknown):
```unknown
method = 'image'
```

Example 52 (unknown):
```unknown
method = c('image', 'obs')
```

Example 53 (unknown):
```unknown
identifySpatialOutliers()
```

Example 54 (unknown):
```unknown
getMetaDf()
```

Example 55 (unknown):
```unknown
addFeatures(..., overwrite = TRUE)
```

Example 56 (unknown):
```unknown
# min_section = 1% of all observations
min_section <- nObs(object)*0.01

min_section
## [1] 1065.74

# uses the results of identifyTissueOutline() to create a logical variable called sp_outlier
object <- identifySpatialOutliers(object, method = "obs", min_section = min_section)

plot_with_outliers <- plotSurface(object, color_by = "sp_outlier", clrp_adjust = c("TRUE" = "blue"))

# remove where sp_outlier == TRUE
object <- removeSpatialOutliers(object)

plot_without_outliers <- plotSurface(object, color_by = "sp_outlier")

# left plot
plot_with_outliers

# right plot
plot_without_outliers
```

Example 57 (r):
```r
# min_section = 1% of all observations
min_section <- nObs(object)*0.01

min_section
## [1] 1065.74

# uses the results of identifyTissueOutline() to create a logical variable called sp_outlier
object <- identifySpatialOutliers(object, method = "obs", min_section = min_section)

plot_with_outliers <- plotSurface(object, color_by = "sp_outlier", clrp_adjust = c("TRUE" = "blue"))

# remove where sp_outlier == TRUE
object <- removeSpatialOutliers(object)

plot_without_outliers <- plotSurface(object, color_by = "sp_outlier")

# left plot
plot_with_outliers

# right plot
plot_without_outliers
```

Example 58 (r):
```r
# min_section = 1% of all observations
min_section <- nObs(object)*0.01

min_section
## [1] 1065.74

# uses the results of identifyTissueOutline() to create a logical variable called sp_outlier
object <- identifySpatialOutliers(object, method = "obs", min_section = min_section)

plot_with_outliers <- plotSurface(object, color_by = "sp_outlier", clrp_adjust = c("TRUE" = "blue"))

# remove where sp_outlier == TRUE
object <- removeSpatialOutliers(object)

plot_without_outliers <- plotSurface(object, color_by = "sp_outlier")

# left plot
plot_with_outliers

# right plot
plot_without_outliers
```

Example 59 (unknown):
```unknown
removeGenesStress()
```

Example 60 (unknown):
```unknown
removeGenesZeroCounts()
```

Example 61 (unknown):
```unknown
removeGenes()
```

Example 62 (unknown):
```unknown
# before
nGenes(object)
## [1] 18085

# removes stress genes
object <- removeGenesStress(object)

# removes genes that were not detected in any of the observations
object <- removeGenesZeroCounts(object)

# afterwards
nGenes(object)
## [1] 18044
```

Example 63 (r):
```r
# before
nGenes(object)
## [1] 18085

# removes stress genes
object <- removeGenesStress(object)

# removes genes that were not detected in any of the observations
object <- removeGenesZeroCounts(object)

# afterwards
nGenes(object)
## [1] 18044
```

Example 64 (r):
```r
# before
nGenes(object)
## [1] 18085

# removes stress genes
object <- removeGenesStress(object)

# removes genes that were not detected in any of the observations
object <- removeGenesZeroCounts(object)

# afterwards
nGenes(object)
## [1] 18044
```

Example 65 (unknown):
```unknown
removeObsZeroCounts()
```

Example 66 (unknown):
```unknown
# before
nObs(object)
## [1] 106360

# check for and remove observations with zero counts
object <- removeObsZeroCounts(object)

# afterwards 
nObs(object)
## [1] 106360
```

Example 67 (r):
```r
# before
nObs(object)
## [1] 106360

# check for and remove observations with zero counts
object <- removeObsZeroCounts(object)

# afterwards 
nObs(object)
## [1] 106360
```

Example 68 (r):
```r
# before
nObs(object)
## [1] 106360

# check for and remove observations with zero counts
object <- removeObsZeroCounts(object)

# afterwards 
nObs(object)
## [1] 106360
```

Example 69 (unknown):
```unknown
object <- computeMetaFeatures(object)

# plot left
plotSurface(object, color_by = "n_counts_gene")

# plot right
plotSurface(object, color_by = "n_distinct_gene")
```

Example 70 (r):
```r
object <- computeMetaFeatures(object)

# plot left
plotSurface(object, color_by = "n_counts_gene")

# plot right
plotSurface(object, color_by = "n_distinct_gene")
```

Example 71 (r):
```r
object <- computeMetaFeatures(object)

# plot left
plotSurface(object, color_by = "n_counts_gene")

# plot right
plotSurface(object, color_by = "n_distinct_gene")
```

Example 72 (unknown):
```unknown
normalizeCounts()
```

Example 73 (unknown):
```unknown
Seurat::NormalizeData()
```

Example 74 (unknown):
```unknown
normalizeCounts()
```

Example 75 (unknown):
```unknown
addProcessedMatrix()
```

Example 76 (unknown):
```unknown
activateMatrix()
```

Example 77 (unknown):
```unknown
normalizeCounts()
```

Example 78 (unknown):
```unknown
# obtain matrix names prior to normalization
getMatrixNames(object)
## [1] "counts"

plot_with_raw_counts <- 
  plotSurface(object, color_by = "INS",  pt_clrsp = "Reds 3") + labs(color = "INS\n(Counts)")

# create log normalized matrix
object <- normalizeCounts(object, method = "LogNormalize")

# obtain matrix names after normalization
getMatrixNames(object)
## [1] "counts"       "LogNormalize"

# check active matrix
activeMatrix(object)
## [1] "LogNormalize"

# uses the processed matrix LogNormalize
# use alpha_by to scale transparency to INS as well
plot_with_proc_data <- 
  plotSurface(object, color_by = "INS", alpha_by = "INS", pt_clrsp = "Reds 3") + labs(color = "INS\n(logNorm)") 

# left plot
plot_with_raw_counts

# right plot
plot_with_proc_data
```

Example 79 (r):
```r
# obtain matrix names prior to normalization
getMatrixNames(object)
## [1] "counts"

plot_with_raw_counts <- 
  plotSurface(object, color_by = "INS",  pt_clrsp = "Reds 3") + labs(color = "INS\n(Counts)")

# create log normalized matrix
object <- normalizeCounts(object, method = "LogNormalize")

# obtain matrix names after normalization
getMatrixNames(object)
## [1] "counts"       "LogNormalize"

# check active matrix
activeMatrix(object)
## [1] "LogNormalize"

# uses the processed matrix LogNormalize
# use alpha_by to scale transparency to INS as well
plot_with_proc_data <- 
  plotSurface(object, color_by = "INS", alpha_by = "INS", pt_clrsp = "Reds 3") + labs(color = "INS\n(logNorm)") 

# left plot
plot_with_raw_counts

# right plot
plot_with_proc_data
```

Example 80 (r):
```r
# obtain matrix names prior to normalization
getMatrixNames(object)
## [1] "counts"

plot_with_raw_counts <- 
  plotSurface(object, color_by = "INS",  pt_clrsp = "Reds 3") + labs(color = "INS\n(Counts)")

# create log normalized matrix
object <- normalizeCounts(object, method = "LogNormalize")

# obtain matrix names after normalization
getMatrixNames(object)
## [1] "counts"       "LogNormalize"

# check active matrix
activeMatrix(object)
## [1] "LogNormalize"

# uses the processed matrix LogNormalize
# use alpha_by to scale transparency to INS as well
plot_with_proc_data <- 
  plotSurface(object, color_by = "INS", alpha_by = "INS", pt_clrsp = "Reds 3") + labs(color = "INS\n(logNorm)") 

# left plot
plot_with_raw_counts

# right plot
plot_with_proc_data
```

Example 81 (unknown):
```unknown
# identifies molecules of high variability in the default assay (= gene)
object <- identifyVariableMolecules(object, method = "vst", n_mol = 2500)

var_mols <- getVariableMolecules(object, method = "vst")

str(var_mols)
```

Example 82 (r):
```r
# identifies molecules of high variability in the default assay (= gene)
object <- identifyVariableMolecules(object, method = "vst", n_mol = 2500)

var_mols <- getVariableMolecules(object, method = "vst")

str(var_mols)
```

Example 83 (r):
```r
# identifies molecules of high variability in the default assay (= gene)
object <- identifyVariableMolecules(object, method = "vst", n_mol = 2500)

var_mols <- getVariableMolecules(object, method = "vst")

str(var_mols)
```

Example 84 (unknown):
```unknown
##  chr [1:2500] "INS" "REG3A" "TTR" "GCG" "GHRL" "SST" "VIP" "PPY" "CARTPT" ...
```

Example 85 (unknown):
```unknown
##  chr [1:2500] "INS" "REG3A" "TTR" "GCG" "GHRL" "SST" "VIP" "PPY" "CARTPT" ...
```

Example 86 (unknown):
```unknown
# example plots
plotSurfaceComparison(object, color_by = var_mols[1:6], pt_clrsp = "Reds 3",  alpha_by = TRUE, nrow = 2)
```

Example 87 (r):
```r
# example plots
plotSurfaceComparison(object, color_by = var_mols[1:6], pt_clrsp = "Reds 3",  alpha_by = TRUE, nrow = 2)
```

Example 88 (r):
```r
# example plots
plotSurfaceComparison(object, color_by = var_mols[1:6], pt_clrsp = "Reds 3",  alpha_by = TRUE, nrow = 2)
```

Example 89 (python):
```python
# load package
library(SPATAData)

# filter for samples from platform VisiumHD
sourceDataFrame(platform == "VisiumHD")
```

Example 90 (r):
```r
# load package
library(SPATAData)

# filter for samples from platform VisiumHD
sourceDataFrame(platform == "VisiumHD")
```

Example 91 (r):
```r
# load package
library(SPATAData)

# filter for samples from platform VisiumHD
sourceDataFrame(platform == "VisiumHD")
```

Example 92 (unknown):
```unknown
## # A tibble: 2 × 18
##   sample_name      donor_species institution lm_source           organ pathology
##   <chr>            <chr>         <chr>       <dttm>              <chr> <chr>    
## 1 HumanLungCancer… Homo sapiens  10X Genomi… 2024-08-04 22:03:33 Lung  tumor    
## 2 HumanPancreasHD  Homo sapiens  10X Genomi… 2024-08-04 22:03:33 Panc… NA       
## # ℹ 12 more variables: platform <chr>, source <chr>, web_link <chr>,
## #   mean_counts <dbl>, median_counts <dbl>, modality_gene <lgl>,
## #   modality_metabolite <lgl>, modality_protein <lgl>, n_obs <int>,
## #   n_tissue_sections <int>, obs_unit <chr>, obj_size <lbstr_by>
```

Example 93 (unknown):
```unknown
## # A tibble: 2 × 18
##   sample_name      donor_species institution lm_source           organ pathology
##   <chr>            <chr>         <chr>       <dttm>              <chr> <chr>    
## 1 HumanLungCancer… Homo sapiens  10X Genomi… 2024-08-04 22:03:33 Lung  tumor    
## 2 HumanPancreasHD  Homo sapiens  10X Genomi… 2024-08-04 22:03:33 Panc… NA       
## # ℹ 12 more variables: platform <chr>, source <chr>, web_link <chr>,
## #   mean_counts <dbl>, median_counts <dbl>, modality_gene <lgl>,
## #   modality_metabolite <lgl>, modality_protein <lgl>, n_obs <int>,
## #   n_tissue_sections <int>, obs_unit <chr>, obj_size <lbstr_by>
```

---

## Load example SPATA2 object — loadExampleObject • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/reference/loadExampleObject.html

**Contents:**
- Load example SPATA2 object
- Arguments
- Value
- Details
- Examples
- Contents

Loads a diet example SPATA2 object.

Character value. One of c("UKF275T", "UKF313T", "UKF269T", "LMU_MIC").

Logical value. If TRUE, the object is processed via:

identifyTissueOutline()

identifySpatialOutliers()

removeSpatialOutliers()

computeMetaFeatures()

using their default setup (in this precise order).

Logical value. If TRUE, adds some meta features like clustering, histological segmentation or copy number variation results to the meta data.frame that has been computed prior to reducing the object to the example version.

Logical. If TRUE, informative messages regarding the computational progress will be printed.

(Warning messages will always be printed.)

A reduced diet object of class SPATA2.

The example objects only contain a subsetted count matrix. If you want to work with the complete data sets, use downloadSpataObject().

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
loadExampleObject.Rd
```

Example 2 (unknown):
```unknown
loadExampleObject(sample_name, process = FALSE, meta = FALSE, verbose = TRUE)
```

Example 3 (r):
```r
loadExampleObject(sample_name, process = FALSE, meta = FALSE, verbose = TRUE)
```

Example 4 (r):
```r
loadExampleObject(sample_name, process = FALSE, meta = FALSE, verbose = TRUE)
```

Example 5 (unknown):
```unknown
c("UKF275T", "UKF313T", "UKF269T", "LMU_MIC")
```

Example 6 (unknown):
```unknown
identifyTissueOutline()
```

Example 7 (unknown):
```unknown
identifySpatialOutliers()
```

Example 8 (unknown):
```unknown
removeSpatialOutliers()
```

Example 9 (unknown):
```unknown
normalizeCounts()
```

Example 10 (unknown):
```unknown
computeMetaFeatures()
```

Example 11 (unknown):
```unknown
downloadSpataObject()
```

Example 12 (unknown):
```unknown
library(SPATA2)

# simply load
object <- loadExampleObject(sample_name = "UKF269T")

# load, process and add some meta data
object_proc <- loadExampleObject(sample_name = "UKF269T", process = TRUE, meta = TRUE)

getMatrixNames(object)
getMatrixNames(object_proc)

plotSurface(object, color_by = "histology") # fails
plotSurface(object_proc, color_by = "histology")
```

Example 13 (r):
```r
library(SPATA2)

# simply load
object <- loadExampleObject(sample_name = "UKF269T")

# load, process and add some meta data
object_proc <- loadExampleObject(sample_name = "UKF269T", process = TRUE, meta = TRUE)

getMatrixNames(object)
getMatrixNames(object_proc)

plotSurface(object, color_by = "histology") # fails
plotSurface(object_proc, color_by = "histology")
```

Example 14 (r):
```r
library(SPATA2)

# simply load
object <- loadExampleObject(sample_name = "UKF269T")

# load, process and add some meta data
object_proc <- loadExampleObject(sample_name = "UKF269T", process = TRUE, meta = TRUE)

getMatrixNames(object)
getMatrixNames(object_proc)

plotSurface(object, color_by = "histology") # fails
plotSurface(object_proc, color_by = "histology")
```

---

## Molecular Variables • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/molecular-variables.html

**Contents:**
- Molecular Variables
  - 1. Introduction
- 2. Molecule names
- 3. Molecular signatures
  - 3.1 Extract molecular signature names
  - 3.2 Add molecular signatures
  - 3.3 Signature content
- 4. Multiple assays
- 5. Conclusion

Molecular variables are those that are directly linked to molecular expression data of the SPATA2 object, like gene expression or gene sets. The concept of genes and gene sets has been embedded in a broader framework of molecular data since spatial multi-omic studies do not only include gene expression but also proteins or metabolites. Developed initially for the Visium platform, which focuses on spatial gene expression, SPATA2 aims to evolve to support the analysis of various molecular data types. Hence, we introduce the term molecular modalities to refer to the different types of molecular data that can be analyzed within the SPATA2 package.

In SPATA2, the concept of molecular modalities is crucial as it ensures that specific functions and analyses are applied correctly based on the type of molecular data. While you can always specifiy your own modality, the package recognizes three primary molecular modalities:

These modalities are essential for performing specific functions as well as dealing with molecular signatures - sets of molecules (such as genes or proteins) that are associated with specific biological states, processes, or conditions. This tutorial guides you through how to work with SPATA2 functions that adress this concept.

Whether you are analyzing transcriptomic, proteomic or metabolomic data your assays will feature counts of molecules (mRNA transcripts, proteins or metabolites). The names of these molecules that are stored in the molecular assays of your SPATA2 object can be extracted as character vectors using either getMolecules() with the argument assay_name specified (defaults to the active assay, not relevant if there exists only one assay in the object) or with “wrapper-functions” getGenes(), getProteins() and getMetabolites() depending on the molecular modality of the assay(s) in your SPATA2 object.

Using getProteins() on a SPATA2 object that does not contain an assay of molecular modality protein will fail.

Since we only have gene expression data stored in the example object, we can stick to the getGenes() wrapper. Note, that you can not only use this function to extract the rownames of the count matrix of the respective assay. You can also use it to subset the genes by molecular signatures (see section on molecular signatures for more information).

The same concept applies to members of the getMolecules() family of functions: getMetabolites() and getProteins().

In SPATA2, a molecular signature is represented as a vector in a named list, where the character values are the molecules of which the signature consists. Included in the package is a list named signatures, with corresponding slots signatures$gene, signatures$protein, and signatures$metabolite. This list is where default signatures are stored for the respective data modality. Depending on how the SPATA2 object is initiated, the created molecular assays already contain the respective signatures in the signatures slot. The scores of the signatures are computed upon extraction or upon usage for computation and visualization using the active data matrix of the respective assay.

To obtain the names of the signatures that are currently stored, use getSignatureNames() or it’s wrappers: getGeneSets(), getProteinSets() and getMetaboliteSets() depending on the molecular modality of interest.

The code chunk above exemplifies how you can subset the extracted signatures by class. In SPATA2, a signature name consists of two parts:

class _ biological function

For instance, the gene set HM_HYPOXIA is of class HM (short for Hallmark) and contains genes associated with increased presence of or response to hypoxic circumstances. The class indicates the source from where the signature derives and is separated from the biological function part with the first _. Underscores afterwards are ignored and interpreted as part of the biological function, as in RCTM_TCR_SIGNALING (class: RCTM; biological function: TCR_SIGNALING).

To add a molecular signature, or gene set, to a SPATA2 object (for example, the UKF269T object with its gene expression assay), you can use the addSignature() or its modality specific functions like addGeneSet(). The class argument defaults to ‘UD’ (short for user defined), indicating that the signature was added by the user. While in this example the class argument is explicitly specified, it is not necessary to do so, since it is the default. You can provide different input for this argument if you want to categorize your individually added molecular signatures into different classes for easier extraction and organization.

Note that there is a difference between the two ways to obtain molecule names of specific signatures. The function getGenes() primarily refers to the gene names in the count matrix. It extracts all gene names and then subsets them based on the input for the signatures argument, if provided. This method is useful when you need to work with the actual genes present in your count matrix. The function getGeneSet() extracts the genes of a gene set directly. This is particularly important if the gene set of interest contains genes that are not found in the count matrix because they were removed during processing or did not exist in the count matrix in the first place.

Note, that genes_directly contains more genes, because it also includes genes that are not present in the data set.

As an example we can download a SPATA2 object hat has been created with a dataset that contains both gene- and protein expression.

The assays are of modality gene and protein.

Note that gene names and protein names can be equal. For SPATA2 to differentiate between them they must be named differently. When created with initiateSpataObjectVisium(), protein names are forced into lower case.

This allows to refer to either gene or protein more conveniently and unambiguously.

If you want to extract data matrices, you can rely on the activeAssay() system. Alternatively, you can always specify the assay of interest with the argument assay_name.

For all functions presented in this tutorial, there exists a general function as well as wrappers for specific modalities. The general function always works but requires specifying the assay of interest with the argument assay_name.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
molecular-variables.Rmd
```

Example 2 (unknown):
```unknown
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject("UKF269T", process = TRUE)

show(object_t269)
```

Example 3 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject("UKF269T", process = TRUE)

show(object_t269)
```

Example 4 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t269 <- loadExampleObject("UKF269T", process = TRUE)

show(object_t269)
```

Example 5 (unknown):
```unknown
show(object_t269)
```

Example 6 (r):
```r
show(object_t269)
```

Example 7 (r):
```r
show(object_t269)
```

Example 8 (python):
```python
## An object of class SPATA2
## Sample: UKF269T_diet 
## Size: 3213 x 15000 (spots x molecules)
## Memory: 192.59 Mb
## Platform: VisiumSmall 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 15000
##  Matrices (2):
##  -counts
##  -LogNormalize (active)
## Registered images (1):
## - lowres (582x600 px, active, loaded)
## Meta variables (6): sample, sp_outlier, tissue_section, n_counts_gene, n_distinct_gene, avg_cpm_gene
## Spatial Trajectories: horizontal_mid
```

Example 9 (python):
```python
## An object of class SPATA2
## Sample: UKF269T_diet 
## Size: 3213 x 15000 (spots x molecules)
## Memory: 192.59 Mb
## Platform: VisiumSmall 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 15000
##  Matrices (2):
##  -counts
##  -LogNormalize (active)
## Registered images (1):
## - lowres (582x600 px, active, loaded)
## Meta variables (6): sample, sp_outlier, tissue_section, n_counts_gene, n_distinct_gene, avg_cpm_gene
## Spatial Trajectories: horizontal_mid
```

Example 10 (unknown):
```unknown
modality = 'gene'
```

Example 11 (unknown):
```unknown
modality = 'protein'
```

Example 12 (unknown):
```unknown
modality = 'metabolite'
```

Example 13 (unknown):
```unknown
getMolecules()
```

Example 14 (unknown):
```unknown
getProteins()
```

Example 15 (unknown):
```unknown
getMetabolites()
```

Example 16 (unknown):
```unknown
# contains only one assay (molecular modality: gene)
getAssayNames(object_t269)
```

Example 17 (r):
```r
# contains only one assay (molecular modality: gene)
getAssayNames(object_t269)
```

Example 18 (r):
```r
# contains only one assay (molecular modality: gene)
getAssayNames(object_t269)
```

Example 19 (unknown):
```unknown
## [1] "gene"
```

Example 20 (unknown):
```unknown
## [1] "gene"
```

Example 21 (unknown):
```unknown
activeAssay(object_t269)
```

Example 22 (r):
```r
activeAssay(object_t269)
```

Example 23 (r):
```r
activeAssay(object_t269)
```

Example 24 (unknown):
```unknown
## [1] "gene"
```

Example 25 (unknown):
```unknown
## [1] "gene"
```

Example 26 (unknown):
```unknown
# use the wrapper function
genes <- getGenes(object_t269)

str(genes)
```

Example 27 (r):
```r
# use the wrapper function
genes <- getGenes(object_t269)

str(genes)
```

Example 28 (r):
```r
# use the wrapper function
genes <- getGenes(object_t269)

str(genes)
```

Example 29 (unknown):
```unknown
##  chr [1:15000] "AL669831.5" "FAM87B" "FAM41C" "AL645608.1" "KLHL17" "PERM1" ...
```

Example 30 (unknown):
```unknown
##  chr [1:15000] "AL669831.5" "FAM87B" "FAM41C" "AL645608.1" "KLHL17" "PERM1" ...
```

Example 31 (unknown):
```unknown
# getMolecules() works, too
genes <- getMolecules(object_t269, assay_name = "gene")

str(genes)
```

Example 32 (r):
```r
# getMolecules() works, too
genes <- getMolecules(object_t269, assay_name = "gene")

str(genes)
```

Example 33 (r):
```r
# getMolecules() works, too
genes <- getMolecules(object_t269, assay_name = "gene")

str(genes)
```

Example 34 (unknown):
```unknown
##  chr [1:15000] "AL669831.5" "FAM87B" "FAM41C" "AL645608.1" "KLHL17" "PERM1" ...
```

Example 35 (unknown):
```unknown
##  chr [1:15000] "AL669831.5" "FAM87B" "FAM41C" "AL645608.1" "KLHL17" "PERM1" ...
```

Example 36 (unknown):
```unknown
getProteins()
```

Example 37 (unknown):
```unknown
containsModality(object_t269, modality = "protein")
```

Example 38 (r):
```r
containsModality(object_t269, modality = "protein")
```

Example 39 (r):
```r
containsModality(object_t269, modality = "protein")
```

Example 40 (unknown):
```unknown
## [1] FALSE
```

Example 41 (unknown):
```unknown
## [1] FALSE
```

Example 42 (javascript):
```javascript
tryCatch(
  expr = { getProteins(object_t269) },
  error = function(error){ message(error$message)}
  )
```

Example 43 (r):
```r
tryCatch(
  expr = { getProteins(object_t269) },
  error = function(error){ message(error$message)}
  )
```

Example 44 (r):
```r
tryCatch(
  expr = { getProteins(object_t269) },
  error = function(error){ message(error$message)}
  )
```

Example 45 (unknown):
```unknown
## error in evaluating the argument 'object' in selecting a method for function 'getCountMatrix': This SPATA2 object does not contain an assay of molecular modality 'protein'.
```

Example 46 (unknown):
```unknown
## error in evaluating the argument 'object' in selecting a method for function 'getCountMatrix': This SPATA2 object does not contain an assay of molecular modality 'protein'.
```

Example 47 (unknown):
```unknown
## using signatures argument
# character vector of molecules of specific signatures (simplify defaults to TRUE)
synapse_genes <- getGenes(object_t269, signatures = "CC.GO_SYNAPSE")

str(synapse_genes)
```

Example 48 (r):
```r
## using signatures argument
# character vector of molecules of specific signatures (simplify defaults to TRUE)
synapse_genes <- getGenes(object_t269, signatures = "CC.GO_SYNAPSE")

str(synapse_genes)
```

Example 49 (r):
```r
## using signatures argument
# character vector of molecules of specific signatures (simplify defaults to TRUE)
synapse_genes <- getGenes(object_t269, signatures = "CC.GO_SYNAPSE")

str(synapse_genes)
```

Example 50 (unknown):
```unknown
##  chr [1:744] "CDH2" "GJC1" "CDH8" "CDH9" "CDH10" "GPC6" "USH1C" "CDH11" ...
```

Example 51 (unknown):
```unknown
##  chr [1:744] "CDH2" "GJC1" "CDH8" "CDH9" "CDH10" "GPC6" "USH1C" "CDH11" ...
```

Example 52 (unknown):
```unknown
plotSurfaceComparison(object_t269, color_by = tail(synapse_genes, 9))
```

Example 53 (r):
```r
plotSurfaceComparison(object_t269, color_by = tail(synapse_genes, 9))
```

Example 54 (r):
```r
plotSurfaceComparison(object_t269, color_by = tail(synapse_genes, 9))
```

Example 55 (unknown):
```unknown
# list of gene sets
tcr_gs <- c("RCTM_TCR_SIGNALING", "RCTM_DOWNSTREAM_TCR_SIGNALING")

# simplify = TRUE (default) merges the output to a character vector of unique names
tcr_genes_vec <- getGenes(object_t269, signatures = tcr_gs, simplify = TRUE)

str(tcr_genes_vec)
```

Example 56 (r):
```r
# list of gene sets
tcr_gs <- c("RCTM_TCR_SIGNALING", "RCTM_DOWNSTREAM_TCR_SIGNALING")

# simplify = TRUE (default) merges the output to a character vector of unique names
tcr_genes_vec <- getGenes(object_t269, signatures = tcr_gs, simplify = TRUE)

str(tcr_genes_vec)
```

Example 57 (r):
```r
# list of gene sets
tcr_gs <- c("RCTM_TCR_SIGNALING", "RCTM_DOWNSTREAM_TCR_SIGNALING")

# simplify = TRUE (default) merges the output to a character vector of unique names
tcr_genes_vec <- getGenes(object_t269, signatures = tcr_gs, simplify = TRUE)

str(tcr_genes_vec)
```

Example 58 (unknown):
```unknown
##  chr [1:101] "PSMB1" "CD4" "WAS" "PSMA4" "LCP2" "TAB2" "UBE2D1" "PAG1" ...
```

Example 59 (unknown):
```unknown
##  chr [1:101] "PSMB1" "CD4" "WAS" "PSMA4" "LCP2" "TAB2" "UBE2D1" "PAG1" ...
```

Example 60 (unknown):
```unknown
# simplify = FALSE returns a list
tcr_genes_lst <- getGenes(object_t269, signatures = tcr_gs, simplify = FALSE)

str(tcr_genes_lst)
```

Example 61 (r):
```r
# simplify = FALSE returns a list
tcr_genes_lst <- getGenes(object_t269, signatures = tcr_gs, simplify = FALSE)

str(tcr_genes_lst)
```

Example 62 (r):
```r
# simplify = FALSE returns a list
tcr_genes_lst <- getGenes(object_t269, signatures = tcr_gs, simplify = FALSE)

str(tcr_genes_lst)
```

Example 63 (unknown):
```unknown
## List of 2
##  $ RCTM_TCR_SIGNALING           : chr [1:58] "PSMB1" "CD4" "WAS" "PSMA4" ...
##  $ RCTM_DOWNSTREAM_TCR_SIGNALING: chr [1:43] "PSMB1" "CD4" "PSMA4" "TAB2" ...
```

Example 64 (unknown):
```unknown
## List of 2
##  $ RCTM_TCR_SIGNALING           : chr [1:58] "PSMB1" "CD4" "WAS" "PSMA4" ...
##  $ RCTM_DOWNSTREAM_TCR_SIGNALING: chr [1:43] "PSMB1" "CD4" "PSMA4" "TAB2" ...
```

Example 65 (unknown):
```unknown
lapply(tcr_genes_lst, head)
```

Example 66 (r):
```r
lapply(tcr_genes_lst, head)
```

Example 67 (r):
```r
lapply(tcr_genes_lst, head)
```

Example 68 (unknown):
```unknown
## $RCTM_TCR_SIGNALING
## [1] "PSMB1" "CD4"   "WAS"   "PSMA4" "LCP2"  "TAB2" 
## 
## $RCTM_DOWNSTREAM_TCR_SIGNALING
## [1] "PSMB1"  "CD4"    "PSMA4"  "TAB2"   "UBE2D1" "PSME1"
```

Example 69 (unknown):
```unknown
## $RCTM_TCR_SIGNALING
## [1] "PSMB1" "CD4"   "WAS"   "PSMA4" "LCP2"  "TAB2" 
## 
## $RCTM_DOWNSTREAM_TCR_SIGNALING
## [1] "PSMB1"  "CD4"    "PSMA4"  "TAB2"   "UBE2D1" "PSME1"
```

Example 70 (unknown):
```unknown
getMolecules()
```

Example 71 (unknown):
```unknown
getMetabolites()
```

Example 72 (unknown):
```unknown
getProteins()
```

Example 73 (unknown):
```unknown
signatures$gene
```

Example 74 (unknown):
```unknown
signatures$protein
```

Example 75 (unknown):
```unknown
signatures$metabolite
```

Example 76 (unknown):
```unknown
getSignatureNames()
```

Example 77 (unknown):
```unknown
getGeneSets()
```

Example 78 (unknown):
```unknown
getProteinSets()
```

Example 79 (unknown):
```unknown
getMetaboliteSets()
```

Example 80 (unknown):
```unknown
## extraction
# opt 1
all_signatures <- getSignatureNames(object_t269, assay_name = "gene")

str(all_signatures)
```

Example 81 (r):
```r
## extraction
# opt 1
all_signatures <- getSignatureNames(object_t269, assay_name = "gene")

str(all_signatures)
```

Example 82 (r):
```r
## extraction
# opt 1
all_signatures <- getSignatureNames(object_t269, assay_name = "gene")

str(all_signatures)
```

Example 83 (unknown):
```unknown
##  chr [1:11654] "BC_41BB_PATHWAY" "BC_ACE2_PATHWAY" ...
```

Example 84 (unknown):
```unknown
##  chr [1:11654] "BC_41BB_PATHWAY" "BC_ACE2_PATHWAY" ...
```

Example 85 (python):
```python
# whether you specify assay_name or not does not make a difference since
# the object only contains one assay
hallmark_signatures <- getSignatureNames(object_t269, class = "HM")

str(hallmark_signatures)
```

Example 86 (r):
```r
# whether you specify assay_name or not does not make a difference since
# the object only contains one assay
hallmark_signatures <- getSignatureNames(object_t269, class = "HM")

str(hallmark_signatures)
```

Example 87 (r):
```r
# whether you specify assay_name or not does not make a difference since
# the object only contains one assay
hallmark_signatures <- getSignatureNames(object_t269, class = "HM")

str(hallmark_signatures)
```

Example 88 (unknown):
```unknown
##  chr [1:50] "HM_ADIPOGENESIS" "HM_ALLOGRAFT_REJECTION" ...
```

Example 89 (unknown):
```unknown
##  chr [1:50] "HM_ADIPOGENESIS" "HM_ALLOGRAFT_REJECTION" ...
```

Example 90 (unknown):
```unknown
addSignature()
```

Example 91 (unknown):
```unknown
addGeneSet()
```

Example 92 (python):
```python
# example genes of an hypothetical gene signature (gene set)
genes <-
 c('CYFIP1', 'SLC16A3', 'AKAP5', 'ADCY8', 'CALB2', 'GRIN1', 'NLGN4X', 'NLGN1',
   'ITGA3', 'NLGN4Y', 'ELFN1', 'BSN', 'CNTN6', 'PDE4B', 'DGKI', 'LRRTM2', 'LRRTM1',
   'SRPX2', 'SHANK1', 'SLC17A7')

# both, opt1 and opt2, have the same effect (addSignature() just allows to specify the
# assay of interest, which is fixed to 'gene' for addGeneSet()).
# opt1
object_t269 <- addSignature(object_t269, class = "UD", name = "EXCITATORY_SYNAPSE", molecules = genes)

# opt2
# object <- addGeneSet(object, name = "EXCITATORY_SYNAPSE", class = "HM", genes = genes)

gs <- "UD_EXCITATORY_SYNAPSE"

# extract genes of signature
getGenes(object_t269, signatures = gs)
```

Example 93 (r):
```r
# example genes of an hypothetical gene signature (gene set)
genes <-
 c('CYFIP1', 'SLC16A3', 'AKAP5', 'ADCY8', 'CALB2', 'GRIN1', 'NLGN4X', 'NLGN1',
   'ITGA3', 'NLGN4Y', 'ELFN1', 'BSN', 'CNTN6', 'PDE4B', 'DGKI', 'LRRTM2', 'LRRTM1',
   'SRPX2', 'SHANK1', 'SLC17A7')

# both, opt1 and opt2, have the same effect (addSignature() just allows to specify the
# assay of interest, which is fixed to 'gene' for addGeneSet()).
# opt1
object_t269 <- addSignature(object_t269, class = "UD", name = "EXCITATORY_SYNAPSE", molecules = genes)

# opt2
# object <- addGeneSet(object, name = "EXCITATORY_SYNAPSE", class = "HM", genes = genes)

gs <- "UD_EXCITATORY_SYNAPSE"

# extract genes of signature
getGenes(object_t269, signatures = gs)
```

Example 94 (r):
```r
# example genes of an hypothetical gene signature (gene set)
genes <-
 c('CYFIP1', 'SLC16A3', 'AKAP5', 'ADCY8', 'CALB2', 'GRIN1', 'NLGN4X', 'NLGN1',
   'ITGA3', 'NLGN4Y', 'ELFN1', 'BSN', 'CNTN6', 'PDE4B', 'DGKI', 'LRRTM2', 'LRRTM1',
   'SRPX2', 'SHANK1', 'SLC17A7')

# both, opt1 and opt2, have the same effect (addSignature() just allows to specify the
# assay of interest, which is fixed to 'gene' for addGeneSet()).
# opt1
object_t269 <- addSignature(object_t269, class = "UD", name = "EXCITATORY_SYNAPSE", molecules = genes)

# opt2
# object <- addGeneSet(object, name = "EXCITATORY_SYNAPSE", class = "HM", genes = genes)

gs <- "UD_EXCITATORY_SYNAPSE"

# extract genes of signature
getGenes(object_t269, signatures = gs)
```

Example 95 (unknown):
```unknown
##  [1] "CYFIP1"  "SLC16A3" "AKAP5"   "ADCY8"   "CALB2"   "GRIN1"   "NLGN4X" 
##  [8] "NLGN1"   "ITGA3"   "NLGN4Y"  "ELFN1"   "BSN"     "CNTN6"   "PDE4B"  
## [15] "DGKI"    "LRRTM2"  "LRRTM1"  "SRPX2"   "SHANK1"  "SLC17A7"
```

Example 96 (unknown):
```unknown
##  [1] "CYFIP1"  "SLC16A3" "AKAP5"   "ADCY8"   "CALB2"   "GRIN1"   "NLGN4X" 
##  [8] "NLGN1"   "ITGA3"   "NLGN4Y"  "ELFN1"   "BSN"     "CNTN6"   "PDE4B"  
## [15] "DGKI"    "LRRTM2"  "LRRTM1"  "SRPX2"   "SHANK1"  "SLC17A7"
```

Example 97 (unknown):
```unknown
# visualize signature expression
plotSurface(object_t269, color_by = gs)
```

Example 98 (r):
```r
# visualize signature expression
plotSurface(object_t269, color_by = gs)
```

Example 99 (r):
```r
# visualize signature expression
plotSurface(object_t269, color_by = gs)
```

Example 100 (unknown):
```unknown
getGeneSet()
```

Example 101 (unknown):
```unknown
# extracts genes for which data exist in the SPATA2 object
# that are part of the HM_HYPOXIA gene set
genes_from_mtr <- getGenes(object_t269, signature = "HM_HYPOXIA")

str(genes_from_mtr)
```

Example 102 (r):
```r
# extracts genes for which data exist in the SPATA2 object
# that are part of the HM_HYPOXIA gene set
genes_from_mtr <- getGenes(object_t269, signature = "HM_HYPOXIA")

str(genes_from_mtr)
```

Example 103 (r):
```r
# extracts genes for which data exist in the SPATA2 object
# that are part of the HM_HYPOXIA gene set
genes_from_mtr <- getGenes(object_t269, signature = "HM_HYPOXIA")

str(genes_from_mtr)
```

Example 104 (unknown):
```unknown
##  chr [1:121] "GBE1" "ENO2" "HK2" "SLC2A1" "P4HA1" "ADM" "P4HA2" "PFKFB3" ...
```

Example 105 (unknown):
```unknown
##  chr [1:121] "GBE1" "ENO2" "HK2" "SLC2A1" "P4HA1" "ADM" "P4HA2" "PFKFB3" ...
```

Example 106 (unknown):
```unknown
# extracts all gene names that make up the HM_HYPOXIA gene set
# regardless of whether data (counts) exist
genes_directly <- getGeneSet(object_t269, "HM_HYPOXIA")

str(genes_directly)
```

Example 107 (r):
```r
# extracts all gene names that make up the HM_HYPOXIA gene set
# regardless of whether data (counts) exist
genes_directly <- getGeneSet(object_t269, "HM_HYPOXIA")

str(genes_directly)
```

Example 108 (r):
```r
# extracts all gene names that make up the HM_HYPOXIA gene set
# regardless of whether data (counts) exist
genes_directly <- getGeneSet(object_t269, "HM_HYPOXIA")

str(genes_directly)
```

Example 109 (unknown):
```unknown
##  chr [1:188] "PGK1" "PDK1" "GBE1" "PFKL" "ALDOA" "ENO2" "PGM1" "NDRG1" ...
```

Example 110 (unknown):
```unknown
##  chr [1:188] "PGK1" "PDK1" "GBE1" "PFKL" "ALDOA" "ENO2" "PGM1" "NDRG1" ...
```

Example 111 (unknown):
```unknown
genes_directly
```

Example 112 (unknown):
```unknown
library(SPATAData)
object <- downloadSpataObject("HumanTonsilGP")
```

Example 113 (r):
```r
library(SPATAData)
object <- downloadSpataObject("HumanTonsilGP")
```

Example 114 (r):
```r
library(SPATAData)
object <- downloadSpataObject("HumanTonsilGP")
```

Example 115 (unknown):
```unknown
object <- readRDS("data/object_protein_and_gene.RDS")
```

Example 116 (r):
```r
object <- readRDS("data/object_protein_and_gene.RDS")
```

Example 117 (r):
```r
object <- readRDS("data/object_protein_and_gene.RDS")
```

Example 118 (unknown):
```unknown
show(object)
```

Example 119 (r):
```r
show(object)
```

Example 120 (r):
```r
show(object)
```

Example 121 (python):
```python
## An object of class SPATA2
## Sample: HumanTonsilGP 
## Size: 4194 x 18119 (spots x molecules)
## Memory: 562.98 Mb
## Platform: VisiumSmall 
## Molecular assays (2):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 18085
##  Matrices (1):
##  -counts (active)
## 2. Assay
##  Molecular modality: protein
##  Distinct molecules: 34
##  Matrices (1):
##  -counts (active)
## Registered images (2):
## - hires (2000x1634 px, loaded)
## - lowres (600x490 px, active, loaded)
## Meta variables (2): sample, tissue_section
```

Example 122 (python):
```python
## An object of class SPATA2
## Sample: HumanTonsilGP 
## Size: 4194 x 18119 (spots x molecules)
## Memory: 562.98 Mb
## Platform: VisiumSmall 
## Molecular assays (2):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 18085
##  Matrices (1):
##  -counts (active)
## 2. Assay
##  Molecular modality: protein
##  Distinct molecules: 34
##  Matrices (1):
##  -counts (active)
## Registered images (2):
## - hires (2000x1634 px, loaded)
## - lowres (600x490 px, active, loaded)
## Meta variables (2): sample, tissue_section
```

Example 123 (unknown):
```unknown
initiateSpataObjectVisium()
```

Example 124 (unknown):
```unknown
proteins <- getProteins(object)

str(proteins)
```

Example 125 (r):
```r
proteins <- getProteins(object)

str(proteins)
```

Example 126 (r):
```r
proteins <- getProteins(object)

str(proteins)
```

Example 127 (unknown):
```unknown
##  chr [1:34] "cd163" "cr2" "pcna" "vim" "krt5" "cd68" "ceacam8" "ptprc" ...
```

Example 128 (unknown):
```unknown
##  chr [1:34] "cd163" "cr2" "pcna" "vim" "krt5" "cd68" "ceacam8" "ptprc" ...
```

Example 129 (unknown):
```unknown
genes <- getGenes(object)

str(genes)
```

Example 130 (r):
```r
genes <- getGenes(object)

str(genes)
```

Example 131 (r):
```r
genes <- getGenes(object)

str(genes)
```

Example 132 (unknown):
```unknown
##  chr [1:18085] "SAMD11" "NOC2L" "KLHL17" "PLEKHN1" "PERM1" "HES4" "ISG15" ...
```

Example 133 (unknown):
```unknown
##  chr [1:18085] "SAMD11" "NOC2L" "KLHL17" "PLEKHN1" "PERM1" "HES4" "ISG15" ...
```

Example 134 (unknown):
```unknown
# plot left - gene
plotSurface(object, color_by = "cd4")

# plot right - protein
plotSurface(object, color_by = "CD4")
```

Example 135 (r):
```r
# plot left - gene
plotSurface(object, color_by = "cd4")

# plot right - protein
plotSurface(object, color_by = "CD4")
```

Example 136 (r):
```r
# plot left - gene
plotSurface(object, color_by = "cd4")

# plot right - protein
plotSurface(object, color_by = "CD4")
```

Example 137 (unknown):
```unknown
activeAssay()
```

Example 138 (unknown):
```unknown
# currently gene
activeAssay(object)
```

Example 139 (r):
```r
# currently gene
activeAssay(object)
```

Example 140 (r):
```r
# currently gene
activeAssay(object)
```

Example 141 (unknown):
```unknown
## [1] "gene"
```

Example 142 (unknown):
```unknown
## [1] "gene"
```

Example 143 (unknown):
```unknown
# gene counts
gcount_mtr <- getCountMatrix(object)

str(gcount_mtr)
```

Example 144 (r):
```r
# gene counts
gcount_mtr <- getCountMatrix(object)

str(gcount_mtr)
```

Example 145 (r):
```r
# gene counts
gcount_mtr <- getCountMatrix(object)

str(gcount_mtr)
```

Example 146 (python):
```python
## Formal class 'dgCMatrix' [package "Matrix"] with 6 slots
##   ..@ i       : int [1:34215510] 11 12 16 17 19 20 21 23 25 26 ...
##   ..@ p       : int [1:4195] 0 8790 17541 24451 32174 40302 49340 57399 66681 74474 ...
##   ..@ Dim     : int [1:2] 18085 4194
##   ..@ Dimnames:List of 2
##   .. ..$ : chr [1:18085] "SAMD11" "NOC2L" "KLHL17" "PLEKHN1" ...
##   .. ..$ : chr [1:4194] "AACACGTGCATCGCAC-1" "AACACTTGGCAAGGAA-1" "AACAGGAAGAGCATAG-1" "AACAGGATTCATAGTT-1" ...
##   ..@ x       : num [1:34215510] 1 1 1 1 1 4 4 3 3 18 ...
##   ..@ factors : list()
```

Example 147 (python):
```python
## Formal class 'dgCMatrix' [package "Matrix"] with 6 slots
##   ..@ i       : int [1:34215510] 11 12 16 17 19 20 21 23 25 26 ...
##   ..@ p       : int [1:4195] 0 8790 17541 24451 32174 40302 49340 57399 66681 74474 ...
##   ..@ Dim     : int [1:2] 18085 4194
##   ..@ Dimnames:List of 2
##   .. ..$ : chr [1:18085] "SAMD11" "NOC2L" "KLHL17" "PLEKHN1" ...
##   .. ..$ : chr [1:4194] "AACACGTGCATCGCAC-1" "AACACTTGGCAAGGAA-1" "AACAGGAAGAGCATAG-1" "AACAGGATTCATAGTT-1" ...
##   ..@ x       : num [1:34215510] 1 1 1 1 1 4 4 3 3 18 ...
##   ..@ factors : list()
```

Example 148 (unknown):
```unknown
# protein counts
pcount_mtr <- getCountMatrix(object, assay_name = "protein")

str(pcount_mtr)
```

Example 149 (r):
```r
# protein counts
pcount_mtr <- getCountMatrix(object, assay_name = "protein")

str(pcount_mtr)
```

Example 150 (r):
```r
# protein counts
pcount_mtr <- getCountMatrix(object, assay_name = "protein")

str(pcount_mtr)
```

Example 151 (python):
```python
## Formal class 'dgCMatrix' [package "Matrix"] with 6 slots
##   ..@ i       : int [1:142550] 0 1 2 3 4 5 6 7 8 9 ...
##   ..@ p       : int [1:4195] 0 34 68 102 136 170 204 238 272 306 ...
##   ..@ Dim     : int [1:2] 34 4194
##   ..@ Dimnames:List of 2
##   .. ..$ : chr [1:34] "cd163" "cr2" "pcna" "vim" ...
##   .. ..$ : chr [1:4194] "AACACGTGCATCGCAC-1" "AACACTTGGCAAGGAA-1" "AACAGGAAGAGCATAG-1" "AACAGGATTCATAGTT-1" ...
##   ..@ x       : num [1:142550] 19675 35856 57685 48611 4606 ...
##   ..@ factors : list()
```

Example 152 (python):
```python
## Formal class 'dgCMatrix' [package "Matrix"] with 6 slots
##   ..@ i       : int [1:142550] 0 1 2 3 4 5 6 7 8 9 ...
##   ..@ p       : int [1:4195] 0 34 68 102 136 170 204 238 272 306 ...
##   ..@ Dim     : int [1:2] 34 4194
##   ..@ Dimnames:List of 2
##   .. ..$ : chr [1:34] "cd163" "cr2" "pcna" "vim" ...
##   .. ..$ : chr [1:4194] "AACACGTGCATCGCAC-1" "AACACTTGGCAAGGAA-1" "AACAGGAAGAGCATAG-1" "AACAGGATTCATAGTT-1" ...
##   ..@ x       : num [1:142550] 19675 35856 57685 48611 4606 ...
##   ..@ factors : list()
```

---

## Dimensional reduction • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/dimensional-reduction.html

**Contents:**
- Dimensional reduction
- 1. Introduction
- 1. Principal Component Analysis (PCA)
- 2. TSNE & UMAP

This tutorial guides you through the dimensional reduction methods and plotting functions of SPATA2.

Dimensional reduction must be initiated with principal component analysis and the function runPCA(). You can specify which variables of the assay are used to run the algorithm with the variables argument.

The SPATA2 function runTSNE() implements the t-Stochastic Neighbour Embedding algorithm of Rtsne::Rtsne() with the principcal components computed during runPCA(). The same is the case for runUMAP() which implements umap::umap() for uniform manifold approximation and projection.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
dimensional-reduction.Rmd
```

Example 2 (unknown):
```unknown
# load required packages
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 inbuilt example data
data("example_data")
object_t269 <- loadExampleObject(sample_name = "UKF269T", process = TRUE, meta = TRUE)

# left plot
plotImage(object_t269)

# right plot
plotSurface(object_t269, color_by = "histology")
```

Example 3 (r):
```r
# load required packages
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 inbuilt example data
data("example_data")
object_t269 <- loadExampleObject(sample_name = "UKF269T", process = TRUE, meta = TRUE)

# left plot
plotImage(object_t269)

# right plot
plotSurface(object_t269, color_by = "histology")
```

Example 4 (r):
```r
# load required packages
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 inbuilt example data
data("example_data")
object_t269 <- loadExampleObject(sample_name = "UKF269T", process = TRUE, meta = TRUE)

# left plot
plotImage(object_t269)

# right plot
plotSurface(object_t269, color_by = "histology")
```

Example 5 (unknown):
```unknown
# total number of genes in this (subsetted) object
nGenes(object_t269)
## [1] 15000

# identify most variable ones (using Seurat in the background)
object_t269 <- identifyVariableMolecules(object_t269, n_mol = 2500, method = "vst")

# variable mols
vm <- getVariableMolecules(object_t269, method = "vst")

head(vm)
## [1] "HBB"    "MMP9"   "CXCL10" "CARTPT" "HBA2"   "FN1"
length(vm)
## [1] 2500

# run the algorithm
object_t269 <- runPCA(object_t269, variables = vm, n_pcs = 20)

# left plot
plotPCA(object_t269, color_by = "histology", nrow = 2, n_pcs = 8, pt_size = 0.5)

# right plot
plotPcaElbow(object_t269)
```

Example 6 (r):
```r
# total number of genes in this (subsetted) object
nGenes(object_t269)
## [1] 15000

# identify most variable ones (using Seurat in the background)
object_t269 <- identifyVariableMolecules(object_t269, n_mol = 2500, method = "vst")

# variable mols
vm <- getVariableMolecules(object_t269, method = "vst")

head(vm)
## [1] "HBB"    "MMP9"   "CXCL10" "CARTPT" "HBA2"   "FN1"
length(vm)
## [1] 2500

# run the algorithm
object_t269 <- runPCA(object_t269, variables = vm, n_pcs = 20)

# left plot
plotPCA(object_t269, color_by = "histology", nrow = 2, n_pcs = 8, pt_size = 0.5)

# right plot
plotPcaElbow(object_t269)
```

Example 7 (r):
```r
# total number of genes in this (subsetted) object
nGenes(object_t269)
## [1] 15000

# identify most variable ones (using Seurat in the background)
object_t269 <- identifyVariableMolecules(object_t269, n_mol = 2500, method = "vst")

# variable mols
vm <- getVariableMolecules(object_t269, method = "vst")

head(vm)
## [1] "HBB"    "MMP9"   "CXCL10" "CARTPT" "HBA2"   "FN1"
length(vm)
## [1] 2500

# run the algorithm
object_t269 <- runPCA(object_t269, variables = vm, n_pcs = 20)

# left plot
plotPCA(object_t269, color_by = "histology", nrow = 2, n_pcs = 8, pt_size = 0.5)

# right plot
plotPcaElbow(object_t269)
```

Example 8 (unknown):
```unknown
Rtsne::Rtsne()
```

Example 9 (unknown):
```unknown
umap::umap()
```

Example 10 (unknown):
```unknown
# run dimensional reduction
object_t269 <- runTSNE(object_t269, n_pcs = 10)
object_t269 <- runUMAP(object_t269, n_pcs = 10)

# left plot
plotTSNE(object_t269, color_by = "histology")

# right plot
plotUMAP(object_t269, color_by = "histology")
```

Example 11 (r):
```r
# run dimensional reduction
object_t269 <- runTSNE(object_t269, n_pcs = 10)
object_t269 <- runUMAP(object_t269, n_pcs = 10)

# left plot
plotTSNE(object_t269, color_by = "histology")

# right plot
plotUMAP(object_t269, color_by = "histology")
```

Example 12 (r):
```r
# run dimensional reduction
object_t269 <- runTSNE(object_t269, n_pcs = 10)
object_t269 <- runUMAP(object_t269, n_pcs = 10)

# left plot
plotTSNE(object_t269, color_by = "histology")

# right plot
plotUMAP(object_t269, color_by = "histology")
```

---

## Individual Resolution in VisiumHD Data • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/individual-visiumHD-resolution.html

**Contents:**
- Individual Resolution in VisiumHD Data
- 1. Introduction
- 2. The concept
- 3. Application
- 4. Merging back to higher resolution
- 5. Meta data of the reduction process
- 6. Proof of principle

VisiumHD datasets offer an unprecedented level of spatial resolution, capturing detailed transcriptomic information across tissue sections. However, the high resolution comes with substantial data sizes, which can pose challenges in terms of computational resources, data visualization, and interpretation. In some scenarios, reducing the resolution of the data by aggregating nearby barcodes (spatial spots) into fewer, larger groups is beneficial. This process not only makes the data more manageable but can also help highlight broader spatial patterns and reduce noise.

In this tutorial, we will walk through how to reduce the resolution of a VisiumHD dataset to a user defined resolution that deviates from the standard output provided by 10X Genomics (16um, 8um and 2um). We’ll use the reduceResolutionVisiumHD() function from the SPATA2 package.

The example object has a resolution of 16um. We can create grid layers that represent different resolutions. Note that the slight tilt of these grids derives from a slight tilt of the visium spots when visualized in pixel units.

Assuming that the data size surpasses the limits of a computational approach we’d like to conduct, lets reduce the resolution of this object from 16um to 32um. The figure below visualizes the concept and what the new resolution would look like.

SPATA2 VisiumHD object with a resolution of 16um. On the right, zoomed in, a grid is visualized that indicates how the new resolution of 32um would look like.

For the sake of this example we reduce the number of genes in this object to 100 as it speeds up the processing time dramatically. This is not required, however. The function works with as many genes your object contains - just slower.

You can further improve processing time by increasing the number of workers. E.g. workers = 4 would occupy four cores for parallel processing. Set the parameter to your liking.

Note how the number of observations as well as the resolution indicated behind the platform name has changed. Furthermore, note the additional meta variables in the object square_count and square_perc giving information about the aggregation process. See below under 4. Meta data of the reduction process.

Moreover, you can initiate the SPATA2 object directly with the resolution you require. The input for argument square_res can deviate from the standard output as long as it is an even number - devisable by either of the standard resolution options, that is 16um, 4um or 2um. In that case, data from the next possible lower resolution is read in and reduceResolutionVisiumHD() is applied. E.g. if square_res = ‘4um’, data is taken from ~/binned_outputs/square_002um and then aggregated accordingly. If ⁠square_res = 10um⁠, the same is the case. If ⁠square_res = 24um⁠, data is read in from ~/binned_outputs/square_008um, if ⁠square_res = 32um⁠, data is read in from ~/binned_outputs/square_016um. Note, that aggregating counts by resolution can take a considerable amount of time. Consider prefiltering the raw counts using right from the beginning using genes and/or increasing the number of cores to use with argument workers.

For instance, initiating the object as indicated below looks for either the 8um folder or, if not available, the 2um folder. The object is initiated and the resolution is immediately reduced before being returned by the initiation function. If you have not already download the data, acces the dataset here.

The plots below highlight the new resolution. See 6. Proof of principle for the validation of this algorithm.

Once analysis was conducted on a lower resolution, the results can be transferred back to the high resolution object using the barcodes of the reduction process as keys. Use the function unwindAggregation().

Reducing the resolution increases the diameter of the observations, the squared spots. If located at the edge of the tissue, this can lead to these larger squares transgressing the tissue edge, including fewer spots than those in the center of the tissue. How many spots the new spots used for aggregation is stored in the meta variables square_count and square_perc in absolute and relative terms, respectively.

Depending on your overall goal and downstream analysis workflow, you might want to remove these edge crossing squares. If so, one line of code does the trick.

To validate this approach, we compare the counts of a SPATA2 VisiumHD object that directly derived from the ~/binned_outs_016um folder with an object whose resolution was artificially reduced to 16um by reduceResolutionVisiumHD().

Next, we extract the counts of two examples genes, INS and VIP, and spatial coordinates from the original object and the artificially reduced object. Furthermore, we suffix the variables from the artificially created 16um resolution object with *_art*.

Note, that reduceResolutionVisiumHD() creates new barcodes! While it would certainly possible to mimic the 10X naming convention for VisiumHD, easier is to just join the count data using the spatial variables col and row as keys.

All four plots indicate an almost perfect correlation between the artificially downscaled data and the real data, proving the validity of the algorithm. Spatial coordinates are actually exactly the same. For statistic hardliner the exact correlations:

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
individual-visiumHD-resolution.Rmd
```

Example 2 (unknown):
```unknown
reduceResolutionVisiumHD()
```

Example 3 (unknown):
```unknown
library(SPATA2)
library(SPATAData)
library(tidyverse)
library(patchwork)

# Load the SPATA2 example object
object <- downloadSpataObject("HumanPancreasHD", update = FALSE)

# show object
object
```

Example 4 (r):
```r
library(SPATA2)
library(SPATAData)
library(tidyverse)
library(patchwork)

# Load the SPATA2 example object
object <- downloadSpataObject("HumanPancreasHD", update = FALSE)

# show object
object
```

Example 5 (r):
```r
library(SPATA2)
library(SPATAData)
library(tidyverse)
library(patchwork)

# Load the SPATA2 example object
object <- downloadSpataObject("HumanPancreasHD", update = FALSE)

# show object
object
```

Example 6 (python):
```python
## An object of class SPATA2
## Sample: HumanPancreasHD 
## Size: 106574 x 18085 (spots x molecules)
## Memory: 663.77 Mb
## Platform: VisiumHD (Resolution: 16um) 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 18085
##  Matrices (1):
##  -counts (active)
## Registered images (2):
## - hires (6000x5968 px, not loaded)
## - lowres (600x597 px, active, loaded)
## Meta variables (2): sample, tissue_section
```

Example 7 (python):
```python
## An object of class SPATA2
## Sample: HumanPancreasHD 
## Size: 106574 x 18085 (spots x molecules)
## Memory: 663.77 Mb
## Platform: VisiumHD (Resolution: 16um) 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 18085
##  Matrices (1):
##  -counts (active)
## Registered images (2):
## - hires (6000x5968 px, not loaded)
## - lowres (600x597 px, active, loaded)
## Meta variables (2): sample, tissue_section
```

Example 8 (unknown):
```unknown
# resolution = 32um
plotSurface(object, unit = "mm") +
  ggpLayerGridVisiumHD(object, res = "32um", line_size = 0.1) + 
  labs(subtitle = "Resolution: 32um")

# resolution = 64um
plotSurface(object, unit = "mm") +
  ggpLayerGridVisiumHD(object, res = "64um", line_size = 0.1) + 
  labs(subtitle = "Resolution: 64um")

# resolution = 128um
plotSurface(object, unit = "mm") +
  ggpLayerGridVisiumHD(object, res = "128um", line_size = 0.1) + 
  labs(subtitle = "Resolution: 128um")

# resolution = 256um
plotSurface(object, unit = "mm") +
  ggpLayerGridVisiumHD(object, res = "256um", line_size = 0.1) + 
  labs(subtitle = "Resolution: 256um")
```

Example 9 (r):
```r
# resolution = 32um
plotSurface(object, unit = "mm") +
  ggpLayerGridVisiumHD(object, res = "32um", line_size = 0.1) + 
  labs(subtitle = "Resolution: 32um")

# resolution = 64um
plotSurface(object, unit = "mm") +
  ggpLayerGridVisiumHD(object, res = "64um", line_size = 0.1) + 
  labs(subtitle = "Resolution: 64um")

# resolution = 128um
plotSurface(object, unit = "mm") +
  ggpLayerGridVisiumHD(object, res = "128um", line_size = 0.1) + 
  labs(subtitle = "Resolution: 128um")

# resolution = 256um
plotSurface(object, unit = "mm") +
  ggpLayerGridVisiumHD(object, res = "256um", line_size = 0.1) + 
  labs(subtitle = "Resolution: 256um")
```

Example 10 (r):
```r
# resolution = 32um
plotSurface(object, unit = "mm") +
  ggpLayerGridVisiumHD(object, res = "32um", line_size = 0.1) + 
  labs(subtitle = "Resolution: 32um")

# resolution = 64um
plotSurface(object, unit = "mm") +
  ggpLayerGridVisiumHD(object, res = "64um", line_size = 0.1) + 
  labs(subtitle = "Resolution: 64um")

# resolution = 128um
plotSurface(object, unit = "mm") +
  ggpLayerGridVisiumHD(object, res = "128um", line_size = 0.1) + 
  labs(subtitle = "Resolution: 128um")

# resolution = 256um
plotSurface(object, unit = "mm") +
  ggpLayerGridVisiumHD(object, res = "256um", line_size = 0.1) + 
  labs(subtitle = "Resolution: 256um")
```

Example 11 (unknown):
```unknown
# create some additional ggplot layers
# for a closer look
grid_layer_zoomed <- ggpLayerGridVisiumHD(object, res = "32um", line_size = 0.25)

# for length reference (& proof of principle)
scale_bar_layer <- 
  ggpLayerScaleBarSI(object, sb_dist = "32um", sb_pos = c("5.75mm", "6.15mm"), text_nudge_y = -7)

# define axes of the example zone to focus on
xrange <- c("5.5mm", "6mm")
yrange <- c("6mm", "6.5mm")

# left plot
plotSurface(object, unit = "mm", pt_clr = "red") +
  ggpLayerGridVisiumHD(object, res = "32um", line_size = 0.1) +
  ggpLayerRect(object, xrange = xrange, yrange = yrange) # we zoom in here

# right plot
plotSurface(object, xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.1, pt_clr = "red") +
  grid_layer_zoomed +
  scale_bar_layer
```

Example 12 (r):
```r
# create some additional ggplot layers
# for a closer look
grid_layer_zoomed <- ggpLayerGridVisiumHD(object, res = "32um", line_size = 0.25)

# for length reference (& proof of principle)
scale_bar_layer <- 
  ggpLayerScaleBarSI(object, sb_dist = "32um", sb_pos = c("5.75mm", "6.15mm"), text_nudge_y = -7)

# define axes of the example zone to focus on
xrange <- c("5.5mm", "6mm")
yrange <- c("6mm", "6.5mm")

# left plot
plotSurface(object, unit = "mm", pt_clr = "red") +
  ggpLayerGridVisiumHD(object, res = "32um", line_size = 0.1) +
  ggpLayerRect(object, xrange = xrange, yrange = yrange) # we zoom in here

# right plot
plotSurface(object, xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.1, pt_clr = "red") +
  grid_layer_zoomed +
  scale_bar_layer
```

Example 13 (r):
```r
# create some additional ggplot layers
# for a closer look
grid_layer_zoomed <- ggpLayerGridVisiumHD(object, res = "32um", line_size = 0.25)

# for length reference (& proof of principle)
scale_bar_layer <- 
  ggpLayerScaleBarSI(object, sb_dist = "32um", sb_pos = c("5.75mm", "6.15mm"), text_nudge_y = -7)

# define axes of the example zone to focus on
xrange <- c("5.5mm", "6mm")
yrange <- c("6mm", "6.5mm")

# left plot
plotSurface(object, unit = "mm", pt_clr = "red") +
  ggpLayerGridVisiumHD(object, res = "32um", line_size = 0.1) +
  ggpLayerRect(object, xrange = xrange, yrange = yrange) # we zoom in here

# right plot
plotSurface(object, xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.1, pt_clr = "red") +
  grid_layer_zoomed +
  scale_bar_layer
```

Example 14 (unknown):
```unknown
# identify top 100 genes for the sake of this example
object <- identifyVariableMolecules(object, method = "vst", n_mol = 100)
genes_keep <- getVariableMolecules(object, method = "vst")

str(genes_keep)
```

Example 15 (r):
```r
# identify top 100 genes for the sake of this example
object <- identifyVariableMolecules(object, method = "vst", n_mol = 100)
genes_keep <- getVariableMolecules(object, method = "vst")

str(genes_keep)
```

Example 16 (r):
```r
# identify top 100 genes for the sake of this example
object <- identifyVariableMolecules(object, method = "vst", n_mol = 100)
genes_keep <- getVariableMolecules(object, method = "vst")

str(genes_keep)
```

Example 17 (unknown):
```unknown
##  chr [1:100] "INS" "REG3A" "TTR" "GCG" "GHRL" "SST" "VIP" "PPY" "CARTPT" ...
```

Example 18 (unknown):
```unknown
##  chr [1:100] "INS" "REG3A" "TTR" "GCG" "GHRL" "SST" "VIP" "PPY" "CARTPT" ...
```

Example 19 (unknown):
```unknown
workers = 4
```

Example 20 (unknown):
```unknown
# reduce resolution
object_32um <-
  reduceResolutionVisiumHD(
    object = object, 
    res_new = "32um", 
    genes = genes_keep, 
    workers = 1 # >1 uses the furrr package 
    )

# show object
object_32um
```

Example 21 (r):
```r
# reduce resolution
object_32um <-
  reduceResolutionVisiumHD(
    object = object, 
    res_new = "32um", 
    genes = genes_keep, 
    workers = 1 # >1 uses the furrr package 
    )

# show object
object_32um
```

Example 22 (r):
```r
# reduce resolution
object_32um <-
  reduceResolutionVisiumHD(
    object = object, 
    res_new = "32um", 
    genes = genes_keep, 
    workers = 1 # >1 uses the furrr package 
    )

# show object
object_32um
```

Example 23 (python):
```python
## An object of class SPATA2
## Sample: HumanPancreasHD_redResHD 
## Size: 27300 x 100 (spots x molecules)
## Memory: 103.94 Mb
## Platform: VisiumHD (Resolution: 32um) 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 100
##  Matrices (1):
##  -counts (active)
## Registered images (2):
## - hires (6000x5968 px, not loaded)
## - lowres (600x597 px, active, loaded)
## Meta variables (5): sample, square_exp, square_count, square_perc, tissue_section
```

Example 24 (python):
```python
## An object of class SPATA2
## Sample: HumanPancreasHD_redResHD 
## Size: 27300 x 100 (spots x molecules)
## Memory: 103.94 Mb
## Platform: VisiumHD (Resolution: 32um) 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 100
##  Matrices (1):
##  -counts (active)
## Registered images (2):
## - hires (6000x5968 px, not loaded)
## - lowres (600x597 px, active, loaded)
## Meta variables (5): sample, square_exp, square_count, square_perc, tissue_section
```

Example 25 (unknown):
```unknown
# left plot for orientation
plotSurface(object_32um, unit = "mm", pt_clr = "red") +
  ggpLayerRect(object_32um, xrange = xrange, yrange = yrange)

# right plot
plotSurface(object_32um, xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.2, pt_clr = "red") +
  grid_layer_zoomed + 
  #ggpLayerGridVisiumHD(object_32um, "32um", line_clr = "green") +
  scale_bar_layer
```

Example 26 (r):
```r
# left plot for orientation
plotSurface(object_32um, unit = "mm", pt_clr = "red") +
  ggpLayerRect(object_32um, xrange = xrange, yrange = yrange)

# right plot
plotSurface(object_32um, xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.2, pt_clr = "red") +
  grid_layer_zoomed + 
  #ggpLayerGridVisiumHD(object_32um, "32um", line_clr = "green") +
  scale_bar_layer
```

Example 27 (r):
```r
# left plot for orientation
plotSurface(object_32um, unit = "mm", pt_clr = "red") +
  ggpLayerRect(object_32um, xrange = xrange, yrange = yrange)

# right plot
plotSurface(object_32um, xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.2, pt_clr = "red") +
  grid_layer_zoomed + 
  #ggpLayerGridVisiumHD(object_32um, "32um", line_clr = "green") +
  scale_bar_layer
```

Example 28 (unknown):
```unknown
reduceResolutionVisiumHD()
```

Example 29 (unknown):
```unknown
object_24um <- 
  initiateSpataObjectVisiumHD(
    sample_name = "PancreasHD_24um", 
    directory_visium = dir,"my/path/to/VisiumHD_Pancreas", 
    square_res = "24um", 
    workers = 1, 
    genes = genes_keep # for this example
  )

object_24um
```

Example 30 (r):
```r
object_24um <- 
  initiateSpataObjectVisiumHD(
    sample_name = "PancreasHD_24um", 
    directory_visium = dir,"my/path/to/VisiumHD_Pancreas", 
    square_res = "24um", 
    workers = 1, 
    genes = genes_keep # for this example
  )

object_24um
```

Example 31 (r):
```r
object_24um <- 
  initiateSpataObjectVisiumHD(
    sample_name = "PancreasHD_24um", 
    directory_visium = dir,"my/path/to/VisiumHD_Pancreas", 
    square_res = "24um", 
    workers = 1, 
    genes = genes_keep # for this example
  )

object_24um
```

Example 32 (python):
```python
## An object of class SPATA2
## Sample: PancreasHD_24um 
## Size: 48076 x 100 (spots x molecules)
## Memory: 167.35 Mb
## Platform: VisiumHD (Resolution: 24um) 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 100
##  Matrices (1):
##  -counts (active)
## Registered images (1):
## - lowres (600x597 px, active, loaded)
## Meta variables (5): sample, square_exp, square_count, square_perc, tissue_section
```

Example 33 (python):
```python
## An object of class SPATA2
## Sample: PancreasHD_24um 
## Size: 48076 x 100 (spots x molecules)
## Memory: 167.35 Mb
## Platform: VisiumHD (Resolution: 24um) 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 100
##  Matrices (1):
##  -counts (active)
## Registered images (1):
## - lowres (600x597 px, active, loaded)
## Meta variables (5): sample, square_exp, square_count, square_perc, tissue_section
```

Example 34 (unknown):
```unknown
# left plot
plotSurface(object_24um, unit = "mm", pt_clr = "red") +
  ggpLayerGridVisiumHD(object_24um, res = "24um", line_size = 0.1) +
  ggpLayerRect(object, xrange = xrange, yrange = yrange) # we zoom in here

# right plot
plotSurface(object_24um, xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.15, pt_clr = "red") +
  ggpLayerGridVisiumHD(object_24um, res = "24um", line_size = 0.1) +
  ggpLayerScaleBarSI(object_24um, sb_dist = "24um", sb_pos = c("5.6725mm", "6.15mm"), text_nudge_y = -7)
```

Example 35 (r):
```r
# left plot
plotSurface(object_24um, unit = "mm", pt_clr = "red") +
  ggpLayerGridVisiumHD(object_24um, res = "24um", line_size = 0.1) +
  ggpLayerRect(object, xrange = xrange, yrange = yrange) # we zoom in here

# right plot
plotSurface(object_24um, xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.15, pt_clr = "red") +
  ggpLayerGridVisiumHD(object_24um, res = "24um", line_size = 0.1) +
  ggpLayerScaleBarSI(object_24um, sb_dist = "24um", sb_pos = c("5.6725mm", "6.15mm"), text_nudge_y = -7)
```

Example 36 (r):
```r
# left plot
plotSurface(object_24um, unit = "mm", pt_clr = "red") +
  ggpLayerGridVisiumHD(object_24um, res = "24um", line_size = 0.1) +
  ggpLayerRect(object, xrange = xrange, yrange = yrange) # we zoom in here

# right plot
plotSurface(object_24um, xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.15, pt_clr = "red") +
  ggpLayerGridVisiumHD(object_24um, res = "24um", line_size = 0.1) +
  ggpLayerScaleBarSI(object_24um, sb_dist = "24um", sb_pos = c("5.6725mm", "6.15mm"), text_nudge_y = -7)
```

Example 37 (unknown):
```unknown
unwindAggregation()
```

Example 38 (unknown):
```unknown
# example
reconstr_df <- unwindAggregation(object_32um, var_names = "square_count")

reconstr_df
```

Example 39 (r):
```r
# example
reconstr_df <- unwindAggregation(object_32um, var_names = "square_count")

reconstr_df
```

Example 40 (r):
```r
# example
reconstr_df <- unwindAggregation(object_32um, var_names = "square_count")

reconstr_df
```

Example 41 (unknown):
```unknown
## # A tibble: 176,400 × 3
##    barcodes              barcodes_aggr square_count
##    <chr>                 <chr>                <int>
##  1 s_016um_00000_00000-1 c0r0                    NA
##  2 s_016um_00000_00001-1 c0r0                    NA
##  3 s_016um_00001_00000-1 c0r0                    NA
##  4 s_016um_00001_00001-1 c0r0                    NA
##  5 s_016um_00002_00000-1 c0r1                    NA
##  6 s_016um_00002_00001-1 c0r1                    NA
##  7 s_016um_00003_00000-1 c0r1                    NA
##  8 s_016um_00003_00001-1 c0r1                    NA
##  9 s_016um_00020_00000-1 c0r10                   NA
## 10 s_016um_00020_00001-1 c0r10                   NA
## # ℹ 176,390 more rows
```

Example 42 (unknown):
```unknown
## # A tibble: 176,400 × 3
##    barcodes              barcodes_aggr square_count
##    <chr>                 <chr>                <int>
##  1 s_016um_00000_00000-1 c0r0                    NA
##  2 s_016um_00000_00001-1 c0r0                    NA
##  3 s_016um_00001_00000-1 c0r0                    NA
##  4 s_016um_00001_00001-1 c0r0                    NA
##  5 s_016um_00002_00000-1 c0r1                    NA
##  6 s_016um_00002_00001-1 c0r1                    NA
##  7 s_016um_00003_00000-1 c0r1                    NA
##  8 s_016um_00003_00001-1 c0r1                    NA
##  9 s_016um_00020_00000-1 c0r10                   NA
## 10 s_016um_00020_00001-1 c0r10                   NA
## # ℹ 176,390 more rows
```

Example 43 (unknown):
```unknown
# note how several new squares do not contain 4 but 3 to 1 spots due to the tissue edge
plotSurface(object, xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.1, pt_clr = "red") +
  scale_bar_layer + 
  grid_layer_zoomed

# note how several new squares do not contain 4 but 3 to 1 spots due to the tissue edge
plotSurface(object_32um, color_by = "square_count", xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.2) +
  grid_layer_zoomed
```

Example 44 (r):
```r
# note how several new squares do not contain 4 but 3 to 1 spots due to the tissue edge
plotSurface(object, xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.1, pt_clr = "red") +
  scale_bar_layer + 
  grid_layer_zoomed

# note how several new squares do not contain 4 but 3 to 1 spots due to the tissue edge
plotSurface(object_32um, color_by = "square_count", xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.2) +
  grid_layer_zoomed
```

Example 45 (r):
```r
# note how several new squares do not contain 4 but 3 to 1 spots due to the tissue edge
plotSurface(object, xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.1, pt_clr = "red") +
  scale_bar_layer + 
  grid_layer_zoomed

# note how several new squares do not contain 4 but 3 to 1 spots due to the tissue edge
plotSurface(object_32um, color_by = "square_count", xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.2) +
  grid_layer_zoomed
```

Example 46 (unknown):
```unknown
# filter if you want to by referring directly to meta variables
object_32um_flt <- filterSpataObject(object_32um, square_count > 3)

# left plot, not filtered
plotSurface(object_32um, color_by = "square_perc", xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.2) +
  grid_layer_zoomed +
  labs(subtitle = "Not filtered")

# rightplot, filtered
plotSurface(object_32um_flt, color_by = "square_perc", xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.2) +
  grid_layer_zoomed +
  labs(subtitle = "Filtered")
```

Example 47 (r):
```r
# filter if you want to by referring directly to meta variables
object_32um_flt <- filterSpataObject(object_32um, square_count > 3)

# left plot, not filtered
plotSurface(object_32um, color_by = "square_perc", xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.2) +
  grid_layer_zoomed +
  labs(subtitle = "Not filtered")

# rightplot, filtered
plotSurface(object_32um_flt, color_by = "square_perc", xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.2) +
  grid_layer_zoomed +
  labs(subtitle = "Filtered")
```

Example 48 (r):
```r
# filter if you want to by referring directly to meta variables
object_32um_flt <- filterSpataObject(object_32um, square_count > 3)

# left plot, not filtered
plotSurface(object_32um, color_by = "square_perc", xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.2) +
  grid_layer_zoomed +
  labs(subtitle = "Not filtered")

# rightplot, filtered
plotSurface(object_32um_flt, color_by = "square_perc", xrange = xrange, yrange = yrange, unit = "mm", pt_size = 0.2) +
  grid_layer_zoomed +
  labs(subtitle = "Filtered")
```

Example 49 (unknown):
```unknown
reduceResolutionVisiumHD()
```

Example 50 (unknown):
```unknown
# intiate the objects with different resolutions
object_16um <- 
  initiateSpataObjectVisiumHD(
    sample_name = "PancreasHD_16um", 
    directory_visium = dir,#"my/path/to/VisiumHD_Pancreas", # adjust to your directory
    square_res = "16um", 
    genes = genes_keep # reduce size for the sake of this experiment
  )

object_8um <- 
  initiateSpataObjectVisiumHD(
    sample_name = "PancreasHD_8um", 
    directory_visium = dir,#"my/path/to/VisiumHD_Pancreas", 
    square_res = "8um",
    genes = genes_keep
  )

# reduce the 8um object
object_16um_art <- reduceResolutionVisiumHD(object_8um, res_new = "16um")
```

Example 51 (r):
```r
# intiate the objects with different resolutions
object_16um <- 
  initiateSpataObjectVisiumHD(
    sample_name = "PancreasHD_16um", 
    directory_visium = dir,#"my/path/to/VisiumHD_Pancreas", # adjust to your directory
    square_res = "16um", 
    genes = genes_keep # reduce size for the sake of this experiment
  )

object_8um <- 
  initiateSpataObjectVisiumHD(
    sample_name = "PancreasHD_8um", 
    directory_visium = dir,#"my/path/to/VisiumHD_Pancreas", 
    square_res = "8um",
    genes = genes_keep
  )

# reduce the 8um object
object_16um_art <- reduceResolutionVisiumHD(object_8um, res_new = "16um")
```

Example 52 (r):
```r
# intiate the objects with different resolutions
object_16um <- 
  initiateSpataObjectVisiumHD(
    sample_name = "PancreasHD_16um", 
    directory_visium = dir,#"my/path/to/VisiumHD_Pancreas", # adjust to your directory
    square_res = "16um", 
    genes = genes_keep # reduce size for the sake of this experiment
  )

object_8um <- 
  initiateSpataObjectVisiumHD(
    sample_name = "PancreasHD_8um", 
    directory_visium = dir,#"my/path/to/VisiumHD_Pancreas", 
    square_res = "8um",
    genes = genes_keep
  )

# reduce the 8um object
object_16um_art <- reduceResolutionVisiumHD(object_8um, res_new = "16um")
```

Example 53 (unknown):
```unknown
example_genes <- c("VIP", "INS")

counts16um_orig <- 
  getCoordsDf(object_16um, variables = example_genes) %>% 
  dplyr::select(barcodes, col, row, x, y, INS, VIP)

# show results
head(counts16um_orig)
## # A tibble: 6 × 7
##   barcodes                col   row     x     y   INS   VIP
##   <chr>                 <int> <int> <dbl> <dbl> <dbl> <dbl>
## 1 s_016um_00000_00170-1   248     0  354.  120.     0     0
## 2 s_016um_00000_00171-1   247     0  353.  120.     2     0
## 3 s_016um_00000_00207-1   211     0  329.  120.     1     0
## 4 s_016um_00000_00208-1   210     0  328.  120.     1     0
## 5 s_016um_00000_00209-1   209     0  327.  120.     0     0
## 6 s_016um_00000_00210-1   208     0  327.  120.     1     0

counts16um_art <- 
  getCoordsDf(object_16um_art, variables = example_genes) %>% 
  dplyr::select(barcodes, col, row, x_art = x, y_art = y, INS_art = INS, VIP_art = VIP)

# show results
head(counts16um_art)
## # A tibble: 6 × 7
##   barcodes   col   row x_art y_art INS_art VIP_art
##   <chr>    <int> <int> <dbl> <dbl>   <dbl>   <dbl>
## 1 c0r269       0   269  187.  304.       0       0
## 2 c0r270       0   270  187.  305.       0       0
## 3 c0r271       0   271  187.  305.       0       0
## 4 c100r0     100     0  253.  121.     130       0
## 5 c100r1     100     1  253.  122.      26       0
## 6 c100r10    100    10  253.  128.       0       0
```

Example 54 (r):
```r
example_genes <- c("VIP", "INS")

counts16um_orig <- 
  getCoordsDf(object_16um, variables = example_genes) %>% 
  dplyr::select(barcodes, col, row, x, y, INS, VIP)

# show results
head(counts16um_orig)
## # A tibble: 6 × 7
##   barcodes                col   row     x     y   INS   VIP
##   <chr>                 <int> <int> <dbl> <dbl> <dbl> <dbl>
## 1 s_016um_00000_00170-1   248     0  354.  120.     0     0
## 2 s_016um_00000_00171-1   247     0  353.  120.     2     0
## 3 s_016um_00000_00207-1   211     0  329.  120.     1     0
## 4 s_016um_00000_00208-1   210     0  328.  120.     1     0
## 5 s_016um_00000_00209-1   209     0  327.  120.     0     0
## 6 s_016um_00000_00210-1   208     0  327.  120.     1     0

counts16um_art <- 
  getCoordsDf(object_16um_art, variables = example_genes) %>% 
  dplyr::select(barcodes, col, row, x_art = x, y_art = y, INS_art = INS, VIP_art = VIP)

# show results
head(counts16um_art)
## # A tibble: 6 × 7
##   barcodes   col   row x_art y_art INS_art VIP_art
##   <chr>    <int> <int> <dbl> <dbl>   <dbl>   <dbl>
## 1 c0r269       0   269  187.  304.       0       0
## 2 c0r270       0   270  187.  305.       0       0
## 3 c0r271       0   271  187.  305.       0       0
## 4 c100r0     100     0  253.  121.     130       0
## 5 c100r1     100     1  253.  122.      26       0
## 6 c100r10    100    10  253.  128.       0       0
```

Example 55 (r):
```r
example_genes <- c("VIP", "INS")

counts16um_orig <- 
  getCoordsDf(object_16um, variables = example_genes) %>% 
  dplyr::select(barcodes, col, row, x, y, INS, VIP)

# show results
head(counts16um_orig)
## # A tibble: 6 × 7
##   barcodes                col   row     x     y   INS   VIP
##   <chr>                 <int> <int> <dbl> <dbl> <dbl> <dbl>
## 1 s_016um_00000_00170-1   248     0  354.  120.     0     0
## 2 s_016um_00000_00171-1   247     0  353.  120.     2     0
## 3 s_016um_00000_00207-1   211     0  329.  120.     1     0
## 4 s_016um_00000_00208-1   210     0  328.  120.     1     0
## 5 s_016um_00000_00209-1   209     0  327.  120.     0     0
## 6 s_016um_00000_00210-1   208     0  327.  120.     1     0

counts16um_art <- 
  getCoordsDf(object_16um_art, variables = example_genes) %>% 
  dplyr::select(barcodes, col, row, x_art = x, y_art = y, INS_art = INS, VIP_art = VIP)

# show results
head(counts16um_art)
## # A tibble: 6 × 7
##   barcodes   col   row x_art y_art INS_art VIP_art
##   <chr>    <int> <int> <dbl> <dbl>   <dbl>   <dbl>
## 1 c0r269       0   269  187.  304.       0       0
## 2 c0r270       0   270  187.  305.       0       0
## 3 c0r271       0   271  187.  305.       0       0
## 4 c100r0     100     0  253.  121.     130       0
## 5 c100r1     100     1  253.  122.      26       0
## 6 c100r10    100    10  253.  128.       0       0
```

Example 56 (unknown):
```unknown
reduceResolutionVisiumHD()
```

Example 57 (unknown):
```unknown
# merge both data.frame by col/row key
df_compare <- 
  dplyr::left_join(
    x = counts16um_orig, 
    y = counts16um_art, 
    by = c("col", "row")
  )

# top left
ggplot(data = df_compare, mapping = aes(x = INS, y = INS_art)) + 
  geom_point() + 
  geom_smooth(method = "lm") + 
  theme_minimal() 

# top right
ggplot(data = df_compare, mapping = aes(x = VIP, y = VIP_art)) + 
  geom_point() + 
  geom_smooth(method = "lm") + 
  theme_minimal() 

# bottom left
ggplot(data = df_compare, mapping = aes(x = x, y = x_art)) + 
  geom_point() + 
  geom_smooth(method = "lm") + 
  theme_minimal() 

# bottom right 
ggplot(data = df_compare, mapping = aes(x = x, y = x_art)) + 
  geom_point() + 
  geom_smooth(method = "lm") + 
  theme_minimal()
```

Example 58 (r):
```r
# merge both data.frame by col/row key
df_compare <- 
  dplyr::left_join(
    x = counts16um_orig, 
    y = counts16um_art, 
    by = c("col", "row")
  )

# top left
ggplot(data = df_compare, mapping = aes(x = INS, y = INS_art)) + 
  geom_point() + 
  geom_smooth(method = "lm") + 
  theme_minimal() 

# top right
ggplot(data = df_compare, mapping = aes(x = VIP, y = VIP_art)) + 
  geom_point() + 
  geom_smooth(method = "lm") + 
  theme_minimal() 

# bottom left
ggplot(data = df_compare, mapping = aes(x = x, y = x_art)) + 
  geom_point() + 
  geom_smooth(method = "lm") + 
  theme_minimal() 

# bottom right 
ggplot(data = df_compare, mapping = aes(x = x, y = x_art)) + 
  geom_point() + 
  geom_smooth(method = "lm") + 
  theme_minimal()
```

Example 59 (r):
```r
# merge both data.frame by col/row key
df_compare <- 
  dplyr::left_join(
    x = counts16um_orig, 
    y = counts16um_art, 
    by = c("col", "row")
  )

# top left
ggplot(data = df_compare, mapping = aes(x = INS, y = INS_art)) + 
  geom_point() + 
  geom_smooth(method = "lm") + 
  theme_minimal() 

# top right
ggplot(data = df_compare, mapping = aes(x = VIP, y = VIP_art)) + 
  geom_point() + 
  geom_smooth(method = "lm") + 
  theme_minimal() 

# bottom left
ggplot(data = df_compare, mapping = aes(x = x, y = x_art)) + 
  geom_point() + 
  geom_smooth(method = "lm") + 
  theme_minimal() 

# bottom right 
ggplot(data = df_compare, mapping = aes(x = x, y = x_art)) + 
  geom_point() + 
  geom_smooth(method = "lm") + 
  theme_minimal()
```

Example 60 (unknown):
```unknown
# INS 
cor.test(x = df_compare$INS, y = df_compare$INS_art)
```

Example 61 (r):
```r
# INS 
cor.test(x = df_compare$INS, y = df_compare$INS_art)
```

Example 62 (r):
```r
# INS 
cor.test(x = df_compare$INS, y = df_compare$INS_art)
```

Example 63 (unknown):
```unknown
## 
##  Pearson's product-moment correlation
## 
## data:  df_compare$INS and df_compare$INS_art
## t = 36799, df = 106572, p-value < 2.2e-16
## alternative hypothesis: true correlation is not equal to 0
## 95 percent confidence interval:
##  0.9999602 0.9999611
## sample estimates:
##       cor 
## 0.9999607
```

Example 64 (unknown):
```unknown
## 
##  Pearson's product-moment correlation
## 
## data:  df_compare$INS and df_compare$INS_art
## t = 36799, df = 106572, p-value < 2.2e-16
## alternative hypothesis: true correlation is not equal to 0
## 95 percent confidence interval:
##  0.9999602 0.9999611
## sample estimates:
##       cor 
## 0.9999607
```

Example 65 (unknown):
```unknown
# VIP 
cor.test(x = df_compare$VIP, y = df_compare$VIP_art)
```

Example 66 (r):
```r
# VIP 
cor.test(x = df_compare$VIP, y = df_compare$VIP_art)
```

Example 67 (r):
```r
# VIP 
cor.test(x = df_compare$VIP, y = df_compare$VIP_art)
```

Example 68 (unknown):
```unknown
## 
##  Pearson's product-moment correlation
## 
## data:  df_compare$VIP and df_compare$VIP_art
## t = 54844, df = 106572, p-value < 2.2e-16
## alternative hypothesis: true correlation is not equal to 0
## 95 percent confidence interval:
##  0.9999821 0.9999825
## sample estimates:
##       cor 
## 0.9999823
```

Example 69 (unknown):
```unknown
## 
##  Pearson's product-moment correlation
## 
## data:  df_compare$VIP and df_compare$VIP_art
## t = 54844, df = 106572, p-value < 2.2e-16
## alternative hypothesis: true correlation is not equal to 0
## 95 percent confidence interval:
##  0.9999821 0.9999825
## sample estimates:
##       cor 
## 0.9999823
```

Example 70 (unknown):
```unknown
# x coordinates 
cor.test(x = df_compare$x, y = df_compare$x_art)
```

Example 71 (r):
```r
# x coordinates 
cor.test(x = df_compare$x, y = df_compare$x_art)
```

Example 72 (r):
```r
# x coordinates 
cor.test(x = df_compare$x, y = df_compare$x_art)
```

Example 73 (unknown):
```unknown
## 
##  Pearson's product-moment correlation
## 
## data:  df_compare$x and df_compare$x_art
## t = 1.832e+09, df = 106572, p-value < 2.2e-16
## alternative hypothesis: true correlation is not equal to 0
## 95 percent confidence interval:
##  1 1
## sample estimates:
## cor 
##   1
```

Example 74 (unknown):
```unknown
## 
##  Pearson's product-moment correlation
## 
## data:  df_compare$x and df_compare$x_art
## t = 1.832e+09, df = 106572, p-value < 2.2e-16
## alternative hypothesis: true correlation is not equal to 0
## 95 percent confidence interval:
##  1 1
## sample estimates:
## cor 
##   1
```

Example 75 (unknown):
```unknown
# y coordinates 
cor.test(x = df_compare$y, y = df_compare$y_art)
```

Example 76 (r):
```r
# y coordinates 
cor.test(x = df_compare$y, y = df_compare$y_art)
```

Example 77 (r):
```r
# y coordinates 
cor.test(x = df_compare$y, y = df_compare$y_art)
```

Example 78 (unknown):
```unknown
## 
##  Pearson's product-moment correlation
## 
## data:  df_compare$y and df_compare$y_art
## t = 2070105284, df = 106572, p-value < 2.2e-16
## alternative hypothesis: true correlation is not equal to 0
## 95 percent confidence interval:
##  1 1
## sample estimates:
## cor 
##   1
```

Example 79 (unknown):
```unknown
## 
##  Pearson's product-moment correlation
## 
## data:  df_compare$y and df_compare$y_art
## t = 2070105284, df = 106572, p-value < 2.2e-16
## alternative hypothesis: true correlation is not equal to 0
## 95 percent confidence interval:
##  1 1
## sample estimates:
## cor 
##   1
```

---

## Image Handling • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/image-handling.html

**Contents:**
- Image Handling
  - 1. Introduction
  - 2. Basic image handling
    - 2.1 Extracting image data
    - 2.2 Plotting images
  - 3. Registering new images
  - 4. Processing images
  - 5. Aligning images
- 6. Storing images

Spatial transcriptomic output often comes with a histology image. SPATA2 offers many functions for histology specific analysis. Therefore, detailed interaction between image dimensions and extent and data point positions in form of data coordinates is required. This vignette introduces the basic functions that ensure alignment between image and data point coordinates and that allow to exchange low- and high resolution image that come with any 10X Visium output. Furthermore, it elaborates on how images are stored in SPATA2.

The following exemplifies how to use basic image related functions.

To obtain the image, that is currently set as well as meta information there exist several functions prefixed with getImage*(). To name a few:

The function plotImage() visualizes the image. The arguments xrange and yrange can be used to zoom in on specific regions.

As detailed below, SPATA2 allows to store multiple images. The names of the images currently registered in the SPATA2 object can be obtained by getImageNames(). They can be easily renamed.

To integrate additional images in the workflow they must be registered for the SPATA2 object to know them. Registering a new image means that a new container for the respective image is created. (For more details on these containers read the documentation of the classes SpatialData and HistoImage).

As a first example, we register the high resolution image which the Visium platform always provides, usually named somewhat like spatial/tissue_hires_image.png. If you have not already registered the high resolution image with initiateSpataObjectVisium() you can do that with registerImage(). Lets register the high resolution image which you can download here.

Generally speaking, registering an image means to set up the container for the image and deposit a directory from where to read it. We recommend to register images with their file directory, since storing multiple images in the SPATA2 object lets the object grow in storage size quickly. This way, the file directory is used to load the image everytime the image is required.

Note, that in the previous code chunk the argument img_name was specified to obtain the image. In the code chunk where we exemplified plotImage() the image name was not specified. In that case the SPATA2 object defaults to the active image.

To change the active image use activateImage().

By default, the SPATA2 image loads the active image, meaning that the image data actually exists in the object. Therefore, the active image must not be read using the file directory with which the image was registered. This accelerates image handling with the image that is currently of interest, the active image. If you have enough RAM, you can always load the image data of inactive images using loadImage() to accelerate access to them when referring to them within functions.

SPATA2 offers some image processing functions that allow deeper interaction with the histological tissue slide. The function identifyPixelContent() aims to identify the main tissue slide(s), potential tissue fragments as well as artefacts.

The content can be used to identify the tissue outline based on the image if method = 'image'. Note that method = 'obs' identifies the tissue outline based on the observations. The vignettes on how to initiate and process SPATA2 objects depending on the platform elaborate on this option. Both outlines can be identified and stored simultaneously in the SPATA2 object.

While the tissue outline based on histology can be used for spatial outlier detection, too, it is particularly useful for image alignment.

If you want to integrate images from other sources, they might need to be aligned with the spatial data of the SPATA2 object. Here, we must introduce the concept of the reference image with which we refer to the image that is aligned with the observations of the SPATA2 object (here, barcoded spots). By default, it is the first image you register or initiate the SPATA2 object with.

Logically, this means that the added image is not aligned with the data points of the SPATA2 object which, in turn, means that integration of molecular data and image features won’t work reliably.

To ensure alignemnt of every single image registered in the SPATA2 object you can make use of two main functions alignImage() or alignImageInteractive(). Both do the following: They change the instructions with which the image is transformed upon extraction whenever it is used. The function alignImage() allows to specify the transformations required to ensure alignment with the coordinates.

In real life scenarios the exact transformations required are unknown and trying around over and over again manually with alignImage() and plotSurface() is cumbersome. The function alignImageInteractive() gives access to an interface where you can align a badly aligned image with the outline of the reference image.

As with alignImaage(), the results of the interactive alignment are stored in the SPATA2 object.

In a SPATA2 object, images are not loosely stored. Actually, every image gets an image-container upon registration. This image-container is an S4 class named HistoImage. This objects contain not only the image but information around the image, such as pixel content, tissue outline, dimensions, file directories etc.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
image-handling.Rmd
```

Example 2 (unknown):
```unknown
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t275 <- loadExampleObject("UKF275T")
object_t275 <- setDefault(object_t275, display_image = TRUE, pt_size = 1.5)
```

Example 3 (r):
```r
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t275 <- loadExampleObject("UKF275T")
object_t275 <- setDefault(object_t275, display_image = TRUE, pt_size = 1.5)
```

Example 4 (r):
```r
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t275 <- loadExampleObject("UKF275T")
object_t275 <- setDefault(object_t275, display_image = TRUE, pt_size = 1.5)
```

Example 5 (unknown):
```unknown
getImage*()
```

Example 6 (unknown):
```unknown
# the image 
getImage(object_t275)
## Image 
##   colorMode    : Color 
##   storage.mode : double 
##   dim          : 576 600 3 
##   frames.total : 3 
##   frames.render: 1 
## 
## imageData(object)[1:5,1:6,1]
##      [,1] [,2] [,3] [,4] [,5] [,6]
## [1,]    1    1    1    1    1    1
## [2,]    1    1    1    1    1    1
## [3,]    1    1    1    1    1    1
## [4,]    1    1    1    1    1    1
## [5,]    1    1    1    1    1    1

# image dimensions in width, height and colors
getImageDims(object_t275)
## [1] 576 600   3

# image range in terms of data coordinates
getImageRange(object_t275)
## $x
## [1]   1 576
## 
## $y
## [1]   1 600
```

Example 7 (r):
```r
# the image 
getImage(object_t275)
## Image 
##   colorMode    : Color 
##   storage.mode : double 
##   dim          : 576 600 3 
##   frames.total : 3 
##   frames.render: 1 
## 
## imageData(object)[1:5,1:6,1]
##      [,1] [,2] [,3] [,4] [,5] [,6]
## [1,]    1    1    1    1    1    1
## [2,]    1    1    1    1    1    1
## [3,]    1    1    1    1    1    1
## [4,]    1    1    1    1    1    1
## [5,]    1    1    1    1    1    1

# image dimensions in width, height and colors
getImageDims(object_t275)
## [1] 576 600   3

# image range in terms of data coordinates
getImageRange(object_t275)
## $x
## [1]   1 576
## 
## $y
## [1]   1 600
```

Example 8 (r):
```r
# the image 
getImage(object_t275)
## Image 
##   colorMode    : Color 
##   storage.mode : double 
##   dim          : 576 600 3 
##   frames.total : 3 
##   frames.render: 1 
## 
## imageData(object)[1:5,1:6,1]
##      [,1] [,2] [,3] [,4] [,5] [,6]
## [1,]    1    1    1    1    1    1
## [2,]    1    1    1    1    1    1
## [3,]    1    1    1    1    1    1
## [4,]    1    1    1    1    1    1
## [5,]    1    1    1    1    1    1

# image dimensions in width, height and colors
getImageDims(object_t275)
## [1] 576 600   3

# image range in terms of data coordinates
getImageRange(object_t275)
## $x
## [1]   1 576
## 
## $y
## [1]   1 600
```

Example 9 (unknown):
```unknown
plotImage()
```

Example 10 (unknown):
```unknown
plotImage(object_t275) + 
  ggpLayerRect(object_t275, xrange = c(200, 400), yrange = c(200, 400))

plotImage(object_t275, xrange = c(200, 400), yrange = c(200, 400))
```

Example 11 (r):
```r
plotImage(object_t275) + 
  ggpLayerRect(object_t275, xrange = c(200, 400), yrange = c(200, 400))

plotImage(object_t275, xrange = c(200, 400), yrange = c(200, 400))
```

Example 12 (r):
```r
plotImage(object_t275) + 
  ggpLayerRect(object_t275, xrange = c(200, 400), yrange = c(200, 400))

plotImage(object_t275, xrange = c(200, 400), yrange = c(200, 400))
```

Example 13 (unknown):
```unknown
getImageNames()
```

Example 14 (unknown):
```unknown
# right now, this object contains two registered images
getImageNames(object_t275)
```

Example 15 (r):
```r
# right now, this object contains two registered images
getImageNames(object_t275)
```

Example 16 (r):
```r
# right now, this object contains two registered images
getImageNames(object_t275)
```

Example 17 (unknown):
```unknown
## [1] "image1"       "very_low_res"
```

Example 18 (unknown):
```unknown
## [1] "image1"       "very_low_res"
```

Example 19 (unknown):
```unknown
getImageDims(object_t275, img_name = "image1")
```

Example 20 (r):
```r
getImageDims(object_t275, img_name = "image1")
```

Example 21 (r):
```r
getImageDims(object_t275, img_name = "image1")
```

Example 22 (unknown):
```unknown
## [1] 576 600   3
```

Example 23 (unknown):
```unknown
## [1] 576 600   3
```

Example 24 (unknown):
```unknown
# but image1 is quite an uninformative name - lets rename it
object_t275 <- 
  renameImage(object_t275, img_name = "image1", new_img_name = "normres")

getImageNames(object_t275)
```

Example 25 (r):
```r
# but image1 is quite an uninformative name - lets rename it
object_t275 <- 
  renameImage(object_t275, img_name = "image1", new_img_name = "normres")

getImageNames(object_t275)
```

Example 26 (r):
```r
# but image1 is quite an uninformative name - lets rename it
object_t275 <- 
  renameImage(object_t275, img_name = "image1", new_img_name = "normres")

getImageNames(object_t275)
```

Example 27 (unknown):
```unknown
## [1] "normres"      "very_low_res"
```

Example 28 (unknown):
```unknown
## [1] "normres"      "very_low_res"
```

Example 29 (unknown):
```unknown
SpatialData
```

Example 30 (unknown):
```unknown
initiateSpataObjectVisium()
```

Example 31 (unknown):
```unknown
registerImage()
```

Example 32 (unknown):
```unknown
object_t275 <- 
  registerImage(
    object = object_t275, 
    img_name = "hires", # the future name of the image
    dir = "data/UKF275T_tissue_hires_image.png" # adjust to your directory
  )

# a third image has been registered
getImageNames(object_t275)
```

Example 33 (r):
```r
object_t275 <- 
  registerImage(
    object = object_t275, 
    img_name = "hires", # the future name of the image
    dir = "data/UKF275T_tissue_hires_image.png" # adjust to your directory
  )

# a third image has been registered
getImageNames(object_t275)
```

Example 34 (r):
```r
object_t275 <- 
  registerImage(
    object = object_t275, 
    img_name = "hires", # the future name of the image
    dir = "data/UKF275T_tissue_hires_image.png" # adjust to your directory
  )

# a third image has been registered
getImageNames(object_t275)
```

Example 35 (unknown):
```unknown
## [1] "normres"      "very_low_res" "hires"
```

Example 36 (unknown):
```unknown
## [1] "normres"      "very_low_res" "hires"
```

Example 37 (unknown):
```unknown
# the hires image alone needs almost 100mb 
getImage(object_t275, img_name = "hires") %>% 
  pryr::object_size()
```

Example 38 (r):
```r
# the hires image alone needs almost 100mb 
getImage(object_t275, img_name = "hires") %>% 
  pryr::object_size()
```

Example 39 (r):
```r
# the hires image alone needs almost 100mb 
getImage(object_t275, img_name = "hires") %>% 
  pryr::object_size()
```

Example 40 (unknown):
```unknown
## 92.26 MB
```

Example 41 (unknown):
```unknown
## 92.26 MB
```

Example 42 (unknown):
```unknown
plotImage()
```

Example 43 (unknown):
```unknown
# check which image is currently active
activeImage(object_t275)
```

Example 44 (r):
```r
# check which image is currently active
activeImage(object_t275)
```

Example 45 (r):
```r
# check which image is currently active
activeImage(object_t275)
```

Example 46 (unknown):
```unknown
## [1] "normres"
```

Example 47 (unknown):
```unknown
## [1] "normres"
```

Example 48 (unknown):
```unknown
activateImage()
```

Example 49 (unknown):
```unknown
object_t275 <- activateImage(object_t275, img_name = "hires")

# the default image to use has been switched to 'hires'
activeImage(object_t275)
```

Example 50 (r):
```r
object_t275 <- activateImage(object_t275, img_name = "hires")

# the default image to use has been switched to 'hires'
activeImage(object_t275)
```

Example 51 (r):
```r
object_t275 <- activateImage(object_t275, img_name = "hires")

# the default image to use has been switched to 'hires'
activeImage(object_t275)
```

Example 52 (unknown):
```unknown
## [1] "hires"
```

Example 53 (unknown):
```unknown
## [1] "hires"
```

Example 54 (unknown):
```unknown
# ... it is chosen by default 
getImageDims(object_t275)
```

Example 55 (r):
```r
# ... it is chosen by default 
getImageDims(object_t275)
```

Example 56 (r):
```r
# ... it is chosen by default 
getImageDims(object_t275)
```

Example 57 (unknown):
```unknown
## [1] 1922 2000    3
```

Example 58 (unknown):
```unknown
## [1] 1922 2000    3
```

Example 59 (unknown):
```unknown
loadImage()
```

Example 60 (unknown):
```unknown
# before unloading
pryr::object_size(object_t275)
```

Example 61 (r):
```r
# before unloading
pryr::object_size(object_t275)
```

Example 62 (r):
```r
# before unloading
pryr::object_size(object_t275)
```

Example 63 (unknown):
```unknown
## 157.17 MB
```

Example 64 (unknown):
```unknown
## 157.17 MB
```

Example 65 (unknown):
```unknown
# unload
object_t275 <- unloadImage(object_t275, img_name = "hires")

# after unloading
pryr::object_size(object_t275)
```

Example 66 (r):
```r
# unload
object_t275 <- unloadImage(object_t275, img_name = "hires")

# after unloading
pryr::object_size(object_t275)
```

Example 67 (r):
```r
# unload
object_t275 <- unloadImage(object_t275, img_name = "hires")

# after unloading
pryr::object_size(object_t275)
```

Example 68 (unknown):
```unknown
## 64.91 MB
```

Example 69 (unknown):
```unknown
## 64.91 MB
```

Example 70 (unknown):
```unknown
# activate image normres again
object_t275 <- activateImage(object_t275, img_name = "normres")

# removing the image removes everything!
object_t275 <- removeImage(object_t275, img_name = "hires")

# 'hires' is gone... 
getImageNames(object_t275)
```

Example 71 (r):
```r
# activate image normres again
object_t275 <- activateImage(object_t275, img_name = "normres")

# removing the image removes everything!
object_t275 <- removeImage(object_t275, img_name = "hires")

# 'hires' is gone... 
getImageNames(object_t275)
```

Example 72 (r):
```r
# activate image normres again
object_t275 <- activateImage(object_t275, img_name = "normres")

# removing the image removes everything!
object_t275 <- removeImage(object_t275, img_name = "hires")

# 'hires' is gone... 
getImageNames(object_t275)
```

Example 73 (unknown):
```unknown
## [1] "normres"      "very_low_res"
```

Example 74 (unknown):
```unknown
## [1] "normres"      "very_low_res"
```

Example 75 (unknown):
```unknown
identifyPixelContent()
```

Example 76 (unknown):
```unknown
# by default, the active image is chosen
object_t275 <- identifyPixelContent(object_t275)

plotImage(object_t275)
plotPixelContent(object_t275)
```

Example 77 (r):
```r
# by default, the active image is chosen
object_t275 <- identifyPixelContent(object_t275)

plotImage(object_t275)
plotPixelContent(object_t275)
```

Example 78 (r):
```r
# by default, the active image is chosen
object_t275 <- identifyPixelContent(object_t275)

plotImage(object_t275)
plotPixelContent(object_t275)
```

Example 79 (unknown):
```unknown
method = 'image'
```

Example 80 (unknown):
```unknown
method = 'obs'
```

Example 81 (unknown):
```unknown
object_t275 <- identifyTissueOutline(object_t275, method = "image")
```

Example 82 (r):
```r
object_t275 <- identifyTissueOutline(object_t275, method = "image")
```

Example 83 (r):
```r
object_t275 <- identifyTissueOutline(object_t275, method = "image")
```

Example 84 (unknown):
```unknown
# plot the outline (if the tissue outline for an image has been identified)
# uppper two plots
plotImages(object_t275, outline = TRUE, line_size = 1) 

# are all images aligned with the reference image? - yes they are! 
# lower two plots
plotImages(object_t275, outline_ref = TRUE, line_color_ref = "red", line_size = 1)
```

Example 85 (r):
```r
# plot the outline (if the tissue outline for an image has been identified)
# uppper two plots
plotImages(object_t275, outline = TRUE, line_size = 1) 

# are all images aligned with the reference image? - yes they are! 
# lower two plots
plotImages(object_t275, outline_ref = TRUE, line_color_ref = "red", line_size = 1)
```

Example 86 (r):
```r
# plot the outline (if the tissue outline for an image has been identified)
# uppper two plots
plotImages(object_t275, outline = TRUE, line_size = 1) 

# are all images aligned with the reference image? - yes they are! 
# lower two plots
plotImages(object_t275, outline_ref = TRUE, line_color_ref = "red", line_size = 1)
```

Example 87 (unknown):
```unknown
refImage(object_t275)
```

Example 88 (r):
```r
refImage(object_t275)
```

Example 89 (r):
```r
refImage(object_t275)
```

Example 90 (unknown):
```unknown
## [1] "normres"
```

Example 91 (unknown):
```unknown
## [1] "normres"
```

Example 92 (unknown):
```unknown
library(EBImage)

# created an image with messed up alignment
badly_aligned_img <- 
  getImage(object_t275, img_name = "normres") %>%
  translate(v = c(25, 20), bg.col = "white") 

# no directory specified, unloading wont be possible
object_t275 <- 
  registerImage(
    object = object_t275, 
    img = badly_aligned_img,
    img_name = "badly_aligned"
  )

plotImages(object_t275, outline_ref = TRUE, line_color_ref = "black", nrow = 1)
```

Example 93 (r):
```r
library(EBImage)

# created an image with messed up alignment
badly_aligned_img <- 
  getImage(object_t275, img_name = "normres") %>%
  translate(v = c(25, 20), bg.col = "white") 

# no directory specified, unloading wont be possible
object_t275 <- 
  registerImage(
    object = object_t275, 
    img = badly_aligned_img,
    img_name = "badly_aligned"
  )

plotImages(object_t275, outline_ref = TRUE, line_color_ref = "black", nrow = 1)
```

Example 94 (r):
```r
library(EBImage)

# created an image with messed up alignment
badly_aligned_img <- 
  getImage(object_t275, img_name = "normres") %>%
  translate(v = c(25, 20), bg.col = "white") 

# no directory specified, unloading wont be possible
object_t275 <- 
  registerImage(
    object = object_t275, 
    img = badly_aligned_img,
    img_name = "badly_aligned"
  )

plotImages(object_t275, outline_ref = TRUE, line_color_ref = "black", nrow = 1)
```

Example 95 (unknown):
```unknown
# left
plotSurface(object = object_t275, img_name = "normres")

# right
plotSurface(object = object_t275, img_name = "badly_aligned")
```

Example 96 (r):
```r
# left
plotSurface(object = object_t275, img_name = "normres")

# right
plotSurface(object = object_t275, img_name = "badly_aligned")
```

Example 97 (r):
```r
# left
plotSurface(object = object_t275, img_name = "normres")

# right
plotSurface(object = object_t275, img_name = "badly_aligned")
```

Example 98 (unknown):
```unknown
alignImage()
```

Example 99 (unknown):
```unknown
alignImageInteractive()
```

Example 100 (unknown):
```unknown
alignImage()
```

Example 101 (unknown):
```unknown
# extract the transformation instructions for an image
# currently, the default: no transformation
getImageTransformations(object_t275, img_name = "badly_aligned")
```

Example 102 (r):
```r
# extract the transformation instructions for an image
# currently, the default: no transformation
getImageTransformations(object_t275, img_name = "badly_aligned")
```

Example 103 (r):
```r
# extract the transformation instructions for an image
# currently, the default: no transformation
getImageTransformations(object_t275, img_name = "badly_aligned")
```

Example 104 (unknown):
```unknown
## $angle
## [1] 0
## 
## $flip
## $flip$horizontal
## [1] FALSE
## 
## $flip$vertical
## [1] FALSE
## 
## 
## $stretch
## $stretch$horizontal
## [1] 1
## 
## $stretch$vertical
## [1] 1
## 
## 
## $translate
## $translate$horizontal
## [1] 0
## 
## $translate$vertical
## [1] 0
```

Example 105 (unknown):
```unknown
## $angle
## [1] 0
## 
## $flip
## $flip$horizontal
## [1] FALSE
## 
## $flip$vertical
## [1] FALSE
## 
## 
## $stretch
## $stretch$horizontal
## [1] 1
## 
## $stretch$vertical
## [1] 1
## 
## 
## $translate
## $translate$horizontal
## [1] 0
## 
## $translate$vertical
## [1] 0
```

Example 106 (unknown):
```unknown
# add the required transformation to align the image
# see ?alignImage for documentation and more examples
object_t275 <- 
  alignImage(
    object = object_t275, 
    img_name = "badly_aligned", 
    opt = "set", # 'set' is the default, 'add' is also possible 
    transl_h = -25, 
    transl_v = -20
    )

# instructions have changed...
getImageTransformations(object_t275, img_name = "badly_aligned")
```

Example 107 (r):
```r
# add the required transformation to align the image
# see ?alignImage for documentation and more examples
object_t275 <- 
  alignImage(
    object = object_t275, 
    img_name = "badly_aligned", 
    opt = "set", # 'set' is the default, 'add' is also possible 
    transl_h = -25, 
    transl_v = -20
    )

# instructions have changed...
getImageTransformations(object_t275, img_name = "badly_aligned")
```

Example 108 (r):
```r
# add the required transformation to align the image
# see ?alignImage for documentation and more examples
object_t275 <- 
  alignImage(
    object = object_t275, 
    img_name = "badly_aligned", 
    opt = "set", # 'set' is the default, 'add' is also possible 
    transl_h = -25, 
    transl_v = -20
    )

# instructions have changed...
getImageTransformations(object_t275, img_name = "badly_aligned")
```

Example 109 (unknown):
```unknown
## $angle
## [1] 0
## 
## $flip
## $flip$horizontal
## [1] FALSE
## 
## $flip$vertical
## [1] FALSE
## 
## 
## $stretch
## $stretch$horizontal
## [1] 1
## 
## $stretch$vertical
## [1] 1
## 
## 
## $translate
## $translate$horizontal
## [1] -25
## 
## $translate$vertical
## [1] -20
```

Example 110 (unknown):
```unknown
## $angle
## [1] 0
## 
## $flip
## $flip$horizontal
## [1] FALSE
## 
## $flip$vertical
## [1] FALSE
## 
## 
## $stretch
## $stretch$horizontal
## [1] 1
## 
## $stretch$vertical
## [1] 1
## 
## 
## $translate
## $translate$horizontal
## [1] -25
## 
## $translate$vertical
## [1] -20
```

Example 111 (unknown):
```unknown
# ... and are applied whenever the image is used if transform = TRUE (default)
# upper three plots
plotImages(object_t275, outline_ref = TRUE, transform = TRUE) + 
  labs(caption = "transform = TRUE")

# lower three plots
plotImages(object_t275, outline_ref = TRUE, transform = FALSE) + 
  labs(caption = "transform = FALSE")
```

Example 112 (r):
```r
# ... and are applied whenever the image is used if transform = TRUE (default)
# upper three plots
plotImages(object_t275, outline_ref = TRUE, transform = TRUE) + 
  labs(caption = "transform = TRUE")

# lower three plots
plotImages(object_t275, outline_ref = TRUE, transform = FALSE) + 
  labs(caption = "transform = FALSE")
```

Example 113 (r):
```r
# ... and are applied whenever the image is used if transform = TRUE (default)
# upper three plots
plotImages(object_t275, outline_ref = TRUE, transform = TRUE) + 
  labs(caption = "transform = TRUE")

# lower three plots
plotImages(object_t275, outline_ref = TRUE, transform = FALSE) + 
  labs(caption = "transform = FALSE")
```

Example 114 (unknown):
```unknown
alignImage()
```

Example 115 (unknown):
```unknown
plotSurface()
```

Example 116 (unknown):
```unknown
alignImageInteractive()
```

Example 117 (unknown):
```unknown
# reset transformations to make the image "badly aligned" again
object_t275 <- resetImageTransformations(object_t275, img_name = "badly_aligned")

object_t275 <- alignImageInteractive(object_t275)
```

Example 118 (r):
```r
# reset transformations to make the image "badly aligned" again
object_t275 <- resetImageTransformations(object_t275, img_name = "badly_aligned")

object_t275 <- alignImageInteractive(object_t275)
```

Example 119 (r):
```r
# reset transformations to make the image "badly aligned" again
object_t275 <- resetImageTransformations(object_t275, img_name = "badly_aligned")

object_t275 <- alignImageInteractive(object_t275)
```

Example 120 (unknown):
```unknown
alignImaage()
```

Example 121 (unknown):
```unknown
# extract the image
img <- getImage(object_t275, img_name = "badly_aligned")

class(img)
```

Example 122 (r):
```r
# extract the image
img <- getImage(object_t275, img_name = "badly_aligned")

class(img)
```

Example 123 (r):
```r
# extract the image
img <- getImage(object_t275, img_name = "badly_aligned")

class(img)
```

Example 124 (unknown):
```unknown
## [1] "Image"
## attr(,"package")
## [1] "EBImage"
```

Example 125 (unknown):
```unknown
## [1] "Image"
## attr(,"package")
## [1] "EBImage"
```

Example 126 (python):
```python
# extrac the image container
hist_img <- getHistoImage(object_t275, img_name = "badly_aligned")

# hist_img is an S4 object of class `HistoImage`
class(hist_img)
```

Example 127 (r):
```r
# extrac the image container
hist_img <- getHistoImage(object_t275, img_name = "badly_aligned")

# hist_img is an S4 object of class `HistoImage`
class(hist_img)
```

Example 128 (r):
```r
# extrac the image container
hist_img <- getHistoImage(object_t275, img_name = "badly_aligned")

# hist_img is an S4 object of class `HistoImage`
class(hist_img)
```

Example 129 (unknown):
```unknown
## [1] "HistoImage"
## attr(,"package")
## [1] "SPATA2"
```

Example 130 (unknown):
```unknown
## [1] "HistoImage"
## attr(,"package")
## [1] "SPATA2"
```

Example 131 (unknown):
```unknown
# ... it contains the image as obtained by `getImage()`
class(hist_img@image)
```

Example 132 (r):
```r
# ... it contains the image as obtained by `getImage()`
class(hist_img@image)
```

Example 133 (r):
```r
# ... it contains the image as obtained by `getImage()`
class(hist_img@image)
```

Example 134 (unknown):
```unknown
## [1] "Image"
## attr(,"package")
## [1] "EBImage"
```

Example 135 (unknown):
```unknown
## [1] "Image"
## attr(,"package")
## [1] "EBImage"
```

Example 136 (unknown):
```unknown
dim(hist_img@image)
```

Example 137 (r):
```r
dim(hist_img@image)
```

Example 138 (r):
```r
dim(hist_img@image)
```

Example 139 (unknown):
```unknown
## [1] 576 600   3
```

Example 140 (unknown):
```unknown
## [1] 576 600   3
```

Example 141 (unknown):
```unknown
# all slot names of the container
slotNames(hist_img)
```

Example 142 (r):
```r
# all slot names of the container
slotNames(hist_img)
```

Example 143 (r):
```r
# all slot names of the container
slotNames(hist_img)
```

Example 144 (unknown):
```unknown
##  [1] "active"          "aligned"         "bg_color"        "dir"            
##  [5] "image"           "image_info"      "name"            "outline"        
##  [9] "overlap"         "pixel_content"   "reference"       "sample"         
## [13] "scale_factors"   "transformations"
```

Example 145 (unknown):
```unknown
##  [1] "active"          "aligned"         "bg_color"        "dir"            
##  [5] "image"           "image_info"      "name"            "outline"        
##  [9] "overlap"         "pixel_content"   "reference"       "sample"         
## [13] "scale_factors"   "transformations"
```

---

## Spatial Trajectory Screening • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/spatial-trajectory-screening.html

**Contents:**
- Spatial Trajectory Screening
- 1. Introduction
- 2. Run the algorithm
- 3. Results
  - 3.1 Non-random gene expression gradients
  - 3.2 Random gene expression gradients
  - Random vs. non-random
  - 3.2 Model fits

Spatial Trajectory Screening (STS) pursues the hypothesis that specific genes - or other numeric features for that matter - display non-random expression patterns in relation to spatial reference features, such as spatial trajectories. STS utilizes these reference features to incorporate the integration of potential biological forces in the identification of spatially variable genes, such as the direction of tumorous infiltration. This allows for a supervised, hypothesis-driven screening for spatial patterns, which, unlike differential expression analysis (DEA), acknowledges the continuous nature of gene expression and avoids the limitations of group-based testing. The algorithm is wrapped up in the function spatialTrajectoryScreening(). See the tutorial we are using the same example sample that we used in the tutorial on creating spatial trajectories - the glioblastoma sample UKF269T.

The function to use is called spatialTrajectoryScreening(). The parameter variables takes the numeric variables that are supposed to be included in the screening process. Since all sorts of numeric variables can be included in the screening, the argument for the input is simply called variables. Here, we are using the genes that were already identified as spatially variable by SPARKX. The goal is to further analyze which of the genes are expressed in a non-random and biologically meaningful way along the trajectory.

Note: The output of spatialTrajectoryScreening() is not saved in the SPATA2 object but returned in a separate S4 object of class SpatialTrajectoryScreening. Do not overwrite the SPATA2 object by writing object_t269 <- spatialTrajectoryScreening(object = object_t269, id = id, ...).

The first step of the screening identifies pattern that are unlikely due to random gene expression. The second step fits the non-random gene expression pattern to predefined models which guides in interpretation and screening for specific gene expression pattern.

Slot @results$significance contains a data.frame with one row for each screened variable which provides information regarding the degree of randomness the inferred pattern contains as quantified by the total variation (tot_var). The p-value gives the probability to obtain such a total variation under complete randomness and indicates the degree of significance. Column fdr contains the adjusted p-value according to the False Discovery Rate.

The figures below show examples for gene expression gradient identified as non-random.

The figures below show examples for gene expression gradient identified as random.

Looking at the gradient of variable LEPROT (random, blue) and SHISA5 (non-random, red) both feature a descending pattern along the trajectory. How come that one is identified as most likely random while the other is not? Spatial gradient screening decides which variables are most likely random or not random by computing the variance along the gradient, which is stored in the variable tot_var in sts_out@results$significance. Consider both gradient plots with the expression estimates plotted as black points, too. While SHISA5 features a comparatively smooth decline, LEPROT does not. The variance along its gradient is too high to be deemed significant.

The second step uses predefined models and fits them to the inferred gradients of the pattern identified as non-random in the previous step. The figure below shows the default models used by SPATA2. They can be extended by the user for specific querries with the argument model_add.

Slot @results$model_fits contains the model fitting results. It is a data.frame where each row corresponds to a variable ~ model pair. The columns mae (mean absolute error) and rmse (root mean squared error) indicate the quality of the fit. The lower the value the better.

The following code chunk extracts the genes that followed each model best.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
spatial-trajectory-screening.Rmd
```

Example 2 (unknown):
```unknown
spatialTrajectoryScreening()
```

Example 3 (unknown):
```unknown
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt data
object_t269 <- object_t269 <- loadExampleObject("UKF269T", process = TRUE, meta = TRUE)

# show image 
plotImage(object_t269)

# created with code 
plotSpatialTrajectories(
  object = object_t269, 
  ids = "horizontal_mid", 
  color_by = "histology"
)
```

Example 4 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt data
object_t269 <- object_t269 <- loadExampleObject("UKF269T", process = TRUE, meta = TRUE)

# show image 
plotImage(object_t269)

# created with code 
plotSpatialTrajectories(
  object = object_t269, 
  ids = "horizontal_mid", 
  color_by = "histology"
)
```

Example 5 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt data
object_t269 <- object_t269 <- loadExampleObject("UKF269T", process = TRUE, meta = TRUE)

# show image 
plotImage(object_t269)

# created with code 
plotSpatialTrajectories(
  object = object_t269, 
  ids = "horizontal_mid", 
  color_by = "histology"
)
```

Example 6 (unknown):
```unknown
spatialTrajectoryScreening()
```

Example 7 (unknown):
```unknown
# this is a wrapper around SPARK::sparkx()
object_t269 <- runSPARKX(object = object_t269)
```

Example 8 (r):
```r
# this is a wrapper around SPARK::sparkx()
object_t269 <- runSPARKX(object = object_t269)
```

Example 9 (r):
```r
# this is a wrapper around SPARK::sparkx()
object_t269 <- runSPARKX(object = object_t269)
```

Example 10 (unknown):
```unknown
## ## ===== SPARK-X INPUT INFORMATION ==== 
## ## number of total samples: 3213 
## ## number of total genes: 15000 
## ## Running with single core, may take some time 
## ## Testing With Projection Kernel
## ## Testing With Gaussian Kernel 1
## ## Testing With Gaussian Kernel 2
## ## Testing With Gaussian Kernel 3
## ## Testing With Gaussian Kernel 4
## ## Testing With Gaussian Kernel 5
## ## Testing With Cosine Kernel 1
## ## Testing With Cosine Kernel 2
## ## Testing With Cosine Kernel 3
## ## Testing With Cosine Kernel 4
## ## Testing With Cosine Kernel 5
```

Example 11 (unknown):
```unknown
## ## ===== SPARK-X INPUT INFORMATION ==== 
## ## number of total samples: 3213 
## ## number of total genes: 15000 
## ## Running with single core, may take some time 
## ## Testing With Projection Kernel
## ## Testing With Gaussian Kernel 1
## ## Testing With Gaussian Kernel 2
## ## Testing With Gaussian Kernel 3
## ## Testing With Gaussian Kernel 4
## ## Testing With Gaussian Kernel 5
## ## Testing With Cosine Kernel 1
## ## Testing With Cosine Kernel 2
## ## Testing With Cosine Kernel 3
## ## Testing With Cosine Kernel 4
## ## Testing With Cosine Kernel 5
```

Example 12 (unknown):
```unknown
# keep genes with a sparkx pvalue of 0.01 or lower
spark_df <- getSparkxGeneDf(object = object_t269, threshold_pval = 0.05)

# show results
spark_df
```

Example 13 (r):
```r
# keep genes with a sparkx pvalue of 0.01 or lower
spark_df <- getSparkxGeneDf(object = object_t269, threshold_pval = 0.05)

# show results
spark_df
```

Example 14 (r):
```r
# keep genes with a sparkx pvalue of 0.01 or lower
spark_df <- getSparkxGeneDf(object = object_t269, threshold_pval = 0.05)

# show results
spark_df
```

Example 15 (unknown):
```unknown
## # A tibble: 8,734 × 3
##    genes    combinedPval adjustedPval
##    <chr>           <dbl>        <dbl>
##  1 RPL22               0            0
##  2 ID3                 0            0
##  3 MARCKSL1            0            0
##  4 PHC2                0            0
##  5 RPS8                0            0
##  6 WLS                 0            0
##  7 GNG5                0            0
##  8 RPL5                0            0
##  9 CNN3                0            0
## 10 RHOC                0            0
## # ℹ 8,724 more rows
```

Example 16 (unknown):
```unknown
## # A tibble: 8,734 × 3
##    genes    combinedPval adjustedPval
##    <chr>           <dbl>        <dbl>
##  1 RPL22               0            0
##  2 ID3                 0            0
##  3 MARCKSL1            0            0
##  4 PHC2                0            0
##  5 RPS8                0            0
##  6 WLS                 0            0
##  7 GNG5                0            0
##  8 RPL5                0            0
##  9 CNN3                0            0
## 10 RHOC                0            0
## # ℹ 8,724 more rows
```

Example 17 (unknown):
```unknown
# name of the trajectory
id <- "horizontal_mid"

# `getSparkxGenes()` would work, too
input_genes <- spark_df[["genes"]]

# define start and end positions of the trajectory directly
object_t269 <- 
  addSpatialTrajectory(
    object = object_t269,
    id = id,
    start = c("1.5mm", "4mm"),
    end = c("6.5mm", "4mm"),
    overwrite = TRUE
  )

# note: the results are NOT stored in the SPATA2 object but in a separate object
sts_out <- 
  spatialTrajectoryScreening(
    object = object_t269, 
    id = id, # ID of the spatial trajectory
    variables = input_genes # the variables/genes to include in the screening 
  )

class(sts_out)
```

Example 18 (r):
```r
# name of the trajectory
id <- "horizontal_mid"

# `getSparkxGenes()` would work, too
input_genes <- spark_df[["genes"]]

# define start and end positions of the trajectory directly
object_t269 <- 
  addSpatialTrajectory(
    object = object_t269,
    id = id,
    start = c("1.5mm", "4mm"),
    end = c("6.5mm", "4mm"),
    overwrite = TRUE
  )

# note: the results are NOT stored in the SPATA2 object but in a separate object
sts_out <- 
  spatialTrajectoryScreening(
    object = object_t269, 
    id = id, # ID of the spatial trajectory
    variables = input_genes # the variables/genes to include in the screening 
  )

class(sts_out)
```

Example 19 (r):
```r
# name of the trajectory
id <- "horizontal_mid"

# `getSparkxGenes()` would work, too
input_genes <- spark_df[["genes"]]

# define start and end positions of the trajectory directly
object_t269 <- 
  addSpatialTrajectory(
    object = object_t269,
    id = id,
    start = c("1.5mm", "4mm"),
    end = c("6.5mm", "4mm"),
    overwrite = TRUE
  )

# note: the results are NOT stored in the SPATA2 object but in a separate object
sts_out <- 
  spatialTrajectoryScreening(
    object = object_t269, 
    id = id, # ID of the spatial trajectory
    variables = input_genes # the variables/genes to include in the screening 
  )

class(sts_out)
```

Example 20 (unknown):
```unknown
spatialTrajectoryScreening()
```

Example 21 (unknown):
```unknown
SpatialTrajectoryScreening
```

Example 22 (unknown):
```unknown
object_t269 <- spatialTrajectoryScreening(object = object_t269, id = id, ...)
```

Example 23 (unknown):
```unknown
sign_df <- 
  sts_out@results$significance %>% 
  filter(fdr < 0.05)

# show significance data.frame
sign_df
```

Example 24 (r):
```r
sign_df <- 
  sts_out@results$significance %>% 
  filter(fdr < 0.05)

# show significance data.frame
sign_df
```

Example 25 (r):
```r
sign_df <- 
  sts_out@results$significance %>% 
  filter(fdr < 0.05)

# show significance data.frame
sign_df
```

Example 26 (unknown):
```unknown
## # A tibble: 1,492 × 6
##    variables  rel_var tot_var p_value norm_var     fdr
##    <chr>        <dbl>   <dbl>   <dbl>    <dbl>   <dbl>
##  1 A1BG        -0.597    7.77  0.0007    0.155 0.00143
##  2 A2M         -0.348    6.19  0         0.124 0      
##  3 ABAT        -0.372    8.68  0.0063    0.174 0.00988
##  4 ABCD3       -0.282    9.26  0.0215    0.185 0.0292 
##  5 ABHD17C     -0.471    9.32  0.0233    0.186 0.0310 
##  6 ABHD2       -0.552    6.60  0         0.132 0      
##  7 ABL1        -0.671    9.59  0.0354    0.192 0.0444 
##  8 AC104986.2  -0.458    8.25  0.0021    0.165 0.00369
##  9 ACAD8       -0.631    8.29  0.0024    0.166 0.00418
## 10 ACBD6       -0.761    8.87  0.0105    0.177 0.0156 
## # ℹ 1,482 more rows
```

Example 27 (unknown):
```unknown
## # A tibble: 1,492 × 6
##    variables  rel_var tot_var p_value norm_var     fdr
##    <chr>        <dbl>   <dbl>   <dbl>    <dbl>   <dbl>
##  1 A1BG        -0.597    7.77  0.0007    0.155 0.00143
##  2 A2M         -0.348    6.19  0         0.124 0      
##  3 ABAT        -0.372    8.68  0.0063    0.174 0.00988
##  4 ABCD3       -0.282    9.26  0.0215    0.185 0.0292 
##  5 ABHD17C     -0.471    9.32  0.0233    0.186 0.0310 
##  6 ABHD2       -0.552    6.60  0         0.132 0      
##  7 ABL1        -0.671    9.59  0.0354    0.192 0.0444 
##  8 AC104986.2  -0.458    8.25  0.0021    0.165 0.00369
##  9 ACAD8       -0.631    8.29  0.0024    0.166 0.00418
## 10 ACBD6       -0.761    8.87  0.0105    0.177 0.0156 
## # ℹ 1,482 more rows
```

Example 28 (unknown):
```unknown
# extract variables names
non_random <- getSgsResultsVec(sts_out) %>% head(4)

trajectory_add_on <- 
  ggpLayerSpatialTrajectories(object = object_t269, ids = "horizontal_mid")

plotSurfaceComparison(
  object = object_t269,
  color_by = non_random,
  pt_clrsp = "Reds 3",
  outline = T,
  nrow = 1
  ) + 
  trajectory_add_on
```

Example 29 (r):
```r
# extract variables names
non_random <- getSgsResultsVec(sts_out) %>% head(4)

trajectory_add_on <- 
  ggpLayerSpatialTrajectories(object = object_t269, ids = "horizontal_mid")

plotSurfaceComparison(
  object = object_t269,
  color_by = non_random,
  pt_clrsp = "Reds 3",
  outline = T,
  nrow = 1
  ) + 
  trajectory_add_on
```

Example 30 (r):
```r
# extract variables names
non_random <- getSgsResultsVec(sts_out) %>% head(4)

trajectory_add_on <- 
  ggpLayerSpatialTrajectories(object = object_t269, ids = "horizontal_mid")

plotSurfaceComparison(
  object = object_t269,
  color_by = non_random,
  pt_clrsp = "Reds 3",
  outline = T,
  nrow = 1
  ) + 
  trajectory_add_on
```

Example 31 (unknown):
```unknown
plotStsLineplot(object_t269, variables = non_random, id = "horizontal_mid", line_color = "red", nrow = 1)
```

Example 32 (r):
```r
plotStsLineplot(object_t269, variables = non_random, id = "horizontal_mid", line_color = "red", nrow = 1)
```

Example 33 (r):
```r
plotStsLineplot(object_t269, variables = non_random, id = "horizontal_mid", line_color = "red", nrow = 1)
```

Example 34 (unknown):
```unknown
# extract random variable names 
random <- 
  sts_out@results$significance %>% 
  filter(fdr > 0.05) %>% 
  slice_max(tot_var, n = 4) %>% 
  pull(variables) %>% 
  head(4)

plotSurfaceComparison(
  object = object_t269,
  color_by = random,
  pt_clrsp = "BuPu",
  outline = T, 
  nrow = 1
  ) + 
  trajectory_add_on
```

Example 35 (r):
```r
# extract random variable names 
random <- 
  sts_out@results$significance %>% 
  filter(fdr > 0.05) %>% 
  slice_max(tot_var, n = 4) %>% 
  pull(variables) %>% 
  head(4)

plotSurfaceComparison(
  object = object_t269,
  color_by = random,
  pt_clrsp = "BuPu",
  outline = T, 
  nrow = 1
  ) + 
  trajectory_add_on
```

Example 36 (r):
```r
# extract random variable names 
random <- 
  sts_out@results$significance %>% 
  filter(fdr > 0.05) %>% 
  slice_max(tot_var, n = 4) %>% 
  pull(variables) %>% 
  head(4)

plotSurfaceComparison(
  object = object_t269,
  color_by = random,
  pt_clrsp = "BuPu",
  outline = T, 
  nrow = 1
  ) + 
  trajectory_add_on
```

Example 37 (unknown):
```unknown
plotStsLineplot(object_t269, variables = random, id = "horizontal_mid", line_color = "blue", nrow = 1)
```

Example 38 (r):
```r
plotStsLineplot(object_t269, variables = random, id = "horizontal_mid", line_color = "blue", nrow = 1)
```

Example 39 (r):
```r
plotStsLineplot(object_t269, variables = random, id = "horizontal_mid", line_color = "blue", nrow = 1)
```

Example 40 (unknown):
```unknown
sts_out@results$significance
```

Example 41 (unknown):
```unknown
# left plot
plotStsLineplot(object_t269, variables = "LEPROT", line_color = "blue", id = "horizontal_mid") + 
  ggplot2::geom_point()

# right plot
plotStsLineplot(object_t269, variables = "SHISA5", line_color = "red", id = "horizontal_mid") + 
  ggplot2::geom_point()
```

Example 42 (r):
```r
# left plot
plotStsLineplot(object_t269, variables = "LEPROT", line_color = "blue", id = "horizontal_mid") + 
  ggplot2::geom_point()

# right plot
plotStsLineplot(object_t269, variables = "SHISA5", line_color = "red", id = "horizontal_mid") + 
  ggplot2::geom_point()
```

Example 43 (r):
```r
# left plot
plotStsLineplot(object_t269, variables = "LEPROT", line_color = "blue", id = "horizontal_mid") + 
  ggplot2::geom_point()

# right plot
plotStsLineplot(object_t269, variables = "SHISA5", line_color = "red", id = "horizontal_mid") + 
  ggplot2::geom_point()
```

Example 44 (unknown):
```unknown
showModels(nrow = 4) + 
  labs(x = "Distance along Trajectory [%]")
```

Example 45 (r):
```r
showModels(nrow = 4) + 
  labs(x = "Distance along Trajectory [%]")
```

Example 46 (r):
```r
showModels(nrow = 4) + 
  labs(x = "Distance along Trajectory [%]")
```

Example 47 (unknown):
```unknown
best_fits <- 
  sts_out@results$model_fits %>% 
  filter(variables %in% sign_df[["variables"]]) %>% 
  group_by(variables) %>% 
  slice_min(mae, n = 1)

best_fits
```

Example 48 (r):
```r
best_fits <- 
  sts_out@results$model_fits %>% 
  filter(variables %in% sign_df[["variables"]]) %>% 
  group_by(variables) %>% 
  slice_min(mae, n = 1)

best_fits
```

Example 49 (r):
```r
best_fits <- 
  sts_out@results$model_fits %>% 
  filter(variables %in% sign_df[["variables"]]) %>% 
  group_by(variables) %>% 
  slice_min(mae, n = 1)

best_fits
```

Example 50 (unknown):
```unknown
## # A tibble: 1,492 × 4
## # Groups:   variables [1,492]
##    variables  models              mae  rmse
##    <chr>      <chr>             <dbl> <dbl>
##  1 A1BG       descending_linear 0.172 0.216
##  2 A2M        descending_linear 0.172 0.218
##  3 ABAT       descending_linear 0.193 0.246
##  4 ABCD3      descending_linear 0.215 0.253
##  5 ABHD17C    descending_linear 0.201 0.260
##  6 ABHD2      descending_linear 0.181 0.217
##  7 ABL1       descending_linear 0.179 0.225
##  8 AC104986.2 descending_linear 0.196 0.235
##  9 ACAD8      descending_linear 0.171 0.212
## 10 ACBD6      descending_linear 0.240 0.281
## # ℹ 1,482 more rows
```

Example 51 (unknown):
```unknown
## # A tibble: 1,492 × 4
## # Groups:   variables [1,492]
##    variables  models              mae  rmse
##    <chr>      <chr>             <dbl> <dbl>
##  1 A1BG       descending_linear 0.172 0.216
##  2 A2M        descending_linear 0.172 0.218
##  3 ABAT       descending_linear 0.193 0.246
##  4 ABCD3      descending_linear 0.215 0.253
##  5 ABHD17C    descending_linear 0.201 0.260
##  6 ABHD2      descending_linear 0.181 0.217
##  7 ABL1       descending_linear 0.179 0.225
##  8 AC104986.2 descending_linear 0.196 0.235
##  9 ACAD8      descending_linear 0.171 0.212
## 10 ACBD6      descending_linear 0.240 0.281
## # ℹ 1,482 more rows
```

Example 52 (unknown):
```unknown
best_fits_by_model <- 
  group_by(best_fits, models) %>% 
  slice_min(mae, n = 1) %>% 
  filter(rmse < 0.2) # threshold suggestions for root mean squared error

best_fits_by_model
```

Example 53 (r):
```r
best_fits_by_model <- 
  group_by(best_fits, models) %>% 
  slice_min(mae, n = 1) %>% 
  filter(rmse < 0.2) # threshold suggestions for root mean squared error

best_fits_by_model
```

Example 54 (r):
```r
best_fits_by_model <- 
  group_by(best_fits, models) %>% 
  slice_min(mae, n = 1) %>% 
  filter(rmse < 0.2) # threshold suggestions for root mean squared error

best_fits_by_model
```

Example 55 (unknown):
```unknown
## # A tibble: 6 × 4
## # Groups:   models [6]
##   variables models               mae  rmse
##   <chr>     <chr>              <dbl> <dbl>
## 1 VGF       ascending_gradual  0.110 0.171
## 2 ARC       ascending_linear   0.132 0.184
## 3 RDH10     descending_gradual 0.133 0.163
## 4 SIPA1L2   descending_linear  0.112 0.141
## 5 SELENOP   peak_moderate      0.121 0.145
## 6 MOBP      peak_sharp         0.124 0.155
```

Example 56 (unknown):
```unknown
## # A tibble: 6 × 4
## # Groups:   models [6]
##   variables models               mae  rmse
##   <chr>     <chr>              <dbl> <dbl>
## 1 VGF       ascending_gradual  0.110 0.171
## 2 ARC       ascending_linear   0.132 0.184
## 3 RDH10     descending_gradual 0.133 0.163
## 4 SIPA1L2   descending_linear  0.112 0.141
## 5 SELENOP   peak_moderate      0.121 0.145
## 6 MOBP      peak_sharp         0.124 0.155
```

Example 57 (unknown):
```unknown
plotSurfaceComparison(
  object = object_t269, 
  color_by = best_fits_by_model[["variables"]], 
  outline = TRUE, 
  display_image = FALSE, 
  pt_clrsp = "Reds 3", 
  nrow = 2
  ) + 
  trajectory_add_on
```

Example 58 (r):
```r
plotSurfaceComparison(
  object = object_t269, 
  color_by = best_fits_by_model[["variables"]], 
  outline = TRUE, 
  display_image = FALSE, 
  pt_clrsp = "Reds 3", 
  nrow = 2
  ) + 
  trajectory_add_on
```

Example 59 (r):
```r
plotSurfaceComparison(
  object = object_t269, 
  color_by = best_fits_by_model[["variables"]], 
  outline = TRUE, 
  display_image = FALSE, 
  pt_clrsp = "Reds 3", 
  nrow = 2
  ) + 
  trajectory_add_on
```

Example 60 (unknown):
```unknown
plotStsLineplot(
  object = object_t269, 
  variables = best_fits_by_model[["variables"]], 
  id = "horizontal_mid", 
  line_color = "red", 
  nrow = 2
)
```

Example 61 (r):
```r
plotStsLineplot(
  object = object_t269, 
  variables = best_fits_by_model[["variables"]], 
  id = "horizontal_mid", 
  line_color = "red", 
  nrow = 2
)
```

Example 62 (r):
```r
plotStsLineplot(
  object = object_t269, 
  variables = best_fits_by_model[["variables"]], 
  id = "horizontal_mid", 
  line_color = "red", 
  nrow = 2
)
```

---

## Spatial Segmentation • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/spatial-segmentation.html

**Contents:**
- Spatial Segmentation
  - 1. Introduction
- 2. Create spatial segmentation variables
- 3. Data storage
- 4. Working with segmentation variables

Spatial transcriptomic samples come along with an underlying histology image. To integrate the histological classification of the area a specific observations covers, the sample can be manually segmented with SPATA2. As an example we are using a spatial transcriptomic sample of a central nervous system malignancy that features three different, adjacent histological areas: Tumor, a transition zone as well as infiltrated cortex.

Spatial segmentation, or sometimes referred to as manual annotation, means to create grouping variables that assign a label to each observation based on the histomorphological features of the image. In the example object of sample UKF269T, we provide such a variable. We just named it histology.

To create a spatial segmentation variabl as displayed in the figure above yourself, use the function createSpatialSegmentation(). This animation exemplifies the workflow:

To create a new segmentation variable click on ‘Create new segmentation variable’. You are then prompted to enter the name that you want to give the new variable. Here, we simply call it example_spat_segm. After clicking on ‘Add segmentation variable a new’ variable is created in the meta data.frame and all of it’s values are ‘unnamed’. This is the default, has we haven’t segmented anything yet. Working on segmentation variables means to consecutively label all observations depending on the histological area they cover. To achieve this, encircle the areas that you want to label on the Interaction-plot. Start drawing by double clicking on the plot or with the shortcut on your keyboard d. If you are drawing the plot tells you. By double-clicking again you leave the drawing mode. This can be used to zoom in or out to reorientate. If you double-click again the endpoint of the line drawn will connect to the position of your cursor and you can continue drawing. Encircle the area till start and endpoint of the line are close enough to be connected such that the circle closes. To close the circle click on ‘Highlight’. This highlights the observations that are encircled this way. After highlighting the observations the name that you want to label them with can be entered below the ‘Highlight’-button. Click on ‘Name’ to save the results. The results should be immediately displayed in the plot on the left. This can be done over and over again till you are satisfied. Note that the label you gave a observation is overwritten if you include it again in another area.

If you run the function with your own SPATA2 object for the first time, there is no plot displayed on the left. This is because there is currently no segmentation variable in the meta data.frame that can be worked on. In this example, we have already created the spatial segmentation variable histology. And do not bother to much with single data points your drawn polygons omit. The function dissolveGroups() might spare you time and trouble.

Furthermore, as the video below exemplifies, you can draw multiple outlines at the same time and give them one single label. On top of that, you can draw “holes” inside outlines. Note that outlines must not intersect!

Grouping variables in transcriptomic studies are often created by cluster algorithms and are stored in form of factors in the meta data.frame. As spatial segmentation variables are grouping variables, too, they are stored there as well.

Segmentation variables can be used like any other grouping variable and are usually referred to via the arguments group_by, grouping_variable or across.

Since the new spatial segmentation variable is a meta feature as any other grouping variables the same rules and options apply to it getGroupNames(), renameGroups(), relevelGroups().

Spatial segmentation variables can be also used to conduct DEA and GSEA based on histology and access results in plotting functions.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
spatial-segmentation.Rmd
```

Example 2 (unknown):
```unknown
# load required packages
library(tidyverse)
library(SPATA2)

# load SPATA2 inbuilt data 
object_t269 <- loadExampleObject("UKF269T", meta = TRUE, process = TRUE)
```

Example 3 (r):
```r
# load required packages
library(tidyverse)
library(SPATA2)

# load SPATA2 inbuilt data 
object_t269 <- loadExampleObject("UKF269T", meta = TRUE, process = TRUE)
```

Example 4 (r):
```r
# load required packages
library(tidyverse)
library(SPATA2)

# load SPATA2 inbuilt data 
object_t269 <- loadExampleObject("UKF269T", meta = TRUE, process = TRUE)
```

Example 5 (unknown):
```unknown
# variables that have been created using spatial segmentation
# curently only one: "histology"
getSpatSegmVarNames(object_t269)
```

Example 6 (r):
```r
# variables that have been created using spatial segmentation
# curently only one: "histology"
getSpatSegmVarNames(object_t269)
```

Example 7 (r):
```r
# variables that have been created using spatial segmentation
# curently only one: "histology"
getSpatSegmVarNames(object_t269)
```

Example 8 (unknown):
```unknown
## [1] "histology"
```

Example 9 (unknown):
```unknown
## [1] "histology"
```

Example 10 (unknown):
```unknown
# plot the histology image in coordinates frame
plotImage(object_t269) + 
  ggpLayerFrameByCoords(object_t269)

# grouping variable created with spatial segmentation
plotSurface(object_t269, color_by = "histology")
```

Example 11 (r):
```r
# plot the histology image in coordinates frame
plotImage(object_t269) + 
  ggpLayerFrameByCoords(object_t269)

# grouping variable created with spatial segmentation
plotSurface(object_t269, color_by = "histology")
```

Example 12 (r):
```r
# plot the histology image in coordinates frame
plotImage(object_t269) + 
  ggpLayerFrameByCoords(object_t269)

# grouping variable created with spatial segmentation
plotSurface(object_t269, color_by = "histology")
```

Example 13 (unknown):
```unknown
createSpatialSegmentation()
```

Example 14 (unknown):
```unknown
object_t269 <- createSpatialSegmentation(object_t269)
```

Example 15 (r):
```r
object_t269 <- createSpatialSegmentation(object_t269)
```

Example 16 (r):
```r
object_t269 <- createSpatialSegmentation(object_t269)
```

Example 17 (unknown):
```unknown
dissolveGroups()
```

Example 18 (unknown):
```unknown
object_t313 <- loadExampleObject("UKFT313", process = TRUE)

object_t313 <- createSpatialSegmentation(object_t313)
```

Example 19 (r):
```r
object_t313 <- loadExampleObject("UKFT313", process = TRUE)

object_t313 <- createSpatialSegmentation(object_t313)
```

Example 20 (r):
```r
object_t313 <- loadExampleObject("UKFT313", process = TRUE)

object_t313 <- createSpatialSegmentation(object_t313)
```

Example 21 (unknown):
```unknown
# show all grouping (factor) variables in the meta data.frame
getMetaDf(object_t269) %>%
  select(barcodes, where(is.factor))
```

Example 22 (r):
```r
# show all grouping (factor) variables in the meta data.frame
getMetaDf(object_t269) %>%
  select(barcodes, where(is.factor))
```

Example 23 (r):
```r
# show all grouping (factor) variables in the meta data.frame
getMetaDf(object_t269) %>%
  select(barcodes, where(is.factor))
```

Example 24 (unknown):
```unknown
## # A tibble: 3,213 × 6
##    barcodes           tissue_section   seurat_clusters histology  bayes_space
##    <chr>              <fct>            <fct>           <fct>      <fct>      
##  1 GTAGCGCTGTTGTAGT-1 tissue_section_1 1               tumor      2          
##  2 TTGTTTGTGTAAATTC-1 tissue_section_1 1               tumor      2          
##  3 CGTAGCGCCGACGTTG-1 tissue_section_1 2               tumor      2          
##  4 GTAGACAACCGATGAA-1 tissue_section_1 2               tumor      2          
##  5 ACAGATTAGGTTAGTG-1 tissue_section_1 9               tumor      2          
##  6 TGAGATCAAATACTCA-1 tissue_section_1 2               tumor      4          
##  7 CTGGTCCTAACTTGGC-1 tissue_section_1 9               tumor      4          
##  8 TGCACGAGTCGGCAGC-1 tissue_section_1 7               tumor      4          
##  9 ATAGTCTTTGACGTGC-1 tissue_section_1 9               transition 4          
## 10 GGGTGGTCCAGCCTGT-1 tissue_section_1 4               transition 4          
## # ℹ 3,203 more rows
## # ℹ 1 more variable: example_spat_segm <fct>
```

Example 25 (unknown):
```unknown
## # A tibble: 3,213 × 6
##    barcodes           tissue_section   seurat_clusters histology  bayes_space
##    <chr>              <fct>            <fct>           <fct>      <fct>      
##  1 GTAGCGCTGTTGTAGT-1 tissue_section_1 1               tumor      2          
##  2 TTGTTTGTGTAAATTC-1 tissue_section_1 1               tumor      2          
##  3 CGTAGCGCCGACGTTG-1 tissue_section_1 2               tumor      2          
##  4 GTAGACAACCGATGAA-1 tissue_section_1 2               tumor      2          
##  5 ACAGATTAGGTTAGTG-1 tissue_section_1 9               tumor      2          
##  6 TGAGATCAAATACTCA-1 tissue_section_1 2               tumor      4          
##  7 CTGGTCCTAACTTGGC-1 tissue_section_1 9               tumor      4          
##  8 TGCACGAGTCGGCAGC-1 tissue_section_1 7               tumor      4          
##  9 ATAGTCTTTGACGTGC-1 tissue_section_1 9               transition 4          
## 10 GGGTGGTCCAGCCTGT-1 tissue_section_1 4               transition 4          
## # ℹ 3,203 more rows
## # ℹ 1 more variable: example_spat_segm <fct>
```

Example 26 (python):
```python
# obtain only names from variables created with spatial segmentation
spat_segm_vars <- getSpatSegmVarNames(object_t269)

spat_segm_vars
```

Example 27 (r):
```r
# obtain only names from variables created with spatial segmentation
spat_segm_vars <- getSpatSegmVarNames(object_t269)

spat_segm_vars
```

Example 28 (r):
```r
# obtain only names from variables created with spatial segmentation
spat_segm_vars <- getSpatSegmVarNames(object_t269)

spat_segm_vars
```

Example 29 (unknown):
```unknown
## [1] "histology"         "example_spat_segm"
```

Example 30 (unknown):
```unknown
## [1] "histology"         "example_spat_segm"
```

Example 31 (unknown):
```unknown
# show only variables that have been created by spatial segmentation
getMetaDf(object_t269) %>% 
  select(barcodes, all_of(spat_segm_vars))
```

Example 32 (r):
```r
# show only variables that have been created by spatial segmentation
getMetaDf(object_t269) %>% 
  select(barcodes, all_of(spat_segm_vars))
```

Example 33 (r):
```r
# show only variables that have been created by spatial segmentation
getMetaDf(object_t269) %>% 
  select(barcodes, all_of(spat_segm_vars))
```

Example 34 (unknown):
```unknown
## # A tibble: 3,213 × 3
##    barcodes           histology  example_spat_segm
##    <chr>              <fct>      <fct>            
##  1 GTAGCGCTGTTGTAGT-1 tumor      unnamed          
##  2 TTGTTTGTGTAAATTC-1 tumor      unnamed          
##  3 CGTAGCGCCGACGTTG-1 tumor      unnamed          
##  4 GTAGACAACCGATGAA-1 tumor      unnamed          
##  5 ACAGATTAGGTTAGTG-1 tumor      unnamed          
##  6 TGAGATCAAATACTCA-1 tumor      unnamed          
##  7 CTGGTCCTAACTTGGC-1 tumor      unnamed          
##  8 TGCACGAGTCGGCAGC-1 tumor      unnamed          
##  9 ATAGTCTTTGACGTGC-1 transition unnamed          
## 10 GGGTGGTCCAGCCTGT-1 transition unnamed          
## # ℹ 3,203 more rows
```

Example 35 (unknown):
```unknown
## # A tibble: 3,213 × 3
##    barcodes           histology  example_spat_segm
##    <chr>              <fct>      <fct>            
##  1 GTAGCGCTGTTGTAGT-1 tumor      unnamed          
##  2 TTGTTTGTGTAAATTC-1 tumor      unnamed          
##  3 CGTAGCGCCGACGTTG-1 tumor      unnamed          
##  4 GTAGACAACCGATGAA-1 tumor      unnamed          
##  5 ACAGATTAGGTTAGTG-1 tumor      unnamed          
##  6 TGAGATCAAATACTCA-1 tumor      unnamed          
##  7 CTGGTCCTAACTTGGC-1 tumor      unnamed          
##  8 TGCACGAGTCGGCAGC-1 tumor      unnamed          
##  9 ATAGTCTTTGACGTGC-1 transition unnamed          
## 10 GGGTGGTCCAGCCTGT-1 transition unnamed          
## # ℹ 3,203 more rows
```

Example 36 (python):
```python
# visualize the (unfinished) spatial segmentation variable 
# from the gif above
plotSurface(object_t269, color_by = "example_spat_segm", clrp_adjust = c("unnamed" = "lightgrey"))
```

Example 37 (r):
```r
# visualize the (unfinished) spatial segmentation variable 
# from the gif above
plotSurface(object_t269, color_by = "example_spat_segm", clrp_adjust = c("unnamed" = "lightgrey"))
```

Example 38 (r):
```r
# visualize the (unfinished) spatial segmentation variable 
# from the gif above
plotSurface(object_t269, color_by = "example_spat_segm", clrp_adjust = c("unnamed" = "lightgrey"))
```

Example 39 (unknown):
```unknown
grouping_variable
```

Example 40 (unknown):
```unknown
# histology variable is a grouping option ...
getGroupingOptions(object_t269)
```

Example 41 (r):
```r
# histology variable is a grouping option ...
getGroupingOptions(object_t269)
```

Example 42 (r):
```r
# histology variable is a grouping option ...
getGroupingOptions(object_t269)
```

Example 43 (unknown):
```unknown
##              factor              factor              factor              factor 
##    "tissue_section"   "seurat_clusters"         "histology"       "bayes_space" 
##              factor 
## "example_spat_segm"
```

Example 44 (unknown):
```unknown
##              factor              factor              factor              factor 
##    "tissue_section"   "seurat_clusters"         "histology"       "bayes_space" 
##              factor 
## "example_spat_segm"
```

Example 45 (python):
```python
# but not all grouping options derive from spatial segmentation
getSpatSegmVarNames(object_t269)
```

Example 46 (r):
```r
# but not all grouping options derive from spatial segmentation
getSpatSegmVarNames(object_t269)
```

Example 47 (r):
```r
# but not all grouping options derive from spatial segmentation
getSpatSegmVarNames(object_t269)
```

Example 48 (unknown):
```unknown
## [1] "histology"         "example_spat_segm"
```

Example 49 (unknown):
```unknown
## [1] "histology"         "example_spat_segm"
```

Example 50 (unknown):
```unknown
getGroupNames()
```

Example 51 (unknown):
```unknown
renameGroups()
```

Example 52 (unknown):
```unknown
relevelGroups()
```

Example 53 (unknown):
```unknown
# check group (segment) names
getGroupNames(object_t269, grouping = "histology")
```

Example 54 (r):
```r
# check group (segment) names
getGroupNames(object_t269, grouping = "histology")
```

Example 55 (r):
```r
# check group (segment) names
getGroupNames(object_t269, grouping = "histology")
```

Example 56 (unknown):
```unknown
## [1] "tumor"       "transition"  "infiltrated"
```

Example 57 (unknown):
```unknown
## [1] "tumor"       "transition"  "infiltrated"
```

Example 58 (unknown):
```unknown
# rename groups (only temporary without storing the results)
renameGroups(object_t269, grouping_variable = "histology", "tumor_renamed" = "tumor") %>% 
  plotSurface(object = ., color_by = "histology", pt_clrp = "npg")
```

Example 59 (r):
```r
# rename groups (only temporary without storing the results)
renameGroups(object_t269, grouping_variable = "histology", "tumor_renamed" = "tumor") %>% 
  plotSurface(object = ., color_by = "histology", pt_clrp = "npg")
```

Example 60 (r):
```r
# rename groups (only temporary without storing the results)
renameGroups(object_t269, grouping_variable = "histology", "tumor_renamed" = "tumor") %>% 
  plotSurface(object = ., color_by = "histology", pt_clrp = "npg")
```

Example 61 (unknown):
```unknown
# run DEA based on histology
object_t269 <- runDEA(object = object_t269, across = "histology")

plotDeaVolcano(
  object = object_t269,
  across = "histology", 
  use_pseudolog = TRUE, 
  label_genes = c("EGFR", "MBP", "SNAP25")
  )
```

Example 62 (r):
```r
# run DEA based on histology
object_t269 <- runDEA(object = object_t269, across = "histology")

plotDeaVolcano(
  object = object_t269,
  across = "histology", 
  use_pseudolog = TRUE, 
  label_genes = c("EGFR", "MBP", "SNAP25")
  )
```

Example 63 (r):
```r
# run DEA based on histology
object_t269 <- runDEA(object = object_t269, across = "histology")

plotDeaVolcano(
  object = object_t269,
  across = "histology", 
  use_pseudolog = TRUE, 
  label_genes = c("EGFR", "MBP", "SNAP25")
  )
```

Example 64 (unknown):
```unknown
plotSurfaceComparison(object_t269, color_by = c("EGFR", "MBP", "SNAP25"), nrow = 1)
```

Example 65 (r):
```r
plotSurfaceComparison(object_t269, color_by = c("EGFR", "MBP", "SNAP25"), nrow = 1)
```

Example 66 (r):
```r
plotSurfaceComparison(object_t269, color_by = c("EGFR", "MBP", "SNAP25"), nrow = 1)
```

Example 67 (unknown):
```unknown
plotBoxplot(object_t269, variables = c("EGFR", "MBP", "SNAP25"), across = "histology", nrow = 1, clrp = "npg")
```

Example 68 (r):
```r
plotBoxplot(object_t269, variables = c("EGFR", "MBP", "SNAP25"), across = "histology", nrow = 1, clrp = "npg")
```

Example 69 (r):
```r
plotBoxplot(object_t269, variables = c("EGFR", "MBP", "SNAP25"), across = "histology", nrow = 1, clrp = "npg")
```

---

## Surface Plotting • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/plotting-surface.html

**Contents:**
- Surface Plotting
- 1. Introduction
- 2. Basic surface plots one by one
  - 2.1 Categorical data
  - 2.2 Continuous data on the surface
    - 2.2.1 Variable transformation
    - 2.2.2 Tissue outline
    - 2.2.3 Spatial smoothing
- 3. Surface plots in comparison

Surface plotting allows to visualize the barcode-spot’s information with a spatial dimension. Behind the scenes they are scatterplots whereby the x-aesthetic and y-aesthetic of the plot is mapped to the respective coordinate-variable. SPATA2 offers a variety of functions and options to visualize expression of genes or other variables on the surface of the tissue sample.

The most important function to visualize gene expression on top of the slide is plotSurface(). It comes with a variety of options for the plotting of both, continuous and categorical data.

Categorical data includes usually grouping of spots via clustering or spatial manual annotation.

Using pt_clrp you can adjust the color palette used to display the groups. The following are predefined within SPATA2 and can be used by referring to them by name. Inspect them via showColorPalettes(). To adjust single colors of groups use the clrp_adjust argument.

You can use the ggpLayerGroupOutline() function to highlight the spatial extent of groups from the same or from other grouping variables. Note, that ggpLayerGroupOutline() outlines observations of one and the same group. Use ggpLayerSpatAnnOutline() to outline spatial annotations.

Continuous data, such as gene expression, gene set expression, RNA-count etc. Albeit viridis spectra are a commonly used you might want to try different ones. The color spectra implemented in SPATA2 can be obtained via validColorSpectra() and inspected via showColorSpectra().

The plot below does not look insightful due to the distribution of the plotted variable. The argument transform_with allows to perform mathematical transformation before plotting if needed. As n_counts_gene is not normally distributed you might want to transform it to better visualize important information.

Color spectra that plot against white require to outline the tissue. Use ggpLayerTissueOutline() for that matter.

Smoothing of continuous variables is possible, too. Use smooth and smooth_span for that matter.

In order to quickly compare the spatial distribution of a set of variables of the same kind use plotSurfaceComparison().

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
plotting-surface.Rmd
```

Example 2 (unknown):
```unknown
# load required packages
library(SPATA2)
library(tidyverse)

# load object and process for this tutorial
object_t313 <- 
  loadExampleObject("UKF313T", process = TRUE, meta = TRUE) %>% 
  spatialAnnotationToGrouping(
    object = .,
    ids = c("necrotic_area", "necrotic_edge", "necrotic_edge2"),
    grouping_name = "histology", 
    inside = "necrotic",
    outside = "vivid"
    )

object_t313 <- setDefault(object_t313, display_image = FALSE)

plotImage(object_t313)
```

Example 3 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load object and process for this tutorial
object_t313 <- 
  loadExampleObject("UKF313T", process = TRUE, meta = TRUE) %>% 
  spatialAnnotationToGrouping(
    object = .,
    ids = c("necrotic_area", "necrotic_edge", "necrotic_edge2"),
    grouping_name = "histology", 
    inside = "necrotic",
    outside = "vivid"
    )

object_t313 <- setDefault(object_t313, display_image = FALSE)

plotImage(object_t313)
```

Example 4 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load object and process for this tutorial
object_t313 <- 
  loadExampleObject("UKF313T", process = TRUE, meta = TRUE) %>% 
  spatialAnnotationToGrouping(
    object = .,
    ids = c("necrotic_area", "necrotic_edge", "necrotic_edge2"),
    grouping_name = "histology", 
    inside = "necrotic",
    outside = "vivid"
    )

object_t313 <- setDefault(object_t313, display_image = FALSE)

plotImage(object_t313)
```

Example 5 (unknown):
```unknown
plotSurface()
```

Example 6 (unknown):
```unknown
plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "uc"
)

plotSurface(
  object = object_t313, 
  color_by = "histology", 
  pt_clrp = "npg"
)
```

Example 7 (r):
```r
plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "uc"
)

plotSurface(
  object = object_t313, 
  color_by = "histology", 
  pt_clrp = "npg"
)
```

Example 8 (r):
```r
plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "uc"
)

plotSurface(
  object = object_t313, 
  color_by = "histology", 
  pt_clrp = "npg"
)
```

Example 9 (unknown):
```unknown
showColorPalettes()
```

Example 10 (unknown):
```unknown
clrp_adjust
```

Example 11 (unknown):
```unknown
plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "jama", 
  clrp_adjust = c("B5" = "black") # for single adjustments
)

plotSurface(
  object = object_t313, 
  color_by = "histology", 
  pt_clrp = "npg", 
  clrp_adjust = c("necrotic" = "black", "vivid" = "forestgreen") # ... or for multiple/all
)
```

Example 12 (r):
```r
plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "jama", 
  clrp_adjust = c("B5" = "black") # for single adjustments
)

plotSurface(
  object = object_t313, 
  color_by = "histology", 
  pt_clrp = "npg", 
  clrp_adjust = c("necrotic" = "black", "vivid" = "forestgreen") # ... or for multiple/all
)
```

Example 13 (r):
```r
plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "jama", 
  clrp_adjust = c("B5" = "black") # for single adjustments
)

plotSurface(
  object = object_t313, 
  color_by = "histology", 
  pt_clrp = "npg", 
  clrp_adjust = c("necrotic" = "black", "vivid" = "forestgreen") # ... or for multiple/all
)
```

Example 14 (unknown):
```unknown
ggpLayerGroupOutline()
```

Example 15 (unknown):
```unknown
ggpLayerGroupOutline()
```

Example 16 (unknown):
```unknown
ggpLayerSpatAnnOutline()
```

Example 17 (unknown):
```unknown
# creates ggproto objects that can be added via `+`
necrosis_outline <- 
  ggpLayerGroupOutline(
    object = object_t313, 
    grouping = "histology",
    group_subset = "necrotic", 
    line_size = 1.5
  ) 

cluster_outline <- 
  ggpLayerGroupOutline(
    object = object_t313, 
    grouping = "bayes_space",
    group_subset = c("B1", "B6"), 
    line_size = 1.5
  ) 

# plot with additional layers
plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "uc"
) + 
  cluster_outline + 
  labs(subtitle = "Cluster Outline")


plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "uc"
) + 
  necrosis_outline + 
  labs(subtitle = "Necrosis Outline")
```

Example 18 (r):
```r
# creates ggproto objects that can be added via `+`
necrosis_outline <- 
  ggpLayerGroupOutline(
    object = object_t313, 
    grouping = "histology",
    group_subset = "necrotic", 
    line_size = 1.5
  ) 

cluster_outline <- 
  ggpLayerGroupOutline(
    object = object_t313, 
    grouping = "bayes_space",
    group_subset = c("B1", "B6"), 
    line_size = 1.5
  ) 

# plot with additional layers
plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "uc"
) + 
  cluster_outline + 
  labs(subtitle = "Cluster Outline")


plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "uc"
) + 
  necrosis_outline + 
  labs(subtitle = "Necrosis Outline")
```

Example 19 (r):
```r
# creates ggproto objects that can be added via `+`
necrosis_outline <- 
  ggpLayerGroupOutline(
    object = object_t313, 
    grouping = "histology",
    group_subset = "necrotic", 
    line_size = 1.5
  ) 

cluster_outline <- 
  ggpLayerGroupOutline(
    object = object_t313, 
    grouping = "bayes_space",
    group_subset = c("B1", "B6"), 
    line_size = 1.5
  ) 

# plot with additional layers
plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "uc"
) + 
  cluster_outline + 
  labs(subtitle = "Cluster Outline")


plotSurface(
  object = object_t313, 
  color_by = "bayes_space", 
  pt_clrp = "uc"
) + 
  necrosis_outline + 
  labs(subtitle = "Necrosis Outline")
```

Example 20 (unknown):
```unknown
validColorSpectra()
```

Example 21 (unknown):
```unknown
showColorSpectra()
```

Example 22 (unknown):
```unknown
plotSurface(
  object = object_t313,
  color_by = "HM_HYPOXIA", 
  pt_clrsp = "inferno" 
)  

plotSurface(
  object = object_t313,
  color_by = "HM_HYPOXIA",
  alpha_by = "HM_HYPOXIA", # use alpha, too 
  pt_clrsp = "inferno", 
  display_image = TRUE
)
```

Example 23 (r):
```r
plotSurface(
  object = object_t313,
  color_by = "HM_HYPOXIA", 
  pt_clrsp = "inferno" 
)  

plotSurface(
  object = object_t313,
  color_by = "HM_HYPOXIA",
  alpha_by = "HM_HYPOXIA", # use alpha, too 
  pt_clrsp = "inferno", 
  display_image = TRUE
)
```

Example 24 (r):
```r
plotSurface(
  object = object_t313,
  color_by = "HM_HYPOXIA", 
  pt_clrsp = "inferno" 
)  

plotSurface(
  object = object_t313,
  color_by = "HM_HYPOXIA",
  alpha_by = "HM_HYPOXIA", # use alpha, too 
  pt_clrsp = "inferno", 
  display_image = TRUE
)
```

Example 25 (unknown):
```unknown
transform_with
```

Example 26 (unknown):
```unknown
plotSurface(
  object = object_t313, 
  color_by = "n_counts_gene", 
  pt_clrsp = "plasma" 
) 

plotDensityplot(object = object_t313, variables = "n_counts_gene")
```

Example 27 (r):
```r
plotSurface(
  object = object_t313, 
  color_by = "n_counts_gene", 
  pt_clrsp = "plasma" 
) 

plotDensityplot(object = object_t313, variables = "n_counts_gene")
```

Example 28 (r):
```r
plotSurface(
  object = object_t313, 
  color_by = "n_counts_gene", 
  pt_clrsp = "plasma" 
) 

plotDensityplot(object = object_t313, variables = "n_counts_gene")
```

Example 29 (unknown):
```unknown
plotSurface(
  object = object_t313, 
  color_by = "n_counts_gene", 
  pt_clrsp = "plasma", 
  transform_with = log10 # provide the function
) + 
  labs(color = "Counts (log10)", subtitle = "No Outline")

plotSurface(
  object = object_t313, 
  color_by = "n_counts_gene", 
  pt_clrsp = "plasma", 
  transform_with = log10 # or a named list with a function to apply
) + 
  labs(color = "Counts (log10)", subtitle = "Necrosis Outline") +
  necrosis_outline
```

Example 30 (r):
```r
plotSurface(
  object = object_t313, 
  color_by = "n_counts_gene", 
  pt_clrsp = "plasma", 
  transform_with = log10 # provide the function
) + 
  labs(color = "Counts (log10)", subtitle = "No Outline")

plotSurface(
  object = object_t313, 
  color_by = "n_counts_gene", 
  pt_clrsp = "plasma", 
  transform_with = log10 # or a named list with a function to apply
) + 
  labs(color = "Counts (log10)", subtitle = "Necrosis Outline") +
  necrosis_outline
```

Example 31 (r):
```r
plotSurface(
  object = object_t313, 
  color_by = "n_counts_gene", 
  pt_clrsp = "plasma", 
  transform_with = log10 # provide the function
) + 
  labs(color = "Counts (log10)", subtitle = "No Outline")

plotSurface(
  object = object_t313, 
  color_by = "n_counts_gene", 
  pt_clrsp = "plasma", 
  transform_with = log10 # or a named list with a function to apply
) + 
  labs(color = "Counts (log10)", subtitle = "Necrosis Outline") +
  necrosis_outline
```

Example 32 (unknown):
```unknown
ggpLayerTissueOutline()
```

Example 33 (unknown):
```unknown
# obtain computed tissue outline layer to plot against white 
tissue_outline <- 
  ggpLayerTissueOutline(object = object_t313, line_color = "grey")

plotSurface(
  object = object_t313, 
  color_by = "VEGFA", 
  pt_clrsp = "Greens 3"
) + tissue_outline

plotSurface(
  object = object_t313,
  color_by = "VEGFA",
  pt_clrsp = "Greens 3", 
  outline = TRUE # black with black/white points in the background
)
```

Example 34 (r):
```r
# obtain computed tissue outline layer to plot against white 
tissue_outline <- 
  ggpLayerTissueOutline(object = object_t313, line_color = "grey")

plotSurface(
  object = object_t313, 
  color_by = "VEGFA", 
  pt_clrsp = "Greens 3"
) + tissue_outline

plotSurface(
  object = object_t313,
  color_by = "VEGFA",
  pt_clrsp = "Greens 3", 
  outline = TRUE # black with black/white points in the background
)
```

Example 35 (r):
```r
# obtain computed tissue outline layer to plot against white 
tissue_outline <- 
  ggpLayerTissueOutline(object = object_t313, line_color = "grey")

plotSurface(
  object = object_t313, 
  color_by = "VEGFA", 
  pt_clrsp = "Greens 3"
) + tissue_outline

plotSurface(
  object = object_t313,
  color_by = "VEGFA",
  pt_clrsp = "Greens 3", 
  outline = TRUE # black with black/white points in the background
)
```

Example 36 (unknown):
```unknown
smooth_span
```

Example 37 (unknown):
```unknown
plotSurface(
  object = object_t313, 
  color_by = "HM_HYPOXIA", 
  smooth = FALSE, # the default
  pt_clrsp = "Greens 3", 
  outline = TRUE
) 

plotSurface(
  object = object_t313, 
  color_by = "HM_HYPOXIA", 
  pt_clrsp = "Greens 3",
  smooth = TRUE, 
  smooth_span = 0.2, 
  outline = T
)
```

Example 38 (r):
```r
plotSurface(
  object = object_t313, 
  color_by = "HM_HYPOXIA", 
  smooth = FALSE, # the default
  pt_clrsp = "Greens 3", 
  outline = TRUE
) 

plotSurface(
  object = object_t313, 
  color_by = "HM_HYPOXIA", 
  pt_clrsp = "Greens 3",
  smooth = TRUE, 
  smooth_span = 0.2, 
  outline = T
)
```

Example 39 (r):
```r
plotSurface(
  object = object_t313, 
  color_by = "HM_HYPOXIA", 
  smooth = FALSE, # the default
  pt_clrsp = "Greens 3", 
  outline = TRUE
) 

plotSurface(
  object = object_t313, 
  color_by = "HM_HYPOXIA", 
  pt_clrsp = "Greens 3",
  smooth = TRUE, 
  smooth_span = 0.2, 
  outline = T
)
```

Example 40 (unknown):
```unknown
plotSurfaceComparison()
```

Example 41 (unknown):
```unknown
# compare gene expression on the surface
plotSurfaceComparison(
  object = object_t313, 
  color_by = c("CSTB", "HM_HYPOXIA", "MYL6", "CCL2"), 
  pt_clrsp = "Greens 3", 
  display_image = TRUE, 
  #smooth = TRUE, 
  alpha_by = TRUE
)
```

Example 42 (r):
```r
# compare gene expression on the surface
plotSurfaceComparison(
  object = object_t313, 
  color_by = c("CSTB", "HM_HYPOXIA", "MYL6", "CCL2"), 
  pt_clrsp = "Greens 3", 
  display_image = TRUE, 
  #smooth = TRUE, 
  alpha_by = TRUE
)
```

Example 43 (r):
```r
# compare gene expression on the surface
plotSurfaceComparison(
  object = object_t313, 
  color_by = c("CSTB", "HM_HYPOXIA", "MYL6", "CCL2"), 
  pt_clrsp = "Greens 3", 
  display_image = TRUE, 
  #smooth = TRUE, 
  alpha_by = TRUE
)
```

---

## Creating Spatial Annotations • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/creating-spatial-annotations.html

**Contents:**
- Creating Spatial Annotations
- 1. Spatial Annotations in general
- 2. Image Annotations
- 3. Numeric Annotations
- 4. Group Annotations

Spatial Annotations represent annotations for spatial data. The concept allows users to define and store polygons that outline areas of interest within images or datasets. The outlines, in turn, can be used as spatial references to visualize feature expression as a function of distance to areas that are potential biological forces. Generally speaking, a spatial annotation simplay require a polygon. SPATA2 implements three concepts of Spatial Annotations: (Spatial) Image Annotations, (Spatial) Group Annotations and (Spatial) Numeric Annotations.

This section uses the sample UKF313T as an example.

Image annotations are represented by the S4 class ImageAnnotation, which is designed to capture spatial annotations by outlining areas of interest on images. It provides a flexible framework for creating annotations that visually highlight specific regions within images, such as histological structures, cellular patterns, or other histo-morphological features in images. It can be interactively created with the createImageAnnotations() function. This function lets you access an interactive application in which you can encircle the structure or area you want to annotate.

The left plot Interaction is where the magic happens. The right plot is used for orientation if you want to zoom in and out. Double click on the left image to start the drawing process. Double click again to stop drawing. If you are using drawing mode Single click on ‘Highlight’ to highlight the encircled area, enter the tags you want to tag the annotation with, enter the ID with which you want to name the annotation and click on ‘Add Image Annotation’. If you are in drawing mode Multiple stopping the drawing immediately highlights the encircled area. This allows to quickly encircle multiple structures of the same kind that are tagged with the same tags (e.g. multiple small vessel). The tab on the right called ‘Added Image Annotations’ allows to visualize all image annotations saved so far. Make sure to click on ‘Close application’ to return the SPATA2 object containing the results.

Note that the image annotations necrotic_edge necrotic_edge2 have been postprocessed with mergeWithTissueOutline() to prevent any transgression of the tissue edge.

Numeric annotations are designed to represent the spatial extent of data points, such as cells or barcoded spots, by filtering and outlining them according to their values for a specific numeric variable. This is particularly suitable for creating annotations that highlight areas of interest based on continuous characteristics like gene expression or other numeric attributes derived from spatial multi-omic datasets. SPATA2 allows to annotate space based on numeric variables automatically using createNumericAnnotations(). For more details on how to manipulate the way the areas are annotated, please refer to the documentation via createNumericAnnotations.

Note the difference between inner_borders = TRUE and inner_borders = FALSE.

Group Annotations are designed to represent the spatial extent of data points, such as cells or barcoded spots, by filtering and outlining them based on predefined groups. This allows for the creation of annotations that highlight specific spatial clusters, areas, or patterns identified through grouping techniques. It provides a means to focus on regions of interest within spatial multi-omic datasets using predefined categorizations. To create such spatial annotations use the function createGroupAnnotations(). For more details on how to manipulate the way the areas are annotated, please refer to the documentation via createGroupAnnotations.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
creating-spatial-annotations.Rmd
```

Example 2 (unknown):
```unknown
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t313 <- loadExampleObject("UKF313T", process = TRUE, meta = TRUE)
object_t275 <- loadExampleObject("UKF275T", process = TRUE, meta = TRUE)
```

Example 3 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t313 <- loadExampleObject("UKF313T", process = TRUE, meta = TRUE)
object_t275 <- loadExampleObject("UKF275T", process = TRUE, meta = TRUE)
```

Example 4 (r):
```r
# load required packages
library(SPATA2)
library(tidyverse)

# load SPATA2 inbuilt example data
object_t313 <- loadExampleObject("UKF313T", process = TRUE, meta = TRUE)
object_t275 <- loadExampleObject("UKF275T", process = TRUE, meta = TRUE)
```

Example 5 (unknown):
```unknown
# plot image on the left
plotImage(object_t313)

# uses the results of computeMetaFeatures(), count distribution is heavily right skewed -> transform
plotSurface(object_t313, color_by = "n_counts_gene", transform_with = log10) + 
  labs(color = "counts\n(log10)")
```

Example 6 (r):
```r
# plot image on the left
plotImage(object_t313)

# uses the results of computeMetaFeatures(), count distribution is heavily right skewed -> transform
plotSurface(object_t313, color_by = "n_counts_gene", transform_with = log10) + 
  labs(color = "counts\n(log10)")
```

Example 7 (r):
```r
# plot image on the left
plotImage(object_t313)

# uses the results of computeMetaFeatures(), count distribution is heavily right skewed -> transform
plotSurface(object_t313, color_by = "n_counts_gene", transform_with = log10) + 
  labs(color = "counts\n(log10)")
```

Example 8 (unknown):
```unknown
ImageAnnotation
```

Example 9 (unknown):
```unknown
createImageAnnotations()
```

Example 10 (unknown):
```unknown
# access an interface to interact with the image
object_t313 <- createImageAnnotations(object_t313)
```

Example 11 (r):
```r
# access an interface to interact with the image
object_t313 <- createImageAnnotations(object_t313)
```

Example 12 (r):
```r
# access an interface to interact with the image
object_t313 <- createImageAnnotations(object_t313)
```

Example 13 (unknown):
```unknown
# results are stored in the processed object that can be downloaded 
plotSpatialAnnotations(
  object = object_t313,
  ids = c("necrotic_area", "necrotic_edge", "necrotic_edge2"), 
  nrow = 1, 
  unit = "px", 
  fill = ggplot2::alpha("orange", 0.25)
  )
```

Example 14 (r):
```r
# results are stored in the processed object that can be downloaded 
plotSpatialAnnotations(
  object = object_t313,
  ids = c("necrotic_area", "necrotic_edge", "necrotic_edge2"), 
  nrow = 1, 
  unit = "px", 
  fill = ggplot2::alpha("orange", 0.25)
  )
```

Example 15 (r):
```r
# results are stored in the processed object that can be downloaded 
plotSpatialAnnotations(
  object = object_t313,
  ids = c("necrotic_area", "necrotic_edge", "necrotic_edge2"), 
  nrow = 1, 
  unit = "px", 
  fill = ggplot2::alpha("orange", 0.25)
  )
```

Example 16 (unknown):
```unknown
mergeWithTissueOutline()
```

Example 17 (unknown):
```unknown
createNumericAnnotations()
```

Example 18 (unknown):
```unknown
createNumericAnnotations
```

Example 19 (unknown):
```unknown
# left plot
plotImage(object_t275)

# right plot
plotSurface(object_t275, color_by = "HM_HYPOXIA", pt_clrsp = "plasma")
```

Example 20 (r):
```r
# left plot
plotImage(object_t275)

# right plot
plotSurface(object_t275, color_by = "HM_HYPOXIA", pt_clrsp = "plasma")
```

Example 21 (r):
```r
# left plot
plotImage(object_t275)

# right plot
plotSurface(object_t275, color_by = "HM_HYPOXIA", pt_clrsp = "plasma")
```

Example 22 (unknown):
```unknown
object_t275 <- 
  createNumericAnnotations(
    object = object_t275, 
    variable = "HM_HYPOXIA", 
    threshold = "kmeans_high",
    inner_borders = TRUE, # default, allows "holes" inside the annotation
    id = "hypoxic_ann", 
    force1 = TRUE
  )

# all spatial annotation IDs
getSpatAnnIds(object_t275)
```

Example 23 (r):
```r
object_t275 <- 
  createNumericAnnotations(
    object = object_t275, 
    variable = "HM_HYPOXIA", 
    threshold = "kmeans_high",
    inner_borders = TRUE, # default, allows "holes" inside the annotation
    id = "hypoxic_ann", 
    force1 = TRUE
  )

# all spatial annotation IDs
getSpatAnnIds(object_t275)
```

Example 24 (r):
```r
object_t275 <- 
  createNumericAnnotations(
    object = object_t275, 
    variable = "HM_HYPOXIA", 
    threshold = "kmeans_high",
    inner_borders = TRUE, # default, allows "holes" inside the annotation
    id = "hypoxic_ann", 
    force1 = TRUE
  )

# all spatial annotation IDs
getSpatAnnIds(object_t275)
```

Example 25 (unknown):
```unknown
## [1] "vessel1"     "vessel2"     "vessel3"     "img_ann_1"   "hypoxic_ann"
```

Example 26 (unknown):
```unknown
## [1] "vessel1"     "vessel2"     "vessel3"     "img_ann_1"   "hypoxic_ann"
```

Example 27 (python):
```python
# subset with their class
getSpatAnnIds(object_t275, class = "Numeric")
```

Example 28 (r):
```r
# subset with their class
getSpatAnnIds(object_t275, class = "Numeric")
```

Example 29 (r):
```r
# subset with their class
getSpatAnnIds(object_t275, class = "Numeric")
```

Example 30 (unknown):
```unknown
## [1] "hypoxic_ann"
```

Example 31 (unknown):
```unknown
## [1] "hypoxic_ann"
```

Example 32 (unknown):
```unknown
# plot the outline
hypoxic_ann_outline <- 
  ggpLayerSpatAnnOutline(object_t275, ids = "hypoxic_ann")

# left plot
plotImage(object_t275) + 
  hypoxic_ann_outline

# right plot
plotSurface(object_t275, color_by = "HM_HYPOXIA", pt_clrsp = "plasma") + 
  hypoxic_ann_outline
```

Example 33 (r):
```r
# plot the outline
hypoxic_ann_outline <- 
  ggpLayerSpatAnnOutline(object_t275, ids = "hypoxic_ann")

# left plot
plotImage(object_t275) + 
  hypoxic_ann_outline

# right plot
plotSurface(object_t275, color_by = "HM_HYPOXIA", pt_clrsp = "plasma") + 
  hypoxic_ann_outline
```

Example 34 (r):
```r
# plot the outline
hypoxic_ann_outline <- 
  ggpLayerSpatAnnOutline(object_t275, ids = "hypoxic_ann")

# left plot
plotImage(object_t275) + 
  hypoxic_ann_outline

# right plot
plotSurface(object_t275, color_by = "HM_HYPOXIA", pt_clrsp = "plasma") + 
  hypoxic_ann_outline
```

Example 35 (unknown):
```unknown
inner_borders = TRUE
```

Example 36 (unknown):
```unknown
inner_borders = FALSE
```

Example 37 (unknown):
```unknown
object_t275 <- 
  createNumericAnnotations(
    object = object_t275, 
    variable = "HM_HYPOXIA", 
    threshold = "kmeans_high",
    inner_borders = FALSE, # no holes, only one outer outline
    id = "hypoxic_ann_nh", 
    force1 = TRUE
  )

# left plot
plotSurface(object_t275, color_by = "HM_HYPOXIA", pt_clrsp = "plasma") + 
  hypoxic_ann_outline

# right plot
plotSurface(object_t275, color_by = "HM_HYPOXIA", pt_clrsp = "plasma") + 
  ggpLayerSpatAnnOutline(object_t275, ids = "hypoxic_ann_nh")
```

Example 38 (r):
```r
object_t275 <- 
  createNumericAnnotations(
    object = object_t275, 
    variable = "HM_HYPOXIA", 
    threshold = "kmeans_high",
    inner_borders = FALSE, # no holes, only one outer outline
    id = "hypoxic_ann_nh", 
    force1 = TRUE
  )

# left plot
plotSurface(object_t275, color_by = "HM_HYPOXIA", pt_clrsp = "plasma") + 
  hypoxic_ann_outline

# right plot
plotSurface(object_t275, color_by = "HM_HYPOXIA", pt_clrsp = "plasma") + 
  ggpLayerSpatAnnOutline(object_t275, ids = "hypoxic_ann_nh")
```

Example 39 (r):
```r
object_t275 <- 
  createNumericAnnotations(
    object = object_t275, 
    variable = "HM_HYPOXIA", 
    threshold = "kmeans_high",
    inner_borders = FALSE, # no holes, only one outer outline
    id = "hypoxic_ann_nh", 
    force1 = TRUE
  )

# left plot
plotSurface(object_t275, color_by = "HM_HYPOXIA", pt_clrsp = "plasma") + 
  hypoxic_ann_outline

# right plot
plotSurface(object_t275, color_by = "HM_HYPOXIA", pt_clrsp = "plasma") + 
  ggpLayerSpatAnnOutline(object_t275, ids = "hypoxic_ann_nh")
```

Example 40 (unknown):
```unknown
createGroupAnnotations()
```

Example 41 (unknown):
```unknown
createGroupAnnotations
```

Example 42 (unknown):
```unknown
# plot sample 
plotImage(object_t275)

plotSurface(object_t275, color_by = "bayes_space", pt_clrp = "jco")
```

Example 43 (r):
```r
# plot sample 
plotImage(object_t275)

plotSurface(object_t275, color_by = "bayes_space", pt_clrp = "jco")
```

Example 44 (r):
```r
# plot sample 
plotImage(object_t275)

plotSurface(object_t275, color_by = "bayes_space", pt_clrp = "jco")
```

Example 45 (unknown):
```unknown
# create the annotation
object_t275 <- 
  createGroupAnnotations(
    object = object_t275, 
    grouping = "bayes_space", 
    group = "B4",
    id = "bspace4", 
    force1 = TRUE
  )

# all spatial annotation IDs
getSpatAnnIds(object_t275)
```

Example 46 (r):
```r
# create the annotation
object_t275 <- 
  createGroupAnnotations(
    object = object_t275, 
    grouping = "bayes_space", 
    group = "B4",
    id = "bspace4", 
    force1 = TRUE
  )

# all spatial annotation IDs
getSpatAnnIds(object_t275)
```

Example 47 (r):
```r
# create the annotation
object_t275 <- 
  createGroupAnnotations(
    object = object_t275, 
    grouping = "bayes_space", 
    group = "B4",
    id = "bspace4", 
    force1 = TRUE
  )

# all spatial annotation IDs
getSpatAnnIds(object_t275)
```

Example 48 (unknown):
```unknown
## [1] "vessel1"        "vessel2"        "vessel3"        "img_ann_1"     
## [5] "hypoxic_ann"    "hypoxic_ann_nh" "bspace4"
```

Example 49 (unknown):
```unknown
## [1] "vessel1"        "vessel2"        "vessel3"        "img_ann_1"     
## [5] "hypoxic_ann"    "hypoxic_ann_nh" "bspace4"
```

Example 50 (python):
```python
# subset with their class
getSpatAnnIds(object_t275, class = "Numeric")
```

Example 51 (r):
```r
# subset with their class
getSpatAnnIds(object_t275, class = "Numeric")
```

Example 52 (r):
```r
# subset with their class
getSpatAnnIds(object_t275, class = "Numeric")
```

Example 53 (unknown):
```unknown
## [1] "hypoxic_ann"    "hypoxic_ann_nh"
```

Example 54 (unknown):
```unknown
## [1] "hypoxic_ann"    "hypoxic_ann_nh"
```

Example 55 (unknown):
```unknown
# plot the outline
cluster_ann_outline <- ggpLayerSpatAnnOutline(object_t275, ids = "bspace4")

plotImage(object_t275) + 
  cluster_ann_outline

plotSurface(object_t275, color_by = "bayes_space", pt_clrp = "jco") + 
  cluster_ann_outline
```

Example 56 (r):
```r
# plot the outline
cluster_ann_outline <- ggpLayerSpatAnnOutline(object_t275, ids = "bspace4")

plotImage(object_t275) + 
  cluster_ann_outline

plotSurface(object_t275, color_by = "bayes_space", pt_clrp = "jco") + 
  cluster_ann_outline
```

Example 57 (r):
```r
# plot the outline
cluster_ann_outline <- ggpLayerSpatAnnOutline(object_t275, ids = "bspace4")

plotImage(object_t275) + 
  cluster_ann_outline

plotSurface(object_t275, color_by = "bayes_space", pt_clrp = "jco") + 
  cluster_ann_outline
```

---

## Initiation & Preprocessing: MERFISH • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/initiation-and-preprocessing-merfish.html

**Contents:**
- Initiation & Preprocessing: MERFISH
- 1. Introduction
- 2. Load data
- 3. Spatial processing
- 4. Data preprocessing
- 5. Spatially variable genes
- 6. Subset observations
- 7. Conclusion and more data sets

This tutorial demonstrates how to load and preprocess MERFISH data in SPATA2 using the initiateSpataObjectMERFISH() function. The required files are a cell-by-gene matrix (cell_by_gene.csv) and cell metadata (cell_metadata.csv) from the MERFISH output folder. The function can be adjusted for custom files, see ?initiateSpataObjectMERFISH().

Here, we are using an exemplary mouse brain dataset from the Vizgen Data Release V1.0, Slice 2, Replicate 3, downloaded 08/2023. The dataset for this tutorial can be downloaded here.

We obtained a SPATA2 object with 85,958 cells and 649 genes. The count matrix looks as follows:

First, we correct the slight tilt.

Next, we plot the tissue outline. This has been computed via identifyTissueOutline() with default parameters within initiateSpataObjectMERFISH(). If the results of your objects are not satisfying adjust them and run the function again. Every function call simply overwrites the results. In this case, the default parameters worked out well and the tissue outline looks appropriate.

Seems as if there is a tiny fraction of cells that is not connected to the main tissue section. We can identify and remove spatial outlier separated from the contiguous tissue section with identifySpatialOutliers(). Again, this function runs on default parameters that can be adjusted. Refer to the documentation for more information. In this case single outliers or collection of cells of less than 5% of the overall number of cells (in this case, 4,297 cells) are considered spatial outliers. Running the function creates a new column sp_outlier which is added to the cell metadata.

The results can be plotted with plotSurface().

The first processing step is usually to remove genes that were not detected in any cell. As well as to remove cells with no counts at all. The functions below check if any such scenario is the case and if so, they remove what needs to be removed. Else, they simply return the input object. In either case they give feedback as long verbose = TRUE (the default).

Next, we normalize the count matrix. We normalize using SCT as described in the Seurat utorial. This processed the raw count matrix. Results are stored in the respective assays. By default, the normalized matrix is activated and thus used in downstream analysis. See ?activateMatrix for more information. Furthermore, we compute metadata for the cells:

By default, the normalized matrix is activated and thus used in downstream analysis. See ?activateMatrix for more information. Furthermore, we compute metadata for the cells: n_counts_{modality} with molecular modality gene represents the number of individual transcript counts per cell, whereas n_distinct_{modality} represents the number of distinct genes identified by cell.

Next, we identify spatially variable genes using SPARK-X.

For examples, we provide a small example object. Here, we additionally subset the dataset to just extract the top right corner.

That’s it. The object can be used for any downstream analyses such as dimensional reduction, clustering, spatial annotation screening or spatial trajectory screening. Refer to tab Tutorials for more links. Furthermore, you can skim our curated data base of spatial data sets for those of platform MERFISH using SPATAData.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
initiation-and-preprocessing-merfish.Rmd
```

Example 2 (unknown):
```unknown
initiateSpataObjectMERFISH()
```

Example 3 (unknown):
```unknown
?initiateSpataObjectMERFISH()
```

Example 4 (python):
```python
library(SPATA2)
library(SPATAData)
library(ggplot2)
library(dplyr)

# initiate the object from a folder directory
object <-
  initiateSpataObjectMERFISH(
     directory_merfish = "data/tutorial_initiate_merfish", # adjust to your liking
     sample_name = "Slice2_Replicate3"
   )

# output object
object
```

Example 5 (r):
```r
library(SPATA2)
library(SPATAData)
library(ggplot2)
library(dplyr)

# initiate the object from a folder directory
object <-
  initiateSpataObjectMERFISH(
     directory_merfish = "data/tutorial_initiate_merfish", # adjust to your liking
     sample_name = "Slice2_Replicate3"
   )

# output object
object
```

Example 6 (r):
```r
library(SPATA2)
library(SPATAData)
library(ggplot2)
library(dplyr)

# initiate the object from a folder directory
object <-
  initiateSpataObjectMERFISH(
     directory_merfish = "data/tutorial_initiate_merfish", # adjust to your liking
     sample_name = "Slice2_Replicate3"
   )

# output object
object
```

Example 7 (python):
```python
## An object of class SPATA2
## Sample: Slice2_Replicate3 
## Size: 85958 x 649 (cells x molecules)
## Memory: 179.16 Mb
## Platform: MERFISH 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 649
##  Matrices (1):
##  -counts (active)
## Meta variables (3): sample, original_barcodes, tissue_section
```

Example 8 (python):
```python
## An object of class SPATA2
## Sample: Slice2_Replicate3 
## Size: 85958 x 649 (cells x molecules)
## Memory: 179.16 Mb
## Platform: MERFISH 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 649
##  Matrices (1):
##  -counts (active)
## Meta variables (3): sample, original_barcodes, tissue_section
```

Example 9 (unknown):
```unknown
# extract count matrix
count_mtr <- getCountMatrix(object)

# show results
count_mtr[10:15,1:5]
```

Example 10 (r):
```r
# extract count matrix
count_mtr <- getCountMatrix(object)

# show results
count_mtr[10:15,1:5]
```

Example 11 (r):
```r
# extract count matrix
count_mtr <- getCountMatrix(object)

# show results
count_mtr[10:15,1:5]
```

Example 12 (python):
```python
## 6 x 5 sparse Matrix of class "dgCMatrix"
##         cell_1 cell_2 cell_3 cell_4 cell_5
## Htr5a        .      .      .      .      .
## Htr5b        .      .      .      .      .
## Htr6         .      .      .      .      .
## Htr7         .      1      .      .      .
## Adora1       .      .      .      .      .
## Adora2a      .      .      .      .      .
```

Example 13 (python):
```python
## 6 x 5 sparse Matrix of class "dgCMatrix"
##         cell_1 cell_2 cell_3 cell_4 cell_5
## Htr5a        .      .      .      .      .
## Htr5b        .      .      .      .      .
## Htr6         .      .      .      .      .
## Htr7         .      1      .      .      .
## Adora1       .      .      .      .      .
## Adora2a      .      .      .      .      .
```

Example 14 (unknown):
```unknown
object <- rotateCoordinates(object, angle = 6)
```

Example 15 (r):
```r
object <- rotateCoordinates(object, angle = 6)
```

Example 16 (r):
```r
object <- rotateCoordinates(object, angle = 6)
```

Example 17 (unknown):
```unknown
identifyTissueOutline()
```

Example 18 (unknown):
```unknown
initiateSpataObjectMERFISH()
```

Example 19 (unknown):
```unknown
plotSurface(object, color_by = "tissue_section", pt_clrp = "milo") +
  ggpLayerTissueOutline(object)
```

Example 20 (r):
```r
plotSurface(object, color_by = "tissue_section", pt_clrp = "milo") +
  ggpLayerTissueOutline(object)
```

Example 21 (r):
```r
plotSurface(object, color_by = "tissue_section", pt_clrp = "milo") +
  ggpLayerTissueOutline(object)
```

Example 22 (unknown):
```unknown
identifySpatialOutliers()
```

Example 23 (unknown):
```unknown
# identify outliers based on the results of identifyTissueOutline()
object <- identifySpatialOutliers(object)
```

Example 24 (r):
```r
# identify outliers based on the results of identifyTissueOutline()
object <- identifySpatialOutliers(object)
```

Example 25 (r):
```r
# identify outliers based on the results of identifyTissueOutline()
object <- identifySpatialOutliers(object)
```

Example 26 (unknown):
```unknown
## 02:00:39 Identifying spatial outliers.
```

Example 27 (unknown):
```unknown
## 02:00:39 Identifying spatial outliers.
```

Example 28 (unknown):
```unknown
## 02:00:39 Spatial outliers: 95
```

Example 29 (unknown):
```unknown
## 02:00:39 Spatial outliers: 95
```

Example 30 (unknown):
```unknown
# show the column
getCoordsDf(object, variables = "sp_outlier") %>% 
  dplyr::filter(sp_outlier == TRUE) %>% 
  dplyr::select(barcodes, sample, sp_outlier, everything())
```

Example 31 (r):
```r
# show the column
getCoordsDf(object, variables = "sp_outlier") %>% 
  dplyr::filter(sp_outlier == TRUE) %>% 
  dplyr::select(barcodes, sample, sp_outlier, everything())
```

Example 32 (r):
```r
# show the column
getCoordsDf(object, variables = "sp_outlier") %>% 
  dplyr::filter(sp_outlier == TRUE) %>% 
  dplyr::select(barcodes, sample, sp_outlier, everything())
```

Example 33 (unknown):
```unknown
## # A tibble: 95 × 13
##    barcodes sample sp_outlier     x     y x_orig y_orig   fov volume min_x max_x
##    <chr>    <chr>  <lgl>      <dbl> <dbl>  <dbl>  <dbl> <dbl>  <dbl> <dbl> <dbl>
##  1 cell_16… Slice… TRUE       1407. 6327.  1407.  6327.    98  1017. 1139. 1165.
##  2 cell_28… Slice… TRUE        727. 1085.   727.  1085.   124  1460. 1010. 1038.
##  3 cell_33… Slice… TRUE       4002.  499.  4002.   499.   648   297. 4335. 4349.
##  4 cell_33… Slice… TRUE       4033.  508.  4033.   508.   648   749. 4364. 4381.
##  5 cell_33… Slice… TRUE       4009.  533.  4009.   533.   648  1717. 4336. 4355.
##  6 cell_33… Slice… TRUE       4035.  435.  4035.   435.   649  1650. 4375. 4389.
##  7 cell_33… Slice… TRUE       4025.  481.  4025.   481.   649   439. 4362. 4372.
##  8 cell_33… Slice… TRUE       3982.  451.  3982.   451.   649   180. 4322. 4332.
##  9 cell_33… Slice… TRUE       4001.  459.  4001.   459.   649   720. 4340. 4351.
## 10 cell_33… Slice… TRUE       4006.  427.  4006.   427.   649   503. 4350. 4357.
## # ℹ 85 more rows
## # ℹ 2 more variables: min_y <dbl>, max_y <dbl>
```

Example 34 (unknown):
```unknown
## # A tibble: 95 × 13
##    barcodes sample sp_outlier     x     y x_orig y_orig   fov volume min_x max_x
##    <chr>    <chr>  <lgl>      <dbl> <dbl>  <dbl>  <dbl> <dbl>  <dbl> <dbl> <dbl>
##  1 cell_16… Slice… TRUE       1407. 6327.  1407.  6327.    98  1017. 1139. 1165.
##  2 cell_28… Slice… TRUE        727. 1085.   727.  1085.   124  1460. 1010. 1038.
##  3 cell_33… Slice… TRUE       4002.  499.  4002.   499.   648   297. 4335. 4349.
##  4 cell_33… Slice… TRUE       4033.  508.  4033.   508.   648   749. 4364. 4381.
##  5 cell_33… Slice… TRUE       4009.  533.  4009.   533.   648  1717. 4336. 4355.
##  6 cell_33… Slice… TRUE       4035.  435.  4035.   435.   649  1650. 4375. 4389.
##  7 cell_33… Slice… TRUE       4025.  481.  4025.   481.   649   439. 4362. 4372.
##  8 cell_33… Slice… TRUE       3982.  451.  3982.   451.   649   180. 4322. 4332.
##  9 cell_33… Slice… TRUE       4001.  459.  4001.   459.   649   720. 4340. 4351.
## 10 cell_33… Slice… TRUE       4006.  427.  4006.   427.   649   503. 4350. 4357.
## # ℹ 85 more rows
## # ℹ 2 more variables: min_y <dbl>, max_y <dbl>
```

Example 35 (unknown):
```unknown
plotSurface()
```

Example 36 (unknown):
```unknown
# before
outline_with_outliers <- ggpLayerTissueOutline(object)

plot_with_outliers <- 
  plotSurface(object, color_by = "sp_outlier", pt_clrp = "milo")

# remove the outliers
# note that with spatial_proc = TRUE (default), a new tissue outline is computed
object <- removeSpatialOutliers(object, spatial_proc = TRUE)

# afterwards
plot_without_outliers <- 
  plotSurface(object, color_by = "sp_outlier", pt_clrp = "milo")

# left plot
plot_with_outliers + 
  outline_with_outliers # old outline

# right plot
plot_without_outliers + 
  ggpLayerTissueOutline(object) # new outline
```

Example 37 (r):
```r
# before
outline_with_outliers <- ggpLayerTissueOutline(object)

plot_with_outliers <- 
  plotSurface(object, color_by = "sp_outlier", pt_clrp = "milo")

# remove the outliers
# note that with spatial_proc = TRUE (default), a new tissue outline is computed
object <- removeSpatialOutliers(object, spatial_proc = TRUE)

# afterwards
plot_without_outliers <- 
  plotSurface(object, color_by = "sp_outlier", pt_clrp = "milo")

# left plot
plot_with_outliers + 
  outline_with_outliers # old outline

# right plot
plot_without_outliers + 
  ggpLayerTissueOutline(object) # new outline
```

Example 38 (r):
```r
# before
outline_with_outliers <- ggpLayerTissueOutline(object)

plot_with_outliers <- 
  plotSurface(object, color_by = "sp_outlier", pt_clrp = "milo")

# remove the outliers
# note that with spatial_proc = TRUE (default), a new tissue outline is computed
object <- removeSpatialOutliers(object, spatial_proc = TRUE)

# afterwards
plot_without_outliers <- 
  plotSurface(object, color_by = "sp_outlier", pt_clrp = "milo")

# left plot
plot_with_outliers + 
  outline_with_outliers # old outline

# right plot
plot_without_outliers + 
  ggpLayerTissueOutline(object) # new outline
```

Example 39 (unknown):
```unknown
verbose = TRUE
```

Example 40 (unknown):
```unknown
#--- gene removal 
nGenes(object)
## [1] 649

# remove genes with no counts - none existing
object <- removeGenesZeroCounts(object)

nGenes(object)
## [1] 649

#--- obs removal
nObs(object)
## [1] 85863

# remove observations with no counts - none existing
object <- removeObsZeroCounts(object)

nObs(object)
## [1] 85863
```

Example 41 (r):
```r
#--- gene removal 
nGenes(object)
## [1] 649

# remove genes with no counts - none existing
object <- removeGenesZeroCounts(object)

nGenes(object)
## [1] 649

#--- obs removal
nObs(object)
## [1] 85863

# remove observations with no counts - none existing
object <- removeObsZeroCounts(object)

nObs(object)
## [1] 85863
```

Example 42 (r):
```r
#--- gene removal 
nGenes(object)
## [1] 649

# remove genes with no counts - none existing
object <- removeGenesZeroCounts(object)

nGenes(object)
## [1] 649

#--- obs removal
nObs(object)
## [1] 85863

# remove observations with no counts - none existing
object <- removeObsZeroCounts(object)

nObs(object)
## [1] 85863
```

Example 43 (unknown):
```unknown
?activateMatrix
```

Example 44 (unknown):
```unknown
# no processed matrices, only raw counts
getProcessedMatrixNames(object)
## character(0)

getMatrixNames(object)
## [1] "counts"

activeMatrix(object)
## [1] "counts"

# normalize raw count data
object <- 
  normalizeCounts(
    object = object,
    method = "SCT",
    mtr_name_new = "SCT_data", 
    sct_clip_range = c(-10, 10)
    )

# now the object contains normalized data
getProcessedMatrixNames(object)
## [1] "SCT_data"

activeMatrix(object)
## [1] "SCT_data"
```

Example 45 (r):
```r
# no processed matrices, only raw counts
getProcessedMatrixNames(object)
## character(0)

getMatrixNames(object)
## [1] "counts"

activeMatrix(object)
## [1] "counts"

# normalize raw count data
object <- 
  normalizeCounts(
    object = object,
    method = "SCT",
    mtr_name_new = "SCT_data", 
    sct_clip_range = c(-10, 10)
    )

# now the object contains normalized data
getProcessedMatrixNames(object)
## [1] "SCT_data"

activeMatrix(object)
## [1] "SCT_data"
```

Example 46 (r):
```r
# no processed matrices, only raw counts
getProcessedMatrixNames(object)
## character(0)

getMatrixNames(object)
## [1] "counts"

activeMatrix(object)
## [1] "counts"

# normalize raw count data
object <- 
  normalizeCounts(
    object = object,
    method = "SCT",
    mtr_name_new = "SCT_data", 
    sct_clip_range = c(-10, 10)
    )

# now the object contains normalized data
getProcessedMatrixNames(object)
## [1] "SCT_data"

activeMatrix(object)
## [1] "SCT_data"
```

Example 47 (unknown):
```unknown
?activateMatrix
```

Example 48 (python):
```python
# some more meta features
object <- computeMetaFeatures(object)

# meta feauture names
getFeatureNames(object)
##           character             logical              factor             numeric 
## "original_barcodes"        "sp_outlier"    "tissue_section"     "n_counts_gene" 
##             integer             numeric 
##   "n_distinct_gene"      "avg_cpm_gene"

# show overview (compare to overview above)
show(object)
## An object of class SPATA2
## Sample: Slice2_Replicate3 
## Size: 85863 x 649 (cells x molecules)
## Memory: 261.64 Mb
## Platform: MERFISH 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 649
##  Matrices (2):
##  -counts
##  -SCT_data (active)
## Meta variables (7): sample, original_barcodes, sp_outlier, tissue_section, n_counts_gene, n_distinct_gene, avg_cpm_gene

# left plot
plotSurface(object, color_by = "n_counts_gene")

# right plot
plotSurface(object, color_by = "n_distinct_gene")
```

Example 49 (r):
```r
# some more meta features
object <- computeMetaFeatures(object)

# meta feauture names
getFeatureNames(object)
##           character             logical              factor             numeric 
## "original_barcodes"        "sp_outlier"    "tissue_section"     "n_counts_gene" 
##             integer             numeric 
##   "n_distinct_gene"      "avg_cpm_gene"

# show overview (compare to overview above)
show(object)
## An object of class SPATA2
## Sample: Slice2_Replicate3 
## Size: 85863 x 649 (cells x molecules)
## Memory: 261.64 Mb
## Platform: MERFISH 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 649
##  Matrices (2):
##  -counts
##  -SCT_data (active)
## Meta variables (7): sample, original_barcodes, sp_outlier, tissue_section, n_counts_gene, n_distinct_gene, avg_cpm_gene

# left plot
plotSurface(object, color_by = "n_counts_gene")

# right plot
plotSurface(object, color_by = "n_distinct_gene")
```

Example 50 (r):
```r
# some more meta features
object <- computeMetaFeatures(object)

# meta feauture names
getFeatureNames(object)
##           character             logical              factor             numeric 
## "original_barcodes"        "sp_outlier"    "tissue_section"     "n_counts_gene" 
##             integer             numeric 
##   "n_distinct_gene"      "avg_cpm_gene"

# show overview (compare to overview above)
show(object)
## An object of class SPATA2
## Sample: Slice2_Replicate3 
## Size: 85863 x 649 (cells x molecules)
## Memory: 261.64 Mb
## Platform: MERFISH 
## Molecular assays (1):
## 1. Assay
##  Molecular modality: gene
##  Distinct molecules: 649
##  Matrices (2):
##  -counts
##  -SCT_data (active)
## Meta variables (7): sample, original_barcodes, sp_outlier, tissue_section, n_counts_gene, n_distinct_gene, avg_cpm_gene

# left plot
plotSurface(object, color_by = "n_counts_gene")

# right plot
plotSurface(object, color_by = "n_distinct_gene")
```

Example 51 (unknown):
```unknown
# run the algorithm
object <- runSPARKX(object)
## ## ===== SPARK-X INPUT INFORMATION ==== 
## ## number of total samples: 85863 
## ## number of total genes: 649 
## ## Running with single core, may take some time 
## ## Testing With Projection Kernel
## ## Testing With Gaussian Kernel 1
## ## Testing With Gaussian Kernel 2
## ## Testing With Gaussian Kernel 3
## ## Testing With Gaussian Kernel 4
## ## Testing With Gaussian Kernel 5
## ## Testing With Cosine Kernel 1
## ## Testing With Cosine Kernel 2
## ## Testing With Cosine Kernel 3
## ## Testing With Cosine Kernel 4
## ## Testing With Cosine Kernel 5

sparkx_genes <- getSparkxGenes(object, threshold_pval = 0.05)

str(sparkx_genes)
##  chr [1:570] "Htr1f" "Htr2a" "Htr5a" "Htr5b" "Adora1" "Adora2a" "Adgrb1" ...

# left plot
plotSurface(object, color_by = sparkx_genes[1], pt_clrsp = "Purple-Blue") + 
  ggpLayerTissueOutline(object) # use outline to plot against white

# right plot (set the color scale limits)
plotSurface(object, color_by = sparkx_genes[2], pt_clrsp = "Reds 3", limits = c(0, 1.5), oob = scales::squish) + 
  ggpLayerTissueOutline(object)
```

Example 52 (r):
```r
# run the algorithm
object <- runSPARKX(object)
## ## ===== SPARK-X INPUT INFORMATION ==== 
## ## number of total samples: 85863 
## ## number of total genes: 649 
## ## Running with single core, may take some time 
## ## Testing With Projection Kernel
## ## Testing With Gaussian Kernel 1
## ## Testing With Gaussian Kernel 2
## ## Testing With Gaussian Kernel 3
## ## Testing With Gaussian Kernel 4
## ## Testing With Gaussian Kernel 5
## ## Testing With Cosine Kernel 1
## ## Testing With Cosine Kernel 2
## ## Testing With Cosine Kernel 3
## ## Testing With Cosine Kernel 4
## ## Testing With Cosine Kernel 5

sparkx_genes <- getSparkxGenes(object, threshold_pval = 0.05)

str(sparkx_genes)
##  chr [1:570] "Htr1f" "Htr2a" "Htr5a" "Htr5b" "Adora1" "Adora2a" "Adgrb1" ...

# left plot
plotSurface(object, color_by = sparkx_genes[1], pt_clrsp = "Purple-Blue") + 
  ggpLayerTissueOutline(object) # use outline to plot against white

# right plot (set the color scale limits)
plotSurface(object, color_by = sparkx_genes[2], pt_clrsp = "Reds 3", limits = c(0, 1.5), oob = scales::squish) + 
  ggpLayerTissueOutline(object)
```

Example 53 (r):
```r
# run the algorithm
object <- runSPARKX(object)
## ## ===== SPARK-X INPUT INFORMATION ==== 
## ## number of total samples: 85863 
## ## number of total genes: 649 
## ## Running with single core, may take some time 
## ## Testing With Projection Kernel
## ## Testing With Gaussian Kernel 1
## ## Testing With Gaussian Kernel 2
## ## Testing With Gaussian Kernel 3
## ## Testing With Gaussian Kernel 4
## ## Testing With Gaussian Kernel 5
## ## Testing With Cosine Kernel 1
## ## Testing With Cosine Kernel 2
## ## Testing With Cosine Kernel 3
## ## Testing With Cosine Kernel 4
## ## Testing With Cosine Kernel 5

sparkx_genes <- getSparkxGenes(object, threshold_pval = 0.05)

str(sparkx_genes)
##  chr [1:570] "Htr1f" "Htr2a" "Htr5a" "Htr5b" "Adora1" "Adora2a" "Adgrb1" ...

# left plot
plotSurface(object, color_by = sparkx_genes[1], pt_clrsp = "Purple-Blue") + 
  ggpLayerTissueOutline(object) # use outline to plot against white

# right plot (set the color scale limits)
plotSurface(object, color_by = sparkx_genes[2], pt_clrsp = "Reds 3", limits = c(0, 1.5), oob = scales::squish) + 
  ggpLayerTissueOutline(object)
```

Example 54 (unknown):
```unknown
# get range of upper right corner
crop_range <- 
  getCoordsRange(object) %>%
  purrr::map(.f = ~ c(mean(.x), max(.x)))

# show results
crop_range
## $x
## [1] 5069.762 9639.579
## 
## $y
## [1] 3732.895 7104.322

p_before <- 
  plotSurface(object, pt_clr = "red") + 
  ggpLayerTissueOutline(object) + 
  ggpLayerRect(object, xrange = crop_range$x, yrange = crop_range$y)

# crop with a rectangular
object_subset <- cropSpataObject(object, xrange = crop_range$x, yrange = crop_range$y)

p_subset <- plotSurface(object_subset, pt_clr = "red")

# left plot
p_before

# right plot
p_subset
```

Example 55 (r):
```r
# get range of upper right corner
crop_range <- 
  getCoordsRange(object) %>%
  purrr::map(.f = ~ c(mean(.x), max(.x)))

# show results
crop_range
## $x
## [1] 5069.762 9639.579
## 
## $y
## [1] 3732.895 7104.322

p_before <- 
  plotSurface(object, pt_clr = "red") + 
  ggpLayerTissueOutline(object) + 
  ggpLayerRect(object, xrange = crop_range$x, yrange = crop_range$y)

# crop with a rectangular
object_subset <- cropSpataObject(object, xrange = crop_range$x, yrange = crop_range$y)

p_subset <- plotSurface(object_subset, pt_clr = "red")

# left plot
p_before

# right plot
p_subset
```

Example 56 (r):
```r
# get range of upper right corner
crop_range <- 
  getCoordsRange(object) %>%
  purrr::map(.f = ~ c(mean(.x), max(.x)))

# show results
crop_range
## $x
## [1] 5069.762 9639.579
## 
## $y
## [1] 3732.895 7104.322

p_before <- 
  plotSurface(object, pt_clr = "red") + 
  ggpLayerTissueOutline(object) + 
  ggpLayerRect(object, xrange = crop_range$x, yrange = crop_range$y)

# crop with a rectangular
object_subset <- cropSpataObject(object, xrange = crop_range$x, yrange = crop_range$y)

p_subset <- plotSurface(object_subset, pt_clr = "red")

# left plot
p_before

# right plot
p_subset
```

Example 57 (python):
```python
# load package
library(SPATAData)

# filter for samples from platform VisiumHD
sourceDataFrame(platform == "MERFISH")
```

Example 58 (r):
```r
# load package
library(SPATAData)

# filter for samples from platform VisiumHD
sourceDataFrame(platform == "MERFISH")
```

Example 59 (r):
```r
# load package
library(SPATAData)

# filter for samples from platform VisiumHD
sourceDataFrame(platform == "MERFISH")
```

Example 60 (unknown):
```unknown
## # A tibble: 32 × 20
##    sample_name    donor_species institution lm_source           organ organ_part
##    <chr>          <chr>         <chr>       <dttm>              <chr> <chr>     
##  1 HumanBreastCa… Homo sapiens  Vizgen      2024-08-24 01:57:29 Brea… NA        
##  2 HumanColonCan… Homo sapiens  Vizgen      2024-08-24 01:57:29 Colon NA        
##  3 HumanColonCan… Homo sapiens  Vizgen      2024-08-24 01:57:29 Colon NA        
##  4 HumanLiverCan… Homo sapiens  Vizgen      2024-08-24 01:57:29 Liver NA        
##  5 HumanLiverCan… Homo sapiens  Vizgen      2024-08-24 01:57:29 Liver NA        
##  6 HumanLungCanc… Homo sapiens  Vizgen      2024-08-24 01:57:29 Lung  NA        
##  7 HumanLungCanc… Homo sapiens  Vizgen      2024-08-24 01:57:29 Lung  NA        
##  8 HumanMelanoma… Homo sapiens  Vizgen      2024-08-24 01:57:29 Skin  NA        
##  9 HumanMelanoma… Homo sapiens  Vizgen      2024-08-24 01:57:29 Skin  NA        
## 10 HumanOvarianC… Homo sapiens  Vizgen      2024-08-24 01:57:29 Ovary NA        
## # ℹ 22 more rows
## # ℹ 14 more variables: pathology <chr>, platform <chr>, pub_citation <chr>,
## #   source <chr>, web_link <chr>, mean_counts <dbl>, median_counts <dbl>,
## #   modality_gene <lgl>, modality_metabolite <lgl>, modality_protein <lgl>,
## #   n_obs <int>, n_tissue_sections <int>, obs_unit <chr>, obj_size <lbstr_by>
```

Example 61 (unknown):
```unknown
## # A tibble: 32 × 20
##    sample_name    donor_species institution lm_source           organ organ_part
##    <chr>          <chr>         <chr>       <dttm>              <chr> <chr>     
##  1 HumanBreastCa… Homo sapiens  Vizgen      2024-08-24 01:57:29 Brea… NA        
##  2 HumanColonCan… Homo sapiens  Vizgen      2024-08-24 01:57:29 Colon NA        
##  3 HumanColonCan… Homo sapiens  Vizgen      2024-08-24 01:57:29 Colon NA        
##  4 HumanLiverCan… Homo sapiens  Vizgen      2024-08-24 01:57:29 Liver NA        
##  5 HumanLiverCan… Homo sapiens  Vizgen      2024-08-24 01:57:29 Liver NA        
##  6 HumanLungCanc… Homo sapiens  Vizgen      2024-08-24 01:57:29 Lung  NA        
##  7 HumanLungCanc… Homo sapiens  Vizgen      2024-08-24 01:57:29 Lung  NA        
##  8 HumanMelanoma… Homo sapiens  Vizgen      2024-08-24 01:57:29 Skin  NA        
##  9 HumanMelanoma… Homo sapiens  Vizgen      2024-08-24 01:57:29 Skin  NA        
## 10 HumanOvarianC… Homo sapiens  Vizgen      2024-08-24 01:57:29 Ovary NA        
## # ℹ 22 more rows
## # ℹ 14 more variables: pathology <chr>, platform <chr>, pub_citation <chr>,
## #   source <chr>, web_link <chr>, mean_counts <dbl>, median_counts <dbl>,
## #   modality_gene <lgl>, modality_metabolite <lgl>, modality_protein <lgl>,
## #   n_obs <int>, n_tissue_sections <int>, obs_unit <chr>, obj_size <lbstr_by>
```

---

## SPATAData • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/spata-data.html

**Contents:**
- SPATAData
- 1. Introduction
- 2. The source data.frame
- 3. Downloads
- 3.1 Download and assign
- 3.2 Download and saving on disk
- 4. Citation
- 5. Sample meta data
- 6. Source code & Sharing

The package SPATAData gives access to our data base of spatial transcriptomic samples. Furthermore, it provides easy access to data sets that have been already published. We are continuously updating this collection so make sure to check for package updates on a regular basis.

Please note that many of these data sets are not owned by us! Make sure to use the correct citation if you download and use them for your analysis. See more under section 4. Citation.

We, the MILOlab, are a workgroup focused on neurooncology. Our database is predominantly composed of human samples from the human cerebrum (panel a). Nonetheless, we have also curated multiple objects from various other organs with distinct histological classifications (panel b). Utilize the source data.frame as described below to obtain an overview and filter samples that may be relevant to your research. Note the differentiation between the organ Brain for mice tissue donors and Cerebrum for human tissue donors. This distinction is important because, in the case of Visium datasets, mouse samples usually encompass the entire intracranial central nervous system (commonly referred to as Brain). Due to their size, human brain samples are derived from specific organs (column: organ, with values such as Cerebrum, Midbrain, Cerebellum) and specific locations (column: organ_part, with values such as frontal lobe, temporal lobe, corpus callosum). While the number of platforms (panel c) is currently dominated by VisiumSmall we aim to expand this collection of data sets in the future to include more of everything.

The last version of SPATAData used to have an interactive interface in which data samples could be viewed and downloaded by mouse click. This interface is currently not available (but will be, hopefully, in the months to come.) Till then, you can make use of the source data.frame directly in combination with some dplyr logic. The source data.frame of SPATAData, as obtained by sourceDataFrame(), contains web links as well as meta data to multiple spatial data sets that have been published so far. Currently it counts a total of 195 samples across 20 organs and 19 histological classifications. In the source data.frame every row corresponds to a data set as stored in a SPATA2 object. Hence, you can use dplyr to filter for data sets that fit your interest by filtering for specific characteristics. Please refer to the documentationo of sourceDataFrame() to familiarize yourself with the variables of the source data.frame and the kind of meta data they carry.

You can use unique() on each non numeric variable to obtain groups by which to filter the object.

To filter the source data.frame it takes logical tests that represent your idea of the dataset you need. For instance, if you want all glioblastoma samples from the frontal and temporal lobe the code would look like this:

If you want samples from a specific publication:

The number of conditions is unlimited. Make yourself familiar with the variables of the source data.frame as well as with the dplyr::filter() logic. You can even process the data.frame to filter for specific queries. E.g. if you want patient wise matching of samples.

Whether you get them by filtering the source data.frame or because you know them by name, to download SPATA2 objects the sample names are required. There are two functions with which to download SPATA2 object. The downloaded objects are completely unprocessed. Hence, the plots you see above derive from raw counts. Refer to the vignettes on object creation and processing to find the pipeline you see fit for your data samples.

This code chunk downloads single objects by sample name. It assigns the result to a variable in your global environment and you can immediately start with analysis and visualization.

This code chunk uses filtering and downloadSpataObjects() to download a complete set into a single folder.

As mentioned in the introduction, many samples provided here are not owned by us, the MILOlab. We have collected these samples from openly accessible sources and curated them to offer more example data sets for use with SPATA2. If you use these data sets, please ensure that you cite the corresponding papers correctly. When you download a SPATA2 object using SPATAData, the citation information is stored in the object’s metadata, specifically in the @meta_sample slot alongside all the meta-information you find in the source data frame. You can easily obtain the citation instructions via the getCitation() function.

Meta data about the sample are stored in slot @@meta_sample. It is a list that can be extended flexibly with addSampleMetaData() We recommend, however, to stick to the naming suggested by our source data.frame.

The SPATA2 objects have been curated manually by us without any further processing. Data sets that derive from other publications have been acessessed as suggested in the respective data availability statement. SPATA2 objects have been created in batches as can be tracked in the script /scripts/populate_spata2v3_objects.R in the main repository of SPATAData. If you want to make your data set easily accessible for users via SPATAData please contact jan.kueckelhaus@uk-erlangen.de.

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
spata-data.Rmd
```

Example 2 (unknown):
```unknown
# install SPATAData with:
devtools::install_github(repo = "theMILOlab/SPATAData")

# and if you have not already:  
devtools::install_github("kueckelj/confuns")
```

Example 3 (r):
```r
# install SPATAData with:
devtools::install_github(repo = "theMILOlab/SPATAData")

# and if you have not already:  
devtools::install_github("kueckelj/confuns")
```

Example 4 (r):
```r
# install SPATAData with:
devtools::install_github(repo = "theMILOlab/SPATAData")

# and if you have not already:  
devtools::install_github("kueckelj/confuns")
```

Example 5 (unknown):
```unknown
VisiumSmall
```

Example 6 (unknown):
```unknown
sourceDataFrame()
```

Example 7 (unknown):
```unknown
sourceDataFrame()
```

Example 8 (unknown):
```unknown
# load required packages
library(SPATA2)
library(SPATAData)
library(dplyr)
library(stringr)

#assign the data.frame
source_df <- sourceDataFrame()

# get unique donor species types
unique(source_df$donor_species)
```

Example 9 (r):
```r
# load required packages
library(SPATA2)
library(SPATAData)
library(dplyr)
library(stringr)

#assign the data.frame
source_df <- sourceDataFrame()

# get unique donor species types
unique(source_df$donor_species)
```

Example 10 (r):
```r
# load required packages
library(SPATA2)
library(SPATAData)
library(dplyr)
library(stringr)

#assign the data.frame
source_df <- sourceDataFrame()

# get unique donor species types
unique(source_df$donor_species)
```

Example 11 (unknown):
```unknown
## [1] "Homo sapiens" "Mus musculus"
```

Example 12 (unknown):
```unknown
## [1] "Homo sapiens" "Mus musculus"
```

Example 13 (unknown):
```unknown
# get the different organs for which data exists
unique(source_df$organ)
```

Example 14 (r):
```r
# get the different organs for which data exists
unique(source_df$organ)
```

Example 15 (r):
```r
# get the different organs for which data exists
unique(source_df$organ)
```

Example 16 (unknown):
```unknown
##  [1] "Breast"        "Cerebrum"      "Tonsil"        "Lung"         
##  [5] "Pancreas"      "Colon"         "Kidney"        "Ovary"        
##  [9] "Prostate"      "Brain"         "Heart"         "Thyroid Gland"
## [13] "Brainstem"     "Cerebellum"    "Lymph Node"    "Spinal Cord"  
## [17] "Rectum"        "Liver"         "Skin"          "Uterus"
```

Example 17 (unknown):
```unknown
##  [1] "Breast"        "Cerebrum"      "Tonsil"        "Lung"         
##  [5] "Pancreas"      "Colon"         "Kidney"        "Ovary"        
##  [9] "Prostate"      "Brain"         "Heart"         "Thyroid Gland"
## [13] "Brainstem"     "Cerebellum"    "Lymph Node"    "Spinal Cord"  
## [17] "Rectum"        "Liver"         "Skin"          "Uterus"
```

Example 18 (unknown):
```unknown
# get additional specifications of anatomical location
unique(source_df$organ_part)
```

Example 19 (r):
```r
# get additional specifications of anatomical location
unique(source_df$organ_part)
```

Example 20 (r):
```r
# get additional specifications of anatomical location
unique(source_df$organ_part)
```

Example 21 (unknown):
```unknown
##  [1] NA                "frontal"         "parietal"        "frontotemporal" 
##  [5] "occipital"       "temporal"        "prefrontal"      "hemisphere"     
##  [9] "thalamus"        "corpus_callosum" "Ascending"       "Cecum"          
## [13] "Sigmoid"         "Unspecified"
```

Example 22 (unknown):
```unknown
##  [1] NA                "frontal"         "parietal"        "frontotemporal" 
##  [5] "occipital"       "temporal"        "prefrontal"      "hemisphere"     
##  [9] "thalamus"        "corpus_callosum" "Ascending"       "Cecum"          
## [13] "Sigmoid"         "Unspecified"
```

Example 23 (unknown):
```unknown
# get the different histo subclasses for which data exists
unique(source_df$histo_class)
```

Example 24 (r):
```r
# get the different histo subclasses for which data exists
unique(source_df$histo_class)
```

Example 25 (r):
```r
# get the different histo subclasses for which data exists
unique(source_df$histo_class)
```

Example 26 (unknown):
```unknown
##  [1] NA                                          
##  [2] "Glioblastoma"                              
##  [3] "Oligodendroglioma"                         
##  [4] "Astrocytoma"                               
##  [5] "Cardiac Muscle"                            
##  [6] "Healthy tissue"                            
##  [7] "Graves disease"                            
##  [8] "Hashimoto's thyroiditis and thyroid nodule"
##  [9] "Hashimoto's thyroiditis"                   
## [10] "Cortex"                                    
## [11] "Giant cell glioblastoma"                   
## [12] "Gliosarcoma"                               
## [13] "Astrocytoma IDH mutated"                   
## [14] "Ganglioglioma"                             
## [15] "Diffuse midline glioma, H3K27M-mutant"     
## [16] "Lymph Node"                                
## [17] "Spinal Cord"                               
## [18] "Kidney"                                    
## [19] "Adenocarcinoma"
```

Example 27 (unknown):
```unknown
##  [1] NA                                          
##  [2] "Glioblastoma"                              
##  [3] "Oligodendroglioma"                         
##  [4] "Astrocytoma"                               
##  [5] "Cardiac Muscle"                            
##  [6] "Healthy tissue"                            
##  [7] "Graves disease"                            
##  [8] "Hashimoto's thyroiditis and thyroid nodule"
##  [9] "Hashimoto's thyroiditis"                   
## [10] "Cortex"                                    
## [11] "Giant cell glioblastoma"                   
## [12] "Gliosarcoma"                               
## [13] "Astrocytoma IDH mutated"                   
## [14] "Ganglioglioma"                             
## [15] "Diffuse midline glioma, H3K27M-mutant"     
## [16] "Lymph Node"                                
## [17] "Spinal Cord"                               
## [18] "Kidney"                                    
## [19] "Adenocarcinoma"
```

Example 28 (python):
```python
# filter for frontal and temporal glioblastoma
sourceDataFrame(histo_class == "Glioblastoma" & organ_part %in% c("frontal", "temporal"))
```

Example 29 (r):
```r
# filter for frontal and temporal glioblastoma
sourceDataFrame(histo_class == "Glioblastoma" & organ_part %in% c("frontal", "temporal"))
```

Example 30 (r):
```r
# filter for frontal and temporal glioblastoma
sourceDataFrame(histo_class == "Glioblastoma" & organ_part %in% c("frontal", "temporal"))
```

Example 31 (python):
```python
## # A tibble: 24 × 32
##    sample_name comment donor_id donor_species grade histo_class  institution    
##    <chr>       <chr>   <chr>    <chr>         <chr> <chr>        <chr>          
##  1 MGH258      NA      MGH258   Homo sapiens  IV    Glioblastoma Massachusetts …
##  2 ZH1019_inf  NA      ZH1007   Homo sapiens  IV    Glioblastoma University Hos…
##  3 ZH1019_T1   NA      ZH1007   Homo sapiens  IV    Glioblastoma University Hos…
##  4 ZH881_inf   NA      ZH881    Homo sapiens  IV    Glioblastoma University Hos…
##  5 ZH881_T1    NA      ZH881    Homo sapiens  IV    Glioblastoma University Hos…
##  6 ZH916_bulk  NA      ZH916    Homo sapiens  IV    Glioblastoma University Hos…
##  7 ZH916_inf   NA      ZH916    Homo sapiens  IV    Glioblastoma University Hos…
##  8 ZH916_T1    NA      ZH916    Homo sapiens  IV    Glioblastoma University Hos…
##  9 UKF242T     NA      UKF242   Homo sapiens  IV    Glioblastoma University Cli…
## 10 UKF243T     NA      UKF243   Homo sapiens  IV    Glioblastoma University Cli…
## # ℹ 14 more rows
## # ℹ 25 more variables: lm_source <dttm>, organ <chr>, organ_part <chr>,
## #   organ_side <chr>, pathology <chr>, platform <chr>, pub_citation <chr>,
## #   pub_doi <chr>, pub_journal <chr>, pub_year <dbl>, sex <chr>, source <chr>,
## #   tags <chr>, tissue_age <dbl>, web_link <chr>, workgroup <chr>,
## #   mean_counts <dbl>, median_counts <dbl>, modality_gene <lgl>,
## #   modality_metabolite <lgl>, modality_protein <lgl>, n_obs <int>, …
```

Example 32 (python):
```python
## # A tibble: 24 × 32
##    sample_name comment donor_id donor_species grade histo_class  institution    
##    <chr>       <chr>   <chr>    <chr>         <chr> <chr>        <chr>          
##  1 MGH258      NA      MGH258   Homo sapiens  IV    Glioblastoma Massachusetts …
##  2 ZH1019_inf  NA      ZH1007   Homo sapiens  IV    Glioblastoma University Hos…
##  3 ZH1019_T1   NA      ZH1007   Homo sapiens  IV    Glioblastoma University Hos…
##  4 ZH881_inf   NA      ZH881    Homo sapiens  IV    Glioblastoma University Hos…
##  5 ZH881_T1    NA      ZH881    Homo sapiens  IV    Glioblastoma University Hos…
##  6 ZH916_bulk  NA      ZH916    Homo sapiens  IV    Glioblastoma University Hos…
##  7 ZH916_inf   NA      ZH916    Homo sapiens  IV    Glioblastoma University Hos…
##  8 ZH916_T1    NA      ZH916    Homo sapiens  IV    Glioblastoma University Hos…
##  9 UKF242T     NA      UKF242   Homo sapiens  IV    Glioblastoma University Cli…
## 10 UKF243T     NA      UKF243   Homo sapiens  IV    Glioblastoma University Cli…
## # ℹ 14 more rows
## # ℹ 25 more variables: lm_source <dttm>, organ <chr>, organ_part <chr>,
## #   organ_side <chr>, pathology <chr>, platform <chr>, pub_citation <chr>,
## #   pub_doi <chr>, pub_journal <chr>, pub_year <dbl>, sex <chr>, source <chr>,
## #   tags <chr>, tissue_age <dbl>, web_link <chr>, workgroup <chr>,
## #   mean_counts <dbl>, median_counts <dbl>, modality_gene <lgl>,
## #   modality_metabolite <lgl>, modality_protein <lgl>, n_obs <int>, …
```

Example 33 (unknown):
```unknown
# look for publications and journals with string subsetting
sourceDataFrame(str_detect(pub_citation, pattern = "^Kuppe"))
```

Example 34 (r):
```r
# look for publications and journals with string subsetting
sourceDataFrame(str_detect(pub_citation, pattern = "^Kuppe"))
```

Example 35 (r):
```r
# look for publications and journals with string subsetting
sourceDataFrame(str_detect(pub_citation, pattern = "^Kuppe"))
```

Example 36 (python):
```python
## # A tibble: 27 × 27
##    sample_name donor_id donor_species histo_class    histo_class_sub institution
##    <chr>       <chr>    <chr>         <chr>          <chr>           <chr>      
##  1 10X001      P1       Homo sapiens  Cardiac Muscle fibrotic_zone   University…
##  2 10X0017     P3       Homo sapiens  Cardiac Muscle ischaemic_zone  University…
##  3 10X0018     P2       Homo sapiens  Cardiac Muscle border_zone     University…
##  4 10X0020     P3       Homo sapiens  Cardiac Muscle remote_zone     University…
##  5 10X0025     P2       Homo sapiens  Cardiac Muscle ischaemic_zone  University…
##  6 10X0026     P3       Homo sapiens  Cardiac Muscle border_zone     University…
##  7 10X0027     P5       Homo sapiens  Cardiac Muscle fibrotic_zone   University…
##  8 10X009      P4       Homo sapiens  Cardiac Muscle control         University…
##  9 ACH0010     P13      Homo sapiens  Cardiac Muscle control         University…
## 10 ACH0011     P15      Homo sapiens  Cardiac Muscle border_zone     University…
## # ℹ 17 more rows
## # ℹ 21 more variables: lm_source <dttm>, organ <chr>, pathology <chr>,
## #   platform <chr>, pub_citation <chr>, pub_doi <chr>, pub_journal <chr>,
## #   pub_year <dbl>, source <chr>, tags <chr>, web_link <chr>, workgroup <chr>,
## #   mean_counts <dbl>, median_counts <dbl>, modality_gene <lgl>,
## #   modality_metabolite <lgl>, modality_protein <lgl>, n_obs <int>,
## #   n_tissue_sections <int>, obs_unit <chr>, obj_size <lbstr_by>
```

Example 37 (python):
```python
## # A tibble: 27 × 27
##    sample_name donor_id donor_species histo_class    histo_class_sub institution
##    <chr>       <chr>    <chr>         <chr>          <chr>           <chr>      
##  1 10X001      P1       Homo sapiens  Cardiac Muscle fibrotic_zone   University…
##  2 10X0017     P3       Homo sapiens  Cardiac Muscle ischaemic_zone  University…
##  3 10X0018     P2       Homo sapiens  Cardiac Muscle border_zone     University…
##  4 10X0020     P3       Homo sapiens  Cardiac Muscle remote_zone     University…
##  5 10X0025     P2       Homo sapiens  Cardiac Muscle ischaemic_zone  University…
##  6 10X0026     P3       Homo sapiens  Cardiac Muscle border_zone     University…
##  7 10X0027     P5       Homo sapiens  Cardiac Muscle fibrotic_zone   University…
##  8 10X009      P4       Homo sapiens  Cardiac Muscle control         University…
##  9 ACH0010     P13      Homo sapiens  Cardiac Muscle control         University…
## 10 ACH0011     P15      Homo sapiens  Cardiac Muscle border_zone     University…
## # ℹ 17 more rows
## # ℹ 21 more variables: lm_source <dttm>, organ <chr>, pathology <chr>,
## #   platform <chr>, pub_citation <chr>, pub_doi <chr>, pub_journal <chr>,
## #   pub_year <dbl>, source <chr>, tags <chr>, web_link <chr>, workgroup <chr>,
## #   mean_counts <dbl>, median_counts <dbl>, modality_gene <lgl>,
## #   modality_metabolite <lgl>, modality_protein <lgl>, n_obs <int>,
## #   n_tissue_sections <int>, obs_unit <chr>, obj_size <lbstr_by>
```

Example 38 (unknown):
```unknown
dplyr::filter()
```

Example 39 (python):
```python
# look for several samples from one single patient
sourceDataFrame(!is.na(donor_id) & organ == "Cerebrum") %>% 
  group_by(donor_id) %>% # count the Cerebrum samples by donor
  mutate(ns_by_donor = n()) %>% 
  filter(ns_by_donor > 1) %>% # keep only those samples with n > 1
  arrange(donor_id)
```

Example 40 (r):
```r
# look for several samples from one single patient
sourceDataFrame(!is.na(donor_id) & organ == "Cerebrum") %>% 
  group_by(donor_id) %>% # count the Cerebrum samples by donor
  mutate(ns_by_donor = n()) %>% 
  filter(ns_by_donor > 1) %>% # keep only those samples with n > 1
  arrange(donor_id)
```

Example 41 (r):
```r
# look for several samples from one single patient
sourceDataFrame(!is.na(donor_id) & organ == "Cerebrum") %>% 
  group_by(donor_id) %>% # count the Cerebrum samples by donor
  mutate(ns_by_donor = n()) %>% 
  filter(ns_by_donor > 1) %>% # keep only those samples with n > 1
  arrange(donor_id)
```

Example 42 (python):
```python
## # A tibble: 30 × 32
## # Groups:   donor_id [12]
##    sample_name donor_id donor_species grade histo_class  institution            
##    <chr>       <chr>    <chr>         <chr> <chr>        <chr>                  
##  1 UKF242C     UKF242   Homo sapiens  NA    Cortex       University Clinic Frei…
##  2 UKF242T     UKF242   Homo sapiens  IV    Glioblastoma University Clinic Frei…
##  3 UKF248C     UKF248   Homo sapiens  NA    Cortex       University Clinic Frei…
##  4 UKF248T     UKF248   Homo sapiens  IV    Glioblastoma University Clinic Frei…
##  5 UKF256C     UKF256   Homo sapiens  NA    Cortex       University Clinic Frei…
##  6 UKF256TC    UKF256   Homo sapiens  IV    Cortex       University Clinic Frei…
##  7 UKF256TI    UKF256   Homo sapiens  IV    Glioblastoma University Clinic Frei…
##  8 UKF259C     UKF259   Homo sapiens  NA    Cortex       University Clinic Frei…
##  9 UKF259T     UKF259   Homo sapiens  IV    Glioblastoma University Clinic Frei…
## 10 UKF260T     UKF260   Homo sapiens  IV    Glioblastoma University Clinic Frei…
## # ℹ 20 more rows
## # ℹ 26 more variables: lm_source <dttm>, organ <chr>, organ_part <chr>,
## #   organ_side <chr>, pathology <chr>, platform <chr>, pub_citation <chr>,
## #   pub_doi <chr>, pub_journal <chr>, pub_year <dbl>, sex <chr>, source <chr>,
## #   tags <chr>, tissue_age <dbl>, web_link <chr>, workgroup <chr>,
## #   mean_counts <dbl>, median_counts <dbl>, modality_gene <lgl>,
## #   modality_metabolite <lgl>, modality_protein <lgl>, n_obs <int>, …
```

Example 43 (python):
```python
## # A tibble: 30 × 32
## # Groups:   donor_id [12]
##    sample_name donor_id donor_species grade histo_class  institution            
##    <chr>       <chr>    <chr>         <chr> <chr>        <chr>                  
##  1 UKF242C     UKF242   Homo sapiens  NA    Cortex       University Clinic Frei…
##  2 UKF242T     UKF242   Homo sapiens  IV    Glioblastoma University Clinic Frei…
##  3 UKF248C     UKF248   Homo sapiens  NA    Cortex       University Clinic Frei…
##  4 UKF248T     UKF248   Homo sapiens  IV    Glioblastoma University Clinic Frei…
##  5 UKF256C     UKF256   Homo sapiens  NA    Cortex       University Clinic Frei…
##  6 UKF256TC    UKF256   Homo sapiens  IV    Cortex       University Clinic Frei…
##  7 UKF256TI    UKF256   Homo sapiens  IV    Glioblastoma University Clinic Frei…
##  8 UKF259C     UKF259   Homo sapiens  NA    Cortex       University Clinic Frei…
##  9 UKF259T     UKF259   Homo sapiens  IV    Glioblastoma University Clinic Frei…
## 10 UKF260T     UKF260   Homo sapiens  IV    Glioblastoma University Clinic Frei…
## # ℹ 20 more rows
## # ℹ 26 more variables: lm_source <dttm>, organ <chr>, organ_part <chr>,
## #   organ_side <chr>, pathology <chr>, platform <chr>, pub_citation <chr>,
## #   pub_doi <chr>, pub_journal <chr>, pub_year <dbl>, sex <chr>, source <chr>,
## #   tags <chr>, tissue_age <dbl>, web_link <chr>, workgroup <chr>,
## #   mean_counts <dbl>, median_counts <dbl>, modality_gene <lgl>,
## #   modality_metabolite <lgl>, modality_protein <lgl>, n_obs <int>, …
```

Example 44 (unknown):
```unknown
downloadSpataObject()
```

Example 45 (unknown):
```unknown
downloadSpataObjects()
```

Example 46 (unknown):
```unknown
# download objects by sample name and assign them to environment variables
object_heart <- downloadSpataObject(sample_name = "ACH0010")
object_gbm <- downloadSpataObject(sample_name = "UKF242T")

# left plot
plotSurface(object_heart, color_by = "HM_HYPOXIA")

# right plot
plotSurface(object_gbm, color_by = "GFAP", alpha_by = "GFAP")
```

Example 47 (r):
```r
# download objects by sample name and assign them to environment variables
object_heart <- downloadSpataObject(sample_name = "ACH0010")
object_gbm <- downloadSpataObject(sample_name = "UKF242T")

# left plot
plotSurface(object_heart, color_by = "HM_HYPOXIA")

# right plot
plotSurface(object_gbm, color_by = "GFAP", alpha_by = "GFAP")
```

Example 48 (r):
```r
# download objects by sample name and assign them to environment variables
object_heart <- downloadSpataObject(sample_name = "ACH0010")
object_gbm <- downloadSpataObject(sample_name = "UKF242T")

# left plot
plotSurface(object_heart, color_by = "HM_HYPOXIA")

# right plot
plotSurface(object_gbm, color_by = "GFAP", alpha_by = "GFAP")
```

Example 49 (unknown):
```unknown
downloadSpataObjects()
```

Example 50 (python):
```python
# filter source data.frame
healthy_human_cortex_samples <- 
  sourceDataFrame(organ == "Cerebrum" & histo_class == "Cortex") %>% 
  pull(sample_name)

# create this directory or adjust it to your liking
folder <- "spata_objects/healthy_cortex" 
dir.create(folder, recursive = TRUE)

# download samples
downloadSpataObjects(
  sample_names = healthy_human_cortex_samples, 
  folder = folder
  )

# show results
healthy_human_cortex_samples
```

Example 51 (r):
```r
# filter source data.frame
healthy_human_cortex_samples <- 
  sourceDataFrame(organ == "Cerebrum" & histo_class == "Cortex") %>% 
  pull(sample_name)

# create this directory or adjust it to your liking
folder <- "spata_objects/healthy_cortex" 
dir.create(folder, recursive = TRUE)

# download samples
downloadSpataObjects(
  sample_names = healthy_human_cortex_samples, 
  folder = folder
  )

# show results
healthy_human_cortex_samples
```

Example 52 (r):
```r
# filter source data.frame
healthy_human_cortex_samples <- 
  sourceDataFrame(organ == "Cerebrum" & histo_class == "Cortex") %>% 
  pull(sample_name)

# create this directory or adjust it to your liking
folder <- "spata_objects/healthy_cortex" 
dir.create(folder, recursive = TRUE)

# download samples
downloadSpataObjects(
  sample_names = healthy_human_cortex_samples, 
  folder = folder
  )

# show results
healthy_human_cortex_samples
```

Example 53 (unknown):
```unknown
##  [1] "151507"   "151508"   "151509"   "151510"   "151669"   "151670"  
##  [7] "151671"   "151672"   "151673"   "151674"   "151675"   "151676"  
## [13] "UKF241C"  "UKF242C"  "UKF248C"  "UKF256C"  "UKF256TC" "UKF259C" 
## [19] "UKF265C"  "UKF313C"  "UKF334C"  "GBM5_2"
```

Example 54 (unknown):
```unknown
##  [1] "151507"   "151508"   "151509"   "151510"   "151669"   "151670"  
##  [7] "151671"   "151672"   "151673"   "151674"   "151675"   "151676"  
## [13] "UKF241C"  "UKF242C"  "UKF248C"  "UKF256C"  "UKF256TC" "UKF259C" 
## [19] "UKF265C"  "UKF313C"  "UKF334C"  "GBM5_2"
```

Example 55 (unknown):
```unknown
@meta_sample
```

Example 56 (unknown):
```unknown
getCitation()
```

Example 57 (unknown):
```unknown
# cite Kuppe et al. 2022
getCitation(object_heart)
```

Example 58 (r):
```r
# cite Kuppe et al. 2022
getCitation(object_heart)
```

Example 59 (r):
```r
# cite Kuppe et al. 2022
getCitation(object_heart)
```

Example 60 (unknown):
```unknown
## Citation: Kuppe, C., Ramirez Flores, R.O., Li, Z. et al. Spatial multi-omic map of human myocardial infarction. Nature 608, 766–777 (2022). https://doi.org/10.1038/s41586-022-05060-x
## Source: Kuppe et al 2022
```

Example 61 (unknown):
```unknown
## Citation: Kuppe, C., Ramirez Flores, R.O., Li, Z. et al. Spatial multi-omic map of human myocardial infarction. Nature 608, 766–777 (2022). https://doi.org/10.1038/s41586-022-05060-x
## Source: Kuppe et al 2022
```

Example 62 (unknown):
```unknown
# cite Ravi et al. 2022
getCitation(object_gbm)
```

Example 63 (r):
```r
# cite Ravi et al. 2022
getCitation(object_gbm)
```

Example 64 (r):
```r
# cite Ravi et al. 2022
getCitation(object_gbm)
```

Example 65 (unknown):
```unknown
## Citation: VM Ravi, P Will, J Kueckelhaus, et al. Spatially resolved multi-omics deciphers bidirectional tumor-host interdependence in glioblastoma. Cancer Cell. 2022 Jun 13;40(6):639-655.e13. doi: 10.1016/j.ccell.2022.05.009. PMID: 35700707.
## Source: Ravi et al 2022
```

Example 66 (unknown):
```unknown
## Citation: VM Ravi, P Will, J Kueckelhaus, et al. Spatially resolved multi-omics deciphers bidirectional tumor-host interdependence in glioblastoma. Cancer Cell. 2022 Jun 13;40(6):639-655.e13. doi: 10.1016/j.ccell.2022.05.009. PMID: 35700707.
## Source: Ravi et al 2022
```

Example 67 (unknown):
```unknown
addSampleMetaData()
```

Example 68 (unknown):
```unknown
getSampleMetaData(object_heart)
```

Example 69 (r):
```r
getSampleMetaData(object_heart)
```

Example 70 (r):
```r
getSampleMetaData(object_heart)
```

Example 71 (unknown):
```unknown
## $sample_name
## [1] "ACH0010"
## 
## $donor_id
## [1] "P13"
## 
## $donor_species
## [1] "Homo sapiens"
## 
## $histo_class
## [1] "Cardiac Muscle"
## 
## $histo_class_sub
##      CTRL 
## "control" 
## 
## $institution
## [1] "University Clinic Aachen"
## 
## $lm_source
## [1] "2024-08-24 16:13:47 CEST"
## 
## $organ
## [1] "Heart"
## 
## $pathology
## [1] "myocardial_infarction"
## 
## $platform
## [1] "VisiumSmall"
## 
## $pub_citation
## [1] "Kuppe, C., Ramirez Flores, R.O., Li, Z. et al. Spatial multi-omic map of human myocardial infarction. Nature 608, 766–777 (2022). https://doi.org/10.1038/s41586-022-05060-x"
## 
## $pub_doi
## [1] "doi.org/10.1038/s41586-022-05060-x"
## 
## $pub_journal
## [1] "Nature"
## 
## $pub_year
## [1] 2022
## 
## $tags
## [1] "CTRL"
## 
## $workgroup
## [1] "KuppeLab"
## 
## $patient_group
## [1] "group_2"
## 
## $patient_region_id
## [1] "GT/IZ_P13"
```

Example 72 (unknown):
```unknown
## $sample_name
## [1] "ACH0010"
## 
## $donor_id
## [1] "P13"
## 
## $donor_species
## [1] "Homo sapiens"
## 
## $histo_class
## [1] "Cardiac Muscle"
## 
## $histo_class_sub
##      CTRL 
## "control" 
## 
## $institution
## [1] "University Clinic Aachen"
## 
## $lm_source
## [1] "2024-08-24 16:13:47 CEST"
## 
## $organ
## [1] "Heart"
## 
## $pathology
## [1] "myocardial_infarction"
## 
## $platform
## [1] "VisiumSmall"
## 
## $pub_citation
## [1] "Kuppe, C., Ramirez Flores, R.O., Li, Z. et al. Spatial multi-omic map of human myocardial infarction. Nature 608, 766–777 (2022). https://doi.org/10.1038/s41586-022-05060-x"
## 
## $pub_doi
## [1] "doi.org/10.1038/s41586-022-05060-x"
## 
## $pub_journal
## [1] "Nature"
## 
## $pub_year
## [1] 2022
## 
## $tags
## [1] "CTRL"
## 
## $workgroup
## [1] "KuppeLab"
## 
## $patient_group
## [1] "group_2"
## 
## $patient_region_id
## [1] "GT/IZ_P13"
```

---

## Data required for reproducible examples in SPATA2 tutorials. — example_data • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/reference/example_data.html

**Contents:**
- Data required for reproducible examples in SPATA2 tutorials.
- Format
- Details
- Contents

Character. Gene names in HUGO format.

Character. Name of the chromosome.

Integer. Starting position of the gene.

Integer. Ending positiong of the gene.

An object of class list of length 12.

@docType data @usage data(example_data)

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
example_data.Rd
```

Example 2 (unknown):
```unknown
example_data
```

Example 3 (r):
```r
example_data
```

Example 4 (r):
```r
example_data
```

---

## Copy Number Variations (CNV) • SPATA2

**URL:** http://127.0.0.1:9178/SPATA2/articles/cnv.html

**Contents:**
- Copy Number Variations (CNV)
- 1. Introduction
- 2. Running CNV Analysis
- 3. CNV Results
- 4. Visualization
  - 4.1 Heatmap
  - 4.2 Lineplot
  - 4.3 Surface
  - 4.4 Gradients

InferCNV is used to identify large-scale chromosomal copy number alterations in single cell RNA-Seq data including gains or deletions of chromosomes or large segments of such. Several publications have leveraged this technique. (Patel et al., 2014, Tirosh et al., 2016, Venteicher et al., 2017 )

Note: We are currently encountering problems with the function infercnv:::plot_cnv(). It does not prevent the copy number variation analysis. Sometimes, however, the heatmap is not plotted. Checkout your R console for hints in how far the function did not work properly. We are working on a solution for that. If you encounter warnings raised from runCNV()` let us know.

SPATA2 implements the package infercnv published and maintained by Broadinstitute and allows to integrate this technique in your workflow of analyzing spatial trancsriptomic data derived from malignancies.

As with all other functions prefixed with run*() the function runCNV() is a wrapper around all necessary functions needed to conduct copy-number-variation-analysis. The results needed for subsequent analysis steps are stored in the specified SPATA2 object (slot: @cnv). The infercnv-object is stored in the folder specified in the argument directory_cnv_folder.

If your desired set up deviates from the default you can reach any function of the inferncnv pipeline by entering it’s name as an argument and specify it’s input as a list of arguments with which you want it to be called.

Copy number variation analysis requires reference data. This includes a count matrix from healthy tissue, an annotation file as well as a data.frame that contains information about the chromosome positions. We provide reference data in the list SPATA2::cnv_ref.

runCNV() defaults to the content of this list. The documentation of runCNV() contains a detailed description of the requirements each reference input must meet in order for the function to work.

The results are stored in a list inside the SPATA2 object. This list can be obtained via getCnvResults().

Note, that the plots below might differ slightly from what you obtain after copy and pasting this code since you are working with a reduced version of the original UKF269T sample. To run this tutorial with the complete data set download sample UKF269T with the SPATAData package.

The gains and losses of chromosomal segments can be displayed via plotCnvHeatmap(). Without any meta data CNV heatmaps are not that insightful. If you want to visualize the results across certain groups to highlight differences across groups make use of the across and across_subset arguments.

You can add additional meta variables to the legend, numeric and categorical ones alike. Furthermore, you can subset the chromosomes to be displayed as well as the groups across which the results are shown. CNV heatmaps in SPATA2 actually consist of multiple ggplots assembled via the aplot package. You can adjust them by referring to them by name within the ggpLayer argument. For a detailed documentation of how to create the CNV heatmap you desire please refer to the extensive documentation via plotCnvHeatmap().

An additional option to visualize the results provides plotCnvLineplot().

The numeric values by which the copy number variations of each chromosome are represented are immediately transferred to the SPATA2 object’s feature data and are thus accessible for all functions that work with numeric variables. The character string specified in argument cnv_prefix combined with the chromosomes number determines the name by which you can refer to these feature variables.

Use plotSurface() to visualize chromosomal alterations directly on the histology.

As showcased in our corresponding vignette about spatial trajectories gradients of numeric variables can be displayed. Chromosomal alterations are numeric variables.

(Note that trajectory lineplots always rescale variables to 0-1 or to low-high.)

Developed by Jan Kueckelhaus, Dieter-Henrik Heiland.

Site built with pkgdown 2.1.0.

**Examples:**

Example 1 (unknown):
```unknown
infercnv:::plot_cnv()
```

Example 2 (unknown):
```unknown
# load required packages
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 object
object_t269 <- downloadSpataObject(sample_name = "UKF269T")

# alternatively, use diet version (results might differ slightly)
object_t269 <- loadExampleObject(sample_name = "UKF269T")

# only histology
plotSurface(object, = object_t269, pt_alpha = 0)

# histological grouping
plotSurface(object = object_t269, color_by = "histology")
```

Example 3 (r):
```r
# load required packages
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 object
object_t269 <- downloadSpataObject(sample_name = "UKF269T")

# alternatively, use diet version (results might differ slightly)
object_t269 <- loadExampleObject(sample_name = "UKF269T")

# only histology
plotSurface(object, = object_t269, pt_alpha = 0)

# histological grouping
plotSurface(object = object_t269, color_by = "histology")
```

Example 4 (r):
```r
# load required packages
library(SPATA2)
library(SPATAData)
library(tidyverse)

# load SPATA2 object
object_t269 <- downloadSpataObject(sample_name = "UKF269T")

# alternatively, use diet version (results might differ slightly)
object_t269 <- loadExampleObject(sample_name = "UKF269T")

# only histology
plotSurface(object, = object_t269, pt_alpha = 0)

# histological grouping
plotSurface(object = object_t269, color_by = "histology")
```

Example 5 (unknown):
```unknown
directory_cnv_folder
```

Example 6 (unknown):
```unknown
object_t269 <-
  runCNV(
    object = object_t269,
    # the directory must exist in your file system
    directory_cnv_folder = "data-gbm269/cnv-results", 
    cnv_prefix = "Chr"
    )
```

Example 7 (r):
```r
object_t269 <-
  runCNV(
    object = object_t269,
    # the directory must exist in your file system
    directory_cnv_folder = "data-gbm269/cnv-results", 
    cnv_prefix = "Chr"
    )
```

Example 8 (r):
```r
object_t269 <-
  runCNV(
    object = object_t269,
    # the directory must exist in your file system
    directory_cnv_folder = "data-gbm269/cnv-results", 
    cnv_prefix = "Chr"
    )
```

Example 9 (unknown):
```unknown
# change input
object_t269 <- 
  runCNV(
    object = object_t269
    directory_cnv_folder = "data-gbm269/cnv-results", 
    clear_noise_via_ref_mean_sd = list(sd_amplifier = 2)
    )
```

Example 10 (r):
```r
# change input
object_t269 <- 
  runCNV(
    object = object_t269
    directory_cnv_folder = "data-gbm269/cnv-results", 
    clear_noise_via_ref_mean_sd = list(sd_amplifier = 2)
    )
```

Example 11 (r):
```r
# change input
object_t269 <- 
  runCNV(
    object = object_t269
    directory_cnv_folder = "data-gbm269/cnv-results", 
    clear_noise_via_ref_mean_sd = list(sd_amplifier = 2)
    )
```

Example 12 (unknown):
```unknown
SPATA2::cnv_ref
```

Example 13 (unknown):
```unknown
names(cnv_ref)
```

Example 14 (r):
```r
names(cnv_ref)
```

Example 15 (r):
```r
names(cnv_ref)
```

Example 16 (unknown):
```unknown
## [1] "annotation" "mtr"        "regions"
```

Example 17 (unknown):
```unknown
## [1] "annotation" "mtr"        "regions"
```

Example 18 (unknown):
```unknown
summary(cnv_ref)
```

Example 19 (r):
```r
summary(cnv_ref)
```

Example 20 (r):
```r
summary(cnv_ref)
```

Example 21 (unknown):
```unknown
##            Length   Class      Mode
## annotation        1 data.frame list
## mtr        71067022 dgCMatrix  S4  
## regions           4 data.frame list
```

Example 22 (unknown):
```unknown
##            Length   Class      Mode
## annotation        1 data.frame list
## mtr        71067022 dgCMatrix  S4  
## regions           4 data.frame list
```

Example 23 (unknown):
```unknown
getCnvResults()
```

Example 24 (unknown):
```unknown
cnv_results <- getCnvResults(object_t269)

names(cnv_results)
```

Example 25 (r):
```r
cnv_results <- getCnvResults(object_t269)

names(cnv_results)
```

Example 26 (r):
```r
cnv_results <- getCnvResults(object_t269)

names(cnv_results)
```

Example 27 (unknown):
```unknown
## [1] "prefix"      "cnv_df"      "cnv_mtr"     "gene_pos_df" "regions_df"
```

Example 28 (unknown):
```unknown
## [1] "prefix"      "cnv_df"      "cnv_mtr"     "gene_pos_df" "regions_df"
```

Example 29 (unknown):
```unknown
# if you want the complete object
library(SPATAData)

object <- downloadSpataObject("UKF269T")
object <- runCNV(object)
```

Example 30 (r):
```r
# if you want the complete object
library(SPATAData)

object <- downloadSpataObject("UKF269T")
object <- runCNV(object)
```

Example 31 (r):
```r
# if you want the complete object
library(SPATAData)

object <- downloadSpataObject("UKF269T")
object <- runCNV(object)
```

Example 32 (unknown):
```unknown
plotCnvHeatmap()
```

Example 33 (unknown):
```unknown
across_subset
```

Example 34 (unknown):
```unknown
plotCnvHeatmap(object = object_t269, across = "histology", clrp = "npg")
```

Example 35 (r):
```r
plotCnvHeatmap(object = object_t269, across = "histology", clrp = "npg")
```

Example 36 (r):
```r
plotCnvHeatmap(object = object_t269, across = "histology", clrp = "npg")
```

Example 37 (unknown):
```unknown
plotCnvHeatmap()
```

Example 38 (unknown):
```unknown
# a more complex set up
plotCnvHeatmap(
  object = object_t269, 
  across = "histology", 
  across_subset = c("infiltrated", "tumor"), # dont show the transition part
  meta_vars = "SNAP25",  # visualize SNAP25 expression on the left
  meta_vars_clrs = c("SNAP25" = "inferno"), # with the inferno color spectrum 
  chrom_subset = c("1", "3", "7", "10", "14", "15", "18", "22"), # only show these chromosomes
  ggpLayers = list(arm = list(legendNone())) # remove the chrom arm legend
  )

# right plot
plotSurface(object_t269, color_by = "SNAP25", pt_clrsp = "inferno")
```

Example 39 (r):
```r
# a more complex set up
plotCnvHeatmap(
  object = object_t269, 
  across = "histology", 
  across_subset = c("infiltrated", "tumor"), # dont show the transition part
  meta_vars = "SNAP25",  # visualize SNAP25 expression on the left
  meta_vars_clrs = c("SNAP25" = "inferno"), # with the inferno color spectrum 
  chrom_subset = c("1", "3", "7", "10", "14", "15", "18", "22"), # only show these chromosomes
  ggpLayers = list(arm = list(legendNone())) # remove the chrom arm legend
  )

# right plot
plotSurface(object_t269, color_by = "SNAP25", pt_clrsp = "inferno")
```

Example 40 (r):
```r
# a more complex set up
plotCnvHeatmap(
  object = object_t269, 
  across = "histology", 
  across_subset = c("infiltrated", "tumor"), # dont show the transition part
  meta_vars = "SNAP25",  # visualize SNAP25 expression on the left
  meta_vars_clrs = c("SNAP25" = "inferno"), # with the inferno color spectrum 
  chrom_subset = c("1", "3", "7", "10", "14", "15", "18", "22"), # only show these chromosomes
  ggpLayers = list(arm = list(legendNone())) # remove the chrom arm legend
  )

# right plot
plotSurface(object_t269, color_by = "SNAP25", pt_clrsp = "inferno")
```

Example 41 (unknown):
```unknown
plotCnvLineplot()
```

Example 42 (unknown):
```unknown
plotCnvLineplot(
  object = object_t269,
  across = "histology", 
  n_bins_bcsp = 1000,
  n_bins_genes = 1000,
  nrow = 3
)
```

Example 43 (r):
```r
plotCnvLineplot(
  object = object_t269,
  across = "histology", 
  n_bins_bcsp = 1000,
  n_bins_genes = 1000,
  nrow = 3
)
```

Example 44 (r):
```r
plotCnvLineplot(
  object = object_t269,
  across = "histology", 
  n_bins_bcsp = 1000,
  n_bins_genes = 1000,
  nrow = 3
)
```

Example 45 (unknown):
```unknown
# cnv feature names
getCnvFeatureNames(object = object_t269) %>% head()
```

Example 46 (r):
```r
# cnv feature names
getCnvFeatureNames(object = object_t269) %>% head()
```

Example 47 (r):
```r
# cnv feature names
getCnvFeatureNames(object = object_t269) %>% head()
```

Example 48 (unknown):
```unknown
## [1] "Chr1" "Chr2" "Chr3" "Chr4" "Chr5" "Chr6"
```

Example 49 (unknown):
```unknown
## [1] "Chr1" "Chr2" "Chr3" "Chr4" "Chr5" "Chr6"
```

Example 50 (unknown):
```unknown
# are part of all feature names
getFeatureNames(object = object_t269) %>% head()
```

Example 51 (r):
```r
# are part of all feature names
getFeatureNames(object = object_t269) %>% head()
```

Example 52 (r):
```r
# are part of all feature names
getFeatureNames(object = object_t269) %>% head()
```

Example 53 (unknown):
```unknown
##            factor           integer           numeric           numeric 
##      "orig.ident"    "nFeature_RNA"      "percent.mt"      "percent.RB" 
##            factor            factor 
## "RNA_snn_res.0.8"     "bayes_space"
```

Example 54 (unknown):
```unknown
##            factor           integer           numeric           numeric 
##      "orig.ident"    "nFeature_RNA"      "percent.mt"      "percent.RB" 
##            factor            factor 
## "RNA_snn_res.0.8"     "bayes_space"
```

Example 55 (unknown):
```unknown
plotSurface()
```

Example 56 (unknown):
```unknown
plotSurface(
  object = object_t269, 
  color_by = "Chr7", 
  pt_clrsp = "Reds"
)

plotSurface(
  object = object_t269, 
  color_by = "Chr10", 
  pt_clrsp = "Oslo" 
)
```

Example 57 (r):
```r
plotSurface(
  object = object_t269, 
  color_by = "Chr7", 
  pt_clrsp = "Reds"
)

plotSurface(
  object = object_t269, 
  color_by = "Chr10", 
  pt_clrsp = "Oslo" 
)
```

Example 58 (r):
```r
plotSurface(
  object = object_t269, 
  color_by = "Chr7", 
  pt_clrsp = "Reds"
)

plotSurface(
  object = object_t269, 
  color_by = "Chr10", 
  pt_clrsp = "Oslo" 
)
```

Example 59 (unknown):
```unknown
plotSpatialTrajectories(
  object = object_t269, 
  ids = "horizontal_mid", 
  color_by = "Chr7", 
  pt_clrsp = "Reds 3"
)

plotSpatialTrajectories(
  object = object_t269, 
  ids = "horizontal_mid", 
  color_by = "Chr10", 
  pt_clrsp = "Oslo"
)

plotStsLineplot(
  object = object_t269, 
  id = "horizontal_mid", 
  variables = "Chr7" 
)

plotStsLineplot(
  object = object_t269, 
  id = "horizontal_mid", 
  variables = "Chr10", 
  line_color = "blue" 
)
```

Example 60 (r):
```r
plotSpatialTrajectories(
  object = object_t269, 
  ids = "horizontal_mid", 
  color_by = "Chr7", 
  pt_clrsp = "Reds 3"
)

plotSpatialTrajectories(
  object = object_t269, 
  ids = "horizontal_mid", 
  color_by = "Chr10", 
  pt_clrsp = "Oslo"
)

plotStsLineplot(
  object = object_t269, 
  id = "horizontal_mid", 
  variables = "Chr7" 
)

plotStsLineplot(
  object = object_t269, 
  id = "horizontal_mid", 
  variables = "Chr10", 
  line_color = "blue" 
)
```

Example 61 (r):
```r
plotSpatialTrajectories(
  object = object_t269, 
  ids = "horizontal_mid", 
  color_by = "Chr7", 
  pt_clrsp = "Reds 3"
)

plotSpatialTrajectories(
  object = object_t269, 
  ids = "horizontal_mid", 
  color_by = "Chr10", 
  pt_clrsp = "Oslo"
)

plotStsLineplot(
  object = object_t269, 
  id = "horizontal_mid", 
  variables = "Chr7" 
)

plotStsLineplot(
  object = object_t269, 
  id = "horizontal_mid", 
  variables = "Chr10", 
  line_color = "blue" 
)
```

---
