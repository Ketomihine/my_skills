# Mudata-Complete - Api

**Pages:** 15

---

## read_zarr — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.read_zarr.html

**Contents:**
- read_zarr
- Contents
- read_zarr#

Read from a hierarchical Zarr array store. :param store: The filename, a MutableMapping, or a Zarr storage class.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
read_zarr()
```

Example 2 (unknown):
```unknown
MutableMapping
```

Example 3 (unknown):
```unknown
read_zarr()
```

---

## Multimodal data objects — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_io_mudata.html

**Contents:**
- Multimodal data objects
- Contents
- Multimodal data objects#
- MuData’s attributes#
  - .mod#
  - .obs & .var#
  - .obsm#
- Container’s shape#
- Keeping containers up to date#
- Managing annotations#
- Backed containers#
- Container’s views#

mudata.MuData is a class for multimodal objects:

MuData objects comprise a dictionary with AnnData objects, one per modality, in their .mod attribute. Just as AnnData objects themselves, they also contain attributes like .obs with annotation of observations (samples or cells), .obsm with their multidimensional annotations such as embeddings, etc.

Keeping containers up to date

Key attributes & method of MuData objects as well as important concepts are described below. A full list of attributes and methods of multimodal containers can be found in the mudata.MuData documentation.

Modalities are stored in a collection accessible via the .mod attribute of the MuData object with names of modalities as keys and AnnData objects as values.

Individual modalities can be accessed with their names via the .mod attribute or via the MuData object itself as a shorthand:

Version 0.3 introduces pull/push interface for annotations. For compatibility reasons, the old behaviour of pulling annotations on read/update is kept as default.

This will be changed in the next release, and the annotations will not be copied implicitly. To adopt the new behaviour, use mudata.set_options() with pull_on_update=False. The new approach to .update() and annotations is described below.

Samples (cells) annotations are stored in the data frame accessible via the .obs attribute. Same goes for .var, which contains annotation of variables (features).

Copies of columns from .obs or .var data frames of individual modalities can be added with the .pull_obs() or .pull_var() methods:

When the annotations are changed in AnnData objects of modalities, e.g. new columns are added, they can be propagated to the .obs or .var data frames with the same .pull_obs() or .pull_var() methods.

Observations columns copied from individual modalities contain modality name as their prefix, e.g. rna:n_genes. Same is true for variables columns however if there are columns with identical names in .var of multiple modalities — e.g. n_cells, — these columns are merged across modalities and no prefix is added.

When there are changes directly related to observations or variables, e.g. samples (cells) are filtered out or features (genes) are renamed, the changes have to be fetched with the .update() method:

Multidimensional annotations of samples (cells) are accessible in the .obsm attribute. For instance, that can be UMAP coordinates that were learnt jointly on all modalities. Or MOFA embeddings — a generalisation of PCA to multiple omics.

As another multidimensional embedding, this slot may contain boolean vectors, one per modality, indicating if samples (cells) are available in the respective modality. For instance, if all samples (cells) are the same across modalities, all values in those vectors are True.

The MuData object’s shape is represented by two numbers calculated from the shapes of individual modalities — one for the number of observations and one for the number of variables.

By default, variables are always counted as belonging uniquely to a single modality while observations with the same name are counted as the same observation, which has variables across multiple modalities measured for.

If the shape of a modality is changed, mudata.MuData.update() has to be run to bring the respective updates to the MuData object.

Version 0.3 introduces pull/push interface for annotations. For compatibility reasons, the old behaviour of pulling annotations on read/update is kept as default.

This will be changed in the next release, and the annotations will not be copied implicitly. To adopt the new behaviour, use mudata.set_options() with pull_on_update=False. The new approach to .update() and annotations is described below.

Modalities inside the MuData container are full-fledged AnnData objects, which can be operated independently with any tool that works on AnnData objects. When modalities are changed externally, the shape of the MuData object as well as metadata fetched from individual modalities will then reflect the previous state of the data. To keep the container up to date, there is an .update() method that syncs the .obs_names and .var_names of the MuData object with the ones of the modalities.

To fetch the corresponding annotations from individual modalities, there are mudata.MuData.pull_obs() and mudata.MuData.pull_var() methods.

To update the annotations of individual modalities with the global annotations, mudata.MuData.push_obs() and mudata.MuData.push_var() methods can be used.

To enable the backed mode for the count matrices in all the modalities, .h5mu files can be read with the relevant flag:

When creating a copy of a backed MuData object, the filename has to be provided, and the copy of the object will be backed at a new location.

Analogous to the behaviour of AnnData objects, slicing MuData objects returns views of the original data.

Subsetting MuData objects is special since it slices them across modalities. I.e. the slicing operation for a set of obs_names and/or var_names will be performed for each modality and not only for the global multimodal annotation.

This behaviour makes workflows memory-efficient, which is especially important when working with large datasets. If the object is to be modified however, a copy of it should be created, which is not a view anymore and has no dependance on the original object.

If the original object is backed, the filename has to be provided to the .copy() call, and the resulting object will be backed at a new location.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
mudata.MuData
```

Example 2 (python):
```python
from mudata import MuData
```

Example 3 (unknown):
```unknown
mudata.MuData
```

Example 4 (javascript):
```javascript
list(mdata.mod.keys())
# => ['atac', 'rna']
```

Example 5 (javascript):
```javascript
mdata.mod['rna']
# or
mdata['rna']
# => AnnData object
```

Example 6 (unknown):
```unknown
mudata.set_options()
```

Example 7 (unknown):
```unknown
pull_on_update=False
```

Example 8 (unknown):
```unknown
.pull_obs()
```

Example 9 (unknown):
```unknown
.pull_var()
```

Example 10 (unknown):
```unknown
mdata.pull_obs()
mdata.pull_var()
```

Example 11 (unknown):
```unknown
.pull_obs()
```

Example 12 (unknown):
```unknown
.pull_var()
```

Example 13 (unknown):
```unknown
rna:n_genes
```

Example 14 (unknown):
```unknown
mdata.update()
```

Example 15 (javascript):
```javascript
# mdata is a MuData object with CITE-seq data
mdata.obsm
# => MuAxisArrays with keys: X_umap, X_mofa, prot, rna
```

Example 16 (python):
```python
mdata.shape
# => (9573, 132465)
mdata.n_obs
# => 9573
mdata.n_vars
# => 132465
```

Example 17 (python):
```python
[ad.shape for ad in mdata.mod.values()]
# => [(9500, 10100), (9573, 122364)]
```

Example 18 (unknown):
```unknown
mudata.MuData.update()
```

Example 19 (unknown):
```unknown
mudata.set_options()
```

Example 20 (unknown):
```unknown
pull_on_update=False
```

Example 21 (unknown):
```unknown
mudata.MuData.pull_obs()
```

Example 22 (unknown):
```unknown
mudata.MuData.pull_var()
```

Example 23 (unknown):
```unknown
mudata.MuData.push_obs()
```

Example 24 (unknown):
```unknown
mudata.MuData.push_var()
```

Example 25 (javascript):
```javascript
mdata_b = mudata.read("filename.h5mu", backed=True)
mdata_b.isbacked
# => True
```

Example 26 (javascript):
```javascript
mdata_copy = mdata_b.copy("filename_copy.h5mu")
mdata_b.file.filename
# => 'filename_copy.h5mu'
```

Example 27 (javascript):
```javascript
view = mdata[:100,:1000]
view.is_view
# => True

# In the view, each modality is a view as well
view["A"].is_view
# => True
```

Example 28 (javascript):
```javascript
mdata_sub = view.copy()
mdata_sub.is_view
# => False
```

Example 29 (javascript):
```javascript
mdata_sub = backed_view.copy("mdata_sub.h5mu")
mdata_sub.is_view
# => False
mdata_sub.isbacked
# => True
```

---

## write_anndata — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.write_anndata.html

**Contents:**
- write_anndata
- Contents
- write_anndata#

Write AnnData object to the HDF5 file with a MuData container

Currently is based on anndata._io.h5ad.write_h5ad internally. Matrices - sparse or dense - are currently stored as they are.

Ideally this is merged later to anndata._io.h5ad.write_h5ad.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
write_anndata()
```

Example 2 (unknown):
```unknown
write_anndata()
```

---

## concat — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.concat.html

**Contents:**
- concat
- Contents
- concat#
- Params#

Concatenates MuData objects.

All mdatas should have the same axis 0 or 1, which defines concatenation axis: - concatenate along obs when obs are shared in each mdata (multimodal), - concatenate along vars when vars are shared in each mdata (multi-dataset).

The intersection of modalities is taken. Nested MuData objects cannot be concatenated.

This implementation follows anndata.concat() original implementation. The arguments are propagated to anndata.concat() for concatenating modalities. See anndata.concat() documentation for more details.

The objects to be concatenated. If a Mapping is passed, keys are used for the keys argument and values are concatenated.

How to align values when concatenating. If “outer”, the union of the other axis is taken. If “inner”, the intersection.

How elements not aligned to the axis being concatenated along are selected. Currently implemented strategies include:

None: No elements are kept.

“same”: Elements that are the same in each of the objects.

“unique”: Elements for which there is only one possible value.

“first”: The first element seen at each from each position.

“only”: Elements that show up in only one of the objects.

How the elements of .uns are selected. Uses the same set of strategies as the merge argument, except applied recursively.

Column in axis annotation (i.e. .obs or .var) to place batch information in. If it’s None, no column is added.

Names for each object being added. These values are used for column values for label or appended to the index if index_unique is not None. Defaults to incrementing integer labels.

Whether to make the index unique by using the keys. If provided, this is the delimiter between “{orig_idx}{index_unique}{key}”. When None, the original indices are kept.

When join=”outer”, this is the value that will be used to fill the introduced indices. By default, sparse arrays are padded with zeros, while dense arrays and DataFrames are padded with missing values.

Whether pairwise elements along the concatenated dimension should be included. This is False by default, since the resulting arrays are often not meaningful.

Preparing example objects

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (python):
```python
>>> import mudata as md, anndata as ad, pandas as pd, numpy as np
>>> from scipy import sparse
>>> a = ad.AnnData(
...     X=sparse.csr_matrix(np.array([[0, 1], [2, 3]])),
...     obs=pd.DataFrame({"group": ["a", "b"]}, index=["s1", "s2"]),
...     var=pd.DataFrame(index=["var1", "var2"]),
...     varm={"ones": np.ones((2, 5)), "rand": np.random.randn(2, 3), "zeros": np.zeros((2, 5))},
...     uns={"a": 1, "b": 2, "c": {"c.a": 3, "c.b": 4}},
... )
>>> b = ad.AnnData(
...     X=sparse.csr_matrix(np.array([[4, 5, 6], [7, 8, 9]])),
...     obs=pd.DataFrame({"group": ["b", "c"], "measure": [1.2, 4.3]}, index=["s3", "s4"]),
...     var=pd.DataFrame(index=["var1", "var2", "var3"]),
...     varm={"ones": np.ones((3, 5)), "rand": np.random.randn(3, 5)},
...     uns={"a": 1, "b": 3, "c": {"c.b": 4}},
... )
>>> c = ad.AnnData(
...     X=sparse.csr_matrix(np.array([[10, 11], [12, 13]])),
...     obs=pd.DataFrame({"group": ["a", "b"]}, index=["s1", "s2"]),
...     var=pd.DataFrame(index=["var3", "var4"]),
...     uns={"a": 1, "b": 4, "c": {"c.a": 3, "c.b": 4, "c.c": 5}},
... )
>>> m = md.MuData({"a": a, "b": b, "c": c})
```

---

## to_mudata — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.to_mudata.html

**Contents:**
- to_mudata
- Contents
- to_mudata#
- Paramteters#

Convert AnnData to MuData by splitting it along obs or var

Axis signifies the shared axis. Use axis=0 for getting MuData with shared observations (axis=0), and axis=1 for getting MuData with shared variables (axis=1).

AnnData object to convert to MuData

Axis of shared observations (0) or variables (1)

Key in adata.var (if axis=0) or adata.obs (if axis=1) to split by

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
to_mudata()
```

Example 2 (unknown):
```unknown
to_mudata()
```

---

## write — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.write.html

**Contents:**
- write
- Contents
- write#

Write MuData or AnnData to an HDF5 file

This function is designed to enhance I/O ease of use. It recognises the following formats of filename:

FILE.h5mu/mod/MODALITY

© Copyright 2020 - 2024, Danila Bredikhin.

---

## write_h5ad — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.write_h5ad.html

**Contents:**
- write_h5ad
- Contents
- write_h5ad#

Write AnnData object to the HDF5 file with a MuData container

Currently is based on anndata._io.h5ad.write_h5ad internally. Matrices - sparse or dense - are currently stored as they are.

Ideally this is merged later to anndata._io.h5ad.write_h5ad.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
write_h5ad()
```

Example 2 (unknown):
```unknown
write_h5ad()
```

---

## read_anndata — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.read_anndata.html

**Contents:**
- read_anndata
- Contents
- read_anndata#

Read AnnData object from inside a .h5mu file or from a standalone .h5ad file (mod=None)

Currently replicates and modifies anndata._io.h5ad.read_h5ad. Matrices are loaded as they are in the file (sparse or dense).

Ideally this is merged later to anndata._io.h5ad.read_h5ad.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
read_anndata()
```

Example 2 (unknown):
```unknown
read_anndata()
```

---

## read_h5ad — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.read_h5ad.html

**Contents:**
- read_h5ad
- Contents
- read_h5ad#

Read AnnData object from inside a .h5mu file or from a standalone .h5ad file (mod=None)

Currently replicates and modifies anndata._io.h5ad.read_h5ad. Matrices are loaded as they are in the file (sparse or dense).

Ideally this is merged later to anndata._io.h5ad.read_h5ad.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
read_h5ad()
```

Example 2 (unknown):
```unknown
read_h5ad()
```

---

## write_zarr — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.write_zarr.html

**Contents:**
- write_zarr
- Contents
- write_zarr#

Write MuData or AnnData object to the Zarr store

Matrices - sparse or dense - are currently stored as they are.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
write_zarr()
```

Example 2 (unknown):
```unknown
write_zarr()
```

---

## write_h5mu — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.write_h5mu.html

**Contents:**
- write_h5mu
- Contents
- write_h5mu#

Write MuData object to the HDF5 file

Matrices - sparse or dense - are currently stored as they are.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
write_h5mu()
```

Example 2 (unknown):
```unknown
write_h5mu()
```

---

## mudata.MuData — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.MuData.html

**Contents:**
- mudata.MuData
- Contents
- mudata.MuData#

Multimodal data object

MuData represents modalities as collections of AnnData objects as well as includes multimodal annotations such as embeddings and neighbours graphs learned jointly on multiple modalities and generalised sample and feature metadata tables.

data – AnnData object or dictionary with AnnData objects as values. If a dictionary is passed, the keys will be used as modality names. If None, creates an empty MuData object.

feature_types_names – Dictionary to map feature types encoded in data.var[“feature_types”] to modality names. Only relevant when data is an AnnData object. Default: {“Gene Expression”: “rna”, “Peaks”: “atac”, “Antibody Capture”: “prot”}

as_view – Create a view of the MuData object.

index – Index to slice the MuData object when creating the view.

**kwargs – Additional arguments to create a MuData object.

__init__([data, feature_types_names, ...])

List keys of observation annotation obs.

obs_names_make_unique()

Call .obs_names_make_unique() method on each AnnData object.

obs_vector(key[, layer])

Return an array of values for the requested key of length n_obs

List keys of observation annotation obsm.

pull_obs([columns, mods, common, ...])

Copy the data from the modalities to the global .obs, existing columns to be overwritten or updated

pull_var([columns, mods, common, ...])

Copy the data from the modalities to the global .var, existing columns to be overwritten or updated

push_obs([columns, mods, common, prefixed, ...])

Copy the data from the mdata.obs to the modalities, existing columns to be overwritten

push_var([columns, mods, common, prefixed, ...])

Copy the data from the mdata.var to the modalities, existing columns to be overwritten

strings_to_categoricals([df])

Transform string columns in .var and .obs slots of MuData to categorical as well as of .var and .obs slots in each AnnData object

Convert MuData to AnnData

List keys of unstructured annotation.

Update both .obs and .var indices of MuData with the data from all the modalities

Update global .obs_names according to the .obs_names of all the modalities.

Update global .var_names according to the .var_names of all the modalities.

List keys of variable annotation var.

var_names_make_unique()

Call .var_names_make_unique() method on each AnnData object.

var_vector(key[, layer])

Return an array of values for the requested key of length n_var

List keys of variable annotation varm.

Write MuData object to an HDF5 file

write_h5mu([filename])

Write MuData object to an HDF5 file

write_zarr(store, **kwargs)

Write MuData object to a Zarr store

Filename of the MuData object.

Whether the MuData object is backed.

Names of modalities (alias for list(mdata.mod.keys()))

Number of modalities in the MuData object.

Total number of observations

Total number of variables

Total number of variables

Annotation of observation

Names of variables (alias for .obs.index)

Multi-dimensional annotation of observation

Mapping of observation index in the MuData to indices in individual modalities.

Pairwise annotatation of observations

Shape of data, all variables and observations combined (n_obs, n_var).

Unstructured annotation (ordered dictionary).

Annotation of variables

Names of variables (alias for .var.index)

Multi-dimensional annotation of variables

Mapping of feature index in the MuData to indices in individual modalities.

Pairwise annotatation of variables

filename – If the object is backed, copy the object to a new file.

Filename of the MuData object.

The path to the file if backed, None otherwise.

Whether the MuData object is backed.

True if the object is backed, False otherwise.

Names of modalities (alias for list(mdata.mod.keys()))

This property is read-only.

Number of modalities in the MuData object.

The number of modalities.

Total number of observations

Total number of variables

Total number of variables

Annotation of observation

List keys of observation annotation obs.

Names of variables (alias for .obs.index)

Call .obs_names_make_unique() method on each AnnData object.

If there are obs_names, which are the same for multiple modalities, append modality name to all obs_names.

Return an array of values for the requested key of length n_obs

Multi-dimensional annotation of observation

List keys of observation annotation obsm.

Mapping of observation index in the MuData to indices in individual modalities.

1-based, 0 indicates that the corresponding observation is missing in the respective modality.

Pairwise annotatation of observations

Copy the data from the modalities to the global .obs, existing columns to be overwritten or updated

columns – List of columns to pull from the modalities’ .obs tables

common – If True, pull common columns. Common columns do not have modality prefixes. Pull from all modalities. Cannot be used with columns. True by default.

mods – List of modalities to pull from.

join_common – If True, attempt to join common columns. Common columns are present in all modalities. True for MuData wth axis=1 (shared var). False for MuData with axis=0 and axis=-1. Cannot be used with mods, or for shared attr.

nonunique – If True, pull columns that have a modality prefix such that there are multiple columns with the same name and different prefix. Cannot be used with columns or mods. True by default.

join_nonunique – If True, attempt to join non-unique columns. Intended usage is the same as for join_common. Cannot be used with mods, or for shared attr. False by default.

unique – If True, pull columns that have a modality prefix such that there is no other column with the same name and a different modality prefix. Cannot be used with columns or mods. True by default.

prefix_unique – If True, prefix unique column names with modname (default). No prefix when False.

drop – If True, drop the columns from the modalities after pulling.

only_drop – If True, drop the columns but do not actually pull them. Forces drop=True.

Copy the data from the modalities to the global .var, existing columns to be overwritten or updated

columns – List of columns to pull from the modalities’ .var tables

common – If True, pull common columns. Common columns do not have modality prefixes. Pull from all modalities. Cannot be used with columns. True by default.

mods – List of modalities to pull from.

join_common – If True, attempt to join common columns. Common columns are present in all modalities. True for MuData with axis=0 (shared obs). False for MuData with axis=1 and axis=-1. Cannot be used with mods, or for shared attr.

nonunique – If True, pull columns that have a modality prefix such that there are multiple columns with the same name and different prefix. Cannot be used with columns or mods. True by default.

join_nonunique – If True, attempt to join non-unique columns. Intended usage is the same as for join_common. Cannot be used with mods, or for shared attr. False by default.

unique – If True, pull columns that have a modality prefix such that there is no other column with the same name and a different modality prefix. Cannot be used with columns or mods. True by default.

prefix_unique – If True, prefix unique column names with modname (default). No prefix when False.

drop – If True, drop the columns from the modalities after pulling.

only_drop – If True, drop the columns but do not actually pull them. Forces drop=True.

Copy the data from the mdata.obs to the modalities, existing columns to be overwritten

columns – List of columns to push

mods – List of modalities to push to

common – If True, push common columns. Common columns do not have modality prefixes. Push to each modality unless all values for a modality are null. Cannot be used with columns. True by default.

prefixed – If True, push columns that have a modality prefix. which are prefixed by modality names. Only push to the respective modality names. Cannot be used with columns. True by default.

drop – If True, drop the columns from the global .obs after pushing. False by default.

only_drop – If True, drop the columns but do not actually pull them. Forces drop=True. False by default.

Copy the data from the mdata.var to the modalities, existing columns to be overwritten

columns – List of columns to push

mods – List of modalities to push to

common – If True, push common columns. Common columns do not have modality prefixes. Push to each modality unless all values for a modality are null. Cannot be used with columns. True by default.

prefixed – If True, push columns that have a modality prefix. which are prefixed by modality names. Only push to the respective modality names. Cannot be used with columns. True by default.

drop – If True, drop the columns from the global .var after pushing. False by default.

only_drop – If True, drop the columns but do not actually pull them. Forces drop=True. False by default.

Shape of data, all variables and observations combined (n_obs, n_var).

Transform string columns in .var and .obs slots of MuData to categorical as well as of .var and .obs slots in each AnnData object

This keeps it compatible with AnnData.strings_to_categoricals() method.

Convert MuData to AnnData

If mdata.axis == 0 (shared observations), concatenate modalities along axis 1 (anndata.concat(axis=1)). If mdata.axis == 1 (shared variables), concatenate datasets along axis 0 (anndata.concat(axis=0)).

See anndata.concat() documentation for more details.

data (MuData) – MuData object to convert to AnnData

kwargs (dict) – Keyword arguments passed to anndata.concat()

Unstructured annotation (ordered dictionary).

List keys of unstructured annotation.

Update both .obs and .var indices of MuData with the data from all the modalities

NOTE: From v0.4, it will not pull columns from modalities by default.

Update global .obs_names according to the .obs_names of all the modalities.

Update global .var_names according to the .var_names of all the modalities.

Annotation of variables

List keys of variable annotation var.

Names of variables (alias for .var.index)

Call .var_names_make_unique() method on each AnnData object.

If there are var_names, which are the same for multiple modalities, append modality name to all var_names.

Return an array of values for the requested key of length n_var

Multi-dimensional annotation of variables

List keys of variable annotation varm.

Mapping of feature index in the MuData to indices in individual modalities.

1-based, 0 indicates that the corresponding observation is missing in the respective modality.

Pairwise annotatation of variables

Write MuData object to an HDF5 file

Write MuData object to an HDF5 file

Write MuData object to a Zarr store

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
MuData.__init__()
```

Example 2 (unknown):
```unknown
MuData.axis
```

Example 3 (unknown):
```unknown
MuData.copy()
```

Example 4 (unknown):
```unknown
MuData.filename
```

Example 5 (unknown):
```unknown
MuData.isbacked
```

Example 6 (unknown):
```unknown
MuData.mod_names
```

Example 7 (unknown):
```unknown
MuData.n_mod
```

Example 8 (unknown):
```unknown
MuData.n_obs
```

Example 9 (unknown):
```unknown
MuData.n_var
```

Example 10 (unknown):
```unknown
MuData.n_vars
```

Example 11 (unknown):
```unknown
MuData.obs_keys()
```

Example 12 (unknown):
```unknown
MuData.obs_names
```

Example 13 (unknown):
```unknown
MuData.obs_names_make_unique()
```

Example 14 (unknown):
```unknown
MuData.obs_vector()
```

Example 15 (unknown):
```unknown
MuData.obsm
```

Example 16 (unknown):
```unknown
MuData.obsm_keys()
```

Example 17 (unknown):
```unknown
MuData.obsmap
```

Example 18 (unknown):
```unknown
MuData.obsp
```

Example 19 (unknown):
```unknown
MuData.pull_obs()
```

Example 20 (unknown):
```unknown
MuData.pull_var()
```

Example 21 (unknown):
```unknown
MuData.push_obs()
```

Example 22 (unknown):
```unknown
MuData.push_var()
```

Example 23 (python):
```python
MuData.shape
```

Example 24 (unknown):
```unknown
MuData.strings_to_categoricals()
```

Example 25 (unknown):
```unknown
MuData.to_anndata()
```

Example 26 (unknown):
```unknown
MuData.uns_keys()
```

Example 27 (unknown):
```unknown
MuData.update()
```

Example 28 (unknown):
```unknown
MuData.update_obs()
```

Example 29 (unknown):
```unknown
MuData.update_var()
```

Example 30 (unknown):
```unknown
MuData.var_keys()
```

Example 31 (unknown):
```unknown
MuData.var_names
```

Example 32 (unknown):
```unknown
MuData.var_names_make_unique()
```

Example 33 (unknown):
```unknown
MuData.var_vector()
```

Example 34 (unknown):
```unknown
MuData.varm
```

Example 35 (unknown):
```unknown
MuData.varm_keys()
```

Example 36 (unknown):
```unknown
MuData.varmap
```

Example 37 (unknown):
```unknown
MuData.varp
```

Example 38 (unknown):
```unknown
MuData.write()
```

Example 39 (unknown):
```unknown
MuData.write_h5mu()
```

Example 40 (unknown):
```unknown
MuData.write_zarr()
```

Example 41 (unknown):
```unknown
obs_names_make_unique
```

Example 42 (unknown):
```unknown
strings_to_categoricals
```

Example 43 (unknown):
```unknown
var_names_make_unique
```

Example 44 (unknown):
```unknown
MuData.__init__()
```

Example 45 (unknown):
```unknown
MuData.axis
```

Example 46 (unknown):
```unknown
MuData.copy()
```

Example 47 (unknown):
```unknown
MuData.filename
```

Example 48 (unknown):
```unknown
MuData.isbacked
```

Example 49 (unknown):
```unknown
MuData.mod_names
```

Example 50 (unknown):
```unknown
MuData.n_mod
```

Example 51 (unknown):
```unknown
MuData.n_obs
```

Example 52 (unknown):
```unknown
MuData.n_var
```

Example 53 (unknown):
```unknown
MuData.n_vars
```

Example 54 (unknown):
```unknown
MuData.obs_keys()
```

Example 55 (unknown):
```unknown
MuData.obs_names
```

Example 56 (unknown):
```unknown
MuData.obs_names_make_unique()
```

Example 57 (unknown):
```unknown
MuData.obs_vector()
```

Example 58 (unknown):
```unknown
MuData.obsm
```

Example 59 (unknown):
```unknown
MuData.obsm_keys()
```

Example 60 (unknown):
```unknown
MuData.obsmap
```

Example 61 (unknown):
```unknown
MuData.obsp
```

Example 62 (unknown):
```unknown
MuData.pull_obs()
```

Example 63 (unknown):
```unknown
MuData.pull_var()
```

Example 64 (unknown):
```unknown
MuData.push_obs()
```

Example 65 (unknown):
```unknown
MuData.push_var()
```

Example 66 (python):
```python
MuData.shape
```

Example 67 (unknown):
```unknown
MuData.strings_to_categoricals()
```

Example 68 (unknown):
```unknown
MuData.to_anndata()
```

Example 69 (unknown):
```unknown
MuData.uns_keys()
```

Example 70 (unknown):
```unknown
MuData.update()
```

Example 71 (unknown):
```unknown
MuData.update_obs()
```

Example 72 (unknown):
```unknown
MuData.update_var()
```

Example 73 (unknown):
```unknown
MuData.var_keys()
```

Example 74 (unknown):
```unknown
MuData.var_names
```

Example 75 (unknown):
```unknown
MuData.var_names_make_unique()
```

Example 76 (unknown):
```unknown
MuData.var_vector()
```

Example 77 (unknown):
```unknown
MuData.varm
```

Example 78 (unknown):
```unknown
MuData.varm_keys()
```

Example 79 (unknown):
```unknown
MuData.varmap
```

Example 80 (unknown):
```unknown
MuData.varp
```

Example 81 (unknown):
```unknown
MuData.write()
```

Example 82 (unknown):
```unknown
MuData.write_h5mu()
```

Example 83 (unknown):
```unknown
MuData.write_zarr()
```

---

## read_h5mu — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.read_h5mu.html

**Contents:**
- read_h5mu
- Contents
- read_h5mu#

Read MuData object from HDF5 file

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
read_h5mu()
```

Example 2 (unknown):
```unknown
read_h5mu()
```

---

## read — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.read.html

**Contents:**
- read
- Contents
- read#

Read MuData object from HDF5 file or AnnData object (a single modality) inside it

This function is designed to enhance I/O ease of use. It recognises the following formats:

FILE.h5mu/mod/MODALITY

mdata = read(fsspec.open(“s3://bucket/file.h5mu”)))

© Copyright 2020 - 2024, Danila Bredikhin.

---

## to_anndata — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_api_generated_mudata.to_anndata.html

**Contents:**
- to_anndata
- Contents
- to_anndata#

Convert MuData to AnnData by concatenating modalities

If mdata.axis == 0 (shared observations), concatenate modalities along axis 1 (anndata.concat(axis=1)). If mdata.axis == 1 (shared variables), concatenate datasets along axis 0 (anndata.concat(axis=0)).

data (MuData) – MuData object to convert to AnnData

kwargs (dict) – Keyword arguments passed to anndata.concat

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
to_anndata()
```

Example 2 (unknown):
```unknown
to_anndata()
```

---
