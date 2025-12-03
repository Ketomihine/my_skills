# Banksy-Merged-V4 - Data Loading

**Pages:** 3

---

## preprocessing.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/preprocessing.html

**Examples:**

Example 1 (python):
```python
"""
Utility Function to preprocess annadata 

Input: filepath, adata_filename

Returns: Annadata object

Yifei 15 May 2023
"""
from typing import Optional, Collection
from anndata import AnnData
import anndata
import scanpy as sc

def preprocess_data(adata: anndata.AnnData,
                    percent_top: Optional[Collection[int]] = (50, 100, 200, 500),
                    log1p: bool = True, 
                    inplace: bool = True):
    '''
    Preprocess Anndata object by removing duplicate names,
    creating a ["MT"] series for MT
    Also calculates the QC metrics and putting them in place in the adata object

    Input Args:
      adata: (Anndata object)

    Return: 
        pre-processed Annadata object
    '''
    adata.var_names_make_unique()
    adata.var["mt"] = adata.var_names.str.startswith("MT-")
    # Calulates QC metrics and put them in place to the adata object
    sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], 
                               percent_top=percent_top, 
                               log1p=log1p, 
                               inplace=inplace)
    return adata
```

Example 2 (python):
```python
"""
Utility Function to preprocess annadata 

Input: filepath, adata_filename

Returns: Annadata object

Yifei 15 May 2023
"""
from typing import Optional, Collection
from anndata import AnnData
import anndata
import scanpy as sc

def preprocess_data(adata: anndata.AnnData,
                    percent_top: Optional[Collection[int]] = (50, 100, 200, 500),
                    log1p: bool = True, 
                    inplace: bool = True):
    '''
    Preprocess Anndata object by removing duplicate names,
    creating a ["MT"] series for MT
    Also calculates the QC metrics and putting them in place in the adata object

    Input Args:
      adata: (Anndata object)

    Return: 
        pre-processed Annadata object
    '''
    adata.var_names_make_unique()
    adata.var["mt"] = adata.var_names.str.startswith("MT-")
    # Calulates QC metrics and put them in place to the adata object
    sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], 
                               percent_top=percent_top, 
                               log1p=log1p, 
                               inplace=inplace)
    return adata
```

---

## filter_utils.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/filter_utils.html

**Examples:**

Example 1 (python):
```python
import time, gc
import scanpy as sc
import anndata
from typing import Tuple
import numpy as np
from copy import deepcopy as dcp

sc.settings.verbosity = 1 # Hide information verbose

def print_max_min(adata: anndata.AnnData) -> None:
    '''Displays the max and min of anndata dataset'''
    print("Displaying max and min of Dataset")
    print(f"Max: {adata.X.max()}, Min: {adata.X.min()}\n")


def normalize_total(adata: anndata.AnnData) -> anndata.AnnData:
    '''Normalizes the dataset inplace'''
    
    print("--- Max-Min before normalization -----")
    print_max_min(adata)

    sc.pp.normalize_total(adata, inplace = True)
    print("--- Max-Min after normalization -----")
    print_max_min(adata)
    return adata


def filter_cells(adata: anndata.AnnData,
                 min_count: int,
                 max_count: int,
                 MT_filter: int,
                 gene_filter: int) -> anndata.AnnData:
    
    
    '''
    Inital filter of cells by defining thresholds for min_count, max_count.
    Cells with MT and gene counts below the `MT_filter` and `gene_filter` wil be filtered out
    '''
    
    print(f"Cells before filtering: {adata.n_obs}\n")
    sc.pp.filter_cells(adata, min_counts=min_count)
    sc.pp.filter_cells(adata, max_counts=max_count)
    print(f"Cells after count filter: {adata.n_obs}\n")

    adata = adata[adata.obs["pct_counts_mt"] < MT_filter]
    print(f"cells after MT filter: {adata.n_obs}\n")

    sc.pp.filter_genes(adata, min_cells=gene_filter)
    print(f"Genes after minimum cells per gene filter: {adata.n_vars}\n")
    return adata


def feature_selection(
        adata: anndata.AnnData,
        sample: str,
        coord_keys: Tuple[str],
        hvgs: int = 2000,
        svgs: int = 0,
        load_preprocesssed: bool = True,
        path_to_hvgs: str = None,
        save_genes: bool = False,
        show_figs: bool = False,
        svg_knn: int = 36) -> anndata.AnnData:


        '''
        Parameters:
            adata (anndata): AnnData object containing cell-by-gene

            coord_keys: a tuple of strings to access the spatial coordinates of the anndata object

            hvgs (int): Number of highly variable genes to select

            svgs (int): Number of spatially variable genes to select


        '''
        try:
            from scgft.tl import get_svgs, get_hvgs
        except ModuleNotFoundError:
            print("Error scgft module is not in directory")
            print('Try settings get `svgs = 0`')
            return adata
        
        start_time = time.perf_counter()
    
        if svgs and hvgs:
            print(f'Before filtering: {adata}')
            hvg_genes = get_hvgs(dcp(adata),
                        top_hvgs = hvgs,
                        flavor='seurat')
                        
            svg_genes = get_svgs(dcp(adata),
                        top_svgs = svgs,
                        num_neighbours = svg_knn,
                        spatial_key = coord_keys[2],
                        plot_svg=show_figs)
                        
            adata = adata[:, adata.var['genename'].isin(hvg_genes) | adata.var['genename'].isin(svg_genes)]
            print(f"Number of filtered dataset in SVGs {adata.var['genename'].isin(svg_genes).value_counts()}")
            print(f"Number of filtered dataset in HVGs {adata.var['genename'].isin(hvg_genes).value_counts()}")
            
        elif svgs:
            try:
                from scgft.tl import get_svgs
            except ModuleNotFoundError:
                print("Error scgft module is not in directory to filter by SVGs")
                print('Try settings get `svgs = 0`')
                return adata
            
            svg_genes = get_svgs(dcp(adata),
                                top_svgs = svgs,
                                num_neighbours = svg_knn,
                                spatial_key=coord_keys[2],
                                plot_svg=show_figs)
            
            print(len(svg_genes))
            adata = adata[:, adata.var['genename'].isin(svg_genes)]
            print(adata.var['genename'].isin(svg_genes))

        ### Filter HVGs by the top 1000
        elif hvgs:
            if load_preprocesssed:
                print(f'reading hvg-genes from {path_to_hvgs}')
                hvg_genes = np.loadtxt(path_to_hvgs, delimiter=",", dtype=str)

                adata = adata[:, adata.var['gene_ids'].isin(hvg_genes)]

            else:
                print('Using Scanpy\'s get HVG')
                hvg_genes = get_hvgs(dcp(adata),
                            top_hvgs = hvgs,
                            flavor ='seurat_v3')
                        
                adata = adata[:, adata.var['genename'].isin(hvg_genes)]
        
        print(f"Ran filter in {round(time.perf_counter()-start_time,2)} s")
        print(f'No of SVGs: {svgs}, No of HVGs: {hvgs}')

        if save_genes:
            # Saves list of genes as csv file
            gene_ids =  adata.var['gene_ids'].to_numpy()
            title = f'Filtered_genes_for_sample_{sample}.csv'
            np.savetxt(title, 
                gene_ids,
                delimiter =", ", 
                fmt ='% s')

        gc.collect()

        return adata


def filter_hvg(adata: anndata.AnnData,
               n_top_genes: int,
               flavor: str = "seurat"):
    
    '''Creates a copy of the original annadata object
    Applies log-transformation, 
    then filter by highly-varaiable genes

    Input: 
        anndata: The anndata object 
        n_top_genes: The top highly variable genes to be filtered by 
        flavor = "seurat" or "seurat_v3: 
            if flavor is seurat, a log-transform is applied
            otherwise if flavor is seurat_v3, we do not apply the log-transform
    
    Returns the transformed and filtered dataset
    '''
    ### TO BE EDITED
    if flavor.__eq__("seurat"):
        # If we want to apply log-transform
        adata_log1p = adata.copy()
        sc.pp.log1p(adata_log1p)
        
        print("--- Normalized and log-transformed data -----")
        print_max_min(adata_log1p)

        sc.pp.highly_variable_genes(adata_log1p, 
                                flavor=flavor, 
                                n_top_genes=n_top_genes)
        
        hvg_filter = adata_log1p.var["highly_variable"]
    
    elif flavor.__eq__("seurat_v3"):
        # using the raw count data without log-transform
        print("--- Normalized data -----")
        sc.pp.highly_variable_genes(adata, 
                                flavor=flavor, 
                                n_top_genes=n_top_genes)
        
        hvg_filter = adata.var["highly_variable"]
    
    else:
        print(f"Flavour: {flavor} is not recognized, please use either \'seurat\' or \'seurat_v3\'")
        return

    # save a copy of the unfiltered
    adata_allgenes = adata.copy()
    adata = adata[:, hvg_filter]

    print(f"Displaying dataset after filtering by HVG")
    print(adata)
    return adata, adata_allgenes
```

Example 2 (python):
```python
import time, gc
import scanpy as sc
import anndata
from typing import Tuple
import numpy as np
from copy import deepcopy as dcp

sc.settings.verbosity = 1 # Hide information verbose

def print_max_min(adata: anndata.AnnData) -> None:
    '''Displays the max and min of anndata dataset'''
    print("Displaying max and min of Dataset")
    print(f"Max: {adata.X.max()}, Min: {adata.X.min()}\n")


def normalize_total(adata: anndata.AnnData) -> anndata.AnnData:
    '''Normalizes the dataset inplace'''
    
    print("--- Max-Min before normalization -----")
    print_max_min(adata)

    sc.pp.normalize_total(adata, inplace = True)
    print("--- Max-Min after normalization -----")
    print_max_min(adata)
    return adata


def filter_cells(adata: anndata.AnnData,
                 min_count: int,
                 max_count: int,
                 MT_filter: int,
                 gene_filter: int) -> anndata.AnnData:
    
    
    '''
    Inital filter of cells by defining thresholds for min_count, max_count.
    Cells with MT and gene counts below the `MT_filter` and `gene_filter` wil be filtered out
    '''
    
    print(f"Cells before filtering: {adata.n_obs}\n")
    sc.pp.filter_cells(adata, min_counts=min_count)
    sc.pp.filter_cells(adata, max_counts=max_count)
    print(f"Cells after count filter: {adata.n_obs}\n")

    adata = adata[adata.obs["pct_counts_mt"] < MT_filter]
    print(f"cells after MT filter: {adata.n_obs}\n")

    sc.pp.filter_genes(adata, min_cells=gene_filter)
    print(f"Genes after minimum cells per gene filter: {adata.n_vars}\n")
    return adata


def feature_selection(
        adata: anndata.AnnData,
        sample: str,
        coord_keys: Tuple[str],
        hvgs: int = 2000,
        svgs: int = 0,
        load_preprocesssed: bool = True,
        path_to_hvgs: str = None,
        save_genes: bool = False,
        show_figs: bool = False,
        svg_knn: int = 36) -> anndata.AnnData:


        '''
        Parameters:
            adata (anndata): AnnData object containing cell-by-gene

            coord_keys: a tuple of strings to access the spatial coordinates of the anndata object

            hvgs (int): Number of highly variable genes to select

            svgs (int): Number of spatially variable genes to select


        '''
        try:
            from scgft.tl import get_svgs, get_hvgs
        except ModuleNotFoundError:
            print("Error scgft module is not in directory")
            print('Try settings get `svgs = 0`')
            return adata
        
        start_time = time.perf_counter()
    
        if svgs and hvgs:
            print(f'Before filtering: {adata}')
            hvg_genes = get_hvgs(dcp(adata),
                        top_hvgs = hvgs,
                        flavor='seurat')
                        
            svg_genes = get_svgs(dcp(adata),
                        top_svgs = svgs,
                        num_neighbours = svg_knn,
                        spatial_key = coord_keys[2],
                        plot_svg=show_figs)
                        
            adata = adata[:, adata.var['genename'].isin(hvg_genes) | adata.var['genename'].isin(svg_genes)]
            print(f"Number of filtered dataset in SVGs {adata.var['genename'].isin(svg_genes).value_counts()}")
            print(f"Number of filtered dataset in HVGs {adata.var['genename'].isin(hvg_genes).value_counts()}")
            
        elif svgs:
            try:
                from scgft.tl import get_svgs
            except ModuleNotFoundError:
                print("Error scgft module is not in directory to filter by SVGs")
                print('Try settings get `svgs = 0`')
                return adata
            
            svg_genes = get_svgs(dcp(adata),
                                top_svgs = svgs,
                                num_neighbours = svg_knn,
                                spatial_key=coord_keys[2],
                                plot_svg=show_figs)
            
            print(len(svg_genes))
            adata = adata[:, adata.var['genename'].isin(svg_genes)]
            print(adata.var['genename'].isin(svg_genes))

        ### Filter HVGs by the top 1000
        elif hvgs:
            if load_preprocesssed:
                print(f'reading hvg-genes from {path_to_hvgs}')
                hvg_genes = np.loadtxt(path_to_hvgs, delimiter=",", dtype=str)

                adata = adata[:, adata.var['gene_ids'].isin(hvg_genes)]

            else:
                print('Using Scanpy\'s get HVG')
                hvg_genes = get_hvgs(dcp(adata),
                            top_hvgs = hvgs,
                            flavor ='seurat_v3')
                        
                adata = adata[:, adata.var['genename'].isin(hvg_genes)]
        
        print(f"Ran filter in {round(time.perf_counter()-start_time,2)} s")
        print(f'No of SVGs: {svgs}, No of HVGs: {hvgs}')

        if save_genes:
            # Saves list of genes as csv file
            gene_ids =  adata.var['gene_ids'].to_numpy()
            title = f'Filtered_genes_for_sample_{sample}.csv'
            np.savetxt(title, 
                gene_ids,
                delimiter =", ", 
                fmt ='% s')

        gc.collect()

        return adata


def filter_hvg(adata: anndata.AnnData,
               n_top_genes: int,
               flavor: str = "seurat"):
    
    '''Creates a copy of the original annadata object
    Applies log-transformation, 
    then filter by highly-varaiable genes

    Input: 
        anndata: The anndata object 
        n_top_genes: The top highly variable genes to be filtered by 
        flavor = "seurat" or "seurat_v3: 
            if flavor is seurat, a log-transform is applied
            otherwise if flavor is seurat_v3, we do not apply the log-transform
    
    Returns the transformed and filtered dataset
    '''
    ### TO BE EDITED
    if flavor.__eq__("seurat"):
        # If we want to apply log-transform
        adata_log1p = adata.copy()
        sc.pp.log1p(adata_log1p)
        
        print("--- Normalized and log-transformed data -----")
        print_max_min(adata_log1p)

        sc.pp.highly_variable_genes(adata_log1p, 
                                flavor=flavor, 
                                n_top_genes=n_top_genes)
        
        hvg_filter = adata_log1p.var["highly_variable"]
    
    elif flavor.__eq__("seurat_v3"):
        # using the raw count data without log-transform
        print("--- Normalized data -----")
        sc.pp.highly_variable_genes(adata, 
                                flavor=flavor, 
                                n_top_genes=n_top_genes)
        
        hvg_filter = adata.var["highly_variable"]
    
    else:
        print(f"Flavour: {flavor} is not recognized, please use either \'seurat\' or \'seurat_v3\'")
        return

    # save a copy of the unfiltered
    adata_allgenes = adata.copy()
    adata = adata[:, hvg_filter]

    print(f"Displaying dataset after filtering by HVG")
    print(adata)
    return adata, adata_allgenes
```

---

## load_data.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/load_data.html

**Examples:**

Example 1 (python):
```python
"""
Utility Function to load dataset as anndata object

Input: filepath, adata_filename

Returns: Annadata object

Yifei 15 May 2023
"""
from IPython.display import display

import os
import numpy as np
import pandas as pd
import scipy.sparse as sparse

from anndata import AnnData
import anndata
from typing import Tuple 

def load_adata(filepath: str,
               load_adata_directly: bool,
                adata_filename: str,
                gcm_filename: str = "", 
                locations_filename: str = "",
                coord_keys: Tuple[str] = ("xcoord", "ycoord", "xy_coord")
                ) -> anndata.AnnData:
    
    ### Add extra Option to load from adata or use existing Adata
    ### Add description to explain the function

    '''Utility Function to load dataset as anndata object,
        We assume that all files are in the same folder (filepath)

        Input Args: 
            - filepath (str): Path to folder of the file

            - load_adata_directly (bool): Whether to load annadata file directly, 
                If set to False, will attempt to convert gcm_file and locations_file as anndata object

            - adata_filename (str): File name of the designated Anndata object

        If current annadata is not present and we want to convert raw data to annadata
        
        Optional Args (For converting raw data to Anndata Object if it is not present):  
            - gcm_filename (str): .csv file containing the genome information of the cells
            - locations_filename (str): .csv file containing the x-y coordinates of the cells
            - coord_keys: A tuple of keys to index the x,y coordinates of the anndata object

        Returns: Loaded Annadata and the raw coordinates (raw_x, raw_y) as pd.Series'''
    if load_adata_directly:
            print(f"Looking for {os.path.join(filepath, adata_filename)}")
            if os.path.isfile(os.path.join(filepath, adata_filename)):
                
                # read existing anndata if present in folder
                # ------------------------------------------
                print("Attemping to read Annadata directly")
                adata = anndata.read_h5ad(os.path.join(filepath, adata_filename))
                print("Anndata file successfully loaded!")

            else:
                print(f"No such files {adata_filename} in {filepath}, please check the directory path and file names")
                print(f"Alternatively, try to convert raw files to anndata if by setting \'load_adata_directly = False\'")
    else:
        # If 'load_data_directly is set to false, try to read raw text files and convert to anndata
        try:
            gcm_df = pd.read_csv(os.path.join(filepath, gcm_filename), index_col = 0)
            locations_df = pd.read_csv(os.path.join(filepath, locations_filename), index_col = 0)
            print(f'GCM data successfully read as {gcm_df}\n Location data successfuly read as {locations_df}')
        except:
            Exception("Error occured when reading csv files, check the if files are permissible to read")

        
        sparse_X = sparse.csc_matrix(gcm_df.values.T)
        
        adata = AnnData(X = sparse_X, 
                        obs = locations_df, 
                        var = pd.DataFrame(index = gcm_df.index))
        
        adata.write(os.path.join(filepath, adata_filename))

        adata.obs[coord_keys[0]] = locations_df.loc[:, coord_keys[0]]
        adata.obs[coord_keys[1]] = locations_df.loc[:, coord_keys[1]]
        print("Anndata file successfully written!")
    
    ### Added keys,
    try:
        print(f'Attempting to concatenate spatial x-y under adata.obsm[{coord_keys[2]}]')
        x_coord, y_coord, xy_coord = coord_keys[0], coord_keys[1], coord_keys[2]
        raw_y, raw_x = adata.obs[y_coord], adata.obs[x_coord]
        adata.obsm[xy_coord] = np.vstack((adata.obs[x_coord].values,adata.obs[y_coord].values)).T
        print('Concatenation success!')
    except:
        print(f"Error in concatenating the matrices under adata.obsm[{coord_keys[2]}]\n raw_x, raw_y will return None")
        raw_y, raw_x = None, None

    return raw_y, raw_x, adata

def display_adata(adata: anndata.AnnData) -> None:
    '''
    Print summary / metadata of annadata object
    '''
    print("Displaying adata Object and their attributes")
    print("Adata attributes and dimensions:")
    display(adata)
    print(f"Matrix sparsity: {adata.X.nnz} filled elements "
      f"({adata.X.nnz/adata.X.shape[0]/adata.X.shape[1]:0.2f}) "
      f"out of {adata.X.shape[0]*adata.X.shape[1]}\n"
      f"max: {np.amax(adata.X.data)}, min: {np.amin(adata.X.data)}")

    # y and x locations / coordinates
    # -------------------------------
    print("\nDisplaying observations (adata.obs)")
    display(adata.obs)

    print("Displaying variables (adata.var)")
    display(adata.var)
```

Example 2 (python):
```python
"""
Utility Function to load dataset as anndata object

Input: filepath, adata_filename

Returns: Annadata object

Yifei 15 May 2023
"""
from IPython.display import display

import os
import numpy as np
import pandas as pd
import scipy.sparse as sparse

from anndata import AnnData
import anndata
from typing import Tuple 

def load_adata(filepath: str,
               load_adata_directly: bool,
                adata_filename: str,
                gcm_filename: str = "", 
                locations_filename: str = "",
                coord_keys: Tuple[str] = ("xcoord", "ycoord", "xy_coord")
                ) -> anndata.AnnData:
    
    ### Add extra Option to load from adata or use existing Adata
    ### Add description to explain the function

    '''Utility Function to load dataset as anndata object,
        We assume that all files are in the same folder (filepath)

        Input Args: 
            - filepath (str): Path to folder of the file

            - load_adata_directly (bool): Whether to load annadata file directly, 
                If set to False, will attempt to convert gcm_file and locations_file as anndata object

            - adata_filename (str): File name of the designated Anndata object

        If current annadata is not present and we want to convert raw data to annadata
        
        Optional Args (For converting raw data to Anndata Object if it is not present):  
            - gcm_filename (str): .csv file containing the genome information of the cells
            - locations_filename (str): .csv file containing the x-y coordinates of the cells
            - coord_keys: A tuple of keys to index the x,y coordinates of the anndata object

        Returns: Loaded Annadata and the raw coordinates (raw_x, raw_y) as pd.Series'''
    if load_adata_directly:
            print(f"Looking for {os.path.join(filepath, adata_filename)}")
            if os.path.isfile(os.path.join(filepath, adata_filename)):
                
                # read existing anndata if present in folder
                # ------------------------------------------
                print("Attemping to read Annadata directly")
                adata = anndata.read_h5ad(os.path.join(filepath, adata_filename))
                print("Anndata file successfully loaded!")

            else:
                print(f"No such files {adata_filename} in {filepath}, please check the directory path and file names")
                print(f"Alternatively, try to convert raw files to anndata if by setting \'load_adata_directly = False\'")
    else:
        # If 'load_data_directly is set to false, try to read raw text files and convert to anndata
        try:
            gcm_df = pd.read_csv(os.path.join(filepath, gcm_filename), index_col = 0)
            locations_df = pd.read_csv(os.path.join(filepath, locations_filename), index_col = 0)
            print(f'GCM data successfully read as {gcm_df}\n Location data successfuly read as {locations_df}')
        except:
            Exception("Error occured when reading csv files, check the if files are permissible to read")

        
        sparse_X = sparse.csc_matrix(gcm_df.values.T)
        
        adata = AnnData(X = sparse_X, 
                        obs = locations_df, 
                        var = pd.DataFrame(index = gcm_df.index))
        
        adata.write(os.path.join(filepath, adata_filename))

        adata.obs[coord_keys[0]] = locations_df.loc[:, coord_keys[0]]
        adata.obs[coord_keys[1]] = locations_df.loc[:, coord_keys[1]]
        print("Anndata file successfully written!")
    
    ### Added keys,
    try:
        print(f'Attempting to concatenate spatial x-y under adata.obsm[{coord_keys[2]}]')
        x_coord, y_coord, xy_coord = coord_keys[0], coord_keys[1], coord_keys[2]
        raw_y, raw_x = adata.obs[y_coord], adata.obs[x_coord]
        adata.obsm[xy_coord] = np.vstack((adata.obs[x_coord].values,adata.obs[y_coord].values)).T
        print('Concatenation success!')
    except:
        print(f"Error in concatenating the matrices under adata.obsm[{coord_keys[2]}]\n raw_x, raw_y will return None")
        raw_y, raw_x = None, None

    return raw_y, raw_x, adata

def display_adata(adata: anndata.AnnData) -> None:
    '''
    Print summary / metadata of annadata object
    '''
    print("Displaying adata Object and their attributes")
    print("Adata attributes and dimensions:")
    display(adata)
    print(f"Matrix sparsity: {adata.X.nnz} filled elements "
      f"({adata.X.nnz/adata.X.shape[0]/adata.X.shape[1]:0.2f}) "
      f"out of {adata.X.shape[0]*adata.X.shape[1]}\n"
      f"max: {np.amax(adata.X.data)}, min: {np.amin(adata.X.data)}")

    # y and x locations / coordinates
    # -------------------------------
    print("\nDisplaying observations (adata.obs)")
    display(adata.obs)

    print("Displaying variables (adata.var)")
    display(adata.var)
```

---
