# Spatialdata-Io-Docs-Local - Platforms Experimental

**Pages:** 6

---

## spatialdata_io.experimental.to_legacy_anndata — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.experimental.to_legacy_anndata.html

**Contents:**
- spatialdata_io.experimental.to_legacy_anndata
- Contents
- spatialdata_io.experimental.to_legacy_anndata#

Convert a SpatialData object to a (legacy) spatial AnnData object.

This is useful for using packages expecting spatial information in AnnData, for example Scanpy and older versions of Squidpy. Using this format for any new package is not recommended.

This function by default ignores images (recommended); setting the include_images parameter to True will include a downscaled version of the images in the output AnnData object.

sdata (SpatialData) – SpatialData object

coordinate_system (str | None (default: None)) – The coordinate system to consider. The AnnData object will be populated with the data transformed to this coordinate system.

table_name (str | None (default: None)) – The name of the table in the SpatialData object to consider. If None and the SpatialData object has only one table, that table will be used.

include_images (bool (default: False)) – If True, includes downscaled versions of the images in the output AnnData object. It is recommended to handle the full resolution images separately and keep them in the SpatialData object.

: The legacy spatial AnnData object.

: The legacy spatial AnnData object.

Edge cases and limitations:

The Table can only annotate Shapes or Labels.

Labels will be approximated to circles by using the centroids of each label and an average approximated radius.

The Table cannot annotate more than one Shapes element. If multiple Shapes elements are present, please merge them into a single Shapes element and make the table annotate the new Shapes element.

Table rows not annotating geometries in the coordinate system will be dropped. Similarly, Shapes rows (in the case of Labels, the circle rows approximating the Labels) not annotated by Table rows will be dropped.

How resolutions, coordinates, indices and Table rows will be affected:

When include_images is True, the Images will be scaled (see later) and will not maintain the original resolution.

The Shapes centroids will likely change to match the alignment in the specified coordinate system, and to the images bounding boxes when include_images is True (see below).

The Table and Shapes rows will have the same indices as before the conversion, which is useful for plugging results back to the SpatialData object, but as mentioned above, some rows may be dropped.

When include_images is True, the generated AnnData object will contain low-resolution images and their origin will be reset to the pixel (0, 0). In particular, the ImageContainer class used by Squidpy is not used. Eventual transformations are applied before conversion. Precisely, this is how the Images are prepared for the AnnData object:

For each Image aligned to the specified coordinate system, the coordinate transformation to the coordinate system is applied; all the Images are rendered to a common target bounding box, which is the bounding box of the union of the Images aligned to the target coordinate system.

The origins of the new images will match the pixel (0, 0) of the target bounding box.

Each Image is downscaled (or upscaled) during rendering to fit a 2000x2000 pixels image (downscaled_hires) and a 600x600 pixels image (downscaled_lowres).

Practically the above implies that if the Images have very dissimilar locations, most the rendered Images will have empty spaces; in such cases it is recommended to drop or crop some images before the conversion.

Matching of spatial coordinates and pixel coordinates:

When include_images is True, the coordinates in obsm['spatial'] will match the downscaled (generated) image “hires” (i.e. coordinate (x, y) will match with the pixel (y, x) in the image). Please note that the “hires” naming is used for legacy reasons, but the image is actually downscaled and fairly low resolution.

The above matching is not perfect due to this bug: scverse/spatialdata#165, which will eventually be addressed.

Imperfect downscaling:

Due to the bug mentioned above, scverse/spatialdata#165, when the downscaling factor is large, the error between the original and the downscale image can be significant. This is another reason to not recommend using include_images=True. Note, however, that the error can be large only between the original and the downscaled images, not between the downscaled images and the new spatial coordinates. Thus the use may be acceptable for some use cases.

Due to the legacy nature of the AnnData object generated, this function may not handle all the edge cases, please report any issue you may find.

spatialdata_io.experimental.from_legacy_anndata

spatialdata_io.xenium_aligned_image

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
to_legacy_anndata()
```

Example 2 (unknown):
```unknown
include_images
```

Example 3 (unknown):
```unknown
SpatialData
```

Example 4 (unknown):
```unknown
include_images
```

Example 5 (unknown):
```unknown
include_images
```

Example 6 (unknown):
```unknown
include_images
```

Example 7 (unknown):
```unknown
include_images
```

Example 8 (unknown):
```unknown
obsm['spatial']
```

Example 9 (unknown):
```unknown
to_legacy_anndata()
```

---

## spatialdata_io.experimental.iss — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.experimental.iss.html

**Contents:**
- spatialdata_io.experimental.iss
- Contents
- spatialdata_io.experimental.iss#

Read Sanger ISS formatted dataset.

This function reads the following files:

<dataset_id>: Counts and metadata file.

<raw_relative_path>: Raw raster image.

<labels_relative_path>: Label image.

path (str | Path) – Path to the directory containing the data.

raw_relative_path (str | Path) – Relative path to the raw raster image file.

labels_relative_path (str | Path) – Relative path to the label image file.

h5ad_relative_path (str | Path) – Relative path to the counts and metadata file.

instance_key (str | None (default: None)) – Which column of the AnnData table (in the obs DataFrame) contains the instance identifiers (e.g. a 'cell_id' column); if not specified, such information is assumed to be contained in the index of the AnnData object.

dataset_id (str (default: 'region')) – Dataset identifier.

multiscale_image (bool (default: True)) – Whether to process the raw image into a multiscale image.

multiscale_labels (bool (default: True)) – Whether to process the label image into a multiscale image.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to dask_image.imread.imread().

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to spatialdata.models.Image2DModel.

labels_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to spatialdata.models.Labels2DModel.

: The spatial data object containing the ISS data.

: The spatial data object containing the ISS data.

spatialdata_io.mcmicro

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
<dataset_id>
```

Example 2 (unknown):
```unknown
<raw_relative_path>
```

Example 3 (unknown):
```unknown
<labels_relative_path>
```

Example 4 (unknown):
```unknown
mappingproxy({})
```

Example 5 (unknown):
```unknown
dask_image.imread.imread()
```

Example 6 (unknown):
```unknown
mappingproxy({})
```

Example 7 (unknown):
```unknown
spatialdata.models.Image2DModel
```

Example 8 (unknown):
```unknown
mappingproxy({})
```

Example 9 (unknown):
```unknown
spatialdata.models.Labels2DModel
```

Example 10 (unknown):
```unknown
SpatialData
```

---

## spatialdata_io.experimental.iss — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.experimental.iss.html

**Contents:**
- spatialdata_io.experimental.iss
- Contents
- spatialdata_io.experimental.iss#

Read Sanger ISS formatted dataset.

This function reads the following files:

<dataset_id>: Counts and metadata file.

<raw_relative_path>: Raw raster image.

<labels_relative_path>: Label image.

path (str | Path) – Path to the directory containing the data.

raw_relative_path (str | Path) – Relative path to the raw raster image file.

labels_relative_path (str | Path) – Relative path to the label image file.

h5ad_relative_path (str | Path) – Relative path to the counts and metadata file.

instance_key (str | None (default: None)) – Which column of the AnnData table (in the obs DataFrame) contains the instance identifiers (e.g. a 'cell_id' column); if not specified, such information is assumed to be contained in the index of the AnnData object.

dataset_id (str (default: 'region')) – Dataset identifier.

multiscale_image (bool (default: True)) – Whether to process the raw image into a multiscale image.

multiscale_labels (bool (default: True)) – Whether to process the label image into a multiscale image.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to dask_image.imread.imread().

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to spatialdata.models.Image2DModel.

labels_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to spatialdata.models.Labels2DModel.

: The spatial data object containing the ISS data.

: The spatial data object containing the ISS data.

spatialdata_io.mcmicro

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
<dataset_id>
```

Example 2 (unknown):
```unknown
<raw_relative_path>
```

Example 3 (unknown):
```unknown
<labels_relative_path>
```

Example 4 (unknown):
```unknown
mappingproxy({})
```

Example 5 (unknown):
```unknown
dask_image.imread.imread()
```

Example 6 (unknown):
```unknown
mappingproxy({})
```

Example 7 (unknown):
```unknown
spatialdata.models.Image2DModel
```

Example 8 (unknown):
```unknown
mappingproxy({})
```

Example 9 (unknown):
```unknown
spatialdata.models.Labels2DModel
```

Example 10 (unknown):
```unknown
SpatialData
```

---

## spatialdata_io.codex — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.codex.html

**Contents:**
- spatialdata_io.codex
- Contents
- spatialdata_io.codex#

Read CODEX formatted dataset.

This function reads the following files:

<dataset_id>_`'.fcs'`: Counts and metadata file.

<dataset_id>_`'.tif'`: High resolution tif image.

path (str | Path) – Path to the directory containing the data.

fcs (bool (default: True)) – Whether a .fcs file is provided. If False, a .csv file is expected.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to dask_image.imread.imread().

: spatialdata.SpatialData

: spatialdata.SpatialData

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
<dataset_id>_`'.fcs'`
```

Example 2 (unknown):
```unknown
<dataset_id>_`'.tif'`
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
SpatialData
```

Example 6 (unknown):
```unknown
spatialdata.SpatialData
```

---

## spatialdata_io.codex — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.codex.html

**Contents:**
- spatialdata_io.codex
- Contents
- spatialdata_io.codex#

Read CODEX formatted dataset.

This function reads the following files:

<dataset_id>_`'.fcs'`: Counts and metadata file.

<dataset_id>_`'.tif'`: High resolution tif image.

path (str | Path) – Path to the directory containing the data.

fcs (bool (default: True)) – Whether a .fcs file is provided. If False, a .csv file is expected.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments passed to dask_image.imread.imread().

: spatialdata.SpatialData

: spatialdata.SpatialData

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
<dataset_id>_`'.fcs'`
```

Example 2 (unknown):
```unknown
<dataset_id>_`'.tif'`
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
SpatialData
```

Example 6 (unknown):
```unknown
spatialdata.SpatialData
```

---

## spatialdata_io.experimental.to_legacy_anndata — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.experimental.to_legacy_anndata.html

**Contents:**
- spatialdata_io.experimental.to_legacy_anndata
- Contents
- spatialdata_io.experimental.to_legacy_anndata#

Convert a SpatialData object to a (legacy) spatial AnnData object.

This is useful for using packages expecting spatial information in AnnData, for example Scanpy and older versions of Squidpy. Using this format for any new package is not recommended.

This function by default ignores images (recommended); setting the include_images parameter to True will include a downscaled version of the images in the output AnnData object.

sdata (SpatialData) – SpatialData object

coordinate_system (str | None (default: None)) – The coordinate system to consider. The AnnData object will be populated with the data transformed to this coordinate system.

table_name (str | None (default: None)) – The name of the table in the SpatialData object to consider. If None and the SpatialData object has only one table, that table will be used.

include_images (bool (default: False)) – If True, includes downscaled versions of the images in the output AnnData object. It is recommended to handle the full resolution images separately and keep them in the SpatialData object.

: The legacy spatial AnnData object.

: The legacy spatial AnnData object.

Edge cases and limitations:

The Table can only annotate Shapes or Labels.

Labels will be approximated to circles by using the centroids of each label and an average approximated radius.

The Table cannot annotate more than one Shapes element. If multiple Shapes elements are present, please merge them into a single Shapes element and make the table annotate the new Shapes element.

Table rows not annotating geometries in the coordinate system will be dropped. Similarly, Shapes rows (in the case of Labels, the circle rows approximating the Labels) not annotated by Table rows will be dropped.

How resolutions, coordinates, indices and Table rows will be affected:

When include_images is True, the Images will be scaled (see later) and will not maintain the original resolution.

The Shapes centroids will likely change to match the alignment in the specified coordinate system, and to the images bounding boxes when include_images is True (see below).

The Table and Shapes rows will have the same indices as before the conversion, which is useful for plugging results back to the SpatialData object, but as mentioned above, some rows may be dropped.

When include_images is True, the generated AnnData object will contain low-resolution images and their origin will be reset to the pixel (0, 0). In particular, the ImageContainer class used by Squidpy is not used. Eventual transformations are applied before conversion. Precisely, this is how the Images are prepared for the AnnData object:

For each Image aligned to the specified coordinate system, the coordinate transformation to the coordinate system is applied; all the Images are rendered to a common target bounding box, which is the bounding box of the union of the Images aligned to the target coordinate system.

The origins of the new images will match the pixel (0, 0) of the target bounding box.

Each Image is downscaled (or upscaled) during rendering to fit a 2000x2000 pixels image (downscaled_hires) and a 600x600 pixels image (downscaled_lowres).

Practically the above implies that if the Images have very dissimilar locations, most the rendered Images will have empty spaces; in such cases it is recommended to drop or crop some images before the conversion.

Matching of spatial coordinates and pixel coordinates:

When include_images is True, the coordinates in obsm['spatial'] will match the downscaled (generated) image “hires” (i.e. coordinate (x, y) will match with the pixel (y, x) in the image). Please note that the “hires” naming is used for legacy reasons, but the image is actually downscaled and fairly low resolution.

The above matching is not perfect due to this bug: scverse/spatialdata#165, which will eventually be addressed.

Imperfect downscaling:

Due to the bug mentioned above, scverse/spatialdata#165, when the downscaling factor is large, the error between the original and the downscale image can be significant. This is another reason to not recommend using include_images=True. Note, however, that the error can be large only between the original and the downscaled images, not between the downscaled images and the new spatial coordinates. Thus the use may be acceptable for some use cases.

Due to the legacy nature of the AnnData object generated, this function may not handle all the edge cases, please report any issue you may find.

spatialdata_io.experimental.from_legacy_anndata

spatialdata_io.xenium_aligned_image

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
to_legacy_anndata()
```

Example 2 (unknown):
```unknown
include_images
```

Example 3 (unknown):
```unknown
SpatialData
```

Example 4 (unknown):
```unknown
include_images
```

Example 5 (unknown):
```unknown
include_images
```

Example 6 (unknown):
```unknown
include_images
```

Example 7 (unknown):
```unknown
include_images
```

Example 8 (unknown):
```unknown
obsm['spatial']
```

Example 9 (unknown):
```unknown
to_legacy_anndata()
```

---
