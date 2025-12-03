# Spatialdata-Io-Docs-Local - Platforms Commercial

**Pages:** 13

---

## spatialdata_io.merscope — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.merscope.html

**Contents:**
- spatialdata_io.merscope
- Contents
- spatialdata_io.merscope#

Read MERSCOPE data from Vizgen.

This function reads the following files:

'cell_by_gene.csv': Counts file.

'detected_transcripts.csv': Transcript file.

'cell_metadata.csv': Per-cell metadata file.

'cell_boundaries.parquet': Cell polygon boundaries.

mosaic_**_z*.tif images inside the 'images' directory.

path (str | Path) – Path to the region/root directory containing the Merscope files (e.g., detected_transcripts.csv).

vpt_outputs (Path | str | dict[str, Any] | None (default: None)) – Optional arguments to indicate the output of the vizgen-postprocessing-tool (VPT), when used. If a folder path is provided, it looks inside the folder for the following files: 'cell_by_gene.csv' 'cell_metadata.csv' 'cell_boundaries.parquet' If a dictionary, then the following keys should be provided with the desired path: 'cell_by_gene' 'cell_metadata' 'cell_boundaries'

Optional arguments to indicate the output of the vizgen-postprocessing-tool (VPT), when used. If a folder path is provided, it looks inside the folder for the following files:

'cell_boundaries.parquet'

If a dictionary, then the following keys should be provided with the desired path:

z_layers (int | list[int] | None (default: 3)) – Indices of the z-layers to consider. Either one int index, or a list of int indices. If None, then no image is loaded. By default, only the middle layer is considered (that is, layer 3).

region_name (str | None (default: None)) – Name of the region of interest, e.g., 'region_0'. If None then the name of the path directory is used.

slide_name (str | None (default: None)) – Name of the slide/run. If None then the name of the parent directory of path is used (whose name starts with a date).

backend (Optional[Literal['dask_image', 'rioxarray']] (default: None)) – Either "dask_image" or "rioxarray" (the latter uses less RAM, but requires rioxarray to be installed). By default, uses "rioxarray" if and only if the rioxarray library is installed.

transcripts (bool (default: True)) – Whether to read transcripts.

cells_boundaries (bool (default: True)) – Whether to read cell boundaries (polygons).

cells_table (bool (default: True)) – Whether to read cells table.

mosaic_images (bool (default: True)) – Whether to read the mosaic images.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image reader.

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image models.

: spatialdata.SpatialData

: spatialdata.SpatialData

spatialdata_io.mcmicro

spatialdata_io.seqfish

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
'cell_by_gene.csv'
```

Example 2 (unknown):
```unknown
'detected_transcripts.csv'
```

Example 3 (python):
```python
'cell_metadata.csv'
```

Example 4 (unknown):
```unknown
'cell_boundaries.parquet'
```

Example 5 (unknown):
```unknown
mosaic_**_z*.tif
```

Example 6 (unknown):
```unknown
detected_transcripts.csv
```

Example 7 (unknown):
```unknown
'cell_by_gene.csv'
```

Example 8 (python):
```python
'cell_metadata.csv'
```

Example 9 (unknown):
```unknown
'cell_boundaries.parquet'
```

Example 10 (unknown):
```unknown
'cell_by_gene'
```

Example 11 (python):
```python
'cell_metadata'
```

Example 12 (unknown):
```unknown
'cell_boundaries'
```

Example 13 (unknown):
```unknown
'dask_image'
```

Example 14 (unknown):
```unknown
'rioxarray'
```

Example 15 (unknown):
```unknown
"dask_image"
```

Example 16 (unknown):
```unknown
"rioxarray"
```

Example 17 (unknown):
```unknown
"rioxarray"
```

Example 18 (unknown):
```unknown
mappingproxy({})
```

Example 19 (unknown):
```unknown
mappingproxy({})
```

Example 20 (unknown):
```unknown
SpatialData
```

Example 21 (unknown):
```unknown
spatialdata.SpatialData
```

---

## spatialdata_io.merscope — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.merscope.html

**Contents:**
- spatialdata_io.merscope
- Contents
- spatialdata_io.merscope#

Read MERSCOPE data from Vizgen.

This function reads the following files:

'cell_by_gene.csv': Counts file.

'detected_transcripts.csv': Transcript file.

'cell_metadata.csv': Per-cell metadata file.

'cell_boundaries.parquet': Cell polygon boundaries.

mosaic_**_z*.tif images inside the 'images' directory.

path (str | Path) – Path to the region/root directory containing the Merscope files (e.g., detected_transcripts.csv).

vpt_outputs (Path | str | dict[str, Any] | None (default: None)) – Optional arguments to indicate the output of the vizgen-postprocessing-tool (VPT), when used. If a folder path is provided, it looks inside the folder for the following files: 'cell_by_gene.csv' 'cell_metadata.csv' 'cell_boundaries.parquet' If a dictionary, then the following keys should be provided with the desired path: 'cell_by_gene' 'cell_metadata' 'cell_boundaries'

Optional arguments to indicate the output of the vizgen-postprocessing-tool (VPT), when used. If a folder path is provided, it looks inside the folder for the following files:

'cell_boundaries.parquet'

If a dictionary, then the following keys should be provided with the desired path:

z_layers (int | list[int] | None (default: 3)) – Indices of the z-layers to consider. Either one int index, or a list of int indices. If None, then no image is loaded. By default, only the middle layer is considered (that is, layer 3).

region_name (str | None (default: None)) – Name of the region of interest, e.g., 'region_0'. If None then the name of the path directory is used.

slide_name (str | None (default: None)) – Name of the slide/run. If None then the name of the parent directory of path is used (whose name starts with a date).

backend (Optional[Literal['dask_image', 'rioxarray']] (default: None)) – Either "dask_image" or "rioxarray" (the latter uses less RAM, but requires rioxarray to be installed). By default, uses "rioxarray" if and only if the rioxarray library is installed.

transcripts (bool (default: True)) – Whether to read transcripts.

cells_boundaries (bool (default: True)) – Whether to read cell boundaries (polygons).

cells_table (bool (default: True)) – Whether to read cells table.

mosaic_images (bool (default: True)) – Whether to read the mosaic images.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image reader.

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image models.

: spatialdata.SpatialData

: spatialdata.SpatialData

spatialdata_io.mcmicro

spatialdata_io.seqfish

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
'cell_by_gene.csv'
```

Example 2 (unknown):
```unknown
'detected_transcripts.csv'
```

Example 3 (python):
```python
'cell_metadata.csv'
```

Example 4 (unknown):
```unknown
'cell_boundaries.parquet'
```

Example 5 (unknown):
```unknown
mosaic_**_z*.tif
```

Example 6 (unknown):
```unknown
detected_transcripts.csv
```

Example 7 (unknown):
```unknown
'cell_by_gene.csv'
```

Example 8 (python):
```python
'cell_metadata.csv'
```

Example 9 (unknown):
```unknown
'cell_boundaries.parquet'
```

Example 10 (unknown):
```unknown
'cell_by_gene'
```

Example 11 (python):
```python
'cell_metadata'
```

Example 12 (unknown):
```unknown
'cell_boundaries'
```

Example 13 (unknown):
```unknown
'dask_image'
```

Example 14 (unknown):
```unknown
'rioxarray'
```

Example 15 (unknown):
```unknown
"dask_image"
```

Example 16 (unknown):
```unknown
"rioxarray"
```

Example 17 (unknown):
```unknown
"rioxarray"
```

Example 18 (unknown):
```unknown
mappingproxy({})
```

Example 19 (unknown):
```unknown
mappingproxy({})
```

Example 20 (unknown):
```unknown
SpatialData
```

Example 21 (unknown):
```unknown
spatialdata.SpatialData
```

---

## spatialdata_io.stereoseq — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.stereoseq.html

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

**URL:** http://127.0.0.1:9180/projects_io_en_stable_index.html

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

## spatialdata_io.curio — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.curio.html

**Contents:**
- spatialdata_io.curio
- Contents
- spatialdata_io.curio#

Read Curio formatted dataset.

This function reads the following files:

<dataset_id>_`'anndata.h5ad'`: Counts and metadata file.

<dataset_id>_`'cluster_assignment.txt'`: Cluster assignment file.

<dataset_id>_`'Metrics.csv'`: Metrics file.

<dataset_id>_`'variable_features_clusters.txt'`: Variable features clusters file.

<dataset_id>_`'variable_features_spatial_moransi.txt'`: Variable features Moran’s I file.

<dataset_id> is automatically inferred from the path.

path (str | Path) – Path to the directory containing the data.

: spatialdata.SpatialData

: spatialdata.SpatialData

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
<dataset_id>_`'anndata.h5ad'`
```

Example 2 (unknown):
```unknown
<dataset_id>_`'cluster_assignment.txt'`
```

Example 3 (unknown):
```unknown
<dataset_id>_`'Metrics.csv'`
```

Example 4 (unknown):
```unknown
<dataset_id>_`'variable_features_clusters.txt'`
```

Example 5 (unknown):
```unknown
<dataset_id>_`'variable_features_spatial_moransi.txt'`
```

Example 6 (unknown):
```unknown
SpatialData
```

Example 7 (unknown):
```unknown
spatialdata.SpatialData
```

---

## spatialdata_io.curio — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.curio.html

**Contents:**
- spatialdata_io.curio
- Contents
- spatialdata_io.curio#

Read Curio formatted dataset.

This function reads the following files:

<dataset_id>_`'anndata.h5ad'`: Counts and metadata file.

<dataset_id>_`'cluster_assignment.txt'`: Cluster assignment file.

<dataset_id>_`'Metrics.csv'`: Metrics file.

<dataset_id>_`'variable_features_clusters.txt'`: Variable features clusters file.

<dataset_id>_`'variable_features_spatial_moransi.txt'`: Variable features Moran’s I file.

<dataset_id> is automatically inferred from the path.

path (str | Path) – Path to the directory containing the data.

: spatialdata.SpatialData

: spatialdata.SpatialData

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
<dataset_id>_`'anndata.h5ad'`
```

Example 2 (unknown):
```unknown
<dataset_id>_`'cluster_assignment.txt'`
```

Example 3 (unknown):
```unknown
<dataset_id>_`'Metrics.csv'`
```

Example 4 (unknown):
```unknown
<dataset_id>_`'variable_features_clusters.txt'`
```

Example 5 (unknown):
```unknown
<dataset_id>_`'variable_features_spatial_moransi.txt'`
```

Example 6 (unknown):
```unknown
SpatialData
```

Example 7 (unknown):
```unknown
spatialdata.SpatialData
```

---

## spatialdata_io.cosmx — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.cosmx.html

**Contents:**
- spatialdata_io.cosmx
- Contents
- spatialdata_io.cosmx#

Read Cosmx Nanostring data.

This function reads the following files:

<dataset_id>_`'exprMat_file.csv'`: Counts matrix.

<dataset_id>_`'metadata_file.csv'`: Metadata file.

<dataset_id>_`'fov_positions_file.csv'`: Field of view file.

'CellComposite': Directory containing the images.

'CellLabels': Directory containing the labels.

Nanostring Spatial Molecular Imager.

path (str | Path) – Path to the root directory containing Nanostring files.

dataset_id (str | None (default: None)) – Name of the dataset.

transcripts (bool (default: True)) – Whether to also read in transcripts information.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to dask_image.imread.imread().

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to spatialdata.models.Image2DModel.

: spatialdata.SpatialData

: spatialdata.SpatialData

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
<dataset_id>_`'exprMat_file.csv'`
```

Example 2 (python):
```python
<dataset_id>_`'metadata_file.csv'`
```

Example 3 (unknown):
```unknown
<dataset_id>_`'fov_positions_file.csv'`
```

Example 4 (unknown):
```unknown
'CellComposite'
```

Example 5 (unknown):
```unknown
'CellLabels'
```

Example 6 (unknown):
```unknown
mappingproxy({})
```

Example 7 (unknown):
```unknown
dask_image.imread.imread()
```

Example 8 (unknown):
```unknown
mappingproxy({})
```

Example 9 (unknown):
```unknown
spatialdata.models.Image2DModel
```

Example 10 (unknown):
```unknown
SpatialData
```

Example 11 (unknown):
```unknown
spatialdata.SpatialData
```

---

## spatialdata_io.dbit — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.dbit.html

**Contents:**
- spatialdata_io.dbit
- Contents
- spatialdata_io.dbit#

Read DBiT experiment data (Deterministic Barcoding in Tissue).

This function reads the following files:

'.h5ad' : Counts matrix.

'barcode_list' : Barcode file.

'tissue_lowres_image.png' : Histological image | Optional.

High-Spatial-Resolution Multi-Omics Sequencing via Deterministic Barcoding in Tissue.

path (str | Path | None (default: None)) – Path to the directory containing the data.

anndata_path (str | None (default: None)) – path to the counts and metadata file.

barcode_position (str | None (default: None)) – path to the barcode coordinates file.

dataset_id (str | None (default: None)) – Dataset identifier to name the constructed SpatialData elements. If not given, filename is used as dataset_id

image_path (str | None (default: None)) – path to the low resolution image. It expect the image to be correctly cropped and transformed.

border (bool (default: True)) – Value passed internally to _xy2edges() If True, the square is shrinked toward its center, leaving an empty border.

border_scale (float (default: 1)) – Value passed internally to _xy2edges() The factor by which the border is scaled. The default is 1. It corresponds to a border length of (0.125 * length of the square’s edge)

: spatialdata.SpatialData.

: spatialdata.SpatialData.

spatialdata_io.experimental.iss

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
'barcode_list'
```

Example 2 (unknown):
```unknown
'tissue_lowres_image.png'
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
spatialdata.SpatialData
```

---

## spatialdata_io.cosmx — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.cosmx.html

**Contents:**
- spatialdata_io.cosmx
- Contents
- spatialdata_io.cosmx#

Read Cosmx Nanostring data.

This function reads the following files:

<dataset_id>_`'exprMat_file.csv'`: Counts matrix.

<dataset_id>_`'metadata_file.csv'`: Metadata file.

<dataset_id>_`'fov_positions_file.csv'`: Field of view file.

'CellComposite': Directory containing the images.

'CellLabels': Directory containing the labels.

Nanostring Spatial Molecular Imager.

path (str | Path) – Path to the root directory containing Nanostring files.

dataset_id (str | None (default: None)) – Name of the dataset.

transcripts (bool (default: True)) – Whether to also read in transcripts information.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to dask_image.imread.imread().

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to spatialdata.models.Image2DModel.

: spatialdata.SpatialData

: spatialdata.SpatialData

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
<dataset_id>_`'exprMat_file.csv'`
```

Example 2 (python):
```python
<dataset_id>_`'metadata_file.csv'`
```

Example 3 (unknown):
```unknown
<dataset_id>_`'fov_positions_file.csv'`
```

Example 4 (unknown):
```unknown
'CellComposite'
```

Example 5 (unknown):
```unknown
'CellLabels'
```

Example 6 (unknown):
```unknown
mappingproxy({})
```

Example 7 (unknown):
```unknown
dask_image.imread.imread()
```

Example 8 (unknown):
```unknown
mappingproxy({})
```

Example 9 (unknown):
```unknown
spatialdata.models.Image2DModel
```

Example 10 (unknown):
```unknown
SpatialData
```

Example 11 (unknown):
```unknown
spatialdata.SpatialData
```

---

## spatialdata_io.stereoseq — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.stereoseq.html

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

**URL:** http://127.0.0.1:9180/projects_io_en_latest_index.html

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

We encourage contributions from the community and from developers of spatial technologies. Please see the “How to Contribute” section below.

This package contains reader functions to load common spatial omics formats into SpatialData. Currently, we provide support for:

10x Genomics Visium HD®

Akoya PhenoCycler® (formerly CODEX®)

MCMICRO (output data)

Spatial Genomics GenePS® (seqFISH)

Steinbock (output data)

Vizgen MERSCOPE® (MERFISH)

MACSima® (MACS® iQ View output)

Note: all mentioned technologies are registered trademarks of their respective companies.

Please refer to the list of open Pull Requests for readers that are currently being developed.

Contributions for addressing the below limitations are very welcomed.

Only Stereo-seq 7.x is supported, 8.x is not currently supported. https://github.com/scverse/spatialdata-io/issues/161

Open a GitHub Issue: Start by opening a new issue or commenting on an existing one in the repository. Clearly describe the problem and your proposed changes to avoid overlapping efforts with others.

Submit a Pull Request (PR): Once the issue is discussed, submit a PR to the spatialdata-io repository. If you are contributing a new reader, or extending the reader for a new versions of a technologies, please consult our contribution guide, which describes the steps to ensure that the pull request can be tested on suitable example data and reviewed efficiently.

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

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
spatialdata-io
```

Example 2 (unknown):
```unknown
spatialdata-io
```

Example 3 (unknown):
```unknown
pip install spatialdata-io
```

Example 4 (unknown):
```unknown
pip install git+https://github.com/scverse/spatialdata-io.git@main
```

Example 5 (unknown):
```unknown
SpatialData
```

Example 6 (unknown):
```unknown
spatialdata-io
```

Example 7 (python):
```python
from spatialdata_io import xenium
from spatialdata import read_zarr

sdata = xenium("raw_data")
sdata.write("data.zarr")
sdata = read_zarr("sdata.zarr")
```

---

## spatialdata-io: convenient readers for loading common formats into SpatialData — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/index.html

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

We encourage contributions from the community and from developers of spatial technologies. Please see the “How to Contribute” section below.

This package contains reader functions to load common spatial omics formats into SpatialData. Currently, we provide support for:

10x Genomics Visium HD®

Akoya PhenoCycler® (formerly CODEX®)

MCMICRO (output data)

Spatial Genomics GenePS® (seqFISH)

Steinbock (output data)

Vizgen MERSCOPE® (MERFISH)

MACSima® (MACS® iQ View output)

Note: all mentioned technologies are registered trademarks of their respective companies.

Please refer to the list of open Pull Requests for readers that are currently being developed.

Contributions for addressing the below limitations are very welcomed.

Only Stereo-seq 7.x is supported, 8.x is not currently supported. https://github.com/scverse/spatialdata-io/issues/161

Open a GitHub Issue: Start by opening a new issue or commenting on an existing one in the repository. Clearly describe the problem and your proposed changes to avoid overlapping efforts with others.

Submit a Pull Request (PR): Once the issue is discussed, submit a PR to the spatialdata-io repository. If you are contributing a new reader, or extending the reader for a new versions of a technologies, please consult our contribution guide, which describes the steps to ensure that the pull request can be tested on suitable example data and reviewed efficiently.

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

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
spatialdata-io
```

Example 2 (unknown):
```unknown
spatialdata-io
```

Example 3 (unknown):
```unknown
pip install spatialdata-io
```

Example 4 (unknown):
```unknown
pip install git+https://github.com/scverse/spatialdata-io.git@main
```

Example 5 (unknown):
```unknown
SpatialData
```

Example 6 (unknown):
```unknown
spatialdata-io
```

Example 7 (python):
```python
from spatialdata_io import xenium
from spatialdata import read_zarr

sdata = xenium("raw_data")
sdata.write("data.zarr")
sdata = read_zarr("sdata.zarr")
```

---

## spatialdata_io.dbit — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.dbit.html

**Contents:**
- spatialdata_io.dbit
- Contents
- spatialdata_io.dbit#

Read DBiT experiment data (Deterministic Barcoding in Tissue).

This function reads the following files:

'.h5ad' : Counts matrix.

'barcode_list' : Barcode file.

'tissue_lowres_image.png' : Histological image | Optional.

High-Spatial-Resolution Multi-Omics Sequencing via Deterministic Barcoding in Tissue.

path (str | Path | None (default: None)) – Path to the directory containing the data.

anndata_path (str | None (default: None)) – path to the counts and metadata file.

barcode_position (str | None (default: None)) – path to the barcode coordinates file.

dataset_id (str | None (default: None)) – Dataset identifier to name the constructed SpatialData elements. If not given, filename is used as dataset_id

image_path (str | None (default: None)) – path to the low resolution image. It expect the image to be correctly cropped and transformed.

border (bool (default: True)) – Value passed internally to _xy2edges() If True, the square is shrinked toward its center, leaving an empty border.

border_scale (float (default: 1)) – Value passed internally to _xy2edges() The factor by which the border is scaled. The default is 1. It corresponds to a border length of (0.125 * length of the square’s edge)

: spatialdata.SpatialData.

: spatialdata.SpatialData.

spatialdata_io.experimental.iss

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
'barcode_list'
```

Example 2 (unknown):
```unknown
'tissue_lowres_image.png'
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
spatialdata.SpatialData
```

---
