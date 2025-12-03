# Spatialdata - Advanced

**Pages:** 4

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/design_doc.md

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/contributing.md

---

## Design document for SpatialData — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/design_doc.html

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

Regions type: Union[Labels, Shapes]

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

**Examples:**

Example 1 (unknown):
```unknown
* `region: str | list[str]`: Regions or list of regions this table refers to.
* `region_key: str`: Key in obs which says which Regions container
       this obs exists in (e.g. "library_id").
* `instance_key: str`: Key in obs that says which instance the obs
       represents (e.g. "cell_id").
```

---

## Contributing guide — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/contributing.html

**Contents:**
- Contributing guide
- Contents
- Contributing guide#
- Installing dev dependencies#
- Code-style#
- Writing tests#
  - Continuous integration#
- Publishing a release#
  - Updating the version number#
  - Making a release on GitHub and publishing to PyPI#

Scanpy provides extensive developer documentation, most of which applies to this repo, too. This document will not reproduce the entire content from there. Instead, it aims at summarizing the most important information to get you started on contributing.

We assume that you are already familiar with git and with making pull requests on GitHub. If not, please refer to the scanpy developer guide.

In addition to the packages needed to use this package, you need additional python packages to run tests and build the documentation. It’s easy to install them using pip:

This template uses pre-commit to enforce consistent code-styles. On every commit, pre-commit checks will either automatically fix issues with the code, or raise an error message.

To enable pre-commit locally, simply run

in the root of the repository. Pre-commit will automatically download all dependencies when it is run for the first time.

Alternatively, you can rely on the pre-commit.ci service enabled on GitHub. If you didn’t run pre-commit before pushing changes to GitHub it will automatically commit fixes to your pull request, or show an error message.

If pre-commit.ci added a commit on a branch you still have been working on locally, simply use

to integrate the changes into yours. While the pre-commit.ci is useful, we strongly encourage installing and running pre-commit locally first to understand its usage.

Finally, most editors have an autoformat on save feature. Consider enabling this option for black and prettier.

Remember to first install the package with pip install '-e[dev,test]'

This package uses pytest for automated testing. Please write tests for every function added to the package.

Most IDEs integrate with pytest and provide a GUI to run tests. Alternatively, you can run all tests from the command line by executing

in the root of the repository. Continuous integration will automatically run the tests on all pull requests.

Continuous integration will automatically run the tests on all pull requests and test against the minimum and maximum supported Python version.

Additionally, there’s a CI job that tests against pre-releases of all dependencies (if there are any). The purpose of this check is to detect incompatibilities of new package versions early on and gives you time to fix the issue or reach out to the developers of the dependency before the package is released to a wider audience.

By including this additional information, the document now provides a more comprehensive overview of the continuous integration process related to testing.

Before making a release, you need to update the version number. Please adhere to Semantic Versioning, in brief

Given a version number MAJOR.MINOR.PATCH, increment the:

MAJOR version when you make incompatible API changes,

MINOR version when you add functionality in a backwards compatible manner, and

PATCH version when you make backwards compatible bug fixes.

Additional labels for pre-release and build metadata are available as extensions to the MAJOR.MINOR.PATCH format.

You can find the labels for pre-release in this page.

You can either use bump2version to automatically create a git tag with the updated version number, or manually create the tag yourself (locally or from the GitHub interface when making a release). If you use bump2version, you can run one of the following commands in the root of the repository

Once you are done, run

to publish the created tag on GitHub.

It’s important that the tag for a pre-release follows this naming convention as it will determine if the package is displayed as pre-release or release in PyPI.

If you already tagged and pushed a commit as explained above and you want to create a release from that tag, you can go to the Tags page on GitHub, select the (latest) tag and press the “Create release from tag” button. Please name the release with the same string used for the tag (including the v prefix).

Alternatively you can go to the Releases page on GitHub and press the “Draft a new release button”. Now press “Choose a tag” and create a new tag.

Both approaches lead to the same page and view. From this, you need to specify if the release is a pre-release or if it should be set as the latest release (please use the checkboxes accordingly).

The last step is to fill the releases notes (explained in the next session), after this, you can press the “Publish release” button and the release will be available on GitHub. A GitHub action will automatically build the package and upload it to PyPI. The action may fail, so please check the status badge of the action from the Readme.

We recommend using the button “Generate release notes” to automatically collect all the information of the pull requests that are part of the release. The release notes serve as a changelog for the user of the package so it’s important to have them curated and well-organized. This is explained in depth below.

Here is an example of automatically generated release notes for a previous release (v0.2.3):

The release notes above can be hard to read, but this is addressed by our configuration file. It organizes release notes by change type, inferred from GitHub labels, and ignores PRs from bots. We recommend opening the PRs included in the release and adding the appropriate labels. The automatic generation will then group PRs by release labels and list each PR on a separate line. Here is an example output:

Use informative titles for PRs, as these will serve as section titles in the release notes (rename the PRs if necessary). You can also manually edit the release notes before publishing them to improve readability.

Some additional considerations

Important! If a PR is large and its title isn’t informative or requires multiple lines, do not add a release tag. Instead, at the end of the first message of the PR discussion, please include a markdown section with title # Release notes with a brief description of the intended release notes. This will allow the person making a release to manually add the PR content to the release notes during the release process.

Please avoid redundancy and do not add the same release notes to consecutive pre-releases/releases/post-releases.

When automatically generating the release notes, you can use the button “Previous tag: …” to choose which PRs will be included in the release notes.

Finally, you can see an example of a release in action in from Luca this short video tutorial.

Shortly after you make a release in PyPI, a new PR will be automatically made in the conda-forge “feedstock repository” for the package (this has been previously setup). The PR will contain a checklist of which tasks should be done to be able to merge the PR. Once the PR is merged, the package will be available in the conda-forge channel.

Practically, the changes that usually needs to be done are comparing the package requirements in pyproject.toml from your repository, with the packages and versions in the meta.yaml file in the conda-forge feedstock repository. If there are any differences, you should update the meta.yaml file accordingly. After that, the CI will run and if green the PR can be merged.

Please write documentation for new or changed features and use-cases. This project uses sphinx with the following features:

the myst extension allows to write documentation in markdown/Markedly Structured Text

Numpy-style docstrings (through the napoloen extension).

Jupyter notebooks as tutorials through myst-nb (See Tutorials with myst-nb)

Sphinx autodoc typehints, to automatically reference annotated input and output types

See the scanpy developer docs for more information on how to write documentation.

The documentation is set-up to render jupyter notebooks stored in the docs/notebooks directory using myst-nb. Currently, only notebooks in .ipynb format are supported that will be included with both their input and output cells. It is your reponsibility to update and re-run the notebook whenever necessary.

If you are interested in automatically running notebooks as part of the continuous integration, please check out this feature request in the cookiecutter-scverse repository.

If you refer to objects from other packages, please add an entry to intersphinx_mapping in docs/conf.py. Only if you do so can sphinx automatically create a link to the external documentation.

If building the documentation fails because of a missing link that is outside your control, you can add an entry to the nitpick_ignore list in docs/conf.py

There are various tools available to help you understand the existing code base and your new code contributions. For debugging code there are multiple resources available: Scientific Python, VSCode and PyCharm.

To find out the time or memory performance of your code, profilers can help. Again, various resources from Scientific Python, napari, PyCharm and Dask can be helpful.

Design document for SpatialData

**Examples:**

Example 1 (unknown):
```unknown
cd spatialdata-io
pip install -e ".[dev,test,doc]"
```

Example 2 (unknown):
```unknown
pre-commit install
```

Example 3 (unknown):
```unknown
git pull --rebase
```

Example 4 (unknown):
```unknown
bump2version patch
bump2version minor
bump2version major
# if you want to create a pre-release
bump2version --new-version 1.2.0rc1
```

---
