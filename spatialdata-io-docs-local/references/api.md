# Spatialdata-Io-Docs-Local - Api

**Pages:** 7

---

## References — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/references.html

**Contents:**
- References
- References#

© Copyright 2025, scverse.

---

## References — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_references.html

**Contents:**
- References
- References#

© Copyright 2025, scverse.

---

## API — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_api.html

**Contents:**
- API
- Contents
- API#
- spatialdata-io#
  - Readers#
    - Spatial technologies#
    - Data types#
  - Conversion functions#
  - Utility functions#

This section documents the Application Programming Interface (API) for the spatialdata_io package.

I/O for the spatialdata project.

codex(path[, fcs, imread_kwargs])

Read CODEX formatted dataset.

cosmx(path[, dataset_id, transcripts, ...])

Read Cosmx Nanostring data.

Read Curio formatted dataset.

dbit([path, anndata_path, barcode_position, ...])

Read DBiT experiment data (Deterministic Barcoding in Tissue).

experimental.iss(path, raw_relative_path, ...)

Read Sanger ISS formatted dataset.

mcmicro(path[, imread_kwargs, ...])

Read a Mcmicro output into a SpatialData object.

merscope(path[, vpt_outputs, z_layers, ...])

Read MERSCOPE data from Vizgen.

seqfish(path[, load_images, load_labels, ...])

Read seqfish formatted dataset.

steinbock(path[, labels_kind, ...])

Read a Steinbock output into a SpatialData object.

stereoseq(path[, dataset_id, ...])

Read Stereo-seq formatted dataset.

visium(path[, dataset_id, counts_file, ...])

Read 10x Genomics Visium formatted dataset.

visium_hd(path[, dataset_id, ...])

Read 10x Genomics Visium HD formatted dataset.

xenium(path, *[, cells_boundaries, ...])

Read a 10x Genomics Xenium dataset into a SpatialData object.

generic(input[, data_axes, coordinate_system])

Read a generic shapes or image file and save it as SpatialData zarr.

image(input, data_axes, coordinate_system)

Reads an image file and returns a parsed Image2D spatial element.

geojson(input, coordinate_system)

Reads a GeoJSON file and returns a parsed GeoDataFrame spatial element.

experimental.from_legacy_anndata(adata)

Convert (legacy) spatial AnnData object to SpatialData object.

experimental.to_legacy_anndata(sdata[, ...])

Convert a SpatialData object to a (legacy) spatial AnnData object.

xenium_aligned_image(image_path, alignment_file)

Read an image aligned to a Xenium dataset, with an optional alignment file.

xenium_explorer_selection(path[, ...])

Read the coordinates of a selection .csv file exported from the Xenium Explorer.

spatialdata-io: convenient readers for loading common formats into SpatialData

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
spatialdata_io
```

Example 2 (unknown):
```unknown
spatialdata
```

Example 3 (unknown):
```unknown
experimental.iss
```

Example 4 (unknown):
```unknown
experimental.from_legacy_anndata
```

Example 5 (unknown):
```unknown
experimental.to_legacy_anndata
```

Example 6 (unknown):
```unknown
xenium_aligned_image
```

Example 7 (unknown):
```unknown
xenium_explorer_selection
```

---

## API — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_stable_api.html

**Contents:**
- API
- Contents
- API#
- spatialdata-io#
  - Readers#
    - Spatial technologies#
    - Data types#
  - Conversion functions#
  - Utility functions#

This section documents the Application Programming Interface (API) for the spatialdata_io package.

I/O for the spatialdata project.

codex(path[, fcs, imread_kwargs])

Read CODEX formatted dataset.

cosmx(path[, dataset_id, transcripts, ...])

Read Cosmx Nanostring data.

Read Curio formatted dataset.

dbit([path, anndata_path, barcode_position, ...])

Read DBiT experiment data (Deterministic Barcoding in Tissue).

experimental.iss(path, raw_relative_path, ...)

Read Sanger ISS formatted dataset.

mcmicro(path[, imread_kwargs, ...])

Read a Mcmicro output into a SpatialData object.

merscope(path[, vpt_outputs, z_layers, ...])

Read MERSCOPE data from Vizgen.

seqfish(path[, load_images, load_labels, ...])

Read seqfish formatted dataset.

steinbock(path[, labels_kind, ...])

Read a Steinbock output into a SpatialData object.

stereoseq(path[, dataset_id, ...])

Read Stereo-seq formatted dataset.

visium(path[, dataset_id, counts_file, ...])

Read 10x Genomics Visium formatted dataset.

visium_hd(path[, dataset_id, ...])

Read 10x Genomics Visium HD formatted dataset.

xenium(path, *[, cells_boundaries, ...])

Read a 10X Genomics Xenium dataset into a SpatialData object.

generic(input[, data_axes, coordinate_system])

Read a generic shapes or image file and save it as SpatialData zarr.

image(input, data_axes, coordinate_system)

Reads an image file and returns a parsed Image2D spatial element.

geojson(input, coordinate_system)

Reads a GeoJSON file and returns a parsed GeoDataFrame spatial element.

experimental.from_legacy_anndata(adata)

Convert (legacy) spatial AnnData object to SpatialData object.

experimental.to_legacy_anndata(sdata[, ...])

Convert a SpatialData object to a (legacy) spatial AnnData object.

xenium_aligned_image(image_path, alignment_file)

Read an image aligned to a Xenium dataset, with an optional alignment file.

xenium_explorer_selection(path[, ...])

Read the coordinates of a selection .csv file exported from the Xenium Explorer.

spatialdata-io: convenient readers for loading common formats into SpatialData

© Copyright 2025, scverse..

**Examples:**

Example 1 (unknown):
```unknown
spatialdata_io
```

Example 2 (unknown):
```unknown
spatialdata
```

Example 3 (unknown):
```unknown
experimental.iss
```

Example 4 (unknown):
```unknown
experimental.from_legacy_anndata
```

Example 5 (unknown):
```unknown
experimental.to_legacy_anndata
```

Example 6 (unknown):
```unknown
xenium_aligned_image
```

Example 7 (unknown):
```unknown
xenium_explorer_selection
```

---

## spatialdata_io.seqfish — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_generated_spatialdata_io.seqfish.html

**Contents:**
- spatialdata_io.seqfish
- Contents
- spatialdata_io.seqfish#

Read seqfish formatted dataset.

This function reads the following files:

`'Roi''CellxGene''.csv'`: Counts and metadata file.

`'Roi''CellCoordinates''.csv'`: Cell coordinates file.

`'Roi''DAPI''.tiff'`: High resolution tiff image.

`'Roi''Segmentation''.tiff'`: Cell mask file.

`'Roi''TranscriptList''.csv'`: Transcript coordinates file.

path (str | Path) – Path to the directory containing the data.

load_images (bool (default: True)) – Whether to load the images.

load_labels (bool (default: True)) – Whether to load cell segmentation.

load_points (bool (default: True)) – Whether to load the transcript locations.

load_shapes (bool (default: True)) – Whether to load cells as shape.

cells_as_circles (bool (default: False)) – Whether to read cells also as circles instead of labels.

rois (list[int] | None (default: None)) – Which ROIs (specified as integers) to load. Only necessary if multiple ROIs present.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to dask_image.imread.imread().

: spatialdata.SpatialData

: spatialdata.SpatialData

This code shows how to change the annotation target of the table from the cell labels to the cell boundaries. Please check that the string Roi1 is used in the naming of your dataset, otherwise adjust the code below. >>> from spatialdata_io import seqfish >>> sdata = seqfish(“path/to/raw/data”) >>> sdata[“table_Roi1”].obs[“region”] = “Roi1_Boundaries” >>> sdata.set_table_annotates_spatialelement( … table_name=”table_Roi1”, region=”Roi1_Boundaries”, region_key=”region”, instance_key=”instance_id” … ) >>> sdata.write(“path/to/data.zarr”)

spatialdata_io.merscope

spatialdata_io.steinbock

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
`'Roi''CellxGene''.csv'`
```

Example 2 (unknown):
```unknown
`'Roi''CellCoordinates''.csv'`
```

Example 3 (unknown):
```unknown
`'Roi''DAPI''.tiff'`
```

Example 4 (unknown):
```unknown
`'Roi''Segmentation''.tiff'`
```

Example 5 (unknown):
```unknown
`'Roi''TranscriptList''.csv'`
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
SpatialData
```

Example 9 (unknown):
```unknown
spatialdata.SpatialData
```

---

## spatialdata_io.seqfish — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/generated/spatialdata_io.seqfish.html

**Contents:**
- spatialdata_io.seqfish
- Contents
- spatialdata_io.seqfish#

Read seqfish formatted dataset.

This function reads the following files:

`'Roi''CellxGene''.csv'`: Counts and metadata file.

`'Roi''CellCoordinates''.csv'`: Cell coordinates file.

`'Roi''DAPI''.tiff'`: High resolution tiff image.

`'Roi''Segmentation''.tiff'`: Cell mask file.

`'Roi''TranscriptList''.csv'`: Transcript coordinates file.

path (str | Path) – Path to the directory containing the data.

load_images (bool (default: True)) – Whether to load the images.

load_labels (bool (default: True)) – Whether to load cell segmentation.

load_points (bool (default: True)) – Whether to load the transcript locations.

load_shapes (bool (default: True)) – Whether to load cells as shape.

cells_as_circles (bool (default: False)) – Whether to read cells also as circles instead of labels.

rois (list[int] | None (default: None)) – Which ROIs (specified as integers) to load. Only necessary if multiple ROIs present.

imread_kwargs (Mapping[str, Any] (default: mappingproxy({}))) – Keyword arguments to pass to dask_image.imread.imread().

: spatialdata.SpatialData

: spatialdata.SpatialData

This code shows how to change the annotation target of the table from the cell labels to the cell boundaries. Please check that the string Roi1 is used in the naming of your dataset, otherwise adjust the code below. >>> from spatialdata_io import seqfish >>> sdata = seqfish(“path/to/raw/data”) >>> sdata[“table_Roi1”].obs[“region”] = “Roi1_Boundaries” >>> sdata.set_table_annotates_spatialelement( … table_name=”table_Roi1”, region=”Roi1_Boundaries”, region_key=”region”, instance_key=”instance_id” … ) >>> sdata.write(“path/to/data.zarr”)

spatialdata_io.merscope

spatialdata_io.steinbock

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
`'Roi''CellxGene''.csv'`
```

Example 2 (unknown):
```unknown
`'Roi''CellCoordinates''.csv'`
```

Example 3 (unknown):
```unknown
`'Roi''DAPI''.tiff'`
```

Example 4 (unknown):
```unknown
`'Roi''Segmentation''.tiff'`
```

Example 5 (unknown):
```unknown
`'Roi''TranscriptList''.csv'`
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
SpatialData
```

Example 9 (unknown):
```unknown
spatialdata.SpatialData
```

---

## API — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/api.html

**Contents:**
- API
- Contents
- API#
- spatialdata-io#
  - Readers#
    - Spatial technologies#
    - Data types#
  - Conversion functions#
  - Utility functions#

This section documents the Application Programming Interface (API) for the spatialdata_io package.

I/O for the spatialdata project.

codex(path[, fcs, imread_kwargs])

Read CODEX formatted dataset.

cosmx(path[, dataset_id, transcripts, ...])

Read Cosmx Nanostring data.

Read Curio formatted dataset.

dbit([path, anndata_path, barcode_position, ...])

Read DBiT experiment data (Deterministic Barcoding in Tissue).

experimental.iss(path, raw_relative_path, ...)

Read Sanger ISS formatted dataset.

mcmicro(path[, imread_kwargs, ...])

Read a Mcmicro output into a SpatialData object.

merscope(path[, vpt_outputs, z_layers, ...])

Read MERSCOPE data from Vizgen.

seqfish(path[, load_images, load_labels, ...])

Read seqfish formatted dataset.

steinbock(path[, labels_kind, ...])

Read a Steinbock output into a SpatialData object.

stereoseq(path[, dataset_id, ...])

Read Stereo-seq formatted dataset.

visium(path[, dataset_id, counts_file, ...])

Read 10x Genomics Visium formatted dataset.

visium_hd(path[, dataset_id, ...])

Read 10x Genomics Visium HD formatted dataset.

xenium(path, *[, cells_boundaries, ...])

Read a 10x Genomics Xenium dataset into a SpatialData object.

generic(input[, data_axes, coordinate_system])

Read a generic shapes or image file and save it as SpatialData zarr.

image(input, data_axes, coordinate_system)

Reads an image file and returns a parsed Image2D spatial element.

geojson(input, coordinate_system)

Reads a GeoJSON file and returns a parsed GeoDataFrame spatial element.

experimental.from_legacy_anndata(adata)

Convert (legacy) spatial AnnData object to SpatialData object.

experimental.to_legacy_anndata(sdata[, ...])

Convert a SpatialData object to a (legacy) spatial AnnData object.

xenium_aligned_image(image_path, alignment_file)

Read an image aligned to a Xenium dataset, with an optional alignment file.

xenium_explorer_selection(path[, ...])

Read the coordinates of a selection .csv file exported from the Xenium Explorer.

spatialdata-io: convenient readers for loading common formats into SpatialData

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
spatialdata_io
```

Example 2 (unknown):
```unknown
spatialdata
```

Example 3 (unknown):
```unknown
experimental.iss
```

Example 4 (unknown):
```unknown
experimental.from_legacy_anndata
```

Example 5 (unknown):
```unknown
experimental.to_legacy_anndata
```

Example 6 (unknown):
```unknown
xenium_aligned_image
```

Example 7 (unknown):
```unknown
xenium_explorer_selection
```

---
