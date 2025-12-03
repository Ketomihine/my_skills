# Xenium-Benchmarking-Docs-Local - Main Documentation

**Pages:** 12

---

## xb package — Xenium_Benchmarking 1.0.0. documentation

**URL:** http://127.0.0.1:9185/en/latest/xb.html

**Contents:**
- xb package
- xb.neighborhood module
- xb.plotting module
- xb.calculating module
- xb.comparing module
- xb.domain_identification module
- xb.formatting module
- xb.preprocessing module
- xb.simulating module
- xb.Spage_main module
  - References

Compute neighborhood enrichment based on Squidpy’s function

adata (AnnData): AnnData object with the cells of the experiment.

sample_key (str): name of the column where the sample each cell belongs to is specify. It should be a column present in adata.obs.

radius (int): radius to consider when compuing the spatial neighbors, specified in the scale that adata.obsm[‘spatial’] is in (typically um).

cluster_key (str): name of the column where the cell type of each cell is specified. The neighborhood enrichment will be computed based on this groups.

save (Boolean): specify whether the resulting plot should be saved in the paths specified in ‘plot_path’ or not.

cmap (str): name of the colormap used to plot the neighborhood enrichment plot.

vmax (int): maximum value to show in the neighborhood enrcihment plot.

vmin (int): minimum value to show in the neighborhood enrichment plot.

adata1: AnnData object with the neighborhood enrichment scores computed.

Generate a list of hex colors.

num_colors(int): number of colors to generate.

hex_colors (list):list of randomly generated colors.

Make spatial plots based on a given adata object.

key (str): the terms in adata.obs that you want to plot.

clusters (str or list):’all’ for plotting all clusters in a single plot, ‘individual’: for plots of individual genes, or [‘3’,’5’] (your groups between square brackets to plot only some clusters.

size: to change the size of your spots.

background (str): color of the background.

figuresize (tupple): to specify the size of your figure.

save (boolean or str): whether want to save your figure. If so, please add the PATH of the folder where you want to save it.

format (str): specify the format in which you want to save your figure (i.e. ‘.pdf’, ‘.png’).

Plot the histogram of the counts detected per cell

adata (AnnData): AnnData object with the information of cells profiled.

plot_path (str): path where to save the generated plot, if needed.

save (boolean): whether to save or not the output path.

clustering_params (dict): list of parameters used for preprocessing and clustering the experiment.

Generate the spatial plots of the domains previously identified

adata (AnnData): AnnData object with the information of cells profiled.

groupby (str): Name of the column in adata.obs where the domain information is stored.

Caculate area of a a cell

points (list of tuple): list of xy points found in a cell (i.e. [(1,2),(2,4)]).

alpha (int): alpha parameter to be tuned to define cell border.

area(flaot): Area of the cell.

Caculate coexpression between genes in a given dataset

exp (DataFrame): expression of cells profiled in a cell x gene format, where cells are rows and genes are columns.

min_exp (float): Maximum expression of the cells to be considered as not expressing a gene (typically is 0).

coexpression(DataFrame): coexpression DataFrame represented as a gene-by-gene matrix.

Compute fowlkes mallows index for two different clusterings

ground_truth (list): list of reference clusters given to cells profiled.

predicted (list): list of predicted/computed clusters for cells profiled.

fmi_score(float): fowlkes mallows index.

Compute normalized mutual information score for two different clusterings

ground_truth (list): list of reference clusters given to cells profiled.

predicted (list): list of predicted/computed clusters for cells profiled.

nmi_score(float): normalized mutual information.

Compute variation of information for comparing two different clusterings

ground_truth (list): list of reference clusters given to cells profiled.

predicted (list): list of predicted/computed clusters for cells profiled.

vi_score(float): variation of information.

Calculate the distance between each read and its assigned cell

reads_original(DataFrame): information of all profiled reads.

adata1(AnnData): object with the expression and metadata of cells profiled, including spatial position.

reads_assigned (DataFrame): information of all profiled reads, includinf distance to its closest cell.

Compute the median distance to the nuclei the edges of each cell, for all cells profiled

reads_ctdsub (DataFrame): Dataframe containing the information of the transcripts profiled, incuding their location in ‘x_location’ and ‘y_location’, as well as the cell they are assigned to, in ‘cell_id’.

median_dist(float): Median distance of cell edges for all cells profiled.

Calculate distance between two points

x1(float): x coordinate of the first point.

y1(float): y coordinate of the first point.

x2(float): x coordinate of the second point.

y2(float): y coordinate of the second point.

distance (float): distance between the two points.

Assign cells to domains based on predefined polygons

plsin (DataFrame): Information of polygons defining domains.

adatadom (AnnData): cells profiled spatially in an AnnData object and with information of their spatial location in [‘x_centroid’] and [‘y_centroid’].

clustering (list): list of clusters assigned to cells.

entropy_value(float): entropy value computed.

value (str): hex code to be transform (i.e ‘#h4a4a2’).

rgb_value(tuple): Rgb value.

Negative marker purity aims to measure read leakeage between cells in spatial datasets.

For this, we calculate the increase in reads assigned in spatial datasets to pairs of genes-celltyes with no/very low expression in scRNAseq

adata_sp : AnnData; Annotated AnnData object with counts from spatial data.

adata_sc : AnnData; Annotated AnnData object with counts scRNAseq data.

key : str; Celltype key in adata_sp.obs and adata_sc.obs.

pipeline_output : float, optional; Boolean for whether to use the function in the pipeline or not.

negative marker purity : float; Increase in proportion of reads assigned in spatial data to pairs of genes-celltyes with no/very low expression in scRNAseq.

Compute spatially variable features using Moran’s I (squidpy implementation)

adata1 (AnnData): AnnData object of profiled cells.

sample_key (str): Column of adata1.obs where sample of origin of each cell is stored.

radius (float): Radius usd to compute the spatial neighbors in sq.gr.spatial_neighbors. Given in the scale the spatial coordinates are in (typically in um).

adata1 (AnnData): AnnData object of profiled cells with computed svf’s.

hs_results(DataFrame): DataFrame with the results of computing moran’s I for each gene in the given input dataset, including pval, FDR and ranking of the gene.

Combine precomputed medians into a single dataframe

medians(list): list of precomputed medians of expression.

tag(str): tag to be added as a column to the list of medians. In here, this is the methods the medians where computed from.

mm(DataFrame): formated medians into a DataFrame.

Calculate medians expression for cells profiled with each technology compared to a reference single cell RNAseq dataset

adata_dict (dict): dictionary including the names of the datasets analyzed as .keys() and AnnData’s of each technologies as .values(). It includes a reference scRNAseq dataset in ‘anno_scRNAseq’.

df_filt(DataFrame): dataframe including the list of genes to be compared in .index.

means(dict): dictionary of means computed with names of the datasets in .keys() and a list of medians computed as .values().

genes_s(dict):dictionary of gene name of the means computed with names of the datasets in .keys() and a list of neme of the genes that have been used to compute medians computed as .values().

Modify the spatial coordinates of each sample in adata so that they can be later be processed together by banksy

adata (AnnData): AnnData object with the cells of the experiment.

samplekey(str): name of the column in adata.obs where the sample of origin of each cell is stored.

adata (AnnData): AnnData object with the cells of the experiment with modified adata.obs[‘spatial’], ready to perform banksy.

Compare domains assigned by different methods using ARI. Generate heatmap comparing them

adata (AnnData): AnnData object with the cells of the experiment.

domain_keys(list): list of the column names in adata.obs where domains are stored.

save(boolean): whether to save plots on not.

plot_path(str): path to the folder where to save the resulting plots.

ARI (DataFrame): DataFrame consisting of ARI computed between domain idenification methods.

Create a random palette of colors in hex format

n_colors(str): number of colors to be inclued in the palette.

colorlist(list): list of generated colors in hex format.

Modify the spatial coordinates of each sample in adata so that they can be later be processed together by banksy

adata (AnnData): AnnData object with the cells of the experiment where Banksy will be computed.

save(boolean): whether to save the resulting object or not.

plot_path(str): path where to save the plots generated, if desired.

banksy_params(dict): parameters required to perform banksy.

adata (AnnData): Original AnnData object with the cells of the experiment with domains identified assigned to cells.

adata_res (AnnData): AnnData object resulting of the identification of domains. It contains all intermediate information generated by Banksy.

Define cellular domains by collapsing using the cellular identity of neighboring cell types and clustering Args:

adata (AnnData): AnnData object with the cells of the experiment.

hyperparameters_nbd(dict): dictionary with all the parameters required to identify domains based on neighbors (neighbors based domains).

adata (AnnData): Original AnnData object with expression of cells and the domain identified incorporated in a column in adata.obs.

adataneigh (AnnData): AnnData object where domains have been identified. Cells here include the identity of neighboring cells.

Define cellular domains by collapsing the expression of cells arround each cell (a.k.a pseudobining) and clustering Args:

adata (AnnData): AnnData object with the cells of the experiment.

hyperparameters_rbd(dict): dictionary with all the parameters required to identify domains based on reads (read based domains).

adata (AnnData): Original AnnData object with expression of cells and the domain identified incorporated in a column in adata.obs.

adataneigh (AnnData): AnnData object where domains have been identified. Cells here include the expression of neighboring cells collapsed into them.

Redefine the expression of cells in adata by counting the neighnoring cell types of each cell

adata (AnnData): AnnData object with the cells of the experiment.

sname(str): column in adata.obs where the cluster assigned to each cells are stored.

neighs(int): number of neighbors to consider when computing neighboring cells.

adata1 (AnnData): AnnData object with neighboring cell types included in a cell-by-celltype matrix.

Redefine the expression of cells in adata by collapsing the expression of its neighbors into each cell (a.k.a pseudobining)

adata (AnnData): AnnData object with the cells of the experiment.

condit(str): column in adata.obs where the sample each cell belongs to is stored.

neighs(int): number of neighbors to consider when collapsing the expression of neighboring cells.

adata1 (AnnData): AnnData object with expression of cells collapsed from neighboring cells.

Generate spatial plot of each sample in an AnnData object, with cells color as required Args:

adata (AnnData): AnnData object with the cells of the experiment.

groupby(str): name of the column in adata.obs to use to color cells.

save(boolean):whether to save the resulting plots or not.

plot_path(str): if required, path where to save the resulting plots.

Running the function prep_xenium_data_for_baysor for multiple samples

files(list): list including the paths where the Xenium outputs are saved for each sample (output from the machine).

outpath(str): path where to store the resulting adata object.

CROP(boolean): whether to use a small Region of interest for segmentation.

COORDS(list): if CROP is used, coordinates of the crop in the form of [YMIN,YMAX,XMIN,XMAX].

Calculates the area of the region imaged using convex hull and divide total number of cells/area. XY position should be in um2

adata_sp : AnnData, annotated AnnData object with counts from spatial data.

pipeline_output : float, optional, boolean for whether to create the pipeline output.

Cell density (cells/um)

Format OME-TIFF background mipped image to .tiff image

path(str): path to the folder where the output of the Xenium machine is stored.

Format baysor’s output to anndata

path (AnnData): path to the folder where baysor’s output is stored output_path(str): path where to store the generated adata

adata (AnnData): AnnData object with the cells of the experiment

Redefine the expression of cells in adata by counting the neighnoring cell types of each cell

adata (AnnData): AnnData object with the cells of the experiment.

sname(str): column in adata.obs where the cluster assigned to each cells are stored.

neighs(int): number of neighbors to consider when computing neighboring cells.

adata1 (AnnData): AnnData object with neighboring cell types included in a cell-by-celltype matrix.

Redefine the expression of cells in adata by collapsing the expression of its neighbors into each cell (a.k.a pseudobining)

adata (AnnData): AnnData object with the cells of the experiment.

sname(str): column in adata.obs where sample is stored.

condit(str): column in adata.obs where the sample each cell belongs to is stored.

neighs(int): number of neighbors to consider when collapsing the expression of neighboring cells.

adata1 (AnnData): AnnData object with expression of cells collapsed from neighboring cells.

Format xenium datasets (outputs from the machine, up to date 2024) to adata files and filter reads based on quality parameters

files(list): list including the paths where the Xenium outputs are saved for each sample (output from the machine).

output_path(str): path where to store the resulting adata object.

use_parquet(boolean): whether to use parquet files as an input to generate the AnnData File. (it’s way faster).

save(boolean): whether to save the resulting object.

max_nucleus_distance: Maximum distance from the nuclei for reads to be kept in redefined cells.

min_quality(float): Define minimum quality (qv) of reads to keep in the analysis.

adata: AnnData object with the formated cells with only reads that passed the filters established.

Format xenium data (output from the machine) to adata format, using the original Xenium format (pre-release)

path(str): path to the folder where the output of the Xenium machine is stored.

tag(str): sample tag to be added to be added to all cells formated from the section.

output_path(str): path where to store the resulting adata object.

adata: AnnData object with the formated cells

Format xenium data (output from the machine) to adata format, considerin the format used by Xenium in Q1 2023

path(str): path to the folder where the output of the Xenium machine is stored.

tag(str): sample tag to be added to be added to all cells formated from the section.

output_path(str): path where to store the resulting adata object.

adata: AnnData object with the formated cells.

Format xenium data (output from the machine) to adata format using the official up-to-date Xenium format

path(str): path to the folder where the output of the Xenium machine is stored, if requested.

tag(str): sample tag to be added to be added to all cells formated from the section.

output_path(str): path where to store the resulting adata object.

use_parquet(boolean): whether to use parquet files as an input to generate the AnnData File. (it’s way faster).

save(boolean): whether to save the resulting object.

adata: AnnData object with the formated cells

Format xenium data (output from the machine) to adata format, considerin the format used by Xenium at Q2 2023

path(str): path to the folder where the output of the Xenium machine is stored.

tag(str): sample tag to be added to be added to all cells formated from the section.

output_path(str): path where to store the resulting adata object.

adata: AnnData object with the formated cells.

Generate variations of a reference color

base_color (str):reference hex color.

deviation(float): deviation from the base color that the resulting color should have.

modified_hex_color(str):resulting hex color.

Redefine cells in AnnData to keep only nuclear reads

adata1(AnnData): AnnData object with the cells of the experiment.

overlaps_nucleus(int): whether to keep only nuclear reads only (1) or cytoplasmic reads (0) in the redefinition of cells.

adata: AnnData object with the formated cells

Redefine cell expression based on nuclei expression an quality of detected reads

adata1 (AnnData): AnnData object with the cells of the experiment before filtereing reads based on quality or nuclear/non-nuclear.

tag (str): sample tag to added in the name of the saved filed, if needed.

save(boolean): whether to save the resulting files.

output_path(str): if needed, where to save the resulting files.

max_nucleus_distance(float): Maximum distance from the nuclei for reads to be kept in redefined cells.

min_quality(float): Define minimum quality (qv) of reads to keep in the analysis.

adata1nuc(AnnData): AnnData object with the cells redefined based to input parameters.

Format xenium datasets for its use for baysor segmentation

XENIUM_DIR(list): path where the Xenium output is saved for each sample (output from the machine).

OUT_DIR(str): path where to store the resulting adata object.

CROP(boolean): whether to use a small Region of interest for segmentation.

COORDS(list): if CROP is used, coordinates of the crop in the form of [YMIN,YMAX,XMIN,XMAX].

Preprocess and cluster the cells in adata, given the parameters specified. This function is mainly used for simulating the performance of different preprocessing strategies

adata (AnnData): AnnData object with the cells of the experiment.

norm(boolean): Whether to normalize based cells or not.

target_sum(int or None): Target sum to use if the normalization is done based on library size. None is used for automatic calculation of library size.

lg(boolean): Whether to log-transforms cells.

mincounts (int): Minimum amount of counts detected in a cell to pass the quality filters.

mingenes (int): Minimum amount of genes expressed in a cell to pass the quality filters.

neigh(int): number of neighbors to used when calculating the nearest neighbors by sc.pp.neighbors().

npc(int): number of principal components to used when calculating the nearest neighbors by sc.pp.neighbors().

scale(boolean): whether to scale the data or not.

hvg(boolean): whether to select highly variable genes for further processing or not.

total_clusters (int): number of clusters to obtain in the process of clustering (+-2).

default(boolean): whether the run is the original one or not.

nuc(int): DEPRECATED. NOT USED IN THIS FUNCTION.

adata: AnnData object with the preprocessed and clustered cells according to the parameters specified.

Preprocess and cluster the cells in adata given the parameters specified.

adata (AnnData): AnnData object with the cells of the experiment.

save (boolean):whether to save or not the adata object once it has been processed.

clustering_params(dict): Dictionary where main preprocessing and clustering parameters are inputed.

output_path(str): path where to save the adata object in case that option is selected.

adata: AnnData object with the preprocessed and clustered cells according to the parameters specified.

Simulate preprocessing workflows and extract results based on it

adata (AnnData): AnnData object with the cells of the experiment.

allres(DataFrame): Clustering obtained with different preprocessing workflows.

Simulate preprocessing workflows and extract results based on it for simulated data

adata (AnnData): AnnData object with the cells of the experiment.

default_key(str): name of the column in adata.obs where the reference cell types/clusters are stored.

results: allres(DataFrame): Clustering obtained with different preprocessing workflows.

Compute fowlkes mallows index for two different clusterings

ground_truth (list): list of reference clusters given to cells profiled.

predicted (list): list of predicted/computed clusters for cells profiled.

fmi_score(float): fowlkes mallows index

Compute variation of information for comparing two different clusterings

ground_truth (list): list of reference clusters given to cells profiled.

predicted (list): list of predicted/computed clusters for cells profiled.

vi_score(float): variation of information.

clustering (list): list of clusters assigned to cells.

entropy_value(float): entropy value computed.

Redefine cell expression based on nuclei expression an quality of detected reads

adata1 (AnnData): AnnData object with the cells of the experiment before filtereing reads based on quality or nuclear/non-nuclear.

overlaps_nucleus(int): Keep reads overlapping nucleus only (1) or all (2).

qvmin(int): Define minimum quality (qv) of reads to keep in the analysis.

adata1nuc(AnnData): AnnData object with the cells redefined based to input parameters.

preprocess and cluster cells in an Anndata object given some input parameters

adata(AnnData): AnnData object with the cells of the experiment before simulating the missegmentation.

target_sum(int or None): Target sum to use if the normalization is done based on library size. None is used for automatic calculation of library size.

mincounts (int): Minimum amount of counts detected in a cell to pass the quality filters.

mingenes (int): Minimum amount of genes expressed in a cell to pass the quality filters.

neigh(int): number of neighbors to used when calculating the nearest neighbors by sc.pp.neighbors().

npc(int): number of principal components to used when calculating the nearest neighbors by sc.pp.neighbors().

nuc(int): wether to use only nuclear reads (1) or all reads (0).

scale(boolean): whether to scale the data or not.

hvg(boolean): whether to select highly variable genes for further processing or not.

default(boolean): whether the run is the original one or not.

total_clusters (int): number of clusters to obtain in the process of clustering (+-2).

default_resol(float): clustering resolution to use as a default when clustering.

logstatus(boolean): Whether to log-transforms cells.

normstatus(boolean): Whether to normalize based cells or not.

adata(AnnData): AnnData object after preprocessing and clustering.

Simulate missegmentation using a reference single cell data in adata form.

adata_sc_sub (AnnData): AnnData object with the cells of the experiment before simulating the missegmentation missegmentation_percentage (float): percentage of cells (%) that are presenting missegmentation

adata_sc_sub(AnnData): AnnData object with the cells where missegmentation has been simulated according to input parameters

Add noise to a single cell data inputed according to input parameters

adata_sc (AnnData): AnnData object with the cells of the experiment before adding noise percentage_of_noise (float): percentage of noise events (%) in relation to the total amounts of cells

adata_sc(AnnData): AnnData object with the cells where noise has been added

Transform a single cell data to present spatial characteristics

adata_sc_sub (AnnData): AnnData object with the cells obtained from single cell datasets before transforming them into spatial-like datasets markers (DataFrame): dataframe incluing the main markers identified per cluster per cluster random_markers_percentage (float): percentage of non-marker genes included randomly in the genes selected for the panel reads_x_cell=None n_reads_x_gene (int,None): if int, final number of reads/cells required in the spatial-like datasets. If None, cells are not transformed number_of_markers (int): total number of genes to be included in the simulated dataset. n_reads_x_gene (int): final number of reads/gene required in the spatial-like datasets percentage_of_noise (float): percentage of noise events (%) in relation to the total amounts of cells ms_percentage (float): percentage of cells (%) that are presenting missegmentation

adata_sc(AnnData): AnnData object with the cells after transfroming them into spatial-like datasets

SpaGE [1] @author: Tamim Abdelaal This function integrates two single-cell datasets, spatial and scRNA-seq, and enhance the spatial data by predicting the expression of the spatially unmeasured genes from the scRNA-seq data. The integration is performed using the domain adaption method PRECISE [2]

[1] Abdelaal T., Mourragui S., Mahfouz A., Reiders M.J.T. (2020) SpaGE: Spatial Gene Enhancement using scRNA-seq [2] Mourragui S., Loog M., Reinders M.J.T., Wessels L.F.A. (2019) PRECISE: A domain adaptation approach to transfer predictors of drug response from pre-clinical models to tumors

Implement PLS to make it compliant with the other dimensionality reduction methodology. (Simple class rewritting).

Number of domain-specific factors to compute.

Number of principal vectors.

Dimensionality reduction method used for source data.

Dimensionality reduction method used for source data.

Loadings of the source principal vectors ranked by similarity to the target. Components are in the row.

Explained variance of the source on each source principal vector.

Loadings of the target principal vectors ranked by similarity to the source. Components are in the row.

Explained variance of the target on each target principal vector.

Scalar product between the source and the target principal vectors. Source principal vectors are in the rows while target’s are in the columns. If the domain adaptation is sensible, a diagonal matrix should be obtained.

Compute the principal vectors between the already computed set of domain-specific factors, using approach presented in [1,2]. IMPORTANT: Same genes have to be given for source and target, and in same order

Source domain-specific factors.

Target domain-specific factors.

self: returns an instance of self.

Compute the common factors between two set of data. IMPORTANT: Same genes have to be given for source and target, and in same order

Eventual output, in case one wants to give ouput (for instance PLS).

self: returns an instance of self.

Projects data onto principal vectors.

Where data should be projected on. 0 means source PVs, -1 means target PVs and 1 means both PVs. If None, set to class instance value.

Projected data as a numpy.ndarray of shape (n_samples, n_factors).

@author: Tamim Abdelaal This function integrates two single-cell datasets, spatial and scRNA-seq, and enhance the spatial data by predicting the expression of the spatially unmeasured genes from the scRNA-seq data.

Normalized Spatial data matrix (cells X genes).

Normalized scRNA-seq data matrix (cells X genes).

Number of principal vectors to find from the independently computed principal components, and used to align both datasets. This should be <= number of shared genes between the two datasets.

list of gene names missing from the spatial data, to be predicted from the scRNA-seq data. Default is the set of different genes (columns) between scRNA-seq and spatial data.

Matrix containing the predicted gene expressions for the spatial cells. Rows are equal to the number of spatial data rows (cells), and columns are equal to genes_to_predict, .

Function to impute genes using SpaGe

Function to validate the imputation of genes using SpaGe

Default linear dimensionality reduction method. For each method, return a BaseEstimator instance corresponding to the method given as input.

Method used for dimensionality reduction. Implemented: ‘pca’, ‘ica’, ‘fa’ (Factor Analysis), ‘nmf’ (Non-negative matrix factorisation), ‘sparsepca’ (Sparse PCA).

Number of domain-specific factors to compute.

Classifier, i.e. BaseEstimator instance

© Copyright 2024, nima rafati. Revision e06c4132.

**Examples:**

Example 1 (unknown):
```unknown
nhood_squidpy()
```

Example 2 (unknown):
```unknown
generate_hex_colors()
```

Example 3 (unknown):
```unknown
map_of_clusters()
```

Example 4 (unknown):
```unknown
plot_cell_counts()
```

Example 5 (unknown):
```unknown
plot_domains()
```

Example 6 (unknown):
```unknown
alphashape_fun()
```

Example 7 (unknown):
```unknown
coexpression_calculation()
```

Example 8 (unknown):
```unknown
compute_fmi()
```

Example 9 (unknown):
```unknown
compute_nmi()
```

Example 10 (unknown):
```unknown
compute_vi()
```

Example 11 (unknown):
```unknown
dispersion()
```

Example 12 (unknown):
```unknown
distance_calc()
```

Example 13 (unknown):
```unknown
domainassign()
```

Example 14 (unknown):
```unknown
hex_to_rgb()
```

Example 15 (unknown):
```unknown
negative_marker_purity_coexpression()
```

Example 16 (unknown):
```unknown
svf_moranI()
```

Example 17 (unknown):
```unknown
combine_med()
```

Example 18 (unknown):
```unknown
median_calculator()
```

Example 19 (unknown):
```unknown
adapt_banksy_for_multisample()
```

Example 20 (unknown):
```unknown
compare_domains()
```

Example 21 (unknown):
```unknown
define_palette()
```

Example 22 (unknown):
```unknown
domains_by_banksy()
```

Example 23 (unknown):
```unknown
domains_by_nbd()
```

Example 24 (unknown):
```unknown
domains_by_rbd()
```

Example 25 (unknown):
```unknown
format_data_neighs()
```

Example 26 (unknown):
```unknown
format_data_neighs_colapse()
```

Example 27 (unknown):
```unknown
spatial_plot()
```

Example 28 (unknown):
```unknown
batch_prep_xenium_data_for_baysor()
```

Example 29 (unknown):
```unknown
cell_area()
```

Example 30 (unknown):
```unknown
format_background()
```

Example 31 (python):
```python
format_baysor_output_to_adata()
```

Example 32 (unknown):
```unknown
format_data_neighs()
```

Example 33 (unknown):
```unknown
format_data_neighs_colapse()
```

Example 34 (python):
```python
format_to_adata()
```

Example 35 (python):
```python
format_xenium_adata()
```

Example 36 (python):
```python
format_xenium_adata_2023()
```

Example 37 (python):
```python
format_xenium_adata_final()
```

Example 38 (python):
```python
format_xenium_adata_mid_2023()
```

Example 39 (unknown):
```unknown
generate_random_color_variation()
```

Example 40 (unknown):
```unknown
keep_nuclei()
```

Example 41 (unknown):
```unknown
keep_nuclei_and_quality()
```

Example 42 (unknown):
```unknown
prep_xenium_data_for_baysor()
```

Example 43 (unknown):
```unknown
main_preprocessing()
```

Example 44 (python):
```python
preprocess_adata()
```

Example 45 (unknown):
```unknown
allcombs_simulated()
```

Example 46 (unknown):
```unknown
compute_fmi()
```

Example 47 (unknown):
```unknown
compute_vi()
```

Example 48 (unknown):
```unknown
keep_nuclei_and_quality()
```

Example 49 (unknown):
```unknown
main_preprocessing()
```

Example 50 (unknown):
```unknown
missegmentation_simulation()
```

Example 51 (unknown):
```unknown
noise_adder()
```

Example 52 (unknown):
```unknown
subset_of_single_cell()
```

Example 53 (unknown):
```unknown
PLS.components_
```

Example 54 (unknown):
```unknown
PLS.get_components_()
```

Example 55 (unknown):
```unknown
PLS.predict()
```

Example 56 (unknown):
```unknown
PLS.set_components_()
```

Example 57 (unknown):
```unknown
PLS.transform()
```

Example 58 (unknown):
```unknown
PVComputation
```

Example 59 (unknown):
```unknown
PVComputation.compute_principal_vectors()
```

Example 60 (unknown):
```unknown
PVComputation.fit()
```

Example 61 (unknown):
```unknown
PVComputation.transform()
```

Example 62 (unknown):
```unknown
gene_imputation()
```

Example 63 (unknown):
```unknown
leave_one_out_validation()
```

Example 64 (unknown):
```unknown
process_dim_reduction()
```

---

## xb.calculating — Xenium_Benchmarking 1.0.0. documentation

**URL:** http://127.0.0.1:9185/en/latest/_modules/xb/calculating.html

**Contents:**
- Source code for xb.calculating

© Copyright 2024, nima rafati. Revision e06c4132.

**Examples:**

Example 1 (python):
```python
import numpy as np
import pandas as pd
import scanpy as sc
import seaborn as sns
import matplotlib.pyplot as plt
import gzip
import shutil
import os.path
from scipy.io import mmread
import tifffile as tf
from scipy.spatial import ConvexHull, convex_hull_plot_2d
from anndata import AnnData
import json
from sklearn.metrics import mutual_info_score
from sklearn.metrics import fowlkes_mallows_score
import math
from sklearn.metrics import normalized_mutual_info_score
from shapely.geometry import Point, Polygon

[docs]def dist_nuc(reads_ctdsub):
    """ Compute the median distance to the nuclei the edges of each cell, for all cells profiled

    Args:
        reads_ctdsub (DataFrame): Dataframe containing the information of the transcripts profiled, incuding their location in 'x_location' and 'y_location', as well as the cell they are assigned to, in 'cell_id'.

    results:
        median_dist(float): Median distance of cell edges for all cells profiled.
    """

    from scipy.spatial import ConvexHull, convex_hull_plot_2d
    allds=[]
    for g,n in reads_ctdsub.groupby('cell_id'):
        try:
            hull = ConvexHull(np.array(n.loc[:,['x_location','y_location']]))
            allds.append(np.mean(n.iloc[hull.vertices]['distance']))
        except:
            print()
    median_dist=np.median(allds)
    return median_dist

[docs]def hex_to_rgb(value):
    """ Transform hex to rgb

    Args:
        value (str): hex code to be transform (i.e '#h4a4a2').

    results:
        rgb_value(tuple): Rgb value.
    """
    
    value = value.lstrip('#')
    lv = len(value)
    rgb_value=tuple(int(value[i:i + lv // 3], 16) for i in range(0, lv, lv // 3))

    return rgb_value
    
[docs]def distance_calc (x1,y1,x2,y2):
    """ Calculate distance between two points

    Args:
        x1(float): x coordinate of the first point.

        y1(float): y coordinate of the first point.

        x2(float): x coordinate of the second point.

        y2(float): y coordinate of the second point.

    results:
        distance (float): distance between the two points.
    """

    distance = math.sqrt( ((x1-x2)**2)+((y1-y2)**2) )
    return(distance)

[docs]def dispersion(reads_original,adata1):
    """ Calculate the distance between each read and its assigned cell

    Args:
        reads_original(DataFrame): information of all profiled reads.

        adata1(AnnData): object with the expression and metadata of cells profiled, including spatial position.

    results:
        reads_assigned (DataFrame): information of all profiled reads, includinf distance to its closest cell. 
    """

    reads_assigned=reads_original
    cells_metadata=adata1.obs
    cells_metadata_filt=cells_metadata.loc[cells_metadata['cell_id'].isin(reads_assigned['cell_id']),:]  
    reads_assigned=reads_assigned[reads_assigned['cell_id'].isin(cells_metadata_filt['cell_id'])]
    dictx=dict(zip(cells_metadata_filt['cell_id'],cells_metadata_filt['x_centroid']))
    dicty=dict(zip(cells_metadata_filt['cell_id'],cells_metadata_filt['y_centroid']))
    reads_assigned['x_cell']=list(reads_assigned['cell_id'].map(dictx))
    reads_assigned['y_cell']=list(reads_assigned['cell_id'].map(dicty))
    reads_assigned['distance']=list(np.sqrt(((reads_assigned['x_location']-reads_assigned['x_cell'])**2)+((reads_assigned['y_location']-reads_assigned['y_cell'])**2)))
    return reads_assigned

[docs]def entropy(clustering):
    """ Compute entropy

    Args:
        clustering (list): list of clusters assigned to cells.

    results:
        entropy_value(float): entropy value computed.

    """

    _, counts = np.unique(clustering, return_counts=True)
    proportions = counts / len(clustering)
    entropy_value=-np.sum(proportions * np.log(proportions))
    return entropy_value

[docs]def compute_vi(ground_truth, predicted):
    """ Compute variation of information for comparing two different clusterings

    Args:
        ground_truth (list): list of reference clusters given to cells profiled.

        predicted (list): list of predicted/computed clusters for cells profiled.

    results:
        vi_score(float): variation of information.
    """    
    
    mi = mutual_info_score(ground_truth, predicted)
    h_gt = entropy(ground_truth)
    h_pred = entropy(predicted)
    vi_score = h_gt + h_pred - 2 * mi
    return vi_score



[docs]def compute_fmi(ground_truth, predicted):
    """ Compute fowlkes mallows index for two different clusterings

    Args:
        ground_truth (list): list of reference clusters given to cells profiled.

        predicted (list): list of predicted/computed clusters for cells profiled.

    results:
        fmi_score(float): fowlkes mallows index.
    """  

    fmi_score = fowlkes_mallows_score(ground_truth, predicted)
    return fmi_score
    

[docs]def compute_nmi(ground_truth, predicted):
    """ Compute normalized mutual information score for two different clusterings

    Args:
        ground_truth (list): list of reference clusters given to cells profiled.

        predicted (list): list of predicted/computed clusters for cells profiled.

    results:
        nmi_score(float): normalized mutual information.
    """ 

    nmi_score = normalized_mutual_info_score(ground_truth, predicted)
    return nmi_score



[docs]def domainassign(plsin,adatadom):
    """ Assign cells to domains based on predefined polygons

    Args:
        plsin (DataFrame): Information of polygons defining domains.

        adatadom (AnnData): cells profiled spatially in an AnnData object and with information of their spatial location in ['x_centroid'] and ['y_centroid'].

    results:
        None.
    """   
    
    adatadom.obs['region_annotation']='None'
    plt.figure()
    for sel in plsin['region_annotation'].unique():
        plsub=plsin[plsin['region_annotation']==sel]
        if plsub.shape[0]>2:
            coord = np.array(plsub[['y','x']]).tolist()
            coord.append(coord[0])
            poli=Polygon(coord)
            xs, ys = zip(*coord) #create lists of x and y values
            plt.plot(xs,ys,color='black') 
            plt.title(sel)
            for n in adatadom.obs.index:
                pnt=Point(adatadom.obs.loc[n,'y_centroid'],adatadom.obs.loc[n,'x_centroid'])
                if pnt.within(poli)==True:
                    adatadom.obs.loc[n,'region_annotation']=sel
    plt.scatter(adatadom.obs['y_centroid'],adatadom.obs['x_centroid'],s=0.5)
    plt.show() 


[docs]def negative_marker_purity_coexpression(adata_sp: AnnData, adata_sc: AnnData, key: str='celltype', pipeline_output: bool=True,minexp:float =0.0):
    """ Negative marker purity aims to measure read leakeage between cells in spatial datasets. 

    For this, we calculate the increase in reads assigned in spatial datasets to pairs of genes-celltyes with no/very low expression in scRNAseq

    Args:
        adata_sp : AnnData; Annotated ``AnnData`` object with counts from spatial data.

        adata_sc : AnnData; Annotated ``AnnData`` object with counts scRNAseq data.

        key : str; Celltype key in adata_sp.obs and adata_sc.obs.

        pipeline_output : float, optional; Boolean for whether to use the function in the pipeline or not.

    returns:
        negative marker purity : float; Increase in proportion of reads assigned in spatial data to pairs of genes-celltyes with no/very low expression in scRNAseq. 
    """   
    
    # Set threshold parameters
    min_number_cells=10 #minimum number of cells belonging to a cluster to consider it in the analysis
    minimum_exp=0.05 #maximum relative expression allowed in a gene in a cluster to consider the gene-celltype pair the analysis 
    
    # Subset adata_sc to genes of spatial data
    adata_sp = adata_sp[:,adata_sp.var_names.isin(adata_sc.var_names)]
    adata_sc = adata_sc[:,adata_sp.var_names]
    # TMP fix for sparse matrices, ideally we don't convert, and instead have calculations for sparse/non-sparse
    #for a in [adata_sc, adata_sp]:
    #    if issparse(a.X):
    #        a.X = a.X.toarray()
    print(adata_sp.shape)
    print(adata_sc.shape)
    
    print(adata_sc.var.index)
    # Get mean expression per cell type
    try:
        exp_sc=pd.DataFrame(adata_sc.X.todense(),columns=adata_sc.var_names)
    except:
        exp_sc=pd.DataFrame(adata_sc.X,columns=adata_sc.var_names)
    try: 
        exp_sp = pd.DataFrame(adata_sp.X.todense(),columns=adata_sp.var_names)
    except:
        exp_sp = pd.DataFrame(adata_sp.X,columns=adata_sp.var_names)
    print(exp_sc.shape)
    #exp_sc['celltype'] = list(adata_sc.obs[key])
    #exp_sp['celltype'] = list(adata_sp.obs[key])
    # instead of measuring the purity by cell type, we check it based on the proportion of posive cells
    
    #mean_celltype_sc = exp_sc.groupby('celltype').mean()
    #mean_celltype_sp = exp_sp.groupby('celltype').mean()
    mean_celltype_sc=coexpression_calculation(exp_sc,min_exp=minexp)
    mean_celltype_sp=coexpression_calculation(exp_sp,min_exp=minexp)
    
    # Get mean expressions relative to mean over cell types (this will be used for filtering based on minimum_exp)
    mean_ct_sc_rel = mean_celltype_sc#.div(mean_celltype_sc.mean(axis=0),axis=1)
    mean_ct_sp_rel = mean_celltype_sp#.div(mean_celltype_sp.mean(axis=0),axis=1)
    
    # Get normalized mean expressions over cell types (this will be summed up over negative cell types)
    mean_ct_sc_norm = mean_celltype_sc#.div(mean_celltype_sc.sum(axis=0),axis=1)
    mean_ct_sp_norm = mean_celltype_sp#.div(mean_celltype_sp.sum(axis=0),axis=1)
    # Explanation: The idea is to measure which ratio of mean expressions is shifted towards negative clusters.
    #              With this approach the metric stays between 0 and 1
    commongenes=mean_ct_sc_rel.index
    # Get gene-cell type pairs with negative marker expression
    neg_marker_mask = np.array(mean_ct_sc_rel < minimum_exp)
    sns.clustermap(mean_ct_sc_rel.astype(float),vmax=0.1)
    # Return nan if no negative markers were found
    if np.sum(neg_marker_mask) < 1:
        print("No negative markers were found in the sc data reference.")
        negative_marker_purity = 'nan'
        if pipeline_output==True:
            return negative_marker_purity
        else:
            return negative_marker_purity, None, None
    
    # Get marker expressions in negative marker-cell type pairs
    lowvals_sc = np.full_like(neg_marker_mask, np.nan, dtype=np.float32)
    lowvals_sc = mean_ct_sc_norm.values[neg_marker_mask]
    lowvals_sp = mean_ct_sp_norm.values[neg_marker_mask]
    
    # Take the mean over the normalized expressions of the genes' negative cell types
    mean_sc_lowexp = np.nanmean(lowvals_sc)
    mean_sp_lowexp = np.nanmean(lowvals_sp)
    
    # Calculate summary metric
    #negative_marker_purity = 1
    #if mean_sp_lowexp > mean_sc_lowexp:
    #    negative_marker_purity -= (mean_sp_lowexp - mean_sc_lowexp)
    lowvals_diff=(lowvals_sp-lowvals_sc)
    lowvals_diff[lowvals_diff<0]=0
    negative_marker_purity=1-np.mean(lowvals_diff)
    
    if pipeline_output:
        return negative_marker_purity
    else:
        # Calculate per gene and per cell type purities
        purities = (mean_ct_sp_norm - mean_ct_sc_norm)#.cip(0,None)
        purities[~neg_marker_mask] = np.nan
        purities = purities.loc[~(purities.isnull().all(axis=1)), ~(purities.isnull().all(axis=0))]
        purity_per_gene = purities.mean(axis=0, skipna=True)
        purity_per_celltype = purities.mean(axis=1, skipna=True)
        return negative_marker_purity, purity_per_gene, purity_per_celltype,lowvals_sc,lowvals_sp,commongenes

    
[docs]def coexpression_calculation(exp,min_exp=0):
    """ Caculate coexpression between genes in a given dataset

    Args:
        exp (DataFrame): expression of cells profiled in a cell x gene format, where cells are rows and genes are columns.

        min_exp (float): Maximum expression of the cells to be considered as not expressing a gene (typically is 0).

    results:
        coexpression(DataFrame): coexpression DataFrame represented as a gene-by-gene matrix.
    """  

    coexpression=pd.DataFrame(index=exp.columns,columns=exp.columns)
    for col in tqdm(exp.columns):
        sel=exp.loc[:,col]>min_exp
        positive_cells=exp.loc[sel,:]
        coexpression.loc[:,col]=np.sum(positive_cells>min_exp)/positive_cells.shape[0]
    coexpression=coexpression.fillna(1)
    return coexpression


[docs]def alphashape_fun(points,alpha=0.1):
    """ Caculate area of a a cell 

    Args:
        points (list of tuple): list of xy points found in a cell (i.e. [(1,2),(2,4)]).

        alpha (int): alpha parameter to be tuned to define cell border.

    results:
        area(flaot): Area of the cell.
    """ 

    alpha_shape = alphashape.alphashape(points, alpha)
    area = alpha_shape.area
    try:
        ax.add_patch(plt.PolygonPatch(alpha_shape, alpha=0.2, color='orange', label='Alpha Shape'))
    except:
        ss='ss'
    print("Area of the Alpha Shape (Concave Hull):", area)
    return area

[docs]def svf_moranI(adata1,sample_key='sample',radius=50.0):
    """ Compute spatially variable features using Moran's I (squidpy implementation)

    Args:
        adata1 (AnnData): AnnData object of profiled cells.

        sample_key (str): Column of adata1.obs where sample of origin of each cell is stored.
        
        radius (float): Radius usd to compute the spatial neighbors in sq.gr.spatial_neighbors. Given in the scale the spatial coordinates are in (typically in um).

    results:
        adata1 (AnnData): AnnData object of profiled cells with computed svf's.

        hs_results(DataFrame): DataFrame with the results of computing moran's I for each gene in the given input dataset, including pval, FDR and ranking of the gene.
    """   
    
    anndata_list=[]
    for sample in adata.obs[sample_key].unique():
        adata_copy_int = adata[adata.obs[sample_key]==sample]
        sq.gr.spatial_neighbors(adata_copy_int,radius=radius,coord_type ='generic')
        anndata_list.append(adata_copy_int) 
    adata1=sc.concat(anndata_list,join='outer',pairwise=True) 
    sq.gr.spatial_autocorr(adata1, mode="moran")
    hs_results=adata1.uns["moranI"]
    hs_results['rank']=list(hs_results['I'].rank())
    hs_results=hs_results.loc[:,['pval_norm','pval_norm_fdr_bh','rank']]
    hs_results.columns=['Pval','FDR','rank']
    return adata1,hs_results
```

---

## xb.domain_identification — Xenium_Benchmarking 1.0.0. documentation

**URL:** http://127.0.0.1:9185/en/latest/_modules/xb/domain_identification.html

**Contents:**
- Source code for xb.domain_identification

© Copyright 2024, nima rafati. Revision e06c4132.

**Examples:**

Example 1 (python):
```python
import numpy as np
import pandas as pd
import scanpy as sc
import seaborn as sns
import matplotlib.pyplot as plt
import gzip
import shutil
import os.path
from scipy.io import mmread
import tifffile as tf
from scipy.spatial import ConvexHull, convex_hull_plot_2d
from anndata import AnnData
import json
from sklearn.metrics import mutual_info_score
from sklearn.metrics import fowlkes_mallows_score
import warnings
warnings.filterwarnings("ignore") 
import random
import scipy.sparse as sparse
from scipy.sparse import csr_matrix, issparse
#from Banksy_py.banksy.initialize_banksy import initialize_banksy
#from Banksy_py.banksy.run_banksy import run_banksy_multiparam
import squidpy as sq
from random import randint
from tqdm import tqdm
import sklearn.metrics as sk

## modify the X coords of each sample so that they are processed independently
[docs]def adapt_banksy_for_multisample(adata,samplekey='sample'):
    """ Modify the spatial coordinates of each sample in adata so that they can be later be processed together by banksy

    Args:
        adata (AnnData): AnnData object with the cells of the experiment.

        samplekey(str): name of the column in adata.obs where the sample of origin of each cell is stored.

    results:
        adata (AnnData): AnnData object with the cells of the experiment with modified adata.obs['spatial'], ready to perform banksy.
    """
    
    adata.obs['Xres']=adata.obs['x_centroid']
    adata.obs['Yres']=adata.obs['y_centroid']
    gap=adata.obs['x_centroid'].max()+int(adata.obs['x_centroid'].max()/10)
    samplekey='sample'
    counter=0
    sampsel=[]
    for s in adata.obs[samplekey].unique():
        sampsel.append(s)
        adata.obs.loc[~adata.obs[samplekey].isin(sampsel),'Xres']=adata.obs.loc[~adata.obs[samplekey].isin(sampsel),'Xres']+gap
        counter=counter+1
    adata.obs['Yres']=adata.obs['Yres']+1
    adata.obsm['spatial_sample_specific']=adata.obsm['spatial']
    adata.obsm['spatial']=np.array(adata.obs.loc[:,['Xres','Yres']])
    return adata
    
[docs]def define_palette(n_colors=50):
    """ Create a random palette of colors in hex format

    Args:
        n_colors(str): number of colors to be inclued in the palette.

    results:
        colorlist(list): list of generated colors in hex format.
    """
   
    colorlist = []
    n = n_colors
    for i in range(n):
        colorlist.append('#%06X' % randint(0, 0xFFFFFF))
    return colorlist
    
[docs]def domains_by_banksy(adata,plot_path:str,banksy_params:dict,save=True):
    """ Modify the spatial coordinates of each sample in adata so that they can be later be processed together by banksy

    Args:
        adata (AnnData): AnnData object with the cells of the experiment where Banksy will be computed.

        save(boolean): whether to save the resulting object or not.

        plot_path(str): path where to save the plots generated, if desired.

        banksy_params(dict): parameters required to perform banksy.

    results:
        adata (AnnData): Original AnnData object with the cells of the experiment with domains identified assigned to cells.

        adata_res (AnnData): AnnData object resulting of the identification of domains. It contains all intermediate information generated by Banksy.
    """
    
    adata=adapt_banksy_for_multisample(adata)
    coord_keys = ('Xres', 'Yres','spatial')
    prev_clusters=[e for e in adata.obs.columns if 'leiden' in e]
    if len(prev_clusters)>0:
        annotation_key=prev_clusters[0]
    else:
        adata.obs['default_clustering']='0'
        adata.obs['default_clustering']=adata.obs['default_clustering'].astype('category')
        annotation_key='default_clustering'

    banksy_dict = initialize_banksy(
        adata,
        coord_keys,
        banksy_params['k_geom'],
        nbr_weight_decay=banksy_params['nbr_weight_decay'],
        max_m=banksy_params['max_m'],
        plt_edge_hist=True,
        plt_nbr_weights=True,
        plt_agf_angles=False,
        plt_theta=False)
    results_df = run_banksy_multiparam(
        adata,
        banksy_dict,
        banksy_params['lambda_list'], banksy_params['resolutions'],
        color_list = define_palette(n_colors=100), max_m = banksy_params['max_m'], filepath = plot_path,
        key = coord_keys, pca_dims = banksy_params['pca_dims'],
        annotation_key = annotation_key, max_labels = None,
        cluster_algorithm = banksy_params['cluster_algorithm'], match_labels = False, savefig = save, add_nonspatial = False,
        variance_balance = False,
    )
    adata_res=results_df.loc[results_df.index[0],'adata']
    res=adata_res.obs.loc[:,['unique_cell_id',results_df.index[0]]]
    res.columns=['unique_cell_id','spatial_domain']
    adata_res=results_df.loc[results_df.index[0],'adata']
    res=adata_res.obs.loc[:,['unique_cell_id',results_df.index[0]]]
    res.columns=['unique_cell_id','spatial_domain']
    id2domain=dict(zip(res['unique_cell_id'],res['spatial_domain']))
    adata.obs['banksy_domain']=adata.obs['unique_cell_id'].map(id2domain).astype(str)
    adata.obsm['spatial']=adata.obsm['spatial_sample_specific']
    return adata,adata_res
    
    
[docs]def format_data_neighs_colapse(adata,condit,neighs=10):
    """ Redefine the expression of cells in adata by collapsing the expression of its neighbors into each cell (a.k.a pseudobining)

    Args:
        adata (AnnData): AnnData object with the cells of the experiment.

        condit(str): column in adata.obs where the sample each cell belongs to is stored.

        neighs(int): number of neighbors to consider when collapsing the expression of neighboring cells.

    results:
        adata1 (AnnData): AnnData object with expression of cells collapsed from neighboring cells.
    """

    try:
        adata.obsm['spatial']
    except:
        adata.obsm["spatial"]=np.array([adata.obs.X,adata.obs.Y]).transpose().astype('float64')
    adata_copy_int=adata
    sq.gr.spatial_neighbors(adata_copy_int,n_neighs=neighs)
    result=np.zeros([adata.shape[0],adata.shape[1]])
    n=0
    tr=adata_copy_int.obsp['spatial_distances'].transpose()
    tr2=tr>0
    exp=adata_copy_int.to_df()
    for i in tqdm(range(0,adata_copy_int.to_df().shape[0])):
        result[i,:]=np.sum(exp[tr2[i,:].todense().transpose()],axis=0)
    adata1=sc.AnnData(result,obs=adata.obs,var=adata.var)
    return adata1

[docs]def domains_by_rbd(adata,hyperparameters_rbd:dict): #read-based domains
    """ Define cellular domains by collapsing the expression of cells arround each cell (a.k.a pseudobining) and clustering
    Args:
        adata (AnnData): AnnData object with the cells of the experiment.

        hyperparameters_rbd(dict): dictionary with all the parameters required to identify domains based on reads (read based domains).

    results:
        adata (AnnData): Original AnnData object with expression of cells and the domain identified incorporated in a column in adata.obs.

        adataneigh (AnnData): AnnData object where domains have been identified. Cells here include the expression of neighboring cells collapsed into them.
    """

    sample_key='sample'  # sample is considered the "sample_key"
    anndata_list=[]
    for sample in adata.obs[sample_key].unique():
        adata_copy_int = adata[adata.obs[sample_key]==sample]
        adataneigh2=format_data_neighs_colapse(adata,sample_key,neighs=hyperparameters_rbd['neighbors'])
        anndata_list.append(adataneigh2)
    adataneigh=sc.concat(anndata_list) 
    adataneigh.X=np.nan_to_num(adataneigh.X)
    adataneigh=adataneigh[adataneigh.obs['total_counts']>3]
    adataneigh.raw=adataneigh
    sc.pp.neighbors(adataneigh, n_neighbors=20,n_pcs=0)
    sc.tl.umap(adataneigh,min_dist=0.1)
    if hyperparameters_rbd['clustering_algorithm']=='leiden':
        sc.tl.leiden(adataneigh,resolution=hyperparameters_rbd['resolution'],key_added='rbd_domain')
    if hyperparameters_rbd['clustering_algorithm']=='louvain':
        sc.tl.louvain(adataneigh,resolution=hyperparameters_rbd['resolution'],key_added='rbd_domain')    
    if hyperparameters_rbd['clustering_algorithm']=='leiden':
        sc.tl.leiden(adataneigh,resolution=hyperparameters_rbd['resolution'],key_added='rbd_domain')
    if hyperparameters_rbd['clustering_algorithm']=='louvain':
        sc.tl.louvain(adataneigh,resolution=hyperparameters_rbd['resolution'],key_added='rbd_domain')    
    id2domain=dict(zip(adataneigh.obs['unique_cell_id'],adataneigh.obs['rbd_domain']))
    adata.obs['rbd_domain']=adata.obs['unique_cell_id'].map(id2domain).astype(str)
    return adata,adataneigh


[docs]def format_data_neighs(adata,sname,neighs=10):
    """ Redefine the expression of cells in adata by counting the neighnoring cell types of each cell

    Args:
        adata (AnnData): AnnData object with the cells of the experiment.

        sname(str): column in adata.obs where the cluster assigned to each cells are stored.

        neighs(int): number of neighbors to consider when computing neighboring cells.

    results:
        adata1 (AnnData): AnnData object with neighboring cell types included in a cell-by-celltype matrix.
    """
    
    try:
        adata.obsm['spatial']
    except:
        adata.obsm["spatial"]=np.array([adata.obs.X,adata.obs.Y]).transpose().astype('float64')
    adata_copy_int=adata
    sq.gr.spatial_neighbors(adata_copy_int,n_neighs=neighs)
    result=np.zeros([adata.shape[0],len(adata_copy_int.obs[sname].unique())])
    n=0
    tr=adata_copy_int.obsp['spatial_distances'].transpose()
    tr2=tr>0
    for g in tqdm(adata_copy_int.obs[sname].unique()):
        epv=adata_copy_int.obs[sname]==g*1
        opv=list(epv*1)
        result[:,n]=tr2.dot(opv)
        n=n+1
    expmat=pd.DataFrame(result,columns=adata_copy_int.obs[sname].unique())
    adata1=sc.AnnData(expmat,obs=adata.obs)
    return adata1
    
[docs]def compare_domains(adata,domain_keys:list,save=True,plot_path='./'):
   
    """ Compare domains assigned by different methods using ARI. Generate heatmap comparing them

    Args:
        adata (AnnData): AnnData object with the cells of the experiment.

        domain_keys(list): list of the column names in adata.obs where domains are stored.

        save(boolean): whether to save plots on not.

        plot_path(str): path to the folder where to save the resulting plots.

    results:
        ARI (DataFrame): DataFrame consisting of ARI computed between domain idenification methods. 
    """
    
    ARI=pd.DataFrame(index=domain_keys,columns=domain_keys)
    for ind in ARI.index:
        for col in ARI.columns:
            ARI.loc[ind,col]=sk.adjusted_rand_score(adata.obs[ind],adata.obs[col])
    ARI.index=[i.replace('_domain','') for i in ARI.index]
    ARI.columns=[i.replace('_domain','') for i in ARI.columns]
    plt.figure()
    sns.clustermap(ARI.astype(float),cmap='Greens',figsize=(len(ARI.columns)*1.5,len(ARI.columns)*1.5),dendrogram_ratio=0.15)
    if save==True:
        plt.savefig(plot_path+'clustermap_ARI_domains.pdf')
    for s in adata.obs['sample'].unique():
            fig,ax=plt.subplots(nrows=len(domain_keys))
            adatasub=adata[adata.obs['sample']==s]
            s=0
            for groupby in domain_keys:
                sc.pl.spatial(adatasub,color=groupby,spot_size=40,ax=ax[s],show=False)
                s=s+1
            if save==True:
                plt.savefig(plot_path+'map_all_domains_'+str(s)+'.pdf')
    
    return ARI

[docs]def domains_by_nbd(adata,hyperparameters_nbd:dict):
    """ Define cellular domains by collapsing using the cellular identity of neighboring cell types and clustering
    Args:
        adata (AnnData): AnnData object with the cells of the experiment.

        hyperparameters_nbd(dict): dictionary with all the parameters required to identify domains based on neighbors (neighbors based domains).

    results:
        adata (AnnData): Original AnnData object with expression of cells and the domain identified incorporated in a column in adata.obs.

        adataneigh (AnnData): AnnData object where domains have been identified. Cells here include the identity of neighboring cells.
    """

    sample_key='sample'  # sample is considered the "sample_key"
    anndata_list=[]
    for sample in adata.obs[sample_key].unique():
        adata_copy_int = adata[adata.obs[sample_key]==sample]
        adataneigh2=format_data_neighs(adata,hyperparameters_nbd['key'],neighs=hyperparameters_nbd['neighbors'])
        anndata_list.append(adataneigh2)
    adataneigh=sc.concat(anndata_list)
    adataneigh.X=np.nan_to_num(adataneigh.X)
    adataneigh=adataneigh[adataneigh.obs['total_counts']>3]
    adataneigh.raw=adataneigh
    sc.pp.neighbors(adataneigh, n_neighbors=20,n_pcs=0)
    sc.tl.umap(adataneigh,min_dist=0.1)
    if hyperparameters_nbd['clustering_algorithm']=='leiden':
        sc.tl.leiden(adataneigh,resolution=hyperparameters_nbd['resolution'],key_added='nbd_domain')
    if hyperparameters_nbd['clustering_algorithm']=='louvain':
        sc.tl.louvain(adataneigh,resolution=hyperparameters_nbd['resolution'],key_added='nbd_domain')    
    if hyperparameters_nbd['clustering_algorithm']=='leiden':
        sc.tl.leiden(adataneigh,resolution=hyperparameters_nbd['resolution'],key_added='nbd_domain')
    if hyperparameters_nbd['clustering_algorithm']=='louvain':
        sc.tl.louvain(adataneigh,resolution=hyperparameters_nbd['resolution'],key_added='nbd_domain')    
    id2domain=dict(zip(adataneigh.obs['unique_cell_id'],adataneigh.obs['nbd_domain']))
    adata.obs['nbd_domain']=adata.obs['unique_cell_id'].map(id2domain).astype(str)
    return adata,adataneigh

[docs]def spatial_plot(adata,groupby='nbd_domain',save=False,plot_path='./'):
    """ Generate spatial plot of each sample in an AnnData object, with cells color as required
    Args:
        adata (AnnData): AnnData object with the cells of the experiment.

        groupby(str): name of the column in adata.obs to use to color cells.

        save(boolean):whether to save the resulting plots or not.

        plot_path(str): if required, path where to save the resulting plots.


    results:
        None.
    """
    
    for s in adata.obs['sample'].unique():
            adatasub=adata[adata.obs['sample']==s]
            sc.pl.spatial(adatasub,color=groupby,spot_size=40,vmax='p99',show=False)
            if save==True:
                plt.savefig(plot_path+'spatial_map_'+str(s)+'_by_'+str(groupby)+'.pdf')
```

---

## Overview: module code — Xenium_Benchmarking 1.0.0. documentation

**URL:** http://127.0.0.1:9185/en/latest/_modules/index.html

**Contents:**
- All modules for which code is available

© Copyright 2024, nima rafati. Revision e06c4132.

---

## Welcome to Xenium_Benchmarking documentation! — Xenium_Benchmarking 1.0.0. documentation

**URL:** http://127.0.0.1:9185/en/latest/index.html

**Contents:**
- Welcome to Xenium_Benchmarking documentation!

This is a ReadTheDoc for public repository to reproduce the analysis presented in the study available here:

Marco Salas et al. Optimizing Xenium In Situ data utility by quality assessment and best practice analysis workflows , 2024.

Abstract of the study

The Xenium In Situ platform is a new spatial transcriptomics product commercialized by 10X Genomics capable of mapping hundreds of genes in situ at a subcellular resolution. Given the multitude of commercially available spatial transcriptomics technologies, recommendations in choice of platform and analysis guidelines are increasingly important. Herein, we explore 25 Xenium datasets generated from multiple tissues and species comparing scalability, resolution, data quality, capacities and limitations with eight other spatially resolved transcriptomics technologies and commercial platforms. In addition, we benchmark the performance of multiple open source computational tools, when applied to Xenium datasets, in tasks including preprocessing, cell segmentation, selection of spatially variable features and domain identification. This study serves as the first independent analysis of the performance of Xenium, and provides best practices and recommendations for analysis of such datasets.

© Copyright 2024, nima rafati. Revision e06c4132.

---

## xb.comparing — Xenium_Benchmarking 1.0.0. documentation

**URL:** http://127.0.0.1:9185/en/latest/_modules/xb/comparing.html

**Contents:**
- Source code for xb.comparing

© Copyright 2024, nima rafati. Revision e06c4132.

**Examples:**

Example 1 (python):
```python
import numpy as np
import pandas as pd
import scanpy as sc
import seaborn as sns
import matplotlib.pyplot as plt
import gzip
import shutil
import os.path
from scipy.io import mmread
import tifffile as tf
from scipy.spatial import ConvexHull, convex_hull_plot_2d
from anndata import AnnData
import json
from sklearn.metrics import mutual_info_score
from sklearn.metrics import fowlkes_mallows_score

[docs]def combine_med(medians,tag):
    """ Combine precomputed medians into a single dataframe

    Args:
        medians(list): list of precomputed medians of expression.

        tag(str): tag to be added as a column to the list of medians. In here, this is the methods the medians where computed from.
    
    results:
        mm(DataFrame): formated medians into a DataFrame.
    """

    mm=pd.DataFrame(medians,columns=['ratio'])
    mm['method']=tag
    return mm


[docs]def median_calculator(adata_dict,df_filt):
    """ Calculate medians expression for cells profiled with each technology compared to a reference single cell RNAseq dataset

    Args:
        adata_dict (dict): dictionary including the names of the datasets analyzed as .keys() and AnnData's of each technologies as .values(). It includes a reference scRNAseq dataset in 'anno_scRNAseq'.

        df_filt(DataFrame): dataframe including the list of genes to be compared in .index.  
    
    results:
        means(dict): dictionary of means computed with names of the datasets in .keys() and a list of medians computed as .values().

        genes_s(dict):dictionary of gene name of the means computed with names of the datasets in .keys() and a list of neme of the genes that have been used to compute medians computed as .values().
    """

    gg=['anno_scRNAseq','anno_CosMx', 'anno_Hybriss', 'anno_MERFISH', 'anno_ResolveBio', 'anno_Vizgen', 'anno_Xenium']
    genes_s  = {
        'anno_scRNAseq': [],
         'anno_starmap': [],
         'anno_allen_smfish': [],
         'anno_MERFISH': [],
        'anno_Hybriss': [],
         'anno_osmfish':[],
         'anno_seqFISH': [],
         'anno_exseq': [],
         'anno_Vizgen':[],
         'anno_baristaseq': [],
         'anno_Xenium': [],
        'anno_ResolveBio': [],
        'anno_CosMx': [],
    }
    means  = {
        'anno_scRNAseq': [],
         'anno_starmap': [],
         'anno_allen_smfish': [],
         'anno_MERFISH': [],
        'anno_Hybriss': [],
         'anno_osmfish':[],
         'anno_seqFISH': [],
         'anno_exseq': [],
         'anno_Vizgen':[],
         'anno_baristaseq': [],
         'anno_Xenium': [],
        'anno_ResolveBio': [],
        'anno_CosMx': [],
    }
    for i,gene in tqdm(enumerate(df_filt.index)):
        RNA_S=[]
        print(gene)
        if np.sum(adata_dict['anno_scRNAseq'][:, adata_dict['anno_scRNAseq'].var.index == (gene)].X>minreads)>0:
            for key in gg:
                if key == 'anno_scRNAseq':
                    rna_subset = adata_dict[key][:, adata_dict[key].var.index == (gene)]
                    print(rna_subset.shape)
                    rna_median = np.median(list(rna_subset.X[rna_subset.X > minreads]))
                else:
                    if gene in adata_dict[key].var.index:
                        subset = adata_dict[key][:, adata_dict[key].var.index == (gene)]
                        median_exp = np.median(subset.X[subset.X > minreads])
                        df_int = pd.DataFrame(subset.X[subset.X > minreads])
                        df_int['method'] = key
                        df_int[0].mean()/rna_median
                        RNA_S.append(df_int)
                        means[key].append(df_int[0].mean()/rna_median)
                        genes_s[key].append(gene)
                    if len(RNA_S) < 1:
                        continue
                    else:
                        RNA_df = pd.concat(RNA_S)
                        RNA_df=RNA_df.reset_index()

            RNA_df['color'] = RNA_df.method.map(color_dicitonary)

    return means,genes_s
```

---

## xb.simulating — Xenium_Benchmarking 1.0.0. documentation

**URL:** http://127.0.0.1:9185/en/latest/_modules/xb/simulating.html

**Contents:**
- Source code for xb.simulating

© Copyright 2024, nima rafati. Revision e06c4132.

**Examples:**

Example 1 (python):
```python
import numpy as np
import pandas as pd
import scanpy as sc
import seaborn as sns
import matplotlib.pyplot as plt
import gzip
import shutil
import os.path
from scipy.io import mmread
import tifffile as tf
from scipy.spatial import ConvexHull, convex_hull_plot_2d
from anndata import AnnData
import json
from sklearn.metrics import mutual_info_score
from sklearn.metrics import fowlkes_mallows_score

[docs]def missegmentation_simulation(adata_sc_sub,missegmentation_percentage=0.1):
    """ Simulate missegmentation using a reference single cell data in adata form. 

    Args:
        adata_sc_sub (AnnData): AnnData object with the cells of the experiment before simulating the missegmentation   
        missegmentation_percentage (float): percentage of cells (%) that are presenting missegmentation

    results:
        adata_sc_sub(AnnData): AnnData object with the cells where missegmentation has been simulated according to input parameters
    """

    exp=adata_sc_sub.to_df()
    if missegmentation_percentage>0:
        cells_affected=int(exp.shape[0]*(missegmentation_percentage/100))
        for num in tqdm(range(0,cells_affected)):
            missegmentation_importance=random.sample(range(0,10),1)[0]*0.1
            source=random.sample(list(exp.index),1)[0]
            target=random.sample(list(exp.index),1)[0]
            exp.loc[target,:]=exp.loc[target,:]+(exp.loc[source,:]*missegmentation_importance)
        adata_sc_sub.X=np.array(exp.astype(int))
    return adata_sc_sub

[docs]def noise_adder(adata_sc,percentage_of_noise=0.1):
    """ Add noise to a single cell data inputed according to input parameters 

    Args:
        adata_sc (AnnData): AnnData object with the cells of the experiment before adding noise
        percentage_of_noise (float): percentage of noise events (%) in relation to the total amounts of cells

    results:
        adata_sc(AnnData): AnnData object with the cells where noise has been added
    """

    noise_events=int(np.sum(adata_sc.X)*(percentage_of_noise/100))
    for i in range(0,noise_events):
        x=random.sample(range(0,adata_sc.X.shape[0]),1)
        y=random.sample(range(0,adata_sc.X.shape[1]),1)
        change=random.sample([-1,1],1)
        adata_sc.X[x,y]=adata_sc.X[x,y]+change
    adata_sc.X[adata_sc.X<-1]=0
    return adata_sc

[docs]def subset_of_single_cell(adata_sc_sub,markers,random_markers_percentage=0,
                          reads_x_cell=None,number_of_markers=200,
                         n_reads_x_gene=40,percentage_of_noise=0.1,ms_percentage=0.1):
    """ Transform a single cell data to present spatial characteristics

    Args:
        adata_sc_sub (AnnData): AnnData object with the cells obtained from single cell datasets before transforming them into spatial-like datasets  
        markers (DataFrame): dataframe incluing the main markers identified per cluster per cluster
        random_markers_percentage (float): percentage of non-marker genes included randomly in the genes selected for the panel
        reads_x_cell=None
        n_reads_x_gene (int,None): if int, final number of reads/cells required in the spatial-like datasets. If None, cells are not transformed
        number_of_markers (int): total number of genes to be included in the simulated dataset.
        n_reads_x_gene (int): final number of reads/gene required in the spatial-like datasets
        percentage_of_noise (float): percentage of noise events (%) in relation to the total amounts of cells
        ms_percentage (float): percentage of cells (%) that are presenting missegmentation

    results:
        adata_sc(AnnData): AnnData object with the cells after transfroming them into spatial-like datasets
    """
                             
    mk=[]
    number_of_markers_x_cluster=int(np.ceil(number_of_markers/markers.shape[1])+1)
    for ind in  markers.index[0:number_of_markers_x_cluster]:
        for col in markers.columns:
            mk.append(markers.loc[ind,col])
    mk=np.unique(mk)
    if len(mk)>number_of_markers:
        mk=random.sample(mk,number_of_markers)
    
    sampling_amount=(int(len(np.unique(mk))*(random_markers_percentage/100)))
    newg=random.sample(list(adata_sc_sub.var.index),sampling_amount)
    sel=random.sample(range(0,len(mk)),len(newg))
    ii=0
    for el in sel:
        mk[el]=newg[ii]
        ii=ii+1
    mk=list(mk)
    adata_sc=adata_sc_sub[:,adata_sc_sub.var.index.astype(int).isin(mk)].copy()
     ###THIS STEP MAKES MORE EXPRESSED GENES TO BE LESS DETECTED 
    norm_factors=np.percentile(adata_sc.X,99.9,axis=0)+1
    
    #number of reads per gene (aprox)
   ##WE HAVE COMENTED THIS# adata_sc.X=np.array(adata_sc.to_df().div(np.array(norm_factors)/n_reads_x_gene,axis=1).astype(int))
    # segmentation_simulator
    adata_sc=missegmentation_simulation(adata_sc,missegmentation_percentage=ms_percentage)
    ###ADD RANDOM NOISE
    adata_sc=noise_adder(adata_sc,percentage_of_noise=percentage_of_noise)
    if reads_x_cell is not None:
        sc.pp.downsample_counts(adata_sc,counts_per_cell=reads_x_cell)
    print(adata_sc.shape)
    return adata_sc

[docs]def entropy(clustering):
    """ Compute entropy

    Args:
        clustering (list): list of clusters assigned to cells.

    results:
        entropy_value(float): entropy value computed.
    """
    
    _, counts = np.unique(clustering, return_counts=True)
    proportions = counts / len(clustering)
    entropy_value=-np.sum(proportions * np.log(proportions))
    return entropy_value

[docs]def compute_vi(ground_truth, predicted):
    """ Compute variation of information for comparing two different clusterings

    Args:
        ground_truth (list): list of reference clusters given to cells profiled.

        predicted (list): list of predicted/computed clusters for cells profiled.

    results:
        vi_score(float): variation of information.
    """    
    
    mi = mutual_info_score(ground_truth, predicted)
    h_gt = entropy(ground_truth)
    h_pred = entropy(predicted)
    vi_score = h_gt + h_pred - 2 * mi
    return vi_score



[docs]def compute_fmi(ground_truth, predicted):
    """ Compute fowlkes mallows index for two different clusterings

    Args:
        ground_truth (list): list of reference clusters given to cells profiled.

        predicted (list): list of predicted/computed clusters for cells profiled.

    results:
        fmi_score(float): fowlkes mallows index
    """ 

    fmi_score = fowlkes_mallows_score(ground_truth, predicted)
    return fmi_score



[docs]def keep_nuclei_and_quality(adata1,overlaps_nucleus=1,qvmin=20):
    """ Redefine cell expression based on nuclei expression an quality of detected reads

    Args:
        adata1 (AnnData): AnnData object with the cells of the experiment before filtereing reads based on quality or nuclear/non-nuclear.

        overlaps_nucleus(int): Keep reads overlapping nucleus only (1) or all (2).

        qvmin(int): Define minimum quality (qv) of reads to keep in the analysis. 

    results:
        adata1nuc(AnnData): AnnData object with the cells redefined based to input parameters.
    """

    if overlaps_nucleus==1:
        subset1=adata1.uns['spots'].loc[adata1.uns['spots']['overlaps_nucleus']==overlaps_nucleus,:]
    if overlaps_nucleus==0:
        subset1=adata1.uns['spots']
    subset1=subset1[subset1['qv']>qvmin]
    ct1=pd.crosstab(subset1['cell_id'],subset1['feature_name'])
    adataobs=adata1.obs.loc[adata1.obs['cell_id'].isin(ct1.index),:]
    av=adata1.var.index[adata1.var.index.isin(ct1.columns)]#.isin(adata1.var.index)
    ct1=ct1.loc[:,av]
    adataobs.index=adataobs['cell_id']
    adataobs.index.name='ind'
    ct1=ct1.loc[ct1.index.isin(adataobs['cell_id']),:]
    adata1nuc=sc.AnnData(np.array(ct1),obs=adataobs)#,var=adata1.var)
    return adata1nuc

# using a baseline, modify parameters one by one
# making it into a function
[docs]def allcombs(adata):
    """ Simulate preprocessing workflows and extract results based on it

    Args:
        adata (AnnData): AnnData object with the cells of the experiment.

    results:
        allres(DataFrame): Clustering obtained with different preprocessing workflows.
    """

    default={'nuc':1,'npcs':0,'neighs':16,'qvs':0,'scale':True,'hvgs':False,'ts':100,'norm':True,'lg':True} 
    try:
        del allres
    except:
        print('first run')
    nucdic={1:'nuc',0:'cell'}
    neighs=[16,12,6,20]
    npcs=[0,15,25]
    ts=[100,10,1000,None]
    qvs=[0,20,30]
    scales=[True,False]
    hvgs=[False,True]
    norm=[True,False]
    logs=[True,False]
    perc=0.1
    for qv in qvs:
        for nuc in [1,0]:
            if nuc==1:
                adata_f1=keep_nuclei_and_quality(adata.copy(),overlaps_nucleus=1,qvmin=qv)
                adata_f1=adata_f1.copy()
            if nuc==0:
                adata_f1=keep_nuclei_and_quality(adata.copy(),overlaps_nucleus=0,qvmin=qv)
                adata_f1.uns['spots']=[]
            for target_sum in ts:
                for neigh in neighs:
                    for nm in norm:
                        for npc in npcs:
                            for scale in scales:
                                for lgo in logs:
                                    for hvg in hvgs:
                                        nv=neigh!=default['neighs']
                                        nv=nv+(nuc!=default['nuc'])
                                        nv=nv+(qv!=default['qvs'])
                                        nv=nv+(npc!=default['npcs'])
                                        nv=nv+(scale!=default['scale'])
                                        nv=nv+(hvg!=default['hvgs'])
                                        nv=nv+(target_sum!=default['ts'])
                                        nv=nv+(nm!=default['norm'])
                                        nv=nv+(lgo!=default['lg'])
                                        #print(nv)
                                        if nv==0:
                                            adata_f2=adata_f1.copy()
                                            print('DEFAULT')
                                            result,ttc=main_preprocessing(adata_f2,neigh=neigh,npc=npc,target_sum=target_sum,scale=scale,hvg=hvg,default=True,norm=nm,lg=lgo)
                                            sumresult=result.obs.loc[:,['leiden_1_4','louvain_1_4']]
                                            sumresult.columns=['DEFAULT_leid','DEFAULT_louv']
                                            try:
                                                allres=pd.merge(allres,sumresult, left_index=True, right_index=True)
                                            except:
                                                allres=sumresult
                                        if nv==1:
                                            adata_f2=adata_f1.copy()
                                            print(nucdic[nuc]+'_qv'+str(qv)+'_neighs'+str(neigh)+'_npc'+str(npc)+'_ts'+str(target_sum)+'_hvg_'+str(hvg)+'_scale_'+str(scale))
                                            result=main_preprocessing(adata_f2,neigh=neigh,npc=npc,target_sum=target_sum,scale=scale,hvg=hvg,total_clusters=ttc,norm=nm,lg=lgo)
                                            sumresult=result.obs.loc[:,['leiden_1_4','louvain_1_4']]
                                            sumresult.columns=[nucdic[nuc]+'_qv'+str(qv)+'_ng'+str(neigh)+'_pc'+str(npc)+'_ts'+str(target_sum)+'_hvg_'+str(hvg)+'_scale_'+str(scale)+'_norm_'+str(nm)+'_log_'+str(lgo)+'_leid',nucdic[nuc]+'_qv'+str(qv)+'_ng'+str(neigh)+'_pc'+str(npc)+'_ts'+str(target_sum)+'_hvg_'+str(hvg)+'_scale_'+str(scale)+'_norm_'+str(nm)+'_log_'+str(lgo)+'_louv']
                                            try:
                                                allres=pd.merge(allres,sumresult, left_index=True, right_index=True)
                                            except:
                                                allres=sumresult
    return allres



[docs]def main_preprocessing(adata,target_sum=100,mincounts=10,mingenes=3,neigh=15,npc=0,nuc=1,scale=False,hvg=False,default=False,total_clusters=30,default_resol=1.6,logstatus=True,normstatus=True):
    """ preprocess and cluster cells in an Anndata object given some input parameters

    Args:
        adata(AnnData): AnnData object with the cells of the experiment before simulating the missegmentation.

        target_sum(int or None): Target sum to use if the normalization is done based on library size. None is used for automatic calculation of library size.

        mincounts (int): Minimum amount of counts detected in a cell to pass the quality filters.

        mingenes (int): Minimum amount of genes expressed in a cell to pass the quality filters.

        neigh(int): number of neighbors to used when calculating the nearest neighbors by sc.pp.neighbors().

        npc(int): number of principal components to used when calculating the nearest neighbors by sc.pp.neighbors().

        nuc(int): wether to use only nuclear reads (1) or all reads (0).

        scale(boolean): whether to scale the data or not.

        hvg(boolean): whether to select highly variable genes for further processing or not.

        default(boolean): whether the run is the original one or not.

        total_clusters (int): number of clusters to obtain in the process of clustering (+-2).

        default_resol(float): clustering resolution to use as a default when clustering.

        logstatus(boolean): Whether to log-transforms cells.

        normstatus(boolean): Whether to normalize based cells or not.

    results:
        adata(AnnData): AnnData object after preprocessing and clustering.
    """
     
    adata.layers['raw']=adata.X.copy()
    sc.pp.filter_cells(adata,min_counts=mincounts)
    sc.pp.filter_cells(adata,min_genes=mingenes)
    adata.raw=adata
    adata.layers['raw']=adata.X.copy()
    if normstatus=='pearson':
        sc.experimental.pp.normalize_pearson_residuals(adata)
    else:
        if normstatus==True:
            sc.pp.normalize_total(adata, target_sum=target_sum)
        if logstatus==True:
            sc.pp.log1p(adata)
        if hvg==True:
            sc.pp.highly_variable_genes(adata, min_mean=0.0125, max_mean=12, min_disp=0.25)
            adata = adata[:, adata.var.highly_variable]
        if scale==True:
            sc.pp.scale(adata)
    #remove nans, inf and -ind
    adata.X=np.array(adata.to_df().fillna(0))
    adata.X[adata.X==-np.inf]=0
    adata.X[adata.X==np.inf]=0
#    adata.X.fillna(0, inplace=True)
    sc.pp.pca(adata)
    print(adata.shape)
    sc.pp.neighbors(adata, n_neighbors=neigh, n_pcs=npc)
#    sc.tl.leiden(adata,resolution=2.2,key_added='leiden_2_2')
    resol=default_resol
    sc.tl.leiden(adata,resolution=resol,key_added='leiden_1_4')
    numclust=int(np.max(adata.obs['leiden_1_4'].astype(int)))
    targetnum=total_clusters
    if default==True:
        targetnum=numclust
    if abs(numclust-targetnum)>3:
        i=0
        while abs(int(numclust)-int(targetnum))>3:
       #     print('iter '+str(i))
            if numclust>targetnum:
                resol=resol-0.05
            if numclust<targetnum:  
                resol=resol+0.05
            sc.tl.leiden(adata,resolution=resol,key_added='leiden_1_4')
            numclust=np.max(adata.obs['leiden_1_4'].astype(int))
            i=i+1
            if i >100:
                break
    resol=default_resol
    sc.tl.louvain(adata,resolution=resol,key_added='louvain_1_4')
    numclust=np.max(adata.obs['louvain_1_4'].astype(int))
    if abs(numclust-targetnum)>3:
        i=0
        while abs(int(numclust)-int(targetnum))>3:
            if numclust>targetnum:
                resol=resol-0.05
            if numclust<targetnum:  
                resol=resol+0.05
            sc.tl.leiden(adata,resolution=resol,key_added='louvain_1_4')
            numclust=np.max(adata.obs['louvain_1_4'].astype(int))
            i=i+1
            if i >100:
                break
    if default==True:
        return adata,targetnum
    else:
        return adata

[docs]def allcombs_simulated(adata,default_key='class'):
    """ Simulate preprocessing workflows and extract results based on it for simulated data

    Args:
        adata (AnnData): AnnData object with the cells of the experiment.

        default_key(str): name of the column in adata.obs where the reference cell types/clusters are stored.
    
    results:
    allres(DataFrame): Clustering obtained with different preprocessing workflows.
    """
     
    default={'nuc':1,'npcs':0,'neighs':12,'qvs':0,'scale':False,'hvgs':False,'ts':1000000}# default is never done
    try:
        del allres
    except:
        print('first run')
    tot=0
    total_combs=3000#3000 
    neighs=[12,16]#12
    npcs=[0,20,40]
    ts=[10,100,1000,None]#1000
    qvs=[0]
    scales=[False,True]
    hvgs=[False,True]#True
    log=[True,False]#100,80
    norm=[True,False,'pearson']#,
    perc=0.1
    df_resol=0.4
    nuc=1
    for lg in log:
        for target_sum in ts:
            for neigh in neighs:
                for npc in npcs:
                    for scale in scales:
                        for hvg in hvgs:
                            for nm in norm:
                                if tot>total_combs:
                                    print('Broken')
                                    break
                                tot=tot+1
                                print(tot)
                                try:
                                    if nm=='pearson':
                                        print(str(lg)+str(scale)+str(hvg)+str(ts))
                                        if lg==True and scale==True and hvg==True and target_sum==None:
                                            ttc=len(np.unique(adata.obs[default_key]))
                                            adata_f1=adata.copy()
                                            adata_f2=adata_f1.copy()
                                            result=main_preprocessing(adata_f2,neigh=neigh,npc=npc,target_sum=target_sum,scale=scale,hvg=hvg,total_clusters=ttc,default_resol=df_resol,logstatus=lg,normstatus=nm)
                                            sumresult=result.obs.loc[:,['leiden_1_4','louvain_1_4']]
                                            sumresult.columns=['norm'+str(nm)+'_lg'+str(lg)+'_ng'+str(neigh)+'_pc'+str(npc)+'_ts'+str(target_sum)+'_hvg_'+str(hvg)+'_scale_'+str(scale)+'_leid','norm'+str(nm)+'_lg'+str(lg)+'_ng'+str(neigh)+'_pc'+str(npc)+'_ts'+str(target_sum)+'_hvg_'+str(hvg)+'_scale_'+str(scale)+'_louvain']
                                            try:
                                                allres=pd.merge(allres,sumresult, left_index=True, right_index=True)
                                            except:
                                                allres=sumresult
                                    else:
                                        ttc=len(np.unique(adata.obs[default_key]))
                                        adata_f1=adata.copy()
                                        adata_f2=adata_f1.copy()
                                        result=main_preprocessing(adata_f2,neigh=neigh,npc=npc,target_sum=target_sum,scale=scale,hvg=hvg,total_clusters=ttc,default_resol=df_resol,logstatus=lg,normstatus=nm)
                                        sumresult=result.obs.loc[:,['leiden_1_4','louvain_1_4']]
                                        sumresult.columns=['norm'+str(nm)+'_lg'+str(lg)+'_ng'+str(neigh)+'_pc'+str(npc)+'_ts'+str(target_sum)+'_hvg_'+str(hvg)+'_scale_'+str(scale)+'_leid','norm'+str(nm)+'_lg'+str(lg)+'_ng'+str(neigh)+'_pc'+str(npc)+'_ts'+str(target_sum)+'_hvg_'+str(hvg)+'_scale_'+str(scale)+'_louvain']
                                        try:
                                            allres=pd.merge(allres,sumresult, left_index=True, right_index=True)
                                        except:
                                            allres=sumresult
                                except:
                                    print('norm'+str(nm)+'_lg'+str(lg)+'_ng'+str(neigh)+'_pc'+str(npc)+'_ts'+str(target_sum)+'_hvg_'+str(hvg)+'_scale_'+str(scale)+'_leid','lg'+str(lg)+'_ng'+str(neigh)+'_pc'+str(npc)+'_ts'+str(target_sum)+'_hvg_'+str(hvg)+'_scale_'+str(scale))

    allres['RESULTS']=adata.obs[default_key]                            
    return allres
```

---

## xb.formatting — Xenium_Benchmarking 1.0.0. documentation

**URL:** http://127.0.0.1:9185/en/latest/_modules/xb/formatting.html

**Contents:**
- Source code for xb.formatting

© Copyright 2024, nima rafati. Revision e06c4132.

**Examples:**

Example 1 (python):
```python
import numpy as np
import pandas as pd
import scanpy as sc
import seaborn as sns
import matplotlib.pyplot as plt
import gzip
import shutil
import os.path
from scipy.io import mmread
import tifffile as tf
from scipy.spatial import ConvexHull, convex_hull_plot_2d
from anndata import AnnData
import json
import scipy as sp
from pathlib import Path
import tifffile
from xb.util import get_image_shape, extract_physical_sizes, convert_polygons_to_label_image_xenium


[docs]def format_xenium_adata(path,tag,output_path):
    """ Format xenium data (output from the machine) to adata format, using the original Xenium format (pre-release)  

    Args:
        path(str): path to the folder where the output of the Xenium machine is stored.

        tag(str): sample tag to be added to be added to all cells formated from the section. 

        output_path(str): path where to store the resulting adata object.

    results:
        adata: AnnData object with the formated cells
    """

    #decompress
    if os.path.isfile(path+'/transcripts.csv')==False:
        with gzip.open(path+'/transcripts.csv.gz', 'rb') as f_in:
            with open(path+'/transcripts.csv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cell_feature_matrix/barcodes.tsv')==False:
        with gzip.open(path+'/cell_feature_matrix/barcodes.tsv.gz', 'rb') as f_in:
            with open(path+'/cell_feature_matrix/barcodes.tsv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cell_feature_matrix/features.tsv')==False:
        with gzip.open(path+'/cell_feature_matrix/features.tsv.gz', 'rb') as f_in:
            with open(path+'/cell_feature_matrix/features.tsv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cell_feature_matrix/matrix.mtx')==False:
        with gzip.open(path+'/cell_feature_matrix/matrix.mtx.gz', 'rb') as f_in:
            with open(path+'/cell_feature_matrix/matrix.mtx', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cells.csv')==False:
        with gzip.open(path+'/cells.csv.gz', 'rb') as f_in:
            with open(path+'/cells.csv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)
    a = mmread(path+'/cell_feature_matrix/matrix.mtx')
    ad=a.todense()
    cell_info=pd.read_csv(path+r"/cells.csv")
    features=pd.read_csv(path+'/cell_feature_matrix/features.tsv',sep='\t',header=None,index_col=0)
    barcodes=pd.read_csv(path+'/cell_feature_matrix/barcodes.tsv',header=None,index_col=0)
    adata=sc.AnnData(ad.transpose(),obs=cell_info,var=features)
    adata.var.index.name='index'
    adata.var.columns=['gene_id','reason_of_inclusion']
    panel_info=pd.read_csv(path+'/panel.tsv',sep='\t')
    adata.obsm['spatial']=np.array(adata.obs.loc[:,['x_centroid','y_centroid']])
    try:
        panel_info['Gene']
    except:
        panel_info['Gene']=panel_info['Name']
    dict_annotation=dict(zip(panel_info['Gene'],panel_info['Annotation']))
    dict_ENSEMBL=dict(zip(panel_info['Gene'],panel_info['Ensembl ID']))
    adata.var['Annotation']=adata.var.index.map(dict_annotation)
    adata.var['Ensembl ID']=adata.var.index.map(dict_ENSEMBL)
    adata.var['in_panel']=adata.var.index.isin(panel_info['Gene'])
    transcripts=pd.read_csv(path+'/transcripts.csv',index_col=0)
    if os.path.isfile(path+'/background.tiff')==False:
        format_background(path)
    IM=tf.TiffFile(path+'/background.tiff')
    position1_series = IM.series[0]
    position1_series.axes
    position1 = position1_series.asarray()
    image_downsize_fact=1/(2000/np.max(position1.shape))
    pos1_resized=np.resize(position1,(position1.shape/image_downsize_fact).astype(int))
    adata.uns={"spatial":{tag:{"scalefactors":{"tissue_um_to_pixel":1/0.2125,"tissue_hires_scalef":1/(0.2125*image_downsize_fact)},"images":{"hires":pos1_resized}}}} 
    adata.uns['spots']=transcripts
    try:
        UMAP=pd.read_csv(path+'/analysis/umap/gene_expression_2_components/projection.csv',index_col=0)
        adata.obsm['X_umap']=np.array(UMAP)
        TSNE=pd.read_csv(path+'/analysis/tsne/gene_expression_2_components/projection.csv',index_col=0)
        adata.obsm['X_tsne']=np.array(TSNE)
        PCA=pd.read_csv(path+'/analysis/PCA/gene_expression_10_components/projection.csv',index_col=0)
        adata.obsm['X_pca']=np.array(PCA)
        clusters=pd.read_csv(path+'/analysis/clustering/gene_expression_graphclust/clusters.csv',index_col=0)
        adata.obs['graph_clusters']=list(clusters['Cluster'].astype(str))
        kmeans2=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans2_clusters']=list(kmeans2['Cluster'].astype(str))
        kmeans3=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_3_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans3_clusters']=list(kmeans3['Cluster'].astype(str))
        kmeans4=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_4_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans4_clusters']=list(kmeans4['Cluster'].astype(str))
        kmeans5=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_5_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans5_clusters']=list(kmeans5['Cluster'].astype(str))
        kmeans6=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_6_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans6_clusters']=list(kmeans6['Cluster'].astype(str))
        kmeans7=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_7_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans7_clusters']=list(kmeans7['Cluster'].astype(str))
        kmeans8=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_8_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans8_clusters']=list(kmeans8['Cluster'].astype(str))
        kmeans9=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_9_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans9_clusters']=list(kmeans9['Cluster'].astype(str))
        kmeans10=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_10_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans10_clusters']=list(kmeans10['Cluster'].astype(str))
    except:
        print('UMAP and clusters_could not be recovered')
    adata.obs['cell_id']=adata.obs['cell_id'].astype(str)
    adata.write(output_path+tag+'.h5ad')
    return adata
    

[docs]def format_xenium_adata_2023(path,tag,output_path):
    """ Format xenium data (output from the machine) to adata format, considerin the format used by Xenium in Q1 2023  

    Args:
        path(str): path to the folder where the output of the Xenium machine is stored.

        tag(str): sample tag to be added to be added to all cells formated from the section. 

        output_path(str): path where to store the resulting adata object.

    results:
        adata: AnnData object with the formated cells.
    """

    #decompress
    if os.path.isfile(path+'/transcripts.csv')==False:
        with gzip.open(path+'/transcripts.csv.gz', 'rb') as f_in:
            with open(path+'/transcripts.csv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cell_feature_matrix/barcodes.tsv')==False:
        with gzip.open(path+'/cell_feature_matrix/barcodes.tsv.gz', 'rb') as f_in:
            with open(path+'/cell_feature_matrix/barcodes.tsv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cell_feature_matrix/features.tsv')==False:
        with gzip.open(path+'/cell_feature_matrix/features.tsv.gz', 'rb') as f_in:
            with open(path+'/cell_feature_matrix/features.tsv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cell_feature_matrix/matrix.mtx')==False:
        with gzip.open(path+'/cell_feature_matrix/matrix.mtx.gz', 'rb') as f_in:
            with open(path+'/cell_feature_matrix/matrix.mtx', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cells.csv')==False:
        with gzip.open(path+'/cells.csv.gz', 'rb') as f_in:
            with open(path+'/cells.csv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)
    a = mmread(path+'/cell_feature_matrix/matrix.mtx')
    ad=a.todense()
    cell_info=pd.read_csv(path+r"/cells.csv")
    features=pd.read_csv(path+'/cell_feature_matrix/features.tsv',sep='\t',header=None,index_col=0)
    barcodes=pd.read_csv(path+'/cell_feature_matrix/barcodes.tsv',header=None,index_col=0)
    adata=sc.AnnData(ad.transpose(),obs=cell_info,var=features)
    adata.var.index.name='index'
    adata.var.columns=['gene_id','reason_of_inclusion']
    # Opening JSON file
    f = open(path+'/gene_panel.json')
    # returns JSON object as 
    # a dictionary
    data = json.load(f)
    # Iterating through the json
    # list
    geness=[]
    idss=[]
    descriptorss=[]
    for r in range(len(data['payload']['targets'])):
        geness.append(data['payload']['targets'][r]['type']['data']['name'])
        try:
            idss.append(data['payload']['targets'][r]['type']['data']['id'])
        except:
            idss.append('newid_'+str(r)) 
        try:
            descriptorss.append(data['payload']['targets'][r]['type']['descriptor'])
        except:
            descriptorss.append('other')
    # Closing file
    f.close()

    dict_inpanel=dict(zip(geness,descriptorss))
    dict_ENSEMBL=dict(zip(geness,idss))
    adata.var['Ensembl ID']=adata.var['gene_id'].map(dict_ENSEMBL)
    adata.var['in_panel']=adata.var['gene_id'].map(dict_inpanel)
    transcripts=pd.read_csv(path+'/transcripts.csv',index_col=0)
    adata.uns['spots']=transcripts
    try:
        UMAP=pd.read_csv(path+'/analysis/umap/gene_expression_2_components/projection.csv',index_col=0)
        adata.obsm['X_umap']=np.array(UMAP)
        TSNE=pd.read_csv(path+'/analysis/tsne/gene_expression_2_components/projection.csv',index_col=0)
        adata.obsm['X_tsne']=np.array(TSNE)
        PCA=pd.read_csv(path+'/analysis/PCA/gene_expression_10_components/projection.csv',index_col=0)
        adata.obsm['X_pca']=np.array(PCA)
        clusters=pd.read_csv(path+'/analysis/clustering/gene_expression_graphclust/clusters.csv',index_col=0)
        adata.obs['graph_clusters']=list(clusters['Cluster'].astype(str))
        kmeans2=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans2_clusters']=list(kmeans2['Cluster'].astype(str))
        kmeans3=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans3_clusters']=list(kmeans3['Cluster'].astype(str))
        kmeans4=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans4_clusters']=list(kmeans4['Cluster'].astype(str))
        kmeans5=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans5_clusters']=list(kmeans5['Cluster'].astype(str))
        kmeans6=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans6_clusters']=list(kmeans6['Cluster'].astype(str))
        kmeans7=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans7_clusters']=list(kmeans7['Cluster'].astype(str))
        kmeans8=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans8_clusters']=list(kmeans8['Cluster'].astype(str))
        kmeans9=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans9_clusters']=list(kmeans9['Cluster'].astype(str))
        kmeans10=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans10_clusters']=list(kmeans10['Cluster'].astype(str))
    except:
        print('UMAP and clusters_could not be recovered')
    adata.X=sp.sparse.csr_matrix(adata.X)
    adata.write(output_path+tag+'.h5ad')
    return adata


[docs]def format_xenium_adata_mid_2023(path,tag,output_path):
    """ Format xenium data (output from the machine) to adata format, considerin the format used by Xenium at Q2 2023  

    Args:
        path(str): path to the folder where the output of the Xenium machine is stored.

        tag(str): sample tag to be added to be added to all cells formated from the section. 

        output_path(str): path where to store the resulting adata object.

    results:
        adata: AnnData object with the formated cells.
    """

    if os.path.isdir(path+'/cell_feature_matrix')==False:
    # Path of the file
        extr=path+'/cell_feature_matrix.tar.gz'
        # Target directory
        extract_dir = path
        # Unzip the file 
        shutil.unpack_archive(extr, extract_dir)
        print('First decompressing done')
    
    if os.path.isfile(path+'/transcripts.csv')==False:
        with gzip.open(path+'/transcripts.csv.gz', 'rb') as f_in:
            with open(path+'/transcripts.csv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cell_feature_matrix/barcodes.tsv')==False:
        with gzip.open(path+'/cell_feature_matrix/barcodes.tsv.gz', 'rb') as f_in:
            with open(path+'/cell_feature_matrix/barcodes.tsv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cell_feature_matrix/features.tsv')==False:
        with gzip.open(path+'/cell_feature_matrix/features.tsv.gz', 'rb') as f_in:
            with open(path+'/cell_feature_matrix/features.tsv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cell_feature_matrix/matrix.mtx')==False:
        with gzip.open(path+'/cell_feature_matrix/matrix.mtx.gz', 'rb') as f_in:
            with open(path+'/cell_feature_matrix/matrix.mtx', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cells.csv')==False:
        with gzip.open(path+'/cells.csv.gz', 'rb') as f_in:
            with open(path+'/cells.csv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)
    a = mmread(path+'/cell_feature_matrix/matrix.mtx')
    ad=a.todense()
    cell_info=pd.read_csv(path+r"/cells.csv")
    features=pd.read_csv(path+'/cell_feature_matrix/features.tsv',sep='\t',header=None,index_col=0)
    barcodes=pd.read_csv(path+'/cell_feature_matrix/barcodes.tsv',header=None,index_col=0)
    adata=sc.AnnData(ad.transpose(),obs=cell_info,var=features)
    adata.var.index.name='index'
    adata.var.columns=['gene_id','reason_of_inclusion']
    f = open(path+'/gene_panel.json') 
    data = json.load(f)
    geness=[]
    idss=[]
    descriptorss=[]
    for r in range(len(data['payload']['targets'])):
        geness.append(data['payload']['targets'][r]['type']['data']['name'])
        try:
            idss.append(data['payload']['targets'][r]['type']['data']['id'])
        except:
            idss.append('newid_'+str(r)) 
        try:
            descriptorss.append(data['payload']['targets'][r]['type']['descriptor'])
        except:
            descriptorss.append('other')
    # Closing file
    f.close()

    dict_inpanel=dict(zip(geness,descriptorss))
    dict_ENSEMBL=dict(zip(geness,idss))
    adata.var['Ensembl ID']=adata.var['gene_id'].map(dict_ENSEMBL)
    adata.var['in_panel']=adata.var['gene_id'].map(dict_inpanel)
    transcripts=pd.read_csv(path+'/transcripts.csv',index_col=0)
    adata.uns['spots']=transcripts
    if os.path.isdir(path+'/analysis')==False:
    # Path of the file
        extr=path+'/analysis.tar.gz'
        # Target directory
        extract_dir = path
        # Unzip the file 
        shutil.unpack_archive(extr, extract_dir)
        print('Analysis files decompressed')
    try:
        UMAP=pd.read_csv(path+'/analysis/umap/gene_expression_2_components/projection.csv',index_col=0)
        adata.obsm['X_umap']=np.array(UMAP)
        TSNE=pd.read_csv(path+'/analysis/tsne/gene_expression_2_components/projection.csv',index_col=0)
        adata.obsm['X_tsne']=np.array(TSNE)
        PCA=pd.read_csv(path+'/analysis/PCA/gene_expression_10_components/projection.csv',index_col=0)
        adata.obsm['X_pca']=np.array(PCA)
        clusters=pd.read_csv(path+'/analysis/clustering/gene_expression_graphclust/clusters.csv',index_col=0)
        adata.obs['graph_clusters']=list(clusters['Cluster'].astype(str))
        kmeans2=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans2_clusters']=list(kmeans2['Cluster'].astype(str))
        kmeans3=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans3_clusters']=list(kmeans3['Cluster'].astype(str))
        kmeans4=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans4_clusters']=list(kmeans4['Cluster'].astype(str))
        kmeans5=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans5_clusters']=list(kmeans5['Cluster'].astype(str))
        kmeans6=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans6_clusters']=list(kmeans6['Cluster'].astype(str))
        kmeans7=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans7_clusters']=list(kmeans7['Cluster'].astype(str))
        kmeans8=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans8_clusters']=list(kmeans8['Cluster'].astype(str))
        kmeans9=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans9_clusters']=list(kmeans9['Cluster'].astype(str))
        kmeans10=pd.read_csv(path+'/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv',index_col=0)
        adata.obs['kmeans10_clusters']=list(kmeans10['Cluster'].astype(str))
    except:
        print('UMAP and clusters_could not be recovered')
    adata.X=sp.sparse.csr_matrix(adata.X)
    adata.uns['spots']=adata.uns['spots'].fillna(0)
    adata.uns['spots']['fov_name']=adata.uns['spots']['fov_name'].astype(str)
    adata.write(output_path+tag+'.h5ad')
    return adata


[docs]def format_background(path):
    """ Format OME-TIFF background mipped image to .tiff image

    Args:
        path(str): path to the folder where the output of the Xenium machine is stored.

    results:
        None
    """
    
    IM=tf.TiffFile(path+'/morphology_mip.ome.tif')
    position1_series = IM.series[0]
    position1_series.axes
    position1 = position1_series.asarray()
    tf.imwrite(path+'/background.tiff',position1)
    
    
[docs]def keep_nuclei(adata1,overlaps_nucleus=1):
    """ Redefine cells in AnnData to keep only nuclear reads   

    Args:
        adata1(AnnData): AnnData object with the cells of the experiment.

        overlaps_nucleus(int): whether to keep only nuclear reads only (1) or cytoplasmic reads (0) in the redefinition of cells.

    results:
        adata: AnnData object with the formated cells
    """

    subset1=adata1.uns['spots'].loc[adata1.uns['spots']['overlaps_nucleus']==overlaps_nucleus,:]
    ct1=pd.crosstab(subset1['cell_id'],subset1['feature_name'])
    adataobs=adata1.obs.loc[adata1.obs['cell_id'].isin(ct1.index),:]
    ct1=ct1.loc[:,adata1.var.index]
    adataobs.index=adataobs['cell_id']
    adataobs.index.name='ind'
    ct1=ct1.loc[ct1.index.isin(adataobs['cell_id']),:]
    adata1nuc=sc.AnnData(np.array(ct1),obs=adataobs,var=adata1.var)
    return adata1nuc
    
[docs]def cell_area(adata_sp: AnnData,pipeline_output=True):
    """Calculates the area of the region imaged using convex hull and divide total number of cells/area. XY position should be in um2  

    Args:
        adata_sp : AnnData, annotated ``AnnData`` object with counts from spatial data.

        pipeline_output : float, optional, boolean for whether to create the pipeline output. 

    results:
        density : float

        Cell density (cells/um)
    """   

    hull = ConvexHull(np.array(adata_sp.uns['spots'].loc[:,['x','y']]))
    area=hull.area#*10e6
    return area


[docs]def generate_random_color_variation(base_color, deviation=0.17):
    """ Generate variations of a reference color   

    Args:
        base_color (str):reference hex color.

        deviation(float): deviation from the base color that the resulting color should have.

    results:
        modified_hex_color(str):resulting hex color.
    """
    
    base_rgb = mcolors.hex2color(base_color)
    h, s, v = mcolors.rgb_to_hsv(base_rgb)

    # Make random adjustments to the hue, saturation, and value
    h += random.uniform(-deviation, deviation)
    s = max(0, min(1, s + random.uniform(-deviation, deviation)))
    v = max(0, min(1, v + random.uniform(-deviation, deviation)))

    # Ensure the values are within the valid HSV range
    h = h % 1.0

    modified_rgb = mcolors.hsv_to_rgb((h, s, v))
    modified_hex_color = mcolors.to_hex(modified_rgb)

    return modified_hex_color


[docs]def format_data_neighs(adata,sname,condit,neighs=10):
    """ Redefine the expression of cells in adata by counting the neighnoring cell types of each cell  

    Args:
        adata (AnnData): AnnData object with the cells of the experiment.

        sname(str): column in adata.obs where the cluster assigned to each cells are stored.

        neighs(int): number of neighbors to consider when computing neighboring cells.

    results:
        adata1 (AnnData): AnnData object with neighboring cell types included in a cell-by-celltype matrix.
    """

    try:
        adata.obsm['spatial']
    except:
        adata.obsm["spatial"]=np.array([adata.obs.X,adata.obs.Y]).transpose().astype('float64')
    adata_copy_int=adata
    sq.gr.spatial_neighbors(adata_copy_int,n_neighs=neighs)
    result=np.zeros([adata.shape[0],len(adata_copy_int.obs[sname].unique())])
    n=0
    tr=adata_copy_int.obsp['spatial_distances'].transpose()
    tr2=tr>0
    from tqdm import tqdm
    for g in tqdm(adata_copy_int.obs[sname].unique()):
        epv=adata_copy_int.obs[sname]==g*1
        opv=list(epv*1)
        result[:,n]=tr2.dot(opv)
        n=n+1
    expmat=pd.DataFrame(result,columns=adata_copy_int.obs[sname].unique())
    adata1=sc.AnnData(expmat,obs=adata.obs)
    #adata1.obs['sample']=condit
    adata1.obs['condition']=condit
    return adata1

[docs]def format_data_neighs_colapse(adata,sname,condit,neighs=10):
    """ Redefine the expression of cells in adata by collapsing the expression of its neighbors into each cell (a.k.a pseudobining)    

    Args:
        adata (AnnData): AnnData object with the cells of the experiment.

        sname(str): column in adata.obs where sample is stored.

        condit(str): column in adata.obs where the sample each cell belongs to is stored.

        neighs(int): number of neighbors to consider when collapsing the expression of neighboring cells.

    results:
        adata1 (AnnData): AnnData object with expression of cells collapsed from neighboring cells.
    """

    adata.obsm["spatial"]=np.array([adata.obs.X,adata.obs.Y]).transpose().astype('float64')
    adata_copy_int=adata
    sq.gr.spatial_neighbors(adata_copy_int,n_neighs=neighs)
    result=np.zeros([adata.shape[0],adata.shape[1]])
    n=0
    tr=adata_copy_int.obsp['spatial_distances'].transpose()
    tr2=tr>0
    exp=adata_copy_int.to_df()
    from tqdm import tqdm
    #tdd=tr2.todense()
    for i in tqdm(range(0,adata_copy_int.to_df().shape[0])):
        result[i,:]=np.sum(exp[tr2[i,:].todense().transpose()],axis=0)
    adata1=sc.AnnData(result,obs=adata.obs,var=adata.var)
    return adata1



[docs]def format_xenium_adata_final(path,tag,output_path,use_parquet=True,save=True):
    """ Format xenium data (output from the machine) to adata format using the official up-to-date Xenium format   

    Args:
        path(str): path to the folder where the output of the Xenium machine is stored, if requested.

        tag(str): sample tag to be added to be added to all cells formated from the section.

        output_path(str): path where to store the resulting adata object.

        use_parquet(boolean): whether to use parquet files as an input to generate the AnnData File. (it's way faster).

        save(boolean): whether to save the resulting object.

    results:
        adata: AnnData object with the formated cells

    """
    if os.path.isfile(path+'/cell_feature_matrix/barcodes.tsv')==False:
        with gzip.open(path+'/cell_feature_matrix/barcodes.tsv.gz', 'rb') as f_in:
            with open(path+'/cell_feature_matrix/barcodes.tsv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cell_feature_matrix/features.tsv')==False:
        with gzip.open(path+'/cell_feature_matrix/features.tsv.gz', 'rb') as f_in:
            with open(path+'/cell_feature_matrix/features.tsv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cell_feature_matrix/matrix.mtx')==False:
        with gzip.open(path+'/cell_feature_matrix/matrix.mtx.gz', 'rb') as f_in:
            with open(path+'/cell_feature_matrix/matrix.mtx', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

    if os.path.isfile(path+'/cells.csv')==False:
        with gzip.open(path+'/cells.csv.gz', 'rb') as f_in:
            with open(path+'/cells.csv', 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)
    a = mmread(path+'/cell_feature_matrix/matrix.mtx')
    ad=a.todense()
    cell_info=pd.read_csv(path+r"/cells.csv")
    features=pd.read_csv(path+'/cell_feature_matrix/features.tsv',sep='\t',header=None,index_col=0)
    barcodes=pd.read_csv(path+'/cell_feature_matrix/barcodes.tsv',header=None,index_col=0)
    adata=sc.AnnData(ad.transpose(),obs=cell_info,var=features)
    adata.var.index.name='index'
    adata.var.columns=['gene_id','reason_of_inclusion']
    f = open(path+'/gene_panel.json')
    data = json.load(f)
    geness=[]
    idss=[]
    descriptorss=[]
    for r in range(len(data['payload']['targets'])):
        geness.append(data['payload']['targets'][r]['type']['data']['name'])
        try:
            idss.append(data['payload']['targets'][r]['type']['data']['id'])
        except:
            idss.append('newid_'+str(r)) 
        try:
            descriptorss.append(data['payload']['targets'][r]['type']['descriptor'])
        except:
            descriptorss.append('other')
    f.close()

    dict_inpanel=dict(zip(geness,descriptorss))
    dict_ENSEMBL=dict(zip(geness,idss))
    adata.var['Ensembl ID']=adata.var['gene_id'].map(dict_ENSEMBL)
    adata.var['in_panel']=adata.var['gene_id'].map(dict_inpanel)
    if use_parquet==True:
        transcripts=pd.read_parquet(path+'/transcripts.parquet')
    else:
        if os.path.isfile(path+'/transcripts.csv')==False:
            with gzip.open(path+'/transcripts.csv.gz', 'rb') as f_in:
                with open(path+'/transcripts.csv', 'wb') as f_out:
                    shutil.copyfileobj(f_in, f_out)
        transcripts=pd.read_csv(path+'/transcripts.csv')
    adata.uns['spots']=transcripts
    
    UMAP=pd.read_csv(path+'/analysis/umap/gene_expression_2_components/projection.csv',index_col=0)
    id2UMAP1=dict(zip(UMAP.index,UMAP.iloc[:,0]))
    id2UMAP2=dict(zip(UMAP.index,UMAP.iloc[:,1]))
    adata.obsm['X_umap_original']=np.array([adata.obs['cell_id'].map(id2UMAP1),adata.obs['cell_id'].map(id2UMAP2)]).transpose()
    PCA=pd.read_csv(path+'/analysis/pca/gene_expression_10_components/projection.csv',index_col=0)
    id2PCA1=dict(zip(PCA.index,PCA.iloc[:,0]))
    id2PCA2=dict(zip(PCA.index,PCA.iloc[:,1]))
    adata.obsm['X_pca_10_comp']=np.array([adata.obs['cell_id'].map(id2PCA1),adata.obs['cell_id'].map(id2PCA2)]).transpose()
    dici={'/analysis/clustering/gene_expression_graphclust/clusters.csv':'graph_clusters',
           '/analysis/clustering/gene_expression_kmeans_2_clusters/clusters.csv':'kmeans2',
           '/analysis/clustering/gene_expression_kmeans_3_clusters/clusters.csv':'kmeans3',
           '/analysis/clustering/gene_expression_kmeans_4_clusters/clusters.csv':'kmeans4',
           '/analysis/clustering/gene_expression_kmeans_5_clusters/clusters.csv':'kmeans5',
           '/analysis/clustering/gene_expression_kmeans_6_clusters/clusters.csv':'kmeans6',
           '/analysis/clustering/gene_expression_kmeans_7_clusters/clusters.csv':'kmeans7',
           '/analysis/clustering/gene_expression_kmeans_8_clusters/clusters.csv':'kmeans8',
           '/analysis/clustering/gene_expression_kmeans_9_clusters/clusters.csv':'kmeans9',
          '/analysis/clustering/gene_expression_kmeans_10_clusters/clusters.csv':'kmeans10'
    }
    for subpath in dici.keys():
        clust=pd.read_csv(path+subpath,index_col=0)
        clustdict=dict(zip(clust.index,clust.iloc[:,0]))
        adata.obs[dici[subpath]]=adata.obs['cell_id'].map(clustdict).astype(str)
    adata.X=sp.sparse.csr_matrix(adata.X)
    adata.uns['spots']=adata.uns['spots'].fillna(0)
    adata.uns['spots']['fov_name']=adata.uns['spots']['fov_name'].astype(str)
    adata.obsm['spatial']=np.array([adata.obs['x_centroid'],adata.obs['y_centroid']]).transpose()
    adata.obs['sample']=tag
    if save==True:
        adata.write(output_path+tag+'_original.h5ad')
    return adata

[docs]def keep_nuclei_and_quality(adata1,tag:str,max_nucleus_distance=1,min_quality=20,save=True,output_path=''):
    """ Redefine cell expression based on nuclei expression an quality of detected reads  

    Args:
        adata1 (AnnData): AnnData object with the cells of the experiment before filtereing reads based on quality or nuclear/non-nuclear.

        tag (str): sample tag to added in the name of the saved filed, if needed.

        save(boolean): whether to save the resulting files.

        output_path(str): if needed, where to save the resulting files.

        max_nucleus_distance(float): Maximum distance from the nuclei for reads to be kept in redefined cells.

        min_quality(float): Define minimum quality (qv) of reads to keep in the analysis. 

    results:
        adata1nuc(AnnData): AnnData object with the cells redefined based to input parameters.
    """

    if max_nucleus_distance==0:
        subset1=adata1.uns['spots'].loc[adata1.uns['spots']['overlaps_nucleus']==overlaps_nucleus,:]
    if max_nucleus_distance>0:
        subset1=adata1.uns['spots'].loc[adata1.uns['spots']['nucleus_distance']<max_nucleus_distance,:]
    subset1=subset1[subset1['qv']>min_quality]
    ct1=pd.crosstab(subset1['cell_id'],subset1['feature_name'])
    adataobs=adata1.obs.loc[adata1.obs['cell_id'].isin(ct1.index),:]
    av=adata1.var[adata1.var['gene_id'].isin(ct1.columns)]#.isin(adata1.var.index)
    ct1=ct1.loc[:,av['gene_id']]
    adataobs.index=adataobs['cell_id']
    adataobs.index.name='ind'
    ct1=ct1.loc[ct1.index.isin(adataobs['cell_id']),:]
    adata1nuc=sc.AnnData(np.array(ct1),obs=adataobs,var=av)
    if save==True:
        adata1nuc.write(output_path+tag+'_filtered.h5ad')
    adata1nuc.obsm['spatial']=np.array([adata1nuc.obs['x_centroid'],adata1nuc.obs['y_centroid']]).transpose()
    return adata1nuc

[docs]def format_to_adata(files:list,output_path:str,use_parquet=True,save=False,max_nucleus_distance=0,min_quality=10):
    """ Format xenium datasets (outputs from the machine, up to date 2024) to adata files and filter reads based on quality parameters  

    Args:
        files(list): list including the paths where  the Xenium outputs are saved for each sample (output from the machine).

        output_path(str): path where to store the resulting adata object.

        use_parquet(boolean): whether to use parquet files as an input to generate the AnnData File. (it's way faster).

        save(boolean): whether to save the resulting object.

        max_nucleus_distance: Maximum distance from the nuclei for reads to be kept in redefined cells.

        min_quality(float): Define minimum quality (qv) of reads to keep in the analysis. 

    results:
        adata: AnnData object with the formated cells with only reads that passed the filters established.
    """
    
    if not os.path.exists(output_path):
        os.mkdir(output_path)
    alladata=[]
    for f in files:
        tag=f.split('/')[-1]
        print(f'Formatting {tag}')
        adata=format_xenium_adata_final(f,tag,output_path,use_parquet=use_parquet,save=save)
        print('Filter reads')
        adata_f1=keep_nuclei_and_quality(adata,tag=tag,max_nucleus_distance=max_nucleus_distance,min_quality=min_quality,save=save,output_path=output_path)
        #xf.format_background(f)
        alladata.append(adata_f1)
    adata=sc.concat(alladata,join='outer')
    adata.var=alladata[0].var
    adata.obs['total_counts']=np.sum(adata.X,axis=1)
    adata.obs['expressed_genes']=np.sum(adata.X>0,axis=1)
    adata.obs['unique_cell_id']=adata.obs['cell_id'].astype(str)+'_'+adata.obs['sample'].astype(str)
    adata.var['ENSMBL_ID']=adata.var.index
    adata.var.index=adata.var['gene_id']
    if save==True:
        adata.write(output_path+'combined_filtered.h5ad')
    return adata


[docs]def prep_xenium_data_for_baysor(XENIUM_DIR:str, OUT_DIR:str,CROP=True, COORDS=[15000, 16000, 15000, 16000]):
    """ Format xenium datasets for its use for baysor segmentation   

    Args:
        XENIUM_DIR(list): path where  the Xenium output is saved for each sample (output from the machine).

        OUT_DIR(str): path where to store the resulting adata object.

        CROP(boolean): whether to use a small Region of interest for segmentation.

        COORDS(list): if CROP is used, coordinates of the crop in the form of [YMIN,YMAX,XMIN,XMAX].

    results:
        None.
    """
    
    OUT_DIR=Path(str(OUT_DIR)+'/'+str(XENIUM_DIR.split('/')[-1:][0])+'_baysor')
    XENIUM_DIR=Path(XENIUM_DIR)
    # Get shape of full image
    if not CROP:
        YMAX, XMAX = get_image_shape(XENIUM_DIR / "morphology.ome.tif") 
        YMIN, XMIN = 0, 0
    # Or define a crop
    else:
        YMIN=COORDS[0]
        YMAX=COORDS[1]
        XMIN=COORDS[2]
        XMAX=COORDS[3]


    #-------------------------------------------------------------

    # Create output directory
    OUT_DIR.mkdir(exist_ok=True)
    print("CHECKPOINT 1: Output directory created")

    # Load spots
    spots = pd.read_parquet(XENIUM_DIR / "transcripts.parquet")
    print("CHECKPOINT 2: Spots loaded")

    # Convert physical units of spots to pixel units
    phys_sizes = extract_physical_sizes(XENIUM_DIR / "morphology.ome.tif")
    phys_sizes = phys_sizes[list(phys_sizes.keys())[0]]
    phys_sizes = {k:float(v) for k,v in phys_sizes.items()}
    assert phys_sizes["PhysicalSizeX"] == phys_sizes["PhysicalSizeY"]
    resolution = phys_sizes["PhysicalSizeX"]
    spots["x_location"] /= resolution
    spots["y_location"] /= resolution
    # Note: we scale z µm the same way as x and y because the physical length for z pixels is larger than for xy pixels
    # and Baysor assumes euclidean distances in space.
    if ("z_location" in spots): 
        spots["z_location"] /= resolution
    print("CHECKPOINT 3: Spots converted to pixel units")  
    if CROP:
        # Subset spots to crop
        spots = spots.loc[
            (spots["y_location"] >= YMIN) & (spots["y_location"] < YMAX) & 
            (spots["x_location"] >= XMIN) & (spots["x_location"] < XMAX)
        ]
        
        # Offset positions if YMIN, XMIN are not 0
        spots["x_location"] -= XMIN
        spots["y_location"] -= YMIN
    print("CHECKPOINT 4: Spots cropped")

    # Load polygons
    df_nuc = pd.read_parquet(XENIUM_DIR / "nucleus_boundaries.parquet")
    print("CHECKPOINT 5: Polygons loaded")

    # Convert physical units of polygons to pixel units
    df_nuc["vertex_x"] /= resolution
    df_nuc["vertex_y"] /= resolution

    if CROP:
        # Subset polygons to crop, NOTE: Polygons at border will be cut off
        df_nuc = df_nuc.loc[
            (df_nuc["vertex_y"] >= YMIN) & (df_nuc["vertex_y"] < YMAX) & 
            (df_nuc["vertex_x"] >= XMIN) & (df_nuc["vertex_x"] < XMAX)
        ]
        # Offset positions if YMIN, XMIN are not 0
        df_nuc["vertex_x"] -= XMIN
        df_nuc["vertex_y"] -= YMIN
    print("CHECKPOINT 6: Polygons cropped")

    # Create label image
    
    series = pd.Series(df_nuc['cell_id'])
    unique_numbers, _ = pd.factorize(series, sort=True)
    df_nuc['label_id']=unique_numbers+1
    
    label_image = convert_polygons_to_label_image_xenium(df_nuc, (YMAX-YMIN, XMAX-XMIN),label_col='label_id')
    print("CHECKPOINT 7: Label image created")

    # Save spots, polygons and label image
    spots.to_csv(OUT_DIR / "spots.csv", index=False)
    print("CHECKPOINT 8: Spots saved")
    df_nuc.to_csv(OUT_DIR / "polygons.csv", index=False)
    print("CHECKPOINT 9: Polygons saved")
    tifffile.imwrite(OUT_DIR / "label_image.tif", label_image)
    print("CHECKPOINT 10: Label image saved")

[docs]def batch_prep_xenium_data_for_baysor(files,outpath,CROP=True, COORDS=[1000, 5000, 1000, 5000]):
    """ Running the function prep_xenium_data_for_baysor for multiple samples   

    Args:
        files(list): list including the paths where  the Xenium outputs are saved for each sample (output from the machine).

        outpath(str): path where to store the resulting adata object.

        CROP(boolean): whether to use a small Region of interest for segmentation.

        COORDS(list): if CROP is used, coordinates of the crop in the form of [YMIN,YMAX,XMIN,XMAX].
    results:
        None.
    """

    for f in files:
        prep_xenium_data_for_baysor(f, output_path,CROP=False)
        
[docs]def format_baysor_output_to_adata(path:str,output_path:str):
    """Format baysor's output to anndata  
    
    Args:
        path (AnnData): path to the folder where baysor's output is stored
        output_path(str): path where to store the generated adata

    results:
        adata (AnnData): AnnData object with the cells of the experiment
    """

    read_info=pd.read_csv(path+'/segmentation.csv')
    cell_stats=pd.read_csv(path+'/segmentation_cell_stats.csv')
    read_info['cell_id']=read_info['cell']
    expression=pd.crosstab(read_info['cell'],read_info['gene'])
    cell_stats=cell_stats.loc[cell_stats['cell'].isin(expression.index),:]
    expression=expression.loc[expression.index.isin(cell_stats['cell']),:]
    expression=expression.loc[cell_stats['cell'],:]
    adata=sc.AnnData(expression)
    adata.obs=cell_stats
    adata.uns['spots']=read_info
    adata.obsm['spatial']=np.array(adata.obs.loc[:,['x','y']])
    adata.obs['sample']=str(path.split('/')[-1:][0])
    adata.uns['spots']['cell_id']=adata.uns['spots']['cell_id'].astype(str)
    adata.uns['spots']['cell']=adata.uns['spots']['cell'].astype(str)
    adata.write(output_path+str(path.split('/')[-1:][0])+'.h5ad')
    return adata
```

---

## xb.plotting — Xenium_Benchmarking 1.0.0. documentation

**URL:** http://127.0.0.1:9185/en/latest/_modules/xb/plotting.html

**Contents:**
- Source code for xb.plotting

© Copyright 2024, nima rafati. Revision e06c4132.

**Examples:**

Example 1 (python):
```python
import numpy as np
import anndata as ad
from anndata import AnnData
import pandas as pd
import scanpy as sc
import seaborn as sns
import matplotlib.pyplot as plt
import random

[docs]def map_of_clusters(adata,key='leiden',clusters='all',size=8,background='white',figuresize=(10,7),save=None,format='pdf'):
    
    """ Make spatial plots based on a given adata object.

    Args:
        key (str): the terms in adata.obs that you want to plot.

        clusters (str or list):'all' for plotting all clusters in a single plot, 'individual': for plots of individual genes, or ['3','5'] (your groups between square brackets to plot only some clusters.

        size: to change the size of your spots.

        background (str): color of the background.

        figuresize (tupple): to specify the size of your figure.

        save (boolean or str): whether want to save your figure. If so, please add the PATH of the folder where you want to save it.

        format (str): specify the format in which you want to save your figure (i.e. '.pdf', '.png').

    results:
        None.
    """ 
   
    try:
        adata.obs[key]=adata.obs[key].astype(int)
        colors=dict(zip(np.unique(adata.obs[key]),adata.uns[key+'_colors']))
    except:
        colors=dict(zip(np.unique(adata.obs[key]),adata.uns[key+'_colors']))
    #cl.apply(lambda x: colors[x])
    plt.rcParams['figure.facecolor'] = background
    if clusters=='all':
        cl=adata.obs[key]
        plt.figure(figsize=figuresize)
        figa=plt.scatter(x=adata.obs.X,y=adata.obs.Y,c=cl.apply(lambda x: colors[x]),s=size,linewidths=0, edgecolors=None)
        plt.axis('off')
        if not save==None:
            plt.savefig(save +'/map_all_clusters_'+str(size)+'_'+background+'_'+key+'.'+format)
    elif clusters=='individual':
        cl=adata.obs[key]
        for each in adata.obs[key].unique():
            adatasub=adata[adata.obs[key]==each]
            plt.figure(figsize=figuresize)
            plt.scatter(x=adata.obs.X,y=adata.obs.Y,c='grey',s=size/5,linewidths=0, edgecolors=None)
            cl=adatasub.obs[key]
            plt.scatter(x=adatasub.obs.X,y=adatasub.obs.Y,c=cl.apply(lambda x: colors[x]),s=size,linewidths=0, edgecolors=None)
            plt.axis('off')
            plt.title('Group: '+ str(each))
            if not save==None:
                plt.savefig(save +'/map_inidivdual_cluster_'+str(each)+'_'+str(size)+background+'_'+key+'.'+format)
    else:
        adatasub=adata[adata.obs[key].isin(clusters)]
        plt.figure(figsize=figuresize)
        plt.scatter(x=adata.obs.X,y=adata.obs.Y,c='grey',s=size/5,linewidths=0, edgecolors=None)
        cl=adatasub.obs[key]
        plt.scatter(x=adatasub.obs.X,y=adatasub.obs.Y,c=cl.apply(lambda x: colors[x]),s=size,linewidths=0, edgecolors=None)
        plt.axis('off')
        plt.legend()
        if not save==None:
                s=''
                for element in clusters:
                    s=s+str(element)
                print(s)
                plt.savefig(save +'/map_group_of_clusters_'+str(s)+'_'+str(size)+background+'_'+key+'.'+format)
    #        plt.title('Group: '+ paste(clusters))

[docs]def generate_hex_colors(num_colors=70):
    """ Generate a list of hex colors.

    Args:
        num_colors(int): number of colors to generate.

    results:
        hex_colors (list):list of randomly generated colors.
    """   
    
    hex_colors = []
    for _ in range(num_colors):
        # Generate a random hex color
        color = "#{:06x}".format(random.randint(0, 0xFFFFFF))
        hex_colors.append(color)
    return hex_colors



[docs]def plot_cell_counts(adata,plot_path:str,save=True,clustering_params={}):
    """Plot the histogram of the counts detected per cell 

    Args:
        adata (AnnData): AnnData object with the information of cells profiled.

        plot_path (str): path where to save the generated plot, if needed.

        save (boolean): whether to save or not the output path.

        clustering_params (dict): list of parameters used for preprocessing and clustering the experiment. 

    results:
        None.
    """

    fig,ax=plt.subplots(ncols=2,figsize=(12,3),dpi=100)
    vivi=ax[0].hist(adata.obs['total_counts'],bins=200,color='#f9debd')
    ax[0].set_xlabel('Counts/cell')
    ax[0].set_ylabel('Total cells')
    ax[0].axvline(x = clustering_params['min_counts_x_cell'], color = '#786e8a', label = 'axvline - full height')
    vivi=ax[1].hist(adata.obs['expressed_genes'],bins=70,color='#f9debd')
    ax[1].set_xlabel('Genes/cell')
    ax[1].set_ylabel('Total cells')
    ax[1].axvline(x=clustering_params['min_genes_x_cell'], color = '#786e8a', label = 'axvline - full height')
    if save==True:
        plt.savefig(plot_path+'cell_counts_histogram.png',dpi=200)
        
        
[docs]def plot_domains(adata,groupby='nbd_domain'):
    """ Generate the spatial plots of the domains previously identified

    Args:
        adata (AnnData): AnnData object with the information of cells profiled.

        groupby (str): Name of the column in adata.obs where the domain information is stored.

    results:
        None
    """

    for s in adata.obs['sample'].unique():
        adatasub=adata[adata.obs['sample']==s]
        sc.pl.spatial(adatasub,color=groupby,spot_size=40)
```

---

## xb.neighborhood — Xenium_Benchmarking 1.0.0. documentation

**URL:** http://127.0.0.1:9185/en/latest/_modules/xb/neighborhood.html

**Contents:**
- Source code for xb.neighborhood

© Copyright 2024, nima rafati. Revision e06c4132.

**Examples:**

Example 1 (python):
```python
import numpy as np
import pandas as pd
import scanpy as sc
import seaborn as sns
import matplotlib.pyplot as plt
import gzip
import shutil
import os.path
from scipy.io import mmread
import tifffile as tf
from scipy.spatial import ConvexHull, convex_hull_plot_2d
from anndata import AnnData
import json
import squidpy as sq


[docs]def nhood_squidpy(adata,sample_key='sample',radius=50,cluster_key='leiden',save=True,plot_path='./',cmap='inferno',vmax=None,vmin=None):
    """ Compute neighborhood enrichment based on Squidpy's function

    Args:
        adata (AnnData): AnnData object with the cells of the experiment. 

        sample_key (str): name of the column where the sample each cell belongs to is specify. It should be a column present in adata.obs.
        
        radius (int): radius to consider when compuing the spatial neighbors, specified in the scale that adata.obsm['spatial'] is in (typically um).

        cluster_key (str): name of the column where the cell type of each cell is specified. The neighborhood enrichment will be computed based on this groups.

        save (Boolean): specify whether the resulting plot should be saved in the paths specified in 'plot_path' or not.

        cmap (str): name of the colormap used to plot the neighborhood enrichment plot.

        vmax (int): maximum value to show in the neighborhood enrcihment plot.

        vmin (int): minimum value to show in the neighborhood enrichment plot.

    results:
        adata1: AnnData object with the neighborhood enrichment scores computed.
    """
    
    anndata_list=[]
    plt.style.use('default')
    for sample in adata.obs[sample_key].unique():
        adata_copy_int = adata[adata.obs[sample_key]==sample]
        sq.gr.spatial_neighbors(adata_copy_int,radius=radius,coord_type ='generic')
        anndata_list.append(adata_copy_int) 
    adata1=sc.concat(anndata_list,join='outer',pairwise=True) 
    sq.gr.nhood_enrichment(adata1, cluster_key=cluster_key)
    sq.pl.nhood_enrichment(adata1, cluster_key=cluster_key, method="single", cmap=cmap, vmin=vmin, vmax=vmax,show=False)
    if save==True:
        plt.savefig(plot_path+'neighborhood_enrichment_'+str(cluster_key)+'_'+str(radius)+'.pdf')
    return adata1
```

---

## xb.Spage_main — Xenium_Benchmarking 1.0.0. documentation

**URL:** http://127.0.0.1:9185/en/latest/_modules/xb/Spage_main.html

**Contents:**
- Source code for xb.Spage_main

© Copyright 2024, nima rafati. Revision e06c4132.

**Examples:**

Example 1 (python):
```python
""" SpaGE [1]
@author: Tamim Abdelaal
This function integrates two single-cell datasets, spatial and scRNA-seq, and 
enhance the spatial data by predicting the expression of the spatially 
unmeasured genes from the scRNA-seq data.
The integration is performed using the domain adaption method PRECISE [2]
	
References
----------
    [1] Abdelaal T., Mourragui S., Mahfouz A., Reiders M.J.T. (2020)
    SpaGE: Spatial Gene Enhancement using scRNA-seq
    [2] Mourragui S., Loog M., Reinders M.J.T., Wessels L.F.A. (2019)
    PRECISE: A domain adaptation approach to transfer predictors of drug response
    from pre-clinical models to tumors
"""

import numpy as np
import pandas as pd
import scipy.stats as st
from sklearn.neighbors import NearestNeighbors
import matplotlib.pyplot as plt

[docs]def SpaGE(Spatial_data,RNA_data,n_pv,genes_to_predict=None):
    """
        @author: Tamim Abdelaal
        This function integrates two single-cell datasets, spatial and scRNA-seq, 
        and enhance the spatial data by predicting the expression of the spatially 
        unmeasured genes from the scRNA-seq data.
        
        Args:  
            Spatial_data : Dataframe
                Normalized Spatial data matrix (cells X genes).

            RNA_data : Dataframe
                Normalized scRNA-seq data matrix (cells X genes).

            n_pv : int
                Number of principal vectors to find from the independently computed
                principal components, and used to align both datasets. This should
                be <= number of shared genes between the two datasets.

            genes_to_predict : str array 
                list of gene names missing from the spatial data, to be predicted 
                from the scRNA-seq data. Default is the set of different genes 
                (columns) between scRNA-seq and spatial data.
            
        results:  
            Imp_Genes: Dataframe
                Matrix containing the predicted gene expressions for the spatial 
                cells. Rows are equal to the number of spatial data rows (cells), 
                and columns are equal to genes_to_predict,  .
    """
    
    if genes_to_predict is SpaGE.__defaults__[0]:
        genes_to_predict = np.setdiff1d(RNA_data.columns,Spatial_data.columns)
        
    RNA_data_scaled = pd.DataFrame(data=st.zscore(RNA_data,axis=0),
                                   index = RNA_data.index,columns=RNA_data.columns)
    Spatial_data_scaled = pd.DataFrame(data=st.zscore(Spatial_data,axis=0),
                                   index = Spatial_data.index,columns=Spatial_data.columns)
    Common_data = RNA_data_scaled[np.intersect1d(Spatial_data_scaled.columns,RNA_data_scaled.columns)]

    Y_train = RNA_data[genes_to_predict]
    
    Imp_Genes = pd.DataFrame(np.zeros((Spatial_data.shape[0],len(genes_to_predict))),
                                 columns=genes_to_predict)
    
    pv_Spatial_RNA = PVComputation(
            n_factors = n_pv,
            n_pv = n_pv,
            dim_reduction = 'pca',
            dim_reduction_target = 'pca'
    )
    
    pv_Spatial_RNA.fit(Common_data,Spatial_data_scaled[Common_data.columns])
    
    S = pv_Spatial_RNA.source_components_.T
        
    Effective_n_pv = sum(np.diag(pv_Spatial_RNA.cosine_similarity_matrix_) > 0.3)
    S = S[:,0:Effective_n_pv]
    
    Common_data_projected = Common_data.dot(S)
    Spatial_data_projected = Spatial_data_scaled[Common_data.columns].dot(S)
        
    nbrs = NearestNeighbors(n_neighbors=50, algorithm='auto',
                            metric = 'cosine').fit(Common_data_projected)
    distances, indices = nbrs.kneighbors(Spatial_data_projected)
    
    for j in range(0,Spatial_data.shape[0]):
    
        weights = 1-(distances[j,:][distances[j,:]<1])/(np.sum(distances[j,:][distances[j,:]<1]))
        weights = weights/(len(weights)-1)
        Imp_Genes.iloc[j,:] = np.dot(weights,Y_train.iloc[indices[j,:][distances[j,:] < 1]])
        
    return Imp_Genes

""" Dimensionality Reduction
@author: Soufiane Mourragui
This module extracts the domain-specific factors from the high-dimensional omics
dataset. Several methods are here implemented and they can be directly
called from string name in main method method. All the methods
use scikit-learn implementation.
Notes
-------
	-
	
References
----------
	[1] Pedregosa, Fabian, et al. (2011) Scikit-learn: Machine learning in Python.
	Journal of Machine Learning Research
"""

import numpy as np
from sklearn.decomposition import PCA, FastICA, FactorAnalysis, NMF, SparsePCA
from sklearn.cross_decomposition import PLSRegression


[docs]def process_dim_reduction(method='pca', n_dim=10):
    """ Default linear dimensionality reduction method. For each method, return a
    BaseEstimator instance corresponding to the method given as input.

    Args:
        method: str, default to 'pca'
            Method used for dimensionality reduction.
            Implemented: 'pca', 'ica', 'fa' (Factor Analysis), 
            'nmf' (Non-negative matrix factorisation), 'sparsepca' (Sparse PCA).
        
        n_dim: int, default to 10
            Number of domain-specific factors to compute.

    results:
        Classifier, i.e. BaseEstimator instance
    """

    if method.lower() == 'pca':
        clf = PCA(n_components=n_dim)

    elif method.lower() == 'ica':
        print('ICA')
        clf = FastICA(n_components=n_dim)

    elif method.lower() == 'fa':
        clf = FactorAnalysis(n_components=n_dim)

    elif method.lower() == 'nmf':
        clf = NMF(n_components=n_dim)

    elif method.lower() == 'sparsepca':
        clf = SparsePCA(n_components=n_dim, alpha=10., tol=1e-4, verbose=10, n_jobs=1)

    elif method.lower() == 'pls':
        clf = PLS(n_components=n_dim)
		
    else:
        raise NameError('%s is not an implemented method'%(method))

    return clf


[docs]class PLS():
    """
    Implement PLS to make it compliant with the other dimensionality
    reduction methodology.
    (Simple class rewritting).
    """
    def __init__(self, n_components=10):
        self.clf = PLSRegression(n_components)

[docs]    def get_components_(self):
        return self.clf.x_weights_.transpose()

[docs]    def set_components_(self, x):
        pass

    components_ = property(get_components_, set_components_)

[docs]    def fit(self, X, y):
        self.clf.fit(X,y)
        return self

[docs]    def transform(self, X):
        return self.clf.transform(X)

[docs]    def predict(self, X):
        return self.clf.predict(X)
    
    
    
""" Principal Vectors
@author: Soufiane Mourragui
This module computes the principal vectors from two datasets, i.e.:
- perform linear dimensionality reduction independently for both dataset, resulting
in set of domain-specific factors.
- find the common factors using principal vectors [1]
This result in set of pairs of vectors. Each pair has one vector from the source and one
from the target. For each pair, a similarity score (cosine similarity) can be computed
between the principal vectors and the pairs are naturally ordered by decreasing order
of this similarity measure.
Example
-------
    Examples are given in the vignettes.
Notes
-------
	Examples are given in the vignette
	
References
----------
	[1] Golub, G.H. and Van Loan, C.F., 2012. "Matrix computations" (Vol. 3). JHU Press.
	[2] Mourragui, S., Loog, M., Reinders, M.J.T., Wessels, L.F.A. (2019)
    PRECISE: A domain adaptation approach to transfer predictors of drug response
    from pre-clinical models to tumors
"""

import numpy as np
import pandas as pd
import scipy
from pathlib import Path
from sklearn.preprocessing import normalize


[docs]class PVComputation:
    """
    Attributes:
        n_factors: int
            Number of domain-specific factors to compute.

        n_pv: int
            Number of principal vectors.

        dim_reduction_method_source: str
            Dimensionality reduction method used for source data.

        dim_reduction_target: str
            Dimensionality reduction method used for source data.

        source_components_ : numpy.ndarray, shape (n_pv, n_features)
            Loadings of the source principal vectors ranked by similarity to the
            target. Components are in the row.

        source_explained_variance_ratio_: numpy.ndarray, shape (n_pv)
            Explained variance of the source on each source principal vector.

        target_components_ : numpy.ndarray, shape (n_pv, n_features)
            Loadings of the target principal vectors ranked by similarity to the
            source. Components are in the row.

        target_explained_variance_ratio_: numpy.ndarray, shape (n_pv)
            Explained variance of the target on each target principal vector.

        cosine_similarity_matrix_: numpy.ndarray, shape (n_pv, n_pv)
            Scalar product between the source and the target principal vectors. Source
            principal vectors are in the rows while target's are in the columns. If
            the domain adaptation is sensible, a diagonal matrix should be obtained.
    """

    def __init__(self, n_factors,n_pv,
                dim_reduction='pca',
                dim_reduction_target=None,
                project_on=0):
        """
        Args:
            n_factors : int
                Number of domain-specific factors to extract from the data (e.g. using PCA, ICA).

            n_pv : int
                Number of principal vectors to find from the independently computed factors.

            dim_reduction : str, default to 'pca' 
                Dimensionality reduction method for the source data,
                i.e. 'pca', 'ica', 'nmf', 'fa', 'sparsepca', pls'.

            dim_reduction_target : str, default to None 
                Dimensionality reduction method for the target data,
                i.e. 'pca', 'ica', 'nmf', 'fa', 'sparsepca', pls'. If None, set to dim_reduction.

            project_on: int or bool, default to 0
                Where data should be projected on. 0 means source PVs, -1 means target PVs and 1 means
                both PVs.
        """

        self.n_factors = n_factors
        self.n_pv = n_pv
        self.dim_reduction_method_source = dim_reduction
        self.dim_reduction_method_target = dim_reduction_target or dim_reduction
        self.dim_reduction_source = self._process_dim_reduction(self.dim_reduction_method_source)
        self.dim_reduction_target = self._process_dim_reduction(self.dim_reduction_method_target)

        self.source_components_ = None
        self.source_explained_variance_ratio_ = None
        self.target_components_ = None
        self.target_explained_variance_ratio_ = None
        self.cosine_similarity_matrix_ = None

    def _process_dim_reduction(self, dim_reduction):
        if type(dim_reduction) == str:
            return process_dim_reduction(method=dim_reduction, n_dim=self.n_factors)
        else:
            return dim_reduction

[docs]    def fit(self, X_source, X_target, y_source=None):
        """ Compute the common factors between two set of data.
        IMPORTANT: Same genes have to be given for source and target, and in same order

        Args:
            X_source : np.ndarray, shape (n_components, n_genes)
                Source dataset.

            X_target : np.ndarray, shape (n_components, n_genes)
                Target dataset.

            y_source : np.ndarray, shape (n_components, 1) (optional, default to None)
                Eventual output, in case one wants to give ouput (for instance PLS).

        results:
            self: returns an instance of self.
        """

        # Compute factors independently for source and target. Orthogonalize the basis
        Ps = self.dim_reduction_source.fit(X_source, y_source).components_
        Ps = scipy.linalg.orth(Ps.transpose()).transpose()

        Pt = self.dim_reduction_target.fit(X_target, y_source).components_
        Pt = scipy.linalg.orth(Pt.transpose()).transpose()

        # Compute the principal factors
        self.compute_principal_vectors(Ps, Pt)

        # Compute variance explained
        self.source_explained_variance_ratio_ = np.var(self.source_components_.dot(X_source.transpose()), axis=1)/\
                                                np.sum(np.var(X_source), axis=0)
        self.target_explained_variance_ratio_ = np.var(self.target_components_.dot(X_target.transpose()), axis=1)/\
                                                np.sum(np.var(X_target), axis=0)

        return self

[docs]    def compute_principal_vectors(self, source_factors, target_factors):
        """Compute the principal vectors between the already computed set of domain-specific
        factors, using approach presented in [1,2].
        IMPORTANT: Same genes have to be given for source and target, and in same order

        Args:
            source_factors: np.ndarray, shape (n_components, n_genes)
                Source domain-specific factors.

            target_factors: np.ndarray, shape (n_components, n_genes)
                Target domain-specific factors.

        results:
            self: returns an instance of self.
        """

        # Find principal vectors using SVD
        u,sigma,v = np.linalg.svd(source_factors.dot(target_factors.transpose()))
        self.source_components_ = u.transpose().dot(source_factors)[:self.n_pv]
        self.target_components_ = v.dot(target_factors)[:self.n_pv]
        # Normalize to make sure that vectors are unitary
        self.source_components_ = normalize(self.source_components_, axis = 1)
        self.target_components_ = normalize(self.target_components_, axis = 1)

        # Compute cosine similarity matrix
        self.initial_cosine_similarity_matrix_ = source_factors.dot(target_factors.transpose())
        self.cosine_similarity_matrix_ = self.source_components_.dot(self.target_components_.transpose())

        # Compute angles
        self.angles_ = np.arccos(np.diag(self.cosine_similarity_matrix_))

        return self


[docs]    def transform(self, X, project_on=None):
        """ Projects data onto principal vectors.
        
        Args:
            X : numpy.ndarray, shape (n_samples, n_genes)
                Data to project.

            project_on: int or bool, default to None
                Where data should be projected on. 0 means source PVs, -1 means target PVs and 1 means
                both PVs. If None, set to class instance value.

        results:
            Projected data as a numpy.ndarray of shape (n_samples, n_factors).
        """

        project_on = project_on or self.project_on

        # Project on source
        if project_on == 0:
            return X.dot(self.source_components_.transpose())

        # Project on target
        elif project_on == -1:
            return X.dot(self.target_components_.transpose())

        # Project on both
        elif project_on == 1:
            return X.dot(np.concatenate([self.source_components_.transpose(), self.target_components_.transpose()]))

        else:
            raise ValueError('project_on should be 0 (source), -1 (target) or 1 (both). %s not correct value'%(project_on))



[docs]def leave_one_out_validation(adata,sc_adata,genes:list):
    '''Function to validate the imputation of genes using SpaGe'''
    RNA_data=sc_adata.to_df()
    RNA_meta=sc_adata.obs
    spatial_data=adata.to_df()
    spatial_meta=adata.obs
    
    Correlations = pd.Series(index = genes)
    plt.style.use('dark_background')
    spatialcoords=pd.DataFrame(adata.obsm['spatial'])
    allimp=[]
    for i in genes:
        Imp_Genes = SpaGE(spatial_data.drop(i,axis=1),RNA_data,n_pv=30,
                               genes_to_predict = [i])
        Correlations[i] = st.spearmanr(spatial_data[i],Imp_Genes[i])[0]

        fig, (ax1, ax2) = plt.subplots(1, 2)
        ax1.axis('off')
        cmap = spatial_data[i]
        cmap[cmap > np.percentile(cmap,99)] = np.percentile(cmap,99)
        ax1.scatter(spatialcoords.iloc[:,0],spatialcoords.iloc[:,1],s=1,c=cmap)
        ax1.set_title('Measured ' + i, fontsize = 12)
        ax1.set_ylabel(i)
        ax2.axis('off')
        cmap = Imp_Genes[i]
        cmap[cmap > np.percentile(cmap,99)] = np.percentile(cmap,99)
        ax2.scatter(spatialcoords.iloc[:,0],spatialcoords.iloc[:,1],s=1,c=cmap)
        ax2.set_title('Predicted ' + i, fontsize = 12)
        allimp.append(Imp_Genes)
    return pd.concat(allimp)

[docs]def gene_imputation(adata,sc_adata,new_genes:list):
    '''Function to impute genes using SpaGe'''
    RNA_data=sc_adata.to_df()
    RNA_meta=sc_adata.obs
    spatial_data=adata.to_df()
    spatial_meta=adata.obs
    Correlations = pd.Series(index = new_genes)
    plt.style.use('dark_background')
    spatialcoords=pd.DataFrame(adata.obsm['spatial'])
    Imp_New_Genes = SpaGE(spatial_data,RNA_data,n_pv=30,genes_to_predict = new_genes)
    return Imp_New_Genes
```

---

## xb.preprocessing — Xenium_Benchmarking 1.0.0. documentation

**URL:** http://127.0.0.1:9185/en/latest/_modules/xb/preprocessing.html

**Contents:**
- Source code for xb.preprocessing

© Copyright 2024, nima rafati. Revision e06c4132.

**Examples:**

Example 1 (python):
```python
import numpy as np
import pandas as pd
import scanpy as sc
import seaborn as sns
import matplotlib.pyplot as plt
import gzip
import shutil
import os.path
from scipy.io import mmread
import tifffile as tf
from scipy.spatial import ConvexHull, convex_hull_plot_2d
from anndata import AnnData
import json
import scipy as sp
from xb.plotting import plot_cell_counts

[docs]def main_preprocessing(adata,target_sum=100,mincounts=10,mingenes=3,neigh=15,npc=0,nuc=1,scale=False,hvg=False,default=False,total_clusters=30,norm=True,lg=True):
    """ Preprocess and cluster the cells in adata, given the parameters specified. This function is mainly used for simulating the performance of different preprocessing strategies

    Args:
        adata (AnnData): AnnData object with the cells of the experiment. 

        norm(boolean): Whether to normalize based cells or not.

        target_sum(int or None): Target sum to use if the normalization is done based on library size. None is used for automatic calculation of library size.

        lg(boolean): Whether to log-transforms cells.

        mincounts (int): Minimum amount of counts detected in a cell to pass the quality filters.

        mingenes (int): Minimum amount of genes expressed in a cell to pass the quality filters.

        neigh(int): number of neighbors to used when calculating the nearest neighbors by sc.pp.neighbors().

        npc(int): number of principal components to used when calculating the nearest neighbors by sc.pp.neighbors().

        scale(boolean): whether to scale the data or not.

        hvg(boolean): whether to select highly variable genes for further processing or not.

        total_clusters (int): number of clusters to obtain in the process of clustering (+-2).

        default(boolean): whether the run is the original one or not.

        nuc(int): DEPRECATED. NOT USED IN THIS FUNCTION.

    results:
       adata: AnnData object with the preprocessed and clustered cells according to the parameters specified.
    """
    
    adata.layers['raw']=adata.X.copy()
    sc.pp.filter_cells(adata,min_counts=mincounts)
    sc.pp.filter_cells(adata,min_genes=mingenes)
    adata.raw=adata
    adata.layers['raw']=adata.X.copy()
    if norm==True:
        sc.pp.normalize_total(adata, target_sum=target_sum)
    if lg==True:
        sc.pp.log1p(adata)
    if hvg==True:
        sc.pp.highly_variable_genes(adata, min_mean=0.0125, max_mean=3, min_disp=0.5)
        adata = adata[:, adata.var.highly_variable]
    if scale==True:
        sc.pp.scale(adata)
    sc.pp.pca(adata)
    print(adata.shape)
    sc.pp.neighbors(adata, n_neighbors=neigh, n_pcs=npc)
    resol=1.4
    sc.tl.leiden(adata,resolution=resol,key_added='leiden_1_4')
    numclust=int(np.max(adata.obs['leiden_1_4'].astype(int)))
    print(numclust)
    targetnum=total_clusters
    if default==True:
        targetnum=numclust
    if (numclust-targetnum)>3:
        i=0
        while (int(numclust)-int(targetnum))>3:
            print('iter '+str(i))
            if numclust>targetnum:
                resol=resol-0.1
            if numclust<targetnum:  
                resol=resol+0.1
            sc.tl.leiden(adata,resolution=resol,key_added='leiden_1_4')
            numclust=np.max(adata.obs['leiden_1_4'].astype(int))
            i=i+1
    resol=1.4
    sc.tl.louvain(adata,resolution=resol,key_added='louvain_1_4')
    numclust=np.max(adata.obs['louvain_1_4'].astype(int))
    if (numclust-targetnum)>3:
        i=0
        while (int(numclust)-int(targetnum))>3:
            print('iter '+str(i))
            if numclust>targetnum:
                resol=resol-0.1
            if numclust<targetnum:  
                resol=resol+0.1
            sc.tl.leiden(adata,resolution=resol,key_added='louvain_1_4')
            numclust=np.max(adata.obs['louvain_1_4'].astype(int))
            i=i+1
    if default==True:
        return adata,targetnum
    else:
        return adata
    
    
         
[docs]def preprocess_adata(adata,save=True,clustering_params={},output_path='output_path'):
    """ Preprocess and cluster the cells in adata given the parameters specified.

    Args:
        adata (AnnData): AnnData object with the cells of the experiment. 

        save (boolean):whether to save or not the adata object once it has been processed.

        clustering_params(dict): Dictionary where main preprocessing and clustering parameters are inputed.

        output_path(str): path where to save the adata object in case that option is selected.
        
    results:
        adata: AnnData object with the preprocessed and clustered cells according to the parameters specified.
    """

    import matplotlib
    sc.set_figure_params(scanpy=True, dpi=150,figsize=(10,10))
    plt.rcParams['figure.facecolor'] = 'white'
    matplotlib.rcParams['pdf.fonttype'] = 42
    matplotlib.rcParams['ps.fonttype'] = 42
    plot_path=output_path+r'/figures/'
    if not os.path.exists(plot_path):
        os.mkdir(plot_path)
    plot_cell_counts(adata,plot_path=plot_path,clustering_params=clustering_params)
    sc.pp.filter_cells(adata,min_counts=clustering_params['min_counts_x_cell'])
    sc.pp.filter_cells(adata,min_genes=clustering_params['min_genes_x_cell'])
    adata.raw=adata
    adata.layers['raw']=adata.X
    sc.pp.normalize_total(adata, target_sum=clustering_params['normalization_target_sum'])
    sc.pp.log1p(adata)
    plt.rcParams['figure.facecolor'] = 'white'
    sc.pp.highly_variable_genes(adata, min_mean=0.3, max_mean=7, min_disp=-0.5)
    sc.pl.highly_variable_genes(adata,show=False)
    plt.savefig(plot_path+'hvg.pdf')
    if clustering_params['scale']==True:
        sc.pp.scale(adata)
    sc.tl.pca(adata, svd_solver='arpack')
    plt.rcParams['figure.facecolor'] = 'white'
    sc.pl.pca_variance_ratio(adata, log=True,show=False)
    plt.savefig(plot_path+'pca_variance_ratio.pdf')
    sc.pp.neighbors(adata, n_neighbors=clustering_params['n_neighbors'], n_pcs=clustering_params['n_pcs'])
    if clustering_params['clustering_alg']=='louvain':
        for r in clustering_params['resolutions']:
            sc.tl.louvain(adata,resolution=r,key_added=clustering_params['clustering_alg']+'_'+str(r))
    if clustering_params['clustering_alg']=='leiden':
        for r in clustering_params['resolutions']:
            sc.tl.leiden(adata,resolution=r,key_added=clustering_params['clustering_alg']+'_'+str(r))
    sc.tl.umap(adata,min_dist=clustering_params['umap_min_dist'])
    for r in clustering_params['resolutions']:
        plt.rcParams['figure.facecolor'] = 'white'
        sc.pl.umap(adata,color=[clustering_params['clustering_alg']+'_'+str(r)],size=1,legend_fontsize=8,legend_fontoutline=1,show=False,frameon=False)
        plt.savefig(plot_path+'umap_'+str(r)+'.pdf')   
    sc.pl.umap(adata,color=['sample'],size=1,legend_fontsize=8,legend_fontoutline=1,show=False,frameon=False)
    plt.savefig(plot_path+'umap_sample.pdf')
    for r in clustering_params['resolutions']:
        plt.rcParams['figure.facecolor'] = 'white'
        sc.tl.rank_genes_groups(adata, groupby=clustering_params['clustering_alg']+'_'+str(r), method='wilcoxon',key_added=clustering_params['clustering_alg']+'_'+str(r))
        sc.tl.dendrogram(adata,groupby=clustering_params['clustering_alg']+'_'+str(r))
        sc.pl.rank_genes_groups_dotplot(adata, n_genes=3, swap_axes=True,show=False,key=clustering_params['clustering_alg']+'_'+str(r))
        plt.savefig(plot_path+'deg_dotplot_'+str(r)+'.pdf')
        sc.pl.rank_genes_groups(adata,n_genes=5,show=False,key=clustering_params['clustering_alg']+'_'+str(r),fontsize=15)
        plt.savefig(plot_path+'deg_'+str(r)+'.pdf')
    for s in adata.obs['sample'].unique():
        adatasub=adata[adata.obs['sample']==s]
        for r in clustering_params['resolutions']:
            sc.pl.spatial(adatasub,color=clustering_params['clustering_alg']+'_'+str(r),spot_size=40)
            plt.savefig(plot_path+'spatial_map_'+str(s)+'_'+str(r)+'.pdf')
    if save==True:
        adata.write(output_path+'combined_processed.h5ad')
    return adata
```

---
