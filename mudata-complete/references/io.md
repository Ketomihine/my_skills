# Mudata-Complete - Io

**Pages:** 4

---

## Release notes — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_changelog.html

**Contents:**
- Release notes
- Contents
- Release notes#
- v0.3.1#
- v0.3.0#
- v0.2.4#
- v0.2.3#
- v0.2.2#
- v0.2.1#
- v0.2.0#
- v0.1.2#
- v0.1.1#
- v0.1.0#

This release brings compatibility with the anndata 0.10.9 release.

This version comes with a notable change to the way the annotations of individual modalities are treated. It implements pull/push interface for annotations with functions mudata.MuData.pull_obs(), mudata.MuData.pull_var(), mudata.MuData.push_obs(), and mudata.MuData.push_var().

mudata.MuData.update() performance and behaviour have been generally improved. For compatibility reasons, this release keeps the old behaviour of pulling annotations on read/update as default.

If you want to adopt the new update behaviour, set mudata.set_options(pull_on_update=False). This will be the default behaviour in the next release. With it, the annotations will not be copied from the modalities on mudata.MuData.update() implicitly.

To copy the annotations explicitly, you will need to use mudata.MuData.pull_obs() and/or mudata.MuData.pull_var().

This release also comes with new functionalities such as mudata.to_anndata(), mudata.to_mudata(), and mudata.concat().

mudata.MuData objects now have a new .mod_names attribute. MuData.mod can be pretty-printed. Readers support fsspec, and mudata.read_zarr() now supports mod-order. The uns attribute now properly handled by the views.

This version brings compatibility with the numpy 2.0.0 release and the future anndata 0.11 release with dtype argument deprecation.

Requires anndata 0.10.8 or newer.

Fixes and improvements for backed objects, views, nested MuData objects, I/O and HTML representation.

Pandas 2.0 compatibility.

Path objects pathlib.Path now work in mudata.read().

This version comes with mudata.MuData.update() improvements and optimisations.

There is now mudata.MuData.__len__(). This should make it easier to build MuData into workflows that operate on data containers with length. In practice using mudata.MuData.n_obs() should be preferred.

In this implementation of MuData, default dict has replaced OrderedDict, e.g. in the .uns slot, to improve compatibility with new serialisation versions. As of Python 3.6, dictionaries are insertion-ordered.

This version uses new I/O serialisation of AnnData v0.8.

Updating a MuData object with mudata.MuData.update() is even faster in many use cases.

There’s a new axes interface that allows to use MuData objects as containers with different shared dimensions.

Updating a MuData object with mudata.MuData.update() is now much faster.

This version also comes with an improved documentation, including a new page describing the sharp bits.

This version comes with improved stability and bug fixes.

Initial mudata release with MuData (mudata.MuData), previously a part of the muon framework.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
mudata.MuData.pull_obs()
```

Example 2 (unknown):
```unknown
mudata.MuData.pull_var()
```

Example 3 (unknown):
```unknown
mudata.MuData.push_obs()
```

Example 4 (unknown):
```unknown
mudata.MuData.push_var()
```

Example 5 (unknown):
```unknown
mudata.MuData.update()
```

Example 6 (unknown):
```unknown
mudata.set_options(pull_on_update=False)
```

Example 7 (unknown):
```unknown
mudata.MuData.update()
```

Example 8 (unknown):
```unknown
mudata.MuData.pull_obs()
```

Example 9 (unknown):
```unknown
mudata.MuData.pull_var()
```

Example 10 (unknown):
```unknown
mudata.to_anndata()
```

Example 11 (unknown):
```unknown
mudata.to_mudata()
```

Example 12 (unknown):
```unknown
mudata.concat()
```

Example 13 (unknown):
```unknown
mudata.MuData
```

Example 14 (unknown):
```unknown
mudata.read_zarr()
```

Example 15 (unknown):
```unknown
pathlib.Path
```

Example 16 (unknown):
```unknown
mudata.read()
```

Example 17 (unknown):
```unknown
mudata.MuData.update()
```

Example 18 (unknown):
```unknown
mudata.MuData.__len__()
```

Example 19 (unknown):
```unknown
mudata.MuData.n_obs()
```

Example 20 (unknown):
```unknown
OrderedDict
```

Example 21 (unknown):
```unknown
mudata.MuData.update()
```

Example 22 (unknown):
```unknown
mudata.MuData.update()
```

Example 23 (unknown):
```unknown
mudata.MuData
```

---

## MuData specification [RFC] — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_io_spec.html

**Contents:**
- MuData specification [RFC]
- Contents
- MuData specification [RFC]#
- .mod#
- .obsmap and .varmap#
- .axis#

Building on top of the AnnData spec, this document provides details on the MuData on-disk format. For user-facing features, please see this document.

Modalities are stored in a .mod group of the .h5mu file in the alphabetical order. To preserve the order of the modalities, there is an attribute "mod-order" that lists the modalities in their respective order. If some modalities are missing from that attribute, the attribute is to be ignored.

While in practice MuData relies on .obs_names and .var_names to collate global observations and variables, it also allows to disambiguate between items with the same name using integer maps. For example, global observations will have non-zero integer values in .obsmap["rna"] if they are present in the "rna" modality. If an observation or a variable is missing from a modality, it will correspond to a 0 value.

Axis describes which dimensions are shared: observations (axis=0), variables (axis=1`), or both (axis=-1). It is recorded in the axis attribute of the file:

Multimodal datasets, which have observations shared between modalities, will have axis=0. If no axis attribute is available such as in files with the older versions of this specification, it is assumed to be 0 by default.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (python):
```python
>>> import h5py
>>> f = h5py.File("citeseq.h5mu")
>>> list(f.keys())
['mod', 'obs', 'obsm', 'obsmap', 'uns', 'var', 'varm', 'varmap']
```

Example 2 (unknown):
```unknown
"mod-order"
```

Example 3 (unknown):
```unknown
>>> dict(f["mod"].attrs)
{'mod-order': array(['prot', 'rna'], dtype=object)}
```

Example 4 (unknown):
```unknown
.obsmap["rna"]
```

Example 5 (python):
```python
>>> list(f["obsmap"].keys())
['prot', 'rna']
>>> import numpy as np
>>> np.array(f["obsmap"]["rna"])
array([   1,    2,    3, ..., 3889, 3890, 3891], dtype=uint32)
>>> np.array(f["obsmap"]["prot"])
array([   1,    2,    3, ..., 3889, 3890, 3891], dtype=uint32)

>>> list(f["varmap"].keys())
['prot', 'rna']
>>> np.array(f["varmap"]["rna"])
array([    0,     0,     0, ..., 17804, 17805, 17806], dtype=uint32)
>>> np.array(f["varmap"]["prot"])
array([1, 2, 3, ..., 0, 0, 0], dtype=uint32)
```

Example 6 (unknown):
```unknown
>>> f.attrs["axis"]
0
```

---

## Output data — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_io_output.html

**Contents:**
- Output data
- Contents
- Output data#
- .h5mu files#
  - AnnData inside .h5mu#
- .zarr files#

In order to save & share multimodal data, .h5mu file format has been designed.

.h5mu files are the default storage for MuData objects. These are HDF5 files with a standardised structure, which is similar to the one of .h5ad files where AnnData objects are stored. The most noticeable distinction is .mod group presence where individual modalities are stored — in the same way as they would be stored in the .h5ad files.

Inspect the contents of the file in the terminal:

Individual modalities in the .h5mu file are stored in exactly the same way as AnnData objects. This, together with the hierarchical nature of HDF5 files, makes it possible to read individual modalities from .h5mu files as well as to save individual modalities to the .h5mu file:

The function mudata.read() automatically decides based on the input if mudata.read_h5mu() or rather mudata.read_h5ad() should be called.

Learn more about the on-disk format specification shared by MuData and AnnData in the AnnData documentation.

Zarr is a cloud-friendly format for chunked N-dimensional arrays. Zarr is another supported serialisation format for MuData objects:

Just as with .h5mu files, MuData objects saved in .zarr format resemble how AnnData objects are stored, with one additional level of abstraction:

Multimodal data objects

MuData specification [RFC]

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
mdata.write("mudata.h5mu")
```

Example 2 (unknown):
```unknown
> h5ls mudata.h5mu
mod                      Group
obs                      Group
obsm                     Group
var                      Group
varm                     Group

> h5ls data/mudata.h5mu/mod
atac                     Group
rna                      Group
```

Example 3 (python):
```python
adata = mudata.read("mudata.h5mu/rna")

mudata.write("mudata.h5mu/rna", adata)
```

Example 4 (unknown):
```unknown
mudata.read()
```

Example 5 (unknown):
```unknown
mudata.read_h5mu()
```

Example 6 (unknown):
```unknown
mudata.read_h5ad()
```

Example 7 (unknown):
```unknown
mdata = mudata.read_zarr("mudata.zarr")

mdata.write_zarr("mudata.zarr")
```

Example 8 (unknown):
```unknown
> tree -L 1 mudata.zarr
mudata.zarr
├── mod
├── obs
├── obsm
├── obsmap
├── obsp
├── uns
├── var
├── varm
├── varmap
└── varp
```

---

## Input data — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_io_input.html

**Contents:**
- Input data
- Contents
- Input data#
- AnnData objects#
- Omics data#
- Remote storage#
  - S3#

A default way to import MuData is the following:

There are various ways in which the data can be provided to create a MuData object:

MuData object can be constructed from a dictionary of existing AnnData objects:

AnnData objects themselves can be easily constructed from NumPy arrays and/or Pandas DataFrames annotating features (variables) and samples/cells (observations). This makes it a rather general data format to work with any type of high-dimensional data.

Please see more details on how to operate on AnnData objects in the anndata documentation.

When data fromats specific to genomics are of interest, specialised readers can be found in analysis frameworks such as muon. These functions, including the ones for Cell Ranger count matrices as well as Snap files, are described here.

MuData objects can be read and cached from remote locations including via HTTP(S) or from S3 buckets. This is achieved via [fsspec](fsspec/filesystem_spec). For example, to read a MuData object from a remote server:

A caching layer can be added in the following way:

For more fsspec usage examples see [its documentation](https://filesystem-spec.readthedocs.io/).

MuData objects in the .h5mu format stored in an S3 bucket can be read with fsspec as well:

MuData objects stored in the .zarr format in an S3 bucket can be read from a mapping:

Multimodal data objects

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (python):
```python
from mudata import MuData
```

Example 2 (python):
```python
mdata = MuData({'rna': adata_rna, 'atac': adata_atac})
```

Example 3 (python):
```python
from anndata import AnnData
adata = AnnData(X=matrix, obs=metadata_df, var=features_df)
```

Example 4 (python):
```python
import fsspec

fname = "https://github.com/gtca/h5xx-datasets/raw/main/datasets/minipbcite.h5mu?download="
with fsspec.open(fname) as f:
   mdata = mudata.read_h5mu(f)
```

Example 5 (unknown):
```unknown
fname_cached = "filecache::" + fname
with fsspec.open(fname_cached, filecache={'cache_storage': '/tmp/'}) as f:
   mdata = mudata.read_h5mu(f)
```

Example 6 (unknown):
```unknown
storage_options = {
   'endpoint_url': 'localhost:9000',
   'key': 'AWS_ACCESS_KEY_ID',
   'secret': 'AWS_SECRET_ACCESS_KEY',
}

with fsspec.open('s3://bucket/dataset.h5mu', **storage_options) as f:
   mudata.read_h5mu(f)
```

Example 7 (python):
```python
import s3fs

s3 = s3fs.S3FileSystem(**storage_options)
store = s3.get_mapper('s3://bucket/dataset.zarr')
mdata = mudata.read_zarr(store)
```

---
