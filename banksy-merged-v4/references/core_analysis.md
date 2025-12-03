# Banksy-Merged-V4 - Core Analysis

**Pages:** 5

---

## embed_banksy.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/embed_banksy.html

**Examples:**

Example 1 (python):
```python
"""
Create BANKSY Matrix from annadata

Yifei May 2023
"""
import os, time, gc
import numpy as np
import matplotlib.pyplot as plt

import scipy as sp
import scipy.sparse as sparse
from scipy.sparse import csr_matrix, issparse

import anndata
from copy import deepcopy
from datetime import datetime
from banksy.main import concatenate_all
from sklearn.decomposition import PCA
from typing import Tuple


def generate_banksy_matrix(adata: anndata.AnnData,
                           banksy_dict: dict,
                           lambda_list: list,
                           max_m: int,
                           plot_std: bool = False,
                           save_matrix: bool = False,
                           save_folder: str = './data',
                           variance_balance: bool = False,
                           verbose: bool = True) -> Tuple[dict, np.ndarray]:
    '''Creates the banksy matrices with the set hyperparameters given.
    Stores the computed banksy matrices in the banksy_dict object
    Returns the *last* banksy matrix that was computed.'''

    # Print time of ran
    time_str = datetime.now().strftime("%b-%d-%Y-%H-%M")
    # Print gene_list
    gene_list = adata.var.index
    if verbose:
        print(f'Runtime {time_str}')
        print(f"\n{len(gene_list)} genes to be analysed:\nGene List:\n{gene_list}\n")

    for nbr_weight_decay in banksy_dict:

        # First create neighbour matrices
        nbr_matrices = create_nbr_matrix(adata, banksy_dict, nbr_weight_decay, max_m, variance_balance)

        # Create matrix list
        mat_list, concatenated = create_mat_list(adata, nbr_matrices, max_m)

        # save un-nomalized (i.e. no lambda factor) version of BANKSY matrix
        banksy_dict[nbr_weight_decay]["norm_counts_concatenated"] = concatenated

        if verbose:
            print(f"\nCell by gene matrix has shape {adata.shape}\n")

        for lambda_param in lambda_list:
            gc.collect()
            # Create BANKSY matrix by concatenating all 
            banksy_matrix = concatenate_all(mat_list, lambda_param, adata)

            if verbose:
                print(f"Shape of BANKSY matrix: {banksy_matrix.shape}\nType of banksy_matrix: {type(banksy_matrix)}\n")

            # plot standard deviations per gene / nbr gene
            if plot_std:
                st_dev_pergene = convert2dense(banksy_matrix.X).std(axis=0)
                plot_std_per_gene(st_dev_pergene, lambda_param)

            # save as a new AnnData object
            # ----------------------------

            banksy_dict[nbr_weight_decay][lambda_param] = {"adata": banksy_matrix, }

            # save the banksy matrix as a csv if needed
            # -------------------------------
            if save_matrix:
                try:
                    file_name = f"adata_{nbr_weight_decay}_l{lambda_param}_{time_str}.csv"

                    if not os.path.exists(save_folder):
                        print(f"Making save-folder at {save_folder}")
                        os.makedirs(save_folder)

                    banksy_matrix.write(filename=file_name)
                    print(f'Wrote Banksy_file: {file_name} at {save_folder}')

                except PermissionError:
                    print("\nWARNING: Permission denied to save file. Unable to save adata.\n")

    return banksy_dict, banksy_matrix


def create_nbr_matrix(adata,
                      banksy_dict: dict,
                      nbr_weight_decay: str,
                      max_m: int,
                      center: bool = True,
                      variance_balance: bool = False,
                      verbose: bool = True):
    '''Computes the neighbour averaged feature matrices'''
    # Create neighbour matrices
    start_time = time.perf_counter()

    n_components = 20
    X_dense = convert2dense(adata.X)

    if verbose:
        # Show attributes of current cell-gene matrix
        print(f"Decay Type: {nbr_weight_decay}")
        print(f"Weights Object: {banksy_dict[nbr_weight_decay]}")
        # print(f'\nMean and Std of Cells matrix {round(X_dense.mean(),2)} | {round(X_dense.std(),2)}')

    if variance_balance:
        ## We need to balance the variance of the cell's expression
        ## With the variance of the neighbour expression matrix
        pca_own = PCA(n_components=n_components)
        # Zscore across the whole row (axis = 0)

        pca_own.fit_transform(np.nan_to_num(sp.stats.zscore(X_dense, axis=0), nan=0))
        sum_of_cell_pca_var = np.sum(np.square(pca_own.singular_values_))

        if verbose:
            print(f'\nSize of Own | Shape: {X_dense.shape}\nTop 3 entries of Cell Mat:')
            print(X_dense[:3, :3])
            print(f'\nVariance of top {n_components} PCs of cells\'own expression: {round(sum_of_cell_pca_var, 2)}')

    # m == 0, the Nbr matrix, before AGF
    nbr_matrices = {}
    nbr_mat_0 = banksy_dict[nbr_weight_decay]['weights'][0] @ X_dense
    nbr_matrices[0] = nbr_mat_0

    if verbose:
        print(f'\nNbr matrix | Mean: {round(nbr_mat_0.mean(), 2)} | Std: {round(nbr_mat_0.std(), 2)}')
        print(f'Size of Nbr | Shape: {nbr_mat_0.shape}\nTop 3 entries of Nbr Mat:\n')
        print(nbr_mat_0[:3, :3])

    # for m >= 1, AGF is implemented
    for m in range(1, max_m + 1):

        weights = banksy_dict[nbr_weight_decay]["weights"][m]
        weights = weights.copy()

        #weights_abs.data = np.absolute(weights_abs.data)
        weights_data = weights.data
        #nbr_avgs = weights_abs @ X_dense
        nbr_mat = np.zeros(adata.X.shape, )

        # for n in range(weights.indptr.shape[0] - 1):
        #     ind_temp = weights.indices[weights.indptr[n]:weights.indptr[n + 1]]
        #     weight_temp = weights.data[weights.indptr[n]:weights.indptr[n + 1]]
        #     zerod = X_dense[ind_temp, :] - nbr_avgs[n, :]
        #     nbr_mat[n, :] = np.absolute(np.expand_dims(weight_temp, axis=0) @ zerod)
        
        ### Edit: Update Sep 2024 to match Banksy R


        ## use function to avoid -> UnboundLocalError: local variable 'fscale_exp' referenced before assignment
        def fscale_exp (X_dense, ind_temp):
            fscaled_exp = X_dense[ind_temp,] - np.mean(X_dense[ind_temp,],
                                                      axis=0)  # raw expression - mean of expression of each cell in the n-cell neighborhood
            return fscaled_exp


        for n in range(weights.indptr.shape[0] - 1):
            #weights indices corresponds to cell index
            ind_temp = weights.indices[weights.indptr[n]:weights.indptr[n + 1]]

            if center:
                nbr_mat[n, :] = np.absolute(np.dot(weights_data[weights.indptr[n]:weights.indptr[n + 1]], fscale_exp(X_dense, ind_temp)))  # cell expression now contain AGF weights
            else:
                nbr_mat[n, :] = np.absolute(np.dot(weights_data[weights.indptr[n]:weights.indptr[n + 1]], X_dense[ind_temp,]))

        nbr_matrices[m] = nbr_mat
        gc.collect()

        if verbose:
            print(f'\nAGF matrix | Mean: {round(nbr_mat.mean(), 2)} | Std: {round(nbr_mat.std(), 2)}')
            print(f'Size of AGF mat (m = {m}) | Shape: {nbr_mat.shape}')
            print(f'Top entries of AGF:\n{nbr_mat[:3, :3]}')

    if variance_balance:

        for m in range(0, max_m + 1):
            # Balance variance for (neighbourhood / AGF) matrix
            pca_nbr = PCA(n_components=n_components)
            # Zscore across the whole row
            nbr_mat = deepcopy(nbr_matrices[m])
            print(f'\nBalancing (Nbr / AGF) matrix (m = {m}), Variance of Nbr_mat = {round(nbr_mat.var(), 3)}')
            pca_nbr.fit_transform(np.nan_to_num(sp.stats.zscore(nbr_mat, axis=0), nan=0))

            sum_of_nbr_pca_var = np.sum(np.square(pca_nbr.singular_values_))
            balance_factor = np.sqrt(sum_of_cell_pca_var / sum_of_nbr_pca_var)
            nbr_matrices[m] = balance_factor * nbr_mat

            if verbose:
                print(f'Performed Variance Balancing')
                print(f'Variance of top {n_components} PCs of nbrs\' expression {round(sum_of_nbr_pca_var, 2)}')
                print(f'Multiplied nbrs\' expression by balance factor: {round(balance_factor, 2)}')
                print(f'After, Variance of Nbr_mat = {round(nbr_matrices[m].var(), 2)}')

    gc.collect()
    print(f'Ran \'Create BANKSY Matrix\' in {round((time.perf_counter() - start_time) / 60, 2)} mins')
    return nbr_matrices


def create_mat_list(
        adata,
        nbr_matrices,
        max_m: int
):
    '''Auxiliary function to create a list of neighbouring matrices.
    Combines original expression matrix with neighbour matrices (mean and AGF)
    into a list of matrices.
    Also concatenates the matrices into an (unscaled) single matrix.'''

    mat_list = [adata.X]
    for m in range(max_m + 1):
        mat_list.append(nbr_matrices[m])

    # Also save the concatenated un-weighted data for visualization later
    if issparse(adata.X):
        concatenated = sparse.hstack(mat_list, )
    else:
        concatenated = np.concatenate(mat_list, axis=1, )

    return mat_list, concatenated


def plot_std_per_gene(st_dev_pergene, lambda_param, **kwargs):
    '''Plots the standard deviation per gene'''
    options = {'figsize': (8, 2),
               'width': 1,
               'color': 'slateblue'}
    options.update(kwargs)

    fig_title = f"Standard deviations for neighbourhood contribution = {lambda_param}"
    fig, ax = plt.subplots(figsize=options['figsize'])

    ax.bar(np.arange(len(st_dev_pergene)), st_dev_pergene,
           width=options['width'],
           color=options['color'],
           linewidth=0)

    ax.set_title(fig_title)


def convert2dense(X):
    '''Auxiliary function to convert sparse matrix to dense'''
    if isinstance(X, np.ndarray):
        return X
    if issparse(X) or isinstance(X, anndata._core.views.ArrayView):
        X = X.toarray()
    else:
        raise TypeError("sparse format not recognised")

    print('Check if X contains only finite (non-NAN) values')
    assert np.isfinite(X).all()

    return X
```

Example 2 (python):
```python
"""
Create BANKSY Matrix from annadata

Yifei May 2023
"""
import os, time, gc
import numpy as np
import matplotlib.pyplot as plt

import scipy as sp
import scipy.sparse as sparse
from scipy.sparse import csr_matrix, issparse

import anndata
from copy import deepcopy
from datetime import datetime
from banksy.main import concatenate_all
from sklearn.decomposition import PCA
from typing import Tuple


def generate_banksy_matrix(adata: anndata.AnnData,
                           banksy_dict: dict,
                           lambda_list: list,
                           max_m: int,
                           plot_std: bool = False,
                           save_matrix: bool = False,
                           save_folder: str = './data',
                           variance_balance: bool = False,
                           verbose: bool = True) -> Tuple[dict, np.ndarray]:
    '''Creates the banksy matrices with the set hyperparameters given.
    Stores the computed banksy matrices in the banksy_dict object
    Returns the *last* banksy matrix that was computed.'''

    # Print time of ran
    time_str = datetime.now().strftime("%b-%d-%Y-%H-%M")
    # Print gene_list
    gene_list = adata.var.index
    if verbose:
        print(f'Runtime {time_str}')
        print(f"\n{len(gene_list)} genes to be analysed:\nGene List:\n{gene_list}\n")

    for nbr_weight_decay in banksy_dict:

        # First create neighbour matrices
        nbr_matrices = create_nbr_matrix(adata, banksy_dict, nbr_weight_decay, max_m, variance_balance)

        # Create matrix list
        mat_list, concatenated = create_mat_list(adata, nbr_matrices, max_m)

        # save un-nomalized (i.e. no lambda factor) version of BANKSY matrix
        banksy_dict[nbr_weight_decay]["norm_counts_concatenated"] = concatenated

        if verbose:
            print(f"\nCell by gene matrix has shape {adata.shape}\n")

        for lambda_param in lambda_list:
            gc.collect()
            # Create BANKSY matrix by concatenating all 
            banksy_matrix = concatenate_all(mat_list, lambda_param, adata)

            if verbose:
                print(f"Shape of BANKSY matrix: {banksy_matrix.shape}\nType of banksy_matrix: {type(banksy_matrix)}\n")

            # plot standard deviations per gene / nbr gene
            if plot_std:
                st_dev_pergene = convert2dense(banksy_matrix.X).std(axis=0)
                plot_std_per_gene(st_dev_pergene, lambda_param)

            # save as a new AnnData object
            # ----------------------------

            banksy_dict[nbr_weight_decay][lambda_param] = {"adata": banksy_matrix, }

            # save the banksy matrix as a csv if needed
            # -------------------------------
            if save_matrix:
                try:
                    file_name = f"adata_{nbr_weight_decay}_l{lambda_param}_{time_str}.csv"

                    if not os.path.exists(save_folder):
                        print(f"Making save-folder at {save_folder}")
                        os.makedirs(save_folder)

                    banksy_matrix.write(filename=file_name)
                    print(f'Wrote Banksy_file: {file_name} at {save_folder}')

                except PermissionError:
                    print("\nWARNING: Permission denied to save file. Unable to save adata.\n")

    return banksy_dict, banksy_matrix


def create_nbr_matrix(adata,
                      banksy_dict: dict,
                      nbr_weight_decay: str,
                      max_m: int,
                      center: bool = True,
                      variance_balance: bool = False,
                      verbose: bool = True):
    '''Computes the neighbour averaged feature matrices'''
    # Create neighbour matrices
    start_time = time.perf_counter()

    n_components = 20
    X_dense = convert2dense(adata.X)

    if verbose:
        # Show attributes of current cell-gene matrix
        print(f"Decay Type: {nbr_weight_decay}")
        print(f"Weights Object: {banksy_dict[nbr_weight_decay]}")
        # print(f'\nMean and Std of Cells matrix {round(X_dense.mean(),2)} | {round(X_dense.std(),2)}')

    if variance_balance:
        ## We need to balance the variance of the cell's expression
        ## With the variance of the neighbour expression matrix
        pca_own = PCA(n_components=n_components)
        # Zscore across the whole row (axis = 0)

        pca_own.fit_transform(np.nan_to_num(sp.stats.zscore(X_dense, axis=0), nan=0))
        sum_of_cell_pca_var = np.sum(np.square(pca_own.singular_values_))

        if verbose:
            print(f'\nSize of Own | Shape: {X_dense.shape}\nTop 3 entries of Cell Mat:')
            print(X_dense[:3, :3])
            print(f'\nVariance of top {n_components} PCs of cells\'own expression: {round(sum_of_cell_pca_var, 2)}')

    # m == 0, the Nbr matrix, before AGF
    nbr_matrices = {}
    nbr_mat_0 = banksy_dict[nbr_weight_decay]['weights'][0] @ X_dense
    nbr_matrices[0] = nbr_mat_0

    if verbose:
        print(f'\nNbr matrix | Mean: {round(nbr_mat_0.mean(), 2)} | Std: {round(nbr_mat_0.std(), 2)}')
        print(f'Size of Nbr | Shape: {nbr_mat_0.shape}\nTop 3 entries of Nbr Mat:\n')
        print(nbr_mat_0[:3, :3])

    # for m >= 1, AGF is implemented
    for m in range(1, max_m + 1):

        weights = banksy_dict[nbr_weight_decay]["weights"][m]
        weights = weights.copy()

        #weights_abs.data = np.absolute(weights_abs.data)
        weights_data = weights.data
        #nbr_avgs = weights_abs @ X_dense
        nbr_mat = np.zeros(adata.X.shape, )

        # for n in range(weights.indptr.shape[0] - 1):
        #     ind_temp = weights.indices[weights.indptr[n]:weights.indptr[n + 1]]
        #     weight_temp = weights.data[weights.indptr[n]:weights.indptr[n + 1]]
        #     zerod = X_dense[ind_temp, :] - nbr_avgs[n, :]
        #     nbr_mat[n, :] = np.absolute(np.expand_dims(weight_temp, axis=0) @ zerod)
        
        ### Edit: Update Sep 2024 to match Banksy R


        ## use function to avoid -> UnboundLocalError: local variable 'fscale_exp' referenced before assignment
        def fscale_exp (X_dense, ind_temp):
            fscaled_exp = X_dense[ind_temp,] - np.mean(X_dense[ind_temp,],
                                                      axis=0)  # raw expression - mean of expression of each cell in the n-cell neighborhood
            return fscaled_exp


        for n in range(weights.indptr.shape[0] - 1):
            #weights indices corresponds to cell index
            ind_temp = weights.indices[weights.indptr[n]:weights.indptr[n + 1]]

            if center:
                nbr_mat[n, :] = np.absolute(np.dot(weights_data[weights.indptr[n]:weights.indptr[n + 1]], fscale_exp(X_dense, ind_temp)))  # cell expression now contain AGF weights
            else:
                nbr_mat[n, :] = np.absolute(np.dot(weights_data[weights.indptr[n]:weights.indptr[n + 1]], X_dense[ind_temp,]))

        nbr_matrices[m] = nbr_mat
        gc.collect()

        if verbose:
            print(f'\nAGF matrix | Mean: {round(nbr_mat.mean(), 2)} | Std: {round(nbr_mat.std(), 2)}')
            print(f'Size of AGF mat (m = {m}) | Shape: {nbr_mat.shape}')
            print(f'Top entries of AGF:\n{nbr_mat[:3, :3]}')

    if variance_balance:

        for m in range(0, max_m + 1):
            # Balance variance for (neighbourhood / AGF) matrix
            pca_nbr = PCA(n_components=n_components)
            # Zscore across the whole row
            nbr_mat = deepcopy(nbr_matrices[m])
            print(f'\nBalancing (Nbr / AGF) matrix (m = {m}), Variance of Nbr_mat = {round(nbr_mat.var(), 3)}')
            pca_nbr.fit_transform(np.nan_to_num(sp.stats.zscore(nbr_mat, axis=0), nan=0))

            sum_of_nbr_pca_var = np.sum(np.square(pca_nbr.singular_values_))
            balance_factor = np.sqrt(sum_of_cell_pca_var / sum_of_nbr_pca_var)
            nbr_matrices[m] = balance_factor * nbr_mat

            if verbose:
                print(f'Performed Variance Balancing')
                print(f'Variance of top {n_components} PCs of nbrs\' expression {round(sum_of_nbr_pca_var, 2)}')
                print(f'Multiplied nbrs\' expression by balance factor: {round(balance_factor, 2)}')
                print(f'After, Variance of Nbr_mat = {round(nbr_matrices[m].var(), 2)}')

    gc.collect()
    print(f'Ran \'Create BANKSY Matrix\' in {round((time.perf_counter() - start_time) / 60, 2)} mins')
    return nbr_matrices


def create_mat_list(
        adata,
        nbr_matrices,
        max_m: int
):
    '''Auxiliary function to create a list of neighbouring matrices.
    Combines original expression matrix with neighbour matrices (mean and AGF)
    into a list of matrices.
    Also concatenates the matrices into an (unscaled) single matrix.'''

    mat_list = [adata.X]
    for m in range(max_m + 1):
        mat_list.append(nbr_matrices[m])

    # Also save the concatenated un-weighted data for visualization later
    if issparse(adata.X):
        concatenated = sparse.hstack(mat_list, )
    else:
        concatenated = np.concatenate(mat_list, axis=1, )

    return mat_list, concatenated


def plot_std_per_gene(st_dev_pergene, lambda_param, **kwargs):
    '''Plots the standard deviation per gene'''
    options = {'figsize': (8, 2),
               'width': 1,
               'color': 'slateblue'}
    options.update(kwargs)

    fig_title = f"Standard deviations for neighbourhood contribution = {lambda_param}"
    fig, ax = plt.subplots(figsize=options['figsize'])

    ax.bar(np.arange(len(st_dev_pergene)), st_dev_pergene,
           width=options['width'],
           color=options['color'],
           linewidth=0)

    ax.set_title(fig_title)


def convert2dense(X):
    '''Auxiliary function to convert sparse matrix to dense'''
    if isinstance(X, np.ndarray):
        return X
    if issparse(X) or isinstance(X, anndata._core.views.ArrayView):
        X = X.toarray()
    else:
        raise TypeError("sparse format not recognised")

    print('Check if X contains only finite (non-NAN) values')
    assert np.isfinite(X).all()

    return X
```

---

## umap_pca.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/umap_pca.html

**Examples:**

Example 1 (python):
```python
"""
This script contains the function to carry out dimensionality reduction on the banksy matrices via PCA and UMAP

Yifei May 2023
"""
from sklearn.decomposition import PCA
import umap
import anndata
import scipy.sparse as sparse
from scipy.sparse import csr_matrix, issparse
from banksy_utils.pca import plot_remaining_variance
from typing import List
import numpy as np

def pca_umap(banksy_dict: dict,
                  pca_dims: List[int] = [20,],
                  plt_remaining_var: bool = True,
                  add_umap: bool = False,
                  **kwargs) -> None:
    '''
    PCA_UMAP first applies dimensionality reduction via PCA,
    then applies UMAP to cluster the groups

    Args:
        banksy_dict (dict): The processing dictionary containing info about the banksy matrices
    
    Optional Arg:
        pca_dims (List of integers): A list of integers which the PCA will reduce to
    
    Variable Args (kwargs):
        figsize (tuple of integers): A tuple for adjusting figure size

    Returns: Plot of remaining variance 
    '''
    options = {
        'figsize': (8,3)
    }
    print(f'Current decay types: {list(banksy_dict.keys())}')

    for nbr_weight_decay in banksy_dict:
        
        for lambda_param in banksy_dict[nbr_weight_decay]:
            
            if isinstance(lambda_param, str):
                continue # skip weights matrices

            print(
                f"\nReducing dims of dataset in (Index = {nbr_weight_decay}, lambda = {lambda_param})\n"
                + "=" * 50 + "\n"
            )
            
            # Retrieve anndata object
            # -----------------------
            
            adata_temp = banksy_dict[nbr_weight_decay][lambda_param]["adata"]
            
            X = adata_temp.X.todense() if issparse(adata_temp.X) else adata_temp.X
            
            X[np.isnan(X)] = 0

            # Reduce dimensions by PCA and then UMAP
            # --------------------------------------
                
            for pca_dim in pca_dims:

                if isinstance(pca_dim, int):
                    # We manually specify the number of PCs
                    print(f"Setting the total number of PC = {pca_dim}")
                    pca = PCA(n_components=pca_dim)
                    reduced = pca.fit_transform(X)
                
                elif isinstance(pca_dim, float):
                    # Otherwise, we specify the number of cumulative variance that each PC should represent
                    print(f"Setting the total cumulative variance of PCs = {pca_dim}")
                    pca = PCA(n_components=pca_dim)
                    reduced = pca.fit_transform(X)

                #print(f'Noise Variance of PCA: {pca.noise_variance_}')
                #print(f'Variance of each PCs: {pca.explained_variance_ratio_}')
                print(
                    f"Original shape of matrix: {X.shape}"
                    f"\nReduced shape of matrix: {reduced.shape}\n" + "-" * 60 
                    + f"\nmin_value = {reduced.min()}, mean = {reduced.mean()}, max = {reduced.max()}\n"
                )

                adata_temp.obsm[f"reduced_pc_{pca_dim}"] = reduced
                
                # Plot variance contribution for each component (elbow plot)
                # ----------------------------------------------------------
                if plt_remaining_var:
                    plot_remaining_variance(
                        pca, 
                        figsize=options["figsize"], 
                        title=f"decay type = {nbr_weight_decay}, lambda = {lambda_param}"
                    )

                # UMAP
                # ----

                if add_umap:
                    print(f'Conducting UMAP and adding embeddings to adata.obsm["reduced_pc_{pca_dim}_umap"]')
                    reducer = umap.UMAP(transform_seed = 42)
                    umap_embedding = reducer.fit_transform(reduced)
                    print(f"UMAP embedding\n" + "-" * 60  + f"\nshape: {umap_embedding.shape}\n\n")

                    # save in AnnData object[obsm] attribute
                    # ------------------
                    adata_temp.obsm[f"reduced_pc_{pca_dim}_umap"] = umap_embedding                    
                    print(adata_temp.obsm)
```

Example 2 (python):
```python
"""
This script contains the function to carry out dimensionality reduction on the banksy matrices via PCA and UMAP

Yifei May 2023
"""
from sklearn.decomposition import PCA
import umap
import anndata
import scipy.sparse as sparse
from scipy.sparse import csr_matrix, issparse
from banksy_utils.pca import plot_remaining_variance
from typing import List
import numpy as np

def pca_umap(banksy_dict: dict,
                  pca_dims: List[int] = [20,],
                  plt_remaining_var: bool = True,
                  add_umap: bool = False,
                  **kwargs) -> None:
    '''
    PCA_UMAP first applies dimensionality reduction via PCA,
    then applies UMAP to cluster the groups

    Args:
        banksy_dict (dict): The processing dictionary containing info about the banksy matrices
    
    Optional Arg:
        pca_dims (List of integers): A list of integers which the PCA will reduce to
    
    Variable Args (kwargs):
        figsize (tuple of integers): A tuple for adjusting figure size

    Returns: Plot of remaining variance 
    '''
    options = {
        'figsize': (8,3)
    }
    print(f'Current decay types: {list(banksy_dict.keys())}')

    for nbr_weight_decay in banksy_dict:
        
        for lambda_param in banksy_dict[nbr_weight_decay]:
            
            if isinstance(lambda_param, str):
                continue # skip weights matrices

            print(
                f"\nReducing dims of dataset in (Index = {nbr_weight_decay}, lambda = {lambda_param})\n"
                + "=" * 50 + "\n"
            )
            
            # Retrieve anndata object
            # -----------------------
            
            adata_temp = banksy_dict[nbr_weight_decay][lambda_param]["adata"]
            
            X = adata_temp.X.todense() if issparse(adata_temp.X) else adata_temp.X
            
            X[np.isnan(X)] = 0

            # Reduce dimensions by PCA and then UMAP
            # --------------------------------------
                
            for pca_dim in pca_dims:

                if isinstance(pca_dim, int):
                    # We manually specify the number of PCs
                    print(f"Setting the total number of PC = {pca_dim}")
                    pca = PCA(n_components=pca_dim)
                    reduced = pca.fit_transform(X)
                
                elif isinstance(pca_dim, float):
                    # Otherwise, we specify the number of cumulative variance that each PC should represent
                    print(f"Setting the total cumulative variance of PCs = {pca_dim}")
                    pca = PCA(n_components=pca_dim)
                    reduced = pca.fit_transform(X)

                #print(f'Noise Variance of PCA: {pca.noise_variance_}')
                #print(f'Variance of each PCs: {pca.explained_variance_ratio_}')
                print(
                    f"Original shape of matrix: {X.shape}"
                    f"\nReduced shape of matrix: {reduced.shape}\n" + "-" * 60 
                    + f"\nmin_value = {reduced.min()}, mean = {reduced.mean()}, max = {reduced.max()}\n"
                )

                adata_temp.obsm[f"reduced_pc_{pca_dim}"] = reduced
                
                # Plot variance contribution for each component (elbow plot)
                # ----------------------------------------------------------
                if plt_remaining_var:
                    plot_remaining_variance(
                        pca, 
                        figsize=options["figsize"], 
                        title=f"decay type = {nbr_weight_decay}, lambda = {lambda_param}"
                    )

                # UMAP
                # ----

                if add_umap:
                    print(f'Conducting UMAP and adding embeddings to adata.obsm["reduced_pc_{pca_dim}_umap"]')
                    reducer = umap.UMAP(transform_seed = 42)
                    umap_embedding = reducer.fit_transform(reduced)
                    print(f"UMAP embedding\n" + "-" * 60  + f"\nshape: {umap_embedding.shape}\n\n")

                    # save in AnnData object[obsm] attribute
                    # ------------------
                    adata_temp.obsm[f"reduced_pc_{pca_dim}_umap"] = umap_embedding                    
                    print(adata_temp.obsm)
```

---

## pca.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/pca.html

**Examples:**

Example 1 (python):
```python
"""
Function to compute noise-equivalent singular value 
for selection of number of PCs, as described in (Moffit et. al. 2018)

Also, functions to plot variance contributions and singular values

Nigel 4 mar 2021
"""

import numpy as np
from sklearn.decomposition import PCA

from banksy_utils.time_utils import timer

from typing import Tuple, List, Union

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


@timer
def noise_equiv_singular_value(data: np.ndarray,
                               num_permutations: int = 50,
                               average_type: str = "mean",
                               verbose: bool = True,
                               ) -> Tuple[float, np.ndarray]:
    """
    get the noise-equivalent maximum singular value of a data matrix
    Each column will be seperately randomly permuted and singular values computed
    """
    assert data.ndim == 2, f"Data has {data.ndim} dimensions, should have 2"

    n_rows, ncols = data.shape

    # set up random number generator for permuting columns
    rng = np.random.default_rng()

    # shuffle columns (n times) and compute highest singular value
    # ------------------------------------------------------------

    all_singular_values = np.zeros((num_permutations,))

    for n in range(num_permutations):

        temp = data.copy()

        # permute each row seperately
        for col in range(ncols):
            temp[:, col] = rng.permutation(temp[:, col])

        all_singular_values[n] = PCA(n_components=1).fit(temp).singular_values_[0]

    if verbose:
        print(f"List of all permuted top "
              f"singular values:\n{all_singular_values}\n")

    # Average the singular values
    # ---------------------------

    if average_type == "mean":
        return np.mean(all_singular_values), all_singular_values

    elif average_type == "median":
        return np.median(all_singular_values), all_singular_values

    else:
        raise ValueError(
            "Average type not recognised. Should be 'mean' or 'median'."
        )


def plot_singular_values(pca: PCA,
                         noise_highest_sv: Union[float, np.ndarray] = None,
                         title: str = None,
                         figsize: Tuple[int, int] = (6, 3),
                         ax=None,
                         ) -> None:
    """
    Plot variance contribution for each component (elbow plot)
    :param pca: PCA object from scikit-learn (Must already be fit to data)
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    singular_values = pca.singular_values_
    num_pcs = len(singular_values)
    pcs = np.arange(1, num_pcs + 1)

    ax.plot(pcs, singular_values, color='royalblue', marker='o')

    if noise_highest_sv is not None:

        if isinstance(noise_highest_sv, float):

            ax.hlines(y=noise_highest_sv,
                      xmin=0, xmax=num_pcs + 1,
                      linewidth=1, color='r')

        elif isinstance(noise_highest_sv, np.ndarray):

            mean_sv = np.mean(noise_highest_sv)
            std_sv = np.std(noise_highest_sv)

            ax.hlines(y=mean_sv,
                      xmin=0, xmax=num_pcs + 1,
                      linewidth=std_sv * 2, color='r', alpha=0.2)
            ax.hlines(y=mean_sv,
                      xmin=0, xmax=num_pcs + 1,
                      linewidth=0.2, color='firebrick')

    ax.set_xticks(pcs)
    ax.set_xticklabels(pcs)
    ax.set_xlabel("number of components")
    ax.set_ylabel("singular values")
    if title is not None:
        ax.set_title(title)


def plot_remaining_variance(pca: PCA,
                            title: str = None,
                            figsize: Tuple[int, int] = (6, 3),
                            ax=None,
                            ) -> None:
    """
    Plot variance contribution for each component (elbow plot)
    :param pca: PCA object from scikit-learn (Must already be fit to data)
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    remaining_variance = 1 - np.cumsum(pca.explained_variance_ratio_)
    components = np.arange(1, len(remaining_variance) + 1)
    ax.plot(components, remaining_variance,
            color='forestgreen', marker='o')

    ax.set_xticks(components)
    ax.set_xticklabels(components)
    ax.set_xlabel("number of components")
    ax.set_ylabel("remaining variance")
    if title is not None:
        ax.set_title(title)
```

Example 2 (python):
```python
"""
Function to compute noise-equivalent singular value 
for selection of number of PCs, as described in (Moffit et. al. 2018)

Also, functions to plot variance contributions and singular values

Nigel 4 mar 2021
"""

import numpy as np
from sklearn.decomposition import PCA

from banksy_utils.time_utils import timer

from typing import Tuple, List, Union

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


@timer
def noise_equiv_singular_value(data: np.ndarray,
                               num_permutations: int = 50,
                               average_type: str = "mean",
                               verbose: bool = True,
                               ) -> Tuple[float, np.ndarray]:
    """
    get the noise-equivalent maximum singular value of a data matrix
    Each column will be seperately randomly permuted and singular values computed
    """
    assert data.ndim == 2, f"Data has {data.ndim} dimensions, should have 2"

    n_rows, ncols = data.shape

    # set up random number generator for permuting columns
    rng = np.random.default_rng()

    # shuffle columns (n times) and compute highest singular value
    # ------------------------------------------------------------

    all_singular_values = np.zeros((num_permutations,))

    for n in range(num_permutations):

        temp = data.copy()

        # permute each row seperately
        for col in range(ncols):
            temp[:, col] = rng.permutation(temp[:, col])

        all_singular_values[n] = PCA(n_components=1).fit(temp).singular_values_[0]

    if verbose:
        print(f"List of all permuted top "
              f"singular values:\n{all_singular_values}\n")

    # Average the singular values
    # ---------------------------

    if average_type == "mean":
        return np.mean(all_singular_values), all_singular_values

    elif average_type == "median":
        return np.median(all_singular_values), all_singular_values

    else:
        raise ValueError(
            "Average type not recognised. Should be 'mean' or 'median'."
        )


def plot_singular_values(pca: PCA,
                         noise_highest_sv: Union[float, np.ndarray] = None,
                         title: str = None,
                         figsize: Tuple[int, int] = (6, 3),
                         ax=None,
                         ) -> None:
    """
    Plot variance contribution for each component (elbow plot)
    :param pca: PCA object from scikit-learn (Must already be fit to data)
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    singular_values = pca.singular_values_
    num_pcs = len(singular_values)
    pcs = np.arange(1, num_pcs + 1)

    ax.plot(pcs, singular_values, color='royalblue', marker='o')

    if noise_highest_sv is not None:

        if isinstance(noise_highest_sv, float):

            ax.hlines(y=noise_highest_sv,
                      xmin=0, xmax=num_pcs + 1,
                      linewidth=1, color='r')

        elif isinstance(noise_highest_sv, np.ndarray):

            mean_sv = np.mean(noise_highest_sv)
            std_sv = np.std(noise_highest_sv)

            ax.hlines(y=mean_sv,
                      xmin=0, xmax=num_pcs + 1,
                      linewidth=std_sv * 2, color='r', alpha=0.2)
            ax.hlines(y=mean_sv,
                      xmin=0, xmax=num_pcs + 1,
                      linewidth=0.2, color='firebrick')

    ax.set_xticks(pcs)
    ax.set_xticklabels(pcs)
    ax.set_xlabel("number of components")
    ax.set_ylabel("singular values")
    if title is not None:
        ax.set_title(title)


def plot_remaining_variance(pca: PCA,
                            title: str = None,
                            figsize: Tuple[int, int] = (6, 3),
                            ax=None,
                            ) -> None:
    """
    Plot variance contribution for each component (elbow plot)
    :param pca: PCA object from scikit-learn (Must already be fit to data)
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    remaining_variance = 1 - np.cumsum(pca.explained_variance_ratio_)
    components = np.arange(1, len(remaining_variance) + 1)
    ax.plot(components, remaining_variance,
            color='forestgreen', marker='o')

    ax.set_xticks(components)
    ax.set_xticklabels(components)
    ax.set_xlabel("number of components")
    ax.set_ylabel("remaining variance")
    if title is not None:
        ax.set_title(title)
```

---

## refine_clusters.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/refine_clusters.html

**Examples:**

Example 1 (python):
```python
import anndata
import numpy as np
import pandas as pd

from sklearn.metrics import adjusted_rand_score
from sklearn.neighbors import NearestNeighbors
import scipy.sparse as sp

from banksy.labels import Label
from banksy_utils.color_lists import spagcn_color
import matplotlib.ticker as ticker
import matplotlib.pyplot as plt
import copy
import os, time, gc


def refine_clusters(adata: anndata.AnnData,
                    results_df: pd.DataFrame,
                    coord_keys: tuple,
                    color_list: list = spagcn_color,
                    savefig: bool = False,
                    output_folder: str = "",
                    refine_method: str = "once",
                    refine_iterations: int = 1,
                    annotation_key: str = "manual_annotations",
                    num_neigh: int = 6,
                    verbose: bool = False
                    ) -> pd.DataFrame:
    '''
    Function to refine predicted labels based on nearest neighbours

    Args:
        adata (AnnData): Original anndata object

        results_df (pd.DataFrame): DataFrame object containing the results from BANKSY

    Optional Args: 
        color_list (list); default = spagcn : List in which colors are used to plot the figures. 

        refine_method ("auto" | "once" | "iter_num" ): 
                To refine clusters once only or iteratively refine multiple times
                If "auto" is specified, the refinement procedure completes iteratively 
                    until only 0.5% of the nodes are changed.

                If "iter_num" is specified, specify the 'refine_iterations' parameter

        num_neigh (int) : Number of nearest-neighbours the refinement is conducted over

        savefig (bool): To save figure in folder or not.

        annotation_key (str): The key in whicb the ground truth annotations are accessed under 
                adata.obs[annotation_key],

                If no ground truth is present, then set annotation_key = None

    '''

    start_time = time.perf_counter()

    if annotation_key:
        annotations = adata.obs[annotation_key].cat.codes.tolist()
    else:
        annotations = None

    refined_ari_results, total_entropy_dict = {}, {}

    for params_name in results_df.index:
        adata_temp = results_df.loc[params_name, 'adata']
        raw_labels = results_df.loc[params_name, 'labels']
        num_clusters = results_df.loc[params_name, 'num_labels']
        lambda_p = results_df.loc[params_name, "lambda_param"]

        if annotation_key:
            ari_temp = results_df.loc[params_name, "ari"]

        if isinstance(raw_labels, Label):
            raw_labels = raw_labels.dense

        if coord_keys[2] not in adata_temp.obsm_keys():
            adata_temp.obsm[coord_keys[2]] = pd.concat([adata.obs[coord_keys[0]], adata.obs[coord_keys[1]]],
                                                       axis=1).to_numpy()

        # Refine Clusters
        refined_list = raw_labels[:]

        if refine_method.__eq__("auto"):
            total_entropy, num_iter = 1.0, 1
            # We keep on refining until only 1.0% of the nodes are swapped
            if verbose:
                print(f'Auto Refine')
            while ((total_entropy * 100 > 5) and (num_iter < 20)):
                refined_list, refined_ari, total_entropy = refine_once(adata_temp,
                                                                       refined_list,
                                                                       annotations,
                                                                       coord_keys,
                                                                       num_neigh)
                if verbose:
                    print(f'Refined iteration: {num_iter} | Total Entropy: {round(total_entropy, 2)}')
                num_iter += 1

        elif refine_method.__eq__("once"):
            print(f'Refine only once')
            refined_list, refined_ari, total_entropy = refine_once(adata_temp,
                                                                   refined_list,
                                                                   annotations,
                                                                   coord_keys,
                                                                   num_neigh)
            print(f'Refined once | Total Entropy: {round(total_entropy, 2)}')

        elif refine_method.__eq__("num_iter"):
            # Refine a specifed number of iterations  
            print(f'Refine {refine_iterations} times')
            for i in range(refine_iterations):
                refined_list, refined_ari, total_entropy = refine_once(adata_temp,
                                                                       refined_list,
                                                                       annotations,
                                                                       coord_keys,
                                                                       num_neigh)

                if verbose:
                    print(f'Refined iteration: {i} | Total Entropy: {round(total_entropy, 2)}')

        else:
            print("No valid refine type specified! {\"auto\", \"once\", \"num_iter\"}")
            return results_df

        if annotation_key:
            refined_ari_results[params_name] = refined_ari
            raw_ari = f'\nARI = {round(ari_temp, 2)}'
            refined_ari = f'\nRefined ARI = {round(refined_ari, 2)}'

        total_entropy_dict[params_name] = total_entropy / np.log(num_clusters)

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8), constrained_layout=True)
        # fig = plt.figure(figsize=main_figsize, constrained_layout=True)
        grid = fig.add_gridspec()
        raw_clusters, refined_clusters = [], []

        for i in raw_labels:
            raw_clusters.append(color_list[i])

        if annotation_key:
            title1 = f'λ = {round(lambda_p, 2)}' + raw_ari
            title2 = f'λ = {round(lambda_p, 2)}' + refined_ari
        else:
            title1 = f'λ = {round(lambda_p, 2)}'
            title2 = f'λ = {round(lambda_p, 2)}'

        subplot_sc(ax1,
                   adata_temp,
                   coord_keys,
                   raw_clusters,
                   num_clusters,
                   title1)

        for i in refined_list:
            refined_clusters.append(color_list[i])

        subplot_sc(ax2,
                   adata_temp,
                   coord_keys,
                   refined_clusters,
                   num_clusters,
                   title2)

        if savefig:
            print(f'{params_name} saved refined plot at {output_folder}')
            save_name = os.path.join(output_folder, str(params_name) + '.png')
            fig.savefig(save_name, format='png', dpi=108)

    if annotation_key:
        results_df["refined_ari"] = refined_ari_results

    results_df["total_Entropy_normalized"] = total_entropy_dict
    gc.collect()
    print(f'Time taken for refinement = {round((time.perf_counter() - start_time) / 60, 2)} min')
    return results_df


def subplot_sc(ax: plt.Axes,
               adata_temp: anndata.AnnData,
               coord_keys: tuple,
               clusters_colormap: list,
               num_clusters: int,
               title: str) -> None:
    ax.scatter(adata_temp.obs[coord_keys[0]],
               adata_temp.obs[coord_keys[1]],
               c=clusters_colormap,
               vmin=0, vmax=num_clusters - 1,
               s=50, alpha=1.0)

    ax.set_aspect('equal', 'datalim')
    ax.set_title(title, fontsize=20, fontweight="bold", )
    ax.axes.invert_yaxis()

    # Turn of ticks and frame
    ax.set(frame_on=False)
    ax.xaxis.set_major_locator(ticker.NullLocator())
    ax.yaxis.set_major_locator(ticker.NullLocator())


def refine_once(adata_temp: anndata.AnnData,
                raw_labels: list,
                truth_labels: list,
                coord_keys: tuple,
                num_neigh: int = 6,
                threshold_percentile: int = None):
    '''Refined clusters with respect to their mean neighbourhood labels,
    if more than 50% of a node's neighbours is of the same label, 
    we swap this node's label with theirs'''

    refined_list = copy.deepcopy(raw_labels)
    nbrs = NearestNeighbors(algorithm='ball_tree').fit(adata_temp.obsm[coord_keys[2]])
    csr_mat = nbrs.kneighbors_graph(n_neighbors=num_neigh, mode='distance')

    if threshold_percentile:
        # if a 'threshold_percentile' is set,
        # cut off edges that are longer than the threshold_percentile
        nnz_inds = csr_mat.nonzero()
        threshold = np.quantile(csr_mat.data, threshold_percentile)
        keep = np.where(csr_mat.data < threshold)[0]
        n_keep = len(keep)
        csr_mat = sp.csr_matrix((np.ones(n_keep), (nnz_inds[0][keep], nnz_inds[1][keep])), shape=csr_mat.shape)

    indptr = csr_mat.indptr
    num_nodes = len(indptr) - 1

    num_nodes_swapped = 0
    total_entropy = 0

    for i in range(num_nodes):
        nbrs = csr_mat[i]
        nbrs_len = len(nbrs.indices)

        if nbrs_len == 0:
            # If node has no neighbours, we skip refinement process
            continue

        current_label = raw_labels[i]  # Node's current label
        nbr_labels = [current_label]

        for n in nbrs.indices:
            # Constructs list of the neighbourhood's labels
            nbr_labels.append(raw_labels[n])

        # Count the number of unqiue labels
        unique, counts = np.unique(nbr_labels, return_counts=True)
        max_counts = np.max(counts)
        res = unique[np.argmax(counts)]  # Majority of neighourhood expression

        # Threshold count for refinement process
        threshold_count = (nbrs_len // 2) + 1
        if (res != current_label) and (max_counts >= threshold_count):
            num_nodes_swapped += 1
            refined_list[i] = res

        # Calculate the (local) neighbourhood's Entropy
        local_entropy = entropy(counts)
        total_entropy += local_entropy

    refined_ari = adjusted_rand_score(refined_list, truth_labels) if truth_labels else -1

    swapped_ratio = num_nodes_swapped / num_nodes
    total_entropy /= num_nodes

    print(f'\nNumber of nodes swapped {num_nodes_swapped} | ratio: {round(swapped_ratio, 3)}')
    print(f'Total Entropy: {round(total_entropy, 2)}')

    return refined_list, refined_ari, total_entropy


def entropy(counts: list) -> float:
    '''Takes a list of labels and outputs the cross Entropy'''
    total_count = np.sum(counts)
    p = counts / total_count
    return np.sum(-p * np.log(p))
```

Example 2 (python):
```python
import anndata
import numpy as np
import pandas as pd

from sklearn.metrics import adjusted_rand_score
from sklearn.neighbors import NearestNeighbors
import scipy.sparse as sp

from banksy.labels import Label
from banksy_utils.color_lists import spagcn_color
import matplotlib.ticker as ticker
import matplotlib.pyplot as plt
import copy
import os, time, gc


def refine_clusters(adata: anndata.AnnData,
                    results_df: pd.DataFrame,
                    coord_keys: tuple,
                    color_list: list = spagcn_color,
                    savefig: bool = False,
                    output_folder: str = "",
                    refine_method: str = "once",
                    refine_iterations: int = 1,
                    annotation_key: str = "manual_annotations",
                    num_neigh: int = 6,
                    verbose: bool = False
                    ) -> pd.DataFrame:
    '''
    Function to refine predicted labels based on nearest neighbours

    Args:
        adata (AnnData): Original anndata object

        results_df (pd.DataFrame): DataFrame object containing the results from BANKSY

    Optional Args: 
        color_list (list); default = spagcn : List in which colors are used to plot the figures. 

        refine_method ("auto" | "once" | "iter_num" ): 
                To refine clusters once only or iteratively refine multiple times
                If "auto" is specified, the refinement procedure completes iteratively 
                    until only 0.5% of the nodes are changed.

                If "iter_num" is specified, specify the 'refine_iterations' parameter

        num_neigh (int) : Number of nearest-neighbours the refinement is conducted over

        savefig (bool): To save figure in folder or not.

        annotation_key (str): The key in whicb the ground truth annotations are accessed under 
                adata.obs[annotation_key],

                If no ground truth is present, then set annotation_key = None

    '''

    start_time = time.perf_counter()

    if annotation_key:
        annotations = adata.obs[annotation_key].cat.codes.tolist()
    else:
        annotations = None

    refined_ari_results, total_entropy_dict = {}, {}

    for params_name in results_df.index:
        adata_temp = results_df.loc[params_name, 'adata']
        raw_labels = results_df.loc[params_name, 'labels']
        num_clusters = results_df.loc[params_name, 'num_labels']
        lambda_p = results_df.loc[params_name, "lambda_param"]

        if annotation_key:
            ari_temp = results_df.loc[params_name, "ari"]

        if isinstance(raw_labels, Label):
            raw_labels = raw_labels.dense

        if coord_keys[2] not in adata_temp.obsm_keys():
            adata_temp.obsm[coord_keys[2]] = pd.concat([adata.obs[coord_keys[0]], adata.obs[coord_keys[1]]],
                                                       axis=1).to_numpy()

        # Refine Clusters
        refined_list = raw_labels[:]

        if refine_method.__eq__("auto"):
            total_entropy, num_iter = 1.0, 1
            # We keep on refining until only 1.0% of the nodes are swapped
            if verbose:
                print(f'Auto Refine')
            while ((total_entropy * 100 > 5) and (num_iter < 20)):
                refined_list, refined_ari, total_entropy = refine_once(adata_temp,
                                                                       refined_list,
                                                                       annotations,
                                                                       coord_keys,
                                                                       num_neigh)
                if verbose:
                    print(f'Refined iteration: {num_iter} | Total Entropy: {round(total_entropy, 2)}')
                num_iter += 1

        elif refine_method.__eq__("once"):
            print(f'Refine only once')
            refined_list, refined_ari, total_entropy = refine_once(adata_temp,
                                                                   refined_list,
                                                                   annotations,
                                                                   coord_keys,
                                                                   num_neigh)
            print(f'Refined once | Total Entropy: {round(total_entropy, 2)}')

        elif refine_method.__eq__("num_iter"):
            # Refine a specifed number of iterations  
            print(f'Refine {refine_iterations} times')
            for i in range(refine_iterations):
                refined_list, refined_ari, total_entropy = refine_once(adata_temp,
                                                                       refined_list,
                                                                       annotations,
                                                                       coord_keys,
                                                                       num_neigh)

                if verbose:
                    print(f'Refined iteration: {i} | Total Entropy: {round(total_entropy, 2)}')

        else:
            print("No valid refine type specified! {\"auto\", \"once\", \"num_iter\"}")
            return results_df

        if annotation_key:
            refined_ari_results[params_name] = refined_ari
            raw_ari = f'\nARI = {round(ari_temp, 2)}'
            refined_ari = f'\nRefined ARI = {round(refined_ari, 2)}'

        total_entropy_dict[params_name] = total_entropy / np.log(num_clusters)

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8), constrained_layout=True)
        # fig = plt.figure(figsize=main_figsize, constrained_layout=True)
        grid = fig.add_gridspec()
        raw_clusters, refined_clusters = [], []

        for i in raw_labels:
            raw_clusters.append(color_list[i])

        if annotation_key:
            title1 = f'λ = {round(lambda_p, 2)}' + raw_ari
            title2 = f'λ = {round(lambda_p, 2)}' + refined_ari
        else:
            title1 = f'λ = {round(lambda_p, 2)}'
            title2 = f'λ = {round(lambda_p, 2)}'

        subplot_sc(ax1,
                   adata_temp,
                   coord_keys,
                   raw_clusters,
                   num_clusters,
                   title1)

        for i in refined_list:
            refined_clusters.append(color_list[i])

        subplot_sc(ax2,
                   adata_temp,
                   coord_keys,
                   refined_clusters,
                   num_clusters,
                   title2)

        if savefig:
            print(f'{params_name} saved refined plot at {output_folder}')
            save_name = os.path.join(output_folder, str(params_name) + '.png')
            fig.savefig(save_name, format='png', dpi=108)

    if annotation_key:
        results_df["refined_ari"] = refined_ari_results

    results_df["total_Entropy_normalized"] = total_entropy_dict
    gc.collect()
    print(f'Time taken for refinement = {round((time.perf_counter() - start_time) / 60, 2)} min')
    return results_df


def subplot_sc(ax: plt.Axes,
               adata_temp: anndata.AnnData,
               coord_keys: tuple,
               clusters_colormap: list,
               num_clusters: int,
               title: str) -> None:
    ax.scatter(adata_temp.obs[coord_keys[0]],
               adata_temp.obs[coord_keys[1]],
               c=clusters_colormap,
               vmin=0, vmax=num_clusters - 1,
               s=50, alpha=1.0)

    ax.set_aspect('equal', 'datalim')
    ax.set_title(title, fontsize=20, fontweight="bold", )
    ax.axes.invert_yaxis()

    # Turn of ticks and frame
    ax.set(frame_on=False)
    ax.xaxis.set_major_locator(ticker.NullLocator())
    ax.yaxis.set_major_locator(ticker.NullLocator())


def refine_once(adata_temp: anndata.AnnData,
                raw_labels: list,
                truth_labels: list,
                coord_keys: tuple,
                num_neigh: int = 6,
                threshold_percentile: int = None):
    '''Refined clusters with respect to their mean neighbourhood labels,
    if more than 50% of a node's neighbours is of the same label, 
    we swap this node's label with theirs'''

    refined_list = copy.deepcopy(raw_labels)
    nbrs = NearestNeighbors(algorithm='ball_tree').fit(adata_temp.obsm[coord_keys[2]])
    csr_mat = nbrs.kneighbors_graph(n_neighbors=num_neigh, mode='distance')

    if threshold_percentile:
        # if a 'threshold_percentile' is set,
        # cut off edges that are longer than the threshold_percentile
        nnz_inds = csr_mat.nonzero()
        threshold = np.quantile(csr_mat.data, threshold_percentile)
        keep = np.where(csr_mat.data < threshold)[0]
        n_keep = len(keep)
        csr_mat = sp.csr_matrix((np.ones(n_keep), (nnz_inds[0][keep], nnz_inds[1][keep])), shape=csr_mat.shape)

    indptr = csr_mat.indptr
    num_nodes = len(indptr) - 1

    num_nodes_swapped = 0
    total_entropy = 0

    for i in range(num_nodes):
        nbrs = csr_mat[i]
        nbrs_len = len(nbrs.indices)

        if nbrs_len == 0:
            # If node has no neighbours, we skip refinement process
            continue

        current_label = raw_labels[i]  # Node's current label
        nbr_labels = [current_label]

        for n in nbrs.indices:
            # Constructs list of the neighbourhood's labels
            nbr_labels.append(raw_labels[n])

        # Count the number of unqiue labels
        unique, counts = np.unique(nbr_labels, return_counts=True)
        max_counts = np.max(counts)
        res = unique[np.argmax(counts)]  # Majority of neighourhood expression

        # Threshold count for refinement process
        threshold_count = (nbrs_len // 2) + 1
        if (res != current_label) and (max_counts >= threshold_count):
            num_nodes_swapped += 1
            refined_list[i] = res

        # Calculate the (local) neighbourhood's Entropy
        local_entropy = entropy(counts)
        total_entropy += local_entropy

    refined_ari = adjusted_rand_score(refined_list, truth_labels) if truth_labels else -1

    swapped_ratio = num_nodes_swapped / num_nodes
    total_entropy /= num_nodes

    print(f'\nNumber of nodes swapped {num_nodes_swapped} | ratio: {round(swapped_ratio, 3)}')
    print(f'Total Entropy: {round(total_entropy, 2)}')

    return refined_list, refined_ari, total_entropy


def entropy(counts: list) -> float:
    '''Takes a list of labels and outputs the cross Entropy'''
    total_count = np.sum(counts)
    p = counts / total_count
    return np.sum(-p * np.log(p))
```

---

## umap_pca_2.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/umap_pca_2.html

**Examples:**

Example 1 (python):
```python
"""
This script contains the function to carry out dimensionality reduction on the banksy matrices via PCA and UMAP

This has been modified to allow pca_umap to be run directly on single anndata objects instead of on the dictionary.
Use function pca_umap for dictionary format and pca_umap_adata for adata format.

needs to be tested further.

Yifei May 2023
modified by Nigel 7 Nov 2024
"""
from sklearn.decomposition import PCA
import umap
import anndata
import scipy.sparse as sparse
from scipy.sparse import csr_matrix, issparse
from banksy_utils.pca import plot_remaining_variance
from typing import List, Union
import numpy as np

def pca_umap(banksy_dict: dict,
             pca_dims: List[int] = [20,],
             plt_remaining_var: bool = True,
             add_umap: bool = False,
             **kwargs) -> None:
    '''
    Applies pca_umap to all adata objects in the banksy_dict

    Args:
        banksy_dict (dict): The processing dictionary containing info about the banksy matrices
    
    Optional Arg:
        pca_dims (List of integers): A list of integers which the PCA will reduce to
    
    Variable Args (kwargs):
        figsize (tuple of integers): A tuple for adjusting figure size

    Returns: Plot of remaining variance 
    '''
    
    options = {
        'figsize': (8,3)
    }
    print(f'Current decay types: {list(banksy_dict.keys())}')

    for nbr_weight_decay in banksy_dict:
        
        for lambda_param in banksy_dict[nbr_weight_decay]:
            
            if isinstance(lambda_param, str):
                continue # skip weights matrices

            print(
                f"\nReducing dims of dataset in (Index = {nbr_weight_decay}, lambda = {lambda_param})\n"
                + "=" * 50 + "\n"
            )
            
            # Retrieve anndata object
            # -----------------------
            
            adata_temp = banksy_dict[nbr_weight_decay][lambda_param]["adata"]
            
            param_str = f"(decay type = {nbr_weight_decay}, lambda = {lambda_param})"
            
            pca_umap_adata(adata_temp, pca_dims, plt_remaining_var, add_umap, options=options, param_str=param_str)

def pca_umap_adata(adata: anndata.AnnData,
                   pca_dims: List[int] = [20,],
                   plt_remaining_var: bool = True,
                   add_umap: bool = False,
                   options: dict = {'figsize': (8,3)},
                   param_str: str = "",
                   **kwargs) -> None:
    '''
    PCA_UMAP first applies dimensionality reduction via PCA,
    then applies UMAP to cluster the groups

    Args:
        banksy_dict (dict): The processing dictionary containing info about the banksy matrices
    
    Optional Arg:
        pca_dims (List of integers): A list of integers which the PCA will reduce to
    
    Variable Args (kwargs):
        figsize (tuple of integers): A tuple for adjusting figure size

    Returns: Plot of remaining variance 
    '''
    
    X = adata.X.todense() if issparse(adata.X) else adata.X
    
    X[np.isnan(X)] = 0

    # Reduce dimensions by PCA and then UMAP
    # --------------------------------------
                     
    if isinstance(pca_dims, int):
        pca_dims = [pca_dims,]
      
    for pca_dim in pca_dims:

        if isinstance(pca_dim, int):
            # We manually specify the number of PCs
            print(f"Setting the total number of PC = {pca_dim}")
            pca = PCA(n_components=pca_dim)
            reduced = pca.fit_transform(X)
        
        elif isinstance(pca_dim, float):
            # Otherwise, we specify the number of cumulative variance that each PC should represent
            print(f"Setting the total cumulative variance of PCs = {pca_dim}")
            pca = PCA(n_components=pca_dim)
            reduced = pca.fit_transform(X)

        #print(f'Noise Variance of PCA: {pca.noise_variance_}')
        #print(f'Variance of each PCs: {pca.explained_variance_ratio_}')
        print(
            f"Original shape of matrix: {X.shape}"
            f"\nReduced shape of matrix: {reduced.shape}\n" + "-" * 60 
            + f"\nmin_value = {reduced.min()}, mean = {reduced.mean()}, max = {reduced.max()}\n"
        )

        adata.obsm[f"reduced_pc_{pca_dim} {param_str}"] = reduced
        
        # Plot variance contribution for each component (elbow plot)
        # ----------------------------------------------------------
        if plt_remaining_var:
            plot_remaining_variance(
                pca, 
                figsize=options["figsize"], 
                title=f"remaining variance {param_str}"
            )

        # UMAP
        # ----

        if add_umap:
            print(f'Conducting UMAP and adding embeddings to adata.obsm["reduced_pc_{pca_dim}_umap"]')
            reducer = umap.UMAP(transform_seed = 42)
            umap_embedding = reducer.fit_transform(reduced)
            print(f"UMAP embedding\n" + "-" * 60  + f"\nshape: {umap_embedding.shape}\n\n")

            # save in AnnData object[obsm] attribute
            # ------------------
            adata.obsm[f"reduced_pc_{pca_dim}_umap {param_str}"] = umap_embedding                    
            print(adata.obsm)
```

Example 2 (python):
```python
"""
This script contains the function to carry out dimensionality reduction on the banksy matrices via PCA and UMAP

This has been modified to allow pca_umap to be run directly on single anndata objects instead of on the dictionary.
Use function pca_umap for dictionary format and pca_umap_adata for adata format.

needs to be tested further.

Yifei May 2023
modified by Nigel 7 Nov 2024
"""
from sklearn.decomposition import PCA
import umap
import anndata
import scipy.sparse as sparse
from scipy.sparse import csr_matrix, issparse
from banksy_utils.pca import plot_remaining_variance
from typing import List, Union
import numpy as np

def pca_umap(banksy_dict: dict,
             pca_dims: List[int] = [20,],
             plt_remaining_var: bool = True,
             add_umap: bool = False,
             **kwargs) -> None:
    '''
    Applies pca_umap to all adata objects in the banksy_dict

    Args:
        banksy_dict (dict): The processing dictionary containing info about the banksy matrices
    
    Optional Arg:
        pca_dims (List of integers): A list of integers which the PCA will reduce to
    
    Variable Args (kwargs):
        figsize (tuple of integers): A tuple for adjusting figure size

    Returns: Plot of remaining variance 
    '''
    
    options = {
        'figsize': (8,3)
    }
    print(f'Current decay types: {list(banksy_dict.keys())}')

    for nbr_weight_decay in banksy_dict:
        
        for lambda_param in banksy_dict[nbr_weight_decay]:
            
            if isinstance(lambda_param, str):
                continue # skip weights matrices

            print(
                f"\nReducing dims of dataset in (Index = {nbr_weight_decay}, lambda = {lambda_param})\n"
                + "=" * 50 + "\n"
            )
            
            # Retrieve anndata object
            # -----------------------
            
            adata_temp = banksy_dict[nbr_weight_decay][lambda_param]["adata"]
            
            param_str = f"(decay type = {nbr_weight_decay}, lambda = {lambda_param})"
            
            pca_umap_adata(adata_temp, pca_dims, plt_remaining_var, add_umap, options=options, param_str=param_str)

def pca_umap_adata(adata: anndata.AnnData,
                   pca_dims: List[int] = [20,],
                   plt_remaining_var: bool = True,
                   add_umap: bool = False,
                   options: dict = {'figsize': (8,3)},
                   param_str: str = "",
                   **kwargs) -> None:
    '''
    PCA_UMAP first applies dimensionality reduction via PCA,
    then applies UMAP to cluster the groups

    Args:
        banksy_dict (dict): The processing dictionary containing info about the banksy matrices
    
    Optional Arg:
        pca_dims (List of integers): A list of integers which the PCA will reduce to
    
    Variable Args (kwargs):
        figsize (tuple of integers): A tuple for adjusting figure size

    Returns: Plot of remaining variance 
    '''
    
    X = adata.X.todense() if issparse(adata.X) else adata.X
    
    X[np.isnan(X)] = 0

    # Reduce dimensions by PCA and then UMAP
    # --------------------------------------
                     
    if isinstance(pca_dims, int):
        pca_dims = [pca_dims,]
      
    for pca_dim in pca_dims:

        if isinstance(pca_dim, int):
            # We manually specify the number of PCs
            print(f"Setting the total number of PC = {pca_dim}")
            pca = PCA(n_components=pca_dim)
            reduced = pca.fit_transform(X)
        
        elif isinstance(pca_dim, float):
            # Otherwise, we specify the number of cumulative variance that each PC should represent
            print(f"Setting the total cumulative variance of PCs = {pca_dim}")
            pca = PCA(n_components=pca_dim)
            reduced = pca.fit_transform(X)

        #print(f'Noise Variance of PCA: {pca.noise_variance_}')
        #print(f'Variance of each PCs: {pca.explained_variance_ratio_}')
        print(
            f"Original shape of matrix: {X.shape}"
            f"\nReduced shape of matrix: {reduced.shape}\n" + "-" * 60 
            + f"\nmin_value = {reduced.min()}, mean = {reduced.mean()}, max = {reduced.max()}\n"
        )

        adata.obsm[f"reduced_pc_{pca_dim} {param_str}"] = reduced
        
        # Plot variance contribution for each component (elbow plot)
        # ----------------------------------------------------------
        if plt_remaining_var:
            plot_remaining_variance(
                pca, 
                figsize=options["figsize"], 
                title=f"remaining variance {param_str}"
            )

        # UMAP
        # ----

        if add_umap:
            print(f'Conducting UMAP and adding embeddings to adata.obsm["reduced_pc_{pca_dim}_umap"]')
            reducer = umap.UMAP(transform_seed = 42)
            umap_embedding = reducer.fit_transform(reduced)
            print(f"UMAP embedding\n" + "-" * 60  + f"\nshape: {umap_embedding.shape}\n\n")

            # save in AnnData object[obsm] attribute
            # ------------------
            adata.obsm[f"reduced_pc_{pca_dim}_umap {param_str}"] = umap_embedding                    
            print(adata.obsm)
```

---
