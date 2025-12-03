# Cellchat-Pkg-Local-Fixed - Spatial Tutorials

**Pages:** 12

---

## CellChat inference and analysis of spatially proximal cell-cell communication from spatially resolved transcriptomics

**URL:** http://127.0.0.1:9160/tutorials_html/CellChat_analysis_of_spatial_transcriptomics_data.html

**Contents:**
- CellChat inference and analysis of spatially proximal cell-cell communication from spatially resolved transcriptomics
    - Suoqin Jin
    - 22 February, 2024
- Load the required libraries
- Part I: Data input & processing and initialization of CellChat object
- Load data
- Create a CellChat object
- Set the ligand-receptor interaction database
- Preprocessing the expression data for cell-cell communication analysis
- Part II: Inference of cell-cell communication network
- Compute the communication probability and infer cellular communication network
- Extract the inferred cellular communication network as a data frame
- Infer the cell-cell communication at a signaling pathway level
- Calculate the aggregated cell-cell communication network
- Part III: Visualization of cell-cell communication network
- Part V: Save the CellChat object
- Part VI: Explore the cell-cell communication through the Interactive CellChat Explorer
- Part VII: Application to different technologies of spatially-resolved transcriptomics

This vignette outlines the steps of inference, analysis and visualization of cell-cell communication network for a single spatial transcriptomics dataset using CellChat. We showcase CellChat’s application to spatial transcriptomics data by applying it to a mouse brain 10X visium dataset (https://www.10xgenomics.com/resources/datasets/mouse-brain-serial-section-1-sagittal-anterior-1-standard-1-0-0). Biological annotations of spots (i.e., cell group information) are predicted using Seurat (https://satijalab.org/seurat/articles/spatial_vignette.html).

CellChat requires gene expression and spatial location data of spots/cells as the user input and models the probability of cell-cell communication by integrating gene expression with spatial distance as well as prior knowledge of the interactions between signaling ligands, receptors and their cofactors.

Upon infering the intercellular communication network, CellChat’s various functionality can be used for further data exploration, analysis, and visualization.

When inferring spatially-proximal cell-cell communication from spatially resolved transcriptomic data, user also should provide spatial coordinates/locations of spot/cell centroids. In addition, to filter out cell-cell communication beyond the maximum diffusion range of molecules (e.g., ~250μm), CellChat needs to compute the cell centroid-to-centroid distance in the unit of micrometers. Therefore, for spatial technologies that only provide spatial coordinates in pixels, CellChat converts spatial coordinates from pixels to micrometers by requiring users to input the conversion factor.

CellChat requires four user inputs:

data.input (Gene expression data of spots/cells): genes should be in rows with rownames and cells in columns with colnames. Normalized data (e.g., library-size normalization and then log-transformed with a pseudocount of 1) is required as input for CellChat analysis. If user provides count data, we provide a normalizeData function to account for library size and then do log-transformed.

meta (User assigned cell labels and samples labels): a data frame (rows are cells with rownames) consisting of cell information, which will be used for defining cell groups. A column named samples should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.

coordinates (Spatial coordinates of spots/cells): a data frame in which each row gives the spatial coordinates/locations of each cell/spot centroid.

spatial.factors (Spatial factors of spatial distance): a data frame containing two distance factors ratio and tol, which is dependent on spatial transcriptomics technologies (and specific datasets). (i) ratio: the conversion factor when converting spatial coordinates from Pixels or other units to Micrometers (i.e.,Microns). For example, setting ratio = 0.18 indicates that 1 pixel equals 0.18um in the coordinates. (ii) tol: the tolerance factor to increase the robustness when comparing the center-to-center distance against the interaction.range. This can be the half value of cell/spot size in the unit of um. Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed explanations and setting of different technologies of spatial transcriptomics data.

When inferring contact-dependent or juxtacrine signaling by setting contact.dependent = TRUE in computeCommunProb, and using L-R pairs from Cell-Cell Contact signaling classified in CellChatDB$interaction$annotation, CellChat requires another one user input:

Instead of providing contact.range, users may alternatively provide a value of contact.knn.k, in order to restrict the contact-dependent signaling within the k-nearest neighbors (knn).

USERS can create a new CellChat object from a data matrix or Seurat. If input is a Seurat object, the meta data in the object will be used by default and USER must provide group.by to define the cell groups. e.g, group.by = “ident” for the default cell identities in Seurat object.

NB: If USERS load previously calculated CellChat object (version < 2.1.0), please update the object via updateCellChat

Before users can employ CellChat to infer cell-cell communication, they need to set the ligand-receptor interaction database and identify over-expressed ligands or receptors.

Our database CellChatDB is a manually curated database of literature-supported ligand-receptor interactions in both human and mouse. CellChatDB v2 contains ~3,300 validated molecular interactions, including ~40% of secrete autocrine/paracrine signaling interactions, ~17% of extracellular matrix (ECM)-receptor interactions, ~13% of cell-cell contact interactions and ~30% non-protein signaling. Compared to CellChatDB v1, CellChatDB v2 adds more than 1000 protein and non-protein interactions such as metabolic and synaptic signaling. It should be noted that for molecules that are not directly related to genes measured in scRNA-seq, CellChat v2 estimates the expression of ligands and receptors using those molecules’ key mediators or enzymes for potential communication mediated by non-proteins.

CellChatDB v2 also adds additional functional annotations of ligand-receptor pairs, such as UniProtKB keywords (including biological process, molecular function, functional class, disease, etc), subcellular location and relevance to neurotransmitter.

Users can update CellChatDB by adding their own curated ligand-receptor pairs. Please check the tutorial on updating the ligand-receptor interaction database CellChatDB.

When analyzing human samples, use the database CellChatDB.human; when analyzing mouse samples, use the database CellChatDB.mouse. CellChatDB categorizes ligand-receptor pairs into different types, including “Secreted Signaling”, “ECM-Receptor”, “Cell-Cell Contact” and “Non-protein Signaling”. By default, the “Non-protein Signaling” are not used.

To infer the cell state-specific communications, CellChat identifies over-expressed ligands or receptors in one cell group and then identifies over-expressed ligand-receptor interactions if either ligand or receptor are over-expressed.

We also provide a function to project gene expression data onto protein-protein interaction (PPI) network. Specifically, a diffusion process is used to smooth genes’ expression values based on their neighbors’ defined in a high-confidence experimentally validated protein-protein network. This function is useful when analyzing single-cell data with shallow sequencing depth because the projection reduces the dropout effects of signaling genes, in particular for possible zero expression of subunits of ligands/receptors. One might be concerned about the possible artifact introduced by this diffusion process, however, it will only introduce very weak communications. By default CellChat uses the raw data (i.e., object@data.signaling) instead of the projected data. To use the projected data, users should run the function projectData before running computeCommunProb, and then set raw.use = FALSE when running computeCommunProb.

CellChat infers the biologically significant cell-cell communication by assigning each interaction with a probability value and peforming a permutation test. CellChat models the probability of cell-cell communication by integrating gene expression with prior known knowledge of the interactions between signaling ligands, receptors and their cofactors using the law of mass action.

CAUTION: The number of inferred ligand-receptor pairs clearly depends on the method for calculating the average gene expression per cell group. By default, CellChat uses a statistically robust mean method called ‘trimean’, which produces fewer interactions than other methods. However, we find that CellChat performs well at predicting stronger interactions, which is very helpful for narrowing down on interactions for further experimental validations. In computeCommunProb, we provide an option for using other methods, such as 5% and 10% truncated mean, to calculating the average gene expression. Of note, ‘trimean’ approximates 25% truncated mean, implying that the average gene expression is zero if the percent of expressed cells in one group is less than 25%. To use 10% truncated mean, USER can set type = "truncatedMean" and trim = 0.1. To determine a proper value of trim, CellChat provides a function computeAveExpr, which can help to check the average expression of signaling genes of interest, e.g, computeAveExpr(cellchat, features = c("CXCL12","CXCR4"), type = "truncatedMean", trim = 0.1). Therefore, if well-known signaling pathways in the studied biological process are not predicted, users can try truncatedMean with lower values of trim to change the method for calculating the average gene expression per cell group.

To quickly examine the inference results, USER can set nboot = 20 in computeCommunProb. Then “pvalue < 0.05” means none of the permutation results are larger than the observed communication probability.

If well-known signaling pathways in the studied biological process are not predicted, USER can try truncatedMean with lower values of trim to change the method for calculating the average gene expression per cell group.

USERS may need to adjust the parameter scale.distance when working on data from other spatial transcriptomics technologies. Please check the documentation in detail via ?computeCommunProb.

When inferring contact-dependent or juxtacrine signaling, users should provide a value of contact.range and set contact.dependent = TRUE. Briefly, users can set contact.range = 10, which is a typical human cell size. However, for low-resolution spatial data such as 10X visium, it should be the cell center-to-center distance (i.e., contact.range = 100 for 10X visium data). Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed explanations. In this example, we did not use the L-R pairs from Cell-Cell Contact signaling, therefore we can set contact.dependent = FALSE and contact.range = NULL. But as an illustration, we use the following settings that lead to the same results.

Users can filter out the cell-cell communication if there are only few cells in certain cell groups. By default, the minimum number of cells required in each cell group for cell-cell communication is 10.

We provide a function subsetCommunication to easily access the inferred cell-cell communications of interest. For example,

df.net <- subsetCommunication(cellchat) returns a data frame consisting of all the inferred cell-cell communications at the level of ligands/receptors. Set slot.name = "netP" to access the the inferred communications at the level of signaling pathways

df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5)) gives the inferred cell-cell communications sending from cell groups 1 and 2 to cell groups 4 and 5.

df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb")) gives the inferred cell-cell communications mediated by signaling WNT and TGFb.

CellChat computes the communication probability on signaling pathway level by summarizing the communication probabilities of all ligands-receptors interactions associated with each signaling pathway.

NB: The inferred intercellular communication network of each ligand-receptor pair and each signaling pathway is stored in the slot ‘net’ and ‘netP’, respectively.

We can calculate the aggregated cell-cell communication network by counting the number of links or summarizing the communication probability. USER can also calculate the aggregated network among a subset of cell groups by setting sources.use and targets.use.

We can also visualize the aggregated cell-cell communication network. For example, showing the number of interactions or the total interaction strength (weights) between any two cell groups using circle plot or heatmap plot.

Upon infering the cell-cell communication network, CellChat provides various functionality for further data exploration, analysis, and visualization. Here we only showcase the circle plot and the new spatial plot.

Visualization of cell-cell communication at different levels: One can visualize the inferred communication network of signaling pathways using netVisual_aggregate, and visualize the inferred communication networks of individual L-R pairs associated with that signaling pathway using netVisual_individual.

Here we take input of one signaling pathway as an example. All the signaling pathways showing significant communications can be accessed by cellchat@netP$pathways.

Compute and visualize the network centrality scores:

Visualize gene expression distribution on tissue

NB: Upon infering the intercellular communication network from spatial transcriptomics data, CellChat’s various functionality can be used for further data exploration, analysis, and visualization. Please check other functionalities in the basic tutorial of CellChat

Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed setting of different technologies of spatial transcriptomics data.

**Examples:**

Example 1 (r):
```r
ptm = Sys.time()

library(CellChat)
library(patchwork)
options(stringsAsFactors = FALSE)
```

Example 2 (r):
```r
ptm = Sys.time()

library(CellChat)
library(patchwork)
options(stringsAsFactors = FALSE)
```

Example 3 (unknown):
```unknown
normalizeData
```

Example 4 (unknown):
```unknown
coordinates
```

Example 5 (unknown):
```unknown
spatial.factors
```

Example 6 (unknown):
```unknown
ratio = 0.18
```

Example 7 (unknown):
```unknown
interaction.range
```

Example 8 (unknown):
```unknown
contact.dependent = TRUE
```

Example 9 (unknown):
```unknown
computeCommunProb
```

Example 10 (unknown):
```unknown
Cell-Cell Contact
```

Example 11 (unknown):
```unknown
CellChatDB$interaction$annotation
```

Example 12 (unknown):
```unknown
contact.range
```

Example 13 (unknown):
```unknown
contact.range
```

Example 14 (unknown):
```unknown
contact.range = 10
```

Example 15 (unknown):
```unknown
contact.range = 100
```

Example 16 (unknown):
```unknown
computeCellDistance
```

Example 17 (unknown):
```unknown
contact.range
```

Example 18 (unknown):
```unknown
contact.knn.k
```

Example 19 (r):
```r
# Here we load a Seurat object of 10X Visium mouse cortex data and its associated cell meta data
load("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/visium_mouse_cortex_annotated_full.RData")
# show the image and annotated spots
color.use <- scPalette(nlevels(visium.brain)); names(color.use) <- levels(visium.brain)
#> Loading required package: SeuratObject
#> Loading required package: sp
#> The legacy packages maptools, rgdal, and rgeos, underpinning the sp package,
#> which was just loaded, were retired in October 2023.
#> Please refer to R-spatial evolution reports for details, especially
#> https://r-spatial.org/r/2023/05/15/evolution4.html.
#> It may be desirable to make the sf package available;
#> package maintainers should consider adding sf to Suggests:.
#> 'SeuratObject' was built with package 'Matrix' 1.6.3 but the current
#> version is 1.6.5; it is recomended that you reinstall 'SeuratObject' as
#> the ABI for 'Matrix' may have changed
#> 
#> Attaching package: 'SeuratObject'
#> The following object is masked from 'package:BiocGenerics':
#> 
#>     intersect
#> The following object is masked from 'package:base':
#> 
#>     intersect
#> Loading required package: Seurat
#> 
#> Attaching package: 'Seurat'
#> The following object is masked from 'package:igraph':
#> 
#>     components
Seurat::SpatialDimPlot(visium.brain, label = T, label.size = 3, cols = color.use)
#> Scale for fill is already present.
#> Adding another scale for fill, which will replace the existing scale.
```

Example 20 (r):
```r
# Here we load a Seurat object of 10X Visium mouse cortex data and its associated cell meta data
load("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/visium_mouse_cortex_annotated_full.RData")
# show the image and annotated spots
color.use <- scPalette(nlevels(visium.brain)); names(color.use) <- levels(visium.brain)
#> Loading required package: SeuratObject
#> Loading required package: sp
#> The legacy packages maptools, rgdal, and rgeos, underpinning the sp package,
#> which was just loaded, were retired in October 2023.
#> Please refer to R-spatial evolution reports for details, especially
#> https://r-spatial.org/r/2023/05/15/evolution4.html.
#> It may be desirable to make the sf package available;
#> package maintainers should consider adding sf to Suggests:.
#> 'SeuratObject' was built with package 'Matrix' 1.6.3 but the current
#> version is 1.6.5; it is recomended that you reinstall 'SeuratObject' as
#> the ABI for 'Matrix' may have changed
#> 
#> Attaching package: 'SeuratObject'
#> The following object is masked from 'package:BiocGenerics':
#> 
#>     intersect
#> The following object is masked from 'package:base':
#> 
#>     intersect
#> Loading required package: Seurat
#> 
#> Attaching package: 'Seurat'
#> The following object is masked from 'package:igraph':
#> 
#>     components
Seurat::SpatialDimPlot(visium.brain, label = T, label.size = 3, cols = color.use)
#> Scale for fill is already present.
#> Adding another scale for fill, which will replace the existing scale.
```

Example 21 (r):
```r
# Prepare input data for CelChat analysis
data.input = Seurat::GetAssayData(visium.brain, slot = "data", assay = "SCT") # normalized data matrix
#> Warning: The `slot` argument of `GetAssayData()` is deprecated as of SeuratObject 5.0.0.
#> ℹ Please use the `layer` argument instead.
#> This warning is displayed once every 8 hours.
#> Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
#> generated.

# define the meta data: 
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta = data.frame(labels = Seurat::Idents(visium.brain), samples = "sample1", row.names = names(Seurat::Idents(visium.brain))) # manually create a dataframe consisting of the cell labels
meta$samples <- factor(meta$samples)
unique(meta$labels) # check the cell labels
#> [1] L2/3 IT Astro   L6b     L5 IT   L6 IT   L6 CT   L4      Oligo  
#> Levels: Astro L2/3 IT L4 L5 IT L6 IT L6 CT L6b Oligo
unique(meta$samples) # check the sample labels
#> [1] sample1
#> Levels: sample1

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs = Seurat::GetTissueCoordinates(visium.brain, scale = NULL, cols = c("imagerow", "imagecol")) 

# Spatial factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data_visium-brain", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
#> [1] 99.52835
```

Example 22 (r):
```r
# Prepare input data for CelChat analysis
data.input = Seurat::GetAssayData(visium.brain, slot = "data", assay = "SCT") # normalized data matrix
#> Warning: The `slot` argument of `GetAssayData()` is deprecated as of SeuratObject 5.0.0.
#> ℹ Please use the `layer` argument instead.
#> This warning is displayed once every 8 hours.
#> Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
#> generated.

# define the meta data: 
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta = data.frame(labels = Seurat::Idents(visium.brain), samples = "sample1", row.names = names(Seurat::Idents(visium.brain))) # manually create a dataframe consisting of the cell labels
meta$samples <- factor(meta$samples)
unique(meta$labels) # check the cell labels
#> [1] L2/3 IT Astro   L6b     L5 IT   L6 IT   L6 CT   L4      Oligo  
#> Levels: Astro L2/3 IT L4 L5 IT L6 IT L6 CT L6b Oligo
unique(meta$samples) # check the sample labels
#> [1] sample1
#> Levels: sample1

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs = Seurat::GetTissueCoordinates(visium.brain, scale = NULL, cols = c("imagerow", "imagecol")) 

# Spatial factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data_visium-brain", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
#> [1] 99.52835
```

Example 23 (unknown):
```unknown
updateCellChat
```

Example 24 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  Astro, L2/3 IT, L4, L5 IT, L6 IT, L6 CT, L6b, Oligo
cellchat
#> An object of class CellChat created from a single dataset 
#>  16019 genes.
#>  1073 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                    x_cent y_cent
#> AAACAGAGCGACTCCT-1   3164   7950
#> AAACCGGGTAGGTACC-1   6517   3407
#> AAACCGTTCGTCCAGG-1   7715   4371
#> AAACTCGTGATATAAG-1   4242   9258
#> AAAGGGATGTAGCAAG-1   4362   5747
#> AAATAACCATACGGGA-1   3164   7537
```

Example 25 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  Astro, L2/3 IT, L4, L5 IT, L6 IT, L6 CT, L6b, Oligo
cellchat
#> An object of class CellChat created from a single dataset 
#>  16019 genes.
#>  1073 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                    x_cent y_cent
#> AAACAGAGCGACTCCT-1   3164   7950
#> AAACCGGGTAGGTACC-1   6517   3407
#> AAACCGTTCGTCCAGG-1   7715   4371
#> AAACTCGTGATATAAG-1   4242   9258
#> AAAGGGATGTAGCAAG-1   4362   5747
#> AAATAACCATACGGGA-1   3164   7537
```

Example 26 (unknown):
```unknown
CellChatDB.human
```

Example 27 (unknown):
```unknown
CellChatDB.mouse
```

Example 28 (r):
```r
CellChatDB <- CellChatDB.mouse # use CellChatDB.human if running on human data
showDatabaseCategory(CellChatDB)
```

Example 29 (r):
```r
CellChatDB <- CellChatDB.mouse # use CellChatDB.human if running on human data
showDatabaseCategory(CellChatDB)
```

Example 30 (r):
```r
# Show the structure of the database
dplyr::glimpse(CellChatDB$interaction)
#> Rows: 3,379
#> Columns: 28
#> $ interaction_name         <chr> "TGFB1_TGFBR1_TGFBR2", "TGFB2_TGFBR1_TGFBR2",…
#> $ pathway_name             <chr> "TGFb", "TGFb", "TGFb", "TGFb", "TGFb", "TGFb…
#> $ ligand                   <chr> "Tgfb1", "Tgfb2", "Tgfb3", "Tgfb1", "Tgfb1", …
#> $ receptor                 <chr> "TGFbR1_R2", "TGFbR1_R2", "TGFbR1_R2", "ACVR1…
#> $ agonist                  <chr> "TGFb agonist", "TGFb agonist", "TGFb agonist…
#> $ antagonist               <chr> "TGFb antagonist", "TGFb antagonist", "TGFb a…
#> $ co_A_receptor            <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ co_I_receptor            <chr> "TGFb inhibition receptor", "TGFb inhibition …
#> $ evidence                 <chr> "KEGG: mmu04350", "KEGG: mmu04350", "KEGG: mm…
#> $ annotation               <chr> "Secreted Signaling", "Secreted Signaling", "…
#> $ interaction_name_2       <chr> "Tgfb1 - (Tgfbr1+Tgfbr2)", "Tgfb2  - (Tgfbr1+…
#> $ is_neurotransmitter      <lgl> FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FAL…
#> $ ligand.symbol            <chr> "Tgfb1", "Tgfb2", "Tgfb3", "Tgfb1", "Tgfb1", …
#> $ ligand.family            <chr> "TGF-beta", "TGF-beta", "TGF-beta", "TGF-beta…
#> $ ligand.location          <chr> "Extracellular matrix, Secreted, Extracellula…
#> $ ligand.keyword           <chr> "Disease variant, Signal, Reference proteome,…
#> $ ligand.secreted_type     <chr> "growth factor", "growth factor", "cytokine;g…
#> $ ligand.transmembrane     <lgl> FALSE, FALSE, TRUE, FALSE, FALSE, FALSE, FALS…
#> $ receptor.symbol          <chr> "Tgfbr1, Tgfbr2", "Tgfbr1, Tgfbr2", "Tgfbr1, …
#> $ receptor.family          <chr> "Protein kinase superfamily, TKL Ser/Thr prot…
#> $ receptor.location        <chr> "Cell membrane, Secreted, Membrane raft, Cell…
#> $ receptor.keyword         <chr> "Membrane, Secreted, Disulfide bond, Kinase, …
#> $ receptor.surfaceome_main <chr> "Receptors", "Receptors", "Receptors", "Recep…
#> $ receptor.surfaceome_sub  <chr> "Act.TGFB;Kinase", "Act.TGFB;Kinase", "Act.TG…
#> $ receptor.adhesome        <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ receptor.secreted_type   <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ receptor.transmembrane   <lgl> TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRU…
#> $ version                  <chr> "CellChatDB v1", "CellChatDB v1", "CellChatDB…

# use a subset of CellChatDB for cell-cell communication analysis
CellChatDB.use <- subsetDB(CellChatDB, search = "Secreted Signaling", key = "annotation") # use Secreted Signaling

# Only uses the Secreted Signaling from CellChatDB v1
#  CellChatDB.use <- subsetDB(CellChatDB, search = list(c("Secreted Signaling"), c("CellChatDB v1")), key = c("annotation", "version"))

# use all CellChatDB except for "Non-protein Signaling" for cell-cell communication analysis
# CellChatDB.use <- subsetDB(CellChatDB)


# use all CellChatDB for cell-cell communication analysis
# CellChatDB.use <- CellChatDB # simply use the default CellChatDB. We do not suggest to use it in this way because CellChatDB v2 includes "Non-protein Signaling" (i.e., metabolic and synaptic signaling) that can be only estimated from gene expression data. 

# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 31 (r):
```r
# Show the structure of the database
dplyr::glimpse(CellChatDB$interaction)
#> Rows: 3,379
#> Columns: 28
#> $ interaction_name         <chr> "TGFB1_TGFBR1_TGFBR2", "TGFB2_TGFBR1_TGFBR2",…
#> $ pathway_name             <chr> "TGFb", "TGFb", "TGFb", "TGFb", "TGFb", "TGFb…
#> $ ligand                   <chr> "Tgfb1", "Tgfb2", "Tgfb3", "Tgfb1", "Tgfb1", …
#> $ receptor                 <chr> "TGFbR1_R2", "TGFbR1_R2", "TGFbR1_R2", "ACVR1…
#> $ agonist                  <chr> "TGFb agonist", "TGFb agonist", "TGFb agonist…
#> $ antagonist               <chr> "TGFb antagonist", "TGFb antagonist", "TGFb a…
#> $ co_A_receptor            <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ co_I_receptor            <chr> "TGFb inhibition receptor", "TGFb inhibition …
#> $ evidence                 <chr> "KEGG: mmu04350", "KEGG: mmu04350", "KEGG: mm…
#> $ annotation               <chr> "Secreted Signaling", "Secreted Signaling", "…
#> $ interaction_name_2       <chr> "Tgfb1 - (Tgfbr1+Tgfbr2)", "Tgfb2  - (Tgfbr1+…
#> $ is_neurotransmitter      <lgl> FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FAL…
#> $ ligand.symbol            <chr> "Tgfb1", "Tgfb2", "Tgfb3", "Tgfb1", "Tgfb1", …
#> $ ligand.family            <chr> "TGF-beta", "TGF-beta", "TGF-beta", "TGF-beta…
#> $ ligand.location          <chr> "Extracellular matrix, Secreted, Extracellula…
#> $ ligand.keyword           <chr> "Disease variant, Signal, Reference proteome,…
#> $ ligand.secreted_type     <chr> "growth factor", "growth factor", "cytokine;g…
#> $ ligand.transmembrane     <lgl> FALSE, FALSE, TRUE, FALSE, FALSE, FALSE, FALS…
#> $ receptor.symbol          <chr> "Tgfbr1, Tgfbr2", "Tgfbr1, Tgfbr2", "Tgfbr1, …
#> $ receptor.family          <chr> "Protein kinase superfamily, TKL Ser/Thr prot…
#> $ receptor.location        <chr> "Cell membrane, Secreted, Membrane raft, Cell…
#> $ receptor.keyword         <chr> "Membrane, Secreted, Disulfide bond, Kinase, …
#> $ receptor.surfaceome_main <chr> "Receptors", "Receptors", "Receptors", "Recep…
#> $ receptor.surfaceome_sub  <chr> "Act.TGFB;Kinase", "Act.TGFB;Kinase", "Act.TG…
#> $ receptor.adhesome        <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ receptor.secreted_type   <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ receptor.transmembrane   <lgl> TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRU…
#> $ version                  <chr> "CellChatDB v1", "CellChatDB v1", "CellChatDB…

# use a subset of CellChatDB for cell-cell communication analysis
CellChatDB.use <- subsetDB(CellChatDB, search = "Secreted Signaling", key = "annotation") # use Secreted Signaling

# Only uses the Secreted Signaling from CellChatDB v1
#  CellChatDB.use <- subsetDB(CellChatDB, search = list(c("Secreted Signaling"), c("CellChatDB v1")), key = c("annotation", "version"))

# use all CellChatDB except for "Non-protein Signaling" for cell-cell communication analysis
# CellChatDB.use <- subsetDB(CellChatDB)


# use all CellChatDB for cell-cell communication analysis
# CellChatDB.use <- CellChatDB # simply use the default CellChatDB. We do not suggest to use it in this way because CellChatDB v2 includes "Non-protein Signaling" (i.e., metabolic and synaptic signaling) that can be only estimated from gene expression data. 

# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 32 (unknown):
```unknown
object@data.signaling
```

Example 33 (unknown):
```unknown
projectData
```

Example 34 (unknown):
```unknown
computeCommunProb
```

Example 35 (unknown):
```unknown
raw.use = FALSE
```

Example 36 (unknown):
```unknown
computeCommunProb
```

Example 37 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat, variable.both = F)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 648
 
# project gene expression data onto PPI (Optional: when running it, USER should set `raw.use = FALSE` in the function `computeCommunProb()` in order to use the projected data)
# cellchat <- projectData(cellchat, PPI.mouse)
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 18.24813
```

Example 38 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat, variable.both = F)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 648
 
# project gene expression data onto PPI (Optional: when running it, USER should set `raw.use = FALSE` in the function `computeCommunProb()` in order to use the projected data)
# cellchat <- projectData(cellchat, PPI.mouse)
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 18.24813
```

Example 39 (unknown):
```unknown
computeCommunProb
```

Example 40 (unknown):
```unknown
type = "truncatedMean"
```

Example 41 (unknown):
```unknown
computeAveExpr
```

Example 42 (unknown):
```unknown
computeAveExpr(cellchat, features = c("CXCL12","CXCR4"), type =  "truncatedMean", trim = 0.1)
```

Example 43 (unknown):
```unknown
truncatedMean
```

Example 44 (unknown):
```unknown
computeCommunProb
```

Example 45 (unknown):
```unknown
truncatedMean
```

Example 46 (unknown):
```unknown
scale.distance
```

Example 47 (unknown):
```unknown
?computeCommunProb
```

Example 48 (unknown):
```unknown
contact.range
```

Example 49 (unknown):
```unknown
contact.dependent = TRUE
```

Example 50 (unknown):
```unknown
contact.range = 10
```

Example 51 (unknown):
```unknown
contact.range = 100
```

Example 52 (unknown):
```unknown
Cell-Cell Contact
```

Example 53 (unknown):
```unknown
contact.dependent = FALSE
```

Example 54 (unknown):
```unknown
contact.range = NULL
```

Example 55 (r):
```r
ptm = Sys.time()

cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1,
                              distance.use = TRUE, interaction.range = 250, scale.distance = 0.01,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data using distances as constraints of the computed communication probability <<< [2024-02-22 10:39:52.098053]"
#> Molecules of the input L-R pairs are diffusible. Run CellChat in a diffusion manner based on the `interaction.range`.
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2024-02-22 10:54:30.589965]"
```

Example 56 (r):
```r
ptm = Sys.time()

cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1,
                              distance.use = TRUE, interaction.range = 250, scale.distance = 0.01,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data using distances as constraints of the computed communication probability <<< [2024-02-22 10:39:52.098053]"
#> Molecules of the input L-R pairs are diffusible. Run CellChat in a diffusion manner based on the `interaction.range`.
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2024-02-22 10:54:30.589965]"
```

Example 57 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
```

Example 58 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
```

Example 59 (unknown):
```unknown
subsetCommunication
```

Example 60 (unknown):
```unknown
df.net <- subsetCommunication(cellchat)
```

Example 61 (unknown):
```unknown
slot.name = "netP"
```

Example 62 (unknown):
```unknown
df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5))
```

Example 63 (unknown):
```unknown
df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb"))
```

Example 64 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 65 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 66 (unknown):
```unknown
sources.use
```

Example 67 (unknown):
```unknown
targets.use
```

Example 68 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 879.9437
```

Example 69 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 879.9437
```

Example 70 (r):
```r
ptm = Sys.time()

groupSize <- as.numeric(table(cellchat@idents))
par(mfrow = c(1,2), xpd=TRUE)
netVisual_circle(cellchat@net$count, vertex.weight = rowSums(cellchat@net$count), weight.scale = T, label.edge= F, title.name = "Number of interactions")
netVisual_circle(cellchat@net$weight, vertex.weight = rowSums(cellchat@net$weight), weight.scale = T, label.edge= F, title.name = "Interaction weights/strength")
```

Example 71 (r):
```r
ptm = Sys.time()

groupSize <- as.numeric(table(cellchat@idents))
par(mfrow = c(1,2), xpd=TRUE)
netVisual_circle(cellchat@net$count, vertex.weight = rowSums(cellchat@net$count), weight.scale = T, label.edge= F, title.name = "Number of interactions")
netVisual_circle(cellchat@net$weight, vertex.weight = rowSums(cellchat@net$weight), weight.scale = T, label.edge= F, title.name = "Interaction weights/strength")
```

Example 72 (r):
```r
netVisual_heatmap(cellchat, measure = "count", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 73 (r):
```r
netVisual_heatmap(cellchat, measure = "count", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 74 (r):
```r
netVisual_heatmap(cellchat, measure = "weight", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 75 (r):
```r
netVisual_heatmap(cellchat, measure = "weight", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 76 (unknown):
```unknown
circle plot
```

Example 77 (unknown):
```unknown
spatial plot
```

Example 78 (unknown):
```unknown
netVisual_aggregate
```

Example 79 (unknown):
```unknown
netVisual_individual
```

Example 80 (unknown):
```unknown
cellchat@netP$pathways
```

Example 81 (r):
```r
pathways.show <- c("IGF") 
# Circle plot
par(mfrow=c(1,1), xpd = TRUE) # `xpd = TRUE` should be added to show the title
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "circle")
```

Example 82 (r):
```r
pathways.show <- c("IGF") 
# Circle plot
par(mfrow=c(1,1), xpd = TRUE) # `xpd = TRUE` should be added to show the title
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "circle")
```

Example 83 (r):
```r
# Spatial plot
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "spatial", edge.width.max = 2, vertex.size.max = 1, alpha.image = 0.2, vertex.label.cex = 3.5)
```

Example 84 (r):
```r
# Spatial plot
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "spatial", edge.width.max = 2, vertex.size.max = 1, alpha.image = 0.2, vertex.label.cex = 3.5)
```

Example 85 (r):
```r
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 1.59349
```

Example 86 (r):
```r
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 1.59349
```

Example 87 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 8, height = 2.5, font.size = 10)
```

Example 88 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 8, height = 2.5, font.size = 10)
```

Example 89 (r):
```r
# USER can show this information on the spatial transcriptomics when visualizing a signaling network, e.g., bigger circle indicates larger incoming signaling
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "spatial", edge.width.max = 2, alpha.image = 0.2, vertex.weight = "incoming", vertex.size.max = 4, vertex.label.cex = 3.5)
```

Example 90 (r):
```r
# USER can show this information on the spatial transcriptomics when visualizing a signaling network, e.g., bigger circle indicates larger incoming signaling
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "spatial", edge.width.max = 2, alpha.image = 0.2, vertex.weight = "incoming", vertex.size.max = 4, vertex.label.cex = 3.5)
```

Example 91 (r):
```r
# Take an input of a few genes
spatialFeaturePlot(cellchat, features = c("Igf1","Igf1r"), point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 92 (r):
```r
# Take an input of a few genes
spatialFeaturePlot(cellchat, features = c("Igf1","Igf1r"), point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 93 (r):
```r
# Take an input of a ligand-receptor pair
spatialFeaturePlot(cellchat, pairLR.use = "IGF1_IGF1R", point.size = 0.5, do.binary = FALSE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
#> Applying a cutoff of  0.05 to the values...
```

Example 94 (r):
```r
# Take an input of a ligand-receptor pair
spatialFeaturePlot(cellchat, pairLR.use = "IGF1_IGF1R", point.size = 0.5, do.binary = FALSE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
#> Applying a cutoff of  0.05 to the values...
```

Example 95 (r):
```r
# Take an input of a ligand-receptor pair and show expression in binary
spatialFeaturePlot(cellchat, pairLR.use = "IGF1_IGF1R", point.size = 1, do.binary = TRUE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 96 (r):
```r
# Take an input of a ligand-receptor pair and show expression in binary
spatialFeaturePlot(cellchat, pairLR.use = "IGF1_IGF1R", point.size = 1, do.binary = TRUE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 97 (r):
```r
saveRDS(cellchat, file = "cellchat_visium_mouse_cortex.rds")
```

Example 98 (r):
```r
saveRDS(cellchat, file = "cellchat_visium_mouse_cortex.rds")
```

Example 99 (r):
```r
runCellChatApp(cellchat)
```

Example 100 (r):
```r
runCellChatApp(cellchat)
```

Example 101 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#>  [1] Seurat_5.0.1        SeuratObject_5.0.1  sp_2.1-0           
#>  [4] patchwork_1.1.3     CellChat_2.1.2      Biobase_2.60.0     
#>  [7] BiocGenerics_0.46.0 ggplot2_3.4.3       igraph_1.5.1       
#> [10] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] RcppAnnoy_0.0.21       splines_4.3.1          later_1.3.1           
#>   [4] tibble_3.2.1           polyclip_1.10-4        ggnetwork_0.5.12      
#>   [7] fastDummies_1.7.3      lifecycle_1.0.3        rstatix_0.7.2.999     
#>  [10] doParallel_1.0.17      globals_0.16.2         lattice_0.21-8        
#>  [13] MASS_7.3-60            backports_1.4.1        magrittr_2.0.3        
#>  [16] plotly_4.10.2          sass_0.4.7             rmarkdown_2.24        
#>  [19] jquerylib_0.1.4        yaml_2.3.7             httpuv_1.6.11         
#>  [22] NMF_0.26               sctransform_0.4.1      spam_2.9-1            
#>  [25] spatstat.sparse_3.0-2  reticulate_1.31        cowplot_1.1.1         
#>  [28] pbapply_1.7-2          RColorBrewer_1.1-3     abind_1.4-5           
#>  [31] Rtsne_0.16             purrr_1.0.2            presto_1.0.0          
#>  [34] circlize_0.4.16        IRanges_2.34.1         S4Vectors_0.38.1      
#>  [37] ggrepel_0.9.3          irlba_2.3.5.1          listenv_0.9.0         
#>  [40] spatstat.utils_3.0-3   goftest_1.2-3          RSpectra_0.16-1       
#>  [43] spatstat.random_3.1-5  fitdistrplus_1.1-11    parallelly_1.36.0     
#>  [46] svglite_2.1.1          leiden_0.4.3           codetools_0.2-19      
#>  [49] tidyselect_1.2.0       shape_1.4.6            farver_2.1.1          
#>  [52] matrixStats_1.0.0      stats4_4.3.1           spatstat.explore_3.2-1
#>  [55] jsonlite_1.8.7         GetoptLong_1.0.5       BiocNeighbors_1.18.0  
#>  [58] ellipsis_0.3.2         progressr_0.14.0       ggridges_0.5.4        
#>  [61] ggalluvial_0.12.5      survival_3.5-7         iterators_1.0.14      
#>  [64] systemfonts_1.0.4      foreach_1.5.2          tools_4.3.1           
#>  [67] sna_2.7-1              ica_1.0-3              Rcpp_1.0.11           
#>  [70] glue_1.6.2             gridExtra_2.3          xfun_0.40             
#>  [73] withr_2.5.0            BiocManager_1.30.22    fastmap_1.1.1         
#>  [76] fansi_1.0.4            digest_0.6.33          R6_2.5.1              
#>  [79] mime_0.12              colorspace_2.1-0       scattermore_1.2       
#>  [82] tensor_1.5             spatstat.data_3.0-1    utf8_1.2.3            
#>  [85] tidyr_1.3.0            generics_0.1.3         data.table_1.14.9     
#>  [88] FNN_1.1.3.2            httr_1.4.7             htmlwidgets_1.6.2     
#>  [91] uwot_0.1.16            pkgconfig_2.0.3        gtable_0.3.4          
#>  [94] registry_0.5-1         ComplexHeatmap_2.15.4  lmtest_0.9-40         
#>  [97] htmltools_0.5.6        carData_3.0-5          dotCall64_1.0-2       
#> [100] clue_0.3-64            scales_1.2.1           tidyverse_2.0.0       
#> [103] png_0.1-8              knitr_1.43             rstudioapi_0.15.0     
#> [106] reshape2_1.4.4         rjson_0.2.21           nlme_3.1-163          
#> [109] coda_0.19-4            statnet.common_4.9.0   cachem_1.0.8          
#> [112] zoo_1.8-12             GlobalOptions_0.1.2    stringr_1.5.0         
#> [115] KernSmooth_2.23-22     parallel_4.3.1         miniUI_0.1.1.1        
#> [118] pillar_1.9.0           grid_4.3.1             vctrs_0.6.3           
#> [121] RANN_2.6.1             promises_1.2.1         ggpubr_0.6.0          
#> [124] car_3.1-2              xtable_1.8-4           cluster_2.1.4         
#> [127] evaluate_0.21          magick_2.8.1           cli_3.6.1             
#> [130] compiler_4.3.1         rlang_1.1.1            crayon_1.5.2          
#> [133] rngtools_1.5.2         future.apply_1.11.0    ggsignif_0.6.4        
#> [136] labeling_0.4.3         plyr_1.8.8             stringi_1.7.12        
#> [139] deldir_1.0-9           viridisLite_0.4.2      network_1.18.1        
#> [142] gridBase_0.4-7         BiocParallel_1.34.2    munsell_0.5.0         
#> [145] lazyeval_0.2.2         spatstat.geom_3.2-4    Matrix_1.6-5          
#> [148] RcppHNSW_0.5.0         future_1.33.0          shiny_1.7.5           
#> [151] highr_0.10             ROCR_1.0-11            broom_1.0.5           
#> [154] bslib_0.5.1
```

Example 102 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#>  [1] Seurat_5.0.1        SeuratObject_5.0.1  sp_2.1-0           
#>  [4] patchwork_1.1.3     CellChat_2.1.2      Biobase_2.60.0     
#>  [7] BiocGenerics_0.46.0 ggplot2_3.4.3       igraph_1.5.1       
#> [10] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] RcppAnnoy_0.0.21       splines_4.3.1          later_1.3.1           
#>   [4] tibble_3.2.1           polyclip_1.10-4        ggnetwork_0.5.12      
#>   [7] fastDummies_1.7.3      lifecycle_1.0.3        rstatix_0.7.2.999     
#>  [10] doParallel_1.0.17      globals_0.16.2         lattice_0.21-8        
#>  [13] MASS_7.3-60            backports_1.4.1        magrittr_2.0.3        
#>  [16] plotly_4.10.2          sass_0.4.7             rmarkdown_2.24        
#>  [19] jquerylib_0.1.4        yaml_2.3.7             httpuv_1.6.11         
#>  [22] NMF_0.26               sctransform_0.4.1      spam_2.9-1            
#>  [25] spatstat.sparse_3.0-2  reticulate_1.31        cowplot_1.1.1         
#>  [28] pbapply_1.7-2          RColorBrewer_1.1-3     abind_1.4-5           
#>  [31] Rtsne_0.16             purrr_1.0.2            presto_1.0.0          
#>  [34] circlize_0.4.16        IRanges_2.34.1         S4Vectors_0.38.1      
#>  [37] ggrepel_0.9.3          irlba_2.3.5.1          listenv_0.9.0         
#>  [40] spatstat.utils_3.0-3   goftest_1.2-3          RSpectra_0.16-1       
#>  [43] spatstat.random_3.1-5  fitdistrplus_1.1-11    parallelly_1.36.0     
#>  [46] svglite_2.1.1          leiden_0.4.3           codetools_0.2-19      
#>  [49] tidyselect_1.2.0       shape_1.4.6            farver_2.1.1          
#>  [52] matrixStats_1.0.0      stats4_4.3.1           spatstat.explore_3.2-1
#>  [55] jsonlite_1.8.7         GetoptLong_1.0.5       BiocNeighbors_1.18.0  
#>  [58] ellipsis_0.3.2         progressr_0.14.0       ggridges_0.5.4        
#>  [61] ggalluvial_0.12.5      survival_3.5-7         iterators_1.0.14      
#>  [64] systemfonts_1.0.4      foreach_1.5.2          tools_4.3.1           
#>  [67] sna_2.7-1              ica_1.0-3              Rcpp_1.0.11           
#>  [70] glue_1.6.2             gridExtra_2.3          xfun_0.40             
#>  [73] withr_2.5.0            BiocManager_1.30.22    fastmap_1.1.1         
#>  [76] fansi_1.0.4            digest_0.6.33          R6_2.5.1              
#>  [79] mime_0.12              colorspace_2.1-0       scattermore_1.2       
#>  [82] tensor_1.5             spatstat.data_3.0-1    utf8_1.2.3            
#>  [85] tidyr_1.3.0            generics_0.1.3         data.table_1.14.9     
#>  [88] FNN_1.1.3.2            httr_1.4.7             htmlwidgets_1.6.2     
#>  [91] uwot_0.1.16            pkgconfig_2.0.3        gtable_0.3.4          
#>  [94] registry_0.5-1         ComplexHeatmap_2.15.4  lmtest_0.9-40         
#>  [97] htmltools_0.5.6        carData_3.0-5          dotCall64_1.0-2       
#> [100] clue_0.3-64            scales_1.2.1           tidyverse_2.0.0       
#> [103] png_0.1-8              knitr_1.43             rstudioapi_0.15.0     
#> [106] reshape2_1.4.4         rjson_0.2.21           nlme_3.1-163          
#> [109] coda_0.19-4            statnet.common_4.9.0   cachem_1.0.8          
#> [112] zoo_1.8-12             GlobalOptions_0.1.2    stringr_1.5.0         
#> [115] KernSmooth_2.23-22     parallel_4.3.1         miniUI_0.1.1.1        
#> [118] pillar_1.9.0           grid_4.3.1             vctrs_0.6.3           
#> [121] RANN_2.6.1             promises_1.2.1         ggpubr_0.6.0          
#> [124] car_3.1-2              xtable_1.8-4           cluster_2.1.4         
#> [127] evaluate_0.21          magick_2.8.1           cli_3.6.1             
#> [130] compiler_4.3.1         rlang_1.1.1            crayon_1.5.2          
#> [133] rngtools_1.5.2         future.apply_1.11.0    ggsignif_0.6.4        
#> [136] labeling_0.4.3         plyr_1.8.8             stringi_1.7.12        
#> [139] deldir_1.0-9           viridisLite_0.4.2      network_1.18.1        
#> [142] gridBase_0.4-7         BiocParallel_1.34.2    munsell_0.5.0         
#> [145] lazyeval_0.2.2         spatstat.geom_3.2-4    Matrix_1.6-5          
#> [148] RcppHNSW_0.5.0         future_1.33.0          shiny_1.7.5           
#> [151] highr_0.10             ROCR_1.0-11            broom_1.0.5           
#> [154] bslib_0.5.1
```

---

## CellChat inference and analysis of spatially multimodal cell-cell communication from spatially multiomics data

**URL:** http://127.0.0.1:9160/notebooks_html/CellChat_analysis_of_spatial_multiomics_data.html

**Contents:**
- CellChat inference and analysis of spatially multimodal cell-cell communication from spatially multiomics data
    - Suoqin Jin & Chenfeng Mo
- Load the required libraries
- Part I: Data input & processing and initialization of CellChat object
- Load data
- Create a CellChat object
- Set the ligand-receptor interaction database
- Preprocessing the expression data for cell-cell communication analysis
- Part II: Inference of cell-cell communication network
- Compute the communication probability and infer cellular communication network
- Extract the inferred cellular communication network as a data frame
- Infer the cell-cell communication at a signaling pathway level
- Calculate the aggregated cell-cell communication network
- Part III: Visualization of cell-cell communication network
- Part V: Save the CellChat object
- Part VI: Explore the cell-cell communication through the Interactive CellChat Explorer
- Part VII: Application to different technologies of spatially-resolved transcriptomics

This vignette outlines the steps of inference, analysis and visualization of cell-cell communication network for spatial multiomics data using CellChat. We showcase CellChat’s application by applying it to a mouse spleen dataset that is generated by a high-throughput spatial transcriptomics and proteomics co-profiling technology (SPOTS).

CellChat requires gene expression, protein abundance and spatial location data of spots/cells as the user input and models the probability of cell-cell communication by integrating gene expression, protein abundance with spatial distance as well as prior knowledge of the interactions between signaling ligands, receptors and their cofactors.

Upon infering the intercellular communication network, CellChat’s various functionality can be used for further data exploration, analysis, and visualization.

When inferring spatially-proximal cell-cell communication from spatially multiomics data, user also should provide spatial coordinates/locations of spot/cell centroids. In addition, to filter out cell-cell communication beyond the maximum diffusion range of molecules (e.g., ~250μm), CellChat needs to compute the cell centroid-to-centroid distance in the unit of micrometers. Therefore, for spatial technologies that only provide spatial coordinates in pixels, CellChat converts spatial coordinates from pixels to micrometers by requiring users to input the conversion factor.

CellChat requires four user inputs:

data.input (Gene expression and protein abundance of spots/cells): genes/proteins should be in rows with rownames and cells in columns with colnames. Normalized data (e.g., library-size normalization and then log-transformed with a pseudocount of 1) is required as input for CellChat analysis.

meta (User assigned cell labels and samples labels): a data frame (rows are cells with rownames) consisting of cell information, which will be used for defining cell groups. A column named samples should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.

coordinates (Spatial coordinates of spots/cells): a data frame in which each row gives the spatial coordinates/locations of each cell/spot centroid.

spatial.factors (Spatial factors of spatial distance): a data frame containing two distance factors ratio and tol, which is dependent on spatial transcriptomics technologies (and specific datasets). (i) ratio: the conversion factor when converting spatial coordinates from Pixels or other units to Micrometers (i.e.,Microns). For example, setting ratio = 0.18 indicates that 1 pixel equals 0.18um in the coordinates. (ii) tol: the tolerance factor to increase the robustness when comparing the center-to-center distance against the interaction.range. This can be the half value of cell/spot size in the unit of um. Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed explanations and setting of different technologies of spatial transcriptomics data.

When inferring contact-dependent or juxtacrine signaling by setting contact.dependent = TRUE in computeCommunProb, and using L-R pairs from Cell-Cell Contact signaling classified in CellChatDB$interaction$annotation, CellChat requires another one user input:

Instead of providing contact.range, users may alternatively provide a value of contact.knn.k, in order to restrict the contact-dependent signaling within the k-nearest neighbors (knn).

USERS can create a new CellChat object from a data matrix or Seurat. If input is a Seurat object, the meta data in the object will be used by default and USER must provide group.by to define the cell groups. e.g, group.by = “ident” for the default cell identities in Seurat object.

NB: If USERS load previously calculated CellChat object (version < 2.1.0), please update the object via updateCellChat

Before users can employ CellChat to infer cell-cell communication, they need to set the ligand-receptor interaction database and identify over-expressed ligands or receptors.

Our database CellChatDB is a manually curated database of literature-supported ligand-receptor interactions in both human and mouse. CellChatDB v2 contains ~3,300 validated molecular interactions, including ~40% of secrete autocrine/paracrine signaling interactions, ~17% of extracellular matrix (ECM)-receptor interactions, ~13% of cell-cell contact interactions and ~30% non-protein signaling. Compared to CellChatDB v1, CellChatDB v2 adds more than 1000 protein and non-protein interactions such as metabolic and synaptic signaling. It should be noted that for molecules that are not directly related to genes measured in scRNA-seq, CellChat v2 estimates the expression of ligands and receptors using those molecules’ key mediators or enzymes for potential communication mediated by non-proteins.

CellChatDB v2 also adds additional functional annotations of ligand-receptor pairs, such as UniProtKB keywords (including biological process, molecular function, functional class, disease, etc), subcellular location and relevance to neurotransmitter.

Users can update CellChatDB by adding their own curated ligand-receptor pairs. Please check the tutorial on updating the ligand-receptor interaction database CellChatDB.

When analyzing human samples, use the database CellChatDB.human; when analyzing mouse samples, use the database CellChatDB.mouse. CellChatDB categorizes ligand-receptor pairs into different types, including “Secreted Signaling”, “ECM-Receptor”, “Cell-Cell Contact” and “Non-protein Signaling”. By default, the “Non-protein Signaling” are not used.

To infer the cell state-specific communications, CellChat identifies over-expressed ligands or receptors in one cell group and then identifies over-expressed ligand-receptor interactions if either ligand or receptor are over-expressed.

We also provide a function to project gene expression data onto protein-protein interaction (PPI) network. Specifically, a diffusion process is used to smooth genes’ expression values based on their neighbors’ defined in a high-confidence experimentally validated protein-protein network. This function is useful when analyzing single-cell data with shallow sequencing depth because the projection reduces the dropout effects of signaling genes, in particular for possible zero expression of subunits of ligands/receptors. One might be concerned about the possible artifact introduced by this diffusion process, however, it will only introduce very weak communications. By default CellChat uses the raw data (i.e., object@data.signaling) instead of the projected data. To use the projected data, users should run the function projectData before running computeCommunProb, and then set raw.use = FALSE when running computeCommunProb.

CellChat infers the biologically significant cell-cell communication by assigning each interaction with a probability value and peforming a permutation test. CellChat models the probability of cell-cell communication by integrating gene expression with prior known knowledge of the interactions between signaling ligands, receptors and their cofactors using the law of mass action.

CAUTION: The number of inferred ligand-receptor pairs clearly depends on the method for calculating the average gene expression per cell group. By default, CellChat uses a statistically robust mean method called ‘trimean’, which produces fewer interactions than other methods. However, we find that CellChat performs well at predicting stronger interactions, which is very helpful for narrowing down on interactions for further experimental validations. In computeCommunProb, we provide an option for using other methods, such as 5% and 10% truncated mean, to calculating the average gene expression. Of note, ‘trimean’ approximates 25% truncated mean, implying that the average gene expression is zero if the percent of expressed cells in one group is less than 25%. To use 10% truncated mean, USER can set type = "truncatedMean" and trim = 0.1. To determine a proper value of trim, CellChat provides a function computeAveExpr, which can help to check the average expression of signaling genes of interest, e.g, computeAveExpr(cellchat, features = c("CXCL12","CXCR4"), type = "truncatedMean", trim = 0.1). Therefore, if well-known signaling pathways in the studied biological process are not predicted, users can try truncatedMean with lower values of trim to change the method for calculating the average gene expression per cell group.

To quickly examine the inference results, USER can set nboot = 20 in computeCommunProb. Then “pvalue < 0.05” means none of the permutation results are larger than the observed communication probability.

If well-known signaling pathways in the studied biological process are not predicted, USER can try truncatedMean with lower values of trim to change the method for calculating the average gene expression per cell group.

USERS may need to adjust the parameter scale.distance when working on data from other spatial transcriptomics technologies. Please check the documentation in detail via ?computeCommunProb.

When inferring contact-dependent or juxtacrine signaling, users should provide a value of contact.range and set contact.dependent = TRUE. Briefly, users can set contact.range = 10, which is a typical human cell size. However, for low-resolution spatial data such as 10X visium, it should be the cell center-to-center distance (i.e., contact.range = 100 for 10X visium data). Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed explanations. In this example, we did not use the L-R pairs from Cell-Cell Contact signaling, therefore we can set contact.dependent = FALSE and contact.range = NULL. But as an illustration, we use the following settings that lead to the same results.

Users can filter out the cell-cell communication if there are only few cells in certain cell groups. By default, the minimum number of cells required in each cell group for cell-cell communication is 10.

We provide a function subsetCommunication to easily access the inferred cell-cell communications of interest. For example,

df.net <- subsetCommunication(cellchat) returns a data frame consisting of all the inferred cell-cell communications at the level of ligands/receptors. Set slot.name = "netP" to access the the inferred communications at the level of signaling pathways

df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5)) gives the inferred cell-cell communications sending from cell groups 1 and 2 to cell groups 4 and 5.

df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb")) gives the inferred cell-cell communications mediated by signaling WNT and TGFb.

CellChat computes the communication probability on signaling pathway level by summarizing the communication probabilities of all ligands-receptors interactions associated with each signaling pathway.

NB: The inferred intercellular communication network of each ligand-receptor pair and each signaling pathway is stored in the slot ‘net’ and ‘netP’, respectively.

We can calculate the aggregated cell-cell communication network by counting the number of links or summarizing the communication probability. USER can also calculate the aggregated network among a subset of cell groups by setting sources.use and targets.use.

Upon infering the cell-cell communication network, CellChat provides various functionality for further data exploration, analysis, and visualization. Here we only showcase the circle plot and the new spatial plot.

Visualization of cell-cell communication at different levels: One can visualize the inferred communication network of signaling pathways using netVisual_aggregate, and visualize the inferred communication networks of individual L-R pairs associated with that signaling pathway using netVisual_individual.

Here we take input of one signaling pathway as an example. All the signaling pathways showing significant communications can be accessed by cellchat@netP$pathways.

Compute and visualize the network centrality scores:

Visualize gene expression distribution on tissue

NB: Upon infering the intercellular communication network from spatial transcriptomics data, CellChat’s various functionality can be used for further data exploration, analysis, and visualization. Please check other functionalities in the basic tutorial of CellChat

Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed setting of different technologies of spatial transcriptomics data.

**Examples:**

Example 1 (r):
```r
ptm = Sys.time()

library(CellChat)
library(patchwork)
options(stringsAsFactors = FALSE)
```

Example 2 (r):
```r
ptm = Sys.time()

library(CellChat)
library(patchwork)
options(stringsAsFactors = FALSE)
```

Example 3 (unknown):
```unknown
coordinates
```

Example 4 (unknown):
```unknown
spatial.factors
```

Example 5 (unknown):
```unknown
ratio = 0.18
```

Example 6 (unknown):
```unknown
interaction.range
```

Example 7 (unknown):
```unknown
contact.dependent = TRUE
```

Example 8 (unknown):
```unknown
computeCommunProb
```

Example 9 (unknown):
```unknown
Cell-Cell Contact
```

Example 10 (unknown):
```unknown
CellChatDB$interaction$annotation
```

Example 11 (unknown):
```unknown
contact.range
```

Example 12 (unknown):
```unknown
contact.range
```

Example 13 (unknown):
```unknown
contact.range = 10
```

Example 14 (unknown):
```unknown
contact.range = 100
```

Example 15 (unknown):
```unknown
computeCellDistance
```

Example 16 (unknown):
```unknown
contact.range
```

Example 17 (unknown):
```unknown
contact.knn.k
```

Example 18 (r):
```r
# Here we load a Seurat object of 10X Visium mouse cortex data and its associated cell meta data
load("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/data_mouse_spleen_RNA_ADT.RData")

# Prepare input data for CelChat analysis
data.list <- list(RNA = data.input.rna, ADT = data.input.adt)
res.multi <- preProcMultiomics(data.list, db = CellChatDB.mouse)
data.input <- res.multi$data.input

# define the meta data: 
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta = data.frame(labels = meta$annotations, samples = "sample1", row.names = colnames(data.input)) # manually create a dataframe consisting of the cell labels
meta$samples <- factor(meta$samples)
unique(meta$labels) # check the cell labels
#> [1] Mac-1   B-cells Mac-2   T-cells
#> Levels: Mac-1 Mac-2 B-cells T-cells
unique(meta$samples) # check the sample labels
#> [1] sample1
#> Levels: sample1

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs <- read.csv("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-mouse_spleen/tissue_positions_list.csv", header = F, row.names = 1)
spatial.locs = spatial.locs[rownames(meta), c(4,5)]
# Spatial factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-mouse_spleen", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
#> [1] 98.89004
```

Example 19 (r):
```r
# Here we load a Seurat object of 10X Visium mouse cortex data and its associated cell meta data
load("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/data_mouse_spleen_RNA_ADT.RData")

# Prepare input data for CelChat analysis
data.list <- list(RNA = data.input.rna, ADT = data.input.adt)
res.multi <- preProcMultiomics(data.list, db = CellChatDB.mouse)
data.input <- res.multi$data.input

# define the meta data: 
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta = data.frame(labels = meta$annotations, samples = "sample1", row.names = colnames(data.input)) # manually create a dataframe consisting of the cell labels
meta$samples <- factor(meta$samples)
unique(meta$labels) # check the cell labels
#> [1] Mac-1   B-cells Mac-2   T-cells
#> Levels: Mac-1 Mac-2 B-cells T-cells
unique(meta$samples) # check the sample labels
#> [1] sample1
#> Levels: sample1

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs <- read.csv("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-mouse_spleen/tissue_positions_list.csv", header = F, row.names = 1)
spatial.locs = spatial.locs[rownames(meta), c(4,5)]
# Spatial factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-mouse_spleen", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
#> [1] 98.89004
```

Example 20 (unknown):
```unknown
updateCellChat
```

Example 21 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  Mac-1, Mac-2, B-cells, T-cells
cellchat
#> An object of class CellChat created from a single dataset 
#>  3044 genes.
#>  2568 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                    x_cent y_cent
#> AAACACCAATAACTGC-1   2033    928
#> AAACAGAGCGACTCCT-1    727   2180
#> AAACAGCTTTCAGAAG-1   1568    761
#> AAACAGGGTCTATATT-1   1684    828
#> AAACCGGGTAGGTACC-1   1539   1078
#> AAACCGTTCGTCCAGG-1   1830   1312
```

Example 22 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  Mac-1, Mac-2, B-cells, T-cells
cellchat
#> An object of class CellChat created from a single dataset 
#>  3044 genes.
#>  2568 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                    x_cent y_cent
#> AAACACCAATAACTGC-1   2033    928
#> AAACAGAGCGACTCCT-1    727   2180
#> AAACAGCTTTCAGAAG-1   1568    761
#> AAACAGGGTCTATATT-1   1684    828
#> AAACCGGGTAGGTACC-1   1539   1078
#> AAACCGTTCGTCCAGG-1   1830   1312
```

Example 23 (unknown):
```unknown
CellChatDB.human
```

Example 24 (unknown):
```unknown
CellChatDB.mouse
```

Example 25 (r):
```r
CellChatDB.use <- res.multi$db.use
# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 26 (r):
```r
CellChatDB.use <- res.multi$db.use
# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 27 (unknown):
```unknown
object@data.signaling
```

Example 28 (unknown):
```unknown
projectData
```

Example 29 (unknown):
```unknown
computeCommunProb
```

Example 30 (unknown):
```unknown
raw.use = FALSE
```

Example 31 (unknown):
```unknown
computeCommunProb
```

Example 32 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat, variable.both = F)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 43
 
# project gene expression data onto PPI (Optional: when running it, USER should set `raw.use = FALSE` in the function `computeCommunProb()` in order to use the projected data)
# cellchat <- projectData(cellchat, PPI.mouse)
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 16.54874
```

Example 33 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat, variable.both = F)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 43
 
# project gene expression data onto PPI (Optional: when running it, USER should set `raw.use = FALSE` in the function `computeCommunProb()` in order to use the projected data)
# cellchat <- projectData(cellchat, PPI.mouse)
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 16.54874
```

Example 34 (unknown):
```unknown
computeCommunProb
```

Example 35 (unknown):
```unknown
type = "truncatedMean"
```

Example 36 (unknown):
```unknown
computeAveExpr
```

Example 37 (unknown):
```unknown
computeAveExpr(cellchat, features = c("CXCL12","CXCR4"), type =  "truncatedMean", trim = 0.1)
```

Example 38 (unknown):
```unknown
truncatedMean
```

Example 39 (unknown):
```unknown
computeCommunProb
```

Example 40 (unknown):
```unknown
truncatedMean
```

Example 41 (unknown):
```unknown
scale.distance
```

Example 42 (unknown):
```unknown
?computeCommunProb
```

Example 43 (unknown):
```unknown
contact.range
```

Example 44 (unknown):
```unknown
contact.dependent = TRUE
```

Example 45 (unknown):
```unknown
contact.range = 10
```

Example 46 (unknown):
```unknown
contact.range = 100
```

Example 47 (unknown):
```unknown
Cell-Cell Contact
```

Example 48 (unknown):
```unknown
contact.dependent = FALSE
```

Example 49 (unknown):
```unknown
contact.range = NULL
```

Example 50 (r):
```r
ptm = Sys.time()

cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1,
                              distance.use = TRUE, interaction.range = 250, scale.distance = 0.01,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data using distances as constraints of the computed communication probability <<< [2025-04-16 16:54:38.343122]"
#> The input L-R pairs have both secreted signaling and contact-dependent signaling. Run CellChat in a contact-dependent manner for `Cell-Cell Contact` signaling, and in a diffusion manner based on the `interaction.range` for other L-R pairs. 
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2025-04-16 16:54:44.828905]"
```

Example 51 (r):
```r
ptm = Sys.time()

cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1,
                              distance.use = TRUE, interaction.range = 250, scale.distance = 0.01,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data using distances as constraints of the computed communication probability <<< [2025-04-16 16:54:38.343122]"
#> The input L-R pairs have both secreted signaling and contact-dependent signaling. Run CellChat in a contact-dependent manner for `Cell-Cell Contact` signaling, and in a diffusion manner based on the `interaction.range` for other L-R pairs. 
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2025-04-16 16:54:44.828905]"
```

Example 52 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
```

Example 53 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
```

Example 54 (unknown):
```unknown
subsetCommunication
```

Example 55 (unknown):
```unknown
df.net <- subsetCommunication(cellchat)
```

Example 56 (unknown):
```unknown
slot.name = "netP"
```

Example 57 (unknown):
```unknown
df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5))
```

Example 58 (unknown):
```unknown
df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb"))
```

Example 59 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 60 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 61 (unknown):
```unknown
sources.use
```

Example 62 (unknown):
```unknown
targets.use
```

Example 63 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 7.520704
```

Example 64 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 7.520704
```

Example 65 (unknown):
```unknown
circle plot
```

Example 66 (unknown):
```unknown
spatial plot
```

Example 67 (unknown):
```unknown
netVisual_aggregate
```

Example 68 (unknown):
```unknown
netVisual_individual
```

Example 69 (unknown):
```unknown
cellchat@netP$pathways
```

Example 70 (r):
```r
pathways.show <- c("IL16") 
# Chord diagram
par(mfrow=c(1,1), xpd = TRUE) # `xpd = TRUE` should be added to show the title
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "chord", scale = T)
```

Example 71 (r):
```r
pathways.show <- c("IL16") 
# Chord diagram
par(mfrow=c(1,1), xpd = TRUE) # `xpd = TRUE` should be added to show the title
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "chord", scale = T)
```

Example 72 (r):
```r
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 7.658171
```

Example 73 (r):
```r
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 7.658171
```

Example 74 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-1') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-2') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-3') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-4') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 4, height = 2.5, font.size = 10)
```

Example 75 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-1') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-2') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-3') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-4') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 4, height = 2.5, font.size = 10)
```

Example 76 (r):
```r
# Take an input of a few genes
gg1 <- spatialFeaturePlot(cellchat, features = c("Il16"), point.size = 0.8, color.heatmap = "Reds", direction = 1, show.legend = F)
gg2 <- spatialFeaturePlot(cellchat, features = c("CD4"), point.size = 0.8, color.heatmap = "Blues", direction = 1, show.legend = F)
patchwork::wrap_plots(gg1, gg2, ncol =2)
```

Example 77 (r):
```r
# Take an input of a few genes
gg1 <- spatialFeaturePlot(cellchat, features = c("Il16"), point.size = 0.8, color.heatmap = "Reds", direction = 1, show.legend = F)
gg2 <- spatialFeaturePlot(cellchat, features = c("CD4"), point.size = 0.8, color.heatmap = "Blues", direction = 1, show.legend = F)
patchwork::wrap_plots(gg1, gg2, ncol =2)
```

Example 78 (r):
```r
# Take an input of a ligand-receptor pair
# spatialFeaturePlot(cellchat, pairLR.use = "IL16_CD4", point.size = 0.5, do.binary = FALSE, cutoff = NULL, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 79 (r):
```r
# Take an input of a ligand-receptor pair
# spatialFeaturePlot(cellchat, pairLR.use = "IL16_CD4", point.size = 0.5, do.binary = FALSE, cutoff = NULL, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 80 (r):
```r
saveRDS(cellchat, file = "cellchat_SPOTS_mouse_spleen.rds")
```

Example 81 (r):
```r
saveRDS(cellchat, file = "cellchat_SPOTS_mouse_spleen.rds")
```

Example 82 (r):
```r
runCellChatApp(cellchat)
```

Example 83 (r):
```r
runCellChatApp(cellchat)
```

Example 84 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#> [1] patchwork_1.3.0     CellChat_2.2.0      Biobase_2.60.0     
#> [4] BiocGenerics_0.46.0 ggplot2_3.5.1       igraph_1.3.5       
#> [7] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] pbapply_1.7-2         rlang_1.1.1           magrittr_2.0.3       
#>   [4] clue_0.3-64           GetoptLong_1.0.5      gridBase_0.4-7       
#>   [7] matrixStats_1.0.0     compiler_4.3.1        systemfonts_1.0.4    
#>  [10] png_0.1-8             vctrs_0.6.3           reshape2_1.4.4       
#>  [13] ggalluvial_0.12.5     stringr_1.5.0         pkgconfig_2.0.3      
#>  [16] shape_1.4.6           crayon_1.5.2          fastmap_1.1.1        
#>  [19] magick_2.8.1          backports_1.4.1       ellipsis_0.3.2       
#>  [22] labeling_0.4.3        utf8_1.2.3            promises_1.2.1       
#>  [25] rmarkdown_2.24        network_1.18.1        purrr_1.0.2          
#>  [28] xfun_0.40             cachem_1.0.8          jsonlite_1.8.7       
#>  [31] highr_0.10            later_1.3.1           BiocParallel_1.34.2  
#>  [34] irlba_2.3.5.1         broom_1.0.5           parallel_4.3.1       
#>  [37] cluster_2.1.4         R6_2.5.1              bslib_0.5.1          
#>  [40] stringi_1.7.12        RColorBrewer_1.1-3    reticulate_1.31      
#>  [43] parallelly_1.36.0     car_3.1-2             jquerylib_0.1.4      
#>  [46] Rcpp_1.0.11.6         iterators_1.0.14      knitr_1.43           
#>  [49] future.apply_1.11.0   IRanges_2.34.1        FNN_1.1.3.2          
#>  [52] httpuv_1.6.11         Matrix_1.6-5          tidyselect_1.2.0     
#>  [55] abind_1.4-5           rstudioapi_0.15.0     yaml_2.3.7           
#>  [58] doParallel_1.0.17     codetools_0.2-19      listenv_0.9.0        
#>  [61] lattice_0.21-8        tibble_3.2.1          plyr_1.8.8           
#>  [64] shiny_1.7.5           withr_2.5.0           coda_0.19-4          
#>  [67] evaluate_0.21         future_1.33.0         circlize_0.4.16      
#>  [70] pillar_1.9.0          BiocManager_1.30.22   ggpubr_0.6.0         
#>  [73] carData_3.0-5         rngtools_1.5.2        foreach_1.5.2        
#>  [76] stats4_4.3.1          generics_0.1.3        S4Vectors_0.38.1     
#>  [79] munsell_0.5.0         scales_1.3.0          NMF_0.26             
#>  [82] ggnetwork_0.5.12      globals_0.16.2        xtable_1.8-4         
#>  [85] glue_1.6.2            tools_4.3.1           data.table_1.14.9    
#>  [88] BiocNeighbors_1.18.0  RSpectra_0.16-1       ggsignif_0.6.4       
#>  [91] registry_0.5-1        Cairo_1.6-2           cowplot_1.1.1        
#>  [94] grid_4.3.1            tidyr_1.3.0           colorspace_2.1-0     
#>  [97] presto_1.0.0          cli_3.6.1             fansi_1.0.4          
#> [100] svglite_2.1.1         ComplexHeatmap_2.15.4 gtable_0.3.4         
#> [103] rstatix_0.7.2.999     sass_0.4.7            digest_0.6.33        
#> [106] ggrepel_0.9.3         sna_2.7-1             farver_2.1.1         
#> [109] rjson_0.2.21          htmltools_0.5.6       lifecycle_1.0.3      
#> [112] statnet.common_4.9.0  GlobalOptions_0.1.2   mime_0.12
```

Example 85 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#> [1] patchwork_1.3.0     CellChat_2.2.0      Biobase_2.60.0     
#> [4] BiocGenerics_0.46.0 ggplot2_3.5.1       igraph_1.3.5       
#> [7] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] pbapply_1.7-2         rlang_1.1.1           magrittr_2.0.3       
#>   [4] clue_0.3-64           GetoptLong_1.0.5      gridBase_0.4-7       
#>   [7] matrixStats_1.0.0     compiler_4.3.1        systemfonts_1.0.4    
#>  [10] png_0.1-8             vctrs_0.6.3           reshape2_1.4.4       
#>  [13] ggalluvial_0.12.5     stringr_1.5.0         pkgconfig_2.0.3      
#>  [16] shape_1.4.6           crayon_1.5.2          fastmap_1.1.1        
#>  [19] magick_2.8.1          backports_1.4.1       ellipsis_0.3.2       
#>  [22] labeling_0.4.3        utf8_1.2.3            promises_1.2.1       
#>  [25] rmarkdown_2.24        network_1.18.1        purrr_1.0.2          
#>  [28] xfun_0.40             cachem_1.0.8          jsonlite_1.8.7       
#>  [31] highr_0.10            later_1.3.1           BiocParallel_1.34.2  
#>  [34] irlba_2.3.5.1         broom_1.0.5           parallel_4.3.1       
#>  [37] cluster_2.1.4         R6_2.5.1              bslib_0.5.1          
#>  [40] stringi_1.7.12        RColorBrewer_1.1-3    reticulate_1.31      
#>  [43] parallelly_1.36.0     car_3.1-2             jquerylib_0.1.4      
#>  [46] Rcpp_1.0.11.6         iterators_1.0.14      knitr_1.43           
#>  [49] future.apply_1.11.0   IRanges_2.34.1        FNN_1.1.3.2          
#>  [52] httpuv_1.6.11         Matrix_1.6-5          tidyselect_1.2.0     
#>  [55] abind_1.4-5           rstudioapi_0.15.0     yaml_2.3.7           
#>  [58] doParallel_1.0.17     codetools_0.2-19      listenv_0.9.0        
#>  [61] lattice_0.21-8        tibble_3.2.1          plyr_1.8.8           
#>  [64] shiny_1.7.5           withr_2.5.0           coda_0.19-4          
#>  [67] evaluate_0.21         future_1.33.0         circlize_0.4.16      
#>  [70] pillar_1.9.0          BiocManager_1.30.22   ggpubr_0.6.0         
#>  [73] carData_3.0-5         rngtools_1.5.2        foreach_1.5.2        
#>  [76] stats4_4.3.1          generics_0.1.3        S4Vectors_0.38.1     
#>  [79] munsell_0.5.0         scales_1.3.0          NMF_0.26             
#>  [82] ggnetwork_0.5.12      globals_0.16.2        xtable_1.8-4         
#>  [85] glue_1.6.2            tools_4.3.1           data.table_1.14.9    
#>  [88] BiocNeighbors_1.18.0  RSpectra_0.16-1       ggsignif_0.6.4       
#>  [91] registry_0.5-1        Cairo_1.6-2           cowplot_1.1.1        
#>  [94] grid_4.3.1            tidyr_1.3.0           colorspace_2.1-0     
#>  [97] presto_1.0.0          cli_3.6.1             fansi_1.0.4          
#> [100] svglite_2.1.1         ComplexHeatmap_2.15.4 gtable_0.3.4         
#> [103] rstatix_0.7.2.999     sass_0.4.7            digest_0.6.33        
#> [106] ggrepel_0.9.3         sna_2.7-1             farver_2.1.1         
#> [109] rjson_0.2.21          htmltools_0.5.6       lifecycle_1.0.3      
#> [112] statnet.common_4.9.0  GlobalOptions_0.1.2   mime_0.12
```

---

## CellChat inference and analysis of spatially multimodal cell-cell communication from spatially multiomics data

**URL:** http://127.0.0.1:9160/tutorial/CellChat_analysis_of_spatial_multiomics_data.html

**Contents:**
- CellChat inference and analysis of spatially multimodal cell-cell communication from spatially multiomics data
    - Suoqin Jin & Chenfeng Mo
- Load the required libraries
- Part I: Data input & processing and initialization of CellChat object
- Load data
- Create a CellChat object
- Set the ligand-receptor interaction database
- Preprocessing the expression data for cell-cell communication analysis
- Part II: Inference of cell-cell communication network
- Compute the communication probability and infer cellular communication network
- Extract the inferred cellular communication network as a data frame
- Infer the cell-cell communication at a signaling pathway level
- Calculate the aggregated cell-cell communication network
- Part III: Visualization of cell-cell communication network
- Part V: Save the CellChat object
- Part VI: Explore the cell-cell communication through the Interactive CellChat Explorer
- Part VII: Application to different technologies of spatially-resolved transcriptomics

This vignette outlines the steps of inference, analysis and visualization of cell-cell communication network for spatial multiomics data using CellChat. We showcase CellChat’s application by applying it to a mouse spleen dataset that is generated by a high-throughput spatial transcriptomics and proteomics co-profiling technology (SPOTS).

CellChat requires gene expression, protein abundance and spatial location data of spots/cells as the user input and models the probability of cell-cell communication by integrating gene expression, protein abundance with spatial distance as well as prior knowledge of the interactions between signaling ligands, receptors and their cofactors.

Upon infering the intercellular communication network, CellChat’s various functionality can be used for further data exploration, analysis, and visualization.

When inferring spatially-proximal cell-cell communication from spatially multiomics data, user also should provide spatial coordinates/locations of spot/cell centroids. In addition, to filter out cell-cell communication beyond the maximum diffusion range of molecules (e.g., ~250μm), CellChat needs to compute the cell centroid-to-centroid distance in the unit of micrometers. Therefore, for spatial technologies that only provide spatial coordinates in pixels, CellChat converts spatial coordinates from pixels to micrometers by requiring users to input the conversion factor.

CellChat requires four user inputs:

data.input (Gene expression and protein abundance of spots/cells): genes/proteins should be in rows with rownames and cells in columns with colnames. Normalized data (e.g., library-size normalization and then log-transformed with a pseudocount of 1) is required as input for CellChat analysis.

meta (User assigned cell labels and samples labels): a data frame (rows are cells with rownames) consisting of cell information, which will be used for defining cell groups. A column named samples should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.

coordinates (Spatial coordinates of spots/cells): a data frame in which each row gives the spatial coordinates/locations of each cell/spot centroid.

spatial.factors (Spatial factors of spatial distance): a data frame containing two distance factors ratio and tol, which is dependent on spatial transcriptomics technologies (and specific datasets). (i) ratio: the conversion factor when converting spatial coordinates from Pixels or other units to Micrometers (i.e.,Microns). For example, setting ratio = 0.18 indicates that 1 pixel equals 0.18um in the coordinates. (ii) tol: the tolerance factor to increase the robustness when comparing the center-to-center distance against the interaction.range. This can be the half value of cell/spot size in the unit of um. Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed explanations and setting of different technologies of spatial transcriptomics data.

When inferring contact-dependent or juxtacrine signaling by setting contact.dependent = TRUE in computeCommunProb, and using L-R pairs from Cell-Cell Contact signaling classified in CellChatDB$interaction$annotation, CellChat requires another one user input:

Instead of providing contact.range, users may alternatively provide a value of contact.knn.k, in order to restrict the contact-dependent signaling within the k-nearest neighbors (knn).

USERS can create a new CellChat object from a data matrix or Seurat. If input is a Seurat object, the meta data in the object will be used by default and USER must provide group.by to define the cell groups. e.g, group.by = “ident” for the default cell identities in Seurat object.

NB: If USERS load previously calculated CellChat object (version < 2.1.0), please update the object via updateCellChat

Before users can employ CellChat to infer cell-cell communication, they need to set the ligand-receptor interaction database and identify over-expressed ligands or receptors.

Our database CellChatDB is a manually curated database of literature-supported ligand-receptor interactions in both human and mouse. CellChatDB v2 contains ~3,300 validated molecular interactions, including ~40% of secrete autocrine/paracrine signaling interactions, ~17% of extracellular matrix (ECM)-receptor interactions, ~13% of cell-cell contact interactions and ~30% non-protein signaling. Compared to CellChatDB v1, CellChatDB v2 adds more than 1000 protein and non-protein interactions such as metabolic and synaptic signaling. It should be noted that for molecules that are not directly related to genes measured in scRNA-seq, CellChat v2 estimates the expression of ligands and receptors using those molecules’ key mediators or enzymes for potential communication mediated by non-proteins.

CellChatDB v2 also adds additional functional annotations of ligand-receptor pairs, such as UniProtKB keywords (including biological process, molecular function, functional class, disease, etc), subcellular location and relevance to neurotransmitter.

Users can update CellChatDB by adding their own curated ligand-receptor pairs. Please check the tutorial on updating the ligand-receptor interaction database CellChatDB.

When analyzing human samples, use the database CellChatDB.human; when analyzing mouse samples, use the database CellChatDB.mouse. CellChatDB categorizes ligand-receptor pairs into different types, including “Secreted Signaling”, “ECM-Receptor”, “Cell-Cell Contact” and “Non-protein Signaling”. By default, the “Non-protein Signaling” are not used.

To infer the cell state-specific communications, CellChat identifies over-expressed ligands or receptors in one cell group and then identifies over-expressed ligand-receptor interactions if either ligand or receptor are over-expressed.

We also provide a function to project gene expression data onto protein-protein interaction (PPI) network. Specifically, a diffusion process is used to smooth genes’ expression values based on their neighbors’ defined in a high-confidence experimentally validated protein-protein network. This function is useful when analyzing single-cell data with shallow sequencing depth because the projection reduces the dropout effects of signaling genes, in particular for possible zero expression of subunits of ligands/receptors. One might be concerned about the possible artifact introduced by this diffusion process, however, it will only introduce very weak communications. By default CellChat uses the raw data (i.e., object@data.signaling) instead of the projected data. To use the projected data, users should run the function projectData before running computeCommunProb, and then set raw.use = FALSE when running computeCommunProb.

CellChat infers the biologically significant cell-cell communication by assigning each interaction with a probability value and peforming a permutation test. CellChat models the probability of cell-cell communication by integrating gene expression with prior known knowledge of the interactions between signaling ligands, receptors and their cofactors using the law of mass action.

CAUTION: The number of inferred ligand-receptor pairs clearly depends on the method for calculating the average gene expression per cell group. By default, CellChat uses a statistically robust mean method called ‘trimean’, which produces fewer interactions than other methods. However, we find that CellChat performs well at predicting stronger interactions, which is very helpful for narrowing down on interactions for further experimental validations. In computeCommunProb, we provide an option for using other methods, such as 5% and 10% truncated mean, to calculating the average gene expression. Of note, ‘trimean’ approximates 25% truncated mean, implying that the average gene expression is zero if the percent of expressed cells in one group is less than 25%. To use 10% truncated mean, USER can set type = "truncatedMean" and trim = 0.1. To determine a proper value of trim, CellChat provides a function computeAveExpr, which can help to check the average expression of signaling genes of interest, e.g, computeAveExpr(cellchat, features = c("CXCL12","CXCR4"), type = "truncatedMean", trim = 0.1). Therefore, if well-known signaling pathways in the studied biological process are not predicted, users can try truncatedMean with lower values of trim to change the method for calculating the average gene expression per cell group.

To quickly examine the inference results, USER can set nboot = 20 in computeCommunProb. Then “pvalue < 0.05” means none of the permutation results are larger than the observed communication probability.

If well-known signaling pathways in the studied biological process are not predicted, USER can try truncatedMean with lower values of trim to change the method for calculating the average gene expression per cell group.

USERS may need to adjust the parameter scale.distance when working on data from other spatial transcriptomics technologies. Please check the documentation in detail via ?computeCommunProb.

When inferring contact-dependent or juxtacrine signaling, users should provide a value of contact.range and set contact.dependent = TRUE. Briefly, users can set contact.range = 10, which is a typical human cell size. However, for low-resolution spatial data such as 10X visium, it should be the cell center-to-center distance (i.e., contact.range = 100 for 10X visium data). Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed explanations. In this example, we did not use the L-R pairs from Cell-Cell Contact signaling, therefore we can set contact.dependent = FALSE and contact.range = NULL. But as an illustration, we use the following settings that lead to the same results.

Users can filter out the cell-cell communication if there are only few cells in certain cell groups. By default, the minimum number of cells required in each cell group for cell-cell communication is 10.

We provide a function subsetCommunication to easily access the inferred cell-cell communications of interest. For example,

df.net <- subsetCommunication(cellchat) returns a data frame consisting of all the inferred cell-cell communications at the level of ligands/receptors. Set slot.name = "netP" to access the the inferred communications at the level of signaling pathways

df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5)) gives the inferred cell-cell communications sending from cell groups 1 and 2 to cell groups 4 and 5.

df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb")) gives the inferred cell-cell communications mediated by signaling WNT and TGFb.

CellChat computes the communication probability on signaling pathway level by summarizing the communication probabilities of all ligands-receptors interactions associated with each signaling pathway.

NB: The inferred intercellular communication network of each ligand-receptor pair and each signaling pathway is stored in the slot ‘net’ and ‘netP’, respectively.

We can calculate the aggregated cell-cell communication network by counting the number of links or summarizing the communication probability. USER can also calculate the aggregated network among a subset of cell groups by setting sources.use and targets.use.

Upon infering the cell-cell communication network, CellChat provides various functionality for further data exploration, analysis, and visualization. Here we only showcase the circle plot and the new spatial plot.

Visualization of cell-cell communication at different levels: One can visualize the inferred communication network of signaling pathways using netVisual_aggregate, and visualize the inferred communication networks of individual L-R pairs associated with that signaling pathway using netVisual_individual.

Here we take input of one signaling pathway as an example. All the signaling pathways showing significant communications can be accessed by cellchat@netP$pathways.

Compute and visualize the network centrality scores:

Visualize gene expression distribution on tissue

NB: Upon infering the intercellular communication network from spatial transcriptomics data, CellChat’s various functionality can be used for further data exploration, analysis, and visualization. Please check other functionalities in the basic tutorial of CellChat

Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed setting of different technologies of spatial transcriptomics data.

**Examples:**

Example 1 (r):
```r
ptm = Sys.time()

library(CellChat)
library(patchwork)
options(stringsAsFactors = FALSE)
```

Example 2 (r):
```r
ptm = Sys.time()

library(CellChat)
library(patchwork)
options(stringsAsFactors = FALSE)
```

Example 3 (unknown):
```unknown
coordinates
```

Example 4 (unknown):
```unknown
spatial.factors
```

Example 5 (unknown):
```unknown
ratio = 0.18
```

Example 6 (unknown):
```unknown
interaction.range
```

Example 7 (unknown):
```unknown
contact.dependent = TRUE
```

Example 8 (unknown):
```unknown
computeCommunProb
```

Example 9 (unknown):
```unknown
Cell-Cell Contact
```

Example 10 (unknown):
```unknown
CellChatDB$interaction$annotation
```

Example 11 (unknown):
```unknown
contact.range
```

Example 12 (unknown):
```unknown
contact.range
```

Example 13 (unknown):
```unknown
contact.range = 10
```

Example 14 (unknown):
```unknown
contact.range = 100
```

Example 15 (unknown):
```unknown
computeCellDistance
```

Example 16 (unknown):
```unknown
contact.range
```

Example 17 (unknown):
```unknown
contact.knn.k
```

Example 18 (r):
```r
# Here we load a Seurat object of 10X Visium mouse cortex data and its associated cell meta data
load("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/data_mouse_spleen_RNA_ADT.RData")

# Prepare input data for CelChat analysis
data.list <- list(RNA = data.input.rna, ADT = data.input.adt)
res.multi <- preProcMultiomics(data.list, db = CellChatDB.mouse)
data.input <- res.multi$data.input

# define the meta data: 
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta = data.frame(labels = meta$annotations, samples = "sample1", row.names = colnames(data.input)) # manually create a dataframe consisting of the cell labels
meta$samples <- factor(meta$samples)
unique(meta$labels) # check the cell labels
#> [1] Mac-1   B-cells Mac-2   T-cells
#> Levels: Mac-1 Mac-2 B-cells T-cells
unique(meta$samples) # check the sample labels
#> [1] sample1
#> Levels: sample1

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs <- read.csv("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-mouse_spleen/tissue_positions_list.csv", header = F, row.names = 1)
spatial.locs = spatial.locs[rownames(meta), c(4,5)]
# Spatial factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-mouse_spleen", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
#> [1] 98.89004
```

Example 19 (r):
```r
# Here we load a Seurat object of 10X Visium mouse cortex data and its associated cell meta data
load("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/data_mouse_spleen_RNA_ADT.RData")

# Prepare input data for CelChat analysis
data.list <- list(RNA = data.input.rna, ADT = data.input.adt)
res.multi <- preProcMultiomics(data.list, db = CellChatDB.mouse)
data.input <- res.multi$data.input

# define the meta data: 
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta = data.frame(labels = meta$annotations, samples = "sample1", row.names = colnames(data.input)) # manually create a dataframe consisting of the cell labels
meta$samples <- factor(meta$samples)
unique(meta$labels) # check the cell labels
#> [1] Mac-1   B-cells Mac-2   T-cells
#> Levels: Mac-1 Mac-2 B-cells T-cells
unique(meta$samples) # check the sample labels
#> [1] sample1
#> Levels: sample1

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs <- read.csv("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-mouse_spleen/tissue_positions_list.csv", header = F, row.names = 1)
spatial.locs = spatial.locs[rownames(meta), c(4,5)]
# Spatial factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-mouse_spleen", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
#> [1] 98.89004
```

Example 20 (unknown):
```unknown
updateCellChat
```

Example 21 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  Mac-1, Mac-2, B-cells, T-cells
cellchat
#> An object of class CellChat created from a single dataset 
#>  3044 genes.
#>  2568 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                    x_cent y_cent
#> AAACACCAATAACTGC-1   2033    928
#> AAACAGAGCGACTCCT-1    727   2180
#> AAACAGCTTTCAGAAG-1   1568    761
#> AAACAGGGTCTATATT-1   1684    828
#> AAACCGGGTAGGTACC-1   1539   1078
#> AAACCGTTCGTCCAGG-1   1830   1312
```

Example 22 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  Mac-1, Mac-2, B-cells, T-cells
cellchat
#> An object of class CellChat created from a single dataset 
#>  3044 genes.
#>  2568 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                    x_cent y_cent
#> AAACACCAATAACTGC-1   2033    928
#> AAACAGAGCGACTCCT-1    727   2180
#> AAACAGCTTTCAGAAG-1   1568    761
#> AAACAGGGTCTATATT-1   1684    828
#> AAACCGGGTAGGTACC-1   1539   1078
#> AAACCGTTCGTCCAGG-1   1830   1312
```

Example 23 (unknown):
```unknown
CellChatDB.human
```

Example 24 (unknown):
```unknown
CellChatDB.mouse
```

Example 25 (r):
```r
CellChatDB.use <- res.multi$db.use
# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 26 (r):
```r
CellChatDB.use <- res.multi$db.use
# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 27 (unknown):
```unknown
object@data.signaling
```

Example 28 (unknown):
```unknown
projectData
```

Example 29 (unknown):
```unknown
computeCommunProb
```

Example 30 (unknown):
```unknown
raw.use = FALSE
```

Example 31 (unknown):
```unknown
computeCommunProb
```

Example 32 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat, variable.both = F)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 43
 
# project gene expression data onto PPI (Optional: when running it, USER should set `raw.use = FALSE` in the function `computeCommunProb()` in order to use the projected data)
# cellchat <- projectData(cellchat, PPI.mouse)
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 16.54874
```

Example 33 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat, variable.both = F)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 43
 
# project gene expression data onto PPI (Optional: when running it, USER should set `raw.use = FALSE` in the function `computeCommunProb()` in order to use the projected data)
# cellchat <- projectData(cellchat, PPI.mouse)
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 16.54874
```

Example 34 (unknown):
```unknown
computeCommunProb
```

Example 35 (unknown):
```unknown
type = "truncatedMean"
```

Example 36 (unknown):
```unknown
computeAveExpr
```

Example 37 (unknown):
```unknown
computeAveExpr(cellchat, features = c("CXCL12","CXCR4"), type =  "truncatedMean", trim = 0.1)
```

Example 38 (unknown):
```unknown
truncatedMean
```

Example 39 (unknown):
```unknown
computeCommunProb
```

Example 40 (unknown):
```unknown
truncatedMean
```

Example 41 (unknown):
```unknown
scale.distance
```

Example 42 (unknown):
```unknown
?computeCommunProb
```

Example 43 (unknown):
```unknown
contact.range
```

Example 44 (unknown):
```unknown
contact.dependent = TRUE
```

Example 45 (unknown):
```unknown
contact.range = 10
```

Example 46 (unknown):
```unknown
contact.range = 100
```

Example 47 (unknown):
```unknown
Cell-Cell Contact
```

Example 48 (unknown):
```unknown
contact.dependent = FALSE
```

Example 49 (unknown):
```unknown
contact.range = NULL
```

Example 50 (r):
```r
ptm = Sys.time()

cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1,
                              distance.use = TRUE, interaction.range = 250, scale.distance = 0.01,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data using distances as constraints of the computed communication probability <<< [2025-04-16 16:54:38.343122]"
#> The input L-R pairs have both secreted signaling and contact-dependent signaling. Run CellChat in a contact-dependent manner for `Cell-Cell Contact` signaling, and in a diffusion manner based on the `interaction.range` for other L-R pairs. 
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2025-04-16 16:54:44.828905]"
```

Example 51 (r):
```r
ptm = Sys.time()

cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1,
                              distance.use = TRUE, interaction.range = 250, scale.distance = 0.01,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data using distances as constraints of the computed communication probability <<< [2025-04-16 16:54:38.343122]"
#> The input L-R pairs have both secreted signaling and contact-dependent signaling. Run CellChat in a contact-dependent manner for `Cell-Cell Contact` signaling, and in a diffusion manner based on the `interaction.range` for other L-R pairs. 
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2025-04-16 16:54:44.828905]"
```

Example 52 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
```

Example 53 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
```

Example 54 (unknown):
```unknown
subsetCommunication
```

Example 55 (unknown):
```unknown
df.net <- subsetCommunication(cellchat)
```

Example 56 (unknown):
```unknown
slot.name = "netP"
```

Example 57 (unknown):
```unknown
df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5))
```

Example 58 (unknown):
```unknown
df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb"))
```

Example 59 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 60 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 61 (unknown):
```unknown
sources.use
```

Example 62 (unknown):
```unknown
targets.use
```

Example 63 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 7.520704
```

Example 64 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 7.520704
```

Example 65 (unknown):
```unknown
circle plot
```

Example 66 (unknown):
```unknown
spatial plot
```

Example 67 (unknown):
```unknown
netVisual_aggregate
```

Example 68 (unknown):
```unknown
netVisual_individual
```

Example 69 (unknown):
```unknown
cellchat@netP$pathways
```

Example 70 (r):
```r
pathways.show <- c("IL16") 
# Chord diagram
par(mfrow=c(1,1), xpd = TRUE) # `xpd = TRUE` should be added to show the title
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "chord", scale = T)
```

Example 71 (r):
```r
pathways.show <- c("IL16") 
# Chord diagram
par(mfrow=c(1,1), xpd = TRUE) # `xpd = TRUE` should be added to show the title
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "chord", scale = T)
```

Example 72 (r):
```r
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 7.658171
```

Example 73 (r):
```r
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 7.658171
```

Example 74 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-1') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-2') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-3') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-4') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 4, height = 2.5, font.size = 10)
```

Example 75 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-1') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-2') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-3') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-4') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 4, height = 2.5, font.size = 10)
```

Example 76 (r):
```r
# Take an input of a few genes
gg1 <- spatialFeaturePlot(cellchat, features = c("Il16"), point.size = 0.8, color.heatmap = "Reds", direction = 1, show.legend = F)
gg2 <- spatialFeaturePlot(cellchat, features = c("CD4"), point.size = 0.8, color.heatmap = "Blues", direction = 1, show.legend = F)
patchwork::wrap_plots(gg1, gg2, ncol =2)
```

Example 77 (r):
```r
# Take an input of a few genes
gg1 <- spatialFeaturePlot(cellchat, features = c("Il16"), point.size = 0.8, color.heatmap = "Reds", direction = 1, show.legend = F)
gg2 <- spatialFeaturePlot(cellchat, features = c("CD4"), point.size = 0.8, color.heatmap = "Blues", direction = 1, show.legend = F)
patchwork::wrap_plots(gg1, gg2, ncol =2)
```

Example 78 (r):
```r
# Take an input of a ligand-receptor pair
# spatialFeaturePlot(cellchat, pairLR.use = "IL16_CD4", point.size = 0.5, do.binary = FALSE, cutoff = NULL, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 79 (r):
```r
# Take an input of a ligand-receptor pair
# spatialFeaturePlot(cellchat, pairLR.use = "IL16_CD4", point.size = 0.5, do.binary = FALSE, cutoff = NULL, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 80 (r):
```r
saveRDS(cellchat, file = "cellchat_SPOTS_mouse_spleen.rds")
```

Example 81 (r):
```r
saveRDS(cellchat, file = "cellchat_SPOTS_mouse_spleen.rds")
```

Example 82 (r):
```r
runCellChatApp(cellchat)
```

Example 83 (r):
```r
runCellChatApp(cellchat)
```

Example 84 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#> [1] patchwork_1.3.0     CellChat_2.2.0      Biobase_2.60.0     
#> [4] BiocGenerics_0.46.0 ggplot2_3.5.1       igraph_1.3.5       
#> [7] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] pbapply_1.7-2         rlang_1.1.1           magrittr_2.0.3       
#>   [4] clue_0.3-64           GetoptLong_1.0.5      gridBase_0.4-7       
#>   [7] matrixStats_1.0.0     compiler_4.3.1        systemfonts_1.0.4    
#>  [10] png_0.1-8             vctrs_0.6.3           reshape2_1.4.4       
#>  [13] ggalluvial_0.12.5     stringr_1.5.0         pkgconfig_2.0.3      
#>  [16] shape_1.4.6           crayon_1.5.2          fastmap_1.1.1        
#>  [19] magick_2.8.1          backports_1.4.1       ellipsis_0.3.2       
#>  [22] labeling_0.4.3        utf8_1.2.3            promises_1.2.1       
#>  [25] rmarkdown_2.24        network_1.18.1        purrr_1.0.2          
#>  [28] xfun_0.40             cachem_1.0.8          jsonlite_1.8.7       
#>  [31] highr_0.10            later_1.3.1           BiocParallel_1.34.2  
#>  [34] irlba_2.3.5.1         broom_1.0.5           parallel_4.3.1       
#>  [37] cluster_2.1.4         R6_2.5.1              bslib_0.5.1          
#>  [40] stringi_1.7.12        RColorBrewer_1.1-3    reticulate_1.31      
#>  [43] parallelly_1.36.0     car_3.1-2             jquerylib_0.1.4      
#>  [46] Rcpp_1.0.11.6         iterators_1.0.14      knitr_1.43           
#>  [49] future.apply_1.11.0   IRanges_2.34.1        FNN_1.1.3.2          
#>  [52] httpuv_1.6.11         Matrix_1.6-5          tidyselect_1.2.0     
#>  [55] abind_1.4-5           rstudioapi_0.15.0     yaml_2.3.7           
#>  [58] doParallel_1.0.17     codetools_0.2-19      listenv_0.9.0        
#>  [61] lattice_0.21-8        tibble_3.2.1          plyr_1.8.8           
#>  [64] shiny_1.7.5           withr_2.5.0           coda_0.19-4          
#>  [67] evaluate_0.21         future_1.33.0         circlize_0.4.16      
#>  [70] pillar_1.9.0          BiocManager_1.30.22   ggpubr_0.6.0         
#>  [73] carData_3.0-5         rngtools_1.5.2        foreach_1.5.2        
#>  [76] stats4_4.3.1          generics_0.1.3        S4Vectors_0.38.1     
#>  [79] munsell_0.5.0         scales_1.3.0          NMF_0.26             
#>  [82] ggnetwork_0.5.12      globals_0.16.2        xtable_1.8-4         
#>  [85] glue_1.6.2            tools_4.3.1           data.table_1.14.9    
#>  [88] BiocNeighbors_1.18.0  RSpectra_0.16-1       ggsignif_0.6.4       
#>  [91] registry_0.5-1        Cairo_1.6-2           cowplot_1.1.1        
#>  [94] grid_4.3.1            tidyr_1.3.0           colorspace_2.1-0     
#>  [97] presto_1.0.0          cli_3.6.1             fansi_1.0.4          
#> [100] svglite_2.1.1         ComplexHeatmap_2.15.4 gtable_0.3.4         
#> [103] rstatix_0.7.2.999     sass_0.4.7            digest_0.6.33        
#> [106] ggrepel_0.9.3         sna_2.7-1             farver_2.1.1         
#> [109] rjson_0.2.21          htmltools_0.5.6       lifecycle_1.0.3      
#> [112] statnet.common_4.9.0  GlobalOptions_0.1.2   mime_0.12
```

Example 85 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#> [1] patchwork_1.3.0     CellChat_2.2.0      Biobase_2.60.0     
#> [4] BiocGenerics_0.46.0 ggplot2_3.5.1       igraph_1.3.5       
#> [7] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] pbapply_1.7-2         rlang_1.1.1           magrittr_2.0.3       
#>   [4] clue_0.3-64           GetoptLong_1.0.5      gridBase_0.4-7       
#>   [7] matrixStats_1.0.0     compiler_4.3.1        systemfonts_1.0.4    
#>  [10] png_0.1-8             vctrs_0.6.3           reshape2_1.4.4       
#>  [13] ggalluvial_0.12.5     stringr_1.5.0         pkgconfig_2.0.3      
#>  [16] shape_1.4.6           crayon_1.5.2          fastmap_1.1.1        
#>  [19] magick_2.8.1          backports_1.4.1       ellipsis_0.3.2       
#>  [22] labeling_0.4.3        utf8_1.2.3            promises_1.2.1       
#>  [25] rmarkdown_2.24        network_1.18.1        purrr_1.0.2          
#>  [28] xfun_0.40             cachem_1.0.8          jsonlite_1.8.7       
#>  [31] highr_0.10            later_1.3.1           BiocParallel_1.34.2  
#>  [34] irlba_2.3.5.1         broom_1.0.5           parallel_4.3.1       
#>  [37] cluster_2.1.4         R6_2.5.1              bslib_0.5.1          
#>  [40] stringi_1.7.12        RColorBrewer_1.1-3    reticulate_1.31      
#>  [43] parallelly_1.36.0     car_3.1-2             jquerylib_0.1.4      
#>  [46] Rcpp_1.0.11.6         iterators_1.0.14      knitr_1.43           
#>  [49] future.apply_1.11.0   IRanges_2.34.1        FNN_1.1.3.2          
#>  [52] httpuv_1.6.11         Matrix_1.6-5          tidyselect_1.2.0     
#>  [55] abind_1.4-5           rstudioapi_0.15.0     yaml_2.3.7           
#>  [58] doParallel_1.0.17     codetools_0.2-19      listenv_0.9.0        
#>  [61] lattice_0.21-8        tibble_3.2.1          plyr_1.8.8           
#>  [64] shiny_1.7.5           withr_2.5.0           coda_0.19-4          
#>  [67] evaluate_0.21         future_1.33.0         circlize_0.4.16      
#>  [70] pillar_1.9.0          BiocManager_1.30.22   ggpubr_0.6.0         
#>  [73] carData_3.0-5         rngtools_1.5.2        foreach_1.5.2        
#>  [76] stats4_4.3.1          generics_0.1.3        S4Vectors_0.38.1     
#>  [79] munsell_0.5.0         scales_1.3.0          NMF_0.26             
#>  [82] ggnetwork_0.5.12      globals_0.16.2        xtable_1.8-4         
#>  [85] glue_1.6.2            tools_4.3.1           data.table_1.14.9    
#>  [88] BiocNeighbors_1.18.0  RSpectra_0.16-1       ggsignif_0.6.4       
#>  [91] registry_0.5-1        Cairo_1.6-2           cowplot_1.1.1        
#>  [94] grid_4.3.1            tidyr_1.3.0           colorspace_2.1-0     
#>  [97] presto_1.0.0          cli_3.6.1             fansi_1.0.4          
#> [100] svglite_2.1.1         ComplexHeatmap_2.15.4 gtable_0.3.4         
#> [103] rstatix_0.7.2.999     sass_0.4.7            digest_0.6.33        
#> [106] ggrepel_0.9.3         sna_2.7-1             farver_2.1.1         
#> [109] rjson_0.2.21          htmltools_0.5.6       lifecycle_1.0.3      
#> [112] statnet.common_4.9.0  GlobalOptions_0.1.2   mime_0.12
```

---

## CellChat inference and analysis of spatially proximal cell-cell communication from spatially resolved transcriptomics

**URL:** http://127.0.0.1:9160/notebooks_html/CellChat_analysis_of_spatial_transcriptomics_data.html

**Contents:**
- CellChat inference and analysis of spatially proximal cell-cell communication from spatially resolved transcriptomics
    - Suoqin Jin
    - 22 February, 2024
- Load the required libraries
- Part I: Data input & processing and initialization of CellChat object
- Load data
- Create a CellChat object
- Set the ligand-receptor interaction database
- Preprocessing the expression data for cell-cell communication analysis
- Part II: Inference of cell-cell communication network
- Compute the communication probability and infer cellular communication network
- Extract the inferred cellular communication network as a data frame
- Infer the cell-cell communication at a signaling pathway level
- Calculate the aggregated cell-cell communication network
- Part III: Visualization of cell-cell communication network
- Part V: Save the CellChat object
- Part VI: Explore the cell-cell communication through the Interactive CellChat Explorer
- Part VII: Application to different technologies of spatially-resolved transcriptomics

This vignette outlines the steps of inference, analysis and visualization of cell-cell communication network for a single spatial transcriptomics dataset using CellChat. We showcase CellChat’s application to spatial transcriptomics data by applying it to a mouse brain 10X visium dataset (https://www.10xgenomics.com/resources/datasets/mouse-brain-serial-section-1-sagittal-anterior-1-standard-1-0-0). Biological annotations of spots (i.e., cell group information) are predicted using Seurat (https://satijalab.org/seurat/articles/spatial_vignette.html).

CellChat requires gene expression and spatial location data of spots/cells as the user input and models the probability of cell-cell communication by integrating gene expression with spatial distance as well as prior knowledge of the interactions between signaling ligands, receptors and their cofactors.

Upon infering the intercellular communication network, CellChat’s various functionality can be used for further data exploration, analysis, and visualization.

When inferring spatially-proximal cell-cell communication from spatially resolved transcriptomic data, user also should provide spatial coordinates/locations of spot/cell centroids. In addition, to filter out cell-cell communication beyond the maximum diffusion range of molecules (e.g., ~250μm), CellChat needs to compute the cell centroid-to-centroid distance in the unit of micrometers. Therefore, for spatial technologies that only provide spatial coordinates in pixels, CellChat converts spatial coordinates from pixels to micrometers by requiring users to input the conversion factor.

CellChat requires four user inputs:

data.input (Gene expression data of spots/cells): genes should be in rows with rownames and cells in columns with colnames. Normalized data (e.g., library-size normalization and then log-transformed with a pseudocount of 1) is required as input for CellChat analysis. If user provides count data, we provide a normalizeData function to account for library size and then do log-transformed.

meta (User assigned cell labels and samples labels): a data frame (rows are cells with rownames) consisting of cell information, which will be used for defining cell groups. A column named samples should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.

coordinates (Spatial coordinates of spots/cells): a data frame in which each row gives the spatial coordinates/locations of each cell/spot centroid.

spatial.factors (Spatial factors of spatial distance): a data frame containing two distance factors ratio and tol, which is dependent on spatial transcriptomics technologies (and specific datasets). (i) ratio: the conversion factor when converting spatial coordinates from Pixels or other units to Micrometers (i.e.,Microns). For example, setting ratio = 0.18 indicates that 1 pixel equals 0.18um in the coordinates. (ii) tol: the tolerance factor to increase the robustness when comparing the center-to-center distance against the interaction.range. This can be the half value of cell/spot size in the unit of um. Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed explanations and setting of different technologies of spatial transcriptomics data.

When inferring contact-dependent or juxtacrine signaling by setting contact.dependent = TRUE in computeCommunProb, and using L-R pairs from Cell-Cell Contact signaling classified in CellChatDB$interaction$annotation, CellChat requires another one user input:

Instead of providing contact.range, users may alternatively provide a value of contact.knn.k, in order to restrict the contact-dependent signaling within the k-nearest neighbors (knn).

USERS can create a new CellChat object from a data matrix or Seurat. If input is a Seurat object, the meta data in the object will be used by default and USER must provide group.by to define the cell groups. e.g, group.by = “ident” for the default cell identities in Seurat object.

NB: If USERS load previously calculated CellChat object (version < 2.1.0), please update the object via updateCellChat

Before users can employ CellChat to infer cell-cell communication, they need to set the ligand-receptor interaction database and identify over-expressed ligands or receptors.

Our database CellChatDB is a manually curated database of literature-supported ligand-receptor interactions in both human and mouse. CellChatDB v2 contains ~3,300 validated molecular interactions, including ~40% of secrete autocrine/paracrine signaling interactions, ~17% of extracellular matrix (ECM)-receptor interactions, ~13% of cell-cell contact interactions and ~30% non-protein signaling. Compared to CellChatDB v1, CellChatDB v2 adds more than 1000 protein and non-protein interactions such as metabolic and synaptic signaling. It should be noted that for molecules that are not directly related to genes measured in scRNA-seq, CellChat v2 estimates the expression of ligands and receptors using those molecules’ key mediators or enzymes for potential communication mediated by non-proteins.

CellChatDB v2 also adds additional functional annotations of ligand-receptor pairs, such as UniProtKB keywords (including biological process, molecular function, functional class, disease, etc), subcellular location and relevance to neurotransmitter.

Users can update CellChatDB by adding their own curated ligand-receptor pairs. Please check the tutorial on updating the ligand-receptor interaction database CellChatDB.

When analyzing human samples, use the database CellChatDB.human; when analyzing mouse samples, use the database CellChatDB.mouse. CellChatDB categorizes ligand-receptor pairs into different types, including “Secreted Signaling”, “ECM-Receptor”, “Cell-Cell Contact” and “Non-protein Signaling”. By default, the “Non-protein Signaling” are not used.

To infer the cell state-specific communications, CellChat identifies over-expressed ligands or receptors in one cell group and then identifies over-expressed ligand-receptor interactions if either ligand or receptor are over-expressed.

We also provide a function to project gene expression data onto protein-protein interaction (PPI) network. Specifically, a diffusion process is used to smooth genes’ expression values based on their neighbors’ defined in a high-confidence experimentally validated protein-protein network. This function is useful when analyzing single-cell data with shallow sequencing depth because the projection reduces the dropout effects of signaling genes, in particular for possible zero expression of subunits of ligands/receptors. One might be concerned about the possible artifact introduced by this diffusion process, however, it will only introduce very weak communications. By default CellChat uses the raw data (i.e., object@data.signaling) instead of the projected data. To use the projected data, users should run the function projectData before running computeCommunProb, and then set raw.use = FALSE when running computeCommunProb.

CellChat infers the biologically significant cell-cell communication by assigning each interaction with a probability value and peforming a permutation test. CellChat models the probability of cell-cell communication by integrating gene expression with prior known knowledge of the interactions between signaling ligands, receptors and their cofactors using the law of mass action.

CAUTION: The number of inferred ligand-receptor pairs clearly depends on the method for calculating the average gene expression per cell group. By default, CellChat uses a statistically robust mean method called ‘trimean’, which produces fewer interactions than other methods. However, we find that CellChat performs well at predicting stronger interactions, which is very helpful for narrowing down on interactions for further experimental validations. In computeCommunProb, we provide an option for using other methods, such as 5% and 10% truncated mean, to calculating the average gene expression. Of note, ‘trimean’ approximates 25% truncated mean, implying that the average gene expression is zero if the percent of expressed cells in one group is less than 25%. To use 10% truncated mean, USER can set type = "truncatedMean" and trim = 0.1. To determine a proper value of trim, CellChat provides a function computeAveExpr, which can help to check the average expression of signaling genes of interest, e.g, computeAveExpr(cellchat, features = c("CXCL12","CXCR4"), type = "truncatedMean", trim = 0.1). Therefore, if well-known signaling pathways in the studied biological process are not predicted, users can try truncatedMean with lower values of trim to change the method for calculating the average gene expression per cell group.

To quickly examine the inference results, USER can set nboot = 20 in computeCommunProb. Then “pvalue < 0.05” means none of the permutation results are larger than the observed communication probability.

If well-known signaling pathways in the studied biological process are not predicted, USER can try truncatedMean with lower values of trim to change the method for calculating the average gene expression per cell group.

USERS may need to adjust the parameter scale.distance when working on data from other spatial transcriptomics technologies. Please check the documentation in detail via ?computeCommunProb.

When inferring contact-dependent or juxtacrine signaling, users should provide a value of contact.range and set contact.dependent = TRUE. Briefly, users can set contact.range = 10, which is a typical human cell size. However, for low-resolution spatial data such as 10X visium, it should be the cell center-to-center distance (i.e., contact.range = 100 for 10X visium data). Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed explanations. In this example, we did not use the L-R pairs from Cell-Cell Contact signaling, therefore we can set contact.dependent = FALSE and contact.range = NULL. But as an illustration, we use the following settings that lead to the same results.

Users can filter out the cell-cell communication if there are only few cells in certain cell groups. By default, the minimum number of cells required in each cell group for cell-cell communication is 10.

We provide a function subsetCommunication to easily access the inferred cell-cell communications of interest. For example,

df.net <- subsetCommunication(cellchat) returns a data frame consisting of all the inferred cell-cell communications at the level of ligands/receptors. Set slot.name = "netP" to access the the inferred communications at the level of signaling pathways

df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5)) gives the inferred cell-cell communications sending from cell groups 1 and 2 to cell groups 4 and 5.

df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb")) gives the inferred cell-cell communications mediated by signaling WNT and TGFb.

CellChat computes the communication probability on signaling pathway level by summarizing the communication probabilities of all ligands-receptors interactions associated with each signaling pathway.

NB: The inferred intercellular communication network of each ligand-receptor pair and each signaling pathway is stored in the slot ‘net’ and ‘netP’, respectively.

We can calculate the aggregated cell-cell communication network by counting the number of links or summarizing the communication probability. USER can also calculate the aggregated network among a subset of cell groups by setting sources.use and targets.use.

We can also visualize the aggregated cell-cell communication network. For example, showing the number of interactions or the total interaction strength (weights) between any two cell groups using circle plot or heatmap plot.

Upon infering the cell-cell communication network, CellChat provides various functionality for further data exploration, analysis, and visualization. Here we only showcase the circle plot and the new spatial plot.

Visualization of cell-cell communication at different levels: One can visualize the inferred communication network of signaling pathways using netVisual_aggregate, and visualize the inferred communication networks of individual L-R pairs associated with that signaling pathway using netVisual_individual.

Here we take input of one signaling pathway as an example. All the signaling pathways showing significant communications can be accessed by cellchat@netP$pathways.

Compute and visualize the network centrality scores:

Visualize gene expression distribution on tissue

NB: Upon infering the intercellular communication network from spatial transcriptomics data, CellChat’s various functionality can be used for further data exploration, analysis, and visualization. Please check other functionalities in the basic tutorial of CellChat

Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed setting of different technologies of spatial transcriptomics data.

**Examples:**

Example 1 (r):
```r
ptm = Sys.time()

library(CellChat)
library(patchwork)
options(stringsAsFactors = FALSE)
```

Example 2 (r):
```r
ptm = Sys.time()

library(CellChat)
library(patchwork)
options(stringsAsFactors = FALSE)
```

Example 3 (unknown):
```unknown
normalizeData
```

Example 4 (unknown):
```unknown
coordinates
```

Example 5 (unknown):
```unknown
spatial.factors
```

Example 6 (unknown):
```unknown
ratio = 0.18
```

Example 7 (unknown):
```unknown
interaction.range
```

Example 8 (unknown):
```unknown
contact.dependent = TRUE
```

Example 9 (unknown):
```unknown
computeCommunProb
```

Example 10 (unknown):
```unknown
Cell-Cell Contact
```

Example 11 (unknown):
```unknown
CellChatDB$interaction$annotation
```

Example 12 (unknown):
```unknown
contact.range
```

Example 13 (unknown):
```unknown
contact.range
```

Example 14 (unknown):
```unknown
contact.range = 10
```

Example 15 (unknown):
```unknown
contact.range = 100
```

Example 16 (unknown):
```unknown
computeCellDistance
```

Example 17 (unknown):
```unknown
contact.range
```

Example 18 (unknown):
```unknown
contact.knn.k
```

Example 19 (r):
```r
# Here we load a Seurat object of 10X Visium mouse cortex data and its associated cell meta data
load("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/visium_mouse_cortex_annotated_full.RData")
# show the image and annotated spots
color.use <- scPalette(nlevels(visium.brain)); names(color.use) <- levels(visium.brain)
#> Loading required package: SeuratObject
#> Loading required package: sp
#> The legacy packages maptools, rgdal, and rgeos, underpinning the sp package,
#> which was just loaded, were retired in October 2023.
#> Please refer to R-spatial evolution reports for details, especially
#> https://r-spatial.org/r/2023/05/15/evolution4.html.
#> It may be desirable to make the sf package available;
#> package maintainers should consider adding sf to Suggests:.
#> 'SeuratObject' was built with package 'Matrix' 1.6.3 but the current
#> version is 1.6.5; it is recomended that you reinstall 'SeuratObject' as
#> the ABI for 'Matrix' may have changed
#> 
#> Attaching package: 'SeuratObject'
#> The following object is masked from 'package:BiocGenerics':
#> 
#>     intersect
#> The following object is masked from 'package:base':
#> 
#>     intersect
#> Loading required package: Seurat
#> 
#> Attaching package: 'Seurat'
#> The following object is masked from 'package:igraph':
#> 
#>     components
Seurat::SpatialDimPlot(visium.brain, label = T, label.size = 3, cols = color.use)
#> Scale for fill is already present.
#> Adding another scale for fill, which will replace the existing scale.
```

Example 20 (r):
```r
# Here we load a Seurat object of 10X Visium mouse cortex data and its associated cell meta data
load("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/visium_mouse_cortex_annotated_full.RData")
# show the image and annotated spots
color.use <- scPalette(nlevels(visium.brain)); names(color.use) <- levels(visium.brain)
#> Loading required package: SeuratObject
#> Loading required package: sp
#> The legacy packages maptools, rgdal, and rgeos, underpinning the sp package,
#> which was just loaded, were retired in October 2023.
#> Please refer to R-spatial evolution reports for details, especially
#> https://r-spatial.org/r/2023/05/15/evolution4.html.
#> It may be desirable to make the sf package available;
#> package maintainers should consider adding sf to Suggests:.
#> 'SeuratObject' was built with package 'Matrix' 1.6.3 but the current
#> version is 1.6.5; it is recomended that you reinstall 'SeuratObject' as
#> the ABI for 'Matrix' may have changed
#> 
#> Attaching package: 'SeuratObject'
#> The following object is masked from 'package:BiocGenerics':
#> 
#>     intersect
#> The following object is masked from 'package:base':
#> 
#>     intersect
#> Loading required package: Seurat
#> 
#> Attaching package: 'Seurat'
#> The following object is masked from 'package:igraph':
#> 
#>     components
Seurat::SpatialDimPlot(visium.brain, label = T, label.size = 3, cols = color.use)
#> Scale for fill is already present.
#> Adding another scale for fill, which will replace the existing scale.
```

Example 21 (r):
```r
# Prepare input data for CelChat analysis
data.input = Seurat::GetAssayData(visium.brain, slot = "data", assay = "SCT") # normalized data matrix
#> Warning: The `slot` argument of `GetAssayData()` is deprecated as of SeuratObject 5.0.0.
#> ℹ Please use the `layer` argument instead.
#> This warning is displayed once every 8 hours.
#> Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
#> generated.

# define the meta data: 
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta = data.frame(labels = Seurat::Idents(visium.brain), samples = "sample1", row.names = names(Seurat::Idents(visium.brain))) # manually create a dataframe consisting of the cell labels
meta$samples <- factor(meta$samples)
unique(meta$labels) # check the cell labels
#> [1] L2/3 IT Astro   L6b     L5 IT   L6 IT   L6 CT   L4      Oligo  
#> Levels: Astro L2/3 IT L4 L5 IT L6 IT L6 CT L6b Oligo
unique(meta$samples) # check the sample labels
#> [1] sample1
#> Levels: sample1

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs = Seurat::GetTissueCoordinates(visium.brain, scale = NULL, cols = c("imagerow", "imagecol")) 

# Spatial factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data_visium-brain", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
#> [1] 99.52835
```

Example 22 (r):
```r
# Prepare input data for CelChat analysis
data.input = Seurat::GetAssayData(visium.brain, slot = "data", assay = "SCT") # normalized data matrix
#> Warning: The `slot` argument of `GetAssayData()` is deprecated as of SeuratObject 5.0.0.
#> ℹ Please use the `layer` argument instead.
#> This warning is displayed once every 8 hours.
#> Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
#> generated.

# define the meta data: 
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta = data.frame(labels = Seurat::Idents(visium.brain), samples = "sample1", row.names = names(Seurat::Idents(visium.brain))) # manually create a dataframe consisting of the cell labels
meta$samples <- factor(meta$samples)
unique(meta$labels) # check the cell labels
#> [1] L2/3 IT Astro   L6b     L5 IT   L6 IT   L6 CT   L4      Oligo  
#> Levels: Astro L2/3 IT L4 L5 IT L6 IT L6 CT L6b Oligo
unique(meta$samples) # check the sample labels
#> [1] sample1
#> Levels: sample1

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs = Seurat::GetTissueCoordinates(visium.brain, scale = NULL, cols = c("imagerow", "imagecol")) 

# Spatial factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data_visium-brain", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
#> [1] 99.52835
```

Example 23 (unknown):
```unknown
updateCellChat
```

Example 24 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  Astro, L2/3 IT, L4, L5 IT, L6 IT, L6 CT, L6b, Oligo
cellchat
#> An object of class CellChat created from a single dataset 
#>  16019 genes.
#>  1073 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                    x_cent y_cent
#> AAACAGAGCGACTCCT-1   3164   7950
#> AAACCGGGTAGGTACC-1   6517   3407
#> AAACCGTTCGTCCAGG-1   7715   4371
#> AAACTCGTGATATAAG-1   4242   9258
#> AAAGGGATGTAGCAAG-1   4362   5747
#> AAATAACCATACGGGA-1   3164   7537
```

Example 25 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  Astro, L2/3 IT, L4, L5 IT, L6 IT, L6 CT, L6b, Oligo
cellchat
#> An object of class CellChat created from a single dataset 
#>  16019 genes.
#>  1073 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                    x_cent y_cent
#> AAACAGAGCGACTCCT-1   3164   7950
#> AAACCGGGTAGGTACC-1   6517   3407
#> AAACCGTTCGTCCAGG-1   7715   4371
#> AAACTCGTGATATAAG-1   4242   9258
#> AAAGGGATGTAGCAAG-1   4362   5747
#> AAATAACCATACGGGA-1   3164   7537
```

Example 26 (unknown):
```unknown
CellChatDB.human
```

Example 27 (unknown):
```unknown
CellChatDB.mouse
```

Example 28 (r):
```r
CellChatDB <- CellChatDB.mouse # use CellChatDB.human if running on human data
showDatabaseCategory(CellChatDB)
```

Example 29 (r):
```r
CellChatDB <- CellChatDB.mouse # use CellChatDB.human if running on human data
showDatabaseCategory(CellChatDB)
```

Example 30 (r):
```r
# Show the structure of the database
dplyr::glimpse(CellChatDB$interaction)
#> Rows: 3,379
#> Columns: 28
#> $ interaction_name         <chr> "TGFB1_TGFBR1_TGFBR2", "TGFB2_TGFBR1_TGFBR2",…
#> $ pathway_name             <chr> "TGFb", "TGFb", "TGFb", "TGFb", "TGFb", "TGFb…
#> $ ligand                   <chr> "Tgfb1", "Tgfb2", "Tgfb3", "Tgfb1", "Tgfb1", …
#> $ receptor                 <chr> "TGFbR1_R2", "TGFbR1_R2", "TGFbR1_R2", "ACVR1…
#> $ agonist                  <chr> "TGFb agonist", "TGFb agonist", "TGFb agonist…
#> $ antagonist               <chr> "TGFb antagonist", "TGFb antagonist", "TGFb a…
#> $ co_A_receptor            <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ co_I_receptor            <chr> "TGFb inhibition receptor", "TGFb inhibition …
#> $ evidence                 <chr> "KEGG: mmu04350", "KEGG: mmu04350", "KEGG: mm…
#> $ annotation               <chr> "Secreted Signaling", "Secreted Signaling", "…
#> $ interaction_name_2       <chr> "Tgfb1 - (Tgfbr1+Tgfbr2)", "Tgfb2  - (Tgfbr1+…
#> $ is_neurotransmitter      <lgl> FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FAL…
#> $ ligand.symbol            <chr> "Tgfb1", "Tgfb2", "Tgfb3", "Tgfb1", "Tgfb1", …
#> $ ligand.family            <chr> "TGF-beta", "TGF-beta", "TGF-beta", "TGF-beta…
#> $ ligand.location          <chr> "Extracellular matrix, Secreted, Extracellula…
#> $ ligand.keyword           <chr> "Disease variant, Signal, Reference proteome,…
#> $ ligand.secreted_type     <chr> "growth factor", "growth factor", "cytokine;g…
#> $ ligand.transmembrane     <lgl> FALSE, FALSE, TRUE, FALSE, FALSE, FALSE, FALS…
#> $ receptor.symbol          <chr> "Tgfbr1, Tgfbr2", "Tgfbr1, Tgfbr2", "Tgfbr1, …
#> $ receptor.family          <chr> "Protein kinase superfamily, TKL Ser/Thr prot…
#> $ receptor.location        <chr> "Cell membrane, Secreted, Membrane raft, Cell…
#> $ receptor.keyword         <chr> "Membrane, Secreted, Disulfide bond, Kinase, …
#> $ receptor.surfaceome_main <chr> "Receptors", "Receptors", "Receptors", "Recep…
#> $ receptor.surfaceome_sub  <chr> "Act.TGFB;Kinase", "Act.TGFB;Kinase", "Act.TG…
#> $ receptor.adhesome        <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ receptor.secreted_type   <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ receptor.transmembrane   <lgl> TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRU…
#> $ version                  <chr> "CellChatDB v1", "CellChatDB v1", "CellChatDB…

# use a subset of CellChatDB for cell-cell communication analysis
CellChatDB.use <- subsetDB(CellChatDB, search = "Secreted Signaling", key = "annotation") # use Secreted Signaling

# Only uses the Secreted Signaling from CellChatDB v1
#  CellChatDB.use <- subsetDB(CellChatDB, search = list(c("Secreted Signaling"), c("CellChatDB v1")), key = c("annotation", "version"))

# use all CellChatDB except for "Non-protein Signaling" for cell-cell communication analysis
# CellChatDB.use <- subsetDB(CellChatDB)


# use all CellChatDB for cell-cell communication analysis
# CellChatDB.use <- CellChatDB # simply use the default CellChatDB. We do not suggest to use it in this way because CellChatDB v2 includes "Non-protein Signaling" (i.e., metabolic and synaptic signaling) that can be only estimated from gene expression data. 

# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 31 (r):
```r
# Show the structure of the database
dplyr::glimpse(CellChatDB$interaction)
#> Rows: 3,379
#> Columns: 28
#> $ interaction_name         <chr> "TGFB1_TGFBR1_TGFBR2", "TGFB2_TGFBR1_TGFBR2",…
#> $ pathway_name             <chr> "TGFb", "TGFb", "TGFb", "TGFb", "TGFb", "TGFb…
#> $ ligand                   <chr> "Tgfb1", "Tgfb2", "Tgfb3", "Tgfb1", "Tgfb1", …
#> $ receptor                 <chr> "TGFbR1_R2", "TGFbR1_R2", "TGFbR1_R2", "ACVR1…
#> $ agonist                  <chr> "TGFb agonist", "TGFb agonist", "TGFb agonist…
#> $ antagonist               <chr> "TGFb antagonist", "TGFb antagonist", "TGFb a…
#> $ co_A_receptor            <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ co_I_receptor            <chr> "TGFb inhibition receptor", "TGFb inhibition …
#> $ evidence                 <chr> "KEGG: mmu04350", "KEGG: mmu04350", "KEGG: mm…
#> $ annotation               <chr> "Secreted Signaling", "Secreted Signaling", "…
#> $ interaction_name_2       <chr> "Tgfb1 - (Tgfbr1+Tgfbr2)", "Tgfb2  - (Tgfbr1+…
#> $ is_neurotransmitter      <lgl> FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FAL…
#> $ ligand.symbol            <chr> "Tgfb1", "Tgfb2", "Tgfb3", "Tgfb1", "Tgfb1", …
#> $ ligand.family            <chr> "TGF-beta", "TGF-beta", "TGF-beta", "TGF-beta…
#> $ ligand.location          <chr> "Extracellular matrix, Secreted, Extracellula…
#> $ ligand.keyword           <chr> "Disease variant, Signal, Reference proteome,…
#> $ ligand.secreted_type     <chr> "growth factor", "growth factor", "cytokine;g…
#> $ ligand.transmembrane     <lgl> FALSE, FALSE, TRUE, FALSE, FALSE, FALSE, FALS…
#> $ receptor.symbol          <chr> "Tgfbr1, Tgfbr2", "Tgfbr1, Tgfbr2", "Tgfbr1, …
#> $ receptor.family          <chr> "Protein kinase superfamily, TKL Ser/Thr prot…
#> $ receptor.location        <chr> "Cell membrane, Secreted, Membrane raft, Cell…
#> $ receptor.keyword         <chr> "Membrane, Secreted, Disulfide bond, Kinase, …
#> $ receptor.surfaceome_main <chr> "Receptors", "Receptors", "Receptors", "Recep…
#> $ receptor.surfaceome_sub  <chr> "Act.TGFB;Kinase", "Act.TGFB;Kinase", "Act.TG…
#> $ receptor.adhesome        <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ receptor.secreted_type   <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ receptor.transmembrane   <lgl> TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRU…
#> $ version                  <chr> "CellChatDB v1", "CellChatDB v1", "CellChatDB…

# use a subset of CellChatDB for cell-cell communication analysis
CellChatDB.use <- subsetDB(CellChatDB, search = "Secreted Signaling", key = "annotation") # use Secreted Signaling

# Only uses the Secreted Signaling from CellChatDB v1
#  CellChatDB.use <- subsetDB(CellChatDB, search = list(c("Secreted Signaling"), c("CellChatDB v1")), key = c("annotation", "version"))

# use all CellChatDB except for "Non-protein Signaling" for cell-cell communication analysis
# CellChatDB.use <- subsetDB(CellChatDB)


# use all CellChatDB for cell-cell communication analysis
# CellChatDB.use <- CellChatDB # simply use the default CellChatDB. We do not suggest to use it in this way because CellChatDB v2 includes "Non-protein Signaling" (i.e., metabolic and synaptic signaling) that can be only estimated from gene expression data. 

# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 32 (unknown):
```unknown
object@data.signaling
```

Example 33 (unknown):
```unknown
projectData
```

Example 34 (unknown):
```unknown
computeCommunProb
```

Example 35 (unknown):
```unknown
raw.use = FALSE
```

Example 36 (unknown):
```unknown
computeCommunProb
```

Example 37 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat, variable.both = F)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 648
 
# project gene expression data onto PPI (Optional: when running it, USER should set `raw.use = FALSE` in the function `computeCommunProb()` in order to use the projected data)
# cellchat <- projectData(cellchat, PPI.mouse)
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 18.24813
```

Example 38 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat, variable.both = F)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 648
 
# project gene expression data onto PPI (Optional: when running it, USER should set `raw.use = FALSE` in the function `computeCommunProb()` in order to use the projected data)
# cellchat <- projectData(cellchat, PPI.mouse)
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 18.24813
```

Example 39 (unknown):
```unknown
computeCommunProb
```

Example 40 (unknown):
```unknown
type = "truncatedMean"
```

Example 41 (unknown):
```unknown
computeAveExpr
```

Example 42 (unknown):
```unknown
computeAveExpr(cellchat, features = c("CXCL12","CXCR4"), type =  "truncatedMean", trim = 0.1)
```

Example 43 (unknown):
```unknown
truncatedMean
```

Example 44 (unknown):
```unknown
computeCommunProb
```

Example 45 (unknown):
```unknown
truncatedMean
```

Example 46 (unknown):
```unknown
scale.distance
```

Example 47 (unknown):
```unknown
?computeCommunProb
```

Example 48 (unknown):
```unknown
contact.range
```

Example 49 (unknown):
```unknown
contact.dependent = TRUE
```

Example 50 (unknown):
```unknown
contact.range = 10
```

Example 51 (unknown):
```unknown
contact.range = 100
```

Example 52 (unknown):
```unknown
Cell-Cell Contact
```

Example 53 (unknown):
```unknown
contact.dependent = FALSE
```

Example 54 (unknown):
```unknown
contact.range = NULL
```

Example 55 (r):
```r
ptm = Sys.time()

cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1,
                              distance.use = TRUE, interaction.range = 250, scale.distance = 0.01,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data using distances as constraints of the computed communication probability <<< [2024-02-22 10:39:52.098053]"
#> Molecules of the input L-R pairs are diffusible. Run CellChat in a diffusion manner based on the `interaction.range`.
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2024-02-22 10:54:30.589965]"
```

Example 56 (r):
```r
ptm = Sys.time()

cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1,
                              distance.use = TRUE, interaction.range = 250, scale.distance = 0.01,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data using distances as constraints of the computed communication probability <<< [2024-02-22 10:39:52.098053]"
#> Molecules of the input L-R pairs are diffusible. Run CellChat in a diffusion manner based on the `interaction.range`.
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2024-02-22 10:54:30.589965]"
```

Example 57 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
```

Example 58 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
```

Example 59 (unknown):
```unknown
subsetCommunication
```

Example 60 (unknown):
```unknown
df.net <- subsetCommunication(cellchat)
```

Example 61 (unknown):
```unknown
slot.name = "netP"
```

Example 62 (unknown):
```unknown
df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5))
```

Example 63 (unknown):
```unknown
df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb"))
```

Example 64 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 65 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 66 (unknown):
```unknown
sources.use
```

Example 67 (unknown):
```unknown
targets.use
```

Example 68 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 879.9437
```

Example 69 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 879.9437
```

Example 70 (r):
```r
ptm = Sys.time()

groupSize <- as.numeric(table(cellchat@idents))
par(mfrow = c(1,2), xpd=TRUE)
netVisual_circle(cellchat@net$count, vertex.weight = rowSums(cellchat@net$count), weight.scale = T, label.edge= F, title.name = "Number of interactions")
netVisual_circle(cellchat@net$weight, vertex.weight = rowSums(cellchat@net$weight), weight.scale = T, label.edge= F, title.name = "Interaction weights/strength")
```

Example 71 (r):
```r
ptm = Sys.time()

groupSize <- as.numeric(table(cellchat@idents))
par(mfrow = c(1,2), xpd=TRUE)
netVisual_circle(cellchat@net$count, vertex.weight = rowSums(cellchat@net$count), weight.scale = T, label.edge= F, title.name = "Number of interactions")
netVisual_circle(cellchat@net$weight, vertex.weight = rowSums(cellchat@net$weight), weight.scale = T, label.edge= F, title.name = "Interaction weights/strength")
```

Example 72 (r):
```r
netVisual_heatmap(cellchat, measure = "count", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 73 (r):
```r
netVisual_heatmap(cellchat, measure = "count", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 74 (r):
```r
netVisual_heatmap(cellchat, measure = "weight", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 75 (r):
```r
netVisual_heatmap(cellchat, measure = "weight", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 76 (unknown):
```unknown
circle plot
```

Example 77 (unknown):
```unknown
spatial plot
```

Example 78 (unknown):
```unknown
netVisual_aggregate
```

Example 79 (unknown):
```unknown
netVisual_individual
```

Example 80 (unknown):
```unknown
cellchat@netP$pathways
```

Example 81 (r):
```r
pathways.show <- c("IGF") 
# Circle plot
par(mfrow=c(1,1), xpd = TRUE) # `xpd = TRUE` should be added to show the title
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "circle")
```

Example 82 (r):
```r
pathways.show <- c("IGF") 
# Circle plot
par(mfrow=c(1,1), xpd = TRUE) # `xpd = TRUE` should be added to show the title
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "circle")
```

Example 83 (r):
```r
# Spatial plot
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "spatial", edge.width.max = 2, vertex.size.max = 1, alpha.image = 0.2, vertex.label.cex = 3.5)
```

Example 84 (r):
```r
# Spatial plot
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "spatial", edge.width.max = 2, vertex.size.max = 1, alpha.image = 0.2, vertex.label.cex = 3.5)
```

Example 85 (r):
```r
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 1.59349
```

Example 86 (r):
```r
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 1.59349
```

Example 87 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 8, height = 2.5, font.size = 10)
```

Example 88 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 8, height = 2.5, font.size = 10)
```

Example 89 (r):
```r
# USER can show this information on the spatial transcriptomics when visualizing a signaling network, e.g., bigger circle indicates larger incoming signaling
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "spatial", edge.width.max = 2, alpha.image = 0.2, vertex.weight = "incoming", vertex.size.max = 4, vertex.label.cex = 3.5)
```

Example 90 (r):
```r
# USER can show this information on the spatial transcriptomics when visualizing a signaling network, e.g., bigger circle indicates larger incoming signaling
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "spatial", edge.width.max = 2, alpha.image = 0.2, vertex.weight = "incoming", vertex.size.max = 4, vertex.label.cex = 3.5)
```

Example 91 (r):
```r
# Take an input of a few genes
spatialFeaturePlot(cellchat, features = c("Igf1","Igf1r"), point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 92 (r):
```r
# Take an input of a few genes
spatialFeaturePlot(cellchat, features = c("Igf1","Igf1r"), point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 93 (r):
```r
# Take an input of a ligand-receptor pair
spatialFeaturePlot(cellchat, pairLR.use = "IGF1_IGF1R", point.size = 0.5, do.binary = FALSE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
#> Applying a cutoff of  0.05 to the values...
```

Example 94 (r):
```r
# Take an input of a ligand-receptor pair
spatialFeaturePlot(cellchat, pairLR.use = "IGF1_IGF1R", point.size = 0.5, do.binary = FALSE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
#> Applying a cutoff of  0.05 to the values...
```

Example 95 (r):
```r
# Take an input of a ligand-receptor pair and show expression in binary
spatialFeaturePlot(cellchat, pairLR.use = "IGF1_IGF1R", point.size = 1, do.binary = TRUE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 96 (r):
```r
# Take an input of a ligand-receptor pair and show expression in binary
spatialFeaturePlot(cellchat, pairLR.use = "IGF1_IGF1R", point.size = 1, do.binary = TRUE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 97 (r):
```r
saveRDS(cellchat, file = "cellchat_visium_mouse_cortex.rds")
```

Example 98 (r):
```r
saveRDS(cellchat, file = "cellchat_visium_mouse_cortex.rds")
```

Example 99 (r):
```r
runCellChatApp(cellchat)
```

Example 100 (r):
```r
runCellChatApp(cellchat)
```

Example 101 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#>  [1] Seurat_5.0.1        SeuratObject_5.0.1  sp_2.1-0           
#>  [4] patchwork_1.1.3     CellChat_2.1.2      Biobase_2.60.0     
#>  [7] BiocGenerics_0.46.0 ggplot2_3.4.3       igraph_1.5.1       
#> [10] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] RcppAnnoy_0.0.21       splines_4.3.1          later_1.3.1           
#>   [4] tibble_3.2.1           polyclip_1.10-4        ggnetwork_0.5.12      
#>   [7] fastDummies_1.7.3      lifecycle_1.0.3        rstatix_0.7.2.999     
#>  [10] doParallel_1.0.17      globals_0.16.2         lattice_0.21-8        
#>  [13] MASS_7.3-60            backports_1.4.1        magrittr_2.0.3        
#>  [16] plotly_4.10.2          sass_0.4.7             rmarkdown_2.24        
#>  [19] jquerylib_0.1.4        yaml_2.3.7             httpuv_1.6.11         
#>  [22] NMF_0.26               sctransform_0.4.1      spam_2.9-1            
#>  [25] spatstat.sparse_3.0-2  reticulate_1.31        cowplot_1.1.1         
#>  [28] pbapply_1.7-2          RColorBrewer_1.1-3     abind_1.4-5           
#>  [31] Rtsne_0.16             purrr_1.0.2            presto_1.0.0          
#>  [34] circlize_0.4.16        IRanges_2.34.1         S4Vectors_0.38.1      
#>  [37] ggrepel_0.9.3          irlba_2.3.5.1          listenv_0.9.0         
#>  [40] spatstat.utils_3.0-3   goftest_1.2-3          RSpectra_0.16-1       
#>  [43] spatstat.random_3.1-5  fitdistrplus_1.1-11    parallelly_1.36.0     
#>  [46] svglite_2.1.1          leiden_0.4.3           codetools_0.2-19      
#>  [49] tidyselect_1.2.0       shape_1.4.6            farver_2.1.1          
#>  [52] matrixStats_1.0.0      stats4_4.3.1           spatstat.explore_3.2-1
#>  [55] jsonlite_1.8.7         GetoptLong_1.0.5       BiocNeighbors_1.18.0  
#>  [58] ellipsis_0.3.2         progressr_0.14.0       ggridges_0.5.4        
#>  [61] ggalluvial_0.12.5      survival_3.5-7         iterators_1.0.14      
#>  [64] systemfonts_1.0.4      foreach_1.5.2          tools_4.3.1           
#>  [67] sna_2.7-1              ica_1.0-3              Rcpp_1.0.11           
#>  [70] glue_1.6.2             gridExtra_2.3          xfun_0.40             
#>  [73] withr_2.5.0            BiocManager_1.30.22    fastmap_1.1.1         
#>  [76] fansi_1.0.4            digest_0.6.33          R6_2.5.1              
#>  [79] mime_0.12              colorspace_2.1-0       scattermore_1.2       
#>  [82] tensor_1.5             spatstat.data_3.0-1    utf8_1.2.3            
#>  [85] tidyr_1.3.0            generics_0.1.3         data.table_1.14.9     
#>  [88] FNN_1.1.3.2            httr_1.4.7             htmlwidgets_1.6.2     
#>  [91] uwot_0.1.16            pkgconfig_2.0.3        gtable_0.3.4          
#>  [94] registry_0.5-1         ComplexHeatmap_2.15.4  lmtest_0.9-40         
#>  [97] htmltools_0.5.6        carData_3.0-5          dotCall64_1.0-2       
#> [100] clue_0.3-64            scales_1.2.1           tidyverse_2.0.0       
#> [103] png_0.1-8              knitr_1.43             rstudioapi_0.15.0     
#> [106] reshape2_1.4.4         rjson_0.2.21           nlme_3.1-163          
#> [109] coda_0.19-4            statnet.common_4.9.0   cachem_1.0.8          
#> [112] zoo_1.8-12             GlobalOptions_0.1.2    stringr_1.5.0         
#> [115] KernSmooth_2.23-22     parallel_4.3.1         miniUI_0.1.1.1        
#> [118] pillar_1.9.0           grid_4.3.1             vctrs_0.6.3           
#> [121] RANN_2.6.1             promises_1.2.1         ggpubr_0.6.0          
#> [124] car_3.1-2              xtable_1.8-4           cluster_2.1.4         
#> [127] evaluate_0.21          magick_2.8.1           cli_3.6.1             
#> [130] compiler_4.3.1         rlang_1.1.1            crayon_1.5.2          
#> [133] rngtools_1.5.2         future.apply_1.11.0    ggsignif_0.6.4        
#> [136] labeling_0.4.3         plyr_1.8.8             stringi_1.7.12        
#> [139] deldir_1.0-9           viridisLite_0.4.2      network_1.18.1        
#> [142] gridBase_0.4-7         BiocParallel_1.34.2    munsell_0.5.0         
#> [145] lazyeval_0.2.2         spatstat.geom_3.2-4    Matrix_1.6-5          
#> [148] RcppHNSW_0.5.0         future_1.33.0          shiny_1.7.5           
#> [151] highr_0.10             ROCR_1.0-11            broom_1.0.5           
#> [154] bslib_0.5.1
```

Example 102 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#>  [1] Seurat_5.0.1        SeuratObject_5.0.1  sp_2.1-0           
#>  [4] patchwork_1.1.3     CellChat_2.1.2      Biobase_2.60.0     
#>  [7] BiocGenerics_0.46.0 ggplot2_3.4.3       igraph_1.5.1       
#> [10] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] RcppAnnoy_0.0.21       splines_4.3.1          later_1.3.1           
#>   [4] tibble_3.2.1           polyclip_1.10-4        ggnetwork_0.5.12      
#>   [7] fastDummies_1.7.3      lifecycle_1.0.3        rstatix_0.7.2.999     
#>  [10] doParallel_1.0.17      globals_0.16.2         lattice_0.21-8        
#>  [13] MASS_7.3-60            backports_1.4.1        magrittr_2.0.3        
#>  [16] plotly_4.10.2          sass_0.4.7             rmarkdown_2.24        
#>  [19] jquerylib_0.1.4        yaml_2.3.7             httpuv_1.6.11         
#>  [22] NMF_0.26               sctransform_0.4.1      spam_2.9-1            
#>  [25] spatstat.sparse_3.0-2  reticulate_1.31        cowplot_1.1.1         
#>  [28] pbapply_1.7-2          RColorBrewer_1.1-3     abind_1.4-5           
#>  [31] Rtsne_0.16             purrr_1.0.2            presto_1.0.0          
#>  [34] circlize_0.4.16        IRanges_2.34.1         S4Vectors_0.38.1      
#>  [37] ggrepel_0.9.3          irlba_2.3.5.1          listenv_0.9.0         
#>  [40] spatstat.utils_3.0-3   goftest_1.2-3          RSpectra_0.16-1       
#>  [43] spatstat.random_3.1-5  fitdistrplus_1.1-11    parallelly_1.36.0     
#>  [46] svglite_2.1.1          leiden_0.4.3           codetools_0.2-19      
#>  [49] tidyselect_1.2.0       shape_1.4.6            farver_2.1.1          
#>  [52] matrixStats_1.0.0      stats4_4.3.1           spatstat.explore_3.2-1
#>  [55] jsonlite_1.8.7         GetoptLong_1.0.5       BiocNeighbors_1.18.0  
#>  [58] ellipsis_0.3.2         progressr_0.14.0       ggridges_0.5.4        
#>  [61] ggalluvial_0.12.5      survival_3.5-7         iterators_1.0.14      
#>  [64] systemfonts_1.0.4      foreach_1.5.2          tools_4.3.1           
#>  [67] sna_2.7-1              ica_1.0-3              Rcpp_1.0.11           
#>  [70] glue_1.6.2             gridExtra_2.3          xfun_0.40             
#>  [73] withr_2.5.0            BiocManager_1.30.22    fastmap_1.1.1         
#>  [76] fansi_1.0.4            digest_0.6.33          R6_2.5.1              
#>  [79] mime_0.12              colorspace_2.1-0       scattermore_1.2       
#>  [82] tensor_1.5             spatstat.data_3.0-1    utf8_1.2.3            
#>  [85] tidyr_1.3.0            generics_0.1.3         data.table_1.14.9     
#>  [88] FNN_1.1.3.2            httr_1.4.7             htmlwidgets_1.6.2     
#>  [91] uwot_0.1.16            pkgconfig_2.0.3        gtable_0.3.4          
#>  [94] registry_0.5-1         ComplexHeatmap_2.15.4  lmtest_0.9-40         
#>  [97] htmltools_0.5.6        carData_3.0-5          dotCall64_1.0-2       
#> [100] clue_0.3-64            scales_1.2.1           tidyverse_2.0.0       
#> [103] png_0.1-8              knitr_1.43             rstudioapi_0.15.0     
#> [106] reshape2_1.4.4         rjson_0.2.21           nlme_3.1-163          
#> [109] coda_0.19-4            statnet.common_4.9.0   cachem_1.0.8          
#> [112] zoo_1.8-12             GlobalOptions_0.1.2    stringr_1.5.0         
#> [115] KernSmooth_2.23-22     parallel_4.3.1         miniUI_0.1.1.1        
#> [118] pillar_1.9.0           grid_4.3.1             vctrs_0.6.3           
#> [121] RANN_2.6.1             promises_1.2.1         ggpubr_0.6.0          
#> [124] car_3.1-2              xtable_1.8-4           cluster_2.1.4         
#> [127] evaluate_0.21          magick_2.8.1           cli_3.6.1             
#> [130] compiler_4.3.1         rlang_1.1.1            crayon_1.5.2          
#> [133] rngtools_1.5.2         future.apply_1.11.0    ggsignif_0.6.4        
#> [136] labeling_0.4.3         plyr_1.8.8             stringi_1.7.12        
#> [139] deldir_1.0-9           viridisLite_0.4.2      network_1.18.1        
#> [142] gridBase_0.4-7         BiocParallel_1.34.2    munsell_0.5.0         
#> [145] lazyeval_0.2.2         spatstat.geom_3.2-4    Matrix_1.6-5          
#> [148] RcppHNSW_0.5.0         future_1.33.0          shiny_1.7.5           
#> [151] highr_0.10             ROCR_1.0-11            broom_1.0.5           
#> [154] bslib_0.5.1
```

---

## CellChat analysis of multiple spatial transcriptomics datasets

**URL:** http://127.0.0.1:9160/notebooks_html/CellChat_analysis_of_multiple_spatial_transcriptomics_datasets.html

**Contents:**
- CellChat analysis of multiple spatial transcriptomics datasets
    - Suoqin Jin
    - 22 February, 2024
- Load the required libraries
- Part I: Data input & processing and initialization of CellChat object
- Load data
- Create a CellChat object
- Set the ligand-receptor interaction database
- Preprocessing the expression data for cell-cell communication analysis
- Part II: Inference of cell-cell communication network
- Compute the communication probability and infer cellular communication network
- Infer the cell-cell communication at a signaling pathway level
- Calculate the aggregated cell-cell communication network
- Part III: Visualization of cell-cell communication network
  - Compute the contribution of each ligand-receptor pair to the overall signaling pathway
- Part V: Save the CellChat object

This vignette outlines the steps of inference, analysis and visualization of cell-cell communication network for multiple spatial transcriptomics datasets using CellChat. We showcase CellChat’s application to multiple spatial transcriptomics datasets by applying it to two replicates from human spatial intestine datasets, which were downloaded from https://simmonslab.shinyapps.io/FetalAtlasDataPortal/.

Below we briefly describe the key steps of applying CellChat to multiple spatial transcriptomics datasets. Please check the vignette of applying CellChat to an individual spatially resolved transcriptomics dataset for detailed descriptions of the methods and steps, and check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed descriptions of applying CellChat to different types of spatial transcriptomics data.

NB: If USERS load previously calculated CellChat object (version < 2.1.0), please update the object via updateCellChat

To infer the cell state-specific communications, we identify over-expressed ligands or receptors in one cell group and then identify over-expressed ligand-receptor interactions if either ligand or receptor is over-expressed.

Users can filter out the cell-cell communication if there are only few cells in certain cell groups. By default, the minimum number of cells required in each cell group for cell-cell communication is 10.

CellChat computes the communication probability on signaling pathway level by summarizing the communication probabilities of all ligands-receptors interactions associated with each signaling pathway.

NB: The inferred intercellular communication network of each ligand-receptor pair and each signaling pathway is stored in the slot ‘net’ and ‘netP’, respectively.

We can calculate the aggregated cell-cell communication network by counting the number of links or summarizing the communication probability.

We can also visualize the aggregated cell-cell communication network. For example, showing the number of interactions or the total interaction strength (weights) between any two cell groups using circle plot or heatmap plot.

Upon infering the cell-cell communication network, CellChat provides various functionality for further data exploration, analysis, and visualization. Here we only showcase the circle plot and the new spatial plot.

Visualization of cell-cell communication at different levels: One can visualize the inferred communication network of signaling pathways using netVisual_aggregate, and visualize the inferred communication networks of individual L-R pairs associated with that signaling pathway using netVisual_individual.

Here we take input of one signaling pathway as an example. All the signaling pathways showing significant communications can be accessed by cellchat@netP$pathways.

Compute and visualize the network centrality scores:

When visualizing gene expression distribution on tissue using spatialFeaturePlot, users also need to provide the sample.use as an input.

NB: Upon infering the intercellular communication network from spatial transcriptomics data, CellChat’s various functionality can be used for further data exploration, analysis, and visualization. Please check other functionalities in the basic tutorial of CellChat and comparison analysis across different conditions

**Examples:**

Example 1 (r):
```r
ptm = Sys.time()
library(CellChat)
library(patchwork)
```

Example 2 (r):
```r
ptm = Sys.time()
library(CellChat)
library(patchwork)
```

Example 3 (r):
```r
# Here we load two Seurat objects of two replicates from 10X Visium human intestine dataset
library(Seurat)
#> Loading required package: SeuratObject
#> Loading required package: sp
#> The legacy packages maptools, rgdal, and rgeos, underpinning the sp package,
#> which was just loaded, were retired in October 2023.
#> Please refer to R-spatial evolution reports for details, especially
#> https://r-spatial.org/r/2023/05/15/evolution4.html.
#> It may be desirable to make the sf package available;
#> package maintainers should consider adding sf to Suggests:.
#> 'SeuratObject' was built with package 'Matrix' 1.6.3 but the current
#> version is 1.6.5; it is recomended that you reinstall 'SeuratObject' as
#> the ABI for 'Matrix' may have changed
#> 
#> Attaching package: 'SeuratObject'
#> The following object is masked from 'package:BiocGenerics':
#> 
#>     intersect
#> The following object is masked from 'package:base':
#> 
#>     intersect
#> 
#> Attaching package: 'Seurat'
#> The following object is masked from 'package:igraph':
#> 
#>     components
seu1 <- readRDS("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/Spatial_A1_adult_with_predictions.RDS")
seu1
#> An object of class Seurat 
#> 16005 features across 2649 samples within 4 assays 
#> Active assay: SCT (15882 features, 3000 variable features)
#>  3 layers present: counts, data, scale.data
#>  3 other assays present: Spatial, fetal.predictions, adult.predictions
#>  2 dimensional reductions calculated: pca, umap
#>  1 image present: slice1
seu2 <- readRDS("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/Spatial_A2_adult_with_predictions.RDS")
seu2
#> An object of class Seurat 
#> 50173 features across 2316 samples within 4 assays 
#> Active assay: SCT (16514 features, 3000 variable features)
#>  3 layers present: counts, data, scale.data
#>  3 other assays present: Spatial, fetal.predictions, adult.predictions
#>  2 dimensional reductions calculated: pca, umap
#>  1 image present: slice1

# assign label to each spot based on the maximum predicted probabilities
assignLabels <- function(object, prediction = "predictions") {
  pred <- object[[prediction]]@data
  pred <- pred[1:(nrow(pred)-1), ]
  # label each spot based on the maximum prediction probability
  labels = rownames(pred)[apply(pred, 2, which.max)]
  names(labels) <- colnames(pred)
  object$labels <- factor(labels)
  Idents(object) <- "labels"
  return(object)
}
seu1 <- assignLabels(seu1, prediction = "adult.predictions")
seu2 <- assignLabels(seu2, prediction = "adult.predictions")

# show the image and annotated spots
color.use <- scPalette(nlevels(seu1)); names(color.use) <- levels(seu1)
p1 <- Seurat::SpatialDimPlot(seu1, label = F, label.size = 3, cols = color.use)
color.use <- scPalette(nlevels(seu2)); names(color.use) <- levels(seu2)
p2 <- Seurat::SpatialDimPlot(seu2, label = F, label.size = 3, cols = color.use) + NoLegend()
p1 + p2
```

Example 4 (r):
```r
# Here we load two Seurat objects of two replicates from 10X Visium human intestine dataset
library(Seurat)
#> Loading required package: SeuratObject
#> Loading required package: sp
#> The legacy packages maptools, rgdal, and rgeos, underpinning the sp package,
#> which was just loaded, were retired in October 2023.
#> Please refer to R-spatial evolution reports for details, especially
#> https://r-spatial.org/r/2023/05/15/evolution4.html.
#> It may be desirable to make the sf package available;
#> package maintainers should consider adding sf to Suggests:.
#> 'SeuratObject' was built with package 'Matrix' 1.6.3 but the current
#> version is 1.6.5; it is recomended that you reinstall 'SeuratObject' as
#> the ABI for 'Matrix' may have changed
#> 
#> Attaching package: 'SeuratObject'
#> The following object is masked from 'package:BiocGenerics':
#> 
#>     intersect
#> The following object is masked from 'package:base':
#> 
#>     intersect
#> 
#> Attaching package: 'Seurat'
#> The following object is masked from 'package:igraph':
#> 
#>     components
seu1 <- readRDS("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/Spatial_A1_adult_with_predictions.RDS")
seu1
#> An object of class Seurat 
#> 16005 features across 2649 samples within 4 assays 
#> Active assay: SCT (15882 features, 3000 variable features)
#>  3 layers present: counts, data, scale.data
#>  3 other assays present: Spatial, fetal.predictions, adult.predictions
#>  2 dimensional reductions calculated: pca, umap
#>  1 image present: slice1
seu2 <- readRDS("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/Spatial_A2_adult_with_predictions.RDS")
seu2
#> An object of class Seurat 
#> 50173 features across 2316 samples within 4 assays 
#> Active assay: SCT (16514 features, 3000 variable features)
#>  3 layers present: counts, data, scale.data
#>  3 other assays present: Spatial, fetal.predictions, adult.predictions
#>  2 dimensional reductions calculated: pca, umap
#>  1 image present: slice1

# assign label to each spot based on the maximum predicted probabilities
assignLabels <- function(object, prediction = "predictions") {
  pred <- object[[prediction]]@data
  pred <- pred[1:(nrow(pred)-1), ]
  # label each spot based on the maximum prediction probability
  labels = rownames(pred)[apply(pred, 2, which.max)]
  names(labels) <- colnames(pred)
  object$labels <- factor(labels)
  Idents(object) <- "labels"
  return(object)
}
seu1 <- assignLabels(seu1, prediction = "adult.predictions")
seu2 <- assignLabels(seu2, prediction = "adult.predictions")

# show the image and annotated spots
color.use <- scPalette(nlevels(seu1)); names(color.use) <- levels(seu1)
p1 <- Seurat::SpatialDimPlot(seu1, label = F, label.size = 3, cols = color.use)
color.use <- scPalette(nlevels(seu2)); names(color.use) <- levels(seu2)
p2 <- Seurat::SpatialDimPlot(seu2, label = F, label.size = 3, cols = color.use) + NoLegend()
p1 + p2
```

Example 5 (r):
```r
# Prepare input data for CelChat analysis
data.input1 = Seurat::GetAssayData(seu1, slot = "data", assay = "SCT") # normalized data matrix
#> Warning: The `slot` argument of `GetAssayData()` is deprecated as of SeuratObject 5.0.0.
#> ℹ Please use the `layer` argument instead.
#> This warning is displayed once every 8 hours.
#> Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
#> generated.
data.input2 = Seurat::GetAssayData(seu2, slot = "data", assay = "SCT") 

genes.common <- intersect(rownames(data.input1), rownames(data.input2))
colnames(data.input1) <- paste0("A1_", colnames(data.input1))
colnames(data.input2) <- paste0("A2_", colnames(data.input2))
data.input <- cbind(data.input1[genes.common, ], data.input2[genes.common, ])

# define the meta data
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta1 = data.frame(labels = Idents(seu1), samples = "A1") # manually create a dataframe consisting of the cell labels
meta2 = data.frame(labels = Idents(seu2), samples = "A2") 

meta <- rbind(meta1, meta2)
rownames(meta) <- colnames(data.input)
# a factor level should be defined for the `meta$labels` and `meta$samples`
meta$labels <- factor(meta$labels, levels = levels(Idents(seu1)))
meta$samples <- factor(meta$samples, levels = c("A1", "A2"))
unique(meta$labels) # check the cell labels
#>  [1] Myofibroblasts        Cycling Cells         Undifferentiated     
#>  [4] Glial                 DC2                   B-Cells              
#>  [7] Goblets               T-Cells               Plasma Cells         
#> [10] Colonocytes           Crypt Top Colonocytes ILCs                 
#> [13] Mast Cells            BEST4+/OTOP2+ Cell    NK                   
#> [16] Endothelial 2         Enteroendocrines      Stromal 3            
#> [19] Stromal 1             Stromal 2             Pericytes            
#> [22] Endothelial 1         DC1                   Macrophages&Monocytes
#> [25] Stromal 4            
#> 25 Levels: B-Cells BEST4+/OTOP2+ Cell Colonocytes ... Undifferentiated
unique(meta$samples) # check the sample labels
#> [1] A1 A2
#> Levels: A1 A2

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs1 = Seurat::GetTissueCoordinates(seu1, scale = NULL, cols = c("imagerow", "imagecol")) 
spatial.locs2 = Seurat::GetTissueCoordinates(seu2, scale = NULL, cols = c("imagerow", "imagecol")) 
spatial.locs <- rbind(spatial.locs1, spatial.locs2)
rownames(spatial.locs) <- colnames(data.input)

# Scale factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors1 = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-intestinalA1", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor1 = spot.size/scalefactors1$spot_diameter_fullres
spatial.factors1 = data.frame(ratio = conversion.factor1, tol = spot.size/2)

scalefactors2 = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-intestinalA2", 'scalefactors_json.json'))
conversion.factor2 = spot.size/scalefactors2$spot_diameter_fullres
spatial.factors2 = data.frame(ratio = conversion.factor2, tol = spot.size/2)

spatial.factors <- rbind(spatial.factors1, spatial.factors2)
rownames(spatial.factors) <- c("A1", "A2")
```

Example 6 (r):
```r
# Prepare input data for CelChat analysis
data.input1 = Seurat::GetAssayData(seu1, slot = "data", assay = "SCT") # normalized data matrix
#> Warning: The `slot` argument of `GetAssayData()` is deprecated as of SeuratObject 5.0.0.
#> ℹ Please use the `layer` argument instead.
#> This warning is displayed once every 8 hours.
#> Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
#> generated.
data.input2 = Seurat::GetAssayData(seu2, slot = "data", assay = "SCT") 

genes.common <- intersect(rownames(data.input1), rownames(data.input2))
colnames(data.input1) <- paste0("A1_", colnames(data.input1))
colnames(data.input2) <- paste0("A2_", colnames(data.input2))
data.input <- cbind(data.input1[genes.common, ], data.input2[genes.common, ])

# define the meta data
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta1 = data.frame(labels = Idents(seu1), samples = "A1") # manually create a dataframe consisting of the cell labels
meta2 = data.frame(labels = Idents(seu2), samples = "A2") 

meta <- rbind(meta1, meta2)
rownames(meta) <- colnames(data.input)
# a factor level should be defined for the `meta$labels` and `meta$samples`
meta$labels <- factor(meta$labels, levels = levels(Idents(seu1)))
meta$samples <- factor(meta$samples, levels = c("A1", "A2"))
unique(meta$labels) # check the cell labels
#>  [1] Myofibroblasts        Cycling Cells         Undifferentiated     
#>  [4] Glial                 DC2                   B-Cells              
#>  [7] Goblets               T-Cells               Plasma Cells         
#> [10] Colonocytes           Crypt Top Colonocytes ILCs                 
#> [13] Mast Cells            BEST4+/OTOP2+ Cell    NK                   
#> [16] Endothelial 2         Enteroendocrines      Stromal 3            
#> [19] Stromal 1             Stromal 2             Pericytes            
#> [22] Endothelial 1         DC1                   Macrophages&Monocytes
#> [25] Stromal 4            
#> 25 Levels: B-Cells BEST4+/OTOP2+ Cell Colonocytes ... Undifferentiated
unique(meta$samples) # check the sample labels
#> [1] A1 A2
#> Levels: A1 A2

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs1 = Seurat::GetTissueCoordinates(seu1, scale = NULL, cols = c("imagerow", "imagecol")) 
spatial.locs2 = Seurat::GetTissueCoordinates(seu2, scale = NULL, cols = c("imagerow", "imagecol")) 
spatial.locs <- rbind(spatial.locs1, spatial.locs2)
rownames(spatial.locs) <- colnames(data.input)

# Scale factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors1 = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-intestinalA1", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor1 = spot.size/scalefactors1$spot_diameter_fullres
spatial.factors1 = data.frame(ratio = conversion.factor1, tol = spot.size/2)

scalefactors2 = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-intestinalA2", 'scalefactors_json.json'))
conversion.factor2 = spot.size/scalefactors2$spot_diameter_fullres
spatial.factors2 = data.frame(ratio = conversion.factor2, tol = spot.size/2)

spatial.factors <- rbind(spatial.factors1, spatial.factors2)
rownames(spatial.factors) <- c("A1", "A2")
```

Example 7 (unknown):
```unknown
updateCellChat
```

Example 8 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  B-Cells, BEST4+/OTOP2+ Cell, Colonocytes, Crypt Top Colonocytes, Cycling Cells, DC1, DC2, Endothelial 1, Endothelial 2, Enteroendocrines, Glial, Goblets, ILCs, Macrophages&Monocytes, Mast Cells, Myofibroblasts, NK, Pericytes, Plasma Cells, Stromal 1, Stromal 2, Stromal 3, Stromal 4, T-Cells, Undifferentiated
cellchat
#> An object of class CellChat created from a single dataset 
#>  15609 genes.
#>  4965 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                       x_cent y_cent
#> A1_AAACAAGTATCTCCCA-1   4372   5303
#> A1_AAACAGAGCGACTCCT-1   1753   4960
#> A1_AAACATTTCCCGGATT-1   5173   5097
#> A1_AAACCACTACACAGAT-1    949   5919
#> A1_AAACCCGAACGAAATC-1   4006   5846
#> A1_AAACCGGAAATGTTAA-1   4660   6225
```

Example 9 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  B-Cells, BEST4+/OTOP2+ Cell, Colonocytes, Crypt Top Colonocytes, Cycling Cells, DC1, DC2, Endothelial 1, Endothelial 2, Enteroendocrines, Glial, Goblets, ILCs, Macrophages&Monocytes, Mast Cells, Myofibroblasts, NK, Pericytes, Plasma Cells, Stromal 1, Stromal 2, Stromal 3, Stromal 4, T-Cells, Undifferentiated
cellchat
#> An object of class CellChat created from a single dataset 
#>  15609 genes.
#>  4965 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                       x_cent y_cent
#> A1_AAACAAGTATCTCCCA-1   4372   5303
#> A1_AAACAGAGCGACTCCT-1   1753   4960
#> A1_AAACATTTCCCGGATT-1   5173   5097
#> A1_AAACCACTACACAGAT-1    949   5919
#> A1_AAACCCGAACGAAATC-1   4006   5846
#> A1_AAACCGGAAATGTTAA-1   4660   6225
```

Example 10 (r):
```r
CellChatDB <- CellChatDB.human # use CellChatDB.human if running on human data

# use a subset of CellChatDB for cell-cell communication analysis
CellChatDB.use <- subsetDB(CellChatDB, search = "Secreted Signaling", key = "annotation") # use Secreted Signaling
# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 11 (r):
```r
CellChatDB <- CellChatDB.human # use CellChatDB.human if running on human data

# use a subset of CellChatDB for cell-cell communication analysis
CellChatDB.use <- subsetDB(CellChatDB, search = "Secreted Signaling", key = "annotation") # use Secreted Signaling
# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 12 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 422
 
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 20.40818
```

Example 13 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 422
 
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 20.40818
```

Example 14 (r):
```r
ptm = Sys.time()
cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1, 
                              distance.use = FALSE, interaction.range = 250, scale.distance = NULL,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data without distance values as constraints of the computed communication probability <<< [2024-02-22 12:06:15.985272]"
#> Molecules of the input L-R pairs are diffusible. Run CellChat in a diffusion manner based on the `interaction.range`.
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2024-02-22 12:09:10.370361]"
```

Example 15 (r):
```r
ptm = Sys.time()
cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1, 
                              distance.use = FALSE, interaction.range = 250, scale.distance = NULL,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data without distance values as constraints of the computed communication probability <<< [2024-02-22 12:06:15.985272]"
#> Molecules of the input L-R pairs are diffusible. Run CellChat in a diffusion manner based on the `interaction.range`.
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2024-02-22 12:09:10.370361]"
```

Example 16 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
#> The cell-cell communication related with the following cell groups are excluded due to the few number of cells:  Stromal 4 !     0.0% interactions are removed!
```

Example 17 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
#> The cell-cell communication related with the following cell groups are excluded due to the few number of cells:  Stromal 4 !     0.0% interactions are removed!
```

Example 18 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 19 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 20 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 188.3582
```

Example 21 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 188.3582
```

Example 22 (r):
```r
ptm = Sys.time()

groupSize <- as.numeric(table(cellchat@idents))
par(mfrow = c(1,2), xpd=TRUE)
netVisual_circle(cellchat@net$count, vertex.weight = rowSums(cellchat@net$count), weight.scale = T, label.edge= F, title.name = "Number of interactions")
netVisual_circle(cellchat@net$weight, vertex.weight = rowSums(cellchat@net$weight), weight.scale = T, label.edge= F, title.name = "Interaction weights/strength")
```

Example 23 (r):
```r
ptm = Sys.time()

groupSize <- as.numeric(table(cellchat@idents))
par(mfrow = c(1,2), xpd=TRUE)
netVisual_circle(cellchat@net$count, vertex.weight = rowSums(cellchat@net$count), weight.scale = T, label.edge= F, title.name = "Number of interactions")
netVisual_circle(cellchat@net$weight, vertex.weight = rowSums(cellchat@net$weight), weight.scale = T, label.edge= F, title.name = "Interaction weights/strength")
```

Example 24 (r):
```r
netVisual_heatmap(cellchat, measure = "count", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 25 (r):
```r
netVisual_heatmap(cellchat, measure = "count", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 26 (r):
```r
#netVisual_heatmap(cellchat, measure = "weight", color.heatmap = "Blues")
```

Example 27 (r):
```r
#netVisual_heatmap(cellchat, measure = "weight", color.heatmap = "Blues")
```

Example 28 (unknown):
```unknown
circle plot
```

Example 29 (unknown):
```unknown
spatial plot
```

Example 30 (unknown):
```unknown
netVisual_aggregate
```

Example 31 (unknown):
```unknown
netVisual_individual
```

Example 32 (unknown):
```unknown
cellchat@netP$pathways
```

Example 33 (r):
```r
pathways.show <- c("EGF") 
# Circle plot
par(mfrow=c(1,1), xpd=TRUE)
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "circle")
```

Example 34 (r):
```r
pathways.show <- c("EGF") 
# Circle plot
par(mfrow=c(1,1), xpd=TRUE)
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "circle")
```

Example 35 (r):
```r
# Spatial plot
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, sample.use = "A1", layout = "spatial", edge.width.max = 2, vertex.size.max = 1, alpha.image = 0.2, vertex.label.cex = 0)
```

Example 36 (r):
```r
# Spatial plot
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, sample.use = "A1", layout = "spatial", edge.width.max = 2, vertex.size.max = 1, alpha.image = 0.2, vertex.label.cex = 0)
```

Example 37 (r):
```r
# Setting `vertex.label.cex = 0` to hide the labels on the spatial plot
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 1.140493
```

Example 38 (r):
```r
# Setting `vertex.label.cex = 0` to hide the labels on the spatial plot
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 1.140493
```

Example 39 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 8, height = 2.5, font.size = 10)
```

Example 40 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 8, height = 2.5, font.size = 10)
```

Example 41 (r):
```r
# USER can show this information on the spatial transcriptomics when visualizing a signaling network, e.g., bigger circle indicates larger incoming signaling
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, sample.use = "A1", layout = "spatial", edge.width.max = 2, alpha.image = 0.2, vertex.weight = "incoming", vertex.size.max = 6, vertex.label.cex = 0)
```

Example 42 (r):
```r
# USER can show this information on the spatial transcriptomics when visualizing a signaling network, e.g., bigger circle indicates larger incoming signaling
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, sample.use = "A1", layout = "spatial", edge.width.max = 2, alpha.image = 0.2, vertex.weight = "incoming", vertex.size.max = 6, vertex.label.cex = 0)
```

Example 43 (r):
```r
netAnalysis_contribution(cellchat, signaling = pathways.show)
```

Example 44 (r):
```r
netAnalysis_contribution(cellchat, signaling = pathways.show)
```

Example 45 (unknown):
```unknown
spatialFeaturePlot
```

Example 46 (r):
```r
# Take an input of a few genes
spatialFeaturePlot(cellchat, features = c("AREG","EGFR"), sample.use = "A1", point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 47 (r):
```r
# Take an input of a few genes
spatialFeaturePlot(cellchat, features = c("AREG","EGFR"), sample.use = "A1", point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 48 (r):
```r
spatialFeaturePlot(cellchat, features = c("AREG","EGFR"), sample.use = "A2",point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 49 (r):
```r
spatialFeaturePlot(cellchat, features = c("AREG","EGFR"), sample.use = "A2",point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 50 (r):
```r
# Take an input of a ligand-receptor pair
spatialFeaturePlot(cellchat, pairLR.use = "AREG_EGFR", sample.use = "A1", point.size = 0.5, do.binary = FALSE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
#> Applying a cutoff of  0.05 to the values...
```

Example 51 (r):
```r
# Take an input of a ligand-receptor pair
spatialFeaturePlot(cellchat, pairLR.use = "AREG_EGFR", sample.use = "A1", point.size = 0.5, do.binary = FALSE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
#> Applying a cutoff of  0.05 to the values...
```

Example 52 (r):
```r
# Take an input of a ligand-receptor pair and show expression in binary
spatialFeaturePlot(cellchat, pairLR.use = "AREG_EGFR", sample.use = "A1", point.size = 1.5, do.binary = TRUE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 53 (r):
```r
# Take an input of a ligand-receptor pair and show expression in binary
spatialFeaturePlot(cellchat, pairLR.use = "AREG_EGFR", sample.use = "A1", point.size = 1.5, do.binary = TRUE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 54 (r):
```r
saveRDS(cellchat, file = "cellchat_human_intestine_ReplicatesA1A2.rds")
```

Example 55 (r):
```r
saveRDS(cellchat, file = "cellchat_human_intestine_ReplicatesA1A2.rds")
```

Example 56 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#>  [1] Seurat_5.0.1        SeuratObject_5.0.1  sp_2.1-0           
#>  [4] patchwork_1.1.3     CellChat_2.1.2      Biobase_2.60.0     
#>  [7] BiocGenerics_0.46.0 ggplot2_3.4.3       igraph_1.5.1       
#> [10] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] RcppAnnoy_0.0.21       splines_4.3.1          later_1.3.1           
#>   [4] tibble_3.2.1           polyclip_1.10-4        ggnetwork_0.5.12      
#>   [7] fastDummies_1.7.3      lifecycle_1.0.3        rstatix_0.7.2.999     
#>  [10] doParallel_1.0.17      globals_0.16.2         lattice_0.21-8        
#>  [13] MASS_7.3-60            backports_1.4.1        magrittr_2.0.3        
#>  [16] plotly_4.10.2          sass_0.4.7             rmarkdown_2.24        
#>  [19] jquerylib_0.1.4        yaml_2.3.7             httpuv_1.6.11         
#>  [22] NMF_0.26               sctransform_0.4.1      spam_2.9-1            
#>  [25] spatstat.sparse_3.0-2  reticulate_1.31        cowplot_1.1.1         
#>  [28] pbapply_1.7-2          RColorBrewer_1.1-3     abind_1.4-5           
#>  [31] Rtsne_0.16             purrr_1.0.2            presto_1.0.0          
#>  [34] circlize_0.4.16        IRanges_2.34.1         S4Vectors_0.38.1      
#>  [37] ggrepel_0.9.3          irlba_2.3.5.1          listenv_0.9.0         
#>  [40] spatstat.utils_3.0-3   goftest_1.2-3          RSpectra_0.16-1       
#>  [43] spatstat.random_3.1-5  fitdistrplus_1.1-11    parallelly_1.36.0     
#>  [46] svglite_2.1.1          leiden_0.4.3           codetools_0.2-19      
#>  [49] tidyselect_1.2.0       shape_1.4.6            farver_2.1.1          
#>  [52] matrixStats_1.0.0      stats4_4.3.1           spatstat.explore_3.2-1
#>  [55] jsonlite_1.8.7         GetoptLong_1.0.5       BiocNeighbors_1.18.0  
#>  [58] ellipsis_0.3.2         progressr_0.14.0       ggridges_0.5.4        
#>  [61] ggalluvial_0.12.5      survival_3.5-7         iterators_1.0.14      
#>  [64] systemfonts_1.0.4      foreach_1.5.2          tools_4.3.1           
#>  [67] sna_2.7-1              ica_1.0-3              Rcpp_1.0.11           
#>  [70] glue_1.6.2             gridExtra_2.3          xfun_0.40             
#>  [73] withr_2.5.0            BiocManager_1.30.22    fastmap_1.1.1         
#>  [76] fansi_1.0.4            digest_0.6.33          R6_2.5.1              
#>  [79] mime_0.12              colorspace_2.1-0       scattermore_1.2       
#>  [82] tensor_1.5             spatstat.data_3.0-1    utf8_1.2.3            
#>  [85] tidyr_1.3.0            generics_0.1.3         data.table_1.14.9     
#>  [88] FNN_1.1.3.2            httr_1.4.7             htmlwidgets_1.6.2     
#>  [91] uwot_0.1.16            pkgconfig_2.0.3        gtable_0.3.4          
#>  [94] registry_0.5-1         ComplexHeatmap_2.15.4  lmtest_0.9-40         
#>  [97] htmltools_0.5.6        carData_3.0-5          dotCall64_1.0-2       
#> [100] clue_0.3-64            scales_1.2.1           tidyverse_2.0.0       
#> [103] png_0.1-8              knitr_1.43             rstudioapi_0.15.0     
#> [106] reshape2_1.4.4         rjson_0.2.21           nlme_3.1-163          
#> [109] coda_0.19-4            statnet.common_4.9.0   cachem_1.0.8          
#> [112] zoo_1.8-12             GlobalOptions_0.1.2    stringr_1.5.0         
#> [115] KernSmooth_2.23-22     parallel_4.3.1         miniUI_0.1.1.1        
#> [118] pillar_1.9.0           grid_4.3.1             vctrs_0.6.3           
#> [121] RANN_2.6.1             promises_1.2.1         ggpubr_0.6.0          
#> [124] car_3.1-2              xtable_1.8-4           cluster_2.1.4         
#> [127] evaluate_0.21          magick_2.8.1           cli_3.6.1             
#> [130] compiler_4.3.1         rlang_1.1.1            crayon_1.5.2          
#> [133] rngtools_1.5.2         future.apply_1.11.0    ggsignif_0.6.4        
#> [136] labeling_0.4.3         plyr_1.8.8             stringi_1.7.12        
#> [139] deldir_1.0-9           viridisLite_0.4.2      network_1.18.1        
#> [142] gridBase_0.4-7         BiocParallel_1.34.2    munsell_0.5.0         
#> [145] lazyeval_0.2.2         spatstat.geom_3.2-4    Matrix_1.6-5          
#> [148] RcppHNSW_0.5.0         future_1.33.0          shiny_1.7.5           
#> [151] highr_0.10             ROCR_1.0-11            broom_1.0.5           
#> [154] bslib_0.5.1
```

Example 57 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#>  [1] Seurat_5.0.1        SeuratObject_5.0.1  sp_2.1-0           
#>  [4] patchwork_1.1.3     CellChat_2.1.2      Biobase_2.60.0     
#>  [7] BiocGenerics_0.46.0 ggplot2_3.4.3       igraph_1.5.1       
#> [10] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] RcppAnnoy_0.0.21       splines_4.3.1          later_1.3.1           
#>   [4] tibble_3.2.1           polyclip_1.10-4        ggnetwork_0.5.12      
#>   [7] fastDummies_1.7.3      lifecycle_1.0.3        rstatix_0.7.2.999     
#>  [10] doParallel_1.0.17      globals_0.16.2         lattice_0.21-8        
#>  [13] MASS_7.3-60            backports_1.4.1        magrittr_2.0.3        
#>  [16] plotly_4.10.2          sass_0.4.7             rmarkdown_2.24        
#>  [19] jquerylib_0.1.4        yaml_2.3.7             httpuv_1.6.11         
#>  [22] NMF_0.26               sctransform_0.4.1      spam_2.9-1            
#>  [25] spatstat.sparse_3.0-2  reticulate_1.31        cowplot_1.1.1         
#>  [28] pbapply_1.7-2          RColorBrewer_1.1-3     abind_1.4-5           
#>  [31] Rtsne_0.16             purrr_1.0.2            presto_1.0.0          
#>  [34] circlize_0.4.16        IRanges_2.34.1         S4Vectors_0.38.1      
#>  [37] ggrepel_0.9.3          irlba_2.3.5.1          listenv_0.9.0         
#>  [40] spatstat.utils_3.0-3   goftest_1.2-3          RSpectra_0.16-1       
#>  [43] spatstat.random_3.1-5  fitdistrplus_1.1-11    parallelly_1.36.0     
#>  [46] svglite_2.1.1          leiden_0.4.3           codetools_0.2-19      
#>  [49] tidyselect_1.2.0       shape_1.4.6            farver_2.1.1          
#>  [52] matrixStats_1.0.0      stats4_4.3.1           spatstat.explore_3.2-1
#>  [55] jsonlite_1.8.7         GetoptLong_1.0.5       BiocNeighbors_1.18.0  
#>  [58] ellipsis_0.3.2         progressr_0.14.0       ggridges_0.5.4        
#>  [61] ggalluvial_0.12.5      survival_3.5-7         iterators_1.0.14      
#>  [64] systemfonts_1.0.4      foreach_1.5.2          tools_4.3.1           
#>  [67] sna_2.7-1              ica_1.0-3              Rcpp_1.0.11           
#>  [70] glue_1.6.2             gridExtra_2.3          xfun_0.40             
#>  [73] withr_2.5.0            BiocManager_1.30.22    fastmap_1.1.1         
#>  [76] fansi_1.0.4            digest_0.6.33          R6_2.5.1              
#>  [79] mime_0.12              colorspace_2.1-0       scattermore_1.2       
#>  [82] tensor_1.5             spatstat.data_3.0-1    utf8_1.2.3            
#>  [85] tidyr_1.3.0            generics_0.1.3         data.table_1.14.9     
#>  [88] FNN_1.1.3.2            httr_1.4.7             htmlwidgets_1.6.2     
#>  [91] uwot_0.1.16            pkgconfig_2.0.3        gtable_0.3.4          
#>  [94] registry_0.5-1         ComplexHeatmap_2.15.4  lmtest_0.9-40         
#>  [97] htmltools_0.5.6        carData_3.0-5          dotCall64_1.0-2       
#> [100] clue_0.3-64            scales_1.2.1           tidyverse_2.0.0       
#> [103] png_0.1-8              knitr_1.43             rstudioapi_0.15.0     
#> [106] reshape2_1.4.4         rjson_0.2.21           nlme_3.1-163          
#> [109] coda_0.19-4            statnet.common_4.9.0   cachem_1.0.8          
#> [112] zoo_1.8-12             GlobalOptions_0.1.2    stringr_1.5.0         
#> [115] KernSmooth_2.23-22     parallel_4.3.1         miniUI_0.1.1.1        
#> [118] pillar_1.9.0           grid_4.3.1             vctrs_0.6.3           
#> [121] RANN_2.6.1             promises_1.2.1         ggpubr_0.6.0          
#> [124] car_3.1-2              xtable_1.8-4           cluster_2.1.4         
#> [127] evaluate_0.21          magick_2.8.1           cli_3.6.1             
#> [130] compiler_4.3.1         rlang_1.1.1            crayon_1.5.2          
#> [133] rngtools_1.5.2         future.apply_1.11.0    ggsignif_0.6.4        
#> [136] labeling_0.4.3         plyr_1.8.8             stringi_1.7.12        
#> [139] deldir_1.0-9           viridisLite_0.4.2      network_1.18.1        
#> [142] gridBase_0.4-7         BiocParallel_1.34.2    munsell_0.5.0         
#> [145] lazyeval_0.2.2         spatstat.geom_3.2-4    Matrix_1.6-5          
#> [148] RcppHNSW_0.5.0         future_1.33.0          shiny_1.7.5           
#> [151] highr_0.10             ROCR_1.0-11            broom_1.0.5           
#> [154] bslib_0.5.1
```

---

## FAQ on applying CellChat to spatially resolved transcriptomics data

**URL:** http://127.0.0.1:9160/notebooks_html/FAQ_on_applying_CellChat_to_spatial_transcriptomics_data.html

**Contents:**
- FAQ on applying CellChat to spatially resolved transcriptomics data
    - Suoqin Jin
    - 22 February, 2024
- 10X Visium
- Slide-seq
- CosMx
- Stereo-seq
- seqFISH/merFISH/STARmap
- Application to a dataset with a small panel of genes
- Application to multiple spatial transcriptomics datasets

This vignette outlines Frequently Asked Questions (FAQ) when applying CellChat to spatially resolved transcriptomics data, particularly on how to set the spatial.factors for different types of spatial transcriptomics data.

When inferring spatially-proximal cell-cell communication from spatially resolved transcriptomic data, user also should provide spatial coordinates/locations of spot/cell centroids. In addition, to filter out cell-cell communication beyond the maximum diffusion range of molecules (e.g., ~250μm), CellChat needs to compute the cell centroid-to-centroid distance in the unit of micrometers. Therefore, for spatial technologies that only provide spatial coordinates in pixels, CellChat converts spatial coordinates from pixels to micrometers by requiring users to input the conversion factor.

To infer spatially proximal cell-cell communication, in addition to the gene expression data matrix, CellChat requires additional three user inputs:

(1) meta (User assigned cell labels and samples labels): a data frame (rows are cells with rownames) consisting of cell information, which will be used for defining cell groups. A column named samples should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.

(2) coordinates (Spatial coordinates of spots/cells): a data frame in which each row gives the spatial coordinates/locations of each cell/spot centroid.

(3) spatial.factors (Spatial factors of spatial distance): a data frame containing two distance factors ratio and tol, which is dependent on spatial transcriptomics technologies (and specific datasets) and detailed as follows:

When inferring contact-dependent or juxtacrine signaling by setting contact.dependent = TRUE in computeCommunProb, and using L-R pairs from Cell-Cell Contact signaling classified in CellChatDB$interaction$annotation, CellChat requires another one user input:

Instead of providing contact.range, users may alternatively provide a value of contact.knn.k, in order to restrict the contact-dependent signaling within the k-nearest neighbors (knn). Please check the documentation of computeCommunProb for more details via help(computeCommunProb).

Below we provides suggestions on how to set the spatial.factors for different types of spatial transcriptomics data, including 10X Visium, Slide-seq, CosMx, Stereo-seq, and seqFISH/merFISH/STARmap.

First, the spatial coordinates of spots from the full (NOT high/low) resolution image should be used. For 10X Visium, this information is in tissue_positions.csv. Given a Seurat object seu of the spatial transcriptomics data, and spatial coordinates can be obtained by

Second, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., ‘spot_diameter_fullres’ in pixels in the ‘scalefactors_json.json’ file). Specifically, CellChat sets the spatial.factors as follows:

Finally, users can create a new CellChat object by taking spatial coordinates and spatial.factors as inputs:

For Slide-seq data, the spatial coordinates are in pixels and the conversion factor of converting spatial coordinates from Pixels to Micrometers is 0.73. The beads used in the current protocol have a diameter of 10um. Thus, we directly set the spatial.factors as follows:

For CosMx data, the spatial coordinates are in pixels and the conversion factor of converting spatial coordinates from Pixels to Micrometers is 0.18. Because CosMx does not include the uniform cell size like 10X Visium and Slide-seq, users can compute the minimum cell centroid-to-centroid distance via computeCellDistance and use its half value as the tolerance factor. Of note, CellChat does not need an accurate tolerance factor, which is used for determining whether considering the cell-pair as spatially proximal if their distance is greater than interaction.range but smaller than “interaction.range + tol”.

Thus, we set the spatial.factors as follows:

For Stereo-seq data, please check the the post https://github.com/jinworks/CellChat/issues/6

For single-cell resolution spatial technologies like seqFISH/merFISH/STARmap data, the spatial coordinates are already in micrometers and thus the conversion factor is 1. The spot.size can be the typical human cell size (i.e., 10um).

If there are only a few number of L-R pairs from the gene panel of the spatial dataset that can be found in the CellChat database, users can modify the step on the identification of over-expressed genes without performing DE. This can be done as follows

Please check the key steps of applying CellChat to multiple spatial transcriptomics datasets for detailed descriptions.

For comparison analysis of multiple spatial transcriptomics datasets across different biological conditions (e.g., health vs. diseased), users still need to create a CellChat object seperately for each condition. Please check the key steps of applying CellChat to multiple non-spatial transcriptomics datasets for detailed descriptions.

The CellChat version used in this vignette:

**Examples:**

Example 1 (unknown):
```unknown
spatial.factors
```

Example 2 (unknown):
```unknown
coordinates
```

Example 3 (unknown):
```unknown
spatial.factors
```

Example 4 (unknown):
```unknown
ratio = 0.18
```

Example 5 (unknown):
```unknown
interaction.range
```

Example 6 (unknown):
```unknown
computeCellDistance
```

Example 7 (unknown):
```unknown
interaction.range
```

Example 8 (unknown):
```unknown
interaction.range
```

Example 9 (unknown):
```unknown
contact.dependent = TRUE
```

Example 10 (unknown):
```unknown
computeCommunProb
```

Example 11 (unknown):
```unknown
Cell-Cell Contact
```

Example 12 (unknown):
```unknown
CellChatDB$interaction$annotation
```

Example 13 (unknown):
```unknown
contact.range
```

Example 14 (unknown):
```unknown
contact.range
```

Example 15 (unknown):
```unknown
contact.range = 10
```

Example 16 (unknown):
```unknown
contact.range = 100
```

Example 17 (unknown):
```unknown
computeCellDistance
```

Example 18 (unknown):
```unknown
contact.range
```

Example 19 (unknown):
```unknown
contact.knn.k
```

Example 20 (unknown):
```unknown
computeCommunProb
```

Example 21 (unknown):
```unknown
help(computeCommunProb)
```

Example 22 (unknown):
```unknown
spatial.factors
```

Example 23 (unknown):
```unknown
tissue_positions.csv
```

Example 24 (r):
```r
spatial.locs = GetTissueCoordinates(seu, scale = NULL, cols = c("imagerow", "imagecol"))
```

Example 25 (r):
```r
spatial.locs = GetTissueCoordinates(seu, scale = NULL, cols = c("imagerow", "imagecol"))
```

Example 26 (unknown):
```unknown
spatial.factors
```

Example 27 (r):
```r
scalefactors = jsonlite::fromJSON(txt = file.path("./tutorial/spatial_imaging_data_visium-brain", 'scalefactors_json.json'))

spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
```

Example 28 (r):
```r
scalefactors = jsonlite::fromJSON(txt = file.path("./tutorial/spatial_imaging_data_visium-brain", 'scalefactors_json.json'))

spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
```

Example 29 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
```

Example 30 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
```

Example 31 (unknown):
```unknown
spatial.factors
```

Example 32 (r):
```r
conversion.factor = 0.73; spot.size = 10
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 33 (r):
```r
conversion.factor = 0.73; spot.size = 10
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 34 (unknown):
```unknown
computeCellDistance
```

Example 35 (unknown):
```unknown
interaction.range
```

Example 36 (unknown):
```unknown
interaction.range
```

Example 37 (unknown):
```unknown
spatial.factors
```

Example 38 (r):
```r
conversion.factor = 0.18
d = computeCellDistance(spatial.locs)
spot.size = min(d)*conversion.factor # converting the distance in Pixels to Micrometers
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 39 (r):
```r
conversion.factor = 0.18
d = computeCellDistance(spatial.locs)
spot.size = min(d)*conversion.factor # converting the distance in Pixels to Micrometers
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 40 (r):
```r
conversion.factor = 1
spot.size = 10 # use the typical human cell size
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 41 (r):
```r
conversion.factor = 1
spot.size = 10 # use the typical human cell size
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 42 (r):
```r
cellchat <- identifyOverExpressedGenes(cellchat, do.DE = FALSE, min.cells = 10)
```

Example 43 (r):
```r
cellchat <- identifyOverExpressedGenes(cellchat, do.DE = FALSE, min.cells = 10)
```

Example 44 (r):
```r
packageVersion("CellChat")
```

Example 45 (r):
```r
packageVersion("CellChat")
```

Example 46 (unknown):
```unknown
## [1] '2.1.2'
```

Example 47 (unknown):
```unknown
## [1] '2.1.2'
```

---

## FAQ on applying CellChat to spatially resolved transcriptomics data

**URL:** http://127.0.0.1:9160/tutorial/FAQ_on_applying_CellChat_to_spatial_transcriptomics_data.html

**Contents:**
- FAQ on applying CellChat to spatially resolved transcriptomics data
    - Suoqin Jin
    - 22 February, 2024
- 10X Visium
- Slide-seq
- CosMx
- Stereo-seq
- seqFISH/merFISH/STARmap
- Application to a dataset with a small panel of genes
- Application to multiple spatial transcriptomics datasets

This vignette outlines Frequently Asked Questions (FAQ) when applying CellChat to spatially resolved transcriptomics data, particularly on how to set the spatial.factors for different types of spatial transcriptomics data.

When inferring spatially-proximal cell-cell communication from spatially resolved transcriptomic data, user also should provide spatial coordinates/locations of spot/cell centroids. In addition, to filter out cell-cell communication beyond the maximum diffusion range of molecules (e.g., ~250μm), CellChat needs to compute the cell centroid-to-centroid distance in the unit of micrometers. Therefore, for spatial technologies that only provide spatial coordinates in pixels, CellChat converts spatial coordinates from pixels to micrometers by requiring users to input the conversion factor.

To infer spatially proximal cell-cell communication, in addition to the gene expression data matrix, CellChat requires additional three user inputs:

(1) meta (User assigned cell labels and samples labels): a data frame (rows are cells with rownames) consisting of cell information, which will be used for defining cell groups. A column named samples should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.

(2) coordinates (Spatial coordinates of spots/cells): a data frame in which each row gives the spatial coordinates/locations of each cell/spot centroid.

(3) spatial.factors (Spatial factors of spatial distance): a data frame containing two distance factors ratio and tol, which is dependent on spatial transcriptomics technologies (and specific datasets) and detailed as follows:

When inferring contact-dependent or juxtacrine signaling by setting contact.dependent = TRUE in computeCommunProb, and using L-R pairs from Cell-Cell Contact signaling classified in CellChatDB$interaction$annotation, CellChat requires another one user input:

Instead of providing contact.range, users may alternatively provide a value of contact.knn.k, in order to restrict the contact-dependent signaling within the k-nearest neighbors (knn). Please check the documentation of computeCommunProb for more details via help(computeCommunProb).

Below we provides suggestions on how to set the spatial.factors for different types of spatial transcriptomics data, including 10X Visium, Slide-seq, CosMx, Stereo-seq, and seqFISH/merFISH/STARmap.

First, the spatial coordinates of spots from the full (NOT high/low) resolution image should be used. For 10X Visium, this information is in tissue_positions.csv. Given a Seurat object seu of the spatial transcriptomics data, and spatial coordinates can be obtained by

Second, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., ‘spot_diameter_fullres’ in pixels in the ‘scalefactors_json.json’ file). Specifically, CellChat sets the spatial.factors as follows:

Finally, users can create a new CellChat object by taking spatial coordinates and spatial.factors as inputs:

For Slide-seq data, the spatial coordinates are in pixels and the conversion factor of converting spatial coordinates from Pixels to Micrometers is 0.73. The beads used in the current protocol have a diameter of 10um. Thus, we directly set the spatial.factors as follows:

For CosMx data, the spatial coordinates are in pixels and the conversion factor of converting spatial coordinates from Pixels to Micrometers is 0.18. Because CosMx does not include the uniform cell size like 10X Visium and Slide-seq, users can compute the minimum cell centroid-to-centroid distance via computeCellDistance and use its half value as the tolerance factor. Of note, CellChat does not need an accurate tolerance factor, which is used for determining whether considering the cell-pair as spatially proximal if their distance is greater than interaction.range but smaller than “interaction.range + tol”.

Thus, we set the spatial.factors as follows:

For Stereo-seq data, please check the the post https://github.com/jinworks/CellChat/issues/6

For single-cell resolution spatial technologies like seqFISH/merFISH/STARmap data, the spatial coordinates are already in micrometers and thus the conversion factor is 1. The spot.size can be the typical human cell size (i.e., 10um).

If there are only a few number of L-R pairs from the gene panel of the spatial dataset that can be found in the CellChat database, users can modify the step on the identification of over-expressed genes without performing DE. This can be done as follows

Please check the key steps of applying CellChat to multiple spatial transcriptomics datasets for detailed descriptions.

For comparison analysis of multiple spatial transcriptomics datasets across different biological conditions (e.g., health vs. diseased), users still need to create a CellChat object seperately for each condition. Please check the key steps of applying CellChat to multiple non-spatial transcriptomics datasets for detailed descriptions.

The CellChat version used in this vignette:

**Examples:**

Example 1 (unknown):
```unknown
spatial.factors
```

Example 2 (unknown):
```unknown
coordinates
```

Example 3 (unknown):
```unknown
spatial.factors
```

Example 4 (unknown):
```unknown
ratio = 0.18
```

Example 5 (unknown):
```unknown
interaction.range
```

Example 6 (unknown):
```unknown
computeCellDistance
```

Example 7 (unknown):
```unknown
interaction.range
```

Example 8 (unknown):
```unknown
interaction.range
```

Example 9 (unknown):
```unknown
contact.dependent = TRUE
```

Example 10 (unknown):
```unknown
computeCommunProb
```

Example 11 (unknown):
```unknown
Cell-Cell Contact
```

Example 12 (unknown):
```unknown
CellChatDB$interaction$annotation
```

Example 13 (unknown):
```unknown
contact.range
```

Example 14 (unknown):
```unknown
contact.range
```

Example 15 (unknown):
```unknown
contact.range = 10
```

Example 16 (unknown):
```unknown
contact.range = 100
```

Example 17 (unknown):
```unknown
computeCellDistance
```

Example 18 (unknown):
```unknown
contact.range
```

Example 19 (unknown):
```unknown
contact.knn.k
```

Example 20 (unknown):
```unknown
computeCommunProb
```

Example 21 (unknown):
```unknown
help(computeCommunProb)
```

Example 22 (unknown):
```unknown
spatial.factors
```

Example 23 (unknown):
```unknown
tissue_positions.csv
```

Example 24 (r):
```r
spatial.locs = GetTissueCoordinates(seu, scale = NULL, cols = c("imagerow", "imagecol"))
```

Example 25 (r):
```r
spatial.locs = GetTissueCoordinates(seu, scale = NULL, cols = c("imagerow", "imagecol"))
```

Example 26 (unknown):
```unknown
spatial.factors
```

Example 27 (r):
```r
scalefactors = jsonlite::fromJSON(txt = file.path("./tutorial/spatial_imaging_data_visium-brain", 'scalefactors_json.json'))

spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
```

Example 28 (r):
```r
scalefactors = jsonlite::fromJSON(txt = file.path("./tutorial/spatial_imaging_data_visium-brain", 'scalefactors_json.json'))

spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
```

Example 29 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
```

Example 30 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
```

Example 31 (unknown):
```unknown
spatial.factors
```

Example 32 (r):
```r
conversion.factor = 0.73; spot.size = 10
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 33 (r):
```r
conversion.factor = 0.73; spot.size = 10
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 34 (unknown):
```unknown
computeCellDistance
```

Example 35 (unknown):
```unknown
interaction.range
```

Example 36 (unknown):
```unknown
interaction.range
```

Example 37 (unknown):
```unknown
spatial.factors
```

Example 38 (r):
```r
conversion.factor = 0.18
d = computeCellDistance(spatial.locs)
spot.size = min(d)*conversion.factor # converting the distance in Pixels to Micrometers
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 39 (r):
```r
conversion.factor = 0.18
d = computeCellDistance(spatial.locs)
spot.size = min(d)*conversion.factor # converting the distance in Pixels to Micrometers
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 40 (r):
```r
conversion.factor = 1
spot.size = 10 # use the typical human cell size
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 41 (r):
```r
conversion.factor = 1
spot.size = 10 # use the typical human cell size
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 42 (r):
```r
cellchat <- identifyOverExpressedGenes(cellchat, do.DE = FALSE, min.cells = 10)
```

Example 43 (r):
```r
cellchat <- identifyOverExpressedGenes(cellchat, do.DE = FALSE, min.cells = 10)
```

Example 44 (r):
```r
packageVersion("CellChat")
```

Example 45 (r):
```r
packageVersion("CellChat")
```

Example 46 (unknown):
```unknown
## [1] '2.1.2'
```

Example 47 (unknown):
```unknown
## [1] '2.1.2'
```

---

## CellChat inference and analysis of spatially proximal cell-cell communication from spatially resolved transcriptomics

**URL:** http://127.0.0.1:9160/tutorial/CellChat_analysis_of_spatial_transcriptomics_data.html

**Contents:**
- CellChat inference and analysis of spatially proximal cell-cell communication from spatially resolved transcriptomics
    - Suoqin Jin
    - 22 February, 2024
- Load the required libraries
- Part I: Data input & processing and initialization of CellChat object
- Load data
- Create a CellChat object
- Set the ligand-receptor interaction database
- Preprocessing the expression data for cell-cell communication analysis
- Part II: Inference of cell-cell communication network
- Compute the communication probability and infer cellular communication network
- Extract the inferred cellular communication network as a data frame
- Infer the cell-cell communication at a signaling pathway level
- Calculate the aggregated cell-cell communication network
- Part III: Visualization of cell-cell communication network
- Part V: Save the CellChat object
- Part VI: Explore the cell-cell communication through the Interactive CellChat Explorer
- Part VII: Application to different technologies of spatially-resolved transcriptomics

This vignette outlines the steps of inference, analysis and visualization of cell-cell communication network for a single spatial transcriptomics dataset using CellChat. We showcase CellChat’s application to spatial transcriptomics data by applying it to a mouse brain 10X visium dataset (https://www.10xgenomics.com/resources/datasets/mouse-brain-serial-section-1-sagittal-anterior-1-standard-1-0-0). Biological annotations of spots (i.e., cell group information) are predicted using Seurat (https://satijalab.org/seurat/articles/spatial_vignette.html).

CellChat requires gene expression and spatial location data of spots/cells as the user input and models the probability of cell-cell communication by integrating gene expression with spatial distance as well as prior knowledge of the interactions between signaling ligands, receptors and their cofactors.

Upon infering the intercellular communication network, CellChat’s various functionality can be used for further data exploration, analysis, and visualization.

When inferring spatially-proximal cell-cell communication from spatially resolved transcriptomic data, user also should provide spatial coordinates/locations of spot/cell centroids. In addition, to filter out cell-cell communication beyond the maximum diffusion range of molecules (e.g., ~250μm), CellChat needs to compute the cell centroid-to-centroid distance in the unit of micrometers. Therefore, for spatial technologies that only provide spatial coordinates in pixels, CellChat converts spatial coordinates from pixels to micrometers by requiring users to input the conversion factor.

CellChat requires four user inputs:

data.input (Gene expression data of spots/cells): genes should be in rows with rownames and cells in columns with colnames. Normalized data (e.g., library-size normalization and then log-transformed with a pseudocount of 1) is required as input for CellChat analysis. If user provides count data, we provide a normalizeData function to account for library size and then do log-transformed.

meta (User assigned cell labels and samples labels): a data frame (rows are cells with rownames) consisting of cell information, which will be used for defining cell groups. A column named samples should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.

coordinates (Spatial coordinates of spots/cells): a data frame in which each row gives the spatial coordinates/locations of each cell/spot centroid.

spatial.factors (Spatial factors of spatial distance): a data frame containing two distance factors ratio and tol, which is dependent on spatial transcriptomics technologies (and specific datasets). (i) ratio: the conversion factor when converting spatial coordinates from Pixels or other units to Micrometers (i.e.,Microns). For example, setting ratio = 0.18 indicates that 1 pixel equals 0.18um in the coordinates. (ii) tol: the tolerance factor to increase the robustness when comparing the center-to-center distance against the interaction.range. This can be the half value of cell/spot size in the unit of um. Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed explanations and setting of different technologies of spatial transcriptomics data.

When inferring contact-dependent or juxtacrine signaling by setting contact.dependent = TRUE in computeCommunProb, and using L-R pairs from Cell-Cell Contact signaling classified in CellChatDB$interaction$annotation, CellChat requires another one user input:

Instead of providing contact.range, users may alternatively provide a value of contact.knn.k, in order to restrict the contact-dependent signaling within the k-nearest neighbors (knn).

USERS can create a new CellChat object from a data matrix or Seurat. If input is a Seurat object, the meta data in the object will be used by default and USER must provide group.by to define the cell groups. e.g, group.by = “ident” for the default cell identities in Seurat object.

NB: If USERS load previously calculated CellChat object (version < 2.1.0), please update the object via updateCellChat

Before users can employ CellChat to infer cell-cell communication, they need to set the ligand-receptor interaction database and identify over-expressed ligands or receptors.

Our database CellChatDB is a manually curated database of literature-supported ligand-receptor interactions in both human and mouse. CellChatDB v2 contains ~3,300 validated molecular interactions, including ~40% of secrete autocrine/paracrine signaling interactions, ~17% of extracellular matrix (ECM)-receptor interactions, ~13% of cell-cell contact interactions and ~30% non-protein signaling. Compared to CellChatDB v1, CellChatDB v2 adds more than 1000 protein and non-protein interactions such as metabolic and synaptic signaling. It should be noted that for molecules that are not directly related to genes measured in scRNA-seq, CellChat v2 estimates the expression of ligands and receptors using those molecules’ key mediators or enzymes for potential communication mediated by non-proteins.

CellChatDB v2 also adds additional functional annotations of ligand-receptor pairs, such as UniProtKB keywords (including biological process, molecular function, functional class, disease, etc), subcellular location and relevance to neurotransmitter.

Users can update CellChatDB by adding their own curated ligand-receptor pairs. Please check the tutorial on updating the ligand-receptor interaction database CellChatDB.

When analyzing human samples, use the database CellChatDB.human; when analyzing mouse samples, use the database CellChatDB.mouse. CellChatDB categorizes ligand-receptor pairs into different types, including “Secreted Signaling”, “ECM-Receptor”, “Cell-Cell Contact” and “Non-protein Signaling”. By default, the “Non-protein Signaling” are not used.

To infer the cell state-specific communications, CellChat identifies over-expressed ligands or receptors in one cell group and then identifies over-expressed ligand-receptor interactions if either ligand or receptor are over-expressed.

We also provide a function to project gene expression data onto protein-protein interaction (PPI) network. Specifically, a diffusion process is used to smooth genes’ expression values based on their neighbors’ defined in a high-confidence experimentally validated protein-protein network. This function is useful when analyzing single-cell data with shallow sequencing depth because the projection reduces the dropout effects of signaling genes, in particular for possible zero expression of subunits of ligands/receptors. One might be concerned about the possible artifact introduced by this diffusion process, however, it will only introduce very weak communications. By default CellChat uses the raw data (i.e., object@data.signaling) instead of the projected data. To use the projected data, users should run the function projectData before running computeCommunProb, and then set raw.use = FALSE when running computeCommunProb.

CellChat infers the biologically significant cell-cell communication by assigning each interaction with a probability value and peforming a permutation test. CellChat models the probability of cell-cell communication by integrating gene expression with prior known knowledge of the interactions between signaling ligands, receptors and their cofactors using the law of mass action.

CAUTION: The number of inferred ligand-receptor pairs clearly depends on the method for calculating the average gene expression per cell group. By default, CellChat uses a statistically robust mean method called ‘trimean’, which produces fewer interactions than other methods. However, we find that CellChat performs well at predicting stronger interactions, which is very helpful for narrowing down on interactions for further experimental validations. In computeCommunProb, we provide an option for using other methods, such as 5% and 10% truncated mean, to calculating the average gene expression. Of note, ‘trimean’ approximates 25% truncated mean, implying that the average gene expression is zero if the percent of expressed cells in one group is less than 25%. To use 10% truncated mean, USER can set type = "truncatedMean" and trim = 0.1. To determine a proper value of trim, CellChat provides a function computeAveExpr, which can help to check the average expression of signaling genes of interest, e.g, computeAveExpr(cellchat, features = c("CXCL12","CXCR4"), type = "truncatedMean", trim = 0.1). Therefore, if well-known signaling pathways in the studied biological process are not predicted, users can try truncatedMean with lower values of trim to change the method for calculating the average gene expression per cell group.

To quickly examine the inference results, USER can set nboot = 20 in computeCommunProb. Then “pvalue < 0.05” means none of the permutation results are larger than the observed communication probability.

If well-known signaling pathways in the studied biological process are not predicted, USER can try truncatedMean with lower values of trim to change the method for calculating the average gene expression per cell group.

USERS may need to adjust the parameter scale.distance when working on data from other spatial transcriptomics technologies. Please check the documentation in detail via ?computeCommunProb.

When inferring contact-dependent or juxtacrine signaling, users should provide a value of contact.range and set contact.dependent = TRUE. Briefly, users can set contact.range = 10, which is a typical human cell size. However, for low-resolution spatial data such as 10X visium, it should be the cell center-to-center distance (i.e., contact.range = 100 for 10X visium data). Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed explanations. In this example, we did not use the L-R pairs from Cell-Cell Contact signaling, therefore we can set contact.dependent = FALSE and contact.range = NULL. But as an illustration, we use the following settings that lead to the same results.

Users can filter out the cell-cell communication if there are only few cells in certain cell groups. By default, the minimum number of cells required in each cell group for cell-cell communication is 10.

We provide a function subsetCommunication to easily access the inferred cell-cell communications of interest. For example,

df.net <- subsetCommunication(cellchat) returns a data frame consisting of all the inferred cell-cell communications at the level of ligands/receptors. Set slot.name = "netP" to access the the inferred communications at the level of signaling pathways

df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5)) gives the inferred cell-cell communications sending from cell groups 1 and 2 to cell groups 4 and 5.

df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb")) gives the inferred cell-cell communications mediated by signaling WNT and TGFb.

CellChat computes the communication probability on signaling pathway level by summarizing the communication probabilities of all ligands-receptors interactions associated with each signaling pathway.

NB: The inferred intercellular communication network of each ligand-receptor pair and each signaling pathway is stored in the slot ‘net’ and ‘netP’, respectively.

We can calculate the aggregated cell-cell communication network by counting the number of links or summarizing the communication probability. USER can also calculate the aggregated network among a subset of cell groups by setting sources.use and targets.use.

We can also visualize the aggregated cell-cell communication network. For example, showing the number of interactions or the total interaction strength (weights) between any two cell groups using circle plot or heatmap plot.

Upon infering the cell-cell communication network, CellChat provides various functionality for further data exploration, analysis, and visualization. Here we only showcase the circle plot and the new spatial plot.

Visualization of cell-cell communication at different levels: One can visualize the inferred communication network of signaling pathways using netVisual_aggregate, and visualize the inferred communication networks of individual L-R pairs associated with that signaling pathway using netVisual_individual.

Here we take input of one signaling pathway as an example. All the signaling pathways showing significant communications can be accessed by cellchat@netP$pathways.

Compute and visualize the network centrality scores:

Visualize gene expression distribution on tissue

NB: Upon infering the intercellular communication network from spatial transcriptomics data, CellChat’s various functionality can be used for further data exploration, analysis, and visualization. Please check other functionalities in the basic tutorial of CellChat

Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed setting of different technologies of spatial transcriptomics data.

**Examples:**

Example 1 (r):
```r
ptm = Sys.time()

library(CellChat)
library(patchwork)
options(stringsAsFactors = FALSE)
```

Example 2 (r):
```r
ptm = Sys.time()

library(CellChat)
library(patchwork)
options(stringsAsFactors = FALSE)
```

Example 3 (unknown):
```unknown
normalizeData
```

Example 4 (unknown):
```unknown
coordinates
```

Example 5 (unknown):
```unknown
spatial.factors
```

Example 6 (unknown):
```unknown
ratio = 0.18
```

Example 7 (unknown):
```unknown
interaction.range
```

Example 8 (unknown):
```unknown
contact.dependent = TRUE
```

Example 9 (unknown):
```unknown
computeCommunProb
```

Example 10 (unknown):
```unknown
Cell-Cell Contact
```

Example 11 (unknown):
```unknown
CellChatDB$interaction$annotation
```

Example 12 (unknown):
```unknown
contact.range
```

Example 13 (unknown):
```unknown
contact.range
```

Example 14 (unknown):
```unknown
contact.range = 10
```

Example 15 (unknown):
```unknown
contact.range = 100
```

Example 16 (unknown):
```unknown
computeCellDistance
```

Example 17 (unknown):
```unknown
contact.range
```

Example 18 (unknown):
```unknown
contact.knn.k
```

Example 19 (r):
```r
# Here we load a Seurat object of 10X Visium mouse cortex data and its associated cell meta data
load("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/visium_mouse_cortex_annotated_full.RData")
# show the image and annotated spots
color.use <- scPalette(nlevels(visium.brain)); names(color.use) <- levels(visium.brain)
#> Loading required package: SeuratObject
#> Loading required package: sp
#> The legacy packages maptools, rgdal, and rgeos, underpinning the sp package,
#> which was just loaded, were retired in October 2023.
#> Please refer to R-spatial evolution reports for details, especially
#> https://r-spatial.org/r/2023/05/15/evolution4.html.
#> It may be desirable to make the sf package available;
#> package maintainers should consider adding sf to Suggests:.
#> 'SeuratObject' was built with package 'Matrix' 1.6.3 but the current
#> version is 1.6.5; it is recomended that you reinstall 'SeuratObject' as
#> the ABI for 'Matrix' may have changed
#> 
#> Attaching package: 'SeuratObject'
#> The following object is masked from 'package:BiocGenerics':
#> 
#>     intersect
#> The following object is masked from 'package:base':
#> 
#>     intersect
#> Loading required package: Seurat
#> 
#> Attaching package: 'Seurat'
#> The following object is masked from 'package:igraph':
#> 
#>     components
Seurat::SpatialDimPlot(visium.brain, label = T, label.size = 3, cols = color.use)
#> Scale for fill is already present.
#> Adding another scale for fill, which will replace the existing scale.
```

Example 20 (r):
```r
# Here we load a Seurat object of 10X Visium mouse cortex data and its associated cell meta data
load("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/visium_mouse_cortex_annotated_full.RData")
# show the image and annotated spots
color.use <- scPalette(nlevels(visium.brain)); names(color.use) <- levels(visium.brain)
#> Loading required package: SeuratObject
#> Loading required package: sp
#> The legacy packages maptools, rgdal, and rgeos, underpinning the sp package,
#> which was just loaded, were retired in October 2023.
#> Please refer to R-spatial evolution reports for details, especially
#> https://r-spatial.org/r/2023/05/15/evolution4.html.
#> It may be desirable to make the sf package available;
#> package maintainers should consider adding sf to Suggests:.
#> 'SeuratObject' was built with package 'Matrix' 1.6.3 but the current
#> version is 1.6.5; it is recomended that you reinstall 'SeuratObject' as
#> the ABI for 'Matrix' may have changed
#> 
#> Attaching package: 'SeuratObject'
#> The following object is masked from 'package:BiocGenerics':
#> 
#>     intersect
#> The following object is masked from 'package:base':
#> 
#>     intersect
#> Loading required package: Seurat
#> 
#> Attaching package: 'Seurat'
#> The following object is masked from 'package:igraph':
#> 
#>     components
Seurat::SpatialDimPlot(visium.brain, label = T, label.size = 3, cols = color.use)
#> Scale for fill is already present.
#> Adding another scale for fill, which will replace the existing scale.
```

Example 21 (r):
```r
# Prepare input data for CelChat analysis
data.input = Seurat::GetAssayData(visium.brain, slot = "data", assay = "SCT") # normalized data matrix
#> Warning: The `slot` argument of `GetAssayData()` is deprecated as of SeuratObject 5.0.0.
#> ℹ Please use the `layer` argument instead.
#> This warning is displayed once every 8 hours.
#> Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
#> generated.

# define the meta data: 
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta = data.frame(labels = Seurat::Idents(visium.brain), samples = "sample1", row.names = names(Seurat::Idents(visium.brain))) # manually create a dataframe consisting of the cell labels
meta$samples <- factor(meta$samples)
unique(meta$labels) # check the cell labels
#> [1] L2/3 IT Astro   L6b     L5 IT   L6 IT   L6 CT   L4      Oligo  
#> Levels: Astro L2/3 IT L4 L5 IT L6 IT L6 CT L6b Oligo
unique(meta$samples) # check the sample labels
#> [1] sample1
#> Levels: sample1

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs = Seurat::GetTissueCoordinates(visium.brain, scale = NULL, cols = c("imagerow", "imagecol")) 

# Spatial factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data_visium-brain", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
#> [1] 99.52835
```

Example 22 (r):
```r
# Prepare input data for CelChat analysis
data.input = Seurat::GetAssayData(visium.brain, slot = "data", assay = "SCT") # normalized data matrix
#> Warning: The `slot` argument of `GetAssayData()` is deprecated as of SeuratObject 5.0.0.
#> ℹ Please use the `layer` argument instead.
#> This warning is displayed once every 8 hours.
#> Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
#> generated.

# define the meta data: 
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta = data.frame(labels = Seurat::Idents(visium.brain), samples = "sample1", row.names = names(Seurat::Idents(visium.brain))) # manually create a dataframe consisting of the cell labels
meta$samples <- factor(meta$samples)
unique(meta$labels) # check the cell labels
#> [1] L2/3 IT Astro   L6b     L5 IT   L6 IT   L6 CT   L4      Oligo  
#> Levels: Astro L2/3 IT L4 L5 IT L6 IT L6 CT L6b Oligo
unique(meta$samples) # check the sample labels
#> [1] sample1
#> Levels: sample1

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs = Seurat::GetTissueCoordinates(visium.brain, scale = NULL, cols = c("imagerow", "imagecol")) 

# Spatial factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data_visium-brain", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
#> [1] 99.52835
```

Example 23 (unknown):
```unknown
updateCellChat
```

Example 24 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  Astro, L2/3 IT, L4, L5 IT, L6 IT, L6 CT, L6b, Oligo
cellchat
#> An object of class CellChat created from a single dataset 
#>  16019 genes.
#>  1073 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                    x_cent y_cent
#> AAACAGAGCGACTCCT-1   3164   7950
#> AAACCGGGTAGGTACC-1   6517   3407
#> AAACCGTTCGTCCAGG-1   7715   4371
#> AAACTCGTGATATAAG-1   4242   9258
#> AAAGGGATGTAGCAAG-1   4362   5747
#> AAATAACCATACGGGA-1   3164   7537
```

Example 25 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  Astro, L2/3 IT, L4, L5 IT, L6 IT, L6 CT, L6b, Oligo
cellchat
#> An object of class CellChat created from a single dataset 
#>  16019 genes.
#>  1073 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                    x_cent y_cent
#> AAACAGAGCGACTCCT-1   3164   7950
#> AAACCGGGTAGGTACC-1   6517   3407
#> AAACCGTTCGTCCAGG-1   7715   4371
#> AAACTCGTGATATAAG-1   4242   9258
#> AAAGGGATGTAGCAAG-1   4362   5747
#> AAATAACCATACGGGA-1   3164   7537
```

Example 26 (unknown):
```unknown
CellChatDB.human
```

Example 27 (unknown):
```unknown
CellChatDB.mouse
```

Example 28 (r):
```r
CellChatDB <- CellChatDB.mouse # use CellChatDB.human if running on human data
showDatabaseCategory(CellChatDB)
```

Example 29 (r):
```r
CellChatDB <- CellChatDB.mouse # use CellChatDB.human if running on human data
showDatabaseCategory(CellChatDB)
```

Example 30 (r):
```r
# Show the structure of the database
dplyr::glimpse(CellChatDB$interaction)
#> Rows: 3,379
#> Columns: 28
#> $ interaction_name         <chr> "TGFB1_TGFBR1_TGFBR2", "TGFB2_TGFBR1_TGFBR2",…
#> $ pathway_name             <chr> "TGFb", "TGFb", "TGFb", "TGFb", "TGFb", "TGFb…
#> $ ligand                   <chr> "Tgfb1", "Tgfb2", "Tgfb3", "Tgfb1", "Tgfb1", …
#> $ receptor                 <chr> "TGFbR1_R2", "TGFbR1_R2", "TGFbR1_R2", "ACVR1…
#> $ agonist                  <chr> "TGFb agonist", "TGFb agonist", "TGFb agonist…
#> $ antagonist               <chr> "TGFb antagonist", "TGFb antagonist", "TGFb a…
#> $ co_A_receptor            <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ co_I_receptor            <chr> "TGFb inhibition receptor", "TGFb inhibition …
#> $ evidence                 <chr> "KEGG: mmu04350", "KEGG: mmu04350", "KEGG: mm…
#> $ annotation               <chr> "Secreted Signaling", "Secreted Signaling", "…
#> $ interaction_name_2       <chr> "Tgfb1 - (Tgfbr1+Tgfbr2)", "Tgfb2  - (Tgfbr1+…
#> $ is_neurotransmitter      <lgl> FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FAL…
#> $ ligand.symbol            <chr> "Tgfb1", "Tgfb2", "Tgfb3", "Tgfb1", "Tgfb1", …
#> $ ligand.family            <chr> "TGF-beta", "TGF-beta", "TGF-beta", "TGF-beta…
#> $ ligand.location          <chr> "Extracellular matrix, Secreted, Extracellula…
#> $ ligand.keyword           <chr> "Disease variant, Signal, Reference proteome,…
#> $ ligand.secreted_type     <chr> "growth factor", "growth factor", "cytokine;g…
#> $ ligand.transmembrane     <lgl> FALSE, FALSE, TRUE, FALSE, FALSE, FALSE, FALS…
#> $ receptor.symbol          <chr> "Tgfbr1, Tgfbr2", "Tgfbr1, Tgfbr2", "Tgfbr1, …
#> $ receptor.family          <chr> "Protein kinase superfamily, TKL Ser/Thr prot…
#> $ receptor.location        <chr> "Cell membrane, Secreted, Membrane raft, Cell…
#> $ receptor.keyword         <chr> "Membrane, Secreted, Disulfide bond, Kinase, …
#> $ receptor.surfaceome_main <chr> "Receptors", "Receptors", "Receptors", "Recep…
#> $ receptor.surfaceome_sub  <chr> "Act.TGFB;Kinase", "Act.TGFB;Kinase", "Act.TG…
#> $ receptor.adhesome        <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ receptor.secreted_type   <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ receptor.transmembrane   <lgl> TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRU…
#> $ version                  <chr> "CellChatDB v1", "CellChatDB v1", "CellChatDB…

# use a subset of CellChatDB for cell-cell communication analysis
CellChatDB.use <- subsetDB(CellChatDB, search = "Secreted Signaling", key = "annotation") # use Secreted Signaling

# Only uses the Secreted Signaling from CellChatDB v1
#  CellChatDB.use <- subsetDB(CellChatDB, search = list(c("Secreted Signaling"), c("CellChatDB v1")), key = c("annotation", "version"))

# use all CellChatDB except for "Non-protein Signaling" for cell-cell communication analysis
# CellChatDB.use <- subsetDB(CellChatDB)


# use all CellChatDB for cell-cell communication analysis
# CellChatDB.use <- CellChatDB # simply use the default CellChatDB. We do not suggest to use it in this way because CellChatDB v2 includes "Non-protein Signaling" (i.e., metabolic and synaptic signaling) that can be only estimated from gene expression data. 

# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 31 (r):
```r
# Show the structure of the database
dplyr::glimpse(CellChatDB$interaction)
#> Rows: 3,379
#> Columns: 28
#> $ interaction_name         <chr> "TGFB1_TGFBR1_TGFBR2", "TGFB2_TGFBR1_TGFBR2",…
#> $ pathway_name             <chr> "TGFb", "TGFb", "TGFb", "TGFb", "TGFb", "TGFb…
#> $ ligand                   <chr> "Tgfb1", "Tgfb2", "Tgfb3", "Tgfb1", "Tgfb1", …
#> $ receptor                 <chr> "TGFbR1_R2", "TGFbR1_R2", "TGFbR1_R2", "ACVR1…
#> $ agonist                  <chr> "TGFb agonist", "TGFb agonist", "TGFb agonist…
#> $ antagonist               <chr> "TGFb antagonist", "TGFb antagonist", "TGFb a…
#> $ co_A_receptor            <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ co_I_receptor            <chr> "TGFb inhibition receptor", "TGFb inhibition …
#> $ evidence                 <chr> "KEGG: mmu04350", "KEGG: mmu04350", "KEGG: mm…
#> $ annotation               <chr> "Secreted Signaling", "Secreted Signaling", "…
#> $ interaction_name_2       <chr> "Tgfb1 - (Tgfbr1+Tgfbr2)", "Tgfb2  - (Tgfbr1+…
#> $ is_neurotransmitter      <lgl> FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FAL…
#> $ ligand.symbol            <chr> "Tgfb1", "Tgfb2", "Tgfb3", "Tgfb1", "Tgfb1", …
#> $ ligand.family            <chr> "TGF-beta", "TGF-beta", "TGF-beta", "TGF-beta…
#> $ ligand.location          <chr> "Extracellular matrix, Secreted, Extracellula…
#> $ ligand.keyword           <chr> "Disease variant, Signal, Reference proteome,…
#> $ ligand.secreted_type     <chr> "growth factor", "growth factor", "cytokine;g…
#> $ ligand.transmembrane     <lgl> FALSE, FALSE, TRUE, FALSE, FALSE, FALSE, FALS…
#> $ receptor.symbol          <chr> "Tgfbr1, Tgfbr2", "Tgfbr1, Tgfbr2", "Tgfbr1, …
#> $ receptor.family          <chr> "Protein kinase superfamily, TKL Ser/Thr prot…
#> $ receptor.location        <chr> "Cell membrane, Secreted, Membrane raft, Cell…
#> $ receptor.keyword         <chr> "Membrane, Secreted, Disulfide bond, Kinase, …
#> $ receptor.surfaceome_main <chr> "Receptors", "Receptors", "Receptors", "Recep…
#> $ receptor.surfaceome_sub  <chr> "Act.TGFB;Kinase", "Act.TGFB;Kinase", "Act.TG…
#> $ receptor.adhesome        <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ receptor.secreted_type   <chr> "", "", "", "", "", "", "", "", "", "", "", "…
#> $ receptor.transmembrane   <lgl> TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRU…
#> $ version                  <chr> "CellChatDB v1", "CellChatDB v1", "CellChatDB…

# use a subset of CellChatDB for cell-cell communication analysis
CellChatDB.use <- subsetDB(CellChatDB, search = "Secreted Signaling", key = "annotation") # use Secreted Signaling

# Only uses the Secreted Signaling from CellChatDB v1
#  CellChatDB.use <- subsetDB(CellChatDB, search = list(c("Secreted Signaling"), c("CellChatDB v1")), key = c("annotation", "version"))

# use all CellChatDB except for "Non-protein Signaling" for cell-cell communication analysis
# CellChatDB.use <- subsetDB(CellChatDB)


# use all CellChatDB for cell-cell communication analysis
# CellChatDB.use <- CellChatDB # simply use the default CellChatDB. We do not suggest to use it in this way because CellChatDB v2 includes "Non-protein Signaling" (i.e., metabolic and synaptic signaling) that can be only estimated from gene expression data. 

# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 32 (unknown):
```unknown
object@data.signaling
```

Example 33 (unknown):
```unknown
projectData
```

Example 34 (unknown):
```unknown
computeCommunProb
```

Example 35 (unknown):
```unknown
raw.use = FALSE
```

Example 36 (unknown):
```unknown
computeCommunProb
```

Example 37 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat, variable.both = F)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 648
 
# project gene expression data onto PPI (Optional: when running it, USER should set `raw.use = FALSE` in the function `computeCommunProb()` in order to use the projected data)
# cellchat <- projectData(cellchat, PPI.mouse)
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 18.24813
```

Example 38 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat, variable.both = F)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 648
 
# project gene expression data onto PPI (Optional: when running it, USER should set `raw.use = FALSE` in the function `computeCommunProb()` in order to use the projected data)
# cellchat <- projectData(cellchat, PPI.mouse)
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 18.24813
```

Example 39 (unknown):
```unknown
computeCommunProb
```

Example 40 (unknown):
```unknown
type = "truncatedMean"
```

Example 41 (unknown):
```unknown
computeAveExpr
```

Example 42 (unknown):
```unknown
computeAveExpr(cellchat, features = c("CXCL12","CXCR4"), type =  "truncatedMean", trim = 0.1)
```

Example 43 (unknown):
```unknown
truncatedMean
```

Example 44 (unknown):
```unknown
computeCommunProb
```

Example 45 (unknown):
```unknown
truncatedMean
```

Example 46 (unknown):
```unknown
scale.distance
```

Example 47 (unknown):
```unknown
?computeCommunProb
```

Example 48 (unknown):
```unknown
contact.range
```

Example 49 (unknown):
```unknown
contact.dependent = TRUE
```

Example 50 (unknown):
```unknown
contact.range = 10
```

Example 51 (unknown):
```unknown
contact.range = 100
```

Example 52 (unknown):
```unknown
Cell-Cell Contact
```

Example 53 (unknown):
```unknown
contact.dependent = FALSE
```

Example 54 (unknown):
```unknown
contact.range = NULL
```

Example 55 (r):
```r
ptm = Sys.time()

cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1,
                              distance.use = TRUE, interaction.range = 250, scale.distance = 0.01,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data using distances as constraints of the computed communication probability <<< [2024-02-22 10:39:52.098053]"
#> Molecules of the input L-R pairs are diffusible. Run CellChat in a diffusion manner based on the `interaction.range`.
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2024-02-22 10:54:30.589965]"
```

Example 56 (r):
```r
ptm = Sys.time()

cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1,
                              distance.use = TRUE, interaction.range = 250, scale.distance = 0.01,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data using distances as constraints of the computed communication probability <<< [2024-02-22 10:39:52.098053]"
#> Molecules of the input L-R pairs are diffusible. Run CellChat in a diffusion manner based on the `interaction.range`.
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2024-02-22 10:54:30.589965]"
```

Example 57 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
```

Example 58 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
```

Example 59 (unknown):
```unknown
subsetCommunication
```

Example 60 (unknown):
```unknown
df.net <- subsetCommunication(cellchat)
```

Example 61 (unknown):
```unknown
slot.name = "netP"
```

Example 62 (unknown):
```unknown
df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5))
```

Example 63 (unknown):
```unknown
df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb"))
```

Example 64 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 65 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 66 (unknown):
```unknown
sources.use
```

Example 67 (unknown):
```unknown
targets.use
```

Example 68 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 879.9437
```

Example 69 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 879.9437
```

Example 70 (r):
```r
ptm = Sys.time()

groupSize <- as.numeric(table(cellchat@idents))
par(mfrow = c(1,2), xpd=TRUE)
netVisual_circle(cellchat@net$count, vertex.weight = rowSums(cellchat@net$count), weight.scale = T, label.edge= F, title.name = "Number of interactions")
netVisual_circle(cellchat@net$weight, vertex.weight = rowSums(cellchat@net$weight), weight.scale = T, label.edge= F, title.name = "Interaction weights/strength")
```

Example 71 (r):
```r
ptm = Sys.time()

groupSize <- as.numeric(table(cellchat@idents))
par(mfrow = c(1,2), xpd=TRUE)
netVisual_circle(cellchat@net$count, vertex.weight = rowSums(cellchat@net$count), weight.scale = T, label.edge= F, title.name = "Number of interactions")
netVisual_circle(cellchat@net$weight, vertex.weight = rowSums(cellchat@net$weight), weight.scale = T, label.edge= F, title.name = "Interaction weights/strength")
```

Example 72 (r):
```r
netVisual_heatmap(cellchat, measure = "count", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 73 (r):
```r
netVisual_heatmap(cellchat, measure = "count", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 74 (r):
```r
netVisual_heatmap(cellchat, measure = "weight", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 75 (r):
```r
netVisual_heatmap(cellchat, measure = "weight", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 76 (unknown):
```unknown
circle plot
```

Example 77 (unknown):
```unknown
spatial plot
```

Example 78 (unknown):
```unknown
netVisual_aggregate
```

Example 79 (unknown):
```unknown
netVisual_individual
```

Example 80 (unknown):
```unknown
cellchat@netP$pathways
```

Example 81 (r):
```r
pathways.show <- c("IGF") 
# Circle plot
par(mfrow=c(1,1), xpd = TRUE) # `xpd = TRUE` should be added to show the title
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "circle")
```

Example 82 (r):
```r
pathways.show <- c("IGF") 
# Circle plot
par(mfrow=c(1,1), xpd = TRUE) # `xpd = TRUE` should be added to show the title
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "circle")
```

Example 83 (r):
```r
# Spatial plot
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "spatial", edge.width.max = 2, vertex.size.max = 1, alpha.image = 0.2, vertex.label.cex = 3.5)
```

Example 84 (r):
```r
# Spatial plot
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "spatial", edge.width.max = 2, vertex.size.max = 1, alpha.image = 0.2, vertex.label.cex = 3.5)
```

Example 85 (r):
```r
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 1.59349
```

Example 86 (r):
```r
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 1.59349
```

Example 87 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 8, height = 2.5, font.size = 10)
```

Example 88 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 8, height = 2.5, font.size = 10)
```

Example 89 (r):
```r
# USER can show this information on the spatial transcriptomics when visualizing a signaling network, e.g., bigger circle indicates larger incoming signaling
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "spatial", edge.width.max = 2, alpha.image = 0.2, vertex.weight = "incoming", vertex.size.max = 4, vertex.label.cex = 3.5)
```

Example 90 (r):
```r
# USER can show this information on the spatial transcriptomics when visualizing a signaling network, e.g., bigger circle indicates larger incoming signaling
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "spatial", edge.width.max = 2, alpha.image = 0.2, vertex.weight = "incoming", vertex.size.max = 4, vertex.label.cex = 3.5)
```

Example 91 (r):
```r
# Take an input of a few genes
spatialFeaturePlot(cellchat, features = c("Igf1","Igf1r"), point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 92 (r):
```r
# Take an input of a few genes
spatialFeaturePlot(cellchat, features = c("Igf1","Igf1r"), point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 93 (r):
```r
# Take an input of a ligand-receptor pair
spatialFeaturePlot(cellchat, pairLR.use = "IGF1_IGF1R", point.size = 0.5, do.binary = FALSE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
#> Applying a cutoff of  0.05 to the values...
```

Example 94 (r):
```r
# Take an input of a ligand-receptor pair
spatialFeaturePlot(cellchat, pairLR.use = "IGF1_IGF1R", point.size = 0.5, do.binary = FALSE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
#> Applying a cutoff of  0.05 to the values...
```

Example 95 (r):
```r
# Take an input of a ligand-receptor pair and show expression in binary
spatialFeaturePlot(cellchat, pairLR.use = "IGF1_IGF1R", point.size = 1, do.binary = TRUE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 96 (r):
```r
# Take an input of a ligand-receptor pair and show expression in binary
spatialFeaturePlot(cellchat, pairLR.use = "IGF1_IGF1R", point.size = 1, do.binary = TRUE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 97 (r):
```r
saveRDS(cellchat, file = "cellchat_visium_mouse_cortex.rds")
```

Example 98 (r):
```r
saveRDS(cellchat, file = "cellchat_visium_mouse_cortex.rds")
```

Example 99 (r):
```r
runCellChatApp(cellchat)
```

Example 100 (r):
```r
runCellChatApp(cellchat)
```

Example 101 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#>  [1] Seurat_5.0.1        SeuratObject_5.0.1  sp_2.1-0           
#>  [4] patchwork_1.1.3     CellChat_2.1.2      Biobase_2.60.0     
#>  [7] BiocGenerics_0.46.0 ggplot2_3.4.3       igraph_1.5.1       
#> [10] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] RcppAnnoy_0.0.21       splines_4.3.1          later_1.3.1           
#>   [4] tibble_3.2.1           polyclip_1.10-4        ggnetwork_0.5.12      
#>   [7] fastDummies_1.7.3      lifecycle_1.0.3        rstatix_0.7.2.999     
#>  [10] doParallel_1.0.17      globals_0.16.2         lattice_0.21-8        
#>  [13] MASS_7.3-60            backports_1.4.1        magrittr_2.0.3        
#>  [16] plotly_4.10.2          sass_0.4.7             rmarkdown_2.24        
#>  [19] jquerylib_0.1.4        yaml_2.3.7             httpuv_1.6.11         
#>  [22] NMF_0.26               sctransform_0.4.1      spam_2.9-1            
#>  [25] spatstat.sparse_3.0-2  reticulate_1.31        cowplot_1.1.1         
#>  [28] pbapply_1.7-2          RColorBrewer_1.1-3     abind_1.4-5           
#>  [31] Rtsne_0.16             purrr_1.0.2            presto_1.0.0          
#>  [34] circlize_0.4.16        IRanges_2.34.1         S4Vectors_0.38.1      
#>  [37] ggrepel_0.9.3          irlba_2.3.5.1          listenv_0.9.0         
#>  [40] spatstat.utils_3.0-3   goftest_1.2-3          RSpectra_0.16-1       
#>  [43] spatstat.random_3.1-5  fitdistrplus_1.1-11    parallelly_1.36.0     
#>  [46] svglite_2.1.1          leiden_0.4.3           codetools_0.2-19      
#>  [49] tidyselect_1.2.0       shape_1.4.6            farver_2.1.1          
#>  [52] matrixStats_1.0.0      stats4_4.3.1           spatstat.explore_3.2-1
#>  [55] jsonlite_1.8.7         GetoptLong_1.0.5       BiocNeighbors_1.18.0  
#>  [58] ellipsis_0.3.2         progressr_0.14.0       ggridges_0.5.4        
#>  [61] ggalluvial_0.12.5      survival_3.5-7         iterators_1.0.14      
#>  [64] systemfonts_1.0.4      foreach_1.5.2          tools_4.3.1           
#>  [67] sna_2.7-1              ica_1.0-3              Rcpp_1.0.11           
#>  [70] glue_1.6.2             gridExtra_2.3          xfun_0.40             
#>  [73] withr_2.5.0            BiocManager_1.30.22    fastmap_1.1.1         
#>  [76] fansi_1.0.4            digest_0.6.33          R6_2.5.1              
#>  [79] mime_0.12              colorspace_2.1-0       scattermore_1.2       
#>  [82] tensor_1.5             spatstat.data_3.0-1    utf8_1.2.3            
#>  [85] tidyr_1.3.0            generics_0.1.3         data.table_1.14.9     
#>  [88] FNN_1.1.3.2            httr_1.4.7             htmlwidgets_1.6.2     
#>  [91] uwot_0.1.16            pkgconfig_2.0.3        gtable_0.3.4          
#>  [94] registry_0.5-1         ComplexHeatmap_2.15.4  lmtest_0.9-40         
#>  [97] htmltools_0.5.6        carData_3.0-5          dotCall64_1.0-2       
#> [100] clue_0.3-64            scales_1.2.1           tidyverse_2.0.0       
#> [103] png_0.1-8              knitr_1.43             rstudioapi_0.15.0     
#> [106] reshape2_1.4.4         rjson_0.2.21           nlme_3.1-163          
#> [109] coda_0.19-4            statnet.common_4.9.0   cachem_1.0.8          
#> [112] zoo_1.8-12             GlobalOptions_0.1.2    stringr_1.5.0         
#> [115] KernSmooth_2.23-22     parallel_4.3.1         miniUI_0.1.1.1        
#> [118] pillar_1.9.0           grid_4.3.1             vctrs_0.6.3           
#> [121] RANN_2.6.1             promises_1.2.1         ggpubr_0.6.0          
#> [124] car_3.1-2              xtable_1.8-4           cluster_2.1.4         
#> [127] evaluate_0.21          magick_2.8.1           cli_3.6.1             
#> [130] compiler_4.3.1         rlang_1.1.1            crayon_1.5.2          
#> [133] rngtools_1.5.2         future.apply_1.11.0    ggsignif_0.6.4        
#> [136] labeling_0.4.3         plyr_1.8.8             stringi_1.7.12        
#> [139] deldir_1.0-9           viridisLite_0.4.2      network_1.18.1        
#> [142] gridBase_0.4-7         BiocParallel_1.34.2    munsell_0.5.0         
#> [145] lazyeval_0.2.2         spatstat.geom_3.2-4    Matrix_1.6-5          
#> [148] RcppHNSW_0.5.0         future_1.33.0          shiny_1.7.5           
#> [151] highr_0.10             ROCR_1.0-11            broom_1.0.5           
#> [154] bslib_0.5.1
```

Example 102 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#>  [1] Seurat_5.0.1        SeuratObject_5.0.1  sp_2.1-0           
#>  [4] patchwork_1.1.3     CellChat_2.1.2      Biobase_2.60.0     
#>  [7] BiocGenerics_0.46.0 ggplot2_3.4.3       igraph_1.5.1       
#> [10] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] RcppAnnoy_0.0.21       splines_4.3.1          later_1.3.1           
#>   [4] tibble_3.2.1           polyclip_1.10-4        ggnetwork_0.5.12      
#>   [7] fastDummies_1.7.3      lifecycle_1.0.3        rstatix_0.7.2.999     
#>  [10] doParallel_1.0.17      globals_0.16.2         lattice_0.21-8        
#>  [13] MASS_7.3-60            backports_1.4.1        magrittr_2.0.3        
#>  [16] plotly_4.10.2          sass_0.4.7             rmarkdown_2.24        
#>  [19] jquerylib_0.1.4        yaml_2.3.7             httpuv_1.6.11         
#>  [22] NMF_0.26               sctransform_0.4.1      spam_2.9-1            
#>  [25] spatstat.sparse_3.0-2  reticulate_1.31        cowplot_1.1.1         
#>  [28] pbapply_1.7-2          RColorBrewer_1.1-3     abind_1.4-5           
#>  [31] Rtsne_0.16             purrr_1.0.2            presto_1.0.0          
#>  [34] circlize_0.4.16        IRanges_2.34.1         S4Vectors_0.38.1      
#>  [37] ggrepel_0.9.3          irlba_2.3.5.1          listenv_0.9.0         
#>  [40] spatstat.utils_3.0-3   goftest_1.2-3          RSpectra_0.16-1       
#>  [43] spatstat.random_3.1-5  fitdistrplus_1.1-11    parallelly_1.36.0     
#>  [46] svglite_2.1.1          leiden_0.4.3           codetools_0.2-19      
#>  [49] tidyselect_1.2.0       shape_1.4.6            farver_2.1.1          
#>  [52] matrixStats_1.0.0      stats4_4.3.1           spatstat.explore_3.2-1
#>  [55] jsonlite_1.8.7         GetoptLong_1.0.5       BiocNeighbors_1.18.0  
#>  [58] ellipsis_0.3.2         progressr_0.14.0       ggridges_0.5.4        
#>  [61] ggalluvial_0.12.5      survival_3.5-7         iterators_1.0.14      
#>  [64] systemfonts_1.0.4      foreach_1.5.2          tools_4.3.1           
#>  [67] sna_2.7-1              ica_1.0-3              Rcpp_1.0.11           
#>  [70] glue_1.6.2             gridExtra_2.3          xfun_0.40             
#>  [73] withr_2.5.0            BiocManager_1.30.22    fastmap_1.1.1         
#>  [76] fansi_1.0.4            digest_0.6.33          R6_2.5.1              
#>  [79] mime_0.12              colorspace_2.1-0       scattermore_1.2       
#>  [82] tensor_1.5             spatstat.data_3.0-1    utf8_1.2.3            
#>  [85] tidyr_1.3.0            generics_0.1.3         data.table_1.14.9     
#>  [88] FNN_1.1.3.2            httr_1.4.7             htmlwidgets_1.6.2     
#>  [91] uwot_0.1.16            pkgconfig_2.0.3        gtable_0.3.4          
#>  [94] registry_0.5-1         ComplexHeatmap_2.15.4  lmtest_0.9-40         
#>  [97] htmltools_0.5.6        carData_3.0-5          dotCall64_1.0-2       
#> [100] clue_0.3-64            scales_1.2.1           tidyverse_2.0.0       
#> [103] png_0.1-8              knitr_1.43             rstudioapi_0.15.0     
#> [106] reshape2_1.4.4         rjson_0.2.21           nlme_3.1-163          
#> [109] coda_0.19-4            statnet.common_4.9.0   cachem_1.0.8          
#> [112] zoo_1.8-12             GlobalOptions_0.1.2    stringr_1.5.0         
#> [115] KernSmooth_2.23-22     parallel_4.3.1         miniUI_0.1.1.1        
#> [118] pillar_1.9.0           grid_4.3.1             vctrs_0.6.3           
#> [121] RANN_2.6.1             promises_1.2.1         ggpubr_0.6.0          
#> [124] car_3.1-2              xtable_1.8-4           cluster_2.1.4         
#> [127] evaluate_0.21          magick_2.8.1           cli_3.6.1             
#> [130] compiler_4.3.1         rlang_1.1.1            crayon_1.5.2          
#> [133] rngtools_1.5.2         future.apply_1.11.0    ggsignif_0.6.4        
#> [136] labeling_0.4.3         plyr_1.8.8             stringi_1.7.12        
#> [139] deldir_1.0-9           viridisLite_0.4.2      network_1.18.1        
#> [142] gridBase_0.4-7         BiocParallel_1.34.2    munsell_0.5.0         
#> [145] lazyeval_0.2.2         spatstat.geom_3.2-4    Matrix_1.6-5          
#> [148] RcppHNSW_0.5.0         future_1.33.0          shiny_1.7.5           
#> [151] highr_0.10             ROCR_1.0-11            broom_1.0.5           
#> [154] bslib_0.5.1
```

---

## FAQ on applying CellChat to spatially resolved transcriptomics data

**URL:** http://127.0.0.1:9160/tutorials_html/FAQ_on_applying_CellChat_to_spatial_transcriptomics_data.html

**Contents:**
- FAQ on applying CellChat to spatially resolved transcriptomics data
    - Suoqin Jin
    - 22 February, 2024
- 10X Visium
- Slide-seq
- CosMx
- Stereo-seq
- seqFISH/merFISH/STARmap
- Application to a dataset with a small panel of genes
- Application to multiple spatial transcriptomics datasets

This vignette outlines Frequently Asked Questions (FAQ) when applying CellChat to spatially resolved transcriptomics data, particularly on how to set the spatial.factors for different types of spatial transcriptomics data.

When inferring spatially-proximal cell-cell communication from spatially resolved transcriptomic data, user also should provide spatial coordinates/locations of spot/cell centroids. In addition, to filter out cell-cell communication beyond the maximum diffusion range of molecules (e.g., ~250μm), CellChat needs to compute the cell centroid-to-centroid distance in the unit of micrometers. Therefore, for spatial technologies that only provide spatial coordinates in pixels, CellChat converts spatial coordinates from pixels to micrometers by requiring users to input the conversion factor.

To infer spatially proximal cell-cell communication, in addition to the gene expression data matrix, CellChat requires additional three user inputs:

(1) meta (User assigned cell labels and samples labels): a data frame (rows are cells with rownames) consisting of cell information, which will be used for defining cell groups. A column named samples should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.

(2) coordinates (Spatial coordinates of spots/cells): a data frame in which each row gives the spatial coordinates/locations of each cell/spot centroid.

(3) spatial.factors (Spatial factors of spatial distance): a data frame containing two distance factors ratio and tol, which is dependent on spatial transcriptomics technologies (and specific datasets) and detailed as follows:

When inferring contact-dependent or juxtacrine signaling by setting contact.dependent = TRUE in computeCommunProb, and using L-R pairs from Cell-Cell Contact signaling classified in CellChatDB$interaction$annotation, CellChat requires another one user input:

Instead of providing contact.range, users may alternatively provide a value of contact.knn.k, in order to restrict the contact-dependent signaling within the k-nearest neighbors (knn). Please check the documentation of computeCommunProb for more details via help(computeCommunProb).

Below we provides suggestions on how to set the spatial.factors for different types of spatial transcriptomics data, including 10X Visium, Slide-seq, CosMx, Stereo-seq, and seqFISH/merFISH/STARmap.

First, the spatial coordinates of spots from the full (NOT high/low) resolution image should be used. For 10X Visium, this information is in tissue_positions.csv. Given a Seurat object seu of the spatial transcriptomics data, and spatial coordinates can be obtained by

Second, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., ‘spot_diameter_fullres’ in pixels in the ‘scalefactors_json.json’ file). Specifically, CellChat sets the spatial.factors as follows:

Finally, users can create a new CellChat object by taking spatial coordinates and spatial.factors as inputs:

For Slide-seq data, the spatial coordinates are in pixels and the conversion factor of converting spatial coordinates from Pixels to Micrometers is 0.73. The beads used in the current protocol have a diameter of 10um. Thus, we directly set the spatial.factors as follows:

For CosMx data, the spatial coordinates are in pixels and the conversion factor of converting spatial coordinates from Pixels to Micrometers is 0.18. Because CosMx does not include the uniform cell size like 10X Visium and Slide-seq, users can compute the minimum cell centroid-to-centroid distance via computeCellDistance and use its half value as the tolerance factor. Of note, CellChat does not need an accurate tolerance factor, which is used for determining whether considering the cell-pair as spatially proximal if their distance is greater than interaction.range but smaller than “interaction.range + tol”.

Thus, we set the spatial.factors as follows:

For Stereo-seq data, please check the the post https://github.com/jinworks/CellChat/issues/6

For single-cell resolution spatial technologies like seqFISH/merFISH/STARmap data, the spatial coordinates are already in micrometers and thus the conversion factor is 1. The spot.size can be the typical human cell size (i.e., 10um).

If there are only a few number of L-R pairs from the gene panel of the spatial dataset that can be found in the CellChat database, users can modify the step on the identification of over-expressed genes without performing DE. This can be done as follows

Please check the key steps of applying CellChat to multiple spatial transcriptomics datasets for detailed descriptions.

For comparison analysis of multiple spatial transcriptomics datasets across different biological conditions (e.g., health vs. diseased), users still need to create a CellChat object seperately for each condition. Please check the key steps of applying CellChat to multiple non-spatial transcriptomics datasets for detailed descriptions.

The CellChat version used in this vignette:

**Examples:**

Example 1 (unknown):
```unknown
spatial.factors
```

Example 2 (unknown):
```unknown
coordinates
```

Example 3 (unknown):
```unknown
spatial.factors
```

Example 4 (unknown):
```unknown
ratio = 0.18
```

Example 5 (unknown):
```unknown
interaction.range
```

Example 6 (unknown):
```unknown
computeCellDistance
```

Example 7 (unknown):
```unknown
interaction.range
```

Example 8 (unknown):
```unknown
interaction.range
```

Example 9 (unknown):
```unknown
contact.dependent = TRUE
```

Example 10 (unknown):
```unknown
computeCommunProb
```

Example 11 (unknown):
```unknown
Cell-Cell Contact
```

Example 12 (unknown):
```unknown
CellChatDB$interaction$annotation
```

Example 13 (unknown):
```unknown
contact.range
```

Example 14 (unknown):
```unknown
contact.range
```

Example 15 (unknown):
```unknown
contact.range = 10
```

Example 16 (unknown):
```unknown
contact.range = 100
```

Example 17 (unknown):
```unknown
computeCellDistance
```

Example 18 (unknown):
```unknown
contact.range
```

Example 19 (unknown):
```unknown
contact.knn.k
```

Example 20 (unknown):
```unknown
computeCommunProb
```

Example 21 (unknown):
```unknown
help(computeCommunProb)
```

Example 22 (unknown):
```unknown
spatial.factors
```

Example 23 (unknown):
```unknown
tissue_positions.csv
```

Example 24 (r):
```r
spatial.locs = GetTissueCoordinates(seu, scale = NULL, cols = c("imagerow", "imagecol"))
```

Example 25 (r):
```r
spatial.locs = GetTissueCoordinates(seu, scale = NULL, cols = c("imagerow", "imagecol"))
```

Example 26 (unknown):
```unknown
spatial.factors
```

Example 27 (r):
```r
scalefactors = jsonlite::fromJSON(txt = file.path("./tutorial/spatial_imaging_data_visium-brain", 'scalefactors_json.json'))

spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
```

Example 28 (r):
```r
scalefactors = jsonlite::fromJSON(txt = file.path("./tutorial/spatial_imaging_data_visium-brain", 'scalefactors_json.json'))

spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
```

Example 29 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
```

Example 30 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
```

Example 31 (unknown):
```unknown
spatial.factors
```

Example 32 (r):
```r
conversion.factor = 0.73; spot.size = 10
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 33 (r):
```r
conversion.factor = 0.73; spot.size = 10
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 34 (unknown):
```unknown
computeCellDistance
```

Example 35 (unknown):
```unknown
interaction.range
```

Example 36 (unknown):
```unknown
interaction.range
```

Example 37 (unknown):
```unknown
spatial.factors
```

Example 38 (r):
```r
conversion.factor = 0.18
d = computeCellDistance(spatial.locs)
spot.size = min(d)*conversion.factor # converting the distance in Pixels to Micrometers
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 39 (r):
```r
conversion.factor = 0.18
d = computeCellDistance(spatial.locs)
spot.size = min(d)*conversion.factor # converting the distance in Pixels to Micrometers
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 40 (r):
```r
conversion.factor = 1
spot.size = 10 # use the typical human cell size
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 41 (r):
```r
conversion.factor = 1
spot.size = 10 # use the typical human cell size
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)
```

Example 42 (r):
```r
cellchat <- identifyOverExpressedGenes(cellchat, do.DE = FALSE, min.cells = 10)
```

Example 43 (r):
```r
cellchat <- identifyOverExpressedGenes(cellchat, do.DE = FALSE, min.cells = 10)
```

Example 44 (r):
```r
packageVersion("CellChat")
```

Example 45 (r):
```r
packageVersion("CellChat")
```

Example 46 (unknown):
```unknown
## [1] '2.1.2'
```

Example 47 (unknown):
```unknown
## [1] '2.1.2'
```

---

## CellChat inference and analysis of spatially multimodal cell-cell communication from spatially multiomics data

**URL:** http://127.0.0.1:9160/tutorials_html/CellChat_analysis_of_spatial_multiomics_data.html

**Contents:**
- CellChat inference and analysis of spatially multimodal cell-cell communication from spatially multiomics data
    - Suoqin Jin & Chenfeng Mo
- Load the required libraries
- Part I: Data input & processing and initialization of CellChat object
- Load data
- Create a CellChat object
- Set the ligand-receptor interaction database
- Preprocessing the expression data for cell-cell communication analysis
- Part II: Inference of cell-cell communication network
- Compute the communication probability and infer cellular communication network
- Extract the inferred cellular communication network as a data frame
- Infer the cell-cell communication at a signaling pathway level
- Calculate the aggregated cell-cell communication network
- Part III: Visualization of cell-cell communication network
- Part V: Save the CellChat object
- Part VI: Explore the cell-cell communication through the Interactive CellChat Explorer
- Part VII: Application to different technologies of spatially-resolved transcriptomics

This vignette outlines the steps of inference, analysis and visualization of cell-cell communication network for spatial multiomics data using CellChat. We showcase CellChat’s application by applying it to a mouse spleen dataset that is generated by a high-throughput spatial transcriptomics and proteomics co-profiling technology (SPOTS).

CellChat requires gene expression, protein abundance and spatial location data of spots/cells as the user input and models the probability of cell-cell communication by integrating gene expression, protein abundance with spatial distance as well as prior knowledge of the interactions between signaling ligands, receptors and their cofactors.

Upon infering the intercellular communication network, CellChat’s various functionality can be used for further data exploration, analysis, and visualization.

When inferring spatially-proximal cell-cell communication from spatially multiomics data, user also should provide spatial coordinates/locations of spot/cell centroids. In addition, to filter out cell-cell communication beyond the maximum diffusion range of molecules (e.g., ~250μm), CellChat needs to compute the cell centroid-to-centroid distance in the unit of micrometers. Therefore, for spatial technologies that only provide spatial coordinates in pixels, CellChat converts spatial coordinates from pixels to micrometers by requiring users to input the conversion factor.

CellChat requires four user inputs:

data.input (Gene expression and protein abundance of spots/cells): genes/proteins should be in rows with rownames and cells in columns with colnames. Normalized data (e.g., library-size normalization and then log-transformed with a pseudocount of 1) is required as input for CellChat analysis.

meta (User assigned cell labels and samples labels): a data frame (rows are cells with rownames) consisting of cell information, which will be used for defining cell groups. A column named samples should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.

coordinates (Spatial coordinates of spots/cells): a data frame in which each row gives the spatial coordinates/locations of each cell/spot centroid.

spatial.factors (Spatial factors of spatial distance): a data frame containing two distance factors ratio and tol, which is dependent on spatial transcriptomics technologies (and specific datasets). (i) ratio: the conversion factor when converting spatial coordinates from Pixels or other units to Micrometers (i.e.,Microns). For example, setting ratio = 0.18 indicates that 1 pixel equals 0.18um in the coordinates. (ii) tol: the tolerance factor to increase the robustness when comparing the center-to-center distance against the interaction.range. This can be the half value of cell/spot size in the unit of um. Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed explanations and setting of different technologies of spatial transcriptomics data.

When inferring contact-dependent or juxtacrine signaling by setting contact.dependent = TRUE in computeCommunProb, and using L-R pairs from Cell-Cell Contact signaling classified in CellChatDB$interaction$annotation, CellChat requires another one user input:

Instead of providing contact.range, users may alternatively provide a value of contact.knn.k, in order to restrict the contact-dependent signaling within the k-nearest neighbors (knn).

USERS can create a new CellChat object from a data matrix or Seurat. If input is a Seurat object, the meta data in the object will be used by default and USER must provide group.by to define the cell groups. e.g, group.by = “ident” for the default cell identities in Seurat object.

NB: If USERS load previously calculated CellChat object (version < 2.1.0), please update the object via updateCellChat

Before users can employ CellChat to infer cell-cell communication, they need to set the ligand-receptor interaction database and identify over-expressed ligands or receptors.

Our database CellChatDB is a manually curated database of literature-supported ligand-receptor interactions in both human and mouse. CellChatDB v2 contains ~3,300 validated molecular interactions, including ~40% of secrete autocrine/paracrine signaling interactions, ~17% of extracellular matrix (ECM)-receptor interactions, ~13% of cell-cell contact interactions and ~30% non-protein signaling. Compared to CellChatDB v1, CellChatDB v2 adds more than 1000 protein and non-protein interactions such as metabolic and synaptic signaling. It should be noted that for molecules that are not directly related to genes measured in scRNA-seq, CellChat v2 estimates the expression of ligands and receptors using those molecules’ key mediators or enzymes for potential communication mediated by non-proteins.

CellChatDB v2 also adds additional functional annotations of ligand-receptor pairs, such as UniProtKB keywords (including biological process, molecular function, functional class, disease, etc), subcellular location and relevance to neurotransmitter.

Users can update CellChatDB by adding their own curated ligand-receptor pairs. Please check the tutorial on updating the ligand-receptor interaction database CellChatDB.

When analyzing human samples, use the database CellChatDB.human; when analyzing mouse samples, use the database CellChatDB.mouse. CellChatDB categorizes ligand-receptor pairs into different types, including “Secreted Signaling”, “ECM-Receptor”, “Cell-Cell Contact” and “Non-protein Signaling”. By default, the “Non-protein Signaling” are not used.

To infer the cell state-specific communications, CellChat identifies over-expressed ligands or receptors in one cell group and then identifies over-expressed ligand-receptor interactions if either ligand or receptor are over-expressed.

We also provide a function to project gene expression data onto protein-protein interaction (PPI) network. Specifically, a diffusion process is used to smooth genes’ expression values based on their neighbors’ defined in a high-confidence experimentally validated protein-protein network. This function is useful when analyzing single-cell data with shallow sequencing depth because the projection reduces the dropout effects of signaling genes, in particular for possible zero expression of subunits of ligands/receptors. One might be concerned about the possible artifact introduced by this diffusion process, however, it will only introduce very weak communications. By default CellChat uses the raw data (i.e., object@data.signaling) instead of the projected data. To use the projected data, users should run the function projectData before running computeCommunProb, and then set raw.use = FALSE when running computeCommunProb.

CellChat infers the biologically significant cell-cell communication by assigning each interaction with a probability value and peforming a permutation test. CellChat models the probability of cell-cell communication by integrating gene expression with prior known knowledge of the interactions between signaling ligands, receptors and their cofactors using the law of mass action.

CAUTION: The number of inferred ligand-receptor pairs clearly depends on the method for calculating the average gene expression per cell group. By default, CellChat uses a statistically robust mean method called ‘trimean’, which produces fewer interactions than other methods. However, we find that CellChat performs well at predicting stronger interactions, which is very helpful for narrowing down on interactions for further experimental validations. In computeCommunProb, we provide an option for using other methods, such as 5% and 10% truncated mean, to calculating the average gene expression. Of note, ‘trimean’ approximates 25% truncated mean, implying that the average gene expression is zero if the percent of expressed cells in one group is less than 25%. To use 10% truncated mean, USER can set type = "truncatedMean" and trim = 0.1. To determine a proper value of trim, CellChat provides a function computeAveExpr, which can help to check the average expression of signaling genes of interest, e.g, computeAveExpr(cellchat, features = c("CXCL12","CXCR4"), type = "truncatedMean", trim = 0.1). Therefore, if well-known signaling pathways in the studied biological process are not predicted, users can try truncatedMean with lower values of trim to change the method for calculating the average gene expression per cell group.

To quickly examine the inference results, USER can set nboot = 20 in computeCommunProb. Then “pvalue < 0.05” means none of the permutation results are larger than the observed communication probability.

If well-known signaling pathways in the studied biological process are not predicted, USER can try truncatedMean with lower values of trim to change the method for calculating the average gene expression per cell group.

USERS may need to adjust the parameter scale.distance when working on data from other spatial transcriptomics technologies. Please check the documentation in detail via ?computeCommunProb.

When inferring contact-dependent or juxtacrine signaling, users should provide a value of contact.range and set contact.dependent = TRUE. Briefly, users can set contact.range = 10, which is a typical human cell size. However, for low-resolution spatial data such as 10X visium, it should be the cell center-to-center distance (i.e., contact.range = 100 for 10X visium data). Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed explanations. In this example, we did not use the L-R pairs from Cell-Cell Contact signaling, therefore we can set contact.dependent = FALSE and contact.range = NULL. But as an illustration, we use the following settings that lead to the same results.

Users can filter out the cell-cell communication if there are only few cells in certain cell groups. By default, the minimum number of cells required in each cell group for cell-cell communication is 10.

We provide a function subsetCommunication to easily access the inferred cell-cell communications of interest. For example,

df.net <- subsetCommunication(cellchat) returns a data frame consisting of all the inferred cell-cell communications at the level of ligands/receptors. Set slot.name = "netP" to access the the inferred communications at the level of signaling pathways

df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5)) gives the inferred cell-cell communications sending from cell groups 1 and 2 to cell groups 4 and 5.

df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb")) gives the inferred cell-cell communications mediated by signaling WNT and TGFb.

CellChat computes the communication probability on signaling pathway level by summarizing the communication probabilities of all ligands-receptors interactions associated with each signaling pathway.

NB: The inferred intercellular communication network of each ligand-receptor pair and each signaling pathway is stored in the slot ‘net’ and ‘netP’, respectively.

We can calculate the aggregated cell-cell communication network by counting the number of links or summarizing the communication probability. USER can also calculate the aggregated network among a subset of cell groups by setting sources.use and targets.use.

Upon infering the cell-cell communication network, CellChat provides various functionality for further data exploration, analysis, and visualization. Here we only showcase the circle plot and the new spatial plot.

Visualization of cell-cell communication at different levels: One can visualize the inferred communication network of signaling pathways using netVisual_aggregate, and visualize the inferred communication networks of individual L-R pairs associated with that signaling pathway using netVisual_individual.

Here we take input of one signaling pathway as an example. All the signaling pathways showing significant communications can be accessed by cellchat@netP$pathways.

Compute and visualize the network centrality scores:

Visualize gene expression distribution on tissue

NB: Upon infering the intercellular communication network from spatial transcriptomics data, CellChat’s various functionality can be used for further data exploration, analysis, and visualization. Please check other functionalities in the basic tutorial of CellChat

Please check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed setting of different technologies of spatial transcriptomics data.

**Examples:**

Example 1 (r):
```r
ptm = Sys.time()

library(CellChat)
library(patchwork)
options(stringsAsFactors = FALSE)
```

Example 2 (r):
```r
ptm = Sys.time()

library(CellChat)
library(patchwork)
options(stringsAsFactors = FALSE)
```

Example 3 (unknown):
```unknown
coordinates
```

Example 4 (unknown):
```unknown
spatial.factors
```

Example 5 (unknown):
```unknown
ratio = 0.18
```

Example 6 (unknown):
```unknown
interaction.range
```

Example 7 (unknown):
```unknown
contact.dependent = TRUE
```

Example 8 (unknown):
```unknown
computeCommunProb
```

Example 9 (unknown):
```unknown
Cell-Cell Contact
```

Example 10 (unknown):
```unknown
CellChatDB$interaction$annotation
```

Example 11 (unknown):
```unknown
contact.range
```

Example 12 (unknown):
```unknown
contact.range
```

Example 13 (unknown):
```unknown
contact.range = 10
```

Example 14 (unknown):
```unknown
contact.range = 100
```

Example 15 (unknown):
```unknown
computeCellDistance
```

Example 16 (unknown):
```unknown
contact.range
```

Example 17 (unknown):
```unknown
contact.knn.k
```

Example 18 (r):
```r
# Here we load a Seurat object of 10X Visium mouse cortex data and its associated cell meta data
load("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/data_mouse_spleen_RNA_ADT.RData")

# Prepare input data for CelChat analysis
data.list <- list(RNA = data.input.rna, ADT = data.input.adt)
res.multi <- preProcMultiomics(data.list, db = CellChatDB.mouse)
data.input <- res.multi$data.input

# define the meta data: 
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta = data.frame(labels = meta$annotations, samples = "sample1", row.names = colnames(data.input)) # manually create a dataframe consisting of the cell labels
meta$samples <- factor(meta$samples)
unique(meta$labels) # check the cell labels
#> [1] Mac-1   B-cells Mac-2   T-cells
#> Levels: Mac-1 Mac-2 B-cells T-cells
unique(meta$samples) # check the sample labels
#> [1] sample1
#> Levels: sample1

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs <- read.csv("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-mouse_spleen/tissue_positions_list.csv", header = F, row.names = 1)
spatial.locs = spatial.locs[rownames(meta), c(4,5)]
# Spatial factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-mouse_spleen", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
#> [1] 98.89004
```

Example 19 (r):
```r
# Here we load a Seurat object of 10X Visium mouse cortex data and its associated cell meta data
load("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/data_mouse_spleen_RNA_ADT.RData")

# Prepare input data for CelChat analysis
data.list <- list(RNA = data.input.rna, ADT = data.input.adt)
res.multi <- preProcMultiomics(data.list, db = CellChatDB.mouse)
data.input <- res.multi$data.input

# define the meta data: 
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta = data.frame(labels = meta$annotations, samples = "sample1", row.names = colnames(data.input)) # manually create a dataframe consisting of the cell labels
meta$samples <- factor(meta$samples)
unique(meta$labels) # check the cell labels
#> [1] Mac-1   B-cells Mac-2   T-cells
#> Levels: Mac-1 Mac-2 B-cells T-cells
unique(meta$samples) # check the sample labels
#> [1] sample1
#> Levels: sample1

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs <- read.csv("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-mouse_spleen/tissue_positions_list.csv", header = F, row.names = 1)
spatial.locs = spatial.locs[rownames(meta), c(4,5)]
# Spatial factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-mouse_spleen", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor = spot.size/scalefactors$spot_diameter_fullres
spatial.factors = data.frame(ratio = conversion.factor, tol = spot.size/2)

d.spatial <- computeCellDistance(coordinates = spatial.locs, ratio = spatial.factors$ratio, tol = spatial.factors$tol)
min(d.spatial[d.spatial!=0]) # this value should approximately equal 100um for 10X Visium data
#> [1] 98.89004
```

Example 20 (unknown):
```unknown
updateCellChat
```

Example 21 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  Mac-1, Mac-2, B-cells, T-cells
cellchat
#> An object of class CellChat created from a single dataset 
#>  3044 genes.
#>  2568 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                    x_cent y_cent
#> AAACACCAATAACTGC-1   2033    928
#> AAACAGAGCGACTCCT-1    727   2180
#> AAACAGCTTTCAGAAG-1   1568    761
#> AAACAGGGTCTATATT-1   1684    828
#> AAACCGGGTAGGTACC-1   1539   1078
#> AAACCGTTCGTCCAGG-1   1830   1312
```

Example 22 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  Mac-1, Mac-2, B-cells, T-cells
cellchat
#> An object of class CellChat created from a single dataset 
#>  3044 genes.
#>  2568 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                    x_cent y_cent
#> AAACACCAATAACTGC-1   2033    928
#> AAACAGAGCGACTCCT-1    727   2180
#> AAACAGCTTTCAGAAG-1   1568    761
#> AAACAGGGTCTATATT-1   1684    828
#> AAACCGGGTAGGTACC-1   1539   1078
#> AAACCGTTCGTCCAGG-1   1830   1312
```

Example 23 (unknown):
```unknown
CellChatDB.human
```

Example 24 (unknown):
```unknown
CellChatDB.mouse
```

Example 25 (r):
```r
CellChatDB.use <- res.multi$db.use
# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 26 (r):
```r
CellChatDB.use <- res.multi$db.use
# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 27 (unknown):
```unknown
object@data.signaling
```

Example 28 (unknown):
```unknown
projectData
```

Example 29 (unknown):
```unknown
computeCommunProb
```

Example 30 (unknown):
```unknown
raw.use = FALSE
```

Example 31 (unknown):
```unknown
computeCommunProb
```

Example 32 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat, variable.both = F)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 43
 
# project gene expression data onto PPI (Optional: when running it, USER should set `raw.use = FALSE` in the function `computeCommunProb()` in order to use the projected data)
# cellchat <- projectData(cellchat, PPI.mouse)
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 16.54874
```

Example 33 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat, variable.both = F)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 43
 
# project gene expression data onto PPI (Optional: when running it, USER should set `raw.use = FALSE` in the function `computeCommunProb()` in order to use the projected data)
# cellchat <- projectData(cellchat, PPI.mouse)
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 16.54874
```

Example 34 (unknown):
```unknown
computeCommunProb
```

Example 35 (unknown):
```unknown
type = "truncatedMean"
```

Example 36 (unknown):
```unknown
computeAveExpr
```

Example 37 (unknown):
```unknown
computeAveExpr(cellchat, features = c("CXCL12","CXCR4"), type =  "truncatedMean", trim = 0.1)
```

Example 38 (unknown):
```unknown
truncatedMean
```

Example 39 (unknown):
```unknown
computeCommunProb
```

Example 40 (unknown):
```unknown
truncatedMean
```

Example 41 (unknown):
```unknown
scale.distance
```

Example 42 (unknown):
```unknown
?computeCommunProb
```

Example 43 (unknown):
```unknown
contact.range
```

Example 44 (unknown):
```unknown
contact.dependent = TRUE
```

Example 45 (unknown):
```unknown
contact.range = 10
```

Example 46 (unknown):
```unknown
contact.range = 100
```

Example 47 (unknown):
```unknown
Cell-Cell Contact
```

Example 48 (unknown):
```unknown
contact.dependent = FALSE
```

Example 49 (unknown):
```unknown
contact.range = NULL
```

Example 50 (r):
```r
ptm = Sys.time()

cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1,
                              distance.use = TRUE, interaction.range = 250, scale.distance = 0.01,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data using distances as constraints of the computed communication probability <<< [2025-04-16 16:54:38.343122]"
#> The input L-R pairs have both secreted signaling and contact-dependent signaling. Run CellChat in a contact-dependent manner for `Cell-Cell Contact` signaling, and in a diffusion manner based on the `interaction.range` for other L-R pairs. 
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2025-04-16 16:54:44.828905]"
```

Example 51 (r):
```r
ptm = Sys.time()

cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1,
                              distance.use = TRUE, interaction.range = 250, scale.distance = 0.01,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data using distances as constraints of the computed communication probability <<< [2025-04-16 16:54:38.343122]"
#> The input L-R pairs have both secreted signaling and contact-dependent signaling. Run CellChat in a contact-dependent manner for `Cell-Cell Contact` signaling, and in a diffusion manner based on the `interaction.range` for other L-R pairs. 
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2025-04-16 16:54:44.828905]"
```

Example 52 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
```

Example 53 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
```

Example 54 (unknown):
```unknown
subsetCommunication
```

Example 55 (unknown):
```unknown
df.net <- subsetCommunication(cellchat)
```

Example 56 (unknown):
```unknown
slot.name = "netP"
```

Example 57 (unknown):
```unknown
df.net <- subsetCommunication(cellchat, sources.use = c(1,2), targets.use = c(4,5))
```

Example 58 (unknown):
```unknown
df.net <- subsetCommunication(cellchat, signaling = c("WNT", "TGFb"))
```

Example 59 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 60 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 61 (unknown):
```unknown
sources.use
```

Example 62 (unknown):
```unknown
targets.use
```

Example 63 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 7.520704
```

Example 64 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 7.520704
```

Example 65 (unknown):
```unknown
circle plot
```

Example 66 (unknown):
```unknown
spatial plot
```

Example 67 (unknown):
```unknown
netVisual_aggregate
```

Example 68 (unknown):
```unknown
netVisual_individual
```

Example 69 (unknown):
```unknown
cellchat@netP$pathways
```

Example 70 (r):
```r
pathways.show <- c("IL16") 
# Chord diagram
par(mfrow=c(1,1), xpd = TRUE) # `xpd = TRUE` should be added to show the title
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "chord", scale = T)
```

Example 71 (r):
```r
pathways.show <- c("IL16") 
# Chord diagram
par(mfrow=c(1,1), xpd = TRUE) # `xpd = TRUE` should be added to show the title
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "chord", scale = T)
```

Example 72 (r):
```r
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 7.658171
```

Example 73 (r):
```r
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 7.658171
```

Example 74 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-1') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-2') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-3') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-4') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 4, height = 2.5, font.size = 10)
```

Example 75 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-1') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-2') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-3') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
#> Warning: UNRELIABLE VALUE: One of the 'future.apply' iterations
#> ('future_sapply-4') unexpectedly generated random numbers without declaring so.
#> There is a risk that those random numbers are not statistically sound and the
#> overall results might be invalid. To fix this, specify 'future.seed=TRUE'. This
#> ensures that proper, parallel-safe random numbers are produced via the
#> L'Ecuyer-CMRG method. To disable this check, use 'future.seed = NULL', or set
#> option 'future.rng.onMisuse' to "ignore".
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 4, height = 2.5, font.size = 10)
```

Example 76 (r):
```r
# Take an input of a few genes
gg1 <- spatialFeaturePlot(cellchat, features = c("Il16"), point.size = 0.8, color.heatmap = "Reds", direction = 1, show.legend = F)
gg2 <- spatialFeaturePlot(cellchat, features = c("CD4"), point.size = 0.8, color.heatmap = "Blues", direction = 1, show.legend = F)
patchwork::wrap_plots(gg1, gg2, ncol =2)
```

Example 77 (r):
```r
# Take an input of a few genes
gg1 <- spatialFeaturePlot(cellchat, features = c("Il16"), point.size = 0.8, color.heatmap = "Reds", direction = 1, show.legend = F)
gg2 <- spatialFeaturePlot(cellchat, features = c("CD4"), point.size = 0.8, color.heatmap = "Blues", direction = 1, show.legend = F)
patchwork::wrap_plots(gg1, gg2, ncol =2)
```

Example 78 (r):
```r
# Take an input of a ligand-receptor pair
# spatialFeaturePlot(cellchat, pairLR.use = "IL16_CD4", point.size = 0.5, do.binary = FALSE, cutoff = NULL, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 79 (r):
```r
# Take an input of a ligand-receptor pair
# spatialFeaturePlot(cellchat, pairLR.use = "IL16_CD4", point.size = 0.5, do.binary = FALSE, cutoff = NULL, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 80 (r):
```r
saveRDS(cellchat, file = "cellchat_SPOTS_mouse_spleen.rds")
```

Example 81 (r):
```r
saveRDS(cellchat, file = "cellchat_SPOTS_mouse_spleen.rds")
```

Example 82 (r):
```r
runCellChatApp(cellchat)
```

Example 83 (r):
```r
runCellChatApp(cellchat)
```

Example 84 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#> [1] patchwork_1.3.0     CellChat_2.2.0      Biobase_2.60.0     
#> [4] BiocGenerics_0.46.0 ggplot2_3.5.1       igraph_1.3.5       
#> [7] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] pbapply_1.7-2         rlang_1.1.1           magrittr_2.0.3       
#>   [4] clue_0.3-64           GetoptLong_1.0.5      gridBase_0.4-7       
#>   [7] matrixStats_1.0.0     compiler_4.3.1        systemfonts_1.0.4    
#>  [10] png_0.1-8             vctrs_0.6.3           reshape2_1.4.4       
#>  [13] ggalluvial_0.12.5     stringr_1.5.0         pkgconfig_2.0.3      
#>  [16] shape_1.4.6           crayon_1.5.2          fastmap_1.1.1        
#>  [19] magick_2.8.1          backports_1.4.1       ellipsis_0.3.2       
#>  [22] labeling_0.4.3        utf8_1.2.3            promises_1.2.1       
#>  [25] rmarkdown_2.24        network_1.18.1        purrr_1.0.2          
#>  [28] xfun_0.40             cachem_1.0.8          jsonlite_1.8.7       
#>  [31] highr_0.10            later_1.3.1           BiocParallel_1.34.2  
#>  [34] irlba_2.3.5.1         broom_1.0.5           parallel_4.3.1       
#>  [37] cluster_2.1.4         R6_2.5.1              bslib_0.5.1          
#>  [40] stringi_1.7.12        RColorBrewer_1.1-3    reticulate_1.31      
#>  [43] parallelly_1.36.0     car_3.1-2             jquerylib_0.1.4      
#>  [46] Rcpp_1.0.11.6         iterators_1.0.14      knitr_1.43           
#>  [49] future.apply_1.11.0   IRanges_2.34.1        FNN_1.1.3.2          
#>  [52] httpuv_1.6.11         Matrix_1.6-5          tidyselect_1.2.0     
#>  [55] abind_1.4-5           rstudioapi_0.15.0     yaml_2.3.7           
#>  [58] doParallel_1.0.17     codetools_0.2-19      listenv_0.9.0        
#>  [61] lattice_0.21-8        tibble_3.2.1          plyr_1.8.8           
#>  [64] shiny_1.7.5           withr_2.5.0           coda_0.19-4          
#>  [67] evaluate_0.21         future_1.33.0         circlize_0.4.16      
#>  [70] pillar_1.9.0          BiocManager_1.30.22   ggpubr_0.6.0         
#>  [73] carData_3.0-5         rngtools_1.5.2        foreach_1.5.2        
#>  [76] stats4_4.3.1          generics_0.1.3        S4Vectors_0.38.1     
#>  [79] munsell_0.5.0         scales_1.3.0          NMF_0.26             
#>  [82] ggnetwork_0.5.12      globals_0.16.2        xtable_1.8-4         
#>  [85] glue_1.6.2            tools_4.3.1           data.table_1.14.9    
#>  [88] BiocNeighbors_1.18.0  RSpectra_0.16-1       ggsignif_0.6.4       
#>  [91] registry_0.5-1        Cairo_1.6-2           cowplot_1.1.1        
#>  [94] grid_4.3.1            tidyr_1.3.0           colorspace_2.1-0     
#>  [97] presto_1.0.0          cli_3.6.1             fansi_1.0.4          
#> [100] svglite_2.1.1         ComplexHeatmap_2.15.4 gtable_0.3.4         
#> [103] rstatix_0.7.2.999     sass_0.4.7            digest_0.6.33        
#> [106] ggrepel_0.9.3         sna_2.7-1             farver_2.1.1         
#> [109] rjson_0.2.21          htmltools_0.5.6       lifecycle_1.0.3      
#> [112] statnet.common_4.9.0  GlobalOptions_0.1.2   mime_0.12
```

Example 85 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#> [1] patchwork_1.3.0     CellChat_2.2.0      Biobase_2.60.0     
#> [4] BiocGenerics_0.46.0 ggplot2_3.5.1       igraph_1.3.5       
#> [7] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] pbapply_1.7-2         rlang_1.1.1           magrittr_2.0.3       
#>   [4] clue_0.3-64           GetoptLong_1.0.5      gridBase_0.4-7       
#>   [7] matrixStats_1.0.0     compiler_4.3.1        systemfonts_1.0.4    
#>  [10] png_0.1-8             vctrs_0.6.3           reshape2_1.4.4       
#>  [13] ggalluvial_0.12.5     stringr_1.5.0         pkgconfig_2.0.3      
#>  [16] shape_1.4.6           crayon_1.5.2          fastmap_1.1.1        
#>  [19] magick_2.8.1          backports_1.4.1       ellipsis_0.3.2       
#>  [22] labeling_0.4.3        utf8_1.2.3            promises_1.2.1       
#>  [25] rmarkdown_2.24        network_1.18.1        purrr_1.0.2          
#>  [28] xfun_0.40             cachem_1.0.8          jsonlite_1.8.7       
#>  [31] highr_0.10            later_1.3.1           BiocParallel_1.34.2  
#>  [34] irlba_2.3.5.1         broom_1.0.5           parallel_4.3.1       
#>  [37] cluster_2.1.4         R6_2.5.1              bslib_0.5.1          
#>  [40] stringi_1.7.12        RColorBrewer_1.1-3    reticulate_1.31      
#>  [43] parallelly_1.36.0     car_3.1-2             jquerylib_0.1.4      
#>  [46] Rcpp_1.0.11.6         iterators_1.0.14      knitr_1.43           
#>  [49] future.apply_1.11.0   IRanges_2.34.1        FNN_1.1.3.2          
#>  [52] httpuv_1.6.11         Matrix_1.6-5          tidyselect_1.2.0     
#>  [55] abind_1.4-5           rstudioapi_0.15.0     yaml_2.3.7           
#>  [58] doParallel_1.0.17     codetools_0.2-19      listenv_0.9.0        
#>  [61] lattice_0.21-8        tibble_3.2.1          plyr_1.8.8           
#>  [64] shiny_1.7.5           withr_2.5.0           coda_0.19-4          
#>  [67] evaluate_0.21         future_1.33.0         circlize_0.4.16      
#>  [70] pillar_1.9.0          BiocManager_1.30.22   ggpubr_0.6.0         
#>  [73] carData_3.0-5         rngtools_1.5.2        foreach_1.5.2        
#>  [76] stats4_4.3.1          generics_0.1.3        S4Vectors_0.38.1     
#>  [79] munsell_0.5.0         scales_1.3.0          NMF_0.26             
#>  [82] ggnetwork_0.5.12      globals_0.16.2        xtable_1.8-4         
#>  [85] glue_1.6.2            tools_4.3.1           data.table_1.14.9    
#>  [88] BiocNeighbors_1.18.0  RSpectra_0.16-1       ggsignif_0.6.4       
#>  [91] registry_0.5-1        Cairo_1.6-2           cowplot_1.1.1        
#>  [94] grid_4.3.1            tidyr_1.3.0           colorspace_2.1-0     
#>  [97] presto_1.0.0          cli_3.6.1             fansi_1.0.4          
#> [100] svglite_2.1.1         ComplexHeatmap_2.15.4 gtable_0.3.4         
#> [103] rstatix_0.7.2.999     sass_0.4.7            digest_0.6.33        
#> [106] ggrepel_0.9.3         sna_2.7-1             farver_2.1.1         
#> [109] rjson_0.2.21          htmltools_0.5.6       lifecycle_1.0.3      
#> [112] statnet.common_4.9.0  GlobalOptions_0.1.2   mime_0.12
```

---

## CellChat analysis of multiple spatial transcriptomics datasets

**URL:** http://127.0.0.1:9160/tutorials_html/CellChat_analysis_of_multiple_spatial_transcriptomics_datasets.html

**Contents:**
- CellChat analysis of multiple spatial transcriptomics datasets
    - Suoqin Jin
    - 22 February, 2024
- Load the required libraries
- Part I: Data input & processing and initialization of CellChat object
- Load data
- Create a CellChat object
- Set the ligand-receptor interaction database
- Preprocessing the expression data for cell-cell communication analysis
- Part II: Inference of cell-cell communication network
- Compute the communication probability and infer cellular communication network
- Infer the cell-cell communication at a signaling pathway level
- Calculate the aggregated cell-cell communication network
- Part III: Visualization of cell-cell communication network
  - Compute the contribution of each ligand-receptor pair to the overall signaling pathway
- Part V: Save the CellChat object

This vignette outlines the steps of inference, analysis and visualization of cell-cell communication network for multiple spatial transcriptomics datasets using CellChat. We showcase CellChat’s application to multiple spatial transcriptomics datasets by applying it to two replicates from human spatial intestine datasets, which were downloaded from https://simmonslab.shinyapps.io/FetalAtlasDataPortal/.

Below we briefly describe the key steps of applying CellChat to multiple spatial transcriptomics datasets. Please check the vignette of applying CellChat to an individual spatially resolved transcriptomics dataset for detailed descriptions of the methods and steps, and check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed descriptions of applying CellChat to different types of spatial transcriptomics data.

NB: If USERS load previously calculated CellChat object (version < 2.1.0), please update the object via updateCellChat

To infer the cell state-specific communications, we identify over-expressed ligands or receptors in one cell group and then identify over-expressed ligand-receptor interactions if either ligand or receptor is over-expressed.

Users can filter out the cell-cell communication if there are only few cells in certain cell groups. By default, the minimum number of cells required in each cell group for cell-cell communication is 10.

CellChat computes the communication probability on signaling pathway level by summarizing the communication probabilities of all ligands-receptors interactions associated with each signaling pathway.

NB: The inferred intercellular communication network of each ligand-receptor pair and each signaling pathway is stored in the slot ‘net’ and ‘netP’, respectively.

We can calculate the aggregated cell-cell communication network by counting the number of links or summarizing the communication probability.

We can also visualize the aggregated cell-cell communication network. For example, showing the number of interactions or the total interaction strength (weights) between any two cell groups using circle plot or heatmap plot.

Upon infering the cell-cell communication network, CellChat provides various functionality for further data exploration, analysis, and visualization. Here we only showcase the circle plot and the new spatial plot.

Visualization of cell-cell communication at different levels: One can visualize the inferred communication network of signaling pathways using netVisual_aggregate, and visualize the inferred communication networks of individual L-R pairs associated with that signaling pathway using netVisual_individual.

Here we take input of one signaling pathway as an example. All the signaling pathways showing significant communications can be accessed by cellchat@netP$pathways.

Compute and visualize the network centrality scores:

When visualizing gene expression distribution on tissue using spatialFeaturePlot, users also need to provide the sample.use as an input.

NB: Upon infering the intercellular communication network from spatial transcriptomics data, CellChat’s various functionality can be used for further data exploration, analysis, and visualization. Please check other functionalities in the basic tutorial of CellChat and comparison analysis across different conditions

**Examples:**

Example 1 (r):
```r
ptm = Sys.time()
library(CellChat)
library(patchwork)
```

Example 2 (r):
```r
ptm = Sys.time()
library(CellChat)
library(patchwork)
```

Example 3 (r):
```r
# Here we load two Seurat objects of two replicates from 10X Visium human intestine dataset
library(Seurat)
#> Loading required package: SeuratObject
#> Loading required package: sp
#> The legacy packages maptools, rgdal, and rgeos, underpinning the sp package,
#> which was just loaded, were retired in October 2023.
#> Please refer to R-spatial evolution reports for details, especially
#> https://r-spatial.org/r/2023/05/15/evolution4.html.
#> It may be desirable to make the sf package available;
#> package maintainers should consider adding sf to Suggests:.
#> 'SeuratObject' was built with package 'Matrix' 1.6.3 but the current
#> version is 1.6.5; it is recomended that you reinstall 'SeuratObject' as
#> the ABI for 'Matrix' may have changed
#> 
#> Attaching package: 'SeuratObject'
#> The following object is masked from 'package:BiocGenerics':
#> 
#>     intersect
#> The following object is masked from 'package:base':
#> 
#>     intersect
#> 
#> Attaching package: 'Seurat'
#> The following object is masked from 'package:igraph':
#> 
#>     components
seu1 <- readRDS("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/Spatial_A1_adult_with_predictions.RDS")
seu1
#> An object of class Seurat 
#> 16005 features across 2649 samples within 4 assays 
#> Active assay: SCT (15882 features, 3000 variable features)
#>  3 layers present: counts, data, scale.data
#>  3 other assays present: Spatial, fetal.predictions, adult.predictions
#>  2 dimensional reductions calculated: pca, umap
#>  1 image present: slice1
seu2 <- readRDS("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/Spatial_A2_adult_with_predictions.RDS")
seu2
#> An object of class Seurat 
#> 50173 features across 2316 samples within 4 assays 
#> Active assay: SCT (16514 features, 3000 variable features)
#>  3 layers present: counts, data, scale.data
#>  3 other assays present: Spatial, fetal.predictions, adult.predictions
#>  2 dimensional reductions calculated: pca, umap
#>  1 image present: slice1

# assign label to each spot based on the maximum predicted probabilities
assignLabels <- function(object, prediction = "predictions") {
  pred <- object[[prediction]]@data
  pred <- pred[1:(nrow(pred)-1), ]
  # label each spot based on the maximum prediction probability
  labels = rownames(pred)[apply(pred, 2, which.max)]
  names(labels) <- colnames(pred)
  object$labels <- factor(labels)
  Idents(object) <- "labels"
  return(object)
}
seu1 <- assignLabels(seu1, prediction = "adult.predictions")
seu2 <- assignLabels(seu2, prediction = "adult.predictions")

# show the image and annotated spots
color.use <- scPalette(nlevels(seu1)); names(color.use) <- levels(seu1)
p1 <- Seurat::SpatialDimPlot(seu1, label = F, label.size = 3, cols = color.use)
color.use <- scPalette(nlevels(seu2)); names(color.use) <- levels(seu2)
p2 <- Seurat::SpatialDimPlot(seu2, label = F, label.size = 3, cols = color.use) + NoLegend()
p1 + p2
```

Example 4 (r):
```r
# Here we load two Seurat objects of two replicates from 10X Visium human intestine dataset
library(Seurat)
#> Loading required package: SeuratObject
#> Loading required package: sp
#> The legacy packages maptools, rgdal, and rgeos, underpinning the sp package,
#> which was just loaded, were retired in October 2023.
#> Please refer to R-spatial evolution reports for details, especially
#> https://r-spatial.org/r/2023/05/15/evolution4.html.
#> It may be desirable to make the sf package available;
#> package maintainers should consider adding sf to Suggests:.
#> 'SeuratObject' was built with package 'Matrix' 1.6.3 but the current
#> version is 1.6.5; it is recomended that you reinstall 'SeuratObject' as
#> the ABI for 'Matrix' may have changed
#> 
#> Attaching package: 'SeuratObject'
#> The following object is masked from 'package:BiocGenerics':
#> 
#>     intersect
#> The following object is masked from 'package:base':
#> 
#>     intersect
#> 
#> Attaching package: 'Seurat'
#> The following object is masked from 'package:igraph':
#> 
#>     components
seu1 <- readRDS("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/Spatial_A1_adult_with_predictions.RDS")
seu1
#> An object of class Seurat 
#> 16005 features across 2649 samples within 4 assays 
#> Active assay: SCT (15882 features, 3000 variable features)
#>  3 layers present: counts, data, scale.data
#>  3 other assays present: Spatial, fetal.predictions, adult.predictions
#>  2 dimensional reductions calculated: pca, umap
#>  1 image present: slice1
seu2 <- readRDS("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/Spatial_A2_adult_with_predictions.RDS")
seu2
#> An object of class Seurat 
#> 50173 features across 2316 samples within 4 assays 
#> Active assay: SCT (16514 features, 3000 variable features)
#>  3 layers present: counts, data, scale.data
#>  3 other assays present: Spatial, fetal.predictions, adult.predictions
#>  2 dimensional reductions calculated: pca, umap
#>  1 image present: slice1

# assign label to each spot based on the maximum predicted probabilities
assignLabels <- function(object, prediction = "predictions") {
  pred <- object[[prediction]]@data
  pred <- pred[1:(nrow(pred)-1), ]
  # label each spot based on the maximum prediction probability
  labels = rownames(pred)[apply(pred, 2, which.max)]
  names(labels) <- colnames(pred)
  object$labels <- factor(labels)
  Idents(object) <- "labels"
  return(object)
}
seu1 <- assignLabels(seu1, prediction = "adult.predictions")
seu2 <- assignLabels(seu2, prediction = "adult.predictions")

# show the image and annotated spots
color.use <- scPalette(nlevels(seu1)); names(color.use) <- levels(seu1)
p1 <- Seurat::SpatialDimPlot(seu1, label = F, label.size = 3, cols = color.use)
color.use <- scPalette(nlevels(seu2)); names(color.use) <- levels(seu2)
p2 <- Seurat::SpatialDimPlot(seu2, label = F, label.size = 3, cols = color.use) + NoLegend()
p1 + p2
```

Example 5 (r):
```r
# Prepare input data for CelChat analysis
data.input1 = Seurat::GetAssayData(seu1, slot = "data", assay = "SCT") # normalized data matrix
#> Warning: The `slot` argument of `GetAssayData()` is deprecated as of SeuratObject 5.0.0.
#> ℹ Please use the `layer` argument instead.
#> This warning is displayed once every 8 hours.
#> Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
#> generated.
data.input2 = Seurat::GetAssayData(seu2, slot = "data", assay = "SCT") 

genes.common <- intersect(rownames(data.input1), rownames(data.input2))
colnames(data.input1) <- paste0("A1_", colnames(data.input1))
colnames(data.input2) <- paste0("A2_", colnames(data.input2))
data.input <- cbind(data.input1[genes.common, ], data.input2[genes.common, ])

# define the meta data
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta1 = data.frame(labels = Idents(seu1), samples = "A1") # manually create a dataframe consisting of the cell labels
meta2 = data.frame(labels = Idents(seu2), samples = "A2") 

meta <- rbind(meta1, meta2)
rownames(meta) <- colnames(data.input)
# a factor level should be defined for the `meta$labels` and `meta$samples`
meta$labels <- factor(meta$labels, levels = levels(Idents(seu1)))
meta$samples <- factor(meta$samples, levels = c("A1", "A2"))
unique(meta$labels) # check the cell labels
#>  [1] Myofibroblasts        Cycling Cells         Undifferentiated     
#>  [4] Glial                 DC2                   B-Cells              
#>  [7] Goblets               T-Cells               Plasma Cells         
#> [10] Colonocytes           Crypt Top Colonocytes ILCs                 
#> [13] Mast Cells            BEST4+/OTOP2+ Cell    NK                   
#> [16] Endothelial 2         Enteroendocrines      Stromal 3            
#> [19] Stromal 1             Stromal 2             Pericytes            
#> [22] Endothelial 1         DC1                   Macrophages&Monocytes
#> [25] Stromal 4            
#> 25 Levels: B-Cells BEST4+/OTOP2+ Cell Colonocytes ... Undifferentiated
unique(meta$samples) # check the sample labels
#> [1] A1 A2
#> Levels: A1 A2

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs1 = Seurat::GetTissueCoordinates(seu1, scale = NULL, cols = c("imagerow", "imagecol")) 
spatial.locs2 = Seurat::GetTissueCoordinates(seu2, scale = NULL, cols = c("imagerow", "imagecol")) 
spatial.locs <- rbind(spatial.locs1, spatial.locs2)
rownames(spatial.locs) <- colnames(data.input)

# Scale factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors1 = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-intestinalA1", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor1 = spot.size/scalefactors1$spot_diameter_fullres
spatial.factors1 = data.frame(ratio = conversion.factor1, tol = spot.size/2)

scalefactors2 = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-intestinalA2", 'scalefactors_json.json'))
conversion.factor2 = spot.size/scalefactors2$spot_diameter_fullres
spatial.factors2 = data.frame(ratio = conversion.factor2, tol = spot.size/2)

spatial.factors <- rbind(spatial.factors1, spatial.factors2)
rownames(spatial.factors) <- c("A1", "A2")
```

Example 6 (r):
```r
# Prepare input data for CelChat analysis
data.input1 = Seurat::GetAssayData(seu1, slot = "data", assay = "SCT") # normalized data matrix
#> Warning: The `slot` argument of `GetAssayData()` is deprecated as of SeuratObject 5.0.0.
#> ℹ Please use the `layer` argument instead.
#> This warning is displayed once every 8 hours.
#> Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
#> generated.
data.input2 = Seurat::GetAssayData(seu2, slot = "data", assay = "SCT") 

genes.common <- intersect(rownames(data.input1), rownames(data.input2))
colnames(data.input1) <- paste0("A1_", colnames(data.input1))
colnames(data.input2) <- paste0("A2_", colnames(data.input2))
data.input <- cbind(data.input1[genes.common, ], data.input2[genes.common, ])

# define the meta data
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta1 = data.frame(labels = Idents(seu1), samples = "A1") # manually create a dataframe consisting of the cell labels
meta2 = data.frame(labels = Idents(seu2), samples = "A2") 

meta <- rbind(meta1, meta2)
rownames(meta) <- colnames(data.input)
# a factor level should be defined for the `meta$labels` and `meta$samples`
meta$labels <- factor(meta$labels, levels = levels(Idents(seu1)))
meta$samples <- factor(meta$samples, levels = c("A1", "A2"))
unique(meta$labels) # check the cell labels
#>  [1] Myofibroblasts        Cycling Cells         Undifferentiated     
#>  [4] Glial                 DC2                   B-Cells              
#>  [7] Goblets               T-Cells               Plasma Cells         
#> [10] Colonocytes           Crypt Top Colonocytes ILCs                 
#> [13] Mast Cells            BEST4+/OTOP2+ Cell    NK                   
#> [16] Endothelial 2         Enteroendocrines      Stromal 3            
#> [19] Stromal 1             Stromal 2             Pericytes            
#> [22] Endothelial 1         DC1                   Macrophages&Monocytes
#> [25] Stromal 4            
#> 25 Levels: B-Cells BEST4+/OTOP2+ Cell Colonocytes ... Undifferentiated
unique(meta$samples) # check the sample labels
#> [1] A1 A2
#> Levels: A1 A2

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs1 = Seurat::GetTissueCoordinates(seu1, scale = NULL, cols = c("imagerow", "imagecol")) 
spatial.locs2 = Seurat::GetTissueCoordinates(seu2, scale = NULL, cols = c("imagerow", "imagecol")) 
spatial.locs <- rbind(spatial.locs1, spatial.locs2)
rownames(spatial.locs) <- colnames(data.input)

# Scale factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors1 = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-intestinalA1", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor1 = spot.size/scalefactors1$spot_diameter_fullres
spatial.factors1 = data.frame(ratio = conversion.factor1, tol = spot.size/2)

scalefactors2 = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-intestinalA2", 'scalefactors_json.json'))
conversion.factor2 = spot.size/scalefactors2$spot_diameter_fullres
spatial.factors2 = data.frame(ratio = conversion.factor2, tol = spot.size/2)

spatial.factors <- rbind(spatial.factors1, spatial.factors2)
rownames(spatial.factors) <- c("A1", "A2")
```

Example 7 (unknown):
```unknown
updateCellChat
```

Example 8 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  B-Cells, BEST4+/OTOP2+ Cell, Colonocytes, Crypt Top Colonocytes, Cycling Cells, DC1, DC2, Endothelial 1, Endothelial 2, Enteroendocrines, Glial, Goblets, ILCs, Macrophages&Monocytes, Mast Cells, Myofibroblasts, NK, Pericytes, Plasma Cells, Stromal 1, Stromal 2, Stromal 3, Stromal 4, T-Cells, Undifferentiated
cellchat
#> An object of class CellChat created from a single dataset 
#>  15609 genes.
#>  4965 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                       x_cent y_cent
#> A1_AAACAAGTATCTCCCA-1   4372   5303
#> A1_AAACAGAGCGACTCCT-1   1753   4960
#> A1_AAACATTTCCCGGATT-1   5173   5097
#> A1_AAACCACTACACAGAT-1    949   5919
#> A1_AAACCCGAACGAAATC-1   4006   5846
#> A1_AAACCGGAAATGTTAA-1   4660   6225
```

Example 9 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  B-Cells, BEST4+/OTOP2+ Cell, Colonocytes, Crypt Top Colonocytes, Cycling Cells, DC1, DC2, Endothelial 1, Endothelial 2, Enteroendocrines, Glial, Goblets, ILCs, Macrophages&Monocytes, Mast Cells, Myofibroblasts, NK, Pericytes, Plasma Cells, Stromal 1, Stromal 2, Stromal 3, Stromal 4, T-Cells, Undifferentiated
cellchat
#> An object of class CellChat created from a single dataset 
#>  15609 genes.
#>  4965 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                       x_cent y_cent
#> A1_AAACAAGTATCTCCCA-1   4372   5303
#> A1_AAACAGAGCGACTCCT-1   1753   4960
#> A1_AAACATTTCCCGGATT-1   5173   5097
#> A1_AAACCACTACACAGAT-1    949   5919
#> A1_AAACCCGAACGAAATC-1   4006   5846
#> A1_AAACCGGAAATGTTAA-1   4660   6225
```

Example 10 (r):
```r
CellChatDB <- CellChatDB.human # use CellChatDB.human if running on human data

# use a subset of CellChatDB for cell-cell communication analysis
CellChatDB.use <- subsetDB(CellChatDB, search = "Secreted Signaling", key = "annotation") # use Secreted Signaling
# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 11 (r):
```r
CellChatDB <- CellChatDB.human # use CellChatDB.human if running on human data

# use a subset of CellChatDB for cell-cell communication analysis
CellChatDB.use <- subsetDB(CellChatDB, search = "Secreted Signaling", key = "annotation") # use Secreted Signaling
# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 12 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 422
 
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 20.40818
```

Example 13 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 422
 
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 20.40818
```

Example 14 (r):
```r
ptm = Sys.time()
cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1, 
                              distance.use = FALSE, interaction.range = 250, scale.distance = NULL,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data without distance values as constraints of the computed communication probability <<< [2024-02-22 12:06:15.985272]"
#> Molecules of the input L-R pairs are diffusible. Run CellChat in a diffusion manner based on the `interaction.range`.
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2024-02-22 12:09:10.370361]"
```

Example 15 (r):
```r
ptm = Sys.time()
cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1, 
                              distance.use = FALSE, interaction.range = 250, scale.distance = NULL,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data without distance values as constraints of the computed communication probability <<< [2024-02-22 12:06:15.985272]"
#> Molecules of the input L-R pairs are diffusible. Run CellChat in a diffusion manner based on the `interaction.range`.
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2024-02-22 12:09:10.370361]"
```

Example 16 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
#> The cell-cell communication related with the following cell groups are excluded due to the few number of cells:  Stromal 4 !     0.0% interactions are removed!
```

Example 17 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
#> The cell-cell communication related with the following cell groups are excluded due to the few number of cells:  Stromal 4 !     0.0% interactions are removed!
```

Example 18 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 19 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 20 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 188.3582
```

Example 21 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 188.3582
```

Example 22 (r):
```r
ptm = Sys.time()

groupSize <- as.numeric(table(cellchat@idents))
par(mfrow = c(1,2), xpd=TRUE)
netVisual_circle(cellchat@net$count, vertex.weight = rowSums(cellchat@net$count), weight.scale = T, label.edge= F, title.name = "Number of interactions")
netVisual_circle(cellchat@net$weight, vertex.weight = rowSums(cellchat@net$weight), weight.scale = T, label.edge= F, title.name = "Interaction weights/strength")
```

Example 23 (r):
```r
ptm = Sys.time()

groupSize <- as.numeric(table(cellchat@idents))
par(mfrow = c(1,2), xpd=TRUE)
netVisual_circle(cellchat@net$count, vertex.weight = rowSums(cellchat@net$count), weight.scale = T, label.edge= F, title.name = "Number of interactions")
netVisual_circle(cellchat@net$weight, vertex.weight = rowSums(cellchat@net$weight), weight.scale = T, label.edge= F, title.name = "Interaction weights/strength")
```

Example 24 (r):
```r
netVisual_heatmap(cellchat, measure = "count", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 25 (r):
```r
netVisual_heatmap(cellchat, measure = "count", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 26 (r):
```r
#netVisual_heatmap(cellchat, measure = "weight", color.heatmap = "Blues")
```

Example 27 (r):
```r
#netVisual_heatmap(cellchat, measure = "weight", color.heatmap = "Blues")
```

Example 28 (unknown):
```unknown
circle plot
```

Example 29 (unknown):
```unknown
spatial plot
```

Example 30 (unknown):
```unknown
netVisual_aggregate
```

Example 31 (unknown):
```unknown
netVisual_individual
```

Example 32 (unknown):
```unknown
cellchat@netP$pathways
```

Example 33 (r):
```r
pathways.show <- c("EGF") 
# Circle plot
par(mfrow=c(1,1), xpd=TRUE)
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "circle")
```

Example 34 (r):
```r
pathways.show <- c("EGF") 
# Circle plot
par(mfrow=c(1,1), xpd=TRUE)
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "circle")
```

Example 35 (r):
```r
# Spatial plot
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, sample.use = "A1", layout = "spatial", edge.width.max = 2, vertex.size.max = 1, alpha.image = 0.2, vertex.label.cex = 0)
```

Example 36 (r):
```r
# Spatial plot
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, sample.use = "A1", layout = "spatial", edge.width.max = 2, vertex.size.max = 1, alpha.image = 0.2, vertex.label.cex = 0)
```

Example 37 (r):
```r
# Setting `vertex.label.cex = 0` to hide the labels on the spatial plot
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 1.140493
```

Example 38 (r):
```r
# Setting `vertex.label.cex = 0` to hide the labels on the spatial plot
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 1.140493
```

Example 39 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 8, height = 2.5, font.size = 10)
```

Example 40 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 8, height = 2.5, font.size = 10)
```

Example 41 (r):
```r
# USER can show this information on the spatial transcriptomics when visualizing a signaling network, e.g., bigger circle indicates larger incoming signaling
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, sample.use = "A1", layout = "spatial", edge.width.max = 2, alpha.image = 0.2, vertex.weight = "incoming", vertex.size.max = 6, vertex.label.cex = 0)
```

Example 42 (r):
```r
# USER can show this information on the spatial transcriptomics when visualizing a signaling network, e.g., bigger circle indicates larger incoming signaling
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, sample.use = "A1", layout = "spatial", edge.width.max = 2, alpha.image = 0.2, vertex.weight = "incoming", vertex.size.max = 6, vertex.label.cex = 0)
```

Example 43 (r):
```r
netAnalysis_contribution(cellchat, signaling = pathways.show)
```

Example 44 (r):
```r
netAnalysis_contribution(cellchat, signaling = pathways.show)
```

Example 45 (unknown):
```unknown
spatialFeaturePlot
```

Example 46 (r):
```r
# Take an input of a few genes
spatialFeaturePlot(cellchat, features = c("AREG","EGFR"), sample.use = "A1", point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 47 (r):
```r
# Take an input of a few genes
spatialFeaturePlot(cellchat, features = c("AREG","EGFR"), sample.use = "A1", point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 48 (r):
```r
spatialFeaturePlot(cellchat, features = c("AREG","EGFR"), sample.use = "A2",point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 49 (r):
```r
spatialFeaturePlot(cellchat, features = c("AREG","EGFR"), sample.use = "A2",point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 50 (r):
```r
# Take an input of a ligand-receptor pair
spatialFeaturePlot(cellchat, pairLR.use = "AREG_EGFR", sample.use = "A1", point.size = 0.5, do.binary = FALSE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
#> Applying a cutoff of  0.05 to the values...
```

Example 51 (r):
```r
# Take an input of a ligand-receptor pair
spatialFeaturePlot(cellchat, pairLR.use = "AREG_EGFR", sample.use = "A1", point.size = 0.5, do.binary = FALSE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
#> Applying a cutoff of  0.05 to the values...
```

Example 52 (r):
```r
# Take an input of a ligand-receptor pair and show expression in binary
spatialFeaturePlot(cellchat, pairLR.use = "AREG_EGFR", sample.use = "A1", point.size = 1.5, do.binary = TRUE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 53 (r):
```r
# Take an input of a ligand-receptor pair and show expression in binary
spatialFeaturePlot(cellchat, pairLR.use = "AREG_EGFR", sample.use = "A1", point.size = 1.5, do.binary = TRUE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 54 (r):
```r
saveRDS(cellchat, file = "cellchat_human_intestine_ReplicatesA1A2.rds")
```

Example 55 (r):
```r
saveRDS(cellchat, file = "cellchat_human_intestine_ReplicatesA1A2.rds")
```

Example 56 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#>  [1] Seurat_5.0.1        SeuratObject_5.0.1  sp_2.1-0           
#>  [4] patchwork_1.1.3     CellChat_2.1.2      Biobase_2.60.0     
#>  [7] BiocGenerics_0.46.0 ggplot2_3.4.3       igraph_1.5.1       
#> [10] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] RcppAnnoy_0.0.21       splines_4.3.1          later_1.3.1           
#>   [4] tibble_3.2.1           polyclip_1.10-4        ggnetwork_0.5.12      
#>   [7] fastDummies_1.7.3      lifecycle_1.0.3        rstatix_0.7.2.999     
#>  [10] doParallel_1.0.17      globals_0.16.2         lattice_0.21-8        
#>  [13] MASS_7.3-60            backports_1.4.1        magrittr_2.0.3        
#>  [16] plotly_4.10.2          sass_0.4.7             rmarkdown_2.24        
#>  [19] jquerylib_0.1.4        yaml_2.3.7             httpuv_1.6.11         
#>  [22] NMF_0.26               sctransform_0.4.1      spam_2.9-1            
#>  [25] spatstat.sparse_3.0-2  reticulate_1.31        cowplot_1.1.1         
#>  [28] pbapply_1.7-2          RColorBrewer_1.1-3     abind_1.4-5           
#>  [31] Rtsne_0.16             purrr_1.0.2            presto_1.0.0          
#>  [34] circlize_0.4.16        IRanges_2.34.1         S4Vectors_0.38.1      
#>  [37] ggrepel_0.9.3          irlba_2.3.5.1          listenv_0.9.0         
#>  [40] spatstat.utils_3.0-3   goftest_1.2-3          RSpectra_0.16-1       
#>  [43] spatstat.random_3.1-5  fitdistrplus_1.1-11    parallelly_1.36.0     
#>  [46] svglite_2.1.1          leiden_0.4.3           codetools_0.2-19      
#>  [49] tidyselect_1.2.0       shape_1.4.6            farver_2.1.1          
#>  [52] matrixStats_1.0.0      stats4_4.3.1           spatstat.explore_3.2-1
#>  [55] jsonlite_1.8.7         GetoptLong_1.0.5       BiocNeighbors_1.18.0  
#>  [58] ellipsis_0.3.2         progressr_0.14.0       ggridges_0.5.4        
#>  [61] ggalluvial_0.12.5      survival_3.5-7         iterators_1.0.14      
#>  [64] systemfonts_1.0.4      foreach_1.5.2          tools_4.3.1           
#>  [67] sna_2.7-1              ica_1.0-3              Rcpp_1.0.11           
#>  [70] glue_1.6.2             gridExtra_2.3          xfun_0.40             
#>  [73] withr_2.5.0            BiocManager_1.30.22    fastmap_1.1.1         
#>  [76] fansi_1.0.4            digest_0.6.33          R6_2.5.1              
#>  [79] mime_0.12              colorspace_2.1-0       scattermore_1.2       
#>  [82] tensor_1.5             spatstat.data_3.0-1    utf8_1.2.3            
#>  [85] tidyr_1.3.0            generics_0.1.3         data.table_1.14.9     
#>  [88] FNN_1.1.3.2            httr_1.4.7             htmlwidgets_1.6.2     
#>  [91] uwot_0.1.16            pkgconfig_2.0.3        gtable_0.3.4          
#>  [94] registry_0.5-1         ComplexHeatmap_2.15.4  lmtest_0.9-40         
#>  [97] htmltools_0.5.6        carData_3.0-5          dotCall64_1.0-2       
#> [100] clue_0.3-64            scales_1.2.1           tidyverse_2.0.0       
#> [103] png_0.1-8              knitr_1.43             rstudioapi_0.15.0     
#> [106] reshape2_1.4.4         rjson_0.2.21           nlme_3.1-163          
#> [109] coda_0.19-4            statnet.common_4.9.0   cachem_1.0.8          
#> [112] zoo_1.8-12             GlobalOptions_0.1.2    stringr_1.5.0         
#> [115] KernSmooth_2.23-22     parallel_4.3.1         miniUI_0.1.1.1        
#> [118] pillar_1.9.0           grid_4.3.1             vctrs_0.6.3           
#> [121] RANN_2.6.1             promises_1.2.1         ggpubr_0.6.0          
#> [124] car_3.1-2              xtable_1.8-4           cluster_2.1.4         
#> [127] evaluate_0.21          magick_2.8.1           cli_3.6.1             
#> [130] compiler_4.3.1         rlang_1.1.1            crayon_1.5.2          
#> [133] rngtools_1.5.2         future.apply_1.11.0    ggsignif_0.6.4        
#> [136] labeling_0.4.3         plyr_1.8.8             stringi_1.7.12        
#> [139] deldir_1.0-9           viridisLite_0.4.2      network_1.18.1        
#> [142] gridBase_0.4-7         BiocParallel_1.34.2    munsell_0.5.0         
#> [145] lazyeval_0.2.2         spatstat.geom_3.2-4    Matrix_1.6-5          
#> [148] RcppHNSW_0.5.0         future_1.33.0          shiny_1.7.5           
#> [151] highr_0.10             ROCR_1.0-11            broom_1.0.5           
#> [154] bslib_0.5.1
```

Example 57 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#>  [1] Seurat_5.0.1        SeuratObject_5.0.1  sp_2.1-0           
#>  [4] patchwork_1.1.3     CellChat_2.1.2      Biobase_2.60.0     
#>  [7] BiocGenerics_0.46.0 ggplot2_3.4.3       igraph_1.5.1       
#> [10] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] RcppAnnoy_0.0.21       splines_4.3.1          later_1.3.1           
#>   [4] tibble_3.2.1           polyclip_1.10-4        ggnetwork_0.5.12      
#>   [7] fastDummies_1.7.3      lifecycle_1.0.3        rstatix_0.7.2.999     
#>  [10] doParallel_1.0.17      globals_0.16.2         lattice_0.21-8        
#>  [13] MASS_7.3-60            backports_1.4.1        magrittr_2.0.3        
#>  [16] plotly_4.10.2          sass_0.4.7             rmarkdown_2.24        
#>  [19] jquerylib_0.1.4        yaml_2.3.7             httpuv_1.6.11         
#>  [22] NMF_0.26               sctransform_0.4.1      spam_2.9-1            
#>  [25] spatstat.sparse_3.0-2  reticulate_1.31        cowplot_1.1.1         
#>  [28] pbapply_1.7-2          RColorBrewer_1.1-3     abind_1.4-5           
#>  [31] Rtsne_0.16             purrr_1.0.2            presto_1.0.0          
#>  [34] circlize_0.4.16        IRanges_2.34.1         S4Vectors_0.38.1      
#>  [37] ggrepel_0.9.3          irlba_2.3.5.1          listenv_0.9.0         
#>  [40] spatstat.utils_3.0-3   goftest_1.2-3          RSpectra_0.16-1       
#>  [43] spatstat.random_3.1-5  fitdistrplus_1.1-11    parallelly_1.36.0     
#>  [46] svglite_2.1.1          leiden_0.4.3           codetools_0.2-19      
#>  [49] tidyselect_1.2.0       shape_1.4.6            farver_2.1.1          
#>  [52] matrixStats_1.0.0      stats4_4.3.1           spatstat.explore_3.2-1
#>  [55] jsonlite_1.8.7         GetoptLong_1.0.5       BiocNeighbors_1.18.0  
#>  [58] ellipsis_0.3.2         progressr_0.14.0       ggridges_0.5.4        
#>  [61] ggalluvial_0.12.5      survival_3.5-7         iterators_1.0.14      
#>  [64] systemfonts_1.0.4      foreach_1.5.2          tools_4.3.1           
#>  [67] sna_2.7-1              ica_1.0-3              Rcpp_1.0.11           
#>  [70] glue_1.6.2             gridExtra_2.3          xfun_0.40             
#>  [73] withr_2.5.0            BiocManager_1.30.22    fastmap_1.1.1         
#>  [76] fansi_1.0.4            digest_0.6.33          R6_2.5.1              
#>  [79] mime_0.12              colorspace_2.1-0       scattermore_1.2       
#>  [82] tensor_1.5             spatstat.data_3.0-1    utf8_1.2.3            
#>  [85] tidyr_1.3.0            generics_0.1.3         data.table_1.14.9     
#>  [88] FNN_1.1.3.2            httr_1.4.7             htmlwidgets_1.6.2     
#>  [91] uwot_0.1.16            pkgconfig_2.0.3        gtable_0.3.4          
#>  [94] registry_0.5-1         ComplexHeatmap_2.15.4  lmtest_0.9-40         
#>  [97] htmltools_0.5.6        carData_3.0-5          dotCall64_1.0-2       
#> [100] clue_0.3-64            scales_1.2.1           tidyverse_2.0.0       
#> [103] png_0.1-8              knitr_1.43             rstudioapi_0.15.0     
#> [106] reshape2_1.4.4         rjson_0.2.21           nlme_3.1-163          
#> [109] coda_0.19-4            statnet.common_4.9.0   cachem_1.0.8          
#> [112] zoo_1.8-12             GlobalOptions_0.1.2    stringr_1.5.0         
#> [115] KernSmooth_2.23-22     parallel_4.3.1         miniUI_0.1.1.1        
#> [118] pillar_1.9.0           grid_4.3.1             vctrs_0.6.3           
#> [121] RANN_2.6.1             promises_1.2.1         ggpubr_0.6.0          
#> [124] car_3.1-2              xtable_1.8-4           cluster_2.1.4         
#> [127] evaluate_0.21          magick_2.8.1           cli_3.6.1             
#> [130] compiler_4.3.1         rlang_1.1.1            crayon_1.5.2          
#> [133] rngtools_1.5.2         future.apply_1.11.0    ggsignif_0.6.4        
#> [136] labeling_0.4.3         plyr_1.8.8             stringi_1.7.12        
#> [139] deldir_1.0-9           viridisLite_0.4.2      network_1.18.1        
#> [142] gridBase_0.4-7         BiocParallel_1.34.2    munsell_0.5.0         
#> [145] lazyeval_0.2.2         spatstat.geom_3.2-4    Matrix_1.6-5          
#> [148] RcppHNSW_0.5.0         future_1.33.0          shiny_1.7.5           
#> [151] highr_0.10             ROCR_1.0-11            broom_1.0.5           
#> [154] bslib_0.5.1
```

---

## CellChat analysis of multiple spatial transcriptomics datasets

**URL:** http://127.0.0.1:9160/tutorial/CellChat_analysis_of_multiple_spatial_transcriptomics_datasets.html

**Contents:**
- CellChat analysis of multiple spatial transcriptomics datasets
    - Suoqin Jin
    - 22 February, 2024
- Load the required libraries
- Part I: Data input & processing and initialization of CellChat object
- Load data
- Create a CellChat object
- Set the ligand-receptor interaction database
- Preprocessing the expression data for cell-cell communication analysis
- Part II: Inference of cell-cell communication network
- Compute the communication probability and infer cellular communication network
- Infer the cell-cell communication at a signaling pathway level
- Calculate the aggregated cell-cell communication network
- Part III: Visualization of cell-cell communication network
  - Compute the contribution of each ligand-receptor pair to the overall signaling pathway
- Part V: Save the CellChat object

This vignette outlines the steps of inference, analysis and visualization of cell-cell communication network for multiple spatial transcriptomics datasets using CellChat. We showcase CellChat’s application to multiple spatial transcriptomics datasets by applying it to two replicates from human spatial intestine datasets, which were downloaded from https://simmonslab.shinyapps.io/FetalAtlasDataPortal/.

Below we briefly describe the key steps of applying CellChat to multiple spatial transcriptomics datasets. Please check the vignette of applying CellChat to an individual spatially resolved transcriptomics dataset for detailed descriptions of the methods and steps, and check the vignette of FAQ on applying CellChat to spatially resolved transcriptomics data for detailed descriptions of applying CellChat to different types of spatial transcriptomics data.

NB: If USERS load previously calculated CellChat object (version < 2.1.0), please update the object via updateCellChat

To infer the cell state-specific communications, we identify over-expressed ligands or receptors in one cell group and then identify over-expressed ligand-receptor interactions if either ligand or receptor is over-expressed.

Users can filter out the cell-cell communication if there are only few cells in certain cell groups. By default, the minimum number of cells required in each cell group for cell-cell communication is 10.

CellChat computes the communication probability on signaling pathway level by summarizing the communication probabilities of all ligands-receptors interactions associated with each signaling pathway.

NB: The inferred intercellular communication network of each ligand-receptor pair and each signaling pathway is stored in the slot ‘net’ and ‘netP’, respectively.

We can calculate the aggregated cell-cell communication network by counting the number of links or summarizing the communication probability.

We can also visualize the aggregated cell-cell communication network. For example, showing the number of interactions or the total interaction strength (weights) between any two cell groups using circle plot or heatmap plot.

Upon infering the cell-cell communication network, CellChat provides various functionality for further data exploration, analysis, and visualization. Here we only showcase the circle plot and the new spatial plot.

Visualization of cell-cell communication at different levels: One can visualize the inferred communication network of signaling pathways using netVisual_aggregate, and visualize the inferred communication networks of individual L-R pairs associated with that signaling pathway using netVisual_individual.

Here we take input of one signaling pathway as an example. All the signaling pathways showing significant communications can be accessed by cellchat@netP$pathways.

Compute and visualize the network centrality scores:

When visualizing gene expression distribution on tissue using spatialFeaturePlot, users also need to provide the sample.use as an input.

NB: Upon infering the intercellular communication network from spatial transcriptomics data, CellChat’s various functionality can be used for further data exploration, analysis, and visualization. Please check other functionalities in the basic tutorial of CellChat and comparison analysis across different conditions

**Examples:**

Example 1 (r):
```r
ptm = Sys.time()
library(CellChat)
library(patchwork)
```

Example 2 (r):
```r
ptm = Sys.time()
library(CellChat)
library(patchwork)
```

Example 3 (r):
```r
# Here we load two Seurat objects of two replicates from 10X Visium human intestine dataset
library(Seurat)
#> Loading required package: SeuratObject
#> Loading required package: sp
#> The legacy packages maptools, rgdal, and rgeos, underpinning the sp package,
#> which was just loaded, were retired in October 2023.
#> Please refer to R-spatial evolution reports for details, especially
#> https://r-spatial.org/r/2023/05/15/evolution4.html.
#> It may be desirable to make the sf package available;
#> package maintainers should consider adding sf to Suggests:.
#> 'SeuratObject' was built with package 'Matrix' 1.6.3 but the current
#> version is 1.6.5; it is recomended that you reinstall 'SeuratObject' as
#> the ABI for 'Matrix' may have changed
#> 
#> Attaching package: 'SeuratObject'
#> The following object is masked from 'package:BiocGenerics':
#> 
#>     intersect
#> The following object is masked from 'package:base':
#> 
#>     intersect
#> 
#> Attaching package: 'Seurat'
#> The following object is masked from 'package:igraph':
#> 
#>     components
seu1 <- readRDS("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/Spatial_A1_adult_with_predictions.RDS")
seu1
#> An object of class Seurat 
#> 16005 features across 2649 samples within 4 assays 
#> Active assay: SCT (15882 features, 3000 variable features)
#>  3 layers present: counts, data, scale.data
#>  3 other assays present: Spatial, fetal.predictions, adult.predictions
#>  2 dimensional reductions calculated: pca, umap
#>  1 image present: slice1
seu2 <- readRDS("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/Spatial_A2_adult_with_predictions.RDS")
seu2
#> An object of class Seurat 
#> 50173 features across 2316 samples within 4 assays 
#> Active assay: SCT (16514 features, 3000 variable features)
#>  3 layers present: counts, data, scale.data
#>  3 other assays present: Spatial, fetal.predictions, adult.predictions
#>  2 dimensional reductions calculated: pca, umap
#>  1 image present: slice1

# assign label to each spot based on the maximum predicted probabilities
assignLabels <- function(object, prediction = "predictions") {
  pred <- object[[prediction]]@data
  pred <- pred[1:(nrow(pred)-1), ]
  # label each spot based on the maximum prediction probability
  labels = rownames(pred)[apply(pred, 2, which.max)]
  names(labels) <- colnames(pred)
  object$labels <- factor(labels)
  Idents(object) <- "labels"
  return(object)
}
seu1 <- assignLabels(seu1, prediction = "adult.predictions")
seu2 <- assignLabels(seu2, prediction = "adult.predictions")

# show the image and annotated spots
color.use <- scPalette(nlevels(seu1)); names(color.use) <- levels(seu1)
p1 <- Seurat::SpatialDimPlot(seu1, label = F, label.size = 3, cols = color.use)
color.use <- scPalette(nlevels(seu2)); names(color.use) <- levels(seu2)
p2 <- Seurat::SpatialDimPlot(seu2, label = F, label.size = 3, cols = color.use) + NoLegend()
p1 + p2
```

Example 4 (r):
```r
# Here we load two Seurat objects of two replicates from 10X Visium human intestine dataset
library(Seurat)
#> Loading required package: SeuratObject
#> Loading required package: sp
#> The legacy packages maptools, rgdal, and rgeos, underpinning the sp package,
#> which was just loaded, were retired in October 2023.
#> Please refer to R-spatial evolution reports for details, especially
#> https://r-spatial.org/r/2023/05/15/evolution4.html.
#> It may be desirable to make the sf package available;
#> package maintainers should consider adding sf to Suggests:.
#> 'SeuratObject' was built with package 'Matrix' 1.6.3 but the current
#> version is 1.6.5; it is recomended that you reinstall 'SeuratObject' as
#> the ABI for 'Matrix' may have changed
#> 
#> Attaching package: 'SeuratObject'
#> The following object is masked from 'package:BiocGenerics':
#> 
#>     intersect
#> The following object is masked from 'package:base':
#> 
#>     intersect
#> 
#> Attaching package: 'Seurat'
#> The following object is masked from 'package:igraph':
#> 
#>     components
seu1 <- readRDS("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/Spatial_A1_adult_with_predictions.RDS")
seu1
#> An object of class Seurat 
#> 16005 features across 2649 samples within 4 assays 
#> Active assay: SCT (15882 features, 3000 variable features)
#>  3 layers present: counts, data, scale.data
#>  3 other assays present: Spatial, fetal.predictions, adult.predictions
#>  2 dimensional reductions calculated: pca, umap
#>  1 image present: slice1
seu2 <- readRDS("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/Spatial_A2_adult_with_predictions.RDS")
seu2
#> An object of class Seurat 
#> 50173 features across 2316 samples within 4 assays 
#> Active assay: SCT (16514 features, 3000 variable features)
#>  3 layers present: counts, data, scale.data
#>  3 other assays present: Spatial, fetal.predictions, adult.predictions
#>  2 dimensional reductions calculated: pca, umap
#>  1 image present: slice1

# assign label to each spot based on the maximum predicted probabilities
assignLabels <- function(object, prediction = "predictions") {
  pred <- object[[prediction]]@data
  pred <- pred[1:(nrow(pred)-1), ]
  # label each spot based on the maximum prediction probability
  labels = rownames(pred)[apply(pred, 2, which.max)]
  names(labels) <- colnames(pred)
  object$labels <- factor(labels)
  Idents(object) <- "labels"
  return(object)
}
seu1 <- assignLabels(seu1, prediction = "adult.predictions")
seu2 <- assignLabels(seu2, prediction = "adult.predictions")

# show the image and annotated spots
color.use <- scPalette(nlevels(seu1)); names(color.use) <- levels(seu1)
p1 <- Seurat::SpatialDimPlot(seu1, label = F, label.size = 3, cols = color.use)
color.use <- scPalette(nlevels(seu2)); names(color.use) <- levels(seu2)
p2 <- Seurat::SpatialDimPlot(seu2, label = F, label.size = 3, cols = color.use) + NoLegend()
p1 + p2
```

Example 5 (r):
```r
# Prepare input data for CelChat analysis
data.input1 = Seurat::GetAssayData(seu1, slot = "data", assay = "SCT") # normalized data matrix
#> Warning: The `slot` argument of `GetAssayData()` is deprecated as of SeuratObject 5.0.0.
#> ℹ Please use the `layer` argument instead.
#> This warning is displayed once every 8 hours.
#> Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
#> generated.
data.input2 = Seurat::GetAssayData(seu2, slot = "data", assay = "SCT") 

genes.common <- intersect(rownames(data.input1), rownames(data.input2))
colnames(data.input1) <- paste0("A1_", colnames(data.input1))
colnames(data.input2) <- paste0("A2_", colnames(data.input2))
data.input <- cbind(data.input1[genes.common, ], data.input2[genes.common, ])

# define the meta data
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta1 = data.frame(labels = Idents(seu1), samples = "A1") # manually create a dataframe consisting of the cell labels
meta2 = data.frame(labels = Idents(seu2), samples = "A2") 

meta <- rbind(meta1, meta2)
rownames(meta) <- colnames(data.input)
# a factor level should be defined for the `meta$labels` and `meta$samples`
meta$labels <- factor(meta$labels, levels = levels(Idents(seu1)))
meta$samples <- factor(meta$samples, levels = c("A1", "A2"))
unique(meta$labels) # check the cell labels
#>  [1] Myofibroblasts        Cycling Cells         Undifferentiated     
#>  [4] Glial                 DC2                   B-Cells              
#>  [7] Goblets               T-Cells               Plasma Cells         
#> [10] Colonocytes           Crypt Top Colonocytes ILCs                 
#> [13] Mast Cells            BEST4+/OTOP2+ Cell    NK                   
#> [16] Endothelial 2         Enteroendocrines      Stromal 3            
#> [19] Stromal 1             Stromal 2             Pericytes            
#> [22] Endothelial 1         DC1                   Macrophages&Monocytes
#> [25] Stromal 4            
#> 25 Levels: B-Cells BEST4+/OTOP2+ Cell Colonocytes ... Undifferentiated
unique(meta$samples) # check the sample labels
#> [1] A1 A2
#> Levels: A1 A2

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs1 = Seurat::GetTissueCoordinates(seu1, scale = NULL, cols = c("imagerow", "imagecol")) 
spatial.locs2 = Seurat::GetTissueCoordinates(seu2, scale = NULL, cols = c("imagerow", "imagecol")) 
spatial.locs <- rbind(spatial.locs1, spatial.locs2)
rownames(spatial.locs) <- colnames(data.input)

# Scale factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors1 = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-intestinalA1", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor1 = spot.size/scalefactors1$spot_diameter_fullres
spatial.factors1 = data.frame(ratio = conversion.factor1, tol = spot.size/2)

scalefactors2 = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-intestinalA2", 'scalefactors_json.json'))
conversion.factor2 = spot.size/scalefactors2$spot_diameter_fullres
spatial.factors2 = data.frame(ratio = conversion.factor2, tol = spot.size/2)

spatial.factors <- rbind(spatial.factors1, spatial.factors2)
rownames(spatial.factors) <- c("A1", "A2")
```

Example 6 (r):
```r
# Prepare input data for CelChat analysis
data.input1 = Seurat::GetAssayData(seu1, slot = "data", assay = "SCT") # normalized data matrix
#> Warning: The `slot` argument of `GetAssayData()` is deprecated as of SeuratObject 5.0.0.
#> ℹ Please use the `layer` argument instead.
#> This warning is displayed once every 8 hours.
#> Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
#> generated.
data.input2 = Seurat::GetAssayData(seu2, slot = "data", assay = "SCT") 

genes.common <- intersect(rownames(data.input1), rownames(data.input2))
colnames(data.input1) <- paste0("A1_", colnames(data.input1))
colnames(data.input2) <- paste0("A2_", colnames(data.input2))
data.input <- cbind(data.input1[genes.common, ], data.input2[genes.common, ])

# define the meta data
# a column named `samples` should be provided for spatial transcriptomics analysis, which is useful for analyzing cell-cell communication by aggregating multiple samples/replicates. Of note, for comparison analysis across different conditions, users still need to create a CellChat object seperately for each condition.  
meta1 = data.frame(labels = Idents(seu1), samples = "A1") # manually create a dataframe consisting of the cell labels
meta2 = data.frame(labels = Idents(seu2), samples = "A2") 

meta <- rbind(meta1, meta2)
rownames(meta) <- colnames(data.input)
# a factor level should be defined for the `meta$labels` and `meta$samples`
meta$labels <- factor(meta$labels, levels = levels(Idents(seu1)))
meta$samples <- factor(meta$samples, levels = c("A1", "A2"))
unique(meta$labels) # check the cell labels
#>  [1] Myofibroblasts        Cycling Cells         Undifferentiated     
#>  [4] Glial                 DC2                   B-Cells              
#>  [7] Goblets               T-Cells               Plasma Cells         
#> [10] Colonocytes           Crypt Top Colonocytes ILCs                 
#> [13] Mast Cells            BEST4+/OTOP2+ Cell    NK                   
#> [16] Endothelial 2         Enteroendocrines      Stromal 3            
#> [19] Stromal 1             Stromal 2             Pericytes            
#> [22] Endothelial 1         DC1                   Macrophages&Monocytes
#> [25] Stromal 4            
#> 25 Levels: B-Cells BEST4+/OTOP2+ Cell Colonocytes ... Undifferentiated
unique(meta$samples) # check the sample labels
#> [1] A1 A2
#> Levels: A1 A2

# load spatial transcriptomics information
# Spatial locations of spots from full (NOT high/low) resolution images are required. For 10X Visium, this information is in `tissue_positions.csv`. 
spatial.locs1 = Seurat::GetTissueCoordinates(seu1, scale = NULL, cols = c("imagerow", "imagecol")) 
spatial.locs2 = Seurat::GetTissueCoordinates(seu2, scale = NULL, cols = c("imagerow", "imagecol")) 
spatial.locs <- rbind(spatial.locs1, spatial.locs2)
rownames(spatial.locs) <- colnames(data.input)

# Scale factors of spatial coordinates
# For 10X Visium, the conversion factor of converting spatial coordinates from Pixels to Micrometers can be computed as the ratio of the theoretical spot size (i.e., 65um) over the number of pixels that span the diameter of a theoretical spot size in the full-resolution image (i.e., 'spot_diameter_fullres' in pixels in the 'scalefactors_json.json' file). 
# Of note, the 'spot_diameter_fullres' factor is different from the `spot` in Seurat object and thus users still need to get the value from the original json file. 
scalefactors1 = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-intestinalA1", 'scalefactors_json.json'))
spot.size = 65 # the theoretical spot size (um) in 10X Visium
conversion.factor1 = spot.size/scalefactors1$spot_diameter_fullres
spatial.factors1 = data.frame(ratio = conversion.factor1, tol = spot.size/2)

scalefactors2 = jsonlite::fromJSON(txt = file.path("/Users/suoqinjin/Library/CloudStorage/OneDrive-Personal/works/CellChat/tutorial/spatial_imaging_data-intestinalA2", 'scalefactors_json.json'))
conversion.factor2 = spot.size/scalefactors2$spot_diameter_fullres
spatial.factors2 = data.frame(ratio = conversion.factor2, tol = spot.size/2)

spatial.factors <- rbind(spatial.factors1, spatial.factors2)
rownames(spatial.factors) <- c("A1", "A2")
```

Example 7 (unknown):
```unknown
updateCellChat
```

Example 8 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  B-Cells, BEST4+/OTOP2+ Cell, Colonocytes, Crypt Top Colonocytes, Cycling Cells, DC1, DC2, Endothelial 1, Endothelial 2, Enteroendocrines, Glial, Goblets, ILCs, Macrophages&Monocytes, Mast Cells, Myofibroblasts, NK, Pericytes, Plasma Cells, Stromal 1, Stromal 2, Stromal 3, Stromal 4, T-Cells, Undifferentiated
cellchat
#> An object of class CellChat created from a single dataset 
#>  15609 genes.
#>  4965 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                       x_cent y_cent
#> A1_AAACAAGTATCTCCCA-1   4372   5303
#> A1_AAACAGAGCGACTCCT-1   1753   4960
#> A1_AAACATTTCCCGGATT-1   5173   5097
#> A1_AAACCACTACACAGAT-1    949   5919
#> A1_AAACCCGAACGAAATC-1   4006   5846
#> A1_AAACCGGAAATGTTAA-1   4660   6225
```

Example 9 (r):
```r
cellchat <- createCellChat(object = data.input, meta = meta, group.by = "labels",
                           datatype = "spatial", coordinates = spatial.locs, spatial.factors = spatial.factors)
#> [1] "Create a CellChat object from a data matrix"
#> Create a CellChat object from spatial transcriptomics data... 
#> Set cell identities for the new CellChat object 
#> The cell groups used for CellChat analysis are  B-Cells, BEST4+/OTOP2+ Cell, Colonocytes, Crypt Top Colonocytes, Cycling Cells, DC1, DC2, Endothelial 1, Endothelial 2, Enteroendocrines, Glial, Goblets, ILCs, Macrophages&Monocytes, Mast Cells, Myofibroblasts, NK, Pericytes, Plasma Cells, Stromal 1, Stromal 2, Stromal 3, Stromal 4, T-Cells, Undifferentiated
cellchat
#> An object of class CellChat created from a single dataset 
#>  15609 genes.
#>  4965 cells. 
#> CellChat analysis of spatial data! The input spatial locations are 
#>                       x_cent y_cent
#> A1_AAACAAGTATCTCCCA-1   4372   5303
#> A1_AAACAGAGCGACTCCT-1   1753   4960
#> A1_AAACATTTCCCGGATT-1   5173   5097
#> A1_AAACCACTACACAGAT-1    949   5919
#> A1_AAACCCGAACGAAATC-1   4006   5846
#> A1_AAACCGGAAATGTTAA-1   4660   6225
```

Example 10 (r):
```r
CellChatDB <- CellChatDB.human # use CellChatDB.human if running on human data

# use a subset of CellChatDB for cell-cell communication analysis
CellChatDB.use <- subsetDB(CellChatDB, search = "Secreted Signaling", key = "annotation") # use Secreted Signaling
# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 11 (r):
```r
CellChatDB <- CellChatDB.human # use CellChatDB.human if running on human data

# use a subset of CellChatDB for cell-cell communication analysis
CellChatDB.use <- subsetDB(CellChatDB, search = "Secreted Signaling", key = "annotation") # use Secreted Signaling
# set the used database in the object
cellchat@DB <- CellChatDB.use
```

Example 12 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 422
 
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 20.40818
```

Example 13 (r):
```r
# subset the expression data of signaling genes for saving computation cost
cellchat <- subsetData(cellchat) # This step is necessary even if using the whole database
future::plan("multisession", workers = 4) 
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat)
#> The number of highly variable ligand-receptor pairs used for signaling inference is 422
 
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 20.40818
```

Example 14 (r):
```r
ptm = Sys.time()
cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1, 
                              distance.use = FALSE, interaction.range = 250, scale.distance = NULL,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data without distance values as constraints of the computed communication probability <<< [2024-02-22 12:06:15.985272]"
#> Molecules of the input L-R pairs are diffusible. Run CellChat in a diffusion manner based on the `interaction.range`.
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2024-02-22 12:09:10.370361]"
```

Example 15 (r):
```r
ptm = Sys.time()
cellchat <- computeCommunProb(cellchat, type = "truncatedMean", trim = 0.1, 
                              distance.use = FALSE, interaction.range = 250, scale.distance = NULL,
                              contact.dependent = TRUE, contact.range = 100)
#> truncatedMean is used for calculating the average gene expression per cell group. 
#> [1] ">>> Run CellChat on spatial transcriptomics data without distance values as constraints of the computed communication probability <<< [2024-02-22 12:06:15.985272]"
#> Molecules of the input L-R pairs are diffusible. Run CellChat in a diffusion manner based on the `interaction.range`.
#> [1] ">>> CellChat inference is done. Parameter values are stored in `object@options$parameter` <<< [2024-02-22 12:09:10.370361]"
```

Example 16 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
#> The cell-cell communication related with the following cell groups are excluded due to the few number of cells:  Stromal 4 !     0.0% interactions are removed!
```

Example 17 (r):
```r
cellchat <- filterCommunication(cellchat, min.cells = 10)
#> The cell-cell communication related with the following cell groups are excluded due to the few number of cells:  Stromal 4 !     0.0% interactions are removed!
```

Example 18 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 19 (r):
```r
cellchat <- computeCommunProbPathway(cellchat)
```

Example 20 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 188.3582
```

Example 21 (r):
```r
cellchat <- aggregateNet(cellchat)

execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 188.3582
```

Example 22 (r):
```r
ptm = Sys.time()

groupSize <- as.numeric(table(cellchat@idents))
par(mfrow = c(1,2), xpd=TRUE)
netVisual_circle(cellchat@net$count, vertex.weight = rowSums(cellchat@net$count), weight.scale = T, label.edge= F, title.name = "Number of interactions")
netVisual_circle(cellchat@net$weight, vertex.weight = rowSums(cellchat@net$weight), weight.scale = T, label.edge= F, title.name = "Interaction weights/strength")
```

Example 23 (r):
```r
ptm = Sys.time()

groupSize <- as.numeric(table(cellchat@idents))
par(mfrow = c(1,2), xpd=TRUE)
netVisual_circle(cellchat@net$count, vertex.weight = rowSums(cellchat@net$count), weight.scale = T, label.edge= F, title.name = "Number of interactions")
netVisual_circle(cellchat@net$weight, vertex.weight = rowSums(cellchat@net$weight), weight.scale = T, label.edge= F, title.name = "Interaction weights/strength")
```

Example 24 (r):
```r
netVisual_heatmap(cellchat, measure = "count", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 25 (r):
```r
netVisual_heatmap(cellchat, measure = "count", color.heatmap = "Blues")
#> Do heatmap based on a single object
```

Example 26 (r):
```r
#netVisual_heatmap(cellchat, measure = "weight", color.heatmap = "Blues")
```

Example 27 (r):
```r
#netVisual_heatmap(cellchat, measure = "weight", color.heatmap = "Blues")
```

Example 28 (unknown):
```unknown
circle plot
```

Example 29 (unknown):
```unknown
spatial plot
```

Example 30 (unknown):
```unknown
netVisual_aggregate
```

Example 31 (unknown):
```unknown
netVisual_individual
```

Example 32 (unknown):
```unknown
cellchat@netP$pathways
```

Example 33 (r):
```r
pathways.show <- c("EGF") 
# Circle plot
par(mfrow=c(1,1), xpd=TRUE)
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "circle")
```

Example 34 (r):
```r
pathways.show <- c("EGF") 
# Circle plot
par(mfrow=c(1,1), xpd=TRUE)
netVisual_aggregate(cellchat, signaling = pathways.show, layout = "circle")
```

Example 35 (r):
```r
# Spatial plot
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, sample.use = "A1", layout = "spatial", edge.width.max = 2, vertex.size.max = 1, alpha.image = 0.2, vertex.label.cex = 0)
```

Example 36 (r):
```r
# Spatial plot
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, sample.use = "A1", layout = "spatial", edge.width.max = 2, vertex.size.max = 1, alpha.image = 0.2, vertex.label.cex = 0)
```

Example 37 (r):
```r
# Setting `vertex.label.cex = 0` to hide the labels on the spatial plot
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 1.140493
```

Example 38 (r):
```r
# Setting `vertex.label.cex = 0` to hide the labels on the spatial plot
execution.time = Sys.time() - ptm
print(as.numeric(execution.time, units = "secs"))
#> [1] 1.140493
```

Example 39 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 8, height = 2.5, font.size = 10)
```

Example 40 (r):
```r
# Compute the network centrality scores
cellchat <- netAnalysis_computeCentrality(cellchat, slot.name = "netP") # the slot 'netP' means the inferred intercellular communication network of signaling pathways
# Visualize the computed centrality scores using heatmap, allowing ready identification of major signaling roles of cell groups
par(mfrow=c(1,1))
netAnalysis_signalingRole_network(cellchat, signaling = pathways.show, width = 8, height = 2.5, font.size = 10)
```

Example 41 (r):
```r
# USER can show this information on the spatial transcriptomics when visualizing a signaling network, e.g., bigger circle indicates larger incoming signaling
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, sample.use = "A1", layout = "spatial", edge.width.max = 2, alpha.image = 0.2, vertex.weight = "incoming", vertex.size.max = 6, vertex.label.cex = 0)
```

Example 42 (r):
```r
# USER can show this information on the spatial transcriptomics when visualizing a signaling network, e.g., bigger circle indicates larger incoming signaling
par(mfrow=c(1,1))
netVisual_aggregate(cellchat, signaling = pathways.show, sample.use = "A1", layout = "spatial", edge.width.max = 2, alpha.image = 0.2, vertex.weight = "incoming", vertex.size.max = 6, vertex.label.cex = 0)
```

Example 43 (r):
```r
netAnalysis_contribution(cellchat, signaling = pathways.show)
```

Example 44 (r):
```r
netAnalysis_contribution(cellchat, signaling = pathways.show)
```

Example 45 (unknown):
```unknown
spatialFeaturePlot
```

Example 46 (r):
```r
# Take an input of a few genes
spatialFeaturePlot(cellchat, features = c("AREG","EGFR"), sample.use = "A1", point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 47 (r):
```r
# Take an input of a few genes
spatialFeaturePlot(cellchat, features = c("AREG","EGFR"), sample.use = "A1", point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 48 (r):
```r
spatialFeaturePlot(cellchat, features = c("AREG","EGFR"), sample.use = "A2",point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 49 (r):
```r
spatialFeaturePlot(cellchat, features = c("AREG","EGFR"), sample.use = "A2",point.size = 0.8, color.heatmap = "Reds", direction = 1)
```

Example 50 (r):
```r
# Take an input of a ligand-receptor pair
spatialFeaturePlot(cellchat, pairLR.use = "AREG_EGFR", sample.use = "A1", point.size = 0.5, do.binary = FALSE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
#> Applying a cutoff of  0.05 to the values...
```

Example 51 (r):
```r
# Take an input of a ligand-receptor pair
spatialFeaturePlot(cellchat, pairLR.use = "AREG_EGFR", sample.use = "A1", point.size = 0.5, do.binary = FALSE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
#> Applying a cutoff of  0.05 to the values...
```

Example 52 (r):
```r
# Take an input of a ligand-receptor pair and show expression in binary
spatialFeaturePlot(cellchat, pairLR.use = "AREG_EGFR", sample.use = "A1", point.size = 1.5, do.binary = TRUE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 53 (r):
```r
# Take an input of a ligand-receptor pair and show expression in binary
spatialFeaturePlot(cellchat, pairLR.use = "AREG_EGFR", sample.use = "A1", point.size = 1.5, do.binary = TRUE, cutoff = 0.05, enriched.only = F, color.heatmap = "Reds", direction = 1)
```

Example 54 (r):
```r
saveRDS(cellchat, file = "cellchat_human_intestine_ReplicatesA1A2.rds")
```

Example 55 (r):
```r
saveRDS(cellchat, file = "cellchat_human_intestine_ReplicatesA1A2.rds")
```

Example 56 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#>  [1] Seurat_5.0.1        SeuratObject_5.0.1  sp_2.1-0           
#>  [4] patchwork_1.1.3     CellChat_2.1.2      Biobase_2.60.0     
#>  [7] BiocGenerics_0.46.0 ggplot2_3.4.3       igraph_1.5.1       
#> [10] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] RcppAnnoy_0.0.21       splines_4.3.1          later_1.3.1           
#>   [4] tibble_3.2.1           polyclip_1.10-4        ggnetwork_0.5.12      
#>   [7] fastDummies_1.7.3      lifecycle_1.0.3        rstatix_0.7.2.999     
#>  [10] doParallel_1.0.17      globals_0.16.2         lattice_0.21-8        
#>  [13] MASS_7.3-60            backports_1.4.1        magrittr_2.0.3        
#>  [16] plotly_4.10.2          sass_0.4.7             rmarkdown_2.24        
#>  [19] jquerylib_0.1.4        yaml_2.3.7             httpuv_1.6.11         
#>  [22] NMF_0.26               sctransform_0.4.1      spam_2.9-1            
#>  [25] spatstat.sparse_3.0-2  reticulate_1.31        cowplot_1.1.1         
#>  [28] pbapply_1.7-2          RColorBrewer_1.1-3     abind_1.4-5           
#>  [31] Rtsne_0.16             purrr_1.0.2            presto_1.0.0          
#>  [34] circlize_0.4.16        IRanges_2.34.1         S4Vectors_0.38.1      
#>  [37] ggrepel_0.9.3          irlba_2.3.5.1          listenv_0.9.0         
#>  [40] spatstat.utils_3.0-3   goftest_1.2-3          RSpectra_0.16-1       
#>  [43] spatstat.random_3.1-5  fitdistrplus_1.1-11    parallelly_1.36.0     
#>  [46] svglite_2.1.1          leiden_0.4.3           codetools_0.2-19      
#>  [49] tidyselect_1.2.0       shape_1.4.6            farver_2.1.1          
#>  [52] matrixStats_1.0.0      stats4_4.3.1           spatstat.explore_3.2-1
#>  [55] jsonlite_1.8.7         GetoptLong_1.0.5       BiocNeighbors_1.18.0  
#>  [58] ellipsis_0.3.2         progressr_0.14.0       ggridges_0.5.4        
#>  [61] ggalluvial_0.12.5      survival_3.5-7         iterators_1.0.14      
#>  [64] systemfonts_1.0.4      foreach_1.5.2          tools_4.3.1           
#>  [67] sna_2.7-1              ica_1.0-3              Rcpp_1.0.11           
#>  [70] glue_1.6.2             gridExtra_2.3          xfun_0.40             
#>  [73] withr_2.5.0            BiocManager_1.30.22    fastmap_1.1.1         
#>  [76] fansi_1.0.4            digest_0.6.33          R6_2.5.1              
#>  [79] mime_0.12              colorspace_2.1-0       scattermore_1.2       
#>  [82] tensor_1.5             spatstat.data_3.0-1    utf8_1.2.3            
#>  [85] tidyr_1.3.0            generics_0.1.3         data.table_1.14.9     
#>  [88] FNN_1.1.3.2            httr_1.4.7             htmlwidgets_1.6.2     
#>  [91] uwot_0.1.16            pkgconfig_2.0.3        gtable_0.3.4          
#>  [94] registry_0.5-1         ComplexHeatmap_2.15.4  lmtest_0.9-40         
#>  [97] htmltools_0.5.6        carData_3.0-5          dotCall64_1.0-2       
#> [100] clue_0.3-64            scales_1.2.1           tidyverse_2.0.0       
#> [103] png_0.1-8              knitr_1.43             rstudioapi_0.15.0     
#> [106] reshape2_1.4.4         rjson_0.2.21           nlme_3.1-163          
#> [109] coda_0.19-4            statnet.common_4.9.0   cachem_1.0.8          
#> [112] zoo_1.8-12             GlobalOptions_0.1.2    stringr_1.5.0         
#> [115] KernSmooth_2.23-22     parallel_4.3.1         miniUI_0.1.1.1        
#> [118] pillar_1.9.0           grid_4.3.1             vctrs_0.6.3           
#> [121] RANN_2.6.1             promises_1.2.1         ggpubr_0.6.0          
#> [124] car_3.1-2              xtable_1.8-4           cluster_2.1.4         
#> [127] evaluate_0.21          magick_2.8.1           cli_3.6.1             
#> [130] compiler_4.3.1         rlang_1.1.1            crayon_1.5.2          
#> [133] rngtools_1.5.2         future.apply_1.11.0    ggsignif_0.6.4        
#> [136] labeling_0.4.3         plyr_1.8.8             stringi_1.7.12        
#> [139] deldir_1.0-9           viridisLite_0.4.2      network_1.18.1        
#> [142] gridBase_0.4-7         BiocParallel_1.34.2    munsell_0.5.0         
#> [145] lazyeval_0.2.2         spatstat.geom_3.2-4    Matrix_1.6-5          
#> [148] RcppHNSW_0.5.0         future_1.33.0          shiny_1.7.5           
#> [151] highr_0.10             ROCR_1.0-11            broom_1.0.5           
#> [154] bslib_0.5.1
```

Example 57 (r):
```r
sessionInfo()
#> R version 4.3.1 (2023-06-16)
#> Platform: aarch64-apple-darwin20 (64-bit)
#> Running under: macOS Ventura 13.5
#> 
#> Matrix products: default
#> BLAS:   /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRblas.0.dylib 
#> LAPACK: /Library/Frameworks/R.framework/Versions/4.3-arm64/Resources/lib/libRlapack.dylib;  LAPACK version 3.11.0
#> 
#> locale:
#> [1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8
#> 
#> time zone: Asia/Shanghai
#> tzcode source: internal
#> 
#> attached base packages:
#> [1] stats     graphics  grDevices utils     datasets  methods   base     
#> 
#> other attached packages:
#>  [1] Seurat_5.0.1        SeuratObject_5.0.1  sp_2.1-0           
#>  [4] patchwork_1.1.3     CellChat_2.1.2      Biobase_2.60.0     
#>  [7] BiocGenerics_0.46.0 ggplot2_3.4.3       igraph_1.5.1       
#> [10] dplyr_1.1.3        
#> 
#> loaded via a namespace (and not attached):
#>   [1] RcppAnnoy_0.0.21       splines_4.3.1          later_1.3.1           
#>   [4] tibble_3.2.1           polyclip_1.10-4        ggnetwork_0.5.12      
#>   [7] fastDummies_1.7.3      lifecycle_1.0.3        rstatix_0.7.2.999     
#>  [10] doParallel_1.0.17      globals_0.16.2         lattice_0.21-8        
#>  [13] MASS_7.3-60            backports_1.4.1        magrittr_2.0.3        
#>  [16] plotly_4.10.2          sass_0.4.7             rmarkdown_2.24        
#>  [19] jquerylib_0.1.4        yaml_2.3.7             httpuv_1.6.11         
#>  [22] NMF_0.26               sctransform_0.4.1      spam_2.9-1            
#>  [25] spatstat.sparse_3.0-2  reticulate_1.31        cowplot_1.1.1         
#>  [28] pbapply_1.7-2          RColorBrewer_1.1-3     abind_1.4-5           
#>  [31] Rtsne_0.16             purrr_1.0.2            presto_1.0.0          
#>  [34] circlize_0.4.16        IRanges_2.34.1         S4Vectors_0.38.1      
#>  [37] ggrepel_0.9.3          irlba_2.3.5.1          listenv_0.9.0         
#>  [40] spatstat.utils_3.0-3   goftest_1.2-3          RSpectra_0.16-1       
#>  [43] spatstat.random_3.1-5  fitdistrplus_1.1-11    parallelly_1.36.0     
#>  [46] svglite_2.1.1          leiden_0.4.3           codetools_0.2-19      
#>  [49] tidyselect_1.2.0       shape_1.4.6            farver_2.1.1          
#>  [52] matrixStats_1.0.0      stats4_4.3.1           spatstat.explore_3.2-1
#>  [55] jsonlite_1.8.7         GetoptLong_1.0.5       BiocNeighbors_1.18.0  
#>  [58] ellipsis_0.3.2         progressr_0.14.0       ggridges_0.5.4        
#>  [61] ggalluvial_0.12.5      survival_3.5-7         iterators_1.0.14      
#>  [64] systemfonts_1.0.4      foreach_1.5.2          tools_4.3.1           
#>  [67] sna_2.7-1              ica_1.0-3              Rcpp_1.0.11           
#>  [70] glue_1.6.2             gridExtra_2.3          xfun_0.40             
#>  [73] withr_2.5.0            BiocManager_1.30.22    fastmap_1.1.1         
#>  [76] fansi_1.0.4            digest_0.6.33          R6_2.5.1              
#>  [79] mime_0.12              colorspace_2.1-0       scattermore_1.2       
#>  [82] tensor_1.5             spatstat.data_3.0-1    utf8_1.2.3            
#>  [85] tidyr_1.3.0            generics_0.1.3         data.table_1.14.9     
#>  [88] FNN_1.1.3.2            httr_1.4.7             htmlwidgets_1.6.2     
#>  [91] uwot_0.1.16            pkgconfig_2.0.3        gtable_0.3.4          
#>  [94] registry_0.5-1         ComplexHeatmap_2.15.4  lmtest_0.9-40         
#>  [97] htmltools_0.5.6        carData_3.0-5          dotCall64_1.0-2       
#> [100] clue_0.3-64            scales_1.2.1           tidyverse_2.0.0       
#> [103] png_0.1-8              knitr_1.43             rstudioapi_0.15.0     
#> [106] reshape2_1.4.4         rjson_0.2.21           nlme_3.1-163          
#> [109] coda_0.19-4            statnet.common_4.9.0   cachem_1.0.8          
#> [112] zoo_1.8-12             GlobalOptions_0.1.2    stringr_1.5.0         
#> [115] KernSmooth_2.23-22     parallel_4.3.1         miniUI_0.1.1.1        
#> [118] pillar_1.9.0           grid_4.3.1             vctrs_0.6.3           
#> [121] RANN_2.6.1             promises_1.2.1         ggpubr_0.6.0          
#> [124] car_3.1-2              xtable_1.8-4           cluster_2.1.4         
#> [127] evaluate_0.21          magick_2.8.1           cli_3.6.1             
#> [130] compiler_4.3.1         rlang_1.1.1            crayon_1.5.2          
#> [133] rngtools_1.5.2         future.apply_1.11.0    ggsignif_0.6.4        
#> [136] labeling_0.4.3         plyr_1.8.8             stringi_1.7.12        
#> [139] deldir_1.0-9           viridisLite_0.4.2      network_1.18.1        
#> [142] gridBase_0.4-7         BiocParallel_1.34.2    munsell_0.5.0         
#> [145] lazyeval_0.2.2         spatstat.geom_3.2-4    Matrix_1.6-5          
#> [148] RcppHNSW_0.5.0         future_1.33.0          shiny_1.7.5           
#> [151] highr_0.10             ROCR_1.0-11            broom_1.0.5           
#> [154] bslib_0.5.1
```

---
