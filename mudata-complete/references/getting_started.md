# Mudata-Complete - Getting Started

**Pages:** 4

---

## Install mudata — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_install.html

**Contents:**
- Install mudata
- Contents
- Install mudata#
- Stable version#
- Development version#
- Troubleshooting#
- Hacking on mudata#

mudata can be installed from PyPI with pip:

To use a pre-release version of mudata, install it from from the GitHub repository:

Please consult the details on installing scanpy and its dependencies here. If there are issues that have not beed described, addressed, or documented, please consider opening an issue.

For hacking on the package, it is most convenient to do a so-called development-mode install, which symlinks files in your Python package directory to your mudata working directory, such that you do not need to reinstall after every change. We use flit as our build system. After installing flit, you can run flit install -s from within the mudata project directory to perform a development-mode install. Happy hacking!

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
pip install mudata
```

Example 2 (unknown):
```unknown
pip install git+https://github.com/scverse/mudata
```

Example 3 (unknown):
```unknown
flit install -s
```

---

## MuData quickstart — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_notebooks_quickstart_mudata.html

**Contents:**
- MuData quickstart
- Contents
- MuData quickstart#
- Multimodal objects#
  - Variable mappings#
  - Object references#
  - Common observations#
  - Rich representation#
  - .h5mu files#
- Multimodal methods#

Introducing multimodal data — MuData — objects built on top of AnnData, mudata library naturally enriches the Python ecosystem for data analysis to enable multimodal data analysis. Be sure to check tools that take advantage of this data format such as muon — the Python framework for multimodal omics analysis.

This notebooks provides an introduction to multimodal data objects.

To see how multimodal objects behave, we will simulate some data first:

Creating an AnnData object from the matrix will allow us to add annotations to its different dimensions (“observations”, e.g. samples, and measured “variables”):

We will go ahead and create a second object with data for the same observations but for different variables:

We can now wrap these two objects into a MuData object:

Observations and variables of the MuData object are global, which means that observations with the identical name (.obs_names) in different modalities are considered to be the same observation. This also means variable names (.var_names) should be unique.

This is reflected in the object description above: mdata has 1000 observations and 150=100+50 variables.

Upon construction of a MuData object, a global binary mapping between observations and individual modalities is created as well as between variables and modalities.

Since all the observations are the same across modalities in mdata, all the values in the observations mappings are set to True:

For variables, those are 150-long vectors, e.g. for the A modality — with 100 True values followed by 50 False values:

Importantly, individual modalities are stored as references to the original objects.

This is also why the MuData object has to be updated in order to reflect the latest changes to the modalities it includes:

While mdata is comprised of the same observations for both modalities, it is not always the case in the real world where some data might be missing. By design, mudata accounts for these scenarios since there’s no guarantee observations are the same — or even intersecting — for a MuData instance.

It’s worth noting that other tools might provide convenience functions for some common scenarios of dealing with missing data, such as intersect_obs() implemented in muon.

Some notebook environments such as Jupyter/IPython allow for the rich object representation. This is what mudata uses in order to provide an optional HTML representation that allows to interactively explore MuData objects. While the dataset in our example is not the most comprehensive one, here is how it looks like:

Running md.set_options(display_style = "html") will change the setting for the current Python session.

The flag display_html_expand has three bits that correspond to

and indicates if the fields should be expanded by default (1) or collapsed under the <summary> tag (0).

MuData objects were designed to be serialized into .h5mu files. Modalities are stored under their respective names in the /mod HDF5 group of the .h5mu file. Each individual modality, e.g. /mod/A, is stored in the same way as it would be stored in the .h5ad file.

Individual modalities are backed as well — inside the .h5mu file:

The rich representation would also reflect the backed state of MuData objects when they are loaded from .h5mu files in the read-only mode and would point to the respective file:

When the MuData object is prepared, it is up to multimodal methods to be used to make sense of the data. The most simple and naïve approach is to concatenate matrices from multiple modalities to perform e.g. dimensionality reduction.

We can write a simple function to run principal component analysis on such a concatenated matrix. MuData object provides a place to store multimodal embeddings — MuData.obsm. It is similar to how the embeddings generated on invidual modalities are stored, only this time it is saved inside the MuData object rather than in AnnData.obsm.

In reality, however, having different modalities often means that the features between them come from different generative processes and are not comparable.

This is where special multimodal integration methods come into play. For omics technologies, these methods are frequently addressed as multi-omics integration methods. MuData objects make it easy for the new methods to be easily applied to such data, and some of them are implemented in muon.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
%pip install mudata
```

Example 2 (python):
```python
import mudata as md
from mudata import MuData
```

Example 3 (python):
```python
import numpy as np
np.random.seed(1)

n, d, k = 1000, 100, 10

z = np.random.normal(loc=np.arange(k), scale=np.arange(k)*2, size=(n,k))
w = np.random.normal(size=(d,k))
y = np.dot(z, w.T)
y.shape
```

Example 4 (unknown):
```unknown
(1000, 100)
```

Example 5 (python):
```python
from anndata import AnnData

adata = AnnData(y)
adata.obs_names = [f"obs_{i+1}" for i in range(n)]
adata.var_names = [f"var_{j+1}" for j in range(d)]
adata
```

Example 6 (unknown):
```unknown
AnnData object with n_obs × n_vars = 1000 × 100
```

Example 7 (python):
```python
d2 = 50
w2 = np.random.normal(size=(d2,k))
y2 = np.dot(z, w2.T)

adata2 = AnnData(y2)
adata2.obs_names = [f"obs_{i+1}" for i in range(n)]
adata2.var_names = [f"var2_{j+1}" for j in range(d2)]
adata2
```

Example 8 (unknown):
```unknown
AnnData object with n_obs × n_vars = 1000 × 50
```

Example 9 (python):
```python
mdata = MuData({"A": adata, "B": adata2})
mdata
```

Example 10 (unknown):
```unknown
MuData object with n_obs × n_vars = 1000 × 150
  2 modalities
    A:      1000 x 100
    B:      1000 x 50
```

Example 11 (python):
```python
np.sum(mdata.obsm["A"]) == np.sum(mdata.obsm["B"]) == n
```

Example 12 (unknown):
```unknown
mdata.varm['A']
```

Example 13 (unknown):
```unknown
array([ True,  True,  True,  True,  True,  True,  True,  True,  True,
        True,  True,  True,  True,  True,  True,  True,  True,  True,
        True,  True,  True,  True,  True,  True,  True,  True,  True,
        True,  True,  True,  True,  True,  True,  True,  True,  True,
        True,  True,  True,  True,  True,  True,  True,  True,  True,
        True,  True,  True,  True,  True,  True,  True,  True,  True,
        True,  True,  True,  True,  True,  True,  True,  True,  True,
        True,  True,  True,  True,  True,  True,  True,  True,  True,
        True,  True,  True,  True,  True,  True,  True,  True,  True,
        True,  True,  True,  True,  True,  True,  True,  True,  True,
        True,  True,  True,  True,  True,  True,  True,  True,  True,
        True, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False])
```

Example 14 (python):
```python
# Add some unstructured data to the original object
adata.uns["misc"] = {"adata": True}
```

Example 15 (unknown):
```unknown
# Access modality A via the .mod attribute
mdata.mod["A"].uns["misc"]
```

Example 16 (python):
```python
{'adata': True}
```

Example 17 (python):
```python
adata2.var_names = ["var_ad2_" + e.split("_")[1] for e in adata2.var_names]
```

Example 18 (python):
```python
print(f"Outdated variables names: ...,", ", ".join(mdata.var_names[-3:]))
mdata.update()
print(f"Updated variables names: ...,", ", ".join(mdata.var_names[-3:]))
```

Example 19 (unknown):
```unknown
Outdated variables names: ..., var2_48, var2_49, var2_50
Updated variables names: ..., var_ad2_48, var_ad2_49, var_ad2_50
```

Example 20 (unknown):
```unknown
intersect_obs()
```

Example 21 (unknown):
```unknown
with md.set_options(display_style = "html", display_html_expand = 0b000):
    display(mdata)
```

Example 22 (unknown):
```unknown
md.set_options(display_style = "html")
```

Example 23 (unknown):
```unknown
display_html_expand
```

Example 24 (python):
```python
import tempfile

# Create a temporary file
temp_file = tempfile.NamedTemporaryFile(mode="w", suffix=".h5mu", prefix="muon_getting_started_")

mdata.write(temp_file.name)
mdata_r = md.read(temp_file.name, backed=True)
mdata_r
```

Example 25 (unknown):
```unknown
MuData object with n_obs × n_vars = 1000 × 150 backed at '/var/folders/6f/ht39xtd54tv4n5p35ccnpgf80000gn/T/muon_getting_started_63ro6syq.h5mu'
  2 modalities
    A:      1000 x 100
      uns:  'misc'
    B:      1000 x 50
```

Example 26 (unknown):
```unknown
mdata_r["A"].isbacked
```

Example 27 (unknown):
```unknown
with md.set_options(display_style = "html", display_html_expand = 0b000):
    display(mdata_r)
```

Example 28 (python):
```python
x = np.hstack([mdata.mod["A"].X, mdata.mod["B"].X])
x.shape
```

Example 29 (unknown):
```unknown
(1000, 150)
```

Example 30 (unknown):
```unknown
MuData.obsm
```

Example 31 (unknown):
```unknown
AnnData.obsm
```

Example 32 (python):
```python
def simple_pca(mdata):
    from sklearn import decomposition

    x = np.hstack([m.X for m in mdata.mod.values()])

    pca = decomposition.PCA(n_components=2)
    components = pca.fit_transform(x)

    # By default, methods operate in-place
    # and embeddings are stored in the .obsm slot
    mdata.obsm["X_pca"] = components

    return
```

Example 33 (python):
```python
simple_pca(mdata)
print(mdata)
```

Example 34 (unknown):
```unknown
MuData object with n_obs × n_vars = 1000 × 150
  obsm: 'X_pca'
  2 modalities
    A:  1000 x 100
      uns:      'misc'
    B:  1000 x 50
```

---

## API reference — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_index.html

**Contents:**
- API reference
- Contents
- API reference#
- Multimodal omics#
- Input/Output#

MuData([data, feature_types_names, as_view, ...])

Multimodal data object

to_anndata(mdata, **kwargs)

Convert MuData to AnnData by concatenating modalities

to_mudata(adata, axis, by)

Convert AnnData to MuData by splitting it along obs or var

concat(mdatas, *[, join, merge, uns_merge, ...])

Concatenates MuData objects.

read(filename, **kwargs)

Read MuData object from HDF5 file or AnnData object (a single modality) inside it

read_h5ad(filename, mod[, backed])

Read AnnData object from inside a .h5mu file or from a standalone .h5ad file (mod=None)

read_anndata(filename, mod[, backed])

Read AnnData object from inside a .h5mu file or from a standalone .h5ad file (mod=None)

read_h5mu(filename[, backed])

Read MuData object from HDF5 file

Read from a hierarchical Zarr array store.

write(filename, data)

Write MuData or AnnData to an HDF5 file

write_h5ad(filename, mod, data)

Write AnnData object to the HDF5 file with a MuData container

write_anndata(filename, mod, data)

Write AnnData object to the HDF5 file with a MuData container

write_h5mu(filename, mdata, **kwargs)

Write MuData object to the HDF5 file

write_zarr(store, data[, chunks, write_data])

Write MuData or AnnData object to the Zarr store

MuData specification [RFC]

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
read_anndata
```

Example 2 (unknown):
```unknown
write_anndata
```

---

## Say hello to MuData — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_index.html

**Contents:**
- Say hello to MuData
- Contents
- Say hello to MuData#
- MuData objects as containers#
- Natural interface#
- Handling MuData objects#

MuData is a format for annotated multimodal datasets. MuData is native to Python but provides cross-language functionality via HDF5-based .h5mu files.

MuData is part of the scverse® project (website, governance) and is fiscally sponsored by NumFOCUS. Please consider making a tax-deductible donation to help the project pay for developer time, professional services, travel, workshops, and a variety of other needs.

mudata package introduces multimodal data objects (mudata.MuData class) allowing Python users to work with increasigly complex datasets efficiently and to build new workflows and computational tools around it.

MuData objects enable multimodal information to be stored & accessed naturally, embrace AnnData for the individual modalities, and can be serialized to .h5mu files. Learn more about multimodal objects as well as file formats for storing & sharing them.

MuData objects feature an AnnData-like interface and familiar concepts such as observations and variables for the two data dimensions. Get familiar with MuData in the Quickstart tutorial.

A flagship framework for multimodal omics analysis — muon — has been built around the MuData format. Find more information on it in its documentation and on the tutorials page as well as in the corresponding publication.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
mudata.MuData
```

Example 2 (unknown):
```unknown
MuData object with n_obs × n_vars = 10110 × 110101
 2 modalities
  atac: 10110 x 100001
  rna: 10110 x 10100
```

---
