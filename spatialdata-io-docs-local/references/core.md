# Spatialdata-Io-Docs-Local - Core

**Pages:** 4

---

## Changelog — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/changelog.html

**Contents:**
- Changelog
- Changelog#

Please refer directly to the Releases section on GitHub, where you can find curated release notes for each release. For developers, please consult the contributing guide, which explains how to keep release notes are up-to-date at each release.

© Copyright 2025, scverse.

---

## Contribution guide — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_contributing.html

**Contents:**
- Contribution guide
- Contents
- Contribution guide#
- Adding a new reader#
  - The specification#
  - The reader file#
    - Experimental readers#
  - Separating the constants from the reader logic#
    - Technical notes#
- Adding tests: small data vs real data#
  - When small public test datasets are available#
  - When only real (large) public data is available#
    - Folder structure#
    - The download.py script#
    - The to_zarr.py script#
  - The importance of public data and permissive licenses#
  - When only private data is available#
- What to test#
  - Testing multiple versions#
  - Testing that the visualization and table annotations are correct#
  - Testing auxiliary functions#
- Adding a new converter#
- Updating the CLI for readers and converters#
- Bug tracking#
- Limitations and possible improvements#
- Unsupported technologies#
- Naming consistency across readers#
- Pixel space vs physical space#
- Transformations between coordinate systems#
- Summary table of supported technologies and specifications#
- Wrap-up: checklist#

This guide is intended for:

Spatial technology companies that would like to add a reader (or converter) for a new product, support a new version of an existing technology, or contribute with edits/bugfixes to one of the available readers.

Academic labs that would like to contribute a reader (or converter) for in-house data generation pipelines.

General users that would like to improve the library.

The spatialdata-io repository inherits the technical stack of spatialdata. Therefore, please also read the contribution guide from the spatialdata repository.

The remainder of this document is specific to spatialdata-io. Feedback on this document is highly welcomed: you are encouraged to open a PR to improve this guide. A summary checklist is provided at the end of the document.

To contribute a reader and make code review efficient, we kindly ask for:

the specification for the raw data: a link to a (ideally) public resource describing how the data is organized, and/or, for a new version of an already supported technology, a changelog describing in detail which changes are introduced;

the reader itself: a Python function, generally supported by helper functions/classes/enums, that reads the raw data and returns a SpatialData object;

example data: preferably one or more (very) small public datasets, with a permissive license, to represent the data across various versions and cover potential edge cases of the raw data format. Alternatively (or preferably, in addition), scripts to easily download public and licensed data.

test functions: to ensure that the reader parses the data correctly. If helper functions are used, they should also be tested.

In your issue or PR, please include a link to a public specification and/or changelog describing how the raw data is organized on disk and what changes across various versions.

If the specification cannot (yet) be made public, you can reach out to scverse via Zulip via private message, or via email.

The advantage of a public specification is that it makes contributions and bugfixes from the community easier.

The reader files are located under src/spatialdata_io/readers. For each supported technology, the reader file is a single function, named after the technology, that takes as input the path to the raw data and extra arguments, and returns a SpatialData object:

For example, the reader for Xenium data is called xenium() and is located under src/spatialdata_io/readers/xenium.py.

Feel free to skip this section (and all the “technical notes”) if you are doing a first read and just want an overview of the contribution process.

We recommend studying existing readers and reusing code from them. A few technical notes below.

Large raster or points data is usually loaded from disk lazily (e.g. with dask_image.imread()), which allows returning a SpatialData object quickly and defers computation when saving the object to disk in the SpatialData Zarr format, with sdata.write().

When the raw data has multiple samples, we recommend adding a coordinate system for each sample, and if the samples are aligned in space, one common coordinate system. A single table containing the annotation for all samples is preferred. See an example in the cosmx() reader.

Small images should be represented as single-scale images (xarray.DataArray), large images as multiscale images (xarray.DataTree). The scale factors and chunk shape (chunks) should lead to chunks that fit in memory. See an example in visium().

If a specification is not available, a reader has less guarantee to work out-of-the-box. This is, for instance, the case for spatial omics datasets generated with in-house technologies. Even in this case, users may find a reader beneficial: they may still have to adapt the reader for their use cases, but it could provide a good starting point to parse their data. We list these readers under the experimental module. An example of this is the iss() reader for In-Situ Sequencing data.

Each raw data format introduces specific naming schemes. To reduce the risk of typos and maintain an overview of all the names used in a reader, we list all the string constants in the file src/spatialdata_io._constants/_constants.py.

By using the decorator inject_docs, you can include constants in the docstring of reader functions. See an example here.

An effective way to make a specification easier to understand and to improve the code review process is to provide test data.

Our preferred way to test a reader is by using (very) small test datasets (e.g. 100kB-10MB). By being small, we can afford to use the datasets in continuous integration tests that are run via GitHub actions. See here the GitHub workflow that we use to download the test datasets, and here an example of a test using the small datasets.

The small test datasets do not need to represent real data and can be entirely artificial.

If a format specification contains edge cases, we recommend employing a dataset that covers the various edge cases, or using multiple test datasets.

The data should be licensed with a permissive format, e.g. CC BY 4.0 license.

If the dataset is not accessible from the web, we invite you to submit it to the “SpatialData Submissions” Zenodo community to make it available to the public.

Even when a small dataset is not available, we encourage you to produce one. If this is not possible, a public real dataset (with a permissive license) can be used. It is also possible to use both: small test datasets for CI testing, and a real dataset for double-checking real-world usability and performance.

To streamline the usage of datasets, we kindly ask you to provide two scripts via a PR to the spatialdata-sandbox repository (not spatialdata-io): a script to download the data and a script to convert the downloaded data to the SpatialData Zarr format.

Please create a folder in the root directory of spatialdata-sandbox named after your technology. Please include a format version if available. We also add the suffix _io: we use this to distinguish between scripts that reuse spatialdata_io for converting the data to SpatialData Zarr and scripts that parse the data from scratch.

An example is visium_hd_3.1.1_io. Here, download.py fetches Visium HD v3.1.1 data, and to_zarr.py uses spatialdata_io.visium_hd() to parse the data.

A note: spatialdata-sandbox is primarily used by scverse developers and, as the name suggests, we mainly use it as a sandbox for experimenting and for small scripts. We do not have pre-commit installed nor CI set up, so feel free not to worry about the code style.

The download.py script simply downloads the raw data inside the subfolder data and, if it is zipped, unzips it. Example download.py for Visium HD data.

When the data does not follow any specification (for instance, for in-house data), it sometimes also performs some manipulation on the data and, in such cases, stores the result in any convenient way. Example download.py for in-house MERFISH data.

The to_zarr.py script: (1) imports a suitable reader from spatialdata_io; (2) reads the raw data from the folder data to obtain a SpatialData object; (3) saves the object to disk to a new Zarr store called data.zarr; (4) as a consistency check, reads the store back into memory to a new SpatialData object.

There are several reasons to prefer public datasets provided with a permissive license (e.g. 10x public datasets often use the CC BY 4.0 license):

It allows the community to use the download.py script to download the data. An example of data accessible to the public but not easily downloadable is when the data can be downloaded only after completing a questionnaire. With private data, collaborations and community contributions are difficult.

It allows the community to modify (e.g. subset, to make download faster) and rehost the data. This makes it easier to share results and collaborate effectively.

Due to the open-source, collaborative nature of our work, developing readers for private datasets is out of our scope. Therefore, we will not be able to consider private datasets. An exception is when developing a reader for a technology whose launch is scheduled and imminent, and for which the data will soon become public. If you find yourself in this scenario, please reach out to scverse via Zulip via private message, or via email. In such cases, we will ask you to give us access to a private repository where you can upload a download.py and to_zarr.py script working as described above. Alternatively, you can also upload the data privately to the “SpatialData Submissions” Zenodo community, instead of providing a download.py script.

If the download.py and to_zarr.py scripts require Python imports for packages that are not available in an environment where spatialdata is installed, please also provide a requirements.txt file (see for instance a legacy one here), or specify the dependencies in the scripts as inline script metadata (PEP 723).

We encourage testing the reader function and any helper function.

When multiple versions of the raw data format are present, we encourage testing the reader on all of them to ensure backward compatibility. This task is greatly simplified if small test datasets are used for the CI tests. If this is not available, we suggest running the tests locally on multiple versions of the data before the PR is ready for review.

Using spatialdata-plot and/or napari-spatialdata to visualize the data is a quick way to easily spot issues with spatial alignment or table annotations.

We encourage manually checking the visualization of the data. Please refer to the documentation of spatialdata-plot, to its example notebooks, and to the documentation of napari-spatialdata. Please add such scripts to spatialdata-sandbox so that they are reproducible by others.

In napari-spatialdata and spatialdata-plot, we have tests that visually compare programmatic visualizations with reference images. We may consider adding such tests also for spatialdata-io, but for the moment these are not available. We recommend the two following proxy tests:

Proxy test to check that the spatial alignment is correct. This can be achieved by testing that the data extent (i.e. the visual bounds of the data) is correct. The extent can be computed with spatialdata.get_extent(). Here is an example of such a test.

Proxy test to check that the coloring of the spatial entities is correct. This can be achieved by checking that for each element, and for a small set of instance ids (i.e. data indices), and for a few feature columns, the values are correct. Here is an example of such a test.

Note: writing these tests requires some manual work to explore the data. If you find this too time-consuming, we could consider adding some external scripts to create these tests automatically: if you are interested, please reach out to us.

Some technologies make use of auxiliary functions to parse the data. We encourage testing these functions as well. Here is an example of such an auxiliary function for Xenium data and the corresponding test.

Readers are developed to parse raw data from spatial omics technologies. We also provide converters to convert data from/to other general data formats, i.e. data formats that are not specific to a single (or a small set) of spatial omics technologies. An example of this is the legacy AnnData spatial format, used in early versions of squidpy.

Converters are not the primary scope of spatialdata-io, so we will just give some general indications: if you are interested in contributing a converter, please adapt and follow the guidelines as for readers (in particular, link to a specification, provide test data, and write extensive tests). Feedback is welcome: if you find it useful, we can expand this section of the contribution guide.

The readers and converters from spatialdata-io can be invoked via the command line (see the CLI documentation). This Python file defines the CLI: src/spatialdata_io/main.py. Please, if you add or modify a reader or converter, update the CLI accordingly.

In the future, we may consider automatically generating the CLI from the readers and converters, see more here.

Keeping the CLI code up-to-date could be a good task for the GitHub Copilot code agent. We will experiment with this in the future.

To see current open issues and PRs for a particular technology, please filter the issues/PRs by label. Not all the issues have been labeled yet, so additional issues/PRs for a particular technology may be present.

To provide an overview of the open bugs and to help prioritize them, we set up a public (view-only) project board. The project board can also list issues and PRs that are not in the spatialdata-io repository, for instance blockers in spatialdata or problems in downstream libraries that are linked to a bug in spatialdata/spatialdata-io. If you would like to update/edit the board, please reach out to us.

The issues in the project board need to be added manually, so the board may not be complete and we invite you to consult also the issues/PRs list. Due to the redundant nature of the project board, we are still experimenting with it, so please give us feedback if you find it useful or not.

We are aware of some limitations of the current implementation of spatialdata-io.

Certain highly-used technologies, or certain versions for a particular technology, are not supported yet, and we encourage community contributions to help with implementations.

The naming of the arguments of the readers is not fully consistent across technologies. An improvement would be to standardize the naming of the arguments across readers, for instance always using path for the path to the raw data, sample_id for the sample identifier, etc.

For certain use cases, the “pixel” space is more convenient, for others the “physical” space. Thanks to the flexibility of coordinate transformations, one can easily handle the data in both spaces. However, for some technologies, the first coordinate system (i.e. the default one) is the “pixel” space, for others the “physical” space. An improvement would be to standardize this across technologies.

Coordinate transformations are currently only available from elements to coordinate systems. We are working (initially in a separate repository) on a large refactoring of coordinate transformations to allow transformations also between coordinate systems. This will make it easier to work with multiple samples and multiple coordinate systems and simplify the process of dealing with transformations in spatialdata-io readers.

In our README, we list the supported technologies but do not list the supported versions for each technology. An overview table could be helpful.

As a wrap-up, here is a checklist of the main points to consider when contributing a reader.

[ ] Provide a link to the public specification/changelog of the raw data format (if no public specification available yet, reach out to scverse privately (Zulip/email))

Reader implementation

[ ] Implement reader functions in src/spatialdata_io/readers/ (if no formal spec available, place under experimental/)

[ ] Place string constants in src/spatialdata_io/_constants/_constants.py

[ ] Provide (very) small public test dataset(s) (~100kB–10MB, preferred), licensed with a permissive license (e.g. CC BY 4.0)

[ ] Ensure dataset(s) cover edge cases of the format

[ ] In addition to the small dataset(s), consider creating scripts for downloading and converting a real dataset in spatialdata-sandbox:

[ ] download.py (fetch raw data → data/)

[ ] to_zarr.py (convert raw data → data.zarr)

[ ] Include requirements.txt (or add PEP 723 metadata to the scripts) for dependencies not included in spatialdata

[ ] If the data is not available online, upload it to the “SpatialData Submissions” Zenodo community

[ ] We do not support private data, with the exception of data that will soon be made available to the public. In such cases, please reach out to us. Then, please provide a private repo with download.py and to_zarr.py (or upload the data privately to the “SpatialData Submissions” Zenodo community)

[ ] Add test functions for the reader

[ ] Test multiple versions of the raw format if applicable

[ ] Verify visualization/alignment with spatialdata-plot or napari-spatialdata

[ ] Add proxy tests for spatial extent correctness (spatialdata.get_extent())

[ ] Add proxy tests for coloring/annotations of selected elements/features

[ ] Add tests for auxiliary/helper functions if present

[ ] Update CLI in src/spatialdata_io/__main__.py if reader/converter is added/modified

[ ] Consider contributing to the public project board (currently view only, please reach out for edits)

[ ] Provide feedback on this contribution guide to improve it further

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
download.py
```

Example 2 (unknown):
```unknown
spatialdata-io
```

Example 3 (unknown):
```unknown
spatialdata
```

Example 4 (unknown):
```unknown
spatialdata
```

Example 5 (unknown):
```unknown
spatialdata-io
```

Example 6 (unknown):
```unknown
SpatialData
```

Example 7 (unknown):
```unknown
SpatialData
```

Example 8 (python):
```python
from pathlib import Path
from spatialdata import SpatialData

def technology(path: str | Path, ...) -> SpatialData:
    # `sdata` is constructed
    return sdata
```

Example 9 (unknown):
```unknown
src/spatialdata_io/readers/xenium.py
```

Example 10 (unknown):
```unknown
dask_image.imread()
```

Example 11 (unknown):
```unknown
SpatialData
```

Example 12 (unknown):
```unknown
sdata.write()
```

Example 13 (unknown):
```unknown
xarray.DataArray
```

Example 14 (unknown):
```unknown
xarray.DataTree
```

Example 15 (unknown):
```unknown
experimental
```

Example 16 (unknown):
```unknown
inject_docs
```

Example 17 (unknown):
```unknown
spatialdata-sandbox
```

Example 18 (unknown):
```unknown
spatialdata-io
```

Example 19 (unknown):
```unknown
spatialdata-sandbox
```

Example 20 (unknown):
```unknown
spatialdata_io
```

Example 21 (unknown):
```unknown
visium_hd_3.1.1_io
```

Example 22 (unknown):
```unknown
download.py
```

Example 23 (unknown):
```unknown
spatialdata_io.visium_hd()
```

Example 24 (unknown):
```unknown
spatialdata-sandbox
```

Example 25 (unknown):
```unknown
download.py
```

Example 26 (unknown):
```unknown
download.py
```

Example 27 (unknown):
```unknown
download.py
```

Example 28 (unknown):
```unknown
download.py
```

Example 29 (unknown):
```unknown
spatialdata_io
```

Example 30 (unknown):
```unknown
SpatialData
```

Example 31 (unknown):
```unknown
SpatialData
```

Example 32 (unknown):
```unknown
download.py
```

Example 33 (unknown):
```unknown
download.py
```

Example 34 (unknown):
```unknown
download.py
```

Example 35 (unknown):
```unknown
download.py
```

Example 36 (unknown):
```unknown
spatialdata
```

Example 37 (unknown):
```unknown
requirements.txt
```

Example 38 (unknown):
```unknown
spatialdata-plot
```

Example 39 (unknown):
```unknown
napari-spatialdata
```

Example 40 (unknown):
```unknown
spatialdata-plot
```

Example 41 (unknown):
```unknown
napari-spatialdata
```

Example 42 (unknown):
```unknown
spatialdata-sandbox
```

Example 43 (unknown):
```unknown
napari-spatialdata
```

Example 44 (unknown):
```unknown
spatialdata-plot
```

Example 45 (unknown):
```unknown
spatialdata-io
```

Example 46 (unknown):
```unknown
spatialdata.get_extent()
```

Example 47 (unknown):
```unknown
spatialdata-io
```

Example 48 (unknown):
```unknown
spatialdata-io
```

Example 49 (unknown):
```unknown
spatialdata-io
```

Example 50 (unknown):
```unknown
spatialdata
```

Example 51 (unknown):
```unknown
spatialdata
```

Example 52 (unknown):
```unknown
spatialdata-io
```

Example 53 (unknown):
```unknown
spatialdata-io
```

Example 54 (unknown):
```unknown
spatialdata-io
```

Example 55 (unknown):
```unknown
src/spatialdata_io/readers/
```

Example 56 (unknown):
```unknown
experimental/
```

Example 57 (unknown):
```unknown
src/spatialdata_io/_constants/_constants.py
```

Example 58 (unknown):
```unknown
spatialdata-sandbox
```

Example 59 (unknown):
```unknown
download.py
```

Example 60 (unknown):
```unknown
requirements.txt
```

Example 61 (unknown):
```unknown
spatialdata
```

Example 62 (unknown):
```unknown
download.py
```

Example 63 (unknown):
```unknown
spatialdata-plot
```

Example 64 (unknown):
```unknown
napari-spatialdata
```

Example 65 (unknown):
```unknown
spatialdata.get_extent()
```

Example 66 (unknown):
```unknown
src/spatialdata_io/__main__.py
```

Example 67 (unknown):
```unknown
download.py
```

---

## Contribution guide — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/contributing.html

**Contents:**
- Contribution guide
- Contents
- Contribution guide#
- Adding a new reader#
  - The specification#
  - The reader file#
    - Experimental readers#
  - Separating the constants from the reader logic#
    - Technical notes#
- Adding tests: small data vs real data#
  - When small public test datasets are available#
  - When only real (large) public data is available#
    - Folder structure#
    - The download.py script#
    - The to_zarr.py script#
  - The importance of public data and permissive licenses#
  - When only private data is available#
- What to test#
  - Testing multiple versions#
  - Testing that the visualization and table annotations are correct#
  - Testing auxiliary functions#
- Adding a new converter#
- Updating the CLI for readers and converters#
- Bug tracking#
- Limitations and possible improvements#
- Unsupported technologies#
- Naming consistency across readers#
- Pixel space vs physical space#
- Transformations between coordinate systems#
- Summary table of supported technologies and specifications#
- Wrap-up: checklist#

This guide is intended for:

Spatial technology companies that would like to add a reader (or converter) for a new product, support a new version of an existing technology, or contribute with edits/bugfixes to one of the available readers.

Academic labs that would like to contribute a reader (or converter) for in-house data generation pipelines.

General users that would like to improve the library.

The spatialdata-io repository inherits the technical stack of spatialdata. Therefore, please also read the contribution guide from the spatialdata repository.

The remainder of this document is specific to spatialdata-io. Feedback on this document is highly welcomed: you are encouraged to open a PR to improve this guide. A summary checklist is provided at the end of the document.

To contribute a reader and make code review efficient, we kindly ask for:

the specification for the raw data: a link to a (ideally) public resource describing how the data is organized, and/or, for a new version of an already supported technology, a changelog describing in detail which changes are introduced;

the reader itself: a Python function, generally supported by helper functions/classes/enums, that reads the raw data and returns a SpatialData object;

example data: preferably one or more (very) small public datasets, with a permissive license, to represent the data across various versions and cover potential edge cases of the raw data format. Alternatively (or preferably, in addition), scripts to easily download public and licensed data.

test functions: to ensure that the reader parses the data correctly. If helper functions are used, they should also be tested.

In your issue or PR, please include a link to a public specification and/or changelog describing how the raw data is organized on disk and what changes across various versions.

If the specification cannot (yet) be made public, you can reach out to scverse via Zulip via private message, or via email.

The advantage of a public specification is that it makes contributions and bugfixes from the community easier.

The reader files are located under src/spatialdata_io/readers. For each supported technology, the reader file is a single function, named after the technology, that takes as input the path to the raw data and extra arguments, and returns a SpatialData object:

For example, the reader for Xenium data is called xenium() and is located under src/spatialdata_io/readers/xenium.py.

Feel free to skip this section (and all the “technical notes”) if you are doing a first read and just want an overview of the contribution process.

We recommend studying existing readers and reusing code from them. A few technical notes below.

Large raster or points data is usually loaded from disk lazily (e.g. with dask_image.imread()), which allows returning a SpatialData object quickly and defers computation when saving the object to disk in the SpatialData Zarr format, with sdata.write().

When the raw data has multiple samples, we recommend adding a coordinate system for each sample, and if the samples are aligned in space, one common coordinate system. A single table containing the annotation for all samples is preferred. See an example in the cosmx() reader.

Small images should be represented as single-scale images (xarray.DataArray), large images as multiscale images (xarray.DataTree). The scale factors and chunk shape (chunks) should lead to chunks that fit in memory. See an example in visium().

If a specification is not available, a reader has less guarantee to work out-of-the-box. This is, for instance, the case for spatial omics datasets generated with in-house technologies. Even in this case, users may find a reader beneficial: they may still have to adapt the reader for their use cases, but it could provide a good starting point to parse their data. We list these readers under the experimental module. An example of this is the iss() reader for In-Situ Sequencing data.

Each raw data format introduces specific naming schemes. To reduce the risk of typos and maintain an overview of all the names used in a reader, we list all the string constants in the file src/spatialdata_io._constants/_constants.py.

By using the decorator inject_docs, you can include constants in the docstring of reader functions. See an example here.

An effective way to make a specification easier to understand and to improve the code review process is to provide test data.

Our preferred way to test a reader is by using (very) small test datasets (e.g. 100kB-10MB). By being small, we can afford to use the datasets in continuous integration tests that are run via GitHub actions. See here the GitHub workflow that we use to download the test datasets, and here an example of a test using the small datasets.

The small test datasets do not need to represent real data and can be entirely artificial.

If a format specification contains edge cases, we recommend employing a dataset that covers the various edge cases, or using multiple test datasets.

The data should be licensed with a permissive format, e.g. CC BY 4.0 license.

If the dataset is not accessible from the web, we invite you to submit it to the “SpatialData Submissions” Zenodo community to make it available to the public.

Even when a small dataset is not available, we encourage you to produce one. If this is not possible, a public real dataset (with a permissive license) can be used. It is also possible to use both: small test datasets for CI testing, and a real dataset for double-checking real-world usability and performance.

To streamline the usage of datasets, we kindly ask you to provide two scripts via a PR to the spatialdata-sandbox repository (not spatialdata-io): a script to download the data and a script to convert the downloaded data to the SpatialData Zarr format.

Please create a folder in the root directory of spatialdata-sandbox named after your technology. Please include a format version if available. We also add the suffix _io: we use this to distinguish between scripts that reuse spatialdata_io for converting the data to SpatialData Zarr and scripts that parse the data from scratch.

An example is visium_hd_3.1.1_io. Here, download.py fetches Visium HD v3.1.1 data, and to_zarr.py uses spatialdata_io.visium_hd() to parse the data.

A note: spatialdata-sandbox is primarily used by scverse developers and, as the name suggests, we mainly use it as a sandbox for experimenting and for small scripts. We do not have pre-commit installed nor CI set up, so feel free not to worry about the code style.

The download.py script simply downloads the raw data inside the subfolder data and, if it is zipped, unzips it. Example download.py for Visium HD data.

When the data does not follow any specification (for instance, for in-house data), it sometimes also performs some manipulation on the data and, in such cases, stores the result in any convenient way. Example download.py for in-house MERFISH data.

The to_zarr.py script: (1) imports a suitable reader from spatialdata_io; (2) reads the raw data from the folder data to obtain a SpatialData object; (3) saves the object to disk to a new Zarr store called data.zarr; (4) as a consistency check, reads the store back into memory to a new SpatialData object.

There are several reasons to prefer public datasets provided with a permissive license (e.g. 10x public datasets often use the CC BY 4.0 license):

It allows the community to use the download.py script to download the data. An example of data accessible to the public but not easily downloadable is when the data can be downloaded only after completing a questionnaire. With private data, collaborations and community contributions are difficult.

It allows the community to modify (e.g. subset, to make download faster) and rehost the data. This makes it easier to share results and collaborate effectively.

Due to the open-source, collaborative nature of our work, developing readers for private datasets is out of our scope. Therefore, we will not be able to consider private datasets. An exception is when developing a reader for a technology whose launch is scheduled and imminent, and for which the data will soon become public. If you find yourself in this scenario, please reach out to scverse via Zulip via private message, or via email. In such cases, we will ask you to give us access to a private repository where you can upload a download.py and to_zarr.py script working as described above. Alternatively, you can also upload the data privately to the “SpatialData Submissions” Zenodo community, instead of providing a download.py script.

If the download.py and to_zarr.py scripts require Python imports for packages that are not available in an environment where spatialdata is installed, please also provide a requirements.txt file (see for instance a legacy one here), or specify the dependencies in the scripts as inline script metadata (PEP 723).

We encourage testing the reader function and any helper function.

When multiple versions of the raw data format are present, we encourage testing the reader on all of them to ensure backward compatibility. This task is greatly simplified if small test datasets are used for the CI tests. If this is not available, we suggest running the tests locally on multiple versions of the data before the PR is ready for review.

Using spatialdata-plot and/or napari-spatialdata to visualize the data is a quick way to easily spot issues with spatial alignment or table annotations.

We encourage manually checking the visualization of the data. Please refer to the documentation of spatialdata-plot, to its example notebooks, and to the documentation of napari-spatialdata. Please add such scripts to spatialdata-sandbox so that they are reproducible by others.

In napari-spatialdata and spatialdata-plot, we have tests that visually compare programmatic visualizations with reference images. We may consider adding such tests also for spatialdata-io, but for the moment these are not available. We recommend the two following proxy tests:

Proxy test to check that the spatial alignment is correct. This can be achieved by testing that the data extent (i.e. the visual bounds of the data) is correct. The extent can be computed with spatialdata.get_extent(). Here is an example of such a test.

Proxy test to check that the coloring of the spatial entities is correct. This can be achieved by checking that for each element, and for a small set of instance ids (i.e. data indices), and for a few feature columns, the values are correct. Here is an example of such a test.

Note: writing these tests requires some manual work to explore the data. If you find this too time-consuming, we could consider adding some external scripts to create these tests automatically: if you are interested, please reach out to us.

Some technologies make use of auxiliary functions to parse the data. We encourage testing these functions as well. Here is an example of such an auxiliary function for Xenium data and the corresponding test.

Readers are developed to parse raw data from spatial omics technologies. We also provide converters to convert data from/to other general data formats, i.e. data formats that are not specific to a single (or a small set) of spatial omics technologies. An example of this is the legacy AnnData spatial format, used in early versions of squidpy.

Converters are not the primary scope of spatialdata-io, so we will just give some general indications: if you are interested in contributing a converter, please adapt and follow the guidelines as for readers (in particular, link to a specification, provide test data, and write extensive tests). Feedback is welcome: if you find it useful, we can expand this section of the contribution guide.

The readers and converters from spatialdata-io can be invoked via the command line (see the CLI documentation). This Python file defines the CLI: src/spatialdata_io/main.py. Please, if you add or modify a reader or converter, update the CLI accordingly.

In the future, we may consider automatically generating the CLI from the readers and converters, see more here.

Keeping the CLI code up-to-date could be a good task for the GitHub Copilot code agent. We will experiment with this in the future.

To see current open issues and PRs for a particular technology, please filter the issues/PRs by label. Not all the issues have been labeled yet, so additional issues/PRs for a particular technology may be present.

To provide an overview of the open bugs and to help prioritize them, we set up a public (view-only) project board. The project board can also list issues and PRs that are not in the spatialdata-io repository, for instance blockers in spatialdata or problems in downstream libraries that are linked to a bug in spatialdata/spatialdata-io. If you would like to update/edit the board, please reach out to us.

The issues in the project board need to be added manually, so the board may not be complete and we invite you to consult also the issues/PRs list. Due to the redundant nature of the project board, we are still experimenting with it, so please give us feedback if you find it useful or not.

We are aware of some limitations of the current implementation of spatialdata-io.

Certain highly-used technologies, or certain versions for a particular technology, are not supported yet, and we encourage community contributions to help with implementations.

The naming of the arguments of the readers is not fully consistent across technologies. An improvement would be to standardize the naming of the arguments across readers, for instance always using path for the path to the raw data, sample_id for the sample identifier, etc.

For certain use cases, the “pixel” space is more convenient, for others the “physical” space. Thanks to the flexibility of coordinate transformations, one can easily handle the data in both spaces. However, for some technologies, the first coordinate system (i.e. the default one) is the “pixel” space, for others the “physical” space. An improvement would be to standardize this across technologies.

Coordinate transformations are currently only available from elements to coordinate systems. We are working (initially in a separate repository) on a large refactoring of coordinate transformations to allow transformations also between coordinate systems. This will make it easier to work with multiple samples and multiple coordinate systems and simplify the process of dealing with transformations in spatialdata-io readers.

In our README, we list the supported technologies but do not list the supported versions for each technology. An overview table could be helpful.

As a wrap-up, here is a checklist of the main points to consider when contributing a reader.

[ ] Provide a link to the public specification/changelog of the raw data format (if no public specification available yet, reach out to scverse privately (Zulip/email))

Reader implementation

[ ] Implement reader functions in src/spatialdata_io/readers/ (if no formal spec available, place under experimental/)

[ ] Place string constants in src/spatialdata_io/_constants/_constants.py

[ ] Provide (very) small public test dataset(s) (~100kB–10MB, preferred), licensed with a permissive license (e.g. CC BY 4.0)

[ ] Ensure dataset(s) cover edge cases of the format

[ ] In addition to the small dataset(s), consider creating scripts for downloading and converting a real dataset in spatialdata-sandbox:

[ ] download.py (fetch raw data → data/)

[ ] to_zarr.py (convert raw data → data.zarr)

[ ] Include requirements.txt (or add PEP 723 metadata to the scripts) for dependencies not included in spatialdata

[ ] If the data is not available online, upload it to the “SpatialData Submissions” Zenodo community

[ ] We do not support private data, with the exception of data that will soon be made available to the public. In such cases, please reach out to us. Then, please provide a private repo with download.py and to_zarr.py (or upload the data privately to the “SpatialData Submissions” Zenodo community)

[ ] Add test functions for the reader

[ ] Test multiple versions of the raw format if applicable

[ ] Verify visualization/alignment with spatialdata-plot or napari-spatialdata

[ ] Add proxy tests for spatial extent correctness (spatialdata.get_extent())

[ ] Add proxy tests for coloring/annotations of selected elements/features

[ ] Add tests for auxiliary/helper functions if present

[ ] Update CLI in src/spatialdata_io/__main__.py if reader/converter is added/modified

[ ] Consider contributing to the public project board (currently view only, please reach out for edits)

[ ] Provide feedback on this contribution guide to improve it further

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
download.py
```

Example 2 (unknown):
```unknown
spatialdata-io
```

Example 3 (unknown):
```unknown
spatialdata
```

Example 4 (unknown):
```unknown
spatialdata
```

Example 5 (unknown):
```unknown
spatialdata-io
```

Example 6 (unknown):
```unknown
SpatialData
```

Example 7 (unknown):
```unknown
SpatialData
```

Example 8 (python):
```python
from pathlib import Path
from spatialdata import SpatialData

def technology(path: str | Path, ...) -> SpatialData:
    # `sdata` is constructed
    return sdata
```

Example 9 (unknown):
```unknown
src/spatialdata_io/readers/xenium.py
```

Example 10 (unknown):
```unknown
dask_image.imread()
```

Example 11 (unknown):
```unknown
SpatialData
```

Example 12 (unknown):
```unknown
sdata.write()
```

Example 13 (unknown):
```unknown
xarray.DataArray
```

Example 14 (unknown):
```unknown
xarray.DataTree
```

Example 15 (unknown):
```unknown
experimental
```

Example 16 (unknown):
```unknown
inject_docs
```

Example 17 (unknown):
```unknown
spatialdata-sandbox
```

Example 18 (unknown):
```unknown
spatialdata-io
```

Example 19 (unknown):
```unknown
spatialdata-sandbox
```

Example 20 (unknown):
```unknown
spatialdata_io
```

Example 21 (unknown):
```unknown
visium_hd_3.1.1_io
```

Example 22 (unknown):
```unknown
download.py
```

Example 23 (unknown):
```unknown
spatialdata_io.visium_hd()
```

Example 24 (unknown):
```unknown
spatialdata-sandbox
```

Example 25 (unknown):
```unknown
download.py
```

Example 26 (unknown):
```unknown
download.py
```

Example 27 (unknown):
```unknown
download.py
```

Example 28 (unknown):
```unknown
download.py
```

Example 29 (unknown):
```unknown
spatialdata_io
```

Example 30 (unknown):
```unknown
SpatialData
```

Example 31 (unknown):
```unknown
SpatialData
```

Example 32 (unknown):
```unknown
download.py
```

Example 33 (unknown):
```unknown
download.py
```

Example 34 (unknown):
```unknown
download.py
```

Example 35 (unknown):
```unknown
download.py
```

Example 36 (unknown):
```unknown
spatialdata
```

Example 37 (unknown):
```unknown
requirements.txt
```

Example 38 (unknown):
```unknown
spatialdata-plot
```

Example 39 (unknown):
```unknown
napari-spatialdata
```

Example 40 (unknown):
```unknown
spatialdata-plot
```

Example 41 (unknown):
```unknown
napari-spatialdata
```

Example 42 (unknown):
```unknown
spatialdata-sandbox
```

Example 43 (unknown):
```unknown
napari-spatialdata
```

Example 44 (unknown):
```unknown
spatialdata-plot
```

Example 45 (unknown):
```unknown
spatialdata-io
```

Example 46 (unknown):
```unknown
spatialdata.get_extent()
```

Example 47 (unknown):
```unknown
spatialdata-io
```

Example 48 (unknown):
```unknown
spatialdata-io
```

Example 49 (unknown):
```unknown
spatialdata-io
```

Example 50 (unknown):
```unknown
spatialdata
```

Example 51 (unknown):
```unknown
spatialdata
```

Example 52 (unknown):
```unknown
spatialdata-io
```

Example 53 (unknown):
```unknown
spatialdata-io
```

Example 54 (unknown):
```unknown
spatialdata-io
```

Example 55 (unknown):
```unknown
src/spatialdata_io/readers/
```

Example 56 (unknown):
```unknown
experimental/
```

Example 57 (unknown):
```unknown
src/spatialdata_io/_constants/_constants.py
```

Example 58 (unknown):
```unknown
spatialdata-sandbox
```

Example 59 (unknown):
```unknown
download.py
```

Example 60 (unknown):
```unknown
requirements.txt
```

Example 61 (unknown):
```unknown
spatialdata
```

Example 62 (unknown):
```unknown
download.py
```

Example 63 (unknown):
```unknown
spatialdata-plot
```

Example 64 (unknown):
```unknown
napari-spatialdata
```

Example 65 (unknown):
```unknown
spatialdata.get_extent()
```

Example 66 (unknown):
```unknown
src/spatialdata_io/__main__.py
```

Example 67 (unknown):
```unknown
download.py
```

---

## Changelog — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_changelog.html

**Contents:**
- Changelog
- Changelog#

Please refer directly to the Releases section on GitHub, where you can find curated release notes for each release. For developers, please consult the contributing guide, which explains how to keep release notes are up-to-date at each release.

© Copyright 2025, scverse.

---
