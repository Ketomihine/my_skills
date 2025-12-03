# Banksy - Core

**Pages:** 4

---

## embed_banksy.py

**URL:** http://127.0.0.1:9191/references/code_html/embed_banksy.html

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

## run_banksy.py

**URL:** http://127.0.0.1:9191/references/code_html/run_banksy.html

**Examples:**

Example 1 (python):
```python
import gc
import os
from typing import List, Union, Tuple

import anndata
from matplotlib import pyplot as plt, ticker as ticker

from banksy.embed_banksy import generate_banksy_matrix
from banksy.labels import Label
from banksy.main import concatenate_all
from banksy.cluster_methods import run_Leiden_partition, run_mclust_partition
from banksy_utils.umap_pca import pca_umap


def run_banksy_multiparam(adata: anndata.AnnData,
                          banksy_dict: dict,
                          lambda_list: List[int],
                          resolutions: List[int],
                          color_list: Union[List, str],
                          max_m: int,
                          filepath: str,
                          key: Tuple[str],
                          match_labels: bool = False,
                          pca_dims: List[int] = [20, ],
                          savefig: bool = True,
                          annotation_key: str = "cluster_name",
                          max_labels: int = None,
                          variance_balance: bool = False,
                          cluster_algorithm: str = 'leiden',
                          partition_seed: int = 1234,
                          add_nonspatial: bool = True,
                          **kwargs):
    options = {
        'save_all_h5ad': True,
        'save_name': 'slideseq_mousecerebellum_',
        'no_annotation': True,
        's': 50,
        'a': 1.0
    }

    options.update(kwargs)
    if not os.path.exists(filepath):
        os.makedirs(filepath)

    banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                        banksy_dict,
                                                        lambda_list,
                                                        max_m,
                                                        variance_balance=variance_balance)

    # Add nonspatial banksy matrix
    if add_nonspatial:
        banksy_dict["nonspatial"] = {0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }}

    pca_umap(banksy_dict,
             pca_dims=pca_dims,
             plt_remaining_var=False)

    if annotation_key:
        annotations = Label(adata.obs[annotation_key].cat.codes.tolist())
    else:
        annotations = None

    # Clustering algorithm
    if cluster_algorithm == 'leiden':
        print(f'Conducting clustering with Leiden Parition')
        results_df, max_num_labels = run_Leiden_partition(
            banksy_dict=banksy_dict,
            resolutions=resolutions,
            num_nn=50,
            num_iterations=-1,
            partition_seed=partition_seed,
            match_labels=match_labels,
            annotations=annotations,
            max_labels=max_labels
        )

    elif cluster_algorithm == 'mclust':
        print(f'Conducting clustering with mcluster algorithm')
        try:
            import rpy2
        except ModuleNotFoundError:
            print(f'Package rpy2 not installed, try pip install')

        match_labels = False
        results_df, max_num_labels = run_mclust_partition(
            banksy_dict=banksy_dict,
            partition_seed=partition_seed,
            match_labels=match_labels,
            annotations=annotations,
            num_labels=max_labels,
        )

    for params_name in results_df.index:
        gc.collect()

        adata_temp = results_df.loc[params_name, 'adata']
        raw_labels = results_df.loc[params_name, 'labels']
        num_clusters = results_df.loc[params_name, 'num_labels']
        lambda_p = results_df.loc[params_name, "lambda_param"]

        if annotation_key:
            ari_temp = results_df.loc[params_name, "ari"]
            ari_label = f'\nari = {round(ari_temp, 2)}'
        else:
            ari_label = ""

        raw_clusters = []

        if isinstance(raw_labels, Label):
            raw_labels = raw_labels.dense
        for i in raw_labels:
            raw_clusters.append(color_list[i])

        fig = plt.figure(figsize=(8, 8), constrained_layout=True)
        ax = fig.gca()
        title = f'λ = {round(lambda_p, 2)}' + ari_label

        print(f'Anndata {adata_temp.obsm}')
        subplot_sc(ax,
                   adata_temp,
                   key,
                   raw_clusters,
                   num_clusters,
                   title)

        if savefig:
            save_name = os.path.join(filepath, f'{params_name}.png')
            fig.savefig(save_name, format='png', dpi=108)

    return results_df


def subplot_sc(ax: plt.Axes,
               adata_temp: anndata.AnnData,
               coord_keys: Tuple[str],
               clusters_colormap: List,
               num_clusters: int,
               title: str) -> None:

    ax.scatter(adata_temp.obs[coord_keys[0]].values,
               adata_temp.obs[coord_keys[1]].values,
               c=clusters_colormap,
               vmin=0, vmax=num_clusters - 1,
               s=50000 / adata_temp.n_obs, alpha=1.0)

    ax.set_aspect('equal', 'datalim')
    ax.set_title(title, fontsize=20, fontweight="bold", )
    ax.axes.invert_yaxis()

    # Turn of ticks and frame
    ax.set(frame_on=False)
    ax.xaxis.set_major_locator(ticker.NullLocator())
    ax.yaxis.set_major_locator(ticker.NullLocator())
```

Example 2 (python):
```python
import gc
import os
from typing import List, Union, Tuple

import anndata
from matplotlib import pyplot as plt, ticker as ticker

from banksy.embed_banksy import generate_banksy_matrix
from banksy.labels import Label
from banksy.main import concatenate_all
from banksy.cluster_methods import run_Leiden_partition, run_mclust_partition
from banksy_utils.umap_pca import pca_umap


def run_banksy_multiparam(adata: anndata.AnnData,
                          banksy_dict: dict,
                          lambda_list: List[int],
                          resolutions: List[int],
                          color_list: Union[List, str],
                          max_m: int,
                          filepath: str,
                          key: Tuple[str],
                          match_labels: bool = False,
                          pca_dims: List[int] = [20, ],
                          savefig: bool = True,
                          annotation_key: str = "cluster_name",
                          max_labels: int = None,
                          variance_balance: bool = False,
                          cluster_algorithm: str = 'leiden',
                          partition_seed: int = 1234,
                          add_nonspatial: bool = True,
                          **kwargs):
    options = {
        'save_all_h5ad': True,
        'save_name': 'slideseq_mousecerebellum_',
        'no_annotation': True,
        's': 50,
        'a': 1.0
    }

    options.update(kwargs)
    if not os.path.exists(filepath):
        os.makedirs(filepath)

    banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                        banksy_dict,
                                                        lambda_list,
                                                        max_m,
                                                        variance_balance=variance_balance)

    # Add nonspatial banksy matrix
    if add_nonspatial:
        banksy_dict["nonspatial"] = {0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }}

    pca_umap(banksy_dict,
             pca_dims=pca_dims,
             plt_remaining_var=False)

    if annotation_key:
        annotations = Label(adata.obs[annotation_key].cat.codes.tolist())
    else:
        annotations = None

    # Clustering algorithm
    if cluster_algorithm == 'leiden':
        print(f'Conducting clustering with Leiden Parition')
        results_df, max_num_labels = run_Leiden_partition(
            banksy_dict=banksy_dict,
            resolutions=resolutions,
            num_nn=50,
            num_iterations=-1,
            partition_seed=partition_seed,
            match_labels=match_labels,
            annotations=annotations,
            max_labels=max_labels
        )

    elif cluster_algorithm == 'mclust':
        print(f'Conducting clustering with mcluster algorithm')
        try:
            import rpy2
        except ModuleNotFoundError:
            print(f'Package rpy2 not installed, try pip install')

        match_labels = False
        results_df, max_num_labels = run_mclust_partition(
            banksy_dict=banksy_dict,
            partition_seed=partition_seed,
            match_labels=match_labels,
            annotations=annotations,
            num_labels=max_labels,
        )

    for params_name in results_df.index:
        gc.collect()

        adata_temp = results_df.loc[params_name, 'adata']
        raw_labels = results_df.loc[params_name, 'labels']
        num_clusters = results_df.loc[params_name, 'num_labels']
        lambda_p = results_df.loc[params_name, "lambda_param"]

        if annotation_key:
            ari_temp = results_df.loc[params_name, "ari"]
            ari_label = f'\nari = {round(ari_temp, 2)}'
        else:
            ari_label = ""

        raw_clusters = []

        if isinstance(raw_labels, Label):
            raw_labels = raw_labels.dense
        for i in raw_labels:
            raw_clusters.append(color_list[i])

        fig = plt.figure(figsize=(8, 8), constrained_layout=True)
        ax = fig.gca()
        title = f'λ = {round(lambda_p, 2)}' + ari_label

        print(f'Anndata {adata_temp.obsm}')
        subplot_sc(ax,
                   adata_temp,
                   key,
                   raw_clusters,
                   num_clusters,
                   title)

        if savefig:
            save_name = os.path.join(filepath, f'{params_name}.png')
            fig.savefig(save_name, format='png', dpi=108)

    return results_df


def subplot_sc(ax: plt.Axes,
               adata_temp: anndata.AnnData,
               coord_keys: Tuple[str],
               clusters_colormap: List,
               num_clusters: int,
               title: str) -> None:

    ax.scatter(adata_temp.obs[coord_keys[0]].values,
               adata_temp.obs[coord_keys[1]].values,
               c=clusters_colormap,
               vmin=0, vmax=num_clusters - 1,
               s=50000 / adata_temp.n_obs, alpha=1.0)

    ax.set_aspect('equal', 'datalim')
    ax.set_title(title, fontsize=20, fontweight="bold", )
    ax.axes.invert_yaxis()

    # Turn of ticks and frame
    ax.set(frame_on=False)
    ax.xaxis.set_major_locator(ticker.NullLocator())
    ax.yaxis.set_major_locator(ticker.NullLocator())
```

---

## main.py

**URL:** http://127.0.0.1:9191/references/code_html/main.html

**Examples:**

Example 1 (python):
```python
"""
Main BANKSY functions

Nigel 3 dec 2020

updated 4 mar 2022
updated 8 Sep 2022
"""

import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
import seaborn as sns

from typing import Union, Tuple, List

import scipy.sparse as sparse
from scipy.sparse import csr_matrix, issparse
from sklearn.neighbors import NearestNeighbors

import anndata

import igraph
# print(f"Using igraph version {igraph.__version__}")
import leidenalg
# print(f"Using leidenalg version {leidenalg.__version__}\n")

from banksy_utils.time_utils import timer
from banksy.csr_operations import remove_greater_than, row_normalize, filter_by_rank_and_threshold
from banksy.labels import Label

def gaussian_weight_1d(distance: float, sigma: float):
    """
    Calculate normalized gaussian value for a given distance from central point
    Normalized by root(2*pi) x sigma
    """
    return np.exp(-0.5 * distance ** 2 / sigma ** 2) / (sigma * np.sqrt(2 * np.pi))

def gaussian_weight_2d(distance: float, sigma: float):
    """
    Calculate normalized gaussian value for a given distance from central point
    Normalized by 2*pi*sigma-squared
    """
    sigma_squared = float(sigma) ** 2
    return np.exp(-0.5 * distance ** 2 / sigma_squared) / (sigma_squared * 2 * np.pi)

def plot_1d_gaussian(sigma: float, min_val: float, max_val: float, interval: float):
    """
    plot a 1d gaussian distribution, check if area sums to 1
    """
    x = np.arange(min_val, max_val, interval)
    y = gaussian_weight_1d(x, sigma)
    print(f"checking area : {np.sum(y * interval)} (should sum to 1)")
    plt.plot(x, y)

def p_equiv_radius(p: float, sigma: float):
    """
    find radius at which you eliminate fraction p
    of a radial gaussian probability distribution
    """
    assert p < 1.0, f"p was {p}, must be less than 1"
    return np.sqrt(-2 * sigma ** 2 * np.log(p))


#
# spatial graph generation
# ========================
#

@timer
def generate_spatial_distance_graph(locations: np.ndarray,
                                    nbr_object: NearestNeighbors = None,
                                    num_neighbours: int = None,
                                    radius: Union[float, int] = None,
                                    ) -> csr_matrix:
    """
    generate a spatial graph with neighbours within a given radius
    """

    num_locations = locations.shape[0]

    if nbr_object is None:
        # set up neighbour object
        nbrs = NearestNeighbors(algorithm='ball_tree').fit(locations)
    else:  # use provided sklearn NN object
        nbrs = nbr_object

    if num_neighbours is None:
        # no limit to number of neighbours
        return nbrs.radius_neighbors_graph(radius=radius,
                                           mode="distance")

    else:
        assert isinstance(num_neighbours, int), (
            f"number of neighbours {num_neighbours} is not an integer"
        )

        graph_out = nbrs.kneighbors_graph(n_neighbors=num_neighbours,
                                          mode="distance")

        if radius is not None:
            assert isinstance(radius, (float, int)), (
                f"Radius {radius} is not an integer or float"
            )

            graph_out = remove_greater_than(graph_out, radius,
                                            copy=False, verbose=False)

        return graph_out

@timer
def theta_from_spatial_graph(locations: np.ndarray,
                             spatial_graph: csr_matrix,
                             ):
    """
    get azimuthal angles from spatial graph and coordinates
    (assumed dim 1: x, dim 2: y, dim 3: z...)

    returns CSR matrix with theta (azimuthal angles) as .data
    """

    theta_data = np.zeros_like(spatial_graph.data, dtype=np.float32)

    for n in range(spatial_graph.indptr.shape[0] - 1):
        ptr_start, ptr_end = spatial_graph.indptr[n], spatial_graph.indptr[n + 1]
        nbr_indices = spatial_graph.indices[ptr_start:ptr_end]

        self_coord = locations[[n], :]
        nbr_coord = locations[nbr_indices, :]
        relative_coord = nbr_coord - self_coord

        theta_data[ptr_start:ptr_end] = np.arctan2(
            relative_coord[:, 1], relative_coord[:, 0])

    theta_graph = spatial_graph.copy()
    theta_graph.data = theta_data

    return theta_graph


@timer
def generate_spatial_weights_fixed_nbrs(locations: np.ndarray,
                                        m: int = 0,  # azimuthal transform order
                                        num_neighbours: int = 10,
                                        decay_type: str = "reciprocal",
                                        nbr_object: NearestNeighbors = None,
                                        verbose: bool = True,
                                        max_radius: int = None,
                                        ) -> Tuple[csr_matrix, csr_matrix, Union[csr_matrix, None]]:
    """
    generate a graph (csr format) where edge weights decay with distance
    """

    distance_graph = generate_spatial_distance_graph(
        locations,
        nbr_object=nbr_object,
        num_neighbours=num_neighbours * (m + 1),
        radius=max_radius,
    )

    if m > 0:
        theta_graph = theta_from_spatial_graph(locations, distance_graph)
    else:
        theta_graph = None

    graph_out = distance_graph.copy()

    # compute weights from nbr distances (r)
    # --------------------------------------

    if decay_type == "uniform":

        graph_out.data = np.ones_like(graph_out.data)

    elif decay_type == "reciprocal":

        graph_out.data = 1 / graph_out.data

    elif decay_type == "reciprocal_squared":

        graph_out.data = 1 / (graph_out.data ** 2)

    elif decay_type == "scaled_gaussian":

        indptr, data = graph_out.indptr, graph_out.data

        for n in range(len(indptr) - 1):

            start_ptr, end_ptr = indptr[n], indptr[n + 1]
            if end_ptr >= start_ptr:
                # row entries correspond to a cell's neighbours
                nbrs = data[start_ptr:end_ptr]
                median_r = np.median(nbrs)
                #### Changed here
                weights = np.exp(-(nbrs / median_r) ** 2)
                data[start_ptr:end_ptr] = weights

    elif decay_type == "ranked":

        linear_weights = np.exp(
            -1 * (np.arange(1, num_neighbours + 1) * 1.5 / num_neighbours) ** 2
        )

        indptr, data = graph_out.indptr, graph_out.data

        for n in range(len(indptr) - 1):

            start_ptr, end_ptr = indptr[n], indptr[n + 1]

            if end_ptr >= start_ptr:
                # row entries correspond to a cell's neighbours
                nbrs = data[start_ptr:end_ptr]

                # assign the weights in ranked order
                weights = np.empty_like(linear_weights)
                weights[np.argsort(nbrs)] = linear_weights

                data[start_ptr:end_ptr] = weights

    else:
        raise ValueError(
            f"Weights decay type <{decay_type}> not recognised.\n"
            f"Should be 'uniform', 'reciprocal', 'reciprocal_squared', "
            f"'scaled_gaussian' or 'ranked'."
        )

    # make nbr weights sum to 1
    graph_out = row_normalize(graph_out, verbose=verbose)

    # multiply by Azimuthal Fourier Transform
    if m > 0:
        graph_out.data = graph_out.data * np.exp(1j * m * theta_graph.data)

    return graph_out, distance_graph, theta_graph


@timer
def generate_spatial_weights_fixed_radius(locations: np.ndarray,
                                          p: float = 0.05,
                                          sigma: float = 100,
                                          decay_type: str = "gaussian",
                                          nbr_object: NearestNeighbors = None,
                                          max_num_neighbours: int = None,
                                          verbose: bool = True,
                                          ) -> Tuple[csr_matrix, csr_matrix]:
    """
    generate a graph (csr format) where edge weights decay with distance
    """

    if decay_type == "gaussian":
        r = p_equiv_radius(p, sigma)
        if verbose:
            print(f"Equivalent radius for removing {p} of "
                  f"gaussian distribution with sigma {sigma} is: {r}\n")
    else:
        raise ValueError(
            f"decay_type {decay_type} incorrect or not implemented")

    distance_graph = generate_spatial_distance_graph(locations,
                                                     nbr_object=nbr_object,
                                                     num_neighbours=max_num_neighbours,
                                                     radius=r)

    graph_out = distance_graph.copy()

    # convert distances to weights
    if decay_type == "gaussian":
        graph_out.data = gaussian_weight_2d(graph_out.data, sigma)
    else:
        raise ValueError(
            f"decay_type {decay_type} incorrect or not implemented")

    return row_normalize(graph_out, verbose=verbose), distance_graph


#
# Combining self / neighbours
# ===========================
#
def zscore(matrix: Union[np.ndarray, csr_matrix],
           axis: int = 0,
           ) -> np.ndarray:
    """
    Z-score data matrix along desired dimension
    """

    E_x = matrix.mean(axis=axis)

    if issparse(matrix):

        squared = matrix.copy()
        squared.data **= 2
        E_x2 = squared.mean(axis=axis)

    else:

        E_x2 = np.square(matrix).mean(axis=axis)

    variance = E_x2 - np.square(E_x)

    zscored_matrix = (matrix - E_x) / np.sqrt(variance)

    if isinstance(zscored_matrix, np.matrix):
        zscored_matrix = np.array(zscored_matrix)

    # Ensure that there are no NaNs
    # (which occur when all values are 0, hence variance is 0)
    zscored_matrix = np.nan_to_num(zscored_matrix)

    return zscored_matrix

def concatenate_all(matrix_list: List[Union[np.ndarray, csr_matrix]],
                    neighbourhood_contribution: float,
                    adata: anndata.AnnData = None,
                    ) -> np.ndarray:
    """
    Concatenate self- with neighbour- feature matrices
    converts all matrices are dense
    z-scores each matrix and applies relevant neighbour contributions (lambda)
    each higher k is given half the weighting of the previous one.
    """

    num_k = len(matrix_list) - 1

    scale_factors_squared = np.zeros(len(matrix_list))

    scale_factors_squared[0] = 1 - neighbourhood_contribution

    denom = 0
    for k in range(num_k):
        denom += 1 / (2 ** (k + 1))

    for k in range(num_k):
        scale_factors_squared[k + 1] = 1 / (2 ** (k + 1)) / denom * neighbourhood_contribution

    scale_factors = np.sqrt(scale_factors_squared)

    print(f"Scale factors squared: {scale_factors_squared}\nScale factors: {scale_factors}")

    scaled_list = []
    for n in range(len(matrix_list)):
        mat = matrix_list[n]
        if issparse(mat):
            mat = mat.todense()
        if np.iscomplexobj(mat):
            mat = np.absolute(mat)
        scaled_list.append(scale_factors[n] * zscore(mat, axis=0))

    concatenated_matrix = np.concatenate(scaled_list, axis=1)

    if isinstance(adata, anndata.AnnData):

        var_original = adata.var.copy()
        var_original["is_nbr"] = False
        var_original["k"] = -1  # k not applicable

        var_list = [var_original, ]
        for k in range(num_k):
            var_nbrs = adata.var.copy()
            var_nbrs["is_nbr"] = True
            var_nbrs["k"] = k
            var_nbrs.index += f"_nbr_{k}"
            var_list.append(var_nbrs)

        var_combined = pd.concat(var_list)

        return anndata.AnnData(concatenated_matrix, obs=adata.obs, var=var_combined)

    elif adata is None:
        return concatenated_matrix

    else:
        print("Adata type not recognised. Should be AnnData or None.")


@timer
def weighted_concatenate(cell_genes: Union[np.ndarray, csr_matrix],
                         neighbours: Union[np.ndarray, csr_matrix],
                         neighbourhood_contribution: float,
                         ) -> Union[np.ndarray, csr_matrix]:
    """
    Concatenate self- with neighbour- feature matrices
    with a given contribution towards disimilarity from the neighbour features (lambda).
    Assumes that both matrices have already been z-scored.
    Will do sparse concatenation if BOTH matrices are sparse.
    """
    cell_genes *= np.sqrt(1 - neighbourhood_contribution)
    neighbours *= np.sqrt(neighbourhood_contribution)

    if issparse(cell_genes) and issparse(neighbours):

        return sparse.hstack((cell_genes, neighbours))

    else:  # at least one is a dense array

        if issparse(cell_genes):
            cell_genes = cell_genes.todense()
        elif issparse(neighbours):
            neighbours = neighbours.todense()

        return np.concatenate((cell_genes, neighbours), axis=1)

def banksy_matrix_to_adata(banksy_matrix,
                           adata: anndata.AnnData,  # original adata object
                           ) -> anndata.AnnData:
    """
    convert a banksy matrix to adata object, by 
     - duplicating the original var (per-gene) annotations and adding "_nbr"
     - keeping the obs (per-cell) annotations the same as original anndata that banksy matrix was computed from
    """

    var_nbrs = adata.var.copy()
    var_nbrs.index += "_nbr"
    nbr_bool = np.zeros((var_nbrs.shape[0] * 2,), dtype=bool)
    nbr_bool[var_nbrs.shape[0]:] = True
    print("num_nbrs:", sum(nbr_bool))

    var_combined = pd.concat([adata.var, var_nbrs])
    var_combined["is_nbr"] = nbr_bool

    return anndata.AnnData(banksy_matrix, obs=adata.obs, var=var_combined)


#
# Leiden Clustering
# ========================
#

class LeidenPartition(object):
    """
    Do leiden partitioning on an input space (can be cell x gene or BANKSY)
    should be reduced by PCA first before feeding into this function
    """

    def __init__(self,
                 input_space: np.ndarray,
                 num_nn: int = 20,
                 nns_have_weights: bool = True,
                 compute_shared_nn: bool = True,
                 filter_shared_nn: bool = True,
                 shared_nn_max_rank: int = 3,
                 shared_nn_min_shared_nbrs: int = 5,
                 nn_algorithm: str = "ball_tree",
                 verbose: bool = True,
                 ) -> None:
        """
        num_nn: number of nearest neighbours
        nns_have_weights: whether to weight the nearest neighbour edges
                                 edges will be 1 / (1 + distance)
        compute_shared_nn: whether to compute shared nearest neighbours
        nn_algorithm: same as sk-learn's NN algorithm input
        """

        self.verbose = verbose
        self.nn_algorithm = nn_algorithm

        self.num_nn = num_nn
        self.input_space = input_space

        # compute nearest neighbour graph (and weights)
        # ---------------------------------------------

        self.nns_have_weights = nns_have_weights

        if self.nns_have_weights:

            self.nbrs, self.nn_weighted = self.find_nn(
                weighted=True,
            )

            # convert weights to connectivity (ones entries)
            self.nn_connectivity = self.nn_weighted.copy().astype(np.int16)
            self.nn_connectivity.data = np.ones_like(
                self.nn_connectivity.data,
            )
            self._print_csr_info(self.nn_connectivity,
                                 "Nearest-neighbour connectivity")

        else:
            self.nbrs, self.nn_connectivity = self.find_nn(
                weighted=False,
            )
            self.nn_weighted = None

        # Compute Shared Nearest Neighbours
        # ---------------------------------

        if compute_shared_nn:

            self.shared_nn_max_rank = shared_nn_max_rank
            self.shared_nn_min_shared_nbrs = shared_nn_min_shared_nbrs

            self.snn_connections, self.snn_graph = self.shared_nn(
                self.nn_connectivity,
                allow_only_nn=True,
                filter=filter_shared_nn,
                max_rank=self.shared_nn_max_rank,
                threshold=self.shared_nn_min_shared_nbrs,
            )

            if self.nns_have_weights:

                print(f"\n-- Multiplying sNN connectivity by weights --\n")

                self.snn_weighted = self.nn_weighted.multiply(
                    self.snn_connections  # .astype(np.float64)
                )
                self._print_csr_info(self.snn_weighted,
                                     "shared NN with distance-based weights")
                print(
                    f"shared NN weighted graph data: {self.snn_weighted.data}")
                self.G = self.csr_to_igraph(self.snn_weighted, )

            else:
                self.snn_weighted = None
                # self.snn_connections = self.snn_connections.multiply(
                #     self.nn_connectivity
                # )
                self.G = self.csr_to_igraph(self.snn_connections, )

        else:

            self.snn_connections, self.snn_graph = None, None
            self.snn_weighted = None

            if self.nns_have_weights:
                self.G = self.csr_to_igraph(self.nn_weighted, )
            else:
                self.G = self.csr_to_igraph(self.nn_connectivity, )

    def _print_csr_info(self,
                        csr: csr_matrix,
                        name: str,
                        ):
        print(f"\n{name} graph "
              f"(dtype: {csr.dtype}, shape: {csr.shape}) "
              f"has {csr.nnz} nonzero entries.")

    @timer
    def find_nn(self,
                weighted: bool = True,
                ) -> Tuple[csr_matrix, csr_matrix]:

        nbrs = NearestNeighbors(
            algorithm=self.nn_algorithm,
        ).fit(self.input_space)

        if weighted:
            mode = "distance"
        else:
            mode = "connectivity"

        nn_graph = nbrs.kneighbors_graph(
            n_neighbors=self.num_nn,
            mode=mode,
        )

        if weighted:
            # compute weights from distances
            nn_graph.data = 1 / (nn_graph.data + 1)

        if self.verbose:
            if weighted:
                graph_name = "Nearest-neighbour weighted"
            else:
                graph_name = "Nearest-neighbour unweighted"
            self._print_csr_info(nn_graph, graph_name)

        return nbrs, nn_graph

    @timer

    def shared_nn(self,
                  nn_connectivity: csr_matrix,
                  filter: bool = True,
                  allow_only_nn: bool = True,
                  max_rank: int = 3,
                  threshold: Union[float, int] = 5,
                  ) -> Tuple[csr_matrix, csr_matrix]:
        """
        compute shared nearest neighbour graph 
        from nearest neighbour graph
        """
        # compute all shared nearest neighbours
        snn_graph = nn_connectivity @ nn_connectivity.T

        if allow_only_nn:
            original_nnz = snn_graph.nnz

            snn_graph = snn_graph.multiply(nn_connectivity)

            print(f"\n(after computing shared NN)\n"
                  f"Allowing nearest neighbours only reduced the number of "
                  f"shared NN from {original_nnz} to {snn_graph.nnz}.\n")

        if filter:
            # filter out
            # shared nns with low rank (i.e. fewest shared neighbours)
            # or below threshold number of shared neighbours
            snn_graph = filter_by_rank_and_threshold(
                snn_graph,
                max_rank=max_rank,
                threshold=threshold,
                copy=False,
                verbose=False,
            )

        # convert snn_filtered to binary (i.e. connectivity only)
        snn_connections = snn_graph.copy()
        snn_connections.data = np.ones_like(snn_connections.data)

        if self.verbose:
            self._print_csr_info(
                snn_connections,
                "Shared nearest-neighbour (connections only)"
            )
            self._print_csr_info(
                snn_graph,
                "Shared nearest-neighbour (number of shared neighbours as weights)"
            )
            print(f"\nsNN graph data:\n{snn_graph.data}\n")

        return snn_connections, snn_graph

    @timer

    def csr_to_igraph(self,
                      csr_mat: csr_matrix,
                      ) -> igraph.Graph:
        """
        convert a CSR matrix (scipy) into native iGraph format
        """

        self._print_csr_info(csr_mat, "Converting")

        sources, targets = csr_mat.nonzero()
        edgelist = zip(sources.tolist(), targets.tolist())

        return igraph.Graph(edgelist,
                            edge_attrs={"weight": csr_mat.data.tolist()})

    @timer

    def partition(self,
                  resolution: float = 0.7,
                  partition_metric=leidenalg.RBConfigurationVertexPartition,
                  n_iterations: int = 100,
                  seed: int = None,
                  ) -> Tuple[Label, float]:
        """
        partition the graph
        """
        partition = leidenalg.find_partition(
            self.G,
            partition_metric,
            resolution_parameter=resolution,
            weights="weight",
            n_iterations=n_iterations,
            seed=seed,
        )

        label = Label(partition.membership)

        print(f"---- Partitioned BANKSY graph ----\n"
              f"modularity: {partition.modularity :0.2f}\n"
              f"{label.num_labels} unique labels:\n{label.ids}\n")

        return label, partition.modularity

@timer
def median_dist_to_nearest_neighbour(adata: anndata.AnnData,
                                     key: str = "coord_xy"):
    
    '''Finds and returns median cell distance in a graph'''
    nbrs = NearestNeighbors(algorithm='ball_tree').fit(adata.obsm[key])
    distances, indices = nbrs.kneighbors(n_neighbors=1)
    median_cell_distance = np.median(distances)
    print(f"\nMedian distance to closest cell = {median_cell_distance}\n")
    return nbrs
```

Example 2 (python):
```python
"""
Main BANKSY functions

Nigel 3 dec 2020

updated 4 mar 2022
updated 8 Sep 2022
"""

import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
import seaborn as sns

from typing import Union, Tuple, List

import scipy.sparse as sparse
from scipy.sparse import csr_matrix, issparse
from sklearn.neighbors import NearestNeighbors

import anndata

import igraph
# print(f"Using igraph version {igraph.__version__}")
import leidenalg
# print(f"Using leidenalg version {leidenalg.__version__}\n")

from banksy_utils.time_utils import timer
from banksy.csr_operations import remove_greater_than, row_normalize, filter_by_rank_and_threshold
from banksy.labels import Label

def gaussian_weight_1d(distance: float, sigma: float):
    """
    Calculate normalized gaussian value for a given distance from central point
    Normalized by root(2*pi) x sigma
    """
    return np.exp(-0.5 * distance ** 2 / sigma ** 2) / (sigma * np.sqrt(2 * np.pi))

def gaussian_weight_2d(distance: float, sigma: float):
    """
    Calculate normalized gaussian value for a given distance from central point
    Normalized by 2*pi*sigma-squared
    """
    sigma_squared = float(sigma) ** 2
    return np.exp(-0.5 * distance ** 2 / sigma_squared) / (sigma_squared * 2 * np.pi)

def plot_1d_gaussian(sigma: float, min_val: float, max_val: float, interval: float):
    """
    plot a 1d gaussian distribution, check if area sums to 1
    """
    x = np.arange(min_val, max_val, interval)
    y = gaussian_weight_1d(x, sigma)
    print(f"checking area : {np.sum(y * interval)} (should sum to 1)")
    plt.plot(x, y)

def p_equiv_radius(p: float, sigma: float):
    """
    find radius at which you eliminate fraction p
    of a radial gaussian probability distribution
    """
    assert p < 1.0, f"p was {p}, must be less than 1"
    return np.sqrt(-2 * sigma ** 2 * np.log(p))


#
# spatial graph generation
# ========================
#

@timer
def generate_spatial_distance_graph(locations: np.ndarray,
                                    nbr_object: NearestNeighbors = None,
                                    num_neighbours: int = None,
                                    radius: Union[float, int] = None,
                                    ) -> csr_matrix:
    """
    generate a spatial graph with neighbours within a given radius
    """

    num_locations = locations.shape[0]

    if nbr_object is None:
        # set up neighbour object
        nbrs = NearestNeighbors(algorithm='ball_tree').fit(locations)
    else:  # use provided sklearn NN object
        nbrs = nbr_object

    if num_neighbours is None:
        # no limit to number of neighbours
        return nbrs.radius_neighbors_graph(radius=radius,
                                           mode="distance")

    else:
        assert isinstance(num_neighbours, int), (
            f"number of neighbours {num_neighbours} is not an integer"
        )

        graph_out = nbrs.kneighbors_graph(n_neighbors=num_neighbours,
                                          mode="distance")

        if radius is not None:
            assert isinstance(radius, (float, int)), (
                f"Radius {radius} is not an integer or float"
            )

            graph_out = remove_greater_than(graph_out, radius,
                                            copy=False, verbose=False)

        return graph_out

@timer
def theta_from_spatial_graph(locations: np.ndarray,
                             spatial_graph: csr_matrix,
                             ):
    """
    get azimuthal angles from spatial graph and coordinates
    (assumed dim 1: x, dim 2: y, dim 3: z...)

    returns CSR matrix with theta (azimuthal angles) as .data
    """

    theta_data = np.zeros_like(spatial_graph.data, dtype=np.float32)

    for n in range(spatial_graph.indptr.shape[0] - 1):
        ptr_start, ptr_end = spatial_graph.indptr[n], spatial_graph.indptr[n + 1]
        nbr_indices = spatial_graph.indices[ptr_start:ptr_end]

        self_coord = locations[[n], :]
        nbr_coord = locations[nbr_indices, :]
        relative_coord = nbr_coord - self_coord

        theta_data[ptr_start:ptr_end] = np.arctan2(
            relative_coord[:, 1], relative_coord[:, 0])

    theta_graph = spatial_graph.copy()
    theta_graph.data = theta_data

    return theta_graph


@timer
def generate_spatial_weights_fixed_nbrs(locations: np.ndarray,
                                        m: int = 0,  # azimuthal transform order
                                        num_neighbours: int = 10,
                                        decay_type: str = "reciprocal",
                                        nbr_object: NearestNeighbors = None,
                                        verbose: bool = True,
                                        max_radius: int = None,
                                        ) -> Tuple[csr_matrix, csr_matrix, Union[csr_matrix, None]]:
    """
    generate a graph (csr format) where edge weights decay with distance
    """

    distance_graph = generate_spatial_distance_graph(
        locations,
        nbr_object=nbr_object,
        num_neighbours=num_neighbours * (m + 1),
        radius=max_radius,
    )

    if m > 0:
        theta_graph = theta_from_spatial_graph(locations, distance_graph)
    else:
        theta_graph = None

    graph_out = distance_graph.copy()

    # compute weights from nbr distances (r)
    # --------------------------------------

    if decay_type == "uniform":

        graph_out.data = np.ones_like(graph_out.data)

    elif decay_type == "reciprocal":

        graph_out.data = 1 / graph_out.data

    elif decay_type == "reciprocal_squared":

        graph_out.data = 1 / (graph_out.data ** 2)

    elif decay_type == "scaled_gaussian":

        indptr, data = graph_out.indptr, graph_out.data

        for n in range(len(indptr) - 1):

            start_ptr, end_ptr = indptr[n], indptr[n + 1]
            if end_ptr >= start_ptr:
                # row entries correspond to a cell's neighbours
                nbrs = data[start_ptr:end_ptr]
                median_r = np.median(nbrs)
                #### Changed here
                weights = np.exp(-(nbrs / median_r) ** 2)
                data[start_ptr:end_ptr] = weights

    elif decay_type == "ranked":

        linear_weights = np.exp(
            -1 * (np.arange(1, num_neighbours + 1) * 1.5 / num_neighbours) ** 2
        )

        indptr, data = graph_out.indptr, graph_out.data

        for n in range(len(indptr) - 1):

            start_ptr, end_ptr = indptr[n], indptr[n + 1]

            if end_ptr >= start_ptr:
                # row entries correspond to a cell's neighbours
                nbrs = data[start_ptr:end_ptr]

                # assign the weights in ranked order
                weights = np.empty_like(linear_weights)
                weights[np.argsort(nbrs)] = linear_weights

                data[start_ptr:end_ptr] = weights

    else:
        raise ValueError(
            f"Weights decay type <{decay_type}> not recognised.\n"
            f"Should be 'uniform', 'reciprocal', 'reciprocal_squared', "
            f"'scaled_gaussian' or 'ranked'."
        )

    # make nbr weights sum to 1
    graph_out = row_normalize(graph_out, verbose=verbose)

    # multiply by Azimuthal Fourier Transform
    if m > 0:
        graph_out.data = graph_out.data * np.exp(1j * m * theta_graph.data)

    return graph_out, distance_graph, theta_graph


@timer
def generate_spatial_weights_fixed_radius(locations: np.ndarray,
                                          p: float = 0.05,
                                          sigma: float = 100,
                                          decay_type: str = "gaussian",
                                          nbr_object: NearestNeighbors = None,
                                          max_num_neighbours: int = None,
                                          verbose: bool = True,
                                          ) -> Tuple[csr_matrix, csr_matrix]:
    """
    generate a graph (csr format) where edge weights decay with distance
    """

    if decay_type == "gaussian":
        r = p_equiv_radius(p, sigma)
        if verbose:
            print(f"Equivalent radius for removing {p} of "
                  f"gaussian distribution with sigma {sigma} is: {r}\n")
    else:
        raise ValueError(
            f"decay_type {decay_type} incorrect or not implemented")

    distance_graph = generate_spatial_distance_graph(locations,
                                                     nbr_object=nbr_object,
                                                     num_neighbours=max_num_neighbours,
                                                     radius=r)

    graph_out = distance_graph.copy()

    # convert distances to weights
    if decay_type == "gaussian":
        graph_out.data = gaussian_weight_2d(graph_out.data, sigma)
    else:
        raise ValueError(
            f"decay_type {decay_type} incorrect or not implemented")

    return row_normalize(graph_out, verbose=verbose), distance_graph


#
# Combining self / neighbours
# ===========================
#
def zscore(matrix: Union[np.ndarray, csr_matrix],
           axis: int = 0,
           ) -> np.ndarray:
    """
    Z-score data matrix along desired dimension
    """

    E_x = matrix.mean(axis=axis)

    if issparse(matrix):

        squared = matrix.copy()
        squared.data **= 2
        E_x2 = squared.mean(axis=axis)

    else:

        E_x2 = np.square(matrix).mean(axis=axis)

    variance = E_x2 - np.square(E_x)

    zscored_matrix = (matrix - E_x) / np.sqrt(variance)

    if isinstance(zscored_matrix, np.matrix):
        zscored_matrix = np.array(zscored_matrix)

    # Ensure that there are no NaNs
    # (which occur when all values are 0, hence variance is 0)
    zscored_matrix = np.nan_to_num(zscored_matrix)

    return zscored_matrix

def concatenate_all(matrix_list: List[Union[np.ndarray, csr_matrix]],
                    neighbourhood_contribution: float,
                    adata: anndata.AnnData = None,
                    ) -> np.ndarray:
    """
    Concatenate self- with neighbour- feature matrices
    converts all matrices are dense
    z-scores each matrix and applies relevant neighbour contributions (lambda)
    each higher k is given half the weighting of the previous one.
    """

    num_k = len(matrix_list) - 1

    scale_factors_squared = np.zeros(len(matrix_list))

    scale_factors_squared[0] = 1 - neighbourhood_contribution

    denom = 0
    for k in range(num_k):
        denom += 1 / (2 ** (k + 1))

    for k in range(num_k):
        scale_factors_squared[k + 1] = 1 / (2 ** (k + 1)) / denom * neighbourhood_contribution

    scale_factors = np.sqrt(scale_factors_squared)

    print(f"Scale factors squared: {scale_factors_squared}\nScale factors: {scale_factors}")

    scaled_list = []
    for n in range(len(matrix_list)):
        mat = matrix_list[n]
        if issparse(mat):
            mat = mat.todense()
        if np.iscomplexobj(mat):
            mat = np.absolute(mat)
        scaled_list.append(scale_factors[n] * zscore(mat, axis=0))

    concatenated_matrix = np.concatenate(scaled_list, axis=1)

    if isinstance(adata, anndata.AnnData):

        var_original = adata.var.copy()
        var_original["is_nbr"] = False
        var_original["k"] = -1  # k not applicable

        var_list = [var_original, ]
        for k in range(num_k):
            var_nbrs = adata.var.copy()
            var_nbrs["is_nbr"] = True
            var_nbrs["k"] = k
            var_nbrs.index += f"_nbr_{k}"
            var_list.append(var_nbrs)

        var_combined = pd.concat(var_list)

        return anndata.AnnData(concatenated_matrix, obs=adata.obs, var=var_combined)

    elif adata is None:
        return concatenated_matrix

    else:
        print("Adata type not recognised. Should be AnnData or None.")


@timer
def weighted_concatenate(cell_genes: Union[np.ndarray, csr_matrix],
                         neighbours: Union[np.ndarray, csr_matrix],
                         neighbourhood_contribution: float,
                         ) -> Union[np.ndarray, csr_matrix]:
    """
    Concatenate self- with neighbour- feature matrices
    with a given contribution towards disimilarity from the neighbour features (lambda).
    Assumes that both matrices have already been z-scored.
    Will do sparse concatenation if BOTH matrices are sparse.
    """
    cell_genes *= np.sqrt(1 - neighbourhood_contribution)
    neighbours *= np.sqrt(neighbourhood_contribution)

    if issparse(cell_genes) and issparse(neighbours):

        return sparse.hstack((cell_genes, neighbours))

    else:  # at least one is a dense array

        if issparse(cell_genes):
            cell_genes = cell_genes.todense()
        elif issparse(neighbours):
            neighbours = neighbours.todense()

        return np.concatenate((cell_genes, neighbours), axis=1)

def banksy_matrix_to_adata(banksy_matrix,
                           adata: anndata.AnnData,  # original adata object
                           ) -> anndata.AnnData:
    """
    convert a banksy matrix to adata object, by 
     - duplicating the original var (per-gene) annotations and adding "_nbr"
     - keeping the obs (per-cell) annotations the same as original anndata that banksy matrix was computed from
    """

    var_nbrs = adata.var.copy()
    var_nbrs.index += "_nbr"
    nbr_bool = np.zeros((var_nbrs.shape[0] * 2,), dtype=bool)
    nbr_bool[var_nbrs.shape[0]:] = True
    print("num_nbrs:", sum(nbr_bool))

    var_combined = pd.concat([adata.var, var_nbrs])
    var_combined["is_nbr"] = nbr_bool

    return anndata.AnnData(banksy_matrix, obs=adata.obs, var=var_combined)


#
# Leiden Clustering
# ========================
#

class LeidenPartition(object):
    """
    Do leiden partitioning on an input space (can be cell x gene or BANKSY)
    should be reduced by PCA first before feeding into this function
    """

    def __init__(self,
                 input_space: np.ndarray,
                 num_nn: int = 20,
                 nns_have_weights: bool = True,
                 compute_shared_nn: bool = True,
                 filter_shared_nn: bool = True,
                 shared_nn_max_rank: int = 3,
                 shared_nn_min_shared_nbrs: int = 5,
                 nn_algorithm: str = "ball_tree",
                 verbose: bool = True,
                 ) -> None:
        """
        num_nn: number of nearest neighbours
        nns_have_weights: whether to weight the nearest neighbour edges
                                 edges will be 1 / (1 + distance)
        compute_shared_nn: whether to compute shared nearest neighbours
        nn_algorithm: same as sk-learn's NN algorithm input
        """

        self.verbose = verbose
        self.nn_algorithm = nn_algorithm

        self.num_nn = num_nn
        self.input_space = input_space

        # compute nearest neighbour graph (and weights)
        # ---------------------------------------------

        self.nns_have_weights = nns_have_weights

        if self.nns_have_weights:

            self.nbrs, self.nn_weighted = self.find_nn(
                weighted=True,
            )

            # convert weights to connectivity (ones entries)
            self.nn_connectivity = self.nn_weighted.copy().astype(np.int16)
            self.nn_connectivity.data = np.ones_like(
                self.nn_connectivity.data,
            )
            self._print_csr_info(self.nn_connectivity,
                                 "Nearest-neighbour connectivity")

        else:
            self.nbrs, self.nn_connectivity = self.find_nn(
                weighted=False,
            )
            self.nn_weighted = None

        # Compute Shared Nearest Neighbours
        # ---------------------------------

        if compute_shared_nn:

            self.shared_nn_max_rank = shared_nn_max_rank
            self.shared_nn_min_shared_nbrs = shared_nn_min_shared_nbrs

            self.snn_connections, self.snn_graph = self.shared_nn(
                self.nn_connectivity,
                allow_only_nn=True,
                filter=filter_shared_nn,
                max_rank=self.shared_nn_max_rank,
                threshold=self.shared_nn_min_shared_nbrs,
            )

            if self.nns_have_weights:

                print(f"\n-- Multiplying sNN connectivity by weights --\n")

                self.snn_weighted = self.nn_weighted.multiply(
                    self.snn_connections  # .astype(np.float64)
                )
                self._print_csr_info(self.snn_weighted,
                                     "shared NN with distance-based weights")
                print(
                    f"shared NN weighted graph data: {self.snn_weighted.data}")
                self.G = self.csr_to_igraph(self.snn_weighted, )

            else:
                self.snn_weighted = None
                # self.snn_connections = self.snn_connections.multiply(
                #     self.nn_connectivity
                # )
                self.G = self.csr_to_igraph(self.snn_connections, )

        else:

            self.snn_connections, self.snn_graph = None, None
            self.snn_weighted = None

            if self.nns_have_weights:
                self.G = self.csr_to_igraph(self.nn_weighted, )
            else:
                self.G = self.csr_to_igraph(self.nn_connectivity, )

    def _print_csr_info(self,
                        csr: csr_matrix,
                        name: str,
                        ):
        print(f"\n{name} graph "
              f"(dtype: {csr.dtype}, shape: {csr.shape}) "
              f"has {csr.nnz} nonzero entries.")

    @timer
    def find_nn(self,
                weighted: bool = True,
                ) -> Tuple[csr_matrix, csr_matrix]:

        nbrs = NearestNeighbors(
            algorithm=self.nn_algorithm,
        ).fit(self.input_space)

        if weighted:
            mode = "distance"
        else:
            mode = "connectivity"

        nn_graph = nbrs.kneighbors_graph(
            n_neighbors=self.num_nn,
            mode=mode,
        )

        if weighted:
            # compute weights from distances
            nn_graph.data = 1 / (nn_graph.data + 1)

        if self.verbose:
            if weighted:
                graph_name = "Nearest-neighbour weighted"
            else:
                graph_name = "Nearest-neighbour unweighted"
            self._print_csr_info(nn_graph, graph_name)

        return nbrs, nn_graph

    @timer

    def shared_nn(self,
                  nn_connectivity: csr_matrix,
                  filter: bool = True,
                  allow_only_nn: bool = True,
                  max_rank: int = 3,
                  threshold: Union[float, int] = 5,
                  ) -> Tuple[csr_matrix, csr_matrix]:
        """
        compute shared nearest neighbour graph 
        from nearest neighbour graph
        """
        # compute all shared nearest neighbours
        snn_graph = nn_connectivity @ nn_connectivity.T

        if allow_only_nn:
            original_nnz = snn_graph.nnz

            snn_graph = snn_graph.multiply(nn_connectivity)

            print(f"\n(after computing shared NN)\n"
                  f"Allowing nearest neighbours only reduced the number of "
                  f"shared NN from {original_nnz} to {snn_graph.nnz}.\n")

        if filter:
            # filter out
            # shared nns with low rank (i.e. fewest shared neighbours)
            # or below threshold number of shared neighbours
            snn_graph = filter_by_rank_and_threshold(
                snn_graph,
                max_rank=max_rank,
                threshold=threshold,
                copy=False,
                verbose=False,
            )

        # convert snn_filtered to binary (i.e. connectivity only)
        snn_connections = snn_graph.copy()
        snn_connections.data = np.ones_like(snn_connections.data)

        if self.verbose:
            self._print_csr_info(
                snn_connections,
                "Shared nearest-neighbour (connections only)"
            )
            self._print_csr_info(
                snn_graph,
                "Shared nearest-neighbour (number of shared neighbours as weights)"
            )
            print(f"\nsNN graph data:\n{snn_graph.data}\n")

        return snn_connections, snn_graph

    @timer

    def csr_to_igraph(self,
                      csr_mat: csr_matrix,
                      ) -> igraph.Graph:
        """
        convert a CSR matrix (scipy) into native iGraph format
        """

        self._print_csr_info(csr_mat, "Converting")

        sources, targets = csr_mat.nonzero()
        edgelist = zip(sources.tolist(), targets.tolist())

        return igraph.Graph(edgelist,
                            edge_attrs={"weight": csr_mat.data.tolist()})

    @timer

    def partition(self,
                  resolution: float = 0.7,
                  partition_metric=leidenalg.RBConfigurationVertexPartition,
                  n_iterations: int = 100,
                  seed: int = None,
                  ) -> Tuple[Label, float]:
        """
        partition the graph
        """
        partition = leidenalg.find_partition(
            self.G,
            partition_metric,
            resolution_parameter=resolution,
            weights="weight",
            n_iterations=n_iterations,
            seed=seed,
        )

        label = Label(partition.membership)

        print(f"---- Partitioned BANKSY graph ----\n"
              f"modularity: {partition.modularity :0.2f}\n"
              f"{label.num_labels} unique labels:\n{label.ids}\n")

        return label, partition.modularity

@timer
def median_dist_to_nearest_neighbour(adata: anndata.AnnData,
                                     key: str = "coord_xy"):
    
    '''Finds and returns median cell distance in a graph'''
    nbrs = NearestNeighbors(algorithm='ball_tree').fit(adata.obsm[key])
    distances, indices = nbrs.kneighbors(n_neighbors=1)
    median_cell_distance = np.median(distances)
    print(f"\nMedian distance to closest cell = {median_cell_distance}\n")
    return nbrs
```

---

## initialize_banksy.py

**URL:** http://127.0.0.1:9191/references/code_html/initialize_banksy.html

**Examples:**

Example 1 (python):
```python
"""
initialize the graphs neccesary to run BANKSY for a given number of neighbours,
and vidualize graphs/histograms for QC purposes.

TODO: allow for parameter sweep across multiple num_neighbours settings

Yifei Aug 2023
"""

from typing import Tuple

import anndata

from banksy_utils.plot_utils import plot_edge_histograms, plot_weights, plot_theta_graph
from banksy.main import generate_spatial_weights_fixed_nbrs, median_dist_to_nearest_neighbour


def initialize_banksy(adata: anndata.AnnData,
                      coord_keys: Tuple[str],
                      num_neighbours: int = 15,
                      nbr_weight_decay: str = 'scaled_gaussian',
                      max_m: int = 1,
                      plt_edge_hist: bool = True,
                      plt_nbr_weights: bool = True,
                      plt_agf_angles: bool = False,
                      plt_theta: bool = True
                      ) -> dict:
    '''Main Function that initializes the BANKSY Object as a dictionary
    
    Input Args:
        adata (AnnData): AnnData object containing the data matrix

        num_neighbours or k_geom (int) : The number of neighbours in which the edges,
        weights and theta graph are constructed

        nbr_weight_decay (str): Type of neighbourhood decay function, can be 'scaled_gaussian' or 'reciprocal'

        max_m (int): Maximum order of azimuthal gabor filter, we recommend a default of 1

    
    Optional Args:
        plt_edge (bool): Visualize the edge histogram*

        plt_weight (bool): Visualize the weights graph

        plt_agf_weights (bool): Visualize the AGF weights

        plt_theta (bool): Visualize angles around random cell
    '''

    banksy_dict = {}  # Dictionary containing all the information across different parameter settings during runtime

    weights_graphs = {}  # Sub-dictionary containing weighted graph

    # Find median distance to closest neighbours
    nbrs = median_dist_to_nearest_neighbour(adata, key=coord_keys[2])

    for m in range(max_m + 1):

        weights_graph, distance_graph, theta_graph = generate_spatial_weights_fixed_nbrs(
            adata.obsm[coord_keys[2]],
            m=m,
            num_neighbours=num_neighbours,
            decay_type=nbr_weight_decay,
            nbr_object=nbrs,
            verbose=False,
            max_radius=None
        )

        weights_graphs[m] = weights_graph

        if plt_edge_hist:
            print(f'----- Plotting Edge Histograms for m = {m} -----')
            plot_edge_histograms(
                distance_graph=distance_graph,
                weights_graph=weights_graph,
                decay_type=nbr_weight_decay,
                m=m
            )

    banksy_dict[nbr_weight_decay] = {"weights": weights_graphs}

    if plt_nbr_weights:
        # Plot weights graph (Optional)
        print(f'----- Plotting Weights Graph -----')
        plot_weights(
            adata,
            banksy_dict,
            nbr_weight_decay,
            max_m,
            fig_title=f'Decay Type {nbr_weight_decay}',
            coord_keys=coord_keys
        )

    if plt_agf_angles:
        print(f'----- Plotting Azimuthal Angles -----')
        plot_weights(
            adata,
            banksy_dict,
            nbr_weight_decay,
            max_m,
            fig_title=f'Azimuthal Angles',
            coord_keys=coord_keys,
            theta_graph=theta_graph
        )

    if plt_theta:
        # plot angles of neigbhours around a random cell
        print(f'----- Plotting theta Graph -----')
        plot_theta_graph(
            adata,
            theta_graph,
            coord_keys
        )

    return banksy_dict
```

Example 2 (python):
```python
"""
initialize the graphs neccesary to run BANKSY for a given number of neighbours,
and vidualize graphs/histograms for QC purposes.

TODO: allow for parameter sweep across multiple num_neighbours settings

Yifei Aug 2023
"""

from typing import Tuple

import anndata

from banksy_utils.plot_utils import plot_edge_histograms, plot_weights, plot_theta_graph
from banksy.main import generate_spatial_weights_fixed_nbrs, median_dist_to_nearest_neighbour


def initialize_banksy(adata: anndata.AnnData,
                      coord_keys: Tuple[str],
                      num_neighbours: int = 15,
                      nbr_weight_decay: str = 'scaled_gaussian',
                      max_m: int = 1,
                      plt_edge_hist: bool = True,
                      plt_nbr_weights: bool = True,
                      plt_agf_angles: bool = False,
                      plt_theta: bool = True
                      ) -> dict:
    '''Main Function that initializes the BANKSY Object as a dictionary
    
    Input Args:
        adata (AnnData): AnnData object containing the data matrix

        num_neighbours or k_geom (int) : The number of neighbours in which the edges,
        weights and theta graph are constructed

        nbr_weight_decay (str): Type of neighbourhood decay function, can be 'scaled_gaussian' or 'reciprocal'

        max_m (int): Maximum order of azimuthal gabor filter, we recommend a default of 1

    
    Optional Args:
        plt_edge (bool): Visualize the edge histogram*

        plt_weight (bool): Visualize the weights graph

        plt_agf_weights (bool): Visualize the AGF weights

        plt_theta (bool): Visualize angles around random cell
    '''

    banksy_dict = {}  # Dictionary containing all the information across different parameter settings during runtime

    weights_graphs = {}  # Sub-dictionary containing weighted graph

    # Find median distance to closest neighbours
    nbrs = median_dist_to_nearest_neighbour(adata, key=coord_keys[2])

    for m in range(max_m + 1):

        weights_graph, distance_graph, theta_graph = generate_spatial_weights_fixed_nbrs(
            adata.obsm[coord_keys[2]],
            m=m,
            num_neighbours=num_neighbours,
            decay_type=nbr_weight_decay,
            nbr_object=nbrs,
            verbose=False,
            max_radius=None
        )

        weights_graphs[m] = weights_graph

        if plt_edge_hist:
            print(f'----- Plotting Edge Histograms for m = {m} -----')
            plot_edge_histograms(
                distance_graph=distance_graph,
                weights_graph=weights_graph,
                decay_type=nbr_weight_decay,
                m=m
            )

    banksy_dict[nbr_weight_decay] = {"weights": weights_graphs}

    if plt_nbr_weights:
        # Plot weights graph (Optional)
        print(f'----- Plotting Weights Graph -----')
        plot_weights(
            adata,
            banksy_dict,
            nbr_weight_decay,
            max_m,
            fig_title=f'Decay Type {nbr_weight_decay}',
            coord_keys=coord_keys
        )

    if plt_agf_angles:
        print(f'----- Plotting Azimuthal Angles -----')
        plot_weights(
            adata,
            banksy_dict,
            nbr_weight_decay,
            max_m,
            fig_title=f'Azimuthal Angles',
            coord_keys=coord_keys,
            theta_graph=theta_graph
        )

    if plt_theta:
        # plot angles of neigbhours around a random cell
        print(f'----- Plotting theta Graph -----')
        plot_theta_graph(
            adata,
            theta_graph,
            coord_keys
        )

    return banksy_dict
```

---
