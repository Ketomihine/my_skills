# Spatialdata-Io-Docs-Local - Platforms Imaging

**Pages:** 12

---

## spatialdata_io.mcmicro — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.mcmicro.html

**Contents:**
- spatialdata_io.mcmicro
- Contents
- spatialdata_io.mcmicro#

Read a Mcmicro output into a SpatialData object.

path (str | Path) – Path to the dataset.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image reader.

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image models.

labels_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the labels models

: spatialdata.SpatialData

: spatialdata.SpatialData

spatialdata_io.experimental.iss

spatialdata_io.merscope

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
mappingproxy({})
```

Example 2 (unknown):
```unknown
mappingproxy({})
```

Example 3 (unknown):
```unknown
mappingproxy({})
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

## spatialdata_io.image — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.image.html

**Contents:**
- spatialdata_io.image
- Contents
- spatialdata_io.image#

Reads an image file and returns a parsed Image2D spatial element.

spatialdata_io.generic

spatialdata_io.geojson

© Copyright 2025, scverse.

---

## spatialdata_io.steinbock — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.steinbock.html

**Contents:**
- spatialdata_io.steinbock
- Contents
- spatialdata_io.steinbock#

Read a Steinbock output into a SpatialData object.

path (str | Path) – Path to the dataset.

labels_kind (Literal['deepcell', 'ilastik'] (default: 'deepcell')) – Kind of labels to use. Either deepcell or ilastik.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image reader.

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image models.

: spatialdata.SpatialData

: spatialdata.SpatialData

spatialdata_io.seqfish

spatialdata_io.stereoseq

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
steinbock()
```

Example 2 (unknown):
```unknown
mappingproxy({})
```

Example 3 (unknown):
```unknown
mappingproxy({})
```

Example 4 (unknown):
```unknown
SpatialData
```

Example 5 (unknown):
```unknown
spatialdata.SpatialData
```

Example 6 (unknown):
```unknown
steinbock()
```

---

## spatialdata_io.generic — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.generic.html

**Contents:**
- spatialdata_io.generic
- Contents
- spatialdata_io.generic#

Read a generic shapes or image file and save it as SpatialData zarr.

Supported image types: .tif, .tiff, .png, .jpg, .jpeg. Supported shape types: .geojson (only Polygons and MultiPolygons are supported).

input (Path) – Path to the input file.

data_axes (Sequence[str] | None (default: None)) – Axes of the data for image files, required for image files.

coordinate_system (str | None (default: None)) – Coordinate system of the spatial element; if None, the default coordinate system (global) is used.

DataArray | GeoDataFrame

: Parsed spatial element.

: Parsed spatial element.

spatialdata_io.xenium

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
GeoDataFrame
```

---

## spatialdata_io.geojson — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.geojson.html

**Contents:**
- spatialdata_io.geojson
- Contents
- spatialdata_io.geojson#

Reads a GeoJSON file and returns a parsed GeoDataFrame spatial element.

spatialdata_io.experimental.from_legacy_anndata

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
GeoDataFrame
```

---

## spatialdata_io.experimental.from_legacy_anndata — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.experimental.from_legacy_anndata.html

**Contents:**
- spatialdata_io.experimental.from_legacy_anndata
- Contents
- spatialdata_io.experimental.from_legacy_anndata#

Convert (legacy) spatial AnnData object to SpatialData object.

This is useful for parsing a (legacy) spatial AnnData object, for example the ones produced by Scanpy and older version of Squidpy.

adata (AnnData) – (legacy) spatial AnnData object

: The SpatialData object

: The SpatialData object

The SpatialData object will have one hires and one lowres image for each dataset in the AnnData object.

spatialdata_io.geojson

spatialdata_io.experimental.to_legacy_anndata

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
from_legacy_anndata()
```

Example 2 (unknown):
```unknown
SpatialData
```

Example 3 (unknown):
```unknown
from_legacy_anndata()
```

---

## spatialdata_io.generic — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.generic.html

**Contents:**
- spatialdata_io.generic
- Contents
- spatialdata_io.generic#

Read a generic shapes or image file and save it as SpatialData zarr.

Supported image types: .tif, .tiff, .png, .jpg, .jpeg. Supported shape types: .geojson (only Polygons and MultiPolygons are supported).

input (Path) – Path to the input file.

data_axes (Sequence[str] | None (default: None)) – Axes of the data for image files, required for image files.

coordinate_system (str | None (default: None)) – Coordinate system of the spatial element; if None, the default coordinate system (global) is used.

DataArray | GeoDataFrame

: Parsed spatial element.

: Parsed spatial element.

spatialdata_io.xenium

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
GeoDataFrame
```

---

## spatialdata_io.image — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.image.html

**Contents:**
- spatialdata_io.image
- Contents
- spatialdata_io.image#

Reads an image file and returns a parsed Image2D spatial element.

spatialdata_io.generic

spatialdata_io.geojson

© Copyright 2025, scverse.

---

## spatialdata_io.steinbock — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.steinbock.html

**Contents:**
- spatialdata_io.steinbock
- Contents
- spatialdata_io.steinbock#

Read a Steinbock output into a SpatialData object.

path (str | Path) – Path to the dataset.

labels_kind (Literal['deepcell', 'ilastik'] (default: 'deepcell')) – Kind of labels to use. Either deepcell or ilastik.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image reader.

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image models.

: spatialdata.SpatialData

: spatialdata.SpatialData

spatialdata_io.seqfish

spatialdata_io.stereoseq

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
steinbock()
```

Example 2 (unknown):
```unknown
mappingproxy({})
```

Example 3 (unknown):
```unknown
mappingproxy({})
```

Example 4 (unknown):
```unknown
SpatialData
```

Example 5 (unknown):
```unknown
spatialdata.SpatialData
```

Example 6 (unknown):
```unknown
steinbock()
```

---

## spatialdata_io.experimental.from_legacy_anndata — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.experimental.from_legacy_anndata.html

**Contents:**
- spatialdata_io.experimental.from_legacy_anndata
- Contents
- spatialdata_io.experimental.from_legacy_anndata#

Convert (legacy) spatial AnnData object to SpatialData object.

This is useful for parsing a (legacy) spatial AnnData object, for example the ones produced by Scanpy and older version of Squidpy.

adata (AnnData) – (legacy) spatial AnnData object

: The SpatialData object

: The SpatialData object

The SpatialData object will have one hires and one lowres image for each dataset in the AnnData object.

spatialdata_io.geojson

spatialdata_io.experimental.to_legacy_anndata

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
from_legacy_anndata()
```

Example 2 (unknown):
```unknown
SpatialData
```

Example 3 (unknown):
```unknown
from_legacy_anndata()
```

---

## spatialdata_io.mcmicro — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.mcmicro.html

**Contents:**
- spatialdata_io.mcmicro
- Contents
- spatialdata_io.mcmicro#

Read a Mcmicro output into a SpatialData object.

path (str | Path) – Path to the dataset.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image reader.

image_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the image models.

labels_models_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to the labels models

: spatialdata.SpatialData

: spatialdata.SpatialData

spatialdata_io.experimental.iss

spatialdata_io.merscope

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
mappingproxy({})
```

Example 2 (unknown):
```unknown
mappingproxy({})
```

Example 3 (unknown):
```unknown
mappingproxy({})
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

## spatialdata_io.geojson — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.geojson.html

**Contents:**
- spatialdata_io.geojson
- Contents
- spatialdata_io.geojson#

Reads a GeoJSON file and returns a parsed GeoDataFrame spatial element.

spatialdata_io.experimental.from_legacy_anndata

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
GeoDataFrame
```

---
