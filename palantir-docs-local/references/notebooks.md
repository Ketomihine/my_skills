# Palantir-Docs-Local - Notebooks

**Pages:** 7

---

## DPT - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/notebooks/comparisons/dpt.html

**Contents:**
- DPT¶
- Download data¶
- Load data¶
- DPT¶
  - Pseudotime¶
  - Branches¶
  - Trends¶

Anndata objects with all the data and metadata are publically avaiable at: https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep[1-3].h5ad. This notebook use replicate 1 (https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep1.h5ad) for illustration.

Description of the anndata object is available at https://s3.amazonaws.com/dp-lab-data-public/palantir/readme

Plot below shows the tSNE map colored using the same color scheme shown in Fig 2

Branches identified by DPT

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (python):
```python
# load modules
import os
import numpy as np
import pandas as pd
import pickle

# Plotting imports
import matplotlib
import matplotlib.pyplot as plt

import palantir
import scanpy as sc
```

Example 3 (unknown):
```unknown
findfont: Font family ['Raleway'] not found. Falling back to DejaVu Sans.
findfont: Font family ['Lato'] not found. Falling back to DejaVu Sans.
```

Example 4 (python):
```python
%matplotlib inline
```

Example 5 (python):
```python
# Load the AnnData object
ad = sc.read('annadata/human_cd34_bm_rep1.h5ad')
colors = pd.Series(ad.uns['cluster_colors'])
ct_colors = pd.Series(ad.uns['ct_colors'])
```

Example 6 (python):
```python
# Set the start / root cell
ad.uns['iroot'] = np.flatnonzero(ad.obs_names == ad.obs['palantir_pseudotime'].idxmin())[0]
```

Example 7 (python):
```python
# PCA, tSNE, diffusion maps and DPT
sc.pp.pca(ad, n_comps=300)
sc.tl.tsne(ad);
sc.pp.neighbors(ad, 50)
sc.tl.diffmap(ad, 10)
sc.tl.dpt(ad, n_dcs=10, n_branchings=3, copy=False)
```

Example 8 (python):
```python
Note that scikit-learn's randomized PCA might not be exactly reproducible across different computational platforms. For exact reproducibility, choose `svd_solver='arpack'.` This will likely become the Scanpy default in the future.
computing PCA with n_comps = 300
    finished (0:00:04.45)
    and added
    'X_pca', the PCA coordinates (adata.obs)
    'PC1', 'PC2', ..., the loadings (adata.var)
    'pca_variance', the variance / eigenvalues (adata.uns)
    'pca_variance_ratio', the variance ratio (adata.uns)
computing tSNE
    using 'X_pca' with n_pcs = 300
    using the 'MulticoreTSNE' package by Ulyanov (2017)
    finished (0:00:51.46) --> added
    'X_tsne', tSNE coordinates (adata.obsm)
computing neighbors
    using 'X_pca' with n_pcs = 300
    computed neighbors (0:00:00.72)
    computed connectivities (0:00:06.74)
    finished (0:00:00.02) --> added to `.uns['neighbors']`
    'distances', distances for each pair of neighbors
    'connectivities', weighted adjacency matrix
computing Diffusion Maps using n_comps=10(=n_dcs)
        initialized `.distances` `.connectivities`
    computed transitions (0:00:00.04)
    eigenvalues of transition matrix
    [1.         0.9849899  0.97812945 0.9549652  0.9394395  0.92903304
     0.9068288  0.90428394 0.8509435  0.8371804 ]
    finished (0:00:00.25) --> added
    'X_diffmap', diffmap coordinates (adata.obsm)
    'diffmap_evals', eigenvalues of transition matrix (adata.uns)
        initialized `.distances` `.connectivities` `.eigen_values` `.eigen_basis` `.distances_dpt`
computing Diffusion Pseudotime using n_dcs=10
    this uses a hierarchical implementation
        detect 3 branchings
        do not consider groups with less than 57 points for splitting
        group 0 score 1.555689 n_points 5780
        branching 1: split group 0
        group 0 score 1.3113303 n_points 63
        group 1 score 1.6766814 n_points 1196
        group 2 score 1.1366823 n_points 562
        group 3 score 1.6420908 n_points 2799
        branching 2: split group 1
        group 0 score 1.3113303 n_points 63
        group 1 score 0.26748806 n_points 5 (too small)
        group 2 score 1.1366823 n_points 562
        group 3 score 1.6420908 n_points 2799
        group 4 score 1.2083104 n_points 970
        group 5 score 1.333738 n_points 151
        group 6 score 1.0511937 n_points 47 (too small)
        branching 3: split group 3
    finished (0:00:04.93) --> added
    'dpt_pseudotime', the pseudotime (adata.obs)
    'dpt_groups', the branching subgroups of dpt (adata.obs)
    'dpt_order', cell order (adata.obs)
```

Example 9 (python):
```python
plt.scatter(ad.obsm['X_tsne'][:, 0], ad.obsm['X_tsne'][:, 1],
           s=3, color=colors[ad.obs['clusters']])
ax = plt.gca()
ax.set_axis_off()
```

Example 10 (python):
```python
plt.scatter(ad.obsm['X_tsne'][:, 0], ad.obsm['X_tsne'][:, 1],
           s=3, c=ad.obs['dpt_pseudotime'], cmap=matplotlib.cm.plasma)
ax = plt.gca()
ax.set_axis_off()
```

Example 11 (python):
```python
branches = ad.obs['dpt_groups'].unique()
dpt_colors = matplotlib.colormaps["hls"](range(len(branches)))
dpt_colors = pd.Series([matplotlib.colors.rgb2hex(rgba) for rgba in dpt_colors], index = branches)
```

Example 12 (python):
```python
plt.scatter(ad.obsm['X_tsne'][:, 0], ad.obsm['X_tsne'][:, 1],
           s=3, color=dpt_colors[ad.obs['dpt_groups'].values])
ax = plt.gca()
ax.set_axis_off()
```

Example 13 (unknown):
```unknown
genes = ['CD34', 'MPO', 'IRF8', 'CD79A', 'GATA1', 'ITGA2B'] + \
    ['CD34', 'SPI1', 'MPO', 'GATA1', 'IRF8', 'CD79B', 'CEBPG', 'CSF1R']
genes = list(set(genes))
```

Example 14 (python):
```python
trends = pd.Series()
```

Example 15 (python):
```python
paths = [('Ery', [0, 5, 4]),  # use the category indices instead of the cluster names
         ('Mono', [0, 3, 8, 9]),
         ('CLP', [0, 2]),
         ('Mega', [0, 5, 6]),
         ('DC', [0, 3, 8, 7])]

_, axs = plt.subplots(ncols=len(paths), figsize=(6, 2.5), gridspec_kw={'wspace': 0.05, 'left': 0.11})
plt.subplots_adjust(left=0.05, right=0.98, top=0.82, bottom=0.2)
for ipath, (descr, path) in enumerate(paths):
    _, data = sc.pl.paga_path(
        ad, path, genes,
        show_node_names=False,
        groups_key='dpt_groups',
        ax=axs[ipath],
        n_avg=50,
        show_yticks=True if ipath==0 else False,
        show_colorbar=False,
        color_map='Greys',
        title='path to\n{} fate'.format(descr),
        return_data=True,
        show=False)
    trends[descr] = data
```

Example 16 (unknown):
```unknown
generating colors for dpt_groups using palette
```

Example 17 (python):
```python
from matplotlib.ticker import FormatStrFormatter
```

Example 18 (python):
```python
genes = ['CD34', 'MPO',  'CD79B', 'ITGA2B', 'CSF1R', 'GATA1']
labels = ['CD34', 'MPO', 'CD79B', 'CD41', 'CSF1R', 'GATA1']

for gene, label in zip(genes, labels):
    fig = plt.figure(figsize=[5, 2])

    ax = plt.gca()

    for l in trends.keys():
        order = trends[l].distance.sort_values().index

        bins = np.ravel(trends[l].distance[order])
        t = np.ravel(trends[l].loc[order, gene])

        # Plot
        plt.scatter(bins, t, color=ct_colors[l], s=5)


    ax.set_title(label)
    ax.set_xlabel('Pseudo-time ordering', fontsize=10)
    ax.yaxis.set_major_formatter(FormatStrFormatter('%.1f'))
    plt.xticks(fontsize=8)
    plt.yticks(fontsize=8)
```

---

## FateID - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/notebooks/comparisons/fateid.html

**Contents:**
- FateID¶
- Download data¶
- Load data¶
- FateID¶
  - Load results¶
  - RaceID clusters¶
  - Fate Biases¶
  - Pseudo-time¶
  - Trends¶

Anndata objects with all the data and metadata are publically avaiable at: https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep[1-3].h5ad. This notebook use replicate 1 (https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep1.h5ad) for illustration.

Description of the anndata object is available at https://s3.amazonaws.com/dp-lab-data-public/palantir/readme

Note: We had used an older version of RaceID/FateID in the manuscript and had not used the recommened parameters. The results with the recommended set of parameters are shown below

We export data and use the FateID R Script to compute the results. The exporting code is shown below

FateID was run with the following R code script

The results from the above run is available at results/fateid

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (python):
```python
# load modules
import os
import numpy as np
import pandas as pd
import pickle

# Plotting imports
import matplotlib
import matplotlib.pyplot as plt

import palantir
import scanpy as sc
```

Example 3 (unknown):
```unknown
findfont: Font family ['Raleway'] not found. Falling back to DejaVu Sans.
findfont: Font family ['Lato'] not found. Falling back to DejaVu Sans.
```

Example 4 (python):
```python
%matplotlib inline
```

Example 5 (python):
```python
# Load the AnnData object
ad = sc.read('annadata/human_cd34_bm_rep1.h5ad')
colors = pd.Series(ad.uns['cluster_colors'])
ct_colors = pd.Series(ad.uns['ct_colors'])
```

Example 6 (python):
```python
# Export data
fateid_dir = 'fateid/'
os.makedirs(fateid_dir, exist_ok=True)

# Genes
counts = pd.DataFrame(ad.raw.X.todense(), index=ad.obs_names, columns=ad.var_names)
pd.DataFrame(counts.T).to_csv(f'{fateid_dir}/counts.csv')
```

Example 7 (unknown):
```unknown
require(RaceID)
require(FateID)

# load data
data <- read.csv("fateid/counts.csv",sep=",",header=TRUE)
rownames(data) <- data[,1]
data <- data[,-1]
data <- t(data)

# RaceID clustering
sc <- SCseq(data)
sc <- filterdata(sc, mintotal=10)
sc <- compdist(sc,metric="logpearson")
sc <- clustexp(sc,samp=1000)
sc <- findoutliers(sc)
sc <- comptsne(sc)


# Fate Bias
markers <- list(Erythrocytes = "HBB", Megakaryocytes = "PF4",  DC = "IRF8", Bcell = "EBF1", Monocytes = "LYZ")

x    <- getfdata(sc)[sc@cluster$features,]
z    <- sc@distances
pa  <- getPart(x,markers,n=50)
y   <- pa$part
tar <- pa$tar

fb  <- fateBias(x,y,tar,z=z,minnr=20,minnrh=20,seed=123)


# Export results
out_dir = 'fateid/'
write.csv(sc@tsne, sprintf("%s/tsne.csv", out_dir))
write.csv(fb$probs, sprintf("%s/probs.csv", out_dir))
write.csv(sc@cluster$kpart, sprintf("%s/clusters.csv", out_dir))
for (i in 1:length(markers)){
    order = fb$tr[sprintf("t%d", i+1)]
    write.csv(order, sprintf("%s/%s_order.csv", out_dir, names(markers)[i]))
}
```

Example 8 (unknown):
```unknown
results/fateid
```

Example 9 (python):
```python
# Load results
res_dir = 'results/fateid/'

fateid_probs = pd.read_csv(res_dir + 'probs.csv', index_col=0)
fateid_probs.columns = [ 'Ery', 'Mega', 'DC', 'CLP', 'Mono']

tsne = pd.read_csv(res_dir + 'tsne.csv', index_col=0)
tsne.columns = ['x', 'y']
tsne.index = fateid_probs.index
```

Example 10 (python):
```python
plt.figure(figsize=[5, 5])
plt.scatter(tsne['x'], tsne['y'],
           s=3, color=colors[ad.obs['clusters']])
ax = plt.gca()
ax.set_axis_off()
```

Example 11 (python):
```python
fig = palantir.plot.FigureGrid(fateid_probs.shape[1], fateid_probs.shape[1])

for br, ax in zip(fateid_probs.columns, fig):
    ax.scatter(tsne.loc[:, 'x'], tsne.loc[:, 'y'], s=3,
              c=fateid_probs.loc[tsne.index, br], vmin=0, vmax=1,
              cmap=matplotlib.cm.plasma)
    ax.set_axis_off()
    ax.set_title(br)
```

Example 12 (python):
```python
from collections import OrderedDict
ct_order = OrderedDict()
for ct in fateid_probs.columns:
    order = pd.read_csv(res_dir + ct+ '_order.csv', index_col=0).iloc[:, 0]
    order = pd.Series(order.index[::-1], index=order)
    ct_order[ct] = order
```

Example 13 (python):
```python
fig = palantir.plot.FigureGrid(fateid_probs.shape[1], fateid_probs.shape[1])

for br, ax in zip(ct_order.keys(), fig):
    order = ct_order[br]
    ax.scatter(tsne.loc[:, 'x'], tsne.loc[:, 'y'], s=3, color='lightgrey')
    ax.scatter(tsne.loc[order.index, 'x'], tsne.loc[order.index, 'y'],
               s=5, c=order, cmap=matplotlib.cm.plasma)
    ax.set_axis_off()
    ax.set_title(br)
```

Example 14 (python):
```python
imputed_data = pd.DataFrame(ad.obsm['MAGIC_imputed_data'],
                           index=ad.obs_names, columns=ad.var_names)
```

Example 15 (python):
```python
from matplotlib.ticker import FormatStrFormatter
```

Example 16 (python):
```python
genes = ['MPO', 'CD79B', 'GATA1', 'CSF1R', 'CSF1R', 'ITGA2B']
labels = ['MPO', 'CD79B', 'GATA1', 'CSF1R', 'CSF1R', 'CD41']

gene_lineages = ['Mono', 'CLP', 'Ery', 'DC', 'DC', 'Mega']
gene_branches = ['Mono', 'CLP', 'Ery', 'pDC', 'cDC', 'Mega']

fig = plt.figure(figsize=[5*3, 2 * 2])
i = 1

for gene, label, l, branch in zip(genes, labels, gene_lineages, gene_branches):
    ax = fig.add_subplot(2, 3, i); i = i + 1

    # FateId
    res = palantir.presults._gam_fit_predict(ct_order[l].values,
                                   imputed_data.loc[ct_order[l].index, gene], None)

    order = ct_order[l].index
    bins = ct_order[l]
    bins = (bins - bins.min()) / (bins.max() - bins.min())
    t = res[0]
    stds = res[1]

    # Plot
    ax.plot(bins, t)#, color=lin_colors[l])
    ax.yaxis.set_major_formatter(FormatStrFormatter('%.1f'))
    ax.fill_between(bins, (t - stds),
            (t + stds), alpha=0.1)#, color=lin_colors[l])
    ax.set_title(f'{label}: {branch}')


    if i < 5 :
        ax.set_xticklabels([])
    else:
        ax.set_xlabel('Pseudo-time ordering', fontsize=10)
    ax.yaxis.set_major_formatter(FormatStrFormatter('%.1f'))
    plt.xticks(fontsize=8)
    plt.yticks(fontsize=8)
```

---

## PAGA - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/notebooks/comparisons/paga.html

**Contents:**
- PAGA¶
- Download data¶
- Load data¶
- PAGA¶
- Graph abstraction¶
  - Trends¶

Anndata objects with all the data and metadata are publically avaiable at: https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep[1-3].h5ad. This notebook use replicate 1 (https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep1.h5ad) for illustration.

Description of the anndata object is available at https://s3.amazonaws.com/dp-lab-data-public/palantir/readme

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (python):
```python
# load modules
import os
import numpy as np
import pandas as pd
import pickle

# Plotting imports
import matplotlib
import matplotlib.pyplot as plt

import palantir
import scanpy as sc
```

Example 3 (unknown):
```unknown
findfont: Font family ['Raleway'] not found. Falling back to DejaVu Sans.
findfont: Font family ['Lato'] not found. Falling back to DejaVu Sans.
```

Example 4 (python):
```python
%matplotlib inline
```

Example 5 (python):
```python
# Load the AnnData object
load_ad = sc.read('annadata/human_cd34_bm_rep1.h5ad')
colors = pd.Series(load_ad.uns['cluster_colors'])
ct_colors = pd.Series(load_ad.uns['ct_colors'])
```

Example 6 (python):
```python
# Start from the counts
ad = sc.AnnData(load_ad.raw.X)
ad.obs_names = load_ad.obs_names
ad.var_names = load_ad.var_names
```

Example 7 (python):
```python
# Preprocess
sc.pp.recipe_zheng17(ad, log=True)
sc.tl.pca(ad)
sc.pp.neighbors(ad, n_neighbors=60)
sc.tl.draw_graph(ad)
sc.tl.louvain(ad, resolution=1.2)
```

Example 8 (python):
```python
running recipe zheng17
filtered out 27 genes that are detected in less than 1 counts
    normalizing by total count per cell
        finished (0:00:00.24): normalized adata.X and added
        'n_counts_all', counts per cell before normalization (adata.obs)
    extracting highly variable genes
    the 1000 top genes correspond to a normalized dispersion cutoff of
        finished (0:00:00.95)
    normalizing by total count per cell
        finished (0:00:00.02): normalized adata.X and added
        'n_counts', counts per cell before normalization (adata.obs)
    ... scale_data: as `zero_center=True`, sparse input is densified and may lead to large memory consumption
    finished (0:00:00.02)
Note that scikit-learn's randomized PCA might not be exactly reproducible across different computational platforms. For exact reproducibility, choose `svd_solver='arpack'.` This will likely become the Scanpy default in the future.
computing PCA with n_comps = 50
    finished (0:00:00.16)
    and added
    'X_pca', the PCA coordinates (adata.obs)
    'PC1', 'PC2', ..., the loadings (adata.var)
    'pca_variance', the variance / eigenvalues (adata.uns)
    'pca_variance_ratio', the variance ratio (adata.uns)
computing neighbors
    using 'X_pca' with n_pcs = 50
    computed neighbors (0:00:00.83)
    computed connectivities (0:00:06.78)
    finished (0:00:00.02) --> added to `.uns['neighbors']`
    'distances', distances for each pair of neighbors
    'connectivities', weighted adjacency matrix
drawing single-cell graph using layout "fa"
    finished (0:00:44.00) --> added
    'X_draw_graph_fa', graph_drawing coordinates (adata.obsm)
running Louvain clustering
    using the "louvain" package of Traag (2017)
    finished (0:00:01.45) --> found 10 clusters and added
    'louvain', the cluster labels (adata.obs, categorical)
```

Example 9 (python):
```python
ax = sc.pl.draw_graph(ad, color=['louvain'], legend_loc='on data')
```

Example 10 (python):
```python
def hex_to_rgb(value):
    value = value.lstrip('#')
    lv = len(value)
    return tuple(int(value[i:i + lv // 3], 16)/255 for i in range(0, lv, lv // 3))
```

Example 11 (unknown):
```unknown
# Palantir colors for comparison
ad.uns['louvain_colors'][0] = hex_to_rgb(colors[0])
ad.uns['louvain_colors'][3] = hex_to_rgb(colors[2])
ad.uns['louvain_colors'][5] = hex_to_rgb(colors[8])
ad.uns['louvain_colors'][7] = hex_to_rgb(colors[5])
ad.uns['louvain_colors'][1] = hex_to_rgb(colors[1])
ad.uns['louvain_colors'][4] = hex_to_rgb(colors[4])
ad.uns['louvain_colors'][6] = hex_to_rgb(colors[3])
ad.uns['louvain_colors'][9] = hex_to_rgb(colors[7])
```

Example 12 (python):
```python
ax = sc.pl.draw_graph(ad, color=['louvain'], legend_loc='on data')
```

Example 13 (python):
```python
sc.tl.paga(ad, groups='louvain')
```

Example 14 (python):
```python
running PAGA
        initialized `.distances` `.connectivities`
    finished (0:00:00.46) --> added
    'paga/connectivities', connectivities adjacency (adata.uns)
    'paga/connectivities_tree', connectivities subtree (adata.uns)
```

Example 15 (python):
```python
ad.uns['iroot'] = np.flatnonzero(ad.obs_names == load_ad.obs['palantir_pseudotime'].idxmin())[0]
```

Example 16 (python):
```python
sc.tl.dpt(ad)
```

Example 17 (python):
```python
WARNING: Trying to run `tl.dpt` without prior call of `tl.diffmap`. Falling back to `tl.diffmap` with default parameters.
computing Diffusion Maps using n_comps=15(=n_dcs)
        initialized `.distances` `.connectivities`
    computed transitions (0:00:00.04)
    eigenvalues of transition matrix
    [1.         0.9932567  0.9862846  0.98253083 0.9780972  0.9741326
     0.9676509  0.9581074  0.9569015  0.9373291  0.93159527 0.92538345
     0.9032845  0.8965749  0.89336187]
    finished (0:00:00.25) --> added
    'X_diffmap', diffmap coordinates (adata.obsm)
    'diffmap_evals', eigenvalues of transition matrix (adata.uns)
        initialized `.distances` `.connectivities` `.eigen_values` `.eigen_basis` `.distances_dpt`
computing Diffusion Pseudotime using n_dcs=10
    finished (0:00:00.00) --> added
    'dpt_pseudotime', the pseudotime (adata.obs)
```

Example 18 (python):
```python
ad_raw = sc.AnnData(load_ad.raw.X)
ad_raw.obs_names = load_ad.obs_names
ad_raw.var_names = load_ad.var_names

# Normalize the data here since raw gets used for trend estimation
sc.pp.log1p(ad_raw)
sc.pp.scale(ad_raw)

ad.raw = ad_raw
```

Example 19 (unknown):
```unknown
... scale_data: as `zero_center=True`, sparse input is densified and may lead to large memory consumption
```

Example 20 (unknown):
```unknown
genes = ['CD34', 'MPO', 'IRF8', 'CD79A', 'GATA1', 'ITGA2B'] + \
    ['CD34', 'SPI1', 'MPO', 'GATA1', 'IRF8', 'CD79B', 'RAG1', 'CEBPG', 'CSF1R']
genes = list(set(genes))
```

Example 21 (python):
```python
trends = pd.Series()
```

Example 22 (python):
```python
paths = [('Ery', [0, 3, 5]),  # use the category indices instead of the cluster names
         ('Mono', [0, 1, 8, 4, 6]),
         ('CLP', [0, 1, 7]),
         ('pDC', [0, 1, 8, 4, 2, 9])]

_, axs = plt.subplots(ncols=len(paths), figsize=(6, 2.5), gridspec_kw={'wspace': 0.05, 'left': 0.11})
plt.subplots_adjust(left=0.05, right=0.98, top=0.82, bottom=0.2)
for ipath, (descr, path) in enumerate(paths):
    _, data = sc.pl.paga_path(
        ad, path, genes,
        show_node_names=False,
        ax=axs[ipath],
        ytick_fontsize=12,
        left_margin=0.15,
        n_avg=50,
        show_yticks=True if ipath==0 else False,
        show_colorbar=False,
        color_map='Greys',
        title='path to\n{} fate'.format(descr[:-1]),
        return_data=True,
        show=False)
    trends[descr] = data
```

Example 23 (python):
```python
genes = ['CD34', 'MPO', 'CD79B', 'GATA1', 'CSF1R', 'ITGA2B']
labels = ['CD34', 'MPO', 'CD79B', 'GATA1', 'CSF1R', 'CD41']

fig = palantir.plot.FigureGrid(6, 6)
layout = ad.obsm['X_draw_graph_fa']
for gene, label, ax in zip(genes, labels, fig):
    ax.scatter(layout[:, 0], layout[:, 1], s=3,
              c=load_ad[:, gene].X, cmap=matplotlib.cm.Spectral_r)
    ax.set_axis_off()
    ax.set_title(label)
```

Example 24 (python):
```python
from matplotlib.ticker import FormatStrFormatter
```

Example 25 (python):
```python
genes = ['CD34', 'MPO',  'CD79B', 'ITGA2B', 'CSF1R', 'GATA1']
labels = ['CD34', 'MPO', 'CD79B', 'CD41', 'CSF1R', 'GATA1']

for gene, label in zip(genes, labels):
    fig = plt.figure(figsize=[5, 2])

    ax = plt.gca()

    for l in trends.keys():
        order = trends[l].distance.sort_values().index

        bins = np.ravel(trends[l].distance[order])
        t = np.ravel(trends[l].loc[order, gene])

        # Plot
        plt.scatter(bins, t, color=ct_colors[l], s=5)


    ax.set_title(label)
    ax.set_xlabel('Pseudo-time ordering', fontsize=10)
    ax.yaxis.set_major_formatter(FormatStrFormatter('%.1f'))
    plt.xticks(fontsize=8)
    plt.yticks(fontsize=8)
```

---

## Slignshot - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/notebooks/comparisons/slignshot.html

**Contents:**
- Slignshot¶
- Download data¶
- Load data¶
- Slingshot¶
  - Load results¶
  - Lineage cells¶
  - Weights¶
  - Trends¶

Anndata objects with all the data and metadata are publically avaiable at: https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep[1-3].h5ad. This notebook use replicate 1 (https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep1.h5ad) for illustration.

Description of the anndata object is available at https://s3.amazonaws.com/dp-lab-data-public/palantir/readme

The following genes were used to determine trends

Multi-scale was computed as described in the sample notebook. Let this object be represented as ms_data

We export the multi-scale data, clusters and gene expression for the above genes and use the Slingshot R Script to compute the results. The exporting code is shown below

R snippet used is shown below was saved as slingshot_wrapper.R

The above script was invoked as shown below

The results from the above run is available at results/slingshot

tSNE map generated using PCA was used in the manuscript. The results are shown below with tSNE generated using scaled diffusion components

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (python):
```python
# load modules
import os
import numpy as np
import pandas as pd
import pickle

# Plotting imports
import matplotlib
import matplotlib.pyplot as plt

import palantir
import scanpy as sc
```

Example 3 (python):
```python
%matplotlib inline
```

Example 4 (python):
```python
# Load the AnnData object
download_url = "https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep1.h5ad"
ad = sc.read('annadata/human_cd34_bm_rep1.h5ad', backup_url=download_url)
colors = pd.Series(ad.uns['cluster_colors'])
ct_colors = pd.Series(ad.uns['ct_colors'])
```

Example 5 (unknown):
```unknown
genes = ['CD79B',
 'SPI1',
 'RAG1',
 'CD34',
 'CEBPG',
 'GATA1',
 'ITGA2B',
 'CD79A',
 'IRF8',
 'CSF1R',
 'MPO',
 'CEBPD']
```

Example 6 (python):
```python
# Export data
slignshot_dir = 'slingshot/'
os.makedirs(slignshot_dir, exist_ok=True)

# Genes
# Expression matrices
pd.DataFrame(ms_data).to_csv(f'{slignshot_dir}/data.csv', index=None, header=None)
pd.DataFrame(ad.obs['clusters']).to_csv(f'{slignshot_dir}/clusters.csv', index=None, header=None)
pd.DataFrame(ad[:, genes].X.T, index=genes, columns=ad.obs_names).to_csv(f'{slignshot_dir}/exprs.csv')
```

Example 7 (unknown):
```unknown
slingshot_wrapper.R
```

Example 8 (python):
```python
library(slingshot)

args <- commandArgs(trailingOnly = TRUE)
out_dir <- args[1]

# Load data
data = read.csv(sprintf("%s/data.csv", out_dir), header=FALSE)
clusters = read.csv(sprintf("%s/clusters.csv", out_dir), header=FALSE)[, 1]
exprs = read.csv(sprintf("%s/exprs.csv", out_dir), row.names=1)


# Slingshot
print('Lineages...')
lin1 <- getLineages(data, clusters, start.clus = 0)
print('Curves...')
crv1 <- getCurves(lin1)
print('Pseudotime...')
pst <- slingPseudotime(crv1)
w <- slingCurveWeights(crv1)
L <- length(slingLineages(crv1))

write.csv(w, sprintf("%s/weights.csv", out_dir))

# Trends for each lineage
print('Gene trends...')
for(l in seq_len(L)){
    print(sprintf("Lineage: %d", l))

    for(gene in rownames(exprs)){
        print(sprintf("Gene: %s", gene))
        y <- exprs[gene, ]
        p <- loess(unlist(y) ~ pst[,l], weights = w[,l])
        pl = predict(p, se=TRUE)
        df = cbind(p$x, p$fitted, qt(0.975,pl$df)*pl$se)
        colnames(df) <- c('Trajectory', 'trends', 'ci')
        write.csv(df, sprintf("%s/Lineage%d_%s.csv", out_dir, l, gene))
    }
}
```

Example 9 (python):
```python
import subprocess

ss_path = 'slingshot/slingshot_wrapper.R'
args = f'Rscript {ss_path} {out_dir}'
print('Running Slingshot using: {}\n'.format(args))
with subprocess.Popen(args,
                      stdout=None, stderr=subprocess.PIPE,
                      shell=True) as p:
    out, err = p.communicate()
```

Example 10 (unknown):
```unknown
results/slingshot
```

Example 11 (python):
```python
import glob
res_dir = 'results/slingshot/'
files = glob.glob(res_dir + 'Lin*.csv')
lineages = pd.Series(files).str.split('/').str.get(-1).str.split('_').str.get(0).unique()
```

Example 12 (python):
```python
# Update trajectory
max_traj = -np.inf
min_traj = np.inf
trends = pd.Series()
for l in lineages:
    trends[l] = pd.Series()
    for gene in genes:
        trends[l][gene] = pd.read_csv(f'{res_dir}{l}_{gene}.csv', index_col=0 )
        if max_traj < trends[l][gene]['Trajectory'].max():
            max_traj = trends[l][gene]['Trajectory'].max()
        if min_traj > trends[l][gene]['Trajectory'].min():
            min_traj = trends[l][gene]['Trajectory'].min()
```

Example 13 (python):
```python
/var/folders/03/f2kf8n8500jd23r44g8fg2cr0000gq/T/ipykernel_20930/2939155888.py:4: FutureWarning: The default dtype for empty Series will be 'object' instead of 'float64' in a future version. Specify a dtype explicitly to silence this warning.
  trends = pd.Series()
/var/folders/03/f2kf8n8500jd23r44g8fg2cr0000gq/T/ipykernel_20930/2939155888.py:6: FutureWarning: The default dtype for empty Series will be 'object' instead of 'float64' in a future version. Specify a dtype explicitly to silence this warning.
  trends[l] = pd.Series()
/var/folders/03/f2kf8n8500jd23r44g8fg2cr0000gq/T/ipykernel_20930/2939155888.py:6: FutureWarning: The default dtype for empty Series will be 'object' instead of 'float64' in a future version. Specify a dtype explicitly to silence this warning.
  trends[l] = pd.Series()
/var/folders/03/f2kf8n8500jd23r44g8fg2cr0000gq/T/ipykernel_20930/2939155888.py:6: FutureWarning: The default dtype for empty Series will be 'object' instead of 'float64' in a future version. Specify a dtype explicitly to silence this warning.
  trends[l] = pd.Series()
/var/folders/03/f2kf8n8500jd23r44g8fg2cr0000gq/T/ipykernel_20930/2939155888.py:6: FutureWarning: The default dtype for empty Series will be 'object' instead of 'float64' in a future version. Specify a dtype explicitly to silence this warning.
  trends[l] = pd.Series()
```

Example 14 (python):
```python
vmin = np.inf; vmax = -np.inf;
for l in lineages:
    pt = trends[l][gene].Trajectory
    vmin = np.min([vmin, pt.min()])
    vmax = np.max([vmax, pt.max()])
```

Example 15 (python):
```python
tsne = pd.DataFrame(ad.obsm['tsne'], index=ad.obs_names, columns=['x', 'y'])
```

Example 16 (python):
```python
plt.figure(figsize=[5, 5])
plt.scatter(tsne.loc[:, 'x'], tsne.loc[:, 'y'], s=5,
           color=colors[ad.obs['clusters']])
ax = plt.gca()
ax.set_axis_off()
```

Example 17 (python):
```python
fig = palantir.plot.FigureGrid(len(lineages), len(lineages))
for ax, l in zip(fig, lineages):
    pt = trends[l][gene].Trajectory
    ax.scatter(tsne.loc[:, 'x'], tsne.loc[:, 'y'], s=5, color='lightgrey')
    ax.scatter(tsne.loc[pt.index, 'x'],
              tsne.loc[pt.index, 'y'], s=5, c=pt,
    cmap=matplotlib.cm.plasma, vmin=vmin, vmax=vmax)
    ax.set_axis_off()
    ax.set_title(l)
```

Example 18 (python):
```python
weights =  pd.read_csv(f'{res_dir}/weights.csv', index_col=0)
weights.index = ad.obs_names
weights.columns = lineages
```

Example 19 (python):
```python
fig = palantir.plot.FigureGrid(len(lineages), len(lineages))
for ax, l in zip(fig, lineages):
    ax.scatter(tsne.loc[weights.index, 'x'],
              tsne.loc[weights.index, 'y'], s=5, c=weights.loc[:, l],
    cmap=matplotlib.cm.plasma)
    ax.set_axis_off()
    ax.set_title(l)
```

Example 20 (python):
```python
lin_colors = pd.Series()
lin_colors['Lineage1'] = ct_colors['Mono']
lin_colors['Lineage2'] = ct_colors['DC']
lin_colors['Lineage3'] = ct_colors['Ery']
lin_colors['Lineage4'] = ct_colors['CLP']
```

Example 21 (python):
```python
/var/folders/03/f2kf8n8500jd23r44g8fg2cr0000gq/T/ipykernel_20930/524122733.py:1: FutureWarning: The default dtype for empty Series will be 'object' instead of 'float64' in a future version. Specify a dtype explicitly to silence this warning.
  lin_colors = pd.Series()
```

Example 22 (python):
```python
from matplotlib.ticker import FormatStrFormatter
```

Example 23 (python):
```python
genes = ['MPO', 'CD79B', 'GATA1', 'CSF1R', 'CSF1R', 'ITGA2B']
labels = ['MPO', 'CD79B', 'GATA1', 'CSF1R', 'CSF1R', 'CD41']

gene_lineages = ['Lineage1', 'Lineage4', 'Lineage3',  'Lineage2', 'Lineage2', 'Lineage3',]
gene_branches = ['Mono', 'CLP', 'Ery',  'pDC', 'cDC', 'Mega',]



fig = plt.figure(figsize=[5*3, 2 * 2])
i = 1

for gene, label, l, branch in zip(genes, labels, gene_lineages, gene_branches):
    ax = fig.add_subplot(2, 3, i); i = i + 1

    # Slingshot
    order = trends[l][gene].Trajectory.sort_values().index
    bins = np.ravel(trends[l][gene].Trajectory[order])
    bins = (bins - min_traj) / (max_traj - min_traj)
    t = np.ravel(trends[l][gene].trends[order])
    stds = np.ravel(trends[l][gene].ci[order])

    # Plot
    ax.plot(bins, t)#, color=lin_colors[l])
    ax.fill_between(bins, (t - stds),
            (t + stds), alpha=0.1)#, color=lin_colors[l])
    ax.set_title(f'{label}: {branch}')

    if i < 5 :
        ax.set_xticklabels([])
    else:
        ax.set_xlabel('Pseudo-time ordering', fontsize=10)
    ax.yaxis.set_major_formatter(FormatStrFormatter('%.1f'))
    plt.xticks(fontsize=8)
    plt.yticks(fontsize=8)
```

---

## Access and Analyze scanpy anndata Objects from a Manuscript - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/notebooks/manuscript_data.html

**Contents:**
- Access and Analyze scanpy anndata Objects from a Manuscript¶
- Python Code for Data Access:¶
- Converting anndata Objects to Seurat Objects Using R¶

This guide provides steps to access and analyze the scanpy anndata objects associated with a recent manuscript. These objects are essential for computational biologists and data scientists working in genomics and related fields. There are three replicates available for download:

Each anndata object contains several elements crucial for comprehensive data analysis:

.X: Filtered, normalized, and log-transformed count matrix.

.raw: Original, filtered raw count matrix.

.obsm['MAGIC_imputed_data']: Imputed count matrix using MAGIC algorithm.

.obsm['tsne']: t-SNE maps (as presented in the manuscript), generated using scaled diffusion components.

.obs['clusters']: Cell clustering information.

.obs['palantir_pseudotime']: Cell pseudo-time ordering, as determined by Palantir.

.obs['palantir_diff_potential']: Palantir-determined differentiation potential of cells.

.obsm['palantir_branch_probs']: Probabilities of cells branching into different lineages, according to Palantir.

.uns['palantir_branch_probs_cell_types']: Labels for Palantir branch probabilities.

.uns['ct_colors']: Color codes for cell types, as used in the manuscript.

.uns['cluster_colors']: Color codes for cell clusters, as used in the manuscript.

For researchers working with R and Seurat, the process to convert anndata objects to Seurat objects involves the following steps:

Set Up R Environment and Libraries:

Load the necessary libraries: Seurat and anndata.

Download and Read the Data:

Use curl::curl_download to download the anndata from the provided URLs.

Read the data using the read_h5ad method from the anndata library.

Create Seurat Objects:

Use the CreateSeuratObject function to convert the data into Seurat objects, incorporating counts and metadata from the anndata object.

Transfer additional data like tSNE embeddings, imputed gene expressions, and cell fate probabilities into the appropriate slots in the Seurat object.

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (unknown):
```unknown
scanpy anndata
```

Example 3 (unknown):
```unknown
scanpy anndata
```

Example 4 (unknown):
```unknown
.obsm['MAGIC_imputed_data']
```

Example 5 (unknown):
```unknown
.obsm['tsne']
```

Example 6 (unknown):
```unknown
.obs['clusters']
```

Example 7 (unknown):
```unknown
.obs['palantir_pseudotime']
```

Example 8 (unknown):
```unknown
.obs['palantir_diff_potential']
```

Example 9 (unknown):
```unknown
.obsm['palantir_branch_probs']
```

Example 10 (unknown):
```unknown
.uns['palantir_branch_probs_cell_types']
```

Example 11 (unknown):
```unknown
.uns['ct_colors']
```

Example 12 (unknown):
```unknown
.uns['cluster_colors']
```

Example 13 (python):
```python
import scanpy as sc

# Read in the data, with backup URLs provided
adata_Rep1 = sc.read(
    "../data/human_cd34_bm_rep1.h5ad",
    backup_url="https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep1.h5ad",
)
adata_Rep2 = sc.read(
    "../data/human_cd34_bm_rep2.h5ad",
    backup_url="https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep2.h5ad",
)
adata_Rep3 = sc.read(
    "../data/human_cd34_bm_rep3.h5ad",
    backup_url="https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep3.h5ad",
)
```

Example 14 (unknown):
```unknown
AnnData object with n_obs × n_vars = 5780 × 14651
    obs: 'clusters', 'palantir_pseudotime', 'palantir_diff_potential'
    uns: 'cluster_colors', 'ct_colors', 'palantir_branch_probs_cell_types'
    obsm: 'tsne', 'MAGIC_imputed_data', 'palantir_branch_probs'
```

Example 15 (unknown):
```unknown
AnnData object with n_obs × n_vars = 6501 × 14913
    obs: 'clusters', 'palantir_pseudotime', 'palantir_diff_potential'
    uns: 'cluster_colors', 'ct_colors', 'palantir_branch_probs_cell_types'
    obsm: 'tsne', 'MAGIC_imputed_data', 'palantir_branch_probs'
```

Example 16 (unknown):
```unknown
AnnData object with n_obs × n_vars = 12046 × 14044
    obs: 'clusters', 'palantir_pseudotime', 'palantir_diff_potential'
    uns: 'cluster_colors', 'ct_colors', 'palantir_branch_probs_cell_types'
    obsm: 'tsne', 'MAGIC_imputed_data', 'palantir_branch_probs'
```

Example 17 (unknown):
```unknown
curl::curl_download
```

Example 18 (unknown):
```unknown
CreateSeuratObject
```

Example 19 (python):
```python
# this cell only exists to allow running R code inside this python notebook using a conda kernel
import sys
import os

# Get the path to the python executable
python_executable_path = sys.executable

# Extract the path to the environment from the path to the python executable
env_path = os.path.dirname(os.path.dirname(python_executable_path))

print(
    f"Conda env path: {env_path}\n"
    "Please make sure you have R installed in the conda environment."
)

os.environ['R_HOME'] = os.path.join(env_path, 'lib', 'R')

%load_ext rpy2.ipython
```

Example 20 (python):
```python
%%R
library(Seurat)
library(anndata)

create_seurat <- function(url) {
  file_path <- sub("https://s3.amazonaws.com/dp-lab-data-public/palantir/", "../data/", url)
  if (!file.exists(file_path)) {
    curl::curl_download(url, file_path)
  }
  data <- read_h5ad(file_path)

  seurat_obj <- CreateSeuratObject(
    counts = t(data$X),
    meta.data = data$obs,
    project = "CD34+ Bone Marrow Cells"
  )
  tsne_data <- data$obsm[["tsne"]]
  rownames(tsne_data) <- rownames(data$obs)
  colnames(tsne_data) <- c("tSNE_1", "tSNE_2")
  seurat_obj[["tsne"]] <- CreateDimReducObject(
    embeddings = tsne_data,
    key = "tSNE_"
  )
  imputed_data <- t(data$obsm[["MAGIC_imputed_data"]])
  colnames(imputed_data) <- rownames(data$obs)
  rownames(imputed_data) <- rownames(data$var)
  seurat_obj[["MAGIC_imputed"]] <- CreateAssayObject(counts = imputed_data)
  fate_probs <- as.data.frame(data$obsm[["palantir_branch_probs"]])
  colnames(fate_probs) <- data$uns[["palantir_branch_probs_cell_types"]]
  rownames(fate_probs) <- rownames(data$obs)
  seurat_obj <- AddMetaData(seurat_obj, metadata = fate_probs)

  return(seurat_obj)
}

human_cd34_bm_Rep1 <- create_seurat("https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep1.h5ad")
human_cd34_bm_Rep2 <- create_seurat("https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep2.h5ad")
human_cd34_bm_Rep3 <- create_seurat("https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep3.h5ad")
```

Example 21 (python):
```python
R[write to console]: Loading required package: SeuratObject

R[write to console]: Loading required package: sp

R[write to console]:
Attaching package: ‘SeuratObject’


R[write to console]: The following object is masked from ‘package:base’:

    intersect
```

Example 22 (unknown):
```unknown
WARNING: The R package "reticulate" only fixed recently
    an issue that caused a segfault when used with rpy2:
    https://github.com/rstudio/reticulate/pull/1188
    Make sure that you use a version of that package that includes
    the fix.
```

Example 23 (python):
```python
R[write to console]:
Attaching package: ‘anndata’


R[write to console]: The following object is masked from ‘package:SeuratObject’:

    Layers


R[write to console]: Warning:
R[write to console]:  Feature names cannot have underscores ('_'), replacing with dashes ('-')

R[write to console]: Warning:
R[write to console]:  Data is of class matrix. Coercing to dgCMatrix.

R[write to console]: Warning:
R[write to console]:  Feature names cannot have underscores ('_'), replacing with dashes ('-')

R[write to console]: Warning:
R[write to console]:  Feature names cannot have underscores ('_'), replacing with dashes ('-')

R[write to console]: Warning:
R[write to console]:  Feature names cannot have underscores ('_'), replacing with dashes ('-')

R[write to console]: Warning:
R[write to console]:  Data is of class matrix. Coercing to dgCMatrix.

R[write to console]: Warning:
R[write to console]:  Feature names cannot have underscores ('_'), replacing with dashes ('-')

R[write to console]: Warning:
R[write to console]:  Feature names cannot have underscores ('_'), replacing with dashes ('-')

R[write to console]: Warning:
R[write to console]:  Feature names cannot have underscores ('_'), replacing with dashes ('-')

R[write to console]: Warning:
R[write to console]:  Data is of class matrix. Coercing to dgCMatrix.

R[write to console]: Warning:
R[write to console]:  Feature names cannot have underscores ('_'), replacing with dashes ('-')

R[write to console]: Warning:
R[write to console]:  Feature names cannot have underscores ('_'), replacing with dashes ('-')
```

Example 24 (unknown):
```unknown
%%R

human_cd34_bm_Rep1
```

Example 25 (python):
```python
An object of class Seurat
29302 features across 5780 samples within 2 assays
Active assay: RNA (14651 features, 0 variable features)
 1 layer present: counts
 1 other assay present: MAGIC_imputed
 1 dimensional reduction calculated: tsne
```

Example 26 (unknown):
```unknown
%%R

human_cd34_bm_Rep2
```

Example 27 (python):
```python
An object of class Seurat
29826 features across 6501 samples within 2 assays
Active assay: RNA (14913 features, 0 variable features)
 1 layer present: counts
 1 other assay present: MAGIC_imputed
 1 dimensional reduction calculated: tsne
```

Example 28 (unknown):
```unknown
%%R

human_cd34_bm_Rep3
```

Example 29 (python):
```python
An object of class Seurat
28088 features across 12046 samples within 2 assays
Active assay: RNA (14044 features, 0 variable features)
 1 layer present: counts
 1 other assay present: MAGIC_imputed
 1 dimensional reduction calculated: tsne
```

Example 30 (unknown):
```unknown
scanpy anndata
```

---

## Palantir Basic Tutorial - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/notebooks/Palantir_sample_notebook.html

**Contents:**
- Palantir Basic Tutorial¶
- Table of contents¶
  - Introduction¶
  - Imports¶
  - Loading data¶
  - Data processing¶
- Normalization¶
- Highly variable gene selection¶
- PCA¶
- Diffusion maps¶
- Visualization¶
- MAGIC imputation¶
- Diffusion maps visualization¶
  - Running Palantir¶
  - Visualizing Palantir results¶
  - Gene expression trends¶
  - Clustering
  - Save results¶

Visualizing Palantir results

Gene expression trends

Clustering of gene expression trends

Palantir is an algorithm to align cells along differentiation trajectories. Palantir models differentiation as a stochastic process where stem cells differentiate to terminally differentiated cells by a series of steps through a low dimensional phenotypic manifold. Palantir effectively captures the continuity in cell states and the stochasticity in cell fate determination.

See our manuscript for more details.

We recommend the use of scanpy Anndata objects as the preferred mode of loading and filtering data.

A sample RNA-seq csv data is available at . This sample data will be used to demonstrate the utilization and capabilities of the Palantir package. This dataset contains ~4k cells and ~16k genes and is pre-filtered. Check the scanpy introductory tutorial for filtering cells and genes.

NOTE: Counts are assumed to the normalized. If you have already normalized the data, skip past the Normalization section

Normalize the data for molecule count distribution using the scanpy interface

We recommend that the data be log transformed. Note that, some datasets show better signal in the linear scale while others show stronger signal in the log scale.

The function below uses a pseudocount of 0.1 instead of 1.

Highly variable gene selection can also be performed using the scanpy interface

PCA is the first step in data processing for Palantir. This representation is necessary to overcome the extensive dropouts that are pervasive in single cell RNA-seq data.

Rather than use a fixed number of PCs, we recommend the use of components that explain 85% of the variance in the data after highly variable gene selection.

Palantir next determines the diffusion maps of the data as an estimate of the low dimensional phenotypic manifold of the data.

The low dimensional embeddeing of the data is estimated based on the eigen gap using the following function

If you are specifying the number of eigen vectors manually in the above step, please ensure that the specified parameter is > 2

In the manuscript, we used tSNE projection using diffusion components to visualize the data. We now recommend the use of force-directed layouts for visualization of trajectories. Force-directed layouts can be computed by the same adaptive kernel used for determining diffusion maps.

scanpy can be used to compute force directed layouts. We recommened the use of the diffusion kernel (see below) for computing force directed layouts Force Atlas package should be installed for this analysis and can be installed using conda install -c conda-forge fa2. Note that fa2 is not supported by python3.9

UMAPs are a good alternative to visualize trajectories in addition to force directed layouts.

MAGIC is an imputation technique developed in the Pe’er lab for single cell data imputation. Palantir uses MAGIC to impute the data for visualization and determining gene expression trends.

Gene expression can be visualized on umaps using the scanpy functions. The genes parameter is an string iterable of genes, which are a subset of the expression of column names. The below function plots the expression of HSC gene CD34, myeloid gene MPO and erythroid precursor gene GATA1 and dendritic cell gene IRF8.

The computed diffusion components can be visualized with the following snippet.

Palantir can be run by specifying an approxiate early cell.

Palantir can automatically determine the terminal states as well. In this dataset, we know the terminal states and we will set them using the terminal_states parameter

The start cell for this dataset was chosen based on high expression of CD34.

The cells can be highlighted on the UMAP map using the highlight_cells_on_umap function

Palantir generates the following results

Pseudotime: Pseudo time ordering of each cell

Terminal state probabilities: Matrix of cells X terminal states. Each entry represents the probability of the corresponding cell reaching the respective terminal state

Entropy: A quantiative measure of the differentiation potential of each cell computed as the entropy of the multinomial terminal state probabilities

Palantir results can be visualized on the tSNE or UMAP using the plot_palantir_results function

Terminal state probability distributions of individual cells can be visualized using the plot_terminal_state_probs function

Gene expression trends over pseudotime provide insights into the dynamic behavior of genes during cellular development or progression. By examining these trends, we can uncover the timing of gene expression changes and identify pivotal regulators of cellular states. Palantir provides tools for computing these gene expression trends.

Here, we’ll outline the steps to compute gene trends over pseudotime using Palantir.

Selecting cells of a specific trend

Before computing the gene expression trends, we first need to select cells associated with a specific branch of the pseudotime trajectory. We accomplish this by using the select_branch_cells function. The parameters q and eps are used to control the selection’s tolerance. Select small values >=0 to be more sringent and larger values <1 to select more cells.

Visualizing the branch selection

Once the cells are selected, it’s often helpful to visualize the selection on the pseudotime trajectory to ensure we’ve isolated the correct cells for our specific trend. We can do this using the plot_branch_selection function:

To visualize a trajectory on the UMAP, we interpolate the UMAP coordinates of cells specific to each branch across pseudotime, enabling us to draw a continuous path.

The appearence of this plot is can be adjusted:

To plot multiple branches use the plot_trajectories with similar customizability. It’s default coloring is "palantir_pseudotime" since the overlapping branch masks are hard to vizualize.

Palantir uses Mellon Function Estimator to determine the gene expression trends along different lineages. The marker trends can be determined using the following snippet. This computes the trends for all lineages. A subset of lineages can be used using the lineages parameter.

The determined trends can be visualized with the plot_gene_trends function. A separate panel is generated for each gene

Alternatively, the trends can be visualized on a heatmap using

To inspect the trend of single genes you can use the plot_trend function. This plots the continous trend over the expression values of the individual cells. Omit the parameter position_layer="MAGIC_imputed_data" to show the inumputed log-expression values per cell instead.

Gene expression trends can be clustered and visualized using the following snippet. As an example, the first 1000 genes along the erythroid genes are clustered

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (python):
```python
import palantir
import scanpy as sc
import pandas as pd
import os

# Plotting
import matplotlib
import matplotlib.pyplot as plt

# warnings
import warnings
from numba.core.errors import NumbaDeprecationWarning

warnings.filterwarnings(action="ignore", category=NumbaDeprecationWarning)
warnings.filterwarnings(
    action="ignore", module="scanpy", message="No data for colormapping"
)

# Inline plotting
%matplotlib inline
```

Example 3 (python):
```python
# Load sample data
data_dir = os.path.expanduser("./")
download_url = "https://dp-lab-data-public.s3.amazonaws.com/palantir/marrow_sample_scseq_counts.h5ad"
file_path = os.path.join(data_dir, "marrow_sample_scseq_counts.h5ad")
ad = sc.read(file_path, backup_url=download_url)
ad
```

Example 4 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4142 × 16106
```

Example 5 (unknown):
```unknown
Normalization
```

Example 6 (python):
```python
sc.pp.normalize_per_cell(ad)
```

Example 7 (unknown):
```unknown
pseudocount
```

Example 8 (unknown):
```unknown
palantir.preprocess.log_transform(ad)
```

Example 9 (python):
```python
sc.pp.highly_variable_genes(ad, n_top_genes=1500, flavor="cell_ranger")
```

Example 10 (python):
```python
# Note in the manuscript, we did not use highly variable genes but scanpy by default uses only highly variable genes
sc.pp.pca(ad)
```

Example 11 (unknown):
```unknown
AnnData object with n_obs × n_vars = 4142 × 16106
    obs: 'n_counts'
    var: 'highly_variable', 'means', 'dispersions', 'dispersions_norm'
    uns: 'hvg', 'pca'
    obsm: 'X_pca'
    varm: 'PCs'
```

Example 12 (unknown):
```unknown
# Run diffusion maps
dm_res = palantir.utils.run_diffusion_maps(ad, n_components=5)
```

Example 13 (unknown):
```unknown
ms_data = palantir.utils.determine_multiscale_space(ad)
```

Example 14 (unknown):
```unknown
Force Atlas
```

Example 15 (unknown):
```unknown
conda install -c conda-forge fa2
```

Example 16 (python):
```python
sc.pp.neighbors(ad)
sc.tl.umap(ad)
```

Example 17 (python):
```python
# Use scanpy functions to visualize umaps or FDL
sc.pl.embedding(
    ad,
    basis="umap",
    frameon=False,
)
```

Example 18 (unknown):
```unknown
imputed_X = palantir.utils.run_magic_imputation(ad)
```

Example 19 (unknown):
```unknown
/fh/fast/setty_m/user/dotto/mamba/envs/da2/lib/python3.10/site-packages/joblib/externals/loky/backend/fork_exec.py:38: RuntimeWarning: os.fork() was called. os.fork() is incompatible with multithreaded code, and JAX is multithreaded, so this will likely lead to a deadlock.
  pid = os.fork()
```

Example 20 (python):
```python
sc.pl.embedding(
    ad,
    basis="umap",
    layer="MAGIC_imputed_data",
    color=["CD34", "MPO", "GATA1", "IRF8"],
    frameon=False,
)
plt.show()
```

Example 21 (python):
```python
palantir.plot.plot_diffusion_components(ad)
plt.show()
```

Example 22 (unknown):
```unknown
terminal_states
```

Example 23 (python):
```python
terminal_states = pd.Series(
    ["DC", "Mono", "Ery"],
    index=["Run5_131097901611291", "Run5_134936662236454", "Run4_200562869397916"],
)
```

Example 24 (unknown):
```unknown
highlight_cells_on_umap
```

Example 25 (python):
```python
palantir.plot.highlight_cells_on_umap(ad, terminal_states)
plt.show()
```

Example 26 (unknown):
```unknown
start_cell = "Run5_164698952452459"
pr_res = palantir.core.run_palantir(
    ad, start_cell, num_waypoints=500, terminal_states=terminal_states
)
```

Example 27 (unknown):
```unknown
Sampling and flocking waypoints...
Time for determining waypoints: 0.0031865517298380534 minutes
Determining pseudotime...
Shortest path distances using 30-nearest neighbor graph...
```

Example 28 (unknown):
```unknown
/fh/fast/setty_m/user/dotto/mamba/envs/da2/lib/python3.10/site-packages/joblib/externals/loky/backend/fork_exec.py:38: RuntimeWarning: os.fork() was called. os.fork() is incompatible with multithreaded code, and JAX is multithreaded, so this will likely lead to a deadlock.
  pid = os.fork()
```

Example 29 (unknown):
```unknown
Time for shortest paths: 0.208814803759257 minutes
Iteratively refining the pseudotime...
Correlation at iteration 1: 0.9999
Entropy and branch probabilities...
Markov chain construction...
Computing fundamental matrix and absorption probabilities...
Project results to all cells...
```

Example 30 (unknown):
```unknown
plot_palantir_results
```

Example 31 (python):
```python
palantir.plot.plot_palantir_results(ad, s=3)
plt.show()
```

Example 32 (unknown):
```unknown
plot_terminal_state_probs
```

Example 33 (python):
```python
cells = [
    "Run5_164698952452459",
    "Run5_170327461775790",
    "Run4_121896095574750",
]
palantir.plot.plot_terminal_state_probs(ad, cells)
plt.show()
```

Example 34 (python):
```python
palantir.plot.highlight_cells_on_umap(ad, cells)
plt.show()
```

Example 35 (unknown):
```unknown
select_branch_cells
```

Example 36 (unknown):
```unknown
masks = palantir.presults.select_branch_cells(ad, q=.01, eps=.01)
```

Example 37 (unknown):
```unknown
plot_branch_selection
```

Example 38 (python):
```python
palantir.plot.plot_branch_selection(ad)
plt.show()
```

Example 39 (unknown):
```unknown
palantir.plot.plot_trajectory(ad, "Ery")
```

Example 40 (unknown):
```unknown
[2024-05-15 13:27:43,708] [INFO    ] Using sparse Gaussian Process since n_landmarks (50) < n_samples (1,564) and rank = 1.0.
[2024-05-15 13:27:43,709] [INFO    ] Using covariance function Matern52(ls=1.0679415702819823).
[2024-05-15 13:27:43,733] [INFO    ] Computing 50 landmarks with k-means clustering.
```

Example 41 (unknown):
```unknown
<Axes: title={'center': 'Branch: Ery'}>
```

Example 42 (unknown):
```unknown
palantir.plot.plot_trajectory(
    ad, # your anndata
    "DC", # the branch to plot
    cell_color="palantir_entropy", # the ad.obs colum to color the cells by
    n_arrows=10, # the number of arrow heads along the path
    color="red", # the color of the path and arrow heads
    scanpy_kwargs=dict(cmap="viridis"), # arguments passed to scanpy.pl.embedding
    arrowprops=dict(arrowstyle="->,head_length=.5,head_width=.5", lw=3), # appearance of the arrow heads
    lw=3, # thickness of the path
    pseudotime_interval=(0, .9), # interval of the pseudotime to cover with the path
)
```

Example 43 (unknown):
```unknown
[2025-04-08 15:07:03,359] [INFO    ] Using sparse Gaussian Process since n_landmarks (50) < n_samples (1,903) and rank = 1.0.
[2025-04-08 15:07:03,360] [INFO    ] Using covariance function Matern52(ls=1.0882231712341308).
[2025-04-08 15:07:03,383] [INFO    ] Computing 50 landmarks with k-means clustering (random_state=42).
[2025-04-08 15:07:03,802] [INFO    ] Sigma interpreted as element-wise standard deviation.
```

Example 44 (unknown):
```unknown
<Axes: title={'center': 'Branch: DC'}, xlabel='UMAP1', ylabel='UMAP2'>
```

Example 45 (unknown):
```unknown
plot_trajectories
```

Example 46 (unknown):
```unknown
"palantir_pseudotime"
```

Example 47 (python):
```python
palantir.plot.plot_trajectories(ad, pseudotime_interval=(0, .9))
# When using cell_color="branch_selection" be aware of the overlap between branches:
palantir.plot.plot_trajectories(ad, cell_color = "branch_selection", pseudotime_interval=(0, .9))
plt.show()
```

Example 48 (unknown):
```unknown
gene_trends = palantir.presults.compute_gene_trends(
    ad,
    expression_key="MAGIC_imputed_data",
)
```

Example 49 (unknown):
```unknown
Ery
[2024-05-15 13:27:46,561] [INFO    ] Using sparse Gaussian Process since n_landmarks (500) < n_samples (1,564) and rank = 1.0.
[2024-05-15 13:27:46,562] [INFO    ] Using covariance function Matern52(ls=1.0).
DC
[2024-05-15 13:27:48,515] [INFO    ] Using sparse Gaussian Process since n_landmarks (500) < n_samples (1,943) and rank = 1.0.
[2024-05-15 13:27:48,516] [INFO    ] Using covariance function Matern52(ls=1.0).
Mono
[2024-05-15 13:27:49,801] [INFO    ] Using sparse Gaussian Process since n_landmarks (500) < n_samples (2,541) and rank = 1.0.
[2024-05-15 13:27:49,803] [INFO    ] Using covariance function Matern52(ls=1.0).
```

Example 50 (unknown):
```unknown
plot_gene_trends
```

Example 51 (python):
```python
genes = ["CD34", "MPO", "GATA1", "IRF8"]
palantir.plot.plot_gene_trends(ad, genes)
plt.show()
```

Example 52 (python):
```python
palantir.plot.plot_gene_trend_heatmaps(ad, genes)
plt.show()
```

Example 53 (unknown):
```unknown
position_layer="MAGIC_imputed_data"
```

Example 54 (python):
```python
palantir.plot.plot_trend(ad, "Ery", "KLF1", color="n_counts", position_layer="MAGIC_imputed_data")
plt.show()
```

Example 55 (unknown):
```unknown
more_genes = ad.var_names[:1000]
communities = palantir.presults.cluster_gene_trends(ad, "Ery", more_genes)
```

Example 56 (python):
```python
/fh/fast/setty_m/user/dotto/mamba/envs/da2/lib/python3.10/site-packages/anndata/_core/anndata.py:430: FutureWarning: The dtype argument is deprecated and will be removed in late 2024.
  warnings.warn(
/fh/fast/setty_m/user/dotto/mamba/envs/da2/lib/python3.10/site-packages/palantir/presults.py:481: FutureWarning: In the future, the default backend for leiden will be igraph instead of leidenalg.

 To achieve the future defaults please pass: flavor="igraph" and n_iterations=2.  directed must also be False to work with igraph's implementation.
  sc.tl.leiden(gt_ad, **kwargs)
```

Example 57 (python):
```python
palantir.plot.plot_gene_trend_clusters(ad, "Ery")
plt.show()
```

Example 58 (unknown):
```unknown
file_path = os.path.join(data_dir, "marrow_sample_scseq_processed.h5ad")
ad.write(file_path)
```

Example 59 (unknown):
```unknown
scanpy anndata
```

---

## Monocle 2 - Palantir 1.4.1 documentation

**URL:** http://127.0.0.1:9160/notebooks/comparisons/monocle2.html

**Contents:**
- Monocle 2¶
- Download data¶
- Load data¶
- Monocle 2¶
  - Load results¶
  - States¶
  - Gene expression¶

Anndata objects with all the data and metadata are publically avaiable at: https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep[1-3].h5ad. This notebook use replicate 1 (https://s3.amazonaws.com/dp-lab-data-public/palantir/human_cd34_bm_rep1.h5ad) for illustration.

Description of the anndata object is available at https://s3.amazonaws.com/dp-lab-data-public/palantir/readme

We export data and use the Monocle2 R Script to compute the results. The exporting code is shown below

R snippet used is shown below was saved as monocle_wrapper.R

The above script was invoked as shown below

The results from the above run is available at results/monocle2

**Examples:**

Example 1 (unknown):
```unknown
scanpy anndata
```

Example 2 (python):
```python
# load modules
import os
import numpy as np
import pandas as pd
import pickle

# Plotting imports
import matplotlib
import matplotlib.pyplot as plt

import palantir
import scanpy as sc
```

Example 3 (unknown):
```unknown
findfont: Font family ['Raleway'] not found. Falling back to DejaVu Sans.
findfont: Font family ['Lato'] not found. Falling back to DejaVu Sans.
```

Example 4 (python):
```python
%matplotlib inline
```

Example 5 (python):
```python
# Load the AnnData object
ad = sc.read('annadata/human_cd34_bm_rep1.h5ad')
colors = pd.Series(ad.uns['cluster_colors'])
ct_colors = pd.Series(ad.uns['ct_colors'])
```

Example 6 (python):
```python
boundary_clusters = pd.Series([])
boundary_clusters['HSC'] = 0
boundary_clusters['Mono'] = 3
boundary_clusters['Mega'] = 9
boundary_clusters['CLP'] = 5
boundary_clusters['Ery'] = 8
boundary_clusters['DC'] = 7
```

Example 7 (python):
```python
# Gene subsets to be used for Monocle 2
statistic = pd.DataFrame(ad.varm['mast_diff_res_statistic'],
                        index=ad.var_names, columns=ad.uns['mast_diff_res_columns'])

gene_subsets = dict()
for ct in boundary_clusters.index:
    print(ct)
    others = boundary_clusters.index.difference([ct])
    index = 'Cluster{}'.format(boundary_clusters[ct])

    genes = statistic.index[(statistic.loc[:, index] > 0.1) &
                            (statistic.iloc[:, boundary_clusters[others]].max(axis=1) < 0.25)]
    genes = statistic.loc[genes, index].sort_values().index[::-1]

    if ct == 'DC':
        genes = genes[:100]
    if ct == 'Mega' or ct == 'CLP':
        genes = genes[:250]

    print(len(genes))
    gene_subsets[ct] = list(genes)
```

Example 8 (unknown):
```unknown
HSC
281
Mono
274
Mega
250
CLP
250
Ery
584
DC
100
```

Example 9 (python):
```python
# Export data
monocle_dir = 'monocle2/'
os.makedirs(monocle_dir, exist_ok=True)

# Genes
genes = np.unique(np.concatenate(list(gene_subsets.values())))
# Expression matrix
counts = pd.DataFrame(ad.raw.X.todense(), index=ad.obs_names, columns=ad.var_names)
pd.DataFrame(counts).to_csv(f'{monocle_dir}/counts.csv')
pd.DataFrame(genes).to_csv(f'{monocle_dir}/genes.csv')
```

Example 10 (unknown):
```unknown
monocle_wrapper.R
```

Example 11 (python):
```python
library(monocle, quiet=TRUE)

args <- commandArgs(trailingOnly = TRUE)
out_dir <- args[1]


print('Loading data...')
umi_matrix <- read.csv(sprintf("%s/counts.csv", out_dir), row.names=1)

# Annoated dataframes
pd = data.frame(cell_names = rownames(umi_matrix))
rownames(pd) = rownames(umi_matrix)
fd = data.frame(gene_short_name = colnames(umi_matrix))
rownames(fd) = colnames(umi_matrix)

HSMM <- newCellDataSet(as(t(umi_matrix), "sparseMatrix"),
    phenoData = AnnotatedDataFrame(pd),
    featureData = AnnotatedDataFrame(fd),
    expressionFamily=negbinomial.size())

# Size factors and dispersion
print('Size factors and dispersion')
HSMM <- estimateSizeFactors(HSMM)
HSMM <- estimateDispersions(HSMM)


# Differentially expressed genes from clusters
print('Ordering genes...')
ordering_genes <- read.csv(sprintf("%s/genes.csv", out_dir), stringsAsFactors=FALSE)[,2]
HSMM_subset <- setOrderingFilter(HSMM, ordering_genes)


print('Dimensionality reduction...')
HSMM_subset <- reduceDimension(HSMM_subset, max_components = 2,
    method = 'DDRTree')


HSMM_subset <- orderCells(HSMM_subset)
# early_cell = 'Run5_205922701598003'
early_cell = 'GSM2743164_rep1_tmouse_1068'
# Rerun with early state
HSMM_subset <- orderCells(HSMM_subset, root_state = pData(HSMM_subset)[early_cell, 'State'])


save(HSMM_subset, file=sprintf("%s/HSMM_subset.rda", out_dir))
write.csv(pData(HSMM_subset), sprintf("%s/phenodata.csv", out_dir), quote=FALSE)
write.csv(reducedDimS(HSMM_subset), sprintf("%s/red_dims.csv", out_dir), quote=FALSE)
```

Example 12 (python):
```python
import subprocess

ss_path = 'monocle2/monocle_wrapper.R'
args = f'Rscript {ss_path} {monocle_dir}'
print('Running Monocle2 using: {}\n'.format(args))
with subprocess.Popen(args,
                      stdout=None, stderr=subprocess.PIPE,
                      shell=True) as p:
    out, err = p.communicate()
```

Example 13 (unknown):
```unknown
results/monocle2
```

Example 14 (python):
```python
pdata = pd.read_csv('results/monocle2/phenodata.csv', index_col=0)
rdims = pd.read_csv('results/monocle2/red_dims.csv', index_col=0).T
rdims.columns = ['x', 'y']
```

Example 15 (python):
```python
plt.figure(figsize=[5, 5])
states = pdata.State.unique()
s_colors = matplotlib.colormaps["hls"](range(len(states)))
s_colors = pd.Series([matplotlib.colors.rgb2hex(rgba) for rgba in s_colors], index = states)
plt.scatter(rdims.loc[:, 'x'], rdims.loc[:, 'y'], s=5,
           color=s_colors[pdata.State])
ax = plt.gca()
ax.set_axis_off()
```

Example 16 (python):
```python
plt.figure(figsize=[5, 5])
plt.scatter(rdims.loc[:, 'x'], rdims.loc[:, 'y'], s=5,
           color=colors[ad.obs['clusters']])
ax = plt.gca()
ax.set_axis_off()
```

Example 17 (python):
```python
imputed_data = pd.DataFrame(ad.obsm['MAGIC_imputed_data'],
                           index=ad.obs_names, columns=ad.var_names)
```

Example 18 (python):
```python
genes = ['CD34', 'MPO', 'CD79B', 'GATA1', 'CSF1R', 'ITGA2B']
labels = ['CD34', 'MPO', 'CD79B', 'GATA1', 'CSF1R', 'CD41']

fig = palantir.plot.FigureGrid(6, 3)
for gene, label, ax in zip(genes, labels, fig):
    ax.scatter(rdims.loc[:, 'x'], rdims.loc[:, 'y'],
              s=5, cmap=matplotlib.cm.Spectral_r, c=imputed_data.loc[rdims.index, gene])
    ax.set_axis_off()
    ax.set_title(label)
```

---
