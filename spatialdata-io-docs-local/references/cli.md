# Spatialdata-Io-Docs-Local - Cli

**Pages:** 3

---

## CLI — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_stable_cli.html

**Contents:**
- CLI
- Contents
- CLI#
- spatialdata_io#
  - codex#
  - cosmx#
  - curio#
  - dbit#
  - generic#
  - iss#
  - macsima#
  - mcmicro#
  - merscope#
  - seqfish#
  - steinbock#
  - stereoseq#
  - visium#
  - visium-hd#
  - xenium#

This section documents the Command Line Interface (CLI) for the spatialdata_io package.

Convert standard technology data formats to SpatialData object.

python -m spatialdata_io <Command> -i <input> -o <output>

For help on how to use a specific command, run:

python -m spatialdata_io <Command> –help

Codex conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Whether the .fcs file is provided if False a .csv file is expected. [default: True]

Cosmic conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Name of the dataset [default: None]

Whether to load transcript information. [default: True]

Curio conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Conversion of DBit-seq to SpatialData.

Required Path to the output file.

Required Path to the input file.

Path to the counts and metadata file. [default: None]

Path to the barcode coordinates file. [default: None]

Path to the low resolution image file. [default: None]

Dataset ID. [default: None]

Value pass internally to _xy2edges. [default: True]

The factor by which the border is scaled. [default: 1]

Read generic data to SpatialData.

Required Path to the image/shapes input file. Supported extensions: [‘.tif’, ‘.tiff’, ‘.png’, ‘.jpg’, ‘.jpeg’, ‘.geojson’]

Required Path to zarr store to write to. If it does not exist yet, create new zarr store from input

name of the element to be stored

Axes of the data for image files. Valid values are permutations of ‘cyx’ and ‘czyx’.

Coordinate system in spatialdata object to which an element should belong

ISS conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Required Relative path to raw raster image file.

Required Relative path to label image file.

Required Relative path to counts and metadata file.

Which column of the AnnData table contains the CellID. [default: None]

Dataset ID [default: region]

Whether to process the image into a multiscale image [default: True]

Whether to process the label image into a multiscale image [default: True]

Read MACSima formatted dataset and convert to SpatialData.

Required Path to the output file.

Required Path to the input file.

List of folder names to filter out when parsing multiple folders. [default: None]

Subset the image to the first ‘subset’ pixels in x and y dimensions. [default: None]

Subset the image to the first ‘c-subset’ channels. [default: None]

Maximum chunk size for x and y dimensions. [default: 1024]

Chunk size for c dimension. [default: 1]

Whether to create a multiscale image. [default: True]

Whether to add a transformation from pixels to microns to the image. [default: True]

Scale factors to use for downsampling. If None, scale factors are calculated based on image size. [default: None]

Default scale factor to use for downsampling. [default: 2]

Common string of the nuclei channel to separate nuclei from other channels. [default: ‘DAPI’]

Threshold for splitting nuclei channels. [default: 2]

List of round numbers to skip when parsing the data. [default: None]

Whether to include the cycle number in the channel name. [default: False]

Conversion of MCMicro to SpatialData.

Required Path to the mcmicro project directory.

Required Path to the output.zarr file.

Merscope conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Optional argument to specify the path to the Vizgen postprocessing tool. [default: None]

Indices of the z-layers to consider. [default: 3]

Name of the ROI. [default: None]

Name of the slide/run [default: None]

Either ‘dask_image’ or ‘rioxarray’. [default: None]

dask_image | rioxarray

Whether to read transcripts. [default: True]

Whether to read cells boundaries. [default: True]

Whether to read cells table. [default: True]

Whether to read the mosaic images. [default: True]

Seqfish conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Whether to load images. [default: True]

Whether to load labels. [default: True]

Whether to load points. [default: True]

Whether to load shapes. [default: True]

Whether to read cells as circles. [default: False]

Which sections to load. Provide one or more section indices. [default: All sections are loaded]

Steinbock conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

What kind of labels to use. [default: ‘deepcell’]

Stereoseq conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Dataset ID. [default: None]

If True, will read the square bin {xx.GEF_FILE!r} file and build corresponding points element. [default: True]

If True, will read {xx.TISSUE_TIF!r} files. [default: False]

Visium conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Dataset ID. [default: None]

Name of the counts file, defaults to {vx.FILTERED_COUNTS_FILE!r}. [default: None]

Path to the full resolution image. [default: None]

Path to the tissue positions file. [default: None]

Path to the scalefactors file. [default: None]

Visium HD conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Dataset ID. [default: None]

It sets the value of counts_file to {vx.FILTERED_COUNTS_FILE!r} (when True) or to``{vx.RAW_COUNTS_FILE!r}`` (when False). [default: True]

When specified, load the data of a specific bin size, or a list of bin sizes. By default, it loads all the available bin sizes. [default: None]

If true, bins are represented as squares otherwise as circles. [default: True]

Path to the full resolution image. [default: None]

If False, load only the full resolution, high resolution, and low resolution images. If True, also the following images: {vx.IMAGE_CYTASSIST!r}. [default: False]

If true, annotates the table by labels. [default: False]

Xenium conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Whether to read cells boundaries. [default: True]

Whether to read Nucleus boundaries. [default: True]

Whether to read cells as circles. [default: None]

Whether to read cells labels (raster). [default: True]

Whether to read nucleus labels (raster). [default: True]

Whether to read transcripts. [default: True]

Whether to read morphology mip image. [default: True]

Whether to read morphology focus image. [default: True]

Whether to parse additional H&E or IF aligned images. [default: True]

Whether to read cells annotations in the AnnData table. [default: True]

Number of jobs. [default: 1]

spatialdata_io.xenium_explorer_selection

© Copyright 2025, scverse..

**Examples:**

Example 1 (unknown):
```unknown
spatialdata_io
```

Example 2 (unknown):
```unknown
spatialdata_io [OPTIONS] COMMAND [ARGS]...
```

Example 3 (unknown):
```unknown
spatialdata_io codex [OPTIONS]
```

Example 4 (unknown):
```unknown
spatialdata_io cosmx [OPTIONS]
```

Example 5 (unknown):
```unknown
spatialdata_io curio [OPTIONS]
```

Example 6 (unknown):
```unknown
spatialdata_io dbit [OPTIONS]
```

Example 7 (unknown):
```unknown
spatialdata_io generic [OPTIONS]
```

Example 8 (unknown):
```unknown
spatialdata_io iss [OPTIONS]
```

Example 9 (unknown):
```unknown
spatialdata_io macsima [OPTIONS]
```

Example 10 (unknown):
```unknown
spatialdata_io mcmicro [OPTIONS]
```

Example 11 (unknown):
```unknown
spatialdata_io merscope [OPTIONS]
```

Example 12 (unknown):
```unknown
spatialdata_io seqfish [OPTIONS]
```

Example 13 (unknown):
```unknown
spatialdata_io steinbock [OPTIONS]
```

Example 14 (unknown):
```unknown
spatialdata_io stereoseq [OPTIONS]
```

Example 15 (unknown):
```unknown
{xx.GEF_FILE!r}
```

Example 16 (unknown):
```unknown
{xx.TISSUE_TIF!r}
```

Example 17 (unknown):
```unknown
spatialdata_io visium [OPTIONS]
```

Example 18 (unknown):
```unknown
{vx.FILTERED_COUNTS_FILE!r}
```

Example 19 (unknown):
```unknown
spatialdata_io visium-hd [OPTIONS]
```

Example 20 (unknown):
```unknown
counts_file
```

Example 21 (unknown):
```unknown
{vx.FILTERED_COUNTS_FILE!r}
```

Example 22 (unknown):
```unknown
{vx.IMAGE_CYTASSIST!r}
```

Example 23 (unknown):
```unknown
spatialdata_io xenium [OPTIONS]
```

---

## CLI — spatialdata-io

**URL:** http://127.0.0.1:9180/projects/io/en/latest/cli.html

**Contents:**
- CLI
- Contents
- CLI#
- spatialdata_io#
  - codex#
  - cosmx#
  - curio#
  - dbit#
  - generic#
  - iss#
  - macsima#
  - mcmicro#
  - merscope#
  - seqfish#
  - steinbock#
  - stereoseq#
  - visium#
  - visium-hd#
  - xenium#

This section documents the Command Line Interface (CLI) for the spatialdata_io package.

Convert standard technology data formats to SpatialData object.

python -m spatialdata_io <Command> -i <input> -o <output>

For help on how to use a specific command, run:

python -m spatialdata_io <Command> –help

Codex conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Whether the .fcs file is provided if False a .csv file is expected. [default: True]

Cosmic conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Name of the dataset [default: None]

Whether to load transcript information. [default: True]

Curio conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Conversion of DBit-seq to SpatialData.

Required Path to the output file.

Required Path to the input file.

Path to the counts and metadata file. [default: None]

Path to the barcode coordinates file. [default: None]

Path to the low resolution image file. [default: None]

Dataset ID. [default: None]

Value pass internally to _xy2edges. [default: True]

The factor by which the border is scaled. [default: 1]

Read generic data to SpatialData.

Required Path to the image/shapes input file. Supported extensions: [‘.tif’, ‘.tiff’, ‘.png’, ‘.jpg’, ‘.jpeg’, ‘.geojson’]

Required Path to zarr store to write to. If it does not exist yet, create new zarr store from input

name of the element to be stored

Axes of the data for image files. Valid values are permutations of ‘cyx’ and ‘czyx’.

Coordinate system in spatialdata object to which an element should belong

ISS conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Required Relative path to raw raster image file.

Required Relative path to label image file.

Required Relative path to counts and metadata file.

Which column of the AnnData table contains the CellID. [default: None]

Dataset ID [default: region]

Whether to process the image into a multiscale image [default: True]

Whether to process the label image into a multiscale image [default: True]

Read MACSima formatted dataset and convert to SpatialData.

Required Path to the output file.

Required Path to the input file.

List of folder names to filter out when parsing multiple folders. [default: None]

Subset the image to the first ‘subset’ pixels in x and y dimensions. [default: None]

Subset the image to the first ‘c-subset’ channels. [default: None]

Maximum chunk size for x and y dimensions. [default: 1024]

Chunk size for c dimension. [default: 1]

Whether to create a multiscale image. [default: True]

Whether to add a transformation from pixels to microns to the image. [default: True]

Scale factors to use for downsampling. If None, scale factors are calculated based on image size. [default: None]

Default scale factor to use for downsampling. [default: 2]

Common string of the nuclei channel to separate nuclei from other channels. [default: ‘DAPI’]

Threshold for splitting nuclei channels. [default: 2]

List of round numbers to skip when parsing the data. [default: None]

Whether to include the cycle number in the channel name. [default: False]

Conversion of MCMicro to SpatialData.

Required Path to the mcmicro project directory.

Required Path to the output.zarr file.

Merscope conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Optional argument to specify the path to the Vizgen postprocessing tool. [default: None]

Indices of the z-layers to consider. [default: 3]

Name of the ROI. [default: None]

Name of the slide/run [default: None]

Either ‘dask_image’ or ‘rioxarray’. [default: None]

dask_image | rioxarray

Whether to read transcripts. [default: True]

Whether to read cells boundaries. [default: True]

Whether to read cells table. [default: True]

Whether to read the mosaic images. [default: True]

Seqfish conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Whether to load images. [default: True]

Whether to load labels. [default: True]

Whether to load points. [default: True]

Whether to load shapes. [default: True]

Whether to read cells as circles. [default: False]

Which sections to load. Provide one or more section indices. [default: All sections are loaded]

Steinbock conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

What kind of labels to use. [default: ‘deepcell’]

Stereoseq conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Dataset ID. [default: None]

If True, will read the square bin {xx.GEF_FILE!r} file and build corresponding points element. [default: True]

If True, will read {xx.TISSUE_TIF!r} files. [default: False]

Visium conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Dataset ID. [default: None]

Name of the counts file, defaults to {vx.FILTERED_COUNTS_FILE!r}. [default: None]

Path to the full resolution image. [default: None]

Path to the tissue positions file. [default: None]

Path to the scalefactors file. [default: None]

Visium HD conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Dataset ID. [default: None]

It sets the value of counts_file to {vx.FILTERED_COUNTS_FILE!r} (when True) or to``{vx.RAW_COUNTS_FILE!r}`` (when False). [default: True]

When specified, load the data of a specific bin size, or a list of bin sizes. By default, it loads all the available bin sizes. [default: None]

If true, bins are represented as squares otherwise as circles. [default: True]

Path to the full resolution image. [default: None]

If False, load only the full resolution, high resolution, and low resolution images. If True, also the following images: {vx.IMAGE_CYTASSIST!r}. [default: False]

If true, annotates the table by labels. [default: False]

Xenium conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Whether to read cells boundaries. [default: True]

Whether to read Nucleus boundaries. [default: True]

Whether to read cells as circles. [default: None]

Whether to read cells labels (raster). [default: True]

Whether to read nucleus labels (raster). [default: True]

Whether to read transcripts. [default: True]

Whether to read morphology mip image. [default: True]

Whether to read morphology focus image. [default: True]

Whether to parse additional H&E or IF aligned images. [default: True]

Whether to read cells annotations in the AnnData table. [default: True]

Number of jobs. [default: 1]

spatialdata_io.xenium_explorer_selection

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
spatialdata_io
```

Example 2 (unknown):
```unknown
spatialdata_io [OPTIONS] COMMAND [ARGS]...
```

Example 3 (unknown):
```unknown
spatialdata_io codex [OPTIONS]
```

Example 4 (unknown):
```unknown
spatialdata_io cosmx [OPTIONS]
```

Example 5 (unknown):
```unknown
spatialdata_io curio [OPTIONS]
```

Example 6 (unknown):
```unknown
spatialdata_io dbit [OPTIONS]
```

Example 7 (unknown):
```unknown
spatialdata_io generic [OPTIONS]
```

Example 8 (unknown):
```unknown
spatialdata_io iss [OPTIONS]
```

Example 9 (unknown):
```unknown
spatialdata_io macsima [OPTIONS]
```

Example 10 (unknown):
```unknown
spatialdata_io mcmicro [OPTIONS]
```

Example 11 (unknown):
```unknown
spatialdata_io merscope [OPTIONS]
```

Example 12 (unknown):
```unknown
spatialdata_io seqfish [OPTIONS]
```

Example 13 (unknown):
```unknown
spatialdata_io steinbock [OPTIONS]
```

Example 14 (unknown):
```unknown
spatialdata_io stereoseq [OPTIONS]
```

Example 15 (unknown):
```unknown
{xx.GEF_FILE!r}
```

Example 16 (unknown):
```unknown
{xx.TISSUE_TIF!r}
```

Example 17 (unknown):
```unknown
spatialdata_io visium [OPTIONS]
```

Example 18 (unknown):
```unknown
{vx.FILTERED_COUNTS_FILE!r}
```

Example 19 (unknown):
```unknown
spatialdata_io visium-hd [OPTIONS]
```

Example 20 (unknown):
```unknown
counts_file
```

Example 21 (unknown):
```unknown
{vx.FILTERED_COUNTS_FILE!r}
```

Example 22 (unknown):
```unknown
{vx.IMAGE_CYTASSIST!r}
```

Example 23 (unknown):
```unknown
spatialdata_io xenium [OPTIONS]
```

---

## CLI — spatialdata-io

**URL:** http://127.0.0.1:9180/projects_io_en_latest_cli.html

**Contents:**
- CLI
- Contents
- CLI#
- spatialdata_io#
  - codex#
  - cosmx#
  - curio#
  - dbit#
  - generic#
  - iss#
  - macsima#
  - mcmicro#
  - merscope#
  - seqfish#
  - steinbock#
  - stereoseq#
  - visium#
  - visium-hd#
  - xenium#

This section documents the Command Line Interface (CLI) for the spatialdata_io package.

Convert standard technology data formats to SpatialData object.

python -m spatialdata_io <Command> -i <input> -o <output>

For help on how to use a specific command, run:

python -m spatialdata_io <Command> –help

Codex conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Whether the .fcs file is provided if False a .csv file is expected. [default: True]

Cosmic conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Name of the dataset [default: None]

Whether to load transcript information. [default: True]

Curio conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Conversion of DBit-seq to SpatialData.

Required Path to the output file.

Required Path to the input file.

Path to the counts and metadata file. [default: None]

Path to the barcode coordinates file. [default: None]

Path to the low resolution image file. [default: None]

Dataset ID. [default: None]

Value pass internally to _xy2edges. [default: True]

The factor by which the border is scaled. [default: 1]

Read generic data to SpatialData.

Required Path to the image/shapes input file. Supported extensions: [‘.tif’, ‘.tiff’, ‘.png’, ‘.jpg’, ‘.jpeg’, ‘.geojson’]

Required Path to zarr store to write to. If it does not exist yet, create new zarr store from input

name of the element to be stored

Axes of the data for image files. Valid values are permutations of ‘cyx’ and ‘czyx’.

Coordinate system in spatialdata object to which an element should belong

ISS conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Required Relative path to raw raster image file.

Required Relative path to label image file.

Required Relative path to counts and metadata file.

Which column of the AnnData table contains the CellID. [default: None]

Dataset ID [default: region]

Whether to process the image into a multiscale image [default: True]

Whether to process the label image into a multiscale image [default: True]

Read MACSima formatted dataset and convert to SpatialData.

Required Path to the output file.

Required Path to the input file.

List of folder names to filter out when parsing multiple folders. [default: None]

Subset the image to the first ‘subset’ pixels in x and y dimensions. [default: None]

Subset the image to the first ‘c-subset’ channels. [default: None]

Maximum chunk size for x and y dimensions. [default: 1024]

Chunk size for c dimension. [default: 1]

Whether to create a multiscale image. [default: True]

Whether to add a transformation from pixels to microns to the image. [default: True]

Scale factors to use for downsampling. If None, scale factors are calculated based on image size. [default: None]

Default scale factor to use for downsampling. [default: 2]

Common string of the nuclei channel to separate nuclei from other channels. [default: ‘DAPI’]

Threshold for splitting nuclei channels. [default: 2]

List of round numbers to skip when parsing the data. [default: None]

Whether to include the cycle number in the channel name. [default: False]

Conversion of MCMicro to SpatialData.

Required Path to the mcmicro project directory.

Required Path to the output.zarr file.

Merscope conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Optional argument to specify the path to the Vizgen postprocessing tool. [default: None]

Indices of the z-layers to consider. [default: 3]

Name of the ROI. [default: None]

Name of the slide/run [default: None]

Either ‘dask_image’ or ‘rioxarray’. [default: None]

dask_image | rioxarray

Whether to read transcripts. [default: True]

Whether to read cells boundaries. [default: True]

Whether to read cells table. [default: True]

Whether to read the mosaic images. [default: True]

Seqfish conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Whether to load images. [default: True]

Whether to load labels. [default: True]

Whether to load points. [default: True]

Whether to load shapes. [default: True]

Whether to read cells as circles. [default: False]

Which sections to load. Provide one or more section indices. [default: All sections are loaded]

Steinbock conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

What kind of labels to use. [default: ‘deepcell’]

Stereoseq conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Dataset ID. [default: None]

If True, will read the square bin {xx.GEF_FILE!r} file and build corresponding points element. [default: True]

If True, will read {xx.TISSUE_TIF!r} files. [default: False]

Visium conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Dataset ID. [default: None]

Name of the counts file, defaults to {vx.FILTERED_COUNTS_FILE!r}. [default: None]

Path to the full resolution image. [default: None]

Path to the tissue positions file. [default: None]

Path to the scalefactors file. [default: None]

Visium HD conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Dataset ID. [default: None]

It sets the value of counts_file to {vx.FILTERED_COUNTS_FILE!r} (when True) or to``{vx.RAW_COUNTS_FILE!r}`` (when False). [default: True]

When specified, load the data of a specific bin size, or a list of bin sizes. By default, it loads all the available bin sizes. [default: None]

If true, bins are represented as squares otherwise as circles. [default: True]

Path to the full resolution image. [default: None]

If False, load only the full resolution, high resolution, and low resolution images. If True, also the following images: {vx.IMAGE_CYTASSIST!r}. [default: False]

If true, annotates the table by labels. [default: False]

Xenium conversion to SpatialData.

Required Path to the output file.

Required Path to the input file.

Whether to read cells boundaries. [default: True]

Whether to read Nucleus boundaries. [default: True]

Whether to read cells as circles. [default: None]

Whether to read cells labels (raster). [default: True]

Whether to read nucleus labels (raster). [default: True]

Whether to read transcripts. [default: True]

Whether to read morphology mip image. [default: True]

Whether to read morphology focus image. [default: True]

Whether to parse additional H&E or IF aligned images. [default: True]

Whether to read cells annotations in the AnnData table. [default: True]

Number of jobs. [default: 1]

spatialdata_io.xenium_explorer_selection

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
spatialdata_io
```

Example 2 (unknown):
```unknown
spatialdata_io [OPTIONS] COMMAND [ARGS]...
```

Example 3 (unknown):
```unknown
spatialdata_io codex [OPTIONS]
```

Example 4 (unknown):
```unknown
spatialdata_io cosmx [OPTIONS]
```

Example 5 (unknown):
```unknown
spatialdata_io curio [OPTIONS]
```

Example 6 (unknown):
```unknown
spatialdata_io dbit [OPTIONS]
```

Example 7 (unknown):
```unknown
spatialdata_io generic [OPTIONS]
```

Example 8 (unknown):
```unknown
spatialdata_io iss [OPTIONS]
```

Example 9 (unknown):
```unknown
spatialdata_io macsima [OPTIONS]
```

Example 10 (unknown):
```unknown
spatialdata_io mcmicro [OPTIONS]
```

Example 11 (unknown):
```unknown
spatialdata_io merscope [OPTIONS]
```

Example 12 (unknown):
```unknown
spatialdata_io seqfish [OPTIONS]
```

Example 13 (unknown):
```unknown
spatialdata_io steinbock [OPTIONS]
```

Example 14 (unknown):
```unknown
spatialdata_io stereoseq [OPTIONS]
```

Example 15 (unknown):
```unknown
{xx.GEF_FILE!r}
```

Example 16 (unknown):
```unknown
{xx.TISSUE_TIF!r}
```

Example 17 (unknown):
```unknown
spatialdata_io visium [OPTIONS]
```

Example 18 (unknown):
```unknown
{vx.FILTERED_COUNTS_FILE!r}
```

Example 19 (unknown):
```unknown
spatialdata_io visium-hd [OPTIONS]
```

Example 20 (unknown):
```unknown
counts_file
```

Example 21 (unknown):
```unknown
{vx.FILTERED_COUNTS_FILE!r}
```

Example 22 (unknown):
```unknown
{vx.IMAGE_CYTASSIST!r}
```

Example 23 (unknown):
```unknown
spatialdata_io xenium [OPTIONS]
```

---
