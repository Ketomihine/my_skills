# Spatialdata-Docs-Local - Core Concepts

**Pages:** 12

---

## Design document for SpatialData — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/design_doc.html

**Contents:**
- Design document for SpatialData
- Contents
- Design document for SpatialData#
- Motivation and Scope#
  - Goals#
  - Non-goals#
- Satellite projects#
- Detailed description#
  - Terminology#
  - Elements#
    - Assumptions#
    - Naming#
    - Images#
    - Regions of interest#
      - Labels (pixel mask)#
      - Shapes#
    - Points#
    - Table (table of annotations for regions)#
  - Summary#
    - Open discussions#
  - Transforms and coordinate systems#
    - NGFF approach#
    - SpatialData approach#
    - In-memory representation#
    - Reasons for having two sets of classes#
  - Examples#
    - Transformations#
  - Roadmap#
    - 2024#
    - 2025#
  - Examples#
    - Related notes/issues/PRs#

This documents defines the specifications and design of SpatialData: an open and interoperable framework for storage and processing of multi-modal spatial omics data. This is meant to be a living document that can be updated as the project evolves.

Recent advances in molecular profiling technologies allow to measure abundance of RNA and proteins in tissue, at high throughput, multiplexing and resolution. The variety of experimental techniques poses unique challenges in data handling and processing, in particular around data types and size. SpatialData aims at implementing a performant in-memory representation in Python and an on-disk representation based on the Zarr and Parquet data formats and following, when applicable, the OME-NGFF specification. By maximing interoperability, performant implementations and efficient (cloud-based) IO operations, SpatialData aims at laying the foundations for new methods and pipelines for the analysis of spatial omics data.

The goals define what SpatialData will be able to do (as opposed to how). Goals can have the following priority levels:

P0: highest priority, required for successful implementation (i.e., must have)

P1: high priority, but not required (i.e., nice to have)

P2: nice to have, but not a priority

1. Load data from modern spatial multiomics experiments

P0. Data can be loaded from the OME-NGFF and saved to OME-NGFF.

[x] multiscale images and labels, 2d and 3d

[x] polygon-shaped regions of interest

[x] circle-shaped regions of interest

P0. Data can be loaded lazily.

[ ] (P1) Shapes https://github.com/scverse/spatialdata/issues/359

[x] Loaded data can be iterated over to generate tiles for multiprocessing and deep learning.

2. Align different datasets via affine transformations

[x] P0. Transformations can be loaded from and written to OME-NGFF.

[x] P0. Identity transformation

[x] P0. Affine transformations.

[x] P0. Support definition of common coordinate systems across datasets (i.e., extrinsic coordinate systems).

[x] P0. Sequence of transformation.

[ ] coordinates and displacements

3. Performant spatial query of multimodal spatial datasets

[x] P0. Support querying a multimodal dataset for all data in a specified region (at the cost of creating spatial index every time).

[x] Arbitrary bounding boxes

[x] Polygons or regions of interest (ball, shape)

4. Aggregate observations by regions of interest

[x] P0. Support aggregation functions with standard summary statistics

[x] P1. User-defined aggregation function

SpatialData is not an analysis library. Instead the aim is to provide an infrastructure to analysis libraries for IO and spatial queries.

SpatialData is not a format converter. We should not support converting to/from too many formats and instead use OME-NGFF as the interchange format. Nevertheless,spatialdata-io offers a place for some common data conversions (external contributions are highly encouraged).

SpatialData is based on standard on-disk storage formats (Zarr and Parquet) and on existing specifications (NGFF, AnnData) and uses existing solutions when possible. The resulting storage objects which brings together these technologies defines the SpatialData on-disk format, which is described in this document and finely characterized in this online resource.

We strongly encourage collaborations and community supports in all of these projects.

[x] P0. Visualization: we are developing a napari plugin for interactive visualization of SpatialData objects @ napari-spatialdata.

[x] P0. Raw data IO: we are implementing readers for raw data of common spatial omics technologies @ spatialdata-io.

[x] P1. Static plotting: a static plotting library for SpatialData @ spatialdata-plot.

[ ] P2. Image analysis: Library to perform image analysis, wrapping common analysis library in python such as skimage. Once ready, we will deprecate such functionalities in squidpy.

[ ] P2. Spatial and graph analysis: squidpy will be refactor to accept SpatialData objects as input.

[ ] P2. Database: Some form of update on released datasets with updated specs as development progresses. A temporary sandbox where we store downloader and converter scripts for representative datasets is available @ spatialdata-sandbox.

SpatialData is both the name of the Python library as well as the name of the framework (including spatialdata-io, napari-spatialdata, spatialdata-plot) and the name of the in-memory Python object SpatialData. To distinguish between the three, we will use the italics formatting for the SpatialData library and the SpatialData framework (the distinction between them will be clear from the context), and we will use the code formatting for the SpatialData object.

The SpatialData library provides a set of specifications and in-memory representations for spatial omics datasets with the goal of unifying spatial omics pipelines and making raw and processed datasets interoperable with browser-based viewers. SpatialData also provides basic operations to query and manipulate such data. The SpatialData specs inherit the OME-NGFF specification for the storage of raster types (images and labels) and for storing several types of metadata. Additional storage requirements not covered by OME-NGFF are described in this document and in this online resource. SpatialData also implements Python objects to load, save, and interact with spatial data.

Elements are the building blocks of SpatialData datasets. Each element represents a particular datatype (e.g., raster image, label image, expression table). SpatialData elements are not special classes, but are instead standard scientific Python classes (e.g., xarray.DataArray, AnnData) with specified metadata. The metadata provides the necessary information for displaying and integrating the different elements (e.g., coordinate systems and coordinate transformations). Elements can either be initialized with valid metadata from disk or from in memory objects (e.g., numpy arrays) via SpatialData parser functions. See the Elements section below for a detailed description of the different types of elements.

The SpatialData object contains a set of Elements to be used for analysis. Elements contained within a SpatialData object can be annotated by one or multiple Table elements. All Elements within a SpatialData object can be queried, selected, and saved via the SpatialData APIs.

We model a spatial dataset as a composition of distinct elements, of any type. The elements correspond to:

Pixel-based Images, 2D or 3D

Shapes (circles, polygons, multipolygons), 2D

Pixel masks (such as segmentation masks), aka Labels, 2D, or 3D

Points (such as transcript locations, point clouds, …), 2D or 3D

Tables of annotations

Each of these elements should be useful by itself, and in combination with other relevant elements. All elements are stored in the Zarr container in hierarchy store that MAY be flat; currently Zarr hierarchies are not supported, see here).

There is no explicit link between elements (e.g. we don’t save information equivalent to “this Labels element refers to this Image element”), and one is encouranged to use coordinate systems to semantically group elements together, based on spatial overlap. Coordinate systems are explained later in this document.

By decomposing the data model into building blocks (i.e. Elements) we support the storage of any arbitrary combinations of elements, which can be added and modified independently at any moment.

SpatialData follows the OME-NGFF specifications whenever possible and therefore much of its assumptions are inherited from it. Extra assumptions will be discussed with the OME-NGFF community and adapted to the community-agreed design. The key assumptions are the following:

Images, Labels, Points and Shapes MUST have one or more coordinate systems and coordinate transformations.

Tables CAN NOT have a coordinate system or coordinate transforms. Tables should not contain spatial coordinate: the user can decided to store them there, but they will not be processed by the library and needs to placed in a element and a coordinate system to be recognized by the framework.

Labels and Shapes are both instances of Regions, Regions are Elements.

Any Element MAY be annotated by Tables; also Shapes and Points MAY contain annotations within themselves as additional dataframe columns (e.g. intensity of point spread function of a each point, or gene id).

Tables CAN NOT be annotated by other Tables.

Names of SpatialData elements must fulfill certain restrictions to ensure robust storage and compatibility:

MUST NOT be the empty string ``.

MUST only contain alphanumeric characters or hyphens -, dots ., underscores _. Alphanumeric includes letters from different alphabets and number-like symbols, but excludes whitespace, slashes and other symbols.

MUST NOT be the full strings . or .., which would have special meanings as file paths.

MUST NOT start with double underscores __.

MUST NOT only differ in character case, to avoid name collisions on case-insensitive systems.

In tables, the above restrictions apply to the column names of obs and var, and to the key names of the obsm, obsp, varm, varp, uns, layers slots (for example adata.obs['has space'] and adata.layers['.'] are not allowed). Additionally, dataframes in tables MUST NOT have a column named _index, which is reserved.

Images of a sample. Should conform to the OME-NGFF concept of an image. Images are n-dimensional arrays where each element of an array is a pixel of an image. These arrays have labelled dimensions which correspond to:

Spatial dimensions (height and width).

Imaging or feature channels.

We require the following axes (in the following order):

Other ordering or axes neames are currently not supported.

[ ] P2 We will support also time-point axes in the future. Furthermore, thanks to NGFF specs v0.5, such axes will not have name constraints (although they do for first iteration due to NGFF specs v0.4).

The image object itself builds on prior art in image analysis, in particular the xarray library.

Images have labeled dimensions, and coordinate transformations. These transformations are used to map between pixel space and physical space, and between different physical spaces.

For computational efficiency the images can use lazy loading, chunked storage, and can have a multiscale (aka pyramidal) format. Chunked storage and lazy loading is implemented via the xarray library and dask library, multiscale representation uses xarray datatree library. The coordinate system and transformations are stored in xarray.DataArray.attrs.

More precisely, we are using the spatial-image library and multiscale-spatial-image libary to have richer objects representations for the above-mentioned libraries.

The coordinate systems and transforms are stored in spatial_image.SpatialImage.attrs or in multiscale_spatial_image.MultiscaleSpatialImage.attrs.

The xarray coordinates are not saved in the NGFF storage. APIs to take into account for the xarray coordinates, such as converting back and forth between NGFF transformations and xarray coordinates, will be implemented (see this issue). In particular, the xarray coordinates will be converted to NGFF transformations before saving the images to disk, and will be reconstructed after reading the data from disk. Supporing the representation of xarray coordinates will allow raster data types to be assigned a coordinate systems; otherwise (as of now) they must be defined in the “pixel space” (this is done implicitly).

Regions of interest define distinct regions of space that can be used to select and aggregate observations. For instance, regions can correspond to

Multi-cellular communities

Subcellular structures

Physical structures from the assay (e.g. Visium “spots”)

Synthetic regions created by analysts (e.g. output of algorithms)

As an example, regions can be used for:

subsetting observations (e.g., get all observations in a given region)

aggregating observations (e.g., count all observations in an region)

Regions can be defined in multiple ways.

Labels are a pixel mask representation of regions. This is an array of integers where each integer value corresponds to a region of space. This is commonly used along side pixel-based imaging techniques, where the label array will share dimensionality with the image array. These may also be hierarchical. Should conform to the OME-NGFF definition.

The Python data structures used for Labels are the same one that we discussed for Images; same holds for the discussion around coordinate systems and xarray coordinates.

We require the following axes (in the following order):

A set of (multi-)polygons or points (circles) associated with a set of observations. Each set of polygons is associated with a coordinate system. Shapes can be used to represent a variety of regions of interests, such as clinical annotations and user-defined regions of interest. Shapes can also be used to represent most of array-based spatial omics technologies such as 10x Genomics Visium, BGI Stereo-seq and DBiT-seq.

The Shapes object is implemented as a geopandas dataframe with its associated geopandas data structure. The coordinate systems and transforms are stored in geopandas.DataFrame.attrs. We are considering using the dask-geopandas library, discussion here.

This representation is still under discussion and it might change. What is described here is the current implementation. See discussion here and here.

Coordinates of points for single molecule data. Each observation is a point, and might have additional information (intensity etc.). Current implementation represent points as a Parquet file and a dask.dataframe.DataFrame in memory. The requirements are the following:

The table MUST contains axis name to represent the axes.

If it’s 2D, the axes should be ["x","y"].

If it’s 3D, the axes should be ["x","y","z"].

It MUST also contains coordinates transformations in dask.dataframe.DataFrame().attrs["transform"].

Additional information is stored in dask.dataframe.DataFrame().attrs["spatialdata_attrs"]

It MAY also contains "feature_key", that is, the column name of the table that refers to the features. This Series MAY be of type pandas.Categorical.

It MAY contains additional information in dask.dataframe.DataFrame().attrs["spatialdata_attrs"], specifically:

"instance_key": the column name of the table where unique instance ids that this point refers to are stored, if available.

Annotations of regions of interest. Each row in this table corresponds to a single region on the coordinate space. This is represented as an AnnData object to allow for complex annotations on the data. This includes:

multivariate feature support, e.g. a matrix of dimensions regions x variables;

annotations on top of the features or of the observations. E.g. calculated statistic, prior knowledge based annotations, cell types etc.

graphs of observations or variables. These can be spatial graphs, nearest neighbor networks based on feature similarity, etc.

One region table can refer to multiple sets of Regions. But each row can map to only one region in its Regions element. For example, one region table can store annotation for multiple slides, though each slide would have its own label element.

If any of region, region_key and instance_key are defined, they all MUST be defined. A table not defining them is still allowed, but it will not be mapped to any spatial element.

In spatialdata-io we use a consistent naming scheme for the region_key and instance_key column, which is suggested (but not required):

we use the name 'region' as the default name for the region_key column;

we use the name 'instance_id' as the default name for the instance_key column.

Regions type: Labels | Shapes

Points vs Circles discussion

In the following we refer to the NGFF proposal for transformations and coordinate systems. You can find the current transformations and coordinate systems specs proposal here, # TODO update reference once proposal accepted; discussion on the proposal is here).

The NGFF specifications introduces the concepts of coordinate systems and axes. Coordinate sytems are sets of axes that have a name, and where each axis is an object that has a name, a type and eventually a unit information. The set of operations required to transform elements between coordinate systems are stored as coordinate transformations. A table MUST not have a coordinate system since it annotates Region Elements (which already have one or more coordinate systems).

There are two types of coordinate systems: intrinsic (called also implicit) and extrinsic (called also explicit). Intrinsic coordinate systems are tied to the data structure of the element and decribe it (for NGFF, an image without an intrinsic coordinate system would have no information on the axes). The intrinsic coordinate system of an image is the set of axes of the array containing the image. Extrinsic coordinate systems are not anchored to a specific element.

The NGFF specification only operates with images and labels, so it specifies rules for the coordinate systems only for these two types of elements. The main points are the following:

each image/labels MUST have one and only one intrinsic coordinate system;

each image/labels MAY have a transformation mapping them to one (at last one MUST be present) or more extrinsic coordinate systems;

a transformation MAY be defined between any two coordinate systems, including intrinsic and extrinsic coordinate systems.

Furthermore, acoording to NGFF, a coordinate system:

MUST specify all the axes.

In SpatialData we extend the concept of coordinate systems also for the other types of spatial elements (Points, Shapes, Polygons). Since elements are allowed to have only (a subset of the) c, x, y, z axes and must follow a specific schema, we can relax some restrictions of the NGFF coordinate systems and provide less verbose APIs. The framework still reads and writes to valid NGFF; converting to the SpatialData coordinate system if generally possible, and when not possible we raise an exception.

we don’t need to specify the intrinsic coordinate systems, these are inferred from the element schema

each element MAY have a transformation mapping them to one or more extrinsic coordinate systems

Each coordinate system

We also have a constraint (that we will relax in the future, see here):

a transformation MAY be defined only between an intrinsic coordinate system and an extrinsic coordinate system

each element MUST be mapped at least to an extrinsic coordinate system. When no mapping is specified, we define a mapping to the “global” coordinate system via an “Identity” transformation.

We define classes that follow the NGFF specifications to represent the coordinate systems (class NgffCoordinateSystem) and coordinate transformations (classes inheriting from NgffBaseTransformations). Anyway, these classes are used only during input and output. For operations we define new classes (inheriting from BaseTransformation).

Classes inheriting from NgffBaseTransformation are: NgffIdentity, NgffMapAxis, NgffTranslation, NgffScale, NgffAffine, NgffRotation, NgffSequence, NgffByDimension. The following are not supported: NgffMapIndex, NgffDisplacements, NgffCoordinates, NgffInverseOf, NgffBijection. In the future these classes could be moved outside SpatialData, for instance in ome-zarr-py.

Classes inheriting from BaseTransformation are: Identity, MapAxis, Translation, Scale, Affine, Sequence.

The conversion between the two transformations is still not 100% supported; it will be finalized when the NGFF specifications are approved; this issue keeps track of this.

The NgffBaseTransformations require full specification of the input and output coordinate system for each transformation. A transformation MUST be compatible with the input coordinate system and output coordinate system (full description in the NGFF specification) and two transformations can be chained together only if the output coordinate system of the first coincides with the input coordinate system of the second.

On the contrary, each BaseTransformation is self-defined and does not require the information on coordinate systems. Almost (see below) any transformation can be applied unambiguously to any element and almost any pair of transformations can be chained together. The result is either uniquely defined, either an exception is raised when there is ambiguity.

Precisely, this is performed by “passing through” (keeping unaltered) those axis that are present in an element but not in a transformation, and by ignoring axes that are present in a transformation but not in an element.

For example one can apply a Scale([2, 3, 4], axes=('x', 'y', 'z')) to a cyx image (the axes c is passed through unaltered, and the scaling on z is ignored since there is no z axis.)

An example of transformation that cannot be applied is an Affine xy -> xyz to xyz data, since z can’t be passed through as it is also the output of the transformation.

To know more about the separation between the two set of classes see this closed issue, this other closed issue and this merged pr.

After the NGFF transformations specification is released, we will work on reaching 100% compliance to it. Until then there may be some small difference between the proposed NGFF transformations storage and the SpatialData on-disk storage. If you need to implement a method not in Python please refer to this online resource for precise on-disk storage information.

See this notebook for extensive examples on the transformations.

This section describes a more detailed timeline of future developments, including also more technical tasks like code refactoring of existing functionalities for improving stability/performance. Compared to the “goal” section above, here we provide an concrete timeline.

[x] Simplify data models

[x] Use xarray.DataArray instead of the subclass SpatialImage and xarray.DataTree instad of the subclass MultiscaleSpatialImage

[x] More performant disk storage

[x] Use geoparquet for shapes and points

[x] Start working on multiple tables

[x] Start working on the transformations refactoring

[x] Finalize multiple tables support

[ ] Move transformation code to ome-zarr-models-py

[ ] Refactor spatialdata to use ome-zarr-models-py as a dependency.

[ ] Expose public APIs for modular read() operations.

[ ] Support Zarr v3 (sharding).

[ ] Remove Dask constraints (latest dask-expr versions are not compatible).

Real world examples will be available as notebooks in this repository, furthermore, some draft implementations are available here.

Issue discussing SpatialData layout

Notes from Basel Hackathon

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
SpatialData
```

Example 3 (unknown):
```unknown
SpatialData
```

Example 4 (unknown):
```unknown
SpatialData
```

Example 5 (unknown):
```unknown
xarray.DataArray
```

Example 6 (unknown):
```unknown
SpatialData
```

Example 7 (unknown):
```unknown
SpatialData
```

Example 8 (unknown):
```unknown
SpatialData
```

Example 9 (unknown):
```unknown
SpatialData
```

Example 10 (unknown):
```unknown
SpatialData
```

Example 11 (python):
```python
adata.obs['has space']
```

Example 12 (python):
```python
adata.layers['.']
```

Example 13 (unknown):
```unknown
xarray.DataArray.attrs
```

Example 14 (unknown):
```unknown
spatial_image.SpatialImage.attrs
```

Example 15 (unknown):
```unknown
multiscale_spatial_image.MultiscaleSpatialImage.attrs
```

Example 16 (unknown):
```unknown
geopandas.DataFrame.attrs
```

Example 17 (unknown):
```unknown
dask.dataframe.DataFrame
```

Example 18 (unknown):
```unknown
["x","y","z"]
```

Example 19 (unknown):
```unknown
dask.dataframe.DataFrame().attrs["transform"]
```

Example 20 (unknown):
```unknown
dask.dataframe.DataFrame().attrs["spatialdata_attrs"]
```

Example 21 (unknown):
```unknown
"feature_key"
```

Example 22 (unknown):
```unknown
pandas.Categorical
```

Example 23 (unknown):
```unknown
dask.dataframe.DataFrame().attrs["spatialdata_attrs"]
```

Example 24 (unknown):
```unknown
"instance_key"
```

Example 25 (unknown):
```unknown
* `region: str | list[str]`: Regions or list of regions this table refers to.
* `region_key: str`: Key in obs which says which Regions container
       this obs exists in (e.g. "library_id").
* `instance_key: str`: Key in obs that says which instance the obs
       represents (e.g. "cell_id").
```

Example 26 (unknown):
```unknown
instance_key
```

Example 27 (unknown):
```unknown
spatialdata-io
```

Example 28 (unknown):
```unknown
instance_key
```

Example 29 (unknown):
```unknown
'instance_id'
```

Example 30 (unknown):
```unknown
instance_key
```

Example 31 (unknown):
```unknown
type: Image
```

Example 32 (unknown):
```unknown
type: Labels | Shapes
```

Example 33 (unknown):
```unknown
type: Labels
```

Example 34 (unknown):
```unknown
type: Shapes
```

Example 35 (unknown):
```unknown
type: Points
```

Example 36 (unknown):
```unknown
type: Table
```

Example 37 (unknown):
```unknown
NgffCoordinateSystem
```

Example 38 (unknown):
```unknown
NgffBaseTransformations
```

Example 39 (unknown):
```unknown
BaseTransformation
```

Example 40 (unknown):
```unknown
NgffBaseTransformation
```

Example 41 (unknown):
```unknown
NgffIdentity
```

Example 42 (unknown):
```unknown
NgffMapAxis
```

Example 43 (unknown):
```unknown
NgffTranslation
```

Example 44 (unknown):
```unknown
NgffRotation
```

Example 45 (unknown):
```unknown
NgffSequence
```

Example 46 (unknown):
```unknown
NgffByDimension
```

Example 47 (unknown):
```unknown
NgffMapIndex
```

Example 48 (unknown):
```unknown
NgffDisplacements
```

Example 49 (unknown):
```unknown
NgffCoordinates
```

Example 50 (unknown):
```unknown
NgffInverseOf
```

Example 51 (unknown):
```unknown
NgffBijection
```

Example 52 (unknown):
```unknown
BaseTransformation
```

Example 53 (unknown):
```unknown
Translation
```

Example 54 (unknown):
```unknown
NgffBaseTransformations
```

Example 55 (unknown):
```unknown
BaseTransformation
```

Example 56 (unknown):
```unknown
Scale([2, 3, 4], axes=('x', 'y', 'z'))
```

Example 57 (unknown):
```unknown
Affine xy -> xyz
```

Example 58 (unknown):
```unknown
xarray.DataArray
```

Example 59 (unknown):
```unknown
SpatialImage
```

Example 60 (unknown):
```unknown
xarray.DataTree
```

Example 61 (unknown):
```unknown
MultiscaleSpatialImage
```

Example 62 (unknown):
```unknown
ome-zarr-models-py
```

Example 63 (unknown):
```unknown
spatialdata
```

Example 64 (unknown):
```unknown
ome-zarr-models-py
```

---

## An open and universal framework for processing spatial omics data. — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_index.html

**Contents:**
- An open and universal framework for processing spatial omics data.
- An open and universal framework for processing spatial omics data.#

SpatialData is a data framework that comprises a FAIR storage format and a collection of python libraries for performant access, alignment, and processing of uni- and multi-modal spatial omics datasets. This page provides documentation on how to install, use, and extend the core spatialdata library. See the links below to learn more about other packages in the SpatialData ecosystem.

spatialdata-io: load data from common spatial omics technologies into spatialdata (repository, documentation).

spatialdata-plot: Static plotting library for spatialdata (repository, documentation).

napari-spatialdata-repo: napari plugin for interactive exploration and annotation of spatialdata (repository, documentation).

Please see our publication [Marconato et al., 2024] for citation and to learn more.

spatialdata is part of the scverse® project (website, governance) and is fiscally sponsored by NumFOCUS. If you like scverse® and want to support our mission, please consider making a tax-deductible donation to help the project pay for developer time, professional services, travel, workshops, and a variety of other needs.

This library is currently under active development. We may make changes to the API between versions as the community provides feedback. To ensure reproducibility, please make note of the version you are developing against.

Learn how to install spatialdata.

Learn how to use spatialdata with hands-on examples.

Find a detailed documentation of spatialdata.

Example datasets from 8 different technologies.

Learn about the design approach behind spatialdata.

Learn how to contribute to spatialdata.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
spatialdata
```

Example 3 (unknown):
```unknown
spatialdata-io
```

Example 4 (unknown):
```unknown
spatialdata
```

Example 5 (unknown):
```unknown
spatialdata-plot
```

Example 6 (unknown):
```unknown
spatialdata
```

Example 7 (unknown):
```unknown
napari-spatialdata-repo
```

Example 8 (unknown):
```unknown
spatialdata
```

Example 9 (unknown):
```unknown
spatialdata
```

Example 10 (unknown):
```unknown
spatialdata
```

Example 11 (unknown):
```unknown
spatialdata
```

Example 12 (unknown):
```unknown
spatialdata
```

Example 13 (unknown):
```unknown
spatialdata
```

---

## spatialdata_io.stereoseq — spatialdata-io

**URL:** http://127.0.0.1:9179/projects_io_en_latest_generated_spatialdata_io.stereoseq.html

**Contents:**
- spatialdata_io.stereoseq
- Contents
- spatialdata_io.stereoseq#

Read Stereo-seq formatted dataset.

path (str | Path) – Path to the directory containing the data.

dataset_id (str | None (default: None)) – Dataset identifier. If not given will be determined automatically.

read_square_bin (bool (default: True)) – If True, will read the square bin '.gef' file and build corresponding points element.

optional_tif (bool (default: False)) – If True, will read '_tissue_cut.tif' files.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to dask_image.imread.imread().

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to spatialdata.models.Image2DModel.

: spatialdata.SpatialData

: spatialdata.SpatialData

The cell segmentation, which encodes the background as 0 and the cells as 1, is parsed as an image (i.e. (c, y, x)) object and not as labels object (i.e. (y, x)). If you want to visualize this binary image with napari you will have to adjust the color limit to be able to see the cells.

spatialdata_io.steinbock

spatialdata_io.visium

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
stereoseq()
```

Example 2 (unknown):
```unknown
'_tissue_cut.tif'
```

Example 3 (unknown):
```unknown
mappingproxy({})
```

Example 4 (unknown):
```unknown
dask_image.imread.imread()
```

Example 5 (unknown):
```unknown
mappingproxy({})
```

Example 6 (unknown):
```unknown
spatialdata.models.Image2DModel
```

Example 7 (unknown):
```unknown
SpatialData
```

Example 8 (unknown):
```unknown
spatialdata.SpatialData
```

Example 9 (unknown):
```unknown
stereoseq()
```

---

## spatialdata-io: convenient readers for loading common formats into SpatialData — spatialdata-io

**URL:** http://127.0.0.1:9179/projects_io_en_stable_index.html

**Contents:**
- spatialdata-io: convenient readers for loading common formats into SpatialData
- Contents
- spatialdata-io: convenient readers for loading common formats into SpatialData#
- Known limitations#
  - How to Contribute#
- Getting started#
- Installation#
- Contact#
- Readers from third-party libraries#
- Disclaimer#
- Solutions to common problems#
  - Problem: I cannot visualize the data, everything is slow#
- Citation#

This package contains reader functions to load common spatial omics formats into SpatialData. Currently, we provide support for:

10x Genomics Visium HD®

Akoya PhenoCycler® (formerly CODEX®)

MCMICRO (output data)

Spatial Genomics GenePS® (seqFISH)

Steinbock (output data)

Vizgen MERSCOPE® (MERFISH)

MACSima® (MACS® iQ View output)

Note: all mentioned technologies are registered trademarks of their respective companies.

Contributions for addressing the below limitations are very welcomed.

Only Stereo-seq 7.x is supported, 8.x is not currently supported. https://github.com/scverse/spatialdata-io/issues/161

Open a GitHub Issue: Start by opening a new issue or commenting on an existing one in the repository. Clearly describe the problem and your proposed changes to avoid overlapping efforts with others.

Submit a Pull Request (PR): Once the issue is discussed, submit a PR to the spatialdata-io repository. Ensure your PR includes information about a suitable dataset for testing the reader, ideally no larger than 10 GB. Include clear instructions for accessing the data, preferably with a curl or wget command for easy downloading.

Optional Enhancements: To facilitate reproducibility and ease of data access, consider adding a folder in the spatialdata-sandbox repository. Include a download.py and to_zarr.py script (refer to examples in the repository) to enable others to reproduce your reader by simply running these scripts sequentially.

Please refer to the documentation. In particular, the

You need to have Python 3.8 or newer installed on your system. If you don’t have Python installed, we recommend installing Miniconda.

There are several alternative options to install spatialdata-io:

Install the latest release of spatialdata-io from PyPI:

Install the latest development version:

For questions and help requests, you can reach out in the scverse discourse. If you found a bug, please use the issue tracker.

Technologies that can be read into SpatialData objects using third-party libraries:

METASPACE (MALDI, …): metaspace-converter

Hyperion® (Imaging Mass Cytometry): SOPA

This library is community maintained and is not officially endorsed by the aforementioned spatial technology companies. As such, we cannot offer any warranty of the correctness of the representation. Furthermore, we cannot ensure the correctness of the readers for every data version as the technologies evolve and update their formats. If you find a bug or notice a misrepresentation of the data please report it via our Bug Tracking System so that it can be addressed either by the maintainers of this library or by the community.

Solution: after parsing the data with spatialdata-io readers, you need to write it to Zarr and read it again. Otherwise the performance advantage given by the SpatialData Zarr format will not available.

Marconato, L., Palla, G., Yamauchi, K.A. et al. SpatialData: an open and universal data framework for spatial omics. Nat Methods (2024). https://doi.org/10.1038/s41592-024-02212-x

spatialdata-io is part of the scverse® project (website, governance) and is fiscally sponsored by NumFOCUS. If you like scverse® and want to support our mission, please consider making a tax-deductible donation to help the project pay for developer time, professional services, travel, workshops, and a variety of other needs.

© Copyright 2025, scverse..

**Examples:**

Example 1 (unknown):
```unknown
spatialdata-io
```

Example 2 (unknown):
```unknown
download.py
```

Example 3 (unknown):
```unknown
spatialdata-io
```

Example 4 (unknown):
```unknown
pip install spatialdata-io
```

Example 5 (unknown):
```unknown
pip install git+https://github.com/scverse/spatialdata-io.git@main
```

Example 6 (unknown):
```unknown
SpatialData
```

Example 7 (unknown):
```unknown
spatialdata-io
```

Example 8 (python):
```python
from spatialdata_io import xenium
from spatialdata import read_zarr

sdata = xenium("raw_data")
sdata.write("data.zarr")
sdata = read_zarr("sdata.zarr")
```

---

## Glossary — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_glossary.html

**Contents:**
- Glossary
- Contents
- Glossary#
- IO#
- NGFF#
- OME#
- OME-NGFF#
- OME-Zarr#
- Raster / Rasterization#
- ROI#
- Spatial query#
- SpatialData Zarr format#
- SpatialElements#
- Tables#
- Vector / Vectorization#
- Zarr storage#

IO means input/output. For instance, spatialdata-io is about reading and/or writing data.

NGFF (Next-Generation File Format) is a specification for storing multi-dimensional, large-scale imaging and spatial data efficiently. Developed by the OME (Open Microscopy Environment), it supports formats like multi-resolution images, enabling flexible data access, high performance, and compatibility with cloud-based storage. NGFF is designed to handle modern microscopy, biomedical imaging, and other high-dimensional datasets in a scalable, standardized way, often using formats like Zarr for storage.

OME stands for Open Microscopy Environment and is a consortium of universities, research labs, industry and developers producing open-source software and format standards for microscopy data. It developed, among others, the OME-NGFF specification.

An implementation of the OME-NGFF specification using the Zarr format. The SpatialData Zarr format (see below) is an extnesion of the OME-Zarr format.

Raster data represents images using a grid of pixels, where each pixel contains a specific value representing information such as color, intensity, or another attribute.

Rasterization is the process of converting data from a vector format (see definition below) into a raster format of pixels (i.e., an image).

An ROI (Region of Interest) is a specific subset of a dataset that highlights an area of particular relevance, such as a niche, cell, or tissue location. For example, an ROI may be defined as a polygon outlining a lymphoid structure.

A spatial query subsets the data based on the location of the spatial elements. For example, subsetting data with a bounding box query selects elements, and the corresponding tabular annotations, within a defined rectangular region, while a polygon query selects data within a specified shape.

An extension of the OME-Zarr format used to represent SpatialData objects on disk. Our aim is to converge the SpatialData Zarr format with the OME-Zarr format, by adapting to future versions of the NGFF specification and by contributing to the development of new features in NGFF. The OME-Zarr format was developed for bioimaging data and therefore and extension of the OME-Zarr format is necessary to accommodate spatial omics data.

SpatialElements are the building blocks of SpatialData datasets, and are split into multiple categories: images, labels, shapes and points. SpatialData SpatialElements are not special classes, but are instead standard scientific Python classes (e.g., xarray.DataArray, geopandas.GeoDataFrame) with specified metadata. The metadata provides the necessary information for displaying and integrating the different elements (e.g., coordinate systems and coordinate transformations). SpatialElements can be annotated by tables, which are represented as anndata.AnnData objects. Tables are a building block of SpatialData, but are not considered SpatialElements since they do not contain spatial information.

A building block of SpatialData, represented as anndata.AnnData objeets. Tables are used to store tabular data, such as gene expression values, cell metadata, or other annotations. Tables can be associated with SpatialElements to provide additional information about the spatial data, such as cell type annotations or gene expression levels.

Vector data represents spatial information using geometric shapes such as points, circles, or polygons, each defined by mathematical coordinates.

Vectorization is the process of converting raster data (i.e. pixel-based images) into vector format. For instance, a “raster” cell boundary can be “vectorized” into a polygon represented by the coordinates of the vertices of the polygon.

Zarr is a format for storing multi-dimensional arrays, designed for efficient, scalable access to large datasets. It supports chunking (splitting data into smaller, manageable pieces) and compression, enabling fast reading and writing of data, even for very large arrays. Zarr is particularly useful for distributed and parallel computing, allowing access to subsets of data without loading the entire dataset into memory. A SpatialData object can be stored as a Zarr store (.zarr directory).

Spatial omics datasets

Design document for SpatialData

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
spatialdata-io
```

Example 3 (unknown):
```unknown
xarray.DataArray
```

Example 4 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 5 (unknown):
```unknown
anndata.AnnData
```

Example 6 (unknown):
```unknown
anndata.AnnData
```

Example 7 (unknown):
```unknown
SpatialData
```

Example 8 (unknown):
```unknown
SpatialData
```

---

## Changelog — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/changelog.html

**Contents:**
- Changelog
- Changelog#

Please refer directly to the Releases section on GitHub, where you can find curated release notes for each release. For developers, please consult the contributing guide, which explains how to keep release notes are up-to-date at each release.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

---

## Changelog — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_changelog.html

**Contents:**
- Changelog
- Changelog#

Please refer directly to the Releases section on GitHub, where you can find curated release notes for each release. For developers, please consult the contributing guide, which explains how to keep release notes are up-to-date at each release.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

---

## Installation — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_installation.html

**Contents:**
- Installation
- Contents
- Installation#
- PyPI#
- Visualization and readers#
- Additional dependencies#
- Development version#
  - A note on editable install#
- Conda#
- Docker#
- Docker#

spatialdata requires Python version >= 3.9 to run and the installation time requires a few minutes on a standard desktop computer.

Install spatialdata by running:

The SpatialData ecosystem is designed to work with the following packages:

spatialdata-io: spatialdata readers and converters for common spatial omics technologies.

spatialdata-plot: Static plotting library for spatialdata.

napari-spatialdata: napari plugin for spatialdata.

They can be installed with:

To use the PyTorch dataloader in spatialdata, torch needs to be installed. This can be done with:

To install spatialdata from GitHub, run:

Alternative you can clone the repository (or a fork of it if you are contributing) and do an editable install with:

This is the reccommended way to install the package in case in which you want to contribute to the code. In this case, to subsequently update the package you can use git pull.

If you perform an editable install of spatialdata and then install spatialdata-plot, spatialdata-io or napari-spatialdata, they may automatically override the installation of spatialdata with the version from PyPI.

To check if this happened you can run

if you get a path that contains site-packages, then your editable installation has been overridden and you need to reinstall the package by rerunning pip install -e . in the cloned spatialdata repo.

You can install the spatialdata, spatialdata-io, spatialdata-plot and napari-spatialdata packages from the conda-forge channel using

Update: currently (Feb 2025), due to particular versions being unavailable on conda-forge for some (dependencies of our) dependencies, the latest versions of the packages of the SpatialData ecosystem are not available on conda-forge. We are waiting for the availability to be unlocked. The latest versions are always available via PyPI.

A Dockerfile is available in the repository; the image that can be built from it contains spatialdata (with torch), spatialdata-io and spatialdata-plot (not napari-spatialdata)’; the libaries are installed from PyPI.

To build the image, run:

We also publish images automatically via GitHub Actions; you can see the list of available images here.

Once you have the image name, you can pull and run it with:

An open and universal framework for processing spatial omics data.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
spatialdata
```

Example 3 (unknown):
```unknown
spatialdata
```

Example 4 (unknown):
```unknown
pip install spatialdata
```

Example 5 (unknown):
```unknown
spatialdata
```

Example 6 (unknown):
```unknown
spatialdata
```

Example 7 (unknown):
```unknown
spatialdata
```

Example 8 (unknown):
```unknown
pip install "spatialdata[extra]"
```

Example 9 (unknown):
```unknown
spatialdata
```

Example 10 (unknown):
```unknown
pip install "spatialdata[torch]"
```

Example 11 (unknown):
```unknown
spatialdata
```

Example 12 (unknown):
```unknown
pip install git+https://github.com/scverse/spatialdata
```

Example 13 (unknown):
```unknown
pip install -e .
```

Example 14 (unknown):
```unknown
spatialdata
```

Example 15 (unknown):
```unknown
spatialdata-plot
```

Example 16 (unknown):
```unknown
spatialdata-io
```

Example 17 (unknown):
```unknown
napari-spatialdata
```

Example 18 (unknown):
```unknown
spatialdata
```

Example 19 (python):
```python
python -c "import spatialdata; print(spatialdata.__path__)"
```

Example 20 (unknown):
```unknown
site-packages
```

Example 21 (unknown):
```unknown
pip install -e .
```

Example 22 (unknown):
```unknown
spatialdata
```

Example 23 (unknown):
```unknown
spatialdata
```

Example 24 (unknown):
```unknown
spatialdata-io
```

Example 25 (unknown):
```unknown
spatialdata-plot
```

Example 26 (unknown):
```unknown
napari-spatialdata
```

Example 27 (unknown):
```unknown
conda-forge
```

Example 28 (unknown):
```unknown
mamba install -c conda-forge spatialdata spatialdata-io spatialdata-plot napari-spatialdata
```

Example 29 (unknown):
```unknown
conda-forge
```

Example 30 (unknown):
```unknown
SpatialData
```

Example 31 (unknown):
```unknown
conda-forge
```

Example 32 (unknown):
```unknown
spatialdata
```

Example 33 (unknown):
```unknown
spatialdata-io
```

Example 34 (unknown):
```unknown
spatialdata-plot
```

Example 35 (unknown):
```unknown
napari-spatialdata
```

Example 36 (unknown):
```unknown
# this is for Apple Silicon machines, if you are not using such machine you can omit the --build-arg
docker build --build-arg TARGETPLATFORM=linux/arm64 --tag spatialdata .
docker run -it spatialdata
```

Example 37 (unknown):
```unknown
docker pull ghcr.io/scverse/spatialdata:spatialdata0.3.0_spatialdata-io0.1.7_spatialdata-plot0.2.9
docker run -it ghcr.io/scverse/spatialdata:spatialdata0.3.0_spatialdata-io0.1.7_spatialdata-plot0.2.9
```

---

## Glossary — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/glossary.html

**Contents:**
- Glossary
- Contents
- Glossary#
- IO#
- NGFF#
- OME#
- OME-NGFF#
- OME-Zarr#
- Raster / Rasterization#
- ROI#
- Spatial query#
- SpatialData Zarr format#
- SpatialElements#
- Tables#
- Vector / Vectorization#
- Zarr storage#

IO means input/output. For instance, spatialdata-io is about reading and/or writing data.

NGFF (Next-Generation File Format) is a specification for storing multi-dimensional, large-scale imaging and spatial data efficiently. Developed by the OME (Open Microscopy Environment), it supports formats like multi-resolution images, enabling flexible data access, high performance, and compatibility with cloud-based storage. NGFF is designed to handle modern microscopy, biomedical imaging, and other high-dimensional datasets in a scalable, standardized way, often using formats like Zarr for storage.

OME stands for Open Microscopy Environment and is a consortium of universities, research labs, industry and developers producing open-source software and format standards for microscopy data. It developed, among others, the OME-NGFF specification.

An implementation of the OME-NGFF specification using the Zarr format. The SpatialData Zarr format (see below) is an extnesion of the OME-Zarr format.

Raster data represents images using a grid of pixels, where each pixel contains a specific value representing information such as color, intensity, or another attribute.

Rasterization is the process of converting data from a vector format (see definition below) into a raster format of pixels (i.e., an image).

An ROI (Region of Interest) is a specific subset of a dataset that highlights an area of particular relevance, such as a niche, cell, or tissue location. For example, an ROI may be defined as a polygon outlining a lymphoid structure.

A spatial query subsets the data based on the location of the spatial elements. For example, subsetting data with a bounding box query selects elements, and the corresponding tabular annotations, within a defined rectangular region, while a polygon query selects data within a specified shape.

An extension of the OME-Zarr format used to represent SpatialData objects on disk. Our aim is to converge the SpatialData Zarr format with the OME-Zarr format, by adapting to future versions of the NGFF specification and by contributing to the development of new features in NGFF. The OME-Zarr format was developed for bioimaging data and therefore and extension of the OME-Zarr format is necessary to accommodate spatial omics data.

SpatialElements are the building blocks of SpatialData datasets, and are split into multiple categories: images, labels, shapes and points. SpatialData SpatialElements are not special classes, but are instead standard scientific Python classes (e.g., xarray.DataArray, geopandas.GeoDataFrame) with specified metadata. The metadata provides the necessary information for displaying and integrating the different elements (e.g., coordinate systems and coordinate transformations). SpatialElements can be annotated by tables, which are represented as anndata.AnnData objects. Tables are a building block of SpatialData, but are not considered SpatialElements since they do not contain spatial information.

A building block of SpatialData, represented as anndata.AnnData objeets. Tables are used to store tabular data, such as gene expression values, cell metadata, or other annotations. Tables can be associated with SpatialElements to provide additional information about the spatial data, such as cell type annotations or gene expression levels.

Vector data represents spatial information using geometric shapes such as points, circles, or polygons, each defined by mathematical coordinates.

Vectorization is the process of converting raster data (i.e. pixel-based images) into vector format. For instance, a “raster” cell boundary can be “vectorized” into a polygon represented by the coordinates of the vertices of the polygon.

Zarr is a format for storing multi-dimensional arrays, designed for efficient, scalable access to large datasets. It supports chunking (splitting data into smaller, manageable pieces) and compression, enabling fast reading and writing of data, even for very large arrays. Zarr is particularly useful for distributed and parallel computing, allowing access to subsets of data without loading the entire dataset into memory. A SpatialData object can be stored as a Zarr store (.zarr directory).

Spatial omics datasets

Design document for SpatialData

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
spatialdata-io
```

Example 3 (unknown):
```unknown
xarray.DataArray
```

Example 4 (unknown):
```unknown
geopandas.GeoDataFrame
```

Example 5 (unknown):
```unknown
anndata.AnnData
```

Example 6 (unknown):
```unknown
anndata.AnnData
```

Example 7 (unknown):
```unknown
SpatialData
```

Example 8 (unknown):
```unknown
SpatialData
```

---

## An open and universal framework for processing spatial omics data. — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/index.html

**Contents:**
- An open and universal framework for processing spatial omics data.
- An open and universal framework for processing spatial omics data.#

SpatialData is a data framework that comprises a FAIR storage format and a collection of python libraries for performant access, alignment, and processing of uni- and multi-modal spatial omics datasets. This page provides documentation on how to install, use, and extend the core spatialdata library. See the links below to learn more about other packages in the SpatialData ecosystem.

spatialdata-io: load data from common spatial omics technologies into spatialdata (repository, documentation).

spatialdata-plot: Static plotting library for spatialdata (repository, documentation).

napari-spatialdata-repo: napari plugin for interactive exploration and annotation of spatialdata (repository, documentation).

Please see our publication [Marconato et al., 2024] for citation and to learn more.

spatialdata is part of the scverse® project (website, governance) and is fiscally sponsored by NumFOCUS. If you like scverse® and want to support our mission, please consider making a tax-deductible donation to help the project pay for developer time, professional services, travel, workshops, and a variety of other needs.

This library is currently under active development. We may make changes to the API between versions as the community provides feedback. To ensure reproducibility, please make note of the version you are developing against.

Learn how to install spatialdata.

Learn how to use spatialdata with hands-on examples.

Find a detailed documentation of spatialdata.

Example datasets from 8 different technologies.

Learn about the design approach behind spatialdata.

Learn how to contribute to spatialdata.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
spatialdata
```

Example 3 (unknown):
```unknown
spatialdata-io
```

Example 4 (unknown):
```unknown
spatialdata
```

Example 5 (unknown):
```unknown
spatialdata-plot
```

Example 6 (unknown):
```unknown
spatialdata
```

Example 7 (unknown):
```unknown
napari-spatialdata-repo
```

Example 8 (unknown):
```unknown
spatialdata
```

Example 9 (unknown):
```unknown
spatialdata
```

Example 10 (unknown):
```unknown
spatialdata
```

Example 11 (unknown):
```unknown
spatialdata
```

Example 12 (unknown):
```unknown
spatialdata
```

Example 13 (unknown):
```unknown
spatialdata
```

---

## Installation — spatialdata

**URL:** http://127.0.0.1:9179/en/stable/installation.html

**Contents:**
- Installation
- Contents
- Installation#
- PyPI#
- Visualization and readers#
- Additional dependencies#
- Development version#
  - A note on editable install#
- Conda#
- Docker#
- Docker#

spatialdata requires Python version >= 3.9 to run and the installation time requires a few minutes on a standard desktop computer.

Install spatialdata by running:

The SpatialData ecosystem is designed to work with the following packages:

spatialdata-io: spatialdata readers and converters for common spatial omics technologies.

spatialdata-plot: Static plotting library for spatialdata.

napari-spatialdata: napari plugin for spatialdata.

They can be installed with:

To use the PyTorch dataloader in spatialdata, torch needs to be installed. This can be done with:

To install spatialdata from GitHub, run:

Alternative you can clone the repository (or a fork of it if you are contributing) and do an editable install with:

This is the reccommended way to install the package in case in which you want to contribute to the code. In this case, to subsequently update the package you can use git pull.

If you perform an editable install of spatialdata and then install spatialdata-plot, spatialdata-io or napari-spatialdata, they may automatically override the installation of spatialdata with the version from PyPI.

To check if this happened you can run

if you get a path that contains site-packages, then your editable installation has been overridden and you need to reinstall the package by rerunning pip install -e . in the cloned spatialdata repo.

You can install the spatialdata, spatialdata-io, spatialdata-plot and napari-spatialdata packages from the conda-forge channel using

Update: currently (Feb 2025), due to particular versions being unavailable on conda-forge for some (dependencies of our) dependencies, the latest versions of the packages of the SpatialData ecosystem are not available on conda-forge. We are waiting for the availability to be unlocked. The latest versions are always available via PyPI.

A Dockerfile is available in the repository; the image that can be built from it contains spatialdata (with torch), spatialdata-io and spatialdata-plot (not napari-spatialdata)’; the libaries are installed from PyPI.

To build the image, run:

We also publish images automatically via GitHub Actions; you can see the list of available images here.

Once you have the image name, you can pull and run it with:

An open and universal framework for processing spatial omics data.

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
spatialdata
```

Example 3 (unknown):
```unknown
spatialdata
```

Example 4 (unknown):
```unknown
pip install spatialdata
```

Example 5 (unknown):
```unknown
spatialdata
```

Example 6 (unknown):
```unknown
spatialdata
```

Example 7 (unknown):
```unknown
spatialdata
```

Example 8 (unknown):
```unknown
pip install "spatialdata[extra]"
```

Example 9 (unknown):
```unknown
spatialdata
```

Example 10 (unknown):
```unknown
pip install "spatialdata[torch]"
```

Example 11 (unknown):
```unknown
spatialdata
```

Example 12 (unknown):
```unknown
pip install git+https://github.com/scverse/spatialdata
```

Example 13 (unknown):
```unknown
pip install -e .
```

Example 14 (unknown):
```unknown
spatialdata
```

Example 15 (unknown):
```unknown
spatialdata-plot
```

Example 16 (unknown):
```unknown
spatialdata-io
```

Example 17 (unknown):
```unknown
napari-spatialdata
```

Example 18 (unknown):
```unknown
spatialdata
```

Example 19 (python):
```python
python -c "import spatialdata; print(spatialdata.__path__)"
```

Example 20 (unknown):
```unknown
site-packages
```

Example 21 (unknown):
```unknown
pip install -e .
```

Example 22 (unknown):
```unknown
spatialdata
```

Example 23 (unknown):
```unknown
spatialdata
```

Example 24 (unknown):
```unknown
spatialdata-io
```

Example 25 (unknown):
```unknown
spatialdata-plot
```

Example 26 (unknown):
```unknown
napari-spatialdata
```

Example 27 (unknown):
```unknown
conda-forge
```

Example 28 (unknown):
```unknown
mamba install -c conda-forge spatialdata spatialdata-io spatialdata-plot napari-spatialdata
```

Example 29 (unknown):
```unknown
conda-forge
```

Example 30 (unknown):
```unknown
SpatialData
```

Example 31 (unknown):
```unknown
conda-forge
```

Example 32 (unknown):
```unknown
spatialdata
```

Example 33 (unknown):
```unknown
spatialdata-io
```

Example 34 (unknown):
```unknown
spatialdata-plot
```

Example 35 (unknown):
```unknown
napari-spatialdata
```

Example 36 (unknown):
```unknown
# this is for Apple Silicon machines, if you are not using such machine you can omit the --build-arg
docker build --build-arg TARGETPLATFORM=linux/arm64 --tag spatialdata .
docker run -it spatialdata
```

Example 37 (unknown):
```unknown
docker pull ghcr.io/scverse/spatialdata:spatialdata0.3.0_spatialdata-io0.1.7_spatialdata-plot0.2.9
docker run -it ghcr.io/scverse/spatialdata:spatialdata0.3.0_spatialdata-io0.1.7_spatialdata-plot0.2.9
```

---

## Design document for SpatialData — spatialdata

**URL:** http://127.0.0.1:9179/en_latest_design_doc.html

**Contents:**
- Design document for SpatialData
- Contents
- Design document for SpatialData#
- Motivation and Scope#
  - Goals#
  - Non-goals#
- Satellite projects#
- Detailed description#
  - Terminology#
  - Elements#
    - Assumptions#
    - Naming#
    - Images#
    - Regions of interest#
      - Labels (pixel mask)#
      - Shapes#
    - Points#
    - Table (table of annotations for regions)#
  - Summary#
    - Open discussions#
  - Transforms and coordinate systems#
    - NGFF approach#
    - SpatialData approach#
    - In-memory representation#
    - Reasons for having two sets of classes#
  - Examples#
    - Transformations#
  - Roadmap#
    - 2024#
    - 2025#
  - Examples#
    - Related notes/issues/PRs#

This documents defines the specifications and design of SpatialData: an open and interoperable framework for storage and processing of multi-modal spatial omics data. This is meant to be a living document that can be updated as the project evolves.

Recent advances in molecular profiling technologies allow to measure abundance of RNA and proteins in tissue, at high throughput, multiplexing and resolution. The variety of experimental techniques poses unique challenges in data handling and processing, in particular around data types and size. SpatialData aims at implementing a performant in-memory representation in Python and an on-disk representation based on the Zarr and Parquet data formats and following, when applicable, the OME-NGFF specification. By maximing interoperability, performant implementations and efficient (cloud-based) IO operations, SpatialData aims at laying the foundations for new methods and pipelines for the analysis of spatial omics data.

The goals define what SpatialData will be able to do (as opposed to how). Goals can have the following priority levels:

P0: highest priority, required for successful implementation (i.e., must have)

P1: high priority, but not required (i.e., nice to have)

P2: nice to have, but not a priority

1. Load data from modern spatial multiomics experiments

P0. Data can be loaded from the OME-NGFF and saved to OME-NGFF.

[x] multiscale images and labels, 2d and 3d

[x] polygon-shaped regions of interest

[x] circle-shaped regions of interest

P0. Data can be loaded lazily.

[ ] (P1) Shapes https://github.com/scverse/spatialdata/issues/359

[x] Loaded data can be iterated over to generate tiles for multiprocessing and deep learning.

2. Align different datasets via affine transformations

[x] P0. Transformations can be loaded from and written to OME-NGFF.

[x] P0. Identity transformation

[x] P0. Affine transformations.

[x] P0. Support definition of common coordinate systems across datasets (i.e., extrinsic coordinate systems).

[x] P0. Sequence of transformation.

[ ] coordinates and displacements

3. Performant spatial query of multimodal spatial datasets

[x] P0. Support querying a multimodal dataset for all data in a specified region (at the cost of creating spatial index every time).

[x] Arbitrary bounding boxes

[x] Polygons or regions of interest (ball, shape)

4. Aggregate observations by regions of interest

[x] P0. Support aggregation functions with standard summary statistics

[x] P1. User-defined aggregation function

SpatialData is not an analysis library. Instead the aim is to provide an infrastructure to analysis libraries for IO and spatial queries.

SpatialData is not a format converter. We should not support converting to/from too many formats and instead use OME-NGFF as the interchange format. Nevertheless,spatialdata-io offers a place for some common data conversions (external contributions are highly encouraged).

SpatialData is based on standard on-disk storage formats (Zarr and Parquet) and on existing specifications (NGFF, AnnData) and uses existing solutions when possible. The resulting storage objects which brings together these technologies defines the SpatialData on-disk format, which is described in this document and finely characterized in this online resource.

We strongly encourage collaborations and community supports in all of these projects.

[x] P0. Visualization: we are developing a napari plugin for interactive visualization of SpatialData objects @ napari-spatialdata.

[x] P0. Raw data IO: we are implementing readers for raw data of common spatial omics technologies @ spatialdata-io.

[x] P1. Static plotting: a static plotting library for SpatialData @ spatialdata-plot.

[ ] P2. Image analysis: Library to perform image analysis, wrapping common analysis library in python such as skimage. Once ready, we will deprecate such functionalities in squidpy.

[ ] P2. Spatial and graph analysis: squidpy will be refactor to accept SpatialData objects as input.

[ ] P2. Database: Some form of update on released datasets with updated specs as development progresses. A temporary sandbox where we store downloader and converter scripts for representative datasets is available @ spatialdata-sandbox.

SpatialData is both the name of the Python library as well as the name of the framework (including spatialdata-io, napari-spatialdata, spatialdata-plot) and the name of the in-memory Python object SpatialData. To distinguish between the three, we will use the italics formatting for the SpatialData library and the SpatialData framework (the distinction between them will be clear from the context), and we will use the code formatting for the SpatialData object.

The SpatialData library provides a set of specifications and in-memory representations for spatial omics datasets with the goal of unifying spatial omics pipelines and making raw and processed datasets interoperable with browser-based viewers. SpatialData also provides basic operations to query and manipulate such data. The SpatialData specs inherit the OME-NGFF specification for the storage of raster types (images and labels) and for storing several types of metadata. Additional storage requirements not covered by OME-NGFF are described in this document and in this online resource. SpatialData also implements Python objects to load, save, and interact with spatial data.

Elements are the building blocks of SpatialData datasets. Each element represents a particular datatype (e.g., raster image, label image, expression table). SpatialData elements are not special classes, but are instead standard scientific Python classes (e.g., xarray.DataArray, AnnData) with specified metadata. The metadata provides the necessary information for displaying and integrating the different elements (e.g., coordinate systems and coordinate transformations). Elements can either be initialized with valid metadata from disk or from in memory objects (e.g., numpy arrays) via SpatialData parser functions. See the Elements section below for a detailed description of the different types of elements.

The SpatialData object contains a set of Elements to be used for analysis. Elements contained within a SpatialData object can be annotated by one or multiple Table elements. All Elements within a SpatialData object can be queried, selected, and saved via the SpatialData APIs.

We model a spatial dataset as a composition of distinct elements, of any type. The elements correspond to:

Pixel-based Images, 2D or 3D

Shapes (circles, polygons, multipolygons), 2D

Pixel masks (such as segmentation masks), aka Labels, 2D, or 3D

Points (such as transcript locations, point clouds, …), 2D or 3D

Tables of annotations

Each of these elements should be useful by itself, and in combination with other relevant elements. All elements are stored in the Zarr container in hierarchy store that MAY be flat; currently Zarr hierarchies are not supported, see here).

There is no explicit link between elements (e.g. we don’t save information equivalent to “this Labels element refers to this Image element”), and one is encouranged to use coordinate systems to semantically group elements together, based on spatial overlap. Coordinate systems are explained later in this document.

By decomposing the data model into building blocks (i.e. Elements) we support the storage of any arbitrary combinations of elements, which can be added and modified independently at any moment.

SpatialData follows the OME-NGFF specifications whenever possible and therefore much of its assumptions are inherited from it. Extra assumptions will be discussed with the OME-NGFF community and adapted to the community-agreed design. The key assumptions are the following:

Images, Labels, Points and Shapes MUST have one or more coordinate systems and coordinate transformations.

Tables CAN NOT have a coordinate system or coordinate transforms. Tables should not contain spatial coordinate: the user can decided to store them there, but they will not be processed by the library and needs to placed in a element and a coordinate system to be recognized by the framework.

Labels and Shapes are both instances of Regions, Regions are Elements.

Any Element MAY be annotated by Tables; also Shapes and Points MAY contain annotations within themselves as additional dataframe columns (e.g. intensity of point spread function of a each point, or gene id).

Tables CAN NOT be annotated by other Tables.

Names of SpatialData elements must fulfill certain restrictions to ensure robust storage and compatibility:

MUST NOT be the empty string ``.

MUST only contain alphanumeric characters or hyphens -, dots ., underscores _. Alphanumeric includes letters from different alphabets and number-like symbols, but excludes whitespace, slashes and other symbols.

MUST NOT be the full strings . or .., which would have special meanings as file paths.

MUST NOT start with double underscores __.

MUST NOT only differ in character case, to avoid name collisions on case-insensitive systems.

In tables, the above restrictions apply to the column names of obs and var, and to the key names of the obsm, obsp, varm, varp, uns, layers slots (for example adata.obs['has space'] and adata.layers['.'] are not allowed). Additionally, dataframes in tables MUST NOT have a column named _index, which is reserved.

Images of a sample. Should conform to the OME-NGFF concept of an image. Images are n-dimensional arrays where each element of an array is a pixel of an image. These arrays have labelled dimensions which correspond to:

Spatial dimensions (height and width).

Imaging or feature channels.

We require the following axes (in the following order):

Other ordering or axes neames are currently not supported.

[ ] P2 We will support also time-point axes in the future. Furthermore, thanks to NGFF specs v0.5, such axes will not have name constraints (although they do for first iteration due to NGFF specs v0.4).

The image object itself builds on prior art in image analysis, in particular the xarray library.

Images have labeled dimensions, and coordinate transformations. These transformations are used to map between pixel space and physical space, and between different physical spaces.

For computational efficiency the images can use lazy loading, chunked storage, and can have a multiscale (aka pyramidal) format. Chunked storage and lazy loading is implemented via the xarray library and dask library, multiscale representation uses xarray datatree library. The coordinate system and transformations are stored in xarray.DataArray.attrs.

More precisely, we are using the spatial-image library and multiscale-spatial-image libary to have richer objects representations for the above-mentioned libraries.

The coordinate systems and transforms are stored in spatial_image.SpatialImage.attrs or in multiscale_spatial_image.MultiscaleSpatialImage.attrs.

The xarray coordinates are not saved in the NGFF storage. APIs to take into account for the xarray coordinates, such as converting back and forth between NGFF transformations and xarray coordinates, will be implemented (see this issue). In particular, the xarray coordinates will be converted to NGFF transformations before saving the images to disk, and will be reconstructed after reading the data from disk. Supporing the representation of xarray coordinates will allow raster data types to be assigned a coordinate systems; otherwise (as of now) they must be defined in the “pixel space” (this is done implicitly).

Regions of interest define distinct regions of space that can be used to select and aggregate observations. For instance, regions can correspond to

Multi-cellular communities

Subcellular structures

Physical structures from the assay (e.g. Visium “spots”)

Synthetic regions created by analysts (e.g. output of algorithms)

As an example, regions can be used for:

subsetting observations (e.g., get all observations in a given region)

aggregating observations (e.g., count all observations in an region)

Regions can be defined in multiple ways.

Labels are a pixel mask representation of regions. This is an array of integers where each integer value corresponds to a region of space. This is commonly used along side pixel-based imaging techniques, where the label array will share dimensionality with the image array. These may also be hierarchical. Should conform to the OME-NGFF definition.

The Python data structures used for Labels are the same one that we discussed for Images; same holds for the discussion around coordinate systems and xarray coordinates.

We require the following axes (in the following order):

A set of (multi-)polygons or points (circles) associated with a set of observations. Each set of polygons is associated with a coordinate system. Shapes can be used to represent a variety of regions of interests, such as clinical annotations and user-defined regions of interest. Shapes can also be used to represent most of array-based spatial omics technologies such as 10x Genomics Visium, BGI Stereo-seq and DBiT-seq.

The Shapes object is implemented as a geopandas dataframe with its associated geopandas data structure. The coordinate systems and transforms are stored in geopandas.DataFrame.attrs. We are considering using the dask-geopandas library, discussion here.

This representation is still under discussion and it might change. What is described here is the current implementation. See discussion here and here.

Coordinates of points for single molecule data. Each observation is a point, and might have additional information (intensity etc.). Current implementation represent points as a Parquet file and a dask.dataframe.DataFrame in memory. The requirements are the following:

The table MUST contains axis name to represent the axes.

If it’s 2D, the axes should be ["x","y"].

If it’s 3D, the axes should be ["x","y","z"].

It MUST also contains coordinates transformations in dask.dataframe.DataFrame().attrs["transform"].

Additional information is stored in dask.dataframe.DataFrame().attrs["spatialdata_attrs"]

It MAY also contains "feature_key", that is, the column name of the table that refers to the features. This Series MAY be of type pandas.Categorical.

It MAY contains additional information in dask.dataframe.DataFrame().attrs["spatialdata_attrs"], specifically:

"instance_key": the column name of the table where unique instance ids that this point refers to are stored, if available.

Annotations of regions of interest. Each row in this table corresponds to a single region on the coordinate space. This is represented as an AnnData object to allow for complex annotations on the data. This includes:

multivariate feature support, e.g. a matrix of dimensions regions x variables;

annotations on top of the features or of the observations. E.g. calculated statistic, prior knowledge based annotations, cell types etc.

graphs of observations or variables. These can be spatial graphs, nearest neighbor networks based on feature similarity, etc.

One region table can refer to multiple sets of Regions. But each row can map to only one region in its Regions element. For example, one region table can store annotation for multiple slides, though each slide would have its own label element.

If any of region, region_key and instance_key are defined, they all MUST be defined. A table not defining them is still allowed, but it will not be mapped to any spatial element.

In spatialdata-io we use a consistent naming scheme for the region_key and instance_key column, which is suggested (but not required):

we use the name 'region' as the default name for the region_key column;

we use the name 'instance_id' as the default name for the instance_key column.

Regions type: Labels | Shapes

Points vs Circles discussion

In the following we refer to the NGFF proposal for transformations and coordinate systems. You can find the current transformations and coordinate systems specs proposal here, # TODO update reference once proposal accepted; discussion on the proposal is here).

The NGFF specifications introduces the concepts of coordinate systems and axes. Coordinate sytems are sets of axes that have a name, and where each axis is an object that has a name, a type and eventually a unit information. The set of operations required to transform elements between coordinate systems are stored as coordinate transformations. A table MUST not have a coordinate system since it annotates Region Elements (which already have one or more coordinate systems).

There are two types of coordinate systems: intrinsic (called also implicit) and extrinsic (called also explicit). Intrinsic coordinate systems are tied to the data structure of the element and decribe it (for NGFF, an image without an intrinsic coordinate system would have no information on the axes). The intrinsic coordinate system of an image is the set of axes of the array containing the image. Extrinsic coordinate systems are not anchored to a specific element.

The NGFF specification only operates with images and labels, so it specifies rules for the coordinate systems only for these two types of elements. The main points are the following:

each image/labels MUST have one and only one intrinsic coordinate system;

each image/labels MAY have a transformation mapping them to one (at last one MUST be present) or more extrinsic coordinate systems;

a transformation MAY be defined between any two coordinate systems, including intrinsic and extrinsic coordinate systems.

Furthermore, acoording to NGFF, a coordinate system:

MUST specify all the axes.

In SpatialData we extend the concept of coordinate systems also for the other types of spatial elements (Points, Shapes, Polygons). Since elements are allowed to have only (a subset of the) c, x, y, z axes and must follow a specific schema, we can relax some restrictions of the NGFF coordinate systems and provide less verbose APIs. The framework still reads and writes to valid NGFF; converting to the SpatialData coordinate system if generally possible, and when not possible we raise an exception.

we don’t need to specify the intrinsic coordinate systems, these are inferred from the element schema

each element MAY have a transformation mapping them to one or more extrinsic coordinate systems

Each coordinate system

We also have a constraint (that we will relax in the future, see here):

a transformation MAY be defined only between an intrinsic coordinate system and an extrinsic coordinate system

each element MUST be mapped at least to an extrinsic coordinate system. When no mapping is specified, we define a mapping to the “global” coordinate system via an “Identity” transformation.

We define classes that follow the NGFF specifications to represent the coordinate systems (class NgffCoordinateSystem) and coordinate transformations (classes inheriting from NgffBaseTransformations). Anyway, these classes are used only during input and output. For operations we define new classes (inheriting from BaseTransformation).

Classes inheriting from NgffBaseTransformation are: NgffIdentity, NgffMapAxis, NgffTranslation, NgffScale, NgffAffine, NgffRotation, NgffSequence, NgffByDimension. The following are not supported: NgffMapIndex, NgffDisplacements, NgffCoordinates, NgffInverseOf, NgffBijection. In the future these classes could be moved outside SpatialData, for instance in ome-zarr-py.

Classes inheriting from BaseTransformation are: Identity, MapAxis, Translation, Scale, Affine, Sequence.

The conversion between the two transformations is still not 100% supported; it will be finalized when the NGFF specifications are approved; this issue keeps track of this.

The NgffBaseTransformations require full specification of the input and output coordinate system for each transformation. A transformation MUST be compatible with the input coordinate system and output coordinate system (full description in the NGFF specification) and two transformations can be chained together only if the output coordinate system of the first coincides with the input coordinate system of the second.

On the contrary, each BaseTransformation is self-defined and does not require the information on coordinate systems. Almost (see below) any transformation can be applied unambiguously to any element and almost any pair of transformations can be chained together. The result is either uniquely defined, either an exception is raised when there is ambiguity.

Precisely, this is performed by “passing through” (keeping unaltered) those axis that are present in an element but not in a transformation, and by ignoring axes that are present in a transformation but not in an element.

For example one can apply a Scale([2, 3, 4], axes=('x', 'y', 'z')) to a cyx image (the axes c is passed through unaltered, and the scaling on z is ignored since there is no z axis.)

An example of transformation that cannot be applied is an Affine xy -> xyz to xyz data, since z can’t be passed through as it is also the output of the transformation.

To know more about the separation between the two set of classes see this closed issue, this other closed issue and this merged pr.

After the NGFF transformations specification is released, we will work on reaching 100% compliance to it. Until then there may be some small difference between the proposed NGFF transformations storage and the SpatialData on-disk storage. If you need to implement a method not in Python please refer to this online resource for precise on-disk storage information.

See this notebook for extensive examples on the transformations.

This section describes a more detailed timeline of future developments, including also more technical tasks like code refactoring of existing functionalities for improving stability/performance. Compared to the “goal” section above, here we provide an concrete timeline.

[x] Simplify data models

[x] Use xarray.DataArray instead of the subclass SpatialImage and xarray.DataTree instad of the subclass MultiscaleSpatialImage

[x] More performant disk storage

[x] Use geoparquet for shapes and points

[x] Start working on multiple tables

[x] Start working on the transformations refactoring

[x] Finalize multiple tables support

[ ] Move transformation code to ome-zarr-models-py

[ ] Refactor spatialdata to use ome-zarr-models-py as a dependency.

[ ] Expose public APIs for modular read() operations.

[ ] Support Zarr v3 (sharding).

[ ] Remove Dask constraints (latest dask-expr versions are not compatible).

Real world examples will be available as notebooks in this repository, furthermore, some draft implementations are available here.

Issue discussing SpatialData layout

Notes from Basel Hackathon

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
SpatialData
```

Example 2 (unknown):
```unknown
SpatialData
```

Example 3 (unknown):
```unknown
SpatialData
```

Example 4 (unknown):
```unknown
SpatialData
```

Example 5 (unknown):
```unknown
xarray.DataArray
```

Example 6 (unknown):
```unknown
SpatialData
```

Example 7 (unknown):
```unknown
SpatialData
```

Example 8 (unknown):
```unknown
SpatialData
```

Example 9 (unknown):
```unknown
SpatialData
```

Example 10 (unknown):
```unknown
SpatialData
```

Example 11 (python):
```python
adata.obs['has space']
```

Example 12 (python):
```python
adata.layers['.']
```

Example 13 (unknown):
```unknown
xarray.DataArray.attrs
```

Example 14 (unknown):
```unknown
spatial_image.SpatialImage.attrs
```

Example 15 (unknown):
```unknown
multiscale_spatial_image.MultiscaleSpatialImage.attrs
```

Example 16 (unknown):
```unknown
geopandas.DataFrame.attrs
```

Example 17 (unknown):
```unknown
dask.dataframe.DataFrame
```

Example 18 (unknown):
```unknown
["x","y","z"]
```

Example 19 (unknown):
```unknown
dask.dataframe.DataFrame().attrs["transform"]
```

Example 20 (unknown):
```unknown
dask.dataframe.DataFrame().attrs["spatialdata_attrs"]
```

Example 21 (unknown):
```unknown
"feature_key"
```

Example 22 (unknown):
```unknown
pandas.Categorical
```

Example 23 (unknown):
```unknown
dask.dataframe.DataFrame().attrs["spatialdata_attrs"]
```

Example 24 (unknown):
```unknown
"instance_key"
```

Example 25 (unknown):
```unknown
* `region: str | list[str]`: Regions or list of regions this table refers to.
* `region_key: str`: Key in obs which says which Regions container
       this obs exists in (e.g. "library_id").
* `instance_key: str`: Key in obs that says which instance the obs
       represents (e.g. "cell_id").
```

Example 26 (unknown):
```unknown
instance_key
```

Example 27 (unknown):
```unknown
spatialdata-io
```

Example 28 (unknown):
```unknown
instance_key
```

Example 29 (unknown):
```unknown
'instance_id'
```

Example 30 (unknown):
```unknown
instance_key
```

Example 31 (unknown):
```unknown
type: Image
```

Example 32 (unknown):
```unknown
type: Labels | Shapes
```

Example 33 (unknown):
```unknown
type: Labels
```

Example 34 (unknown):
```unknown
type: Shapes
```

Example 35 (unknown):
```unknown
type: Points
```

Example 36 (unknown):
```unknown
type: Table
```

Example 37 (unknown):
```unknown
NgffCoordinateSystem
```

Example 38 (unknown):
```unknown
NgffBaseTransformations
```

Example 39 (unknown):
```unknown
BaseTransformation
```

Example 40 (unknown):
```unknown
NgffBaseTransformation
```

Example 41 (unknown):
```unknown
NgffIdentity
```

Example 42 (unknown):
```unknown
NgffMapAxis
```

Example 43 (unknown):
```unknown
NgffTranslation
```

Example 44 (unknown):
```unknown
NgffRotation
```

Example 45 (unknown):
```unknown
NgffSequence
```

Example 46 (unknown):
```unknown
NgffByDimension
```

Example 47 (unknown):
```unknown
NgffMapIndex
```

Example 48 (unknown):
```unknown
NgffDisplacements
```

Example 49 (unknown):
```unknown
NgffCoordinates
```

Example 50 (unknown):
```unknown
NgffInverseOf
```

Example 51 (unknown):
```unknown
NgffBijection
```

Example 52 (unknown):
```unknown
BaseTransformation
```

Example 53 (unknown):
```unknown
Translation
```

Example 54 (unknown):
```unknown
NgffBaseTransformations
```

Example 55 (unknown):
```unknown
BaseTransformation
```

Example 56 (unknown):
```unknown
Scale([2, 3, 4], axes=('x', 'y', 'z'))
```

Example 57 (unknown):
```unknown
Affine xy -> xyz
```

Example 58 (unknown):
```unknown
xarray.DataArray
```

Example 59 (unknown):
```unknown
SpatialImage
```

Example 60 (unknown):
```unknown
xarray.DataTree
```

Example 61 (unknown):
```unknown
MultiscaleSpatialImage
```

Example 62 (unknown):
```unknown
ome-zarr-models-py
```

Example 63 (unknown):
```unknown
spatialdata
```

Example 64 (unknown):
```unknown
ome-zarr-models-py
```

---
