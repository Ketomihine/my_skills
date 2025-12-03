# Mudata-Complete - Tutorials

**Pages:** 3

---

## MuData nuances — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_notebooks_nuances.html

**Contents:**
- MuData nuances
- Contents
- MuData nuances#
- Variable names#
  - Variable names in AnnData objects#
- Update#
  - Filtering data#
  - Observations annotations#
  - Variables#

This is the sharp bits page for mudata, which provides information on the nuances when working with MuData objects.

First, install and import mudata and other libraries.

Prepare some simple AnnData objects:

NB:It is best to keep variable names unique across all the modalities. This will help to avoid ambiguity as well as performance of some functionality such as updating (see below).

MuData is designed with features (variables) being different in different modalities in mind. Hence their names should be unique and different between modalities. In other words, .var_names are checked for uniqueness across modalities.

This behaviour ensures all the functions are easy to reason about. For instance, if there is a var_name that is present in both modalities, what happens during plotting a joint embedding from .obsm coloured by this var_name is not strictly defined.

Nevertheless, MuData can accommodate modalities with duplicated .var_names. For the typical workflows, we recommend renaming them manually or calling .var_names_make_unique().

In the example above it is worth pointing out that .var_names_make_unique() is an in-place operation, just as the same method is in anndata.

Hence original AnnData objects’ .var_names have also been modified:

NB:If individual modalities are changed, updating the MuData object containing it might be required.

Modalities in MuData objects are full-featured AnnData objects. Hence they can be operated individually, and their MuData parent will have to be updated to fetch this information.

NB: Starting from v0.3, mudata will be adopting a more flexible approach to metadata management: updating global index with .update() will become independent from managing columns, which can now be done with .pull_obs()/.pull_var() and .push_obs()/.push_var().

See more about annotations management in in the respective tutorial.

In some cases some observations (or variables) can be dropped from all the contained modalities:

While smaller_mdata now includes modalities with fewer observations, it currently does not know about this change:

.update() method will fetch these updates:

Notice the global dimensions are now correctly reflected in the MuData object.

Consider the following example: a new column has been added to a modality-specific metadata table:

While mdata includes mod1 as its first modality, nothing has changed at the global level of the annotation:

.update() method will only sync the obs_names:

If we need the annotation at the global level, we can copy it from the all the underlying modalities:

As MuData objects are designed with shared observations by default, this annotation is automatically prefixed by the modality that originated this annotation.

There is however flexibility when it comes to using prefixes for observations annotations that are specific to individual modalities:

On the other hand, for variables, the default consideration is that they are unique to their modalities. This allows us to merge annotations across modalities, when possible.

See how e.g. muon operates with MuData objects and enables access to modality-specific slots beyond just metadata in the tutorials.

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
%pip install mudata
```

Example 2 (python):
```python
import mudata
from mudata import MuData, AnnData
```

Example 3 (unknown):
```unknown
mudata.set_options(pull_on_update=False)
```

Example 4 (unknown):
```unknown
<mudata._core.config.set_options at 0x148b0fa90>
```

Example 5 (python):
```python
import numpy as np
import pandas as pd
```

Example 6 (python):
```python
n, d1, d2, k = 1000, 100, 200, 10

np.random.seed(1)
z = np.random.normal(loc=np.arange(k), scale=np.arange(k)*2, size=(n,k))
w1 = np.random.normal(size=(d1,k))
w2 = np.random.normal(size=(d2,k))

mod1 = AnnData(X=np.dot(z, w1.T))
mod2 = AnnData(X=np.dot(z, w2.T))
```

Example 7 (unknown):
```unknown
.var_names_make_unique()
```

Example 8 (python):
```python
mdata = MuData({"mod1": mod1, "mod2": mod2})
print(mdata.var_names)
mdata.var_names_make_unique()
print(mdata.var_names)
```

Example 9 (unknown):
```unknown
Index(['0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
       ...
       '190', '191', '192', '193', '194', '195', '196', '197', '198', '199'],
      dtype='object', length=300)
Index(['mod1:0', 'mod1:1', 'mod1:2', 'mod1:3', 'mod1:4', 'mod1:5', 'mod1:6',
       'mod1:7', 'mod1:8', 'mod1:9',
       ...
       'mod2:190', 'mod2:191', 'mod2:192', 'mod2:193', 'mod2:194', 'mod2:195',
       'mod2:196', 'mod2:197', 'mod2:198', 'mod2:199'],
      dtype='object', length=300)
```

Example 10 (unknown):
```unknown
/usr/local/opt/python@3.11/Frameworks/Python.framework/Versions/3.11/lib/python3.11/site-packages/mudata/_core/mudata.py:1558: UserWarning: Modality names will be prepended to var_names since there are identical var_names in different modalities.
  warnings.warn(
```

Example 11 (unknown):
```unknown
.var_names_make_unique()
```

Example 12 (unknown):
```unknown
mdata["mod1"].var_names[:10]
```

Example 13 (unknown):
```unknown
Index(['mod1:0', 'mod1:1', 'mod1:2', 'mod1:3', 'mod1:4', 'mod1:5', 'mod1:6',
       'mod1:7', 'mod1:8', 'mod1:9'],
      dtype='object')
```

Example 14 (unknown):
```unknown
.pull_obs()
```

Example 15 (unknown):
```unknown
.pull_var()
```

Example 16 (unknown):
```unknown
.push_obs()
```

Example 17 (unknown):
```unknown
.push_var()
```

Example 18 (unknown):
```unknown
mdata.obs["dummy_index"] = range(len(mdata))

smaller_mdata = mdata.copy()

smaller_mdata.mod['mod1'] = mod1[:900]
smaller_mdata.mod['mod2'] = mod2[:900]
```

Example 19 (unknown):
```unknown
smaller_mdata
```

Example 20 (unknown):
```unknown
smaller_mdata
```

Example 21 (unknown):
```unknown
MuData object with n_obs × n_vars = 1000 × 300
  obs:      'dummy_index'
  2 modalities
    mod1:   900 x 100
    mod2:   900 x 200
```

Example 22 (python):
```python
print(max(smaller_mdata.obs['dummy_index']))
```

Example 23 (unknown):
```unknown
smaller_mdata.update()
smaller_mdata
```

Example 24 (unknown):
```unknown
MuData object with n_obs × n_vars = 900 × 300
  obs:      'dummy_index'
  2 modalities
    mod1:   900 x 100
    mod2:   900 x 200
```

Example 25 (python):
```python
print(max(smaller_mdata.obs['dummy_index']))
```

Example 26 (unknown):
```unknown
mod1.obs["mod1_profiled"] = True
```

Example 27 (unknown):
```unknown
mdata.obs.columns
```

Example 28 (unknown):
```unknown
Index(['dummy_index'], dtype='object')
```

Example 29 (python):
```python
# default from v0.4
mudata.set_options(pull_on_update=False)
```

Example 30 (unknown):
```unknown
<mudata._core.config.set_options at 0x1491e95d0>
```

Example 31 (python):
```python
mdata.update()
print(mdata.obs.columns)
```

Example 32 (unknown):
```unknown
Index(['dummy_index'], dtype='object')
```

Example 33 (python):
```python
mdata.pull_obs()
print(mdata.obs.columns)
```

Example 34 (unknown):
```unknown
Index(['dummy_index', 'mod1:mod1_profiled'], dtype='object')
```

Example 35 (unknown):
```unknown
del mdata.obs["mod1:mod1_profiled"]
```

Example 36 (python):
```python
mdata.pull_obs(prefix_unique=False)
print(mdata.obs.columns)
```

Example 37 (unknown):
```unknown
Index(['dummy_index', 'mod1_profiled'], dtype='object')
```

Example 38 (unknown):
```unknown
mod1.var["assay"] = "A"
mod2.var["assay"] = "B"

# Will fetch these values
mdata.pull_var()
```

Example 39 (python):
```python
np.random.seed(10)
mdata.var.sample(5)
```

---

## Axes in MuData — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_notebooks_axes.html

**Contents:**
- Axes in MuData
- Contents
- Axes in MuData#
- Imports#
- Multimodal: axis=0#
- Multidataset: axis=1#
- Different views on one modality: axis=-1#

This notebooks introduces axes interface that supercharges MuData to be used beyond multimodal data storage.

Briefly, the default multimodal storage means that the modalities (AnnData objects) have observations as a shared axis (axis=0), and the variables are effectively concatenated.

We can imagine a symmetrical storage model where the variables are shared and observations are concatenated. This is possible with axis=1 provided at MuData creation time.

More than that, in some cases we might want to relax constraints even more and assume that both observations and variables are in fact shared. This allows, for instance, to store subsets of features in the same object. As both axes are shared, a convention is used here, and it is axis=-1.

First, install and import mudata and other libraries.

As expected, this is the default behaviour.

To illustrate it, let’s prepare some modalities first:

As axis=0 corresponds to shared observations, the features should be specific to their modalities. The variable names, however, are unique, which the warning is displayed about:

In real-world workflows we expect to be able to identify features by their (unique) names:

Now, AnnData objects can represent e.g. multiple scRNA-seq datasets. When analysing them together, it is convenient to store them in one object. This object can then incorporate annotations such as a joint embedding of the datasets.

What would happen if we create a MuData without specifying the axis?

By default, variables are dataset/modality-specific so the number of features in MuData will be d + d = 2000. Cells are considered shared but here, obs_names are unique for each dataset, so the number of cells will be n1 + n2 = 600.

Now, if we point the shared axes to be variables:

In some workflows, like the ones with scVI, AnnData objects typically contain only selected features, e.g. genes. Raw counts for all of the genes are still valuable to keep, for other analyses.

MuData handles this scenario using the axis=-1 convention.

What would happen if we create a MuData with axis=0?

With axis=0, cells are (fully) shared (100), variables are concatenated (1200). As the names for the latter intersect between AnnData objects, a warning will be displayed.

What would happen if we create a MuData with axis=1?

With axis=1, variables are shared (900), while the cells are dataset-specific (200). As the names for the latter are actually the same in both AnnData objects, a warning will be displayed.

What we want from a MuData object is to be of dimensions (100, 900) — cells are the same for both AnnData objects as well as a subset of features.

That’s what we achieve when we point that both axes are shared:

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
%pip install mudata
```

Example 2 (python):
```python
import mudata as md
from mudata import MuData, AnnData
```

Example 3 (python):
```python
import numpy as np
import pandas as pd

np.random.seed(1)
```

Example 4 (python):
```python
n, d1, d2 = 100, 1000, 1500

ax = AnnData(np.random.normal(size=(n,d1)))

ay = AnnData(np.random.normal(size=(n,d2)))
```

Example 5 (unknown):
```unknown
# same as:
#   mdata = MuData({"x": ax, "y": ay})
mdata = MuData({"x": ax, "y": ay}, axis=0)
mdata
```

Example 6 (unknown):
```unknown
/usr/local/opt/python@3.8/Frameworks/Python.framework/Versions/3.8/lib/python3.8/site-packages/mudata/src/mudata/_core/mudata.py:869: UserWarning: Cannot join columns with the same name because var_names are intersecting.
  warnings.warn(
```

Example 7 (unknown):
```unknown
MuData object with n_obs × n_vars = 100 × 2500
  2 modalities
    x:      100 x 1000
    y:      100 x 1500
```

Example 8 (python):
```python
print("ax.var_names: [", ", ".join(ax.var_names.values[:5]) + ", ..., ", ax.var_names.values[d1-1], "]")
print("ay.var_names: [", ", ".join(ay.var_names.values[:5]) + ", ..., ", ay.var_names.values[d2-1], "]")
```

Example 9 (unknown):
```unknown
ax.var_names: [ 0, 1, 2, 3, 4, ...,  999 ]
ay.var_names: [ 0, 1, 2, 3, 4, ...,  1499 ]
```

Example 10 (unknown):
```unknown
ax.var_names = [f"x_var{i+1}" for i in range(d1)]
ay.var_names = [f"y_var{i+1}" for i in range(d2)]
```

Example 11 (unknown):
```unknown
mdata = MuData({"x": ax, "y": ay}, axis=0)
mdata
```

Example 12 (unknown):
```unknown
MuData object with n_obs × n_vars = 100 × 2500
  2 modalities
    x:      100 x 1000
    y:      100 x 1500
```

Example 13 (python):
```python
n1, n2, d = 100, 500, 1000

ad1 = AnnData(np.random.normal(size=(n1,d)))
ad2 = AnnData(np.random.normal(size=(n2,d)))
```

Example 14 (unknown):
```unknown
# Cell barcodes are dataset-specific
ad1.obs_names = [f"dat1-cell{i+1}" for i in range(n1)]
ad2.obs_names = [f"dat2-cell{i+1}" for i in range(n2)]
```

Example 15 (unknown):
```unknown
mdata = MuData({"dat1": ad1, "dat2": ad2})
mdata
```

Example 16 (unknown):
```unknown
d + d = 2000
```

Example 17 (unknown):
```unknown
n1 + n2 = 600
```

Example 18 (unknown):
```unknown
UserWarning: Cannot join columns with the same name because var_names are intersecting.

MuData object with n_obs × n_vars = 600 × 2000
  2 modalities
    dat1:   100 x 1000
    dat2:   500 x 1000
```

Example 19 (unknown):
```unknown
mdata = MuData({"dat1": ad1, "dat2": ad2}, axis=1)
mdata
```

Example 20 (unknown):
```unknown
MuData object with n_obs × n_vars = 600 × 1000 (shared var)
  2 modalities
    dat1:   100 x 1000
    dat2:   500 x 1000
```

Example 21 (python):
```python
n, d_raw, d_preproc = 100, 900, 300

a_raw = AnnData(np.random.normal(size=(n,d_raw)))
a_preproc = a_raw[:,np.sort(np.random.choice(np.arange(d_raw), d_preproc, replace=False))].copy()
```

Example 22 (unknown):
```unknown
mdata = MuData({"raw": a_raw, "preproc": a_preproc}, axis=0)
mdata
```

Example 23 (unknown):
```unknown
UserWarning: Cannot join columns with the same name because var_names are intersecting.

MuData object with n_obs × n_vars = 100 × 1200
  2 modalities
    raw:    100 x 900
    preproc:    100 x 300
```

Example 24 (unknown):
```unknown
mdata = MuData({"raw": a_raw, "preproc": a_preproc}, axis=1)
mdata
```

Example 25 (unknown):
```unknown
UserWarning: Cannot join columns with the same name because obs_names are intersecting.

MuData object with n_obs × n_vars = 200 × 900
  2 modalities
    raw:    100 x 900
    preproc:    100 x 300
```

Example 26 (unknown):
```unknown
mdata = MuData({"raw": a_raw, "preproc": a_preproc}, axis=-1)
mdata
```

Example 27 (unknown):
```unknown
MuData object with n_obs × n_vars = 100 × 900 (shared obs and var)
  2 modalities
    raw:    100 x 900
    preproc:        100 x 300
```

---

## Managing annotations — mudata documentation

**URL:** http://127.0.0.1:9060/en_latest_notebooks_annotations_management.html

**Contents:**
- Managing annotations
- Contents
- Managing annotations#
- Annotations in multimodal objects#
  - Pulling annotations#
    - Pulling feature annotations with .pull_var()#
    - Pulling samples annotations with .pull_obs()#
  - Pushing annotations#
    - Pushing feature annotations with .push_var()#
    - Pushing samples annotations with .push_obs()#
- Multi-dataset annotations#
- Stages annotations#
- Nested MuData objects#

MuData objects have multimodal annotations stored in the same way as AnnData objects. For instance, observations are annotated using the .obs table, and variables are annotated usign the .var table.

As observations and variables of the MuData object are derived from observations and variables of individual modalities, it can be useful to copy or to move annotations between the global table and the tables of individual modalities tables.

For this, mudata offers .pull_obs() / .pull_var() methods to copy metadata from individual modalities to the global annotation (.obs or .var). The opposite flow of metadata — from global metadata to individual modalities — can be achieved with .push_obs() / .push_var() methods.

There are a few parameters that can help to specify which annotations to be pulled. Generally, there are two ways of specifying the annotation columnns: providing them explicitely with columns=[...] and providing the types of columns to be pulled (e.g. common or unique).

For demonstration purposes, we will use a simple MuData object with some annotations for the features:

All columns. By default, all columns will be pulled:

``columns=…`` Individual columns can be specified to be used in this operation. Both colname and modname:colname formats are supported.

A column that is present across modalities will be pulled from all the modalities:

Pull particular columns, e.g. a single column from a specified modality:

As a result, mdata.var['mod2:highly_variable'] will be a nullable boolean array with corresponding values from mdata['mod2'].var.highly_variable. The value of highly_variable for features from other modalities is NA.

``common``, ``nonunique``, ``unique`` Note that the common annotation is now prefixed with a modality name as it is has been requested from a limited set of modalities. In this case it behaves similarly to a unique column such as is_region in the mod3. The third type of annotations is non-unique — those are the ones that are present in some but not all modalities.

This makes it possible to pull only unique, i.e. modality-specific, columns:

… just as it is possible to pull a specific unique column without specifying the modality name:

``join_common=…, join_nonunique=…`` Use join_common=False and join_nonunique=True to change if the annotations are collated across modalities. Unique columns are always prefixed by modality name.

Compare join_nonunique=False:

— with join_nonunique=True:

``mods=…`` It is also possible to limit the amount of modalities to pull columns from. For example, columns=["mod1:highly_variable", "mod3:highly_variable"] can also be expressed as

Last but not least, columns can be automatically dropped from source.

The highly_variable label has thus been effectively moved from the individual modalities to the global annotation:

Annotating individual observations is one of the key steps of analytical workflows. For instance, in single-cell sequencing datasets, observations are individual cells, and annotating their identity (cell type, cell state, etc.) as well as managing their source (tissue, organ, donor identity, species) are pivotal for understainding the underlying biology. Those operations are also complicated by multi-layered structure of multimodal datasets.

The .pull_obs() method of MuData aims to abstract this complexity away.

For demonstration purposes, we will use a simple MuData object with some annotations for the observations:

In a multimodal object, observations are shared across modalities. For this reason, join_* arguments cannot be set to True, and the annotations will always be prefixed with a modality name. Apart from this, the underlying implementation as well as the available parameters are the same as demonstrated above for .var.

All columns. By default, all columns will be pulled:

``columns=…`` Individual columns can be specified to be used in this operation. Both colname and modname:colname formats are supported.

A column that is present across modalities will be pulled from all the modalities:

Pull particular columns, e.g. a single column from a specified modality:

``common``, ``nonunique``, ``unique`` Column types are deduced according to the presence in all / some / single modality(-ies). Because of the sharedness structure, they will all be prefixed by a modality name:

So it is possible to pull only unique, i.e. modality-specific, columns:

… just as it is possible to pull a specific unique column without specifying the modality name:

``mods=…`` It is also possible to limit the amount of modalities to pull columns from. For example, columns=["mod1:qc", "mod3:qc"] can also be expressed as

Last but not least, columns can be automatically dropped from source.

The qc label has thus been effectively moved from the individual modalities to the global annotation:

Annotations can also be pushed from the global .var or .obs table to the individual modalities.

For demonstration purposes, we will use a simple MuData object with some global annotations for the features:

``push_var()`` will add a highly_variable column to each modality and a if_mod2 column to the mod2 modality:

``common=``, ``prefixed=`` options can be used to adjust the selection of columns to be pushed — non-prefixed (common) ones and/or the ones prefixed with modality name.

… or only prefixed columns can be pushed:

Prefixed columns are pushed to the respective modalities.

Alternatively, ``columns=`` allows to provide an explicit list of columns to be propagated to modalities, and ``mods=`` allows to limit the modalities for propagating annotations:

Annotations can be also dropped from the mdata.var after pushing them from individual modalities with ``drop=True`` — or just dropped without propagation with ``only_drop=True``:

This will propagate highly_variable column to all the modalities and drop it from the mdata.var, and will also drop mdata.var.if_mod2 column:

For demonstration purposes, we will use a simple MuData object with some global annotations for the observations:

``push_obs()`` will add a true column to each modality:

``common=``, ``prefixed=`` options can be used to adjust the selection of columns to be pushed — non-prefixed (common) ones and/or the ones prefixed with modality name:

Alternatively, ``columns=`` allows to provide an explicit list of columns to be propagated to modalities, and ``mods=`` allows to limit the modalities for propagating annotations:

Annotations can be also dropped from mdata.obs after pushing them from individual modalities with ``drop=True`` — or just dropped without propagation with ``only_drop=True``:

This will just drop mdata.var.true column:

The axes interface enables MuData to be used beyond multimodal data. This includes multi-dataset containers with axis=1 (shared features) and data subsets with axis=-1 (shared observations and features).

MuData objects with mdata.axis == -1 can contains “modalities” that have both samples and features shared. This can be useful for example for storing different processing stages, with both samples and features being filtered out with some quality control (QC) procedures.

Similarly to other axes, .pull_obs()/pull_var() and .push_obs()/.push_var() work as well.

Annotations can be also managed for nested MuData objects:

Propagation is not recursive by intention, and annotations in the inner mod1 should be explicitely pushed down to individual AnnData objects when desired:

An example of the recursive push_obs() operation:

© Copyright 2020 - 2024, Danila Bredikhin.

**Examples:**

Example 1 (unknown):
```unknown
.pull_var()
```

Example 2 (unknown):
```unknown
.pull_obs()
```

Example 3 (unknown):
```unknown
.push_var()
```

Example 4 (unknown):
```unknown
.push_obs()
```

Example 5 (unknown):
```unknown
.pull_obs()
```

Example 6 (unknown):
```unknown
.pull_var()
```

Example 7 (unknown):
```unknown
.push_obs()
```

Example 8 (unknown):
```unknown
.push_var()
```

Example 9 (python):
```python
import numpy as np
import pandas as pd
from mudata import *
```

Example 10 (unknown):
```unknown
columns=[...]
```

Example 11 (unknown):
```unknown
.pull_var()
```

Example 12 (python):
```python
def make_mdata():
    N = 100
    D1, D2, D3 = 10, 20, 30
    D = D1 + D2 + D3

    mod1 = AnnData(np.arange(0, 100, 0.1).reshape(-1, D1))
    mod1.obs_names = [f"obs{i}" for i in range(mod1.n_obs)]
    mod1.var_names = [f"var{i}" for i in range(D1)]

    mod2 = AnnData(np.arange(3101, 5101, 1).reshape(-1, D2))
    mod2.obs_names = mod1.obs_names.copy()
    mod2.var_names = [f"var{i}" for i in range(D1, D1 + D2)]

    mod3 = AnnData(np.arange(5101, 8101, 1).reshape(-1, D3))
    mod3.obs_names = mod1.obs_names.copy()
    mod3.var_names = [f"var{i}" for i in range(D1 + D2, D)]

    # common column already present in all modalities
    mod1.var["highly_variable"] = True
    mod2.var["highly_variable"] = np.tile([False, True], D2 // 2)
    mod3.var["highly_variable"] = np.tile([True, False], D3 // 2)

    # column present in some (2 out of 3) modalities (non-unique)
    mod2.var["arange"] = np.arange(D2)
    mod3.var["arange"] = np.arange(D3)

    # column present in one modality (unique)
    mod3.var["is_region"] = True

    mdata = MuData({"mod1": mod1, "mod2": mod2, "mod3": mod3})
    return mdata
```

Example 13 (python):
```python
mdata = make_mdata()
# TODO: shouldn't be needed from 0.4
# mdata.update(pull=False)
mdata.var = mdata.var.loc[:,[]]
```

Example 14 (unknown):
```unknown
MuData object with n_obs × n_vars = 100 × 60
  3 modalities
    mod1:   100 x 10
      var:  'highly_variable'
    mod2:   100 x 20
      var:  'highly_variable', 'arange'
    mod3:   100 x 30
      var:  'highly_variable', 'arange', 'is_region'
```

Example 15 (unknown):
```unknown
mdata.pull_var(join_nonunique=True)
mdata.var.dtypes
```

Example 16 (unknown):
```unknown
highly_variable    boolean
arange             float64
mod3:is_region     boolean
dtype: object
```

Example 17 (unknown):
```unknown
# Clean up
mdata.var = mdata.var.loc[:,[]]
```

Example 18 (unknown):
```unknown
modname:colname
```

Example 19 (python):
```python
mdata.pull_var(columns=["highly_variable"])
print(f"{(~pd.isnull(mdata.var.highly_variable)).sum()} values in mdata.var.highly_variable")
mdata.var.dtypes
```

Example 20 (unknown):
```unknown
60 values in mdata.var.highly_variable
```

Example 21 (unknown):
```unknown
highly_variable    boolean
dtype: object
```

Example 22 (unknown):
```unknown
mdata.var = mdata.var.loc[:,[]]
```

Example 23 (python):
```python
mdata.pull_var(columns=["mod2:highly_variable"])
print(f"{(~pd.isnull(mdata.var['mod2:highly_variable'])).sum()} values in mdata.var['mod2:highly_variable']")
mdata.var.dtypes
```

Example 24 (unknown):
```unknown
20 values in mdata.var['mod2:highly_variable']
```

Example 25 (unknown):
```unknown
mod2:highly_variable    boolean
dtype: object
```

Example 26 (unknown):
```unknown
mdata.var = mdata.var.loc[:,[]]
```

Example 27 (unknown):
```unknown
mdata.var['mod2:highly_variable']
```

Example 28 (unknown):
```unknown
mdata['mod2'].var.highly_variable
```

Example 29 (unknown):
```unknown
highly_variable
```

Example 30 (unknown):
```unknown
mdata.pull_var(common=True, nonunique=True, unique=False)
mdata.var.dtypes
```

Example 31 (unknown):
```unknown
highly_variable    boolean
mod2:arange        float64
mod3:arange        float64
dtype: object
```

Example 32 (unknown):
```unknown
mdata.var = mdata.var.loc[:,[]]
```

Example 33 (unknown):
```unknown
# unique column
mdata.pull_var(unique=True, common=False, nonunique=False)
mdata.var.dtypes
```

Example 34 (unknown):
```unknown
mod3:is_region    boolean
dtype: object
```

Example 35 (unknown):
```unknown
mdata.var = mdata.var.loc[:,[]]
```

Example 36 (unknown):
```unknown
# unique column
mdata.pull_var(columns=["is_region"])
mdata.var.dtypes
```

Example 37 (unknown):
```unknown
mod3:is_region    boolean
dtype: object
```

Example 38 (unknown):
```unknown
mdata.var = mdata.var.loc[:,[]]
```

Example 39 (unknown):
```unknown
join_common=False
```

Example 40 (unknown):
```unknown
join_nonunique=True
```

Example 41 (unknown):
```unknown
join_nonunique=False
```

Example 42 (unknown):
```unknown
mdata.pull_var(columns=["arange"], join_nonunique=False)
mdata.var.dtypes
```

Example 43 (unknown):
```unknown
mod2:arange    float64
mod3:arange    float64
dtype: object
```

Example 44 (unknown):
```unknown
mdata.var = mdata.var.loc[:,[]]
```

Example 45 (unknown):
```unknown
join_nonunique=True
```

Example 46 (unknown):
```unknown
mdata.pull_var(columns=["arange"], join_nonunique=True)
mdata.var.dtypes
```

Example 47 (unknown):
```unknown
arange    float64
dtype: object
```

Example 48 (unknown):
```unknown
mdata.var = mdata.var.loc[:,[]]
```

Example 49 (unknown):
```unknown
columns=["mod1:highly_variable", "mod3:highly_variable"]
```

Example 50 (unknown):
```unknown
mdata.pull_var(columns=["highly_variable"], mods=["mod1", "mod3"])
mdata.var.dtypes
```

Example 51 (unknown):
```unknown
mod1:highly_variable    boolean
mod3:highly_variable    boolean
dtype: object
```

Example 52 (unknown):
```unknown
mdata.var = mdata.var.loc[:,[]]
```

Example 53 (unknown):
```unknown
mdata.pull_var(nonunique=False, unique=False, drop=True)
mdata.var.dtypes
```

Example 54 (unknown):
```unknown
highly_variable    boolean
dtype: object
```

Example 55 (unknown):
```unknown
highly_variable
```

Example 56 (python):
```python
for mod in mdata.mod.values():
    print("highly_variable" in mod.var.columns)
```

Example 57 (unknown):
```unknown
False
False
False
```

Example 58 (unknown):
```unknown
.pull_obs()
```

Example 59 (unknown):
```unknown
.pull_obs()
```

Example 60 (python):
```python
def make_mdata():
    N = 100
    D1, D2, D3 = 10, 20, 30
    D = D1 + D2 + D3

    mod1 = AnnData(np.arange(0, 100, 0.1).reshape(-1, D1))
    mod1.obs_names = [f"obs{i}" for i in range(mod1.n_obs)]
    mod1.var_names = [f"var{i}" for i in range(D1)]

    mod2 = AnnData(np.arange(3101, 5101, 1).reshape(-1, D2))
    mod2.obs_names = mod1.obs_names.copy()
    mod2.var_names = [f"var{i}" for i in range(D1, D1 + D2)]

    mod3 = AnnData(np.arange(5101, 8101, 1).reshape(-1, D3))
    mod3.obs_names = mod1.obs_names.copy()
    mod3.var_names = [f"var{i}" for i in range(D1 + D2, D)]

    # common column already present in all modalities
    mod1.obs["qc"] = True
    mod2.obs["qc"] = True
    mod3.obs["qc"] = np.tile([True, False], N // 2)

    # column present in some (2 out of 3) modalities (non-unique)
    mod2.obs["arange"] = np.arange(N)
    mod3.obs["arange"] = np.arange(N, 2*N)

    # column present in one modality (unique)
    mod3.obs["mod3_cell"] = True

    mdata = MuData({"mod1": mod1, "mod2": mod2, "mod3": mod3})
    return mdata
```

Example 61 (python):
```python
mdata = make_mdata()
# TODO: shouldn't be needed from 0.4
# mdata.update(pull=False)
mdata.obs = mdata.obs.loc[:,[]]
```

Example 62 (unknown):
```unknown
MuData object with n_obs × n_vars = 100 × 60
  3 modalities
    mod1:   100 x 10
      obs:  'qc'
    mod2:   100 x 20
      obs:  'qc', 'arange'
    mod3:   100 x 30
      obs:  'qc', 'arange', 'mod3_cell'
```

Example 63 (unknown):
```unknown
mdata.pull_obs()
mdata.obs.dtypes
```

Example 64 (unknown):
```unknown
mod1:qc           boolean
mod2:arange         int64
mod2:qc           boolean
mod3:arange         int64
mod3:mod3_cell    boolean
mod3:qc           boolean
dtype: object
```

Example 65 (unknown):
```unknown
# Clean up
mdata.obs = mdata.obs.loc[:,[]]
```

Example 66 (unknown):
```unknown
modname:colname
```

Example 67 (unknown):
```unknown
mdata.pull_obs(columns=["qc"])
mdata.obs.dtypes
```

Example 68 (unknown):
```unknown
mod1:qc    boolean
mod2:qc    boolean
mod3:qc    boolean
dtype: object
```

Example 69 (unknown):
```unknown
mdata.obs = mdata.obs.loc[:,[]]
```

Example 70 (unknown):
```unknown
mdata.pull_obs(columns=["mod2:qc"])
mdata.obs.dtypes
```

Example 71 (unknown):
```unknown
mod2:qc    boolean
dtype: object
```

Example 72 (unknown):
```unknown
mdata.obs = mdata.obs.loc[:,[]]
```

Example 73 (unknown):
```unknown
mdata.pull_obs(common=True, nonunique=True, unique=False)
mdata.obs.dtypes
```

Example 74 (unknown):
```unknown
mod1:qc        boolean
mod2:arange      int64
mod2:qc        boolean
mod3:arange      int64
mod3:qc        boolean
dtype: object
```

Example 75 (unknown):
```unknown
mdata.obs = mdata.obs.loc[:,[]]
```

Example 76 (unknown):
```unknown
# unique column
mdata.pull_obs(unique=True, common=False, nonunique=False)
mdata.obs.dtypes
```

Example 77 (unknown):
```unknown
mod3:mod3_cell    boolean
dtype: object
```

Example 78 (unknown):
```unknown
mdata.obs = mdata.obs.loc[:,[]]
```

Example 79 (unknown):
```unknown
# unique column
mdata.pull_obs(columns=["mod3_cell"])
mdata.obs.dtypes
```

Example 80 (unknown):
```unknown
mod3:mod3_cell    boolean
dtype: object
```

Example 81 (unknown):
```unknown
mdata.obs = mdata.obs.loc[:,[]]
```

Example 82 (unknown):
```unknown
columns=["mod1:qc", "mod3:qc"]
```

Example 83 (unknown):
```unknown
mdata.pull_obs(columns=["qc"], mods=["mod1", "mod3"])
mdata.obs.dtypes
```

Example 84 (unknown):
```unknown
mod1:qc    boolean
mod3:qc    boolean
dtype: object
```

Example 85 (unknown):
```unknown
mdata.obs = mdata.obs.loc[:,[]]
```

Example 86 (unknown):
```unknown
mdata.pull_obs(nonunique=False, unique=False, drop=True)
mdata.obs.dtypes
```

Example 87 (unknown):
```unknown
mod1:qc    boolean
mod2:qc    boolean
mod3:qc    boolean
dtype: object
```

Example 88 (python):
```python
for mod in mdata.mod.values():
    print("qc" in mod.obs.columns)
```

Example 89 (unknown):
```unknown
False
False
False
```

Example 90 (unknown):
```unknown
.push_var()
```

Example 91 (python):
```python
def make_mdata():
    N = 100
    D1, D2, D3 = 10, 20, 30
    D = D1 + D2 + D3

    mod1 = AnnData(np.arange(0, 100, 0.1).reshape(-1, D1))
    mod1.obs_names = [f"obs{i}" for i in range(mod1.n_obs)]
    mod1.var_names = [f"var{i}" for i in range(D1)]

    mod2 = AnnData(np.arange(3101, 5101, 1).reshape(-1, D2))
    mod2.obs_names = mod1.obs_names.copy()
    mod2.var_names = [f"var{i}" for i in range(D1, D1 + D2)]

    mod3 = AnnData(np.arange(5101, 8101, 1).reshape(-1, D3))
    mod3.obs_names = mod1.obs_names.copy()
    mod3.var_names = [f"var{i}" for i in range(D1 + D2, D)]

    mdata = MuData({"mod1": mod1, "mod2": mod2, "mod3": mod3})

    # common column to be propagated to all modalities
    mdata.var["highly_variable"] = True

    # prefix column to be propagated to the respective modalities
    mdata.var["mod2:if_mod2"] = np.concatenate([
        np.repeat(pd.NA, D1),
        np.repeat(True, D2),
        np.repeat(pd.NA, D3),
    ])

    return mdata
```

Example 92 (unknown):
```unknown
mdata = make_mdata()
```

Example 93 (unknown):
```unknown
MuData object with n_obs × n_vars = 100 × 60
  var:      'highly_variable'
  3 modalities
    mod1:   100 x 10
    mod2:   100 x 20
    mod3:   100 x 30
```

Example 94 (unknown):
```unknown
highly_variable
```

Example 95 (unknown):
```unknown
mdata.push_var()
```

Example 96 (python):
```python
for m in mdata.mod.keys():
    print(mdata[m].var.dtypes)
```

Example 97 (unknown):
```unknown
highly_variable    bool
dtype: object
highly_variable      bool
if_mod2            object
dtype: object
highly_variable    bool
dtype: object
```

Example 98 (unknown):
```unknown
# Clean up
for m in mdata.mod.keys():
    mdata[m].var = mdata[m].var.loc[:,[]]
```

Example 99 (unknown):
```unknown
mdata.push_var(common=True, prefixed=False)
```

Example 100 (python):
```python
for m in mdata.mod.keys():
    print(mdata[m].var.dtypes)
```

Example 101 (unknown):
```unknown
highly_variable    bool
dtype: object
highly_variable    bool
dtype: object
highly_variable    bool
dtype: object
```

Example 102 (unknown):
```unknown
# Clean up
for m in mdata.mod.keys():
    mdata[m].var = mdata[m].var.loc[:,[]]
```

Example 103 (unknown):
```unknown
mdata.push_var(common=False, prefixed=True)
```

Example 104 (python):
```python
for m in mdata.mod.keys():
    print(mdata[m].var.dtypes)
```

Example 105 (unknown):
```unknown
Series([], dtype: object)
if_mod2    object
dtype: object
Series([], dtype: object)
```

Example 106 (unknown):
```unknown
# Clean up
for m in mdata.mod.keys():
    mdata[m].var = mdata[m].var.loc[:,[]]
```

Example 107 (unknown):
```unknown
mdata.push_var(columns=["highly_variable"], mods=["mod3"])
```

Example 108 (python):
```python
for m in mdata.mod.keys():
    print(mdata[m].var.dtypes)
```

Example 109 (unknown):
```unknown
Series([], dtype: object)
Series([], dtype: object)
highly_variable    bool
dtype: object
```

Example 110 (unknown):
```unknown
# Clean up
for m in mdata.mod.keys():
    mdata[m].var = mdata[m].var.loc[:,[]]
```

Example 111 (unknown):
```unknown
mdata.push_var(prefixed=False, drop=True)
mdata.push_var(columns=["if_mod2"], only_drop=True)
```

Example 112 (unknown):
```unknown
highly_variable
```

Example 113 (unknown):
```unknown
mdata.var.if_mod2
```

Example 114 (python):
```python
print(f"mdata.var columns:\n{mdata.var.dtypes}")
```

Example 115 (unknown):
```unknown
mdata.var columns:
Series([], dtype: object)
```

Example 116 (python):
```python
print(f"mdata['mod2'].var columns:\n{mdata['mod2'].var.dtypes}")
```

Example 117 (unknown):
```unknown
mdata['mod2'].var columns:
highly_variable    bool
dtype: object
```

Example 118 (unknown):
```unknown
.push_obs()
```

Example 119 (python):
```python
def make_mdata():
    N = 100
    D1, D2 = 10, 20
    D = D1 + D2

    mod1 = AnnData(np.arange(0, 100, 0.1).reshape(-1, D1))
    mod1.obs_names = [f"obs{i}" for i in range(mod1.n_obs)]
    mod1.var_names = [f"var{i}" for i in range(D1)]

    mod2 = AnnData(np.arange(3101, 5101, 1).reshape(-1, D2))
    mod2.obs_names = mod1.obs_names.copy()
    mod2.var_names = [f"var{i}" for i in range(D1, D1 + D2)]

    mdata = MuData({"mod1": mod1, "mod2": mod2})

    # common column to be propagated to all modalities
    mdata.obs["true"] = True

    return mdata
```

Example 120 (unknown):
```unknown
mdata = make_mdata()
```

Example 121 (unknown):
```unknown
MuData object with n_obs × n_vars = 100 × 30
  obs:      'true'
  2 modalities
    mod1:   100 x 10
    mod2:   100 x 20
```

Example 122 (unknown):
```unknown
mdata.push_obs()
```

Example 123 (python):
```python
for m in mdata.mod.keys():
    print(mdata[m].obs.dtypes)
```

Example 124 (unknown):
```unknown
true    bool
dtype: object
true    bool
dtype: object
```

Example 125 (unknown):
```unknown
# Clean up
for m in mdata.mod.keys():
    mdata[m].obs = mdata[m].obs.loc[:,[]]
```

Example 126 (unknown):
```unknown
mdata.push_obs(common=False)
```

Example 127 (python):
```python
for m in mdata.mod.keys():
    print(mdata[m].obs.dtypes)
```

Example 128 (unknown):
```unknown
Series([], dtype: object)
Series([], dtype: object)
```

Example 129 (unknown):
```unknown
# Clean up
for m in mdata.mod.keys():
    mdata[m].obs = mdata[m].obs.loc[:,[]]
```

Example 130 (unknown):
```unknown
mdata.push_obs(columns=["true"], mods=["mod2"])
```

Example 131 (python):
```python
for m in mdata.mod.keys():
    print(f"modality {m}:")
    print(mdata[m].obs.dtypes)
    print()
```

Example 132 (unknown):
```unknown
modality mod1:
Series([], dtype: object)

modality mod2:
true    bool
dtype: object
```

Example 133 (unknown):
```unknown
# Clean up
for m in mdata.mod.keys():
    mdata[m].obs = mdata[m].obs.loc[:,[]]
```

Example 134 (unknown):
```unknown
mdata.push_obs(only_drop=True)
```

Example 135 (unknown):
```unknown
mdata.var.true
```

Example 136 (python):
```python
print(f"mdata.obs columns:\n{mdata.obs.dtypes}")
```

Example 137 (unknown):
```unknown
mdata.obs columns:
Series([], dtype: object)
```

Example 138 (python):
```python
print(f"mdata['mod2'].obs columns:\n{mdata['mod2'].obs.dtypes}")
```

Example 139 (unknown):
```unknown
mdata['mod2'].obs columns:
Series([], dtype: object)
```

Example 140 (python):
```python
def make_mdata():
    N1, N2, N3 = 10, 20, 30
    N = N1 + N2 + N3
    D = 100

    mod1 = AnnData(np.arange(0, 100, 0.1).reshape(N1, -1))
    mod1.obs_names = [f"obs{i}" for i in range(N1)]
    mod1.var_names = [f"var{i}" for i in range(D)]

    mod2 = AnnData(np.arange(3101, 5101, 1).reshape(N2, -1))
    mod2.obs_names = [f"obs{i}" for i in range(N1, N1 + N2)]
    mod2.var_names = mod1.var_names.copy()

    mod3 = AnnData(np.arange(5101, 8101, 1).reshape(N3, -1))
    mod3.obs_names = [f"obs{i}" for i in range(N1 + N2, N)]
    mod3.var_names = mod1.var_names.copy()

    # common column already present in all modalities
    mod1.obs["dataset"] = "dataset1"
    mod2.obs["dataset"] = "dataset2"
    mod3.obs["dataset"] = "dataset3"

    # column present in some (2 out of 3) modalities (non-unique)
    mod2.obs["species"] = "human"
    mod3.obs["species"] = "mouse"

    # column present in one modality (unique)
    mod3.obs["reference"] = True

    mdata = MuData({"mod1": mod1, "mod2": mod2, "mod3": mod3}, axis=1)
    return mdata
```

Example 141 (python):
```python
mdata = make_mdata()
# TODO: shouldn't be needed from 0.4
# mdata.update(pull=False)
mdata.obs = mdata.obs.loc[:,[]]
mdata.var = mdata.var.loc[:,[]]
```

Example 142 (unknown):
```unknown
MuData object with n_obs × n_vars = 60 × 100 (shared var)
  3 modalities
    mod1:   10 x 100
      obs:  'dataset'
    mod2:   20 x 100
      obs:  'dataset', 'species'
    mod3:   30 x 100
      obs:  'dataset', 'species', 'reference'
```

Example 143 (unknown):
```unknown
mdata.pull_obs(join_nonunique=True, prefix_unique=False)
mdata.obs.dtypes
```

Example 144 (unknown):
```unknown
dataset       object
species       object
reference    boolean
dtype: object
```

Example 145 (unknown):
```unknown
mdata.pull_var()
mdata.var.dtypes
```

Example 146 (unknown):
```unknown
Series([], dtype: object)
```

Example 147 (unknown):
```unknown
mdata.axis == -1
```

Example 148 (unknown):
```unknown
.pull_obs()
```

Example 149 (unknown):
```unknown
.push_obs()
```

Example 150 (unknown):
```unknown
.push_var()
```

Example 151 (python):
```python
def make_staged_mdata():
    N, D = 10, 100
    Nsub, Dsub = 8, 50

    mod1 = AnnData(np.arange(0, 100, 0.1).reshape(N, D))
    mod1.obs_names = [f"obs{i}" for i in range(N)]
    mod1.var_names = [f"var{i}" for i in range(D)]

    mod2 = AnnData(np.arange(3101, 3501, 1).reshape(Nsub, Dsub))
    mod2.obs_names = [f"obs{i}" for i in range(Nsub)]
    mod2.var_names = [f"var{i}" for i in range(Dsub)]

    # common column already present in all modalities
    mod1.obs["status"] = True
    mod2.obs["status"] = True

    # column present in one modality (unique)
    mod2.obs["filtered"] = True
    mod2.var["filtered"] = True

    mdata = MuData({"raw": mod1, "qced": mod2}, axis=-1)
    return mdata
```

Example 152 (python):
```python
mdata = make_staged_mdata()
# TODO: shouldn't be needed from 0.4
# mdata.update(pull=False)
mdata.obs = mdata.obs.loc[:,[]]
mdata.var = mdata.var.loc[:,[]]
```

Example 153 (unknown):
```unknown
MuData object with n_obs × n_vars = 10 × 100 (shared obs and var)
  2 modalities
    raw:    10 x 100
      obs:  'status'
    qced:   8 x 50
      obs:  'status', 'filtered'
      var:  'filtered'
```

Example 154 (unknown):
```unknown
mdata.pull_obs(prefix_unique=False)
mdata.obs.dtypes
```

Example 155 (unknown):
```unknown
raw:status     boolean
filtered       boolean
qced:status    boolean
dtype: object
```

Example 156 (unknown):
```unknown
mdata.pull_var(prefix_unique=False)
mdata.var.dtypes
```

Example 157 (unknown):
```unknown
filtered    boolean
dtype: object
```

Example 158 (python):
```python
def make_nested_mdata():
    stages = make_staged_mdata()
    stages.obs = stages.obs.loc[:,[]]  # pre-0.3

    mod2 = AnnData(np.arange(10000, 12000, 1).reshape(10, -1))
    mod2.obs_names = [f"obs{i}" for i in range(mod2.n_obs)]
    mod2.var_names = [f"mod2:var{i}" for i in range(mod2.n_vars)]

    mdata = MuData({"mod1": stages, "mod2": mod2}, axis=-1)

    mdata.obs["dataset"] = "ref"

    return mdata
```

Example 159 (unknown):
```unknown
mdata = make_nested_mdata()
mdata
```

Example 160 (unknown):
```unknown
MuData object with n_obs × n_vars = 10 × 300 (shared obs and var)
  obs:      'dataset'
  2 modalities
    mod1:   MuData object with n_obs × n_vars = 10 × 100 (shared obs and var)
      2 modalities
        raw:        10 x 100
          obs:      'status'
        qced:       8 x 50
          obs:      'status', 'filtered'
          var:      'filtered'
    mod2:   10 x 200
```

Example 161 (python):
```python
print(mdata.mod)
```

Example 162 (unknown):
```unknown
MuData
├─ mod1 MuData [shared obs and var] (10 × 100)
│  ├─ raw AnnData (10 x 100)
│  └─ qced AnnData (8 x 50)
└─ mod2 AnnData (10 x 200)
```

Example 163 (unknown):
```unknown
mdata.push_obs()
```

Example 164 (python):
```python
for m, mod in mdata.mod.items():
    print(mod.obs.dtypes)
```

Example 165 (unknown):
```unknown
dataset    object
dtype: object
dataset    object
dtype: object
```

Example 166 (python):
```python
for m, mod in mdata['mod1'].mod.items():
    print(mod.obs.dtypes)
```

Example 167 (unknown):
```unknown
status    bool
dtype: object
status      bool
filtered    bool
dtype: object
```

Example 168 (python):
```python
def push_obs_rec(mdata: MuData):
    mdata.push_obs()
    for m, mod in mdata.mod.items():
        if isinstance(mod, MuData):
            push_obs_rec(mod)
```

Example 169 (unknown):
```unknown
push_obs_rec(mdata)
```

Example 170 (unknown):
```unknown
for m, mod in mdata['mod1'].mod.items():
    assert "dataset" in mod.obs
```

Example 171 (unknown):
```unknown
.pull_var()
```

Example 172 (unknown):
```unknown
.pull_obs()
```

Example 173 (unknown):
```unknown
.push_var()
```

Example 174 (unknown):
```unknown
.push_obs()
```

---
