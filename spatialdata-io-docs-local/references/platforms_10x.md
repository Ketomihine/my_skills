# Spatialdata-Io-Docs-Local - Platforms 10X

**Pages:** 10

---

## spatialdata_io.visium — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.visium.html

**Contents:**
- spatialdata_io.visium
- Contents
- spatialdata_io.visium#

Read 10x Genomics Visium formatted dataset.

This function reads the following files:

(<dataset_id>_)`'filtered_feature_bc_matrix.h5'`: Counts and metadata file.

'spatial/tissue_hires_image.png': High resolution image.

'spatial/tissue_lowres_image.png': Low resolution image.

'scalefactors_json.json': Scalefactors file.

Spots positions file.

fullres_image_file: large microscopy image used as input for space ranger.

path (str | Path) – Path to the directory containing the data.

dataset_id (str | None (default: None)) – Dataset identifier to name the constructed SpatialData elements. The reader will try to infer it from the counts_file filen name (which defaults to 'filtered_feature_bc_matrix.h5') file name. If the file name does not contain the dataset id, it needs to be provided.

counts_file (str (default: 'filtered_feature_bc_matrix.h5')) – Name of the counts file, defaults to 'filtered_feature_bc_matrix.h5'; a common alternative is 'raw_feature_bc_matrix.h5'. Also, use when the file names are not following the standard SpaceRanger conventions.

fullres_image_file (str | Path | None (default: None)) – Path to the full-resolution image.

tissue_positions_file (str | Path | None (default: None)) – Path to the tissue positions file.

scalefactors_file (str | Path | None (default: None)) – Path to the scalefactors file.

var_names_make_unique (bool (default: True)) – If True, call .var_names_make_unique() on each AnnData table.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to dask_image.imread.imread().

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to spatialdata.models.Image2DModel.

: spatialdata.SpatialData

: spatialdata.SpatialData

spatialdata_io.stereoseq

spatialdata_io.visium_hd

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
(<dataset_id>_)`'filtered_feature_bc_matrix.h5'`
```

Example 2 (unknown):
```unknown
'spatial/tissue_hires_image.png'
```

Example 3 (unknown):
```unknown
'spatial/tissue_lowres_image.png'
```

Example 4 (unknown):
```unknown
'scalefactors_json.json'
```

Example 5 (unknown):
```unknown
'tissue_positions_list.csv'
```

Example 6 (unknown):
```unknown
'tissue_positions.csv'
```

Example 7 (unknown):
```unknown
fullres_image_file
```

Example 8 (unknown):
```unknown
SpatialData
```

Example 9 (unknown):
```unknown
'filtered_feature_bc_matrix.h5'
```

Example 10 (unknown):
```unknown
'filtered_feature_bc_matrix.h5'
```

Example 11 (unknown):
```unknown
'filtered_feature_bc_matrix.h5'
```

Example 12 (unknown):
```unknown
'raw_feature_bc_matrix.h5'
```

Example 13 (unknown):
```unknown
.var_names_make_unique()
```

Example 14 (unknown):
```unknown
mappingproxy({})
```

Example 15 (unknown):
```unknown
dask_image.imread.imread()
```

Example 16 (unknown):
```unknown
mappingproxy({})
```

Example 17 (unknown):
```unknown
spatialdata.models.Image2DModel
```

Example 18 (unknown):
```unknown
SpatialData
```

Example 19 (unknown):
```unknown
spatialdata.SpatialData
```

---

## spatialdata_io.xenium_aligned_image — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.xenium_aligned_image.html

**Contents:**
- spatialdata_io.xenium_aligned_image
- Contents
- spatialdata_io.xenium_aligned_image#

Read an image aligned to a Xenium dataset, with an optional alignment file.

image_path (str | Path) – Path to the image.

alignment_file (str | Path | None) – Path to the alignment file, if not passed it is assumed that the image is aligned.

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image models.

dims (tuple[str, ...] | None (default: None)) – Dimensions of the image (tuple of axes names); valid strings are “c”, “x” and “y”. If not passed, the function will try to infer the dimensions from the image shape. Please use this argument when the default behavior fails. Example: for an image with shape (1, y, 1, x, 3), use dims=(“anystring”, “y”, “dummy”, “x”, “c”). Values that are not “c”, “x” or “y” are considered dummy dimensions and will be squeezed (the data must have len 1 for those axes).

rgba (bool (default: False)) – Interprets the c channel as RGBA, by setting the channel names to r, g, b (a). When c_coords is not None, this argument is ignored.

c_coords (list[str] | None (default: None)) – Channel names for the image. By default, the function will try to infer the channel names from the image shape and name (by detecting if the name suggests that the image is a H&E image). Example: for an RGB image with shape (3, y, x), use c_coords=[“r”, “g”, “b”].

: The single-scale or multi-scale aligned image element.

: The single-scale or multi-scale aligned image element.

spatialdata_io.experimental.to_legacy_anndata

spatialdata_io.xenium_explorer_selection

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
xenium_aligned_image()
```

Example 2 (unknown):
```unknown
mappingproxy({})
```

Example 3 (unknown):
```unknown
xenium_aligned_image()
```

---

## spatialdata_io.visium_hd — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.visium_hd.html

**Contents:**
- spatialdata_io.visium_hd
- Contents
- spatialdata_io.visium_hd#

Read 10x Genomics Visium HD formatted dataset.

path (str | Path) – Path to directory containing the 10x Genomics Visium HD output.

dataset_id (str | None (default: None)) – Unique identifier of the dataset, used to name the elements of the SpatialData object. If None, it tries toinfer it from the file name of the feature slice file.

infer it from the file name of the feature slice file.

filtered_counts_file (bool (default: True)) – It sets the value of counts_file to 'filtered_feature_bc_matrix.h5' (when True) or to 'raw_feature_bc_matrix.h5' (when False).

bin_size (int | list[int] | None (default: None)) – When specified, load the data of a specific bin size, or a list of bin sizes. By default, it loads all the available bin sizes.

bins_as_squares (bool (default: True)) – If True, the bins are represented as squares. If False, the bins are represented as circles. For a correct visualization one should use squares.

annotate_table_by_labels (bool (default: False)) – If True, the tables will annotate labels layers representing the bins, if False, the tables will annotate shapes layer.

fullres_image_file (str | Path | None (default: None)) – Path to the full-resolution image. By default the image is searched in the 'microscope_image' directory.

load_all_images (bool (default: False)) – If False, load only the full resolution, high resolution and low resolution images. If True, also the following images: 'cytassist_image.tiff'.

var_names_make_unique (bool (default: True)) – If True, call .var_names_make_unique() on each AnnData table.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments for imageio.imread().

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments for spatialdata.models.Image2DModel.

anndata_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments for anndata.io.read_h5ad().

: SpatialData object for the Visium HD data.

: SpatialData object for the Visium HD data.

spatialdata_io.visium

spatialdata_io.xenium

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
visium_hd()
```

Example 2 (unknown):
```unknown
SpatialData
```

Example 3 (unknown):
```unknown
counts_file
```

Example 4 (unknown):
```unknown
'filtered_feature_bc_matrix.h5'
```

Example 5 (unknown):
```unknown
'raw_feature_bc_matrix.h5'
```

Example 6 (unknown):
```unknown
'microscope_image'
```

Example 7 (unknown):
```unknown
'cytassist_image.tiff'
```

Example 8 (unknown):
```unknown
.var_names_make_unique()
```

Example 9 (unknown):
```unknown
mappingproxy({})
```

Example 10 (unknown):
```unknown
imageio.imread()
```

Example 11 (unknown):
```unknown
mappingproxy({})
```

Example 12 (unknown):
```unknown
spatialdata.models.Image2DModel
```

Example 13 (unknown):
```unknown
mappingproxy({})
```

Example 14 (unknown):
```unknown
anndata.io.read_h5ad()
```

Example 15 (unknown):
```unknown
SpatialData
```

Example 16 (unknown):
```unknown
visium_hd()
```

---

## spatialdata_io.visium_hd — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.visium_hd.html

**Contents:**
- spatialdata_io.visium_hd
- Contents
- spatialdata_io.visium_hd#

Read 10x Genomics Visium HD formatted dataset.

path (str | Path) – Path to directory containing the 10x Genomics Visium HD output.

dataset_id (str | None (default: None)) – Unique identifier of the dataset, used to name the elements of the SpatialData object. If None, it tries toinfer it from the file name of the feature slice file.

infer it from the file name of the feature slice file.

filtered_counts_file (bool (default: True)) – It sets the value of counts_file to 'filtered_feature_bc_matrix.h5' (when True) or to 'raw_feature_bc_matrix.h5' (when False).

bin_size (int | list[int] | None (default: None)) – When specified, load the data of a specific bin size, or a list of bin sizes. By default, it loads all the available bin sizes.

bins_as_squares (bool (default: True)) – If True, the bins are represented as squares. If False, the bins are represented as circles. For a correct visualization one should use squares.

annotate_table_by_labels (bool (default: False)) – If True, the tables will annotate labels layers representing the bins, if False, the tables will annotate shapes layer.

fullres_image_file (str | Path | None (default: None)) – Path to the full-resolution image. By default the image is searched in the 'microscope_image' directory.

load_all_images (bool (default: False)) – If False, load only the full resolution, high resolution and low resolution images. If True, also the following images: 'cytassist_image.tiff'.

var_names_make_unique (bool (default: True)) – If True, call .var_names_make_unique() on each AnnData table.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments for imageio.imread().

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments for spatialdata.models.Image2DModel.

anndata_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments for anndata.io.read_h5ad().

: SpatialData object for the Visium HD data.

: SpatialData object for the Visium HD data.

spatialdata_io.visium

spatialdata_io.xenium

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
visium_hd()
```

Example 2 (unknown):
```unknown
SpatialData
```

Example 3 (unknown):
```unknown
counts_file
```

Example 4 (unknown):
```unknown
'filtered_feature_bc_matrix.h5'
```

Example 5 (unknown):
```unknown
'raw_feature_bc_matrix.h5'
```

Example 6 (unknown):
```unknown
'microscope_image'
```

Example 7 (unknown):
```unknown
'cytassist_image.tiff'
```

Example 8 (unknown):
```unknown
.var_names_make_unique()
```

Example 9 (unknown):
```unknown
mappingproxy({})
```

Example 10 (unknown):
```unknown
imageio.imread()
```

Example 11 (unknown):
```unknown
mappingproxy({})
```

Example 12 (unknown):
```unknown
spatialdata.models.Image2DModel
```

Example 13 (unknown):
```unknown
mappingproxy({})
```

Example 14 (unknown):
```unknown
anndata.io.read_h5ad()
```

Example 15 (unknown):
```unknown
SpatialData
```

Example 16 (unknown):
```unknown
visium_hd()
```

---

## spatialdata_io.xenium_explorer_selection — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.xenium_explorer_selection.html

**Contents:**
- spatialdata_io.xenium_explorer_selection
- Contents
- spatialdata_io.xenium_explorer_selection#

Read the coordinates of a selection .csv file exported from the Xenium Explorer.

This file can be generated by the “Freehand Selection” or the “Rectangular Selection”. The output Polygon can be used for a polygon query on the pixel coordinate system (by default, this is the "global" coordinate system for Xenium data). If spatialdata_xenium_explorer was used, the pixel_size argument must be set to the one used during conversion with spatialdata_xenium_explorer.

In case multiple polygons were selected on the Explorer and exported into a single file, it will return a list of polygons.

path (str | Path) – Path to the .csv file containing the selection coordinates

pixel_size (float (default: 0.2125)) – Size of a pixel in microns. By default, the Xenium pixel size is used.

return_list (bool (default: False)) – If True, returns a list of Polygon even if only one polygon was selected

Polygon | list[Polygon]

: shapely.geometry.polygon.Polygon

: shapely.geometry.polygon.Polygon

spatialdata_io.xenium_aligned_image

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
xenium_explorer_selection()
```

Example 2 (unknown):
```unknown
spatialdata_xenium_explorer
```

Example 3 (unknown):
```unknown
shapely.geometry.polygon.Polygon
```

Example 4 (unknown):
```unknown
xenium_explorer_selection()
```

---

## spatialdata_io.xenium_explorer_selection — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.xenium_explorer_selection.html

**Contents:**
- spatialdata_io.xenium_explorer_selection
- Contents
- spatialdata_io.xenium_explorer_selection#

Read the coordinates of a selection .csv file exported from the Xenium Explorer.

This file can be generated by the “Freehand Selection” or the “Rectangular Selection”. The output Polygon can be used for a polygon query on the pixel coordinate system (by default, this is the "global" coordinate system for Xenium data). If spatialdata_xenium_explorer was used, the pixel_size argument must be set to the one used during conversion with spatialdata_xenium_explorer.

In case multiple polygons were selected on the Explorer and exported into a single file, it will return a list of polygons.

path (str | Path) – Path to the .csv file containing the selection coordinates

pixel_size (float (default: 0.2125)) – Size of a pixel in microns. By default, the Xenium pixel size is used.

return_list (bool (default: False)) – If True, returns a list of Polygon even if only one polygon was selected

Polygon | list[Polygon]

: shapely.geometry.polygon.Polygon

: shapely.geometry.polygon.Polygon

spatialdata_io.xenium_aligned_image

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
xenium_explorer_selection()
```

Example 2 (unknown):
```unknown
spatialdata_xenium_explorer
```

Example 3 (unknown):
```unknown
shapely.geometry.polygon.Polygon
```

Example 4 (unknown):
```unknown
xenium_explorer_selection()
```

---

## spatialdata_io.xenium — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.xenium.html

**Contents:**
- spatialdata_io.xenium
- Contents
- spatialdata_io.xenium#

Read a 10x Genomics Xenium dataset into a SpatialData object.

This function reads the following files:

'experiment.xenium': File containing specifications.

'nucleus_boundaries.parquet': Polygons of nucleus boundaries.

'cell_boundaries.parquet': Polygons of cell boundaries.

'transcripts.parquet': File containing transcripts.

'cell_feature_matrix.h5': File containing cell feature matrix.

'cells.parquet': File containing cell metadata.

'morphology_mip.ome.tif': File containing morphology mip.

'morphology_focus.ome.tif': File containing morphology focus.

10x Genomics Xenium file format.

Release notes for the Xenium format.

path (str | Path) – Path to the dataset.

cells_boundaries (bool (default: True)) – Whether to read cell boundaries (polygons).

nucleus_boundaries (bool (default: True)) – Whether to read nucleus boundaries (polygons).

cells_as_circles (bool | None (default: None)) – Whether to read cells also as circles (the center and the radius of each circle is computed from the corresponding labels cell).

cells_labels (bool (default: True)) – Whether to read cell labels (raster). The polygonal version of the cell labels are simplified for visualization purposes, and using the raster version is recommended for analysis.

nucleus_labels (bool (default: True)) – Whether to read nucleus labels (raster). The polygonal version of the nucleus labels are simplified for visualization purposes, and using the raster version is recommended for analysis.

transcripts (bool (default: True)) – Whether to read transcripts.

morphology_mip (bool (default: True)) – Whether to read the morphology mip image (available in versions < 2.0.0).

morphology_focus (bool (default: True)) – Whether to read the morphology focus image.

aligned_images (bool (default: True)) – Whether to also parse, when available, additional H&E or IF aligned images. For more control over the aligned images being read, in particular, to specify the axes of the aligned images, please set this parameter to False and use the xenium_aligned_image function directly.

cells_table (bool (default: True)) – Whether to read the cell annotations in the AnnData table.

n_jobs (int (default: 1)) – Number of jobs to use for parallel processing.

gex_only (bool (default: True)) – Whether to load only the “Gene Expression” feature type.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image reader.

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image models.

labels_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the labels models.

: spatialdata.SpatialData

: spatialdata.SpatialData

Old versions. Until spatialdata-io v0.1.3post0: previously, cells_as_circles was True by default; the table was associated to the circles when cells_as_circles was True, and the table was associated to the polygons when cells_as_circles was False; the radii of the circles were computed form the nuclei instead of the cells.

Performance. You can improve visualization performance (at the cost of accuracy) by setting cells_as_circles to True.

This code shows how to change the annotation target of the table from the cell circles to the cell labels. >>> from spatialdata_io import xenium >>> sdata = xenium(“path/to/raw/data”, cells_as_circles=True) >>> sdata[“table”].obs[“region”] = “cell_labels” >>> sdata.set_table_annotates_spatialelement( … table_name=”table”, region=”cell_labels”, region_key=”region”, instance_key=”cell_labels” … ) >>> sdata.write(“path/to/data.zarr”)

spatialdata_io.visium_hd

spatialdata_io.generic

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
'experiment.xenium'
```

Example 2 (unknown):
```unknown
'nucleus_boundaries.parquet'
```

Example 3 (unknown):
```unknown
'cell_boundaries.parquet'
```

Example 4 (unknown):
```unknown
'transcripts.parquet'
```

Example 5 (unknown):
```unknown
'cell_feature_matrix.h5'
```

Example 6 (unknown):
```unknown
'cells.parquet'
```

Example 7 (unknown):
```unknown
'morphology_mip.ome.tif'
```

Example 8 (unknown):
```unknown
'morphology_focus.ome.tif'
```

Example 9 (unknown):
```unknown
xenium_aligned_image
```

Example 10 (unknown):
```unknown
mappingproxy({})
```

Example 11 (unknown):
```unknown
mappingproxy({})
```

Example 12 (unknown):
```unknown
mappingproxy({})
```

Example 13 (unknown):
```unknown
SpatialData
```

Example 14 (unknown):
```unknown
spatialdata.SpatialData
```

Example 15 (unknown):
```unknown
cells_as_circles
```

Example 16 (unknown):
```unknown
cells_as_circles
```

Example 17 (unknown):
```unknown
cells_as_circles
```

Example 18 (unknown):
```unknown
cells_as_circles
```

---

## spatialdata_io.visium — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.visium.html

**Contents:**
- spatialdata_io.visium
- Contents
- spatialdata_io.visium#

Read 10x Genomics Visium formatted dataset.

This function reads the following files:

(<dataset_id>_)`'filtered_feature_bc_matrix.h5'`: Counts and metadata file.

'spatial/tissue_hires_image.png': High resolution image.

'spatial/tissue_lowres_image.png': Low resolution image.

'scalefactors_json.json': Scalefactors file.

Spots positions file.

fullres_image_file: large microscopy image used as input for space ranger.

path (str | Path) – Path to the directory containing the data.

dataset_id (str | None (default: None)) – Dataset identifier to name the constructed SpatialData elements. The reader will try to infer it from the counts_file filen name (which defaults to 'filtered_feature_bc_matrix.h5') file name. If the file name does not contain the dataset id, it needs to be provided.

counts_file (str (default: 'filtered_feature_bc_matrix.h5')) – Name of the counts file, defaults to 'filtered_feature_bc_matrix.h5'; a common alternative is 'raw_feature_bc_matrix.h5'. Also, use when the file names are not following the standard SpaceRanger conventions.

fullres_image_file (str | Path | None (default: None)) – Path to the full-resolution image.

tissue_positions_file (str | Path | None (default: None)) – Path to the tissue positions file.

scalefactors_file (str | Path | None (default: None)) – Path to the scalefactors file.

var_names_make_unique (bool (default: True)) – If True, call .var_names_make_unique() on each AnnData table.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to dask_image.imread.imread().

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to spatialdata.models.Image2DModel.

: spatialdata.SpatialData

: spatialdata.SpatialData

spatialdata_io.stereoseq

spatialdata_io.visium_hd

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
(<dataset_id>_)`'filtered_feature_bc_matrix.h5'`
```

Example 2 (unknown):
```unknown
'spatial/tissue_hires_image.png'
```

Example 3 (unknown):
```unknown
'spatial/tissue_lowres_image.png'
```

Example 4 (unknown):
```unknown
'scalefactors_json.json'
```

Example 5 (unknown):
```unknown
'tissue_positions_list.csv'
```

Example 6 (unknown):
```unknown
'tissue_positions.csv'
```

Example 7 (unknown):
```unknown
fullres_image_file
```

Example 8 (unknown):
```unknown
SpatialData
```

Example 9 (unknown):
```unknown
'filtered_feature_bc_matrix.h5'
```

Example 10 (unknown):
```unknown
'filtered_feature_bc_matrix.h5'
```

Example 11 (unknown):
```unknown
'filtered_feature_bc_matrix.h5'
```

Example 12 (unknown):
```unknown
'raw_feature_bc_matrix.h5'
```

Example 13 (unknown):
```unknown
.var_names_make_unique()
```

Example 14 (unknown):
```unknown
mappingproxy({})
```

Example 15 (unknown):
```unknown
dask_image.imread.imread()
```

Example 16 (unknown):
```unknown
mappingproxy({})
```

Example 17 (unknown):
```unknown
spatialdata.models.Image2DModel
```

Example 18 (unknown):
```unknown
SpatialData
```

Example 19 (unknown):
```unknown
spatialdata.SpatialData
```

---

## spatialdata_io.xenium_aligned_image — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.xenium_aligned_image.html

**Contents:**
- spatialdata_io.xenium_aligned_image
- Contents
- spatialdata_io.xenium_aligned_image#

Read an image aligned to a Xenium dataset, with an optional alignment file.

image_path (str | Path) – Path to the image.

alignment_file (str | Path | None) – Path to the alignment file, if not passed it is assumed that the image is aligned.

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image models.

dims (tuple[str, ...] | None (default: None)) – Dimensions of the image (tuple of axes names); valid strings are “c”, “x” and “y”. If not passed, the function will try to infer the dimensions from the image shape. Please use this argument when the default behavior fails. Example: for an image with shape (1, y, 1, x, 3), use dims=(“anystring”, “y”, “dummy”, “x”, “c”). Values that are not “c”, “x” or “y” are considered dummy dimensions and will be squeezed (the data must have len 1 for those axes).

rgba (bool (default: False)) – Interprets the c channel as RGBA, by setting the channel names to r, g, b (a). When c_coords is not None, this argument is ignored.

c_coords (list[str] | None (default: None)) – Channel names for the image. By default, the function will try to infer the channel names from the image shape and name (by detecting if the name suggests that the image is a H&E image). Example: for an RGB image with shape (3, y, x), use c_coords=[“r”, “g”, “b”].

: The single-scale or multi-scale aligned image element.

: The single-scale or multi-scale aligned image element.

spatialdata_io.experimental.to_legacy_anndata

spatialdata_io.xenium_explorer_selection

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
xenium_aligned_image()
```

Example 2 (unknown):
```unknown
mappingproxy({})
```

Example 3 (unknown):
```unknown
xenium_aligned_image()
```

---

## spatialdata_io.xenium — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.xenium.html

**Contents:**
- spatialdata_io.xenium
- Contents
- spatialdata_io.xenium#

Read a 10x Genomics Xenium dataset into a SpatialData object.

This function reads the following files:

'experiment.xenium': File containing specifications.

'nucleus_boundaries.parquet': Polygons of nucleus boundaries.

'cell_boundaries.parquet': Polygons of cell boundaries.

'transcripts.parquet': File containing transcripts.

'cell_feature_matrix.h5': File containing cell feature matrix.

'cells.parquet': File containing cell metadata.

'morphology_mip.ome.tif': File containing morphology mip.

'morphology_focus.ome.tif': File containing morphology focus.

10x Genomics Xenium file format.

Release notes for the Xenium format.

path (str | Path) – Path to the dataset.

cells_boundaries (bool (default: True)) – Whether to read cell boundaries (polygons).

nucleus_boundaries (bool (default: True)) – Whether to read nucleus boundaries (polygons).

cells_as_circles (bool | None (default: None)) – Whether to read cells also as circles (the center and the radius of each circle is computed from the corresponding labels cell).

cells_labels (bool (default: True)) – Whether to read cell labels (raster). The polygonal version of the cell labels are simplified for visualization purposes, and using the raster version is recommended for analysis.

nucleus_labels (bool (default: True)) – Whether to read nucleus labels (raster). The polygonal version of the nucleus labels are simplified for visualization purposes, and using the raster version is recommended for analysis.

transcripts (bool (default: True)) – Whether to read transcripts.

morphology_mip (bool (default: True)) – Whether to read the morphology mip image (available in versions < 2.0.0).

morphology_focus (bool (default: True)) – Whether to read the morphology focus image.

aligned_images (bool (default: True)) – Whether to also parse, when available, additional H&E or IF aligned images. For more control over the aligned images being read, in particular, to specify the axes of the aligned images, please set this parameter to False and use the xenium_aligned_image function directly.

cells_table (bool (default: True)) – Whether to read the cell annotations in the AnnData table.

n_jobs (int (default: 1)) – Number of jobs to use for parallel processing.

gex_only (bool (default: True)) – Whether to load only the “Gene Expression” feature type.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image reader.

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image models.

labels_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the labels models.

: spatialdata.SpatialData

: spatialdata.SpatialData

Old versions. Until spatialdata-io v0.1.3post0: previously, cells_as_circles was True by default; the table was associated to the circles when cells_as_circles was True, and the table was associated to the polygons when cells_as_circles was False; the radii of the circles were computed form the nuclei instead of the cells.

Performance. You can improve visualization performance (at the cost of accuracy) by setting cells_as_circles to True.

This code shows how to change the annotation target of the table from the cell circles to the cell labels. >>> from spatialdata_io import xenium >>> sdata = xenium(“path/to/raw/data”, cells_as_circles=True) >>> sdata[“table”].obs[“region”] = “cell_labels” >>> sdata.set_table_annotates_spatialelement( … table_name=”table”, region=”cell_labels”, region_key=”region”, instance_key=”cell_labels” … ) >>> sdata.write(“path/to/data.zarr”)

spatialdata_io.visium_hd

spatialdata_io.generic

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
'experiment.xenium'
```

Example 2 (unknown):
```unknown
'nucleus_boundaries.parquet'
```

Example 3 (unknown):
```unknown
'cell_boundaries.parquet'
```

Example 4 (unknown):
```unknown
'transcripts.parquet'
```

Example 5 (unknown):
```unknown
'cell_feature_matrix.h5'
```

Example 6 (unknown):
```unknown
'cells.parquet'
```

Example 7 (unknown):
```unknown
'morphology_mip.ome.tif'
```

Example 8 (unknown):
```unknown
'morphology_focus.ome.tif'
```

Example 9 (unknown):
```unknown
xenium_aligned_image
```

Example 10 (unknown):
```unknown
mappingproxy({})
```

Example 11 (unknown):
```unknown
mappingproxy({})
```

Example 12 (unknown):
```unknown
mappingproxy({})
```

Example 13 (unknown):
```unknown
SpatialData
```

Example 14 (unknown):
```unknown
spatialdata.SpatialData
```

Example 15 (unknown):
```unknown
cells_as_circles
```

Example 16 (unknown):
```unknown
cells_as_circles
```

Example 17 (unknown):
```unknown
cells_as_circles
```

Example 18 (unknown):
```unknown
cells_as_circles
```

---
